# AZD ഉപയോഗിച്ചുള്ള പ്രൊഡക്ഷൻ AI വർക്ക്‌ലോഡുകൾക്കായുള്ള മികച്ച രീതികൾ

**അധ്യായ നാവിഗേഷൻ:**
- **📚 കോഴ്‌സ് ഹോം**: [തുടക്കക്കാർക്കായുള്ള AZD](../../README.md)
- **📖 നിലവിലെ അധ്യായം**: അധ്യായം 8 - പ്രൊഡക്ഷൻ, എന്റർപ്രൈസ് പാറ്റേണുകൾ
- **⬅️ മുൻ അധ്യായം**: [അധ്യായം 7: പ്രശ്നപരിഹാരം](../chapter-07-troubleshooting/debugging.md)
- **⬅️ ഇതുമായി ബന്ധപ്പെട്ടത്**: [AI വർക്ക്‌ഷോപ്പ് ലാബ്](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 കോഴ്‌സ് പൂർത്തിയായി**: [തുടക്കക്കാർക്കായുള്ള AZD](../../README.md)

## അവലോകനം

Azure Developer CLI ഉപയോഗിച്ചുള്ള പ്രൊഡക്ഷൻ AI ഡിസൈൻ പാറ്റേണുകൾ ഈ ഗൈഡ് വിശദീകരിക്കുന്നു (AZD). ഇത് ഒരു ഡിസൈൻ റഫറൻസാണ്; വിന്യസിക്കാവുന്ന ആപ്ലിക്കേഷനോ പ്രൊഡക്ഷൻ സർട്ടിഫിക്കേഷനോ അല്ല.

**ഉദാഹരണങ്ങളുടെ പരിധികൾ:** പൂർണ്ണമാണെന്ന് വ്യക്തമായി പറയാത്തിടത്തോളം, Bicep ഭാഗങ്ങൾ ഉൾക്കൊള്ളുന്ന ടെംപ്ലേറ്റിൽനിന്നുള്ള പാരാമീറ്ററുകളും പരാമർശിച്ച റിസോഴ്‌സുകളും മുൻകൂട്ടി ഉണ്ടെന്ന് കരുതുന്നു. അവ ഹോസ്റ്റ് ഇമേജുകൾ/പ്ലാനുകൾ, ഐഡന്റിറ്റികൾ, റോൾ അസൈൻമെന്റുകൾ, DNS, ഔട്ട്‌പുട്ടുകൾ, മറ്റ് ആവശ്യമായ സംയോജനങ്ങൾ എന്നിവ ഉൾപ്പെടുത്തുന്നില്ല. YAML സർവീസ് പാതകളും ഹുക്ക്/ടെസ്റ്റ് സ്ക്രിപ്റ്റുകളും സൃഷ്ടിക്കേണ്ട മാതൃകാ ഫയലുകളാണ് **നിങ്ങളുടെ സ്വന്തം ആപ്ലിക്കേഷനിൽ**; ഈ കോഴ്‌സ് അവ നൽകുന്നില്ല. പ്രവർത്തിക്കുന്ന AZD സാമ്പിൾ അടിസ്ഥാനമാക്കുക, പൂർണ്ണ ഇൻഫ്രാസ്ട്രക്ചർ കംപൈൽ ചെയ്യുക, പ്രൊഡക്ഷനു മുമ്പ് വേർതിരിച്ച അന്തരീക്ഷത്തിൽ അത് പരീക്ഷിക്കുക.

## പരിഹരിക്കുന്ന പ്രധാന വെല്ലുവിളികൾ

ഒന്നിലധികം സർവീസ് വിന്യാസങ്ങൾ, ഐഡന്റിറ്റി, രഹസ്യങ്ങളുടെ മാനേജ്മെന്റ്, സ്കെയിലിംഗ്, ചെലവ് നിയന്ത്രണം, മോണിറ്ററിംഗ് എന്നിവയാണ് പ്രൊഡക്ഷനിലെ പൊതുവായ ആശങ്കകൾ. ഇവയുടെ വ്യാപകതയെക്കുറിച്ച് അളന്ന കണക്കുകളൊന്നും ഇവിടെ അവകാശപ്പെടുന്നില്ല.

## പ്രൊഡക്ഷൻ AI-യ്ക്കുള്ള ആർക്കിടെക്ചർ പാറ്റേണുകൾ

### പാറ്റേൺ 1: മൈക്രോസർവീസ് AI ആർക്കിടെക്ചർ

**എപ്പോൾ ഉപയോഗിക്കാം**: ഒന്നിലധികം ശേഷികളുള്ള സങ്കീർണ്ണ AI ആപ്ലിക്കേഷനുകൾ

```mermaid
graph TD
    Frontend[Web Frontend] --- Gateway[API Gateway] --- LB[Load Balancer]
    Gateway --> Chat[Chat Service]
    Gateway --> Image[Image Service]
    Gateway --> Text[Text Service]
    Chat --> OpenAI[Microsoft Foundry Models]
    Image --> Vision[Computer Vision]
    Text --> DocIntel[Document Intelligence]
```

**AZD നടപ്പാക്കൽ**:

```yaml
# azure.yaml
name: enterprise-ai-platform
services:
  web:
    project: ./web
    host: staticwebapp
  api-gateway:
    project: ./api-gateway
    host: containerapp
  chat-service:
    project: ./services/chat
    host: containerapp
  vision-service:
    project: ./services/vision
    host: containerapp
  text-service:
    project: ./services/text
    host: containerapp
```

### പാറ്റേൺ 2: ഇവന്റ്-ഡ്രിവൻ AI പ്രോസസ്സിംഗ്

**എപ്പോൾ ഉപയോഗിക്കാം**: ബാച്ച് പ്രോസസ്സിംഗ്, ഡോക്യുമെന്റ് വിശകലനം, അസിങ്ക്രണസ് വർക്ക്‌ഫ്ലോകൾ

```bicep
// Event Hub for AI processing pipeline
resource eventHub 'Microsoft.EventHub/namespaces@2024-01-01' = {
  name: eventHubNamespaceName
  location: location
  sku: {
    name: 'Standard'
    tier: 'Standard'
    capacity: 1
  }
}

// Service Bus for reliable message processing
resource serviceBus 'Microsoft.ServiceBus/namespaces@2024-01-01' = {
  name: serviceBusNamespaceName
  location: location
  sku: {
    name: 'Premium'
    tier: 'Premium'
    capacity: 1
  }
}

// Function App for processing
resource functionApp 'Microsoft.Web/sites@2023-01-01' = {
  name: functionAppName
  location: location
  kind: 'functionapp,linux'
  properties: {
    siteConfig: {
      appSettings: [
        {
          name: 'FUNCTIONS_EXTENSION_VERSION'
          value: '~4'
        }
        {
          name: 'AZURE_OPENAI_ENDPOINT'
          value: '@Microsoft.KeyVault(VaultName=${keyVault.name};SecretName=openai-endpoint)'
        }
      ]
    }
  }
}
```

ഇത് നെയിംസ്‌പേസ് ഭാഗങ്ങൾ മാത്രമാണ് സൃഷ്ടിക്കുന്നത്; ഹബുകൾ, ക്യൂകൾ, സബ്സ്ക്രിപ്ഷനുകൾ, അല്ലെങ്കിൽ Function ട്രിഗറുകൾ അല്ല. പ്രവർത്തിപ്പിക്കാവുന്ന ഒരു Function-ന് ഹോസ്റ്റിംഗ് പ്ലാൻ, റൺടൈം/സ്റ്റോറേജ് കോൺഫിഗറേഷൻ, ബന്ധിപ്പിച്ച ഐഡന്റിറ്റി, RBAC, നെറ്റ്‌വർക്ക് ആക്‌സസ് എന്നിവയും ആവശ്യമാണ്. Key Vault റഫറൻസിന് രഹസ്യം വായിക്കാനുള്ള അനുമതി വേണം; എൻഡ്‌പോയിന്റ് URL സ്വയം ഒരു ക്രെഡൻഷ്യൽ അല്ല.

## AI ഏജന്റിന്റെ ആരോഗ്യത്തെക്കുറിച്ച് ചിന്തിക്കുക

ഒരു പരമ്പരാഗത വെബ് ആപ്പ് തകരുമ്പോൾ ലക്ഷണങ്ങൾ പരിചിതമാണ്: പേജ് ലോഡ് ചെയ്യില്ല, API പിശക് നൽകും, അല്ലെങ്കിൽ വിന്യാസം പരാജയപ്പെടും. AI-പവർഡ് ആപ്ലിക്കേഷനുകൾക്കും ഇതേ പ്രശ്നങ്ങളെല്ലാം ഉണ്ടാകാം—എന്നാൽ വ്യക്തമായ പിശക് സന്ദേശങ്ങളുണ്ടാക്കാത്ത, അത്ര പ്രകടമല്ലാത്ത രീതിയിലും അവ തെറ്റായി പ്രവർത്തിക്കാം.

കാര്യങ്ങൾ ശരിയായി തോന്നാത്തപ്പോൾ എവിടെയാണ് പരിശോധിക്കേണ്ടതെന്ന് അറിയാൻ AI വർക്ക്‌ലോഡുകൾ മോണിറ്റർ ചെയ്യുന്നതിനെക്കുറിച്ചുള്ള മാനസിക മാതൃക രൂപപ്പെടുത്താൻ ഈ വിഭാഗം നിങ്ങളെ സഹായിക്കുന്നു.

### ഏജന്റിന്റെ ആരോഗ്യവും പരമ്പരാഗത ആപ്പ് ആരോഗ്യവും തമ്മിലുള്ള വ്യത്യാസം

പരമ്പരാഗത ആപ്പുകളിലും സൂക്ഷ്മമായ കൃത്യതാ പിശകുകൾ ഉണ്ടാകാം. സാധാരണ ലഭ്യതയുടെയും കൃത്യതയുടെയും ആശങ്കകൾക്കൊപ്പം, AI ഏജന്റ് പ്രവചനാതീതമായ പ്രതികരണ ഗുണനിലവാരവും കൂട്ടിച്ചേർക്കുന്നു. ഏജന്റിന്റെ ആരോഗ്യം രണ്ട് തലങ്ങളായി കരുതുക:

| തലം | എന്താണ് നിരീക്ഷിക്കേണ്ടത് | എവിടെ പരിശോധിക്കണം |
|-------|--------------|---------------|
| **ഇൻഫ്രാസ്ട്രക്ചറിന്റെ ആരോഗ്യം** | സർവീസ് പ്രവർത്തിക്കുന്നുണ്ടോ? റിസോഴ്‌സുകൾ പ്രൊവിഷൻ ചെയ്തിട്ടുണ്ടോ? എൻഡ്‌പോയിന്റുകൾ ലഭ്യമാണോ? | `azd monitor`, Azure Portal റിസോഴ്‌സ് ആരോഗ്യനില, കണ്ടെയ്‌നർ/ആപ്പ് ലോഗുകൾ |
| **പ്രവർത്തന സ്വഭാവത്തിന്റെ ആരോഗ്യം** | ഏജന്റ് കൃത്യമായി പ്രതികരിക്കുന്നുണ്ടോ? പ്രതികരണങ്ങൾ സമയബന്ധിതമാണോ? മോഡലിനെ ശരിയായി വിളിക്കുന്നുണ്ടോ? | Application Insights ട്രേസുകൾ, മോഡൽ കോൾ ലാറ്റൻസി മെട്രിക്കുകൾ, പ്രതികരണ ഗുണനിലവാര ലോഗുകൾ |

ഇൻഫ്രാസ്ട്രക്ചറിന്റെ ആരോഗ്യം പരിചിതമാണ്—ഏത് azd ആപ്പിനും ഇത് ഒരുപോലെയാണ്. AI വർക്ക്‌ലോഡുകൾ കൊണ്ടുവരുന്ന പുതിയ തലമാണ് പ്രവർത്തന സ്വഭാവത്തിന്റെ ആരോഗ്യം.

### AI ആപ്പുകൾ പ്രതീക്ഷിച്ചപോലെ പ്രവർത്തിക്കാത്തപ്പോൾ എവിടെ പരിശോധിക്കണം

നിങ്ങളുടെ AI ആപ്ലിക്കേഷൻ പ്രതീക്ഷിച്ച ഫലങ്ങൾ നൽകുന്നില്ലെങ്കിൽ, ആശയപരമായ ഈ പരിശോധനപ്പട്ടിക പിന്തുടരുക:

1. **അടിസ്ഥാന കാര്യങ്ങളിൽ നിന്ന് തുടങ്ങുക.** ആപ്പ് പ്രവർത്തിക്കുന്നുണ്ടോ? അതിന് ആശ്രിത ഘടകങ്ങളിലേക്ക് എത്താനാകുമോ? ഏതൊരു ആപ്പിനും ചെയ്യുന്നതുപോലെ `azd monitor` യും റിസോഴ്‌സ് ആരോഗ്യനിലയും പരിശോധിക്കുക.
2. **മോഡൽ കണക്ഷൻ പരിശോധിക്കുക.** നിങ്ങളുടെ ആപ്ലിക്കേഷൻ AI മോഡലിനെ വിജയകരമായി വിളിക്കുന്നുണ്ടോ? പരാജയപ്പെട്ടതോ സമയപരിധി കഴിഞ്ഞതോ ആയ മോഡൽ കോളുകളാണ് AI ആപ്പ് പ്രശ്നങ്ങളുടെ ഏറ്റവും സാധാരണ കാരണം; അവ നിങ്ങളുടെ ആപ്ലിക്കേഷൻ ലോഗുകളിൽ കാണാം.
3. **ഇൻപുട്ടും ഗ്രൗണ്ടിംഗും സുരക്ഷിതമായി പരിശോധിക്കുക.** തെറ്റായ ഉത്തരങ്ങൾക്ക് വീണ്ടെടുക്കൽ, നിർദ്ദേശങ്ങൾ, മോഡലിന്റെ പരിമിതികൾ, അല്ലെങ്കിൽ ടൂൾ നിർവഹണം എന്നിവ കാരണമാകാം. ആക്‌സസ് നിയന്ത്രിച്ചും വ്യക്തിഗത വിവരങ്ങൾ മറച്ചും തയ്യാറാക്കിയ ഡയഗ്നോസ്റ്റിക് ഡാറ്റ ഉപയോഗിക്കുക; പ്രൊഡക്ഷനിൽ പ്രോംപ്റ്റും/പ്രതികരണവും വിവേചനമില്ലാതെ ലോഗ് ചെയ്യരുത്.
4. **പ്രതികരണ ലാറ്റൻസി അവലോകനം ചെയ്യുക.** സാധാരണ API കോളുകളേക്കാൾ AI മോഡൽ കോളുകൾക്ക് കൂടുതൽ സമയമെടുക്കും. ആപ്പ് മന്ദഗതിയിലാണെന്ന് തോന്നിയാൽ, മോഡൽ പ്രതികരണ സമയം കൂടിയിട്ടുണ്ടോ എന്ന് പരിശോധിക്കുക—ഇത് ത്രോട്ടിലിംഗ്, ശേഷി പരിധികൾ, അല്ലെങ്കിൽ റീജിയൻ-തല തിരക്ക് എന്നിവ സൂചിപ്പിക്കാം.
5. **ചെലവിന്റെ സൂചനകൾ നിരീക്ഷിക്കുക.** ടോക്കൺ ഉപയോഗത്തിലോ API കോളുകളിലോ അപ്രതീക്ഷിത വർധനവുണ്ടാകുന്നത് ലൂപ്പ്, തെറ്റായി കോൺഫിഗർ ചെയ്ത പ്രോംപ്റ്റ്, അല്ലെങ്കിൽ അമിതമായ റിട്രൈകൾ എന്നിവ സൂചിപ്പിക്കാം.

നിരീക്ഷണ ടൂളുകൾ ഉടൻ പൂർണ്ണമായി കൈകാര്യം ചെയ്യേണ്ടതില്ല. AI ആപ്ലിക്കേഷനുകൾക്ക് നിരീക്ഷിക്കേണ്ട അധിക പ്രവർത്തന സ്വഭാവത്തിന്റെ ഒരു തലം ഉണ്ടെന്നും, azd-യുടെ അന്തർനിർമ്മിത മോണിറ്ററിംഗ് (`azd monitor`) രണ്ട് തലങ്ങളും പരിശോധിക്കാൻ തുടക്കസഹായം നൽകുന്നുവെന്നുമാണ് പ്രധാന കാര്യം.

---

## സുരക്ഷാ മികച്ച രീതികൾ

### 1. സീറോ-ട്രസ്റ്റ് സുരക്ഷാ മാതൃക

**നടപ്പാക്കൽ തന്ത്രം**:
- ഓതന്റിക്കേഷൻ ഇല്ലാതെ സർവീസ്-ടു-സർവീസ് ആശയവിനിമയം അനുവദിക്കരുത്
- എല്ലാ API കോളുകളും മാനേജ്ഡ് ഐഡന്റിറ്റികൾ ഉപയോഗിക്കണം
- പ്രൈവറ്റ് എൻഡ്‌പോയിന്റുകൾ ഉപയോഗിച്ചുള്ള നെറ്റ്‌വർക്ക് ഐസൊലേഷൻ
- ഏറ്റവും കുറഞ്ഞ പ്രത്യേകാവകാശമുള്ള ആക്‌സസ് നിയന്ത്രണങ്ങൾ

```bicep
// Managed Identity for each service
resource chatServiceIdentity 'Microsoft.ManagedIdentity/userAssignedIdentities@2023-01-31' = {
  name: 'chat-service-identity'
  location: location
}

// Role assignments with minimal permissions
resource openAIUserRole 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  scope: openAIAccount
  name: guid(openAIAccount.id, chatServiceIdentity.id, '5e0bd9bd-7b93-4f28-af87-19fc36ad61bd')
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '5e0bd9bd-7b93-4f28-af87-19fc36ad61bd')
    principalId: chatServiceIdentity.properties.principalId
    principalType: 'ServicePrincipal'
  }
}
```

### 2. സുരക്ഷിതമായ രഹസ്യ മാനേജ്മെന്റ്

**Key Vault സംയോജന പാറ്റേൺ**:

```bicep
// Key Vault with proper access policies
resource keyVault 'Microsoft.KeyVault/vaults@2023-02-01' = {
  name: keyVaultName
  location: location
  properties: {
    tenantId: tenant().tenantId
    sku: {
      family: 'A'
      name: 'standard' // Premium is needed for HSM-backed keys, not ordinary secrets
    }
    enableRbacAuthorization: true  // Use RBAC instead of access policies
    enablePurgeProtection: true    // Prevent accidental deletion
    enableSoftDelete: true
    softDeleteRetentionInDays: 90
  }
}

// Optional legacy key-auth alternative; omit when using Entra ID.
resource openAIKeySecret 'Microsoft.KeyVault/vaults/secrets@2023-02-01' = {
  parent: keyVault
  name: 'openai-api-key'
  properties: {
    value: openAIAccount.listKeys().key1
    attributes: {
      enabled: true
    }
  }
}
```

റൺടൈം ഐഡന്റിറ്റി നിയോഗിക്കുക `Key Vault Secrets User` അനുയോജ്യമായ സ്കോപ്പിൽ, അത് ഹോസ്റ്റുമായി ബന്ധിപ്പിക്കുക; `enableRbacAuthorization` മാത്രം ആക്‌സസ് നൽകുന്നില്ല. OpenAI മാനേജ്ഡ് ഐഡന്റിറ്റി ഓതന്റിക്കേഷൻ ഉപയോഗിക്കുന്നതാണ് ഉചിതം; `disableLocalAuth: true`. ഐച്ഛിക കീ രഹസ്യം ഉദ്ദേശ്യപൂർവം കീ പ്രവർത്തനക്ഷമമാക്കിയ അക്കൗണ്ടിനേ അനുയോജ്യമാകൂ; പ്രൊവിഷനിംഗ് പ്രിൻസിപ്പലിനും രഹസ്യങ്ങൾ എഴുതാനുള്ള അനുമതി വേണം.

### 3. നെറ്റ്‌വർക്ക് സുരക്ഷ

**പ്രൈവറ്റ് എൻഡ്‌പോയിന്റ് കോൺഫിഗറേഷൻ**:

```bicep
// Virtual Network for AI services
resource virtualNetwork 'Microsoft.Network/virtualNetworks@2023-04-01' = {
  name: vnetName
  location: location
  properties: {
    addressSpace: {
      addressPrefixes: ['10.0.0.0/16']
    }
    subnets: [
      {
        name: 'ai-services-subnet'
        properties: {
          addressPrefix: '10.0.1.0/24'
          privateEndpointNetworkPolicies: 'Disabled'
        }
      }
      {
        name: 'app-services-subnet'
        properties: {
          addressPrefix: '10.0.2.0/24'
          delegations: [
            {
              name: 'Microsoft.Web/serverFarms'
              properties: {
                serviceName: 'Microsoft.Web/serverFarms'
              }
            }
          ]
        }
      }
    ]
  }
}

// Private endpoints for all AI services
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

പ്രൈവറ്റ് എൻഡ്‌പോയിന്റുകൾക്ക് പ്രൈവറ്റ് DNS സോൺ ഗ്രൂപ്പുകളും ആവശ്യമാണ്/VNet ലിങ്കുകളും ആപ്ലിക്കേഷൻ VNet സംയോജനവും. അവ പബ്ലിക് ആക്‌സസ് സ്വമേധയാ തടയില്ല: പ്രൈവറ്റ് കണക്റ്റിവിറ്റിയും വിന്യാസ ആക്‌സസും സാധൂകരിച്ച ശേഷം AI അക്കൗണ്ടിന്റെ പബ്ലിക് നെറ്റ്‌വർക്ക് ആക്‌സസ് വ്യക്തമായി പ്രവർത്തനരഹിതമാക്കുക.

## പ്രകടനവും സ്കെയിലിംഗും

### 1. ഓട്ടോ-സ്കെയിലിംഗ് തന്ത്രങ്ങൾ

**Container Apps ഓട്ടോ-സ്കെയിലിംഗ്**:

```bicep
resource containerApp 'Microsoft.App/containerApps@2023-05-01' = {
  name: containerAppName
  location: location
  properties: {
    configuration: {
      ingress: {
        external: true
        targetPort: 8000
        transport: 'http'
      }
    }
    template: {
      scale: {
        minReplicas: 2  // Always have 2 instances minimum
        maxReplicas: 50 // Scale up to 50 for high load
        rules: [
          {
            name: 'http-scaling'
            http: {
              metadata: {
                concurrentRequests: '20'  // Scale when >20 concurrent requests
              }
            }
          }
          {
            name: 'cpu-scaling'
            custom: {
              type: 'cpu'
              metadata: {
                type: 'Utilization'
                value: '70'  // Scale when CPU >70%
              }
            }
          }
        ]
      }
    }
  }
}
```

### 2. കാഷിംഗ് തന്ത്രങ്ങൾ

**AI പ്രതികരണങ്ങൾക്കുള്ള Redis കാഷെ**:

```bicep
// Legacy Azure Cache for Redis example (not recommended for new deployments)
resource redisCache 'Microsoft.Cache/redis@2023-04-01' = {
  name: redisCacheName
  location: location
  properties: {
    sku: {
      name: 'Premium'
      family: 'P'
      capacity: 1
    }
    enableNonSslPort: false
    minimumTlsVersion: '1.2'
    redisConfiguration: {
      'maxmemory-policy': 'allkeys-lru'
    }
    // Sharding distributes data; replication/failover provides availability.
    shardCount: 2
  }
}

// Cache configuration in application
var cacheConnectionString = '${redisCache.properties.hostName}:6380,password=${redisCache.listKeys().primaryKey},ssl=True,abortConnect=False'
```

Azure Cache for Redis Basic/Standard/Premium ഒരു [റിട്ടയർമെന്റ് പാതയിലാണ്](https://learn.microsoft.com/azure/azure-cache-for-redis/retirement-faq). പുതിയ ഡിസൈനുകൾക്കായി Azure Managed Redis-ഉം അതിന്റെ രേഖപ്പെടുത്തിയ SKU, ഐഡന്റിറ്റി, TLS കോൺഫിഗറേഷനും ഉപയോഗിക്കുക; ഈ ലെഗസി റിസോഴ്‌സ് പുതിയ പ്രൊഡക്ഷൻ സിസ്റ്റത്തിലേക്ക് പകർത്തരുത്. കണക്ഷൻ സ്ട്രിംഗ് വരി പ്രവർത്തനക്ഷമമല്ലാത്ത ഒരു പ്ലേസ്‌ഹോൾഡറാണ്, ക്രെഡൻഷ്യൽ അല്ല. ഓതറൈസേഷൻ, മോഡൽ/നിർദ്ദേശങ്ങൾ, റിട്രീവൽ പതിപ്പ് എന്നിവയെ അടിസ്ഥാനമാക്കി കാഷെ കീകൾ വേർതിരിക്കുകയും കാലാവധി നിശ്ചയിക്കുകയും ചെയ്യുക; ചോദ്യം മാത്രം അടിസ്ഥാനമാക്കിയുള്ള പങ്കിട്ട കാഷെ മറ്റൊരു ഉപയോക്താവിന്റെ ഡാറ്റ വെളിപ്പെടുത്താം.

### 3. ലോഡ് ബാലൻസിംഗും ട്രാഫിക് മാനേജ്മെന്റും

**WAF ഉള്ള Application Gateway**:

```bicep
// Application Gateway with Web Application Firewall
resource applicationGateway 'Microsoft.Network/applicationGateways@2023-04-01' = {
  name: appGatewayName
  location: location
  properties: {
    sku: {
      name: 'WAF_v2'
      tier: 'WAF_v2'
      capacity: 2
    }
    webApplicationFirewallConfiguration: {
      enabled: true
      firewallMode: 'Prevention'
      ruleSetType: 'OWASP'
      ruleSetVersion: '3.2'
    }
    // Backend pools for AI services
    backendAddressPools: [
      {
        name: 'ai-services-pool'
        properties: {
          backendAddresses: [
            {
              fqdn: '${containerApp.properties.configuration.ingress.fqdn}'
            }
          ]
        }
      }
    ]
  }
}
```

ഇത് ഭാഗികമായ ഗേറ്റ്‌വേ റിസോഴ്‌സാണ്: യഥാർത്ഥ വിന്യാസത്തിന് ഗേറ്റ്‌വേ സബ്‌നെറ്റ്/IP കോൺഫിഗറേഷൻ, ഫ്രണ്ട്‌എൻഡ് IP-കളും പോർട്ടുകളും, TLS ലിസണറുകളും/സർട്ടിഫിക്കറ്റുകൾ, ബാക്ക്‌എൻഡ് HTTP ക്രമീകരണങ്ങൾ/പ്രോബുകൾ, റൂട്ടിംഗ് നിയമങ്ങളും മുൻഗണനകളും, അവലോകനം ചെയ്ത WAF നയവും ആവശ്യമാണ്. TLS ഹോസ്റ്റ്‌നെയിം/SNI-യും ഓതന്റിക്കേഷനും Container App ബാക്ക്‌എൻഡുമായി പൊരുത്തപ്പെടണം.

## 💰 ചെലവ് ഒപ്റ്റിമൈസേഷൻ

### 1. റിസോഴ്‌സ് ശരിയായ വലുപ്പത്തിൽ ക്രമീകരിക്കൽ

**പരിസ്ഥിതി-നിർദ്ദിഷ്ട കോൺഫിഗറേഷനുകൾ**:

ഈ പേരുകൾ **ഉദാഹരണത്തിനുള്ള കസ്റ്റം ടെംപ്ലേറ്റ് ഇൻപുട്ടുകളാണ്**, ഓട്ടോമാറ്റിക് AZD ക്രമീകരണങ്ങളല്ല. ആദ്യം അവയെ `infra/main.parameters.json`/Bicep-ലും ഹോസ്റ്റ് കോൺഫിഗറേഷനിലും മാപ്പ് ചെയ്യുക. ഉദാഹരണത്തിന്, RAG സാമ്പിൾ ഉപയോഗിക്കുന്നത് `AZURE_SEARCH_SERVICE_SKU` ഉം `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY`ഉം ആണ്; താഴെയുള്ള പൊതുവായ പേരുകളല്ല. Container Apps മെമ്മറിക്ക് യഥാർത്ഥ റിസോഴ്‌സിൽ പിന്തുണയ്ക്കുന്ന ഒരു യൂണിറ്റ് നൽകുക, ഉദാഹരണത്തിന് `1Gi` . ഇൻഫ്രാസ്ട്രക്ചർ മാറ്റങ്ങൾ പ്രയോഗിക്കാൻ ഉപയോഗിക്കുക `azd up` അല്ലെങ്കിൽ `azd provision`; `azd deploy` മാത്രം Bicep മാറ്റങ്ങൾ പ്രയോഗിക്കില്ല.

```bash
# Development environment
azd env new development
azd env set AZURE_OPENAI_SKU "S0"
azd env set AZURE_OPENAI_CAPACITY 10
azd env set AZURE_SEARCH_SKU "basic"
azd env set CONTAINER_CPU 0.5
azd env set CONTAINER_MEMORY 1.0

# Production environment  
azd env new production
azd env set AZURE_OPENAI_SKU "S0"
azd env set AZURE_OPENAI_CAPACITY 100
azd env set AZURE_SEARCH_SKU "standard"
azd env set CONTAINER_CPU 2.0
azd env set CONTAINER_MEMORY 4.0
```

### 2. ചെലവ് മോണിറ്ററിംഗും ബജറ്റുകളും

```bicep
// Supply the first day of the current UTC month, e.g. 2026-11-01T00:00:00Z.
param budgetStartDate string

// Cost management and budgets
resource budget 'Microsoft.Consumption/budgets@2024-08-01' = {
  name: 'ai-workload-budget'
  properties: {
    timePeriod: {
      startDate: budgetStartDate
    }
    timeGrain: 'Monthly'
    amount: 2000  // In the billing currency, not necessarily USD
    category: 'Cost'
    notifications: {
      warning: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 80
        contactEmails: [
          'finance@company.com'
          'engineering@company.com'
        ]
        contactRoles: [
          'Owner'
          'Contributor'
        ]
      }
      critical: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 95
        contactEmails: [
          'cto@company.com'
        ]
      }
    }
  }
}
```

ഉദാഹരണത്തിലെ സ്വീകർത്താക്കളെ മാറ്റി സ്കോപ്പ്/അനുമതികൾ പരിശോധിക്കുക. ബജറ്റ് അലേർട്ടുകൾ വൈകിയെത്തുന്ന ബില്ലിംഗ് ഡാറ്റയാണ് ഉപയോഗിക്കുന്നത്; അവ ചെലവിന് പരിധി ഏർപ്പെടുത്തുന്നില്ല.

### 3. ടോക്കൺ ഉപയോഗം ഒപ്റ്റിമൈസ് ചെയ്യൽ

**OpenAI ചെലവ് മാനേജ്മെന്റ്**:

ഇത് UI പ്രിവ്യൂവിനുള്ള അക്ഷര-അടിസ്ഥാന ഹ്യൂറിസ്റ്റിക് മാത്രമാണ്, **അല്ല** മോഡൽ ടോക്കൺ പരിധി പരിശോധിക്കുന്ന വാലിഡേറ്റർ. പ്രൊഡക്ഷൻ കോഡ് വിന്യസിച്ച മോഡലിന് യോജിച്ച ടോക്കണൈസർ ഉപയോഗിക്കുകയും സിസ്റ്റം നിർദ്ദേശങ്ങൾ, ടൂൾ സ്കീമകൾ, ചരിത്രം, ഔട്ട്‌പുട്ട് ബജറ്റ് എന്നിവ കണക്കിലെടുക്കുകയും വേണം. പരിധി കടന്ന ഉപയോക്തൃ സന്ദേശം നിശ്ശബ്ദമായി ചുരുക്കുന്നതിനുപകരം നിരസിക്കുക.

```typescript
// Application-level token optimization
class TokenOptimizer {
  private readonly maxTokens = 4000;
  private readonly reserveTokens = 500;
  
