# Azure Developer CLI ဖြင့် AI မော်ဒယ်များ ဖြန့်ချိခြင်း

**အခန်းသို့ သွားရန်:**
- **📚 သင်တန်း ပင်မစာမျက်နှာ**: [စတင်သူများအတွက် AZD](../../README.md)
- **📖 လက်ရှိအခန်း**: အခန်း ၂ - AI ကို ဦးစားပေးသော ဖွံ့ဖြိုးရေး
- **⬅️ ယခင်**: [AI Agent များ](agents.md)
- **➡️ နောက်တစ်ခု**: [AI အလုပ်ရုံ လက်တွေ့ခန်း](ai-workshop-lab.md)
- **🚀 နောက်အခန်း**: [အခန်း ၃ - ဖွဲ့စည်းသတ်မှတ်မှု](../chapter-03-configuration/configuration.md)

ဤလမ်းညွှန်တွင် မော်ဒယ်ရွေးချယ်ခြင်းမှ စတင်ကာ ထုတ်လုပ်မှုပတ်ဝန်းကျင်တွင် ဖြန့်ချိသည့်ပုံစံများအထိ AZD template များကို အသုံးပြု၍ AI မော်ဒယ်များ ဖြန့်ချိရန် ပြည့်စုံသောညွှန်ကြားချက်များကို ဖော်ပြထားသည်။

