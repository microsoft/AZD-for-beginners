# ریزخدمت‌های دو‌سرویسی — Azure Container Apps

**سطح:** متوسط · **زمان:** ۴۵ تا ۶۰ دقیقه، با احتساب راه‌اندازی

این نمونهٔ آموزشی، یک **درگاه API با Node.js** و یک سرویس **محصول پایتونِ فقط‌خواندنی
را پیاده‌سازی می‌کند**. کد منبع، Dockerfileها، Bicep و پیکربندی azd نیز گنجانده شده‌اند.
این سیستم برای استفادهٔ عملیاتی سخت‌سازی نشده است.

## آنچه یاد می‌گیرید

- دو سرویس را مستقل از یکدیگر مستقر کنید.
- از FQDN داخلیِ بک‌اند روی HTTPS استفاده کنید.
- پاسخ‌های موفق، یافت‌نشدن و در دسترس‌نبودن سرویس را بررسی کنید.
- تله‌متری و مرزهای مقیاس‌پذیری مستقل را بشناسید.

```mermaid
flowchart LR
    Client -->|HTTPS| Gateway[Public Node.js gateway — port 8080]
    Gateway -->|HTTPS internal FQDN| Product[Internal Python product API — port 8000]
    Gateway -. request/dependency telemetry .-> Insights[Application Insights]
    Product -. OpenTelemetry requests/dependencies/logs .-> Insights
```

کاتالوگ محصولات شامل پنج محصول ثابت در حافظه است. هیچ **POST،
PUT یا DELETE وجود ندارد**, پایگاه داده، Service Bus، سرویس سفارش،/کاربر،/سرویس اعلان،
C#یا کد Go وجود ندارد. این‌ها ایده‌هایی برای توسعهٔ آینده‌اند، نه قابلیت‌های گنجانده‌شده.
درگاه، کاربران را احراز هویت نمی‌کند؛ ورودی داخلی جایگزین
مجوزدهی در سطح برنامه نیست.

## پیش‌نیازها

ابتدا [API تک‌سرویسی Flask](../../../../../examples/container-app/simple-flask-api) را تکمیل کنید.
نسخهٔ پایدار فعلی azd را نصب کنید (نسخهٔ تأییدشده در ۲۰۲۶-۱۲-۱۰: 1.40.1)، Azure CLI،
و Docker را با دیمونِ در حال اجرا نصب کنید. به اشتراک Azure، مجوزهای
ایجاد منابع و تخصیص نقش، و سهمیهٔ منطقه‌ای Container Apps نیاز دارید.

```bash
azd version
az version
docker info
azd auth login
az login
```

در هر دو ابزار خط فرمان از یک اشتراک استفاده کنید. دستورهای زیر برای Bash هستند.

## استقرار و بررسی

از ریشهٔ مخزن اجرا کنید:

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

**موفقیت:** سلامت ۲۰۰؛ فهرست ۲۰۰ با **پنج** محصول؛ محصول ۱ یک لپ‌تاپ است
با قیمت ۹۹۹٫۹۹ و موجودی ۵۰؛ محصول ناشناخته پاسخ ۴۰۴ می‌دهد.
توضیحات در پاسخ‌ها گنجانده شده‌اند؛ زمان‌مهرها متغیرند.

تأمین اولیه از تصاویر عمومی hello-world روی درگاه ۸۰ استفاده می‌کند تا تلاش نکند
تصاویر ناموجود را از یک رجیستری خالی دریافت کند. ماژول‌های Bicep مختص سرویس
و فایل‌های پارامتر، آن‌ها را با تصاویر ساخته‌شده و درگاه‌های برنامه و/کاوشگرهای سلامت جایگزین می‌کنند، هنگام
`azd deploy`. پارامترهای اصلی، نام تصاویر منتشرشده را برای تأمین منابع بعدی حفظ می‌کنند.

برای یکپارچه‌سازی، ورودی‌های اصلی همچنان عبارت‌اند از `environmentName`, `location`,
`apiGatewayImage`، و `productServiceImage`. مقادیر تصویر به
`SERVICE_API_GATEWAY_IMAGE_NAME` و `SERVICE_PRODUCT_SERVICE_IMAGE_NAME`.
پارامترهای سرویس، خروجی‌های `AZURE_CONTAINER_ENVIRONMENT_NAME`,
`AZURE_CONTAINER_REGISTRY_NAME`, `APPLICATIONINSIGHTS_NAME`, `API_GATEWAY_NAME`,
`PRODUCT_SERVICE_NAME`، و `PRODUCT_SERVICE_HOST` نقطهٔ پایانی رجیستری
است `AZURE_CONTAINER_REGISTRY_ENDPOINT`؛ نقطهٔ پایانی عمومیِ تأیید
`API_GATEWAY_URL`. `PRODUCT_SERVICE_URL` یک نشانی اینترنتی داخلی HTTPS است.
هیچ اعتبارنامه یا پارامتر تأمین منابع جدیدی از کاربر دریافت نمی‌شود.

