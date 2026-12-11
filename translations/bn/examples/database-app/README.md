# Flask এবং App Service-এ Azure SQL

**স্তর:** মধ্যবর্তী · **সময়:** পূর্বশর্তসহ ৩০–৬০ মিনিট

এই নমুনায় Python Flask-এর একটি read API স্থাপন করা হয়েছে **Linux App Service-এ** এবং একটি Basic
Azure SQL ডেটাবেসে। সোর্স, Bicep এবং azd কনফিগারেশন অন্তর্ভুক্ত রয়েছে। এটি একটি
শেখার অ্যাপ্লিকেশন, উৎপাদনের জন্য প্রস্তুত ডেটাবেস আর্কিটেকচার নয়।

## আপনি যা শিখবেন

- Bicep দিয়ে App Service, SQL এবং মনিটরিং রিসোর্স তৈরি করুন।
- ক্রেডেনশিয়াল কমিট না করে এনক্রিপ্ট করা SQL সংযোগ কনফিগার করুন।
- Gunicorn worker চালু হওয়ার আগে একটি schema তৈরি করুন।
- প্রাথমিক ডেটা, না-পাওয়া রেসপন্স এবং ডেটাবেসের স্বাস্থ্য যাচাই করুন।

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service — Flask]
    Web -->|ODBC + encrypted SQL connection| SQL[Azure SQL — products table]
    Web -. application log traces .-> AI[Application Insights]
