# Azure OpenAI چیٹ — مقامی CLI اور AZD انفراسٹرکچر

**سطح:** درمیانی · **دورانیہ:** سیٹ اپ سمیت 35–60 منٹ

یہ نمونہ فراہم کرتا ہے **Azure OpenAI وسیلہ اور Key Vault**, اور پھر چلاتا ہے
ایک انٹرایکٹو Python چیٹ CLI **آپ کی مشین پر**. یہ ویب ایپلیکیشن ہوسٹ نہیں کرتا
یا Container App۔ ڈیفالٹ ماڈل ہے `gpt-4.1`، ورژن `2025-04-14`، کے ساتھ
`GlobalStandard` ڈیپلائمنٹ کی گنجائش 20۔ فراہم کرنے سے پہلے اپنے منتخب کردہ علاقے میں موجودہ دستیابی اور کوٹا دیکھیں۔
ماڈل کے لائف سائیکل کی تاریخیں تبدیل ہو سکتی ہیں۔

## سیکھنے کے مقاصد

- Bicep اور azd کے ذریعے ماڈل کا انفراسٹرکچر فراہم کریں۔
- ڈیپلائمنٹ آؤٹ پٹس میں API کلید شامل کیے بغیر Key Vault سے حاصل کریں۔
- Chat Completions کی درخواستیں بھیجیں اور گفتگو کی ہسٹری برقرار رکھیں۔
- ٹوکن کی گنتی اور لاگت کے تخمینوں کی حدود سمجھیں۔

```mermaid
flowchart LR
    Deploy[azd provision + Bicep] --> AOAI[Azure OpenAI deployment]
    Deploy --> KV[Key Vault stores endpoint + API key]
    Shell[Your authenticated Azure CLI] -->|Read secret into local environment| KV
    Chat[Local Python chat CLI] -->|HTTPS + API key| AOAI
```

اس نمونے میں مینیجڈ شناخت کے ساتھ رن ٹائم انٹیگریشن، متعدد علاقوں میں فیل اوور، حسبِ ضرورت
ریٹ لمیٹر، اسٹریمنگ موڈ یا ہوسٹڈ کمپیوٹنگ شامل نہیں ہے۔ OpenAI SDK
دوبارہ کوشش کے قابل ناکامیوں پر زیادہ سے زیادہ دو بار کوشش کرتا ہے؛ CLI باقی خرابیوں کی اطلاع دیتا ہے۔

## ضروریات

- موجودہ مستحکم [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
  (جائزے کے وقت جاری کردہ ورژن: 1.37.2).
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli).
- Python **3.10+** (3.11 تجویز کردہ) اور ایک ورچوئل ماحول۔
- ایسی Azure سبسکرپشن جس میں Cognitive Services اور Key Vault وسائل بنانے، ماڈلز ڈیپلائے کرنے اور والٹ کے سیکرٹس پڑھنے کی اجازت ہو۔
  وسائل، ماڈلز ڈیپلائے کرنے اور والٹ کے سیکرٹس پڑھنے کی اجازت۔
- علاقائی دستیابی اور `GlobalStandard` کا کوٹا `gpt-4.1`۔ رسائی کے تقاضے
  سبسکرپشن اور فیچر کے لحاظ سے مختلف ہوتے ہیں؛ منظوری کے لیے کوئی یقینی مدت نہیں ہے۔

```bash
azd version
az version
python --version
azd auth login
az login
```

یہ الگ الگ تصدیقی سیشن ہیں۔ نیچے دیے گئے کمانڈز چلانے سے پہلے دونوں ٹولز میں ایک ہی سبسکرپشن منتخب کریں۔
نیچے دیے گئے کمانڈز چلانے سے پہلے دونوں ٹولز میں ایک ہی سبسکرپشن منتخب کریں۔

## فوری آغاز (Bash)

ریپوزٹری کی روٹ ڈائریکٹری سے چلائیں:

```bash
cd examples/azure-openai-chat
azd env new myopenai
azd provision
```

