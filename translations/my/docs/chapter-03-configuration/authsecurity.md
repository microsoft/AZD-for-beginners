# အထောက်အထားစိစစ်မှုပုံစံများနှင့် စီမံခန့်ခွဲထားသော အထောက်အထား

⏱️ **ခန့်မှန်းကြာချိန်**: ဖတ်ရှုရန် ၄၅–၆၀ မိနစ်၊ လေ့ကျင့်ခန်းများ ပေါင်းစည်းရန် အချိန်ပိုထားပါ | 💰 **ကုန်ကျစရိတ်အပေါ် သက်ရောက်မှု**: Identity/RBAC တို့ကို အခမဲ့အသုံးပြုနိုင်သည်။ အသုံးပြုထားသော compute၊ storage နှင့် Key Vault တို့အတွက် ကောက်ခံမည် | ⭐ **ရှုပ်ထွေးမှု**: အလယ်အလတ်

> ပြန်လည်သုံးသပ်သည့်အချိန် `azd 1.37.2` (၂၀၂၆ နိုဝင်ဘာ)။ ဤသင်ခန်းစာတွင် ပါဝင်သည်မှာ **နမူနာသဘော ပေါင်းစည်းမှုအပိုင်းအစများသာဖြစ်ပြီး ဒေါင်းလုဒ်လုပ်နိုင်သည့် ပြည့်စုံသော `secure-app` template**. ဖော်ပြထားသောဖိုင်များကို ဖန်တီးပါ၊ ကိုက်ညီသည့် အခြေခံအဆောက်အအုံကို ပံ့ပိုးပါ၊ ထို့နောက် deployment မလုပ်မီ placeholder များကို အစားထိုးပါ။ ပြန်လည်သုံးသပ်စဉ် Azure resource များကို provision လုပ်ထားခြင်းမရှိပါ။

**📚 သင်ယူမှုလမ်းကြောင်း:**
- ← ယခင်သင်ခန်းစာ: [Configuration Management](configuration.md) - ပတ်ဝန်းကျင် variable များနှင့် လျှို့ဝှက်ချက်များကို စီမံခန့်ခွဲခြင်း
- 🎯 **သင်ရောက်ရှိနေသောနေရာ**: အထောက်အထားစိစစ်ခြင်းနှင့် လုံခြုံရေး (Managed Identity၊ Key Vault၊ လုံခြုံသောနည်းလမ်းများ)
- → နောက်သင်ခန်းစာ: [Infrastructure as Code](../chapter-04-infrastructure/README.md) - Resource များကို provision လုပ်ပြီး deploy လုပ်ခြင်း
- 🏠 [သင်တန်းပင်မစာမျက်နှာ](../../README.md)

---

## သင်ယူရမည့်အရာများ

ဤသင်ခန်းစာကို ပြီးဆုံးပါက သင်သည်—
- Azure အထောက်အထားစိစစ်မှုပုံစံများကို နားလည်မည် (key၊ connection string၊ managed identity)
- အကောင်အထည်ဖော်မည် **Managed Identity** စကားဝှက်မလိုဘဲ အထောက်အထားစိစစ်ရန်
- လျှို့ဝှက်ချက်များကို လုံခြုံစွာသိမ်းဆည်းမည် **Azure Key Vault** နှင့် ပေါင်းစည်းခြင်း
- ပြင်ဆင်သတ်မှတ်မည် **အခန်းကဏ္ဍအခြေပြု ဝင်ရောက်ခွင့်ထိန်းချုပ်မှု (RBAC)** AZD deployment များအတွက်
- Container Apps နှင့် Azure ဝန်ဆောင်မှုများတွင် လုံခြုံရေးအကောင်းဆုံးနည်းလမ်းများကို အသုံးချမည်
- key အခြေပြုမှ identity အခြေပြု အထောက်အထားစိစစ်မှုသို့ ပြောင်းရွှေ့မည်

## Managed Identity သည် အဘယ်ကြောင့် အရေးကြီးသနည်း

### ပြဿနာ: သမားရိုးကျ အထောက်အထားစိစစ်မှု

**Managed Identity မသုံးမီ:**
```javascript
// ❌ SECURITY RISK: Hardcoded secrets in code
const connectionString = "Server=mydb.database.windows.net;User=admin;Password=P@ssw0rd123";
const storageKey = "xK7mN9pQ2wR5tY8uI0oP3aS6dF1gH4jK...";
const cosmosKey = "C2x7B9n4M1p8Q5w3E6r0T2y5U8i1O4p7...";
```

**ပြဿနာများ:**
- 🔴 **လျှို့ဝှက်ချက်များ ပေါက်ကြားခြင်း** code၊ config ဖိုင်များ၊ ပတ်ဝန်းကျင် variable များအတွင်း
- 🔴 **အထောက်အထားများကို အလှည့်ကျပြောင်းလဲခြင်း** code ပြောင်းလဲပြီး ပြန်လည် deploy လုပ်ရန် လိုအပ်သည်
- 🔴 **စစ်ဆေးအတည်ပြုရန် ခက်ခဲခြင်း** - ဘယ်သူက ဘာကို ဘယ်အချိန်မှာ ဝင်ရောက်ခဲ့သလဲ။
- 🔴 **ပြန့်ကျဲနေခြင်း** - လျှို့ဝှက်ချက်များသည် စနစ်အများအပြားတွင် ပြန့်ကျဲနေသည်
- 🔴 **စည်းမျဉ်းလိုက်နာမှုဆိုင်ရာ အန္တရာယ်များ** - လုံခြုံရေးစစ်ဆေးမှုများ မအောင်မြင်နိုင်ခြင်း

### ဖြေရှင်းနည်း: Managed Identity

**Managed Identity အသုံးပြုပြီးနောက်:**
```javascript
// ✅ SECURE: No secrets in code
const credential = new DefaultAzureCredential();
const client = new BlobServiceClient(
  "https://mystorageaccount.blob.core.windows.net",
  credential  // Azure automatically handles authentication
);
```

**အကျိုးကျေးဇူးများ:**
- ✅ **code သို့မဟုတ် configuration တွင်** လျှို့ဝှက်ချက်လုံးဝမရှိခြင်း
- ✅ **အလိုအလျောက် အလှည့်ကျပြောင်းလဲခြင်း** - Azure က ကိုင်တွယ်ပေးသည်
- ✅ **အပြည့်အစုံ စစ်ဆေးမှတ်တမ်း** Microsoft Entra ID log များတွင်
- ✅ **ဗဟိုမှ စီမံသော လုံခြုံရေး** - Azure Portal တွင် စီမံခန့်ခွဲပါ
- ✅ **စည်းမျဉ်းလိုက်နာရန် အသင့်ဖြစ်ခြင်း** - လုံခြုံရေးစံနှုန်းများနှင့် ကိုက်ညီသည်

**ဥပမာနှိုင်းယှဉ်ချက်**: သမားရိုးကျ အထောက်အထားစိစစ်မှုသည် တံခါးတစ်ပေါက်စီအတွက် သော့အများအပြား ဆောင်ထားရသကဲ့သို့ ဖြစ်သည်။ Managed Identity သည် သင်မည်သူဖြစ်သည်ကို အခြေခံပြီး ဝင်ရောက်ခွင့် အလိုအလျောက်ပေးသည့် လုံခြုံရေးကတ်တစ်ခုကဲ့သို့ ဖြစ်သည်—ပျောက်နိုင်၊ မိတ္တူကူးနိုင်၊ သို့မဟုတ် အလှည့်ကျပြောင်းရန်လိုသည့် သော့များ မလိုပါ။

