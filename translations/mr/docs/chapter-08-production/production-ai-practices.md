# उत्पादनातील AI वर्कलोडसाठी AZD सर्वोत्तम पद्धती

**अध्याय नेव्हिगेशन:**
- **📚 अभ्यासक्रमाचे मुख्यपृष्ठ**: [नवशिक्यांसाठी AZD](../../README.md)
- **📖 सध्याचा अध्याय**: अध्याय 8 - उत्पादन आणि एंटरप्राइझ पॅटर्न
- **⬅मागील अध्याय**: [अध्याय 7: समस्यानिवारण](../chapter-07-troubleshooting/debugging.md)
- **⬅हेही संबंधित**: [AI Workshop Lab](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 अभ्यासक्रम पूर्ण**: [नवशिक्यांसाठी AZD](../../README.md)

## आढावा

हे मार्गदर्शक Azure Developer CLI वापरून उत्पादनासाठी AI डिझाइन पॅटर्न स्पष्ट करते (AZD). हा डिझाइन संदर्भ आहे; तैनात करता येणारे अॅप्लिकेशन किंवा उत्पादन प्रमाणपत्र नाही.

**उदाहरणांची व्याप्ती:** पूर्ण असल्याचे स्पष्टपणे नमूद केले नसल्यास, Bicep तुकड्यांमध्ये समाविष्ट टेम्पलेटमधील पॅरामीटर्स आणि संदर्भित संसाधने गृहीत धरली आहेत. त्यात होस्ट इमेज/प्लॅन, ओळखी, भूमिका असाइनमेंट, DNS, आउटपुट आणि इतर आवश्यक एकत्रीकरण समाविष्ट नाही. YAML सेवा पथ आणि हुक/चाचणी स्क्रिप्ट ही तयार करण्यासाठी दिलेली उदाहरणार्थ फाइल्स आहेत **तुमच्या स्वतःच्या अॅप्लिकेशनमध्ये**; त्या या अभ्यासक्रमात दिलेल्या नाहीत. कार्यरत AZD नमुना आधार म्हणून वापरा, संपूर्ण इन्फ्रास्ट्रक्चर कंपाइल करा आणि उत्पादनात वापरण्यापूर्वी स्वतंत्र वातावरणात त्याची चाचणी घ्या.

## हाताळली जाणारी प्रमुख आव्हाने

उत्पादनातील सामान्य चिंतांमध्ये अनेक सेवांची तैनाती, ओळख आणि गुपितांचे व्यवस्थापन, स्केलिंग, खर्च नियंत्रण आणि मॉनिटरिंग यांचा समावेश होतो. येथे त्यांच्या प्रमाणाबाबत मोजलेला दावा केलेला नाही.

## उत्पादनासाठी आर्किटेक्चर पॅटर्न

### पॅटर्न 1: मायक्रोसर्व्हिसेस AI आर्किटेक्चर

**कधी वापरावे**: अनेक क्षमता असलेली गुंतागुंतीची AI अॅप्लिकेशन्स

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

**AZD अंमलबजावणी**:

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

### पॅटर्न 2: इव्हेंट-चालित AI प्रक्रिया

**कधी वापरावे**: बॅच प्रक्रिया, दस्तऐवज विश्लेषण, असिंक्रोनस वर्कफ्लो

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

यामुळे केवळ नेमस्पेसचे तुकडे तयार होतात; हब, रांगा, सबस्क्रिप्शन किंवा Function ट्रिगर तयार होत नाहीत. कार्यान्वित होणाऱ्या Function साठी होस्टिंग प्लॅन, रनटाइम/स्टोरेज कॉन्फिगरेशन, जोडलेली ओळख, RBAC आणि नेटवर्क प्रवेशही आवश्यक आहे. Key Vault संदर्भाला सिक्रेट वाचण्याची परवानगी आवश्यक आहे; एंडपॉइंट URL स्वतः क्रेडेन्शियल नाही.

## AI एजंटच्या आरोग्याचा विचार

पारंपरिक वेब अॅप बिघडल्यास लक्षणे परिचित असतात: पृष्ठ लोड होत नाही, API त्रुटी दाखवते किंवा तैनाती अयशस्वी होते. AI-चालित अॅप्लिकेशन्समध्येही या सर्व प्रकारे बिघाड होऊ शकतो—पण स्पष्ट त्रुटी संदेश न देता अधिक सूक्ष्म पद्धतीनेही ते चुकीचे वागू शकतात.

AI वर्कलोडचे मॉनिटरिंग करण्यासाठी मानसिक चौकट तयार करण्यात हा विभाग मदत करतो, जेणेकरून काहीतरी चुकीचे वाटल्यास कुठे पाहायचे हे तुम्हाला समजेल.

### पारंपरिक अॅपच्या आरोग्यापेक्षा एजंटचे आरोग्य कसे वेगळे आहे

पारंपरिक अॅप्समध्येही अचूकतेशी संबंधित सूक्ष्म बिघाड होऊ शकतात. AI एजंटमुळे नेहमीच्या उपलब्धता आणि अचूकतेच्या चिंतांमध्ये प्रतिसादाच्या गुणवत्तेतील अनिश्चितता जोडली जाते. एजंटचे आरोग्य दोन स्तरांत पाहा:

| स्तर | कशावर लक्ष ठेवावे | कुठे पाहावे |
|-------|--------------|---------------|
| **इन्फ्रास्ट्रक्चरचे आरोग्य** | सेवा चालू आहे का? संसाधनांची तरतूद झाली आहे का? एंडपॉइंट्सपर्यंत पोहोचता येते का? | `azd monitor`, Azure Portal मधील संसाधन आरोग्य, कंटेनर/अॅप लॉग |
| **वर्तनाचे आरोग्य** | एजंट अचूक प्रतिसाद देत आहे का? प्रतिसाद वेळेत मिळत आहेत का? मॉडेलला योग्य प्रकारे कॉल केले जात आहे का? | Application Insights ट्रेसेस, मॉडेल कॉल विलंब मेट्रिक्स, प्रतिसाद गुणवत्ता लॉग |

इन्फ्रास्ट्रक्चरचे आरोग्य परिचित आहे—ते कोणत्याही azd अॅपसाठी सारखेच असते. AI वर्कलोडमुळे वर्तनाच्या आरोग्याचा नवा स्तर जोडला जातो.

### AI अॅप्स अपेक्षेप्रमाणे वागत नसतील तर कुठे पाहावे

तुमची AI अॅप्लिकेशन अपेक्षित परिणाम देत नसेल, तर ही संकल्पनात्मक तपासणी यादी वापरा:

1. **मूलभूत गोष्टींपासून सुरुवात करा.** अॅप चालू आहे का? ते त्याच्या अवलंबित सेवांपर्यंत पोहोचू शकते का? कोणत्याही अॅपप्रमाणे `azd monitor` आणि संसाधनांचे आरोग्य तपासा.
2. **मॉडेल कनेक्शन तपासा.** तुमची अॅप्लिकेशन AI मॉडेलला यशस्वीपणे कॉल करत आहे का? AI अॅपमधील समस्यांचे सर्वात सामान्य कारण म्हणजे अयशस्वी किंवा वेळमर्यादा संपलेले मॉडेल कॉल; ते तुमच्या अॅप्लिकेशन लॉगमध्ये दिसतील.
3. **इनपुट आणि ग्राउंडिंग सुरक्षितपणे तपासा.** चुकीची उत्तरे रिट्रिव्हल, सूचना, मॉडेलच्या मर्यादा किंवा टूलच्या अंमलबजावणीमुळे येऊ शकतात. प्रवेश-नियंत्रित, संवेदनशील तपशील काढून टाकलेला निदान डेटा वापरा; उत्पादनात सरसकट प्रॉम्प्ट/आणि प्रतिसाद लॉगिंग सुरू करू नका.
4. **प्रतिसाद विलंबाचे पुनरावलोकन करा.** AI मॉडेल कॉल सामान्य API कॉलपेक्षा धीमे असतात. अॅप मंद वाटत असल्यास, मॉडेल प्रतिसाद वेळ वाढला आहे का ते तपासा—यावरून थ्रॉटलिंग, क्षमता मर्यादा किंवा प्रदेश-स्तरीय गर्दी सूचित होऊ शकते.
5. **खर्चाशी संबंधित संकेतांवर लक्ष ठेवा.** टोकन वापर किंवा API कॉलमध्ये अनपेक्षित वाढ झाल्यास लूप, चुकीच्या पद्धतीने कॉन्फिगर केलेला प्रॉम्प्ट किंवा अतिप्रमाणात रीट्राय होत असल्याचे सूचित होऊ शकते.

लगेच निरीक्षण साधनांमध्ये पारंगत होण्याची गरज नाही. मुख्य मुद्दा असा की AI अॅप्लिकेशन्समध्ये मॉनिटर करण्यासाठी वर्तनाचा एक अतिरिक्त स्तर असतो आणि azd चे अंगभूत मॉनिटरिंग (`azd monitor`) दोन्ही स्तरांची तपासणी सुरू करण्यासाठी आधार देते.

---

## सुरक्षा सर्वोत्तम पद्धती

### 1. झिरो-ट्रस्ट सुरक्षा मॉडेल

**अंमलबजावणीची रणनीती**:
- प्रमाणीकरणाशिवाय सेवांमधील संवाद नाही
- सर्व API कॉलमध्ये मॅनेज्ड आयडेंटिटी वापरा
- प्रायव्हेट एंडपॉइंटद्वारे नेटवर्क विलगीकरण
- किमान आवश्यक विशेषाधिकार प्रवेश नियंत्रणे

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

### 2. सुरक्षित सिक्रेट व्यवस्थापन

**Key Vault एकत्रीकरण पॅटर्न**:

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

रनटाइम ओळख नियुक्त करा `Key Vault Secrets User` योग्य व्याप्तीवर आणि ती होस्टला जोडा; `enableRbacAuthorization` यामुळे एकट्याने प्रवेश मिळत नाही. OpenAI मॅनेज्ड आयडेंटिटी प्रमाणीकरणास प्राधान्य द्या `disableLocalAuth: true`. पर्यायी की सिक्रेटचा उपयोग फक्त जाणीवपूर्वक की-सक्षम केलेल्या खात्यासाठीच आहे; तसेच तरतूद करणाऱ्या प्रिन्सिपलला सिक्रेट लिहिण्याची परवानगीही आवश्यक आहे.

### 3. नेटवर्क सुरक्षा

**प्रायव्हेट एंडपॉइंट कॉन्फिगरेशन**:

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

प्रायव्हेट एंडपॉइंटसाठी प्रायव्हेट DNS झोन ग्रुप्सही आवश्यक असतात/VNet लिंक्स आणि अॅप्लिकेशन VNet इंटिग्रेशन. ते आपोआप सार्वजनिक प्रवेश रोखत नाहीत: प्रायव्हेट कनेक्टिव्हिटी आणि तैनातीचा प्रवेश पडताळल्यानंतर AI खात्याचा सार्वजनिक नेटवर्क प्रवेश स्पष्टपणे बंद करा.

## कार्यक्षमता आणि स्केलिंग

### 1. ऑटो-स्केलिंग रणनीती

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

### 2. कॅशिंग रणनीती

**AI प्रतिसादांसाठी Redis कॅशे**:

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

Azure Cache for Redis Basic/Standard/Premium निवृत्तीच्या [मार्गावर आहे](https://learn.microsoft.com/azure/azure-cache-for-redis/retirement-faq). नव्या डिझाइनसाठी Azure Managed Redis आणि त्याचे दस्तऐवजीकरण केलेले SKU, ओळख व TLS कॉन्फिगरेशन वापरा; ही जुनी रिसोर्स कॉन्फिगरेशन नव्या उत्पादन प्रणालीत तशीच कॉपी करू नका. कनेक्शन-स्ट्रिंगची ओळ ही कार्यरत नसलेली जागा भरणारी नोंद आहे, क्रेडेन्शियल नाही. अधिकृतता, मॉडेल/सूचना आणि रिट्रिव्हल आवृत्तीनुसार कॅशे की वेगळ्या ठेवा आणि कालबाह्यता सेट करा; फक्त क्वेरीवर आधारित सामायिक कॅशेमुळे दुसऱ्या वापरकर्त्याचा डेटा उघड होऊ शकतो.

### 3. लोड बॅलन्सिंग आणि ट्रॅफिक व्यवस्थापन

**WAF सह Application Gateway**:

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

हा गेटवे रिसोर्सचा अपूर्ण नमुना आहे: प्रत्यक्ष तैनातीसाठी गेटवे सबनेट/IP कॉन्फिगरेशन, फ्रंटएंड IP आणि पोर्ट, TLS लिसनर्स/प्रमाणपत्रे, बॅकएंड HTTP सेटिंग्ज/प्रोब्स, राउटिंग नियम आणि प्राधान्यक्रम, तसेच पुनरावलोकन केलेले WAF धोरण आवश्यक आहे. TLS होस्टनेम/SNI आणि प्रमाणीकरण हे Container App बॅकएंडशी जुळले पाहिजे.

## 💰 खर्च अनुकूलन

### 1. योग्य आकाराची संसाधने निवडणे

**पर्यावरण-विशिष्ट कॉन्फिगरेशन्स**:

ही नावे **उदाहरणार्थ कस्टम-टेम्पलेट इनपुट्स आहेत**, स्वयंचलित AZD सेटिंग्ज नाहीत. प्रत्येकाचे मॅपिंग आधी `infra/main.parameters.json`/Bicep आणि होस्ट कॉन्फिगरेशनमध्ये करा. उदाहरणार्थ, RAG नमुन्यात `AZURE_SEARCH_SERVICE_SKU` आणि `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY`वापरले आहेत; खालील सर्वसाधारण नावांऐवजी Container Apps मेमरीसाठी प्रत्यक्ष संसाधनात समर्थित एकक, उदाहरणार्थ `1Gi` वापरा. इन्फ्रास्ट्रक्चरमधील बदल लागू करण्यासाठी `azd up` किंवा `azd provision`; `azd deploy` एकट्याने Bicep बदल लागू होत नाहीत.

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

### 2. खर्च मॉनिटरिंग आणि बजेट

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

उदाहरणातील प्राप्तकर्ते बदला आणि व्याप्तीवरील/परवानग्या तपासा. बजेट अलर्टमध्ये बिलिंग डेटा उशिरा येतो आणि ते खर्चाची मर्यादा लागू करत नाहीत.

### 3. टोकन वापराचे अनुकूलन

**OpenAI खर्च व्यवस्थापन**:

हा फक्त UI पूर्वावलोकनासाठीचा अक्षरांवर आधारित अंदाज आहे, **नाही** मॉडेलच्या टोकन मर्यादेची पडताळणी करणारे साधन. उत्पादन कोडमध्ये वापरल्या जाणाऱ्या मॉडेलसाठी योग्य टोकेनायझर वापरणे आणि सिस्टम सूचना, टूल स्कीमा, इतिहास व आउटपुट बजेटचा विचार करणे आवश्यक आहे. वापरकर्त्याचा संदेश शांतपणे कापण्याऐवजी तो मर्यादेपेक्षा मोठा असल्यास नाकारा.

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

## मॉनिटरिंग आणि निरीक्षणक्षमता

### 1. सर्वसमावेशक Application Insights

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

**AI मेट्रिक्ससाठी कस्टम डॅशबोर्ड**:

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

हा JSON अॅप्लिकेशनने परिभाषित केलेला आराखडा आहे; Azure पोर्टलमध्ये आयात करता येणारी डॅशबोर्ड स्कीमा नाही. टोकन/खर्चाच्या क्वेरींसाठी तुमच्या अॅपने नेमके ते कस्टम मेट्रिक्स पाठवणे आवश्यक आहे; ती AZD द्वारे तयार होत नाहीत. तुमच्या प्रत्यक्ष मॉडेल एंडपॉइंटसाठी डिपेंडन्सी फिल्टर्स जुळवा/स्पॅन नावांशी.

### 3. आरोग्य तपासणी आणि अपटाइम मॉनिटरिंग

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

## आपत्ती पुनर्प्राप्ती आणि उच्च उपलब्धता

आधीची चाचणी आधीपासून अस्तित्वात असलेले App Service `webApp` आणि Application Insights रिसोर्स गृहीत धरते. मानक उपलब्धता चाचण्यांसाठी शुल्क आकारले जाते आणि पोहोचता येण्याजोगा एंडपॉइंट आवश्यक असतो; फक्त प्रायव्हेट अॅप्ससाठी योग्य प्रायव्हेट मॉनिटरिंग डिझाइन आवश्यक आहे. URL पिंग चाचण्या कालबाह्य झाल्या आहेत; त्याऐवजी वापरा [मानक उपलब्धता चाचण्या](https://learn.microsoft.com/azure/azure-monitor/app/availability).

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

पर्यावरण चलांमुळे संसाधनांची ठिकाणे निवडली जात नाहीत. IaC ने वेगवेगळ्या प्रदेशांतील होस्टची तरतूद करून प्रत्येक सेवा `resourceName` किंवा `azd-service-name` टॅगने जोडली पाहिजे. Traffic Manager चे उदाहरण ही **स्वतंत्र App Service टोपोलॉजी** (`primaryAppService`/`secondaryAppService`)आहे; Container Apps घोषणांसाठीचे राउटिंग नाही. Container Apps साठी योग्यरित्या कॉन्फिगर केलेला बाह्य एंडपॉइंट/फ्रंट डोअर, TLS/कस्टम-डोमेन राउटिंग आणि हेल्थ प्रोब्स आवश्यक आहेत.

### 2. डेटा बॅकअप आणि पुनर्प्राप्ती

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

केवळ व्हॉल्टमुळे कशाचाही बॅकअप होत नाही. कॉन्फिगर करा **वर्कलोडसाठी विशिष्ट, समर्थित धोरण आणि बॅकअप इन्स्टन्स**, स्रोत परवानग्या, डेटा जतन कालावधी आणि पुनर्संचयित चाचण्या यांचा वापर करून [Azure Backup समर्थन मॅट्रिक्स](https://learn.microsoft.com/azure/backup/backup-support-matrix)नुसार. होस्ट केलेल्या Azure OpenAI मॉडेल तैनातींसाठी सर्वसाधारण Azure Backup धोरण उपलब्ध नाही. इन्फ्रास्ट्रक्चर/मॉडेल तैनातींच्या व्याख्या सोर्स कंट्रोलमध्ये ठेवा; अपलोड केलेले दस्तऐवज, अॅप्लिकेशन डेटा आणि फाइन-ट्यूनिंग आर्टिफॅक्ट्सचा बॅकअप प्रत्येक बॅकिंग सेवेच्या समर्थित बॅकअप/आणि एक्सपोर्ट वैशिष्ट्यांनुसार घ्या. RPO/आणि RTO स्पष्टपणे ठरवून त्यांची चाचणी घ्या.

## DevOps आणि CI/CD एकत्रीकरण

### 1. GitHub Actions वर्कफ्लो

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

हा वर्कफ्लोचा **फक्त चाचणीसाठीचा भाग आहे** आणि तुम्ही `requirements.txt`, `tests/`आणि दोन्ही सुरक्षा स्क्रिप्ट तयार केल्या आहेत असे गृहीत धरतो. प्रमाणीकृत OIDC तरतूद/तैनातीच्या जॉब्स [CI/CD पाइपलाइन कॉन्फिगरेशन](#cicd-pipeline-configuration)सह जोडा `needs: test`, विश्वासार्ह पुश/मॅन्युअल ट्रिगर आणि संरक्षित GitHub वातावरण. क्लाउड क्रेडेन्शियल वापरून अविश्वसनीय पुल-रिक्वेस्ट कोड तैनात करू नका. नव्या रनरमध्ये निवडलेले स्थानिक AZD वातावरण नसते; वातावरण/सबस्क्रिप्शन/आणि स्थान इनपुट द्या आणि वापरा `azd auth login`, फक्त `azure/login`.

### 2. इन्फ्रास्ट्रक्चर पडताळणी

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

अपेक्षित परिणाम: सर्व अपेक्षित प्रकार अस्तित्वात असतील आणि नावाने दिलेली मॉडेल तैनाती उपलब्ध असेल तेव्हाच शून्य एक्झिट कोड आणि पूर्णतेचा संदेश मिळतो. ही तपासणी इन्व्हेंटरी/आणि तरतुदीची स्थिती तपासते, **पण** संसाधनांचे आरोग्य, अचूक टोपोलॉजी, RBAC, नेटवर्क पोहोच किंवा मॉडेलचे वर्तन तपासत नाही. अपेक्षित प्रकार तुमच्या आर्किटेक्चरनुसार बदला; त्यानंतर स्वतंत्र प्रमाणीकृत अॅप्लिकेशन रेडिनेस चाचणी करा.

## उत्पादन तयारी तपासणी यादी

### सुरक्षा ✅
- [ ] सर्व सेवा मॅनेज्ड आयडेंटिटी वापरतात
- [ ] सिक्रेट्स Key Vault मध्ये साठवले आहेत
- [ ] प्रायव्हेट एंडपॉइंट कॉन्फिगर केले आहेत
- [ ] नेटवर्क सुरक्षा गट लागू केले आहेत
- [ ] किमान आवश्यक विशेषाधिकारांसह RBAC
- [ ] सार्वजनिक एंडपॉइंट्सवर WAF सक्षम आहे

### कार्यक्षमता ✅
- [ ] ऑटो-स्केलिंग कॉन्फिगर केले आहे
- [ ] कॅशिंग लागू केले आहे
- [ ] लोड बॅलन्सिंग सेटअप केले आहे
- [ ] स्थिर सामग्रीसाठी CDN
- [ ] डेटाबेस कनेक्शन पूलिंग
- [ ] टोकन वापराचे अनुकूलन

### मॉनिटरिंग ✅
- [ ] Application Insights कॉन्फिगर केले आहे
- [ ] कस्टम मेट्रिक्स निश्चित केले आहेत
- [ ] अलर्टिंग नियम सेटअप केले आहेत
- [ ] डॅशबोर्ड तयार केला आहे
- [ ] आरोग्य तपासण्या लागू केल्या आहेत
- [ ] लॉग जतन धोरणे

### विश्वसनीयता ✅
- [ ] मल्टी-रीजन तैनाती
- [ ] बॅकअप आणि पुनर्प्राप्ती योजना
- [ ] सर्किट ब्रेकर लागू केले आहेत
- [ ] रीट्राय धोरणे कॉन्फिगर केली आहेत
- [ ] सौम्य घसरणीची व्यवस्था
- [ ] आरोग्य तपासणी एंडपॉइंट्स

### खर्च व्यवस्थापन ✅
- [ ] बजेट अलर्ट कॉन्फिगर केले आहेत
- [ ] योग्य आकाराची संसाधने
- [ ] Dev/test सवलती लागू केल्या आहेत
- [ ] रिझर्व्ह्ड इन्स्टन्सेस खरेदी केले आहेत
- [ ] खर्च मॉनिटरिंग डॅशबोर्ड
- [ ] खर्चाचे नियमित पुनरावलोकन

### अनुपालन ✅
- [ ] डेटा रेसिडेन्सीच्या आवश्यकता पूर्ण केल्या आहेत
- [ ] ऑडिट लॉगिंग सक्षम केले आहे
- [ ] अनुपालन धोरणे लागू केली आहेत
- [ ] सुरक्षा बेसलाइन लागू केल्या आहेत
- [ ] नियमित सुरक्षा मूल्यांकन
- [ ] घटना प्रतिसाद योजना

## कार्यक्षमता बेंचमार्क

### उदाहरणार्थ उत्पादन लक्ष्ये

ही चर्चा करून ठरवायची आणि लोड-टेस्ट करायची उदाहरणार्थ SLOs आहेत; मोजलेले बेंचमार्क किंवा हमी नाहीत. प्रतिसाद विलंब मॉडेलच्या/आउटपुटच्या लांबीवर अवलंबून असतो; मासिक टोकन खर्च केवळ टोकन संख्येवर नव्हे, तर ट्रॅफिक आणि किमतींवर अवलंबून असतो.

| मेट्रिक | लक्ष्य | मॉनिटरिंग |
|--------|--------|------------|
| **प्रतिसाद वेळ** | < 2 सेकंद | Application Insights |
| **उपलब्धता** | 99.9% | अपटाइम मॉनिटरिंग |
| **त्रुटी दर** | < 0.1% | अॅप्लिकेशन लॉग |
| **मॉडेल खर्च** | < $500/महिना (उदाहरणार्थ बजेट) | खर्च व्यवस्थापन |
| **एकाच वेळी वापरकर्ते** | 1000+ | 1000+ |
| **पुनर्प्राप्ती वेळ** | < १ तास | आपत्ती पुनर्प्राप्ती चाचण्या |

### लोड चाचणी

लोड-चाचणी स्क्रिप्टसाठी खालील इंटरफेसचा आराखडा दिला आहे **तुम्ही अंमलात आणणे आवश्यक आहे**; हे रिपॉझिटरी पुरवत नाही `scripts/load_test.py`. तुमच्या निवडलेल्या लोड-चाचणी साधनात विनंती पेलोड, प्रमाणीकरण, प्रातिनिधिक वर्कलोड, पर्सेंटाइल लेटन्सी/त्रुटींसाठीच्या पडताळण्या आणि खर्चाची कमाल मर्यादा निश्चित करा; त्यानंतरच ती चालवा:

```bash
# Load testing script for AI applications
python scripts/load_test.py \
  --endpoint https://your-ai-app.azurewebsites.net \
  --concurrent-users 100 \
  --duration 300 \
  --ramp-up 60
```

## 🤝 समुदायातील सर्वोत्तम पद्धती

Microsoft Foundry Discord समुदायाकडून मिळालेल्या अभिप्रायावर आधारित:

### समुदायाच्या प्रमुख शिफारसी:

1. **लहान प्रमाणात सुरुवात करा, हळूहळू वाढवा**: मूलभूत SKU पासून सुरुवात करा आणि प्रत्यक्ष वापरानुसार प्रमाण वाढवा
2. **प्रत्येक गोष्टीवर लक्ष ठेवा**: पहिल्या दिवसापासून सर्वसमावेशक मॉनिटरिंगची व्यवस्था करा
3. **सुरक्षा स्वयंचलित करा**: सुसंगत सुरक्षा राखण्यासाठी इन्फ्रास्ट्रक्चर अ‍ॅज कोड वापरा
4. **कसून चाचणी करा**: तुमच्या पाइपलाइनमध्ये AI-विशिष्ट चाचण्यांचा समावेश करा
5. **खर्चाचे नियोजन करा**: टोकनच्या वापरावर लक्ष ठेवा आणि लवकर बजेट अलर्ट सेट करा

### टाळावयाच्या सामान्य चुका:

- ❌ कोडमध्ये API की हार्डकोड करणे
- ❌ योग्य मॉनिटरिंगची व्यवस्था न करणे
- ❌ खर्च ऑप्टिमायझेशनकडे दुर्लक्ष करणे
- ❌ अपयशाच्या परिस्थितींची चाचणी न करणे
- ❌ हेल्थ चेकशिवाय डिप्लॉय करणे

## AZD AI CLI कमांड्स आणि एक्स्टेंशन्स

AZD मध्ये AI-विशिष्ट कमांड्स आणि एक्स्टेंशन्सचा वाढता संच आहे, जो उत्पादनातील AI वर्कफ्लो सुलभ करतो. ही साधने AI वर्कलोडसाठी स्थानिक विकास आणि उत्पादन डिप्लॉयमेंट यांमधील दरी भरून काढतात.

> **Foundry GA अपडेट (2026-11-09):** हे `microsoft.foundry` बंडल उपलब्ध झाले **1.0 / सर्वसाधारण उपलब्धतेसाठी** रोजी [५ नोव्हेंबर २०२६](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). या वर्कफ्लोसाठी वापरा **`azd >= 1.37.0`** पूर्वीचे `azd 1.37.2`, agents beta.23 आणि evaluations beta.2 यांचे पुनरावलोकन खाली स्थलांतराच्या इतिहासासाठी ठेवले आहे; ते सध्याच्या बंडल आवृत्तीचे वर्णन नाही. हे दस्तऐवजीकरणाचे/स्रोत पुनरावलोकन आहे; प्रत्यक्ष डिप्लॉयमेंटची पडताळणी किंवा प्रत्येक पर्यायी एक्स्टेंशन, API अथवा प्रिव्ह्यू वैशिष्ट्य GA असल्याचा दावा नाही.

### AI साठी AZD एक्स्टेंशन्स

AI-विशिष्ट क्षमता जोडण्यासाठी AZD एक्स्टेंशन प्रणाली वापरते. एक्स्टेंशन्स इन्स्टॉल आणि व्यवस्थापित करण्यासाठी:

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

**उपलब्ध AI एक्स्टेंशन्स:**

| एक्स्टेंशन | उद्देश | स्थिती |
|-----------|---------|--------|
| `microsoft.foundry` | खालील सात मुख्य एक्स्टेंशन्स इन्स्टॉल करणारे मेटा-पॅकेज; याचा स्वतःचा कमांड ग्रुप नाही | GA बंडल 1.0 |
| `azure.ai.agents` | `azd ai agent`: एजंट सेटअप, स्थानिक अंमलबजावणी आणि ऑपरेशन्स | समाविष्ट; स्वतंत्र आवृत्तीकरण |
| `azure.ai.connections` | `azd ai connection`: प्रोजेक्ट कनेक्शन्स | समाविष्ट; स्वतंत्र आवृत्तीकरण |
| `azure.ai.inspector` | `azd ai inspector`: स्थानिक Agent Inspector UI | समाविष्ट; स्वतंत्र आवृत्तीकरण |
| `azure.ai.projects` | `azd ai project`: प्रोजेक्ट संसाधने आणि मॉडेल डिप्लॉयमेंट्स | समाविष्ट; स्वतंत्र आवृत्तीकरण |
| `azure.ai.routines` | `azd ai routine`: वेळापत्रके आणि ट्रिगर्स | समाविष्ट; स्वतंत्र आवृत्तीकरण |
| `azure.ai.skills` | `azd ai skill`: पुन्हा वापरता येण्याजोगी वर्तनविषयक मार्गदर्शक तत्त्वे | समाविष्ट; स्वतंत्र आवृत्तीकरण |
| `azure.ai.toolboxes` | `azd ai toolbox`: आवृत्तीबद्ध टूल कलेक्शन्स | समाविष्ट; स्वतंत्र आवृत्तीकरण |
| `azure.ai.evaluations` | मूल्यांकन डेटासेट्स, evaluators, eval groups आणि runs | स्वतंत्र इन्स्टॉलेशन/रिलीज |
| `azure.ai.dataset` | डेटासेट नोंदणी आणि आवृत्तीकरण | स्वतंत्र इन्स्टॉलेशन/रिलीज |
| `azure.ai.finetune` | Foundry मॉडेल फाइन-ट्यूनिंग | स्वतंत्र इन्स्टॉलेशन/रिलीज |
| `azure.ai.models` | Foundry कस्टम मॉडेल्स | स्वतंत्र इन्स्टॉलेशन/रिलीज |

इन्स्टॉल करणे `azure.ai.agents` स्वतंत्रपणे करणे अजूनही समर्थित आहे आणि त्याच्या अवलंबित्वांसह इन्स्टॉल होते; GA वर्कफ्लोसाठी या कोर्समध्ये बंडल हे डीफॉल्ट आहे. बंडलचे GA असणे म्हणजे त्यातील घटकांच्या पर्यायी वैशिष्ट्यांना सरसकट रिलीज-स्थितीची हमी मिळते असे नाही. पहा [एक्स्टेंशनचे पॅकेजिंग आणि पडताळणी](https://learn.microsoft.com/azure/foundry/agents/how-to/install-cli-foundry-extensions) आणि वापरण्यापूर्वी इन्स्टॉल केलेल्या कमांडची मदत तपासा.

> प्रथम मुख्य CLI अपग्रेड करा `azd update` किंवा योग्य [इन्स्टॉलेशन/अपडेट पद्धत](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd), त्यानंतर चालवा `azd ext upgrade microsoft.foundry`. स्वतंत्रपणे इन्स्टॉल केलेले evaluations आवश्यकतेनुसार अपडेट करा `azd ext upgrade azure.ai.evaluations`. मुख्य `azd upgrade` कमांड नाही. उत्पादन ऑटोमेशनमध्ये स्वतंत्र आवृत्तीकरण असलेल्या एक्स्टेंशन्सची नोंद ठेवा आणि त्यांचे पुनरावलोकन करा; अपग्रेड केल्याने जुने कॉन्फिगरेशन आपोआप स्थलांतरित होत नाही.

### अलीकडील रिलीज बदल आणि दुरुस्त्या

| रिलीज | या कोर्ससाठी काय बदलते |
|---------|------------------------------|
| `microsoft.foundry` 1.0 GA (2026-11-05) | सात-एक्स्टेंशन बंडल डीफॉल्ट म्हणून वापरा, agent/डिप्लॉयमेंट सेटिंग्ज येथे ठेवा `azure.yaml`, Agent Inspector वापरून स्थानिक चाचणी करा आणि रिमोट Foundry बिल्डसाठी कोड अपलोड करा. evaluations स्वतंत्रपणे इन्स्टॉल करा आणि CI रनर्सवर आवश्यक एक्स्टेंशन्स पुन्हा इन्स्टॉल करा. |
| `azd 1.37.0` | स्थिर deployment-preview APIs जोडते आणि एक्स्टेंशनमधील बदलांमुळे असंबंधित `azure.yaml` सेटिंग्ज पुन्हा लिहिल्या जाण्याची समस्या दुरुस्त करते. |
| `azd 1.37.1` | एक्स्टेंशन्समध्ये Ctrl+C सिग्नल पुढे पाठवण्याची समस्या दुरुस्त करते आणि रद्द होण्याच्या/टाइमआउट्सना सर्वसाधारण अपयशांपासून वेगळे ओळखते. |
| `azd 1.37.2` | प्रोव्हिजनिंग पडताळणी सुधारते: गंभीर चेतावण्यांसाठी डीफॉल्ट **नाही**, असते; पुष्टी न मिळाल्यास अनअटेंडेड रन अयशस्वी होतात आणि रद्द केल्यावर प्रोव्हिजननंतरचे hooks वगळले जातात. Deployment Stacks deny lists मधील न सुटलेली environment values यांची समस्याही दुरुस्त करते; हे alpha वैशिष्ट्य सक्षम असताना लागू होते. |
| Agents `beta.22` | मूल्यांकनाचे स्थलांतर `azd ai eval`मध्ये करते, ऑप्टिमायझेशन GA v1 API वर बदलते, बहुवचन `toolboxes`आवश्यक करते आणि managed-harness, voice व दीर्घकाळ चालणाऱ्या preview opt-ins वेगळे करते. environment-विशिष्ट मॉडेल निवड आणि toolbox प्रमाणीकरणाच्या समस्या दुरुस्त करते. |
| Agents `beta.23` | उपलब्ध करते `init --harness`; A2A 0.3 answer output, अवैध prompt-agent paths/इन्फ्रास्ट्रक्चरच्या स्तरांमधील मॉड्यूल्स, activation-timeout निदान आणि कायम राहिलेल्या developer RBAC चेतावण्यांच्या समस्या दुरुस्त करते. |
| Evaluations `beta.2` | camelCase मूल्यांकन कॉन्फिगरेशन आवश्यक करते, स्थिर/simulated conversation लेखन आणि स्पष्ट स्थानिक-फाइल स्रोत जोडते; तसेच डेटासेटची ओळख/आवृत्ती हाताळणी, quality-gate मोजणी आणि अपयशी रनचे निदान दुरुस्त करते. |

एजंट activation timeout मुळे **असे** सिद्ध होत नाही की डिप्लॉयमेंट अयशस्वी झाले: पुन्हा प्रयत्न करण्यापूर्वी प्रयत्न केलेली आवृत्ती आणि तिची स्थिती तपासा. प्रोव्हिजनिंग यशस्वी झाले तरी developer RBAC चेतावण्या कायम राहू शकतात; त्या developer म्हणून वापरण्यापूर्वी गहाळ प्रवेश-अधिकार दुरुस्त करा.

वरील beta नोंदी आधीच्या दुरुस्त्या आणि स्थलांतराच्या मर्यादा दर्शवतात; नवीन प्रोजेक्ट्सना त्या आवृत्त्यांवरच स्थिर ठेवण्याची गरज दर्शवत नाहीत.

स्रोत: [Foundry GA घोषणा](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/), [AZD रिलीजेस](https://github.com/Azure/azure-dev/releases), [agents beta.23 रिलीज](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.23), [agents beta.22 स्थलांतर](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.22), आणि [evaluations beta.2 रिलीज](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-evaluations_1.0.0-beta.2).

**बंडलमधील `skills` आणि `connections` एक्स्टेंशन्स काय आहेत?**

ही मुख्य बंडलसोबत इन्स्टॉल होतात, पण त्यांचे उपयोग वेगवेगळे आहेत:

- **`azure.ai.skills`** — एक **skill** एजंटसाठी पुन्हा वापरता येण्याजोगी वर्तनविषयक मार्गदर्शक तत्त्वे एकत्र पॅकेज करते. तपासलेल्या सूचना कॉपी करण्याऐवजी अनेक एजंटमध्ये शेअर करा. skill स्वतःहून टूलची अंमलबजावणी करत नाही किंवा डेटाचा प्रवेश देत नाही; टूल्स चालवण्यासाठी toolboxes आणि अॅप्लिकेशन कोड वापरा.
- **`azure.ai.connections`** — एक **connection** म्हणजे तुमच्या Foundry प्रोजेक्टमधून एजंटना आवश्यक असलेल्या बाह्य संसाधनाशी जोडणारा व्यवस्थापित दुवा—डेटा स्रोत (उदाहरणार्थ Azure AI Search), टूल एंडपॉइंट किंवा अन्य सेवा. Connections एकाच ठिकाणी केंद्रीकृत करतात *कोठून* आणि *कशा प्रकारे* एजंट डेटा वापरतात, त्यामुळे क्रेडेन्शियल्स आणि एंडपॉइंट्स कोडमध्ये विखुरलेले न राहता एका नियंत्रित ठिकाणी राहतात.

तुमचा पहिला एजंट डिप्लॉय करण्यासाठी बंडलमधील प्रत्येक क्षमता कॉन्फिगर करण्याची गरज नाही. अनेक एजंटमध्ये वर्तनविषयक मार्गदर्शक तत्त्वे शेअर करायची असतील तेव्हा skills वापरा; बाह्य संसाधने शेअर करायची असतील तेव्हा connections वापरा.

### याच्या साहाय्याने Agent Projects सुरू करणे `azd ai agent init`

ही `azd ai agent init` कमांड Microsoft Foundry agent project चा प्रारंभिक आराखडा तयार करते. Python 3.13+ आणि सध्याच्या uv सह चालणाऱ्या कोड-डिप्लॉयमेंट उदाहरणासाठी [GA hosted-agent मार्गदर्शक](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)पहा. त्याऐवजी, खालील कमांड्स वापरून **तुमचा स्वतःचा** सध्याचा `azure.yaml` प्रोजेक्ट टेम्पलेट स्वीकारता येतो; येथे नमूद केलेला स्थानिक टेम्पलेट या कोर्ससोबत दिलेला नाही:

```bash
# Initialize a new agent project from a local project template
azd ai agent init --template ./templates/support-agent/azure.yaml

# Initialize and target a specific Foundry project
azd ai agent init --template ./templates/support-agent/azure.yaml --project-id <foundry-project-id>

# Adopt the template into a different directory
azd ai agent init --template ./templates/support-agent/azure.yaml --src ./agents/my-agent
```

**महत्त्वाचे फ्लॅग्स:**

| फ्लॅग | वर्णन |
|------|-------------|
| `-t, --template` | यासाठीचा पथ किंवा समर्थित GitHub URI `azure.yaml` प्रोजेक्ट दस्तऐवज |
| `-p, --project-id` | तुमच्या azd environment साठीचा विद्यमान Microsoft Foundry Project ID |
| `-s, --src` | तयार केलेल्या agents साठीचा स्रोत डिरेक्टरी, किंवा प्रोजेक्ट स्वीकारताना लक्ष्य डिरेक्टरी |
| `--deploy-mode code` | स्थानिक कंटेनर बिल्ड करण्याऐवजी रिमोट Foundry बिल्डसाठी स्रोत अपलोड करा |
| `--model-deployment` | इनिशियलायझेशनदरम्यान नावाने ओळखलेले विद्यमान मॉडेल डिप्लॉयमेंट पुन्हा वापरा |
| `--kind` | एक `hosted`, `prompt`किंवा preview `prompt-voice` agent |
| `--harness` | यासाठीचा पर्यायी execution harness `--kind prompt`; यासाठी त्याचा preview opt-in आवश्यक आहे |
| `-e, --environment` | वापरायचे azd environment |

`--manifest`/`-m` हे `--template`/`-t`चे कालबाह्य alias आहे; फ्लॅगचे नाव बदलल्याने जुना manifest सध्याच्या प्रोजेक्ट दस्तऐवजात रूपांतरित होत नाही. `--host containerapp` हा सध्याचा agent-init फ्लॅग नाही. सामान्य Container Apps अॅप्लिकेशनसाठी `azd init --template` असा टेम्पलेट वापरा जो `host: containerapp`.

अगदी एकच `azure.ai.project` service असलेल्या विद्यमान प्रोजेक्टसाठी, `azd ai agent add support-agent --file ./agents/support-agent.yaml` प्रोव्हिजनिंग किंवा डिप्लॉय न करता थेट agent definition जोडते किंवा अपडेट करते. Runtime कमांड्स जुने implicit `agent.yaml`/AgentManifest आणि nested service `config:` definitions नाकारतात; त्यांचे स्थलांतर सध्याच्या `azure.ai.agent` service मध्ये करा. init ने `cd` पुढची पायरी दाखवल्यास, `azd up`च्या आधी ती चालवा: init तुमची shell directory बदलत नाही.

**उत्पादनासाठीची टिप**: वापरा `--project-id` विद्यमान Foundry प्रोजेक्टशी थेट कनेक्ट होण्यासाठी; त्यामुळे सुरुवातीपासूनच तुमचा agent कोड आणि क्लाउड संसाधने जोडलेली राहतात.

#### पर्यायी Preview वैशिष्ट्ये

Managed harness, voice आणि दीर्घकाळ चालणारे invocation हे स्वतंत्रपणे डीफॉल्टनुसार बंद असतात. आवश्यक वैशिष्ट्यासाठी फक्त त्याचाच स्विच येथे सेट करा **shell किंवा/CI process environment मध्ये**, यासोबत नाही `azd env set`:

| वैशिष्ट्य | Process environment variable |
|---------|------------------------------|
| Managed harness (`init --kind prompt --harness ...`) | `AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` |
| Voice (`init --kind prompt-voice`) | `AZD_ALPHA_ENABLE_AGENTS_VOICE=true` |
| दीर्घकाळ चालणारे invocation | `AZD_ALPHA_ENABLE_AGENTS_LONG_RUNNING=true` |

उदाहरणार्थ, वापरा `export AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` Bash मध्ये किंवा `$env:AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS = "true"` संबंधित कमांड चालवण्यापूर्वी PowerShell मध्ये. एका स्विचने इतर वैशिष्ट्ये सक्षम होत नाहीत. सर्व preview स्विचेस आणि मर्यादांसाठी [प्रकाशित agents README](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/README.md) पहा.

### Agent Lifecycle व्यवस्थापित करणे

बंडलमधील `azure.ai.agents` एक्स्टेंशन स्थानिक चाचणी आणि डिप्लॉय केलेल्या agents वरील ऑपरेशन्सना समर्थन देते. गुणवत्ता मोजण्यासाठी `azure.ai.evaluations` स्वतंत्रपणे इन्स्टॉल करा:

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

**लाइफसायकलचा झटपट आढावा:**

| टप्पा | कमांड | उत्पादनातील उपयोग |
|-------|---------|----------------|
| स्थानिक चाचणी | `azd ai agent run`, त्यानंतर `azd ai agent invoke --local "Test prompt"` | डिप्लॉयमेंटपूर्वी विनंत्या आणि प्रतिसाद तपासा; Azure मॉडेल कॉल्ससाठी शुल्क आकारले जाते |
| डिप्लॉय | `azd deploy` | कोड मोडमध्ये, अपलोड केलेला स्रोत Foundry मध्ये रिमोट पद्धतीने बिल्ड करा |
| चाचणी | `azd ai agent invoke` | रिलीजपूर्वी प्रतिसाद पडताळा आणि लेटन्सी मोजा |
| निदान | `azd ai agent doctor`, `azd ai agent monitor --follow` | सेटअप तपासा/परवानग्या आणि agent logs स्ट्रीम करा |
| तपासणी | `azd ai agent endpoint show` | एंडपॉइंट प्रमाणीकरणाचे पुनरावलोकन करा/कॉन्फिगरेशन; बदलांमुळे होणारे व्यत्यय लवकर ओळखा |
| मोजमाप | `azd ai eval init`, `generate`, `run start` | पुन्हा पुन्हा चालवता येणारी evaluations परिभाषित करा, डिप्लॉय करा आणि कार्यान्वित करा |
| सुधारणा | `azd ai agent optimize --eval <evaluation-name> --optimize-model <optimizer-deployment>` | एजंट ऑप्टिमाइझ करण्यासाठी सुसंगत evaluation पुन्हा वापरा |
| पुनर्प्राप्ती | `azd ai agent code download` | ऑडिटसाठी नेमका डिप्लॉय केलेला स्रोत मिळवा/रोलबॅक |
| निवृत्त करा | `azd ai agent delete --force` | एजंट आणि त्याच्या आवृत्त्या व्यवस्थित काढून टाका |

> चालवा `azd ai agent --help` तुमच्या इन्स्टॉल केलेल्या आवृत्तीतील कमांड्स तपासण्यासाठी. बंडल GA आहे; स्वतंत्र नियंत्रणाखालील preview वैशिष्ट्ये अजूनही opt-in आहेत. क्लीनअप करण्यापूर्वी एजंट हटवणे आणि प्रोजेक्ट हटवणे यांतील फरक लक्षात घ्या: `azd down` नवीन तयार केलेल्या प्रोजेक्टचा resource group हटवते, पण पुन्हा वापरलेल्या प्रोजेक्टची संसाधने तशीच ठेवते. यातील [क्लीनअप मार्गदर्शन](../chapter-02-ai-development/microsoft-foundry-integration.md#7-clean-up-deliberately).

`endpoint show` hosted, prompt आणि voice agentsना समर्थन देते; मात्र endpoint अपडेट्स फक्त hosted agentsसाठी आहेत आणि workflow agentsना समर्थन नाही. कोड डाउनलोड करणे आणि वर दिलेले hosted-agent निवृत्तीचे उदाहरण हे प्रत्येक प्रकारच्या agent साठी सर्वसाधारण ऑपरेशन्स नाहीत.

#### Evaluation स्थलांतर आणि गुणवत्ता तपासण्या

agents **1.0.0-beta.22 (2026-10-23)**, जुन्या `azd ai agent eval` कमांड्स पूर्वीच्या evaluation workflow ऐवजी स्थलांतरासाठी मार्गदर्शन देतात. जुनी `eval generate --dataset ...` उदाहरणे वापरू नका: evaluation आता येथे आहे **`azd ai eval`**.

प्रारंभित एजंट प्रकल्पात, यासह प्रमाणीकरण करा `azd auth login`, निवडलेले वातावरण/Foundry प्रकल्प असल्याची खात्री करा आणि `azure.ai.evaluations`स्थापित करा. मॉडेल-आधारित गुणांकनासाठी जज मॉडेल डिप्लॉयमेंट आवश्यक आहे; जनरेशन आणि संभाषण सिम्युलेशनसाठी स्वतंत्र मॉडेल निवडण्याची आवश्यकता असू शकते आणि त्यासाठी अतिरिक्त शुल्क लागू शकते.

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

GA घोषणेतील उदाहरणासाठी, निवडा **डेटासेट आणि मूल्यांकनकर्ता** आणि **टर्न** जनरेशनदरम्यान, त्यानंतर ती पुनरावलोकन केलेली मालमत्ता आणि जज मॉडेल प्रारंभ करताना निवडा. तयार केलेली मालमत्ता आधीच नोंदणीकृत आहे असे गृहीत न धरता, दर्शविलेल्या पुढील सूचनांचे पालन करा. तुम्ही नवीन डेटा तयार न करता विद्यमान पुनरावलोकित डेटासेट/रूब्रिक वापरूनही प्रारंभ करू शकता. मूल्यांकन कॉन्फिगरेशन साधारणपणे `evals/azure.eval.yaml`मध्ये असते; त्याचा संदर्भ `azure.ai.eval` मधील सेवा देते `azure.yaml`. की **camelCase** (`evaluationLevel`, `maxSamples`, `initializationParameters`, `dataMapping`)मध्ये असतात; जुन्या snake_case कॉन्फिगरेशन की नाकारल्या जातात. संदर्भित कॉन्फिगरेशनमधील पथ त्या फाइलच्या सापेक्ष असतात, रिपॉझिटरीच्या मूळ निर्देशिकेच्या सापेक्ष नाहीत.

संभाषण मूल्यांकनांसाठी, निवडा **स्थिर** एजंट न चालवता पूर्ण प्रतिलिपींचे गुणांकन करण्यासाठी, किंवा **सिम्युलेशन** परिस्थितीच्या बीजांपासून संभाषणे तयार करण्यासाठी. सिम्युलेशनसाठी एजंट लक्ष्य, सिम्युलेटर मॉडेल आणि स्वतंत्र जज-मॉडेल निवड आवश्यक असते. स्वयंचलितपणे चालणाऱ्या कमांडसाठी, `azd ai eval init --help` आणि `azd ai eval generate --help`यांनी सूचीबद्ध केलेली इनपुट द्या; जनरेशन मॉडेल हेच जज किंवा सिम्युलेटर मॉडेल आहे असे गृहीत धरू नका.

CI साठी, वापरून स्पष्ट गुणवत्ता धोरण कॉन्फिगर करा `azd ai eval run start --help` (`--fail-on`) आणि होस्टचा शून्येतर एक्झिट कोड अपयश समजा. रन पूर्ण झाला म्हणजे गुणवत्ता आपोआप उत्तीर्ण झाली असे नाही. अयशस्वी/त्रुटी असलेल्या रकाना आणि निदान माहिती तपासा; निकालांची संख्या नसणे किंवा विसंगत असणे हे यशाचा पुरावा नाही. नोंदणीकृत डेटासेट त्यांची सेवा ओळख/आणि आवृत्ती राखून ठेवतात; `--max-samples` नोंदणीकृत डेटासेटमधून उपसंच निवडू शकत नाही. जाणूनबुजून लहान डेटासेट प्रकाशित करा किंवा समर्थित स्थानिक-फाइल स्रोत वापरा.

```bash
# Example CI policy: at least 90% of all test cases must pass
azd ai eval run start --eval quality --wait --no-prompt --fail-on "pass-rate=0.9"
```

उत्तीर्ण-दराची मर्यादा म्हणजे उत्तीर्ण चाचणी प्रकरणांची एकूण चाचणी प्रकरणांनी केलेली भागाकार. अयशस्वी, त्रुटी असलेले, वगळलेले आणि अन्यथा अनुत्तीर्ण रकाने यामध्ये मोजले जातात. निकाल उपलब्ध होण्यापूर्वी परत येणाऱ्या `--no-wait`सोबत मर्यादा वापरू नका.

#### ऑप्टिमायझेशन कॉन्फिगरेशनचे स्थलांतर

ऑप्टिमायझेशन आता GA v1 API वापरते. सुसंगत **टर्न-स्तरीय, डेटासेट-आधारित** मूल्यांकन नवीन वर्कफ्लोमध्ये पुन्हा वापरण्यासाठी:

```bash
# Replace placeholders with the evaluation name and optimizer model deployment
azd ai agent optimize --eval-config ./evals/azure.eval.yaml --eval <evaluation-name> --optimize-model <optimizer-deployment>
```

`--eval` मूल्यांकन निवडते; `--eval-config` त्याची कॉन्फिगरेशन फाइल निवडते (फाइल-आधारित व्याख्यांसह). `--config` त्याऐवजी **स्वतंत्र ऑप्टिमायझेशन API विनंती** YAML किंवा JSON मध्ये घेते. जुना एजंट `eval.yaml` किंवा नवीन `azure.eval.yaml` याला `--config`देऊ नका आणि `--config` यासोबत `--eval`/`--eval-config`एकत्र वापरू नका. संभाषण, ट्रेस-आधारित किंवा सिम्युलेशन मूल्यांकन हे डेटासेट-आधारित ऑप्टिमायझेशन शॉर्टकटशी अदलाबदल करण्यायोग्य नाहीत; अशा परिस्थितींसाठी समर्थित ऑप्टिमायझेशन विनंती स्वरूप वापरा. उमेदवार लागू करण्यापूर्वी किंवा डिप्लॉय करण्यापूर्वी त्यांचे पुनरावलोकन करा.

अचूक पर्यायांसाठी, [पुनरावलोकित रिलीझसाठीचे मूल्यांकन संदर्भ](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-evaluations_1.0.0-beta.2/cli/azd/extensions/azure.ai.evaluations/README.md) आणि [पुनरावलोकित रिलीझसाठीचा ऑप्टिमायझेशन कमांड स्रोत](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/internal/cmd/optimize.go) पहा.

#### केवळ-वाचन होस्टेड-एजंट डिप्लॉयमेंट पूर्वावलोकन

एकत्रित `azure.ai.agent` सेवा असलेल्या विद्यमान Foundry-बद्ध वातावरणासाठी, डिप्लॉय करण्यापूर्वी समर्थित कॉन्फिगरेशनची तुलना करा: `kind: hosted`ची

```bash
azd deploy <service-name> --preview --no-prompt
```

या पूर्वावलोकनात एजंट डिप्लॉय होत नाही. हा संपूर्ण इन्फ्रास्ट्रक्चर/सुरक्षा फरक नाही: प्रॉम्प्ट/आवाज/वर्कफ्लो एजंट, जुनी कॉन्फिगरेशन मांडणी आणि काही होस्टेड सेटिंग्ज या त्याच्या कार्यक्षेत्राबाहेर आहेत. एखादा `unknown` निकाल म्हणजे डिप्लॉयमेंटला मंजुरी नव्हे. स्वतंत्र `azd ai agent deploy` किंवा एजंट `--dry-run` कमांड नाही; मुख्य डिप्लॉयमेंट वर्कफ्लो वापरा.

### मॉडेल कॉन्टेक्स्ट प्रोटोकॉल (MCP) सह `azd mcp`

AZD मध्ये अंगभूत MCP सर्व्हर समर्थन समाविष्ट आहे (अल्फा)यामुळे AI एजंट आणि साधने प्रमाणित प्रोटोकॉलद्वारे तुमच्या Azure संसाधनांशी संवाद साधू शकतात:

```bash
# Start the MCP server for your project
azd mcp start

# Review current Copilot consent rules for tool execution
azd copilot consent list
```

MCP सर्व्हर तुमच्या azd प्रकल्पाचा संदर्भ—वातावरणे, सेवा आणि Azure संसाधने—AI-सक्षम विकास साधनांसमोर उपलब्ध करून देतो. यामुळे पुढील गोष्टी शक्य होतात:

- **AI-सहाय्यित डिप्लॉयमेंट**: कोडिंग एजंटना तुमच्या प्रकल्पाची स्थिती विचारण्याची आणि डिप्लॉयमेंट सुरू करण्याची सुविधा द्या
- **संसाधनांचा शोध**: AI साधने तुमचा प्रकल्प कोणती Azure संसाधने वापरतो हे शोधू शकतात
- **वातावरण व्यवस्थापन**: एजंटना dev आणि/staging/production वातावरणांमध्ये बदल करता येतात

### यासह इन्फ्रास्ट्रक्चर निर्मिती `azd infra generate`

उत्पादन AI वर्कलोडसाठी, स्वयंचलित प्रोव्हिजनिंगवर अवलंबून न राहता तुम्ही Infrastructure as Code तयार आणि सानुकूलित करू शकता:

```bash
# Generate supported infrastructure for this project type
azd infra generate
```

समर्थन हे प्रकल्पावर अवलंबून असते/होस्ट आणि स्थापित प्रदाते; ही मनमानी Azure संसाधनांचे रिव्हर्स-इंजिनिअरिंग करणारी सर्वसाधारण कमांड नाही आणि Bicep व Terraform दोन्ही तयार होतील याची हमीही नाही. चालवा `azd infra generate --help` आणि तयार केलेले स्वरूप तपासा. समर्थित असल्यास, IaC डिस्कवर लिहिल्याने तुम्हाला पुढील गोष्टी करता येतात:
- डिप्लॉय करण्यापूर्वी इन्फ्रास्ट्रक्चरचे पुनरावलोकन आणि ऑडिट करा
- सानुकूल सुरक्षा धोरणे जोडा (नेटवर्क नियम, खाजगी एंडपॉइंट)
- विद्यमान IaC पुनरावलोकन प्रक्रियांशी एकत्रीकरण करा
- इन्फ्रास्ट्रक्चरमधील बदलांचे अॅप्लिकेशन कोडपासून स्वतंत्रपणे आवृत्ती नियंत्रण करा

### उत्पादन लाइफसायकल हुक

AZD हुकमुळे तुम्ही डिप्लॉयमेंट लाइफसायकलच्या प्रत्येक टप्प्यावर सानुकूल लॉजिक घालू शकता—उत्पादन AI वर्कफ्लोसाठी हे अत्यावश्यक आहे:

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

**AI वर्कलोडसाठी शिफारस केलेले उत्पादन हुक:**

| हुक | वापराचे उदाहरण |
|------|----------|
| `preprovision` | AI मॉडेल क्षमतेसाठी सबस्क्रिप्शन कोटा तपासा |
| `postprovision` | खाजगी कनेक्टिव्हिटी आणि आवश्यक संसाधन आउटपुट पडताळा |
| `predeploy` | AI सुरक्षा चाचण्या चालवा, प्रॉम्प्ट टेम्पलेट पडताळा |
| `postdeploy` | एजंट प्रतिसादांची स्मोक चाचणी करा, मॉडेल कनेक्टिव्हिटी पडताळा |

### CI/CD पाइपलाइन कॉन्फिगरेशन

प्रथम प्रकल्प स्थानिकरीत्या पडताळा आणि यशस्वी `azd up`पूर्ण करा. त्यानंतर `azd pipeline config` वापरून सुरक्षित Azure प्रमाणीकरणासह GitHub Actions किंवा Azure Pipelines शी जोडणी करा:

```bash
# Configure CI/CD pipeline (interactive)
azd pipeline config

# Configure with a specific provider
azd pipeline config --provider github
```

ही कमांड:
- पाइपलाइन ओळख तयार किंवा कॉन्फिगर करते; तिच्या तयार केलेल्या भूमिका-व्याप्तीचे/आणि परवानग्यांचे पुनरावलोकन करा; किमान विशेषाधिकार आहेत असे गृहीत धरू नका
- फेडरेटेड क्रेडेन्शियल्स कॉन्फिगर करते (साठवलेली गुपिते नाहीत)
- तुमची पाइपलाइन व्याख्या फाइल तयार किंवा अद्ययावत करते
- तुमच्या CI/CD प्रणालीमध्ये आवश्यक पर्यावरणीय चल सेट करते

#### टप्प्याटप्प्याने: तुमची पहिली GitHub Actions पाइपलाइन

कार्यरत azd प्रकल्पापासून प्रत्येक पुशवर स्वयंचलित डिप्लॉयमेंटपर्यंतचा संपूर्ण मार्ग येथे दिला आहे.

**1. तुमचा प्रकल्प GitHub वर असल्याची खात्री करा**

```bash
git init
git add .
git commit -m "Initial azd project"
gh repo create my-ai-app --private --source=. --push
```

**2. pipeline config चालवा**

```bash
azd pipeline config --provider github
```

azd परस्परसंवादी पद्धतीने:
- कोणते Azure सबस्क्रिप्शन आणि वातावरण लक्ष्य करायचे ते विचारेल
- Entra **अॅप नोंदणी + सेवा प्रिन्सिपल** पाइपलाइनसाठी तयार करेल
- सेट अप करेल **फेडरेटेड क्रेडेन्शियल्स (OIDC)**—जेणेकरून GitHub अल्पकालीन टोकन वापरून Azure शी प्रमाणीकरण करेल आणि **कोणतीही गुपिते साठवली जाणार नाहीत**
- आवश्यक **व्हेरिएबल्स** तुमच्या GitHub रेपोमध्ये पुश करेल (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`, `AZURE_ENV_NAME`, `AZURE_LOCATION`)

**3. तयार केलेला वर्कफ्लो समजून घ्या**

समर्थित टेम्पलेटसाठी, कॉन्फिगर करा/पुनरावलोकन करा `.github/workflows/azure-dev.yml`. खालील Foundry उदाहरणात checkout, OIDC साइन-इन आणि लक्ष्य वातावरण सेटिंग्ज कायम ठेवल्या आहेत; तसेच रनरवर GA बंडल आणि evaluations स्थापित केले आहेत. तुमच्या अॅपची टूलचेन आणि इन्फ्रास्ट्रक्चर-प्रदाता आवश्यकता जोडा; Terraform साठी, तयार केलेले setup, remote-state आणि प्रमाणीकरण टप्पे कायम ठेवा. पुनरावलोकित AZD आवृत्ती 1.37.0 किंवा त्याहून पुढील निवडा आणि पिन करा; या उताऱ्यात घोषणेतील किमान आवृत्ती वापरली आहे.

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

मूल्यांकन टप्प्यासाठी कमिट केलेली `evals/azure.eval.yaml`आणि त्याचा सेवा संदर्भ `azure.yaml`मध्ये, पुनरावलोकित गुपित नसलेली चाचणी मालमत्ता आणि संदर्भित डेटासेट, मूल्यांकनकर्ते आणि मॉडेल डिप्लॉयमेंटपर्यंत पाइपलाइनचा प्रवेश आवश्यक आहे. हा टप्पा सक्षम करण्यापूर्वी `quality` मूल्यांकन कॉन्फिगर करा; तुमचा प्रकल्प ते वापरत नसल्यास हा टप्पा आणि evaluations इंस्टॉलेशन दोन्ही वगळा. केवळ रन पूर्ण झाल्याने गुणवत्ता-मर्यादा सिद्ध होत नाही: या उदाहरणात सर्व प्रकरणांपैकी किमान 90% उत्तीर्ण होणे आवश्यक आहे.

प्रत्येक टप्प्यासाठी स्वतंत्र AZD वातावरण आणि योग्य मंजुऱ्या वापरा. समांतरता गट फक्त हा वर्कफ्लो क्रमबद्ध करतो; समान एजंट अद्ययावत करणारी इतर साधने किंवा रिपॉझिटरी नाहीत. पाइपलाइन ओळखीला आवश्यक संसाधन आणि Foundry परवानग्या द्या आणि आवश्यक रनटाइम क्रेडेन्शियल्स कमिट केलेल्या कॉन्फिगरेशनमध्ये नव्हे, तर secrets मध्ये ठेवा. प्रदात्यानुसार आवश्यकतांसाठी [संपूर्ण Foundry CI/CD मार्गदर्शक](https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli) पहा.

**4. ते कार्यरत आहे याची पडताळणी करा**

```bash
# Push a change to trigger the pipeline
git commit -am "Trigger pipeline" --allow-empty
git push
```

तुमच्या GitHub रेपोमधील **Actions** टॅब उघडा आणि वर्कफ्लो रन पाहा `azd provision` आणि `azd deploy` स्वयंचलितपणे.

> **फेडरेटेड क्रेडेन्शियल्स का महत्त्वाची आहेत:** जुन्या पाइपलाइनमध्ये GitHub मध्ये क्लायंट सिक्रेट साठवले जात होते. OIDC फेडरेटेड क्रेडेन्शियल्समुळे ते सिक्रेट पूर्णपणे काढून टाकले जाते—GitHub रनटाइमवर अल्पकालीन टोकन मागते; हे अधिक सुरक्षित असून फिरवण्याची किंवा उघड होण्याची चिंता नसते. हेच डीफॉल्ट `azd pipeline config` सेट अप करते.

> **Secrets विरुद्ध variables:** असंवेदनशील ओळखचिन्हे (`AZURE_CLIENT_ID`, इत्यादी) रेपोच्या **variables**. मध्ये ठेवा. बिल्डच्या वेळी तुमच्या अॅपला खरोखर सिक्रेट आवश्यक असल्यास, ते GitHub **secret** म्हणून जोडा आणि त्याचा संदर्भ `${{ secrets.NAME }}`ने द्या—परंतु रनटाइममध्ये Key Vault + managed identity ला प्राधान्य द्या (पहा [प्रकरण 3](../chapter-03-configuration/authsecurity.md)).

**pipeline config सह उत्पादन वर्कफ्लो:**

```bash
# 1. Set up production environment
azd env new production
azd env set AZURE_OPENAI_CAPACITY 100

# 2. Configure the pipeline
azd pipeline config --provider github

# 3. Review the generated trigger, provisioning/deployment steps, and approvals
```

#### टप्प्याटप्प्याने: Azure DevOps Pipelines

GitHub Actions ऐवजी Azure DevOps पसंत आहे? azd त्याला मूळतः समर्थन देते `azdo` प्रदाता. प्रक्रिया जवळजवळ सारखीच आहे—azd पाइपलाइन फाइल तयार करते, सेवा कनेक्शन बनवते आणि प्रमाणीकरण जोडते.

**1. तुमच्याकडे Azure DevOps प्रकल्प असल्याची खात्री करा**

तुम्हाला येथे संस्था आणि प्रकल्प आवश्यक आहे `https://dev.azure.com/<your-org>`. Personal Access Token तयार करा (PAT) यामध्ये **Build (Read & execute)**, **Code (Read & write)**, आणि **Service Connections (Read, query & manage)** स्कोप असावेत—azd तुम्हाला तो देण्यास सांगेल.

**2. पाइपलाइन कॉन्फिगर करा**

```bash
azd pipeline config --provider azdo
```

azd:
- तुमची Azure DevOps संस्था आणि प्रकल्प विचारेल
- तयार करेल (किंवा पुन्हा वापरेल) एक **सेवा कनेक्शन** सेवा प्रिन्सिपल वापरून Azure शी
- कॉन्फिगर करेल **वर्कलोड आयडेंटिटी फेडरेशन (OIDC)** जेणेकरून क्लायंट सिक्रेट साठवले जाणार नाही
- पाइपलाइन व्याख्या कॉन्फिगर करेल (सामान्यतः `.azdo/pipelines/azure-dev.yml`) प्रकल्पाच्या पाइपलाइन टेम्पलेटमधून

**3. तयार केलेल्या पाइपलाइनचे पुनरावलोकन करा**

प्रकल्पाची तयार केलेली पाइपलाइन वापरा; त्यात पुढील बाबी असतील **Azure सेवा कनेक्शन आणि AZD प्रमाणीकरण टप्पे**. अधिकृत [Azure Pipelines सेटअप मार्गदर्शक](https://learn.microsoft.com/azure/developer/azure-developer-cli/pipeline-azure-pipelines) खालील installer fragment दाखवते; हे फक्त **इंस्टॉलेशन आहे**, चालवता येण्याजोगा, प्रमाणीकरण केलेला डिप्लॉयमेंट वर्कफ्लो नाही:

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

तुमच्या संस्थेत ते टास्क उपलब्ध नसल्यास AZD Azure DevOps extension स्थापित करा. Foundry जॉबसाठी AZD 1.37.0+ पडताळा आणि रनरवर `microsoft.foundry` स्थापित करा; तसेच मूल्यांकन आवश्यक असल्यास `azure.ai.evaluations` वापरा. प्रमाणीकरणाशिवाय साध्या `azd provision`/`azd deploy` शेल टप्प्यांची नक्कल करू नका: सेवा कनेक्शन कॉन्फिगर केलेले असणे म्हणजे प्रत्येक प्रक्रिया आपोआप AZD मध्ये लॉग इन होते असे नाही. तयार केलेल्या टेम्पलेटमधील OIDC लॉगिन आणि अधिकृत टास्क संदर्भाचे पालन करा आणि निवडलेले वातावरण/सबस्क्रिप्शन/स्थान द्या.

**4. व्हेरिएबल्स कुठून येतात**

azd वातावरणातील मूल्ये (`AZURE_ENV_NAME`, `AZURE_LOCATION`, `AZURE_SUBSCRIPTION_ID`) Azure DevOps मधील **व्हेरिएबल ग्रुप** म्हणून साठवते, जेणेकरून पाइपलाइन ती वाचू शकेल. तुम्ही ती येथे पाहू आणि संपादित करू शकता **Pipelines → Library**.

> **GitHub प्रमाणेच OIDC चा फायदा:** हा `azdo` प्रदातादेखील डीफॉल्टनुसार वर्कलोड आयडेंटिटी फेडरेशन कॉन्फिगर करतो; त्यामुळे सेवा कनेक्शनमध्ये क्लायंट सिक्रेट साठवले जात नाही—Azure DevOps रनटाइमवर अल्पकालीन टोकनची देवाणघेवाण करते. तुमची संस्था अद्याप OIDC वापरू शकत नसेल तरच `--auth-type client-credentials` द्या.

**5. चालवा**

```bash
git commit -am "Add Azure DevOps pipeline" --allow-empty
git push
```

Azure DevOps मधील **Pipelines** उघडून `azd provision` पाहण्यासाठी `azd deploy` आणि चालवा.

### यासह घटक जोडणे `azd add`

विद्यमान प्रकल्पात Azure सेवा टप्प्याटप्प्याने जोडा:

```bash
# Add a new service component interactively
azd add
```

उत्पादन AI अॅप्लिकेशन्सचा विस्तार करताना हे विशेषतः उपयुक्त ठरते—उदाहरणार्थ, विद्यमान डिप्लॉयमेंटमध्ये व्हेक्टर सर्च सेवा, नवीन एजंट एंडपॉइंट किंवा मॉनिटरिंग घटक जोडणे.

## अधिक संसाधने

- **Azure Well-Architected Framework**: [AI वर्कलोड मार्गदर्शन](https://learn.microsoft.com/azure/well-architected/ai/)
- **Microsoft Foundry दस्तऐवजीकरण**: [अधिकृत दस्तऐवज](https://learn.microsoft.com/azure/ai-studio/)
- **समुदाय टेम्पलेट्स**: [Azure Samples](https://github.com/Azure-Samples)
- **Discord समुदाय**: [#Azure चॅनेल](https://discord.gg/microsoft-azure)
- **Azure साठी Agent Skills**: [microsoft/skills.sh वरील github-copilot-for-azure](https://skills.sh/microsoft/github-copilot-for-azure) - Azure AI, Foundry, डिप्लॉयमेंट, खर्च ऑप्टिमायझेशन आणि निदानासाठी पुन्हा वापरता येणारी एजंट कौशल्ये. तुमच्या एडिटरमध्ये स्थापित करा:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

**प्रकरण नेव्हिगेशन:**
- **📚 अभ्यासक्रमाचे मुख्यपृष्ठ**: [AZD For Beginners](../../README.md)
- **📖 सध्याचे प्रकरण**: प्रकरण 8 - उत्पादन आणि एंटरप्राइझ पद्धती
- **⬅️ मागील प्रकरण**: [प्रकरण 7: समस्यानिवारण](../chapter-07-troubleshooting/debugging.md)
- **⬅️ हे देखील संबंधित**: [AI कार्यशाळा प्रयोगशाळा](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 अभ्यासक्रम पूर्ण**: [नवशिक्यांसाठी AZD](../../README.md)

**लक्षात ठेवा**: उत्पादनातील AI वर्कलोडसाठी काळजीपूर्वक नियोजन, देखरेख आणि सातत्यपूर्ण ऑप्टिमायझेशन आवश्यक आहे. या पॅटर्न्सपासून सुरुवात करा आणि त्यांना तुमच्या विशिष्ट गरजांनुसार अनुकूलित करा.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->