## سرویس‌ها و شبکه

| سرویس | نقاط پایانی در معرض دسترسی | منابع پیش‌فرض |
|---|---|---|
| درگاه | GET `/`, `/health`, `/api/products`, `/api/products/:id` | ۱ vCPU، ۲ GiB، ۲ تا ۲۰ نمونه |
| محصول | GET `/`, `/health`, `/products`, `/products/<id>` | ۰٫۵ vCPU، ۱ GiB، ۱ تا ۱۰ نمونه |

ورودی محصول دارای `external: false` و `allowInsecure: false`است. Bicep،
`PRODUCT_SERVICE_URL=https://<actual-internal-fqdn>` را به درگاه تزریق می‌کند. HTTP باعث
تغییر مسیر می‌شود؛ HTTPS با ورودی پیکربندی‌شده سازگار است. نام کوتاه DNS باید با
**نام واقعی Container App**, مطابقت داشته باشد، نه کلید منطقی سرویس `product-service`.
از لپ‌تاپ خود مستقیماً به نشانی اینترنتی داخلی وصل نشوید.

درگاه برای فراخوانی‌های محصول مهلت زمانی پنج‌ثانیه‌ای دارد. شناسه‌های محصولِ ناموجود
به‌صورت ۴۰۴ برگردانده می‌شوند؛ خطاهای انتقال،/و دیگر خطاهای بک‌اند با ۵۰۳ پاسخ داده می‌شوند. درگاه
`/health` فقط خود درگاه را بررسی می‌کند، نه در دسترس‌بودن بک‌اند را.
پاسخ‌ها نشانی‌های بک‌اند یا جزئیات استثناها را افشا نمی‌کنند. JSON معیوب
پاسخ ۴۰۰ می‌دهد، بدنهٔ JSON بیش‌ازحد بزرگ پاسخ ۴۱۳ می‌دهد و مسیرهای ناشناخته JSON ۴۰۴ برمی‌گردانند.

## فایل‌ها و پیکربندی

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

مقیاس‌پذیری، CPU،/حافظه، درگاه‌ها و کاوشگرها در `infra/app/*.bicep`تنظیم شده‌اند. این
فایل‌ها را تغییر دهید و `azd up` را اجرا کنید تا زیرساخت اعمال و برنامه دوباره مستقر شود. در این نمونه
`GATEWAY_MAX_REPLICAS` پارامتری برای متغیرهای محیطی وجود ندارد.

برای تغییرات صرفاً در کد:

```bash
azd deploy product-service
azd deploy api-gateway
```

تصویر Node از Node 26 LTS استفاده می‌کند؛ تصویر Python از Python 3.15 استفاده می‌کند که با
نیازمندی Microsoft OpenTelemetry 1.6.0 `Python >=3.10` سازگار است. هر دو با کاربر غیرریشه اجرا می‌شوند و به
`0.0.0.0`متصل می‌شوند. کاوشگرهای ورودی/به‌ترتیب از درگاه ۸۰۸۰ (برای درگاه) و ۸۰۰۰ (برای محصول)استفاده می‌کنند.
برای دریافت تصاویر خصوصی، از هویت‌های مدیریت‌شدهٔ جداگانه با دامنهٔ محدود به رجیستری استفاده می‌شود، `AcrPull`,
نه گذرواژه‌های مدیر رجیستری. حساب مدیر رجیستری غیرفعال است.

