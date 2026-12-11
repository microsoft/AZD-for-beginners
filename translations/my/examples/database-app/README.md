# App Service ပေါ်ရှိ Flask နှင့် Azure SQL

**အဆင့်:** အလယ်အလတ် · **ကြာချိန်:** လိုအပ်ချက်များအပါအဝင် ၃၀–၆၀ မိနစ်

ဤနမူနာသည် Python Flask ဖတ်ရှုရန် API တစ်ခုကို **Linux App Service** နှင့် Basic
Azure SQL ဒေတာဘေ့စ်တစ်ခုသို့ ဖြန့်ချိသည်။ အရင်းအမြစ်ကုဒ်၊ Bicep နှင့် azd ဖွဲ့စည်းပုံတို့ ပါဝင်သည်။ ဤသည်မှာ
လေ့လာရန်အတွက် အက်ပ်တစ်ခုသာဖြစ်ပြီး ထုတ်လုပ်မှုအဆင့် ဒေတာဘေ့စ်ဗိသုကာ မဟုတ်ပါ။

## သင်ယူရမည့်အရာများ

- Bicep ဖြင့် App Service၊ SQL နှင့် စောင့်ကြည့်ရေးရင်းမြစ်များကို ဖန်တီးပါ။
- အထောက်အထားများကို သိမ်းဆည်းမထားဘဲ ကုဒ်ဝှက်ထားသော SQL ချိတ်ဆက်မှုကို စီစဉ်သတ်မှတ်ပါ။
- Gunicorn worker များ မစတင်မီ schema ကို စတင်တည်ဆောက်ပါ။
- ထည့်သွင်းထားသော ဒေတာ၊ မတွေ့ရှိမှုတုံ့ပြန်ချက်များနှင့် ဒေတာဘေ့စ်ကျန်းမာရေးကို စစ်ဆေးပါ။

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service — Flask]
    Web -->|ODBC + encrypted SQL connection| SQL[Azure SQL — products table]
    Web -. application log traces .-> AI[Application Insights]
