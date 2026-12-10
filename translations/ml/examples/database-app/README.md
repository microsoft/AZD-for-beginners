# App Service-ൽ Flask-ഉം Azure SQL-ഉം

**നില:** ഇടത്തരം · **സമയം:** മുൻവ്യവസ്ഥകൾ ഉൾപ്പെടെ 30–60 മിനിറ്റ്

ഈ മാതൃക ഒരു Python Flask read API വിന്യസിക്കുന്നു **Linux App Service-ലേക്ക്** കൂടാതെ ഒരു Basic
Azure SQL ഡാറ്റാബേസിലേക്കും. സോഴ്‌സ്, Bicep, azd കോൺഫിഗറേഷൻ എന്നിവ ഉൾപ്പെടുത്തിയിട്ടുണ്ട്. ഇതൊരു
പഠന ആപ്ലിക്കേഷനാണ്; ഉൽപ്പാദനത്തിന് തയ്യാറായ ഡാറ്റാബേസ് ആർക്കിടെക്ചറല്ല.

## നിങ്ങൾ പഠിക്കുന്നത്

- Bicep ഉപയോഗിച്ച് App Service, SQL, നിരീക്ഷണ വിഭവങ്ങൾ സജ്ജമാക്കുക.
- ക്രെഡൻഷ്യലുകൾ commit ചെയ്യാതെ എൻക്രിപ്റ്റ് ചെയ്ത SQL കണക്റ്റിവിറ്റി കോൺഫിഗർ ചെയ്യുക.
- Gunicorn workers ആരംഭിക്കുന്നതിന് മുമ്പ് ഒരു schema ആരംഭിക്കുക.
- seed ചെയ്ത ഡാറ്റ, ലഭിക്കാത്തതിനുള്ള പ്രതികരണങ്ങൾ, ഡാറ്റാബേസ് ആരോഗ്യം എന്നിവ പരിശോധിക്കുക.

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service — Flask]
    Web -->|ODBC + encrypted SQL connection| SQL[Azure SQL — products table]
    Web -. application log traces .-> AI[Application Insights]
