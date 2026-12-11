# AZDతో ఉత్పత్తి AI పనిభారాల ఉత్తమ పద్ధతులు

**అధ్యాయాల నావిగేషన్:**
- **📚 కోర్సు హోమ్**: [ప్రారంభకుల కోసం AZD](../../README.md)
- **📖 ప్రస్తుత అధ్యాయం**: అధ్యాయం 8 - ఉత్పత్తి మరియు ఎంటర్‌ప్రైజ్ నమూనాలు
- **⬅️ మునుపటి అధ్యాయం**: [అధ్యాయం 7: సమస్యల పరిష్కారం](../chapter-07-troubleshooting/debugging.md)
- **⬅️ సంబంధిత అంశం**: [AI వర్క్‌షాప్ ల్యాబ్](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 కోర్సు పూర్తయింది**: [ప్రారంభకుల కోసం AZD](../../README.md)

## అవలోకనం

ఈ మార్గదర్శి Azure Developer CLIని ఉపయోగించి ఉత్పత్తి AI రూపకల్పన నమూనాలను వివరిస్తుంది (AZD). ఇది రూపకల్పన సూచన మాత్రమే; అమలు చేయగల అప్లికేషన్ లేదా ఉత్పత్తి ధృవీకరణ కాదు.

**ఉదాహరణల పరిమితులు:** పూర్తిగా ఉన్నాయని స్పష్టంగా వివరించనంతవరకు, Bicep భాగాలు వాటిని కలిగి ఉన్న టెంప్లేట్‌లోని పారామీటర్లు మరియు సూచించిన వనరులు ఉన్నాయని భావిస్తాయి. అవి హోస్ట్ ఇమేజ్‌లు/ప్లాన్‌లు, ఐడెంటిటీలు, పాత్ర కేటాయింపులు, DNS, అవుట్‌పుట్‌లు, అలాగే అవసరమైన ఇతర అనుసంధానాలను చేర్చవు. YAML సేవా మార్గాలు మరియు హుక్/పరీక్ష స్క్రిప్ట్‌లు సృష్టించాల్సిన నమూనా ఫైళ్లు **మీ స్వంత అప్లికేషన్‌లో**; ఈ కోర్సు వాటిని అందించదు. పనిచేసే AZD నమూనాను ఆధారంగా ఉపయోగించండి, పూర్తి మౌలిక సదుపాయాలను కంపైల్ చేయండి, ఉత్పత్తిలోకి తీసుకెళ్లే ముందు వేరుచేసిన వాతావరణంలో పరీక్షించండి.

## పరిష్కరించే ప్రధాన సవాళ్లు

ఉత్పత్తి వాతావరణాల్లో సాధారణ ఆందోళనల్లో బహుళ-సేవల డిప్లాయ్‌మెంట్‌లు, ఐడెంటిటీ మరియు సీక్రెట్‌ల నిర్వహణ, స్కేలింగ్, ఖర్చు నియంత్రణలు, పర్యవేక్షణ ఉన్నాయి. ఇక్కడ కొలిచిన ప్రాబల్యాన్ని సూచించడం లేదు.

## ఉత్పత్తి AI కోసం ఆర్కిటెక్చర్ నమూనాలు

### నమూనా 1: మైక్రోసర్వీసెస్ AI ఆర్కిటెక్చర్

**ఎప్పుడు ఉపయోగించాలి**: బహుళ సామర్థ్యాలు కలిగిన క్లిష్టమైన AI అప్లికేషన్‌లు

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

**AZD అమలు**:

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

### నమూనా 2: ఈవెంట్-ఆధారిత AI ప్రాసెసింగ్

**ఎప్పుడు ఉపయోగించాలి**: బ్యాచ్ ప్రాసెసింగ్, పత్రాల విశ్లేషణ, అసింక్రోనస్ వర్క్‌ఫ్లోలు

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

ఇది నేమ్‌స్పేస్ భాగాలను మాత్రమే సృష్టిస్తుంది; హబ్‌లు, క్యూలు, సబ్‌స్క్రిప్షన్‌లు లేదా Function ట్రిగ్గర్‌లను కాదు. అమలు చేయగల Function‌కు హోస్టింగ్ ప్లాన్, రన్‌టైమ్/స్టోరేజ్ కాన్ఫిగరేషన్, జోడించిన ఐడెంటిటీ, RBAC, నెట్‌వర్క్ యాక్సెస్ కూడా అవసరం. Key Vault సూచనకు సీక్రెట్‌ను చదివే అనుమతి అవసరం; ఎండ్‌పాయింట్ URL స్వయంగా ఆధార వివరాలు కాదు.

## AI ఏజెంట్ ఆరోగ్యాన్ని అర్థం చేసుకోవడం

సాంప్రదాయ వెబ్ యాప్ పనిచేయడం ఆగితే, లక్షణాలు సుపరిచితమే: పేజీ లోడ్ కాదు, API లోపాన్ని చూపుతుంది లేదా డిప్లాయ్‌మెంట్ విఫలమవుతుంది. AI ఆధారిత అప్లికేషన్‌లు కూడా ఈ విధంగానే పనిచేయడం ఆపవచ్చు—అయితే స్పష్టమైన దోష సందేశాలు ఇవ్వని, మరింత సూక్ష్మమైన రీతిలో కూడా తప్పుగా ప్రవర్తించవచ్చు.

విషయాలు సరిగ్గా లేనట్లు అనిపించినప్పుడు ఎక్కడ చూడాలో తెలుసుకునేలా, AI పనిభారాల పర్యవేక్షణకు సంబంధించిన మానసిక నమూనాను నిర్మించడంలో ఈ విభాగం మీకు సహాయపడుతుంది.

### సాంప్రదాయ యాప్ ఆరోగ్యానికి, ఏజెంట్ ఆరోగ్యానికి మధ్య తేడా

సాంప్రదాయ యాప్‌లలో కూడా సూక్ష్మమైన సరైనతా లోపాలు ఉండవచ్చు. సాధారణ లభ్యత, సరైనతా సమస్యలతో పాటు, AI ఏజెంట్ అనిశ్చిత ప్రతిస్పందన నాణ్యతను కూడా జోడిస్తుంది. ఏజెంట్ ఆరోగ్యాన్ని రెండు పొరలుగా పరిగణించండి:

| పొర | ఏమి పర్యవేక్షించాలి | ఎక్కడ చూడాలి |
|-------|--------------|---------------|
| **మౌలిక సదుపాయాల ఆరోగ్యం** | సేవ నడుస్తోందా? వనరులు సిద్ధం చేయబడ్డాయా? ఎండ్‌పాయింట్‌లను చేరుకోగలమా? | `azd monitor`, Azure Portal వనరుల ఆరోగ్యం, కంటైనర్/యాప్ లాగ్‌లు |
| **ప్రవర్తనా ఆరోగ్యం** | ఏజెంట్ ఖచ్చితంగా స్పందిస్తున్నాడా? ప్రతిస్పందనలు సమయానికి వస్తున్నాయా? మోడల్‌ను సరిగ్గా పిలుస్తున్నారా? | Application Insights ట్రేస్‌లు, మోడల్ కాల్ లేటెన్సీ కొలమానాలు, ప్రతిస్పందన నాణ్యత లాగ్‌లు |

మౌలిక సదుపాయాల ఆరోగ్యం సుపరిచితమైనదే—ఇది ఏ azd యాప్‌కైనా ఒకేలా ఉంటుంది. AI పనిభారాలు పరిచయం చేసే కొత్త పొర ప్రవర్తనా ఆరోగ్యం.

### AI యాప్‌లు ఆశించినట్లు ప్రవర్తించనప్పుడు ఎక్కడ చూడాలి

మీ AI అప్లికేషన్ మీరు ఆశించిన ఫలితాలను ఇవ్వకపోతే, ఈ భావనాత్మక చెక్‌లిస్ట్‌ను పరిశీలించండి:

1. **ప్రాథమిక అంశాలతో ప్రారంభించండి.** యాప్ నడుస్తోందా? దాని డిపెండెన్సీలను చేరుకోగలదా? ఏ యాప్‌కైనా మాదిరిగానే `azd monitor` మరియు వనరుల ఆరోగ్యాన్ని తనిఖీ చేయండి.
2. **మోడల్ కనెక్షన్‌ను తనిఖీ చేయండి.** మీ అప్లికేషన్ AI మోడల్‌ను విజయవంతంగా పిలుస్తోందా? విఫలమైన లేదా సమయం ముగిసిన మోడల్ కాల్‌లు AI యాప్ సమస్యలకు అత్యంత సాధారణ కారణం; అవి మీ అప్లికేషన్ లాగ్‌లలో కనిపిస్తాయి.
3. **ఇన్‌పుట్ మరియు గ్రౌండింగ్‌ను సురక్షితంగా పరిశీలించండి.** తప్పు సమాధానాలకు రిట్రీవల్, సూచనలు, మోడల్ పరిమితులు లేదా టూల్ అమలు కారణం కావచ్చు. యాక్సెస్ నియంత్రణతో, సున్నిత సమాచారం తొలగించిన డయాగ్నస్టిక్ డేటాను ఉపయోగించండి; ఉత్పత్తిలో విచక్షణారహితంగా ప్రాంప్ట్/మరియు ప్రతిస్పందన లాగింగ్‌ను ప్రారంభించవద్దు.
4. **ప్రతిస్పందన లేటెన్సీని సమీక్షించండి.** AI మోడల్ కాల్‌లు సాధారణ API కాల్‌ల కంటే నెమ్మదిగా ఉంటాయి. మీ యాప్ మందగించినట్లు అనిపిస్తే, మోడల్ ప్రతిస్పందన సమయాలు పెరిగాయేమో తనిఖీ చేయండి—ఇది థ్రాట్లింగ్, సామర్థ్య పరిమితులు లేదా ప్రాంత స్థాయి రద్దీని సూచించవచ్చు.
5. **ఖర్చు సంకేతాలను గమనించండి.** టోకెన్ వినియోగం లేదా API కాల్‌లలో అనూహ్య పెరుగుదల లూప్, తప్పుగా కాన్ఫిగర్ చేసిన ప్రాంప్ట్ లేదా అధిక రీట్రైలను సూచించవచ్చు.

పరిశీలన సాధనాల్లో వెంటనే నైపుణ్యం సాధించాల్సిన అవసరం లేదు. AI అప్లికేషన్‌లలో పర్యవేక్షించాల్సిన అదనపు ప్రవర్తనా పొర ఉంటుందని, azdలో అంతర్నిర్మిత పర్యవేక్షణ (`azd monitor`) రెండు పొరలను పరిశీలించడానికి ప్రారంభ బిందువును అందిస్తుందని గుర్తుంచుకోండి.

---

## భద్రతకు సంబంధించిన ఉత్తమ పద్ధతులు

### 1. జీరో-ట్రస్ట్ భద్రతా నమూనా

**అమలు వ్యూహం**:
- ప్రామాణీకరణ లేకుండా సేవల మధ్య కమ్యూనికేషన్ ఉండకూడదు
- అన్ని API కాల్‌లు మేనేజ్‌డ్ ఐడెంటిటీలను ఉపయోగించాలి
- ప్రైవేట్ ఎండ్‌పాయింట్‌లతో నెట్‌వర్క్ వేరుచేయాలి
- కనిష్ఠ అనుమతుల యాక్సెస్ నియంత్రణలు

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

### 2. సీక్రెట్‌ల సురక్షిత నిర్వహణ

**Key Vault అనుసంధాన నమూనా**:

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

రన్‌టైమ్ ఐడెంటిటీని కేటాయించండి `Key Vault Secrets User` సరైన స్కోప్‌లో, దాన్ని హోస్ట్‌కు జోడించండి; `enableRbacAuthorization` మాత్రమే యాక్సెస్‌ను ఇవ్వదు. వీలైతే OpenAI మేనేజ్‌డ్ ఐడెంటిటీ ప్రామాణీకరణను ఉపయోగించండి `disableLocalAuth: true`. ఐచ్ఛిక కీ సీక్రెట్‌ను ఉద్దేశపూర్వకంగా కీ-ప్రారంభించబడిన ఖాతాకు మాత్రమే ఉపయోగించాలి; ప్రొవిజనింగ్ ప్రిన్సిపాల్‌కు సీక్రెట్‌లను రాయడానికి కూడా అనుమతి అవసరం.

### 3. నెట్‌వర్క్ భద్రత

**ప్రైవేట్ ఎండ్‌పాయింట్ కాన్ఫిగరేషన్**:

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

ప్రైవేట్ ఎండ్‌పాయింట్‌లకు ప్రైవేట్ DNS జోన్ గ్రూప్‌లు కూడా అవసరం/VNet లింక్‌లు, అప్లికేషన్ VNet ఇంటిగ్రేషన్ కూడా అవసరం. ఇవి పబ్లిక్ యాక్సెస్‌ను స్వయంచాలకంగా నిరోధించవు: ప్రైవేట్ కనెక్టివిటీ, డిప్లాయ్‌మెంట్ యాక్సెస్‌ను ధృవీకరించిన తర్వాత AI ఖాతా పబ్లిక్ నెట్‌వర్క్ యాక్సెస్‌ను స్పష్టంగా నిలిపివేయండి.

## పనితీరు మరియు స్కేలింగ్

### 1. ఆటో-స్కేలింగ్ వ్యూహాలు

**Container Apps ఆటో-స్కేలింగ్**:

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

### 2. క్యాషింగ్ వ్యూహాలు

**AI ప్రతిస్పందనల కోసం Redis క్యాష్**:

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

Azure Cache for Redis Basic/Standard/Premium ప్రణాళిక [నిలిపివేత దిశగా ఉంది](https://learn.microsoft.com/azure/azure-cache-for-redis/retirement-faq). కొత్త డిజైన్‌ల కోసం Azure Managed Redis మరియు దాని డాక్యుమెంట్ చేసిన SKU, ఐడెంటిటీ, TLS కాన్ఫిగరేషన్‌ను ఉపయోగించండి; ఈ లెగసీ వనరును కొత్త ఉత్పత్తి వ్యవస్థలోకి నకలు చేయవద్దు. కనెక్షన్-స్ట్రింగ్ లైన్ పనిచేయని ప్లేస్‌హోల్డర్ మాత్రమే, ఆధార వివరాలు కాదు. క్యాష్ కీలను అధీకరణం, మోడల్/సూచనలు, రిట్రీవల్ వెర్షన్ ఆధారంగా విభజించి, గడువు సమయాన్ని సెట్ చేయండి; కేవలం క్వెరీ ఆధారిత భాగస్వామ్య క్యాష్ మరొక వినియోగదారుడి డేటాను బయటపెట్టవచ్చు.

### 3. లోడ్ బ్యాలెన్సింగ్ మరియు ట్రాఫిక్ నిర్వహణ

**WAFతో Application Gateway**:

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

ఇది భాగిక గేట్‌వే వనరు మాత్రమే: వాస్తవ డిప్లాయ్‌మెంట్‌కు గేట్‌వే సబ్‌నెట్/IP కాన్ఫిగరేషన్, ఫ్రంట్‌ఎండ్ IPలు మరియు పోర్ట్‌లు, TLS లిసెనర్‌లు/సర్టిఫికేట్‌లు, బ్యాకెండ్ HTTP సెట్టింగ్‌లు/ప్రోబ్‌లు, రూటింగ్ నియమాలు మరియు ప్రాధాన్యతలు, సమీక్షించిన WAF విధానం అవసరం. TLS హోస్ట్‌నేమ్/SNI, ప్రామాణీకరణ Container App బ్యాకెండ్‌తో సరిపోవాలి.

## 💰 ఖర్చు ఆప్టిమైజేషన్

### 1. వనరుల సరైన పరిమాణం

**పర్యావరణ-నిర్దిష్ట కాన్ఫిగరేషన్‌లు**:

ఈ పేర్లు **ఉదాహరణ కోసం రూపొందించిన కస్టమ్ టెంప్లేట్ ఇన్‌పుట్‌లు**, స్వయంచాలక AZD సెట్టింగ్‌లు కావు. ముందుగా ఒక్కో దాన్ని `infra/main.parameters.json`/Bicep, హోస్ట్ కాన్ఫిగరేషన్‌లో మ్యాప్ చేయండి. ఉదాహరణకు, RAG నమూనా ఉపయోగించేది `AZURE_SEARCH_SERVICE_SKU` మరియు `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY`క్రింద ఉన్న సాధారణ పేర్లు కాదు. Container Apps మెమరీకి వాస్తవ వనరులో మద్దతు ఉన్న యూనిట్‌ను ఉపయోగించండి, ఉదాహరణకు `1Gi` . మౌలిక సదుపాయాల మార్పులను `azd up` లేదా `azd provision`; `azd deploy` ఉపయోగించి వర్తింపజేయండి; ఇవి మాత్రమే Bicep మార్పులను వర్తింపజేయవు.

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

### 2. ఖర్చు పర్యవేక్షణ మరియు బడ్జెట్‌లు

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

ఉదాహరణ స్వీకర్తలను మార్చండి, స్కోప్/అనుమతులను తనిఖీ చేయండి. బడ్జెట్ హెచ్చరికలు ఆలస్యంగా వచ్చే బిల్లింగ్ డేటాను ఉపయోగిస్తాయి; ఖర్చు పరిమితిని విధించవు.

### 3. టోకెన్ వినియోగ ఆప్టిమైజేషన్

**OpenAI ఖర్చు నిర్వహణ**:

ఇది UI ప్రివ్యూ కోసం అక్షరాల ఆధారిత అంచనా మాత్రమే, **కాదు** మోడల్ టోకెన్ పరిమితిని ధృవీకరించే సాధనం. ఉత్పత్తి కోడ్‌లో అమలు చేసిన మోడల్‌కు తగిన టోకెనైజర్‌ను ఉపయోగించి, సిస్టమ్ సూచనలు, టూల్ స్కీమాలు, చరిత్ర, అవుట్‌పుట్ బడ్జెట్‌ను పరిగణనలోకి తీసుకోవాలి. వినియోగదారు సందేశం పరిమితిని మించినప్పుడు, నిశ్శబ్దంగా కత్తిరించకుండా తిరస్కరించండి.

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

## పర్యవేక్షణ మరియు పరిశీలన సామర్థ్యం

### 1. సమగ్ర Application Insights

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

### 2. AI-నిర్దిష్ట పర్యవేక్షణ

**AI కొలమానాల కోసం కస్టమ్ డ్యాష్‌బోర్డ్‌లు**:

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

ఈ JSON అనేది అప్లికేషన్ నిర్వచించిన రూపురేఖ మాత్రమే; Azure portalలో దిగుమతి చేసుకోగల డ్యాష్‌బోర్డ్ స్కీమా కాదు. టోకెన్/ఖర్చు క్వెరీలకు మీ యాప్ ఆ ఖచ్చితమైన కస్టమ్ కొలమానాలను పంపాలి; AZD వాటిని సృష్టించదు. మీ వాస్తవ మోడల్ ఎండ్‌పాయింట్‌కు అనుగుణంగా డిపెండెన్సీ ఫిల్టర్‌లను సవరించండి/స్పాన్ పేర్లు.

### 3. ఆరోగ్య తనిఖీలు మరియు అప్‌టైమ్ పర్యవేక్షణ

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

## విపత్తు పునరుద్ధరణ మరియు అధిక లభ్యత

ముందున్న పరీక్షకు ఇప్పటికే ఉన్న App Service `webApp` మరియు Application Insights వనరు అవసరం. ప్రామాణిక లభ్యత పరీక్షలకు ఛార్జీలు ఉంటాయి, చేరుకోగల ఎండ్‌పాయింట్ అవసరం; ప్రైవేట్ యాప్‌లకు తగిన ప్రైవేట్ పర్యవేక్షణ రూపకల్పన అవసరం. URL పింగ్ పరీక్షలు నిలిపివేయబడ్డాయి; వీటిని ఉపయోగించండి [ప్రామాణిక లభ్యత పరీక్షలు](https://learn.microsoft.com/azure/azure-monitor/app/availability).

### 1. బహుళ-ప్రాంత డిప్లాయ్‌మెంట్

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

పర్యావరణ వేరియబుల్‌లు వనరుల స్థానాలను ఎంచుకోవు. IaC ప్రత్యేక ప్రాంతీయ హోస్ట్‌లను ప్రొవిజన్ చేసి, ప్రతి సేవను వీటితో అనుసంధానించాలి `resourceName` లేదా `azd-service-name` ట్యాగ్‌లు. Traffic Manager ఉదాహరణ ఒక **ప్రత్యేక App Service టోపాలజీ** (`primaryAppService`/`secondaryAppService`); ఇది Container Apps ప్రకటనల కోసం రూటింగ్ కాదు. Container Apps‌కు సరిగ్గా కాన్ఫిగర్ చేసిన బాహ్య ఎండ్‌పాయింట్ అవసరం/front door, TLS/కస్టమ్ డొమైన్ రూటింగ్, ఆరోగ్య ప్రోబ్‌లు అవసరం.

### 2. డేటా బ్యాకప్ మరియు పునరుద్ధరణ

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

వాల్ట్ మాత్రమే ఏదీ బ్యాకప్ చేయదు. కాన్ఫిగర్ చేయండి **పనిభారానికి ప్రత్యేకమైన, మద్దతు ఉన్న విధానం మరియు బ్యాకప్ ఇన్‌స్టాన్స్**, సోర్స్ అనుమతులు, నిల్వ కాలం, పునరుద్ధరణ పరీక్షలను వీటిని ఉపయోగించి ఏర్పాటు చేయండి [Azure Backup మద్దతు మ్యాట్రిక్స్‌లు](https://learn.microsoft.com/azure/backup/backup-support-matrix). హోస్ట్ చేసిన Azure OpenAI మోడల్ డిప్లాయ్‌మెంట్‌లకు సాధారణ Azure Backup విధానం లేదు. మౌలిక సదుపాయాల/మోడల్ డిప్లాయ్‌మెంట్ నిర్వచనాలను సోర్స్ కంట్రోల్‌లో ఉంచండి; అప్‌లోడ్ చేసిన పత్రాలు, అప్లికేషన్ డేటా, ఫైన్-ట్యూనింగ్ ఆర్టిఫాక్ట్‌లను ప్రతి బ్యాకింగ్ సేవ మద్దతు ఇచ్చే బ్యాకప్/ఎగుమతి ఫీచర్‌లతో రక్షించండి. RPOని నిర్వచించి పరీక్షించండి/RTOని స్పష్టంగా నిర్వచించండి.

## DevOps మరియు CI/CD అనుసంధానం

### 1. GitHub Actions వర్క్‌ఫ్లో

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

ఇది వర్క్‌ఫ్లోలోని **పరీక్ష-మాత్రమే భాగం** ; దీనికి మీరు இவற்றిని உருவாக்கியிருக்க வேண்டும் `requirements.txt`, `tests/`, అలాగే రెండు భద్రతా స్క్రిప్ట్‌లు. ప్రామాణీకరించిన OIDC ప్రొవిజనింగ్‌ను జోడించండి/డిప్లాయ్‌మెంట్ జాబ్‌లను ఇక్కడి నుంచి [CI/CD పైప్‌లైన్ కాన్ఫిగరేషన్](#cicd-pipeline-configuration)తో, `needs: test`విశ్వసనీయ పుష్/మాన్యువల్ ట్రిగ్గర్, రక్షిత GitHub ఎన్విరాన్‌మెంట్‌లతో కలిపి జోడించండి. నమ్మదగని pull request కోడ్‌ను క్లౌడ్ ఆధారాలతో డిప్లాయ్ చేయవద్దు. కొత్త రన్నర్‌లో ఎంచుకున్న స్థానిక AZD ఎన్విరాన్‌మెంట్ ఉండదు; ఎన్విరాన్‌మెంట్‌ను అందించండి/సబ్‌స్క్రిప్షన్/స్థాన ఇన్‌పుట్‌లను ఇచ్చి, కేవలం `azd auth login`కాకుండా `azure/login`.

### 2. మౌలిక సదుపాయాల ధృవీకరణ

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

అంచనా ఫలితం: ఆశించిన అన్ని రకాల వనరులు ఉన్నప్పుడు, పేరుతో పేర్కొన్న మోడల్ డిప్లాయ్‌మెంట్ ప్రొవిజన్ చేయబడినప్పుడు మాత్రమే నిష్క్రమణ కోడ్ సున్నాగా ఉండి, పూర్తయిన సందేశం కనిపిస్తుంది. ఇది ఇన్వెంటరీని తనిఖీ చేస్తుంది/ప్రొవిజనింగ్ స్థితిని; **కానీ** వనరుల ఆరోగ్యం, ఖచ్చితమైన టోపాలజీ, RBAC, నెట్‌వర్క్ చేరువ లేదా మోడల్ ప్రవర్తనను కాదు. మీ ఆర్కిటెక్చర్‌కు తగినట్లుగా ఆశించిన రకాల వనరులను మార్చి, ఆపై వేరుగా ప్రామాణీకరించిన అప్లికేషన్ సిద్ధత పరీక్షను నిర్వహించండి.

## ఉత్పత్తి సిద్ధత చెక్‌లిస్ట్

### భద్రత ✅
- [ ] అన్ని సేవలు మేనేజ్‌డ్ ఐడెంటిటీలను ఉపయోగిస్తున్నాయి
- [ ] సీక్రెట్‌లు Key Vaultలో నిల్వ చేయబడ్డాయి
- [ ] ప్రైవేట్ ఎండ్‌పాయింట్‌లు కాన్ఫిగర్ చేయబడ్డాయి
- [ ] నెట్‌వర్క్ భద్రతా సమూహాలు అమలు చేయబడ్డాయి
- [ ] కనిష్ఠ అనుమతులతో RBAC
- [ ] పబ్లిక్ ఎండ్‌పాయింట్‌లపై WAF ప్రారంభించబడింది

### పనితీరు ✅
- [ ] ఆటో-స్కేలింగ్ కాన్ఫిగర్ చేయబడింది
- [ ] క్యాషింగ్ అమలు చేయబడింది
- [ ] లోడ్ బ్యాలెన్సింగ్ ఏర్పాటు చేయబడింది
- [ ] స్థిర కంటెంట్ కోసం CDN
- [ ] డేటాబేస్ కనెక్షన్ పూలింగ్
- [ ] టోకెన్ వినియోగం ఆప్టిమైజ్ చేయబడింది

### పర్యవేక్షణ ✅
- [ ] Application Insights కాన్ఫిగర్ చేయబడింది
- [ ] కస్టమ్ కొలమానాలు నిర్వచించబడ్డాయి
- [ ] హెచ్చరిక నియమాలు ఏర్పాటు చేయబడ్డాయి
- [ ] డ్యాష్‌బోర్డ్ సృష్టించబడింది
- [ ] ఆరోగ్య తనిఖీలు అమలు చేయబడ్డాయి
- [ ] లాగ్ నిల్వ విధానాలు

### విశ్వసనీయత ✅
- [ ] బహుళ-ప్రాంత డిప్లాయ్‌మెంట్
- [ ] బ్యాకప్ మరియు పునరుద్ధరణ ప్రణాళిక
- [ ] సర్క్యూట్ బ్రేకర్‌లు అమలు చేయబడ్డాయి
- [ ] రీట్రై విధానాలు కాన్ఫిగర్ చేయబడ్డాయి
- [ ] వైఫల్యాన్ని సజావుగా ఎదుర్కోవడం
- [ ] ఆరోగ్య తనిఖీ ఎండ్‌పాయింట్‌లు

### ఖర్చు నిర్వహణ ✅
- [ ] బడ్జెట్ హెచ్చరికలు కాన్ఫిగర్ చేయబడ్డాయి
- [ ] వనరుల సరైన పరిమాణం
- [ ] Dev/test డిస్కౌంట్‌లు వర్తింపజేయబడ్డాయి
- [ ] రిజర్వ్‌డ్ ఇన్‌స్టాన్స్‌లు కొనుగోలు చేయబడ్డాయి
- [ ] ఖర్చు పర్యవేక్షణ డ్యాష్‌బోర్డ్
- [ ] క్రమం తప్పని ఖర్చు సమీక్షలు

### అనుసరణ ✅
- [ ] డేటా నివాస అవసరాలు నెరవేర్చబడ్డాయి
- [ ] ఆడిట్ లాగింగ్ ప్రారంభించబడింది
- [ ] అనుసరణ విధానాలు వర్తింపజేయబడ్డాయి
- [ ] భద్రతా ప్రాథమిక ప్రమాణాలు అమలు చేయబడ్డాయి
- [ ] క్రమం తప్పని భద్రతా అంచనాలు
- [ ] సంఘటన ప్రతిస్పందన ప్రణాళిక

## పనితీరు బెంచ్‌మార్క్‌లు

### ఉదాహరణ ఉత్పత్తి లక్ష్యాలు

ఇవి చర్చించి, లోడ్-పరీక్ష చేయాల్సిన ఉదాహరణ SLOలు మాత్రమే; కొలిచిన బెంచ్‌మార్క్‌లు లేదా హామీలు కావు. ప్రతిస్పందన లేటెన్సీ మోడల్/అవుట్‌పుట్ పొడవుపై ఆధారపడుతుంది; నెలవారీ టోకెన్ ఖర్చు కేవలం టోకెన్ సంఖ్యపై కాకుండా ట్రాఫిక్, ధరలపై ఆధారపడుతుంది.

| కొలమానం | లక్ష్యం | పర్యవేక్షణ |
|--------|--------|------------|
| **ప్రతిస్పందన సమయం** | < 2 సెకన్లు | Application Insights |
| **లభ్యత** | 99.9% | అప్‌టైమ్ పర్యవేక్షణ |
| **లోపాల రేటు** | < 0.1% | అప్లికేషన్ లాగ్‌లు |
| **మోడల్ ఖర్చు** | < $500/నెల (ఉదాహరణ బడ్జెట్) | ఖర్చు నిర్వహణ |
| **ఏకకాల వినియోగదారులు** | 1000+ | 1000+ |
| **పునరుద్ధరణ సమయం** | < 1 గంట | విపత్తు పునరుద్ధరణ పరీక్షలు |

### లోడ్ పరీక్ష

లోడ్-టెస్ట్ స్క్రిప్ట్ కోసం కింది ఇంటర్‌ఫేస్ రూపురేఖ **మీరు అమలు చేయాలి**; ఈ రిపాజిటరీ అందించదు `scripts/load_test.py`. అభ్యర్థన పేలోడ్‌లు, ప్రామాణీకరణ, ప్రాతినిధ్య పనిభారాలు, శాతాలవారీ జాప్యం/లోప నిర్ధారణలు, అలాగే ఖర్చు పరిమితిని ఎంచుకున్న లోడ్-టెస్ట్ సాధనంలో నిర్వచించి, ఆ తర్వాత దాన్ని అమలు చేయండి:

```bash
# Load testing script for AI applications
python scripts/load_test.py \
  --endpoint https://your-ai-app.azurewebsites.net \
  --concurrent-users 100 \
  --duration 300 \
  --ramp-up 60
```

## 🤝 కమ్యూనిటీ ఉత్తమ పద్ధతులు

Microsoft Foundry Discord కమ్యూనిటీ అభిప్రాయాల ఆధారంగా:

### కమ్యూనిటీ నుంచి వచ్చిన అగ్ర సిఫార్సులు:

1. **చిన్నగా ప్రారంభించి, క్రమంగా విస్తరించండి**: ప్రాథమిక SKUలతో ప్రారంభించి, వాస్తవ వినియోగం ఆధారంగా విస్తరించండి
2. **ప్రతిదాన్ని పర్యవేక్షించండి**: మొదటి రోజు నుంచే సమగ్ర పర్యవేక్షణను ఏర్పాటు చేయండి
3. **భద్రతను ఆటోమేట్ చేయండి**: స్థిరమైన భద్రత కోసం ఇన్‌ఫ్రాస్ట్రక్చర్‌ను కోడ్‌గా ఉపయోగించండి
4. **సమగ్రంగా పరీక్షించండి**: మీ పైప్‌లైన్‌లో AI-ప్రత్యేక పరీక్షలను చేర్చండి
5. **ఖర్చుల కోసం ప్రణాళిక చేయండి**: టోకెన్ వినియోగాన్ని పర్యవేక్షించి, ముందుగానే బడ్జెట్ హెచ్చరికలను సెట్ చేయండి

### నివారించాల్సిన సాధారణ తప్పులు:

- ❌ కోడ్‌లో API కీలను హార్డ్‌కోడ్ చేయడం
- ❌ సరైన పర్యవేక్షణను ఏర్పాటు చేయకపోవడం
- ❌ ఖర్చు ఆప్టిమైజేషన్‌ను పట్టించుకోకపోవడం
- ❌ వైఫల్య సందర్భాలను పరీక్షించకపోవడం
- ❌ హెల్త్ చెక్‌లు లేకుండా డిప్లాయ్ చేయడం

## AZD AI CLI కమాండ్‌లు మరియు ఎక్స్‌టెన్షన్‌లు

ఉత్పత్తి AI వర్క్‌ఫ్లోలను సరళీకరించే AI-ప్రత్యేక కమాండ్‌లు, ఎక్స్‌టెన్షన్‌ల సమాహారాన్ని AZD క్రమంగా విస్తరిస్తోంది. ఈ సాధనాలు, AI పనిభారాల స్థానిక అభివృద్ధి మరియు ఉత్పత్తి డిప్లాయ్‌మెంట్ మధ్య ఉన్న అంతరాన్ని పూడుస్తాయి.

> **Foundry GA నవీకరణ (2026-11-09):** ఈ `microsoft.foundry` బండిల్ చేరుకుంది **1.0 / సాధారణ లభ్యతను** న [నవంబర్ 5, 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). ఈ వర్క్‌ఫ్లో కోసం **`azd >= 1.37.0`** ఉపయోగించండి. మునుపటి `azd 1.37.2`, agents beta.23, మరియు evaluations beta.2 సమీక్షను ప్రస్తుత బండిల్ వెర్షన్‌గా కాకుండా, మైగ్రేషన్ చరిత్రగా కింద ఉంచాం. ఇది డాక్యుమెంటేషన్/మూలాల సమీక్ష మాత్రమే; ప్రత్యక్ష డిప్లాయ్‌మెంట్ ధృవీకరణ కాదు, అలాగే ప్రతి ఐచ్ఛిక ఎక్స్‌టెన్షన్, API లేదా ప్రివ్యూ ఫీచర్ GAలో ఉందనే హామీ కూడా కాదు.

### AI కోసం AZD ఎక్స్‌టెన్షన్‌లు

AI-ప్రత్యేక సామర్థ్యాలను జోడించడానికి AZD ఎక్స్‌టెన్షన్ వ్యవస్థను ఉపయోగిస్తుంది. ఎక్స్‌టెన్షన్‌లను ఇన్‌స్టాల్ చేసి నిర్వహించడానికి:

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

**అందుబాటులో ఉన్న AI ఎక్స్‌టెన్షన్‌లు:**

| ఎక్స్‌టెన్షన్ | ఉద్దేశ్యం | స్థితి |
|-----------|---------|--------|
| `microsoft.foundry` | కింద పేర్కొన్న ఏడు ప్రధాన ఎక్స్‌టెన్షన్‌లను ఇన్‌స్టాల్ చేసే మెటా-ప్యాకేజీ; దీనికి స్వంత కమాండ్ గ్రూప్ లేదు | GA బండిల్ 1.0 |
| `azure.ai.agents` | `azd ai agent`: ఏజెంట్ సెటప్, స్థానిక అమలు, నిర్వహణ | చేర్చబడింది; స్వతంత్రంగా వెర్షన్ చేయబడుతుంది |
| `azure.ai.connections` | `azd ai connection`: ప్రాజెక్ట్ కనెక్షన్‌లు | చేర్చబడింది; స్వతంత్రంగా వెర్షన్ చేయబడుతుంది |
| `azure.ai.inspector` | `azd ai inspector`: స్థానిక Agent Inspector UI | చేర్చబడింది; స్వతంత్రంగా వెర్షన్ చేయబడుతుంది |
| `azure.ai.projects` | `azd ai project`: ప్రాజెక్ట్ వనరులు, మోడల్ డిప్లాయ్‌మెంట్‌లు | చేర్చబడింది; స్వతంత్రంగా వెర్షన్ చేయబడుతుంది |
| `azure.ai.routines` | `azd ai routine`: షెడ్యూల్‌లు, ట్రిగ్గర్‌లు | చేర్చబడింది; స్వతంత్రంగా వెర్షన్ చేయబడుతుంది |
| `azure.ai.skills` | `azd ai skill`: పునర్వినియోగించగల ప్రవర్తనా మార్గదర్శకాలు | చేర్చబడింది; స్వతంత్రంగా వెర్షన్ చేయబడుతుంది |
| `azure.ai.toolboxes` | `azd ai toolbox`: వెర్షన్ చేసిన సాధనాల సమాహారాలు | చేర్చబడింది; స్వతంత్రంగా వెర్షన్ చేయబడుతుంది |
| `azure.ai.evaluations` | మూల్యాంకన డేటాసెట్‌లు, మూల్యాంకకాలు, eval గ్రూపులు, రన్‌లు | ప్రత్యేకంగా ఇన్‌స్టాల్ చేయాలి/విడుదల |
| `azure.ai.dataset` | డేటాసెట్ నమోదు, వెర్షనింగ్ | ప్రత్యేకంగా ఇన్‌స్టాల్ చేయాలి/విడుదల |
| `azure.ai.finetune` | Foundry మోడల్ ఫైన్-ట్యూనింగ్ | ప్రత్యేకంగా ఇన్‌స్టాల్ చేయాలి/విడుదల |
| `azure.ai.models` | Foundry కస్టమ్ మోడల్‌లు | ప్రత్యేకంగా ఇన్‌స్టాల్ చేయాలి/విడుదల |

ఇన్‌స్టాల్ చేయడం `azure.ai.agents` వ్యక్తిగతంగా చేయడం ఇప్పటికీ సాధ్యమే, అలాగే దాని డిపెండెన్సీలను ఇన్‌స్టాల్ చేస్తుంది; GA వర్క్‌ఫ్లో కోసం ఈ కోర్సు డిఫాల్ట్‌గా బండిల్‌ను ఉపయోగిస్తుంది. బండిల్ GA కావడం వల్ల అందులోని భాగాల ఐచ్ఛిక ఫీచర్‌లన్నీ విడుదల స్థితి పరంగా GA అవుతాయని అర్థం కాదు. చూడండి [ఎక్స్‌టెన్షన్ ప్యాకేజింగ్ మరియు ధృవీకరణ](https://learn.microsoft.com/azure/foundry/agents/how-to/install-cli-foundry-extensions) మరియు వాటిని ఉపయోగించే ముందు ఇన్‌స్టాల్ చేసిన కమాండ్ సహాయాన్ని పరిశీలించండి.

> ముందుగా ప్రధాన CLIని దీనితో అప్‌గ్రేడ్ చేయండి `azd update` లేదా సంబంధిత [ఇన్‌స్టాలేషన్/నవీకరణ పద్ధతిని](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd), ఆపై అమలు చేయండి `azd ext upgrade microsoft.foundry`. అవసరమైనప్పుడు విడిగా ఇన్‌స్టాల్ చేసిన evaluations‌ను దీనితో నవీకరించండి `azd ext upgrade azure.ai.evaluations`. ప్రధాన `azd upgrade` కమాండ్ లేదు. ఉత్పత్తి ఆటోమేషన్‌లో స్వతంత్రంగా వెర్షన్ చేసిన ఎక్స్‌టెన్షన్‌లను నమోదు చేసి సమీక్షించండి; అప్‌గ్రేడ్ చేయడం వల్ల పాత కాన్ఫిగరేషన్ స్వయంచాలకంగా మైగ్రేట్ కాదు.

### ఇటీవలి విడుదల మార్పులు మరియు పరిష్కారాలు

| విడుదల | ఈ కోర్సుకు చేసిన మార్పులు |
|---------|------------------------------|
| `microsoft.foundry` 1.0 GA (2026-11-05) | ఏడు ఎక్స్‌టెన్షన్‌ల బండిల్‌ను డిఫాల్ట్‌గా ఉపయోగించండి; ఏజెంట్/డిప్లాయ్‌మెంట్ సెట్టింగ్‌లను `azure.yaml`లో ఉంచండి, Agent Inspectorతో స్థానికంగా పరీక్షించండి, అలాగే రిమోట్ Foundry బిల్డ్ కోసం కోడ్‌ను అప్‌లోడ్ చేయండి. evaluations‌ను విడిగా ఇన్‌స్టాల్ చేసి, CI రన్నర్‌లలో అవసరమైన ఎక్స్‌టెన్షన్‌లను మళ్లీ ఇన్‌స్టాల్ చేయండి. |
| `azd 1.37.0` | స్థిరమైన deployment-preview APIలను జోడించి, సంబంధం లేని `azure.yaml` సెట్టింగ్‌లను తిరిగి రాసే ఎక్స్‌టెన్షన్ సవరణల సమస్యను పరిష్కరిస్తుంది. |
| `azd 1.37.1` | ఎక్స్‌టెన్షన్‌ల అంతటా Ctrl+C సంకేత ప్రసారాన్ని సరిచేసి, రద్దు/సమయ పరిమితులను సాధారణ వైఫల్యాల నుంచి వేరు చేస్తుంది. |
| `azd 1.37.2` | ప్రొవిజనింగ్ ధృవీకరణను మెరుగుపరుస్తుంది: కీలక హెచ్చరికలు డిఫాల్ట్‌గా **లేదు**, అని ఉంటాయి; పర్యవేక్షణ లేని రన్‌లలో నిర్ధారణ లేకపోతే వైఫల్యంగా పరిగణిస్తాయి, అలాగే రద్దు చేసినప్పుడు ప్రొవిజన్ అనంతర హుక్స్‌ను దాటవేస్తాయి. Alpha ఫీచర్ ప్రారంభించినప్పుడు Deployment Stacks deny జాబితాల్లో పరిష్కరించని ఎన్విరాన్‌మెంట్ విలువల సమస్యనూ సరిచేస్తుంది. |
| Agents `beta.22` | మూల్యాంకనాన్ని `azd ai eval`కు మైగ్రేట్ చేస్తుంది, ఆప్టిమైజేషన్‌ను GA v1 APIకి మారుస్తుంది, బహువచన `toolboxes`ను తప్పనిసరి చేస్తుంది, అలాగే managed-harness, voice, మరియు దీర్ఘకాలిక ప్రివ్యూ ఆప్ట్-ఇన్‌లను వేరు చేస్తుంది. ఎన్విరాన్‌మెంట్-ప్రత్యేక మోడల్ ఎంపిక, toolbox ప్రామాణీకరణ సమస్యలను సరిచేస్తుంది. |
| Agents `beta.23` | ను అందుబాటులోకి తెస్తుంది; A2A 0.3 సమాధాన అవుట్‌పుట్, చెల్లని prompt-agent పాత్‌లు `init --harness`లను సరిచేస్తుంది/ఇన్‌ఫ్రాస్ట్రక్చర్ లేయర్‌లలోని మాడ్యూల్‌లు, యాక్టివేషన్-టైమ్‌అవుట్ నిర్ధారణలు, అలాగే నిలుపుకున్న డెవలపర్ RBAC హెచ్చరికలు. |
| Evaluations `beta.2` | camelCase మూల్యాంకన కాన్ఫిగరేషన్‌ను తప్పనిసరి చేస్తుంది, స్టాటిక్/సిమ్యులేటెడ్ సంభాషణ రచన, స్పష్టమైన స్థానిక ఫైల్ మూలాలను జోడిస్తుంది; డేటాసెట్ గుర్తింపు/వెర్షన్ నిర్వహణ, నాణ్యత-గేట్ లెక్కలు, విఫలమైన రన్‌ల నిర్ధారణలను సరిచేస్తుంది. |

ఏజెంట్ యాక్టివేషన్ సమయ పరిమితి **కాదు** డిప్లాయ్‌మెంట్ విఫలమైందని నిరూపించదు: మళ్లీ ప్రయత్నించే ముందు ప్రయత్నించిన వెర్షన్, దాని స్థితిని పరిశీలించండి. ప్రొవిజనింగ్ విజయవంతమైనా డెవలపర్ RBAC హెచ్చరికలు అలాగే ఉండవచ్చు; ఆ డెవలపర్‌గా ప్రారంభించే ముందు లేని యాక్సెస్‌ను పరిష్కరించండి.

పై బీటా వరుసలు మునుపటి పరిష్కారాలు, మైగ్రేషన్ సరిహద్దులను వివరిస్తాయి; కొత్త ప్రాజెక్ట్‌లను ఆ వెర్షన్‌లకు పిన్ చేయాలనే అవసరాన్ని కాదు.

మూలాలు: [Foundry GA ప్రకటన](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/), [AZD విడుదలలు](https://github.com/Azure/azure-dev/releases), [agents beta.23 విడుదల](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.23), [agents beta.22 మైగ్రేషన్](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.22), మరియు [evaluations beta.2 విడుదల](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-evaluations_1.0.0-beta.2).

**బండిల్‌లోని `skills` మరియు `connections` ఎక్స్‌టెన్షన్‌లు ఏమిటి?**

ఇవి ప్రధాన బండిల్‌తో ఇన్‌స్టాల్ అవుతాయి, కానీ వేర్వేరు ప్రయోజనాల కోసం ఉపయోగపడతాయి:

- **`azure.ai.skills`** — ఒక **skill** ఏజెంట్‌ల కోసం పునర్వినియోగించగల ప్రవర్తనా మార్గదర్శకాలను ప్యాకేజ్ చేస్తుంది. సమీక్షించిన సూచనలను కాపీ చేయడానికి బదులుగా ఏజెంట్‌ల మధ్య పంచుకోండి. skill స్వయంగా సాధనాన్ని అమలు చేయదు లేదా డేటాకు యాక్సెస్ ఇవ్వదు; సాధనాల అమలుకు toolboxes, అప్లికేషన్ కోడ్ ఉపయోగించండి.
- **`azure.ai.connections`** — ఒక **connection** అనేది మీ Foundry ప్రాజెక్ట్ నుంచి, మీ ఏజెంట్‌లకు అవసరమైన బాహ్య వనరుకు ఉండే నిర్వహిత లింక్—డేటా మూలం (ఉదాహరణకు Azure AI Search), సాధన ఎండ్‌పాయింట్ లేదా మరొక సేవ. కనెక్షన్‌లు *ఎక్కడ* మరియు *ఎలా* ఏజెంట్‌లు డేటాను యాక్సెస్ చేస్తారో కేంద్రీకరిస్తాయి; అందువల్ల ఆధారాలు, ఎండ్‌పాయింట్‌లు కోడ్‌లో చెల్లాచెదురుగా కాకుండా, పాలనలో ఉన్న ఒకే చోట ఉంటాయి.

మీ మొదటి ఏజెంట్‌ను డిప్లాయ్ చేయడానికి బండిల్‌లోని ప్రతి సామర్థ్యాన్ని కాన్ఫిగర్ చేయాల్సిన అవసరం లేదు. ఏజెంట్‌లు ప్రవర్తనా మార్గదర్శకాలను పంచుకున్నప్పుడు skills‌ను, బాహ్య వనరులను పంచుకున్నప్పుడు connections‌ను ఉపయోగించండి.

### దీనితో ఏజెంట్ ప్రాజెక్ట్‌లను ప్రారంభించడం `azd ai agent init`

ఈ `azd ai agent init` కమాండ్ Microsoft Foundry ఏజెంట్ ప్రాజెక్ట్‌కు ప్రాథమిక నిర్మాణాన్ని రూపొందిస్తుంది. Python 3.13+ మరియు తాజా uvతో అమలు చేయగల కోడ్-డిప్లాయ్‌మెంట్ ఉదాహరణ కోసం, ఈ [GA హోస్ట్ చేసిన ఏజెంట్ మార్గదర్శినిని](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)అనుసరించండి. కిందివి, **మీ స్వంత** ప్రస్తుత `azure.yaml` ప్రాజెక్ట్ టెంప్లేట్‌ను స్వీకరించడాన్ని ఉదాహరిస్తాయి; పేరుతో పేర్కొన్న స్థానిక టెంప్లేట్‌ను ఈ కోర్సు అందించదు:

```bash
# Initialize a new agent project from a local project template
azd ai agent init --template ./templates/support-agent/azure.yaml

# Initialize and target a specific Foundry project
azd ai agent init --template ./templates/support-agent/azure.yaml --project-id <foundry-project-id>

# Adopt the template into a different directory
azd ai agent init --template ./templates/support-agent/azure.yaml --src ./agents/my-agent
```

**ప్రధాన ఫ్లాగ్‌లు:**

| ఫ్లాగ్ | వివరణ |
|------|-------------|
| `-t, --template` | ఒక `azure.yaml` ప్రాజెక్ట్ డాక్యుమెంట్‌కు పాత్ లేదా మద్దతు ఉన్న GitHub URI |
| `-p, --project-id` | మీ azd ఎన్విరాన్‌మెంట్ కోసం ఉన్న Microsoft Foundry Project ID |
| `-s, --src` | రూపొందించిన ఏజెంట్‌ల కోసం మూల డైరెక్టరీ లేదా ప్రాజెక్ట్‌ను స్వీకరించేటప్పుడు లక్ష్య డైరెక్టరీ |
| `--deploy-mode code` | స్థానిక కంటైనర్ నిర్మించడానికి బదులుగా రిమోట్ Foundry బిల్డ్ కోసం మూలాన్ని అప్‌లోడ్ చేయండి |
| `--model-deployment` | ప్రారంభీకరణ సమయంలో పేరుతో ఉన్న ప్రస్తుత మోడల్ డిప్లాయ్‌మెంట్‌ను మళ్లీ ఉపయోగించండి |
| `--kind` | ఒక `hosted`, `prompt`లేదా ప్రివ్యూ `prompt-voice` ఏజెంట్‌ను ప్రారంభించండి |
| `--harness` | దీనికి ఐచ్ఛిక అమలు హార్నెస్ `--kind prompt`; దీని ప్రివ్యూ ఆప్ట్-ఇన్ అవసరం |
| `-e, --environment` | ఉపయోగించాల్సిన azd ఎన్విరాన్‌మెంట్ |

`--manifest`/`-m` అనేది దీనికి పాతబడిన అలియాస్ `--template`/`-t`; ఫ్లాగ్ పేరు మార్చడం వల్ల పాత మానిఫెస్ట్ ప్రస్తుత ప్రాజెక్ట్ డాక్యుమెంట్‌గా మారదు. `--host containerapp` ప్రస్తుత agent-init ఫ్లాగ్ కాదు. సాధారణ Container Apps అప్లికేషన్ కోసం, `azd init --template` ని ఉపయోగించి `host: containerapp`.

ను ప్రకటించే టెంప్లేట్‌ను ఉపయోగించండి. ఖచ్చితంగా ఒక `azure.ai.project` సేవ ఉన్న ప్రాజెక్ట్ కోసం, `azd ai agent add support-agent --file ./agents/support-agent.yaml` ప్రొవిజనింగ్ లేదా డిప్లాయ్ చేయకుండా నేరుగా ఏజెంట్ నిర్వచనాన్ని జోడిస్తుంది లేదా నవీకరిస్తుంది. రన్‌టైమ్ కమాండ్‌లు పాత, పరోక్ష `agent.yaml`/AgentManifest మరియు nested service `config:` నిర్వచనాలను తిరస్కరిస్తాయి; వాటిని ప్రస్తుత `azure.ai.agent` సేవకు మైగ్రేట్ చేయండి. init ఒక `cd` తదుపరి దశను చూపిస్తే, దానికి ముందు దాన్ని అమలు చేయండి `azd up`: init మీ షెల్ డైరెక్టరీని మార్చదు.

**ఉత్పత్తి చిట్కా**: ఉపయోగించండి `--project-id` ఇప్పటికే ఉన్న Foundry ప్రాజెక్ట్‌కు నేరుగా కనెక్ట్ చేయడానికి; తద్వారా మీ ఏజెంట్ కోడ్, క్లౌడ్ వనరులు మొదటి నుంచే అనుసంధానంగా ఉంటాయి.

#### ఐచ్ఛిక ప్రివ్యూ ఫీచర్‌లు

Managed harness, voice, మరియు దీర్ఘకాలిక invocation ఫీచర్‌లు డిఫాల్ట్‌గా విడివిడిగా నిలిపివేయబడ్డాయి. మీకు అవసరమైన ఫీచర్‌కు సంబంధించిన స్విచ్‌ను మాత్రమే **షెల్/CI ప్రాసెస్ ఎన్విరాన్‌మెంట్‌లో**, లో కాకుండా `azd env set`:

| ఫీచర్ | ప్రాసెస్ ఎన్విరాన్‌మెంట్ వేరియబుల్ |
|---------|------------------------------|
| Managed harness (`init --kind prompt --harness ...`) | `AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` |
| Voice (`init --kind prompt-voice`) | `AZD_ALPHA_ENABLE_AGENTS_VOICE=true` |
| దీర్ఘకాలిక invocation | `AZD_ALPHA_ENABLE_AGENTS_LONG_RUNNING=true` |

ఉదాహరణకు, సంబంధిత కమాండ్‌ను అమలు చేయడానికి ముందు Bashలో `export AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` లేదా PowerShellలో `$env:AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS = "true"` ఉపయోగించండి. ఒక స్విచ్ మరొక ఫీచర్‌ను ప్రారంభించదు. అన్ని ప్రివ్యూ స్విచ్‌లు, పరిమితుల కోసం [విడుదలైన agents README](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/README.md) చూడండి.

### ఏజెంట్ లైఫ్‌సైకిల్ నిర్వహణ

బండిల్‌లోని `azure.ai.agents` ఎక్స్‌టెన్షన్ స్థానిక పరీక్షలు, డిప్లాయ్ చేసిన ఏజెంట్‌ల నిర్వహణకు మద్దతు ఇస్తుంది. నాణ్యతను కొలవడానికి `azure.ai.evaluations` ను విడిగా ఇన్‌స్టాల్ చేయండి:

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

**ఒక్క చూపులో లైఫ్‌సైకిల్:**

| దశ | కమాండ్ | ఉత్పత్తి వినియోగం |
|-------|---------|----------------|
| స్థానిక పరీక్ష | `azd ai agent run`, ఆపై `azd ai agent invoke --local "Test prompt"` | డిప్లాయ్‌మెంట్‌కు ముందు అభ్యర్థనలు, ప్రతిస్పందనలను పరిశీలించండి; Azure మోడల్ కాల్‌లకు ఇంకా ఛార్జీలు వర్తిస్తాయి |
| డిప్లాయ్ | `azd deploy` | కోడ్ మోడ్‌లో, అప్‌లోడ్ చేసిన మూలాన్ని Foundryలో రిమోట్‌గా బిల్డ్ చేయండి |
| పరీక్షించండి | `azd ai agent invoke` | విడుదలకు ముందు ప్రతిస్పందనలను ధృవీకరించి, జాప్యాన్ని కొలవండి |
| నిర్ధారించండి | `azd ai agent doctor`, `azd ai agent monitor --follow` | సెటప్‌ను తనిఖీ చేయండి/అనుమతులను తనిఖీ చేసి, ఏజెంట్ లాగ్‌లను స్ట్రీమ్ చేయండి |
| పరిశీలించండి | `azd ai agent endpoint show` | ఎండ్‌పాయింట్ ప్రామాణీకరణను సమీక్షించండి/కాన్ఫిగరేషన్; బ్రేకింగ్ మార్పులను ముందుగానే గుర్తించండి |
| కొలవండి | `azd ai eval init`, `generate`, `run start` | పునరావృతమయ్యే మూల్యాంకనాలను నిర్వచించి, డిప్లాయ్ చేసి, అమలు చేయండి |
| మెరుగుపరచండి | `azd ai agent optimize --eval <evaluation-name> --optimize-model <optimizer-deployment>` | ఏజెంట్‌ను ఆప్టిమైజ్ చేయడానికి అనుకూలమైన మూల్యాంకనాన్ని మళ్లీ ఉపయోగించండి |
| పునరుద్ధరించండి | `azd ai agent code download` | ఆడిట్ కోసం ఖచ్చితమైన డిప్లాయ్ చేసిన మూలాన్ని పొందండి/రోల్‌బ్యాక్ |
| విరమించండి | `azd ai agent delete --force` | ఏజెంట్, దాని వెర్షన్‌లను సక్రమంగా తొలగించండి |

> అమలు చేయండి `azd ai agent --help` మీరు ఇన్‌స్టాల్ చేసిన వెర్షన్‌లోని కమాండ్‌లను పరిశీలించడానికి. బండిల్ GAలో ఉంది; స్వతంత్రంగా నియంత్రించే ప్రివ్యూ ఫీచర్‌లకు ఇంకా ఆప్ట్-ఇన్ అవసరం. శుభ్రపరిచే ముందు, ఏజెంట్ తొలగింపును ప్రాజెక్ట్ తొలగింపుతో వేరు చేయండి: `azd down` కొత్తగా సృష్టించిన ప్రాజెక్ట్‌కి చెందిన resource group‌ను తొలగిస్తుంది, కానీ మళ్లీ ఉపయోగించిన ప్రాజెక్ట్ వనరులను అలాగే ఉంచుతుంది. ఈ [శుభ్రపరిచే మార్గదర్శకాన్ని](../chapter-02-ai-development/microsoft-foundry-integration.md#7-clean-up-deliberately).

`endpoint show` హోస్ట్ చేసిన, prompt, voice ఏజెంట్‌లకు మద్దతు ఇస్తుంది; అయితే ఎండ్‌పాయింట్ నవీకరణలు హోస్ట్ చేసిన ఏజెంట్‌లకే పరిమితం, workflow ఏజెంట్‌లకు మద్దతు లేదు. కోడ్ డౌన్‌లోడ్, పైన ఉన్న హోస్ట్ చేసిన ఏజెంట్ విరమణ ఉదాహరణ ప్రతి రకమైన ఏజెంట్‌కు వర్తించే సాధారణ కార్యకలాపాలు కావు.

#### మూల్యాంకన మైగ్రేషన్ మరియు నాణ్యత తనిఖీలు

agents **1.0.0-beta.22 (2026-10-23)**, పాత `azd ai agent eval` కమాండ్‌లు, మునుపటి మూల్యాంకన వర్క్‌ఫ్లోకు బదులుగా మైగ్రేషన్ మార్గదర్శకాన్ని అందిస్తాయి. పాత `eval generate --dataset ...` ఉదాహరణలను కాపీ చేయవద్దు: మూల్యాంకనం ఇప్పుడు దీనికింద ఉంటుంది **`azd ai eval`**.

ప్రారంభించబడిన ఏజెంట్ ప్రాజెక్ట్‌లో, దీనితో ప్రామాణీకరించండి `azd auth login`ఎంచుకున్న వాతావరణాన్ని నిర్ధారించి/Foundry ప్రాజెక్ట్‌ను, అలాగే `azure.ai.evaluations`ను ఇన్‌స్టాల్ చేయండి. మోడల్ ఆధారిత స్కోరింగ్‌కు జడ్జ్ మోడల్ డిప్లాయ్‌మెంట్ అవసరం; జనరేషన్ మరియు సంభాషణ అనుకరణకు వాటి స్వంత మోడల్ ఎంపికలు అవసరం కావచ్చు, అదనపు ఛార్జీలు కూడా విధించబడవచ్చు.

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

GA ప్రకటనలోని ఉదాహరణ కోసం, ఎంచుకోండి **డేటాసెట్ మరియు మూల్యాంకకుడు** మరియు **టర్న్** జనరేషన్ సమయంలో, ఆపై ప్రారంభీకరణ సమయంలో సమీక్షించిన ఆ ఆస్తులను మరియు ఒక జడ్జ్ మోడల్‌ను ఎంచుకోండి. జనరేట్ చేసిన ఆస్తులు ఇప్పటికే నమోదు అయ్యాయని ఊహించకుండా, చూపిన తదుపరి దశలను అనుసరించండి. కొత్త డేటాను జనరేట్ చేయకుండా ఇప్పటికే సమీక్షించిన డేటాసెట్‌ను ఉపయోగించి కూడా ప్రారంభించవచ్చు/రుబ్రిక్‌ను. మూల్యాంకన కాన్ఫిగరేషన్ సాధారణంగా ఇక్కడ ఉంటుంది `evals/azure.eval.yaml`లో, దీనిని `azure.ai.eval` సర్వీస్ ఇక్కడ `azure.yaml`లో సూచిస్తుంది. కీలకు **camelCase** (`evaluationLevel`, `maxSamples`, `initializationParameters`, `dataMapping`)ఉంటుంది; పాత snake_case కాన్ఫిగరేషన్ కీలను తిరస్కరిస్తారు. సూచించిన కాన్ఫిగరేషన్‌లోని పాత్‌లు రిపోజిటరీ రూట్‌కు కాకుండా, ఆ ఫైల్‌కు సంబంధించి పరిష్కరించబడతాయి.

సంభాషణ మూల్యాంకనాల కోసం, ఎంచుకోండి **స్టాటిక్** ఏజెంట్‌ను అమలు చేయకుండా పూర్తయిన ట్రాన్స్‌క్రిప్ట్‌లకు స్కోర్ ఇవ్వడానికి, లేదా **అనుకరణ** సన్నివేశ సీడ్‌ల నుంచి సంభాషణలను రూపొందించడానికి. అనుకరణకు ఏజెంట్ టార్గెట్, సిమ్యులేటర్ మోడల్, అలాగే వేరొక జడ్జ్ మోడల్ ఎంపిక అవసరం. పర్యవేక్షణ లేకుండా అమలు చేసే కమాండ్ల కోసం, ఇక్కడ సూచించిన ఇన్‌పుట్‌లను అందించండి `azd ai eval init --help` మరియు `azd ai eval generate --help`; జనరేషన్ మోడల్‌నే జడ్జ్ లేదా సిమ్యులేటర్ మోడల్ అని ఊహించవద్దు.

CI కోసం, స్పష్టమైన నాణ్యత విధానాన్ని కాన్ఫిగర్ చేయడానికి `azd ai eval run start --help` (`--fail-on`) ను ఉపయోగించి, హోస్ట్ నిష్క్రమణ విలువ సున్నా కాకపోతే వైఫల్యంగా పరిగణించండి. అమలు పూర్తయిందంటే నాణ్యతలో ఉత్తీర్ణత సాధించినట్లుకాదు. విఫలమైన/ఎర్రర్ వచ్చిన వరుసలు మరియు డయాగ్నస్టిక్‌లను పరిశీలించండి; ఫలితాల లెక్కలు లేకపోవడం లేదా సరిపోలకపోవడం విజయానికి ఆధారం కాదు. నమోదు చేసిన డేటాసెట్‌లు తమ సర్వీస్ గుర్తింపును మరియు/వెర్షన్‌ను నిలుపుకుంటాయి; `--max-samples` నమోదు చేసిన డేటాసెట్‌ను ఉపసమితిగా ఎంచుకోలేదు. ఉద్దేశపూర్వకంగా చిన్న డేటాసెట్‌ను ప్రచురించండి లేదా మద్దతు ఉన్న స్థానిక ఫైల్ మూలాన్ని ఉపయోగించండి.

```bash
# Example CI policy: at least 90% of all test cases must pass
azd ai eval run start --eval quality --wait --no-prompt --fail-on "pass-rate=0.9"
```

పాస్-రేట్ గేట్‌లో ఉత్తీర్ణమైన టెస్ట్ కేసుల సంఖ్యను మొత్తం టెస్ట్ కేసుల సంఖ్యతో భాగిస్తారు; విఫలమైన, ఎర్రర్ వచ్చిన, దాటవేసిన, అలాగే ఇతరత్రా ఉత్తీర్ణం కాని వరుసలన్నీ ఈ రేటును తగ్గిస్తాయి. తీర్పు అందుబాటులోకి రాకముందే తిరిగి వచ్చే `--no-wait`తో గేట్‌ను కలిపి ఉపయోగించవద్దు.

#### ఆప్టిమైజేషన్ కాన్ఫిగరేషన్ మైగ్రేషన్

ఆప్టిమైజేషన్ ఇప్పుడు GA v1 APIని ఉపయోగిస్తుంది. అనుకూలమైన **టర్న్-స్థాయి, డేటాసెట్ ఆధారిత** మూల్యాంకనాన్ని కొత్త వర్క్‌ఫ్లోలో మళ్లీ ఉపయోగించడానికి:

```bash
# Replace placeholders with the evaluation name and optimizer model deployment
azd ai agent optimize --eval-config ./evals/azure.eval.yaml --eval <evaluation-name> --optimize-model <optimizer-deployment>
```

`--eval` మూల్యాంకనాన్ని ఎంచుకుంటుంది; `--eval-config` దాని కాన్ఫిగరేషన్ ఫైల్‌ను ఎంచుకుంటుంది (ఫైల్ ఆధారిత నిర్వచనాలతో సహా). `--config` బదులుగా ఒక **స్వతంత్ర ఆప్టిమైజేషన్ API అభ్యర్థనను** YAML లేదా JSONలో తీసుకుంటుంది. పాత ఏజెంట్‌ను పాస్ చేయవద్దు `eval.yaml` లేదా కొత్తదాన్ని `azure.eval.yaml` కు `--config`కి, అలాగే `--config` ను `--eval`/`--eval-config`తో కలపవద్దు. సంభాషణ, ట్రేస్ ఆధారిత లేదా అనుకరణ మూల్యాంకనాలు డేటాసెట్ ఆధారిత ఆప్టిమైజేషన్ షార్ట్‌కట్‌కు పరస్పరం మార్చి ఉపయోగించదగినవి కావు; ఆ సందర్భాల కోసం మద్దతు ఉన్న ఆప్టిమైజేషన్ అభ్యర్థన ఫార్మాట్‌ను ఉపయోగించండి. అభ్యర్థులను వర్తింపజేయడానికి లేదా డిప్లాయ్ చేయడానికి ముందు సమీక్షించండి.

ఖచ్చితమైన ఎంపికల కోసం, సమీక్షించిన విడుదలకు సంబంధించిన [మూల్యాంకనాల సూచనను](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-evaluations_1.0.0-beta.2/cli/azd/extensions/azure.ai.evaluations/README.md) మరియు [సమీక్షించిన విడుదలకు సంబంధించిన ఆప్టిమైజేషన్ కమాండ్ సోర్స్‌ను](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/internal/cmd/optimize.go) చూడండి.

#### హోస్ట్ చేసిన ఏజెంట్ డిప్లాయ్‌మెంట్ ప్రివ్యూ — చదవడానికి మాత్రమే

ఇప్పటికే ఉన్న Foundry-కి అనుసంధానించిన వాతావరణంలో, ఏకీకృత `azure.ai.agent` సర్వీస్‌తో `kind: hosted`డిప్లాయ్ చేయడానికి ముందు మద్దతు ఉన్న కాన్ఫిగరేషన్‌ను పోల్చండి:

```bash
azd deploy <service-name> --preview --no-prompt
```

ఈ ప్రివ్యూ ఏజెంట్‌ను డిప్లాయ్ చేయదు. ఇది పూర్తి ఇన్‌ఫ్రాస్ట్రక్చర్ లేదా/భద్రతా తేడాల నివేదిక కాదు: ప్రాంప్ట్,/వాయిస్,/వర్క్‌ఫ్లో ఏజెంట్‌లు, పాత కాన్ఫిగరేషన్ లేఅవుట్‌లు మరియు కొన్ని హోస్ట్ చేసిన సెట్టింగ్‌లు దీని పరిధిలోకి రావు. ఒక `unknown` ఫలితం డిప్లాయ్ చేయడానికి ఆమోదం కాదు. ప్రత్యేకమైన `azd ai agent deploy` లేదా ఏజెంట్ `--dry-run` కమాండ్ లేదు; ప్రధాన డిప్లాయ్‌మెంట్ వర్క్‌ఫ్లోను ఉపయోగించండి.

### మోడల్ కాంటెక్స్ట్ ప్రోటోకాల్ (MCP) తో `azd mcp`

AZDలో అంతర్నిర్మిత MCP సర్వర్ మద్దతు ఉంది (ఆల్ఫా)దీనివల్ల AI ఏజెంట్‌లు మరియు టూల్స్ ప్రామాణిక ప్రోటోకాల్ ద్వారా మీ Azure వనరులతో పరస్పరం చర్య చేయగలవు:

```bash
# Start the MCP server for your project
azd mcp start

# Review current Copilot consent rules for tool execution
azd copilot consent list
```

MCP సర్వర్ మీ azd ప్రాజెక్ట్ సందర్భాన్ని—వాతావరణాలు, సర్వీస్‌లు, Azure వనరులు—AI ఆధారిత డెవలప్‌మెంట్ టూల్స్‌కు అందిస్తుంది. దీని వల్ల:

- **AI-సహాయక డిప్లాయ్‌మెంట్**: కోడింగ్ ఏజెంట్‌లు మీ ప్రాజెక్ట్ స్థితిని తెలుసుకుని, డిప్లాయ్‌మెంట్‌లను ప్రారంభించగలవు
- **వనరుల గుర్తింపు**: AI టూల్స్ మీ ప్రాజెక్ట్ ఉపయోగించే Azure వనరులను గుర్తించగలవు
- **వాతావరణ నిర్వహణ**: ఏజెంట్‌లు వీటి మధ్య మారగలవు: డెవ్,/స్టేజింగ్,/ప్రొడక్షన్ వాతావరణాలు

### దీనితో ఇన్‌ఫ్రాస్ట్రక్చర్ జనరేషన్ `azd infra generate`

ప్రొడక్షన్ AI పనిభారాల కోసం, ఆటోమేటిక్ ప్రొవిజనింగ్‌పై ఆధారపడకుండా Infrastructure as Codeను రూపొందించి అనుకూలీకరించవచ్చు:

```bash
# Generate supported infrastructure for this project type
azd infra generate
```

మద్దతు ప్రాజెక్ట్/హోస్ట్ మరియు ఇన్‌స్టాల్ చేసిన ప్రొవైడర్‌లపై ఆధారపడి ఉంటుంది; ఇది యాదృచ్ఛిక Azure వనరుల కోసం సాధారణ రివర్స్-ఇంజినీరింగ్ కమాండ్ కాదు, అలాగే Bicep మరియు Terraform రెండింటినీ జనరేట్ చేస్తామనే హామీ కూడా కాదు. అమలు చేయండి `azd infra generate --help` మరియు జనరేట్ అయిన ఫార్మాట్‌ను పరిశీలించండి. మద్దతు ఉన్న చోట, IaCని డిస్క్‌లో రాయడం వల్ల మీరు:
- డిప్లాయ్ చేయడానికి ముందు ఇన్‌ఫ్రాస్ట్రక్చర్‌ను సమీక్షించి ఆడిట్ చేయవచ్చు
- అనుకూల భద్రతా విధానాలను జోడించవచ్చు (నెట్‌వర్క్ నియమాలు, ప్రైవేట్ ఎండ్‌పాయింట్లు)
- ఇప్పటికే ఉన్న IaC సమీక్ష ప్రక్రియలతో అనుసంధానించవచ్చు
- ఇన్‌ఫ్రాస్ట్రక్చర్ మార్పులను అప్లికేషన్ కోడ్‌కు వేరుగా వెర్షన్ కంట్రోల్‌లో ఉంచవచ్చు

### ప్రొడక్షన్ లైఫ్‌సైకిల్ హుక్స్

AZD హుక్స్ ద్వారా డిప్లాయ్‌మెంట్ లైఫ్‌సైకిల్‌లోని ప్రతి దశలో మీ స్వంత లాజిక్‌ను చొప్పించవచ్చు—ప్రొడక్షన్ AI వర్క్‌ఫ్లోలకు ఇది కీలకం:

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

**AI పనిభారాల కోసం సిఫార్సు చేసిన ప్రొడక్షన్ హుక్స్:**

| హుక్ | ఉపయోగ సందర్భం |
|------|----------|
| `preprovision` | AI మోడల్ సామర్థ్యం కోసం సబ్‌స్క్రిప్షన్ కోటాలను ధృవీకరించండి |
| `postprovision` | ప్రైవేట్ కనెక్టివిటీ మరియు అవసరమైన వనరుల అవుట్‌పుట్‌లను నిర్ధారించండి |
| `predeploy` | AI భద్రతా పరీక్షలు అమలు చేయండి, ప్రాంప్ట్ టెంప్లేట్‌లను ధృవీకరించండి |
| `postdeploy` | ఏజెంట్ ప్రతిస్పందనలను స్మోక్ టెస్ట్ చేయండి, మోడల్ కనెక్టివిటీని నిర్ధారించండి |

### CI/CD పైప్‌లైన్ కాన్ఫిగరేషన్

ముందుగా ప్రాజెక్ట్‌ను స్థానికంగా ధృవీకరించి, విజయవంతమైన `azd up`ను పూర్తి చేయండి. ఆపై GitHub Actions లేదా Azure Pipelinesకు సురక్షిత Azure ప్రామాణీకరణతో అనుసంధానించడానికి `azd pipeline config` ను ఉపయోగించండి:

```bash
# Configure CI/CD pipeline (interactive)
azd pipeline config

# Configure with a specific provider
azd pipeline config --provider github
```

ఈ కమాండ్:
- పైప్‌లైన్ గుర్తింపును సృష్టిస్తుంది లేదా కాన్ఫిగర్ చేస్తుంది; అది రూపొందించిన పాత్ర పరిధి మరియు/అనుమతులను సమీక్షించండి, కనీస అనుమతులే ఉన్నాయని ఊహించవద్దు
- ఫెడరేటెడ్ క్రెడెన్షియల్స్‌ను కాన్ఫిగర్ చేస్తుంది (నిల్వ చేసిన సీక్రెట్‌లు లేవు)
- మీ పైప్‌లైన్ నిర్వచన ఫైల్‌ను రూపొందిస్తుంది లేదా నవీకరిస్తుంది
- మీ CI/CD సిస్టమ్‌లో అవసరమైన ఎన్విరాన్‌మెంట్ వేరియబుల్‌లను సెట్ చేస్తుంది

#### దశలవారీగా: మీ మొదటి GitHub Actions పైప్‌లైన్

పని చేస్తున్న azd ప్రాజెక్ట్ నుంచి ప్రతి పుష్‌పై ఆటోమేటిక్ డిప్లాయ్‌మెంట్‌ల వరకు పూర్తి మార్గదర్శకం ఇది.

**1. మీ ప్రాజెక్ట్ GitHubలో ఉందని నిర్ధారించుకోండి**

```bash
git init
git add .
git commit -m "Initial azd project"
gh repo create my-ai-app --private --source=. --push
```

**2. పైప్‌లైన్ కాన్ఫిగరేషన్‌ను అమలు చేయండి**

```bash
azd pipeline config --provider github
```

azd ఇంటరాక్టివ్‌గా:
- ఏ Azure సబ్‌స్క్రిప్షన్ మరియు వాతావరణాన్ని లక్ష్యంగా ఎంచుకోవాలో అడుగుతుంది
- ఒక Entra **యాప్ రిజిస్ట్రేషన్ + సర్వీస్ ప్రిన్సిపల్‌ను సృష్టిస్తుంది** పైప్‌లైన్ కోసం
- ఏర్పాటు చేస్తుంది **ఫెడరేటెడ్ క్రెడెన్షియల్స్‌ను (OIDC)**—ద్వారా, GitHub స్వల్పకాలిక టోకెన్‌లతో Azureకు ప్రామాణీకరించబడుతుంది; **సీక్రెట్‌లు ఏవీ నిల్వ చేయబడవు**
- అవసరమైన **వేరియబుల్‌లను** మీ GitHub రిపోకు పుష్ చేస్తుంది (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`, `AZURE_ENV_NAME`, `AZURE_LOCATION`)

**3. రూపొందించిన వర్క్‌ఫ్లోను అర్థం చేసుకోండి**

మద్దతు ఉన్న టెంప్లేట్ కోసం, కాన్ఫిగర్ చేయండి/సమీక్షించండి `.github/workflows/azure-dev.yml`. కింది Foundry ఉదాహరణలో చెక్అవుట్, OIDC సైన్-ఇన్ మరియు లక్ష్య వాతావరణ సెట్టింగ్‌లు ఉంటాయి; అలాగే రన్నర్‌లో GA బండిల్‌తో పాటు మూల్యాంకనాలను ఇన్‌స్టాల్ చేస్తుంది. మీ యాప్‌కు అవసరమైన టూల్‌చెయిన్ మరియు ఇన్‌ఫ్రాస్ట్రక్చర్ ప్రొవైడర్ అవసరాలను జోడించండి; Terraform కోసం, అది రూపొందించిన సెటప్, రిమోట్-స్టేట్ మరియు ప్రామాణీకరణ దశలను అలాగే ఉంచండి. సమీక్షించిన AZD వెర్షన్‌ను ఎంచుకుని, 1.37.0 లేదా అంతకంటే ఎక్కువ వెర్షన్‌కు పిన్ చేయండి; ఈ భాగంలో ప్రకటనలో పేర్కొన్న కనిష్ట వెర్షన్ ఉపయోగించబడింది.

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

మూల్యాంకన దశకు కమిట్ చేసిన `evals/azure.eval.yaml`అది, దాని సర్వీస్ సూచన `azure.yaml`లో, సమీక్షించిన మరియు సీక్రెట్ కాని టెస్ట్ ఆస్తులు, సూచించిన డేటాసెట్‌లు, మూల్యాంకకులు మరియు మోడల్ డిప్లాయ్‌మెంట్‌లకు పైప్‌లైన్ యాక్సెస్ అవసరం. ఈ దశను ప్రారంభించే ముందు `quality` మూల్యాంకనాన్ని కాన్ఫిగర్ చేయండి; మీ ప్రాజెక్ట్ దాన్ని ఉపయోగించకపోతే ఈ దశను మరియు మూల్యాంకనాల ఇన్‌స్టాలేషన్‌ను రెండింటినీ తొలగించండి. అమలు పూర్తయిందనే ఒక్క విషయం నాణ్యత గేట్ కాదు: ఈ ఉదాహరణలో అన్ని కేసుల్లో కనీసం 90% ఉత్తీర్ణం కావాలి.

ప్రతి దశకు ప్రత్యేక AZD వాతావరణాన్ని మరియు తగిన ఆమోదాలను ఉపయోగించండి. సమకాలీనత సమూహం ఈ వర్క్‌ఫ్లోను మాత్రమే క్రమబద్ధీకరిస్తుంది; అదే ఏజెంట్‌ను నవీకరించే ఇతర టూల్స్ లేదా రిపోజిటరీలను కాదు. పైప్‌లైన్ గుర్తింపుకు అవసరమైన వనరులు మరియు Foundry అనుమతులు ఇవ్వండి; అవసరమైన రన్‌టైమ్ క్రెడెన్షియల్స్‌ను కమిట్ చేసిన కాన్ఫిగరేషన్‌లో కాకుండా సీక్రెట్‌లలో నిల్వ చేయండి. ప్రొవైడర్-నిర్దిష్ట అవసరాల కోసం, చూడండి [పూర్తి Foundry CI/CD మార్గదర్శిని](https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli) .

**4. ఇది పనిచేస్తోందో నిర్ధారించుకోండి**

```bash
# Push a change to trigger the pipeline
git commit -am "Trigger pipeline" --allow-empty
git push
```

మీ GitHub రిపోలోని **Actions** ట్యాబ్‌ను తెరిచి, వర్క్‌ఫ్లో అమలును గమనించండి `azd provision` మరియు `azd deploy` ఆటోమేటిక్‌గా.

> **ఫెడరేటెడ్ క్రెడెన్షియల్స్ ఎందుకు ముఖ్యం:** పాత పైప్‌లైన్‌లు GitHubలో క్లయింట్ సీక్రెట్‌ను నిల్వ చేసేవి. OIDC ఫెడరేటెడ్ క్రెడెన్షియల్స్ ఆ సీక్రెట్‌ను పూర్తిగా తొలగిస్తాయి—రన్‌టైమ్‌లో GitHub స్వల్పకాలిక టోకెన్‌ను అభ్యర్థిస్తుంది; ఇది మరింత సురక్షితమైనదే కాక, రొటేట్ చేయాల్సిన లేదా లీక్ అయ్యే అవకాశం ఉన్నదీ ఏమీ ఉండదు. డిఫాల్ట్‌గా `azd pipeline config` దీన్ని సెటప్ చేస్తుంది.

> **సీక్రెట్‌లు వర్సెస్ వేరియబుల్‌లు:** సున్నితమైనవి కాని గుర్తింపులు (`AZURE_CLIENT_ID`మొదలైనవి) రిపో **వేరియబుల్‌లలోకి వెళ్తాయి**. బిల్డ్ సమయంలో మీ యాప్‌కు నిజంగా సీక్రెట్ అవసరమైతే, దాన్ని GitHub **సీక్రెట్‌గా** జోడించి, దాన్ని ఇలా సూచించండి `${{ secrets.NAME }}`—అయితే రన్‌టైమ్‌లో Key Vault + managed identityకే ప్రాధాన్యత ఇవ్వండి (చూడండి [అధ్యాయం 3](../chapter-03-configuration/authsecurity.md)).

**పైప్‌లైన్ కాన్ఫిగరేషన్‌తో ప్రొడక్షన్ వర్క్‌ఫ్లో:**

```bash
# 1. Set up production environment
azd env new production
azd env set AZURE_OPENAI_CAPACITY 100

# 2. Configure the pipeline
azd pipeline config --provider github

# 3. Review the generated trigger, provisioning/deployment steps, and approvals
```

#### దశలవారీగా: Azure DevOps Pipelines

GitHub Actions కంటే Azure DevOpsనే ఇష్టపడుతున్నారా? azd దీనికి స్థానిక మద్దతు ఇస్తుంది `azdo` ప్రొవైడర్ ద్వారా. విధానం దాదాపు ఒకటే—azd పైప్‌లైన్ ఫైల్‌ను రూపొందిస్తుంది, సర్వీస్ కనెక్షన్‌ను సృష్టిస్తుంది, ప్రామాణీకరణను అనుసంధానిస్తుంది.

**1. మీకు Azure DevOps ప్రాజెక్ట్ ఉందని నిర్ధారించుకోండి**

మీకు ఒక సంస్థ మరియు ఒక ప్రాజెక్ట్ అవసరం `https://dev.azure.com/<your-org>`. Personal Access Tokenను రూపొందించండి (PAT) కు ఈ అనుమతులతో **బిల్డ్ (చదవడం మరియు అమలు చేయడం)**, **కోడ్ (చదవడం మరియు రాయడం)**, మరియు **సర్వీస్ కనెక్షన్‌లు (చదవడం, ప్రశ్నించడం మరియు నిర్వహించడం)** స్కోప్‌లు—azd వాటి కోసం మిమ్మల్ని అడుగుతుంది.

**2. పైప్‌లైన్‌ను కాన్ఫిగర్ చేయండి**

```bash
azd pipeline config --provider azdo
```

azd:
- మీ Azure DevOps సంస్థ మరియు ప్రాజెక్ట్‌ను అడుగుతుంది
- సృష్టిస్తుంది (లేదా మళ్లీ ఉపయోగిస్తుంది) ఒక **సర్వీస్ కనెక్షన్‌ను** సర్వీస్ ప్రిన్సిపల్‌ను ఉపయోగించి Azureకు
- కాన్ఫిగర్ చేస్తుంది **వర్క్‌లోడ్ ఐడెంటిటీ ఫెడరేషన్‌ను (OIDC)** ద్వారా, క్లయింట్ సీక్రెట్ ఏదీ నిల్వ చేయబడదు
- పైప్‌లైన్ నిర్వచనాన్ని కాన్ఫిగర్ చేస్తుంది (సాధారణంగా `.azdo/pipelines/azure-dev.yml`) ప్రాజెక్ట్ పైప్‌లైన్ టెంప్లేట్ నుంచి

**3. రూపొందించిన పైప్‌లైన్‌ను సమీక్షించండి**

ప్రాజెక్ట్ రూపొందించిన పైప్‌లైన్‌ను, దానిలోని **Azure సర్వీస్ కనెక్షన్ మరియు AZD ప్రామాణీకరణ దశలతో సహా ఉపయోగించండి**. అధికారిక [Azure Pipelines సెటప్ మార్గదర్శినిలో](https://learn.microsoft.com/azure/developer/azure-developer-cli/pipeline-azure-pipelines) క్రింద ఇన్‌స్టాలర్ భాగం చూపబడింది; ఇది **ఇన్‌స్టాలేషన్ మాత్రమే**, ప్రామాణీకరణతో నడిచే డిప్లాయ్‌మెంట్ వర్క్‌ఫ్లో కాదు:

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

ఆ టాస్క్ మీ సంస్థలో అందుబాటులో లేకపోతే AZD Azure DevOps ఎక్స్‌టెన్షన్‌ను ఇన్‌స్టాల్ చేయండి. Foundry జాబ్‌ల కోసం, AZD 1.37.0+ ఉందో నిర్ధారించి, రన్నర్‌లో `microsoft.foundry` ను, అలాగే మూల్యాంకనాలు అవసరమైనప్పుడు `azure.ai.evaluations` ను ఇన్‌స్టాల్ చేయండి. ప్రామాణీకరణ లేకుండా సాధారణ `azd provision`/`azd deploy` షెల్ దశలను కాపీ చేయవద్దు: సర్వీస్ కనెక్షన్‌ను కాన్ఫిగర్ చేయడం వల్ల ప్రతి ప్రాసెస్ స్వయంచాలకంగా AZDలోకి లాగిన్ అవదు. రూపొందించిన టెంప్లేట్‌లోని OIDC లాగిన్ మరియు అధీకృత టాస్క్ సందర్భాన్ని అనుసరించండి; ఎంచుకున్న వాతావరణాన్ని/సబ్‌స్క్రిప్షన్/స్థానాన్ని అందించండి.

**4. వేరియబుల్‌లు ఎక్కడి నుంచి వస్తాయి**

azd వాతావరణ విలువలను (`AZURE_ENV_NAME`, `AZURE_LOCATION`, `AZURE_SUBSCRIPTION_ID`) గా నిల్వ చేస్తుంది **Azure DevOpsలోని వేరియబుల్ గ్రూప్‌లో** తద్వారా పైప్‌లైన్ వాటిని చదవగలదు. వీటిని ఇక్కడ చూడవచ్చు మరియు సవరించవచ్చు **Pipelines → Library**.

> **GitHubలో ఉన్నట్లే OIDC ప్రయోజనం:** ఈ `azdo` ప్రొవైడర్ కూడా డిఫాల్ట్‌గా వర్క్‌లోడ్ ఐడెంటిటీ ఫెడరేషన్‌ను కాన్ఫిగర్ చేస్తుంది; అందువల్ల సర్వీస్ కనెక్షన్‌లో క్లయింట్ సీక్రెట్ నిల్వ చేయబడదు—రన్‌టైమ్‌లో Azure DevOps స్వల్పకాలిక టోకెన్‌ను మార్పిడి చేస్తుంది. మీ సంస్థ ఇంకా OIDCని ఉపయోగించలేకపోతే మాత్రమే `--auth-type client-credentials` ను పాస్ చేయండి.

**5. దీన్ని అమలు చేయండి**

```bash
git commit -am "Add Azure DevOps pipeline" --allow-empty
git push
```

తెరవండి **Pipelines** Azure DevOpsలో, అమలును గమనించడానికి `azd provision` మరియు `azd deploy` రన్ చేయండి.

### దీనితో కాంపోనెంట్‌లను జోడించడం `azd add`

ఇప్పటికే ఉన్న ప్రాజెక్ట్‌కు Azure సర్వీస్‌లను దశలవారీగా జోడించండి:

```bash
# Add a new service component interactively
azd add
```

ప్రొడక్షన్ AI అప్లికేషన్‌లను విస్తరించడానికి ఇది ప్రత్యేకంగా ఉపయోగపడుతుంది—ఉదాహరణకు, ఇప్పటికే ఉన్న డిప్లాయ్‌మెంట్‌కు వెక్టర్ సెర్చ్ సర్వీస్, కొత్త ఏజెంట్ ఎండ్‌పాయింట్ లేదా మానిటరింగ్ కాంపోనెంట్‌ను జోడించడం.

## అదనపు వనరులు

- **Azure Well-Architected Framework**: [AI పనిభార మార్గదర్శకం](https://learn.microsoft.com/azure/well-architected/ai/)
- **Microsoft Foundry డాక్యుమెంటేషన్**: [అధికారిక డాక్యుమెంటేషన్](https://learn.microsoft.com/azure/ai-studio/)
- **కమ్యూనిటీ టెంప్లేట్‌లు**: [Azure Samples](https://github.com/Azure-Samples)
- **Discord కమ్యూనిటీ**: [#Azure ఛానెల్](https://discord.gg/microsoft-azure)
- **Azure కోసం ఏజెంట్ స్కిల్స్**: [microsoft/skills.shలోని github-copilot-for-azure](https://skills.sh/microsoft/github-copilot-for-azure) - Azure AI, Foundry, డిప్లాయ్‌మెంట్, ఖర్చు ఆప్టిమైజేషన్ మరియు డయాగ్నస్టిక్‌ల కోసం మళ్లీ ఉపయోగించదగిన ఏజెంట్ స్కిల్స్. మీ ఎడిటర్‌లో ఇన్‌స్టాల్ చేయండి:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

**అధ్యాయాల నావిగేషన్:**
- **📚 కోర్సు హోమ్**: [ప్రారంభకుల కోసం AZD](../../README.md)
- **📖 ప్రస్తుత అధ్యాయం**: అధ్యాయం 8 - ప్రొడక్షన్ మరియు ఎంటర్‌ప్రైజ్ నమూనాలు
- **⬅️ మునుపటి అధ్యాయం**: [అధ్యాయం 7: సమస్య పరిష్కారం](../chapter-07-troubleshooting/debugging.md)
- **⬅️ సంబంధిత అంశాలు**: [AI వర్క్‌షాప్ ల్యాబ్](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 కోర్సు పూర్తయింది**: [ప్రారంభకుల కోసం AZD](../../README.md)

**గుర్తుంచుకోండి**: ప్రొడక్షన్ AI పనిభారాలకు జాగ్రత్తగా ప్రణాళిక, పర్యవేక్షణ మరియు నిరంతర ఆప్టిమైజేషన్ అవసరం. ఈ నమూనాలతో ప్రారంభించి, వాటిని మీ నిర్దిష్ట అవసరాలకు అనుగుణంగా మార్చుకోండి.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->