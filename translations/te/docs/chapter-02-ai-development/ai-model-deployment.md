# Azure Developer CLIతో AI మోడళ్లను అమలు చేయడం

**అధ్యాయ నావిగేషన్:**
- **📚 కోర్సు హోమ్**: [AZD For Beginners](../../README.md)
- **📖 ప్రస్తుత అధ్యాయం**: అధ్యాయం 2 - AI-ఫస్ట్ డెవలప్‌మెంట్
- **⬅️ మునుపటి**: [AI ఏజెంట్లు](agents.md)
- **➡️ తదుపరి**: [AI వర్క్‌షాప్ ల్యాబ్](ai-workshop-lab.md)
- **🚀 తదుపరి అధ్యాయం**: [అధ్యాయం 3: కాన్ఫిగరేషన్](../chapter-03-configuration/configuration.md)

ఈ గైడ్‌లో మోడల్ ఎంపిక నుంచి ప్రొడక్షన్ డిప్లాయ్‌మెంట్ విధానాల వరకు, AZD టెంప్లేట్‌లను ఉపయోగించి AI మోడళ్లను అమలు చేయడానికి సమగ్ర సూచనలు ఉన్నాయి.

> **విడుదల సమీక్ష (2026-11-04):** సంబంధిత CLI మార్పులను వీటితో సరిపోల్చి సమీక్షించారు `azd` `1.37.2`; మోడల్ లభ్యత, వెర్షన్‌లు, కోటా ప్రాంతం మరియు సబ్‌స్క్రిప్షన్‌పై ఆధారపడి ఉంటాయి. `azd deploy --timeout <seconds>` సర్వీస్ డిప్లాయ్‌మెంట్ వ్యవధిని నియంత్రిస్తుంది; ఏజెంట్ యాక్టివేషన్‌కు హామీ ఇవ్వదు. చూడండి [ప్రస్తుత విడుదల గమనికలు మరియు AI మైగ్రేషన్ మార్గదర్శకాలు](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

> **మోడల్ రిఫ్రెష్ (2026-12-10):** క్రింది ఉదాహరణల్లో కేటలాగ్ ద్వారా ధృవీకరించిన GA మోడళ్లను ఉపయోగించాం,
> ఇప్పుడు GPT-4.1 వెర్షన్‌లుగా లేబుల్ చేసిన వాటిని కాదు `Legacy`. లైఫ్‌సైకిల్‌ను తనిఖీ చేయండి **మరియు** SKU/కోటాను తనిఖీ చేయండి
> ప్రతి డిప్లాయ్‌మెంట్‌కు ముందు; లెగసీ, డిప్రికేటెడ్, రిటైర్డ్ వెర్షన్‌లను మినహాయించండి. పాస్‌వర్డ్ అవసరం లేని పూర్తి
> ప్రాజెక్ట్ మరియు ప్రస్తుత v1 క్లయింట్ కోసం, ఉపయోగించండి
> [లోకల్ చాట్ నమూనా](../../examples/azure-openai-chat/README.md).

## విషయ సూచిక

- [మోడల్ ఎంపిక వ్యూహం](#model-selection-strategy)
- [AI మోడళ్ల కోసం AZD కాన్ఫిగరేషన్](#azd-configuration-for-ai-models)
- [డిప్లాయ్‌మెంట్ విధానాలు](#deployment-patterns)
- [మోడల్ నిర్వహణ](#model-management)
- [ప్రొడక్షన్‌కు సంబంధించిన అంశాలు](#production-considerations)
- [పర్యవేక్షణ మరియు పరిశీలన సామర్థ్యం](#monitoring-and-observability)

## మోడల్ ఎంపిక వ్యూహం

### Microsoft Foundryలో Azure OpenAI మోడళ్లు

మీ వినియోగ సందర్భానికి సరైన మోడల్‌ను ఎంచుకోండి:

మోడల్ డిప్లాయ్‌మెంట్‌లను Bicepలో ప్రకటించండి (క్రింద)లో, యాదృచ్ఛికమైన `services.*.config.AZURE_OPENAI_MODELS` సెట్టింగ్‌లలో కాదు. అలాంటి సెట్టింగ్‌ను మోడల్ వనరుల జాబితాగా AZD అర్థం చేసుకోదు. సర్వీస్‌కి చెందిన `project` అప్లికేషన్ సోర్స్‌ను సూచిస్తుంది; దాని `infra/` డైరెక్టరీని కాదు.

ఉదాహరణల్లో ఉపయోగించినవి `gpt-5.4-mini` వెర్షన్ **`2026-03-17`**, `gpt-6.1-sol` వెర్షన్
**`2026-09-29`**, మరియు ఎంబెడ్డింగ్ వెర్షన్ **`1`**. ఆ సమీక్ష సమయంలో East US 2లో ఇవి ఇలా జాబితా చేయబడ్డాయి
`GenerallyAvailable` ప్రతి ఖచ్చితమైన మోడల్ వెర్షన్‌ను నిర్ధారించండి
మరియు మీ ప్రాంతంలోని డిప్లాయ్‌మెంట్ SKUను/ప్రొవిజనింగ్ చేయడానికి ముందు మీ ఖాతాలో తనిఖీ చేయండి.

### మోడల్ సామర్థ్య ప్రణాళిక

| మోడల్ రకం | వినియోగ సందర్భం | ఉదాహరణ టోకెన్ డిమాండ్ | ఖర్చుకు సంబంధించిన అంశాలు |
|------------|----------|---------------------|-------------------|
| gpt-5.4-mini | చాట్, ప్రశ్నోత్తరాలు | 10,000-50,000 TPM | మీ పనిభారానికి అయ్యే ఖర్చు మరియు నాణ్యతను బెంచ్‌మార్క్ చేయండి |
| gpt-6.1-sol | సంక్లిష్ట పనులు | 20,000-100,000 TPM | టోకెన్ ఖర్చుతో పోల్చి నాణ్యత పెరుగుదలను అంచనా వేయండి |
| text-embedding-3-large | శోధన, RAG | 30,000-120,000 TPM | క్వెరీ ట్రాఫిక్‌తో పాటు డేటా ఇన్‌జెషన్‌ను కూడా పరిగణనలోకి తీసుకోండి |
| Whisper | స్పీచ్-టు-టెక్స్ట్ | ఆడియో వ్యవధి మరియు అభ్యర్థన పరిమితుల ఆధారంగా ప్రణాళిక వేయండి | టెక్స్ట్ మోడల్ TPM సామర్థ్య సూత్రాన్ని ఉపయోగించవద్దు |

TPM అంటే నిమిషానికి టోకెన్‌లు. ARM `sku.capacity` ఉపయోగించేది **మోడల్/SKU-నిర్దిష్ట యూనిట్లు**,
ముడి TPM కాదు. ఆధునిక రీజనింగ్
మోడల్‌కు ఒక యూనిట్ అంటే ఎల్లప్పుడూ 1,000 TPM అని అనుకోకండి. TPM-ప్రతి-యూనిట్ మరియు RPM-ప్రతి-యూనిట్ విలువలను
[కోటా డాక్యుమెంటేషన్‌లో తనిఖీ చేయండి](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic).
ఈ పరిధులు ఉదాహరణాత్మక డిమాండ్‌ను సూచిస్తాయి; పరిమాణ నిర్ధారణకు సిఫార్సులు కావు.

## AI మోడళ్ల కోసం AZD కాన్ఫిగరేషన్

### Bicep టెంప్లేట్ కాన్ఫిగరేషన్

Bicep టెంప్లేట్‌ల ద్వారా మోడల్ డిప్లాయ్‌మెంట్‌లను సృష్టించండి:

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

ఇది రిసోర్స్ గ్రూప్ పరిధిలోని **డెవలప్‌మెంట్ ఇన్‌ఫ్రాస్ట్రక్చర్ ఉదాహరణ**, పూర్తి AZD అప్లికేషన్ టెంప్లేట్ కాదు. ఈ ఖాతా పబ్లిక్ నెట్‌వర్క్ యాక్సెస్‌ను అనుమతిస్తుంది; Entra ID/RBAC ప్రమాణీకరణను (`Cognitive Services OpenAI User` కాల్ చేసేవారి కోసం తప్పనిసరి చేస్తుంది). ప్రొడక్షన్‌లో అధ్యాయం 8లో వివరించిన ప్రైవేట్ ఎండ్‌పాయింట్, DNS, అప్లికేషన్ కనెక్టివిటీ అవసరం. AZDకు ప్రధాన టెంప్లేట్/పారామీటర్ మ్యాపింగ్ మరియు అప్లికేషన్ హోస్ట్ వనరులు కూడా అవసరం; పూర్తి డిప్లాయ్‌మెంట్ కోసం పనిచేసే నమూనాను ఉపయోగించండి.

### పర్యావరణ వేరియబుల్స్

మీ అప్లికేషన్ పర్యావరణాన్ని కాన్ఫిగర్ చేయండి:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-5.4-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

ఇవి అప్లికేషన్ నిర్వచించిన పేర్లు; మీ హోస్ట్ కాన్ఫిగరేషన్‌లో వీటిని అనుసంధానించండి. క్రింద ఉన్న హెల్త్ చెక్ ఉపయోగించే Azure OpenAI v1 ఎండ్‌పాయింట్‌కు తేదీతో కూడిన `api-version` క్వెరీ పరామీటర్ అవసరం లేదు; పాత `AzureOpenAI` క్లయింట్‌లకు ఇది అవసరం, కాబట్టి మీ అప్లికేషన్ ఉపయోగించే API తరానికి అనుగుణంగా వ్యవహరించండి.

## డిప్లాయ్‌మెంట్ విధానాలు

### విధానం 1: ఒకే ప్రాంతంలో డిప్లాయ్‌మెంట్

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

దీనికి అనుకూలం:
- డెవలప్‌మెంట్ మరియు పరీక్ష
- ఒకే మార్కెట్ కోసం రూపొందించిన అప్లికేషన్‌లు
- ఖర్చు తగ్గింపు

### విధానం 2: బహుళ ప్రాంతాల్లో డిప్లాయ్‌మెంట్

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

వదిలివేసిన ఖాతా ప్రాపర్టీలలో/SKU తప్పనిసరిగా ఇవ్వాలి; ఈ భాగాన్ని యథాతథంగా ఉపయోగించి డిప్లాయ్ చేయలేరు. ప్రతి ఖాతాలో మోడళ్లను డిప్లాయ్ చేసి, రూటింగ్‌ను అమలు చేయండి/ఫెయిల్‌ఓవర్ మరియు డేటా నివాస నియంత్రణలను విడిగా అమలు చేయండి.

దీనికి అనుకూలం:
- గ్లోబల్ అప్లికేషన్‌లు
- అధిక లభ్యత అవసరాలు
- లోడ్ పంపిణీ

### విధానం 3: హైబ్రిడ్ డిప్లాయ్‌మెంట్

Microsoft Foundry మోడళ్లను ఇతర AI సేవలతో కలపండి:

క్రింది భాగాల్లో పేర్లు మరియు `location` కంటైనర్ టెంప్లేట్ ద్వారా అందించబడతాయని భావించాం.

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

మీ అప్లికేషన్ కాన్ఫిగరేషన్ లేదా IaCలో మోడల్ వెర్షన్‌లను ట్రాక్ చేయండి. ఈ JSON ఒక **అప్లికేషన్ నిర్వచించిన ఉదాహరణ**, అంతర్నిర్మిత AZD మోడల్ స్కీమా కాదు; ఫాల్‌బ్యాక్‌ను స్పష్టంగా అమలు చేసి డిప్లాయ్ చేయాలి:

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

### మోడల్ అప్‌డేట్‌లు

ముందుగా చదవడానికి మాత్రమే ఉపయోగించే లభ్యత తనిఖీ కోసం AZD హుక్‌ను ఉపయోగించండి; ఆపై IaCను అప్‌డేట్ చేసి ప్రొవిజన్ చేయండి:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-5.4-mini' && lifecycleStatus=='GenerallyAvailable']"

```

రన్ చేయండి `azd up` **హుక్ వెలుపల** మారిన మోడల్ ఇన్‌ఫ్రాస్ట్రక్చర్‌ను వర్తింపజేసి కోడ్‌ను డిప్లాయ్ చేయడానికి. ఎప్పుడూ కాల్ చేయవద్దు `azd deploy` ఒక `predeploy` హుక్ నుంచి: అది అదే హుక్‌ను మళ్లీ ప్రేరేపిస్తుంది. `azd deploy --timeout 1800` అప్లికేషన్ డిప్లాయ్‌మెంట్ గడువును పొడిగిస్తుంది; Bicep వనరులను అప్‌డేట్ చేయదు.

### A/B పరీక్ష

క్రింది ఉదాహరణాత్మక వనరు డిప్లాయ్‌మెంట్ పేరు మరియు సామర్థ్యాన్ని ఎంచుకుంటుంది; ఇది సృష్టించేది **ఒక** డిప్లాయ్‌మెంట్ మాత్రమే; A/B పరీక్ష కాదు. నిజమైన ప్రయోగం కోసం, రెండు వేర్వేరు డిప్లాయ్‌మెంట్ వనరులను ప్రొవిజన్ చేసి, నియంత్రిత అభ్యర్థనల భాగాన్ని ఒక్కోదానికి పంపి, నాణ్యత, జాప్యం, ఖర్చును పోల్చండి. ఇది ఖాతా ఉదాహరణలోని `openAi` ను ఉపయోగిస్తుందని భావించాం:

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

## ప్రొడక్షన్‌కు సంబంధించిన అంశాలు

### సామర్థ్య ప్రణాళిక

వినియోగ విధానాల ఆధారంగా అవసరమైన సామర్థ్యాన్ని లెక్కించండి:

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

ఆశించిన అవుట్‌పుట్: `Required capacity: 9100 TPM`. ఎంచుకున్న మోడల్/SKUకి సంబంధించిన
డాక్యుమెంట్ చేసిన TPM-ప్రతి-యూనిట్ విలువతో భాగించి, పైకి పూర్ణాంకం చేయండి; అభ్యర్థించిన అవుట్‌పుట్ బడ్జెట్‌తో సహా RPM మరియు సర్వీస్ రేట్-లిమిట్ అంచనాను తనిఖీ చేయండి,
ఈ అంచనా వల్ల రేట్ పరిమితులు విధించబడవని హామీ లభించదు.

### ఆటో-స్కేలింగ్ కాన్ఫిగరేషన్

Container Apps కోసం ఆటో-స్కేలింగ్‌ను కాన్ఫిగర్ చేయండి:

**పాక్షిక వనరు:** సెట్టింగ్‌లను ఈ `template.scale` లొకేషన్, మేనేజ్‌డ్ ఎన్విరాన్‌మెంట్, కంటైనర్ ఇమేజ్, వనరులు, ఇన్‌గ్రెస్ ఉన్న పూర్తి Container Appలో విలీనం చేయండి. రెప్లికాలను స్కేల్ చేయడం వల్ల మోడల్ కోటా పెరగదు.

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

### ఖర్చు తగ్గింపు

ఖర్చు నియంత్రణలను అమలు చేయండి:

**ఉదాహరణాత్మక బడ్జెట్ వనరు:** నిర్వచించండి `budgetStartDate` UTCలో ప్రస్తుత నెల మొదటి రోజుగా (ఉదాహరణకు `2026-11-01T00:00:00Z` ఈ సమీక్ష కోసం), అలాగే సంప్రదింపు చిరునామాను మార్చండి. ప్రారంభ తేదీ సర్వీస్ ప్రస్తుత తేదీ పరిమితులకు అనుగుణంగా ఉండాలి. బిల్లింగ్ డేటా ఆలస్యంగా రావడం వల్ల బడ్జెట్ హెచ్చరికలు ఆలస్యమవవచ్చు; అవి ఖర్చును ఆపవు.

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

ఈ రిసోర్స్ భాగం `applicationInsightsName`, `location`మరియు ఇప్పటికే ఉన్న `logAnalyticsWorkspace`ఉన్నాయని భావిస్తుంది. ఇది పర్యవేక్షణను ఏర్పాటు చేస్తుంది; కానీ యాప్‌కు ఇన్‌స్ట్రుమెంటేషన్ చేయదు లేదా అనుకూల మెట్రిక్‌లను సృష్టించదు.

### అనుకూల మెట్రిక్‌లు

AI-నిర్దిష్ట మెట్రిక్‌లను ట్రాక్ చేయండి:

మద్దతు ఉన్న [Azure Monitor OpenTelemetry పంపిణీని](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)పాత `applicationinsights` Python SDKకు బదులుగా ఉపయోగించండి. ఇన్‌స్టాల్ చేయండి `azure-monitor-opentelemetry`, కాన్ఫిగర్ చేయండి `APPLICATIONINSIGHTS_CONNECTION_STRING`, స్టార్టప్ సమయంలో ఒక్కసారి ప్రారంభించండి:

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

ఇది అట్రిబ్యూట్‌లను పంపడాన్ని చూపిస్తుంది; నిజమైన మోడల్ కాల్ ఇన్‌స్ట్రుమెంటేషన్‌ను కాదు. వ్యవధిని కొలవడానికి నిజమైన అభ్యర్థనను స్పాన్‌లో చేర్చండి; Application Insightsలో `dependencies`/`traces` ను పరిశీలించండి. సున్నితమైన డేటా ఉన్న ప్రాంప్ట్‌లు, ప్రతిస్పందనలు, కీలు లేదా ముడి ఎక్సెప్షన్ సందేశాలను పంపవద్దు.

### హెల్త్ చెక్‌లు

AI సేవ ఆరోగ్య పర్యవేక్షణను అమలు చేయండి:

ఇన్‌స్టాల్ చేయండి `fastapi`, `uvicorn`, `httpx`, మరియు `azure-identity`. ఎండ్‌పాయింట్‌ను సెట్ చేయండి/పైన పేర్కొన్న డిప్లాయ్‌మెంట్ వేరియబుల్స్‌ను ఉపయోగించి, కాల్ చేసేవారికి `Cognitive Services OpenAI User`ను మంజూరు చేయండి. ఈ **సిద్ధత ప్రోబ్** Entra IDతో Azure OpenAI v1 డేటా ప్లేన్‌ను ఉపయోగిస్తుంది; దీనివల్ల బిల్ చేయదగిన మోడల్ కాల్ జరుగుతుంది. ఇలా రన్ చేయండి `uvicorn health:app` దీనిని `health.py`గా సేవ్ చేసిన తర్వాత. లైవ్‌నెస్ కోసం ప్రత్యేకమైన తేలికపాటి తనిఖీని ఉపయోగించండి, రేట్-లిమిట్ చేయండి/సిద్ధత ఫలితాలను క్యాష్ చేయండి; యాక్సెస్ నియంత్రణలు లేకుండా ఈ రూట్‌ను పబ్లిక్‌గా అందుబాటులో ఉంచవద్దు.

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

ఆశించిన ఫలితం: `GET /health/ai-models` తిరిగి ఇస్తుంది `200 {"status":"healthy"}` కాన్ఫిగర్ చేసిన చాట్ డిప్లాయ్‌మెంట్ ఉపయోగించగలిగినప్పుడు, లేదా `503` అప్‌స్ట్రీమ్ వివరాలను వెల్లడించకుండా. డిప్లాయ్‌మెంట్‌ల జాబితాను పొందడం మేనేజ్‌మెంట్-ప్లేన్ ఆపరేషన్; ఇది సరైన డేటా-ప్లేన్ హెల్త్ ప్రోబ్ కాదు.

## తదుపరి దశలు

1. **చూడండి [Microsoft Foundry ఇంటిగ్రేషన్ గైడ్](microsoft-foundry-integration.md)** సర్వీస్ ఇంటిగ్రేషన్ విధానాల కోసం
2. **పూర్తి చేయండి [AI వర్క్‌షాప్ ల్యాబ్](ai-workshop-lab.md)** ప్రత్యక్ష అనుభవం కోసం
3. **అమలు చేయండి [ప్రొడక్షన్ AI పద్ధతులను](../chapter-08-production/production-ai-practices.md)** ఎంటర్‌ప్రైజ్ డిప్లాయ్‌మెంట్‌ల కోసం
4. **అన్వేషించండి [AI ట్రబుల్‌షూటింగ్ గైడ్‌ను](../chapter-07-troubleshooting/ai-troubleshooting.md)** సాధారణ సమస్యల కోసం

## వనరులు

- [Microsoft Foundry మోడళ్ల లభ్యత](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Azure Developer CLI డాక్యుమెంటేషన్](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Container Apps స్కేలింగ్](https://learn.microsoft.com/azure/container-apps/scale-app)
- [AI మోడల్ ఖర్చు తగ్గింపు](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**అధ్యాయ నావిగేషన్:**
- **📚 కోర్సు హోమ్**: [AZD For Beginners](../../README.md)
- **📖 ప్రస్తుత అధ్యాయం**: అధ్యాయం 2 - AI-ఫస్ట్ డెవలప్‌మెంట్
- **⬅️ మునుపటి**: [AI ఏజెంట్లు](agents.md)
- **➡️ తదుపరి**: [AI వర్క్‌షాప్ ల్యాబ్](ai-workshop-lab.md)
- **🚀 తదుపరి అధ్యాయం**: [అధ్యాయం 3: కాన్ఫిగరేషన్](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->