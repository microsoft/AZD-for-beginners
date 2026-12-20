# AZD দিয়ে প্রোডাকশন AI ওয়ার্কলোডের সেরা অনুশীলন

**অধ্যায় নেভিগেশন:**
- **📚 কোর্সের হোম**: [নতুনদের জন্য AZD](../../README.md)
- **📖 বর্তমান অধ্যায়**: অধ্যায় ৮ - প্রোডাকশন ও এন্টারপ্রাইজ প্যাটার্ন
- **⬅️ আগের অধ্যায়**: [অধ্যায় ৭: সমস্যা সমাধান](../chapter-07-troubleshooting/debugging.md)
- **⬅️ এ-সম্পর্কিত আরও বিষয়**: [AI Workshop Lab](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 🎯 কোর্স সমাপ্ত**: [নতুনদের জন্য AZD](../../README.md)

## সংক্ষিপ্ত বিবরণ

এই নির্দেশিকায় Azure Developer CLI ব্যবহার করে প্রোডাকশন AI ডিজাইন প্যাটার্ন ব্যাখ্যা করা হয়েছে (AZD). এটি একটি ডিজাইন রেফারেন্স, স্থাপনযোগ্য অ্যাপ্লিকেশন বা প্রোডাকশন সার্টিফিকেশন নয়।

**উদাহরণের সীমা:** স্পষ্টভাবে সম্পূর্ণ বলা না হলে, Bicep-এর অংশগুলো ধরে নেয় যে প্যারামিটার এবং উল্লেখিত রিসোর্সগুলো একটি অন্তর্ভুক্ত টেমপ্লেট থেকে এসেছে। এগুলো হোস্ট ইমেজ/প্ল্যান, পরিচয়, ভূমিকা নির্ধারণ, DNS, আউটপুট এবং অন্যান্য প্রয়োজনীয় ইন্টিগ্রেশন বাদ দেয়। YAML সার্ভিস পাথ এবং হুক/পরীক্ষার স্ক্রিপ্টগুলো তৈরি করার জন্য উদাহরণস্বরূপ ফাইল **আপনার নিজের অ্যাপ্লিকেশনে**; এগুলো এই কোর্সে সরবরাহ করা হয়নি। ভিত্তি হিসেবে কার্যকর AZD নমুনা ব্যবহার করুন, সম্পূর্ণ পরিকাঠামো কম্পাইল করুন এবং প্রোডাকশনের আগে বিচ্ছিন্ন পরিবেশে পরীক্ষা করুন।

## যেসব মূল চ্যালেঞ্জের সমাধান করা হয়েছে

প্রোডাকশনের সাধারণ উদ্বেগের মধ্যে রয়েছে একাধিক সার্ভিসের স্থাপন, পরিচয় ও গোপন তথ্য ব্যবস্থাপনা, স্কেলিং, খরচ নিয়ন্ত্রণ এবং মনিটরিং। এখানে কোনো পরিমাপ করা ব্যাপকতার দাবি করা হয়নি।

## প্রোডাকশন AI-এর আর্কিটেকচার প্যাটার্ন

### প্যাটার্ন ১: মাইক্রোসার্ভিস AI আর্কিটেকচার

**ব্যবহারের ক্ষেত্র**: একাধিক সক্ষমতাসম্পন্ন জটিল AI অ্যাপ্লিকেশন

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

**AZD বাস্তবায়ন**:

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

### প্যাটার্ন ২: ইভেন্ট-চালিত AI প্রসেসিং

**ব্যবহারের ক্ষেত্র**: ব্যাচ প্রসেসিং, নথি বিশ্লেষণ, অ্যাসিঙ্ক ওয়ার্কফ্লো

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

এটি শুধু নেমস্পেসের অংশ তৈরি করে; হাব, কিউ, সাবস্ক্রিপশন বা Function ট্রিগার তৈরি করে না। চালানো যায় এমন Function-এর জন্য হোস্টিং প্ল্যান, রানটাইম/স্টোরেজ কনফিগারেশন, সংযুক্ত পরিচয়, RBAC এবং নেটওয়ার্ক অ্যাক্সেসও প্রয়োজন। Key Vault রেফারেন্সের সিক্রেট পড়ার অনুমতি থাকা দরকার; একটি এন্ডপয়েন্ট URL নিজে কোনো শংসাপত্র নয়।

## AI এজেন্টের স্বাস্থ্য সম্পর্কে ভাবনা

প্রচলিত ওয়েব অ্যাপ নষ্ট হলে লক্ষণগুলো পরিচিত: পৃষ্ঠা লোড হয় না, API ত্রুটি ফেরত দেয়, অথবা স্থাপন ব্যর্থ হয়। AI-চালিত অ্যাপ্লিকেশনেও এসব সমস্যা হতে পারে—তবে এগুলো আরও সূক্ষ্মভাবে ভুল আচরণ করতে পারে, যেখানে স্পষ্ট কোনো ত্রুটি বার্তা দেখা যায় না।

এই বিভাগটি AI ওয়ার্কলোড মনিটর করার মানসিক কাঠামো তৈরি করতে সাহায্য করবে, যাতে কোনো কিছু ঠিকঠাক মনে না হলে কোথায় খুঁজতে হবে তা বুঝতে পারেন।

### প্রচলিত অ্যাপের স্বাস্থ্য থেকে এজেন্টের স্বাস্থ্যের পার্থক্য

প্রচলিত অ্যাপেও সূক্ষ্ম সঠিকতা-সংক্রান্ত সমস্যা হতে পারে। সাধারণ প্রাপ্যতা ও সঠিকতার উদ্বেগের পাশাপাশি AI এজেন্টের উত্তরের মান অনির্ধারিত হতে পারে। এজেন্টের স্বাস্থ্যকে দুটি স্তরে ভাবুন:

| স্তর | যা পর্যবেক্ষণ করবেন | কোথায় দেখবেন |
|-------|--------------|---------------|
| **পরিকাঠামোর স্বাস্থ্য** | সার্ভিস কি চলছে? রিসোর্স কি তৈরি করা হয়েছে? এন্ডপয়েন্টে কি পৌঁছানো যায়? | `azd monitor`, Azure Portal-এ রিসোর্সের স্বাস্থ্য, কনটেইনার/অ্যাপের লগ |
| **আচরণগত স্বাস্থ্য** | এজেন্ট কি নির্ভুলভাবে উত্তর দিচ্ছে? উত্তর কি সময়মতো আসছে? মডেলকে কি সঠিকভাবে কল করা হচ্ছে? | Application Insights ট্রেস, মডেল কলের ল্যাটেন্সি মেট্রিক, উত্তরের মান-সংক্রান্ত লগ |

পরিকাঠামোর স্বাস্থ্য পরিচিত—যেকোনো azd অ্যাপের ক্ষেত্রেই একই। আচরণগত স্বাস্থ্য হলো AI ওয়ার্কলোডের যোগ করা নতুন স্তর।

### AI অ্যাপ প্রত্যাশামতো আচরণ না করলে কোথায় দেখবেন

আপনার AI অ্যাপ্লিকেশন প্রত্যাশিত ফল না দিলে, এই ধারণাভিত্তিক তালিকাটি দেখে নিন:

1. **প্রাথমিক বিষয়গুলো দিয়ে শুরু করুন.** অ্যাপটি কি চলছে? এটি কি নির্ভরতাগুলোর সঙ্গে যোগাযোগ করতে পারছে? পরীক্ষা করুন `azd monitor` এবং যেকোনো অ্যাপের মতোই রিসোর্সের স্বাস্থ্য দেখুন।
2. **মডেল সংযোগ পরীক্ষা করুন.** আপনার অ্যাপ্লিকেশন কি সফলভাবে AI মডেলকে কল করছে? মডেল কল ব্যর্থ হওয়া বা টাইমআউট হওয়া AI অ্যাপের সমস্যার সবচেয়ে সাধারণ কারণ এবং অ্যাপ্লিকেশন লগে দেখা যাবে।
3. **ইনপুট ও গ্রাউন্ডিং নিরাপদে পরীক্ষা করুন.** ভুল উত্তর রিট্রিভাল, নির্দেশনা, মডেলের সীমাবদ্ধতা বা টুল চালানোর কারণে হতে পারে। অ্যাক্সেস-নিয়ন্ত্রিত ও সংবেদনশীল তথ্য অপসারিত ডায়াগনস্টিক ডেটা ব্যবহার করুন; নির্বিচারে প্রম্পট/প্রোডাকশনে উত্তর লগ করা চালু করবেন না।
4. **উত্তরের ল্যাটেন্সি পর্যালোচনা করুন.** AI মডেল কল সাধারণ API কলের চেয়ে ধীর। অ্যাপটি ধীর মনে হলে মডেলের উত্তর দেওয়ার সময় বেড়েছে কি না দেখুন—এটি থ্রটলিং, সক্ষমতার সীমা বা অঞ্চলভিত্তিক যানজটের ইঙ্গিত হতে পারে।
5. **খরচের সংকেত পর্যবেক্ষণ করুন.** টোকেন ব্যবহার বা API কল হঠাৎ বেড়ে যাওয়া লুপ, ভুলভাবে কনফিগার করা প্রম্পট বা অতিরিক্ত রিট্রাইয়ের ইঙ্গিত হতে পারে।

শুরুতেই অবজারভেবিলিটি টুলিংয়ে দক্ষ হওয়ার প্রয়োজন নেই। মূল কথা হলো, AI অ্যাপ্লিকেশনে পর্যবেক্ষণের জন্য আচরণগত একটি অতিরিক্ত স্তর থাকে, আর azd-এর বিল্ট-ইন মনিটরিং (`azd monitor`) দুই স্তরই খতিয়ে দেখার জন্য একটি সূচনা দেয়।

---

## নিরাপত্তার সেরা অনুশীলন

### ১. জিরো-ট্রাস্ট নিরাপত্তা মডেল

**বাস্তবায়ন কৌশল**:
- প্রমাণীকরণ ছাড়া সার্ভিস-টু-সার্ভিস যোগাযোগ নয়
- সব API কল ম্যানেজড আইডেন্টিটি ব্যবহার করে
- প্রাইভেট এন্ডপয়েন্ট দিয়ে নেটওয়ার্ক বিচ্ছিন্নকরণ
- সর্বনিম্ন-সুবিধার অ্যাক্সেস নিয়ন্ত্রণ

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

### ২. নিরাপদ গোপন তথ্য ব্যবস্থাপনা

**Key Vault ইন্টিগ্রেশন প্যাটার্ন**:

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

রানটাইম পরিচয় নির্ধারণ করুন `Key Vault Secrets User` উপযুক্ত স্কোপে এবং হোস্টের সঙ্গে সংযুক্ত করুন; `enableRbacAuthorization` একা কোনো অ্যাক্সেস দেয় না। OpenAI-তে ম্যানেজড আইডেন্টিটি প্রমাণীকরণকে অগ্রাধিকার দিন, ব্যবহার করুন `disableLocalAuth: true`. ঐচ্ছিক কী সিক্রেট কেবল ইচ্ছাকৃতভাবে কী-সক্ষম করা অ্যাকাউন্টের ক্ষেত্রেই যুক্তিযুক্ত, এবং প্রভিশনিং প্রিন্সিপালেরও সিক্রেট লেখার অনুমতি প্রয়োজন।

### ৩. নেটওয়ার্ক নিরাপত্তা

**প্রাইভেট এন্ডপয়েন্ট কনফিগারেশন**:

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

প্রাইভেট এন্ডপয়েন্টের জন্য প্রাইভেট DNS জোন গ্রুপও প্রয়োজন/VNet লিংক এবং অ্যাপ্লিকেশনের VNet ইন্টিগ্রেশন। এগুলো স্বয়ংক্রিয়ভাবে পাবলিক অ্যাক্সেস বন্ধ করে না: প্রাইভেট সংযোগ ও স্থাপন অ্যাক্সেস যাচাই করার পর স্পষ্টভাবে AI অ্যাকাউন্টের পাবলিক নেটওয়ার্ক অ্যাক্সেস নিষ্ক্রিয় করুন।

## পারফরম্যান্স ও স্কেলিং

### ১. অটো-স্কেলিং কৌশল

**Container Apps অটো-স্কেলিং**:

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

### ২. ক্যাশিং কৌশল

**AI উত্তরের জন্য Redis Cache**:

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

Azure Cache for Redis Basic/Standard/Premium SKU-টি [অবসরের পথে](https://learn.microsoft.com/azure/azure-cache-for-redis/retirement-faq). নতুন ডিজাইনে Azure Managed Redis এবং এর নথিভুক্ত SKU, পরিচয় ও TLS কনফিগারেশন ব্যবহার করুন; নতুন প্রোডাকশন সিস্টেমে এই পুরোনো রিসোর্সটি হুবহু কপি করবেন না। কানেকশন-স্ট্রিং লাইনটি কার্যকর নয় এমন একটি প্লেসহোল্ডার, শংসাপত্র নয়। ক্যাশ কী-গুলোকে অনুমোদন, মডেল/নির্দেশনা এবং রিট্রিভাল সংস্করণ অনুযায়ী ভাগ করুন এবং মেয়াদ নির্ধারণ করুন; শুধু কোয়েরিভিত্তিক শেয়ার করা ক্যাশ অন্য ব্যবহারকারীর ডেটা প্রকাশ করতে পারে।

### ৩. লোড ব্যালান্সিং ও ট্র্যাফিক ব্যবস্থাপনা

**WAF-সহ Application Gateway**:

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

এটি একটি আংশিক গেটওয়ে রিসোর্স: বাস্তব স্থাপনের জন্য আরও দরকার গেটওয়ে সাবনেট/IP কনফিগারেশন, ফ্রন্টএন্ড IP ও পোর্ট, TLS লিসেনার/সার্টিফিকেট, ব্যাকএন্ড HTTP সেটিংস/প্রোব, রাউটিং নিয়ম ও অগ্রাধিকার, এবং পর্যালোচিত WAF নীতি। TLS হোস্টনেম/SNI এবং প্রমাণীকরণ Container App ব্যাকএন্ডের সঙ্গে মিলতে হবে।

## 💰 খরচ অপ্টিমাইজেশন

### ১. রিসোর্সের উপযুক্ত আকার নির্ধারণ

**পরিবেশভিত্তিক কনফিগারেশন**:

এই নামগুলো হলো **উদাহরণস্বরূপ কাস্টম-টেমপ্লেট ইনপুট**, স্বয়ংক্রিয় AZD সেটিং নয়। এগুলো আগে `infra/main.parameters.json`/Bicep এবং হোস্ট কনফিগারেশনে ম্যাপ করুন। উদাহরণস্বরূপ, RAG নমুনায় ব্যবহৃত হয় `AZURE_SEARCH_SERVICE_SKU` এবং `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY`, নিচের সাধারণ নামগুলো নয়। Container Apps-এর মেমোরির জন্য সমর্থিত একক ব্যবহার করুন, যেমন `1Gi` প্রকৃত রিসোর্সে। পরিকাঠামোর পরিবর্তন প্রয়োগ করুন `azd up` অথবা `azd provision`; `azd deploy` একা Bicep পরিবর্তন প্রয়োগ করে না।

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

### ২. খরচ মনিটরিং ও বাজেট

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

উদাহরণপ্রদত্ত প্রাপকদের বদলে নিজের প্রাপক দিন এবং স্কোপ/অনুমতি যাচাই করুন। বাজেট সতর্কতা বিলিং ডেটার বিলম্বিত তথ্য ব্যবহার করে এবং খরচের সীমা কার্যকর করে না।

### ৩. টোকেন ব্যবহার অপ্টিমাইজেশন

**OpenAI খরচ ব্যবস্থাপনা**:

এটি কেবল UI প্রিভিউয়ের জন্য অক্ষরভিত্তিক একটি আনুমানিক পদ্ধতি, **নয়** মডেলের টোকেন-সীমা যাচাইকারী। প্রোডাকশন কোডে ব্যবহৃত মডেলের উপযোগী টোকেনাইজার ব্যবহার করতে হবে এবং সিস্টেম নির্দেশনা, টুল স্কিমা, ইতিহাস ও আউটপুট বাজেট হিসাব করতে হবে। অতিরিক্ত বড় ব্যবহারকারী বার্তা নীরবে ছেঁটে না ফেলে প্রত্যাখ্যান করুন।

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

## মনিটরিং ও অবজারভেবিলিটি

### ১. পূর্ণাঙ্গ Application Insights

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

### ২. AI-নির্দিষ্ট মনিটরিং

**AI মেট্রিকের জন্য কাস্টম ড্যাশবোর্ড**:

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

এই JSON হলো অ্যাপ্লিকেশন-নির্ধারিত একটি খসড়া, Azure portal-এ আমদানি করা যায় এমন ড্যাশবোর্ড স্কিমা নয়। টোকেন/খরচের কোয়েরিগুলোর জন্য আপনার অ্যাপকে ঠিক ওই কাস্টম মেট্রিকগুলো পাঠাতে হবে; AZD সেগুলো তৈরি করে না। আপনার প্রকৃত মডেল এন্ডপয়েন্ট অনুযায়ী ডিপেন্ডেন্সি ফিল্টার/স্প্যানের নাম মানিয়ে নিন।

### ৩. স্বাস্থ্য পরীক্ষা ও আপটাইম মনিটরিং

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

## দুর্যোগ পুনরুদ্ধার ও উচ্চ প্রাপ্যতা

আগের পরীক্ষাটি ধরে নেয় যে আগে থেকেই একটি App Service `webApp` এবং Application Insights রিসোর্স আছে। স্ট্যান্ডার্ড অ্যাভেইলেবিলিটি টেস্টের জন্য বিল দিতে হয় এবং পৌঁছানো যায় এমন এন্ডপয়েন্ট দরকার; শুধু প্রাইভেট অ্যাপের জন্য উপযুক্ত প্রাইভেট মনিটরিং নকশা প্রয়োজন। URL পিং টেস্ট অবচিত; ব্যবহার করুন [স্ট্যান্ডার্ড অ্যাভেইলেবিলিটি টেস্ট](https://learn.microsoft.com/azure/azure-monitor/app/availability).

### ১. বহু-অঞ্চল স্থাপন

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

এনভায়রনমেন্ট ভেরিয়েবল রিসোর্সের অবস্থান নির্ধারণ করে না। IaC-কে পৃথক আঞ্চলিক হোস্ট প্রভিশন করতে হবে এবং প্রতিটি সার্ভিসকে যুক্ত করতে হবে `resourceName` অথবা `azd-service-name` ট্যাগের সঙ্গে। Traffic Manager উদাহরণটি একটি **পৃথক App Service টপোলজি** (`primaryAppService`/`secondaryAppService`), Container Apps ঘোষণার জন্য রাউটিং নয়। Container Apps-এর জন্য যথাযথভাবে কনফিগার করা বাহ্যিক এন্ডপয়েন্ট প্রয়োজন/ফ্রন্ট ডোর, TLS/কাস্টম-ডোমেইন রাউটিং এবং স্বাস্থ্য প্রোব।

### ২. ডেটা ব্যাকআপ ও পুনরুদ্ধার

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

শুধু ভল্ট নিজে থেকে কোনো কিছুর ব্যাকআপ নেয় না। কনফিগার করুন **ওয়ার্কলোড-নির্দিষ্ট সমর্থিত নীতি এবং ব্যাকআপ ইনস্ট্যান্স**, সোর্সের অনুমতি, ধরে রাখার মেয়াদ ও পুনরুদ্ধার পরীক্ষা—এগুলো ব্যবহার করে [Azure Backup-এর সমর্থন ম্যাট্রিক্স](https://learn.microsoft.com/azure/backup/backup-support-matrix). হোস্ট করা Azure OpenAI মডেল স্থাপনের জন্য কোনো সাধারণ Azure Backup নীতি নেই। পরিকাঠামো/মডেল স্থাপনার সংজ্ঞা সোর্স কন্ট্রোলে রাখুন; আপলোড করা নথি, অ্যাপ্লিকেশন ডেটা এবং ফাইন-টিউনিং আর্টিফ্যাক্ট সংশ্লিষ্ট ব্যাকিং সার্ভিসের সমর্থিত ব্যাকআপ/ও এক্সপোর্ট সুবিধা ব্যবহার করে সুরক্ষিত রাখুন। RPO নির্ধারণ ও পরীক্ষা করুন/RTO স্পষ্টভাবে।

## DevOps এবং CI/CD ইন্টিগ্রেশন

### ১. GitHub Actions ওয়ার্কফ্লো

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

এটি **শুধু পরীক্ষার অংশ** ওয়ার্কফ্লোর, এবং ধরে নেয় যে আপনি তৈরি করেছেন `requirements.txt`, `tests/`, ও নিরাপত্তা যাচাইয়ের দুটি স্ক্রিপ্ট। প্রমাণীকৃত OIDC প্রভিশনিং/স্থাপনের কাজগুলো যোগ করুন [CI/CD পাইপলাইন কনফিগারেশন](#cicd-pipeline-configuration), যেখানে থাকবে `needs: test`, একটি বিশ্বস্ত push/ম্যানুয়াল ট্রিগার এবং সুরক্ষিত GitHub environment। অবিশ্বস্ত pull request-এর কোড ক্লাউড শংসাপত্র দিয়ে স্থাপন করবেন না। নতুন runner-এ কোনো স্থানীয় AZD environment নির্বাচিত থাকে না; environment ইনপুট দিন/সাবস্ক্রিপশন/অবস্থান এবং ব্যবহার করুন `azd auth login`, শুধু `azure/login`.

### ২. পরিকাঠামো যাচাই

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

প্রত্যাশিত ফল: শূন্য এক্সিট কোড এবং সম্পূর্ণতার বার্তা—শুধু তখনই, যখন প্রত্যাশিত সব ধরনের রিসোর্স বিদ্যমান এবং নামযুক্ত মডেল ডিপ্লয়মেন্টটি প্রভিশন করা হয়েছে। এটি যাচাই করে রিসোর্সের তালিকা/প্রভিশনিং অবস্থা, **না** রিসোর্সের স্বাস্থ্য, সঠিক টপোলজি, RBAC, নেটওয়ার্কে পৌঁছানোর সক্ষমতা বা মডেলের আচরণ। আপনার আর্কিটেকচার অনুযায়ী প্রত্যাশিত রিসোর্সের ধরন মানিয়ে নিন, তারপর আলাদা প্রমাণীকৃত অ্যাপ্লিকেশন রেডিনেস পরীক্ষা করুন।

## প্রোডাকশনের প্রস্তুতি যাচাইয়ের তালিকা

### নিরাপত্তা ✅
- [ ] সব সার্ভিসে ম্যানেজড আইডেন্টিটি ব্যবহার করা হয়
- [ ] গোপন তথ্য Key Vault-এ সংরক্ষিত
- [ ] প্রাইভেট এন্ডপয়েন্ট কনফিগার করা হয়েছে
- [ ] নেটওয়ার্ক সিকিউরিটি গ্রুপ বাস্তবায়িত
- [ ] সর্বনিম্ন-সুবিধার RBAC
- [ ] পাবলিক এন্ডপয়েন্টে WAF সক্রিয়

### পারফরম্যান্স ✅
- [ ] অটো-স্কেলিং কনফিগার করা হয়েছে
- [ ] ক্যাশিং বাস্তবায়িত
- [ ] লোড ব্যালান্সিং সেটআপ করা হয়েছে
- [ ] স্ট্যাটিক কনটেন্টের জন্য CDN
- [ ] ডেটাবেস কানেকশন পুলিং
- [ ] টোকেন ব্যবহার অপ্টিমাইজ করা হয়েছে

### মনিটরিং ✅
- [ ] Application Insights কনফিগার করা হয়েছে
- [ ] কাস্টম মেট্রিক নির্ধারণ করা হয়েছে
- [ ] সতর্কীকরণ নিয়ম সেটআপ করা হয়েছে
- [ ] ড্যাশবোর্ড তৈরি করা হয়েছে
- [ ] স্বাস্থ্য পরীক্ষা বাস্তবায়িত
- [ ] লগ ধরে রাখার নীতি

### নির্ভরযোগ্যতা ✅
- [ ] বহু-অঞ্চল স্থাপন
- [ ] ব্যাকআপ ও পুনরুদ্ধার পরিকল্পনা
- [ ] সার্কিট ব্রেকার বাস্তবায়িত
- [ ] রিট্রাই নীতি কনফিগার করা হয়েছে
- [ ] সৌম্য অবনমন
- [ ] স্বাস্থ্য পরীক্ষার এন্ডপয়েন্ট

### খরচ ব্যবস্থাপনা ✅
- [ ] বাজেট সতর্কতা কনফিগার করা হয়েছে
- [ ] রিসোর্সের উপযুক্ত আকার নির্ধারণ
- [ ] ডেভ/টেস্ট ছাড় প্রয়োগ করা হয়েছে
- [ ] রিজার্ভড ইনস্ট্যান্স কেনা হয়েছে
- [ ] খরচ মনিটরিং ড্যাশবোর্ড
- [ ] নিয়মিত খরচ পর্যালোচনা

### সম্মতি ✅
- [ ] ডেটা আবাসন-সংক্রান্ত শর্ত পূরণ
- [ ] অডিট লগিং সক্রিয়
- [ ] সম্মতি নীতি প্রয়োগ করা হয়েছে
- [ ] নিরাপত্তার বেসলাইন বাস্তবায়িত
- [ ] নিয়মিত নিরাপত্তা মূল্যায়ন
- [ ] ঘটনা মোকাবিলার পরিকল্পনা

## পারফরম্যান্স বেঞ্চমার্ক

### উদাহরণস্বরূপ প্রোডাকশন লক্ষ্য

এগুলো আলোচনা ও লোড-টেস্ট করার জন্য উদাহরণ SLO, পরিমাপ করা বেঞ্চমার্ক বা নিশ্চয়তা নয়। উত্তর দেওয়ার ল্যাটেন্সি নির্ভর করে মডেলের/আউটপুটের দৈর্ঘ্যের ওপর; মাসিক টোকেন খরচ নির্ভর করে ট্র্যাফিক ও দামের ওপর, শুধু টোকেন সংখ্যার ওপর নয়।

| মেট্রিক | লক্ষ্য | মনিটরিং |
|--------|--------|------------|
| **উত্তর দেওয়ার সময়** | < ২ সেকেন্ড | Application Insights |
| **প্রাপ্যতা** | 99.9% | আপটাইম মনিটরিং |
| **ত্রুটির হার** | < 0.1% | অ্যাপ্লিকেশন লগ |
| **মডেল খরচ** | < $500/মাস (উদাহরণ বাজেট) | খরচ ব্যবস্থাপনা |
| **সমসাময়িক ব্যবহারকারী** | 1000+ | লোড টেস্টিং |
| **পুনরুদ্ধারের সময়** | < ১ ঘণ্টা | দুর্যোগ পুনরুদ্ধার পরীক্ষা |

### লোড পরীক্ষা

লোড-পরীক্ষার স্ক্রিপ্টের জন্য নিচে একটি ইন্টারফেসের খসড়া দেওয়া হলো **আপনাকে বাস্তবায়ন করতে হবে**; এই রিপোজিটরিতে দেওয়া নেই `scripts/load_test.py`। চালানোর আগে আপনার পছন্দের লোড-পরীক্ষার টুলে অনুরোধের পেলোড, প্রমাণীকরণ, প্রতিনিধিত্বমূলক কাজের চাপ, পার্সেন্টাইল লেটেন্সি/ত্রুটি-সংক্রান্ত অ্যাসারশন এবং ব্যয়ের সীমা নির্ধারণ করুন:

```bash
# Load testing script for AI applications
python scripts/load_test.py \
  --endpoint https://your-ai-app.azurewebsites.net \
  --concurrent-users 100 \
  --duration 300 \
  --ramp-up 60
```

## 🤝 কমিউনিটির সেরা অনুশীলন

Microsoft Foundry Discord কমিউনিটির মতামতের ভিত্তিতে:

### কমিউনিটির শীর্ষ সুপারিশ:

1. **ছোট করে শুরু করুন, ধীরে ধীরে বাড়ান**: মৌলিক SKU দিয়ে শুরু করুন এবং প্রকৃত ব্যবহারের ভিত্তিতে স্কেল বাড়ান
2. **সবকিছু পর্যবেক্ষণ করুন**: প্রথম দিন থেকেই পূর্ণাঙ্গ মনিটরিং সেট আপ করুন
3. **নিরাপত্তা স্বয়ংক্রিয় করুন**: সামঞ্জস্যপূর্ণ নিরাপত্তার জন্য infrastructure as code ব্যবহার করুন
4. **পুঙ্খানুপুঙ্খভাবে পরীক্ষা করুন**: আপনার পাইপলাইনে AI-নির্দিষ্ট পরীক্ষা অন্তর্ভুক্ত করুন
5. **ব্যয়ের পরিকল্পনা করুন**: টোকেনের ব্যবহার পর্যবেক্ষণ করুন এবং শুরুতেই বাজেট সতর্কতা সেট করুন

### এড়িয়ে চলার সাধারণ ভুলগুলো:

- ❌ কোডে API key হার্ডকোড করা
- ❌ যথাযথ মনিটরিং সেট আপ না করা
- ❌ ব্যয় অপ্টিমাইজেশন উপেক্ষা করা
- ❌ ব্যর্থতার পরিস্থিতি পরীক্ষা না করা
- ❌ হেলথ চেক ছাড়া ডিপ্লয় করা

## AZD AI CLI কমান্ড ও এক্সটেনশন

AZD-তে AI-নির্দিষ্ট কমান্ড ও এক্সটেনশনের ক্রমবর্ধমান একটি সংগ্রহ রয়েছে, যা প্রোডাকশন AI কর্মপ্রবাহকে সহজ করে। এই টুলগুলো AI ওয়ার্কলোডের ক্ষেত্রে স্থানীয় ডেভেলপমেন্ট ও প্রোডাকশন ডিপ্লয়মেন্টের মধ্যকার ব্যবধান পূরণ করে।

> **Foundry GA আপডেট (2026-11-09):** এই `microsoft.foundry` বান্ডেলটি পৌঁছেছে **1.0 / সাধারণ উপলভ্যতায়** তারিখে [৫ নভেম্বর, ২০২৬](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)। এই কর্মপ্রবাহের জন্য ব্যবহার করুন **`azd >= 1.37.0`** । আগের `azd 1.37.2`এবং agents beta.23 ও evaluations beta.2 পর্যালোচনাটি মাইগ্রেশনের ইতিহাস হিসেবে নিচে রাখা হয়েছে, বর্তমান বান্ডেল সংস্করণ হিসেবে নয়। এটি ডকুমেন্টেশনের/উৎস পর্যালোচনা; লাইভ ডিপ্লয়মেন্ট যাচাই নয়, কিংবা প্রতিটি ঐচ্ছিক এক্সটেনশন, API বা প্রিভিউ ফিচার GA—এমন দাবিও নয়।

### AI-এর জন্য AZD এক্সটেনশন

AI-নির্দিষ্ট সক্ষমতা যোগ করতে AZD একটি এক্সটেনশন সিস্টেম ব্যবহার করে। এক্সটেনশন ইনস্টল ও পরিচালনা করুন এভাবে:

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

**উপলভ্য AI এক্সটেনশন:**

| এক্সটেনশন | উদ্দেশ্য | অবস্থা |
|-----------|---------|--------|
| `microsoft.foundry` | নিচের সাতটি মূল এক্সটেনশন ইনস্টল করা মেটা-প্যাকেজ; এর নিজস্ব কোনো কমান্ড গ্রুপ নেই | GA বান্ডেল 1.0 |
| `azure.ai.agents` | `azd ai agent`এর: এজেন্ট সেটআপ, স্থানীয় এক্সিকিউশন ও অপারেশন | অন্তর্ভুক্ত; স্বতন্ত্রভাবে সংস্করণ নির্ধারিত |
| `azure.ai.connections` | `azd ai connection`এর: প্রজেক্ট সংযোগ | অন্তর্ভুক্ত; স্বতন্ত্রভাবে সংস্করণ নির্ধারিত |
| `azure.ai.inspector` | `azd ai inspector`এর: স্থানীয় Agent Inspector UI | অন্তর্ভুক্ত; স্বতন্ত্রভাবে সংস্করণ নির্ধারিত |
| `azure.ai.projects` | `azd ai project`এর: প্রজেক্ট রিসোর্স ও মডেল ডিপ্লয়মেন্ট | অন্তর্ভুক্ত; স্বতন্ত্রভাবে সংস্করণ নির্ধারিত |
| `azure.ai.routines` | `azd ai routine`এর: সময়সূচি ও ট্রিগার | অন্তর্ভুক্ত; স্বতন্ত্রভাবে সংস্করণ নির্ধারিত |
| `azure.ai.skills` | `azd ai skill`এর: পুনর্ব্যবহারযোগ্য আচরণগত নির্দেশিকা | অন্তর্ভুক্ত; স্বতন্ত্রভাবে সংস্করণ নির্ধারিত |
| `azure.ai.toolboxes` | `azd ai toolbox`এর: সংস্করণযুক্ত টুল সংগ্রহ | অন্তর্ভুক্ত; স্বতন্ত্রভাবে সংস্করণ নির্ধারিত |
| `azure.ai.evaluations` | মূল্যায়ন ডেটাসেট, ইভ্যালুয়েটর, ইভ্যাল গ্রুপ ও রান | আলাদাভাবে ইনস্টল করতে হবে/রিলিজ |
| `azure.ai.dataset` | ডেটাসেট নিবন্ধন ও সংস্করণ নির্ধারণ | আলাদাভাবে ইনস্টল করতে হবে/রিলিজ |
| `azure.ai.finetune` | Foundry মডেল ফাইন-টিউনিং | আলাদাভাবে ইনস্টল করতে হবে/রিলিজ |
| `azure.ai.models` | Foundry কাস্টম মডেল | আলাদাভাবে ইনস্টল করতে হবে/রিলিজ |

ইনস্টল করা `azure.ai.agents` আলাদাভাবে এখনও সমর্থিত এবং এর নির্ভরতাগুলোও ইনস্টল করে; GA কর্মপ্রবাহের জন্য কোর্সে বান্ডেলটিই ডিফল্ট। বান্ডেল GA হওয়া মানে এর উপাদানগুলোর ঐচ্ছিক ফিচারের রিলিজ-অবস্থা নিশ্চিত হওয়া নয়। দেখুন [এক্সটেনশন প্যাকেজিং ও যাচাইকরণ](https://learn.microsoft.com/azure/foundry/agents/how-to/install-cli-foundry-extensions) এবং ব্যবহার করার আগে ইনস্টল করা কমান্ডের সহায়তা পরীক্ষা করুন।

> প্রথমে মূল CLI আপগ্রেড করুন `azd update` অথবা উপযুক্ত [ইনস্টলেশন/আপডেট পদ্ধতি](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)চালান `azd ext upgrade microsoft.foundry`। প্রয়োজন হলে আলাদাভাবে ইনস্টল করা evaluations আপডেট করুন `azd ext upgrade azure.ai.evaluations`। মূল CLI-তে কোনো `azd upgrade` কমান্ড নেই। প্রোডাকশন অটোমেশনে স্বতন্ত্রভাবে সংস্করণ নির্ধারিত এক্সটেনশনগুলো নথিবদ্ধ ও পর্যালোচনা করুন; আপগ্রেড করলে পুরোনো কনফিগারেশন স্বয়ংক্রিয়ভাবে মাইগ্রেট হয় না।

### সাম্প্রতিক রিলিজের পরিবর্তন ও সংশোধন

| রিলিজ | এই কোর্সে কী পরিবর্তন হবে |
|---------|------------------------------|
| `microsoft.foundry` 1.0 GA (2026-11-05) | সাত-এক্সটেনশনের বান্ডেলকে ডিফল্ট ধরুন, এজেন্টের/ডিপ্লয়মেন্ট সেটিংস রাখুন `azure.yaml`এ, Agent Inspector দিয়ে স্থানীয়ভাবে পরীক্ষা করুন এবং দূরবর্তী Foundry বিল্ডের জন্য কোড আপলোড করুন। evaluations আলাদাভাবে ইনস্টল করুন এবং CI রানারগুলোতে প্রয়োজনীয় এক্সটেনশন আবার ইনস্টল করুন। |
| `azd 1.37.0` | স্থিতিশীল deployment-preview API যোগ করে এবং এক্সটেনশন সম্পাদনার সময় সম্পর্কহীন `azure.yaml` সেটিংস পুনর্লিখিত হওয়ার সমস্যা সমাধান করে। |
| `azd 1.37.1` | এক্সটেনশনজুড়ে Ctrl+C সংকেত পৌঁছানোর সমস্যা সমাধান করে এবং বাতিল হওয়া/টাইমআউটকে সাধারণ ব্যর্থতা থেকে আলাদা করে। |
| `azd 1.37.2` | প্রভিশনিং যাচাইকরণ উন্নত করে: গুরুত্বপূর্ণ সতর্কতার ডিফল্ট মান **না**, —নিশ্চিতকরণ ছাড়া চলা unattended রানগুলোতে ব্যর্থ হবে, আর বাতিল হলে প্রভিশন-পরবর্তী হুক চালানো হয় না। Deployment Stacks deny list-এ অমীমাংসিত পরিবেশের মানের সমস্যাও সমাধান করে, যখন সেই alpha ফিচার সক্রিয় থাকে। |
| Agents `beta.22` | মূল্যায়নকে মাইগ্রেট করে `azd ai eval`এ, অপ্টিমাইজেশনকে GA v1 API-তে পরিবর্তন করে, বহুবচন `toolboxes`আবশ্যক করে এবং managed-harness, voice ও long-running প্রিভিউ opt-in-গুলো আলাদা করে। পরিবেশভিত্তিক মডেল নির্বাচন ও toolbox প্রমাণীকরণের সমস্যাও সমাধান করে। |
| Agents `beta.23` | প্রকাশ করে `init --harness`; A2A 0.3 উত্তর আউটপুট, অবৈধ prompt-agent path/ইনফ্রাস্ট্রাকচার স্তরজুড়ে মডিউল, অ্যাক্টিভেশন-টাইমআউট ডায়াগনস্টিক এবং বজায় থাকা ডেভেলপার RBAC সতর্কতার সমস্যা সমাধান করে। |
| Evaluations `beta.2` | camelCase মূল্যায়ন কনফিগারেশন আবশ্যক করে, স্থির/সিমুলেটেড কথোপকথন তৈরি ও স্পষ্ট স্থানীয়-ফাইল উৎস যোগ করে, এবং ডেটাসেট পরিচয়/সংস্করণ পরিচালনা, গুণমান-গেটের গণনা ও ব্যর্থ রান-সংক্রান্ত ডায়াগনস্টিকের সমস্যা সমাধান করে। |

এজেন্ট অ্যাক্টিভেশন টাইমআউট **নয়** ডিপ্লয়মেন্ট ব্যর্থ হওয়ার প্রমাণ: আবার চেষ্টা করার আগে চেষ্টা করা সংস্করণ ও তার অবস্থা পরীক্ষা করুন। প্রভিশনিং সফল হলেও ডেভেলপার RBAC সতর্কতা থেকে যেতে পারে; ওই ডেভেলপার হিসেবে আহ্বান করার আগে অনুপস্থিত অ্যাক্সেসের সমাধান করুন।

উপরের beta সারিগুলো আগের সংশোধন ও মাইগ্রেশনের সীমারেখা বর্ণনা করে; নতুন প্রজেক্টকে ওই সংস্করণগুলোতে আটকে রাখার নির্দেশ নয়।

উৎস: [Foundry GA ঘোষণা](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/), [AZD রিলিজ](https://github.com/Azure/azure-dev/releases), [agents beta.23 রিলিজ](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.23), [agents beta.22 মাইগ্রেশন](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.22)এবং [evaluations beta.2 রিলিজ](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-evaluations_1.0.0-beta.2).

**বান্ডেলভুক্ত `skills` ও `connections` এক্সটেনশনগুলো কী?**

এগুলো মূল বান্ডেলের সঙ্গে ইনস্টল করা হয়, তবে ভিন্ন ভিন্ন উদ্দেশ্যে ব্যবহৃত হয়:

- **`azure.ai.skills`** — একটি **স্কিল** এজেন্টের জন্য পুনর্ব্যবহারযোগ্য আচরণগত নির্দেশিকা প্যাকেজ করে। নির্দেশনা কপি না করে পর্যালোচিত নির্দেশনাগুলো বিভিন্ন এজেন্টের মধ্যে ভাগ করে নিন। একটি স্কিল নিজে কোনো টুল বাস্তবায়ন করে না বা ডেটায় অ্যাক্সেস দেয় না; টুল চালানোর জন্য toolboxes ও অ্যাপ্লিকেশন কোড ব্যবহার করুন।
- **`azure.ai.connections`** — একটি **সংযোগ** হলো আপনার Foundry প্রজেক্ট থেকে এজেন্টের প্রয়োজনীয় কোনো বহিরাগত রিসোর্সে পরিচালিত লিংক—যেমন ডেটা উৎস (যেমন Azure AI Search), কোনো টুল এন্ডপয়েন্ট বা অন্য কোনো পরিষেবা। সংযোগগুলো কেন্দ্রীভূত করে *কোথায়* এবং *কীভাবে* এজেন্টরা ডেটা অ্যাক্সেস করে, যাতে ক্রেডেনশিয়াল ও এন্ডপয়েন্ট কোডজুড়ে ছড়িয়ে না থেকে এক জায়গায় নিয়ন্ত্রিতভাবে থাকে।

আপনার প্রথম এজেন্ট ডিপ্লয় করতে বান্ডেলের প্রতিটি সক্ষমতা কনফিগার করার প্রয়োজন নেই। এজেন্টগুলোর মধ্যে আচরণগত নির্দেশিকা ভাগ করতে স্কিল ব্যবহার করুন, আর বহিরাগত রিসোর্স ভাগ করতে সংযোগ ব্যবহার করুন।

### এর সাহায্যে এজেন্ট প্রজেক্ট শুরু করা `azd ai agent init`

এই `azd ai agent init` কমান্ডটি Microsoft Foundry এজেন্ট প্রজেক্টের কাঠামো তৈরি করে। Python 3.13+ ও বর্তমান uv দিয়ে চালানো যায় এমন কোড-ডিপ্লয়মেন্ট উদাহরণের জন্য অনুসরণ করুন [GA hosted-agent নির্দেশিকা](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)। নিচের কমান্ডগুলো বরং দেখায় কীভাবে গ্রহণ করবেন **আপনার নিজস্ব** বর্তমান `azure.yaml` প্রজেক্ট টেমপ্লেট; উল্লেখিত স্থানীয় টেমপ্লেটটি এই কোর্সে সরবরাহ করা হয়নি:

```bash
# Initialize a new agent project from a local project template
azd ai agent init --template ./templates/support-agent/azure.yaml

# Initialize and target a specific Foundry project
azd ai agent init --template ./templates/support-agent/azure.yaml --project-id <foundry-project-id>

# Adopt the template into a different directory
azd ai agent init --template ./templates/support-agent/azure.yaml --src ./agents/my-agent
```

**গুরুত্বপূর্ণ ফ্ল্যাগ:**

| ফ্ল্যাগ | বিবরণ |
|------|-------------|
| `-t, --template` | একটি `azure.yaml` প্রজেক্ট ডকুমেন্টের পাথ বা সমর্থিত GitHub URI |
| `-p, --project-id` | আপনার azd পরিবেশের জন্য বিদ্যমান Microsoft Foundry Project ID |
| `-s, --src` | তৈরি করা এজেন্টের জন্য সোর্স ডিরেক্টরি, অথবা প্রজেক্ট গ্রহণের সময় লক্ষ্য ডিরেক্টরি |
| `--deploy-mode code` | স্থানীয় কন্টেইনার তৈরি না করে দূরবর্তী Foundry বিল্ডের জন্য সোর্স আপলোড করুন |
| `--model-deployment` | শুরু করার সময় নামযুক্ত বিদ্যমান মডেল ডিপ্লয়মেন্ট পুনর্ব্যবহার করুন |
| `--kind` | একটি `hosted`, `prompt`, অথবা প্রিভিউ `prompt-voice` এজেন্ট |
| `--harness` | এর জন্য ঐচ্ছিক এক্সিকিউশন হারনেস `--kind prompt`; এর জন্য প্রিভিউ opt-in আবশ্যক |
| `-e, --environment` | যে azd পরিবেশ ব্যবহার করতে হবে |

`--manifest`/`-m` একটি অবচিত alias `--template`/`-t`এর; ফ্ল্যাগের নাম বদলালে পুরোনো manifest বর্তমান প্রজেক্ট ডকুমেন্টে রূপান্তরিত হয় না। `--host containerapp` বর্তমান agent-init ফ্ল্যাগ নয়। সাধারণ Container Apps অ্যাপ্লিকেশনের জন্য ব্যবহার করুন `azd init --template` যে টেমপ্লেটে ঘোষণা করা আছে `host: containerapp`.

ঠিক একটি `azure.ai.project` সার্ভিসসহ বিদ্যমান প্রজেক্টের জন্য, `azd ai agent add support-agent --file ./agents/support-agent.yaml` প্রভিশনিং বা ডিপ্লয় না করেই সরাসরি এজেন্টের সংজ্ঞা যোগ বা আপডেট করে। রানটাইম কমান্ড পুরোনো implicit `agent.yaml`/AgentManifest এবং নেস্টেড সার্ভিস `config:` সংজ্ঞা প্রত্যাখ্যান করে; সেগুলোকে বর্তমান `azure.ai.agent` সার্ভিসে মাইগ্রেট করুন। init যদি `cd` পরবর্তী ধাপ দেখায়, তবে `azd up`চালানোর আগে সেটি চালান: init আপনার shell-এর ডিরেক্টরি পরিবর্তন করে না।

**প্রোডাকশন টিপ**: ব্যবহার করুন `--project-id` বিদ্যমান Foundry প্রজেক্টে সরাসরি সংযোগ করতে, যাতে শুরু থেকেই আপনার এজেন্ট কোড ও ক্লাউড রিসোর্স যুক্ত থাকে।

#### ঐচ্ছিক প্রিভিউ ফিচার

Managed harness, voice এবং long-running invocation ডিফল্টভাবে আলাদাভাবে নিষ্ক্রিয় থাকে। আপনার **shell/CI প্রক্রিয়ার পরিবেশে**, সেট করুন, `azd env set`:

| এর সঙ্গে নয় | ফিচার |
|---------|------------------------------|
| প্রক্রিয়ার পরিবেশ ভেরিয়েবল (`init --kind prompt --harness ...`) | `AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` |
| Managed harness (`init --kind prompt-voice`) | `AZD_ALPHA_ENABLE_AGENTS_VOICE=true` |
| Voice | `AZD_ALPHA_ENABLE_AGENTS_LONG_RUNNING=true` |

Long-running invocation `export AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` উদাহরণস্বরূপ, প্রাসঙ্গিক কমান্ড চালানোর আগে Bash-এ ব্যবহার করুন `$env:AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS = "true"` অথবা PowerShell-এ। একটি সুইচ অন্যগুলো সক্রিয় করে না। দেখুন [প্রকাশিত agents README](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/README.md) সব প্রিভিউ সুইচ ও সীমাবদ্ধতার জন্য।

### এজেন্টের জীবনচক্র পরিচালনা

বান্ডেলের `azure.ai.agents` এক্সটেনশনটি স্থানীয় পরীক্ষা ও ডিপ্লয় করা এজেন্ট পরিচালনা সমর্থন করে। গুণমান পরিমাপ করতে আলাদাভাবে ইনস্টল করুন `azure.ai.evaluations` :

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

**এক নজরে জীবনচক্র:**

| ধাপ | কমান্ড | প্রোডাকশনে ব্যবহার |
|-------|---------|----------------|
| স্থানীয় পরীক্ষা | `azd ai agent run`, তারপর `azd ai agent invoke --local "Test prompt"` | ডিপ্লয়মেন্টের আগে অনুরোধ ও প্রতিক্রিয়া পরীক্ষা করুন; Azure মডেল কলের জন্য এখনও খরচ হয় |
| ডিপ্লয় | `azd deploy` | কোড মোডে, আপলোড করা সোর্স Foundry-তে দূর থেকে বিল্ড করুন |
| পরীক্ষা | `azd ai agent invoke` | রিলিজের আগে প্রতিক্রিয়া যাচাই ও লেটেন্সি পরিমাপ করুন |
| ডায়াগনসিস | `azd ai agent doctor`, `azd ai agent monitor --follow` | সেটআপ পরীক্ষা করুন/অনুমতি এবং এজেন্টের লগ স্ট্রিম করুন |
| পরিদর্শন | `azd ai agent endpoint show` | এন্ডপয়েন্ট প্রমাণীকরণ পর্যালোচনা করুন/কনফিগারেশন; দ্রুত ব্রেকিং পরিবর্তন শনাক্ত করুন |
| পরিমাপ | `azd ai eval init`, `generate`, `run start` | পুনরাবৃত্তিযোগ্য মূল্যায়ন নির্ধারণ, ডিপ্লয় ও সম্পাদন করুন |
| উন্নতি | `azd ai agent optimize --eval <evaluation-name> --optimize-model <optimizer-deployment>` | এজেন্ট অপ্টিমাইজ করতে সামঞ্জস্যপূর্ণ মূল্যায়ন পুনর্ব্যবহার করুন |
| পুনরুদ্ধার | `azd ai agent code download` | অডিটের জন্য ঠিক ডিপ্লয় করা সোর্স পুনরুদ্ধার করুন/রোলব্যাক |
| অবসান | `azd ai agent delete --force` | এজেন্ট ও এর সংস্করণগুলো পরিচ্ছন্নভাবে সরিয়ে ফেলুন |

> চালান `azd ai agent --help` আপনার ইনস্টল করা সংস্করণের কমান্ডগুলো পরীক্ষা করতে। বান্ডেলটি GA; আলাদাভাবে নিয়ন্ত্রিত প্রিভিউ ফিচারগুলো এখনও opt-in। পরিষ্কার করার আগে এজেন্ট মোছা ও প্রজেক্ট মোছার পার্থক্য বুঝে নিন: `azd down` নতুন তৈরি করা প্রজেক্টের রিসোর্স গ্রুপ মুছে দেয়, কিন্তু পুনর্ব্যবহৃত প্রজেক্টের রিসোর্স রেখে দেয়। অনুসরণ করুন [পরিষ্কার করার নির্দেশিকা](../chapter-02-ai-development/microsoft-foundry-integration.md#7-clean-up-deliberately).

`endpoint show` hosted, prompt ও voice এজেন্ট সমর্থন করে, তবে এন্ডপয়েন্ট আপডেট কেবল hosted এজেন্টের জন্য; workflow এজেন্ট সমর্থিত নয়। কোড ডাউনলোড ও উপরের hosted-agent অবসানের উদাহরণ প্রতিটি ধরনের এজেন্টের জন্য সাধারণ অপারেশন নয়।

#### মূল্যায়ন মাইগ্রেশন ও গুণমান যাচাই

agents **1.0.0-beta.22 (2026-10-23)**, পুরোনো `azd ai agent eval` কমান্ডগুলো আগের মূল্যায়ন কর্মপ্রবাহের পরিবর্তে মাইগ্রেশনের নির্দেশনা দেয়। পুরোনো `eval generate --dataset ...` উদাহরণগুলো কপি করবেন না: মূল্যায়ন এখন এর অধীনে রয়েছে **`azd ai eval`**.

ইনিশিয়ালাইজ করা এজেন্ট প্রজেক্টে, এই দিয়ে প্রমাণীকরণ করুন `azd auth login`, নির্বাচিত পরিবেশটি নিশ্চিত করুন/Foundry প্রজেক্ট, এবং ইনস্টল করুন `azure.ai.evaluations`. মডেল-ভিত্তিক স্কোরিংয়ের জন্য একটি বিচারক মডেল ডেপ্লয়মেন্ট প্রয়োজন; জেনারেশন ও কথোপকথন সিমুলেশনের জন্য নিজস্ব মডেল নির্বাচন করতে হতে পারে এবং এতে অতিরিক্ত খরচ হতে পারে।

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

GA ঘোষণার উদাহরণে, নির্বাচন করুন **ডেটাসেট এবং মূল্যায়নকারী** এবং **টার্ন** জেনারেশনের সময়, তারপর সেই পর্যালোচিত অ্যাসেটগুলো এবং একটি বিচারক মডেল ইনিশিয়ালাইজেশনের সময় নির্বাচন করুন। তৈরি করা অ্যাসেট ইতিমধ্যেই নিবন্ধিত হয়েছে ধরে না নিয়ে, প্রদর্শিত পরবর্তী ধাপগুলো অনুসরণ করুন। নতুন ডেটা তৈরি না করেও আপনি বিদ্যমান পর্যালোচিত ডেটাসেটের বিপরীতে ইনিশিয়ালাইজ করতে পারেন/রুব্রিক। মূল্যায়নের কনফিগারেশন সাধারণত থাকে `evals/azure.eval.yaml`-এ, যা উল্লেখ করা হয়েছে `azure.ai.eval` সার্ভিসের মাধ্যমে `azure.yaml`-এ। কী-গুলো হলো **camelCase** (`evaluationLevel`, `maxSamples`, `initializationParameters`, `dataMapping`); পুরোনো snake_case কনফিগারেশন কী প্রত্যাখ্যান করা হয়। উল্লেখিত কনফিগারেশনের ভেতরের পাথগুলো ওই ফাইলের সাপেক্ষে নির্ধারিত হয়, রিপোজিটরির মূল ডিরেক্টরির সাপেক্ষে নয়।

কথোপকথন মূল্যায়নের জন্য, বেছে নিন **স্ট্যাটিক** এজেন্ট চালু না করেই সম্পন্ন ট্রান্সক্রিপ্ট স্কোর করতে, অথবা **সিমুলেশন** সিনারিও সিড থেকে কথোপকথন তৈরি করতে। সিমুলেশনের জন্য একটি এজেন্ট টার্গেট, একটি সিমুলেটর মডেল এবং আলাদা বিচারক-মডেল নির্বাচন প্রয়োজন। স্বয়ংক্রিয়ভাবে চালানো কমান্ডের জন্য, এর তালিকাভুক্ত ইনপুটগুলো দিন `azd ai eval init --help` এবং `azd ai eval generate --help`; জেনারেশন মডেলটিই বিচারক বা সিমুলেটর মডেল—এমনটা ধরে নেবেন না।

CI-এর জন্য, একটি সুস্পষ্ট গুণমান নীতি কনফিগার করুন `azd ai eval run start --help` (`--fail-on`) এবং হোস্টের নন-জিরো এক্সিট কোডকে ব্যর্থতা হিসেবে ধরুন। একটি রান সম্পন্ন হলেই গুণমানের মানদণ্ড পূরণ হয়েছে—এমন নয়। ব্যর্থ/ত্রুটিযুক্ত সারি এবং ডায়াগনস্টিক পর্যালোচনা করুন; ফলাফলের সারির সংখ্যা অনুপস্থিত বা অসামঞ্জস্যপূর্ণ হলে তা সফলতার প্রমাণ নয়। নিবন্ধিত ডেটাসেট তাদের সার্ভিস পরিচয়/এবং সংস্করণ ধরে রাখে; `--max-samples` নিবন্ধিত ডেটাসেটের উপসেট তৈরি করতে পারে না। ইচ্ছাকৃতভাবে ছোট ডেটাসেট প্রকাশ করুন, অথবা সমর্থিত স্থানীয়-ফাইল উৎস ব্যবহার করুন।

```bash
# Example CI policy: at least 90% of all test cases must pass
azd ai eval run start --eval quality --wait --no-prompt --fail-on "pass-rate=0.9"
```

পাস-রেট গেটে মোট টেস্ট কেসের মধ্যে পাস করা টেস্ট কেসের অনুপাত ব্যবহার করা হয়; ব্যর্থ, ত্রুটিযুক্ত, এড়িয়ে যাওয়া এবং অন্যভাবে পাস না করা সারিগুলোও এর বিপক্ষে গণনা হয়। এমন কিছুর সঙ্গে গেট একত্রে ব্যবহার করবেন না `--no-wait`, যা রায় পাওয়ার আগেই ফিরে আসে।

#### অপ্টিমাইজেশন কনফিগারেশন মাইগ্রেশন

অপ্টিমাইজেশন এখন GA v1 API ব্যবহার করে। সামঞ্জস্যপূর্ণ কোনো **টার্ন-স্তরের, ডেটাসেট-ভিত্তিক** মূল্যায়ন নতুন ওয়ার্কফ্লো থেকে পুনরায় ব্যবহার করতে:

```bash
# Replace placeholders with the evaluation name and optimizer model deployment
azd ai agent optimize --eval-config ./evals/azure.eval.yaml --eval <evaluation-name> --optimize-model <optimizer-deployment>
```

`--eval` একটি মূল্যায়ন নির্বাচন করে; `--eval-config` তার কনফিগারেশন ফাইল নির্বাচন করে (ফাইল-ভিত্তিক সংজ্ঞাসহ). `--config` বরং একটি ব্যবহার করে **স্বতন্ত্র অপ্টিমাইজেশন API অনুরোধ** YAML অথবা JSON-এ। পুরোনো এজেন্ট `eval.yaml` অথবা নতুন `azure.eval.yaml` পাস করবেন না `--config`-এ, এবং একত্রে ব্যবহার করবেন না `--config` এর সঙ্গে `--eval`/`--eval-config`। কথোপকথন, ট্রেস-ভিত্তিক বা সিমুলেশন মূল্যায়ন ডেটাসেট-ভিত্তিক অপ্টিমাইজেশন শর্টকাটের বিকল্প নয়; এসব পরিস্থিতির জন্য সমর্থিত অপ্টিমাইজেশন অনুরোধের ফরম্যাট ব্যবহার করুন। প্রয়োগ বা ডেপ্লয় করার আগে প্রার্থী সংস্করণগুলো পর্যালোচনা করুন।

দেখুন [পর্যালোচিত রিলিজের মূল্যায়ন রেফারেন্স](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-evaluations_1.0.0-beta.2/cli/azd/extensions/azure.ai.evaluations/README.md) এবং [পর্যালোচিত রিলিজের অপ্টিমাইজেশন কমান্ডের সোর্স](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/internal/cmd/optimize.go) সুনির্দিষ্ট বিকল্পগুলোর জন্য।

#### শুধু-পঠনযোগ্য হোস্টেড-এজেন্ট ডেপ্লয়মেন্ট প্রিভিউ

বিদ্যমান Foundry-সংযুক্ত পরিবেশে, যেখানে একটি সমন্বিত `azure.ai.agent` সার্ভিসের `kind: hosted`রয়েছে, ডেপ্লয় করার আগে সমর্থিত কনফিগারেশন তুলনা করুন:

```bash
azd deploy <service-name> --preview --no-prompt
```

এই প্রিভিউ এজেন্ট ডেপ্লয় করে না। এটি সম্পূর্ণ অবকাঠামো/নিরাপত্তা পার্থক্য-নিরূপণ নয়: প্রম্পট/ভয়েস/ওয়ার্কফ্লো এজেন্ট, পুরোনো কনফিগারেশন বিন্যাস এবং কিছু হোস্টেড সেটিংস এর আওতার বাইরে। একটি `unknown` ফলাফল ডেপ্লয় করার অনুমোদন নয়। স্বতন্ত্র `azd ai agent deploy` বা এজেন্ট `--dry-run` কমান্ড নেই; মূল ডেপ্লয়মেন্ট ওয়ার্কফ্লো ব্যবহার করুন।

### মডেল কনটেক্সট প্রোটোকল (MCP) সহ `azd mcp`

AZD-তে MCP সার্ভারের জন্য বিল্ট-ইন সমর্থন রয়েছে (আলফা)-তে, যা AI এজেন্ট ও টুলকে একটি মানসম্মত প্রোটোকলের মাধ্যমে আপনার Azure রিসোর্সের সঙ্গে কাজ করতে সক্ষম করে:

```bash
# Start the MCP server for your project
azd mcp start

# Review current Copilot consent rules for tool execution
azd copilot consent list
```

MCP সার্ভারটি আপনার azd প্রজেক্টের কনটেক্সট—পরিবেশ, সার্ভিস এবং Azure রিসোর্স—AI-চালিত ডেভেলপমেন্ট টুলের কাছে উন্মুক্ত করে। এর ফলে সম্ভব হয়:

- **AI-সহায়তাপ্রাপ্ত ডেপ্লয়মেন্ট**: কোডিং এজেন্টকে আপনার প্রজেক্টের অবস্থা জানতে এবং ডেপ্লয়মেন্ট চালু করতে দিন
- **রিসোর্স শনাক্তকরণ**: AI টুল জানতে পারে আপনার প্রজেক্ট কোন Azure রিসোর্স ব্যবহার করে
- **পরিবেশ ব্যবস্থাপনা**: এজেন্ট ডেভেলপমেন্ট/স্টেজিং/এবং প্রোডাকশন পরিবেশের মধ্যে পরিবর্তন করতে পারে

### এর মাধ্যমে অবকাঠামো তৈরি `azd infra generate`

প্রোডাকশন AI ওয়ার্কলোডের জন্য, স্বয়ংক্রিয় প্রভিশনিংয়ের ওপর নির্ভর না করে আপনি Infrastructure as Code তৈরি ও কাস্টমাইজ করতে পারেন:

```bash
# Generate supported infrastructure for this project type
azd infra generate
```

সমর্থন প্রজেক্ট/হোস্ট এবং ইনস্টল করা প্রোভাইডারের ওপর নির্ভর করে; এটি যেকোনো Azure রিসোর্সের সাধারণ রিভার্স-ইঞ্জিনিয়ারিং কমান্ড নয়, কিংবা Bicep ও Terraform—দুটিই তৈরি করার নিশ্চয়তাও দেয় না। চালান `azd infra generate --help` এবং তৈরি করা ফরম্যাট পরিদর্শন করুন। সমর্থিত হলে, IaC ডিস্কে লিখে আপনি:
- ডেপ্লয় করার আগে অবকাঠামো পর্যালোচনা ও অডিট করতে পারবেন
- কাস্টম নিরাপত্তা নীতি যোগ করতে পারবেন (নেটওয়ার্ক নিয়ম, প্রাইভেট এন্ডপয়েন্ট)
- বিদ্যমান IaC পর্যালোচনা প্রক্রিয়ার সঙ্গে একীভূত করতে পারবেন
- অ্যাপ্লিকেশন কোড থেকে আলাদাভাবে অবকাঠামোর পরিবর্তন সংস্করণ নিয়ন্ত্রণে রাখতে পারবেন

### প্রোডাকশন লাইফসাইকেল হুক

AZD হুকের মাধ্যমে ডেপ্লয়মেন্ট লাইফসাইকেলের প্রতিটি পর্যায়ে কাস্টম লজিক যুক্ত করা যায়—প্রোডাকশন AI ওয়ার্কফ্লোর জন্য যা অত্যন্ত গুরুত্বপূর্ণ:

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

**AI ওয়ার্কলোডের জন্য প্রস্তাবিত প্রোডাকশন হুক:**

| হুক | ব্যবহারের ক্ষেত্র |
|------|----------|
| `preprovision` | AI মডেল সক্ষমতার জন্য সাবস্ক্রিপশন কোটা যাচাই করুন |
| `postprovision` | প্রাইভেট সংযোগ এবং প্রয়োজনীয় রিসোর্স আউটপুট যাচাই করুন |
| `predeploy` | AI নিরাপত্তা পরীক্ষা চালান, প্রম্পট টেমপ্লেট যাচাই করুন |
| `postdeploy` | এজেন্টের প্রতিক্রিয়া স্মোক টেস্ট করুন, মডেল সংযোগ যাচাই করুন |

### CI/CD পাইপলাইন কনফিগারেশন

প্রথমে প্রজেক্টটি স্থানীয়ভাবে যাচাই করুন এবং একটি সফল `azd up`সম্পন্ন করুন। তারপর ব্যবহার করুন `azd pipeline config` নিরাপদ Azure প্রমাণীকরণসহ GitHub Actions বা Azure Pipelines-এর সঙ্গে সংযোগ করতে:

```bash
# Configure CI/CD pipeline (interactive)
azd pipeline config

# Configure with a specific provider
azd pipeline config --provider github
```

এই কমান্ডটি:
- একটি পাইপলাইন আইডেন্টিটি তৈরি বা কনফিগার করে; তৈরি করা রোলের পরিধি/ও অনুমতিগুলো পর্যালোচনা করুন—সর্বনিম্ন-অধিকার নীতি নিশ্চিত ধরে নেবেন না
- ফেডারেটেড ক্রেডেনশিয়াল কনফিগার করে (কোনো সংরক্ষিত সিক্রেট ছাড়াই)
- আপনার পাইপলাইন ডেফিনিশন ফাইল তৈরি বা হালনাগাদ করে
- আপনার CI-তে প্রয়োজনীয় পরিবেশ ভেরিয়েবল সেট করে/CD সিস্টেমে

#### ধাপে ধাপে: আপনার প্রথম GitHub Actions পাইপলাইন

কাজ করা azd প্রজেক্ট থেকে শুরু করে প্রতিটি পুশে স্বয়ংক্রিয় ডেপ্লয়মেন্ট পর্যন্ত সম্পূর্ণ নির্দেশিকা এখানে রয়েছে।

**1. নিশ্চিত করুন আপনার প্রজেক্ট GitHub-এ আছে**

```bash
git init
git add .
git commit -m "Initial azd project"
gh repo create my-ai-app --private --source=. --push
```

**2. পাইপলাইন কনফিগারেশন চালান**

```bash
azd pipeline config --provider github
```

azd ইন্টারঅ্যাকটিভভাবে:
- কোন Azure সাবস্ক্রিপশন ও পরিবেশ টার্গেট করবেন তা জিজ্ঞাসা করবে
- একটি Entra **অ্যাপ রেজিস্ট্রেশন + সার্ভিস প্রিন্সিপাল** পাইপলাইনের জন্য তৈরি করবে
- সেট আপ করবে **ফেডারেটেড ক্রেডেনশিয়াল (OIDC)**—যাতে GitHub স্বল্পমেয়াদি টোকেন দিয়ে Azure-এ প্রমাণীকরণ করে এবং **কোনো সিক্রেট সংরক্ষিত না থাকে**
- প্রয়োজনীয় **ভেরিয়েবলগুলো** আপনার GitHub রিপোতে পুশ করবে (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`, `AZURE_ENV_NAME`, `AZURE_LOCATION`)

**3. তৈরি করা ওয়ার্কফ্লোটি বুঝুন**

সমর্থিত টেমপ্লেটের জন্য, কনফিগার করুন/পর্যালোচনা করুন `.github/workflows/azure-dev.yml`। নিচের Foundry উদাহরণে checkout, OIDC sign-in এবং টার্গেট পরিবেশের সেটিংস অক্ষুণ্ণ রাখা হয়েছে; রানারেও GA বান্ডল ও evaluations ইনস্টল করা হয়। আপনার অ্যাপের টুলচেইন ও অবকাঠামো-প্রোভাইডারের প্রয়োজনীয়তা যোগ করুন; Terraform-এর ক্ষেত্রে, তৈরি করা সেটআপ, রিমোট-স্টেট এবং প্রমাণীকরণ ধাপগুলো রাখুন। পর্যালোচিত AZD সংস্করণ বেছে নিয়ে 1.37.0 বা তার বেশি সংস্করণ নির্দিষ্ট করুন; এই অংশে ঘোষণায় উল্লেখিত ন্যূনতম সংস্করণ ব্যবহার করা হয়েছে।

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

মূল্যায়ন ধাপটির জন্য কমিট করা `evals/azure.eval.yaml`এবং এর মধ্যে থাকা সার্ভিস রেফারেন্স প্রয়োজন `azure.yaml`; পাশাপাশি পর্যালোচিত, অ-গোপনীয় পরীক্ষার অ্যাসেট এবং উল্লেখিত ডেটাসেট, মূল্যায়নকারী ও মডেল ডেপ্লয়মেন্টে পাইপলাইনের অ্যাক্সেসও দরকার। কনফিগার করুন `quality` এই ধাপটি সক্রিয় করার আগে মূল্যায়নটি; আপনার প্রজেক্টে এটি ব্যবহার না হলে ধাপটি এবং evaluations ইনস্টল—দুটিই বাদ দিন। শুধু রান সম্পন্ন হওয়া গুণমানের গেট নয়: এই উদাহরণে সব কেসের অন্তত 90% পাস করা আবশ্যক।

প্রতিটি পর্যায়ের জন্য আলাদা AZD পরিবেশ এবং যথাযথ অনুমোদন ব্যবহার করুন। কনকারেন্সি গ্রুপটি শুধু এই ওয়ার্কফ্লোর ভেতর ক্রমানুসারে কাজ চালায়; একই এজেন্ট আপডেট করা অন্য টুল বা রিপোজিটরির কাজ নয়। পাইপলাইন আইডেন্টিটিকে প্রয়োজনীয় রিসোর্স ও Foundry অনুমতি দিন এবং প্রয়োজনীয় রানটাইম ক্রেডেনশিয়াল কমিট করা কনফিগারেশনে নয়, সিক্রেটসে রাখুন। দেখুন [সম্পূর্ণ Foundry CI/CD নির্দেশিকা](https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli) প্রোভাইডার-নির্দিষ্ট প্রয়োজনীয়তার জন্য।

**4. এটি কাজ করছে কিনা যাচাই করুন**

```bash
# Push a change to trigger the pipeline
git commit -am "Trigger pipeline" --allow-empty
git push
```

আপনার GitHub রিপোর **Actions** ট্যাবে গিয়ে ওয়ার্কফ্লো চলতে দেখুন `azd provision` এবং `azd deploy` স্বয়ংক্রিয়ভাবে।

> **ফেডারেটেড ক্রেডেনশিয়াল কেন গুরুত্বপূর্ণ:** পুরোনো পাইপলাইনগুলোতে GitHub-এ একটি ক্লায়েন্ট সিক্রেট সংরক্ষিত থাকত। OIDC ফেডারেটেড ক্রেডেনশিয়াল সেই সিক্রেট পুরোপুরি সরিয়ে দেয়—GitHub রানটাইমে স্বল্পমেয়াদি টোকেন চায়, যা অধিক নিরাপদ এবং রোটেট বা ফাঁস হওয়ার ঝুঁকিও নেই। এটিই ডিফল্টভাবে `azd pipeline config` সেট আপ করা হয়।

> **সিক্রেট বনাম ভেরিয়েবল:** সংবেদনশীল নয় এমন আইডেন্টিফায়ার (`AZURE_CLIENT_ID`ইত্যাদি) রিপোর **ভেরিয়েবল**. আপনার অ্যাপের বিল্ডের সময় সত্যিই কোনো সিক্রেট লাগলে, সেটিকে GitHub **সিক্রেট** হিসেবে যোগ করুন এবং এটি উল্লেখ করুন `${{ secrets.NAME }}`দিয়ে—তবে রানটাইমে Key Vault + managed identity ব্যবহার করাই শ্রেয় (দেখুন [অধ্যায় 3](../chapter-03-configuration/authsecurity.md)).

**পাইপলাইন কনফিগারসহ প্রোডাকশন ওয়ার্কফ্লো:**

```bash
# 1. Set up production environment
azd env new production
azd env set AZURE_OPENAI_CAPACITY 100

# 2. Configure the pipeline
azd pipeline config --provider github

# 3. Review the generated trigger, provisioning/deployment steps, and approvals
```

#### ধাপে ধাপে: Azure DevOps Pipelines

GitHub Actions-এর বদলে Azure DevOps পছন্দ করেন? azd এটি নেটিভভাবে সমর্থন করে `azdo` প্রোভাইডারের মাধ্যমে। প্রক্রিয়াটি প্রায় একই—azd পাইপলাইন ফাইল তৈরি করে, একটি সার্ভিস কানেকশন বানায় এবং প্রমাণীকরণ যুক্ত করে।

**1. নিশ্চিত করুন আপনার একটি Azure DevOps প্রজেক্ট আছে**

আপনার একটি অর্গানাইজেশন এবং একটি প্রজেক্ট লাগবে `https://dev.azure.com/<your-org>`-এ। একটি Personal Access Token তৈরি করুন (PAT) এই **Build (Read & execute)**, **Code (Read & write)**, এবং **Service Connections (Read, query & manage)** স্কোপসহ—azd আপনাকে এটি দিতে বলবে।

**2. পাইপলাইন কনফিগার করুন**

```bash
azd pipeline config --provider azdo
```

azd যা করবে:
- আপনার Azure DevOps অর্গানাইজেশন ও প্রজেক্ট জানতে চাইবে
- তৈরি করবে (অথবা পুনরায় ব্যবহার করবে) একটি **সার্ভিস কানেকশন** সার্ভিস প্রিন্সিপাল ব্যবহার করে Azure-এর সঙ্গে
- কনফিগার করবে **ওয়ার্কলোড আইডেন্টিটি ফেডারেশন (OIDC)** যাতে কোনো ক্লায়েন্ট সিক্রেট সংরক্ষিত না থাকে
- একটি পাইপলাইন ডেফিনিশন কনফিগার করবে (সাধারণত `.azdo/pipelines/azure-dev.yml`) প্রজেক্টের পাইপলাইন টেমপ্লেট থেকে

**3. তৈরি করা পাইপলাইন পর্যালোচনা করুন**

প্রজেক্টের তৈরি করা পাইপলাইন ব্যবহার করুন, যার মধ্যে রয়েছে **Azure সার্ভিস কানেকশন এবং AZD প্রমাণীকরণ ধাপ**. অফিশিয়াল [Azure Pipelines সেটআপ নির্দেশিকায়](https://learn.microsoft.com/azure/developer/azure-developer-cli/pipeline-azure-pipelines) নিচের ইনস্টলার অংশটি দেখানো হয়েছে; এটি শুধু **ইনস্টলেশন**, —এটি প্রমাণীকরণসহ চালানোর উপযোগী ডেপ্লয়মেন্ট ওয়ার্কফ্লো নয়:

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

আপনার প্রতিষ্ঠানে ওই টাস্কটি না থাকলে AZD Azure DevOps এক্সটেনশন ইনস্টল করুন। Foundry জবের ক্ষেত্রে AZD 1.37.0+ আছে কিনা যাচাই করুন এবং রানারে ইনস্টল করুন `microsoft.foundry` ; মূল্যায়ন প্রয়োজন হলে আরও ইনস্টল করুন `azure.ai.evaluations` । প্রমাণীকরণ ছাড়া শুধু `azd provision`/`azd deploy` শেল ধাপগুলো কপি করবেন না: সার্ভিস কানেকশন কনফিগার করা থাকলেই প্রতিটি প্রক্রিয়া স্বয়ংক্রিয়ভাবে AZD-তে লগ ইন করে না। তৈরি করা টেমপ্লেটের OIDC লগইন ও অনুমোদিত টাস্ক কনটেক্সট অনুসরণ করুন এবং নির্বাচিত পরিবেশ/সাবস্ক্রিপশন/অবস্থান সরবরাহ করুন।

**4. ভেরিয়েবলগুলো কোথা থেকে আসে**

azd পরিবেশের মানগুলো সংরক্ষণ করে (`AZURE_ENV_NAME`, `AZURE_LOCATION`, `AZURE_SUBSCRIPTION_ID`) হিসেবে একটি **ভেরিয়েবল গ্রুপ** Azure DevOps-এ, যাতে পাইপলাইন সেগুলো পড়তে পারে। এখানে সেগুলো দেখা ও সম্পাদনা করা যায় **Pipelines → Library**.

> **GitHub-এর মতোই OIDC-এর সুবিধা:** এই `azdo` প্রোভাইডারও ডিফল্টভাবে ওয়ার্কলোড আইডেন্টিটি ফেডারেশন কনফিগার করে, তাই সার্ভিস কানেকশনে কোনো ক্লায়েন্ট সিক্রেট সংরক্ষিত থাকে না—Azure DevOps রানটাইমে স্বল্পমেয়াদি টোকেন বিনিময় করে। পাস করুন `--auth-type client-credentials` শুধু তখনই, যখন আপনার প্রতিষ্ঠান এখনো OIDC ব্যবহার করতে পারে না।

**5. এটি চালান**

```bash
git commit -am "Add Azure DevOps pipeline" --allow-empty
git push
```

খুলুন **Pipelines** Azure DevOps-এ, দেখতে `azd provision` এবং `azd deploy` চালান।

### এর মাধ্যমে কম্পোনেন্ট যোগ করা `azd add`

বিদ্যমান প্রজেক্টে ধাপে ধাপে Azure সার্ভিস যোগ করুন:

```bash
# Add a new service component interactively
azd add
```

প্রোডাকশন AI অ্যাপ্লিকেশন সম্প্রসারণে এটি বিশেষভাবে কার্যকর—যেমন, বিদ্যমান ডেপ্লয়মেন্টে ভেক্টর সার্চ সার্ভিস, নতুন এজেন্ট এন্ডপয়েন্ট বা মনিটরিং কম্পোনেন্ট যোগ করা।

## অতিরিক্ত রিসোর্স

- **Azure Well-Architected Framework**: [AI ওয়ার্কলোড নির্দেশিকা](https://learn.microsoft.com/azure/well-architected/ai/)
- **Microsoft Foundry Documentation**: [অফিশিয়াল ডকুমেন্টেশন](https://learn.microsoft.com/azure/ai-studio/)
- **কমিউনিটি টেমপ্লেট**: [Azure Samples](https://github.com/Azure-Samples)
- **Discord কমিউনিটি**: [#Azure চ্যানেল](https://discord.gg/microsoft-azure)
- **Azure-এর জন্য Agent Skills**: [microsoft/skills.sh-এ github-copilot-for-azure](https://skills.sh/microsoft/github-copilot-for-azure) - Azure AI, Foundry, ডেপ্লয়মেন্ট, খরচ অপ্টিমাইজেশন ও ডায়াগনস্টিকের জন্য পুনর্ব্যবহারযোগ্য এজেন্ট স্কিল। আপনার এডিটরে ইনস্টল করুন:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

**অধ্যায় নেভিগেশন:**
- **📚 কোর্সের হোম**: [AZD For Beginners](../../README.md)
- **📖 বর্তমান অধ্যায়**: অধ্যায় 8 - প্রোডাকশন ও এন্টারপ্রাইজ প্যাটার্ন
- **⬅️ পূর্ববর্তী অধ্যায়**: [অধ্যায় ৭: সমস্যা সমাধান](../chapter-07-troubleshooting/debugging.md)
- **⬅️ আরও সম্পর্কিত**: [এআই ওয়ার্কশপ ল্যাব](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 কোর্স সম্পন্ন**: [নতুনদের জন্য AZD](../../README.md)

**মনে রাখুন**: প্রোডাকশন এআই ওয়ার্কলোডের জন্য সতর্ক পরিকল্পনা, পর্যবেক্ষণ এবং ধারাবাহিক অপ্টিমাইজেশন প্রয়োজন। এই প্যাটার্নগুলো দিয়ে শুরু করুন এবং আপনার নির্দিষ্ট প্রয়োজন অনুযায়ী সেগুলো মানিয়ে নিন।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->