```

রিসোর্স: নির্দিষ্ট resource group, B1 Linux App Service plan, Python 3.11 Web
App, SQL server ও Basic 2-GB database, Application Insights এবং Log Analytics।
Web App-টি ব্যবহার করে **সোর্স/ZIP deployment এবং Oryx দিয়ে dependency ইনস্টলেশন**;
`azd deploy` ঐচ্ছিক Dockerfile তৈরি বা স্থাপন করে না।

## পূর্বশর্ত

- বর্তমান স্থিতিশীল [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
  (পর্যালোচনার সময় প্রকাশিত রিলিজ: 1.37.2).
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) যাচাইয়ের জন্য।
- Azure subscription, তালিকাভুক্ত রিসোর্স তৈরি করার অনুমতি এবং অঞ্চলে পর্যাপ্ত কোটা।
- Python **3.11** স্থানীয় ডেভেলপমেন্টের জন্য; কমিট করা `pyodbc==5.0.1` লাগতে পারে
  নতুন Python সংস্করণে নেটিভ বিল্ড টুল।
- Microsoft ODBC Driver 18 (অথবা 17) স্থানীয় মেশিনে SQL Server-এর জন্য। `pip install
  pyodbc` সিস্টেম ড্রাইভার ইনস্টল করে না। দেখুন
  [ODBC ইনস্টলেশন](https://learn.microsoft.com/sql/connect/odbc/download-odbc-driver-for-sql-server).
- ঐচ্ছিক কনটেইনার স্থানীয়ভাবে পরীক্ষা করলেই শুধু Docker দরকার।

```bash
azd version
az version
azd auth login
az login
```

দুই টুলেই একই subscription ব্যবহার করুন। নিচের কমান্ডগুলো Bash ব্যবহার করে।

## স্থাপন

রিপোজিটরির রুট ডিরেক্টরি থেকে:

```bash
cd examples/database-app
azd env new sql-demo
azd provision
azd deploy
WEB_URL=$(azd env get-value WEB_APP_URI)
WEB_NAME=$(azd env get-value WEB_APP_NAME)
RG_NAME=$(azd env get-value AZURE_RESOURCE_GROUP)
```

সমর্থিত একটি অঞ্চল বেছে নিন। `sqlAdminLogin` ডিফল্ট হিসেবে ব্যবহার করে `sqladmin`; আবশ্যক
`sqlAdminPassword` একটি সুরক্ষিত প্যারামিটার। প্রম্পট এলে শক্তিশালী পাসওয়ার্ড দিন।
স্থাপনার ক্রেডেনশিয়াল Git বা ইস্যু রিপোর্টে রাখবেন না। বর্তমান connection
string-এ পাসওয়ার্ড ইন্টারপোলেশনের ক্ষেত্রে পাসওয়ার্ডে connection string-এর ডিলিমিটার থাকা চলবে না, যেমন
। `;`এ ধরনের মান ব্যবহার করার আগে এস্কেপিং সমন্বয় করুন।

Bicep একটি startup command সেট করে, যা চালায় `init_database()` **এর আগে** Gunicorn
worker চালু হয়। এটি দরকার, কারণ `app:app` চালালে
Python-এর `if __name__ == '__main__'` ব্লকটি কার্যকর হয় না। নতুন ডেটাবেসে initialization
তৈরি করে `products` এবং পাঁচটি সারি যোগ করে। এটি শেখানোর জন্য একটি সাধারণ seed,
একাধিক instance-এ একযোগে migration চালানোর কাঠামো নয়; instance বাড়ানোর আগে যথাযথ migration ব্যবহার করুন।

connection string-এ স্পষ্টভাবে driver উল্লেখ না থাকলে অ্যাপটি প্রথমে ইনস্টল করা Microsoft ODBC Driver 18, তারপর 17 বেছে নেয়।
দুটির কোনোটিই না থাকলে, কীভাবে ইনস্টল করতে হবে তা জানিয়ে startup ব্যর্থ হয়।
নির্বাচিত
App Service runtime-এ driver আছে কি না যাচাই করুন; আছে ধরে নেবেন না।

## যাচাই

```bash
curl --fail-with-body "${WEB_URL}/"
curl --fail-with-body "${WEB_URL}/health"
curl --fail-with-body "${WEB_URL}/products"
curl --fail-with-body "${WEB_URL}/products/1"
curl -i "${WEB_URL}/products/999"
```

প্রত্যাশিত ফলাফল:

- `/` endpoint-এর তথ্য ফেরত দেয়।
- `/health` 200 ফেরত দেয়, সঙ্গে `{"status":"healthy","database":"connected"}`.
- `/products` নতুন ডেটাবেসে পাঁচটি প্রাথমিক পণ্য ফেরত দেয়।
- `/products/1` 1299.99 দামসহ Laptop ফেরত দেয়।
- না-থাকা পণ্যের ক্ষেত্রে 404 ফেরত দেয়, সঙ্গে `{"error":"Product not found"}`.

API-টি শুধু পড়ার জন্য। এতে কোনো POST/PUT/DELETE route বা ব্রাউজার UI নেই।
ডেটাবেস সংযোগ ব্যর্থ হলে `/health`থেকে 503 ফেরত আসে; এটি সফলতা নয়।

## ফাইল ও কনফিগারেশন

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

`SQL_CONNECTION_STRING` Web App module-এ সুরক্ষিত Bicep parameter হিসেবে পাঠানো হয়
এবং App Service settings-এ সংরক্ষিত হয়, deployment output-এ নয়।
`APPLICATIONINSIGHTS_CONNECTION_STRING` log export কনফিগার করে।
`SCM_DO_BUILD_DURING_DEPLOYMENT=true` server-side dependency installation চালু করে।
ইচ্ছামতো `azd env` মান সেট করলেই app settings স্বয়ংক্রিয়ভাবে পরিবর্তিত হয় না।

SQL firewall-এর `0.0.0.0` নিয়মটি থেকে সংযোগের অনুমতি দেয় **Azure পরিষেবাগুলোকে,
অন্যান্য গ্রাহকের subscription-সহ,**, SQL authentication-এর শর্তে। এটি
শুধু এই app বা subscription-এ সীমাবদ্ধ নয়। SQL public network access চালু আছে।
উৎপাদনে ব্যবহারের আগে সীমিত পরিসরের নেটওয়ার্কিং এবং admin নয় এমন app identity ব্যবহার করুন।

## স্থানীয় ডেভেলপমেন্ট

Python 3.11 এবং ইনস্টল করা Microsoft SQL ODBC driver ব্যবহার করুন:

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/web/requirements.txt
export SQL_CONNECTION_STRING='Server=tcp:YOUR_SERVER.database.windows.net,1433;Database=YOUR_DATABASE;UID=YOUR_USER;PWD=YOUR_PASSWORD;Encrypt=yes;TrustServerCertificate=no;Connection Timeout=30;'
python src/web/app.py
```

নিরাপদভাবে placeholder-গুলো বদলান। কপি করা `.env` ফাইলটি **স্বয়ংক্রিয়ভাবে লোড হয় না**
এই অ্যাপ্লিকেশনে। এর বদলে বর্তমান shell-এ environment variable export করুন।
ল্যাপটপ থেকে Azure SQL ব্যবহার করতে, সাময়িকভাবে শুধু নিজের public IP-কে অনুমতি দিন:

```bash
SQL_SERVER=$(azd env get-value SQL_SERVER_NAME)
MY_IP=YOUR_PUBLIC_IP
az sql server firewall-rule create -g "$RG_NAME" -s "$SQL_SERVER" \
  -n AllowMyLearningIP --start-ip-address "$MY_IP" --end-ip-address "$MY_IP"
```

পরীক্ষার পরে নিয়মটি সরিয়ে ফেলুন:

```bash
az sql server firewall-rule delete -g "$RG_NAME" -s "$SQL_SERVER" -n AllowMyLearningIP
```

এই উদাহরণের ডিরেক্টরি থেকে ঐচ্ছিক কনটেইনার পরীক্ষা:

```bash
docker build -t sql-flask:local src/web
docker run --rm -p 8000:8000 -e SQL_CONNECTION_STRING sql-flask:local
```

এই image-টি Debian 12 package repository ব্যবহার করে Driver 18 ইনস্টল করে, যা এর
Bookworm base-এর সঙ্গে মেলে; এরপর একবার ডেটাবেস initialize করে, তারপর Gunicorn চালু করে।

## মনিটরিং ও সমস্যা সমাধান

চালু করুন/startup সমস্যা অনুসন্ধানের সময় App Service filesystem-এর application log অনুসরণ করুন:

```bash
az webapp log config --name "$WEB_NAME" --resource-group "$RG_NAME" \
  --application-logging filesystem --level information
az webapp log tail --name "$WEB_NAME" --resource-group "$RG_NAME"
```

এই কোড application **log trace** একটি পুরোনো OpenCensus handler-এর মাধ্যমে export করে।
এটি Flask request-এর স্বয়ংক্রিয়/dependency tracing, Live Metrics,
SQL auditing, diagnostic settings বা alert কনফিগার করে না। এগুলোর জন্য আলাদা সেটআপ দরকার।
নতুন instrumentation-এর জন্য Azure Monitor OpenTelemetry ব্যবহার করাই ভালো।

API-তে অনুরোধ পাঠানোর পরে Application Insights Logs-এ:

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products" or message contains "Health check"
| project timestamp, message, severityLevel
```

ডেটা আসার জন্য অপেক্ষা করুন। এই log-ভিত্তিক instrumentation-এর সম্পন্ন হওয়ার
শর্ত হিসেবে request table বা Live Metrics activity গণ্য নয়।

- **Driver নেই:** পরীক্ষা করুন `pyodbc.drivers()` runtime-এ এবং একটি
  সমর্থিত Microsoft ODBC driver ইনস্টল করুন। শুধু Python package যথেষ্ট নয়।
- **সংযোগ ব্যর্থ:** SQL settings, ক্রেডেনশিয়াল, firewall এবং নির্বাচিত
  subscription পরীক্ষা করুন। ত্রুটি এড়াতে encryption বন্ধ করবেন না।
- **products table নেই:** Bicep startup command স্থাপন করা হয়েছে কি না নিশ্চিত করুন;
  চালালে `gunicorn app:app` শুধু initialization হয় না।
- **package build ব্যর্থ:** Python 3.11 ব্যবহার করুন অথবা নেটিভ build-এর পূর্বশর্তগুলো সরবরাহ করুন।
- **দামের ডেটা শূন্য:** শূন্য একটি বৈধ decimal মূল্য; এটি 0.0 হিসেবে serialize হতে হবে,
  এভাবে নয় `null`.

## ব্যবহারিক অনুশীলন

### অনুশীলন ১: না-থাকা পণ্যের আচরণ যাচাই করুন

**শুরু করার অবস্থা:** স্থাপিত API এবং `WEB_URL` উপরে।
**লক্ষ্য:** না-থাকা সারি এবং ভাঙা ডেটাবেসের মধ্যে পার্থক্য শনাক্ত করা।
অনুরোধ পাঠান `/health` এবং `/products/999` উপরের কমান্ডগুলো ব্যবহার করে।
**সাফল্যের শর্ত / উত্তর:** health 200, না-থাকা পণ্যের জন্য 404 (500 বা 503 নয়).
**সাধারণ সমস্যা:** ধরে নেওয়া যে not-found রেসপন্স মানে SQL সংযোগ ভাঙা।

### অনুশীলন ২: প্রাথমিক ডেটার একটি মান পরিবর্তন করুন

**শুরু করার অবস্থা:** নমুনা ডেটাবেসে সংযুক্ত Azure SQL Query Editor।
**লক্ষ্য:** দেখানো যে API-র ডেটা process memory-তে নয়, SQL-এ সংরক্ষিত।

```sql
UPDATE products SET price = 0 WHERE id = 1;
SELECT id, name, price FROM products WHERE id = 1;
```

অনুরোধ পাঠান `${WEB_URL}/products/1`. **সাফল্যের শর্ত:** মূল্য হবে `0.0`, নয় `null`.
মানটি আগের অবস্থায় ফিরিয়ে আনুন:

```sql
UPDATE products SET price = 1299.99 WHERE id = 1;
```

**সাধারণ সমস্যা:** Python seed list সম্পাদনা করলে SQL-এ আগে থেকে থাকা সারি আপডেট হয় না।
schema-সংক্রান্ত/ডেটা অনুশীলন production database-এ চালাবেন না।

### অনুশীলন ৩: শুধু-পড়ার একটি count endpoint যোগ করুন

**শুরু করার অবস্থা:** `src/web/app.py`.
**লক্ষ্য:** parameter-বিহীন aggregate query ব্যবহার করে API সম্প্রসারণ করা।
ব্লকের আগে এটি যোগ করুন: `if __name__ == '__main__':` ব্লক:

```python
@app.route('/product-count')
def product_count():
    from contextlib import closing
    with closing(get_db_connection()) as conn, closing(conn.cursor()) as cursor:
        cursor.execute("SELECT COUNT(*) FROM products")
        return jsonify({'count': cursor.fetchone()[0]})
