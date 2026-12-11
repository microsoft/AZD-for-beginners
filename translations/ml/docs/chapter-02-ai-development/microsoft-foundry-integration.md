# Microsoft Foundry-യുടെ AZD സംയോജനം

**അധ്യായ നാവിഗേഷൻ:**
- **📚 കോഴ്‌സ് ഹോം**: [തുടക്കക്കാർക്കായുള്ള AZD](../../README.md)
- **📖 നിലവിലെ അധ്യായം**: അധ്യായം 2 - AI-ആദ്യ വികസനം
- **⬅️ മുൻ അധ്യായം**: [അധ്യായം 1: നിങ്ങളുടെ ആദ്യ പ്രോജക്റ്റ്](../chapter-01-foundation/first-project.md)
- **➡️ അടുത്തത്**: [AI ഏജന്റുകൾ](agents.md)
- **🚀 അടുത്ത അധ്യായം**: [അധ്യായം 3: കോൺഫിഗറേഷൻ](../chapter-03-configuration/configuration.md)

## അവലോകനം

ലളിതമായ AI ആപ്ലിക്കേഷൻ വിന്യാസങ്ങൾക്കായി Microsoft Foundry സേവനങ്ങളെ Azure Developer CLI-യുമായി എങ്ങനെ സംയോജിപ്പിക്കാമെന്ന് ഈ ഗൈഡ് കാണിക്കുന്നു (AZD) AI ആപ്ലിക്കേഷനുകൾ നിർമ്മിക്കാനും വിന്യസിക്കാനും കൈകാര്യം ചെയ്യാനുമുള്ള സമഗ്ര പ്ലാറ്റ്‌ഫോമാണ് Microsoft Foundry; അതേസമയം, അടിസ്ഥാനസൗകര്യവും വിന്യാസ പ്രക്രിയയും AZD ലളിതമാക്കുന്നു.

## Microsoft Foundry എന്താണ്?

AI വികസനത്തിനായി Microsoft ഒരുക്കിയ ഏകീകൃത പ്ലാറ്റ്‌ഫോമാണ് Microsoft Foundry. ഇതിൽ ഉൾപ്പെടുന്നത്:

- **മോഡൽ കാറ്റലോഗ്**: അത്യാധുനിക AI മോഡലുകളിലേക്കുള്ള പ്രവേശനം
- **Prompt Flow**: AI വർക്ക്ഫ്ലോകൾക്കായുള്ള ദൃശ്യ ഡിസൈനർ
- **Microsoft Foundry പോർട്ടൽ**: AI ആപ്ലിക്കേഷനുകൾക്കായുള്ള സംയോജിത വികസന പരിസരം
- **വിന്യാസ ഓപ്ഷനുകൾ**: ഒന്നിലധികം ഹോസ്റ്റിംഗ്, സ്കെയിലിംഗ് ഓപ്ഷനുകൾ
- **സുരക്ഷയും പരിരക്ഷയും**: ഉത്തരവാദിത്തമുള്ള AI-ക്കായുള്ള അന്തർനിർമ്മിത സവിശേഷതകൾ

## AZD + Microsoft Foundry: ഒരുമിച്ചാൽ കൂടുതൽ മികച്ചത്

| സവിശേഷത | Microsoft Foundry | AZD സംയോജനത്തിന്റെ പ്രയോജനം |
|---------|-----------------|------------------------|
| **മോഡൽ വിന്യാസം** | പോർട്ടൽ വഴി മാനുവൽ വിന്യാസം | ഓട്ടോമേറ്റുചെയ്‌ത, ആവർത്തിക്കാവുന്ന വിന്യാസങ്ങൾ |
| **അടിസ്ഥാനസൗകര്യം** | പ്രോജക്റ്റിന്റെയും ഉറവിടങ്ങളുടെയും കോൺഫിഗറേഷൻ | ഇതിൽ നിന്ന് ആരംഭിക്കുക `azure.yaml`; ആവശ്യമെങ്കിൽ Bicep അല്ലെങ്കിൽ Terraform-ലേക്ക് മാറ്റുക |
| **പരിസ്ഥിതി മാനേജ്മെന്റ്** | ഒറ്റ പരിസ്ഥിതിയിൽ ശ്രദ്ധ കേന്ദ്രീകരിക്കുന്നു | ഒന്നിലധികം പരിസ്ഥിതികൾ (വികസനം/സ്റ്റേജിംഗ്/പ്രൊഡക്ഷൻ) |
| **CI/CD സംയോജനം** | വിന്യാസവും മൂല്യനിർണയ സേവനങ്ങളും | GitHub Actions അല്ലെങ്കിൽ Azure DevOps-ൽ കോൺഫിഗറേഷൻ വീണ്ടും ഉപയോഗിക്കുക |
| **ചെലവ് മാനേജ്മെന്റ്** | അടിസ്ഥാന നിരീക്ഷണം | പരിസ്ഥിതിക്ക് അനുയോജ്യമായ ചെലവ് ഒപ്റ്റിമൈസേഷൻ |

## മുൻവ്യവസ്ഥകൾ

- ഉചിതമായ അനുമതികളുള്ള Azure സബ്‌സ്‌ക്രിപ്ഷൻ
- GA Foundry വർക്ക്ഫ്ലോയ്ക്ക് Azure Developer CLI 1.37.0 അല്ലെങ്കിൽ അതിനുശേഷമുള്ള പതിപ്പ്
- Microsoft Foundry Models സേവനങ്ങളിലേക്കുള്ള ആക്സസ്
- Microsoft Foundry-യെക്കുറിച്ചുള്ള അടിസ്ഥാന പരിചയം

> **Foundry GA അപ്‌ഡേറ്റ് (2026-11-09):** ഈ `microsoft.foundry` എക്സ്റ്റൻഷൻ ബണ്ടിൽ പതിപ്പ് 1.0-ലെത്തി; പൊതുവായി ലഭ്യമായത് [2026 നവംബർ 5-ന്](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). താഴെയുള്ള മാർഗ്ഗനിർദ്ദേശം ആ അറിയിപ്പിനെയും ലിങ്ക് ചെയ്ത Microsoft Learn ദ്രുതാരംഭത്തെയും പിന്തുടരുന്നു. ഇത് ഡോക്യുമെന്റേഷൻ അവലോകനമാണ്; തത്സമയ വിന്യാസ പരിശോധനയല്ല. ഐച്ഛിക പ്രിവ്യൂ സവിശേഷതകളും സ്വതന്ത്രമായി പുറത്തിറക്കിയ എക്സ്റ്റൻഷനുകളും അവയുടേതായ റിലീസ് നിലയിൽ തുടരും.