  optimizePrompt(userInput: string, context: string): string {
    const availableTokens = this.maxTokens - this.reserveTokens;
    if (this.estimateTokens(userInput) + 8 >= availableTokens) {
      throw new Error("User input exceeds the illustrative prompt budget");
    }
    const estimatedTokens = this.estimateTokens(userInput + context) + 8;
    
    if (estimatedTokens > availableTokens) {
      // Truncate context, not user input
      context = this.truncateContext(context, Math.max(0, availableTokens - this.estimateTokens(userInput) - 8));
    }
    
    return `${context}\n\nUser: ${userInput}`;
  }
  
  private estimateTokens(text: string): number {
    // Rough estimation: 1 token ≈ 4 characters
    return Math.ceil(text.length / 4);
  }

  private truncateContext(text: string, estimatedBudget: number): string {
    return text.slice(0, Math.max(0, estimatedBudget) * 4);
  }
}
```

## മോണിറ്ററിംഗും നിരീക്ഷണക്ഷമതയും

### 1. സമഗ്രമായ Application Insights

```bicep
// Application Insights with advanced features
resource applicationInsights 'Microsoft.Insights/components@2020-02-02' = {
  name: applicationInsightsName
  location: location
  kind: 'web'
  properties: {
    Application_Type: 'web'
    WorkspaceResourceId: logAnalyticsWorkspace.id
    SamplingPercentage: 100  // Ingestion setting; review cost and SDK sampling separately
    DisableIpMasking: false  // Retain IP masking
  }
}

