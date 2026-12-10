# Azure Developer CLI ഉപയോഗിച്ചുള്ള AI മോഡൽ വിന്യാസം

**അധ്യായ നാവിഗേഷൻ:**
- **📚 കോഴ്‌സിന്റെ ഹോം പേജ്**: [തുടക്കക്കാർക്കായുള്ള AZD](../../README.md)
- **📖 നിലവിലെ അധ്യായം**: അധ്യായം 2 - AI-ആദ്യ വികസനം
- **⬅️ മുമ്പത്തേത്**: [AI ഏജന്റുകൾ](agents.md)
- **➡️ അടുത്തത്**: [AI വർക്ക്‌ഷോപ്പ് ലാബ്](ai-workshop-lab.md)
- **🚀 അടുത്ത അധ്യായം**: [അധ്യായം 3: കോൺഫിഗറേഷൻ](../chapter-03-configuration/configuration.md)

മോഡൽ തിരഞ്ഞെടുക്കൽ മുതൽ പ്രൊഡക്ഷൻ വിന്യാസ രീതികൾ വരെയുള്ള കാര്യങ്ങൾ ഉൾപ്പെടുത്തി, AZD ടെംപ്ലേറ്റുകൾ ഉപയോഗിച്ച് AI മോഡലുകൾ വിന്യസിക്കുന്നതിനുള്ള സമഗ്ര നിർദ്ദേശങ്ങൾ ഈ ഗൈഡ് നൽകുന്നു.