ایک معاون علاقہ منتخب کریں۔ فراہم کرنے سے ایک ریسورس گروپ، OpenAI اکاؤنٹ،
ماڈل ڈیپلائمنٹ، Key Vault اور `openai-endpoint`/`openai-api-key` سیکرٹس بنتے ہیں۔
کوئی **ڈیپلائے کرنے کے لیے سروسز نہیں ہیں** میں `azure.yaml`.

غیر خفیہ آؤٹ پٹس لوڈ کریں اور سیکرٹ کو موجودہ شیل میں حاصل کریں:

```bash
export AZURE_OPENAI_ENDPOINT="$(azd env get-value AZURE_OPENAI_ENDPOINT)"
export AZURE_OPENAI_MODEL="$(azd env get-value AZURE_OPENAI_MODEL)"
KV_NAME="$(azd env get-value AZURE_KEY_VAULT_NAME)"
export AZURE_OPENAI_API_KEY="$(az keyvault secret show \
  --vault-name "$KV_NAME" --name openai-api-key --query value --output tsv)"

python -m venv .venv
source .venv/bin/activate
python -m pip install -r src/requirements.txt
python src/chat.py
```

PowerShell میں، فعال کریں `.\.venv\Scripts\Activate.ps1` اور ماحولیاتی
متغیرات اس طرح مقرر کریں `$env:AZURE_OPENAI_ENDPOINT = azd env get-value AZURE_OPENAI_ENDPOINT`
(اور اسی طرح ماڈل کے لیے)۔ API کلید حاصل کرنے کے لیے استعمال کریں
`$env:AZURE_OPENAI_API_KEY = az keyvault secret show --vault-name $KV_NAME --name openai-api-key --query value -o tsv`.
پہلے `$KV_NAME = azd env get-value AZURE_KEY_VAULT_NAME` مقرر کریں۔

API کلید پرنٹ، commit یا ایشو رپورٹس میں پیسٹ نہ کریں۔ CLI عمل کے
ماحولیاتی متغیرات پڑھتا ہے؛ یہ **نہیں** Key Vault کے سیکرٹس حاصل کرتا یا `.env` فائلیں لوڈ کرتا ہے۔
`config.py` آغاز پر اینڈپوائنٹ، ٹوکن کی حد اور درجۂ حرارت کی توثیق کرتا ہے۔

متوقع آؤٹ پٹ (مواد اور استعمال مختلف ہو سکتے ہیں):

```text
Azure OpenAI Chat Application
Model: gpt-4.1
...
You: Say hello in one sentence.
Assistant: Hello! How can I help you today?
[Tokens: ... | Cost: $...]
```

کمانڈز: `stats` مجموعی اعداد دکھاتا ہے، `clear` گفتگو کی ہسٹری صاف کرتا ہے، اور
`quit`/`exit` سیشن ختم کرتا ہے۔ کوئی `--stream`, `--show-tokens`, `tokens`,
یا `cost` کمانڈز موجود نہیں ہیں۔

## ڈیپلائمنٹ کی تصدیق کریں

اوپر دیے گئے شیل متغیرات لوڈ کرنے کے بعد:

```bash
curl --fail-with-body \
  "${AZURE_OPENAI_ENDPOINT%/}/openai/deployments/${AZURE_OPENAI_MODEL}/chat/completions?api-version=2024-10-21" \
  -H "Content-Type: application/json" \
  -H "api-key: $AZURE_OPENAI_API_KEY" \
  -d '{"messages":[{"role":"user","content":"Say hello!"}],"max_tokens":50}'

az keyvault secret list --vault-name "$KV_NAME" --query "[].name" -o table
```

کامیابی: API HTTP 200 لوٹاتا ہے، جس میں `choices[0].message.content` اور `usage`;
والٹ میں درج ذیل موجود ہوتے ہیں `openai-api-key` اور `openai-endpoint`۔ کامیاب ARM ڈیپلائمنٹ
تنہا انفرنس کی تصدیق نہیں کرتا۔

## فائلیں اور کنفیگریشن