// Custom metrics for AI operations
resource aiMetricAlerts 'Microsoft.Insights/metricAlerts@2018-03-01' = {
  name: 'ai-high-error-rate'
  location: 'global'
  properties: {
    description: 'Alert when failed request count exceeds 10 in five minutes'
    severity: 2
    enabled: true
    scopes: [
      applicationInsights.id
    ]
    evaluationFrequency: 'PT1M'
    windowSize: 'PT5M'
    criteria: {
      'odata.type': 'Microsoft.Azure.Monitor.SingleResourceMultipleMetricCriteria'
      allOf: [
        {
          name: 'high-error-rate'
          metricName: 'requests/failed'
          operator: 'GreaterThan'
          threshold: 10
          timeAggregation: 'Count'
        }
      ]
    }
  }
}
```

### 2. AI-നിർദ്ദിഷ്ട മോണിറ്ററിംഗ്

**AI മെട്രിക്കുകൾക്കായുള്ള കസ്റ്റം ഡാഷ്‌ബോർഡുകൾ**:

```json
{
  "dashboard": {
    "name": "AI Application Monitoring",
    "tiles": [
      {
        "name": "OpenAI Request Volume",
        "query": "dependencies | where target contains 'openai' | summarize count() by bin(timestamp, 5m)"
      },
      {
        "name": "AI Response Latency",
        "query": "dependencies | where target contains 'openai' | summarize avg(duration) by bin(timestamp, 5m)"
      },
      {
        "name": "Token Usage",
        "query": "customMetrics | where name == 'openai_tokens_used' | summarize sum(value) by bin(timestamp, 1h)"
      },
      {
        "name": "Cost per Hour",
        "query": "customMetrics | where name == 'openai_cost' | summarize sum(value) by bin(timestamp, 1h)"
      }
    ]
  }
}
```

ഈ JSON ആപ്ലിക്കേഷൻ നിർവചിച്ച ഒരു രൂപരേഖ മാത്രമാണ്; Azure portal-ലേക്ക് ഇറക്കുമതി ചെയ്യാവുന്ന ഡാഷ്‌ബോർഡ് സ്കീമയല്ല. ടോക്കൺ/ചെലവ് ക്വറികൾക്ക് നിങ്ങളുടെ ആപ്പ് അതേ കസ്റ്റം മെട്രിക്കുകൾ പുറത്തുവിടണം; AZD അവ സൃഷ്ടിക്കുന്നില്ല. നിങ്ങളുടെ യഥാർത്ഥ മോഡൽ എൻഡ്‌പോയിന്റിനനുസരിച്ച് ഡിപെൻഡൻസി ഫിൽട്ടറുകൾ/സ്പാൻ പേരുകൾ ക്രമീകരിക്കുക.

### 3. ഹെൽത്ത് ചെക്കുകളും അപ്‌ടൈം മോണിറ്ററിംഗും

```bicep
// Application Insights availability tests
resource availabilityTest 'Microsoft.Insights/webtests@2022-06-15' = {
  name: 'ai-app-availability-test'
  location: location
  tags: {
    'hidden-link:${applicationInsights.id}': 'Resource'
  }
  properties: {
    SyntheticMonitorId: 'ai-app-availability-test'
    Name: 'AI Application Availability Test'
    Description: 'Tests AI application endpoints'
    Enabled: true
    Frequency: 300  // 5 minutes
    Timeout: 120    // 2 minutes
    Kind: 'standard'
    Locations: [
      {
        Id: 'us-east-2-azr'
      }
      {
        Id: 'us-west-2-azr'
      }
    ]
    Request: {
      RequestUrl: 'https://${webApp.properties.defaultHostName}/health'
      HttpVerb: 'GET'
      FollowRedirects: true
      ParseDependentRequests: false
    }
    ValidationRules: {
      ExpectedHttpStatusCode: 200
      SSLCheck: true
      SSLCertRemainingLifetimeCheck: 7
    }
  }
}
```

## ദുരന്ത വീണ്ടെടുക്കലും ഉയർന്ന ലഭ്യതയും

മുമ്പത്തെ പരിശോധനയ്ക്ക് നിലവിലുള്ള App Service `webApp` യും Application Insights റിസോഴ്‌സും ആവശ്യമാണ്. സാധാരണ ലഭ്യതാ പരിശോധനകൾക്ക് ചെലവുണ്ട്; അവയ്ക്ക് എത്തിച്ചേരാവുന്ന എൻഡ്‌പോയിന്റ് വേണം. പ്രൈവറ്റ്-മാത്രം ആപ്പുകൾക്ക് അനുയോജ്യമായ പ്രൈവറ്റ് മോണിറ്ററിംഗ് ഡിസൈൻ ആവശ്യമാണ്. URL പിംഗ് പരിശോധനകൾ കാലഹരണപ്പെട്ടതാണ്; പകരം ഉപയോഗിക്കുക [സാധാരണ ലഭ്യതാ പരിശോധനകൾ](https://learn.microsoft.com/azure/azure-monitor/app/availability).

### 1. മൾട്ടി-റീജിയൻ വിന്യാസം

```yaml
# azure.yaml - Multi-region configuration
name: ai-app-multiregion
services:
  api-primary:
    project: ./api
    host: containerapp
    env:
      AZURE_REGION: eastus
  api-secondary:
    project: ./api
    host: containerapp
    env:
      AZURE_REGION: westus2
```

```bicep
// Separate App Service topology, not the Container Apps declarations above
resource trafficManager 'Microsoft.Network/trafficManagerProfiles@2022-04-01' = {
  name: trafficManagerProfileName
  location: 'global'
  properties: {
    profileStatus: 'Enabled'
    trafficRoutingMethod: 'Priority'
    dnsConfig: {
      relativeName: trafficManagerProfileName
      ttl: 30
    }
    monitorConfig: {
      protocol: 'HTTPS'
      port: 443
      path: '/health'
      intervalInSeconds: 30
      toleratedNumberOfFailures: 3
      timeoutInSeconds: 10
    }
    endpoints: [
      {
        name: 'primary-endpoint'
        type: 'Microsoft.Network/trafficManagerProfiles/azureEndpoints'
        properties: {
          targetResourceId: primaryAppService.id
          endpointStatus: 'Enabled'
          priority: 1
        }
      }
      {
        name: 'secondary-endpoint'
        type: 'Microsoft.Network/trafficManagerProfiles/azureEndpoints'
        properties: {
          targetResourceId: secondaryAppService.id
          endpointStatus: 'Enabled'
          priority: 2
        }
      }
    ]
  }
}
```

പരിസ്ഥിതി വേരിയബിളുകൾ റിസോഴ്‌സുകളുടെ സ്ഥാനം തിരഞ്ഞെടുക്കുന്നില്ല. IaC പ്രത്യേക റീജിയനുകളിലെ ഹോസ്റ്റുകൾ പ്രൊവിഷൻ ചെയ്യുകയും ഓരോ സർവീസും ബന്ധിപ്പിക്കുകയും വേണം; ഉപയോഗിക്കുക `resourceName` അല്ലെങ്കിൽ `azd-service-name` ടാഗുകൾ. Traffic Manager ഉദാഹരണം **വേറിട്ട App Service ടോപ്പോളജിയാണ്** (`primaryAppService`/`secondaryAppService`), Container Apps പ്രഖ്യാപനങ്ങൾക്കായുള്ള റൂട്ടിംഗ് അല്ല. Container Apps-ന് ശരിയായി കോൺഫിഗർ ചെയ്ത ബാഹ്യ എൻഡ്‌പോയിന്റ് ആവശ്യമാണ്/ഫ്രണ്ട് ഡോർ, TLS/കസ്റ്റം ഡൊമെയ്ൻ റൂട്ടിംഗ്, ഹെൽത്ത് പ്രോബുകൾ എന്നിവ.

### 2. ഡാറ്റ ബാക്കപ്പും വീണ്ടെടുക്കലും

```bicep
// Backup configuration for critical data
resource backupVault 'Microsoft.DataProtection/backupVaults@2023-05-01' = {
  name: backupVaultName
  location: location
  identity: {
    type: 'SystemAssigned'
  }
  properties: {
    storageSettings: [
      {
        datastoreType: 'VaultStore'
        type: 'LocallyRedundant'
      }
    ]
  }
}

```

വോൾട്ട് മാത്രം ഉപയോഗിച്ച് ഒന്നും ബാക്കപ്പ് ചെയ്യപ്പെടുന്നില്ല. കോൺഫിഗർ ചെയ്യുക **വർക്ക്‌ലോഡിനായി പ്രത്യേകം പിന്തുണയ്ക്കുന്ന നയവും ബാക്കപ്പ് ഇൻസ്റ്റൻസും**, സോഴ്‌സ് അനുമതികൾ, നിലനിർത്തൽ കാലയളവ്, വീണ്ടെടുക്കൽ പരിശോധനകൾ എന്നിവയും ഉപയോഗിച്ച് [Azure Backup പിന്തുണാ മാട്രിസുകൾ](https://learn.microsoft.com/azure/backup/backup-support-matrix). ഹോസ്റ്റ് ചെയ്ത Azure OpenAI മോഡൽ വിന്യാസങ്ങൾക്കായി പൊതുവായ Azure Backup നയമില്ല. ഇൻഫ്രാസ്ട്രക്ചറും/മോഡൽ വിന്യാസ നിർവചനങ്ങളും സോഴ്‌സ് കൺട്രോളിൽ സൂക്ഷിക്കുക; അപ്‌ലോഡ് ചെയ്ത ഡോക്യുമെന്റുകൾ, ആപ്ലിക്കേഷൻ ഡാറ്റ, ഫൈൻ-ട്യൂണിംഗ് ആർട്ടിഫാക്റ്റുകൾ എന്നിവ ഓരോ ബാക്കിംഗ് സർവീസും പിന്തുണയ്ക്കുന്ന ബാക്കപ്പ്/എക്സ്പോർട്ട് സവിശേഷതകൾ ഉപയോഗിച്ച് സംരക്ഷിക്കുക. RPO/യും RTO-യും വ്യക്തമായി നിർവചിച്ച് പരീക്ഷിക്കുക.

## DevOps, CI/CD സംയോജനം

### 1. GitHub Actions വർക്ക്‌ഫ്ലോ

```yaml
# .github/workflows/deploy-ai-app.yml
name: Deploy AI Application

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Setup Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'
          
      - name: Install dependencies
        run: |
          pip install -r requirements.txt
          pip install pytest
          
      - name: Run tests
        run: pytest tests/
        
      - name: AI Safety Tests
        run: |
          python scripts/test_ai_safety.py
          python scripts/validate_prompts.py

```

ഇത് ഒരു വർക്ക്‌ഫ്ലോയുടെ **ടെസ്റ്റ്-മാത്രം ഭാഗമാണ്** നിങ്ങൾ സൃഷ്ടിച്ചിട്ടുണ്ടെന്ന് കരുതുന്നു `requirements.txt`, `tests/`, കൂടാതെ രണ്ട് സുരക്ഷാ സ്ക്രിപ്റ്റുകളും. ഓതന്റിക്കേഷൻ ചെയ്ത OIDC പ്രൊവിഷനിംഗ് ചേർക്കുക/വിന്യാസ ജോലികൾ [CI/CD പൈപ്പ്‌ലൈൻ കോൺഫിഗറേഷൻ](#cicd-pipeline-configuration)ഉൾപ്പെടുത്തി, `needs: test`വിശ്വസനീയമായ പുഷ്/മാനുവൽ ട്രിഗർ, സംരക്ഷിത GitHub പരിതസ്ഥിതികൾ എന്നിവയോടെ. വിശ്വസനീയമല്ലാത്ത pull request കോഡ് ക്ലൗഡ് ക്രെഡൻഷ്യലുകൾ ഉപയോഗിച്ച് വിന്യസിക്കരുത്. പുതിയ runner-ൽ തിരഞ്ഞെടുത്ത പ്രാദേശിക AZD പരിതസ്ഥിതി ഉണ്ടാകില്ല; പരിസ്ഥിതി/സബ്സ്ക്രിപ്ഷൻ/ലൊക്കേഷൻ ഇൻപുട്ടുകൾ നൽകുക, ഉപയോഗിക്കുക `azd auth login`മാത്രമല്ല `azure/login`.

### 2. ഇൻഫ്രാസ്ട്രക്ചർ സാധൂകരണം

```bash
# scripts/validate_infrastructure.sh
#!/bin/bash
set -euo pipefail

echo "Validating AI infrastructure deployment..."

# Requires Azure CLI login and the resource group selected explicitly.
: "${AZURE_RESOURCE_GROUP:?Set AZURE_RESOURCE_GROUP}"
: "${AZURE_OPENAI_NAME:?Set AZURE_OPENAI_NAME}"
: "${AZURE_OPENAI_CHAT_DEPLOYMENT:?Set the actual deployment name}"

# A successful empty list is not proof that resources exist.
types=("Microsoft.CognitiveServices/accounts" "Microsoft.Search/searchServices"
       "Microsoft.Storage/storageAccounts" "Microsoft.KeyVault/vaults")
for resource_type in "${types[@]}"; do
    count=$(az resource list --resource-group "$AZURE_RESOURCE_GROUP" \
        --resource-type "$resource_type" --query "length(@)" -o tsv)
    if [[ "$count" -lt 1 ]]; then
        echo "ERROR: No $resource_type found in $AZURE_RESOURCE_GROUP"
        exit 1
    fi
done

# Validate OpenAI model deployments
echo "Validating OpenAI model deployments..."
state=$(az cognitiveservices account deployment show \
  --name "$AZURE_OPENAI_NAME" --resource-group "$AZURE_RESOURCE_GROUP" \
  --deployment-name "$AZURE_OPENAI_CHAT_DEPLOYMENT" \
  --query "properties.provisioningState" -o tsv)
