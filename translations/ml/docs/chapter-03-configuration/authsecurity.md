# ഓതന്റിക്കേഷൻ പാറ്റേണുകളും മാനേജ്ഡ് ഐഡന്റിറ്റിയും

⏱️ **കണക്കാക്കിയ സമയം**: 45-60 മിനിറ്റ് വായന; അഭ്യാസങ്ങൾ പൂർത്തിയാക്കാൻ അധിക സമയം അനുവദിക്കുക | 💰 **ചെലവിലുള്ള സ്വാധീനം**: ഐഡന്റിറ്റിക്കും/RBAC-നും ചെലവില്ല; വിന്യസിച്ച compute, storage, Key Vault എന്നിവയ്ക്ക് നിരക്ക് ബാധകമാണ് | ⭐ **സങ്കീർണ്ണത**: ഇടത്തരം

> പരിശോധിച്ചത് `azd 1.37.2` (നവംബർ 2026). ഈ പാഠത്തിൽ ഉൾപ്പെട്ടിരിക്കുന്നത് **സമന്വയിപ്പിക്കൽ വിശദീകരിക്കുന്ന ഭാഗങ്ങളാണ്; ഡൗൺലോഡ് ചെയ്യാവുന്ന സമ്പൂർണ്ണ `secure-app` ടെംപ്ലേറ്റല്ല**. പരാമർശിച്ച ഫയലുകൾ സൃഷ്ടിച്ച്, അനുയോജ്യമായ അടിസ്ഥാനസൗകര്യം നൽകുകയും വിന്യസിക്കുന്നതിന് മുമ്പ് പ്ലേസ്‌ഹോൾഡറുകൾ മാറ്റുകയും ചെയ്യുക. പരിശോധനയ്ക്കിടെ Azure ഉറവിടങ്ങളൊന്നും ഒരുക്കിയിട്ടില്ല.

**📚 പഠനപാത:**
- ← മുമ്പത്തേത്: [കോൺഫിഗറേഷൻ മാനേജ്മെന്റ്](configuration.md) - എൻവയൺമെന്റ് വേരിയബിളുകളും രഹസ്യങ്ങളും കൈകാര്യം ചെയ്യൽ
- 🎯 **നിങ്ങൾ ഇവിടെയാണ്**: ഓതന്റിക്കേഷനും സുരക്ഷയും (മാനേജ്ഡ് ഐഡന്റിറ്റി, Key Vault, സുരക്ഷിത പാറ്റേണുകൾ)
- → അടുത്തത്: [കോഡായി അടിസ്ഥാനസൗകര്യം](../chapter-04-infrastructure/README.md) - ഉറവിടങ്ങൾ ഒരുക്കി വിന്യസിക്കുക
- 🏠 [കോഴ്‌സ് ഹോം](../../README.md)

---

## നിങ്ങൾ പഠിക്കുന്നത്

ഈ പാഠം പൂർത്തിയാക്കുന്നതിലൂടെ നിങ്ങൾക്ക്:
- Azure ഓതന്റിക്കേഷൻ പാറ്റേണുകൾ മനസ്സിലാക്കാം (കീകൾ, കണക്ഷൻ സ്ട്രിങ്ങുകൾ, മാനേജ്ഡ് ഐഡന്റിറ്റി)
- നടപ്പിലാക്കാം **മാനേജ്ഡ് ഐഡന്റിറ്റി** പാസ്‌വേഡ് ഇല്ലാത്ത ഓതന്റിക്കേഷനായി
- രഹസ്യങ്ങൾ സുരക്ഷിതമാക്കാം **Azure Key Vault** സംയോജനം
- കോൺഫിഗർ ചെയ്യാം **റോൾ അടിസ്ഥാനമാക്കിയുള്ള ആക്‌സസ് നിയന്ത്രണം (RBAC)** AZD വിന്യാസങ്ങൾക്കായി
- Container Apps-ലും Azure സേവനങ്ങളിലും സുരക്ഷാ മികച്ച രീതികൾ പ്രയോഗിക്കുക
- കീ-അടിസ്ഥാന ഓതന്റിക്കേഷനിൽ നിന്ന് ഐഡന്റിറ്റി-അടിസ്ഥാന ഓതന്റിക്കേഷനിലേക്ക് മാറുക

## മാനേജ്ഡ് ഐഡന്റിറ്റി പ്രധാനമാകുന്നത് എന്തുകൊണ്ട്

### പ്രശ്നം: പരമ്പരാഗത ഓതന്റിക്കേഷൻ

**മാനേജ്ഡ് ഐഡന്റിറ്റിക്ക് മുമ്പ്:**
```javascript
// ❌ SECURITY RISK: Hardcoded secrets in code
const connectionString = "Server=mydb.database.windows.net;User=admin;Password=P@ssw0rd123";
const storageKey = "xK7mN9pQ2wR5tY8uI0oP3aS6dF1gH4jK...";
const cosmosKey = "C2x7B9n4M1p8Q5w3E6r0T2y5U8i1O4p7...";
```

**പ്രശ്നങ്ങൾ:**
- 🔴 **പുറത്തായ രഹസ്യങ്ങൾ** കോഡിലും കോൺഫിഗറേഷൻ ഫയലുകളിലും എൻവയൺമെന്റ് വേരിയബിളുകളിലും
- 🔴 **ക്രെഡൻഷ്യലുകൾ പുതുക്കൽ** കോഡ് മാറ്റങ്ങളും വീണ്ടും വിന്യസിക്കലും ആവശ്യമാണ്
- 🔴 **ഓഡിറ്റ് നടത്തുന്നതിലെ ബുദ്ധിമുട്ടുകൾ** - ആരാണ് എന്ത്, എപ്പോൾ ആക്‌സസ് ചെയ്തത്?
- 🔴 **ചിതറിക്കിടക്കൽ** - ഒന്നിലധികം സിസ്റ്റങ്ങളിലായി രഹസ്യങ്ങൾ ചിതറിക്കിടക്കുന്നു
- 🔴 **അനുസരണാ അപകടസാധ്യതകൾ** - സുരക്ഷാ ഓഡിറ്റുകളിൽ പരാജയപ്പെടുന്നു

### പരിഹാരം: മാനേജ്ഡ് ഐഡന്റിറ്റി

**മാനേജ്ഡ് ഐഡന്റിറ്റിക്ക് ശേഷം:**
```javascript
// ✅ SECURE: No secrets in code
const credential = new DefaultAzureCredential();
const client = new BlobServiceClient(
  "https://mystorageaccount.blob.core.windows.net",
  credential  // Azure automatically handles authentication
);
```

**പ്രയോജനങ്ങൾ:**
- ✅ **രഹസ്യങ്ങളൊന്നുമില്ല** കോഡിലോ കോൺഫിഗറേഷനിലോ
- ✅ **സ്വയം പുതുക്കൽ** - Azure ആണ് ഇത് കൈകാര്യം ചെയ്യുന്നത്
- ✅ **പൂർണ്ണ ഓഡിറ്റ് ട്രെയിൽ** Microsoft Entra ID ലോഗുകളിൽ
- ✅ **കേന്ദ്രീകൃത സുരക്ഷ** - Azure Portal-ൽ കൈകാര്യം ചെയ്യുക
- ✅ **അനുസരണത്തിന് തയ്യാറാണ്** - സുരക്ഷാ മാനദണ്ഡങ്ങൾ പാലിക്കുന്നു

**ഉപമ**: പരമ്പരാഗത ഓതന്റിക്കേഷൻ എന്നത് വ്യത്യസ്ത വാതിലുകൾക്കായി നിരവധി ഭൗതിക താക്കോലുകൾ കൈവശം വയ്ക്കുന്നതുപോലെയാണ്. മാനേജ്ഡ് ഐഡന്റിറ്റി എന്നത് നിങ്ങൾ ആരാണെന്നതിന്റെ അടിസ്ഥാനത്തിൽ സ്വയം പ്രവേശനം അനുവദിക്കുന്ന സുരക്ഷാ ബാഡ്ജ് പോലെയാണ്—നഷ്ടപ്പെടാനോ പകർത്താനോ പുതുക്കാനോ താക്കോലുകളില്ല.

---

## ആർക്കിടെക്ചർ അവലോകനം

### മാനേജ്ഡ് ഐഡന്റിറ്റി ഉപയോഗിച്ചുള്ള ഓതന്റിക്കേഷൻ പ്രവാഹം

```mermaid
sequenceDiagram
    participant App as Your Application<br/>(Container App)
    participant MI as Managed Identity<br/>(Microsoft Entra ID)
    participant KV as Key Vault
    participant Storage as Azure Storage
    participant DB as Azure SQL
    
    App->>MI: Request access token<br/>(automatic)
    MI->>MI: Verify identity<br/>(no password needed)
    MI-->>App: Return token for requested audience<br/>(lifetime varies)
    
    App->>KV: Get secret<br/>(using token)
    KV->>KV: Check RBAC permissions
    KV-->>App: Return secret value
    
    App->>Storage: Upload blob<br/>(using token)
    Storage->>Storage: Check RBAC permissions
    Storage-->>App: Success
    
    App->>DB: Query data<br/>(using token)
    DB->>DB: Check SQL permissions
    DB-->>App: Return results
    
    Note over App,DB: Request a separate token for each service audience;<br/>SDK credentials handle caching and renewal
```

### മാനേജ്ഡ് ഐഡന്റിറ്റികളുടെ തരങ്ങൾ

```mermaid
graph TB
    MI[Managed Identity]
    SystemAssigned[System-Assigned Identity]
    UserAssigned[User-Assigned Identity]
    
    MI --> SystemAssigned
    MI --> UserAssigned
    
    SystemAssigned --> SA1[Lifecycle tied to resource]
    SystemAssigned --> SA2[Automatic creation/deletion]
    SystemAssigned --> SA3[Best for single resource]
    
    UserAssigned --> UA1[Independent lifecycle]
    UserAssigned --> UA2[Manual creation/deletion]
    UserAssigned --> UA3[Shared across resources]
    
    style SystemAssigned fill:#2196F3,stroke:#1976D2,stroke-width:2px,color:#fff
    style UserAssigned fill:#4CAF50,stroke:#388E3C,stroke-width:2px,color:#fff
```