```text
azure.yaml                         # Infrastructure-only AZD project
infra/main.bicep                   # Subscription deployment
infra/main.parameters.json         # Environment, location, principal ID
infra/resources/openai.bicep       # Account + model
infra/resources/keyvault.bicep     # Vault + deploying user's secret access policy
infra/resources/secrets.bicep      # Writes secrets, no key output
src/chat.py                        # Interactive CLI
src/config.py                      # Environment validation
src/requirements.txt               # Python packages
```

فراہم کردہ ماڈل/ورژن/کی گنجائش تبدیل کرنے کے لیے،
`infra/main.bicep` میں ڈیفالٹس میں ترمیم کریں اور چلائیں `azd provision`۔ `AZURE_OPENAI_MODEL` اپنے
شیل میں مقرر کرنے سے صرف ایک **موجودہ ڈیپلائمنٹ کا نام منتخب ہوتا ہے**; یہ کوئی دوسرا ماڈل ڈیپلائے نہیں کرتا۔

| رن ٹائم متغیر | ڈیفالٹ / ماخذ |
|---|---|
| `AZURE_OPENAI_ENDPOINT` | لازمی؛ azd کا غیر خفیہ آؤٹ پٹ |
| `AZURE_OPENAI_API_KEY` | لازمی؛ Key Vault سے حاصل کریں |
| `AZURE_OPENAI_MODEL` | `gpt-4.1`؛ Azure ڈیپلائمنٹ کا نام |
| `AZURE_OPENAI_MAX_TOKENS` | 800 (توثیق کی حد 1–4096) |
| `AZURE_OPENAI_TEMPERATURE` | 0.7 (حد 0–2) |
| `AZURE_OPENAI_INPUT_PRICE_PER_1K` | 0.002 USD؛ غیر کیش شدہ ان پٹ کی مثالی شرح |
| `AZURE_OPENAI_OUTPUT_PRICE_PER_1K` | 0.008 USD؛ آؤٹ پٹ کی مثالی شرح |

## لاگت اور سکیورٹی کی حدود

لاگت کا ڈسپلے ایک **تخمینہ ہے**, Azure کا بل نہیں۔ یہ API ٹوکنز کے
استعمال کو مقررہ شرحوں سے ضرب دیتا ہے اور کیش شدہ ان پٹ کی رعایتوں،
علاقائی/SKU کے فرق، ٹیکس، قیمتوں میں تبدیلی یا ناکام/دوبارہ کوشش کی گئی کالز کو شامل نہیں کرتا۔
دونوں **شرحوں کو** کسی دوسرے ماڈل یا SKU کے لیے تبدیل کریں اور موجودہ قیمتیں دیکھیں:
[Azure OpenAI کی قیمتیں](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/).

مثال کے طور پر، ہر درخواست میں 500 غیر کیش شدہ ان پٹ اور 200 آؤٹ پٹ ٹوکنز کے ساتھ 100 درخواستیں، ڈیفالٹ شرحوں پر
کی لاگت ہوگی `100 × (500/1000 × .002 + 200/1000 × .008) = $0.26`.
Key Vault کے آپریشنز اور/اسٹوریج کے الگ چارجز ہیں۔ کوئی مقررہ $50/ماہانہ
چارج نہیں ہے؛ اس مقامی CLI کے لیے ٹیمپلیٹ میں ہوسٹڈ کمپیوٹنگ بھی شامل نہیں۔

والٹ، ڈیپلائے کرنے والے پرنسپل کے لیے ایک ایکسس پالیسی استعمال کرتا ہے؛ یہ RBAC یا
مینیجڈ شناخت پر مبنی ایپلیکیشن کی مثال نہیں ہے۔ تعلیم کے لیے عوامی اینڈپوائنٹس اور API کلید سے تصدیق
استعمال کیے گئے ہیں۔ اجازتیں محدود کریں اور مناسب شناخت اور/نیٹ ورک
کنٹرولز شامل کریں، اس سے پہلے کہ اسے پروڈکشن کے لیے ڈھالیں۔

## عملی مشقیں

### 1. سیاق کی تصدیق کریں اور اسے ری سیٹ کریں

