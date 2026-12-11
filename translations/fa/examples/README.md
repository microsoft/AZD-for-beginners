# نمونه‌ها — منبع انگلیسی و نمونه‌های Azure

این‌ها نمونه‌های آموزشی هستند، نه برنامه‌های تأییدشده برای محیط عملیاتی. پیش از اجرای فرمان‌ها،
پیش‌نیازها، محدودیت‌ها، هزینه‌ها و دستورالعمل‌های پاک‌سازی هر
نمونه را بخوانید. در دسترس بودن و سهمیه‌های Azure را در اشتراک خود بررسی کنید.

- [صفحهٔ اصلی دوره](../README.md)
- [نصب](../docs/chapter-01-foundation/installation.md)
- [عیب‌یابی](../docs/chapter-07-troubleshooting/common-issues.md)

## آنچه واقعاً به‌صورت محلی وجود دارد

در اینجا **چهار نمونهٔ برنامه** و **یک چارچوب زیرساختی**:

| نمونه | پیاده‌سازی محلی | محور آموزشی | سطح |
|---|---|---|---|
| [API سادهٔ Flask](../../../examples/container-app/simple-flask-api) | API از نوع CRUD در Flask، Dockerfile، Bicep، `azure.yaml` | استقرار کانتینر، پروب‌ها، گزارش‌ها | مبتدی |
| [ریزخدمات دوتایی](../../../examples/container-app/microservices) | درگاه Node.js و سرویس محصول فقط‌خواندنی Python، Dockerfileها، Bicep، `azure.yaml` | ارتباط HTTPS داخلی، مقیاس‌دهی مستقل | متوسط |
| [برنامهٔ پایگاه داده](../../../examples/database-app) | API خواندن Flask، ‏Azure SQL، ‏App Service، ‏Bicep، `azure.yaml` | اتصال SQL، مقداردهی اولیه، گزارش‌ها | متوسط |
| [گفت‌وگوی Azure OpenAI](../../../examples/azure-openai-chat) | CLI محلی Python، ‏Bicep برای Azure OpenAI و Key Vault، فقط زیرساخت `azure.yaml` | تأمین مدل، تاریخچهٔ گفت‌وگو، برآورد توکن | متوسط |
| [زیرساخت خرده‌فروشی](../../../examples/retail-multiagent-arm-template) | قالب ARM، پارامترها، اسکریپت استقرار Bash؛ **فقط کانتینرهای hello-world** | زیرساخت یک برنامهٔ چندعاملی در آینده | پیشرفته |

سناریوی [خرده‌فروشی](retail-scenario.md) یک **طرح معماری**, است، نه یک
پیاده‌سازی کامل چندعاملی. هیچ کدی برای عامل خرده‌فروشی، رابط گفت‌وگو، API مسیریاب،
خط لولهٔ دادهٔ جست‌وجو، CLI ارزیابی، تغییر مسیر خودکار در زمان خرابی یا سخت‌سازی
برای محیط عملیاتی ارائه نشده است. این موارد باید جداگانه طراحی، ساخته و آزمایش شوند.

نمای کلی [ریزخدمات](microservices/README.md) به نمونهٔ قابل‌اجرا اشاره می‌کند؛
این نمونه یک پوشهٔ استقرار دیگر نیست.

## مسیر آموزشی پیشنهادی

1. API مربوط به Flask را مستقر کنید و بررسی کنید که `/health` و عملیات CRUD درست کار می‌کنند.
2. برنامهٔ پایگاه داده را مستقر کنید و پنج محصول ازپیش‌ثبت‌شدهٔ آن را بررسی کنید.
3. نمونهٔ دوتایی را مستقر کنید و درخواست‌های درگاه به محصول را بررسی کنید.
4. منابع گفت‌وگو را فراهم کنید و CLI تعاملی را **به‌صورت محلی**.
5. پس از تکمیل نمونه‌های عملی، طرح خرده‌فروشی را بررسی کنید.