---

## ဗိသုကာဒီဇိုင်း အကျဉ်းချုပ်

### Managed Identity ဖြင့် အထောက်အထားစိစစ်မှု စီးဆင်းပုံ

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

### Managed Identity အမျိုးအစားများ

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

| အင်္ဂါရပ် | System-Assigned | User-Assigned |
|---------|----------------|---------------|
| **သက်တမ်းစက်ဝန်း** | resource နှင့် ချိတ်ဆက်ထားသည် | သီးခြားဖြစ်သည် |
| **ဖန်တီးခြင်း** | resource နှင့်အတူ အလိုအလျောက် | ကိုယ်တိုင်ဖန်တီးရသည် |
| **ဖျက်ခြင်း** | resource နှင့်အတူ ဖျက်ပစ်သည် | resource ဖျက်ပြီးနောက်လည်း ဆက်လက်တည်ရှိသည် |
| **မျှဝေသုံးစွဲခြင်း** | resource တစ်ခုတည်းသာ | resource အများအပြား |
| **အသုံးပြုမှုအခြေအနေ** | ရိုးရှင်းသောအခြေအနေများ | resource အများအပြားပါဝင်သည့် ရှုပ်ထွေးသောအခြေအနေများ |
| **Template ရွေးချယ်မှု** | infrastructure တွင် သတ်မှတ်ထားသည် | infrastructure တွင် သတ်မှတ်ထားသည် |

---

## လိုအပ်ချက်များ

### လိုအပ်သော ကိရိယာများ

ယခင်သင်ခန်းစာများမှ အောက်ပါတို့ကို ထည့်သွင်းထားပြီးဖြစ်ရမည်:

```bash
# Verify Azure Developer CLI
azd version
# ✅ Expected: azd version 1.0.0 or higher

# Verify Azure CLI
az --version
# ✅ Expected: azure-cli 2.50.0 or higher
```

### Azure လိုအပ်ချက်များ

- အသုံးပြုနေသော Azure subscription
- အောက်ပါတို့အတွက် ခွင့်ပြုချက်များ:
  - managed identity များ ဖန်တီးရန်
  - RBAC အခန်းကဏ္ဍများ သတ်မှတ်ရန်
  - Key Vault resource များ ဖန်တီးရန်
  - Container Apps ကို deploy လုပ်ရန်

### လိုအပ်သော အသိပညာ

အောက်ပါတို့ကို ပြီးစီးထားရမည်:
- [ထည့်သွင်းမှု လမ်းညွှန်](../chapter-01-foundation/installation.md) - AZD ပြင်ဆင်သတ်မှတ်ခြင်း
- [AZD အခြေခံများ](../chapter-01-foundation/azd-basics.md) - အဓိကသဘောတရားများ
- [Configuration Management](configuration.md) - ပတ်ဝန်းကျင် variable များ

---

## သင်ခန်းစာ ၁: အထောက်အထားစိစစ်မှုပုံစံများကို နားလည်ခြင်း

### ပုံစံ ၁: Connection String များ (အသုံးမပြုတော့သည့် နည်းလမ်း - ရှောင်ကြဉ်ရန်)

**အလုပ်လုပ်ပုံ:**
```bash
# Connection string contains credentials
STORAGE_CONNECTION_STRING="DefaultEndpointsProtocol=https;AccountName=myaccount;AccountKey=xK7mN9pQ2wR5..."
COSMOS_CONNECTION_STRING="AccountEndpoint=https://myaccount.documents.azure.com:443/;AccountKey=C2x7..."
SQL_CONNECTION_STRING="Server=myserver.database.windows.net;User=admin;Password=P@ssw0rd..."
```

**ပြဿနာများ:**
- ❌ ပတ်ဝန်းကျင် variable များတွင် လျှို့ဝှက်ချက်များကို မြင်နိုင်ခြင်း
- ❌ deployment စနစ်များ၏ log များတွင် မှတ်တမ်းတင်ခံရခြင်း
- ❌ အလှည့်ကျပြောင်းရန် ခက်ခဲခြင်း
- ❌ ဝင်ရောက်အသုံးပြုမှု စစ်ဆေးမှတ်တမ်း မရှိခြင်း

**မည်သည့်အခါ အသုံးပြုမည်:** ပစ်မှတ်ဝန်ဆောင်မှုက key အခြေပြု အထောက်အထားစိစစ်မှုကို လိုအပ်သည့်အခါ။ ပံ့ပိုးထားပါက identity ကို ဦးစားပေးပါ။ မဟုတ်ပါက key များကို လုံခြုံစွာသိမ်းဆည်းပြီး production အပါအဝင် အလှည့်ကျပြောင်းလဲပါ။

---

### ပုံစံ ၂: Key Vault ကို ကိုးကားခြင်း (ပိုကောင်းသောနည်းလမ်း)

**အလုပ်လုပ်ပုံ:**
**Bicep အပိုင်းအစများသာ ပါဝင်သည်:** လိုအပ်သော vault field များ၊ Container App identity နှင့် ၎င်း၏ `configuration.secrets` entry တို့ကို ချန်လှပ်ထားသည်။ `secretRef` သည် Container App secret အမည်ကို သတ်မှတ်ပေးသည်၊ ၎င်းသည် **ကိုယ်တိုင်က** Key Vault URI မဟုတ်ပါ။ Key Vault အသုံးပြုရန် အဆိုပါအမည်ရှိ secret ကို အောက်ပါတို့ဖြင့် သတ်မှတ်ရမည် `keyVaultUrl` နှင့် ခွင့်ပြုထားသော `identity`.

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

**အကျိုးကျေးဇူးများ:**
- ✅ လျှို့ဝှက်ချက်များကို Key Vault တွင် လုံခြုံစွာသိမ်းဆည်းထားသည်
- ✅ လျှို့ဝှက်ချက်များကို ဗဟိုမှ စီမံခန့်ခွဲနိုင်သည်
- ✅ code မပြောင်းလဲဘဲ အလှည့်ကျပြောင်းလဲနိုင်သည်

**ကန့်သတ်ချက်များ:**
- ⚠️ key များကို ဆက်လက်အသုံးပြုနေရဆဲဖြစ်သည်/စကားဝှက်များ
- ⚠️ Key Vault ဝင်ရောက်ခွင့်ကို စီမံရန် လိုအပ်သည်

**မည်သည့်အခါ အသုံးပြုမည်:** connection string များမှ managed identity သို့ ကူးပြောင်းရာတွင် ကြားခံအဆင့်အဖြစ်။

---

### ပုံစံ ၃: Managed Identity (အကောင်းဆုံးနည်းလမ်း)

**အလုပ်လုပ်ပုံ:**
**Bicep အပိုင်းအစသာ ပါဝင်သည်:** identity block ကို ပြည့်စုံသော Container App ထဲသို့ ပေါင်းစည်းပြီး အောက်ပါတို့ကို ပံ့ပိုးပါ `storageAccount` နှင့် role definition။ role assignment အတွက်လည်း တည်ငြိမ်သော သတ်မှတ်ချက်တစ်ခု လိုအပ်သည် `name`.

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

**အပလီကေးရှင်းကုဒ်:**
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