> **ထုတ်ဝေမှု ပြန်လည်သုံးသပ်ချက် (2026-11-04):** ဆက်စပ် CLI ပြောင်းလဲမှုများကို အောက်ပါတို့နှင့် တိုက်ဆိုင်စစ်ဆေးခဲ့သည် `azd` `1.37.2`၊ မော်ဒယ်ရရှိနိုင်မှု၊ ဗားရှင်းများနှင့် quota များသည် ဒေသနှင့် subscription အပေါ် မူတည်နေဆဲဖြစ်သည်။ `azd deploy --timeout <seconds>` သည် ဝန်ဆောင်မှုဖြန့်ချိမှုကာလကို သတ်မှတ်ပေးခြင်းသာဖြစ်ပြီး agent စတင်အသုံးပြုနိုင်မည်ဟု အာမခံခြင်းမဟုတ်ပါ။ ကြည့်ရှုရန် [လက်ရှိထုတ်ဝေမှု မှတ်စုများနှင့် AI ပြောင်းရွှေ့မှု လမ်းညွှန်](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

## မာတိကာ

- [မော်ဒယ်ရွေးချယ်မှု မဟာဗျူဟာ](#model-selection-strategy)
- [AI မော်ဒယ်များအတွက် AZD ဖွဲ့စည်းသတ်မှတ်မှု](#azd-configuration-for-ai-models)
- [ဖြန့်ချိမှုပုံစံများ](#deployment-patterns)
- [မော်ဒယ် စီမံခန့်ခွဲမှု](#model-management)
- [ထုတ်လုပ်မှုပတ်ဝန်းကျင်ဆိုင်ရာ ထည့်သွင်းစဉ်းစားချက်များ](#production-considerations)
- [စောင့်ကြည့်ခြင်းနှင့် မြင်သာမှု](#monitoring-and-observability)

## မော်ဒယ်ရွေးချယ်မှု မဟာဗျူဟာ

### Microsoft Foundry ရှိ Azure OpenAI မော်ဒယ်များ

သင့်အသုံးပြုမှုအခြေအနေနှင့် ကိုက်ညီသော မော်ဒယ်ကို ရွေးချယ်ပါ။

Bicep တွင် မော်ဒယ်ဖြန့်ချိမှုများကို ကြေညာပါ (အောက်တွင်)၊ မတရားသတ်မှတ်ထားသော `services.*.config.AZURE_OPENAI_MODELS` ဆက်တင်များတွင် မဟုတ်ပါ။ AZD သည် ထိုကဲ့သို့သော ဆက်တင်ကို မော်ဒယ်ရင်းမြစ်များစာရင်းအဖြစ် အဓိပ္ပာယ်မကောက်ယူပါ။ ဝန်ဆောင်မှုတစ်ခု၏ `project` သည် အပလီကေးရှင်း၏ source ကို ရည်ညွှန်းပြီး ၎င်း၏ `infra/` လမ်းညွှန်ကို မဟုတ်ပါ။

ဥပမာများတွင် ထုတ်ဝေထားသော `gpt-4.1-mini` ဗားရှင်း **`2025-04-14`** နှင့် embedding ဗားရှင်းကို အသုံးပြုထားသည် **`1`**. သင့်ပစ်မှတ်ဒေသရှိ မော်ဒယ်ဗားရှင်းနှင့် deployment SKU ကို ပံ့ပိုးထားကြောင်း/အကောင့်တွင် provisioning မလုပ်မီ အတည်ပြုပါ။

### မော်ဒယ်စွမ်းရည် စီမံကိန်းချခြင်း

| မော်ဒယ်အမျိုးအစား | အသုံးပြုမှု | ဥပမာ Token လိုအပ်ချက် | ကုန်ကျစရိတ်ဆိုင်ရာ ထည့်သွင်းစဉ်းစားချက်များ |
|------------|----------|---------------------|-------------------|
| gpt-4.1-mini | စကားပြော၊ မေးဖြေ | 10,000-50,000 TPM | သင့်လုပ်ငန်းအသုံးပြုမှုပုံစံအတွက် ကုန်ကျစရိတ်နှင့် အရည်အသွေးကို စံနှုန်းဖြင့် စမ်းသပ်ပါ |
| gpt-4.1 | ရှုပ်ထွေးသောလုပ်ငန်းများ | 20,000-100,000 TPM | Token ကုန်ကျစရိတ်နှင့် နှိုင်းယှဉ်၍ အရည်အသွေးတိုးတက်မှုကို အကဲဖြတ်ပါ |
| text-embedding-3-large | ရှာဖွေမှု၊ RAG | 30,000-120,000 TPM | မေးမြန်းမှုအသွားအလာသာမက ဒေတာထည့်သွင်းမှုကိုပါ ထည့်တွက်ပါ |
| Whisper | အသံမှ စာသားသို့ | အသံကြာချိန်နှင့် တောင်းဆိုမှုကန့်သတ်ချက်များကို အခြေခံ၍ စီမံပါ | စာသားမော်ဒယ် TPM စွမ်းရည်တွက်ချက်နည်းကို အသုံးမပြုပါနှင့် |

TPM ဆိုသည်မှာ တစ်မိနစ်လျှင် token အရေအတွက်ဖြစ်သည်။ ဤ Standard စာသားဖြန့်ချိမှုများအတွက် ARM `sku.capacity` ကို **1,000-TPM ယူနစ်များဖြင့်**, တစ်ခုချင်း TPM စွမ်းရည်အဖြစ် (မဟုတ်ဘဲ သတ်မှတ်သည် `10` ဆိုသည်မှာ 10,000 TPM ဖြစ်သည်)။ RPM နှင့် TPM အချိုးများသည် မော်ဒယ်အလိုက် ကွဲပြားသည်/ဖြန့်ချိမှုပုံစံ၊ ကန့်သတ်ချက်နှစ်ခုလုံးကို [quota စာရွက်စာတမ်းများ](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic)နှင့် တိုက်ဆိုင်စစ်ဆေးပါ။ ဤအပိုင်းအခြားများသည် ဥပမာများသာဖြစ်ပြီး စွမ်းရည်သတ်မှတ်ရန် အကြံပြုချက်များ မဟုတ်ပါ။

## AI မော်ဒယ်များအတွက် AZD ဖွဲ့စည်းသတ်မှတ်မှု

### Bicep Template ဖွဲ့စည်းသတ်မှတ်မှု

Bicep template များမှတစ်ဆင့် မော်ဒယ်ဖြန့်ချိမှုများကို ဖန်တီးပါ။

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

ဤသည်မှာ resource group အဆင့်သတ်မှတ်ထားသော **ဖွံ့ဖြိုးရေး အခြေခံအဆောက်အအုံ ဥပမာ**, ဖြစ်ပြီး AZD အပလီကေးရှင်း template အပြည့်အစုံ မဟုတ်ပါ။ အကောင့်တွင် အများပြည်သူကွန်ရက်မှ ဝင်ရောက်ခွင့်ပြုထားပြီး ခေါ်ဆိုသူများအတွက် Entra ID/RBAC အထောက်အထားစိစစ်ခြင်း (`Cognitive Services OpenAI User` လိုအပ်သည်)။ ထုတ်လုပ်မှုပတ်ဝန်းကျင်အတွက် အခန်း ၈ တွင် ဖော်ပြထားသော private endpoint၊ DNS နှင့် အပလီကေးရှင်းချိတ်ဆက်မှုတို့ လိုအပ်သည်။ AZD အတွက် ပင်မ template/parameter mapping နှင့် အပလီကေးရှင်း host ရင်းမြစ်များလည်း လိုအပ်သည်။ အပြည့်အစုံဖြန့်ချိရန် အသုံးပြုနိုင်သော နမူနာတစ်ခုကို အသုံးပြုပါ။

### ပတ်ဝန်းကျင် ပြောင်းလဲကိန်းများ

သင့်အပလီကေးရှင်းပတ်ဝန်းကျင်ကို ဖွဲ့စည်းသတ်မှတ်ပါ။

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-4.1-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

ဤအမည်များကို အပလီကေးရှင်းက သတ်မှတ်ထားခြင်းဖြစ်သည်။ ၎င်းတို့ကို သင့် host ဖွဲ့စည်းသတ်မှတ်မှုနှင့် ချိတ်ဆက်ပါ။ အောက်ပါ health check တွင် အသုံးပြုထားသော Azure OpenAI v1 endpoint အတွက် ရက်စွဲပါသော `api-version` query parameter မလိုအပ်ပါ။ သို့သော် ယခင် `AzureOpenAI` client များတွင် လိုအပ်သဖြင့် သင့်အပလီကေးရှင်းအသုံးပြုသည့် API မျိုးဆက်အလိုက် လိုက်နာပါ။

## ဖြန့်ချိမှုပုံစံများ

### ပုံစံ ၁ - ဒေသတစ်ခုတည်းတွင် ဖြန့်ချိခြင်း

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

သင့်တော်သောအခြေအနေများ -
- ဖွံ့ဖြိုးရေးနှင့် စမ်းသပ်မှု
- ဈေးကွက်တစ်ခုတည်းအတွက် အပလီကေးရှင်းများ
- ကုန်ကျစရိတ် ပိုမိုကောင်းမွန်အောင် ပြုလုပ်ခြင်း

### ပုံစံ ၂ - ဒေသများစွာတွင် ဖြန့်ချိခြင်း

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

ချန်လှပ်ထားသော အကောင့်ဂုဏ်သတ္တိများ/SKU ကို သတ်မှတ်ပေးရမည်ဖြစ်ပြီး ဤအတိုင်းရေးထားသည့်အတိုင်း ဖြန့်ချိ၍မရပါ။ အကောင့်တစ်ခုစီတွင် မော်ဒယ်များကို ဖြန့်ချိပြီး လမ်းကြောင်းပြောင်းပေးခြင်းကို အကောင်အထည်ဖော်ပါ/။ အရန်သို့ပြောင်းခြင်းနှင့် ဒေတာနေထိုင်ရာဒေသ ထိန်းချုပ်မှုများကို သီးခြားစီ ဆောင်ရွက်ပါ။

သင့်တော်သောအခြေအနေများ -
- ကမ္ဘာတစ်ဝန်းသုံး အပလီကေးရှင်းများ
- မြင့်မားသောရရှိနိုင်မှု လိုအပ်ချက်များ
- ဝန်အားခွဲဝေခြင်း

### ပုံစံ ၃ - ပေါင်းစပ်ဖြန့်ချိခြင်း

Microsoft Foundry မော်ဒယ်များကို အခြား AI ဝန်ဆောင်မှုများနှင့် ပေါင်းစပ်ပါ။

အောက်ပါအစိတ်အပိုင်းများတွင် အမည်များနှင့် `location` များကို ၎င်းတို့ပါဝင်သော template က ဖြည့်ဆည်းပေးထားသည်ဟု ယူဆထားသည်။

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

သင့်အပလီကေးရှင်း၏ ဖွဲ့စည်းသတ်မှတ်မှု သို့မဟုတ် IaC တွင် မော်ဒယ်ဗားရှင်းများကို မှတ်တမ်းတင်ပါ။ ဤ JSON သည် **အပလီကေးရှင်းက သတ်မှတ်ထားသော ဥပမာ**, ဖြစ်ပြီး AZD တွင် ပါဝင်သည့် မော်ဒယ် schema မဟုတ်ပါ။ အစားထိုးအသုံးပြုမည့် fallback ကို သီးခြားအကောင်အထည်ဖော်ပြီး ဖြန့်ချိရမည်။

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

### မော်ဒယ် အပ်ဒိတ်များ

ဖတ်ရှုရန်သာရည်ရွယ်သော ရရှိနိုင်မှုစစ်ဆေးချက်အတွက် AZD hook ကို အသုံးပြုပြီးနောက် IaC ကို အပ်ဒိတ်လုပ်ကာ provision လုပ်ပါ။

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-4.1-mini']"

```

လုပ်ဆောင်ပါ `azd up` **အပြင်ဘက်တွင်** ပြောင်းလဲထားသော မော်ဒယ်အခြေခံအဆောက်အအုံကို အသုံးချပြီး ကုဒ်ဖြန့်ချိရန်။ ဘယ်တော့မှ `azd deploy` ကို `predeploy` hook မှ ခေါ်မသုံးပါနှင့်။ ၎င်းသည် တူညီသော hook ကို ထပ်ခါတလဲလဲ စတင်စေသည်။ `azd deploy --timeout 1800` သည် အပလီကေးရှင်းဖြန့်ချိမှု အချိန်ကန့်သတ်ချက်ကို တိုးမြှင့်ပေးခြင်းသာဖြစ်ပြီး Bicep ရင်းမြစ်များကို အပ်ဒိတ်မလုပ်ပါ။

### A/B စမ်းသပ်မှု

အောက်ပါဥပမာရင်းမြစ်သည် deployment အမည်နှင့် စွမ်းရည်ကို ရွေးချယ်ပေးသည်။ ၎င်းသည် **တစ်ခု** ဖြန့်ချိမှုကို ဖန်တီးခြင်းဖြစ်ပြီး A/B စမ်းသပ်မှု မဟုတ်ပါ။ စမ်းသပ်မှုအစစ်အမှန်အတွက် သီးခြား deployment ရင်းမြစ်နှစ်ခုကို provision လုပ်ကာ တောင်းဆိုမှုများ၏ ထိန်းချုပ်ထားသော အချိုးတစ်ခုစီကို ၎င်းတို့ထံ လမ်းကြောင်းပေးပြီး အရည်အသွေး၊ တုံ့ပြန်ချိန်နှင့် ကုန်ကျစရိတ်ကို နှိုင်းယှဉ်ပါ။ ၎င်းသည် အကောင့်ဥပမာမှ `openAi` ကို ယူဆထားသည်။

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

## ထုတ်လုပ်မှုပတ်ဝန်းကျင်ဆိုင်ရာ ထည့်သွင်းစဉ်းစားချက်များ

### စွမ်းရည် စီမံကိန်းချခြင်း

အသုံးပြုမှုပုံစံများအပေါ် အခြေခံ၍ လိုအပ်သောစွမ်းရည်ကို တွက်ချက်ပါ။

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

ခန့်မှန်းရလဒ် - `Required capacity: 9100 TPM`. 1,000-TPM စွမ်းရည်ယူနစ်များဖြင့် အနည်းဆုံး `10`အထိ အပေါ်သို့ဝိုင်းကာ မော်ဒယ်အလိုက် RPM နှင့် ဝန်ဆောင်မှု၏ rate-limit ခန့်မှန်းချက် (တောင်းဆိုထားသော အထွက်ဘတ်ဂျက်အပါအဝင်)ကို အတည်ပြုပါ။ ဤ token လိုအပ်ချက်ခန့်မှန်းချက်သည် throttling မဖြစ်ကြောင်း အာမခံချက်မဟုတ်ပါ။

### အလိုအလျောက် ချဲ့ထွင်မှု ဖွဲ့စည်းသတ်မှတ်ခြင်း

Container Apps အတွက် အလိုအလျောက် ချဲ့ထွင်မှုကို ဖွဲ့စည်းသတ်မှတ်ပါ။

**မပြည့်စုံသေးသော ရင်းမြစ်:** ကို ပေါင်းစည်းပါ `template.scale` တည်နေရာ၊ managed environment၊ container image၊ ရင်းမြစ်များနှင့် ingress ပါဝင်သော Container App အပြည့်အစုံထဲသို့။ Replica များကို ချဲ့ထွင်ခြင်းသည် မော်ဒယ် quota ကို မတိုးစေပါ။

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

### ကုန်ကျစရိတ် ပိုမိုကောင်းမွန်အောင် ပြုလုပ်ခြင်း

ကုန်ကျစရိတ် ထိန်းချုပ်မှုများကို အကောင်အထည်ဖော်ပါ။

**ဘတ်ဂျက်ရင်းမြစ် ဥပမာ:** ကို သတ်မှတ်ပါ `budgetStartDate` UTC အရ လက်ရှိလ၏ ပထမနေ့အဖြစ် (ဥပမာအားဖြင့် `2026-11-01T00:00:00Z` ဤသုံးသပ်ချက်အတွက်)၊ ထို့နောက် ဆက်သွယ်ရန်လိပ်စာကို အစားထိုးပါ။ စတင်ရက်စွဲသည် ဝန်ဆောင်မှု၏ လက်ရှိရက်စွဲသတ်မှတ်ချက်များနှင့် ကိုက်ညီရမည်။ ဘတ်ဂျက်များသည် နောက်ကျမှရောက်လာသော ငွေတောင်းခံမှုဒေတာအပေါ် သတိပေးချက်ပေးသော်လည်း အသုံးစရိတ်ကို မရပ်တန့်စေပါ။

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

## စောင့်ကြည့်ခြင်းနှင့် မြင်သာမှု

### Application Insights ပေါင်းစည်းခြင်း

AI workload များအတွက် စောင့်ကြည့်မှုကို ဖွဲ့စည်းသတ်မှတ်ပါ။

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

ရင်းမြစ်အပိုင်းအစသည် `applicationInsightsName`, `location`နှင့် ရှိပြီးသား `logAnalyticsWorkspace`တစ်ခု ရှိသည်ဟု ယူဆထားသည်။ ၎င်းသည် စောင့်ကြည့်မှုကို provision လုပ်သော်လည်း အက်ပ်ကို instrumentation မလုပ်သကဲ့သို့ စိတ်ကြိုက် metric များကိုလည်း ဖန်တီးမပေးပါ။

### စိတ်ကြိုက် Metric များ

AI ဆိုင်ရာ metric များကို ခြေရာခံပါ။

ပံ့ပိုးထားသော [Azure Monitor OpenTelemetry ဖြန့်ချိမှု](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)ကို အသုံးပြုပါ၊ အမွေအနှစ် `applicationinsights` Python SDK ကို မသုံးပါနှင့်။ ထည့်သွင်းပါ `azure-monitor-opentelemetry`၊ ဖွဲ့စည်းသတ်မှတ်ပါ `APPLICATIONINSIGHTS_CONNECTION_STRING`၊ ထို့နောက် စတင်ချိန်တွင် တစ်ကြိမ်သာ စတင်ဖွင့်ပါ။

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

ဤဥပမာသည် attribute ထုတ်လွှတ်ပုံကို ပြသခြင်းသာဖြစ်ပြီး မော်ဒယ်ခေါ်ဆိုမှုအစစ်အမှန်များအတွက် instrumentation မဟုတ်ပါ။ ကြာချိန်ကို တိုင်းတာရန် အမှန်တကယ်တောင်းဆိုမှုကို span တစ်ခုအတွင်း ထည့်ပါ။ Application Insights တွင် `dependencies`/`traces` ကို စစ်ဆေးပါ။ အရေးကြီးသောဒေတာပါဝင်နိုင်သည့် prompt များ၊ တုံ့ပြန်ချက်များ၊ key များ သို့မဟုတ် အကြမ်းထည် exception စာသားများကို မပို့ပါနှင့်။

### ကျန်းမာရေး စစ်ဆေးမှုများ

AI ဝန်ဆောင်မှုကျန်းမာရေး စောင့်ကြည့်မှုကို အကောင်အထည်ဖော်ပါ။

ကို ထည့်သွင်းပါ `fastapi`, `uvicorn`, `httpx`၊ နှင့် `azure-identity`။ အောက်ဖော်ပြပါ deployment ပြောင်းလဲကိန်းများမှ endpoint ကို သတ်မှတ်ပြီး ခေါ်ဆိုသူအား/ခွင့်ပြုပါ `Cognitive Services OpenAI User`။ ဤ **အသင့်ဖြစ်မှု စစ်ဆေးချက်** သည် Entra ID ဖြင့် Azure OpenAI v1 data plane ကို အသုံးပြုပြီး ငွေကောက်ခံမည့် မော်ဒယ်ခေါ်ဆိုမှုတစ်ခု ပြုလုပ်သည်။ `uvicorn health:app` ဖြင့် လုပ်ဆောင်ပါ `health.py`အဖြစ် သိမ်းဆည်းပြီးနောက်။ သီးခြားပေါ့ပါးသော liveness စစ်ဆေးမှုကို အသုံးပြုပါ၊/၊ ရလဒ်များကို cache လုပ်ပါ၊ ဝင်ရောက်ခွင့်ထိန်းချုပ်မှုမရှိဘဲ ဤလမ်းကြောင်းကို အများပြည်သူထံ ဖွင့်မထားပါနှင့်။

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

မျှော်မှန်းရလဒ် - `GET /health/ai-models` သည် `200 {"status":"healthy"}` ဖွဲ့စည်းသတ်မှတ်ထားသော chat deployment ကို အသုံးပြုနိုင်သည့်အခါ ပြန်ပေးမည်၊ သို့မဟုတ် `503` ဖြစ်ပြီး အထက်ပိုင်းဝန်ဆောင်မှုအသေးစိတ်များကို ဖော်ပြမည်မဟုတ်ပါ။ Deployment များကို စာရင်းပြုစုခြင်းသည် management plane လုပ်ဆောင်ချက်ဖြစ်ပြီး data plane ကျန်းမာရေးစစ်ဆေးမှုအဖြစ် အသုံးမဝင်ပါ။

## နောက်တစ်ဆင့်များ

1. **ကို ပြန်လည်သုံးသပ်ပါ [Microsoft Foundry ပေါင်းစည်းမှု လမ်းညွှန်](microsoft-foundry-integration.md)** ဝန်ဆောင်မှုပေါင်းစည်းမှုပုံစံများအတွက်
2. **ကို ပြီးမြောက်အောင် လုပ်ဆောင်ပါ [AI အလုပ်ရုံ လက်တွေ့ခန်း](ai-workshop-lab.md)** လက်တွေ့အတွေ့အကြုံ ရရှိရန်
3. **ကို အကောင်အထည်ဖော်ပါ [ထုတ်လုပ်မှု AI လုပ်ထုံးလုပ်နည်းများ](../chapter-08-production/production-ai-practices.md)** လုပ်ငန်းသုံး ဖြန့်ချိမှုများအတွက်
4. **ကို လေ့လာပါ [AI ပြဿနာဖြေရှင်းရေး လမ်းညွှန်](../chapter-07-troubleshooting/ai-troubleshooting.md)** အများတွေ့ရသော ပြဿနာများအတွက်

## ရင်းမြစ်များ

- [Microsoft Foundry မော်ဒယ်များ ရရှိနိုင်မှု](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Azure Developer CLI စာရွက်စာတမ်းများ](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Container Apps ချဲ့ထွင်မှု](https://learn.microsoft.com/azure/container-apps/scale-app)
- [AI မော်ဒယ် ကုန်ကျစရိတ် ပိုမိုကောင်းမွန်အောင် ပြုလုပ်ခြင်း](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**အခန်းသို့ သွားရန်:**
- **📚 သင်တန်း ပင်မစာမျက်နှာ**: [စတင်သူများအတွက် AZD](../../README.md)
- **📖 လက်ရှိအခန်း**: အခန်း ၂ - AI ကို ဦးစားပေးသော ဖွံ့ဖြိုးရေး
- **⬅️ ယခင်**: [AI Agent များ](agents.md)
- **➡️ နောက်တစ်ခု**: [AI အလုပ်ရုံ လက်တွေ့ခန်း](ai-workshop-lab.md)
- **🚀 နောက်အခန်း**: [အခန်း ၃ - ဖွဲ့စည်းသတ်မှတ်မှု](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->