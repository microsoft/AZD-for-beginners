# Sample validation record

Review date: **December 10, 2026**. This record distinguishes executable local
applications from infrastructure scaffolds, illustrative lesson fragments, and
external projects. A successful build or mocked test does not prove deployment.

## Plan and release baseline

1. Check public release metadata and supported runtime/model lifecycles.
2. Update the four local applications and retail infrastructure where needed.
3. Run focused application tests, container builds, infrastructure validation,
   English link checks, and the strict workshop build.
4. Perform isolated Azure tests where authentication, regional quota, and network
   access permit; record blockers explicitly.
5. Review the diff for credentials before submitting the pull request.

The current stable azd release is
[1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
The dev container pins this core CLI version; the `azd:0` feature tag is a
separate version. The Foundry bundle's minimum core version, **1.37.0**, remains
a minimum, not a claim that it is the latest release.

Release 1.40.2 preserves quotes, backslashes, and newlines during Bicep/Terraform
environment substitution. Rerun `azd pipeline config` for existing pipelines
and review regenerated variable handling. Extension-provider support in
`azd infra generate` is **preview**, not a requirement for these samples.

| Dependency | Current release checked | Upstream source |
|---|---|---|
| Python | 3.15.3 in tested application images | [Python downloads](https://www.python.org/downloads/) |
| Node.js | 26 LTS | [Node.js releases](https://nodejs.org/en/about/previous-releases) |
| Flask | 3.1.3 | [PyPI](https://pypi.org/project/Flask/) |
| Werkzeug | 3.1.9 | [PyPI](https://pypi.org/project/Werkzeug/) |
| Gunicorn | 27.0.1 | [PyPI](https://pypi.org/project/gunicorn/) |
| pyodbc | 5.5.0 | [PyPI](https://pypi.org/project/pyodbc/) |
| OpenAI Python | 3.66.0 | [PyPI](https://pypi.org/project/openai/) |
| Azure Identity | 1.27.1 | [PyPI](https://pypi.org/project/azure-identity/) |
| Microsoft OpenTelemetry distro | 1.6.0 | [PyPI](https://pypi.org/project/microsoft-opentelemetry/) |
| Express | 5.3.0 | [npm](https://www.npmjs.com/package/express) |
| Axios | 1.22.0 | [npm](https://www.npmjs.com/package/axios) |
| Application Insights Node | 3.17.1 | [npm](https://www.npmjs.com/package/applicationinsights) |

Registry metadata is not installation proof. The first dependency install used
an index missing recent OpenAI versions. Public PyPI listed 3.66.0, but its wheel
metadata/download endpoint failed a TLS handshake from the validation host.
The same **3.66.0 official GitHub release tag** installed successfully and passed
`pip check`, six mocked regressions, and live inference. No certificate checks
were disabled. The standard PyPI installation path remains dependent on your
network's access to the package CDN.

## Application and infrastructure matrix

| Sample | Scope | Validation status |
|---|---|---|
| [Flask API](../../../examples/container-app/simple-flask-api) | In-memory CRUD application | Python 3.15 AMD64 image, focused CRUD regressions, real local and deployed CRUD HTTP, dependency consistency, Bicep, azd preview, and full Azure deployment pass |
| [Microservices](../../../examples/container-app/microservices) | Gateway and read-only product API | Node 26/Python 3.15 images, focused regressions, real HTTP/failure-recovery, Bicep, Azure previews/deployments, actual server-request ingestion, and three cross-service correlated operations pass |
| [Database](../../../examples/database-app) | Flask, ODBC, Azure SQL, App Service | 26 container regressions, native ODBC 18, non-root Gunicorn, Bicep/schema, Azure preview and West US 3 deployment pass. Two bootstrap runs, fresh-connection verification of five persisted products and the correct SQL identity, and actual managed-identity HTTP reads pass |
| [Chat](../../../examples/azure-openai-chat) | Local CLI, passwordless Foundry project/model | Six regressions, dependency consistency, Bicep, Azure template validation, azd 1.40.2 preview/package/provision, live inference, and conversation history pass |
| [Retail](../../../examples/retail-multiagent-arm-template) | Infrastructure and hello-world placeholders | Standard/single-region West US 3 deployment and both placeholder HTTP checks pass. Follow-up: 11 model/response/privacy regressions and real inventory/embedding inference pass; complete multi-region provisioning remains blocked as detailed below |

The chat default `gpt-6.1-sol` (`2026-09-29`) and retail inventory default
`gpt-5.4-mini` (`2026-03-17`) were listed as `GenerallyAvailable` in the East US 2
catalog. Retail embeddings use `text-embedding-3-small` version `1`, not the legacy
Ada embedding model. This is a dated observation, not a promise of availability
in every region or subscription. Check each region independently and exclude
deprecated/retired versions before provisioning.

The new dedicated Foundry account/project/model provisioned successfully. Actual
passwordless v1 inference returned the requested word with 31 reported tokens;
a second request correctly used prior conversation context. The account reports
`disableLocalAuth: true`. No API key was retrieved or saved.

The retail test demonstrates why successful ARM validation and model quota are
not capacity reservations: East US 2 Search returned `InsufficientResourcesAvailable`.
The failed operation was inspected. With explicit user approval, a separate
West US 3 standard/single-region test then provisioned successfully. Both tests'
placeholder endpoints were checked, and the complete retry's Search resource
reported successful standard-tier provisioning. Those initial tests did not
validate multi-region provisioning, inventory/embedding inference, or a working
agent application. The follow-up below adds actual inventory and embedding calls
but does not claim a working agent application.

The full default model gate also caught real configuration defects: the current
inventory model was absent in West US 2, and the selected regional embedding SKU
was absent in France Central. The defaults now use West US 3 for inventory and
`GlobalStandard` for embeddings. All four default model/version/SKU and aggregate
quota checks pass across the three configured regions. Global processing does
not imply residency in the account's region.

The telemetry update is behavioral, not just a dependency bump: SDKs must start
before importing their web frameworks. Node's OpenTelemetry transitive graph
also needed the documented compatible API/exporter overrides; blindly mixing
provider generations produced no-op tracing. Real SDK span regressions now cover
this, and rebuilt Azure images emitted both services' server spans with shared
operation IDs. The simple Flask sample remains stdout-only; an Insights resource
does not automatically instrument that application.

The SQL cloud test found two defects that mocked reads did not expose. The
database user must map to the managed identity's **client ID**, and the ODBC
connection must own a single transaction with an explicit commit. A nested
`BEGIN TRANSACTION` previously logged success without persisting the schema,
seed rows, or user. Stateful regressions now cover commit and rollback.
The rebuilt image completed bootstrap twice; a new administrator connection
then verified exactly five persisted rows and the client-ID SQL user. The
deployed app's managed identity returned the expected health response, five
products with exact JSON fields and prices, matching product detail, and a
correct missing-product 404. SQL Entra-only authentication is enabled and
registry administrator authentication is disabled.

The first SQL region returned `ProvisioningDisabled`; an explicitly approved
West US 3 retry succeeded. The validation host's HTTPS proxy address also
differed from its SQL connection address. Only the exact SQL-observed client
address was allowed for bootstrap; no token, address, or raw connection error
was published.

The dedicated Foundry resources are retained at the user's request and can
continue to incur charges. Cleanup of all six other test resource groups was
authorized and submitted. All six original temporary groups are now confirmed
absent, including the previously pending microservices group. The follow-up
retail resources were initially retained for review; their separately approved
cleanup is now complete and the group's absence has been verified. The unused
fallback group is also confirmed absent. The dedicated chat Foundry resources
remain retained. No unrelated resource groups were targeted.

## Follow-up coverage and safe deployment plans

The follow-up uses generated test text and clean public source, not private
application data. Public evidence includes package versions, public commit IDs,
checks and outcomes; it excludes credentials, private endpoints, account and
resource identifiers, raw environment dumps, model text, and vector values.

Builds and local tests are separate from cloud deployment. The five external
deployment plans below are **not executed or approved for provisioning**; each
requires fresh service availability, quota, permissions and privacy checks.

### Actual retail inventory and embedding calls

An isolated multi-region attempt created an inventory deployment in West US 3
and an embedding deployment in France Central. The inventory model correctly
answered a made-up product/SKU question with a completed response and positive
token usage. The embedding model returned two uniquely indexed, finite, nonzero
vectors of **1,536 dimensions**, with positive usage. Both calls used short-lived
Entra tokens in process memory; no API key was retrieved.

The standard East US 2 scaffold still encountered Search capacity failure after
successful ARM validation and a create-only preview. An explicitly approved
West US 3 fallback was then blocked by a service-side provisioning restriction;
it created no fallback group. Further provisioning attempts stopped. Azure
support must resolve that restriction; changing identities, regions or APIs is
not a workaround.

At the user's request, both original ARM orchestrations were cancelled and
confirmed `Canceled`. Completed follow-up resources were initially retained
for review. The user subsequently approved deletion of only the remaining
retail validation group and explicitly kept the dedicated chat Foundry group.
The retail deletion completed and a subsequent explicit existence check confirms
the group is absent. The retained Foundry group remains present; all six original
temporary groups and the unused fallback group were also checked and are absent.
The final check was read-only: no deletion was resubmitted, no soft-deleted items
were purged, and no additional provisioning was attempted. Retained Foundry
resources can still incur charges; billing records for deleted resources can lag.

New primary/grader account creation and a complete multi-region scaffold remain
**not certified**. The retained chat Foundry deployment was not targeted.

The reusable [synthetic smoke checker](../../../examples/retail-multiagent-arm-template/verify_inference.py)
requires all four deployments and fails if any is missing. Its response,
embedding-shape, HTTPS destination, redirect refusal, and error-redaction checks
are covered by the retail test suite. An HTTP success without completed expected
text, positive usage, or the required vector shape is not a pass.

### Complete dev-container image build

The full features image builds successfully on **Python 3.15 Bookworm**. The
Trixie attempt exposed two setup defects: the Docker feature required the
Docker CE selection (`moby: false`), and the distro's Azure CLI package had
broken `monitor` and `rdbms` imports. Bookworm installs Microsoft's Azure CLI
package with its own Python environment; the CLI and application do not need
the same interpreter version. Optional Node package installation was also
adjusted to avoid an unnecessary failing npm registry path.

The completed image was
`sha256:903a6ae5a5f692894b1ff01ba1e3997f7fb2632aea9f5402eee15a22ef290a8b`.
It reports application Python **3.15.2**, Azure CLI **2.94.1**, and the CLI's
packaged Python **3.14.10**. The dev-container image's Python patch differs from
the separately tested 3.15.3 application images; a matching minor-version tag
does not imply an identical patch release.

The **default post-create command still fails on this validation network's
public PyPI file-host TLS handshake**. With an explicitly selected,
certificate-verified public mirror, post-create and strict workshop compilation
pass. In that run, `az monitor --help`, MySQL help and actual Bicep compilation
also pass. The mirror is opt-in, not baked into the default configuration; see
the [dev-container guide](../docs/chapter-01-foundation/dev-containers.md).
No certificate verification was disabled.

Builds used an exported public checkout without Git/cloud state, user profiles,
SSH agents, registry authentication, private environment files, or a mounted
host Docker socket. No privileged container was run. Docker feature installation
and client tooling are covered; privileged Docker-in-Docker daemon behavior and
VS Code/Codespaces interactive startup are **not** certified by these checks.

### External source pins and validation scope

The external follow-up uses these exact public commits, not a moving branch.
The denominator is **20 deployable application units**: separate declared
services count separately, while a combined API/frontend image counts once.
Source compilation, container-image creation, local HTTP smoke, and Azure
deployment are different evidence levels; none substitutes for the next.

| External repository | Archived | Units | Pinned public commit |
|---|---|---:|---|
| todo-nodejs-mongo | Yes | 2 | [16695b06631a](https://github.com/Azure-Samples/todo-nodejs-mongo/tree/16695b06631a166eb5dc90ea2f0d52b917578013) |
| todo-csharp-sql | Yes | 2 | [e75277cfae02](https://github.com/Azure-Samples/todo-csharp-sql/tree/e75277cfae02bcae40b6d92d7c3e409163aeef4e) |
| todo-csharp-sql-swa-func | Yes | 2 | [1819829b1ca8](https://github.com/Azure-Samples/todo-csharp-sql-swa-func/tree/1819829b1ca8ee89c3e531d51b2f25d130fbd592) |
| todo-python-mongo-swa-func | Yes | 2 | [693242134bb8](https://github.com/Azure-Samples/todo-python-mongo-swa-func/tree/693242134bb817a92fceacfd9866400f62843142) |
| container-apps-store-api-microservice | No | 3 | [ac6a0a4f8ba9](https://github.com/Azure-Samples/container-apps-store-api-microservice/tree/ac6a0a4f8ba9da0a089babf116ecbf41554c1ae7) |
| get-started-with-ai-chat | No | 1 | [c7db5d671c90](https://github.com/Azure-Samples/get-started-with-ai-chat/tree/c7db5d671c90e6a8ba8b6441697a48dc15023e99) |
| get-started-with-ai-agents | No | 1 | [abf8f3dabb2c](https://github.com/Azure-Samples/get-started-with-ai-agents/tree/abf8f3dabb2c30c004e9851dde0dc10f98aee6b3) |
| azure-search-openai-demo | No | 1 | [6ea003962ea1](https://github.com/Azure-Samples/azure-search-openai-demo/tree/6ea003962ea1bd3569eaf0c7d78bc5a111da9219) |
| contoso-chat | Yes | 1 | [028921fe3209](https://github.com/Azure-Samples/contoso-chat/tree/028921fe3209db3216075d34ced6c109de132533) |
| java-on-aca | No | 5 | [1d28e490dab3](https://github.com/Azure-Samples/java-on-aca/tree/1d28e490dab382de297c1e676a5142ca5bafb159) |

Archived sources remain historical references regardless of whether a build
succeeds. The five plans below apply only to maintained references and do not
authorize cloud execution or changes to their upstream code.

**Eleven of 20 unit-level checks completed:** four container images, two C# API
Release compilations, and five Java module builds/tests (seven tests passed).
Only the Go image used the default package path; the other three successful
images used an explicit public Python mirror. Both C# APIs required the
alternate official NuGet v2 endpoint. These are not eleven end-to-end application
or Azure deployment passes. The Search result covers its backend image, not
frontend packaging or deployment hooks.

The other **nine units did not complete**. Default Python downloads failed
public file-host TLS; npm still produced internal install errors or failed TLS
with certificate verification enabled and TLS 1.2 selected. An npm exit code of
zero was not accepted as success when required build tools were missing.
The archived Python todo API also has an independent test-dependency defect:
its declared requirements omit `httpx`, so test collection failed before any
test or database action.

### External unit-level build evidence

Source paths below are relative to the pinned public repositories. Language
commands ran inside disposable Linux containers, in the listed directories;
Java commands ran from the repository root. Image rows refer to
`docker build -f Dockerfile .` from the listed public context, using an
empty-auth Docker client configuration without mounting its socket into a
container. No upstream application code changed. Python Dockerfile copies used
only a package-transport adjustment.
The external sources' declared SDK/base/runtime versions were tested, not
modernized or certified against this course's current local release baseline.

| Unit | Source path | Command and outcome |
|---|---|---|
| Node todo web | `src/web` | `npm ci --include=dev`: exit 0 with npm internal exit-handler error; `npm run build`: exit 127, missing `tsc` |
| Node todo API | `src/api` | Same install outcome; `npm run build`: exit 127, missing prebuild `eslint` |
| C# SQL API | `src/api` | `dotnet restore Todo.Api.csproj --configfile /workspace/NuGet.Config` and `dotnet build Todo.Api.csproj -c Release --no-restore`: both exit 0, two nullable warnings |
| C# SQL web | `src/web` | `npm ci --include=dev`: exit 0 with internal error; `npm run build`: exit 127, missing `tsc` |
| C# Function API | `src/api` | Same explicit-config restore: exit 0; `dotnet build Todo.Api.csproj -c Release -p:RestoreSources=https://www.nuget.org/api/v2/`: exit 0, including generated WorkerExtensions restore |
| C# Function web | `src/web` | `npm ci --include=dev`: exit 0 with internal error; `npm run build`: exit 127, missing `tsc` |
| Python todo API | `src/api` | Default Docker build: PyPI TLS failure. Mirror-backed `pip install -r requirements.txt -r requirements-test.txt`: exit 0; `pytest -s -q tests`: exit 4 during import, missing `httpx`. No successful mirror-backed image build |
| Python todo web | `src/web` | `npm ci --include=dev`: exit 0 with internal error; `npm run build`: exit 127, missing `tsc` |
| Store Node | `node-service` | Dockerfile build: exit 1 at `npm install`; no image |
| Store Python | `python-service` | Mirror-backed Dockerfile copy build: exit 0 |
| Store Go | `go-service` | Default Dockerfile build: exit 0; network-isolated local `GET /inventory?id=smoke` returned the expected stock response |
| AI Chat combined image | `src` | Mirror-backed Dockerfile copy: exit 1 at NodeSource/APT setup after Python dependencies. Separate pnpm bootstrap failed strict TLS; frontend build not reached |
| AI Agents combined image | `src` | Same image-build stage and pnpm-bootstrap failures; frontend build not reached |
| Search backend image | `app/backend` | Mirror-backed Dockerfile copy build: exit 0; frontend, tests, hooks and cloud smoke not run |
| Contoso Chat API image | `src/api` | Mirror-backed Dockerfile copy build: exit 0; no inference/evaluation |
| Java API gateway | `src/spring-petclinic-api-gateway` | `mvn -B -f src/pom.xml -pl spring-petclinic-api-gateway -am test`: exit 0, four tests |
| Java customers | `src/spring-petclinic-customers-service` | Same Maven command with `-pl spring-petclinic-customers-service`: exit 0, one test |
| Java vets | `src/spring-petclinic-vets-service` | Same Maven command with `-pl spring-petclinic-vets-service`: exit 0, one test |
| Java visits | `src/spring-petclinic-visits-service` | Same Maven command with `-pl spring-petclinic-visits-service`: exit 0, one test |
| Java chat-agent | `src/spring-petclinic-chat-agent` | Same Maven command with `-pl spring-petclinic-chat-agent`: exit 0; no tests reported or model invoked |

The five todo frontends/APIs that failed npm compilation used
`npm ci --include=dev` with `NODE_OPTIONS=--tls-max-v1.2` and strict SSL still
enabled. The shared `npm install -g pnpm@10.6.0` attempt for the two AI
quickstarts exited 1 on a TLS handshake alert. Syntax checks and completed
dependency installs are not counted as successful application builds.

The alternate Python source was
`https://pypi.tuna.tsinghua.edu.cn/simple`, selected explicitly with
`--index-url` in clean build workspaces, never a permanent host setting.
Certificate verification remained enabled. A public mirror is a separate
package-supply trust decision, not a way to send private dependencies or
application data; use an organization-approved source for your own work.

Both C# builds used .NET 8 SDK containers and an ephemeral `/workspace/NuGet.Config`
whose package-source list contained only `https://www.nuget.org/api/v2/`.
The Function build also passed that source explicitly for its generated
WorkerExtensions restore. These temporary settings were not committed upstream.
Successful compilation of archived sources is not a runtime-support endorsement.

No external AZD hooks, cloud deployments, model calls, shared-database mutations
or privileged runtime tests were run. Java compilation/tests do not certify its
container images or services. The Go HTTP smoke is the only external service
runtime smoke here; the remaining successful checks are builds/tests only.

### External deployment plan: Container Apps Store API

Use a new dedicated group in a separately approved region. The baseline needs
a private registry, one Container Apps environment, three services, Log Analytics,
Application Insights, Cosmos DB, an orders database/container and Dapr state.
The Cosmos container has autoscale maximum 4,000 RU/s. Disable optional API
Management for the first test rather than accepting its Bicep default.

Before provisioning, resolve the upstream registry username/password parameters
and Cosmos-key-based state component. Prefer scoped managed-identity registry
pulls and supported Entra-based Dapr state access. Do not write credentials to a
parameter file or silently modify the external template and call it validated.
This plan needs a separately reviewed passwordless configuration before approval.
Then build/push the three images, validate the reviewed template and preview,
deploy, and test `/`, `/inventory?id=smoke`, and explicitly approved synthetic
order writes/reads. Keep all resources until user review; delete only the exact
dedicated group after separate cleanup approval.

### External deployment plan: AI Chat quickstart

Use a new group and AI project, not the retained course project. The upstream
baseline includes an AI account/project and chat deployment, Storage, registry,
monitoring, Container Apps environment/app, workload identity and role grants.
Search is optional and off by default. Check the upstream model/version/capacity
against the current regional catalog rather than assuming its defaults remain
appropriate.

Review the `preup` environment validation and `postdeploy` scripts before running
`azd up`. Confirm the region, model quota, role-assignment permissions and
keyless workload access; keep GenAI content recording disabled. After template
validation/preview and explicit deployment approval, test the UI root and a
synthetic `/chat` request with completed output. Retain the new resources until
review; cleanup requires exact-group approval, including soft-delete behavior.

### External deployment plan: AI Agents quickstart

Use another new group/project in a region permitted by the pinned Bicep
(`eastus`, `eastus2`, `swedencentral`, `westus`, or `westus3`), subject to current
agent/model availability. The baseline has an AI account/project, model,
Storage, registry, monitoring, one Container Apps environment/app, workload
identity and role grants. Optional Search and embeddings are off by default.
Parameter-file and Bicep fallback model settings differ; resolve them explicitly.

Review all AZD hooks, disable message-content tracing, validate the chosen
model/version/SKU/capacity and prepare a create-only preview before approval.
Then provision/deploy with the reviewed `azd up` flow, test `/`, and exercise
the sample's `/agent` endpoint with synthetic inputs. Agent evaluation or
red-team workflows are separate, billable operations, not automatic smoke
checks. Retain resources and any synthetic test state until review; cleanup
needs separate exact-group authorization.

### External deployment plan: Search + OpenAI demo

First choose the hosting target: the pinned Bicep defaults to App Service with a
B1 plan, despite Container Apps wording in its README. The initial plan is one
new B1 plan/Web App, Basic Search, OpenAI chat/embedding deployments, Storage and
monitoring. Keep optional Speech, Cosmos history, evaluation and cloud ingestion
off. Explicitly select current model names, versions, deployment names, SKUs and
capacities; its environment substitutions are not validated deployment defaults.

Review AZD hooks and indexing behavior, use generated documents only, and confirm
Entra roles for the app's Search/OpenAI/Storage access. After regional checks,
validation/preview and deployment approval, run the reviewed `azd up`, verify
`/`, and check a synthetic `/chat` response with expected citations. Never place
private documents in the seed-data directory. Search can incur charges even
after an interrupted deployment. Retain the dedicated group for review and
request exact-scope cleanup approval later.

### External deployment plan: Java on Container Apps

Use a new dedicated group in an upstream-permitted region. The baseline has a
registry, identities, VNet/subnet, Container Apps environment, three managed Java
components, five app services, MySQL Flexible Server/database, monitoring and
OpenAI. Database defaults are Burstable B1ms, 20 GB, seven-day backup and no HA.
Review the legacy embedding default and dated images against current lifecycle
and image support before choosing a deployment configuration.

Resolve a second mismatch first: the parameters select dated prebuilt MCR
images, while `azure.yaml` describes source builds and its custom `up` workflow
only provisions. Choose prebuilt versus source-built images explicitly; neither
path is certified by a Maven build. Also resolve the administrator-password
bootstrap and broad Azure-services database firewall rule before approval.
Prefer passwordless database/bootstrap access where supported; no password
file or secret-bearing command line is authorized by this plan. After those
decisions, review hooks, validate/preview, deploy the selected image path, and
test the gateway plus read-only Petclinic routes. A synthetic chat-agent call is
a separate model check. Retain everything for review; later cleanup must be
limited to the specifically authorized group, not reused external resources.

## Documentation and coverage boundaries

The existing link-checker unit suite passes, and the strict MkDocs workshop build
passes after restoring `requirements-dev.txt` in an isolated environment.
The final offline English check reports **67 files, 725 local links, zero failures**;
its 272 external URLs are inventoried, not fetched.

English chapters contain partial Bicep/YAML/Python integration fragments, manual
commands, and independently maintained external templates. They are **not all
standalone runnable applications**. Do not execute every fenced block as a script
or describe external projects as verified by these local tests. Existing dated
November reviews remain historical evidence, not newly executed December tests.

The initial audit's fence inventory of the root README, English chapters,
resources, and workshop found **42 Python blocks**, all parseable by Python 3.13's
`ast.parse`. This checks
syntax only, not imports, service compatibility, missing surrounding application
code, credentials, or runtime behavior. The same inventory includes 105 Bicep
fragments, 59 YAML blocks, and 474 plain Bash blocks; they were not mass-executed.
The Bash setup/retail scripts and PowerShell setup script pass syntax checks.
The initial audit did not build the dev-container image/features end-to-end;
follow-up results distinguish an image build from working tools and post-create
execution.

Generated `translations/` and `translated_images/` are not edited.
No live credentials, environment dumps, account identifiers, or connection
strings belong in this validation record.

All ten external repositories linked by the examples index resolve. Five are
archived: the four `todo-*` links and `contoso-chat`. They are now explicitly
historical references; the root quick start uses the maintained local Flask API.
The pinned build evidence above does not establish that the five maintained
external applications deploy or run end-to-end.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->