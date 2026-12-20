# App Service-এ Flask ও Azure SQL

**স্তর:** মধ্যবর্তী · **সময়:** পূর্বশর্ত পূরণের পর ৩০–৬০ মিনিট

Azure Developer CLI দিয়ে একটি read-only Flask API ডেপ্লয় করুন (`azd`)। এই নমুনায়
SQL পাসওয়ার্ডের পরিবর্তে Microsoft Entra টোকেন ব্যবহার করা হয়েছে। Managed identity হলো আপনার অ্যাপ্লিকেশনে নির্ধারিত একটি Azure
পরিচয়; Azure এর শংসাপত্র সরবরাহ করে।

একই **Dockerfile স্থানীয়ভাবে এবং Linux App Service-এ চলে**. সোর্স/ZIP
ডেপ্লয়মেন্টের বিপরীতে, এতে Python প্যাকেজের পাশাপাশি প্রকৃত Microsoft SQL ODBC সিস্টেম ড্রাইভারও ইনস্টল হয়।
কোনো পাসওয়ার্ড, API key বা registry admin শংসাপত্রের
প্রয়োজন নেই।

## আপনি যা শিখবেন

আপনি অবকাঠামো তৈরি করবেন, ডেপ্লয়মেন্ট
অ্যাডমিনিস্ট্রেটর হিসেবে ডেটাবেস শুরু করবেন, তারপর পৃথক read-only পরিচয় দিয়ে API চালাবেন।

