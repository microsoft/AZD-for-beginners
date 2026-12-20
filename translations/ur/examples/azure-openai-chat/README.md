# پاس ورڈ کے بغیر Azure OpenAI چیٹ

یہ درمیانی سطح کا نمونہ ایک **مخصوص Microsoft Foundry اکاؤنٹ، پروجیکٹ،
اور ماڈل ڈیپلائمنٹ بناتا ہے**, پھر آپ کی مشین پر Python چیٹ CLI چلاتا ہے۔ یہ استعمال کرتا ہے
Microsoft Entra سائن اِن اور OpenAI **v1 Responses API**. کسی API key، پاس ورڈ،
Key Vault secret، یا ہوسٹ کردہ چیٹ ایپلیکیشن کی ضرورت نہیں ہے۔

طے شدہ قدر ہے `gpt-6.1-sol`، ورژن `2026-09-29`, `GlobalStandard`، گنجائش 10 ہے۔
Azure ماڈل کیٹلاگ نے اس ورژن کو `GenerallyAvailable` East US 2 میں
10 دسمبر 2026 کو رپورٹ کیا۔ دستیابی اور کوٹے آپ کی سبسکرپشن پر منحصر ہیں۔ جانچیں
موجودہ کیٹلاگ اور [ماڈل لائف سائیکل کی رہنمائی](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/model-retirements)
ڈیپلائمنٹ سے پہلے؛ فرسودہ یا ریٹائر شدہ ورژن منتخب نہ کریں۔

## آپ کیا سیکھیں گے

- azd کے ذریعے الگ تھلگ Foundry پروجیکٹ اور ماڈل فراہم کریں/Bicep
- سائن اِن شدہ شناخت کو `Cognitive Services OpenAI User` رسائی دیں۔
- ایپلیکیشن میں اسناد محفوظ کیے بغیر ٹوکن خودکار طور پر تازہ کریں۔
- گفتگو کی تاریخ مقامی طور پر رکھیں اور اخراجات گھڑے بغیر استعمال کی تشریح کریں۔

```mermaid
flowchart LR
    Deploy[azd provision] --> Foundry[Dedicated Foundry account and project]
    Foundry --> Model[GA model deployment]
    Login[Microsoft Entra sign-in] --> CLI[Local Python CLI]
    CLI -->|Bearer token, v1 Responses| Model
```

## پیشگی تقاضے

