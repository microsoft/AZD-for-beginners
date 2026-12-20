# Azure Developer CLI மூலம் AI மாதிரிகளைப் பயன்படுத்துதல்

**அத்தியாய வழிசெலுத்தல்:**
- **📚 பாடநெறி முகப்பு**: [தொடக்கநிலையாளர்களுக்கான AZD](../../README.md)
- **📖 தற்போதைய அத்தியாயம்**: அத்தியாயம் 2 - AI-முதன்மை மேம்பாடு
- **⬅️ முந்தையது**: [AI முகவர்கள்](agents.md)
- **➡️ அடுத்தது**: [AI பயிற்சிப் பட்டறை ஆய்வகம்](ai-workshop-lab.md)
- **🚀 அடுத்த அத்தியாயம்**: [அத்தியாயம் 3: உள்ளமைவு](../chapter-03-configuration/configuration.md)

மாதிரித் தேர்விலிருந்து உற்பத்திப் பயன்பாட்டு முறைகள் வரை அனைத்தையும் உள்ளடக்கி, AZD வார்ப்புருக்களைப் பயன்படுத்தி AI மாதிரிகளைப் பயன்படுத்துவதற்கான விரிவான வழிமுறைகளை இந்த வழிகாட்டி வழங்குகிறது.

> **வெளியீட்டுச் சரிபார்ப்பு (2026-11-04):** தொடர்புடைய CLI மாற்றங்கள் இவற்றுடன் ஒப்பிட்டு மதிப்பாய்வு செய்யப்பட்டன `azd` `1.37.2`; மாதிரிகளின் கிடைப்புத் தன்மை, பதிப்புகள், ஒதுக்கீடு ஆகியவை தொடர்ந்து பிராந்தியம் மற்றும் சந்தாவைப் பொறுத்தே அமையும். `azd deploy --timeout <seconds>` சேவைப் பயன்பாட்டுக் காலத்தை நிர்ணயிக்கிறது; முகவர் செயல்படுத்தப்படும் என்பதற்கான உத்தரவாதமல்ல. பார்க்கவும் [தற்போதைய வெளியீட்டுக் குறிப்புகள் மற்றும் AI இடப்பெயர்வு வழிகாட்டுதல்](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

> **மாதிரி புதுப்பிப்பு (2026-12-10):** கீழுள்ள எடுத்துக்காட்டுகள் பட்டியலால் சரிபார்க்கப்பட்ட GA மாதிரிகளைப் பயன்படுத்துகின்றன,
> இப்போது GPT-4.1 பதிப்புகள் எனக் குறிக்கப்பட்டுள்ளவை அல்ல `Legacy`. வாழ்க்கைச் சுழற்சி நிலை **மற்றும்** SKU/ஒதுக்கீட்டைச் சரிபார்க்கவும்;
> ஒவ்வொரு பயன்பாட்டுக்கும் முன்; பழைய, நீக்கப்பட்டு வரும் மற்றும் ஓய்வுபெற்ற பதிப்புகளைத் தவிர்க்கவும். முழுமையான
> கடவுச்சொல் தேவையற்ற திட்டத்திற்கும் தற்போதைய v1 கிளையண்டிற்கும், இதைப் பயன்படுத்தவும்
> [உள்ளக அரட்டை மாதிரி](../../examples/azure-openai-chat/README.md).

## உள்ளடக்க அட்டவணை

- [மாதிரித் தேர்வு உத்தி](#model-selection-strategy)
- [AI மாதிரிகளுக்கான AZD உள்ளமைவு](#azd-configuration-for-ai-models)
- [பயன்பாட்டு முறைகள்](#deployment-patterns)
- [மாதிரி மேலாண்மை](#model-management)
- [உற்பத்திப் பயன்பாட்டுக்கான பரிசீலனைகள்](#production-considerations)
- [கண்காணிப்பும் பார்வைத்தன்மையும்](#monitoring-and-observability)

## மாதிரித் தேர்வு உத்தி

### Microsoft Foundry-இல் Azure OpenAI மாதிரிகள்

உங்கள் பயன்பாட்டிற்கு ஏற்ற மாதிரியைத் தேர்ந்தெடுக்கவும்:

Bicep-இல் மாதிரிப் பயன்பாடுகளை அறிவிக்கவும் (கீழே), தன்னிச்சையான `services.*.config.AZURE_OPENAI_MODELS` அமைப்புகளில் அல்ல. அத்தகைய அமைப்பை மாதிரி வளங்களின் பட்டியலாக AZD பொருள் கொள்ளாது. ஒரு சேவையின் `project` பயன்பாட்டு மூலத்தைக் குறிக்கிறது; அதன் `infra/` அடைவை அல்ல.

எடுத்துக்காட்டுகள் `gpt-5.4-mini` பதிப்பைப் **`2026-03-17`**, `gpt-6.1-sol` பதிப்பு
**`2026-09-29`**, மற்றும் உட்பொதிவுப் பதிப்பு **`1`**. அவை மதிப்பாய்வு செய்யப்பட்ட நேரத்தில் கிழக்கு அமெரிக்கா 2-இல்
`GenerallyAvailable` எனப் பட்டியலிடப்பட்டிருந்தன. ஒவ்வொரு சரியான மாதிரிப் பதிப்பையும் உறுதிப்படுத்தவும்
மேலும் உங்கள் பிராந்தியத்தில் உள்ள பயன்பாட்டு SKU-வையும்/வழங்குவதற்கு முன் கணக்கையும் சரிபார்க்கவும்.

### மாதிரித் திறன் திட்டமிடல்

| மாதிரி வகை | பயன்பாடு | எடுத்துக்காட்டான டோக்கன் தேவை | செலவுக் கருத்துகள் |
|------------|----------|---------------------|-------------------|
| gpt-5.4-mini | அரட்டை, கேள்வி-பதில் | 10,000-50,000 TPM | உங்கள் பணிச்சுமைக்கான செலவையும் தரத்தையும் அளவுகோல் சோதனை செய்யவும் |
| gpt-6.1-sol | சிக்கலான பணிகள் | 20,000-100,000 TPM | டோக்கன் செலவுடன் ஒப்பிட்டு தர மேம்பாட்டை மதிப்பிடவும் |
| text-embedding-3-large | தேடல், RAG | 30,000-120,000 TPM | வினவல் போக்குவரத்துடன் உள்ளீட்டுத் தரவு போக்குவரத்தையும் கணக்கில் கொள்ளவும் |
| Whisper | பேச்சிலிருந்து உரைக்கு | ஒலிக் கால அளவு மற்றும் கோரிக்கை வரம்புகளின் அடிப்படையில் திட்டமிடவும் | உரை மாதிரிகளுக்கான TPM திறன் சூத்திரத்தைப் பயன்படுத்த வேண்டாம் |

TPM என்பது நிமிடத்திற்கான டோக்கன்களைக் குறிக்கிறது. ARM `sku.capacity` பயன்படுத்துவது **மாதிரி/SKU-வுக்கே உரிய அலகுகள்**,
மூல TPM அல்ல. நவீன பகுத்தறிவு
மாதிரிக்கு ஒரு அலகு எப்போதும் 1,000 TPM எனக் கருத வேண்டாம். ஒதுக்கீட்டு ஆவணத்தில் உள்ள
[ஒதுக்கீட்டு ஆவணங்கள்](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic).
இந்த வரம்புகள் எடுத்துக்காட்டான தேவைகள் மட்டுமே; திறன் அளவுக்கான பரிந்துரைகள் அல்ல.

## AI மாதிரிகளுக்கான AZD உள்ளமைவு

### Bicep வார்ப்புரு உள்ளமைவு

Bicep வார்ப்புருக்கள் மூலம் மாதிரிப் பயன்பாடுகளை உருவாக்கவும்:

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

இது வளக் குழு வரம்பிற்குட்பட்ட **மேம்பாட்டு உள்கட்டமைப்பு எடுத்துக்காட்டு**, முழுமையான AZD பயன்பாட்டு வார்ப்புரு அல்ல. கணக்கு பொது பிணைய அணுகலை அனுமதிக்கிறது; அழைப்பாளர்களுக்கு Entra ID/RBAC அங்கீகாரம் (`Cognitive Services OpenAI User` தேவைப்படுகிறது). உற்பத்திப் பயன்பாட்டிற்கு அத்தியாயம் 8-இல் விவரிக்கப்பட்டுள்ள தனிப்பட்ட முடிப்புள்ளி, DNS மற்றும் பயன்பாட்டு இணைப்பு தேவை. AZD-க்கு முதன்மை வார்ப்புரு/அளவுரு வரைபடமும் பயன்பாட்டு ஹோஸ்ட் வளங்களும் தேவை; முழுமையான பயன்பாட்டிற்கு வேலைசெய்யும் மாதிரியைப் பயன்படுத்தவும்.

### சுற்றுச்சூழல் மாறிகள்

உங்கள் பயன்பாட்டுச் சூழலை உள்ளமைக்கவும்:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-5.4-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

இவை பயன்பாட்டால் வரையறுக்கப்பட்ட பெயர்கள்; உங்கள் ஹோஸ்ட் உள்ளமைவுடன் இணைக்கவும். கீழுள்ள சுகாதாரச் சரிபார்ப்பில் பயன்படுத்தப்படும் Azure OpenAI v1 இறுதிப்புள்ளிக்கு தேதியிட்ட `api-version` வினவல் அளவுரு தேவையில்லை; பழைய `AzureOpenAI` கிளையண்டுகளுக்கு அது தேவைப்படும். ஆகவே உங்கள் பயன்பாடு பயன்படுத்தும் API தலைமுறையைப் பின்பற்றவும்.

## பயன்பாட்டு முறைகள்

### முறை 1: ஒற்றைப் பிராந்தியப் பயன்பாடு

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

இதற்கு ஏற்றது:
- மேம்பாடும் சோதனையும்
- ஒற்றைச் சந்தைக்கான பயன்பாடுகள்
- செலவைக் குறைத்தல்

### முறை 2: பல பிராந்தியப் பயன்பாடு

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

விடுபட்ட கணக்குப் பண்புகள்/SKU வழங்கப்பட வேண்டும்; இவ்வாறு எழுதப்பட்டபடி இந்தத் துணுக்கைப் பயன்படுத்த முடியாது. ஒவ்வொரு கணக்கிலும் மாதிரிகளைப் பயன்படுத்தி, வழிமாற்றைச் செயல்படுத்தவும்/தனித்தனியாக தோல்விநிலை மாற்று மற்றும் தரவு-வதிவிடக் கட்டுப்பாடுகளை அமைக்கவும்.

இதற்கு ஏற்றது:
- உலகளாவிய பயன்பாடுகள்
- உயர் கிடைப்புத்தன்மைத் தேவைகள்
- சுமைப் பகிர்வு

### முறை 3: கலப்புப் பயன்பாடு

Microsoft Foundry மாதிரிகளை மற்ற AI சேவைகளுடன் இணைக்கவும்:

பின்வரும் துணுக்குகள், பெயர்களும் `location` அவற்றை உள்ளடக்கிய வார்ப்புருவால் வழங்கப்படும் எனக் கருதுகின்றன.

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

உங்கள் பயன்பாட்டு உள்ளமைவு அல்லது IaC-இல் மாதிரிப் பதிப்புகளைக் கண்காணிக்கவும். இந்த JSON ஒரு **பயன்பாட்டால் வரையறுக்கப்பட்ட எடுத்துக்காட்டு**, உள்ளமைந்த AZD மாதிரித் திட்டவமைப்பு அல்ல; மாற்று மாதிரியை வெளிப்படையாகச் செயல்படுத்தி பயன்படுத்த வேண்டும்:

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

### மாதிரிப் புதுப்பிப்புகள்

படிக்க மட்டும் அனுமதியுள்ள கிடைப்புத் தன்மைச் சரிபார்ப்புக்கு AZD ஹூக்கைப் பயன்படுத்தி, பின்னர் IaC-ஐப் புதுப்பித்து அதை வழங்கவும்:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-5.4-mini' && lifecycleStatus=='GenerallyAvailable']"

```

இயக்கவும் `azd up` **ஹூக்கிற்கு வெளியே** மாற்றிய மாதிரி உள்கட்டமைப்பைப் பயன்படுத்தவும், குறியீட்டைப் பயன்படுத்தவும். ஒருபோதும் அழைக்க வேண்டாம் `azd deploy` ஒரு `predeploy` ஹூக்கிலிருந்து: அது அதே ஹூக்கை மீண்டும் மீண்டும் தூண்டும். `azd deploy --timeout 1800` பயன்பாட்டுப் பயன்பாட்டு நேர வரம்பை நீட்டிக்கிறது; Bicep வளங்களைப் புதுப்பிப்பதில்லை.

### A/B சோதனை

கீழுள்ள எடுத்துக்காட்டான வளம் பயன்பாட்டுப் பெயரையும் திறனையும் தேர்ந்தெடுக்கிறது; இது உருவாக்குவது **ஒரு** பயன்பாடு மட்டுமே; A/B சோதனை அல்ல. உண்மையான பரிசோதனைக்கு, தனித்தனியான இரண்டு பயன்பாட்டு வளங்களை வழங்கி, கட்டுப்படுத்தப்பட்ட கோரிக்கைப் பகுதியை ஒவ்வொன்றுக்கும் வழிமாற்றி, தரம், தாமதம் மற்றும் செலவை ஒப்பிடவும். இது கணக்கு எடுத்துக்காட்டிலிருந்து வரும் `openAi` எனக் கருதுகிறது:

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

## உற்பத்திப் பயன்பாட்டுக்கான பரிசீலனைகள்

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

எதிர்பார்க்கப்படும் வெளியீடு: `Required capacity: 9100 TPM`. தேர்ந்தெடுக்கப்பட்ட மாதிரியின்/SKU-வுக்கான
ஆவணப்படுத்தப்பட்ட TPM-ஒவ்வொரு-அலகு மதிப்பால் வகுத்து, மேல்நோக்கி முழுமையாக்கி, RPM மற்றும் சேவை விகித வரம்பு மதிப்பீட்டைச் சரிபார்க்கவும்;
கோரப்பட்ட வெளியீட்டு ஒதுக்கீட்டையும் சேர்த்துக் கணக்கிடவும். இந்த மதிப்பீடு வரம்பு மீறல் இருக்காது என உத்தரவாதமளிக்காது.

### தானியங்கு அளவிடல் உள்ளமைவு

Container Apps-க்கான தானியங்கு அளவிடலை உள்ளமைக்கவும்:

**பகுதி வள வரையறை:** அமைப்புகளை `template.scale` இடம், நிர்வகிக்கப்படும் சூழல், கொள்கலன் படிமம், வளங்கள் மற்றும் உள்வரும் போக்குவரத்து ஆகியவற்றைக் கொண்ட முழுமையான Container App-இல் இணைக்கவும். பிரதிகளின் எண்ணிக்கையை அளவிடுவது மாதிரி ஒதுக்கீட்டை அதிகரிக்காது.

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

### செலவுக் குறைப்பு

செலவுக் கட்டுப்பாடுகளைச் செயல்படுத்தவும்:

**எடுத்துக்காட்டான பட்ஜெட் வளம்:** வரையறுக்கவும் `budgetStartDate` UTC-இல் நடப்பு மாதத்தின் முதல் நாளாக (எடுத்துக்காட்டாக `2026-11-01T00:00:00Z` இந்த மதிப்பாய்விற்காக)மற்றும் தொடர்பு முகவரியை மாற்றவும். தொடக்கத் தேதி, சேவையின் தற்போதைய தேதி வரம்புகளைப் பூர்த்திசெய்ய வேண்டும். தாமதமாகப் புதுப்பிக்கப்படும் கட்டணத் தரவின் அடிப்படையில் பட்ஜெட்டுகள் எச்சரிக்கை அளிக்கும்; செலவினத்தை நிறுத்தாது.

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

## கண்காணிப்பும் பார்வைத்தன்மையும்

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

வளத் துணுக்கு இதைக் கொண்டுள்ளது எனக் கருதுகிறது `applicationInsightsName`, `location`, மேலும் ஏற்கெனவே உள்ள `logAnalyticsWorkspace`. இது கண்காணிப்பு வசதியை வழங்கும்; ஆனால் பயன்பாட்டை கருவியமைக்கவோ தனிப்பயன் அளவீடுகளை உருவாக்கவோ செய்யாது.

### தனிப்பயன் அளவீடுகள்

AI-க்கே உரிய அளவீடுகளைக் கண்காணிக்கவும்:

ஆதரிக்கப்படும் [Azure Monitor OpenTelemetry விநியோகத்தைப்](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)பயன்படுத்தவும்; பழைய `applicationinsights` Python SDK-ஐ அல்ல. நிறுவவும் `azure-monitor-opentelemetry`, உள்ளமைக்கவும் `APPLICATIONINSIGHTS_CONNECTION_STRING`, தொடக்கத்தில் ஒருமுறை தொடங்கவும்:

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

இது பண்புக்கூறு வெளியீட்டை மட்டும் எடுத்துக்காட்டுகிறது; உண்மையான மாதிரி அழைப்புக் கருவியமைப்பை அல்ல. கால அளவை அளவிட உண்மையான கோரிக்கையை ஒரு span-இல் சுற்றி, பின்னர் ஆய்வு செய்யவும் `dependencies`/`traces` Application Insights-இல். முக்கியத் தகவல்கள் அடங்கிய தூண்டல்கள், பதில்கள், விசைகள் அல்லது மூல விதிவிலக்கு செய்திகளை அனுப்ப வேண்டாம்.

### சுகாதாரச் சரிபார்ப்புகள்

AI சேவை சுகாதாரக் கண்காணிப்பைச் செயல்படுத்தவும்:

நிறுவவும் `fastapi`, `uvicorn`, `httpx`, மேலும் `azure-identity`. இறுதிப்புள்ளியை அமைக்கவும்/மேலுள்ள பயன்பாட்டு மாறிகளைப் பயன்படுத்தி, அழைப்பாளருக்கு வழங்கவும் `Cognitive Services OpenAI User`. இந்த **தயார்நிலை ஆய்வு** Entra ID உடன் Azure OpenAI v1 தரவுத் தளத்தைப் பயன்படுத்துகிறது; இதற்குக் கட்டணம் விதிக்கப்படும் மாதிரி அழைப்பு செய்யப்படுகிறது. இதை இயக்கவும் `uvicorn health:app` இவ்வாறு சேமித்த பிறகு `health.py`. தனியான, எளிய உயிர்நிலைச் சரிபார்ப்பைப் பயன்படுத்தவும்; விகிதத்தைக் கட்டுப்படுத்தவும்/முடிவுகளைத் தேக்ககப்படுத்தவும்; அணுகல் கட்டுப்பாடுகள் இல்லாமல் இந்த வழித்தடத்தைப் பொதுவில் வெளிப்படுத்த வேண்டாம்.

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

எதிர்பார்க்கப்படுவது: `GET /health/ai-models` திருப்பி அளிக்கும் `200 {"status":"healthy"}` உள்ளமைக்கப்பட்ட அரட்டை பயன்பாட்டைப் பயன்படுத்த முடிந்தால்; இல்லையெனில் `503` மேல்நிலை விவரங்களை வெளியிடாமல். பயன்பாடுகளின் பட்டியலைப் பெறுவது மேலாண்மைத் தளச் செயல்பாடு; அது சரியான தரவுத் தள சுகாதார ஆய்வு அல்ல.

## அடுத்த படிகள்

1. **மதிப்பாய்வு செய்யவும் [Microsoft Foundry ஒருங்கிணைப்பு வழிகாட்டியை](microsoft-foundry-integration.md)** சேவை ஒருங்கிணைப்பு முறைகளுக்காக
2. **நிறைவு செய்யவும் [AI பயிற்சிப் பட்டறை ஆய்வகத்தை](ai-workshop-lab.md)** நடைமுறை அனுபவத்திற்காக
3. **செயல்படுத்தவும் [உற்பத்தி AI நடைமுறைகளை](../chapter-08-production/production-ai-practices.md)** நிறுவனப் பயன்பாடுகளுக்காக
4. **ஆராயவும் [AI சரிசெய்தல் வழிகாட்டியை](../chapter-07-troubleshooting/ai-troubleshooting.md)** பொதுவான சிக்கல்களுக்காக

## வளங்கள்

- [Microsoft Foundry மாதிரிகளின் கிடைப்புத் தன்மை](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Azure Developer CLI ஆவணங்கள்](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Container Apps அளவிடல்](https://learn.microsoft.com/azure/container-apps/scale-app)
- [AI மாதிரிச் செலவைக் குறைத்தல்](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**அத்தியாய வழிசெலுத்தல்:**
- **📚 பாடநெறி முகப்பு**: [தொடக்கநிலையாளர்களுக்கான AZD](../../README.md)
- **📖 தற்போதைய அத்தியாயம்**: அத்தியாயம் 2 - AI-முதன்மை மேம்பாடு
- **⬅️ முந்தையது**: [AI முகவர்கள்](agents.md)
- **➡️ அடுத்தது**: [AI பயிற்சிப் பட்டறை ஆய்வகம்](ai-workshop-lab.md)
- **🚀 அடுத்த அத்தியாயம்**: [அத்தியாயம் 3: உள்ளமைவு](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->