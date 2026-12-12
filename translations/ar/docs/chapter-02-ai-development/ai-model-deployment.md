# نشر نماذج الذكاء الاصطناعي باستخدام Azure Developer CLI

**التنقل بين الفصول:**
- **📚 الصفحة الرئيسية للدورة**: [AZD للمبتدئين](../../README.md)
- **📖 الفصل الحالي**: الفصل 2 - التطوير المرتكز على الذكاء الاصطناعي
- **⬅️ السابق**: [وكلاء الذكاء الاصطناعي](agents.md)
- **➡️ التالي**: [مختبر ورشة عمل الذكاء الاصطناعي](ai-workshop-lab.md)
- **🚀 الفصل التالي**: [الفصل 3: التكوين](../chapter-03-configuration/configuration.md)

يقدم هذا الدليل تعليمات شاملة لنشر نماذج الذكاء الاصطناعي باستخدام قوالب AZD، ويغطي كل شيء بدءًا من اختيار النموذج وصولًا إلى أنماط النشر في بيئة الإنتاج.

> **مراجعة الإصدار (2026-11-04):** تمت مراجعة تغييرات CLI ذات الصلة مقارنةً بـ `azd` `1.37.2`؛ ويظل توفر النماذج وإصداراتها والحصة النسبية معتمدًا على المنطقة والاشتراك. `azd deploy --timeout <seconds>` يتحكم في نافذة نشر الخدمة، وليس ضمانًا لتفعيل الوكيل. راجع [ملاحظات الإصدار الحالية وإرشادات ترحيل الذكاء الاصطناعي](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

> **تحديث النماذج (2026-12-10):** تستخدم الأمثلة أدناه نماذج GA تم التحقق منها في الكتالوج،
> وليست إصدارات GPT-4.1 التي تحمل الآن تسمية `Legacy`دورة الحياة **و** SKU/قبل
> كل عملية نشر؛ واستبعد الإصدارات القديمة والمتوقفة والمهملة. للحصول على مشروع كامل بلا كلمات مرور وعميل v1 حديث، استخدم
> عينة الدردشة المحلية
> [عينة الدردشة المحلية](../../examples/azure-openai-chat/README.md).

## جدول المحتويات

- [استراتيجية اختيار النموذج](#model-selection-strategy)
- [تكوين AZD لنماذج الذكاء الاصطناعي](#azd-configuration-for-ai-models)
- [أنماط النشر](#deployment-patterns)
- [إدارة النماذج](#model-management)
- [اعتبارات الإنتاج](#production-considerations)
- [المراقبة وقابلية الملاحظة](#monitoring-and-observability)

## استراتيجية اختيار النموذج

### نماذج Azure OpenAI في Microsoft Foundry

اختر النموذج المناسب لحالة الاستخدام:

صرّح بعمليات نشر النماذج في Bicep (أدناه)، وليس في `services.*.config.AZURE_OPENAI_MODELS` الإعدادات العشوائية. لا يفسر AZD مثل هذا الإعداد على أنه قائمة بموارد النماذج. إن `project` الخاصة بالخدمة تشير إلى مصدر التطبيق، وليس إلى `infra/` دليلها.

تستخدم الأمثلة `gpt-5.4-mini` الإصدار **`2026-03-17`**, `gpt-6.1-sol` الإصدار
**`2026-09-29`**, وإصدار التضمين **`1`**. وقد أُدرجت باعتبارها
`GenerallyAvailable` في East US 2 وقت المراجعة. تحقّق من إصدار النموذج المحدد
ورمز SKU للنشر في منطقتك/وحسابك قبل التوفير.

### تخطيط سعة النماذج

| نوع النموذج | حالة الاستخدام | الطلب التوضيحي على الرموز | اعتبارات التكلفة |
|------------|----------|---------------------|-------------------|
| gpt-5.4-mini | الدردشة، والأسئلة والأجوبة | 10,000-50,000 TPM | قارن التكلفة والجودة وفقًا لعبء العمل لديك |
| gpt-6.1-sol | المهام المعقدة | 20,000-100,000 TPM | قيّم مكاسب الجودة مقابل تكلفة الرموز |
| text-embedding-3-large | البحث، وRAG | 30,000-120,000 TPM | ضع في الحسبان حركة مرور الاستيعاب والاستعلامات |
| Whisper | تحويل الكلام إلى نص | خطط بناءً على مدة الصوت وحدود الطلبات | لا تطبق معادلة سعة TPM الخاصة بالنماذج النصية |

تعني TPM عدد الرموز في الدقيقة. أما ARM `sku.capacity` فيستخدم **النموذج/وحدات خاصة برمز SKU،**,
وليس TPM خامًا. لا تفترض أن الوحدة الواحدة تعني دائمًا 1,000 TPM لنموذج استدلال حديث.
تحقّق من كلٍّ من TPM لكل وحدة وRPM لكل وحدة بالرجوع إلى
[وثائق الحصة النسبية](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic).
هذه النطاقات توضيحية للطلب، وليست توصيات لتحديد الحجم.

## تكوين AZD لنماذج الذكاء الاصطناعي

### تكوين قالب Bicep

أنشئ عمليات نشر النماذج من خلال قوالب Bicep:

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

هذا مثال لبنية تحتية محددة النطاق على مستوى مجموعة الموارد **لأغراض التطوير**, وليس قالب تطبيق AZD كاملًا. يسمح الحساب بالوصول إلى الشبكة العامة ويتطلب مصادقة Entra ID/باستخدام RBAC (`Cognitive Services OpenAI User` للمتصلين). يتطلب الإنتاج نقطة النهاية الخاصة وDNS واتصال التطبيق الموضح في الفصل 8. يحتاج AZD أيضًا إلى ربط معلمات القالب الرئيسي/وموارد مضيف التطبيق؛ استخدم عينة عاملة لنشر كامل.

### متغيرات البيئة

هيّئ بيئة التطبيق:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-5.4-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

هذه أسماء يحددها التطبيق؛ اربطها بتكوين المضيف. لا تتطلب نقطة نهاية Azure OpenAI v1 المستخدمة في فحص السلامة أدناه `api-version` معلمة الاستعلام؛ بينما تتطلبها `AzureOpenAI` العملاء الأقدم، لذا اتبع جيل API الذي يستخدمه تطبيقك.

## أنماط النشر

### النمط 1: النشر في منطقة واحدة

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

الأنسب لـ:
- التطوير والاختبار
- التطبيقات الموجهة إلى سوق واحدة
- تحسين التكلفة

### النمط 2: النشر في مناطق متعددة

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

خصائص الحساب المحذوفة/يجب توفير SKU؛ فهذا الجزء غير قابل للنشر كما هو مكتوب. انشر النماذج في كل حساب ونفّذ التوجيه/والتجاوز عند الفشل وضوابط إقامة البيانات كلًّا على حدة.

الأنسب لـ:
- التطبيقات العالمية
- متطلبات التوفر العالي
- توزيع الحمل

### النمط 3: النشر المختلط

اجمع بين نماذج Microsoft Foundry وخدمات الذكاء الاصطناعي الأخرى:

تفترض الأجزاء التالية أن الأسماء و `location` يتم توفيرهما بواسطة القالب الحاوي.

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

## إدارة النماذج

### التحكم في الإصدارات

تتبّع إصدارات النماذج في تكوين تطبيقك أو في البنية التحتية كتعليمة برمجية (IaC). هذا JSON مثال **يحدده التطبيق**, وليس مخطط نماذج مضمّنًا في AZD؛ يجب تنفيذ النموذج الاحتياطي ونشره صراحةً:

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

### تحديثات النماذج

استخدم خطاف AZD للتحقق من التوفر للقراءة فقط، ثم حدّث IaC ووفّره:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-5.4-mini' && lifecycleStatus=='GenerallyAvailable']"

```

شغّل `azd up` **خارج** الخطاف لتطبيق تغييرات بنية النماذج ونشر التعليمات البرمجية. لا تستدعِ مطلقًا `azd deploy` من `predeploy` خطاف: إذ يؤدي ذلك إلى تشغيل الخطاف نفسه بشكل متكرر. `azd deploy --timeout 1800` يوسّع مهلة نشر التطبيق؛ ولا يحدّث موارد Bicep.

### اختبار/A/B

يختار المورد التوضيحي أدناه اسم نشر وسعة؛ وينشئ **عملية نشر واحدة** وليس اختبار A/B. لإجراء تجربة فعلية، وفّر موردي نشر منفصلين، ووجّه نسبة مضبوطة من الطلبات إلى كلٍّ منهما، ثم قارن الجودة ووقت الاستجابة والتكلفة. ويفترض وجود `openAi` من مثال الحساب:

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

## اعتبارات الإنتاج

### تخطيط السعة

احسب السعة المطلوبة استنادًا إلى أنماط الاستخدام:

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

الناتج المتوقع: `Required capacity: 9100 TPM`. اقسم على/رمز SKU الخاص بالنموذج
TPM الموثّق لكل وحدة، وقرّب الناتج إلى العدد الصحيح الأعلى، وتحقق من RPM وتقدير حدود معدل الخدمة،
بما يشمل ميزانية الرموز المطلوبة للناتج. لا يضمن هذا التقدير عدم حدوث تقييد.

### تكوين التوسع التلقائي

هيّئ التوسع التلقائي لـ Container Apps:

**مورد جزئي:** ادمج `template.scale` الإعدادات مع تطبيق Container App مكتمل يتضمن الموقع والبيئة المُدارة وصورة الحاوية والموارد والدخول. لا يؤدي توسيع النسخ المتماثلة إلى زيادة حصة النموذج.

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

### تحسين التكلفة

طبّق ضوابط التكلفة:

**مورد ميزانية توضيحي:** حدّد `budgetStartDate` باعتباره اليوم الأول من الشهر الحالي وفق التوقيت العالمي المنسق (UTC) (على سبيل المثال `2026-11-01T00:00:00Z` لهذه المراجعة)، واستبدل عنوان جهة الاتصال. يجب أن يستوفي تاريخ البدء قيود التاريخ الحالية للخدمة. تُصدر الميزانيات تنبيهات استنادًا إلى بيانات الفوترة المتأخرة؛ لكنها لا توقف الإنفاق.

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

## المراقبة وقابلية الملاحظة

### التكامل مع Application Insights

هيّئ المراقبة لأعباء عمل الذكاء الاصطناعي:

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

يفترض جزء المورد وجود `applicationInsightsName`, `location`و `logAnalyticsWorkspace`. وهو يوفّر موارد المراقبة، لكنه لا يضيف أدوات قياس للتطبيق أو ينشئ مقاييس مخصصة.

### المقاييس المخصصة

تتبّع المقاييس الخاصة بالذكاء الاصطناعي:

استخدم الحزمة [المدعومة من Azure Monitor OpenTelemetry](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)بدلًا من `applicationinsights` مجموعة تطوير البرامج (SDK) القديمة لـ Python. ثبّت `azure-monitor-opentelemetry`وهيّئ `APPLICATIONINSIGHTS_CONNECTION_STRING`وبدء التشغيل مرة واحدة عند بدء التطبيق:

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

يوضح هذا إصدار السمات، وليس قياسًا فعليًا لاستدعاءات النموذج. أدرج الطلب الفعلي داخل نطاق لقياس مدته؛ وافحص `dependencies`/`traces` في Application Insights. لا ترسل المطالبات أو الاستجابات أو المفاتيح أو رسائل الاستثناءات الخام التي تحتوي على بيانات حساسة.

### فحوصات السلامة

نفّذ مراقبة سلامة خدمة الذكاء الاصطناعي:

ثبّت `fastapi`, `uvicorn`, `httpx`و `azure-identity`. عيّن متغيرات النشر لنقطة النهاية/المذكورة أعلاه وامنح المستدعي `Cognitive Services OpenAI User`. مسبار **الجاهزية** يستخدم مستوى بيانات Azure OpenAI v1 مع Entra ID؛ ويُجري استدعاءً للنموذج خاضعًا للفوترة. شغّله باستخدام `uvicorn health:app` بعد الحفظ باسم `health.py`. استخدم فحصًا منفصلًا وخفيفًا للتأكد من أن التطبيق يعمل، وحدّد معدل الطلبات،/وخزّن نتائج فحص الجاهزية مؤقتًا، ولا تعرض هذا المسار للعامة دون ضوابط وصول.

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

المتوقع: `GET /health/ai-models` يعيد `200 {"status":"healthy"}` عندما يكون نشر الدردشة المُهيأ قابلًا للاستخدام، أو `503` دون كشف تفاصيل الخدمة الوسيطة. إن سرد عمليات النشر عملية على مستوى الإدارة، ولا يُعد فحصًا صالحًا لسلامة مستوى البيانات.

## الخطوات التالية

1. **راجع [دليل التكامل مع Microsoft Foundry](microsoft-foundry-integration.md)** للاطلاع على أنماط تكامل الخدمات
2. **أكمل [مختبر ورشة عمل الذكاء الاصطناعي](ai-workshop-lab.md)** لاكتساب خبرة عملية
3. **طبّق [ممارسات الذكاء الاصطناعي في بيئة الإنتاج](../chapter-08-production/production-ai-practices.md)** لعمليات نشر المؤسسات
4. **استكشف [دليل استكشاف أخطاء الذكاء الاصطناعي وإصلاحها](../chapter-07-troubleshooting/ai-troubleshooting.md)** للتعرّف على المشكلات الشائعة

## الموارد

- [توفر نماذج Microsoft Foundry](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [وثائق Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [توسيع نطاق Container Apps](https://learn.microsoft.com/azure/container-apps/scale-app)
- [تحسين تكلفة نماذج الذكاء الاصطناعي](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**التنقل بين الفصول:**
- **📚 الصفحة الرئيسية للدورة**: [AZD للمبتدئين](../../README.md)
- **📖 الفصل الحالي**: الفصل 2 - التطوير المرتكز على الذكاء الاصطناعي
- **⬅️ السابق**: [وكلاء الذكاء الاصطناعي](agents.md)
- **➡️ التالي**: [مختبر ورشة عمل الذكاء الاصطناعي](ai-workshop-lab.md)
- **🚀 الفصل التالي**: [الفصل 3: التكوين](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->