if [[ "$state" != "Succeeded" ]]; then
    echo "ERROR: Required model deployment is not provisioned successfully"
    exit 1
fi

echo "Infrastructure validation completed successfully!"
```

പ്രതീക്ഷിക്കേണ്ടത്: ആവശ്യമായ എല്ലാ തരങ്ങളും നിലവിലുണ്ടായിരിക്കുകയും പേരിട്ട മോഡൽ വിന്യാസം പ്രൊവിഷൻ ചെയ്തിരിക്കുകയും ചെയ്താൽ മാത്രമേ സീറോ എക്സിറ്റും പൂർത്തീകരണ സന്ദേശവും ലഭിക്കൂ. ഇത് ഇൻവെന്ററിയും/പ്രൊവിഷനിംഗ് നിലയും പരിശോധിക്കുന്നു; **അല്ല** റിസോഴ്‌സ് ആരോഗ്യം, കൃത്യമായ ടോപ്പോളജി, RBAC, നെറ്റ്‌വർക്ക് ലഭ്യത, അല്ലെങ്കിൽ മോഡലിന്റെ പ്രവർത്തനം. നിങ്ങളുടെ ആർക്കിടെക്ചറിന് അനുയോജ്യമായ പ്രതീക്ഷിത തരങ്ങൾ ക്രമീകരിക്കുക; തുടർന്ന് വേറിട്ട് ഓതന്റിക്കേഷൻ ചെയ്ത ആപ്ലിക്കേഷൻ റെഡിനസ് പരിശോധന നടത്തുക.

## പ്രൊഡക്ഷൻ തയ്യാറെടുപ്പ് പരിശോധനപ്പട്ടിക

### സുരക്ഷ ✅
- [ ] എല്ലാ സർവീസുകളും മാനേജ്ഡ് ഐഡന്റിറ്റികൾ ഉപയോഗിക്കുന്നു
- [ ] രഹസ്യങ്ങൾ Key Vault-ൽ സൂക്ഷിക്കുന്നു
- [ ] പ്രൈവറ്റ് എൻഡ്‌പോയിന്റുകൾ കോൺഫിഗർ ചെയ്തിട്ടുണ്ട്
- [ ] നെറ്റ്‌വർക്ക് സെക്യൂരിറ്റി ഗ്രൂപ്പുകൾ നടപ്പാക്കിയിട്ടുണ്ട്
- [ ] ഏറ്റവും കുറഞ്ഞ പ്രത്യേകാവകാശമുള്ള RBAC
- [ ] പബ്ലിക് എൻഡ്‌പോയിന്റുകളിൽ WAF പ്രവർത്തനക്ഷമമാണ്

### പ്രകടനം ✅
- [ ] ഓട്ടോ-സ്കെയിലിംഗ് കോൺഫിഗർ ചെയ്തിട്ടുണ്ട്
- [ ] കാഷിംഗ് നടപ്പാക്കിയിട്ടുണ്ട്
- [ ] ലോഡ് ബാലൻസിംഗ് സജ്ജമാക്കിയിട്ടുണ്ട്
- [ ] സ്റ്റാറ്റിക് ഉള്ളടക്കത്തിന് CDN
- [ ] ഡാറ്റാബേസ് കണക്ഷൻ പൂളിംഗ്
- [ ] ടോക്കൺ ഉപയോഗം ഒപ്റ്റിമൈസ് ചെയ്തിട്ടുണ്ട്

### മോണിറ്ററിംഗ് ✅
- [ ] Application Insights കോൺഫിഗർ ചെയ്തിട്ടുണ്ട്
- [ ] കസ്റ്റം മെട്രിക്കുകൾ നിർവചിച്ചിട്ടുണ്ട്
- [ ] അലേർട്ടിംഗ് നിയമങ്ങൾ സജ്ജമാക്കിയിട്ടുണ്ട്
- [ ] ഡാഷ്‌ബോർഡ് സൃഷ്ടിച്ചിട്ടുണ്ട്
- [ ] ഹെൽത്ത് ചെക്കുകൾ നടപ്പാക്കിയിട്ടുണ്ട്
- [ ] ലോഗ് നിലനിർത്തൽ നയങ്ങൾ

### വിശ്വാസ്യത ✅
- [ ] മൾട്ടി-റീജിയൻ വിന്യാസം
- [ ] ബാക്കപ്പ്, വീണ്ടെടുക്കൽ പദ്ധതി
- [ ] സർക്യൂട്ട് ബ്രേക്കറുകൾ നടപ്പാക്കിയിട്ടുണ്ട്
- [ ] റിട്രൈ നയങ്ങൾ കോൺഫിഗർ ചെയ്തിട്ടുണ്ട്
- [ ] സുഗമമായ ഡീഗ്രഡേഷൻ
- [ ] ഹെൽത്ത് ചെക്ക് എൻഡ്‌പോയിന്റുകൾ

### ചെലവ് മാനേജ്മെന്റ് ✅
- [ ] ബജറ്റ് അലേർട്ടുകൾ കോൺഫിഗർ ചെയ്തിട്ടുണ്ട്
- [ ] റിസോഴ്‌സുകൾ ശരിയായ വലുപ്പത്തിൽ ക്രമീകരിച്ചിട്ടുണ്ട്
- [ ] Dev/ടെസ്റ്റ് ഇളവുകൾ പ്രയോഗിച്ചു
- [ ] റിസർവ് ചെയ്ത ഇൻസ്റ്റൻസുകൾ വാങ്ങി
- [ ] ചെലവ് മോണിറ്ററിംഗ് ഡാഷ്‌ബോർഡ്
- [ ] പതിവായ ചെലവ് അവലോകനങ്ങൾ

### അനുസരണപാലനം ✅
- [ ] ഡാറ്റ റെസിഡൻസി ആവശ്യകതകൾ പാലിച്ചു
- [ ] ഓഡിറ്റ് ലോഗിംഗ് പ്രവർത്തനക്ഷമമാക്കി
- [ ] അനുസരണ നയങ്ങൾ പ്രയോഗിച്ചു
- [ ] സുരക്ഷാ അടിസ്ഥാന മാനദണ്ഡങ്ങൾ നടപ്പാക്കി
- [ ] പതിവായ സുരക്ഷാ വിലയിരുത്തലുകൾ
- [ ] സംഭവ പ്രതികരണ പദ്ധതി

## പ്രകടന ബെഞ്ച്മാർക്കുകൾ

### ഉദാഹരണ പ്രൊഡക്ഷൻ ലക്ഷ്യങ്ങൾ

ഇവ ചർച്ച ചെയ്ത് ലോഡ്-ടെസ്റ്റ് ചെയ്യേണ്ട ഉദാഹരണ SLO-കളാണ്; അളന്ന ബെഞ്ച്മാർക്കുകളോ ഉറപ്പുകളോ അല്ല. പ്രതികരണ ലാറ്റൻസി മോഡലിന്റെ/ഔട്ട്‌പുട്ട് ദൈർഘ്യത്തെ ആശ്രയിച്ചിരിക്കുന്നു; പ്രതിമാസ ടോക്കൺ ചെലവ് ട്രാഫിക്കിനെയും വിലകളെയും ആശ്രയിക്കുന്നു, ടോക്കൺ എണ്ണത്തെ മാത്രം അല്ല.

| മെട്രിക് | ലക്ഷ്യം | മോണിറ്ററിംഗ് |
|--------|--------|------------|
| **പ്രതികരണ സമയം** | < 2 സെക്കൻഡ് | Application Insights |
| **ലഭ്യത** | 99.9% | അപ്‌ടൈം മോണിറ്ററിംഗ് |
| **പിശക് നിരക്ക്** | < 0.1% | ആപ്ലിക്കേഷൻ ലോഗുകൾ |
| **മോഡൽ ചെലവ്** | < $500/മാസം (ഉദാഹരണ ബജറ്റ്) | ചെലവ് മാനേജ്മെന്റ് |
| **ഒരേസമയം ഉപയോഗിക്കുന്ന ഉപയോക്താക്കൾ** | 1000+ | 1000+ |
| **വീണ്ടെടുക്കൽ സമയം** | < 1 മണിക്കൂർ | ദുരന്ത വീണ്ടെടുക്കൽ പരിശോധനകൾ |

### ലോഡ് പരിശോധന

ലോഡ്-ടെസ്റ്റ് സ്ക്രിപ്റ്റിനുള്ള ഇന്റർഫേസ് രൂപരേഖയാണ് താഴെ നൽകിയിരിക്കുന്നത് **നിങ്ങൾ നടപ്പിലാക്കണം**; ഈ റിപ്പോസിറ്ററി നൽകുന്നില്ല `scripts/load_test.py`. തിരഞ്ഞെടുത്ത ലോഡ്-ടെസ്റ്റ് ടൂളിൽ പ്രവർത്തിപ്പിക്കുന്നതിന് മുമ്പ് അഭ്യർത്ഥന പേലോഡുകൾ, പ്രാമാണീകരണം, പ്രതിനിധാന ജോലിഭാരങ്ങൾ, പെർസെന്റൈൽ ലേറ്റൻസി/പിശക് സ്ഥിരീകരണങ്ങൾ, ചെലവ് പരിധി എന്നിവ നിർവചിക്കുക:

```bash
# Load testing script for AI applications
python scripts/load_test.py \
  --endpoint https://your-ai-app.azurewebsites.net \
  --concurrent-users 100 \
  --duration 300 \
  --ramp-up 60
```

## 🤝 കമ്മ്യൂണിറ്റിയുടെ മികച്ച രീതികൾ

Microsoft Foundry Discord കമ്മ്യൂണിറ്റിയിൽ നിന്നുള്ള പ്രതികരണങ്ങളെ അടിസ്ഥാനമാക്കി:

### കമ്മ്യൂണിറ്റിയുടെ പ്രധാന ശുപാർശകൾ:

1. **ചെറുതായി തുടങ്ങി ക്രമേണ വികസിപ്പിക്കുക**: അടിസ്ഥാന SKU-കളിൽ തുടങ്ങി യഥാർത്ഥ ഉപയോഗത്തെ അടിസ്ഥാനമാക്കി വികസിപ്പിക്കുക
2. **എല്ലാം നിരീക്ഷിക്കുക**: ആദ്യ ദിവസം മുതൽ സമഗ്രമായ നിരീക്ഷണം സജ്ജമാക്കുക
3. **സുരക്ഷ ഓട്ടോമേറ്റ് ചെയ്യുക**: ഏകരൂപമായ സുരക്ഷയ്ക്കായി ഇൻഫ്രാസ്ട്രക്ചർ ആസ് കോഡ് ഉപയോഗിക്കുക
4. **സമഗ്രമായി പരിശോധിക്കുക**: നിങ്ങളുടെ പൈപ്പ്‌ലൈനിൽ AI-നിർദ്ദിഷ്ട പരിശോധന ഉൾപ്പെടുത്തുക
5. **ചെലവുകൾക്കായി ആസൂത്രണം ചെയ്യുക**: ടോക്കൺ ഉപയോഗം നിരീക്ഷിച്ച് നേരത്തേ ബജറ്റ് അലേർട്ടുകൾ സജ്ജമാക്കുക

### ഒഴിവാക്കേണ്ട പൊതുവായ പിഴവുകൾ:

- ❌ കോഡിൽ API കീകൾ ഹാർഡ്‌കോഡ് ചെയ്യുന്നത്
- ❌ ശരിയായ നിരീക്ഷണം സജ്ജമാക്കാതിരിക്കുന്നത്
- ❌ ചെലവ് ഒപ്റ്റിമൈസേഷൻ അവഗണിക്കുന്നത്
- ❌ പരാജയ സാഹചര്യങ്ങൾ പരിശോധിക്കാതിരിക്കുന്നത്
- ❌ ഹെൽത്ത് ചെക്കുകളില്ലാതെ വിന്യസിക്കുന്നത്

## AZD AI CLI കമാൻഡുകളും എക്സ്റ്റൻഷനുകളും

പ്രൊഡക്ഷൻ AI വർക്ക്ഫ്ലോകൾ ലളിതമാക്കുന്ന AI-നിർദ്ദിഷ്ട കമാൻഡുകളുടെയും എക്സ്റ്റൻഷനുകളുടെയും വളർന്നുവരുന്ന ഒരു കൂട്ടം AZD-യിൽ ഉൾപ്പെടുന്നു. AI ജോലിഭാരങ്ങൾക്കായുള്ള പ്രാദേശിക വികസനത്തിനും പ്രൊഡക്ഷൻ വിന്യാസത്തിനും ഇടയിലുള്ള വിടവ് ഈ ടൂളുകൾ നികത്തുന്നു.

> **Foundry GA അപ്‌ഡേറ്റ് (2026-11-09):** ഈ `microsoft.foundry` ബണ്ടിൽ ലഭ്യതയിലെത്തി **1.0 / പൊതുവായ** തീയതിയിൽ [2026 നവംബർ 5](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). ഈ വർക്ക്ഫ്ലോയ്ക്ക് **`azd >= 1.37.0`** ഉപയോഗിക്കുക. ഇതിന് മുമ്പുള്ള `azd 1.37.2`, agents beta.23, evaluations beta.2 എന്നിവയുടെ അവലോകനം നിലവിലെ ബണ്ടിൽ പതിപ്പായി അല്ല, മൈഗ്രേഷൻ ചരിത്രമായി താഴെ നിലനിർത്തിയിരിക്കുന്നു. ഇത് ഒരു ഡോക്യുമെന്റേഷൻ/സ്രോതസ്സ് അവലോകനമാണ്; തത്സമയ വിന്യാസ പരിശോധനയോ എല്ലാ ഐച്ഛിക എക്സ്റ്റൻഷനുകളും API-കളും പ്രിവ്യൂ സവിശേഷതകളും GA ആണെന്ന അവകാശവാദമോ അല്ല.

### AI-ക്കായുള്ള AZD എക്സ്റ്റൻഷനുകൾ

AI-നിർദ്ദിഷ്ട ശേഷികൾ ചേർക്കാൻ AZD ഒരു എക്സ്റ്റൻഷൻ സംവിധാനം ഉപയോഗിക്കുന്നു. എക്സ്റ്റൻഷനുകൾ ഇൻസ്റ്റാൾ ചെയ്യാനും നിയന്ത്രിക്കാനും ഉപയോഗിക്കുക:

```bash
# List all available extensions (including AI)
azd extension list

# Inspect installed versions
azd version
azd ext list --installed

# Install the GA Foundry bundle
azd ext install microsoft.foundry

# Install the separate Foundry evaluations extension
azd extension install azure.ai.evaluations

# Install the fine-tuning extension
azd extension install azure.ai.finetune

# Install the custom models extension
azd extension install azure.ai.models

