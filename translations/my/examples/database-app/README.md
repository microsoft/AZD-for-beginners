# App Service ပေါ်ရှိ Flask နှင့် Azure SQL

**အဆင့်:** အလယ်အလတ် · **ကြာချိန်:** ကြိုတင်လိုအပ်ချက်များ ပြည့်စုံပြီးနောက် 30–60 မိနစ်

Azure Developer CLI ဖြင့် ဖတ်ရှုရန်သာ Flask API တစ်ခုကို Deploy လုပ်ပါ (`azd`)။ ဤနမူနာတွင်
SQL စကားဝှက်များအစား Microsoft Entra တိုကင်များကို အသုံးပြုထားသည်။ Managed identity သည် သင့်အက်ပ်သို့ သတ်မှတ်ပေးထားသော Azure
identity တစ်ခုဖြစ်ပြီး၊ Azure က ၎င်း၏ အထောက်အထားများကို ပံ့ပိုးပေးသည်။

တူညီသော **Dockerfile ကို ဒေသတွင်းနှင့် Linux App Service နှစ်မျိုးစလုံးတွင် အသုံးပြုနိုင်သည်**. source/ZIP
deployment နှင့်မတူဘဲ၊ ၎င်းသည် Python ပက်ကေ့ဂျ်များသာမက အမှန်တကယ် Microsoft SQL ODBC စနစ် driver ကိုပါ ထည့်သွင်းပေးသည်။
စကားဝှက်များ၊ API သော့များ သို့မဟုတ် registry admin အထောက်အထားများ
မလိုအပ်ပါ။

## သင်လေ့လာရမည့်အရာများ

Infrastructure ကို provision လုပ်ပြီး၊ deployment
administrator အဖြစ် database ကို စတင်ပြင်ဆင်ကာ၊ သီးခြား ဖတ်ရှုရန်သာ identity ဖြင့် API ကို လုပ်ဆောင်မည်ဖြစ်သည်။

