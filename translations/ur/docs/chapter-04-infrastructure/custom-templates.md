# اپنا azd ٹیمپلیٹ خود بنائیں

**باب کی نیویگیشن:**
- **📚 کورس کا مرکزی صفحہ**: [ابتدائی افراد کے لیے AZD](../../README.md)
- **📖 موجودہ باب**: باب 4 - انفراسٹرکچر بطور کوڈ اور تعیناتی
- **⬅️ پچھلا**: [تعیناتی گائیڈ](deployment-guide.md)
- **🚀 اگلا باب**: [باب 5: ملٹی ایجنٹ حل](../chapter-05-multi-agent/README.md)

> اس تاریخ تک جائزہ لیا گیا `azd 1.37.2` (نومبر 2026)۔ یہ ایک **ٹیمپلیٹ بنانے کا مرحلہ وار طریقۂ کار ہے، جس میں فائلوں کے صرف کچھ حصے شامل ہیں**, مکمل ٹیمپلیٹ نہیں: آپ کو تعیناتی سے پہلے ایپلیکیشن کوڈ اور `modules/web.bicep` اس کے ماحول، رجسٹری، کنٹینر ایپ اور آؤٹ پٹس فراہم کرنا ہوں گے۔ اس جائزے کے دوران Azure کی پروویژننگ نہیں کی گئی۔

## تعارف

اب تک آپ نے *استعمال کیے ہیں* ٹیمپلیٹس جن میں `azd init --template <name>`۔ لیکن جب آپ کے پاس اپنی ٹیم کا پسندیدہ پروجیکٹ لے آؤٹ ہو—مثلاً Cosmos DB اور مناسب مانیٹرنگ والی کنٹینر ایپ—تو آپ اسے اپنے قابلِ استعمالِ بار بار ٹیمپلیٹ میں تبدیل کرنا چاہیں گے۔ ٹیمپلیٹ بس ایک Git ریپوزٹری ہے جس کی ساخت متوقع ہوتی ہے اور جسے azd پڑھ سکتا ہے۔ یہ سبق آپ کو دکھاتا ہے کہ اسے ابتدا سے کیسے بنائیں، آزمائیں اور (اختیاری طور پر) کمیونٹی گیلری میں شائع کریں۔

## سیکھنے کے اہداف

اس سبق کے اختتام تک آپ:
- سمجھ سکیں گے کہ کسی فولڈر کو "azd ٹیمپلیٹ" کیا بناتا ہے
- ضروری فائلوں اور فولڈر لے آؤٹ سے واقف ہوں گے
- شامل کر سکیں گے `azure.yaml` اور `infra/` جسے دوسرے لوگ دوبارہ استعمال کر سکیں
- شیئر کرنے سے پہلے اپنے ٹیمپلیٹ کو مقامی طور پر آزمائیں گے
- اسے شائع کریں گے اور (اختیاری طور پر) اسے Awesome AZD میں جمع کرائیں گے

## سیکھنے کے نتائج

اس سبق کو مکمل کرنے کے بعد آپ یہ کر سکیں گے:
- ایک نئی ٹیمپلیٹ ریپوزٹری کا بنیادی ڈھانچا تیار کرنا
- انفراسٹرکچر کو پیرامیٹرائز کرنا تاکہ یہ کسی بھی سبسکرپشن میں کام کرے
- ٹیمپلیٹ کی توثیق کرنا، اس کے ساتھ `azd init` اور `azd up`
- کمیونٹی گیلری کے لیے درکار میٹا ڈیٹا شامل کرنا

---

## ٹیمپلیٹ دراصل ہوتا کیا ہے؟

azd ٹیمپلیٹ ایک **Git ریپوزٹری** ہے جس میں کم از کم یہ شامل ہو:

| فائل / فولڈر | مقصد | ضروری؟ |
|---------------|---------|-----------|
| `azure.yaml` | سروسز، ہوسٹس اور انفرا پرووائیڈر کی وضاحت کرتا ہے | ✅ ہاں |
| `infra/` | Bicep یا Terraform پروویژننگ کی تعریفیں | اس واضح IaC مثال کے لیے ضروری؛ خودکار طور پر تیار کردہ انفراسٹرکچر والے پروجیکٹس اسے چھوڑ سکتے ہیں |
| `src/` (یا آپ کا کوڈ) | وہ ایپلیکیشن کوڈ جسے azd تعینات کرتا ہے | سورس پر مبنی سروسز کے لیے ضروری؛ ہر ٹیمپلیٹ میں ایپلیکیشن کوڈ نہیں ہوتا |
| `README.md` | ٹیمپلیٹ استعمال کرنے کا طریقہ | ✅ پُرزور سفارش کی جاتی ہے |
| `.azdo/` یا `.github/` | CI/CD پائپ لائن کی تعریفیں | اختیاری |
| `.devcontainer/` | دوبارہ تیار کیا جا سکنے والا ڈیولپمنٹ ماحول | اختیاری |
| `azure.yaml` `metadata` | ٹیمپلیٹ کی شناخت/ٹیلیمیٹری کی معلومات | تجویز کردہ؛ Git ریپوزٹری شائع کرنے کے لیے اس کی ضرورت نہیں |

اس میں کوئی جادو نہیں: جب آپ چلاتے ہیں `azd init --template you/your-repo`, تو azd ریپو کو کلون کرتا ہے اور پڑھتا ہے `azure.yaml`.

---

## مرحلہ 1: ریپوزٹری کا بنیادی ڈھانچا تیار کریں

فولڈر کا ڈھانچا خود بنائیں یا کسی سادہ ٹیمپلیٹ سے آغاز کرکے اس میں ترمیم کریں:

```bash
mkdir my-azd-template && cd my-azd-template
git init

# Create the standard layout
mkdir -p src infra
```

ایک عام مکمل لے آؤٹ کچھ یوں ہوتا ہے:

```
my-azd-template/
├── azure.yaml              # ← template definition
├── README.md               # ← how to use it
├── infra/
│   ├── main.bicep          # entry point
│   ├── main.parameters.json
│   └── modules/
│       └── web.bicep
├── src/
│   └── app/                # your application code
└── .github/
    └── workflows/
        └── azure-dev.yml   # optional CI/CD
```

---

## مرحلہ 2: لکھیں `azure.yaml`

یہ ٹیمپلیٹ کا مرکزی حصہ ہے۔ یہ azd کو بتاتا ہے کہ کیا تعینات کرنا ہے اور کیسے:

```yaml
# azure.yaml
# yaml-language-server: $schema=https://raw.githubusercontent.com/Azure/azure-dev/main/schemas/v1.0/azure.yaml.json
name: my-azd-template
metadata:
  template: my-azd-template@1.0.0   # name@version — used by the gallery and telemetry
infra:
  provider: bicep                   # built-in alternative: terraform
  path: infra
services:
  web:
    project: ./src/app
    language: js                    # js | python | dotnet | java | go
    host: containerapp              # appservice | containerapp | function | aks | staticwebapp
```

> یہ `metadata.template` فیلڈ ہے جسے گیلری کی ٹیلیمیٹری استعمال کی تعداد شمار کرنے کے لیے استعمال کرتی ہے۔ اس `name@version` اصول کے مطابق چلیں۔

---

## مرحلہ 3: انفراسٹرکچر کو پیرامیٹرائز کریں

ایک *دوبارہ قابلِ استعمال* ٹیمپلیٹ کا سب سے اہم اصول: **نام، ریجنز یا سبسکرپشن سے مخصوص اقدار کو کوڈ میں کبھی مستقل نہ لکھیں.** پیرامیٹرز اور resource token پیٹرن استعمال کریں تاکہ یہی ٹیمپلیٹ کسی بھی شخص کی سبسکرپشن میں کام کرے۔

```bicep
// infra/main.bicep
targetScope = 'subscription'

@minLength(1)
@description('Primary location for all resources')
param location string

@minLength(1)
@maxLength(64)
@description('Name of the environment (used to generate resource names)')
param environmentName string

// Generate globally-unique, stable names from the environment + subscription
var resourceToken = uniqueString(subscription().id, environmentName, location)
var tags = { 'azd-env-name': environmentName }

resource rg 'Microsoft.Resources/resourceGroups@2021-04-01' = {
  name: 'rg-${environmentName}'
  location: location
  tags: tags
}

module web 'modules/web.bicep' = {
  name: 'web'
  scope: rg
  params: {
    name: 'app-${resourceToken}'
    location: location
    tags: tags
  }
}

output SERVICE_WEB_ENDPOINT_URL string = web.outputs.uri
```