# Upgrade the Foundry bundle
azd ext upgrade microsoft.foundry
```

**ലഭ്യമായ AI എക്സ്റ്റൻഷനുകൾ:**

| എക്സ്റ്റൻഷൻ | ഉദ്ദേശ്യം | നില |
|-----------|---------|--------|
| `microsoft.foundry` | താഴെപ്പറയുന്ന ഏഴ് പ്രധാന എക്സ്റ്റൻഷനുകളും ഇൻസ്റ്റാൾ ചെയ്യുന്ന മെറ്റാ-പാക്കേജ്; ഇതിന് സ്വന്തമായി കമാൻഡ് ഗ്രൂപ്പില്ല | GA ബണ്ടിൽ 1.0 |
| `azure.ai.agents` | `azd ai agent`: ഏജന്റ് സജ്ജീകരണം, പ്രാദേശിക നിർവഹണം, പ്രവർത്തനങ്ങൾ | ഉൾപ്പെടുത്തിയിരിക്കുന്നു; സ്വതന്ത്ര പതിപ്പുകളുണ്ട് |
| `azure.ai.connections` | `azd ai connection`: പ്രോജക്റ്റ് കണക്ഷനുകൾ | ഉൾപ്പെടുത്തിയിരിക്കുന്നു; സ്വതന്ത്ര പതിപ്പുകളുണ്ട് |
| `azure.ai.inspector` | `azd ai inspector`: പ്രാദേശിക Agent Inspector UI | ഉൾപ്പെടുത്തിയിരിക്കുന്നു; സ്വതന്ത്ര പതിപ്പുകളുണ്ട് |
| `azure.ai.projects` | `azd ai project`: പ്രോജക്റ്റ് ഉറവിടങ്ങളും മോഡൽ വിന്യാസങ്ങളും | ഉൾപ്പെടുത്തിയിരിക്കുന്നു; സ്വതന്ത്ര പതിപ്പുകളുണ്ട് |
| `azure.ai.routines` | `azd ai routine`: ഷെഡ്യൂളുകളും ട്രിഗറുകളും | ഉൾപ്പെടുത്തിയിരിക്കുന്നു; സ്വതന്ത്ര പതിപ്പുകളുണ്ട് |
| `azure.ai.skills` | `azd ai skill`: വീണ്ടും ഉപയോഗിക്കാവുന്ന പെരുമാറ്റ മാർഗനിർദേശങ്ങൾ | ഉൾപ്പെടുത്തിയിരിക്കുന്നു; സ്വതന്ത്ര പതിപ്പുകളുണ്ട് |
| `azure.ai.toolboxes` | `azd ai toolbox`: പതിപ്പുകളുള്ള ടൂൾ ശേഖരങ്ങൾ | ഉൾപ്പെടുത്തിയിരിക്കുന്നു; സ്വതന്ത്ര പതിപ്പുകളുണ്ട് |
| `azure.ai.evaluations` | മൂല്യനിർണയ ഡാറ്റാസെറ്റുകൾ, മൂല്യനിർണയകർ, ഇവാൽ ഗ്രൂപ്പുകൾ, റണ്ണുകൾ | വേറെ ഇൻസ്റ്റാളേഷൻ/റിലീസ് |
| `azure.ai.dataset` | ഡാറ്റാസെറ്റ് രജിസ്ട്രേഷനും പതിപ്പുനിർവഹണവും | വേറെ ഇൻസ്റ്റാളേഷൻ/റിലീസ് |
| `azure.ai.finetune` | Foundry മോഡൽ ഫൈൻ-ട്യൂണിംഗ് | വേറെ ഇൻസ്റ്റാളേഷൻ/റിലീസ് |
| `azure.ai.models` | Foundry കസ്റ്റം മോഡലുകൾ | വേറെ ഇൻസ്റ്റാളേഷൻ/റിലീസ് |

ഇൻസ്റ്റാൾ ചെയ്യുന്നത് `azure.ai.agents` വേർതിരിച്ചും ഇപ്പോഴും പിന്തുണയ്ക്കുന്നു; അതിന്റെ ഡിപെൻഡൻസികളും ഇൻസ്റ്റാൾ ചെയ്യും. GA വർക്ക്ഫ്ലോയ്ക്കുള്ള ഈ കോഴ്‌സിന്റെ സ്ഥിരസ്ഥിതി ബണ്ടിലാണ്. ബണ്ടിലിന്റെ GA നില, അതിലെ ഘടകങ്ങളുടെ ഐച്ഛിക സവിശേഷതകൾക്കെല്ലാം റിലീസ്-നില ഉറപ്പുനൽകുന്നില്ല. കാണുക [എക്സ്റ്റൻഷൻ പാക്കേജിംഗും സ്ഥിരീകരണവും](https://learn.microsoft.com/azure/foundry/agents/how-to/install-cli-foundry-extensions) അവ ഉപയോഗിക്കുന്നതിന് മുമ്പ് ഇൻസ്റ്റാൾ ചെയ്ത കമാൻഡ് സഹായം പരിശോധിക്കുക.

> ആദ്യം കോർ CLI അപ്‌ഗ്രേഡ് ചെയ്യുക `azd update` അല്ലെങ്കിൽ അനുയോജ്യമായ [ഇൻസ്റ്റാളേഷൻ/അപ്‌ഡേറ്റ് രീതി](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd), തുടർന്ന് പ്രവർത്തിപ്പിക്കുക `azd ext upgrade microsoft.foundry`. വേർതിരിച്ച് ഇൻസ്റ്റാൾ ചെയ്ത evaluations ആവശ്യമായപ്പോൾ അപ്‌ഡേറ്റ് ചെയ്യുക `azd ext upgrade azure.ai.evaluations`. കോറിൽ `azd upgrade` കമാൻഡ് ഇല്ല. പ്രൊഡക്ഷൻ ഓട്ടോമേഷനിൽ സ്വതന്ത്ര പതിപ്പുകളുള്ള എക്സ്റ്റൻഷനുകൾ രേഖപ്പെടുത്തി അവലോകനം ചെയ്യുക; അപ്‌ഗ്രേഡ് പഴയ കോൺഫിഗറേഷൻ സ്വയമേവ മൈഗ്രേറ്റ് ചെയ്യില്ല.

### സമീപകാല റിലീസ് മാറ്റങ്ങളും പരിഹാരങ്ങളും

| റിലീസ് | ഈ കോഴ്‌സിനുള്ള മാറ്റങ്ങൾ |
|---------|------------------------------|
| `microsoft.foundry` 1.0 GA (2026-11-05) | ഏഴ് എക്സ്റ്റൻഷനുകളുള്ള ബണ്ടിൽ സ്ഥിരസ്ഥിതിയായി ഉപയോഗിക്കുക; ഏജന്റിന്റെ/വിന്യാസ ക്രമീകരണങ്ങൾ `azure.yaml`ൽ നിലനിർത്തുക, Agent Inspector ഉപയോഗിച്ച് പ്രാദേശികമായി പരിശോധിക്കുക, വിദൂര Foundry ബിൽഡിനായി കോഡ് അപ്‌ലോഡ് ചെയ്യുക. evaluations പ്രത്യേകം ഇൻസ്റ്റാൾ ചെയ്യുകയും CI റണ്ണറുകളിൽ ആവശ്യമായ എക്സ്റ്റൻഷനുകൾ വീണ്ടും ഇൻസ്റ്റാൾ ചെയ്യുകയും ചെയ്യുക. |
| `azd 1.37.0` | സ്ഥിരമായ deployment-preview API-കൾ ചേർക്കുകയും ബന്ധമില്ലാത്ത `azure.yaml` ക്രമീകരണങ്ങൾ മാറ്റിയെഴുതുന്ന എക്സ്റ്റൻഷൻ എഡിറ്റുകൾ പരിഹരിക്കുകയും ചെയ്യുന്നു. |
| `azd 1.37.1` | എക്സ്റ്റൻഷനുകളിലുടനീളമുള്ള Ctrl+C പ്രചരണം പരിഹരിക്കുകയും റദ്ദാക്കൽ/ടൈംഔട്ടുകളെ പൊതുവായ പരാജയങ്ങളിൽ നിന്ന് വേർതിരിക്കുകയും ചെയ്യുന്നു. |
| `azd 1.37.2` | പ്രൊവിഷനിംഗ് സാധൂകരണം മെച്ചപ്പെടുത്തുന്നു: നിർണായക മുന്നറിയിപ്പുകൾക്ക് ഡിഫോൾട്ടായി **ഇല്ല**, എന്ന നിലയിൽ സജ്ജമാക്കുന്നു; ശ്രദ്ധയില്ലാത്ത റണ്ണുകളിൽ സ്ഥിരീകരണമില്ലെങ്കിൽ പരാജയപ്പെടും, റദ്ദാക്കുമ്പോൾ പ്രൊവിഷനുശേഷമുള്ള ഹുക്കുകൾ ഒഴിവാക്കും. ആ ആൽഫ സവിശേഷത പ്രവർത്തനക്ഷമമാക്കിയിരിക്കുമ്പോൾ Deployment Stacks deny ലിസ്റ്റുകളിലെ പരിഹരിക്കപ്പെടാത്ത പരിസ്ഥിതി മൂല്യങ്ങളും പരിഹരിക്കുന്നു. |
| ഏജന്റുകൾ `beta.22` | മൂല്യനിർണയം ഇതിലേക്കു മൈഗ്രേറ്റ് ചെയ്യുന്നു `azd ai eval`, ഒപ്റ്റിമൈസേഷൻ GA v1 API-യിലേക്ക് മാറ്റുന്നു, ബഹുവചന `toolboxes`ആവശ്യപ്പെടുന്നു, കൂടാതെ managed-harness, voice, ദീർഘകാല പ്രവർത്തന പ്രിവ്യൂ ഓപ്റ്റ്-ഇൻകൾ വേർതിരിക്കുന്നു. പരിസ്ഥിതി-നിർദ്ദിഷ്ട മോഡൽ തിരഞ്ഞെടുപ്പും toolbox പ്രാമാണീകരണവും പരിഹരിക്കുന്നു. |
| ഏജന്റുകൾ `beta.23` | പ്രദർശിപ്പിക്കുന്നു `init --harness`; A2A 0.3 ഉത്തര ഔട്ട്പുട്ട്, അസാധുവായ prompt-agent പാതകൾ/ഇൻഫ്രാസ്ട്രക്ചർ ലെയറുകളിലെ മോഡ്യൂളുകൾ, ആക്ടിവേഷൻ-ടൈംഔട്ട് ഡയഗ്നോസ്റ്റിക്സ്, നിലനിർത്തിയ ഡെവലപ്പർ RBAC മുന്നറിയിപ്പുകൾ എന്നിവ പരിഹരിക്കുന്നു. |
| മൂല്യനിർണയങ്ങൾ `beta.2` | camelCase മൂല്യനിർണയ കോൺഫിഗറേഷൻ ആവശ്യപ്പെടുന്നു, സ്റ്റാറ്റിക്/സിമുലേറ്റഡ് സംഭാഷണ രചനയും വ്യക്തമായ പ്രാദേശിക-ഫയൽ ഉറവിടങ്ങളും ചേർക്കുന്നു; ഡാറ്റാസെറ്റ് ഐഡന്റിറ്റി/പതിപ്പ് കൈകാര്യം ചെയ്യൽ, ഗുണനിലവാര-ഗേറ്റ് എണ്ണങ്ങൾ, പരാജയപ്പെട്ട റൺ ഡയഗ്നോസ്റ്റിക്സ് എന്നിവ പരിഹരിക്കുന്നു. |

ഒരു ഏജന്റ് ആക്ടിവേഷൻ ടൈംഔട്ട് **അല്ല** വിന്യാസം പരാജയപ്പെട്ടുവെന്ന് തെളിയിക്കുന്നത്: വീണ്ടും ശ്രമിക്കുന്നതിന് മുമ്പ് ശ്രമിച്ച പതിപ്പും അതിന്റെ നിലയും പരിശോധിക്കുക. പ്രൊവിഷനിംഗ് വിജയിച്ചാലും ഡെവലപ്പർ RBAC മുന്നറിയിപ്പുകൾ നിലനിൽക്കാം; ആ ഡെവലപ്പറായി പ്രവർത്തിപ്പിക്കുന്നതിന് മുമ്പ് ആവശ്യമായ ആക്സസ് പരിഹരിക്കുക.

മുകളിലെ ബീറ്റ വരികൾ മുൻകാല പരിഹാരങ്ങളും മൈഗ്രേഷൻ അതിരുകളും വിവരിക്കുന്നവയാണ്; പുതിയ പ്രോജക്റ്റുകൾ ആ പതിപ്പുകളിൽ ഉറപ്പിച്ച് നിർത്തണമെന്ന ആവശ്യമല്ല.

ഉറവിടങ്ങൾ: [Foundry GA പ്രഖ്യാപനം](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/), [AZD റിലീസുകൾ](https://github.com/Azure/azure-dev/releases), [agents beta.23 റിലീസ്](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.23), [agents beta.22 മൈഗ്രേഷൻ](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.22), കൂടാതെ [evaluations beta.2 റിലീസ്](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-evaluations_1.0.0-beta.2).

**ബണ്ടിലിലുള്ള `skills` യും `connections` എക്സ്റ്റൻഷനുകൾ എന്തൊക്കെയാണ്?**

ഇവ കോർ ബണ്ടിലിനൊപ്പം ഇൻസ്റ്റാൾ ചെയ്യപ്പെടുന്നുവെങ്കിലും വ്യത്യസ്ത ആവശ്യങ്ങൾക്കാണ്:

- **`azure.ai.skills`** — ഒരു **skill** ഏജന്റുകൾക്കായി വീണ്ടും ഉപയോഗിക്കാവുന്ന പെരുമാറ്റ മാർഗനിർദേശങ്ങൾ പാക്കേജ് ചെയ്യുന്നു. പകർത്തുന്നതിനുപകരം അവലോകനം ചെയ്ത നിർദേശങ്ങൾ ഏജന്റുകൾക്കിടയിൽ പങ്കിടുക. ഒരു skill സ്വയം ടൂൾ നടപ്പിലാക്കുകയോ ഡാറ്റയിലേക്കുള്ള ആക്സസ് അനുവദിക്കുകയോ ചെയ്യുന്നില്ല; ടൂൾ നിർവഹണത്തിന് toolboxes-ഉം ആപ്ലിക്കേഷൻ കോഡും ഉപയോഗിക്കുക.
- **`azure.ai.connections`** — ഒരു **connection** നിങ്ങളുടെ Foundry പ്രോജക്റ്റിനെയും ഏജന്റുകൾക്ക് ആവശ്യമായ ബാഹ്യ ഉറവിടത്തെയും ബന്ധിപ്പിക്കുന്ന നിയന്ത്രിത ലിങ്കാണ്—ഒരു ഡാറ്റാ ഉറവിടം (Azure AI Search പോലുള്ളത്), ഒരു ടൂൾ എൻഡ്‌പോയിന്റ്, അല്ലെങ്കിൽ മറ്റൊരു സേവനം. കണക്ഷനുകൾ കേന്ദ്രീകരിക്കുന്നത് *എവിടെ* എന്നും *എങ്ങനെ* എന്നും ഏജന്റുകൾ ഡാറ്റ ആക്സസ് ചെയ്യുന്നു എന്നതാണ്; അതുവഴി ക്രെഡൻഷ്യലുകളും എൻഡ്‌പോയിന്റുകളും കോഡിലുടനീളം ചിതറാതെ ഭരണനിയന്ത്രണമുള്ള ഒരിടത്ത് നിലനിൽക്കും.

നിങ്ങളുടെ ആദ്യ ഏജന്റിനെ വിന്യസിക്കാൻ ബണ്ടിലിലെ എല്ലാ ശേഷികളും കോൺഫിഗർ ചെയ്യേണ്ടതില്ല. ഏജന്റുകൾക്ക് പൊതുവായ പെരുമാറ്റ മാർഗനിർദേശങ്ങൾ പങ്കിടുമ്പോൾ skills-ഉം ബാഹ്യ ഉറവിടങ്ങൾ പങ്കിടുമ്പോൾ connections-ഉം ഉപയോഗിക്കുക.

### ഇതുപയോഗിച്ച് ഏജന്റ് പ്രോജക്റ്റുകൾ ആരംഭിക്കൽ `azd ai agent init`

ഈ `azd ai agent init` കമാൻഡ് ഒരു Microsoft Foundry agent പ്രോജക്റ്റിന്റെ അടിസ്ഥാന ഘടന സൃഷ്ടിക്കുന്നു. Python 3.13+-ഉം നിലവിലെ uv-ഉം ഉപയോഗിച്ചുള്ള പ്രവർത്തിപ്പിക്കാവുന്ന കോഡ്-വിന്യാസ ഉദാഹരണത്തിന്, [GA hosted-agent മാർഗനിർദേശം](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)പിന്തുടരുക. താഴെയുള്ള കമാൻഡുകൾ പകരം **നിങ്ങളുടെ സ്വന്തം** നിലവിലെ `azure.yaml` പ്രോജക്റ്റ് ടെംപ്ലേറ്റ് സ്വീകരിക്കുന്നത് കാണിക്കുന്നു; പേരെടുത്തിരിക്കുന്ന പ്രാദേശിക ടെംപ്ലേറ്റ് ഈ കോഴ്‌സ് നൽകുന്നില്ല:

```bash
# Initialize a new agent project from a local project template
azd ai agent init --template ./templates/support-agent/azure.yaml

