# AZD सँग उत्पादन AI कार्यभारका उत्कृष्ट अभ्यासहरू

**अध्याय नेभिगेसन:**
- **📚 पाठ्यक्रमको गृहपृष्ठ**: [शुरुआतीहरूका लागि AZD](../../README.md)
- **📖 हालको अध्याय**: अध्याय ८ - उत्पादन र उद्यम ढाँचाहरू
- **⬅अघिल्लो अध्याय**: [अध्याय ७: समस्या निवारण](../chapter-07-troubleshooting/debugging.md)
- **⬅सम्बन्धित पनि**: [AI कार्यशाला प्रयोगशाला](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 पाठ्यक्रम पूरा भयो**: [शुरुआतीहरूका लागि AZD](../../README.md)

## अवलोकन

यस मार्गदर्शिकाले Azure Developer CLI प्रयोग गरेर उत्पादन AI डिजाइन ढाँचाहरू व्याख्या गर्छ (AZD)। यो डिजाइन सन्दर्भ हो, परिनियोजन गर्न मिल्ने अनुप्रयोग वा उत्पादन प्रमाणीकरण होइन।

**उदाहरणका सीमाहरू:** पूर्ण भनेर स्पष्ट रूपमा वर्णन नगरिएसम्म, Bicep का अंशहरूले समावेशी टेम्प्लेटबाट आउने प्यारामिटर र सन्दर्भित स्रोतहरू उपलब्ध छन् भनी मान्छन्। तिनमा होस्ट छविहरू/योजनाहरू, पहिचानहरू, भूमिका नियुक्तिहरू, DNS, आउटपुटहरू र अन्य आवश्यक एकीकरण समावेश छैनन्। YAML सेवा पथहरू र हुक/परीक्षण स्क्रिप्टहरू सिर्जना गर्नुपर्ने उदाहरणका फाइलहरू हुन् **तपाईंको आफ्नै अनुप्रयोगमा**; तिनलाई यो पाठ्यक्रमले उपलब्ध गराएको छैन। काम गरिरहेको AZD नमुनालाई आधारका रूपमा प्रयोग गर्नुहोस्, पूर्ण पूर्वाधार कम्पाइल गर्नुहोस् र उत्पादनमा प्रयोग गर्नुअघि पृथक वातावरणमा परीक्षण गर्नुहोस्।

## समेटिएका मुख्य चुनौतीहरू

उत्पादनका सामान्य सरोकारहरूमा बहु-सेवा परिनियोजन, पहिचान र गोप्य जानकारीको व्यवस्थापन, स्केलिङ, लागत नियन्त्रण र अनुगमन पर्छन्। यहाँ मापन गरिएको व्यापकताको कुनै दाबी गरिएको छैन।

## उत्पादन AI का वास्तुकला ढाँचाहरू

### ढाँचा १: माइक्रोसर्भिसेज AI वास्तुकला

**कहिले प्रयोग गर्ने**: धेरै क्षमताहरू भएका जटिल AI अनुप्रयोगहरू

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

**AZD कार्यान्वयन**:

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

### ढाँचा २: घटना-आधारित AI प्रशोधन

**कहिले प्रयोग गर्ने**: ब्याच प्रशोधन, कागजात विश्लेषण, एसिङ्क्रोनस कार्यप्रवाहहरू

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

यसले नेमस्पेसका अंशहरू मात्र सिर्जना गर्छ, हब, कतार, सदस्यता वा Function ट्रिगरहरू होइन। चलाउन मिल्ने Function का लागि होस्टिङ योजना, रनटाइम/भण्डारण कन्फिगरेसन, संलग्न पहिचान, RBAC र नेटवर्क पहुँच पनि चाहिन्छ। Key Vault सन्दर्भलाई गोप्य जानकारी पढ्ने अनुमति चाहिन्छ; एन्डपोइन्ट URL आफैँ प्रमाणपत्र होइन।

## AI एजेन्टको स्वास्थ्यबारे विचार

परम्परागत वेब एप बिग्रँदा लक्षणहरू परिचित हुन्छन्: पृष्ठ लोड हुँदैन, API ले त्रुटि फर्काउँछ वा परिनियोजन असफल हुन्छ। AI-सञ्चालित अनुप्रयोगहरूमा पनि यी सबै समस्या आउन सक्छन्—तर स्पष्ट त्रुटि सन्देश नदेखिने गरी अझ सूक्ष्म रूपमा गलत व्यवहार पनि हुन सक्छ।

यस खण्डले AI कार्यभार अनुगमनका लागि मानसिक ढाँचा बनाउन मद्दत गर्छ, ताकि केही ठीक नदेखिँदा कहाँ हेर्ने भन्ने तपाईंलाई थाहा होस्।

### एजेन्टको स्वास्थ्य परम्परागत एपको स्वास्थ्यभन्दा कसरी फरक हुन्छ

परम्परागत एपहरूमा पनि सूक्ष्म शुद्धता-असफलता हुन सक्छन्। AI एजेन्टले सामान्य उपलब्धता र शुद्धताका सरोकारहरूमा अनिश्चित प्रतिक्रिया गुणस्तर थप्छ। एजेन्टको स्वास्थ्यलाई दुई तहमा विचार गर्नुहोस्:

| तह | केमा ध्यान दिने | कहाँ हेर्ने |
|-------|--------------|---------------|
| **पूर्वाधारको स्वास्थ्य** | के सेवा चलिरहेको छ? स्रोतहरू उपलब्ध गराइएका छन्? एन्डपोइन्टहरू पहुँचयोग्य छन्? | `azd monitor`र Azure Portal मा स्रोतको स्वास्थ्य, कन्टेनर/एप लगहरू |
| **व्यवहारको स्वास्थ्य** | के एजेन्टले सही जवाफ दिइरहेको छ? प्रतिक्रियाहरू समयमै आइरहेका छन्? मोडेललाई सही तरिकाले कल गरिएको छ? | Application Insights ट्रेसहरू, मोडेल कल विलम्बता मेट्रिक्स, प्रतिक्रिया गुणस्तरका लगहरू |

पूर्वाधारको स्वास्थ्य परिचित विषय हो—यो कुनै पनि azd एपका लागि उस्तै हुन्छ। व्यवहारको स्वास्थ्य भने AI कार्यभारले थप्ने नयाँ तह हो।

### AI एपहरूले अपेक्षाअनुसार व्यवहार नगर्दा कहाँ हेर्ने

तपाईंको AI अनुप्रयोगले अपेक्षित नतिजा दिइरहेको छैन भने, यहाँ एउटा अवधारणात्मक जाँचसूची छ:

1. **आधारभूत कुराबाट सुरु गर्नुहोस्.** के एप चलिरहेको छ? के यसले आफ्ना निर्भरताहरूसम्म पुग्न सक्छ? कुनै पनि एपमा जस्तै `azd monitor` र स्रोतको स्वास्थ्य जाँच गर्नुहोस्।
2. **मोडेल जडान जाँच्नुहोस्.** के तपाईंको अनुप्रयोगले AI मोडेललाई सफलतापूर्वक कल गरिरहेको छ? असफल वा समयसीमा नाघेका मोडेल कलहरू AI एपका समस्याहरूको सबैभन्दा सामान्य कारण हुन् र तपाईंको अनुप्रयोगका लगहरूमा देखिन्छन्।
3. **इनपुट र ग्राउन्डिङलाई सुरक्षित रूपमा जाँच्नुहोस्.** गलत जवाफहरू पुनःप्राप्ति, निर्देशन, मोडेलका सीमितता वा उपकरण कार्यान्वयनका कारण हुन सक्छन्। पहुँच-नियन्त्रित र पहिचान हटाइएको निदानात्मक डेटा प्रयोग गर्नुहोस्; उत्पादनमा अन्धाधुन्ध रूपमा प्रॉम्प्ट/र प्रतिक्रियाको लगिङ सक्षम नगर्नुहोस्।
4. **प्रतिक्रिया विलम्बता समीक्षा गर्नुहोस्.** AI मोडेल कलहरू सामान्य API कलभन्दा ढिला हुन्छन्। तपाईंको एप सुस्त लागेमा मोडेल प्रतिक्रिया समय बढेको छ कि छैन जाँच्नुहोस्—यसले थ्रोटलिङ, क्षमताका सीमा वा क्षेत्र-स्तरको भीड देखाउन सक्छ।
5. **लागतका सङ्केतहरूमा ध्यान दिनुहोस्.** टोकन प्रयोग वा API कलमा अप्रत्याशित वृद्धि भएमा लूप, गलत तरिकाले कन्फिगर गरिएको प्रॉम्प्ट वा अत्यधिक पुनःप्रयासको सङ्केत हुन सक्छ।

तपाईंले तुरुन्तै अवलोकनीयता उपकरणहरूमा निपुण हुनुपर्दैन। मुख्य कुरा के हो भने AI अनुप्रयोगहरूमा अनुगमन गर्नुपर्ने व्यवहारको अतिरिक्त तह हुन्छ, र azd को अन्तर्निर्मित अनुगमनले (`azd monitor`) दुवै तहको अनुसन्धान सुरु गर्न आधार दिन्छ।

---

## सुरक्षा उत्कृष्ट अभ्यासहरू

### १. शून्य-विश्वास सुरक्षा मोडेल

**कार्यान्वयन रणनीति**:
- प्रमाणीकरणबिना कुनै पनि सेवाबीच सञ्चार नगर्ने
- सबै API कलहरूमा व्यवस्थित पहिचान प्रयोग गर्ने
- निजी एन्डपोइन्टमार्फत नेटवर्क अलगाव
- न्यूनतम विशेषाधिकारका पहुँच नियन्त्रणहरू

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

### २. गोप्य जानकारीको सुरक्षित व्यवस्थापन

**Key Vault एकीकरण ढाँचा**:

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

रनटाइम पहिचान तोक्नुहोस् `Key Vault Secrets User` उपयुक्त दायरामा र होस्टमा संलग्न गर्नुहोस्; `enableRbacAuthorization` एक्लैले पहुँच दिँदैन। OpenAI मा व्यवस्थित पहिचान प्रमाणीकरणलाई प्राथमिकता दिनुहोस् `disableLocalAuth: true`. वैकल्पिक कुञ्जी गोप्य जानकारी कुञ्जी-सक्षम खाताका लागि मात्र उपयुक्त हुन्छ, र प्रावधान गर्ने प्रिन्सिपललाई गोप्य जानकारी लेख्ने अनुमति पनि चाहिन्छ।

### ३. नेटवर्क सुरक्षा

**निजी एन्डपोइन्ट कन्फिगरेसन**:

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

निजी एन्डपोइन्टका लागि निजी DNS जोन समूहहरू पनि आवश्यक हुन्छन्/VNet लिङ्क र अनुप्रयोगको VNet एकीकरण। तिनले सार्वजनिक पहुँच स्वतः रोक्दैनन्: निजी कनेक्टिभिटी र परिनियोजन पहुँच पुष्टि गरेपछि AI खाताको सार्वजनिक नेटवर्क पहुँच स्पष्ट रूपमा बन्द गर्नुहोस्।

## कार्यसम्पादन र स्केलिङ

### १. स्वतः-स्केलिङ रणनीतिहरू

**Container Apps स्वतः-स्केलिङ**:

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

### २. क्यासिङ रणनीतिहरू

**AI प्रतिक्रियाका लागि Redis क्यास**:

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

Azure Cache for Redis Basic/Standard/Premium को [सेवा-निवृत्तिको मार्गमा छ](https://learn.microsoft.com/azure/azure-cache-for-redis/retirement-faq). नयाँ डिजाइनका लागि Azure Managed Redis र यसका दस्तावेजीकृत SKU, पहिचान तथा TLS कन्फिगरेसन प्रयोग गर्नुहोस्; यो पुरानो स्रोतलाई नयाँ उत्पादन प्रणालीमा जस्ताको तस्तै नक्कल नगर्नुहोस्। कनेक्सन-स्ट्रिङको पङ्क्ति काम नगर्ने नमुना हो, प्रमाणपत्र होइन। क्यास कुञ्जीहरूलाई प्राधिकरण, मोडेल/निर्देशन र पुनःप्राप्ति संस्करणअनुसार छुट्याएर म्याद राख्नुहोस्; केवल क्वेरीमा आधारित साझा क्यासले अर्को प्रयोगकर्ताको डेटा खुलाउन सक्छ।

### ३. लोड ब्यालेन्सिङ र ट्राफिक व्यवस्थापन

**WAF सहितको Application Gateway**:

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

यो आंशिक गेटवे स्रोत हो: वास्तविक परिनियोजनका लागि गेटवे सबनेट/IP कन्फिगरेसन, फ्रन्टएन्ड IP र पोर्ट, TLS लिसनरहरू/प्रमाणपत्र, ब्याकएन्ड HTTP सेटिङहरू/प्रोबहरू, रुटिङ नियम र प्राथमिकताहरू, साथै समीक्षा गरिएको WAF नीति चाहिन्छ। TLS होस्टनेम/SNI र प्रमाणीकरण Container App ब्याकएन्डसँग मेल खानुपर्छ।

## 💰 लागत अनुकूलन

### १. स्रोतको उपयुक्त आकार निर्धारण

**वातावरणअनुसारका कन्फिगरेसनहरू**:

यी नामहरू **उदाहरणका लागि बनाइएका अनुकूल टेम्प्लेट इनपुटहरू**, स्वचालित AZD सेटिङहरू होइनन्। पहिले प्रत्येकलाई `infra/main.parameters.json`/Bicep र होस्ट कन्फिगरेसनमा नक्साङ्कन गर्नुहोस्। उदाहरणका लागि, RAG नमुनाले `AZURE_SEARCH_SERVICE_SKU` र `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY`प्रयोग गर्छ, तलका सामान्य नामहरू होइन। Container Apps मेमोरीका लागि वास्तविक स्रोतमा `1Gi` जस्तो समर्थित एकाइ दिनुहोस्। पूर्वाधार परिवर्तनहरू लागू गर्न `azd up` वा `azd provision`; `azd deploy` मात्रले Bicep परिवर्तनहरू लागू हुँदैनन्।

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

### २. लागत अनुगमन र बजेटहरू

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

उदाहरणका प्राप्तकर्ताहरू बदल्नुहोस् र दायराका/अनुमतिहरू जाँच्नुहोस्। बजेट अलर्टहरू ढिलाइ भएको बिलिङ डेटामा आधारित हुन्छन् र खर्चको सीमा लागू गर्दैनन्।

### ३. टोकन प्रयोग अनुकूलन

**OpenAI लागत व्यवस्थापन**:

यो UI पूर्वावलोकनका लागि अक्षरमा आधारित अनुमान मात्र हो, **होइन** मोडेलका टोकन सीमाको जाँचकर्ता। उत्पादन कोडले प्रयोगमा रहेको मोडेलअनुसार उपयुक्त टोकनाइजर प्रयोग गर्नुपर्छ र प्रणाली निर्देशन, उपकरण स्किमा, इतिहास तथा आउटपुट बजेटलाई ध्यानमा राख्नुपर्छ। प्रयोगकर्ताको सन्देश अत्यधिक ठूलो भएमा चुपचाप काट्नुको सट्टा अस्वीकार गर्नुहोस्।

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

## अनुगमन र अवलोकनीयता

### १. व्यापक Application Insights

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

### २. AI-विशेष अनुगमन

**AI मेट्रिक्सका लागि अनुकूल ड्यासबोर्डहरू**:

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

यो JSON अनुप्रयोगले परिभाषित गरेको रूपरेखा हो, आयात गर्न मिल्ने Azure portal ड्यासबोर्ड स्किमा होइन। टोकन/लागतका क्वेरीहरूका लागि तपाईंको एपले ठ्याक्कै ती अनुकूल मेट्रिक्स निकाल्नुपर्छ; ती AZD ले सिर्जना गर्दैन। वास्तविक मोडेल एन्डपोइन्टअनुसार निर्भरता फिल्टरहरू मिलाउनुहोस्/स्प्यान नामहरू।

### ३. स्वास्थ्य जाँच र अपटाइम अनुगमन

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

## विपद् पुनःप्राप्ति र उच्च उपलब्धता

अघिल्लो परीक्षणले विद्यमान App Service `webApp` र Application Insights स्रोत भएको मान्छ। सामान्य उपलब्धता परीक्षणहरूमा शुल्क लाग्छ र पहुँचयोग्य एन्डपोइन्ट चाहिन्छ; निजी-मात्र एपहरूका लागि उपयुक्त निजी अनुगमन डिजाइन चाहिन्छ। URL पिङ परीक्षणहरू बहिष्कृत भएका छन्; यसको सट्टा प्रयोग गर्नुहोस् [मानक उपलब्धता परीक्षणहरू](https://learn.microsoft.com/azure/azure-monitor/app/availability).

### १. बहु-क्षेत्रीय परिनियोजन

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

वातावरणका भेरिएबलहरूले स्रोतको स्थान चयन गर्दैनन्। IaC ले छुट्टाछुट्टै क्षेत्रीय होस्टहरू उपलब्ध गराएर प्रत्येक सेवालाई `resourceName` वा `azd-service-name` ट्यागसँग बाँध्नुपर्छ। Traffic Manager को उदाहरण **छुट्टै App Service टोपोलोजी** (`primaryAppService`/`secondaryAppService`)हो, Container Apps घोषणाहरूका लागि रुटिङ होइन। Container Apps का लागि उपयुक्त रूपमा कन्फिगर गरिएको बाह्य एन्डपोइन्ट/फ्रन्ट डोर, TLS/अनुकूल डोमेन रुटिङ र स्वास्थ्य प्रोबहरू चाहिन्छ।

### २. डेटा ब्याकअप र पुनःप्राप्ति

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

भल्टले मात्र केही पनि ब्याकअप गर्दैन। कन्फिगर गर्नुहोस् **कार्यभारका लागि उपयुक्त र समर्थित नीति तथा ब्याकअप इन्स्ट्यान्स**, स्रोत अनुमतिहरू, अवधारण अवधि र पुनःस्थापना परीक्षणसहित [Azure Backup समर्थन म्याट्रिक्सहरू](https://learn.microsoft.com/azure/backup/backup-support-matrix)। होस्ट गरिएका Azure OpenAI मोडेल परिनियोजनहरूका लागि सामान्य Azure Backup नीति छैन। पूर्वाधार/मोडेल परिनियोजन परिभाषाहरूलाई स्रोत नियन्त्रणमा राख्नुहोस्; अपलोड गरिएका कागजात, अनुप्रयोग डेटा र फाइन-ट्युनिङ सामग्रीलाई सम्बन्धित ब्याकिङ सेवाका समर्थित ब्याकअप/निर्यात सुविधाहरू प्रयोग गरेर सुरक्षित गर्नुहोस्। RPO परिभाषित र परीक्षण गर्नुहोस्/RTO स्पष्ट रूपमा।

## DevOps र CI/CD एकीकरण

### १. GitHub Actions कार्यप्रवाह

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

यो **परीक्षण-मात्र भाग** हो, र यसले तपाईंले सिर्जना गरेको मान्छ `requirements.txt`, `tests/`र दुई सुरक्षा स्क्रिप्टहरू। प्रमाणीकृत OIDC प्रावधान/परिनियोजन कार्यहरू [CI/CD पाइपलाइन कन्फिगरेसन](#cicd-pipeline-configuration)सहित थप्नुहोस् `needs: test`, विश्वसनीय पुश/म्यानुअल ट्रिगर र सुरक्षित GitHub वातावरणहरू। अविश्वसनीय pull request कोडलाई क्लाउड प्रमाणपत्रसहित परिनियोजन नगर्नुहोस्। नयाँ runner मा चयन गरिएको स्थानीय AZD वातावरण हुँदैन; वातावरणका इनपुटहरू उपलब्ध गराउनुहोस्/सदस्यता/स्थान इनपुटहरू र प्रयोग गर्नुहोस् `azd auth login`, केवल `azure/login`.

### २. पूर्वाधार प्रमाणीकरण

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

अपेक्षित नतिजा: सबै अपेक्षित प्रकारहरू मौजूद हुँदा र नाम दिइएको मोडेल परिनियोजन उपलब्ध गराइँदा मात्र शून्य एक्जिट कोड र पूरा भएको सन्देश आउँछ। यसले इन्भेन्टरी/प्रावधान अवस्था **होइन** स्रोतको स्वास्थ्य, ठ्याक्कै टोपोलोजी, RBAC, नेटवर्क पहुँच वा मोडेलको व्यवहार। अपेक्षित प्रकारहरूलाई आफ्नो वास्तुकलाअनुसार मिलाउनुहोस्, त्यसपछि छुट्टै प्रमाणीकृत अनुप्रयोग तयारी परीक्षण गर्नुहोस्।

## उत्पादन तयारी जाँचसूची

### सुरक्षा ✅
- [ ] सबै सेवाले व्यवस्थित पहिचान प्रयोग गर्छन्
- [ ] गोप्य जानकारी Key Vault मा भण्डारण गरिएको छ
- [ ] निजी एन्डपोइन्टहरू कन्फिगर गरिएका छन्
- [ ] नेटवर्क सुरक्षा समूहहरू लागू गरिएका छन्
- [ ] न्यूनतम विशेषाधिकारसहित RBAC
- [ ] सार्वजनिक एन्डपोइन्टमा WAF सक्षम गरिएको छ

### कार्यसम्पादन ✅
- [ ] स्वतः-स्केलिङ कन्फिगर गरिएको छ
- [ ] क्यासिङ लागू गरिएको छ
- [ ] लोड ब्यालेन्सिङ सेटअप गरिएको छ
- [ ] स्थिर सामग्रीका लागि CDN
- [ ] डेटाबेस कनेक्सन पूलिङ
- [ ] टोकन प्रयोग अनुकूलन

### अनुगमन ✅
- [ ] Application Insights कन्फिगर गरिएको छ
- [ ] अनुकूल मेट्रिक्स परिभाषित गरिएका छन्
- [ ] अलर्टिङ नियमहरू सेटअप गरिएका छन्
- [ ] ड्यासबोर्ड सिर्जना गरिएको छ
- [ ] स्वास्थ्य जाँचहरू लागू गरिएका छन्
- [ ] लग अवधारण नीतिहरू

### विश्वसनीयता ✅
- [ ] बहु-क्षेत्रीय परिनियोजन
- [ ] ब्याकअप र पुनःप्राप्ति योजना
- [ ] सर्किट ब्रेकरहरू लागू गरिएका छन्
- [ ] पुनःप्रयास नीतिहरू कन्फिगर गरिएका छन्
- [ ] सहज रूपमा घटाइएको सेवा
- [ ] स्वास्थ्य जाँचका एन्डपोइन्टहरू

### लागत व्यवस्थापन ✅
- [ ] बजेट अलर्टहरू कन्फिगर गरिएका छन्
- [ ] स्रोतको उपयुक्त आकार निर्धारण
- [ ] Dev/परीक्षण छुटहरू लागू गरिएका छन्
- [ ] आरक्षित इन्स्ट्यान्सहरू खरिद गरिएका छन्
- [ ] लागत अनुगमन ड्यासबोर्ड
- [ ] नियमित लागत समीक्षा

### अनुपालन ✅
- [ ] डेटा आवाससम्बन्धी आवश्यकताहरू पूरा भएका छन्
- [ ] अडिट लगिङ सक्षम गरिएको छ
- [ ] अनुपालन नीतिहरू लागू गरिएका छन्
- [ ] सुरक्षा आधाररेखाहरू लागू गरिएका छन्
- [ ] नियमित सुरक्षा मूल्याङ्कन
- [ ] घटना प्रतिक्रिया योजना

## कार्यसम्पादन बेन्चमार्कहरू

### उदाहरणका उत्पादन लक्ष्यहरू

यी छलफल र लोड परीक्षणका लागि उदाहरण SLO हुन्, मापन गरिएका बेन्चमार्क वा प्रत्याभूति होइनन्। प्रतिक्रिया विलम्बता मोडेलको/आउटपुट लम्बाइमा निर्भर हुन्छ; मासिक टोकन खर्च केवल टोकन सङ्ख्यामा होइन, ट्राफिक र मूल्यमा निर्भर हुन्छ।

| मेट्रिक | लक्ष्य | अनुगमन |
|--------|--------|------------|
| **प्रतिक्रिया समय** | < २ सेकेन्ड | Application Insights |
| **उपलब्धता** | 99.9% | अपटाइम अनुगमन |
| **त्रुटि दर** | < 0.1% | अनुप्रयोग लगहरू |
| **मोडेल खर्च** | < $500/महिना (उदाहरण बजेट) | लागत व्यवस्थापन |
| **एकैसाथका प्रयोगकर्ताहरू** | 1000+ | १०००+ |
| **पुनःप्राप्ति समय** | < १ घण्टा | विपद् पुनःप्राप्ति परीक्षणहरू |

### लोड परीक्षण

लोड-परीक्षण स्क्रिप्टका लागि निम्न इन्टरफेसको खाका हो **तपाईंले कार्यान्वयन गर्नुपर्छ**; यो रिपोजिटरीले उपलब्ध गराउँदैन `scripts/load_test.py`। अनुरोध पेलोड, प्रमाणीकरण, प्रतिनिधिमूलक कार्यभार, पर्सेन्टाइल विलम्बता/त्रुटि जाँचहरू र खर्च सीमा परिभाषित गर्नुहोस्, अनि चलाउनुअघि आफूले रोजेको लोड-परीक्षण उपकरणमा राख्नुहोस्:

```bash
# Load testing script for AI applications
python scripts/load_test.py \
  --endpoint https://your-ai-app.azurewebsites.net \
  --concurrent-users 100 \
  --duration 300 \
  --ramp-up 60
```

## 🤝 समुदायका उत्कृष्ट अभ्यासहरू

Microsoft Foundry Discord समुदायको प्रतिक्रियाका आधारमा:

### समुदायका प्रमुख सिफारिसहरू:

1. **सानोबाट सुरु गर्नुहोस्, क्रमशः विस्तार गर्नुहोस्**: आधारभूत SKU बाट सुरु गर्नुहोस् र वास्तविक प्रयोगका आधारमा विस्तार गर्नुहोस्
2. **सबै कुरा अनुगमन गर्नुहोस्**: पहिलो दिनदेखि नै व्यापक अनुगमनको व्यवस्था गर्नुहोस्
3. **सुरक्षा स्वचालित बनाउनुहोस्**: एकरूप सुरक्षाका लागि infrastructure as code प्रयोग गर्नुहोस्
4. **राम्ररी परीक्षण गर्नुहोस्**: आफ्नो पाइपलाइनमा AI-विशिष्ट परीक्षण समावेश गर्नुहोस्
5. **लागतको योजना बनाउनुहोस्**: टोकनको प्रयोग अनुगमन गर्नुहोस् र सुरुमै बजेट अलर्टहरू सेट गर्नुहोस्

### जोगिनुपर्ने सामान्य समस्याहरू:

- ❌ कोडमा API key हरू हार्डकोड गर्ने
- ❌ उचित अनुगमनको व्यवस्था नगर्ने
- ❌ लागत अनुकूलनलाई बेवास्ता गर्ने
- ❌ विफलताका अवस्थाहरू परीक्षण नगर्ने
- ❌ स्वास्थ्य जाँचबिना डिप्लोय गर्ने

## AZD AI CLI आदेशहरू र एक्स्टेन्सनहरू

AZD मा AI कार्यभारका उत्पादन-स्तरीय कार्यप्रवाहलाई सरल बनाउने AI-विशिष्ट आदेशहरू र एक्स्टेन्सनहरूको बढ्दो सङ्ग्रह समावेश छ। यी उपकरणहरूले AI कार्यभारका लागि स्थानीय विकास र उत्पादन डिप्लोयमेन्टबीचको अन्तर जोड्छन्।

> **Foundry GA अद्यावधिक (2026-11-09):** यो `microsoft.foundry` बन्डलले प्राप्त गर्‍यो **1.0 / सामान्य उपलब्धता** मा [नोभेम्बर ५, २०२६](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)। यो कार्यप्रवाहका लागि **`azd >= 1.37.0`** प्रयोग गर्नुहोस्। पहिलेको `azd 1.37.2`, agents beta.23, र evaluations beta.2 को समीक्षा हालको बन्डल संस्करण होइन, स्थानान्तरण इतिहासका रूपमा तल राखिएको छ। यो कागजातको/स्रोत समीक्षा हो, प्रत्यक्ष डिप्लोयमेन्ट प्रमाणीकरण वा प्रत्येक वैकल्पिक एक्स्टेन्सन, API वा प्रिभ्यू सुविधाको GA भएको दाबी होइन।

### AI का लागि AZD एक्स्टेन्सनहरू

AI-विशिष्ट क्षमता थप्न AZD ले एक्स्टेन्सन प्रणाली प्रयोग गर्छ। यसरी एक्स्टेन्सनहरू स्थापना र व्यवस्थापन गर्नुहोस्:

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

**उपलब्ध AI एक्स्टेन्सनहरू:**

| एक्स्टेन्सन | उद्देश्य | स्थिति |
|-----------|---------|--------|
| `microsoft.foundry` | तलका सात मुख्य एक्स्टेन्सन स्थापना गर्ने मेटा-प्याकेज; यसको आफ्नै आदेश समूह छैन | GA बन्डल 1.0 |
| `azure.ai.agents` | `azd ai agent`: एजेन्ट सेटअप, स्थानीय कार्यान्वयन र सञ्चालन | समावेश; स्वतन्त्र रूपमा संस्करण निर्धारण गरिने |
| `azure.ai.connections` | `azd ai connection`: परियोजना जडानहरू | समावेश; स्वतन्त्र रूपमा संस्करण निर्धारण गरिने |
| `azure.ai.inspector` | `azd ai inspector`: स्थानीय Agent Inspector UI | समावेश; स्वतन्त्र रूपमा संस्करण निर्धारण गरिने |
| `azure.ai.projects` | `azd ai project`: परियोजना स्रोतहरू र मोडेल डिप्लोयमेन्टहरू | समावेश; स्वतन्त्र रूपमा संस्करण निर्धारण गरिने |
| `azure.ai.routines` | `azd ai routine`: तालिका र ट्रिगरहरू | समावेश; स्वतन्त्र रूपमा संस्करण निर्धारण गरिने |
| `azure.ai.skills` | `azd ai skill`: पुनःप्रयोगयोग्य व्यवहारसम्बन्धी दिशानिर्देशहरू | समावेश; स्वतन्त्र रूपमा संस्करण निर्धारण गरिने |
| `azure.ai.toolboxes` | `azd ai toolbox`: संस्करणयुक्त उपकरण सङ्ग्रहहरू | समावेश; स्वतन्त्र रूपमा संस्करण निर्धारण गरिने |
| `azure.ai.evaluations` | मूल्याङ्कन डेटासेट, मूल्याङ्कनकर्ता, eval समूह र रनहरू | छुट्टै स्थापना/रिलिज |
| `azure.ai.dataset` | डेटासेट दर्ता र संस्करण निर्धारण | छुट्टै स्थापना/रिलिज |
| `azure.ai.finetune` | Foundry मोडेल फाइन-ट्युनिङ | छुट्टै स्थापना/रिलिज |
| `azure.ai.models` | Foundry कस्टम मोडेलहरू | छुट्टै स्थापना/रिलिज |

स्थापना `azure.ai.agents` अलग-अलग रूपमा गर्दा पनि समर्थित छ र यसका निर्भरताहरू स्थापना हुन्छन्; GA कार्यप्रवाहका लागि यो पाठ्यक्रमले बन्डललाई पूर्वनिर्धारित मान्छ। बन्डल GA हुँदैमा यसका कम्पोनेन्टका वैकल्पिक सुविधाहरूको रिलिज स्थिति पनि सबै GA हुन्छ भन्ने ग्यारेन्टी हुँदैन। हेर्नुहोस् [एक्स्टेन्सन प्याकेजिङ र प्रमाणीकरण](https://learn.microsoft.com/azure/foundry/agents/how-to/install-cli-foundry-extensions) र प्रयोग गर्नुअघि स्थापित आदेशहरूको मद्दत जाँच्नुहोस्।

> पहिले core CLI लाई अद्यावधिक गर्नुहोस् `azd update` वा उपयुक्त [स्थापना/अद्यावधिक विधि](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)त्यसपछि चलाउनुहोस् `azd ext upgrade microsoft.foundry`। आवश्यकताअनुसार छुट्टै स्थापना गरिएका evaluations अद्यावधिक गर्नुहोस् `azd ext upgrade azure.ai.evaluations`। core मा `azd upgrade` आदेश छैन। उत्पादन स्वचालनमा स्वतन्त्र रूपमा संस्करण निर्धारण गरिएका एक्स्टेन्सनहरू अभिलेख राखेर समीक्षा गर्नुहोस्; अपग्रेडले पुरानो कन्फिगरेसन स्वतः स्थानान्तरण गर्दैन।

### हालैका रिलिज परिवर्तन र सुधारहरू

| रिलिज | यस पाठ्यक्रमका लागि परिवर्तनहरू |
|---------|------------------------------|
| `microsoft.foundry` 1.0 GA (2026-11-05) | सात-एक्स्टेन्सन बन्डललाई पूर्वनिर्धारित बनाउनुहोस्, एजेन्टका/डिप्लोयमेन्ट सेटिङहरू `azure.yaml`मा राख्नुहोस्, Agent Inspector बाट स्थानीय परीक्षण गर्नुहोस् र टाढाको Foundry बिल्डका लागि कोड अपलोड गर्नुहोस्। Evaluations छुट्टै स्थापना गर्नुहोस् र CI रनरहरूमा आवश्यक एक्स्टेन्सनहरू पुनः स्थापना गर्नुहोस्। |
| `azd 1.37.0` | स्थिर deployment-preview API थप्छ र असम्बन्धित `azure.yaml` सेटिङहरू पुनर्लेखन गर्ने एक्स्टेन्सन सम्पादनहरू सच्याउँछ। |
| `azd 1.37.1` | एक्स्टेन्सनहरूमा Ctrl+C प्रसारण सुधार्छ र रद्द/टाइमआउटलाई सामान्य विफलताबाट अलग पहिचान गर्छ। |
| `azd 1.37.2` | प्रोभिजनिङ प्रमाणीकरण सुधार्छ: ध्यान दिनुपर्ने चेतावनीहरू पूर्वनिर्धारित रूपमा **होइन**, हुन्छन्; पुष्टि नगरी चलाइएका कार्यमा विफल हुन्छन्, र रद्द गर्दा प्रोभिजनिङपछिका hook हरू चल्दैनन्। साथै, alpha सुविधा सक्षम हुँदा Deployment Stacks deny सूचीमा समाधान नभएका environment मानहरू पनि सच्याउँछ। |
| Agents `beta.22` | मूल्याङ्कनलाई `azd ai eval`मा स्थानान्तरण गर्छ, optimization लाई GA v1 API मा बदल्छ, बहुवचन `toolboxes`आवश्यक बनाउँछ, र managed-harness, voice तथा लामो समय चल्ने प्रिभ्यू opt-in हरूलाई अलग गर्छ। environment-विशिष्ट मोडेल छनोट र toolbox प्रमाणीकरण पनि सच्याउँछ। |
| Agents `beta.23` | उपलब्ध गराउँछ `init --harness`; A2A 0.3 को उत्तर आउटपुट, अमान्य prompt-agent पथहरू/पूर्वाधार तहहरूमा रहेका मोड्युलहरू, सक्रियता-टाइमआउट निदान र कायम रहेका developer RBAC चेतावनीहरू सच्याउँछ। |
| Evaluations `beta.2` | camelCase मूल्याङ्कन कन्फिगरेसन आवश्यक बनाउँछ, स्थिर/सिमुलेट गरिएको संवाद सिर्जना र स्पष्ट स्थानीय-फाइल स्रोतहरू थप्छ, र डेटासेट पहिचान/संस्करण व्यवस्थापन, गुणस्तर-द्वार गणना र असफल रनका निदानहरू सच्याउँछ। |

एजेन्ट सक्रियता टाइमआउटले **हुँदैन** डिप्लोयमेन्ट असफल भएको प्रमाणित गर्दैन: पुनः प्रयास गर्नुअघि प्रयास गरिएको संस्करण र त्यसको अवस्था जाँच्नुहोस्। प्रोभिजनिङ सफल हुँदा पनि developer RBAC चेतावनीहरू रहन सक्छन्; त्यस developer का रूपमा चलाउनुअघि हराएको पहुँच समाधान गर्नुहोस्।

माथिका beta पङ्क्तिहरूले पहिलेका सुधार र स्थानान्तरणका सीमाहरू बताउँछन्; नयाँ परियोजनालाई ती संस्करणमै सीमित राख्नुपर्ने आवश्यकता होइन।

स्रोतहरू: [Foundry GA घोषणा](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/), [AZD रिलिजहरू](https://github.com/Azure/azure-dev/releases), [agents beta.23 रिलिज](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.23), [agents beta.22 स्थानान्तरण](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.22), र [evaluations beta.2 रिलिज](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-evaluations_1.0.0-beta.2).

**बन्डलमा रहेका `skills` र `connections` एक्स्टेन्सनहरू के हुन्?**

यी core बन्डलसँगै स्थापना हुन्छन्, तर फरक उद्देश्यका लागि प्रयोग गरिन्छन्:

- **`azure.ai.skills`** — एउटा **skill** ले एजेन्टहरूका लागि पुनःप्रयोगयोग्य व्यवहारसम्बन्धी दिशानिर्देशहरूको प्याकेज बनाउँछ। समीक्षा गरिएका निर्देशनहरू प्रतिलिपि गर्नुको सट्टा एजेन्टहरूबीच साझा गर्नुहोस्। skill ले आफैँ कुनै उपकरण कार्यान्वयन गर्दैन वा डेटामा पहुँच दिँदैन; उपकरण चलाउन toolbox र अनुप्रयोग कोड प्रयोग गर्नुहोस्।
- **`azure.ai.connections`** — एउटा **connection** तपाईंको Foundry परियोजनाबाट एजेन्टलाई आवश्यक पर्ने बाह्य स्रोतसम्मको व्यवस्थापित लिङ्क हो—डेटा स्रोत (जस्तै Azure AI Search), कुनै उपकरणको endpoint वा अर्को सेवा। Connection ले *कहाँ* र *कसरी* एजेन्टहरूले डेटामा पहुँच गर्छन् भन्ने कुरा एकै ठाउँमा व्यवस्थित गर्छ; यसले प्रमाणपत्र र endpoint लाई कोडभरि छरिनुको सट्टा एउटै नियन्त्रित स्थानमा राख्छ।

आफ्नो पहिलो एजेन्ट डिप्लोय गर्न बन्डलका सबै क्षमता कन्फिगर गर्न आवश्यक छैन। एजेन्टहरूले व्यवहारसम्बन्धी दिशानिर्देश साझा गर्दा skills प्रयोग गर्नुहोस्, र बाह्य स्रोत साझा गर्दा connections प्रयोग गर्नुहोस्।

### यसबाट एजेन्ट परियोजनाहरू सुरु गर्ने `azd ai agent init`

यो `azd ai agent init` आदेशले Microsoft Foundry एजेन्ट परियोजनाको आधार तयार गर्छ। Python 3.13+ र हालको uv सहित चलाउन मिल्ने कोड-डिप्लोयमेन्ट उदाहरणका लागि [GA hosted-agent मार्गदर्शिका](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)अनुसरण गर्नुहोस्। तलका आदेशहरूले यसको सट्टा **आफ्नै** हालको `azure.yaml` परियोजना टेम्प्लेट अपनाउने तरिका देखाउँछन्; नाम दिइएको स्थानीय टेम्प्लेट यो पाठ्यक्रममा उपलब्ध गराइएको छैन:

```bash
# Initialize a new agent project from a local project template
azd ai agent init --template ./templates/support-agent/azure.yaml

# Initialize and target a specific Foundry project
azd ai agent init --template ./templates/support-agent/azure.yaml --project-id <foundry-project-id>

# Adopt the template into a different directory
azd ai agent init --template ./templates/support-agent/azure.yaml --src ./agents/my-agent
```

**मुख्य फ्ल्यागहरू:**

| फ्ल्याग | विवरण |
|------|-------------|
| `-t, --template` | एउटा `azure.yaml` परियोजना कागजातको पथ वा समर्थित GitHub URI |
| `-p, --project-id` | तपाईंको azd environment का लागि पहिलेबाट रहेको Microsoft Foundry Project ID |
| `-s, --src` | निर्मित एजेन्टहरूको स्रोत निर्देशिका, वा परियोजना अपनाउँदा लक्ष्य निर्देशिका |
| `--deploy-mode code` | स्थानीय कन्टेनर बनाउनुको सट्टा टाढाको Foundry बिल्डका लागि स्रोत अपलोड गर्नुहोस् |
| `--model-deployment` | सुरुआतीकरणका बेला नाम दिइएको, पहिलेदेखि रहेको मोडेल डिप्लोयमेन्ट पुनःप्रयोग गर्नुहोस् |
| `--kind` | एउटा `hosted`, `prompt`वा प्रिभ्यू `prompt-voice` एजेन्ट |
| `--harness` | का लागि वैकल्पिक कार्यान्वयन harness `--kind prompt`; यसको प्रिभ्यू opt-in आवश्यक छ |
| `-e, --environment` | प्रयोग गर्नुपर्ने azd environment |

`--manifest`/`-m` पुरानो नाम हो `--template`/`-t`को; फ्ल्यागको नाम परिवर्तन गर्दा पुरानो manifest हालको परियोजना कागजातमा रूपान्तरित हुँदैन। `--host containerapp` हालको agent-init फ्ल्याग होइन। साधारण Container Apps अनुप्रयोगका लागि `azd init --template` प्रयोग गर्नुहोस्, जसको टेम्प्लेटमा `host: containerapp`.

ठ्याक्कै एउटा `azure.ai.project` सेवा भएको परियोजनामा `azd ai agent add support-agent --file ./agents/support-agent.yaml` प्रोभिजनिङ वा डिप्लोय नगरी प्रत्यक्ष एजेन्ट परिभाषा थप्छ वा अद्यावधिक गर्छ। रनटाइम आदेशहरूले पुराना अप्रत्यक्ष `agent.yaml`/AgentManifest र नेस्ट गरिएका service `config:` परिभाषा अस्वीकार गर्छन्; तिनलाई हालको `azure.ai.agent` सेवामा स्थानान्तरण गर्नुहोस्। init ले `cd` अर्को चरण `azd up`देखाएमा, अघि बढ्नुअघि चलाउनुहोस्: init ले तपाईंको shell को हालको डाइरेक्टरी परिवर्तन गर्दैन।

**उत्पादनसम्बन्धी सुझाव**: प्रयोग गर्नुहोस् `--project-id` पहिलेदेखि रहेको Foundry परियोजनासँग सीधै जडान गर्न, ताकि एजेन्ट कोड र क्लाउड स्रोतहरू सुरुदेखि नै जोडिएका रहून्।

#### वैकल्पिक प्रिभ्यू सुविधाहरू

Managed harness, voice र लामो समय चल्ने invocation पूर्वनिर्धारित रूपमा अलग-अलग बन्द हुन्छन्। तपाईंलाई चाहिएको सुविधाको स्विच मात्र सेट गर्नुहोस् **shell/CI प्रक्रिया वातावरण**, सँग होइन `azd env set`:

| सुविधा | प्रक्रिया वातावरण चर |
|---------|------------------------------|
| Managed harness (`init --kind prompt --harness ...`) | `AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` |
| Voice (`init --kind prompt-voice`) | `AZD_ALPHA_ENABLE_AGENTS_VOICE=true` |
| लामो समय चल्ने invocation | `AZD_ALPHA_ENABLE_AGENTS_LONG_RUNNING=true` |

उदाहरणका लागि, सम्बन्धित आदेश चलाउनुअघि Bash मा `export AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` वा PowerShell मा `$env:AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS = "true"` प्रयोग गर्नुहोस्। एउटा स्विचले अरू स्विचहरू सक्षम गर्दैन। सबै प्रिभ्यू स्विच र सीमाहरूका लागि हेर्नुहोस् [रिलिज गरिएको agents README](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/README.md) ।

### एजेन्टको जीवनचक्र व्यवस्थापन

बन्डलको `azure.ai.agents` एक्स्टेन्सनले स्थानीय परीक्षण र डिप्लोय गरिएका एजेन्टको सञ्चालनलाई समर्थन गर्छ। गुणस्तर मापन गर्न `azure.ai.evaluations` छुट्टै स्थापना गर्नुहोस्:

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

**जीवनचक्र एक झलकमा:**

| चरण | आदेश | उत्पादन प्रयोग |
|-------|---------|----------------|
| स्थानीय परीक्षण | `azd ai agent run`, त्यसपछि `azd ai agent invoke --local "Test prompt"` | डिप्लोयमेन्टअघि अनुरोध र जवाफ जाँच्नुहोस्; Azure मोडेल कल गर्दा शुल्क लाग्छ |
| डिप्लोय | `azd deploy` | कोड मोडमा, अपलोड गरिएको स्रोतलाई Foundry मा टाढाबाट बिल्ड गर्नुहोस् |
| परीक्षण | `azd ai agent invoke` | रिलिजअघि जवाफ प्रमाणीकरण गर्नुहोस् र विलम्बता मापन गर्नुहोस् |
| निदान | `azd ai agent doctor`, `azd ai agent monitor --follow` | सेटअप/अनुमतिहरू जाँच्नुहोस् र एजेन्ट लग स्ट्रिम गर्नुहोस् |
| निरीक्षण | `azd ai agent endpoint show` | endpoint प्रमाणीकरण/कन्फिगरेसन समीक्षा गर्नुहोस्; समस्या ल्याउने परिवर्तनहरू चाँडै पत्ता लगाउनुहोस् |
| मापन | `azd ai eval init`, `generate`, `run start` | दोहोर्याउन मिल्ने मूल्याङ्कन परिभाषित, डिप्लोय र कार्यान्वयन गर्नुहोस् |
| सुधार | `azd ai agent optimize --eval <evaluation-name> --optimize-model <optimizer-deployment>` | एजेन्ट अनुकूलन गर्न मिल्दो मूल्याङ्कन पुनःप्रयोग गर्नुहोस् |
| पुनःप्राप्ति | `azd ai agent code download` | लेखापरीक्षणका लागि ठ्याक्कै डिप्लोय गरिएको स्रोत प्राप्त गर्नुहोस्/रोलब्याक |
| हटाउनु | `azd ai agent delete --force` | एजेन्ट र यसका संस्करणहरू सफासँग हटाउनुहोस् |

> चलाउनुहोस् `azd ai agent --help` आफ्नो स्थापित संस्करणका आदेशहरू जाँच्न। बन्डल GA हो; स्वतन्त्र रूपमा नियन्त्रित प्रिभ्यू सुविधाहरू अझै पनि opt-in हुन्। सफाइ गर्नुअघि एजेन्ट हटाउने र परियोजना हटाउने काम छुट्याउनुहोस्: `azd down` नयाँ सिर्जना गरिएको परियोजनाको resource group मेटाउँछ, तर पुनःप्रयोग गरिएको परियोजनाका स्रोतहरू जस्ताको तस्तै राख्छ। पालना गर्नुहोस् [सफाइसम्बन्धी मार्गदर्शन](../chapter-02-ai-development/microsoft-foundry-integration.md#7-clean-up-deliberately).

`endpoint show` hosted, prompt र voice एजेन्टहरूलाई समर्थन गर्छ, तर endpoint अद्यावधिक hosted एजेन्टमा मात्र उपलब्ध छ; workflow एजेन्टहरू समर्थित छैनन्। कोड डाउनलोड र माथिको hosted-agent हटाउने उदाहरण सबै प्रकारका एजेन्टका लागि सामान्य कार्य होइनन्।

#### मूल्याङ्कन स्थानान्तरण र गुणस्तर जाँच

agents **1.0.0-beta.22 (2026-10-23)**, पुराना `azd ai agent eval` आदेशहरूले पहिलेको मूल्याङ्कन कार्यप्रवाहको सट्टा स्थानान्तरण मार्गदर्शन दिन्छन्। पुराना `eval generate --dataset ...` उदाहरणहरू प्रतिलिपि नगर्नुहोस्: मूल्याङ्कन अब यसअन्तर्गत छ **`azd ai eval`**.

प्रारम्भ गरिएको एजेन्ट परियोजनामा, `azd auth login`चयन गरिएको वातावरण/Foundry परियोजना हो भनी पुष्टि गर्नुहोस्, र `azure.ai.evaluations`स्थापना गर्नुहोस्। मोडेलमा आधारित स्कोरिङका लागि जज मोडेल डिप्लोयमेन्ट आवश्यक हुन्छ; जेनेरेसन र कुराकानी सिमुलेसनका लागि आफ्नै मोडेल छनोट गर्नुपर्ने र थप शुल्क लाग्न सक्ने हुन्छ।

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

GA घोषणाको उदाहरणका लागि, चयन गर्नुहोस् **डेटासेट र मूल्याङ्कनकर्ता** र **टर्न** जेनेरेसनका बेला; त्यसपछि प्रारम्भ गर्दा ती समीक्षागरेका सम्पत्तिहरू र जज मोडेल चयन गर्नुहोस्। उत्पन्न सम्पत्तिहरू पहिल्यै दर्ता भएका छन् भनी नमान्नुहोस्; छापिएका आगामी चरणहरू पालना गर्नुहोस्। नयाँ डेटा उत्पन्न नगरीकन, तपाईं पहिले नै समीक्षा गरिएको डेटासेट/रूब्रिक प्रयोग गरेर पनि प्रारम्भ गर्न सक्नुहुन्छ। मूल्याङ्कनको कन्फिगरेसन सामान्यतया यहाँ हुन्छ `evals/azure.eval.yaml`, जसलाई `azure.ai.eval` मा रहेको सेवाले सन्दर्भ गर्छ `azure.yaml`. कुञ्जीहरू **camelCase** (`evaluationLevel`, `maxSamples`, `initializationParameters`, `dataMapping`)मा हुन्छन्; पुराना snake_case कन्फिगरेसन कुञ्जीहरू अस्वीकार गरिन्छन्। सन्दर्भ गरिएको कन्फिगरेसनभित्रका पथहरू रिपोजिटरीको मूल डाइरेक्टरीको सापेक्ष नभई उक्त फाइलको सापेक्ष हुन्छन्।

कुराकानी मूल्याङ्कनका लागि, चयन गर्नुहोस् **स्थिर** एजेन्ट नचलाइकन पूरा भएका ट्रान्सक्रिप्टहरूको स्कोर गर्न, वा **सिमुलेसन** परिदृश्य बीउबाट कुराकानीहरू उत्पन्न गर्न। सिमुलेसनका लागि एजेन्ट लक्ष्य, सिमुलेटर मोडेल र छुट्टै जज-मोडेल छनोट आवश्यक हुन्छ। स्वचालित रूपमा नचलाइने कमान्डहरूका लागि, `azd ai eval init --help` र `azd ai eval generate --help`ले सूचीबद्ध गरेका इनपुटहरू दिनुहोस्; जेनेरेसन मोडेल नै जज वा सिमुलेटर पनि हो भनी नमान्नुहोस्।

CI का लागि, स्पष्ट गुणस्तर नीति कन्फिगर गर्न `azd ai eval run start --help` (`--fail-on`) प्रयोग गर्नुहोस् र होस्टबाट आएको गैर-शून्य एक्जिटलाई असफलता मान्नुहोस्। रन पूरा हुँदैमा गुणस्तर पास भएको हुँदैन। असफल/त्रुटि भएका पङ्क्ति र निदान विवरणहरू समीक्षा गर्नुहोस्; नतिजाको गणना हराउनु वा नमिल्नु सफलताको प्रमाण होइन। दर्ता गरिएका डेटासेटले सेवाको पहिचान/र संस्करण कायम राख्छन्; `--max-samples` ले दर्ता गरिएको डेटासेटबाट उपसमूह छान्न सक्दैन। जानाजानी सानो डेटासेट प्रकाशित गर्नुहोस्, वा समर्थित स्थानीय-फाइल स्रोत प्रयोग गर्नुहोस्।

```bash
# Example CI policy: at least 90% of all test cases must pass
azd ai eval run start --eval quality --wait --no-prompt --fail-on "pass-rate=0.9"
```

पास-दर गेटले कुल परीक्षण केसहरूमध्ये पास भएका केसहरूको अनुपात प्रयोग गर्छ; असफल, त्रुटि भएका, छोडिएका र अन्यथा पास नभएका पङ्क्तिहरूले यो अनुपात घटाउँछन्। फैसला उपलब्ध हुनुअघि नै फर्कने `--no-wait`सँग गेट नजोड्नुहोस्।

#### अप्टिमाइजेसन कन्फिगरेसन माइग्रेसन

अप्टिमाइजेसनले अब GA v1 API प्रयोग गर्छ। नयाँ कार्यप्रवाहमा उपयुक्त **टर्न-स्तरीय, डेटासेटमा आधारित** मूल्याङ्कन पुनः प्रयोग गर्न:

```bash
# Replace placeholders with the evaluation name and optimizer model deployment
azd ai agent optimize --eval-config ./evals/azure.eval.yaml --eval <evaluation-name> --optimize-model <optimizer-deployment>
```

`--eval` मूल्याङ्कन चयन गर्छ; `--eval-config` यसको कन्फिगरेसन फाइल चयन गर्छ (फाइल-आधारित परिभाषासहित). `--config` बरु यसले **स्वतन्त्र अप्टिमाइजेसन API अनुरोध** YAML वा JSON मा लिन्छ। पुरानो एजेन्ट `eval.yaml` वा नयाँ `azure.eval.yaml` लाई `--config`मा नदिनुहोस्, र `--config` लाई `--eval`/`--eval-config`सँग नजोड्नुहोस्। कुराकानी, ट्रेस-आधारित वा सिमुलेसन मूल्याङ्कनहरू डेटासेटमा आधारित अप्टिमाइजेसनको सर्टकटसँग साट्न मिल्दैनन्; ती परिदृश्यका लागि समर्थित अप्टिमाइजेसन अनुरोध ढाँचा प्रयोग गर्नुहोस्। लागू वा डिप्लोय गर्नुअघि उम्मेदवारहरू समीक्षा गर्नुहोस्।

हेर्नुहोस् [समीक्षा गरिएको संस्करणका लागि मूल्याङ्कन सन्दर्भ](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-evaluations_1.0.0-beta.2/cli/azd/extensions/azure.ai.evaluations/README.md) र [समीक्षा गरिएको संस्करणका लागि अप्टिमाइजेसन कमान्ड स्रोत](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/internal/cmd/optimize.go) ठ्याक्कै विकल्पहरूका लागि।

#### केवल-पढ्न मिल्ने होस्टेड-एजेन्ट डिप्लोयमेन्ट पूर्वावलोकन

एकीकृत `azure.ai.agent` सेवा भएको विद्यमान Foundry-बद्ध वातावरणका लागि, डिप्लोय गर्नुअघि समर्थित कन्फिगरेसन तुलना गर्नुहोस्: `kind: hosted`को

```bash
azd deploy <service-name> --preview --no-prompt
```

यो पूर्वावलोकनले एजेन्ट डिप्लोय गर्दैन। यो पूर्ण पूर्वाधार/सुरक्षा तुलना पनि होइन: प्रॉम्प्ट/भ्वाइस/वर्कफ्लो एजेन्टहरू, पुराना कन्फिगरेसन लेआउटहरू र केही होस्टेड सेटिङहरू यसको दायराभन्दा बाहिर छन्। `unknown` नतिजा `azd ai agent deploy` वा एजेन्ट `--dry-run` कमान्ड छैन; मुख्य डिप्लोयमेन्ट कार्यप्रवाह प्रयोग गर्नुहोस्।

### मोडेल कन्टेक्स्ट प्रोटोकल (MCP) सहित `azd mcp`

AZD मा MCP सर्भरका लागि अन्तर्निर्मित समर्थन छ (अल्फा)ले AI एजेन्ट र उपकरणहरूलाई मानकीकृत प्रोटोकलमार्फत तपाईंका Azure स्रोतहरूसँग अन्तर्क्रिया गर्न सक्षम बनाउँछ:

```bash
# Start the MCP server for your project
azd mcp start

# Review current Copilot consent rules for tool execution
azd copilot consent list
```

MCP सर्भरले तपाईंको azd परियोजनाको सन्दर्भ—वातावरण, सेवाहरू र Azure स्रोतहरू—AI-सञ्चालित विकास उपकरणहरूलाई उपलब्ध गराउँछ। यसले निम्न कुराहरू सम्भव बनाउँछ:

- **AI-सहायित डिप्लोयमेन्ट**: कोडिङ एजेन्टहरूलाई तपाईंको परियोजनाको अवस्था सोध्न र डिप्लोयमेन्ट सुरु गर्न दिनुहोस्
- **स्रोत खोज**: AI उपकरणहरूले तपाईंको परियोजनाले प्रयोग गर्ने Azure स्रोतहरू पत्ता लगाउन सक्छन्
- **वातावरण व्यवस्थापन**: एजेन्टहरूले dev,/staging/र production वातावरणहरूबीच स्विच गर्न सक्छन्

### यससँग पूर्वाधार जेनेरेसन `azd infra generate`

उत्पादन-स्तरीय AI कार्यभारका लागि स्वचालित प्रावधानमा निर्भर हुनुको सट्टा Infrastructure as Code उत्पन्न गरी अनुकूलित गर्न सक्नुहुन्छ:

```bash
# Generate supported infrastructure for this project type
azd infra generate
```

समर्थन परियोजना/होस्ट र स्थापित प्रदायकहरूमा निर्भर हुन्छ; यो मनपरी Azure स्रोतहरूको सामान्य रिभर्स-इन्जिनियरिङ कमान्ड होइन, न त Bicep र Terraform दुवै उत्पन्न हुने प्रत्याभूति हो। `azd infra generate --help` चलाउनुहोस् र उत्पन्न ढाँचा जाँच्नुहोस्। समर्थन भएको अवस्थामा, IaC लाई डिस्कमा लेख्दा तपाईंले:
- डिप्लोय गर्नुअघि पूर्वाधार समीक्षा र अडिट गर्न सक्नुहुन्छ
- अनुकूलित सुरक्षा नीतिहरू थप्न सक्नुहुन्छ (नेटवर्क नियम, निजी एन्डपोइन्टहरू)
- विद्यमान IaC समीक्षा प्रक्रियासँग एकीकृत गर्न सक्नुहुन्छ
- पूर्वाधारका परिवर्तनहरूलाई एप्लिकेसन कोडबाट अलग संस्करण नियन्त्रणमा राख्न सक्नुहुन्छ

### उत्पादन जीवनचक्र हुकहरू

AZD हुकहरूले डिप्लोयमेन्ट जीवनचक्रका प्रत्येक चरणमा तपाईंको अनुकूल तर्क चलाउन दिन्छन्—उत्पादन AI कार्यप्रवाहका लागि यो अत्यन्त महत्त्वपूर्ण छ:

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

**AI कार्यभारका लागि उत्पादन वातावरणमा सिफारिस गरिएका हुकहरू:**

| हुक | प्रयोगको उदाहरण |
|------|----------|
| `preprovision` | AI मोडेल क्षमताका लागि सदस्यता कोटा प्रमाणित गर्नुहोस् |
| `postprovision` | निजी कनेक्टिभिटी र आवश्यक स्रोत आउटपुटहरू प्रमाणित गर्नुहोस् |
| `predeploy` | AI सुरक्षा परीक्षण चलाउनुहोस्, प्रॉम्प्ट टेम्प्लेटहरू प्रमाणित गर्नुहोस् |
| `postdeploy` | एजेन्टका प्रतिक्रियाहरू स्मोक टेस्ट गर्नुहोस्, मोडेल कनेक्टिभिटी प्रमाणित गर्नुहोस् |

### CI/CD पाइपलाइन कन्फिगरेसन

पहिले परियोजनालाई स्थानीय रूपमा प्रमाणित गर्नुहोस् र सफल `azd up`पूरा गर्नुहोस्। त्यसपछि `azd pipeline config` प्रयोग गरी सुरक्षित Azure प्रमाणीकरणसहित GitHub Actions वा Azure Pipelines सँग जडान गर्नुहोस्:

```bash
# Configure CI/CD pipeline (interactive)
azd pipeline config

# Configure with a specific provider
azd pipeline config --provider github
```

यो कमान्डले:
- पाइपलाइन पहिचान सिर्जना वा कन्फिगर गर्छ; सिर्जित भूमिका दायरा समीक्षा गर्नुहोस्/अनुमतिहरू न्यूनतम-अधिकार सिद्धान्तअनुसार छन् भनी नमान्नुहोस्
- फेडरेटेड प्रमाणपत्रहरू कन्फिगर गर्छ (भण्डारण गरिएका गोप्य मानहरू आवश्यक पर्दैनन्)
- तपाईंको पाइपलाइन परिभाषा फाइल सिर्जना वा अद्यावधिक गर्छ
- तपाईंको CI/CD प्रणालीमा आवश्यक वातावरण चरहरू सेट गर्छ

#### चरण-दर-चरण: तपाईंको पहिलो GitHub Actions पाइपलाइन

काम गरिरहेको azd परियोजनादेखि हरेक push मा स्वचालित डिप्लोयमेन्टसम्मको पूरा चरणविवरण यहाँ छ।

**१. तपाईंको परियोजना GitHub मा छ भनी सुनिश्चित गर्नुहोस्**

```bash
git init
git add .
git commit -m "Initial azd project"
gh repo create my-ai-app --private --source=. --push
```

**२. पाइपलाइन कन्फिगरेसन चलाउनुहोस्**

```bash
azd pipeline config --provider github
```

azd ले अन्तरक्रियात्मक रूपमा:
- लक्ष्य Azure सदस्यता र वातावरण कुन हो भनेर सोध्नेछ
- एउटा Entra **एप दर्ता + सेवा प्रिन्सिपल** पाइपलाइनका लागि
- कन्फिगर गर्नेछ **फेडरेटेड प्रमाणपत्रहरू (OIDC)**—ताकि GitHub ले छोटो अवधिका टोकन प्रयोग गरेर Azure मा प्रमाणीकरण गरोस् र **कुनै गोप्य मान भण्डारण नहोस्**
- आवश्यक **चरहरू** तपाईंको GitHub रिपोमा पठाउनेछ (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`, `AZURE_ENV_NAME`, `AZURE_LOCATION`)

**३. उत्पन्न कार्यप्रवाह बुझ्नुहोस्**

समर्थित टेम्प्लेटका लागि, कन्फिगर गर्नुहोस्/समीक्षा गर्नुहोस् `.github/workflows/azure-dev.yml`. निम्न Foundry उदाहरणले checkout, OIDC साइन-इन र लक्ष्य वातावरणका सेटिङहरू कायम राख्दै GA बन्डल र मूल्याङ्कनहरू रनरमा स्थापना गर्छ। आफ्नो एपको टूलचेन र पूर्वाधार-प्रदायकसम्बन्धी आवश्यकताहरू थप्नुहोस्; Terraform का लागि, उत्पन्न गरिएको setup, remote-state र प्रमाणीकरण चरणहरू कायम राख्नुहोस्। समीक्षा गरिएको AZD संस्करण 1.37.0 वा सोभन्दा माथिको छान्नुहोस् र पिन गर्नुहोस्; यो अंशले घोषणामा उल्लेख गरिएको न्यूनतम संस्करण प्रयोग गर्छ।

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

मूल्याङ्कन चरणका लागि कमिट गरिएको `evals/azure.eval.yaml`र `azure.yaml`मा यसको सेवा सन्दर्भ, समीक्षा गरिएका गैर-गोप्य परीक्षण सम्पत्तिहरू, साथै सन्दर्भित डेटासेट, मूल्याङ्कनकर्ता र मोडेल डिप्लोयमेन्टहरूमा पाइपलाइनको पहुँच आवश्यक हुन्छ। `quality` यो चरण सक्षम गर्नुअघि मूल्याङ्कन कन्फिगर गर्नुहोस्; तपाईंको परियोजनाले मूल्याङ्कन प्रयोग गर्दैन भने यो चरण र मूल्याङ्कन स्थापना दुवै हटाउनुहोस्। रन पूरा हुँदैमा गुणस्तरको मापदण्ड पूरा हुँदैन: यो उदाहरणमा सबै केसको कम्तीमा ९०% पास हुनुपर्छ।

हरेक चरणका लागि छुट्टै AZD वातावरण र उपयुक्त स्वीकृतिहरू प्रयोग गर्नुहोस्। समवर्ती समूहले यो कार्यप्रवाहलाई मात्र क्रमबद्ध गर्छ; एउटै एजेन्ट अद्यावधिक गर्ने अन्य उपकरण वा रिपोजिटरीहरूलाई होइन। पाइपलाइन पहिचानलाई आवश्यक स्रोत र Foundry अनुमतिहरू दिनुहोस्, र आवश्यक रनटाइम प्रमाणहरू कमिट गरिएको कन्फिगरेसनमा नभई गोप्य मानहरूमा राख्नुहोस्। हेर्नुहोस् [Foundry CI को पूर्ण/CD मार्गदर्शिका](https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli) प्रदायक-विशिष्ट आवश्यकताहरूका लागि।

**४. यसले काम गर्छ भनी जाँच्नुहोस्**

```bash
# Push a change to trigger the pipeline
git commit -am "Trigger pipeline" --allow-empty
git push
```

तपाईंको GitHub रिपोको **Actions** ट्याब खोल्नुहोस् र कार्यप्रवाह चलिरहेको हेर्नुहोस् `azd provision` र `azd deploy` स्वचालित रूपमा।

> **फेडरेटेड प्रमाणपत्रहरू किन महत्त्वपूर्ण छन्:** पुराना पाइपलाइनहरूले GitHub मा क्लाइन्ट गोप्य मान भण्डारण गर्थे। OIDC फेडरेटेड प्रमाणपत्रले त्यो गोप्य मान पूर्ण रूपमा हटाउँछ—GitHub ले रनटाइममा छोटो अवधिको टोकन माग्छ, जुन बढी सुरक्षित हुनुका साथै घुमाइरहनु वा चुहिन सक्ने कुरा पनि हुँदैन। यो पूर्वनिर्धारित रूपमा `azd pipeline config` ले सेटअप गर्छ।

> **गोप्य मान बनाम चरहरू:** संवेदनशील नभएका पहिचानहरू (`AZURE_CLIENT_ID`आदि) रिपोका **चरहरूमा राख्नुहोस्**. तपाईंको एपलाई निर्माणको समयमा साँच्चै गोप्य मान चाहिन्छ भने, त्यसलाई GitHub **गोप्य मान** का रूपमा थपेर `${{ secrets.NAME }}`मार्फत सन्दर्भ गर्नुहोस्—तर रनटाइममा Key Vault + managed identity प्रयोग गर्नु राम्रो हुन्छ (हेर्नुहोस् [अध्याय ३](../chapter-03-configuration/authsecurity.md)).

**पाइपलाइन कन्फिगरेसनसहितको उत्पादन कार्यप्रवाह:**

```bash
# 1. Set up production environment
azd env new production
azd env set AZURE_OPENAI_CAPACITY 100

# 2. Configure the pipeline
azd pipeline config --provider github

# 3. Review the generated trigger, provisioning/deployment steps, and approvals
```

#### चरण-दर-चरण: Azure DevOps Pipelines

GitHub Actions भन्दा Azure DevOps रुचाउनुहुन्छ? azd ले यसलाई स्वाभाविक रूपमा समर्थन गर्छ `azdo` प्रदायक। प्रक्रिया लगभग उस्तै छ—azd ले पाइपलाइन फाइल उत्पन्न गर्छ, सेवा जडान सिर्जना गर्छ र प्रमाणीकरण जोड्छ।

**१. तपाईंसँग Azure DevOps परियोजना छ भनी सुनिश्चित गर्नुहोस्**

तपाईंलाई यहाँ एउटा संस्था र परियोजना चाहिन्छ `https://dev.azure.com/<your-org>`. Personal Access Token सिर्जना गर्नुहोस् (PAT) सहित **Build (Read & execute)**, **Code (Read & write)**, र **Service Connections (Read, query & manage)** दायराहरू—azd ले तपाईंलाई यसको लागि सोध्नेछ।

**२. पाइपलाइन कन्फिगर गर्नुहोस्**

```bash
azd pipeline config --provider azdo
```

azd ले:
- तपाईंको Azure DevOps संस्था र परियोजना सोध्नेछ
- सिर्जना गर्नेछ (वा पुनः प्रयोग गर्नेछ) एउटा **सेवा जडान** सेवा प्रिन्सिपल प्रयोग गरेर Azure मा
- कन्फिगर गर्नेछ **वर्कलोड आइडेन्टिटी फेडरेसन (OIDC)** ताकि क्लाइन्टको कुनै गोप्य मान भण्डारण नहोस्
- पाइपलाइन परिभाषा कन्फिगर गर्नेछ (सामान्यतया `.azdo/pipelines/azure-dev.yml`) परियोजनाको पाइपलाइन टेम्प्लेटबाट

**३. उत्पन्न पाइपलाइन समीक्षा गर्नुहोस्**

परियोजनाले उत्पन्न गरेको पाइपलाइन प्रयोग गर्नुहोस्, जसमा यसका **Azure सेवा जडान र AZD प्रमाणीकरण चरणहरू समावेश छन्**. आधिकारिक [Azure Pipelines सेटअप मार्गदर्शिकाले](https://learn.microsoft.com/azure/developer/azure-developer-cli/pipeline-azure-pipelines) तलको इन्स्टलर अंश देखाउँछ; यो **स्थापना मात्र हो**, प्रमाणीकरण गरिएको, चलाउन मिल्ने डिप्लोयमेन्ट कार्यप्रवाह होइन:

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

तपाईंको संस्थामा उक्त टास्क उपलब्ध छैन भने AZD Azure DevOps एक्सटेन्सन स्थापना गर्नुहोस्। Foundry कामका लागि, AZD 1.37.0+ छ भनी जाँच्नुहोस् र रनरमा `microsoft.foundry` स्थापना गर्नुहोस्; मूल्याङ्कन आवश्यक हुँदा `azure.ai.evaluations` पनि स्थापना गर्नुहोस्। प्रमाणीकरणबिनाका साधारण `azd provision`/`azd deploy` शेल चरणहरू नक्कल नगर्नुहोस्: सेवा जडान कन्फिगर हुँदैमा हरेक प्रक्रियाले AZD मा स्वतः लग इन गर्दैन। उत्पन्न टेम्प्लेटको OIDC लगइन र अधिकृत टास्क सन्दर्भ पालना गर्नुहोस्, र चयन गरिएको वातावरण/सदस्यता/स्थान उपलब्ध गराउनुहोस्।

**४. चरहरू कहाँबाट आउँछन्**

azd ले वातावरणका मानहरू (`AZURE_ENV_NAME`, `AZURE_LOCATION`, `AZURE_SUBSCRIPTION_ID`) का रूपमा **Azure DevOps मा एउटा चर समूह** मा भण्डारण गर्छ, ताकि पाइपलाइनले ती पढ्न सकोस्। तपाईंले तिनीहरू हेर्न र सम्पादन गर्न सक्नुहुन्छ **Pipelines → Library**.

> **GitHub जस्तै OIDC को फाइदा:** यो `azdo` प्रदायकले पनि पूर्वनिर्धारित रूपमा वर्कलोड आइडेन्टिटी फेडरेसन कन्फिगर गर्छ, त्यसैले सेवा जडानमा क्लाइन्टको गोप्य मान भण्डारण हुँदैन—Azure DevOps ले रनटाइममा छोटो अवधिको टोकन साट्छ। `--auth-type client-credentials` तपाईंको संस्थाले अहिलेसम्म OIDC प्रयोग गर्न नसक्ने अवस्थामा मात्र दिनुहोस्।

**५. चलाउनुहोस्**

```bash
git commit -am "Add Azure DevOps pipeline" --allow-empty
git push
```

खोल्नुहोस् **Pipelines** Azure DevOps मा गएर हेर्नुहोस् `azd provision` र `azd deploy` चलाउनुहोस्।

### यससँग कम्पोनेन्टहरू थप्दै `azd add`

विद्यमान परियोजनामा क्रमशः Azure सेवाहरू थप्नुहोस्:

```bash
# Add a new service component interactively
azd add
```

उत्पादन AI एप्लिकेसन विस्तार गर्न यो विशेष रूपमा उपयोगी छ—उदाहरणका लागि, विद्यमान डिप्लोयमेन्टमा भेक्टर खोज सेवा, नयाँ एजेन्ट एन्डपोइन्ट वा निगरानी कम्पोनेन्ट थप्न।

## थप स्रोतहरू

- **Azure Well-Architected Framework**: [AI कार्यभारसम्बन्धी मार्गदर्शन](https://learn.microsoft.com/azure/well-architected/ai/)
- **Microsoft Foundry Documentation**: [आधिकारिक कागजातहरू](https://learn.microsoft.com/azure/ai-studio/)
- **Community Templates**: [Azure Samples](https://github.com/Azure-Samples)
- **Discord Community**: [#Azure च्यानल](https://discord.gg/microsoft-azure)
- **Azure का लागि Agent Skills**: [microsoft/skills.sh मा github-copilot-for-azure](https://skills.sh/microsoft/github-copilot-for-azure) - Azure AI, Foundry, डिप्लोयमेन्ट, लागत अनुकूलन र निदानका लागि पुनः प्रयोग गर्न मिल्ने एजेन्ट सीपहरू। आफ्नो सम्पादकमा स्थापना गर्नुहोस्:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

**अध्याय नेभिगेसन:**
- **📚 पाठ्यक्रमको गृहपृष्ठ**: [AZD For Beginners](../../README.md)
- **📖 हालको अध्याय**: अध्याय ८ - उत्पादन र इन्टरप्राइज ढाँचाहरू
- **⬅️ अघिल्लो अध्याय**: [अध्याय ७: समस्या समाधान](../chapter-07-troubleshooting/debugging.md)
- **⬅️ यससँग सम्बन्धित**: [AI Workshop Lab](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 पाठ्यक्रम पूरा भयो**: [AZD For Beginners](../../README.md)

**सम्झनुहोस्**: उत्पादनमा प्रयोग हुने AI कार्यभारहरूका लागि सावधानीपूर्वक योजना, अनुगमन र निरन्तर अनुकूलन आवश्यक हुन्छ। यी ढाँचाबाट सुरु गर्नुहोस् र तिनलाई आफ्ना विशिष्ट आवश्यकताअनुसार अनुकूल बनाउनुहोस्।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->