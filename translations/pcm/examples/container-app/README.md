# Container App Deployment Examples wit AZD

Dis directory get two learning samples wit source code, Dockerfiles,
Bicep infrastructure, an `azure.yaml`. Neither one be production-hardened.

## Choose one example

| Sample | Wetin dem implement | Prerequisite |
|---|---|---|
| [Simple Flask API](../../../../examples/container-app/simple-flask-api) | Single Python CRUD API, in-memory items, health probes, HTTP scaling | Basic CLI an HTTP sabi |
| [Two-service microservices](../../../../examples/container-app/microservices) | Node.js gateway, internal read-only Python product service, telemetry an scaling | Finish di single-service sample first |

Make 30–60 minutes including setup an check. Azure provisioning times dey different.

## Prerequisites

- [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) for verification commands
- Docker wit im daemon wey dey run for building these container images
- An Azure subscription wit resource-creation permission an enough regional quota
- Bash for di shell examples, or equivalent PowerShell commands

```bash
azd version
az version
docker info
azd auth login
az login
```

Di two tools get separate login sessions. Use current stable azd; di current
release wey dem don confirm as at di time of review (2026-12-10) na 1.40.1. Claims about older minimum versions no be
guarantee say dem go compatible.

## Quick start

From di repository root:

```bash
cd examples/container-app/simple-flask-api
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

We expect: HTTP 200 wit `"status": "healthy"`. Follow di sample README to create,
read, update, an delete one item, an to check logs.

```mermaid
flowchart LR
    Code[Source + Dockerfile] --> Build[azd builds and publishes image]
    Bicep[Bicep infrastructure] --> Azure[Registry + Container Apps environment]
    Build --> Deploy[Service Bicep deploys image, ingress and probes]
    Azure --> Deploy
    Deploy --> Verify[Test endpoint + inspect logs]