| സവിശേഷത | സിസ്റ്റം-അസൈൻഡ് | യൂസർ-അസൈൻഡ് |
|---------|----------------|---------------|
| **ജീവിതചക്രം** | ഉറവിടവുമായി ബന്ധിപ്പിച്ചിരിക്കുന്നു | സ്വതന്ത്രം |
| **സൃഷ്ടിക്കൽ** | ഉറവിടത്തോടൊപ്പം സ്വയമേവ | മാനുവലായി സൃഷ്ടിക്കൽ |
| **ഇല്ലാതാക്കൽ** | ഉറവിടത്തോടൊപ്പം ഇല്ലാതാക്കുന്നു | ഉറവിടം ഇല്ലാതാക്കിയാലും നിലനിൽക്കുന്നു |
| **പങ്കിടൽ** | ഒരു ഉറവിടം മാത്രം | ഒന്നിലധികം ഉറവിടങ്ങൾ |
| **ഉപയോഗ സാഹചര്യം** | ലളിതമായ സാഹചര്യങ്ങൾ | സങ്കീർണ്ണമായ, ഒന്നിലധികം ഉറവിടങ്ങളുള്ള സാഹചര്യങ്ങൾ |
| **ടെംപ്ലേറ്റ് തിരഞ്ഞെടുപ്പ്** | അടിസ്ഥാനസൗകര്യത്തിൽ നിർവചിച്ചിരിക്കുന്നു | അടിസ്ഥാനസൗകര്യത്തിൽ നിർവചിച്ചിരിക്കുന്നു |

---

## മുൻവ്യവസ്ഥകൾ

### ആവശ്യമായ ഉപകരണങ്ങൾ

മുൻ പാഠങ്ങളിൽ നിന്ന് ഇവ ഇതിനകം ഇൻസ്റ്റാൾ ചെയ്തിരിക്കണം:

```bash
# Verify Azure Developer CLI
azd version
# ✅ Expected: azd version 1.0.0 or higher

# Verify Azure CLI
az --version
# ✅ Expected: azure-cli 2.50.0 or higher
```

### Azure ആവശ്യകതകൾ

- സജീവമായ Azure സബ്‌സ്‌ക്രിപ്ഷൻ
- ഇതിനുള്ള അനുമതികൾ:
  - മാനേജ്ഡ് ഐഡന്റിറ്റികൾ സൃഷ്ടിക്കുക
  - RBAC റോളുകൾ നൽകുക
  - Key Vault ഉറവിടങ്ങൾ സൃഷ്ടിക്കുക
  - Container Apps വിന്യസിക്കുക

### മുൻകൂർ അറിവിന്റെ ആവശ്യകതകൾ

ഇവ പൂർത്തിയാക്കിയിരിക്കണം:
- [ഇൻസ്റ്റലേഷൻ ഗൈഡ്](../chapter-01-foundation/installation.md) - AZD സജ്ജീകരണം
- [AZD അടിസ്ഥാനകാര്യങ്ങൾ](../chapter-01-foundation/azd-basics.md) - അടിസ്ഥാന ആശയങ്ങൾ
- [കോൺഫിഗറേഷൻ മാനേജ്മെന്റ്](configuration.md) - എൻവയൺമെന്റ് വേരിയബിളുകൾ

---

## പാഠം 1: ഓതന്റിക്കേഷൻ പാറ്റേണുകൾ മനസ്സിലാക്കൽ

### പാറ്റേൺ 1: കണക്ഷൻ സ്ട്രിങ്ങുകൾ (പഴയ രീതി - ഒഴിവാക്കുക)

**ഇത് എങ്ങനെ പ്രവർത്തിക്കുന്നു:**
```bash
# Connection string contains credentials
STORAGE_CONNECTION_STRING="DefaultEndpointsProtocol=https;AccountName=myaccount;AccountKey=xK7mN9pQ2wR5..."
COSMOS_CONNECTION_STRING="AccountEndpoint=https://myaccount.documents.azure.com:443/;AccountKey=C2x7..."
SQL_CONNECTION_STRING="Server=myserver.database.windows.net;User=admin;Password=P@ssw0rd..."
```

**പ്രശ്നങ്ങൾ:**
- ❌ രഹസ്യങ്ങൾ എൻവയൺമെന്റ് വേരിയബിളുകളിൽ കാണാം
- ❌ വിന്യാസ സിസ്റ്റങ്ങളിൽ ലോഗ് ചെയ്യപ്പെടുന്നു
- ❌ പുതുക്കാൻ പ്രയാസമാണ്
- ❌ ആക്‌സസ് ചെയ്തതിന്റെ ഓഡിറ്റ് ട്രെയിൽ ഇല്ല

**എപ്പോൾ ഉപയോഗിക്കാം:** ലക്ഷ്യ സേവനത്തിന് കീ-അടിസ്ഥാന ഓതന്റിക്കേഷൻ ആവശ്യമായിരിക്കുമ്പോൾ. പിന്തുണയുള്ളിടത്ത് ഐഡന്റിറ്റിക്ക് മുൻഗണന നൽകുക; അല്ലെങ്കിൽ കീകൾ സുരക്ഷിതമായി സംഭരിച്ച് പുതുക്കുക, ഉൽപ്പാദന പരിതസ്ഥിതിയിലും.

---

### പാറ്റേൺ 2: Key Vault റഫറൻസുകൾ (കൂടുതൽ നല്ലത്)

**ഇത് എങ്ങനെ പ്രവർത്തിക്കുന്നു:**
**ഭാഗിക Bicep ഭാഗങ്ങൾ:** ആവശ്യമായ vault ഫീൽഡുകൾ, Container App ഐഡന്റിറ്റി, അതിന്റെ `configuration.secrets` എൻട്രി എന്നിവ നൽകിയിട്ടില്ല. `secretRef` Container App രഹസ്യത്തിന് പേരുനൽകുന്നു; ഇത് **സ്വയം** Key Vault URI അല്ല. Key Vault ഉപയോഗിക്കുന്നതിന്, പേരിട്ട ആ രഹസ്യം നിർവചിക്കുക `keyVaultUrl` കൂടാതെ അംഗീകൃതമായ `identity`.

```bicep
// Store secret in Key Vault
resource keyVault 'Microsoft.KeyVault/vaults@2023-02-01' = {
  name: 'mykv'
  properties: {
    enableRbacAuthorization: true
  }
}

// Reference in Container App
env: [
  {
    name: 'STORAGE_KEY'
    secretRef: 'storage-key'  // References Key Vault
  }
]
```

**പ്രയോജനങ്ങൾ:**
- ✅ രഹസ്യങ്ങൾ Key Vault-ൽ സുരക്ഷിതമായി സംഭരിക്കുന്നു
- ✅ രഹസ്യങ്ങളുടെ കേന്ദ്രീകൃത മാനേജ്മെന്റ്
- ✅ കോഡ് മാറ്റാതെ പുതുക്കാം

**പരിമിതികൾ:**
- ⚠️ ഇപ്പോഴും കീകളാണ് ഉപയോഗിക്കുന്നത്/പാസ്‌വേഡുകൾ
- ⚠️ Key Vault ആക്‌സസ് കൈകാര്യം ചെയ്യണം

**എപ്പോൾ ഉപയോഗിക്കാം:** കണക്ഷൻ സ്ട്രിങ്ങുകളിൽ നിന്ന് മാനേജ്ഡ് ഐഡന്റിറ്റിയിലേക്കുള്ള ഇടക്കാല ഘട്ടം.

---

### പാറ്റേൺ 3: മാനേജ്ഡ് ഐഡന്റിറ്റി (മികച്ച രീതി)

**ഇത് എങ്ങനെ പ്രവർത്തിക്കുന്നു:**
**ഭാഗിക Bicep:** ഐഡന്റിറ്റി ബ്ലോക്ക് സമ്പൂർണ്ണ Container App-ലേക്ക് ലയിപ്പിച്ച് നൽകുക `storageAccount` റോൾ നിർവചനവും. ഒരു റോൾ അസൈൻമെന്റിന് നിർണയിക്കാവുന്ന `name`.

```bicep
// Enable managed identity
resource containerApp 'Microsoft.App/containerApps@2023-05-01' = {
  name: 'myapp'
  identity: {
    type: 'SystemAssigned'  // Automatically creates identity
  }
}

// Grant permissions
resource roleAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  name: guid(storageAccount.id, containerApp.id, storageBlobDataContributorRole)
  scope: storageAccount
  properties: {
    roleDefinitionId: storageBlobDataContributorRole
    principalId: containerApp.identity.principalId
    principalType: 'ServicePrincipal'
  }
}
```

**ആപ്ലിക്കേഷൻ കോഡ്:**
```javascript
// No secrets needed!
const { DefaultAzureCredential } = require('@azure/identity');
const { BlobServiceClient } = require('@azure/storage-blob');

const credential = new DefaultAzureCredential();
const blobServiceClient = new BlobServiceClient(
  'https://mystorageaccount.blob.core.windows.net',
  credential
);
```

**പ്രയോജനങ്ങൾ:**
- ✅ കോഡിൽ രഹസ്യങ്ങളില്ല/കോൺഫിഗറേഷനിൽ
- ✅ ക്രെഡൻഷ്യലുകൾ സ്വയം പുതുക്കുന്നു
- ✅ പൂർണ്ണ ഓഡിറ്റ് ട്രെയിൽ
- ✅ RBAC-അടിസ്ഥാന അനുമതികൾ
- ✅ അനുസരണത്തിന് തയ്യാറാണ്

**എപ്പോൾ ഉപയോഗിക്കാം:** Microsoft Entra ഓതന്റിക്കേഷൻ പിന്തുണയ്ക്കുന്ന സേവനങ്ങൾ ആക്‌സസ് ചെയ്യുന്ന Azure-ൽ ഹോസ്റ്റ് ചെയ്ത ആപ്ലിക്കേഷനുകൾക്ക് ഇത് മുൻഗണന നൽകുക.

---

### പാറ്റേൺ 4: സർവീസ് പ്രിൻസിപ്പലുകൾ (CI/CD-യും ഓട്ടോമേഷനും)

Azure-നുള്ളിലെ റിസോഴ്‌സുകൾക്ക് മാനേജ്ഡ് ഐഡന്റിറ്റിയാണ് ഏറ്റവും ഉത്തമം *Azure-ൽ പ്രവർത്തിക്കുന്ന*. എന്നാൽ പ്രവർത്തിക്കുന്നവയുടെ കാര്യമോ **Azure-ന് പുറത്തുള്ള** ഒരു ബിൽഡ് ഏജന്റിലെ CI/CD പൈപ്പ്‌ലൈൻ, അല്ലെങ്കിൽ ഇന്ററാക്ടീവ് ലോഗിൻ ഉപയോഗിക്കാൻ കഴിയാത്ത നിങ്ങളുടെ ലാപ്‌ടോപ്പിലെ സ്ക്രിപ്റ്റ്? അത്തരം സാഹചര്യത്തിലാണ് **സർവീസ് പ്രിൻസിപ്പൽ** ഉപയോഗിക്കുന്നത്: ഒരു ഓട്ടോമേറ്റഡ് പ്രോസസിന് സൈൻ ഇൻ ചെയ്യാൻ കഴിയുന്ന, സ്വന്തം ക്രെഡൻഷ്യലുകളുള്ള മനുഷ്യനല്ലാത്ത ഐഡന്റിറ്റി.

**ഇത് എങ്ങനെ പ്രവർത്തിക്കുന്നു:**