**အကျိုးကျေးဇူးများ:**
- ✅ code ထဲတွင် လျှို့ဝှက်ချက် လုံးဝမရှိခြင်း/config
- ✅ အထောက်အထားများကို အလိုအလျောက် အလှည့်ကျပြောင်းလဲခြင်း
- ✅ အပြည့်အစုံ စစ်ဆေးမှတ်တမ်း
- ✅ RBAC အခြေပြု ခွင့်ပြုချက်များ
- ✅ စည်းမျဉ်းလိုက်နာရန် အသင့်ဖြစ်ခြင်း

**မည်သည့်အခါ အသုံးပြုမည်:** Microsoft Entra အထောက်အထားစိစစ်မှုကို ပံ့ပိုးသည့် ဝန်ဆောင်မှုများကို အသုံးပြုသည့် Azure-hosted အပလီကေးရှင်းများအတွက် ဦးစားပေးပါ။

---

### ပုံစံ ၄: Service Principal များ (CI/CD နှင့် အလိုအလျောက်လုပ်ဆောင်မှု)

Azure အတွင်း လည်ပတ်နေသော resource များအတွက် *Managed Identity သည် အကောင်းဆုံးစံနှုန်းဖြစ်သည်*. သို့သော် အောက်ပါကဲ့သို့ **Azure ပြင်ပတွင်** လည်ပတ်နေသောအရာများဖြစ်သည့် CI/CD pipeline ကို build agent ပေါ်တွင် လည်ပတ်ခြင်း၊ သို့မဟုတ် interactive login ကို အသုံးမပြုနိုင်သော သင့် laptop ပေါ်ရှိ script တစ်ခုဆိုလျှင်ကော။ ထိုအခါ **service principal** ကို အသုံးပြုနိုင်သည်။ ၎င်းသည် အလိုအလျောက်လုပ်ဆောင်မှုတစ်ခုက ဝင်ရောက်အသုံးပြုနိုင်သည့် ကိုယ်ပိုင်အထောက်အထားများရှိသော လူမဟုတ်သည့် identity တစ်ခုဖြစ်သည်။

**အလုပ်လုပ်ပုံ:**

resource group တစ်ခုအတွက် ကန့်သတ်ထားသော service principal တစ်ခု ဖန်တီးပါ (အနည်းဆုံးလိုအပ်သည့် ခွင့်ပြုချက်):

```bash
az ad sp create-for-rbac \
  --name "myapp-cicd" \
  --role contributor \
  --scopes "/subscriptions/<sub-id>/resourceGroups/<rg-name>"
```

ဤလုပ်ဆောင်ချက်သည် client ID၊ client secret နှင့် tenant ID တို့ကို ထုတ်ပေးသည်။ azd သည် ၎င်းတို့ဖြင့် အသုံးပြုသူကိုယ်တိုင် ဝင်ရောက်ခြင်းမပြုဘဲ login လုပ်နိုင်သည်:

```bash
azd auth login \
  --client-id "<appId>" \
  --client-secret "<password>" \
  --tenant-id "<tenant>"
```

**Federated credential များကို ဦးစားပေးပါ (OIDC) ကို secret များထက်.** သက်တမ်းရှည် client secret အစား pipeline က သက်တမ်းတို token ကို လဲလှယ်ရယူနိုင်ရန် federated credential ကို ပြင်ဆင်ပါ—ပေါက်ကြားနိုင်၊ အလှည့်ကျပြောင်းရန်လိုသည့် secret မရှိပါ:

```bash
azd auth login \
  --client-id "<appId>" \
  --federated-credential-provider "github" \
  --tenant-id "<tenant>"
```

> `azd pipeline config` ဤအရာကို သင့်အတွက် အလိုအလျောက် ပြင်ဆင်ပေးသည်။ CI/CD လမ်းညွှန်များကို [အခန်း ၈](../chapter-08-production/production-ai-practices.md).

**အကျိုးကျေးဇူးများ:**
- ✅ Azure ပြင်ပတွင် အလုပ်လုပ်သည် (build agent၊ on-premises စနစ်၊ အခြား cloud များ)
- ✅ role တစ်ခုတည်းဖြင့် resource group တစ်ခုအတွက် ကန့်သတ်နိုင်သည်
- ✅ Federated (OIDC) နည်းလမ်းတွင် သိမ်းဆည်းထားသော secret မသုံးရ

**အပေးအယူများ:**
- ⚠️ secret အခြေပြုနည်းလမ်းအတွက် လုံခြုံစွာသိမ်းဆည်းခြင်းနှင့် အလှည့်ကျပြောင်းလဲခြင်းကို ဂရုစိုက်ရသည်
- ⚠️ ပေါက်ကြားသွားသော secret ဖြင့် SP လုပ်နိုင်သမျှကို လုပ်နိုင်သည်—scope များကို တင်းကျပ်စွာ ကန့်သတ်ထားပါ

**မည်သည့်အခါ အသုံးပြုမည်:** CI/managed identity မသုံးနိုင်သော CD pipeline များနှင့် အလိုအလျောက်လုပ်ဆောင်မှုများအတွက်။ အမြဲတမ်း **federated/OIDC** နည်းလမ်းကို client secret ထက် ဦးစားပေးပါ။ workload သည် Azure အတွင်း လည်ပတ်နေသည့်အခါ managed identity ကို ဦးစားပေးပါ။

**အထောက်အထားများကို လုံခြုံစွာသိမ်းဆည်းခြင်း:**
- secret များကို repository ထဲ ဘယ်တော့မှ commit မလုပ်ပါနှင့်—သင့် pipeline ၏ secret store ကို အသုံးပြုပါ (GitHub Actions secrets၊ Azure DevOps variable group များ / Key Vault).
- SP ကို လိုအပ်သည့် အငယ်ဆုံး role နှင့် resource group အတွက်သာ ကန့်သတ်ပါ။
- သက်တမ်းကုန်ဆုံးချိန် သတ်မှတ်ပြီး အလှည့်ကျပြောင်းလဲပါ၊ သို့မဟုတ် OIDC ဖြင့် secret ကို လုံးဝဖယ်ရှားပါ။

---

## သင်ခန်းစာ ၂: AZD ဖြင့် Managed Identity ကို အကောင်အထည်ဖော်ခြင်း

### အဆင့်ဆင့် အကောင်အထည်ဖော်ခြင်း

အောက်ပါအပိုင်းအစများသည် Container App ပရောဂျက်တစ်ခုတွင် managed identity ကို မည်သို့ပေါင်းစည်းရမည်ကို ပြသထားသည်။ ၎င်းတို့သည် **ကူးယူပြီး ချက်ချင်းအသုံးပြုနိုင်သော starter မဟုတ်ပါ**: Storage module၊ managed environment အပြည့်အစုံ/registry infrastructure၊ Dockerfile နှင့် parameter ဖိုင်တို့ကို ဤနေရာတွင် အားလုံးထည့်ပေးထားခြင်းမရှိပါ။ အလုပ်လုပ်နေသော Container Apps template တစ်ခုမှ စတင်ပြီး၊ ၎င်း၏ registry configuration နှင့် service tag များကို ထိန်းသိမ်းလျက် ဤနည်းလမ်းများကို ပေါင်းစည်းပါ။

### ပရောဂျက်ဖွဲ့စည်းပုံ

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

### ၁။ AZD ကို ပြင်ဆင်သတ်မှတ်ပါ (azure.yaml)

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

### ၂။ Infrastructure: Managed Identity ကို ဖွင့်ပါ