برای هر نمونهٔ برنامه، با احتساب پیش‌نیازها و بررسی، حدود ۳۰ تا ۶۰ دقیقه در نظر بگیرید.
پیاده‌سازی خرده‌فروشی پروژه‌ای توسعه‌ای جداگانه است، نه یک کارگاه
۳۰دقیقه‌ای. خواندن معماری آن حدود ۲ تا ۳ ساعت زمان می‌برد؛ پیاده‌سازی
و آماده‌سازی برای محیط عملیاتی ممکن است به‌مراتب بیشتر از
۸۰ تا ۱۲۰ ساعت توسعهٔ تقریبی ذکرشده در راهنما طول بکشد.

## شروع سریع

برای نخستین نمونهٔ کانتینری، از ریشهٔ مخزن اجرا کنید:

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

نتیجهٔ مورد انتظار: HTTP 200 و JSON حاوی `"status": "healthy"`.
برای ساخت محلی کانتینر، Docker باید در حال اجرا باشد.

برای گفت‌وگو، از [راهنمای chat](azure-openai-chat/README.md)پیروی کنید: از
`azd provision`استفاده کنید، کلید API را از Key Vault در پوستهٔ فعلی بارگذاری کنید،
`src/requirements.txt`و اجرا کنید. `python src/chat.py`هیچ سرویس گفت‌وگوی میزبانی‌شده‌ای وجود ندارد.

برای خرده‌فروشی، از [راهنمای ARM](retail-multiagent-arm-template/README.md).
استفاده کنید. این راهنما هیچ `azure.yaml` ندارد و **نیز** با استفاده از آن مستقر یا حذف نمی‌شود. `azd up`/`azd down`.

## هزینه‌ها و محدودیت‌ها

- همهٔ استقرارها منابع Azure مشمول هزینه ایجاد می‌کنند. مقیاس‌دهی تا صفر فقط برای
  محاسبات برنامه کاربرد دارد؛ هزینهٔ رجیستری، پایگاه داده، فضای ذخیره‌سازی، جست‌وجو یا گزارش‌ها را حذف نمی‌کند.