```

ရင်းမြစ်များ− သီးသန့် resource group၊ B1 Linux App Service plan၊ Python 3.11 Web
App၊ SQL server နှင့် Basic 2-GB ဒေတာဘေ့စ်၊ Application Insights နှင့် Log Analytics။
Web App သည် **source/ZIP ဖြန့်ချိမှုနှင့် Oryx မှီခိုမှုများ ထည့်သွင်းခြင်းကို အသုံးပြုသည်**;
`azd deploy` ရွေးချယ်နိုင်သော Dockerfile ကို တည်ဆောက်ခြင်း သို့မဟုတ် ဖြန့်ချိခြင်း မလုပ်ပါ။

## လိုအပ်ချက်များ

- လက်ရှိ တည်ငြိမ်သော [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
  (စစ်ဆေးသည့်အချိန်တွင် ထုတ်ပြန်ထားသော ဗားရှင်း− 1.37.2).
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) စစ်ဆေးရန်။
- Azure စာရင်းသွင်းမှု၊ ဖော်ပြထားသော ရင်းမြစ်များ ဖန်တီးခွင့်ပြုချက်များနှင့် ဒေသဆိုင်ရာ quota။
- Python **3.11** ပြည်တွင်းဖွံ့ဖြိုးရေးအတွက်၊ commit လုပ်ထားသော `pyodbc==5.0.1` လိုအပ်နိုင်သည်
  Python ဗားရှင်းအသစ်များတွင် မူရင်း build tools များ။
- Microsoft ODBC Driver 18 (သို့မဟုတ် 17) ပြည်တွင်းစက်များရှိ SQL Server အတွက်။ `pip install
  pyodbc` စနစ် driver ကို ထည့်သွင်းပေးမည်မဟုတ်ပါ။ ကြည့်ရန်
  [ODBC ထည့်သွင်းခြင်း](https://learn.microsoft.com/sql/connect/odbc/download-odbc-driver-for-sql-server).
- ရွေးချယ်နိုင်သော container ကို ပြည်တွင်းတွင် စမ်းသပ်မှသာ Docker လိုအပ်သည်။

```bash
azd version
az version
azd auth login
az login
```

ကိရိယာနှစ်ခုစလုံးတွင် တူညီသော စာရင်းသွင်းမှုကို အသုံးပြုပါ။ အောက်ပါ command များသည် Bash ကို အသုံးပြုသည်။

## ဖြန့်ချိခြင်း

repository ၏ root မှ စတင်ပါ−

```bash
cd examples/database-app
azd env new sql-demo
azd provision
azd deploy
WEB_URL=$(azd env get-value WEB_APP_URI)
WEB_NAME=$(azd env get-value WEB_APP_NAME)
RG_NAME=$(azd env get-value AZURE_RESOURCE_GROUP)
```

ပံ့ပိုးထားသော ဒေသတစ်ခုကို ရွေးပါ။ `sqlAdminLogin` ပုံမှန်အားဖြင့် `sqladmin`ဖြစ်သည်။ လိုအပ်သော
`sqlAdminPassword` သည် လုံခြုံသော parameter ဖြစ်သည်။ တောင်းဆိုသည့်အခါ ခိုင်မာသော စကားဝှက်တစ်ခု ပေးပါ။
ဖြန့်ချိရေး အထောက်အထားများကို Git နှင့် issue အစီရင်ခံစာများထဲ မထည့်ပါနှင့်။ လက်ရှိ connection
string interpolation သည် connection-string ကန့်သတ်အမှတ်အသားများကင်းသော စကားဝှက်ကို မျှော်လင့်ထားသည်။ ဥပမာ
ကဲ့သို့သော `;`တန်ဖိုးများကို အသုံးမပြုမီ escaping ကို ပြင်ဆင်ပါ။

Bicep သည် `init_database()` **မတိုင်မီ** Gunicorn
worker များ စတင်စေသည့် startup command တစ်ခုကို သတ်မှတ်ပေးသည်။ အကြောင်းမှာ `app:app` တင်သွင်းရုံဖြင့်
Python ၏ `if __name__ == '__main__'` block ကို လုပ်ဆောင်ခြင်းမရှိသောကြောင့် ဖြစ်သည်။ ဒေတာဘေ့စ်အသစ်တွင် စတင်ပြင်ဆင်ခြင်းက
ဖန်တီးပြီး `products` အတန်းငါးခု ထည့်သွင်းပေးသည်။ ၎င်းသည် သင်ကြားရေးအတွက် ရိုးရှင်းသော seed ဒေတာသာဖြစ်ပြီး အပြိုင်လုပ်ဆောင်နိုင်သော
migration framework မဟုတ်ပါ။ instance များကို အတိုင်းအတာချဲ့ထွင်ခြင်းမပြုမီ သင့်လျော်သော migration များကို အသုံးပြုပါ။

connection string တွင် driver ကို အတိအလင်း မဖော်ပြထားပါက အက်ပ်သည် ထည့်သွင်းထားသော Microsoft ODBC Driver 18 ကို ဦးစွာရွေးပြီး၊ ထို့နောက် 17 ကို ရွေးသည်။
နှစ်ခုစလုံး မရှိပါက startup သည် တပ်ဆင်ရန် လုပ်ဆောင်ချက်ပါသော အမှားတစ်ခုဖြင့် ရပ်တန့်မည်။
သင်ရွေးချယ်ထားသော App Service runtime တွင် driver ရှိမရှိကို
ထင်မှတ်မထားဘဲ စစ်ဆေးပါ။

## စစ်ဆေးခြင်း

```bash
curl --fail-with-body "${WEB_URL}/"
curl --fail-with-body "${WEB_URL}/health"
curl --fail-with-body "${WEB_URL}/products"
curl --fail-with-body "${WEB_URL}/products/1"
curl -i "${WEB_URL}/products/999"
```

မျှော်မှန်းရလဒ်−

- `/` သည် endpoint အချက်အလက်ကို ပြန်ပေးသည်။
- `/health` သည် `{"status":"healthy","database":"connected"}`.
- `/products` fresh ဒေတာဘေ့စ်တွင် seed လုပ်ထားသော product ငါးခုကို 200 ဖြင့် ပြန်ပေးသည်။
- `/products/1` သည် Laptop ကို 1299.99 ဈေးနှုန်းဖြင့် ပြန်ပေးသည်။
- မရှိသော product တစ်ခုကို တောင်းဆိုလျှင် 404 နှင့်အတူ ပြန်ပေးသည် `{"error":"Product not found"}`.

API သည် ဖတ်ရှုရန်သာဖြစ်သည်။ POST/PUT/DELETE လမ်းကြောင်း သို့မဟုတ် browser UI မရှိပါ။
ဒေတာဘေ့စ်ချိတ်ဆက်မှု မအောင်မြင်ပါက `/health`မှ 503 ကို ပြန်ပေးသည်။ ယင်းသည် အောင်မြင်မှု မဟုတ်ပါ။

## ဖိုင်များနှင့် ဖွဲ့စည်းပုံ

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

`SQL_CONNECTION_STRING` ကို Web App module သို့ လုံခြုံသော Bicep parameter အဖြစ် ပေးပို့သည်
ပြီး App Service ဆက်တင်များတွင် သိမ်းဆည်းသည်၊ ဖြန့်ချိမှုရလဒ်များတွင် မသိမ်းဆည်းပါ။
`APPLICATIONINSIGHTS_CONNECTION_STRING` မှတ်တမ်းများ တင်ပို့မှုကို စီစဉ်သတ်မှတ်သည်။
`SCM_DO_BUILD_DURING_DEPLOYMENT=true` server ဘက်မှ မှီခိုမှုများ ထည့်သွင်းခြင်းကို ဖွင့်ပေးသည်။
မည်သည့် `azd env` တန်ဖိုးများကိုမဆို သတ်မှတ်ခြင်းဖြင့် app settings များ အလိုအလျောက် ပြောင်းလဲသွားမည် မဟုတ်ပါ။

SQL firewall ၏ `0.0.0.0` စည်းမျဉ်းသည် **Azure ဝန်ဆောင်မှုများ၊
အခြားဖောက်သည်များ၏ စာရင်းသွင်းမှုများအပါအဝင်၊**, SQL authentication ကို လိုက်နာ၍ ချိတ်ဆက်ခွင့်ပေးသည်။ ၎င်းကို
ဤအက်ပ် သို့မဟုတ် စာရင်းသွင်းမှုတစ်ခုတည်းအတွက် ကန့်သတ်ထားခြင်း မရှိပါ။ SQL အများပြည်သူသုံး ကွန်ရက်ဝင်ရောက်ခွင့်ကို ဖွင့်ထားသည်။
ထုတ်လုပ်မှုတွင် မသုံးမီ သတ်မှတ်ထားသော network နှင့် admin မဟုတ်သော app identity ကို အသုံးပြုပါ။

## ပြည်တွင်းဖွံ့ဖြိုးရေး

Python 3.11 နှင့် ထည့်သွင်းထားသော Microsoft SQL ODBC driver ကို အသုံးပြုပါ−

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/web/requirements.txt
export SQL_CONNECTION_STRING='Server=tcp:YOUR_SERVER.database.windows.net,1433;Database=YOUR_DATABASE;UID=YOUR_USER;PWD=YOUR_PASSWORD;Encrypt=yes;TrustServerCertificate=no;Connection Timeout=30;'
python src/web/app.py
```