**ဖိုင်: `infra/main.bicep`**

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

### ၃။ System-Assigned Identity ပါသော Container App

**ဖိုင်: `infra/app/container-app.bicep`**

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

### ၄။ RBAC Role Assignment Module

**ဖိုင်: `infra/core/role-assignment.bicep`**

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

### ၅။ Managed Identity သုံးသော အပလီကေးရှင်းကုဒ်

**ဖိုင်: `src/app.js`**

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

**ဖိုင်: `src/package.json`**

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

### ၆။ Deploy လုပ်ပြီး စမ်းသပ်ပါ

ဤ command များကို **ပြီးဆုံးပြီးမှသာ** မပြည့်စုံသေးသော infrastructure၊ Dockerfile နှင့် ကိုက်ညီသည့် `main.parameters.json` တို့ကို သင့်ပရောဂျက်တွင် ပြည့်စုံအောင်လုပ်ပါ။ azd ကို `azd auth login`ဖြင့် authenticate လုပ်ပါ၊ နောက်ပိုင်း Azure CLI စစ်ဆေးမှုများအတွက် `az login` ဖြင့် သီးခြား sign in လုပ်ပါ။ ဖော်ပြထားသော endpoint များသည် သရုပ်ပြရန်ဖြစ်ပြီး အများပြည်သူထံ ဖွင့်မီ သင့်လျော်သော ဝင်ရောက်ခွင့်ထိန်းချုပ်မှုများ လိုအပ်သည်။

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

**✅ မျှော်မှန်းရလဒ်:**
```json
{
  "status": "healthy",
  "authentication": "managed-identity"
}
```

**blob upload ကို စမ်းသပ်ပါ:**
```bash
curl -X POST $APP_URL/upload
```

**✅ မျှော်မှန်းရလဒ်:**
```json
{
  "success": true,
  "blobName": "file-1700404800000.txt",
  "message": "File uploaded using managed identity!"
}
```

**container စာရင်းပြခြင်းကို စမ်းသပ်ပါ:**
```bash
curl $APP_URL/containers
```

**✅ မျှော်မှန်းရလဒ်:**
```json
{
  "containers": ["uploads"],
  "count": 1,
  "message": "Containers listed using managed identity!"
}
```

---

## အများသုံး Azure RBAC Role များ

### Managed Identity အတွက် ပါဝင်ပြီးသား Role ID များ

| ဝန်ဆောင်မှု | Role အမည် | Role ID | ခွင့်ပြုချက်များ |
|---------|-----------|---------|-------------|
| **Storage** | Storage Blob Data Reader | `2a2b9908-6ea1-4ae2-8e65-a410df84e7d1` | blob နှင့် container များကို ဖတ်ရန် |
| **Storage** | Storage Blob Data Contributor | `ba92f5b4-2d11-453d-a403-e96b0029c9fe` | blob များကို ဖတ်ရန်၊ ရေးရန်၊ ဖျက်ရန် |
| **Storage** | Storage Queue Data Contributor | `974c5e8b-45b9-4653-ba55-5f855dd0fb88` | queue များကို ဖတ်ရန်၊ ရေးရန်၊ ဖျက်ရန်/message များ |
| **Key Vault** | Key Vault Secrets User | `4633458b-17de-408a-b874-0445c86b69e6` | secret များကို ဖတ်ရန် |
| **Key Vault** | Key Vault Secrets Officer | `b86a8fe4-44ce-4948-aee5-eccb2c155cd7` | secret များကို ဖတ်ရန်၊ ရေးရန်၊ ဖျက်ရန် |
| **Cosmos DB** | Cosmos DB Built-in Data Reader | `00000000-0000-0000-0000-000000000001` | Cosmos DB ဒေတာကို ဖတ်ရန် |
| **Cosmos DB** | Cosmos DB Built-in Data Contributor | `00000000-0000-0000-0000-000000000002` | Cosmos DB ဒေတာကို ဖတ်ရန်၊ ရေးရန် |
| **SQL Database** | SQL DB Contributor | `9b7fa17d-e63e-47b0-bb0a-15c516ac86ec` | database resource များကို စီမံခန့်ခွဲရန်၊ SQL ဒေတာဝင်ရောက်ခွင့် မပေးပါ |
| **Service Bus** | Azure Service Bus Data Owner | `090c5cfd-751d-490a-894a-3ce6f1109419` | message များ ပေးပို့ရန်၊ လက်ခံရန်၊ စီမံရန် |

### Role ID များကို ရှာဖွေနည်း

အထက်တွင်ဖော်ပြထားသော Cosmos DB for NoSQL ID နှစ်ခုသည် **Cosmos ၏ မူရင်း data-plane role definition များဖြစ်ပြီး**, Azure RBAC subscription role ID များ မဟုတ်ပါ။ ၎င်းတို့ကို အောက်ပါတို့ဖြင့် သတ်မှတ်ပါ `az cosmosdb sql role assignment create` (သို့မဟုတ် `Microsoft.DocumentDB/databaseAccounts/sqlRoleAssignments`)မဟုတ်ဘဲ `az role assignment create`။ SQL ဒေတာကို ဝင်ရောက်ရန် Entra database user နှင့် SQL ခွင့်ပြုချက်များ လိုအပ်သည်။

```bash
# List all built-in roles
az role definition list --query "[].{Name:roleName, ID:name}" --output table

# Search for specific role
az role definition list --query "[?contains(roleName, 'Storage Blob')].{Name:roleName, ID:name}" --output table

# Get role details
az role definition list --name "Storage Blob Data Contributor"
```

---

## လက်တွေ့လေ့ကျင့်ခန်းများ

**လေ့ကျင့်ခန်းသုံးခုစလုံးအတွက် ပေါင်းစည်းမှုဆိုင်ရာ လိုအပ်ချက်များ:** သင့်ပရောဂျက်အတွင်း အလုပ်လုပ်နေသော Container App template၊ ကိုက်ညီသည့် Bicep resource များ၊ Azure CLI/azd ဖြင့် sign-in လုပ်ထားခြင်းနှင့် လိုအပ်သော role များ သတ်မှတ်ပေးခွင့်ရှိခြင်းတို့ လိုအပ်သည်။ ၎င်းတို့သည် လမ်းညွှန်ပါရှိသော ပြင်ဆင်အသုံးချမှုများဖြစ်ပြီး သီးခြားအသုံးပြုနိုင်သော local starter များ မဟုတ်ပါ။ နမူနာ resource အမည်များကို သင် deploy လုပ်ထားသော အမည်များဖြင့် အစားထိုးပါ။

### လေ့ကျင့်ခန်း ၁: ရှိပြီးသား App အတွက် Managed Identity ဖွင့်ခြင်း ⭐⭐ (အလယ်အလတ်)

**ရည်မှန်းချက်**: ရှိပြီးသား Container App deployment တွင် managed identity ထည့်သွင်းရန်

**အခြေအနေ**: သင့်တွင် connection string များသုံးနေသော Container App တစ်ခုရှိသည်။ ၎င်းကို managed identity သုံးအောင် ပြောင်းပါ။

**စတင်ရန်အခြေအနေ**: အောက်ပါ configuration ပါသော Container App:

```bicep
// ❌ Current: Using connection string
env: [
  {
    name: 'STORAGE_CONNECTION_STRING'
    secretRef: 'storage-connection'
  }
]
```

**အဆင့်များ**:

1. **Bicep တွင် managed identity ဖွင့်ပါ:**

```bicep
resource containerApp 'Microsoft.App/containerApps@2023-05-01' = {
  name: 'myapp'
  identity: {
    type: 'SystemAssigned'  // Add this
  }
  // ... rest of configuration
}
```

2. **Storage ဝင်ရောက်ခွင့် ပေးပါ:**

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

3. **အပလီကေးရှင်းကုဒ်ကို အပ်ဒိတ်လုပ်ပါ:**

**မတိုင်မီ (connection string):**
```javascript
const { BlobServiceClient } = require('@azure/storage-blob');

const blobServiceClient = BlobServiceClient.fromConnectionString(
  process.env.STORAGE_CONNECTION_STRING
);
```

**ပြီးနောက် (managed identity):**
```javascript
const { DefaultAzureCredential } = require('@azure/identity');
const { BlobServiceClient } = require('@azure/storage-blob');

const credential = new DefaultAzureCredential();
const blobServiceClient = new BlobServiceClient(
  `https://${process.env.STORAGE_ACCOUNT_NAME}.blob.core.windows.net`,
  credential
);
```

4. **ပတ်ဝန်းကျင် variable များကို အပ်ဒိတ်လုပ်ပါ:**

```bicep
env: [
  {
    name: 'STORAGE_ACCOUNT_NAME'
    value: storageAccountName  // Just the name, no secrets!
  }
  // Remove STORAGE_CONNECTION_STRING
]
```

5. **Deploy လုပ်ပြီး စမ်းသပ်ပါ:**

```bash
# Redeploy
azd up

# Test that it still works
APP_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')
curl --fail -X POST "$APP_URL/upload"
```

**✅ အောင်မြင်မှု သတ်မှတ်ချက်များ:**
- ✅ အပလီကေးရှင်းကို အမှားမရှိဘဲ deploy လုပ်နိုင်သည်
- ✅ Storage လုပ်ဆောင်မှုများ အလုပ်လုပ်သည် (upload၊ စာရင်းပြုစုခြင်း၊ download)
- ✅ ပတ်ဝန်းကျင် variable များတွင် connection string မရှိပါ
- ✅ Azure Portal ရှိ "Identity" blade တွင် identity ကို မြင်ရသည်

**အတည်ပြုခြင်း:**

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

**ကြာချိန်**: မိနစ် ၂၀–၃၀

---

### လေ့ကျင့်ခန်း ၂: User-Assigned Identity ဖြင့် ဝန်ဆောင်မှုအများအပြားကို ဝင်ရောက်အသုံးပြုခြင်း ⭐⭐⭐ (အဆင့်မြင့်)

**ရည်မှန်းချက်**: Container App အများအပြားတွင် မျှဝေသုံးစွဲနိုင်သော user-assigned identity တစ်ခု ဖန်တီးရန်

**အခြေအနေ**: သင့်တွင် Storage account တစ်ခုနှင့် Key Vault တစ်ခုကို ဝင်ရောက်အသုံးပြုရန်လိုအပ်သော microservice ၃ ခု ရှိသည်။

**အဆင့်များ**:

1. **user-assigned identity ဖန်တီးပါ:**

**ဖိုင်: `infra/core/identity.bicep`**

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

2. **user-assigned identity အတွက် role များ သတ်မှတ်ပါ:**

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

3. **Container Apps အများအပြားအတွက် identity တစ်ခုတည်း သတ်မှတ်ခြင်း:**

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

4. **အက်ပ်ကုဒ် (ဝန်ဆောင်မှုအားလုံးတွင် ပုံစံတူ အသုံးပြုသည်):**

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

Container App တစ်ခုချင်းစီ၏ runtime ကို သတ်မှတ်ပါ `AZURE_CLIENT_ID` သို့ `userIdentity.outputs.clientId` နှင့် `STORAGE_ACCOUNT_NAME` Bicep ထဲတွင် သင့် storage အမည်သို့ သတ်မှတ်ပါ။ identity ကိုသာ သတ်မှတ်ခြင်း သို့မဟုတ် `azd env set` ကို လုပ်ဆောင်ခြင်းဖြင့် ဤ runtime တန်ဖိုးများကို ပြင်ဆင်ပြီးသား မဖြစ်ပါ။

5. **Deploy လုပ်ပြီး အတည်ပြုပါ:**

```bash
azd up

# Test all services can access storage
# Replace with the actual ingress URLs reported for your three services
curl --fail -X POST "$API_GATEWAY_URL/upload"
curl --fail -X POST "$PRODUCT_SERVICE_URL/upload"
curl --fail -X POST "$ORDER_SERVICE_URL/upload"
```

**✅ အောင်မြင်မှု သတ်မှတ်ချက်များ:**
- ✅ ဝန်ဆောင်မှု ၃ ခုတွင် identity တစ်ခုတည်းကို မျှဝေအသုံးပြုထားသည်
- ✅ ဝန်ဆောင်မှုအားလုံးသည် Storage နှင့် Key Vault ကို အသုံးပြုနိုင်သည်
- ✅ ဝန်ဆောင်မှုတစ်ခုကို ဖျက်လိုက်လျှင်လည်း identity သည် ဆက်လက်ရှိနေသည်
- ✅ ခွင့်ပြုချက်များကို ဗဟိုမှ စီမံနိုင်သည်

**User-Assigned Identity ၏ အကျိုးကျေးဇူးများ:**
- စီမံရမည့် identity တစ်ခုတည်းသာ ရှိသည်
- ဝန်ဆောင်မှုများအကြား ခွင့်ပြုချက်များ တစ်သမတ်တည်းရှိသည်
- ဝန်ဆောင်မှုဖျက်ပြီးနောက်လည်း ဆက်လက်ရှိနေသည်
- ရှုပ်ထွေးသော ဗိသုကာပုံစံများအတွက် ပိုသင့်လျော်သည်

**ကြာချိန်**: မိနစ် ၃၀-၄၀

---

### လေ့ကျင့်ခန်း ၃ - Key Vault လျှို့ဝှက်ချက် အလှည့်ကျပြောင်းလဲခြင်းကို အကောင်အထည်ဖော်ပါ ⭐⭐⭐ (အဆင့်မြင့်)

**ရည်မှန်းချက်**: ပြင်ပကုမ္ပဏီ API ကီးများကို Key Vault တွင် သိမ်းဆည်းပြီး managed identity ကို အသုံးပြုကာ ရယူရန်

**အခြေအနေ**: သင့်အက်ပ်သည် ပြင်ပ API တစ်ခုကို ခေါ်ဆိုရန် လိုအပ်သည် (OpenAI၊ Stripe၊ SendGrid) ထို API သည် API ကီးများ လိုအပ်သည်။

**အဆင့်များ**:

1. **RBAC အသုံးပြု၍ Key Vault ဖန်တီးပါ:**

**ဖိုင် - `infra/core/keyvault.bicep`**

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

2. **Key Vault တွင် လျှို့ဝှက်ချက်များ သိမ်းဆည်းပါ:**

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

3. **လျှို့ဝှက်ချက်များ ရယူရန် အက်ပ်ကုဒ်:**

**ဖိုင် - `src/config.js`**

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

4. **အက်ပ်တွင် လျှို့ဝှက်ချက်များကို အသုံးပြုပါ:**

**ဖိုင် - `src/app.js`**

ဤ **အစားထိုးထည့်သွင်းမည့် အက်ပ်ကုဒ်အပိုင်း** လိုအပ်သည် `npm install openai`၊ တကယ့် ပြင်ပကုမ္ပဏီကီး၊ အသုံးပြုနိုင်သော မော်ဒယ်တစ်ခုနှင့် သင့်အလုပ်လုပ်နေသော ပရောဂျက်မှ အခြေခံအဆောက်အအုံတို့ လိုအပ်သည်။ ၎င်းသည် Azure OpenAI deployment ကို မဟုတ်ဘဲ OpenAI ကို တိုက်ရိုက်ခေါ်ဆိုသည်။ အောက်ပါ နမူနာကီးများဖြင့် တောင်းဆိုမှုကို ခွင့်ပြုမပေးနိုင်ပါ။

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

5. **Deploy လုပ်ပြီး စမ်းသပ်ပါ:**

```bash
azd up

