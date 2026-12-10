# Microsoft Foundry ကို AZD နှင့် ပေါင်းစပ်ခြင်း

**အခန်းများသို့ လမ်းညွှန်:**
- **📚 သင်တန်း ပင်မစာမျက်နှာ**: [AZD စတင်လေ့လာသူများအတွက်](../../README.md)
- **📖 လက်ရှိအခန်း**: အခန်း ၂ - AI ကို ဦးစားပေးသော ဖွံ့ဖြိုးတည်ဆောက်မှု
- **⬅ယခင်အခန်း**: [အခန်း ၁: သင့်ပထမဆုံး ပရောဂျက်](../chapter-01-foundation/first-project.md)
- **➡နောက်တစ်ခု**: [AI အေးဂျင့်များ](agents.md)
- **🚀 နောက်အခန်း**: [အခန်း ၃: ဖွဲ့စည်းပုံသတ်မှတ်ခြင်း](../chapter-03-configuration/configuration.md)

## ခြုံငုံသုံးသပ်ချက်

ဤလမ်းညွှန်တွင် Azure Developer CLI နှင့် Microsoft Foundry ဝန်ဆောင်မှုများကို ပေါင်းစပ်အသုံးပြုပုံကို ပြသထားသည် (AZD) ကို အသုံးပြု၍ AI အက်ပ်လီကေးရှင်းများကို ပိုမိုလွယ်ကူစွာ ဖြန့်ကျက်နိုင်သည်။ Microsoft Foundry သည် AI အက်ပ်လီကေးရှင်းများ တည်ဆောက်ခြင်း၊ ဖြန့်ကျက်ခြင်းနှင့် စီမံခန့်ခွဲခြင်းတို့အတွက် ပြည့်စုံသော ပလက်ဖောင်းကို ပံ့ပိုးပေးပြီး AZD သည် အခြေခံအဆောက်အအုံနှင့် ဖြန့်ကျက်မှုလုပ်ငန်းစဉ်ကို ရိုးရှင်းစေသည်။

## Microsoft Foundry ဆိုတာဘာလဲ။

Microsoft Foundry သည် AI ဖွံ့ဖြိုးတည်ဆောက်မှုအတွက် Microsoft ၏ စုစည်းထားသော ပလက်ဖောင်းဖြစ်ပြီး အောက်ပါတို့ ပါဝင်သည်-

- **မော်ဒယ်ကတ်တလောက်**: ခေတ်မီဆုံး AI မော်ဒယ်များကို အသုံးပြုနိုင်ခြင်း
- **Prompt Flow**: AI လုပ်ငန်းစဉ်များအတွက် အမြင်ဖြင့် ဒီဇိုင်းဆွဲနိုင်သော ကိရိယာ
- **Microsoft Foundry ပေါ်တယ်**: AI အက်ပ်လီကေးရှင်းများအတွက် ပေါင်းစပ်ဖွံ့ဖြိုးတည်ဆောက်မှုပတ်ဝန်းကျင်
- **ဖြန့်ကျက်မှု ရွေးချယ်စရာများ**: လက်ခံဆောင်ရွက်ခြင်းနှင့် အရွယ်အစားချဲ့ထွင်ခြင်း ရွေးချယ်စရာများစွာ
- **ဘေးကင်းရေးနှင့် လုံခြုံရေး**: တာဝန်ယူမှုရှိသော AI အင်္ဂါရပ်များ ပါဝင်ပြီးသား

## AZD + Microsoft Foundry: အတူတကွ ပိုကောင်းခြင်း

| အင်္ဂါရပ် | Microsoft Foundry | AZD ပေါင်းစပ်အသုံးပြုမှု၏ အကျိုးကျေးဇူး |
|---------|-----------------|------------------------|
| **မော်ဒယ်ဖြန့်ကျက်ခြင်း** | ပေါ်တယ်မှ ကိုယ်တိုင်ဖြန့်ကျက်ခြင်း | အလိုအလျောက်လုပ်ဆောင်နိုင်ပြီး ထပ်ခါတလဲလဲ ပြုလုပ်နိုင်သော ဖြန့်ကျက်မှုများ |
| **အခြေခံအဆောက်အအုံ** | ပရောဂျက်နှင့် ရင်းမြစ်ဖွဲ့စည်းပုံ သတ်မှတ်ခြင်း | စတင်သည့်နေရာ `azure.yaml`; လိုအပ်ပါက Bicep သို့မဟုတ် Terraform ကို ထုတ်ယူပြင်ဆင်နိုင်သည် |
| **ပတ်ဝန်းကျင် စီမံခန့်ခွဲမှု** | ပတ်ဝန်းကျင်တစ်ခုတည်းကိုသာ အဓိကထားခြင်း | ပတ်ဝန်းကျင်များစွာ (ဖွံ့ဖြိုးတည်ဆောက်မှု/စမ်းသပ်အသုံးပြုမှု/ထုတ်လုပ်မှု) |
| **စဉ်ဆက်မပြတ် ပေါင်းစည်းမှု/စဉ်ဆက်မပြတ် ဖြန့်ချိမှု ပေါင်းစပ်ခြင်း** | ဖြန့်ကျက်မှုနှင့် အကဲဖြတ်မှု ဝန်ဆောင်မှုများ | GitHub Actions သို့မဟုတ် Azure DevOps တွင် ဖွဲ့စည်းပုံကို ပြန်လည်အသုံးပြုခြင်း |
| **ကုန်ကျစရိတ် စီမံခန့်ခွဲမှု** | အခြေခံစောင့်ကြည့်ခြင်း | ပတ်ဝန်းကျင်အလိုက် ကုန်ကျစရိတ်ကို အကောင်းဆုံးဖြစ်အောင် ပြုလုပ်ခြင်း |

## လိုအပ်ချက်များ

- သင့်လျော်သော ခွင့်ပြုချက်များရှိသည့် Azure စာရင်းသွင်းမှု
- GA Foundry လုပ်ငန်းစဉ်အတွက် Azure Developer CLI 1.37.0 သို့မဟုတ် နောက်ပိုင်း
- Microsoft Foundry Models ဝန်ဆောင်မှုများကို အသုံးပြုခွင့်
- Microsoft Foundry နှင့် ပတ်သက်သော အခြေခံရင်းနှီးကျွမ်းဝင်မှု

> **Foundry GA အပ်ဒိတ် (2026-11-09):** ဤ `microsoft.foundry` တိုးချဲ့မှုအစုသည် 1.0 ဗားရှင်းသို့ ရောက်ရှိခဲ့ပြီး အထွေထွေရရှိနိုင်မှုကို [၂၀၂၆ ခုနှစ် နိုဝင်ဘာ ၅ ရက်](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)တွင် ကြေညာခဲ့သည်။ အောက်ပါလမ်းညွှန်ချက်သည် ထိုကြေညာချက်နှင့် ချိတ်ဆက်ထားသော Microsoft Learn အမြန်စတင်လမ်းညွှန်ကို အခြေခံထားသည်။ ဤသည်မှာ စာရွက်စာတမ်းကို ပြန်လည်သုံးသပ်ခြင်းဖြစ်ပြီး တိုက်ရိုက်ဖြန့်ကျက်မှုကို စမ်းသပ်အတည်ပြုခြင်း မဟုတ်ပါ။ ရွေးချယ်နိုင်သော အစမ်းကြည့်ရှုမှုအင်္ဂါရပ်များနှင့် သီးခြားထုတ်ဝေထားသော တိုးချဲ့မှုများသည် ၎င်းတို့၏ ကိုယ်ပိုင်ထုတ်ဝေမှုအခြေအနေအတိုင်း ရှိနေသည်။

