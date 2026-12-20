# دو سروسز مائیکرو سروسز — Azure Container Apps

**سطح:** متوسط · **وقت:** 45–60 منٹ سیٹ اپ سمیت

یہ لرننگ سیمپل ایک **Node.js API گیٹ وے** اور ایک **صرف پڑھنے والا Python
پروڈکٹ سروس** کو نافذ کرتا ہے۔ سورس، Dockerfiles، Bicep، اور azd کنفیگریشن شامل ہیں۔
یہ ایک پروڈکشن ہارڈنڈ سسٹم نہیں ہے۔

## آپ کیا سیکھیں گے

- دو سروسز کو آزادانہ طور پر تعینات کریں۔
- HTTPS پر ایک داخلی بیک اینڈ FQDN استعمال کریں۔
- کامیاب، نہ ملنے، اور غیر دستیاب سروس کے جوابات کی تصدیق کریں۔
- ٹیلی میٹری اور آزادانہ اسکیلنگ کی حدوں کو سمجھیں۔

```mermaid
flowchart LR
    Client -->|HTTPS| Gateway[Public Node.js gateway — port 8080]
    Gateway -->|HTTPS internal FQDN| Product[Internal Python product API — port 8000]
    Gateway -. request/dependency telemetry .-> Insights[Application Insights]
    Product -. OpenTelemetry requests/dependencies/logs .-> Insights
```

پروڈکٹ کیٹلاگ میں میموری میں پانچ مقررہ مصنوعات ہیں۔ **کوئی POST،  
PUT، یا DELETE ہینڈلرز نہیں ہیں**، ڈیٹابیس، سروس بس، آرڈر/یوزر/نوٹیفیکیشن سروس،  
C#، یا Go کوڈ نہیں ہے۔ یہ مستقبل کی ترقی کے آئیڈیاز ہیں، شامل فیچرز نہیں۔  
گیٹ وے صارفین کو تصدیق نہیں کرتا؛ داخلی ان گریس درخواست کے اجازت نامے کا نعم البدل نہیں ہے۔  

## ضروریات  

مکمل کریں [واحد Flask API](../../../../../examples/container-app/simple-flask-api) سب سے پہلے۔
azd کا تازہ مستحکم ورژن انسٹال کریں (2026-12-10 کو تصدیق شدہ ریلیز: 1.40.1)، Azure CLI،
اور Docker جس کا ڈیمون چل رہا ہو۔ آپ کو Azure subscription، وسائل
کی تخلیق اور کردار تفویض کرنے کی اجازتیں، اور Container Apps کے لیے علاقائی کوٹہ درکار ہے۔

```bash
azd version
az version
docker info
azd auth login
az login
```

دونوں CLI ٹولز میں وہی سبسکرپشن استعمال کریں۔ نیچے دیئے گئے کمانڈز Bash استعمال کرتے ہیں۔  

## تعیناتی اور تصدیق  

ذخیرہ جاتی جڑ سے:  

```bash
cd examples/container-app/microservices
azd env new microservices-demo
azd up
GATEWAY_URL=$(azd env get-value API_GATEWAY_URL)
RG_NAME=$(azd env get-value AZURE_RESOURCE_GROUP)
GATEWAY_NAME=$(azd env get-value API_GATEWAY_NAME)
PRODUCT_NAME=$(azd env get-value PRODUCT_SERVICE_NAME)

curl --fail-with-body "${GATEWAY_URL}/health"
curl --fail-with-body "${GATEWAY_URL}/api/products"
curl --fail-with-body "${GATEWAY_URL}/api/products/1"
curl -i "${GATEWAY_URL}/api/products/999"
```

**کامیابی:** health 200؛ فہرست 200 کے ساتھ **پانچ** مصنوعات؛ پروڈکٹ 1 ایک لیپ ٹاپ ہے  
جس کی قیمت 999.99 ہے اور اسٹاک 50 ہے؛ نامعلوم پروڈکٹ 404 لوٹاتی ہے۔  
تفصیلات جوابات میں شامل ہیں؛ ٹائم اسٹیمپس مختلف ہوتے ہیں۔  