# Test that API keys work
curl -X POST https://myapp.azurecontainerapps.io/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"Hello AI"}'
```

**✅ အောင်မြင်မှု သတ်မှတ်ချက်များ:**
- ✅ ကုဒ် သို့မဟုတ် environment variable များတွင် API ကီးများ မရှိပါ
- ✅ အက်ပ်သည် Key Vault မှ ကီးများကို ရယူသည်
- ✅ ပြင်ပကုမ္ပဏီ API များ မှန်ကန်စွာ အလုပ်လုပ်သည်
- ✅ ကုဒ်ပြောင်းလဲစရာမလိုဘဲ ကီးများကို အလှည့်ကျပြောင်းနိုင်သည်

**လျှို့ဝှက်ချက်တစ်ခုကို အလှည့်ကျပြောင်းပါ:**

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

**ကြာချိန်**: မိနစ် ၂၅-၃၅

---

## အသိပညာ စစ်ဆေးရန်

### ၁။ စစ်မှန်ကြောင်းအတည်ပြုမှုပုံစံများ ✓

သင်နားလည်ထားမှုကို စမ်းသပ်ပါ -

- [ ] **မေးခွန်း ၁**: အဓိက စစ်မှန်ကြောင်းအတည်ပြုမှုပုံစံ သုံးမျိုးက ဘာတွေလဲ။ 
  - **အဖြေ**: Connection string များ (ခေတ်ဟောင်း)၊ Key Vault ရည်ညွှန်းချက်များ (အသွင်ကူးပြောင်းမှု)၊ Managed Identity (အကောင်းဆုံး)

- [ ] **မေးခွန်း ၂**: Managed identity က connection string များထက် ဘာကြောင့် ပိုကောင်းသလဲ။
  - **အဖြေ**: ကုဒ်ထဲတွင် လျှို့ဝှက်ချက်မရှိခြင်း၊ အလိုအလျောက် အလှည့်ကျပြောင်းလဲခြင်း၊ စာရင်းစစ်မှတ်တမ်း အပြည့်အစုံနှင့် RBAC ခွင့်ပြုချက်များ

- [ ] **မေးခွန်း ၃**: System-assigned အစား user-assigned identity ကို ဘယ်အချိန်တွင် အသုံးပြုမလဲ။
  - **အဖြေ**: အရင်းအမြစ်များစွာတွင် identity ကို မျှဝေသုံးစွဲသည့်အခါ သို့မဟုတ် identity ၏ သက်တမ်းစက်ဝန်းသည် အရင်းအမြစ်၏ သက်တမ်းစက်ဝန်းနှင့် သီးခြားဖြစ်သည့်အခါ

**လက်တွေ့စစ်ဆေးခြင်း:**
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

### ၂။ RBAC နှင့် ခွင့်ပြုချက်များ ✓

သင်နားလည်ထားမှုကို စမ်းသပ်ပါ -

- [ ] **မေးခွန်း ၁**: "Storage Blob Data Contributor" ၏ role ID က ဘာလဲ။
  - **အဖြေ**: `ba92f5b4-2d11-453d-a403-e96b0029c9fe`

- [ ] **မေးခွန်း ၂**: "Key Vault Secrets User" က ဘယ်လိုခွင့်ပြုချက်တွေ ပေးသလဲ။
  - **အဖြေ**: လျှို့ဝှက်ချက်များကို ဖတ်ရန်သာ အသုံးပြုခွင့် (ဖန်တီးခြင်း၊ အပ်ဒိတ်လုပ်ခြင်း သို့မဟုတ် ဖျက်ခြင်း မပြုနိုင်)

- [ ] **မေးခွန်း ၃**: Container App တစ်ခုကို Azure SQL သို့ ဝင်ရောက်အသုံးပြုခွင့် ဘယ်လိုပေးမလဲ။
  - **အဖြေ**: Microsoft Entra authentication ကို ပြင်ဆင်ပါ၊ identity ကို database user အဖြစ် ဖန်တီးပါ၊ လိုအပ်သော SQL ခွင့်ပြုချက်များကို ပေးပါ။ "SQL DB Contributor" သည် Azure အရင်းအမြစ်များကိုသာ စီမံခန့်ခွဲပြီး query များကို လုပ်ဆောင်ခွင့် မပေးပါ။

**လက်တွေ့စစ်ဆေးခြင်း:**
```bash
# Find specific role
az role definition list --name "Storage Blob Data Contributor"

