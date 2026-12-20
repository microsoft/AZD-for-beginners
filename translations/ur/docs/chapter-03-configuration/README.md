# باب 3: ترتیب اور توثیق

**📚 کورس**: [ابتدائی افراد کے لیے AZD](../../README.md) | **⏱️ دورانیہ**: انضمام کی مشق سمیت 90-150 منٹ | **⭐ پیچیدگی**: درمیانی

---

## جائزہ

اس باب میں Azure Developer CLI کی تعیناتیوں کے لیے ماحول کی ترتیب، توثیق کے طریقے، اور سیکیورٹی کے بہترین طور طریقوں کا احاطہ کیا گیا ہے۔

> **جائزے کا دائرۂ کار:** باب کے کمانڈز کا جائزہ لیا گیا `azd 1.37.2` نومبر میں۔
> علیحدہ [دسمبر کے نمونے کی توثیق](../../examples/VALIDATION.md) استعمال کرتی ہے
> `azd 1.40.2` اور اس میں منتخب لائیو Azure چیکس شامل ہیں، ہر سبق کا ٹکڑا نہیں۔

## سیکھنے کے مقاصد

اس باب کو مکمل کرنے کے بعد، آپ یہ کر سکیں گے:
- AZD کی ترتیب کی درجہ بندی پر عبور حاصل کرنا
- متعدد ماحول کا انتظام کرنا (ڈویلپمنٹ، اسٹیجنگ، پروڈکشن)
- منظم شناختوں کے ساتھ محفوظ توثیق نافذ کرنا
- ماحول کے لحاظ سے مخصوص ترتیبات تشکیل دینا

---

## 📚 اسباق

| # | سبق | تفصیل | وقت |
|---|--------|-------------|------|
| 1 | [ترتیب کی رہنمائی](configuration.md) | ماحول کی تیاری اور انتظام | 30 منٹ |
| 2 | [توثیق اور سیکیورٹی](authsecurity.md) | منظم شناخت اور RBAC کے طریقے | 30 منٹ |

---

## 🚀 فوری آغاز

کسی **پہلے سے شروع کردہ azd ایپلیکیشن**, کی جڑ سے چلائیں، کورس ریپوزٹری سے نہیں۔ اگر یہ پہلے سے موجود ہوں تو ماحول کے غیر مستعمل نام استعمال کریں۔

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

`SKU_NAME` مثالی ہے: یہ انفراسٹرکچر پر صرف اسی صورت اثر انداز ہوتا ہے جب آپ کا ٹیمپلیٹ اسے واضح طور پر استعمال کرے۔ عام `azd env set` اقدار مقامی طور پر سادہ متن میں محفوظ کی جاتی ہیں؛ یہ راز محفوظ کرنے کا محفوظ طریقہ نہیں ہے۔

---

## 🔧 ترتیب کی درجہ بندی

ترتیب کی تین مختلف سطحوں کو الگ رکھیں: عالمی ترجیحات (`azd config`)، پروجیکٹ کی ساخت (`azure.yaml`)، اور ہر ماحول کی اقدار (`azd env`)۔ فلیگ صرف ان ترتیبات کو بدلتے ہیں جن کی وہ حقیقتاً معاونت کرتے ہیں؛ من مانے ماحول کے متغیرات کو `azure.yaml` یا Bicep پر لاگو کرنے والی کوئی عالمگیر تہہ موجود نہیں ہے۔

---

## 🔐 سیکیورٹی کے بہترین طور طریقے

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

## 🔗 نیویگیشن

| سمت | باب |
|-----------|---------|
| **پچھلا** | [باب 2: AI کی مدد سے ترقی](../chapter-02-ai-development/README.md) |
| **اگلا** | [باب 4: انفراسٹرکچر](../chapter-04-infrastructure/README.md) |

---

## 📖 متعلقہ وسائل

- [تعیناتی سے پہلے کی جانچ](../chapter-06-pre-deployment/README.md)
- [مسائل کا ازالہ](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->