# باب 1: بنیاد اور فوری آغاز

**📚 کورس**: [مبتدیوں کے لیے AZD](../../README.md) | **⏱دورانیہ**: پہلی تعیناتی سمیت 75–120 منٹ؛ اضافی مشقوں میں زیادہ وقت لگتا ہے | **⭐ پیچیدگی**: مبتدی

---

## جائزہ

اس باب میں Azure Developer CLI کا تعارف پیش کیا گیا ہے (azd) کی بنیادی باتیں۔ آپ بنیادی تصورات سیکھیں گے، ٹولز انسٹال کریں گے، اور اپنی پہلی ایپلیکیشن Azure پر تعینات کریں گے۔

> **جائزے کا دائرۂ کار:** باب کے کمانڈز کا جائزہ لیا گیا `azd 1.37.2` نومبر میں۔
> الگ [دسمبر کی نمونہ جاتی توثیق](../../examples/VALIDATION.md) استعمال کرتی ہے
> `azd 1.40.2` اور اس میں منتخب براہِ راست Azure جانچیں شامل ہیں، ہر سبق کا حصہ نہیں۔

## سیکھنے کے مقاصد

اس باب کو مکمل کرنے کے بعد، آپ یہ کر سکیں گے:
- سمجھ سکیں گے کہ Azure Developer CLI کیا ہے اور یہ Azure CLI سے کس طرح مختلف ہے
- اپنے پلیٹ فارم پر AZD انسٹال اور ترتیب دے سکیں گے
- اپنی پہلی ایپلیکیشن Azure پر تعینات کر سکیں گے، اس کے ساتھ `azd up`
- وسائل صاف کر سکیں گے، اس کے ساتھ `azd down`

---

## 📚 اسباق

| # | سبق | تفصیل | وقت |
|---|--------|-------------|------|
| 1 | [AZD کی بنیادی باتیں](azd-basics.md) | بنیادی تصورات، اصطلاحات اور پروجیکٹ کی ساخت | 15 منٹ |
| 2 | [انسٹالیشن اور سیٹ اپ](installation.md) | مخصوص پلیٹ فارمز کے لیے انسٹالیشن کی رہنما ہدایات | 10 منٹ |
| 3 | [آپ کا پہلا پروجیکٹ](first-project.md) | عملی مشق: ایک ویب ایپ Azure پر تعینات کریں | 20 منٹ |
| 4 | [اپنی ایپ لائیں](bring-your-own-app.md) | اپنے موجودہ پروجیکٹ میں azd شامل کریں | 15 منٹ |
| 5 | [ڈویلپمنٹ کنٹینرز اور Codespaces](dev-containers.md) | ڈویلپمنٹ کنٹینرز کے ساتھ دوبارہ قابلِ تشکیل azd ماحول | 15 منٹ |

---

## ✅ یہاں سے شروع کریں: اپنے سیٹ اپ کی توثیق کریں

شروع کرنے سے پہلے، تصدیق کریں کہ آپ کی مقامی مشین باب 1 کے ٹیمپلیٹ کے لیے تیار ہے:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

اگر اسکرپٹ بتائے کہ کچھ ٹولز موجود نہیں ہیں، تو پہلے انہیں درست کریں اور پھر باب جاری رکھیں۔

---

## 🚀 فوری آغاز

Docker کے چلتے ہوئے، ریپوزٹری کی جڑ سے یہ Bash کمانڈز چلائیں۔ استعمال کریں
برقرار رکھا گیا مقامی Flask نمونہ؛ پرانے todo ٹیمپلیٹس آرکائیو کر دیے گئے ہیں۔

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

متوقع صحت جانچ کا جواب: HTTP 200 اور `"status": "healthy"`۔ CRUD جانچوں کے لیے
[نمونے کی رہنما ہدایات](../../../../examples/container-app/simple-flask-api) کی پیروی کریں۔
Azure میں وسائل کی حذف کاری کی تصدیق کریں؛ بطورِ ڈیفالٹ force یا purge استعمال نہ کریں۔

---

## ✅ کامیابی کے معیار

اس باب کو مکمل کرنے کے بعد، آپ یہ کر سکیں گے:

```bash
azd version              # Shows installed version
azd env list             # Lists the initialized environment
azd up                   # Deploys to Azure
azd show                 # Displays running app URL
azd down                 # Review and remove the selected environment
```

---

## 🔗 نیویگیشن

| سمت | باب |
|-----------|---------|
| **اگلا** | [باب 2: AI پر مبنی ترقی](../chapter-02-ai-development/README.md) |
| **چھلانگ لگائیں** | [باب 3: کنفیگریشن](../chapter-03-configuration/README.md) |

---

## 📖 متعلقہ وسائل

- [کمانڈز کا فوری حوالہ](../../resources/cheat-sheet.md)
- [اکثر پوچھے گئے سوالات](../../resources/faq.md)
- [اصطلاحات کی فرہنگ](../../resources/glossary.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->