# Initialize and target a specific Foundry project
azd ai agent init --template ./templates/support-agent/azure.yaml --project-id <foundry-project-id>

# Adopt the template into a different directory
azd ai agent init --template ./templates/support-agent/azure.yaml --src ./agents/my-agent
```

**പ്രധാന ഫ്ലാഗുകൾ:**

| ഫ്ലാഗ് | വിവരണം |
|------|-------------|
| `-t, --template` | ഒരു `azure.yaml` പ്രോജക്റ്റ് ഡോക്യുമെന്റിലേക്കുള്ള പാതയോ പിന്തുണയ്ക്കുന്ന GitHub URI-യോ |
| `-p, --project-id` | നിങ്ങളുടെ azd പരിസ്ഥിതിക്കുള്ള നിലവിലുള്ള Microsoft Foundry Project ID |
| `-s, --src` | സൃഷ്ടിച്ച ഏജന്റുകൾക്കുള്ള ഉറവിട ഡയറക്ടറി, അല്ലെങ്കിൽ പ്രോജക്റ്റ് സ്വീകരിക്കുമ്പോഴുള്ള ലക്ഷ്യ ഡയറക്ടറി |
| `--deploy-mode code` | പ്രാദേശിക കണ്ടെയ്നർ നിർമ്മിക്കുന്നതിനുപകരം വിദൂര Foundry ബിൽഡിനായി സോഴ്‌സ് അപ്‌ലോഡ് ചെയ്യുക |
| `--model-deployment` | ഇനിഷ്യലൈസേഷൻ സമയത്ത് പേരുള്ള നിലവിലുള്ള മോഡൽ വിന്യാസം വീണ്ടും ഉപയോഗിക്കുക |
| `--kind` | ഒരു `hosted`, `prompt`അല്ലെങ്കിൽ പ്രിവ്യൂ `prompt-voice` ഏജന്റ് ഇനിഷ്യലൈസ് ചെയ്യുക |
| `--harness` | ഇതിനായുള്ള ഐച്ഛിക നിർവഹണ ഹാർണസ് `--kind prompt`; ഇതിന് പ്രിവ്യൂ ഓപ്റ്റ്-ഇൻ ആവശ്യമാണ് |
| `-e, --environment` | ഉപയോഗിക്കേണ്ട azd പരിസ്ഥിതി |

`--manifest`/`-m` ഇത് ഒഴിവാക്കേണ്ട പഴയ അപരനാമമാണ് `--template`/`-t`; ഫ്ലാഗിന്റെ പേര് മാറ്റുന്നത് പഴയ മാനിഫെസ്റ്റിനെ നിലവിലെ പ്രോജക്റ്റ് ഡോക്യുമെന്റാക്കി മാറ്റില്ല. `--host containerapp` നിലവിലെ agent-init ഫ്ലാഗല്ല. സാധാരണ Container Apps ആപ്ലിക്കേഷനായി, `azd init --template` എന്ന് പ്രഖ്യാപിക്കുന്ന ടെംപ്ലേറ്റിനൊപ്പം ഉപയോഗിക്കുക `host: containerapp`.

കൃത്യമായി ഒരു `azure.ai.project` സേവനമുള്ള നിലവിലുള്ള പ്രോജക്റ്റിനായി, `azd ai agent add support-agent --file ./agents/support-agent.yaml` പ്രൊവിഷനിംഗോ വിന്യാസമോ ചെയ്യാതെ നേരിട്ടുള്ള ഏജന്റ് നിർവചനം ചേർക്കുകയോ പുതുക്കുകയോ ചെയ്യുന്നു. റൺടൈം കമാൻഡുകൾ പഴയ implicit `agent.yaml`/AgentManifest-ഉം nested service `config:` നിർവചനങ്ങളും നിരസിക്കുന്നു; അവയെ നിലവിലെ `azure.ai.agent` സേവനത്തിലേക്ക് മൈഗ്രേറ്റ് ചെയ്യുക. init ഒരു `cd` അടുത്ത ഘട്ടം പ്രദർശിപ്പിക്കുമ്പോൾ, `azd up`ന് മുമ്പ് അത് പ്രവർത്തിപ്പിക്കുക: init നിങ്ങളുടെ ഷെൽ ഡയറക്ടറി മാറ്റില്ല.

**പ്രൊഡക്ഷൻ ടിപ്പ്**: ഉപയോഗിക്കുക `--project-id` നിലവിലുള്ള Foundry പ്രോജക്റ്റിലേക്ക് നേരിട്ട് കണക്റ്റ് ചെയ്യാൻ; തുടക്കം മുതൽ നിങ്ങളുടെ ഏജന്റ് കോഡും ക്ലൗഡ് ഉറവിടങ്ങളും ബന്ധിപ്പിച്ചുനിർത്താം.

#### ഐച്ഛിക പ്രിവ്യൂ സവിശേഷതകൾ

Managed harness, voice, ദീർഘകാല invocation എന്നിവ ഡിഫോൾട്ടായി പ്രത്യേകം പ്രവർത്തനരഹിതമാണ്. ആവശ്യമുള്ള സവിശേഷതയ്ക്കുള്ള സ്വിച്ച് മാത്രം ഇതിൽ സജ്ജമാക്കുക: **ഷെൽ/CI പ്രോസസിന്റെ പരിസ്ഥിതി**, ഉപയോഗിച്ച്; `azd env set`:

| സവിശേഷത | പ്രോസസ് പരിസ്ഥിതി വേരിയബിൾ |
|---------|------------------------------|
| Managed harness (`init --kind prompt --harness ...`) | `AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` |
| Voice (`init --kind prompt-voice`) | `AZD_ALPHA_ENABLE_AGENTS_VOICE=true` |
| ദീർഘകാല invocation | `AZD_ALPHA_ENABLE_AGENTS_LONG_RUNNING=true` |

ഉദാഹരണത്തിന്, `export AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` Bash-ലോ `$env:AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS = "true"` PowerShell-ലോ പ്രസക്തമായ കമാൻഡ് പ്രവർത്തിപ്പിക്കുന്നതിന് മുമ്പ് ഉപയോഗിക്കുക. ഒരു സ്വിച്ച് മറ്റുള്ളവ പ്രവർത്തനക്ഷമമാക്കില്ല. എല്ലാ പ്രിവ്യൂ സ്വിച്ചുകളും പരിമിതികളും അറിയാൻ കാണുക [റിലീസ് ചെയ്ത agents README](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/README.md) .

### ഏജന്റിന്റെ ലൈഫ്‌സൈക്കിൾ കൈകാര്യം ചെയ്യൽ

ബണ്ടിലിലെ `azure.ai.agents` എക്സ്റ്റൻഷൻ പ്രാദേശിക പരിശോധനയെയും വിന്യസിച്ച ഏജന്റുകളുടെ പ്രവർത്തനങ്ങളെയും പിന്തുണയ്ക്കുന്നു. ഗുണനിലവാരം അളക്കാൻ `azure.ai.evaluations` വേറെ ഇൻസ്റ്റാൾ ചെയ്യുക:

```bash
# Start the local agent and Agent Inspector (leave running)
azd ai agent run

# From a second terminal in the project directory
azd ai agent invoke --local "Explain how this agent is deployed."

# Invoke a deployed agent and view server response timing
# (total latency and time to first byte)
azd ai agent invoke

# Show the live endpoint configuration before changing it
azd ai agent endpoint show

# Download the deployed source of a code-based hosted agent
# (with SHA-256 verification)
azd ai agent code download

# Delete a hosted agent and all of its versions
# (--force terminates active sessions)
azd ai agent delete --force
```

**ഒറ്റനോട്ടത്തിൽ ലൈഫ്‌സൈക്കിൾ:**

| ഘട്ടം | കമാൻഡ് | പ്രൊഡക്ഷൻ ഉപയോഗം |
|-------|---------|----------------|
| പ്രാദേശിക പരിശോധന | `azd ai agent run`, തുടർന്ന് `azd ai agent invoke --local "Test prompt"` | വിന്യാസത്തിന് മുമ്പ് അഭ്യർത്ഥനകളും പ്രതികരണങ്ങളും പരിശോധിക്കുക; Azure മോഡൽ കോളുകൾക്ക് ഇപ്പോഴും ചെലവുണ്ടാകും |
| വിന്യസിക്കുക | `azd deploy` | കോഡ് മോഡിൽ, അപ്‌ലോഡ് ചെയ്ത സോഴ്‌സ് Foundry-യിൽ വിദൂരമായി ബിൽഡ് ചെയ്യുക |
| പരിശോധിക്കുക | `azd ai agent invoke` | പ്രതികരണങ്ങൾ സാധൂകരിക്കുകയും റിലീസിന് മുമ്പ് ലേറ്റൻസി അളക്കുകയും ചെയ്യുക |
| രോഗനിർണയം നടത്തുക | `azd ai agent doctor`, `azd ai agent monitor --follow` | സജ്ജീകരണ/അനുമതികൾ പരിശോധിച്ച് ഏജന്റ് ലോഗുകൾ സ്ട്രീം ചെയ്യുക |
| പരിശോധിക്കുക | `azd ai agent endpoint show` | എൻഡ്‌പോയിന്റ് പ്രാമാണീകരണ/കോൺഫിഗറേഷൻ അവലോകനം ചെയ്യുക; ബ്രേക്കിംഗ് മാറ്റങ്ങൾ നേരത്തേ കണ്ടെത്തുക |
| അളക്കുക | `azd ai eval init`, `generate`, `run start` | ആവർത്തിക്കാവുന്ന മൂല്യനിർണയങ്ങൾ നിർവചിക്കുകയും വിന്യസിക്കുകയും പ്രവർത്തിപ്പിക്കുകയും ചെയ്യുക |
| മെച്ചപ്പെടുത്തുക | `azd ai agent optimize --eval <evaluation-name> --optimize-model <optimizer-deployment>` | ഏജന്റിനെ ഒപ്റ്റിമൈസ് ചെയ്യാൻ അനുയോജ്യമായ മൂല്യനിർണയം വീണ്ടും ഉപയോഗിക്കുക |
| വീണ്ടെടുക്കുക | `azd ai agent code download` | ഓഡിറ്റിനായി കൃത്യമായ വിന്യസിച്ച സോഴ്‌സ് വീണ്ടെടുക്കുക/തിരികെ പഴയ നിലയിലാക്കുക |
| പിൻവലിക്കുക | `azd ai agent delete --force` | ഏജന്റിനെയും അതിന്റെ പതിപ്പുകളെയും ക്രമമായി നീക്കം ചെയ്യുക |

> പ്രവർത്തിപ്പിക്കുക `azd ai agent --help` നിങ്ങൾ ഇൻസ്റ്റാൾ ചെയ്ത പതിപ്പിലെ കമാൻഡുകൾ പരിശോധിക്കാൻ. ബണ്ടിൽ GA ആണ്; സ്വതന്ത്രമായി നിയന്ത്രിക്കുന്ന പ്രിവ്യൂ സവിശേഷതകൾ ഇപ്പോഴും ഓപ്റ്റ്-ഇൻ ആണ്. ക്ലീൻഅപ്പിന് മുമ്പ് ഏജന്റ് ഇല്ലാതാക്കുന്നതും പ്രോജക്റ്റ് ഇല്ലാതാക്കുന്നതും തമ്മിലുള്ള വ്യത്യാസം മനസ്സിലാക്കുക: `azd down` പുതുതായി സൃഷ്ടിച്ച പ്രോജക്റ്റിന്റെ റിസോഴ്‌സ് ഗ്രൂപ്പ് ഇല്ലാതാക്കും; എന്നാൽ വീണ്ടും ഉപയോഗിച്ച പ്രോജക്റ്റിലെ ഉറവിടങ്ങൾ നിലനിർത്തും. പിന്തുടരുക [ക്ലീൻഅപ്പ് മാർഗനിർദേശം](../chapter-02-ai-development/microsoft-foundry-integration.md#7-clean-up-deliberately).

`endpoint show` hosted, prompt, voice ഏജന്റുകളെ പിന്തുണയ്ക്കുന്നു; എന്നാൽ എൻഡ്‌പോയിന്റ് അപ്‌ഡേറ്റുകൾ hosted ഏജന്റുകൾക്ക് മാത്രമാണ്. workflow ഏജന്റുകൾ പിന്തുണയ്ക്കുന്നില്ല. കോഡ് ഡൗൺലോഡും മുകളിലെ hosted-agent പിൻവലിക്കൽ ഉദാഹരണവും എല്ലാ ഏജന്റ് തരങ്ങൾക്കുമുള്ള പൊതുവായ പ്രവർത്തനങ്ങളല്ല.

#### മൂല്യനിർണയ മൈഗ്രേഷനും ഗുണനിലവാര പരിശോധനകളും

agents **1.0.0-beta.22 (2026-10-23)**, ലെഗസി `azd ai agent eval` കമാൻഡുകൾ മുൻകാല മൂല്യനിർണയ വർക്ക്ഫ്ലോയ്ക്ക് പകരം മൈഗ്രേഷൻ മാർഗനിർദേശം നൽകുന്നു. പഴയ `eval generate --dataset ...` ഉദാഹരണങ്ങൾ പകർത്തരുത്: മൂല്യനിർണയം ഇപ്പോൾ ഇതിന്റെ കീഴിലാണ് **`azd ai eval`**.

ആരംഭിച്ച agent project-ൽ, ഇതുപയോഗിച്ച് authenticate ചെയ്യുക `azd auth login`തിരഞ്ഞെടുത്ത environment സ്ഥിരീകരിക്കുക/Foundry project, കൂടാതെ ഇത് ഇൻസ്റ്റാൾ ചെയ്യുക `azure.ai.evaluations`മോഡൽ അടിസ്ഥാനമാക്കിയുള്ള scoring-ന് ഒരു judge model deployment ആവശ്യമാണ്; generation-നും conversation simulation-നും അവയുടെ സ്വന്തം model selections ആവശ്യമായേക്കാം, കൂടാതെ അധിക നിരക്കുകളും ഉണ്ടാകാം.

```bash
# Generate a draft rubric and dataset from the deployed agent
azd ai eval generate

# After reviewing the assets, configure a named evaluation
azd ai eval init --name quality

# Review generated files, then register datasets, evaluators, and eval groups
azd up

# Start an evaluation and wait for its results
azd ai eval run start --eval quality --wait

