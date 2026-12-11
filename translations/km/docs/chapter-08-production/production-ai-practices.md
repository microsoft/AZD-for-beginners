# ការអនុវត្តល្អបំផុតសម្រាប់បន្ទុកការងារ AI ក្នុងបរិស្ថានផលិតកម្មដោយប្រើ AZD

**ការរុករកជំពូក:**
- **📚 ទំព័រដើមវគ្គសិក្សា**: [AZD សម្រាប់អ្នកចាប់ផ្តើម](../../README.md)
- **📖 ជំពូកបច្ចុប្បន្ន**: ជំពូកទី 8 - លំនាំផលិតកម្ម និងសហគ្រាស
- **⬅️ ជំពូកមុន**: [ជំពូកទី 7៖ ការដោះស្រាយបញ្ហា](../chapter-07-troubleshooting/debugging.md)
- **⬅️ ពាក់ព័ន្ធផងដែរ**: [មន្ទីរពិសោធន៍សិក្ខាសាលា AI](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 បញ្ចប់វគ្គសិក្សា**: [AZD សម្រាប់អ្នកចាប់ផ្តើម](../../README.md)

## ទិដ្ឋភាពទូទៅ

មគ្គុទ្ទេសក៍នេះពន្យល់អំពីលំនាំរចនា AI សម្រាប់ផលិតកម្មដោយប្រើ Azure Developer CLI (AZD). វាជាឯកសារយោងសម្រាប់ការរចនា មិនមែនជាកម្មវិធីដែលអាចដាក់ពង្រាយបាន ឬវិញ្ញាបនបត្រសម្រាប់ផលិតកម្មទេ។

**ព្រំដែននៃឧទាហរណ៍:** លុះត្រាតែបានពិពណ៌នាយ៉ាងច្បាស់ថាពេញលេញ បំណែក Bicep សន្មតថាមានប៉ារ៉ាម៉ែត្រ និងធនធានដែលបានយោងពីគំរូដែលផ្ទុកវា។ វាមិនរាប់បញ្ចូលរូបភាពម៉ាស៊ីន/គម្រោង អត្តសញ្ញាណ ការផ្ដល់តួនាទី DNS លទ្ធផល និងការរួមបញ្ចូលចាំបាច់ផ្សេងទៀតទេ។ ផ្លូវសេវា YAML និងស្គ្រីបតេស្ត/របស់ hook គឺជាឯកសារឧទាហរណ៍ដែលត្រូវបង្កើតនៅក្នុង **កម្មវិធីផ្ទាល់ខ្លួនរបស់អ្នក**; វាមិនត្រូវបានផ្ដល់ដោយវគ្គសិក្សានេះទេ។ ប្រើគំរូ AZD ដែលដំណើរការបានជាមូលដ្ឋាន ចងក្រងហេដ្ឋារចនាសម្ព័ន្ធពេញលេញ ហើយសាកល្បងវាក្នុងបរិស្ថានដាច់ដោយឡែក មុនដាក់ឱ្យប្រើក្នុងផលិតកម្ម។

## បញ្ហាសំខាន់ៗដែលត្រូវបានដោះស្រាយ

កង្វល់ទូទៅក្នុងផលិតកម្មរួមមាន ការដាក់ពង្រាយសេវាច្រើន ការគ្រប់គ្រងអត្តសញ្ញាណ និងសម្ងាត់ ការធ្វើមាត្រដ្ឋាន ការគ្រប់គ្រងថ្លៃដើម និងការត្រួតពិនិត្យ។ មិនមានការអះអាងអំពីអត្រាប្រេវ៉ាឡង់ដែលបានវាស់វែងទេ។

## លំនាំស្ថាបត្យកម្មសម្រាប់ AI ក្នុងផលិតកម្ម

### លំនាំទី 1៖ ស្ថាបត្យកម្ម AI បែបមីក្រូសេវា

**ពេលណាគួរប្រើ**: កម្មវិធី AI ស្មុគស្មាញដែលមានសមត្ថភាពច្រើន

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

**ការអនុវត្ត AZD**:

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

### លំនាំទី 2៖ ដំណើរការ AI ផ្អែកលើព្រឹត្តិការណ៍

**ពេលណាគួរប្រើ**: ដំណើរការជាបាច់ ការវិភាគឯកសារ លំហូរការងារមិនសមកាលកម្ម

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

វាបង្កើតតែបំណែក namespace ប៉ុណ្ណោះ មិនមែន hubs, queues, subscriptions ឬ Function triggers ទេ។ Function ដែលអាចដំណើរការបានក៏ត្រូវការគម្រោង hosting, runtime/ការកំណត់ storage អត្តសញ្ញាណដែលភ្ជាប់មកជាមួយ RBAC និងការចូលប្រើបណ្តាញ។ សេចក្ដីយោង Key Vault ត្រូវការសិទ្ធិអាន secret; URL endpoint មិនមែនជាព័ត៌មានសម្ងាត់ទេ។

## ការគិតអំពីសុខភាពរបស់ AI Agent

នៅពេលកម្មវិធីបណ្ដាញបែបប្រពៃណីខូច រោគសញ្ញាគឺស្គាល់ច្បាស់៖ ទំព័រមិនផ្ទុក API បង្ហាញកំហុស ឬការដាក់ពង្រាយបរាជ័យ។ កម្មវិធីដែលប្រើ AI អាចខូចតាមរបៀបទាំងនេះដូចគ្នា—ប៉ុន្តែវាក៏អាចដំណើរការខុសតាមរបៀបមិនសូវច្បាស់ ដែលមិនបង្ហាញសារកំហុសជាក់លាក់ផងដែរ។

ផ្នែកនេះជួយអ្នកបង្កើតគំរូគិតសម្រាប់ការត្រួតពិនិត្យបន្ទុកការងារ AI ដើម្បីឱ្យអ្នកដឹងថាត្រូវមើលកន្លែងណា នៅពេលអ្វីៗមិនដំណើរការដូចការរំពឹងទុក។

### ភាពខុសគ្នានៃសុខភាព Agent និងសុខភាពកម្មវិធីបែបប្រពៃណី

កម្មវិធីបែបប្រពៃណីក៏អាចមានកំហុសភាពត្រឹមត្រូវដែលមិនងាយសម្គាល់ដែរ។ AI agent បន្ថែមគុណភាពចម្លើយដែលមិនកំណត់ជាមុន ទៅលើបញ្ហាភាពអាចប្រើបាន និងភាពត្រឹមត្រូវធម្មតា។ គិតអំពីសុខភាព agent ជាពីរស្រទាប់៖

| ស្រទាប់ | អ្វីដែលត្រូវតាមដាន | កន្លែងដែលត្រូវមើល |
|-------|--------------|---------------|
| **សុខភាពហេដ្ឋារចនាសម្ព័ន្ធ** | តើសេវាកំពុងដំណើរការទេ? តើធនធានត្រូវបានផ្ដល់រួចហើយទេ? តើអាចចូលដល់ endpoint បានទេ? | `azd monitor`, សុខភាពធនធាននៅ Azure Portal, កំណត់ហេតុ container/app |
| **សុខភាពឥរិយាបថ** | តើ agent ឆ្លើយតបបានត្រឹមត្រូវទេ? តើចម្លើយទាន់ពេលវេលាទេ? តើការហៅ model ដំណើរការត្រឹមត្រូវទេ? | ដាន Application Insights រង្វាស់ភាពយឺតយ៉ាវនៃការហៅ model កំណត់ហេតុគុណភាពចម្លើយ |

សុខភាពហេដ្ឋារចនាសម្ព័ន្ធគឺជារឿងដែលធ្លាប់ស្គាល់—វាដូចគ្នាសម្រាប់កម្មវិធី azd គ្រប់ប្រភេទ។ សុខភាពឥរិយាបថគឺជាស្រទាប់ថ្មីដែលបន្ទុកការងារ AI បន្ថែមមក។

### កន្លែងដែលត្រូវមើល នៅពេលកម្មវិធី AI មិនដំណើរការដូចការរំពឹងទុក

ប្រសិនបើកម្មវិធី AI របស់អ្នកមិនផ្ដល់លទ្ធផលដែលអ្នករំពឹងទុក នេះជាបញ្ជីត្រួតពិនិត្យជាគំនិត៖

1. **ចាប់ផ្ដើមពីមូលដ្ឋាន.** តើកម្មវិធីកំពុងដំណើរការទេ? តើវាអាចចូលដល់ dependency របស់វាបានទេ? សូមពិនិត្យ `azd monitor` និងសុខភាពធនធាន ដូចដែលអ្នកធ្វើសម្រាប់កម្មវិធីណាមួយដែរ។
2. **ពិនិត្យការតភ្ជាប់ model.** តើកម្មវិធីរបស់អ្នកកំពុងហៅ AI model បានដោយជោគជ័យទេ? ការហៅ model ដែលបរាជ័យ ឬអស់ពេល គឺជាមូលហេតុទូទៅបំផុតនៃបញ្ហាកម្មវិធី AI ហើយវានឹងបង្ហាញនៅក្នុងកំណត់ហេតុកម្មវិធីរបស់អ្នក។
3. **ពិនិត្យធាតុបញ្ចូល និងការផ្ដល់មូលដ្ឋានដោយសុវត្ថិភាព.** ចម្លើយខុសអាចបណ្ដាលមកពីការទាញយកព័ត៌មាន សេចក្ដីណែនាំ ដែនកំណត់របស់ model ឬការប្រតិបត្តិ tool។ ប្រើទិន្នន័យវិនិច្ឆ័យដែលបានគ្រប់គ្រងសិទ្ធិចូលប្រើ និងលាក់ព័ត៌មានសម្គាល់អត្តសញ្ញាណ; កុំបើកការកត់ត្រា prompt/និងចម្លើយដោយមិនរើសក្នុងផលិតកម្ម។
4. **ពិនិត្យភាពយឺតយ៉ាវនៃចម្លើយ.** ការហៅ AI model យឺតជាងការហៅ API ធម្មតា។ ប្រសិនបើកម្មវិធីរបស់អ្នកដំណើរការយឺត សូមពិនិត្យថាតើពេលវេលាឆ្លើយតបរបស់ model បានកើនឡើងឬអត់—វាអាចបង្ហាញពីការកំណត់អត្រា ដែនកំណត់សមត្ថភាព ឬការកកស្ទះកម្រិតតំបន់។
5. **តាមដានសញ្ញាចំណាយ.** ការកើនឡើងដែលមិនរំពឹងទុកនៃការប្រើប្រាស់ token ឬការហៅ API អាចបង្ហាញពីរង្វិលជុំ prompt ដែលកំណត់មិនត្រឹមត្រូវ ឬការសាកល្បងម្ដងទៀតច្រើនហួសកម្រិត។

អ្នកមិនចាំបាច់ស្ទាត់ជំនាញឧបករណ៍ observability ភ្លាមៗទេ។ ចំណុចសំខាន់គឺកម្មវិធី AI មានស្រទាប់ឥរិយាបថបន្ថែមដែលត្រូវតាមដាន ហើយការត្រួតពិនិត្យដែលមានស្រាប់របស់ azd (`azd monitor`) ផ្ដល់ចំណុចចាប់ផ្ដើមសម្រាប់ស៊ើបអង្កេតស្រទាប់ទាំងពីរ។

---

## ការអនុវត្តល្អបំផុតសម្រាប់សុវត្ថិភាព

### 1. គំរូសុវត្ថិភាព Zero-Trust

**យុទ្ធសាស្ត្រអនុវត្ត**:
- មិនមានការទំនាក់ទំនងរវាងសេវាដោយគ្មានការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ
- ការហៅ API ទាំងអស់ប្រើ managed identity
- ញែកបណ្តាញដោយប្រើ private endpoint
- ការគ្រប់គ្រងសិទ្ធិចូលប្រើតាមគោលការណ៍ផ្ដល់សិទ្ធិតិចបំផុត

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

### 2. ការគ្រប់គ្រងសម្ងាត់ដោយសុវត្ថិភាព

**លំនាំរួមបញ្ចូល Key Vault**:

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

ផ្ដល់សិទ្ធិឱ្យអត្តសញ្ញាណ runtime `Key Vault Secrets User` នៅ scope ដែលសមស្រប ហើយភ្ជាប់វាទៅ host; `enableRbacAuthorization` តែមួយមុខមិនផ្ដល់សិទ្ធិចូលប្រើទេ។ គួរប្រើការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ managed identity របស់ OpenAI ជាមួយ `disableLocalAuth: true`. សម្ងាត់ key ជាជម្រើសមានប្រយោជន៍តែក្នុងករណីដែលគណនីត្រូវបានកំណត់ឱ្យប្រើ key ដោយចេតនាប៉ុណ្ណោះ ហើយ principal ដែលផ្ដល់ធនធានក៏ត្រូវការសិទ្ធិសរសេរ secret ដែរ។

### 3. សុវត្ថិភាពបណ្តាញ

**ការកំណត់រចនាសម្ព័ន្ធ Private Endpoint**:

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

Private endpoint ក៏ត្រូវការក្រុម private DNS zone/តំណភ្ជាប់ VNet និងការរួមបញ្ចូល VNet របស់កម្មវិធីផងដែរ។ វាមិនទប់ស្កាត់ការចូលប្រើសាធារណៈដោយស្វ័យប្រវត្តិទេ៖ បិទការចូលប្រើបណ្តាញសាធារណៈរបស់គណនី AI យ៉ាងច្បាស់ បន្ទាប់ពីផ្ទៀងផ្ទាត់ការតភ្ជាប់ឯកជន និងការចូលប្រើសម្រាប់ការដាក់ពង្រាយ។

## ប្រសិទ្ធភាព និងការធ្វើមាត្រដ្ឋាន

### 1. យុទ្ធសាស្ត្រធ្វើមាត្រដ្ឋានស្វ័យប្រវត្តិ

**ការធ្វើមាត្រដ្ឋានស្វ័យប្រវត្តិរបស់ Container Apps**:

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

### 2. យុទ្ធសាស្ត្រឃ្លាំងសម្ងាត់

**Redis Cache សម្រាប់ចម្លើយ AI**:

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

Azure Cache for Redis Basic/Standard/Premium កំពុងស្ថិតលើផ្លូវ [ឈប់ផ្ដល់សេវា](https://learn.microsoft.com/azure/azure-cache-for-redis/retirement-faq). សម្រាប់ការរចនាថ្មី សូមប្រើ Azure Managed Redis និងការកំណត់ SKU អត្តសញ្ញាណ និង TLS ដែលបានចងក្រងជាឯកសារ ជំនួសការចម្លងធនធានចាស់នេះទៅប្រព័ន្ធផលិតកម្មថ្មី។ បន្ទាត់ connection-string គឺជាអត្ថបទជំនួសដែលមិនដំណើរការ មិនមែនជាព័ត៌មានសម្ងាត់ទេ។ បែងចែក cache key តាមសិទ្ធិអនុញ្ញាត សេចក្ដីណែនាំរបស់ model/និងកំណែ retrieval ព្រមទាំងកំណត់ពេលផុតកំណត់; cache ដែលប្រើ query តែមួយរួមគ្នា អាចបង្ហាញទិន្នន័យរបស់អ្នកប្រើម្នាក់ទៅអ្នកប្រើម្នាក់ទៀត។

### 3. ការធ្វើតុល្យភាពបន្ទុក និងការគ្រប់គ្រងចរាចរណ៍

**Application Gateway ជាមួយ WAF**:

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

នេះជាធនធាន gateway មួយផ្នែក៖ ការដាក់ពង្រាយពិតប្រាកដក៏ត្រូវការបណ្ដាញរង gateway/ការកំណត់រចនាសម្ព័ន្ធ IP, frontend IP និង port, listener TLS/វិញ្ញាបនបត្រ, ការកំណត់ HTTP របស់ backend/ការត្រួតពិនិត្យ, ច្បាប់ និងអាទិភាពបញ្ជូនផ្លូវ និងគោលការណ៍ WAF ដែលបានពិនិត្យ។ ឈ្មោះ host TLS/SNI និងការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ ត្រូវតែត្រូវគ្នានឹង backend របស់ Container App។

## 💰 ការបង្កើនប្រសិទ្ធភាពថ្លៃដើម

### 1. ការកំណត់ទំហំធនធានឱ្យសមស្រប

**ការកំណត់រចនាសម្ព័ន្ធតាមបរិស្ថាន**:

ឈ្មោះទាំងនេះគឺជា **ធាតុបញ្ចូលគំរូផ្ទាល់ខ្លួនសម្រាប់បង្ហាញជាឧទាហរណ៍**, មិនមែនជាការកំណត់ AZD ដោយស្វ័យប្រវត្តិទេ។ ផ្គូផ្គងនីមួយៗទៅក្នុង `infra/main.parameters.json`/Bicep និងការកំណត់ host ជាមុនសិន។ ឧទាហរណ៍ គំរូ RAG ប្រើ `AZURE_SEARCH_SERVICE_SKU` និង `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY`, មិនមែនឈ្មោះទូទៅខាងក្រោមទេ។ កំណត់ memory របស់ Container Apps ដោយប្រើឯកតាដែលគាំទ្រ ដូចជា `1Gi` នៅក្នុងធនធានពិតប្រាកដ។ អនុវត្តការផ្លាស់ប្ដូរហេដ្ឋារចនាសម្ព័ន្ធដោយប្រើ `azd up` ឬ `azd provision`; `azd deploy` តែមួយមុខមិនអនុវត្តការផ្លាស់ប្ដូរ Bicep ទេ។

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

### 2. ការត្រួតពិនិត្យថ្លៃដើម និងថវិកា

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

ជំនួសអ្នកទទួលជាឧទាហរណ៍ និងពិនិត្យសិទ្ធិ/នៃ scope។ ការជូនដំណឹងថវិកាប្រើទិន្នន័យវិក្កយបត្រដែលមកយឺត ហើយមិនបង្ខំឱ្យមានដែនកំណត់ចំណាយទេ។

### 3. ការបង្កើនប្រសិទ្ធភាពការប្រើ Token

**ការគ្រប់គ្រងថ្លៃដើម OpenAI**:

នេះគ្រាន់តែជាវិធីសាស្ត្រប៉ាន់ស្មានផ្អែកលើតួអក្សរសម្រាប់មើលជាមុនក្នុង UI ប៉ុណ្ណោះ **មិនមែន** ជាឧបករណ៍ផ្ទៀងផ្ទាត់ដែនកំណត់ token របស់ model ទេ។ កូដផលិតកម្មត្រូវប្រើ tokenizer ដែលសមស្របនឹង model ដែលបានដាក់ពង្រាយ ហើយគិតបញ្ចូលសេចក្ដីណែនាំប្រព័ន្ធ គ្រោងការណ៍ tool ប្រវត្តិ និងថវិកាលទ្ធផល។ បដិសេធសារអ្នកប្រើដែលធំពេក ជំនួសការកាត់វាដោយស្ងាត់ៗ។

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

## ការត្រួតពិនិត្យ និង Observability

### 1. Application Insights គ្រប់ជ្រុងជ្រោយ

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

### 2. ការត្រួតពិនិត្យជាក់លាក់សម្រាប់ AI

**ផ្ទាំងគ្រប់គ្រងផ្ទាល់ខ្លួនសម្រាប់រង្វាស់ AI**:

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

JSON នេះជាគំនូសប្លង់ដែលកំណត់ដោយកម្មវិធី មិនមែនជាគ្រោងការណ៍ផ្ទាំងគ្រប់គ្រង Azure portal ដែលអាចនាំចូលបានទេ។ token/សំណួរចំណាយត្រូវការឱ្យកម្មវិធីរបស់អ្នកបញ្ចេញ custom metric ដែលត្រូវគ្នាពិតប្រាកដទាំងនោះ; AZD មិនបង្កើតវាដោយស្វ័យប្រវត្តិទេ។ កែតម្រង dependency ឱ្យសមនឹង endpoint model ពិតប្រាកដរបស់អ្នក/និងឈ្មោះ span។

### 3. ការត្រួតពិនិត្យសុខភាព និងពេលវេលាដំណើរការ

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

## ការស្ដារឡើងវិញពីគ្រោះមហន្តរាយ និងភាពអាចប្រើបានខ្ពស់

តេស្តមុននេះសន្មតថាមាន App Service `webApp` និងធនធាន Application Insights រួចហើយ។ តេស្តភាពអាចប្រើបានស្តង់ដារមានថ្លៃសេវា និងត្រូវការចំណុច endpoint ដែលអាចចូលដល់បាន; កម្មវិធីដែលប្រើតែបណ្តាញឯកជនត្រូវការរចនាការត្រួតពិនិត្យឯកជនសមស្រប។ ការធ្វើតេស្ត URL ping ត្រូវបានលែងប្រើហើយ; សូមប្រើ [តេស្តភាពអាចប្រើបានស្តង់ដារ](https://learn.microsoft.com/azure/azure-monitor/app/availability).

### 1. ការដាក់ពង្រាយច្រើនតំបន់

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

អថេរបរិស្ថានមិនកំណត់ទីតាំងធនធានទេ។ IaC ត្រូវផ្ដល់ host ដាច់ដោយឡែកនៅតាមតំបន់ និងភ្ជាប់សេវានីមួយៗដោយប្រើ `resourceName` ឬ `azd-service-name` tag។ ឧទាហរណ៍ Traffic Manager គឺជា **ប្លង់ App Service ដាច់ដោយឡែក** (`primaryAppService`/`secondaryAppService`), មិនមែនជាការបញ្ជូនចរាចរណ៍សម្រាប់ការកំណត់ Container Apps ទេ។ Container Apps ត្រូវការចំណុច endpoint ខាងក្រៅដែលបានកំណត់រចនាសម្ព័ន្ធត្រឹមត្រូវ/front door, TLS/ការបញ្ជូនតាម custom domain និងការត្រួតពិនិត្យសុខភាព។

### 2. ការបម្រុងទុក និងស្ដារទិន្នន័យ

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

Vault តែមួយមុខមិនបម្រុងទុកអ្វីទេ។ កំណត់រចនាសម្ព័ន្ធ **គោលការណ៍ដែលគាំទ្រជាក់លាក់តាមបន្ទុកការងារ និង backup instance**, សិទ្ធិរបស់ប្រភព រយៈពេលរក្សាទុក និងការសាកល្បងស្ដារឡើងវិញ ដោយប្រើ [តារាងគាំទ្រ Azure Backup](https://learn.microsoft.com/azure/backup/backup-support-matrix). មិនមានគោលការណ៍ Azure Backup ទូទៅសម្រាប់ការដាក់ពង្រាយ model Azure OpenAI ដែលបាន host ទេ។ រក្សាទុកនិយមន័យហេដ្ឋារចនាសម្ព័ន្ធ/និងការដាក់ពង្រាយ model ក្នុង source control; ការពារឯកសារដែលបានបង្ហោះ ទិន្នន័យកម្មវិធី និងស្នាដៃ fine-tuning ដោយប្រើសមត្ថភាពបម្រុងទុក/និងនាំចេញដែលសេវាគាំទ្រនីមួយៗផ្ដល់។ កំណត់ និងសាកល្បង RPO/និង RTO ឱ្យច្បាស់លាស់។

## DevOps និង CI/ការរួមបញ្ចូល CD

### 1. លំហូរការងារ GitHub Actions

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

នេះគឺជា **ផ្នែកសម្រាប់តេស្តតែប៉ុណ្ណោះ** នៃលំហូរការងារ ហើយសន្មតថាអ្នកបានបង្កើត `requirements.txt`, `tests/`និងស្គ្រីបសុវត្ថិភាពទាំងពីរ។ បន្ថែមការផ្ដល់ធនធានដែលបានផ្ទៀងផ្ទាត់ដោយ OIDC/និងការងារដាក់ពង្រាយពី [CI/ការកំណត់រចនាសម្ព័ន្ធ Pipeline CD](#cicd-pipeline-configuration), ជាមួយ `needs: test`, trigger ពេល push ដែលទុកចិត្ត/trigger ដោយដៃ និង GitHub environment ដែលមានការការពារ។ កុំដាក់ពង្រាយកូដ pull request ដែលមិនទុកចិត្ត ដោយប្រើព័ត៌មានសម្គាល់ cloud។ Runner ថ្មីមិនមានបរិស្ថាន AZD ក្នុងតំបន់ដែលបានជ្រើសរើសទេ; ផ្ដល់ធាតុបញ្ចូលបរិស្ថាន/subscription/ទីតាំង ហើយប្រើ `azd auth login`ជំនួសការប្រើតែ `azure/login`.

### 2. ការផ្ទៀងផ្ទាត់ហេដ្ឋារចនាសម្ព័ន្ធ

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

លទ្ធផលរំពឹងទុក៖ ចេញដោយលេខសូន្យ ហើយបង្ហាញសារបញ្ចប់ តែនៅពេលប្រភេទទាំងអស់ដែលរំពឹងទុកមាន ហើយការដាក់ពង្រាយ model ដែលបានដាក់ឈ្មោះត្រូវបានផ្ដល់រួច។ វាពិនិត្យបញ្ជីសារពើភណ្ឌ/ស្ថានភាពផ្ដល់ធនធាន **មិនមែន** សុខភាពធនធាន ប្លង់បណ្តាញពិតប្រាកដ RBAC ភាពអាចចូលដល់បណ្តាញ ឬឥរិយាបថ model ទេ។ កែប្រភេទដែលរំពឹងទុកឱ្យសមនឹងស្ថាបត្យកម្មរបស់អ្នក បន្ទាប់មកធ្វើតេស្ត readiness របស់កម្មវិធីដោយផ្ទៀងផ្ទាត់អត្តសញ្ញាណដាច់ដោយឡែក។

## បញ្ជីត្រួតពិនិត្យការត្រៀមខ្លួនសម្រាប់ផលិតកម្ម

### សុវត្ថិភាព ✅
- [ ] សេវាទាំងអស់ប្រើ managed identity
- [ ] សម្ងាត់ត្រូវបានរក្សាទុកក្នុង Key Vault
- [ ] បានកំណត់រចនាសម្ព័ន្ធ private endpoint
- [ ] បានអនុវត្ត network security group
- [ ] RBAC ដែលមានសិទ្ធិតិចបំផុត
- [ ] បានបើក WAF លើ endpoint សាធារណៈ

### ប្រសិទ្ធភាព ✅
- [ ] បានកំណត់រចនាសម្ព័ន្ធការធ្វើមាត្រដ្ឋានស្វ័យប្រវត្តិ
- [ ] បានអនុវត្ត caching
- [ ] បានរៀបចំការធ្វើតុល្យភាពបន្ទុក
- [ ] CDN សម្រាប់មាតិកាឋិតិវន្ត
- [ ] ការប្រើ connection pool សម្រាប់ database
- [ ] ការបង្កើនប្រសិទ្ធភាពការប្រើ token

### ការត្រួតពិនិត្យ ✅
- [ ] បានកំណត់រចនាសម្ព័ន្ធ Application Insights
- [ ] បានកំណត់ custom metric
- [ ] បានរៀបចំច្បាប់ជូនដំណឹង
- [ ] បានបង្កើតផ្ទាំងគ្រប់គ្រង
- [ ] បានអនុវត្តការត្រួតពិនិត្យសុខភាព
- [ ] គោលការណ៍រក្សាទុកកំណត់ហេតុ

### ភាពជឿជាក់ ✅
- [ ] ការដាក់ពង្រាយច្រើនតំបន់
- [ ] ផែនការបម្រុងទុក និងស្ដារឡើងវិញ
- [ ] បានអនុវត្ត circuit breaker
- [ ] បានកំណត់រចនាសម្ព័ន្ធគោលការណ៍សាកល្បងម្ដងទៀត
- [ ] ការបន្ថយសមត្ថភាពដោយរលូន
- [ ] endpoint ត្រួតពិនិត្យសុខភាព

### ការគ្រប់គ្រងថ្លៃដើម ✅
- [ ] បានកំណត់រចនាសម្ព័ន្ធការជូនដំណឹងថវិកា
- [ ] បានកំណត់ទំហំធនធានឱ្យសមស្រប
- [ ] បានអនុវត្តការបញ្ចុះតម្លៃសម្រាប់/Dev និង test
- [ ] បានទិញ reserved instance
- [ ] ផ្ទាំងគ្រប់គ្រងការត្រួតពិនិត្យថ្លៃដើម
- [ ] ការពិនិត្យថ្លៃដើមជាប្រចាំ

### ការអនុលោមតាម ✅
- [ ] បានបំពេញតាមតម្រូវការទីតាំងទិន្នន័យ
- [ ] បានបើកការកត់ត្រាសវនកម្ម
- [ ] បានអនុវត្តគោលការណ៍អនុលោមតាម
- [ ] បានអនុវត្តមូលដ្ឋានសុវត្ថិភាព
- [ ] ការវាយតម្លៃសុវត្ថិភាពជាប្រចាំ
- [ ] ផែនការឆ្លើយតបឧប្បត្តិហេតុ

## ស្តង់ដារវាស់វែងប្រសិទ្ធភាព

### គោលដៅផលិតកម្មជាឧទាហរណ៍

ទាំងនេះជាឧទាហរណ៍ SLO ដែលត្រូវចរចា និងសាកល្បងបន្ទុក មិនមែនជាស្តង់ដារដែលបានវាស់វែង ឬការធានាទេ។ ភាពយឺតយ៉ាវនៃការឆ្លើយតបអាស្រ័យលើ model/ប្រវែងលទ្ធផល; ចំណាយ token ប្រចាំខែអាស្រ័យលើចរាចរណ៍ និងតម្លៃ មិនមែនតែលើចំនួន token ទេ។

| រង្វាស់ | គោលដៅ | ការត្រួតពិនិត្យ |
|--------|--------|------------|
| **ពេលវេលាឆ្លើយតប** | < 2 វិនាទី | Application Insights |
| **ភាពអាចប្រើបាន** | 99.9% | ការត្រួតពិនិត្យពេលវេលាដំណើរការ |
| **អត្រាកំហុស** | < 0.1% | កំណត់ហេតុកម្មវិធី |
| **ចំណាយលើ model** | < $500/ខែ (ថវិកាឧទាហរណ៍) | ការគ្រប់គ្រងថ្លៃដើម |
| **អ្នកប្រើក្នុងពេលតែមួយ** | 1000+ | 1000+ |
| **ពេលវេលាស្តារឡើងវិញ** | < ១ ម៉ោង | ការសាកល្បងស្តារពីគ្រោះមហន្តរាយ |

### ការធ្វើតេស្តបន្ទុក

ខាងក្រោមនេះជាគ្រោងចំណុចប្រទាក់សម្រាប់ស្គ្រីបធ្វើតេស្តបន្ទុក **អ្នកត្រូវអនុវត្ត**; ឃ្លាំងនេះមិនផ្តល់ជូន `scripts/load_test.py`។ កំណត់ payload សំណើ ការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ បន្ទុកការងារតំណាង កម្រិតពន្យារពេលតាម percentile/ការផ្ទៀងផ្ទាត់កំហុស និងដែនកំណត់ចំណាយក្នុងឧបករណ៍ធ្វើតេស្តបន្ទុកដែលអ្នកជ្រើសរើស មុនពេលដំណើរការ៖

```bash
# Load testing script for AI applications
python scripts/load_test.py \
  --endpoint https://your-ai-app.azurewebsites.net \
  --concurrent-users 100 \
  --duration 300 \
  --ramp-up 60
```

## 🤝 ការអនុវត្តល្អៗរបស់សហគមន៍

ផ្អែកលើមតិយោបល់ពីសហគមន៍ Microsoft Foundry Discord៖

### អនុសាសន៍កំពូលពីសហគមន៍៖

1. **ចាប់ផ្តើមតូច ហើយពង្រីកបន្តិចម្តងៗ**: ចាប់ផ្តើមពី SKU មូលដ្ឋាន ហើយពង្រីកទៅតាមការប្រើប្រាស់ជាក់ស្តែង
2. **តាមដានអ្វីៗទាំងអស់**: រៀបចំការតាមដានយ៉ាងទូលំទូលាយតាំងពីថ្ងៃដំបូង
3. **ធ្វើស្វ័យប្រវត្តិកម្មសុវត្ថិភាព**: ប្រើ infrastructure as code ដើម្បីធានាសុវត្ថិភាពឱ្យមានភាពស្របគ្នា
4. **ធ្វើតេស្តឱ្យបានហ្មត់ចត់**: ដាក់បញ្ចូលការធ្វើតេស្តជាក់លាក់សម្រាប់ AI ក្នុង pipeline របស់អ្នក
5. **រៀបចំផែនការចំណាយ**: តាមដានការប្រើប្រាស់ token និងកំណត់ការជូនដំណឹងអំពីថវិកាឱ្យបានឆាប់

### បញ្ហាទូទៅដែលគួរជៀសវាង៖

- ❌ ដាក់ API keys ថេរក្នុងកូដ
- ❌ មិនរៀបចំការតាមដានឱ្យបានត្រឹមត្រូវ
- ❌ មិនយកចិត្តទុកដាក់លើការបង្កើនប្រសិទ្ធភាពចំណាយ
- ❌ មិនធ្វើតេស្តសេណារីយ៉ូបរាជ័យ
- ❌ ដាក់ពង្រាយដោយគ្មានការត្រួតពិនិត្យសុខភាព

## ពាក្យបញ្ជា និងផ្នែកបន្ថែម AZD AI CLI

AZD រួមបញ្ចូលសំណុំដែលកំពុងកើនឡើងនៃពាក្យបញ្ជា និងផ្នែកបន្ថែមជាក់លាក់សម្រាប់ AI ដែលជួយសម្រួលដល់លំហូរការងារ AI សម្រាប់ផលិតកម្ម។ ឧបករណ៍ទាំងនេះភ្ជាប់គម្លាតរវាងការអភិវឌ្ឍក្នុងតំបន់ និងការដាក់ពង្រាយក្នុងផលិតកម្មសម្រាប់បន្ទុកការងារ AI។

> **បច្ចុប្បន្នភាព Foundry GA (2026-11-09):** កញ្ចប់ `microsoft.foundry` បានឈានដល់ **1.0 / ភាពអាចប្រើប្រាស់ទូទៅ** នៅថ្ងៃទី [៥ ខែវិច្ឆិកា ឆ្នាំ ២០២៦](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)។ ប្រើ **`azd >= 1.37.0`** សម្រាប់លំហូរការងារនេះ។ ការពិនិត្យពីមុនលើ `azd 1.37.2`និង agents beta.23 និង evaluations beta.2 ត្រូវបានរក្សាទុកខាងក្រោមជាប្រវត្តិនៃការផ្ទេរ មិនមែនជាកំណែបច្ចុប្បន្នរបស់កញ្ចប់ទេ។ នេះជាការពិនិត្យប្រភពឯកសារ/មិនមែនជាការផ្ទៀងផ្ទាត់ការដាក់ពង្រាយផ្ទាល់ ឬការអះអាងថាផ្នែកបន្ថែមជម្រើស API ឬមុខងារមើលជាមុនទាំងអស់បានជា GA នោះទេ។

### ផ្នែកបន្ថែម AZD សម្រាប់ AI

AZD ប្រើប្រព័ន្ធផ្នែកបន្ថែម ដើម្បីបន្ថែមសមត្ថភាពជាក់លាក់សម្រាប់ AI។ ដំឡើង និងគ្រប់គ្រងផ្នែកបន្ថែមដោយប្រើ៖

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

**ផ្នែកបន្ថែម AI ដែលមាន:**

| ផ្នែកបន្ថែម | គោលបំណង | ស្ថានភាព |
|-----------|---------|--------|
| `microsoft.foundry` | កញ្ចប់មេតាដែលដំឡើងផ្នែកបន្ថែមស្នូលទាំងប្រាំពីរខាងក្រោម; មិនមានក្រុមពាក្យបញ្ជាផ្ទាល់ខ្លួនទេ | កញ្ចប់ GA 1.0 |
| `azure.ai.agents` | `azd ai agent`៖ ការរៀបចំ agent ការដំណើរការក្នុងតំបន់ និងប្រតិបត្តិការ | រួមបញ្ចូល; មានកំណែឯករាជ្យ |
| `azure.ai.connections` | `azd ai connection`៖ ការតភ្ជាប់គម្រោង | រួមបញ្ចូល; មានកំណែឯករាជ្យ |
| `azure.ai.inspector` | `azd ai inspector`៖ ចំណុចប្រទាក់ Agent Inspector ក្នុងតំបន់ | រួមបញ្ចូល; មានកំណែឯករាជ្យ |
| `azure.ai.projects` | `azd ai project`៖ ធនធានគម្រោង និងការដាក់ពង្រាយម៉ូដែល | រួមបញ្ចូល; មានកំណែឯករាជ្យ |
| `azure.ai.routines` | `azd ai routine`៖ កាលវិភាគ និងកេះ | រួមបញ្ចូល; មានកំណែឯករាជ្យ |
| `azure.ai.skills` | `azd ai skill`៖ គោលការណ៍ណែនាំអំពីអាកប្បកិរិយាដែលអាចប្រើឡើងវិញ | រួមបញ្ចូល; មានកំណែឯករាជ្យ |
| `azure.ai.toolboxes` | `azd ai toolbox`៖ សំណុំឧបករណ៍ដែលមានកំណែ | រួមបញ្ចូល; មានកំណែឯករាជ្យ |
| `azure.ai.evaluations` | សំណុំទិន្នន័យវាយតម្លៃ អ្នកវាយតម្លៃ ក្រុម eval និងការដំណើរការ | ត្រូវដំឡើងដោយឡែក/ការចេញផ្សាយ |
| `azure.ai.dataset` | ការចុះបញ្ជី និងការកំណត់កំណែសំណុំទិន្នន័យ | ត្រូវដំឡើងដោយឡែក/ការចេញផ្សាយ |
| `azure.ai.finetune` | ការកែសម្រួលបន្ថែមម៉ូដែល Foundry | ត្រូវដំឡើងដោយឡែក/ការចេញផ្សាយ |
| `azure.ai.models` | ម៉ូដែលផ្ទាល់ខ្លួនរបស់ Foundry | ត្រូវដំឡើងដោយឡែក/ការចេញផ្សាយ |

ការដំឡើង `azure.ai.agents` ដោយឡែកនៅតែអាចធ្វើបាន ហើយវាដំឡើងភាពអាស្រ័យរបស់វា; កញ្ចប់នេះជាជម្រើសលំនាំដើមរបស់វគ្គសិក្សាសម្រាប់លំហូរការងារ GA។ ការក្លាយជា GA របស់កញ្ចប់មិនមានន័យថាធានាស្ថានភាពចេញផ្សាយដល់មុខងារជម្រើសរបស់សមាសធាតុទាំងអស់ទេ។ សូមមើល [ការរៀបចំកញ្ចប់ផ្នែកបន្ថែម និងការផ្ទៀងផ្ទាត់](https://learn.microsoft.com/azure/foundry/agents/how-to/install-cli-foundry-extensions) ហើយពិនិត្យជំនួយពាក្យបញ្ជាដែលបានដំឡើង មុនពេលប្រើវា។

> ដំឡើងកំណែ CLI ស្នូលជាមុនដោយប្រើ `azd update` ឬ [ការដំឡើង/វិធីសាស្ត្រធ្វើបច្ចុប្បន្នភាពដែលសមស្រប](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)បន្ទាប់មកដំណើរការ `azd ext upgrade microsoft.foundry`។ ធ្វើបច្ចុប្បន្នភាព evaluations ដែលបានដំឡើងដោយឡែកតាមតម្រូវការដោយប្រើ `azd ext upgrade azure.ai.evaluations`។ មិនមានពាក្យបញ្ជា `azd upgrade` ស្នូលទេ។ កត់ត្រា និងពិនិត្យផ្នែកបន្ថែមដែលមានកំណែឯករាជ្យក្នុងស្វ័យប្រវត្តិកម្មផលិតកម្ម; ការធ្វើបច្ចុប្បន្នភាពមិនផ្ទេរការកំណត់រចនាសម្ព័ន្ធចាស់ដោយស្វ័យប្រវត្តិទេ។

### ការផ្លាស់ប្តូរ និងការកែកំហុសក្នុងការចេញផ្សាយថ្មីៗ

| ការចេញផ្សាយ | អ្វីដែលផ្លាស់ប្តូរសម្រាប់វគ្គសិក្សានេះ |
|---------|------------------------------|
| `microsoft.foundry` GA 1.0 (2026-11-05) | កំណត់ឱ្យប្រើកញ្ចប់ផ្នែកបន្ថែមទាំងប្រាំពីរជាលំនាំដើម និងរក្សាការកំណត់/ដាក់ពង្រាយ agent ក្នុង `azure.yaml`; សាកល្បងក្នុងតំបន់ដោយប្រើ Agent Inspector និងផ្ទុកកូដឡើងសម្រាប់ការបង្កើត Foundry ពីចម្ងាយ។ ដំឡើង evaluations ដោយឡែក ហើយដំឡើងផ្នែកបន្ថែមដែលត្រូវការឡើងវិញលើ CI runners។ |
| `azd 1.37.0` | បន្ថែម API មើលជាមុនសម្រាប់ការដាក់ពង្រាយដែលមានស្ថិរភាព និងកែបញ្ហាដែលការកែផ្នែកបន្ថែមសរសេរជាន់លើការកំណត់ `azure.yaml` ដែលមិនពាក់ព័ន្ធ។ |
| `azd 1.37.1` | កែបញ្ហាការបញ្ជូន Ctrl+C ឆ្លងកាត់ផ្នែកបន្ថែម និងបែងចែកការបោះបង់/ចេញពីការអស់ពេល និងបរាជ័យទូទៅ។ |
| `azd 1.37.2` | កែលម្អការផ្ទៀងផ្ទាត់ការផ្តល់ធនធាន៖ ការព្រមានសំខាន់ៗត្រូវបានកំណត់លំនាំដើមជា **ទេ**, បរាជ័យដោយគ្មានការបញ្ជាក់ក្នុងការដំណើរការដោយគ្មានអ្នកត្រួតពិនិត្យ ហើយការបោះបង់នឹងរំលង hooks ក្រោយការផ្តល់ធនធាន។ ក៏កែបញ្ហាតម្លៃ environment ដែលមិនអាចដោះស្រាយបានក្នុងបញ្ជី deny របស់ Deployment Stacks នៅពេលមុខងារ alpha នោះបើកដំណើរការផងដែរ។ |
| Agents `beta.22` | ផ្ទេរការវាយតម្លៃទៅ `azd ai eval`ផ្លាស់ប្តូរការបង្កើនប្រសិទ្ធភាពទៅ API GA v1 តម្រូវឱ្យប្រើ `toolboxes`ជាពហុវចនៈ និងបំបែកជម្រើសបើកប្រើជាមុនសម្រាប់ managed-harness, voice និង long-running។ កែបញ្ហាការជ្រើសរើសម៉ូដែលតាម environment និងការផ្ទៀងផ្ទាត់ toolbox។ |
| Agents `beta.23` | បង្ហាញ `init --harness`; កែបញ្ហាលទ្ធផលចម្លើយ A2A 0.3 ផ្លូវ prompt-agent មិនត្រឹមត្រូវ/របស់ modules ឆ្លងកាត់ស្រទាប់ infrastructure ការវិនិច្ឆ័យ activation-timeout និងការព្រមាន developer RBAC ដែលនៅសល់។ |
| Evaluations `beta.2` | តម្រូវឱ្យការកំណត់រចនាសម្ព័ន្ធ evaluation ប្រើ camelCase បន្ថែមការសរសេរ/សន្ទនាសាកល្បងជាស្ថិរភាព និងប្រភពឯកសារក្នុងតំបន់ដែលបញ្ជាក់ច្បាស់ ហើយកែបញ្ហាអត្តសញ្ញាណសំណុំទិន្នន័យ/ការគ្រប់គ្រងកំណែ ចំនួន quality-gate និងការវិនិច្ឆ័យការដំណើរការដែលបរាជ័យ។ |

ការអស់ពេលក្នុងការធ្វើឱ្យ agent សកម្ម **មិន** បញ្ជាក់ថាការដាក់ពង្រាយបរាជ័យទេ៖ ពិនិត្យកំណែដែលបានព្យាយាម និងស្ថានភាពរបស់វា មុនពេលព្យាយាមម្ដងទៀត។ ការព្រមាន developer RBAC អាចនៅតែមាន ទោះបីការផ្តល់ធនធានជោគជ័យក៏ដោយ; ដោះស្រាយសិទ្ធិចូលប្រើដែលខ្វះ មុនពេលហៅវាជា developer នោះ។

ជួរបេតាខាងលើពណ៌នាអំពីការកែកំហុស និងព្រំដែននៃការផ្ទេរកំណែមុនៗ មិនមែនជាតម្រូវការឱ្យកំណត់គម្រោងថ្មីឱ្យប្រើកំណែទាំងនោះទេ។

ប្រភព៖ [សេចក្តីប្រកាស Foundry GA](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/), [ការចេញផ្សាយ AZD](https://github.com/Azure/azure-dev/releases), [ការចេញផ្សាយ agents beta.23](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.23), [ការផ្ទេរ agents beta.22](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.22)និង [ការចេញផ្សាយ evaluations beta.2](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-evaluations_1.0.0-beta.2).

**តើ `skills` និង `connections` ផ្នែកបន្ថែមដែលភ្ជាប់មកជាមួយ?**

ទាំងនេះត្រូវបានដំឡើងជាមួយកញ្ចប់ស្នូល ប៉ុន្តែមានគោលបំណងខុសៗគ្នា៖

- **`azure.ai.skills`** — **skill** គឺជាកញ្ចប់គោលការណ៍ណែនាំអំពីអាកប្បកិរិយាដែលអាចប្រើឡើងវិញសម្រាប់ agent។ ចែករំលែកសេចក្តីណែនាំដែលបានពិនិត្យរួចរវាង agent ជំនួសឱ្យការចម្លងវា។ skill មិនអនុវត្តឧបករណ៍ ឬផ្តល់សិទ្ធិចូលប្រើទិន្នន័យដោយខ្លួនឯងទេ; ប្រើ toolboxes និងកូដកម្មវិធីសម្រាប់ប្រតិបត្តិការឧបករណ៍។
- **`azure.ai.connections`** — **connection** គឺជាតំណភ្ជាប់ដែលគ្រប់គ្រងពីគម្រោង Foundry របស់អ្នកទៅកាន់ធនធានខាងក្រៅដែល agent ត្រូវការ—ប្រភពទិន្នន័យ (ដូចជា Azure AI Search)ចំណុចបញ្ចប់ឧបករណ៍ ឬសេវាកម្មផ្សេងទៀត។ Connections ប្រមូលផ្តុំ *ទីកន្លែង* និង *របៀប* ដែល agent ចូលប្រើទិន្នន័យ ដូច្នេះព័ត៌មានសម្ងាត់ និងចំណុចបញ្ចប់ស្ថិតនៅកន្លែងតែមួយដែលមានការគ្រប់គ្រង ជំនួសឱ្យការរាយប៉ាយនៅក្នុងកូដ។

អ្នកមិនចាំបាច់កំណត់រចនាសម្ព័ន្ធសមត្ថភាពទាំងអស់ដែលភ្ជាប់មកជាមួយ ដើម្បីដាក់ពង្រាយ agent ដំបូងរបស់អ្នកទេ។ ប្រើ skills នៅពេល agent ចែករំលែកគោលការណ៍ណែនាំអំពីអាកប្បកិរិយា និងប្រើ connections នៅពេលពួកវាចែករំលែកធនធានខាងក្រៅ។

### ចាប់ផ្តើមគម្រោង Agent ដោយប្រើ `azd ai agent init`

ពាក្យបញ្ជា `azd ai agent init` បង្កើតគ្រោងគម្រោង agent របស់ Microsoft Foundry។ សម្រាប់ឧទាហរណ៍ដាក់ពង្រាយកូដដែលអាចដំណើរការបាន ជាមួយ Python 3.13+ និង uv បច្ចុប្បន្ន សូមអនុវត្តតាម [មគ្គុទ្ទេសក៍ hosted-agent របស់ GA](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)។ ពាក្យបញ្ជាខាងក្រោមបង្ហាញពីការទទួលយក **ផ្ទាល់ខ្លួនរបស់អ្នក** បច្ចុប្បន្ន `azure.yaml` គំរូគម្រោង; គំរូក្នុងតំបន់ដែលមានឈ្មោះនេះមិនត្រូវបានផ្តល់ជូនដោយវគ្គសិក្សានេះទេ៖

```bash
# Initialize a new agent project from a local project template
azd ai agent init --template ./templates/support-agent/azure.yaml

# Initialize and target a specific Foundry project
azd ai agent init --template ./templates/support-agent/azure.yaml --project-id <foundry-project-id>

# Adopt the template into a different directory
azd ai agent init --template ./templates/support-agent/azure.yaml --src ./agents/my-agent
```

**ទង់សំខាន់ៗ:**

| ទង់ | ការពិពណ៌នា |
|------|-------------|
| `-t, --template` | ផ្លូវ ឬ URI GitHub ដែលគាំទ្រទៅកាន់ឯកសារ `azure.yaml` គម្រោង |
| `-p, --project-id` | Project ID Microsoft Foundry ដែលមានស្រាប់សម្រាប់ environment azd របស់អ្នក |
| `-s, --src` | ថតប្រភពសម្រាប់ agent ដែលបង្កើតថ្មី ឬថតគោលដៅនៅពេលទទួលយកគម្រោង |
| `--deploy-mode code` | ផ្ទុកប្រភពឡើងសម្រាប់ការបង្កើត Foundry ពីចម្ងាយ ជំនួសឱ្យការបង្កើត container ក្នុងតំបន់ |
| `--model-deployment` | ប្រើការដាក់ពង្រាយម៉ូដែលដែលមានឈ្មោះ និងមានស្រាប់ឡើងវិញក្នុងពេលចាប់ផ្តើម |
| `--kind` | ចាប់ផ្តើម `hosted`, `prompt`ឬមើលជាមុន `prompt-voice` agent |
| `--harness` | execution harness ជាជម្រើសសម្រាប់ `--kind prompt`; ត្រូវការជម្រើសបើកប្រើជាមុនរបស់វា |
| `-e, --environment` | environment azd ដែលត្រូវប្រើ |

`--manifest`/`-m` គឺជាឈ្មោះជំនួសដែលលែងប្រើសម្រាប់ `--template`/`-t`; ការប្តូរឈ្មោះទង់មិនបម្លែង manifest ចាស់ទៅជាឯកសារគម្រោងបច្ចុប្បន្នទេ។ `--host containerapp` មិនមែនជាទង់ agent-init បច្ចុប្បន្នទេ។ សម្រាប់កម្មវិធី Container Apps ធម្មតា សូមប្រើ `azd init --template` ជាមួយគំរូដែលប្រកាស `host: containerapp`.

សម្រាប់គម្រោងដែលមានស្រាប់ដែលមាន `azure.ai.project` សេវាកម្មតែមួយគត់ `azd ai agent add support-agent --file ./agents/support-agent.yaml` បន្ថែម ឬធ្វើបច្ចុប្បន្នភាពនិយមន័យ agent ផ្ទាល់ ដោយមិនផ្តល់ធនធាន ឬដាក់ពង្រាយ។ ពាក្យបញ្ជា runtime បដិសេធការកំណត់ `agent.yaml`/AgentManifest ចាស់ដោយប្រយោល និង service ដែលដាក់ជាន់ក្នុងគ្នា `config:` ; ផ្ទេរវាទៅជា `azure.ai.agent` service បច្ចុប្បន្ន។ នៅពេល init បង្ហាញជំហាន `cd` បន្ទាប់ សូមដំណើរការវាមុនពេល `azd up`៖ init មិនផ្លាស់ប្តូរថតបច្ចុប្បន្នរបស់ shell របស់អ្នកទេ។

**គន្លឹះសម្រាប់ផលិតកម្ម**: ប្រើ `--project-id` ដើម្បីភ្ជាប់ដោយផ្ទាល់ទៅកាន់គម្រោង Foundry ដែលមានស្រាប់ ដោយភ្ជាប់កូដ agent និងធនធាន cloud របស់អ្នកជាមួយគ្នាតាំងពីដំបូង។

#### មុខងារមើលជាមុនជាជម្រើស

managed harness, voice និង long-running invocation ត្រូវបានបិទដោយឯករាជ្យជាលំនាំដើម។ កំណត់តែជម្រើសបើកសម្រាប់មុខងារដែលអ្នកត្រូវការប៉ុណ្ណោះក្នុង **shell/environment ដំណើរការ CI**, មិនមែនជាមួយ `azd env set`:

| មុខងារ | អថេរ environment របស់ដំណើរការ |
|---------|------------------------------|
| managed harness (`init --kind prompt --harness ...`) | `AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` |
| voice (`init --kind prompt-voice`) | `AZD_ALPHA_ENABLE_AGENTS_VOICE=true` |
| long-running invocation | `AZD_ALPHA_ENABLE_AGENTS_LONG_RUNNING=true` |

ឧទាហរណ៍ ប្រើ `export AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` ក្នុង Bash ឬ `$env:AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS = "true"` ក្នុង PowerShell មុនពេលដំណើរការពាក្យបញ្ជាពាក់ព័ន្ធ។ ជម្រើសមួយមិនបើកមុខងារផ្សេងទៀតទេ។ សូមមើល [README របស់ agents ដែលបានចេញផ្សាយ](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/README.md) សម្រាប់ជម្រើសមើលជាមុន និងដែនកំណត់ទាំងអស់។

### គ្រប់គ្រងវដ្តជីវិតរបស់ Agent

របស់កញ្ចប់ `azure.ai.agents` ផ្នែកបន្ថែមគាំទ្រការធ្វើតេស្តក្នុងតំបន់ និងប្រតិបត្តិការលើ agent ដែលបានដាក់ពង្រាយ។ ដំឡើង `azure.ai.evaluations` ដោយឡែក ដើម្បីវាស់គុណភាព៖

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

**ទិដ្ឋភាពសង្ខេបនៃវដ្តជីវិត:**

| ដំណាក់កាល | ពាក្យបញ្ជា | ការប្រើប្រាស់ក្នុងផលិតកម្ម |
|-------|---------|----------------|
| សាកល្បងក្នុងតំបន់ | `azd ai agent run`បន្ទាប់មក `azd ai agent invoke --local "Test prompt"` | ពិនិត្យសំណើ និងចម្លើយមុនពេលដាក់ពង្រាយ; ការហៅម៉ូដែល Azure នៅតែមានការគិតថ្លៃ |
| ដាក់ពង្រាយ | `azd deploy` | ក្នុងទម្រង់កូដ សូមបង្កើតប្រភពដែលបានផ្ទុកឡើងពីចម្ងាយក្នុង Foundry |
| សាកល្បង | `azd ai agent invoke` | ផ្ទៀងផ្ទាត់ចម្លើយ និងវាស់ latency មុនចេញផ្សាយ |
| ធ្វើរោគវិនិច្ឆ័យ | `azd ai agent doctor`, `azd ai agent monitor --follow` | ពិនិត្យការរៀបចំ/សិទ្ធិ និងស្ទ្រីមកំណត់ហេតុ agent |
| ពិនិត្យ | `azd ai agent endpoint show` | ពិនិត្យការផ្ទៀងផ្ទាត់ endpoint/ការកំណត់រចនាសម្ព័ន្ធ; រកឃើញការផ្លាស់ប្តូរដែលបំបែកភាពឆបគ្នាឱ្យបានឆាប់ |
| វាស់វែង | `azd ai eval init`, `generate`, `run start` | កំណត់ ដាក់ពង្រាយ និងប្រតិបត្តិការវាយតម្លៃដែលអាចធ្វើឡើងវិញបាន |
| កែលម្អ | `azd ai agent optimize --eval <evaluation-name> --optimize-model <optimizer-deployment>` | ប្រើការវាយតម្លៃដែលឆបគ្នាឡើងវិញ ដើម្បីបង្កើនប្រសិទ្ធភាព agent |
| ស្តារឡើងវិញ | `azd ai agent code download` | ទាញយកប្រភពដែលបានដាក់ពង្រាយជាក់លាក់សម្រាប់ធ្វើសវនកម្ម/ត្រឡប់ទៅកំណែមុន |
| បញ្ឈប់ប្រើ | `azd ai agent delete --force` | លុប agent និងកំណែរបស់វាឱ្យស្អាត |

> ដំណើរការ `azd ai agent --help` ដើម្បីពិនិត្យពាក្យបញ្ជាក្នុងកំណែដែលបានដំឡើងរបស់អ្នក។ កញ្ចប់នេះជា GA; មុខងារមើលជាមុនដែលមានការគ្រប់គ្រងដាច់ដោយឡែកនៅតែត្រូវបើកប្រើជាមុន។ មុនពេលសម្អាត សូមបែងចែកការលុប agent ចេញពីការលុបគម្រោង៖ `azd down` លុបក្រុមធនធានរបស់គម្រោងដែលទើបបង្កើតថ្មី ប៉ុន្តែទុកធនធានក្នុងគម្រោងដែលបានប្រើឡើងវិញឱ្យនៅដដែល។ អនុវត្តតាម [ការណែនាំអំពីការសម្អាត](../chapter-02-ai-development/microsoft-foundry-integration.md#7-clean-up-deliberately).

`endpoint show` គាំទ្រ hosted, prompt និង voice agents ប៉ុន្តែការធ្វើបច្ចុប្បន្នភាព endpoint គាំទ្រតែ hosted ប៉ុណ្ណោះ; workflow agents មិនត្រូវបានគាំទ្រទេ។ ការទាញយកកូដ និងឧទាហរណ៍បញ្ឈប់ hosted-agent ខាងលើ មិនមែនជាប្រតិបត្តិការទូទៅសម្រាប់ agent គ្រប់ប្រភេទទេ។

#### ការផ្ទេរ Evaluation និងការត្រួតពិនិត្យគុណភាព

ចាប់ផ្តើមពី agents **1.0.0-beta.22 (2026-10-23)**, ពាក្យបញ្ជាចាស់ `azd ai agent eval` ផ្តល់ការណែនាំអំពីការផ្ទេរ ជំនួសឱ្យលំហូរការងារ evaluation ពីមុន។ កុំចម្លង `eval generate --dataset ...` ឧទាហរណ៍ចាស់៖ ឥឡូវនេះ evaluation ស្ថិតនៅក្រោម **`azd ai eval`**.

នៅក្នុងគម្រោង agent ដែលបាន initialize រួច សូមធ្វើ authentication ដោយប្រើ `azd auth login`ហើយបញ្ជាក់ថាបរិស្ថានដែលបានជ្រើស/ជាគម្រោង Foundry ហើយដំឡើង `azure.ai.evaluations`។ ត្រូវការដាក់ឱ្យប្រើប្រាស់ judge model សម្រាប់ការដាក់ពិន្ទុផ្អែកលើម៉ូដែល។ ការបង្កើត និងការធ្វើត្រាប់តាមការសន្ទនាអាចត្រូវការជម្រើសម៉ូដែលផ្ទាល់ខ្លួន និងមានការគិតថ្លៃបន្ថែម។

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

សម្រាប់ឧទាហរណ៍ក្នុងសេចក្តីប្រកាស GA សូមជ្រើស **សំណុំទិន្នន័យ និងអ្នកវាយតម្លៃ** និង **វេន** ក្នុងអំឡុងពេលបង្កើត បន្ទាប់មកជ្រើសធនធានដែលបានពិនិត្យទាំងនោះ និង judge model មួយនៅពេលចាប់ផ្តើមដំណើរការ។ អនុវត្តតាមជំហានបន្ទាប់ដែលបានបង្ហាញ ជំនួសឱ្យការសន្មតថាធនធានដែលបានបង្កើតត្រូវបានចុះបញ្ជីរួចហើយ។ អ្នកក៏អាចចាប់ផ្តើមដោយប្រើសំណុំទិន្នន័យដែលបានពិនិត្យរួច/និង rubric ដោយមិនបង្កើតទិន្នន័យថ្មី។ ជាទូទៅ ការកំណត់រចនាសម្ព័ន្ធការវាយតម្លៃស្ថិតនៅក្នុង `evals/azure.eval.yaml`ដែលត្រូវបានយោងដោយ `azure.ai.eval` សេវាកម្មនៅក្នុង `azure.yaml`។ សោគឺជា **camelCase** (`evaluationLevel`, `maxSamples`, `initializationParameters`, `dataMapping`); សោការកំណត់រចនាសម្ព័ន្ធចាស់ snake_case ត្រូវបានបដិសេធ។ ផ្លូវនៅក្នុងការកំណត់រចនាសម្ព័ន្ធដែលបានយោងត្រូវបានដោះស្រាយដោយយោងទៅទីតាំងឯកសារនោះ មិនមែនថត root របស់ឃ្លាំងទេ។

សម្រាប់ការវាយតម្លៃការសន្ទនា សូមជ្រើស **ឋិតិវន្ត** ដើម្បីដាក់ពិន្ទុលើប្រតិចារឹកដែលបានបញ្ចប់ ដោយមិនហៅ agent ឬ **ការធ្វើត្រាប់តាម** ដើម្បីបង្កើតការសន្ទនាពីគ្រោងសេណារីយ៉ូ។ ការធ្វើត្រាប់តាមត្រូវការគោលដៅ agent ម៉ូដែល simulator និងការជ្រើស judge model ដាច់ដោយឡែក។ សម្រាប់ពាក្យបញ្ជាដែលដំណើរការដោយគ្មានអ្នកត្រួតពិនិត្យ សូមផ្តល់ធាតុបញ្ចូលដែលបានរាយក្នុង `azd ai eval init --help` និង `azd ai eval generate --help`; កុំសន្មតថាម៉ូដែលបង្កើតគឺជា judge ឬ simulator ផងដែរ។

សម្រាប់ CI សូមកំណត់គោលការណ៍គុណភាពច្បាស់លាស់ដោយប្រើ `azd ai eval run start --help` (`--fail-on`) ហើយចាត់ទុកការចាកចេញរបស់ host ដែលមិនមែនសូន្យថាជាបរាជ័យ។ ការដំណើរការដែលបញ្ចប់ មិនមានន័យថាគុណភាពបានឆ្លងកាត់ដោយស្វ័យប្រវត្តិទេ។ ពិនិត្យជួរដែលបរាជ័យ/មានកំហុស និងព័ត៌មានវិនិច្ឆ័យ។ ចំនួនលទ្ធផលដែលបាត់ ឬមិនស៊ីគ្នា មិនមែនជាភស្តុតាងថាជោគជ័យទេ។ សំណុំទិន្នន័យដែលបានចុះបញ្ជីរក្សាអត្តសញ្ញាណសេវាកម្ម/និងកំណែរបស់វា។ `--max-samples` មិនអាចជ្រើសរងសំណុំទិន្នន័យដែលបានចុះបញ្ជីបានទេ។ បោះពុម្ពផ្សាយសំណុំទិន្នន័យតូចជាងនេះដោយចេតនា ឬប្រើប្រភពឯកសារមូលដ្ឋានដែលគាំទ្រ។

```bash
# Example CI policy: at least 90% of all test cases must pass
azd ai eval run start --eval quality --wait --no-prompt --fail-on "pass-rate=0.9"
```

លក្ខខណ្ឌកំណត់អត្រាឆ្លងកាត់ប្រើចំនួនករណីសាកល្បងដែលឆ្លងកាត់ ចែកនឹងចំនួនករណីសាកល្បងសរុប។ ជួរដែលបរាជ័យ មានកំហុស រំលង ឬមិនបានឆ្លងកាត់ដោយមូលហេតុផ្សេងទៀត ត្រូវបានរាប់ជាករណីប្រឆាំងនឹងអត្រានេះ។ កុំប្រើលក្ខខណ្ឌកំណត់រួមជាមួយ `--no-wait`ដែលត្រឡប់មកវិញមុនពេលមានលទ្ធផលសម្រេច។

#### ការផ្លាស់ប្តូរការកំណត់រចនាសម្ព័ន្ធ Optimization

ឥឡូវនេះ Optimization ប្រើ API GA v1។ ដើម្បីប្រើការវាយតម្លៃ **កម្រិតវេន ដែលផ្អែកលើសំណុំទិន្នន័យ** ដែលឆបគ្នាពីលំហូរការងារថ្មីឡើងវិញ៖

```bash
# Replace placeholders with the evaluation name and optimizer model deployment
azd ai agent optimize --eval-config ./evals/azure.eval.yaml --eval <evaluation-name> --optimize-model <optimizer-deployment>
```

`--eval` ជ្រើសការវាយតម្លៃ; `--eval-config` ជ្រើសឯកសារកំណត់រចនាសម្ព័ន្ធរបស់វា (រួមទាំងនិយមន័យដែលផ្អែកលើឯកសារ). `--config` ផ្ទុយទៅវិញ ប្រើ **សំណើ API optimization ដាច់ដោយឡែក** ជា YAML ឬ JSON។ កុំបញ្ជូន agent ចាស់ `eval.yaml` ឬ `azure.eval.yaml` ថ្មីទៅ `--config`ហើយកុំប្រើ `--config` ជាមួយ `--eval`/`--eval-config`។ ការវាយតម្លៃការសន្ទនា ការវាយតម្លៃផ្អែកលើ trace ឬការធ្វើត្រាប់តាម មិនអាចប្រើជំនួសផ្លូវកាត់ optimization ដែលផ្អែកលើសំណុំទិន្នន័យបានទេ។ សម្រាប់សេណារីយ៉ូទាំងនោះ សូមប្រើទម្រង់សំណើ optimization ដែលគាំទ្រ។ ពិនិត្យបេក្ខភាពមុនពេលអនុវត្ត ឬដាក់ឱ្យប្រើប្រាស់។

សូមមើល [ឯកសារយោងការវាយតម្លៃសម្រាប់កំណែដែលបានពិនិត្យ](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-evaluations_1.0.0-beta.2/cli/azd/extensions/azure.ai.evaluations/README.md) និង [កូដប្រភពពាក្យបញ្ជា optimization សម្រាប់កំណែដែលបានពិនិត្យ](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/internal/cmd/optimize.go) ដើម្បីមើលជម្រើសជាក់លាក់។

#### ការមើលជាមុននៃការដាក់ឱ្យប្រើប្រាស់ Hosted-Agent ដែលអាចអានបានតែប៉ុណ្ណោះ

សម្រាប់បរិស្ថានដែលភ្ជាប់ទៅ Foundry រួច និងមាន `azure.ai.agent` សេវាកម្មបង្រួបបង្រួមប្រភេទ `kind: hosted`សូមប្រៀបធៀបការកំណត់រចនាសម្ព័ន្ធដែលគាំទ្រ មុនពេលដាក់ឱ្យប្រើប្រាស់៖

```bash
azd deploy <service-name> --preview --no-prompt
```

ការមើលជាមុននេះមិនដាក់ឱ្យប្រើ agent ទេ។ វាមិនមែនជាការប្រៀបធៀបភាពខុសគ្នានៃហេដ្ឋារចនាសម្ព័ន្ធ និងសុវត្ថិភាពពេញលេញទេ៖ prompt/voice/workflow agents/ប្លង់ការកំណត់រចនាសម្ព័ន្ធចាស់ និងការកំណត់ hosted មួយចំនួន មិនស្ថិតក្នុងវិសាលភាពរបស់វាទេ។ លទ្ធផល `unknown` មិនមែនជាការអនុម័តឱ្យដាក់ឱ្យប្រើប្រាស់ទេ។ មិនមានពាក្យបញ្ជាដាច់ដោយឡែកសម្រាប់ `azd ai agent deploy` ឬ agent ទេ `--dry-run` សូមប្រើលំហូរការងារដាក់ឱ្យប្រើប្រាស់ស្នូល។

### Model Context Protocol (MCP) ជាមួយ `azd mcp`

AZD មានការគាំទ្រម៉ាស៊ីនមេ MCP ភ្ជាប់មកជាមួយ (អាល់ហ្វា)ដែលអនុញ្ញាតឱ្យភ្នាក់ងារ AI និងឧបករណ៍ធ្វើអន្តរកម្មជាមួយធនធាន Azure របស់អ្នក តាមរយៈ protocol ស្តង់ដារ៖

```bash
# Start the MCP server for your project
azd mcp start

# Review current Copilot consent rules for tool execution
azd copilot consent list
```

ម៉ាស៊ីនមេ MCP បង្ហាញបរិបទគម្រោង azd របស់អ្នក—បរិស្ថាន សេវាកម្ម និងធនធាន Azure—ទៅកាន់ឧបករណ៍អភិវឌ្ឍន៍ដែលប្រើ AI។ វាអនុញ្ញាតឱ្យ៖

- **ការដាក់ឱ្យប្រើប្រាស់ដោយជំនួយ AI**: អនុញ្ញាតឱ្យ coding agents សួរព័ត៌មានអំពីស្ថានភាពគម្រោងរបស់អ្នក និងចាប់ផ្តើមការដាក់ឱ្យប្រើប្រាស់
- **ការស្វែងរកធនធាន**: ឧបករណ៍ AI អាចរកឃើញធនធាន Azure ដែលគម្រោងរបស់អ្នកប្រើ
- **ការគ្រប់គ្រងបរិស្ថាន**: ភ្នាក់ងារអាចប្តូររវាងបរិស្ថាន dev/staging/និង production

### ការបង្កើតហេដ្ឋារចនាសម្ព័ន្ធដោយប្រើ `azd infra generate`

សម្រាប់បន្ទុកការងារ AI នៅ production អ្នកអាចបង្កើត និងកែតម្រូវ Infrastructure as Code ជំនួសឱ្យការពឹងផ្អែកលើការផ្តល់ធនធានដោយស្វ័យប្រវត្តិ៖

```bash
# Generate supported infrastructure for this project type
azd infra generate
```

ការគាំទ្រអាស្រ័យលើគម្រោង/host និង provider ដែលបានដំឡើង។ នេះមិនមែនជាពាក្យបញ្ជាវិស្វកម្មបញ្ច្រាសទូទៅសម្រាប់ធនធាន Azure ណាមួយឡើយ ហើយក៏មិនមែនជាការធានាថានឹងបង្កើតទាំង Bicep និង Terraform ដែរ។ ដំណើរការ `azd infra generate --help` ហើយពិនិត្យទម្រង់ដែលបានបង្កើត។ នៅកន្លែងដែលគាំទ្រ ការសរសេរ IaC ទៅក្នុងថាសអនុញ្ញាតឱ្យអ្នក៖
- ពិនិត្យ និងធ្វើសវនកម្មហេដ្ឋារចនាសម្ព័ន្ធមុនពេលដាក់ឱ្យប្រើប្រាស់
- បន្ថែមគោលការណ៍សុវត្ថិភាពផ្ទាល់ខ្លួន (ច្បាប់បណ្តាញ និង private endpoints)
- បញ្ចូលទៅក្នុងដំណើរការពិនិត្យ IaC ដែលមានស្រាប់
- គ្រប់គ្រងកំណែការផ្លាស់ប្តូរហេដ្ឋារចនាសម្ព័ន្ធដាច់ដោយឡែកពីកូដកម្មវិធី

### Hooks សម្រាប់វដ្តជីវិត Production

Hooks របស់ AZD អនុញ្ញាតឱ្យអ្នកបញ្ចូលតក្កវិជ្ជាផ្ទាល់ខ្លួននៅគ្រប់ដំណាក់កាលនៃវដ្តជីវិតនៃការដាក់ឱ្យប្រើប្រាស់—ដែលមានសារៈសំខាន់សម្រាប់លំហូរការងារ AI នៅ production៖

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

**Hooks production ដែលណែនាំសម្រាប់បន្ទុកការងារ AI:**

| Hook | ករណីប្រើប្រាស់ |
|------|----------|
| `preprovision` | ផ្ទៀងផ្ទាត់កូតា subscription សម្រាប់សមត្ថភាពម៉ូដែល AI |
| `postprovision` | ផ្ទៀងផ្ទាត់ការតភ្ជាប់ឯកជន និងលទ្ធផលធនធានដែលត្រូវការ |
| `predeploy` | ដំណើរការតេស្តសុវត្ថិភាព AI និងផ្ទៀងផ្ទាត់ prompt templates |
| `postdeploy` | សាកល្បង agent ឱ្យដំណើរការ និងផ្ទៀងផ្ទាត់ការតភ្ជាប់ម៉ូដែល |

### ការកំណត់រចនាសម្ព័ន្ធ/Pipeline CI/CD

ដំបូង សូមផ្ទៀងផ្ទាត់គម្រោងក្នុងមូលដ្ឋាន និងបញ្ចប់ការដំណើរការ `azd up`ដោយជោគជ័យ។ បន្ទាប់មកប្រើ `azd pipeline config` ដើម្បីភ្ជាប់វាទៅ GitHub Actions ឬ Azure Pipelines ដោយប្រើ authentication របស់ Azure ដែលមានសុវត្ថិភាព៖

```bash
# Configure CI/CD pipeline (interactive)
azd pipeline config

# Configure with a specific provider
azd pipeline config --provider github
```

ពាក្យបញ្ជានេះ៖
- បង្កើត ឬកំណត់រចនាសម្ព័ន្ធអត្តសញ្ញាណ pipeline។ ពិនិត្យវិសាលភាព role ដែលបានបង្កើត/និងសិទ្ធិអនុញ្ញាត ជំនួសឱ្យការសន្មតថាមានសិទ្ធិតិចបំផុត
- កំណត់រចនាសម្ព័ន្ធព័ត៌មានសម្ងាត់សហព័ន្ធ (ដោយមិនរក្សាទុក secrets)
- បង្កើត ឬធ្វើបច្ចុប្បន្នភាពឯកសារនិយមន័យ pipeline
- កំណត់អថេរបរិស្ថានដែលត្រូវការនៅក្នុងប្រព័ន្ធ CI/CD របស់អ្នក

#### ជាជំហានៗ៖ pipeline GitHub Actions ដំបូងរបស់អ្នក

នេះជាការណែនាំពេញលេញ ចាប់ពីគម្រោង azd ដែលដំណើរការបាន រហូតដល់ការដាក់ឱ្យប្រើប្រាស់ដោយស្វ័យប្រវត្តិរាល់ពេល push។

**1. ត្រូវប្រាកដថាគម្រោងរបស់អ្នកស្ថិតនៅលើ GitHub**

```bash
git init
git add .
git commit -m "Initial azd project"
gh repo create my-ai-app --private --source=. --push
```

**2. ដំណើរការការកំណត់រចនាសម្ព័ន្ធ pipeline**

```bash
azd pipeline config --provider github
```

azd នឹងណែនាំអ្នកជាជំហានៗ ដើម្បី៖
- សួរថាតើត្រូវប្រើ Azure subscription និងបរិស្ថានណា
- បង្កើត Entra **app registration + service principal** សម្រាប់ pipeline
- រៀបចំ **ព័ត៌មានសម្ងាត់សហព័ន្ធ (OIDC)**—ដើម្បីឱ្យ GitHub ធ្វើ authentication ទៅ Azure ដោយប្រើ token ដែលមានអាយុកាលខ្លី ហើយ **មិនរក្សាទុក secrets ណាមួយ**
- បញ្ជូន **អថេរ** ដែលត្រូវការទៅកាន់ឃ្លាំង GitHub របស់អ្នក (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`, `AZURE_ENV_NAME`, `AZURE_LOCATION`)

**3. យល់ពី workflow ដែលបានបង្កើត**

សម្រាប់ template ដែលគាំទ្រ សូមកំណត់រចនាសម្ព័ន្ធ/ហើយពិនិត្យ `.github/workflows/azure-dev.yml`។ ឧទាហរណ៍ Foundry ខាងក្រោមរក្សាទុកជំហាន checkout, OIDC sign-in និងការកំណត់បរិស្ថានគោលដៅ ព្រមទាំងដំឡើង GA bundle និង evaluations នៅលើ runner។ បន្ថែម toolchain របស់កម្មវិធី និងតម្រូវការរបស់ infrastructure provider។ សម្រាប់ Terraform សូមរក្សាជំហាន setup, remote-state និង authentication ដែលបានបង្កើត។ ជ្រើសរើស និងកំណត់ AZD កំណែដែលបានពិនិត្យរួច ចាប់ពី 1.37.0 ឡើងទៅ។ អត្ថបទដកស្រង់នេះប្រើកំណែអប្បបរមាដែលបានរៀបរាប់ក្នុងសេចក្តីប្រកាស។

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

ជំហាន evaluation ត្រូវការឯកសារ `evals/azure.eval.yaml`ដែលបាន commit និងសេចក្តីយោងសេវាកម្មរបស់វានៅក្នុង `azure.yaml`ធនធានសាកល្បងដែលមិនមានព័ត៌មានសម្ងាត់ និងបានពិនិត្យរួច ព្រមទាំងសិទ្ធិចូលប្រើរបស់ pipeline ទៅកាន់សំណុំទិន្នន័យ អ្នកវាយតម្លៃ និងការដាក់ឱ្យប្រើប្រាស់ម៉ូដែលដែលបានយោង។ កំណត់រចនាសម្ព័ន្ធ `quality` evaluation មុននឹងបើកជំហាននេះ។ ប្រសិនបើគម្រោងរបស់អ្នកមិនប្រើវា សូមដកទាំងជំហាននេះ និងការដំឡើង evaluations ចេញ។ ការដំណើរការដែលបញ្ចប់ដោយខ្លួនឯង មិនមែនជាលក្ខខណ្ឌវាស់គុណភាពទេ៖ ឧទាហរណ៍នេះតម្រូវឱ្យករណីសរុបយ៉ាងហោចណាស់ 90% ឆ្លងកាត់។

ប្រើបរិស្ថាន AZD ដាច់ដោយឡែក និងការអនុម័តសមស្របសម្រាប់ដំណាក់កាលនីមួយៗ។ ក្រុម concurrency ធ្វើឱ្យ workflow នេះដំណើរការតាមលំដាប់ប៉ុណ្ណោះ មិនមែនឧបករណ៍ ឬឃ្លាំងផ្សេងទៀតដែលកំពុងធ្វើបច្ចុប្បន្នភាព agent ដូចគ្នាទេ។ ផ្តល់សិទ្ធិធនធាន និង Foundry ដែលត្រូវការដល់អត្តសញ្ញាណ pipeline ហើយរក្សាទុកព័ត៌មានសម្ងាត់ runtime ដែលចាំបាច់ក្នុង secrets មិនមែនក្នុងការកំណត់រចនាសម្ព័ន្ធដែលបាន commit ទេ។ សូមមើល [ការណែនាំ CI របស់ Foundry ពេញលេញ/CD](https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli) សម្រាប់តម្រូវការជាក់លាក់របស់ provider។

**4. ផ្ទៀងផ្ទាត់ថាវាដំណើរការ**

```bash
# Push a change to trigger the pipeline
git commit -am "Trigger pipeline" --allow-empty
git push
```

បើកផ្ទាំង **Actions** ក្នុងឃ្លាំង GitHub របស់អ្នក ហើយមើលការដំណើរការ workflow `azd provision` និង `azd deploy` ដោយស្វ័យប្រវត្តិ។

> **ហេតុអ្វីបានជាព័ត៌មានសម្ងាត់សហព័ន្ធមានសារៈសំខាន់:** pipeline ចាស់ៗរក្សាទុក client secret នៅក្នុង GitHub។ ព័ត៌មានសម្ងាត់សហព័ន្ធ OIDC លុបបំបាត់ secret នោះទាំងស្រុង—GitHub ស្នើសុំ token ដែលមានអាយុកាលខ្លីនៅពេលដំណើរការ ដែលមានសុវត្ថិភាពជាង និងមិនចាំបាច់ប្តូរ ឬព្រួយបារម្ភពីការលេចធ្លាយ។ នេះជាលំនាំដើមដែល `azd pipeline config` រៀបចំ។

> **Secrets ធៀបនឹង variables:** សញ្ញាសម្គាល់ដែលមិនមានព័ត៌មានរសើប (`AZURE_CLIENT_ID`ជាដើម) ដាក់ក្នុង repo **variables**. ប្រសិនបើកម្មវិធីរបស់អ្នកពិតជាត្រូវការ secret នៅពេល build សូមបន្ថែមវាជា GitHub **secret** ហើយយោងទៅវាដោយប្រើ `${{ secrets.NAME }}`—ប៉ុន្តែគួរប្រើ Key Vault + managed identity នៅពេល runtime (សូមមើល [ជំពូកទី 3](../chapter-03-configuration/authsecurity.md)).

**លំហូរការងារ production ដោយប្រើ pipeline config:**

```bash
# 1. Set up production environment
azd env new production
azd env set AZURE_OPENAI_CAPACITY 100

# 2. Configure the pipeline
azd pipeline config --provider github

# 3. Review the generated trigger, provisioning/deployment steps, and approvals
```

#### ជាជំហានៗ៖ Azure DevOps Pipelines

ចូលចិត្ត Azure DevOps ជាង GitHub Actions មែនទេ? azd គាំទ្រវាដោយផ្ទាល់តាមរយៈ `azdo` provider។ លំហូរការងារស្ទើរតែដូចគ្នា—azd បង្កើតឯកសារ pipeline បង្កើត service connection និងរៀបចំ authentication។

**1. ត្រូវប្រាកដថាអ្នកមានគម្រោង Azure DevOps**

អ្នកត្រូវការអង្គការ និងគម្រោងនៅ `https://dev.azure.com/<your-org>`។ បង្កើត Personal Access Token (PAT) ដែលមាន **Build (Read & execute)**, **Code (Read & write)**, និង **Service Connections (Read, query & manage)** scopes—azd នឹងស្នើសុំវាពីអ្នក។

**2. កំណត់រចនាសម្ព័ន្ធ pipeline**

```bash
azd pipeline config --provider azdo
```

azd នឹង៖
- សួរអំពីអង្គការ និងគម្រោង Azure DevOps របស់អ្នក
- បង្កើត (ឬប្រើឡើងវិញ) នូវ **service connection** ទៅ Azure ដោយប្រើ service principal
- កំណត់រចនាសម្ព័ន្ធ **workload identity federation (OIDC)** ដើម្បីមិនរក្សាទុក client secret
- កំណត់រចនាសម្ព័ន្ធនិយមន័យ pipeline (ជាទូទៅ `.azdo/pipelines/azure-dev.yml`) ដោយប្រើ pipeline template របស់គម្រោង

**3. ពិនិត្យ pipeline ដែលបានបង្កើត**

ប្រើ pipeline ដែលបានបង្កើតសម្រាប់គម្រោង រួមទាំងជំហាន **Azure service connection និង AZD authentication របស់វា**. ឯកសារណែនាំផ្លូវការរបស់ [Azure Pipelines](https://learn.microsoft.com/azure/developer/azure-developer-cli/pipeline-azure-pipelines) បង្ហាញផ្នែក installer ខាងក្រោម។ នេះគ្រាន់តែជា **ការដំឡើងប៉ុណ្ណោះ**, មិនមែនជាលំហូរការងារដាក់ឱ្យប្រើប្រាស់ដែលអាចដំណើរការដោយមាន authentication ទេ៖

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

ដំឡើងផ្នែកបន្ថែម Azure DevOps របស់ AZD ប្រសិនបើ task នោះមិនមានក្នុងអង្គការរបស់អ្នក។ សម្រាប់ការងារ Foundry សូមផ្ទៀងផ្ទាត់ថា AZD 1.37.0+ ហើយដំឡើង `microsoft.foundry` នៅលើ runner ព្រមទាំង `azure.ai.evaluations` នៅពេលត្រូវការការវាយតម្លៃ។ កុំចម្លងជំហាន `azd provision`/`azd deploy` shell ទទេៗដោយគ្មាន authentication៖ ការកំណត់ service connection មិនមានន័យថាដំណើរការទាំងអស់បានចូល AZD ដោយស្វ័យប្រវត្តិទេ។ អនុវត្តតាម OIDC login និងបរិបទ task ដែលបានអនុញ្ញាតរបស់ template ដែលបានបង្កើត ហើយផ្តល់បរិស្ថានដែលបានជ្រើស/subscription/និងទីតាំង។

**4. តើ variables មកពីណា**

azd រក្សាទុកតម្លៃបរិស្ថាន (`AZURE_ENV_NAME`, `AZURE_LOCATION`, `AZURE_SUBSCRIPTION_ID`) ជា **ក្រុមអថេរ** នៅក្នុង Azure DevOps ដើម្បីឱ្យ pipeline អាចអានវាបាន។ អ្នកអាចមើល និងកែសម្រួលវានៅក្រោម **Pipelines → Library**.

> **អត្ថប្រយោជន៍ OIDC ដូចគ្នានឹង GitHub:** provider `azdo` ក៏កំណត់រចនាសម្ព័ន្ធ workload identity federation ជាលំនាំដើមដែរ ដូច្នេះមិនមាន client secret រក្សាទុកក្នុង service connection ទេ—Azure DevOps ប្តូរ token ដែលមានអាយុកាលខ្លីនៅពេល runtime។ បញ្ជូន `--auth-type client-credentials` លុះត្រាតែអង្គការរបស់អ្នកមិនទាន់អាចប្រើ OIDC បាន។

**5. ដំណើរការវា**

```bash
git commit -am "Add Azure DevOps pipeline" --allow-empty
git push
```

បើក **Pipelines** ក្នុង Azure DevOps ដើម្បីមើលការដំណើរការ `azd provision` និង `azd deploy` ដំណើរការ។

### ការបន្ថែម Components ដោយប្រើ `azd add`

បន្ថែមសេវាកម្ម Azure ទៅក្នុងគម្រោងដែលមានស្រាប់ជាបន្តបន្ទាប់៖

```bash
# Add a new service component interactively
azd add
```

វាមានប្រយោជន៍ជាពិសេសសម្រាប់ពង្រីកកម្មវិធី AI នៅ production—ឧទាហរណ៍ បន្ថែមសេវាកម្មស្វែងរកវ៉ិចទ័រ endpoint agent ថ្មី ឬសមាសភាគត្រួតពិនិត្យទៅក្នុងការដាក់ឱ្យប្រើប្រាស់ដែលមានស្រាប់។

## ធនធានបន្ថែម

- **ក្របខណ្ឌ Well-Architected របស់ Azure**: [ការណែនាំអំពីបន្ទុកការងារ AI](https://learn.microsoft.com/azure/well-architected/ai/)
- **ឯកសារ Microsoft Foundry**: [ឯកសារផ្លូវការ](https://learn.microsoft.com/azure/ai-studio/)
- **Community Templates**: [Azure Samples](https://github.com/Azure-Samples)
- **សហគមន៍ Discord**: [#channel Azure](https://discord.gg/microsoft-azure)
- **ជំនាញ Agent សម្រាប់ Azure**: [microsoft/github-copilot-for-azure នៅលើ skills.sh](https://skills.sh/microsoft/github-copilot-for-azure) - ជំនាញ agent ដែលអាចប្រើឡើងវិញបានសម្រាប់ Azure AI, Foundry, ការដាក់ឱ្យប្រើប្រាស់ ការបង្កើនប្រសិទ្ធភាពថ្លៃដើម និងការវិនិច្ឆ័យ។ ដំឡើងក្នុងកម្មវិធីកែសម្រួលកូដរបស់អ្នក៖
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

**ការរុករកជំពូក:**
- **📚 ទំព័រដើមវគ្គសិក្សា**: [AZD សម្រាប់អ្នកចាប់ផ្តើមដំបូង](../../README.md)
- **📖 ជំពូកបច្ចុប្បន្ន**: ជំពូកទី 8 - លំនាំសម្រាប់ Production និងសហគ្រាស
- **⬅️ ជំពូកមុន**: [ជំពូកទី 7៖ ការដោះស្រាយបញ្ហា](../chapter-07-troubleshooting/debugging.md)
- **⬅️ ពាក់ព័ន្ធផងដែរ**: [មន្ទីរពិសោធន៍សិក្ខាសាលា AI](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 បញ្ចប់វគ្គសិក្សា**: [AZD សម្រាប់អ្នកចាប់ផ្តើមដំបូង](../../README.md)

**ចងចាំ**: បន្ទុកការងារ AI នៅក្នុងបរិស្ថានផលិតកម្មត្រូវការការរៀបចំផែនការយ៉ាងប្រុងប្រយ័ត្ន ការត្រួតពិនិត្យ និងការបង្កើនប្រសិទ្ធភាពជាបន្តបន្ទាប់។ ចាប់ផ្តើមជាមួយគំរូទាំងនេះ ហើយកែសម្រួលវាឱ្យសមស្របតាមតម្រូវការជាក់លាក់របស់អ្នក។

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->