ഒരു റിസോഴ്‌സ് ഗ്രൂപ്പിലേക്ക് പരിധി നിശ്ചയിച്ച് സർവീസ് പ്രിൻസിപ്പൽ സൃഷ്ടിക്കുക (ഏറ്റവും കുറഞ്ഞ അനുമതി):

```bash
az ad sp create-for-rbac \
  --name "myapp-cicd" \
  --role contributor \
  --scopes "/subscriptions/<sub-id>/resourceGroups/<rg-name>"
```

ഇത് ഒരു client ID, client secret, tenant ID എന്നിവ പ്രിന്റ് ചെയ്യുന്നു. ഇന്ററാക്ടീവ് അല്ലാത്ത രീതിയിൽ azd-ന് ഇവ ഉപയോഗിച്ച് സൈൻ ഇൻ ചെയ്യാം:

```bash
azd auth login \
  --client-id "<appId>" \
  --client-secret "<password>" \
  --tenant-id "<tenant>"
```

**ഫെഡറേറ്റഡ് ക്രെഡൻഷ്യലുകൾക്ക് മുൻഗണന നൽകുക (OIDC) സീക്രട്ടുകൾക്ക് പകരം.** ദീർഘകാലം നിലനിൽക്കുന്ന client secret-ന് പകരം, പൈപ്പ്‌ലൈൻ ഹ്രസ്വകാല ടോക്കൺ കൈമാറുന്ന വിധം ഫെഡറേറ്റഡ് ക്രെഡൻഷ്യൽ കോൺഫിഗർ ചെയ്യുക—ചോർന്നുപോകാനോ പുതുക്കാനോ രഹസ്യമില്ല:

```bash
azd auth login \
  --client-id "<appId>" \
  --federated-credential-provider "github" \
  --tenant-id "<tenant>"
```

> `azd pipeline config` ഇത് നിങ്ങൾക്കായി സ്വയമേവ സജ്ജീകരിക്കുന്നു. CI/CD മാർഗനിർദേശങ്ങൾ [അധ്യായം 8](../chapter-08-production/production-ai-practices.md).

**പ്രയോജനങ്ങൾ:**
- ✅ Azure-ന് പുറത്തും പ്രവർത്തിക്കുന്നു (ബിൽഡ് ഏജന്റുകൾ, ഓൺ-പ്രെമൈസ്, മറ്റ് ക്ലൗഡുകൾ)
- ✅ ഒരൊറ്റ റോളുപയോഗിച്ച് ഒരു റിസോഴ്‌സ് ഗ്രൂപ്പിലേക്ക് മാത്രം പരിധി നിശ്ചയിക്കാം
- ✅ ഫെഡറേറ്റഡ് (OIDC) രീതിയിൽ സംഭരിച്ച രഹസ്യം ആവശ്യമില്ല

**പ്രതികൂല വശങ്ങൾ:**
- ⚠️ സീക്രട്ടിനെ അടിസ്ഥാനമാക്കിയുള്ള രീതിക്ക് സൂക്ഷ്മമായ സംഭരണവും പുതുക്കലും ആവശ്യമാണ്
- ⚠️ ചോർന്ന രഹസ്യം SP-യ്ക്ക് ചെയ്യാനാകുന്നതെല്ലാം ചെയ്യാൻ അനുവദിക്കും—പരിധികൾ ചെറുതായി സൂക്ഷിക്കുക

**എപ്പോൾ ഉപയോഗിക്കാം:** CI/മാനേജ്ഡ് ഐഡന്റിറ്റി ഉപയോഗിക്കാനാകാത്ത CD പൈപ്പ്‌ലൈനുകൾക്കും ഓട്ടോമേഷനും. എല്ലായ്പ്പോഴും **ഫെഡറേറ്റഡ്/OIDC** രീതിക്ക് client secret-നെക്കാൾ മുൻഗണന നൽകുക; വർക്ക്‌ലോഡ് Azure-നുള്ളിൽ പ്രവർത്തിക്കുമ്പോഴെല്ലാം മാനേജ്ഡ് ഐഡന്റിറ്റിക്ക് മുൻഗണന നൽകുക.

**ക്രെഡൻഷ്യലുകൾ സുരക്ഷിതമായി സൂക്ഷിക്കൽ:**
- രഹസ്യങ്ങൾ ഒരിക്കലും commit ചെയ്യരുത്—നിങ്ങളുടെ പൈപ്പ്‌ലൈനിലെ secret store ഉപയോഗിക്കുക (GitHub Actions secrets, Azure DevOps variable groups / Key Vault).
- SP-യ്ക്ക് ആവശ്യമായ ഏറ്റവും കുറഞ്ഞ റോൾക്കും റിസോഴ്‌സ് ഗ്രൂപ്പിനും മാത്രമായി പരിധി നിശ്ചയിക്കുക.
- കാലാവധി നിശ്ചയിച്ച് പുതുക്കുക, അല്ലെങ്കിൽ OIDC ഉപയോഗിച്ച് രഹസ്യം പൂർണ്ണമായി ഒഴിവാക്കുക.

---

## പാഠം 2: AZD ഉപയോഗിച്ച് മാനേജ്ഡ് ഐഡന്റിറ്റി നടപ്പിലാക്കൽ

### ഘട്ടംഘട്ടമായ നടപ്പിലാക്കൽ

Container App പ്രോജക്റ്റിലേക്ക് മാനേജ്ഡ് ഐഡന്റിറ്റി സംയോജിപ്പിക്കുന്നത് എങ്ങനെയെന്ന് താഴെക്കൊടുത്തിരിക്കുന്ന ഭാഗങ്ങൾ കാണിക്കുന്നു. ഇവ **പകർത്തി പ്രവർത്തിപ്പിക്കാവുന്ന തുടക്കപ്പാക്കേജല്ല**: Storage മൊഡ്യൂൾ, സമ്പൂർണ്ണ മാനേജ്ഡ് എൻവയൺമെന്റ്/രജിസ്ട്രി അടിസ്ഥാനസൗകര്യം, Dockerfile, പാരാമീറ്റർ ഫയൽ എന്നിവയെല്ലാം ഇവിടെ നൽകിയിട്ടില്ല. പ്രവർത്തിക്കുന്ന Container Apps ടെംപ്ലേറ്റിൽ തുടങ്ങി, അതിന്റെ രജിസ്ട്രി കോൺഫിഗറേഷനും സർവീസ് ടാഗുകളും നിലനിർത്തിക്കൊണ്ട് ഈ പാറ്റേണുകൾ ലയിപ്പിക്കുക.

### പ്രോജക്റ്റ് ഘടന

```
secure-app/
├── azure.yaml                 # AZD configuration
├── infra/
│   ├── main.bicep            # Main infrastructure
│   ├── core/
│   │   ├── identity.bicep    # Managed identity setup
│   │   ├── keyvault.bicep    # Key Vault configuration
│   │   └── storage.bicep     # Storage with RBAC
│   └── app/
│       └── container-app.bicep
└── src/
    ├── app.js                # Application code
    ├── package.json
    └── Dockerfile
```

### 1. AZD കോൺഫിഗർ ചെയ്യുക (azure.yaml)

```yaml
name: secure-app
metadata:
  template: secure-app@1.0.0

services:
  api:
    project: ./src
    language: js
    host: containerapp

# Managed identity must be enabled in the infrastructure, not by this YAML.
```

### 2. അടിസ്ഥാനസൗകര്യം: മാനേജ്ഡ് ഐഡന്റിറ്റി പ്രവർത്തനക്ഷമമാക്കുക

**ഫയൽ: `infra/main.bicep`**

```bicep
targetScope = 'subscription'

param environmentName string
param location string = 'eastus'
param containerAppsEnvironmentId string
param containerImage string

var tags = { 'azd-env-name': environmentName }

// Resource group
resource rg 'Microsoft.Resources/resourceGroups@2021-04-01' = {
  name: 'rg-${environmentName}'
  location: location
  tags: tags
}

// Storage Account
module storage './core/storage.bicep' = {
  name: 'storage'
  scope: rg
  params: {
    name: 'st${uniqueString(rg.id)}'
    location: location
    tags: tags
  }
}

// Key Vault
module keyVault './core/keyvault.bicep' = {
  name: 'keyvault'
  scope: rg
  params: {
    name: 'kv-${uniqueString(rg.id)}'
    location: location
    tags: tags
  }
}

// Container App with Managed Identity
module containerApp './app/container-app.bicep' = {
  name: 'container-app'
  scope: rg
  params: {
    name: 'ca-${environmentName}'
    location: location
    tags: tags
    storageAccountName: storage.outputs.name
    keyVaultName: keyVault.outputs.name
    containerAppsEnvironmentId: containerAppsEnvironmentId
    containerImage: containerImage
  }
}

// Grant Container App access to Storage
module storageRoleAssignment './core/role-assignment.bicep' = {
  name: 'storage-role'
  scope: rg
  params: {
    principalId: containerApp.outputs.identityPrincipalId
    roleDefinitionId: 'ba92f5b4-2d11-453d-a403-e96b0029c9fe'  // Storage Blob Data Contributor
    targetResourceType: 'storage'
    targetResourceName: storage.outputs.name
  }
}

// Grant Container App access to Key Vault
module kvRoleAssignment './core/role-assignment.bicep' = {
  name: 'kv-role'
  scope: rg
  params: {
    principalId: containerApp.outputs.identityPrincipalId
    roleDefinitionId: '4633458b-17de-408a-b874-0445c86b69e6'  // Key Vault Secrets User
    targetResourceType: 'keyvault'
    targetResourceName: keyVault.outputs.name
  }
}

// Outputs
output AZURE_STORAGE_ACCOUNT_NAME string = storage.outputs.name
output AZURE_KEY_VAULT_NAME string = keyVault.outputs.name
output APP_URL string = containerApp.outputs.url
```

### 3. സിസ്റ്റം-അസൈൻഡ് ഐഡന്റിറ്റിയുള്ള Container App

**ഫയൽ: `infra/app/container-app.bicep`**

```bicep
param name string
param location string
param tags object = {}
param storageAccountName string
param keyVaultName string
param containerAppsEnvironmentId string
param containerImage string

resource containerApp 'Microsoft.App/containerApps@2023-05-01' = {
  name: name
  location: location
  tags: union(tags, { 'azd-service-name': 'api' })
  identity: {
    type: 'SystemAssigned'  // 🔑 Enable managed identity
  }
  properties: {
    managedEnvironmentId: containerAppsEnvironmentId
    configuration: {
      ingress: {
        external: true
        targetPort: 3000
      }
    }
    template: {
      containers: [
        {
          name: 'api'
          image: containerImage // Must exist; configure registry credentials for private images
          resources: {
            cpu: json('0.5')
            memory: '1Gi'
          }
          env: [
            {
              name: 'AZURE_STORAGE_ACCOUNT_NAME'
              value: storageAccountName
            }
            {
              name: 'AZURE_KEY_VAULT_NAME'
              value: keyVaultName
            }
            // 🔑 No secrets - managed identity handles authentication!
          ]
        }
      ]
    }
  }
}

// Output the identity for RBAC assignments
output identityPrincipalId string = containerApp.identity.principalId
output id string = containerApp.id
output url string = 'https://${containerApp.properties.configuration.ingress.fqdn}'
```

