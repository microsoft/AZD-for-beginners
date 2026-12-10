# Azure Developer CLI के साथ AI मॉडल परिनियोजन

**अध्याय नेविगेशन:**
- **📚 कोर्स का मुखपृष्ठ**: [शुरुआती लोगों के लिए AZD](../../README.md)
- **📖 वर्तमान अध्याय**: अध्याय 2 - AI-प्रथम विकास
- **⬅पिछला**: [AI एजेंट](agents.md)
- **➡अगला**: [AI वर्कशॉप लैब](ai-workshop-lab.md)
- **🚀 अगला अध्याय**: [अध्याय 3: कॉन्फ़िगरेशन](../chapter-03-configuration/configuration.md)

यह मार्गदर्शिका AZD टेम्पलेट का उपयोग करके AI मॉडल परिनियोजित करने के व्यापक निर्देश देती है। इसमें मॉडल चुनने से लेकर प्रोडक्शन परिनियोजन के तरीकों तक सब कुछ शामिल है।

> **रिलीज़ समीक्षा (2026-11-04):** संबंधित CLI बदलावों की समीक्षा इनके आधार पर की गई: `azd` `1.37.2`; मॉडल की उपलब्धता, संस्करण और कोटा क्षेत्र तथा सदस्यता पर निर्भर रहते हैं। `azd deploy --timeout <seconds>` सेवा परिनियोजन की अवधि नियंत्रित करता है, एजेंट के सक्रिय होने की गारंटी नहीं देता। देखें [वर्तमान रिलीज़ नोट्स और AI माइग्रेशन मार्गदर्शन](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

## विषय-सूची

- [मॉडल चयन रणनीति](#model-selection-strategy)
- [AI मॉडल के लिए AZD कॉन्फ़िगरेशन](#azd-configuration-for-ai-models)
- [परिनियोजन के तरीके](#deployment-patterns)
- [मॉडल प्रबंधन](#model-management)
- [प्रोडक्शन संबंधी विचार](#production-considerations)
- [निगरानी और अवलोकनीयता](#monitoring-and-observability)

## मॉडल चयन रणनीति

### Microsoft Foundry में Azure OpenAI मॉडल

अपने उपयोग के मामले के लिए सही मॉडल चुनें:

Bicep में मॉडल परिनियोजन घोषित करें (नीचे)के बजाय, मनमानी `services.*.config.AZURE_OPENAI_MODELS` सेटिंग में नहीं। AZD ऐसी सेटिंग को मॉडल संसाधनों की सूची के रूप में नहीं समझता। किसी सेवा का `project` एप्लिकेशन के स्रोत की ओर संकेत करता है, उसके `infra/` डायरेक्टरी की ओर नहीं।

उदाहरणों में प्रकाशित `gpt-4.1-mini` संस्करण **`2025-04-14`** और एम्बेडिंग संस्करण **`1`**. प्रावधान करने से पहले पुष्टि करें कि आपके लक्षित क्षेत्र/के खाते में मॉडल संस्करण और परिनियोजन SKU समर्थित हैं।

### मॉडल क्षमता की योजना

| मॉडल का प्रकार | उपयोग का मामला | टोकन की अनुमानित मांग | लागत संबंधी विचार |
|------------|----------|---------------------|-------------------|
| gpt-4.1-mini | चैट, प्रश्नोत्तर | 10,000-50,000 TPM | अपने कार्यभार के लिए लागत और गुणवत्ता का मूल्यांकन करें |
| gpt-4.1 | जटिल कार्य | 20,000-100,000 TPM | टोकन लागत की तुलना में गुणवत्ता में सुधार का मूल्यांकन करें |
| text-embedding-3-large | खोज, RAG | 30,000-120,000 TPM | डेटा अंतर्ग्रहण के साथ-साथ क्वेरी ट्रैफ़िक का भी हिसाब रखें |
| Whisper | वाक्-से-पाठ | ऑडियो अवधि और अनुरोध सीमाओं के आधार पर योजना बनाएँ | पाठ-मॉडल का TPM क्षमता सूत्र लागू न करें |

TPM का अर्थ है प्रति मिनट टोकन। इन Standard पाठ परिनियोजनों के लिए, ARM `sku.capacity` में **1,000-TPM इकाइयों**, अलग-अलग TPM के बजाय (क्षमता `10` का अर्थ 10,000 TPM है). RPM-से-TPM अनुपात मॉडल के अनुसार बदलते हैं/और परिनियोजन प्रकार; दोनों सीमाओं की पुष्टि करें [कोटा दस्तावेज़](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic)में। ये सीमाएँ केवल उदाहरण हैं, क्षमता निर्धारण की सिफ़ारिशें नहीं।

## AI मॉडल के लिए AZD कॉन्फ़िगरेशन

### Bicep टेम्पलेट कॉन्फ़िगरेशन

Bicep टेम्पलेट के ज़रिए मॉडल परिनियोजन बनाएँ:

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

यह संसाधन-समूह के दायरे वाला **विकास इन्फ्रास्ट्रक्चर का उदाहरण है**, पूरा AZD एप्लिकेशन टेम्पलेट नहीं। यह खाता सार्वजनिक नेटवर्क पहुँच की अनुमति देता है और कॉल करने वालों के लिए Entra ID/RBAC प्रमाणीकरण (`Cognitive Services OpenAI User` अनिवार्य करता है). प्रोडक्शन के लिए अध्याय 8 में बताए गए निजी एंडपॉइंट, DNS और एप्लिकेशन कनेक्टिविटी की ज़रूरत है। AZD को एक मुख्य टेम्पलेट/में पैरामीटर मैपिंग और एप्लिकेशन-होस्ट संसाधन भी चाहिए; पूर्ण परिनियोजन के लिए काम करने वाले नमूने का उपयोग करें।

### पर्यावरण चर

अपने एप्लिकेशन का परिवेश कॉन्फ़िगर करें:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-4.1-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

ये एप्लिकेशन द्वारा परिभाषित नाम हैं; इन्हें अपने होस्ट कॉन्फ़िगरेशन से जोड़ें। नीचे स्वास्थ्य जाँच में इस्तेमाल किए गए Azure OpenAI v1 एंडपॉइंट को दिनांकित `api-version` क्वेरी पैरामीटर की ज़रूरत नहीं होती; पुराने `AzureOpenAI` क्लाइंट को इसकी ज़रूरत होती है, इसलिए अपने एप्लिकेशन में इस्तेमाल किए गए API संस्करण के अनुसार चलें।

## परिनियोजन के तरीके

### तरीका 1: एकल-क्षेत्र परिनियोजन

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

इनके लिए उपयुक्त:
- विकास और परीक्षण
- एकल-बाज़ार वाले एप्लिकेशन
- लागत अनुकूलन

### तरीका 2: बहु-क्षेत्र परिनियोजन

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

छोड़े गए खाते के गुण/में SKU देना ज़रूरी है; इस अंश को जैसा लिखा है, वैसा परिनियोजित नहीं किया जा सकता। हर खाते में मॉडल परिनियोजित करें और अलग से रूटिंग लागू करें/फ़ेलओवर और डेटा-निवास नियंत्रण।

इनके लिए उपयुक्त:
- वैश्विक एप्लिकेशन
- उच्च उपलब्धता की आवश्यकताएँ
- लोड वितरण

### तरीका 3: हाइब्रिड परिनियोजन

Microsoft Foundry Models को अन्य AI सेवाओं के साथ मिलाएँ:

निम्नलिखित अंश मानते हैं कि नाम और `location` को शामिल करने वाले टेम्पलेट में उपलब्ध कराया गया है।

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

## मॉडल प्रबंधन

### संस्करण नियंत्रण

अपने एप्लिकेशन के कॉन्फ़िगरेशन या IaC में मॉडल संस्करणों का रिकॉर्ड रखें। यह JSON एक **एप्लिकेशन द्वारा परिभाषित उदाहरण है**, यह AZD का अंतर्निहित मॉडल स्कीमा नहीं है; फ़ॉलबैक को स्पष्ट रूप से लागू और परिनियोजित करना होगा:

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

### मॉडल अपडेट

केवल-पठन उपलब्धता जाँच के लिए AZD हुक का उपयोग करें, फिर IaC अपडेट करके उसका प्रावधान करें:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-4.1-mini']"

```

चलाएँ `azd up` **हुक के बाहर** बदले हुए मॉडल इन्फ्रास्ट्रक्चर को लागू करने और कोड परिनियोजित करने के लिए। कभी भी हुक के भीतर से `azd deploy` को कॉल न करें: इससे `predeploy` वही हुक बार-बार ट्रिगर होता है। `azd deploy --timeout 1800` एप्लिकेशन परिनियोजन का टाइमआउट बढ़ाता है; यह Bicep संसाधनों को अपडेट नहीं करता।

### A/B परीक्षण

नीचे दिया गया उदाहरणात्मक संसाधन परिनियोजन नाम और क्षमता चुनता है; यह **एक** परिनियोजन बनाता है, A/B परीक्षण नहीं। वास्तविक प्रयोग के लिए, दो अलग-अलग परिनियोजन संसाधनों का प्रावधान करें, अनुरोधों का नियंत्रित अंश हर एक की ओर भेजें और गुणवत्ता, विलंबता तथा लागत की तुलना करें। यह मानता है कि `openAi` खाते के उदाहरण से उपलब्ध है:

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

## प्रोडक्शन संबंधी विचार

### क्षमता की योजना

उपयोग के तरीकों के आधार पर आवश्यक क्षमता की गणना करें:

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

अपेक्षित आउटपुट: `Required capacity: 9100 TPM`. 1,000-TPM क्षमता इकाइयों के साथ, संख्या को ऊपर की ओर पूर्णांकित करके कम-से-कम `10`तक करें, फिर मॉडल-विशिष्ट RPM और सेवा की दर-सीमा का अनुमान जाँचें (जिसमें अनुरोधित आउटपुट बजट शामिल है). टोकन-मांग का यह अनुमान थ्रॉटलिंग से बचने की गारंटी नहीं देता।

### ऑटो-स्केलिंग कॉन्फ़िगरेशन

Container Apps के लिए ऑटो-स्केलिंग कॉन्फ़िगर करें:

**आंशिक संसाधन:** इन `template.scale` सेटिंग को स्थान, प्रबंधित परिवेश, कंटेनर इमेज, संसाधनों और इनग्रेस वाले पूर्ण Container App में मिलाएँ। रेप्लिका को स्केल करने से मॉडल कोटा नहीं बढ़ता।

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

लागत नियंत्रण लागू करें:

**उदाहरणात्मक बजट संसाधन:** को परिभाषित करें `budgetStartDate` मौजूदा महीने के पहले दिन (UTC) के रूप में (उदाहरण के लिए `2026-11-01T00:00:00Z` इस समीक्षा के लिए), और संपर्क पता बदलें। आरंभ तिथि को सेवा की मौजूदा तारीख़ संबंधी शर्तें पूरी करनी होंगी। बजट देरी से मिलने वाले बिलिंग डेटा पर अलर्ट देते हैं; वे खर्च रोकते नहीं हैं।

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

## निगरानी और अवलोकनीयता

### Application Insights एकीकरण

AI कार्यभार के लिए निगरानी कॉन्फ़िगर करें:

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

संसाधन अंश यह मानता है कि `applicationInsightsName`, `location`मौजूद है, और एक `logAnalyticsWorkspace`भी पहले से मौजूद है। यह निगरानी का प्रावधान करता है, लेकिन ऐप को इंस्ट्रूमेंट नहीं करता और न ही कस्टम मेट्रिक बनाता है।

### कस्टम मेट्रिक

AI-विशिष्ट मेट्रिक ट्रैक करें:

समर्थित [Azure Monitor OpenTelemetry वितरण](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)का उपयोग करें, पुराने `applicationinsights` Python SDK का नहीं। इंस्टॉल करें `azure-monitor-opentelemetry`, कॉन्फ़िगर करें `APPLICATIONINSIGHTS_CONNECTION_STRING`, और स्टार्टअप के दौरान एक बार शुरू करें:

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

यह एट्रिब्यूट भेजने का उदाहरण है, वास्तविक मॉडल-कॉल इंस्ट्रूमेंटेशन का नहीं। अवधि मापने के लिए वास्तविक अनुरोध को एक span में लपेटें; Application Insights में `dependencies`/`traces` की जाँच करें। प्रॉम्प्ट, जवाब, कुंजियाँ या संवेदनशील डेटा वाले कच्चे अपवाद संदेश न भेजें।

### स्वास्थ्य जाँच

AI सेवा की स्वास्थ्य निगरानी लागू करें:

इंस्टॉल करें `fastapi`, `uvicorn`, `httpx`, और `azure-identity`. ऊपर दिए गए परिनियोजन चर में एंडपॉइंट सेट करें/और कॉल करने वाले को `Cognitive Services OpenAI User`अनुमति दें। यह **तत्परता जाँच** Entra ID के साथ Azure OpenAI v1 डेटा प्लेन का उपयोग करती है; इससे बिल योग्य मॉडल कॉल होता है। इसे चलाएँ `uvicorn health:app` इसे इस नाम से सहेजने के बाद `health.py`. एक अलग हल्की लिवनेस जाँच का उपयोग करें, दर-सीमा लगाएँ/तत्परता के परिणाम कैश करें, और पहुँच नियंत्रणों के बिना इस रूट को सार्वजनिक रूप से उपलब्ध न कराएँ।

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

अपेक्षित परिणाम: `GET /health/ai-models` यह लौटाता है `200 {"status":"healthy"}` जब कॉन्फ़िगर किया गया चैट परिनियोजन काम करने योग्य हो, या `503` अपस्ट्रीम की जानकारी उजागर किए बिना। परिनियोजन सूचीबद्ध करना मैनेजमेंट प्लेन का ऑपरेशन है और डेटा प्लेन की मान्य स्वास्थ्य जाँच नहीं है।

## अगले चरण

1. **देखें [Microsoft Foundry एकीकरण मार्गदर्शिका](microsoft-foundry-integration.md)** सेवा एकीकरण के तरीकों के लिए
2. **पूरा करें [AI वर्कशॉप लैब](ai-workshop-lab.md)** व्यावहारिक अनुभव के लिए
3. **लागू करें [प्रोडक्शन AI के तरीके](../chapter-08-production/production-ai-practices.md)** एंटरप्राइज़ परिनियोजन के लिए
4. **देखें [AI समस्या-निवारण मार्गदर्शिका](../chapter-07-troubleshooting/ai-troubleshooting.md)** आम समस्याओं के लिए

## संसाधन

- [Microsoft Foundry Models की मॉडल उपलब्धता](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Azure Developer CLI दस्तावेज़](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Container Apps स्केलिंग](https://learn.microsoft.com/azure/container-apps/scale-app)
- [AI मॉडल लागत अनुकूलन](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**अध्याय नेविगेशन:**
- **📚 कोर्स का मुखपृष्ठ**: [शुरुआती लोगों के लिए AZD](../../README.md)
- **📖 वर्तमान अध्याय**: अध्याय 2 - AI-प्रथम विकास
- **⬅पिछला**: [AI एजेंट](agents.md)
- **➡अगला**: [AI वर्कशॉप लैब](ai-workshop-lab.md)
- **🚀 अगला अध्याय**: [अध्याय 3: कॉन्फ़िगरेशन](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->