এছাড়াও আপনি পার্থক্য করতে পারবেন—কোনো পণ্য অনুপস্থিত (404) নাকি ডেটাবেস বন্ধ (readiness endpoint-এ 503
—এবং Azure subscription ছাড়াই স্থানীয় পরীক্ষা চালাতে পারবেন)।

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service container — Flask]
    Web -->|Entra managed identity + encrypted ODBC| SQL[Azure SQL — products]
    Bootstrap[Deployer's CLI identity — bootstrap only] --> SQL
    ACR[Container Registry] -->|Managed identity pull| Web
    Web -. OpenTelemetry requests and application logs .-> AI[Application Insights]
```

রিসোর্স: নির্দিষ্ট resource group, B1 Linux App Service plan, container Web App,
Basic Azure Container Registry, user-assigned managed identity, শুধু Entra-ভিত্তিক SQL
server, Basic 2-GB SQL database, Application Insights এবং Log Analytics।

## পূর্বশর্ত

ডেপ্লয়মেন্টের জন্য নিচের টুলগুলো ইনস্টল করুন। Docker-এ Linux container চালু থাকতে হবে।
হোস্ট Python শুধু standard-library ডেপ্লয়মেন্ট hook চালায়; এর জন্য
Flask, pyodbc বা স্থানীয়ভাবে ইনস্টল করা ODBC driver দরকার নেই।

ব্যবহার করুন **একই Azure account, tenant এবং subscription** এর জন্য `az` এবং `azd`.
ডিফল্ট টেমপ্লেটটি মানব ডেপ্লয়মেন্ট ব্যবহারকারী ধরে নেয়, CI service principal নয়।

• **Azure Developer CLI:** স্থিতিশীল `azd` **1.40.1 বা পরবর্তী সংস্করণ**, যাতে App Service container deployment সমর্থন থাকে।
• **Azure CLI:** এমন পরিচয়ে সাইন ইন করুন, যেটিকে SQL Entra administrator করা যাবে।
• **Docker:** Linux container তৈরি ও চালান `amd64` —ARM ডেভেলপমেন্ট মেশিনেও।
• **Python:** hook-এর জন্য হোস্টে Python 3.10+; অ্যাপ্লিকেশন ইমেজে ব্যবহৃত হয় **3.15.3**, 2026-12-10 তারিখে যাচাইকৃত সর্বশেষ স্থিতিশীল রিলিজ।
• **PowerShell 7:** Windows azd hook-এর জন্য আবশ্যক। POSIX hook ব্যবহার করে `sh` এবং `python3`.
• **Azure অনুমতি:** রিসোর্স তৈরি এবং `Microsoft.Authorization/roleAssignments/write`যেমন, ডেপ্লয়মেন্টের পরিসরে Contributor ও Role Based Access Control Administrator। Provisioning অ্যাপকে ACR-পরিসরভিত্তিক AcrPull এবং deployer-কে AcrPush বরাদ্দ করে।
• **নেটওয়ার্কিং:** আপনার মেশিনের পাবলিক outbound IPv4 ঠিকানা জেনে রাখুন। VPN বা কর্পোরেট proxy-র কারণে SQL যে ঠিকানা দেখে তা বদলে যেতে পারে।

```powershell
azd version
az version
docker version
azd auth login
az login
```

Python নির্ভরতাগুলো 2026-12-10 তারিখে যাচাই করা স্থিতিশীল রিলিজে নির্দিষ্ট করা হয়েছে:
Flask 3.1.3, pyodbc 5.5.0, Gunicorn 27.0.1, azure-identity 1.27.1 এবং
microsoft-opentelemetry 1.6.0। ইমেজে Debian 13 (Trixie)ব্যবহার করা হয়েছে, যা সমর্থিত
Microsoft ODBC Driver 18 দ্বারা; এবং বর্তমান `msodbcsql18` প্যাকেজটি ইনস্টল করা হয়
Microsoft-এর Debian 13 repository থেকে। Docker build-এ ওই driver-এর EULA গ্রহণ করা হয়।
Docker build ডিফল্টভাবে পাবলিক PyPI index ব্যবহার করে; `PYTHON_PACKAGE_INDEX` হলো একটি
প্রতিষ্ঠানের বিশ্বস্ত HTTPS package mirror-এর জন্য ঐচ্ছিক build argument।
build argument-এ কখনো mirror-এর শংসাপত্র রাখবেন না।

## ডেপ্লয় ও শুরু করুন

নিচের কমান্ডগুলো repository root থেকে PowerShell ব্যবহার করে চালানো হয়েছে। নিজের
পাবলিক IPv4 ঠিকানাটি গোপনে দিন; account-এর তথ্য বা token
Git, issue বা log-এ পেস্ট করবেন না। `azd` পরিবেশের মানগুলো উপেক্ষিত `.azure`
ডিরেক্টরিতে সংরক্ষণ করে।

Provisioning Azure রিসোর্স পরিবর্তন করে এবং নথিভুক্ত role assignment তৈরি করে।
চালানোর আগে টেমপ্লেট ও খরচের প্রভাব পর্যালোচনা করুন।

```powershell
Set-Location examples\database-app
azd env new sql-demo
azd env set SQL_CLIENT_IP (Read-Host "Your public outbound IPv4 address")
azd provision
azd deploy
$WebUrl = azd env get-value WEB_APP_URI
```

অনুরোধ করা হলে একটি সমর্থিত region বেছে নিন। `AZURE_PRINCIPAL_ID`azd সরবরাহ করে, যা
SQL Entra administrator হয়। SQL password authentication নিষ্ক্রিয়।
Provisioning একটি pending container image reference রেখে যায়; সাইটটি পরিবেশন শুরু করে
শুধু তখনই, যখন `azd deploy` build করে, push করে এবং তার image নির্বাচন করে।

এই `postprovision` hook:

1. অ্যাপ্লিকেশন ইমেজের একটি স্বতন্ত্র tag-যুক্ত স্থানীয় কপি তৈরি করে।
2. আপনার Azure CLI session থেকে SQL-নির্দিষ্ট access token সংগ্রহ করে, যেখানে
   provision করা subscription ব্যবহার হয়।
3. সেই token একটি স্বল্পস্থায়ী container-এ পাঠায় **stdin-এ**, কমান্ড-আর্গুমেন্টে নয়,
   environment file, image layer বা deployment output-এও নয়।
4. তৈরি করে `dbo.products` এবং টেবিল খালি থাকলেই পাঁচটি row দিয়ে পূরণ করে।
5. অ্যাপের managed identity-র জন্য contained database user তৈরি করে এবং
   **SELECT অনুমতি দেয় `dbo.products` শুধু**. Explicit SID-ভিত্তিক তৈরি ব্যবস্থায় SQL server identity-র জন্য
   directory পড়ার অনুমতির প্রয়োজন হয় না। `TYPE = E`
   managed identity-র ক্ষেত্রে এই SID-তে পরিচয়ের **client ID**, থাকে, তার
   object/principal ID নয়। Hook পড়ে `WEB_IDENTITY_CLIENT_ID`; অ্যাপ নির্বাচন করে
   একই identity, যার মাধ্যমে `AZURE_CLIENT_ID`principal ID Azure role assignment-এর জন্য সঠিক, কিন্তু এই SQL SID-তে ব্যবহার করা যাবে
   না।
6. পরমাণবিকভাবে commit করে, অথবা ব্যর্থ হলে rollback করে; এরপর container ও
   স্বতন্ত্র tag-যুক্ত image সরিয়ে ফেলে। Transactional application lock bootstrap run-গুলোকে ধারাবাহিক করে।
   Transaction-এর মালিকানা ODBC-র কাছেই থাকে (`autocommit=False` এবং
   `commit()`/`rollback()`); এর পাশাপাশি কোনো explicit SQL `BEGIN TRANSACTION` যোগ করা হয় না।
   commit এবং connection বন্ধ হওয়া সম্পন্ন হওয়ার পরই সাফল্যের log লেখা হয়।

অ্যাপ startup-এর সময় schema শুরু করে না বা data seed করে না এবং এর কোনো DDL/লেখার
অনুমতি নেই। Gunicorn কেবল request পরিবেশন করে। SQL প্রস্তুত হওয়ার জন্য bootstrap অল্প সময় পুনরায় চেষ্টা করে।
এটি ব্যর্থ হলে আপনার CLI পরিচয়, SQL Entra administrator এবং
firewall ঠিকানা পরীক্ষা করে আবার চেষ্টা করুন:

```powershell
azd hooks run postprovision
azd deploy
```

মুছে ফেলা বা/অ্যাপ্লিকেশন পরিচয় বদলানো হলে তা নীরবে বিদ্যমান
SQL user-কে নতুন পরিচয়ে মানচিত্রায়িত করে না: কোনো administrator আগে user-টি পর্যালোচনা করতে পারেন বলে bootstrap ব্যর্থ হয়।
এই নমুনার আগের password-ভিত্তিক সংস্করণ থেকে স্থানান্তরের ক্ষেত্রে
**নতুন azd environment**; ব্যবহার করা উচিত; বিদ্যমান server-এর authentication ও user-কে রূপান্তর করা
একটি পৃথক প্রশাসনিক স্থানান্তর।

## ডেপ্লয় করা API যাচাই করুন

ডেপ্লয়মেন্টের পর নিচের endpoint-গুলোতে কল করুন। API-তে browser UI বা write
route নেই। টেবিল খালি থাকাও বৈধ; অপরিবর্তিত ডেটাবেসে আপনার পাঁচটি
পণ্য দেখা উচিত।

`/health` যাচাই করে অ্যাপটি **প্রকৃত products টেবিল**, জিজ্ঞাসা করতে পারে
—শুধু connection খুলতে পারে কি না তা নয়। ফলে connection ব্যর্থতার পাশাপাশি অনুপস্থিত schema এবং SELECT অনুমতিও শনাক্ত হয়।
।

```powershell
curl.exe --fail-with-body "$WebUrl/"
curl.exe --fail-with-body "$WebUrl/health"
curl.exe --fail-with-body "$WebUrl/products"
curl.exe --fail-with-body "$WebUrl/products/1"
curl.exe -i "$WebUrl/products/999"
```

প্রত্যাশিত ফল: home 200; health 200, যেখানে `status: healthy`; পাঁচটি পণ্য; Laptop-এর দাম
1299.99; অনুপস্থিত ID 404। ডেটাবেস ব্যর্থ হলে health 503 এবং query 500 ফেরত দেয়,
সাধারণ ত্রুটিসহ, যাতে connection-এর/account-এর বিবরণ প্রকাশ পায় না।

## Azure ছাড়া স্থানীয় যাচাই

এই কমান্ডগুলো প্রকৃত runtime তৈরি করে এবং standard-library unit test চালায়।
পরীক্ষাগুলো SQL connection ও credential-কে mock করে, **Flask routing বা response** serialization-কে নয়। Azure login, SQL service, secret বা telemetry destination
কোনোটিই
প্রয়োজন নেই।

নিচের HTTP fixture-এ স্পষ্টভাবে **mock করা SQL**: ব্যবহার করা হয়েছে; এটি Gunicorn এবং
HTTP contract যাচাই করে, Azure SQL authentication বা SQL syntax নয়। Test file-গুলো application image থেকে বাদ থাকে।
।

```powershell
docker build --platform linux/amd64 -t database-app:local .\src\web
$Sample = (Get-Location).Path
docker run --rm --platform linux/amd64 --mount "type=bind,source=$Sample,target=/sample,readonly" `
  database-app:local python -m unittest discover -s /sample/tests -v
```

সরাসরি স্থানীয় HTTP smoke check করতে একটি স্বতন্ত্র container name এবং অব্যবহৃত port বেছে নিন:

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

request করার আগে Gunicorn চালু হওয়ার জন্য কিছুক্ষণ অপেক্ষা করুন। ব্যর্থতা পরীক্ষা করতে,
SQL settings ছাড়া **ইমেজটি স্বাভাবিকভাবে চালান**: `/` 200 থাকে এবং `/health`
503 ফেরত দেয়। নকল ডেটাবেস চালু করার কোনো runtime switch ইচ্ছাকৃতভাবেই নেই।

provision না করে infrastructure compile করুন:

```powershell
az bicep build --file .\infra\main.bicep --stdout | Out-Null
```

## প্রকৃত SQL দিয়ে স্থানীয় ডেভেলপমেন্ট

native development-এর জন্য ইনস্টল করা Python 3.15 এবং Microsoft ODBC Driver 18 ব্যবহার করুন।
যখন `AZURE_CLIENT_ID` সেট করা নেই, অ্যাপটি আপনার Azure CLI পরিচয় ব্যবহার করে। Azure
ডেপ্লয় করা container-এ এই variable-এ নির্ধারিত managed identity বসায়।

provision করা SQL Entra administrator হিসেবে সাইন ইন করুন, অথবা administrator-কে
উপযুক্ত database permission-সহ আলাদা developer user তৈরি করতে বলুন। নিশ্চিত করুন
developer-এর firewall rule বর্তমান outbound ঠিকানার সঙ্গে মেলে।

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --index-url https://pypi.org/simple -r .\src\web\requirements.txt
$env:SQL_SERVER = azd env get-value SQL_SERVER
$env:SQL_DATABASE = azd env get-value SQL_DATABASE
Remove-Item Env:AZURE_CLIENT_ID -ErrorAction SilentlyContinue
python .\src\web\app.py
```

`.env.sample` একটি reference, **স্বয়ংক্রিয়ভাবে লোড হয় না**. অ্যাপটি তৈরি করে একটি
পৃথক hostname থেকে encrypted connection string/এবং সরবরাহ করে
প্রতিটি connection-এর জন্য নতুন Entra access token। ODBC pooling নিষ্ক্রিয় থাকে, যাতে
বন্ধ হয়ে যাওয়া token-authenticated connection অপ্রত্যাশিতভাবে পুনর্ব্যবহৃত না হয়।

## পর্যবেক্ষণ ও সমস্যা সমাধান

অ্যাপ্লিকেশনটি ব্যবহার করে **Microsoft OpenTelemetry Distro**, যা এখন সুপারিশ করে
Microsoft Learn—নতুন Python instrumentation এবং OpenCensus migration-এর জন্য।
এটি Flask-এর আগে initialize হয় এবং কেবল নামযুক্ত `database_app` logger নির্বাচন করে।
Application Insights-এর setting অবকাঠামোর মাধ্যমে সরবরাহ করা হয়; কোনো
connection string commit করা হয় না বা deployment output-এ দেখানো হয় না।

যখন
`APPLICATIONINSIGHTS_CONNECTION_STRING` উপস্থিত থাকে, তখন স্বয়ংক্রিয় Flask request telemetry এবং নামযুক্ত application log চালু হয়। এটি **নয়** কনফিগার
SQL auditing, SQL dependency span, alert বা private networking। স্থানীয় পরীক্ষা
telemetry বন্ধ রাখে। একই process-এ Microsoft এবং Azure Monitor—দুই distro-ই initialize করবেন না,
অথবা App Service-এর স্বয়ংক্রিয় instrumentation একাধিকবার চালু করবেন না।

request করার পর Application Insights Logs পরীক্ষা করুন; data আসতে কিছুটা দেরি হতে পারে:

```kusto
requests
| where timestamp > ago(1h)
| project timestamp, name, resultCode, success
```

• **Image deployment ব্যর্থ:** azd সংস্করণ, Docker, ACR endpoint output এবং registry role assignment কার্যকর হতে দেরি হচ্ছে কি না পরীক্ষা করুন। `azd deploy` কার্যকর হওয়ার পর আবার চেষ্টা করুন; registry admin password চালু করবেন না।
• **ODBC ত্রুটি:** ইমেজে Driver 18 ইনস্টল করা হয় এবং `libgssapi-krb5-2`। Native development-এও একই সমর্থিত driver প্রয়োজন; শুধু pyodbc ইনস্টল করলেই হবে না।
• **Bootstrap ব্যর্থ:** CLI পরিচয় ও subscription azd-এর সঙ্গে মেলে কি না নিশ্চিত করুন, পরীক্ষা করুন `SQL_CLIENT_IP`, তারপর hook আবার চালান। Hook ইচ্ছাকৃতভাবে credential-সংক্রান্ত/driver exception আড়াল করে।
  ব্যর্থতার ক্ষেত্রে শুধু SQLSTATE এবং সংখ্যাসূচক SQL error code জানানো হয়, driver-এর
  বার্তা নয়। SQLSTATE `42000` এর সঙ্গে SQL code `40615` থাকলে SQL firewall প্রত্যাখ্যান করেছে বোঝায়।
  proxy দিয়ে ব্যবহৃত HTTPS echo-IP service অন্য একটি public IP দেখাতে পারে; সেটি
  SQL-এর outbound ঠিকানা থেকে ভিন্ন হতে পারে/TDS connection। প্রকৃত
  SQL client-এর egress address গোপনে যাচাই করে শুধু সেই নির্দিষ্ট IPv4 ঠিকানার অনুমতি দিন;
  সমস্যা সমাধানের জন্য কখনোই সব client address-এর জন্য firewall খুলবেন না।
• **Health 503:** schema, contained user SID, SELECT grant এবং SQL firewall পরীক্ষা করুন। Connection error এড়াতে কখনো TLS verification নিষ্ক্রিয় করবেন না।
  Runtime log-এ কেবল SQLSTATE এবং সংখ্যাসূচক SQL code থাকে। Login ব্যর্থ হলে,
  নিশ্চিত করুন SQL SID-তে নির্বাচিত managed identity-র **client ID**.
  সংরক্ষিত আছে। Bootstrap ভিন্ন SID-যুক্ত বিদ্যমান user-কে ইচ্ছাকৃতভাবে প্রত্যাখ্যান করে;
  কোনো administrator-কে সেই নমুনা user নীরবে
  অন্য SID-তে না মিলিয়ে পর্যালোচনা করে পুনরায় তৈরি করতে হবে।
• **Schema পরিবর্তন:** প্রশাসনিক bootstrap/migration হালনাগাদ করে hook আবার চালান। `azd deploy` একা schema পরিবর্তন করতে পারে না—এটি ইচ্ছাকৃত।

## অনুশীলন, খরচ ও পরিষ্কার করা

অনুপস্থিত product ID পরীক্ষা করুন, তারপর administrator হিসেবে SQL Query
Editor দিয়ে কোনো পণ্যের দাম শূন্যে নামিয়ে দিন। `/products/1` ফলাফল হওয়া উচিত `0.0`—এটি নয় `null`.
এরপর আগের দাম ফিরিয়ে দিন। Production data নিয়ে পরীক্ষা করবেন না।

B1 App Service, Basic SQL এবং Basic ACR-এ চলমান খরচ হয়; Log Analytics
ingestion ও storage-এর জন্য অতিরিক্ত খরচ হতে পারে। Web app বন্ধ করলেও App Service
plan-এর খরচ বন্ধ হয় না। দেখুন [pricing calculator](https://azure.microsoft.com/pricing/calculator/).

**শিক্ষণমূলক সরলীকরণ:** SQL public networking চালু আছে। `AllowAzureServices`
Azure থেকে আসা অন্য গ্রাহকদের subscription-এর traffic-ও অনুমোদন করে, তবে
এই অ্যাপের মতোই Entra authorization-এর অধীন থাকে। `DeveloperBootstrap` অনুমতি দেয়
আপনার সরবরাহ করা একটি IP-কে, এবং এটি থেকে যায় যাতে bootstrap পুনরায় চালালে/স্থানীয় ডেভেলপমেন্ট কাজ করে।
আর প্রয়োজন না হলে ওই rule সরিয়ে ফেলুন, অথবা azd দিয়ে সম্পূর্ণ নমুনাটি মুছে দিন।
Production-এর জন্য API authentication, private/পরিসর-নির্দিষ্ট networking, আনুষ্ঠানিক
migration, observability পর্যালোচনা, backup/পুনরুদ্ধার পরীক্ষা এবং dependency update-ও দরকার।

```powershell
$Group = azd env get-value AZURE_RESOURCE_GROUP
$Server = azd env get-value SQL_SERVER_NAME
az sql server firewall-rule delete -g $Group -s $Server -n DeveloperBootstrap
# A future azd provision recreates the declared firewall rule.
azd down
```

মুছে ফেলার prompt পর্যালোচনা করুন এবং শুধু নমুনাটির নির্দিষ্ট রিসোর্সগুলো সরান।
নিজের স্থানীয় test image সরান `docker image rm database-app:local`.

## সরকারি রেফারেন্স

এই উৎসগুলোর সঙ্গে মিলিয়ে implementation পর্যালোচনা করা হয়েছে **2026-12-10**.
Cloud deployment, Entra authentication/অনুমতি এবং telemetry ingestion যাচাই করতে এখনও
প্রকৃত subscription দরকার; স্থানীয় mock দিয়ে এগুলো প্রমাণ হয় না।

• [Python-এর স্থিতিশীল রিলিজ](https://www.python.org/downloads/)
• [Microsoft OpenTelemetry: Python সেটআপ](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)
• [Microsoft OpenTelemetry Distro-এর সোর্স](https://github.com/microsoft/opentelemetry-distro-python)
• [azd দিয়ে App Service container](https://learn.microsoft.com/azure/developer/azure-developer-cli/app-service-containers)
• [azd hook](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility)
• [Linux-এ ODBC Driver 18](https://learn.microsoft.com/sql/connect/odbc/linux-mac/installing-the-microsoft-odbc-driver-for-sql-server)
• [ODBC Entra access token](https://learn.microsoft.com/sql/connect/odbc/using-azure-active-directory)
• [SID এবং TYPE-সহ CREATE USER](https://learn.microsoft.com/sql/t-sql/statements/create-user-transact-sql)
• [Azure SQL Entra কনফিগারেশন](https://learn.microsoft.com/azure/azure-sql/database/authentication-aad-configure)

[কন্টেইনারের উদাহরণ](../../../../examples/container-app) · [কোর্সের মূল পৃষ্ঠা](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->