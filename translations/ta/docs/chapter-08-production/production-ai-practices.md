# AZD உடன் உற்பத்திச் சூழல் AI பணிச்சுமைகளுக்கான சிறந்த நடைமுறைகள்

**அத்தியாய வழிசெலுத்தல்:**
- **📚 பாடநெறி முகப்பு**: [தொடக்கநிலையாளர்களுக்கான AZD](../../README.md)
- **📖 தற்போதைய அத்தியாயம்**: அத்தியாயம் 8 - உற்பத்திச் சூழல் மற்றும் நிறுவன வடிவங்கள்
- **⬅முந்தைய அத்தியாயம்**: [அத்தியாயம் 7: சரிசெய்தல்](../chapter-07-troubleshooting/debugging.md)
- **⬅இதனுடன் தொடர்புடையது**: [AI Workshop Lab](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 பாடநெறி நிறைவு**: [தொடக்கநிலையாளர்களுக்கான AZD](../../README.md)

## மேலோட்டம்

Azure Developer CLI-ஐப் பயன்படுத்தி உற்பத்திச் சூழலுக்கான AI வடிவமைப்பு முறைகளை இந்த வழிகாட்டி விளக்குகிறது (AZD). இது வடிவமைப்புக்கான குறிப்பு; பயன்படுத்தத் தயாரான பயன்பாடோ, உற்பத்திச் சூழலுக்கான சான்றிதழோ அல்ல.

**எடுத்துக்காட்டு வரம்புகள்:** முழுமையானது என்று வெளிப்படையாகக் குறிப்பிடப்படாவிட்டால், Bicep துணுக்குகள் ஒரு கொண்டிருக்கும் வார்ப்புருவிலிருந்து அளவுருக்களையும் குறிப்பிடப்பட்ட வளங்களையும் முன்கொள்கின்றன. அவை ஹோஸ்ட் படங்கள்/திட்டங்கள், அடையாளங்கள், பங்கு ஒதுக்கீடுகள், DNS, வெளியீடுகள் மற்றும் பிற தேவையான ஒருங்கிணைப்புகளைத் தவிர்க்கின்றன. YAML சேவைப் பாதைகளும் ஹூக்/சோதனை ஸ்கிரிப்டுகளும் உருவாக்க வேண்டிய எடுத்துக்காட்டு கோப்புகள் **உங்கள் சொந்த பயன்பாட்டில்**; இந்தப் பாடநெறியால் வழங்கப்படுபவை அல்ல. செயல்படும் AZD மாதிரியை அடிப்படையாகக் கொண்டு, முழுமையான உள்கட்டமைப்பைத் தொகுத்து, உற்பத்திக்கு முன் தனிமைப்படுத்தப்பட்ட சூழலில் சோதிக்கவும்.

## தீர்க்கப்படும் முக்கியச் சவால்கள்

பல சேவைகள் கொண்ட வரிசைப்படுத்தல்கள், அடையாளம் மற்றும் ரகசிய மேலாண்மை, அளவிடுதல், செலவுக் கட்டுப்பாடுகள், கண்காணிப்பு ஆகியவை பொதுவான உற்பத்திச் சூழல் கவலைகளாகும். இங்கு அவை எவ்வளவு பரவலாக உள்ளன என்பது குறித்து அளவிடப்பட்ட கூற்று எதுவும் இல்லை.

## உற்பத்திச் சூழலுக்கான கட்டமைப்பு வடிவங்கள்

### வடிவம் 1: மைக்ரோசேவைகள் AI கட்டமைப்பு

**எப்போது பயன்படுத்தலாம்**: பல திறன்களைக் கொண்ட சிக்கலான AI பயன்பாடுகளுக்கு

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

**AZD செயலாக்கம்**:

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

### வடிவம் 2: நிகழ்வு-உந்துதல் AI செயலாக்கம்

**எப்போது பயன்படுத்தலாம்**: தொகுதி செயலாக்கம், ஆவணப் பகுப்பாய்வு, ஒத்திசைவற்ற பணிப்பாய்வுகளுக்கு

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

இது namespace துணுக்குகளை மட்டுமே உருவாக்குகிறது; hubs, queues, subscriptions அல்லது Function triggers-ஐ உருவாக்காது. இயங்கக்கூடிய Function-க்கும் ஹோஸ்டிங் திட்டம், runtime/சேமிப்பக அமைப்பு, இணைக்கப்பட்ட அடையாளம், RBAC மற்றும் பிணைய அணுகல் தேவை. Key Vault குறிப்பு, ரகசியத்தைப் படிக்க அனுமதி கோருகிறது; endpoint URL தானாகவே நற்சான்றிதழ் அல்ல.

## AI முகவர்களின் ஆரோக்கியத்தைப் புரிந்துகொள்வது

பாரம்பரிய வலைப் பயன்பாடு செயலிழக்கும்போது, அறிகுறிகள் நன்கு தெரிந்தவையே: பக்கம் ஏற்றப்படாது, API பிழையைத் தரும் அல்லது வரிசைப்படுத்தல் தோல்வியடையும். AI-இயங்கும் பயன்பாடுகளும் இவ்வாறெல்லாம் செயலிழக்கலாம்; ஆனால் வெளிப்படையான பிழைச் செய்திகளை உருவாக்காத நுட்பமான வழிகளிலும் தவறாகச் செயல்படலாம்.

செயல்பாடுகள் சரியாகத் தெரியாதபோது எங்கு பார்க்க வேண்டும் என்பதை அறிய, AI பணிச்சுமைகளைக் கண்காணிப்பதற்கான மனப்பாங்கை உருவாக்க இந்தப் பகுதி உதவுகிறது.

### பாரம்பரிய பயன்பாடுகளிலிருந்து முகவர் ஆரோக்கியம் எவ்வாறு வேறுபடுகிறது

பாரம்பரிய பயன்பாடுகளிலும் நுட்பமான சரித்தன்மைத் தோல்விகள் ஏற்படலாம். வழக்கமான கிடைப்புத்தன்மை மற்றும் சரித்தன்மை கவலைகளுடன், AI முகவர் பதில்களின் தரத்தில் நிர்ணயமின்மையையும் சேர்க்கிறது. முகவர் ஆரோக்கியத்தை இரண்டு அடுக்குகளாகக் கருதுங்கள்:

| அடுக்கு | கண்காணிக்க வேண்டியது | பார்க்க வேண்டிய இடம் |
|-------|--------------|---------------|
| **உள்கட்டமைப்பு ஆரோக்கியம்** | சேவை இயங்குகிறதா? வளங்கள் ஒதுக்கப்பட்டுள்ளனவா? endpoint-களை அணுக முடியுமா? | `azd monitor`, Azure Portal வள ஆரோக்கியம், container/app பதிவுகள் |
| **நடத்தை ஆரோக்கியம்** | முகவர் துல்லியமாகப் பதிலளிக்கிறதா? பதில்கள் சரியான நேரத்தில் வருகிறதா? மாதிரி சரியாக அழைக்கப்படுகிறதா? | Application Insights தடங்கள், மாதிரி அழைப்பு தாமத அளவீடுகள், பதில் தரப் பதிவுகள் |

உள்கட்டமைப்பு ஆரோக்கியம் பழக்கமானதே—எந்த azd பயன்பாட்டிலும் இது ஒன்றுதான். AI பணிச்சுமைகள் அறிமுகப்படுத்தும் புதிய அடுக்கு நடத்தை ஆரோக்கியமாகும்.

### AI பயன்பாடுகள் எதிர்பார்த்தபடி செயல்படாதபோது எங்கு பார்ப்பது

உங்கள் AI பயன்பாடு எதிர்பார்த்த முடிவுகளைத் தரவில்லை என்றால், இந்தக் கருத்தியல் சரிபார்ப்புப் பட்டியலைப் பயன்படுத்துங்கள்:

1. **அடிப்படைகளிலிருந்து தொடங்குங்கள்.** பயன்பாடு இயங்குகிறதா? அதன் சார்புகளை அணுக முடியுமா? எந்தப் பயன்பாட்டிற்கும் செய்வதைப் போலவே `azd monitor` மற்றும் வள ஆரோக்கியத்தையும் சரிபார்க்கவும்.
2. **மாதிரி இணைப்பைச் சரிபார்க்கவும்.** உங்கள் பயன்பாடு AI மாதிரியை வெற்றிகரமாக அழைக்கிறதா? தோல்வியடைந்த அல்லது காலக்கெடு முடிந்த மாதிரி அழைப்புகளே AI பயன்பாட்டுச் சிக்கல்களுக்கு மிகவும் பொதுவான காரணம்; அவை உங்கள் பயன்பாட்டுப் பதிவுகளில் தோன்றும்.
3. **உள்ளீட்டையும் ஆதாரத் தகவலையும் பாதுகாப்பாக ஆய்வு செய்யுங்கள்.** தவறான பதில்களுக்குக் காரணம் மீட்டெடுப்பு, வழிமுறைகள், மாதிரியின் வரம்புகள் அல்லது கருவிச் செயலாக்கம் ஆகியவையாக இருக்கலாம். அணுகல் கட்டுப்பாடும் மறைக்கப்பட்ட விவரங்களும் கொண்ட கண்டறிதல் தரவைப் பயன்படுத்துங்கள்; கட்டுப்பாடின்றி prompt/மற்றும் பதில் பதிவுகளை உற்பத்திச் சூழலில் இயக்க வேண்டாம்.
4. **பதில் தாமதத்தை மதிப்பாய்வு செய்யுங்கள்.** வழக்கமான API அழைப்புகளைவிட AI மாதிரி அழைப்புகள் மெதுவானவை. உங்கள் பயன்பாடு மந்தமாகத் தெரிந்தால், மாதிரிப் பதில் நேரம் அதிகரித்துள்ளதா எனச் சரிபார்க்கவும்—இது தடைசெய்யப்பட்ட பயன்பாடு, திறன் வரம்புகள் அல்லது பிராந்திய நெரிசலைக் குறிக்கலாம்.
5. **செலவுக் குறிகாட்டிகளைக் கவனியுங்கள்.** டோக்கன் பயன்பாடு அல்லது API அழைப்புகளில் எதிர்பாராத உயர்வு, சுழற்சி, தவறாக அமைக்கப்பட்ட prompt அல்லது அளவுக்கு மீறிய மறுமுயற்சிகளைக் குறிக்கலாம்.

கவனிப்புத்திறன் கருவிகளில் உடனடியாக நிபுணத்துவம் பெறத் தேவையில்லை. AI பயன்பாடுகளில் கண்காணிக்க வேண்டிய கூடுதல் நடத்தை அடுக்கு உள்ளது; azd-இன் உள்ளமைந்த கண்காணிப்பு (`azd monitor`) இரண்டு அடுக்குகளையும் ஆராயத் தொடக்கப் புள்ளியை வழங்குகிறது என்பதே முக்கியக் கருத்து.

---

## பாதுகாப்பு சிறந்த நடைமுறைகள்

### 1. பூஜ்ய நம்பிக்கை பாதுகாப்பு மாதிரி

**செயலாக்க உத்தி**:
- அங்கீகாரம் இல்லாமல் சேவைகளுக்கிடையே தொடர்பு கொள்ளக்கூடாது
- அனைத்து API அழைப்புகளும் நிர்வகிக்கப்பட்ட அடையாளங்களைப் பயன்படுத்த வேண்டும்
- தனிப்பட்ட endpoint-களுடன் பிணையத் தனிமைப்படுத்தல்
- குறைந்தபட்ச சலுகை அணுகல் கட்டுப்பாடுகள்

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

### 2. ரகசியங்களைப் பாதுகாப்பாக நிர்வகித்தல்

**Key Vault ஒருங்கிணைப்பு வடிவம்**:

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

runtime அடையாளத்தை ஒதுக்கவும் `Key Vault Secrets User` சரியான வரம்பில் அதை ஹோஸ்டுடன் இணைக்கவும்; `enableRbacAuthorization` மட்டும் எந்த அணுகலையும் வழங்காது. OpenAI-க்கான நிர்வகிக்கப்பட்ட அடையாள அங்கீகாரத்தைப் பயன்படுத்துவது சிறந்தது; `disableLocalAuth: true`உடன். விருப்பமான key ரகசியம், key பயன்படுத்துமாறு திட்டமிட்டு அமைக்கப்பட்ட கணக்கில் மட்டுமே பொருத்தமானது; மேலும், ரகசியங்களை எழுதும் அனுமதி வழங்கும் முதன்மை அடையாளத்திற்கும் தேவை.

### 3. பிணையப் பாதுகாப்பு

**தனிப்பட்ட endpoint கட்டமைப்பு**:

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

தனிப்பட்ட endpoint-களுக்கு தனிப்பட்ட DNS zone குழுக்களும் தேவை/VNet இணைப்புகளும் பயன்பாட்டு VNet ஒருங்கிணைப்பும் தேவை. இவை பொது அணுகலைத் தானாகத் தடுக்காது: தனிப்பட்ட இணைப்பையும் வரிசைப்படுத்தல் அணுகலையும் சரிபார்த்த பிறகு, AI கணக்கின் பொது பிணைய அணுகலை வெளிப்படையாக முடக்கவும்.

## செயல்திறன் மற்றும் அளவிடுதல்

### 1. தானியங்கு அளவிடல் உத்திகள்

**Container Apps தானியங்கு அளவிடல்**:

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

### 2. தற்காலிகச் சேமிப்பு உத்திகள்

**AI பதில்களுக்கான Redis தற்காலிகச் சேமிப்பு**:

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

Azure Cache for Redis Basic/Standard/Premium, [ஓய்வுபெறும் பாதையில் உள்ளது](https://learn.microsoft.com/azure/azure-cache-for-redis/retirement-faq). புதிய வடிவமைப்புகளுக்கு Azure Managed Redis-ஐயும், அதற்கான ஆவணப்படுத்தப்பட்ட SKU, அடையாளம் மற்றும் TLS அமைப்பையும் பயன்படுத்துங்கள்; இந்த மரபுவழி வளத்தைப் புதிய உற்பத்தி அமைப்பில் அப்படியே நகலெடுக்க வேண்டாம். இணைப்பு சரம் செயல்பாடற்ற ஒதுக்கிட மதிப்பு; நற்சான்றிதழ் அல்ல. அங்கீகாரம், மாதிரி/வழிமுறைகள் மற்றும் மீட்டெடுப்பு பதிப்பின் அடிப்படையில் தற்காலிகச் சேமிப்பு விசைகளைப் பிரித்து, காலாவதி நேரத்தையும் அமைக்கவும்; வினவலை மட்டும் அடிப்படையாகக் கொண்ட பகிரப்பட்ட தற்காலிகச் சேமிப்பு, மற்றொரு பயனரின் தரவை வெளிப்படுத்தக்கூடும்.

### 3. சுமை சமநிலைப்படுத்தல் மற்றும் போக்குவரத்து மேலாண்மை

**WAF உடன் Application Gateway**:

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

இது பகுதி gateway வளம் மட்டுமே: உண்மையான வரிசைப்படுத்தலுக்கு gateway துணைநெட்வொர்க்/IP அமைப்பு, முன்புற IP-கள் மற்றும் துறைமுகங்கள், TLS கேட்பிகள்/சான்றிதழ்கள், பின்புற HTTP அமைப்புகள்/சோதனைகள், வழிப்படுத்தல் விதிகள் மற்றும் முன்னுரிமைகள், மதிப்பாய்வு செய்யப்பட்ட WAF கொள்கை ஆகியவையும் தேவை. TLS hostname-இன்/SNI மற்றும் அங்கீகாரம், Container App பின்புறத்துடன் பொருந்த வேண்டும்.

## 💰 செலவு மேம்படுத்தல்

### 1. வளங்களின் சரியான அளவமைப்பு

**சூழல் சார்ந்த கட்டமைப்புகள்**:

இந்தப் பெயர்கள் **விளக்கத்திற்கான தனிப்பயன் வார்ப்புரு உள்ளீடுகள்**, தானியங்கி AZD அமைப்புகள் அல்ல. ஒவ்வொன்றையும் முதலில் `infra/main.parameters.json`/Bicep மற்றும் ஹோஸ்ட் கட்டமைப்பில் பொருத்துங்கள். எடுத்துக்காட்டாக, RAG மாதிரி `AZURE_SEARCH_SERVICE_SKU` மற்றும் `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY`பொதுவான பெயர்களுக்குப் பதிலாக, Container Apps நினைவகத்திற்கு ஆதரிக்கப்படும் அளவீட்டு அலகைப் பயன்படுத்துகிறது `1Gi` உண்மையான வளத்தில். உள்கட்டமைப்பு மாற்றங்களைச் செயல்படுத்த `azd up` அல்லது `azd provision`; `azd deploy` மட்டும் Bicep மாற்றங்களைச் செயல்படுத்தாது.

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

### 2. செலவு கண்காணிப்பு மற்றும் வரவு செலவுத் திட்டங்கள்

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

எடுத்துக்காட்டு பெறுநர்களை மாற்றி, வரம்பு/அனுமதிகளைச் சரிபார்க்கவும். வரவு செலவுத் திட்ட எச்சரிக்கைகள் தாமதமான பில்லிங் தரவைப் பயன்படுத்தும்; செலவுத் தளவரம்பை அமல்படுத்தாது.

### 3. டோக்கன் பயன்பாட்டை மேம்படுத்துதல்

**OpenAI செலவு மேலாண்மை**:

இது UI முன்னோட்டத்திற்கான எழுத்து அடிப்படையிலான தோராய மதிப்பீடு மட்டுமே, **அல்ல** மாதிரி டோக்கன் வரம்பைச் சரிபார்க்கும் கருவி. உற்பத்திச் சூழல் குறியீடு, பயன்படுத்தப்படும் மாதிரிக்குப் பொருத்தமான tokenizer-ஐப் பயன்படுத்தி, system வழிமுறைகள், கருவி வடிவமைப்புகள், உரையாடல் வரலாறு மற்றும் வெளியீட்டு வரம்பு ஆகியவற்றையும் கணக்கில் கொள்ள வேண்டும். பயனர் செய்தி அளவுக்கு மீறினால், அதை அமைதியாகச் சுருக்குவதற்குப் பதிலாக நிராகரிக்கவும்.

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

## கண்காணிப்பு மற்றும் கவனிப்புத்திறன்

### 1. விரிவான Application Insights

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

### 2. AI-க்கான குறிப்பிட்ட கண்காணிப்பு

**AI அளவீடுகளுக்கான தனிப்பயன் டாஷ்போர்டுகள்**:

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

இந்த JSON என்பது பயன்பாட்டால் வரையறுக்கப்பட்ட வரைவு மட்டுமே; Azure portal-இல் இறக்குமதி செய்யக்கூடிய டாஷ்போர்டு வடிவமைப்பு அல்ல. டோக்கன்/செலவுக்கான வினவல்களுக்கு, உங்கள் பயன்பாடு அந்தத் துல்லியமான தனிப்பயன் அளவீடுகளை அனுப்ப வேண்டும்; அவற்றை AZD உருவாக்காது. உங்கள் உண்மையான மாதிரி endpoint-க்கேற்ப dependency வடிகட்டிகளை/span பெயர்களையும் மாற்றியமைக்கவும்.

### 3. ஆரோக்கியச் சரிபார்ப்புகள் மற்றும் இயக்கநேரக் கண்காணிப்பு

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

## பேரிடர் மீட்பு மற்றும் உயர் கிடைப்புத்தன்மை

மேலுள்ள சோதனைக்கு ஏற்கெனவே உள்ள App Service `webApp` மற்றும் Application Insights வளம் தேவை. நிலையான கிடைப்புத்தன்மைச் சோதனைகளுக்குக் கட்டணம் உண்டு; அணுகக்கூடிய endpoint-மும் தேவை. தனிப்பட்ட அணுகலுக்கு மட்டும் உள்ள பயன்பாடுகளுக்கு பொருத்தமான தனிப்பட்ட கண்காணிப்பு வடிவமைப்பு தேவை. URL ping சோதனைகள் காலாவதியாக்கப்பட்டுள்ளன; இதைப் பயன்படுத்துங்கள்: [நிலையான கிடைப்புத்தன்மைச் சோதனைகள்](https://learn.microsoft.com/azure/azure-monitor/app/availability).

### 1. பல பிராந்திய வரிசைப்படுத்தல்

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

சுற்றுச்சூழல் மாறிகள் வள இருப்பிடங்களைத் தேர்ந்தெடுக்காது. தனித்தனி பிராந்திய ஹோஸ்டுகளை IaC மூலம் ஒதுக்கி, ஒவ்வொரு சேவையையும் `resourceName` அல்லது `azd-service-name` குறிச்சொற்களுடன் இணைக்க வேண்டும். Traffic Manager எடுத்துக்காட்டு ஒரு **தனியான App Service கட்டமைப்பு** (`primaryAppService`/`secondaryAppService`); இது Container Apps அறிவிப்புகளுக்கான வழிப்படுத்தல் அல்ல. Container Apps-க்கு சரியாக அமைக்கப்பட்ட வெளிப்புற endpoint/front door, TLS/தனிப்பயன்-டொமைன் வழிப்படுத்தல் மற்றும் ஆரோக்கியச் சோதனைகள் தேவை.

### 2. தரவு காப்புப்பிரதி மற்றும் மீட்பு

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

தனியாக உள்ள vault எதையும் காப்புப் பிரதி எடுக்காது. கீழ்கண்டவற்றைப் பயன்படுத்தி **பணிச்சுமைக்கேற்ற, ஆதரிக்கப்படும் கொள்கையையும் காப்புப்பிரதி நிகழ்வையும்**, மூல அனுமதிகள், தக்கவைப்பு மற்றும் மீட்டெடுப்புச் சோதனைகளுடன் அமைக்கவும்; இதைப் பயன்படுத்தி [Azure Backup ஆதரவு அட்டவணைகள்](https://learn.microsoft.com/azure/backup/backup-support-matrix). ஹோஸ்ட் செய்யப்பட்ட Azure OpenAI மாதிரி வரிசைப்படுத்தல்களுக்கு பொதுவான Azure Backup கொள்கை எதுவும் இல்லை. உள்கட்டமைப்பு மற்றும்/மாதிரி வரிசைப்படுத்தல் வரையறைகளை source control-இல் வைத்திருங்கள்; பதிவேற்றிய ஆவணங்கள், பயன்பாட்டுத் தரவு மற்றும் fine-tuning கலைப்பொருட்களை, அவற்றைச் சேமிக்கும் சேவைகள் ஆதரிக்கும் காப்புப்பிரதி/ஏற்றுமதி அம்சங்களைப் பயன்படுத்திப் பாதுகாக்கவும். RPO/மற்றும் RTO-வைத் தெளிவாக வரையறுத்துச் சோதிக்கவும்.

## DevOps மற்றும் CI/CD ஒருங்கிணைப்பு

### 1. GitHub Actions பணிப்பாய்வு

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

இது **சோதனைக்கான பகுதி** மட்டுமே; நீங்கள் உருவாக்கியிருப்பதாக முன்கொள்கிறது `requirements.txt`, `tests/`மற்றும் இரண்டு பாதுகாப்பு ஸ்கிரிப்டுகளையும். அங்கீகரிக்கப்பட்ட OIDC மூலம் உள்கட்டமைப்பை ஒதுக்கும்/வரிசைப்படுத்தல் பணிகளை [CI/CD பணிப்பாய்வு அமைப்பிலிருந்து சேர்க்கவும்](#cicd-pipeline-configuration), உடன் `needs: test`, நம்பகமான push/கைமுறைத் தொடக்கம் மற்றும் பாதுகாக்கப்பட்ட GitHub சூழல்களையும் சேர்க்கவும். நம்பகமற்ற pull request குறியீட்டை மேக நற்சான்றிதழ்களுடன் வரிசைப்படுத்த வேண்டாம். புதிய runner-இல் தேர்ந்தெடுக்கப்பட்ட உள்ளூர் AZD சூழல் இருக்காது; சூழலை வழங்கவும்/சந்தா/இருப்பிட உள்ளீடுகளையும், வெறும் `azd auth login`அல்லாமல் இதையும் பயன்படுத்தவும் `azure/login`.

### 2. உள்கட்டமைப்பு சரிபார்ப்பு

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

எதிர்பார்க்கப்படும் அனைத்து வகைகளும் இருப்பதும், பெயரிடப்பட்ட மாதிரி வரிசைப்படுத்தப்பட்டிருப்பதும் உறுதியானால் மட்டுமே, வெளியேறும் குறியீடு பூஜ்ஜியமாகவும் நிறைவுச் செய்தி காட்டப்படுவதாகவும் எதிர்பார்க்கப்படுகிறது. இது வளங்களின் பட்டியலையும்/ஒதுக்கீட்டு நிலையையும் சரிபார்க்கிறது; **ஆனால்** வள ஆரோக்கியம், துல்லியமான கட்டமைப்பு, RBAC, பிணைய அணுகல் அல்லது மாதிரி நடத்தை ஆகியவற்றைச் சரிபார்க்காது. உங்கள் கட்டமைப்புக்கேற்ப எதிர்பார்க்கப்படும் வகைகளை மாற்றியமைத்து, பின்னர் அங்கீகாரம் பெற்ற தனியான பயன்பாட்டுத் தயார்நிலைச் சோதனையைச் செய்யவும்.

## உற்பத்திச் சூழல் தயார்நிலைச் சரிபார்ப்புப் பட்டியல்

### பாதுகாப்பு ✅
- [ ] அனைத்து சேவைகளும் நிர்வகிக்கப்பட்ட அடையாளங்களைப் பயன்படுத்துகின்றன
- [ ] ரகசியங்கள் Key Vault-இல் சேமிக்கப்பட்டுள்ளன
- [ ] தனிப்பட்ட endpoint-கள் அமைக்கப்பட்டுள்ளன
- [ ] பிணையப் பாதுகாப்புக் குழுக்கள் செயல்படுத்தப்பட்டுள்ளன
- [ ] குறைந்தபட்ச சலுகையுடன் RBAC அமைக்கப்பட்டுள்ளது
- [ ] பொது endpoint-களில் WAF இயக்கப்பட்டுள்ளது

### செயல்திறன் ✅
- [ ] தானியங்கு அளவிடல் அமைக்கப்பட்டுள்ளது
- [ ] தற்காலிகச் சேமிப்பு செயல்படுத்தப்பட்டுள்ளது
- [ ] சுமை சமநிலைப்படுத்தல் அமைக்கப்பட்டுள்ளது
- [ ] நிலையான உள்ளடக்கத்திற்கான CDN
- [ ] தரவுத்தள இணைப்புத் தொகுப்பாக்கம்
- [ ] டோக்கன் பயன்பாடு மேம்படுத்தப்பட்டுள்ளது

### கண்காணிப்பு ✅
- [ ] Application Insights அமைக்கப்பட்டுள்ளது
- [ ] தனிப்பயன் அளவீடுகள் வரையறுக்கப்பட்டுள்ளன
- [ ] எச்சரிக்கை விதிகள் அமைக்கப்பட்டுள்ளன
- [ ] டாஷ்போர்டு உருவாக்கப்பட்டுள்ளது
- [ ] ஆரோக்கியச் சரிபார்ப்புகள் செயல்படுத்தப்பட்டுள்ளன
- [ ] பதிவுத் தக்கவைப்புக் கொள்கைகள்

### நம்பகத்தன்மை ✅
- [ ] பல பிராந்திய வரிசைப்படுத்தல்
- [ ] காப்புப்பிரதி மற்றும் மீட்புத் திட்டம்
- [ ] சுற்றுத்தடை முறைகள் செயல்படுத்தப்பட்டுள்ளன
- [ ] மறுமுயற்சிக் கொள்கைகள் அமைக்கப்பட்டுள்ளன
- [ ] சீரான செயல்திறன் குறைப்பு
- [ ] ஆரோக்கியச் சரிபார்ப்பு endpoint-கள்

### செலவு மேலாண்மை ✅
- [ ] வரவு செலவுத் திட்ட எச்சரிக்கைகள் அமைக்கப்பட்டுள்ளன
- [ ] வளங்கள் சரியான அளவில் அமைக்கப்பட்டுள்ளன
- [ ] Dev/சோதனைத் தள்ளுபடிகள் பயன்படுத்தப்பட்டுள்ளன
- [ ] முன்பதிவு செய்யப்பட்ட நிகழ்வுகள் வாங்கப்பட்டுள்ளன
- [ ] செலவு கண்காணிப்பு டாஷ்போர்டு
- [ ] வழக்கமான செலவு மதிப்பாய்வுகள்

### இணக்கநிலை ✅
- [ ] தரவு இருப்பிடத் தேவைகள் பூர்த்தி செய்யப்பட்டுள்ளன
- [ ] தணிக்கைப் பதிவு இயக்கப்பட்டுள்ளது
- [ ] இணக்கக் கொள்கைகள் பயன்படுத்தப்பட்டுள்ளன
- [ ] பாதுகாப்பு அடிப்படைகள் செயல்படுத்தப்பட்டுள்ளன
- [ ] வழக்கமான பாதுகாப்பு மதிப்பீடுகள்
- [ ] சம்பவப் பதிலளிப்புத் திட்டம்

## செயல்திறன் அளவுகோல்கள்

### எடுத்துக்காட்டான உற்பத்தி இலக்குகள்

இவை பேச்சுவார்த்தை செய்து சுமைச் சோதனை செய்ய வேண்டிய எடுத்துக்காட்டு SLO-கள்; அளவிடப்பட்ட அளவுகோல்களோ உத்தரவாதங்களோ அல்ல. பதில் தாமதம் மாதிரி/வெளியீட்டின் நீளத்தைச் சார்ந்தது; மாதாந்திர டோக்கன் செலவு, டோக்கன் எண்ணிக்கையை மட்டும் அல்லாமல், போக்குவரத்து மற்றும் விலைகளையும் சார்ந்தது.

| அளவீடு | இலக்கு | கண்காணிப்பு |
|--------|--------|------------|
| **பதில் நேரம்** | < 2 வினாடிகள் | Application Insights |
| **கிடைப்புத்தன்மை** | 99.9% | இயக்கநேரக் கண்காணிப்பு |
| **பிழை விகிதம்** | < 0.1% | பயன்பாட்டுப் பதிவுகள் |
| **மாதிரி செலவு** | < $500/மாதம் (எடுத்துக்காட்டு வரவு செலவுத் திட்டம்) | செலவு மேலாண்மை |
| **ஒரே நேரப் பயனர்கள்** | 1000+ | 1000+ |
| **மீட்பு நேரம்** | < 1 மணிநேரம் | பேரிடர் மீட்பு சோதனைகள் |

### சுமைச் சோதனை

சுமைச் சோதனை ஸ்கிரிப்டுக்கான இடைமுக வரைவு பின்வருமாறு **நீங்கள் செயல்படுத்த வேண்டும்**; இந்தக் களஞ்சியம் வழங்காது `scripts/load_test.py`. கோரிக்கைப் பேலோடுகள், அங்கீகாரம், பிரதிநிதித்துவப் பணிச்சுமைகள், சதவீத நிலை தாமதம்/பிழை உறுதிப்பாடுகள் மற்றும் செலவு உச்சவரம்பு ஆகியவற்றை வரையறுத்து, இயக்குவதற்கு முன் நீங்கள் தேர்ந்தெடுத்த சுமைச் சோதனைக் கருவியில் அமைக்கவும்:

```bash
# Load testing script for AI applications
python scripts/load_test.py \
  --endpoint https://your-ai-app.azurewebsites.net \
  --concurrent-users 100 \
  --duration 300 \
  --ramp-up 60
```

## 🤝 சமூகத்தின் சிறந்த நடைமுறைகள்

Microsoft Foundry Discord சமூகத்தின் கருத்துகளின் அடிப்படையில்:

### சமூகத்தின் முதன்மைப் பரிந்துரைகள்:

1. **சிறியதாகத் தொடங்கி, படிப்படியாக விரிவாக்குங்கள்**: அடிப்படை SKU-களுடன் தொடங்கி, உண்மையான பயன்பாட்டின் அடிப்படையில் விரிவாக்குங்கள்
2. **அனைத்தையும் கண்காணியுங்கள்**: முதல் நாளிலிருந்தே விரிவான கண்காணிப்பை அமைக்கவும்
3. **பாதுகாப்பைத் தானியக்கமாக்குங்கள்**: ஒரே மாதிரியான பாதுகாப்புக்காக உள்கட்டமைப்பை குறியீடாகப் பயன்படுத்துங்கள்
4. **முழுமையாகச் சோதியுங்கள்**: உங்கள் பைப்லைனில் AI-க்கான குறிப்பிட்ட சோதனைகளைச் சேர்க்கவும்
5. **செலவுகளுக்குத் திட்டமிடுங்கள்**: டோக்கன் பயன்பாட்டைக் கண்காணித்து, பட்ஜெட் எச்சரிக்கைகளை முன்கூட்டியே அமைக்கவும்

### தவிர்க்க வேண்டிய பொதுவான சிக்கல்கள்:

- ❌ குறியீட்டில் API விசைகளை நேரடியாக எழுதுவது
- ❌ முறையான கண்காணிப்பை அமைக்காமல் இருப்பது
- ❌ செலவு மேம்படுத்தலைப் புறக்கணிப்பது
- ❌ தோல்விச் சூழல்களைச் சோதிக்காமல் இருப்பது
- ❌ ஆரோக்கியச் சோதனைகள் இல்லாமல் பயன்படுத்தலுக்குக் கொண்டுசெல்வது

## AZD AI CLI கட்டளைகளும் நீட்டிப்புகளும்

உற்பத்திச் சூழலுக்கான AI பணிச்சூழல்களை எளிதாக்கும், AI-க்கான குறிப்பிட்ட கட்டளைகள் மற்றும் நீட்டிப்புகளின் தொகுப்பு AZD-இல் வளர்ந்து வருகிறது. AI பணிச்சுமைகளுக்கான உள்ளூர் மேம்பாட்டுக்கும் உற்பத்திப் பயன்பாட்டுக்கும் இடையிலான இடைவெளியை இந்தக் கருவிகள் நிரப்புகின்றன.

> **Foundry GA புதுப்பிப்பு (2026-11-09):** இந்த `microsoft.foundry` தொகுப்பு அடைந்தது **1.0 / பொதுக் கிடைக்கும் நிலையை** அன்று [நவம்பர் 5, 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). இந்தப் பணிச்சூழலுக்கு **`azd >= 1.37.0`** ஐப் பயன்படுத்தவும். முந்தைய `azd 1.37.2`, agents beta.23 மற்றும் evaluations beta.2 பற்றிய மதிப்பாய்வு, தற்போதைய தொகுப்புப் பதிப்பாக அல்லாமல், இடம்பெயர்வு வரலாறாகக் கீழே வைக்கப்பட்டுள்ளது. இது ஆவணப்படுத்தல்/மூலங்களை மதிப்பாய்வு செய்வதாகும்; நேரடி பயன்பாட்டுச் சரிபார்ப்போ, ஒவ்வொரு விருப்ப நீட்டிப்பு, API அல்லது முன்னோட்ட அம்சமும் GA நிலையில் உள்ளது என்ற கூற்றோ அல்ல.

### AI-க்கான AZD நீட்டிப்புகள்

AI-க்கான குறிப்பிட்ட திறன்களைச் சேர்க்க AZD நீட்டிப்பு அமைப்பைப் பயன்படுத்துகிறது. நீட்டிப்புகளை நிறுவி நிர்வகிக்க:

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

**கிடைக்கும் AI நீட்டிப்புகள்:**

| நீட்டிப்பு | நோக்கம் | நிலை |
|-----------|---------|--------|
| `microsoft.foundry` | கீழே உள்ள ஏழு முக்கிய நீட்டிப்புகளையும் நிறுவும் மெட்டா-தொகுப்பு; இதற்கெனத் தனியான கட்டளைக் குழு இல்லை | GA தொகுப்பு 1.0 |
| `azure.ai.agents` | `azd ai agent`: முகவர் அமைப்பு, உள்ளூர் இயக்கம் மற்றும் செயல்பாடுகள் | சேர்க்கப்பட்டுள்ளது; தனித்தனியாகப் பதிப்பிடப்படுகிறது |
| `azure.ai.connections` | `azd ai connection`: திட்ட இணைப்புகள் | சேர்க்கப்பட்டுள்ளது; தனித்தனியாகப் பதிப்பிடப்படுகிறது |
| `azure.ai.inspector` | `azd ai inspector`: உள்ளூர் Agent Inspector UI | சேர்க்கப்பட்டுள்ளது; தனித்தனியாகப் பதிப்பிடப்படுகிறது |
| `azure.ai.projects` | `azd ai project`: திட்ட வளங்களும் மாதிரி பயன்பாடுகளும் | சேர்க்கப்பட்டுள்ளது; தனித்தனியாகப் பதிப்பிடப்படுகிறது |
| `azure.ai.routines` | `azd ai routine`: அட்டவணைகளும் தூண்டுதல்களும் | சேர்க்கப்பட்டுள்ளது; தனித்தனியாகப் பதிப்பிடப்படுகிறது |
| `azure.ai.skills` | `azd ai skill`: மீண்டும் பயன்படுத்தக்கூடிய நடத்தை வழிகாட்டுதல்கள் | சேர்க்கப்பட்டுள்ளது; தனித்தனியாகப் பதிப்பிடப்படுகிறது |
| `azure.ai.toolboxes` | `azd ai toolbox`: பதிப்பிடப்பட்ட கருவித் தொகுப்புகள் | சேர்க்கப்பட்டுள்ளது; தனித்தனியாகப் பதிப்பிடப்படுகிறது |
| `azure.ai.evaluations` | மதிப்பீட்டுத் தரவுத்தொகுப்புகள், மதிப்பீட்டாளர்கள், மதிப்பீட்டுக் குழுக்கள் மற்றும் இயக்கங்கள் | தனியாக நிறுவுதல்/வெளியீடு |
| `azure.ai.dataset` | தரவுத்தொகுப்புப் பதிவு மற்றும் பதிப்பிடல் | தனியாக நிறுவுதல்/வெளியீடு |
| `azure.ai.finetune` | Foundry மாதிரி நுணுக்கப் பயிற்சி | தனியாக நிறுவுதல்/வெளியீடு |
| `azure.ai.models` | Foundry தனிப்பயன் மாதிரிகள் | தனியாக நிறுவுதல்/வெளியீடு |

நிறுவுதல் `azure.ai.agents` தனித்தனியாகச் செய்வதும் ஆதரிக்கப்படுகிறது; அதனால் சார்புகளும் நிறுவப்படும். GA பணிச்சூழலுக்கு இந்தப் பாடத்தின் இயல்புநிலைத் தேர்வு தொகுப்பாகும். தொகுப்பு GA நிலையை அடைந்திருப்பது, அதன் கூறுகளின் விருப்ப அம்சங்கள் அனைத்துக்கும் பொதுவான வெளியீட்டு நிலை உத்தரவாதம் அளிப்பதில்லை. பார்க்கவும் [நீட்டிப்புப் பொதியிடலும் சரிபார்ப்பும்](https://learn.microsoft.com/azure/foundry/agents/how-to/install-cli-foundry-extensions) அவற்றைப் பயன்படுத்துவதற்கு முன் நிறுவப்பட்ட கட்டளைகளின் உதவியைப் பார்க்கவும்.

> முதலில் முக்கிய CLI-ஐப் புதுப்பிக்கவும்: `azd update` அல்லது பொருத்தமான [நிறுவல்/புதுப்பிப்பு முறையைப் பயன்படுத்தி](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd), பின்னர் இயக்கவும் `azd ext upgrade microsoft.foundry`. தேவைக்கேற்ப தனியாக நிறுவப்பட்ட மதிப்பீடுகளைப் புதுப்பிக்கவும்: `azd ext upgrade azure.ai.evaluations`. முக்கிய `azd upgrade` கட்டளை இல்லை. உற்பத்தித் தானியக்கத்தில் தனித்தனியாகப் பதிப்பிடப்படும் நீட்டிப்புகளைப் பதிவுசெய்து மதிப்பாய்வு செய்யவும்; மேம்படுத்தல் பழைய உள்ளமைவைத் தானாக இடம்பெயர்க்காது.

### சமீபத்திய வெளியீட்டு மாற்றங்களும் திருத்தங்களும்

| வெளியீடு | இந்தப் பாடத்திற்கான மாற்றங்கள் |
|---------|------------------------------|
| `microsoft.foundry` 1.0 GA (2026-11-05) | ஏழு நீட்டிப்புத் தொகுப்பை இயல்புநிலையாகப் பயன்படுத்தவும்; முகவர்/பயன்பாட்டு அமைப்புகளை `azure.yaml`இல் வைத்திருக்கவும், Agent Inspector மூலம் உள்ளூரில் சோதிக்கவும், தொலைநிலை Foundry கட்டமைப்புக்காகக் குறியீட்டைப் பதிவேற்றவும். மதிப்பீடுகளைத் தனியாக நிறுவவும்; CI ரன்னர்களிலும் தேவையான நீட்டிப்புகளை மீண்டும் நிறுவவும். |
| `azd 1.37.0` | நிலையான deployment-preview API-களைச் சேர்க்கிறது; தொடர்பில்லாத `azure.yaml` அமைப்புகளை நீட்டிப்பு திருத்தங்கள் மாற்றி எழுதும் சிக்கலைச் சரிசெய்கிறது. |
| `azd 1.37.1` | நீட்டிப்புகள் முழுவதும் Ctrl+C பரவுவதைச் சரிசெய்கிறது; ரத்துசெய்தல்/நேரமுடிவுகளைப் பொதுவான தோல்விகளிலிருந்து வேறுபடுத்துகிறது. |
| `azd 1.37.2` | வள ஒதுக்கீட்டுச் சரிபார்ப்பை மேம்படுத்துகிறது: முக்கியமான எச்சரிக்கைகள் இயல்பாக **இல்லை**, என அமைக்கப்படும்; கவனிக்கப்படாத இயக்கங்களில் உறுதிப்படுத்தல் இல்லாவிட்டால் தோல்வியடையும். ரத்துசெய்தால் வள ஒதுக்கீட்டுக்குப் பிந்தைய ஹூக்குகள் தவிர்க்கப்படும். ஆல்ஃபா அம்சம் இயக்கப்பட்டிருக்கும்போது Deployment Stacks deny பட்டியல்களில் தீர்க்கப்படாத சூழல் மதிப்புகள் இருப்பதையும் சரிசெய்கிறது. |
| Agents `beta.22` | மதிப்பீட்டை `azd ai eval`க்கு இடம்பெயர்க்கிறது; மேம்படுத்தலை GA v1 API-க்கு மாற்றுகிறது; பன்மை வடிவிலான `toolboxes`தேவைப்படுகிறது; நிர்வகிக்கப்படும் harness, குரல் மற்றும் நீண்டநேர முன்னோட்டத் தேர்வுகளைத் தனித்தனியாக்குகிறது. சூழலுக்குரிய மாதிரித் தேர்வையும் கருவிப்பெட்டி அங்கீகாரத்தையும் சரிசெய்கிறது. |
| Agents `beta.23` | ஐ வெளிப்படுத்துகிறது; A2A 0.3 பதில் வெளியீடு, தவறான prompt-agent பாதைகள் `init --harness`உள்கட்டமைப்பு அடுக்குகள் முழுவதிலுமுள்ள தொகுதிகள், செயல்படுத்தல் நேரமுடிவுப் பகுப்பாய்வு மற்றும் தக்கவைக்கப்பட்ட டெவலப்பர் RBAC எச்சரிக்கைகளைச் சரிசெய்கிறது./உள்கட்டமைப்பு அடுக்குகள் முழுவதிலுமுள்ள தொகுதிகள், செயல்படுத்தல் நேரமுடிவுப் பகுப்பாய்வு மற்றும் தக்கவைக்கப்பட்ட டெவலப்பர் RBAC எச்சரிக்கைகளைச் சரிசெய்கிறது. |
| Evaluations `beta.2` | camelCase மதிப்பீட்டு உள்ளமைவைத் தேவைப்படுத்துகிறது; நிலையான/உருவகப்படுத்தப்பட்ட உரையாடல் எழுதுதலையும் வெளிப்படையான உள்ளூர் கோப்பு மூலங்களையும் சேர்க்கிறது; மேலும் தரவுத்தொகுப்பு அடையாள/பதிப்புக் கையாளல், தரத் தடை எண்ணிக்கைகள் மற்றும் தோல்வியுற்ற இயக்கங்களின் பகுப்பாய்வைச் சரிசெய்கிறது. |

ஒரு முகவர் செயல்படுத்தல் நேரமுடிவு ஏற்பட்டது என்பது **அவசியம்** பயன்பாட்டுத் தோல்வியை நிரூபிக்காது: மீண்டும் முயற்சிக்கும் முன் முயற்சிக்கப்பட்ட பதிப்பையும் அதன் நிலையையும் சரிபார்க்கவும். வள ஒதுக்கீடு வெற்றியடைந்தாலும் டெவலப்பர் RBAC எச்சரிக்கைகள் தொடர்ந்து இருக்கலாம்; அந்த டெவலப்பராகச் செயல்படுத்துவதற்கு முன் விடுபட்ட அணுகல் உரிமையைச் சரிசெய்யவும்.

மேலுள்ள பீட்டா வரிசைகள் முந்தைய திருத்தங்களையும் இடம்பெயர்வு எல்லைகளையும் விவரிக்கின்றன; புதிய திட்டங்களை அந்தப் பதிப்புகளிலேயே நிலைநிறுத்த வேண்டிய தேவையைக் குறிக்கவில்லை.

மூலங்கள்: [Foundry GA அறிவிப்பு](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/), [AZD வெளியீடுகள்](https://github.com/Azure/azure-dev/releases), [agents beta.23 வெளியீடு](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.23), [agents beta.22 இடம்பெயர்வு](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.22)மற்றும் [evaluations beta.2 வெளியீடு](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-evaluations_1.0.0-beta.2).

**தொகுப்பில் உள்ள `skills` மற்றும் `connections` நீட்டிப்புகள் எவை??**

இவை முக்கியத் தொகுப்புடன் நிறுவப்படுகின்றன; ஆனால் வெவ்வேறு நோக்கங்களுக்குப் பயன்படுகின்றன:

- **`azure.ai.skills`** — ஒரு **திறன் தொகுப்பு** முகவர்களுக்கான மீண்டும் பயன்படுத்தக்கூடிய நடத்தை வழிகாட்டுதல்களை உள்ளடக்குகிறது. வழிமுறைகளை நகலெடுப்பதற்குப் பதிலாக, மதிப்பாய்வு செய்யப்பட்டவற்றை முகவர்களிடையே பகிரவும். திறன் தொகுப்பு தானாகவே ஒரு கருவியைச் செயல்படுத்தவோ தரவுக்கான அணுகலை வழங்கவோ செய்யாது; கருவிகளை இயக்க கருவிப்பெட்டிகளையும் பயன்பாட்டுக் குறியீட்டையும் பயன்படுத்தவும்.
- **`azure.ai.connections`** — ஒரு **இணைப்பு** என்பது, முகவர்களுக்குத் தேவையான வெளிப்புற வளத்துடன் உங்கள் Foundry திட்டத்தை இணைக்கும் நிர்வகிக்கப்படும் இணைப்பாகும்—தரவு மூலம் (எடுத்துக்காட்டாக Azure AI Search), கருவி முனையம் அல்லது வேறு சேவை. இணைப்புகள் மையப்படுத்துவது *எங்கே* மற்றும் *எப்படி* முகவர்கள் தரவை அணுகுகிறார்கள் என்பதையே; இதனால் சான்றுகளும் முனையங்களும் குறியீட்டில் சிதறிக் கிடக்காமல் ஒரே நிர்வகிக்கப்படும் இடத்தில் இருக்கும்.

உங்கள் முதல் முகவரைப் பயன்படுத்த, தொகுப்பிலுள்ள ஒவ்வொரு திறனையும் உள்ளமைக்க வேண்டியதில்லை. முகவர்கள் நடத்தை வழிகாட்டுதல்களைப் பகிரும்போது திறன் தொகுப்புகளையும், வெளிப்புற வளங்களைப் பகிரும்போது இணைப்புகளையும் பயன்படுத்துங்கள்.

### இதனுடன் முகவர் திட்டங்களைத் தொடங்குதல் `azd ai agent init`

இந்த `azd ai agent init` கட்டளை Microsoft Foundry முகவர் திட்டத்திற்கான அடிப்படை அமைப்பை உருவாக்குகிறது. Python 3.13+ மற்றும் தற்போதைய uv-ஐக் கொண்டு இயக்கக்கூடிய குறியீட்டுப் பயன்பாட்டு எடுத்துக்காட்டுக்கு, பின்வருவதைப் பின்பற்றவும்: [GA ஹோஸ்ட் செய்யப்பட்ட முகவர் வழிகாட்டி](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). கீழே உள்ள கட்டளைகள் அதற்குப் பதிலாக **உங்களுடைய** தற்போதைய `azure.yaml` திட்ட வார்ப்புருவைப் பயன்படுத்துவதைக் காட்டுகின்றன; பெயரிடப்பட்ட உள்ளூர் வார்ப்புரு இந்தப் பாடத்தில் வழங்கப்படவில்லை:

```bash
# Initialize a new agent project from a local project template
azd ai agent init --template ./templates/support-agent/azure.yaml

# Initialize and target a specific Foundry project
azd ai agent init --template ./templates/support-agent/azure.yaml --project-id <foundry-project-id>

# Adopt the template into a different directory
azd ai agent init --template ./templates/support-agent/azure.yaml --src ./agents/my-agent
```

**முக்கிய கொடிகள்:**

| கொடி | விளக்கம் |
|------|-------------|
| `-t, --template` | ஒரு `azure.yaml` திட்ட ஆவணத்திற்கான பாதை அல்லது ஆதரிக்கப்படும் GitHub URI |
| `-p, --project-id` | உங்கள் azd சூழலுக்கான Microsoft Foundry திட்டத்தின் ஏற்கெனவே உள்ள ID |
| `-s, --src` | உருவாக்கப்படும் முகவர்களுக்கான மூலக் கோப்பகம் அல்லது திட்டத்தை ஏற்கும்போது இலக்கு கோப்பகம் |
| `--deploy-mode code` | உள்ளூர் கொள்கலனை உருவாக்குவதற்குப் பதிலாக, தொலைநிலை Foundry கட்டமைப்புக்காக மூலக் குறியீட்டைப் பதிவேற்றவும் |
| `--model-deployment` | தொடக்கத்தின்போது பெயரிடப்பட்ட, ஏற்கெனவே உள்ள மாதிரிப் பயன்பாட்டை மீண்டும் பயன்படுத்தவும் |
| `--kind` | ஒரு `hosted`, `prompt`அல்லது முன்னோட்ட `prompt-voice` முகவரைத் தொடங்கவும் |
| `--harness` | இதற்கான விருப்ப இயக்க harness `--kind prompt`; இதற்கு அதன் முன்னோட்டத் தேர்வு தேவை |
| `-e, --environment` | பயன்படுத்த வேண்டிய azd சூழல் |

`--manifest`/`-m` என்பது நீக்கப்படவுள்ள மாற்றுப் பெயர் `--template`/`-t`; கொடியின் பெயரை மாற்றுவது பழைய manifest-ஐ தற்போதைய திட்ட ஆவணமாக மாற்றாது. `--host containerapp` தற்போதைய agent-init கொடி அல்ல. வழக்கமான Container Apps பயன்பாட்டுக்கு, `azd init --template` என வரையறுக்கும் வார்ப்புருவுடன் `host: containerapp`.

சரியாக ஒரு `azure.ai.project` சேவையைக் கொண்டுள்ள ஏற்கெனவே உள்ள திட்டத்தில், `azd ai agent add support-agent --file ./agents/support-agent.yaml` வளங்களை ஒதுக்காமலும் பயன்படுத்தலுக்குக் கொண்டுசெல்லாமலும் நேரடி முகவர் வரையறையைச் சேர்க்கிறது அல்லது புதுப்பிக்கிறது. இயக்கநேரக் கட்டளைகள், மரபுவழி மறைமுக `agent.yaml`/AgentManifest மற்றும் உள்ளமைக்கப்பட்ட சேவை `config:` வரையறைகளை நிராகரிக்கும்; அவற்றை தற்போதைய `azure.ai.agent` சேவைக்கு இடம்பெயர்க்கவும். init ஒரு `cd` அடுத்த படியைக் காட்டினால், இயக்குவதற்கு முன் அதைச் செயல்படுத்தவும் `azd up`: init உங்கள் ஷெல் கோப்பகத்தை மாற்றாது.

**உற்பத்திச் சூழல் உதவிக்குறிப்பு**: பயன்படுத்தவும் `--project-id` ஏற்கெனவே உள்ள Foundry திட்டத்துடன் நேரடியாக இணைக்க; இதனால் தொடக்கத்திலிருந்தே உங்கள் முகவர் குறியீடும் மேக வளங்களும் இணைக்கப்பட்டிருக்கும்.

#### விருப்ப முன்னோட்ட அம்சங்கள்

நிர்வகிக்கப்படும் harness, குரல் மற்றும் நீண்டநேர அழைப்பு ஆகியவை இயல்பாகத் தனித்தனியாக முடக்கப்பட்டுள்ளன. உங்களுக்குத் தேவையான அம்சத்திற்கான சுவிட்சை மட்டும் அமைக்கவும் **ஷெல்/CI செயல்முறைச் சூழலில்**, அல்ல; `azd env set`:

| அம்சம் | செயல்முறைச் சூழல் மாறி |
|---------|------------------------------|
| நிர்வகிக்கப்படும் harness (`init --kind prompt --harness ...`) | `AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` |
| குரல் (`init --kind prompt-voice`) | `AZD_ALPHA_ENABLE_AGENTS_VOICE=true` |
| நீண்டநேர அழைப்பு | `AZD_ALPHA_ENABLE_AGENTS_LONG_RUNNING=true` |

எடுத்துக்காட்டாக, `export AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` ஐ Bash-இலோ `$env:AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS = "true"` ஐ PowerShell-இலோ தொடர்புடைய கட்டளையை இயக்குவதற்கு முன் பயன்படுத்தவும். ஒரு சுவிட்ச் மற்றவற்றை இயக்காது. அனைத்து முன்னோட்டச் சுவிட்சுகளுக்கும் வரம்புகளுக்கும் பார்க்கவும்: [வெளியிடப்பட்ட agents README](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/README.md) .

### முகவர் வாழ்க்கைச் சுழற்சியை நிர்வகித்தல்

தொகுப்பின் `azure.ai.agents` நீட்டிப்பு உள்ளூர் சோதனையையும் பயன்படுத்தப்பட்ட முகவர்களின் செயல்பாடுகளையும் ஆதரிக்கிறது. தரத்தை அளவிட `azure.ai.evaluations` ஐத் தனியாக நிறுவவும்:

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

**வாழ்க்கைச் சுழற்சி ஒரு பார்வையில்:**

| நிலை | கட்டளை | உற்பத்திப் பயன்பாடு |
|-------|---------|----------------|
| உள்ளூர் சோதனை | `azd ai agent run`, பின்னர் `azd ai agent invoke --local "Test prompt"` | பயன்படுத்தலுக்கு முன் கோரிக்கைகளையும் பதில்களையும் ஆய்வு செய்யுங்கள்; Azure மாதிரி அழைப்புகளுக்கு இன்னும் கட்டணம் விதிக்கப்படும் |
| பயன்படுத்தலுக்குக் கொண்டுசெல் | `azd deploy` | குறியீட்டு முறையில், பதிவேற்றிய மூலக் குறியீட்டை Foundry-இல் தொலைநிலையாகக் கட்டமைக்கவும் |
| சோதனை | `azd ai agent invoke` | வெளியீட்டுக்கு முன் பதில்களைச் சரிபார்த்து தாமதத்தை அளவிடவும் |
| பகுப்பாய்வு | `azd ai agent doctor`, `azd ai agent monitor --follow` | அமைப்பைச் சரிபார்த்து/அனுமதிகளையும் முகவர் பதிவுகளையும் நேரடியாகப் பார்க்கவும் |
| ஆய்வு | `azd ai agent endpoint show` | முனைய அங்கீகாரத்தை மதிப்பாய்வு செய்யவும்/உள்ளமைவு; முறிவை ஏற்படுத்தும் மாற்றங்களை முன்கூட்டியே கண்டறியவும் |
| அளவிடு | `azd ai eval init`, `generate`, `run start` | மீண்டும் மீண்டும் இயக்கக்கூடிய மதிப்பீடுகளை வரையறுத்து, பயன்படுத்தி, இயக்கவும் |
| மேம்படுத்து | `azd ai agent optimize --eval <evaluation-name> --optimize-model <optimizer-deployment>` | முகவரை மேம்படுத்த, இணக்கமான மதிப்பீட்டை மீண்டும் பயன்படுத்தவும் |
| மீட்டெடு | `azd ai agent code download` | தணிக்கைக்காகப் பயன்படுத்தப்பட்ட சரியான மூலக் குறியீட்டை மீட்டெடுக்கவும்/முந்தைய நிலைக்குத் திரும்பு |
| ஓய்வுபடுத்து | `azd ai agent delete --force` | முகவரையும் அதன் பதிப்புகளையும் ஒழுங்காக அகற்றவும் |

> இயக்கவும் `azd ai agent --help` உங்கள் நிறுவப்பட்ட பதிப்பில் உள்ள கட்டளைகளைப் பார்க்க. தொகுப்பு GA நிலையில் உள்ளது; தனியாகக் கட்டுப்படுத்தப்படும் முன்னோட்ட அம்சங்கள் இன்னும் தேர்வுசெய்து இயக்க வேண்டியவை. சுத்தப்படுத்துவதற்கு முன், முகவர் நீக்கத்தையும் திட்ட நீக்கத்தையும் வேறுபடுத்திப் பாருங்கள்: `azd down` புதிதாக உருவாக்கப்பட்ட திட்டத்தின் வளக் குழுவை நீக்கும்; ஆனால் மீண்டும் பயன்படுத்தப்பட்ட திட்டத்தின் வளங்களை அப்படியே விடும். பின்பற்றவும் [சுத்தப்படுத்துவதற்கான வழிகாட்டுதலை](../chapter-02-ai-development/microsoft-foundry-integration.md#7-clean-up-deliberately).

`endpoint show` ஹோஸ்ட் செய்யப்பட்ட, prompt மற்றும் குரல் முகவர்களை ஆதரிக்கிறது; ஆனால் முனையப் புதுப்பிப்புகள் ஹோஸ்ட் செய்யப்பட்ட முகவர்களுக்கு மட்டுமே. பணிச்சூழல் முகவர்கள் ஆதரிக்கப்படுவதில்லை. குறியீட்டைப் பதிவிறக்குவதும் மேலுள்ள ஹோஸ்ட் செய்யப்பட்ட முகவர் ஓய்வுபடுத்தல் எடுத்துக்காட்டும், எல்லா முகவர் வகைகளுக்கும் பொருந்தும் பொதுவான செயல்பாடுகள் அல்ல.

#### மதிப்பீட்டு இடம்பெயர்வும் தரச் சரிபார்ப்புகளும்

agents **1.0.0-beta.22 (2026-10-23)**, மரபுவழி `azd ai agent eval` கட்டளைகள், முந்தைய மதிப்பீட்டுப் பணிச்சூழலுக்குப் பதிலாக இடம்பெயர்வு வழிகாட்டுதலை வழங்குகின்றன. பழைய `eval generate --dataset ...` எடுத்துக்காட்டுகளை நகலெடுக்க வேண்டாம்: மதிப்பீடு இப்போது இதன் கீழ் உள்ளது **`azd ai eval`**.

தொடக்கநிலை agent திட்டத்தில், இதைப் பயன்படுத்தி அங்கீகரிக்கவும் `azd auth login`, தேர்ந்தெடுக்கப்பட்ட சூழலை உறுதிப்படுத்தவும்/Foundry திட்டத்தைத் தேர்ந்தெடுத்து, `azure.ai.evaluations`ஐ நிறுவவும். மாதிரி அடிப்படையிலான மதிப்பீட்டுக்கு judge மாதிரி deployment தேவை; உருவாக்கத்திற்கும் உரையாடல் உருவகப்படுத்தலுக்கும் அவற்றுக்கென தனித்தனி மாதிரித் தேர்வுகள் தேவைப்படலாம், மேலும் கூடுதல் கட்டணங்களும் ஏற்படலாம்.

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

GA அறிவிப்பில் உள்ள எடுத்துக்காட்டுக்கு, **தரவுத்தொகுப்பு மற்றும் மதிப்பீட்டாளரை** மற்றும் **Turn** ஆகியவற்றை உருவாக்கத்தின்போது தேர்ந்தெடுக்கவும்; பின்னர் துவக்கத்தின்போது மதிப்பாய்வு செய்யப்பட்ட அந்தச் சொத்துகளையும் judge மாதிரியையும் தேர்ந்தெடுக்கவும். உருவாக்கப்பட்ட சொத்துகள் ஏற்கெனவே பதிவுசெய்யப்பட்டுள்ளன எனக் கருதாமல், அச்சிடப்பட்ட அடுத்த படிகளைப் பின்பற்றவும். புதிய தரவை உருவாக்காமல், ஏற்கெனவே மதிப்பாய்வு செய்யப்பட்ட தரவுத்தொகுப்பையும்/மதிப்பீட்டு விதிமுறையையும் பயன்படுத்தித் துவக்கலாம். மதிப்பீட்டு உள்ளமைவு பொதுவாக `evals/azure.eval.yaml`இல் இருக்கும்; இதை `azure.ai.eval` சேவை `azure.yaml`இல் குறிப்பிடும். விசைகள் **camelCase** (`evaluationLevel`, `maxSamples`, `initializationParameters`, `dataMapping`)இல் இருக்கும்; பழைய snake_case உள்ளமைவு விசைகள் நிராகரிக்கப்படும். குறிப்பிடப்பட்ட உள்ளமைவுக்குள் உள்ள பாதைகள், களஞ்சியத்தின் மூலக் கோப்பகத்தை அடிப்படையாகக் கொள்ளாமல், அந்தக் கோப்பை அடிப்படையாகக் கொண்டு தீர்மானிக்கப்படும்.

உரையாடல் மதிப்பீடுகளுக்கு, **நிலையான** என்பதைத் தேர்ந்தெடுத்தால் agent-ஐ இயக்காமல் நிறைவுற்ற உரையாடல் பதிவுகளுக்கு மதிப்பெண் வழங்கலாம்; அல்லது **உருவகப்படுத்தல்** என்பதைத் தேர்ந்தெடுத்து சூழல் விதைகளிலிருந்து உரையாடல்களை உருவாக்கலாம். உருவகப்படுத்தலுக்கு agent இலக்கு, உருவகப்படுத்தி மாதிரி, மேலும் தனியான judge மாதிரித் தேர்வு ஆகியவை தேவை. தானியக்கமாக இயக்கப்படும் கட்டளைகளுக்கு, `azd ai eval init --help` மற்றும் `azd ai eval generate --help`குறிப்பிட்ட உள்ளீடுகளை வழங்கவும்; உருவாக்க மாதிரியே judge அல்லது உருவகப்படுத்தி மாதிரி என்றும் கருத வேண்டாம்.

CI-க்காக, `azd ai eval run start --help` (`--fail-on`) ஐப் பயன்படுத்தி வெளிப்படையான தரக் கொள்கையை அமைத்து, பூஜ்ஜியமல்லாத host வெளியேற்றக் குறியீட்டை தோல்வியாகக் கருதவும். ஒரு இயக்கம் நிறைவடைந்தது என்பதாலேயே தரத் தேர்வில் வெற்றி பெற்றதாகாது. தோல்வியுற்ற/பிழையடைந்த வரிசைகளையும் கண்டறிதல் தகவல்களையும் மதிப்பாய்வு செய்யவும்; விடுபட்ட அல்லது பொருந்தாத முடிவு எண்ணிக்கைகள் வெற்றிக்கான சான்றல்ல. பதிவுசெய்யப்பட்ட தரவுத்தொகுப்புகள் அவற்றின் சேவை அடையாளத்தையும்/பதிப்பையும் தக்கவைத்துக்கொள்ளும்; `--max-samples` பதிவுசெய்யப்பட்ட தரவுத்தொகுப்பின் துணைத்தொகுப்பைத் தேர்ந்தெடுக்க முடியாது. சிறிய தரவுத்தொகுப்பைத் திட்டமிட்டுப் பதிப்பிடவும் அல்லது ஆதரிக்கப்படும் உள்ளூர் கோப்பு மூலத்தைப் பயன்படுத்தவும்.

```bash
# Example CI policy: at least 90% of all test cases must pass
azd ai eval run start --eval quality --wait --no-prompt --fail-on "pass-rate=0.9"
```

வெற்றி விகித வரம்பு, மொத்த சோதனை நிகழ்வுகளால் வகுக்கப்பட்ட வெற்றியடைந்த சோதனை நிகழ்வுகளின் எண்ணிக்கையைப் பயன்படுத்தும்; தோல்வியுற்ற, பிழையடைந்த, தவிர்க்கப்பட்ட மற்றும் பிற வகையில் வெற்றியடையாத வரிசைகள் அனைத்தும் அதற்கு எதிராகக் கணக்கிடப்படும். தீர்ப்பு கிடைப்பதற்கு முன்பே திரும்பும் `--no-wait`உடன் இந்த வரம்பைப் பயன்படுத்த வேண்டாம்.

#### மேம்படுத்தல் உள்ளமைவு இடம்பெயர்வு

மேம்படுத்தல் இப்போது GA v1 API-ஐப் பயன்படுத்துகிறது. பொருந்தக்கூடிய **turn-நிலை, தரவுத்தொகுப்பை அடிப்படையாகக் கொண்ட** மதிப்பீட்டை புதிய செயல்முறையில் மீண்டும் பயன்படுத்த:

```bash
# Replace placeholders with the evaluation name and optimizer model deployment
azd ai agent optimize --eval-config ./evals/azure.eval.yaml --eval <evaluation-name> --optimize-model <optimizer-deployment>
```

`--eval` மதிப்பீட்டைத் தேர்ந்தெடுக்கிறது; `--eval-config` அதன் உள்ளமைவுக் கோப்பைத் தேர்ந்தெடுக்கிறது (கோப்பில் வரையறுக்கப்பட்ட உள்ளடக்கங்களையும் சேர்த்து). `--config` அதற்குப் பதிலாக **தனித்த மேம்படுத்தல் API கோரிக்கையை** YAML அல்லது JSON வடிவில் ஏற்கிறது. பழைய agent-ஐ `eval.yaml` அல்லது புதிய `azure.eval.yaml` ஐ `--config`க்கு வழங்க வேண்டாம்; மேலும் `--config` ஐயும் `--eval`/`--eval-config`உடன் இணைக்க வேண்டாம். உரையாடல், trace-ஐ அடிப்படையாகக் கொண்ட அல்லது உருவகப்படுத்தல் மதிப்பீடுகள், தரவுத்தொகுப்பை அடிப்படையாகக் கொண்ட மேம்படுத்தல் எளிய வழிமுறைக்கு மாற்றாகப் பயன்படுத்தப்பட முடியாது; அந்தச் சூழல்களுக்கு ஆதரிக்கப்படும் மேம்படுத்தல் கோரிக்கை வடிவத்தைப் பயன்படுத்தவும். வேட்பாளர்களைப் பயன்படுத்துவதற்கு அல்லது deploy செய்வதற்கு முன் மதிப்பாய்வு செய்யவும்.

மதிப்பாய்வு செய்யப்பட்ட வெளியீட்டுக்கான [மதிப்பீடுகள் குறிப்பு](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-evaluations_1.0.0-beta.2/cli/azd/extensions/azure.ai.evaluations/README.md) மற்றும் [மதிப்பாய்வு செய்யப்பட்ட வெளியீட்டுக்கான மேம்படுத்தல் கட்டளை மூலத்தை](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/internal/cmd/optimize.go) சரியான விருப்பங்களுக்குப் பார்க்கவும்.

#### படிக்க மட்டும் கூடிய Hosted-Agent Deployment முன்னோட்டம்

ஏற்கெனவே உள்ள Foundry-உடன் இணைக்கப்பட்ட சூழலுக்காக, ஒருங்கிணைந்த `azure.ai.agent` சேவையின் `kind: hosted`ஆதரிக்கப்படும் உள்ளமைவை deployment செய்வதற்கு முன் ஒப்பிடவும்:

```bash
azd deploy <service-name> --preview --no-prompt
```

இந்த முன்னோட்டம் agent-ஐ deploy செய்யாது. இது முழுமையான உள்கட்டமைப்பு/பாதுகாப்பு வேறுபாட்டு அறிக்கை அல்ல: prompt/குரல்/workflow agents, மரபுவழி உள்ளமைவு அமைப்புகள், மேலும் சில hosted அமைப்புகள் இதன் வரம்புக்கு வெளியே உள்ளன. ஒரு `unknown` முடிவு deployment-க்கான ஒப்புதல் அல்ல. தனித்த `azd ai agent deploy` அல்லது agent `--dry-run` கட்டளை கிடையாது; முக்கிய deployment செயல்முறையைப் பயன்படுத்தவும்.

### மாதிரி சூழல் நெறிமுறை (MCP) உடன் `azd mcp`

AZD-இல் உள்ளமைக்கப்பட்ட MCP server ஆதரவு உள்ளது (ஆல்ஃபா); இதன் மூலம் AI agents மற்றும் கருவிகள் தரப்படுத்தப்பட்ட நெறிமுறை வழியாக உங்கள் Azure வளங்களுடன் தொடர்புகொள்ள முடியும்:

```bash
# Start the MCP server for your project
azd mcp start

# Review current Copilot consent rules for tool execution
azd copilot consent list
```

MCP server, சூழல்கள், சேவைகள் மற்றும் Azure வளங்கள் ஆகிய உங்கள் azd திட்டச் சூழலை AI-ஆற்றலுடன் கூடிய மேம்பாட்டுக் கருவிகளுக்குக் காட்டுகிறது. இதனால்:

- **AI உதவியுடனான deployment**: குறியீட்டு agent-கள் உங்கள் திட்ட நிலையை வினவவும் deployment-களைத் தொடங்கவும் அனுமதிக்கவும்
- **வளங்களைக் கண்டறிதல்**: உங்கள் திட்டம் பயன்படுத்தும் Azure வளங்களை AI கருவிகள் கண்டறிய முடியும்
- **சூழல் மேலாண்மை**: agent-கள் dev,/staging,/production சூழல்களுக்கு இடையே மாறலாம்

### உள்கட்டமைப்பை உருவாக்குதல் `azd infra generate`

உற்பத்தி AI பணிச்சுமைகளுக்கு, தானியங்கி வழங்கலை நம்பியிருப்பதற்குப் பதிலாக Infrastructure as Code-ஐ உருவாக்கி தனிப்பயனாக்கலாம்:

```bash
# Generate supported infrastructure for this project type
azd infra generate
```

ஆதரவு திட்ட/host மற்றும் நிறுவப்பட்ட provider-களைப் பொறுத்தது; இது விருப்பமான Azure வளங்களைத் தலைகீழாகப் பகுப்பாய்வு செய்யும் பொதுவான கட்டளை அல்ல, மேலும் Bicep மற்றும் Terraform இரண்டையும் உருவாக்கும் என்ற உத்தரவாதமும் இல்லை. இயக்கி, `azd infra generate --help` உருவாக்கப்பட்ட வடிவத்தை ஆய்வு செய்யவும். ஆதரிக்கப்படும் இடங்களில், IaC-ஐ வட்டில் எழுதுவது பின்வருவனவற்றைச் செய்ய உதவும்:
- deploy செய்வதற்கு முன் உள்கட்டமைப்பை மதிப்பாய்வு செய்து தணிக்கை செய்தல்
- தனிப்பயன் பாதுகாப்புக் கொள்கைகளைச் சேர்த்தல் (பிணைய விதிகள், தனிப்பட்ட endpoint-கள்)
- ஏற்கெனவே உள்ள IaC மதிப்பாய்வு செயல்முறைகளுடன் ஒருங்கிணைத்தல்
- உள்கட்டமைப்பு மாற்றங்களைப் பயன்பாட்டுக் குறியீட்டிலிருந்து தனியாக பதிப்புக் கட்டுப்பாட்டில் வைத்தல்

### உற்பத்தி வாழ்க்கைச்சுழற்சி Hooks

deployment வாழ்க்கைச்சுழற்சியின் ஒவ்வொரு கட்டத்திலும் தனிப்பயன் தர்க்கத்தைச் சேர்க்க AZD hooks உதவுகின்றன—உற்பத்தி AI பணிச்சுமைகளுக்கு இது முக்கியமானது:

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

**AI பணிச்சுமைகளுக்குப் பரிந்துரைக்கப்படும் production hooks:**

| Hook | பயன்பாட்டு நிலை |
|------|----------|
| `preprovision` | AI மாதிரி திறனுக்கான subscription ஒதுக்கீடுகளைச் சரிபார்த்தல் |
| `postprovision` | தனிப்பட்ட இணைப்பும் தேவையான வள வெளியீடுகளும் இருப்பதைச் சரிபார்த்தல் |
| `predeploy` | AI பாதுகாப்புச் சோதனைகளை இயக்கி, prompt வார்ப்புருக்களைச் சரிபார்த்தல் |
| `postdeploy` | agent பதில்களைச் சோதித்து, மாதிரி இணைப்பைச் சரிபார்த்தல் |

### CI/CD குழாய் உள்ளமைவு

முதலில் திட்டத்தை உள்ளூரில் சரிபார்த்து, வெற்றிகரமான `azd up`இயக்கத்தை நிறைவு செய்யவும். பின்னர் `azd pipeline config` ஐப் பயன்படுத்தி பாதுகாப்பான Azure அங்கீகாரத்துடன் GitHub Actions அல்லது Azure Pipelines-க்கு இணைக்கவும்:

```bash
# Configure CI/CD pipeline (interactive)
azd pipeline config

# Configure with a specific provider
azd pipeline config --provider github
```

இந்தக் கட்டளை:
- குழாய் அடையாளத்தை உருவாக்குகிறது அல்லது உள்ளமைக்கிறது; உருவாக்கப்பட்ட அதன் பங்கு வரம்பை மதிப்பாய்வு செய்யவும்/அனுமதிகள் குறைந்தபட்சத் தேவைக்கேற்ப உள்ளன என ஊகிக்காமல்
- கூட்டமைக்கப்பட்ட நற்சான்றிதழ்களை உள்ளமைக்கிறது (சேமிக்கப்பட்ட இரகசியங்கள் எதுவுமில்லை)
- உங்கள் குழாய் வரையறைக் கோப்பை உருவாக்குகிறது அல்லது புதுப்பிக்கிறது
- உங்கள் CI அமைப்பில் தேவையான சூழல் மாறிகளை அமைக்கிறது/CD அமைப்பில்

#### படிப்படியாக: உங்கள் முதல் GitHub Actions குழாய்

செயல்படும் azd திட்டத்திலிருந்து ஒவ்வொரு push-இலும் தானியங்கிப் deployment செய்வது வரை முழுச் செயல்முறை இதோ.

**1. உங்கள் திட்டம் GitHub-இல் இருப்பதை உறுதிசெய்யவும்**

```bash
git init
git add .
git commit -m "Initial azd project"
gh repo create my-ai-app --private --source=. --push
```

**2. குழாய் உள்ளமைப்பை இயக்கவும்**

```bash
azd pipeline config --provider github
```

azd உரையாடல் வழியாக:
- இலக்கு Azure subscription மற்றும் சூழல் எது எனக் கேட்கும்
- Entra **app registration மற்றும் service principal-ஐ உருவாக்கும்** குழாய்க்காக
- அமைக்கும் **கூட்டமைக்கப்பட்ட நற்சான்றிதழ்களை (OIDC)**—அமைப்பதன் மூலம் GitHub குறுகியகால token-களைக் கொண்டு Azure-இல் அங்கீகரிக்கப்படும்; மேலும் **இரகசியங்கள் எதுவும் சேமிக்கப்படாது**
- தேவையான **மாறிகளை** உங்கள் GitHub களஞ்சியத்தில் push செய்யும் (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`, `AZURE_ENV_NAME`, `AZURE_LOCATION`)

**3. உருவாக்கப்பட்ட workflow-ஐப் புரிந்துகொள்ளவும்**

ஆதரிக்கப்படும் template-க்கு,/ஐ மதிப்பாய்வு செய்யவும் `.github/workflows/azure-dev.yml`. பின்வரும் Foundry எடுத்துக்காட்டு checkout, OIDC உள்நுழைவு மற்றும் இலக்கு சூழல் அமைப்புகளைத் தக்கவைத்துக்கொண்டு, GA bundle மற்றும் evaluations-ஐ runner-இல் நிறுவுகிறது. உங்கள் பயன்பாட்டுக்குத் தேவையான toolchain மற்றும் உள்கட்டமைப்பு provider தேவைகளைச் சேர்க்கவும்; Terraform-க்கு, உருவாக்கப்பட்ட setup, remote-state மற்றும் அங்கீகாரப் படிகளைத் தக்கவைக்கவும். மதிப்பாய்வு செய்யப்பட்ட AZD பதிப்பைத் தேர்ந்தெடுத்து 1.37.0 அல்லது அதற்கு மேலான பதிப்பாக pin செய்யவும்; இந்தத் துணுக்கில் அறிவிப்பில் குறிப்பிடப்பட்ட குறைந்தபட்சப் பதிப்பு பயன்படுத்தப்படுகிறது.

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

மதிப்பீட்டுப் படிக்கு commit செய்யப்பட்ட `evals/azure.eval.yaml`தேவை; அதன் சேவை குறிப்பு `azure.yaml`இல் இருக்க வேண்டும். மேலும் மதிப்பாய்வு செய்யப்பட்ட, இரகசியமற்ற சோதனைச் சொத்துகளும், குறிப்பிடப்பட்ட தரவுத்தொகுப்புகள், மதிப்பீட்டாளர்கள் மற்றும் மாதிரி deployment-களை அணுகும் குழாய் அனுமதியும் தேவை. இந்தப் படியை இயக்குவதற்கு முன் `quality` மதிப்பீட்டை உள்ளமைக்கவும்; உங்கள் திட்டம் அதைப் பயன்படுத்தாவிட்டால் இந்தப் படியையும் evaluations நிறுவலையும் இரண்டையும் நீக்கவும். இயக்கம் நிறைவடைந்தது என்பதாலேயே அது தரத் தேர்வாகாது: இந்த எடுத்துக்காட்டில் அனைத்து நிகழ்வுகளிலும் குறைந்தது 90% வெற்றிபெற வேண்டும்.

ஒவ்வொரு கட்டத்திற்கும் தனியான AZD சூழலையும் பொருத்தமான ஒப்புதல்களையும் பயன்படுத்தவும். concurrency group இந்த workflow-ஐ மட்டுமே வரிசைப்படுத்தும்; அதே agent-ஐப் புதுப்பிக்கும் பிற கருவிகள் அல்லது களஞ்சியங்களை அல்ல. குழாய் அடையாளத்துக்கு தேவையான வள மற்றும் Foundry அனுமதிகளை வழங்கவும்; தேவையான இயக்கநேர நற்சான்றிதழ்களை commit செய்யப்பட்ட உள்ளமைவில் அல்ல, secrets-இல் சேமிக்கவும். பார்க்கவும்: [முழுமையான Foundry CI/CD வழிகாட்டி](https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli) provider-க்குரிய தேவைகளுக்கு.

**4. இது செயல்படுகிறதா எனச் சரிபார்க்கவும்**

```bash
# Push a change to trigger the pipeline
git commit -am "Trigger pipeline" --allow-empty
git push
```

உங்கள் GitHub களஞ்சியத்தில் உள்ள **Actions** தாவலைத் திறந்து workflow இயக்கத்தைப் பார்க்கவும் `azd provision` மற்றும் `azd deploy` தானாகச் செயல்படுவதை உறுதிப்படுத்தவும்.

> **கூட்டமைக்கப்பட்ட நற்சான்றிதழ்கள் ஏன் முக்கியம்:** முந்தைய குழாய்கள் client secret-ஐ GitHub-இல் சேமித்தன. OIDC கூட்டமைக்கப்பட்ட நற்சான்றிதழ்கள் அந்த இரகசியத்தை முழுவதுமாக நீக்குகின்றன—இயக்கநேரத்தில் GitHub குறுகியகால token-ஐக் கோருகிறது; இது மேலும் பாதுகாப்பானது, மேலும் சுழற்சி செய்யவோ கசியவிடவோ வேண்டியதில்லை. இதுவே இயல்புநிலையாக `azd pipeline config` அமைக்கப்படும்.

> **Secrets மற்றும் variables:** உணர்திறனற்ற அடையாளங்கள் (`AZURE_CLIENT_ID`போன்றவை) களஞ்சிய **variables-இல் சேர்க்கப்படும்**. உங்கள் பயன்பாட்டுக்கு உருவாக்க நேரத்தில் உண்மையிலேயே இரகசியம் தேவைப்பட்டால், அதை GitHub **secret** ஆகச் சேர்த்து, `${{ secrets.NAME }}`ஐப் பயன்படுத்திக் குறிப்பிடவும்—ஆனால் இயக்கநேரத்தில் Key Vault + managed identity-ஐ விரும்பிப் பயன்படுத்தவும் (பார்க்கவும் [அத்தியாயம் 3](../chapter-03-configuration/authsecurity.md)).

**குழாய் உள்ளமைவுடன் கூடிய production workflow:**

```bash
# 1. Set up production environment
azd env new production
azd env set AZURE_OPENAI_CAPACITY 100

# 2. Configure the pipeline
azd pipeline config --provider github

# 3. Review the generated trigger, provisioning/deployment steps, and approvals
```

#### படிப்படியாக: Azure DevOps Pipelines

GitHub Actions-ஐவிட Azure DevOps-ஐ விரும்புகிறீர்களா? azd இதை இயல்பாகவே ஆதரிக்கிறது; `azdo` provider-ஐப் பயன்படுத்துகிறது. செயல்முறை ஏறக்குறைய ஒன்றே—azd குழாய் கோப்பை உருவாக்கி, service connection-ஐ அமைத்து, அங்கீகாரத்தை இணைக்கிறது.

**1. Azure DevOps திட்டம் இருப்பதை உறுதிசெய்யவும்**

உங்களுக்கு `https://dev.azure.com/<your-org>`இல் ஒரு நிறுவனம் மற்றும் திட்டம் தேவை. Personal Access Token-ஐ உருவாக்கவும் (PAT) ஐ பின்வரும் **Build (Read & execute)**, **Code (Read & write)**, மற்றும் **Service Connections (Read, query & manage)** வரம்புகளுடன்—azd இதைக் கேட்கும்.

**2. குழாயை உள்ளமைக்கவும்**

```bash
azd pipeline config --provider azdo
```

azd பின்வருவனவற்றைச் செய்யும்:
- உங்கள் Azure DevOps நிறுவனம் மற்றும் திட்டத்தைக் கேட்கும்
- உருவாக்கும் (அல்லது மீண்டும் பயன்படுத்தும்) ஒரு **service connection-ஐ** service principal மூலம் Azure-க்கு
- உள்ளமைக்கும் **workload identity federation-ஐ (OIDC)** சேமிக்கப்பட்ட client secret எதுவும் இல்லாத வகையில்
- குழாய் வரையறையை உள்ளமைக்கும் (பொதுவாக `.azdo/pipelines/azure-dev.yml`) திட்டத்தின் குழாய் template-இலிருந்து

**3. உருவாக்கப்பட்ட குழாயை மதிப்பாய்வு செய்யவும்**

திட்டத்திற்காக உருவாக்கப்பட்ட குழாயைப் பயன்படுத்தவும்; அதில் **Azure service connection மற்றும் AZD அங்கீகாரப் படிகள் இடம்பெற வேண்டும்**. அதிகாரப்பூர்வமான [Azure Pipelines அமைப்பு வழிகாட்டி](https://learn.microsoft.com/azure/developer/azure-developer-cli/pipeline-azure-pipelines) கீழே உள்ள installer துணுக்கைக் காட்டுகிறது; இது **நிறுவல் மட்டுமே**, அங்கீகரிக்கப்பட்டு இயக்கக்கூடிய deployment workflow அல்ல:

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

உங்கள் நிறுவனத்தில் அந்தப் பணி கிடைக்காவிட்டால் AZD Azure DevOps நீட்டிப்பை நிறுவவும். Foundry பணிகளுக்கு, AZD 1.37.0+ என்பதைச் சரிபார்த்து runner-இல் `microsoft.foundry` ஐ நிறுவவும்; மதிப்பீடுகள் தேவைப்படும் போது `azure.ai.evaluations` ஐயும் நிறுவவும். அங்கீகாரம் இல்லாத வெறும் `azd provision`/`azd deploy` shell படிகளை நகலெடுக்க வேண்டாம்: service connection உள்ளமைக்கப்பட்டிருப்பதால் ஒவ்வொரு செயல்முறையும் தானாகவே AZD-இல் உள்நுழைந்துவிடாது. உருவாக்கப்பட்ட template-இன் OIDC உள்நுழைவு மற்றும் அங்கீகரிக்கப்பட்ட பணி சூழலைப் பின்பற்றி, தேர்ந்தெடுக்கப்பட்ட சூழல்/subscription/இடம் ஆகியவற்றை வழங்கவும்.

**4. மாறிகள் எங்கிருந்து வருகின்றன**

azd சூழல் மதிப்புகளை (`AZURE_ENV_NAME`, `AZURE_LOCATION`, `AZURE_SUBSCRIPTION_ID`) ஒரு **variable group-ஆக** Azure DevOps-இல் சேமிக்கிறது; இதனால் குழாய் அவற்றைப் படிக்க முடியும். அவற்றை இங்கு காணவும் திருத்தவும் முடியும்: **Pipelines → Library**.

> **GitHub-ஐப் போலவே OIDC நன்மையும்:** இந்த `azdo` provider-மும் இயல்பாகவே workload identity federation-ஐ அமைக்கிறது; எனவே service connection-இல் client secret சேமிக்கப்படாது—Azure DevOps இயக்கநேரத்தில் குறுகியகால token-ஐப் பரிமாறிக்கொள்கிறது. உங்கள் நிறுவனம் இன்னும் OIDC-ஐப் பயன்படுத்த முடியாவிட்டால் மட்டுமே `--auth-type client-credentials` ஐ வழங்கவும்.

**5. இயக்கவும்**

```bash
git commit -am "Add Azure DevOps pipeline" --allow-empty
git push
```

Azure DevOps-இல் உள்ள **Pipelines** ஐத் திறந்து, இயக்கத்தைப் பார்க்கவும் `azd provision` மற்றும் `azd deploy` இயக்கவும்.

### கூறுகளைச் சேர்த்தல் `azd add`

ஏற்கெனவே உள்ள திட்டத்தில் Azure சேவைகளைப் படிப்படியாகச் சேர்க்கவும்:

```bash
# Add a new service component interactively
azd add
```

உற்பத்தி AI பயன்பாடுகளை விரிவாக்க இது மிகவும் பயனுள்ளதாகும்—எடுத்துக்காட்டாக, ஏற்கெனவே உள்ள deployment-இல் vector search சேவை, புதிய agent endpoint அல்லது கண்காணிப்புக் கூறைச் சேர்ப்பது.

## கூடுதல் வளங்கள்

- **Azure Well-Architected Framework**: [AI பணிச்சுமை வழிகாட்டுதல்](https://learn.microsoft.com/azure/well-architected/ai/)
- **Microsoft Foundry ஆவணங்கள்**: [அதிகாரப்பூர்வ ஆவணங்கள்](https://learn.microsoft.com/azure/ai-studio/)
- **சமூக வார்ப்புருக்கள்**: [Azure Samples](https://github.com/Azure-Samples)
- **Discord சமூகம்**: [#Azure channel](https://discord.gg/microsoft-azure)
- **Azure-க்கான Agent Skills**: [microsoft/skills.sh தளத்தில் github-copilot-for-azure](https://skills.sh/microsoft/github-copilot-for-azure) - Azure AI, Foundry, deployment, செலவு மேம்படுத்தல் மற்றும் கண்டறிதலுக்கான மீண்டும் பயன்படுத்தக்கூடிய agent திறன்கள். உங்கள் editor-இல் நிறுவவும்:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

**அத்தியாய வழிசெலுத்தல்:**
- **📚 பாடநெறி முகப்பு**: [ஆரம்பநிலையினருக்கான AZD](../../README.md)
- **📖 தற்போதைய அத்தியாயம்**: அத்தியாயம் 8 - உற்பத்தி மற்றும் நிறுவன முறைகள்
- **⬅️ முந்தைய அத்தியாயம்**: [அத்தியாயம் 7: சிக்கல் தீர்வு](../chapter-07-troubleshooting/debugging.md)
- **⬅️ இதனுடன் தொடர்புடையவை**: [AI Workshop Lab](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 பாடநெறி நிறைவு**: [AZD For Beginners](../../README.md)

**நினைவில் கொள்ளுங்கள்**: உற்பத்திச் சூழலுக்கான AI பணிச்சுமைகளுக்கு கவனமான திட்டமிடல், கண்காணிப்பு மற்றும் தொடர்ச்சியான மேம்படுத்தல் தேவை. இந்த வடிவங்களுடன் தொடங்கி, உங்கள் குறிப்பிட்ட தேவைகளுக்கு ஏற்ப அவற்றை மாற்றியமைக்கவும்.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->