**പഠനഫലങ്ങൾ:** GA ബണ്ടിൽ ഇൻസ്റ്റാൾ ചെയ്യുക, ഒരു ഏജന്റിന്റെ `azure.yaml`അവലോകനം ചെയ്യുക, ലോക്കൽ, വിന്യസിച്ച പ്രതികരണങ്ങൾ താരതമ്യം ചെയ്യുക, മൂല്യനിർണ്ണയം, CI/CD, ക്ലീൻഅപ്പ് പരിധികൾ എന്നിവ വിശദീകരിക്കുക. ഏജന്റ് വിന്യാസത്തിന്റെ ഘട്ടംഘട്ടമായ നിർദ്ദേശങ്ങൾക്ക്, [ഹോസ്റ്റഡ് ഏജന്റ് മാർഗ്ഗനിർദ്ദേശം](#hosted-agent-walkthrough-ga)കാണുക. താഴെയുള്ള ഉറവിട ഭാഗങ്ങൾ മറ്റ് സംയോജന മാതൃകകൾ ഉൾക്കൊള്ളുന്നു.

## പ്രധാന സംയോജന മാതൃകകൾ

**ഉദാഹരണങ്ങളുടെ പരിധി:** താഴെയുള്ള Bicep പൂർണ്ണമായി വിന്യസിക്കാവുന്ന ടെംപ്ലേറ്റല്ല; വിശദീകരണത്തിനുള്ള ഉറവിട ഭാഗങ്ങളാണ്. ഉൾക്കൊള്ളുന്ന ടെംപ്ലേറ്റിൽ പേരുകൾ, `location`റഫറൻസ് ചെയ്ത ഉറവിടങ്ങൾ, ഐഡന്റിറ്റികൾ, ഔട്ട്പുട്ടുകൾ, ആപ്ലിക്കേഷൻ ഹോസ്റ്റിംഗ് എന്നിവ നിർവചിക്കണം. പ്രവർത്തിപ്പിക്കാവുന്ന തുടക്കത്തിനായി ലിങ്ക് ചെയ്ത സാമ്പിൾ ഉപയോഗിക്കുക. Bash ഉദാഹരണങ്ങൾക്ക്, `azd auth login`.

### മാതൃക 1: Microsoft Foundry Models സംയോജനം

**ഉപയോഗ സാഹചര്യം**: Microsoft Foundry-യിലെ Azure OpenAI മോഡലുകൾ ഉപയോഗിച്ച് ചാറ്റ് ആപ്ലിക്കേഷനുകൾ വിന്യസിക്കുക

```yaml
# azure.yaml
name: ai-chat-app
services:
  api:
    project: ./api
    host: containerapp
    env:
      AZURE_OPENAI_ENDPOINT: ${AZURE_OPENAI_ENDPOINT}
```

**അടിസ്ഥാനസൗകര്യം (main.bicep):**
```bicep
// Microsoft Foundry Models Account
resource openAIAccount 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: openAIAccountName
  location: location
  kind: 'OpenAI'
  sku: {
    name: 'S0'
  }
  properties: {
    customSubDomainName: openAIAccountName
    disableLocalAuth: true
  }
}

// Deploy GPT model
resource gptDeployment 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAIAccount
  name: 'gpt-4.1-mini'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'gpt-4.1-mini'
      version: '2025-04-14'
    }
  }
  sku: {
    name: 'Standard'
    capacity: 30 // 30,000 TPM for this text-model deployment type
  }
}
```

വിളിക്കുന്നയാൾക്ക് അറ്റാച്ച് ചെയ്ത മാനേജ്ഡ് ഐഡന്റിറ്റിയും `Cognitive Services OpenAI User` അക്കൗണ്ട് പരിധിയിലെ അനുമതിയും ആവശ്യമാണ്; കീകൾ പ്രവർത്തനരഹിതമാക്കുന്നത് ആക്സസ് നൽകില്ല. വിന്യസിക്കുന്നതിന് മുമ്പ് പ്രദേശം/മോഡൽ/SKU ലഭ്യതയും ക്വാട്ടയും പരിശോധിക്കുക.

### മാതൃക 2: AI Search + RAG സംയോജനം

**ഉപയോഗ സാഹചര്യം**: വീണ്ടെടുക്കൽ-വർദ്ധിത ജനറേഷൻ (RAG) ആപ്ലിക്കേഷനുകൾ വിന്യസിക്കുക

```bicep
// Azure AI Search
resource searchService 'Microsoft.Search/searchServices@2023-11-01' = {
  name: searchServiceName
  location: location
  sku: {
    name: 'basic'
  }
  properties: {
    replicaCount: 1
    partitionCount: 1
    hostingMode: 'default'
  }
}

```

ഈ സംയോജനത്തിനായി `Microsoft.Search/searchServices/dataConnections` ARM ഉറവിടമില്ല. പിന്തുണയ്ക്കുന്ന Search ഡാറ്റാ പ്ലെയിൻ API-കൾ വഴി Search ഇൻഡക്സ്, ഡാറ്റാ ഉറവിടം, ഇൻഡക്സർ/സ്കിൽസെറ്റ് അല്ലെങ്കിൽ വെക്ടറൈസർ കോൺഫിഗർ ചെയ്യുക. Search ഒരു എംബെഡിംഗ് മോഡലിനെ വിളിക്കുന്നുവെങ്കിൽ, അതിന്റെ മാനേജ്ഡ് ഐഡന്റിറ്റി പ്രവർത്തനക്ഷമമാക്കി, ബന്ധപ്പെട്ട മോഡൽ റോൾ അനുവദിച്ച്, അതിന്റെ എംബെഡിംഗ് സ്കിൽ/വെക്ടറൈസർ കോൺഫിഗർ ചെയ്യുക. കാണുക [സംയോജിത വെക്ടറൈസേഷൻ](https://learn.microsoft.com/azure/search/vector-search-integrated-vectorization).

### മാതൃക 3: Document Intelligence സംയോജനം

**ഉപയോഗ സാഹചര്യം**: ഡോക്യുമെന്റ് പ്രോസസ്സിംഗും വിശകലന വർക്ക്ഫ്ലോകളും

```bicep
// Document Intelligence service
resource documentIntelligence 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: documentIntelligenceName
  location: location
  kind: 'FormRecognizer'
  sku: {
    name: 'S0'
  }
  properties: {
    customSubDomainName: documentIntelligenceName
  }
}

// Storage for document processing
resource storageAccount 'Microsoft.Storage/storageAccounts@2023-01-01' = {
  name: storageAccountName
  location: location
  sku: {
    name: 'Standard_LRS'
  }
  kind: 'StorageV2'
  properties: {
    accessTier: 'Hot'
    allowBlobPublicAccess: false
  }
}
```

## 🔧 കോൺഫിഗറേഷൻ മാതൃകകൾ

### പരിസ്ഥിതി വേരിയബിളുകൾ സജ്ജീകരിക്കൽ

ഡോക്യുമെന്റുചെയ്ത AZD ക്രമീകരണങ്ങൾ ഒഴികെ, ഉദാഹരണത്തിന് `AZURE_LOCATION`, ഇവ **കസ്റ്റം ടെംപ്ലേറ്റ് ഇൻപുട്ട് പേരുകളാണ്**. ടെംപ്ലേറ്റ്/പാരാമീറ്റർ, ഹോസ്റ്റ്-പരിസ്ഥിതി മാപ്പിങ്ങുകൾ വഴി അവ ഉപയോഗിക്കുന്നില്ലെങ്കിൽ ഇവയ്ക്ക് ഫലമുണ്ടാകില്ല. ഇതിന് `azure-search-openai-demo`, പകരം അതിന്റെ യഥാർത്ഥ പേരുകളായ `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY` ഉം `AZURE_SEARCH_SERVICE_SKU` ഉം ഉപയോഗിക്കുക. മോഡൽ ശേഷി എന്നത് അക്കൗണ്ട് SKU അല്ല.

**പ്രൊഡക്ഷൻ കോൺഫിഗറേഷൻ:**
```bash
# Core AI services
azd env set AZURE_OPENAI_ENDPOINT "https://your-openai.openai.azure.com/"
azd env set AZURE_SEARCH_ENDPOINT "https://your-search.search.windows.net"
azd env set AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT "https://your-formrec.cognitiveservices.azure.com/"

# Model configurations
azd env set AZURE_OPENAI_MODEL "gpt-4.1-mini"
azd env set AZURE_OPENAI_EMBEDDING_MODEL "text-embedding-3-large"

# Performance settings
azd env set AZURE_OPENAI_CAPACITY 30
azd env set AZURE_SEARCH_SKU "standard"
```

**വികസന കോൺഫിഗറേഷൻ:**
```bash
# Cost-optimized settings for development
azd env set AZURE_OPENAI_CAPACITY 10
azd env set AZURE_SEARCH_SKU "basic"
azd env set AZURE_DOCUMENT_INTELLIGENCE_SKU "F0"  # Free tier
```

### Key Vault ഉപയോഗിച്ചുള്ള സുരക്ഷിത കോൺഫിഗറേഷൻ

ലോക്കൽ കീ ഓതന്റിക്കേഷൻ പ്രവർത്തനരഹിതമാക്കി Entra ID ഉപയോഗിക്കുന്നതാണ് അഭികാമ്യം. താഴെ കൊടുത്തിരിക്കുന്നത് **പഴയ കീ-ഓതന്റിക്കേഷൻ ബദൽ** മാത്രമാണ്; കീ ഓതന്റിക്കേഷൻ പ്രവർത്തനക്ഷമമാക്കിയ അക്കൗണ്ട്, ഹോസ്റ്റിൽ അറ്റാച്ച് ചെയ്ത ആപ്ലിക്കേഷൻ ഐഡന്റിറ്റി, പ്രവർത്തിക്കുന്ന Key Vault ആക്സസ് എന്നിവ ഇതിന് ആവശ്യമാണ്/നെറ്റ്‌വർക്കിംഗ്. കീ വീണ്ടെടുക്കൽ `disableLocalAuth: true` യുമായി ചേർത്ത് ഉപയോഗിച്ചാൽ കീ-അധിഷ്ഠിത കോളുകൾ പ്രവർത്തിക്കുമെന്ന് കരുതരുത്.

```bicep
// Key Vault for secrets
resource keyVault 'Microsoft.KeyVault/vaults@2023-02-01' = {
  name: keyVaultName
  location: location
  properties: {
    tenantId: tenant().tenantId
    enableRbacAuthorization: false // This fragment deliberately uses access policies
    sku: {
      family: 'A'
      name: 'standard'
    }
    accessPolicies: [
      {
        tenantId: tenant().tenantId
        objectId: webAppIdentity.properties.principalId
        permissions: {
          secrets: ['get']
        }
      }
    ]
  }
}

// Store OpenAI key securely
resource openAIKeySecret 'Microsoft.KeyVault/vaults/secrets@2023-02-01' = {
  parent: keyVault
  name: 'openai-api-key'
  properties: {
    value: openAIAccount.listKeys().key1
  }
}
```

## വിന്യാസ വർക്ക്ഫ്ലോകൾ

### Foundry-ക്കായുള്ള AZD എക്സ്റ്റൻഷനുകൾ

GA വർക്ക്ഫ്ലോയ്ക്കായി, കോർ എക്സ്റ്റൻഷനുകൾ ഓരോന്നായി ചേർക്കുന്നതിനു പകരം `microsoft.foundry` ബണ്ടിൽ ഇൻസ്റ്റാൾ ചെയ്യുക:

```bash
# Check the core CLI, then sign in and install the GA bundle
azd version
azd auth login
azd ext install microsoft.foundry

# Verify installation and update the bundle when needed
azd ext list --installed
azd ext upgrade microsoft.foundry
```

ഈ ബണ്ടിൽ agents, connections, inspector, projects, routines, skills, toolboxes എന്നിവ ഇൻസ്റ്റാൾ ചെയ്യുന്നു. ഇത് ഒരു `microsoft.foundry` കമാൻഡ് ഗ്രൂപ്പ് ചേർക്കുന്നില്ല. ആവശ്യമായാൽ evaluations, datasets, fine-tuning, custom models എന്നിവ പ്രത്യേകം ഇൻസ്റ്റാൾ ചെയ്യുക. കാണുക [എക്സ്റ്റൻഷൻ പാക്കേജിംഗ് റഫറൻസ്](https://learn.microsoft.com/azure/foundry/agents/how-to/install-cli-foundry-extensions).

### ഹോസ്റ്റഡ് ഏജന്റ് മാർഗ്ഗനിർദ്ദേശം (GA)

ഒരു **ഹോസ്റ്റഡ് ഏജന്റ്** നിങ്ങളുടെ ഏജന്റ് കോഡ് Foundry നിയന്ത്രിക്കുന്ന കമ്പ്യൂട്ടിൽ പ്രവർത്തിപ്പിക്കുന്നു. ഈ അഭ്യാസം അപ്‌സ്ട്രീം അടിസ്ഥാന Python Agent Framework Responses API സാമ്പിൾ ഉപയോഗിക്കുന്നു; മറ്റ് പാഠങ്ങളിലെ ക്ലാസിക് Agent Service SDK ഭാഗങ്ങളല്ല.

#### 1. തയ്യാറാക്കി ആരംഭിക്കുക

ഈ കോഴ്‌സ് ചെക്ക്ഔട്ടിന് പുറത്തുള്ള ശൂന്യമായ ഒരു ഡയറക്ടറി ഉപയോഗിക്കുക. Python 3.13 അല്ലെങ്കിൽ അതിനുശേഷമുള്ള പതിപ്പും നിലവിലെ [uv പതിപ്പും](https://docs.astral.sh/uv/getting-started/installation/)ഇൻസ്റ്റാൾ ചെയ്യുക. സ്വതന്ത്രമായി ഇൻസ്റ്റാൾ ചെയ്ത uv പതിപ്പുകൾക്ക് `uv self update`ഉപയോഗിക്കാം. പരിശോധിക്കുക [ഹോസ്റ്റഡ് ഏജന്റിനുള്ള അനുമതികൾ](https://learn.microsoft.com/azure/foundry/agents/concepts/hosted-agent-permissions), കൂടാതെ റിസോഴ്‌സുകൾ സൃഷ്ടിക്കുന്നതിന് മുമ്പ് നിങ്ങളുടെ സബ്‌സ്‌ക്രിപ്ഷനിലും പ്രദേശത്തും മോഡൽ ലഭ്യതയും ക്വാട്ടയും പരിശോധിക്കുക. Azure ഉറവിടങ്ങൾക്കും ലോക്കൽ മോഡൽ കോളുകൾക്കും ചെലവുണ്ടാകും.

മുകളിലെ `azd auth login` യും ബണ്ടിൽ ഇൻസ്റ്റാളേഷനും പൂർത്തിയാക്കുക. ലോക്കൽ സാമ്പിൾ കോഡ് ഉപയോഗിക്കുന്നത് `DefaultAzureCredential`; Azure CLI ക്രെഡൻഷ്യലുകളാണ് ഉപയോഗിക്കുന്നതെങ്കിൽ, `az login` ഉപയോഗിച്ച് AZD-യിലേതേ അക്കൗണ്ടും ടെനന്റും ഉപയോഗിച്ച് സൈൻ ഇൻ ചെയ്യുക. AZD സൈൻ-ഇൻ മാത്രം Azure CLI സൈൻ-ഇൻ അല്ല.

Bash അല്ലെങ്കിൽ PowerShell-ൽ ഈ ഒറ്റവരി കമാൻഡ് പ്രവർത്തിപ്പിക്കുക:

```text
azd ai agent init --template https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml --deploy-mode code --src .
```

പുതിയതോ നിലവിലുള്ളതോ ആയ Foundry പ്രോജക്റ്റും ഉദ്ദേശിച്ച സബ്‌സ്‌ക്രിപ്ഷനും പ്രദേശവും തിരഞ്ഞെടുക്കുക. നിലവിലുള്ള മോഡൽ വിന്യാസം വീണ്ടും ഉപയോഗിക്കാൻ, ആരംഭിക്കൽ കമാൻഡിൽ `--model-deployment <existing-deployment-name>` ചേർക്കുക **അത് പ്രവർത്തിപ്പിക്കുന്നതിന് മുമ്പ്**, നിലവിലുള്ള പ്രോജക്റ്റ് തിരഞ്ഞെടുക്കുക. തുടർന്നുള്ള കമാൻഡുകൾക്കായി, സൃഷ്ടിച്ച `azure.yaml` ഫയൽ ഉള്ള ഡയറക്ടറിയിൽ തുടരുക.

#### 2. വിന്യാസ നിർവചനം പരിശോധിക്കുക

തുറന്ന് `azure.yaml` യിലെ ഈ ക്രമീകരണങ്ങൾ കണ്ടെത്തുക [അപ്‌സ്ട്രീം സാമ്പിൾ](https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml):

| ക്രമീകരണം | പരിശോധിക്കേണ്ടത് |
|---------|---------------|
| `host: azure.ai.project` യും `deployments` | ഉദ്ദേശിച്ച Foundry പ്രോജക്റ്റും മോഡൽ പേരും പതിപ്പും വിന്യാസ SKU-വും ശേഷിയും |
| `host: azure.ai.agent` യും `project` | ഹോസ്റ്റഡ് ഏജന്റും അതിന്റെ സോഴ്‌സ് അടങ്ങിയ ഡയറക്ടറിയും |
| `codeConfiguration` | Python റൺടൈമും എൻട്രി പോയിന്റും; അവലോകനം ചെയ്ത സാമ്പിളിൽ ഉപയോഗിക്കുന്നത് `python_3_13` യും `main.py` |
| `uses` | Foundry പ്രോജക്റ്റ് സേവനത്തിലേക്കുള്ള ആശ്രിതത്വം |
| `container.resources` | CPU, മെമ്മറി വിഹിതം; കോഡ് റിമോട്ടായി ബിൽഡ് ചെയ്യുന്നുണ്ടെങ്കിലും |
| `env` | മോഡൽ വിന്യാസ മാപ്പിങ്ങും `PYTHONNOUSERSITE: "1"` ഉപയോക്തൃ-സൈറ്റ് പാക്കേജ് ലോഡിംഗ് പ്രവർത്തനരഹിതമാക്കുന്നതും |
| `infra.provider` | `microsoft.foundry`, ഇത് ആവശ്യമായ അടിസ്ഥാനസൗകര്യം സൃഷ്ടിക്കുന്നു |

അവലോകനം ചെയ്ത `azure.yaml` യും ഏജന്റ് കോഡും ഒരുമിച്ച് കമ്മിറ്റ് ചെയ്യുക. തുടങ്ങാൻ കൈകൊണ്ട് എഴുതിയ അടിസ്ഥാനസൗകര്യം ആവശ്യമില്ല; എഡിറ്റ് ചെയ്യാവുന്ന പ്രൊവിഷനിംഗ് ഫയലുകൾ വേണമെങ്കിൽ, Bicep അല്ലെങ്കിൽ Terraform-ലേക്കുള്ള [അടിസ്ഥാനസൗകര്യ മാറ്റം](https://learn.microsoft.com/azure/foundry/agents/concepts/cli-infrastructure) പിന്തുടർന്ന് `azd provision`ഉപയോഗിക്കുക. ക്രെഡൻഷ്യലുകളോ `.azure/` പരിസ്ഥിതി നിലയോ കമ്മിറ്റ് ചെയ്യരുത്.

#### 3. പ്രൊവിഷൻ ചെയ്ത് ലോക്കലായി പരിശോധിക്കുക

```bash
azd provision
azd ai agent run
```

പ്രൊവിഷനിംഗ്, വീണ്ടും ഉപയോഗിക്കുന്ന പ്രോജക്റ്റിൽ പോലും, കാണാതായ മോഡൽ വിന്യാസങ്ങൾ **സൃഷ്ടിച്ചേക്കാം**. മോഡൽ പ്രോംപ്റ്റുകൾ പരിശോധിച്ച് Global Standard അല്ലെങ്കിൽ Data Zone Standard പോലുള്ള ലഭ്യമായ ഓൺലൈൻ വിന്യാസ തരം തിരഞ്ഞെടുക്കുക; ക്വാട്ടയും പ്രദേശത്തെ പിന്തുണയും വ്യത്യാസപ്പെടാം.

ലോക്കൽ റൺ ആശ്രിതത്വങ്ങൾ തയ്യാറാക്കി **Agent Inspector**, തുറക്കും; അവിടെ നിങ്ങൾക്ക് അഭ്യർത്ഥനകളും പ്രതികരണങ്ങളും ടൂൾ/മോഡൽ പ്രവർത്തനവും പരിശോധിക്കാം. ഇത് പ്രവർത്തിപ്പിച്ചുകൊണ്ട്, അതേ പ്രോജക്റ്റ് ഡയറക്ടറിയിൽ രണ്ടാമത്തെ ടെർമിനൽ തുറക്കുക:

```bash
azd ai agent invoke --local "Explain one benefit of keeping agent deployment settings with application code."
```

**പരിശോധനാ ഘട്ടം:** പ്രസക്തമായ പ്രതികരണം ലഭിക്കുന്നുണ്ടെന്നും ബന്ധപ്പെട്ട ലോക്കൽ പ്രവർത്തനം പരിശോധിക്കാനാകുന്നുണ്ടെന്നും ഉറപ്പാക്കുക. ലോക്കൽ പ്രവർത്തനവും നിങ്ങളുടെ Azure മോഡൽ വിന്യാസത്തെ വിളിക്കുന്നു; ഇത് ഓഫ്‌ലൈൻ അല്ലെങ്കിൽ സൗജന്യ പരിശോധനയല്ല. കൃത്രിമ പ്രോംപ്റ്റുകൾ ഉപയോഗിക്കുക; Inspector ഔട്ട്പുട്ടിൽ രഹസ്യങ്ങളോ സെൻസിറ്റീവ് ഡാറ്റയോ വെളിപ്പെടുന്നത് ഒഴിവാക്കുക.

#### 4. വിന്യസിച്ച് താരതമ്യം ചെയ്യുക

പൂർത്തിയാകുമ്പോൾ Ctrl+C ഉപയോഗിച്ച് ലോക്കൽ റൺ നിർത്തുക. റിമോട്ട് ഇൻവൊക്കേഷന് മുമ്പ്, പ്രോജക്റ്റിന്റെ [Application Insights കണക്ഷനും ട്രേസ് വായിക്കാനുള്ള ആക്സസും](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources#connect-application-insights-for-agent-tracing).

```bash
azd deploy
azd ai agent invoke "Explain one benefit of keeping agent deployment settings with application code."
```

കോഡ് വിന്യാസ മോഡിൽ, AZD സോഴ്‌സ് റിമോട്ട് Foundry ബിൽഡിനായി അപ്‌ലോഡ് ചെയ്യുന്നു; ഈ രീതിക്ക് ലോക്കൽ കണ്ടെയ്‌നർ ബിൽഡ് ആവശ്യമില്ല. വിന്യാസ ഔട്ട്പുട്ടിൽ പ്ലേഗ്രൗണ്ട്, എൻഡ്‌പോയിന്റ് ലിങ്കുകൾ ലഭിക്കും. വിന്യസിച്ച ഏജന്റിൽ നിന്ന് പ്രതികരണവും അതിന്റെ ക്ലൗഡ് ട്രേസും പരിശോധിക്കുക; Inspector-ലെ ലോക്കൽ ഇവന്റുകൾ മാത്രം ക്ലൗഡ് ട്രേസിംഗ് പ്രവർത്തിക്കുന്നു എന്ന് തെളിയിക്കുന്നില്ല.

തുടർന്നുള്ള മാറ്റങ്ങൾക്കായി, പിന്തുണയ്ക്കുന്ന ഹോസ്റ്റഡ്-ഏജന്റ് കോൺഫിഗറേഷൻ പരിശോധിക്കുക: `azd deploy --preview`. ലോഗുകൾ സ്ട്രീം ചെയ്യാൻ `azd ai agent monitor --follow`ഉപയോഗിക്കുക; സജ്ജീകരണ, ആക്സസ് പ്രശ്നങ്ങൾ കണ്ടെത്താൻ `azd ai agent doctor`ഉപയോഗിക്കുക. വിന്യാസ പ്രിവ്യൂ പൂർണ്ണമായ അടിസ്ഥാനസൗകര്യ അല്ലെങ്കിൽ സുരക്ഷാ അവലോകനമല്ല.

#### 5. ആവർത്തിക്കാവുന്ന ഗുണനിലവാര പരിശോധന ചേർക്കുക

സ്വതന്ത്രമായി പുറത്തിറക്കിയ evaluations എക്സ്റ്റൻഷൻ ഇൻസ്റ്റാൾ ചെയ്തശേഷം, കരട് പരിശോധനാ ആസ്തികൾ സൃഷ്ടിക്കുക:

```bash
azd ext install azure.ai.evaluations
azd ai eval generate
```

ഏജന്റിന്റെ ഉദ്ദേശിച്ച പെരുമാറ്റം വിവരിച്ച് തിരഞ്ഞെടുക്കുക **Dataset, evaluator**, തുടർന്ന് **ഓണാക്കുക**. മൂല്യനിർണ്ണയം കോൺഫിഗർ ചെയ്യുന്നതിനു മുമ്പ്, പിന്തുണയില്ലാത്ത ചോദ്യത്തിനുള്ള കേസ് ഉൾപ്പെടെ സൃഷ്ടിച്ച കേസുകളും ഗ്രേഡിംഗ് മാനദണ്ഡവും പരിശോധിച്ച് തിരുത്തുക:

```bash
azd ai eval init --name quality
```

അവലോകനം ചെയ്ത ഡാറ്റാസെറ്റും മാനദണ്ഡവും തിരഞ്ഞെടുക്കുകയും ജഡ്ജ് മോഡൽ വിന്യാസം ഉറപ്പാക്കുകയും ചെയ്യുക. പരിശോധിക്കുക `evals/azure.eval.yaml` യും അതിന്റെ മൂല്യനിർണ്ണയ സേവന റഫറൻസും `azure.yaml`, തുടർന്ന് ആസ്തികൾ രജിസ്റ്റർ ചെയ്ത് പ്രവർത്തിപ്പിക്കുക:

```bash
azd up
azd ai eval run start --eval quality
```

സ്കോറുകളും പരാജയപ്പെട്ടതോ പിശക് സംഭവിച്ചതോ ആയ കേസുകളും പരിശോധിക്കുക; മൂല്യനിർണ്ണയം പൂർത്തിയായെന്നത് ഗുണനിലവാരം ഉറപ്പായെന്നല്ല. സൃഷ്ടിക്കുന്നതിനും സ്കോർ ചെയ്യുന്നതിനും മോഡൽ ചെലവുകൾ വരും. സഹപ്രവർത്തകർക്ക് മാറ്റങ്ങൾ താരതമ്യം ചെയ്യാനായി രഹസ്യമല്ലാത്ത കോൺഫിഗറേഷനും ഡാറ്റാസെറ്റുകളും മാനദണ്ഡങ്ങളും കമ്മിറ്റ് ചെയ്യുക. `azd ai agent optimize` അനുയോജ്യമായ മൂല്യനിർണ്ണയം അടിസ്ഥാനമായി വീണ്ടും ഉപയോഗിക്കാം; എന്നാൽ ഒന്ന് വ്യക്തമായി വിന്യസിക്കുന്നതിന് മുമ്പ് സ്ഥാനാർത്ഥികളെ പരിശോധിക്കുക. കാണുക [ഗുണനിലവാര ഗേറ്റുകളും മൈഗ്രേഷനും](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) പഴയ പ്രോജക്റ്റുകൾക്കും CI-ക്കും.

#### 6. CI-യിൽ വർക്ക്ഫ്ലോ വീണ്ടും ഉപയോഗിക്കുക/CD

വിജയകരമായ `azd up`ശേഷം, `azd pipeline config` പ്രവർത്തിപ്പിച്ച് സൃഷ്ടിച്ച GitHub Actions അല്ലെങ്കിൽ Azure DevOps വർക്ക്ഫ്ലോ പരിശോധിക്കുക. റണ്ണറിൽ `microsoft.foundry` ഇൻസ്റ്റാൾ ചെയ്യുക; മൂല്യനിർണ്ണയം പ്രവർത്തിപ്പിക്കുകയാണെങ്കിൽ `azure.ai.evaluations` കൂടിയും ഇൻസ്റ്റാൾ ചെയ്യുക. സൃഷ്ടിച്ച ചെക്ക്ഔട്ട്, സൈൻ-ഇൻ, പരിസ്ഥിതി ക്രമീകരണങ്ങൾ നിലനിർത്തുക; ഇൻസ്റ്റാളേഷൻ മാത്രം പൈപ്പ്‌ലൈനിനെ ഓതന്റിക്കേറ്റ് ചെയ്യില്ല.

ഓരോ ഘട്ടത്തിനും പ്രത്യേകം AZD പരിസ്ഥിതി ഉപയോഗിക്കുക; പൈപ്പ്‌ലൈൻ ഐഡന്റിറ്റിക്ക് ആവശ്യമായ റിസോഴ്‌സ്, Foundry അനുമതികൾ നൽകുക; ക്രെഡൻഷ്യലുകൾ പൈപ്പ്‌ലൈൻ രഹസ്യങ്ങളിൽ സൂക്ഷിക്കുകയോ ഫെഡറേറ്റഡ് ഐഡന്റിറ്റി ഉപയോഗിക്കുകയോ ചെയ്യുക. മൂല്യനിർണ്ണയ ആസ്തികൾ കമ്മിറ്റ് ചെയ്ത്, റഫറൻസ് ചെയ്ത ഡാറ്റാസെറ്റുകൾ/ഇവാല്യൂവേറ്ററുകൾ എന്നിവ ആക്സസ് ചെയ്യാനാകുമെന്ന് ഐഡന്റിറ്റിക്ക് ഉറപ്പാക്കുക. കാണുക [കോഴ്‌സ് പൈപ്പ്‌ലൈൻ ഉദാഹരണവും](../chapter-08-production/production-ai-practices.md#cicd-pipeline-configuration) കൂടാതെ [Foundry CI/CD ഗൈഡും](https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli).

#### 7. ശ്രദ്ധാപൂർവം ക്ലീൻഅപ്പ് ചെയ്യുക

ഈ **പരിസ്ഥിതി സൃഷ്ടിച്ച പുതിയ പ്രോജക്റ്റാണെങ്കിൽ**, പട്ടികപ്പെടുത്തിയ ഉറവിടങ്ങൾ പരിശോധിക്കുക `azd down` സ്ഥിരീകരിക്കുന്നതിന് മുമ്പ്: ഇത് റിസോഴ്‌സ് ഗ്രൂപ്പും അതിലുള്ള എല്ലാം ഇല്ലാതാക്കും.

ഇതൊരു **വീണ്ടും ഉപയോഗിച്ച പ്രോജക്റ്റാണെങ്കിൽ**, `azd down` പ്രോജക്റ്റും ഹോസ്റ്റഡ് ഏജന്റും മറ്റ് ഉറവിടങ്ങളും നിലനിർത്തുന്നു. നിങ്ങൾക്കുള്ളതും ആവശ്യമില്ലാത്തതുമായ ഉറവിടങ്ങൾ മാത്രം നീക്കാൻ [ദ്രുതാരംഭത്തിലെ ക്ലീൻഅപ്പ് നിർദ്ദേശങ്ങൾ](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources)ഉപയോഗിക്കുക; ഒരു അഭ്യാസം ക്ലീൻഅപ്പ് ചെയ്യാൻ പങ്കിട്ട റിസോഴ്‌സ് ഗ്രൂപ്പ് ഇല്ലാതാക്കരുത്.

**പൂർത്തീകരണ പരിശോധന:** ലോക്കൽ, ക്ലൗഡ് പെരുമാറ്റം നിയന്ത്രിക്കുന്ന ക്രമീകരണങ്ങൾ വിശദീകരിക്കുക; ലോക്കലിലെയും വിന്യസിച്ചതിലെയും പ്രതികരണങ്ങൾ കാണിക്കുക; മൂല്യനിർണ്ണയ ഫലം പരിശോധിക്കുക; ക്ലീൻഅപ്പിന് ശേഷം ഏതെല്ലാം ഉറവിടങ്ങൾ ശേഷിക്കുമെന്ന് തിരിച്ചറിയുക.

### ഐച്ഛികം: Microsoft Foundry Skill ഉപയോഗിച്ച് സ്‌കാഫോൾഡ് ചെയ്യുക

നിങ്ങളുടെ കോഡിംഗ് ഏജന്റ് ഹോസ്റ്റിനായി [Microsoft Foundry Skill](https://learn.microsoft.com/azure/foundry/how-to/develop/use-microsoft-foundry-skill) ഇൻസ്റ്റാൾ ചെയ്ത്, വേറിട്ടൊരു ശൂന്യ ഫോൾഡർ തുറക്കുക. code deployment mode-ൽ അടിസ്ഥാന Python Agent Framework Responses API സാമ്പിൾ സ്‌കാഫോൾഡ് ചെയ്യാനും സൃഷ്ടിച്ച `azure.yaml`വിശദീകരിക്കാനും സബ്‌സ്‌ക്രിപ്ഷൻ, പ്രദേശം, പ്രോജക്റ്റ്, മോഡൽ വിന്യാസം എന്നിവ നിർദ്ദേശിക്കാനും അതിനോട് ആവശ്യപ്പെടുക. Azure ഉറവിടങ്ങൾ സൃഷ്ടിക്കുന്നതിന് മുമ്പ് **അനുമതി നിർബന്ധമാക്കുക**, ഒരു ലോക്കൽ പരിശോധന നടത്താൻ ആവശ്യപ്പെടുക; വിന്യാസത്തിന് മുമ്പ് നിർത്തുക. അതിന്റെ ഔട്ട്പുട്ട് പരിശോധിച്ച് തയ്യാറാകുമ്പോൾ മാത്രം മുകളിലെ വിന്യാസ ഘട്ടങ്ങളുമായി തുടരുക.

നിലവിലുള്ള പ്രോജക്റ്റുകൾക്കായി, `--template`/`-t` ഒഴിവാക്കപ്പെട്ട `--manifest`/`-m` എന്നെഴുതുന്ന രീതിക്ക് പകരമാകുന്നു; ഫ്ലാഗ് മാറ്റുന്നത് പഴയ manifests-നെയോ nested agent configuration-നെയോ മൈഗ്രേറ്റ് ചെയ്യില്ല. കാണുക [AI CLI റഫറൻസ്](../chapter-08-production/production-ai-practices.md#initializing-agent-projects-with-azd-ai-agent-init).

### ഒറ്റ കമാൻഡ് വിന്യസിക്കൽ

```bash
# Deploy everything with one command
azd up

# Or deploy incrementally
azd provision  # Infrastructure only
azd deploy     # Application only

# For long-running AI app deployments in azd 1.23.11+
azd deploy --timeout 1800
```

### പരിസ്ഥിതി-നിർദ്ദിഷ്ട വിന്യസിക്കലുകൾ

```bash
# Development environment
azd env new development
azd env set AZURE_LOCATION eastus
azd env set ENVIRONMENT_TYPE dev
azd up

# Production environment
azd env new production
azd env set AZURE_LOCATION westus2
azd env set ENVIRONMENT_TYPE prod
azd env set AZURE_OPENAI_CAPACITY 100
azd up
```

## നിരീക്ഷണവും ദൃശ്യവൽക്കരണവും

### Application Insights സംയോജനം

```bicep
// Application Insights for AI application monitoring
resource applicationInsights 'Microsoft.Insights/components@2020-02-02' = {
  name: applicationInsightsName
  location: location
  kind: 'web'
  properties: {
    Application_Type: 'web'
    WorkspaceResourceId: logAnalyticsWorkspace.id
  }
}

// Custom metrics for AI operations
```

ഇത് telemetry instrumentation അല്ല, ഒരു Insights റിസോഴ്‌സാണ് സജ്ജമാക്കുന്നത്. നിങ്ങളുടെ ആപ്പ് outbound model-call spans പുറപ്പെടുവിച്ചുതുടങ്ങിയാൽ, Application Insights Logs-ൽ ഈ ഉദാഹരണ query പ്രവർത്തിപ്പിക്കുക (നിങ്ങളുടെ യഥാർത്ഥ span പേരുകൾക്ക് അനുയോജ്യമായി ഫിൽട്ടർ മാറ്റുക):

```kusto
dependencies
| where target contains "openai"
| summarize RequestCount = count(), AvgDuration = avg(duration),
    SuccessRate = countif(success == true) * 100.0 / count()
  by bin(timestamp, 5m)
```

### ചെലവ് നിരീക്ഷണം

```bicep
// Supply the first day of the current UTC month, e.g. 2026-11-01T00:00:00Z.
param budgetStartDate string

// Budget alert for AI services
resource budget 'Microsoft.Consumption/budgets@2024-08-01' = {
  name: 'ai-services-budget'
  properties: {
    timePeriod: {
      startDate: budgetStartDate
    }
    timeGrain: 'Monthly'
    amount: 500
    category: 'Cost'
    notifications: {
      notification1: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 80
        contactEmails: [
          'admin@company.com'
        ]
      }
    }
  }
}
```

യഥാർത്ഥ സ്വീകർത്താവിനെ ഉപയോഗിക്കുകയും billing-scope അനുമതികൾ പരിശോധിക്കുകയും ചെയ്യുക. ബജറ്റ് അലേർട്ടുകൾ അയയ്ക്കും; അത് ചെലവിനുള്ള പരിധിയല്ല.

## 🔐 സുരക്ഷാ മികച്ച രീതികൾ

### Managed Identity കോൺഫിഗറേഷൻ

```bicep
// Managed identity for the web application
resource webAppIdentity 'Microsoft.ManagedIdentity/userAssignedIdentities@2023-01-31' = {
  name: '${appName}-identity'
  location: location
}

// Assign OpenAI User role
resource openAIRoleAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  scope: openAIAccount
  name: guid(openAIAccount.id, webAppIdentity.id, 'Cognitive Services OpenAI User')
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '5e0bd9bd-7b93-4f28-af87-19fc36ad61bd')
    principalId: webAppIdentity.properties.principalId
    principalType: 'ServicePrincipal'
  }
}
```

### നെറ്റ്‌വർക്ക് സുരക്ഷ

ഈ endpoint-നൊപ്പം ഒരു private DNS zone-ഉം ആവശ്യമാണ്/group, VNet ലിങ്കുകൾ, ആപ്ലിക്കേഷന്റെ VNet കണക്റ്റിവിറ്റി, വ്യക്തമായി നിർവചിച്ച public-access നയം എന്നിവയും വേണം. ഒരു private endpoint മാത്രം സൃഷ്ടിക്കുന്നത് public access പ്രവർത്തനരഹിതമാക്കില്ല.

```bicep
// Private endpoints for AI services
resource openAIPrivateEndpoint 'Microsoft.Network/privateEndpoints@2023-04-01' = {
  name: '${openAIAccountName}-pe'
  location: location
  properties: {
    subnet: {
      id: virtualNetwork.properties.subnets[0].id
    }
    privateLinkServiceConnections: [
      {
        name: 'openai-connection'
        properties: {
          privateLinkServiceId: openAIAccount.id
          groupIds: ['account']
        }
      }
    ]
  }
}
```

## പ്രകടന മെച്ചപ്പെടുത്തൽ

### കാഷിംഗ് തന്ത്രങ്ങൾ

```yaml
# azure.yaml - Redis cache integration
services:
  api:
    project: ./api
    host: containerapp
    env:
      REDIS_CONNECTION_STRING: ${REDIS_CONNECTION_STRING}
      CACHE_TTL: "3600"
```

```bicep
// Existing Azure Cache for Redis example; use Azure Managed Redis for new designs.
resource redisCache 'Microsoft.Cache/redis@2023-04-01' = {
  name: redisCacheName
  location: location
  properties: {
    sku: {
      name: 'Basic'
      family: 'C'
      capacity: 1
    }
    enableNonSslPort: false
    minimumTlsVersion: '1.2'
  }
}
```

Azure Cache for Redis Basic/Standard/Premium നിർത്തലാക്കാനുള്ള [പാതയിലാണ്](https://learn.microsoft.com/azure/azure-cache-for-redis/retirement-faq); പുതിയ വിന്യസിക്കലുകൾക്ക് Azure Managed Redis ഉപയോഗിക്കുകയും അതിന്റെ നിലവിലെ template പിന്തുടരുകയും ചെയ്യുക/authentication മാർഗ്ഗനിർദ്ദേശം. കാഷ് ചെയ്ത AI പ്രതികരണങ്ങൾ authorization, model/നിർദ്ദേശങ്ങൾ, ഡാറ്റാ പതിപ്പ് എന്നിവയുടെ അടിസ്ഥാനത്തിൽ പരിധിയിടുകയും കാലാവധി നിശ്ചയിക്കുകയും ചെയ്യുക; query text മാത്രം ഉപയോഗിച്ച് സ്വകാര്യ പ്രതികരണങ്ങൾ ഒരിക്കലും പങ്കിടരുത്.

### ഓട്ടോ-സ്കെയിലിംഗ് കോൺഫിഗറേഷൻ

**ഭാഗിക റിസോഴ്‌സ്:** ഈ scale/ingress ക്രമീകരണങ്ങൾ managed environment, container image, resource limits എന്നിവയുള്ള ഒരു പൂർണ്ണ Container App-ലേക്ക് ലയിപ്പിക്കുക. കൂടുതൽ replicas ലഭിക്കുന്നത് model quota വർധിപ്പിക്കില്ല.

```bicep
// Container App with auto-scaling
resource containerApp 'Microsoft.App/containerApps@2023-05-01' = {
  name: containerAppName
  location: location
  properties: {
    configuration: {
      ingress: {
        external: true
        targetPort: 8000
      }
    }
    template: {
      scale: {
        minReplicas: 1
        maxReplicas: 10
        rules: [
          {
            name: 'http-scaling'
            http: {
              metadata: {
                concurrentRequests: '30'
              }
            }
          }
        ]
      }
    }
  }
}
```

## സാധാരണ പ്രശ്നങ്ങൾ പരിഹരിക്കൽ

### പ്രശ്നം 1: OpenAI ക്വോട്ട കഴിഞ്ഞു

**ലക്ഷണങ്ങൾ:**
- ക്വോട്ട പിശകുകളോടെ വിന്യസിക്കൽ പരാജയപ്പെടുന്നു
- ആപ്ലിക്കേഷൻ ലോഗുകളിൽ 429 പിശകുകൾ

**പരിഹാരങ്ങൾ:**
```bash
# Check current quota usage
az cognitiveservices usage list --location eastus

# Try a different region in a NEW disposable environment, not by moving resources
azd env new quota-region-test
azd env set AZURE_LOCATION westus2
azd up

# Alternative: select the ORIGINAL environment before reducing its capacity
# azd env select <original-environment>
azd env set AZURE_OPENAI_CAPACITY 10
azd provision
```

മുകളിലെ capacity വേരിയബിൾ അത് ഉപയോഗിക്കുന്ന രീതിയിൽ ബന്ധിപ്പിച്ചിട്ടുള്ള ഇഷ്ടാനുസൃത template-ന് മാത്രമാണ് ബാധകം. RAG സാമ്പിളിനായി, ഉപയോഗിക്കുക `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY`. നിലവിലുള്ള `AZURE_LOCATION` റിസോഴ്‌സുകൾ അവിടെയിരിക്കെ മാറ്റാൻ ഇത് ഉപയോഗിക്കരുത്; പുതിയ മേഖലയ്ക്കായി വേറെ environment സൃഷ്ടിച്ച് മൈഗ്രേഷനും/ശുചീകരണവും ആസൂത്രണം ചെയ്യുക.

### പ്രശ്നം 2: പ്രാമാണീകരണ പരാജയങ്ങൾ

**ലക്ഷണങ്ങൾ:**
- 401/AI സേവനങ്ങൾ വിളിക്കുമ്പോൾ 403 പിശകുകൾ
- "പ്രവേശനം അനുവദിച്ചില്ല" എന്ന സന്ദേശങ്ങൾ

**പരിഹാരങ്ങൾ:**
```bash
# Verify role assignments
az role assignment list --scope /subscriptions/YOUR_SUB/resourceGroups/YOUR_RG

# Check managed identity configuration
az containerapp identity show --name YOUR_APP --resource-group YOUR_RG

# Validate Key Vault access
az keyvault secret show --vault-name YOUR_KV --name openai-api-key --query id -o tsv
```

### പ്രശ്നം 3: മോഡൽ വിന്യസിക്കൽ പ്രശ്നങ്ങൾ

**ലക്ഷണങ്ങൾ:**
- വിന്യസിക്കലിൽ മോഡലുകൾ ലഭ്യമല്ല
- നിർദ്ദിഷ്ട മോഡൽ പതിപ്പുകൾ പരാജയപ്പെടുന്നു

**പരിഹാരങ്ങൾ:**
```bash
# List available models by region
az cognitiveservices model list --location eastus

# Update model version in bicep template
# Check model capacity requirements
```

## ഉദാഹരണ ടെംപ്ലേറ്റുകൾ

ഇവ പരസ്പരം പകരം ഉപയോഗിക്കാവുന്നവയാണ്; തുടർച്ചയായി പ്രവർത്തിപ്പിക്കേണ്ട കമാൻഡുകളല്ല. ഓരോന്നും വേറൊരു ശൂന്യ ഡയറക്ടറിയിൽ ആരംഭിക്കുക. വ്യക്തമായി നൽകിയ `.` destination നിലവിലെ ഡയറക്ടറിയിൽ initialization നടത്തും; അല്ലെങ്കിൽ നിങ്ങളുടെ shell-ന്റെ working directory മാറ്റാതെ, നിലവിലെ AZD template-ന്റെ പേരിലുള്ള child directory സൃഷ്ടിച്ചേക്കാം.

### RAG ചാറ്റ് ആപ്ലിക്കേഷൻ (Python)

**റിപ്പോസിറ്ററി**: [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo)

**സേവനങ്ങൾ**: Azure OpenAI + Azure AI Search + Azure Container Apps + Azure Blob Storage

**വിവരണം**: നിങ്ങളുടെ ഡോക്യുമെന്റുകളെക്കുറിച്ചുള്ള ചോദ്യങ്ങൾക്ക് Azure AI Search retrieval ഉപയോഗിക്കുന്ന RAG ചാറ്റ് റഫറൻസ് ആപ്ലിക്കേഷൻ. ഉപയോഗിക്കുന്നതിന് മുമ്പ് നിലവിലെ സാമ്പിളിൽ പിന്തുണയ്ക്കുന്ന മോഡലുകൾ, ഐച്ഛിക സവിശേഷതകൾ, ചെലവ് മാർഗ്ഗനിർദ്ദേശം, പ്രൊഡക്ഷൻ-സജ്ജമാക്കൽ എന്നിവ പരിശോധിക്കുക; ഒരു സാമ്പിൾ വിന്യസിച്ചതുകൊണ്ട് ആപ്ലിക്കേഷൻ പ്രൊഡക്ഷൻ-സജ്ജമാകില്ല.

**ദ്രുതാരംഭം**:
```bash
azd init --template azure-search-openai-demo .
azd up
```

### RAG ചാറ്റ് ആപ്ലിക്കേഷൻ (.NET)

**റിപ്പോസിറ്ററി**: [azure-search-openai-demo-csharp](https://github.com/Azure-Samples/azure-search-openai-demo-csharp)

**സേവനങ്ങൾ**: Azure OpenAI + Azure AI Search + Azure Container Apps + Semantic Kernel

**വിവരണം**: .NET/C# Python RAG ചാറ്റ് സാമ്പിളിന് തുല്യമായ പതിപ്പ്. ASP.NET Core Minimal API-യും Blazor WebAssembly frontend-ഉം ഉപയോഗിച്ച് നിർമ്മിച്ചത്. വോയ്സ് ചാറ്റ്, GPT-4o-mini vision പിന്തുണ, കൂടാതെ അനുബന്ധ .NET MAUI Blazor Hybrid desktop/മൊബൈൽ ക്ലയന്റ് എന്നിവ ഉൾപ്പെടുന്നു.

**ദ്രുതാരംഭം**:
```bash
azd init --template azure-search-openai-demo-csharp .
azd up
```

### RAG ചാറ്റ് ആപ്ലിക്കേഷൻ (Java)

**റിപ്പോസിറ്ററി**: [azure-search-openai-demo-java](https://github.com/Azure-Samples/azure-search-openai-demo-java)

**സേവനങ്ങൾ**: Azure OpenAI + Azure AI Search + Azure Container Apps / AKS + Langchain4J + Azure Cosmos DB

**വിവരണം**: AI orchestration-നായി Langchain4J ഉപയോഗിക്കുന്ന RAG ചാറ്റ് സാമ്പിളിന്റെ Java പതിപ്പ്. മൈക്രോസർവീസ് event-driven ആർക്കിടെക്ചർ, ഒന്നിലധികം തിരയൽ തന്ത്രങ്ങൾ (text, vector, hybrid)എന്നിവയും, Azure Document Intelligence ഉപയോഗിച്ചുള്ള ഡോക്യുമെന്റ് അപ്‌ലോഡും, Azure Container Apps അല്ലെങ്കിൽ Azure Kubernetes Service-ലുള്ള വിന്യസിക്കലും പിന്തുണയ്ക്കുന്നു.

**ദ്രുതാരംഭം**:
```bash
azd init --template azure-search-openai-demo-java .
azd up
```

### Microsoft Foundry ഉപയോഗിച്ചുള്ള എന്റർപ്രൈസ് റീട്ടെയിൽ കോപൈലറ്റ്

**റിപ്പോസിറ്ററി**: [contoso-chat](https://github.com/Azure-Samples/contoso-chat)

**സേവനങ്ങൾ**: Azure OpenAI + Microsoft Foundry + Prompty + Azure AI Search + Azure Container Apps + Azure Cosmos DB

**വിവരണം**: Microsoft Foundry, Prompty എന്നിവ ഉപയോഗിച്ചുള്ള സമഗ്രമായ റീട്ടെയിൽ RAG കോപൈലറ്റ്. ഉൽപ്പന്ന കാറ്റലോഗിലെയും ഉപഭോക്തൃ ഓർഡർ ഡാറ്റയിലെയും വിവരങ്ങൾ അടിസ്ഥാനമാക്കി മറുപടി നൽകുന്ന Contoso Outdoor റീട്ടെയിലർ ചാറ്റ്ബോട്ട്. പൂർണ്ണ GenAIOps പ്രവർത്തനക്രമം കാണിക്കുന്നു — Prompty ഉപയോഗിച്ച് മാതൃക സൃഷ്ടിക്കുക, AI-സഹായമുള്ള evaluators ഉപയോഗിച്ച് വിലയിരുത്തുക, AZD വഴി Container Apps-ലേക്ക് വിന്യസിക്കുക.

**ദ്രുതാരംഭം**:
```bash
azd init --template contoso-chat .
azd up
```

### ക്രിയേറ്റീവ് റൈറ്റിംഗ് മൾട്ടി-ഏജന്റ് ആപ്ലിക്കേഷൻ

**റിപ്പോസിറ്ററി**: [contoso-creative-writer](https://github.com/Azure-Samples/contoso-creative-writer)

**സേവനങ്ങൾ**: Azure OpenAI + Azure AI Agent Service + Bing Grounding + Azure AI Search + Azure Container Apps

**വിവരണം**: Prompty ഉപയോഗിച്ചുള്ള AI agent orchestration കാണിക്കുന്ന മൾട്ടി-ഏജന്റ് സാമ്പിൾ. ഒരു ഗവേഷണ ഏജന്റ് ഉപയോഗിക്കുന്നു (Azure AI Agent Service-ലെ Bing Grounding), ഒരു ഉൽപ്പന്ന ഏജന്റ് (Azure AI Search), ലേഖനങ്ങൾ സഹകരിച്ച് ഗവേഷണാധിഷ്ഠിതമായി തയ്യാറാക്കുന്ന ഒരു എഴുത്തുകാരൻ ഏജന്റും ഒരു എഡിറ്റർ ഏജന്റും. GitHub Actions-ൽ വിലയിരുത്തലോടുകൂടിയ CI/CD ഉൾപ്പെടുന്നു.

**ദ്രുതാരംഭം**:
```bash
azd init --template contoso-creative-writer .
azd up
```

### സെർവർലെസ് RAG ചാറ്റ് (JavaScript/TypeScript)

**റിപ്പോസിറ്ററി**: [serverless-chat-langchainjs](https://github.com/Azure-Samples/serverless-chat-langchainjs)

**സേവനങ്ങൾ**: Azure OpenAI + Azure Functions + Azure Static Web Apps + Azure Cosmos DB for NoSQL + LangChain.js

**വിവരണം**: API-ക്കായി Azure Functions-ഉം ഹോസ്റ്റിംഗിനായി Azure Static Web Apps-ഉം ഉപയോഗിക്കുന്ന, LangChain.js അടിസ്ഥാനമാക്കിയുള്ള പൂർണ്ണമായും serverless RAG ചാറ്റ്ബോട്ട്. Azure Cosmos DB-യെ vector store ആയും ചാറ്റ് ചരിത്ര ഡാറ്റാബേസായും ഉപയോഗിക്കുന്നു. ചെലവില്ലാത്ത പരീക്ഷണത്തിനായി Ollama ഉപയോഗിച്ചുള്ള പ്രാദേശിക വികസനത്തെ പിന്തുണയ്ക്കുന്നു.

**ദ്രുതാരംഭം**:
```bash
azd init --template serverless-chat-langchainjs .
azd up
```

### നിങ്ങളുടെ ഡാറ്റയോടൊപ്പമുള്ള ചാറ്റ് സൊല്യൂഷൻ ആക്സിലറേറ്റർ

**റിപ്പോസിറ്ററി**: [chat-with-your-data-solution-accelerator](https://github.com/Azure-Samples/chat-with-your-data-solution-accelerator)

**സേവനങ്ങൾ**: Microsoft Foundry + Azure Container Apps (വെബ്/API/ഡാറ്റ ഉൾപ്പെടുത്തൽ) + Cosmos DB ഉപയോഗിച്ചുള്ള Azure AI Search, അല്ലെങ്കിൽ pgvector ഉപയോഗിച്ചുള്ള PostgreSQL

**വിവരണം**: ഉദ്ധരണികളോടുകൂടിയ, ഡോക്യുമെന്റുകളെ അടിസ്ഥാനമാക്കിയുള്ള ചാറ്റ് ആക്സിലറേറ്റർ. നിലവിലെ സാമ്പിൾ React frontend, FastAPI backend, Functions ingestion worker എന്നിവ Container Apps-ൽ ഹോസ്റ്റ് ചെയ്യുന്നു; orchestrator ഓപ്ഷനുകൾ Agent Framework, LangGraph എന്നിവയാണ്. ഡാറ്റാബേസ്/retrieval ഓപ്ഷനുകൾ വിന്യസിക്കുമ്പോൾ തിരഞ്ഞെടുക്കുന്നു. ഇത് ആരംഭിക്കാനുള്ള മാതൃകയാണ്, പൂർണ്ണമായി സജ്ജമായ പ്രൊഡക്ഷൻ സിസ്റ്റമല്ല; പഴയ App Service, Semantic Kernel, അല്ലെങ്കിൽ Prompt Flow പതിപ്പുകളാണ് നിലവിലെ ഡിഫോൾട്ട് എന്ന് കരുതരുത്.

**ദ്രുതാരംഭം**:
```bash
azd init --template chat-with-your-data-solution-accelerator .
azd up
```

### AI യാത്രാ ഏജന്റുകൾ — മൾട്ടി-ഏജന്റ് MCP ഓർക്കസ്ട്രേഷൻ

**റിപ്പോസിറ്ററി**: [azure-ai-travel-agents](https://github.com/Azure-Samples/azure-ai-travel-agents)

**സേവനങ്ങൾ**: Azure OpenAI + Microsoft Foundry + Azure Container Apps + MCP Servers (.NET, Python, Java, TypeScript)

**വിവരണം**: മൂന്ന് ഫ്രെയിംവർക്കുകൾ ഉപയോഗിച്ചുള്ള മൾട്ടി-ഏജന്റ് AI orchestration-നുള്ള റഫറൻസ് ആപ്ലിക്കേഷൻ (LangChain.js, LlamaIndex.TS, Microsoft Agent Framework)എന്നിവ. ഇതിൽ MCP (Model Context Protocol) സെർവറുകൾ നാല് ഭാഷകളിൽ ഉൾപ്പെടുന്നു; OpenTelemetry നിരീക്ഷണത്തോടെ serverless Azure Container Apps ആയി വിന്യസിക്കുന്നു.

**ദ്രുതാരംഭം**:
```bash
azd init --template azure-ai-travel-agents .
azd up
```

> **കൂടുതൽ ടെംപ്ലേറ്റുകൾ പര്യവേക്ഷണം ചെയ്യുക**: സന്ദർശിക്കുക [Awesome AZD AI Template Gallery](https://azure.github.io/awesome-azd/?tags=ai) വിവിധ ഭാഷകളിലും സാഹചര്യങ്ങളിലുമുള്ള നിലവിൽ ലഭ്യമായ ടെംപ്ലേറ്റുകൾക്കായി. ലിങ്ക് ചെയ്തിരിക്കുന്ന ഓരോ ഉദാഹരണവും ഈ കോഴ്‌സിനൊപ്പം നൽകിയ പ്രാദേശിക ഉദാഹരണമല്ല, ഒരു ബാഹ്യ റിപ്പോസിറ്ററിയാണ്; വിന്യസിക്കുന്നതിന് മുമ്പ് അതിന്റെ നിലവിലെ മുൻവ്യവസ്ഥകളും പ്രൊഡക്ഷൻ മാർഗ്ഗനിർദ്ദേശവും പരിശോധിക്കുക.

## അടുത്ത ഘട്ടങ്ങൾ

1. **ഉദാഹരണങ്ങൾ പരീക്ഷിക്കുക**: നിങ്ങളുടെ ഉപയോഗസാഹചര്യത്തിന് അനുയോജ്യമായ മുൻകൂട്ടി നിർമ്മിച്ച ടെംപ്ലേറ്റിൽ ആരംഭിക്കുക
2. **നിങ്ങളുടെ ആവശ്യങ്ങൾക്കനുസരിച്ച് ഇഷ്ടാനുസൃതമാക്കുക**: അടിസ്ഥാന സൗകര്യവും ആപ്ലിക്കേഷൻ കോഡും മാറ്റുക
3. **നിരീക്ഷണം ചേർക്കുക**: സമഗ്രമായ ദൃശ്യവൽക്കരണം നടപ്പിലാക്കുക
4. **ചെലവ് ഒപ്റ്റിമൈസ് ചെയ്യുക**: നിങ്ങളുടെ ബജറ്റിനനുസരിച്ച് കോൺഫിഗറേഷനുകൾ ക്രമീകരിക്കുക
5. **നിങ്ങളുടെ വിന്യസിക്കൽ സുരക്ഷിതമാക്കുക**: എന്റർപ്രൈസ് സുരക്ഷാ മാതൃകകൾ നടപ്പിലാക്കുക
6. **പ്രൊഡക്ഷനിലേക്ക് സ്കെയിൽ ചെയ്യുക**: മൾട്ടി-റീജിയൻ, ഉയർന്ന ലഭ്യതാ സവിശേഷതകൾ ചേർക്കുക

## 🎯 പ്രായോഗിക പരിശീലനങ്ങൾ

### പരിശീലനം 1: Microsoft Foundry Models ചാറ്റ് ആപ്പ് വിന്യസിക്കുക (30 മിനിറ്റ്)
**ലക്ഷ്യം**: ഒരു AI ചാറ്റ് റഫറൻസ് ആപ്ലിക്കേഷൻ വിന്യസിച്ച് പരീക്ഷിക്കുക

```bash
# Initialize template
mkdir ai-chat-demo && cd ai-chat-demo
azd init --template azure-search-openai-demo .

# Set environment variables
azd env set AZURE_LOCATION eastus2
azd env set AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY 30

# Deploy
azd up

# Test the application
azd show
# Open the web endpoint shown; do not assume a service name/JSON shape.

# Monitor AI operations
azd monitor

# Review the listed resources and confirm cleanup
azd down
```

**വിജയ മാനദണ്ഡങ്ങൾ:**
- [ ] ക്വോട്ട പിശകുകളില്ലാതെ വിന്യസിക്കൽ പൂർത്തിയാകുന്നു
- [ ] ബ്രൗസറിൽ ചാറ്റ് ഇന്റർഫേസ് തുറക്കാനാകുന്നു
- [ ] ചോദ്യങ്ങൾ ചോദിച്ച് AI-യിൽ നിന്നുള്ള മറുപടികൾ ലഭിക്കുന്നു
- [ ] Application Insights-ൽ telemetry ഡാറ്റ കാണുന്നു
- [ ] റിസോഴ്‌സുകൾ വിജയകരമായി നീക്കം ചെയ്തു

**ചെലവ്:** വിന്യസിക്കുന്നതിന് മുമ്പ് സാമ്പിളിന്റെ നിലവിലെ ചെലവ് മാർഗ്ഗനിർദ്ദേശവും തിരഞ്ഞെടുത്ത SKU-കളും പരിശോധിക്കുക. റിസോഴ്‌സുകൾ ഇല്ലാതാക്കുന്നതുവരെ ബില്ലിംഗ് തുടരും; എല്ലാ കോൺഫിഗറേഷനുകൾക്കും 30 മിനിറ്റിന്റെ നിശ്ചിത ചെലവ് കണക്കില്ല.

### പരിശീലനം 2: മൾട്ടി-മോഡൽ വിന്യസിക്കൽ കോൺഫിഗർ ചെയ്യുക (45 മിനിറ്റ്)
**ലക്ഷ്യം**: വ്യത്യസ്ത കോൺഫിഗറേഷനുകളോടെ ഒന്നിലധികം AI മോഡലുകൾ വിന്യസിക്കുക

**ആരംഭിക്കേണ്ട സ്ഥിതി:** നിലവിലുള്ള Azure OpenAI അക്കൗണ്ടും ഈ ഫയൽ വിളിക്കാനാകുന്ന AZD resource-group module-ഉം. നിങ്ങളുടെ എഡിറ്റർ ഉപയോഗിച്ച് താഴെപ്പറയുന്ന ഉള്ളടക്കത്തോടെ സൃഷ്ടിക്കുക `infra/ai-models.bicep` ഇത് `infra/`.

```bicep
param openAiAccountName string

resource openAi 'Microsoft.CognitiveServices/accounts@2023-05-01' existing = {
  name: openAiAccountName
}

// gpt-4.1-mini for general chat
resource gpt4omini 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAi
  name: 'gpt-4.1-mini'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'gpt-4.1-mini'
      version: '2025-04-14'
    }
  }
  sku: {
    name: 'Standard'
    capacity: 30
  }
}

// Text embedding for search
resource embedding 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAi
  name: 'text-embedding-3-large'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'text-embedding-3-large'
      version: '1'
    }
  }
  sku: {
    name: 'Standard'
    capacity: 50
  }
  dependsOn: [gpt4omini]
}
```

അക്കൗണ്ടിന്റെ ഉടമസ്ഥതയിലുള്ള resource-group-scoped module-ൽ നിന്ന് ഒരു module invocation ചേർക്കുക (നിങ്ങളുടെ യഥാർത്ഥ അക്കൗണ്ടിന് അനുസരിച്ച് symbol പേര് മാറ്റുക):

```bicep
module additionalModels 'ai-models.bicep' = {
  name: 'additional-models'
  params: {
    openAiAccountName: openAIAccount.name
  }
}
```

രണ്ട് modules-ലും ഒരേ deployments നിർവചിക്കരുത്. AZD entry point subscription-scoped ആണെങ്കിൽ, ഇതിനെ അതിന്റെ resource-group-scoped child module-ൽ നിന്ന് വിളിച്ച് relative path ക്രമീകരിക്കുക. ഉൾക്കൊള്ളുന്ന ആ module നിർമ്മിച്ച ശേഷം `az bicep build --file <path-to-containing-module>`, തുടർന്ന്:

```bash
azd provision
az cognitiveservices account deployment list \
  --name YOUR_OPENAI_ACCOUNT --resource-group YOUR_RG \
  --query "[].{deployment:name,model:properties.model.name,version:properties.model.version,capacity:sku.capacity}" -o table
```

**വിജയ മാനദണ്ഡങ്ങൾ:**
- [ ] ഒന്നിലധികം മോഡലുകൾ വിജയകരമായി വിന്യസിച്ചു
- [ ] വ്യത്യസ്ത capacity ക്രമീകരണങ്ങൾ പ്രയോഗിച്ചു
- [ ] API വഴി മോഡലുകൾ ലഭ്യമാകുന്നു
- [ ] ആപ്ലിക്കേഷനിൽ നിന്ന് രണ്ട് മോഡലുകളും വിളിക്കാനാകുന്നു

### പരിശീലനം 3: ചെലവ് നിരീക്ഷണം നടപ്പിലാക്കുക (20 മിനിറ്റ്)
**ലക്ഷ്യം**: ബജറ്റ് അലേർട്ടുകളും ചെലവ് ട്രാക്കിംഗും സജ്ജമാക്കുക

**ആരംഭിക്കേണ്ട സ്ഥിതി:** മുകളിലെ budget pattern-ഉം resource-group-scoped infrastructure module-ഉം. നിങ്ങളുടെ എഡിറ്റർ ഉപയോഗിച്ച് ഈ റിസോഴ്‌സ് ചേർക്കുക; നൽകുക `budgetStartDate` നിങ്ങളുടെ parameter mapping-ൽ നിന്ന് (ഇതിനകം പ്രഖ്യാപിച്ചിട്ടുണ്ടെങ്കിൽ parameter വീണ്ടും ചേർക്കരുത്). സ്വീകർത്താവിനെ മാറ്റി ബജറ്റ് എഴുതാനുള്ള അനുമതിയുണ്ടെന്ന് ഉറപ്പാക്കുക.

```bicep
param budgetStartDate string
resource budget 'Microsoft.Consumption/budgets@2024-08-01' = {
  name: 'ai-monthly-budget'
  properties: {
    timePeriod: {
      startDate: budgetStartDate
    }
    timeGrain: 'Monthly'
    amount: 200
    category: 'Cost'
    notifications: {
      notification1: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 80
        contactEmails: ['your-email@example.com']
      }
      notification2: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 100
        contactEmails: ['your-email@example.com']
      }
    }
  }
}
```

```bash
# Deploy budget alert
azd provision

# Verify the budget at its resource-group scope
az rest --method get \
  --url "https://management.azure.com/subscriptions/YOUR_SUB/resourceGroups/YOUR_RG/providers/Microsoft.Consumption/budgets/ai-monthly-budget?api-version=2024-08-01"
```

പ്രതീക്ഷിക്കുന്നത്: പ്രതികരണത്തിൽ `amount: 200`, രണ്ട് പരിധികളും നിങ്ങളുടെ സ്വീകർത്താവും ഉണ്ടാകും. യഥാർത്ഥ ചാർജുകൾക്കായി പോർട്ടലിലെ Cost Management പരിശോധിക്കുക; ചെലവ് ഡാറ്റ വൈകിയാണ് ലഭിക്കുന്നത്, ചെറിയ പരിശീലനത്തിനിടെ അലേർട്ട് വരണമെന്നില്ല.

**വിജയ മാനദണ്ഡങ്ങൾ:**
- [ ] Azure-ൽ ബജറ്റ് അലേർട്ട് സൃഷ്ടിച്ചു
- [ ] ഇമെയിൽ അറിയിപ്പുകൾ കോൺഫിഗർ ചെയ്തു
- [ ] Azure Portal-ൽ ചെലവ് ഡാറ്റ കാണാനാകുന്നു
- [ ] ബജറ്റ് പരിധികൾ അനുയോജ്യമായി സജ്ജമാക്കി

## 💡 പതിവായി ചോദിക്കുന്ന ചോദ്യങ്ങൾ

<details>
<summary><strong>വികസനത്തിനിടെ Microsoft Foundry Models ചെലവ് എങ്ങനെ കുറയ്ക്കാം?</strong></summary>

1. **വിലനിർണ്ണയം പരിശോധിക്കുക**: Azure OpenAI മോഡലുകൾക്ക് എല്ലാവർക്കും ലഭിക്കുന്ന പ്രതിമാസ 50,000-token സൗജന്യ അലവൻസ് എന്നൊന്നില്ല
2. **ശരിയായ ശേഷി തിരഞ്ഞെടുക്കുക**: Capacity `10` ഈ Standard text മോഡലുകൾക്ക് സാധാരണയായി 10 TPM അല്ല, 10,000 TPM ആണ് സൂചിപ്പിക്കുന്നത്. ഈ rate limit കുറച്ചാൽ ഓരോ token-ന്റെയും വില കുറയില്ല
3. **azd down ഉപയോഗിക്കുക**: വികസനം സജീവമായി നടക്കാത്തപ്പോൾ താൽക്കാലിക റിസോഴ്‌സുകൾ ഇല്ലാതാക്കുക (ഇത് deallocation അല്ല)
4. **പ്രതികരണങ്ങൾ കാഷ് ചെയ്യുക**: ആവർത്തിക്കുന്ന ചോദ്യങ്ങൾക്കായി Redis cache നടപ്പിലാക്കുക
5. **Prompt Engineering ഉപയോഗിക്കുക**: കാര്യക്ഷമമായ prompts ഉപയോഗിച്ച് token ഉപയോഗം കുറയ്ക്കുക

```bash
# Development configuration
azd env set AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY 10
azd provision
# Caching requires application code and infrastructure; no universal AZD toggle.
```
</details>

<details>
<summary><strong>Microsoft Foundry Models-നും OpenAI API-ക്കും തമ്മിലുള്ള വ്യത്യാസം എന്താണ്?</strong></summary>

**Microsoft Foundry Models**:
- എന്റർപ്രൈസ് സുരക്ഷയും അനുസരണവും
- സ്വകാര്യ നെറ്റ്‌വർക്ക് സംയോജനം
- SLA ഉറപ്പുകൾ
- Managed identity പ്രാമാണീകരണം
- കൂടുതൽ ഉയർന്ന ക്വോട്ടകൾ ലഭ്യമാണ്

**OpenAI API**: വേറിട്ട ദാതാവിന്റെ/സ്വന്തം മോഡൽ ലഭ്യത, വിലനിർണ്ണയം, പ്രാമാണീകരണം, എന്റർപ്രൈസ് കണക്റ്റിവിറ്റി ഓപ്ഷനുകൾ എന്നിവയുള്ള API ഓഫറിംഗ്. പൊതുവായ ഇന്റർനെറ്റ് മാത്രം ഉപയോഗിക്കുന്നതാണെന്നോ മോഡലുകൾ ആദ്യം ലഭ്യമാക്കുന്നത് എല്ലായ്പ്പോഴും ഇതാണെന്നോ കരുതാതെ നിലവിലെ ഓഫറുകൾ താരതമ്യം ചെയ്യുക.

നിങ്ങളുടെ സ്ഥാപനത്തിന്റെ ആവശ്യങ്ങൾക്കനുസരിച്ച് തിരഞ്ഞെടുക്കുക; ഈ കോഴ്‌സിലെ Azure-നിർദ്ദിഷ്ട managed identity, private-link ഉദാഹരണങ്ങൾ Azure-ൽ ഹോസ്റ്റ് ചെയ്ത സേവനങ്ങൾക്കാണ് ബാധകം, എല്ലാ മോഡൽ/ദാതാക്കൾക്കും അല്ല.
</details>

<details>
<summary><strong>Microsoft Foundry Models ക്വോട്ട കഴിഞ്ഞു എന്ന പിശകുകൾ എങ്ങനെ കൈകാര്യം ചെയ്യാം?</strong></summary>

```bash
# Check current quota
az cognitiveservices usage list --location eastus2

# Try different region
azd env new quota-region-test
azd env set AZURE_LOCATION westus2
azd up

# Alternative: select the original environment before reducing capacity
# azd env select <original-environment>
azd env set AZURE_OPENAI_CAPACITY 10
azd provision

# Request quota increase
# Go to Azure Portal > Quotas > Request increase
```
</details>

<details>
<summary><strong>Microsoft Foundry Models-നൊപ്പം എന്റെ സ്വന്തം ഡാറ്റ ഉപയോഗിക്കാമോ?</strong></summary>

അതെ! ഉപയോഗിക്കുക **Azure AI Search** RAG-നായി (Retrieval Augmented Generation):

```yaml
# azure.yaml
services:
  ai:
    project: ./api
    host: containerapp
    env:
      AZURE_SEARCH_ENDPOINT: ${AZURE_SEARCH_ENDPOINT}
      AZURE_SEARCH_INDEX: ${AZURE_SEARCH_INDEX}
      AZURE_OPENAI_ENDPOINT: ${AZURE_OPENAI_ENDPOINT}
```

കാണുക [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) ടെംപ്ലേറ്റ്.
</details>

<details>
<summary><strong>AI മോഡൽ എൻഡ്‌പോയിന്റുകൾ എങ്ങനെ സുരക്ഷിതമാക്കാം?</strong></summary>

**മികച്ച രീതികൾ**:
1. മാനേജ്ഡ് ഐഡന്റിറ്റി ഉപയോഗിക്കുക (API കീകൾ ഇല്ലാതെ)
2. പ്രൈവറ്റ് എൻഡ്‌പോയിന്റുകൾ പ്രവർത്തനക്ഷമമാക്കുക
3. നെറ്റ്‌വർക്ക് സുരക്ഷാ ഗ്രൂപ്പുകൾ ക്രമീകരിക്കുക
4. നിരക്ക് നിയന്ത്രണം നടപ്പിലാക്കുക
5. രഹസ്യങ്ങൾക്കായി Azure Key Vault ഉപയോഗിക്കുക

```bicep
// Managed Identity authentication
resource webAppIdentity 'Microsoft.ManagedIdentity/userAssignedIdentities@2023-01-31' = {
  name: 'web-identity'
  location: location
}

resource openAIRoleAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  scope: openAIAccount
  name: guid(openAIAccount.id, webAppIdentity.id)
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '5e0bd9bd-7b93-4f28-af87-19fc36ad61bd')
    principalId: webAppIdentity.properties.principalId
  }
}
```
</details>

## കമ്മ്യൂണിറ്റിയും പിന്തുണയും

- **Microsoft Foundry Discord**: [#Azure ചാനൽ](https://discord.gg/microsoft-azure)
- **AZD GitHub**: [പ്രശ്നങ്ങളും ചർച്ചകളും](https://github.com/Azure/azure-dev)
- **Microsoft Learn**: [ഔദ്യോഗിക ഡോക്യുമെന്റേഷൻ](https://learn.microsoft.com/azure/ai-studio/)
- **Agent Skills**: [skills.sh-ലെ Microsoft Foundry സ്കിൽ](https://skills.sh/microsoft/github-copilot-for-azure/microsoft-foundry) നിങ്ങളുടെ എഡിറ്ററിൽ Azure + Foundry ഏജന്റ് സ്കില്ലുകൾ ഇൻസ്റ്റാൾ ചെയ്യാൻ `npx skills add microsoft/github-copilot-for-azure`

---

**അധ്യായ നാവിഗേഷൻ:**
- **📚 കോഴ്‌സ് ഹോം**: [തുടക്കക്കാർക്കുള്ള AZD](../../README.md)
- **📖 നിലവിലെ അധ്യായം**: അധ്യായം 2 - AI-ആദ്യ വികസനം
- **⬅️ മുൻ അധ്യായം**: [അധ്യായം 1: നിങ്ങളുടെ ആദ്യ പ്രോജക്റ്റ്](../chapter-01-foundation/first-project.md)
- **➡️ അടുത്തത്**: [AI ഏജന്റുകൾ](agents.md)
- **🚀 അടുത്ത അധ്യായം**: [അധ്യായം 3: ക്രമീകരണം](../chapter-03-configuration/configuration.md)

**സഹായം വേണോ?** ഞങ്ങളുടെ കമ്മ്യൂണിറ്റി ചർച്ചകളിൽ പങ്കെടുക്കുകയോ റിപ്പോസിറ്ററിയിൽ ഒരു പ്രശ്നം റിപ്പോർട്ട് ചെയ്യുകയോ ചെയ്യുക. വിജയിക്കാൻ Azure AI + AZD കമ്മ്യൂണിറ്റി നിങ്ങളെ സഹായിക്കും!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->