**သင်ယူပြီးနောက် ရရှိမည့်အရာများ:** GA အစုကို ထည့်သွင်းခြင်း၊ အေးဂျင့်တစ်ခု၏ `azure.yaml`ကို ပြန်လည်သုံးသပ်ခြင်း၊ စက်တွင်းနှင့် ဖြန့်ကျက်ထားသော တုံ့ပြန်ချက်များကို နှိုင်းယှဉ်ခြင်း၊ အကဲဖြတ်မှု၊ CI/CD နှင့် ရှင်းလင်းဖယ်ရှားခြင်းဆိုင်ရာ ကန့်သတ်ချက်များကို ရှင်းပြခြင်း။ အေးဂျင့်ဖြန့်ကျက်မှုကို အဆင့်ဆင့် လေ့လာရန် [လက်ခံဆောင်ရွက်ထားသော အေးဂျင့် လမ်းညွှန်](#hosted-agent-walkthrough-ga)သို့ သွားပါ။ အောက်ပါရင်းမြစ်အပိုင်းများတွင် အခြားပေါင်းစပ်အသုံးပြုမှုပုံစံများကို ဖော်ပြထားသည်။

## အဓိက ပေါင်းစပ်အသုံးပြုမှုပုံစံများ

**ဥပမာများ၏ အကျုံးဝင်မှု:** အောက်ပါ Bicep သည် နမူနာပြရန် ရည်ရွယ်သော ရင်းမြစ်အပိုင်းများသာဖြစ်ပြီး အပြည့်အဝဖြန့်ကျက်နိုင်သည့် နမူနာပုံစံ မဟုတ်ပါ။ အပြည့်အစုံပါဝင်သော နမူနာပုံစံတွင် အမည်များ၊ `location`ရည်ညွှန်းထားသော ရင်းမြစ်များ၊ အထောက်အထားများ၊ ရလဒ်များနှင့် အက်ပ်လီကေးရှင်းလက်ခံဆောင်ရွက်မှုတို့ကို သတ်မှတ်ရမည်။ လက်တွေ့လုပ်ဆောင်နိုင်သော အစပြုနမူနာအတွက် ချိတ်ဆက်ထားသော နမူနာကို အသုံးပြုပါ။ Bash ဥပမာများတွင် Azure CLI အထောက်အထားစိစစ်မှုကို သီးခြားလုပ်ဆောင်ရန် လိုအပ်ပြီး `azd auth login`.

### ပုံစံ ၁: Microsoft Foundry Models ပေါင်းစပ်အသုံးပြုခြင်း

**အသုံးပြုမှု အခြေအနေ**: Microsoft Foundry ရှိ Azure OpenAI မော်ဒယ်များဖြင့် စကားပြောအက်ပ်လီကေးရှင်းများကို ဖြန့်ကျက်ခြင်း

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

**အခြေခံအဆောက်အအုံ (main.bicep):**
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

ခေါ်ယူသည့်ဘက်တွင် ချိတ်ဆက်ထားသော စီမံခန့်ခွဲထားသည့် အထောက်အထားနှင့် `Cognitive Services OpenAI User` အကောင့်အဆင့်တွင် လိုအပ်သည်။ သော့များကို ပိတ်ထားခြင်းသည် ဝင်ရောက်ခွင့်ကို မပေးပါ။ ဖြန့်ကျက်ခြင်းမပြုမီ ဒေသ/မော်ဒယ်/SKU ရရှိနိုင်မှုနှင့် ခွဲတမ်းကို စစ်ဆေးပါ။

### ပုံစံ ၂: AI Search + RAG ပေါင်းစပ်အသုံးပြုခြင်း

**အသုံးပြုမှု အခြေအနေ**: ရှာဖွေမှုဖြင့် တိုးမြှင့်ထုတ်ပေးသော (RAG) အက်ပ်လီကေးရှင်းများကို ဖြန့်ကျက်ခြင်း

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

ဤပေါင်းစပ်အသုံးပြုမှုအတွက် `Microsoft.Search/searchServices/dataConnections` ARM ရင်းမြစ် မရှိပါ။ ပံ့ပိုးထားသော Search ဒေတာပလိန်း API များမှတစ်ဆင့် Search အညွှန်း၊ ဒေတာရင်းမြစ်၊ အညွှန်းပြုလုပ်သူ/ကျွမ်းကျင်မှုအစု သို့မဟုတ် vectorizer ကို ပြင်ဆင်ပါ။ Search က embedding မော်ဒယ်ကို ခေါ်ဆိုပါက ၎င်း၏ စီမံခန့်ခွဲထားသည့် အထောက်အထားကို ဖွင့်ပါ၊ သက်ဆိုင်ရာ မော်ဒယ်အခန်းကဏ္ဍကို ခွင့်ပြုပြီး embedding ကျွမ်းကျင်မှုကို ပြင်ဆင်ပါ/vectorizer။ ကြည့်ရှုရန် [ပေါင်းစပ်ထားသော vectorization](https://learn.microsoft.com/azure/search/vector-search-integrated-vectorization).

### ပုံစံ ၃: Document Intelligence ပေါင်းစပ်အသုံးပြုခြင်း

**အသုံးပြုမှု အခြေအနေ**: စာရွက်စာတမ်းများကို စီမံဆောင်ရွက်ခြင်းနှင့် ခွဲခြမ်းစိတ်ဖြာခြင်း လုပ်ငန်းစဉ်များ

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

## 🔧 ဖွဲ့စည်းပုံသတ်မှတ်မှုပုံစံများ

### ပတ်ဝန်းကျင် ကိန်းရှင်များကို သတ်မှတ်ခြင်း

မှတ်တမ်းတင်ထားသော AZD ဆက်တင်များဖြစ်သည့် `AZURE_LOCATION`မှအပ၊ ဤအရာများသည် **စိတ်ကြိုက်နမူနာပုံစံ ထည့်သွင်းတန်ဖိုးအမည်များ**. ဖြစ်သည်။ နမူနာပုံစံ/က ၎င်းတို့ကို ပါရာမီတာနှင့် လက်ခံဆောင်ရွက်သည့်ပတ်ဝန်းကျင် ချိတ်ဆက်မှုများမှတစ်ဆင့် အသုံးမပြုပါက ၎င်းတို့သည် အကျိုးသက်ရောက်မှုမရှိပါ။ `azure-search-openai-demo`အတွက်၊ ၎င်း၏ အမှန်တကယ်အမည်များဖြစ်သည့် `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY` နှင့် `AZURE_SEARCH_SERVICE_SKU` တို့ကို အသုံးပြုပါ။ မော်ဒယ်စွမ်းရည်သည် အကောင့် SKU မဟုတ်ပါ။

**ထုတ်လုပ်မှုပတ်ဝန်းကျင် ဖွဲ့စည်းပုံ:**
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

**ဖွံ့ဖြိုးတည်ဆောက်မှုပတ်ဝန်းကျင် ဖွဲ့စည်းပုံ:**
```bash
# Cost-optimized settings for development
azd env set AZURE_OPENAI_CAPACITY 10
azd env set AZURE_SEARCH_SKU "basic"
azd env set AZURE_DOCUMENT_INTELLIGENCE_SKU "F0"  # Free tier
```

### Key Vault ဖြင့် လုံခြုံစွာ ဖွဲ့စည်းသတ်မှတ်ခြင်း

စက်တွင်းသော့ အထောက်အထားစိစစ်မှုကို ပိတ်ထားပြီး Entra ID ကို ဦးစားပေးအသုံးပြုပါ။ အောက်ပါနည်းလမ်းသည် **ယခင်က အသုံးပြုခဲ့သော သော့အထောက်အထားစိစစ်မှု အစားထိုးနည်း** သာဖြစ်ပြီး သော့အထောက်အထားစိစစ်မှု ဖွင့်ထားသော အကောင့်၊ လက်ခံဆောင်ရွက်သည့်နေရာတွင် ချိတ်ဆက်ထားသော အက်ပ်လီကေးရှင်းအထောက်အထားနှင့် အလုပ်လုပ်သော Key Vault ဝင်ရောက်ခွင့်တို့ လိုအပ်သည်/ကွန်ရက်ချိတ်ဆက်မှု။ သော့ရယူခြင်းကို `disableLocalAuth: true` နှင့် တွဲသုံးပြီး သော့အခြေပြု ခေါ်ဆိုမှုများ အလုပ်လုပ်မည်ဟု မမျှော်လင့်ပါနှင့်။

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

## ဖြန့်ကျက်မှု လုပ်ငန်းစဉ်များ

### Foundry အတွက် AZD တိုးချဲ့မှုများ

GA လုပ်ငန်းစဉ်အတွက် အဓိကတိုးချဲ့မှုများကို တစ်ခုချင်းစီ ထည့်သွင်းမည့်အစား `microsoft.foundry` အစုကို ထည့်သွင်းပါ-

```bash
# Check the core CLI, then sign in and install the GA bundle
azd version
azd auth login
azd ext install microsoft.foundry

# Verify installation and update the bundle when needed
azd ext list --installed
azd ext upgrade microsoft.foundry
```

ဤအစုတွင် agents၊ connections၊ inspector၊ projects၊ routines၊ skills နှင့် toolboxes တို့ကို ထည့်သွင်းပေးသည်။ ၎င်းတွင် `microsoft.foundry` အမိန့်အုပ်စု မပါဝင်ပါ။ လိုအပ်သည့်အခါ evaluations၊ datasets၊ fine-tuning နှင့် custom models တို့ကို သီးခြားထည့်သွင်းပါ။ ကြည့်ရှုရန် [တိုးချဲ့မှု ထုပ်ပိုးမှု အကိုးအကား](https://learn.microsoft.com/azure/foundry/agents/how-to/install-cli-foundry-extensions).

### လက်ခံဆောင်ရွက်ထားသော အေးဂျင့် လမ်းညွှန် (GA)

တစ်ခု **လက်ခံဆောင်ရွက်ထားသော အေးဂျင့်** သည် သင့်အေးဂျင့်ကုဒ်ကို Foundry စီမံခန့်ခွဲသည့် တွက်ချက်မှုပတ်ဝန်းကျင်တွင် လုပ်ဆောင်စေသည်။ ဤလေ့ကျင့်ခန်းတွင် အထက်စီးကြောင်းရှိ အခြေခံ Python Agent Framework Responses API နမူနာကို အသုံးပြုထားပြီး အခြားသင်ခန်းစာများရှိ ဂန္ထဝင် Agent Service SDK အပိုင်းများကို မသုံးပါ။

#### ၁။ ပြင်ဆင်ပြီး စတင်သတ်မှတ်ခြင်း

ဤသင်တန်း၏ checkout လမ်းကြောင်းအပြင်ဘက်ရှိ ဗလာလမ်းညွှန်တစ်ခုကို အသုံးပြုပါ။ Python 3.13 သို့မဟုတ် နောက်ပိုင်းနှင့် လက်ရှိ [uv ဗားရှင်း](https://docs.astral.sh/uv/getting-started/installation/)ကို ထည့်သွင်းပါ။ သီးခြားထည့်သွင်းထားသော uv ကို `uv self update`ဖြင့် အသုံးပြုနိုင်သည်။ စစ်ဆေးရန် [လက်ခံဆောင်ရွက်ထားသော အေးဂျင့် ခွင့်ပြုချက်များ](https://learn.microsoft.com/azure/foundry/agents/concepts/hosted-agent-permissions)သင့်စာရင်းသွင်းမှုနှင့် ဒေသရှိ မော်ဒယ်ရရှိနိုင်မှု၊ ခွဲတမ်းတို့ကို ရင်းမြစ်များ မစတင်မီ စစ်ဆေးပါ။ Azure ရင်းမြစ်များနှင့် စက်တွင်းမော်ဒယ်ခေါ်ဆိုမှုများအတွက် ကျသင့်ငွေရှိသည်။

အထက်ပါ `azd auth login` နှင့် အစုထည့်သွင်းမှုကို အပြီးသတ်ပါ။ စက်တွင်းနမူနာကုဒ်တွင် `DefaultAzureCredential`ကို အသုံးပြုသည်။ Azure CLI အထောက်အထားများကို အသုံးပြုပါက `az login` ဖြင့် AZD နှင့် တူညီသော အကောင့်၊ tenant ကို အသုံးပြုပြီး အကောင့်ဝင်ပါ။ AZD ဖြင့် အကောင့်ဝင်ခြင်းသည် Azure CLI ဖြင့် အကောင့်ဝင်ခြင်း မဟုတ်ပါ။

Bash သို့မဟုတ် PowerShell တွင် ဤတစ်ကြောင်းတည်းသော အမိန့်ကို လုပ်ဆောင်ပါ-

```text
azd ai agent init --template https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml --deploy-mode code --src .
```

Foundry ပရောဂျက်အသစ် သို့မဟုတ် ရှိပြီးသားတစ်ခုကို ရွေးပြီး ရည်ရွယ်ထားသော စာရင်းသွင်းမှုနှင့် ဒေသကို ရွေးပါ။ မော်ဒယ်ဖြန့်ကျက်မှုကို ပြန်သုံးရန် `--model-deployment <existing-deployment-name>` စတင်သတ်မှတ်သည့် အမိန့်တွင် ထည့်ပါ **၎င်းကို မလုပ်ဆောင်မီ**, ရှိပြီးသားပရောဂျက်ကို ရွေးပါ။ ကျန်အမိန့်များအတွက် ထုတ်ပေးထားသော `azure.yaml` ပါဝင်သည့် လမ်းညွှန်တွင် နေပါ။

#### ၂။ ဖြန့်ကျက်မှု သတ်မှတ်ချက်ကို ပြန်လည်သုံးသပ်ခြင်း

ကို ဖွင့်ပြီး `azure.yaml` အတွင်းရှိ ဤဆက်တင်များကို ရှာပါ [အထက်စီးကြောင်း နမူနာ](https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml):

| ဆက်တင် | စစ်ဆေးရန်အချက် |
|---------|---------------|
| `host: azure.ai.project` နှင့် `deployments` | ရည်ရွယ်ထားသော Foundry ပရောဂျက်နှင့် မော်ဒယ်အမည်၊ ဗားရှင်း၊ ဖြန့်ကျက်မှု SKU နှင့် စွမ်းရည် |
| `host: azure.ai.agent` နှင့် `project` | လက်ခံဆောင်ရွက်ထားသော အေးဂျင့်နှင့် ၎င်း၏ရင်းမြစ်ကုဒ်ပါဝင်သည့် လမ်းညွှန် |
| `codeConfiguration` | Python runtime နှင့် ဝင်ရောက်လုပ်ဆောင်မည့် အမှတ်။ ပြန်လည်သုံးသပ်ထားသော နမူနာတွင် `python_3_13` နှင့် `main.py` |
| `uses` | Foundry ပရောဂျက်ဝန်ဆောင်မှုအပေါ် မှီခိုမှု |
| `container.resources` | ကုဒ်ကို အဝေးမှ တည်ဆောက်သော်လည်း CPU နှင့် မမ်မိုရီ ခွဲဝေမှု |
| `env` | မော်ဒယ်ဖြန့်ကျက်မှု ချိတ်ဆက်မှုနှင့် `PYTHONNOUSERSITE: "1"` အသုံးပြုသူဆိုက် ပက်ကေ့ဂျ်များ တင်ခြင်းကို ပိတ်ရန် |
| `infra.provider` | `microsoft.foundry`, လိုအပ်သော အခြေခံအဆောက်အအုံကို ဖန်တီးပေးသည် |

ပြန်လည်သုံးသပ်ထားသော `azure.yaml` နှင့် အေးဂျင့်ကုဒ်ကို အတူတကွ commit လုပ်ပါ။ စတင်ရန် ကိုယ်တိုင်ရေးသားထားသော အခြေခံအဆောက်အအုံ မလိုအပ်ပါ။ ပြင်ဆင်နိုင်သော provisioning ဖိုင်များ လိုအပ်ပါက [အခြေခံအဆောက်အအုံ ထုတ်ယူခြင်း](https://learn.microsoft.com/azure/foundry/agents/concepts/cli-infrastructure) ကို လိုက်နာ၍ Bicep သို့မဟုတ် Terraform ကို အသုံးပြုပြီး ဆက်လက် `azd provision`အသုံးပြုပါ။ အထောက်အထားများ သို့မဟုတ် `.azure/` ပတ်ဝန်းကျင်အခြေအနေကို commit မလုပ်ပါနှင့်။

#### ၃။ ရင်းမြစ်များ စတင်ဖန်တီးပြီး စက်တွင်းတွင် စမ်းသပ်ခြင်း

```bash
azd provision
azd ai agent run
```

ရင်းမြစ်များ စတင်ဖန်တီးသည့်အခါ ပျောက်နေသော မော်ဒယ်ဖြန့်ကျက်မှုများကို ဖန်တီးနိုင်သည် **ပရောဂျက်တစ်ခုကို ပြန်လည်အသုံးပြုနေသည့်အခါ၌ပင်**. မော်ဒယ်ညွှန်ကြားချက်များကို ပြန်လည်သုံးသပ်ပြီး Global Standard သို့မဟုတ် Data Zone Standard ကဲ့သို့ ရရှိနိုင်သော အွန်လိုင်းဖြန့်ကျက်မှုအမျိုးအစားကို ရွေးချယ်ပါ။ ခွဲတမ်းနှင့် ဒေသအလိုက် ပံ့ပိုးမှု ကွဲပြားနိုင်သည်။

စက်တွင်းလုပ်ဆောင်မှုသည် မှီခိုမှုများကို ပြင်ဆင်ပြီး **Agent Inspector**, ကို ဖွင့်ပေးမည်ဖြစ်ကာ ၎င်းတွင် တောင်းဆိုမှုများ၊ တုံ့ပြန်မှုများနှင့် ကိရိယာ//မော်ဒယ် လုပ်ဆောင်ချက်များကို စစ်ဆေးနိုင်သည်။ ၎င်းကို ဆက်လက်ဖွင့်ထားပြီး တူညီသော ပရောဂျက်လမ်းညွှန်ရှိ ဒုတိယ terminal တစ်ခုကို ဖွင့်ပါ-

```bash
azd ai agent invoke --local "Explain one benefit of keeping agent deployment settings with application code."
```

**စစ်ဆေးရန်အချက်:** သက်ဆိုင်ရာ တုံ့ပြန်မှုတစ်ခု ရရှိပြီး ၎င်းနှင့်ဆက်စပ်သော စက်တွင်းလုပ်ဆောင်ချက်ကို စစ်ဆေးနိုင်ကြောင်း အတည်ပြုပါ။ စက်တွင်းလုပ်ဆောင်မှုသည် သင့် Azure မော်ဒယ်ဖြန့်ကျက်မှုကို ခေါ်ဆိုနေဆဲဖြစ်ပြီး အော့ဖ်လိုင်း သို့မဟုတ် အခမဲ့ စမ်းသပ်မှု မဟုတ်ပါ။ အတုဖန်တီးထားသော ညွှန်ကြားချက်များကို အသုံးပြုပြီး Inspector ရလဒ်တွင် လျှို့ဝှက်ချက်များ သို့မဟုတ် အထိခိုက်မခံသော အချက်အလက်များကို မဖော်ပြပါနှင့်။

#### ၄။ ဖြန့်ကျက်ပြီး နှိုင်းယှဉ်ခြင်း

ပြီးသည့်အခါ Ctrl+C ဖြင့် စက်တွင်းလုပ်ဆောင်မှုကို ရပ်ပါ။ အဝေးမှ ခေါ်ဆိုခြင်းမပြုမီ ပရောဂျက်၏ [Application Insights ချိတ်ဆက်မှုနှင့် trace ဖတ်ရှုခွင့်](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources#connect-application-insights-for-agent-tracing).

```bash
azd deploy
azd ai agent invoke "Explain one benefit of keeping agent deployment settings with application code."
```

ကုဒ်ဖြန့်ကျက်မှုမုဒ်တွင် AZD သည် ရင်းမြစ်ကုဒ်ကို အဝေးရှိ Foundry build သို့ တင်ပို့ပေးသည်။ ဤနည်းလမ်းအတွက် စက်တွင်း container တည်ဆောက်ရန် မလိုအပ်ပါ။ ဖြန့်ကျက်မှုရလဒ်တွင် playground နှင့် endpoint လင့်ခ်များ ပါဝင်သည်။ ဖြန့်ကျက်ထားသော အေးဂျင့်ထံမှ တုံ့ပြန်မှုရရှိကြောင်းနှင့် ၎င်း၏ cloud trace ကို အတည်ပြုပါ။ စက်တွင်း Inspector ဖြစ်ရပ်များသာရှိခြင်းက cloud tracing အလုပ်လုပ်ကြောင်း သက်သေမပြပါ။

နောက်ဆက်တွဲပြောင်းလဲမှုများအတွက် ပံ့ပိုးထားသော hosted-agent ဖွဲ့စည်းပုံကို `azd deploy --preview`ဖြင့် ပြန်လည်သုံးသပ်ပါ။ မှတ်တမ်းများကို `azd ai agent monitor --follow`ဖြင့် တိုက်ရိုက်ကြည့်ရှုပါ၊ သို့မဟုတ် စတင်သတ်မှတ်မှုနှင့် ဝင်ရောက်ခွင့်ဆိုင်ရာ ပြဿနာများကို `azd ai agent doctor`ဖြင့် စစ်ဆေးပါ။ ဖြန့်ကျက်မှု အကြိုကြည့်ရှုခြင်းသည် အခြေခံအဆောက်အအုံ သို့မဟုတ် လုံခြုံရေးကို အပြည့်အဝ ပြန်လည်သုံးသပ်ခြင်း မဟုတ်ပါ။

#### ၅။ ထပ်ခါတလဲလဲ လုပ်ဆောင်နိုင်သော အရည်အသွေးစစ်ဆေးမှု ထည့်ခြင်း

သီးခြားထုတ်ဝေထားသော evaluations တိုးချဲ့မှုကို ထည့်သွင်းပြီးနောက် စမ်းသပ်မှုအတွက် မူကြမ်းအရင်းအမြစ်များကို ဖန်တီးပါ-

```bash
azd ext install azure.ai.evaluations
azd ai eval generate
```

အေးဂျင့်က မည်သို့လုပ်ဆောင်ရမည်ကို ဖော်ပြပြီး **Dataset နှင့် evaluator**, ကို ရွေးကာ **ဖွင့်ပါ**. အကဲဖြတ်မှုကို မသတ်မှတ်မီ ပံ့ပိုးမထားသော မေးခွန်းတစ်ခုပါဝင်သည့် ဖန်တီးထားသော စမ်းသပ်မှုများနှင့် အမှတ်ပေးစည်းမျဉ်းကို ပြန်လည်သုံးသပ်ပြီး တည်းဖြတ်ပါ-

```bash
azd ai eval init --name quality
```

ပြန်လည်သုံးသပ်ထားသော dataset နှင့် စည်းမျဉ်းကို ရွေးပြီး အကဲဖြတ်သူ မော်ဒယ်ဖြန့်ကျက်မှုကို အတည်ပြုပါ။ `evals/azure.eval.yaml` နှင့် ၎င်း၏ evaluation-service ကို ရည်ညွှန်းထားသည့် `azure.yaml`ကို စစ်ဆေးပြီးနောက် အရင်းအမြစ်များကို မှတ်ပုံတင်ကာ လုပ်ဆောင်ပါ-

```bash
azd up
azd ai eval run start --eval quality
```

ရမှတ်များနှင့် မအောင်မြင်သော သို့မဟုတ် အမှားဖြစ်ခဲ့သော စမ်းသပ်မှုများကို စစ်ဆေးပါ။ အကဲဖြတ်မှုပြီးဆုံးသွားခြင်းသည် အရည်အသွေးစစ်ဆေးမှု အောင်မြင်သည်ဟု အလိုအလျောက် မဆိုလိုပါ။ ဖန်တီးခြင်းနှင့် အမှတ်ပေးခြင်းအတွက်လည်း မော်ဒယ်အသုံးပြုခ ကျသင့်သည်။ အဖွဲ့ဝင်များ ပြောင်းလဲမှုများကို နှိုင်းယှဉ်နိုင်ရန် လျှို့ဝှက်မဟုတ်သော ဖွဲ့စည်းပုံ၊ datasets နှင့် စည်းမျဉ်းများကို commit လုပ်ပါ။ `azd ai agent optimize` သည် တွဲဖက်အသုံးပြုနိုင်သော အကဲဖြတ်မှုကို အခြေခံအဖြစ် ပြန်သုံးနိုင်သော်လည်း တစ်ခုကို အတိအလင်း မဖြန့်ကျက်မီ ရွေးချယ်စရာများကို ပြန်လည်သုံးသပ်ပါ။ ကြည့်ရှုရန် [အရည်အသွေးစစ်ဆေးမှုနှင့် ပြောင်းရွှေ့ခြင်း](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) ကို အသုံးပြုပြီး CI အတွက် ယခင်ပရောဂျက်များကို ပြန်လည်သုံးသပ်ပါ။

#### ၆။ လုပ်ငန်းစဉ်ကို CI/CD တွင် ပြန်လည်အသုံးပြုခြင်း

အောင်မြင်ပြီးနောက် `azd up`ကို လုပ်ဆောင်ပြီး `azd pipeline config` ကို ပြန်လည်သုံးသပ်ကာ ထုတ်ပေးထားသော GitHub Actions သို့မဟုတ် Azure DevOps လုပ်ငန်းစဉ်ကို စစ်ဆေးပါ။ `microsoft.foundry` ကို runner တွင် ထည့်သွင်းပါ၊ အကဲဖြတ်မှုများ လုပ်ဆောင်ပါက `azure.ai.evaluations` ကိုလည်း ထည့်သွင်းပါ။ ထုတ်ပေးထားသော checkout၊ အကောင့်ဝင်မှုနှင့် ပတ်ဝန်းကျင်ဆက်တင်များကို မဖယ်ရှားပါနှင့်။ တိုးချဲ့မှုကို ထည့်သွင်းရုံဖြင့် pipeline သည် အထောက်အထားစိစစ်ပြီးသား မဖြစ်ပါ။

အဆင့်တစ်ခုစီအတွက် သီးခြား AZD ပတ်ဝန်းကျင်ကို အသုံးပြုပါ၊ pipeline အထောက်အထားအား လိုအပ်သော ရင်းမြစ်နှင့် Foundry ခွင့်ပြုချက်များ ပေးပါ၊ အထောက်အထားများကို pipeline secrets တွင် ထားပါ သို့မဟုတ် federated identity ကို အသုံးပြုပါ။ အကဲဖြတ်မှုအရင်းအမြစ်များကို commit လုပ်ပြီး အထောက်အထားသည် ရည်ညွှန်းထားသော datasets များ/နှင့် evaluators များကို အသုံးပြုနိုင်ကြောင်း အတည်ပြုပါ။ ကြည့်ရှုရန် [သင်တန်း pipeline ဥပမာ](../chapter-08-production/production-ai-practices.md#cicd-pipeline-configuration) နှင့် [Foundry CI/CD လမ်းညွှန်](https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli).

#### ၇။ ရည်ရွယ်ချက်ရှိရှိ ရှင်းလင်းဖယ်ရှားခြင်း

ဤသည် **ဤပတ်ဝန်းကျင်က ဖန်တီးထားသော ပရောဂျက်အသစ်**, ဖြစ်ပါက အတည်ပြုမီ `azd down` တွင် ဖော်ပြထားသော ရင်းမြစ်များကို ပြန်လည်သုံးသပ်ပါ။ ၎င်းသည် resource group နှင့် ၎င်းအတွင်းရှိ အရာအားလုံးကို ဖျက်ပစ်သည်။

ဤသည် **ပြန်လည်အသုံးပြုထားသော ပရောဂျက်**, `azd down` ဖြစ်ပါက၊ ၎င်းသည် ပရောဂျက်၊ လက်ခံဆောင်ရွက်ထားသော အေးဂျင့်နှင့် အခြားရင်းမြစ်များကို မဖျက်ဘဲ ချန်ထားမည်။ မလိုအပ်တော့သော သင်ပိုင်ရင်းမြစ်များကိုသာ [အမြန်စတင်လမ်းညွှန်၏ ရှင်းလင်းဖယ်ရှားမှုညွှန်ကြားချက်](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources)အတိုင်း ဖယ်ရှားပါ။ လေ့ကျင့်ခန်းတစ်ခုကို ရှင်းလင်းရန် မျှဝေအသုံးပြုနေသော resource group ကို မဖျက်ပါနှင့်။

**ပြီးဆုံးကြောင်း စစ်ဆေးခြင်း:** စက်တွင်းနှင့် cloud လုပ်ဆောင်မှုကို ထိန်းချုပ်သည့် ဆက်တင်များကို ရှင်းပြပါ၊ စက်တွင်းနှင့် ဖြန့်ကျက်ထားသော တုံ့ပြန်မှုများကို ပြသပါ၊ အကဲဖြတ်မှုရလဒ်ကို ပြန်လည်သုံးသပ်ပါ၊ ရှင်းလင်းဖယ်ရှားပြီးနောက် မည်သည့်ရင်းမြစ်များ ကျန်ရှိနေမည်ကို ဖော်ပြပါ။

### ရွေးချယ်နိုင်သည်- Microsoft Foundry Skill ဖြင့် စတင်တည်ဆောက်ခြင်း

သင့် coding agent host အတွက် [Microsoft Foundry Skill](https://learn.microsoft.com/azure/foundry/how-to/develop/use-microsoft-foundry-skill) ကို ထည့်သွင်းပြီး သီးခြားဗလာဖိုလ်ဒါတစ်ခုကို ဖွင့်ပါ။ code deployment mode ဖြင့် အခြေခံ Python Agent Framework Responses API နမူနာကို စတင်တည်ဆောက်ရန်၊ ထုတ်ပေးထားသော `azure.yaml`ကို ရှင်းပြရန်နှင့် စာရင်းသွင်းမှု၊ ဒေသ၊ ပရောဂျက်နှင့် မော်ဒယ်ဖြန့်ကျက်မှုကို အကြံပြုရန် တောင်းဆိုပါ။ **Azure ရင်းမြစ်များ မဖန်တီးမီ အတည်ပြုချက် တောင်းရန်**, စက်တွင်းစမ်းသပ်မှုတစ်ခုကို တောင်းဆိုပြီး ဖြန့်ကျက်ခြင်းမတိုင်မီ ရပ်ပါ။ ၎င်း၏ရလဒ်ကို ပြန်လည်သုံးသပ်ပြီး အဆင်သင့်ဖြစ်မှသာ အထက်ပါဖြန့်ကျက်မှုအဆင့်များကို ဆက်လုပ်ပါ။

ရှိပြီးသား ပရောဂျက်များအတွက်၊ `--template`/`-t` ကန့်ကွက်ထားသော `--manifest`/`-m` စာလုံးပေါင်းပုံစံကို အစားထိုးသည်။ အလံကို ပြောင်းလဲခြင်းသည် ယခင် manifest များ သို့မဟုတ် အတွင်းထည့်သွင်းထားသော agent configuration များကို ပြောင်းရွှေ့ပေးမည်မဟုတ်ပါ။ ကြည့်ပါ — [AI CLI ကိုးကားလမ်းညွှန်](../chapter-08-production/production-ai-practices.md#initializing-agent-projects-with-azd-ai-agent-init).

### တစ်ခုတည်းသော အမိန့်ဖြင့် Deployment လုပ်ခြင်း

```bash
# Deploy everything with one command
azd up

# Or deploy incrementally
azd provision  # Infrastructure only
azd deploy     # Application only

# For long-running AI app deployments in azd 1.23.11+
azd deploy --timeout 1800
```

### ပတ်ဝန်းကျင်အလိုက် Deployment များ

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

## စောင့်ကြည့်ခြင်းနှင့် ကြည့်ရှုလေ့လာနိုင်မှု

### Application Insights ပေါင်းစည်းခြင်း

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

ဤလုပ်ဆောင်ချက်သည် telemetry instrumentation မဟုတ်ဘဲ Insights resource တစ်ခုကို စီစဉ်ပေးသည်။ သင့်အက်ပ်က အပြင်သို့ထွက်သော model-call span များကို ထုတ်ပေးသည်နှင့် Application Insights Logs တွင် ဤဥပမာ query ကို လုပ်ဆောင်ပါ (စစ်ထုတ်မှုကို သင့်အမှန်တကယ် span အမည်များနှင့် ကိုက်ညီအောင် ပြင်ဆင်ပါ):

```kusto
dependencies
| where target contains "openai"
| summarize RequestCount = count(), AvgDuration = avg(duration),
    SuccessRate = countif(success == true) * 100.0 / count()
  by bin(timestamp, 5m)
```

### ကုန်ကျစရိတ် စောင့်ကြည့်ခြင်း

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

အမှန်တကယ် လက်ခံသူကို သုံးပြီး billing scope ခွင့်ပြုချက်များကို စစ်ဆေးပါ။ budget သည် သတိပေးချက်များ ပို့ပေးခြင်းသာဖြစ်ပြီး အသုံးစရိတ်ကို ကန့်သတ်ပေးသည့်အရာ မဟုတ်ပါ။

## 🔐 လုံခြုံရေး အကောင်းဆုံးကျင့်ထုံးများ

### Managed Identity ပြင်ဆင်သတ်မှတ်ခြင်း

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

### ကွန်ရက်လုံခြုံရေး

ဤ endpoint အတွက် private DNS zone တစ်ခုလည်း လိုအပ်သည်/group၊ VNet ချိတ်ဆက်မှုများ၊ အက်ပ်၏ VNet ချိတ်ဆက်နိုင်မှုနှင့် တိကျစွာ သတ်မှတ်ထားသော public-access မူဝါဒတို့လည်း လိုအပ်သည်။ private endpoint တစ်ခုတည်း ဖန်တီးခြင်းဖြင့် public access ကို ပိတ်မည်မဟုတ်ပါ။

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

## စွမ်းဆောင်ရည် မြှင့်တင်ခြင်း

### Caching နည်းလမ်းများ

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

Azure Cache for Redis Basic/Standard/Premium သည် [ရပ်ဆိုင်းမည့် အစီအစဉ်တွင် ပါဝင်နေသည်](https://learn.microsoft.com/azure/azure-cache-for-redis/retirement-faq)ဖြစ်သည်။ deployment အသစ်များအတွက် Azure Managed Redis ကို သုံးပြီး ၎င်း၏ လက်ရှိ template/authentication လမ်းညွှန်ချက်ကို လိုက်နာပါ။ သိမ်းဆည်းထားသော AI တုံ့ပြန်ချက်များကို authorization၊ model/ညွှန်ကြားချက်များနှင့် ဒေတာဗားရှင်းအလိုက် ခွဲခြားပြီး သက်တမ်းကုန်ချိန် သတ်မှတ်ပါ။ query စာသားတစ်ခုတည်းကို အသုံးပြုပြီး သီးသန့်တုံ့ပြန်ချက်များကို မျှဝေခြင်း မပြုပါနှင့်။

### အလိုအလျောက် Scale ချဲ့ထွင်မှု ပြင်ဆင်ခြင်း

**တစ်စိတ်တစ်ပိုင်း resource:** ဤ scale/ဆက်တင်များကို managed environment၊ container image နှင့် resource ကန့်သတ်ချက်များပါဝင်သော Container App အပြည့်အစုံထဲသို့ ပေါင်းစည်းပါ။ replica အရေအတွက် ပိုများခြင်းသည် model quota ကို တိုးမြှင့်မပေးပါ။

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

## အဖြစ်များသော ပြဿနာများကို ဖြေရှင်းခြင်း

### ပြဿနာ ၁ - OpenAI Quota ကျော်လွန်ခြင်း

**လက္ခဏာများ:**
- Quota အမှားများကြောင့် Deployment မအောင်မြင်ခြင်း
- အက်ပ်မှတ်တမ်းများတွင် 429 အမှားများ တွေ့ရခြင်း

**ဖြေရှင်းနည်းများ:**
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

အထက်ပါ capacity variable သည် ၎င်းကို အသုံးပြုရန် ချိတ်ဆက်ထားသော custom template အတွက်သာ အကျုံးဝင်သည်။ RAG နမူနာအတွက် `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY`ကို အသုံးပြုပါ။ ရှိပြီးသား resource များကို နေရာတင်ပြောင်းရွှေ့ရန် `AZURE_LOCATION` ကို မပြောင်းပါနှင့်။ ဒေသအသစ်အတွက် သီးခြား environment တစ်ခု ဖန်တီးပြီး ပြောင်းရွှေ့မှုကို စီစဉ်ပါ/ရှင်းလင်းခြင်း။

### ပြဿနာ ၂ - Authentication မအောင်မြင်ခြင်း

**လက္ခဏာများ:**
- 401/AI ဝန်ဆောင်မှုများကို ခေါ်ဆိုသည့်အခါ 403 အမှားများ တွေ့ရခြင်း
- "ဝင်ရောက်ခွင့် ငြင်းပယ်ခံရသည်" ဟူသော စာတိုများ

**ဖြေရှင်းနည်းများ:**
```bash
# Verify role assignments
az role assignment list --scope /subscriptions/YOUR_SUB/resourceGroups/YOUR_RG

# Check managed identity configuration
az containerapp identity show --name YOUR_APP --resource-group YOUR_RG

# Validate Key Vault access
az keyvault secret show --vault-name YOUR_KV --name openai-api-key --query id -o tsv
```

### ပြဿနာ ၃ - Model Deployment ပြဿနာများ

**လက္ခဏာများ:**
- Deployment တွင် Model များ မရရှိခြင်း
- သတ်မှတ်ထားသော model ဗားရှင်းများ အလုပ်မလုပ်ခြင်း

**ဖြေရှင်းနည်းများ:**
```bash
# List available models by region
az cognitiveservices model list --location eastus

# Update model version in bicep template
# Check model capacity requirements
```

## နမူနာ Template များ

ဤအရာများသည် အစဉ်လိုက် လုပ်ဆောင်ရမည့် အမိန့်များမဟုတ်ဘဲ အစားထိုးရွေးချယ်စရာများ ဖြစ်သည်။ တစ်ခုစီကို သီးခြားလွတ်နေသော လမ်းညွှန်တစ်ခုတွင် စတင်ပါ။ အတိအလင်း သတ်မှတ်ထားသော `.` destination သည် လက်ရှိလမ်းညွှန်တွင် initialization လုပ်စေသည်။ မဟုတ်ပါက လက်ရှိ AZD သည် shell ၏ လက်ရှိအလုပ်လုပ်နေသော လမ်းညွှန်ကို မပြောင်းဘဲ template အမည်ပါ child directory တစ်ခုကို ဖန်တီးနိုင်သည်။

### RAG Chat အက်ပ် (Python)

**Repository**: [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo)

**ဝန်ဆောင်မှုများ**: Azure OpenAI + Azure AI Search + Azure Container Apps + Azure Blob Storage

**ဖော်ပြချက်**: Azure AI Search retrieval ကို အသုံးပြု၍ သင့်စာရွက်စာတမ်းများအကြောင်း မေးခွန်းများ မေးမြန်းနိုင်သည့် RAG chat ကိုးကားအက်ပ်။ အသုံးမပြုမီ လက်ရှိနမူနာတွင် ပံ့ပိုးထားသော model များ၊ ရွေးချယ်နိုင်သော အင်္ဂါရပ်များ၊ ကုန်ကျစရိတ်လမ်းညွှန်ချက်နှင့် ထုတ်လုပ်ရေးအတွက် ခိုင်မာအောင် ပြုလုပ်ခြင်းတို့ကို ပြန်လည်သုံးသပ်ပါ။ နမူနာတစ်ခုကို Deployment လုပ်ရုံဖြင့် အက်ပ်သည် ထုတ်လုပ်ရေးအသင့်ဖြစ်သွားမည် မဟုတ်ပါ။

**အမြန်စတင်ရန်**:
```bash
azd init --template azure-search-openai-demo .
azd up
```

### RAG Chat အက်ပ် (.NET)

**Repository**: [azure-search-openai-demo-csharp](https://github.com/Azure-Samples/azure-search-openai-demo-csharp)

**ဝန်ဆောင်မှုများ**: Azure OpenAI + Azure AI Search + Azure Container Apps + Semantic Kernel

**ဖော်ပြချက်**: .NET/C# သည် Python RAG chat နမူနာနှင့် တူညီသည်။ ASP.NET Core Minimal API နှင့် Blazor WebAssembly frontend ကို အသုံးပြုထားသည်။ voice chat၊ GPT-4o-mini vision ပံ့ပိုးမှုနှင့် တွဲဖက်အသုံးပြုနိုင်သော .NET MAUI Blazor Hybrid desktop/mobile client ပါဝင်သည်။

**အမြန်စတင်ရန်**:
```bash
azd init --template azure-search-openai-demo-csharp .
azd up
```

### RAG Chat အက်ပ် (Java)

**Repository**: [azure-search-openai-demo-java](https://github.com/Azure-Samples/azure-search-openai-demo-java)

**ဝန်ဆောင်မှုများ**: Azure OpenAI + Azure AI Search + Azure Container Apps / AKS + Langchain4J + Azure Cosmos DB

**ဖော်ပြချက်**: AI orchestration အတွက် Langchain4J ကို အသုံးပြုထားသော RAG chat နမူနာ၏ Java ဗားရှင်း။ microservice event-driven architecture၊ ရှာဖွေမှုနည်းလမ်းအမျိုးမျိုး (စာသား၊ vector၊ hybrid)၊ Azure Document Intelligence ဖြင့် စာရွက်စာတမ်းတင်ခြင်းနှင့် Azure Container Apps သို့မဟုတ် Azure Kubernetes Service တို့တွင် Deployment လုပ်ခြင်းကို ပံ့ပိုးသည်။

**အမြန်စတင်ရန်**:
```bash
azd init --template azure-search-openai-demo-java .
azd up
```

### Microsoft Foundry ပါဝင်သော လုပ်ငန်းသုံး လက်လီရောင်းချရေး Copilot

**Repository**: [contoso-chat](https://github.com/Azure-Samples/contoso-chat)

**ဝန်ဆောင်မှုများ**: Azure OpenAI + Microsoft Foundry + Prompty + Azure AI Search + Azure Container Apps + Azure Cosmos DB

**ဖော်ပြချက်**: Microsoft Foundry နှင့် Prompty ကို အသုံးပြုထားသော လက်လီရောင်းချရေး RAG copilot အစအဆုံး။ Contoso Outdoor လက်လီရောင်းချသူ၏ chatbot သည် ထုတ်ကုန်စာရင်းနှင့် ဖောက်သည်အော်ဒါဒေတာအပေါ် အခြေခံ၍ တုံ့ပြန်သည်။ Prompty ဖြင့် prototype တည်ဆောက်ခြင်း၊ AI-assisted evaluator များဖြင့် အကဲဖြတ်ခြင်းနှင့် AZD မှတစ်ဆင့် Container Apps သို့ Deployment လုပ်ခြင်းတို့ပါဝင်သည့် GenAIOps လုပ်ငန်းစဉ်အပြည့်အစုံကို ပြသသည်။

**အမြန်စတင်ရန်**:
```bash
azd init --template contoso-chat .
azd up
```

### ဖန်တီးမှုစာရေး Multi-Agent အက်ပ်

**Repository**: [contoso-creative-writer](https://github.com/Azure-Samples/contoso-creative-writer)

**ဝန်ဆောင်မှုများ**: Azure OpenAI + Azure AI Agent Service + Bing Grounding + Azure AI Search + Azure Container Apps

**ဖော်ပြချက်**: Prompty ဖြင့် AI agent orchestration ကို ပြသသော multi-agent နမူနာ။ သုတေသန agent တစ်ခု (Azure AI Agent Service ရှိ Bing Grounding)၊ ထုတ်ကုန် agent တစ်ခု (Azure AI Search)၊ စာရေးသူ agent တစ်ခုနှင့် အယ်ဒီတာ agent တစ်ခုတို့က ကောင်းစွာ သုတေသနပြုထားသော ဆောင်းပါးများကို ပူးပေါင်းဖန်တီးသည်။ CI/GitHub Actions တွင် အကဲဖြတ်မှုပါဝင်သော CD ပါဝင်သည်။

**အမြန်စတင်ရန်**:
```bash
azd init --template contoso-creative-writer .
azd up
```

### Serverless RAG Chat (JavaScript/TypeScript)

**Repository**: [serverless-chat-langchainjs](https://github.com/Azure-Samples/serverless-chat-langchainjs)

**ဝန်ဆောင်မှုများ**: Azure OpenAI + Azure Functions + Azure Static Web Apps + Azure Cosmos DB for NoSQL + LangChain.js

**ဖော်ပြချက်**: API အတွက် Azure Functions နှင့် Hosting အတွက် Azure Static Web Apps ကို အသုံးပြုထားသော LangChain.js အခြေပြု serverless RAG chatbot အပြည့်အစုံ။ Azure Cosmos DB ကို vector store နှင့် chat history database နှစ်မျိုးစလုံးအဖြစ် အသုံးပြုသည်။ ကုန်ကျစရိတ်မရှိ စမ်းသပ်နိုင်ရန် Ollama ဖြင့် စက်တွင်းဖွံ့ဖြိုးရေးကို ပံ့ပိုးသည်။

**အမြန်စတင်ရန်**:
```bash
azd init --template serverless-chat-langchainjs .
azd up
```

### သင့်ဒေတာနှင့် စကားပြောခြင်း Solution Accelerator

**Repository**: [chat-with-your-data-solution-accelerator](https://github.com/Azure-Samples/chat-with-your-data-solution-accelerator)

**ဝန်ဆောင်မှုများ**: Microsoft Foundry + Azure Container Apps (web/API/ingestion) + Cosmos DB ပါဝင်သော Azure AI Search သို့မဟုတ် pgvector ပါဝင်သော PostgreSQL

**ဖော်ပြချက်**: ကိုးကားချက်များပါဝင်သည့် စာရွက်စာတမ်းအခြေပြု chat accelerator။ လက်ရှိနမူနာသည် React frontend၊ FastAPI backend နှင့် Functions ingestion worker တို့ကို Container Apps တွင် လက်ခံထားသည်။ orchestrator ရွေးချယ်စရာများမှာ Agent Framework နှင့် LangGraph ဖြစ်သည်။ ဒေတာဘေ့စ်/retrieval ရွေးချယ်စရာများကို Deployment လုပ်စဉ် ရွေးချယ်သည်။ ၎င်းသည် စတင်အသုံးပြုရန် အခြေခံသာဖြစ်ပြီး အသင့်သုံးနိုင်သော ထုတ်လုပ်ရေးစနစ် မဟုတ်ပါ။ ယခင် App Service၊ Semantic Kernel သို့မဟုတ် Prompt Flow ဗားရှင်းများက လက်ရှိမူလသတ်မှတ်ချက်များကို ဖော်ပြသည်ဟု မယူဆပါနှင့်။

**အမြန်စတင်ရန်**:
```bash
azd init --template chat-with-your-data-solution-accelerator .
azd up
```

### AI ခရီးသွား Agent များ — Multi-Agent MCP Orchestration

**Repository**: [azure-ai-travel-agents](https://github.com/Azure-Samples/azure-ai-travel-agents)

**ဝန်ဆောင်မှုများ**: Azure OpenAI + Microsoft Foundry + Azure Container Apps + MCP Servers (.NET၊ Python၊ Java၊ TypeScript)

**ဖော်ပြချက်**: framework သုံးမျိုးကို အသုံးပြုထားသော multi-agent AI orchestration ကိုးကားအက်ပ် (LangChain.js၊ LlamaIndex.TS နှင့် Microsoft Agent Framework)။ MCP (Model Context Protocol) server များကို ဘာသာစကားလေးမျိုးဖြင့် serverless Azure Container Apps အဖြစ် Deployment လုပ်ပြီး OpenTelemetry ဖြင့် စောင့်ကြည့်သည်။

**အမြန်စတင်ရန်**:
```bash
azd init --template azure-ai-travel-agents .
azd up
```

> **နမူနာ template များ ထပ်မံကြည့်ရှုရန်**: သွားရောက်ကြည့်ရှုပါ — [Awesome AZD AI Template Gallery](https://azure.github.io/awesome-azd/?tags=ai) ဘာသာစကားနှင့် အသုံးပြုမှုအခြေအနေ အမျိုးမျိုးအတွက် လက်ရှိရရှိနိုင်သော template များ။ လင့်ခ်ချိတ်ထားသော ဥပမာတစ်ခုစီသည် ဤသင်တန်းတွင် ပါဝင်သည့် စက်တွင်းဥပမာမဟုတ်ဘဲ ပြင်ပ repository တစ်ခုဖြစ်သည်။ Deployment မလုပ်မီ ၎င်း၏ လက်ရှိလိုအပ်ချက်များနှင့် ထုတ်လုပ်ရေးလမ်းညွှန်ချက်များကို စစ်ဆေးပါ။

## နောက်တစ်ဆင့်များ

1. **ဥပမာများကို စမ်းသုံးပါ**: သင့်အသုံးပြုမှုအခြေအနေနှင့် ကိုက်ညီသော ကြိုတင်တည်ဆောက်ထားသည့် template တစ်ခုဖြင့် စတင်ပါ
2. **သင့်လိုအပ်ချက်နှင့် ကိုက်ညီအောင် ပြင်ဆင်ပါ**: အခြေခံအဆောက်အအုံနှင့် အက်ပ်ကုဒ်ကို ပြင်ဆင်ပါ
3. **စောင့်ကြည့်မှု ထည့်သွင်းပါ**: ပြည့်စုံသော observability ကို အကောင်အထည်ဖော်ပါ
4. **ကုန်ကျစရိတ်ကို အကောင်းဆုံးဖြစ်အောင် လုပ်ပါ**: သင့်ဘတ်ဂျက်နှင့်ကိုက်ညီအောင် configuration များကို ချိန်ညှိပါ
5. **သင့် Deployment ကို လုံခြုံအောင် ပြုလုပ်ပါ**: လုပ်ငန်းသုံး လုံခြုံရေးပုံစံများကို အကောင်အထည်ဖော်ပါ
6. **ထုတ်လုပ်ရေးအဆင့်အထိ Scale ချဲ့ပါ**: ဒေသအများအပြားနှင့် မြင့်မားသောရရှိနိုင်မှု အင်္ဂါရပ်များကို ထည့်သွင်းပါ

## 🎯 လက်တွေ့လေ့ကျင့်ခန်းများ

### လေ့ကျင့်ခန်း ၁ - Microsoft Foundry Models Chat App ကို Deployment လုပ်ခြင်း (မိနစ် ၃၀)
**ရည်မှန်းချက်**: AI chat ကိုးကားအက်ပ်တစ်ခုကို Deployment လုပ်ပြီး စမ်းသပ်ပါ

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

**အောင်မြင်မှု စံနှုန်းများ:**
- [ ] Quota အမှားများမရှိဘဲ Deployment ပြီးဆုံးသည်
- [ ] ဘရောက်ဇာတွင် chat interface ကို ဝင်ရောက်အသုံးပြုနိုင်သည်
- [ ] မေးခွန်းများမေး၍ AI ဖြင့် ဖန်တီးထားသော တုံ့ပြန်ချက်များ ရရှိနိုင်သည်
- [ ] Application Insights တွင် telemetry ဒေတာကို ပြသသည်
- [ ] Resource များကို အောင်မြင်စွာ ရှင်းလင်းပြီးဖြစ်သည်

**ကုန်ကျစရိတ်:** Deployment မလုပ်မီ နမူနာ၏ လက်ရှိကုန်ကျစရိတ်လမ်းညွှန်နှင့် ရွေးချယ်ထားသော SKU များကို ပြန်လည်သုံးသပ်ပါ။ Resource များကို ဖျက်သည်အထိ ငွေတောင်းခံမှု ဆက်လက်ရှိနေမည်ဖြစ်ပြီး configuration အားလုံးအတွက် မိနစ် ၃၀ ဟူသော ပုံသေခန့်မှန်းချက် မရှိပါ။

### လေ့ကျင့်ခန်း ၂ - Model အများအပြား Deployment ကို ပြင်ဆင်သတ်မှတ်ခြင်း (မိနစ် ၄၅)
**ရည်မှန်းချက်**: configuration မတူညီသော AI model အများအပြားကို Deployment လုပ်ပါ

**စတင်ရန်လိုအပ်ချက်:** ရှိပြီးသား Azure OpenAI account နှင့် ဤဖိုင်ကို ခေါ်ဆိုနိုင်သော AZD resource-group module တစ်ခု။ သင့် editor ကိုသုံး၍ အောက်ပါအကြောင်းအရာဖြင့် `infra/ai-models.bicep` ကို ဖန်တီးပါ။ ၎င်းသည် `infra/`.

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

account ကို ပိုင်ဆိုင်သော resource-group scope ရှိ module မှ module ခေါ်ဆိုမှုတစ်ခု ထည့်ပါ (သင့်အကောင့်၏ အမှန်တကယ် symbol အမည်နှင့် ကိုက်ညီအောင် ပြင်ဆင်ပါ):

```bicep
module additionalModels 'ai-models.bicep' = {
  name: 'additional-models'
  params: {
    openAiAccountName: openAIAccount.name
  }
}
```

deployment တူညီများကို module နှစ်ခုစလုံးတွင် မကြေညာပါနှင့်။ AZD entry point သည် subscription scope ဖြစ်ပါက resource-group scope ရှိ child module မှ ဤအရာကို ခေါ်ဆိုပြီး ဆက်စပ်လမ်းကြောင်းကို ချိန်ညှိပါ။ ထို module ပါဝင်သည့် အပေါ်ပိုင်း module ကို `az bicep build --file <path-to-containing-module>`ဖြင့် တည်ဆောက်ပြီးနောက် —

```bash
azd provision
az cognitiveservices account deployment list \
  --name YOUR_OPENAI_ACCOUNT --resource-group YOUR_RG \
  --query "[].{deployment:name,model:properties.model.name,version:properties.model.version,capacity:sku.capacity}" -o table
```

**အောင်မြင်မှု စံနှုန်းများ:**
- [ ] Model အများအပြားကို အောင်မြင်စွာ Deployment လုပ်ပြီးဖြစ်သည်
- [ ] Capacity ဆက်တင် မတူညီမှုများကို အသုံးချပြီးဖြစ်သည်
- [ ] API မှတစ်ဆင့် Model များကို အသုံးပြုနိုင်သည်
- [ ] အက်ပ်မှ Model နှစ်ခုစလုံးကို ခေါ်ဆိုနိုင်သည်

### လေ့ကျင့်ခန်း ၃ - ကုန်ကျစရိတ် စောင့်ကြည့်မှုကို အကောင်အထည်ဖော်ခြင်း (မိနစ် ၂၀)
**ရည်မှန်းချက်**: ဘတ်ဂျက်သတိပေးချက်များနှင့် ကုန်ကျစရိတ်ခြေရာခံမှုကို စီစဉ်ပါ

**စတင်ရန်လိုအပ်ချက်:** အထက်ပါ budget ပုံစံနှင့် resource-group scope အခြေခံအဆောက်အအုံ module တစ်ခု။ သင့် editor ကိုသုံး၍ ဤ resource ကို ထည့်ပါ။ ပေးပို့ပါ `budgetStartDate` သင့် parameter mapping မှ (parameter ကို ကြေညာပြီးသားဖြစ်ပါက ထပ်မံမကြေညာပါနှင့်). လက်ခံသူကို အစားထိုးပြီး budget ရေးသားခွင့် ရှိကြောင်း အတည်ပြုပါ။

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

မျှော်မှန်းရလဒ် - တုံ့ပြန်ချက်တွင် `amount: 200`၊ threshold နှစ်ခုစလုံးနှင့် သင့်လက်ခံသူ ပါဝင်သည်။ အမှန်တကယ် ကုန်ကျစရိတ်များကို ပေါ်တယ်ရှိ Cost Management တွင် စစ်ဆေးပါ။ ကုန်ကျစရိတ်ဒေတာ ရရှိရန် ကြန့်ကြာနိုင်ပြီး လေ့ကျင့်ခန်းတိုအတွင်း သတိပေးချက် မပို့နိုင်ပါ။

**အောင်မြင်မှု စံနှုန်းများ:**
- [ ] Azure တွင် ဘတ်ဂျက်သတိပေးချက် ဖန်တီးပြီးဖြစ်သည်
- [ ] အီးမေးလ် အသိပေးချက်များကို ပြင်ဆင်ထားပြီးဖြစ်သည်
- [ ] Azure Portal တွင် ကုန်ကျစရိတ်ဒေတာကို ကြည့်ရှုနိုင်သည်
- [ ] ဘတ်ဂျက် threshold များကို သင့်လျော်စွာ သတ်မှတ်ပြီးဖြစ်သည်

## 💡 မေးလေ့ရှိသော မေးခွန်းများ

<details>
<summary><strong>ဖွံ့ဖြိုးရေးလုပ်စဉ် Microsoft Foundry Models ကုန်ကျစရိတ်ကို ဘယ်လိုလျှော့ချရမလဲ။</strong></summary>

1. **စျေးနှုန်းကို စစ်ဆေးပါ**: Azure OpenAI model များအတွက် တစ်လလျှင် အခမဲ့ token ၅၀,၀၀၀ ရမည်ဟူသော အထွေထွေသတ်မှတ်ချက် မရှိပါ
2. **Capacity ကို သင့်တော်အောင် ရွေးပါ**: Capacity `10` သည် ပုံမှန်အားဖြင့် ဤ Standard text model များအတွက် 10 TPM မဟုတ်ဘဲ 10,000 TPM ကို ကိုယ်စားပြုသည်။ ဤ rate limit ကို လျှော့ချခြင်းသည် token တစ်ခုချင်း၏ စျေးနှုန်းကို လျှော့ချမည်မဟုတ်ပါ
3. **azd down ကို အသုံးပြုပါ**: ဖွံ့ဖြိုးရေးလုပ်ဆောင်နေခြင်း မရှိသည့်အခါ စွန့်ပစ်နိုင်သော resource များကို ဖျက်ပါ (ဤအရာသည် ခွဲထုတ်ခြင်း မဟုတ်ပါ)
4. **တုံ့ပြန်ချက်များကို Cache လုပ်ပါ**: ထပ်ခါတလဲလဲ မေးမြန်းမှုများအတွက် Redis cache ကို အကောင်အထည်ဖော်ပါ
5. **Prompt Engineering ကို အသုံးပြုပါ**: ထိရောက်သော prompt များဖြင့် token အသုံးပြုမှုကို လျှော့ချပါ

```bash
# Development configuration
azd env set AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY 10
azd provision
# Caching requires application code and infrastructure; no universal AZD toggle.
```
</details>

<details>
<summary><strong>Microsoft Foundry Models နှင့် OpenAI API တို့၏ ကွာခြားချက်က ဘာလဲ။</strong></summary>

**Microsoft Foundry Models**:
- လုပ်ငန်းသုံး လုံခြုံရေးနှင့် လိုက်နာမှု
- သီးသန့်ကွန်ရက် ပေါင်းစည်းမှု
- SLA အာမခံချက်များ
- Managed identity authentication
- ပိုမိုမြင့်မားသော quota များ ရရှိနိုင်ခြင်း

**OpenAI API**: သီးခြားဝန်ဆောင်မှုပေးသူတစ်ခု၏/ကိုယ်ပိုင် model ရရှိနိုင်မှု၊ စျေးနှုန်း၊ authentication နှင့် လုပ်ငန်းသုံး ချိတ်ဆက်မှုရွေးချယ်စရာများရှိသော API ဝန်ဆောင်မှု။ အင်တာနက်အများပြည်သူသုံးကွန်ရက်မှသာ ဝင်ရောက်နိုင်သည် သို့မဟုတ် model များကို အမြဲတမ်း အရင်ဆုံးရရှိသည်ဟု ယူဆမည့်အစား လက်ရှိဝန်ဆောင်မှုများကို နှိုင်းယှဉ်ပါ။

သင့်အဖွဲ့အစည်း၏ လိုအပ်ချက်များနှင့်အညီ ရွေးချယ်ပါ။ ဤသင်တန်းရှိ Azure သီးသန့် managed identity နှင့် private-link ဥပမာများသည် Azure တွင် လက်ခံထားသော ဝန်ဆောင်မှုများအတွက်သာ အကျုံးဝင်ပြီး Foundry catalog ရှိ/provider တိုင်းအတွက် မဟုတ်ပါ။
</details>

<details>
<summary><strong>Microsoft Foundry Models quota ကျော်လွန်သည့် အမှားများကို ဘယ်လို ကိုင်တွယ်ရမလဲ။</strong></summary>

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
<summary><strong>Microsoft Foundry Models နှင့်အတူ ကိုယ်ပိုင်ဒေတာကို အသုံးပြုနိုင်ပါသလား။</strong></summary>

ရပါသည်! ကို အသုံးပြု၍ **Azure AI Search** ဖြင့် RAG ကို လုပ်ဆောင်ပါ (Retrieval Augmented Generation):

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

ကြည့်ရှုပါ — [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) template ကို။
</details>

<details>
<summary><strong>AI မော်ဒယ် endpoint များကို မည်သို့ လုံခြုံအောင် ပြုလုပ်ရမည်နည်း</strong></summary>

**အကောင်းဆုံး လုပ်ဆောင်နည်းများ**:
1. Managed Identity ကို အသုံးပြုပါ (API key များ မလိုအပ်ပါ)
2. Private Endpoint များကို ဖွင့်ပါ
3. ကွန်ရက်လုံခြုံရေးအဖွဲ့များကို စီစဉ်သတ်မှတ်ပါ
4. တောင်းဆိုမှုနှုန်း ကန့်သတ်ခြင်းကို အကောင်အထည်ဖော်ပါ
5. လျှို့ဝှက်ချက်များအတွက် Azure Key Vault ကို အသုံးပြုပါ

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

## အသိုင်းအဝိုင်းနှင့် ပံ့ပိုးမှု

- **Microsoft Foundry Discord**: [#Azure ချန်နယ်](https://discord.gg/microsoft-azure)
- **AZD GitHub**: [ပြဿနာများနှင့် ဆွေးနွေးမှုများ](https://github.com/Azure/azure-dev)
- **Microsoft Learn**: [တရားဝင် စာရွက်စာတမ်းများ](https://learn.microsoft.com/azure/ai-studio/)
- **Agent Skills**: [skills.sh ရှိ Microsoft Foundry skill](https://skills.sh/microsoft/github-copilot-for-azure/microsoft-foundry) - သင့် editor တွင် Azure + Foundry agent skill များကို ထည့်သွင်းရန် `npx skills add microsoft/github-copilot-for-azure`

---

**အခန်း လမ်းညွှန်:**
- **📚 သင်တန်း ပင်မစာမျက်နှာ**: [စတင်သူများအတွက် AZD](../../README.md)
- **📖 လက်ရှိ အခန်း**: အခန်း ၂ - AI ကို ဦးစားပေးသော ဖွံ့ဖြိုးတိုးတက်မှု
- **⬅️ ယခင်အခန်း**: [အခန်း ၁: သင့်ပထမဆုံး ပရောဂျက်](../chapter-01-foundation/first-project.md)
- **➡️ နောက်တစ်ခု**: [AI အေးဂျင့်များ](agents.md)
- **🚀 နောက်အခန်း**: [အခန်း ၃: ဖွဲ့စည်းပုံ သတ်မှတ်ခြင်း](../chapter-03-configuration/configuration.md)

**အကူအညီ လိုအပ်ပါသလား?** ကျွန်ုပ်တို့၏ အသိုင်းအဝိုင်း ဆွေးနွေးပွဲများတွင် ပါဝင်ပါ သို့မဟုတ် repository တွင် ပြဿနာတစ်ခု ဖွင့်ပါ။ Azure AI + AZD အသိုင်းအဝိုင်းက သင်အောင်မြင်အောင် ကူညီပေးရန် အသင့်ရှိပါသည်!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->