နေရာယူစာသားများကို လုံခြုံစွာ အစားထိုးပါ။ ကူးယူထားသော `.env` ဖိုင်ကို **ဤအက်ပ်က အလိုအလျောက် ဖတ်ယူခြင်းမရှိပါ**
။ ထိုအစား လက်ရှိ shell တွင် variable များကို export လုပ်ပါ။
လက်ပ်တော့မှ Azure SQL သို့ ချိတ်ဆက်ရန်၊ သင့်အများပြည်သူသုံး IP တစ်ခုတည်းကိုသာ ယာယီခွင့်ပြုပါ−

```bash
SQL_SERVER=$(azd env get-value SQL_SERVER_NAME)
MY_IP=YOUR_PUBLIC_IP
az sql server firewall-rule create -g "$RG_NAME" -s "$SQL_SERVER" \
  -n AllowMyLearningIP --start-ip-address "$MY_IP" --end-ip-address "$MY_IP"
```

စမ်းသပ်ပြီးလျှင် စည်းမျဉ်းကို ဖယ်ရှားပါ−

```bash
az sql server firewall-rule delete -g "$RG_NAME" -s "$SQL_SERVER" -n AllowMyLearningIP
```

ဤနမူနာ၏ directory မှ ရွေးချယ်နိုင်သော container စမ်းသပ်မှု−