```

Initial provisioning dey use public hello-world image on port 80. Di service-specific
Bicep parameter files make `azd deploy` fit replace am wit di built application image
an di correct app port/probes (8000 for Flask/product, 8080 for di gateway).
Keep these files wit dia `azure.yaml` `module` settings.

## Configuration: wetin dey change wetin

`azure.yaml` dey select source directories, languages, hosts, an deployment modules.
Container CPU/memory, ingress, probes, replica counts, an scale rules dey defined
for **Bicep**, no be random `resources`, `scale`, or `regions` service properties.

`azd env set SOME_VALUE ...` dey store value for local. E go only change one deployed
resource when parameter, environment mapping, or hook explicitly use dat
value. These examples no dey use `MAX_REPLICAS`, `SCALE_TO_ZERO_TIMEOUT`,
`CONTAINER_APP_REPLICA_TYPE`, or custom canary settings from azd environment values.
Edit di correct Bicep an run `azd up` to re-provision an deploy.

No put application source under `infra/`. `project` must point to di source
directory wey get di Dockerfile and dependency manifest.

## Monitoring an costs

- `azd monitor --logs` e dey open portal view; e no be terminal log stream.
  Use `az containerapp logs show --follow` wit di actual resource name.
- Di simple API dey write stdout logs wey Container Apps collect through/Log Analytics.
  E provisioned Application Insights resource no dey automatically instrumented.
- Di microservices gateway dey use di Node.js Application Insights SDK; di Python
  service dey use di supported Microsoft OpenTelemetry distro for Flask requests,
  supported dependencies, and application logs wen e set im connection string.
- Scale-to-zero fit reduce compute charges, but registry and log ingestion/storage
  fit still cost money. Di microservices defaults dey keep replicas running.
  Estimate your region and usage for di
  [Azure pricing calculator](https://azure.microsoft.com/pricing/calculator/).

## Advanced patterns — wetin dem no include

Na design directions dem be, no be additional local projects or copy-an-run snippets:

- **Persistent data an authentication:** replace in-memory stores an add
  Microsoft Entra ID authentication/authorization before production.
- **Blue-green/canary:** use Container Apps multiple-revision mode, revision
  labels, traffic weights, health verification, an rollback procedures.
  No `deploymentStrategy: canary` azd configuration dey for these samples.
  See [revision management](https://learn.microsoft.com/azure/container-apps/revisions).
- **Multi-region:** create separate environments an apps for Bicep an design
  global routing an data consistency. One service `regions` list no be azd
  deployment method.
- **Queue workers:** add worker source, dependencies, queue resources, one managed
  identity wit data-plane roles, an authenticated scale rule. No copy
  empty `src/worker` path an expect say e go work as project.
- **Dapr:** provision components, configure di sidecar, install di matching SDK,
  an implement state/pub-sub error handling.
- **Secrets:** use managed identity an role assignments where e possible. Just
  create one Key Vault no mean say applications get access or fit load secrets.

## Versions and local regression checks

The images dey use Node.js 26 LTS and Python 3.15. Microsoft OpenTelemetry 1.6.0
dey declare `Python >=3.10` wey no get upper bound; im PyPI classifiers now
dey list versions reach 3.14, wey no mean say dem clearly exclude 3.15.
Dem pin dependencies to stable releases wey dem verify on 2026-12-10.

• **Python APIs**: Flask 3.1.3, Werkzeug 3.1.9, and Gunicorn 27.0.1.
• **Gateway**: Express 5.3.0, Axios 1.22.0, and Application Insights 3.17.1.
  `npm ci` dey use the lockfile wey dem commit and check im integrity.
  Compatibility overrides dey keep exporter `1.0.0-beta.47` and OpenTelemetry API
  `1.9.1` for SDK's OpenTelemetry 2.x graph; exporter `beta.48` dey pull enter one
  incompatible 3.x graph. The real enabled-SDK regression guard dey protect this boundary.
• **Python telemetry**: `microsoft-opentelemetry` 1.6.0 dey replace the retired
  `opencensus-ext-azure`. Im stable distribution get upstream prerelease
  OpenTelemetry instrumentations/exporters; na the dependency set of the supported package be this
  no be claim say every transitive package don reach GA.
• **Image pulls**: each app get im own user-assigned managed identity wey get
  registry-scoped `AcrPull`; dem don disable registry admin passwords. The deploying
  principal need permission to create role assignments and resources too.
  `LegacyRegistryPermissions` dey select ACR's RBAC mode clearly for `AcrPull`;
  switching to ABAC need different repository roles.

First, follow the source-test commands for each sample. Then, from the repository root,
run the shared HTTP smoke tests against **only your local containers**:

```bash
FLASK_URL=http://localhost:8000 \
PRODUCT_URL=http://localhost:8001 \
GATEWAY_URL=http://localhost:8080 \
python -m unittest discover -s examples/container-app/tests -p 'test_http.py' -v
```

Publish product port 8000 as host port 8001 make you fit check product directly.
If URLs no dey set, that sample go skip. Stop only your product container, then test how failure
dey handled with `GATEWAY_URL=http://localhost:8080 TEST_BACKEND_UNAVAILABLE=1`
and the same unittest command (leave `PRODUCT_URL` no set). Start am again afta dat.
Di tests cover real CRUD, products wey you fit only read, gateway forwarding, and sanitized
503 failures. You no need do any Azure operations or get credentials.