برای آزمون‌های رگرسیون کد منبع، به‌صورت محلی از Python 3.15 و Node.js 26.12.1 یا نسخهٔ جدیدتر 26.x استفاده کنید:

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/product-service/requirements.txt
python -m unittest discover -s src/product-service -p 'test_main.py' -v
cd src/api-gateway
npm ci
npm test
```

نتیجهٔ مورد انتظار: شش آزمون محصول و هشت نتیجهٔ آزمون Node با موفقیت می‌گذرند. آزمون‌های درگاه
یک بک‌اند آزمایشی محلی را بررسی می‌کنند؛ از جمله مهلت زمانی، قطع اتصال، خطای ۵۰۰ بک‌اند،
۴۰۴، شناسه‌های نامعتبر، JSON معیوب و ورودی بیش‌ازحد بزرگ. این آزمون‌ها به اعتبارنامهٔ Azure
نیاز ندارند. آزمون‌های رگرسیونِ تله‌متریِ فعال نیز SDKهای واقعی را در فرایندهای تازه بررسی می‌کنند،
و ردپاها را به‌صورت محلی ثبت می‌کنند، نه اینکه آن‌ها را به Azure بفرستند.
برای نسخه‌های پایدار دقیق، منابع رسمی و آرگومان‌های اختیاری ساختِ آینهٔ بسته، [راهنمای نسخه‌ها و آزمون HTTP](../README.md#versions-and-local-regression-checks)
را ببینید.

## توسعهٔ محلی با Docker

از پوشهٔ این نمونه اجرا کنید. از یک شبکهٔ تعریف‌شده توسط کاربر استفاده کنید، **نه `localhost`
برای دسترسی از یک کانتینر به کانتینر دیگر**:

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

نتیجهٔ مورد انتظار: پنج محصول. HTTP فقط برای این شبکهٔ محلی Docker استفاده می‌شود.

```bash
docker stop azd-product azd-gateway
docker rm azd-product azd-gateway
docker network rm azd-microservices-demo
```

## پایش

```bash
az containerapp logs show --name "$GATEWAY_NAME" --resource-group "$RG_NAME" --follow
# In a separate terminal:
az containerapp logs show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" --tail 100
```

`azd monitor --logs` نمایی در پورتال باز می‌کند؛ گزارش‌های ترمینال را به‌صورت زنده پخش نمی‌کند.
SDK مربوط به Node باید پیش از بارگذاری **Express و Axios راه‌اندازی شود**. برنامه
Insights 3.17.1 از محیط اجرایی Node.js 26.15.0 که آزموده شده پشتیبانی می‌کند (محدودهٔ موتور Node 26 آن
برابر است با `^26.12.1`). بازنویسی‌های npm عمداً صادرکنندهٔ آن را روی
`1.0.0-beta.47`نگه می‌دارند تا با وابستگی Azure Monitor 1.21.0 مطابقت داشته باشد، و API مربوط به OpenTelemetry را
روی `1.9.1`نگه می‌دارند که در محدودهٔ همتای SDK 2.x است. صادرکنندهٔ `beta.48` وابستگی‌های SDK 3.x را وارد می‌کند
؛ اجازه‌دادن به هر دو نسل API در این گراف باعث خطاهای ثبت و یک ارائه‌دهندهٔ ردیابِ بدون‌عملکرد شد.
این محدودیت‌های سازگاری را حفظ کنید تا به‌روزرسانی SDK آزمون رگرسیونِ تله‌متریِ فعال را با موفقیت بگذراند.
تا زمانی که به‌روزرسانی SDK آزمون رگرسیون تله‌متریِ فعال را با موفقیت بگذراند.
بازنویسی ابزارسازی HTTP، `@opentelemetry/instrumentation-http` را روی
`0.222.0` ثابت می‌کند تا [CVE-2026-128080](https://github.com/advisories/GHSA-3v2p-hm54-8qcq).
این نسخه، اطلاعات حساس شناخته‌شدهٔ پارامترهای پرس‌وجو، مانند اعتبارنامه‌های نشانی اینترنتی امضاشده، را از ردپاهای درخواست ورودی حذف می‌کند.
رگرسیون تله‌متری این حذف را بررسی می‌کند،
در حالی که پارامترهای پرس‌وجوی غیرحساس حفظ می‌شوند.

SDK مربوط به Node، درخواست‌های ورودی درگاه را جمع‌آوری می‌کند/و وابستگی‌ها را ثبت می‌کند. Python از
`microsoft-opentelemetry` توزیع پشتیبانی‌شده استفاده می‌کند، نه OpenCensus منسوخ‌شده. پیش از ایجاد Flask،
`use_microsoft_opentelemetry(enable_azure_monitor=True, logger_name=__name__)`
ابزارسازی خودکار درخواست‌های Flask، ابزارسازی وابستگی‌های پشتیبانی‌شده،
و گزارش‌های برنامه را پیکربندی می‌کند. پس از `Flask` **آن فراخوانی** را وارد کنید:
ابزارساز، `flask.Flask`را جایگزین می‌کند؛ بنابراین اگر زودتر وارد شود، `from flask import Flask`
یک کلاسِ بدون ابزارسازی باقی می‌ماند، حتی اگر گزارش‌گیری و وابستگی‌های HTTP کار کنند.
توزیع،
`APPLICATIONINSIGHTS_CONNECTION_STRING` را از محیط می‌خواند؛ Bicep آن را به‌عنوان یک راز در
Container Apps تزریق می‌کند. اگر این مقدار وجود نداشته باشد، هیچ صادرکنندهٔ تله‌متری راه‌اندازی نمی‌شود؛
بنابراین آزمون‌های محلی آفلاین کار می‌کنند. ابزارسازی Node و Python باید
بافت ردیابی استاندارد را منتقل کند؛ ورود داده به Azure و همبستگی بین سرویس‌ها
همچنان به تأیید پس از استقرار نیاز دارند.

ردپاهای HTTP SERVER ورودی باید مقداردهی کنند: `requests`؛ ردپاهای HTTP CLIENT خروجی
مقداردهی می‌کنند: `dependencies`. پیام‌های Python `logger.info` مقداردهی می‌کنند: `traces`,
نه `requests`، حتی وقتی متن آن‌ها می‌گوید «درخواست». پیام‌های درگاه `console.log`
به‌صورت گزارش‌های stdout باقی می‌مانند؛ تله‌متری کنسول فعال نیست. نمونه‌برداری و
تأخیر ورود داده یعنی تعداد ردیف‌های این جدول‌ها لزوماً برابر نیست.
تنظیم‌نشدن متغیر محیطی زمان اجرا، `OTEL_SERVICE_NAME` نقشی جایگزین مانند
`unknown_service:python3.15`ایجاد می‌کند؛ این موضوع به‌تنهایی به معنی خرابی ردیابی درخواست نیست.
این متغیر زمان اجرا در حال حاضر نه توسط Bicep تزریق می‌شود و نه از azd env نگاشت می‌شود.

در Application Insights Logs، درخواست ایجاد کنید و موارد زیر را بررسی کنید:

```kusto
requests
| where timestamp > ago(1h)
| where name contains "products"
| summarize RequestCount=count(), AvgDuration=avg(duration) by bin(timestamp, 5m)
```

برای پیام‌های برنامهٔ Python:

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products"
| project timestamp, message, severityLevel
```

