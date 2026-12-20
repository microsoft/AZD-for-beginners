# Flask and Azure SQL for App Service

**Level:** Middle level · **Time:** 30–60 minutes after you don do wetin dem require first

Deploy one read-only Flask API wit Azure Developer CLI (`azd`). Dis sample dey use
Microsoft Entra tokens instead of SQL passwords. A managed
identity wey dem assign to your application; Azure dey provide im credentials.

Di **same Dockerfile dey run locally and for Linux App Service**. E no be like source/ZIP
deployment, dis one dey install the actual Microsoft SQL ODBC system driver plus
di Python packages. No password, API key, or registry admin credentials dey
needed.

## Wetin you go learn

You go provision di infrastructure, initialize di database as di deployment
administrator, then run di API as separate read-only identity.

You go still know when product no dey (404) from when database get outage (503 for
di readiness endpoint), and run local tests without Azure subscription.

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service container — Flask]
    Web -->|Entra managed identity + encrypted ODBC| SQL[Azure SQL — products]
    Bootstrap[Deployer's CLI identity — bootstrap only] --> SQL
    ACR[Container Registry] -->|Managed identity pull| Web
    Web -. OpenTelemetry requests and application logs .-> AI[Application Insights]
```

Resources: resource group wey dem set aside, B1 Linux App Service plan, container Web App,
Basic Azure Container Registry, user-assigned managed identity, Entra-only SQL
server, Basic 2-GB SQL database, Application Insights, and Log Analytics.

## Wetin you need first

For deployment, install di tools wey dey below. Docker gats dey run Linux containers.
Host Python dey run only standard-library deployment hooks; e no need
Flask, pyodbc, or ODBC driver wey dem install for di local machine.

Use di **same Azure account, tenant, and subscription** for `az` and `azd`.
Di default template dey expect a human deployment user, no be CI service principal.

• **Azure Developer CLI:** Stable `azd` **1.40.1 an ó más**, wey App Service container deployment support dey.
• **Azure CLI:** Sign in wit identity wey fit become di SQL Entra administrator.
• **Docker:** Build an run Linux `amd64` containers, including for ARM development machines.
• **Python:** Python 3.10+ for di host for di hooks; di application image dey use **3.15.3**, di latest stable release wey dem verify on 2026-12-10.
• **PowerShell 7:** Dem need am for Windows azd hooks. POSIX hooks dey use `sh` and `python3`.
• **Azure permissions:** Make resources plus `Microsoft.Authorization/roleAssignments/write`, for example Contributor and Role Based Access Control Administrator for di deployment scope. Provisioning dey assign ACR-scoped AcrPull to di app and AcrPush to di deployer.
• **Networking:** Know your machine public outbound IPv4 address. VPN or corporate proxy fit change di address wey SQL dey see.

```powershell
azd version
az version
docker version
azd auth login
az login
```

Dem pin Python dependencies to stable releases wey dem check on 2026-12-10:
Flask 3.1.3, pyodbc 5.5.0, Gunicorn 27.0.1, azure-identity 1.27.1, and
microsoft-opentelemetry 1.6.0. Di image dey use Debian 13 (Trixie), wey Microsoft ODBC Driver 18 support
Microsoft ODBC Driver 18, and e dey install di current `msodbcsql18` package from
Microsoft Debian 13 repository. When you build am, e go accept di driver EULA.
Di Docker build default na di public PyPI index; `PYTHON_PACKAGE_INDEX` na one
optional build argument wey organization fit use as trusted HTTPS package mirror.
No ever put mirror credentials inside build arguments.

## Deploy am and initialize am

Di commands wey dey follow dey use PowerShell from di repository root. Make you provide your own
public IPv4 address privately; no paste account information or tokens inside
Git, issues, or logs. `azd` dey store environment values under di ignored `.azure`
folder.

Provisioning dey change Azure resources and create the role assignments wey dem document.
Check the template and wetin e go cost before you run am.

```powershell
Set-Location examples\database-app
azd env new sql-demo
azd env set SQL_CLIENT_IP (Read-Host "Your public outbound IPv4 address")
azd provision
azd deploy
$WebUrl = azd env get-value WEB_APP_URI
```

Choose one region wey dem support when dem prompt you. `AZURE_PRINCIPAL_ID`, wey azd provide,
go become SQL Entra administrator. Dem don disable SQL password authentication.
Provisioning go leave a container image reference wey still dey pending; di site go start to serve
di application only after `azd deploy` e build, push, and select im image.

Di `postprovision` hook:

1. E dey build local copy of the application image wey get unique tag.
2. E dey get SQL-scoped access token from your Azure CLI session, using the
   subscription wey dem don set up.
3. E dey pass that token to short-lived container through **stdin**, no be command arguments,
   environment file, image layer, or deployment outputs.
4. E dey create `dbo.products` and seed five rows only if the table empty.
5. E dey create contained database user for the app managed identity and grant
   **SELECT on `dbo.products` only**. Creating am explicitly based on SID avoids needing
   permission to read directory for the SQL server identity. For `TYPE = E`
   managed identities, this SID encode the identity **client ID**, no be im
   object/principal ID. The hook dey read `WEB_IDENTITY_CLIENT_ID`; the app dey select
   the same identity through `AZURE_CLIENT_ID`. Principal IDs still dey correct for
   Azure role assignments, but no suppose use dem for this SQL SID.
6. E dey commit atomically, or roll back if e fail, then remove im container and
   image wey get unique tag. Transactional application lock dey make bootstrap runs happen one at a time.
   ODBC still dey control transaction ownership (`autocommit=False` and
   `commit()`/`rollback()`); dem no add explicit SQL `BEGIN TRANSACTION` on top.
   Dem dey log success only after commit and connection closure don complete.

Di app no dey initialize schema or seed data wen e start, and e no get DDL/write
permission. Gunicorn just dey serve requests. Bootstrap dey retry small for SQL
readiness. If e fail, check your CLI identity, SQL Entra administrator, and
firewall address, den try again:

```powershell
azd hooks run postprovision
azd deploy
```

Deletion/replacement of di application identity no dey quietly remap one existing
SQL user: bootstrap go fail so administrator fit review dat user first.
Di migration from an older password-based version of dis sample suppose use a
**new azd environment**; changing authentication and users for one existing server
na separate administrative migration.

## Check say dem don deploy API

After dem deploy am, call the endpoints wey dey below. The API no get browser UI or write
routes. Empty table dey okay; for database wey dem never touch, you suppose see five
products.

`/health` E dey check say di app fit query di **real products table**, no be only
open connection. So e dey detect schema wey no dey and SELECT
permission wey no dey, plus connection wahala.

```powershell
curl.exe --fail-with-body "$WebUrl/"
curl.exe --fail-with-body "$WebUrl/health"
curl.exe --fail-with-body "$WebUrl/products"
curl.exe --fail-with-body "$WebUrl/products/1"
curl.exe -i "$WebUrl/products/999"
```

Dem expect: home 200; health 200 wit `status: healthy`; five products; Laptop wey cost
1299.99; ID wey no dey 404. If database fail, health go return 503 and query go return 500,
wit general error messages wey no expose connection/account details.

## Local validation wey no use Azure

Dis commands dey build the real runtime and run standard-library unit tests.
The tests dey mock SQL connections and credentials, **no be** Flask routing or response
serialization. No Azure login, SQL service, secret, or telemetry destination dey
needed.

Di HTTP fixture wey dey below explicitly mock **SQL**: e dey verify Gunicorn and di
HTTP contract, no be Azure SQL authentication or SQL syntax. Dem no include test files
for di application image.

```powershell
docker build --platform linux/amd64 -t database-app:local .\src\web
$Sample = (Get-Location).Path
docker run --rm --platform linux/amd64 --mount "type=bind,source=$Sample,target=/sample,readonly" `
  database-app:local python -m unittest discover -s /sample/tests -v
```

For one live local HTTP smoke check, choose one container name wey no repeat and port wey nobody dey use:

```powershell
$Name = "database-app-mock-$([guid]::NewGuid().ToString('N').Substring(0,12))"
docker run -d --platform linux/amd64 --name $Name -p 127.0.0.1:18080:8000 `
  --mount "type=bind,source=$Sample\tests,target=/tests,readonly" `
  database-app:local gunicorn --bind 0.0.0.0:8000 --pythonpath /app `
  --chdir /tests mock_wsgi:application
try {
    curl.exe --fail-with-body http://127.0.0.1:18080/health
    curl.exe --fail-with-body http://127.0.0.1:18080/products
} finally {
    docker rm -f $Name
}
```

Wait small make Gunicorn start before you make requests. To check failures,
run the image as normal **without SQL settings**: `/` still dey 200 and `/health`
e return 503. Dem no put any runtime switch wey fit enable fake database, and na deliberate.

Compile infrastructure wey no need provisioning:

```powershell
az bicep build --file .\infra\main.bicep --stdout | Out-Null
```

## Local development wit real SQL

Use Python 3.15 wey don install and Microsoft ODBC Driver 18 for native development.
Di app dey use your Azure CLI identity when `AZURE_CLIENT_ID` no dey set. Azure dey set
dat variable to di managed identity wey dem assign for di deployed container.

Log in as the SQL Entra administrator wey dem don set up, or make an administrator
create one separate developer user wey get the correct database permissions. Make sure
the developer firewall rule match your current outbound address.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --index-url https://pypi.org/simple -r .\src\web\requirements.txt
$env:SQL_SERVER = azd env get-value SQL_SERVER
$env:SQL_DATABASE = azd env get-value SQL_DATABASE
Remove-Item Env:AZURE_CLIENT_ID -ErrorAction SilentlyContinue
python .\src\web\app.py
```

`.env.sample` na reference, **wey dem no load am automatically**. Di app dey build wan
encrypted connection string from hostname wey dey separate/database settings and e supply
fresh Entra access token for each connection. Dem disable ODBC pooling so
dem no go reuse closed connections wey dem authenticate with token by mistake.

## Monitoring and troubleshooting

Di application dey use di **Microsoft OpenTelemetry Distro**, wey don get recommendation from
Microsoft Learn for new Python instrumentation and OpenCensus migrations.
E dey initialize before Flask and e dey select only di named `database_app` logger.
Infrastructure dey provide Application Insights settings; dem no dey commit
connection strings or outputs wey deployment print.

Automatic Flask request telemetry and named application logs dey enabled when
`APPLICATIONINSIGHTS_CONNECTION_STRING` dey present. Dis one **no** set up
SQL auditing, SQL dependency spans, alerts, or private networking. Local tests
dey leave telemetry disabled. No initialize both Microsoft and Azure Monitor
distros for the same process, or enable duplicate App Service auto-instrumentation.

After you don send requests, check Application Insights Logs, allow time for ingestion delay:

```kusto
requests
| where timestamp > ago(1h)
| project timestamp, name, resultCode, success
```

• **Image deployment no dey work:** Check azd version, Docker, wetin ACR endpoint output show, and how registry role-assignment don propagate. Try again `azd deploy` after e don propagate; no enable registry admin passwords.
• **ODBC errors:** The image dey install Driver 18 and `libgssapi-krb5-2`. Native development need the same supported driver; to install pyodbc alone no reach.
• **Bootstrap no dey work:** Make sure CLI identity and subscription match azd, check `SQL_CLIENT_IP`, then run the hook again. The hook dey intentionally hide raw credential/driver exceptions.
  Failures dey report only SQLSTATE and numeric SQL error codes, never the driver’s
  message. SQLSTATE `42000` with SQL code `40615` mean say SQL firewall don block am.
  An HTTPS echo-IP service wey person access through proxy fit report different public
  IP from the outbound address wey SQL/TDS connection dey use. Privately verify the real
  SQL client egress address and allow only that exact IPv4 address;
  no ever make the firewall allow all client addresses for troubleshooting.
• **Health 503:** Check schema, contained user SID, SELECT grant, and SQL firewall. No ever disable TLS verification to bypass connection error.
  Runtime logs get only SQLSTATE and numeric SQL codes. If login fail,
  verify say the SQL SID encode the selected managed identity **client ID**.
  Bootstrap dey intentionally reject existing user wey get different SID; an
  administrator gats review and recreate that sample user instead of silently
  remapping am.
• **Schema changes:** Update administrative bootstrap/migrations and run the hook again. `azd deploy` alone no fit intentionally change schema.

## Practice work, expenses, and cleaning up

Try one product ID wey no dey, then set one product price to zero through SQL Query
Editor as admin. `/products/1` go suppose return `0.0`, no be `null`.
Put di original price back afterward. No practice am on production data.

B1 App Service, Basic SQL, and Basic ACR dey charge you continuously; Log Analytics
ingestion and storage fit add more costs. To stop the web app no mean say App Service
plan charges go stop. Check the [pricing calculator](https://azure.microsoft.com/pricing/calculator/).

**Shortcuts for teaching:** SQL public networking dey enabled. `AllowAzureServices`
dey allow traffic wey come from Azure, from subscriptions wey belong to other customers, plus
this app, but Entra authorization still dey apply. `DeveloperBootstrap` dey allow your
one IP wey you provide, and e dey stay so if you run bootstrap again/local development go work.
Comot that rule wen you no need am again, or use azd remove the whole sample.
Production still need API authentication, private/networking wey get proper scope, formal
migrations, observability review, backup/recovery testing, and dependency updates.

```powershell
$Group = azd env get-value AZURE_RESOURCE_GROUP
$Server = azd env get-value SQL_SERVER_NAME
az sql server firewall-rule delete -g $Group -s $Server -n DeveloperBootstrap
# A future azd provision recreates the declared firewall rule.
azd down
```

Check the deletion prompt and comot only the resources wey dem set aside for the sample.
Comot your own local test image with `docker image rm database-app:local`.

## Official reference dem

Dem don review di implementation against dis sources on **2026-12-10**.
Cloud deployment, Entra authentication/permissions, and telemetry ingestion still
need real subscription to verify am; local mocks no dey prove dem.

• [Python stable versions](https://www.python.org/downloads/)
• [Microsoft OpenTelemetry: setup for Python](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)
• [Microsoft OpenTelemetry source](https://github.com/microsoft/opentelemetry-distro-python)
• [App Service containers wey use azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/app-service-containers)
• [azd hooks](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility)
• [ODBC Driver 18 for Linux](https://learn.microsoft.com/sql/connect/odbc/linux-mac/installing-the-microsoft-odbc-driver-for-sql-server)
• [ODBC Entra access tokens](https://learn.microsoft.com/sql/connect/odbc/using-azure-active-directory)
• [CREATE USER wey get SID and TYPE](https://learn.microsoft.com/sql/t-sql/statements/create-user-transact-sql)
• [Azure SQL Entra setup](https://learn.microsoft.com/azure/azure-sql/database/authentication-aad-configure)

[Examples of container](../../../../examples/container-app) · [Course main page](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->