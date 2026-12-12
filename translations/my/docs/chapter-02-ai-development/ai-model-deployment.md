# Azure Developer CLI ဖြင့် AI မော်ဒယ်များကို ဖြန့်ချိခြင်း

**အခန်းသို့ သွားရန်:**
- **📚 သင်တန်းပင်မစာမျက်နှာ**: [AZD For Beginners](../../README.md)
- **📖 လက်ရှိအခန်း**: အခန်း ၂ - AI ကို ဦးစားပေးသော ဖွံ့ဖြိုးတည်ဆောက်မှု
- **⬅️ ယခင်**: [AI အေးဂျင့်များ](agents.md)
- **➡️ နောက်တစ်ခု**: [AI အလုပ်ရုံ လက်တွေ့လေ့ကျင့်ခန်း](ai-workshop-lab.md)
- **🚀 နောက်အခန်း**: [အခန်း ၃: ဖွဲ့စည်းသတ်မှတ်ခြင်း](../chapter-03-configuration/configuration.md)

ဤလမ်းညွှန်တွင် မော်ဒယ်ရွေးချယ်ခြင်းမှ ထုတ်လုပ်မှုပတ်ဝန်းကျင်တွင် ဖြန့်ချိသည့် ပုံစံများအထိ၊ AZD နမူနာများကို အသုံးပြု၍ AI မော်ဒယ်များ ဖြန့်ချိရန် ပြည့်စုံသော လမ်းညွှန်ချက်များကို ဖော်ပြထားသည်။

