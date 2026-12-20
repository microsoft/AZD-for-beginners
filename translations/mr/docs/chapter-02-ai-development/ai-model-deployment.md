# 使用 Azure Developer CLI 部署 AI 模型

**章節導覽:**
- **📚 課程首頁**: [AZD For Beginners](../../README.md)
- **📖 目前章節**: 第 2 章 - AI 優先開發
- **⬅️ मागील**: [AI एजंट](agents.md)
- **➡️ पुढील**: [AI कार्यशाळा प्रयोगशाळा](ai-workshop-lab.md)
- **🚀 पुढील प्रकरण**: [प्रकरण 3: कॉन्फिगरेशन](../chapter-03-configuration/configuration.md)

या मार्गदर्शकामध्ये AZD टेम्पलेट वापरून AI मॉडेल तैनात करण्याच्या सर्वसमावेशक सूचना दिल्या आहेत. यात मॉडेल निवडीपासून उत्पादन तैनातीच्या पद्धतींपर्यंत सर्व बाबी समाविष्ट आहेत.

> **प्रकाशन पुनरावलोकन (2026-11-04):** संबंधित CLI बदलांचे पुनरावलोकन यांच्याशी केले गेले `azd` `1.37.2`; मॉडेलची उपलब्धता, आवृत्त्या आणि कोटा हे प्रदेश व सबस्क्रिप्शननुसार बदलतात. `azd deploy --timeout <seconds>` सेवा तैनातीची वेळमर्यादा नियंत्रित करते; एजंट सक्रिय होईल याची हमी देत नाही. पाहा [सध्याच्या प्रकाशन नोंदी आणि AI स्थलांतर मार्गदर्शन](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

> **मॉडेल अद्ययावत (2026-12-10):** खालील उदाहरणांमध्ये कॅटलॉगद्वारे पडताळलेली GA मॉडेल्स वापरली आहेत,
> आता GPT-4.1 आवृत्त्या म्हणून लेबल केलेल्या नाहीत `Legacy`. जीवनचक्र तपासा **आणि** SKU/आधी
> प्रत्येक तैनाती; जुने, नापसंत केलेले आणि निवृत्त आवृत्त्या वगळा. संपूर्ण माहितीसाठी
> पासवर्डशिवाय प्रकल्प आणि सध्याचा v1 क्लायंट वापरण्यासाठी, वापरा
> [स्थानिक चॅट नमुना](../../examples/azure-openai-chat/README.md).

## अनुक्रमणिका

- [मॉडेल निवड धोरण](#model-selection-strategy)
- [AI मॉडेलसाठी AZD कॉन्फिगरेशन](#azd-configuration-for-ai-models)
- [तैनातीच्या पद्धती](#deployment-patterns)
- [मॉडेल व्यवस्थापन](#model-management)
- [उत्पादनविषयक बाबी](#production-considerations)
- [देखरेख आणि निरीक्षणक्षमता](#monitoring-and-observability)

## मॉडेल निवड धोरण

### Microsoft Foundry मधील Azure OpenAI मॉडेल्स

तुमच्या वापराच्या परिस्थितीसाठी योग्य मॉडेल निवडा:

Bicep मध्ये मॉडेल तैनाती घोषित करा (खाली), मनमानी `services.*.config.AZURE_OPENAI_MODELS` सेटिंग्ज `project` कडे निर्देश करते `infra/` डिरेक्टरी.

उदाहरणांमध्ये `gpt-5.4-mini` आवृत्ती **`2026-03-17`**, `gpt-6.1-sol` आवृत्ती
**`2026-09-29`**, आणि एम्बेडिंग आवृत्ती **`1`**. त्या
`GenerallyAvailable` पुनरावलोकनाच्या वेळी East US 2 मध्ये उपलब्ध असल्याचे नमूद केले होते. प्रत्येक अचूक मॉडेल आवृत्तीची खात्री करा
आणि तुमच्या प्रदेशातील तैनाती SKU ची/तरतूद करण्यापूर्वी खात्याची.

### मॉडेल क्षमतेचे नियोजन

| मॉडेल प्रकार | वापराची परिस्थिती | उदाहरणार्थ टोकनची मागणी | खर्चविषयक बाबी |
|------------|----------|---------------------|-------------------|
| gpt-5.4-mini | चॅट, प्रश्नोत्तरे | 10,000-50,000 TPM | तुमच्या वर्कलोडसाठी खर्च आणि गुणवत्ता यांची तुलना करा |
| gpt-6.1-sol | गुंतागुंतीची कामे | 20,000-100,000 TPM | टोकनच्या खर्चाच्या तुलनेत गुणवत्तेतील सुधारणा तपासा |
| text-embedding-3-large | शोध, RAG | 30,000-120,000 TPM | डेटा अंतर्भूत करण्याबरोबरच क्वेरी ट्रॅफिकचाही विचार करा |
| Whisper | वाणीचे मजकुरात रूपांतर | ऑडिओचा कालावधी आणि विनंती मर्यादांनुसार नियोजन करा | मजकूर-मॉडेलचे TPM क्षमता सूत्र लागू करू नका |

TPM म्हणजे प्रति मिनिट टोकन. ARM `sku.capacity` वापरते **मॉडेल/SKU-नुसार विशिष्ट एकके,**,
कच्चे TPM नाही. आधुनिक तर्कशक्तीक्षम
मॉडेलसाठी एका युनिटचा अर्थ नेहमी 1,000 TPM असतो असे गृहीत धरू नका. यांच्याशी तुलना करून प्रति युनिट TPM आणि प्रति युनिट RPM या दोन्हींची पडताळणी करा
[कोटा दस्तऐवजीकरण](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic).
या मर्यादा मागणीची केवळ उदाहरणे आहेत; त्या क्षमतेच्या शिफारसी नाहीत.

## AI मॉडेलसाठी AZD कॉन्फिगरेशन

### Bicep टेम्पलेट कॉन्फिगरेशन

Bicep टेम्पलेटद्वारे मॉडेल तैनाती तयार करा:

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

हा संसाधन-गटाच्या व्याप्तीतील **विकास पायाभूत सुविधांचा नमुना आहे**, संपूर्ण AZD ॲप्लिकेशन टेम्पलेट नाही. हे खाते सार्वजनिक नेटवर्क प्रवेशास अनुमती देते आणि कॉल करणाऱ्यांसाठी Entra ID/RBAC प्रमाणीकरण (`Cognitive Services OpenAI User` आवश्यक करते). उत्पादनासाठी प्रकरण 8 मध्ये वर्णन केलेला खाजगी एंडपॉइंट, DNS आणि ॲप्लिकेशन कनेक्टिव्हिटी आवश्यक आहे. AZD ला मुख्य टेम्पलेटचे/पॅरामीटर मॅपिंग आणि ॲप्लिकेशन-होस्ट संसाधनेही आवश्यक आहेत; पूर्ण तैनातीसाठी कार्यरत नमुना वापरा.

### पर्यावरण चल

तुमच्या ॲप्लिकेशनचे वातावरण कॉन्फिगर करा:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-5.4-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

ही ॲप्लिकेशनने परिभाषित केलेली नावे आहेत; ती तुमच्या होस्ट कॉन्फिगरेशनशी जोडा. खालील आरोग्य तपासणीमध्ये वापरल्या जाणाऱ्या Azure OpenAI v1 एंडपॉइंटला दिनांकित `api-version` क्वेरी पॅरामीटरची आवश्यकता नाही; जुन्या `AzureOpenAI` क्लायंटना तो लागतो, त्यामुळे तुमच्या ॲप्लिकेशनने वापरलेल्या API आवृत्तीनुसार कृती करा.

## तैनातीच्या पद्धती

### पद्धत 1: एकाच प्रदेशात तैनाती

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

यासाठी सर्वोत्तम:
- विकास आणि चाचणी
- एकाच बाजारपेठेतील ॲप्लिकेशन्स
- खर्चाचे अनुकूलन

### पद्धत 2: बहु-प्रदेशीय तैनाती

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

वगळलेले खाते गुणधर्म/अपूर्ण आहेत; हा भाग जशाचा तसा तैनात करता येत नाही. प्रत्येक खात्यात मॉडेल तैनात करा आणि मार्गनियोजनाची अंमलबजावणी/फेलओव्हर आणि डेटा-निवास नियंत्रण स्वतंत्रपणे करा.

यासाठी सर्वोत्तम:
- जागतिक ॲप्लिकेशन्स
- उच्च उपलब्धतेची आवश्यकता
- लोड वितरण

### पद्धत 3: संकरित तैनाती

Microsoft Foundry मॉडेल्सना इतर AI सेवांसह एकत्र वापरा:

पुढील भागांमध्ये नावे आणि `location` समाविष्ट टेम्पलेटद्वारे पुरवले आहेत असे गृहीत धरले आहे.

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

तुमच्या ॲप्लिकेशनच्या कॉन्फिगरेशनमध्ये किंवा IaC मध्ये मॉडेलच्या आवृत्त्यांची नोंद ठेवा. हे JSON **ॲप्लिकेशनने परिभाषित केलेले उदाहरण आहे**, अंगभूत AZD मॉडेल स्कीमा नाही; फॉलबॅकची स्पष्टपणे अंमलबजावणी करून तैनाती करणे आवश्यक आहे:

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

### मॉडेल अद्यतने

फक्त-वाचन उपलब्धता तपासणीसाठी AZD हुक वापरा, नंतर IaC अद्ययावत करून त्याची तरतूद करा:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-5.4-mini' && lifecycleStatus=='GenerallyAvailable']"

```

चालवा `azd up` **हुकच्या बाहेर** बदललेली मॉडेल पायाभूत सुविधा लागू करण्यासाठी आणि कोड तैनात करण्यासाठी. कधीही कॉल करू नका `azd deploy` एखाद्या `predeploy` हुकमधून: त्यामुळे तोच हुक पुन्हा सुरू होतो. `azd deploy --timeout 1800` ॲप्लिकेशन तैनातीची वेळमर्यादा वाढवते; ते Bicep संसाधने अद्ययावत करत नाही.

### एक/B चाचणी

खालील उदाहरणातील संसाधन तैनातीचे नाव आणि क्षमता निवडते; ते तयार करते **एक** तैनाती, A/B चाचणी नाही. प्रत्यक्ष प्रयोगासाठी दोन स्वतंत्र तैनाती संसाधने तयार करा, विनंत्यांचा नियंत्रित भाग प्रत्येकीकडे पाठवा आणि गुणवत्ता, विलंब व खर्चाची तुलना करा. हे गृहीत धरते की `openAi` खात्याच्या उदाहरणामधून उपलब्ध आहे:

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

## उत्पादनविषयक बाबी

### क्षमता नियोजन

वापराच्या पद्धतींवर आधारित आवश्यक क्षमतेची गणना करा:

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

अपेक्षित आउटपुट: `Required capacity: 9100 TPM`. निवडलेल्या मॉडेलच्या/SKU चे
दस्तऐवजीकृत प्रति-युनिट TPM वापरून भागाकार करा, पुढील पूर्णांकापर्यंत वाढवा आणि RPM तसेच सेवा दर-मर्यादा अंदाज तपासा,
यात विनंती केलेल्या आउटपुट बजेटचाही समावेश करा. या अंदाजामुळे थ्रॉटलिंग होणार नाही याची हमी मिळत नाही.

### ऑटो-स्केलिंग कॉन्फिगरेशन

Container Apps साठी ऑटो-स्केलिंग कॉन्फिगर करा:

**अपूर्ण संसाधन:** एकत्र करा `template.scale` स्थान, व्यवस्थापित पर्यावरण, कंटेनर इमेज, संसाधने आणि इनग्रेससह संपूर्ण Container App मध्ये सेटिंग्ज समाविष्ट करा. प्रतिकृतींचे स्केलिंग केल्याने मॉडेलचा कोटा वाढत नाही.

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

खर्च नियंत्रण लागू करा:

**उदाहरणार्थ बजेट संसाधन:** परिभाषित करा `budgetStartDate` UTC मधील चालू महिन्याचा पहिला दिवस म्हणून (उदाहरणार्थ `2026-11-01T00:00:00Z` या पुनरावलोकनासाठी), आणि संपर्काचा पत्ता बदला. प्रारंभ तारीख सेवेच्या सध्याच्या तारीखविषयक अटींची पूर्तता करणारी असावी. बजेट विलंबाने मिळणाऱ्या बिलिंग डेटावर सूचना देते; खर्च थांबवत नाही.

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

संसाधनाच्या या भागात `applicationInsightsName`, `location`आणि आधीपासून अस्तित्वात असलेला `logAnalyticsWorkspace`असल्याचे गृहीत धरले आहे. यात देखरेख संसाधने तयार होतात, पण ॲपला इन्स्ट्रुमेंटेशन दिले जात नाही किंवा सानुकूल मेट्रिक्स तयार होत नाहीत.

### सानुकूल मेट्रिक्स

AI-विशिष्ट मेट्रिक्सचा मागोवा घ्या:

समर्थित [Azure Monitor OpenTelemetry वितरण](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)वापरा; जुने `applicationinsights` Python SDK नव्हे. स्थापित करा `azure-monitor-opentelemetry`, कॉन्फिगर करा `APPLICATIONINSIGHTS_CONNECTION_STRING`आणि स्टार्टअपवेळी एकदाच प्रारंभ करा:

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

हे गुणधर्म उत्सर्जित करण्याचे उदाहरण आहे; प्रत्यक्ष मॉडेल-कॉल इन्स्ट्रुमेंटेशन नाही. कालावधी मोजण्यासाठी प्रत्यक्ष विनंती स्पॅनमध्ये गुंडाळा; तपासा `dependencies`/`traces` Application Insights मध्ये. संवेदनशील डेटा असलेले प्रॉम्प्ट, प्रतिसाद, की किंवा कच्चे अपवाद संदेश पाठवू नका.

### आरोग्य तपासण्या

AI सेवांच्या आरोग्यावर लक्ष ठेवण्याची अंमलबजावणी करा:

स्थापित करा `fastapi`, `uvicorn`, `httpx`, आणि `azure-identity`. वरील एंडपॉइंट/तैनाती चल सेट करा आणि कॉल करणाऱ्याला `Cognitive Services OpenAI User`परवानगी द्या. ही **तत्परता तपासणी** Entra ID सह Azure OpenAI v1 डेटा प्लेन वापरते; यात शुल्क आकारले जाणारे मॉडेल कॉल केले जाते. यासह चालवा `uvicorn health:app` म्हणून जतन केल्यानंतर `health.py`. स्वतंत्र, हलकी लाइव्हनेस तपासणी वापरा; तत्परतेचे निकाल दर-मर्यादित/करून कॅशे करा आणि प्रवेश नियंत्रणांशिवाय हा मार्ग सार्वजनिक करू नका.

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

अपेक्षित: `GET /health/ai-models` परत करते `200 {"status":"healthy"}` कॉन्फिगर केलेली चॅट तैनाती वापरण्यायोग्य असताना, किंवा `503` अपस्ट्रीम तपशील उघड न करता. तैनातींची यादी करणे ही व्यवस्थापन-प्लेनची कृती आहे; ती वैध डेटा-प्लेन आरोग्य तपासणी नाही.

## पुढील पायऱ्या

1. **पुनरावलोकन करा [Microsoft Foundry एकत्रीकरण मार्गदर्शक](microsoft-foundry-integration.md)** सेवा एकत्रीकरणाच्या पद्धतींसाठी
2. **पूर्ण करा [AI कार्यशाळा प्रयोगशाळा](ai-workshop-lab.md)** प्रत्यक्ष अनुभवासाठी
3. **अंमलात आणा [उत्पादनासाठी AI पद्धती](../chapter-08-production/production-ai-practices.md)** एंटरप्राइझ तैनातींसाठी
4. **पाहा [AI समस्यानिवारण मार्गदर्शक](../chapter-07-troubleshooting/ai-troubleshooting.md)** सामान्य समस्यांसाठी

## संसाधने

- [Microsoft Foundry मॉडेल्सची उपलब्धता](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Azure Developer CLI दस्तऐवजीकरण](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Container Apps स्केलिंग](https://learn.microsoft.com/azure/container-apps/scale-app)
- [AI मॉडेल खर्चाचे अनुकूलन](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**प्रकरण नेव्हिगेशन:**
- **📚 अभ्यासक्रमाचे मुख्यपृष्ठ**: [AZD For Beginners](../../README.md)
- **📖 सध्याचे प्रकरण**: प्रकरण 2 - AI-प्रथम विकास
- **⬅️ मागील**: [AI एजंट](agents.md)
- **➡️ पुढील**: [AI कार्यशाळा प्रयोगशाळा](ai-workshop-lab.md)
- **🚀 पुढील प्रकरण**: [प्रकरण 3: कॉन्फिगरेशन](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->