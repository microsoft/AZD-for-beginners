# ਫਲਾਸਕ ਅਤੇ ਅਜ਼ੂਰ SQL ਐਪ ਸਰਵਿਸ 'ਤੇ

**ਪੱਧਰ:** ਮੱਧਵਰਤੀ · **ਸਮਾਂ:** ਪੂਰਵ-ਲੋੜਾਂ ਪੂਰੀਆਂ ਕਰਨ ਤੋਂ ਬਾਅਦ 30–60 ਮਿੰਟ

Azure Developer CLI ਨਾਲ ਸਿਰਫ਼ ਪੜ੍ਹਨ ਲਈ Flask API ਡਿਪਲੌਇ ਕਰੋ (`azd`). ਇਹ ਨਮੂਨਾ ਵਰਤਦਾ ਹੈ
Microsoft Entra ਟੋਕਨ, SQL ਪਾਸਵਰਡਾਂ ਦੀ ਬਜਾਏ। ਇੱਕ ਪ੍ਰਬੰਧਿਤ ਪਛਾਣ ਇੱਕ Azure
ਪਛਾਣ ਹੈ ਜੋ ਤੁਹਾਡੀ ਐਪਲੀਕੇਸ਼ਨ ਨੂੰ ਸੌਂਪੀ ਜਾਂਦੀ ਹੈ; Azure ਇਸ ਦੇ ਪ੍ਰਮਾਣ ਪੱਤਰ ਮੁਹੱਈਆ ਕਰਦਾ ਹੈ।

ਉਹੀ **Dockerfile ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਅਤੇ Linux App Service ਵਿੱਚ ਚੱਲਦਾ ਹੈ**. ਸਰੋਤ/ZIP
ਤੈਨਾਤੀ ਦੇ ਉਲਟ, ਇਹ ਅਸਲ Microsoft SQL ODBC ਸਿਸਟਮ ਡਰਾਈਵਰ ਦੇ ਨਾਲ-ਨਾਲ
Python ਪੈਕੇਜ ਵੀ ਇੰਸਟਾਲ ਕਰਦਾ ਹੈ। ਕਿਸੇ ਪਾਸਵਰਡ, API ਕੁੰਜੀ ਜਾਂ ਰਜਿਸਟਰੀ ਐਡਮਿਨ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਦੀ
ਲੋੜ ਨਹੀਂ ਹੈ।

## ਤੁਸੀਂ ਕੀ ਸਿੱਖੋਗੇ

ਤੁਸੀਂ ਬੁਨਿਆਦੀ ਢਾਂਚੇ ਦੀ ਵਿਵਸਥਾ ਕਰੋਗੇ, ਡੇਟਾਬੇਸ ਨੂੰ ਡਿਪਲਾਇਮੈਂਟ
ਪ੍ਰਸ਼ਾਸਕ ਵਜੋਂ ਸ਼ੁਰੂ ਕਰੋਗੇ, ਅਤੇ ਫਿਰ API ਨੂੰ ਸਿਰਫ਼ ਪੜ੍ਹਨ ਦੀ ਇਜਾਜ਼ਤ ਵਾਲੀ ਵੱਖਰੀ ਪਛਾਣ ਵਜੋਂ ਚਲਾਓਗੇ।

