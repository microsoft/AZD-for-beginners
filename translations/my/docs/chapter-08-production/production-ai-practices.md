# AZD ဖြင့် ထုတ်လုပ်မှုပတ်ဝန်းကျင်ရှိ AI လုပ်ငန်းများအတွက် အကောင်းဆုံး လုပ်ထုံးလုပ်နည်းများ

**အခန်းများသို့ သွားရန်:**
- **📚 သင်ခန်းစာ ပင်မစာမျက်နှာ**: [စတင်သူများအတွက် AZD](../../README.md)
- **📖 လက်ရှိအခန်း**: အခန်း ၈ - ထုတ်လုပ်မှုပတ်ဝန်းကျင်နှင့် လုပ်ငန်းသုံး ပုံစံများ
- **⬅️ ယခင်အခန်း**: [အခန်း ၇: ပြဿနာဖြေရှင်းခြင်း](../chapter-07-troubleshooting/debugging.md)
- **⬅️ သက်ဆိုင်ရာ အခြားအကြောင်းအရာ**: [AI အလုပ်ရုံ လက်တွေ့ခန်း](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 သင်တန်းပြီးဆုံးပြီ**: [စတင်သူများအတွက် AZD](../../README.md)

## ခြုံငုံသုံးသပ်ချက်

ဤလမ်းညွှန်တွင် Azure Developer CLI (AZD)ကို အသုံးပြုသည့် ထုတ်လုပ်မှုပတ်ဝန်းကျင် AI ဒီဇိုင်းပုံစံများကို ရှင်းပြထားသည်။ ၎င်းသည် ဒီဇိုင်းကို ကိုးကားရန်ဖြစ်ပြီး အသုံးချနိုင်သော အက်ပ်လီကေးရှင်း သို့မဟုတ် ထုတ်လုပ်မှုပတ်ဝန်းကျင်အတွက် အသိအမှတ်ပြုလက်မှတ် မဟုတ်ပါ။

**ဥပမာများ၏ ကန့်သတ်ချက်များ:** ပြည့်စုံကြောင်း အတိအလင်းဖော်ပြထားခြင်း မရှိပါက Bicep အပိုင်းအစများသည် ပါဝင်သော template မှ ပေးပို့သည့် parameters များနှင့် ရည်ညွှန်းထားသော resources များကို ယူဆထားသည်။ ၎င်းတို့တွင် host image များ/plans များ၊ identities များ၊ role assignments များ၊ DNS၊ outputs များနှင့် လိုအပ်သော အခြားပေါင်းစည်းမှုများ မပါဝင်ပါ။ YAML service paths နှင့် hook/စမ်းသပ် scripts များသည် ကိုယ်တိုင်ဖန်တီးရမည့် နမူနာဖိုင်များသာဖြစ်ပြီး **သင့်ကိုယ်ပိုင် အက်ပ်လီကေးရှင်းတွင်**; ဤသင်တန်းက ပံ့ပိုးပေးထားခြင်း မရှိပါ။ အလုပ်လုပ်နေသော AZD နမူနာတစ်ခုကို အခြေခံအဖြစ် အသုံးပြုပါ၊ အခြေခံအဆောက်အအုံတစ်ခုလုံးကို compile လုပ်ပါ၊ ထုတ်လုပ်မှုပတ်ဝန်းကျင်တွင် အသုံးမပြုမီ သီးခြားပတ်ဝန်းကျင်၌ စမ်းသပ်ပါ။

## ဖြေရှင်းပေးမည့် အဓိကစိန်ခေါ်မှုများ

ထုတ်လုပ်မှုပတ်ဝန်းကျင်တွင် ကြုံတွေ့ရလေ့ရှိသော စိုးရိမ်စရာများမှာ ဝန်ဆောင်မှုများစွာကို ဖြန့်ချိခြင်း၊ identity နှင့် secret များကို စီမံခန့်ခွဲခြင်း၊ scaling၊ ကုန်ကျစရိတ်ထိန်းချုပ်မှုများနှင့် စောင့်ကြည့်ခြင်းတို့ဖြစ်သည်။ ဤနေရာတွင် ဖြစ်ပွားမှုအတိုင်းအတာကို တိုင်းတာထားကြောင်း မဆိုလိုပါ။

## ထုတ်လုပ်မှုပတ်ဝန်းကျင်အတွက် ဗိသုကာပုံစံများ

### ပုံစံ ၁: Microservices AI ဗိသုကာ

**အသုံးပြုရန် သင့်တော်သည့်အခါ**: လုပ်ဆောင်ချက်များစွာပါဝင်သော ရှုပ်ထွေးသည့် AI အက်ပ်လီကေးရှင်းများ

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

**AZD အကောင်အထည်ဖော်မှု**:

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

### ပုံစံ ၂: Event-Driven AI လုပ်ဆောင်မှု

**အသုံးပြုရန် သင့်တော်သည့်အခါ**: အစုလိုက်လုပ်ဆောင်ခြင်း၊ စာရွက်စာတမ်းများကို ဆန်းစစ်ခြင်း၊ အချိန်နှင့်တစ်ပြေးညီ မဟုတ်သော workflow များ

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

ဤအရာက namespace အပိုင်းအစများကိုသာ ဖန်တီးပေးပြီး hub များ၊ queue များ၊ subscription များ သို့မဟုတ် Function trigger များကို မဖန်တီးပေးပါ။ အလုပ်လုပ်နိုင်သော Function တစ်ခုတွင် hosting plan၊ runtime/storage configuration၊ ချိတ်ဆက်ထားသော identity၊ RBAC နှင့် network access တို့လည်း လိုအပ်သည်။ Key Vault ရည်ညွှန်းချက်တွင် secret ကို ဖတ်ရန် ခွင့်ပြုချက်လိုအပ်သည်။ endpoint URL ကိုယ်တိုင်က credential မဟုတ်ပါ။

## AI Agent ၏ ကျန်းမာရေးအခြေအနေကို စဉ်းစားခြင်း

သမားရိုးကျ web app တစ်ခု ပျက်သွားသောအခါ လက္ခဏာများကို အလွယ်တကူ သိနိုင်သည်- စာမျက်နှာ မတက်ခြင်း၊ API က error ပြန်ပေးခြင်း သို့မဟုတ် deployment မအောင်မြင်ခြင်းတို့ ဖြစ်သည်။ AI စွမ်းအားသုံး အက်ပ်လီကေးရှင်းများတွင်လည်း ထိုပြဿနာများ အားလုံး ဖြစ်နိုင်သော်လည်း သိသာထင်ရှားသော error message များ မပြဘဲ ပိုမိုနူးညံ့သည့် နည်းလမ်းများဖြင့် မှားယွင်းလုပ်ဆောင်နိုင်သည်။

ဤအပိုင်းတွင် AI workload များကို စောင့်ကြည့်ရာ၌ ဘယ်နေရာကို စစ်ဆေးရမည်ကို သိစေရန် စိတ်ထဲတွင် ပုံဖော်နိုင်မည့် နားလည်မှုတစ်ခု တည်ဆောက်ပေးထားသည်။

### Agent ကျန်းမာရေးနှင့် သမားရိုးကျ အက်ပ်ကျန်းမာရေး ကွာခြားပုံ

သမားရိုးကျ အက်ပ်များတွင်လည်း မှန်ကန်မှုနှင့်ဆိုင်သော သိမ်မွေ့သည့် ချို့ယွင်းချက်များ ရှိနိုင်သည်။ AI agent တစ်ခုတွင် ပုံမှန်ရရှိနိုင်မှုနှင့် မှန်ကန်မှုဆိုင်ရာ စိုးရိမ်ချက်များအပြင် အဖြေများ၏ အရည်အသွေးသည်လည်း ကြိုတင်ခန့်မှန်း၍မရနိုင်ပါ။ Agent ကျန်းမာရေးကို အလွှာနှစ်ခုဖြင့် စဉ်းစားကြည့်ပါ-

| အလွှာ | စောင့်ကြည့်ရမည့်အရာ | စစ်ဆေးရမည့်နေရာ |
|-------|--------------|---------------|
| **အခြေခံအဆောက်အအုံ ကျန်းမာရေး** | ဝန်ဆောင်မှု လည်ပတ်နေသလား။ အရင်းအမြစ်များကို စီစဉ်ပေးထားသလား။ endpoint များကို ချိတ်ဆက်နိုင်သလား။ | `azd monitor`၊ Azure Portal ရှိ resource ကျန်းမာရေးအခြေအနေ၊ container/app မှတ်တမ်းများ |
| **အပြုအမူဆိုင်ရာ ကျန်းမာရေး** | Agent က တိကျစွာ တုံ့ပြန်သလား။ အဖြေများ အချိန်မီရသလား။ model ကို မှန်ကန်စွာ ခေါ်သုံးနေသလား။ | Application Insights trace များ၊ model ခေါ်ဆိုမှု latency မက်ထရစ်များ၊ အဖြေအရည်အသွေး မှတ်တမ်းများ |

အခြေခံအဆောက်အအုံ ကျန်းမာရေးကို သိပြီးသားဖြစ်သည်- azd app မည်သည့်အမျိုးအစားတွင်မဆို တူညီသည်။ AI workload များကြောင့် အပြုအမူဆိုင်ရာ ကျန်းမာရေးဆိုသည့် အလွှာသစ်တစ်ခု ထပ်တိုးလာသည်။

### AI App များ မျှော်လင့်ထားသလို မလုပ်ဆောင်သည့်အခါ စစ်ဆေးရမည့်နေရာ

သင့် AI အက်ပ်လီကေးရှင်းက မျှော်လင့်ထားသည့်ရလဒ်များ မပေးပါက အယူအဆအရ စစ်ဆေးရန်စာရင်းမှာ အောက်ပါအတိုင်းဖြစ်သည်-

1. **အခြေခံအချက်များမှ စတင်ပါ.** အက်ပ် လည်ပတ်နေသလား။ မှီခိုနေသောဝန်ဆောင်မှုများကို ချိတ်ဆက်နိုင်သလား။ အက်ပ်တစ်ခုခုအတွက် စစ်ဆေးသကဲ့သို့ `azd monitor` နှင့် resource ကျန်းမာရေးအခြေအနေကို စစ်ဆေးပါ။
2. **model ချိတ်ဆက်မှုကို စစ်ဆေးပါ.** သင့်အက်ပ်လီကေးရှင်းက AI model ကို အောင်မြင်စွာ ခေါ်ဆိုနေသလား။ model ခေါ်ဆိုမှု မအောင်မြင်ခြင်း သို့မဟုတ် အချိန်ကုန်ဆုံးခြင်းသည် AI app ပြဿနာများ၏ အဖြစ်အများဆုံး အကြောင်းရင်းဖြစ်ပြီး အက်ပ်လီကေးရှင်းမှတ်တမ်းများတွင် တွေ့ရမည်။
3. **ထည့်သွင်းချက်နှင့် အချက်အလက်အခြေပြုမှုကို လုံခြုံစွာ စစ်ဆေးပါ.** အဖြေမှားယွင်းမှုသည် retrieval၊ ညွှန်ကြားချက်များ၊ model ၏ ကန့်သတ်ချက်များ သို့မဟုတ် tool လုပ်ဆောင်မှုတို့ကြောင့် ဖြစ်နိုင်သည်။ ဝင်ရောက်ခွင့်ကို ထိန်းချုပ်ထားပြီး အရေးကြီးအချက်အလက်များ ဖယ်ရှားထားသော ရှာဖွေစစ်ဆေးရေးဒေတာကို အသုံးပြုပါ။ ထုတ်လုပ်မှုပတ်ဝန်းကျင်တွင် ခွဲခြားမှုမရှိဘဲ prompt/နှင့် အဖြေမှတ်တမ်းတင်ခြင်းကို မဖွင့်ပါနှင့်။
4. **အဖြေပြန်ချိန်ကို စစ်ဆေးပါ.** AI model ခေါ်ဆိုမှုများသည် ပုံမှန် API ခေါ်ဆိုမှုများထက် နှေးသည်။ သင့်အက်ပ် နှေးကွေးနေပါက model အဖြေပြန်ချိန် မြင့်တက်လာသလား စစ်ဆေးပါ- ထိုသို့ဖြစ်ခြင်းသည် throttling၊ စွမ်းဆောင်ရည်ကန့်သတ်ချက်များ သို့မဟုတ် region အဆင့် ကျပ်တည်းမှုကို ညွှန်ပြနိုင်သည်။
5. **ကုန်ကျစရိတ်ဆိုင်ရာ အချက်ပြမှုများကို စောင့်ကြည့်ပါ.** token အသုံးပြုမှု သို့မဟုတ် API ခေါ်ဆိုမှုများ ရုတ်တရက် မမျှော်လင့်ဘဲ မြင့်တက်ခြင်းသည် loop၊ prompt ကို မှားယွင်းစွာ ပြင်ဆင်ထားခြင်း သို့မဟုတ် အလွန်အကျွံ ပြန်လည်ကြိုးစားခြင်းတို့ကို ညွှန်ပြနိုင်သည်။

စောင့်ကြည့်လေ့လာရေးကိရိယာများကို ချက်ချင်း ကျွမ်းကျင်ရန် မလိုပါ။ အရေးကြီးသည်မှာ AI အက်ပ်လီကေးရှင်းများတွင် စောင့်ကြည့်ရမည့် အပြုအမူဆိုင်ရာ အလွှာတစ်ခု ထပ်ရှိကြောင်းနှင့် azd ၏ ပါဝင်ပြီးသား စောင့်ကြည့်မှုက (`azd monitor`) အလွှာနှစ်ခုစလုံးကို စုံစမ်းစစ်ဆေးရန် အစပြုရာနေရာတစ်ခု ပေးကြောင်း သိထားရန်ဖြစ်သည်။

---

## လုံခြုံရေးဆိုင်ရာ အကောင်းဆုံး လုပ်ထုံးလုပ်နည်းများ

### ၁။ Zero-Trust လုံခြုံရေးပုံစံ

**အကောင်အထည်ဖော်ရေး မဟာဗျူဟာ**:
- စစ်မှန်ကြောင်း အတည်ပြုခြင်းမရှိဘဲ service အချင်းချင်း ဆက်သွယ်မှု မပြုရ
- API ခေါ်ဆိုမှုအားလုံးတွင် managed identity များကို အသုံးပြုပါ
- private endpoint များဖြင့် network ကို သီးခြားခွဲထားပါ
- အနည်းဆုံးလိုအပ်သော ခွင့်ပြုချက်များကိုသာ ပေးပါ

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

### ၂။ Secret များကို လုံခြုံစွာ စီမံခန့်ခွဲခြင်း

**Key Vault ပေါင်းစည်းမှုပုံစံ**:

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

runtime identity ကို သတ်မှတ်ပါ `Key Vault Secrets User` သင့်လျော်သော scope တွင် သတ်မှတ်ပြီး host နှင့် ချိတ်ဆက်ပါ။ `enableRbacAuthorization` တစ်ခုတည်းဖြင့် ဝင်ရောက်ခွင့် မရပါ။ OpenAI အတွက် managed identity authentication ကို ဦးစားပေးအသုံးပြုပါ၊ `disableLocalAuth: true`နှင့်အတူ။ ရွေးချယ်နိုင်သော key secret သည် key ဖွင့်ထားရန် တမင်ရွေးချယ်ထားသော account အတွက်သာ သင့်တော်ပြီး provisioning principal တွင်လည်း secret ရေးသားခွင့် ရှိရမည်။

### ၃။ Network လုံခြုံရေး

**Private Endpoint ကို ပြင်ဆင်သတ်မှတ်ခြင်း**:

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

Private endpoint များအတွက် private DNS zone group များလည်း လိုအပ်သည်။/VNet link များနှင့် အက်ပ်လီကေးရှင်း၏ VNet ပေါင်းစည်းမှုတို့လည်း လိုအပ်သည်။ ၎င်းတို့က အများပြည်သူသုံး ဝင်ရောက်ခွင့်ကို အလိုအလျောက် ပိတ်မပေးပါ- private ချိတ်ဆက်မှုနှင့် deployment ဝင်ရောက်ခွင့်ကို အတည်ပြုပြီးနောက် AI account ၏ အများပြည်သူသုံး network access ကို ကိုယ်တိုင်ပိတ်ပါ။

## စွမ်းဆောင်ရည်နှင့် ချဲ့ထွင်နိုင်မှု

### ၁။ အလိုအလျောက် ချဲ့ထွင်ရေး မဟာဗျူဟာများ

**Container Apps ကို အလိုအလျောက် ချဲ့ထွင်ခြင်း**:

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

### ၂။ Cache အသုံးပြုမှု မဟာဗျူဟာများ

**AI အဖြေများအတွက် Redis Cache**:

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

Azure Cache for Redis Basic/Standard/Premium သည် [အနားပေးဖျက်သိမ်းမည့် လမ်းကြောင်းပေါ်တွင် ရှိသည်။](https://learn.microsoft.com/azure/azure-cache-for-redis/retirement-faq)အစား ဒီဇိုင်းအသစ်များတွင် Azure Managed Redis နှင့် ၎င်း၏ မှတ်တမ်းတင်ထားသော SKU၊ identity နှင့် TLS configuration ကို အသုံးပြုပါ။ ဤဟောင်းနွမ်းနေသော resource ကို ကူးယူပြီး ထုတ်လုပ်မှုစနစ်အသစ်တွင် မသုံးပါနှင့်။ connection-string လိုင်းသည် အလုပ်မလုပ်သည့် placeholder သာဖြစ်ပြီး credential မဟုတ်ပါ။ cache key များကို ခွင့်ပြုချက်၊ model/ညွှန်ကြားချက်များနှင့် retrieval ဗားရှင်းအလိုက် ခွဲခြားပြီး သက်တမ်းကုန်ဆုံးချိန် သတ်မှတ်ပါ။ query တစ်ခုတည်းအပေါ် အခြေခံသည့် cache ကို မျှဝေသုံးပါက အခြားအသုံးပြုသူ၏ ဒေတာကို ဖော်ထုတ်မိနိုင်သည်။

### ၃။ Load Balancing နှင့် Traffic စီမံခန့်ခွဲမှု

**WAF ပါဝင်သော Application Gateway**:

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

ဤသည်မှာ gateway resource ၏ တစ်စိတ်တစ်ပိုင်းသာဖြစ်သည်။ တကယ့် deployment တွင် gateway subnet၊/IP configuration၊ frontend IP နှင့် port များ၊ TLS listener များ/certificate များ၊ backend HTTP setting များ/probe များ၊ routing rule နှင့် ဦးစားပေးအစီအစဉ်များ၊ စိစစ်ပြင်ဆင်ထားသော WAF policy တို့လည်း လိုအပ်သည်။ TLS hostname/SNI နှင့် authentication တို့သည် Container App backend နှင့် ကိုက်ညီရမည်။

## 💰 ကုန်ကျစရိတ် ပိုမိုကောင်းမွန်အောင် ပြုလုပ်ခြင်း

### ၁။ Resource အရွယ်အစားကို သင့်တော်အောင် ရွေးချယ်ခြင်း

**ပတ်ဝန်းကျင်အလိုက် သီးခြားပြင်ဆင်သတ်မှတ်မှုများ**:

ဤအမည်များသည် **နမူနာ custom-template input များ**, ဖြစ်ပြီး အလိုအလျောက် AZD setting များ မဟုတ်ပါ။ တစ်ခုချင်းစီကို အရင် `infra/main.parameters.json`/Bicep နှင့် host configuration ထဲသို့ ချိတ်ဆက်သတ်မှတ်ပါ။ ဥပမာ RAG နမူနာတွင် `AZURE_SEARCH_SERVICE_SKU` နှင့် `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY`တို့ကို အသုံးပြုပြီး အောက်ပါ ယေဘုယျအမည်များကို မသုံးပါ။ Container Apps memory အတွက် resource တွင် အမှန်တကယ် အသုံးပြုမည့် `1Gi` ကဲ့သို့ ပံ့ပိုးထားသော unit ကို သတ်မှတ်ပါ။ အခြေခံအဆောက်အအုံ ပြောင်းလဲမှုများကို `azd up` သို့မဟုတ် `azd provision`; `azd deploy` တစ်ခုတည်းဖြင့် Bicep ပြောင်းလဲမှုများကို အသုံးချမပေးနိုင်ပါ။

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

### ၂။ ကုန်ကျစရိတ် စောင့်ကြည့်ခြင်းနှင့် ဘတ်ဂျက်များ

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

နမူနာလက်ခံသူများကို အစားထိုးပြီး scope/ခွင့်ပြုချက်များကို စစ်ဆေးပါ။ ဘတ်ဂျက်သတိပေးချက်များသည် နောက်ကျမှ ရရှိသော billing ဒေတာကို အသုံးပြုပြီး အသုံးစရိတ်အများဆုံးကန့်သတ်ချက်ကို မချမှတ်ပေးပါ။

### ၃။ Token အသုံးပြုမှုကို အကောင်းဆုံးဖြစ်အောင် ပြုလုပ်ခြင်း

**OpenAI ကုန်ကျစရိတ် စီမံခန့်ခွဲမှု**:

ဤသည်မှာ UI preview အတွက် စာလုံးအရေအတွက်အခြေခံ ခန့်မှန်းနည်းသာဖြစ်ပြီး **မဟုတ်ပါ** model ၏ token-limit ကို စစ်ဆေးပေးသည့် validator မဟုတ်ပါ။ ထုတ်လုပ်မှုပတ်ဝန်းကျင်ရှိ ကုဒ်တွင် အသုံးပြုထားသော model နှင့်ကိုက်ညီသည့် tokenizer ကို သုံးပြီး system ညွှန်ကြားချက်များ၊ tool schema များ၊ မှတ်တမ်းအဟောင်းများနှင့် output အတွက် ခွဲဝေထားသော token ပမာဏတို့ကို ထည့်သွင်းတွက်ချက်ရမည်။ အသုံးပြုသူထည့်သွင်းသည့် မက်ဆေ့ချ် အရွယ်အစားလွန်နေပါက တိတ်တဆိတ် ဖြတ်တောက်မည့်အစား ပယ်ချပါ။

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

## စောင့်ကြည့်ခြင်းနှင့် မြင်သာစေခြင်း

### ၁။ ပြည့်စုံသော Application Insights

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

### ၂။ AI အတွက် သီးသန့် စောင့်ကြည့်ခြင်း

**AI မက်ထရစ်များအတွက် စိတ်ကြိုက် Dashboard များ**:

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

ဤ JSON သည် အက်ပ်လီကေးရှင်းက သတ်မှတ်ထားသော ပုံကြမ်းသာဖြစ်ပြီး Azure portal ထဲသို့ တင်သွင်းအသုံးပြုနိုင်သည့် dashboard schema မဟုတ်ပါ။ token/ကုန်ကျစရိတ်ဆိုင်ရာ query များအတွက် သင့်အက်ပ်က အတိအကျတူညီသော custom metric များကို ထုတ်ပေးရန် လိုအပ်သည်။ AZD က ၎င်းတို့ကို ဖန်တီးပေးခြင်း မဟုတ်ပါ။ အမှန်တကယ် အသုံးပြုမည့် model endpoint/span အမည်များအလိုက် dependency filter များကို ပြင်ဆင်ပါ။

### ၃။ ကျန်းမာရေးစစ်ဆေးမှုများနှင့် အွန်လိုင်းရှိမှုကို စောင့်ကြည့်ခြင်း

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

## ဘေးအန္တရာယ်မှ ပြန်လည်ထူထောင်ခြင်းနှင့် အချိန်ပြည့်ရရှိနိုင်မှု

အထက်ပါ စမ်းသပ်မှုတွင် ရှိပြီးသား App Service `webApp` နှင့် Application Insights resource များ ရှိသည်ဟု ယူဆထားသည်။ ပုံမှန် availability test များအတွက် ကုန်ကျစရိတ်ရှိပြီး ချိတ်ဆက်နိုင်သော endpoint လိုအပ်သည်။ private-only app များတွင် သင့်လျော်သော private monitoring ဒီဇိုင်း လိုအပ်သည်။ URL ping test များကို ဖျက်သိမ်းရန် စီစဉ်ထားသည်။ ၎င်းတို့အစား [ပုံမှန် availability test များ](https://learn.microsoft.com/azure/azure-monitor/app/availability).

### ၁။ Region များစွာသို့ ဖြန့်ချိခြင်း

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

ပတ်ဝန်းကျင် variable များက resource တည်နေရာကို ရွေးချယ်ပေးခြင်း မရှိပါ။ IaC သည် မတူညီသော region များတွင် host များကို သီးခြားစီ ဖန်တီးပြီး service တစ်ခုစီကို `resourceName` သို့မဟုတ် `azd-service-name` tag များဖြင့် ချိတ်ဆက်ပေးရမည်။ Traffic Manager နမူနာသည် Container Apps ကြေညာချက်များအတွက် routing မဟုတ်ဘဲ **သီးခြား App Service topology** (`primaryAppService`/`secondaryAppService`)တစ်ခုဖြစ်သည်။ Container Apps အတွက် သင့်လျော်စွာ ပြင်ဆင်ထားသော ပြင်ပ endpoint/front door၊ TLS/စိတ်ကြိုက် domain routing နှင့် ကျန်းမာရေးစစ်ဆေးသည့် probe များ လိုအပ်သည်။

### ၂။ ဒေတာ အရန်သိမ်းခြင်းနှင့် ပြန်လည်ရယူခြင်း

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

vault တစ်ခုတည်းရှိရုံဖြင့် မည်သည့်အရာကိုမျှ အရန်သိမ်းမပေးပါ။ အောက်ပါတို့ကို အသုံးပြုပြီး **လုပ်ငန်းဝန်အလိုက် ပံ့ပိုးထားသော policy နှင့် backup instance**, မူရင်းအရင်းအမြစ် ခွင့်ပြုချက်များ၊ သိမ်းဆည်းထားမည့်ကာလနှင့် ပြန်လည်ရယူမှု စမ်းသပ်ချက်များကို [Azure Backup ပံ့ပိုးမှုဇယားများ](https://learn.microsoft.com/azure/backup/backup-support-matrix)ဖြင့် ပြင်ဆင်သတ်မှတ်ပါ။ Azure OpenAI တွင် လက်ခံထားသော model deployment များအတွက် ယေဘုယျသုံး Azure Backup policy မရှိပါ။ အခြေခံအဆောက်အအုံနှင့်/model deployment သတ်မှတ်ချက်များကို source control တွင် ထားပါ။ တင်ထားသော စာရွက်စာတမ်းများ၊ အက်ပ်လီကေးရှင်းဒေတာနှင့် fine-tuning အတွက် ဖန်တီးထားသော artifact များကို သက်ဆိုင်ရာ အရန်သိမ်းပေးသည့် service က ပံ့ပိုးထားသော/export လုပ်ဆောင်ချက်များဖြင့် ကာကွယ်ပါ။ RPO/နှင့် RTO ကို ရှင်းလင်းသတ်မှတ်ပြီး စမ်းသပ်ပါ။

## DevOps နှင့် CI/CD ပေါင်းစည်းမှု

### ၁။ GitHub Actions Workflow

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

ဤသည်မှာ workflow ၏ **စမ်းသပ်မှုအတွက်သာဖြစ်သော အပိုင်း** ဖြစ်ပြီး သင် ဖန်တီးထားပြီးဖြစ်သော `requirements.txt`, `tests/`နှင့် ဘေးကင်းရေး script နှစ်ခု ရှိသည်ဟု ယူဆထားသည်။ OIDC ဖြင့် authentication လုပ်သော provisioning/deployment job များကို [CI/CD Pipeline ဖွဲ့စည်းသတ်မှတ်မှု](#cicd-pipeline-configuration)မှ ထည့်ပါ။ `needs: test`ယုံကြည်စိတ်ချရသော push/နှင့် manual trigger တစ်ခု၊ ကာကွယ်ထားသော GitHub environment များကိုပါ သတ်မှတ်ပါ။ cloud credential များအသုံးပြုပြီး ယုံကြည်မရသော pull request ကုဒ်ကို deployment မလုပ်ပါနှင့်။ အသစ်စတင်ထားသော runner တွင် ရွေးချယ်ထားသည့် local AZD environment မရှိပါ။ environment/နှင့် subscription/တည်နေရာ input များကို ပေးပြီး `azd auth login`ကို အသုံးပြုပါ၊ `azure/login`.

### ၂။ အခြေခံအဆောက်အအုံကို အတည်ပြုခြင်း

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

မျှော်မှန်းရလဒ်- လိုအပ်သော type အားလုံး ရှိနေပြီး အမည်ပေးထားသော model deployment ကို စီစဉ်ပြီးဖြစ်မှသာ exit code သုညနှင့် ပြီးဆုံးကြောင်း မက်ဆေ့ချ် ရရှိမည်။ ဤစစ်ဆေးမှုတွင် resource စာရင်း/နှင့် provisioning အခြေအနေတို့ကို စစ်ဆေးသော်လည်း **မဟုတ်ပါ** resource ကျန်းမာရေး၊ topology အတိအကျ၊ RBAC၊ network ချိတ်ဆက်နိုင်မှု သို့မဟုတ် model အပြုအမူကို စစ်ဆေးခြင်း။ မိမိဗိသုကာနှင့် ကိုက်ညီစေရန် မျှော်မှန်းထားသည့် type များကို ပြင်ဆင်ပြီးနောက် authentication ပြုလုပ်ထားသော အက်ပ်အသင့်ဖြစ်မှု စမ်းသပ်ချက်ကို သီးခြားလုပ်ဆောင်ပါ။

## ထုတ်လုပ်မှုပတ်ဝန်းကျင် အဆင်သင့်ဖြစ်မှု စစ်ဆေးရန်စာရင်း

### လုံခြုံရေး ✅
- [ ] ဝန်ဆောင်မှုအားလုံးတွင် managed identity များ အသုံးပြုထားသည်
- [ ] Secret များကို Key Vault တွင် သိမ်းဆည်းထားသည်
- [ ] Private endpoint များကို ပြင်ဆင်သတ်မှတ်ထားသည်
- [ ] Network security group များကို အကောင်အထည်ဖော်ထားသည်
- [ ] အနည်းဆုံးလိုအပ်သော ခွင့်ပြုချက်ဖြင့် RBAC သတ်မှတ်ထားသည်
- [ ] အများပြည်သူသုံး endpoint များတွင် WAF ဖွင့်ထားသည်

### စွမ်းဆောင်ရည် ✅
- [ ] အလိုအလျောက် ချဲ့ထွင်မှုကို ပြင်ဆင်သတ်မှတ်ထားသည်
- [ ] Cache ကို အကောင်အထည်ဖော်ထားသည်
- [ ] Load balancing ကို စီစဉ်ထားသည်
- [ ] တည်ငြိမ်သော အကြောင်းအရာများအတွက် CDN အသုံးပြုထားသည်
- [ ] ဒေတာဘေ့စ်ချိတ်ဆက်မှုများကို စုပေါင်းစီမံထားသည်
- [ ] Token အသုံးပြုမှုကို အကောင်းဆုံးဖြစ်အောင် ပြုလုပ်ထားသည်

### စောင့်ကြည့်မှု ✅
- [ ] Application Insights ကို ပြင်ဆင်သတ်မှတ်ထားသည်
- [ ] Custom metric များကို သတ်မှတ်ထားသည်
- [ ] သတိပေးစည်းမျဉ်းများကို စီစဉ်ထားသည်
- [ ] Dashboard ဖန်တီးထားသည်
- [ ] ကျန်းမာရေးစစ်ဆေးမှုများကို အကောင်အထည်ဖော်ထားသည်
- [ ] မှတ်တမ်းများ သိမ်းဆည်းထားမည့်ကာလဆိုင်ရာ policy များ

### ယုံကြည်စိတ်ချရမှု ✅
- [ ] Region များစွာသို့ ဖြန့်ချိထားသည်
- [ ] အရန်သိမ်းခြင်းနှင့် ပြန်လည်ရယူခြင်းအစီအစဉ် ရှိသည်
- [ ] Circuit breaker များကို အကောင်အထည်ဖော်ထားသည်
- [ ] ပြန်လည်ကြိုးစားမှု policy များကို ပြင်ဆင်သတ်မှတ်ထားသည်
- [ ] လုပ်ဆောင်ချက်များကို အဆင့်ဆင့် လျှော့ချလုပ်ဆောင်နိုင်သည်
- [ ] ကျန်းမာရေးစစ်ဆေးသည့် endpoint များ

### ကုန်ကျစရိတ် စီမံခန့်ခွဲမှု ✅
- [ ] ဘတ်ဂျက်သတိပေးချက်များကို ပြင်ဆင်သတ်မှတ်ထားသည်
- [ ] Resource အရွယ်အစားကို သင့်တော်အောင် ရွေးချယ်ထားသည်
- [ ] Dev/နှင့် test လျှော့စျေးများကို အသုံးချထားသည်
- [ ] Reserved instance များ ဝယ်ယူထားသည်
- [ ] ကုန်ကျစရိတ် စောင့်ကြည့်ရေး dashboard
- [ ] ကုန်ကျစရိတ်ကို ပုံမှန်ပြန်လည်သုံးသပ်သည်

### စည်းမျဉ်းလိုက်နာမှု ✅
- [ ] ဒေတာတည်နေရာဆိုင်ရာ လိုအပ်ချက်များကို ဖြည့်ဆည်းထားသည်
- [ ] Audit မှတ်တမ်းတင်ခြင်းကို ဖွင့်ထားသည်
- [ ] စည်းမျဉ်းလိုက်နာမှု policy များကို အသုံးချထားသည်
- [ ] လုံခြုံရေးအခြေခံစံနှုန်းများကို အကောင်အထည်ဖော်ထားသည်
- [ ] လုံခြုံရေးဆိုင်ရာ အကဲဖြတ်မှုများကို ပုံမှန်ပြုလုပ်သည်
- [ ] ဖြစ်ရပ်တုံ့ပြန်ရေးအစီအစဉ် ရှိသည်

## စွမ်းဆောင်ရည် စံနှုန်းများ

### ထုတ်လုပ်မှုပတ်ဝန်းကျင်အတွက် နမူနာပစ်မှတ်များ

ဤအရာများသည် သဘောတူညှိနှိုင်းပြီး load test လုပ်ရန် နမူနာ SLO များသာဖြစ်ပြီး တိုင်းတာထားသော စံနှုန်း သို့မဟုတ် အာမခံချက် မဟုတ်ပါ။ တုံ့ပြန်ချိန်သည် model/၏ output အရှည်အပေါ် မူတည်ပြီး လစဉ် token အသုံးစရိတ်သည် token အရေအတွက်တစ်ခုတည်းမဟုတ်ဘဲ အသုံးပြုမှုပမာဏနှင့် ဈေးနှုန်းများအပေါ် မူတည်သည်။

| မက်ထရစ် | ပစ်မှတ် | စောင့်ကြည့်ခြင်း |
|--------|--------|------------|
| **တုံ့ပြန်ချိန်** | < ၂ စက္ကန့် | Application Insights |
| **ရရှိနိုင်မှု** | 99.9% | အွန်လိုင်းရှိမှု စောင့်ကြည့်ခြင်း |
| **အမှားဖြစ်နှုန်း** | < 0.1% | အက်ပ်လီကေးရှင်းမှတ်တမ်းများ |
| **Model အသုံးစရိတ်** | < $500/လ (နမူနာဘတ်ဂျက်) | ကုန်ကျစရိတ် စီမံခန့်ခွဲမှု |
| **တစ်ပြိုင်နက် အသုံးပြုသူများ** | 1000+ | Load testing |
| **ပြန်လည်ရယူချိန်** | < ၁ နာရီ | ဘေးအန္တရာယ်မှ ပြန်လည်ရယူခြင်း စမ်းသပ်မှုများ |

### ဝန်တင်စမ်းသပ်ခြင်း

အောက်ပါသည် ဝန်တင်စမ်းသပ်မှု script အတွက် interface အကြမ်းဖျင်းဖြစ်သည် **သင်ကိုယ်တိုင် အကောင်အထည်ဖော်ရမည်**; ဤ repository တွင် မပါဝင်ပါ `scripts/load_test.py`. သင်ရွေးချယ်ထားသော ဝန်တင်စမ်းသပ်ကိရိယာတွင် မလုပ်ဆောင်မီ request payload များ၊ authentication၊ ကိုယ်စားပြု workload များ၊ percentile latency/နှင့် error assertion များ၊ အသုံးစရိတ်ကန့်သတ်ချက်တို့ကို သတ်မှတ်ပါ-

```bash
# Load testing script for AI applications
python scripts/load_test.py \
  --endpoint https://your-ai-app.azurewebsites.net \
  --concurrent-users 100 \
  --duration 300 \
  --ramp-up 60
```

## 🤝 အသိုင်းအဝိုင်း၏ အကောင်းဆုံး လုပ်ထုံးလုပ်နည်းများ

Microsoft Foundry Discord အသိုင်းအဝိုင်းထံမှ တုံ့ပြန်ချက်များအပေါ် အခြေခံထားသည်-

### အသိုင်းအဝိုင်းမှ အကြံပြုချက်များ-

1. **အနည်းငယ်မှ စတင်၍ တဖြည်းဖြည်း တိုးချဲ့ပါ**: အခြေခံ SKU များဖြင့် စတင်ပြီး အမှန်တကယ်အသုံးပြုမှုအပေါ် မူတည်၍ တိုးချဲ့ပါ
2. **အရာအားလုံးကို စောင့်ကြည့်ပါ**: ပထမနေ့ကတည်းက ပြည့်စုံသော စောင့်ကြည့်မှုကို စနစ်ထည့်သွင်းပါ
3. **လုံခြုံရေးကို အလိုအလျောက်လုပ်ဆောင်ပါ**: လုံခြုံရေးကို တစ်သမတ်တည်းဖြစ်စေရန် infrastructure as code ကို အသုံးပြုပါ
4. **သေချာစွာ စမ်းသပ်ပါ**: သင့် pipeline တွင် AI အထူးပြုစမ်းသပ်မှုများ ထည့်သွင်းပါ
5. **ကုန်ကျစရိတ်အတွက် ကြိုတင်စီစဉ်ပါ**: token အသုံးပြုမှုကို စောင့်ကြည့်ပြီး ဘတ်ဂျက်သတိပေးချက်များကို စောစီးစွာ သတ်မှတ်ပါ

### ရှောင်ရှားရမည့် အဖြစ်များသော အမှားများ-

- ❌ API key များကို code ထဲတွင် တိုက်ရိုက်ထည့်ခြင်း
- ❌ သင့်လျော်သော စောင့်ကြည့်မှုကို စနစ်ထည့်သွင်းရန် ပျက်ကွက်ခြင်း
- ❌ ကုန်ကျစရိတ် ပိုမိုကောင်းမွန်အောင်ပြုလုပ်ခြင်းကို လျစ်လျူရှုခြင်း
- ❌ ချို့ယွင်းမှုဖြစ်နိုင်သည့် အခြေအနေများကို မစမ်းသပ်ခြင်း
- ❌ health check များမပါဘဲ deploy လုပ်ခြင်း

## AZD AI CLI command များနှင့် extension များ

AZD တွင် ထုတ်လုပ်မှုပတ်ဝန်းကျင်ရှိ AI workflow များကို လွယ်ကူချောမွေ့စေသည့် AI သီးသန့် command များနှင့် extension များ တိုးပွားလာနေသည်။ ဤကိရိယာများသည် AI workload များအတွက် ဒေသတွင်းဖွံ့ဖြိုးရေးနှင့် ထုတ်လုပ်မှုပတ်ဝန်းကျင်သို့ deploy လုပ်ခြင်းကြားရှိ ကွာဟချက်ကို ဖြည့်ဆည်းပေးသည်။

> **Foundry GA အပ်ဒိတ် (2026-11-09):** ဤ `microsoft.foundry` bundle သည် **1.0 / အထွေထွေရရှိနိုင်မှုအဆင့်သို့** တွင် [၂၀၂၆ ခုနှစ်၊ နိုဝင်ဘာ ၅ ရက်](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)တွင် ရောက်ရှိခဲ့သည်။ ဤ workflow အတွက် **`azd >= 1.37.0`** ကို အသုံးပြုပါ။ ယခင် `azd 1.37.2`၊ agents beta.23 နှင့် evaluations beta.2 တို့၏ သုံးသပ်ချက်ကို လက်ရှိ bundle ဗားရှင်းအဖြစ်မဟုတ်ဘဲ migration မှတ်တမ်းအဖြစ် အောက်တွင် ဆက်လက်ဖော်ပြထားသည်။ ဤသည်မှာ documentation/အရင်းအမြစ်များကို သုံးသပ်ခြင်းသာဖြစ်ပြီး၊ တိုက်ရိုက် deployment ကို အတည်ပြုခြင်း သို့မဟုတ် ရွေးချယ်အသုံးပြုနိုင်သည့် extension၊ API သို့မဟုတ် preview feature အားလုံး GA ဖြစ်ပြီဟု ဆိုလိုခြင်းမဟုတ်ပါ။

### AI အတွက် AZD extension များ

AI သီးသန့်လုပ်ဆောင်နိုင်စွမ်းများ ထည့်သွင်းရန် AZD သည် extension စနစ်ကို အသုံးပြုသည်။ Extension များကို အောက်ပါအတိုင်း ထည့်သွင်းပြီး စီမံခန့်ခွဲပါ-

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

**ရရှိနိုင်သော AI extension များ:**

| Extension | ရည်ရွယ်ချက် | အခြေအနေ |
|-----------|---------|--------|
| `microsoft.foundry` | အောက်တွင်ဖော်ပြထားသော အဓိက extension ခုနစ်ခုကို ထည့်သွင်းပေးသည့် meta-package; ကိုယ်ပိုင် command group မရှိ | GA bundle 1.0 |
| `azure.ai.agents` | `azd ai agent`: agent စနစ်ထည့်သွင်းခြင်း၊ ဒေသတွင်းလုပ်ဆောင်ခြင်းနှင့် လုပ်ငန်းဆောင်ရွက်မှုများ | ပါဝင်သည်; သီးခြားဗားရှင်းသတ်မှတ်ထားသည် |
| `azure.ai.connections` | `azd ai connection`: project ချိတ်ဆက်မှုများ | ပါဝင်သည်; သီးခြားဗားရှင်းသတ်မှတ်ထားသည် |
| `azure.ai.inspector` | `azd ai inspector`: ဒေသတွင်း Agent Inspector UI | ပါဝင်သည်; သီးခြားဗားရှင်းသတ်မှတ်ထားသည် |
| `azure.ai.projects` | `azd ai project`: project အရင်းအမြစ်များနှင့် model deployment များ | ပါဝင်သည်; သီးခြားဗားရှင်းသတ်မှတ်ထားသည် |
| `azure.ai.routines` | `azd ai routine`: အချိန်ဇယားများနှင့် trigger များ | ပါဝင်သည်; သီးခြားဗားရှင်းသတ်မှတ်ထားသည် |
| `azure.ai.skills` | `azd ai skill`: ပြန်လည်အသုံးပြုနိုင်သော အပြုအမူဆိုင်ရာ လမ်းညွှန်ချက်များ | ပါဝင်သည်; သီးခြားဗားရှင်းသတ်မှတ်ထားသည် |
| `azure.ai.toolboxes` | `azd ai toolbox`: ဗားရှင်းသတ်မှတ်ထားသော tool စုစည်းမှုများ | ပါဝင်သည်; သီးခြားဗားရှင်းသတ်မှတ်ထားသည် |
| `azure.ai.evaluations` | အကဲဖြတ်မှု dataset များ၊ evaluator များ၊ eval group များနှင့် run များ | သီးခြားထည့်သွင်းရမည်/ဖြန့်ချိမှု |
| `azure.ai.dataset` | Dataset မှတ်ပုံတင်ခြင်းနှင့် ဗားရှင်းသတ်မှတ်ခြင်း | သီးခြားထည့်သွင်းရမည်/ဖြန့်ချိမှု |
| `azure.ai.finetune` | Foundry model ကို fine-tune လုပ်ခြင်း | သီးခြားထည့်သွင်းရမည်/ဖြန့်ချိမှု |
| `azure.ai.models` | Foundry custom model များ | သီးခြားထည့်သွင်းရမည်/ဖြန့်ချိမှု |

တစ်ခုချင်းစီ `azure.ai.agents` ကို ထည့်သွင်းခြင်းကို ဆက်လက်ပံ့ပိုးထားပြီး ၎င်းတို့၏ လိုအပ်သော dependency များကိုလည်း ထည့်သွင်းပေးသည်; ဤသင်တန်း၏ GA workflow အတွက် မူလရွေးချယ်စရာမှာ bundle ဖြစ်သည်။ Bundle ၏ GA အခြေအနေသည် ၎င်းတွင်ပါဝင်သည့် အစိတ်အပိုင်းများ၏ ရွေးချယ်နိုင်သော feature များကို အားလုံးဖြန့်ချိပြီးဖြစ်သည်ဟု အာမခံခြင်းမဟုတ်ပါ။ ကြည့်ရန် [extension များ ထုပ်ပိုးခြင်းနှင့် အတည်ပြုခြင်း](https://learn.microsoft.com/azure/foundry/agents/how-to/install-cli-foundry-extensions) နှင့် အသုံးမပြုမီ ထည့်သွင်းထားသော command များ၏ အကူအညီကို စစ်ဆေးပါ။

> ပထမဆုံး အဓိက CLI ကို `azd update` သို့မဟုတ် သင့်လျော်သော [တပ်ဆင်မှု/အပ်ဒိတ်နည်းလမ်း](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)ဖြင့် အဆင့်မြှင့်ပြီးနောက် `azd ext upgrade microsoft.foundry`ကို လုပ်ဆောင်ပါ။ သီးခြားထည့်သွင်းထားသော evaluations များကို လိုအပ်သလို `azd ext upgrade azure.ai.evaluations`ဖြင့် သီးခြားအပ်ဒိတ်လုပ်ပါ။ အဓိက `azd upgrade` command မရှိပါ။ ထုတ်လုပ်မှုပတ်ဝန်းကျင်ရှိ automation တွင် သီးခြားဗားရှင်းသတ်မှတ်ထားသော extension များကို မှတ်တမ်းတင်ပြီး ပြန်လည်သုံးသပ်ပါ; အဆင့်မြှင့်ခြင်းသည် ယခင် configuration ကို အလိုအလျောက် ပြောင်းရွှေ့ပေးမည်မဟုတ်ပါ။

### မကြာသေးမီက ထွက်ရှိမှု အပြောင်းအလဲများနှင့် ပြင်ဆင်ချက်များ

| ထွက်ရှိမှု | ဤသင်တန်းအတွက် ပြောင်းလဲသည့်အချက်များ |
|---------|------------------------------|
| `microsoft.foundry` 1.0 GA (2026-11-05) | extension ခုနစ်ခုပါ bundle ကို မူလရွေးချယ်စရာအဖြစ် အသုံးပြုပါ၊ agent/deployment ဆက်တင်များကို `azure.yaml`တွင် ထားပါ၊ Agent Inspector ဖြင့် ဒေသတွင်းစမ်းသပ်ပြီး အဝေးရှိ Foundry build အတွက် code ကို upload လုပ်ပါ။ Evaluations များကို သီးခြားထည့်သွင်းပြီး CI runner များတွင် လိုအပ်သော extension များကို ထပ်မံထည့်သွင်းပါ။ |
| `azd 1.37.0` | တည်ငြိမ်သော deployment-preview API များကို ထည့်သွင်းပြီး extension ပြင်ဆင်မှုများက သက်ဆိုင်မှုမရှိသော `azure.yaml` ဆက်တင်များကို ပြန်ရေးသည့် ပြဿနာကို ပြင်ဆင်သည်။ |
| `azd 1.37.1` | extension များတစ်လျှောက် Ctrl+C ကို မှန်ကန်စွာ လက်ဆင့်ကမ်းပေးပြီး ပယ်ဖျက်မှု/ကြောင့် ဖြစ်ပေါ်သော timeout များကို အထွေထွေချို့ယွင်းမှုများနှင့် ခွဲခြားပြသည်။ |
| `azd 1.37.2` | provisioning အတည်ပြုခြင်းကို ပိုမိုကောင်းမွန်စေသည်- အရေးကြီးသတိပေးချက်များတွင် မူလအားဖြင့် **မလုပ်ပါ**, ဟု သတ်မှတ်ထားပြီး၊ အတည်ပြုချက်မရပါက လူမပါဘဲလုပ်ဆောင်သည့် run များတွင် မအောင်မြင်စေသည်။ ထို့အပြင် ပယ်ဖျက်သည့်အခါ provision ပြီးနောက် hook များကို ကျော်သွားသည်။ Deployment Stacks deny list များတွင် environment တန်ဖိုးများ မဖြေရှင်းနိုင်သည့် alpha feature ဖွင့်ထားစဉ်ဖြစ်ပွားသော ပြဿနာကိုလည်း ပြင်ဆင်သည်။ |
| Agents `beta.22` | evaluation ကို `azd ai eval`သို့ ပြောင်းရွှေ့ပြီး optimization ကို GA v1 API သို့ ပြောင်းလဲကာ အများကိန်းဖြင့် `toolboxes`လိုအပ်စေသည်။ managed-harness၊ voice နှင့် အချိန်ကြာမြင့်စွာလုပ်ဆောင်သည့် preview opt-in များကိုလည်း သီးခြားခွဲထားသည်။ environment အလိုက် model ရွေးချယ်ခြင်းနှင့် toolbox authentication ဆိုင်ရာ ပြဿနာများကို ပြင်ဆင်သည်။ |
| Agents `beta.23` | ကို ဖော်ပြပေးသည်; A2A 0.3 answer output၊ မမှန်ကန်သော prompt-agent path `init --harness`များ၊ infrastructure layer များအကြားရှိ module များ၊ activation-timeout ရှာဖွေစစ်ဆေးမှုများနှင့် developer RBAC သတိပေးချက်များကို ဆက်လက်ထိန်းသိမ်းထားသည့် ပြဿနာများကို ပြင်ဆင်သည်။/။ |
| Evaluations `beta.2` | camelCase evaluation configuration ကို လိုအပ်စေပြီး static/simulated conversation ဖန်တီးခြင်းနှင့် ဒေသတွင်းဖိုင်ကို အတိအလင်း source အဖြစ်သတ်မှတ်ခြင်းတို့ကို ထည့်သွင်းသည်။ ထို့အပြင် dataset identity/ဗားရှင်းကို ကိုင်တွယ်ပုံ၊ quality-gate အရေအတွက်နှင့် မအောင်မြင်သော run များ၏ ရှာဖွေစစ်ဆေးမှုဆိုင်ရာ ပြဿနာများကို ပြင်ဆင်သည်။ |

agent activation timeout ဖြစ်ခြင်းသည် deployment မအောင်မြင်ကြောင်း **မ** သက်သေပြပါ။ ထပ်မံကြိုးစားမီ ကြိုးစားခဲ့သည့် ဗားရှင်းနှင့် ၎င်း၏အခြေအနေကို စစ်ဆေးပါ။ provisioning အောင်မြင်သော်လည်း developer RBAC သတိပေးချက်များ ဆက်ရှိနေနိုင်သည်; ထို developer အဖြစ် အသုံးမပြုမီ ပျောက်ဆုံးနေသော access ကို ဖြေရှင်းပါ။

အထက်ပါ beta အတန်းများသည် ယခင်ပြင်ဆင်ချက်များနှင့် migration နယ်နိမိတ်များကို ဖော်ပြခြင်းသာဖြစ်ပြီး၊ project အသစ်များကို ထိုဗားရှင်းများတွင် မဖြစ်မနေ ချိတ်ထားရန်ဆိုလိုခြင်းမဟုတ်ပါ။

ရင်းမြစ်များ- [Foundry GA ကြေညာချက်](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/), [AZD ထွက်ရှိမှုများ](https://github.com/Azure/azure-dev/releases), [agents beta.23 ထွက်ရှိမှု](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.23), [agents beta.22 migration](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.22)နှင့် [evaluations beta.2 ထွက်ရှိမှု](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-evaluations_1.0.0-beta.2).

**bundle တွင် ပါဝင်သော `skills` နှင့် `connections` extension များသည် ဘာတွေလဲ?**

၎င်းတို့ကို အဓိက bundle နှင့်အတူ ထည့်သွင်းထားသော်လည်း ရည်ရွယ်ချက်ချင်း မတူညီပါ-

- **`azure.ai.skills`** — **skill** သည် agent များအတွက် ပြန်လည်အသုံးပြုနိုင်သော အပြုအမူဆိုင်ရာ လမ်းညွှန်ချက်များကို စုစည်းထားသည်။ စစ်ဆေးအတည်ပြုပြီးသော ညွှန်ကြားချက်များကို ကူးယူမည့်အစား agent များအကြား မျှဝေပါ။ skill တစ်ခုတည်းဖြင့် tool ကို အကောင်အထည်ဖော်ပေးခြင်း သို့မဟုတ် ဒေတာအသုံးပြုခွင့်ပေးခြင်း မရှိပါ; tool လုပ်ဆောင်မှုအတွက် toolbox နှင့် application code ကို အသုံးပြုပါ။
- **`azure.ai.connections`** — **connection** ဆိုသည်မှာ သင့် agent များလိုအပ်သည့် ပြင်ပအရင်းအမြစ်—ဥပမာ ဒေတာရင်းမြစ်တစ်ခု (ဖြစ်သည့် Azure AI Search)၊ tool endpoint သို့မဟုတ် အခြားဝန်ဆောင်မှု—သို့ သင့် Foundry project မှ စီမံခန့်ခွဲထားသော ချိတ်ဆက်မှုဖြစ်သည်။ Connection များက *ဘယ်နေရာမှ* နှင့် *ဘယ်လို* agent များက ဒေတာကို အသုံးပြုသည်ကို တစ်စုတစ်စည်းတည်း စီမံပေးသဖြင့် credential များနှင့် endpoint များကို code အနှံ့ ဖြန့်ထားမည့်အစား စည်းမျဉ်းစည်းကမ်းဖြင့် စီမံနိုင်သော တစ်နေရာတည်းတွင် ထားနိုင်သည်။

သင်၏ ပထမဆုံး agent ကို deploy လုပ်ရန် bundle ပါ စွမ်းရည်အားလုံးကို configure လုပ်ရန် မလိုအပ်ပါ။ agent များအကြား အပြုအမူဆိုင်ရာ လမ်းညွှန်ချက်များ မျှဝေလိုသည့်အခါ skill များကို၊ ပြင်ပအရင်းအမြစ်များ မျှဝေလိုသည့်အခါ connection များကို အသုံးပြုပါ။

### အသုံးပြု၍ Agent Project များ စတင်ပြင်ဆင်ခြင်း `azd ai agent init`

ဤ `azd ai agent init` command သည် Microsoft Foundry agent project အတွက် အခြေခံပုံစံကို ဖန်တီးပေးသည်။ Python 3.13+ နှင့် လက်ရှိ uv ကို အသုံးပြုသည့် လုပ်ဆောင်နိုင်သော code-deployment ဥပမာအတွက် [GA hosted-agent လမ်းညွှန်](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)ကို လိုက်နာပါ။ အောက်ပါ command များသည် ၎င်းအစား **သင့်ကိုယ်ပိုင်** လက်ရှိ `azure.yaml` project template ကို အသုံးပြုခြင်းကို ဥပမာပြထားသည်; အမည်ဖော်ပြထားသော ဒေသတွင်း template ကို ဤသင်တန်းတွင် မပေးထားပါ-

```bash
# Initialize a new agent project from a local project template
azd ai agent init --template ./templates/support-agent/azure.yaml

# Initialize and target a specific Foundry project
azd ai agent init --template ./templates/support-agent/azure.yaml --project-id <foundry-project-id>

# Adopt the template into a different directory
azd ai agent init --template ./templates/support-agent/azure.yaml --src ./agents/my-agent
```

**အရေးကြီးသော flag များ:**

| Flag | ဖော်ပြချက် |
|------|-------------|
| `-t, --template` | ဖိုင်လမ်းကြောင်း သို့မဟုတ် ပံ့ပိုးထားသော GitHub URI ဖြစ်ပြီး `azure.yaml` project document တစ်ခုကို ညွှန်ပြသည် |
| `-p, --project-id` | သင့် azd environment အတွက် ရှိပြီးသား Microsoft Foundry Project ID |
| `-s, --src` | ဖန်တီးထားသော agent များအတွက် source directory သို့မဟုတ် project ကို အသုံးပြုရန် လက်ခံသည့်အခါ target directory |
| `--deploy-mode code` | ဒေသတွင်း container တည်ဆောက်မည့်အစား အဝေးရှိ Foundry build အတွက် source ကို upload လုပ်ပါ |
| `--model-deployment` | စတင်ပြင်ဆင်ချိန်တွင် အမည်ပေးထားသော ရှိပြီးသား model deployment ကို ပြန်လည်အသုံးပြုပါ |
| `--kind` | အမည်ပေးထားသော `hosted`, `prompt`သို့မဟုတ် preview `prompt-voice` agent တစ်ခုကို စတင်ပြင်ဆင်ပါ |
| `--harness` | ရွေးချယ်နိုင်သော execution harness for `--kind prompt`; preview opt-in လိုအပ်သည် |
| `-e, --environment` | အသုံးပြုမည့် azd environment |

`--manifest`/`-m` သည် အသုံးမပြုရန် အကြံပြုထားသော alias ဖြစ်ပြီး `--template`/`-t`နှင့် အစားထိုးထားသည်; flag အမည်ပြောင်းရုံဖြင့် ယခင် manifest ကို လက်ရှိ project document အဖြစ် ပြောင်းမပေးပါ။ `--host containerapp` သည် လက်ရှိ agent-init flag မဟုတ်ပါ။ ပုံမှန် Container Apps application တစ်ခုအတွက် `azd init --template` ကို အသုံးပြုပြီး `host: containerapp`.

ကို ကြေညာထားသော template ကို ရွေးပါ။ `azure.ai.project` service တစ်ခုတည်းသာ အတိအကျပါရှိသည့် project ရှိပြီးသားဖြစ်ပါက `azd ai agent add support-agent --file ./agents/support-agent.yaml` သည် provisioning သို့မဟုတ် deploying မလုပ်ဘဲ တိုက်ရိုက် agent definition တစ်ခုကို ထည့်ပေးခြင်း သို့မဟုတ် အပ်ဒိတ်လုပ်ခြင်းဖြစ်သည်။ Runtime command များသည် ယခင်ပုံစံဖြစ်သော implicit `agent.yaml`/AgentManifest နှင့် nested service `config:` definition များကို လက်မခံပါ; ၎င်းတို့ကို လက်ရှိ `azure.ai.agent` service သို့ ပြောင်းရွှေ့ပါ။ init က `cd` နောက်တစ်ဆင့်ကို ပြသလျှင် `azd up`မလုပ်မီ ၎င်းကို လုပ်ဆောင်ပါ- init သည် သင့် shell ၏ လက်ရှိ directory ကို မပြောင်းပါ။

**ထုတ်လုပ်မှုပတ်ဝန်းကျင်အတွက် အကြံပြုချက်**: ကို အသုံးပြုပါ `--project-id` သင့် agent code နှင့် cloud အရင်းအမြစ်များကို အစကတည်းက ချိတ်ဆက်ထားစေရန် ရှိပြီးသား Foundry project သို့ တိုက်ရိုက်ချိတ်ဆက်ပါ။

#### ရွေးချယ်နိုင်သော Preview Feature များ

Managed harness၊ voice နှင့် ကြာရှည်လုပ်ဆောင်သည့် invocation တို့ကို မူလအားဖြင့် သီးခြားစီ ပိတ်ထားသည်။ လိုအပ်သည့် feature အတွက် သက်ဆိုင်ရာ switch ကိုသာ **shell/CI process ပတ်ဝန်းကျင်တွင်**, နှင့်အတူ မသတ်မှတ်ဘဲ `azd env set`:

| Feature | Process ပတ်ဝန်းကျင် variable |
|---------|------------------------------|
| Managed harness (`init --kind prompt --harness ...`) | `AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` |
| Voice (`init --kind prompt-voice`) | `AZD_ALPHA_ENABLE_AGENTS_VOICE=true` |
| ကြာရှည်လုပ်ဆောင်သည့် invocation | `AZD_ALPHA_ENABLE_AGENTS_LONG_RUNNING=true` |

ဥပမာအားဖြင့် သက်ဆိုင်ရာ command ကို မလုပ်ဆောင်မီ Bash တွင် `export AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` သို့မဟုတ် PowerShell တွင် `$env:AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS = "true"` ကို အသုံးပြုပါ။ Switch တစ်ခုဖွင့်ခြင်းသည် အခြား switch များကို ဖွင့်ပေးခြင်းမဟုတ်ပါ။ Preview switch များနှင့် ကန့်သတ်ချက်အားလုံးအတွက် [ထွက်ရှိထားသော agents README](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/README.md) ကို ကြည့်ပါ။

### Agent Lifecycle ကို စီမံခန့်ခွဲခြင်း

bundle ရှိ `azure.ai.agents` extension သည် ဒေသတွင်းစမ်းသပ်မှုနှင့် deploy လုပ်ထားသော agent များ၏ လုပ်ငန်းဆောင်ရွက်မှုများကို ပံ့ပိုးပေးသည်။ အရည်အသွေးတိုင်းတာရန် `azure.ai.evaluations` ကို သီးခြားထည့်သွင်းပါ-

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

**Lifecycle အကျဉ်းချုပ်:**

| အဆင့် | Command | ထုတ်လုပ်မှုပတ်ဝန်းကျင်တွင် အသုံးပြုပုံ |
|-------|---------|----------------|
| ဒေသတွင်းစမ်းသပ်မှု | `azd ai agent run`, ထို့နောက် `azd ai agent invoke --local "Test prompt"` | deployment မလုပ်မီ request နှင့် response များကို စစ်ဆေးပါ; Azure model ခေါ်ဆိုမှုများအတွက် ကုန်ကျစရိတ် ဆက်လက်ကျသင့်သည် |
| Deploy လုပ်ရန် | `azd deploy` | code mode တွင် upload လုပ်ထားသော source ကို Foundry ၌ အဝေးမှ build လုပ်ပါ |
| စမ်းသပ်ရန် | `azd ai agent invoke` | မထုတ်ပြန်မီ response များကို အတည်ပြုပြီး latency ကို တိုင်းတာပါ |
| ရှာဖွေစစ်ဆေးရန် | `azd ai agent doctor`, `azd ai agent monitor --follow` | စနစ်ထည့်သွင်းမှု/ခွင့်ပြုချက်များကို စစ်ဆေးပြီး agent log များကို stream လုပ်ပါ |
| စစ်ဆေးရန် | `azd ai agent endpoint show` | endpoint authentication ကို ပြန်လည်သုံးသပ်ပါ/config; မကိုက်ညီမှုများကို စောစီးစွာ တွေ့ရှိပါ |
| တိုင်းတာရန် | `azd ai eval init`, `generate`, `run start` | ပြန်လည်လုပ်ဆောင်နိုင်သော evaluation များကို သတ်မှတ်၊ deploy နှင့် လုပ်ဆောင်ပါ |
| တိုးတက်ကောင်းမွန်စေရန် | `azd ai agent optimize --eval <evaluation-name> --optimize-model <optimizer-deployment>` | agent ကို ပိုမိုကောင်းမွန်အောင် ပြုလုပ်ရန် ကိုက်ညီသည့် evaluation ကို ပြန်လည်အသုံးပြုပါ |
| ပြန်လည်ရယူရန် | `azd ai agent code download` | စာရင်းစစ်ရန်အတွက် deploy လုပ်ထားသော source အတိအကျကို ပြန်ရယူပါ/rollback |
| အနားပေးရန် | `azd ai agent delete --force` | agent တစ်ခုနှင့် ၎င်း၏ဗားရှင်းများကို စနစ်တကျ ဖယ်ရှားပါ |

> သင့်ထည့်သွင်းထားသော ဗားရှင်းရှိ command များကို စစ်ဆေးရန် `azd ai agent --help` ကို လုပ်ဆောင်ပါ။ Bundle သည် GA ဖြစ်သော်လည်း သီးခြားကန့်သတ်ထားသော preview feature များကို ဖွင့်ရန် opt-in လုပ်ရသေးသည်။ ရှင်းလင်းဖယ်ရှားမလုပ်မီ agent ဖျက်ခြင်းနှင့် project ဖျက်ခြင်းကို ခွဲခြားသိပါ- `azd down` သည် အသစ်ဖန်တီးထားသော project ၏ resource group ကို ဖျက်သော်လည်း ပြန်လည်အသုံးပြုထားသော project ၏ resource များကို မဖျက်ပါ။ [ရှင်းလင်းဖယ်ရှားရန် လမ်းညွှန်ချက်](../chapter-02-ai-development/microsoft-foundry-integration.md#7-clean-up-deliberately).

`endpoint show` သည် hosted၊ prompt နှင့် voice agent များကို ပံ့ပိုးသော်လည်း endpoint အပ်ဒိတ်များကို hosted agent များအတွက်သာ ပံ့ပိုးသည်; workflow agent များကို မပံ့ပိုးပါ။ အထက်ပါ code download နှင့် hosted-agent အနားပေးခြင်းဥပမာများသည် agent အမျိုးအစားတိုင်းအတွက် ယေဘုယျလုပ်ဆောင်ချက်များ မဟုတ်ပါ။

#### Evaluation Migration နှင့် အရည်အသွေးစစ်ဆေးမှုများ

agents **1.0.0-beta.22 (2026-10-23)**, ယခင် `azd ai agent eval` command များသည် ယခင် evaluation workflow အစား migration လမ်းညွှန်ချက်များကို ပေးသည်။ ယခင် `eval generate --dataset ...` ဥပမာများကို ကူးယူမသုံးပါနှင့်- evaluation ကို ယခုတွင် **`azd ai eval`**.

အစပြုပြီးသော agent ပရောဂျက်တစ်ခုတွင်၊ ဤအရာဖြင့် အထောက်အထားစစ်ဆေးပါ `azd auth login`၊ ရွေးချယ်ထားသော ပတ်ဝန်းကျင်/Foundry ပရောဂျက်ကို အတည်ပြုပြီး ဤအရာကို ထည့်သွင်းပါ `azure.ai.evaluations`။ မော်ဒယ်အခြေပြု အမှတ်ပေးရန် judge model deployment လိုအပ်သည်။ ထုတ်လုပ်ခြင်းနှင့် စကားပြောဆိုမှု ပုံတူဖန်တီးခြင်းတို့အတွက်လည်း သီးခြားမော်ဒယ်များ ရွေးချယ်ရနိုင်ပြီး အပိုကုန်ကျစရိတ်များ ကျနိုင်သည်။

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

GA ကြေညာချက်၏ ဥပမာအတွက်၊ ထုတ်လုပ်စဉ်တွင် **Dataset and evaluator** နှင့် **Turn** ကို ရွေးချယ်ပြီး အစပြုချိန်တွင် စစ်ဆေးပြီးသော ထိုအရာများနှင့် judge model ကို ရွေးချယ်ပါ။ ထုတ်လုပ်ထားသောအရာများ မှတ်ပုံတင်ပြီးဖြစ်သည်ဟု မယူဆဘဲ ပြသထားသော နောက်အဆင့်များကို လိုက်နာပါ။ ဒေတာအသစ်မထုတ်ဘဲ ရှိပြီးသား စစ်ဆေးထားသော dataset/rubric ကို အသုံးပြုပြီးလည်း အစပြုနိုင်သည်။ အကဲဖြတ်မှု configuration သည် ပုံမှန်အားဖြင့် ဤနေရာတွင် ရှိပြီး `evals/azure.eval.yaml`၊ ၎င်းကို `azure.ai.eval` အတွင်းရှိ service က ကိုးကားသည် `azure.yaml`။ Key များသည် **camelCase** (`evaluationLevel`, `maxSamples`, `initializationParameters`, `dataMapping`)ဖြစ်ပြီး၊ ယခင် snake_case configuration key များကို လက်မခံပါ။ ကိုးကားထားသော configuration အတွင်းရှိ path များကို repository root အပေါ်မဟုတ်ဘဲ ထိုဖိုင်အပေါ် အခြေခံ၍ ဖြေရှင်းသည်။

စကားပြောဆိုမှု အကဲဖြတ်ချက်များအတွက် agent ကို မခေါ်ဘဲ ပြီးစီးထားသော transcript များကို အမှတ်ပေးရန် **static** ကို ရွေးချယ်ပါ၊ သို့မဟုတ် scenario seed များမှ စကားပြောဆိုမှုများ ထုတ်လုပ်ရန် **simulation** ကို ရွေးချယ်ပါ။ Simulation အတွက် agent target၊ simulator model နှင့် သီးခြား judge-model ရွေးချယ်မှု လိုအပ်သည်။ လူကြီးကြပ်မှုမရှိဘဲ လုပ်ဆောင်သော command များအတွက် ဤအရာက ဖော်ပြထားသော input များကို ပေးပါ `azd ai eval init --help` နှင့် `azd ai eval generate --help`။ ထုတ်လုပ်ရေးမော်ဒယ်သည် judge သို့မဟုတ် simulator လည်းဖြစ်သည်ဟု မယူဆပါနှင့်။

CI အတွက် ဤအရာကို အသုံးပြု၍ တိကျသော အရည်အသွေးမူဝါဒကို ပြင်ဆင်ပါ `azd ai eval run start --help` (`--fail-on`) ၊ host exit တန်ဖိုး သုညမဟုတ်ပါက မအောင်မြင်ဟု သတ်မှတ်ပါ။ လုပ်ဆောင်မှု ပြီးဆုံးခြင်းသည် အရည်အသွေးစစ်ဆေးမှု အလိုအလျောက် အောင်မြင်ခြင်းမဟုတ်ပါ။ မအောင်မြင်သော/အမှားဖြစ်သော အတန်းများနှင့် ရောဂါရှာဖွေရေးအချက်အလက်များကို စစ်ဆေးပါ။ ရလဒ်အရေအတွက် ပျောက်နေခြင်း သို့မဟုတ် မကိုက်ညီခြင်းသည် အောင်မြင်ကြောင်း အထောက်အထားမဟုတ်ပါ။ မှတ်ပုံတင်ထားသော dataset များသည် ၎င်းတို့၏ service identity/version ကို ထိန်းသိမ်းထားသည်။ `--max-samples` သည် မှတ်ပုံတင်ထားသော dataset ကို အစိတ်အပိုင်းခွဲ၍ မရပါ။ ပိုသေးသော dataset ကို ရည်ရွယ်ချက်ရှိရှိ ထုတ်ဝေပါ၊ သို့မဟုတ် ပံ့ပိုးထားသော local-file source ကို အသုံးပြုပါ။

```bash
# Example CI policy: at least 90% of all test cases must pass
azd ai eval run start --eval quality --wait --no-prompt --fail-on "pass-rate=0.9"
```

အောင်မြင်မှုနှုန်း gate သည် အောင်မြင်သော test case အရေအတွက်ကို စုစုပေါင်း test case အရေအတွက်ဖြင့် စား၍ တွက်ချက်သည်။ မအောင်မြင်သော၊ အမှားဖြစ်သော၊ ကျော်သွားသောနှင့် အခြားအကြောင်းများကြောင့် မအောင်မြင်သော အတန်းများသည် နှုန်းကို လျော့နည်းစေသည်။ Gate ကို ဤအရာနှင့် တွဲမသုံးပါနှင့် `--no-wait`၊ ၎င်းသည် ဆုံးဖြတ်ချက် မရရှိမီ ပြန်ထွက်သွားသောကြောင့်ဖြစ်သည်။

#### Optimization Configuration ပြောင်းရွှေ့ခြင်း

Optimization သည် ယခု GA v1 API ကို အသုံးပြုသည်။ Workflow အသစ်မှ တွဲဖက်အသုံးပြုနိုင်သော **turn-level၊ dataset အခြေပြု** အကဲဖြတ်ချက်ကို ပြန်လည်အသုံးပြုရန်-

```bash
# Replace placeholders with the evaluation name and optimizer model deployment
azd ai agent optimize --eval-config ./evals/azure.eval.yaml --eval <evaluation-name> --optimize-model <optimizer-deployment>
```

`--eval` သည် အကဲဖြတ်ချက်ကို ရွေးချယ်ပြီး `--eval-config` သည် ၎င်း၏ configuration ဖိုင်ကို ရွေးချယ်သည် (ဖိုင်အခြေပြု သတ်မှတ်ချက်များအပါအဝင်). `--config` ကမူ **သီးခြား optimization API request** ကို YAML သို့မဟုတ် JSON ပုံစံဖြင့် လက်ခံသည်။ Agent အဟောင်း၏ `eval.yaml` သို့မဟုတ် အသစ်ဖြစ်သော `azure.eval.yaml` ကို ဤအရာသို့ မပေးပို့ပါနှင့် `--config`၊ ထို့ပြင် ဤအရာကို `--config` ဤအရာနှင့် မတွဲပါနှင့် `--eval`/`--eval-config`။ စကားပြောဆိုမှု၊ trace အခြေပြု သို့မဟုတ် simulation အကဲဖြတ်ချက်များကို dataset အခြေပြု optimization ဖြတ်လမ်းနှင့် အပြန်အလှန် အစားထိုး၍ မရပါ။ ထိုအခြေအနေများအတွက် ပံ့ပိုးထားသော optimization request ပုံစံကို အသုံးပြုပါ။ Candidate များကို အသုံးချခြင်း သို့မဟုတ် deploy မလုပ်မီ စစ်ဆေးပါ။

ရွေးချယ်စရာအတိအကျများအတွက် [စစ်ဆေးထားသော release ၏ evaluations အကိုးအကား](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-evaluations_1.0.0-beta.2/cli/azd/extensions/azure.ai.evaluations/README.md) နှင့် [စစ်ဆေးထားသော release ၏ optimization command အရင်းအမြစ်](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/internal/cmd/optimize.go) ကို ကြည့်ပါ။

#### ဖတ်ရှုရန်သာဖြစ်သော Hosted-Agent Deployment အစမ်းကြည့်ရှုမှု

ပေါင်းစည်းထားသော `azure.ai.agent` service သည် `kind: hosted`ဖြစ်သည့် လက်ရှိ Foundry နှင့် ချိတ်ဆက်ထားသော ပတ်ဝန်းကျင်တစ်ခုအတွက် deploy မလုပ်မီ ပံ့ပိုးထားသော configuration ကို နှိုင်းယှဉ်ပါ-

```bash
azd deploy <service-name> --preview --no-prompt
```

ဤအစမ်းကြည့်ရှုမှုသည် agent ကို deploy မလုပ်ပါ။ ပြည့်စုံသော infrastructure/လုံခြုံရေး ကွာခြားချက် နှိုင်းယှဉ်မှုလည်း မဟုတ်ပါ။ Prompt/voice/workflow agent များ၊ အဟောင်း configuration layout များနှင့် hosted setting အချို့သည် ၎င်း၏ နယ်ပယ်ပြင်ပတွင် ရှိသည်။ `unknown` ရလဒ်သည် deploy လုပ်ရန် ခွင့်ပြုချက်မဟုတ်ပါ။ သီးခြား `azd ai agent deploy` သို့မဟုတ် agent `--dry-run` command မရှိပါ။ အဓိက deployment workflow ကို အသုံးပြုပါ။

### Model Context Protocol (MCP) နှင့် `azd mcp`

AZD တွင် MCP server ပံ့ပိုးမှု ပါဝင်ပြီး (Alpha)၊ AI agent များနှင့် tool များက စံသတ်မှတ်ထားသော protocol ဖြင့် သင်၏ Azure resource များနှင့် အပြန်အလှန်လုပ်ဆောင်နိုင်စေသည်-

```bash
# Start the MCP server for your project
azd mcp start

# Review current Copilot consent rules for tool execution
azd copilot consent list
```

MCP server သည် သင်၏ azd ပရောဂျက်အကြောင်းအရာဖြစ်သော ပတ်ဝန်းကျင်များ၊ service များနှင့် Azure resource များကို AI အသုံးပြု ဖွံ့ဖြိုးရေး tool များထံ ဖော်ပြပေးသည်။ ၎င်းက အောက်ပါတို့ကို လုပ်ဆောင်နိုင်စေသည်-

- **AI အကူအညီဖြင့် deployment**: Coding agent များကို ပရောဂျက်အခြေအနေ စုံစမ်းစေပြီး deployment များ စတင်စေပါ
- **Resource ရှာဖွေခြင်း**: AI tool များက သင့်ပရောဂျက် အသုံးပြုသော Azure resource များကို ရှာဖွေနိုင်သည်
- **ပတ်ဝန်းကျင် စီမံခန့်ခွဲမှု**: Agent များသည် dev/staging/production ပတ်ဝန်းကျင်များအကြား ပြောင်းလဲနိုင်သည်

### Infrastructure ထုတ်လုပ်ခြင်း `azd infra generate`

Production AI workload များအတွက် အလိုအလျောက် provisioning ကိုသာ အားကိုးမည့်အစား Infrastructure as Code ကို ထုတ်လုပ်ပြီး စိတ်ကြိုက်ပြင်ဆင်နိုင်သည်-

```bash
# Generate supported infrastructure for this project type
azd infra generate
```

ပံ့ပိုးမှုသည် ပရောဂျက်/host နှင့် ထည့်သွင်းထားသော provider များအပေါ် မူတည်သည်။ ၎င်းသည် မည်သည့် Azure resource ကိုမဆို reverse-engineering လုပ်ရန် ယေဘုယျ command မဟုတ်သလို Bicep နှင့် Terraform နှစ်မျိုးလုံး ထုတ်လုပ်ပေးမည်ဟုလည်း အာမမခံပါ။ ဤအရာကို လုပ်ဆောင်ပြီး `azd infra generate --help` ထုတ်လုပ်ထားသော ပုံစံကို စစ်ဆေးပါ။ ပံ့ပိုးထားသည့်နေရာတွင် IaC ကို disk သို့ ရေးသားခြင်းဖြင့် အောက်ပါတို့ကို လုပ်ဆောင်နိုင်သည်-
- Deploy မလုပ်မီ infrastructure ကို ပြန်လည်သုံးသပ်ပြီး စာရင်းစစ်ဆေးခြင်း
- စိတ်ကြိုက် လုံခြုံရေးမူဝါဒများ ထည့်သွင်းခြင်း (network rule များ၊ private endpoint များ)
- ရှိပြီးသား IaC ပြန်လည်သုံးသပ်မှု လုပ်ငန်းစဉ်များနှင့် ပေါင်းစည်းခြင်း
- Infrastructure ပြောင်းလဲမှုများကို application code နှင့် သီးခြား version control လုပ်ခြင်း

### Production Lifecycle Hook များ

AZD hook များဖြင့် deployment lifecycle ၏ အဆင့်တိုင်းတွင် စိတ်ကြိုက် logic ထည့်သွင်းနိုင်သည်။ ၎င်းသည် production AI workflow များအတွက် အရေးကြီးသည်-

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

**AI workload များအတွက် အကြံပြုထားသော production hook များ:**

| Hook | အသုံးပြုပုံ |
|------|----------|
| `preprovision` | AI model capacity အတွက် subscription quota များကို စစ်ဆေးပါ |
| `postprovision` | Private connectivity နှင့် လိုအပ်သော resource output များကို အတည်ပြုပါ |
| `predeploy` | AI လုံခြုံရေးစမ်းသပ်မှုများ လုပ်ဆောင်ပြီး prompt template များကို စစ်ဆေးပါ |
| `postdeploy` | Agent တုံ့ပြန်မှုများကို အခြေခံစမ်းသပ်ပြီး model connectivity ကို အတည်ပြုပါ |

### CI/CD Pipeline Configuration

ပထမဦးစွာ ပရောဂျက်ကို local တွင် စစ်ဆေးပြီး အောင်မြင်သော `azd up`ကို ပြီးဆုံးအောင် လုပ်ပါ။ ထို့နောက် `azd pipeline config` ကို အသုံးပြု၍ လုံခြုံသော Azure အထောက်အထားစစ်ဆေးမှုဖြင့် GitHub Actions သို့မဟုတ် Azure Pipelines နှင့် ချိတ်ဆက်ပါ-

```bash
# Configure CI/CD pipeline (interactive)
azd pipeline config

# Configure with a specific provider
azd pipeline config --provider github
```

ဤ command သည်-
- Pipeline identity ကို ဖန်တီးခြင်း သို့မဟုတ် ပြင်ဆင်ခြင်း လုပ်သည်။ အနည်းဆုံးခွင့်ပြုချက်သာ ရှိသည်ဟု မယူဆဘဲ ထုတ်လုပ်ထားသော role scope/ခွင့်ပြုချက်များကို စစ်ဆေးပါ
- Federated credential များကို ပြင်ဆင်သည် (သိမ်းဆည်းထားသော secret မရှိပါ)
- သင့် pipeline definition ဖိုင်ကို ထုတ်လုပ်သည် သို့မဟုတ် အပ်ဒိတ်လုပ်သည်
- သင့် CI/CD စနစ်တွင် လိုအပ်သော environment variable များကို သတ်မှတ်သည်

#### အဆင့်ဆင့်လမ်းညွှန်- သင်၏ ပထမဆုံး GitHub Actions pipeline

အလုပ်လုပ်နေသော azd ပရောဂျက်မှ push တိုင်းတွင် အလိုအလျောက် deploy လုပ်နိုင်သည်အထိ လမ်းညွှန်ချက်အပြည့်အစုံမှာ အောက်ပါအတိုင်းဖြစ်သည်။

**1. သင့်ပရောဂျက်သည် GitHub တွင် ရှိကြောင်း သေချာစေပါ**

```bash
git init
git add .
git commit -m "Initial azd project"
gh repo create my-ai-app --private --source=. --push
```

**2. Pipeline config ကို လုပ်ဆောင်ပါ**

```bash
azd pipeline config --provider github
```

azd သည် အပြန်အလှန်မေးမြန်း၍ အောက်ပါတို့ကို လုပ်ဆောင်မည်-
- အသုံးပြုမည့် Azure subscription နှင့် ပတ်ဝန်းကျင်ကို မေးမြန်းမည်
- Pipeline အတွက် Entra **app registration နှင့် service principal** ကို ဖန်တီးမည်
- အောက်ပါတို့ကို ပြင်ဆင်မည်- **federated credential များ (OIDC)**—ထို့ကြောင့် GitHub သည် သက်တမ်းတို token များဖြင့် Azure တွင် အထောက်အထားစစ်ဆေးပြီး **secret များကို သိမ်းဆည်းထားရန် မလိုပါ**
- လိုအပ်သော **variable များ** ကို သင်၏ GitHub repo သို့ push လုပ်မည် (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`, `AZURE_ENV_NAME`, `AZURE_LOCATION`)

**3. ထုတ်လုပ်ထားသော workflow ကို နားလည်ပါ**

ပံ့ပိုးထားသော template တစ်ခုအတွက် ဤအရာကို ပြင်ဆင်ပါ/စစ်ဆေးပါ `.github/workflows/azure-dev.yml`။ အောက်ပါ Foundry ဥပမာတွင် checkout၊ OIDC sign-in နှင့် target environment setting များကို ဆက်လက်ထားရှိပြီး runner တွင် GA bundle နှင့် evaluations ကို ထည့်သွင်းသည်။ သင့် app ၏ toolchain နှင့် infrastructure provider လိုအပ်ချက်များကို ထည့်ပါ။ Terraform အတွက် ထုတ်လုပ်ထားသော setup၊ remote-state နှင့် authentication အဆင့်များကို ဆက်လက်ထားရှိပါ။ စစ်ဆေးထားသော AZD version 1.37.0 သို့မဟုတ် ထို့ထက်မြင့်သည့် version ကို ရွေးချယ်၍ သတ်မှတ်ထားပါ။ ဤကောက်နုတ်ချက်တွင် ကြေညာချက်၏ အနိမ့်ဆုံး version ကို သုံးထားသည်။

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

Evaluation အဆင့်အတွက် commit လုပ်ထားသော `evals/azure.eval.yaml`၊ ဤနေရာရှိ ၎င်း၏ service reference `azure.yaml`၊ စစ်ဆေးထားသော secret မပါသည့် test asset များနှင့် ကိုးကားထားသော dataset၊ evaluator၊ model deployment များကို pipeline က အသုံးပြုခွင့် လိုအပ်သည်။ ဤအဆင့်ကို မဖွင့်မီ `quality` evaluation ကို ပြင်ဆင်ပါ။ သင့်ပရောဂျက်တွင် ၎င်းကို မသုံးပါက အဆင့်နှင့် evaluations ထည့်သွင်းမှု နှစ်ခုလုံးကို ချန်လှပ်ပါ။ လုပ်ဆောင်မှု ပြီးဆုံးခြင်းတစ်ခုတည်းသည် quality gate မဟုတ်ပါ။ ဤဥပမာတွင် case အားလုံး၏ အနည်းဆုံး ၉၀% အောင်မြင်ရန် လိုအပ်သည်။

အဆင့်တစ်ခုစီအတွက် သီးခြား AZD environment နှင့် သင့်လျော်သော အတည်ပြုချက်များကို အသုံးပြုပါ။ Concurrency group သည် ဤ workflow ကိုသာ တစ်ကြိမ်လျှင် တစ်ခုစီ လုပ်ဆောင်စေပြီး agent တစ်ခုတည်းကို အပ်ဒိတ်လုပ်နေသော အခြား tool များ သို့မဟုတ် repository များကို မထိန်းချုပ်ပါ။ လိုအပ်သော resource နှင့် Foundry ခွင့်ပြုချက်များကို pipeline identity အား ပေးပြီး runtime credential များကို commit လုပ်ထားသော configuration တွင် မဟုတ်ဘဲ secret များတွင် သိမ်းပါ။ Provider အလိုက် လိုအပ်ချက်များအတွက် [Foundry CI/CD လမ်းညွှန်အပြည့်အစုံ](https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli) ကို ကြည့်ပါ။

**4. အလုပ်လုပ်ကြောင်း အတည်ပြုပါ**

```bash
# Push a change to trigger the pipeline
git commit -am "Trigger pipeline" --allow-empty
git push
```

သင်၏ GitHub repo ရှိ **Actions** tab ကို ဖွင့်ပြီး workflow က ဤအရာများကို `azd provision` နှင့် `azd deploy` အလိုအလျောက် လုပ်ဆောင်နေသည်ကို ကြည့်ပါ။

> **Federated credential များ၏ အရေးပါမှု:** ယခင် pipeline များသည် client secret ကို GitHub တွင် သိမ်းဆည်းခဲ့သည်။ OIDC federated credential များက ထို secret ကို လုံးဝ ဖယ်ရှားပေးသည်။ GitHub သည် runtime တွင် သက်တမ်းတို token တစ်ခု တောင်းယူသောကြောင့် ပိုမိုလုံခြုံပြီး ပြောင်းလဲရန် သို့မဟုတ် ပေါက်ကြားရန် secret မရှိတော့ပါ။ ၎င်းသည် မူရင်းအတိုင်း `azd pipeline config` က ပြင်ဆင်ပေးသည့်အရာ ဖြစ်သည်။

> **Secret များနှင့် variable များ:** အရေးမကြီးသော identifier များ (`AZURE_CLIENT_ID`၊ စသည်) ကို repo ၏ **variable များ**. တွင် ထည့်ပါ။ သင့် app သည် build အချိန်တွင် secret အမှန်တကယ် လိုအပ်ပါက ၎င်းကို GitHub **secret** အဖြစ် ထည့်ပြီး ဤအရာဖြင့် ကိုးကားပါ `${{ secrets.NAME }}`။ သို့သော် runtime တွင် Key Vault နှင့် managed identity ကို ဦးစားပေးပါ (ကြည့်ရန် [အခန်း ၃](../chapter-03-configuration/authsecurity.md)).

**Pipeline config ပါသော production workflow:**

```bash
# 1. Set up production environment
azd env new production
azd env set AZURE_OPENAI_CAPACITY 100

# 2. Configure the pipeline
azd pipeline config --provider github

# 3. Review the generated trigger, provisioning/deployment steps, and approvals
```

#### အဆင့်ဆင့်လမ်းညွှန်- Azure DevOps Pipelines

GitHub Actions အစား Azure DevOps ကို ပိုနှစ်သက်ပါသလား။ azd သည် ဤ `azdo` provider ဖြင့် မူလပံ့ပိုးထားသည်။ လုပ်ငန်းစဉ်မှာ အတော်တူညီသည်။ azd သည် pipeline ဖိုင်ကို ထုတ်လုပ်ခြင်း၊ service connection ဖန်တီးခြင်းနှင့် authentication ချိတ်ဆက်ခြင်းတို့ကို လုပ်ဆောင်သည်။

**1. Azure DevOps ပရောဂျက်တစ်ခု ရှိကြောင်း သေချာစေပါ**

ဤနေရာတွင် organization နှင့် project တစ်ခု လိုအပ်သည် `https://dev.azure.com/<your-org>`။ Personal Access Token တစ်ခု ထုတ်လုပ်ပါ (PAT) အောက်ပါ scope များပါဝင်စေပါ- **Build (Read & execute)**, **Code (Read & write)**, နှင့် **Service Connections (Read, query & manage)** ။ azd က ၎င်းကို တောင်းခံပါမည်။

**2. Pipeline ကို ပြင်ဆင်ပါ**

```bash
azd pipeline config --provider azdo
```

azd သည် အောက်ပါတို့ကို လုပ်ဆောင်မည်-
- သင်၏ Azure DevOps organization နှင့် project ကို မေးမြန်းမည်
- ဖန်တီးမည် (သို့မဟုတ် ပြန်သုံးမည်) Azure သို့ service principal ဖြင့် ချိတ်ဆက်သော **service connection** တစ်ခုကို
- ပြင်ဆင်မည် **workload identity federation (OIDC)** ကို ပြင်ဆင်၍ client secret သိမ်းဆည်းရန် မလိုအပ်စေပါ
- Pipeline definition ကို ပြင်ဆင်မည် (ပုံမှန်အားဖြင့် `.azdo/pipelines/azure-dev.yml`) ပရောဂျက်၏ pipeline template မှ

**3. ထုတ်လုပ်ထားသော pipeline ကို စစ်ဆေးပါ**

ပရောဂျက်က ထုတ်လုပ်ထားသော pipeline ကို အသုံးပြုပါ။ ၎င်းတွင် **Azure service connection နှင့် AZD authentication အဆင့်များ**. ပါဝင်သည်။ တရားဝင် [Azure Pipelines setup လမ်းညွှန်](https://learn.microsoft.com/azure/developer/azure-developer-cli/pipeline-azure-pipelines) တွင် အောက်ပါ installer အပိုင်းအစကို ဖော်ပြထားသည်။ ၎င်းသည် **ထည့်သွင်းခြင်းသာ**, ဖြစ်ပြီး အထောက်အထားစစ်ဆေးထားသော deployment workflow အဖြစ် လုပ်ဆောင်၍ မရပါ-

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

သင့် organization တွင် ထို task မရရှိပါက AZD Azure DevOps extension ကို ထည့်သွင်းပါ။ Foundry job များအတွက် AZD 1.37.0+ ရှိကြောင်း အတည်ပြုပြီး runner တွင် ဤအရာကို ထည့်သွင်းပါ `microsoft.foundry` ၊ ထို့ပြင် evaluation လိုအပ်ပါက `azure.ai.evaluations` ကိုလည်း ထည့်သွင်းပါ။ Authentication မပါသော `azd provision`/`azd deploy` shell အဆင့်များကို သီးသန့်ကူးယူ၍ မသုံးပါနှင့်။ Service connection ပြင်ဆင်ထားခြင်းသည် process တိုင်းကို AZD သို့ အလိုအလျောက် login ဝင်စေခြင်း မဟုတ်ပါ။ ထုတ်လုပ်ထားသော template ၏ OIDC login နှင့် ခွင့်ပြုထားသော task context ကို လိုက်နာပြီး ရွေးချယ်ထားသော environment/subscription/location ကို ပေးပါ။

**4. Variable များ၏ အရင်းအမြစ်**

azd သည် environment value များကို (`AZURE_ENV_NAME`, `AZURE_LOCATION`, `AZURE_SUBSCRIPTION_ID`) Azure DevOps တွင် **variable group** အဖြစ် သိမ်းဆည်းပေးသဖြင့် pipeline က ဖတ်ရှုနိုင်သည်။ ၎င်းတို့ကို ဤနေရာတွင် ကြည့်ရှု၍ ပြင်ဆင်နိုင်သည်- **Pipelines → Library**.

> **GitHub နှင့် တူညီသော OIDC အကျိုးကျေးဇူး:** ဤ `azdo` provider သည်လည်း workload identity federation ကို မူရင်းအတိုင်း ပြင်ဆင်ပေးသဖြင့် service connection တွင် client secret သိမ်းဆည်းထားခြင်း မရှိပါ။ Azure DevOps သည် runtime တွင် သက်တမ်းတို token ကို လဲလှယ်အသုံးပြုသည်။ ဤအရာကို ပေးပါ `--auth-type client-credentials` သင့် organization သည် OIDC ကို မသုံးနိုင်သေးမှသာ။

**5. လုပ်ဆောင်ပါ**

```bash
git commit -am "Add Azure DevOps pipeline" --allow-empty
git push
```

Azure DevOps တွင် **Pipelines** ကို ဖွင့်ပြီး ဤအရာများ `azd provision` နှင့် `azd deploy` လုပ်ဆောင်နေသည်ကို ကြည့်ပါ။

### Component များ ထည့်သွင်းခြင်း `azd add`

ရှိပြီးသား ပရောဂျက်တစ်ခုသို့ Azure service များကို တဖြည်းဖြည်း ထည့်သွင်းပါ-

```bash
# Add a new service component interactively
azd add
```

၎င်းသည် production AI application များကို တိုးချဲ့ရာတွင် အထူးအသုံးဝင်သည်။ ဥပမာ ရှိပြီးသား deployment တစ်ခုသို့ vector search service၊ agent endpoint အသစ် သို့မဟုတ် monitoring component တစ်ခု ထည့်သွင်းနိုင်သည်။

## အပိုအရင်းအမြစ်များ

- **Azure Well-Architected Framework**: [AI workload လမ်းညွှန်ချက်](https://learn.microsoft.com/azure/well-architected/ai/)
- **Microsoft Foundry စာတမ်းများ**: [တရားဝင်စာတမ်းများ](https://learn.microsoft.com/azure/ai-studio/)
- **Community Template များ**: [Azure Samples](https://github.com/Azure-Samples)
- **Discord Community**: [#Azure channel](https://discord.gg/microsoft-azure)
- **Azure အတွက် Agent Skill များ**: [microsoft/skills.sh ရှိ github-copilot-for-azure](https://skills.sh/microsoft/github-copilot-for-azure) - Azure AI၊ Foundry၊ deployment၊ ကုန်ကျစရိတ် ပိုမိုသက်သာစေရေးနှင့် ရောဂါရှာဖွေရေးအတွက် ပြန်လည်အသုံးပြုနိုင်သော agent skill များ။ သင့် editor တွင် ထည့်သွင်းပါ-
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

**အခန်းများသို့ သွားရန်:**
- **📚 သင်တန်း ပင်မစာမျက်နှာ**: [AZD For Beginners](../../README.md)
- **📖 လက်ရှိအခန်း**: အခန်း ၈ - Production နှင့် Enterprise ပုံစံများ
- **⬅️ ယခင်အခန်း**: [အခန်း ၇: ပြဿနာဖြေရှင်းခြင်း](../chapter-07-troubleshooting/debugging.md)
- **⬅️ ဆက်စပ်အကြောင်းအရာ**: [AI အလုပ်ရုံဓာတ်ခွဲခန်း](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 သင်တန်းပြီးဆုံးပါပြီ**: [စတင်လေ့လာသူများအတွက် AZD](../../README.md)

**သတိရပါ**: ထုတ်လုပ်ရေး AI အလုပ်များအတွက် သေချာစွာစီစဉ်ခြင်း၊ စောင့်ကြည့်ခြင်းနှင့် စဉ်ဆက်မပြတ် ပိုမိုကောင်းမွန်အောင်ပြုလုပ်ခြင်းတို့ လိုအပ်ပါသည်။ ဤပုံစံများဖြင့် စတင်ပြီး သင်၏ သီးခြားလိုအပ်ချက်များနှင့် ကိုက်ညီအောင် ပြင်ဆင်အသုံးပြုပါ။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->