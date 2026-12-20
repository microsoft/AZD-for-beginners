# استقرار مدل‌های هوش مصنوعی با Azure Developer CLI

**پیمایش فصل‌ها:**
- **📚 صفحهٔ اصلی دوره**: [AZD برای مبتدیان](../../README.md)
- **📖 فصل فعلی**: فصل ۲ - توسعهٔ هوش مصنوعی‌محور
- **⬅️ قبلی**: [عامل‌های هوش مصنوعی](agents.md)
- **➡️ بعدی**: [کارگاه عملی هوش مصنوعی](ai-workshop-lab.md)
- **🚀 فصل بعدی**: [فصل ۳: پیکربندی](../chapter-03-configuration/configuration.md)

این راهنما دستورالعمل‌های جامعی برای استقرار مدل‌های هوش مصنوعی با استفاده از قالب‌های AZD ارائه می‌دهد و همه‌چیز را از انتخاب مدل تا الگوهای استقرار در محیط تولید پوشش می‌دهد.

> **بازبینی انتشار (2026-11-04):** تغییرات مرتبط CLI با این موارد بازبینی شدند: `azd` `1.37.2`؛ دسترس‌پذیری مدل، نسخه‌ها و سهمیه به منطقه و اشتراک بستگی دارند. `azd deploy --timeout <seconds>` بازهٔ استقرار سرویس را کنترل می‌کند، نه اینکه فعال‌شدن عامل را تضمین کند. ببینید [یادداشت‌های انتشار فعلی و راهنمای مهاجرت هوش مصنوعی](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

> **به‌روزرسانی مدل‌ها (2026-12-10):** نمونه‌های زیر از مدل‌های GA تأییدشده در کاتالوگ استفاده می‌کنند،
> نه نسخه‌های GPT-4.1 که اکنون با برچسب `Legacy`مشخص شده‌اند. چرخهٔ عمر را بررسی کنید **و** SKU/پیش از بررسی
> هر استقرار؛ نسخه‌های قدیمی، منسوخ‌شده و بازنشسته را کنار بگذارید. برای یک
> پروژهٔ بدون گذرواژه و کلاینت v1 فعلی، از
> [نمونهٔ گفت‌وگوی محلی](../../examples/azure-openai-chat/README.md).

## فهرست مطالب

- [راهبرد انتخاب مدل](#model-selection-strategy)
- [پیکربندی AZD برای مدل‌های هوش مصنوعی](#azd-configuration-for-ai-models)
- [الگوهای استقرار](#deployment-patterns)
- [مدیریت مدل](#model-management)
- [ملاحظات محیط تولید](#production-considerations)
- [پایش و مشاهده‌پذیری](#monitoring-and-observability)

## راهبرد انتخاب مدل

### مدل‌های Azure OpenAI در Microsoft Foundry

مدل مناسب مورد استفادهٔ خود را انتخاب کنید:

استقرار مدل‌ها را در Bicep تعریف کنید (در ادامه)، نه در `services.*.config.AZURE_OPENAI_MODELS` تنظیمات دلخواه. AZD چنین تنظیمی را به‌عنوان فهرستی از منابع مدل تفسیر نمی‌کند. یک `project` به کد منبع برنامه اشاره می‌کند، نه به `infra/` پوشهٔ آن.

در نمونه‌ها از `gpt-5.4-mini` نسخهٔ **`2026-03-17`**, `gpt-6.1-sol` نسخه
**`2026-09-29`**, و نسخهٔ embedding استفاده شده است **`1`**. در زمان بازبینی، این مدل‌ها به‌عنوان
`GenerallyAvailable` در East US 2 فهرست شده بودند. نسخهٔ دقیق هر مدل را تأیید کنید
و SKU استقرار را در منطقه و/حساب خود پیش از فراهم‌سازی بررسی کنید.

### برنامه‌ریزی ظرفیت مدل

| نوع مدل | مورد استفاده | تقاضای توکنی نمونه | ملاحظات هزینه |
|------------|----------|---------------------|-------------------|
| gpt-5.4-mini | گفت‌وگو، پرسش‌وپاسخ | ۱۰٬۰۰۰ تا ۵۰٬۰۰۰ TPM | هزینه و کیفیت را برای بار کاری خود محک بزنید |
| gpt-6.1-sol | کارهای پیچیده | ۲۰٬۰۰۰ تا ۱۰۰٬۰۰۰ TPM | بهبود کیفیت را در برابر هزینهٔ توکن ارزیابی کنید |
| text-embedding-3-large | جست‌وجو، RAG | ۳۰٬۰۰۰ تا ۱۲۰٬۰۰۰ TPM | حجم ورود داده و همچنین ترافیک پرس‌وجو را در نظر بگیرید |
| Whisper | گفتار به متن | برنامه‌ریزی را بر اساس مدت صدا و محدودیت درخواست‌ها انجام دهید | فرمول ظرفیت TPM مدل متنی را به کار نبرید |

TPM به معنی توکن در دقیقه است. ARM `sku.capacity` از **واحدهای ویژهٔ/SKU مدل استفاده می‌کند،**,
نه TPM خام. فرض نکنید که هر واحد همیشه معادل ۱٬۰۰۰ TPM برای یک مدل استدلالی جدید است.
مقدار TPM به‌ازای هر واحد و RPM به‌ازای هر واحد را با
[مستندات سهمیه](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic).
بررسی کنید. این بازه‌ها تقاضای نمونه‌اند، نه توصیه‌ای برای تعیین اندازهٔ ظرفیت.

## پیکربندی AZD برای مدل‌های هوش مصنوعی

### پیکربندی قالب Bicep

استقرار مدل‌ها را از طریق قالب‌های Bicep ایجاد کنید:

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

این نمونه‌ای از زیرساخت با دامنهٔ گروه منابع است که برای **توسعه**, در نظر گرفته شده، نه یک قالب کامل برنامهٔ AZD. حساب اجازهٔ دسترسی به شبکهٔ عمومی را می‌دهد و به احراز هویت با Entra ID/و RBAC (`Cognitive Services OpenAI User` برای فراخواننده‌ها نیاز دارد). محیط تولید به نقطهٔ پایانی خصوصی، DNS و اتصال برنامه نیاز دارد که در فصل ۸ توضیح داده شده‌اند. AZD همچنین به نگاشت پارامترهای قالب اصلی/و منابع میزبان برنامه نیاز دارد؛ برای استقرار کامل از یک نمونهٔ آماده استفاده کنید.

### متغیرهای محیطی

محیط برنامهٔ خود را پیکربندی کنید:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-5.4-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

این نام‌ها را برنامه تعریف می‌کند؛ آن‌ها را به پیکربندی میزبان خود متصل کنید. نقطهٔ پایانی v1 مربوط به Azure OpenAI که در بررسی سلامت زیر استفاده شده، به پارامتر `api-version` نیاز ندارد؛ کلاینت‌های قدیمی‌تر `AzureOpenAI` به آن نیاز دارند، پس از نسل API مورد استفادهٔ برنامهٔ خود پیروی کنید.

## الگوهای استقرار

### الگوی ۱: استقرار در یک منطقه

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

مناسب برای:
- توسعه و آزمایش
- برنامه‌های تک‌بازاری
- بهینه‌سازی هزینه

### الگوی ۲: استقرار چندمنطقه‌ای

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

ویژگی‌های حذف‌شدهٔ حساب/باید شامل SKU باشند؛ این قطعه به شکل فعلی قابل استقرار نیست. مدل‌ها را در هر حساب مستقر کنید و مسیریابی را پیاده‌سازی کنید/و کنترل‌های جابه‌جایی در زمان خرابی و محل نگهداری داده را جداگانه اعمال کنید.

مناسب برای:
- برنامه‌های جهانی
- نیازمندی‌های دسترس‌پذیری بالا
- توزیع بار

### الگوی ۳: استقرار ترکیبی

مدل‌های Microsoft Foundry را با دیگر سرویس‌های هوش مصنوعی ترکیب کنید:

قطعه‌های زیر فرض می‌کنند که نام‌ها و `location` به‌وسیلهٔ قالب دربرگیرنده فراهم شده‌اند.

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

## مدیریت مدل

### کنترل نسخه

نسخه‌های مدل را در پیکربندی برنامه یا IaC خود پیگیری کنید. این JSON نمونه‌ای است که **برنامه تعریف کرده است**, و طرح‌وارهٔ داخلی مدل AZD نیست؛ باید یک نسخهٔ جایگزین را صریحاً پیاده‌سازی و مستقر کنید:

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

### به‌روزرسانی مدل‌ها

از یک هوک AZD برای بررسی دسترس‌پذیریِ فقط‌خواندنی استفاده کنید، سپس IaC را به‌روزرسانی و فراهم‌سازی کنید:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-5.4-mini' && lifecycleStatus=='GenerallyAvailable']"

```

اجرا کنید `azd up` **بیرون از** هوک، تا زیرساخت مدلِ تغییریافته را اعمال و کد را مستقر کنید. هرگز `azd deploy` را از یک `predeploy` هوک اجرا نکنید: این کار همان هوک را به‌صورت بازگشتی راه‌اندازی می‌کند. `azd deploy --timeout 1800` مهلت زمانی استقرار برنامه را افزایش می‌دهد؛ منابع Bicep را به‌روزرسانی نمی‌کند.

### آزمون A/B

منبع نمونهٔ زیر نام استقرار و ظرفیت را انتخاب می‌کند؛ این منبع ایجادکنندهٔ **یک** استقرار است، نه یک آزمون A/B. برای یک آزمایش واقعی، دو منبع استقرار مجزا فراهم کنید، سهم کنترل‌شده‌ای از درخواست‌ها را به هرکدام هدایت کنید و کیفیت، تأخیر و هزینه را مقایسه کنید. این نمونه فرض می‌کند که `openAi` از نمونهٔ حساب وجود دارد:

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

## ملاحظات محیط تولید

### برنامه‌ریزی ظرفیت

ظرفیت موردنیاز را بر اساس الگوهای استفاده محاسبه کنید:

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

خروجی مورد انتظار: `Required capacity: 9100 TPM`. بر مقدار مستندشدهٔ/TPM به‌ازای هر واحدِ
SKU مدل انتخاب‌شده تقسیم کنید، رو به بالا گرد کنید و RPM و برآورد نرخ محدودسازی سرویس را بررسی کنید؛
از جمله بودجهٔ خروجی درخواستی. این برآورد تضمین نمی‌کند که محدودسازی رخ ندهد.

### پیکربندی مقیاس‌گذاری خودکار

مقیاس‌گذاری خودکار را برای Container Apps پیکربندی کنید:

**منبع ناقص است؛:** این `template.scale` تنظیمات را با یک Container App کامل، شامل مکان، محیط مدیریت‌شده، تصویر کانتینر، منابع و ورودی، ادغام کنید. افزایش نمونه‌های تکثیرشده سهمیهٔ مدل را افزایش نمی‌دهد.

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

### بهینه‌سازی هزینه

کنترل‌های هزینه را پیاده‌سازی کنید:

**منبع بودجهٔ نمونه؛:** تعریف کنید `budgetStartDate` به‌عنوان روز اول ماه جاری بر حسب UTC، (برای نمونه، `2026-11-01T00:00:00Z` در این بازبینی)و نشانی تماس را جایگزین کنید. تاریخ شروع باید با محدودیت‌های تاریخ فعلی سرویس مطابقت داشته باشد. بودجه‌ها دربارهٔ داده‌های صورتحساب با تأخیر هشدار می‌دهند؛ هزینه‌کرد را متوقف نمی‌کنند.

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

## پایش و مشاهده‌پذیری

### یکپارچه‌سازی Application Insights

پایش بارهای کاری هوش مصنوعی را پیکربندی کنید:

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

قطعهٔ منبع فرض می‌کند که `applicationInsightsName`, `location`و یک `logAnalyticsWorkspace`موجود است. این قطعه منابع پایش را فراهم می‌کند، اما برنامه را ابزارگذاری نمی‌کند یا سنجه‌های سفارشی نمی‌سازد.

### سنجه‌های سفارشی

سنجه‌های ویژهٔ هوش مصنوعی را پیگیری کنید:

از توزیع پشتیبانی‌شدهٔ [Azure Monitor OpenTelemetry](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)استفاده کنید، نه از `applicationinsights` Python SDK قدیمی. نصب کنید `azure-monitor-opentelemetry`، پیکربندی کنید `APPLICATIONINSIGHTS_CONNECTION_STRING`و هنگام راه‌اندازی، یک‌بار مقداردهی اولیه کنید:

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

این نمونه ارسال ویژگی‌ها را نشان می‌دهد، نه ابزارگذاری واقعی فراخوانی مدل. درخواست واقعی را در یک span قرار دهید تا مدت‌زمان آن اندازه‌گیری شود؛ `dependencies`/`traces` را در Application Insights بررسی کنید. اعلان‌ها، پاسخ‌ها، کلیدها یا پیام‌های خام استثنا که حاوی دادهٔ حساس هستند ارسال نکنید.

### بررسی‌های سلامت

پایش سلامت سرویس هوش مصنوعی را پیاده‌سازی کنید:

نصب کنید `fastapi`, `uvicorn`, `httpx`، و `azure-identity`. نقطهٔ پایانی را تنظیم کنید/و به فراخواننده مجوز `Cognitive Services OpenAI User`بدهید. این **کاوشگر آمادگی** از صفحهٔ دادهٔ Azure OpenAI v1 همراه با Entra ID استفاده می‌کند؛ فراخوانی مدلِ مشمول هزینه انجام می‌دهد. پس از ذخیره با نام `uvicorn health:app` اجرا کنید `health.py`. از یک بررسی سبک‌وزن و جداگانه برای زنده‌بودن استفاده کنید، نتایج آمادگی را محدودسازی نرخ کنید،/و این مسیر را بدون کنترل دسترسی به‌صورت عمومی در دسترس قرار ندهید.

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

انتظار می‌رود: `GET /health/ai-models` برگرداند `200 {"status":"healthy"}` وقتی استقرار گفت‌وگوی پیکربندی‌شده قابل استفاده باشد، یا `503` بدون افشای جزئیات بالادستی. فهرست‌کردن استقرارها عملیاتی در صفحهٔ مدیریت است و کاوشگر سلامت معتبر برای صفحهٔ داده نیست.

## گام‌های بعدی

1. **مرور کنید [راهنمای یکپارچه‌سازی Microsoft Foundry](microsoft-foundry-integration.md)** را برای الگوهای یکپارچه‌سازی سرویس
2. **تکمیل کنید [کارگاه عملی هوش مصنوعی](ai-workshop-lab.md)** را برای تجربهٔ عملی
3. **پیاده‌سازی کنید [رویه‌های هوش مصنوعی محیط تولید](../chapter-08-production/production-ai-practices.md)** را برای استقرارهای سازمانی
4. **بررسی کنید [راهنمای عیب‌یابی هوش مصنوعی](../chapter-07-troubleshooting/ai-troubleshooting.md)** را برای مشکلات رایج

## منابع

- [دسترس‌پذیری مدل‌های Microsoft Foundry](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [مستندات Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [مقیاس‌گذاری Container Apps](https://learn.microsoft.com/azure/container-apps/scale-app)
- [بهینه‌سازی هزینهٔ مدل‌های هوش مصنوعی](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**پیمایش فصل‌ها:**
- **📚 صفحهٔ اصلی دوره**: [AZD برای مبتدیان](../../README.md)
- **📖 فصل فعلی**: فصل ۲ - توسعهٔ هوش مصنوعی‌محور
- **⬅️ قبلی**: [عامل‌های هوش مصنوعی](agents.md)
- **➡️ بعدی**: [کارگاه عملی هوش مصنوعی](ai-workshop-lab.md)
- **🚀 فصل بعدی**: [فصل ۳: پیکربندی](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->