```

വിഭവങ്ങൾ: പ്രത്യേക resource group, B1 Linux App Service plan, Python 3.11 Web
App, SQL server, Basic 2-GB database, Application Insights, Log Analytics.
Web App ഉപയോഗിക്കുന്നത് **സോഴ്‌സ്/ZIP വിന്യാസവും Oryx dependency ഇൻസ്റ്റാളേഷനും ആണ്**;
`azd deploy` ഐച്ഛിക Dockerfile നിർമ്മിക്കുകയോ വിന്യസിക്കുകയോ ചെയ്യുന്നില്ല.

## മുൻവ്യവസ്ഥകൾ

- നിലവിലെ സ്ഥിര പതിപ്പ് [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
  (പരിശോധന സമയത്തെ പ്രസിദ്ധീകരിച്ച പതിപ്പ്: 1.37.2).
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) പരിശോധനയ്ക്കായി.
- Azure subscription, പട്ടികപ്പെടുത്തിയ വിഭവങ്ങൾ സൃഷ്ടിക്കാനുള്ള അനുമതികൾ, ആവശ്യമായ പ്രാദേശിക quota.
- Python **3.11** പ്രാദേശിക വികസനത്തിനായി; commit ചെയ്ത `pyodbc==5.0.1` ആവശ്യമായി വരാം
  പുതിയ Python പതിപ്പുകളിൽ native build tools.
- Microsoft ODBC Driver 18 (അല്ലെങ്കിൽ 17) പ്രാദേശിക മെഷീനുകളിലെ SQL Server-നായി. `pip install
  pyodbc` സിസ്റ്റം driver ഇൻസ്റ്റാൾ ചെയ്യുന്നില്ല. കാണുക
  [ODBC ഇൻസ്റ്റാളേഷൻ](https://learn.microsoft.com/sql/connect/odbc/download-odbc-driver-for-sql-server).
- ഐച്ഛിക container പ്രാദേശികമായി പരീക്ഷിക്കുന്നുവെങ്കിൽ മാത്രം Docker.

```bash
azd version
az version
azd auth login
az login
```

രണ്ട് ടൂളുകളിലും ഒരേ subscription ഉപയോഗിക്കുക. താഴെയുള്ള കമാൻഡുകൾ Bash ഉപയോഗിക്കുന്നു.

## വിന്യസിക്കുക

repository root-ൽ നിന്ന്:

```bash
cd examples/database-app
azd env new sql-demo
azd provision
azd deploy
WEB_URL=$(azd env get-value WEB_APP_URI)
WEB_NAME=$(azd env get-value WEB_APP_NAME)
RG_NAME=$(azd env get-value AZURE_RESOURCE_GROUP)
```

പിന്തുണയ്ക്കുന്ന ഒരു region തിരഞ്ഞെടുക്കുക. `sqlAdminLogin` സ്ഥിരമായി തിരഞ്ഞെടുക്കുന്നത് `sqladmin`; നിർബന്ധമായും നൽകേണ്ട
`sqlAdminPassword` ഒരു സുരക്ഷിത parameter ആണ്. ആവശ്യപ്പെടുമ്പോൾ ശക്തമായ password നൽകുക.
വിന്യാസ ക്രെഡൻഷ്യലുകൾ Git-ലോ issue റിപ്പോർട്ടുകളിലോ ഉൾപ്പെടുത്തരുത്. നിലവിലെ connection
string interpolation അനുസരിച്ച് password-ൽ connection string delimiter-ുകൾ ഉണ്ടായിരിക്കരുത്; ഉദാഹരണത്തിന്
പോലുള്ളവ `;`; അത്തരം മൂല്യങ്ങൾ ഉപയോഗിക്കുന്നതിന് മുമ്പ് escaping ക്രമീകരിക്കുക.

Bicep ഒരു startup command സജ്ജമാക്കുന്നു; അത് പ്രവർത്തിപ്പിക്കുന്നത് `init_database()` **മുമ്പാണ്** Gunicorn
workers ആരംഭിക്കുന്നത്. കാരണം import ചെയ്യുന്നത് `app:app` നടപ്പിലാക്കുന്നില്ല
Python-ന്റെ `if __name__ == '__main__'` block. പുതിയ ഡാറ്റാബേസിൽ, initialization
സൃഷ്ടിക്കുന്നു `products` കൂടാതെ അഞ്ച് വരികൾ ചേർക്കുന്നു. ഇതൊരു ലളിതമായ പഠനത്തിനുള്ള seed ആണ്;
concurrent migration framework അല്ല. ഒന്നിലധികം instance-ുകളിലേക്ക് scale ചെയ്യുന്നതിന് മുമ്പ് ശരിയായ migrations ഉപയോഗിക്കുക.

connection string-ൽ driver വ്യക്തമായി നൽകിയിട്ടില്ലെങ്കിൽ, ആപ്പ് ഇൻസ്റ്റാൾ ചെയ്ത Microsoft ODBC Driver 18 തിരഞ്ഞെടുക്കുന്നു; ഇല്ലെങ്കിൽ 17-ാം പതിപ്പ് ഉപയോഗിക്കുന്നു.
രണ്ടും ലഭ്യമല്ലെങ്കിൽ, പിന്തുടരേണ്ട പരിഹാരം വ്യക്തമാക്കുന്ന installation പിശകോടെ startup പരാജയപ്പെടും.
നിങ്ങൾ തിരഞ്ഞെടുത്ത App Service runtime-ൽ driver ലഭ്യമാണെന്ന് പരിശോധിക്കുക; അത് ഉണ്ടെന്ന്
ഊഹിക്കരുത്.

## പരിശോധിക്കുക

```bash
curl --fail-with-body "${WEB_URL}/"
curl --fail-with-body "${WEB_URL}/health"
curl --fail-with-body "${WEB_URL}/products"
curl --fail-with-body "${WEB_URL}/products/1"
curl -i "${WEB_URL}/products/999"
```

പ്രതീക്ഷിക്കുന്നത്:

- `/` endpoint വിവരങ്ങൾ നൽകുന്നു.
- `/health` 200 നൽകുകയും `{"status":"healthy","database":"connected"}`.
- `/products` പുതിയ ഡാറ്റാബേസിൽ seed ചെയ്ത അഞ്ച് ഉൽപ്പന്നങ്ങൾ നൽകുകയും ചെയ്യുന്നു.
- `/products/1` 1299.99 വിലയുള്ള Laptop നൽകുന്നു.
- നിലവിലില്ലാത്ത ഒരു ഉൽപ്പന്നത്തിന് `{"error":"Product not found"}`.

API read-only ആണ്. POST/PUT/DELETE route-ുകളോ browser UI-യോ ഇല്ല.
ഡാറ്റാബേസ് കണക്റ്റിവിറ്റി പരാജയപ്പെട്ടാൽ `/health`ൽ നിന്ന് 503 ലഭിക്കും; ഇത് വിജയകരമായ ഫലമല്ല.

## ഫയലുകളും കോൺഫിഗറേഷനും

```text
azure.yaml                         # Python App Service source deployment
infra/main.bicep
infra/main.parameters.json
infra/abbreviations.json
infra/resources/sql-server.bicep
infra/resources/sql-database.bicep
infra/resources/app-service-plan.bicep
infra/resources/web-app.bicep       # Settings + initialization/startup command
infra/resources/app-insights.bicep
src/web/app.py
src/web/requirements.txt
src/web/Dockerfile                 # Optional local container, not the azd target
.env.sample
```

`SQL_CONNECTION_STRING` Web App module-ലേക്ക് സുരക്ഷിത Bicep parameter ആയി കൈമാറുന്നു
കൂടാതെ App Service settings-ൽ സൂക്ഷിക്കുന്നു; deployment outputs-ൽ അല്ല.
`APPLICATIONINSIGHTS_CONNECTION_STRING` log export കോൺഫിഗർ ചെയ്യുന്നു.
`SCM_DO_BUILD_DURING_DEPLOYMENT=true` server-side dependency ഇൻസ്റ്റാളേഷൻ പ്രാപ്തമാക്കുന്നു.
ഏതെങ്കിലും `azd env` മൂല്യങ്ങൾ സജ്ജമാക്കിയാൽ app settings സ്വയം മാറില്ല.

SQL firewall-ലെ `0.0.0.0` rule, താഴെപ്പറയുന്നവയിൽ നിന്നുള്ള കണക്ഷനുകൾ അനുവദിക്കുന്നു: **Azure സേവനങ്ങൾ,
മറ്റ് ഉപഭോക്താക്കളുടെ subscriptions ഉൾപ്പെടെ**, SQL authentication-ന് വിധേയമായി. ഇത്
ഈ app-ലേക്കോ subscription-ലേക്കോ മാത്രം പരിമിതപ്പെടുത്തിയിട്ടില്ല. SQL public network access പ്രവർത്തനക്ഷമമാണ്.
ഉൽപ്പാദനത്തിന് മുമ്പ് പരിധിയുള്ള networking-ഉം admin അല്ലാത്ത application identity-യും ഉപയോഗിക്കുക.

## പ്രാദേശിക വികസനം

Python 3.11-ഉം ഇൻസ്റ്റാൾ ചെയ്ത Microsoft SQL ODBC driver-ഉം ഉപയോഗിക്കുക:

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/web/requirements.txt
export SQL_CONNECTION_STRING='Server=tcp:YOUR_SERVER.database.windows.net,1433;Database=YOUR_DATABASE;UID=YOUR_USER;PWD=YOUR_PASSWORD;Encrypt=yes;TrustServerCertificate=no;Connection Timeout=30;'
python src/web/app.py
```

