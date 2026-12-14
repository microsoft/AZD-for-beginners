# Container App Deployment Examples with AZD

This directory contains two learning samples with source code, Dockerfiles,
Bicep infrastructure, and `azure.yaml`. Neither is production-hardened.

## Choose an example

| Sample | What is implemented | Prerequisite |
|---|---|---|
| [Simple Flask API](../../../../examples/container-app/simple-flask-api) | Single Python CRUD API, in-memory items, health probes, HTTP scaling | Basic CLI and HTTP knowledge |
| [Two-service microservices](../../../../examples/container-app/microservices) | Node.js gateway, internal read-only Python product service, telemetry and scaling | Complete the single-service sample first |

Allow 30–60 minutes including setup and verification. Azure provisioning times vary.

## Prerequisites

- [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) for verification commands
- Docker with its daemon running for building these container images
- An Azure subscription with resource-creation permissions and sufficient regional quota
- Bash for the shell examples, or equivalent PowerShell commands

```bash
azd version
az version
docker info
azd auth login
az login
```

The two tools have separate login sessions. Use a current stable azd; the current
validated release at review time (2026-12-10) is 1.40.1. Older minimum version claims are not a
compatibility guarantee.

## Quick start

From the repository root:

```bash
cd examples/container-app/simple-flask-api
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

Expected: HTTP 200 with `"status": "healthy"`. Follow the sample README to create,
read, update, and delete an item, and to inspect logs.

```mermaid
flowchart LR
    Code[Source + Dockerfile] --> Build[azd builds and publishes image]
    Bicep[Bicep infrastructure] --> Azure[Registry + Container Apps environment]
    Build --> Deploy[Service Bicep deploys image, ingress and probes]
    Azure --> Deploy
    Deploy --> Verify[Test endpoint + inspect logs]
