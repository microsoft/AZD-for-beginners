# باب 4: انفراسٹرکچر بطور کوڈ اور تعیناتی

**📚 کورس**: [ابتدائی افراد کے لیے AZD](../../README.md) | **⏱مدت**: پڑھنے کے لیے 2–3 گھنٹے؛ تعیناتی کی مشقوں کے لیے اضافی وقت رکھیں | **⭐ پیچیدگی**: درمیانی

---

## جائزہ

اس باب میں انفراسٹرکچر بطور کوڈ (IaC) کے طریقوں، Bicep ٹیمپلیٹس، وسائل کی فراہمی اور Azure Developer CLI کے ذریعے تعیناتی کی حکمتِ عملیوں کا احاطہ کیا گیا ہے۔

> **جائزے کا دائرہ:** باب کے کمانڈز کا جائزہ لیا گیا تھا `azd 1.37.2` نومبر میں۔
> علیحدہ [دسمبر کی نمونہ توثیق](../../examples/VALIDATION.md) استعمال کرتی ہے
> `azd 1.40.2` اور اس میں Azure پر منتخب براہِ راست جانچ شامل ہے، سبق کے ہر حصے کی نہیں۔

## سیکھنے کے مقاصد

اس باب کو مکمل کرنے کے بعد، آپ یہ کر سکیں گے:
- Bicep ٹیمپلیٹ کی ساخت اور نحو کو سمجھنا
- کے ذریعے Azure وسائل فراہم کرنا `azd provision`
- کے ذریعے ایپلیکیشنز تعینات کرنا `azd deploy`
- بلیو گرین اور رولنگ تعیناتی کی حکمتِ عملیوں پر عمل درآمد کرنا

---

## 📚 اسباق

| # | سبق | تفصیل | وقت |
|---|--------|-------------|------|
| 1 | [وسائل کی فراہمی](provisioning.md) | AZD کے ذریعے Azure وسائل کا انتظام | 45 منٹ |
| 2 | [تعیناتی کی رہنمائی](deployment-guide.md) | ایپلیکیشن کی تعیناتی کی حکمتِ عملیاں | 45 منٹ |
| 3 | [اپنا ٹیمپلیٹ تیار کرنا](custom-templates.md) | دوبارہ قابلِ استعمال azd ٹیمپلیٹس بنائیں اور شائع کریں | 30 منٹ |

---

## 🚀 فوری آغاز

ریپوزٹری کی جڑ سے، Docker چل رہا ہو تو زیرِ دیکھ بھال Flask نمونے کا استعمال کریں۔
پہلے پیش منظر دیکھیں، پھر صرف اپنے منتخب کردہ سیکھنے کے ماحول میں وسائل فراہم اور تعینات کریں۔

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

متبادل کے طور پر، `azd up` پروویژننگ اور تعیناتی کو یکجا کرتا ہے؛ اسے
ایک اضافی لازمی مرحلے کے طور پر نہ چلائیں۔ تصدیق کے بعد، جائزہ لیں `azd down` اور تصدیق کریں
کہ منتخب ماحول کے وسائل ہٹا دیے گئے ہیں۔

---

## 📁 AZD پروجیکٹ کی ساخت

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

## 🔧 ضروری کمانڈز

| کمانڈ | تفصیل |
|---------|-------------|
| `azd init` | پروجیکٹ شروع کریں |
| `azd provision` | Azure وسائل بنائیں |
| `azd deploy` | ایپلیکیشن کا کوڈ تعینات کریں |
| `azd up` | فراہم کریں + تعینات کریں |
| `azd down` | منتخب ماحول کے زیرِ انتظام وسائل کا جائزہ لیں اور انہیں حذف کریں |

---

## 🔗 رہنمائی

| سمت | باب |
|-----------|---------|
| **پچھلا** | [باب 3: تشکیل](../chapter-03-configuration/README.md) |
| **اگلا** | [باب 5: ملٹی ایجنٹ حل](../chapter-05-multi-agent/README.md) |

---

## 📖 متعلقہ وسائل

- [تعیناتی سے پہلے کی جانچ](../chapter-06-pre-deployment/README.md)
- [Container App کی مثالیں](../../examples/container-app/README.md)
- [ڈیٹابیس ایپ کی مثال](../../examples/database-app/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->