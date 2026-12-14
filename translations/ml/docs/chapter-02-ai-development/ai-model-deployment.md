# Azure Developer CLI ഉപയോഗിച്ചുള്ള AI മോഡൽ വിന്യാസം

**അധ്യായ നാവിഗേഷൻ:**
- **📚 കോഴ്‌സ് ഹോം**: [തുടക്കക്കാർക്കായുള്ള AZD](../../README.md)
- **📖 നിലവിലെ അധ്യായം**: അധ്യായം 2 - AI-പ്രഥമ വികസനം
- **⬅മുമ്പത്തെ**: [AI ഏജന്റുകൾ](agents.md)
- **➡അടുത്തത്**: [AI വർക്ക്‌ഷോപ്പ് ലാബ്](ai-workshop-lab.md)
- **🚀 അടുത്ത അധ്യായം**: [അധ്യായം 3: കോൺഫിഗറേഷൻ](../chapter-03-configuration/configuration.md)

മോഡൽ തിരഞ്ഞെടുപ്പുമുതൽ ഉൽപ്പാദന വിന്യാസ മാതൃകകൾവരെ ഉൾക്കൊള്ളിച്ച്, AZD ടെംപ്ലേറ്റുകൾ ഉപയോഗിച്ച് AI മോഡലുകൾ വിന്യസിക്കുന്നതിനുള്ള സമഗ്ര നിർദ്ദേശങ്ങൾ ഈ ഗൈഡ് നൽകുന്നു.