# Check what roles are assigned to your identity
PRINCIPAL_ID=$(az containerapp show --name myapp --resource-group rg-myapp --query "identity.principalId" -o tsv)
az role assignment list --assignee $PRINCIPAL_ID --output table
```

---

### ၃။ Key Vault ပေါင်းစည်းအသုံးပြုမှု ✓

သင်နားလည်ထားမှုကို စမ်းသပ်ပါ -

- [ ] **မေးခွန်း ၁**: Access policy များအစား Key Vault အတွက် RBAC ကို ဘယ်လိုဖွင့်မလဲ။
  - **အဖြေ**: Bicep တွင် `enableRbacAuthorization: true` ကို သတ်မှတ်ပါ

- [ ] **မေးခွန်း ၂**: Managed identity authentication ကို ကိုင်တွယ်သည့် Azure SDK library က ဘာလဲ။
  - **အဖြေ**: `@azure/identity` ကို အသုံးပြု၍ `DefaultAzureCredential` class

- [ ] **မေးခွန်း ၃**: Key Vault လျှို့ဝှက်ချက်များကို cache ထဲတွင် ဘယ်လောက်ကြာ သိမ်းထားသလဲ။
  - **အဖြေ**: အက်ပ်အပေါ် မူတည်သည်။ ကိုယ်ပိုင် caching နည်းဗျူဟာကို အကောင်အထည်ဖော်ပါ။

**လက်တွေ့စစ်ဆေးခြင်း:**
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

## လုံခြုံရေး အကောင်းဆုံး လုပ်ထုံးလုပ်နည်းများ

### ✅ လုပ်ဆောင်ရန် -

1. **Production တွင် managed identity ကို အမြဲအသုံးပြုပါ**
   ```bicep
   identity: {
     type: 'SystemAssigned'
   }
   ```

2. **အနည်းဆုံးလိုအပ်သော အခွင့်အာဏာရှိသည့် RBAC role များကို အသုံးပြုပါ**
   - ဖြစ်နိုင်သည့်အခါ "Reader" role များကို အသုံးပြုပါ
   - မလိုအပ်ပါက "Owner" သို့မဟုတ် "Contributor" ကို မသုံးပါနှင့်

3. **ပြင်ပကုမ္ပဏီကီးများကို Key Vault တွင် သိမ်းဆည်းပါ**
   ```javascript
   const apiKey = await secretClient.getSecret('ThirdPartyApiKey');
   ```

4. **စာရင်းစစ်မှတ်တမ်းတင်ခြင်းကို ဖွင့်ပါ** (အရင်းအမြစ်၏ အစိတ်အပိုင်းတစ်ခုသာ ဖြစ်သည်။ သင့် vault နှင့် workspace ကြေညာချက်များနှင့် ပေါင်းစည်းပါ)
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

5. **dev အတွက် မတူညီသော identity များကို အသုံးပြုပါ/staging/prod**
   ```bash
   azd env new dev
   azd env new staging
   azd env new prod
   ```

6. **လျှို့ဝှက်ချက်များကို ပုံမှန် အလှည့်ကျပြောင်းပါ**
   - Key Vault လျှို့ဝှက်ချက်များအတွက် သက်တမ်းကုန်ဆုံးရက် သတ်မှတ်ပါ
   - Azure Functions ဖြင့် အလှည့်ကျပြောင်းခြင်းကို အလိုအလျောက်လုပ်ပါ

### ❌ မလုပ်ရန် -

1. **လျှို့ဝှက်ချက်များကို ကုဒ်ထဲတွင် တိုက်ရိုက်မထည့်ပါနှင့်**
   ```javascript
   // ❌ BAD
   const apiKey = "sk-proj-xxxxxxxxxxxxx";
   ```

2. **Production တွင် connection string များကို မသုံးပါနှင့်**
   ```javascript
   // ❌ BAD
   BlobServiceClient.fromConnectionString(process.env.STORAGE_CONNECTION_STRING)
   ```

3. **အလွန်အကျွံ ခွင့်ပြုချက်များ မပေးပါနှင့်**
   ```bicep
   // ❌ BAD - too much access
   roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '8e3af657-a8ff-443c-a75c-2fe8c4bcb635')
   
   // ✅ GOOD - least privilege
   roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '2a2b9908-6ea1-4ae2-8e65-a410df84e7d1')
   ```

4. **လျှို့ဝှက်ချက်များကို မှတ်တမ်းမတင်ပါနှင့်**
   ```javascript
   // ❌ BAD
   console.log('API Key:', apiKey);
   
   // ✅ GOOD
   console.log('API Key retrieved successfully');
   ```

5. **Production identity များကို ပတ်ဝန်းကျင်အမျိုးမျိုးတွင် မျှဝေမသုံးပါနှင့်**
   ```bicep
   // ❌ BAD - same identity for dev and prod
   // ✅ GOOD - separate identities per environment
   ```

---

## ပြဿနာဖြေရှင်းခြင်း လမ်းညွှန်

### ပြဿနာ - Azure Storage ကို အသုံးပြုရာတွင် "Unauthorized" ဖြစ်ခြင်း

**လက္ခဏာများ:**
```
Error: Unauthorized (403)
AuthorizationPermissionMismatch: This request is not authorized to perform this operation
```

**စစ်ဆေးသတ်မှတ်ချက်:**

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

**ဖြေရှင်းနည်းများ:**

1. **မှန်ကန်သော RBAC role ကို ပေးပါ:**
```bash
STORAGE_ID=$(az storage account show --name mystorageaccount --resource-group rg-myapp --query "id" -o tsv)
az role assignment create \
  --assignee $PRINCIPAL_ID \
  --role "Storage Blob Data Contributor" \
  --scope $STORAGE_ID
```

2. **အကျိုးသက်ရောက်လာရန် စောင့်ပါ (၅-၁၀ မိနစ် ကြာနိုင်သည်):**
```bash
# Check role assignment status
az role assignment list --assignee $PRINCIPAL_ID --scope $STORAGE_ID
```

3. **အက်ပ်ကုဒ်တွင် မှန်ကန်သော credential ကို အသုံးပြုထားကြောင်း အတည်ပြုပါ:**
```javascript
// Make sure you're using DefaultAzureCredential
const credential = new DefaultAzureCredential();
```

---

### ပြဿနာ - Key Vault ကို ဝင်ရောက်အသုံးပြုခွင့် ငြင်းပယ်ခံရခြင်း

**လက္ခဏာများ:**
```
Error: Forbidden (403)
The user, group or application does not have secrets get permission
```

**စစ်ဆေးသတ်မှတ်ချက်:**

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

**ဖြေရှင်းနည်းများ:**

1. **Key Vault တွင် RBAC ကို ဖွင့်ပါ:**
```bash
az keyvault update \
  --name $KV_NAME \
  --enable-rbac-authorization true
```

2. **Key Vault Secrets User role ကို ပေးပါ:**
```bash
KV_ID=$(az keyvault show --name $KV_NAME --query "id" -o tsv)
az role assignment create \
  --assignee $PRINCIPAL_ID \
  --role "Key Vault Secrets User" \
  --scope $KV_ID
```

---

### ပြဿနာ - DefaultAzureCredential သည် စက်တွင်းတွင် အလုပ်မလုပ်ခြင်း

**လက္ခဏာများ:**
```
Error: DefaultAzureCredential failed to retrieve a token
CredentialUnavailableError: No credential available
```

**စစ်ဆေးသတ်မှတ်ချက်:**

```bash
# Check if you're logged in
az account show

# Check Azure CLI authentication
az ad signed-in-user show
```

**ဖြေရှင်းနည်းများ:**

1. **Azure CLI သို့ ဝင်ရောက်ပါ:**
```bash
az login
```

2. **Azure subscription ကို သတ်မှတ်ပါ:**
```bash
az account set --subscription "Your Subscription Name"
```

3. **စက်တွင်းဖွံ့ဖြိုးရေးအတွက် environment variable များကို အသုံးပြုပါ:**
```bash
export AZURE_TENANT_ID="your-tenant-id"
export AZURE_CLIENT_ID="your-client-id"
export AZURE_CLIENT_SECRET="your-client-secret"
```

4. **သို့မဟုတ် စက်တွင်းတွင် အခြား credential ကို အသုံးပြုပါ:**
```javascript
const { DefaultAzureCredential, AzureCliCredential } = require('@azure/identity');

// Use AzureCliCredential for local dev
const credential = process.env.NODE_ENV === 'production' 
  ? new DefaultAzureCredential()
  : new AzureCliCredential();
