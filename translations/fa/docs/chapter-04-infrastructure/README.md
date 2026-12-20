# فصل ۴: زیرساخت به‌عنوان کد و استقرار

**📚 دوره**: [AZD برای مبتدیان](../../README.md) | **⏱️ مدت‌زمان**: ۲ تا ۳ ساعت مطالعه؛ برای تمرین‌های استقرار زمان بیشتری در نظر بگیرید | **⭐ پیچیدگی**: متوسط

---

## نمای کلی

این فصل زیرساخت به‌عنوان کد (IaC) ، الگوهای استفاده از قالب‌های Bicep، تأمین منابع و راهبردهای استقرار با Azure Developer CLI را پوشش می‌دهد.

> **دامنهٔ بازبینی:** دستورهای فصل با نسخهٔ موجود در `azd 1.37.2` در ماه نوامبر بازبینی شدند.
> اعتبارسنجی نمونهٔ مجزای [نمونهٔ دسامبر](../../examples/VALIDATION.md) از
> `azd 1.40.2` استفاده می‌کند و شامل بررسی‌های زندهٔ منتخب در Azure است، نه همهٔ بخش‌های درس.

## اهداف یادگیری

با تکمیل این فصل، شما می‌توانید:
- ساختار و نحو قالب‌های Bicep را درک کنید
- منابع Azure را با `azd provision`
- برنامه‌ها را با `azd deploy`
- راهبردهای استقرار آبی-سبز و چرخشی را پیاده‌سازی کنید

---

## 📚 درس‌ها

| # | درس | توضیحات | زمان |
|---|--------|-------------|------|
| 1 | [تأمین منابع](provisioning.md) | مدیریت منابع Azure با AZD | ۴۵ دقیقه |
| 2 | [راهنمای استقرار](deployment-guide.md) | راهبردهای استقرار برنامه | ۴۵ دقیقه |
| 3 | [نوشتن قالب خودتان](custom-templates.md) | ساخت و انتشار قالب‌های azd قابل استفادهٔ مجدد | ۳۰ دقیقه |

---

## 🚀 شروع سریع

از ریشهٔ مخزن، با Docker در حال اجرا، از نمونهٔ Flask نگهداری‌شده استفاده کنید.
ابتدا پیش‌نمایش بگیرید، سپس فقط در محیط یادگیری انتخابی خود منابع را تأمین و مستقر کنید.

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new infrastructure-practice

# Preview what will be created
azd provision --preview

# Provision infrastructure only
azd provision

# Deploy code only
azd deploy

# Verify the application, not just provisioning
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

یا، `azd up` تأمین منابع و استقرار را با هم انجام می‌دهد؛ آن را به‌عنوان
یک گام الزامی دیگر اجرا نکنید. پس از تأیید، `azd down` را بررسی و
حذف منابع محیط انتخاب‌شده را تأیید کنید.

---

## 📁 ساختار پروژهٔ AZD

```
my-project/
├── azure.yaml            # ← Project definition
├── infra/                # ← Infrastructure as Code
│   ├── main.bicep        # Entry point
│   ├── main.parameters.json
│   └── modules/          # Reusable components
│       ├── web.bicep
│       └── database.bicep
└── src/                  # Application code
    └── api/
```

---

## 🔧 دستورهای ضروری

| دستور | توضیحات |
|---------|-------------|
| `azd init` | آغازدهی پروژه |
| `azd provision` | ایجاد منابع Azure |
| `azd deploy` | استقرار کد برنامه |
| `azd up` | تأمین منابع + استقرار |
| `azd down` | بررسی و حذف منابع مدیریت‌شدهٔ محیط انتخاب‌شده |

---

## 🔗 پیمایش

| جهت | فصل |
|-----------|---------|
| **قبلی** | [فصل ۳: پیکربندی](../chapter-03-configuration/README.md) |
| **بعدی** | [فصل ۵: راهکارهای چندعاملی](../chapter-05-multi-agent/README.md) |

---

## 📖 منابع مرتبط

- [بررسی‌های پیش از استقرار](../chapter-06-pre-deployment/README.md)
- [نمونه‌های Container App](../../examples/container-app/README.md)
- [نمونهٔ برنامهٔ پایگاه داده](../../examples/database-app/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->