# Flask and Azure SQL on App Service

**Level:** Intermediate · **Time:** 30–60 minutes after prerequisites

Deploy a read-only Flask API with Azure Developer CLI (`azd`). This sample uses
Microsoft Entra tokens instead of SQL passwords. A managed identity is an Azure
identity assigned to your application; Azure supplies its credentials.

The **same Dockerfile runs locally and in Linux App Service**. Unlike a source/ZIP
deployment, this installs the actual Microsoft SQL ODBC system driver as well as
the Python packages. No passwords, API keys, or registry admin credentials are
required.

## What you'll learn

You'll provision the infrastructure, initialize the database as the deployment
administrator, and then run the API as a separate read-only identity.

You'll also distinguish a missing product (404) from a database outage (503 on
the readiness endpoint), and run local tests without an Azure subscription.

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service container — Flask]
    Web -->|Entra managed identity + encrypted ODBC| SQL[Azure SQL — products]
    Bootstrap[Deployer's CLI identity — bootstrap only] --> SQL
    ACR[Container Registry] -->|Managed identity pull| Web
    Web -. OpenTelemetry requests and application logs .-> AI[Application Insights]
```

Resources: dedicated resource group, B1 Linux App Service plan, container Web App,
Basic Azure Container Registry, user-assigned managed identity, Entra-only SQL
server, Basic 2-GB SQL database, Application Insights, and Log Analytics.

## Prerequisites

For deployment, install the tools below. Docker must be running Linux containers.
The host Python runs only standard-library deployment hooks; it does not need
Flask, pyodbc, or a locally installed ODBC driver.

Use the **same Azure account, tenant, and subscription** for `az` and `azd`.
The default template expects a human deployment user, not a CI service principal.

• **Azure Developer CLI:** Stable `azd` **1.40.1 or later**, with App Service container deployment support.
• **Azure CLI:** Sign in with an identity that can become the SQL Entra administrator.
• **Docker:** Build and run Linux `amd64` containers, including on ARM development machines.
• **Python:** Python 3.10+ on the host for the hooks; the application image uses **3.15.3**, the latest stable release verified on 2026-12-10.
• **PowerShell 7:** Required for Windows azd hooks. POSIX hooks use `sh` and `python3`.
• **Azure permissions:** Resource creation plus `Microsoft.Authorization/roleAssignments/write`, for example Contributor and Role Based Access Control Administrator at the deployment scope. Provisioning assigns ACR-scoped AcrPull to the app and AcrPush to the deployer.
• **Networking:** Know your machine's public outbound IPv4 address. A VPN or corporate proxy may change the address SQL sees.

```powershell
azd version
az version
docker version
azd auth login
az login
```

Python dependencies are pinned to stable releases checked on 2026-12-10:
Flask 3.1.3, pyodbc 5.5.0, Gunicorn 27.0.1, azure-identity 1.27.1, and
microsoft-opentelemetry 1.6.0. The image uses Debian 13 (Trixie), supported by
Microsoft ODBC Driver 18, and installs the current `msodbcsql18` package from
Microsoft's Debian 13 repository. Building accepts that driver's EULA.
The Docker build defaults to the public PyPI index; `PYTHON_PACKAGE_INDEX` is an
optional build argument for an organization's trusted HTTPS package mirror.
Never place mirror credentials in build arguments.

## Deploy and initialize

The following commands use PowerShell from the repository root. Supply your own
public IPv4 address privately; do not paste account information or tokens into
Git, issues, or logs. `azd` stores environment values under the ignored `.azure`
directory.

Provisioning changes Azure resources and creates the documented role assignments.
Review the template and cost implications before running it.

```powershell
Set-Location examples\database-app
azd env new sql-demo
azd env set SQL_CLIENT_IP (Read-Host "Your public outbound IPv4 address")
azd provision
azd deploy
$WebUrl = azd env get-value WEB_APP_URI
```

Choose a supported region when prompted. `AZURE_PRINCIPAL_ID`, supplied by azd,
becomes the SQL Entra administrator. SQL password authentication is disabled.
Provisioning leaves a pending container image reference; the site starts serving
the application only after `azd deploy` builds, pushes, and selects its image.

The `postprovision` hook:

1. Builds a uniquely tagged local copy of the application image.
2. Obtains a SQL-scoped access token from your Azure CLI session, using the
   provisioned subscription.
3. Passes that token to a short-lived container on **stdin**, not command arguments,
   an environment file, an image layer, or deployment outputs.
4. Creates `dbo.products` and seeds five rows only when the table is empty.
5. Creates a contained database user for the app's managed identity and grants
   **SELECT on `dbo.products` only**. Explicit SID-based creation avoids requiring
   directory-reading permissions for the SQL server identity. For `TYPE = E`
   managed identities, this SID encodes the identity's **client ID**, not its
   object/principal ID. The hook reads `WEB_IDENTITY_CLIENT_ID`; the app selects
   the same identity through `AZURE_CLIENT_ID`. Principal IDs remain correct for
   Azure role assignments, but must not be used for this SQL SID.
6. Commits atomically, or rolls back on failure, then removes its container and
   uniquely tagged image. A transactional application lock serializes bootstrap runs.
   Transaction ownership stays with ODBC (`autocommit=False` and
   `commit()`/`rollback()`); no explicit SQL `BEGIN TRANSACTION` is added on top.
   Success is logged only after commit and connection closure complete.

The app never initializes schema or seeds data at startup and has no DDL/write
permissions. Gunicorn simply serves requests. Bootstrap retries briefly for SQL
readiness. If it fails, check your CLI identity, SQL Entra administrator, and
firewall address, then retry:

```powershell
azd hooks run postprovision
azd deploy
```

Deleting/replacing the application identity does not silently remap an existing
SQL user: bootstrap fails so an administrator can review that user first.
The migration from an older password-based version of this sample should use a
**new azd environment**; converting an existing server's authentication and users
is a separate administrative migration.

## Verify the deployed API

After deployment, call the endpoints below. The API has no browser UI or write
routes. An empty table is valid; on an untouched database you should see five
products.

`/health` checks that the app can query the **actual products table**, not just
open a connection. It therefore detects missing schema and missing SELECT
permission as well as connection failures.

```powershell
curl.exe --fail-with-body "$WebUrl/"
curl.exe --fail-with-body "$WebUrl/health"
curl.exe --fail-with-body "$WebUrl/products"
curl.exe --fail-with-body "$WebUrl/products/1"
curl.exe -i "$WebUrl/products/999"
```

Expected: home 200; health 200 with `status: healthy`; five products; Laptop priced
1299.99; nonexistent ID 404. A database failure returns health 503 and query 500,
with generic errors that do not echo connection/account details.

## Local validation without Azure

These commands build the real runtime and run standard-library unit tests.
The tests mock SQL connections and credentials, **not** Flask routing or response
serialization. No Azure login, SQL service, secret, or telemetry destination is
needed.

The HTTP fixture below is explicitly **mocked SQL**: it verifies Gunicorn and the
HTTP contract, not Azure SQL authentication or SQL syntax. Test files are excluded
from the application image.

```powershell
docker build --platform linux/amd64 -t database-app:local .\src\web
$Sample = (Get-Location).Path
docker run --rm --platform linux/amd64 --mount "type=bind,source=$Sample,target=/sample,readonly" `
  database-app:local python -m unittest discover -s /sample/tests -v
```

For a live local HTTP smoke check, choose a unique container name and unused port:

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

Wait a moment for Gunicorn to start before making requests. To check failures,
run the image normally **without SQL settings**: `/` remains 200 and `/health`
returns 503. There is deliberately no runtime switch that enables a fake database.

Compile infrastructure without provisioning:

```powershell
az bicep build --file .\infra\main.bicep --stdout | Out-Null
```

## Local development with real SQL

Use an installed Python 3.15 and Microsoft ODBC Driver 18 for native development.
The app uses your Azure CLI identity when `AZURE_CLIENT_ID` is unset. Azure sets
that variable to the assigned managed identity in the deployed container.

Sign in as the provisioned SQL Entra administrator, or have an administrator
create a separate developer user with appropriate database permissions. Ensure
the developer firewall rule matches your current outbound address.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --index-url https://pypi.org/simple -r .\src\web\requirements.txt
$env:SQL_SERVER = azd env get-value SQL_SERVER
$env:SQL_DATABASE = azd env get-value SQL_DATABASE
Remove-Item Env:AZURE_CLIENT_ID -ErrorAction SilentlyContinue
python .\src\web\app.py
```

`.env.sample` is a reference, **not automatically loaded**. The app builds an
encrypted connection string from separate hostname/database settings and supplies
a fresh Entra access token for each connection. ODBC pooling is disabled so
closed token-authenticated connections are not reused unexpectedly.

## Monitoring and troubleshooting

The application uses the **Microsoft OpenTelemetry Distro**, now recommended by
Microsoft Learn for new Python instrumentation and OpenCensus migrations.
It initializes before Flask and selects only the named `database_app` logger.
Application Insights settings are supplied through infrastructure, not committed
connection strings or printed deployment outputs.

Automatic Flask request telemetry and named application logs are enabled when
`APPLICATIONINSIGHTS_CONNECTION_STRING` is present. This does **not** configure
SQL auditing, SQL dependency spans, alerts, or private networking. Local tests
leave telemetry disabled. Do not initialize both Microsoft and Azure Monitor
distros in the same process, or enable duplicate App Service auto-instrumentation.

After requests, inspect Application Insights Logs, allowing ingestion delay:

```kusto
requests
| where timestamp > ago(1h)
| project timestamp, name, resultCode, success
```

• **Image deployment fails:** Check azd version, Docker, the ACR endpoint output, and registry role-assignment propagation. Retry `azd deploy` after propagation; do not enable registry admin passwords.
• **ODBC errors:** The image installs Driver 18 and `libgssapi-krb5-2`. Native development needs the same supported driver; installing pyodbc alone is insufficient.
• **Bootstrap fails:** Confirm CLI identity and subscription match azd, check `SQL_CLIENT_IP`, then rerun the hook. The hook intentionally suppresses raw credential/driver exceptions.
  Failures report only SQLSTATE and numeric SQL error codes, never the driver's
  message. SQLSTATE `42000` with SQL code `40615` indicates a SQL firewall denial.
  An HTTPS echo-IP service accessed through a proxy can report a different public
  IP from the outbound address used by the SQL/TDS connection. Verify the actual
  SQL client egress address privately and allow only that exact IPv4 address;
  never widen the firewall to all client addresses for troubleshooting.
• **Health 503:** Check schema, contained user SID, SELECT grant, and SQL firewall. Never disable TLS verification to bypass a connection error.
  Runtime logs contain only SQLSTATE and numeric SQL codes. For login failures,
  verify the SQL SID encodes the selected managed identity's **client ID**.
  Bootstrap deliberately rejects an existing user with a different SID; an
  administrator must review and recreate that sample user rather than silently
  remapping it.
• **Schema changes:** Update administrative bootstrap/migrations and rerun the hook. `azd deploy` alone intentionally cannot change schema.

## Exercises, costs, and cleanup

Try a missing product ID, then set a product's price to zero through SQL Query
Editor as an administrator. `/products/1` should return `0.0`, not `null`.
Restore the original price afterward. Do not practice against production data.

B1 App Service, Basic SQL, and Basic ACR incur ongoing charges; Log Analytics
ingestion and storage can add costs. Stopping the web app does not stop App Service
plan charges. Consult the [pricing calculator](https://azure.microsoft.com/pricing/calculator/).

**Teaching shortcuts:** SQL public networking is enabled. `AllowAzureServices`
permits Azure-originated traffic from other customers' subscriptions as well as
this app, still subject to Entra authorization. `DeveloperBootstrap` permits your
one supplied IP and persists so rerunning bootstrap/local development works.
Remove that rule when no longer needed, or remove the entire sample with azd.
Production also needs API authentication, private/scoped networking, formal
migrations, observability review, backup/recovery testing, and dependency updates.

```powershell
$Group = azd env get-value AZURE_RESOURCE_GROUP
$Server = azd env get-value SQL_SERVER_NAME
az sql server firewall-rule delete -g $Group -s $Server -n DeveloperBootstrap
# A future azd provision recreates the declared firewall rule.
azd down
```

Review the deletion prompt and remove only the sample's dedicated resources.
Remove your own local test image with `docker image rm database-app:local`.

## Official references

The implementation was reviewed against these sources on **2026-12-10**.
Cloud deployment, Entra authentication/permissions, and telemetry ingestion still
require an actual subscription to verify; local mocks do not prove them.

• [Python stable releases](https://www.python.org/downloads/)
• [Microsoft OpenTelemetry: Python setup](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)
• [Microsoft OpenTelemetry Distro source](https://github.com/microsoft/opentelemetry-distro-python)
• [App Service containers with azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/app-service-containers)
• [azd hooks](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility)
• [ODBC Driver 18 on Linux](https://learn.microsoft.com/sql/connect/odbc/linux-mac/installing-the-microsoft-odbc-driver-for-sql-server)
• [ODBC Entra access tokens](https://learn.microsoft.com/sql/connect/odbc/using-azure-active-directory)
• [CREATE USER with SID and TYPE](https://learn.microsoft.com/sql/t-sql/statements/create-user-transact-sql)
• [Azure SQL Entra configuration](https://learn.microsoft.com/azure/azure-sql/database/authentication-aad-configure)

[Container examples](../../../../examples/container-app) · [Course home](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->