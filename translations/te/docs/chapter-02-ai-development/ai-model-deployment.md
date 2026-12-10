# Azure Developer CLIతో AI మోడల్ విస్తరణ

**అధ్యాయ నావిగేషన్:**
- **📚 కోర్సు హోమ్**: [AZD For Beginners](../../README.md)
- **📖 ప్రస్తుత అధ్యాయం**: అధ్యాయం 2 - AI-First Development
- **⬅మునుపటి**: [AI ఏజెంట్లు](agents.md)
- **➡తదుపరి**: [AI Workshop Lab](ai-workshop-lab.md)
- **🚀 తదుపరి అధ్యాయం**: [అధ్యాయం 3: కాన్ఫిగరేషన్](../chapter-03-configuration/configuration.md)

ఈ గైడ్‌లో మోడల్ ఎంపిక నుంచి ప్రొడక్షన్ విస్తరణ నమూనాల వరకు, AZD టెంప్లేట్‌లను ఉపయోగించి AI మోడళ్లను విస్తరించడానికి అవసరమైన సమగ్ర సూచనలు ఉన్నాయి.

> **విడుదల సమీక్ష (2026-11-04):** సంబంధిత CLI మార్పులను దీనితో సమీక్షించారు `azd` `1.37.2`; మోడల్ లభ్యత, వెర్షన్‌లు, కోటా ప్రాంతం మరియు సబ్‌స్క్రిప్షన్‌పై ఆధారపడి ఉంటాయి. `azd deploy --timeout <seconds>` ఇది ఏజెంట్ యాక్టివేషన్‌కు హామీ ఇవ్వదు; సేవ విస్తరణ సమయ విండోను మాత్రమే నియంత్రిస్తుంది. చూడండి [ప్రస్తుత విడుదల గమనికలు మరియు AI మైగ్రేషన్ మార్గదర్శకం](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

## విషయ సూచిక

- [మోడల్ ఎంపిక వ్యూహం](#model-selection-strategy)
- [AI మోడళ్ల కోసం AZD కాన్ఫిగరేషన్](#azd-configuration-for-ai-models)
- [విస్తరణ నమూనాలు](#deployment-patterns)
- [మోడల్ నిర్వహణ](#model-management)
- [ప్రొడక్షన్ పరిగణనలు](#production-considerations)
- [పర్యవేక్షణ మరియు పరిశీలన సామర్థ్యం](#monitoring-and-observability)

## మోడల్ ఎంపిక వ్యూహం

### Microsoft Foundryలో Azure OpenAI మోడళ్లు

మీ వినియోగ సందర్భానికి సరైన మోడల్‌ను ఎంచుకోండి:

మోడల్ విస్తరణలను Bicepలో ప్రకటించండి (క్రింద), యాదృచ్ఛిక `services.*.config.AZURE_OPENAI_MODELS` సెట్టింగ్‌లలో కాదు. అటువంటి సెట్టింగ్‌ను మోడల్ వనరుల జాబితాగా AZD అర్థం చేసుకోదు. సేవ యొక్క `project` అప్లికేషన్ సోర్స్‌ను సూచిస్తుంది; దాని `infra/` డైరెక్టరీని కాదు.

ఉదాహరణల్లో ప్రచురితమైన `gpt-4.1-mini` వెర్షన్ **`2025-04-14`** మరియు ఎంబెడ్డింగ్ వెర్షన్‌ను ఉపయోగించారు **`1`**. మీ లక్ష్య ప్రాంతంలో మోడల్ వెర్షన్ మరియు విస్తరణ SKUకి మద్దతు ఉందని నిర్ధారించుకోండి/ప్రొవిజనింగ్‌కు ముందు ఖాతాలో.

### మోడల్ సామర్థ్య ప్రణాళిక

| మోడల్ రకం | వినియోగ సందర్భం | ఉదాహరణ టోకెన్ డిమాండ్ | ఖర్చు పరిగణనలు |
|------------|----------|---------------------|-------------------|
| gpt-4.1-mini | చాట్, ప్రశ్నోత్తరాలు | 10,000-50,000 TPM | మీ పనిభారం కోసం ఖర్చు మరియు నాణ్యతను బెంచ్‌మార్క్ చేయండి |
| gpt-4.1 | సంక్లిష్ట పనులు | 20,000-100,000 TPM | టోకెన్ ఖర్చుతో పోల్చి నాణ్యతలో వచ్చే మెరుగుదలను అంచనా వేయండి |
| text-embedding-3-large | శోధన, RAG | 30,000-120,000 TPM | ఇన్‌జెషన్‌తో పాటు ప్రశ్నల ట్రాఫిక్‌ను కూడా పరిగణనలోకి తీసుకోండి |
| Whisper | స్పీచ్-టు-టెక్స్ట్ | ఆడియో వ్యవధి మరియు అభ్యర్థన పరిమితుల ఆధారంగా ప్రణాళిక చేయండి | టెక్స్ట్ మోడల్ TPM సామర్థ్య సూత్రాన్ని వర్తింపజేయవద్దు |

TPM అంటే నిమిషానికి టోకెన్‌లు. ఈ Standard టెక్స్ట్ విస్తరణల కోసం, ARM `sku.capacity` లో **1,000-TPM యూనిట్ల**, వ్యక్తిగత TPM సామర్థ్యం కాదు (సామర్థ్యం `10` అంటే 10,000 TPM). RPM-to-TPM నిష్పత్తులు మోడల్‌ను బట్టి మారుతాయి/విస్తరణ రకం; రెండు పరిమితులనూ దీనితో సరిపోల్చి ధృవీకరించండి [కోటా డాక్యుమెంటేషన్](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic). ఈ పరిధులు ఉదాహరణలు మాత్రమే; పరిమాణ నిర్ణయ సిఫార్సులు కావు.

## AI మోడళ్ల కోసం AZD కాన్ఫిగరేషన్

### Bicep టెంప్లేట్ కాన్ఫిగరేషన్

Bicep టెంప్లేట్‌ల ద్వారా మోడల్ విస్తరణలను సృష్టించండి:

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

ఇది రిసోర్స్-గ్రూప్ పరిధిలోని **అభివృద్ధి మౌలిక సదుపాయాల ఉదాహరణ**, పూర్తి AZD అప్లికేషన్ టెంప్లేట్ కాదు. ఈ ఖాతా పబ్లిక్ నెట్‌వర్క్ యాక్సెస్‌ను అనుమతిస్తుంది మరియు Entra ID/RBAC ప్రామాణీకరణను (`Cognitive Services OpenAI User` కాల్ చేసేవారికి తప్పనిసరి చేస్తుంది). ప్రొడక్షన్ కోసం అధ్యాయం 8లో వివరించిన ప్రైవేట్ ఎండ్‌పాయింట్, DNS, అప్లికేషన్ కనెక్టివిటీ అవసరం. AZDకు ప్రధాన టెంప్లేట్‌లో/పారామీటర్ మ్యాపింగ్ మరియు అప్లికేషన్ హోస్ట్ వనరులు కూడా అవసరం; పూర్తి విస్తరణ కోసం పనిచేసే నమూనాను ఉపయోగించండి.

### పర్యావరణ వేరియబుల్స్

మీ అప్లికేషన్ పర్యావరణాన్ని కాన్ఫిగర్ చేయండి:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-4.1-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

ఇవి అప్లికేషన్ నిర్వచించిన పేర్లు; వాటిని మీ హోస్ట్ కాన్ఫిగరేషన్‌కు అనుసంధానించండి. దిగువ హెల్త్ చెక్ ఉపయోగించే Azure OpenAI v1 ఎండ్‌పాయింట్‌కు తేదీతో కూడిన `api-version` క్వెరీ పరామీటర్ అవసరం లేదు; పాత `AzureOpenAI` క్లయింట్‌లకు అది అవసరం, కాబట్టి మీ అప్లికేషన్ ఉపయోగించే API తరం ప్రకారం అనుసరించండి.

## విస్తరణ నమూనాలు

### నమూనా 1: ఒకే ప్రాంతంలో విస్తరణ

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

దీనికి అనుకూలం:
- అభివృద్ధి మరియు పరీక్ష
- ఒకే మార్కెట్‌కు చెందిన అప్లికేషన్‌లు
- ఖర్చు ఆప్టిమైజేషన్

### నమూనా 2: బహుళ ప్రాంతాల్లో విస్తరణ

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

వదిలివేసిన ఖాతా లక్షణాలకు/SKUని తప్పనిసరిగా అందించాలి; ఈ భాగాన్ని యథాతథంగా విస్తరించలేరు. ప్రతి ఖాతాలో మోడళ్లను విస్తరించి, రూటింగ్‌ను అమలు చేయండి/ఫెయిలోవర్ మరియు డేటా రెసిడెన్సీ నియంత్రణలను విడిగా అమలు చేయండి.

దీనికి అనుకూలం:
- ప్రపంచవ్యాప్తంగా ఉపయోగించే అప్లికేషన్‌లు
- అధిక లభ్యత అవసరాలు
- లోడ్ పంపిణీ

### నమూనా 3: హైబ్రిడ్ విస్తరణ

Microsoft Foundry మోడళ్లను ఇతర AI సేవలతో కలపండి:

క్రింది భాగాలకు పేర్లు మరియు `location` కంటైనింగ్ టెంప్లేట్‌లో అందించబడినవిగా ఉండాలి.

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

## మోడల్ నిర్వహణ

### వెర్షన్ నియంత్రణ

మీ అప్లికేషన్ కాన్ఫిగరేషన్ లేదా IaCలో మోడల్ వెర్షన్‌లను ట్రాక్ చేయండి. ఈ JSON ఒక **అప్లికేషన్ నిర్వచించిన ఉదాహరణ**, అంతర్నిర్మిత AZD మోడల్ స్కీమా కాదు; ఫాల్‌బ్యాక్‌ను స్పష్టంగా అమలు చేసి విస్తరించాలి:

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

### మోడల్ నవీకరణలు

చదవడానికి మాత్రమే ఉండే లభ్యత తనిఖీ కోసం AZD హుక్‌ను ఉపయోగించి, ఆపై IaCను నవీకరించి ప్రొవిజన్ చేయండి:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-4.1-mini']"

```

నడపండి `azd up` **హుక్ వెలుపల** మారిన మోడల్ మౌలిక సదుపాయాలను వర్తింపజేసి కోడ్‌ను విస్తరించడానికి. ఎప్పుడూ `azd deploy` ను ఒక `predeploy` హుక్ నుంచి పిలవకండి: అది అదే హుక్‌ను మళ్లీ మళ్లీ ట్రిగ్గర్ చేస్తుంది. `azd deploy --timeout 1800` అప్లికేషన్ విస్తరణ సమయ పరిమితిని పెంచుతుంది; ఇది Bicep వనరులను నవీకరించదు.

### A/B పరీక్ష

క్రింద చూపిన వనరు విస్తరణ పేరు మరియు సామర్థ్యాన్ని ఎంచుకుంటుంది; ఇది సృష్టించేది **ఒక** విస్తరణ మాత్రమే, A/B పరీక్ష కాదు. నిజమైన ప్రయోగం కోసం, రెండు వేర్వేరు విస్తరణ వనరులను ప్రొవిజన్ చేసి, నియంత్రిత అభ్యర్థనల భాగాన్ని ఒక్కోదానికి రూట్ చేసి, నాణ్యత, జాప్యం, ఖర్చును పోల్చండి. ఇది ఖాతా ఉదాహరణలోని `openAi` ను ముందే అందించినట్లు భావిస్తుంది:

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

## ప్రొడక్షన్ పరిగణనలు

### సామర్థ్య ప్రణాళిక

వినియోగ నమూనాల ఆధారంగా అవసరమైన సామర్థ్యాన్ని లెక్కించండి:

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

అంచనా అవుట్‌పుట్: `Required capacity: 9100 TPM`. 1,000-TPM సామర్థ్య యూనిట్లతో, కనీసం `10`కు పైకి రౌండ్ చేసి, ఆపై మోడల్‌కు ప్రత్యేకమైన RPM మరియు సేవ రేట్-లిమిట్ అంచనాను ధృవీకరించండి (అభ్యర్థించిన అవుట్‌పుట్ బడ్జెట్‌తో సహా). ఈ టోకెన్ డిమాండ్ అంచనా థ్రాట్లింగ్ జరగదనే హామీ కాదు.

### ఆటో-స్కేలింగ్ కాన్ఫిగరేషన్

Container Apps కోసం ఆటో-స్కేలింగ్‌ను కాన్ఫిగర్ చేయండి:

**వనరు యొక్క కొంత భాగం:** సెట్టింగ్‌లను `template.scale` లొకేషన్, నిర్వహిత ఎన్విరాన్‌మెంట్, కంటైనర్ ఇమేజ్, వనరులు, ఇన్‌గ్రెస్ ఉన్న పూర్తి Container Appలో విలీనం చేయండి. రెప్లికాలను స్కేల్ చేయడం వల్ల మోడల్ కోటా పెరగదు.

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

### ఖర్చు ఆప్టిమైజేషన్

ఖర్చు నియంత్రణలను అమలు చేయండి:

**ఉదాహరణ బడ్జెట్ వనరు:** ప్రస్తుత నెలలోని మొదటి రోజుగా `budgetStartDate` UTCలో నిర్వచించండి (ఉదాహరణకు `2026-11-01T00:00:00Z` ఈ సమీక్ష కోసం), మరియు సంప్రదింపు చిరునామాను మార్చండి. ప్రారంభ తేదీ సేవ ప్రస్తుత తేదీ పరిమితులకు అనుగుణంగా ఉండాలి. ఆలస్యంగా వచ్చే బిల్లింగ్ డేటాపై బడ్జెట్‌లు హెచ్చరిస్తాయి; ఖర్చును ఆపవు.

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

## పర్యవేక్షణ మరియు పరిశీలన సామర్థ్యం

### Application Insights అనుసంధానం

AI పనిభారాల కోసం పర్యవేక్షణను కాన్ఫిగర్ చేయండి:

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

ఈ వనరు భాగం ముందే `applicationInsightsName`, `location`మరియు ఇప్పటికే ఉన్న `logAnalyticsWorkspace`ఉన్నాయని భావిస్తుంది. ఇది పర్యవేక్షణను ఏర్పాటు చేస్తుంది; కానీ యాప్‌ను ఇన్‌స్ట్రుమెంట్ చేయదు లేదా కస్టమ్ మెట్రిక్‌లను సృష్టించదు.

### కస్టమ్ మెట్రిక్‌లు

AI-నిర్దిష్ట మెట్రిక్‌లను ట్రాక్ చేయండి:

మద్దతు ఉన్న [Azure Monitor OpenTelemetry పంపిణీని](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)పాత `applicationinsights` Python SDKకు బదులుగా ఉపయోగించండి. ఇన్‌స్టాల్ చేయండి `azure-monitor-opentelemetry`, కాన్ఫిగర్ చేయండి `APPLICATIONINSIGHTS_CONNECTION_STRING`, మరియు ప్రారంభంలో ఒక్కసారి ప్రారంభించండి:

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

ఇది అట్రిబ్యూట్‌లను వెలువరించడాన్ని చూపిస్తుంది; నిజమైన మోడల్-కాల్ ఇన్‌స్ట్రుమెంటేషన్‌ను కాదు. వ్యవధిని కొలవడానికి నిజమైన అభ్యర్థనను ఒక స్పాన్‌లో చుట్టండి; దీన్ని పరిశీలించండి `dependencies`/`traces` Application Insightsలో. సున్నితమైన డేటా ఉండే ప్రాంప్ట్‌లు, ప్రతిస్పందనలు, కీలు లేదా ముడి ఎక్సెప్షన్ సందేశాలను పంపవద్దు.

### హెల్త్ చెక్‌లు

AI సేవ ఆరోగ్య పర్యవేక్షణను అమలు చేయండి:

ఇన్‌స్టాల్ చేయండి `fastapi`, `uvicorn`, `httpx`, అలాగే `azure-identity`. ఎండ్‌పాయింట్‌ను సెట్ చేయండి/పైనున్న విస్తరణ వేరియబుల్స్‌ను ఉపయోగించి, కాలర్‌కు `Cognitive Services OpenAI User`అనుమతి ఇవ్వండి. ఈ **సిద్ధత ప్రోబ్** Entra IDతో Azure OpenAI v1 డేటా ప్లేన్‌ను ఉపయోగిస్తుంది; ఇది బిల్ అయ్యే మోడల్ కాల్ చేస్తుంది. దీన్ని `uvicorn health:app` తో నడపండి; ఇలా సేవ్ చేసిన తర్వాత `health.py`. ప్రత్యేకమైన తేలికపాటి లైవ్‌నెస్ చెక్‌ను ఉపయోగించండి, రేట్-లిమిట్ చేయండి/సిద్ధత ఫలితాలను క్యాష్ చేయండి; యాక్సెస్ నియంత్రణలు లేకుండా ఈ రూట్‌ను పబ్లిక్‌గా అందుబాటులో ఉంచవద్దు.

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

ఆశించిన ఫలితం: `GET /health/ai-models` తిరిగి ఇస్తుంది `200 {"status":"healthy"}` కాన్ఫిగర్ చేసిన చాట్ విస్తరణ ఉపయోగించగలిగినప్పుడు, లేదా `503` అప్‌స్ట్రీమ్ వివరాలను బహిర్గతం చేయకుండా. విస్తరణలను జాబితా చేయడం మేనేజ్‌మెంట్ ప్లేన్ ఆపరేషన్; ఇది సరైన డేటా ప్లేన్ హెల్త్ ప్రోబ్ కాదు.

## తదుపరి దశలు

1. **దీన్ని సమీక్షించండి [Microsoft Foundry అనుసంధాన మార్గదర్శిని](microsoft-foundry-integration.md)** సేవా అనుసంధాన నమూనాల కోసం
2. **పూర్తి చేయండి [AI Workshop Lab](ai-workshop-lab.md)** ప్రయోగాత్మక అనుభవం కోసం
3. **అమలు చేయండి [ప్రొడక్షన్ AI పద్ధతులను](../chapter-08-production/production-ai-practices.md)** ఎంటర్‌ప్రైజ్ విస్తరణల కోసం
4. **అన్వేషించండి [AI ట్రబుల్‌షూటింగ్ గైడ్‌ను](../chapter-07-troubleshooting/ai-troubleshooting.md)** సాధారణ సమస్యల కోసం

## వనరులు

- [Microsoft Foundry మోడళ్ల లభ్యత](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Azure Developer CLI డాక్యుమెంటేషన్](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Container Apps స్కేలింగ్](https://learn.microsoft.com/azure/container-apps/scale-app)
- [AI మోడల్ ఖర్చు ఆప్టిమైజేషన్](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**అధ్యాయ నావిగేషన్:**
- **📚 కోర్సు హోమ్**: [AZD For Beginners](../../README.md)
- **📖 ప్రస్తుత అధ్యాయం**: అధ్యాయం 2 - AI-First Development
- **⬅మునుపటి**: [AI ఏజెంట్లు](agents.md)
- **➡తదుపరి**: [AI Workshop Lab](ai-workshop-lab.md)
- **🚀 తదుపరి అధ్యాయం**: [అధ్యాయం 3: కాన్ఫిగరేషన్](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->