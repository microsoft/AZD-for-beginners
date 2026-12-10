# Microsoft Foundry کا AZD کے ساتھ انضمام

**ابواب کی نیویگیشن:**
- **📚 کورس کا مرکزی صفحہ**: [ابتدائی افراد کے لیے AZD](../../README.md)
- **📖 موجودہ باب**: باب 2 - AI کو اولیت دینے والی ترقی
- **⬅️ پچھلا باب**: [باب 1: آپ کا پہلا پروجیکٹ](../chapter-01-foundation/first-project.md)
- **➡️ اگلا**: [AI ایجنٹس](agents.md)
- **🚀 اگلا باب**: [باب 3: کنفیگریشن](../chapter-03-configuration/configuration.md)

## جائزہ

یہ گائیڈ دکھاتی ہے کہ Microsoft Foundry کی خدمات کو Azure Developer CLI کے ساتھ کیسے مربوط کیا جائے (AZD) تاکہ AI ایپلیکیشنز کی تعیناتی آسان ہو۔ Microsoft Foundry، AI ایپلیکیشنز بنانے، تعینات کرنے اور ان کا نظم کرنے کے لیے ایک جامع پلیٹ فارم فراہم کرتا ہے، جبکہ AZD انفراسٹرکچر اور تعیناتی کا عمل آسان بناتا ہے۔

## Microsoft Foundry کیا ہے؟

Microsoft Foundry، AI کی ترقی کے لیے Microsoft کا متحد پلیٹ فارم ہے، جس میں شامل ہیں:

- **ماڈل کیٹلاگ**: جدید ترین AI ماڈلز تک رسائی
- **Prompt Flow**: AI ورک فلو کے لیے بصری ڈیزائنر
- **Microsoft Foundry پورٹل**: AI ایپلیکیشنز کے لیے مربوط ترقیاتی ماحول
- **تعیناتی کے اختیارات**: ہوسٹنگ اور اسکیلنگ کے متعدد اختیارات
- **حفاظت اور سیکیورٹی**: ذمہ دار AI کی بلٹ اِن خصوصیات

## AZD اور Microsoft Foundry: ساتھ مل کر بہتر

| خصوصیت | Microsoft Foundry | AZD انضمام کا فائدہ |
|---------|-----------------|------------------------|
| **ماڈل کی تعیناتی** | پورٹل سے دستی تعیناتی | خودکار، بار بار دہرائی جا سکنے والی تعیناتیاں |
| **انفراسٹرکچر** | پروجیکٹ اور وسائل کی کنفیگریشن | آغاز کریں `azure.yaml`سے؛ ضرورت پڑنے پر Bicep یا Terraform برآمد کریں |
| **ماحول کا انتظام** | ایک ماحول پر توجہ | متعدد ماحول (dev/staging/prod) |
| **CI/CD کا انضمام** | تعیناتی اور جانچ کی خدمات | GitHub Actions یا Azure DevOps میں کنفیگریشن دوبارہ استعمال کریں |
| **لاگت کا انتظام** | بنیادی نگرانی | ماحول کے مطابق لاگت کی بہتری |

## پیشگی تقاضے

- مناسب اجازتوں کے ساتھ Azure سبسکرپشن
- GA Foundry ورک فلو کے لیے Azure Developer CLI 1.37.0 یا بعد کا ورژن
- Microsoft Foundry Models کی خدمات تک رسائی
- Microsoft Foundry سے بنیادی واقفیت

> **Foundry GA اپ ڈیٹ (2026-11-09):** ایکسٹینشن بنڈل `microsoft.foundry` ورژن 1.0 اور عمومی دستیابی تک پہنچا، بتاریخ [5 نومبر 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)۔ ذیل کی عملی رہنمائی اس اعلان اور منسلک Microsoft Learn کوئیک اسٹارٹ کی پیروی کرتی ہے۔ یہ دستاویزات کا جائزہ ہے، لائیو تعیناتی کی توثیق نہیں۔ اختیاری پیش نظارہ خصوصیات اور آزادانہ جاری کردہ ایکسٹینشنز کی اپنی اجراء کی حیثیت برقرار رہتی ہے۔