```

---

### ပြဿနာ - Role assignment အကျိုးသက်ရောက်ရန် အချိန်ကြာလွန်းခြင်း

**လက္ခဏာများ:**
- Role ကို အောင်မြင်စွာ သတ်မှတ်ပြီးဖြစ်သည်
- 403 အမှားများ ဆက်လက်ဖြစ်ပေါ်နေသည်
- ဝင်ရောက်အသုံးပြုမှု ပြတ်တောင်းပြတ်တောင်း ဖြစ်နေသည် (တစ်ခါတစ်ရံ အလုပ်လုပ်ပြီး တစ်ခါတစ်ရံ မလုပ်ပါ)

**ရှင်းလင်းချက်:**
Azure RBAC ပြောင်းလဲမှုများသည် ကမ္ဘာတစ်ဝန်း အကျိုးသက်ရောက်ရန် ၅-၁၀ မိနစ် ကြာနိုင်သည်။

**ဖြေရှင်းနည်း:**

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

## ကုန်ကျစရိတ်ဆိုင်ရာ ထည့်သွင်းစဉ်းစားချက်များ

### Managed Identity ကုန်ကျစရိတ်များ

| အရင်းအမြစ် | ကုန်ကျစရိတ် |
|----------|------|
| **Managed Identity** | 🆓 **အခမဲ့** - ကောက်ခံမှုမရှိပါ |
| **RBAC Role သတ်မှတ်ချက်များ** | 🆓 **အခမဲ့** - ကောက်ခံမှုမရှိပါ |
| **Microsoft Entra ID Token တောင်းဆိုမှုများ** | 🆓 **အခမဲ့** - ပါဝင်ပြီးဖြစ်သည် |
| **Key Vault လုပ်ဆောင်ချက်များ** | $လုပ်ဆောင်ချက် ၁၀,၀၀၀ လျှင် ၀.၀၃ ဒေါ်လာ |
| **Key Vault လျှို့ဝှက်ချက် သိုလှောင်မှု** | လက်ရှိစျေးနှုန်းကို စစ်ဆေးပါ။ လျှို့ဝှက်ချက်တစ်ခုစီအတွက် လစဉ်သိုလှောင်ခ ရှိသည်ဟု မယူဆပါနှင့်။ |

**Managed identity သည် အောက်ပါနည်းများဖြင့် ငွေကုန်သက်သာစေသည်:**
- ✅ ဝန်ဆောင်မှုအချင်းချင်း စစ်မှန်ကြောင်းအတည်ပြုရာတွင် Key Vault လုပ်ဆောင်ချက်များကို ဖယ်ရှားပေးခြင်း
- ✅ လုံခြုံရေးဖြစ်ရပ်များကို လျှော့ချခြင်း (credential များ ပေါက်ကြားမှု မရှိခြင်း)
- ✅ လုပ်ငန်းဆောင်ရွက်မှုဆိုင်ရာ ဝန်ထုပ်ဝန်ပိုးကို လျှော့ချခြင်း (ကိုယ်တိုင် အလှည့်ကျပြောင်းရန် မလိုခြင်း)

အက်ပ်တောင်းဆိုမှုအရေအတွက်သည် Key Vault လုပ်ဆောင်မှုအရေအတွက်နှင့် မတူပါ။ လျှို့ဝှက်ချက်ဖတ်ရှုမှုကုန်ကျစရိတ်ကို caching နှင့် rotation ပုံစံများက ဆုံးဖြတ်သည်။ Identity သည် compute/နှင့် storage ကောက်ခံမှုများကို မဖယ်ရှားပေးပါ။ လစဉ်သက်သာငွေကို တောင်းဆိုမှုအရေအတွက်တစ်ခုတည်းမှ ခန့်မှန်းမည့်အစား သင့်ဒေသအတွက် [Key Vault စျေးနှုန်း](https://azure.microsoft.com/pricing/details/key-vault/) နှင့် Azure Pricing Calculator ကို စစ်ဆေးပါ။

---

## ပိုမိုလေ့လာရန်

### တရားဝင် စာရွက်စာတမ်းများ
- [Azure Managed Identity](https://learn.microsoft.com/entra/identity/managed-identities-azure-resources/overview)
- [Azure RBAC](https://learn.microsoft.com/azure/role-based-access-control/overview)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/overview)
- [DefaultAzureCredential](https://learn.microsoft.com/dotnet/api/azure.identity.defaultazurecredential)

### SDK စာရွက်စာတမ်းများ
- [@azure/identity (Node.js)](https://www.npmjs.com/package/@azure/identity)
- [Azure.Identity (C#)](https://www.nuget.org/packages/Azure.Identity/)
- [azure-identity (Python)](https://pypi.org/project/azure-identity/)

### ဤသင်တန်းတွင် ဆက်လက်လေ့လာရန်
- ← ယခင် - [ဖွဲ့စည်းပုံ စီမံခန့်ခွဲမှု](configuration.md)
- → နောက်တစ်ခု - [ကုဒ်ဖြင့် အခြေခံအဆောက်အအုံ စီမံခန့်ခွဲခြင်း](../chapter-04-infrastructure/README.md)
- 🏠 [သင်တန်း ပင်မစာမျက်နှာ](../../README.md)

### ဆက်စပ် နမူနာများ
- [Microsoft Foundry Models Chat နမူနာ](../../../../examples/azure-openai-chat) - Microsoft Foundry Models အတွက် managed identity ကို အသုံးပြုသည်
- [Microservices နမူနာ](../../../../examples/microservices) - ဝန်ဆောင်မှုများစွာအတွက် စစ်မှန်ကြောင်းအတည်ပြုမှုပုံစံများ

---

## အနှစ်ချုပ်

**သင်လေ့လာခဲ့သည်များ:**
- ✅ စစ်မှန်ကြောင်းအတည်ပြုမှုပုံစံ သုံးမျိုး (connection string များ၊ Key Vault၊ managed identity)
- ✅ AZD တွင် managed identity ကို ဖွင့်ပြီး ပြင်ဆင်သတ်မှတ်နည်း
- ✅ Azure ဝန်ဆောင်မှုများအတွက် RBAC role သတ်မှတ်ချက်များ
- ✅ ပြင်ပကုမ္ပဏီ လျှို့ဝှက်ချက်များအတွက် Key Vault ပေါင်းစည်းအသုံးပြုမှု
- ✅ User-assigned နှင့် system-assigned identity များ
- ✅ လုံခြုံရေး အကောင်းဆုံး လုပ်ထုံးလုပ်နည်းများနှင့် ပြဿနာဖြေရှင်းခြင်း

**အဓိက မှတ်သားစရာများ:**
1. **Production တွင် managed identity ကို အမြဲအသုံးပြုပါ** - လျှို့ဝှက်ချက် လုံးဝမရှိခြင်း၊ အလိုအလျောက် အလှည့်ကျပြောင်းလဲခြင်း
2. **အနည်းဆုံးလိုအပ်သော အခွင့်အာဏာရှိသည့် RBAC role များကို အသုံးပြုပါ** - လိုအပ်သည့် ခွင့်ပြုချက်များကိုသာ ပေးပါ
3. **ပြင်ပကုမ္ပဏီကီးများကို Key Vault တွင် သိမ်းဆည်းပါ** - လျှို့ဝှက်ချက်စီမံခန့်ခွဲမှုကို ဗဟိုမှ ဆောင်ရွက်ခြင်း
4. **ပတ်ဝန်းကျင်တစ်ခုစီအတွက် သီးခြား identity များထားပါ** - dev၊ staging၊ prod တို့ကို သီးခြားခွဲထားခြင်း
5. **စာရင်းစစ်မှတ်တမ်းတင်ခြင်းကို ဖွင့်ပါ** - မည်သူက ဘာကို ဝင်ရောက်ကြည့်ရှုခဲ့ကြောင်း ခြေရာခံခြင်း

**နောက်တစ်ဆင့်များ:**
1. အထက်ပါ လက်တွေ့လေ့ကျင့်ခန်းများကို ပြီးစီးအောင်လုပ်ပါ
2. ရှိပြီးသားအက်ပ်ကို connection string များမှ managed identity သို့ ပြောင်းရွှေ့ပါ
3. အစပြုသူများအတွက် deployment လုပ်ဆောင်ပုံကို ပြန်လည်ကြည့်ရှုပါ - [ပထမဆုံး ပရောဂျက်](../chapter-01-foundation/first-project.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->