Official reference dem: [Python lifecycle](https://devguide.python.org/versions/),
[Node.js release dem](https://nodejs.org/en/about/previous-releases),
[Flask](https://pypi.org/project/Flask/3.1.3/),
[Werkzeug](https://pypi.org/project/Werkzeug/3.1.9/),
[Gunicorn](https://pypi.org/project/gunicorn/27.0.1/),
[Express](https://www.npmjs.com/package/express/v/5.3.0),
[Axios](https://www.npmjs.com/package/axios/v/1.22.0),
[Application Insights](https://www.npmjs.com/package/applicationinsights/v/3.17.1),
[Microsoft OpenTelemetry 1.6.0 API and runtime support](https://pypi.org/project/microsoft-opentelemetry/1.6.0/),
[upstream release history](https://github.com/microsoft/opentelemetry-distro-python/blob/main/CHANGELOG.md),
plus [Microsoft recommendation for onboarding](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).

Docker build dey default to public PyPI/npm. If your environment dey use one approved
anonymous mirror, pass `--build-arg PYTHON_PACKAGE_INDEX=<index-url>` or
`--build-arg NPM_CONFIG_REGISTRY=<registry-url>`. No put credentials inside build
arguments, lockfiles, `.env` files, or source wey dem don commit. Generate the npm lock again
with `npm install --package-lock-only --omit-lockfile-registry-resolved` so dat
feed wey specific to the environment/account URLs no go dey recorded; integrity hashes go remain.

Bicep templates dey use stable APIs:
[Container Apps/environments 2026-07-01](https://learn.microsoft.com/azure/templates/microsoft.app/2026-07-01/containerapps),
[Registry 2026-11-01](https://learn.microsoft.com/azure/templates/microsoft.containerregistry/2026-11-01/registries),
[Log Analytics 2026-03-01](https://learn.microsoft.com/azure/templates/microsoft.operationalinsights/2026-03-01/workspaces),
plus [resource groups 2025-04-01](https://learn.microsoft.com/azure/templates/microsoft.resources/2025-04-01/resourcegroups).
Local compilation no mean say deployment go succeed; older Bicep type bundles fit
give warning say newest Registry schema no dey available.

### Validation snapshot — 2026-12-10

Dem build the gateway image well for local ARM64 Docker engine
(Node.js 26.15.0). Dem rebuild both Python images and test dem with
`--platform linux/amd64`, wey dey run Python 3.15.3. All images dey run as UID 1000. Dem use approved anonymous
package mirror because public package-CDN TLS handshakes no work for the
test environment; dem no disable certificate checks and dem no downgrade any version.
`azd` dey set Container Apps image builds to AMD64; local image tests no be
replacement for checking deployment and telemetry ingestion for Azure.

• **Test wey dem run for source**: Flask 5/5, product 6/6, gateway 8/8 pass, include one real
  timeout wey last five seconds for each gateway product route. Both Python images pass
  `python -m pip check`; gateway `npm ls --omit=dev` no report any problem.
• **HTTP smoke tests**: all three test suites pass against the containers we build on
  loopback ports wey dem assign dynamically. Stopping only the product container
  make gateway return sanitized 503 responses; when dem restart am, e return 200 responses again.
  The stopped/and restarted passes intentionally skip the two unrelated test suites.
  At first, dem use Python 3.14 for those full-stack checks; after dem update to 3.15.3,
  both Python images pass their source tests, dependency checks, and real
  Gunicorn HTTP CRUD/read-only checks again for AMD64.
• **Telemetry startup**: the console exporter for the installed Microsoft distro
  emit one real Flask request span without internet. Dem no test Azure export and ingestion.
  Dem no test am. Regression checks wey follow, with telemetry enabled, show say
  SERVER spans dey miss before dem fix the framework import order. Node still need clean,
  compatible OpenTelemetry dependency graph: the mix of API versions wey dey there before
  make the provider no do anything, even though HTTP-only tests pass. The fixed lockfile
  dey generate without the peer-resolution warnings wey dey happen before, and the real SDK
  now dey export request spans wey dem capture locally/and dependency spans wey share one trace ID.
• **Infrastructure**: these commands wey only run locally compile both main templates
  and their service modules with Bicep 0.48.1:

```bash
az bicep build --file examples/container-app/simple-flask-api/infra/main.bicep --stdout
az bicep build --file examples/container-app/microservices/infra/main.bicep --stdout
```

Di compiler warn `BCP081` for Registry API 2026-11-01 (types wey never dey inside
dat local compiler bundle) and advertise say newer Bicep dey; dem no
update any global tools. `git diff --check -- examples/container-app` pass. Di repository own
offline link checker check all di three READMEs wey dem edit: 15 local links, zero
problems (run am inside disposable container bikos di host no get Markdown).
No Azure resource
operations, cloud deployment, image publishing, or live telemetry verification
dem do for these samples. Provision/deploy and Azure RBAC propagation
still be separate integration checks.

## Cleanup

From di sample directory:

```bash
azd down
```

Check deletion prompts an confirm say di resource group wey dem dedicate don comot.
No use these samples as production baseline without more design an tests.

[Examples index](../README.md) · [Course home](../../README.md) ·
[Container Apps documentation](https://learn.microsoft.com/azure/container-apps/) ·
[Report an issue](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->