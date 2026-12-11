# Azure Developer CLI மூலம் AI மாதிரிகளைப் பயன்படுத்துதல்

**அத்தியாய வழிசெலுத்தல்:**
- **📚 பாடநெறி முகப்பு**: [தொடக்கநிலையாளர்களுக்கான AZD](../../README.md)
- **📖 தற்போதைய அத்தியாயம்**: அத்தியாயம் 2 - AI-முதன்மை மேம்பாடு
- **⬅️ முந்தையது**: [AI முகவர்கள்](agents.md)
- **➡️ அடுத்தது**: [AI பயிலரங்க ஆய்வகம்](ai-workshop-lab.md)
- **🚀 அடுத்த அத்தியாயம்**: [அத்தியாயம் 3: உள்ளமைவு](../chapter-03-configuration/configuration.md)

மாதிரித் தேர்வு முதல் உற்பத்திப் பயன்பாட்டு வடிவங்கள் வரை அனைத்தையும் உள்ளடக்கி, AZD டெம்ப்ளேட்களைப் பயன்படுத்தி AI மாதிரிகளைப் பயன்படுத்துவதற்கான விரிவான வழிமுறைகளை இந்த வழிகாட்டி வழங்குகிறது.

> **வெளியீட்டு மதிப்பாய்வு (2026-11-04):** தொடர்புடைய CLI மாற்றங்கள் இதனுடன் ஒப்பிட்டு மதிப்பாய்வு செய்யப்பட்டன `azd` `1.37.2`; மாதிரிகளின் கிடைப்புத்தன்மை, பதிப்புகள் மற்றும் ஒதுக்கீடு ஆகியவை பகுதி மற்றும் சந்தாவைப் பொறுத்து மாறுபடும். `azd deploy --timeout <seconds>` முகவர் செயல்படுத்தப்படுவதை உறுதிசெய்யாது; சேவைப் பயன்பாட்டுக் காலத்தையே கட்டுப்படுத்துகிறது. பார்க்கவும் [தற்போதைய வெளியீட்டுக் குறிப்புகள் மற்றும் AI இடம்பெயர்வு வழிகாட்டுதல்](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

## உள்ளடக்க அட்டவணை

- [மாதிரித் தேர்வு உத்தி](#model-selection-strategy)
- [AI மாதிரிகளுக்கான AZD உள்ளமைவு](#azd-configuration-for-ai-models)
- [பயன்பாட்டு வடிவங்கள்](#deployment-patterns)
- [மாதிரி மேலாண்மை](#model-management)
- [உற்பத்திச் சூழல் பரிசீலனைகள்](#production-considerations)
- [கண்காணிப்பும் அவதானிப்புத்திறனும்](#monitoring-and-observability)

## மாதிரித் தேர்வு உத்தி

### Microsoft Foundry-இல் Azure OpenAI மாதிரிகள்

உங்கள் பயன்பாட்டுக்கு ஏற்ற மாதிரியைத் தேர்ந்தெடுக்கவும்:

Bicep-இல் மாதிரிப் பயன்பாடுகளை அறிவிக்கவும் (கீழே)என; தன்னிச்சையான `services.*.config.AZURE_OPENAI_MODELS` அமைப்புகளில் அல்ல. அத்தகைய அமைப்பை மாதிரி வளங்களின் பட்டியலாக AZD பொருள் கொள்ளாது. ஒரு சேவையின் `project` பயன்பாட்டு மூலக் குறியீட்டைச் சுட்டுகிறது; அதன் `infra/` கோப்பகத்தை அல்ல.

எடுத்துக்காட்டுகள் வெளியிடப்பட்ட `gpt-4.1-mini` பதிப்பையும் **`2025-04-14`** உட்பொதிப்புப் பதிப்பையும் பயன்படுத்துகின்றன **`1`**. வழங்குவதற்கு முன், மாதிரிப் பதிப்பும் பயன்பாட்டு SKU-வும் நீங்கள் இலக்காகக் கொண்ட பகுதியில் ஆதரிக்கப்படுகின்றனவா என்பதை உறுதிப்படுத்தவும்/கணக்கில்.

### மாதிரித் திறன் திட்டமிடல்

| மாதிரி வகை | பயன்பாடு | எடுத்துக்காட்டான டோக்கன் தேவை | செலவுக் கருத்துகள் |
|------------|----------|---------------------|-------------------|
| gpt-4.1-mini | அரட்டை, கேள்வி-பதில் | 10,000-50,000 TPM | உங்கள் பணிச்சுமைக்கான செலவையும் தரத்தையும் அளவுகோலிட்டு மதிப்பிடவும் |
| gpt-4.1 | சிக்கலான பணிகள் | 20,000-100,000 TPM | டோக்கன் செலவுடன் தர மேம்பாட்டையும் ஒப்பிட்டு மதிப்பிடவும் |
| text-embedding-3-large | தேடல், RAG | 30,000-120,000 TPM | தரவு உட்செலுத்தலையும் வினவல் போக்குவரத்தையும் கணக்கில் கொள்ளவும் |
| Whisper | பேச்சை உரையாக மாற்றுதல் | ஒலிக் கால அளவு மற்றும் கோரிக்கை வரம்புகளின் அடிப்படையில் திட்டமிடவும் | உரை மாதிரிக்கான TPM திறன் சூத்திரத்தைப் பயன்படுத்த வேண்டாம் |

TPM என்பது நிமிடத்திற்கு டோக்கன்கள் என்பதைக் குறிக்கும். இந்த Standard உரைப் பயன்பாடுகளுக்கு, ARM `sku.capacity` அளவிடப்படுவது **1,000 TPM அலகுகளில்**, தனிப்பட்ட TPM திறனாக அல்ல (திறன் `10` என்பது 10,000 TPM எனப் பொருள்). RPM-க்கும் TPM-க்கும் இடையிலான விகிதங்கள் மாதிரி/பயன்பாட்டு வகையைப் பொறுத்து மாறுபடும்; இரு வரம்புகளையும் சரிபார்க்கவும் [ஒதுக்கீட்டு ஆவணத்தில்](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic). இவை எடுத்துக்காட்டு வரம்புகளே அன்றி, திறன் அளவிடுவதற்கான பரிந்துரைகள் அல்ல.

## AI மாதிரிகளுக்கான AZD உள்ளமைவு

### Bicep டெம்ப்ளேட் உள்ளமைவு

Bicep டெம்ப்ளேட்கள் மூலம் மாதிரிப் பயன்பாடுகளை உருவாக்கவும்:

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

இது வளக் குழு வரம்பில் உள்ள **மேம்பாட்டு உள்கட்டமைப்பு எடுத்துக்காட்டு**, முழுமையான AZD பயன்பாட்டு டெம்ப்ளேட் அல்ல. கணக்கு பொது நெட்வொர்க் அணுகலை அனுமதிக்கிறது; மேலும் அழைப்பாளர்களுக்கு Entra ID/RBAC அங்கீகாரம் (`Cognitive Services OpenAI User` தேவைப்படுகிறது). உற்பத்திச் சூழலுக்கு அத்தியாயம் 8-இல் விவரிக்கப்பட்டுள்ள தனிப்பட்ட முனைப்புள்ளி, DNS மற்றும் பயன்பாட்டு இணைப்பு தேவை. முழுமையான பயன்பாட்டிற்கு AZD-இல் முதன்மை டெம்ப்ளேட்/அளவுரு இணைப்பும் பயன்பாட்டு ஹோஸ்ட் வளங்களும் தேவை; முழுமையான பயன்பாட்டிற்கு செயல்படும் மாதிரி ஒன்றைப் பயன்படுத்தவும்.

### சுற்றுச்சூழல் மாறிகள்

உங்கள் பயன்பாட்டுச் சூழலை உள்ளமைக்கவும்:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-4.1-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

இவை பயன்பாட்டில் வரையறுக்கப்பட்ட பெயர்கள்; அவற்றை உங்கள் ஹோஸ்ட் உள்ளமைப்புடன் இணைக்கவும். கீழே உள்ள ஆரோக்கியச் சரிபார்ப்பில் பயன்படுத்தப்படும் Azure OpenAI v1 முனைப்புள்ளிக்கு தேதியிட்ட `api-version` வினவல் அளவுரு தேவையில்லை; பழைய `AzureOpenAI` கிளையன்ட்களுக்கு அது தேவைப்படும். எனவே, உங்கள் பயன்பாடு பயன்படுத்தும் API தலைமுறைக்கு ஏற்ப செயல்படவும்.

## பயன்பாட்டு வடிவங்கள்

### வடிவம் 1: ஒற்றைப் பகுதி பயன்பாடு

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

இதற்கு ஏற்றது:
- மேம்பாடும் சோதனையும்
- ஒற்றைச் சந்தைக்கான பயன்பாடுகள்
- செலவைக் குறைத்தல்

### வடிவம் 2: பல்பகுதி பயன்பாடு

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

விடுபட்ட கணக்குப் பண்புகளின்/SKU வழங்கப்பட வேண்டும்; இவ்வாறு எழுதப்பட்டுள்ள இந்தத் துணுக்கைப் பயன்படுத்திப் பயன்படுத்த முடியாது. ஒவ்வொரு கணக்கிலும் மாதிரிகளைப் பயன்படுத்தி, வழிமாற்றத்தைச் செயல்படுத்தவும்/மாற்றுத் தோல்வி கையாளுதலையும் தரவு இருப்பிடக் கட்டுப்பாடுகளையும் தனித்தனியாக அமைக்கவும்.

இதற்கு ஏற்றது:
- உலகளாவிய பயன்பாடுகள்
- உயர் கிடைப்புத்தன்மைத் தேவைகள்
- சுமைப் பகிர்வு

### வடிவம் 3: கலப்புப் பயன்பாடு

Microsoft Foundry மாதிரிகளைப் பிற AI சேவைகளுடன் இணைக்கவும்:

பின்வரும் துணுக்குகள், பெயர்களும் `location` அவற்றை உள்ளடக்கிய டெம்ப்ளேட்டால் வழங்கப்படும் எனக் கருதுகின்றன.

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

## மாதிரி மேலாண்மை

### பதிப்புக் கட்டுப்பாடு

உங்கள் பயன்பாட்டு உள்ளமைவு அல்லது IaC-இல் மாதிரிப் பதிப்புகளைக் கண்காணிக்கவும். இந்த JSON என்பது **பயன்பாட்டில் வரையறுக்கப்பட்ட எடுத்துக்காட்டு**, உள்ளமைக்கப்பட்ட AZD மாதிரித் திட்டவடிவம் அல்ல; மாற்று வழியைத் தெளிவாகச் செயல்படுத்திப் பயன்படுத்த வேண்டும்:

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

### மாதிரி புதுப்பிப்புகள்

முதலில் படிக்க மட்டுமேயான கிடைப்புத்தன்மைச் சரிபார்ப்புக்கு AZD ஹூக்கைப் பயன்படுத்தி, பின்னர் IaC-ஐப் புதுப்பித்து வளங்களை வழங்கவும்:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-4.1-mini']"

```

இயக்கவும் `azd up` **வெளியே** மாற்றப்பட்ட மாதிரி உள்கட்டமைப்பைப் பயன்படுத்தவும் குறியீட்டைப் பயன்படுத்தவும் ஹூக்கை இயக்கவும். ஒருபோதும் அழைக்க வேண்டாம் `azd deploy` ஒரு `predeploy` ஹூக்கிலிருந்து: அது அதே ஹூக்கை மீண்டும் இயக்கும். `azd deploy --timeout 1800` பயன்பாட்டுப் பரவல் நேரக்கெடுவை நீட்டிக்கிறது; Bicep வளங்களைப் புதுப்பிப்பதில்லை.

### A/B சோதனை

கீழுள்ள எடுத்துக்காட்டு வளம், பயன்பாட்டுப் பெயரையும் திறனையும் தேர்ந்தெடுக்கிறது; அது உருவாக்குவது **ஒரு** பயன்பாடு மட்டுமே; A/B சோதனை அல்ல. உண்மையான பரிசோதனைக்கு, தனித்தனி இரண்டு பயன்பாட்டு வளங்களை உருவாக்கி, கோரிக்கைகளில் கட்டுப்படுத்தப்பட்ட பகுதியை ஒவ்வொன்றுக்கும் வழிமாற்றி, தரம், தாமதம் மற்றும் செலவை ஒப்பிடவும். இது கணக்கு எடுத்துக்காட்டிலிருந்து `openAi` வருவதாகக் கருதுகிறது:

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

## உற்பத்திச் சூழல் பரிசீலனைகள்

### திறன் திட்டமிடல்

பயன்பாட்டு முறைகளின் அடிப்படையில் தேவையான திறனைக் கணக்கிடவும்:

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

எதிர்பார்க்கப்படும் வெளியீடு: `Required capacity: 9100 TPM`. 1,000 TPM திறன் அலகுகளைப் பயன்படுத்தினால், குறைந்தது `10`வருமாறு மேல்நோக்கி முழுமையாக்கி, பின்னர் மாதிரிக்குரிய RPM மற்றும் சேவை விகித வரம்பு மதிப்பீட்டைச் சரிபார்க்கவும் (கோரப்பட்ட வெளியீட்டு வரம்பையும் சேர்த்து). இந்த டோக்கன் தேவை மதிப்பீடு, கட்டுப்படுத்தப்படமாட்டீர்கள் என்பதற்கான உத்தரவாதம் அல்ல.

### தானியங்கு அளவாக்க உள்ளமைவு

Container Apps-க்கான தானியங்கு அளவாக்கத்தை உள்ளமைக்கவும்:

**முழுமையற்ற வள:** அமைப்புகளை முழுமையான Container App-இல் இணைக்கவும் `template.scale` ; அதில் இருப்பிடம், நிர்வகிக்கப்படும் சூழல், கன்டெய்னர் படம், வளங்கள் மற்றும் உள்வரும் போக்குவரத்து ஆகியவை இருக்க வேண்டும். பிரதிகளின் எண்ணிக்கையை அளவாக்குவது மாதிரி ஒதுக்கீட்டை அதிகரிக்காது.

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

### செலவு மேம்படுத்தல்

செலவுக் கட்டுப்பாடுகளைச் செயல்படுத்தவும்:

**எடுத்துக்காட்டான பட்ஜெட் வளம்:** வரையறுக்கவும் `budgetStartDate` தற்போதைய மாதத்தின் முதல் நாளாக UTC நேரத்தில் (எடுத்துக்காட்டாக `2026-11-01T00:00:00Z` இந்த மதிப்பாய்வுக்காக), மேலும் தொடர்பு முகவரியை மாற்றவும். தொடக்கத் தேதி, சேவையின் தற்போதைய தேதி கட்டுப்பாடுகளைப் பூர்த்திசெய்ய வேண்டும். தாமதமாக வரும் கட்டணத் தரவின் அடிப்படையில் பட்ஜெட்டுகள் எச்சரிக்கை விடுக்கும்; அவை செலவினத்தை நிறுத்துவதில்லை.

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

## கண்காணிப்பும் அவதானிப்புத்திறனும்

### Application Insights ஒருங்கிணைப்பு

AI பணிச்சுமைகளுக்கான கண்காணிப்பை உள்ளமைக்கவும்:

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

இந்த வளத் துணுக்கு, `applicationInsightsName`, `location`மற்றும் ஏற்கெனவே உள்ள `logAnalyticsWorkspace`ஆகியவற்றை முன்கூட்டியே வைத்திருப்பதாகக் கருதுகிறது. இது கண்காணிப்பு வளங்களை உருவாக்கும்; ஆனால் பயன்பாட்டை கருவியமைப்பதோ தனிப்பயன் அளவீடுகளை உருவாக்குவதோ இல்லை.

### தனிப்பயன் அளவீடுகள்

AI-க்குரிய அளவீடுகளைக் கண்காணிக்கவும்:

ஆதரிக்கப்படும் [Azure Monitor OpenTelemetry விநியோகத் தொகுப்பைப்](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)பயன்படுத்தவும்; பழைய `applicationinsights` Python SDK-ஐ அல்ல. நிறுவவும் `azure-monitor-opentelemetry`, உள்ளமைக்கவும் `APPLICATIONINSIGHTS_CONNECTION_STRING`, தொடக்கத்தில் ஒருமுறை துவக்கவும்:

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

இது பண்புகளை வெளியிடுவதைக் காட்டுகிறது; உண்மையான மாதிரி அழைப்புக் கருவியமைப்பைக் காட்டவில்லை. கால அளவை அளவிட, உண்மையான கோரிக்கையை ஒரு span-இல் சுற்றி அமைக்கவும்; Application Insights-இல் `dependencies`/`traces` ஆய்வு செய்யவும். முக்கியத் தரவுகளைக் கொண்டுள்ள அறிவுறுத்தல்கள், பதில்கள், விசைகள் அல்லது மூல விதிவிலக்குச் செய்திகளை அனுப்ப வேண்டாம்.

### ஆரோக்கியச் சரிபார்ப்புகள்

AI சேவை ஆரோக்கியத்தைக் கண்காணிக்கவும்:

நிறுவவும் `fastapi`, `uvicorn`, `httpx`, மேலும் `azure-identity`. மேலே உள்ள பயன்பாட்டு மாறிகளுக்கு முனைப்புள்ளியை அமைத்து/அழைப்பாளருக்கு வழங்கவும் `Cognitive Services OpenAI User`. இந்த **தயார்நிலை ஆய்வு** Entra ID-யுடன் Azure OpenAI v1 தரவுத் தளத்தைப் பயன்படுத்துகிறது; இதனால் கட்டணம் விதிக்கப்படும் மாதிரி அழைப்பு நிகழும். இதை இயக்கவும் `uvicorn health:app` இவ்வாறு சேமித்த பிறகு `health.py`. தனியான எளிய உயிர்நிலைச் சரிபார்ப்பைப் பயன்படுத்தவும்; விகித வரம்பிடவும்/தயார்நிலை முடிவுகளைத் தற்காலிகமாகச் சேமிக்கவும்; அணுகல் கட்டுப்பாடுகள் இல்லாமல் இந்த வழியைப் பொதுவில் வெளிப்படுத்த வேண்டாம்.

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

எதிர்பார்க்கப்படுவது: `GET /health/ai-models` திருப்பி வழங்கும் `200 {"status":"healthy"}` உள்ளமைக்கப்பட்ட அரட்டை பயன்பாடு செயல்படத் தயாராக இருக்கும்போது; இல்லையெனில் `503` மேல்நிலை விவரங்களை வெளிப்படுத்தாமல் திருப்பி வழங்கும். பயன்பாடுகளின் பட்டியலைப் பெறுவது மேலாண்மைத் தளச் செயல்பாடு; அது சரியான தரவுத் தள ஆரோக்கிய ஆய்வு அல்ல.

## அடுத்த படிகள்

1. **இதனைப் பார்வையிடவும் [Microsoft Foundry ஒருங்கிணைப்பு வழிகாட்டி](microsoft-foundry-integration.md)** சேவை ஒருங்கிணைப்பு வடிவங்களை அறிய
2. **இதனை நிறைவு செய்யவும் [AI பயிலரங்க ஆய்வகம்](ai-workshop-lab.md)** நடைமுறை அனுபவம் பெற
3. **செயல்படுத்தவும் [உற்பத்திச் சூழல் AI நடைமுறைகள்](../chapter-08-production/production-ai-practices.md)** நிறுவனப் பயன்பாடுகளுக்காக
4. **இதனை ஆராயவும் [AI சிக்கல்தீர்வு வழிகாட்டி](../chapter-07-troubleshooting/ai-troubleshooting.md)** பொதுவான சிக்கல்களைப் புரிந்துகொள்ள

## வளங்கள்

- [Microsoft Foundry மாதிரிகளின் கிடைப்புத்தன்மை](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Azure Developer CLI ஆவணங்கள்](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Container Apps அளவாக்கம்](https://learn.microsoft.com/azure/container-apps/scale-app)
- [AI மாதிரி செலவு மேம்படுத்தல்](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**அத்தியாய வழிசெலுத்தல்:**
- **📚 பாடநெறி முகப்பு**: [தொடக்கநிலையாளர்களுக்கான AZD](../../README.md)
- **📖 தற்போதைய அத்தியாயம்**: அத்தியாயம் 2 - AI-முதன்மை மேம்பாடு
- **⬅️ முந்தையது**: [AI முகவர்கள்](agents.md)
- **➡️ அடுத்தது**: [AI பயிலரங்க ஆய்வகம்](ai-workshop-lab.md)
- **🚀 அடுத்த அத்தியாயம்**: [அத்தியாயம் 3: உள்ளமைவு](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->