برای ورود داده و نمونه‌برداری فرصت بدهید؛ انتظار تعداد دقیق درخواست‌ها یا
تأخیر تضمین‌شده را نداشته باشید. هیچ هشدار یا داشبورد سفارشی پیکربندی نشده است.

## تمرین‌های عملی

### تمرین ۱: تغییر کاتالوگ

**نقطهٔ شروع:** `src/product-service/main.py`.
**هدف:** استقرار مستقل سرویس را بررسی کنید.
موجودی Laptop را در `products` فهرست ثابت، از ۵۰ به ۴۹ تغییر دهید،
`azd deploy product-service`را اجرا کنید و سپس درخواست دهید `${GATEWAY_URL}/api/products/1`.

**معیارهای موفقیت / راه‌حل:** پاسخ HTTP 200 همراه با `"stock":49`را دریافت کنید. موجودی را به ۵۰ برگردانید و دوباره مستقر کنید.
**مشکل رایج:** ویرایش درگاه به‌جای سرویسی که مالک کاتالوگ است.
این کار دادهٔ منبع را تغییر می‌دهد، نه یک پایگاه دادهٔ پایدار موجودی را.

### تمرین ۲: بررسی پیکربندی نمونه‌ها

**نقطهٔ شروع:** `infra/app/product-service.bicep`.
**هدف:** تغییر زیرساخت را بدون حدس‌زدن دربارهٔ مقیاس‌پذیری خودکار مشاهده کنید.
را به `minReplicas: 1` تغییر دهید `minReplicas: 2`، اجرا کنید `azd up`و سپس:

```bash
az containerapp show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" \
  --query properties.template.scale -o json
```

**معیارهای موفقیت:** حداقلِ پیکربندی‌شده ۲ است و حداکثر همچنان ۱۰ باقی می‌ماند.
حداقل را به ۱ برگردانید و اجرا کنید `azd up`.
**مشکل رایج:** `azd deploy` به‌تنهایی تغییرات زیرساخت مشترکِ نامرتبط را اعمال نمی‌کند. مقدار
را روی صفر `maxReplicas` برای شبیه‌سازی خرابی تنظیم نکنید.
این کار پیکربندی را بررسی می‌کند، نه آزمون بار یا تعداد نمونهٔ آنیِ تضمین‌شده را.

### تمرین ۳: آزمایش مدیریت سرویسِ در دسترس‌نبودنی به‌صورت محلی