ابتدائی فراہمی پبلک hello-world تصاویر پورٹ 80 پر استعمال کرتی ہے تاکہ یہ  
خالی رجسٹری سے غیر موجود تصاویر نہ کھینچے۔ سروس مخصوص بائسک ماڈیولز  
اور پیرامیٹر فائلیں انہیں بنائی گئی تصاویر اور ایپ پورٹس/پروبز سے تبدیل کرتی ہیں جب  
`azd deploy`۔ اہم پیرامیٹر بعد میں فراہمی کے لیے شائع شدہ امیج نام محفوظ کرتے ہیں۔  

انٹیگریشن کے لیے، اہم اِن پٹس بدستور یہ ہیں `environmentName`, `location`,
`apiGatewayImage`، اور `productServiceImage`۔ امیج کی قدریں منسلک ہوتی ہیں
`SERVICE_API_GATEWAY_IMAGE_NAME` اور `SERVICE_PRODUCT_SERVICE_IMAGE_NAME`.
سروس پیرامیٹرز استعمال کرتے ہیں `AZURE_CONTAINER_ENVIRONMENT_NAME`,
`AZURE_CONTAINER_REGISTRY_NAME`, `APPLICATIONINSIGHTS_NAME`, `API_GATEWAY_NAME`,
`PRODUCT_SERVICE_NAME`، اور `PRODUCT_SERVICE_HOST` آؤٹ پٹس۔
ہے `AZURE_CONTAINER_REGISTRY_ENDPOINT`؛ عوامی توثیق کا اینڈپوائنٹ ہے
`API_GATEWAY_URL`. `PRODUCT_SERVICE_URL` ایک اندرونی HTTPS URL ہے۔
صارف کی جانب سے فراہم کردہ کوئی نئی اسناد یا پروویژننگ پیرامیٹرز نہیں ہیں۔

## خدمات اور نیٹ ورکنگ  

| سروس | ظاہری اختتامی پوائنٹس | ڈیفالٹ وسائل |  
|---|---|---|  
| گیٹ وے | GET `/`، `/health`، `/api/products`، `/api/products/:id` | 1 vCPU، 2 GiB، 2–20 نقول |  
| پروڈکٹ | GET `/`، `/health`، `/products`، `/products/<id>` | 0.5 vCPU، 1 GiB، 1–10 نقول |  

پروڈکٹ انگریس میں `external: false` اور `allowInsecure: false` شامل ہیں۔ بائسک  
`PRODUCT_SERVICE_URL=https://<actual-internal-fqdn>` کو گیٹ وے میں انجیکٹ کرتا ہے۔ HTTP  
ری ڈائریکٹ؛ HTTPS ترتیب دیے گئے انگریس سے میل کھاتا ہے۔ ایک مختصر DNS نام کو میل کھانا چاہیے
**حقیقی کنٹینر ایپ کا نام**, منطقی سروس کی کلید `product-service` نہیں۔
اپنا لیپ ٹاپ سے براہِ راست داخلی URL کو کال کرنے کی کوشش نہ کریں۔

پروڈکٹ کی درخواستوں کے لیے گیٹ وے کا ٹائم آؤٹ پانچ سیکنڈ ہے۔ گم شدہ پروڈکٹ آئی ڈیز
کا نتیجہ 404 ہوتا ہے؛ ٹرانسپورٹ کی ناکامیاں/اور دیگر بیک اینڈ کی ناکامیوں پر 503 لوٹاتا ہے۔ گیٹ وے
`/health` صرف گیٹ وے کی جانچ کرتا ہے، بیک اینڈ کی دستیابی کی نہیں۔
جوابات بیک اینڈ کے پتے یا استثنا کی تفصیلات ظاہر نہیں کرتے۔ خراب JSON
پر 400 لوٹاتا ہے، حد سے بڑا JSON باڈی 413 لوٹاتا ہے، اور نامعلوم راستوں پر JSON 404 لوٹاتا ہے۔

## فائلیں اور کنفیگریشن

