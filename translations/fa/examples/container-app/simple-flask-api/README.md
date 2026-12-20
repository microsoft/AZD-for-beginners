# API ساده Flask — Azure Container Apps

**سطح:** مبتدی · **زمان:** ۳۰ تا ۴۵ دقیقه با احتساب راه‌اندازی

یک API CRUD با Flask و Python را با Azure Developer CLI مستقر کنید (azd). کد منبع، Dockerfile،
Bicep و پارامترهای استقرار نیز گنجانده شده‌اند. این یک نمونهٔ **آموزشی**, است، نه
یک API آمادهٔ تولید.

## آنچه یاد می‌گیرید

- ساخت و انتشار یک کانتینر با azd.
- پیکربندی ingress و probeهای/liveness و readiness.
- بررسی پاسخ‌های CRUD و مشاهدهٔ گزارش‌های برنامه.
- درک این‌که چرا داده‌های درون‌حافظه‌ای برای برنامه‌های بادوام مناسب نیستند.

```mermaid
flowchart LR
    Client -->|HTTPS| API[Flask API — Container App]
    API --> Memory[Process-local item dictionary]
    API -->|stdout| Logs[Container Apps / Log Analytics]
```

**مهم:** موارد در یک فرایند نگهداری می‌شوند. مقدار پیش‌فرض **یک worker برای Gunicorn است،
۰ تا ۱ replica**, تا عمداً از ناسازگاری داده‌ها میان workerها و/replicaها جلوگیری شود.
موارد با راه‌اندازی مجدد، تغییر revision یا مقیاس‌گذاری تا صفر از بین می‌روند. افزایش تعداد replicaها
به فضای ذخیره‌سازی پایدار مشترک نیاز دارد. API احراز هویت یا مجوزدهی ندارد.

## پیش‌نیازها

- [نسخهٔ پایدار فعلی azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
  (نسخهٔ تأییدشده هنگام بازبینی، ۲۰۲۶-۱۲-۱۰: 1.40.1).
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) برای تأیید.
- Docker با daemon در حال اجرا؛ برای ساخت پیش‌فرض تصویر محلی لازم است.
- اشتراک Azure، مجوزهای ایجاد منابع و تخصیص نقش، و سهمیهٔ منطقه‌ای Container Apps.
- Bash برای فرمان‌های زیر (یا PowerShell معادل آن).
- Python 3.15 برای توسعهٔ محلی اختیاری.

```bash
azd version
az version
docker info
azd auth login
az login
```

ابزارهای CLI نشست‌های ورود جداگانه دارند. در هر دو از یک اشتراک استفاده کنید.

## شروع سریع

از ریشهٔ مخزن:

```bash
cd examples/container-app/simple-flask-api
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
RG_NAME=$(azd env get-value AZURE_RESOURCE_GROUP)
API_NAME=$(azd env get-value API_NAME)
curl --fail-with-body "${API_URL}/health"
```

مورد انتظار: HTTP 200 و JSON شامل `"status":"healthy"`,
`"service":"simple-flask-api"`، و یک مهر زمانی UTC جاری.
تأمین منابع و ساخت تصویر معمولاً چند دقیقه طول می‌کشد؛ زمان‌ها متغیرند.

تأمین اولیه از یک تصویر عمومی hello-world استفاده می‌کند که روی درگاه ۸۰ گوش می‌دهد.
`azure.yaml` انتخاب می‌کند `infra/app/api.bicep` و فایل پارامتر متناظر آن را برای
استقرار سرویس به کار می‌برد؛ این کار تصویر، ingress و probeها را به درگاه ۸۰۰۰ تغییر می‌دهد.
این پارامترهای استقرار را حذف نکنید.

برای یکپارچه‌سازی، ورودی‌های اصلی Bicep همچنان `environmentName`, `location`,
و اختیاری `apiImage`. `main.parameters.json` آن‌ها را به `AZURE_ENV_NAME`,
`AZURE_LOCATION`و `SERVICE_API_IMAGE_NAME` (با روش جایگزین راه‌اندازی).
استقرار سرویس از خروجی‌های اصلی استفاده می‌کند `AZURE_CONTAINER_ENVIRONMENT_ID`,
`AZURE_CONTAINER_REGISTRY_NAME`و `AZURE_CONTAINER_REGISTRY_ENDPOINT`.
برای تأیید از `API_NAME`, `API_ENDPOINT`و `AZURE_RESOURCE_GROUP` استفاده کنید.
هیچ اعتبارنامه یا پارامتر تأمین منابع تازه‌ای از کاربر دریافت نمی‌شود.

## تأیید CRUD

فرمان‌های زیر را به‌ترتیب اجرا کنید، در حالی که همان replica فعال باقی بماند:

```bash
# Create: HTTP 201; note the returned id (1 for a fresh process).
curl -i -X POST "${API_URL}/api/items" \
  -H "Content-Type: application/json" \
  -d '{"name":"Test Item","description":"My first item"}'

# Read list: HTTP 200, total 1 in a fresh process.
curl --fail-with-body "${API_URL}/api/items"

# Replace 1 if your create response returned another id.
curl --fail-with-body "${API_URL}/api/items/1"
curl -i -X PUT "${API_URL}/api/items/1" \
  -H "Content-Type: application/json" -d '{"name":"Updated Item"}'
curl -i -X DELETE "${API_URL}/api/items/1"
curl -i "${API_URL}/api/items/1"
```

موفقیت: POST با کد 201، خواندن‌ها با کد/PUT با کد 200، DELETE با کد 204 و بدون بدنه، سپس مورد گمشده با کد 404.
JSON نامعتبر،/غیرشیء، یک/نام غیررشته‌ای یا توضیح غیررشته‌ای
با کد 400 پاسخ داده می‌شود. درخواست‌های نامعتبر موردی ایجاد یا تغییر نمی‌دهند.
اگر موردی بین درخواست‌ها ناپدید شد، وجود راه‌اندازی مجدد یا مقیاس‌گذاری تا صفر را بررسی کنید؛
این محدودیت عمدیِ داده‌های درون‌حافظه‌ای است، نه ماندگاری.

| نقطهٔ پایانی | روش‌ها |
|---|---|
| `/` | GET — اطلاعات سرویس |
| `/health` | GET — زنده‌بودن/آمادگی |
| `/api/items` | GET، POST |
| `/api/items/{id}` | GET، PUT، DELETE |

## گزارش‌ها و پیکربندی

```bash
az containerapp logs show --name "$API_NAME" --resource-group "$RG_NAME" --follow
```

مورد انتظار: راه‌اندازی Gunicorn، گزارش‌های دسترسی به درخواست‌ها و پیام‌های برنامه.
`azd monitor --logs` نمایی را در پورتال باز می‌کند؛ گزارش‌ها را در ترمینال به‌صورت زنده نمایش نمی‌دهد.
Application Insights تأمین شده است، اما **این کد Flask آن را ابزارگذاری نکرده است**;
برای گزارش‌های stdout از Container Apps/و Log Analytics استفاده کنید.

برای ویرایش `infra/app/api.bicep` CPU/، حافظه، محدودیت replicaها یا قواعد مقیاس‌گذاری، سپس
اجرا کنید `azd up`. پیش‌فرض‌ها ۰٫۵ vCPU، یک GiB، حداقل ۰ / حداکثر یک replica و آستانهٔ
HTTP برابر با ۵۰ درخواست هم‌زمان هستند. مقیاس‌گذاری تا صفر می‌تواند تأخیر راه‌اندازی سرد ایجاد کند.

گذرواژه‌های مدیر رجیستری غیرفعال هستند. برنامه با استفاده از
هویت مدیریت‌شدهٔ خود و یک تخصیص محدود به رجیستری، تصاویر خصوصی را دریافت می‌کند. هویت `AcrPull` و تخصیص نقش را
هنگام اقتباس از این نمونه، همراه ماژول برنامه نگه دارید.
نام محیط‌ها حداکثر ۲۵ نویسه دارند تا نام تولیدشدهٔ برنامه با محدودیت
۳۲ نویسه‌ای Container Apps مطابقت داشته باشد.

مقادیر دلخواه `azd env set MAX_REPLICAS`, `API_KEY`, `LOG_LEVEL`یا
`SCALE_TO_ZERO_TIMEOUT` به این الگو یا برنامه **متصل نیستند.**.
تنظیم یک مقدار، آن را به‌طور خودکار به متغیر محیطی زمان اجرا تبدیل نمی‌کند.
تصویر صراحتاً به درگاه ۸۰۰۰ متصل می‌شود؛ اگر درگاه را تغییر می‌دهید، Dockerfile، ingress در Bicep و probeها را
با هم به‌روزرسانی کنید.

## فایل‌ها

```text
azure.yaml
infra/main.bicep
infra/main.parameters.json
infra/app/container-apps.bicep       # Environment, registry, monitoring
infra/app/api.bicep                  # App, ingress, probes, scale settings
infra/app/api.parameters.json        # Image and resource values for azd deploy
src/app.py
src/Dockerfile
src/requirements.txt
```

## توسعهٔ محلی

از پوشهٔ این نمونه:

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/requirements.txt
python -m unittest discover -s src -p 'test_app.py' -v
python src/app.py
```

در ترمینال دیگری، `http://localhost:8000/health` و نقاط پایانی CRUD را آزمایش کنید.
یا تصویر واقعی را بسازید و اجرا کنید:

```bash
docker build -t flask-api:local ./src
docker run --rm -p 8000:8000 flask-api:local
```