### 4. RBAC റോൾ അസൈൻമെന്റ് മൊഡ്യൂൾ

**ഫയൽ: `infra/core/role-assignment.bicep`**

```bicep
param principalId string
param roleDefinitionId string  // Azure built-in role ID
@allowed(['storage', 'keyvault'])
param targetResourceType string
param targetResourceName string

// Typed existing resources give Bicep a valid resource scope, not a string ID.
resource storageTarget 'Microsoft.Storage/storageAccounts@2023-01-01' existing = {
  name: targetResourceName
}
resource vaultTarget 'Microsoft.KeyVault/vaults@2023-02-01' existing = {
  name: targetResourceName
}

resource storageAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = if (targetResourceType == 'storage') {
  name: guid(storageTarget.id, principalId, roleDefinitionId)
  scope: storageTarget
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', roleDefinitionId)
    principalId: principalId
    principalType: 'ServicePrincipal'
  }
}

resource vaultAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = if (targetResourceType == 'keyvault') {
  name: guid(vaultTarget.id, principalId, roleDefinitionId)
  scope: vaultTarget
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', roleDefinitionId)
    principalId: principalId
    principalType: 'ServicePrincipal'
  }
}

// This module assigns at the target resource scope, not the whole resource group.
```

### 5. മാനേജ്ഡ് ഐഡന്റിറ്റിയുള്ള ആപ്ലിക്കേഷൻ കോഡ്

**ഫയൽ: `src/app.js`**

```javascript
const express = require('express');
const { DefaultAzureCredential } = require('@azure/identity');
const { BlobServiceClient } = require('@azure/storage-blob');
const { SecretClient } = require('@azure/keyvault-secrets');

const app = express();
const PORT = process.env.PORT || 3000;

// 🔑 Initialize credential (works automatically with managed identity)
const credential = new DefaultAzureCredential();

// Azure Storage setup
const storageAccountName = process.env.AZURE_STORAGE_ACCOUNT_NAME;
const blobServiceClient = new BlobServiceClient(
  `https://${storageAccountName}.blob.core.windows.net`,
  credential  // No keys needed!
);

// Key Vault setup
const keyVaultName = process.env.AZURE_KEY_VAULT_NAME;
const secretClient = new SecretClient(
  `https://${keyVaultName}.vault.azure.net`,
  credential  // No keys needed!
);

// Health check
app.get('/health', (req, res) => {
  res.json({ status: 'healthy', authentication: 'managed-identity' });
});

// Upload file to blob storage
app.post('/upload', async (req, res) => {
  try {
    const containerClient = blobServiceClient.getContainerClient('uploads');
    await containerClient.createIfNotExists();
    
    const blobName = `file-${Date.now()}.txt`;
    const blockBlobClient = containerClient.getBlockBlobClient(blobName);
    
    const content = 'Hello from managed identity!';
    await blockBlobClient.upload(content, Buffer.byteLength(content));
    
    res.json({
      success: true,
      blobName: blobName,
      message: 'File uploaded using managed identity!'
    });
  } catch (error) {
    console.error('Upload error:', error);
    res.status(500).json({ error: error.message });
  }
});

// Get secret from Key Vault
app.get('/secret/:name', async (req, res) => {
  try {
    const secretName = req.params.name;
    const secret = await secretClient.getSecret(secretName);
    
    res.json({
      name: secretName,
      retrieved: secret.value !== undefined, // Never return the secret value to callers
      message: 'Secret retrieved using managed identity!'
    });
  } catch (error) {
    console.error('Secret error:', error);
    res.status(500).json({ error: error.message });
  }
});

// List blob containers (demonstrates read access)
app.get('/containers', async (req, res) => {
  try {
    const containers = [];
    for await (const container of blobServiceClient.listContainers()) {
      containers.push(container.name);
    }
    
    res.json({
      containers: containers,
      count: containers.length,
      message: 'Containers listed using managed identity!'
    });
  } catch (error) {
    console.error('List error:', error);
    res.status(500).json({ error: error.message });
  }
});

app.listen(PORT, () => {
  console.log(`Secure API listening on port ${PORT}`);
  console.log('Authentication: Managed Identity (passwordless)');
});
```

**ഫയൽ: `src/package.json`**

```json
{
  "name": "secure-app",
  "version": "1.0.0",
  "dependencies": {
    "express": "^4.18.2",
    "@azure/identity": "^4.0.0",
    "@azure/storage-blob": "^12.17.0",
    "@azure/keyvault-secrets": "^4.7.0"
  },
  "scripts": {
    "start": "node app.js"
  }
}
```

### 6. വിന്യസിച്ച് പരീക്ഷിക്കുക

ഈ കമാൻഡുകൾ പ്രവർത്തിപ്പിക്കുക **ശേഷം മാത്രം** നിങ്ങളുടെ സ്വന്തം പ്രോജക്റ്റിൽ വിട്ടുപോയ അടിസ്ഥാനസൗകര്യവും Dockerfile-ഉം അനുയോജ്യമായ `main.parameters.json` പൂർത്തിയാക്കിയാൽ. azd-ൽ ഇതുപയോഗിച്ച് ഓതന്റിക്കേറ്റ് ചെയ്യുക `azd auth login`; പിന്നീട് Azure CLI പരിശോധനകൾക്കായി വേറിട്ട് സൈൻ ഇൻ ചെയ്യുക `az login` . കാണിച്ചിരിക്കുന്ന എൻഡ്‌പോയിന്റുകൾ ഉദാഹരണങ്ങൾ മാത്രമാണ്; പൊതുവായി ഉപയോഗിക്കുന്നതിന് മുമ്പ് അനുയോജ്യമായ ആക്‌സസ് നിയന്ത്രണങ്ങൾ ആവശ്യമാണ്.

```bash
# Initialize AZD environment
azd init

# Deploy infrastructure and application
azd up

# Get the app URL
APP_URL=$(azd env get-value APP_URL)

# Test health check
curl $APP_URL/health
```

**✅ പ്രതീക്ഷിക്കുന്ന ഔട്ട്പുട്ട്:**
```json
{
  "status": "healthy",
  "authentication": "managed-identity"
}
```

**ബ്ലോബ് അപ്‌ലോഡ് പരീക്ഷിക്കുക:**
```bash
curl -X POST $APP_URL/upload
```

**✅ പ്രതീക്ഷിക്കുന്ന ഔട്ട്പുട്ട്:**
```json
{
  "success": true,
  "blobName": "file-1700404800000.txt",
  "message": "File uploaded using managed identity!"
}
```

**കണ്ടെയ്‌നർ ലിസ്റ്റിംഗ് പരീക്ഷിക്കുക:**
```bash
curl $APP_URL/containers
```

**✅ പ്രതീക്ഷിക്കുന്ന ഔട്ട്പുട്ട്:**
```json
{
  "containers": ["uploads"],
  "count": 1,
  "message": "Containers listed using managed identity!"
}
```

---

## സാധാരണ Azure RBAC റോളുകൾ

### മാനേജ്ഡ് ഐഡന്റിറ്റിക്കുള്ള ബിൽറ്റ്-ഇൻ റോൾ ഐഡികൾ

| സേവനം | റോളിന്റെ പേര് | റോൾ ഐഡി | അനുമതികൾ |
|---------|-----------|---------|-------------|
| **Storage** | Storage Blob Data Reader | `2a2b9908-6ea1-4ae2-8e65-a410df84e7d1` | ബ്ലോബുകളും കണ്ടെയ്‌നറുകളും വായിക്കുക |
| **Storage** | Storage Blob Data Contributor | `ba92f5b4-2d11-453d-a403-e96b0029c9fe` | ബ്ലോബുകൾ വായിക്കുക, എഴുതുക, ഇല്ലാതാക്കുക |
| **Storage** | Storage Queue Data Contributor | `974c5e8b-45b9-4653-ba55-5f855dd0fb88` | ക്യൂകൾ വായിക്കുക, എഴുതുക, ഇല്ലാതാക്കുക/സന്ദേശങ്ങൾ |
| **Key Vault** | Key Vault Secrets User | `4633458b-17de-408a-b874-0445c86b69e6` | രഹസ്യങ്ങൾ വായിക്കുക |
| **Key Vault** | Key Vault Secrets Officer | `b86a8fe4-44ce-4948-aee5-eccb2c155cd7` | രഹസ്യങ്ങൾ വായിക്കുക, എഴുതുക, ഇല്ലാതാക്കുക |
| **Cosmos DB** | Cosmos DB Built-in Data Reader | `00000000-0000-0000-0000-000000000001` | Cosmos DB ഡാറ്റ വായിക്കുക |
| **Cosmos DB** | Cosmos DB Built-in Data Contributor | `00000000-0000-0000-0000-000000000002` | Cosmos DB ഡാറ്റ വായിക്കുകയും എഴുതുകയും ചെയ്യുക |
| **SQL Database** | SQL DB Contributor | `9b7fa17d-e63e-47b0-bb0a-15c516ac86ec` | ഡാറ്റാബേസ് ഉറവിടങ്ങൾ കൈകാര്യം ചെയ്യുക; SQL ഡാറ്റയിലേക്ക് ആക്‌സസ് നൽകില്ല |
| **Service Bus** | Azure Service Bus Data Owner | `090c5cfd-751d-490a-894a-3ce6f1109419` | സന്ദേശങ്ങൾ അയയ്ക്കുക, സ്വീകരിക്കുക, കൈകാര്യം ചെയ്യുക |

### റോൾ ഐഡികൾ കണ്ടെത്തുന്ന വിധം

മുകളിലുള്ള Cosmos DB for NoSQL-ന്റെ രണ്ട് ഐഡികളും **സ്വദേശീയ Cosmos ഡാറ്റാ-പ്ലെയിൻ റോൾ നിർവചനങ്ങളാണ്**, Azure RBAC സബ്‌സ്‌ക്രിപ്ഷൻ റോൾ ഐഡികളല്ല. ഇവ അസൈൻ ചെയ്യാൻ ഉപയോഗിക്കുക `az cosmosdb sql role assignment create` (അല്ലെങ്കിൽ `Microsoft.DocumentDB/databaseAccounts/sqlRoleAssignments`); `az role assignment create`അല്ല, . SQL ഡാറ്റ ആക്‌സസിന് Entra ഡാറ്റാബേസ് ഉപയോക്താവും SQL അനുമതികളും ആവശ്യമാണ്.

```bash
# List all built-in roles
az role definition list --query "[].{Name:roleName, ID:name}" --output table

# Search for specific role
az role definition list --query "[?contains(roleName, 'Storage Blob')].{Name:roleName, ID:name}" --output table