> **റിലീസ് അവലോകനം (2026-11-04):** ബന്ധപ്പെട്ട CLI മാറ്റങ്ങൾ ഇതുമായി താരതമ്യം ചെയ്ത് അവലോകനം ചെയ്തു `azd` `1.37.2`; മോഡലുകളുടെ ലഭ്യത, പതിപ്പുകൾ, ക്വാട്ട എന്നിവ പ്രദേശത്തെയും സബ്‌സ്‌ക്രിപ്‌ഷനെയും ആശ്രയിച്ചിരിക്കും. `azd deploy --timeout <seconds>` സേവന വിന്യാസത്തിനുള്ള സമയജാലകമാണ് നിയന്ത്രിക്കുന്നത്; ഏജന്റ് സജീവമാകുമെന്ന് ഉറപ്പുനൽകുന്നില്ല. കാണുക [നിലവിലെ റിലീസ് കുറിപ്പുകളും AI മൈഗ്രേഷൻ മാർഗനിർദേശവും](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

> **മോഡൽ പുതുക്കൽ (2026-12-10):** താഴെയുള്ള ഉദാഹരണങ്ങൾ കാറ്റലോഗിൽ പരിശോധിച്ച് GA ആയി സ്ഥിരീകരിച്ച മോഡലുകളാണ് ഉപയോഗിക്കുന്നത്,
> ഇപ്പോൾ GPT-4.1 പതിപ്പുകൾ എന്ന ലേബലുള്ളവയല്ല `Legacy`. ലൈഫ്‌സൈക്കിൾ പരിശോധിക്കുക **കൂടാതെ** SKU/വിന്യസിക്കുന്നതിന് മുമ്പ് ക്വാട്ട
> ഓരോ വിന്യാസത്തിനും മുമ്പ് പരിശോധിക്കുക; പഴയതും ഒഴിവാക്കിയതും വിരമിച്ചതുമായ പതിപ്പുകൾ ഉൾപ്പെടുത്തരുത്. പാസ്‌വേഡ് ആവശ്യമില്ലാത്ത പൂർണ്ണമായ പ്രോജക്റ്റിനും നിലവിലെ v1 ക്ലയന്റിനും ഉപയോഗിക്കുക
> പ്രാദേശിക ചാറ്റ് സാമ്പിൾ
> [പ്രാദേശിക ചാറ്റ് സാമ്പിൾ](../../examples/azure-openai-chat/README.md).

## ഉള്ളടക്കപ്പട്ടിക

- [മോഡൽ തിരഞ്ഞെടുപ്പ് തന്ത്രം](#model-selection-strategy)
- [AI മോഡലുകൾക്കായുള്ള AZD കോൺഫിഗറേഷൻ](#azd-configuration-for-ai-models)
- [വിന്യാസ മാതൃകകൾ](#deployment-patterns)
- [മോഡൽ മാനേജ്മെന്റ്](#model-management)
- [ഉൽപ്പാദനവുമായി ബന്ധപ്പെട്ട പരിഗണനകൾ](#production-considerations)
- [നിരീക്ഷണവും നിരീക്ഷണക്ഷമതയും](#monitoring-and-observability)

## മോഡൽ തിരഞ്ഞെടുപ്പ് തന്ത്രം

### Microsoft Foundry-യിലെ Azure OpenAI മോഡലുകൾ

നിങ്ങളുടെ ഉപയോഗസാഹചര്യത്തിന് അനുയോജ്യമായ മോഡൽ തിരഞ്ഞെടുക്കുക:

മോഡൽ വിന്യാസങ്ങൾ Bicep-ൽ പ്രഖ്യാപിക്കുക (താഴെ)ൽ അല്ല, യാദൃച്ഛികമായ `services.*.config.AZURE_OPENAI_MODELS` ക്രമീകരണം അത്തരമൊരു ക്രമീകരണത്തെ മോഡൽ റിസോഴ്‌സുകളുടെ പട്ടികയായി AZD വ്യാഖ്യാനിക്കില്ല. ഒരു സേവനത്തിന്റെ `project` ആപ്ലിക്കേഷൻ സോഴ്‌സിലേക്കാണ് ചൂണ്ടിക്കാണിക്കുന്നത്; അതിന്റെ `infra/` ഡയറക്ടറിയിലേക്കല്ല.

ഉദാഹരണങ്ങൾ ഉപയോഗിക്കുന്നത് `gpt-5.4-mini` പതിപ്പ് **`2026-03-17`**, `gpt-6.1-sol` പതിപ്പ്
**`2026-09-29`**, සහ embedding പതിപ്പ് **`1`**. ഇവ അവലോകന സമയത്ത് ഈ പ്രദേശത്ത്
`GenerallyAvailable` ලෙස പട്ടികപ്പെടുത്തിയിരുന്നു. එක් එක් නිශ්චිත മോഡൽ പതിപ്പ് സ്ഥിരീകരിക്കുക
සහ നിങ്ങളുടെ പ്രദേശത്തെ വിന്യാസ SKU/പ്രൊവിഷൻ ചെയ്യുന്നതിന് മുമ്പ് അക്കൗണ്ട് പരിശോധിക്കുക.

### മോഡൽ ശേഷി ആസൂത്രണം

| മോഡൽ തരം | ഉപയോഗസാഹചര്യം | ഉദാഹരണ ടോക്കൺ ആവശ്യം | ചെലവുസംബന്ധമായ പരിഗണനകൾ |
|------------|----------|---------------------|-------------------|
| gpt-5.4-mini | ചാറ്റ്, ചോദ്യോത്തരങ്ങൾ | 10,000-50,000 TPM | നിങ്ങളുടെ ജോലിഭാരത്തിന് ചെലവും ഗുണനിലവാരവും താരതമ്യം ചെയ്ത് വിലയിരുത്തുക |
| gpt-6.1-sol | സങ്കീർണ്ണ ജോലികൾ | 20,000-100,000 TPM | ടോക്കൺ ചെലവിനോട് താരതമ്യം ചെയ്ത് ഗുണനിലവാരത്തിലെ മെച്ചം വിലയിരുത്തുക |
| text-embedding-3-large | തിരയൽ, RAG | 30,000-120,000 TPM | ചോദ്യങ്ങളിലെ ട്രാഫിക്കിനൊപ്പം ഡാറ്റ ഉൾപ്പെടുത്തലും കണക്കിലെടുക്കുക |
| Whisper | സംസാരത്തെ ടെക്സ്റ്റാക്കൽ | ഓഡിയോ ദൈർഘ്യവും അഭ്യർത്ഥനാ പരിധികളും അടിസ്ഥാനമാക്കി ആസൂത്രണം ചെയ്യുക | ടെക്സ്റ്റ് മോഡലുകളുടെ TPM ശേഷി കണക്കാക്കുന്ന സൂത്രവാക്യം പ്രയോഗിക്കരുത് |

TPM എന്നാൽ മിനിറ്റിൽ ടോക്കണുകൾ എന്നാണ്. ARM `sku.capacity` ഉപയോഗിക്കുന്നത് **മോഡൽ/SKU-നിർദ്ദിഷ്ട യൂണിറ്റുകളാണ്;**,
അസംസ്കൃത TPM അല്ല. ആധുനിക റീസണിംഗ്
മോഡലിന് ഒരു യൂണിറ്റ് എപ്പോഴും 1,000 TPM ആണെന്ന് കരുതരുത്. ഓരോ യൂണിറ്റിലുമുള്ള TPM-ഉം RPM-ഉം ഇതുമായി താരതമ്യം ചെയ്ത് സ്ഥിരീകരിക്കുക
[ക്വാട്ടാ ഡോക്യുമെന്റേഷൻ](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic).
ഈ പരിധികൾ ആവശ്യകതയുടെ ഉദാഹരണങ്ങളാണ്; ശേഷി ആസൂത്രണത്തിനുള്ള ശുപാർശകളല്ല.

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

ഇത് റിസോഴ്‌സ് ഗ്രൂപ്പ് പരിധിയിലുള്ള **വികസന ഇൻഫ്രാസ്ട്രക്ചറിന്റെ ഉദാഹരണമാണ്;**, പൂർണ്ണമായ AZD ആപ്ലിക്കേഷൻ ടെംപ്ലേറ്റല്ല. അക്കൗണ്ട് പൊതു നെറ്റ്‌വർക്ക് ആക്‌സസ് അനുവദിക്കുകയും വിളിക്കുന്നവർക്കായി Entra ID/RBAC പ്രാമാണീകരണം (`Cognitive Services OpenAI User` ആവശ്യപ്പെടുകയും ചെയ്യുന്നു). ഉൽപ്പാദന വിന്യാസത്തിന് അധ്യായം 8-ൽ വിവരിക്കുന്ന സ്വകാര്യ എൻഡ്‌പോയിന്റ്, DNS, ആപ്ലിക്കേഷൻ കണക്റ്റിവിറ്റി എന്നിവ ആവശ്യമാണ്. AZD-യ്ക്ക് പ്രധാന ടെംപ്ലേറ്റിലെ/പാരാമീറ്റർ മാപ്പിംഗും ആപ്ലിക്കേഷൻ ഹോസ്റ്റ് റിസോഴ്‌സുകളും ആവശ്യമാണ്; പൂർണ്ണ വിന്യാസത്തിനായി പ്രവർത്തനക്ഷമമായ ഒരു സാമ്പിൾ ഉപയോഗിക്കുക.

### പരിസ്ഥിതി വേരിയബിളുകൾ

നിങ്ങളുടെ ആപ്ലിക്കേഷൻ പരിസ്ഥിതി കോൺഫിഗർ ചെയ്യുക:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-5.4-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

ഇവ ആപ്ലിക്കേഷൻ നിർവചിച്ച പേരുകളാണ്; ഹോസ്റ്റ് കോൺഫിഗറേഷനുമായി ബന്ധിപ്പിക്കുക. താഴെ നൽകിയിരിക്കുന്ന ഹെൽത്ത് ചെക്ക് ഉപയോഗിക്കുന്ന Azure OpenAI v1 എൻഡ്‌പോയിന്റിന് തീയതി ചേർത്ത `api-version` ക്വറി പാരാമീറ്റർ ആവശ്യമില്ല; പഴയ `AzureOpenAI` ക്ലയന്റുകൾക്ക് അത് ആവശ്യമാണ്, അതിനാൽ നിങ്ങളുടെ ആപ്ലിക്കേഷൻ ഉപയോഗിക്കുന്ന API തലമുറ അനുസരിച്ച് പ്രവർത്തിക്കുക.

## വിന്യാസ മാതൃകകൾ

### മാതൃക 1: ഒറ്റ-പ്രദേശ വിന്യാസം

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

ഏറ്റവും അനുയോജ്യം:
- വികസനത്തിനും പരിശോധനയ്ക്കും
- ഒറ്റ വിപണിയിലെ ആപ്ലിക്കേഷനുകൾക്ക്
- ചെലവ് കുറയ്ക്കലിന്

### മാതൃക 2: ഒന്നിലധികം പ്രദേശങ്ങളിലെ വിന്യാസം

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

ഒഴിവാക്കിയ അക്കൗണ്ട് പ്രോപ്പർട്ടികളിൽ/SKU നൽകണം; ഇങ്ങനെ എഴുതിയിരിക്കുന്ന ഈ ഭാഗം വിന്യസിക്കാനാവില്ല. ഓരോ അക്കൗണ്ടിലും മോഡലുകൾ വിന്യസിച്ച് റൂട്ടിംഗ്/ഫെയിലോവറും ഡാറ്റാ റെസിഡൻസി നിയന്ത്രണങ്ങളും പ്രത്യേകം നടപ്പാക്കുക.

ഏറ്റവും അനുയോജ്യം:
- ആഗോള ആപ്ലിക്കേഷനുകൾക്ക്
- ഉയർന്ന ലഭ്യതാ ആവശ്യകതകൾക്ക്
- ലോഡ് വിതരണം ചെയ്യാൻ

### മാതൃക 3: ഹൈബ്രിഡ് വിന്യാസം

Microsoft Foundry മോഡലുകളും മറ്റ് AI സേവനങ്ങളും സംയോജിപ്പിക്കുക:

താഴെയുള്ള ഭാഗങ്ങൾ, ഉൾക്കൊള്ളുന്ന ടെംപ്ലേറ്റിൽ പേരുകളും `location` നൽകിയിട്ടുണ്ടെന്ന് കരുതുന്നു.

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

നിങ്ങളുടെ ആപ്ലിക്കേഷന്റെ കോൺഫിഗറേഷനിലോ IaC-യിലോ മോഡൽ പതിപ്പുകൾ രേഖപ്പെടുത്തുക. ഈ JSON ഒരു **ആപ്ലിക്കേഷൻ നിർവചിച്ച ഉദാഹരണമാണ്;**, ഇത് AZD-യിലെ അന്തർനിർമ്മിത മോഡൽ സ്കീമയല്ല; ഒരു ഫാൾബാക്ക് വ്യക്തമായി നടപ്പാക്കി വിന്യസിക്കണം:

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

### മോഡൽ പുതുക്കലുകൾ

ആദ്യം ലഭ്യത പരിശോധിക്കാൻ AZD ഹുക്ക് ഉപയോഗിക്കുക; തുടർന്ന് IaC പുതുക്കി പ്രൊവിഷൻ ചെയ്യുക:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-5.4-mini' && lifecycleStatus=='GenerallyAvailable']"

```

പ്രവർത്തിപ്പിക്കുക `azd up` **ഹുക്കിന് പുറത്ത്** മാറിയ മോഡൽ ഇൻഫ്രാസ്ട്രക്ചർ പ്രയോഗിച്ച് കോഡ് വിന്യസിക്കാൻ. ഒരിക്കലും വിളിക്കരുത് `azd deploy` ഒരു `predeploy` ഹുക്കിൽ നിന്ന്: അത് അതേ ഹുക്കിനെ വീണ്ടും ആവർത്തിച്ച് പ്രവർത്തിപ്പിക്കും. `azd deploy --timeout 1800` ആപ്ലിക്കേഷൻ വിന്യാസ സമയപരിധി നീട്ടുന്നു; Bicep റിസോഴ്‌സുകൾ പുതുക്കുന്നില്ല.

### A/B പരിശോധന

താഴെയുള്ള ഉദാഹരണ റിസോഴ്‌സ് ഒരു വിന്യാസ നാമവും ശേഷിയും തിരഞ്ഞെടുക്കുന്നു; ഇത് സൃഷ്ടിക്കുന്നത് **ഒരു** വിന്യാസം മാത്രമാണ്, A/B പരിശോധനയല്ല. യഥാർത്ഥ പരീക്ഷണത്തിനായി രണ്ട് വ്യത്യസ്ത വിന്യാസ റിസോഴ്‌സുകൾ പ്രൊവിഷൻ ചെയ്യുക, അഭ്യർത്ഥനകളുടെ നിയന്ത്രിതമായ ഒരു ഭാഗം ഓരോന്നിലേക്കും വഴിതിരിച്ചുവിടുക, ഗുണനിലവാരം, ലാറ്റൻസി, ചെലവ് എന്നിവ താരതമ്യം ചെയ്യുക. ഇത് അക്കൗണ്ട് ഉദാഹരണത്തിൽ നിന്നുള്ള `openAi` എന്ന് കരുതുന്നു:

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

## ഉൽപ്പാദനവുമായി ബന്ധപ്പെട്ട പരിഗണനകൾ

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

പ്രതീക്ഷിക്കുന്ന ഔട്ട്‌പുട്ട്: `Required capacity: 9100 TPM`. തിരഞ്ഞെടുത്ത മോഡലിന്റെ/SKU-വിന്
രേഖപ്പെടുത്തിയിരിക്കുന്ന ഓരോ യൂണിറ്റിലുമുള്ള TPM ഉപയോഗിച്ച് വിഭജിച്ച് അടുത്ത പൂർണ്ണസംഖ്യയിലേക്ക് ഉയർത്തുക; തുടർന്ന് RPM-ഉം സേവന നിരക്ക്-പരിധി കണക്കുകൂട്ടലും സ്ഥിരീകരിക്കുക,
അഭ്യർത്ഥിച്ച ഔട്ട്‌പുട്ട് ബജറ്റും ഉൾപ്പെടെ. ഈ കണക്ക് ത്രോട്ടിലിംഗ് ഉണ്ടാകില്ലെന്ന് ഉറപ്പുനൽകുന്നില്ല.

### ഓട്ടോ-സ്കെയിലിംഗ് കോൺഫിഗറേഷൻ

Container Apps-നായി ഓട്ടോ-സ്കെയിലിംഗ് കോൺഫിഗർ ചെയ്യുക:

**ഭാഗിക റിസോഴ്‌സ്:** ക്രമീകരണങ്ങൾ ഒരു പൂർണ്ണ Container App-ലേക്ക് `template.scale` ലയിപ്പിക്കുക. അതിൽ ലൊക്കേഷൻ, മാനേജ്ഡ് എൻവയോൺമെന്റ്, കണ്ടെയ്‌നർ ഇമേജ്, റിസോഴ്‌സുകൾ, ഇൻഗ്രസ് എന്നിവ ഉണ്ടായിരിക്കണം. റെപ്ലിക്കകൾ സ്കെയിൽ ചെയ്യുന്നത് മോഡൽ ക്വാട്ട വർധിപ്പിക്കില്ല.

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

**උදාහරණාත්මක ബജറ്റ് റിസോഴ്‌സിൽ:** നിർവചിക്കുക `budgetStartDate` നിലവിലെ മാസത്തിലെ UTC-യിലെ ആദ്യ ദിവസമായി (ഉദാഹരണത്തിന് `2026-11-01T00:00:00Z` ഈ അവലോകനത്തിനായി); ബന്ധപ്പെടാനുള്ള വിലാസം മാറ്റിസ്ഥാപിക്കുക. ആരംഭ തീയതി സേവനത്തിന്റെ നിലവിലെ തീയതി നിയന്ത്രണങ്ങൾ പാലിക്കണം. ബജറ്റുകൾ വൈകിയെത്തുന്ന ബില്ലിംഗ് ഡാറ്റയെ അടിസ്ഥാനമാക്കി അലേർട്ടുകൾ നൽകുന്നു; ചെലവ് നിർത്തുന്നില്ല.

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

റിസോഴ്‌സ് ഭാഗം, `applicationInsightsName`, `location`ഇതിനകം നിലവിലുണ്ടെന്നും `logAnalyticsWorkspace`ഉണ്ടെന്നും കരുതുന്നു. ഇത് നിരീക്ഷണ സൗകര്യങ്ങൾ വിന്യസിക്കുന്നു; എന്നാൽ ആപ്പിൽ ഇൻസ്ട്രുമെന്റേഷൻ ചേർക്കുകയോ ഇഷ്‌ടാനുസൃത മെട്രിക്കുകൾ സൃഷ്ടിക്കുകയോ ചെയ്യുന്നില്ല.

### ഇഷ്‌ടാനുസൃത മെട്രിക്കുകൾ

AI-നിർദ്ദിഷ്ട മെട്രിക്കുകൾ ട്രാക്ക് ചെയ്യുക:

പിന്തുണയ്ക്കുന്ന [Azure Monitor OpenTelemetry വിതരണമാണ് ഉപയോഗിക്കേണ്ടത്;](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)പഴയ `applicationinsights` Python SDK അല്ല. ഇൻസ്റ്റാൾ ചെയ്യുക `azure-monitor-opentelemetry`കോൺഫിഗർ ചെയ്യുക `APPLICATIONINSIGHTS_CONNECTION_STRING`സ്റ്റാർട്ടപ്പിൽ ഒരിക്കൽ ആരംഭിക്കുക:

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

ഇത് ആട്രിബ്യൂട്ട് പുറപ്പെടുവിക്കുന്നതിന്റെ ഉദാഹരണമാണ്; യഥാർത്ഥ മോഡൽ-കോൾ ഇൻസ്ട്രുമെന്റേഷനല്ല. അതിന്റെ ദൈർഘ്യം അളക്കാൻ യഥാർത്ഥ അഭ്യർത്ഥനയെ ഒരു span-ൽ പൊതിയുക; Application Insights-ൽ `dependencies`/`traces` പരിശോധിക്കുക. പ്രോംപ്റ്റുകൾ, പ്രതികരണങ്ങൾ, കീകൾ, അല്ലെങ്കിൽ സംവേദനക്ഷമമായ ഡാറ്റ അടങ്ങിയ അസംസ്കൃത എക്സെപ്ഷൻ സന്ദേശങ്ങൾ അയക്കരുത്.

### ഹെൽത്ത് ചെക്കുകൾ

AI സേവനങ്ങളുടെ ആരോഗ്യനില നിരീക്ഷണം നടപ്പാക്കുക:

ഇൻസ്റ്റാൾ ചെയ്യുക `fastapi`, `uvicorn`, `httpx`കൂടാതെ `azure-identity`. എൻഡ്‌പോയിന്റ് സജ്ജമാക്കുക/മുകളിലുള്ള വിന്യാസ വേരിയബിളുകൾ; വിളിക്കുന്നയാൾക്ക് `Cognitive Services OpenAI User`അനുമതി നൽകുക. ഈ **റെഡിനസ് പ്രോബ്** Entra ID ഉപയോഗിച്ച് Azure OpenAI v1 ഡാറ്റാ പ്ലെയിൻ പ്രയോജനപ്പെടുത്തുന്നു; ഇതിന് ബിൽ ഈടാക്കുന്ന ഒരു മോഡൽ കോൾ നടത്തുന്നു. ആയി സേവ് ചെയ്തശേഷം `uvicorn health:app` ഉപയോഗിച്ച് പ്രവർത്തിപ്പിക്കുക `health.py`ഒരു വേറിട്ട ലഘുവായ ലൈവ്നെസ് ചെക്ക് ഉപയോഗിക്കുക, നിരക്ക് പരിധി നിശ്ചയിക്കുക/റെഡിനസ് ഫലങ്ങൾ കാഷെ ചെയ്യുക; ആക്‌സസ് നിയന്ത്രണങ്ങളില്ലാതെ ഈ റൂട്ട് പൊതുവായി ലഭ്യമാക്കരുത്.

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

പ്രതീക്ഷിക്കുന്ന ഫലം: `GET /health/ai-models` തിരികെ നൽകുന്നു `200 {"status":"healthy"}` കോൺഫിഗർ ചെയ്ത ചാറ്റ് വിന്യാസം ഉപയോഗിക്കാനാകുമ്പോൾ, അല്ലെങ്കിൽ `503` അപ്‌സ്ട്രീം വിശദാംശങ്ങൾ വെളിപ്പെടുത്താതെ. വിന്യാസങ്ങൾ പട്ടികപ്പെടുത്തുന്നത് മാനേജ്മെന്റ്-പ്ലെയിൻ പ്രവർത്തനമാണ്; അത് സാധുവായ ഡാറ്റാ-പ്ലെയിൻ ഹെൽത്ത് പ്രോബ് അല്ല.

## അടുത്ത ഘട്ടങ്ങൾ

1. **അവലോകനം ചെയ്യുക [Microsoft Foundry സംയോജന ഗൈഡ്](microsoft-foundry-integration.md)** സേവന സംയോജന മാതൃകകൾക്കായി
2. **പൂർത്തിയാക്കുക [AI വർക്ക്‌ഷോപ്പ് ലാബ്](ai-workshop-lab.md)** പ്രായോഗിക പരിചയം നേടാൻ
3. **നടപ്പാക്കുക [ഉൽപ്പാദന AI രീതികൾ](../chapter-08-production/production-ai-practices.md)** എന്റർപ്രൈസ് വിന്യാസങ്ങൾക്കായി
4. **പരിശോധിക്കുക [AI പ്രശ്നപരിഹാര ഗൈഡ്](../chapter-07-troubleshooting/ai-troubleshooting.md)** സാധാരണ പ്രശ്നങ്ങൾക്കായി

## വിഭവങ്ങൾ

- [Microsoft Foundry മോഡലുകളുടെ ലഭ്യത](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Azure Developer CLI ഡോക്യുമെന്റേഷൻ](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Container Apps സ്കെയിലിംഗ്](https://learn.microsoft.com/azure/container-apps/scale-app)
- [AI മോഡൽ ചെലവ് ഒപ്റ്റിമൈസേഷൻ](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**അധ്യായ നാവിഗേഷൻ:**
- **📚 കോഴ്‌സ് ഹോം**: [തുടക്കക്കാർക്കായുള്ള AZD](../../README.md)
- **📖 നിലവിലെ അധ്യായം**: അധ്യായം 2 - AI-പ്രഥമ വികസനം
- **⬅മുമ്പത്തെ**: [AI ഏജന്റുകൾ](agents.md)
- **➡അടുത്തത്**: [AI വർക്ക്‌ഷോപ്പ് ലാബ്](ai-workshop-lab.md)
- **🚀 അടുത്ത അധ്യായം**: [അധ്യായം 3: കോൺഫിഗറേഷൻ](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->