```bash
docker build -t sql-flask:local src/web
docker run --rm -p 8000:8000 -e SQL_CONNECTION_STRING sql-flask:local
```

ဤ image သည် ၎င်း၏ Bookworm base နှင့် ကိုက်ညီသော Debian 12 package repository ကို အသုံးပြုပြီး Driver 18 ကို ထည့်သွင်းကာ
ဒေတာဘေ့စ်ကို တစ်ကြိမ် စတင်ပြင်ဆင်ပြီးနောက် Gunicorn ကို စတင်သည်။

## စောင့်ကြည့်ခြင်းနှင့် ပြဿနာဖြေရှင်းခြင်း

ဖွင့်ပြီး/startup ကို ရှာဖွေစစ်ဆေးစဉ် App Service filesystem application logs များကို tail လုပ်ပါ−

```bash
az webapp log config --name "$WEB_NAME" --resource-group "$RG_NAME" \
  --application-logging filesystem --level information
az webapp log tail --name "$WEB_NAME" --resource-group "$RG_NAME"
```

ဤကုဒ်သည် အက်ပ်၏ **မှတ်တမ်း trace များကို** legacy OpenCensus handler တစ်ခုမှတစ်ဆင့် ထုတ်ပေးသည်။
Flask တောင်းဆိုမှုများအတွက် အလိုအလျောက်/dependency tracing၊ Live Metrics၊
SQL auditing၊ diagnostic settings သို့မဟုတ် alert များကို မစီစဉ်သတ်မှတ်ပါ။ ၎င်းတို့အတွက် သီးခြားစီ စီစဉ်ရမည်။
တူရိယာအသစ်များ ထည့်သွင်းရာတွင် Azure Monitor OpenTelemetry ကို ဦးစားပေးပါ။