placeholder-ുകൾ സുരക്ഷിതമായി മാറ്റിസ്ഥാപിക്കുക. പകർത്തിയ `.env` ഫയൽ **ഈ ആപ്ലിക്കേഷൻ സ്വയം ലോഡ് ചെയ്യില്ല**
പകരം നിലവിലെ shell-ൽ variables export ചെയ്യുക.
ലാപ്‌ടോപ്പിൽ നിന്ന് Azure SQL ഉപയോഗിക്കുമ്പോൾ, നിങ്ങളുടെ സ്വന്തം public IP മാത്രം താൽക്കാലികമായി അനുവദിക്കുക:

```bash
SQL_SERVER=$(azd env get-value SQL_SERVER_NAME)
MY_IP=YOUR_PUBLIC_IP
az sql server firewall-rule create -g "$RG_NAME" -s "$SQL_SERVER" \
  -n AllowMyLearningIP --start-ip-address "$MY_IP" --end-ip-address "$MY_IP"
```

പരീക്ഷണത്തിന് ശേഷം rule നീക്കം ചെയ്യുക:

```bash
az sql server firewall-rule delete -g "$RG_NAME" -s "$SQL_SERVER" -n AllowMyLearningIP
```

ഈ ഉദാഹരണ directory-യിൽ നിന്ന് ഐച്ഛിക container പരീക്ഷണം:

```bash
docker build -t sql-flask:local src/web
docker run --rm -p 8000:8000 -e SQL_CONNECTION_STRING sql-flask:local
```

ഈ image, Debian 12 package repository ഉപയോഗിച്ച് Driver 18 ഇൻസ്റ്റാൾ ചെയ്യുന്നു; അത് image-ന്റെ
Bookworm base-നോട് പൊരുത്തപ്പെടുന്നു. തുടർന്ന് ഡാറ്റാബേസ് ഒരിക്കൽ initialize ചെയ്ത് Gunicorn ആരംഭിക്കുന്നു.

## നിരീക്ഷണവും പ്രശ്നപരിഹാരവും

പ്രവർത്തനക്ഷമമാക്കുക/startup പ്രശ്നങ്ങൾ പരിശോധിക്കുമ്പോൾ App Service filesystem application logs പിന്തുടരുക:

```bash
az webapp log config --name "$WEB_NAME" --resource-group "$RG_NAME" \
  --application-logging filesystem --level information
az webapp log tail --name "$WEB_NAME" --resource-group "$RG_NAME"
```

ഈ കോഡ് application **log trace-ുകൾ** പഴയ OpenCensus handler വഴി export ചെയ്യുന്നു.
Flask request-ുകളുടെ സ്വയമേവയുള്ള/dependency tracing, Live Metrics,
SQL auditing, diagnostic settings, അല്ലെങ്കിൽ alerts എന്നിവ കോൺഫിഗർ ചെയ്യുന്നില്ല. അവയ്ക്ക് വേറെ സജ്ജീകരണം ആവശ്യമാണ്.
പുതിയ instrumentation-നായി Azure Monitor OpenTelemetry തിരഞ്ഞെടുക്കുക.

