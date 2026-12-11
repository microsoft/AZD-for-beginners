# ۷. جمع‌بندی و گام‌های بعدی

> [!TIP]
> **پیام‌های اصلی و مهم**

    - [ ] AZD templates accelerate AI application development from days to hours
    - [ ] The Discovery → Deployment → Customization methodology provides a structured learning path
    - [ ] GitHub Copilot with MCP servers enables natural language exploration of complex codebases
    - [ ] Microsoft Foundry provides built-in observability, evaluation, and security testing

---

## ۱. دستاوردهای شما

تبریک! در این کارگاه، شما با موفقیت:

| ماژول | دستاورد |
|:---|:---|
| **ماژول ۱** | با Azure Developer CLI آشنا شدید و یک قالب هوش مصنوعی انتخاب کردید |
| **ماژول ۲** | یک راهکار کامل عامل‌های هوش مصنوعی را مستقر و اعتبارسنجی کردید |
| **ماژول ۳** | قالب را تجزیه کردید تا معماری آن را درک کنید |
| **ماژول ۴** | پیکربندی `azure.yaml` و هوک‌های چرخهٔ عمر را بررسی کردید |
| **ماژول ۵** | قالب را برای سناریوی خودتان سفارشی کردید |
| **ماژول ۶** | زیرساخت را با خیال آسوده از کار انداختید و منابع را مدیریت کردید |

---

## ۲. مفاهیم کلیدی که آموختید

### رابط خط فرمان توسعه‌دهندهٔ Azure (azd)
- `azd init` - مقداردهی اولیهٔ پروژه‌ها با استفاده از قالب‌ها
- `azd up` - فراهم‌سازی و استقرار با یک فرمان
- `azd env` - مدیریت متغیرهای محیطی
- `azd down` - پاک‌سازی ایمن منابع

### ساختار قالب AZD
- `azure.yaml` - پیکربندی و هوک‌های استقرار
- `infra/` - زیرساخت به‌عنوان کد با Bicep
- `src/` - کد منبع برنامه
- `scripts/` - اسکریپت‌های خودکارسازی و راه‌اندازی

### قابلیت‌های Microsoft Foundry
- سرویس عامل هوش مصنوعی برای دستیارهای هوشمند
- جست‌وجوی فایل و Azure AI Search برای بازیابی دانش
- ردیابی، پایش و ارزیابی داخلی
- تیم قرمز برای اعتبارسنجی ایمنی هوش مصنوعی

---

## ۳. مسیر یادگیری‌تان را ادامه دهید

### گام‌های بعدی پیشنهادی

| مسیر | منبع | زمان |
|:---|:---|:---|
| **تکمیل دوره** | [برنامهٔ درسی AZD برای مبتدیان](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) | با سرعت دلخواه |
| **آزمایش قالبی دیگر** | [قالب‌های Microsoft Foundry](https://ai.azure.com/templates) | ۱ تا ۲ ساعت |
| **بررسی عمیق‌تر** | [مستندات Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/) | مستمر |
| **انجمن** | [Discord آزور](https://aka.ms/foundry/discord) | همین امروز بپیوندید! |

### قالب‌های پیشنهادی برای آزمایش بعدی

1. **[شروع به کار با گفت‌وگوی هوش مصنوعی](https://github.com/Azure-Samples/get-started-with-ai-chat)** - گفت‌وگوی پایه با داده‌های شما
2. **[دموی Azure Search OpenAI](https://github.com/Azure-Samples/azure-search-openai-demo)** - الگوهای پیشرفتهٔ RAG
3. **[گفت‌وگوی Contoso](https://github.com/Azure-Samples/contoso-chat)** - سناریوهای خرده‌فروشی سازمانی

---

## ۴. چالش کارگاه

آماده‌اید مهارت‌هایتان را بیازمایید؟ این چالش‌ها را امتحان کنید:

| چالش | توضیحات | دشواری |
|:---|:---|:---|
| **۱. سناریوی چندعاملی** | برای صنعتی دیگر (مثلاً بهداشت و درمان یا امور مالی) مستقر و سفارشی‌سازی کنید | ⭐⭐ |
| **۲. پایگاه دانش سفارشی** | فایل‌های دادهٔ خودتان را اضافه کنید و یک نمایهٔ جست‌وجوی سفارشی بسازید | ⭐⭐⭐ |
| **۳. استقرار در محیط عملیاتی** | با استفاده از `azd pipeline config`، CI/CD را با GitHub Actions راه‌اندازی کنید | ⭐⭐⭐⭐ |

---

## ۵. بازخوردتان را با ما در میان بگذارید

بازخورد شما به ما کمک می‌کند این کارگاه را بهبود دهیم!

- **مشکلات GitHub**: [ارسال بازخورد](https://github.com/microsoft/azd-for-beginners/issues) - برچسب `Workshop` را اضافه کنید
- **Discord**: به [Discord مایکروسافت فاندری](https://aka.ms/foundry/discord) بپیوندید - در `#get-help` پست بگذارید
- **مشارکت‌ها**: با ارسال درخواست‌های ادغام، به بهبود کارگاه کمک کنید!

---

## سپاسگزاریم! 🎉

از اینکه کارگاه AZD برای توسعه‌دهندگان هوش مصنوعی را به پایان رساندید، سپاسگزاریم. امیدواریم این تجربه مهارت‌ها و اعتمادبه‌نفس لازم را برای ساخت و استقرار برنامه‌های هوش مصنوعی در Azure در اختیارتان گذاشته باشد.

**به ساختن ادامه دهید، به یادگیری ادامه دهید و به جامعهٔ توسعه‌دهندگان هوش مصنوعی Azure خوش آمدید!**

---

| | |
|:---|:---|
| **📚 صفحهٔ اصلی دوره** | [AZD برای مبتدیان](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) |
| **📖 مستندات** | [مستندات Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/) |
| **🛠️ قالب‌های هوش مصنوعی** | [قالب‌های Microsoft Foundry](https://ai.azure.com/templates) |
| **💬 انجمن** | [Discord آزور](https://aka.ms/foundry/discord) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->