```text
azure.yaml
infra/main.bicep
infra/main.parameters.json
infra/abbreviations.json
infra/core/container-apps-environment.bicep
infra/core/monitor.bicep
infra/app/api-gateway.bicep
infra/app/api-gateway.parameters.json
infra/app/product-service.bicep
infra/app/product-service.parameters.json
src/api-gateway/{app.js,app.test.js,telemetry.test.js,package.json,package-lock.json,Dockerfile}
src/product-service/{main.py,requirements.txt,Dockerfile}
```

اسکیلنگ، CPU/میموری، پورٹس، اور پروبز `infra/app/*.bicep` میں سیٹ کیے جاتے ہیں۔ ان
فائلوں کو بدلیں اور چھوڑیں `azd up` تاکہ انفراسٹرکچر اپلائی اور دوبارہ تعینات ہو۔ اس نمونے میں کوئی
`GATEWAY_MAX_REPLICAS` ماحول متغیر پیرامیٹر نہیں ہے۔

صرف کوڈ میں تبدیلیوں کے لیے:

```bash
azd deploy product-service
azd deploy api-gateway
```

Node امیج میں Node 26 LTS استعمال ہوتا ہے؛ Python امیج میں Python 3.15 استعمال ہوتا ہے، جو
Microsoft OpenTelemetry 1.6.0 کی `Python >=3.10` ضرورت پوری کرتا ہے۔ دونوں نان روٹ صارفین کے طور پر چلتے ہیں اور بائنڈ ہوتے ہیں
`0.0.0.0`./انگریس پروبز پورٹ 8080 استعمال کرتے ہیں (گیٹ وے) اور 8000 (پروڈکٹ)، بالترتیب۔
پرائیویٹ امیج پلز کے لیے رجسٹری کے دائرے تک محدود الگ مینیجڈ شناختیں استعمال کی جاتی ہیں، `AcrPull`,
رجسٹری کے ایڈمن پاس ورڈز نہیں۔ رجسٹری کا ایڈمن اکاؤنٹ غیر فعال ہے۔

سورس ریگریشن ٹیسٹس کے لیے، مقامی طور پر Python 3.15 اور Node.js 26.12.1 یا اس سے نیا 26.x ورژن استعمال کریں:

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/product-service/requirements.txt
python -m unittest discover -s src/product-service -p 'test_main.py' -v
cd src/api-gateway
npm ci
npm test
```

متوقع: مصنوعات کے چھ ٹیسٹ اور Node کے آٹھ ٹیسٹ نتائج کامیاب ہوں۔ گیٹ وے کے ٹیسٹ
ایک مقامی ٹیسٹ بیک اینڈ کو آزماتے ہیں، جس میں ٹائم آؤٹ، کنکشن منقطع ہونا، بیک اینڈ کی 500 خرابی،
404، غیر درست IDs، خراب JSON، اور حد سے بڑا اِن پٹ شامل ہیں۔ ان کے لیے Azure کی اسناد
درکار نہیں۔ فعال ٹیلی میٹری کے ریگریشن ٹیسٹ بھی تازہ
پروسیسز میں حقیقی SDKs کو آزماتے ہیں، اور Azure کو بھیجنے کے بجائے مقامی طور پر spans ریکارڈ کرتے ہیں۔
دیکھیں [ورژن اور HTTP ٹیسٹ گائیڈ](../README.md#versions-and-local-regression-checks)
مستحکم ریلیزز، سرکاری ذرائع، اور اختیاری پیکیج مرر بلڈ آرگیومنٹس کی مکمل تفصیل کے لیے۔

## Docker کے ساتھ مقامی ترقی

اس مثال کی ڈائریکٹری سے چلائیں۔ صارف کی تعریف کردہ نیٹ ورک استعمال کریں، **نہ کہ `localhost`
ایک کنٹینر سے دوسرے تک پہنچنے کے لیے**:

```bash
docker network create azd-microservices-demo
docker build -t local-product ./src/product-service
docker build -t local-gateway ./src/api-gateway
docker run -d --name azd-product --network azd-microservices-demo \
  -p 127.0.0.1:8001:8000 local-product
docker run -d --name azd-gateway --network azd-microservices-demo \
  -p 127.0.0.1:8080:8080 -e PRODUCT_SERVICE_URL=http://azd-product:8000 local-gateway