# Get role details
az role definition list --name "Storage Blob Data Contributor"
```

---

## പ്രായോഗിക അഭ്യാസങ്ങൾ

**മൂന്ന് അഭ്യാസങ്ങൾക്കും ആവശ്യമായ സംയോജന മുൻവ്യവസ്ഥകൾ:** നിങ്ങളുടെ സ്വന്തം പ്രോജക്റ്റിൽ പ്രവർത്തിക്കുന്ന Container App ടെംപ്ലേറ്റ്, പൊരുത്തപ്പെടുന്ന Bicep ഉറവിടങ്ങൾ, Azure CLI/azd സൈൻ-ഇൻ, ആവശ്യമായ റോളുകൾ നൽകാനുള്ള അധികാരം എന്നിവ. ഇവ മാർഗനിർദേശത്തോടെയുള്ള മാറ്റങ്ങളാണ്; ഒറ്റയ്ക്ക് പ്രവർത്തിക്കുന്ന പ്രാദേശിക തുടക്കപ്പാക്കേജുകളല്ല. വിന്യസിച്ച ഉറവിടങ്ങളുടെ പേരുകൾ ഉപയോഗിച്ച് മാതൃകാപരമായ ഉറവിടനാമങ്ങൾ മാറ്റുക.

### അഭ്യാസം 1: നിലവിലുള്ള ആപ്പിന് മാനേജ്ഡ് ഐഡന്റിറ്റി പ്രവർത്തനക്ഷമമാക്കുക ⭐⭐ (ഇടത്തരം)

**ലക്ഷ്യം**: നിലവിലുള്ള Container App വിന്യാസത്തിലേക്ക് മാനേജ്ഡ് ഐഡന്റിറ്റി ചേർക്കുക

**സാഹചര്യം**: കണക്ഷൻ സ്ട്രിങ്ങുകൾ ഉപയോഗിക്കുന്ന ഒരു Container App നിങ്ങൾക്കുണ്ട്. അതിനെ മാനേജ്ഡ് ഐഡന്റിറ്റിയിലേക്ക് മാറ്റുക.

**ആരംഭാവസ്ഥ**: ഈ കോൺഫിഗറേഷനുള്ള Container App:

```bicep
// ❌ Current: Using connection string
env: [
  {
    name: 'STORAGE_CONNECTION_STRING'
    secretRef: 'storage-connection'
  }
]
```

**ഘട്ടങ്ങൾ**:

1. **Bicep-ൽ മാനേജ്ഡ് ഐഡന്റിറ്റി പ്രവർത്തനക്ഷമമാക്കുക:**

```bicep
resource containerApp 'Microsoft.App/containerApps@2023-05-01' = {
  name: 'myapp'
  identity: {
    type: 'SystemAssigned'  // Add this
  }
  // ... rest of configuration
}
```

2. **Storage ആക്‌സസ് അനുവദിക്കുക:**

```bicep
// Get storage account reference
resource storageAccount 'Microsoft.Storage/storageAccounts@2023-01-01' existing = {
  name: storageAccountName
}

// Assign role
resource roleAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  name: guid(containerApp.id, 'ba92f5b4-2d11-453d-a403-e96b0029c9fe', storageAccount.id)
  scope: storageAccount
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', 'ba92f5b4-2d11-453d-a403-e96b0029c9fe')
    principalId: containerApp.identity.principalId
    principalType: 'ServicePrincipal'
  }
}
```

3. **ആപ്ലിക്കേഷൻ കോഡ് പുതുക്കുക:**

**മുമ്പ് (കണക്ഷൻ സ്ട്രിംഗ്):**
```javascript
const { BlobServiceClient } = require('@azure/storage-blob');

const blobServiceClient = BlobServiceClient.fromConnectionString(
  process.env.STORAGE_CONNECTION_STRING
);
```

**ശേഷം (മാനേജ്ഡ് ഐഡന്റിറ്റി):**
```javascript
const { DefaultAzureCredential } = require('@azure/identity');
const { BlobServiceClient } = require('@azure/storage-blob');

const credential = new DefaultAzureCredential();
const blobServiceClient = new BlobServiceClient(
  `https://${process.env.STORAGE_ACCOUNT_NAME}.blob.core.windows.net`,
  credential
);
```

4. **എൻവയൺമെന്റ് വേരിയബിളുകൾ പുതുക്കുക:**

```bicep
env: [
  {
    name: 'STORAGE_ACCOUNT_NAME'
    value: storageAccountName  // Just the name, no secrets!
  }
  // Remove STORAGE_CONNECTION_STRING
]
```

5. **വിന്യസിച്ച് പരീക്ഷിക്കുക:**

```bash
# Redeploy
azd up

# Test that it still works
APP_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')
curl --fail -X POST "$APP_URL/upload"
```

**✅ വിജയ മാനദണ്ഡങ്ങൾ:**
- ✅ ആപ്ലിക്കേഷൻ പിശകുകളില്ലാതെ വിന്യസിക്കുന്നു
- ✅ Storage പ്രവർത്തനങ്ങൾ പ്രവർത്തിക്കുന്നു (അപ്‌ലോഡ്, ലിസ്റ്റ്, ഡൗൺലോഡ്)
- ✅ എൻവയൺമെന്റ് വേരിയബിളുകളിൽ കണക്ഷൻ സ്ട്രിങ്ങുകളില്ല
- ✅ Azure Portal-ലെ "Identity" ബ്ലേഡിൽ ഐഡന്റിറ്റി കാണാം

**പരിശോധിക്കൽ:**

```bash
# Check managed identity is enabled
az containerapp show \
  --name myapp \
  --resource-group rg-myapp \
  --query "identity.type"
# ✅ Expected: "SystemAssigned"

# Check role assignment
az role assignment list \
  --assignee $(az containerapp show --name myapp --resource-group rg-myapp --query "identity.principalId" -o tsv) \
  --scope /subscriptions/{sub-id}/resourceGroups/rg-myapp/providers/Microsoft.Storage/storageAccounts/mystorageaccount
# ✅ Expected: Shows "Storage Blob Data Contributor" role
```

**സമയം**: 20-30 മിനിറ്റ്

---

### അഭ്യാസം 2: യൂസർ-അസൈൻഡ് ഐഡന്റിറ്റി ഉപയോഗിച്ച് ഒന്നിലധികം സേവനങ്ങൾ ആക്‌സസ് ചെയ്യുക ⭐⭐⭐ (വിപുലമായത്)

**ലക്ഷ്യം**: ഒന്നിലധികം Container Apps-ൽ പങ്കിടുന്ന യൂസർ-അസൈൻഡ് ഐഡന്റിറ്റി സൃഷ്ടിക്കുക

**സാഹചര്യം**: ഒരേ Storage അക്കൗണ്ടും Key Vault-ഉം ആക്‌സസ് ചെയ്യേണ്ട 3 മൈക്രോസർവീസുകൾ നിങ്ങൾക്കുണ്ട്.

**ഘട്ടങ്ങൾ**:

1. **യൂസർ-അസൈൻഡ് ഐഡന്റിറ്റി സൃഷ്ടിക്കുക:**

**ഫയൽ: `infra/core/identity.bicep`**

```bicep
param name string
param location string
param tags object = {}

resource userAssignedIdentity 'Microsoft.ManagedIdentity/userAssignedIdentities@2023-01-31' = {
  name: name
  location: location
  tags: tags
}

output id string = userAssignedIdentity.id
output principalId string = userAssignedIdentity.properties.principalId
output clientId string = userAssignedIdentity.properties.clientId
```

2. **യൂസർ-അസൈൻഡ് ഐഡന്റിറ്റിക്ക് റോളുകൾ നൽകുക:**

```bicep
// In main.bicep
module userIdentity './core/identity.bicep' = {
  name: 'user-identity'
  scope: rg
  params: {
    name: 'id-${environmentName}'
    location: location
    tags: tags
  }
}

// Grant Storage access
resource storageRoleAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  name: guid(storageAccount.id, environmentName, 'storage-contributor')
  scope: storageAccount
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', 'ba92f5b4-2d11-453d-a403-e96b0029c9fe')
    principalId: userIdentity.outputs.principalId
    principalType: 'ServicePrincipal'
  }
}

// Grant Key Vault access
resource kvRoleAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  name: guid(keyVault.id, environmentName, 'kv-secrets-user')
  scope: keyVault
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '4633458b-17de-408a-b874-0445c86b69e6')
    principalId: userIdentity.outputs.principalId
    principalType: 'ServicePrincipal'
  }
}
```

3. **ഒന്നിലധികം Container Apps-കൾക്ക് ഒരേ ഐഡന്റിറ്റി നൽകുക:**

```bicep
resource apiGateway 'Microsoft.App/containerApps@2023-05-01' = {
  name: 'api-gateway'
  identity: {
    type: 'UserAssigned'
    userAssignedIdentities: {
      '${userIdentity.outputs.id}': {}
    }
  }
  // ... rest of config
}

resource productService 'Microsoft.App/containerApps@2023-05-01' = {
  name: 'product-service'
  identity: {
    type: 'UserAssigned'
    userAssignedIdentities: {
      '${userIdentity.outputs.id}': {}
    }
  }
  // ... rest of config
}

resource orderService 'Microsoft.App/containerApps@2023-05-01' = {
  name: 'order-service'
  identity: {
    type: 'UserAssigned'
    userAssignedIdentities: {
      '${userIdentity.outputs.id}': {}
    }
  }
  // ... rest of config
}
```

4. **ആപ്ലിക്കേഷൻ കോഡ് (എല്ലാ സേവനങ്ങളും ഒരേ മാതൃക ഉപയോഗിക്കുന്നു):**

```javascript
const { ManagedIdentityCredential } = require('@azure/identity');
const { BlobServiceClient } = require('@azure/storage-blob');

// For user-assigned identity, specify the client ID
const credential = new ManagedIdentityCredential(
  process.env.AZURE_CLIENT_ID  // User-assigned identity client ID
);

// Alternative (choose ONE credential declaration):
// const { DefaultAzureCredential } = require('@azure/identity');
// const credential = new DefaultAzureCredential({
//   managedIdentityClientId: process.env.AZURE_CLIENT_ID
// });

const blobServiceClient = new BlobServiceClient(
  `https://${process.env.STORAGE_ACCOUNT_NAME}.blob.core.windows.net`,
  credential
);
```

ഓരോ Container App-ന്റെയും റൺടൈം ക്രമീകരിക്കുക `AZURE_CLIENT_ID` ലേക്ക് `userIdentity.outputs.clientId` കൂടാതെ `STORAGE_ACCOUNT_NAME` Bicep-ൽ നിങ്ങളുടെ സ്റ്റോറേജിന്റെ പേരിലേക്കും. ഐഡന്റിറ്റി നൽകുകയോ പ്രവർത്തിപ്പിക്കുകയോ മാത്രം ചെയ്യുന്നത് `azd env set` ഈ റൺടൈം മൂല്യങ്ങൾ ക്രമീകരിക്കില്ല.

5. **വിന്യസിച്ച് പരിശോധിക്കുക:**

```bash
azd up