دو چیزیں اس ٹیمپلیٹ کو استعمال کے لیے موزوں بناتی ہیں:

1. **`azd-env-name` ٹیگ** — azd اسے ہر ماحول کے وسائل کی نگرانی اور صفائی کے لیے استعمال کرتا ہے۔
2. **`uniqueString(...)` resource token** — تصادم کے امکانات کم کرنے کے لیے ایک مستحکم ہیش لاحقہ بناتا ہے؛ یہ عالمی سطح پر منفرد ہونے کی ضمانت نہیں۔

غائب `modules/web.bicep` کو قبول کرنا لازم ہے `name`, `location`, اور `tags`, کنٹینر ایپس کا ماحول پروویژن کرے/رجسٹری اور ایپ، ایپ پر یہ ٹیگ لگائے `azd-service-name: web`, اور برآمد کرے `uri`۔ اسے منتخب کردہ build/اور deploy کے طریقۂ کار کے لیے درکار رجسٹری کی اقدار بھی فراہم کرنی چاہئیں (مثلاً `AZURE_CONTAINER_REGISTRY_ENDPOINT` روٹ ماڈیول سے)۔ صرف endpoint آؤٹ پٹ دینے سے سروس کی دریافت، ایپلیکیشن کی ترتیبات یا رجسٹری کی توثیق خودکار طور پر منسلک نہیں ہوتیں۔

ایسی مماثل پیرامیٹرز فائل فراہم کریں جو ماحول سے azd کے داخل کردہ اقدار پڑھے:

درج ذیل کو اس نام سے محفوظ کریں `infra/main.parameters.json`:

```json
{
  "$schema": "https://schema.management.azure.com/schemas/2019-04-01/deploymentParameters.json#",
  "contentVersion": "1.0.0.0",
  "parameters": {
    "environmentName": { "value": "${AZURE_ENV_NAME}" },
    "location": { "value": "${AZURE_LOCATION}" }
  }
}
```

azd خودکار طور پر `${AZURE_ENV_NAME}` اور `${AZURE_LOCATION}` کو موجودہ ماحول سے بدل دیتا ہے۔

---

## مرحلہ 4: اپنے ٹیمپلیٹ کو مقامی طور پر آزمائیں

شیئر کرنے سے پہلے، صاف حالت سے ثابت کریں کہ ٹیمپلیٹ کام کرتا ہے۔

**مقامی فولڈر سے آزمائیں** (Git پر push کرنے کی ضرورت نہیں):

```bash
# From an empty directory, initialize using your local template path
mkdir /tmp/test-run && cd /tmp/test-run
azd init --template /path/to/my-azd-template .

# Provision + deploy end to end
azd auth login
azd up
```

**پھر اسے ختم کرنے کا عمل آزمائیں**—اچھا ٹیمپلیٹ ہر چیز کو مکمل طور پر صاف کرتا ہے:

```bash
azd down --force --purge
```

اگر `azd down` وسائل باقی چھوڑتا ہے تو ماحول کی/resource group کی دریافت، بیرونی/مشترکہ وسائل، اجازتوں، لاکس اور purge protection کو چیک کریں۔ `--purge` مقامی `.azure/` حالت کو حذف نہیں کرتا۔

> **مشورہ:** تمام غائب فائلیں فراہم کرنے کے بعد، پہلے `azd provision --preview` چلائیں۔ preview سے پہلے hooks کا معائنہ کریں کیونکہ وہ ایسے کمانڈ چلا سکتے ہیں جن کے ضمنی اثرات ہوں۔ Preview نہ قیمت کا تخمینہ ہے، نہ اس بات کی ضمانت کہ پروویژننگ کامیاب ہوگی۔

---

## مرحلہ 5: ٹیمپلیٹ شائع کریں

ریپوزٹری کو GitHub پر push کریں (اگر آپ چاہتے ہیں کہ دوسرے اسے استعمال کریں تو اسے عوامی رکھیں):