```

Initial provisioning uses a public hello-world image on port 80. Service-specific
Bicep parameter files let `azd deploy` replace it with the built application image
and the correct app port/probes (8000 for Flask/product, 8080 for the gateway).
Keep these files with their `azure.yaml` `module` settings.

## Configuration: what changes what

`azure.yaml` selects source directories, languages, hosts, and deployment modules.
Container CPU/memory, ingress, probes, replica counts, and scale rules are defined
in **Bicep**, not arbitrary `resources`, `scale`, or `regions` service properties.

`azd env set SOME_VALUE ...` stores a value locally. It only changes a deployed
resource when a parameter, environment mapping, or hook explicitly consumes that
value. These examples do not consume `MAX_REPLICAS`, `SCALE_TO_ZERO_TIMEOUT`,
`CONTAINER_APP_REPLICA_TYPE`, or custom canary settings from azd environment values.
Edit the relevant Bicep and run `azd up` to re-provision and deploy.

Do not put application source under `infra/`. `project` must point to the source
directory containing the Dockerfile and dependency manifest.

## Monitoring and costs

- `azd monitor --logs` opens a portal view; it is not a terminal log stream.
  Use `az containerapp logs show --follow` with the actual resource name.
- The simple API writes stdout logs collected through Container Apps/Log Analytics.
  Its provisioned Application Insights resource is not automatically instrumented.
- The microservices gateway uses the Node.js Application Insights SDK; the Python
  service uses the supported Microsoft OpenTelemetry distro for Flask requests,
  supported dependencies, and application logs when its connection string is set.
- Scale-to-zero can reduce compute charges, but registry and log ingestion/storage
  can still cost money. The microservices defaults keep replicas running.
  Estimate your region and usage in the
  [Azure pricing calculator](https://azure.microsoft.com/pricing/calculator/).

## Advanced patterns — not included implementations

These are design directions, not additional local projects or copy-and-run snippets:

- **Persistent data and authentication:** replace in-memory stores and add
  Microsoft Entra ID authentication/authorization before production.
- **Blue-green/canary:** use Container Apps multiple-revision mode, revision
  labels, traffic weights, health verification, and rollback procedures.
  There is no `deploymentStrategy: canary` azd configuration in these samples.
  See [revision management](https://learn.microsoft.com/azure/container-apps/revisions).
- **Multi-region:** create separate environments and apps in Bicep and design
  global routing and data consistency. A service `regions` list is not an azd
  deployment mechanism.
- **Queue workers:** add worker source, dependencies, queue resources, a managed
  identity with data-plane roles, and an authenticated scale rule. Do not copy
  an empty `src/worker` path and expect a runnable project.
- **Dapr:** provision components, configure the sidecar, install the matching SDK,
  and implement state/pub-sub error handling.
- **Secrets:** use managed identity and role assignments where possible. Merely
  creating a Key Vault does not grant applications access or load secrets.

## Versions and local regression checks

The images use Node.js 26 LTS and Python 3.15. Microsoft OpenTelemetry 1.6.0
declares `Python >=3.10` without an upper bound; its PyPI classifiers currently
list versions through 3.14, which is not an explicit exclusion of 3.15.
Dependencies are pinned to stable releases verified on 2026-12-10.

• **Python APIs**: Flask 3.1.3, Werkzeug 3.1.9, and Gunicorn 27.0.1.
• **Gateway**: Express 5.3.0, Axios 1.22.0, and Application Insights 3.17.1.
  `npm ci` uses the committed integrity-checked lockfile.
  Compatibility overrides retain exporter `1.0.0-beta.47` and OpenTelemetry API
  `1.9.1` for the SDK's OpenTelemetry 2.x graph; exporter `beta.48` pulls in an
  incompatible 3.x graph. The real enabled-SDK regression guards this boundary.
• **Python telemetry**: `microsoft-opentelemetry` 1.6.0 replaces retired
  `opencensus-ext-azure`. Its stable distribution includes upstream prerelease
  OpenTelemetry instrumentations/exporters; this is the supported package's
  dependency set, not a claim that every transitive package is GA.
• **Image pulls**: each app has its own user-assigned managed identity with
  registry-scoped `AcrPull`; registry admin passwords are disabled. The deploying
  principal needs permission to create role assignments as well as resources.
  `LegacyRegistryPermissions` explicitly selects ACR's RBAC mode for `AcrPull`;
  switching to ABAC requires different repository roles.

Follow each sample's source-test commands first. Then, from the repository root,
run the shared HTTP smoke tests against **your local containers only**:

```bash
FLASK_URL=http://localhost:8000 \
PRODUCT_URL=http://localhost:8001 \
GATEWAY_URL=http://localhost:8080 \
python -m unittest discover -s examples/container-app/tests -p 'test_http.py' -v
```

Publish product port 8000 as host port 8001 for the direct product checks.
Unset URLs skip that sample. Stop only your product container, then test failure
handling with `GATEWAY_URL=http://localhost:8080 TEST_BACKEND_UNAVAILABLE=1`
and the same unittest command (leave `PRODUCT_URL` unset). Restart it afterward.
The tests cover real CRUD, read-only products, gateway forwarding, and sanitized
503 failures. No Azure operations or credentials are required.

