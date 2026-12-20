# Azure Developer CLI प्रयोग गरी AI मोडेल डिप्लोय गर्ने

**अध्याय नेभिगेसन:**
- **📚 पाठ्यक्रम गृहपृष्ठ**: [शुरुआतीहरूका लागि AZD](../../README.md)
- **📖 हालको अध्याय**: अध्याय २ - AI-प्रथम विकास
- **⬅️ अघिल्लो**: [AI एजेन्टहरू](agents.md)
- **➡️ अर्को**: [AI कार्यशाला प्रयोगशाला](ai-workshop-lab.md)
- **🚀 अर्को अध्याय**: [अध्याय ३: कन्फिगरेसन](../chapter-03-configuration/configuration.md)

यो मार्गदर्शिकाले AZD टेम्प्लेटहरू प्रयोग गरेर AI मोडेलहरू डिप्लोय गर्ने विस्तृत निर्देशन दिन्छ। यसमा मोडेल छनोटदेखि उत्पादन डिप्लोयमेन्टका ढाँचासम्म समावेश छन्।

> **रिलिज समीक्षा (2026-11-04):** सम्बन्धित CLI परिवर्तनहरूको समीक्षा यससँग मिलाएर गरियो `azd` `1.37.2`; मोडेलको उपलब्धता, संस्करण र कोटा क्षेत्र तथा सदस्यताअनुसार फरक पर्छन्। `azd deploy --timeout <seconds>` ले सेवा डिप्लोयमेन्टको समयावधि तोक्छ, एजेन्ट सक्रिय हुने प्रत्याभूति होइन। हेर्नुहोस् [हालका रिलिज नोटहरू र AI माइग्रेसन मार्गदर्शन](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

> **मोडेल अद्यावधिक (2026-12-10):** तलका उदाहरणहरू क्याटलगबाट पुष्टि गरिएका GA मोडेलहरू प्रयोग गर्छन्,
> GPT-4.1 संस्करणहरू होइन, जसलाई अहिले `Legacy`भनी लेबल गरिएको छ। जीवनचक्र **र** SKU/डिप्लोयमेन्ट गर्नुअघि कोटा जाँच गर्नुहोस्
> हरेक डिप्लोयमेन्ट; पुराना, पदावनत र सेवा निवृत्त संस्करणहरू समावेश नगर्नुहोस्। पूर्ण
> पासवर्डरहित परियोजना र हालको v1 क्लाइन्टका लागि प्रयोग गर्नुहोस्
> [स्थानीय च्याट नमुना](../../examples/azure-openai-chat/README.md).

## विषयसूची

- [मोडेल छनोट रणनीति](#model-selection-strategy)
- [AI मोडेलका लागि AZD कन्फिगरेसन](#azd-configuration-for-ai-models)
- [डिप्लोयमेन्टका ढाँचाहरू](#deployment-patterns)
- [मोडेल व्यवस्थापन](#model-management)
- [उत्पादनसम्बन्धी विचारहरू](#production-considerations)
- [अनुगमन र अवलोकनीयता](#monitoring-and-observability)

## मोडेल छनोट रणनीति

### Microsoft Foundry मा Azure OpenAI मोडेलहरू

आफ्नो प्रयोगअनुसार उपयुक्त मोडेल छान्नुहोस्:

Bicep मा मोडेल डिप्लोयमेन्टहरू घोषणा गर्नुहोस् (तल), मनपरी `services.*.config.AZURE_OPENAI_MODELS` सेटिङहरूमा होइन। AZD ले यस्तो सेटिङलाई मोडेल स्रोतहरूको सूचीका रूपमा बुझ्दैन। सेवाको `project` ले एप्लिकेसनको स्रोततर्फ देखाउँछ, यसको `infra/` डाइरेक्टरीतर्फ होइन।

उदाहरणहरूमा `gpt-5.4-mini` संस्करण **`2026-03-17`**, `gpt-6.1-sol` संस्करण
**`2026-09-29`**, र एम्बेडिङ संस्करण **`1`**. समीक्षाको समयमा यी East US 2 मा
`GenerallyAvailable` भनी सूचीकृत थिए। प्रत्येक निश्चित मोडेल संस्करण
र डिप्लोयमेन्ट SKU आफ्नो क्षेत्रको/खातामा पुष्टि गरेर मात्र स्रोतहरू सिर्जना गर्नुहोस्।

### मोडेल क्षमताको योजना

| मोडेलको प्रकार | प्रयोगको उद्देश्य | सांकेतिक टोकन माग | लागतसम्बन्धी विचारहरू |
|------------|----------|---------------------|-------------------|
| gpt-5.4-mini | च्याट, प्रश्नोत्तर | 10,000-50,000 TPM | आफ्नो कार्यभारका लागि लागत र गुणस्तरको मापन गर्नुहोस् |
| gpt-6.1-sol | जटिल कार्यहरू | 20,000-100,000 TPM | टोकन लागतको तुलनामा गुणस्तरको लाभ मूल्याङ्कन गर्नुहोस् |
| text-embedding-3-large | खोज, RAG | 30,000-120,000 TPM | इन्जेसन र क्वेरी ट्राफिक दुवैको हिसाब गर्नुहोस् |
| Whisper | भाषणबाट पाठ | अडियो अवधि र अनुरोध सीमाका आधारमा योजना बनाउनुहोस् | पाठ मोडेलको TPM क्षमता सूत्र लागू नगर्नुहोस् |

TPM भनेको प्रति मिनेट टोकन हो। ARM `sku.capacity` ले प्रयोग गर्छ **मोडेल/SKU-विशिष्ट एकाइहरू**,
कच्चा TPM होइन। आधुनिक तर्कशील
मोडेलका लागि एउटा एकाइ सधैँ 1,000 TPM बराबर हुन्छ भनी नमान्नुहोस्। TPM-प्रति-एकाइ र RPM-प्रति-एकाइ दुवै कुरा
[कोटा दस्तावेजमा](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic).
यी दायराहरू सांकेतिक माग हुन्, क्षमताको सिफारिस होइनन्।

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

यो स्रोत-समूहको दायरामा सीमित **विकास पूर्वाधारको उदाहरण**, हो, पूर्ण AZD एप्लिकेसन टेम्प्लेट होइन। खाताले सार्वजनिक नेटवर्क पहुँच अनुमति दिन्छ र Entra ID/RBAC प्रमाणीकरण (`Cognitive Services OpenAI User` कल गर्नेहरूका लागि आवश्यक छ). उत्पादन वातावरणमा अध्याय ८ मा वर्णन गरिएको निजी अन्तबिन्दु, DNS र एप्लिकेसन कनेक्टिभिटी आवश्यक हुन्छ। AZD लाई मुख्य टेम्प्लेट/को प्यारामिटर म्यापिङ र एप्लिकेसन होस्ट स्रोतहरू पनि चाहिन्छ; पूर्ण डिप्लोयमेन्टका लागि कार्यशील नमुना प्रयोग गर्नुहोस्।

### वातावरणीय चरहरू

आफ्नो एप्लिकेसन वातावरण कन्फिगर गर्नुहोस्:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-5.4-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

यी एप्लिकेसनले परिभाषित गरेका नामहरू हुन्; तिनलाई आफ्नो होस्ट कन्फिगरेसनमा जडान गर्नुहोस्। तलको स्वास्थ्य जाँचले प्रयोग गर्ने Azure OpenAI v1 अन्तबिन्दुलाई मिति भएको `api-version` क्वेरी प्यारामिटर चाहिँदैन; पुराना `AzureOpenAI` क्लाइन्टहरूलाई भने चाहिन्छ, त्यसैले आफ्नो एप्लिकेसनले प्रयोग गर्ने API पुस्ताअनुसार चल्नुहोस्।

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
      AZURE_OPENAI_CHAT_DEPLOYMENT: gpt-5.4-mini
```

यसका लागि उपयुक्त:
- विकास र परीक्षण
- एकल बजारका एप्लिकेसनहरू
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

छोडिएका खाता गुणहरूमा/SKU दिनैपर्छ; यो अंश यथास्थितिमा डिप्लोय गर्न मिल्दैन। प्रत्येक खातामा मोडेलहरू डिप्लोय गर्नुहोस् र रुटिङ/फेलओभर तथा डेटा-आवाससम्बन्धी नियन्त्रणहरू छुट्टै कार्यान्वयन गर्नुहोस्।

यसका लागि उपयुक्त:
- विश्वव्यापी एप्लिकेसनहरू
- उच्च उपलब्धताका आवश्यकताहरू
- लोड वितरण

### ढाँचा ३: हाइब्रिड डिप्लोयमेन्ट

Microsoft Foundry मोडेलहरूलाई अन्य AI सेवाहरूसँग संयोजन गर्नुहोस्:

निम्न अंशहरूले नाम र `location` समावेश गर्ने टेम्प्लेटले उपलब्ध गराउँछ भनी मान्छन्।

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

आफ्नो एप्लिकेसनको कन्फिगरेसन वा IaC मा मोडेल संस्करणहरू ट्र्याक गर्नुहोस्। यो JSON **एप्लिकेसनले परिभाषित गरेको उदाहरण**, हो, AZD को अन्तर्निर्मित मोडेल स्किमा होइन; फल्ब्याक स्पष्ट रूपमा कार्यान्वयन र डिप्लोय गर्नुपर्छ:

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

### मोडेल अद्यावधिकहरू

केवल पढ्ने उपलब्धता जाँचका लागि AZD हुक प्रयोग गर्नुहोस्, त्यसपछि IaC अद्यावधिक गरी स्रोतहरू उपलब्ध गराउनुहोस्:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-5.4-mini' && lifecycleStatus=='GenerallyAvailable']"

```

चलाउनुहोस् `azd up` **बाहिर** हुकको, परिवर्तन गरिएको मोडेल पूर्वाधार लागू गर्न र कोड डिप्लोय गर्न। कहिल्यै पनि `azd deploy` लाई `predeploy` हुकभित्र नचलाउनुहोस्: यसले त्यही हुकलाई पुनरावर्ती रूपमा चलाउँछ। `azd deploy --timeout 1800` ले एप्लिकेसन डिप्लोयमेन्टको समयसीमा बढाउँछ; यसले Bicep स्रोतहरू अद्यावधिक गर्दैन।

### ए/बी परीक्षण

तलको सांकेतिक स्रोतले डिप्लोयमेन्टको नाम र क्षमता छनोट गर्छ; यसले **एउटा** डिप्लोयमेन्ट सिर्जना गर्छ, ए/बी परीक्षण होइन। वास्तविक प्रयोगका लागि दुईवटा छुट्टाछुट्टै डिप्लोयमेन्ट स्रोत उपलब्ध गराउनुहोस्, अनुरोधको नियन्त्रित अंश प्रत्येकमा पठाउनुहोस् र गुणस्तर, विलम्बता तथा लागत तुलना गर्नुहोस्। यसले खाताको उदाहरणबाट `openAi` भनी मान्छ:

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

अपेक्षित नतिजा: `Required capacity: 9100 TPM`. छानिएको मोडेलको/SKU को
दस्तावेजीकृत TPM-प्रति-एकाइअनुसार भाग गर्नुहोस्, माथिल्लो पूर्णाङ्कमा पुर्‍याउनुहोस् र RPM तथा सेवाको दर-सीमा अनुमान पुष्टि गर्नुहोस्,
अनुरोध गरिएको आउटपुट बजेटसमेत समावेश गरेर। यो अनुमानले थ्रोटलिङ नहुने प्रत्याभूति गर्दैन।

### स्वतः-स्केलिङ कन्फिगरेसन

Container Apps का लागि स्वतः-स्केलिङ कन्फिगर गर्नुहोस्:

**आंशिक स्रोत:** सेटिङहरूलाई स्थान, व्यवस्थित वातावरण, कन्टेनर छवि, स्रोतहरू र इनग्रेससहितको पूर्ण Container App मा `template.scale` मर्ज गर्नुहोस्। रेप्लिका स्केल गर्दा मोडेलको कोटा बढ्दैन।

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

**सांकेतिक बजेट स्रोत:** परिभाषित गर्नुहोस् `budgetStartDate` UTC मा हालको महिनाको पहिलो दिनका रूपमा (उदाहरणका लागि `2026-11-01T00:00:00Z` यस समीक्षाका लागि)र सम्पर्क ठेगाना परिवर्तन गर्नुहोस्। सुरु मिति सेवाका हालका मिति-सम्बन्धी सर्तहरूअनुरूप हुनुपर्छ। बजेटले ढिलो आउने बिलिङ डेटाका आधारमा सूचना दिन्छ; खर्च रोक्दैन।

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

स्रोतको यो अंशले `applicationInsightsName`, `location`र पहिल्यै रहेको `logAnalyticsWorkspace`भनी मान्छ। यसले अनुगमन स्रोतहरू उपलब्ध गराउँछ, तर एपलाई इन्स्ट्रुमेन्ट गर्दैन वा अनुकूल मेट्रिकहरू सिर्जना गर्दैन।

### अनुकूल मेट्रिकहरू

AI-विशिष्ट मेट्रिकहरू ट्र्याक गर्नुहोस्:

समर्थित [Azure Monitor OpenTelemetry वितरण](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)प्रयोग गर्नुहोस्, पुरानो `applicationinsights` Python SDK होइन। स्थापना गर्नुहोस् `azure-monitor-opentelemetry`, कन्फिगर गर्नुहोस् `APPLICATIONINSIGHTS_CONNECTION_STRING`, र स्टार्टअपमा एकपटक सुरु गर्नुहोस्:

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

यसले एट्रिब्युट उत्सर्जन देखाउँछ, वास्तविक मोडेल-कल इन्स्ट्रुमेन्टेसन होइन। अवधि मापन गर्न वास्तविक अनुरोधलाई स्प्यानभित्र राख्नुहोस्; Application Insights मा `dependencies`/`traces` जाँच गर्नुहोस्। संवेदनशील डेटा भएका प्रॉम्प्ट, जवाफ, कुञ्जी वा कच्चा अपवाद सन्देशहरू नपठाउनुहोस्।

### स्वास्थ्य जाँचहरू

AI सेवाको स्वास्थ्य अनुगमन लागू गर्नुहोस्:

स्थापना गर्नुहोस् `fastapi`, `uvicorn`, `httpx`, र `azure-identity`. अन्तबिन्दुलाई माथिका डिप्लोयमेन्ट चरहरू/का रूपमा सेट गर्नुहोस् र कल गर्ने पक्षलाई `Cognitive Services OpenAI User`अधिकार दिनुहोस्। यो **तयारी जाँच** ले Entra ID सहित Azure OpenAI v1 डेटा प्लेन प्रयोग गर्छ; यसले बिल लाग्ने मोडेल कल गर्छ। यसलाई यससँग चलाउनुहोस् `uvicorn health:app` यस रूपमा सुरक्षित गरेपछि `health.py`. छुट्टै हलुका लाइभनेस जाँच प्रयोग गर्नुहोस्, तयारीका नतिजाहरू दर-सीमित/र क्यास गर्नुहोस्, अनि पहुँच नियन्त्रणबिना यो रुट सार्वजनिक नगर्नुहोस्।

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

अपेक्षित: `GET /health/ai-models` ले फर्काउँछ `200 {"status":"healthy"}` कन्फिगर गरिएको च्याट डिप्लोयमेन्ट प्रयोगयोग्य हुँदा, वा `503` अपस्ट्रीम विवरण खुलासा नगरी। डिप्लोयमेन्टहरू सूचीबद्ध गर्नु व्यवस्थापन-प्लेनको काम हो, र यो वैध डेटा-प्लेन स्वास्थ्य जाँच होइन।

## अर्का चरणहरू

1. **सेवा एकीकरणका ढाँचाहरूका लागि [Microsoft Foundry एकीकरण मार्गदर्शिका](microsoft-foundry-integration.md)** हेर्नुहोस्
2. **व्यावहारिक अनुभवका लागि [AI कार्यशाला प्रयोगशाला](ai-workshop-lab.md)** पूरा गर्नुहोस्
3. **उद्यम डिप्लोयमेन्टका लागि [उत्पादन AI अभ्यासहरू](../chapter-08-production/production-ai-practices.md)** लागू गर्नुहोस्
4. **सामान्य समस्याहरूका लागि [AI समस्या निवारण मार्गदर्शिका](../chapter-07-troubleshooting/ai-troubleshooting.md)** अन्वेषण गर्नुहोस्

## स्रोतहरू

- [Microsoft Foundry मोडेल उपलब्धता](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Azure Developer CLI दस्तावेज](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Container Apps स्केलिङ](https://learn.microsoft.com/azure/container-apps/scale-app)
- [AI मोडेल लागत अनुकूलन](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**अध्याय नेभिगेसन:**
- **📚 पाठ्यक्रम गृहपृष्ठ**: [शुरुआतीहरूका लागि AZD](../../README.md)
- **📖 हालको अध्याय**: अध्याय २ - AI-प्रथम विकास
- **⬅️ अघिल्लो**: [AI एजेन्टहरू](agents.md)
- **➡️ अर्को**: [AI कार्यशाला प्रयोगशाला](ai-workshop-lab.md)
- **🚀 अर्को अध्याय**: [अध्याय ३: कन्फिगरेसन](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->