curl --fail-with-body http://localhost:8080/api/products
```

توقع کی جاتی ہے: پانچ مصنوعات۔ HTTP صرف اس مقامی Docker نیٹ ورک کے لیے استعمال ہوتا ہے۔

```bash
docker stop azd-product azd-gateway
docker rm azd-product azd-gateway
docker network rm azd-microservices-demo
```

## نگرانی

```bash
az containerapp logs show --name "$GATEWAY_NAME" --resource-group "$RG_NAME" --follow
# In a separate terminal:
az containerapp logs show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" --tail 100
```

`azd monitor --logs` پورٹل ویو کھولتا ہے؛ یہ ٹرمینل لاگز کو اسٹریم نہیں کرتا۔
Node SDK کو شروع ہونا چاہیے **اس سے پہلے کہ Express اور Axios لوڈ ہوں**. Application
Insights 3.17.1 آزمودہ Node.js 26.15.0 رن ٹائم کو سپورٹ کرتا ہے (اس کے Node 26 انجن
کی رینج ہے `^26.12.1`). npm overrides جان بوجھ کر اس کے exporter کو اس ورژن پر رکھتے ہیں
`1.0.0-beta.47`, جو Azure Monitor 1.21.0 کے dependency سے مطابقت رکھتا ہے، اور OpenTelemetry API
کو `1.9.1`, SDK 2.x کی peer range کے اندر۔ Exporter `beta.48` SDK 3.x کی dependencies متعارف کراتا ہے
؛ اس گراف میں دونوں API نسلوں کی اجازت دینے سے registration
کی خرابیاں اور no-op tracer provider پیدا ہوئے۔ ان مطابقتی پابندیوں کو اس وقت تک برقرار رکھیں جب تک
SDK کی اپ ڈیٹ enabled-telemetry regression میں کامیاب نہ ہو جائے۔
HTTP instrumentation کا override `@opentelemetry/instrumentation-http` کو
`0.222.0` پر مقرر کرتا ہے تاکہ [CVE-2026-128080](https://github.com/advisories/GHSA-3v2p-hm54-8qcq).
یہ ریلیز آنے والے request spans سے معلوم حساس query parameters، مثلاً دستخط شدہ URL کی اسناد، کو حذف کرتی ہے۔
ٹیلی میٹری regression اس بات کی جانچ کرتی ہے کہ یہ
حذف کاری غیر حساس query parameters کو برقرار رکھتے ہوئے ہوتی ہے۔

Node SDK گیٹ وے کی درخواستیں جمع کرتا ہے/انحصارات۔ Python معاون
`microsoft-opentelemetry` ڈسٹرو استعمال کرتا ہے، ریٹائرڈ OpenCensus نہیں۔ Flask بنانے سے پہلے،
`use_microsoft_opentelemetry(enable_azure_monitor=True, logger_name=__name__)`
خودکار Flask درخواستوں کی انسٹرومینٹیشن، معاون انحصار کو ترتیب دیتا ہے
انسٹرومینٹیشن اور ایپلیکیشن لاگز۔ درآمد کریں `Flask` **کے بعد** اس کال کے نتیجے میں: انسٹرومینٹر
کی جگہ لے لیتا ہے `flask.Flask`، اس لیے پہلے سے موجود `from flask import Flask`
غیر انسٹرومینٹڈ کلاس برقرار رکھتا ہے، چاہے logging اور HTTP کے انحصارات کام کریں۔
ڈسٹرو پڑھتا ہے
`APPLICATIONINSIGHTS_CONNECTION_STRING` ماحول سے
Bicep کے ذریعے Container Apps کے secret کے طور پر داخل کیا گیا۔ یہ قدر
موجود نہ ہو تو کوئی telemetry exporter شروع نہیں ہوتا، اس لیے مقامی ٹیسٹ آف لائن چلتے ہیں۔ Node اور Python کی انسٹرومینٹیشن کو چاہیے کہ
معیاری trace context آگے منتقل کرے؛ Azure ingestion اور cross-service correlation
کے لیے اب بھی deployment کی تصدیق درکار ہے۔

آنے والے HTTP SERVER spans کو درج ہونا چاہیے `requests`؛ جانے والے HTTP CLIENT
spans کو بھرتے ہیں `dependencies`۔ Python `logger.info` messages کو بھرتے ہیں `traces`,
نہیں `requests`، چاہے ان کے متن میں “Request” لکھا ہو۔ گیٹ وے `console.log`
messages stdout logs ہی رہتے ہیں؛ console telemetry فعال نہیں ہے۔ Sampling اور
ingestion میں تاخیر کا مطلب ہے کہ ضروری نہیں کہ ان جدولوں میں قطاروں کی تعداد برابر ہو۔
غیر متعین runtime `OTEL_SERVICE_NAME` ایک متبادل کردار پیدا کرتا ہے، مثلاً
`unknown_service:python3.15`؛ صرف اس بات کا مطلب یہ نہیں کہ request tracing خراب ہے۔
یہ runtime متغیر فی الحال Bicep کے ذریعے inject نہیں کیا جاتا اور نہ ہی azd env سے map کیا جاتا۔

Application Insights Logs میں، درخواستیں بنائیں اور معائنہ کریں:

```kusto
requests
| where timestamp > ago(1h)
| where name contains "products"
| summarize RequestCount=count(), AvgDuration=avg(duration) by bin(timestamp, 5m)
```

Python ایپلیکیشن پیغامات کے لیے:

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products"
| project timestamp, message, severityLevel
```