```bash
# Return to the SOURCE template folder, not /tmp/test-run.
# Review .gitignore and staged content; never commit .azure/ or secrets.
git add azure.yaml infra src README.md .gitignore
git commit -m "Add reusable azd template"
gh repo create my-azd-template --public --source=. --push
```

اب کوئی بھی اسے استعمال کر سکتا ہے:

```bash
azd init --template your-github-username/my-azd-template .
```

---

## مرحلہ 6 (اختیاری): Awesome AZD میں جمع کرائیں

یہ [Awesome AZD گیلری](https://azure.github.io/awesome-azd/) کمیونٹی کے ٹیمپلیٹس کی فہرست دیتی ہے۔ فہرست میں شامل ہونے کے لیے آپ کے ریپو میں یہ ہونا چاہیے:

- ✅ ایک واضح `README.md` جس میں پیشگی تقاضے، آرکیٹیکچر ڈایاگرام اور لاگت سے متعلق نوٹس ہوں
- ✅ ایک فعال `azure.yaml` جس میں `metadata.template`
- ✅ ایسا انفراسٹرکچر جو نئی سبسکرپشن میں آسانی سے پروویژن ہو
- ✅ ایک `LICENSE` فائل
- ✅ (تجویز کردہ) ایک `.devcontainer/` ون کلک Codespaces کے لیے

گیلری کی ڈیٹا فائل میں اپنا ٹیمپلیٹ شامل کرنے کی pull request کھول کر جمع کرائیں، اور [Awesome AZD ریپوزٹری](https://github.com/Azure/awesome-azd).

---

## عام مسائل

| مسئلہ | حل |
|---------|-----|
| وسائل کے نام کوڈ میں مستقل لکھے ہوئے ہیں | استعمال کریں `uniqueString()` resource token |
| `azd down` وسائل باقی چھوڑتا ہے | ہر وسیلے پر ٹیگ لگائیں (یا resource group پر) کے ساتھ `azd-env-name` |
| ٹیمپلیٹ آپ کے لیے کام کرتا ہے، دوسروں کے لیے ناکام ہو جاتا ہے | سبسکرپشن IDs، ٹیننٹ IDs اور ریجن سے متعلق مفروضے ہٹا دیں |
| آؤٹ پٹس ایپ سے منسلک نہیں | مطابقت رکھیں `azd-service-name`/`resourceName` تعیناتی کے لیے، اور آؤٹ پٹس کو ایپ کی ترتیبات سے واضح طور پر منسلک کریں |
| گیلری میں جمع کرانے کی درخواست مسترد ہو گئی | شامل کریں `README.md`, `LICENSE`, اور `metadata.template` |

---

## خلاصہ

- ٹیمپلیٹ بس ایک Git ریپو ہے جس میں `azure.yaml`, `infra/`, اور آپ کا کوڈ ہوتا ہے۔
- ہر چیز کو پیرامیٹرائز کریں—نام، ریجنز اور IDs—تاکہ یہ کہیں بھی چل سکے۔
- وسائل پر ہمیشہ `azd-env-name` کے ساتھ ٹیگ لگائیں تاکہ `azd down` کام کرے۔
- شائع کرنے سے پہلے مقامی طور پر `azd init --template <local-path>` کے ساتھ آزمائیں۔
- Awesome AZD میں جمع کرانے کے لیے میٹا ڈیٹا اور README شامل کریں۔

---

## 🔗 نیویگیشن

| سمت | وسیلہ |
|-----------|----------|
| **پچھلا** | [تعیناتی گائیڈ](deployment-guide.md) |
| **باب کا مرکزی صفحہ** | [باب 4: انفراسٹرکچر بطور کوڈ](README.md) |
| **اگلا باب** | [باب 5: ملٹی ایجنٹ حل](../chapter-05-multi-agent/README.md) |

## 📖 متعلقہ وسائل

- [وسائل کی پروویژننگ](provisioning.md)
- [Awesome AZD گیلری](https://azure.github.io/awesome-azd/)
- [azd ٹیمپلیٹ کی سرکاری دستاویزات](https://learn.microsoft.com/azure/developer/azure-developer-cli/make-azd-compatible)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->