```

চালান `azd deploy web`, তারপর অনুরোধ পাঠান `${WEB_URL}/product-count`.
**সাফল্যের শর্ত:** 200, সঙ্গে `{"count":5}` অপরিবর্তিত প্রাথমিক ডেটাবেসে।
**সাধারণ সমস্যা:** route পরিবর্তন করে redeploy করতে ভুলে যাওয়া।
production-এর জন্য error handling/এবং test যোগ করুন; এই সংক্ষিপ্ত অনুশীলনে query-তে মনোযোগ দেওয়া হয়েছে।

## খরচ, production-এর ঘাটতি এবং পরিষ্কারকরণ

B1 App Service এবং Basic database চালু থাকা পর্যন্ত বিল হয়।
Web App বন্ধ করলেও **নয়** App Service plan-এর বিলিং বন্ধ হয়। Log এবং storage-এর জন্য অতিরিক্ত খরচ হতে পারে।
বর্তমান আঞ্চলিক মূল্য জানতে [Azure pricing calculator](https://azure.microsoft.com/pricing/calculator/)
ব্যবহার করুন। F1-এ পরিবর্তন করলেও নিষ্ক্রিয় করতে হবে `alwaysOn`;
এটি এক লাইনে বদলে নেওয়ার মতো বিকল্প নয়। SQL serverless স্বয়ংক্রিয়ভাবে বিনামূল্যে হয় না।

production-এর কাজের মধ্যে রয়েছে ন্যূনতম অনুমতিসম্পন্ন app identity (SQL admin নয়),
authentication/authorization, private networking, নিরাপদ migration, connection
pooling,/lifecycle পর্যালোচনা, telemetry, auditing, alert, test এবং recovery পদ্ধতি।
Redis caching এবং অতিরিক্ত table হলো ডেভেলপমেন্টের ধারণা, বাস্তবায়িত অনুশীলন নয়।

এই উদাহরণের ডিরেক্টরি থেকে:

```bash
azd down
```

মুছে ফেলার প্রম্পট পর্যালোচনা করুন এবং নিশ্চিত করুন যে নির্দিষ্ট resource group-টি সরানো হয়েছে।
সম্পর্কহীন ডেটা থাকা group মুছবেন না।

[কনটেইনার উদাহরণ](../../../../examples/container-app) ·
[AI ডেভেলপমেন্ট](../../docs/chapter-02-ai-development/README.md) ·
[কোর্সের হোম](../../README.md) · [সমস্যা জানান](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->