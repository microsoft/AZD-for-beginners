# Sample validation record

Date wey dem review am: **December 10, 2026**. Dis record dey distinguish executable local
applications from infrastructure scaffolds, illustrative lesson fragments, and
external projects. Successful build or mocked test no prove say deployment don happen.

## Plan and release baseline

1. Check public release metadata and supported runtime/model lifecycles.
2. Update the four local applications and retail infrastructure where e need am.
3. Run focused application tests, container builds, infrastructure validation,
   English link checks, and the strict workshop build.
4. Do isolated Azure tests where authentication, regional quota, and network
   access allow am; record blockers clearly.
5. Check the diff for credentials before you submit the pull request.

The current stable azd release na
[1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
The dev container pin dis core CLI version; the `azd:0` feature tag na
separate version. The Foundry bundle minimum core version, **1.37.0**, na
minimum, no be claim say na the latest release.

Release 1.40.2 dey preserve quotes, backslashes, and newlines during Bicep/Terraform
environment substitution. Run am again `azd pipeline config` for existing pipelines
and review the variables handling wey regenerate. Extension-provider support for
`azd infra generate` na **preview**, no be requirement for these samples.

| Dependency | Current release wey dem check | Upstream source |
|---|---|---|
| Python | 3.15.3 for the application images wey dem test | [Python downloads](https://www.python.org/downloads/) |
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

Registry metadata no be proof say dem install am. The first dependency install use
index wey no get recent OpenAI versions. Public PyPI show 3.66.0, but the wheel
metadata/download endpoint fail TLS handshake from the validation host.
The same **3.66.0 official GitHub release tag** install well and pass
`pip check`, six mocked regressions, and live inference. Nobody disable certificate checks
The standard PyPI installation path still depend on your
network access to the package CDN.

## Application and infrastructure matrix

| Sample | Scope | Validation status |
|---|---|---|
| [Flask API](../../../examples/container-app/simple-flask-api) | In-memory CRUD application | Python 3.15 AMD64 image, focused CRUD regressions, real local and deployed CRUD HTTP, dependency consistency, Bicep, azd preview, and full Azure deployment all pass |
| [Microservices](../../../examples/container-app/microservices) | Gateway and read-only product API | Node 26/Python 3.15 images, focused regressions, real HTTP/failure-recovery, Bicep, Azure previews/deployments, actual server-request ingestion, and three cross-service correlated operations all pass |
| [Database](../../../examples/database-app) | Flask, ODBC, Azure SQL, App Service | 26 container regressions, native ODBC 18, non-root Gunicorn, Bicep/schema, Azure preview and West US 3 deployment all pass. Two bootstrap runs, fresh-connection verification of five saved products and the correct SQL identity, and actual managed-identity HTTP reads all pass |
| [Chat](../../../examples/azure-openai-chat) | Local CLI, passwordless Foundry project/model | Six regressions, dependency consistency, Bicep, Azure template validation, azd 1.40.2 preview/package/provision, live inference, and conversation history all pass |
| [Retail](../../../examples/retail-multiagent-arm-template) | Infrastructure and hello-world placeholders | Standard/single-region West US 3 deployment and both placeholder HTTP checks all pass. Follow-up: 11 model/response/privacy regressions and real inventory/embedding inference pass; complete multi-region provisioning still blocked as we explain below |

The chat default `gpt-6.1-sol` (`2026-09-29`) and the retail inventory default
`gpt-5.4-mini` (`2026-03-17`) dem list as `GenerallyAvailable` for the East US 2
catalog. Retail embeddings dey use `text-embedding-3-small` version `1`, no be the old
Ada embedding model. Na observation for dis date, no be promise say e dey available
for every region or subscription. Check each region separately and exclude
deprecated/retired versions before provisioning.

The new dedicated Foundry account/project/model provision successfully. Actual
passwordless v1 inference return the requested word with 31 tokens reported;
the second request correctly use context from the earlier conversation. The account report
`disableLocalAuth: true`. Nobody retrieve or save API key.

The retail test show why successful ARM validation and model quota no be
capacity reservations: East US 2 Search return `InsufficientResourcesAvailable`.
Dem inspect the failed operation. With clear user approval, a separate
West US 3 standard/single-region test then provision successfully. Dem check the placeholder endpoints for both tests, and the Search resource from the complete retry
report successful standard-tier provisioning. Those first tests no
check multi-region provisioning, inventory
embedding inference, or whether a/agent application dey work. The follow-up below add real inventory and embedding calls
but e no claim say agent application dey work.
The full default model gate also catch real configuration faults: the current

inventory model no dey West US 2, and the selected regional embedding SKU
no dey France Central. The defaults now use West US 3 for inventory and
for embeddings. All four default model
`GlobalStandard` version/SKU and total/quota checks pass across the three configured regions. Global processing no
mean say data dey stay inside the account region.
The telemetry update change behavior, no be only dependency bump: SDKs must start

before importing their web frameworks. Node OpenTelemetry transitive graph
also need the documented compatible API
exporter overrides; mixing dem anyhow/provider generations produce no-op tracing. Real SDK span regressions now cover
dis, and rebuilt Azure images send both services' server spans with shared
operation IDs. The simple Flask sample still only use stdout; an Insights resource
no automatically instrument that application.
The SQL cloud test find two faults wey mocked reads no show. The

database user must map to the managed identity
client ID **and the ODBC**, connection must handle one transaction with explicit commit. A nested
previously log success without saving the schema,
`BEGIN TRANSACTION` seed rows, or user. Stateful regressions now cover commit and rollback.
The rebuilt image complete bootstrap two times; a new administrator connection
then verify exactly five saved rows and the client-ID SQL user. The
deployed app managed identity return the expected health response, five
products with exact JSON fields and prices, matching product detail, and a
correct 404 for missing product. SQL Entra-only authentication dey enabled and
registry administrator authentication dey disabled.
The first SQL region return

; retry for West US 3 wey dem explicitly approve succeed. `ProvisioningDisabled`The validation host HTTPS proxy address also
no be the same as its SQL connection address. Only the exact client
address wey SQL observe get permission for bootstrap; nobody publish token, address, or raw connection error
.
The dedicated Foundry resources remain as user request, and fit still cost money.

Dem authorize and submit cleanup of the other six test resource groups.
Dem don confirm say all six original temporary groups no dey again,
including the microservices group wey still dey pending before. Dem first keep the follow-up
retail resources for review; dem don complete the cleanup wey dem approve separately
and verify say the group no dey. Dem also confirm say the unused
fallback group no dey again. The dedicated chat Foundry resources
still dey. Dem no target any unrelated resource groups.
Follow-up coverage and safe deployment plans

## The follow-up use generated test text and clean public source, no private

application data. Public evidence include package versions, public commit IDs,
checks and results; e leave out credentials, private endpoints, account and
resource identifiers, raw environment dumps, model text, and vector values.
Builds and local tests no be the same as cloud deployment. The five external

deployment plans below
dem never run or approve for provisioning **each one**; need fresh service availability, quota, permissions and privacy checks.
Real retail inventory and embedding calls

### An isolated multi-region attempt create inventory deployment for West US 3

and embedding deployment for France Central. The inventory model correctly
answer a made-up product
SKU question with completed response and positive/token usage. The embedding model return two vectors wey get unique index, finite, and no be zero
with
1,536 dimensions **and positive usage. Both calls use short-lived**, Entra tokens for process memory; nobody retrieve API key.
The standard East US 2 scaffold still hit Search capacity failure after

successful ARM validation and a create-only preview. Dem then block the West US 3 fallback wey dem explicitly approve because of service-side provisioning restriction;
e no create any fallback group. Dem stop further provisioning attempts. Azure
support must fix that restriction; changing identities, regions or APIs no be
workaround.
As user request, dem cancel both original ARM orchestrations
and confirm am

. Dem first keep the completed follow-up resources
for review. Later, the user approve deletion of only the remaining `Canceled`retail validation group and clearly keep the dedicated chat Foundry group.
The retail deletion finish, and a later explicit existence check confirm
say the group no dey. The kept Foundry group still dey; dem also check all six original
temporary groups and the unused fallback group, and confirm say dem no dey.
The final check na read-only: dem no submit deletion again, no purge soft-deleted items,
and no try any more provisioning. Kept Foundry
resources fit still cost money; billing records for deleted resources fit take time to update.
New primary
grader account creation and complete multi-region scaffold no

get certification/Dem no target the kept chat Foundry deployment.
**The reusable**. synthetic smoke checker

need all four deployments and fail if any one no dey. E check the response, [embedding shape, HTTPS destination, redirect refusal, and error redaction](../../../examples/retail-multiagent-arm-template/verify_inference.py)
as part of the retail test suite. HTTP success without the expected completed
text, positive usage, or required vector shape no count as pass.
Complete dev-container image build
The full features image build successfully on

### Python 3.15 Bookworm

The **Trixie attempt show two setup faults: the Docker feature need the**. Docker CE selection
, and the distro Azure CLI package get
broken (`moby: false`)and
imports. Bookworm install Microsoft Azure CLI `monitor` package with its own Python environment; the CLI and application no need `rdbms` to use the same interpreter version. Dem also adjust optional Node package installation
to avoid an npm registry route wey dey fail for no good reason.
The image wey dem complete
E report application Python

Azure CLI
`sha256:903a6ae5a5f692894b1ff01ba1e3997f7fb2632aea9f5402eee15a22ef290a8b`.
and the CLI **3.15.2**, packaged Python **2.94.1**, The dev-container image Python patch different from
the separately tested 3.15.3 application images; tag wey get the same minor version **3.14.10**. no mean say na the same patch release.
The
default post-create command still fail because public PyPI file-host TLS handshake no work for this validation network

With public mirror wey dem select clearly and verify certificate, post-create and strict workshop compilation **pass. For that run,
, MySQL help and actual Bicep compilation**. also pass. Dem must choose the mirror; e no dey inside the default configuration. See
the
dev-container guide `az monitor --help`Nobody disable certificate verification.
Builds use exported public checkout without Git
cloud state, user profiles, [SSH agents, registry authentication, private environment files, or mounted](../docs/chapter-01-foundation/dev-containers.md).
host Docker socket. Dem no run any privileged container. Docker feature installation

and client tooling dey covered; privileged Docker-in-Docker daemon behavior and/VS Code
Codespaces interactive startup no
get
certification from these checks.
External source pins and validation scope/The external follow-up use these exact public commits, no moving branch. **The default post-create command still fail because public PyPI file-host TLS handshake no work for this validation network.** With public mirror wey dem select clearly and verify certificate, post-create and strict workshop compilation pass.

### Builds use exported public checkout without Git cloud state, user profiles, SSH agents, registry authentication, private environment files, or mounted host Docker socket.

The external follow-up use these exact public commits, no moving branch.
Denominator na **20 deployable application units**: wey dem declare separately
services count separately, but combined API/and frontend image count as one.
Source compilation, container-image creation, local HTTP smoke test, and Azure
deployment na different levels of evidence; one no fit replace the next one.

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

Archived source code still be historical references, whether build
succeed or not. The five plans wey dey below apply only to maintained references, and dem no
give permission to run cloud operations or change their upstream code.

**Eleven out of 20 unit-level checks don complete:** four container images, two C# API
release compilations, and five Java module build/tests (seven tests pass).
Na only Go image use the default package path; the other three successful
images use explicit public Python mirror. Both C# APIs need the
alternative official NuGet v2 endpoint. These no be eleven end-to-end application
or Azure deployment passes. The Search result cover its backend image, no be
frontend packaging or deployment hooks.

The other **nine units no complete**. Default Python downloads fail
public file-host TLS; npm still get internal install errors or fail TLS
when certificate verification dey on and TLS 1.2 dey selected. We no accept npm exit code
zero as success when required build tools no dey there.
The archived Python todo API get separate test-dependency problem too:
its declared requirements no include `httpx`, so test collection fail before any
test or database action happen.

### External unit-level build evidence

Source paths wey dey below relate to the pinned public repositories. Language
commands run inside disposable Linux containers, for the directories wey dem list;
Java commands run from repository root. Image rows refer to
`docker build -f Dockerfile .` from the public context wey dem list, using an
empty-auth Docker client configuration, without mounting its socket inside a
container. No upstream application code change. Python Dockerfile copies use
only package-transport adjustment.
The external sources' declared SDK/base/runtime versions na wetin dem test, dem no
modernize am or certify am against this course current local release baseline.

| Unit | Source path | Command and result |
|---|---|---|
| Node todo web | `src/web` | `npm ci --include=dev`: exit 0 with npm internal exit-handler error; `npm run build`: exit 127, missing `tsc` |
| Node todo API | `src/api` | Same install result; `npm run build`: exit 127, missing prebuild `eslint` |
| C# SQL API | `src/api` | `dotnet restore Todo.Api.csproj --configfile /workspace/NuGet.Config` and `dotnet build Todo.Api.csproj -c Release --no-restore`: both exit 0, two nullable warnings |
| C# SQL web | `src/web` | `npm ci --include=dev`: exit 0 with internal error; `npm run build`: exit 127, missing `tsc` |
| C# Function API | `src/api` | Same explicit-config restore: exit 0; `dotnet build Todo.Api.csproj -c Release -p:RestoreSources=https://www.nuget.org/api/v2/`: exit 0, including generated WorkerExtensions restore |
| C# Function web | `src/web` | `npm ci --include=dev`: exit 0 with internal error; `npm run build`: exit 127, missing `tsc` |
| Python todo API | `src/api` | Default Docker build: PyPI TLS failure. Mirror-backed `pip install -r requirements.txt -r requirements-test.txt`: exit 0; `pytest -s -q tests`: exit 4 during import, missing `httpx`. No successful mirror-backed image build |
| Python todo web | `src/web` | `npm ci --include=dev`: exit 0 with internal error; `npm run build`: exit 127, missing `tsc` |
| Store Node | `node-service` | Dockerfile build: exit 1 for `npm install`; no image |
| Store Python | `python-service` | Mirror-backed Dockerfile copy build: exit 0 |
| Store Go | `go-service` | Default Dockerfile build: exit 0; local wey isolate from network `GET /inventory?id=smoke` return the stock response wey we expect |
| AI Chat combined image | `src` | Mirror-backed Dockerfile copy: exit 1 for NodeSource/APT setup after Python dependencies. Separate pnpm bootstrap fail strict TLS; frontend build no reach |
| AI Agents combined image | `src` | Same image-build stage and pnpm-bootstrap failures; frontend build no reach |
| Search backend image | `app/backend` | Mirror-backed Dockerfile copy build: exit 0; frontend, tests, hooks and cloud smoke no run |
| Contoso Chat API image | `src/api` | Mirror-backed Dockerfile copy build: exit 0; no inference/evaluation |
| Java API gateway | `src/spring-petclinic-api-gateway` | `mvn -B -f src/pom.xml -pl spring-petclinic-api-gateway -am test`: exit 0, four tests |
| Java customers | `src/spring-petclinic-customers-service` | Same Maven command with `-pl spring-petclinic-customers-service`: exit 0, one test |
| Java vets | `src/spring-petclinic-vets-service` | Same Maven command with `-pl spring-petclinic-vets-service`: exit 0, one test |
| Java visits | `src/spring-petclinic-visits-service` | Same Maven command with `-pl spring-petclinic-visits-service`: exit 0, one test |
| Java chat-agent | `src/spring-petclinic-chat-agent` | Same Maven command with `-pl spring-petclinic-chat-agent`: exit 0; no tests report and no model call |

The five todo frontends/and APIs wey npm compilation fail use
`npm ci --include=dev` with `NODE_OPTIONS=--tls-max-v1.2` and strict SSL still
on. The shared `npm install -g pnpm@10.6.0` attempt for the two AI
quickstarts exit 1 because of TLS handshake alert. Syntax checks and completed
dependency installs no count as successful application builds.

The alternative Python source na
`https://pypi.tuna.tsinghua.edu.cn/simple`, wey dem choose explicitly with
`--index-url` inside clean build workspaces, never as permanent host setting.
Certificate verification remain on. Public mirror na separate
package-supply trust decision; e no be way to send private dependencies or
application data. Use source wey your organization approve for your own work.

Both C# builds use .NET 8 SDK containers and temporary `/workspace/NuGet.Config`
wey package-source list get only `https://www.nuget.org/api/v2/`.
The Function build pass that source explicitly too for its generated
WorkerExtensions restore. Dem no commit these temporary settings upstream.
Successful compilation of archived sources no mean say we endorse runtime support.

We no run external AZD hooks, cloud deployments, model calls, shared-database changes
or privileged runtime tests. Java compilation/tests no certify its
container images or services. Go HTTP smoke na the only external service
runtime smoke for here; the other successful checks na builds/and tests only.

### External deployment plan: Container Apps Store API

Use new dedicated group for region wey get separate approval. The baseline need
private registry, one Container Apps environment, three services, Log Analytics,
Application Insights, Cosmos DB, an orders database/container and Dapr state.
The Cosmos container get autoscale maximum of 4,000 RU/s. Disable optional API
Management for the first test instead of accepting the Bicep default.

Before provisioning, resolve the upstream registry username/and password parameters
and the Cosmos-key-based state component. Prefer registry
pulls with scoped managed identity and supported Entra-based Dapr state access. No put credentials inside
parameter file or quietly modify external template and call am validated.
This plan need separate reviewed passwordless configuration before approval.
Then build/and push the three images, validate the reviewed template and preview,
deploy, and test `/`, `/inventory?id=smoke`, plus synthetic actions wey get explicit approval to
write orders/and read them. Keep all resources until user review; delete only the exact
dedicated group after separate cleanup approval.

### External deployment plan: AI Chat quickstart

Use new group and AI project, no be the course project wey dem keep. The upstream
baseline include AI account/and project and chat deployment, Storage, registry,
monitoring, Container Apps environment/and app, workload identity and role grants.
Search na optional and e dey off by default. Check the upstream model/version/and capacity
against the current regional catalog; no assume say the defaults still
fit.

Review the `preup` environment validation and `postdeploy` scripts before you run
`azd up`. Confirm region, model quota, role-assignment permissions and
keyless workload access; keep GenAI content recording off. After template
validation/and preview and clear deployment approval, test UI root and one
synthetic `/chat` request wey get complete output. Keep the new resources until
review; cleanup need approval for the exact group, including soft-delete behavior.

### External deployment plan: AI Agents quickstart

Use another new group and/project for region wey the pinned Bicep allow
(`eastus`, `eastus2`, `swedencentral`, `westus`, or `westus3`), depending on current
agent/model availability. The baseline get AI account/and project, model,
Storage, registry, monitoring, one Container Apps environment/and app, workload
identity and role grants. Optional Search and embeddings dey off by default.
Parameter-file and Bicep fallback model settings no match; settle them clearly.

Review all AZD hooks, disable message-content tracing, validate the model wey dem choose
and its/version,/SKU,/capacity and prepare create-only preview before approval.
Then provision/and deploy with the reviewed `azd up` flow, test `/`, and try
the sample `/agent` endpoint with synthetic inputs. Agent evaluation or
red-team workflows na separate operations wey cost money; dem no be automatic smoke
checks. Keep resources and any synthetic test state until review; cleanup
need separate authorization for the exact group.

### External deployment plan: Search + OpenAI demo

First choose the hosting target: the pinned Bicep default na App Service with a
B1 plan, even though the README talk about Container Apps. The first plan get one
new B1 plan,/Web App, Basic Search, OpenAI chat/and embedding deployments, Storage and
monitoring. Keep optional Speech, Cosmos history, evaluation and cloud ingestion
off. Choose current model names, versions, deployment names, SKUs and
capacities clearly; the environment substitutions no be validated deployment defaults.

Review AZD hooks and indexing behavior, use generated documents only, and confirm
Entra roles for the app Search/and OpenAI/and Storage access. After regional checks,
validation,/preview and deployment approval, run the reviewed `azd up`, verify
`/`, and check one synthetic `/chat` response wey get the citations wey dem expect. Never put
private documents inside the seed-data directory. Search fit charge you even
after deployment stop halfway. Keep the dedicated group for review and
ask for approval to clean up the exact scope later.

### External deployment plan: Java on Container Apps

Use new dedicated group for region wey upstream allow. The baseline get
registry, identities, VNet/subnet, Container Apps environment, three managed Java
components, five app services, MySQL Flexible Server/database, monitoring and
OpenAI. Database defaults na Burstable B1ms, 20 GB, seven-day backup and no HA.
Review the old embedding default and dated images against current lifecycle
and image support before choosing deployment configuration.

First settle another mismatch: the parameters choose dated prebuilt MCR
images, but `azure.yaml` describe source builds and its custom `up` workflow
only provision resources. Choose clearly between prebuilt and source-built images; no Maven build certify either
path. Also settle the administrator-password
bootstrap and broad Azure-services database firewall rule before approval.
Prefer database wey no need password/bootstrap access for where dem support am; no password
file or command line wey get secret no dey authorized by dis plan. Afta dose
decisions, review hooks, validate/preview, deploy di image path wey dem choose, and
test di gateway plus Petclinic routes wey na read-only. Synthetic call to chat-agent na
separate model check. Keep everything for review; any cleanup later must
stay limited to di group wey dem specifically authorize, no be external resources wey dem don reuse.

## Documentation and coverage boundaries

Di existing link-checker unit suite pass, and di strict MkDocs workshop build
pass aft dem restore `requirements-dev.txt` inside isolated environment.
Di final offline English check report say **67 files, 725 local links, zero failures**;
dem list di 272 external URLs, but dem no fetch dem.

English chapters get some Bicep/YAML/Python integration fragments, manual
commands, and external templates wey dem maintain separately. Dem **no be all
standalone runnable applications**. No run every fenced block as script
or talk say external projects don pass verification from dis local tests. Existing dated
November reviews still be historical evidence; dem no be new December tests wey dem run.

Di initial audit fence inventory for di root README, English chapters,
resources, and workshop find say dem get **42 Python blocks**, wey Python 3.13 fit parse all of dem
`ast.parse`. Dis dey check
syntax only, no be imports, service compatibility, missing surrounding application
code, credentials, or runtime behavior. Di same inventory get 105 Bicep
fragments, 59 YAML blocks, and 474 plain Bash blocks; dem no run all of dem together.
Di Bash setup/retail scripts and PowerShell setup script pass syntax checks.
Di initial audit no build di dev-container image/features from beginning to end;
results wey follow distinguish between image build, tools wey dey work, and post-create
execution.

Generated `translations/` and `translated_images/` no dey edited.
No live credentials, environment dumps, account identifiers, or connection
strings suppose dey inside dis validation record.

All ten external repositories wey di examples index link to dey reachable. Five don be
archived: di four `todo-*` links and `contoso-chat`. Dem dey clearly marked now as
historical references; di root quick start dey use di maintained local Flask API.
Di pinned build evidence wey dey above no show say di five maintained
external applications dey deploy or run from beginning to end.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->