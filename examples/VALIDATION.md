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
| [Flask API](container-app/simple-flask-api/) | In-memory CRUD application | Python 3.15 AMD64 image, focused CRUD regressions, real local and deployed CRUD HTTP, dependency consistency, Bicep, azd preview, and full Azure deployment pass |
| [Microservices](container-app/microservices/) | Gateway and read-only product API | Node 26/Python 3.15 images, focused regressions, real HTTP/failure-recovery, Bicep, Azure previews/deployments, actual server-request ingestion, and three cross-service correlated operations pass |
| [Database](database-app/) | Flask, ODBC, Azure SQL, App Service | 26 container regressions, native ODBC 18, non-root Gunicorn, Bicep/schema, Azure preview and West US 3 deployment pass. Two bootstrap runs, fresh-connection verification of five persisted products and the correct SQL identity, and actual managed-identity HTTP reads pass |
| [Chat](azure-openai-chat/) | Local CLI, passwordless Foundry project/model | Six regressions, dependency consistency, Bicep, Azure template validation, azd 1.40.2 preview/package/provision, live inference, and conversation history pass |
| [Retail](retail-multiagent-arm-template/) | Infrastructure and hello-world placeholders | Four regressions and full default four-model preflight pass. Standard/single-region West US 3 deployment succeeds, including Search; both placeholder URLs return expected HTTP 200 content. East US 2 minimal attempt encountered Search capacity |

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
reported successful standard-tier provisioning. Full multi-region provisioning,
inventory-model inference, embedding inference, and a working agent application
are not validated by these tests.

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
authorized and submitted. Five are confirmed absent; the microservices group
still reports `Deleting` at the final check. No unrelated resource groups were
targeted.

## Documentation and coverage boundaries

The existing link-checker unit suite passes, and the strict MkDocs workshop build
passes after restoring `requirements-dev.txt` in an isolated environment.
The final offline English check reports **67 files, 698 local links, zero failures**;
its 262 external URLs are inventoried, not fetched.

English chapters contain partial Bicep/YAML/Python integration fragments, manual
commands, and independently maintained external templates. They are **not all
standalone runnable applications**. Do not execute every fenced block as a script
or describe external projects as verified by these local tests. Existing dated
November reviews remain historical evidence, not newly executed December tests.

A fence inventory of the root README, English chapters, resources, and workshop
found **42 Python blocks**, all parseable by Python 3.13's `ast.parse`. This checks
syntax only, not imports, service compatibility, missing surrounding application
code, credentials, or runtime behavior. The same inventory includes 105 Bicep
fragments, 59 YAML blocks, and 474 plain Bash blocks; they were not mass-executed.
The Bash setup/retail scripts and PowerShell setup script pass syntax checks.
The dev-container image/features have not been built end-to-end.

Generated `translations/` and `translated_images/` are not edited.
No live credentials, environment dumps, account identifiers, or connection
strings belong in this validation record.

All ten external repositories linked by the examples index resolve. Five are
archived: the four `todo-*` links and `contoso-chat`. They are now explicitly
historical references; the root quick start uses the maintained local Flask API.
Metadata checks do not establish that the other five external applications run.