انجماد میں تاخیر اور سیمپلنگ کی اجازت دیں؛ ایک عین درخواست کی تعداد یا ایک
یقینی کردہ تاخیر کی توقع نہ کریں۔ کوئی کسٹم الرٹس یا ڈیش بورڈز ترتیب نہیں دیئے گئے۔

## عملی مشقیں

### مشق 1: کیٹلاگ میں ترمیم کریں

**ابتدائی مقام:** `src/product-service/main.py`.
**مقصد:** آزاد سروس کی تعیناتی کی تصدیق کریں۔
Laptop کا اسٹاک 50 سے 49 میں تبدیل کریں مقررہ `products` فہرست میں، چلائیں
`azd deploy product-service`، پھر درخواست کریں `${GATEWAY_URL}/api/products/1`۔

**کامیابی کے معیار / حل:** HTTP 200 کے ساتھ `"stock":49`۔ 50 بحال کریں اور دوبارہ تعینات کریں۔
**عام مسئلہ:** گیٹ وے کی ترمیم کرنا بجائے اس سروس کے جو کیٹلاگ کی مالک ہو۔
اس سے ماخذ ڈیٹا تبدیل ہوتا ہے، مستقل انوینٹری ڈیٹا بیس نہیں۔

### مشق 2: ریپلیکا کنفیگریشن کی تصدیق کریں

**ابتدائی مقام:** `infra/app/product-service.bicep`.
**مقصد:** آٹوسکیلنگ کا اندازہ لگائے بغیر بنیادی ڈھانچے میں تبدیلی دیکھیں۔
`minReplicas: 1` کو `minReplicas: 2` میں تبدیل کریں، `azd up` چلائیں، پھر:

```bash
az containerapp show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" \
  --query properties.template.scale -o json
```

**کامیابی کے معیار:** ترتیب یافتہ کم از کم 2 ہے اور زیادہ سے زیادہ 10 برقرار ہے۔
کم از کم 1 بحال کریں اور `azd up` چلائیں۔
**عام مسئلہ:** `azd deploy` اکیلا غیر متعلقہ مشترکہ بنیادی ڈھانچے پر تبدیلیاں لاگو نہیں کرتا۔
ناکامی کی مشابہت کے طور پر `maxReplicas` کو صفر پر سیٹ نہ کریں۔
یہ کنفیگریشن کی تصدیق کرتا ہے، لوڈ ٹیسٹ یا یقینی فوری ریپلیکا تعداد نہیں۔

### مشق 3: مقامی طور پر غیر دستیاب سروس کی ہینڈلنگ کا ٹیسٹ کریں