# Test all services can access storage
# Replace with the actual ingress URLs reported for your three services
curl --fail -X POST "$API_GATEWAY_URL/upload"
curl --fail -X POST "$PRODUCT_SERVICE_URL/upload"
curl --fail -X POST "$ORDER_SERVICE_URL/upload"
```

**✅ വിജയ മാനദണ്ഡങ്ങൾ:**
- ✅ 3 സേവനങ്ങൾക്കായി ഒരു ഐഡന്റിറ്റി പങ്കിടുന്നു
- എല്ലാ സേവനങ്ങൾക്കും Storage-യും Key Vault-ും ആക്സസ് ചെയ്യാനാകും
- ഒരു സേവനം ഇല്ലാതാക്കിയാലും ഐഡന്റിറ്റി നിലനിൽക്കും
- അനുമതികൾ കേന്ദ്രമായി കൈകാര്യം ചെയ്യുന്നു

**ഉപയോക്താവ് നിയോഗിച്ച ഐഡന്റിറ്റിയുടെ നേട്ടങ്ങൾ:**
- കൈകാര്യം ചെയ്യാൻ ഒരേയൊരു ഐഡന്റിറ്റി
- സേവനങ്ങളിലുടനീളം ഒരേപോലുള്ള അനുമതികൾ
- സേവനം ഇല്ലാതാക്കിയാലും നിലനിൽക്കുന്നു
- സങ്കീർണ്ണമായ ആർക്കിടെക്ചറുകൾക്ക് കൂടുതൽ അനുയോജ്യം

**സമയം**: 30-40 മിനിറ്റ്

---

### വ്യായാമം 3: Key Vault സീക്രട്ട് റൊട്ടേഷൻ നടപ്പിലാക്കുക ⭐⭐⭐ (ഉന്നതം)

**ലക്ഷ്യം**: മാനേജ്‌ഡ് ഐഡന്റിറ്റി ഉപയോഗിച്ച് Key Vault-ൽ മൂന്നാം കക്ഷി API കീകൾ സൂക്ഷിക്കുകയും അവ ആക്സസ് ചെയ്യുകയും ചെയ്യുക

**സാഹചര്യം**: നിങ്ങളുടെ ആപ്പിന് ഒരു ബാഹ്യ API വിളിക്കേണ്ടതുണ്ട് (OpenAI, Stripe, SendGrid) അതിന് API കീകൾ ആവശ്യമാണ്.

**ഘട്ടങ്ങൾ**:

1. **RBAC ഉപയോഗിച്ച് Key Vault സൃഷ്ടിക്കുക:**

**ഫയൽ: `infra/core/keyvault.bicep`**

```bicep
param name string
param location string
param tags object = {}

resource keyVault 'Microsoft.KeyVault/vaults@2023-02-01' = {
  name: name
  location: location
  tags: tags
  properties: {
    enableRbacAuthorization: true  // Use RBAC instead of access policies
    sku: {
      family: 'A'
      name: 'standard'
    }
    tenantId: subscription().tenantId
    enableSoftDelete: true
    softDeleteRetentionInDays: 90
  }
}

// Allow Container App to read secrets
output id string = keyVault.id
output name string = keyVault.name
output uri string = keyVault.properties.vaultUri
```

2. **Key Vault-ൽ സീക്രട്ടുകൾ സൂക്ഷിക്കുക:**

```bash
# Get Key Vault name
KV_NAME=$(azd env get-value AZURE_KEY_VAULT_NAME)

# Store third-party API keys
az keyvault secret set \
  --vault-name $KV_NAME \
  --name "OpenAI-ApiKey" \
  --value "sk-proj-xxxxxxxxxxxxx"

az keyvault secret set \
  --vault-name $KV_NAME \
  --name "Stripe-ApiKey" \
  --value "sk_live_xxxxxxxxxxxxx"

az keyvault secret set \
  --vault-name $KV_NAME \
  --name "SendGrid-ApiKey" \
  --value "SG.xxxxxxxxxxxxx"
```

3. **സീക്രട്ടുകൾ വീണ്ടെടുക്കാനുള്ള ആപ്ലിക്കേഷൻ കോഡ്:**

**ഫയൽ: `src/config.js`**

```javascript
const { DefaultAzureCredential } = require('@azure/identity');
const { SecretClient } = require('@azure/keyvault-secrets');

class Config {
  constructor() {
    this.credential = new DefaultAzureCredential();
    this.secretClient = new SecretClient(
      `https://${process.env.AZURE_KEY_VAULT_NAME}.vault.azure.net`,
      this.credential
    );
    this.cache = {};
  }

  async getSecret(secretName) {
    // Check cache first
    if (this.cache[secretName]) {
      return this.cache[secretName];
    }

    try {
      const secret = await this.secretClient.getSecret(secretName);
      this.cache[secretName] = secret.value;
      console.log(`✅ Retrieved secret: ${secretName}`);
      return secret.value;
    } catch (error) {
      console.error(`❌ Failed to get secret ${secretName}:`, error.message);
      throw error;
    }
  }

  async getOpenAIKey() {
    return this.getSecret('OpenAI-ApiKey');
  }

  async getStripeKey() {
    return this.getSecret('Stripe-ApiKey');
  }

  async getSendGridKey() {
    return this.getSecret('SendGrid-ApiKey');
  }
}

module.exports = new Config();
```

4. **ആപ്ലിക്കേഷനിൽ സീക്രട്ടുകൾ ഉപയോഗിക്കുക:**

**ഫയൽ: `src/app.js`**

ഈ **പകരം ഉപയോഗിക്കാവുന്ന ആപ്ലിക്കേഷൻ കോഡ് ഭാഗത്തിന്** ആവശ്യമാണ് `npm install openai`, യഥാർത്ഥമായ ഒരു മൂന്നാം കക്ഷി കീ, ആക്സസ് ചെയ്യാവുന്ന ഒരു മോഡൽ, പ്രവർത്തിക്കുന്ന നിങ്ങളുടെ പ്രോജക്റ്റിലെ ഇൻഫ്രാസ്ട്രക്ചർ എന്നിവ. ഇത് Azure OpenAI വിന്യാസത്തെ അല്ല, OpenAI-യെയാണ് നേരിട്ട് വിളിക്കുന്നത്. താഴെയുള്ള പ്ലേസ്‌ഹോൾഡർ കീകൾ അഭ്യർത്ഥനയ്ക്ക് അനുമതി നൽകില്ല.

```javascript
const express = require('express');
const config = require('./config');
const { OpenAI } = require('openai');

const app = express();

// Initialize OpenAI with key from Key Vault
let openaiClient;

async function initializeServices() {
  const openaiKey = await config.getOpenAIKey();
  openaiClient = new OpenAI({ apiKey: openaiKey });
  console.log('✅ Services initialized with secrets from Key Vault');
}

