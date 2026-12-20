# Azure Developer CLI کے ساتھ AI ماڈل کی تعیناتی

**باب کی رہنمائی:**
- **📚 کورس کا مرکزی صفحہ**: [ابتدائی افراد کے لیے AZD](../../README.md)
- **📖 موجودہ باب**: باب 2 - AI پر مبنی ترقی
- **⬅️ پچھلا**: [AI ایجنٹس](agents.md)
- **➡️ اگلا**: [AI ورکشاپ لیب](ai-workshop-lab.md)
- **🚀 اگلا باب**: [باب 3: کنفیگریشن](../chapter-03-configuration/configuration.md)

یہ رہنما AZD ٹیمپلیٹس کے ذریعے AI ماڈلز کی تعیناتی کے لیے جامع ہدایات فراہم کرتا ہے، جس میں ماڈل کے انتخاب سے لے کر پروڈکشن میں تعیناتی کے طریقوں تک سب کچھ شامل ہے۔

> **ریلیز کا جائزہ (2026-11-04):** متعلقہ CLI تبدیلیوں کا جائزہ لیا گیا `azd` `1.37.2`؛ ماڈل کی دستیابی، ورژنز اور کوٹہ کا انحصار علاقے اور سبسکرپشن پر رہتا ہے۔ `azd deploy --timeout <seconds>` سروس کی تعیناتی کا دورانیہ متعین کرتا ہے، ایجنٹ کے فعال ہونے کی ضمانت نہیں۔ دیکھیں [موجودہ ریلیز نوٹس اور AI منتقلی کی رہنمائی](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

> **ماڈل کی تازہ کاری (2026-12-10):** ذیل کی مثالیں کیٹلاگ سے تصدیق شدہ GA ماڈلز استعمال کرتی ہیں،
> نہ کہ GPT-4.1 کے وہ ورژنز جنہیں اب `Legacy`کا لیبل دیا گیا ہے۔ لائف سائیکل **اور** SKU/کوٹہ ہر تعیناتی سے پہلے
> دیکھیں؛ پرانے، فرسودہ اور ریٹائرڈ ورژنز شامل نہ کریں۔ مکمل
> بغیر پاس ورڈ والے پروجیکٹ اور موجودہ v1 کلائنٹ کے لیے، استعمال کریں
> [مقامی چیٹ کا نمونہ](../../examples/azure-openai-chat/README.md).

## فہرستِ مضامین

- [ماڈل کے انتخاب کی حکمتِ عملی](#model-selection-strategy)
- [AI ماڈلز کے لیے AZD کنفیگریشن](#azd-configuration-for-ai-models)
- [تعیناتی کے طریقے](#deployment-patterns)
- [ماڈل کا انتظام](#model-management)
- [پروڈکشن سے متعلق امور](#production-considerations)
- [نگرانی اور مشاہدہ پذیری](#monitoring-and-observability)

## ماڈل کے انتخاب کی حکمتِ عملی

### Microsoft Foundry میں Azure OpenAI ماڈلز

اپنے استعمال کے معاملے کے لیے درست ماڈل منتخب کریں:

Bicep میں ماڈل کی تعیناتیاں متعین کریں (ذیل میں)، نہ کہ من مانے `services.*.config.AZURE_OPENAI_MODELS` سیٹنگز میں۔ AZD ایسی سیٹنگ کو ماڈل وسائل کی فہرست نہیں سمجھتا۔ کسی سروس کی `project` ایپلیکیشن کے سورس کی طرف اشارہ کرتی ہے، اس کی `infra/` ڈائریکٹری کی طرف نہیں۔

مثالوں میں استعمال ہوتے ہیں `gpt-5.4-mini` ورژن **`2026-03-17`**, `gpt-6.1-sol` ورژن
**`2026-09-29`**, اور ایمبیڈنگ ورژن **`1`**. جائزے کے وقت انہیں درج کیا گیا تھا
`GenerallyAvailable` East US 2 میں۔ ہر عین ماڈل ورژن کی تصدیق کریں
اور فراہم کرنے سے پہلے اپنے علاقے اور/اکاؤنٹ میں تعیناتی SKU کی بھی تصدیق کریں۔

### ماڈل کی گنجائش کی منصوبہ بندی

| ماڈل کی قسم | استعمال کا معاملہ | مثالی ٹوکن طلب | لاگت سے متعلق امور |
|------------|----------|---------------------|-------------------|
| gpt-5.4-mini | چیٹ، سوال و جواب | 10,000-50,000 TPM | اپنے کام کے لیے لاگت اور معیار کا موازنہ کریں |
| gpt-6.1-sol | پیچیدہ کام | 20,000-100,000 TPM | ٹوکن کی لاگت کے مقابلے میں معیار کے فوائد کا جائزہ لیں |
| text-embedding-3-large | تلاش، RAG | 30,000-120,000 TPM | ڈیٹا داخل کرنے کے ساتھ ساتھ سوالات کے ٹریفک کو بھی مدنظر رکھیں |
| Whisper | تقریر سے متن | آڈیو کے دورانیے اور درخواست کی حدود کے مطابق منصوبہ بندی کریں | متنی ماڈل کے TPM گنجائش کا فارمولا لاگو نہ کریں |

TPM سے مراد فی منٹ ٹوکنز ہیں۔ ARM `sku.capacity` استعمال کرتا ہے **ماڈل/SKU کے لحاظ سے مخصوص اکائیاں**,
نہ کہ خام TPM۔ یہ فرض نہ کریں کہ جدید استدلالی
ماڈل کے لیے ایک اکائی کا مطلب ہمیشہ 1,000 TPM ہوتا ہے۔ فی اکائی TPM اور فی اکائی RPM دونوں کی تصدیق کریں، اس حوالے سے
[کوٹہ کی دستاویزات](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic).
یہ حدود طلب کی مثالی مقداریں ہیں، گنجائش کے تعین کی سفارشات نہیں۔

## AI ماڈلز کے لیے AZD کنفیگریشن

### Bicep ٹیمپلیٹ کی کنفیگریشن

Bicep ٹیمپلیٹس کے ذریعے ماڈل کی تعیناتیاں بنائیں:

```bicep
// infra/main.bicep
param openAiAccountName string
param location string = resourceGroup().location

@description('OpenAI model deployments')
param openAiModelDeployments array = [
  {
    name: 'gpt-5.4-mini'
    model: {
      format: 'OpenAI'
      name: 'gpt-5.4-mini'
      version: '2026-03-17'
    }
    sku: {
      name: 'GlobalStandard'
      capacity: 10
    }
  }
  {
    name: 'text-embedding-3-large'
    model: {
      format: 'OpenAI'
      name: 'text-embedding-3-large'
      version: '1'
    }
    sku: {
      name: 'Standard'
      capacity: 30
    }
  }
]

resource openAi 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: openAiAccountName
  location: location
  kind: 'OpenAI'
  properties: {
    customSubDomainName: openAiAccountName
    disableLocalAuth: true
    networkAcls: {
      defaultAction: 'Allow'
    }
    publicNetworkAccess: 'Enabled'
  }
  sku: {
    name: 'S0'
  }
}

@batchSize(1)
resource deployment 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = [for deployment in openAiModelDeployments: {
  parent: openAi
  name: deployment.name
  properties: {
    model: deployment.model
  }
  sku: deployment.sku
}]
```

یہ ایک ریسورس گروپ کے دائرۂ کار کی **ترقیاتی انفراسٹرکچر کی مثال ہے**, مکمل AZD ایپلیکیشن ٹیمپلیٹ نہیں۔ یہ اکاؤنٹ عوامی نیٹ ورک تک رسائی کی اجازت دیتا ہے اور کال کرنے والوں کے لیے Entra ID/RBAC توثیق کا تقاضا کرتا ہے (`Cognitive Services OpenAI User` کے لیے). پروڈکشن کے لیے باب 8 میں بیان کردہ نجی اینڈپوائنٹ، DNS اور ایپلیکیشن کنیکٹیویٹی درکار ہے۔ AZD کو مرکزی ٹیمپلیٹ میں/پیرامیٹر میپنگ اور ایپلیکیشن ہوسٹ کے وسائل بھی درکار ہیں؛ مکمل تعیناتی کے لیے ایک کام کرنے والا نمونہ استعمال کریں۔

### ماحولیاتی متغیرات

اپنے ایپلیکیشن ماحول کو کنفیگر کریں:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-5.4-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

یہ ایپلیکیشن کی متعین کردہ نام ہیں؛ انہیں اپنی ہوسٹ کنفیگریشن سے مربوط کریں۔ ذیل میں ہیلتھ چیک کے لیے استعمال ہونے والے Azure OpenAI v1 اینڈپوائنٹ کو تاریخ والے `api-version` کوئری پیرامیٹر کی ضرورت نہیں؛ پرانے `AzureOpenAI` کلائنٹس کو اس کی ضرورت ہوتی ہے، اس لیے اپنی ایپلیکیشن میں استعمال ہونے والی API جنریشن کے مطابق عمل کریں۔

## تعیناتی کے طریقے

### طریقہ 1: واحد علاقے میں تعیناتی

```yaml
# azure.yaml - Single region
services:
  ai-app:
    project: ./src
    host: containerapp
    env:
      AZURE_OPENAI_ENDPOINT: ${AZURE_OPENAI_ENDPOINT}
      AZURE_OPENAI_CHAT_DEPLOYMENT: gpt-5.4-mini
```

بہترین استعمال:
- ترقی اور ٹیسٹنگ
- ایک ہی مارکیٹ کی ایپلیکیشنز
- لاگت میں کمی

### طریقہ 2: متعدد علاقوں میں تعیناتی

```bicep
// Illustrative fragment: extend the complete account declaration above.
// Each region must support the selected model/SKU and have quota.
param regions array = ['eastus2', 'westus2', 'francecentral']

resource openAiMultiRegion 'Microsoft.CognitiveServices/accounts@2023-05-01' = [for region in regions: {
  name: '${openAiAccountName}-${region}'
  location: region
  // ... configuration
}]
```

چھوڑی گئی اکاؤنٹ پراپرٹیز کے لیے/SKU فراہم کرنا ضروری ہے؛ اس حصے کو جیسا لکھا گیا ہے ویسا تعینات نہیں کیا جا سکتا۔ ہر اکاؤنٹ میں ماڈلز تعینات کریں اور روٹنگ/، فیل اوور اور ڈیٹا کی رہائش کے کنٹرولز الگ سے نافذ کریں۔

بہترین استعمال:
- عالمی ایپلیکیشنز
- اعلیٰ دستیابی کے تقاضے
- لوڈ کی تقسیم

### طریقہ 3: ہائبرڈ تعیناتی

Microsoft Foundry ماڈلز کو دیگر AI سروسز کے ساتھ ملائیں:

ذیل کے حصوں میں فرض کیا گیا ہے کہ نام اور `location` شامل ٹیمپلیٹ فراہم کرتا ہے۔

```bicep
// Hybrid AI services
resource cognitiveServices 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: cognitiveServicesName
  location: location
  kind: 'CognitiveServices'
  properties: {
    customSubDomainName: cognitiveServicesName
  }
  sku: {
    name: 'S0'
  }
}

resource documentIntelligence 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: documentIntelligenceName
  location: location
  kind: 'FormRecognizer'
  properties: {
    customSubDomainName: documentIntelligenceName
  }
  sku: {
    name: 'S0'
  }
}
```

## ماڈل کا انتظام

### ورژن کنٹرول

اپنی ایپلیکیشن کی کنفیگریشن یا IaC میں ماڈل ورژنز کا ریکارڈ رکھیں۔ یہ JSON ایک **ایپلیکیشن کی متعین کردہ مثال ہے**, بلٹ اِن AZD ماڈل اسکیما نہیں؛ فال بیک کو واضح طور پر نافذ اور تعینات کرنا ضروری ہے:

```json
{
  "models": {
    "chat": {
      "name": "gpt-5.4-mini",
      "version": "2026-03-17",
      "fallback": "gpt-6.1-sol"
    },
    "embedding": {
      "name": "text-embedding-3-large",
      "version": "1"
    }
  }
}
```

### ماڈل کی تازہ کاریاں

صرف پڑھنے کے لیے دستیابی کی جانچ کرنے والا AZD ہُک استعمال کریں، پھر IaC کو اپ ڈیٹ کر کے فراہم کریں:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-5.4-mini' && lifecycleStatus=='GenerallyAvailable']"

```

چلائیں `azd up` **ہُک کے باہر** تبدیل شدہ ماڈل انفراسٹرکچر لاگو کرنے اور کوڈ تعینات کرنے کے لیے۔ کبھی بھی `azd deploy` کسی `predeploy` ہُک سے نہ چلائیں: اس سے وہی ہُک بار بار متحرک ہوتا ہے۔ `azd deploy --timeout 1800` ایپلیکیشن کی تعیناتی کا ٹائم آؤٹ بڑھاتا ہے؛ یہ Bicep وسائل کو اپ ڈیٹ نہیں کرتا۔

### A/B ٹیسٹنگ

ذیل کا مثالی ریسورس تعیناتی کا نام اور گنجائش منتخب کرتا ہے؛ یہ **ایک** تعیناتی بناتا ہے، A/B ٹیسٹ نہیں۔ حقیقی تجربے کے لیے دو الگ تعیناتی وسائل فراہم کریں، درخواستوں کے ایک محدود حصے کو ہر ایک کی طرف بھیجیں، اور معیار، تاخیر اور لاگت کا موازنہ کریں۔ یہ فرض کرتا ہے کہ `openAi` اکاؤنٹ کی مثال سے فراہم کیا گیا ہے:

```bicep
param enableABTesting bool = false

resource chatDeployment 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAi
  name: 'gpt-5.4-mini-${enableABTesting ? 'v1' : 'prod'}'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'gpt-5.4-mini'
      version: '2026-03-17'
    }
  }
  sku: {
    name: 'GlobalStandard'
    capacity: enableABTesting ? 5 : 10
  }
}
```

## پروڈکشن سے متعلق امور

### گنجائش کی منصوبہ بندی

استعمال کے انداز کی بنیاد پر مطلوبہ گنجائش کا حساب لگائیں:

```python
# Capacity calculation example
import math
def calculate_required_capacity(
    requests_per_minute: int,
    avg_prompt_tokens: int,
    avg_completion_tokens: int,
    safety_margin: float = 0.2
) -> int:
    """Calculate required TPM capacity."""
    total_tokens_per_request = avg_prompt_tokens + avg_completion_tokens
    total_tpm = requests_per_minute * total_tokens_per_request
    return math.ceil(total_tpm * (1 + safety_margin))

# Example usage
required_capacity = calculate_required_capacity(
    requests_per_minute=10,
    avg_prompt_tokens=500,
    avg_completion_tokens=200,
    safety_margin=0.3
)
print(f"Required capacity: {required_capacity} TPM")
```

متوقع آؤٹ پٹ: `Required capacity: 9100 TPM`. اسے منتخب ماڈل کے/SKU میں درج
فی اکائی TPM سے تقسیم کریں، اگلی پوری تعداد تک بڑھائیں، اور RPM نیز سروس کی ریٹ لمٹ کے تخمینے کی تصدیق کریں،
جس میں درخواست کردہ آؤٹ پٹ بجٹ بھی شامل ہو۔ یہ تخمینہ تھروٹلنگ نہ ہونے کی ضمانت نہیں دیتا۔

### آٹو اسکیلنگ کی کنفیگریشن

Container Apps کے لیے آٹو اسکیلنگ کنفیگر کریں:

**وسائل کا جزوی حصہ:** ان `template.scale` سیٹنگز کو مکمل Container App میں شامل کریں، جس میں مقام، مینیجڈ ماحول، کنٹینر امیج، وسائل اور اِن گریس شامل ہوں۔ ریپلیکس اسکیل کرنے سے ماڈل کا کوٹہ نہیں بڑھتا۔

```bicep
resource containerApp 'Microsoft.App/containerApps@2024-03-01' = {
  name: containerAppName
  properties: {
    template: {
      scale: {
        minReplicas: 1
        maxReplicas: 10
        rules: [
          {
            name: 'http-rule'
            http: {
              metadata: {
                concurrentRequests: '10'
              }
            }
          }
          {
            name: 'cpu-rule'
            custom: {
              type: 'cpu'
              metadata: {
                type: 'Utilization'
                value: '70'
              }
            }
          }
        ]
      }
    }
  }
}
```

### لاگت کی اصلاح

لاگت کے کنٹرول نافذ کریں:

**بجٹ ریسورس کی مثالی مثال:** متعین کریں `budgetStartDate` کو موجودہ مہینے کے پہلے دن، UTC کے مطابق، (مثلاً `2026-11-01T00:00:00Z` اس جائزے کے لیے)، اور رابطے کا پتہ تبدیل کریں۔ آغاز کی تاریخ سروس کی موجودہ تاریخ سے متعلق شرائط کے مطابق ہونی چاہیے۔ بجٹ تاخیر سے آنے والے بلنگ ڈیٹا پر الرٹس دیتے ہیں؛ وہ اخراجات نہیں روکتے۔

```bicep
param budgetStartDate string

@description('Enable cost management alerts')
param enableCostAlerts bool = true

resource budgetAlert 'Microsoft.Consumption/budgets@2024-08-01' = if (enableCostAlerts) {
  name: 'ai-budget-alert'
  properties: {
    timePeriod: {
      startDate: budgetStartDate
    }
    timeGrain: 'Monthly'
    amount: 1000
    category: 'Cost'
    notifications: {
      Actual_GreaterThan_80_Percent: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 80
        contactEmails: [
          'admin@yourcompany.com'
        ]
      }
    }
  }
}
```

## نگرانی اور مشاہدہ پذیری

### Application Insights کا انضمام

AI ورک لوڈز کے لیے نگرانی کنفیگر کریں:

```bicep
resource applicationInsights 'Microsoft.Insights/components@2020-02-02' = {
  name: applicationInsightsName
  location: location
  kind: 'web'
  properties: {
    Application_Type: 'web'
    WorkspaceResourceId: logAnalyticsWorkspace.id
  }
}

```

یہ ریسورس حصہ فرض کرتا ہے کہ `applicationInsightsName`, `location`موجود ہے، اور ایک موجودہ `logAnalyticsWorkspace`بھی ہے۔ یہ نگرانی فراہم کرتا ہے، لیکن ایپ کو انسٹرومنٹ نہیں کرتا اور نہ ہی حسبِ ضرورت میٹرکس بناتا ہے۔

### حسبِ ضرورت میٹرکس

AI سے مخصوص میٹرکس ٹریک کریں:

تائید شدہ [Azure Monitor OpenTelemetry ڈسٹری بیوشن](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)استعمال کریں، پرانے `applicationinsights` Python SDK کے بجائے۔ انسٹال کریں `azure-monitor-opentelemetry`، کنفیگر کریں `APPLICATIONINSIGHTS_CONNECTION_STRING`، اور آغاز پر صرف ایک بار شروع کریں:

```python
from azure.monitor.opentelemetry import configure_azure_monitor
from opentelemetry import trace

configure_azure_monitor()
tracer = trace.get_tracer(__name__)

def record_request(model: str, tokens: int, latency_ms: int, success: bool):
    with tracer.start_as_current_span("AI_Model_Request") as span:
        span.set_attribute("ai.model", model)
        span.set_attribute("ai.tokens", tokens)
        span.set_attribute("ai.latency_ms", latency_ms)
        span.set_attribute("ai.success", success)
```

یہ ایٹریبیوٹ کے اخراج کی مثال ہے، حقیقی ماڈل کال کی انسٹرومنٹیشن نہیں۔ دورانیہ ناپنے کے لیے حقیقی درخواست کو ایک اسپین میں لپیٹیں؛ اسے Application Insights میں `dependencies`/`traces` دیکھیں۔ حساس ڈیٹا پر مشتمل پرامپٹس، جوابات، کیز یا خام استثنائی پیغامات نہ بھیجیں۔

### ہیلتھ چیکس

AI سروس کی صحت کی نگرانی نافذ کریں:

انسٹال کریں `fastapi`, `uvicorn`, `httpx`، اور `azure-identity`. اینڈپوائنٹ کو اوپر دیے گئے تعیناتی متغیرات/پر سیٹ کریں اور کال کرنے والے کو `Cognitive Services OpenAI User`اجازت دیں۔ یہ **ریڈینس پروب** Entra ID کے ساتھ Azure OpenAI v1 ڈیٹا پلین استعمال کرتا ہے؛ یہ ایک بل کے قابل ماڈل کال کرتا ہے۔ اسے چلائیں `uvicorn health:app` بطور محفوظ کرنے کے بعد `health.py`۔ لائیونس کی الگ ہلکی پھلکی جانچ استعمال کریں، ریٹ محدود کریں/ریڈینس کے نتائج کیش کریں، اور رسائی کے کنٹرولز کے بغیر اس روٹ کو عوامی طور پر دستیاب نہ کریں۔

```python
# health.py
import os
from fastapi import FastAPI, HTTPException
import httpx
from azure.identity.aio import DefaultAzureCredential

app = FastAPI()

@app.get("/health/ai-models")
async def check_ai_models():
    """Check AI model availability."""
    try:
        async with DefaultAzureCredential() as credential:
            token = await credential.get_token("https://ai.azure.com/.default")
        endpoint = os.environ["AZURE_OPENAI_ENDPOINT"].rstrip("/")
        async with httpx.AsyncClient(timeout=20.0) as client:
            response = await client.post(
                f"{endpoint}/openai/v1/chat/completions",
                headers={"Authorization": f"Bearer {token.token}"},
                json={
                    "model": os.environ["AZURE_OPENAI_CHAT_DEPLOYMENT"],
                    "messages": [{"role": "user", "content": "Reply OK."}],
                    "max_completion_tokens": 4096,
                },
            )
        response.raise_for_status()
        body = response.json()
        choices = body.get("choices", [])
        if not choices or choices[0].get("finish_reason") != "stop" or not choices[0].get("message", {}).get("content"):
            raise RuntimeError("Model did not complete a text response")
        return {"status": "healthy"}
    except Exception:
        # Record sanitized internal diagnostics, not service responses/tokens.
        raise HTTPException(status_code=503, detail="AI readiness check failed") from None
```

متوقع نتیجہ: `GET /health/ai-models` واپس کرتا ہے `200 {"status":"healthy"}` جب کنفیگر کردہ چیٹ تعیناتی قابلِ استعمال ہو، ورنہ `503` واپس کرتا ہے، اور اَپ اسٹریم کی تفصیلات ظاہر نہیں کرتا۔ تعیناتیوں کی فہرست بنانا مینجمنٹ پلین کا عمل ہے اور ڈیٹا پلین کی درست ہیلتھ پروب نہیں ہے۔

## اگلے مراحل

1. **جائزہ لیں [Microsoft Foundry انٹیگریشن گائیڈ](microsoft-foundry-integration.md)** سروس انٹیگریشن کے طریقوں کے لیے
2. **مکمل کریں [AI ورکشاپ لیب](ai-workshop-lab.md)** عملی تجربے کے لیے
3. **نافذ کریں [پروڈکشن AI کے طریقے](../chapter-08-production/production-ai-practices.md)** انٹرپرائز تعیناتیوں کے لیے
4. **دیکھیں [AI ٹربل شوٹنگ گائیڈ](../chapter-07-troubleshooting/ai-troubleshooting.md)** عام مسائل کے لیے

## وسائل

- [Microsoft Foundry ماڈلز کی دستیابی](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Azure Developer CLI کی دستاویزات](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Container Apps کی اسکیلنگ](https://learn.microsoft.com/azure/container-apps/scale-app)
- [AI ماڈل کی لاگت میں اصلاح](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**باب کی رہنمائی:**
- **📚 کورس کا مرکزی صفحہ**: [ابتدائی افراد کے لیے AZD](../../README.md)
- **📖 موجودہ باب**: باب 2 - AI پر مبنی ترقی
- **⬅️ پچھلا**: [AI ایجنٹس](agents.md)
- **➡️ اگلا**: [AI ورکشاپ لیب](ai-workshop-lab.md)
- **🚀 اگلا باب**: [باب 3: کنفیگریشن](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->