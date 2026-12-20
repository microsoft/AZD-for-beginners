# Azure Developer CLI দিয়ে AI মডেল ডেপ্লয়মেন্ট

**অধ্যায় নেভিগেশন:**
- **📚 কোর্সের হোম**: [নতুনদের জন্য AZD](../../README.md)
- **📖 বর্তমান অধ্যায়**: অধ্যায় ২ - AI-প্রথম ডেভেলপমেন্ট
- **⬅️ পূর্ববর্তী**: [AI এজেন্ট](agents.md)
- **➡️ পরবর্তী**: [AI ওয়ার্কশপ ল্যাব](ai-workshop-lab.md)
- **🚀 পরবর্তী অধ্যায়**: [অধ্যায় ৩: কনফিগারেশন](../chapter-03-configuration/configuration.md)

এই নির্দেশিকায় AZD টেমপ্লেট ব্যবহার করে AI মডেল ডেপ্লয় করার সম্পূর্ণ নির্দেশনা রয়েছে—মডেল নির্বাচন থেকে শুরু করে প্রোডাকশনে ডেপ্লয়মেন্টের ধরন পর্যন্ত।

> **রিলিজ পর্যালোচনা (2026-11-04):** সম্পর্কিত CLI পরিবর্তনগুলো পর্যালোচনা করা হয়েছে `azd` `1.37.2`; মডেলের প্রাপ্যতা, সংস্করণ এবং কোটা অঞ্চল ও সাবস্ক্রিপশনভেদে নির্ভরশীল। `azd deploy --timeout <seconds>` পরিষেবা ডেপ্লয়মেন্টের সময়সীমা নিয়ন্ত্রণ করে, এজেন্ট সক্রিয় হওয়ার নিশ্চয়তা দেয় না। দেখুন [বর্তমান রিলিজ নোট এবং AI মাইগ্রেশন নির্দেশিকা](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

> **মডেল রিফ্রেশ (2026-12-10):** নিচের উদাহরণগুলো ক্যাটালগ-যাচাইকৃত GA মডেল ব্যবহার করে,
> যেগুলো এখন GPT-4.1 সংস্করণ হিসেবে চিহ্নিত `Legacy`. লাইফসাইকেল পরীক্ষা করুন **এবং** SKU/কোটা যাচাই করুন
> প্রতিটি ডেপ্লয়মেন্টের আগে; লিগ্যাসি, অবচিত এবং অবসরপ্রাপ্ত সংস্করণ বাদ দিন। সম্পূর্ণ
> পাসওয়ার্ডবিহীন প্রকল্প ও বর্তমান v1 ক্লায়েন্টের জন্য ব্যবহার করুন
> [স্থানীয় চ্যাট নমুনা](../../examples/azure-openai-chat/README.md).

## সূচিপত্র

- [মডেল নির্বাচনের কৌশল](#model-selection-strategy)
- [AI মডেলের জন্য AZD কনফিগারেশন](#azd-configuration-for-ai-models)
- [ডেপ্লয়মেন্টের ধরন](#deployment-patterns)
- [মডেল ব্যবস্থাপনা](#model-management)
- [প্রোডাকশন-সংক্রান্ত বিবেচনা](#production-considerations)
- [পর্যবেক্ষণ ও অবজার্ভেবিলিটি](#monitoring-and-observability)

## মডেল নির্বাচনের কৌশল

### Microsoft Foundry-তে Azure OpenAI মডেল

আপনার ব্যবহারের ক্ষেত্র অনুযায়ী সঠিক মডেল বেছে নিন:

Bicep-এ মডেল ডেপ্লয়মেন্ট ঘোষণা করুন (নিচে), যেকোনো ইচ্ছামতো `services.*.config.AZURE_OPENAI_MODELS` সেটিংয়ে নয়। AZD এ ধরনের সেটিংকে মডেল রিসোর্সের তালিকা হিসেবে ব্যাখ্যা করে না। কোনো পরিষেবার `project` অ্যাপ্লিকেশনের সোর্স নির্দেশ করে, তার `infra/` ডিরেক্টরি নয়।

উদাহরণগুলোতে ব্যবহার করা হয়েছে `gpt-5.4-mini` সংস্করণ **`2026-03-17`**, `gpt-6.1-sol` সংস্করণ
**`2026-09-29`**, এবং এমবেডিং সংস্করণ **`1`**. এগুলো পর্যালোচনার সময় East US 2-তে
`GenerallyAvailable` হিসেবে তালিকাভুক্ত ছিল। প্রতিটি নির্দিষ্ট মডেল সংস্করণ নিশ্চিত করুন
এবং প্রভিশন করার আগে আপনার অঞ্চলের/অ্যাকাউন্টে ডেপ্লয়মেন্ট SKU যাচাই করুন।

### মডেল ক্যাপাসিটি পরিকল্পনা

| মডেলের ধরন | ব্যবহারের ক্ষেত্র | উদাহরণস্বরূপ টোকেনের চাহিদা | খরচ-সংক্রান্ত বিবেচনা |
|------------|----------|---------------------|-------------------|
| gpt-5.4-mini | চ্যাট, প্রশ্নোত্তর | 10,000-50,000 TPM | আপনার কাজের চাপের জন্য খরচ ও মানের বেঞ্চমার্ক করুন |
| gpt-6.1-sol | জটিল কাজ | 20,000-100,000 TPM | টোকেনের খরচের বিপরীতে মানের উন্নতি মূল্যায়ন করুন |
| text-embedding-3-large | সার্চ, RAG | 30,000-120,000 TPM | ইনজেশন এবং কোয়েরি—দুই ধরনের ট্র্যাফিকই বিবেচনা করুন |
| Whisper | স্পিচ-টু-টেক্সট | অডিওর দৈর্ঘ্য এবং অনুরোধের সীমা ধরে পরিকল্পনা করুন | টেক্সট-মডেলের TPM ক্যাপাসিটি সূত্র প্রয়োগ করবেন না |

TPM-এর অর্থ প্রতি মিনিটে টোকেন। ARM `sku.capacity` ব্যবহার করে **মডেলের/SKU-নির্দিষ্ট একক**,
কাঁচা TPM নয়। ধরে নেবেন না যে আধুনিক রিজনিং
মডেলের ক্ষেত্রে একটি একক মানেই সব সময় 1,000 TPM।
[কোটা-সংক্রান্ত নথি](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic).
এই পরিসরগুলো চাহিদার উদাহরণ, সাইজ নির্ধারণের সুপারিশ নয়।

## AI মডেলের জন্য AZD কনফিগারেশন

### Bicep টেমপ্লেট কনফিগারেশন

Bicep টেমপ্লেটের মাধ্যমে মডেল ডেপ্লয়মেন্ট তৈরি করুন:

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

এটি রিসোর্স-গ্রুপ-স্কোপের **ডেভেলপমেন্ট অবকাঠামোর উদাহরণ**, সম্পূর্ণ AZD অ্যাপ্লিকেশন টেমপ্লেট নয়। অ্যাকাউন্টটি পাবলিক নেটওয়ার্ক অ্যাক্সেসের অনুমতি দেয় এবং কলকারীদের জন্য Entra ID/RBAC প্রমাণীকরণ প্রয়োজন (`Cognitive Services OpenAI User` হিসেবে). প্রোডাকশনের জন্য অধ্যায় ৮-এ বর্ণিত প্রাইভেট এন্ডপয়েন্ট, DNS এবং অ্যাপ্লিকেশন সংযোগ প্রয়োজন। AZD-এর একটি প্রধান টেমপ্লেটও দরকার/প্যারামিটার ম্যাপিং এবং অ্যাপ্লিকেশন-হোস্ট রিসোর্সসহ; সম্পূর্ণ ডেপ্লয়মেন্টের জন্য কার্যকর নমুনা ব্যবহার করুন।

### এনভায়রনমেন্ট ভেরিয়েবল

আপনার অ্যাপ্লিকেশনের পরিবেশ কনফিগার করুন:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-5.4-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

এগুলো অ্যাপ্লিকেশন-নির্ধারিত নাম; হোস্ট কনফিগারেশনের সঙ্গে যুক্ত করুন। নিচের স্বাস্থ্য পরীক্ষায় ব্যবহৃত Azure OpenAI v1 এন্ডপয়েন্টে তারিখযুক্ত `api-version` কোয়েরি প্যারামিটারের প্রয়োজন নেই; পুরোনো `AzureOpenAI` ক্লায়েন্টে এটি লাগে, তাই আপনার অ্যাপ্লিকেশনে ব্যবহৃত API প্রজন্ম অনুসরণ করুন।

## ডেপ্লয়মেন্টের ধরন

### ধরন ১: একক-অঞ্চলে ডেপ্লয়মেন্ট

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

উপযোগী:
- ডেভেলপমেন্ট ও পরীক্ষার জন্য
- একক-বাজারের অ্যাপ্লিকেশনের জন্য
- খরচ অপ্টিমাইজ করার জন্য

### ধরন ২: বহু-অঞ্চলে ডেপ্লয়মেন্ট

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

বাদ দেওয়া অ্যাকাউন্ট প্রপার্টিগুলো/SKU অবশ্যই দিতে হবে; যেমন লেখা হয়েছে, এই অংশ ডেপ্লয় করা যাবে না। প্রতিটি অ্যাকাউন্টে মডেল ডেপ্লয় করুন এবং রাউটিং/ফেলওভার ও ডেটা-রেসিডেন্সি নিয়ন্ত্রণ আলাদাভাবে বাস্তবায়ন করুন।

উপযোগী:
- বিশ্বব্যাপী অ্যাপ্লিকেশনের জন্য
- উচ্চ প্রাপ্যতার প্রয়োজনীয়তার জন্য
- লোড বণ্টনের জন্য

### ধরন ৩: হাইব্রিড ডেপ্লয়মেন্ট

Microsoft Foundry মডেলের সঙ্গে অন্যান্য AI পরিষেবা মিলিয়ে ব্যবহার করুন:

নিচের অংশগুলো ধরে নেয় যে নাম এবং `location` অন্তর্ভুক্তকারী টেমপ্লেট সরবরাহ করেছে।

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

## মডেল ব্যবস্থাপনা

### সংস্করণ নিয়ন্ত্রণ

আপনার অ্যাপ্লিকেশনের কনফিগারেশন বা IaC-তে মডেলের সংস্করণ ট্র্যাক করুন। এই JSON হলো **অ্যাপ্লিকেশন-নির্ধারিত উদাহরণ**, অন্তর্নির্মিত AZD মডেল স্কিমা নয়; ফলব্যাক স্পষ্টভাবে বাস্তবায়ন ও ডেপ্লয় করতে হবে:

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

### মডেল আপডেট

শুধু-পঠনযোগ্য প্রাপ্যতা যাচাইয়ের জন্য AZD হুক ব্যবহার করুন, তারপর IaC আপডেট করে প্রভিশন করুন:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-5.4-mini' && lifecycleStatus=='GenerallyAvailable']"

```

চালান `azd up` **হুকের বাইরে** পরিবর্তিত মডেল অবকাঠামো প্রয়োগ ও কোড ডেপ্লয় করতে। কখনোই কল করবেন না `azd deploy` কোনো `predeploy` হুক থেকে: এতে একই হুক পুনরাবৃত্তভাবে চালু হয়। `azd deploy --timeout 1800` অ্যাপ্লিকেশন ডেপ্লয়মেন্টের সময়সীমা বাড়ায়; এটি Bicep রিসোর্স আপডেট করে না।

### A/B পরীক্ষা

নিচের উদাহরণস্বরূপ রিসোর্সটি একটি ডেপ্লয়মেন্টের নাম ও ক্যাপাসিটি বেছে নেয়; এটি তৈরি করে **একটি** ডেপ্লয়মেন্ট, A নয়/B পরীক্ষা। প্রকৃত পরীক্ষার জন্য দুটি স্বতন্ত্র ডেপ্লয়মেন্ট রিসোর্স প্রভিশন করুন, প্রতিটিতে অনুরোধের একটি নিয়ন্ত্রিত অংশ পাঠান এবং মান, ল্যাটেন্সি ও খরচ তুলনা করুন। এতে অ্যাকাউন্টের উদাহরণ থেকে `openAi` ধরে নেওয়া হয়েছে:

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

## প্রোডাকশন-সংক্রান্ত বিবেচনা

### ক্যাপাসিটি পরিকল্পনা

ব্যবহারের ধরন অনুযায়ী প্রয়োজনীয় ক্যাপাসিটি হিসাব করুন:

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

প্রত্যাশিত আউটপুট: `Required capacity: 9100 TPM`. নির্বাচিত মডেলের/SKU-এর
নথিভুক্ত TPM-প্রতি-একক দিয়ে ভাগ করুন, পরের পূর্ণসংখ্যায় উন্নীত করুন এবং RPM ও পরিষেবার রেট-লিমিট অনুমান যাচাই করুন,
অনুরোধকৃত আউটপুট বাজেটসহ। এই অনুমান থ্রটলিং হবে না—এমন নিশ্চয়তা দেয় না।

### অটো-স্কেলিং কনফিগারেশন

Container Apps-এর জন্য অটো-স্কেলিং কনফিগার করুন:

**আংশিক রিসোর্স:** সেটিংগুলোকে `template.scale` লোকেশন, ম্যানেজড এনভায়রনমেন্ট, কনটেইনার ইমেজ, রিসোর্স এবং ইনগ্রেসসহ সম্পূর্ণ Container App-এর সঙ্গে একত্র করুন। রিপ্লিকা স্কেল করলেও মডেলের কোটা বাড়ে না।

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

### খরচ অপ্টিমাইজেশন

খরচ নিয়ন্ত্রণ বাস্তবায়ন করুন:

**উদাহরণস্বরূপ বাজেট রিসোর্স:** নির্ধারণ করুন `budgetStartDate` UTC-তে চলতি মাসের প্রথম দিন হিসেবে (উদাহরণস্বরূপ `2026-11-01T00:00:00Z` এই পর্যালোচনার জন্য)এবং যোগাযোগের ঠিকানা বদলে দিন। শুরুর তারিখটি পরিষেবার বর্তমান তারিখ-সংক্রান্ত সীমাবদ্ধতা পূরণ করতে হবে। বাজেট বিলিংয়ের বিলম্বিত ডেটা সম্পর্কে সতর্ক করে; খরচ বন্ধ করে না।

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

## পর্যবেক্ষণ ও অবজার্ভেবিলিটি

### Application Insights ইন্টিগ্রেশন

AI কাজের চাপের জন্য মনিটরিং কনফিগার করুন:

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

রিসোর্স অংশটি ধরে নেয় `applicationInsightsName`, `location`, এবং একটি বিদ্যমান `logAnalyticsWorkspace`। এটি মনিটরিং প্রভিশন করে, কিন্তু অ্যাপটিকে ইনস্ট্রুমেন্ট করে না বা কাস্টম মেট্রিক তৈরি করে না।

### কাস্টম মেট্রিক

AI-নির্দিষ্ট মেট্রিক ট্র্যাক করুন:

সমর্থিত [Azure Monitor OpenTelemetry ডিস্ট্রিবিউশন](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)ব্যবহার করুন, লিগ্যাসি `applicationinsights` Python SDK নয়। ইনস্টল করুন `azure-monitor-opentelemetry`, কনফিগার করুন `APPLICATIONINSIGHTS_CONNECTION_STRING`, এবং চালুর সময় একবার ইনিশিয়ালাইজ করুন:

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

এটি অ্যাট্রিবিউট নির্গমনের উদাহরণ, প্রকৃত মডেল-কল ইনস্ট্রুমেন্টেশনের নয়। সময়কাল মাপতে প্রকৃত অনুরোধটিকে একটি স্প্যানে আবদ্ধ করুন; পরীক্ষা করুন `dependencies`/`traces` Application Insights-এ। সংবেদনশীল ডেটাযুক্ত প্রম্পট, প্রতিক্রিয়া, কী বা কাঁচা ব্যতিক্রম বার্তা পাঠাবেন না।

### স্বাস্থ্য পরীক্ষা

AI পরিষেবার স্বাস্থ্য মনিটরিং বাস্তবায়ন করুন:

ইনস্টল করুন `fastapi`, `uvicorn`, `httpx`, এবং `azure-identity`। এন্ডপয়েন্ট সেট করুন/উপরের ডেপ্লয়মেন্ট ভেরিয়েবল এবং কলকারীকে অনুমতি দিন `Cognitive Services OpenAI User`। এই **প্রস্তুতি যাচাই** Entra ID-সহ Azure OpenAI v1 ডেটা প্লেন ব্যবহার করে; এতে বিলযোগ্য মডেল কল হয়। চালান `uvicorn health:app` হিসেবে সংরক্ষণ করার পর `health.py`। আলাদা হালকা লিভনেস চেক ব্যবহার করুন, রেট-লিমিট করুন/ক্যাশ করা প্রস্তুতির ফলাফল, এবং অ্যাক্সেস নিয়ন্ত্রণ ছাড়া এই রুটটি সর্বসাধারণের জন্য প্রকাশ করবেন না।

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

প্রত্যাশিত ফল: `GET /health/ai-models` ফেরত দেয় `200 {"status":"healthy"}` যখন কনফিগার করা চ্যাট ডেপ্লয়মেন্ট ব্যবহারযোগ্য, অথবা `503` আপস্ট্রিমের বিস্তারিত প্রকাশ না করেই। ডেপ্লয়মেন্ট তালিকাভুক্ত করা ম্যানেজমেন্ট-প্লেনের কাজ এবং এটি বৈধ ডেটা-প্লেন স্বাস্থ্য পরীক্ষা নয়।

## পরবর্তী পদক্ষেপ

1. **পর্যালোচনা করুন [Microsoft Foundry ইন্টিগ্রেশন নির্দেশিকা](microsoft-foundry-integration.md)** পরিষেবা ইন্টিগ্রেশনের ধরন সম্পর্কে
2. **সম্পন্ন করুন [AI ওয়ার্কশপ ল্যাব](ai-workshop-lab.md)** ব্যবহারিক অভিজ্ঞতার জন্য
3. **বাস্তবায়ন করুন [প্রোডাকশনের AI অনুশীলন](../chapter-08-production/production-ai-practices.md)** এন্টারপ্রাইজ ডেপ্লয়মেন্টের জন্য
4. **দেখুন [AI সমস্যা সমাধান নির্দেশিকা](../chapter-07-troubleshooting/ai-troubleshooting.md)** সাধারণ সমস্যার জন্য

## রিসোর্স

- [Microsoft Foundry মডেলের প্রাপ্যতা](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Azure Developer CLI ডকুমেন্টেশন](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Container Apps স্কেলিং](https://learn.microsoft.com/azure/container-apps/scale-app)
- [AI মডেলের খরচ অপ্টিমাইজেশন](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**অধ্যায় নেভিগেশন:**
- **📚 কোর্সের হোম**: [নতুনদের জন্য AZD](../../README.md)
- **📖 বর্তমান অধ্যায়**: অধ্যায় ২ - AI-প্রথম ডেভেলপমেন্ট
- **⬅️ পূর্ববর্তী**: [AI এজেন্ট](agents.md)
- **➡️ পরবর্তী**: [AI ওয়ার্কশপ ল্যাব](ai-workshop-lab.md)
- **🚀 পরবর্তী অধ্যায়**: [অধ্যায় ৩: কনফিগারেশন](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->