app.post('/chat', async (req, res) => {
  try {
    const completion = await openaiClient.chat.completions.create({
      model: 'gpt-4.1',
      messages: [{ role: 'user', content: 'Hello!' }]
    });
    
    res.json({
      response: completion.choices[0].message.content,
      authentication: 'Key from Key Vault via Managed Identity'
    });
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

// Start listening only after initialization succeeds.
initializeServices().then(() => {
  app.listen(3000, () => console.log('Key Vault demo running'));
}).catch(error => {
  console.error('Initialization failed:', error.message);
  process.exitCode = 1;
});
```

5. **വിന്യസിച്ച് പരീക്ഷിക്കുക:**

```bash
azd up

# Test that API keys work
curl -X POST https://myapp.azurecontainerapps.io/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"Hello AI"}'
```

**✅ വിജയ മാനദണ്ഡങ്ങൾ:**
- ✅ കോഡിലോ പരിസ്ഥിതി വേരിയബിളുകളിലോ API കീകളില്ല
- ആപ്ലിക്കേഷൻ Key Vault-ൽ നിന്ന് കീകൾ വീണ്ടെടുക്കുന്നു
- മൂന്നാം കക്ഷി API-കൾ ശരിയായി പ്രവർത്തിക്കുന്നു
- കോഡിൽ മാറ്റം വരുത്താതെ കീകൾ റൊട്ടേറ്റ് ചെയ്യാനാകും

**ഒരു സീക്രട്ട് റൊട്ടേറ്റ് ചെയ്യുക:**

```bash
# Update secret in Key Vault
az keyvault secret set \
  --vault-name $KV_NAME \
  --name "OpenAI-ApiKey" \
  --value "sk-proj-NEW_KEY_HERE"

# Find the active revision name, then restart it to clear the in-process cache
az containerapp revision list --name myapp --resource-group rg-myapp --output table
az containerapp revision restart \
  --name myapp \
  --resource-group rg-myapp \
  --revision "<active-revision-name>"
```

**സമയം**: 25-35 മിനിറ്റ്

---

## അറിവ് പരിശോധിക്കൽ

### 1. ഓതന്റിക്കേഷൻ മാതൃകകൾ ✓

നിങ്ങളുടെ അറിവ് പരിശോധിക്കുക:

- [ ] **ചോ 1**: ഓതന്റിക്കേഷന്റെ മൂന്ന് പ്രധാന മാതൃകകൾ ഏതൊക്കെയാണ്? 
  - **ഉ**: കണക്ഷൻ സ്ട്രിങ്ങുകൾ (പഴയ രീതി)Key Vault റഫറൻസുകൾ (പരിവർത്തന ഘട്ടം)മാനേജ്‌ഡ് ഐഡന്റിറ്റി (മികച്ചത്)

- [ ] **ചോ 2**: കണക്ഷൻ സ്ട്രിങ്ങുകളേക്കാൾ മാനേജ്‌ഡ് ഐഡന്റിറ്റി മികച്ചതാകുന്നത് എന്തുകൊണ്ട്?
  - **ഉ**: കോഡിൽ സീക്രട്ടുകളില്ല, സ്വയമേവ റൊട്ടേഷൻ, പൂർണ്ണ ഓഡിറ്റ് രേഖ, RBAC അനുമതികൾ

- [ ] **ചോ 3**: സിസ്റ്റം നിയോഗിച്ച ഐഡന്റിറ്റിക്ക് പകരം ഉപയോക്താവ് നിയോഗിച്ച ഐഡന്റിറ്റി എപ്പോൾ ഉപയോഗിക്കും?
  - **ഉ**: ഒന്നിലധികം റിസോഴ്‌സുകൾക്കിടയിൽ ഐഡന്റിറ്റി പങ്കിടുമ്പോഴോ, ഐഡന്റിറ്റിയുടെ ലൈഫ്‌സൈക്കിൾ റിസോഴ്‌സിന്റെ ലൈഫ്‌സൈക്കിളിൽ നിന്ന് സ്വതന്ത്രമായിരിക്കുമ്പോഴോ

**പ്രായോഗിക പരിശോധന:**
```bash
# Check what type of identity your app uses
az containerapp show \
  --name myapp \
  --resource-group rg-myapp \
  --query "identity.type"

# List all role assignments for the identity
az role assignment list \
  --assignee $(az containerapp show --name myapp --resource-group rg-myapp --query "identity.principalId" -o tsv)
```

---

### 2. RBAC-യും അനുമതികളും ✓

നിങ്ങളുടെ അറിവ് പരിശോധിക്കുക:

- [ ] **ചോ 1**: "Storage Blob Data Contributor"-ന്റെ റോൾ ID എന്താണ്?
  - **ഉ**: `ba92f5b4-2d11-453d-a403-e96b0029c9fe`

- [ ] **ചോ 2**: "Key Vault Secrets User" എന്തെല്ലാം അനുമതികളാണ് നൽകുന്നത്?
  - **ഉ**: സീക്രട്ടുകൾക്ക് വായന-മാത്രം ആക്സസ് (സൃഷ്ടിക്കാനോ പുതുക്കാനോ ഇല്ലാതാക്കാനോ കഴിയില്ല)

- [ ] **ചോ 3**: ഒരു Container App-ന് Azure SQL ആക്സസ് എങ്ങനെ അനുവദിക്കും?
  - **ഉ**: Microsoft Entra ഓതന്റിക്കേഷൻ ക്രമീകരിക്കുക, ഐഡന്റിറ്റിയെ ഡാറ്റാബേസ് ഉപയോക്താവായി സൃഷ്ടിക്കുക, ആവശ്യമായ SQL അനുമതികൾ നൽകുക. "SQL DB Contributor" Azure റിസോഴ്‌സുകൾ മാത്രം കൈകാര്യം ചെയ്യുന്നു; ക്വെറികൾക്ക് അനുമതി നൽകുന്നില്ല.

**പ്രായോഗിക പരിശോധന:**
```bash
# Find specific role
az role definition list --name "Storage Blob Data Contributor"

# Check what roles are assigned to your identity
PRINCIPAL_ID=$(az containerapp show --name myapp --resource-group rg-myapp --query "identity.principalId" -o tsv)
az role assignment list --assignee $PRINCIPAL_ID --output table
```

---

### 3. Key Vault സംയോജനം ✓

നിങ്ങളുടെ അറിവ് പരിശോധിക്കുക:

- [ ] **ചോ 1**: ആക്സസ് നയങ്ങൾക്ക് പകരം Key Vault-നായി RBAC എങ്ങനെ പ്രവർത്തനക്ഷമമാക്കും?
  - **ഉ**: Bicep-ൽ `enableRbacAuthorization: true` ക്രമീകരിക്കുക

- [ ] **ചോ 2**: മാനേജ്‌ഡ് ഐഡന്റിറ്റി ഓതന്റിക്കേഷൻ കൈകാര്യം ചെയ്യുന്ന Azure SDK ലൈബ്രറി ഏതാണ്?
  - **ഉ**: `@azure/identity` ഉള്ള `DefaultAzureCredential` ക്ലാസ്

- [ ] **ചോ 3**: Key Vault സീക്രട്ടുകൾ കാഷെയിൽ എത്രനേരം തുടരും?
  - **ഉ**: ആപ്ലിക്കേഷനെ ആശ്രയിച്ചിരിക്കും; നിങ്ങളുടെ സ്വന്തം കാഷിംഗ് തന്ത്രം നടപ്പിലാക്കുക

**പ്രായോഗിക പരിശോധന:**
```bash
# Test Key Vault access
az keyvault secret show \
  --vault-name $KV_NAME \
  --name "OpenAI-ApiKey" \
  --query "{name:name,enabled:attributes.enabled}"

# Check RBAC is enabled
az keyvault show \
  --name $KV_NAME \
  --query "properties.enableRbacAuthorization"
# ✅ Expected: true
```

---

## സുരക്ഷാ മികച്ച രീതികൾ

### ✅ ചെയ്യേണ്ടത്:

1. **പ്രൊഡക്ഷനിൽ എല്ലായ്പ്പോഴും മാനേജ്‌ഡ് ഐഡന്റിറ്റി ഉപയോഗിക്കുക**
   ```bicep
   identity: {
     type: 'SystemAssigned'
   }
   ```

2. **ഏറ്റവും കുറഞ്ഞ അനുമതിയുള്ള RBAC റോളുകൾ ഉപയോഗിക്കുക**
   - സാധ്യമാകുമ്പോൾ "Reader" റോളുകൾ ഉപയോഗിക്കുക
   - ആവശ്യമില്ലെങ്കിൽ "Owner" അല്ലെങ്കിൽ "Contributor" ഉപയോഗിക്കരുത്

3. **മൂന്നാം കക്ഷി കീകൾ Key Vault-ൽ സൂക്ഷിക്കുക**
   ```javascript
   const apiKey = await secretClient.getSecret('ThirdPartyApiKey');
   ```

4. **ഓഡിറ്റ് ലോഗിംഗ് പ്രവർത്തനക്ഷമമാക്കുക** (ഭാഗിക റിസോഴ്‌സ് ഭാഗം; നിങ്ങളുടെ vault, workspace പ്രഖ്യാപനങ്ങളുമായി ലയിപ്പിക്കുക)
   ```bicep
   resource vaultDiagnostics 'Microsoft.Insights/diagnosticSettings@2021-05-01-preview' = {
     name: 'vault-audit'
     scope: keyVault
     properties: {
       workspaceId: logAnalytics.id
       logs: [{ category: 'AuditEvent', enabled: true }]
     }
   }
   ```

5. **dev-നായി വ്യത്യസ്ത ഐഡന്റിറ്റികൾ ഉപയോഗിക്കുക/സ്റ്റേജിംഗ്/പ്രൊഡക്ഷൻ**
   ```bash
   azd env new dev
   azd env new staging
   azd env new prod
   ```

6. **സീക്രട്ടുകൾ പതിവായി റൊട്ടേറ്റ് ചെയ്യുക**
   - Key Vault സീക്രട്ടുകൾക്ക് കാലാവധി തീയതികൾ നിശ്ചയിക്കുക
   - Azure Functions ഉപയോഗിച്ച് റൊട്ടേഷൻ ഓട്ടോമേറ്റ് ചെയ്യുക

### ❌ ചെയ്യരുതാത്തത്:

1. **സീക്രട്ടുകൾ ഒരിക്കലും കോഡിൽ നേരിട്ട് എഴുതരുത്**
   ```javascript
   // ❌ BAD
   const apiKey = "sk-proj-xxxxxxxxxxxxx";
   ```

2. **പ്രൊഡക്ഷനിൽ കണക്ഷൻ സ്ട്രിങ്ങുകൾ ഉപയോഗിക്കരുത്**
   ```javascript
   // ❌ BAD
   BlobServiceClient.fromConnectionString(process.env.STORAGE_CONNECTION_STRING)
   ```

3. **അമിതമായ അനുമതികൾ നൽകരുത്**
   ```bicep
   // ❌ BAD - too much access
   roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '8e3af657-a8ff-443c-a75c-2fe8c4bcb635')
   
   // ✅ GOOD - least privilege
   roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '2a2b9908-6ea1-4ae2-8e65-a410df84e7d1')
   ```

4. **സീക്രട്ടുകൾ ലോഗ് ചെയ്യരുത്**
   ```javascript
   // ❌ BAD
   console.log('API Key:', apiKey);
   
   // ✅ GOOD
   console.log('API Key retrieved successfully');
   ```

5. **വ്യത്യസ്ത പരിസ്ഥിതികളിൽ പ്രൊഡക്ഷൻ ഐഡന്റിറ്റികൾ പങ്കിടരുത്**
   ```bicep
   // ❌ BAD - same identity for dev and prod
   // ✅ GOOD - separate identities per environment
   ```

---

## പ്രശ്നപരിഹാര ഗൈഡ്

### പ്രശ്നം: Azure Storage ആക്സസ് ചെയ്യുമ്പോൾ "Unauthorized" ലഭിക്കുന്നു

**ലക്ഷണങ്ങൾ:**
```
Error: Unauthorized (403)
AuthorizationPermissionMismatch: This request is not authorized to perform this operation
```

**നിർണയം:**

```bash
# Check if managed identity is enabled
az containerapp show \
  --name myapp \
  --resource-group rg-myapp \
  --query "identity.type"
# ✅ Expected: "SystemAssigned" or "UserAssigned"

# Check role assignments
PRINCIPAL_ID=$(az containerapp show --name myapp --resource-group rg-myapp --query "identity.principalId" -o tsv)
az role assignment list --assignee $PRINCIPAL_ID

# Expected: Should see "Storage Blob Data Contributor" or similar role
```

**പരിഹാരങ്ങൾ:**

1. **ശരിയായ RBAC റോൾ നൽകുക:**
```bash
STORAGE_ID=$(az storage account show --name mystorageaccount --resource-group rg-myapp --query "id" -o tsv)
az role assignment create \
  --assignee $PRINCIPAL_ID \
  --role "Storage Blob Data Contributor" \
  --scope $STORAGE_ID
```

2. **പ്രചാരണം നടക്കുന്നതുവരെ കാത്തിരിക്കുക (ഇതിന് 5-10 മിനിറ്റ് എടുത്തേക്കാം):**
```bash
# Check role assignment status
az role assignment list --assignee $PRINCIPAL_ID --scope $STORAGE_ID
```

3. **ആപ്ലിക്കേഷൻ കോഡ് ശരിയായ ക്രെഡൻഷ്യൽ ഉപയോഗിക്കുന്നുവെന്ന് ഉറപ്പാക്കുക:**
```javascript
// Make sure you're using DefaultAzureCredential
const credential = new DefaultAzureCredential();
```

---

### പ്രശ്നം: Key Vault ആക്സസ് നിഷേധിച്ചു

**ലക്ഷണങ്ങൾ:**
```
Error: Forbidden (403)
The user, group or application does not have secrets get permission
```

**നിർണയം:**

```bash
# Check Key Vault RBAC is enabled
az keyvault show \
  --name $KV_NAME \
  --query "properties.enableRbacAuthorization"
# ✅ Expected: true

# Check role assignments
az role assignment list \
  --assignee $PRINCIPAL_ID \
  --scope /subscriptions/{sub-id}/resourceGroups/rg-myapp/providers/Microsoft.KeyVault/vaults/$KV_NAME
```

**പരിഹാരങ്ങൾ:**

1. **Key Vault-ൽ RBAC പ്രവർത്തനക്ഷമമാക്കുക:**
```bash
az keyvault update \
  --name $KV_NAME \
  --enable-rbac-authorization true
```

2. **Key Vault Secrets User റോൾ നൽകുക:**
```bash
KV_ID=$(az keyvault show --name $KV_NAME --query "id" -o tsv)
az role assignment create \
  --assignee $PRINCIPAL_ID \
  --role "Key Vault Secrets User" \
  --scope $KV_ID
```

---

### പ്രശ്നം: DefaultAzureCredential പ്രാദേശികമായി പരാജയപ്പെടുന്നു

**ലക്ഷണങ്ങൾ:**
```
Error: DefaultAzureCredential failed to retrieve a token
CredentialUnavailableError: No credential available
```

**നിർണയം:**

```bash
# Check if you're logged in
az account show

# Check Azure CLI authentication
az ad signed-in-user show
```

**പരിഹാരങ്ങൾ:**

1. **Azure CLI-യിൽ സൈൻ ഇൻ ചെയ്യുക:**
```bash
az login
```

2. **Azure സബ്സ്ക്രിപ്ഷൻ സജ്ജമാക്കുക:**
```bash
az account set --subscription "Your Subscription Name"
```

3. **പ്രാദേശിക വികസനത്തിനായി പരിസ്ഥിതി വേരിയബിളുകൾ ഉപയോഗിക്കുക:**
```bash
export AZURE_TENANT_ID="your-tenant-id"
export AZURE_CLIENT_ID="your-client-id"
export AZURE_CLIENT_SECRET="your-client-secret"
```

4. **അല്ലെങ്കിൽ പ്രാദേശികമായി മറ്റൊരു ക്രെഡൻഷ്യൽ ഉപയോഗിക്കുക:**
```javascript
const { DefaultAzureCredential, AzureCliCredential } = require('@azure/identity');

// Use AzureCliCredential for local dev
const credential = process.env.NODE_ENV === 'production' 
  ? new DefaultAzureCredential()
  : new AzureCliCredential();
```

---

### പ്രശ്നം: റോൾ അസൈൻമെന്റ് പ്രചാരണം നടക്കാൻ ഏറെ സമയമെടുക്കുന്നു

**ലക്ഷണങ്ങൾ:**
- റോൾ വിജയകരമായി അസൈൻ ചെയ്തു
- ഇപ്പോഴും 403 പിശകുകൾ ലഭിക്കുന്നു
- ഇടവിട്ടുള്ള ആക്സസ് (ചിലപ്പോൾ പ്രവർത്തിക്കും, ചിലപ്പോൾ പ്രവർത്തിക്കില്ല)

**വിശദീകരണം:**
Azure RBAC മാറ്റങ്ങൾ ആഗോളതലത്തിൽ പ്രചരിക്കാൻ 5-10 മിനിറ്റ് എടുത്തേക്കാം.

**പരിഹാരം:**

```bash
# Wait and retry
echo "Waiting for RBAC propagation..."
sleep 300  # Wait 5 minutes

# Test access
curl --fail -X POST "$APP_URL/upload"

# If still failing, restart the app
az containerapp revision restart \
  --name myapp \
  --resource-group rg-myapp \
  --revision "<active-revision-name>"
```

---

## ചെലവിനെക്കുറിച്ചുള്ള പരിഗണനകൾ

### മാനേജ്‌ഡ് ഐഡന്റിറ്റിയുടെ ചെലവുകൾ

| റിസോഴ്‌സ് | ചെലവ് |
|----------|------|
| **മാനേജ്‌ഡ് ഐഡന്റിറ്റി** | 🆓 **സൗജന്യം** - നിരക്കില്ല |
| **RBAC റോൾ അസൈൻമെന്റുകൾ** | 🆓 **സൗജന്യം** - നിരക്കില്ല |
| **Microsoft Entra ID ടോക്കൺ അഭ്യർത്ഥനകൾ** | 🆓 **സൗജന്യം** - ഉൾപ്പെടുത്തിയിരിക്കുന്നു |
| **Key Vault പ്രവർത്തനങ്ങൾ** | $10,000 പ്രവർത്തനങ്ങൾക്ക് 0.03 |
| **Key Vault സീക്രട്ടുകളുടെ സംഭരണം** | നിലവിലെ നിരക്കുകൾ പരിശോധിക്കുക; ഓരോ സീക്രട്ടിനും പ്രതിമാസ സംഭരണ നിരക്കുണ്ടെന്ന് കരുതരുത് |

**മാനേജ്‌ഡ് ഐഡന്റിറ്റി പണം ലാഭിക്കുന്നത് ഇങ്ങനെ::**
- ✅ സേവനങ്ങൾ തമ്മിലുള്ള ഓതന്റിക്കേഷനായി Key Vault പ്രവർത്തനങ്ങൾ ഒഴിവാക്കുന്നു
- ✅ സുരക്ഷാ സംഭവങ്ങൾ കുറയ്ക്കുന്നു (ക്രെഡൻഷ്യലുകൾ ചോർന്നുപോകില്ല)
- ✅ പ്രവർത്തനഭാരം കുറയ്ക്കുന്നു (കൈകൊണ്ടുള്ള റൊട്ടേഷൻ വേണ്ട)

ആപ്ലിക്കേഷൻ അഭ്യർത്ഥനകളുടെ എണ്ണം, Key Vault പ്രവർത്തനങ്ങളുടെ എണ്ണത്തിന് തുല്യമല്ല: കാഷിംഗും റൊട്ടേഷൻ രീതികളും സീക്രട്ടുകൾ വായിക്കുന്നതിനുള്ള ചെലവ് നിശ്ചയിക്കുന്നു. ഐഡന്റിറ്റി കമ്പ്യൂട്ട്/സ്റ്റോറേജ് ചാർജുകൾ ഒഴിവാക്കുന്നില്ല. നിങ്ങളുടെ മേഖലയിൽ പ്രതിമാസ ലാഭം അഭ്യർത്ഥനകളുടെ എണ്ണത്തിൽ നിന്ന് മാത്രം കണക്കാക്കാതെ, [Key Vault നിരക്കുകളും](https://azure.microsoft.com/pricing/details/key-vault/) Azure Pricing Calculator-ഉം പരിശോധിക്കുക.

---

## കൂടുതൽ അറിയുക

### ഔദ്യോഗിക ഡോക്യുമെന്റേഷൻ
- [Azure Managed Identity](https://learn.microsoft.com/entra/identity/managed-identities-azure-resources/overview)
- [Azure RBAC](https://learn.microsoft.com/azure/role-based-access-control/overview)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/overview)
- [DefaultAzureCredential](https://learn.microsoft.com/dotnet/api/azure.identity.defaultazurecredential)

### SDK ഡോക്യുമെന്റേഷൻ
- [@azure/identity (Node.js)](https://www.npmjs.com/package/@azure/identity)
- [Azure.Identity (C#)](https://www.nuget.org/packages/Azure.Identity/)
- [azure-identity (Python)](https://pypi.org/project/azure-identity/)

### ഈ കോഴ്‌സിലെ അടുത്ത ഘട്ടങ്ങൾ
- ← മുമ്പത്തേത്: [കോൺഫിഗറേഷൻ മാനേജ്‌മെന്റ്](configuration.md)
- → അടുത്തത്: [Infrastructure as Code](../chapter-04-infrastructure/README.md)
- 🏠 [കോഴ്‌സ് ഹോം](../../README.md)

### ബന്ധപ്പെട്ട ഉദാഹരണങ്ങൾ
- [Microsoft Foundry Models ചാറ്റ് ഉദാഹരണം](../../../../examples/azure-openai-chat) - Microsoft Foundry Models-നായി മാനേജ്‌ഡ് ഐഡന്റിറ്റി ഉപയോഗിക്കുന്നു
- [മൈക്രോസർവീസസ് ഉദാഹരണം](../../../../examples/microservices) - ഒന്നിലധികം സേവനങ്ങളിലെ ഓതന്റിക്കേഷൻ മാതൃകകൾ

---

## സംഗ്രഹം

**നിങ്ങൾ പഠിച്ചത്:**
- ✅ മൂന്ന് ഓതന്റിക്കേഷൻ മാതൃകകൾ (കണക്ഷൻ സ്ട്രിങ്ങുകൾ, Key Vault, മാനേജ്‌ഡ് ഐഡന്റിറ്റി)
- ✅ AZD-യിൽ മാനേജ്‌ഡ് ഐഡന്റിറ്റി എങ്ങനെ പ്രവർത്തനക്ഷമമാക്കുകയും ക്രമീകരിക്കുകയും ചെയ്യാം
- ✅ Azure സേവനങ്ങൾക്കുള്ള RBAC റോൾ അസൈൻമെന്റുകൾ
- ✅ മൂന്നാം കക്ഷി സീക്രട്ടുകൾക്കായുള്ള Key Vault സംയോജനം
- ✅ ഉപയോക്താവ് നിയോഗിച്ചതും സിസ്റ്റം നിയോഗിച്ചതുമായ ഐഡന്റിറ്റികൾ
- ✅ സുരക്ഷാ മികച്ച രീതികളും പ്രശ്നപരിഹാരവും

**പ്രധാന കാര്യങ്ങൾ:**
1. **പ്രൊഡക്ഷനിൽ എല്ലായ്പ്പോഴും മാനേജ്‌ഡ് ഐഡന്റിറ്റി ഉപയോഗിക്കുക** - സീക്രട്ടുകളില്ല, സ്വയമേവ റൊട്ടേഷൻ
2. **ഏറ്റവും കുറഞ്ഞ അനുമതിയുള്ള RBAC റോളുകൾ ഉപയോഗിക്കുക** - ആവശ്യമായ അനുമതികൾ മാത്രം നൽകുക
3. **മൂന്നാം കക്ഷി കീകൾ Key Vault-ൽ സൂക്ഷിക്കുക** - സീക്രട്ടുകളുടെ കേന്ദ്രഭാഷത്തിലുള്ള മാനേജ്‌മെന്റ്
4. **ഓരോ പരിസ്ഥിതിക്കും വ്യത്യസ്ത ഐഡന്റിറ്റികൾ ഉപയോഗിക്കുക** - dev, സ്റ്റേജിംഗ്, പ്രൊഡക്ഷൻ എന്നിവ വേർതിരിക്കുക
5. **ഓഡിറ്റ് ലോഗിംഗ് പ്രവർത്തനക്ഷമമാക്കുക** - ആരാണ് എന്ത് ആക്സസ് ചെയ്തതെന്ന് നിരീക്ഷിക്കുക

**അടുത്ത ഘട്ടങ്ങൾ:**
1. മുകളിലെ പ്രായോഗിക വ്യായാമങ്ങൾ പൂർത്തിയാക്കുക
2. നിലവിലുള്ള ഒരു ആപ്പിനെ കണക്ഷൻ സ്ട്രിങ്ങുകളിൽ നിന്ന് മാനേജ്‌ഡ് ഐഡന്റിറ്റിയിലേക്ക് മാറ്റുക
3. തുടക്കക്കാർക്കുള്ള വിന്യാസ നടപടിക്രമം വീണ്ടും പരിശോധിക്കുക: [ആദ്യ പ്രോജക്റ്റ്](../chapter-01-foundation/first-project.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->