نتیجهٔ مورد انتظار آزمون‌های منبع: پنج آزمون قبول می‌شوند. آن‌ها CRUD، JSON نامعتبر،
ورودی نامعتبر بدون تغییر داده، سلامت و مسیرهای ناموجود را پوشش می‌دهند. تصویر با کاربر
غیرریشه و یک worker برای Gunicorn اجرا می‌شود؛ بدون جایگزین کردن
دیکشنری محلی فرایند، تعداد workerها را افزایش ندهید. به [راهنمای نسخه‌ها و آزمون HTTP](../README.md#versions-and-local-regression-checks)
برای نسخه‌های تثبیت‌شده، منابع رسمی، پیکربندی آینه و آزمون‌های کانتینر واقعی مراجعه کنید.

برای تغییرات صرفاً کدی پس از نخستین استقرار، اجرا کنید `azd deploy api`.
برای تغییرات Bicep، اجرا کنید `azd up` تا منابع دوباره تأمین و مستقر شوند.

## تمرین‌های عملی

### ۱. اعتبارسنجی رد ورودی

**نقطهٔ شروع:** API مستقرشده، `API_URL` در بالا.
**هدف:** بررسی کنید که API شکل‌های نامعتبر JSON و نام‌های حذف‌شده را رد می‌کند.

```bash
curl -i -X POST "${API_URL}/api/items" \
  -H "Content-Type: application/json" -d '[]'
curl -i -X POST "${API_URL}/api/items" \
  -H "Content-Type: application/json" -d '{"name":""}'
```

**معیارهای موفقیت / راه‌حل:** هر دو با خطای JSON و کد 400 پاسخ دهند، نه 500.
**مشکل رایج:** حذف سرآیند نوع محتوای JSON.

### ۲. افزودن یک نقطهٔ پایانی نسخهٔ فقط‌خواندنی

**نقطهٔ شروع:** `src/app.py`. **هدف:** گسترش API و استقرار دوبارهٔ آن.
این را پیش از بلوک `if __name__ == '__main__':` اضافه کنید:

```python
@app.route('/version', methods=['GET'])
def version():
    return jsonify({'version': '1.0.0'})
```

اجرا کنید `azd deploy api`، سپس `curl --fail-with-body "${API_URL}/version"`.
**معیارهای موفقیت:** HTTP 200 و `{"version":"1.0.0"}`.
**مشکل رایج:** قرار دادن مسیر پس از فراخوانی مسدودکنندهٔ `app.run()` هنگام
آزمایش با `python src/app.py`.

### سنجش دانش

چرا یک worker برای دادهٔ بادوام کافی نیست؟ چون حتی یک فرایند هم هنگام راه‌اندازی مجدد
دیکشنری خود را از دست می‌دهد. نسخهٔ تولیدی به فضای ذخیره‌سازی پایدار و مشترک،
احراز هویت، مجوزدهی، مهاجرت‌ها، آزمون‌ها و پایش عملیاتی نیاز دارد.

## هزینه‌ها و عیب‌یابی

این تضمینی نیست که استقرار $با هزینهٔ صفر باشد: رجیستری Basic و فضای ذخیره‌سازی گزارش‌ها/و دریافت دادهٔ گزارش
حتی وقتی هزینهٔ محاسبات برنامه صفر است، ممکن است هزینه داشته باشند. از
[ماشین‌حساب قیمت‌گذاری](https://azure.microsoft.com/pricing/calculator/) برای منطقهٔ خود استفاده کنید.

- **شکست ساخت Docker:** بررسی کنید `docker info`، دسترسی شبکه و وابستگی‌ها درست باشند.
- **برنامهٔ ناسالم:** گزارش‌های کنسول و/سیستم را بررسی و اطمینان حاصل کنید که درگاه تصویر، ingress،
  و probeها با هم سازگارند. نباید یک جای‌نگهدار را روی درگاه Flask بررسی کرد.
- **403/مجوزها:** اشتراک و مجوزهای ایجاد منابع را بررسی کنید.
- **موارد ناپدید می‌شوند:** وضعیت درون‌حافظه‌ای هنگام راه‌اندازی مجدد و/مقیاس‌گذاری تا صفر بازنشانی می‌شود؛ برای رفتار پایدار، پایگاه داده اضافه کنید
  .

## پاک‌سازی و گام‌های بعدی

```bash
azd down
```

درخواست حذف را بررسی و تأیید کنید که گروه منابع اختصاصی حذف شده است.
پاک‌سازی مخرب را روی گروه منابعی که داده‌های نامرتبط دارد اجرا نکنید.

[بعدی: برنامهٔ پایگاه داده](../../../../../examples/database-app) · [ریزخدمات](../../../../../examples/container-app/microservices) ·
[مرور کلی Container](../README.md) · [صفحهٔ اصلی دوره](../../../README.md) ·
[گزارش مشکل](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->