# باب 7: مسائل کا ازالہ اور ڈیبگنگ

**📚 کورس**: [ابتدائی افراد کے لیے AZD](../../README.md) | **⏱️ دورانیہ**: 1–1.5 گھنٹے | **⭐ پیچیدگی**: درمیانی

---

## جائزہ

یہ باب Azure Developer CLI استعمال کرتے وقت پیش آنے والے عام مسائل کی تشخیص اور انہیں حل کرنے میں آپ کی مدد کرتا ہے۔ تعیناتی کی ناکامیوں سے لے کر AI سے متعلق مخصوص مسائل تک۔

> **جائزے کا دائرہ:** باب میں کمانڈ سے متعلق رہنمائی کا جائزہ لیا گیا، جس کی بنیاد تھی `azd 1.37.2`
> نومبر میں۔ الگ سے [دسمبر کے نمونے کی توثیق](../../examples/VALIDATION.md)
> استعمال کرتی ہے `azd 1.40.2` اور سروس کی حقیقی ناکامیوں اور حدود کا ریکارڈ رکھتی ہے۔
> مثالی وسائل کے نام اور IDs تبدیل کریں؛ نجی تشخیصی معلومات کو کبھی بھی اصل شکل میں شائع نہ کریں۔

## سیکھنے کے مقاصد

اس باب کو مکمل کرنے کے بعد، آپ یہ کر سکیں گے:
- AZD کی عام تعیناتی ناکامیوں کی تشخیص کرنا
- توثیق اور اجازت کے مسائل ڈیبگ کرنا
- AI سروس کے کنیکٹیویٹی مسائل حل کرنا
- مسائل کے ازالے کے لیے Azure Portal اور CLI استعمال کرنا

---

## 📚 اسباق

| # | سبق | تفصیل | وقت |
|---|--------|-------------|------|
| 1 | [عام مسائل](common-issues.md) | اکثر پیش آنے والے مسائل | 30 منٹ |
| 2 | [ڈیبگنگ گائیڈ](debugging.md) | مرحلہ وار ڈیبگنگ کی حکمتِ عملیاں | 45 منٹ |
| 3 | [AI کے مسائل کا ازالہ](ai-troubleshooting.md) | AI سے متعلق مخصوص مسائل | 30 منٹ |

---

## 🚨 فوری حل

### توثیق کے مسائل
```bash
# Required for AZD workflows
azd auth login

# Optional if you are also using Azure CLI commands directly
az login

azd auth login --check-status
```

### فراہم کاری کی ناکامیاں
```bash
azd show
azd monitor --logs
az deployment sub list --query "[?properties.provisioningState!='Succeeded']"
```

### وسائل کے تنازعات
پہلے موجودہ وسائل اور تعیناتی کی خرابیوں کا جائزہ لیں۔ نام کے تنازعے کو حل کرنے کے لیے مشترکہ یا پروڈکشن ماحول حذف نہ کریں۔ ایک **نئے عارضی ماحول**, کے لیے منفرد نام استعمال کریں:

```bash
azd env new different-name
azd up
```

### کوٹہ ختم ہو گیا
```bash
az vm list-usage --location eastus --output table
# Check the affected service's own quotas, not just VM quotas.
# For a new environment only, choose a supported region with available quota.
```

تبدیل کرنے سے `AZURE_LOCATION` موجودہ وسائل منتقل نہیں ہوتے اور دوبارہ تعیناتی پر مقام کے تنازعات پیدا ہو سکتے ہیں۔

---

## 📋 خرابی کے کوڈ کا حوالہ

| خرابی | وجہ | حل |
|-------|-------|----------|
| `AuthenticationError` | لاگ اِن نہیں ہے | `azd auth login` |
| `ResourceNotFound` | وسائل موجود نہیں | وسائل کے نام چیک کریں |
| `QuotaExceeded` | سبسکرپشن کی حدود | کوٹے میں اضافے کی درخواست کریں |
| `InvalidTemplate` | Bicep نحو کی خرابی | `az bicep build` |
| `Conflict` | وسائل پہلے سے موجود ہے | نیا نام استعمال کریں یا حذف کریں |
| `Forbidden` | ناکافی اجازتیں | RBAC کردار چیک کریں |

---

## 🔄 ری سیٹ اور بحالی

```bash
# Soft reset (keep resources, redeploy code)
azd deploy

# Hard reset (delete everything, start fresh)
azd down
azd up
```

ہارڈ ری سیٹ ڈیٹا حذف کر دیتا ہے اور اینڈ پوائنٹس تبدیل کر سکتا ہے۔ پہلے بیک اپ لیں اور حذف کرنے کے انٹرایکٹو اشاروں کا جائزہ لیں۔ `--force --purge` صرف ایسے عارضی ماحول کے لیے موزوں ہے جہاں ناقابلِ واپسی حذف کرنے کا ارادہ ہو۔

---

## 🔗 نیویگیشن

| سمت | باب |
|-----------|---------|
| **پچھلا** | [باب 6: تعیناتی سے پہلے](../chapter-06-pre-deployment/README.md) |
| **اگلا** | [باب 8: پروڈکشن](../chapter-08-production/README.md) |

---

## 📖 متعلقہ وسائل

- [تعیناتی سے پہلے کی جانچ](../chapter-06-pre-deployment/preflight-checks.md)
- [ترتیب کی گائیڈ](../chapter-03-configuration/configuration.md)
- [AZD کے GitHub مسائل](https://github.com/Azure/azure-dev/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->