**ابتدائی مقام:** اوپر دونوں مقامی Docker کنٹینر چل رہے ہیں۔
**مقصد:** بیک اینڈ ناکامی کو گمشدہ پروڈکٹ سے تمیز دیں۔
صرف پروڈکٹ کنٹینر کو روکیں:

```bash
docker stop azd-product
curl -i http://localhost:8080/api/products
docker start azd-product
curl --fail-with-body http://localhost:8080/api/products
```

**کامیابی کے معیار:** جب روکا جائے، گیٹ وے 503 واپس کرے
`"error":"Product service unavailable"` کے ساتھ؛ دوبارہ شروع کے بعد، فہرست 200 واپس کرتی ہے۔
اگر ضروری ہو تو مختصر اسٹارٹ اپ تاخیر کے بعد دوبارہ کوشش کریں۔
**عام مسئلہ:** گیٹ وے کو روکنا ایک مختلف ناکامی کا ٹیسٹ کرتا ہے (کوئی HTTP جواب نہیں)۔

## اخراجات اور پیداوار کے خلاء

ڈیفالٹ کم از کم ریپلیکا کمپیوٹ کو چلتا رکھتا ہے۔ رجسٹری اور نگرانی بھی
چارجز لیتی ہے۔ کوئی تصدیق شدہ مقررہ $50/ماہ کل نہیں: علاقائی CPU/میموری کا اندازہ لگائیں،
ریپلیکا گھنٹے، درخواستیں، رجسٹری، اور لاگ برقرار رکھنے کو
[Azure پرائسنگ کیلکولیٹر](https://azure.microsoft.com/pricing/calculator/) میں۔
سیکھنے کے وسائل کو فوری طور پر حذف کریں۔

پیداواری کام میں توثیق شامل ہے/اجازت دہی، محدود دائرۂ کار والی منظم شناختیں،
مستقل ڈیٹا، اِن پٹ/جواب کی توثیق، مشاہدہ پذیری کی تصدیق،
بوجھ/ناکامی کی جانچ، CI/CD، الرٹس، اور بحالی کے طریقۂ کار۔ آرڈر شامل کرنا
سروس، قطار، یا ڈیٹابیس ایک الگ نفاذی کام ہے، نہ کہ کوئی مکمل شدہ
مشق یا یہاں پہلے سے دستیاب خصوصیت۔

## مسئلہ حل کرنا اور صفائی

- **پہلی provisioning کے دوران image نہیں ملی:** bootstrap میں public image استعمال ہونی چاہیے؛
  مین image parameter کی default settings اور deployment module mappings کی تصدیق کریں۔
- **503 مصنوعات:** product logs، image revision، اور injected internal HTTPS URL چیک کریں۔
- **404 غیر متوقع path:** product API صرف پڑھنے کے لیے ہے؛ کسی غیر موجود CRUD handler کے بجائے route کی تصدیق کریں۔
- **Telemetry موجود نہیں:** انہیں ظاہر کیے بغیر runtime connection strings کا معائنہ کریں اور
  ingestion میں تاخیر کی گنجائش رکھیں۔ تصدیق کریں کہ connection-string environment variable موجود ہے
  startup سے پہلے؛ مقامی طور پر چلانے پر telemetry جان بوجھ کر غیر فعال رہتی ہے۔
  SDK startup کو framework imports سے پہلے رکھیں اور committed lockfile کو انسٹال کریں
  اس کے ذریعے `npm ci`؛ OpenTelemetry API کی مختلف نسلیں خاموشی سے غیر فعال کر سکتی ہیں
  Node provider کو۔ صرف traces کو لاگ کرنا Flask request instrumentation کا ثبوت نہیں ہے۔

اس نمونہ کی ڈائریکٹری سے:

```bash
azd down
```

حذف کرنے کی پرامپٹس کا جائزہ لیں اور مخصوص ریسورس گروپ کے ہٹانے کی تصدیق کریں۔

[پچھلا: Flask API](../../../../../examples/container-app/simple-flask-api) · [اگلا: ڈیٹا بیس ایپ](../../../../../examples/database-app) ·
[AI ترقی](../../../docs/chapter-02-ai-development/README.md) ·
[کورس ہوم](../../../README.md) · [مسئلہ رپورٹ کریں](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->