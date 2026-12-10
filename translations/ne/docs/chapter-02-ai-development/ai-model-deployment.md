# Azure Developer CLI मार्फत AI मोडेल डिप्लोयमेन्ट

**अध्याय नेभिगेसन:**
- **📚 पाठ्यक्रमको गृहपृष्ठ**: [AZD For Beginners](../../README.md)
- **📖 हालको अध्याय**: अध्याय २ - AI-प्रथम विकास
- **⬅️ अघिल्लो**: [AI एजेन्टहरू](agents.md)
- **➡️ अर्को**: [AI कार्यशाला प्रयोगशाला](ai-workshop-lab.md)
- **🚀 अर्को अध्याय**: [अध्याय ३: कन्फिगरेसन](../chapter-03-configuration/configuration.md)

यस मार्गदर्शिकामा मोडेल छनोटदेखि उत्पादन डिप्लोयमेन्टका ढाँचासम्म, AZD टेम्प्लेटहरू प्रयोग गरी AI मोडेलहरू डिप्लोय गर्ने विस्तृत निर्देशनहरू दिइएका छन्।

> **रिलिज समीक्षा (2026-11-04):** सम्बन्धित CLI परिवर्तनहरूको समीक्षा यससँग तुलना गरेर गरिएको थियो `azd` `1.37.2`; मोडेलको उपलब्धता, संस्करण र कोटा क्षेत्र तथा सदस्यताअनुसार फरक हुन्छन्। `azd deploy --timeout <seconds>` सेवा डिप्लोयमेन्टको समयसीमा नियन्त्रण गर्छ, एजेन्ट सक्रिय हुने ग्यारेन्टी होइन। हेर्नुहोस् [हालका रिलिज नोटहरू र AI माइग्रेसनसम्बन्धी मार्गदर्शन](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

## विषयसूची

- [मोडेल छनोट रणनीति](#model-selection-strategy)
- [AI मोडेलका लागि AZD कन्फिगरेसन](#azd-configuration-for-ai-models)
- [डिप्लोयमेन्टका ढाँचाहरू](#deployment-patterns)
- [मोडेल व्यवस्थापन](#model-management)
- [उत्पादनसम्बन्धी विचारहरू](#production-considerations)
- [अनुगमन र अवलोकनीयता](#monitoring-and-observability)

## मोडेल छनोट रणनीति

### Microsoft Foundry मा Azure OpenAI मोडेलहरू

आफ्नो प्रयोगको अवस्थाका लागि उपयुक्त मोडेल छान्नुहोस्:

Bicep मा मोडेल डिप्लोयमेन्टहरू घोषणा गर्नुहोस् (तल), मनपरी `services.*.config.AZURE_OPENAI_MODELS` सेटिङहरूमा होइन। AZD ले त्यस्तो सेटिङलाई मोडेल स्रोतहरूको सूचीका रूपमा व्याख्या गर्दैन। सेवाको `project` ले अनुप्रयोगको स्रोततर्फ सङ्केत गर्छ, यसको `infra/` डाइरेक्टरीतर्फ होइन।

उदाहरणहरूमा प्रकाशित `gpt-4.1-mini` संस्करण **`2025-04-14`** र एम्बेडिङ संस्करण **`1`**. प्रोभिजन गर्नुअघि, मोडेलको संस्करण र डिप्लोयमेन्ट SKU तपाईंको लक्षित क्षेत्र/र खातामा समर्थित छन् भनी पुष्टि गर्नुहोस्।

### मोडेल क्षमता योजना

| मोडेलको प्रकार | प्रयोगको अवस्था | अनुमानित टोकन माग | लागतसम्बन्धी विचारहरू |
|------------|----------|---------------------|-------------------|
| gpt-4.1-mini | च्याट, प्रश्नोत्तर | 10,000-50,000 TPM | आफ्नो कार्यभारका लागि लागत र गुणस्तरको मूल्याङ्कन गर्नुहोस् |
| gpt-4.1 | जटिल कार्यहरू | 20,000-100,000 TPM | टोकन लागतको तुलनामा गुणस्तरमा हुने सुधारको मूल्याङ्कन गर्नुहोस् |
| text-embedding-3-large | खोज, RAG | 30,000-120,000 TPM | डेटा इन्जेसन र क्वेरी ट्राफिक दुवैको हिसाब राख्नुहोस् |
| Whisper | वाणीलाई पाठमा रूपान्तरण | अडियो अवधि र अनुरोध सीमाका आधारमा योजना बनाउनुहोस् | पाठ-मोडेलको TPM क्षमता सूत्र लागू नगर्नुहोस् |

TPM को अर्थ tokens per minute (प्रति मिनेट टोकन) हो। यी Standard पाठ डिप्लोयमेन्टका लागि, ARM `sku.capacity` मा **1,000-TPM एकाइहरूमा**, छ, व्यक्तिगत TPM (क्षमता होइन `10` को अर्थ 10,000 TPM हो). RPM-to-TPM अनुपात मोडेलअनुसार फरक हुन्छ/डिप्लोयमेन्टको प्रकारअनुसार; दुवै सीमा यससँग जाँच्नुहोस् [कोटा दस्तावेजीकरण](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic). यी दायराहरू उदाहरण मात्र हुन्, क्षमता निर्धारणका सिफारिस होइनन्।

## AI मोडेलका लागि AZD कन्फिगरेसन

### Bicep टेम्प्लेट कन्फिगरेसन

Bicep टेम्प्लेटमार्फत मोडेल डिप्लोयमेन्टहरू सिर्जना गर्नुहोस्:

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

यो स्रोत-समूहको दायरामा सीमित **विकास पूर्वाधारको उदाहरण**, हो, पूर्ण AZD अनुप्रयोग टेम्प्लेट होइन। खाताले सार्वजनिक नेटवर्क पहुँच अनुमति दिन्छ र Entra ID/RBAC प्रमाणीकरण (`Cognitive Services OpenAI User` कल गर्नेहरूका लागि आवश्यक पर्छ). उत्पादन परिवेशका लागि अध्याय ८ मा वर्णन गरिएको निजी अन्तबिन्दु, DNS र अनुप्रयोग कनेक्टिभिटी आवश्यक हुन्छ। AZD लाई मुख्य टेम्प्लेटमा/प्यारामिटर म्यापिङ र अनुप्रयोग होस्टका स्रोतहरू पनि चाहिन्छ; पूर्ण डिप्लोयमेन्टका लागि काम गर्ने नमुना प्रयोग गर्नुहोस्।

### परिवेश चरहरू

आफ्नो अनुप्रयोगको परिवेश कन्फिगर गर्नुहोस्:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-4.1-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

यी अनुप्रयोगले परिभाषित गरेका नाम हुन्; तिनलाई आफ्नो होस्ट कन्फिगरेसनमा जोड्नुहोस्। तलको स्वास्थ्य जाँचले प्रयोग गरेको Azure OpenAI v1 अन्तबिन्दुलाई मिति जनाउने `api-version` क्वेरी प्यारामिटर चाहिँदैन; पुराना `AzureOpenAI` क्लाइन्टहरूलाई भने यो चाहिन्छ, त्यसैले आफ्नो अनुप्रयोगले प्रयोग गर्ने API पुस्ताअनुसार चल्नुहोस्।

## डिप्लोयमेन्टका ढाँचाहरू

### ढाँचा १: एकल-क्षेत्र डिप्लोयमेन्ट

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

यसका लागि उपयुक्त:
- विकास र परीक्षण
- एकल-बजारका अनुप्रयोगहरू
- लागत अनुकूलन

### ढाँचा २: बहु-क्षेत्र डिप्लोयमेन्ट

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

छोडिएका खाता गुणहरूमा/SKU दिनुपर्छ; यो टुक्रा जस्ताको तस्तै डिप्लोय गर्न मिल्दैन। प्रत्येक खातामा मोडेलहरू डिप्लोय गर्नुहोस् र राउटिङ/फेलओभर तथा डेटा-बसोबाससम्बन्धी नियन्त्रणहरू छुट्टै लागू गर्नुहोस्।

यसका लागि उपयुक्त:
- विश्वव्यापी अनुप्रयोगहरू
- उच्च उपलब्धताका आवश्यकता
- लोड वितरण

### ढाँचा ३: हाइब्रिड डिप्लोयमेन्ट

Microsoft Foundry Models लाई अन्य AI सेवाहरूसँग मिलाउनुहोस्:

तलका टुक्राहरूमा नाम र `location` समेट्ने टेम्प्लेटबाट उपलब्ध गराइएका छन् भन्ने मानिएको छ।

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

## मोडेल व्यवस्थापन

### संस्करण नियन्त्रण

आफ्नो अनुप्रयोगको कन्फिगरेसन वा IaC मा मोडेल संस्करणहरू अभिलेख गर्नुहोस्। यो JSON **अनुप्रयोगले परिभाषित गरेको उदाहरण**, हो; AZD को अन्तर्निर्मित मोडेल स्किमा होइन। फलब्याकलाई स्पष्ट रूपमा लागू र डिप्लोय गर्नुपर्छ:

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

### मोडेल अद्यावधिकहरू

पहिले पढ्ने-मात्र उपलब्धता जाँचका लागि AZD हुक प्रयोग गर्नुहोस्, त्यसपछि IaC अद्यावधिक गरेर प्रोभिजन गर्नुहोस्:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-4.1-mini']"

```

चलाउनुहोस् `azd up` **बाहिर** हुकको, ताकि परिवर्तन गरिएको मोडेल पूर्वाधार लागू गरी कोड डिप्लोय गर्न सकियोस्। कहिल्यै `azd deploy` लाई `predeploy` हुकबाट नचलाउनुहोस्: यसले त्यही हुकलाई पुनः ट्रिगर गर्छ। `azd deploy --timeout 1800` ले अनुप्रयोग डिप्लोयमेन्टको समयसीमा बढाउँछ; यसले Bicep स्रोतहरू अद्यावधिक गर्दैन।

### A/B परीक्षण

तलको उदाहरण स्रोतले डिप्लोयमेन्ट नाम र क्षमता छान्छ; यसले **एउटा** डिप्लोयमेन्ट सिर्जना गर्छ, A/B परीक्षण होइन। वास्तविक प्रयोगका लागि दुईवटा छुट्टाछुट्टै डिप्लोयमेन्ट स्रोत प्रोभिजन गर्नुहोस्, अनुरोधको नियन्त्रित अंश प्रत्येकमा रुट गर्नुहोस्, अनि गुणस्तर, विलम्बता र लागत तुलना गर्नुहोस्। यसमा खाता उदाहरणबाट `openAi` आएको मानिएको छ:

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

## उत्पादनसम्बन्धी विचारहरू

### क्षमता योजना

प्रयोगका ढाँचाका आधारमा आवश्यक क्षमता गणना गर्नुहोस्:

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

अपेक्षित आउटपुट: `Required capacity: 9100 TPM`. 1,000-TPM क्षमता एकाइ प्रयोग गर्दा कम्तीमा `10`सम्म माथि राउन्ड गरी मोडेलविशिष्ट RPM र सेवाको दर-सीमा अनुमान जाँच्नुहोस् (अनुरोध गरिएको आउटपुट बजेटसमेत समेटेर). टोकन मागको यो अनुमानले थ्रोटलिङ नहुने ग्यारेन्टी गर्दैन।

### स्वतः स्केलिङ कन्फिगरेसन

Container Apps का लागि स्वतः स्केलिङ कन्फिगर गर्नुहोस्:

**आंशिक स्रोत:** यी `template.scale` सेटिङहरूलाई स्थान, व्यवस्थापित परिवेश, कन्टेनर छवि, स्रोतहरू र इनग्रेससहितको पूर्ण Container App मा मिलाउनुहोस्। रेप्लिका स्केल गर्दा मोडेलको कोटा बढ्दैन।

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

### लागत अनुकूलन

लागत नियन्त्रणहरू लागू गर्नुहोस्:

**बजेट स्रोतको उदाहरण:** लाई `budgetStartDate` UTC मा हालको महिनाको पहिलो दिनका रूपमा परिभाषित गर्नुहोस् (उदाहरणका लागि `2026-11-01T00:00:00Z` यस समीक्षाका लागि), र सम्पर्क ठेगाना परिवर्तन गर्नुहोस्। सुरुको मितिले सेवाका हालका मिति-सम्बन्धी सर्तहरू पूरा गर्नुपर्छ। बजेटले ढिलाइ भएको बिलिङ डेटाका आधारमा सूचना दिन्छ; खर्च रोक्दैन।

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

## अनुगमन र अवलोकनीयता

### Application Insights एकीकरण

AI कार्यभारका लागि अनुगमन कन्फिगर गर्नुहोस्:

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

यो स्रोत टुक्रामा `applicationInsightsName`, `location`र पहिलेबाट रहेको `logAnalyticsWorkspace`छन् भन्ने मानिएको छ। यसले अनुगमन प्रोभिजन गर्छ, तर अनुप्रयोगमा इन्स्ट्रुमेन्टेसन गर्दैन वा आफूले बनाएका मेट्रिक्स सिर्जना गर्दैन।

### आफूले बनाएका मेट्रिक्स

AI-विशिष्ट मेट्रिक्स ट्र्याक गर्नुहोस्:

समर्थित [Azure Monitor OpenTelemetry वितरण](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)प्रयोग गर्नुहोस्, पुरानो `applicationinsights` Python SDK होइन। इन्स्टल गर्नुहोस् `azure-monitor-opentelemetry`, कन्फिगर गर्नुहोस् `APPLICATIONINSIGHTS_CONNECTION_STRING`, र सुरुमा एकपटक इनिसियलाइज गर्नुहोस्:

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

यसले एट्रिब्युट उत्सर्जन देखाउँछ, वास्तविक मोडेल-कल इन्स्ट्रुमेन्टेसन होइन। अवधि मापन गर्न वास्तविक अनुरोधलाई स्प्यानमा समेट्नुहोस्; Application Insights मा `dependencies`/`traces` हेर्नुहोस्। संवेदनशील डेटा समावेश हुन सक्ने प्रॉम्प्ट, जवाफ, कुञ्जी वा कच्चा अपवाद सन्देशहरू नपठाउनुहोस्।

### स्वास्थ्य जाँचहरू

AI सेवा स्वास्थ्य अनुगमन लागू गर्नुहोस्:

इन्स्टल गर्नुहोस् `fastapi`, `uvicorn`, `httpx`, र `azure-identity`। अन्तबिन्दु सेट गर्नुहोस्/माथिका डिप्लोयमेन्ट चरहरू र कल गर्ने व्यक्तिलाई `Cognitive Services OpenAI User`अनुमति दिनुहोस्। यो **तयारी जाँच** ले Entra ID सहित Azure OpenAI v1 डेटा प्लेन प्रयोग गर्छ; यसले बिल लाग्ने मोडेल कल गर्छ। यसरी चलाउनुहोस् `uvicorn health:app` लाई `health.py`का रूपमा सुरक्षित गरेपछि। छुट्टै हलुका लाइभनेस जाँच प्रयोग गर्नुहोस्, दर-सीमा/लगाउनुहोस्, तयारी जाँचका नतिजा क्यास गर्नुहोस्, र पहुँच नियन्त्रणबिना यो रुट सार्वजनिक नगर्नुहोस्।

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

अपेक्षित नतिजा: `GET /health/ai-models` ले `200 {"status":"healthy"}` कन्फिगर गरिएको च्याट डिप्लोयमेन्ट प्रयोग गर्न मिल्दा फर्काउँछ, वा `503` अपस्ट्रिमका विवरण खुलासा नगरी फर्काउँछ। डिप्लोयमेन्टहरूको सूची निकाल्नु व्यवस्थापन-प्लेनको काम हो र यो मान्य डेटा-प्लेन स्वास्थ्य जाँच होइन।

## अर्का चरणहरू

1. **समीक्षा गर्नुहोस् [Microsoft Foundry एकीकरण मार्गदर्शिका](microsoft-foundry-integration.md)** सेवा एकीकरणका ढाँचाहरूबारे
2. **पूरा गर्नुहोस् [AI कार्यशाला प्रयोगशाला](ai-workshop-lab.md)** प्रत्यक्ष अभ्यासका लागि
3. **लागू गर्नुहोस् [उत्पादन AI अभ्यासहरू](../chapter-08-production/production-ai-practices.md)** उद्यमस्तरीय डिप्लोयमेन्टका लागि
4. **अन्वेषण गर्नुहोस् [AI समस्या निवारण मार्गदर्शिका](../chapter-07-troubleshooting/ai-troubleshooting.md)** सामान्य समस्याहरूका लागि

## स्रोतहरू

- [Microsoft Foundry Models मोडेल उपलब्धता](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Azure Developer CLI दस्तावेजीकरण](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Container Apps स्केलिङ](https://learn.microsoft.com/azure/container-apps/scale-app)
- [AI मोडेल लागत अनुकूलन](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**अध्याय नेभिगेसन:**
- **📚 पाठ्यक्रमको गृहपृष्ठ**: [AZD For Beginners](../../README.md)
- **📖 हालको अध्याय**: अध्याय २ - AI-प्रथम विकास
- **⬅️ अघिल्लो**: [AI एजेन्टहरू](agents.md)
- **➡️ अर्को**: [AI कार्यशाला प्रयोगशाला](ai-workshop-lab.md)
- **🚀 अर्को अध्याय**: [अध्याय ३: कन्फिगरेसन](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->