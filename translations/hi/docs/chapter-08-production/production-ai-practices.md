# AZD के साथ प्रोडक्शन AI वर्कलोड के सर्वोत्तम तरीके

**अध्याय नेविगेशन:**
- **📚 कोर्स होम**: [शुरुआती लोगों के लिए AZD](../../README.md)
- **📖 वर्तमान अध्याय**: अध्याय 8 - प्रोडक्शन और एंटरप्राइज़ पैटर्न
- **⬅️ पिछला अध्याय**: [अध्याय 7: समस्या निवारण](../chapter-07-troubleshooting/debugging.md)
- **⬅️ इससे संबंधित**: [AI वर्कशॉप लैब](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 कोर्स पूरा हुआ**: [शुरुआती लोगों के लिए AZD](../../README.md)

## अवलोकन

यह गाइड Azure Developer CLI का उपयोग करके प्रोडक्शन AI डिज़ाइन पैटर्न समझाती है (AZD)। यह एक डिज़ाइन संदर्भ है, तैनात करने योग्य एप्लिकेशन या प्रोडक्शन प्रमाणन नहीं।

**उदाहरणों की सीमाएँ:** जब तक स्पष्ट रूप से पूर्ण न बताया गया हो, Bicep के अंश किसी बड़े टेम्पलेट के पैरामीटर और संदर्भित संसाधनों को मानकर चलते हैं। इनमें होस्ट इमेज/प्लान, पहचान, रोल असाइनमेंट, DNS, आउटपुट और अन्य आवश्यक एकीकरण शामिल नहीं हैं। YAML सेवा पथ और हुक/टेस्ट स्क्रिप्ट केवल उदाहरण हैं, जिन्हें आपको **अपने एप्लिकेशन में**; बनाना होगा; ये इस कोर्स में शामिल नहीं हैं। आधार के रूप में काम करने वाला AZD नमूना लें, पूरे इन्फ्रास्ट्रक्चर को कंपाइल करें और प्रोडक्शन से पहले अलग-थलग वातावरण में उसका परीक्षण करें।

## जिन प्रमुख चुनौतियों का समाधान किया गया है

प्रोडक्शन से जुड़ी सामान्य चिंताओं में मल्टी-सर्विस तैनाती, पहचान और सीक्रेट प्रबंधन, स्केलिंग, लागत नियंत्रण और मॉनिटरिंग शामिल हैं। यहाँ किसी मापी गई व्यापकता का दावा नहीं किया गया है।

## प्रोडक्शन AI के लिए आर्किटेक्चर पैटर्न

### पैटर्न 1: माइक्रोसर्विसेज़ AI आर्किटेक्चर

**कब उपयोग करें**: कई क्षमताओं वाले जटिल AI एप्लिकेशन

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

### पैटर्न 2: इवेंट-ड्रिवन AI प्रोसेसिंग

**कब उपयोग करें**: बैच प्रोसेसिंग, दस्तावेज़ विश्लेषण, एसिंक वर्कफ़्लो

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

इससे केवल नेमस्पेस के अंश बनते हैं, हब, क्यू, सब्सक्रिप्शन या Function ट्रिगर नहीं। चलने योग्य Function के लिए होस्टिंग प्लान, रनटाइम/स्टोरेज कॉन्फ़िगरेशन, संलग्न पहचान, RBAC और नेटवर्क एक्सेस भी आवश्यक हैं। Key Vault संदर्भ को सीक्रेट पढ़ने की अनुमति चाहिए; एंडपॉइंट URL स्वयं कोई क्रेडेंशियल नहीं है।

## AI एजेंट की सेहत पर विचार

पारंपरिक वेब ऐप खराब होने पर लक्षण परिचित होते हैं: पेज लोड नहीं होता, API त्रुटि देता है या तैनाती विफल हो जाती है। AI-संचालित एप्लिकेशन में ये सभी समस्याएँ हो सकती हैं—लेकिन वे अधिक सूक्ष्म ढंग से भी गलत व्यवहार कर सकते हैं, जिससे स्पष्ट त्रुटि संदेश नहीं मिलते।

यह अनुभाग AI वर्कलोड की मॉनिटरिंग के लिए मानसिक रूपरेखा बनाने में मदद करता है, ताकि कुछ ठीक न लगने पर आपको पता हो कि कहाँ देखना है।

### एजेंट की सेहत पारंपरिक ऐप की सेहत से कैसे अलग है

पारंपरिक ऐप में भी शुद्धता से जुड़ी सूक्ष्म विफलताएँ हो सकती हैं। AI एजेंट में सामान्य उपलब्धता और शुद्धता संबंधी चिंताओं के साथ-साथ प्रतिक्रिया की गुणवत्ता अनिश्चित होती है। एजेंट की सेहत को दो परतों में देखें:

| परत | क्या देखें | कहाँ देखें |
|-------|--------------|---------------|
| **इन्फ्रास्ट्रक्चर की सेहत** | क्या सेवा चल रही है? क्या संसाधन प्रोविज़न किए गए हैं? क्या एंडपॉइंट तक पहुँचा जा सकता है? | `azd monitor`, Azure Portal में संसाधन की सेहत, कंटेनर/ऐप लॉग |
| **व्यवहार की सेहत** | क्या एजेंट सटीक जवाब दे रहा है? क्या जवाब समय पर मिल रहे हैं? क्या मॉडल को सही ढंग से कॉल किया जा रहा है? | Application Insights ट्रेस, मॉडल कॉल लेटेंसी मेट्रिक्स, प्रतिक्रिया गुणवत्ता लॉग |

इन्फ्रास्ट्रक्चर की सेहत परिचित है—यह किसी भी azd ऐप के लिए समान है। व्यवहार की सेहत वह नई परत है, जिसे AI वर्कलोड जोड़ते हैं।

### AI ऐप अपेक्षा के अनुरूप काम न करे तो कहाँ देखें

अगर आपका AI एप्लिकेशन अपेक्षित परिणाम नहीं दे रहा है, तो इस वैचारिक जाँच-सूची का उपयोग करें:

1. **बुनियादी बातों से शुरू करें.** क्या ऐप चल रहा है? क्या यह अपनी निर्भरताओं तक पहुँच सकता है? किसी भी ऐप की तरह `azd monitor` और संसाधन की सेहत जाँचें।
2. **मॉडल कनेक्शन जाँचें.** क्या आपका एप्लिकेशन AI मॉडल को सफलतापूर्वक कॉल कर रहा है? मॉडल कॉल विफल होना या टाइम-आउट होना AI ऐप की समस्याओं का सबसे आम कारण है और यह आपके एप्लिकेशन लॉग में दिखेगा।
3. **इनपुट और ग्राउंडिंग की सुरक्षित जाँच करें.** गलत जवाब रिट्रीवल, निर्देशों, मॉडल की सीमाओं या टूल के निष्पादन के कारण हो सकते हैं। एक्सेस-नियंत्रित और संवेदनशील जानकारी हटाए हुए डायग्नोस्टिक डेटा का उपयोग करें; प्रोडक्शन में बिना भेदभाव के प्रॉम्प्ट/और प्रतिक्रिया लॉगिंग चालू न करें।
4. **प्रतिक्रिया की लेटेंसी पर नज़र रखें.** AI मॉडल कॉल सामान्य API कॉल से धीमी होती हैं। अगर आपका ऐप सुस्त लगता है, तो देखें कि मॉडल की प्रतिक्रिया का समय बढ़ा तो नहीं—यह थ्रॉटलिंग, क्षमता सीमाओं या क्षेत्र-स्तरीय भीड़ का संकेत हो सकता है।
5. **लागत के संकेतों पर नज़र रखें.** टोकन उपयोग या API कॉल में अप्रत्याशित उछाल किसी लूप, गलत तरीके से कॉन्फ़िगर किए गए प्रॉम्प्ट या अत्यधिक रीट्राई का संकेत हो सकता है।

आपको तुरंत ऑब्ज़र्वेबिलिटी टूलिंग में महारत हासिल करने की ज़रूरत नहीं है। मुख्य बात यह है कि AI एप्लिकेशन में व्यवहार की एक अतिरिक्त परत होती है, जिसकी मॉनिटरिंग करनी चाहिए, और azd की अंतर्निहित मॉनिटरिंग (`azd monitor`) दोनों परतों की जाँच शुरू करने में मदद करती है।

---

## सुरक्षा के सर्वोत्तम तरीके

### 1. ज़ीरो-ट्रस्ट सुरक्षा मॉडल

**कार्यान्वयन रणनीति**:
- प्रमाणीकरण के बिना सेवाओं के बीच कोई संचार नहीं
- सभी API कॉल में प्रबंधित पहचान का उपयोग करें
- प्राइवेट एंडपॉइंट के साथ नेटवर्क आइसोलेशन
- न्यूनतम विशेषाधिकार वाले एक्सेस नियंत्रण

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

### 2. सुरक्षित सीक्रेट प्रबंधन

**Key Vault एकीकरण पैटर्न**:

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

रनटाइम पहचान असाइन करें `Key Vault Secrets User` उचित स्कोप पर और उसे होस्ट से संलग्न करें; `enableRbacAuthorization` अकेले इससे कोई एक्सेस नहीं मिलता। OpenAI के लिए प्रबंधित पहचान प्रमाणीकरण को प्राथमिकता दें, `disableLocalAuth: true`।

### 3. नेटवर्क सुरक्षा

**प्राइवेट एंडपॉइंट कॉन्फ़िगरेशन**:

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

प्राइवेट एंडपॉइंट के लिए प्राइवेट DNS ज़ोन ग्रुप भी आवश्यक हैं/VNet लिंक और एप्लिकेशन VNet इंटीग्रेशन। ये सार्वजनिक एक्सेस को अपने-आप ब्लॉक नहीं करते: प्राइवेट कनेक्टिविटी और तैनाती एक्सेस की पुष्टि के बाद AI खाते का सार्वजनिक नेटवर्क एक्सेस स्पष्ट रूप से बंद करें।

## प्रदर्शन और स्केलिंग

### 1. ऑटो-स्केलिंग रणनीतियाँ

**Container Apps ऑटो-स्केलिंग**:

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

### 2. कैशिंग रणनीतियाँ

**AI प्रतिक्रियाओं के लिए Redis कैश**:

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

Azure Cache for Redis Basic/Standard/Premium, [सेवानिवृत्ति की ओर बढ़ रहा है](https://learn.microsoft.com/azure/azure-cache-for-redis/retirement-faq)। नए डिज़ाइन के लिए Azure Managed Redis का उपयोग करें और इस पुराने संसाधन को नई प्रोडक्शन प्रणाली में कॉपी करने के बजाय उसके दस्तावेज़ीकृत SKU, पहचान और TLS कॉन्फ़िगरेशन का पालन करें। कनेक्शन-स्ट्रिंग वाली पंक्ति केवल एक निष्क्रिय प्लेसहोल्डर है, क्रेडेंशियल नहीं। कैश कुंजियों को प्राधिकरण, मॉडल/निर्देशों और रिट्रीवल संस्करण के आधार पर विभाजित करें तथा उनकी समय-सीमा तय करें; केवल क्वेरी पर आधारित साझा कैश से दूसरे उपयोगकर्ता का डेटा उजागर हो सकता है।

### 3. लोड बैलेंसिंग और ट्रैफ़िक प्रबंधन

**WAF के साथ Application Gateway**:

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

यह केवल एक आंशिक गेटवे संसाधन है: वास्तविक तैनाती के लिए गेटवे सबनेट/IP कॉन्फ़िगरेशन, फ़्रंटएंड IP और पोर्ट, TLS लिस्नर/सर्टिफ़िकेट, बैकएंड HTTP सेटिंग/प्रोब, रूटिंग नियम और प्राथमिकताएँ, तथा समीक्षा की गई WAF नीति भी आवश्यक हैं। TLS होस्टनेम/SNI और प्रमाणीकरण, Container App बैकएंड से मेल खाने चाहिए।

## 💰 लागत अनुकूलन

### 1. संसाधनों का सही आकार तय करना

**पर्यावरण-विशिष्ट कॉन्फ़िगरेशन**:

ये नाम **उदाहरण के लिए दिए गए कस्टम-टेम्पलेट इनपुट**, हैं, स्वचालित AZD सेटिंग नहीं। पहले हर एक को `infra/main.parameters.json`/Bicep और होस्ट कॉन्फ़िगरेशन में मैप करें। उदाहरण के लिए, RAG नमूना इनका उपयोग करता है `AZURE_SEARCH_SERVICE_SKU` और `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY`, न कि नीचे दिए गए सामान्य नामों का। Container Apps मेमोरी के लिए वास्तविक संसाधन में समर्थित इकाई, जैसे `1Gi` का उपयोग करें। इन्फ्रास्ट्रक्चर में बदलाव लागू करने के लिए `azd up` या `azd provision`; `azd deploy` अकेले Bicep बदलाव लागू नहीं करता।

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

### 2. लागत की मॉनिटरिंग और बजट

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

उदाहरण वाले प्राप्तकर्ताओं को बदलें और स्कोप/अनुमतियाँ जाँचें। बजट अलर्ट देरी से मिलने वाले बिलिंग डेटा का उपयोग करते हैं और खर्च की सीमा लागू नहीं करते।

### 3. टोकन उपयोग का अनुकूलन

**OpenAI लागत प्रबंधन**:

यह केवल UI प्रीव्यू के लिए वर्ण-आधारित अनुमान है, **न कि** मॉडल की टोकन-सीमा जाँचने वाला वैलिडेटर। प्रोडक्शन कोड में तैनात मॉडल के अनुकूल टोकनाइज़र का उपयोग करें और सिस्टम निर्देशों, टूल स्कीमा, इतिहास तथा आउटपुट बजट को ध्यान में रखें। उपयोगकर्ता का बहुत बड़ा संदेश चुपचाप छोटा करने के बजाय अस्वीकार करें।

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

## मॉनिटरिंग और ऑब्ज़र्वेबिलिटी

### 1. व्यापक Application Insights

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

### 2. AI-विशिष्ट मॉनिटरिंग

**AI मेट्रिक्स के लिए कस्टम डैशबोर्ड**:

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

यह JSON एप्लिकेशन द्वारा परिभाषित एक प्रारूप है, Azure Portal में आयात किया जा सकने वाला डैशबोर्ड स्कीमा नहीं। टोकन/लागत संबंधी क्वेरी के लिए आपके ऐप को ठीक उन्हीं कस्टम मेट्रिक्स को भेजना होगा; AZD इन्हें नहीं बनाता। अपने वास्तविक मॉडल एंडपॉइंट के अनुसार डिपेंडेंसी फ़िल्टर/और स्पैन नामों को अनुकूलित करें।

### 3. हेल्थ चेक और अपटाइम मॉनिटरिंग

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

## आपदा पुनर्प्राप्ति और उच्च उपलब्धता

ऊपर दिया गया परीक्षण पहले से मौजूद App Service `webApp` और Application Insights संसाधन मानकर चलता है। मानक उपलब्धता परीक्षणों का शुल्क लगता है और इनके लिए पहुँच योग्य एंडपॉइंट चाहिए; केवल प्राइवेट ऐप के लिए उपयुक्त प्राइवेट मॉनिटरिंग डिज़ाइन आवश्यक है। URL पिंग परीक्षण अब अप्रचलित हैं; इनके बजाय उपयोग करें [मानक उपलब्धता परीक्षण](https://learn.microsoft.com/azure/azure-monitor/app/availability).

### 1. मल्टी-रीजन तैनाती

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

पर्यावरण चर संसाधनों के स्थान नहीं चुनते। IaC को अलग-अलग क्षेत्रीय होस्ट प्रोविज़न करने चाहिए और हर सेवा को `resourceName` या `azd-service-name` टैग के साथ बाँधना चाहिए। Traffic Manager का उदाहरण **एक अलग App Service टोपोलॉजी** (`primaryAppService`/`secondaryAppService`)है, Container Apps घोषणाओं के लिए रूटिंग नहीं। Container Apps के लिए उचित रूप से कॉन्फ़िगर किया गया बाहरी एंडपॉइंट/फ़्रंट डोर, TLS/कस्टम-डोमेन रूटिंग और हेल्थ प्रोब आवश्यक हैं।

### 2. डेटा बैकअप और पुनर्प्राप्ति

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

केवल वॉल्ट होने से किसी चीज़ का बैकअप नहीं होता। कॉन्फ़िगर करें **वर्कलोड-विशिष्ट, समर्थित नीति और बैकअप इंस्टेंस**, स्रोत की अनुमतियों, रिटेंशन और पुनर्स्थापना परीक्षणों के साथ, इनके उपयोग से [Azure Backup की समर्थन मैट्रिक्स](https://learn.microsoft.com/azure/backup/backup-support-matrix)। होस्ट किए गए Azure OpenAI मॉडल परिनियोजनों के लिए कोई सामान्य Azure Backup नीति नहीं है। इन्फ्रास्ट्रक्चर/और मॉडल परिनियोजन की परिभाषाएँ सोर्स कंट्रोल में रखें; अपलोड किए गए दस्तावेज़ों, एप्लिकेशन डेटा और फ़ाइन-ट्यूनिंग आर्टिफ़ैक्ट का बैकअप हर बैकिंग सेवा की समर्थित बैकअप/और एक्सपोर्ट सुविधाओं से लें। RPO/और RTO स्पष्ट रूप से तय करें और उनका परीक्षण करें।

## DevOps और CI/CD एकीकरण

### 1. GitHub Actions वर्कफ़्लो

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

यह वर्कफ़्लो का **केवल परीक्षण वाला भाग** है और मानता है कि आपने `requirements.txt`, `tests/`और दोनों सुरक्षा स्क्रिप्ट बना ली हैं। प्रमाणीकृत OIDC प्रोविज़निंग/और तैनाती जॉब, [CI/CD पाइपलाइन कॉन्फ़िगरेशन](#cicd-pipeline-configuration)से जोड़ें, जिसमें `needs: test`एक विश्वसनीय पुश/और मैन्युअल ट्रिगर तथा सुरक्षित GitHub वातावरण शामिल हों। क्लाउड क्रेडेंशियल के साथ अविश्वसनीय पुल रिक्वेस्ट को तैनात न करें। नए रनर में कोई स्थानीय AZD वातावरण चुना हुआ नहीं होता; वातावरण/सब्सक्रिप्शन/और स्थान के इनपुट दें तथा `azd auth login`का उपयोग करें, केवल `azure/login`.

### 2. इन्फ्रास्ट्रक्चर वैलिडेशन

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

अपेक्षित परिणाम: ज़ीरो एग्ज़िट कोड और पूर्णता संदेश तभी मिलेगा, जब सभी अपेक्षित प्रकार मौजूद हों और नामित मॉडल डिप्लॉयमेंट प्रोविज़न किया गया हो। यह इन्वेंट्री/और प्रोविज़निंग स्थिति जाँचता है, **न कि** संसाधन की सेहत, सटीक टोपोलॉजी, RBAC, नेटवर्क पहुँच या मॉडल व्यवहार। अपेक्षित प्रकारों को अपने आर्किटेक्चर के अनुसार अनुकूलित करें, फिर अलग से प्रमाणीकृत एप्लिकेशन रेडीनेस परीक्षण करें।

## प्रोडक्शन तत्परता जाँच-सूची

### सुरक्षा ✅
- [ ] सभी सेवाएँ प्रबंधित पहचान का उपयोग करती हैं
- [ ] सीक्रेट Key Vault में संग्रहीत हैं
- [ ] प्राइवेट एंडपॉइंट कॉन्फ़िगर किए गए हैं
- [ ] नेटवर्क सुरक्षा समूह लागू किए गए हैं
- [ ] न्यूनतम विशेषाधिकार के साथ RBAC
- [ ] सार्वजनिक एंडपॉइंट पर WAF सक्षम है

### प्रदर्शन ✅
- [ ] ऑटो-स्केलिंग कॉन्फ़िगर की गई है
- [ ] कैशिंग लागू की गई है
- [ ] लोड बैलेंसिंग सेट अप है
- [ ] स्टैटिक सामग्री के लिए CDN
- [ ] डेटाबेस कनेक्शन पूलिंग
- [ ] टोकन उपयोग का अनुकूलन

### मॉनिटरिंग ✅
- [ ] Application Insights कॉन्फ़िगर किया गया है
- [ ] कस्टम मेट्रिक्स परिभाषित हैं
- [ ] अलर्ट नियम सेट अप हैं
- [ ] डैशबोर्ड बनाया गया है
- [ ] हेल्थ चेक लागू किए गए हैं
- [ ] लॉग रिटेंशन नीतियाँ

### विश्वसनीयता ✅
- [ ] मल्टी-रीजन तैनाती
- [ ] बैकअप और पुनर्प्राप्ति योजना
- [ ] सर्किट ब्रेकर लागू किए गए हैं
- [ ] रीट्राई नीतियाँ कॉन्फ़िगर की गई हैं
- [ ] सुचारू रूप से सीमित सेवा
- [ ] हेल्थ चेक एंडपॉइंट

### लागत प्रबंधन ✅
- [ ] बजट अलर्ट कॉन्फ़िगर किए गए हैं
- [ ] संसाधनों का सही आकार तय किया गया है
- [ ] डेव/और टेस्ट छूट लागू की गई हैं
- [ ] रिज़र्व्ड इंस्टेंस खरीदे गए हैं
- [ ] लागत मॉनिटरिंग डैशबोर्ड
- [ ] नियमित लागत समीक्षाएँ

### अनुपालन ✅
- [ ] डेटा निवास संबंधी आवश्यकताएँ पूरी की गई हैं
- [ ] ऑडिट लॉगिंग सक्षम है
- [ ] अनुपालन नीतियाँ लागू की गई हैं
- [ ] सुरक्षा बेसलाइन लागू की गई हैं
- [ ] नियमित सुरक्षा आकलन
- [ ] इंसिडेंट रिस्पॉन्स योजना

## प्रदर्शन बेंचमार्क

### उदाहरणार्थ प्रोडक्शन लक्ष्य

ये बातचीत और लोड-परीक्षण के लिए उदाहरण SLO हैं, मापे गए बेंचमार्क या गारंटी नहीं। प्रतिक्रिया की लेटेंसी मॉडल पर निर्भर करती है/आउटपुट की लंबाई पर; मासिक टोकन खर्च ट्रैफ़िक और कीमतों पर निर्भर करता है, केवल टोकन की संख्या पर नहीं।

| मेट्रिक | लक्ष्य | मॉनिटरिंग |
|--------|--------|------------|
| **प्रतिक्रिया समय** | < 2 सेकंड | Application Insights |
| **उपलब्धता** | 99.9% | अपटाइम मॉनिटरिंग |
| **त्रुटि दर** | < 0.1% | एप्लिकेशन लॉग |
| **मॉडल खर्च** | < $500/महीना (उदाहरण बजट) | लागत प्रबंधन |
| **एक साथ जुड़े उपयोगकर्ता** | 1000+ | लोड परीक्षण |
| **पुनर्प्राप्ति समय** | < 1 घंटा | आपदा पुनर्प्राप्ति परीक्षण |

### लोड परीक्षण

निम्नलिखित लोड-परीक्षण स्क्रिप्ट के इंटरफ़ेस की रूपरेखा है **जिसे आपको लागू करना होगा**; यह रिपॉज़िटरी इसे उपलब्ध नहीं कराती `scripts/load_test.py`। इसे चलाने से पहले अपने चुने हुए लोड-परीक्षण टूल में अनुरोध पेलोड, प्रमाणीकरण, प्रतिनिधि वर्कलोड, पर्सेंटाइल लेटेंसी/त्रुटि संबंधी जाँचें और खर्च की सीमा निर्धारित करें:

```bash
# Load testing script for AI applications
python scripts/load_test.py \
  --endpoint https://your-ai-app.azurewebsites.net \
  --concurrent-users 100 \
  --duration 300 \
  --ramp-up 60
```

## 🤝 समुदाय की सर्वोत्तम प्रथाएँ

Microsoft Foundry Discord समुदाय की प्रतिक्रिया के आधार पर:

### समुदाय की प्रमुख अनुशंसाएँ:

1. **छोटी शुरुआत करें, धीरे-धीरे विस्तार करें**: बुनियादी SKU से शुरुआत करें और वास्तविक उपयोग के आधार पर विस्तार करें
2. **हर चीज़ की निगरानी करें**: पहले दिन से व्यापक निगरानी स्थापित करें
3. **सुरक्षा स्वचालित करें**: सुसंगत सुरक्षा के लिए infrastructure as code का उपयोग करें
4. **गहन परीक्षण करें**: अपनी पाइपलाइन में AI-विशिष्ट परीक्षण शामिल करें
5. **लागत की योजना बनाएँ**: टोकन उपयोग की निगरानी करें और शुरुआत में ही बजट अलर्ट सेट करें

### बचने योग्य सामान्य गलतियाँ:

- ❌ कोड में API कुंजियाँ हार्डकोड करना
- ❌ उचित निगरानी स्थापित न करना
- ❌ लागत अनुकूलन को अनदेखा करना
- ❌ विफलता परिदृश्यों का परीक्षण न करना
- ❌ स्वास्थ्य जाँच के बिना डिप्लॉय करना

## AZD AI CLI कमांड और एक्सटेंशन

AZD में AI-विशिष्ट कमांड और एक्सटेंशन का बढ़ता संग्रह शामिल है, जो उत्पादन AI वर्कफ़्लो को सरल बनाता है। ये टूल AI वर्कलोड के लिए स्थानीय विकास और उत्पादन डिप्लॉयमेंट के बीच की दूरी कम करते हैं।

> **Foundry GA अपडेट (2026-11-09):** बंडल `microsoft.foundry` पहुँचा **1.0 / सामान्य उपलब्धता** को [5 नवंबर 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)। उपयोग करें **`azd >= 1.37.0`** इस वर्कफ़्लो के लिए। पहले की `azd 1.37.2`, agents beta.23 और evaluations beta.2 की समीक्षा नीचे माइग्रेशन इतिहास के रूप में रखी गई है, न कि वर्तमान बंडल संस्करण के रूप में। यह दस्तावेज़ीकरण/स्रोतों की समीक्षा है, न कि लाइव डिप्लॉयमेंट का सत्यापन या यह दावा कि हर वैकल्पिक एक्सटेंशन, API या प्रीव्यू सुविधा GA है।

### AI के लिए AZD एक्सटेंशन

AZD, AI-विशिष्ट क्षमताएँ जोड़ने के लिए एक्सटेंशन सिस्टम का उपयोग करता है। एक्सटेंशन इंस्टॉल और प्रबंधित करें:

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

**उपलब्ध AI एक्सटेंशन:**

| एक्सटेंशन | उद्देश्य | स्थिति |
|-----------|---------|--------|
| `microsoft.foundry` | नीचे दिए गए सात मुख्य एक्सटेंशन इंस्टॉल करने वाला मेटा-पैकेज; इसका अपना कोई कमांड समूह नहीं है | GA बंडल 1.0 |
| `azure.ai.agents` | `azd ai agent`: एजेंट सेटअप, स्थानीय निष्पादन और संचालन | शामिल; स्वतंत्र रूप से संस्करणित |
| `azure.ai.connections` | `azd ai connection`: प्रोजेक्ट कनेक्शन | शामिल; स्वतंत्र रूप से संस्करणित |
| `azure.ai.inspector` | `azd ai inspector`: स्थानीय Agent Inspector UI | शामिल; स्वतंत्र रूप से संस्करणित |
| `azure.ai.projects` | `azd ai project`: प्रोजेक्ट संसाधन और मॉडल डिप्लॉयमेंट | शामिल; स्वतंत्र रूप से संस्करणित |
| `azure.ai.routines` | `azd ai routine`: शेड्यूल और ट्रिगर | शामिल; स्वतंत्र रूप से संस्करणित |
| `azure.ai.skills` | `azd ai skill`: पुनः उपयोग योग्य व्यवहार संबंधी दिशानिर्देश | शामिल; स्वतंत्र रूप से संस्करणित |
| `azure.ai.toolboxes` | `azd ai toolbox`: संस्करणित टूल संग्रह | शामिल; स्वतंत्र रूप से संस्करणित |
| `azure.ai.evaluations` | मूल्यांकन डेटासेट, मूल्यांकनकर्ता, मूल्यांकन समूह और रन | अलग इंस्टॉलेशन/रिलीज़ |
| `azure.ai.dataset` | डेटासेट पंजीकरण और वर्ज़निंग | अलग इंस्टॉलेशन/रिलीज़ |
| `azure.ai.finetune` | Foundry मॉडल फ़ाइन-ट्यूनिंग | अलग इंस्टॉलेशन/रिलीज़ |
| `azure.ai.models` | Foundry कस्टम मॉडल | अलग इंस्टॉलेशन/रिलीज़ |

इंस्टॉल करना `azure.ai.agents` अलग से अब भी समर्थित है और उसकी निर्भरताएँ इंस्टॉल करता है; GA वर्कफ़्लो के लिए बंडल इस पाठ्यक्रम का डिफ़ॉल्ट है। बंडल का GA होना उसके घटकों की वैकल्पिक सुविधाओं की रिलीज़ स्थिति की व्यापक गारंटी नहीं है। देखें [एक्सटेंशन पैकेजिंग और सत्यापन](https://learn.microsoft.com/azure/foundry/agents/how-to/install-cli-foundry-extensions) और उपयोग से पहले इंस्टॉल किए गए कमांड की सहायता देखें।

> पहले मुख्य CLI को अपग्रेड करें `azd update` से या उपयुक्त [इंस्टॉलेशन/अपडेट विधि से](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd), फिर चलाएँ `azd ext upgrade microsoft.foundry`। आवश्यकतानुसार अलग से इंस्टॉल किए गए evaluations को अपडेट करें `azd ext upgrade azure.ai.evaluations`से। कोई मुख्य `azd upgrade` कमांड नहीं है। उत्पादन ऑटोमेशन में स्वतंत्र रूप से संस्करणित एक्सटेंशन दर्ज करें और उनकी समीक्षा करें; अपग्रेड पुराना कॉन्फ़िगरेशन अपने आप माइग्रेट नहीं करता।

### हाल की रिलीज़ के बदलाव और सुधार

| रिलीज़ | इस पाठ्यक्रम के लिए क्या बदलता है |
|---------|------------------------------|
| `microsoft.foundry` 1.0 GA (2026-11-05) | डिफ़ॉल्ट रूप से सात एक्सटेंशन वाला बंडल उपयोग करें, एजेंट/डिप्लॉयमेंट सेटिंग रखें `azure.yaml`में, Agent Inspector से स्थानीय परीक्षण करें और रिमोट Foundry बिल्ड के लिए कोड अपलोड करें। evaluations अलग से इंस्टॉल करें और CI रनर पर आवश्यक एक्सटेंशन फिर से इंस्टॉल करें। |
| `azd 1.37.0` | स्थिर डिप्लॉयमेंट-प्रीव्यू API जोड़ता है और एक्सटेंशन संपादन से असंबंधित `azure.yaml` सेटिंग के फिर से लिखे जाने की समस्या ठीक करता है। |
| `azd 1.37.1` | एक्सटेंशन के बीच Ctrl+C के प्रसारण को ठीक करता है और रद्दीकरण/टाइमआउट को सामान्य विफलताओं से अलग पहचानता है। |
| `azd 1.37.2` | प्रोविज़निंग सत्यापन बेहतर करता है: गंभीर चेतावनियों का डिफ़ॉल्ट **नहीं**, है, बिना निगरानी वाले रन में पुष्टि के बिना विफलता होती है और रद्दीकरण के बाद प्रोविज़निंग-पश्चात हुक नहीं चलते। यह अल्फ़ा सुविधा सक्षम होने पर Deployment Stacks की डिनाई लिस्ट में अनरिज़ॉल्व्ड वातावरण मानों को भी ठीक करता है। |
| Agents `beta.22` | मूल्यांकन को माइग्रेट करता है `azd ai eval`पर, अनुकूलन को GA v1 API पर बदलता है, बहुवचन आवश्यक करता है `toolboxes`और managed-harness, voice तथा लंबे समय तक चलने वाले प्रीव्यू के ऑप्ट-इन अलग करता है। वातावरण-विशिष्ट मॉडल चयन और toolbox प्रमाणीकरण ठीक करता है। |
| Agents `beta.23` | उपलब्ध कराता है `init --harness`; A2A 0.3 उत्तर आउटपुट, अमान्य prompt-agent पथ/अवसंरचना परतों के बीच मॉड्यूल, सक्रियण-टाइमआउट निदान और बनी रहने वाली डेवलपर RBAC चेतावनियों को ठीक करता है। |
| Evaluations `beta.2` | camelCase मूल्यांकन कॉन्फ़िगरेशन आवश्यक करता है, स्थिर/सिम्युलेटेड वार्तालाप निर्माण और स्पष्ट स्थानीय-फ़ाइल स्रोत जोड़ता है, और डेटासेट पहचान/संस्करण प्रबंधन, गुणवत्ता-गेट गणना तथा विफल रन के निदान को ठीक करता है। |

एजेंट सक्रियण टाइमआउट डिप्लॉयमेंट विफलता **नहीं** सिद्ध करता: दोबारा प्रयास करने से पहले प्रयास किए गए संस्करण और उसकी स्थिति जाँचें। प्रोविज़निंग सफल होने पर भी डेवलपर RBAC चेतावनियाँ रह सकती हैं; उस डेवलपर के रूप में इनवोक करने से पहले अनुपलब्ध पहुँच ठीक करें।

ऊपर की बीटा पंक्तियाँ पहले के सुधारों और माइग्रेशन सीमाओं का वर्णन करती हैं; नए प्रोजेक्ट को उन संस्करणों पर पिन करना आवश्यक नहीं है।

स्रोत: [Foundry GA घोषणा](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/), [AZD रिलीज़](https://github.com/Azure/azure-dev/releases), [agents beta.23 रिलीज़](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.23), [agents beta.22 माइग्रेशन](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.22), और [evaluations beta.2 रिलीज़](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-evaluations_1.0.0-beta.2).

**बंडल में शामिल `skills` और `connections` एक्सटेंशन क्या हैं?**

ये मुख्य बंडल के साथ इंस्टॉल होते हैं, लेकिन इनके उद्देश्य अलग हैं:

- **`azure.ai.skills`** — एक **स्किल** एजेंटों के लिए पुनः उपयोग योग्य व्यवहार संबंधी दिशानिर्देश पैकेज करती है। निर्देशों की प्रतिलिपि बनाने के बजाय समीक्षित निर्देश एजेंटों के बीच साझा करें। स्किल स्वयं कोई टूल लागू नहीं करती या डेटा तक पहुँच नहीं देती; टूल निष्पादन के लिए toolbox और एप्लिकेशन कोड का उपयोग करें।
- **`azure.ai.connections`** — एक **कनेक्शन** आपके Foundry प्रोजेक्ट से एजेंटों के लिए आवश्यक किसी बाहरी संसाधन का प्रबंधित लिंक है—किसी डेटा स्रोत (जैसे Azure AI Search), टूल एंडपॉइंट या अन्य सेवा से। कनेक्शन केंद्रीकृत करते हैं कि *कहाँ* और *कैसे* एजेंट डेटा तक पहुँचते हैं, ताकि क्रेडेंशियल और एंडपॉइंट कोड में बिखरे होने के बजाय एक नियंत्रित स्थान पर रहें।

अपना पहला एजेंट डिप्लॉय करने के लिए बंडल की हर क्षमता कॉन्फ़िगर करना आवश्यक नहीं है। एजेंटों के बीच व्यवहार संबंधी दिशानिर्देश साझा हों तो स्किल और बाहरी संसाधन साझा हों तो कनेक्शन उपयोग करें।

### एजेंट प्रोजेक्ट आरंभ करना `azd ai agent init`

कमांड `azd ai agent init` एक Microsoft Foundry एजेंट प्रोजेक्ट का ढाँचा बनाती है। Python 3.13+ और वर्तमान uv के साथ चलने योग्य कोड-डिप्लॉयमेंट उदाहरण के लिए देखें [GA होस्टेड-एजेंट वॉकथ्रू](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)। इसके बजाय नीचे दिए गए कमांड दिखाते हैं कि **अपने** वर्तमान `azure.yaml` प्रोजेक्ट टेम्पलेट को कैसे अपनाएँ; नामित स्थानीय टेम्पलेट इस पाठ्यक्रम में उपलब्ध नहीं है:

```bash
# Initialize a new agent project from a local project template
azd ai agent init --template ./templates/support-agent/azure.yaml

# Initialize and target a specific Foundry project
azd ai agent init --template ./templates/support-agent/azure.yaml --project-id <foundry-project-id>

# Adopt the template into a different directory
azd ai agent init --template ./templates/support-agent/azure.yaml --src ./agents/my-agent
```

**प्रमुख फ़्लैग:**

| फ़्लैग | विवरण |
|------|-------------|
| `-t, --template` | किसी `azure.yaml` प्रोजेक्ट दस्तावेज़ का पथ या समर्थित GitHub URI |
| `-p, --project-id` | आपके azd वातावरण के लिए मौजूदा Microsoft Foundry Project ID |
| `-s, --src` | जनरेट किए गए एजेंटों की स्रोत डायरेक्टरी, या प्रोजेक्ट अपनाते समय लक्ष्य डायरेक्टरी |
| `--deploy-mode code` | स्थानीय कंटेनर बनाने के बजाय रिमोट Foundry बिल्ड के लिए स्रोत अपलोड करें |
| `--model-deployment` | आरंभीकरण के दौरान नामित मौजूदा मॉडल डिप्लॉयमेंट का पुनः उपयोग करें |
| `--kind` | आरंभ करें `hosted`, `prompt`, या प्रीव्यू `prompt-voice` एजेंट |
| `--harness` | वैकल्पिक निष्पादन हार्नेस `--kind prompt`के लिए; इसका प्रीव्यू ऑप्ट-इन आवश्यक है |
| `-e, --environment` | उपयोग किया जाने वाला azd वातावरण |

`--manifest`/`-m` एक अप्रचलित उपनाम है `--template`/`-t`का; फ़्लैग का नाम बदलने से पुराना मेनिफ़ेस्ट वर्तमान प्रोजेक्ट दस्तावेज़ में नहीं बदलता। `--host containerapp` वर्तमान agent-init फ़्लैग नहीं है। सामान्य Container Apps एप्लिकेशन के लिए उपयोग करें `azd init --template` ऐसे टेम्पलेट के साथ जो घोषित करता हो `host: containerapp`.

ठीक एक सेवा वाले मौजूदा प्रोजेक्ट के लिए `azure.ai.project` , `azd ai agent add support-agent --file ./agents/support-agent.yaml` प्रोविज़न या डिप्लॉय किए बिना प्रत्यक्ष एजेंट परिभाषा जोड़ता या अपडेट करता है। रनटाइम कमांड पुराने अप्रत्यक्ष `agent.yaml`/AgentManifest और नेस्टेड सेवा `config:` परिभाषाओं को अस्वीकार करते हैं; उन्हें वर्तमान `azure.ai.agent` सेवा में माइग्रेट करें। जब init अगला चरण `cd` दिखाए, तो उसे इससे पहले चलाएँ `azd up`: init आपकी शेल डायरेक्टरी नहीं बदलता।

**उत्पादन सुझाव**: उपयोग करें `--project-id` किसी मौजूदा Foundry प्रोजेक्ट से सीधे कनेक्ट करने के लिए, ताकि आपका एजेंट कोड और क्लाउड संसाधन शुरुआत से जुड़े रहें।

#### वैकल्पिक प्रीव्यू सुविधाएँ

Managed harness, voice और लंबे समय तक चलने वाला इनवोकेशन डिफ़ॉल्ट रूप से स्वतंत्र रूप से अक्षम हैं। केवल आवश्यक सुविधा का स्विच सेट करें **शेल/CI प्रक्रिया वातावरण में**, इसके साथ नहीं `azd env set`:

| सुविधा | प्रक्रिया वातावरण चर |
|---------|------------------------------|
| Managed harness (`init --kind prompt --harness ...`) | `AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` |
| Voice (`init --kind prompt-voice`) | `AZD_ALPHA_ENABLE_AGENTS_VOICE=true` |
| लंबे समय तक चलने वाला इनवोकेशन | `AZD_ALPHA_ENABLE_AGENTS_LONG_RUNNING=true` |

उदाहरण के लिए उपयोग करें `export AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` Bash में या `$env:AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS = "true"` PowerShell में, संबंधित कमांड चलाने से पहले। एक स्विच दूसरे स्विच सक्षम नहीं करता। देखें [जारी agents README](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/README.md) सभी प्रीव्यू स्विच और सीमाओं के लिए।

### एजेंट जीवनचक्र का प्रबंधन

बंडल का `azure.ai.agents` एक्सटेंशन स्थानीय परीक्षण और डिप्लॉय किए गए एजेंट के संचालन का समर्थन करता है। इंस्टॉल करें `azure.ai.evaluations` गुणवत्ता मापने के लिए अलग से:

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

**जीवनचक्र एक नज़र में:**

| चरण | कमांड | उत्पादन उपयोग |
|-------|---------|----------------|
| स्थानीय परीक्षण | `azd ai agent run`, फिर `azd ai agent invoke --local "Test prompt"` | डिप्लॉयमेंट से पहले अनुरोध और प्रतिक्रियाएँ जाँचें; Azure मॉडल कॉल पर अब भी शुल्क लगता है |
| डिप्लॉय | `azd deploy` | कोड मोड में, अपलोड किए गए स्रोत को Foundry में दूरस्थ रूप से बिल्ड करें |
| परीक्षण | `azd ai agent invoke` | रिलीज़ से पहले प्रतिक्रियाओं का सत्यापन करें और लेटेंसी मापें |
| निदान | `azd ai agent doctor`, `azd ai agent monitor --follow` | सेटअप जाँचें/अनुमतियाँ जाँचें और एजेंट लॉग स्ट्रीम करें |
| निरीक्षण | `azd ai agent endpoint show` | एंडपॉइंट प्रमाणीकरण की समीक्षा करें/कॉन्फ़िगरेशन की समीक्षा करें; ब्रेकिंग बदलाव जल्दी पहचानें |
| मापन | `azd ai eval init`, `generate`, `run start` | दोहराए जा सकने वाले मूल्यांकन परिभाषित करें, डिप्लॉय करें और चलाएँ |
| सुधार | `azd ai agent optimize --eval <evaluation-name> --optimize-model <optimizer-deployment>` | एजेंट को अनुकूलित करने के लिए संगत मूल्यांकन का पुनः उपयोग करें |
| पुनर्प्राप्ति | `azd ai agent code download` | ऑडिट के लिए सटीक डिप्लॉय किया गया स्रोत प्राप्त करें/रोलबैक |
| सेवानिवृत्ति | `azd ai agent delete --force` | एजेंट और उसके संस्करणों को साफ़-सुथरे ढंग से हटाएँ |

> चलाएँ `azd ai agent --help` अपने इंस्टॉल किए गए संस्करण में कमांड देखने के लिए। बंडल GA है; स्वतंत्र रूप से नियंत्रित प्रीव्यू सुविधाओं के लिए अब भी ऑप्ट-इन आवश्यक है। सफ़ाई से पहले एजेंट हटाने और प्रोजेक्ट हटाने में अंतर समझें: `azd down` नए बनाए गए प्रोजेक्ट का संसाधन समूह हटाता है, लेकिन पुनः उपयोग किए गए प्रोजेक्ट के संसाधन यथावत छोड़ता है। पालन करें [सफ़ाई मार्गदर्शन का](../chapter-02-ai-development/microsoft-foundry-integration.md#7-clean-up-deliberately).

`endpoint show` होस्टेड, प्रॉम्प्ट और वॉइस एजेंटों का समर्थन करता है, लेकिन एंडपॉइंट अपडेट केवल होस्टेड एजेंटों के लिए हैं; वर्कफ़्लो एजेंट समर्थित नहीं हैं। ऊपर दिया गया कोड डाउनलोड और होस्टेड-एजेंट सेवानिवृत्ति उदाहरण हर प्रकार के एजेंट के लिए सामान्य ऑपरेशन नहीं हैं।

#### मूल्यांकन माइग्रेशन और गुणवत्ता जाँच

agents से शुरू होकर **1.0.0-beta.22 (2026-10-23)**, पुराने `azd ai agent eval` कमांड पहले के मूल्यांकन वर्कफ़्लो के बजाय माइग्रेशन मार्गदर्शन देते हैं। पुराने `eval generate --dataset ...` उदाहरण कॉपी न करें: मूल्यांकन अब इसके अंतर्गत है **`azd ai eval`**.

आरंभ किए गए agent project में `azd auth login`से प्रमाणित करें, चुने गए environment की पुष्टि करें/Foundry project, और `azure.ai.evaluations`इंस्टॉल करें। मॉडल-आधारित स्कोरिंग के लिए judge model deployment आवश्यक है; generation और conversation simulation के लिए अपने model चयन की आवश्यकता हो सकती है और अतिरिक्त शुल्क लग सकते हैं।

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

GA घोषणा के उदाहरण के लिए, चुनें **Dataset and evaluator** और **Turn** generation के दौरान, फिर initialization के दौरान उन समीक्षित assets और judge model को चुनें। मुद्रित अगले चरणों का पालन करें; यह न मानें कि generate किए गए assets पहले से पंजीकृत हैं। नया डेटा generate किए बिना, किसी मौजूदा समीक्षित dataset के साथ भी initialization किया जा सकता है/rubric। Evaluation configuration आम तौर पर `evals/azure.eval.yaml`में रहती है, जिसका संदर्भ `azure.ai.eval` सेवा द्वारा `azure.yaml`में दिया जाता है। Keys **camelCase** (`evaluationLevel`, `maxSamples`, `initializationParameters`, `dataMapping`)में होती हैं; पुराने snake_case configuration keys अस्वीकार कर दिए जाते हैं। संदर्भित configuration के भीतर के paths उस file के सापेक्ष resolve होते हैं, repository root के सापेक्ष नहीं।

Conversation evaluations के लिए, चुनें **static** पूरे किए गए transcripts को agent चलाए बिना स्कोर करने के लिए, या **simulation** scenario seeds से conversations generate करने के लिए। Simulation के लिए agent target, simulator model और अलग judge-model चयन आवश्यक हैं। बिना निगरानी वाले commands के लिए, सूचीबद्ध inputs दें `azd ai eval init --help` और `azd ai eval generate --help`; यह न मानें कि generation model ही judge या simulator भी है।

CI के लिए, स्पष्ट quality policy configure करें `azd ai eval run start --help` (`--fail-on`) और nonzero host exit को विफलता मानें। Run पूरा होना अपने-आप में quality pass नहीं है। विफल/या errored rows और diagnostics की समीक्षा करें; नतीजों की संख्या का गायब या असंगत होना सफलता का प्रमाण नहीं है। पंजीकृत datasets अपनी service identity/और version बनाए रखते हैं; `--max-samples` किसी पंजीकृत dataset को subset नहीं कर सकता। जानबूझकर छोटा dataset प्रकाशित करें, या समर्थित local-file source का उपयोग करें।

```bash
# Example CI policy: at least 90% of all test cases must pass
azd ai eval run start --eval quality --wait --no-prompt --fail-on "pass-rate=0.9"
```

Pass-rate gate में पास हुए test cases को कुल test cases से भाग दिया जाता है; विफल, errored, छोड़ी गई और अन्यथा पास न हुई rows इसके विरुद्ध गिनी जाती हैं। Gate को `--no-wait`के साथ न मिलाएँ, जो verdict उपलब्ध होने से पहले लौट आता है।

#### Optimization Configuration Migration

Optimization अब GA v1 API का उपयोग करता है। नए workflow से संगत **turn-level, dataset-backed** evaluation का फिर से उपयोग करने के लिए:

```bash
# Replace placeholders with the evaluation name and optimizer model deployment
azd ai agent optimize --eval-config ./evals/azure.eval.yaml --eval <evaluation-name> --optimize-model <optimizer-deployment>
```

`--eval` एक evaluation चुनता है; `--eval-config` उसकी configuration file चुनता है (जिसमें file-backed definitions भी शामिल हैं). `--config` इसके बजाय **एक standalone optimization API request** को YAML या JSON में लेता है। पुराना agent `eval.yaml` या नया `azure.eval.yaml` इसके साथ `--config`में न दें, और `--config` को `--eval`/`--eval-config`के साथ न मिलाएँ। Conversation, trace-backed या simulation evaluations, dataset-backed optimization shortcut के विकल्प नहीं हैं; उन स्थितियों के लिए समर्थित optimization request format का उपयोग करें। उम्मीदवारों को लागू करने या deploy करने से पहले उनकी समीक्षा करें।

देखें [समीक्षित release के लिए evaluations संदर्भ](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-evaluations_1.0.0-beta.2/cli/azd/extensions/azure.ai.evaluations/README.md) और [समीक्षित release के लिए optimization command source](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/internal/cmd/optimize.go) सटीक विकल्पों के लिए।

#### Read-Only Hosted-Agent Deployment Preview

मौजूदा Foundry-बद्ध environment के लिए, जिसमें एकीकृत `azure.ai.agent` की सेवा `kind: hosted`है, deploy करने से पहले समर्थित configuration की तुलना करें:

```bash
azd deploy <service-name> --preview --no-prompt
```

यह preview agent deploy नहीं करता। यह संपूर्ण infrastructure/security diff नहीं है: prompt/voice/workflow agents, legacy configuration layouts और कुछ hosted settings इसके दायरे से बाहर हैं। `unknown` नतीजे का अर्थ deploy करने की मंज़ूरी नहीं है। कोई standalone `azd ai agent deploy` या agent `--dry-run` command नहीं है; core deployment workflow का उपयोग करें।

### Model Context Protocol (MCP) के साथ `azd mcp`

AZD में अंतर्निहित MCP server समर्थन शामिल है (Alpha)जो AI agents और tools को एक मानकीकृत protocol के ज़रिए आपके Azure संसाधनों के साथ संवाद करने देता है:

```bash
# Start the MCP server for your project
azd mcp start

# Review current Copilot consent rules for tool execution
azd copilot consent list
```

MCP server, AI-संचालित development tools के लिए आपके azd project का context—environments, services और Azure संसाधन—उपलब्ध कराता है। इससे ये काम संभव होते हैं:

- **AI-सहायित deployment**: Coding agents को आपके project की स्थिति पूछने और deployments शुरू करने दें
- **संसाधन खोज**: AI tools पता लगा सकते हैं कि आपका project कौन-से Azure संसाधन इस्तेमाल करता है
- **Environment प्रबंधन**: Agents, dev/staging/और production environments के बीच स्विच कर सकते हैं

### से Infrastructure Generation `azd infra generate`

Production AI workloads के लिए, automatic provisioning पर निर्भर रहने के बजाय Infrastructure as Code generate और customize किया जा सकता है:

```bash
# Generate supported infrastructure for this project type
azd infra generate
```

समर्थन, project/host और installed providers पर निर्भर करता है; यह मनमाने Azure संसाधनों को reverse-engineer करने वाला सामान्य command नहीं है, न ही Bicep और Terraform दोनों generate करने का वादा है। चलाएँ `azd infra generate --help` और generate किए गए format की जाँच करें। जहाँ समर्थित हो, IaC को disk पर लिखने से आप ये कर सकते हैं:
- Deploy करने से पहले infrastructure की समीक्षा और audit करें
- Custom security policies जोड़ें (network rules, private endpoints)
- मौजूदा IaC review प्रक्रियाओं के साथ एकीकृत करें
- Infrastructure में बदलावों को application code से अलग version control में रखें

### Production Lifecycle Hooks

AZD hooks से आप deployment lifecycle के हर चरण में custom logic जोड़ सकते हैं—production AI workflows के लिए यह बहुत महत्वपूर्ण है:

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

**AI workloads के लिए सुझाए गए production hooks:**

| Hook | उपयोग |
|------|----------|
| `preprovision` | AI model capacity के लिए subscription quotas सत्यापित करें |
| `postprovision` | Private connectivity और आवश्यक resource outputs की पुष्टि करें |
| `predeploy` | AI safety tests चलाएँ, prompt templates की पुष्टि करें |
| `postdeploy` | Agent के responses का smoke test करें, model connectivity सत्यापित करें |

### CI/CD Pipeline Configuration

पहले project को locally validate करें और सफल `azd up`पूरा करें। फिर सुरक्षित Azure authentication के साथ इसे GitHub Actions या Azure Pipelines से जोड़ने के लिए `azd pipeline config` का उपयोग करें:

```bash
# Configure CI/CD pipeline (interactive)
azd pipeline config

# Configure with a specific provider
azd pipeline config --provider github
```

यह command:
- Pipeline identity बनाता या configure करता है; उसके बनाए गए role scope/और permissions की समीक्षा करें, least privilege मानकर न चलें
- Federated credentials configure करता है (कोई stored secrets नहीं)
- आपकी pipeline definition file generate या update करता है
- आपके CI/CD system में आवश्यक environment variables सेट करता है

#### चरण-दर-चरण: आपकी पहली GitHub Actions pipeline

काम कर रहे azd project से लेकर हर push पर automated deployments तक का पूरा तरीका यहाँ दिया गया है।

**1. सुनिश्चित करें कि आपका project GitHub पर है**

```bash
git init
git add .
git commit -m "Initial azd project"
gh repo create my-ai-app --private --source=. --push
```

**2. pipeline config चलाएँ**

```bash
azd pipeline config --provider github
```

azd संवादात्मक तरीके से:
- पूछेगा कि किस Azure subscription और environment को लक्ष्य बनाना है
- एक Entra **app registration + service principal** pipeline के लिए बनाएगा
- सेट अप करेगा **federated credentials (OIDC)**—ताकि GitHub छोटे समय तक मान्य tokens से Azure में authenticate करे और **कोई secrets संग्रहीत न हों**
- आवश्यक **variables** आपके GitHub repo में push करेगा (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`, `AZURE_ENV_NAME`, `AZURE_LOCATION`)

**3. Generate किए गए workflow को समझें**

समर्थित template के लिए, configure करें/समीक्षा करें `.github/workflows/azure-dev.yml`। Foundry का निम्न उदाहरण checkout, OIDC sign-in और target environment settings बनाए रखता है, और runner पर GA bundle तथा evaluations इंस्टॉल करता है। अपनी app की toolchain और infrastructure-provider आवश्यकताएँ जोड़ें; Terraform के लिए, उसका generate किया गया setup, remote-state और authentication steps बनाए रखें। समीक्षित AZD version चुनें और उसे 1.37.0 या उससे ऊपर पर pin करें; इस अंश में घोषणा का न्यूनतम version इस्तेमाल किया गया है।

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

Evaluation step के लिए, committed `evals/azure.eval.yaml`, `azure.yaml`में उसका service reference, समीक्षित nonsecret test assets, तथा संदर्भित datasets, evaluators और model deployments तक pipeline की पहुँच आवश्यक है। इस step को सक्षम करने से पहले `quality` evaluation configure करें; यदि आपका project इसका उपयोग नहीं करता, तो step और evaluations installation—दोनों छोड़ दें। केवल run पूरा होना quality gate नहीं है: इस उदाहरण में सभी cases में से कम-से-कम 90% का पास होना आवश्यक है।

हर stage के लिए अलग AZD environment और उचित approvals का उपयोग करें। Concurrency group केवल इसी workflow को क्रमबद्ध करता है, उन अन्य tools या repositories को नहीं जो उसी agent को update कर रहे हों। Pipeline identity को आवश्यक resource और Foundry permissions दें, और ज़रूरी runtime credentials को committed configuration में नहीं, बल्कि secrets में रखें। देखें [पूरा Foundry CI/CD guide](https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli) provider-विशिष्ट आवश्यकताओं के लिए।

**4. जाँचें कि यह काम करता है**

```bash
# Push a change to trigger the pipeline
git commit -am "Trigger pipeline" --allow-empty
git push
```

अपने GitHub repo में **Actions** tab खोलें और workflow run देखें `azd provision` और `azd deploy` स्वचालित रूप से।

> **Federated credentials क्यों महत्वपूर्ण हैं:** पहले के pipelines में client secret को GitHub में संग्रहीत किया जाता था। OIDC federated credentials उस secret को पूरी तरह हटा देते हैं—GitHub runtime पर छोटे समय तक मान्य token का अनुरोध करता है, जो अधिक सुरक्षित है और जिसे rotate करने या लीक होने की चिंता नहीं रहती। यही default है `azd pipeline config` इसे सेट अप करता है।

> **Secrets बनाम variables:** गैर-संवेदनशील identifiers (`AZURE_CLIENT_ID`आदि,) repo **variables**. में जाते हैं। यदि आपकी app को build time पर सचमुच किसी secret की आवश्यकता है, तो उसे GitHub **secret** के रूप में जोड़ें और इसे `${{ secrets.NAME }}`से संदर्भित करें—लेकिन runtime पर Key Vault + managed identity को प्राथमिकता दें (देखें [Chapter 3](../chapter-03-configuration/authsecurity.md)).

**Pipeline config के साथ production workflow:**

```bash
# 1. Set up production environment
azd env new production
azd env set AZURE_OPENAI_CAPACITY 100

# 2. Configure the pipeline
azd pipeline config --provider github

# 3. Review the generated trigger, provisioning/deployment steps, and approvals
```

#### चरण-दर-चरण: Azure DevOps Pipelines

GitHub Actions के बजाय Azure DevOps पसंद है? azd इसका मूल रूप से समर्थन करता है `azdo` provider के साथ। प्रक्रिया लगभग समान है—azd pipeline file generate करता है, service connection बनाता है और authentication जोड़ता है।

**1. सुनिश्चित करें कि आपके पास Azure DevOps project है**

आपको एक organization और एक project चाहिए `https://dev.azure.com/<your-org>`. Personal Access Token generate करें (PAT) इन scopes के साथ: **Build (Read & execute)**, **Code (Read & write)**, और **Service Connections (Read, query & manage)** —azd आपसे यह माँगेगा।

**2. Pipeline configure करें**

```bash
azd pipeline config --provider azdo
```

azd ये काम करेगा:
- आपसे Azure DevOps organization और project पूछेगा
- एक (बनाएगा या फिर से उपयोग करेगा) एक **service connection** सेवा principal का उपयोग करके Azure से
- configure करेगा **workload identity federation (OIDC)** ताकि कोई client secret संग्रहीत न हो
- Pipeline definition configure करेगा (आमतौर पर `.azdo/pipelines/azure-dev.yml`) project के pipeline template से

**3. Generate की गई pipeline की समीक्षा करें**

Project की generate की गई pipeline का उपयोग करें, जिसमें इसके **Azure service connection और AZD authentication steps शामिल हों**. आधिकारिक [Azure Pipelines setup guide](https://learn.microsoft.com/azure/developer/azure-developer-cli/pipeline-azure-pipelines) नीचे installer fragment दिखाता है; यह केवल **installation**, है, चलने योग्य authenticated deployment workflow नहीं:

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

यदि वह task आपके organization में उपलब्ध न हो, तो AZD Azure DevOps extension इंस्टॉल करें। Foundry jobs के लिए AZD 1.37.0+ सत्यापित करें और runner पर `microsoft.foundry` इंस्टॉल करें, साथ ही `azure.ai.evaluations` जब evaluations आवश्यक हों। बिना authentication वाले केवल `azd provision`/`azd deploy` shell steps की नकल न करें: service connection configure होने से AZD में हर process अपने-आप login नहीं हो जाता। Generate किए गए template के OIDC login और authorized task context का पालन करें, और चुना हुआ environment/subscription/और location दें।

**4. Variables कहाँ से आते हैं**

azd environment values को (`AZURE_ENV_NAME`, `AZURE_LOCATION`, `AZURE_SUBSCRIPTION_ID`) Azure DevOps में एक **variable group** के रूप में संग्रहीत करता है, ताकि pipeline उन्हें पढ़ सके। आप उन्हें यहाँ देख और संपादित कर सकते हैं: **Pipelines → Library**.

> **GitHub जैसा ही OIDC लाभ:** यह `azdo` provider भी default रूप से workload identity federation configure करता है, इसलिए service connection में कोई client secret संग्रहीत नहीं होता—Azure DevOps runtime पर छोटे समय तक मान्य token का आदान-प्रदान करता है। `--auth-type client-credentials` केवल तभी दें, जब आपका organization अभी OIDC का उपयोग नहीं कर सकता।

**5. इसे चलाएँ**

```bash
git commit -am "Add Azure DevOps pipeline" --allow-empty
git push
```

Azure DevOps में **Pipelines** खोलें और देखें कि `azd provision` और `azd deploy` चलता है।

### के साथ Components जोड़ना `azd add`

मौजूदा project में Azure सेवाएँ चरणबद्ध रूप से जोड़ें:

```bash
# Add a new service component interactively
azd add
```

यह production AI applications को विस्तार देने में खास तौर पर उपयोगी है—उदाहरण के लिए, किसी मौजूदा deployment में vector search service, नया agent endpoint या monitoring component जोड़ना।

## अतिरिक्त संसाधन

- **Azure Well-Architected Framework**: [AI workload मार्गदर्शन](https://learn.microsoft.com/azure/well-architected/ai/)
- **Microsoft Foundry Documentation**: [आधिकारिक दस्तावेज़](https://learn.microsoft.com/azure/ai-studio/)
- **Community Templates**: [Azure Samples](https://github.com/Azure-Samples)
- **Discord Community**: [#Azure channel](https://discord.gg/microsoft-azure)
- **Agent Skills for Azure**: [microsoft/skills.sh पर github-copilot-for-azure](https://skills.sh/microsoft/github-copilot-for-azure) - Azure AI, Foundry, deployment, cost optimization और diagnostics के लिए पुनः उपयोग किए जा सकने वाले agent skills। अपने editor में इंस्टॉल करें:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

**अध्याय नेविगेशन:**
- **📚 Course Home**: [AZD For Beginners](../../README.md)
- **📖 वर्तमान अध्याय**: Chapter 8 - Production & Enterprise Patterns
- **⬅️ पिछला अध्याय**: [अध्याय 7: समस्या निवारण](../chapter-07-troubleshooting/debugging.md)
- **⬅️ इससे भी संबंधित**: [AI कार्यशाला लैब](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 पाठ्यक्रम पूरा हुआ**: [शुरुआती लोगों के लिए AZD](../../README.md)

**याद रखें**: प्रोडक्शन AI वर्कलोड के लिए सावधानीपूर्वक योजना, निगरानी और निरंतर अनुकूलन की आवश्यकता होती है। इन पैटर्न से शुरुआत करें और उन्हें अपनी विशिष्ट आवश्यकताओं के अनुसार ढालें।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->