ਤੁਸੀਂ ਇਹ ਵੀ ਪਛਾਣੋਗੇ: ਗੁੰਮ ਉਤਪਾਦ (404) ਅਤੇ ਡਾਟਾਬੇਸ ਦੀ ਅਣਉਪਲਬਧਤਾ ਵਿਚਕਾਰ ਫ਼ਰਕ (503 ਸਥਿਤੀ
ਰੇਡੀਨੈੱਸ ਐਂਡਪੌਇੰਟ 'ਤੇ)ਅਤੇ Azure subscription ਤੋਂ ਬਿਨਾਂ ਸਥਾਨਕ ਟੈਸਟ ਵੀ ਚਲਾਓਗੇ।

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service container — Flask]
    Web -->|Entra managed identity + encrypted ODBC| SQL[Azure SQL — products]
    Bootstrap[Deployer's CLI identity — bootstrap only] --> SQL
    ACR[Container Registry] -->|Managed identity pull| Web
    Web -. OpenTelemetry requests and application logs .-> AI[Application Insights]
```

ਸਰੋਤ: ਸਮਰਪਿਤ ਸਰੋਤ ਸਮੂਹ, B1 Linux App Service plan, ਕੰਟੇਨਰ Web App,
Basic Azure Container Registry, ਉਪਭੋਗਤਾ-ਨਿਰਧਾਰਤ ਪ੍ਰਬੰਧਿਤ ਪਛਾਣ, ਸਿਰਫ਼ Entra ਵਾਲਾ SQL
ਸਰਵਰ, Basic 2-GB SQL ਡਾਟਾਬੇਸ, Application Insights, ਅਤੇ Log Analytics।

## ਪੂਰਵ-ਸ਼ਰਤਾਂ

ਡਿਪਲੌਇਮੈਂਟ ਲਈ, ਹੇਠਾਂ ਦਿੱਤੇ ਟੂਲ ਇੰਸਟਾਲ ਕਰੋ। Docker ਵਿੱਚ Linux ਕੰਟੇਨਰ ਚੱਲ ਰਹੇ ਹੋਣੇ ਲਾਜ਼ਮੀ ਹਨ।
ਹੋਸਟ Python ਸਿਰਫ਼ ਸਟੈਂਡਰਡ-ਲਾਇਬ੍ਰੇਰੀ ਡਿਪਲੌਇਮੈਂਟ hooks ਚਲਾਉਂਦਾ ਹੈ; ਇਸਨੂੰ ਲੋੜ ਨਹੀਂ ਪੈਂਦੀ
Flask, pyodbc, ਜਾਂ ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਇੰਸਟਾਲ ਕੀਤੇ ODBC ਡਰਾਈਵਰ ਦੀ।

ਵਰਤੋ **ਉਹੀ Azure ਖਾਤਾ, ਟੈਨੈਂਟ ਅਤੇ ਸਬਸਕ੍ਰਿਪਸ਼ਨ** ਲਈ `az` ਅਤੇ `azd`.
ਮੂਲ ਟੈਂਪਲੇਟ ਇੱਕ ਮਨੁੱਖੀ ਡਿਪਲੋਇਮੈਂਟ ਵਰਤੋਂਕਾਰ ਦੀ ਉਮੀਦ ਕਰਦਾ ਹੈ, CI ਸੇਵਾ ਪ੍ਰਿੰਸੀਪਲ ਦੀ ਨਹੀਂ।

• **Azure Developer CLI:** ਸਥਿਰ `azd` **1.40.1 ਜਾਂ ਇਸ ਤੋਂ ਬਾਅਦ ਦਾ ਸੰਸਕਰਣ**, App Service ਕੰਟੇਨਰ ਡਿਪਲੌਇਮੈਂਟ ਸਹਾਇਤਾ ਸਮੇਤ।
• **Azure CLI:** ਅਜਿਹੀ ਪਛਾਣ ਨਾਲ ਸਾਈਨ ਇਨ ਕਰੋ ਜੋ SQL Entra ਪ੍ਰਸ਼ਾਸਕ ਬਣ ਸਕਦੀ ਹੋਵੇ।
• **Docker:** Linux ਬਣਾਓ ਅਤੇ ਚਲਾਓ `amd64` ਕੰਟੇਨਰ, ARM ਵਿਕਾਸ ਮਸ਼ੀਨਾਂ ਉੱਤੇ ਵੀ।
• **Python:** hooks ਲਈ ਹੋਸਟ ਉੱਤੇ Python 3.10+; ਐਪਲੀਕੇਸ਼ਨ ਇਮੇਜ ਵਰਤਦੀ ਹੈ **3.15.3**, 2026-12-10 ਨੂੰ ਤਸਦੀਕ ਕੀਤੀ ਨਵੀਨਤਮ ਸਥਿਰ ਰਿਲੀਜ਼।
• **PowerShell 7:** Windows azd hooks ਲਈ ਲੋੜੀਂਦਾ ਹੈ। POSIX hooks ਵਰਤਦੇ ਹਨ `sh` ਅਤੇ `python3`.
• **Azure ਅਨੁਮਤੀਆਂ:** ਸਰੋਤ ਬਣਾਉਣਾ ਅਤੇ `Microsoft.Authorization/roleAssignments/write`, ਉਦਾਹਰਨ ਵਜੋਂ, ਡਿਪਲੌਇਮੈਂਟ ਸਕੋਪ ਉੱਤੇ Contributor ਅਤੇ Role Based Access Control Administrator। ਪ੍ਰੋਵਿਜ਼ਨਿੰਗ ਐਪ ਨੂੰ ACR-scoped AcrPull ਅਤੇ ਡਿਪਲੌਇਰ ਨੂੰ AcrPush ਨਿਰਧਾਰਤ ਕਰਦੀ ਹੈ।
• **ਨੈੱਟਵਰਕਿੰਗ:** ਆਪਣੀ ਮਸ਼ੀਨ ਦਾ ਜਨਤਕ ਆਊਟਬਾਊਂਡ IPv4 ਪਤਾ ਜਾਣੋ। VPN ਜਾਂ ਕਾਰਪੋਰੇਟ ਪ੍ਰੌਕਸੀ ਉਹ ਪਤਾ ਬਦਲ ਸਕਦੀ ਹੈ ਜੋ SQL ਨੂੰ ਦਿਸਦਾ ਹੈ।

```powershell
azd version
az version
docker version
azd auth login
az login
```

Python ਨਿਰਭਰਤਾਵਾਂ ਨੂੰ 2026-12-10 ਨੂੰ ਜਾਂਚੀਆਂ ਗਈਆਂ ਸਥਿਰ ਰਿਲੀਜ਼ਾਂ ਨਾਲ ਪਿੰਨ ਕੀਤਾ ਗਿਆ ਹੈ:
Flask 3.1.3, pyodbc 5.5.0, Gunicorn 27.0.1, azure-identity 1.27.1, ਅਤੇ
microsoft-opentelemetry 1.6.0। ਇਮੇਜ Debian 13 (Trixie)ਦੀ ਵਰਤੋਂ ਕਰਦੀ ਹੈ, ਜਿਸ ਨੂੰ
Microsoft ODBC Driver 18 ਦੁਆਰਾ ਸਮਰਥਨ ਮਿਲਦਾ ਹੈ, ਅਤੇ ਇਹ ਮੌਜੂਦਾ `msodbcsql18` ਪੈਕੇਜ ਨੂੰ
Microsoft ਦੇ Debian 13 ਰਿਪੋਜ਼ਟਰੀ ਤੋਂ ਇੰਸਟਾਲ ਕਰਦੀ ਹੈ। ਬਿਲਡ ਦੌਰਾਨ ਇਸ ਡਰਾਈਵਰ ਦਾ EULA ਸਵੀਕਾਰ ਕਰਨਾ ਲਾਜ਼ਮੀ ਹੈ।
Docker ਬਿਲਡ ਮੂਲ ਰੂਪ ਵਿੱਚ ਜਨਤਕ PyPI ਇੰਡੈਕਸ ਵਰਤਦਾ ਹੈ; `PYTHON_PACKAGE_INDEX` ਇੱਕ
ਸੰਸਥਾ ਦੇ ਭਰੋਸੇਯੋਗ HTTPS ਪੈਕੇਜ ਮਿਰਰ ਲਈ ਵਿਕਲਪੀ ਬਿਲਡ ਆਰਗੂਮੈਂਟ ਹੈ।
ਮਿਰਰ ਦੇ ਪ੍ਰਮਾਣ ਪੱਤਰ ਕਦੇ ਵੀ ਬਿਲਡ ਆਰਗੂਮੈਂਟਾਂ ਵਿੱਚ ਨਾ ਰੱਖੋ।

## ਤੈਨਾਤ ਕਰੋ ਅਤੇ ਸ਼ੁਰੂ ਕਰੋ

ਹੇਠਾਂ ਦਿੱਤੀਆਂ ਕਮਾਂਡਾਂ ਰਿਪੋਜ਼ਟਰੀ ਦੇ ਰੂਟ ਤੋਂ PowerShell ਵਰਤਦੀਆਂ ਹਨ। ਆਪਣਾ
ਪਬਲਿਕ IPv4 ਪਤਾ ਨਿੱਜੀ ਤੌਰ 'ਤੇ ਦਿਓ; ਖਾਤੇ ਦੀ ਜਾਣਕਾਰੀ ਜਾਂ ਟੋਕਨ
Git, ਇਸ਼ੂਜ਼ ਜਾਂ ਲੌਗਾਂ ਵਿੱਚ ਨਾ ਪੇਸਟ ਕਰੋ। `azd` ਅਣਡਿੱਠੀ ਕੀਤੀ `.azure`
ਡਾਇਰੈਕਟਰੀ ਦੇ ਅੰਦਰ ਵਾਤਾਵਰਣ ਮੁੱਲ ਸਟੋਰ ਕਰਦਾ ਹੈ।

ਪ੍ਰੋਵਿਜ਼ਨਿੰਗ Azure ਸਰੋਤਾਂ ਵਿੱਚ ਬਦਲਾਅ ਕਰਦੀ ਹੈ ਅਤੇ ਦਸਤਾਵੇਜ਼ਬੱਧ ਰੋਲ ਅਸਾਈਨਮੈਂਟ ਬਣਾਉਂਦੀ ਹੈ।
ਇਸਨੂੰ ਚਲਾਉਣ ਤੋਂ ਪਹਿਲਾਂ ਟੈਂਪਲੇਟ ਅਤੇ ਲਾਗਤ ਦੇ ਪ੍ਰਭਾਵਾਂ ਦੀ ਸਮੀਖਿਆ ਕਰੋ।

```powershell
Set-Location examples\database-app
azd env new sql-demo
azd env set SQL_CLIENT_IP (Read-Host "Your public outbound IPv4 address")
azd provision
azd deploy
$WebUrl = azd env get-value WEB_APP_URI
```

ਪ੍ਰੋਂਪਟ ਆਉਣ 'ਤੇ ਕੋਈ ਸਮਰਥਿਤ ਖੇਤਰ ਚੁਣੋ। `AZURE_PRINCIPAL_ID`, ਜੋ azd ਵੱਲੋਂ ਪ੍ਰਦਾਨ ਕੀਤਾ ਗਿਆ ਹੈ,
SQL Entra ਪ੍ਰਸ਼ਾਸਕ ਬਣ ਜਾਂਦਾ ਹੈ। SQL ਪਾਸਵਰਡ ਰਾਹੀਂ ਪ੍ਰਮਾਣੀਕਰਨ ਬੰਦ ਹੈ।
ਪ੍ਰੋਵਿਜ਼ਨਿੰਗ ਨਾਲ ਕੰਟੇਨਰ ਇਮੇਜ ਦਾ ਹਵਾਲਾ ਬਕਾਇਆ ਰਹਿੰਦਾ ਹੈ; ਸਾਈਟ ਸੇਵਾ ਦੇਣੀ ਸ਼ੁਰੂ ਕਰਦੀ ਹੈ
ਐਪਲੀਕੇਸ਼ਨ ਨੂੰ ਸਿਰਫ਼ ਉਸ ਤੋਂ ਬਾਅਦ `azd deploy` ਇਸਦੀ ਇਮੇਜ ਬਣਾਉਂਦਾ, ਪੁਸ਼ ਕਰਦਾ ਅਤੇ ਚੁਣਦਾ ਹੈ।

ਇਹ `postprovision` ਹੁੱਕ:

1. ਐਪਲੀਕੇਸ਼ਨ ਇਮੇਜ ਦੀ ਵਿਲੱਖਣ ਟੈਗ ਵਾਲੀ ਸਥਾਨਕ ਕਾਪੀ ਬਣਾਉਂਦਾ ਹੈ।
2. ਤੁਹਾਡੇ Azure CLI ਸੈਸ਼ਨ ਤੋਂ SQL-ਸਕੋਪ ਵਾਲਾ ਐਕਸੈਸ ਟੋਕਨ ਪ੍ਰਾਪਤ ਕਰਦਾ ਹੈ, ਇਸ ਦੀ ਵਰਤੋਂ ਕਰਦਿਆਂ
   ਪ੍ਰਦਾਨ ਕੀਤੀ ਸਬਸਕ੍ਰਿਪਸ਼ਨ।
3. ਉਹ ਟੋਕਨ ਥੋੜ੍ਹੇ ਸਮੇਂ ਲਈ ਚੱਲਣ ਵਾਲੇ ਕੰਟੇਨਰ ਨੂੰ ਦਿੰਦਾ ਹੈ, **stdin**, ਕਮਾਂਡ ਆਰਗੂਮੈਂਟਾਂ ਵਜੋਂ ਨਹੀਂ,
   ਇਨਵਾਇਰਨਮੈਂਟ ਫ਼ਾਈਲ, ਇਮੇਜ ਲੇਅਰ ਜਾਂ ਡਿਪਲੌਇਮੈਂਟ ਆਉਟਪੁੱਟਾਂ ਵਿੱਚ।
4. ਬਣਾਉਂਦਾ ਹੈ `dbo.products` ਅਤੇ ਪੰਜ ਕਤਾਰਾਂ ਸਿਰਫ਼ ਉਦੋਂ ਭਰਦਾ ਹੈ ਜਦੋਂ ਟੇਬਲ ਖਾਲੀ ਹੋਵੇ।
5. ਐਪ ਦੀ ਮੈਨੇਜਡ ਆਈਡੈਂਟਿਟੀ ਲਈ ਇੱਕ ਕੰਟੇਨਡ ਡਾਟਾਬੇਸ ਯੂਜ਼ਰ ਬਣਾਉਂਦਾ ਹੈ ਅਤੇ ਇਸਨੂੰ ਇਹ ਅਧਿਕਾਰ ਦਿੰਦਾ ਹੈ
   **SELECT ਦੀ ਇਜਾਜ਼ਤ `dbo.products` ਸਿਰਫ਼**. ਸਪਸ਼ਟ SID-ਆਧਾਰਿਤ ਬਣਾਉਣ ਨਾਲ ਇਹ ਲੋੜ ਨਹੀਂ ਰਹਿੰਦੀ ਕਿ
   SQL ਸਰਵਰ ਦੀ ਆਈਡੈਂਟਿਟੀ ਨੂੰ ਡਾਇਰੈਕਟਰੀ ਪੜ੍ਹਨ ਦੀਆਂ ਇਜਾਜ਼ਤਾਂ ਦਿੱਤੀਆਂ ਜਾਣ। ਲਈ `TYPE = E`
   ਮੈਨੇਜਡ ਆਈਡੈਂਟਿਟੀਆਂ ਵਿੱਚ, ਇਹ SID ਆਈਡੈਂਟਿਟੀ ਦੀ **ਕਲਾਇੰਟ ID**, ਨੂੰ ਦਰਸਾਉਂਦਾ ਹੈ, ਨਾ ਕਿ ਇਸਦੀ
   ਆਬਜੈਕਟ/ਪ੍ਰਿੰਸੀਪਲ ID ਨੂੰ। ਹੂਕ ਪੜ੍ਹਦਾ ਹੈ `WEB_IDENTITY_CLIENT_ID`; ਐਪ ਇਹੀ ਆਈਡੈਂਟਿਟੀ ਚੁਣਦਾ ਹੈ
   ਇਸ ਰਾਹੀਂ `AZURE_CLIENT_ID`। ਪ੍ਰਿੰਸੀਪਲ ID ਇਨ੍ਹਾਂ ਲਈ ਸਹੀ ਰਹਿੰਦੇ ਹਨ
   Azure ਰੋਲ ਅਸਾਈਨਮੈਂਟਾਂ ਲਈ, ਪਰ ਇਸ SQL SID ਵਾਸਤੇ ਇਨ੍ਹਾਂ ਦੀ ਵਰਤੋਂ ਨਹੀਂ ਕਰਨੀ ਚਾਹੀਦੀ।
6. ਪਰਮਾਣੂ ਢੰਗ ਨਾਲ ਕਮਿਟ ਕਰਦਾ ਹੈ, ਜਾਂ ਅਸਫਲਤਾ ਹੋਣ 'ਤੇ ਰੋਲਬੈਕ ਕਰਦਾ ਹੈ, ਫਿਰ ਆਪਣਾ ਕੰਟੇਨਰ ਅਤੇ
   ਵਿਲੱਖਣ ਟੈਗ ਵਾਲੀ ਇਮੇਜ ਹਟਾ ਦਿੰਦਾ ਹੈ। ਟ੍ਰਾਂਜ਼ੈਕਸ਼ਨਲ ਐਪਲੀਕੇਸ਼ਨ ਲੌਕ ਬੂਟਸਟਰੈਪ ਰਨ ਨੂੰ ਕ੍ਰਮਵਾਰ ਕਰਦਾ ਹੈ।
   ਟ੍ਰਾਂਜ਼ੈਕਸ਼ਨ ਦੀ ਮਲਕੀਅਤ ODBC ਕੋਲ ਰਹਿੰਦੀ ਹੈ (`autocommit=False` ਅਤੇ
   `commit()`/`rollback()`); ਕੋਈ ਸਪਸ਼ਟ SQL `BEGIN TRANSACTION` ਇਸ ਤੋਂ ਇਲਾਵਾ ਨਹੀਂ ਜੋੜਿਆ ਜਾਂਦਾ।
   ਕਮਿਟ ਅਤੇ ਕਨੈਕਸ਼ਨ ਬੰਦ ਹੋਣ ਦੀ ਪ੍ਰਕਿਰਿਆ ਪੂਰੀ ਹੋਣ ਤੋਂ ਬਾਅਦ ਹੀ ਸਫਲਤਾ ਲੌਗ ਕੀਤੀ ਜਾਂਦੀ ਹੈ।

ਐਪ ਸ਼ੁਰੂਆਤ ਵੇਲੇ ਕਦੇ ਵੀ ਸਕੀਮਾ ਇਨੀਸ਼ੀਅਲਾਈਜ਼ ਨਹੀਂ ਕਰਦੀ ਅਤੇ ਨਾ ਹੀ ਡਾਟਾ ਸੀਡ ਕਰਦੀ ਹੈ, ਅਤੇ ਇਸ ਕੋਲ ਕੋਈ DDL/ਲਿਖਣ ਦੀਆਂ
ਇਜਾਜ਼ਤਾਂ ਨਹੀਂ ਹਨ। Gunicorn ਸਿਰਫ਼ ਬੇਨਤੀਆਂ ਸਰਵ ਕਰਦਾ ਹੈ। ਬੂਟਸਟਰੈਪ SQL ਦੇ
ਤਿਆਰ ਹੋਣ ਦੀ ਸਥਿਤੀ ਲਈ ਥੋੜ੍ਹੀ ਦੇਰ ਮੁੜ ਕੋਸ਼ਿਸ਼ ਕਰਦਾ ਹੈ। ਜੇ ਇਹ ਅਸਫਲ ਹੋਵੇ, ਤਾਂ ਆਪਣੀ CLI ਪਛਾਣ, SQL Entra ਪ੍ਰਸ਼ਾਸਕ, ਅਤੇ
ਫਾਇਰਵਾਲ ਪਤੇ ਦੀ ਜਾਂਚ ਕਰੋ, ਫਿਰ ਮੁੜ ਕੋਸ਼ਿਸ਼ ਕਰੋ:

```powershell
azd hooks run postprovision
azd deploy
```

ਮਿਟਾਉਣਾ/ਐਪਲੀਕੇਸ਼ਨ ਪਛਾਣ ਬਦਲਣ ਨਾਲ ਮੌਜੂਦਾ
SQL ਯੂਜ਼ਰ: ਬੂਟਸਟਰੈਪ ਫੇਲ੍ਹ ਹੁੰਦਾ ਹੈ, ਤਾਂ ਜੋ ਪ੍ਰਸ਼ਾਸਕ ਪਹਿਲਾਂ ਉਸ ਯੂਜ਼ਰ ਦੀ ਸਮੀਖਿਆ ਕਰ ਸਕੇ।
ਇਸ ਨਮੂਨੇ ਦੇ ਪੁਰਾਣੇ ਪਾਸਵਰਡ-ਅਧਾਰਿਤ ਵਰਜਨ ਤੋਂ ਮਾਈਗ੍ਰੇਸ਼ਨ ਲਈ ਇੱਕ
**ਨਵਾਂ azd ਵਾਤਾਵਰਣ**; ਮੌਜੂਦਾ ਸਰਵਰ ਦੀ ਪ੍ਰਮਾਣਿਕਤਾ ਅਤੇ ਯੂਜ਼ਰਾਂ ਨੂੰ ਬਦਲਣਾ
ਇੱਕ ਵੱਖਰੀ ਪ੍ਰਸ਼ਾਸਕੀ ਮਾਈਗ੍ਰੇਸ਼ਨ ਹੈ।

## ਤੈਨਾਤ ਕੀਤੀ API ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ

ਤੈਨਾਤੀ ਤੋਂ ਬਾਅਦ, ਹੇਠਾਂ ਦਿੱਤੇ endpoints ਨੂੰ ਕਾਲ ਕਰੋ। API ਵਿੱਚ ਕੋਈ browser UI ਜਾਂ ਲਿਖਣ ਵਾਲੇ
routes ਨਹੀਂ ਹਨ। ਇੱਕ ਖਾਲੀ ਟੇਬਲ ਵੈਧ ਹੈ; ਅਛੂਤੇ ਡੇਟਾਬੇਸ ਵਿੱਚ ਤੁਹਾਨੂੰ ਪੰਜ
ਉਤਪਾਦ ਦਿਖਾਈ ਦੇਣੇ ਚਾਹੀਦੇ ਹਨ।

`/health` ਜਾਂਚਦਾ ਹੈ ਕਿ ਐਪ ਕਵੇਰੀ ਕਰ ਸਕਦੀ ਹੈ **ਅਸਲ ਉਤਪਾਦਾਂ ਦੀ ਟੇਬਲ**, ਨਾ ਕਿ ਸਿਰਫ਼
ਕਨੈਕਸ਼ਨ ਖੋਲ੍ਹਣਾ। ਇਸ ਲਈ ਇਹ ਗੁੰਮ ਸਕੀਮਾ ਅਤੇ ਗੁੰਮ SELECT
ਇਜਾਜ਼ਤ ਦੇ ਨਾਲ ਨਾਲ ਕਨੈਕਸ਼ਨ ਦੀਆਂ ਨਾਕਾਮੀਆਂ ਨੂੰ ਵੀ ਪਛਾਣਦਾ ਹੈ।

```powershell
curl.exe --fail-with-body "$WebUrl/"
curl.exe --fail-with-body "$WebUrl/health"
curl.exe --fail-with-body "$WebUrl/products"
curl.exe --fail-with-body "$WebUrl/products/1"
curl.exe -i "$WebUrl/products/999"
```

ਉਮੀਦਿਤ: home 200; health 200 ਨਾਲ `status: healthy`; ਪੰਜ ਉਤਪਾਦ; Laptop ਦੀ ਕੀਮਤ
1299.99; ਗੈਰ-ਮੌਜੂਦ ID 404। ਡਾਟਾਬੇਸ ਦੀ ਨਾਕਾਮੀ ਨਾਲ health 503 ਅਤੇ query 500 ਵਾਪਸ ਮਿਲਦੇ ਹਨ,
ਆਮ ਗਲਤੀ ਸੁਨੇਹਿਆਂ ਨਾਲ ਜੋ ਕਨੈਕਸ਼ਨ ਦੀ ਜਾਣਕਾਰੀ ਨਹੀਂ ਦੱਸਦੇ/ਖਾਤੇ ਦੇ ਵੇਰਵੇ।

## Azure ਤੋਂ ਬਿਨਾਂ ਸਥਾਨਕ ਵੈਲੀਡੇਸ਼ਨ

ਇਹ ਕਮਾਂਡਾਂ ਅਸਲ ਰਨਟਾਈਮ ਬਣਾਉਂਦੀਆਂ ਹਨ ਅਤੇ ਮਿਆਰੀ ਲਾਇਬ੍ਰੇਰੀ ਦੇ ਯੂਨਿਟ ਟੈਸਟ ਚਲਾਉਂਦੀਆਂ ਹਨ।
ਟੈਸਟ SQL ਕਨੈਕਸ਼ਨਾਂ ਅਤੇ ਪ੍ਰਮਾਣ ਪੱਤਰਾਂ ਦੀ ਨਕਲ ਕਰਦੇ ਹਨ, **ਨਾ ਕਿ** Flask ਰੂਟਿੰਗ ਜਾਂ ਜਵਾਬ ਦੀ
ਸੀਰੀਅਲਾਈਜ਼ੇਸ਼ਨ। ਕਿਸੇ Azure ਲੌਗਇਨ, SQL ਸੇਵਾ, ਸੀਕ੍ਰੇਟ ਜਾਂ ਟੈਲੀਮੈਟਰੀ ਮੰਜ਼ਿਲ ਦੀ
ਲੋੜ ਨਹੀਂ ਹੈ।

ਹੇਠਾਂ ਦਿੱਤਾ HTTP fixture ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ **ਮੌਕ ਕੀਤਾ SQL**: ਇਹ Gunicorn ਅਤੇ
HTTP contract ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ, ਨਾ ਕਿ Azure SQL authentication ਜਾਂ SQL syntax ਦੀ। ਟੈਸਟ ਫ਼ਾਈਲਾਂ ਨੂੰ ਬਾਹਰ ਰੱਖਿਆ ਜਾਂਦਾ ਹੈ
ਐਪਲੀਕੇਸ਼ਨ ਇਮੇਜ ਤੋਂ।

```powershell
docker build --platform linux/amd64 -t database-app:local .\src\web
$Sample = (Get-Location).Path
docker run --rm --platform linux/amd64 --mount "type=bind,source=$Sample,target=/sample,readonly" `
  database-app:local python -m unittest discover -s /sample/tests -v
```

ਲਾਈਵ ਸਥਾਨਕ HTTP ਸਮੋਕ ਟੈਸਟ ਲਈ, ਇੱਕ ਵਿਲੱਖਣ ਕੰਟੇਨਰ ਨਾਮ ਅਤੇ ਅਣਵਰਤਿਆ ਪੋਰਟ ਚੁਣੋ:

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

ਬੇਨਤੀਆਂ ਭੇਜਣ ਤੋਂ ਪਹਿਲਾਂ Gunicorn ਦੇ ਸ਼ੁਰੂ ਹੋਣ ਲਈ ਥੋੜ੍ਹਾ ਇੰਤਜ਼ਾਰ ਕਰੋ। ਅਸਫਲਤਾਵਾਂ ਦੀ ਜਾਂਚ ਕਰਨ ਲਈ,
ਇਮੇਜ ਨੂੰ ਆਮ ਤਰੀਕੇ ਨਾਲ ਚਲਾਓ **SQL ਸੈਟਿੰਗਾਂ ਤੋਂ ਬਿਨਾਂ**: `/` 200 ਰਹਿੰਦਾ ਹੈ ਅਤੇ `/health`
503 ਵਾਪਸ ਕਰਦਾ ਹੈ। ਜਾਣਬੁੱਝ ਕੇ ਕੋਈ ਰਨਟਾਈਮ ਸਵਿੱਚ ਨਹੀਂ ਹੈ ਜੋ ਨਕਲੀ ਡਾਟਾਬੇਸ ਨੂੰ ਸਮਰੱਥ ਕਰੇ।

ਪ੍ਰੋਵਿਜ਼ਨਿੰਗ ਕੀਤੇ ਬਿਨਾਂ ਇੰਫ੍ਰਾਸਟਰੱਕਚਰ ਕੰਪਾਇਲ ਕਰੋ:

```powershell
az bicep build --file .\infra\main.bicep --stdout | Out-Null
```

## ਅਸਲ SQL ਨਾਲ ਸਥਾਨਕ ਵਿਕਾਸ

ਨੇਟਿਵ ਵਿਕਾਸ ਲਈ ਸਥਾਪਤ Python 3.15 ਅਤੇ Microsoft ODBC Driver 18 ਦੀ ਵਰਤੋਂ ਕਰੋ।
ਐਪ ਤੁਹਾਡੀ Azure CLI ਪਛਾਣ ਦੀ ਵਰਤੋਂ ਕਰਦੀ ਹੈ ਜਦੋਂ `AZURE_CLIENT_ID` ਸੈੱਟ ਨਹੀਂ ਹੁੰਦਾ। Azure ਸੈੱਟ ਕਰਦਾ ਹੈ
ਉਸ ਵੇਰੀਏਬਲ ਨੂੰ ਡਿਪਲੌਇ ਕੀਤੇ ਕੰਟੇਨਰ ਵਿੱਚ ਨਿਰਧਾਰਤ ਕੀਤੀ ਮੈਨੇਜਡ ਪਛਾਣ 'ਤੇ।

ਪਹਿਲਾਂ ਤੋਂ ਸੈੱਟ ਅੱਪ ਕੀਤੇ SQL Entra ਪ੍ਰਸ਼ਾਸਕ ਵਜੋਂ ਸਾਈਨ ਇਨ ਕਰੋ, ਜਾਂ ਕਿਸੇ ਪ੍ਰਸ਼ਾਸਕ ਨੂੰ
ਉਚਿਤ ਡਾਟਾਬੇਸ ਅਨੁਮਤੀਆਂ ਵਾਲਾ ਵੱਖਰਾ ਡਿਵੈਲਪਰ ਯੂਜ਼ਰ ਬਣਾਉਣ ਲਈ ਕਹੋ। ਯਕੀਨੀ ਬਣਾਓ ਕਿ
ਡਿਵੈਲਪਰ ਫਾਇਰਵਾਲ ਨਿਯਮ ਤੁਹਾਡੇ ਮੌਜੂਦਾ ਆਊਟਬਾਊਂਡ ਪਤੇ ਨਾਲ ਮੇਲ ਖਾਂਦਾ ਹੈ।

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --index-url https://pypi.org/simple -r .\src\web\requirements.txt
$env:SQL_SERVER = azd env get-value SQL_SERVER
$env:SQL_DATABASE = azd env get-value SQL_DATABASE
Remove-Item Env:AZURE_CLIENT_ID -ErrorAction SilentlyContinue
python .\src\web\app.py
```

`.env.sample` ਇੱਕ ਹਵਾਲਾ ਹੈ, **ਆਪਣੇ ਆਪ ਲੋਡ ਨਹੀਂ ਹੁੰਦਾ**. ਐਪ ਇੱਕ
ਵੱਖਰੇ ਹੋਸਟਨਾਮ/ਡਾਟਾਬੇਸ ਸੈਟਿੰਗਾਂ ਤੋਂ ਐਨਕ੍ਰਿਪਟ ਕੀਤੀ ਕਨੈਕਸ਼ਨ ਸਟ੍ਰਿੰਗ ਬਣਾਉਂਦੀ ਹੈ ਅਤੇ ਪ੍ਰਦਾਨ ਕਰਦੀ ਹੈ
ਹਰ ਕਨੈਕਸ਼ਨ ਲਈ ਇੱਕ ਨਵਾਂ Entra ਐਕਸੈੱਸ ਟੋਕਨ। ODBC ਪੂਲਿੰਗ ਬੰਦ ਹੈ, ਇਸ ਲਈ
ਟੋਕਨ-ਪ੍ਰਮਾਣਿਤ ਬੰਦ ਕਨੈਕਸ਼ਨਾਂ ਨੂੰ ਅਣਉਮੀਦ ਤੌਰ 'ਤੇ ਮੁੜ ਵਰਤਿਆ ਨਹੀਂ ਜਾਂਦਾ।

## ਮਾਨੀਟਰਨਿੰਗ ਅਤੇ ਟ੍ਰਬਲਸ਼ੂਟਿੰਗ

ਐਪਲੀਕੇਸ਼ਨ ਵਰਤਦੀ ਹੈ **Microsoft OpenTelemetry Distro**, ਜਿਸ ਦੀ ਹੁਣ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ
ਨਵੇਂ Python ਇੰਸਟਰੂਮੈਂਟੇਸ਼ਨ ਅਤੇ OpenCensus ਮਾਈਗ੍ਰੇਸ਼ਨਾਂ ਲਈ Microsoft Learn ਵੱਲੋਂ।
ਇਹ Flask ਤੋਂ ਪਹਿਲਾਂ ਸ਼ੁਰੂਆਤੀਕਰਨ ਕਰਦੀ ਹੈ ਅਤੇ ਸਿਰਫ਼ ਨਾਂ ਦਿੱਤੇ ਹੋਏ `database_app` logger
Application Insights ਦੀਆਂ ਸੈਟਿੰਗਾਂ ਇਨਫ੍ਰਾਸਟ੍ਰਕਚਰ ਰਾਹੀਂ ਦਿੱਤੀਆਂ ਜਾਂਦੀਆਂ ਹਨ, ਨਾ ਕਿ ਕਮਿਟ ਕੀਤੀਆਂ ਜਾਣ ਵਾਲੀਆਂ
ਕਨੈਕਸ਼ਨ ਸਟ੍ਰਿੰਗਾਂ ਜਾਂ ਛਾਪੇ ਗਏ ਡਿਪਲੌਇਮੈਂਟ ਆਉਟਪੁੱਟਾਂ ਵਜੋਂ।

ਆਟੋਮੈਟਿਕ Flask ਬੇਨਤੀ ਟੈਲੀਮੈਟਰੀ ਅਤੇ ਨਾਮ ਵਾਲੇ ਐਪਲੀਕੇਸ਼ਨ ਲੌਗ ਸਮਰੱਥ ਹੁੰਦੇ ਹਨ ਜਦੋਂ
`APPLICATIONINSIGHTS_CONNECTION_STRING` ਮੌਜੂਦ ਹੁੰਦਾ ਹੈ। ਇਹ **ਨਹੀਂ** ਕੌਂਫਿਗਰ ਕਰਦਾ
SQL ਆਡਿਟਿੰਗ, SQL ਨਿਰਭਰਤਾ ਸਪੈਨ, ਅਲਰਟਾਂ ਜਾਂ ਨਿੱਜੀ ਨੈੱਟਵਰਕਿੰਗ ਨੂੰ। ਸਥਾਨਕ ਟੈਸਟ
ਟੈਲੀਮੈਟਰੀ ਨੂੰ ਅਸਮਰੱਥ ਛੱਡਦੇ ਹਨ। Microsoft ਅਤੇ Azure Monitor
ਡਿਸਟ੍ਰੋਜ਼ ਨੂੰ ਇੱਕੋ ਪ੍ਰਕਿਰਿਆ ਵਿੱਚ ਸ਼ੁਰੂ ਨਾ ਕਰੋ, ਜਾਂ App Service ਦੀ ਡੁਪਲੀਕੇਟ ਆਟੋ-ਇੰਸਟਰੂਮੈਂਟੇਸ਼ਨ ਸਮਰੱਥ ਨਾ ਕਰੋ।

ਬੇਨਤੀਆਂ ਤੋਂ ਬਾਅਦ, ingestion delay ਨੂੰ ਧਿਆਨ ਵਿੱਚ ਰੱਖਦੇ ਹੋਏ Application Insights Logs ਦੀ ਜਾਂਚ ਕਰੋ:

```kusto
requests
| where timestamp > ago(1h)
| project timestamp, name, resultCode, success
```

• **ਚਿੱਤਰ ਡਿਪਲੌਇਮੈਂਟ ਅਸਫਲ ਹੁੰਦੀ ਹੈ:** azd ਵਰਜਨ, Docker, ACR endpoint ਦੇ ਆਉਟਪੁੱਟ ਅਤੇ registry role-assignment ਦੇ ਫੈਲਾਅ ਦੀ ਜਾਂਚ ਕਰੋ। ਦੁਬਾਰਾ ਕੋਸ਼ਿਸ਼ ਕਰੋ `azd deploy` ਫੈਲਾਅ ਤੋਂ ਬਾਅਦ; registry ਦੇ admin ਪਾਸਵਰਡ ਚਾਲੂ ਨਾ ਕਰੋ।
• **ODBC ਤਰੁੱਟੀਆਂ:** ਚਿੱਤਰ Driver 18 ਸਥਾਪਤ ਕਰਦੀ ਹੈ ਅਤੇ `libgssapi-krb5-2`। ਮੂਲ ਡਿਵੈਲਪਮੈਂਟ ਲਈ ਵੀ ਇਹੀ ਸਮਰਥਿਤ ਡਰਾਈਵਰ ਲੋੜੀਂਦਾ ਹੈ; ਸਿਰਫ਼ pyodbc ਸਥਾਪਤ ਕਰਨਾ ਕਾਫ਼ੀ ਨਹੀਂ ਹੈ।
• **ਬੂਟਸਟ੍ਰੈਪ ਅਸਫਲ ਹੁੰਦਾ ਹੈ:** ਪੁਸ਼ਟੀ ਕਰੋ ਕਿ CLI ਪਛਾਣ ਅਤੇ ਸਬਸਕ੍ਰਿਪਸ਼ਨ azd ਨਾਲ ਮੇਲ ਖਾਂਦੇ ਹਨ, ਜਾਂਚੋ `SQL_CLIENT_IP`, ਫਿਰ ਹੁੱਕ ਮੁੜ ਚਲਾਓ। ਹੁੱਕ ਜਾਣ-ਬੁੱਝ ਕੇ ਕੱਚੇ ਪ੍ਰਮਾਣ-ਪੱਤਰਾਂ ਵਾਲੀਆਂ/ਡਰਾਈਵਰ ਅਪਵਾਦਾਂ ਨੂੰ ਦਬਾਉਂਦਾ ਹੈ।
  ਅਸਫਲਤਾਵਾਂ ਵਿੱਚ ਸਿਰਫ਼ SQLSTATE ਅਤੇ ਅੰਕੀ SQL ਤਰੁੱਟੀ ਕੋਡ ਦਿੱਤੇ ਜਾਂਦੇ ਹਨ, ਡਰਾਈਵਰ ਦਾ
  SQL ਕੋਡ ਨਾਲ `42000` ਦਰਸਾਉਂਦਾ ਹੈ ਕਿ `40615` SQL ਫਾਇਰਵਾਲ ਨੇ ਕਨੈਕਸ਼ਨ ਰੋਕਿਆ ਹੈ।
  ਪ੍ਰੌਕਸੀ ਰਾਹੀਂ ਵਰਤੀ ਗਈ HTTPS echo-IP ਸੇਵਾ ਵੱਖਰਾ ਜਨਤਕ
  IP ਦੱਸ ਸਕਦੀ ਹੈ, ਉਸ ਬਾਹਰ ਜਾਣ ਵਾਲੇ ਪਤੇ ਤੋਂ ਜਿਸਦੀ ਵਰਤੋਂ SQL/TDS ਕਨੈਕਸ਼ਨ ਕਰਦਾ ਹੈ। ਅਸਲ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ
  SQL ਕਲਾਇੰਟ ਦੇ ਬਾਹਰ ਜਾਣ ਵਾਲੇ IP ਪਤੇ ਦੀ ਨਿੱਜੀ ਤੌਰ 'ਤੇ ਪੁਸ਼ਟੀ ਕਰੋ ਅਤੇ ਸਿਰਫ਼ ਉਸੇ ਖ਼ਾਸ IPv4 ਪਤੇ ਨੂੰ ਮਨਜ਼ੂਰੀ ਦਿਓ;
  ਸਮੱਸਿਆ-ਨਿਵਾਰਨ ਲਈ ਫਾਇਰਵਾਲ ਨੂੰ ਕਦੇ ਵੀ ਸਾਰੇ ਕਲਾਇੰਟ ਪਤਿਆਂ ਲਈ ਖੁੱਲ੍ਹਾ ਨਾ ਕਰੋ।
• **ਸਿਹਤ 503:** ਸਕੀਮਾ, contained user SID, SELECT grant ਅਤੇ SQL ਫਾਇਰਵਾਲ ਦੀ ਜਾਂਚ ਕਰੋ। ਕਨੈਕਸ਼ਨ ਤਰੁੱਟੀ ਤੋਂ ਬਚਣ ਲਈ TLS ਤਸਦੀਕ ਕਦੇ ਵੀ ਬੰਦ ਨਾ ਕਰੋ।
  ਰਨਟਾਈਮ ਲੌਗਾਂ ਵਿੱਚ ਸਿਰਫ਼ SQLSTATE ਅਤੇ ਅੰਕੀ SQL ਕੋਡ ਹੁੰਦੇ ਹਨ। ਲੌਗਇਨ ਅਸਫਲਤਾਵਾਂ ਲਈ,
  ਜਾਂਚੋ ਕਿ SQL SID ਚੁਣੀ ਗਈ ਪ੍ਰਬੰਧਿਤ ਪਛਾਣ ਦੀ **ਕਲਾਇੰਟ ID**.
  ਬੂਟਸਟ੍ਰੈਪ ਜਾਣ-ਬੁੱਝ ਕੇ ਵੱਖਰੇ SID ਵਾਲੇ ਮੌਜੂਦਾ ਯੂਜ਼ਰ ਨੂੰ ਅਸਵੀਕਾਰ ਕਰਦਾ ਹੈ; ਇੱਕ
  ਪ੍ਰਸ਼ਾਸਕ ਨੂੰ ਉਸ ਨਮੂਨਾ ਯੂਜ਼ਰ ਦੀ ਸਮੀਖਿਆ ਕਰਕੇ ਉਸਨੂੰ ਮੁੜ ਬਣਾਉਣਾ ਚਾਹੀਦਾ ਹੈ, ਨਾ ਕਿ ਚੁੱਪਚਾਪ
  ਉਸਦੀ ਮੈਪਿੰਗ ਬਦਲਣੀ ਚਾਹੀਦੀ ਹੈ।
• **ਸਕੀਮਾ ਤਬਦੀਲੀਆਂ:** ਪ੍ਰਸ਼ਾਸਕੀ ਬੂਟਸਟ੍ਰੈਪ ਅੱਪਡੇਟ ਕਰੋ/ਮਾਈਗ੍ਰੇਸ਼ਨਾਂ ਅਤੇ ਹੁੱਕ ਮੁੜ ਚਲਾਓ। `azd deploy` ਇਕੱਲਾ ਜਾਣ-ਬੁੱਝ ਕੇ ਸਕੀਮਾ ਨਹੀਂ ਬਦਲ ਸਕਦਾ।

## ਅਭਿਆਸ, ਲਾਗਤਾਂ ਅਤੇ ਸਫ਼ਾਈ

ਗੈਰ-ਮੌਜੂਦ ਉਤਪਾਦ ID ਅਜ਼ਮਾਓ, ਫਿਰ SQL Query ਰਾਹੀਂ ਕਿਸੇ ਉਤਪਾਦ ਦੀ ਕੀਮਤ ਸਿਫ਼ਰ 'ਤੇ ਸੈੱਟ ਕਰੋ
ਪ੍ਰਬੰਧਕ ਵਜੋਂ ਸੰਪਾਦਕ। `/products/1` ਨਤੀਜਾ ਦੇਣਾ ਚਾਹੀਦਾ ਹੈ `0.0`, ਨਾ ਕਿ `null`.
ਬਾਅਦ ਵਿੱਚ ਅਸਲ ਕੀਮਤ ਮੁੜ ਬਹਾਲ ਕਰੋ। ਉਤਪਾਦਨ ਡੇਟਾ ਉੱਤੇ ਅਭਿਆਸ ਨਾ ਕਰੋ।

B1 App Service, Basic SQL, ਅਤੇ Basic ACR ਲਈ ਲਗਾਤਾਰ ਖਰਚੇ ਲੱਗਦੇ ਹਨ; Log Analytics
ਵਿੱਚ ਡਾਟਾ ਇੰਜੈਸ਼ਨ ਅਤੇ ਸਟੋਰੇਜ ਨਾਲ ਵਾਧੂ ਖਰਚੇ ਹੋ ਸਕਦੇ ਹਨ। ਵੈੱਬ ਐਪ ਨੂੰ ਰੋਕਣ ਨਾਲ App Service
ਪਲਾਨ ਦੇ ਖਰਚੇ ਨਹੀਂ ਰੁਕਦੇ। ਵੇਖੋ [ਕੀਮਤ ਕੈਲਕੂਲੇਟਰ](https://azure.microsoft.com/pricing/calculator/).

**ਸਿਖਾਉਣ ਦੇ ਸ਼ਾਰਟਕੱਟ:** SQL ਦੀ ਪਬਲਿਕ ਨੈੱਟਵਰਕਿੰਗ ਚਾਲੂ ਹੈ। `AllowAzureServices`
ਹੋਰ ਗਾਹਕਾਂ ਦੀਆਂ ਸਬਸਕ੍ਰਿਪਸ਼ਨਾਂ ਤੋਂ ਆਉਣ ਵਾਲੇ Azure ਟ੍ਰੈਫਿਕ ਦੀ ਇਜਾਜ਼ਤ ਦਿੰਦਾ ਹੈ, ਅਤੇ
ਇਸ ਐਪ ਨੂੰ ਵੀ, ਜੋ ਹਾਲੇ ਵੀ Entra ਅਧਿਕਾਰਤਾ ਦੇ ਅਧੀਨ ਹੈ। `DeveloperBootstrap` ਤੁਹਾਡੇ
ਦਿੱਤੇ ਗਏ ਇੱਕ IP ਨੂੰ ਮਨਜ਼ੂਰ ਕਰਦਾ ਹੈ ਅਤੇ ਇਹ ਸੈਟਿੰਗ ਕਾਇਮ ਰਹਿੰਦੀ ਹੈ, ਤਾਂ ਜੋ bootstrap ਨੂੰ ਮੁੜ ਚਲਾਉਣ ਨਾਲ/ਸਥਾਨਕ ਵਿਕਾਸ ਕੰਮ ਕਰਦਾ ਰਹੇ।
ਜਦੋਂ ਉਸ ਨਿਯਮ ਦੀ ਹੋਰ ਲੋੜ ਨਾ ਰਹੇ ਤਾਂ ਉਸਨੂੰ ਹਟਾਓ, ਜਾਂ azd ਨਾਲ ਪੂਰਾ ਨਮੂਨਾ ਹਟਾ ਦਿਓ।
ਪ੍ਰੋਡਕਸ਼ਨ ਲਈ API ਪ੍ਰਮਾਣੀਕਰਨ, ਨਿੱਜੀ/ਦਾਇਰੇ-ਸੀਮਿਤ ਨੈੱਟਵਰਕਿੰਗ, ਰਸਮੀ
ਮਾਈਗ੍ਰੇਸ਼ਨਾਂ, ਨਿਰੀਖਣਯੋਗਤਾ ਦੀ ਸਮੀਖਿਆ, ਬੈਕਅੱਪ/ਰਿਕਵਰੀ ਟੈਸਟਿੰਗ ਅਤੇ ਨਿਰਭਰਤਾਵਾਂ ਦੇ ਅੱਪਡੇਟ ਵੀ ਲੋੜੀਂਦੇ ਹਨ।

```powershell
$Group = azd env get-value AZURE_RESOURCE_GROUP
$Server = azd env get-value SQL_SERVER_NAME
az sql server firewall-rule delete -g $Group -s $Server -n DeveloperBootstrap
# A future azd provision recreates the declared firewall rule.
azd down
```

ਮਿਟਾਉਣ ਵਾਲੇ ਪ੍ਰੋਂਪਟ ਦੀ ਸਮੀਖਿਆ ਕਰੋ ਅਤੇ ਸਿਰਫ਼ ਨਮੂਨੇ ਲਈ ਸਮਰਪਿਤ ਸਰੋਤਾਂ ਨੂੰ ਹਟਾਓ।
ਆਪਣੀ ਸਥਾਨਕ ਟੈਸਟ ਇਮੇਜ ਨੂੰ ਇਸ ਨਾਲ ਹਟਾਓ `docker image rm database-app:local`.

## ਅਧਿਕਾਰਤ ਹਵਾਲੇ

ਇਨ੍ਹਾਂ ਸਰੋਤਾਂ ਦੇ ਆਧਾਰ 'ਤੇ ਲਾਗੂਕਰਨ ਦੀ ਸਮੀਖਿਆ ਕੀਤੀ ਗਈ ਸੀ **2026-12-10**.
ਕਲਾਉਡ ਡਿਪਲੌਇਮੈਂਟ, Entra ਪ੍ਰਮਾਣੀਕਰਨ/ਅਨੁਮਤੀਆਂ, ਅਤੇ ਟੈਲੀਮੈਟਰੀ ਇੰਜੈਸ਼ਨ ਲਈ ਹਾਲੇ ਵੀ
ਪੁਸ਼ਟੀ ਕਰਨ ਵਾਸਤੇ ਅਸਲ ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਦੀ ਲੋੜ ਹੈ; ਸਥਾਨਕ ਮੌਕਸ ਇਹਨਾਂ ਨੂੰ ਸਾਬਤ ਨਹੀਂ ਕਰਦੇ।

• [Python ਦੇ ਸਥਿਰ ਰਿਲੀਜ਼](https://www.python.org/downloads/)
• [Microsoft OpenTelemetry: Python ਸੈੱਟਅੱਪ](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)
• [Microsoft OpenTelemetry ਡਿਸਟ੍ਰੋ ਸਰੋਤ ਕੋਡ](https://github.com/microsoft/opentelemetry-distro-python)
• [azd ਨਾਲ App Service ਕੰਟੇਨਰ](https://learn.microsoft.com/azure/developer/azure-developer-cli/app-service-containers)
• [azd ਹੂਕ](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility)
• [Linux ਉੱਤੇ ODBC Driver 18](https://learn.microsoft.com/sql/connect/odbc/linux-mac/installing-the-microsoft-odbc-driver-for-sql-server)
• [ODBC Entra ਐਕਸੈੱਸ ਟੋਕਨ](https://learn.microsoft.com/sql/connect/odbc/using-azure-active-directory)
• [SID ਅਤੇ TYPE ਨਾਲ CREATE USER](https://learn.microsoft.com/sql/t-sql/statements/create-user-transact-sql)
• [Azure SQL Entra ਸੰਰਚਨਾ](https://learn.microsoft.com/azure/azure-sql/database/authentication-aad-configure)

[ਕੰਟੇਨਰ ਦੀਆਂ ਉਦਾਹਰਨਾਂ](../../../../examples/container-app) · [ਕੋਰਸ ਦਾ ਮੁੱਖ ਪੰਨਾ](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->