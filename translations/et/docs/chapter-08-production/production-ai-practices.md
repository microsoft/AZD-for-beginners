# Tootmiskeskkonna AI-töökoormuste head tavad AZD-ga

**Peatükkide navigeerimine:**
- **📚 Kursuse avaleht**: [AZD algajatele](../../README.md)
- **📖 Praegune peatükk**: Peatükk 8 – tootmis- ja ettevõttemustrid
- **⬅️ Eelmine peatükk**: [Peatükk 7: tõrkeotsing](../chapter-07-troubleshooting/debugging.md)
- **⬅️ Seotud peatükk**: [AI-töötoa labor](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 Kursus läbitud**: [AZD algajatele](../../README.md)

## Ülevaade

See juhend selgitab Azure Developer CLI abil loodavate tootmiskeskkonna AI-lahenduste kujundusmustreid (AZD). See on kujundusjuhend, mitte juurutatav rakendus ega tootmiskeskkonna sertifikaat.

**Näidete piirangud:** Kui pole sõnaselgelt öeldud, et näide on terviklik, eeldavad Bicepi koodilõigud parameetreid ja viidatud ressursse ümbritsevast mallist. Näidetest on välja jäetud hosti tõmmised/plaanid, identiteedid, rollimäärangud, DNS, väljundid ja muu vajalik integratsioon. YAML-i teenuseteed ja hook-ide/testskriptid on näitlikud failid, mis tuleb luua **oma rakenduses**; neid kursus ei sisalda. Kasuta alusena töötavat AZD näidet, kompileeri kogu taristu ja testi seda enne tootmiskeskkonda viimist isoleeritud keskkonnas.

## Käsitletavad peamised probleemid

Levinud tootmiskeskkonna murekohad on mitme teenuse juurutamine, identiteedi- ja saladuste haldus, skaleerimine, kulude juhtimine ning seire. Siin ei väideta, kui sageli neid esineb.

## Tootmiskeskkonna arhitektuurimustrid AI jaoks

### Muster 1: mikroteenustel põhinev AI-arhitektuur

**Millal kasutada**: Keerukad, mitme funktsiooniga AI-rakendused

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

**AZD juurutamine**:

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

### Muster 2: sündmustepõhine AI-töötlus

**Millal kasutada**: Pakktöötlus, dokumentide analüüs, asünkroonsed töövood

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

See loob nimeruumide fragmendid, mitte keskused, järjekorrad, tellimused ega Functioni käivitajad. Käivitatav Function vajab ka majutusplaani, käituskeskkonda/salvestusruumi konfiguratsiooni, sellega seotud identiteeti, RBAC-i ja võrgupääsu. Key Vaulti viide vajab saladuse lugemisõigust; lõpp-punkti URL ise pole mandaat.

## AI-agendi seisundi jälgimine

Kui tavaline veebirakendus tõrgub, on sümptomid tuttavad: leht ei laadi, API tagastab vea või juurutamine nurjub. AI-põhised rakendused võivad tõrkuda samadel viisidel, kuid neil võib esineda ka peenemaid probleeme, mis ei anna selgeid veateateid.

See jaotis aitab sul luua AI-töökoormuste seireks mõttemudeli, et teaksid, kust otsida, kui miski ei paista korras olevat.

### Mille poolest erineb agendi seisundi jälgimine tavapärase rakenduse omast

Ka tavarakendustes võib esineda peeneid korrektsusprobleeme. AI-agent lisab tavapärastele kättesaadavuse ja korrektsuse probleemidele vastuste kvaliteedi mittedeterministlikkuse. Käsitle agendi seisundit kahe kihina:

| Kiht | Mida jälgida | Kust vaadata |
|-------|--------------|---------------|
| **Taristu seisund** | Kas teenus töötab? Kas ressursid on ette valmistatud? Kas lõpp-punktid on kättesaadavad? | `azd monitor`, Azure Portali ressursi seisund, konteineri/rakenduse logid |
| **Käitumise seisund** | Kas agent vastab täpselt? Kas vastused saabuvad õigel ajal? Kas mudelit kutsutakse õigesti? | Application Insightsi jäljed, mudelikutse latentsusmõõdikud, vastuste kvaliteedi logid |

Taristu seisund on tuttav – see on sama mis mis tahes azd-rakenduse puhul. Käitumise seisund on uus kiht, mille AI-töökoormused kaasa toovad.

### Kust otsida, kui AI-rakendused ei käitu ootuspäraselt

Kui sinu AI-rakendus ei anna oodatud tulemusi, kasuta seda mõttelist kontroll-loendit:

1. **Alusta põhitõdedest.** Kas rakendus töötab? Kas see pääseb sõltuvustele ligi? Kontrolli `azd monitor` ja ressursi seisundit nagu mis tahes rakenduse puhul.
2. **Kontrolli mudeliühendust.** Kas rakendus kutsub AI-mudelit edukalt? Nurjunud või aegunud mudelikutsed on AI-rakenduste probleemide kõige levinum põhjus ja need kajastuvad rakenduse logides.
3. **Kontrolli sisendeid ja maandamist turvaliselt.** Valed vastused võivad tuleneda otsingust, juhistest, mudeli piirangutest või tööriista käivitamisest. Kasuta juurdepääsuga piiratud ja tundlikust infost puhastatud diagnostikaandmeid; ära luba tootmiskeskkonnas valimatut viipade/ja vastuste logimist.
4. **Vaata üle vastuste latentsus.** AI-mudeli kutsed on tavapärastest API-kutsetest aeglasemad. Kui rakendus tundub aeglane, kontrolli, kas mudeli vastamisajad on pikenenud – see võib viidata piirangutele, võimsuse puudujäägile või piirkondlikule ülekoormusele.
5. **Jälgi kulusignaale.** Ootamatult suur tokenikasutus või API-kutsete arv võib viidata tsüklile, valesti seadistatud viibale või liigsetele korduskatsetele.

Sa ei pea kohe vaatlustööriistu põhjalikult tundma õppima. Peamine on see, et AI-rakendustel on jälgimiseks veel üks käitumise kiht ning azd-i sisseehitatud seire (`azd monitor`) annab lähtepunkti mõlema kihi uurimiseks.

---

## Turvalisuse head tavad

### 1. Null-usaldusel põhinev turvamudel

**Rakendusstrateegia**:
- Teenustevaheline suhtlus toimub ainult autentimisega
- Kõik API-kutsed kasutavad hallatavaid identiteete
- Võrgu isoleerimine privaatsete lõpp-punktidega
- Vähimate õiguste põhimõttel põhinevad juurdepääsukontrollid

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

### 2. Saladuste turvaline haldus

**Key Vaulti integratsioonimuster**:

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

Määra käituskeskkonna identiteedile `Key Vault Secrets User` sobiv ulatus ja seo see hostiga; `enableRbacAuthorization` üksi ei anna juurdepääsu. Eelista OpenAI autentimist hallatava identiteediga, kasutades `disableLocalAuth: true`. Valikuline võtmesaladus on mõistlik vaid siis, kui konto kasutab teadlikult võtit; ettevalmistusprotsessi identiteedil peab olema ka saladuste kirjutamise õigus.

### 3. Võrguturve

**Privaatse lõpp-punkti konfiguratsioon**:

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

Privaatsete lõpp-punktide jaoks on vaja ka privaatseid DNS-i tsoonirühmi/VNeti linke ja rakenduse VNeti integratsiooni. Need ei blokeeri avalikku juurdepääsu automaatselt: pärast privaatühenduse ja juurutuspääsu kontrollimist keela AI-konto avalik võrgupääs selgesõnaliselt.

## Jõudlus ja skaleerimine

### 1. Automaatse skaleerimise strateegiad

**Container Appsi automaatne skaleerimine**:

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

### 2. Vahemällu salvestamise strateegiad

**AI-vastuste Redis-vahemälu**:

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

Azure Cache for Redis Basic/Standard/Premium on [kasutuselt kõrvaldamise teel](https://learn.microsoft.com/azure/azure-cache-for-redis/retirement-faq). Uute lahenduste puhul kasuta Azure Managed Redisit ja selle dokumenteeritud SKU-d, identiteedi- ning TLS-konfiguratsiooni, mitte ära kopeeri seda pärandressurssi uude tootmissüsteemi. Ühendusstringi rida on mittetoimiv kohatäitja, mitte mandaat. Jaga vahemälu võtmed autoriseerimise, mudeli/juhiste ja otsinguväljavõtte versiooni järgi ning määra neile aegumine; ainult päringul põhinev ühine vahemälu võib avaldada teise kasutaja andmeid.

### 3. Koormuse tasakaalustamine ja liikluse haldamine

**Application Gateway koos WAF-iga**:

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

See on osaline lüüsressurss: tegelik juurutus vajab ka lüüsi alamvõrku/IP-konfiguratsiooni, esiotsa IP-aadresse ja porte, TLS-i kuulareid/sertifikaate, taustserveri HTTP-sätteid/sonde, marsruutimisreegleid ja prioriteete ning üle vaadatud WAF-i poliitikat. TLS-i hostinimi/SNI ja autentimine peavad vastama Container Appsi taustserverile.

## 💰 Kulude optimeerimine

### 1. Ressursside suuruse sobivaks valimine

**Keskkonnapõhised konfiguratsioonid**:

Need nimed on **näitlikud kohandatud mallide sisendid**, mitte automaatsed AZD sätted. Seo igaüks neist esmalt `infra/main.parameters.json`/Bicepi ja hosti konfiguratsiooniga. Näiteks kasutab RAG-i näidis `AZURE_SEARCH_SERVICE_SKU` ja `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY`, mitte alltoodud üldisi nimesid. Määra Container Appsi mälule toetatud ühik, näiteks `1Gi` tegelikus ressursis. Rakenda taristumuudatused käsuga `azd up` või `azd provision`; `azd deploy` ei rakenda Bicepi muudatusi üksi.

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

### 2. Kulude seire ja eelarved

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

Asenda näidisadressaadid ja kontrolli ulatuse/õigusi. Eelarvehoiatused põhinevad viivitusega arveldusandmetel ega kehtesta kululimiiti.

### 3. Tokenikasutuse optimeerimine

**OpenAI kuluhaldus**:

See on üksnes märgipõhine ligikaudne arvutus kasutajaliidese eelvaate jaoks, **mitte** mudeli tokenipiirangu kontrollija. Tootmiskood peab kasutama juurutatud mudelile sobivat tokeniseerijat ning arvestama süsteemijuhiste, tööriistade skeemide, vestlusajaloo ja väljundieelarvega. Liiga suur kasutaja sõnum tuleb tagasi lükata, mitte seda märkamatult kärpida.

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

## Seire ja vaadeldavus

### 1. Põhjalik Application Insightsi seadistus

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

### 2. AI-spetsiifiline seire

**AI-mõõdikute kohandatud armatuurlauad**:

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

See JSON on rakenduse määratletud eskiis, mitte Azure Portali imporditav armatuurlaua skeem. Tokeni/kulupäringud eeldavad, et rakendus väljastab täpselt need kohandatud mõõdikud; AZD neid ei loo. Kohanda sõltuvuste filtreid vastavalt tegelikule mudeli lõpp-punktile/jälgede nimed.

### 3. Tervisekontrollid ja tööaja seire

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

## Taastamine avariist ja kõrge käideldavus

Eelnev test eeldab olemasolevat App Service'i `webApp` ja Application Insightsi ressurssi. Standardsete käideldavustestide eest tuleb maksta ning need nõuavad kättesaadavat lõpp-punkti; ainult privaatvõrgus olevad rakendused vajavad sobivat privaatset seirelahendust. URL-i pingitestid on aegunud; kasuta [standardseid käideldavusteste](https://learn.microsoft.com/azure/azure-monitor/app/availability).

### 1. Mitme piirkonna juurutamine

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

Keskkonnamuutujad ei vali ressursside asukohti. Taristu koodina peab ette valmistama eraldi hostid eri piirkondades ja siduma iga teenuse kasutades `resourceName` või `azd-service-name` silte. Traffic Manageri näide kujutab endast **eraldi App Service'i topoloogiat** (`primaryAppService`/`secondaryAppService`), mitte Container Appsi deklaratsioonide jaoks mõeldud marsruutimist. Container Apps vajab sobivalt konfigureeritud välist lõpp-punkti/front doori, TLS-i/kohandatud domeeni marsruutimist ja tervisekontrolle.

### 2. Andmete varundamine ja taastamine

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

Võlv ise ei varunda midagi. Konfigureeri **töökoormusele sobiv toetatud poliitika ja varundusinstants**, lähteõigused, säilitusaeg ja taastetestid, kasutades [Azure Backupi tugimaatrikseid](https://learn.microsoft.com/azure/backup/backup-support-matrix). Majutatud Azure OpenAI mudelijuurutuste jaoks pole üldist Azure Backupi poliitikat. Hoia taristu/ja mudelijuurutuste määratlused lähtekoodihoidlas; kaitse üleslaaditud dokumente, rakenduse andmeid ja peenhäälestuse artefakte vastava salvestusteenuse toetatud varundus-/ja ekspordifunktsioonide abil. Määra RPO ja/RTO selgesõnaliselt ning testi neid.

## DevOpsi ja CI/CD integratsioon

### 1. GitHub Actionsi töövoog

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

See on töövoo **ainult testimiseks mõeldud osa** ning eeldab, et oled loonud `requirements.txt`, `tests/`ja kaks ohutusskripti. Lisa autentitud OIDC-põhised taristu ettevalmistamise/ja juurutamise tööd, kasutades [CI/CD torujuhtme konfiguratsiooni](#cicd-pipeline-configuration), mis sisaldab `needs: test`, usaldatud tõukesündmust/ja käsitsi käivitamist ning kaitstud GitHubi keskkondi. Ära juuruta pilvemandaatidega usaldamata tõmbetaotluse koodi. Uuel käitustaristul pole valitud kohalikku AZD keskkonda; määra keskkonna/tellimuse/ja asukoha sisendid ning kasuta `azd auth login`, mitte ainult `azure/login`.

### 2. Taristu valideerimine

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

Oodatud tulemus: nullist erinev väljumiskood ja lõpetamisteade ainult siis, kui kõik eeldatud tüübid on olemas ja nimetatud mudelijuurutus on ette valmistatud. See kontrollib ressursside loendit/ettevalmistamise olekut, **mitte** ressursside seisundit, täpset topoloogiat, RBAC-i, võrguühenduvust ega mudeli käitumist. Kohanda eeldatavad tüübid oma arhitektuurile ja tee seejärel eraldi autentitud rakenduse valmisoleku test.

## Tootmiskeskkonna valmisoleku kontroll-loend

### Turvalisus ✅
- [ ] Kõik teenused kasutavad hallatavaid identiteete
- [ ] Saladused on talletatud Key Vaulti
- [ ] Privaatsed lõpp-punktid on konfigureeritud
- [ ] Võrguturberühmad on rakendatud
- [ ] RBAC järgib vähimate õiguste põhimõtet
- [ ] Avalikes lõpp-punktides on WAF lubatud

### Jõudlus ✅
- [ ] Automaatne skaleerimine on konfigureeritud
- [ ] Vahemällu salvestamine on rakendatud
- [ ] Koormuse tasakaalustamine on seadistatud
- [ ] Staatilise sisu jaoks on CDN
- [ ] Andmebaasiühenduste koondamine
- [ ] Tokenikasutuse optimeerimine

### Seire ✅
- [ ] Application Insights on konfigureeritud
- [ ] Kohandatud mõõdikud on määratletud
- [ ] Hoiatusreeglid on seadistatud
- [ ] Armatuurlaud on loodud
- [ ] Tervisekontrollid on rakendatud
- [ ] Logide säilitamise poliitikad

### Töökindlus ✅
- [ ] Mitme piirkonna juurutus
- [ ] Varundamise ja taastamise plaan
- [ ] Kaitselülitid on rakendatud
- [ ] Korduskatsete poliitikad on konfigureeritud
- [ ] Sujuv degradeerumine
- [ ] Tervisekontrolli lõpp-punktid

### Kulude haldus ✅
- [ ] Eelarvehoiatused on konfigureeritud
- [ ] Ressursside suurus on sobivaks valitud
- [ ] Dev-/ja testkeskkonna allahindlused on rakendatud
- [ ] Reserveeritud eksemplarid on ostetud
- [ ] Kulude seire armatuurlaud
- [ ] Regulaarsed kulude ülevaatused

### Vastavus ✅
- [ ] Andmete asukohanõuded on täidetud
- [ ] Auditeerimislogimine on lubatud
- [ ] Vastavuspoliitikad on rakendatud
- [ ] Turvalisuse lähtealused on rakendatud
- [ ] Regulaarsed turvahindamised
- [ ] Intsidentidele reageerimise plaan

## Jõudluse võrdlusnäitajad

### Näidislikud tootmiseesmärgid

Need on näitlikud SLO-d, mille üle tuleb läbi rääkida ja mida koormustestida; need pole mõõdetud võrdlusnäitajad ega garantiid. Vastuse latentsus sõltub mudeli/väljundi pikkusest; igakuine tokenikulu sõltub liiklusest ja hindadest, mitte ainult tokenite arvust.

| Mõõdik | Sihtväärtus | Seire |
|--------|--------|------------|
| **Vastamisaeg** | < 2 sekundit | Application Insights |
| **Käideldavus** | 99.9% | Tööaja seire |
| **Veamäär** | < 0.1% | Rakenduse logid |
| **Mudeliga seotud kulu** | < $500/kuu (näidiseelarve) | Kuluhaldus |
| **Samaaegseid kasutajaid** | 1000+ | Koormustestimine |
| **Taasteaeg** | < 1 tund | Katastroofitaaste testid |

### Koormustestimine

Järgnev on koormustesti skripti liidese visand **peate ise rakendama**; see hoidla ei sisalda `scripts/load_test.py`. Määratlege päringu andmekoormused, autentimine, tüüpilised töökoormused, latentsuse protsentiilid/veakontrollid ja kululimiit valitud koormustesti tööriistas enne selle käivitamist:

```bash
# Load testing script for AI applications
python scripts/load_test.py \
  --endpoint https://your-ai-app.azurewebsites.net \
  --concurrent-users 100 \
  --duration 300 \
  --ramp-up 60
```

## 🤝 Kogukonna parimad tavad

Microsoft Foundry Discordi kogukonna tagasiside põhjal:

### Kogukonna peamised soovitused:

1. **Alustage väikselt ja suurendage järk-järgult**: Alustage lihtsate SKU-dega ja suurendage mahtu tegeliku kasutuse põhjal
2. **Jälgige kõike**: Seadistage põhjalik jälgimine kohe algusest peale
3. **Automatiseerige turvalisus**: Kasutage järjepideva turvalisuse tagamiseks taristut koodina
4. **Testige põhjalikult**: Lisage oma konveierisse tehisintellektipõhised testid
5. **Planeerige kulusid**: Jälgige tokenite kasutust ja seadistage eelarvehoiatused varakult

### Levinud vead, mida vältida:

- ❌ API-võtmete kõvakodeerimine koodi
- ❌ Nõuetekohase jälgimise seadistamata jätmine
- ❌ Kulude optimeerimise eiramine
- ❌ Tõrkeolukordade testimata jätmine
- ❌ Juurutamine ilma seisundikontrollideta

## AZD AI CLI käsud ja laiendused

AZD sisaldab üha kasvavat hulka tehisintellektipõhiseid käske ja laiendusi, mis lihtsustavad tehisintellekti töökoormuste tootmiskeskkonna töövooge. Need tööriistad ühendavad tehisintellekti töökoormuste kohaliku arenduse ja tootmiskeskkonda juurutamise.

> **Foundry üldkättesaadavuse (GA) uuendus (2026-11-09):** komplekt saavutas `microsoft.foundry` versiooni **1.0 / üldkättesaadavuse** kuupäeval [5. novembril 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Kasutage selle töövoo jaoks **`azd >= 1.37.0`** Varasem `azd 1.37.2`, agentide beta.23 ja hindamiste beta.2 ülevaade on allpool säilitatud migratsiooniajaloo, mitte praeguse komplekti versioonina. See on dokumentatsiooni/allikate ülevaatus, mitte aktiivse juurutuse valideerimine ega väide, et iga valikuline laiendus, API või eelversiooni funktsioon on üldkättesaadav.

### AZD tehisintellekti laiendused

AZD kasutab laiendussüsteemi tehisintellektipõhiste võimaluste lisamiseks. Laiendusi saab installida ja hallata järgmiselt:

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

**Saadaolevad tehisintellekti laiendused:**

| Laiendus | Eesmärk | Olek |
|-----------|---------|--------|
| `microsoft.foundry` | Metapakett, mis installib allpool loetletud seitse põhilaiendust; sellel pole oma käsurühma | GA komplekt 1.0 |
| `azure.ai.agents` | `azd ai agent`: agentide seadistamine, kohalik käitamine ja toimingud | Komplektis; versioonihaldus eraldi |
| `azure.ai.connections` | `azd ai connection`: projektide ühendused | Komplektis; versioonihaldus eraldi |
| `azure.ai.inspector` | `azd ai inspector`: kohalik Agent Inspectori kasutajaliides | Komplektis; versioonihaldus eraldi |
| `azure.ai.projects` | `azd ai project`: projekti ressursid ja mudelite juurutused | Komplektis; versioonihaldus eraldi |
| `azure.ai.routines` | `azd ai routine`: ajakavad ja päästikud | Komplektis; versioonihaldus eraldi |
| `azure.ai.skills` | `azd ai skill`: korduskasutatavad käitumisjuhised | Komplektis; versioonihaldus eraldi |
| `azure.ai.toolboxes` | `azd ai toolbox`: versioonitud tööriistakogumid | Komplektis; versioonihaldus eraldi |
| `azure.ai.evaluations` | Hindamisandmestikud, hindajad, hindamisrühmad ja käivitused | Eraldi installimine/väljalase |
| `azure.ai.dataset` | Andmestike registreerimine ja versioonimine | Eraldi installimine/väljalase |
| `azure.ai.finetune` | Foundry mudelite peenhäälestus | Eraldi installimine/väljalase |
| `azure.ai.models` | Foundry kohandatud mudelid | Eraldi installimine/väljalase |

Üksikute laienduste installimine `azure.ai.agents` on endiselt toetatud ja installib sõltuvused; kursuse GA-töövoos on vaikimisi kasutusel komplekt. Komplekti GA-olek ei taga kõigi selle komponentide valikuliste funktsioonide väljalaskeolekut. Vt [laienduste pakendamine ja kontrollimine](https://learn.microsoft.com/azure/foundry/agents/how-to/install-cli-foundry-extensions) ning vaadake nende kasutamise eel installitud käskude spikrit.

> Uuendage esmalt põhikliit, kasutades käsku `azd update` või sobivat [installi/värskendusmeetodit](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)ja seejärel käivitage `azd ext upgrade microsoft.foundry`Vajaduse korral uuendage eraldi installitud hindamislaiendusi käsuga `azd ext upgrade azure.ai.evaluations`. Põhikliendis puudub käsk `azd upgrade` . Salvestage tootmisautomaatikas eraldi versioonitavad laiendused ja vaadake need üle; uuendamine ei migreeri vana konfiguratsiooni automaatselt.

### Viimased väljalaskemuutused ja parandused

| Väljalase | Mõju sellele kursusele |
|---------|------------------------------|
| `microsoft.foundry` GA 1.0 (2026-11-05) | Kasutage vaikimisi seitsme laiendusega komplekti, hoidke agentide/juurutussätteid failis `azure.yaml`, testige kohapeal Agent Inspectoriga ja laadige kood üles Foundry kaugkoostamiseks. Installige hindamislaiendused eraldi ning installige nõutavad laiendused uuesti CI käitusmasinatesse. |
| `azd 1.37.0` | Lisab stabiilsed juurutuse eelvaate API-d ja parandab laienduste muudatused, mis kirjutasid üle sõltumatud `azure.yaml` sätted. |
| `azd 1.37.1` | Parandab Ctrl+C signaali edastamist laienduste vahel ning eristab tühistamise/ajalõppudest ja üldistest tõrgetest. |
| `azd 1.37.2` | Parandab ettevalmistamise valideerimist: kriitiliste hoiatuste vaikeväärtus on **Ei**, ning järelevalveta käivitustes ebaõnnestutakse kinnituseta. Lisaks jäetakse tühistamise korral ettevalmistusjärgsed konksud vahele. Samuti parandatakse Deployment Stacksi keeluloendite lahendamata keskkonnaväärtused, kui see alfafunktsioon on lubatud. |
| Agendid `beta.22` | Viib hindamise üle versioonile `azd ai eval`, muudab optimeerimise GA v1 API kasutamiseks, nõuab mitmuses vormi `toolboxes`ning eraldab hallatud käitusraamistiku, hääle ja pikaajalise käitamise eelversiooni lubamise. Parandab keskkonnaspetsiifilise mudelivaliku ja tööriistakasti autentimise. |
| Agendid `beta.23` | Toob kasutusse `init --harness`; parandab A2A 0.3 vastuse väljundi, vigased prompt-agendi teed/taristu kihtide vahel, aktiveerimise ajalõpu diagnostika ja säilitatud arendaja RBAC-hoiatused. |
| Hindamised `beta.2` | Nõuab hindamiskonfiguratsioonis camelCase'i, lisab staatilise/simuleeritud vestluste koostamise ja selgesõnalised kohalike failide allikad ning parandab andmestiku identiteedi/versioonihalduse, kvaliteedivärava loendused ja nurjunud käivituste diagnostika. |

Agendi aktiveerimise ajalõpp ei **tõesta** juurutuse nurjumist: kontrollige enne uuesti proovimist käivitatud versiooni ja selle olekut. Arendaja RBAC-hoiatused võivad jääda alles ka siis, kui ettevalmistamine õnnestub; enne selle arendajana käivitamist lahendage puuduva juurdepääsu probleem.

Ülaltoodud beetaversioonide read kirjeldavad varasemaid parandusi ja migratsioonipiire, mitte nõuet kinnitada uued projektid nendele versioonidele.

Allikad: [Foundry GA teadaanne](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/), [AZD väljalasked](https://github.com/Azure/azure-dev/releases), [agentide beta.23 väljalase](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.23), [agentide beta.22 migratsioon](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.22)ja [hindamiste beta.2 väljalase](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-evaluations_1.0.0-beta.2).

**komplekti kuuluvad laiendused `skills` ja `connections` laiendused?**

Need installitakse põhikomplektiga, kuid neil on eri otstarve:

- **`azure.ai.skills`** — **oskus** sisaldab agentide jaoks korduskasutatavaid käitumisjuhiseid. Jagage kontrollitud juhiseid agentide vahel, selle asemel et neid kopeerida. Oskus ei rakenda ise tööriista ega anna juurdepääsu andmetele; tööriistade käitamiseks kasutage tööriistakaste ja rakenduse koodi.
- **`azure.ai.connections`** — **ühendus** on hallatud link Foundry projekti ja agentidele vajaliku välise ressursi vahel — näiteks andmeallika (nagu Azure AI Search), tööriista lõpp-punkti või muu teenuse vahel. Ühendused koondavad *kus* ja *kuidas* agendid andmetele juurde pääsevad, nii et mandaadid ja lõpp-punktid asuvad ühes hallatud kohas, mitte laiali koodis.

Esimese agendi juurutamiseks ei pea te kõiki komplekti võimalusi seadistama. Kasutage oskusi siis, kui agendid jagavad käitumisjuhiseid, ja ühendusi siis, kui nad kasutavad samu väliseid ressursse.

### Agendiprojektide lähtestamine käsuga `azd ai agent init`

Käsk `azd ai agent init` loob Microsoft Foundry agendiprojekti alusstruktuuri. Käivitatava koodijuurutuse näite jaoks, mis kasutab Python 3.13+ ja ajakohast uv-d, järgige [GA-hostitud agendi juhendit](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Allolevad käsud näitavad hoopis, kuidas võtta kasutusele **enda** praegune `azure.yaml` projektimall; kursus ei sisalda nimetatud kohalikku malli:

```bash
# Initialize a new agent project from a local project template
azd ai agent init --template ./templates/support-agent/azure.yaml

# Initialize and target a specific Foundry project
azd ai agent init --template ./templates/support-agent/azure.yaml --project-id <foundry-project-id>

# Adopt the template into a different directory
azd ai agent init --template ./templates/support-agent/azure.yaml --src ./agents/my-agent
```

**Olulised lipud:**

| Lipp | Kirjeldus |
|------|-------------|
| `-t, --template` | Tee või toetatud GitHubi URI, mis viitab `azure.yaml` projekti dokumendile |
| `-p, --project-id` | Olemasoleva Microsoft Foundry projekti ID teie azd keskkonna jaoks |
| `-s, --src` | Genereeritud agentide lähtekataloog või projekti kasutuselevõtmisel sihtkataloog |
| `--deploy-mode code` | Laadib lähtekoodi üles Foundry kaugkoostamiseks kohaliku konteineri koostamise asemel |
| `--model-deployment` | Kasutab lähtestamisel uuesti nimetatud olemasolevat mudelijuurutust |
| `--kind` | Lähtesta `hosted`, `prompt`või eelvaateversiooni `prompt-voice` agent |
| `--harness` | Valikuline käitusraamistik jaoks `--kind prompt`; nõuab selle eelvaate lubamist |
| `-e, --environment` | Kasutatav azd keskkond |

`--manifest`/`-m` on käsu `--template`/`-t`aegunud alias; lipu ümbernimetamine ei teisenda vana manifesti ajakohaseks projektidokumendiks. `--host containerapp` ei ole kehtiv agendi lähtestamise lipp. Tavalise Container Appsi rakenduse jaoks kasutage `azd init --template` malliga, mis määratleb `host: containerapp`.

Olemasoleva projektiga, milles on täpselt üks `azure.ai.project` teenus, `azd ai agent add support-agent --file ./agents/support-agent.yaml` lisab või uuendab otsest agendi määratlust, ilma et ressursse ette valmistataks või juurutataks. Käitusaja käsud lükkavad tagasi vanad kaudsed `agent.yaml`/AgentManifesti ja pesastatud teenuse `config:` määratlused; viige need üle ajakohasele `azure.ai.agent` teenusele. Kui init kuvab `cd` järgmise sammu, käivitage see enne käsku `azd up`: init ei muuda teie shelli töökataloogi.

**Tootmisnõuanne**: Kasutage käsku `--project-id` otse olemasoleva Foundry projektiga ühenduse loomiseks, et siduda agendi kood ja pilveressursid algusest peale.

#### Valikulised eelvaatefunktsioonid

Hallatud käitusraamistik, hääl ja pikaajaline käitamine on vaikimisi eraldi välja lülitatud. Määrake ainult vajaliku funktsiooni lüliti **shelli/CI protsessi keskkonnas**, mitte käsuga `azd env set`:

| Funktsioon | Protsessi keskkonnamuutuja |
|---------|------------------------------|
| Hallatud käitusraamistik (`init --kind prompt --harness ...`) | `AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` |
| Hääl (`init --kind prompt-voice`) | `AZD_ALPHA_ENABLE_AGENTS_VOICE=true` |
| Pikaajaline käitamine | `AZD_ALPHA_ENABLE_AGENTS_LONG_RUNNING=true` |

Näiteks kasutage käsku `export AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` Bashis või `$env:AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS = "true"` PowerShellis enne vastava käsu käivitamist. Ühe lüliti lubamine ei luba teisi. Kõikide eelvaate lülitite ja piirangute kohta vt [väljalastud agentide README-faili](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/README.md) .

### Agendi elutsükli haldamine

Komplekti `azure.ai.agents` laiendus toetab kohalikku testimist ja juurutatud agentide toiminguid. Kvaliteedi mõõtmiseks installige `azure.ai.evaluations` eraldi:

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

**Elutsükkel lühidalt:**

| Etapp | Käsk | Kasutamine tootmiskeskkonnas |
|-------|---------|----------------|
| Kohalik test | `azd ai agent run`, seejärel `azd ai agent invoke --local "Test prompt"` | Kontrollige päringuid ja vastuseid enne juurutamist; Azure'i mudelikutsed on endiselt tasulised |
| Juuruta | `azd deploy` | Koodirežiimis koostage üles laaditud lähtekood Foundrys kaugteel |
| Testi | `azd ai agent invoke` | Kontrollige vastuseid ja mõõtke latentsust enne väljalaset |
| Diagnosti | `azd ai agent doctor`, `azd ai agent monitor --follow` | Kontrollige seadistuse/õigusi ja voogedastage agendi logisid |
| Kontrolli | `azd ai agent endpoint show` | Vaadake üle lõpp-punkti autentimise/konfiguratsioon; tuvastage varakult ühildumatud muudatused |
| Mõõda | `azd ai eval init`, `generate`, `run start` | Määratlege, juurutage ja käivitage korduvaid hindamisi |
| Täiusta | `azd ai agent optimize --eval <evaluation-name> --optimize-model <optimizer-deployment>` | Kasutage agendi optimeerimiseks ühilduvat hindamist uuesti |
| Taasta | `azd ai agent code download` | Hankige auditeerimiseks täpselt juurutatud lähtekood/ja tagasipööramine |
| Eemalda | `azd ai agent delete --force` | Eemaldage agent ja selle versioonid puhtalt |

> Käivitage käsk `azd ai agent --help` oma installitud versiooni käskude vaatamiseks. Komplekt on GA, kuid eraldi lubatavad eelvaatefunktsioonid tuleb endiselt ise sisse lülitada. Enne puhastamist eristage agendi kustutamist projekti kustutamisest: `azd down` kustutab äsja loodud projekti ressursirühma, kuid jätab korduskasutatava projekti ressursid alles. Järgige [puhastamise juhiseid](../chapter-02-ai-development/microsoft-foundry-integration.md#7-clean-up-deliberately).

`endpoint show` toetab hostitud, prompt- ja häälagente, kuid lõpp-punkti uuendused on saadaval ainult hostitud agentidele; töövooagente ei toetata. Koodi allalaadimine ja ülaltoodud hostitud agendi eemaldamise näide ei kehti üldiste toimingutena igat tüüpi agentidele.

#### Hindamise migratsioon ja kvaliteedikontrollid

Alates agentide versioonist **1.0.0-beta.22 (2026-10-23)**, vanad `azd ai agent eval` käsud annavad juhiseid migratsiooniks, mitte endise hindamise töövoo kasutamiseks. Ärge kopeerige vanu `eval generate --dataset ...` näiteid: hindamine toimub nüüd jaotises **`azd ai eval`**.

Olemasolevas agentiprojektis autentige käsuga `azd auth login`, kinnitage valitud keskkond/Foundry projekt ja installige `azure.ai.evaluations`. Mudelipõhiseks hindamiseks on vaja kohtuniku mudeli juurutust; genereerimiseks ja vestluse simuleerimiseks võib vaja minna eraldi mudelivalikuid ning need võivad kaasa tuua lisakulusid.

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

GA teadaande näite puhul valige **andmestik ja hindaja** ning **voor** genereerimise ajal, seejärel valige lähtestamisel need üle vaadatud varad ja kohtuniku mudel. Järgige prinditud järgmisi samme, eeldamata, et genereeritud varad on juba registreeritud. Samuti saate lähtestada olemasoleva üle vaadatud andmestiku/hindamisreeglistikuga ilma uusi andmeid genereerimata. Hindamise konfiguratsioon asub tavaliselt failis `evals/azure.eval.yaml`, millele viitab `azure.ai.eval` teenus failis `azure.yaml`. Võtmete nimed on **camelCase** (`evaluationLevel`, `maxSamples`, `initializationParameters`, `dataMapping`); vanad snake_case konfiguratsioonivõtmed lükatakse tagasi. Viidatud konfiguratsioonifaili sees olevate radade aluseks on see fail, mitte hoidla juurkataloog.

Vestluste hindamiseks valige **staatiline** lõpetatud transkriptide hindamiseks agenti käivitamata või **simulatsioon** vestluste genereerimiseks stsenaariumiseemnetest. Simulatsioon vajab agendi sihtmärki, simulaatori mudelit ja eraldi kohtuniku mudeli valikut. Järelevalveta käskude puhul sisestage sisendid, mille loetelu on `azd ai eval init --help` ja `azd ai eval generate --help`; ärge eeldage, et genereerimismudel on ühtlasi kohtuniku või simulaatori mudel.

CI jaoks määrake selgesõnaline kvaliteedipoliitika, kasutades `azd ai eval run start --help` (`--fail-on`) ning käsitlege nullist erinevat hosti väljumiskoodi tõrkena. Käivituse lõpetamine ei tähenda automaatselt kvaliteedinõuetele vastamist. Vaadake üle nurjunud/tõrkeolekuga read ja diagnostika; puuduvad või vastuolulised tulemuste arvud ei tõenda edukat läbimist. Registreeritud andmestikud säilitavad teenuse identiteedi/versiooni; `--max-samples` ei saa registreeritud andmestikku alamhulgaks jagada. Avaldage väiksem andmestik teadlikult või kasutage toetatud kohalikku failiallikat.

```bash
# Example CI policy: at least 90% of all test cases must pass
azd ai eval run start --eval quality --wait --no-prompt --fail-on "pass-rate=0.9"
```

Läbimise määra lävend arvutatakse nii, et läbinud testjuhtumid jagatakse testjuhtumite koguarvuga; nurjunud, tõrkeolekuga, vahele jäetud ja muul viisil mitteläbinud read lähevad selle arvestusse. Ärge kombineerige lävendit käsuga `--no-wait`, mis tagastab tulemuse enne otsuse valmimist.

#### Optimeerimiskonfiguratsiooni üleviimine

Optimeerimine kasutab nüüd GA v1 API-t. Ühilduva taaskasutamiseks **voorutaseme, andmestikupõhise** hindamise puhul kasutage uues töövoos järgmist:

```bash
# Replace placeholders with the evaluation name and optimizer model deployment
azd ai agent optimize --eval-config ./evals/azure.eval.yaml --eval <evaluation-name> --optimize-model <optimizer-deployment>
```

`--eval` valib hindamise; `--eval-config` valib selle konfiguratsioonifaili (sealhulgas failipõhised määratlused). `--config` kasutab selle asemel **eraldi optimeerimise API päringut** YAML- või JSON-vormingus. Ärge edastage vana agenti `eval.yaml` ega uut `azure.eval.yaml` käsule `--config`ega kombineerige `--config` käsuga `--eval`/`--eval-config`. Vestlus-, jäljepõhised või simulatsioonihindamised ei ühildu andmestikupõhise optimeerimise otseteega; kasutage nende stsenaariumide jaoks toetatud optimeerimispäringu vormingut. Vaadake kandidaadid üle enne nende rakendamist või juurutamist.

Vaadake täpsete suvandite kohta [hindamiste viidet üle vaadatud väljalaske jaoks](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-evaluations_1.0.0-beta.2/cli/azd/extensions/azure.ai.evaluations/README.md) ja [optimeerimiskäsu lähtekoodi üle vaadatud väljalaske jaoks](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/internal/cmd/optimize.go) .

#### Kirjutuskaitstud hostitud agendi juurutamise eelvaade

Olemasoleva Foundryga seotud keskkonna puhul, millel on ühtne `azure.ai.agent` teenus versiooniga `kind: hosted`, võrrelge enne juurutamist toetatud konfiguratsiooni:

```bash
azd deploy <service-name> --preview --no-prompt
```

See eelvaade ei juuruta agenti. See ei ole täielik taristu- ega/turbeerinevuste aruanne: viip/hääl/töövooagendid, pärandkonfiguratsioonide paigutused ja mõned hostitud sätted jäävad selle käsitlusalast välja. Tulemusega `unknown` ei kaasne juurutusluba. Eraldi `azd ai agent deploy` ega agendi käsku `--dry-run` pole; kasutage põhilist juurutamise töövoogu.

### Mudelikonteksti protokoll (MCP) koos `azd mcp`

AZD-l on MCP-serverite tugi sisse ehitatud (Alfa), mis võimaldab tehisintellekti agentidel ja tööriistadel suhelda teie Azure'i ressurssidega standardiseeritud protokolli kaudu:

```bash
# Start the MCP server for your project
azd mcp start

# Review current Copilot consent rules for tool execution
azd copilot consent list
```

MCP-server avaldab tehisintellektil põhinevatele arendustööriistadele teie azd projekti konteksti – keskkonnad, teenused ja Azure'i ressursid. See võimaldab järgmist:

- **Tehisintellekti abil juurutamine**: Laske kodeerimisagentidel pärida teie projekti olekut ja käivitada juurutusi
- **Ressursside avastamine**: Tehisintellekti tööriistad saavad tuvastada, milliseid Azure'i ressursse teie projekt kasutab
- **Keskkondade haldamine**: Agendid saavad vahetada arendus-,/testimis- ja/tootmiskeskkondade vahel

### Taristu genereerimine käsuga `azd infra generate`

Tootmiskeskkonna tehisintellekti töökoormuste puhul saate automaatsele ettevalmistamisele lootmise asemel genereerida ja kohandada taristu koodina:

```bash
# Generate supported infrastructure for this project type
azd infra generate
```

Tugi sõltub projektist,/hostist ja installitud pakkujatest; see ei ole üldotstarbeline käsk suvaliste Azure'i ressursside pöördprojekteerimiseks ega luba genereerida nii Bicepi kui ka Terraformi. Käivitage `azd infra generate --help` ja kontrollige genereeritud vormingut. Toetatud juhtudel võimaldab taristu koodina kettale kirjutamine järgmist:
- Vaadata taristu enne juurutamist üle ja auditeerida seda
- Lisada kohandatud turbepoliitikaid (võrgureegleid ja privaatseid lõpp-punkte)
- Lõimida olemasolevate taristu koodina ülevaatusprotsessidega
- Versioonihaldada taristu muudatusi rakenduse koodist eraldi

### Tootmise elutsükli haagid

AZD haakide abil saate lisada kohandatud loogikat juurutamise elutsükli igas etapis – see on tootmiskeskkonna tehisintellekti töövoogude jaoks hädavajalik:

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

**Tootmiskeskkonna tehisintellekti töökoormuste soovitatavad haagid:**

| Haak | Kasutusjuht |
|------|----------|
| `preprovision` | Kontrollida tehisintellekti mudelite mahu jaoks saadaolevaid tellimuse kvoote |
| `postprovision` | Kontrollida privaatühenduvust ja nõutavaid ressursiväljundeid |
| `predeploy` | Käivitada tehisintellekti ohutustestid ja valideerida viibamalle |
| `postdeploy` | Testida agendi vastuseid ja kontrollida mudeli ühenduvust |

### CI/CD-konveieri konfiguratsioon

Esmalt valideerige projekt kohapeal ja viige edukalt lõpule `azd up`. Seejärel kasutage `azd pipeline config` selle ühendamiseks GitHub Actionsi või Azure Pipelinesiga, kasutades Azure'i turvalist autentimist:

```bash
# Configure CI/CD pipeline (interactive)
azd pipeline config

# Configure with a specific provider
azd pipeline config --provider github
```

See käsk:
- Loob või konfigureerib konveieri identiteedi; vaadake üle genereeritud rolli ulatus ja/õigused, eeldamata, et õigused on väikseimate vajalike õigustega
- Konfigureerib federatiivsed identimisteabe mandaadid (salvestatud saladusi pole)
- Genereerib või uuendab teie konveieri määratlusfaili
- Määrab teie CI-s vajalikud keskkonnamuutujad/CD-süsteemis

#### Samm-sammult: teie esimene GitHub Actionsi konveier

Siin on täielik juhend toimivast azd projektist kuni iga tõukamise korral automaatselt käivitatavate juurutusteni.

**1. Veenduge, et teie projekt asub GitHubis**

```bash
git init
git add .
git commit -m "Initial azd project"
gh repo create my-ai-app --private --source=. --push
```

**2. Käivitage pipeline config**

```bash
azd pipeline config --provider github
```

azd teeb interaktiivselt järgmist:
- Küsib, millist Azure'i tellimust ja keskkonda sihtida
- Loob Entra **rakenduse registreeringu ja teenusepõhisuse** konveieri jaoks
- Seadistab **federatiivsed identimisteabe mandaadid (OIDC)**—nii et GitHub autentib Azure'is lühiajaliste tunnustega ja **saladusi ei salvestata**
- Lükkab nõutavad **muutujad** teie GitHubi hoidlasse (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`, `AZURE_ENV_NAME`, `AZURE_LOCATION`)

**3. Saage aru genereeritud töövoost**

Toetatud malli puhul seadistage/ülevaatus `.github/workflows/azure-dev.yml`. Järgmine Foundry näide säilitab väljavõtte, OIDC-ga sisselogimise ja sihtkeskkonna sätted ning installib jooksutajasse GA-paketi ja hindamised. Lisage oma rakenduse tööriistaahela ja taristupakkuja nõuded; Terraformi puhul säilitage selle genereeritud seadistus-, kaugoleku- ja autentimissammud. Valige kontrollitud AZD versioon, mis on vähemalt 1.37.0, ja fikseerige see; see väljavõte kasutab teadaandes nimetatud miinimumversiooni.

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

Hindamissamm nõuab sisse kantud faili `evals/azure.eval.yaml`, selle teenuseviidet failis `azure.yaml`, üle vaadatud mittetundlikke testvarasid ning konveieri juurdepääsu viidatud andmestikele, hindajatele ja mudelijuurutustele. Seadistage `quality` hindamine enne selle sammu lubamist; kui teie projekt seda ei kasuta, jätke nii see samm kui ka hindamiste installimine välja. Ainuüksi käivituse lõpetamine ei ole kvaliteedivärav: see näide nõuab, et vähemalt 90% kõigist juhtudest läbiks.

Kasutage iga etapi jaoks eraldi AZD keskkonda ja asjakohaseid kinnitusi. Konkurentsirühm järjestab ainult selle töövoo, mitte muid tööriistu ega hoidlaid, mis sama agenti uuendavad. Andke konveieri identiteedile vajalikud ressursi- ja Foundry õigused ning salvestage kõik vajalikud käitusaja identimisteabe andmed saladustesse, mitte sisse kantud konfiguratsiooni. Vaadake [Foundry CI täielikku/CD juhendit](https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli) pakkuja vajaduspõhiste nõuete kohta.

**4. Kontrollige, kas see töötab**

```bash
# Push a change to trigger the pipeline
git commit -am "Trigger pipeline" --allow-empty
git push
```

Avage oma GitHubi hoidlas vahekaart **Actions** ja jälgige töövoo käivitumist `azd provision` ning `azd deploy` automaatselt.

> **Miks federatiivsed identimisteabe mandaadid on olulised:** Vanemates konveierites salvestati kliendisaladus GitHubi. OIDC federatiivsed identimisteabe mandaadid kõrvaldavad selle saladuse täielikult – GitHub küsib käitusajal lühiajalise loa, mis on nii turvalisem kui ka selline, mida pole vaja vahetada ja mis ei saa lekkida. See on vaikevalik, mille `azd pipeline config` seadistab.

> **Saladused ja muutujad:** Mittetundlikud identifikaatorid (`AZURE_CLIENT_ID`jne) lähevad hoidla **muutujatesse**. Kui teie rakendus vajab koostamise ajal tõepoolest saladust, lisage see GitHubi **saladusena** ja viidake sellele märgendiga `${{ secrets.NAME }}`— käitusajal eelistage siiski Key Vaulti ja hallatavat identiteeti (vt [3. peatükki](../chapter-03-configuration/authsecurity.md)).

**Tootmistöövoog käsuga pipeline config:**

```bash
# 1. Set up production environment
azd env new production
azd env set AZURE_OPENAI_CAPACITY 100

# 2. Configure the pipeline
azd pipeline config --provider github

# 3. Review the generated trigger, provisioning/deployment steps, and approvals
```

#### Samm-sammult: Azure DevOps Pipelines

Kas eelistate GitHub Actionsile Azure DevOpsit? azd toetab seda algupäraselt teenusepakkuja `azdo` abil. Töövoog on peaaegu sama – azd genereerib konveierifaili, loob teenuseühenduse ja seadistab autentimise.

**1. Veenduge, et teil on Azure DevOpsi projekt**

Teil on vaja organisatsiooni ja projekti aadressil `https://dev.azure.com/<your-org>`. Looge isiklik pääsutõend (PAT) järgmiste õigustega: **Build (Lugemine ja käivitamine)**, **Code (Lugemine ja kirjutamine)**, ning **Service Connections (Lugemine, päringud ja haldamine)** — azd küsib seda teilt.

**2. Konfigureerige konveier**

```bash
azd pipeline config --provider azdo
```

azd teeb järgmist:
- Küsib teie Azure DevOpsi organisatsiooni ja projekti
- Loob (või kasutab uuesti) Azure'i **teenuseühenduse** teenusepõhisuse abil
- Konfigureerib **töökoormuse identiteedi liitmise (OIDC)** nii et kliendisaladust ei salvestata
- Konfigureerib konveieri määratluse (tavaliselt `.azdo/pipelines/azure-dev.yml`) projekti konveierimalli põhjal

**3. Vaadake genereeritud konveier üle**

Kasutage projekti genereeritud konveierit, sealhulgas selle **Azure'i teenuseühendust ja AZD autentimissamme**. Ametlikus [Azure Pipelinesi seadistusjuhendis](https://learn.microsoft.com/azure/developer/azure-developer-cli/pipeline-azure-pipelines) on näidatud allolev installeri fragment; see on ainult **installimine**, ega ole käivitatav autentitud juurutamise töövoog:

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

Installige AZD Azure DevOpsi laiendus, kui see ülesanne pole teie organisatsioonis saadaval. Foundry tööde puhul kontrollige, et AZD versioon oleks 1.37.0 või uuem, ning installige jooksutajasse `microsoft.foundry` , lisaks `azure.ai.evaluations` kui hindamised on vajalikud. Ärge kopeerige autentimiseta `azd provision`/`azd deploy` kestasamme: teenuseühenduse seadistamine ei logi automaatselt kõiki protsesse AZD-sse sisse. Järgige genereeritud malli OIDC sisselogimist ja volitatud ülesande konteksti ning sisestage valitud keskkond,/tellimus ja/asukoht.

**4. Kust muutujad tulevad**

azd salvestab keskkonna väärtused (`AZURE_ENV_NAME`, `AZURE_LOCATION`, `AZURE_SUBSCRIPTION_ID`) Azure DevOpsi **muutujarühma** et konveier saaks neid lugeda. Saate neid vaadata ja muuta jaotises **Pipelines → Library**.

> **Sama OIDC eelis mis GitHubi puhul:** ka `azdo` pakkuja konfigureerib vaikimisi töökoormuse identiteedi liitmise, seega ei salvestata teenuseühendusse kliendisaladust – Azure DevOps vahetab selle käitusajal lühiajalise loa vastu. Edastage `--auth-type client-credentials` ainult juhul, kui teie organisatsioon ei saa veel OIDC-d kasutada.

**5. Käivitage see**

```bash
git commit -am "Add Azure DevOps pipeline" --allow-empty
git push
```

Avage Azure DevOpsis **Pipelines** ja jälgige `azd provision` käivitumist ning `azd deploy` käivitamist.

### Komponentide lisamine käsuga `azd add`

Lisage olemasolevale projektile järk-järgult Azure'i teenuseid:

```bash
# Add a new service component interactively
azd add
```

See on eriti kasulik tootmiskeskkonna tehisintellektirakenduste laiendamisel – näiteks vektorotsingu teenuse, uue agendi lõpp-punkti või seirekomponendi lisamisel olemasolevale juurutusele.

## Lisaressursid

- **Azure Well-Architected Framework**: [tehisintellekti töökoormuse juhised](https://learn.microsoft.com/azure/well-architected/ai/)
- **Microsoft Foundry dokumentatsioon**: [ametlik dokumentatsioon](https://learn.microsoft.com/azure/ai-studio/)
- **kogukonna mallid**: [Azure'i näidised](https://github.com/Azure-Samples)
- **Discordi kogukond**: [#Azure'i kanal](https://discord.gg/microsoft-azure)
- **Agendioskused Azure'i jaoks**: [microsoft/github-copilot-for-azure saidil skills.sh](https://skills.sh/microsoft/github-copilot-for-azure) - Taaskasutatavad agendioskused Azure'i tehisintellekti, Foundry, juurutamise, kulude optimeerimise ja diagnostika jaoks. Installige oma redaktorisse:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

**Peatüki navigeerimine:**
- **📚 Kursuse avaleht**: [AZD algajatele](../../README.md)
- **📖 Praegune peatükk**: 8. peatükk – tootmise ja ettevõtte mustrid
- **⬅️ Eelmine peatükk**: [Peatükk 7: tõrkeotsing](../chapter-07-troubleshooting/debugging.md)
- **⬅️ Seotud teemad**: [AI Workshop Lab](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 Kursus läbitud**: [AZD For Beginners](../../README.md)

**Pea meeles**: Tootmiskeskkonna AI-töökoormused nõuavad hoolikat planeerimist, jälgimist ja pidevat optimeerimist. Alusta nende mustritega ja kohanda neid vastavalt oma vajadustele.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->