# Inspect runs and available test-case output
azd ai eval run list
azd ai eval run show <run-id>
azd ai eval run output list <run-id>
```

GA പ്രഖ്യാപനത്തിലെ ഉദാഹരണത്തിന്, തിരഞ്ഞെടുക്കുക **Dataset and evaluator** യും **Turn** generation സമയത്ത്; തുടർന്ന് ആ പരിശോധിച്ച assets-ഉം ഒരു judge model-ഉം initialization സമയത്ത് തിരഞ്ഞെടുക്കുക. സൃഷ്ടിച്ച assets ഇതിനകം രജിസ്റ്റർ ചെയ്തിട്ടുണ്ടെന്ന് കരുതാതെ, പ്രിന്റ് ചെയ്യുന്ന അടുത്ത ഘട്ടങ്ങൾ പിന്തുടരുക. പുതിയ data സൃഷ്ടിക്കാതെ നിലവിലുള്ള, പരിശോധിച്ച dataset-ഉം നിങ്ങൾക്ക് ഉപയോഗിച്ച് initialization നടത്താം/rubric. Evaluation configuration സാധാരണയായി ഇതിലാണ് സൂക്ഷിച്ചിരിക്കുന്നത് `evals/azure.eval.yaml`, ഇത് ഇതിലെ `azure.ai.eval` service സൂചിപ്പിക്കുന്നു `azure.yaml`. Keys **camelCase** (`evaluationLevel`, `maxSamples`, `initializationParameters`, `dataMapping`)ആണ്; പഴയ snake_case configuration keys നിരസിക്കപ്പെടും. സൂചിപ്പിച്ച configuration-നുള്ളിലെ പാതകൾ repository root-നെ അപേക്ഷിച്ചല്ല, ആ ഫയലിനെ അപേക്ഷിച്ചാണ് പരിഹരിക്കുന്നത്.

Conversation evaluations-നായി, തിരഞ്ഞെടുക്കുക **static** agent-നെ പ്രവർത്തിപ്പിക്കാതെ പൂർത്തിയായ transcripts-ന് score നൽകാൻ, അല്ലെങ്കിൽ **simulation** scenario seeds-ൽ നിന്ന് conversations സൃഷ്ടിക്കാൻ. Simulation-ന് agent target, simulator model, വേറിട്ട judge-model selection എന്നിവ ആവശ്യമാണ്. മേൽനോട്ടമില്ലാത്ത commands-നായി, ഇതിൽ ലിസ്റ്റ് ചെയ്തിരിക്കുന്ന inputs നൽകുക `azd ai eval init --help` കൂടാതെ `azd ai eval generate --help`; generation model തന്നെയാണ് judge അല്ലെങ്കിൽ simulator എന്നും കരുതരുത്.

CI-ക്കായി, വ്യക്തമായ quality policy ക്രമീകരിക്കാൻ ഇത് ഉപയോഗിക്കുക `azd ai eval run start --help` (`--fail-on`) കൂടാതെ host-ിൽ നിന്നുള്ള nonzero exit-നെ പരാജയമായി കാണുക. Run പൂർത്തിയായത് മാത്രം quality pass ആണെന്ന് അർത്ഥമാക്കില്ല. പരാജയപ്പെട്ട/errored rows-ഉം diagnostics-ഉം പരിശോധിക്കുക; കാണാതായതോ പൊരുത്തമില്ലാത്തതോ ആയ ഫലങ്ങളുടെ എണ്ണം വിജയത്തിന്റെ തെളിവല്ല. രജിസ്റ്റർ ചെയ്ത datasets അവയുടെ service identity-യും/version-ഉം നിലനിർത്തുന്നു; `--max-samples` രജിസ്റ്റർ ചെയ്ത dataset-ന്റെ subset സൃഷ്ടിക്കാൻ കഴിയില്ല. ഉദ്ദേശ്യപൂർവ്വം ചെറിയ dataset പ്രസിദ്ധീകരിക്കുക, അല്ലെങ്കിൽ പിന്തുണയ്ക്കുന്ന local-file source ഉപയോഗിക്കുക.

```bash
# Example CI policy: at least 90% of all test cases must pass
azd ai eval run start --eval quality --wait --no-prompt --fail-on "pass-rate=0.9"
```

pass-rate gate കണക്കാക്കുന്നത് വിജയിച്ച test cases-നെ ആകെ test cases കൊണ്ട് ഹരിച്ചാണ്; പരാജയപ്പെട്ട, errored, ഒഴിവാക്കിയ, അല്ലെങ്കിൽ മറ്റുവിധത്തിൽ വിജയിക്കാത്ത rows എല്ലാം അതിനെ പ്രതികൂലമായി ബാധിക്കും. ഇതോടൊപ്പം ഒരു gate ഉപയോഗിക്കരുത് `--no-wait`, വിധി ലഭ്യമാകുന്നതിന് മുമ്പ് അത് മടങ്ങുന്നതിനാൽ.

#### Optimization Configuration Migration

Optimization ഇപ്പോൾ GA v1 API ഉപയോഗിക്കുന്നു. അനുയോജ്യമായ **turn-level, dataset-backed** evaluation പുതിയ workflow-ൽ വീണ്ടും ഉപയോഗിക്കാൻ:

```bash
# Replace placeholders with the evaluation name and optimizer model deployment
azd ai agent optimize --eval-config ./evals/azure.eval.yaml --eval <evaluation-name> --optimize-model <optimizer-deployment>
```

`--eval` ഒരു evaluation തിരഞ്ഞെടുക്കുന്നു; `--eval-config` അതിന്റെ configuration file തിരഞ്ഞെടുക്കുന്നു (ഫയൽ അടിസ്ഥാനമാക്കിയ നിർവചനങ്ങൾ ഉൾപ്പെടെ). `--config` പകരം ഒരു **സ്വതന്ത്ര optimization API request** YAML അല്ലെങ്കിൽ JSON-ൽ സ്വീകരിക്കുന്നു. പഴയ agent `eval.yaml` അല്ലെങ്കിൽ പുതിയത് `azure.eval.yaml` ഇതിലേക്ക് കൈമാറരുത് `--config`, കൂടാതെ `--config` ഇതിനെ `--eval`/`--eval-config`യുമായി സംയോജിപ്പിക്കരുത്. Conversation, trace-backed, അല്ലെങ്കിൽ simulation evaluations എന്നിവ dataset-backed optimization shortcut-ന് പകരമായി ഉപയോഗിക്കാനാവില്ല; അത്തരം സാഹചര്യങ്ങൾക്ക് പിന്തുണയ്ക്കുന്ന optimization request format ഉപയോഗിക്കുക. Candidates പ്രയോഗിക്കുകയോ deploy ചെയ്യുകയോ ചെയ്യുന്നതിന് മുമ്പ് പരിശോധിക്കുക.

കൃത്യമായ ഓപ്ഷനുകൾക്കായി പരിശോധിക്കുക [പരിശോധിച്ച release-ന്റെ evaluations reference](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-evaluations_1.0.0-beta.2/cli/azd/extensions/azure.ai.evaluations/README.md) കൂടാതെ [പരിശോധിച്ച release-ന്റെ optimization command source](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/internal/cmd/optimize.go) .

#### Read-Only Hosted-Agent Deployment Preview

നിലവിലുള്ള, Foundry-യുമായി ബന്ധിപ്പിച്ച environment-ൽ, ഏകീകൃതമായ `azure.ai.agent` service ഉപയോഗിച്ച് `kind: hosted`, deployment-ന് മുമ്പ് പിന്തുണയ്ക്കുന്ന configuration താരതമ്യം ചെയ്യുക:

```bash
azd deploy <service-name> --preview --no-prompt
```

ഈ preview agent-നെ deploy ചെയ്യുന്നില്ല. ഇത് സമ്പൂർണ infrastructure/security diff അല്ല: prompt/voice/workflow agents, പഴയ configuration layouts, ചില hosted settings എന്നിവ ഇതിന്റെ പരിധിയിൽപ്പെടുന്നില്ല. ഒരു `unknown` ഫലം deploy ചെയ്യാനുള്ള അനുമതിയല്ല. സ്വതന്ത്രമായ `azd ai agent deploy` അല്ലെങ്കിൽ agent `--dry-run` command ഒന്നുമില്ല; മുഖ്യ deployment workflow ഉപയോഗിക്കുക.

### Model Context Protocol (MCP) ഉപയോഗിച്ച് `azd mcp`

AZD-യിൽ അന്തർനിർമ്മിത MCP server പിന്തുണയുണ്ട് (Alpha), ഇത് AI agents-നും tools-നും ഒരു മാനദണ്ഡപ്പെടുത്തിയ protocol വഴി നിങ്ങളുടെ Azure resources-ുമായി ഇടപഴകാൻ സഹായിക്കുന്നു:

```bash
# Start the MCP server for your project
azd mcp start

# Review current Copilot consent rules for tool execution
azd copilot consent list
```

MCP server നിങ്ങളുടെ azd project context—environments, services, Azure resources എന്നിവ—AI-അധിഷ്ഠിത development tools-ന് ലഭ്യമാക്കുന്നു. ഇതിലൂടെ സാധ്യമാകുന്നത്:

- **AI സഹായത്തോടെയുള്ള deployment**: നിങ്ങളുടെ project state പരിശോധിക്കാനും deployments ആരംഭിക്കാനും coding agents-നെ അനുവദിക്കുക
- **Resources കണ്ടെത്തൽ**: നിങ്ങളുടെ project ഉപയോഗിക്കുന്ന Azure resources ഏതൊക്കെയെന്ന് AI tools കണ്ടെത്തും
- **Environment മാനേജ്മെന്റ്**: Agents-ന് dev-കൾക്കിടയിൽ മാറാം/staging/production environments

### ഇതുപയോഗിച്ചുള്ള Infrastructure Generation `azd infra generate`

Production AI workloads-നായി, automatic provisioning-നെ ആശ്രയിക്കുന്നതിനുപകരം Infrastructure as Code സൃഷ്ടിക്കുകയും ഇഷ്ടാനുസൃതമാക്കുകയും ചെയ്യാം:

```bash
# Generate supported infrastructure for this project type
azd infra generate
```

പിന്തുണ project-നെയും/host-നെയും ഇൻസ്റ്റാൾ ചെയ്ത providers-നെയും ആശ്രയിച്ചിരിക്കുന്നു; ഇത് ഏത് Azure resource-നെയും reverse-engineer ചെയ്യുന്ന പൊതുവായ command അല്ല, Bicep-ഉം Terraform-ഉം രണ്ടും സൃഷ്ടിക്കുമെന്ന വാഗ്ദാനവുമല്ല. പ്രവർത്തിപ്പിക്കുക `azd infra generate --help` കൂടാതെ സൃഷ്ടിച്ച format പരിശോധിക്കുക. പിന്തുണയുള്ളിടത്ത്, IaC disk-ലേക്ക് എഴുതുന്നത് നിങ്ങളെ സഹായിക്കുന്നത്:
- deploy ചെയ്യുന്നതിന് മുമ്പ് infrastructure പരിശോധിക്കുകയും ഓഡിറ്റ് ചെയ്യുകയും ചെയ്യുക
- ഇഷ്ടാനുസൃത security policies ചേർക്കുക (network rules, private endpoints)
- നിലവിലുള്ള IaC review processes-മായി സംയോജിപ്പിക്കുക
- infrastructure മാറ്റങ്ങൾ application code-ിൽ നിന്ന് വേർതിരിച്ച് version control-ൽ സൂക്ഷിക്കുക

### Production Lifecycle Hooks

AZD hooks ഉപയോഗിച്ച് deployment lifecycle-ന്റെ ഓരോ ഘട്ടത്തിലും ഇഷ്ടാനുസൃത logic ചേർക്കാം—production AI workflows-ന് ഇത് നിർണായകമാണ്:

```yaml
# azure.yaml - Production hooks example
name: ai-production-app
hooks:
  preprovision:
    shell: sh
    run: scripts/validate-quotas.sh    # Check AI model quota before provisioning
  postprovision:
    shell: sh
    run: scripts/verify-networking.sh  # Verify IaC-provisioned private connectivity
  predeploy:
    shell: sh
    run: scripts/run-ai-safety-tests.sh  # Run prompt safety checks
  postdeploy:
    shell: sh
    run: scripts/smoke-test.sh           # Verify agent responses post-deploy
services:
  agent-api:
    project: ./src/agent
    host: containerapp
    hooks:
      predeploy:
        shell: sh
        run: scripts/validate-model-access.sh  # Per-service hook
```

```bash
# Run a specific hook manually during development
azd hooks run predeploy
```

**AI workloads-നായി ശുപാർശ ചെയ്യുന്ന production hooks:**

| Hook | ഉപയോഗം |
|------|----------|
| `preprovision` | AI model ശേഷിക്കുള്ള subscription quotas സാധൂകരിക്കുക |
| `postprovision` | സ്വകാര്യ connectivity-യും ആവശ്യമായ resource outputs-ഉം സ്ഥിരീകരിക്കുക |
| `predeploy` | AI safety tests പ്രവർത്തിപ്പിക്കുക, prompt templates സാധൂകരിക്കുക |
| `postdeploy` | Agent പ്രതികരണങ്ങൾ smoke test ചെയ്യുക, model connectivity സ്ഥിരീകരിക്കുക |

### CI/CD Pipeline Configuration

ആദ്യം project പ്രാദേശികമായി സാധൂകരിക്കുകയും വിജയകരമായ ഒരു `azd up`പൂർത്തിയാക്കുകയും ചെയ്യുക. തുടർന്ന് `azd pipeline config` സുരക്ഷിതമായ Azure authentication ഉപയോഗിച്ച് GitHub Actions-ലേക്കോ Azure Pipelines-ലേക്കോ ബന്ധിപ്പിക്കാൻ ഇത് ഉപയോഗിക്കുക:

```bash
# Configure CI/CD pipeline (interactive)
azd pipeline config

# Configure with a specific provider
azd pipeline config --provider github
```

ഈ command ചെയ്യുന്നത്:
- ഒരു pipeline identity സൃഷ്ടിക്കുകയോ ക്രമീകരിക്കുകയോ ചെയ്യുന്നു; അത് സൃഷ്ടിക്കുന്ന role scope-ഉം/permissions-ഉം ഏറ്റവും കുറഞ്ഞ പ്രത്യേകാവകാശമുള്ളതാണെന്ന് കരുതാതെ പരിശോധിക്കുക
- federated credentials ക്രമീകരിക്കുന്നു (സൂക്ഷിച്ചുവയ്ക്കുന്ന secrets ഇല്ല)
- നിങ്ങളുടെ pipeline definition file സൃഷ്ടിക്കുകയോ പുതുക്കുകയോ ചെയ്യുന്നു
- നിങ്ങളുടെ CI-യിൽ ആവശ്യമായ environment variables സജ്ജമാക്കുന്നു/CD system

#### ഘട്ടംഘട്ടമായി: നിങ്ങളുടെ ആദ്യ GitHub Actions pipeline

പ്രവർത്തിക്കുന്ന azd project-ൽ നിന്ന് ഓരോ push-ലും സ്വയമേവ deployment നടക്കുന്നതുവരെയുള്ള പൂർണ്ണ മാർഗ്ഗനിർദ്ദേശം ഇതാ.

**1. നിങ്ങളുടെ project GitHub-ലാണെന്ന് ഉറപ്പാക്കുക**

```bash
git init
git add .
git commit -m "Initial azd project"
gh repo create my-ai-app --private --source=. --push
```

**2. pipeline config പ്രവർത്തിപ്പിക്കുക**

```bash
azd pipeline config --provider github
```

azd സംവേദനാത്മകമായി:
- ലക്ഷ്യമിടേണ്ട Azure subscription-ഉം environment-ഉം ചോദിക്കും
- ഒരു Entra **app registration + service principal** pipeline-നായി സൃഷ്ടിക്കും
- സജ്ജമാക്കും **federated credentials (OIDC)**—ഉപയോഗിച്ച് GitHub ഹ്രസ്വകാല token-ുകൾ വഴി Azure-ൽ authenticate ചെയ്യുന്നു, കൂടാതെ **secrets ഒന്നും സൂക്ഷിക്കുന്നില്ല**
- ആവശ്യമായ **variables** നിങ്ങളുടെ GitHub repo-യിലേക്ക് push ചെയ്യും (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`, `AZURE_ENV_NAME`, `AZURE_LOCATION`)

**3. സൃഷ്ടിച്ച workflow മനസ്സിലാക്കുക**

