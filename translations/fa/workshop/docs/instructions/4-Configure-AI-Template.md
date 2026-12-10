# ۴. پیکربندی یک قالب

> [!TIP]
> **در پایان این ماژول، می‌توانید:**

    - [ ] Explain the purpose and structure of `azure.yaml`
    - [ ] Distinguish application services, infrastructure parameters, and lifecycle hooks
    - [ ] Configure the selected environment using inputs supported by the template
    - [ ] **Lab 4:** Review a configuration change before provisioning it

---

## ۱. با قالب واقعی شروع کنید

فایل [`azure.yaml` را در Get Started with AI Agents](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/azure.yaml) در مخزن مقداردهی‌اولیه‌شده‌تان باز کنید. قالب بالادستی ممکن است مستقل از این کارگاه تغییر کند. موارد زیر **گزیده‌ای** است که در ۴ نوامبر ۲۰۲۶ بررسی شده است؛ جایگزین فایل کامل نیست:

```yaml
# yaml-language-server: $schema=https://raw.githubusercontent.com/Azure/azure-dev/main/schemas/v1.0/azure.yaml.json
name: azd-get-started-with-ai-agents
metadata:
  template: azd-get-started-with-ai-agents@2.5.0
requiredVersions:
  azd: ">=1.14.0"
services:
  api_and_frontend:
    project: ./src
    language: py
    host: containerapp
    docker:
      image: api_and_frontend
      remoteBuild: true
```

- `name` پروژه AZD را مشخص می‌کند؛ `metadata.template` نسخهٔ قالب را ثبت می‌کند.
- `requiredVersions.azd` حداقل نسخهٔ قالب است، نه توصیه‌ای برای استفاده از یک CLI قدیمی. از نسخهٔ پشتیبانی‌شده و به‌روز AZD استفاده کنید.
- `services` اهداف استقرار برنامه را تعریف می‌کند. این قالب، API پایتون و فرانت‌اند خود را به‌صورت یک سرویس Container Apps مستقر می‌کند.
- `project` نسبت به `azure.yaml`.
- `remoteBuild` ساخت کانتینر از راه دور را درخواست می‌کند. هویت شما همچنان باید مجوزهای لازم Azure را داشته باشد.

فایل‌های Bicep قالب در مسیر `infra/`، نه فقط `services` فهرست، منابعی مانند Microsoft Foundry، استقرارهای مدل، فضای ذخیره‌سازی و AI Search اختیاری را تعریف می‌کنند.

## ۲. درک هوک‌های چرخهٔ عمر

بخش `hooks` و اسکریپت‌های ارجاع‌شده در آن را پیش از اجرای قالب بررسی کنید. نسخهٔ بررسی‌شده شامل موارد زیر است:

| هوک | کاربرد | رفتار مهم |
|------|---------|--------------------|
| `preup` | ورودی‌های محیط قالب را پیش از گردش‌کار `up` اعتبارسنجی کنید | اسکریپت‌های پوستهٔ مخصوص هر پلتفرم می‌توانند در صورت بروز خطا، گردش‌کار را متوقف کنند |
| `postdeploy` | پس از استقرار برنامه، تنظیمات ویژهٔ قالب را اجرا کنید | بررسی کنید `continueOnError` و خروجی اسکریپت را ببینید؛ استقرار موفق به‌تنهایی ثابت نمی‌کند که همهٔ کارهای راه‌اندازی با موفقیت انجام شده‌اند |

این نسخه شامل هوک قدیمی **نیست** که در مطالب پیشین کارگاه `postprovision` / `write_env` نشان داده شده است. ارجاع‌های هوک به اسکریپت‌هایی را که دیگر وجود ندارند کپی نکنید.

کلیدهای هوک رویدادهای چرخهٔ عمر را انتخاب می‌کنند؛ `posix` و `windows` پیاده‌سازی‌های مخصوص هر پلتفرم را انتخاب می‌کنند. `shell`, `run`, `interactive`، و `continueOnError` اجرا را کنترل می‌کنند. این‌ها اسکریپت‌های اجرایی هستند که با مجوزهای شما اجرا می‌شوند؛ بنابراین همان‌طور که کد برنامه را بررسی می‌کنید، آن‌ها را هم بررسی کنید.

برای چرخهٔ کامل، به [مستندات هوک‌های AZD](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility) مراجعه کنید.

## ۳. ردیابی ورودی‌های محیط تا زیرساخت

این فرمان‌ها را از مخزن نمونهٔ مقداردهی‌اولیه‌شده اجرا کنید:

```bash
azd env list
azd env get-value AZURE_ENV_NAME
azd env get-value AZURE_LOCATION
```

بررسی کنید `infra/main.parameters.json` تا ببینید قالب واقعاً از کدام متغیرهای محیطی استفاده می‌کند. تنظیم یک نام دلخواه با `azd env set` به‌طور خودکار منبع Azure را تغییر نمی‌دهد.

مقادیر پیش‌فرض بررسی‌شده عبارت‌اند از:

| ورودی | مقدار پیش‌فرض / کاربرد |
|-------|-------------------|
| `AZURE_AI_AGENT_MODEL_NAME` | `gpt-5-mini` |
| `AZURE_AI_AGENT_MODEL_VERSION` | `2025-08-07` |
| `AZURE_AI_AGENT_DEPLOYMENT_SKU` | `GlobalStandard` |
| `AZURE_AI_AGENT_DEPLOYMENT_CAPACITY` | `80`؛ واحدهای سهمیه به مدل و نوع استقرار بستگی دارند |
| `AZURE_AI_EMBED_MODEL_NAME` | `text-embedding-3-small` |
| `AZURE_AI_EMBED_DIMENSIONS` | `1536` |
| `USE_APPLICATION_INSIGHTS` | `true` |
| `USE_AZURE_AI_SEARCH_SERVICE` | `false` |
| `ENABLE_AZURE_MONITOR_TRACING` | `false` |
| `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` | `false`؛ غیرفعال بگذارید، مگر آنکه نحوهٔ پردازش داده‌ها بررسی شده باشد |

این‌ها ورودی‌های مختص نمونه هستند، نه تنظیمات سراسری AZD. پیش از انتخاب مدل، SKU، ظرفیت یا مکان، [مستندات پشتیبانی مدل و منطقه](https://learn.microsoft.com/azure/ai-services/agents/concepts/model-region-support) و سهمیهٔ اشتراک‌تان را بررسی کنید. هر واحد ظرفیت را معادل ۱۰۰۰ توکن در دقیقه در نظر نگیرید.

برای انتخاب مدل گفت‌وگوی دیگری، موارد سازگارِ **نام، نسخه، قالب، SKU و ظرفیت**, آن را با هم و طبق [راهنمای سفارشی‌سازی نمونه](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deploy_customization.md)به‌روزرسانی کنید. تغییر نام به‌تنهایی می‌تواند نسخه یا نوع استقراری ناسازگار باقی بگذارد.

## ۴. آزمایشگاه: فعال‌سازی جست‌وجو و ردیابی اختیاری

> [!WARNING]
> **این تنظیمات ممکن است منابع دارای هزینه ایجاد کنند**

    Check the planned resources and current Azure prices first. Provisioning preview is not a cost estimator. Enabling search does not create your custom document index or ingest a product catalog automatically.

```bash
azd env set USE_AZURE_AI_SEARCH_SERVICE true
azd env set USE_APPLICATION_INSIGHTS true
azd env set ENABLE_AZURE_MONITOR_TRACING true

# Inspect the infrastructure changes and any configured preview hooks
azd provision --preview

# Apply the resource changes and deploy the application
azd up
```

تغییرات زیرساختی به تأمین منابع نیاز دارند؛ اجرای `azd deploy` به‌تنهایی فقط سرویس‌های برنامه را مستقر می‌کند. برای نمایه‌سازی جست‌وجو و گزینه‌های بازیابی پشتیبانی‌شده، از [راهنمای AI Search](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/ai_search.md)پیروی کنید. برای پایش، از [راهنمای مشاهده‌پذیری](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md).

پیروی کنید. ضبط محتوای اعلان/و پاسخ را روی داده‌های واقعی مشتری فعال نکنید، مگر آنکه رضایت لازم، کنترل‌های دسترسی، سیاست نگهداری و حذف اطلاعات شناسایی‌کننده فراهم شده باشند.

## ۵. منابع موجود و CI/CD

برای استفادهٔ مجدد از یک پروژهٔ Foundry، از [دستورالعمل‌های منابع موجودِ نمونه](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deploy_customization.md#use-existing-resources)پیروی کنید. تنظیم `AZURE_EXISTING_AIPROJECT_RESOURCE_ID` مسیر استقرار را تغییر می‌دهد؛ در این حالت، قالب Application Insights یا AI Search را برای شما ایجاد نمی‌کند. وابستگی‌ها، تخصیص نقش‌ها و استقرارهای مدل را صریحاً بررسی کنید.

بخش `pipeline.variables` مقادیر ارسالی به خط لولهٔ تولیدشده را کنترل می‌کند؛ محل نگهداری اسرار نیست و منابع Azure ایجاد نمی‌کند. در برنامه، استفاده از هویت مدیریت‌شده و در CI/CD استفاده از OIDC را ترجیح دهید. فایل‌های محیط AZD متن ساده هستند و نباید ثبت شوند.

AZD از واردکردن یک فایل dotenv معتبر و آماده‌شده به‌صورت محلی پشتیبانی می‌کند:

```bash
azd env set --file .env
```

آن فایل را پیش از واردکردن بررسی کنید و فایل‌های محیطی حاوی اسرار را در ترمینال‌های اشتراکی یا گزارش‌های CI نمایش ندهید.

## ۶. میزان درک خود را بسنجید

- کدام `azure.yaml` سرویس برنامه را مستقر می‌کند؟
- هر مقداری که تغییر دادید، توسط کدام پارامتر زیرساخت مصرف می‌شود؟
- کدام تغییرات به‌جای استقرار صرف، به تأمین منابع نیاز دارند؟
- آیا منطقه و اشتراک انتخاب‌شده از مدل و سهمیه پشتیبانی می‌کنند؟
- آیا همهٔ هوک‌های راه‌اندازی با موفقیت اجرا شدند و می‌توانید عملکرد برنامهٔ مستقرشده را بررسی کنید؟

به بخش [سفارشی‌سازی یک قالب](5-Customize-AI-Template.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->