**شروع کریں:** CLI چلاتے ہوئے۔ **مقصد:** ہسٹری کا مشاہدہ کرنا ہے۔
کہیں، “لفظ cedar یاد رکھیں،” پھر پوچھیں، “میں نے آپ سے کون سا لفظ یاد رکھنے کو کہا تھا؟”
چلائیں `stats`؛ دو کامیاب باریوں میں تبادلہ کیے گئے پیغامات کی تعداد دو ہونی چاہیے۔
چلائیں `clear` اور `stats`؛ تبادلہ کیے گئے پیغامات کی تعداد صفر ہونی چاہیے (ٹوکن کی مجموعی تعداد برقرار رہتی ہے).
ماڈل کے عین الفاظ کا تعین نہیں کیا جا سکتا۔

### 2. جواب کی حد تبدیل کریں

**شروع کریں:** CLI سے باہر نکلیں، مگر وہی شیل برقرار رکھیں۔
چلائیں `export AZURE_OPENAI_MAX_TOKENS=100`، دوبارہ شروع کریں `python src/chat.py`، اور پوچھیں
azd کی مختصر وضاحت۔ تصدیق کریں کہ بینر میں 100 دکھایا گیا ہے۔
بحال کرنے کے لیے چلائیں `unset AZURE_OPENAI_MAX_TOKENS`۔ جواب کی چھوٹی حد پہلے سے
بھیجے گئے ہسٹری ٹوکنز کو کم نہیں کرتی۔

### عام مسائل

- **ماحولیاتی متغیرات موجود نہیں:** فراہم کرنے کے عمل سے شیل کی قدریں برآمد نہیں ہوتیں؛
  برآمد کرنے کے مراحل دہرائیں۔ نئے ٹرمینل میں انہیں دوبارہ درکار ہوگا۔
- **Key Vault پڑھتے ہوئے 403:** Azure CLI کی سبسکرپشن/لاگ اِن اور والٹ کی ایکسس پالیسی میں پرنسپل کی تصدیق کریں۔
  پالیسی کی تبدیلیاں لاگو ہونے میں وقت لگ سکتا ہے۔
- **انفرنس میں 404:** ڈیپلائمنٹ کا نام، اینڈپوائنٹ اور ڈیپلائمنٹ کی حالت دیکھیں۔
- **انفرنس میں 429:** ریٹ لمٹس ری سیٹ ہونے تک انتظار کریں؛ علاقائی ماڈل کوٹے کی تصدیق کریں۔
  CLI ناکام باریوں کو ہسٹری سے ہٹا دیتا ہے تاکہ دوبارہ کوشش کرنے سے وہ دہرائی نہ جائیں۔
- **سیاق کی لمبائی:** یہ نمونہ طویل گفتگوؤں کو مختصر نہیں کرتا؛ استعمال کریں `clear`.
- **ماڈل دستیاب نہیں/ریٹائرڈ:** ماڈل کی موجودہ دستیابی دیکھیں اور
  ماڈل/ورژن/SKU کو ایک ساتھ اپ ڈیٹ کریں؛ API ورژن اور ماڈل ورژن الگ ترتیبات ہیں۔

## صفائی اور اگلے مراحل

```bash
azd down
unset AZURE_OPENAI_API_KEY
```

Key Vault کی سافٹ ڈیلیٹ برقرار رکھنے کی مدت سات دن ہے؛ اسے مستقل طور پر حذف کرنے کے لیے الگ اجازتیں درکار ہیں۔
کوئی ٹیسٹ سوٹ commit نہیں کیا گیا؛ غیر موجود `pytest tests/` کمانڈ نہ چلائیں۔
کوڈ میں توسیع کرنے سے پہلے API کے لیے mock ٹیسٹ شامل کریں۔

[کنٹینر کی مثالیں](../../../../examples/container-app) · [ریٹیل آرکیٹیکچر کا خاکہ](../retail-scenario.md) ·
[کورس کا ہوم پیج](../../README.md) · [مسئلے کی اطلاع دیں](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->