API တောင်းဆိုမှုများ ပြုလုပ်ပြီးနောက် Application Insights Logs တွင်−

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products" or message contains "Health check"
| project timestamp, message, severityLevel
```

ဒေတာဝင်ရောက်ရန် ကြာချိန်ကို ထည့်သွင်းစဉ်းစားပါ။ Request-table သို့မဟုတ် Live Metrics လုပ်ဆောင်မှုသည်
ဤ log-only တူရိယာထည့်သွင်းမှုအတွက် ပြီးစီးမှုစံနှုန်း မဟုတ်ပါ။

- **Driver မရှိခြင်း:** ကို runtime တွင် စစ်ဆေးပြီး `pyodbc.drivers()` ပံ့ပိုးထားသော Microsoft ODBC driver ကို ထည့်သွင်းပါ။
  Python package တစ်ခုတည်းဖြင့် မလုံလောက်ပါ။
- **ချိတ်ဆက်မှု မအောင်မြင်ခြင်း:** SQL ဆက်တင်များ၊ အထောက်အထားများ၊ firewall နှင့် ရွေးချယ်ထားသော
  စာရင်းသွင်းမှုကို စစ်ဆေးပါ။ အမှားကို ကျော်လွှားရန် ကုဒ်ဝှက်ခြင်းကို မပိတ်ပါနှင့်။
- **products table မရှိခြင်း:** Bicep startup command ကို ဖြန့်ချိထားကြောင်း အတည်ပြုပါ။
  စတင်ခြင်း `gunicorn app:app` တစ်ခုတည်းဖြင့် စတင်ပြင်ဆင်ခြင်းကို ကျော်သွားမည်။
- **Package တည်ဆောက်မှု မအောင်မြင်ခြင်း:** Python 3.11 ကို အသုံးပြုပါ သို့မဟုတ် မူရင်း build လိုအပ်ချက်များကို ဖြည့်ဆည်းပါ။
- **ဈေးနှုန်း သုညရှိသော ဒေတာ:** သုညသည် မှန်ကန်သော decimal ဈေးနှုန်းဖြစ်ပြီး 0.0 အဖြစ် serialize လုပ်ရမည်၊
  မဟုတ်ပါ `null`.

## လက်တွေ့လေ့ကျင့်ခန်းများ

### လေ့ကျင့်ခန်း ၁− မရှိသော product အပြုအမူကို စစ်ဆေးပါ

**စတင်ရန်:** ဖြန့်ချိထားသော API နှင့် `WEB_URL` အထက်တွင် ဖော်ပြထားသည်။
**ရည်မှန်းချက်:** မရှိသော row နှင့် ပျက်နေသော ဒေတာဘေ့စ်ကို ခွဲခြားသိရှိရန်။
တောင်းဆိုပါ `/health` နှင့် `/products/999` အထက်ပါ command များကို အသုံးပြုပါ။
**အောင်မြင်မှုစံနှုန်း / အဖြေ:** health သည် 200၊ မရှိသော product သည် 404 (500 သို့မဟုတ် 503 မဟုတ်ပါ).
**အဖြစ်များသော ပြဿနာ:** not-found တုံ့ပြန်ချက်ကို မြင်ရခြင်းက SQL ချိတ်ဆက်မှု ပျက်နေကြောင်း သက်သေပြသည်ဟု ထင်မှတ်ခြင်း။

### လေ့ကျင့်ခန်း ၂− seed လုပ်ထားသော တန်ဖိုးတစ်ခုကို ပြောင်းပါ

**စတင်ရန်:** နမူနာဒေတာဘေ့စ်သို့ ချိတ်ဆက်ထားသော Azure SQL Query Editor။
**ရည်မှန်းချက်:** API ဒေတာကို process memory ထဲမဟုတ်ဘဲ SQL တွင် သိမ်းထားကြောင်း ပြသရန်။

```sql
UPDATE products SET price = 0 WHERE id = 1;
SELECT id, name, price FROM products WHERE id = 1;
```

တောင်းဆိုပါ `${WEB_URL}/products/1`. **အောင်မြင်မှုစံနှုန်း:** ဈေးနှုန်းသည် `0.0`ဖြစ်ပြီး၊ `null`.
မဟုတ်ပါ။ မူလတန်ဖိုးကို ပြန်ထားပါ−

```sql
UPDATE products SET price = 1299.99 WHERE id = 1;
```

**အဖြစ်များသော ပြဿနာ:** Python seed list ကို ပြင်ခြင်းဖြင့် SQL ထဲရှိ ရှိပြီးသား row များကို အပ်ဒိတ်မလုပ်ပါ။
schema/ဒေတာ လေ့ကျင့်ခန်းများကို ထုတ်လုပ်မှုဒေတာဘေ့စ်တွင် မလုပ်ပါနှင့်။

### လေ့ကျင့်ခန်း ၃− ဖတ်ရှုရန်သာဖြစ်သော count endpoint ထည့်ပါ

**စတင်ရန်:** `src/web/app.py`.
**ရည်မှန်းချက်:** parameter မလိုသော aggregate query ကို အသုံးပြုပြီး API ကို တိုးချဲ့ရန်။
block `if __name__ == '__main__':` မတိုင်မီ ဤအရာကို ထည့်ပါ−

```python
@app.route('/product-count')
def product_count():
    from contextlib import closing
    with closing(get_db_connection()) as conn, closing(conn.cursor()) as cursor:
        cursor.execute("SELECT COUNT(*) FROM products")
        return jsonify({'count': cursor.fetchone()[0]})
