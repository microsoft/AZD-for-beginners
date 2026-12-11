# Azure Developer CLI کے ساتھ AI ماڈل کی تعیناتی

**ابواب میں نیویگیشن:**
- **📚 کورس کا مرکزی صفحہ**: [مبتدیوں کے لیے AZD](../../README.md)
- **📖 موجودہ باب**: باب 2 - AI کو ترجیح دینے والی ڈیولپمنٹ
- **⬅️ پچھلا**: [AI ایجنٹس](agents.md)
- **➡️ اگلا**: [AI ورکشاپ لیب](ai-workshop-lab.md)
- **🚀 اگلا باب**: [باب 3: کنفیگریشن](../chapter-03-configuration/configuration.md)

یہ گائیڈ AZD ٹیمپلیٹس کے ذریعے AI ماڈلز کی تعیناتی کے لیے جامع ہدایات فراہم کرتی ہے، جن میں ماڈل کے انتخاب سے لے کر پروڈکشن کی تعیناتی کے طریقوں تک سب کچھ شامل ہے۔

> **ریلیز کا جائزہ (2026-11-04):** متعلقہ CLI تبدیلیوں کا ان کے مقابلے میں جائزہ لیا گیا: `azd` `1.37.2`؛ ماڈل کی دستیابی، ورژنز اور کوٹہ اب بھی ریجن اور سبسکرپشن پر منحصر ہیں۔ `azd deploy --timeout <seconds>` سروس کی تعیناتی کے وقت کو کنٹرول کرتا ہے، ایجنٹ کے فعال ہونے کی ضمانت نہیں دیتا۔ دیکھیے [موجودہ ریلیز نوٹس اور AI منتقلی کی رہنمائی](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

## فہرست مضامین

- [ماڈل کے انتخاب کی حکمت عملی](#model-selection-strategy)
- [AI ماڈلز کے لیے AZD کنفیگریشن](#azd-configuration-for-ai-models)
- [تعیناتی کے طریقے](#deployment-patterns)
- [ماڈل کا انتظام](#model-management)
- [پروڈکشن کے لیے اہم امور](#production-considerations)
- [نگرانی اور مشاہدہ پذیری](#monitoring-and-observability)

## ماڈل کے انتخاب کی حکمت عملی

### Microsoft Foundry میں Azure OpenAI ماڈلز

اپنی ضرورت کے لیے موزوں ماڈل منتخب کریں:

ماڈل کی تعیناتیاں Bicep میں بیان کریں (نیچے)، من مانی `services.*.config.AZURE_OPENAI_MODELS` سیٹنگز میں نہیں۔ AZD ایسی سیٹنگ کو ماڈل وسائل کی فہرست نہیں سمجھتا۔ کسی سروس کا `project` ایپلیکیشن کے سورس کی طرف اشارہ کرتا ہے، اس کی `infra/` ڈائریکٹری کی طرف نہیں۔

مثالوں میں شائع شدہ `gpt-4.1-mini` ورژن **`2025-04-14`** اور ایمبیڈنگ ورژن **`1`**. وسائل فراہم کرنے سے پہلے تصدیق کریں کہ ماڈل ورژن اور تعیناتی SKU آپ کے مطلوبہ ریجن/اکاؤنٹ میں معاونت یافتہ ہیں۔

### ماڈل کی استعداد کی منصوبہ بندی

| ماڈل کی قسم | استعمال کا مقصد | ٹوکن کی مثالی طلب | لاگت کے حوالے سے امور |
|------------|----------|---------------------|-------------------|
| gpt-4.1-mini | چیٹ، سوال و جواب | 10,000-50,000 TPM | اپنے ورک لوڈ کے لیے لاگت اور معیار کا تقابلی جائزہ لیں |
| gpt-4.1 | پیچیدہ کام | 20,000-100,000 TPM | معیار میں بہتری کا ٹوکن کی لاگت سے موازنہ کریں |
| text-embedding-3-large | تلاش، RAG | 30,000-120,000 TPM | ڈیٹا کے اندراج اور استفسارات دونوں کی ٹریفک کو مدنظر رکھیں |
| Whisper | تقریر سے متن | آڈیو کے دورانیے اور درخواستوں کی حدود کی بنیاد پر منصوبہ بندی کریں | متنی ماڈل کی TPM استعداد کا فارمولا استعمال نہ کریں |

TPM سے مراد فی منٹ ٹوکن ہیں۔ ان Standard متنی تعیناتیوں کے لیے ARM `sku.capacity` کی اکائی **1,000 TPM ہے**, نہ کہ انفرادی TPM (استعداد `10` کا مطلب 10,000 TPM ہے)۔ RPM اور TPM کا تناسب ماڈل/تعیناتی کی قسم کے لحاظ سے مختلف ہوتا ہے؛ دونوں حدود کی تصدیق [کوٹہ دستاویزات](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic)سے کریں۔ یہ حدود مثالیں ہیں، سائز طے کرنے کی سفارشات نہیں۔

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
    name: 'gpt-4.1-mini'
    model: {
      format: 'OpenAI'
      name: 'gpt-4.1-mini'
      version: '2025-04-14'
    }
    sku: {
      name: 'Standard'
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

یہ ریسورس گروپ تک محدود **ڈیولپمنٹ انفراسٹرکچر کی مثال**, ہے، مکمل AZD ایپلیکیشن ٹیمپلیٹ نہیں۔ اکاؤنٹ عوامی نیٹ ورک تک رسائی کی اجازت دیتا ہے اور Entra ID/RBAC توثیق لازم کرتا ہے (`Cognitive Services OpenAI User` کال کرنے والوں کے لیے)۔ پروڈکشن کے لیے باب 8 میں بیان کردہ پرائیویٹ اینڈ پوائنٹ، DNS اور ایپلیکیشن کنیکٹیویٹی درکار ہیں۔ AZD کو مرکزی ٹیمپلیٹ/پیرامیٹر میپنگ اور ایپلیکیشن ہوسٹ وسائل بھی درکار ہیں؛ مکمل تعیناتی کے لیے کام کرنے والی مثال استعمال کریں۔

### ماحولیاتی متغیرات

اپنے ایپلیکیشن ماحول کو کنفیگر کریں:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-4.1-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

یہ ایپلیکیشن میں متعین کردہ نام ہیں؛ انہیں اپنی ہوسٹ کنفیگریشن سے منسلک کریں۔ نیچے صحت کی جانچ میں استعمال ہونے والے Azure OpenAI v1 اینڈ پوائنٹ کو تاریخ والے `api-version` کوئری پیرامیٹر کی ضرورت نہیں؛ پرانے `AzureOpenAI` کلائنٹس کو ہوتی ہے، اس لیے اپنی ایپلیکیشن کے استعمال کردہ API کی نسل کے مطابق عمل کریں۔

## تعیناتی کے طریقے

### طریقہ 1: ایک ریجن میں تعیناتی

```yaml
# azure.yaml - Single region
services:
  ai-app:
    project: ./src
    host: containerapp
    env:
      AZURE_OPENAI_ENDPOINT: ${AZURE_OPENAI_ENDPOINT}
      AZURE_OPENAI_CHAT_DEPLOYMENT: gpt-4.1-mini
```

ان کے لیے بہترین:
- ڈیولپمنٹ اور ٹیسٹنگ
- ایک مارکیٹ کے لیے ایپلیکیشنز
- لاگت کی بہتری

### طریقہ 2: متعدد ریجنز میں تعیناتی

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

حذف کردہ اکاؤنٹ پراپرٹیز/SKU فراہم کرنا ضروری ہے؛ یہ ٹکڑا موجودہ صورت میں قابل تعیناتی نہیں۔ ہر اکاؤنٹ میں ماڈلز تعینات کریں اور روٹنگ/فیل اوور اور ڈیٹا کی جغرافیائی رہائش کے کنٹرول الگ سے نافذ کریں۔

ان کے لیے بہترین:
- عالمی ایپلیکیشنز
- اعلیٰ دستیابی کی ضروریات
- لوڈ کی تقسیم

### طریقہ 3: ہائبرڈ تعیناتی

Microsoft Foundry Models کو دیگر AI سروسز کے ساتھ یکجا کریں:

درج ذیل ٹکڑے فرض کرتے ہیں کہ نام اور `location` انہیں شامل کرنے والے ٹیمپلیٹ سے فراہم کیے جاتے ہیں۔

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

اپنی ایپلیکیشن کی کنفیگریشن یا IaC میں ماڈل ورژنز کا ریکارڈ رکھیں۔ یہ JSON ایک **ایپلیکیشن میں متعین کردہ مثال**, ہے، AZD کا بلٹ اِن ماڈل اسکیما نہیں؛ متبادل کو واضح طور پر نافذ اور تعینات کرنا ضروری ہے:

```json
{
  "models": {
    "chat": {
      "name": "gpt-4.1-mini",
      "version": "2025-04-14",
      "fallback": "gpt-4.1"
    },
    "embedding": {
      "name": "text-embedding-3-large",
      "version": "1"
    }
  }
}
```

### ماڈل کی اپ ڈیٹس

صرف پڑھنے والی دستیابی کی جانچ کے لیے AZD ہک استعمال کریں، پھر IaC کو اپ ڈیٹ کر کے وسائل فراہم کریں:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-4.1-mini']"

```

تبدیل شدہ ماڈل انفراسٹرکچر لاگو کرنے اور کوڈ تعینات کرنے کے لیے `azd up` **ہک کے باہر** چلائیں۔ کبھی بھی `azd deploy` کو کسی `predeploy` ہک سے کال نہ کریں: یہ اسی ہک کو تکراری طور پر چلاتا ہے۔ `azd deploy --timeout 1800` ایپلیکیشن کی تعیناتی کا ٹائم آؤٹ بڑھاتا ہے؛ یہ Bicep وسائل کو اپ ڈیٹ نہیں کرتا۔

### A/B ٹیسٹنگ

نیچے دیا گیا مثالی وسیلہ تعیناتی کا نام اور استعداد منتخب کرتا ہے؛ یہ **ایک** تعیناتی بناتا ہے، A/B ٹیسٹ نہیں۔ حقیقی تجربے کے لیے تعیناتی کے دو الگ وسائل فراہم کریں، درخواستوں کا ایک کنٹرول شدہ حصہ ہر ایک کو بھیجیں، اور معیار، تاخیر اور لاگت کا موازنہ کریں۔ یہ فرض کرتا ہے کہ `openAi` اکاؤنٹ کی مثال سے دستیاب ہے:

```bicep
param enableABTesting bool = false

resource chatDeployment 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAi
  name: 'gpt-4.1-mini-${enableABTesting ? 'v1' : 'prod'}'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'gpt-4.1-mini'
      version: '2025-04-14'
    }
  }
  sku: {
    name: 'Standard'
    capacity: enableABTesting ? 5 : 10
  }
}
```

## پروڈکشن کے لیے اہم امور

### استعداد کی منصوبہ بندی

استعمال کے طریقوں کی بنیاد پر مطلوبہ استعداد کا حساب لگائیں:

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

متوقع آؤٹ پٹ: `Required capacity: 9100 TPM`۔ 1,000 TPM کی استعداد کی اکائیوں کے ساتھ اوپر کی طرف گول کر کے کم از کم `10`رکھیں، پھر ماڈل کے مخصوص RPM اور سروس کی شرح کی حد کے تخمینے کی تصدیق کریں (بشمول درخواست کردہ آؤٹ پٹ بجٹ)۔ ٹوکن کی طلب کا یہ تخمینہ رفتار محدود نہ ہونے کی ضمانت نہیں دیتا۔

### خودکار اسکیلنگ کی کنفیگریشن

Container Apps کے لیے خودکار اسکیلنگ کنفیگر کریں:

**نامکمل وسیلہ:** کی `template.scale` سیٹنگز کو ایک مکمل Container App میں ضم کریں جس میں لوکیشن، منظم ماحول، کنٹینر امیج، وسائل اور انگریس شامل ہوں۔ ریپلیکا کی تعداد بڑھانے سے ماڈل کا کوٹہ نہیں بڑھتا۔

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

### لاگت کی بہتری

لاگت کے کنٹرول نافذ کریں:

**بجٹ کے وسیلے کی مثال:** کو `budgetStartDate` موجودہ مہینے کے پہلے دن، UTC میں متعین کریں (مثلاً `2026-11-01T00:00:00Z` اس جائزے کے لیے)، اور رابطے کا پتہ تبدیل کریں۔ آغاز کی تاریخ کو سروس کی موجودہ تاریخ سے متعلق پابندیوں پر پورا اترنا چاہیے۔ بجٹ تاخیر سے آنے والے بلنگ ڈیٹا پر الرٹ دیتے ہیں؛ اخراجات نہیں روکتے۔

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

یہ وسیلے کا ٹکڑا ان کی موجودگی فرض کرتا ہے: `applicationInsightsName`, `location`، اور ایک موجودہ `logAnalyticsWorkspace`۔ یہ نگرانی کے وسائل فراہم کرتا ہے، لیکن ایپ میں انسٹرومنٹیشن شامل نہیں کرتا اور نہ ہی کسٹم میٹرکس بناتا ہے۔

### کسٹم میٹرکس

AI سے مخصوص میٹرکس کا ریکارڈ رکھیں:

معاونت یافتہ [Azure Monitor OpenTelemetry ڈسٹری بیوشن](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)استعمال کریں، پرانا `applicationinsights` Python SDK نہیں۔ `azure-monitor-opentelemetry`انسٹال کریں، `APPLICATIONINSIGHTS_CONNECTION_STRING`کنفیگر کریں، اور آغاز پر ایک بار ابتدائی سیٹ اپ کریں:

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

یہ ماڈل کال کی حقیقی انسٹرومنٹیشن کے بجائے صفات کے اخراج کی مثال ہے۔ دورانیہ ناپنے کے لیے حقیقی درخواست کو ایک اسپین میں لپیٹیں؛ `dependencies`/`traces` کو Application Insights میں دیکھیں۔ پرامپٹس، جوابات، کلیدیں یا حساس ڈیٹا پر مشتمل خام استثنائی پیغامات نہ بھیجیں۔

### صحت کی جانچ

AI سروس کی صحت کی نگرانی نافذ کریں:

انسٹال کریں `fastapi`, `uvicorn`, `httpx`، اور `azure-identity`۔ اوپر دیے گئے اینڈ پوائنٹ/تعیناتی کے متغیرات مقرر کریں اور کال کرنے والے کو یہ اجازت دیں: `Cognitive Services OpenAI User`۔ یہ **تیاری کی جانچ** Entra ID کے ساتھ Azure OpenAI v1 ڈیٹا پلین استعمال کرتی ہے؛ یہ قابل بل ماڈل کال کرتی ہے۔ اسے `uvicorn health:app` کے ساتھ چلائیں، اس نام سے محفوظ کرنے کے بعد: `health.py`۔ زندگی کی الگ ہلکی جانچ استعمال کریں، شرح محدود کریں/تیاری کے نتائج کیش کریں، اور رسائی کے کنٹرول کے بغیر یہ روٹ عوامی طور پر ظاہر نہ کریں۔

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
                    "max_completion_tokens": 8,
                },
            )
        response.raise_for_status()
        return {"status": "healthy"}
    except Exception:
        # Record sanitized internal diagnostics, not service responses/tokens.
        raise HTTPException(status_code=503, detail="AI readiness check failed") from None
```

متوقع نتیجہ: `GET /health/ai-models` واپس کرتا ہے `200 {"status":"healthy"}` جب کنفیگر کردہ چیٹ تعیناتی قابل استعمال ہو، ورنہ `503` بغیر اپ اسٹریم تفصیلات ظاہر کیے۔ تعیناتیوں کی فہرست بنانا مینجمنٹ پلین کا عمل ہے اور ڈیٹا پلین کی صحت جانچنے کا درست طریقہ نہیں۔

## اگلے اقدامات

1. **جائزہ لیں: [Microsoft Foundry انضمام گائیڈ](microsoft-foundry-integration.md)** تاکہ سروس کے انضمام کے طریقے جان سکیں
2. **مکمل کریں: [AI ورکشاپ لیب](ai-workshop-lab.md)** تاکہ عملی تجربہ حاصل ہو
3. **نافذ کریں: [پروڈکشن میں AI کے طریقے](../chapter-08-production/production-ai-practices.md)** انٹرپرائز تعیناتیوں کے لیے
4. **دیکھیے: [AI مسائل کے حل کی گائیڈ](../chapter-07-troubleshooting/ai-troubleshooting.md)** عام مسائل کے لیے

## وسائل

- [Microsoft Foundry Models کے ماڈلز کی دستیابی](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Azure Developer CLI دستاویزات](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Container Apps کی اسکیلنگ](https://learn.microsoft.com/azure/container-apps/scale-app)
- [AI ماڈل کی لاگت کی بہتری](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**ابواب میں نیویگیشن:**
- **📚 کورس کا مرکزی صفحہ**: [مبتدیوں کے لیے AZD](../../README.md)
- **📖 موجودہ باب**: باب 2 - AI کو ترجیح دینے والی ڈیولپمنٹ
- **⬅️ پچھلا**: [AI ایجنٹس](agents.md)
- **➡️ اگلا**: [AI ورکشاپ لیب](ai-workshop-lab.md)
- **🚀 اگلا باب**: [باب 3: کنفیگریشن](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->