API request-ുകൾ നടത്തിയ ശേഷം Application Insights Logs-ൽ:

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products" or message contains "Health check"
| project timestamp, message, severityLevel
```

ഡാറ്റ ലഭിക്കാൻ കുറച്ച് സമയം അനുവദിക്കുക. Request-table അല്ലെങ്കിൽ Live Metrics പ്രവർത്തനം,
log-ുകൾ മാത്രം ഉപയോഗിക്കുന്ന ഈ instrumentation-ന്റെ പൂർത്തീകരണ മാനദണ്ഡമല്ല.

- **Driver ലഭ്യമല്ല:** പരിശോധിക്കുക `pyodbc.drivers()` runtime-ൽ, പിന്തുണയ്ക്കുന്ന
  Microsoft ODBC driver ഇൻസ്റ്റാൾ ചെയ്യുക. Python package മാത്രം മതിയാകില്ല.
- **കണക്ഷൻ പരാജയം:** SQL settings, ക്രെഡൻഷ്യലുകൾ, firewall, തിരഞ്ഞെടുത്ത
  subscription എന്നിവ പരിശോധിക്കുക. പിശക് ഒഴിവാക്കാൻ encryption പ്രവർത്തനരഹിതമാക്കരുത്.
- **products table ഇല്ല:** Bicep startup command വിന്യസിച്ചിട്ടുണ്ടെന്ന് ഉറപ്പാക്കുക;
  ആരംഭിക്കുന്നത് `gunicorn app:app` മാത്രം initialization ഒഴിവാക്കും.
- **package build പരാജയം:** Python 3.11 ഉപയോഗിക്കുക, അല്ലെങ്കിൽ native build മുൻവ്യവസ്ഥകൾ നൽകുക.
- **വില പൂജ്യമായ ഡാറ്റ:** പൂജ്യം സാധുവായ decimal വിലയാണ്; അത് 0.0 ആയി serialize ചെയ്യണം,
  ഇങ്ങനെ അല്ല `null`.

## പ്രായോഗിക അഭ്യാസങ്ങൾ

### അഭ്യാസം 1: ലഭ്യമല്ലാത്ത ഉൽപ്പന്നത്തിന്റെ പെരുമാറ്റം പരിശോധിക്കുക

**ആരംഭിക്കേണ്ടത്:** വിന്യസിച്ച API-യിൽ നിന്ന് `WEB_URL` മുകളിൽ.
**ലക്ഷ്യം:** വരിയില്ലാത്ത അവസ്ഥയും ഡാറ്റാബേസ് തകരാറും തമ്മിൽ വേർതിരിച്ചറിയുക.
അഭ്യർത്ഥിക്കുക `/health` കൂടാതെ `/products/999` മുകളിലെ കമാൻഡുകൾ ഉപയോഗിച്ച്.
**വിജയ മാനദണ്ഡങ്ങൾ / പ്രതികരണം:** health 200, നിലവിലില്ലാത്ത ഉൽപ്പന്നത്തിന് 404 (500-ഓ 503-ഓ അല്ല).
**സാധാരണ പ്രശ്നം:** not-found പ്രതികരണം ലഭിക്കുന്നത് SQL കണക്ഷൻ തകരാറിലാണെന്ന് തെളിയിക്കുന്നു എന്ന് കരുതുന്നത്.

### അഭ്യാസം 2: seed ചെയ്ത മൂല്യം മാറ്റുക

**ആരംഭിക്കേണ്ടത്:** Azure SQL Query Editor, മാതൃകാ ഡാറ്റാബേസുമായി ബന്ധിപ്പിച്ച നിലയിൽ.
**ലക്ഷ്യം:** API ഡാറ്റ process memory-യിൽ അല്ല, SQL-ലാണ് സൂക്ഷിച്ചിരിക്കുന്നതെന്ന് കാണിക്കുക.

```sql
UPDATE products SET price = 0 WHERE id = 1;
SELECT id, name, price FROM products WHERE id = 1;
```

അഭ്യർത്ഥിക്കുക `${WEB_URL}/products/1`. **വിജയ മാനദണ്ഡങ്ങൾ:** വില `0.0`ആണ്; അല്ല `null`.
മൂല്യം പുനഃസ്ഥാപിക്കുക:

```sql
UPDATE products SET price = 1299.99 WHERE id = 1;
```

**സാധാരണ പ്രശ്നം:** Python seed പട്ടിക തിരുത്തിയാൽ SQL-ൽ ഇതിനകം ഉള്ള വരികൾ പുതുക്കപ്പെടുമെന്ന് കരുതുന്നത്.
schema അല്ലെങ്കിൽ/ഡാറ്റാ അഭ്യാസങ്ങൾ production ഡാറ്റാബേസിൽ നടത്തരുത്.

### അഭ്യാസം 3: read-only count endpoint ചേർക്കുക

**ആരംഭിക്കേണ്ടത്:** `src/web/app.py`.
**ലക്ഷ്യം:** parameter ഇല്ലാത്ത aggregate query ഉപയോഗിച്ച് API വിപുലീകരിക്കുക.
ഈ `if __name__ == '__main__':` block-ന് മുമ്പ് ഇത് ചേർക്കുക:

```python
@app.route('/product-count')
def product_count():
    from contextlib import closing
    with closing(get_db_connection()) as conn, closing(conn.cursor()) as cursor:
        cursor.execute("SELECT COUNT(*) FROM products")
        return jsonify({'count': cursor.fetchone()[0]})
