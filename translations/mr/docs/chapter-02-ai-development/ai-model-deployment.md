# Azure Developer CLI वापरून AI मॉडेल डिप्लॉय करणे

**प्रकरण नेव्हिगेशन:**
- **📚 कोर्सचे मुख्यपृष्ठ**: [नवशिक्यांसाठी AZD](../../README.md)
- **📖 सध्याचे प्रकरण**: प्रकरण 2 - AI-प्रथम विकास
- **⬅️ मागील**: [AI एजंट](agents.md)
- **➡️ पुढील**: [AI कार्यशाळा प्रयोगशाळा](ai-workshop-lab.md)
- **🚀 पुढील प्रकरण**: [प्रकरण 3: कॉन्फिगरेशन](../chapter-03-configuration/configuration.md)

या मार्गदर्शकामध्ये AZD टेम्पलेट्स वापरून AI मॉडेल डिप्लॉय करण्याच्या सर्वसमावेशक सूचना दिल्या आहेत. यामध्ये मॉडेल निवडीपासून उत्पादन डिप्लॉयमेंटच्या पद्धतींपर्यंत सर्व गोष्टींचा समावेश आहे.

> **रिलीज पुनरावलोकन (2026-11-04):** संबंधित CLI बदलांचे पुनरावलोकन यांच्याशी केले गेले `azd` `1.37.2`; मॉडेलची उपलब्धता, आवृत्त्या आणि कोटा हे प्रदेश आणि सबस्क्रिप्शनवर अवलंबून राहतात. `azd deploy --timeout <seconds>` सेवा डिप्लॉयमेंटची वेळमर्यादा नियंत्रित करते; एजंट सक्रिय होईल याची हमी देत नाही. पहा [सध्याच्या रिलीज नोट्स आणि AI स्थलांतर मार्गदर्शन](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

## अनुक्रमणिका

- [मॉडेल निवड धोरण](#model-selection-strategy)
- [AI मॉडेल्ससाठी AZD कॉन्फिगरेशन](#azd-configuration-for-ai-models)
- [डिप्लॉयमेंट पद्धती](#deployment-patterns)
- [मॉडेल व्यवस्थापन](#model-management)
- [उत्पादनविषयक बाबी](#production-considerations)
- [देखरेख आणि निरीक्षणक्षमता](#monitoring-and-observability)

## मॉडेल निवड धोरण

### Microsoft Foundry मधील Azure OpenAI मॉडेल्स

तुमच्या वापराच्या प्रकरणासाठी योग्य मॉडेल निवडा:

Bicep मध्ये मॉडेल डिप्लॉयमेंट घोषित करा (खाली), मनमानी `services.*.config.AZURE_OPENAI_MODELS` सेटिंग्जमध्ये नाही. AZD अशा सेटिंगचा अर्थ मॉडेल संसाधनांची यादी असा लावत नाही. सेवेचा `project` अॅप्लिकेशन स्रोताकडे निर्देश करतो, त्याच्या `infra/` डिरेक्टरीकडे नाही.

उदाहरणांमध्ये प्रकाशित केलेली `gpt-4.1-mini` आवृत्ती **`2025-04-14`** आणि एम्बेडिंग आवृत्ती **`1`**. मॉडेलची आवृत्ती आणि डिप्लॉयमेंट SKU तुमच्या लक्ष्य प्रदेशात समर्थित आहेत याची खात्री करा/तरतूद करण्यापूर्वी खाते तपासा.

### मॉडेल क्षमता नियोजन

| मॉडेलचा प्रकार | वापराचे प्रकरण | उदाहरणार्थ टोकन मागणी | खर्चविषयक बाबी |
|------------|----------|---------------------|-------------------|
| gpt-4.1-mini | चॅट, प्रश्नोत्तरे | 10,000-50,000 TPM | तुमच्या वर्कलोडसाठी खर्च आणि गुणवत्ता यांचे बेंचमार्क करा |
| gpt-4.1 | गुंतागुंतीची कामे | 20,000-100,000 TPM | टोकनच्या खर्चाच्या तुलनेत गुणवत्तेतील वाढ तपासा |
| text-embedding-3-large | शोध, RAG | 30,000-120,000 TPM | क्वेरी ट्रॅफिकसोबतच डेटा अंतर्भूत करण्याचाही विचार करा |
| Whisper | भाषण-ते-मजकूर | ऑडिओचा कालावधी आणि विनंती मर्यादांनुसार नियोजन करा | मजकूर-मॉडेलचे TPM क्षमता सूत्र लागू करू नका |

TPM म्हणजे प्रति मिनिट टोकन. या Standard मजकूर डिप्लॉयमेंटसाठी, ARM `sku.capacity` याचे एकक **1,000 TPM**, वैयक्तिक TPM नव्हे (क्षमता `10` म्हणजे 10,000 TPM). RPM-to-TPM गुणोत्तर मॉडेलनुसार/आणि डिप्लॉयमेंटच्या प्रकारानुसार बदलतात; दोन्ही मर्यादा तपासा [कोटा दस्तऐवजीकरण](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic). या केवळ उदाहरणार्थ मर्यादा आहेत; क्षमता ठरवण्याच्या शिफारसी नाहीत.

## AI मॉडेल्ससाठी AZD कॉन्फिगरेशन

### Bicep टेम्पलेट कॉन्फिगरेशन

Bicep टेम्पलेट्सद्वारे मॉडेल डिप्लॉयमेंट तयार करा:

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

हे संसाधन-गटाच्या व्याप्तीतील **विकास पायाभूत सुविधांचे उदाहरण आहे**, संपूर्ण AZD अॅप्लिकेशन टेम्पलेट नाही. खाते सार्वजनिक नेटवर्क प्रवेशाला अनुमती देते आणि कॉल करणाऱ्यांसाठी Entra ID/RBAC प्रमाणीकरण आवश्यक करते (`Cognitive Services OpenAI User` कॉल करणाऱ्यांसाठी). उत्पादनासाठी प्रकरण 8 मध्ये वर्णन केलेला खाजगी एंडपॉइंट, DNS आणि अॅप्लिकेशन कनेक्टिव्हिटी आवश्यक आहे. AZD ला मुख्य टेम्पलेटमध्ये/पॅरामीटर मॅपिंग आणि अॅप्लिकेशन-होस्ट संसाधनेही आवश्यक आहेत; संपूर्ण डिप्लॉयमेंटसाठी कार्यरत नमुना वापरा.

### पर्यावरण चल

तुमचे अॅप्लिकेशन वातावरण कॉन्फिगर करा:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-4.1-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

ही अॅप्लिकेशनने परिभाषित केलेली नावे आहेत; ती तुमच्या होस्ट कॉन्फिगरेशनशी जोडा. खालील आरोग्य तपासणीमध्ये वापरल्या जाणाऱ्या Azure OpenAI v1 एंडपॉइंटला दिनांकित `api-version` क्वेरी पॅरामीटरची गरज नाही; जुन्या `AzureOpenAI` क्लायंटना त्याची गरज असते, त्यामुळे तुमच्या अॅप्लिकेशनने वापरलेल्या API पिढीनुसार काम करा.

## डिप्लॉयमेंट पद्धती

### पद्धत 1: एकल-प्रदेश डिप्लॉयमेंट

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

यासाठी सर्वोत्तम:
- विकास आणि चाचणी
- एकाच बाजारपेठेसाठीचे अॅप्लिकेशन्स
- खर्चाचे अनुकूलन

### पद्धत 2: बहु-प्रदेशीय डिप्लॉयमेंट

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

वगळलेले खाते गुणधर्म/SKU देणे आवश्यक आहे; जसे लिहिले आहे तसे हा भाग डिप्लॉय करता येत नाही. प्रत्येक खात्यात मॉडेल डिप्लॉय करा आणि राउटिंग,/फेलओव्हर आणि डेटा-निवास नियंत्रण स्वतंत्रपणे लागू करा.

यासाठी सर्वोत्तम:
- जागतिक अॅप्लिकेशन्स
- उच्च उपलब्धतेच्या गरजा
- लोडचे वितरण

### पद्धत 3: संकरित डिप्लॉयमेंट

Microsoft Foundry Models इतर AI सेवांसोबत एकत्र वापरा:

पुढील भागांमध्ये नावे आणि `location` समाविष्ट करणाऱ्या टेम्पलेटद्वारे पुरवले जातील असे गृहीत धरले आहे.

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

## मॉडेल व्यवस्थापन

### आवृत्ती नियंत्रण

तुमच्या अॅप्लिकेशनच्या कॉन्फिगरेशनमध्ये किंवा IaC मध्ये मॉडेलच्या आवृत्त्यांची नोंद ठेवा. हा JSON **अॅप्लिकेशनने परिभाषित केलेले उदाहरण आहे**, अंगभूत AZD मॉडेल स्कीमा नाही; फॉलबॅक स्पष्टपणे लागू करून डिप्लॉय करणे आवश्यक आहे:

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

### मॉडेल अद्यतने

फक्त-वाचन उपलब्धता तपासणीसाठी AZD हुक वापरा, नंतर IaC अद्यतनित करून त्याची तरतूद करा:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-4.1-mini']"

```

चालवा `azd up` **हुकच्या बाहेर** बदललेली मॉडेल पायाभूत सुविधा लागू करण्यासाठी आणि कोड डिप्लॉय करण्यासाठी. कधीही कॉल करू नका `azd deploy` एखाद्या `predeploy` हुकमधून: त्यामुळे तोच हुक पुन्हा सुरू होतो. `azd deploy --timeout 1800` अॅप्लिकेशन डिप्लॉयमेंटची वेळमर्यादा वाढवते; Bicep संसाधने अद्यतनित करत नाही.

### A/B चाचणी

खालील उदाहरणार्थ संसाधन डिप्लॉयमेंटचे नाव आणि क्षमता निवडते; ते तयार करते **एक** डिप्लॉयमेंट, A/B चाचणी नव्हे. प्रत्यक्ष प्रयोगासाठी दोन वेगवेगळी डिप्लॉयमेंट संसाधने तयार करा, विनंत्यांचा नियंत्रित भाग प्रत्येकीकडे वळवा आणि गुणवत्ता, विलंब व खर्च यांची तुलना करा. यामध्ये खाते उदाहरणातील/गृहीत धरले आहे: `openAi` खाते उदाहरणातील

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

## उत्पादनविषयक बाबी

### क्षमता नियोजन

वापराच्या पद्धतींवर आधारित आवश्यक क्षमता मोजा:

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

अपेक्षित आउटपुट: `Required capacity: 9100 TPM`. 1,000-TPM क्षमता एककांनुसार, किमान इतकी क्षमता मिळेल असे वरच्या पूर्णांकापर्यंत वाढवा `10`, नंतर मॉडेलनुसार RPM आणि सेवा दर-मर्यादा अंदाज तपासा (मागवलेल्या आउटपुट बजेटसह). टोकन मागणीचा हा अंदाज थ्रॉटलिंग टाळण्याची हमी देत नाही.

### ऑटो-स्केलिंग कॉन्फिगरेशन

Container Apps साठी ऑटो-स्केलिंग कॉन्फिगर करा:

**अंशतः संसाधन:** हे विलीन करा `template.scale` स्थान, व्यवस्थापित वातावरण, कंटेनर इमेज, संसाधने आणि इनग्रेस यांचा समावेश असलेल्या संपूर्ण Container App मध्ये सेटिंग्ज विलीन करा. रेप्लिकाज स्केल केल्याने मॉडेलचा कोटा वाढत नाही.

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

### खर्चाचे अनुकूलन

खर्च नियंत्रणे लागू करा:

**उदाहरणार्थ बजेट संसाधन:** परिभाषित करा `budgetStartDate` UTC मधील चालू महिन्याचा पहिला दिवस म्हणून (उदाहरणार्थ `2026-11-01T00:00:00Z` या पुनरावलोकनासाठी), आणि संपर्काचा पत्ता बदला. प्रारंभ तारीख सेवेच्या सध्याच्या तारीखविषयक अटींचे पालन करणारी असावी. बजेट विलंबाने येणाऱ्या बिलिंग डेटाबद्दल सूचना देते; खर्च थांबवत नाही.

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

## देखरेख आणि निरीक्षणक्षमता

### Application Insights एकत्रीकरण

AI वर्कलोडसाठी देखरेख कॉन्फिगर करा:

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

या संसाधनाच्या भागामध्ये `applicationInsightsName`, `location`आणि आधीपासून अस्तित्वात असलेले `logAnalyticsWorkspace`असल्याचे गृहीत धरले आहे. हे देखरेख व्यवस्था तयार करते; पण अॅपचे इंस्ट्रुमेंटेशन करत नाही किंवा सानुकूल मेट्रिक्स तयार करत नाही.

### सानुकूल मेट्रिक्स

AI-विशिष्ट मेट्रिक्सचा मागोवा घ्या:

समर्थित [Azure Monitor OpenTelemetry वितरण](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)वापरा; जुना `applicationinsights` Python SDK नव्हे. स्थापित करा `azure-monitor-opentelemetry`, कॉन्फिगर करा `APPLICATIONINSIGHTS_CONNECTION_STRING`, आणि स्टार्टअपवेळी एकदाच सुरू करा:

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

यातून विशेषता पाठवण्याचे उदाहरण दाखवले आहे; प्रत्यक्ष मॉडेल-कॉल इंस्ट्रुमेंटेशन नाही. कालावधी मोजण्यासाठी प्रत्यक्ष विनंतीला स्पॅनमध्ये गुंडाळा; तपासा `dependencies`/`traces` Application Insights मध्ये. संवेदनशील माहिती असलेले प्रॉम्प्ट, प्रतिसाद, की किंवा कच्चे अपवाद संदेश पाठवू नका.

### आरोग्य तपासण्या

AI सेवा आरोग्य देखरेख लागू करा:

स्थापित करा `fastapi`, `uvicorn`, `httpx`, आणि `azure-identity`. वर दिलेले एंडपॉइंट/डिप्लॉयमेंट चल सेट करा आणि कॉल करणाऱ्याला `Cognitive Services OpenAI User`परवानगी द्या. ही **तयारी तपासणी** Entra ID सह Azure OpenAI v1 डेटा प्लेन वापरते; यामध्ये बिल आकारली जाणारी मॉडेल विनंती केली जाते. असे चालवा `uvicorn health:app` म्हणून जतन केल्यानंतर `health.py`. स्वतंत्र, हलकी लाइव्हनेस तपासणी वापरा; दर-मर्यादा लागू करा/तयारीचे निकाल कॅश करा आणि प्रवेश नियंत्रणांशिवाय हा मार्ग सार्वजनिक करू नका.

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

अपेक्षित: `GET /health/ai-models` परत करते `200 {"status":"healthy"}` कॉन्फिगर केलेले चॅट डिप्लॉयमेंट वापरण्यायोग्य असल्यास, किंवा `503` अपस्ट्रीम तपशील उघड न करता. डिप्लॉयमेंटची यादी करणे ही व्यवस्थापन-प्लेनची क्रिया आहे; ती वैध डेटा-प्लेन आरोग्य तपासणी नाही.

## पुढील पायऱ्या

1. **याचे पुनरावलोकन करा [Microsoft Foundry एकत्रीकरण मार्गदर्शक](microsoft-foundry-integration.md)** सेवा एकत्रीकरणाच्या पद्धतींसाठी
2. **पूर्ण करा [AI कार्यशाळा प्रयोगशाळा](ai-workshop-lab.md)** प्रत्यक्ष अनुभवासाठी
3. **लागू करा [उत्पादनासाठीच्या AI पद्धती](../chapter-08-production/production-ai-practices.md)** एंटरप्राइझ डिप्लॉयमेंटसाठी
4. **पहा [AI समस्यानिवारण मार्गदर्शक](../chapter-07-troubleshooting/ai-troubleshooting.md)** सामान्य समस्यांसाठी

## संसाधने

- [Microsoft Foundry Models मॉडेल उपलब्धता](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Azure Developer CLI दस्तऐवजीकरण](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Container Apps स्केलिंग](https://learn.microsoft.com/azure/container-apps/scale-app)
- [AI मॉडेल खर्चाचे अनुकूलन](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**प्रकरण नेव्हिगेशन:**
- **📚 कोर्सचे मुख्यपृष्ठ**: [नवशिक्यांसाठी AZD](../../README.md)
- **📖 सध्याचे प्रकरण**: प्रकरण 2 - AI-प्रथम विकास
- **⬅️ मागील**: [AI एजंट](agents.md)
- **➡️ पुढील**: [AI कार्यशाळा प्रयोगशाळा](ai-workshop-lab.md)
- **🚀 पुढील प्रकरण**: [प्रकरण 3: कॉन्फिगरेशन](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->