موجودہ مستحکم [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
(ریلیز درکار ہے: **1.40.2**)، Azure CLI، اور Python **3.11+**. ڈیپلائمنٹ کرنے والے
اکاؤنٹ کو Foundry وسائل، ماڈل ڈیپلائمنٹس، اور
کردار کی تفویضیں بنانے کی اجازت ہونی چاہیے۔ انفیرنس میں سائن اِن شدہ شناخت استعمال ہوتی ہے، نہ کہ صرف وسائل کے انتظام کی
اجازتیں۔

```bash
azd auth login
az login
azd version
az version
```

ہر ٹول کے لیے مطلوبہ سبسکرپشن منتخب کریں۔ ٹوکن یا اکاؤنٹ کی
تفصیلات سورس، اسکرین شاٹس، مسئلے کی رپورٹس، یا PR کی تفصیلات میں نقل نہ کریں۔

## فراہم کریں اور چلائیں

ریپوزٹری کی جڑ سے نمونے کا ماحول شروع کریں:

```bash
cd examples/azure-openai-chat
azd env new chat-learning
azd env set AZURE_LOCATION eastus2
azd provision
```

وسائل اور کردار کی تفویض میں ہونے والی تبدیلیوں کا جائزہ لیں، پھر قبول کریں۔ اس میں کوئی
ایپلیکیشن سروسز نہیں ہیں `azure.yaml`; `azd provision` بنیادی ڈھانچہ بناتا ہے۔
پروجیکٹ کا نام `chat-learning` نئے بنائے گئے اکاؤنٹ میں ہے۔

**Bash:**

```bash
export AZURE_OPENAI_ENDPOINT="$(azd env get-value AZURE_OPENAI_ENDPOINT)"
export AZURE_OPENAI_MODEL="$(azd env get-value AZURE_OPENAI_MODEL)"
python -m venv .venv
source .venv/bin/activate
python -m pip install -r src/requirements.txt
python src/chat.py
```

**PowerShell:**

```powershell
$env:AZURE_OPENAI_ENDPOINT = azd env get-value AZURE_OPENAI_ENDPOINT
$env:AZURE_OPENAI_MODEL = azd env get-value AZURE_OPENAI_MODEL
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r src\requirements.txt
python src\chat.py
```

متوقع ہے کہ ماڈل کا نام اور ٹوکن کی حد دکھائی دیں گے، اس کے بعد `You:`۔ پوچھیں ایک
مختصر سلام۔ کامیاب جواب میں متن اور صفر سے زیادہ ٹوکن کی تعداد شامل ہوتی ہے۔
SDK استعمال کرتا ہے `DefaultAzureCredential` اور ٹوکن خودکار طور پر تازہ کرتا ہے۔
اکاؤنٹ پر مقامی کلید کے ذریعے توثیق غیر فعال ہے۔

کمانڈز: `stats`, `clear`، اور `quit`/`exit`. `clear` گفتگو کی تاریخ ہٹا دیتا ہے
؛ ایپلیکیشن `store=False`سیشن کے استعمال کے مجموعے محفوظ رکھتی ہے۔ درخواستیں یہ طے کرتی ہیں
اپنی تاریخ صرف میموری میں رکھتی ہے۔ یہ سروس کی جانب سے لاگنگ یا
برقرار رکھنے کی عدم موجودگی کی ضمانت نہیں: اپنی سروس کی ڈیٹا ہینڈلنگ پالیسیوں کا جائزہ لیں۔

## ترتیب اور اخراجات

| رن ٹائم متغیر | مطلب |
|---|---|
| `AZURE_OPENAI_ENDPOINT` | لازمی HTTPS وسائل کا اینڈ پوائنٹ، API پاتھ کے بغیر |
| `AZURE_OPENAI_MODEL` | ڈیپلائمنٹ کا نام؛ طے شدہ قدر `gpt-6.1-sol` |
| `AZURE_OPENAI_MAX_TOKENS` | استدلال سمیت آؤٹ پٹ کی حد؛ طے شدہ 4096، حد 1–32768 |
| `AZURE_OPENAI_INPUT_PRICE_PER_1K` | ہر 1,000 اِن پٹ ٹوکنز کی اختیاری USD شرح |
| `AZURE_OPENAI_OUTPUT_PRICE_PER_1K` | ہر 1,000 آؤٹ پٹ ٹوکنز کی اختیاری USD شرح |

متعین کریں **دونوں** قیمتیں، یا کوئی بھی نہیں۔ ان کے بغیر CLI رپورٹ کرتا ہے `not configured`,
کوئی گمراہ کن صفر ڈالر کا تخمینہ نہیں۔ شرحیں کبھی بھی ڈیپلائمنٹ کے نام سے اخذ نہیں کی جاتیں۔ شرحوں کے مطابق تخمینوں میں کیش شدہ اِن پٹ کی رعایتیں، SKU
کے علاقے/کے فرق، دوبارہ کوششیں، یا ٹیکس شامل نہیں؛ تصدیق کریں
موجودہ قیمتوں کی [تازہ ترین معلومات](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/).

کوئی دوسرا موجودہ ماڈل منتخب کرنے کے لیے، تبدیل کریں `openAIModelName`, `openAIModelVersion`,
اور `openAICapacity` میں `infra/main.bicep`کیٹلاگ میں لائف سائیکل دیکھیں/SKU/کوٹہ، اور
دوبارہ وسائل فراہم کریں۔ رن ٹائم ماڈل متغیر صرف موجودہ ڈیپلائمنٹ منتخب کرتا ہے۔
یہ نمونہ جان بوجھ کر temperature شامل نہیں کرتا، کیونکہ ہر
استدلالی ماڈل اسے معاونت نہیں دیتا۔ یہ استعمال کرتا ہے `max_output_tokens` پرانے کے بجائے `max_tokens`.

## تصدیق اور خرابیوں کا سراغ لگانا

```bash
python -m unittest discover -s tests -p "test_*.py"
```

یہ فرضی رجعتی ٹیسٹ ہیں، کلاؤڈ انفیرنس کا ثبوت نہیں۔ لائیو انفیرنس کی تصدیق
فراہم کرنے کے بعد CLI چلا کر کریں۔ سیاق و سباق کی جانچ کے لیے اس سے کہیں کہ وہ
`cedar`یاد رکھے، پھر پوچھیں کہ آپ نے کون سا لفظ دیا تھا۔ ماڈل کے عین الفاظ مختلف ہو سکتے ہیں۔

- **403:** سائن اِن شدہ ٹیننٹ اور `Cognitive Services OpenAI User` کردار کی جانچ کریں؛
  نئی کردار تفویضوں کے مؤثر ہونے میں کئی منٹ لگ سکتے ہیں۔
- **404:** اینڈ پوائنٹ، ڈیپلائمنٹ کا نام، ماڈل کی حیثیت، اور منتخب ماحول کی جانچ کریں۔
- **429:** انتظار کریں اور علاقائی کوٹے کی تصدیق کریں۔ ناکام ٹرنز مقامی تاریخ میں شامل نہیں ہوتے۔
- **نامکمل جواب:** آؤٹ پٹ ٹوکنز کی حد بڑھائیں یا مواد کے فلٹرز کا معائنہ کریں۔
- **طویل گفتگو:** استعمال کریں `clear`؛ نمونہ سیاق و سباق کو مختصر نہیں کرتا۔

سیکھنے کے لیے عوامی اینڈ پوائنٹس فعال ہیں۔ ہوسٹ کردہ سروس بنانے سے پہلے ایپلیکیشن کی توثیق، نیٹ ورک
کنٹرولز، جانچ، نگرانی، اور مستقل ذخیرہ شامل کریں۔
یہ پروجیکٹ ایجنٹس، خودکار فیل اوور، یا پروڈکشن کے لیے سخت حفاظتی انتظامات ڈیپلائمنٹ نہیں کرتا۔

## صفائی

اس نمونے کی ڈائریکٹری سے، تصدیق سے پہلے مخصوص وسائل کا جائزہ لیں:

```bash
azd down
```

**منتقلی:** پرانے نظرثانی شدہ ورژنز نے API key پر مبنی OpenAI اکاؤنٹ اور Key
Vault بنایا تھا۔ یہ نظرثانی ایک مختلف، پاس ورڈ کے بغیر اکاؤنٹ/اور پروجیکٹ کی ساخت بناتی ہے۔
استعمال کریں **نیا ماحول**, پھر کسی بھی پرانے ماحول کا الگ سے جائزہ لے کر اسے ہٹائیں؛
اضافی طور پر دوبارہ ڈیپلائمنٹ کرنے سے پرانے والٹ کے/راز خودکار طور پر حذف نہیں ہوتے۔

[v1 API اور توثیق](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle)
· [مثالوں کا اشاریہ](../README.md) · [کورس کا صفحۂ آغاز](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->