```

പ്രവർത്തിപ്പിക്കുക `azd deploy web`തുടർന്ന് അഭ്യർത്ഥിക്കുക `${WEB_URL}/product-count`.
**വിജയ മാനദണ്ഡങ്ങൾ:** ഇതോടെ 200 ലഭിക്കുക: `{"count":5}` മാറ്റങ്ങളൊന്നും വരുത്താത്ത seed ചെയ്ത ഡാറ്റാബേസിൽ.
**സാധാരണ പ്രശ്നം:** route മാറ്റിയെങ്കിലും വീണ്ടും വിന്യസിക്കാൻ മറക്കുന്നത്.
ഉൽപ്പാദനത്തിന്, പിശക് കൈകാര്യം ചെയ്യലും/പരിശോധനകളും ചേർക്കുക; ഈ ചെറിയ അഭ്യാസം query-യിൽ മാത്രം ശ്രദ്ധിക്കുന്നു.

## ചെലവുകൾ, ഉൽപ്പാദനത്തിലെ കുറവുകൾ, വൃത്തിയാക്കൽ

B1 App Service-നും Basic database-നും സജ്ജീകരിച്ചിരിക്കുന്ന കാലയളവിൽ നിരക്ക് ഈടാക്കും. Web App
നിർത്തുന്നത് **App Service plan-ന്റെ** നിരക്ക് നിർത്തുന്നില്ല. Logs-നും storage-നും അധിക ചെലവുണ്ടാകാം.
നിലവിലെ പ്രാദേശിക വിലകൾക്കായി [Azure pricing calculator](https://azure.microsoft.com/pricing/calculator/)
ഉപയോഗിക്കുക. F1-ലേക്ക് മാറുന്നതിന് ഇതും പ്രവർത്തനരഹിതമാക്കണം; `alwaysOn`;
ഇത് ഒരു വരിയിൽ മാറ്റിവയ്ക്കാവുന്ന പകരക്കാരനല്ല. SQL serverless സ്വമേധയാ സൗജന്യമാകില്ല.

ഉൽപ്പാദനത്തിനായി ഏറ്റവും കുറഞ്ഞ അനുമതിയുള്ള app identity ഉപയോഗിക്കുക (SQL admin authentication അല്ല),
ആധികാരികത/അംഗീകാരം, private networking, സുരക്ഷിത migrations, connection
pooling/lifecycle അവലോകനം, telemetry, auditing, alerts, tests, recovery നടപടിക്രമങ്ങൾ എന്നിവയും ആവശ്യമാണ്.
Redis caching-ഉം അധിക പട്ടികകളും വികസന ആശയങ്ങളാണ്; നടപ്പാക്കിയ അഭ്യാസങ്ങളല്ല.

ഈ ഉദാഹരണ directory-യിൽ നിന്ന്:

```bash
azd down
```

നീക്കം ചെയ്യാനുള്ള prompt പരിശോധിച്ച് പ്രത്യേക resource group നീക്കം ചെയ്തുവെന്ന് ഉറപ്പാക്കുക.
ബന്ധമില്ലാത്ത ഡാറ്റയുള്ള ഗ്രൂപ്പുകൾ ഇല്ലാതാക്കരുത്.

[Container ഉദാഹരണങ്ങൾ](../../../../examples/container-app) ·
[AI വികസനം](../../docs/chapter-02-ai-development/README.md) ·
[കോഴ്സ് ഹോം](../../README.md) · [ഒരു പ്രശ്നം റിപ്പോർട്ട് ചെയ്യുക](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->