- قیمت دقیق به منطقه، ارز، ترافیک، SKU/مدل و مدت نگهداری بستگی دارد.
  پیش از استقرار، از [محاسبه‌گر قیمت Azure](https://azure.microsoft.com/pricing/calculator/)
  استفاده کنید و در Azure Cost Management بودجه‌ای تنظیم کنید.
- داده‌های CRUD در Flask در حافظه نگهداری می‌شوند و به‌طور پیش‌فرض به یک worker و حداکثر یک replica
  محدود هستند. با راه‌اندازی مجدد یا مقیاس‌دهی تا صفر از بین می‌روند. این ذخیره‌سازی پایدار نیست.
- ریزخدمت محصول فقط endpointهای GET را در اختیار می‌گذارد. سرویس سفارش، سرویس کاربر، پایگاه داده، Service Bus، ‏C
  ، یا پیاده‌سازی#Go در این نمونه گنجانده نشده است.
- منابع Application Insights به‌طور خودکار همهٔ برنامه‌ها را ابزارگذاری نمی‌کنند.
  برای دانستن داده‌های تله‌متری واقعاً تولیدشده، به راهنمای هر نمونه مراجعه کنید.
- این نمونه‌ها احراز هویت برنامه را پیاده‌سازی نمی‌کنند. پیش از استفاده در محیط عملیاتی، هویت، مجوزدهی،
  ذخیره‌سازی پایدار، کنترل‌های شبکه، آزمون‌ها و رویه‌های عملیاتی را اضافه کنید.

## نمونه‌های بیرونی Azure — جداگانه کلون کنید

این پیوندها به مخزن‌های جداگانه ارجاع می‌دهند، **نه به نمونه‌های محلی**.
دستورالعمل‌های راه‌اندازی، پیاده‌سازی، وابستگی‌ها و هزینه‌ها بر عهدهٔ نگه‌دارندگان آن مخزن‌هاست.

| نمونه | محور |
|---|---|
| [فهرست کارهای Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) | برنامهٔ Node.js با پایگاه داده |
| [C# + فهرست کارهای SQL](https://github.com/Azure-Samples/todo-csharp-sql) | C# و Azure SQL |
| [Static Web Apps + Functions](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) | رابط کاربری ایستا با C# Functions و SQL |
| [Functions در Python + MongoDB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) | برنامهٔ بدون‌سرور Python |
| [API فروشگاه در Container Apps](https://github.com/Azure-Samples/container-apps-store-api-microservice) | بک‌اند فروشگاه کانتینری |
| [شروع سریع گفت‌وگوی هوش مصنوعی](https://github.com/Azure-Samples/get-started-with-ai-chat) | برنامهٔ گفت‌وگوی هوش مصنوعی |
| [شروع سریع عامل‌های هوش مصنوعی](https://github.com/Azure-Samples/get-started-with-ai-agents) | برنامهٔ عامل |
| [نمایش Search + OpenAI](https://github.com/Azure-Samples/azure-search-openai-demo) | RAG با جست‌وجو و ارجاع‌ها |
| [Contoso Chat](https://github.com/Azure-Samples/contoso-chat) | نمونهٔ هوش مصنوعی مکالمه‌ای |
| [Java در Container Apps](https://github.com/Azure-Samples/java-on-aca) | ریزخدمات Java |

پروژه‌های بیشتری را در [گالری قالب AZD](https://azure.github.io/awesome-azd/).
بدون بررسی README فعلی آن، فرض نکنید که یک پروژهٔ بیرونی از `azd` پشتیبانی می‌کند.

## ساختار مخزن

```text
examples/
├── azure-openai-chat/               # Local CLI + model infrastructure
├── container-app/
│   ├── simple-flask-api/            # Single Flask API
│   └── microservices/               # Gateway + read-only product service
├── database-app/                    # Flask + Azure SQL on App Service
├── microservices/README.md          # Navigation to the canonical example
├── retail-multiagent-arm-template/  # Infrastructure scaffold only
└── retail-scenario.md               # Architecture blueprint
```

در این نمایه هیچ `configurations/`, `scripts/`یا پوشهٔ آزمونی وعده‌داده‌شده‌ای وجود ندارد؛
فایل‌های واقعی و ایده‌های افزونه‌ای اختیاری در راهنمای هر مورد مشخص شده‌اند.

## پاک‌سازی

برای چهار نمونهٔ AZD، این فرمان را اجرا کنید **از پوشهٔ نمونهٔ انتخاب‌شده**:

```bash
azd down
```

درخواست حذف را بررسی کنید. برای خرده‌فروشی، فقط گروه منابع اختصاصی‌ای را که
ایجاد کرده‌اید، با دستورالعمل‌های راهنمای ARM آن حذف کنید. پس از پاک‌سازی، Azure Cost Management را بررسی کنید؛
ممکن است اطلاعات صورت‌حساب با تأخیر ثبت شوند.

## مشارکت

برای هر نمونهٔ برنامه، کد منبع، زیرساخت، پیکربندی استقرار، مراحل راه‌اندازی و
راستی‌آزماییِ قابل‌اجرا، محدودیت‌ها و دستورالعمل‌های پاک‌سازی را ارائه کنید.
مواردی را که صرفاً معماری هستند و قطعه‌کدهای ناتمام را صریحاً مشخص کنید.
بدون آزمون‌های استقرار، عملکردی و عملیاتی، ادعای آمادگی برای محیط عملیاتی نکنید.

[پرسش‌های متداول](../resources/faq.md) · [راهنمای آموزشی](../resources/study-guide.md) ·
[گزارش مشکل](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->