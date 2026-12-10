# Azure Developer CLI দিয়ে AI মডেল ডিপ্লয়মেন্ট

**অধ্যায় নেভিগেশন:**
- **📚 কোর্সের হোম**: [নতুনদের জন্য AZD](../../README.md)
- **📖 বর্তমান অধ্যায়**: অধ্যায় ২ - AI-প্রথম উন্নয়ন
- **⬅️ পূর্ববর্তী**: [AI এজেন্ট](agents.md)
- **➡️ পরবর্তী**: [AI ওয়ার্কশপ ল্যাব](ai-workshop-lab.md)
- **🚀 পরবর্তী অধ্যায়**: [অধ্যায় ৩: কনফিগারেশন](../chapter-03-configuration/configuration.md)

এই নির্দেশিকায় AZD টেমপ্লেট ব্যবহার করে AI মডেল ডিপ্লয় করার বিস্তারিত নির্দেশনা রয়েছে—মডেল নির্বাচন থেকে শুরু করে প্রোডাকশনে ডিপ্লয়মেন্টের ধরন পর্যন্ত।

> **রিলিজ পর্যালোচনা (2026-11-04):** সংশ্লিষ্ট CLI পরিবর্তনগুলো পর্যালোচনা করা হয়েছে `azd` `1.37.2`; মডেলের উপলভ্যতা, সংস্করণ এবং কোটা অঞ্চল ও সাবস্ক্রিপশনভেদে পরিবর্তিত হয়। `azd deploy --timeout <seconds>` পরিষেবা ডিপ্লয়মেন্টের সময়সীমা নিয়ন্ত্রণ করে, এজেন্ট সক্রিয় হওয়ার নিশ্চয়তা দেয় না। দেখুন [বর্তমান রিলিজ নোট এবং AI মাইগ্রেশন নির্দেশিকা](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

## সূচিপত্র

- [মডেল নির্বাচনের কৌশল](#model-selection-strategy)
- [AI মডেলের জন্য AZD কনফিগারেশন](#azd-configuration-for-ai-models)
- [ডিপ্লয়মেন্টের ধরন](#deployment-patterns)
- [মডেল ব্যবস্থাপনা](#model-management)
- [প্রোডাকশন-সংক্রান্ত বিবেচনা](#production-considerations)
- [মনিটরিং ও পর্যবেক্ষণযোগ্যতা](#monitoring-and-observability)

## মডেল নির্বাচনের কৌশল

### Microsoft Foundry-তে Azure OpenAI মডেল

আপনার ব্যবহারের ক্ষেত্র অনুযায়ী উপযুক্ত মডেল বেছে নিন:

Bicep-এ মডেল ডিপ্লয়মেন্ট ঘোষণা করুন (নিচে), ইচ্ছামতো `services.*.config.AZURE_OPENAI_MODELS` সেটিংসে নয়। AZD এমন কোনো সেটিংকে মডেল রিসোর্সের তালিকা হিসেবে ব্যাখ্যা করে না। কোনো পরিষেবার `project` অ্যাপ্লিকেশনের সোর্সের দিকে নির্দেশ করে, তার `infra/` ডিরেক্টরির দিকে নয়।

উদাহরণগুলোতে প্রকাশিত `gpt-4.1-mini` সংস্করণ **`2025-04-14`** এবং এমবেডিং সংস্করণ **`1`**. প্রভিশন করার আগে নিশ্চিত করুন যে আপনার লক্ষ্য অঞ্চলে মডেল সংস্করণ ও ডিপ্লয়মেন্ট SKU সমর্থিত/অ্যাকাউন্টে।

### মডেলের সক্ষমতা পরিকল্পনা

| মডেলের ধরন | ব্যবহারের ক্ষেত্র | আনুমানিক টোকেনের চাহিদা | খরচ-সংক্রান্ত বিবেচনা |
|------------|----------|---------------------|-------------------|
| gpt-4.1-mini | চ্যাট, প্রশ্নোত্তর | ১০,০০০-৫০,০০০ TPM | আপনার কাজের চাপের জন্য খরচ ও গুণমান যাচাই করুন |
| gpt-4.1 | জটিল কাজ | ২০,০০০-১,০০,০০০ TPM | টোকেনের খরচের তুলনায় গুণমানের উন্নতি যাচাই করুন |
| text-embedding-3-large | সার্চ, RAG | ৩০,০০০-১,২০,০০০ TPM | ইনজেশন এবং কোয়েরি—দুই ধরনের ট্র্যাফিকই হিসাব করুন |
| Whisper | বক্তৃতা থেকে টেক্সট | অডিওর সময়কাল এবং অনুরোধের সীমা ধরে পরিকল্পনা করুন | টেক্সট মডেলের TPM সক্ষমতার সূত্র প্রয়োগ করবেন না |

TPM অর্থ প্রতি মিনিটে টোকেন। এই Standard টেক্সট ডিপ্লয়মেন্টগুলোর ক্ষেত্রে, ARM `sku.capacity` হয় **১,০০০-TPM এককে**, পৃথক TPM নয় (সক্ষমতা `10` অর্থ ১০,০০০ TPM). RPM-থেকে-TPM অনুপাত মডেলভেদে/এবং ডিপ্লয়মেন্টের ধরনভেদে পরিবর্তিত হয়; উভয় সীমা যাচাই করুন [কোটা সংক্রান্ত নথিপত্রে](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic). এই পরিসরগুলো উদাহরণ, সক্ষমতা নির্ধারণের সুপারিশ নয়।

## AI মডেলের জন্য AZD কনফিগারেশন

### Bicep টেমপ্লেট কনফিগারেশন

Bicep টেমপ্লেটের মাধ্যমে মডেল ডিপ্লয়মেন্ট তৈরি করুন:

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

এটি resource-group-পরিসরের একটি **উন্নয়ন অবকাঠামোর উদাহরণ**, —সম্পূর্ণ AZD অ্যাপ্লিকেশন টেমপ্লেট নয়। অ্যাকাউন্টে পাবলিক নেটওয়ার্ক অ্যাক্সেসের অনুমতি আছে এবং Entra ID/RBAC প্রমাণীকরণ (`Cognitive Services OpenAI User` কলকারীদের জন্য প্রয়োজন). প্রোডাকশনের জন্য অধ্যায় ৮-এ বর্ণিত private endpoint, DNS এবং অ্যাপ্লিকেশন সংযোগ প্রয়োজন। AZD-এর একটি প্রধান টেমপ্লেটও দরকার/প্যারামিটার ম্যাপিং এবং অ্যাপ্লিকেশন-হোস্ট রিসোর্স; পূর্ণ ডিপ্লয়মেন্টের জন্য কার্যকর নমুনা ব্যবহার করুন।

### এনভায়রনমেন্ট ভেরিয়েবল

আপনার অ্যাপ্লিকেশনের এনভায়রনমেন্ট কনফিগার করুন:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-4.1-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

এগুলো অ্যাপ্লিকেশন-নির্ধারিত নাম; আপনার হোস্ট কনফিগারেশনের সঙ্গে যুক্ত করুন। নিচের স্বাস্থ্য যাচাইয়ে ব্যবহৃত Azure OpenAI v1 endpoint-এ তারিখযুক্ত `api-version` কোয়েরি প্যারামিটারের প্রয়োজন নেই; পুরোনো `AzureOpenAI` ক্লায়েন্টগুলোর ক্ষেত্রে এটি লাগে, তাই আপনার অ্যাপ্লিকেশনে ব্যবহৃত API প্রজন্ম অনুসরণ করুন।

## ডিপ্লয়মেন্টের ধরন

### ধরন ১: একক-অঞ্চলে ডিপ্লয়মেন্ট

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

যেসব ক্ষেত্রে উপযোগী:
- উন্নয়ন ও পরীক্ষা
- একটি বাজারের জন্য তৈরি অ্যাপ্লিকেশন
- খরচ অপ্টিমাইজ করা

### ধরন ২: বহু-অঞ্চলে ডিপ্লয়মেন্ট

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

বাদ দেওয়া অ্যাকাউন্ট প্রপার্টিগুলোর/SKU সরবরাহ করতে হবে; এই অংশটি যেমন লেখা আছে, তেমনভাবে ডিপ্লয় করা যাবে না। প্রতিটি অ্যাকাউন্টে মডেল ডিপ্লয় করুন এবং আলাদাভাবে রাউটিং/ফেইলওভার ও ডেটা-রেসিডেন্সি নিয়ন্ত্রণ বাস্তবায়ন করুন।

যেসব ক্ষেত্রে উপযোগী:
- বিশ্বব্যাপী ব্যবহারের জন্য তৈরি অ্যাপ্লিকেশন
- উচ্চ প্রাপ্যতার প্রয়োজন
- লোড বিতরণ

### ধরন ৩: হাইব্রিড ডিপ্লয়মেন্ট

Microsoft Foundry Models-কে অন্যান্য AI পরিষেবার সঙ্গে একত্র করুন:

নিচের অংশগুলো ধরে নেয় যে নাম এবং `location` কনটেইনিং টেমপ্লেটে সরবরাহ করা হয়েছে।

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

আপনার অ্যাপ্লিকেশনের কনফিগারেশন বা IaC-তে মডেলের সংস্করণ ট্র্যাক করুন। এই JSON হলো একটি **অ্যাপ্লিকেশন-নির্ধারিত উদাহরণ**, —এটি AZD-এর অন্তর্নির্মিত মডেল স্কিমা নয়; ফলব্যাক স্পষ্টভাবে বাস্তবায়ন ও ডিপ্লয় করতে হবে:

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

### মডেল হালনাগাদ

শুধু-পঠনযোগ্য উপলভ্যতা যাচাইয়ের জন্য AZD হুক ব্যবহার করুন, তারপর IaC হালনাগাদ করে প্রভিশন করুন:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-4.1-mini']"

```

চালান `azd up` **বাইরে** পরিবর্তিত মডেল অবকাঠামো প্রয়োগ ও কোড ডিপ্লয় করতে হুকটি ব্যবহার করুন। কখনোই `azd deploy` কোনো `predeploy` হুক থেকে কল করবেন না: এতে একই হুক বারবার চালু হবে। `azd deploy --timeout 1800` অ্যাপ্লিকেশন ডিপ্লয়মেন্টের সময়সীমা বাড়ায়; এটি Bicep রিসোর্স হালনাগাদ করে না।

### A/B পরীক্ষা

নিচের উদাহরণ রিসোর্সটি একটি ডিপ্লয়মেন্টের নাম ও সক্ষমতা নির্ধারণ করে; এটি তৈরি করে **একটি** ডিপ্লয়মেন্ট, A/B পরীক্ষা নয়। প্রকৃত পরীক্ষা চালাতে দুটি স্বতন্ত্র ডিপ্লয়মেন্ট রিসোর্স প্রভিশন করুন, প্রতিটিতে নিয়ন্ত্রিত সংখ্যক অনুরোধ পাঠান এবং গুণমান, লেটেন্সি ও খরচের তুলনা করুন। এটি ধরে নেয় যে `openAi` অ্যাকাউন্টের উদাহরণ থেকে সরবরাহ করা হয়েছে:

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

## প্রোডাকশন-সংক্রান্ত বিবেচনা

### সক্ষমতা পরিকল্পনা

ব্যবহারের ধরন অনুযায়ী প্রয়োজনীয় সক্ষমতা হিসাব করুন:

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

প্রত্যাশিত আউটপুট: `Required capacity: 9100 TPM`. ১,০০০-TPM সক্ষমতার একক ব্যবহার করে, অন্তত `10`পর্যন্ত ঊর্ধ্বমুখী পূর্ণসংখ্যায় আনুন, তারপর মডেলভিত্তিক RPM এবং পরিষেবার রেট-লিমিট অনুমান যাচাই করুন (অনুরোধকৃত আউটপুট বাজেটসহ). টোকেনের চাহিদার এই অনুমান থ্রটলিং এড়ানোর নিশ্চয়তা দেয় না।

### অটো-স্কেলিং কনফিগারেশন

Container Apps-এর জন্য অটো-স্কেলিং কনফিগার করুন:

**আংশিক রিসোর্স:** একত্র করুন `template.scale` সেটিংগুলোকে location, managed environment, container image, resources এবং ingress-সহ সম্পূর্ণ Container App-এ। রেপ্লিকা স্কেল করলে মডেলের কোটা বাড়ে না।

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

**উদাহরণস্বরূপ বাজেট রিসোর্স:** সংজ্ঞায়িত করুন `budgetStartDate` UTC-তে চলতি মাসের প্রথম দিন হিসেবে (উদাহরণস্বরূপ `2026-11-01T00:00:00Z` এই পর্যালোচনার জন্য), এবং যোগাযোগের ঠিকানা পরিবর্তন করুন। শুরুর তারিখটি পরিষেবার বর্তমান তারিখ-সংক্রান্ত শর্ত পূরণ করতে হবে। বিলিংয়ের বিলম্বিত তথ্যের ভিত্তিতে বাজেট সতর্কবার্তা দেয়; খরচ থামায় না।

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

## মনিটরিং ও পর্যবেক্ষণযোগ্যতা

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

রিসোর্সের অংশটি ধরে নেয় `applicationInsightsName`, `location`, এবং আগে থেকেই রয়েছে এমন `logAnalyticsWorkspace`। এটি মনিটরিং প্রভিশন করে, তবে অ্যাপে ইনস্ট্রুমেন্টেশন যোগ করে না বা কাস্টম মেট্রিক তৈরি করে না।

### কাস্টম মেট্রিক

AI-নির্দিষ্ট মেট্রিক ট্র্যাক করুন:

সমর্থিত [Azure Monitor OpenTelemetry ডিস্ট্রিবিউশন](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)ব্যবহার করুন, পুরোনো `applicationinsights` Python SDK নয়। ইনস্টল করুন `azure-monitor-opentelemetry`, কনফিগার করুন `APPLICATIONINSIGHTS_CONNECTION_STRING`, এবং চালুর সময় একবার ইনিশিয়ালাইজ করুন:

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

এতে অ্যাট্রিবিউট পাঠানোর উদাহরণ দেখানো হয়েছে, প্রকৃত মডেল-কল ইনস্ট্রুমেন্টেশন নয়। সময়কাল মাপতে প্রকৃত অনুরোধটিকে একটি span-এর মধ্যে রাখুন; Application Insights-এ `dependencies`/`traces` পরীক্ষা করুন। সংবেদনশীল তথ্যযুক্ত প্রম্পট, উত্তর, কী বা অপরিশোধিত এক্সেপশন বার্তা পাঠাবেন না।

### স্বাস্থ্য যাচাই

AI পরিষেবার স্বাস্থ্য মনিটরিং বাস্তবায়ন করুন:

ইনস্টল করুন `fastapi`, `uvicorn`, `httpx`, এবং `azure-identity`। endpoint নির্ধারণ করুন/উপরের ডিপ্লয়মেন্ট ভেরিয়েবলগুলো এবং কলকারীকে দিন `Cognitive Services OpenAI User`। এই **রেডিনেস প্রোবটি** Entra ID-সহ Azure OpenAI v1 ডেটা প্লেন ব্যবহার করে; এটি বিলযোগ্য মডেল কল করে। চালান `uvicorn health:app` এভাবে সংরক্ষণ করার পরে `health.py`। আলাদা হালকা লিভনেস চেক ব্যবহার করুন, রেট-লিমিট/রেডিনেস ফলাফল ক্যাশ করুন, এবং অ্যাক্সেস নিয়ন্ত্রণ ছাড়া এই রুটটি সর্বসাধারণের জন্য উন্মুক্ত করবেন না।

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

প্রত্যাশিত ফল: `GET /health/ai-models` ফেরত দেয় `200 {"status":"healthy"}` যখন কনফিগার করা চ্যাট ডিপ্লয়মেন্টটি ব্যবহারযোগ্য হয়, অথবা `503` আপস্ট্রিমের বিস্তারিত তথ্য প্রকাশ না করেই। ডিপ্লয়মেন্টের তালিকা তৈরি করা ম্যানেজমেন্ট-প্লেনের কাজ, তাই এটি বৈধ ডেটা-প্লেন স্বাস্থ্য যাচাই নয়।

## পরবর্তী পদক্ষেপ

1. **দেখুন [Microsoft Foundry ইন্টিগ্রেশন নির্দেশিকা](microsoft-foundry-integration.md)** পরিষেবা ইন্টিগ্রেশনের ধরন জানতে
2. **সম্পন্ন করুন [AI ওয়ার্কশপ ল্যাব](ai-workshop-lab.md)** হাতে-কলমে অভিজ্ঞতার জন্য
3. **বাস্তবায়ন করুন [প্রোডাকশন AI অনুশীলন](../chapter-08-production/production-ai-practices.md)** এন্টারপ্রাইজ ডিপ্লয়মেন্টের জন্য
4. **দেখুন [AI সমস্যা সমাধানের নির্দেশিকা](../chapter-07-troubleshooting/ai-troubleshooting.md)** সাধারণ সমস্যাগুলোর জন্য

## রিসোর্স

- [Microsoft Foundry Models-এর মডেল উপলভ্যতা](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Azure Developer CLI ডকুমেন্টেশন](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Container Apps স্কেলিং](https://learn.microsoft.com/azure/container-apps/scale-app)
- [AI মডেলের খরচ অপ্টিমাইজেশন](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**অধ্যায় নেভিগেশন:**
- **📚 কোর্সের হোম**: [নতুনদের জন্য AZD](../../README.md)
- **📖 বর্তমান অধ্যায়**: অধ্যায় ২ - AI-প্রথম উন্নয়ন
- **⬅️ পূর্ববর্তী**: [AI এজেন্ট](agents.md)
- **➡️ পরবর্তী**: [AI ওয়ার্কশপ ল্যাব](ai-workshop-lab.md)
- **🚀 পরবর্তী অধ্যায়**: [অধ্যায় ৩: কনফিগারেশন](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->