# فصل ۳: پیکربندی و احراز هویت

**📚 دوره**: [AZD برای مبتدیان](../../README.md) | **⏱مدت**: ۹۰ تا ۱۵۰ دقیقه، شامل تمرین یکپارچه‌سازی | **⭐ پیچیدگی**: متوسط

---

## نمای کلی

این فصل پیکربندی محیط، الگوهای احراز هویت و بهترین شیوه‌های امنیتی برای استقرارهای Azure Developer CLI را پوشش می‌دهد.

> **دامنهٔ بازبینی:** دستورات فصل با `azd 1.37.2` در نوامبر بازبینی شدند.
> فرایند جداگانهٔ [اعتبارسنجی نمونه در دسامبر](../../examples/VALIDATION.md) از
> `azd 1.40.2` استفاده می‌کند و شامل بررسی‌های زندهٔ منتخب Azure است، نه همهٔ بخش‌های درس‌ها.

## اهداف یادگیری

با تکمیل این فصل، شما:
- بر سلسله‌مراتب پیکربندی AZD مسلط می‌شوید
- چندین محیط را مدیریت می‌کنید (dev، staging، prod)
- احراز هویت امن با هویت‌های مدیریت‌شده را پیاده‌سازی می‌کنید
- تنظیمات مختص هر محیط را پیکربندی می‌کنید

---

## درس‌ها

| # | درس | توضیحات | زمان |
|---|--------|-------------|------|
| 1 | [راهنمای پیکربندی](configuration.md) | راه‌اندازی و مدیریت محیط | ۳۰ دقیقه |
| 2 | [احراز هویت و امنیت](authsecurity.md) | الگوهای هویت مدیریت‌شده و RBAC | ۳۰ دقیقه |

---

## شروع سریع

دستور را از ریشهٔ یک **برنامهٔ azd که از قبل مقداردهی اولیه شده است**, اجرا کنید، نه از مخزن دوره. اگر این نام‌ها از قبل وجود دارند، از نام‌های محیطیِ استفاده‌نشده استفاده کنید.

```bash
# Create multiple environments
azd env new dev
azd env new staging
azd env new prod

# Switch environments
azd env select prod

# Set environment variables
azd env set AZURE_LOCATION eastus
azd env set SKU_NAME P1v3

# View configuration
azd env get-values
```

`SKU_NAME` صرفاً جنبهٔ نمایشی دارد: فقط در صورتی بر زیرساخت اثر می‌گذارد که الگوی شما صراحتاً از آن استفاده کند. مقادیر معمولیِ `azd env set` ذخیره‌شده به‌صورت متن ساده در محل، محل امنی برای نگهداری اسرار نیستند.

---

## سلسله‌مراتب پیکربندی

سه سطح پیکربندی متفاوت را از هم جدا نگه دارید: ترجیحات سراسری (`azd config`)، ساختار پروژه (`azure.yaml`)، و مقادیر مختص هر محیط (`azd env`)؛ پرچم‌ها فقط تنظیماتی را بازنویسی می‌کنند که واقعاً پشتیبانی می‌کنند؛ هیچ پوشش‌دهی عمومی برای متغیرهای دلخواه محیطی روی `azure.yaml` یا Bicep وجود ندارد.

---

## بهترین شیوه‌های امنیتی

```bash
# Runtime managed identity must be enabled in infrastructure and granted RBAC.
# To authenticate azd itself on an Azure host with an assigned identity:
# azd auth login --managed-identity

# Check AZD authentication status
azd auth login --check-status

# Optional: verify Azure CLI context if you plan to run az commands
az account show

# Re-authenticate if needed
azd auth login

# Optional: refresh Azure CLI authentication for az commands
az login
```

---

## پیمایش

| جهت | فصل |
|-----------|---------|
| **قبلی** | [فصل ۲: توسعهٔ هوش مصنوعی](../chapter-02-ai-development/README.md) |
| **بعدی** | [فصل ۴: زیرساخت](../chapter-04-infrastructure/README.md) |

---

## منابع مرتبط

- [بررسی‌های پیش از استقرار](../chapter-06-pre-deployment/README.md)
- [عیب‌یابی](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->