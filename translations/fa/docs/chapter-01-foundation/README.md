# فصل ۱: مبانی و شروع سریع

**📚 دوره**: [AZD برای مبتدیان](../../README.md) | **⏱️ مدت‌زمان**: ۷۵ تا ۱۲۰ دقیقه، شامل نخستین استقرار؛ انجام تمرین‌های تکمیلی زمان بیشتری می‌برد | **⭐ پیچیدگی**: مبتدی

---

## نمای کلی

این فصل مبانی Azure Developer CLI (azd) را معرفی می‌کند. مفاهیم اصلی را یاد می‌گیرید، ابزارها را نصب می‌کنید و نخستین برنامه‌تان را در Azure مستقر می‌کنید.

> **محدودهٔ بازبینی:** دستورهای فصل بر اساس `azd 1.37.2` در ماه نوامبر بازبینی شدند.
> اعتبارسنجی نمونهٔ جداگانهٔ [نمونه در دسامبر](../../examples/VALIDATION.md) از
> `azd 1.40.2` استفاده می‌کند و شامل بررسی‌های زندهٔ منتخب در Azure است، نه همهٔ بخش‌های درس.

## اهداف یادگیری

با تکمیل این فصل، می‌توانید:
- بفهمید Azure Developer CLI چیست و چه تفاوتی با Azure CLI دارد
- AZD را روی پلتفرم خود نصب و پیکربندی کنید
- نخستین برنامه‌تان را با `azd up`
- منابع را با `azd down`

---

## 📚 درس‌ها

| # | درس | توضیحات | زمان |
|---|--------|-------------|------|
| 1 | [مبانی AZD](azd-basics.md) | مفاهیم اصلی، اصطلاحات و ساختار پروژه | ۱۵ دقیقه |
| 2 | [نصب و راه‌اندازی](installation.md) | راهنماهای نصب مخصوص هر پلتفرم | ۱۰ دقیقه |
| 3 | [نخستین پروژهٔ شما](first-project.md) | تمرین عملی: استقرار یک برنامهٔ وب در Azure | ۲۰ دقیقه |
| 4 | [استفاده از برنامهٔ خودتان](bring-your-own-app.md) | افزودن azd به پروژهٔ موجودتان | ۱۵ دقیقه |
| 5 | [کانتینرهای توسعه و Codespaces](dev-containers.md) | محیط‌های azd بازتولیدپذیر با کانتینرهای توسعه | ۱۵ دقیقه |

---

## ✅ از اینجا شروع کنید: راه‌اندازی‌تان را اعتبارسنجی کنید

پیش از شروع، مطمئن شوید که رایانهٔ محلی‌تان برای قالب فصل ۱ آماده است:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

اگر اسکریپت از نبود ابزارهایی خبر داد، ابتدا آن‌ها را نصب کنید و سپس فصل را ادامه دهید.

---

## 🚀 شروع سریع

این فرمان‌های Bash را از ریشهٔ مخزن و درحالی‌که Docker در حال اجراست، اجرا کنید. از
نمونهٔ محلی Flask که نگه‌داری می‌شود استفاده کنید؛ قالب‌های قدیمی todo بایگانی شده‌اند.

```bash
# Check installation
azd version

# Authenticate for AZD
# Optional: az login if you plan to run Azure CLI commands directly
azd auth login

# Review and deploy the local sample
cd examples/container-app/simple-flask-api
azd up

# Verify before cleanup
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"

# Review the selected environment before confirming removal
azd down
```

پاسخ مورد انتظار برای سلامت: HTTP 200 با `"status": "healthy"`. برای بررسی‌های
[راهنمای نمونه](../../../../examples/container-app/simple-flask-api) CRUD را دنبال کنید.
حذف منابع را در Azure تأیید کنید؛ از force یا purge به‌عنوان روش پیش‌فرض استفاده نکنید.

---

## ✅ معیارهای موفقیت

پس از تکمیل این فصل، باید بتوانید:

```bash
azd version              # Shows installed version
azd env list             # Lists the initialized environment
azd up                   # Deploys to Azure
azd show                 # Displays running app URL
azd down                 # Review and remove the selected environment
```

---

## 🔗 پیمایش

| جهت | فصل |
|-----------|---------|
| **بعدی** | [فصل ۲: توسعه با رویکرد هوش مصنوعی در اولویت](../chapter-02-ai-development/README.md) |
| **رفتن به** | [فصل ۳: پیکربندی](../chapter-03-configuration/README.md) |

---

## 📖 منابع مرتبط

- [برگهٔ تقلب فرمان‌ها](../../resources/cheat-sheet.md)
- [پرسش‌های متداول](../../resources/faq.md)
- [واژه‌نامه](../../resources/glossary.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->