```

လုပ်ဆောင်ပါ `azd deploy web`ပြီးနောက် `${WEB_URL}/product-count`.
**အောင်မြင်မှုစံနှုန်း:** 200 နှင့် `{"count":5}` မပြောင်းလဲရသေးသော seed ဒေတာဘေ့စ်တွင်။
**အဖြစ်များသော ပြဿနာ:** လမ်းကြောင်းကို ပြောင်းပြီး ပြန်လည်ဖြန့်ချိရန် မေ့သွားခြင်း။
ထုတ်လုပ်မှုအတွက် အမှားကိုင်တွယ်မှုနှင့်/စမ်းသပ်မှုများ ထည့်ပါ။ ဤလေ့ကျင့်ခန်းတိုသည် query ကိုသာ အာရုံစိုက်ထားသည်။

## ကုန်ကျစရိတ်၊ ထုတ်လုပ်မှုဆိုင်ရာ လိုအပ်ချက်များနှင့် ရှင်းလင်းဖယ်ရှားခြင်း

B1 App Service နှင့် Basic ဒေတာဘေ့စ်ကို စီစဉ်ပေးထားသရွေ့ ကုန်ကျစရိတ် ကောက်ခံသည်။
Web App ကို ရပ်ထားခြင်းသည် **မ** App Service plan အတွက် ကုန်ကျစရိတ်ကို ရပ်တန့်စေပါ။ မှတ်တမ်းများနှင့် သိုလှောင်မှုအတွက်လည်း ကုန်ကျစရိတ် ထပ်တိုးနိုင်သည်။
လက်ရှိ ဒေသအလိုက် ဈေးနှုန်းများကို သိရှိရန် [Azure ဈေးနှုန်းတွက်ချက်ကိရိယာ](https://azure.microsoft.com/pricing/calculator/)
ကို အသုံးပြုပါ။ F1 သို့ ပြောင်းလဲရာတွင်လည်း ပိတ်ထားရန် လိုအပ်သည် `alwaysOn`;
။ ၎င်းသည် တစ်ကြောင်းတည်းဖြင့် အစားထိုးနိုင်သော ဖြေရှင်းချက် မဟုတ်ပါ။ SQL serverless သည် အလိုအလျောက် အခမဲ့မဟုတ်ပါ။

ထုတ်လုပ်မှုအတွက် အနည်းဆုံးအခွင့်အရေးရှိသော app identity (SQL admin မဟုတ်သော),
authentication/authorization၊ private networking၊ လုံခြုံသော migration များ၊ connection
pooling/သက်တမ်းစီမံခန့်ခွဲမှု ပြန်လည်သုံးသပ်ခြင်း၊ telemetry၊ auditing၊ alert များ၊ စမ်းသပ်မှုများနှင့် ပြန်လည်ရယူရေးလုပ်ထုံးလုပ်နည်းများ လိုအပ်သည်။
Redis caching နှင့် ထပ်ဆောင်း table များသည် ဖွံ့ဖြိုးရေးဆိုင်ရာ အကြံဉာဏ်များသာဖြစ်ပြီး ဤလေ့ကျင့်ခန်းများတွင် အကောင်အထည်ဖော်ထားခြင်း မရှိပါ။

ဤနမူနာ၏ directory မှ စတင်ပါ−

```bash
azd down
```

ဖျက်ရန် အတည်ပြုချက်ကို ပြန်လည်စစ်ဆေးပြီး သီးသန့် resource group ကို ဖယ်ရှားပြီးကြောင်း အတည်ပြုပါ။
မသက်ဆိုင်သော ဒေတာများပါဝင်သည့် group များကို မဖျက်ပါနှင့်။

[Container နမူနာများ](../../../../examples/container-app) ·
[AI ဖွံ့ဖြိုးရေး](../../docs/chapter-02-ai-development/README.md) ·
[သင်တန်းပင်မစာမျက်နှာ](../../README.md) · [ပြဿနာတစ်ခု တင်ပြရန်](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->