> **ထုတ်ဝေမှု ပြန်လည်သုံးသပ်ချက် (2026-11-04):** သက်ဆိုင်ရာ CLI အပြောင်းအလဲများကို ပြန်လည်သုံးသပ်ထားပြီး `azd` `1.37.2`; မော်ဒယ်ရရှိနိုင်မှု၊ ဗားရှင်းများနှင့် quota များသည် ဒေသနှင့် စာရင်းသွင်းမှုအပေါ် မူတည်နေဆဲဖြစ်သည်။ `azd deploy --timeout <seconds>` ဝန်ဆောင်မှု ဖြန့်ချိမှုအတွက် အချိန်ကာလကို သတ်မှတ်ပေးခြင်းသာဖြစ်ပြီး အေးဂျင့် အသက်ဝင်မည်ဟု အာမခံခြင်းမဟုတ်ပါ။ ကြည့်ရှုရန် [လက်ရှိ ထုတ်ဝေမှုမှတ်တမ်းများနှင့် AI ပြောင်းရွှေ့မှု လမ်းညွှန်ချက်များ](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

> **မော်ဒယ်များကို အသစ်ပြင်ဆင်ခြင်း (2026-12-10):** အောက်ပါနမူနာများတွင် ကတ်တလောက်ဖြင့် စစ်ဆေးအတည်ပြုထားသော GA မော်ဒယ်များကို အသုံးပြုထားပြီး၊
> ယခု `Legacy`ဟု သတ်မှတ်ထားသည့် GPT-4.1 ဗားရှင်းများကို မသုံးပါ။ အသုံးပြုမှုသက်တမ်း **နှင့်** SKU/quota ကို
> ဖြန့်ချိမှု တစ်ခုစီမပြုမီ စစ်ဆေးပါ။ သက်တမ်းကုန်၊ ပယ်ဖျက်ထားသော၊ နှင့် အနားပေးထားသော ဗားရှင်းများကို မသုံးပါနှင့်။ စကားဝှက်မလိုသော ပရောဂျက်အပြည့်အစုံနှင့် လက်ရှိ v1 client အတွက်
> ကို အသုံးပြုပါ
> [စက်တွင်း ချတ်နမူနာ](../../examples/azure-openai-chat/README.md).

## မာတိကာ

- [မော်ဒယ်ရွေးချယ်မှု မဟာဗျူဟာ](#model-selection-strategy)
- [AI မော်ဒယ်များအတွက် AZD ဖွဲ့စည်းသတ်မှတ်မှု](#azd-configuration-for-ai-models)
- [ဖြန့်ချိမှုပုံစံများ](#deployment-patterns)
- [မော်ဒယ် စီမံခန့်ခွဲမှု](#model-management)
- [ထုတ်လုပ်မှုပတ်ဝန်းကျင်ဆိုင်ရာ ထည့်သွင်းစဉ်းစားချက်များ](#production-considerations)
- [စောင့်ကြည့်ခြင်းနှင့် မြင်သာစေခြင်း](#monitoring-and-observability)

## မော်ဒယ်ရွေးချယ်မှု မဟာဗျူဟာ

### Microsoft Foundry ရှိ Azure OpenAI မော်ဒယ်များ

သင့်အသုံးပြုမှုအခြေအနေအတွက် သင့်တော်သော မော်ဒယ်ကို ရွေးချယ်ပါ-

Bicep တွင် မော်ဒယ်ဖြန့်ချိမှုများကို ကြေညာပါ (အောက်တွင်)၊ မိမိစိတ်ကြိုက် `services.*.config.AZURE_OPENAI_MODELS` ဆက်တင်များတွင် မဟုတ်ပါ။ AZD သည် ထိုဆက်တင်ကို မော်ဒယ်ရင်းမြစ်များစာရင်းအဖြစ် အဓိပ္ပာယ်ကောက်ယူမည်မဟုတ်ပါ။ ဝန်ဆောင်မှုတစ်ခု၏ `project` သည် အက်ပ်လီကေးရှင်း၏ ရင်းမြစ်ကုဒ်ကို ညွှန်းပြီး ၎င်း၏ `infra/` လမ်းညွှန်ကို မညွှန်းပါ။

နမူနာများတွင် `gpt-5.4-mini` ဗားရှင်း **`2026-03-17`**, `gpt-6.1-sol` ဗားရှင်း
**`2026-09-29`**, နှင့် embedding ဗားရှင်း **`1`**. ၎င်းတို့ကို ပြန်လည်သုံးသပ်သည့်အချိန်တွင် East US 2 ၌
`GenerallyAvailable` အဖြစ် ဖော်ပြထားသည်။ မော်ဒယ်ဗားရှင်းတစ်ခုစီကို အတိအကျ စစ်ဆေးအတည်ပြုပါ
နှင့် သင့်ဒေသရှိ ဖြန့်ချိမှု SKU ကို/အရင်းအမြစ်များ မစီစဉ်မီ အကောင့်တွင် စစ်ဆေးပါ။

### မော်ဒယ်စွမ်းရည် စီမံကိန်းချခြင်း

| မော်ဒယ်အမျိုးအစား | အသုံးပြုမှုအခြေအနေ | ဥပမာ တိုကင်လိုအပ်ချက် | ကုန်ကျစရိတ်ဆိုင်ရာ ထည့်သွင်းစဉ်းစားချက်များ |
|------------|----------|---------------------|-------------------|
| gpt-5.4-mini | ချတ်၊ အမေးအဖြေ | TPM 10,000-50,000 | သင့်လုပ်ငန်းအသုံးပြုမှုအတွက် ကုန်ကျစရိတ်နှင့် အရည်အသွေးကို စံနှုန်းစမ်းသပ်ပါ |
| gpt-6.1-sol | ရှုပ်ထွေးသော လုပ်ငန်းများ | TPM 20,000-100,000 | တိုကင်ကုန်ကျစရိတ်နှင့် နှိုင်းယှဉ်၍ အရည်အသွေးတိုးတက်မှုကို အကဲဖြတ်ပါ |
| text-embedding-3-large | ရှာဖွေမှု၊ RAG | TPM 30,000-120,000 | ဒေတာထည့်သွင်းမှုနှင့် မေးမြန်းမှုအသွားအလာ နှစ်မျိုးလုံးကို ထည့်သွင်းစဉ်းစားပါ |
| Whisper | အသံမှ စာသားသို့ | အသံကြာချိန်နှင့် တောင်းဆိုမှု ကန့်သတ်ချက်များအပေါ် အခြေခံ၍ စီမံပါ | စာသားမော်ဒယ် TPM စွမ်းရည်တွက်ချက်သည့် ဖော်မြူလာကို အသုံးမပြုပါနှင့် |

TPM ဆိုသည်မှာ တစ်မိနစ်လျှင် တိုကင်အရေအတွက် ဖြစ်သည်။ ARM `sku.capacity` တွင် **မော်ဒယ်/SKU အလိုက် သတ်မှတ်ထားသော ယူနစ်များကို**,
သုံးပြီး TPM အစစ်ကို မသုံးပါ။ ခေတ်မီ reasoning
မော်ဒယ်များအတွက် ယူနစ်တစ်ခုလျှင် TPM 1,000 အမြဲရမည်ဟု မယူဆပါနှင့်။ ယူနစ်တစ်ခုလျှင် TPM နှင့် RPM နှစ်မျိုးစလုံးကို
[quota စာရွက်စာတမ်းများတွင်](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic).
စစ်ဆေးပါ။ ဤအပိုင်းအခြားများသည် ဥပမာလိုအပ်ချက်များသာဖြစ်ပြီး စွမ်းရည်သတ်မှတ်ရန် အကြံပြုချက်များ မဟုတ်ပါ။

## AI မော်ဒယ်များအတွက် AZD ဖွဲ့စည်းသတ်မှတ်မှု

### Bicep နမူနာ ဖွဲ့စည်းသတ်မှတ်မှု

Bicep နမူနာများမှတစ်ဆင့် မော်ဒယ်ဖြန့်ချိမှုများကို ဖန်တီးပါ-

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

ဤသည် resource group အဆင့်တွင် သတ်မှတ်ထားသော **ဖွံ့ဖြိုးရေး အခြေခံအဆောက်အအုံ နမူနာဖြစ်ပြီး**, ပြည့်စုံသော AZD အက်ပ်လီကေးရှင်း နမူနာမဟုတ်ပါ။ အကောင့်တွင် အများပြည်သူကွန်ရက် ဝင်ရောက်ခွင့်ပြုထားပြီး Entra ID/RBAC အထောက်အထားစိစစ်ခြင်းကို (`Cognitive Services OpenAI User` ခေါ်ဆိုသူများအတွက် လိုအပ်သည်)။ ထုတ်လုပ်မှုပတ်ဝန်းကျင်အတွက် အခန်း ၈ တွင် ဖော်ပြထားသည့် private endpoint၊ DNS နှင့် အက်ပ်လီကေးရှင်း ချိတ်ဆက်မှု လိုအပ်သည်။ AZD အတွက်လည်း ပင်မနမူနာ/ပါရာမီတာ ချိတ်ဆက်သတ်မှတ်မှုနှင့် အက်ပ်လီကေးရှင်းကို လက်ခံသည့် ရင်းမြစ်များ လိုအပ်သည်။ ဖြန့်ချိမှုအပြည့်အစုံအတွက် အသုံးပြုနိုင်သော နမူနာတစ်ခုကို သုံးပါ။

### ပတ်ဝန်းကျင် ကိန်းရှင်များ

သင့်အက်ပ်လီကေးရှင်း ပတ်ဝန်းကျင်ကို ဖွဲ့စည်းသတ်မှတ်ပါ-

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-5.4-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

၎င်းတို့သည် အက်ပ်လီကေးရှင်းက သတ်မှတ်ထားသော အမည်များဖြစ်ပြီး သင့် host ဖွဲ့စည်းသတ်မှတ်မှုနှင့် ချိတ်ဆက်ပေးပါ။ အောက်ပါ health check တွင် အသုံးပြုသော Azure OpenAI v1 endpoint သည် ရက်စွဲပါ `api-version` query ပါရာမီတာကို မလိုအပ်သော်လည်း၊ ယခင် `AzureOpenAI` client များတွင် လိုအပ်သည်။ ထို့ကြောင့် သင့်အက်ပ်လီကေးရှင်း အသုံးပြုသည့် API မျိုးဆက်အတိုင်း လုပ်ဆောင်ပါ။

## ဖြန့်ချိမှုပုံစံများ

### ပုံစံ ၁: ဒေသတစ်ခုတည်းတွင် ဖြန့်ချိခြင်း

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

သင့်တော်သည့်အရာများ-
- ဖွံ့ဖြိုးရေးနှင့် စမ်းသပ်မှု
- ဈေးကွက်တစ်ခုတည်းအတွက် အက်ပ်လီကေးရှင်းများ
- ကုန်ကျစရိတ်ကို အကောင်းဆုံးဖြစ်အောင် ပြုလုပ်ခြင်း

### ပုံစံ ၂: ဒေသများစွာတွင် ဖြန့်ချိခြင်း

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

ချန်လှပ်ထားသော အကောင့်ဂုဏ်သတ္တိများတွင်/SKU ကို ထည့်ပေးရမည်။ ဤအပိုင်းကို ယခုအတိုင်း အသုံးပြု၍ ဖြန့်ချိ၍မရပါ။ အကောင့်တစ်ခုစီတွင် မော်ဒယ်များကို ဖြန့်ချိပြီး လမ်းကြောင်းရွေးချယ်မှုကို သီးခြားအကောင်အထည်ဖော်ပါ/အရန်စနစ်သို့ ပြောင်းခြင်းနှင့် ဒေတာတည်နေရာဆိုင်ရာ ထိန်းချုပ်မှုများကိုလည်း သီးခြားစီ အကောင်အထည်ဖော်ပါ။

သင့်တော်သည့်အရာများ-
- ကမ္ဘာလုံးဆိုင်ရာ အက်ပ်လီကေးရှင်းများ
- မြင့်မားသော ရရှိနိုင်မှု လိုအပ်ချက်များ
- ဝန်ချိန် ခွဲဝေခြင်း

### ပုံစံ ၃: ပေါင်းစပ်ဖြန့်ချိခြင်း

Microsoft Foundry Models ကို အခြား AI ဝန်ဆောင်မှုများနှင့် ပေါင်းစပ်ပါ-

အောက်ပါအပိုင်းများတွင် အမည်များနှင့် `location` များကို ပါဝင်သော နမူနာက ပေးထားသည်ဟု ယူဆထားသည်။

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

## မော်ဒယ် စီမံခန့်ခွဲမှု

### ဗားရှင်း ထိန်းချုပ်မှု

သင့်အက်ပ်လီကေးရှင်း၏ ဖွဲ့စည်းသတ်မှတ်မှု သို့မဟုတ် IaC တွင် မော်ဒယ်ဗားရှင်းများကို မှတ်တမ်းတင်ပါ။ ဤ JSON သည် **အက်ပ်လီကေးရှင်းက သတ်မှတ်ထားသော နမူနာဖြစ်ပြီး**, AZD ၏ တပ်ဆင်ပါရှိ မော်ဒယ် schema မဟုတ်ပါ။ အရန်မော်ဒယ်ကို ကိုယ်တိုင် အကောင်အထည်ဖော်ပြီး ရှင်းလင်းစွာ ဖြန့်ချိရမည်-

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

### မော်ဒယ်များကို အပ်ဒိတ်လုပ်ခြင်း

ဖတ်ရှုရန်သာဖြစ်သော ရရှိနိုင်မှုစစ်ဆေးမှုအတွက် AZD hook ကို အသုံးပြုပြီးနောက် IaC ကို အပ်ဒိတ်လုပ်ကာ provision လုပ်ပါ-

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-5.4-mini' && lifecycleStatus=='GenerallyAvailable']"

```

လုပ်ဆောင်ပါ `azd up` **အပြင်ဘက်တွင်** hook ကို အသုံးပြု၍ ပြောင်းလဲထားသော မော်ဒယ်အခြေခံအဆောက်အအုံကို အသုံးချပြီး ကုဒ်ကို ဖြန့်ချိပါ။ `azd deploy` ကို `predeploy` hook အတွင်းမှ မည်သည့်အခါမျှ မခေါ်ပါနှင့်။ ၎င်းက တူညီသော hook ကို ထပ်ခါထပ်ခါ အစပျိုးစေသည်။ `azd deploy --timeout 1800` သည် အက်ပ်လီကေးရှင်း ဖြန့်ချိမှုအတွက် အချိန်ကုန်ဆုံးကန့်သတ်ချက်ကို တိုးပေးသော်လည်း Bicep ရင်းမြစ်များကို အပ်ဒိတ်မလုပ်ပါ။

### A/B စမ်းသပ်မှု

အောက်ပါ ဥပမာရင်းမြစ်သည် ဖြန့်ချိမှုအမည်နှင့် စွမ်းရည်ကို ရွေးချယ်ပေးပြီး၊ ၎င်းက ဖန်တီးသည်မှာ **တစ်ခုတည်းသော** ဖြန့်ချိမှုဖြစ်ပြီး A/B စမ်းသပ်မှု မဟုတ်ပါ။ အမှန်တကယ် စမ်းသပ်မှုတစ်ခုအတွက် သီးခြားဖြန့်ချိမှု ရင်းမြစ်နှစ်ခုကို provision လုပ်ပါ၊ ထိန်းချုပ်ထားသော တောင်းဆိုမှုအချိုးအစားကို တစ်ခုစီသို့ ပို့ပါ၊ ထို့နောက် အရည်အသွေး၊ တုံ့ပြန်ချိန်နှင့် ကုန်ကျစရိတ်တို့ကို နှိုင်းယှဉ်ပါ။ ၎င်းသည် အကောင့်နမူနာမှ `openAi` ကို ယူဆထားသည်-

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

## ထုတ်လုပ်မှုပတ်ဝန်းကျင်ဆိုင်ရာ ထည့်သွင်းစဉ်းစားချက်များ

### စွမ်းရည် စီမံကိန်းချခြင်း

အသုံးပြုမှုပုံစံများအပေါ် အခြေခံ၍ လိုအပ်သော စွမ်းရည်ကို တွက်ချက်ပါ-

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

မျှော်မှန်းရလဒ်- `Required capacity: 9100 TPM`။ ရွေးချယ်ထားသော မော်ဒယ်/SKU ၏
မှတ်တမ်းတင်ထားသော ယူနစ်တစ်ခုလျှင် TPM ဖြင့် စားပြီး အပေါ်သို့ ကိန်းပြည့်တက်ကာ RPM နှင့် ဝန်ဆောင်မှုနှုန်းကန့်သတ်ချက် ခန့်မှန်းချက်ကို စစ်ဆေးပါ။
တောင်းဆိုထားသော output ဘတ်ဂျက်ကိုပါ ထည့်သွင်းပါ။ ဤခန့်မှန်းချက်သည် throttling မဖြစ်ကြောင်း အာမမခံပါ။

### အလိုအလျောက် အတိုင်းအတာချဲ့ထွင်မှု ဖွဲ့စည်းသတ်မှတ်ခြင်း

Container Apps အတွက် အလိုအလျောက် အတိုင်းအတာချဲ့ထွင်မှုကို ဖွဲ့စည်းသတ်မှတ်ပါ-

**ရင်းမြစ်အပိုင်းအစ:** ကို `template.scale` တည်နေရာ၊ စီမံခန့်ခွဲထားသော ပတ်ဝန်းကျင်၊ container image၊ ရင်းမြစ်များနှင့် ingress ပါဝင်သည့် ပြည့်စုံသော Container App နှင့် ပေါင်းစပ်ပါ။ Replica များကို ချဲ့ထွင်ခြင်းသည် မော်ဒယ် quota ကို မတိုးစေပါ။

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

### ကုန်ကျစရိတ်ကို အကောင်းဆုံးဖြစ်အောင် ပြုလုပ်ခြင်း

ကုန်ကျစရိတ် ထိန်းချုပ်မှုများကို အကောင်အထည်ဖော်ပါ-

**ဘတ်ဂျက် ရင်းမြစ် ဥပမာတွင်:** ကို `budgetStartDate` UTC အချိန်ဇုန်အရ လက်ရှိလ၏ ပထမနေ့အဖြစ် သတ်မှတ်ပါ (ဥပမာ `2026-11-01T00:00:00Z` ဤသုံးသပ်ချက်အတွက်)ဖြစ်သည်။ ဆက်သွယ်ရန် လိပ်စာကိုလည်း အစားထိုးပါ။ စတင်ရက်သည် ဝန်ဆောင်မှု၏ လက်ရှိရက်စွဲဆိုင်ရာ ကန့်သတ်ချက်များနှင့် ကိုက်ညီရမည်။ ဘတ်ဂျက်များသည် နောက်ကျမှ ရရှိသော ဘီလ်အချက်အလက်အပေါ် အခြေခံ၍ သတိပေးချက်ပေးသော်လည်း အသုံးစရိတ်ကို မရပ်တန့်စေပါ။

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

## စောင့်ကြည့်ခြင်းနှင့် မြင်သာစေခြင်း

### Application Insights နှင့် ပေါင်းစည်းခြင်း

AI လုပ်ငန်းတာဝန်များအတွက် စောင့်ကြည့်မှုကို ဖွဲ့စည်းသတ်မှတ်ပါ-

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

ရင်းမြစ်အပိုင်းအစတွင် `applicationInsightsName`, `location`နှင့် ရှိပြီးသား `logAnalyticsWorkspace`တစ်ခုကို ယူဆထားသည်။ ၎င်းသည် စောင့်ကြည့်ရေးစနစ်ကို provision လုပ်ပေးသော်လည်း အက်ပ်ကို တိုင်းတာစောင့်ကြည့်ခြင်း သို့မဟုတ် စိတ်ကြိုက်မက်ထရစ်များ ဖန်တီးခြင်း မလုပ်ပေးပါ။

### စိတ်ကြိုက် မက်ထရစ်များ

AI အတွက် သီးသန့် မက်ထရစ်များကို မှတ်တမ်းတင်ပါ-

ပံ့ပိုးပေးထားသော [Azure Monitor OpenTelemetry ဖြန့်ချိမှုကို](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)အသုံးပြုပါ၊ အဟောင်းဖြစ်သည့် `applicationinsights` Python SDK မဟုတ်ပါ။ `azure-monitor-opentelemetry`ကို ထည့်သွင်းပြီး၊ `APPLICATIONINSIGHTS_CONNECTION_STRING`ကို ဖွဲ့စည်းသတ်မှတ်ကာ စတင်ချိန်တွင် တစ်ကြိမ်သာ initialize လုပ်ပါ-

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

ဤနမူနာသည် attribute များ ထုတ်လွှတ်ပုံကိုသာ ပြထားပြီး မော်ဒယ်ခေါ်ဆိုမှုများကို အမှန်တကယ် တိုင်းတာစောင့်ကြည့်ထားခြင်း မဟုတ်ပါ။ ကြာချိန်ကို တိုင်းတာရန် အမှန်တကယ် တောင်းဆိုမှုကို span တစ်ခုအတွင်း ထည့်ပါ။ Application Insights တွင် `dependencies`/`traces` ကို စစ်ဆေးပါ။ လျှို့ဝှက်အချက်အလက်များ ပါဝင်နိုင်သည့် prompt များ၊ တုံ့ပြန်ချက်များ၊ key များ သို့မဟုတ် မူရင်း exception စာတိုများကို မပို့ပါနှင့်။

### ကျန်းမာရေး စစ်ဆေးမှုများ

AI ဝန်ဆောင်မှု၏ ကျန်းမာရေးကို စောင့်ကြည့်မှု အကောင်အထည်ဖော်ပါ-

ကို ထည့်သွင်းပါ၊ `fastapi`, `uvicorn`, `httpx`နှင့် `azure-identity`ကို သတ်မှတ်ပါ။ Endpoint/အထက်ပါ deployment ကိန်းရှင်များမှ ရယူပြီး ခေါ်ဆိုသူကို `Cognitive Services OpenAI User`ပေးပါ။ ဤ **အသင့်ဖြစ်မှု စစ်ဆေးချက်သည်** Entra ID ဖြင့် Azure OpenAI v1 data plane ကို အသုံးပြုကာ ငွေကျသင့်သည့် မော်ဒယ်ခေါ်ဆိုမှုတစ်ခုကို ပြုလုပ်သည်။ `uvicorn health:app` အဖြစ် သိမ်းဆည်းပြီးနောက် `health.py`ဖြင့် လုပ်ဆောင်ပါ။ သီးခြား၊ ပေါ့ပါးသော liveness စစ်ဆေးမှုကို အသုံးပြုပါ၊ rate-limit/လုပ်ပါ၊ အသင့်ဖြစ်မှုရလဒ်များကို cache လုပ်ပါ၊ ဝင်ရောက်ခွင့်ထိန်းချုပ်မှုမရှိဘဲ ဤလမ်းကြောင်းကို အများပြည်သူသို့ မဖွင့်ပါနှင့်။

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

မျှော်မှန်းရလဒ်- `GET /health/ai-models` သည် `200 {"status":"healthy"}` ပြင်ဆင်သတ်မှတ်ထားသော ချတ်ဖြန့်ချိမှုကို အသုံးပြုနိုင်သည့်အခါ ပြန်ပေးမည်၊ သို့မဟုတ် `503` ကို အထက်ပိုင်းအသေးစိတ်များ မဖော်ပြဘဲ ပြန်ပေးမည်။ ဖြန့်ချိမှုများကို စာရင်းပြုစုခြင်းသည် စီမံခန့်ခွဲမှု plane လုပ်ဆောင်ချက်ဖြစ်ပြီး data plane ကျန်းမာရေး စစ်ဆေးမှုအဖြစ် မသုံးနိုင်ပါ။

## နောက်တစ်ဆင့်များ

1. **ကို ပြန်လည်လေ့လာပါ [Microsoft Foundry ပေါင်းစည်းမှု လမ်းညွှန်](microsoft-foundry-integration.md)** ဝန်ဆောင်မှု ပေါင်းစည်းမှုပုံစံများအတွက်
2. **ကို ပြီးမြောက်အောင်လုပ်ပါ [AI အလုပ်ရုံ လက်တွေ့လေ့ကျင့်ခန်း](ai-workshop-lab.md)** လက်တွေ့ အတွေ့အကြုံရယူရန်
3. **ကို အကောင်အထည်ဖော်ပါ [ထုတ်လုပ်မှုပတ်ဝန်းကျင် AI လက်တွေ့ကျင့်သုံးမှုများ](../chapter-08-production/production-ai-practices.md)** လုပ်ငန်းအဆင့် ဖြန့်ချိမှုများအတွက်
4. **ကို လေ့လာပါ [AI ပြဿနာဖြေရှင်းရေး လမ်းညွှန်](../chapter-07-troubleshooting/ai-troubleshooting.md)** အဖြစ်များသော ပြဿနာများအတွက်

## အရင်းအမြစ်များ

- [Microsoft Foundry Models မော်ဒယ်ရရှိနိုင်မှု](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Azure Developer CLI စာရွက်စာတမ်းများ](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Container Apps အတိုင်းအတာချဲ့ထွင်မှု](https://learn.microsoft.com/azure/container-apps/scale-app)
- [AI မော်ဒယ် ကုန်ကျစရိတ် အကောင်းဆုံးဖြစ်အောင် ပြုလုပ်ခြင်း](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**အခန်းသို့ သွားရန်:**
- **📚 သင်တန်းပင်မစာမျက်နှာ**: [AZD For Beginners](../../README.md)
- **📖 လက်ရှိအခန်း**: အခန်း ၂ - AI ကို ဦးစားပေးသော ဖွံ့ဖြိုးတည်ဆောက်မှု
- **⬅️ ယခင်**: [AI အေးဂျင့်များ](agents.md)
- **➡️ နောက်တစ်ခု**: [AI အလုပ်ရုံ လက်တွေ့လေ့ကျင့်ခန်း](ai-workshop-lab.md)
- **🚀 နောက်အခန်း**: [အခန်း ၃: ဖွဲ့စည်းသတ်မှတ်ခြင်း](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->