Official references: [Python lifecycle](https://devguide.python.org/versions/),
[Node.js releases](https://nodejs.org/en/about/previous-releases),
[Flask](https://pypi.org/project/Flask/3.1.3/),
[Werkzeug](https://pypi.org/project/Werkzeug/3.1.9/),
[Gunicorn](https://pypi.org/project/gunicorn/27.0.1/),
[Express](https://www.npmjs.com/package/express/v/5.3.0),
[Axios](https://www.npmjs.com/package/axios/v/1.22.0),
[Application Insights](https://www.npmjs.com/package/applicationinsights/v/3.17.1),
[Microsoft OpenTelemetry 1.6.0 API and runtime support](https://pypi.org/project/microsoft-opentelemetry/1.6.0/),
[upstream release history](https://github.com/microsoft/opentelemetry-distro-python/blob/main/CHANGELOG.md),
and [Microsoft's onboarding recommendation](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).

Docker builds default to public PyPI/npm. If your environment uses an approved
anonymous mirror, pass `--build-arg PYTHON_PACKAGE_INDEX=<index-url>` or
`--build-arg NPM_CONFIG_REGISTRY=<registry-url>`. Never put credentials in build
arguments, lockfiles, `.env` files, or committed source. Regenerate the npm lock
with `npm install --package-lock-only --omit-lockfile-registry-resolved` so that
environment-specific feed/account URLs are not recorded; integrity hashes remain.

The Bicep templates use stable APIs:
[Container Apps/environments 2026-07-01](https://learn.microsoft.com/azure/templates/microsoft.app/2026-07-01/containerapps),
[Registry 2026-11-01](https://learn.microsoft.com/azure/templates/microsoft.containerregistry/2026-11-01/registries),
[Log Analytics 2026-03-01](https://learn.microsoft.com/azure/templates/microsoft.operationalinsights/2026-03-01/workspaces),
and [resource groups 2025-04-01](https://learn.microsoft.com/azure/templates/microsoft.resources/2025-04-01/resourcegroups).
Local compilation does not prove deployment success; older Bicep type bundles may
warn that the newest Registry schema is unavailable.

### Validation snapshot — 2026-12-10

The gateway image built successfully on the local ARM64 Docker engine
(Node.js 26.15.0). Both Python images were rebuilt and tested with
`--platform linux/amd64`, running Python 3.15.3. All images run as UID 1000. An approved anonymous
package mirror was used because public package-CDN TLS handshakes failed in the
test environment; no certificate checks were disabled and no versions downgraded.
`azd` defaults Container Apps image builds to AMD64; local image tests are not a
substitute for validating deployment and telemetry ingestion in Azure.

• **Source tests**: Flask 5/5, product 6/6, gateway 8/8 passed, including a real
  five-second timeout on each gateway product route. Both Python images passed
  `python -m pip check`; gateway `npm ls --omit=dev` reported no problems.
• **HTTP smoke tests**: all three suites passed against the built containers on
  dynamically assigned loopback ports. Stopping only the product container
  produced sanitized gateway 503 responses; restarting it restored 200 responses.
  The stopped/restarted passes intentionally skipped the two unrelated suites.
  Those full-stack checks initially used Python 3.14; after updating to 3.15.3,
  both Python images passed their source tests, dependency checks, and real
  Gunicorn HTTP CRUD/read-only checks again on AMD64.
• **Telemetry startup**: the installed Microsoft distro's console exporter
  emitted a real Flask request span offline. Azure export and ingestion were
  not exercised. Follow-up enabled-telemetry regressions reproduced missing
  SERVER spans before fixing framework import order. Node also required a clean,
  compatible OpenTelemetry dependency graph: its previous mixed API versions
  left a no-op provider despite passing HTTP-only tests. The repaired lock
  generates without the previous peer-resolution warnings, and the real SDK
  now exports locally captured request/dependency spans with a shared trace ID.
• **Infrastructure**: these local-only commands compiled both main templates
  and their service modules with Bicep 0.48.1:

```bash
az bicep build --file examples/container-app/simple-flask-api/infra/main.bicep --stdout
az bicep build --file examples/container-app/microservices/infra/main.bicep --stdout
```

The compiler warned `BCP081` for Registry API 2026-11-01 (types not yet present in
that local compiler bundle) and advertised a newer Bicep; no global tools were
updated. `git diff --check -- examples/container-app` passed. The repository's
offline link checker validated all three edited READMEs: 15 local links, zero
failures (run in a disposable container because the host lacked Markdown).
No Azure resource
operations, cloud deployment, image publishing, or live telemetry verification
were performed for these samples. Provision/deploy and Azure RBAC propagation
remain separate integration checks.

## Cleanup

From the sample directory:

```bash
azd down
```

Review deletion prompts and confirm that the dedicated resource group is removed.
Do not use these samples as a production baseline without additional design and tests.

[Examples index](../README.md) · [Course home](../../README.md) ·
[Container Apps documentation](https://learn.microsoft.com/azure/container-apps/) ·
[Report an issue](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->