ထို့အပြင် မရှိသော product ကို (404) database ပြတ်တောက်မှုမှ (ခွဲခြားသိရှိနိုင်ရန်၊ readiness endpoint တွင် 503 ကို
တွေ့မြင်ရန်)နှင့် Azure subscription မလိုဘဲ ဒေသတွင်း စမ်းသပ်မှုများ ပြုလုပ်ရန်လည်း လေ့လာမည်။

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service container — Flask]
    Web -->|Entra managed identity + encrypted ODBC| SQL[Azure SQL — products]
    Bootstrap[Deployer's CLI identity — bootstrap only] --> SQL
    ACR[Container Registry] -->|Managed identity pull| Web
    Web -. OpenTelemetry requests and application logs .-> AI[Application Insights]
```

အရင်းအမြစ်များ — သီးသန့် resource group၊ B1 Linux App Service plan၊ container Web App၊
Basic Azure Container Registry၊ အသုံးပြုသူသတ်မှတ်ထားသော managed identity၊ Entra သာအသုံးပြုသည့် SQL
server၊ Basic 2-GB SQL database၊ Application Insights နှင့် Log Analytics။

## ကြိုတင်လိုအပ်ချက်များ

Deploy လုပ်ရန် အောက်ပါကိရိယာများကို ထည့်သွင်းပါ။ Docker သည် Linux containers ဖြင့် လုပ်ဆောင်နေရမည်။
Host Python ကို standard-library deployment hooks များအတွက်သာ အသုံးပြုသည်။ ၎င်းတွင်
Flask၊ pyodbc သို့မဟုတ် ဒေသတွင်းတွင် ထည့်သွင်းထားသော ODBC driver မလိုအပ်ပါ။

အောက်ပါတို့အတွက် **တူညီသော Azure account၊ tenant နှင့် subscription** ကို `az` အသုံးပြုပါ `azd`.
မူရင်း template သည် CI service principal မဟုတ်ဘဲ လူတစ်ဦး၏ deployment user ကို မျှော်လင့်ထားသည်။

• **Azure Developer CLI:** တည်ငြိမ်သော `azd` **1.40.1 သို့မဟုတ် နောက်ပိုင်းဗားရှင်း**, နှင့် App Service container deployment ပံ့ပိုးမှု ပါဝင်ရမည်။
• **Azure CLI:** SQL Entra administrator အဖြစ် သတ်မှတ်နိုင်သော identity ဖြင့် Sign in ဝင်ပါ။
• **Docker:** Linux `amd64` containers များကို ARM ဖွံ့ဖြိုးရေးစက်များအပါအဝင် build လုပ်ပြီး လုပ်ဆောင်ပါ။
• **Python:** hooks အတွက် host တွင် Python 3.10+ လိုအပ်သည်။ အက်ပ် image တွင် **3.15.3**, 2026-12-10 တွင် စစ်ဆေးအတည်ပြုထားသော နောက်ဆုံးတည်ငြိမ်ဗားရှင်းကို အသုံးပြုသည်။
• **PowerShell 7:** Windows azd hooks များအတွက် လိုအပ်သည်။ POSIX hooks များတွင် `sh` နှင့် `python3`.
• **Azure ခွင့်ပြုချက်များ:** အရင်းအမြစ်များ ဖန်တီးခွင့်အပြင် `Microsoft.Authorization/roleAssignments/write`ကိုလည်း လိုအပ်သည်။ ဥပမာအားဖြင့် deployment scope တွင် Contributor နှင့် Role Based Access Control Administrator ဖြစ်ရမည်။ Provisioning လုပ်ရာတွင် အက်ပ်အတွက် ACR-scoped AcrPull နှင့် deployer အတွက် AcrPush ကို သတ်မှတ်ပေးသည်။
• **ကွန်ရက်ချိတ်ဆက်မှု:** သင့်စက်၏ အများသုံး အပြင်ထွက် IPv4 လိပ်စာကို သိထားပါ။ VPN သို့မဟုတ် ကုမ္ပဏီ proxy ကြောင့် SQL မြင်ရသည့်လိပ်စာ ပြောင်းလဲနိုင်သည်။

```powershell
azd version
az version
docker version
azd auth login
az login
```

Python မှီခိုပက်ကေ့ဂျ်များကို 2026-12-10 တွင် စစ်ဆေးထားသော တည်ငြိမ်ဗားရှင်းများအဖြစ် သတ်မှတ်ထားသည် —
Flask 3.1.3၊ pyodbc 5.5.0၊ Gunicorn 27.0.1၊ azure-identity 1.27.1 နှင့်
microsoft-opentelemetry 1.6.0။ Image သည် Debian 13 (Trixie)ကို အသုံးပြုပြီး
Microsoft ODBC Driver 18 က ပံ့ပိုးပေးထားသည်။ ထို့အပြင် `msodbcsql18` ပက်ကေ့ဂျ်ကို
Microsoft ၏ Debian 13 repository မှ ထည့်သွင်းသည်။ Docker build လုပ်ရာတွင် ထို driver ၏ EULA ကို လက်ခံရမည်။
Docker build ၏ မူရင်းသတ်မှတ်ချက်မှာ အများသုံး PyPI index ဖြစ်သည်။ `PYTHON_PACKAGE_INDEX` သည်
အဖွဲ့အစည်း၏ ယုံကြည်စိတ်ချရသော HTTPS ပက်ကေ့ဂျ် mirror ကို အသုံးပြုရန် ရွေးချယ်နိုင်သော build argument ဖြစ်သည်။
Mirror အထောက်အထားများကို build arguments ထဲတွင် ဘယ်တော့မှ မထည့်ပါနှင့်။

## Deploy လုပ်ပြီး စတင်ပြင်ဆင်ပါ

အောက်ပါ command များကို repository root မှ PowerShell အသုံးပြု၍ လုပ်ဆောင်ပါ။ သင့်ကိုယ်ပိုင်
အများသုံး IPv4 လိပ်စာကို သီးသန့်ပေးပါ။ အကောင့်အချက်အလက် သို့မဟုတ် တိုကင်များကို
Git၊ issues သို့မဟုတ် logs များထဲသို့ မထည့်ပါနှင့်။ `azd` သည် environment တန်ဖိုးများကို လျစ်လျူရှုထားသော `.azure`
directory အောက်တွင် သိမ်းဆည်းသည်။

Provisioning သည် Azure အရင်းအမြစ်များကို ပြောင်းလဲပြီး မှတ်တမ်းတင်ထားသော role assignments များကို ဖန်တီးသည်။
မလုပ်ဆောင်မီ template နှင့် ကုန်ကျစရိတ်ဆိုင်ရာ သက်ရောက်မှုများကို ပြန်လည်စစ်ဆေးပါ။

```powershell
Set-Location examples\database-app
azd env new sql-demo
azd env set SQL_CLIENT_IP (Read-Host "Your public outbound IPv4 address")
azd provision
azd deploy
$WebUrl = azd env get-value WEB_APP_URI
```

မေးလာသောအခါ ပံ့ပိုးပေးထားသော region တစ်ခုကို ရွေးချယ်ပါ။ `AZURE_PRINCIPAL_ID`azd က ပံ့ပိုးပေးသော
သည် SQL Entra administrator ဖြစ်လာမည်။ SQL စကားဝှက်ဖြင့် အထောက်အထားစစ်ဆေးခြင်းကို ပိတ်ထားသည်။
Provisioning ပြီးသည့်အခါ container image reference သည် ဆိုင်းငံ့နေမည်။ ဆိုက်သည်
အက်ပ်ကို စတင်ပေးဆောင်မည်မှာ `azd deploy` image ကို build လုပ်၊ push လုပ်ပြီး ရွေးချယ်ပြီးမှသာ ဖြစ်သည်။

ဤ `postprovision` hook သည် —

1. အက်ပ် image ၏ သီးခြား tag ပါသော ဒေသတွင်းမိတ္တူတစ်ခုကို Build လုပ်သည်။
2. Provision လုပ်ထားသော subscription ကို အသုံးပြု၍ သင်၏ Azure CLI session မှ SQL-scoped access token ကို ရယူသည်။
   Provision လုပ်ထားသော subscription ကို အသုံးပြုသည်။
3. ထိုတိုကင်ကို တိုတောင်းစွာသာ အသက်ရှင်မည့် container ၏ **stdin**, သို့ ထည့်ပေးပြီး command arguments,
   environment file, image layer သို့မဟုတ် deployment outputs-д оруулахгүй.
4. Хүснэгт байхгүй үед л `dbo.products` түүнийг үүсгэж, таван мөр өгөгдөл оруулна။
5. အက်ပ်၏ managed identity အတွက် contained database user တစ်ခုဖန်တီးပြီး
   **SELECT ခွင့်ကို `dbo.products` သာ ခွင့်ပြုသည်။**. SID ကို အတိအကျ သတ်မှတ်၍ ဖန်တီးခြင်းကြောင့် SQL server identity အတွက်
   directory ဖတ်ရှုခွင့် မလိုအပ်ပါ။ `TYPE = E`
   managed identities များအတွက် ဤ SID တွင် identity ၏ **client ID**, ကို ထည့်သွင်းထားပြီး
   object/principal ID ကို မထည့်ပါ။ Hook သည် `WEB_IDENTITY_CLIENT_ID`ကို ဖတ်ရှုပြီး၊ အက်ပ်က
   တူညီသော identity ကို ရွေးချယ်ရန် `AZURE_CLIENT_ID`ကို အသုံးပြုသည်။
   Azure role assignments များတွင် Principal ID များကို အသုံးပြုခြင်းသည် မှန်ကန်သော်လည်း ဤ SQL SID အတွက် အသုံးမပြုရပါ။
6. အောင်မြင်လျှင် အတည်ပြုသိမ်းဆည်းပြီး၊ မအောင်မြင်လျှင် rollback လုပ်ကာ container နှင့်
   သီးခြား tag ပါသော image ကို ဖယ်ရှားသည်။ Transactional application lock သည် bootstrap လုပ်ဆောင်မှုများကို အစဉ်လိုက်ဖြစ်စေသည်။
   Transaction ကို ODBC က ထိန်းချုပ်ပြီး (`autocommit=False` နှင့်
   `commit()`/`rollback()`)ဖြစ်သည်။ အပို SQL `BEGIN TRANSACTION` ကို ကိုယ်တိုင် ထပ်မံမထည့်ပါ။
   Commit နှင့် connection ပိတ်ခြင်းတို့ ပြီးဆုံးပြီးမှသာ အောင်မြင်ကြောင်း log မှတ်တမ်းတင်သည်။

အက်ပ်သည် စတင်ချိန်တွင် schema ကို စတင်ပြင်ဆင်ခြင်း သို့မဟုတ် ဒေတာထည့်သွင်းခြင်း မပြုလုပ်သကဲ့သို့ DDL/ရေးသားခွင့်
လည်း မရှိပါ။ Gunicorn သည် request များကိုသာ ဆောင်ရွက်ပေးသည်။ Bootstrap သည် SQL
အသင့်ဖြစ်လာရန် ခဏတာ ပြန်လည်ကြိုးစားသည်။ မအောင်မြင်ပါက CLI identity၊ SQL Entra administrator နှင့်
firewall လိပ်စာတို့ကို စစ်ဆေးပြီး ထပ်မံကြိုးစားပါ —

```powershell
azd hooks run postprovision
azd deploy
```

ဖျက်ခြင်း သို့မဟုတ်/အက်ပ် identity ကို အစားထိုးခြင်းသည် ရှိပြီးသား SQL user ကို တိတ်တဆိတ် ပြန်လည်ချိတ်ဆက်မည် မဟုတ်ပါ။
ထို user ကို administrator က ဦးစွာ စစ်ဆေးနိုင်ရန် bootstrap သည် မအောင်မြင်ဘဲ ရပ်တန့်မည်။
ဤနမူနာ၏ စကားဝှက်အခြေခံ ဗားရှင်းဟောင်းမှ ပြောင်းရွှေ့ရာတွင်
**azd environment အသစ်တစ်ခုကို အသုံးပြုပါ**; ရှိပြီးသား server ၏ အထောက်အထားစစ်ဆေးမှုနှင့် user များကို ပြောင်းလဲခြင်းသည်
သီးခြား အုပ်ချုပ်ရေးဆိုင်ရာ migration တစ်ခုဖြစ်သည်။

## Deploy လုပ်ထားသော API ကို စစ်ဆေးပါ

Deployment ပြီးနောက် အောက်ပါ endpoint များကို ခေါ်ပါ။ API တွင် browser UI သို့မဟုတ် ဒေတာရေးသားသည့်
route များ မရှိပါ။ Table ဗလာဖြစ်နေခြင်းသည်လည်း မှန်ကန်သည်။ မပြင်ဆင်ရသေးသော database တွင် product
ငါးခုကို တွေ့ရမည်။

`/health` သည် အက်ပ်က **အမှန်တကယ် products table**, ကို မေးမြန်းနိုင်ခြင်း
ကို စစ်ဆေးသည်။ Connection ဖွင့်ရုံသာမက schema သို့မဟုတ် SELECT ခွင့်မရှိခြင်းနှင့် connection ပြဿနာများကိုပါ ရှာဖွေသိရှိနိုင်သည်။
ကိုလည်း စစ်ဆေးသည်။

```powershell
curl.exe --fail-with-body "$WebUrl/"
curl.exe --fail-with-body "$WebUrl/health"
curl.exe --fail-with-body "$WebUrl/products"
curl.exe --fail-with-body "$WebUrl/products/1"
curl.exe -i "$WebUrl/products/999"
```

မျှော်မှန်းရလဒ် — home 200၊ health 200 နှင့် `status: healthy`; product ငါးခု၊ Laptop စျေးနှုန်း
1299.99၊ မရှိသော ID အတွက် 404။ Database ပြဿနာဖြစ်ပါက health 503 နှင့် query 500 ပြန်လာမည်။ ယေဘုယျ error များတွင် connection
အကောင့်အသေးစိတ်ကို ဖော်ပြမည်/မဟုတ်ပါ။

## Azure မပါဘဲ ဒေသတွင်း အတည်ပြုစမ်းသပ်ခြင်း

ဤ command များသည် အမှန်တကယ် runtime ကို build လုပ်ပြီး standard-library unit test များကို လုပ်ဆောင်သည်။
စမ်းသပ်မှုများသည် SQL connection များနှင့် credentials များကို mock လုပ်သည်။ **သို့သော်** Flask routing သို့မဟုတ် response
serialization ကို မစမ်းသပ်ပါ။ Azure login၊ SQL service၊ secret သို့မဟုတ် telemetry destination
မလိုအပ်ပါ။

အောက်ပါ HTTP fixture တွင် SQL ကို **mock လုပ်ထားသည်။**: ၎င်းသည် Gunicorn နှင့်
HTTP contract ကို စစ်ဆေးခြင်းဖြစ်ပြီး Azure SQL authentication သို့မဟုတ် SQL syntax ကို မစစ်ဆေးပါ။ စမ်းသပ်ဖိုင်များကို အက်ပ် image ထဲမှ ချန်လှပ်ထားသည်။
အက်ပ် image ထဲတွင် မပါဝင်ပါ။

```powershell
docker build --platform linux/amd64 -t database-app:local .\src\web
$Sample = (Get-Location).Path
docker run --rm --platform linux/amd64 --mount "type=bind,source=$Sample,target=/sample,readonly" `
  database-app:local python -m unittest discover -s /sample/tests -v
```

ဒေသတွင်း HTTP အမြန်စမ်းသပ်မှု ပြုလုပ်ရန် သီးခြား container အမည်နှင့် မသုံးရသေးသော port တစ်ခုကို ရွေးပါ —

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

Request များ မပို့မီ Gunicorn စတင်လာရန် ခဏစောင့်ပါ။ Failure များကို စစ်ဆေးရန်
image ကို ပုံမှန်အတိုင်း လုပ်ဆောင်ပါ။ **SQL setting များ မပါဘဲ**: `/` သည် 200 အဖြစ် ဆက်ရှိနေပြီး `/health`
သည် 503 ပြန်ပေးမည်။ Fake database ကို ဖွင့်ပေးသည့် runtime switch တစ်ခုကို ရည်ရွယ်ချက်ရှိရှိ ထည့်မထားပါ။

Provisioning မလုပ်ဘဲ infrastructure ကို compile လုပ်ရန် —

```powershell
az bicep build --file .\infra\main.bicep --stdout | Out-Null
```

## အမှန်တကယ် SQL ဖြင့် ဒေသတွင်းဖွံ့ဖြိုးရေး

Native development အတွက် ထည့်သွင်းထားသော Python 3.15 နှင့် Microsoft ODBC Driver 18 ကို အသုံးပြုပါ။
သည် `AZURE_CLIENT_ID` သတ်မှတ်မထားပါက သင်၏ Azure CLI identity ကို အသုံးပြုသည်။ Azure သည်
ထို variable တွင် deploy လုပ်ထားသော container ၏ သတ်မှတ်ထားသည့် managed identity ကို ထည့်ပေးသည်။

Provision လုပ်ထားသော SQL Entra administrator အဖြစ် Sign in ဝင်ပါ၊ သို့မဟုတ် သင့်လျော်သော database ခွင့်ပြုချက်ရှိသည့် သီးခြား developer user တစ်ခု
ဖန်တီးပေးရန် administrator ကို တောင်းဆိုပါ။
Developer firewall rule တွင် လက်ရှိ အပြင်ထွက်လိပ်စာကို သတ်မှတ်ထားကြောင်း သေချာပါစေ။

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --index-url https://pypi.org/simple -r .\src\web\requirements.txt
$env:SQL_SERVER = azd env get-value SQL_SERVER
$env:SQL_DATABASE = azd env get-value SQL_DATABASE
Remove-Item Env:AZURE_CLIENT_ID -ErrorAction SilentlyContinue
python .\src\web\app.py
```

`.env.sample` သည် ရည်ညွှန်းရန်သာဖြစ်ပြီး **အလိုအလျောက် မဖွင့်ပါ။**. အက်ပ်သည်
သီးခြား hostname/နှင့် database setting များမှ စာဝှက်ထားသော connection string တစ်ခုကို တည်ဆောက်ပြီး
connection တစ်ခုစီအတွက် Entra access token အသစ်တစ်ခုကို ပေးပို့သည်။ ODBC pooling ကို ပိတ်ထားသောကြောင့်
token ဖြင့် အထောက်အထားပြထားသည့် ပိတ်ပြီးသား connection များကို မမျှော်လင့်ဘဲ ပြန်အသုံးမပြုပါ။

## စောင့်ကြည့်ခြင်းနှင့် ပြဿနာဖြေရှင်းခြင်း

အက်ပ်သည် **Microsoft OpenTelemetry Distro**, ကို အသုံးပြုသည်။ ၎င်းကို
Python instrumentation အသစ်များနှင့် OpenCensus migration များအတွက် Microsoft Learn က ယခု အကြံပြုထားသည်။
၎င်းသည် Flask မတိုင်မီ စတင်ပြီး အမည်သတ်မှတ်ထားသော `database_app` logger ကိုသာ ရွေးချယ်သည်။
Application Insights setting များကို infrastructure မှတစ်ဆင့် ပေးပို့ပြီး
connection string များကို commit လုပ်ခြင်း သို့မဟုတ် deployment output များတွင် ပုံနှိပ်ဖော်ပြခြင်း မရှိပါ။

သည် ရှိနေပါက Flask request telemetry နှင့် အမည်သတ်မှတ်ထားသော app log များကို အလိုအလျောက် ဖွင့်ပေးသည်။ ၎င်းသည်
`APPLICATIONINSIGHTS_CONNECTION_STRING` မလုပ်ဆောင်ပါ။ **SQL auditing၊ SQL dependency span များ၊ alert များ သို့မဟုတ် private networking ကို** ပြင်ဆင်သတ်မှတ်ခြင်း
မပြုလုပ်ပါ။ ဒေသတွင်းစမ်းသပ်မှုများတွင် telemetry ကို ပိတ်ထားသည်။ Microsoft နှင့် Azure Monitor distro နှစ်မျိုးစလုံးကို process တစ်ခုတည်းတွင် စတင်မလုပ်ပါနှင့်။ App Service auto-instrumentation ထပ်နေခြင်းကိုလည်း
မဖွင့်ပါနှင့်။
တူညီသော process တွင် distro နှစ်ခုကို တစ်ပြိုင်နက် မစတင်ပါနှင့်။

Request များပြုလုပ်ပြီးနောက် ingestion ကြန့်ကြာမှုကို ထည့်သွင်းစဉ်းစားကာ Application Insights Logs ကို စစ်ဆေးပါ —

```kusto
requests
| where timestamp > ago(1h)
| project timestamp, name, resultCode, success
```

• **Image deployment မအောင်မြင်ပါက:** azd ဗားရှင်း၊ Docker၊ ACR endpoint output နှင့် registry role assignment များ အကျိုးသက်ရောက်လာမှုကို စစ်ဆေးပါ။ `azd deploy` အကျိုးသက်ရောက်လာပြီးနောက် ထပ်မံကြိုးစားပါ။ Registry admin စကားဝှက်များကို မဖွင့်ပါနှင့်။
• **ODBC အမှားများ:** Image တွင် Driver 18 ကို ထည့်သွင်းထားပြီး `libgssapi-krb5-2`ဖြစ်သည်။ Native development အတွက်လည်း တူညီသော ပံ့ပိုးထားသည့် driver လိုအပ်သည်။ pyodbc တစ်ခုတည်း ထည့်သွင်းရုံဖြင့် မလုံလောက်ပါ။
• **Bootstrap မအောင်မြင်ပါက:** CLI identity နှင့် subscription သည် azd နှင့် ကိုက်ညီကြောင်း အတည်ပြုပြီး `SQL_CLIENT_IP`ကို စစ်ဆေးကာ hook ကို ပြန်လည်လုပ်ဆောင်ပါ။ Hook သည် credential/driver exception များကို ရည်ရွယ်ချက်ရှိရှိ ဖုံးကွယ်ထားသည်။
  Failure များတွင် SQLSTATE နှင့် ဂဏန်းပါ SQL error code များကိုသာ ဖော်ပြပြီး driver ၏
  message ကို ဘယ်တော့မှ မဖော်ပြပါ။ SQLSTATE `42000` နှင့် SQL code `40615` တို့က SQL firewall က ပိတ်ပင်ထားကြောင်း ဖော်ပြသည်။
  Proxy မှတစ်ဆင့် အသုံးပြုသော HTTPS echo-IP service သည် SQL ၏ အပြင်ထွက်လိပ်စာနှင့် မတူသော အများသုံး
  IP ကို ပြသနိုင်သည်။/TDS connection အတွက် အမှန်တကယ်
  SQL client အပြင်ထွက်လိပ်စာကို သီးသန့်စစ်ဆေးပြီး ထို IPv4 လိပ်စာတစ်ခုတည်းကိုသာ ခွင့်ပြုပါ။
  ပြဿနာဖြေရှင်းရန် client လိပ်စာအားလုံးကို firewall တွင် ဘယ်တော့မှ မဖွင့်ပါနှင့်။
• **Health 503:** Schema၊ contained user SID၊ SELECT ခွင့်ပြုချက်နှင့် SQL firewall ကို စစ်ဆေးပါ။ Connection အမှားကို ကျော်လွှားရန် TLS verification ကို ဘယ်တော့မှ မပိတ်ပါနှင့်။
  Runtime log များတွင် SQLSTATE နှင့် ဂဏန်းပါ SQL code များကိုသာ ပါဝင်သည်။ Login မအောင်မြင်ပါက
  SQL SID တွင် ရွေးချယ်ထားသော managed identity ၏ **client ID ကို ထည့်သွင်းထားကြောင်း**.
  စစ်ဆေးပါ။ Bootstrap သည် SID မတူသော ရှိပြီးသား user ကို ရည်ရွယ်ချက်ရှိရှိ လက်မခံပါ။
  Administrator သည် ထိုနမူနာ user ကို တိတ်တဆိတ် ပြန်လည်ချိတ်ဆက်မည့်အစား
  စစ်ဆေးပြီး ပြန်လည်ဖန်တီးရမည်။
• **Schema ပြောင်းလဲမှုများ:** အုပ်ချုပ်ရေးဆိုင်ရာ bootstrap/migration များကို အပ်ဒိတ်လုပ်ပြီး hook ကို ပြန်လည်လုပ်ဆောင်ပါ။ `azd deploy` တစ်ခုတည်းဖြင့် schema ကို ပြောင်းလဲ၍ မရပါ။

## လေ့ကျင့်ခန်းများ၊ ကုန်ကျစရိတ်နှင့် ရှင်းလင်းဖယ်ရှားခြင်း

မရှိသော product ID တစ်ခုကို စမ်းကြည့်ပြီးနောက် administrator အဖြစ် SQL Query
Editor မှတစ်ဆင့် product တစ်ခု၏ စျေးနှုန်းကို သုညသို့ ပြောင်းပါ။ `/products/1` သည် `0.0`အစား `null`.
ကို ပြန်ပြပေးသင့်သည်။ ထို့နောက် မူလစျေးနှုန်းကို ပြန်ထားပါ။ Production ဒေတာပေါ်တွင် လေ့ကျင့်ခြင်း မပြုပါနှင့်။

B1 App Service၊ Basic SQL နှင့် Basic ACR တို့တွင် ဆက်လက်ကျသင့်မည့် ကုန်ကျစရိတ်များရှိသည်။ Log Analytics
ingestion နှင့် storage ကလည်း ကုန်ကျစရိတ် တိုးစေနိုင်သည်။ Web app ကို ရပ်တန့်ခြင်းဖြင့် App Service
plan ကုန်ကျစရိတ်များ မရပ်တန့်ပါ။ [စျေးနှုန်းတွက်ချက်ကိရိယာကို ကြည့်ပါ။](https://azure.microsoft.com/pricing/calculator/).

**သင်ကြားရေးအတွက် ရိုးရှင်းအောင် ပြုလုပ်ထားသည့်အချက်များ:** SQL public networking ကို ဖွင့်ထားသည်။ `AllowAzureServices`
သည် Azure မှလာသော traffic ကို Entra authorization အောက်တွင် ဆက်လက်ထားရှိလျက် အခြား customer များ၏ subscription များမှလည်း ခွင့်ပြုသည်။
ဤအက်ပ်အတွက်လည်း ခွင့်ပြုသော်လည်း Entra ခွင့်ပြုချက်အပေါ် မူတည်နေဆဲဖြစ်သည်။ `DeveloperBootstrap` သည် သင်ပေးထားသော
IP တစ်ခုကို ခွင့်ပြုပြီး bootstrap ကို ပြန်လုပ်သည့်အခါတွင်လည်း ဆက်လက်တည်ရှိသည်။/ဒေသတွင်းဖွံ့ဖြိုးရေးကို လုပ်ဆောင်နိုင်စေသည်။
မလိုအပ်တော့သည့်အခါ ထို rule ကို ဖယ်ရှားပါ၊ သို့မဟုတ် azd ဖြင့် နမူနာတစ်ခုလုံးကို ဖယ်ရှားပါ။
Production အတွက် API အထောက်အထားစစ်ဆေးခြင်း၊ private/scope သတ်မှတ်ထားသော networking၊ စနစ်တကျ
migration များ၊ observability ပြန်လည်သုံးသပ်ခြင်း၊ backup/recovery စမ်းသပ်ခြင်းနှင့် dependency အပ်ဒိတ်များလည်း လိုအပ်သည်။

```powershell
$Group = azd env get-value AZURE_RESOURCE_GROUP
$Server = azd env get-value SQL_SERVER_NAME
az sql server firewall-rule delete -g $Group -s $Server -n DeveloperBootstrap
# A future azd provision recreates the declared firewall rule.
azd down
```

ဖျက်သိမ်းမှုအတည်ပြုချက်ကို စစ်ဆေးပြီး နမူနာအတွက် သီးသန့်ထားသော အရင်းအမြစ်များကိုသာ ဖယ်ရှားပါ။
သင့်ကိုယ်ပိုင် ဒေသတွင်းစမ်းသပ် image ကို `docker image rm database-app:local`.

## တရားဝင်ကိုးကားချက်များ

အကောင်အထည်ဖော်မှုကို အောက်ပါရင်းမြစ်များနှင့် နှိုင်းယှဉ်စစ်ဆေးခဲ့သည့်ရက်မှာ **2026-12-10**.
Cloud deployment၊ Entra အထောက်အထားစစ်ဆေးခြင်း/ခွင့်ပြုချက်များနှင့် telemetry ingestion တို့ကို
အမှန်တကယ် subscription ဖြင့် စစ်ဆေးအတည်ပြုရန် လိုအပ်နေဆဲဖြစ်သည်။ ဒေသတွင်း mock များဖြင့် ယင်းတို့ကို သက်သေမပြနိုင်ပါ။

• [Python တည်ငြိမ်ဗားရှင်းများ](https://www.python.org/downloads/)
• [Microsoft OpenTelemetry: Python စတင်တပ်ဆင်ခြင်း](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)
• [Microsoft OpenTelemetry Distro source](https://github.com/microsoft/opentelemetry-distro-python)
• [azd ဖြင့် App Service containers](https://learn.microsoft.com/azure/developer/azure-developer-cli/app-service-containers)
• [azd hooks](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility)
• [Linux ပေါ်ရှိ ODBC Driver 18](https://learn.microsoft.com/sql/connect/odbc/linux-mac/installing-the-microsoft-odbc-driver-for-sql-server)
• [ODBC Entra access token များ](https://learn.microsoft.com/sql/connect/odbc/using-azure-active-directory)
• [SID နှင့် TYPE ဖြင့် CREATE USER](https://learn.microsoft.com/sql/t-sql/statements/create-user-transact-sql)
• [Azure SQL Entra ဖွဲ့စည်းသတ်မှတ်မှု](https://learn.microsoft.com/azure/azure-sql/database/authentication-aad-configure)

[ကွန်တိန်နာ ဥပမာများ](../../../../examples/container-app) · [သင်တန်း ပင်မစာမျက်နှာ](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->