**سیکھنے کے نتائج:** GA بنڈل انسٹال کریں، ایجنٹ کے اس حصے کا جائزہ لیں: `azure.yaml`، مقامی اور تعینات شدہ جوابات کا موازنہ کریں، اور جانچ، CI/CD اور صفائی کی حدود واضح کریں۔ ایجنٹ کی مرحلہ وار تعیناتی کے لیے [ہوسٹڈ ایجنٹ کی عملی رہنمائی](#hosted-agent-walkthrough-ga)دیکھیں۔ ذیل کے ریسورس حصوں میں انضمام کے دوسرے طریقے شامل ہیں۔

## انضمام کے بنیادی طریقے

**مثالوں کا دائرہ کار:** نیچے دیا گیا Bicep مثال کے طور پر ریسورس حصوں پر مشتمل ہے، مکمل قابلِ تعیناتی ٹیمپلیٹ نہیں۔ اسے شامل کرنے والے ٹیمپلیٹ میں نام، `location`، حوالہ شدہ وسائل، شناختیں، آؤٹ پٹس اور ایپلیکیشن ہوسٹنگ متعین ہونا ضروری ہے۔ قابلِ اجرا نقطہ آغاز کے لیے منسلک نمونہ استعمال کریں۔ Bash کی مثالوں کے لیے اس سے الگ Azure CLI کی توثیق درکار ہے: `azd auth login`.

### طریقہ 1: Microsoft Foundry Models کا انضمام

**استعمال کا معاملہ**: Microsoft Foundry میں Azure OpenAI ماڈلز کے ساتھ چیٹ ایپلیکیشنز تعینات کریں

```yaml
# azure.yaml
name: ai-chat-app
services:
  api:
    project: ./api
    host: containerapp
    env:
      AZURE_OPENAI_ENDPOINT: ${AZURE_OPENAI_ENDPOINT}
```

**انفراسٹرکچر (main.bicep):**
```bicep
// Microsoft Foundry Models Account
resource openAIAccount 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: openAIAccountName
  location: location
  kind: 'OpenAI'
  sku: {
    name: 'S0'
  }
  properties: {
    customSubDomainName: openAIAccountName
    disableLocalAuth: true
  }
}

// Deploy GPT model
resource gptDeployment 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAIAccount
  name: 'gpt-4.1-mini'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'gpt-4.1-mini'
      version: '2025-04-14'
    }
  }
  sku: {
    name: 'Standard'
    capacity: 30 // 30,000 TPM for this text-model deployment type
  }
}
```

کال کرنے والے کے لیے منسلک managed identity اور یہ درکار ہے: `Cognitive Services OpenAI User` ، اکاؤنٹ کے دائرے میں؛ کیز غیر فعال کرنے سے رسائی نہیں ملتی۔ تعیناتی سے پہلے خطے/ماڈل/SKU کی دستیابی اور کوٹا کی تصدیق کریں۔

### طریقہ 2: AI Search اور RAG کا انضمام

**استعمال کا معاملہ**: بازیافت سے بہتر کردہ تخلیق (RAG) کی ایپلیکیشنز تعینات کریں

```bicep
// Azure AI Search
resource searchService 'Microsoft.Search/searchServices@2023-11-01' = {
  name: searchServiceName
  location: location
  sku: {
    name: 'basic'
  }
  properties: {
    replicaCount: 1
    partitionCount: 1
    hostingMode: 'default'
  }
}

```

اس انضمام کے لیے کوئی `Microsoft.Search/searchServices/dataConnections` ARM ریسورس نہیں ہے۔ معاون Search ڈیٹا پلین APIs کے ذریعے Search انڈیکس، ڈیٹا سورس، انڈیکسر/اسکل سیٹ یا ویکٹرائزر کنفیگر کریں۔ اگر Search کسی ایمبیڈنگ ماڈل کو کال کرے تو اس کی managed identity فعال کریں، متعلقہ ماڈل رول دیں، اور اس کی ایمبیڈنگ اسکل/ویکٹرائزر کنفیگر کریں۔ دیکھیں [مربوط ویکٹرائزیشن](https://learn.microsoft.com/azure/search/vector-search-integrated-vectorization).

### طریقہ 3: Document Intelligence کا انضمام

**استعمال کا معاملہ**: دستاویزات کی پروسیسنگ اور تجزیے کے ورک فلو

```bicep
// Document Intelligence service
resource documentIntelligence 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: documentIntelligenceName
  location: location
  kind: 'FormRecognizer'
  sku: {
    name: 'S0'
  }
  properties: {
    customSubDomainName: documentIntelligenceName
  }
}

// Storage for document processing
resource storageAccount 'Microsoft.Storage/storageAccounts@2023-01-01' = {
  name: storageAccountName
  location: location
  sku: {
    name: 'Standard_LRS'
  }
  kind: 'StorageV2'
  properties: {
    accessTier: 'Hot'
    allowBlobPublicAccess: false
  }
}
```

## 🔧 کنفیگریشن کے طریقے

### ماحولیاتی متغیرات کی ترتیب

دستاویزی AZD سیٹنگز کے علاوہ، مثلاً `AZURE_LOCATION`، یہ **حسبِ ضرورت ٹیمپلیٹ ان پٹ کے نام ہیں**. ان کا کوئی اثر نہیں ہوتا جب تک ٹیمپلیٹ/ایپلیکیشن انہیں پیرامیٹر اور ہوسٹ کے ماحولیاتی میپنگز کے ذریعے استعمال نہ کرے۔ اس کے لیے `azure-search-openai-demo`، اس کے اصل نام استعمال کریں، مثلاً `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY` اور `AZURE_SEARCH_SERVICE_SKU` ۔ ماڈل کی گنجائش، اکاؤنٹ SKU نہیں ہے۔

**پروڈکشن کنفیگریشن:**
```bash
# Core AI services
azd env set AZURE_OPENAI_ENDPOINT "https://your-openai.openai.azure.com/"
azd env set AZURE_SEARCH_ENDPOINT "https://your-search.search.windows.net"
azd env set AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT "https://your-formrec.cognitiveservices.azure.com/"

# Model configurations
azd env set AZURE_OPENAI_MODEL "gpt-4.1-mini"
azd env set AZURE_OPENAI_EMBEDDING_MODEL "text-embedding-3-large"

# Performance settings
azd env set AZURE_OPENAI_CAPACITY 30
azd env set AZURE_SEARCH_SKU "standard"
```

**ڈویلپمنٹ کنفیگریشن:**
```bash
# Cost-optimized settings for development
azd env set AZURE_OPENAI_CAPACITY 10
azd env set AZURE_SEARCH_SKU "basic"
azd env set AZURE_DOCUMENT_INTELLIGENCE_SKU "F0"  # Free tier
```

### Key Vault کے ساتھ محفوظ کنفیگریشن

مقامی کلید کی توثیق غیر فعال رکھ کر Entra ID کو ترجیح دیں۔ درج ذیل صرف ایک **پرانا کلید پر مبنی توثیقی متبادل** ہے، ان ایپلیکیشنز کے لیے جنہیں کلیدیں درکار ہیں: اس کے لیے کلید کی توثیق فعال رکھنے والا اکاؤنٹ، ہوسٹ سے منسلک ایپلیکیشن کی شناخت، اور فعال Key Vault رسائی/نیٹ ورکنگ درکار ہے۔ کلید حاصل کرنے کو اس کے ساتھ ملا کر `disableLocalAuth: true` کلید پر مبنی کالز کے کام کرنے کی توقع نہ رکھیں۔

```bicep
// Key Vault for secrets
resource keyVault 'Microsoft.KeyVault/vaults@2023-02-01' = {
  name: keyVaultName
  location: location
  properties: {
    tenantId: tenant().tenantId
    enableRbacAuthorization: false // This fragment deliberately uses access policies
    sku: {
      family: 'A'
      name: 'standard'
    }
    accessPolicies: [
      {
        tenantId: tenant().tenantId
        objectId: webAppIdentity.properties.principalId
        permissions: {
          secrets: ['get']
        }
      }
    ]
  }
}

// Store OpenAI key securely
resource openAIKeySecret 'Microsoft.KeyVault/vaults/secrets@2023-02-01' = {
  parent: keyVault
  name: 'openai-api-key'
  properties: {
    value: openAIAccount.listKeys().key1
  }
}
```

## تعیناتی کے ورک فلو

### Foundry کے لیے AZD ایکسٹینشنز

GA ورک فلو کے لیے بنیادی ایکسٹینشنز ایک ایک کرکے جمع کرنے کے بجائے `microsoft.foundry` بنڈل انسٹال کریں:

```bash
# Check the core CLI, then sign in and install the GA bundle
azd version
azd auth login
azd ext install microsoft.foundry

# Verify installation and update the bundle when needed
azd ext list --installed
azd ext upgrade microsoft.foundry
```

بنڈل agents، connections، inspector، projects، routines، skills اور toolboxes انسٹال کرتا ہے۔ یہ `microsoft.foundry` کمانڈ گروپ شامل نہیں کرتا۔ evaluations، datasets، fine-tuning اور custom models ضرورت پڑنے پر الگ انسٹال کیے جاتے ہیں۔ دیکھیں [ایکسٹینشن پیکیجنگ کا حوالہ](https://learn.microsoft.com/azure/foundry/agents/how-to/install-cli-foundry-extensions).

### ہوسٹڈ ایجنٹ کی عملی رہنمائی (GA)

ایک **ہوسٹڈ ایجنٹ** آپ کا ایجنٹ کوڈ Foundry کے زیر انتظام کمپیوٹ پر چلاتا ہے۔ اس مشق میں اپ اسٹریم بنیادی Python Agent Framework Responses API نمونہ استعمال ہوتا ہے، دوسرے اسباق میں موجود کلاسک Agent Service SDK کے حصے نہیں۔

#### 1. تیاری اور آغاز

اس کورس کے چیک آؤٹ سے باہر ایک خالی ڈائریکٹری استعمال کریں۔ Python 3.13 یا بعد کا ورژن اور تازہ [uv ریلیز](https://docs.astral.sh/uv/getting-started/installation/)انسٹال کریں۔ الگ سے انسٹال کردہ uv میں یہ استعمال کیا جا سکتا ہے: `uv self update`۔ وسائل فراہم کرنے سے پہلے [ہوسٹڈ ایجنٹ کی اجازتیں](https://learn.microsoft.com/azure/foundry/agents/concepts/hosted-agent-permissions)، ماڈل کی دستیابی اور اپنی سبسکرپشن اور خطے کا کوٹا چیک کریں۔ Azure وسائل اور مقامی ماڈل کالز پر اخراجات آتے ہیں۔

مکمل کریں `azd auth login` اور اوپر دی گئی بنڈل کی تنصیب۔ مقامی نمونہ کوڈ استعمال کرتا ہے `DefaultAzureCredential`؛ اگر Azure CLI اسناد استعمال کر رہے ہیں تو اس سے سائن ان کریں: `az login` ، وہی اکاؤنٹ اور ٹیننٹ استعمال کرتے ہوئے جو AZD میں ہے۔ صرف AZD میں سائن ان کرنا Azure CLI میں سائن ان کرنا نہیں ہے۔

Bash یا PowerShell میں یہ ایک سطری کمانڈ چلائیں:

```text
azd ai agent init --template https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml --deploy-mode code --src .
```

نیا یا موجودہ Foundry پروجیکٹ اور مطلوبہ سبسکرپشن اور خطہ منتخب کریں۔ ماڈل کی تعیناتی دوبارہ استعمال کرنے کے لیے `--model-deployment <existing-deployment-name>` ابتدائی کمانڈ میں شامل کریں **اسے چلانے سے پہلے**, اور موجودہ پروجیکٹ منتخب کریں۔ باقی کمانڈز کے لیے اس ڈائریکٹری میں رہیں جس میں تیار کردہ `azure.yaml` موجود ہے۔

#### 2. تعیناتی کی تعریف کا جائزہ لیں

کھولیں `azure.yaml` اور ان سیٹنگز کو تلاش کریں، ماخذ: [اپ اسٹریم نمونہ](https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml):

| سیٹنگ | کیا چیک کرنا ہے |
|---------|---------------|
| `host: azure.ai.project` اور `deployments` | مطلوبہ Foundry پروجیکٹ اور ماڈل کا نام، ورژن، تعیناتی SKU اور گنجائش |
| `host: azure.ai.agent` اور `project` | ہوسٹڈ ایجنٹ اور اس کے سورس پر مشتمل ڈائریکٹری |
| `codeConfiguration` | Python رن ٹائم اور انٹری پوائنٹ؛ جائزہ شدہ نمونہ استعمال کرتا ہے `python_3_13` اور `main.py` |
| `uses` | Foundry پروجیکٹ سروس پر انحصار |
| `container.resources` | CPU اور میموری کی تخصیص، اگرچہ کوڈ دور سے بنایا جاتا ہے |
| `env` | ماڈل کی تعیناتی کی میپنگ اور `PYTHONNOUSERSITE: "1"` تاکہ user-site پیکیج لوڈنگ غیر فعال ہو |
| `infra.provider` | `microsoft.foundry`، جو مطلوبہ انفراسٹرکچر تیار کرتا ہے |

جائزہ شدہ `azure.yaml` اور ایجنٹ کوڈ ایک ساتھ commit کریں۔ آغاز کے لیے ہاتھ سے لکھا ہوا انفراسٹرکچر ضروری نہیں؛ جب قابلِ ترمیم پروویژننگ فائلیں درکار ہوں تو [انفراسٹرکچر برآمد کرنے کی رہنمائی](https://learn.microsoft.com/azure/foundry/agents/concepts/cli-infrastructure) پر Bicep یا Terraform کے لیے عمل کریں اور استعمال جاری رکھیں `azd provision`۔ اسناد یا `.azure/` ماحول کی حالت commit نہ کریں۔

#### 3. وسائل فراہم کریں اور مقامی جانچ کریں

```bash
azd provision
azd ai agent run
```

وسائل کی فراہمی کے دوران غیر موجود ماڈل تعیناتیاں بن سکتی ہیں، **حتیٰ کہ دوبارہ استعمال شدہ پروجیکٹ میں بھی**. ماڈل کے پرامپٹس کا جائزہ لیں اور دستیاب آن لائن تعیناتی کی قسم منتخب کریں، مثلاً Global Standard یا Data Zone Standard؛ کوٹا اور علاقائی معاونت مختلف ہوتی ہے۔

مقامی اجرا انحصار تیار کرتا اور کھولتا ہے **Agent Inspector**, جہاں آپ درخواستوں، جوابات اور ٹول/ماڈل کی سرگرمی کا معائنہ کر سکتے ہیں۔ اسے چلتا رہنے دیں اور اسی پروجیکٹ ڈائریکٹری میں دوسرا ٹرمینل کھولیں:

```bash
azd ai agent invoke --local "Explain one benefit of keeping agent deployment settings with application code."
```

**جانچ کا مرحلہ:** تصدیق کریں کہ آپ کو متعلقہ جواب ملتا ہے اور آپ اس سے منسلک مقامی سرگرمی دیکھ سکتے ہیں۔ مقامی اجرا بھی آپ کی Azure ماڈل تعیناتی کو کال کرتا ہے؛ یہ آف لائن یا مفت ٹیسٹ نہیں۔ مصنوعی پرامپٹس استعمال کریں اور inspector کے آؤٹ پٹ میں راز یا حساس ڈیٹا ظاہر کرنے سے بچیں۔

#### 4. تعینات کریں اور موازنہ کریں

مقامی اجرا مکمل ہونے پر Ctrl+C سے روکیں۔ دور سے کال کرنے سے پہلے پروجیکٹ کے ان امور کو کنفیگر یا تصدیق کریں: [Application Insights کنکشن اور ٹریس پڑھنے کی رسائی](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources#connect-application-insights-for-agent-tracing).

```bash
azd deploy
azd ai agent invoke "Explain one benefit of keeping agent deployment settings with application code."
```

کوڈ تعیناتی موڈ میں AZD دور دراز Foundry بلڈ کے لیے سورس اپ لوڈ کرتا ہے؛ اس طریقے کے لیے مقامی کنٹینر بلڈ درکار نہیں۔ تعیناتی کا آؤٹ پٹ پلے گراؤنڈ اور اینڈ پوائنٹ کے لنکس دیتا ہے۔ تعینات شدہ ایجنٹ کا جواب اور اس کا کلاؤڈ ٹریس چیک کریں؛ صرف مقامی inspector ایونٹس سے کلاؤڈ ٹریسنگ کے کام کرنے کا ثبوت نہیں ملتا۔

بعد کی تبدیلیوں کے لیے معاون ہوسٹڈ ایجنٹ کنفیگریشن کا جائزہ اس سے لیں: `azd deploy --preview`۔ لاگز اس سے اسٹریم کریں: `azd ai agent monitor --follow`، یا سیٹ اپ اور رسائی کے مسائل کی تشخیص اس سے کریں: `azd ai agent doctor`۔ تعیناتی کا پیش نظارہ مکمل انفراسٹرکچر یا سیکیورٹی جائزہ نہیں ہے۔

#### 5. دہرائی جا سکنے والی معیار کی جانچ شامل کریں

آزادانہ جاری کردہ evaluations ایکسٹینشن انسٹال کریں، پھر ابتدائی ٹیسٹ اثاثے تیار کریں:

```bash
azd ext install azure.ai.evaluations
azd ai eval generate
```

ایجنٹ کے مطلوبہ رویے کی وضاحت کریں اور منتخب کریں **Dataset and evaluator**, ، پھر **Turn**. ۔ جانچ کنفیگر کرنے سے پہلے تیار کردہ کیسز اور گریڈنگ روبریک کا جائزہ لیں اور انہیں ترمیم کریں، بشمول غیر معاون سوال کے کیس کے:

```bash
azd ai eval init --name quality
```

جائزہ شدہ ڈیٹاسیٹ اور روبریک منتخب کریں اور جج ماڈل کی تعیناتی کی تصدیق کریں۔ معائنہ کریں `evals/azure.eval.yaml` اور اس کے evaluation-service حوالے کا، اس میں: `azure.yaml`، پھر اثاثے رجسٹر کریں اور چلائیں:

```bash
azd up
azd ai eval run start --eval quality
```

اسکورز اور ناکام یا غلطی والے کیسز دیکھیں؛ جانچ مکمل ہونے کا مطلب خود بخود معیار پر پورا اترنا نہیں۔ تیاری اور اسکورنگ پر بھی ماڈل کے اخراجات آتے ہیں۔ غیر خفیہ کنفیگریشن، ڈیٹاسیٹس اور روبریکس commit کریں تاکہ ساتھی تبدیلیوں کا موازنہ کر سکیں۔ `azd ai agent optimize` ایک مطابقت رکھنے والی جانچ کو بنیاد کے طور پر دوبارہ استعمال کر سکتا ہے، لیکن کسی امیدوار کو واضح طور پر تعینات کرنے سے پہلے اس کا جائزہ لیں۔ دیکھیں [معیار کے مراحل اور منتقلی](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) ، پرانے پروجیکٹس اور CI کے لیے۔

#### 6. ورک فلو کو CI میں دوبارہ استعمال کریں/CD

کامیاب `azd up`کے بعد، چلائیں `azd pipeline config` اور تیار کردہ GitHub Actions یا Azure DevOps ورک فلو کا جائزہ لیں۔ انسٹال کریں `microsoft.foundry` رنر پر، نیز `azure.ai.evaluations` اگر جانچیں چلا رہے ہوں۔ تیار کردہ چیک آؤٹ، سائن ان اور ماحول کی سیٹنگز برقرار رکھیں؛ صرف تنصیب سے پائپ لائن کی توثیق نہیں ہوتی۔

ہر مرحلے کے لیے الگ AZD ماحول استعمال کریں، پائپ لائن کی شناخت کو مطلوبہ وسائل اور Foundry کی اجازتیں دیں، اور اسناد پائپ لائن کے رازوں میں رکھیں یا وفاقی شناخت استعمال کریں۔ جانچ کے اثاثے commit کریں اور تصدیق کریں کہ شناخت حوالہ شدہ ڈیٹاسیٹس/ایویلیوایٹرز تک رسائی رکھتی ہے۔ دیکھیں [کورس کی پائپ لائن کی مثال](../chapter-08-production/production-ai-practices.md#cicd-pipeline-configuration) اور [Foundry CI/CD گائیڈ](https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli).

#### 7. احتیاط سے صفائی کریں

اگر یہ **اس ماحول کا بنایا ہوا نیا پروجیکٹ**, ہے تو تصدیق سے پہلے ان وسائل کا جائزہ لیں جو یہ دکھاتا ہے: `azd down` ؛ یہ ریسورس گروپ اور اس میں موجود ہر چیز حذف کر دیتا ہے۔

اگر یہ **دوبارہ استعمال شدہ پروجیکٹ**, `azd down` ہے تو یہ پروجیکٹ، ہوسٹڈ ایجنٹ اور دوسرے وسائل برقرار رکھتا ہے۔ صرف اپنے غیر مطلوبہ وسائل ہٹائیں، اس رہنمائی کے مطابق: [کوئیک اسٹارٹ کی صفائی کی رہنمائی](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources)؛ ایک مشق کی صفائی کے لیے مشترکہ ریسورس گروپ حذف نہ کریں۔

**تکمیل کی جانچ:** وضاحت کریں کہ کون سی سیٹنگز مقامی اور کلاؤڈ رویے کو کنٹرول کرتی ہیں، مقامی اور تعینات شدہ جوابات دکھائیں، جانچ کے نتیجے کا جائزہ لیں، اور بتائیں کہ صفائی کے بعد کون سے وسائل باقی رہتے ہیں۔

### اختیاری: Microsoft Foundry Skill سے ابتدائی ڈھانچہ بنائیں

انسٹال کریں [Microsoft Foundry Skill](https://learn.microsoft.com/azure/foundry/how-to/develop/use-microsoft-foundry-skill) اپنے کوڈنگ ایجنٹ ہوسٹ کے لیے، پھر الگ خالی فولڈر کھولیں۔ اس سے کوڈ تعیناتی موڈ میں بنیادی Python Agent Framework Responses API نمونے کا ڈھانچہ بنانے، تیار کردہ اس چیز کی وضاحت کرنے کو کہیں: `azure.yaml`، اور سبسکرپشن، خطہ، پروجیکٹ اور ماڈل کی تعیناتی تجویز کرنے کو کہیں۔ منظوری لازمی رکھیں **Azure وسائل بنانے سے پہلے**, ، مقامی ٹیسٹ کی درخواست کریں، اور تعیناتی سے پہلے رک جائیں۔ اس کے آؤٹ پٹ کا جائزہ لیں اور صرف تیار ہونے پر اوپر کے تعیناتی مراحل جاری رکھیں۔

موجودہ پروجیکٹس کے لیے، `--template`/`-t`، فرسودہ `--manifest`/`-m` املا کی جگہ استعمال ہوتا ہے؛ فلیگ تبدیل کرنے سے پرانے مینی فیسٹس یا نیسٹڈ ایجنٹ کنفیگریشن منتقل نہیں ہوتے۔ [AI CLI reference](../chapter-08-production/production-ai-practices.md#initializing-agent-projects-with-azd-ai-agent-init) دیکھیں۔

### ایک کمانڈ سے تعیناتی

```bash
# Deploy everything with one command
azd up

# Or deploy incrementally
azd provision  # Infrastructure only
azd deploy     # Application only

# For long-running AI app deployments in azd 1.23.11+
azd deploy --timeout 1800
```

### ماحول کے لحاظ سے تعیناتیاں

```bash
# Development environment
azd env new development
azd env set AZURE_LOCATION eastus
azd env set ENVIRONMENT_TYPE dev
azd up

# Production environment
azd env new production
azd env set AZURE_LOCATION westus2
azd env set ENVIRONMENT_TYPE prod
azd env set AZURE_OPENAI_CAPACITY 100
azd up
```

## نگرانی اور مشاہدہ پذیری

### Application Insights انٹیگریشن

```bicep
// Application Insights for AI application monitoring
resource applicationInsights 'Microsoft.Insights/components@2020-02-02' = {
  name: applicationInsightsName
  location: location
  kind: 'web'
  properties: {
    Application_Type: 'web'
    WorkspaceResourceId: logAnalyticsWorkspace.id
  }
}

// Custom metrics for AI operations
```

اس سے ایک Insights وسیلہ فراہم ہوتا ہے، ٹیلی میٹری انسٹرومینٹیشن نہیں۔ جب آپ کی ایپ آؤٹ باؤنڈ ماڈل کال کے اسپینز خارج کرے، تو Application Insights Logs میں یہ مثالی کوئری چلائیں (فلٹر کو اپنے اصل اسپین ناموں کے مطابق ڈھالیں):

```kusto
dependencies
| where target contains "openai"
| summarize RequestCount = count(), AvgDuration = avg(duration),
    SuccessRate = countif(success == true) * 100.0 / count()
  by bin(timestamp, 5m)
```

### لاگت کی نگرانی

```bicep
// Supply the first day of the current UTC month, e.g. 2026-11-01T00:00:00Z.
param budgetStartDate string

// Budget alert for AI services
resource budget 'Microsoft.Consumption/budgets@2024-08-01' = {
  name: 'ai-services-budget'
  properties: {
    timePeriod: {
      startDate: budgetStartDate
    }
    timeGrain: 'Monthly'
    amount: 500
    category: 'Cost'
    notifications: {
      notification1: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 80
        contactEmails: [
          'admin@company.com'
        ]
      }
    }
  }
}
```

حقیقی وصول کنندہ استعمال کریں اور بلنگ اسکوپ کی اجازتوں کی تصدیق کریں۔ بجٹ الرٹس بھیجتا ہے؛ یہ اخراجات کی حد نہیں ہے۔

## 🔐 سیکیورٹی کے بہترین طریقے

### Managed Identity کی کنفیگریشن

```bicep
// Managed identity for the web application
resource webAppIdentity 'Microsoft.ManagedIdentity/userAssignedIdentities@2023-01-31' = {
  name: '${appName}-identity'
  location: location
}

// Assign OpenAI User role
resource openAIRoleAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  scope: openAIAccount
  name: guid(openAIAccount.id, webAppIdentity.id, 'Cognitive Services OpenAI User')
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '5e0bd9bd-7b93-4f28-af87-19fc36ad61bd')
    principalId: webAppIdentity.properties.principalId
    principalType: 'ServicePrincipal'
  }
}
```

### نیٹ ورک سیکیورٹی

اس اینڈ پوائنٹ کے حصے کے لیے ایک نجی DNS زون/گروپ، VNet لنکس، ایپلیکیشن VNet کنیکٹیویٹی، اور عوامی رسائی کی واضح پالیسی بھی درکار ہے۔ صرف نجی اینڈ پوائنٹ بنانے سے عوامی رسائی غیر فعال نہیں ہوتی۔

```bicep
// Private endpoints for AI services
resource openAIPrivateEndpoint 'Microsoft.Network/privateEndpoints@2023-04-01' = {
  name: '${openAIAccountName}-pe'
  location: location
  properties: {
    subnet: {
      id: virtualNetwork.properties.subnets[0].id
    }
    privateLinkServiceConnections: [
      {
        name: 'openai-connection'
        properties: {
          privateLinkServiceId: openAIAccount.id
          groupIds: ['account']
        }
      }
    ]
  }
}
```

## کارکردگی کی بہتری

### کیشنگ کی حکمتِ عملیاں

```yaml
# azure.yaml - Redis cache integration
services:
  api:
    project: ./api
    host: containerapp
    env:
      REDIS_CONNECTION_STRING: ${REDIS_CONNECTION_STRING}
      CACHE_TTL: "3600"
```

```bicep
// Existing Azure Cache for Redis example; use Azure Managed Redis for new designs.
resource redisCache 'Microsoft.Cache/redis@2023-04-01' = {
  name: redisCacheName
  location: location
  properties: {
    sku: {
      name: 'Basic'
      family: 'C'
      capacity: 1
    }
    enableNonSslPort: false
    minimumTlsVersion: '1.2'
  }
}
```

Azure Cache for Redis Basic/Standard/Premium [ریٹائر ہونے کے مراحل میں ہے](https://learn.microsoft.com/azure/azure-cache-for-redis/retirement-faq)؛ نئی تعیناتیوں کے لیے Azure Managed Redis استعمال کریں اور اس کی موجودہ ٹیمپلیٹ/توثیق کی رہنمائی پر عمل کریں۔ کیش کردہ AI جوابات کو اجازت، ماڈل/ہدایات، اور ڈیٹا کے ورژن کے مطابق محدود کریں، اور میعاد مقرر کریں؛ صرف کوئری کے متن کی بنیاد پر نجی جوابات کبھی شیئر نہ کریں۔

### خودکار اسکیلنگ کی کنفیگریشن

**جزوی وسیلہ:** ان اسکیل/انگریس سیٹنگز کو ایک مکمل Container App میں ضم کریں، جس میں مینیجڈ ماحول، کنٹینر امیج، اور وسائل کی حدود شامل ہوں۔ مزید ریپلیکس سے ماڈل کوٹا نہیں بڑھتا۔

```bicep
// Container App with auto-scaling
resource containerApp 'Microsoft.App/containerApps@2023-05-01' = {
  name: containerAppName
  location: location
  properties: {
    configuration: {
      ingress: {
        external: true
        targetPort: 8000
      }
    }
    template: {
      scale: {
        minReplicas: 1
        maxReplicas: 10
        rules: [
          {
            name: 'http-scaling'
            http: {
              metadata: {
                concurrentRequests: '30'
              }
            }
          }
        ]
      }
    }
  }
}
```

## عام مسائل کا ازالہ

### مسئلہ 1: OpenAI کوٹا ختم ہو گیا

**علامات:**
- کوٹا کی خرابیوں کے ساتھ تعیناتی ناکام ہو جاتی ہے
- ایپلیکیشن لاگز میں 429 کی خرابیاں

**حل:**
```bash
# Check current quota usage
az cognitiveservices usage list --location eastus

# Try a different region in a NEW disposable environment, not by moving resources
azd env new quota-region-test
azd env set AZURE_LOCATION westus2
azd up

# Alternative: select the ORIGINAL environment before reducing its capacity
# azd env select <original-environment>
azd env set AZURE_OPENAI_CAPACITY 10
azd provision
```

اوپر کا capacity متغیر صرف اس کسٹم ٹیمپلیٹ پر لاگو ہوتا ہے جسے اسے استعمال کرنے کے لیے ترتیب دیا گیا ہو۔ RAG نمونے کے لیے `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY` استعمال کریں۔ موجودہ وسائل کو وہیں منتقل کرنے کے لیے `AZURE_LOCATION` تبدیل نہ کریں؛ نئے خطے کے لیے الگ ماحول بنائیں اور منتقلی/صفائی کا منصوبہ بنائیں۔

### مسئلہ 2: توثیق میں ناکامیاں

**علامات:**
- AI سروسز کو کال کرتے وقت 401/403 کی خرابیاں
- "رسائی مسترد" کے پیغامات

**حل:**
```bash
# Verify role assignments
az role assignment list --scope /subscriptions/YOUR_SUB/resourceGroups/YOUR_RG

# Check managed identity configuration
az containerapp identity show --name YOUR_APP --resource-group YOUR_RG

# Validate Key Vault access
az keyvault secret show --vault-name YOUR_KV --name openai-api-key --query id -o tsv
```

### مسئلہ 3: ماڈل کی تعیناتی کے مسائل

**علامات:**
- تعیناتی میں ماڈلز دستیاب نہیں
- مخصوص ماڈل ورژنز ناکام ہو رہے ہیں

**حل:**
```bash
# List available models by region
az cognitiveservices model list --location eastus

# Update model version in bicep template
# Check model capacity requirements
```

## مثال کے ٹیمپلیٹس

یہ متبادل ہیں، لگاتار چلائے جانے والے کمانڈز نہیں۔ ہر ایک کو الگ خالی ڈائریکٹری میں شروع کریں۔ واضح `.` منزل سے ابتدا آپ کی موجودہ ڈائریکٹری میں ہوتی ہے؛ بصورتِ دیگر موجودہ AZD آپ کے شیل کی ورکنگ ڈائریکٹری تبدیل کیے بغیر ٹیمپلیٹ کے نام والی ذیلی ڈائریکٹری بنا سکتا ہے۔

### RAG چیٹ ایپلیکیشن (Python)

**ریپوزٹری**: [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo)

**سروسز**: Azure OpenAI + Azure AI Search + Azure Container Apps + Azure Blob Storage

**تفصیل**: آپ کی دستاویزات سے متعلق سوالات کے لیے RAG چیٹ کی ایک حوالہ ایپلیکیشن، جس میں بازیافت کے لیے Azure AI Search استعمال ہوتا ہے۔ استعمال سے پہلے موجودہ نمونے کے معاون ماڈلز، اختیاری خصوصیات، لاگت کی رہنمائی، اور پروڈکشن کے لیے سختی کے اقدامات کا جائزہ لیں؛ نمونہ تعینات کرنے سے ایپلیکیشن پروڈکشن کے لیے تیار نہیں ہو جاتی۔

**فوری آغاز**:
```bash
azd init --template azure-search-openai-demo .
azd up
```

### RAG چیٹ ایپلیکیشن (.NET)

**ریپوزٹری**: [azure-search-openai-demo-csharp](https://github.com/Azure-Samples/azure-search-openai-demo-csharp)

**سروسز**: Azure OpenAI + Azure AI Search + Azure Container Apps + Semantic Kernel

**تفصیل**: Python کے RAG چیٹ نمونے کا .NET/C# مساوی۔ ASP.NET Core Minimal API اور Blazor WebAssembly فرنٹ اینڈ کے ساتھ تیار کیا گیا ہے۔ اس میں وائس چیٹ، GPT-4o-mini ویژن سپورٹ، اور ایک معاون .NET MAUI Blazor Hybrid ڈیسک ٹاپ/موبائل کلائنٹ شامل ہے۔

**فوری آغاز**:
```bash
azd init --template azure-search-openai-demo-csharp .
azd up
```

### RAG چیٹ ایپلیکیشن (Java)

**ریپوزٹری**: [azure-search-openai-demo-java](https://github.com/Azure-Samples/azure-search-openai-demo-java)

**سروسز**: Azure OpenAI + Azure AI Search + Azure Container Apps / AKS + Langchain4J + Azure Cosmos DB

**تفصیل**: AI آرکیسٹریشن کے لیے Langchain4J استعمال کرنے والے RAG چیٹ نمونے کا Java ورژن۔ مائیکرو سروس ایونٹ پر مبنی آرکیٹیکچر، متعدد سرچ حکمتِ عملیاں (متنی، ویکٹر، ہائبرڈ)، Azure Document Intelligence کے ساتھ دستاویز اپ لوڈ، اور Azure Container Apps یا Azure Kubernetes Service پر تعیناتی کی معاونت کرتا ہے۔

**فوری آغاز**:
```bash
azd init --template azure-search-openai-demo-java .
azd up
```

### Microsoft Foundry کے ساتھ انٹرپرائز ریٹیل کوپائلٹ

**ریپوزٹری**: [contoso-chat](https://github.com/Azure-Samples/contoso-chat)

**سروسز**: Azure OpenAI + Microsoft Foundry + Prompty + Azure AI Search + Azure Container Apps + Azure Cosmos DB

**تفصیل**: Microsoft Foundry اور Prompty استعمال کرنے والا ریٹیل RAG کوپائلٹ، ابتدا سے اختتام تک۔ Contoso Outdoor کے ریٹیلر کے لیے چیٹ بوٹ جو جوابات کو مصنوعات کے کیٹلاگ اور صارفین کے آرڈر ڈیٹا کی بنیاد پر تیار کرتا ہے۔ مکمل GenAIOps ورک فلو دکھاتا ہے — Prompty کے ساتھ پروٹوٹائپ بنائیں، AI کی مدد سے جانچنے والے ٹولز کے ذریعے جانچیں، اور AZD کے ذریعے Container Apps پر تعینات کریں۔

**فوری آغاز**:
```bash
azd init --template contoso-chat .
azd up
```

### تخلیقی تحریر کی ملٹی ایجنٹ ایپلیکیشن

**ریپوزٹری**: [contoso-creative-writer](https://github.com/Azure-Samples/contoso-creative-writer)

**سروسز**: Azure OpenAI + Azure AI Agent Service + Bing Grounding + Azure AI Search + Azure Container Apps

**تفصیل**: Prompty کے ساتھ AI ایجنٹ آرکیسٹریشن دکھانے والا ملٹی ایجنٹ نمونہ۔ تحقیقی ایجنٹ (Azure AI Agent Service میں Bing Grounding)، پروڈکٹ ایجنٹ (Azure AI Search)، رائٹر ایجنٹ، اور ایڈیٹر ایجنٹ کو استعمال کرتے ہوئے باہمی تعاون سے اچھی طرح تحقیق شدہ مضامین تیار کرتا ہے۔ GitHub Actions میں جانچ کے ساتھ CI/CD شامل ہے۔

**فوری آغاز**:
```bash
azd init --template contoso-creative-writer .
azd up
```

### سرورلیس RAG چیٹ (JavaScript/TypeScript)

**ریپوزٹری**: [serverless-chat-langchainjs](https://github.com/Azure-Samples/serverless-chat-langchainjs)

**سروسز**: Azure OpenAI + Azure Functions + Azure Static Web Apps + Azure Cosmos DB for NoSQL + LangChain.js

**تفصیل**: LangChain.js استعمال کرنے والا مکمل سرورلیس RAG چیٹ بوٹ، جس میں API کے لیے Azure Functions اور ہوسٹنگ کے لیے Azure Static Web Apps استعمال ہوتے ہیں۔ Azure Cosmos DB کو ویکٹر اسٹور اور چیٹ کی تاریخ کے ڈیٹابیس، دونوں کے طور پر استعمال کرتا ہے۔ صفر لاگت کی جانچ کے لیے Ollama کے ساتھ مقامی ڈیولپمنٹ کی معاونت کرتا ہے۔

**فوری آغاز**:
```bash
azd init --template serverless-chat-langchainjs .
azd up
```

### Chat with Your Data Solution Accelerator

**ریپوزٹری**: [chat-with-your-data-solution-accelerator](https://github.com/Azure-Samples/chat-with-your-data-solution-accelerator)

**سروسز**: Microsoft Foundry + Azure Container Apps (ویب/API/انجیشن) + Cosmos DB کے ساتھ Azure AI Search، یا pgvector کے ساتھ PostgreSQL

**تفصیل**: حوالہ جات کے ساتھ دستاویزات پر مبنی چیٹ ایکسلریٹر۔ موجودہ نمونہ Container Apps پر React فرنٹ اینڈ، FastAPI بیک اینڈ، اور Functions انجیشن ورکر چلاتا ہے؛ آرکیسٹریٹر کے اختیارات Agent Framework اور LangGraph ہیں۔ ڈیٹابیس/بازیافت کے اختیارات تعیناتی کے وقت منتخب کیے جاتے ہیں۔ یہ آغاز کے لیے ہے، مکمل تیار پروڈکشن سسٹم نہیں؛ یہ نہ سمجھیں کہ پرانے App Service، Semantic Kernel، یا Prompt Flow ویریئنٹس موجودہ ڈیفالٹ کی وضاحت کرتے ہیں۔

**فوری آغاز**:
```bash
azd init --template chat-with-your-data-solution-accelerator .
azd up
```

### AI Travel Agents — ملٹی ایجنٹ MCP آرکیسٹریشن

**ریپوزٹری**: [azure-ai-travel-agents](https://github.com/Azure-Samples/azure-ai-travel-agents)

**سروسز**: Azure OpenAI + Microsoft Foundry + Azure Container Apps + MCP Servers (.NET, Python, Java, TypeScript)

**تفصیل**: تین فریم ورکس (LangChain.js، LlamaIndex.TS، اور Microsoft Agent Framework) استعمال کرتے ہوئے ملٹی ایجنٹ AI آرکیسٹریشن کی حوالہ ایپلیکیشن۔ چار زبانوں میں MCP (Model Context Protocol) سرورز شامل ہیں، جو OpenTelemetry نگرانی کے ساتھ سرورلیس Azure Container Apps کے طور پر تعینات کیے گئے ہیں۔

**فوری آغاز**:
```bash
azd init --template azure-ai-travel-agents .
azd up
```

> **مزید ٹیمپلیٹس دیکھیں**: زبانوں اور منظرناموں کے لیے فی الحال دستیاب ٹیمپلیٹس کی خاطر [Awesome AZD AI Template Gallery](https://azure.github.io/awesome-azd/?tags=ai) ملاحظہ کریں۔ ہر منسلک مثال ایک بیرونی ریپوزٹری ہے، اس کورس کی فراہم کردہ مقامی مثال نہیں؛ تعیناتی سے پہلے اس کی موجودہ پیشگی ضروریات اور پروڈکشن کی رہنمائی کا جائزہ لیں۔

## اگلے اقدامات

1. **مثالیں آزمائیں**: پہلے سے تیار کردہ ایسا ٹیمپلیٹ شروع کریں جو آپ کے استعمال کے مقصد سے مطابقت رکھتا ہو
2. **اپنی ضروریات کے مطابق بنائیں**: انفراسٹرکچر اور ایپلیکیشن کوڈ میں ترمیم کریں
3. **نگرانی شامل کریں**: جامع مشاہدہ پذیری نافذ کریں
4. **اخراجات بہتر بنائیں**: اپنے بجٹ کے مطابق کنفیگریشنز کو بہتر بنائیں
5. **اپنی تعیناتی محفوظ بنائیں**: انٹرپرائز سیکیورٹی کے طریقے نافذ کریں
6. **پروڈکشن تک اسکیل کریں**: ملٹی ریجن اور اعلی دستیابی کی خصوصیات شامل کریں

## 🎯 عملی مشقیں

### مشق 1: Microsoft Foundry Models چیٹ ایپ تعینات کریں (30 منٹ)
**مقصد**: AI چیٹ کی حوالہ ایپلیکیشن تعینات اور جانچیں

```bash
# Initialize template
mkdir ai-chat-demo && cd ai-chat-demo
azd init --template azure-search-openai-demo .

# Set environment variables
azd env set AZURE_LOCATION eastus2
azd env set AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY 30

# Deploy
azd up

# Test the application
azd show
# Open the web endpoint shown; do not assume a service name/JSON shape.

# Monitor AI operations
azd monitor

# Review the listed resources and confirm cleanup
azd down
```

**کامیابی کے معیار:**
- [ ] تعیناتی کوٹا کی خرابیوں کے بغیر مکمل ہو
- [ ] براؤزر میں چیٹ انٹرفیس تک رسائی حاصل ہو
- [ ] سوالات پوچھ سکیں اور AI سے تیار کردہ جوابات حاصل ہوں
- [ ] Application Insights میں ٹیلی میٹری ڈیٹا دکھائی دے
- [ ] وسائل کامیابی سے صاف کیے جائیں

**لاگت:** تعیناتی سے پہلے نمونے کی موجودہ لاگت کی گائیڈ اور منتخب SKUs کا جائزہ لیں۔ وسائل حذف ہونے تک بلنگ جاری رہتی ہے؛ ہر کنفیگریشن پر 30 منٹ کا کوئی مقررہ تخمینہ لاگو نہیں ہوتا۔

### مشق 2: ملٹی ماڈل تعیناتی کنفیگر کریں (45 منٹ)
**مقصد**: مختلف کنفیگریشنز کے ساتھ متعدد AI ماڈلز تعینات کریں

**آغاز کا مقام:** ایک موجودہ Azure OpenAI اکاؤنٹ اور ایک AZD ریسورس گروپ ماڈیول جو اس فائل کو کال کر سکتا ہو۔ اپنا ایڈیٹر استعمال کرکے درج ذیل مواد کے ساتھ `infra/ai-models.bicep` بنائیں۔ صرف `infra/` کے اندر ہونے کی وجہ سے یہ خودکار طور پر تعینات نہیں ہوتا۔

```bicep
param openAiAccountName string

resource openAi 'Microsoft.CognitiveServices/accounts@2023-05-01' existing = {
  name: openAiAccountName
}

// gpt-4.1-mini for general chat
resource gpt4omini 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAi
  name: 'gpt-4.1-mini'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'gpt-4.1-mini'
      version: '2025-04-14'
    }
  }
  sku: {
    name: 'Standard'
    capacity: 30
  }
}

// Text embedding for search
resource embedding 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAi
  name: 'text-embedding-3-large'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'text-embedding-3-large'
      version: '1'
    }
  }
  sku: {
    name: 'Standard'
    capacity: 50
  }
  dependsOn: [gpt4omini]
}
```

اکاؤنٹ کی ملکیت رکھنے والے ریسورس گروپ اسکوپ والے ماڈیول سے، ماڈیول کی ایک کال شامل کریں (علامتی نام کو اپنے اصل اکاؤنٹ کے مطابق ڈھالیں):

```bicep
module additionalModels 'ai-models.bicep' = {
  name: 'additional-models'
  params: {
    openAiAccountName: openAIAccount.name
  }
}
```

دونوں ماڈیولز میں ایک جیسی تعیناتیاں مت بیان کریں۔ اگر AZD انٹری پوائنٹ سبسکرپشن اسکوپ والا ہے، تو اسے اس کے ریسورس گروپ اسکوپ والے چائلڈ ماڈیول سے کال کریں اور نسبتی راستہ درست کریں۔ اس ماڈیول کو `az bicep build --file <path-to-containing-module>` کے ساتھ بنائیں، پھر:

```bash
azd provision
az cognitiveservices account deployment list \
  --name YOUR_OPENAI_ACCOUNT --resource-group YOUR_RG \
  --query "[].{deployment:name,model:properties.model.name,version:properties.model.version,capacity:sku.capacity}" -o table
```

**کامیابی کے معیار:**
- [ ] متعدد ماڈلز کامیابی سے تعینات ہوں
- [ ] مختلف capacity سیٹنگز لاگو ہوں
- [ ] API کے ذریعے ماڈلز تک رسائی حاصل ہو
- [ ] ایپلیکیشن سے دونوں ماڈلز کو کال کر سکیں

### مشق 3: لاگت کی نگرانی نافذ کریں (20 منٹ)
**مقصد**: بجٹ الرٹس اور لاگت کی ٹریکنگ ترتیب دیں

**آغاز کا مقام:** اوپر دیا گیا بجٹ پیٹرن اور ریسورس گروپ اسکوپ والا انفراسٹرکچر ماڈیول۔ اپنا ایڈیٹر استعمال کرکے یہ وسیلہ شامل کریں؛ اپنے پیرامیٹر میپنگ سے `budgetStartDate` دیں (اگر پیرامیٹر پہلے ہی بیان کیا گیا ہے تو اسے دوبارہ شامل نہ کریں)۔ وصول کنندہ تبدیل کریں اور تصدیق کریں کہ آپ کو بجٹ لکھنے کی اجازت حاصل ہے۔

```bicep
param budgetStartDate string
resource budget 'Microsoft.Consumption/budgets@2024-08-01' = {
  name: 'ai-monthly-budget'
  properties: {
    timePeriod: {
      startDate: budgetStartDate
    }
    timeGrain: 'Monthly'
    amount: 200
    category: 'Cost'
    notifications: {
      notification1: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 80
        contactEmails: ['your-email@example.com']
      }
      notification2: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 100
        contactEmails: ['your-email@example.com']
      }
    }
  }
}
```

```bash
# Deploy budget alert
azd provision

# Verify the budget at its resource-group scope
az rest --method get \
  --url "https://management.azure.com/subscriptions/YOUR_SUB/resourceGroups/YOUR_RG/providers/Microsoft.Consumption/budgets/ai-monthly-budget?api-version=2024-08-01"
```

متوقع نتیجہ: جواب میں `amount: 200`، دونوں حدیں، اور آپ کا وصول کنندہ شامل ہو۔ اصل چارجز کے لیے پورٹل میں Cost Management دیکھیں؛ لاگت کا ڈیٹا تاخیر سے دستیاب ہوتا ہے اور ضروری نہیں کہ مختصر مشق کے دوران الرٹ جاری ہو۔

**کامیابی کے معیار:**
- [ ] Azure میں بجٹ الرٹ بنایا جائے
- [ ] ای میل اطلاعات کنفیگر ہوں
- [ ] Azure Portal میں لاگت کا ڈیٹا دیکھ سکیں
- [ ] بجٹ کی حدیں مناسب طور پر مقرر ہوں

## 💡 اکثر پوچھے جانے والے سوالات

<details>
<summary><strong>ڈیولپمنٹ کے دوران Microsoft Foundry Models کے اخراجات کیسے کم کروں؟</strong></summary>

1. **قیمتیں دیکھیں**: Azure OpenAI ماڈلز کے لیے ماہانہ 50,000 ٹوکنز کی کوئی عالمگیر مفت گنجائش نہیں ہے
2. **capacity مناسب رکھیں**: ان Standard ٹیکسٹ ماڈلز کے لیے capacity `10` عام طور پر 10 TPM نہیں بلکہ 10,000 TPM ظاہر کرتا ہے۔ اس شرح کی حد کم کرنے سے فی ٹوکن قیمتیں کم نہیں ہوتیں
3. **azd down استعمال کریں**: جب عارضی وسائل پر فعال طور پر ڈیولپمنٹ نہ کر رہے ہوں تو انہیں حذف کریں (یہ ڈی الاوکیشن نہیں ہے)
4. **جوابات کیش کریں**: بار بار کی جانے والی کوئریز کے لیے Redis کیش نافذ کریں
5. **Prompt Engineering استعمال کریں**: مؤثر پرامپٹس کے ذریعے ٹوکنز کا استعمال کم کریں

```bash
# Development configuration
azd env set AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY 10
azd provision
# Caching requires application code and infrastructure; no universal AZD toggle.
```
</details>

<details>
<summary><strong>Microsoft Foundry Models اور OpenAI API میں کیا فرق ہے؟</strong></summary>

**Microsoft Foundry Models**:
- انٹرپرائز سیکیورٹی اور تعمیل
- نجی نیٹ ورک انٹیگریشن
- SLA کی ضمانتیں
- Managed Identity کے ذریعے توثیق
- زیادہ کوٹا دستیاب

**OpenAI API**: ایک الگ فراہم کنندہ/API پیشکش، جس کے اپنے ماڈلز کی دستیابی، قیمتیں، توثیق، اور انٹرپرائز کنیکٹیویٹی کے اختیارات ہیں۔ موجودہ پیشکشوں کا موازنہ کریں؛ یہ فرض نہ کریں کہ یہ صرف عوامی انٹرنیٹ تک محدود ہے یا ہمیشہ ماڈلز پہلے فراہم کرتا ہے۔

اپنی تنظیم کی ضروریات کے مطابق انتخاب کریں؛ اس کورس میں Azure کے لیے مخصوص Managed Identity اور private-link کی مثالیں Azure پر ہوسٹ کی گئی سروسز پر لاگو ہوتی ہیں، Foundry کیٹلاگ کے ہر ماڈل/فراہم کنندہ پر نہیں۔
</details>

<details>
<summary><strong>Microsoft Foundry Models کا کوٹا ختم ہونے کی خرابیوں سے کیسے نمٹوں؟</strong></summary>

```bash
# Check current quota
az cognitiveservices usage list --location eastus2

# Try different region
azd env new quota-region-test
azd env set AZURE_LOCATION westus2
azd up

# Alternative: select the original environment before reducing capacity
# azd env select <original-environment>
azd env set AZURE_OPENAI_CAPACITY 10
azd provision

# Request quota increase
# Go to Azure Portal > Quotas > Request increase
```
</details>

<details>
<summary><strong>کیا میں Microsoft Foundry Models کے ساتھ اپنا ڈیٹا استعمال کر سکتا ہوں؟</strong></summary>

جی ہاں! RAG (بازیافت سے تقویت یافتہ جنریشن) کے لیے **Azure AI Search** استعمال کریں:

```yaml
# azure.yaml
services:
  ai:
    project: ./api
    host: containerapp
    env:
      AZURE_SEARCH_ENDPOINT: ${AZURE_SEARCH_ENDPOINT}
      AZURE_SEARCH_INDEX: ${AZURE_SEARCH_INDEX}
      AZURE_OPENAI_ENDPOINT: ${AZURE_OPENAI_ENDPOINT}
```

[azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) ٹیمپلیٹ دیکھیں۔
</details>


<summary><strong>میں AI ماڈل کے اینڈ پوائنٹس کو کیسے محفوظ بناؤں؟</strong></summary>

**بہترین طریقے**:
1. مینیجڈ آئیڈینٹیٹی استعمال کریں (API keys کے بغیر)
2. پرائیویٹ اینڈ پوائنٹس فعال کریں
3. نیٹ ورک سیکیورٹی گروپس ترتیب دیں
4. درخواستوں کی شرح محدود کریں
5. رازوں کے لیے Azure Key Vault استعمال کریں

```bicep
// Managed Identity authentication
resource webAppIdentity 'Microsoft.ManagedIdentity/userAssignedIdentities@2023-01-31' = {
  name: 'web-identity'
  location: location
}

resource openAIRoleAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  scope: openAIAccount
  name: guid(openAIAccount.id, webAppIdentity.id)
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '5e0bd9bd-7b93-4f28-af87-19fc36ad61bd')
    principalId: webAppIdentity.properties.principalId
  }
}
```
</details>

## کمیونٹی اور معاونت

- **Microsoft Foundry Discord**: [#Azure چینل](https://discord.gg/microsoft-azure)
- **AZD GitHub**: [مسائل اور مباحثے](https://github.com/Azure/azure-dev)
- **Microsoft Learn**: [سرکاری دستاویزات](https://learn.microsoft.com/azure/ai-studio/)
- **ایجنٹ اسکلز**: [skills.sh پر Microsoft Foundry اسکل](https://skills.sh/microsoft/github-copilot-for-azure/microsoft-foundry) - `npx skills add microsoft/github-copilot-for-azure` کے ساتھ اپنے ایڈیٹر میں Azure + Foundry ایجنٹ اسکلز انسٹال کریں

---

**باب کی نیویگیشن:**
- **📚 کورس کا مرکزی صفحہ**: [ابتدائی افراد کے لیے AZD](../../README.md)
- **📖 موجودہ باب**: باب 2 - AI-مرکوز ترقی
- **⬅️ پچھلا باب**: [باب 1: آپ کا پہلا پروجیکٹ](../chapter-01-foundation/first-project.md)
- **➡️ اگلا**: [AI ایجنٹس](agents.md)
- **🚀 اگلا باب**: [باب 3: کنفیگریشن](../chapter-03-configuration/configuration.md)

**مدد چاہیے؟** ہماری کمیونٹی کی گفتگو میں شامل ہوں یا ریپوزٹری میں کوئی مسئلہ درج کریں۔ Azure AI + AZD کمیونٹی آپ کی کامیابی میں مدد کے لیے موجود ہے!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->