> **റിലീസ് അവലോകനം (2026-11-04):** ബന്ധപ്പെട്ട CLI മാറ്റങ്ങൾ ഇതുമായി താരതമ്യം ചെയ്ത് അവലോകനം ചെയ്തു `azd` `1.37.2`; മോഡലുകളുടെ ലഭ്യത, പതിപ്പുകൾ, ക്വാട്ട എന്നിവ മേഖലയും സബ്‌സ്‌ക്രിപ്‌ഷനും അനുസരിച്ച് വ്യത്യാസപ്പെടും. `azd deploy --timeout <seconds>` ഏജന്റ് സജീവമാക്കുമെന്ന് ഉറപ്പുനൽകുന്നതല്ല, സേവന വിന്യാസത്തിനുള്ള സമയപരിധിയാണ് നിയന്ത്രിക്കുന്നത്. കാണുക [നിലവിലെ റിലീസ് കുറിപ്പുകളും AI മൈഗ്രേഷൻ മാർഗനിർദേശങ്ങളും](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

## ഉള്ളടക്കപ്പട്ടിക

- [മോഡൽ തിരഞ്ഞെടുക്കൽ തന്ത്രം](#model-selection-strategy)
- [AI മോഡലുകൾക്കായുള്ള AZD കോൺഫിഗറേഷൻ](#azd-configuration-for-ai-models)
- [വിന്യാസ രീതികൾ](#deployment-patterns)
- [മോഡൽ മാനേജ്മെന്റ്](#model-management)
- [പ്രൊഡക്ഷൻ പരിഗണനകൾ](#production-considerations)
- [നിരീക്ഷണവും നിരീക്ഷണക്ഷമതയും](#monitoring-and-observability)

## മോഡൽ തിരഞ്ഞെടുക്കൽ തന്ത്രം

### Microsoft Foundry-യിലെ Azure OpenAI മോഡലുകൾ

നിങ്ങളുടെ ഉപയോഗസാഹചര്യത്തിന് അനുയോജ്യമായ മോഡൽ തിരഞ്ഞെടുക്കുക:

Bicep-ൽ മോഡൽ വിന്യാസങ്ങൾ നിർവചിക്കുക (താഴെ), ഏതെങ്കിലും `services.*.config.AZURE_OPENAI_MODELS` ക്രമീകരണങ്ങളിൽ അല്ല. അത്തരമൊരു ക്രമീകരണത്തെ മോഡൽ വിഭവങ്ങളുടെ പട്ടികയായി AZD വ്യാഖ്യാനിക്കില്ല. ഒരു സേവനത്തിന്റെ `project` ആപ്ലിക്കേഷൻ സോഴ്‌സിലേക്കാണ് ചൂണ്ടിക്കാണിക്കുന്നത്, അതിന്റെ `infra/` ഡയറക്ടറിയിലേക്കല്ല.

ഉദാഹരണങ്ങളിൽ പ്രസിദ്ധീകരിച്ച `gpt-4.1-mini` പതിപ്പും **`2025-04-14`** എംബെഡിങ് പതിപ്പും **`1`**. നിങ്ങൾ വിന്യസിക്കുന്ന ലക്ഷ്യ മേഖലയിലും/അക്കൗണ്ടിലും മോഡൽ പതിപ്പും വിന്യാസ SKU-വും പിന്തുണയ്ക്കുന്നുണ്ടെന്ന് ഉറപ്പാക്കുക.

### മോഡൽ ശേഷി ആസൂത്രണം

| മോഡൽ തരം | ഉപയോഗസാഹചര്യം | ഉദാഹരണ ടോക്കൺ ആവശ്യം | ചെലവുസംബന്ധിച്ച പരിഗണനകൾ |
|------------|----------|---------------------|-------------------|
| gpt-4.1-mini | ചാറ്റ്, ചോദ്യോത്തരങ്ങൾ | 10,000-50,000 TPM | നിങ്ങളുടെ ജോലിഭാരത്തിന് ചെലവും ഗുണനിലവാരവും താരതമ്യം ചെയ്യുക |
| gpt-4.1 | സങ്കീർണ്ണമായ ജോലികൾ | 20,000-100,000 TPM | ടോക്കൺ ചെലവിനോട് താരതമ്യം ചെയ്ത് ഗുണനിലവാരത്തിലെ നേട്ടങ്ങൾ വിലയിരുത്തുക |
| text-embedding-3-large | തിരയൽ, RAG | 30,000-120,000 TPM | ഇൻജെഷൻ ട്രാഫിക്കും ക്വറി ട്രാഫിക്കും കണക്കിലെടുക്കുക |
| Whisper | സംസാരത്തിൽ നിന്ന് വാചകത്തിലേക്ക് | ഓഡിയോ ദൈർഘ്യവും അഭ്യർത്ഥന പരിധികളും അടിസ്ഥാനമാക്കി ആസൂത്രണം ചെയ്യുക | ടെക്സ്റ്റ് മോഡലിനുള്ള TPM ശേഷി കണക്കുകൂട്ടൽ പ്രയോഗിക്കരുത് |

TPM എന്നാൽ മിനിറ്റിലെ ടോക്കണുകൾ എന്നാണ് അർത്ഥം. ഈ Standard ടെക്സ്റ്റ് വിന്യാസങ്ങൾക്ക്, ARM `sku.capacity` എന്നത് **1,000 TPM യൂണിറ്റുകളിലാണ്**, ഓരോ TPM-ലും അല്ല (ശേഷി `10` എന്നാൽ 10,000 TPM എന്നാണ് അർത്ഥം). RPM-നും TPM-നും ഇടയിലെ അനുപാതങ്ങൾ മോഡലനുസരിച്ച് വ്യത്യാസപ്പെടും/വിന്യാസ തരം; രണ്ട് പരിധികളും ഇതുമായി താരതമ്യം ചെയ്ത് പരിശോധിക്കുക [ക്വാട്ടാ ഡോക്യുമെന്റേഷൻ](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic). ഈ പരിധികൾ ഉദാഹരണങ്ങൾ മാത്രമാണ്; ശേഷി നിർണയത്തിനുള്ള ശുപാർശകളല്ല.

## AI മോഡലുകൾക്കായുള്ള AZD കോൺഫിഗറേഷൻ

### Bicep ടെംപ്ലേറ്റ് കോൺഫിഗറേഷൻ

Bicep ടെംപ്ലേറ്റുകൾ വഴി മോഡൽ വിന്യാസങ്ങൾ സൃഷ്ടിക്കുക:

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

ഇത് ഒരു റിസോഴ്‌സ് ഗ്രൂപ്പിന്റെ പരിധിയിലുള്ള **വികസന ഇൻഫ്രാസ്ട്രക്ചറിന്റെ ഉദാഹരണമാണ്**, പൂർണ്ണമായ AZD ആപ്ലിക്കേഷൻ ടെംപ്ലേറ്റല്ല. അക്കൗണ്ടിൽ പൊതുവായ നെറ്റ്‌വർക്ക് ആക്‌സസ് അനുവദിക്കുകയും വിളിക്കുന്നവർക്ക് Entra ID/RBAC പ്രാമാണീകരണം (`Cognitive Services OpenAI User` ആവശ്യപ്പെടുകയും ചെയ്യുന്നു). പ്രൊഡക്ഷന് അധ്യായം 8-ൽ വിവരിച്ചിട്ടുള്ള സ്വകാര്യ എൻഡ്‌പോയിന്റും DNS-ഉം ആപ്ലിക്കേഷൻ കണക്റ്റിവിറ്റിയും ആവശ്യമാണ്. കൂടാതെ AZD-യ്ക്ക് പ്രധാന ടെംപ്ലേറ്റ്/പാരാമീറ്റർ മാപ്പിങ്ങും ആപ്ലിക്കേഷൻ ഹോസ്റ്റ് വിഭവങ്ങളും ആവശ്യമാണ്; പൂർണ്ണ വിന്യാസത്തിന് പ്രവർത്തിക്കുന്ന ഒരു സാമ്പിൾ ഉപയോഗിക്കുക.

### പരിസ്ഥിതി വേരിയബിളുകൾ

നിങ്ങളുടെ ആപ്ലിക്കേഷൻ പരിസ്ഥിതി കോൺഫിഗർ ചെയ്യുക:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-4.1-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

ഇവ ആപ്ലിക്കേഷൻ നിർവചിച്ച പേരുകളാണ്; നിങ്ങളുടെ ഹോസ്റ്റ് കോൺഫിഗറേഷനിൽ ഇവ ബന്ധിപ്പിക്കുക. താഴെയുള്ള ഹെൽത്ത് ചെക്ക് ഉപയോഗിക്കുന്ന Azure OpenAI v1 എൻഡ്‌പോയിന്റിന് തീയതി ചേർത്ത `api-version` ക്വറി പാരാമീറ്റർ ആവശ്യമില്ല; പഴയ `AzureOpenAI` ക്ലയന്റുകൾക്ക് അത് ആവശ്യമാണ്, അതിനാൽ നിങ്ങളുടെ ആപ്ലിക്കേഷൻ ഉപയോഗിക്കുന്ന API തലമുറ പിന്തുടരുക.

## വിന്യാസ രീതികൾ

### രീതി 1: ഒറ്റ മേഖലയിലെ വിന്യാസം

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

ഏറ്റവും അനുയോജ്യം:
- വികസനത്തിനും പരിശോധനയ്ക്കും
- ഒറ്റ വിപണിയിലുള്ള ആപ്ലിക്കേഷനുകൾക്ക്
- ചെലവ് കുറയ്ക്കലിന്

### രീതി 2: ഒന്നിലധികം മേഖലകളിലെ വിന്യാസം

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

ഒഴിവാക്കിയ അക്കൗണ്ട് പ്രോപ്പർട്ടികൾ/SKU നൽകണം; ഇങ്ങനെ എഴുതിയിരിക്കുന്ന ഈ ഭാഗം വിന്യസിക്കാനാവില്ല. ഓരോ അക്കൗണ്ടിലും മോഡലുകൾ വിന്യസിച്ച് റൂട്ടിങ്/ഫെയിലോവറും ഡാറ്റാ താമസനിയന്ത്രണങ്ങളും പ്രത്യേകം നടപ്പാക്കുക.

ഏറ്റവും അനുയോജ്യം:
- ആഗോള ആപ്ലിക്കേഷനുകൾക്ക്
- ഉയർന്ന ലഭ്യതാ ആവശ്യങ്ങൾക്ക്
- ലോഡ് വിതരണം ചെയ്യാൻ

### രീതി 3: ഹൈബ്രിഡ് വിന്യാസം

Microsoft Foundry മോഡലുകളെ മറ്റ് AI സേവനങ്ങളുമായി സംയോജിപ്പിക്കുക:

താഴെ പറയുന്ന ഭാഗങ്ങൾ പേര്‌കളും `location` ഉൾക്കൊള്ളുന്ന ടെംപ്ലേറ്റ് നൽകുന്നതായി കരുതുന്നു.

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

## മോഡൽ മാനേജ്മെന്റ്

### പതിപ്പ് നിയന്ത്രണം

നിങ്ങളുടെ ആപ്ലിക്കേഷന്റെ കോൺഫിഗറേഷനിലോ IaC-യിലോ മോഡൽ പതിപ്പുകൾ രേഖപ്പെടുത്തുക. ഈ JSON ഒരു **ആപ്ലിക്കേഷൻ നിർവചിച്ച ഉദാഹരണമാണ്**, അന്തർനിർമ്മിത AZD മോഡൽ സ്കീമയല്ല; പകരം ഉപയോഗിക്കുന്ന സംവിധാനം പ്രത്യേകം നടപ്പാക്കി വിന്യസിക്കണം:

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

### മോഡൽ അപ്‌ഡേറ്റുകൾ

വായനമാത്രമായ ലഭ്യതാ പരിശോധനയ്ക്കായി AZD ഹുക്ക് ഉപയോഗിക്കുക; തുടർന്ന് IaC അപ്‌ഡേറ്റ് ചെയ്ത് പ്രൊവിഷൻ ചെയ്യുക:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-4.1-mini']"

```

പ്രവർത്തിപ്പിക്കുക `azd up` **ഹുക്കിന് പുറത്ത്** മാറിയ മോഡൽ ഇൻഫ്രാസ്ട്രക്ചർ പ്രയോഗിച്ച് കോഡ് വിന്യസിക്കാൻ. ഒരിക്കലും `azd deploy` ഒരു `predeploy` ഹുക്കിൽ നിന്ന് വിളിക്കരുത്: അത് അതേ ഹുക്ക് വീണ്ടും പ്രവർത്തിപ്പിക്കും. `azd deploy --timeout 1800` ആപ്ലിക്കേഷൻ വിന്യാസ സമയപരിധി നീട്ടുന്നു; Bicep വിഭവങ്ങൾ അപ്‌ഡേറ്റ് ചെയ്യുന്നില്ല.

### A/B പരിശോധന

താഴെയുള്ള ഉദാഹരണ റിസോഴ്‌സ് ഒരു വിന്യാസനാമവും ശേഷിയും തിരഞ്ഞെടുക്കുന്നു; ഇത് സൃഷ്ടിക്കുന്നത് **ഒരു** വിന്യാസമാണ്, A/B പരിശോധനയല്ല. യഥാർത്ഥ പരീക്ഷണത്തിന്, വ്യത്യസ്തമായ രണ്ട് വിന്യാസ റിസോഴ്‌സുകൾ പ്രൊവിഷൻ ചെയ്യുക, നിയന്ത്രിതമായ അഭ്യർത്ഥനാ വിഹിതം ഓരോന്നിലേക്കും റൂട്ട് ചെയ്യുക, ഗുണനിലവാരം, ലേറ്റൻസി, ചെലവ് എന്നിവ താരതമ്യം ചെയ്യുക. ഇത് അക്കൗണ്ട് ഉദാഹരണത്തിൽ നിന്നുള്ള `openAi` എന്ന് കരുതുന്നു:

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

## പ്രൊഡക്ഷൻ പരിഗണനകൾ

### ശേഷി ആസൂത്രണം

ഉപയോഗ രീതികളെ അടിസ്ഥാനമാക്കി ആവശ്യമായ ശേഷി കണക്കാക്കുക:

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

പ്രതീക്ഷിക്കുന്ന ഔട്ട്‌പുട്ട്: `Required capacity: 9100 TPM`. 1,000 TPM ശേഷി യൂണിറ്റുകൾ ഉപയോഗിച്ച്, കുറഞ്ഞത് ഇത്രയെങ്കിലും ആകുന്ന വിധത്തിൽ മുകളിലേക്ക് റൗണ്ട് ചെയ്യുക: `10`, തുടർന്ന് മോഡൽ-നിർദ്ദിഷ്ട RPM-ഉം സേവനത്തിന്റെ നിരക്ക്-പരിധി കണക്കാക്കലും പരിശോധിക്കുക (അഭ്യർത്ഥിച്ച ഔട്ട്‌പുട്ട് ബജറ്റും ഉൾപ്പെടെ). ടോക്കൺ ആവശ്യത്തിന്റെ ഈ കണക്ക് ത്രോട്ടിലിങ് ഉണ്ടാകില്ലെന്ന ഉറപ്പല്ല.

### ഓട്ടോ-സ്കെയിലിങ് കോൺഫിഗറേഷൻ

Container Apps-നായി ഓട്ടോ-സ്കെയിലിങ് കോൺഫിഗർ ചെയ്യുക:

**ഭാഗിക റിസോഴ്‌സ്:** ക്രമീകരണങ്ങൾ ലയിപ്പിച്ച് `template.scale` സ്ഥാനം, മാനേജ് ചെയ്ത പരിസ്ഥിതി, കണ്ടെയ്‌നർ ഇമേജ്, റിസോഴ്‌സുകൾ, ഇൻഗ്രസ് എന്നിവ ഉൾപ്പെടുന്ന പൂർണ്ണമായ Container App സൃഷ്ടിക്കുക. റെപ്ലിക്കകൾ സ്കെയിൽ ചെയ്യുന്നത് മോഡൽ ക്വാട്ട വർധിപ്പിക്കില്ല.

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

### ചെലവ് ഒപ്റ്റിമൈസേഷൻ

ചെലവ് നിയന്ത്രണങ്ങൾ നടപ്പാക്കുക:

**ഉദാഹരണ ബജറ്റ് റിസോഴ്‌സ്:** നിർവചിക്കുക `budgetStartDate` UTC-യിലെ നിലവിലെ മാസത്തിന്റെ ആദ്യ ദിവസമായി (ഉദാഹരണത്തിന് `2026-11-01T00:00:00Z` ഈ അവലോകനത്തിനായി), ബന്ധപ്പെടാനുള്ള വിലാസം മാറ്റുക. ആരംഭ തീയതി സേവനത്തിന്റെ നിലവിലെ തീയതി നിബന്ധനകൾ പാലിക്കണം. ബജറ്റുകൾ വൈകിയെത്തുന്ന ബില്ലിങ് ഡാറ്റയെ അടിസ്ഥാനമാക്കി മുന്നറിയിപ്പ് നൽകുന്നു; ചെലവ് നിർത്തുന്നില്ല.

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

## നിരീക്ഷണവും നിരീക്ഷണക്ഷമതയും

### Application Insights സംയോജനം

AI ജോലിഭാരങ്ങൾക്കായി നിരീക്ഷണം കോൺഫിഗർ ചെയ്യുക:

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

ഈ റിസോഴ്‌സ് ഭാഗം താഴെപ്പറയുന്നവ നിലവിലുണ്ടെന്ന് കരുതുന്നു: `applicationInsightsName`, `location`, കൂടാതെ നിലവിലുള്ള ഒരു `logAnalyticsWorkspace`. ഇത് നിരീക്ഷണ സൗകര്യം ഒരുക്കുന്നു; എന്നാൽ ആപ്പിൽ ഇൻസ്ട്രുമെന്റേഷൻ നടത്തുകയോ ഇഷ്ടാനുസൃത മെട്രിക്കുകൾ സൃഷ്ടിക്കുകയോ ചെയ്യുന്നില്ല.

### ഇഷ്ടാനുസൃത മെട്രിക്കുകൾ

AI-നിർദ്ദിഷ്ട മെട്രിക്കുകൾ നിരീക്ഷിക്കുക:

പിന്തുണയ്ക്കുന്ന [Azure Monitor OpenTelemetry വിതരണപാക്കേജ്](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)ഉപയോഗിക്കുക; പഴയ `applicationinsights` Python SDK അല്ല. ഇൻസ്റ്റാൾ ചെയ്യുക `azure-monitor-opentelemetry`, കോൺഫിഗർ ചെയ്യുക `APPLICATIONINSIGHTS_CONNECTION_STRING`, ആരംഭത്തിൽ ഒരിക്കൽ ഇൻഷ്യലൈസ് ചെയ്യുക:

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

ഇത് ആട്രിബ്യൂട്ടുകൾ അയയ്ക്കുന്നതിന്റെ ഉദാഹരണമാണ്; യഥാർത്ഥ മോഡൽ-വിളി ഇൻസ്ട്രുമെന്റേഷനല്ല. ദൈർഘ്യം അളക്കാൻ യഥാർത്ഥ അഭ്യർത്ഥനയെ ഒരു സ്പാനിൽ ഉൾപ്പെടുത്തുക; ഇതിലെ `dependencies`/`traces` Application Insights-ൽ പരിശോധിക്കുക. സെൻസിറ്റീവ് ഡാറ്റയുള്ള പ്രോംപ്റ്റുകൾ, പ്രതികരണങ്ങൾ, കീകൾ, അല്ലെങ്കിൽ അസംസ്‌കൃത എക്സെപ്ഷൻ സന്ദേശങ്ങൾ അയക്കരുത്.

### ഹെൽത്ത് ചെക്കുകൾ

AI സേവനത്തിന്റെ ആരോഗ്യനില നിരീക്ഷണം നടപ്പാക്കുക:

ഇൻസ്റ്റാൾ ചെയ്യുക `fastapi`, `uvicorn`, `httpx`, കൂടാതെ `azure-identity`. എൻഡ്‌പോയിന്റ് സജ്ജമാക്കുക/മുകളിൽ നൽകിയ വിന്യാസ വേരിയബിളുകൾ, കൂടാതെ വിളിക്കുന്നയാൾക്ക് നൽകുക `Cognitive Services OpenAI User`. ഈ **സജ്ജതാ പരിശോധന** Entra ID ഉപയോഗിച്ച് Azure OpenAI v1 ഡാറ്റാ പ്ലെയിൻ ഉപയോഗിക്കുന്നു; ഇതിന് പണം ഈടാക്കുന്ന മോഡൽ കോൾ നടത്തുന്നു. ഇത് ഉപയോഗിച്ച് പ്രവർത്തിപ്പിക്കുക `uvicorn health:app` ഇതായി സേവ് ചെയ്ത ശേഷം `health.py`. പ്രത്യേകമായി ലഘുവായ ലൈവ്നസ് പരിശോധന ഉപയോഗിക്കുക; നിരക്ക്-പരിധി/സജ്ജതാ ഫലങ്ങൾ കാഷെ ചെയ്യുക, ആക്‌സസ് നിയന്ത്രണങ്ങളില്ലാതെ ഈ റൂട്ട് പൊതുവായി ലഭ്യമാക്കരുത്.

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

പ്രതീക്ഷിക്കുന്നത്: `GET /health/ai-models` തിരികെ നൽകുന്നു `200 {"status":"healthy"}` കോൺഫിഗർ ചെയ്ത ചാറ്റ് വിന്യാസം ഉപയോഗിക്കാനാകുമ്പോൾ, അല്ലെങ്കിൽ `503` അപ്‌സ്ട്രീം വിശദാംശങ്ങൾ വെളിപ്പെടുത്താതെ. വിന്യാസങ്ങൾ പട്ടികപ്പെടുത്തുന്നത് മാനേജ്മെന്റ് പ്ലെയിൻ പ്രവർത്തനമാണ്; ഇത് സാധുവായ ഡാറ്റാ പ്ലെയിൻ ഹെൽത്ത് പരിശോധനയല്ല.

## അടുത്ത ഘട്ടങ്ങൾ

1. **അവലോകനം ചെയ്യുക [Microsoft Foundry സംയോജന ഗൈഡ്](microsoft-foundry-integration.md)** സേവന സംയോജന രീതികൾക്കായി
2. **പൂർത്തിയാക്കുക [AI വർക്ക്‌ഷോപ്പ് ലാബ്](ai-workshop-lab.md)** പ്രായോഗിക പരിചയത്തിനായി
3. **നടപ്പാക്കുക [പ്രൊഡക്ഷൻ AI രീതികൾ](../chapter-08-production/production-ai-practices.md)** എന്റർപ്രൈസ് വിന്യാസങ്ങൾക്കായി
4. **പരിശോധിക്കുക [AI ട്രബിൾഷൂട്ടിങ് ഗൈഡ്](../chapter-07-troubleshooting/ai-troubleshooting.md)** സാധാരണ പ്രശ്നങ്ങൾക്കായി

## വിഭവങ്ങൾ

- [Microsoft Foundry മോഡലുകളുടെ ലഭ്യത](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Azure Developer CLI ഡോക്യുമെന്റേഷൻ](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Container Apps സ്കെയിലിങ്](https://learn.microsoft.com/azure/container-apps/scale-app)
- [AI മോഡൽ ചെലവ് ഒപ്റ്റിമൈസേഷൻ](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**അധ്യായ നാവിഗേഷൻ:**
- **📚 കോഴ്‌സിന്റെ ഹോം പേജ്**: [തുടക്കക്കാർക്കായുള്ള AZD](../../README.md)
- **📖 നിലവിലെ അധ്യായം**: അധ്യായം 2 - AI-ആദ്യ വികസനം
- **⬅️ മുമ്പത്തേത്**: [AI ഏജന്റുകൾ](agents.md)
- **➡️ അടുത്തത്**: [AI വർക്ക്‌ഷോപ്പ് ലാബ്](ai-workshop-lab.md)
- **🚀 അടുത്ത അധ്യായം**: [അധ്യായം 3: കോൺഫിഗറേഷൻ](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->