**نقطهٔ شروع:** هر دو کانتینر محلی Docker که در بالا اجرا شدند، در حال کارند.
**هدف:** خرابی بک‌اند را از محصولِ ناموجود تشخیص دهید.
فقط کانتینر محصول را متوقف کنید:

```bash
docker stop azd-product
curl -i http://localhost:8080/api/products
docker start azd-product
curl --fail-with-body http://localhost:8080/api/products
```

**معیارهای موفقیت:** در زمان توقف، درگاه پاسخ ۵۰۳ همراه با
`"error":"Product service unavailable"`می‌دهد؛ پس از راه‌اندازی مجدد، فهرست پاسخ ۲۰۰ می‌دهد.
در صورت نیاز، پس از کمی تأخیر برای راه‌اندازی دوباره تلاش کنید.
**مشکل رایج:** توقف درگاه، نوع دیگری از خرابی را آزمایش می‌کند (و هیچ پاسخ HTTPای نمی‌دهد).

## هزینه‌ها و کاستی‌های آماده‌سازی برای محیط عملیاتی

حداقل تعداد نمونهٔ پیش‌فرض باعث می‌شود منابع محاسباتی همچنان فعال بمانند. رجیستری و پایش نیز
هزینه دارند. مجموع ماهانهٔ ثابتی که تأیید شده باشد وجود ندارد $50/؛ هزینهٔ منطقه‌ای CPU،/حافظه،
ساعت‌های نمونه، درخواست‌ها، رجیستری و نگهداری گزارش‌ها را در
[ماشین‌حساب قیمت‌گذاری Azure](https://azure.microsoft.com/pricing/calculator/).
برآورد کنید. منابع آموزشی را سریع حذف کنید.

کارهای لازم برای محیط عملیاتی شامل احراز هویت،/مجوزدهی، هویت‌های مدیریت‌شده با دامنهٔ محدود،
دادهٔ پایدار، اعتبارسنجی ورودی و/پاسخ، تأیید مشاهده‌پذیری،
آزمون بار و/خرابی، CI/CD، هشدارها و رویه‌های بازیابی است. افزودن سرویس سفارش،/صف یا پایگاه داده، کار پیاده‌سازی جداگانه‌ای است، نه تمرینی تکمیل‌شده
یا قابلیتی که از پیش در دسترس باشد.
یا قابلیتی که از پیش در دسترس باشد.

## عیب‌یابی و پاک‌سازی

- **تصویر هنگام تأمین اولیه پیدا نمی‌شود:** تصویر راه‌انداز باید تصویر عمومی باشد؛
  پیش‌فرض‌های پارامتر تصویر اصلی و نگاشت‌های ماژول استقرار را بررسی کنید.
- **محصولات با پاسخ ۵۰۳:** گزارش‌های محصول، بازبینی تصویر و نشانی HTTPS داخلیِ تزریق‌شده را بررسی کنید.
- **مسیر غیرمنتظره با پاسخ ۴۰۴:** API محصول فقط‌خواندنی است؛ مسیر را بررسی کنید، نه یک کنترل‌گر CRUD که وجود ندارد.
- **تله‌متری وجود ندارد:** رشته‌های اتصال زمان اجرا را بدون افشای آن‌ها بررسی کنید و
  برای ورود داده فرصت بدهید. پیش از راه‌اندازی، وجود متغیر محیطیِ رشتهٔ اتصال را تأیید کنید؛
  اجراهای محلی عمداً تله‌متری را غیرفعال نگه می‌دارند.
  راه‌اندازی SDK را پیش از واردکردن چارچوب انجام دهید و فایل قفل ثبت‌شده را نصب کنید
  با `npm ci`؛ نسل‌های ترکیبی API در OpenTelemetry می‌توانند ارائه‌دهندهٔ Node را بی‌سروصدا غیرفعال کنند.
  وجود ردپا در گزارش‌ها به‌تنهایی ابزارسازی درخواست Flask را ثابت نمی‌کند.

از پوشهٔ این نمونه اجرا کنید:

```bash
azd down
```

درخواست‌های تأیید حذف را بررسی کنید و مطمئن شوید گروه منابع اختصاصی حذف شده است.

[قبلی: API Flask](../../../../../examples/container-app/simple-flask-api) · [بعدی: برنامهٔ پایگاه داده](../../../../../examples/database-app) ·
[توسعهٔ هوش مصنوعی](../../../docs/chapter-02-ai-development/README.md) ·
[صفحهٔ اصلی دوره](../../../README.md) · [گزارش مشکل](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->