പിന്തുണയ്ക്കുന്ന template-നായി, ക്രമീകരിച്ച്/പരിശോധിക്കുക `.github/workflows/azure-dev.yml`. താഴെയുള്ള Foundry ഉദാഹരണം checkout, OIDC sign-in, ലക്ഷ്യ environment ക്രമീകരണങ്ങൾ എന്നിവ നിലനിർത്തുകയും runner-ൽ GA bundle-ഉം evaluations-ഉം ഇൻസ്റ്റാൾ ചെയ്യുകയും ചെയ്യുന്നു. നിങ്ങളുടെ app-ന്റെ toolchain-നും infrastructure provider-നും ആവശ്യമായ കാര്യങ്ങൾ ചേർക്കുക; Terraform-നായി, സൃഷ്ടിച്ച setup, remote-state, authentication ഘട്ടങ്ങൾ നിലനിർത്തുക. 1.37.0 അല്ലെങ്കിൽ അതിൽ കൂടുതലുള്ള, പരിശോധിച്ച AZD പതിപ്പ് തിരഞ്ഞെടുത്ത് pin ചെയ്യുക. ഈ ഭാഗം പ്രഖ്യാപനത്തിൽ പറഞ്ഞ ഏറ്റവും കുറഞ്ഞ പതിപ്പാണ് ഉപയോഗിക്കുന്നത്.

```yaml
# .github/workflows/azure-dev.yml
on:
  push:
    branches: [ main ]
  workflow_dispatch:        # lets you run it manually too

permissions:
  id-token: write           # required for OIDC federated login
  contents: read

concurrency:
  group: foundry-production-deployment
  cancel-in-progress: false

jobs:
  build:
    runs-on: ubuntu-latest
    env:
      AZURE_CLIENT_ID: ${{ vars.AZURE_CLIENT_ID }}
      AZURE_TENANT_ID: ${{ vars.AZURE_TENANT_ID }}
      AZURE_SUBSCRIPTION_ID: ${{ vars.AZURE_SUBSCRIPTION_ID }}
      AZURE_ENV_NAME: ${{ vars.AZURE_ENV_NAME }}
      AZURE_LOCATION: ${{ vars.AZURE_LOCATION }}
    steps:
      - uses: actions/checkout@v4
      - name: Install azd
        uses: Azure/setup-azd@v2
        with:
          version: 1.37.0
      - name: Install Foundry extensions
        run: azd ext install microsoft.foundry azure.ai.evaluations
      - name: Log in with OIDC
        run: azd auth login --client-id "$AZURE_CLIENT_ID" --federated-credential-provider "github" --tenant-id "$AZURE_TENANT_ID"
      - name: Provision infrastructure
        run: azd provision --no-prompt
      - name: Deploy application
        run: azd deploy --no-prompt
      - name: Evaluate deployed agent
        run: azd ai eval run start --eval quality --wait --no-prompt --fail-on "pass-rate=0.9"
```

Evaluation ഘട്ടത്തിന് commit ചെയ്ത `evals/azure.eval.yaml`യും, അതിലെ service reference-ഉം `azure.yaml`യും, പരിശോധിച്ച രഹസ്യമല്ലാത്ത test assets-ഉം, സൂചിപ്പിച്ച datasets, evaluators, model deployments എന്നിവയിലേക്കുള്ള pipeline access-ഉം ആവശ്യമാണ്. ഈ `quality` evaluation ഘട്ടം പ്രവർത്തനക്ഷമമാക്കുന്നതിന് മുമ്പ് ക്രമീകരിക്കുക; നിങ്ങളുടെ project ഇത് ഉപയോഗിക്കുന്നില്ലെങ്കിൽ ഘട്ടവും evaluations installation-ഉം ഒഴിവാക്കുക. Run പൂർത്തിയായത് മാത്രം quality gate അല്ല: ഈ ഉദാഹരണത്തിൽ എല്ലാ cases-ലെയും കുറഞ്ഞത് 90% വിജയിക്കണം.

ഓരോ ഘട്ടത്തിനും വേറിട്ട AZD environment-ഉം അനുയോജ്യമായ approvals-ഉം ഉപയോഗിക്കുക. Concurrency group ഈ workflow മാത്രം ക്രമത്തിലാക്കുന്നു; അതേ agent പുതുക്കുന്ന മറ്റ് tools-നെയോ repositories-നെയോ അല്ല. Pipeline identity-ക്ക് ആവശ്യമായ resource-ഉം Foundry permissions-ഉം നൽകുക; ആവശ്യമായ runtime credentials ഉണ്ടെങ്കിൽ അവ commit ചെയ്ത configuration-ൽ അല്ല, secrets-ൽ സൂക്ഷിക്കുക. പരിശോധിക്കുക [പൂർണ്ണ Foundry CI/CD guide](https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli) provider-ന് പ്രത്യേകമായ ആവശ്യങ്ങൾക്കായി.

**4. ഇത് പ്രവർത്തിക്കുന്നുവെന്ന് സ്ഥിരീകരിക്കുക**

```bash
# Push a change to trigger the pipeline
git commit -am "Trigger pipeline" --allow-empty
git push
```

നിങ്ങളുടെ GitHub repo-യിലെ **Actions** tab തുറന്ന് workflow പ്രവർത്തിക്കുന്നത് കാണുക `azd provision` കൂടാതെ `azd deploy` സ്വയമേവ.

> **Federated credentials പ്രധാനമാകുന്നതെന്തുകൊണ്ട്:** പഴയ pipelines-ൽ client secret GitHub-ൽ സൂക്ഷിച്ചിരുന്നു. OIDC federated credentials ആ secret പൂർണ്ണമായും ഒഴിവാക്കുന്നു—പ്രവർത്തനസമയത്ത് GitHub ഒരു ഹ്രസ്വകാല token അഭ്യർത്ഥിക്കുന്നു; ഇത് കൂടുതൽ സുരക്ഷിതവും പുതുക്കേണ്ടതോ ചോർന്നുപോകാവുന്നതോ ഒന്നുമില്ലാത്തതുമാണ്. ഇതാണ് സ്ഥിരസ്ഥിതിയായി `azd pipeline config` സജ്ജമാക്കുന്നത്.

> **Secrets-ഉം variables-ഉം:** രഹസ്യമല്ലാത്ത identifiers (`AZURE_CLIENT_ID`മുതലായവ) repo-യിലെ **variables-ൽ പോകുന്നു**. നിങ്ങളുടെ app-ന് build സമയത്ത് യഥാർത്ഥത്തിൽ ഒരു secret ആവശ്യമാണെങ്കിൽ, അത് GitHub **secret** ആയി ചേർത്ത് ഇതുപയോഗിച്ച് പരാമർശിക്കുക `${{ secrets.NAME }}`—എന്നാൽ runtime-ൽ Key Vault + managed identity-ക്കാണ് മുൻഗണന നൽകുക (കാണുക [അധ്യായം 3](../chapter-03-configuration/authsecurity.md)).

**pipeline config ഉപയോഗിച്ചുള്ള production workflow:**

```bash
# 1. Set up production environment
azd env new production
azd env set AZURE_OPENAI_CAPACITY 100

# 2. Configure the pipeline
azd pipeline config --provider github

# 3. Review the generated trigger, provisioning/deployment steps, and approvals
```

#### ഘട്ടംഘട്ടമായി: Azure DevOps Pipelines

GitHub Actions-നേക്കാൾ Azure DevOps ആണോ ഇഷ്ടം? azd അതിനെ നേരിട്ട് പിന്തുണയ്ക്കുന്നു `azdo` provider. പ്രവർത്തനരീതി ഏതാണ്ട് ഒരുപോലെയാണ്—azd pipeline file സൃഷ്ടിക്കുകയും service connection ഉണ്ടാക്കുകയും authentication ക്രമീകരിക്കുകയും ചെയ്യുന്നു.

**1. നിങ്ങൾക്ക് Azure DevOps project ഉണ്ടെന്ന് ഉറപ്പാക്കുക**

നിങ്ങൾക്ക് ഇവിടെ ഒരു organization-ഉം project-ഉം വേണം `https://dev.azure.com/<your-org>`. ഒരു Personal Access Token സൃഷ്ടിക്കുക (PAT) ഇവയുള്ള **Build (Read & execute)**, **Code (Read & write)**, കൂടാതെ **Service Connections (Read, query & manage)** scopes—azd അത് ആവശ്യപ്പെടും.

**2. pipeline ക്രമീകരിക്കുക**

```bash
azd pipeline config --provider azdo
```

azd ചെയ്യുന്നത്:
- നിങ്ങളുടെ Azure DevOps organization-ഉം project-ഉം ചോദിക്കും
- സൃഷ്ടിക്കും (അല്ലെങ്കിൽ വീണ്ടും ഉപയോഗിക്കും) ഒരു **service connection** service principal ഉപയോഗിച്ച് Azure-ലേക്ക്
- ക്രമീകരിക്കും **workload identity federation (OIDC)** അങ്ങനെ client secret ഒന്നും സൂക്ഷിക്കപ്പെടില്ല
- pipeline definition ക്രമീകരിക്കും (സാധാരണയായി `.azdo/pipelines/azure-dev.yml`) project-ന്റെ pipeline template-ിൽ നിന്ന്

**3. സൃഷ്ടിച്ച pipeline പരിശോധിക്കുക**

project സൃഷ്ടിച്ച pipeline ഉപയോഗിക്കുക; അതിൽ ഇവ ഉൾപ്പെടുന്നു **Azure service connection-ഉം AZD authentication ഘട്ടങ്ങളും**. ഔദ്യോഗിക [Azure Pipelines setup guide](https://learn.microsoft.com/azure/developer/azure-developer-cli/pipeline-azure-pipelines) താഴെയുള്ള installer ഭാഗം കാണിക്കുന്നു; ഇത് **installation മാത്രം**, ആണ്, authenticate ചെയ്ത നിലയിൽ പ്രവർത്തിപ്പിക്കാവുന്ന deployment workflow അല്ല:

```yaml
# .azdo/pipelines/azure-dev.yml (installer fragment only)
trigger:
  - main

pool:
  vmImage: ubuntu-latest

steps:
  - task: setup-azd@0
    displayName: Install azd
```

നിങ്ങളുടെ organization-ൽ ആ task ലഭ്യമല്ലെങ്കിൽ AZD Azure DevOps extension ഇൻസ്റ്റാൾ ചെയ്യുക. Foundry jobs-നായി, AZD 1.37.0+ ആണെന്ന് പരിശോധിച്ച് runner-ൽ ഇൻസ്റ്റാൾ ചെയ്യുക `microsoft.foundry` അതോടൊപ്പം `azure.ai.evaluations` evaluations ആവശ്യമായിരിക്കുമ്പോൾ. authentication ഇല്ലാത്ത വെറും `azd provision`/`azd deploy` shell ഘട്ടങ്ങൾ പകർത്തരുത്: service connection ക്രമീകരിച്ചതുകൊണ്ട് എല്ലാ processes-ഉം സ്വയം AZD-യിൽ login ചെയ്യില്ല. സൃഷ്ടിച്ച template-ിലെ OIDC login-ഉം അംഗീകൃത task context-ഉം പിന്തുടരുക; തിരഞ്ഞെടുത്ത environment/subscription/location എന്നിവ നൽകുക.

**4. variables എവിടെ നിന്നാണ് വരുന്നത്**

azd environment values സൂക്ഷിക്കുന്നത് (`AZURE_ENV_NAME`, `AZURE_LOCATION`, `AZURE_SUBSCRIPTION_ID`) ഒരു **variable group** ആയിട്ടാണ് Azure DevOps-ൽ; അതിനാൽ pipeline-ന് അവ വായിക്കാം. ഇവ കാണാനും തിരുത്താനും ഇവിടെ പോകുക **Pipelines → Library**.

> **GitHub-ലേതുപോലെതന്നെ OIDC-യുടെ ഗുണം:** ഈ `azdo` provider-ഉം സ്ഥിരസ്ഥിതിയായി workload identity federation ക്രമീകരിക്കുന്നു; അതിനാൽ service connection-ൽ client secret ഒന്നും സൂക്ഷിക്കില്ല—Azure DevOps പ്രവർത്തനസമയത്ത് ഹ്രസ്വകാല token കൈമാറുന്നു. ഇത് നൽകുക `--auth-type client-credentials` നിങ്ങളുടെ organization-ന് ഇപ്പോൾ OIDC ഉപയോഗിക്കാൻ കഴിയുന്നില്ലെങ്കിൽ മാത്രം.

**5. പ്രവർത്തിപ്പിക്കുക**

```bash
git commit -am "Add Azure DevOps pipeline" --allow-empty
git push
```

തുറക്കുക **Pipelines** Azure DevOps-ൽ, ഇത് കാണാൻ `azd provision` കൂടാതെ `azd deploy` പ്രവർത്തിപ്പിക്കുക.

### ഇതുപയോഗിച്ച് Components ചേർക്കൽ `azd add`

നിലവിലുള്ള project-ലേക്ക് Azure services ഘട്ടംഘട്ടമായി ചേർക്കുക:

```bash
# Add a new service component interactively
azd add
```

Production AI applications വികസിപ്പിക്കാൻ ഇത് പ്രത്യേകിച്ചും ഉപകാരപ്രദമാണ്—ഉദാഹരണത്തിന്, നിലവിലുള്ള deployment-ലേക്ക് vector search service, പുതിയ agent endpoint, അല്ലെങ്കിൽ monitoring component ചേർക്കുക.

## കൂടുതൽ വിഭവങ്ങൾ

- **Azure Well-Architected Framework**: [AI workload മാർഗ്ഗനിർദ്ദേശം](https://learn.microsoft.com/azure/well-architected/ai/)
- **Microsoft Foundry Documentation**: [ഔദ്യോഗിക docs](https://learn.microsoft.com/azure/ai-studio/)
- **Community Templates**: [Azure Samples](https://github.com/Azure-Samples)
- **Discord Community**: [#Azure channel](https://discord.gg/microsoft-azure)
- **Azure-നുള്ള Agent Skills**: [microsoft/skills.sh-ലെ github-copilot-for-azure](https://skills.sh/microsoft/github-copilot-for-azure) - Azure AI, Foundry, deployment, ചെലവ് ഒപ്റ്റിമൈസേഷൻ, diagnostics എന്നിവയ്ക്കായി വീണ്ടും ഉപയോഗിക്കാവുന്ന agent skills. നിങ്ങളുടെ editor-ൽ ഇൻസ്റ്റാൾ ചെയ്യുക:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

**അധ്യായ നാവിഗേഷൻ:**
- **📚 കോഴ്‌സിന്റെ ഹോം പേജ്**: [AZD For Beginners](../../README.md)
- **📖 നിലവിലെ അധ്യായം**: അധ്യായം 8 - Production & Enterprise Patterns
- **⬅️ മുൻ അധ്യായം**: [അധ്യായം 7: പ്രശ്നപരിഹാരം](../chapter-07-troubleshooting/debugging.md)
- **⬅️ ഇതുമായി ബന്ധപ്പെട്ടതും**: [AI വർക്ക്‌ഷോപ്പ് ലാബ്](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 കോഴ്‌സ് പൂർത്തിയായി**: [തുടക്കക്കാർക്കായി AZD](../../README.md)

**ഓർക്കുക**: പ്രൊഡക്ഷൻ AI വർക്ക്‌ലോഡുകൾക്ക് സൂക്ഷ്മമായ ആസൂത്രണവും നിരീക്ഷണവും തുടർച്ചയായ ഒപ്റ്റിമൈസേഷനും ആവശ്യമാണ്. ഈ പാറ്റേണുകൾ ഉപയോഗിച്ച് ആരംഭിച്ച് നിങ്ങളുടെ പ്രത്യേക ആവശ്യങ്ങൾക്കനുസരിച്ച് അവ ക്രമീകരിക്കുക.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->