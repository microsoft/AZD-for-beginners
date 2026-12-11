# Éles AI-munkaterhelések bevált gyakorlatai az AZD használatával

**Fejezetnavigáció:**
- **📚 A kurzus kezdőlapja**: [AZD kezdőknek](../../README.md)
- **📖 Aktuális fejezet**: 8. fejezet – Éles környezet és vállalati minták
- **⬅️ Előző fejezet**: [7. fejezet: Hibaelhárítás](../chapter-07-troubleshooting/debugging.md)
- **⬅️ Kapcsolódó anyag**: [AI Workshop Lab](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 A kurzus vége**: [AZD kezdőknek](../../README.md)

## Áttekintés

Ez az útmutató az Azure Developer CLI használatával megvalósított éles AI-tervezési mintákat ismerteti (AZD). Tervezési segédanyag, nem telepíthető alkalmazás vagy éles környezetre vonatkozó tanúsítvány.

**Példák korlátai:** Ha nincs kifejezetten teljesként megjelölve, a Bicep-részletek feltételezik, hogy a paramétereket és a hivatkozott erőforrásokat egy befoglaló sablon biztosítja. Nem tartalmazzák a gazdagép-rendszerképeket/csomagokat, identitásokat, szerepkör-hozzárendeléseket, DNS-t, kimeneteket és az egyéb szükséges integrációt. A YAML-szolgáltatásútvonalak és a hook/tesztszkriptek csak szemléltető példák, amelyeket létre kell hozni **a saját alkalmazásodban**; ezeket a kurzus nem biztosítja. Kiindulási alapként használj egy működő AZD-mintát, fordítsd le a teljes infrastruktúrát, majd éles használat előtt teszteld elszigetelt környezetben.

## A tárgyalt főbb kihívások

Az éles környezetekben gyakori problémák közé tartozik a több szolgáltatásból álló telepítés, az identitás- és titokkezelés, a skálázás, a költségszabályozás és a monitorozás. Itt nem állítunk semmilyen mért gyakoriságot.

## Éles AI-architektúrák mintái

### 1. minta: mikroszolgáltatás-alapú AI-architektúra

**Mikor használd**: Többféle képességgel rendelkező összetett AI-alkalmazásokhoz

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

**AZD-megvalósítás**:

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

### 2. minta: eseményvezérelt AI-feldolgozás

**Mikor használd**: Kötegelt feldolgozáshoz, dokumentumelemzéshez és aszinkron munkafolyamatokhoz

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

Ez csak névterekhez hoz létre töredékeket, nem központokat, várólistákat, előfizetéseket vagy Function-eseményindítókat. Egy futtatható Functionhöz tárhelycsomag, futtatókörnyezet/tárhelykonfiguráció, csatolt identitás, RBAC és hálózati hozzáférés is szükséges. A Key Vault-hivatkozásnak engedélyre van szüksége a titok olvasásához; egy végpont URL-je önmagában nem hitelesítő adat.

## Az AI-ügynökök állapotának értelmezése

Ha egy hagyományos webalkalmazás meghibásodik, a tünetek ismerősek: nem töltődik be egy oldal, hibát ad vissza egy API, vagy meghiúsul egy telepítés. Az AI-alapú alkalmazások ugyanígy meghibásodhatnak, de finomabb módon is hibásan működhetnek, látható hibaüzenet nélkül.

Ez a szakasz segít kialakítani az AI-munkaterhelések monitorozásának szemléletét, hogy tudd, hol keresd a problémát, ha valami nem tűnik rendben lévőnek.

### Miben különbözik az ügynökök állapotának monitorozása a hagyományos alkalmazásokétól?

A hagyományos alkalmazásoknál is előfordulhatnak nehezen észrevehető helyességi hibák. Az AI-ügynökök a megszokott rendelkezésre állási és helyességi problémák mellett nem determinisztikus válaszminőséget is jelentenek. Gondolj az ügynökök állapotára két rétegként:

| Réteg | Mit figyeljünk? | Hol keressük? |
|-------|--------------|---------------|
| **Infrastruktúra állapota** | Fut a szolgáltatás? Létrejöttek az erőforrások? Elérhetők a végpontok? | `azd monitor`, az Azure Portal erőforrás-állapotadatai, tároló/alkalmazásnaplók |
| **Működés állapota** | Pontosan válaszol az ügynök? Időben érkeznek a válaszok? Helyesen történik a modell meghívása? | Application Insights-nyomkövetések, a modellhívások késleltetési mutatói, válaszminőségi naplók |

Az infrastruktúra állapota ismerős: ugyanúgy működik, mint bármely más azd-alkalmazásnál. A működés állapota az AI-munkaterhelések új monitorozási rétege.

### Hol keressük a hibát, ha az AI-alkalmazások nem a vártnak megfelelően működnek?

Ha az AI-alkalmazásod nem a várt eredményeket adja, gondold végig az alábbi ellenőrzőlistát:

1. **Kezdd az alapokkal.** Fut az alkalmazás? Eléri a függőségeit? Ellenőrizd `azd monitor` és az erőforrások állapotát, ahogyan bármely alkalmazásnál tennéd.
2. **Ellenőrizd a modellkapcsolatot.** Sikeresen meghívja az alkalmazásod az AI-modellt? A sikertelen vagy időtúllépés miatt megszakadó modellhívások okozzák leggyakrabban az AI-alkalmazások problémáit, és megjelennek az alkalmazásnaplókban.
3. **Vizsgáld meg biztonságosan a bemenetet és a megalapozást.** A hibás válaszok oka lehet a visszakeresés, az utasítások, a modell korlátai vagy az eszköz végrehajtása. Használj hozzáférés-vezérelt, személyes adatokat eltávolító diagnosztikai adatokat; éles környezetben ne engedélyezd válogatás nélkül a prompt- és/válasznaplózást.
4. **Vizsgáld meg a válasz késleltetését.** Az AI-modell hívásai lassabbak a szokásos API-hívásoknál. Ha az alkalmazásod lassúnak tűnik, ellenőrizd, nem nőtt-e a modell válaszideje – ez szabályozást, kapacitáskorlátot vagy régiós torlódást jelezhet.
5. **Figyeld a költségekre utaló jeleket.** A tokenhasználat vagy az API-hívások váratlan megugrása ciklusra, hibásan konfigurált promptra vagy túl sok újrapróbálkozásra utalhat.

Nem kell rögtön elsajátítanod a megfigyelhetőségi eszközöket. A lényeg, hogy az AI-alkalmazások működésének van egy további monitorozandó rétege, az azd beépített monitorozása pedig (`azd monitor`) kiindulópontot ad mindkét réteg vizsgálatához.

---

## Biztonsági bevált gyakorlatok

### 1. Zéró bizalmi biztonsági modell

**Megvalósítási stratégia**:
- Szolgáltatások közötti kommunikáció hitelesítés nélkül nem engedélyezett
- Minden API-hívás felügyelt identitást használ
- Hálózati elkülönítés privát végpontokkal
- Legkisebb jogosultság elvén alapuló hozzáférés-vezérlés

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

### 2. Biztonságos titokkezelés

**Key Vault-integrációs minta**:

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

Rendeld hozzá a futtatókörnyezet identitását `Key Vault Secrets User` a megfelelő hatókörhöz, és csatold a gazdagéphez; `enableRbacAuthorization` önmagában nem biztosít hozzáférést. Részesítsd előnyben az OpenAI felügyelt identitással történő hitelesítését a következővel: `disableLocalAuth: true`. Az opcionális kulcstitok csak akkor indokolt, ha a fiókban szándékosan engedélyezted a kulcsalapú hozzáférést; a kiépítést végző szolgáltatásnévnek is engedélyre van szüksége a titkok írásához.

### 3. Hálózati biztonság

**Privát végpont konfigurációja**:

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

A privát végpontokhoz privát DNS-zónacsoportok,/VNet-hivatkozások és alkalmazásszintű VNet-integráció is szükséges. Ezek nem tiltják le automatikusan a nyilvános hozzáférést: a privát kapcsolat és a telepítési hozzáférés ellenőrzése után külön tiltsd le az AI-fiók nyilvános hálózati hozzáférését.

## Teljesítmény és skálázás

### 1. Automatikus skálázási stratégiák

**Container Apps automatikus skálázása**:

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

### 2. Gyorsítótárazási stratégiák

**Redis-gyorsítótár AI-válaszokhoz**:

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

Azure Cache for Redis Basic/Standard/A Premium kivezetés alatt áll [kivezetési folyamaton megy keresztül](https://learn.microsoft.com/azure/azure-cache-for-redis/retirement-faq). Új tervekhez használd az Azure Managed Redis szolgáltatást, és kövesd annak dokumentált termékváltozat-, identitás- és TLS-konfigurációját; ne másold át ezt az elavult erőforrást egy új éles rendszerbe. A kapcsolati karakterlánc sora nem működő helyőrző, nem hitelesítő adat. A gyorsítótárkulcsokat particionáld a jogosultság, a modell/utasításai és a visszakeresés verziója szerint, lejárati idővel; a kizárólag lekérdezés alapján megosztott gyorsítótár felfedheti egy másik felhasználó adatait.

### 3. Terheléselosztás és forgalomkezelés

**Application Gateway WAF-fal**:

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

Ez csak egy részleges átjáróerőforrás: a valódi telepítéshez az átjáró alhálózata,/IP-konfiguráció, előtérbeli IP-címek és portok, TLS-figyelők,/tanúsítványok, háttérbeli HTTP-beállítások,/állapotvizsgálatok, útválasztási szabályok és prioritások, valamint átvizsgált WAF-szabályzat is szükséges. A TLS-állomásnévnek,/az SNI-nek és a hitelesítésnek meg kell egyeznie a Container App háttérrendszerével.

## 💰 Költségoptimalizálás

### 1. Erőforrások megfelelő méretezése

**Környezetenkénti konfigurációk**:

Ezek az értékek **szemléltető egyéni sablonbemenetek,**, nem automatikus AZD-beállítások. Először képezd le mindegyiket a `infra/main.parameters.json`/Bicep- és gazdagép-konfigurációra. Például a RAG-minta a következőket használja: `AZURE_SEARCH_SERVICE_SKU` és `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY`, nem pedig az alábbi általános neveket. A Container Apps memóriájához használj támogatott mértékegységet, például `1Gi` a tényleges erőforrásban. Az infrastruktúra módosításait a következővel alkalmazd: `azd up` vagy `azd provision`; `azd deploy` önmagában nem alkalmazza a Bicep-módosításokat.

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

### 2. Költségmonitorozás és költségkeretek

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

Cseréld le a példában szereplő címzetteket, és ellenőrizd a hatókör/engedélyeit. A költségkeret-riasztások késleltetett számlázási adatokat használnak, és nem érvényesítenek költési korlátot.

### 3. Tokenhasználat optimalizálása

**OpenAI-költségkezelés**:

Ez csak egy karakteralapú heurisztika felhasználói felületi előnézethez, **nem** modell-tokenkorlátot ellenőrző validátor. Az éles kódnak a telepített modellhez megfelelő tokenizálót kell használnia, és számolnia kell a rendszerutasításokkal, az eszközsémákkal, az előzményekkel és a kimeneti kerettel. A túlméretezett felhasználói üzenetet utasítsd el, ne csonkítsd le észrevétlenül.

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

## Monitorozás és megfigyelhetőség

### 1. Átfogó Application Insights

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

### 2. AI-specifikus monitorozás

**Egyéni irányítópultok AI-metrikákhoz**:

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

Ez a JSON az alkalmazás által meghatározott vázlat, nem importálható Azure Portal-irányítópultséma. A token/költségeit lekérdező lekérdezésekhez az alkalmazásnak pontosan ilyen egyéni metrikákat kell kibocsátania; azokat az AZD nem hozza létre. A függőségi szűrőket igazítsd a tényleges modellvégponthoz/és span-nevekhez.

### 3. Állapotellenőrzések és üzemidő-monitorozás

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

## Vészhelyreállítás és magas rendelkezésre állás

Az előző teszt feltételezi, hogy már létezik App Service- `webApp` és Application Insights-erőforrás. A standard rendelkezésreállási tesztek díjkötelesek, és elérhető végpontot igényelnek; a csak privát hozzáférésű alkalmazásokhoz megfelelő privát monitorozási megoldás szükséges. Az URL-pingtesztek elavultak; helyettük használd a [standard rendelkezésreállási teszteket](https://learn.microsoft.com/azure/azure-monitor/app/availability).

### 1. Többrégiós telepítés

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

A környezeti változók nem határozzák meg az erőforrások helyét. Az IaC-nek külön regionális gazdagépeket kell kiépítenie, és minden szolgáltatást össze kell kapcsolnia a `resourceName` vagy `azd-service-name` címkékkel. A Traffic Manager-példa **különálló App Service-topológia,** (`primaryAppService`/`secondaryAppService`)nem a Container Apps-deklarációk forgalmát irányítja. A Container Appshoz megfelelően konfigurált külső végpont,/Front Door, TLS,/egyéni tartományhoz tartozó útválasztás és állapotvizsgálatok szükségesek.

### 2. Adatok biztonsági mentése és helyreállítása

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

A tároló önmagában semmiről nem készít biztonsági másolatot. Konfigurálj **a számítási feladathoz illő, támogatott szabályzatot és biztonsági mentési példányt,**, forrásengedélyeket és megőrzési időtartamot, valamint végezz helyreállítási teszteket az [Azure Backup támogatási mátrixai](https://learn.microsoft.com/azure/backup/backup-support-matrix)alapján. A hosztolt Azure OpenAI-modelltelepítésekhez nincs általános Azure Backup-szabályzat. Tartsd az infrastruktúra- és/modelltelepítési definíciókat verziókezelésben; a feltöltött dokumentumokról, az alkalmazásadatokról és a finomhangolási összetevőkről az adott háttérszolgáltatás által támogatott biztonsági mentési/és exportálási funkciókkal gondoskodj. Határozd meg és teszteld kifejezetten az RPO-/és RTO-értékeket.

## DevOps- és CI-/CD-integráció

### 1. GitHub Actions-munkafolyamat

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

Ez a munkafolyamat **csak tesztelési célú része,** és feltételezi, hogy létrehoztad a `requirements.txt`, `tests/`fájlt, valamint a két biztonsági szkriptet. Add hozzá a hitelesített OIDC-alapú kiépítési/és telepítési feladatokat innen: [CI/CD-folyamat konfigurációja](#cicd-pipeline-configuration), a következőkkel: `needs: test`, megbízható push-esemény/és manuális indítás, valamint védett GitHub-környezetek. Ne telepíts felhőbeli hitelesítő adatokkal nem megbízható pull request-kódot. Egy új runneren nincs kiválasztott helyi AZD-környezet; add meg a környezet/előfizetés-/és helyadatokat, és használd a `azd auth login`parancsot, ne csak a `azure/login`.

### 2. Infrastruktúra ellenőrzése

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

Elvárt eredmény: nulla kilépési kód és a befejezést jelző üzenet, de csak akkor, ha minden elvárt típus létezik, és a megadott modelltelepítés ki van építve. Ez az erőforrások leltárát és a kiépítési/állapotot ellenőrzi, **nem pedig** az erőforrások állapotát, a pontos topológiát, az RBAC-t, a hálózati elérhetőséget vagy a modell működését. Igazítsd az elvárt típusokat az architektúrádhoz, majd külön végezz hitelesített alkalmazáskészültségi tesztet.

## Éles használatra kész állapot ellenőrzőlistája

### Biztonság ✅
- [ ] Minden szolgáltatás felügyelt identitást használ
- [ ] A titkok a Key Vaultban vannak tárolva
- [ ] A privát végpontok konfigurálva vannak
- [ ] A hálózati biztonsági csoportok be vannak állítva
- [ ] RBAC a legkisebb jogosultság elvével
- [ ] A nyilvános végpontokon engedélyezve van a WAF

### Teljesítmény ✅
- [ ] Az automatikus skálázás konfigurálva van
- [ ] A gyorsítótárazás megvalósítva
- [ ] A terheléselosztás beállítva
- [ ] CDN statikus tartalmakhoz
- [ ] Adatbázis-kapcsolatok összevonása
- [ ] Tokenhasználat optimalizálva

### Monitorozás ✅
- [ ] Az Application Insights konfigurálva van
- [ ] Az egyéni metrikák meg vannak határozva
- [ ] A riasztási szabályok be vannak állítva
- [ ] Az irányítópult létrehozva
- [ ] Az állapotellenőrzések megvalósítva
- [ ] A naplók megőrzési szabályai beállítva

### Megbízhatóság ✅
- [ ] Többrégiós telepítés
- [ ] Biztonsági mentési és helyreállítási terv
- [ ] Megszakítók megvalósítva
- [ ] Újrapróbálkozási szabályzatok konfigurálva
- [ ] Fokozatos teljesítménycsökkentés
- [ ] Állapotellenőrzési végpontok

### Költségkezelés ✅
- [ ] Költségkeret-riasztások konfigurálva
- [ ] Erőforrások megfelelő méretezése
- [ ] Fejlesztői/és tesztelési kedvezmények alkalmazva
- [ ] Fenntartott példányok megvásárolva
- [ ] Költségmonitorozási irányítópult
- [ ] Rendszeres költségfelülvizsgálatok

### Megfelelőség ✅
- [ ] Az adatok tartózkodási helyére vonatkozó követelmények teljesülnek
- [ ] Az auditnaplózás engedélyezve van
- [ ] A megfelelőségi szabályzatok alkalmazva
- [ ] A biztonsági alapkonfigurációk beállítva
- [ ] Rendszeres biztonsági felülvizsgálatok
- [ ] Incidenskezelési terv

## Teljesítménymutatók

### Szemléltető éles környezeti célértékek

Ezek egyeztetendő és terheléses tesztekkel ellenőrzendő példa-SLO-k, nem mért teljesítményadatok vagy garanciák. A válasz késleltetése a modell/kimenetének hosszától, a havi tokenköltség pedig a forgalomtól és az áraktól függ, nem csupán a tokenek számától.

| Metrika | Célérték | Monitorozás |
|--------|--------|------------|
| **Válaszidő** | < 2 másodperc | Application Insights |
| **Rendelkezésre állás** | 99.9% | Üzemidő-monitorozás |
| **Hibaarány** | < 0.1% | Alkalmazásnaplók |
| **Modellköltség** | < $500/hónap (példaként megadott költségkeret) | Költségkezelés |
| **Egyidejű felhasználók** | 1000+ | Terheléses tesztelés |
| **Helyreállítási idő** | < 1 óra | Katasztrófa-helyreállítási tesztek |

### Terheléses tesztelés

Az alábbi egy terhelésteszt-szkript interfészvázlata **meg kell valósítania**; ez a tárház nem biztosítja `scripts/load_test.py`. A futtatás előtt határozza meg a kérés törzseit, a hitelesítést, a reprezentatív terheléseket, a percentilisalapú késleltetést/a hibákra vonatkozó ellenőrzéseket és a költési korlátot a választott terhelésteszt-eszközben:

```bash
# Load testing script for AI applications
python scripts/load_test.py \
  --endpoint https://your-ai-app.azurewebsites.net \
  --concurrent-users 100 \
  --duration 300 \
  --ramp-up 60
```

## 🤝 Közösségi bevált gyakorlatok

A Microsoft Foundry Discord-közösség visszajelzései alapján:

### A közösség legfontosabb ajánlásai:

1. **Kezdje kicsiben, fokozatosan növelje a méretet**: Kezdje alapszintű SKU-kkal, majd a tényleges használat alapján növelje a méretet
2. **Mindent figyeljen**: Már az első naptól állítson be átfogó monitorozást
3. **Automatizálja a biztonságot**: Használjon infrastruktúra-kódként megközelítést az egységes biztonság érdekében
4. **Alaposan teszteljen**: Vegye fel az AI-specifikus tesztelést a folyamatába
5. **Tervezze meg a költségeket**: Kövesse a tokenhasználatot, és időben állítson be költségkeret-riasztásokat

### Gyakori hibák, amelyeket érdemes elkerülni:

- ❌ API-kulcsok kódba égetése
- ❌ A megfelelő monitorozás beállításának elmulasztása
- ❌ A költségoptimalizálás figyelmen kívül hagyása
- ❌ A hibaforgatókönyvek tesztelésének elmulasztása
- ❌ Telepítés állapotellenőrzések nélkül

## AZD AI CLI-parancsok és bővítmények

Az AZD folyamatosan bővülő, AI-specifikus parancsokat és bővítményeket kínál, amelyek egyszerűsítik a produkciós AI-munkafolyamatokat. Ezek az eszközök áthidalják a helyi fejlesztés és az AI-munkaterhelések éles környezetbe történő telepítése közötti szakadékot.

> **Foundry GA-frissítés (2026-11-09):** A `microsoft.foundry` csomag elérte az **1.0 / általános elérhetőséget** ekkor: [2026. november 5.](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Ehhez a munkafolyamathoz használja a **`azd >= 1.37.0`** korábbi `azd 1.37.2`, az agents beta.23 és az evaluations beta.2 áttekintése alább migrációs előzményként szerepel, nem az aktuális csomagverzióként. Ez dokumentációs/források áttekintése, nem élő telepítési ellenőrzés, és nem állítás arról, hogy minden opcionális bővítmény, API vagy előzetes verziójú funkció GA-státuszú.

### AZD-bővítmények AI-hoz

Az AZD bővítményrendszerrel ad hozzá AI-specifikus képességeket. A bővítmények telepítése és kezelése a következőkkel történik:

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

**Elérhető AI-bővítmények:**

| Bővítmény | Cél | Állapot |
|-----------|---------|--------|
| `microsoft.foundry` | Meta-csomag, amely az alábbi hét alapvető bővítményt telepíti; nincs saját parancscsoportja | GA-csomag 1.0 |
| `azure.ai.agents` | `azd ai agent`: ügynökök beállítása, helyi futtatás és üzemeltetés | Tartalmazza; verziója külön kezelhető |
| `azure.ai.connections` | `azd ai connection`: projektkapcsolatok | Tartalmazza; verziója külön kezelhető |
| `azure.ai.inspector` | `azd ai inspector`: helyi Agent Inspector felhasználói felület | Tartalmazza; verziója külön kezelhető |
| `azure.ai.projects` | `azd ai project`: projekterőforrások és modelltelepítések | Tartalmazza; verziója külön kezelhető |
| `azure.ai.routines` | `azd ai routine`: ütemezések és eseményindítók | Tartalmazza; verziója külön kezelhető |
| `azure.ai.skills` | `azd ai skill`: újrafelhasználható viselkedési irányelvek | Tartalmazza; verziója külön kezelhető |
| `azure.ai.toolboxes` | `azd ai toolbox`: verziózott eszközgyűjtemények | Tartalmazza; verziója külön kezelhető |
| `azure.ai.evaluations` | Értékelési adatkészletek, értékelők, értékelési csoportok és futtatások | Külön telepítendő/kiadás |
| `azure.ai.dataset` | Adatkészletek regisztrálása és verziókezelése | Külön telepítendő/kiadás |
| `azure.ai.finetune` | Foundry-modellek finomhangolása | Külön telepítendő/kiadás |
| `azure.ai.models` | Egyéni Foundry-modellek | Külön telepítendő/kiadás |

A `azure.ai.agents` különálló telepítése továbbra is támogatott, és a függőségeit is telepíti; a GA-munkafolyamathoz a tananyag alapértelmezés szerint a csomagot használja. A csomag GA-státusza nem jelenti azt, hogy összetevőinek opcionális funkciói is mind megjelentek. Lásd a [bővítmények csomagolásáról és ellenőrzéséről szóló leírást](https://learn.microsoft.com/azure/foundry/agents/how-to/install-cli-foundry-extensions) ; használat előtt tekintse át a telepített parancsok súgóját.

> Először frissítse az alapvető CLI-t a következővel: `azd update` vagy a megfelelő [telepítési/frissítési módszerrel](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd), majd futtassa a `azd ext upgrade microsoft.foundry`parancsot. Szükség szerint külön frissítse a külön telepített evaluations bővítményt a következővel: `azd ext upgrade azure.ai.evaluations`. Nincs alapvető `azd upgrade` parancs. Rögzítse és ellenőrizze a külön verziózott bővítményeket az éles automatizálásban; a frissítés nem migrálja automatikusan a régi konfigurációt.

### Legutóbbi kiadási változások és javítások

| Kiadás | A tananyagot érintő változások |
|---------|------------------------------|
| `microsoft.foundry` 1.0 GA (2026-11-05) | Alapértelmezés szerint a hét bővítményből álló csomagot használja, az ügynök/telepítési beállításait pedig tartsa a `azure.yaml`fájlban; teszteljen helyben az Agent Inspectorral, és töltse fel a kódot egy távoli Foundry-buildhez. Az evaluations bővítményt külön telepítse, a szükséges bővítményeket pedig telepítse újra a CI-futtatókörnyezetekben. |
| `azd 1.37.0` | Stabil telepítés-előnézeti API-kat ad hozzá, és kijavítja azt a hibát, amely miatt a bővítmények szerkesztése átírta a kapcsolódó `azure.yaml` beállításokat. |
| `azd 1.37.1` | Kijavítja a Ctrl+C jel továbbítását a bővítményeken keresztül, és megkülönbözteti a megszakítási/időtúllépéseket az általános hibáktól. |
| `azd 1.37.2` | Javítja az üzembe helyezés ellenőrzését: az alapértelmezés szerint kritikus figyelmeztetések esetén a **Nem**, válasz megerősítés nélküli, interaktív felhasználói közreműködés nélküli futtatáskor; megszakítás esetén pedig kimaradnak az üzembe helyezés utáni hookok. Emellett javítja az üzembehelyezési stackek tiltólistáin szereplő, fel nem oldott környezeti értékeket, ha ez az alfa funkció engedélyezve van. |
| Agents `beta.22` | Átállítja az értékelést erre: `azd ai eval`, az optimalizálást a GA v1 API-ra módosítja, többes számú `toolboxes`értéket követel meg, és külön kezeli a felügyelt tesztkörnyezet, a hang és a hosszú futású előzetes verziók bekapcsolási lehetőségeit. Javítja a környezetenkénti modellválasztást és az eszközkészlet hitelesítését. |
| Agents `beta.23` | Elérhetővé teszi a `init --harness`lehetőséget; javítja az A2A 0.3 válaszkimenetét, az érvénytelen prompt-agent útvonalakat/az infrastruktúrarétegek közötti modulokat, az aktiválási időtúllépések diagnosztikáját, és megőrzi a fejlesztői RBAC-figyelmeztetéseket. |
| Evaluations `beta.2` | CamelCase formátumú értékelési konfigurációt követel meg, statikus/szimulált párbeszédkészítést és explicit helyi fájlforrásokat ad hozzá, valamint javítja az adatkészlet-azonosítók/verziókezelését, a minőségi kapu számlálását és a sikertelen futtatások diagnosztikáját. |

Az ügynök aktiválásának időtúllépése nem **bizonyítja** a telepítés sikertelenségét: újrapróbálkozás előtt ellenőrizze a megkísérelt verziót és annak állapotát. A fejlesztői RBAC-figyelmeztetések akkor is megmaradhatnak, ha az üzembe helyezés sikeres; a fejlesztőként történő meghívás előtt oldja meg a hiányzó hozzáférést.

A fenti béta-sorok a korábbi javításokat és migrációs határokat ismertetik, nem azt írják elő, hogy az új projekteket ezekre a verziókra kell rögzíteni.

Források: [A Foundry GA-bejelentése](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/), [AZD-kiadások](https://github.com/Azure/azure-dev/releases), [az agents beta.23 kiadása](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.23), [az agents beta.22 migrációja](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.22), valamint [az evaluations beta.2 kiadása](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-evaluations_1.0.0-beta.2).

**Mik azok a csomagban található `skills` és `connections` bővítmények??**

Ezek az alapcsomaggal együtt települnek, de eltérő célokat szolgálnak:

- **`azure.ai.skills`** — A **készség** újrafelhasználható viselkedési irányelveket tartalmaz az ügynökök számára. A felülvizsgált utasításokat másolja az ügynökök között, ne magukat az utasításokat. A készség önmagában nem valósít meg eszközt, és nem biztosít hozzáférést az adatokhoz; az eszközök végrehajtásához használjon eszközkészleteket és alkalmazáskódot.
- **`azure.ai.connections`** — A **kapcsolat** egy felügyelt hivatkozás a Foundry-projekt és az ügynökök által igényelt külső erőforrás között — például egy adatforrás, (például az Azure AI Search), egy eszközvégpont vagy egy másik szolgáltatás. A kapcsolatok központilag kezelik, *hogy* és *hogyan* férnek hozzá az ügynökök az adatokhoz; így a hitelesítő adatok és a végpontok egyetlen szabályozott helyen találhatók, nem szétszórva a kódban.

Az első ügynök telepítéséhez nem kell minden csomagban található képességet konfigurálnia. Akkor használjon készségeket, ha az ügynökök közös viselkedési irányelveket használnak, és kapcsolatokat, ha közös külső erőforrásokra van szükségük.

### Ügynökprojektek inicializálása ezzel: `azd ai agent init`

A `azd ai agent init` parancs létrehozza egy Microsoft Foundry-ügynökprojekt vázát. A Python 3.13+-t és az aktuális uv-t használó, futtatható kódtelepítési példáért kövesse a [GA-t hosztolt ügynökökhöz ismertető útmutatót](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Az alábbi parancsok ehelyett azt mutatják be, hogyan vehető át **a saját** aktuális `azure.yaml` projektsablonja; a megnevezett helyi sablont ez a tananyag nem biztosítja:

```bash
# Initialize a new agent project from a local project template
azd ai agent init --template ./templates/support-agent/azure.yaml

# Initialize and target a specific Foundry project
azd ai agent init --template ./templates/support-agent/azure.yaml --project-id <foundry-project-id>

# Adopt the template into a different directory
azd ai agent init --template ./templates/support-agent/azure.yaml --src ./agents/my-agent
```

**Fontos kapcsolók:**

| Kapcsoló | Leírás |
|------|-------------|
| `-t, --template` | Egy `azure.yaml` projekt-dokumentum elérési útja vagy támogatott GitHub URI-ja |
| `-p, --project-id` | A Microsoft Foundry-projekt meglévő azonosítója az azd-környezethez |
| `-s, --src` | A létrehozott ügynökök forráskönyvtára, vagy a projekt átvételekor használt célkönyvtár |
| `--deploy-mode code` | Forrás feltöltése távoli Foundry-buildhez a helyi konténer buildelése helyett |
| `--model-deployment` | Meglévő, névvel ellátott modelltelepítés újbóli használata inicializáláskor |
| `--kind` | Egy `hosted`, `prompt`vagy előzetes verziójú `prompt-voice` ügynök |
| `--harness` | Opcionális végrehajtási tesztkörnyezet a `--kind prompt`számára; előzetes verziójú funkcióként való bekapcsolása szükséges |
| `-e, --environment` | A használni kívánt azd-környezet |

`--manifest`/`-m` az elavult álneve a következőnek: `--template`/`-t`; a kapcsoló átnevezése nem alakítja át a régi jegyzékfájlt aktuális projekt-dokumentummá. `--host containerapp` nem aktuális agent-init kapcsoló. Hagyományos Container Apps-alkalmazáshoz használja a `azd init --template` parancsot olyan sablonnal, amely deklarálja a `host: containerapp`.

Egy meglévő, pontosan egy `azure.ai.project` szolgáltatással rendelkező projekt esetén a `azd ai agent add support-agent --file ./agents/support-agent.yaml` közvetlen ügynökdefiníciót ad hozzá vagy frissít anélkül, hogy üzembe helyezne vagy telepítene. A futtatókörnyezeti parancsok elutasítják a régi, implicit `agent.yaml`/AgentManifest és beágyazott szolgáltatás `config:` definíciókat; migrálja őket egy aktuális `azure.ai.agent` szolgáltatásba. Amikor az init egy `cd` következő lépést ír ki, futtassa azt a `azd up`előtt: az init nem módosítja a shell aktuális könyvtárát.

**Tipp az éles környezethez**: A `--project-id` használatával közvetlenül csatlakozhat egy meglévő Foundry-projekthez, így már a kezdetektől összekapcsolhatja az ügynökkódot és a felhőerőforrásokat.

#### Opcionális, előzetes verziójú funkciók

A felügyelt tesztkörnyezet, a hang és a hosszú futású meghívás alapértelmezés szerint külön-külön le van tiltva. A **rendszerhéj/CI-folyamat**, környezeti változójában, és ne a következővel `azd env set`:

| Funkció | Folyamat-környezeti változó |
|---------|------------------------------|
| Felügyelt tesztkörnyezet (`init --kind prompt --harness ...`) | `AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` |
| Hang (`init --kind prompt-voice`) | `AZD_ALPHA_ENABLE_AGENTS_VOICE=true` |
| Hosszú futású meghívás | `AZD_ALPHA_ENABLE_AGENTS_LONG_RUNNING=true` |

Például használja a `export AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` parancsot Bashben vagy a `$env:AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS = "true"` parancsot PowerShellben a vonatkozó parancs futtatása előtt. Az egyik kapcsoló nem engedélyezi a többit. Az összes előzetes verziójú kapcsolóról és korlátozásról a [kiadott agents README](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/README.md) fájlban olvashat.

### Az ügynökök életciklusának kezelése

A csomagban lévő `azure.ai.agents` bővítmény támogatja a helyi tesztelést és a telepített ügynökök üzemeltetését. A minőség méréséhez külön telepítse az `azure.ai.evaluations` bővítményt:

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

**Az életciklus áttekintése:**

| Szakasz | Parancs | Éles használat |
|-------|---------|----------------|
| Helyi teszt | `azd ai agent run`, majd `azd ai agent invoke --local "Test prompt"` | A telepítés előtt vizsgálja meg a kéréseket és a válaszokat; az Azure-modellhívások továbbra is költségekkel járnak |
| Telepítés | `azd deploy` | Kódmódban távolról, a Foundryban építse fel a feltöltött forrást |
| Tesztelés | `azd ai agent invoke` | Kiadás előtt ellenőrizze a válaszokat és mérje meg a késleltetést |
| Hibaelhárítás | `azd ai agent doctor`, `azd ai agent monitor --follow` | Ellenőrizze a beállítást és a/jogosultságokat, valamint továbbítsa az ügynöknaplókat |
| Vizsgálat | `azd ai agent endpoint show` | Tekintse át a végpont hitelesítési/konfigurációját; időben észlelje a kompatibilitástörő változásokat |
| Mérés | `azd ai eval init`, `generate`, `run start` | Határozzon meg, telepítsen és futtasson ismételhető értékeléseket |
| Fejlesztés | `azd ai agent optimize --eval <evaluation-name> --optimize-model <optimizer-deployment>` | Az ügynök optimalizálásához használjon újra egy kompatibilis értékelést |
| Helyreállítás | `azd ai agent code download` | Kérje le a pontosan telepített forrást auditáláshoz és/visszaállításhoz |
| Kivezetés | `azd ai agent delete --force` | Tisztán törölje az ügynököt és annak verzióit |

> A telepített verzió parancsainak áttekintéséhez futtassa a `azd ai agent --help` parancsot. A csomag GA-státuszú; a külön engedélyezendő, előzetes verziójú funkciók továbbra is választhatók. Tisztítás előtt különböztesse meg az ügynök törlését a projekt törlésétől: a `azd down` parancs törli egy újonnan létrehozott projekt erőforráscsoportját, az újrahasznált projekt erőforrásait viszont meghagyja. Kövesse a [tisztítási útmutatót](../chapter-02-ai-development/microsoft-foundry-integration.md#7-clean-up-deliberately).

`endpoint show` támogatja a hosztolt, prompt- és hangügynököket, a végpontok frissítése azonban csak hosztolt ügynököknél érhető el; a munkafolyamat-ügynökök nem támogatottak. A kód letöltése és a fent bemutatott hosztoltügynök-kivezetési példa nem általános művelet minden ügynöktípushoz.

#### Értékelések migrációja és minőségellenőrzések

Az agents **1.0.0-beta.22 (2026-10-23)**, régi `azd ai agent eval` parancsai migrációs útmutatást nyújtanak a korábbi értékelési munkafolyamat helyett. Ne másolja át a régi `eval generate --dataset ...` példákat: az értékelés mostantól a következő alatt található **`azd ai eval`**.

Egy inicializált ügynökprojektben hitelesítsen a következővel: `azd auth login`, erősítse meg a kiválasztott környezetet/Foundry-projektet, és telepítse a következőt: `azure.ai.evaluations`. A modellalapú pontozáshoz szükség van egy bírói modelltelepítésre; a generáláshoz és a beszélgetésszimulációhoz saját modellválasztásra is szükség lehet, és ezek további költségekkel járhatnak.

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

A GA-bejelentés példájához válassza a következőt: **Adatkészlet és értékelő** és **Forduló** a generálás során, majd az inicializáláskor válassza ki ezeket az ellenőrzött eszközöket és egy bírói modellt. A kiírt következő lépéseket kövesse, ne feltételezze, hogy a generált eszközök már regisztrálva vannak. Meglévő, ellenőrzött adatkészletet is használhat az inicializáláshoz/rubrika generálás nélkül. Az értékelési konfiguráció általában itt található: `evals/azure.eval.yaml`, erre hivatkozik a `azure.ai.eval` szolgáltatás itt: `azure.yaml`. A kulcsok **camelCase** (`evaluationLevel`, `maxSamples`, `initializationParameters`, `dataMapping`)formátumúak; a régi snake_case konfigurációs kulcsokat a rendszer elutasítja. A hivatkozott konfigurációban szereplő útvonalak ehhez a fájlhoz képest oldódnak fel, nem a repository gyökeréhez képest.

Beszélgetésértékelésekhez válassza a következőt: **static** , ha befejezett átiratokat szeretne pontozni ügynök meghívása nélkül, vagy a **simulation** lehetőséget, ha forgatókönyv-magokból szeretne beszélgetéseket generálni. A szimulációhoz ügynökcélra, szimulátormodellre és külön bíróimodell-választásra van szükség. Felügyelet nélkül futtatott parancsoknál adja meg a következő által felsorolt bemeneteket: `azd ai eval init --help` és `azd ai eval generate --help`; ne feltételezze, hogy a generálási modell egyben a bírói vagy a szimulátormodell is.

CI-hez állítson be explicit minőségi szabályzatot a következővel: `azd ai eval run start --help` (`--fail-on`) és tekintse hibának a nem nulla kilépési kódot. A sikeresen befejeződött futás nem jelent automatikusan megfelelő minőséget. Vizsgálja meg a sikertelen/és hibás sorokat, valamint a diagnosztikai adatokat; a hiányzó vagy következetlen eredményszámok nem bizonyítják a sikert. A regisztrált adatkészletek megőrzik a szolgáltatásbeli azonosítójukat és/verziójukat; a `--max-samples` nem tud részmintát venni regisztrált adatkészletből. Szándékosan tegyen közzé egy kisebb adatkészletet, vagy használjon támogatott helyi fájlforrást.

```bash
# Example CI policy: at least 90% of all test cases must pass
azd ai eval run start --eval quality --wait --no-prompt --fail-on "pass-rate=0.9"
```

Az átmenetiarány-kapu a sikeres tesztesetek számát osztja el az összes teszteset számával; a sikertelen, hibás, kihagyott és egyébként nem sikeres sorok is rontják az arányt. Ne kombináljon kaput a következővel: `--no-wait`, amely még az eredmény rendelkezésre állása előtt visszatér.

#### Optimalizálási konfiguráció migrálása

Az optimalizálás mostantól a GA v1 API-t használja. Kompatibilis, **fordulószintű, adatkészlet-alapú** értékelés új munkafolyamatban való újrafelhasználásához:

```bash
# Replace placeholders with the evaluation name and optimizer model deployment
azd ai agent optimize --eval-config ./evals/azure.eval.yaml --eval <evaluation-name> --optimize-model <optimizer-deployment>
```

`--eval` egy értékelést választ ki; `--eval-config` a konfigurációs fájlját választja ki (beleértve a fájlból betöltött definíciókat is). `--config` ehelyett egy **önálló optimalizálási API-kérést** vár YAML- vagy JSON-formátumban. Ne adjon meg régi ügynököt `eval.yaml` vagy az újat `azure.eval.yaml` a következőnek: `--config`és ne kombinálja a következőt: `--config` a következővel: `--eval`/`--eval-config`. A beszélgetési, nyomkövetés-alapú vagy szimulációs értékelések nem helyettesíthetők az adatkészlet-alapú optimalizálási gyorsmegoldással; ezekhez a forgatókönyvekhez a támogatott optimalizálási kérésformátumot használja. Jelöltek alkalmazása vagy üzembe helyezése előtt ellenőrizze őket.

Lásd a [kiadáshoz ellenőrzött értékelési referenciát](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-evaluations_1.0.0-beta.2/cli/azd/extensions/azure.ai.evaluations/README.md) és a [kiadáshoz ellenőrzött optimalizálási parancs forrását](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/internal/cmd/optimize.go) a pontos beállításokért.

#### Csak olvasható előnézet a hosztolt ügynök üzembe helyezéséről

Meglévő, Foundryhoz kötött környezet esetén, amely egységes `azure.ai.agent` szolgáltatást használ `kind: hosted`, hasonlítsa össze a támogatott konfigurációt az üzembe helyezés előtt:

```bash
azd deploy <service-name> --preview --no-prompt
```

Ez az előnézet nem helyezi üzembe az ügynököt. Nem teljes körű infrastruktúra-/biztonsági különbséglista: az utasítás/hangja/munkafolyamat-ügynökei, az örökölt konfigurációs elrendezések és egyes hosztolt beállítások nem tartoznak a hatókörébe. Egy `unknown` eredmény nem jelenti az üzembe helyezés jóváhagyását. Nincs önálló `azd ai agent deploy` vagy ügynök `--dry-run` parancs; használja az alapvető üzembehelyezési munkafolyamatot.

### Model Context Protocol (MCP) a következővel: `azd mcp`

Az AZD beépített MCP-kiszolgáló-támogatást biztosít (Alpha)verzióban, amely lehetővé teszi az AI-ügynökök és -eszközök számára, hogy szabványosított protokollon keresztül kommunikáljanak az Azure-erőforrásaival:

```bash
# Start the MCP server for your project
azd mcp start

# Review current Copilot consent rules for tool execution
azd copilot consent list
```

Az MCP-kiszolgáló elérhetővé teszi az AI-alapú fejlesztőeszközök számára az azd-projekt környezetét – a környezeteket, szolgáltatásokat és Azure-erőforrásokat. Ez a következőket teszi lehetővé:

- **AI-támogatott üzembe helyezés**: A kódolási ügynökök lekérdezhetik a projekt állapotát és elindíthatják az üzembe helyezéseket
- **Erőforrás-felderítés**: Az AI-eszközök felderíthetik, hogy a projekt milyen Azure-erőforrásokat használ
- **Környezetkezelés**: Az ügynökök válthatnak a fejlesztői,/tesztelési és/éles környezetek között

### Infrastruktúra-generálás a következővel: `azd infra generate`

Éles AI-munkaterhelések esetén automatikus kiépítés helyett infrastruktúrakódként generálhatja és testre szabhatja az infrastruktúrát:

```bash
# Generate supported infrastructure for this project type
azd infra generate
```

A támogatás a projekttől, a/hoszttól és a telepített szolgáltatóktól függ; ez nem általános, tetszőleges Azure-erőforrások visszafejtésére szolgáló parancs, és nem garantálja Bicep- és Terraform-kód együttes generálását. Futtassa a következőt: `azd infra generate --help` és vizsgálja meg a generált formátumot. Ahol támogatott, az IaC-fájl lemezre írása lehetővé teszi, hogy:
- Telepítés előtt áttekintse és ellenőrizze az infrastruktúrát
- Egyéni biztonsági szabályzatokat adjon hozzá (hálózati szabályokat, privát végpontokat)
- Beillessze az infrastruktúrát a meglévő IaC-ellenőrzési folyamatokba
- Az infrastruktúra változásait az alkalmazáskódtól elkülönítve kezelje verziókövetésben

### Éles életciklus-eseménykezelők

Az AZD-eseménykezelőkkel egyéni logikát illeszthet be az üzembe helyezési életciklus minden szakaszába – ez elengedhetetlen az éles AI-munkafolyamatokhoz:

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

**Ajánlott éles eseménykezelők AI-munkaterhelésekhez:**

| Esemény | Felhasználási eset |
|------|----------|
| `preprovision` | Az AI-modellkapacitás előfizetési kvótáinak ellenőrzése |
| `postprovision` | A privát kapcsolat és a szükséges erőforrás-kimenetek ellenőrzése |
| `predeploy` | AI-biztonsági tesztek futtatása, utasítássablonok ellenőrzése |
| `postdeploy` | Az ügynök válaszainak tesztelése, a modellkapcsolat ellenőrzése |

### CI/CD-folyamat konfigurálása

Először helyileg ellenőrizze a projektet, és fejezzen be sikeresen egy `azd up`futást. Ezután használja a következőt: `azd pipeline config` a GitHub Actions vagy az Azure Pipelines biztonságos Azure-hitelesítéssel való összekapcsolásához:

```bash
# Configure CI/CD pipeline (interactive)
azd pipeline config

# Configure with a specific provider
azd pipeline config --provider github
```

Ez a parancs:
- Létrehoz vagy konfigurál egy folyamatazonosságot; ellenőrizze a létrehozott szerepkör hatókörét és/engedélyeit, a legkisebb jogosultság elvét ne vegye adottnak
- Összevont hitelesítő adatokat konfigurál (tárolt titkos kulcs nélkül)
- Létrehozza vagy frissíti a folyamatdefiníciós fájlt
- Beállítja a CI-rendszerben szükséges környezeti változókat/CD-rendszer

#### Lépésről lépésre: az első GitHub Actions-folyamat

Íme a teljes útmutató egy működő azd-projekttől a minden pushra automatikusan végrehajtott üzembe helyezésekig.

**1. Ellenőrizze, hogy a projektje a GitHubon van-e**

```bash
git init
git add .
git commit -m "Initial azd project"
gh repo create my-ai-app --private --source=. --push
```

**2. Futtassa a folyamat konfigurálását**

```bash
azd pipeline config --provider github
```

Az azd interaktív módon:
- Megkérdezi, melyik Azure-előfizetést és környezetet célozza meg
- Létrehoz egy Entra- **alkalmazásregisztrációt és szolgáltatásnevet** a folyamathoz
- Beállítja az **összevont hitelesítő adatokat (OIDC)**—protokollal, így a GitHub rövid élettartamú tokenekkel hitelesíthet az Azure-ban, és **nem tárol titkos kulcsokat**
- Feltölti a szükséges **változókat** a GitHub-adattárába (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`, `AZURE_ENV_NAME`, `AZURE_LOCATION`)

**3. Ismerje meg a létrehozott munkafolyamatot**

Támogatott sablon esetén konfigurálja és/ellenőrizze a `.github/workflows/azure-dev.yml`fájlt. Az alábbi Foundry-példa megőrzi a checkoutot, az OIDC-bejelentkezést és a célkörnyezet beállításait, valamint telepíti a GA-csomagot és az értékeléseket a futtatókörnyezetre. Adja hozzá az alkalmazás eszközkészletének és infrastruktúra-szolgáltatójának követelményeit; Terraform esetén őrizze meg a létrehozott beállítási, távoliállapot- és hitelesítési lépéseket. Válasszon ki és rögzítsen egy ellenőrzött, 1.37.0-s vagy újabb AZD-verziót; ez a részlet a bejelentésben szereplő minimális verziót használja.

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

Az értékelési lépéshez szükség van egy véglegesített `evals/azure.eval.yaml`fájlra, a benne hivatkozott szolgáltatásra itt: `azure.yaml`, ellenőrzött, nem titkos teszteszközökre, valamint arra, hogy a folyamat hozzáférjen a hivatkozott adatkészletekhez, értékelőkhöz és modelltelepítésekhez. Konfigurálja az `quality` értékelést, mielőtt engedélyezi ezt a lépést; hagyja ki a lépést és az értékelések telepítését is, ha a projekt nem használja ezeket. Önmagában a futás befejeződése nem minőségi kapu: ez a példa megköveteli, hogy az összes eset legalább 90%-a sikeres legyen.

Minden szakaszhoz használjon külön AZD-környezetet és megfelelő jóváhagyásokat. A párhuzamossági csoport csak ezt a munkafolyamatot sorosítja, az ugyanazt az ügynököt frissítő egyéb eszközöket vagy adattárakat nem. Adja meg a folyamat identitásának a szükséges erőforrás- és Foundry-engedélyeket, és az esetleg szükséges futásidejű hitelesítő adatokat titkos kulcsokként tárolja, ne véglegesített konfigurációban. Lásd a [teljes Foundry CI-/CD-útmutatót](https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli) a szolgáltatóspecifikus követelményekért.

**4. Ellenőrizze, hogy működik-e**

```bash
# Push a change to trigger the pipeline
git commit -am "Trigger pipeline" --allow-empty
git push
```

Nyissa meg a GitHub-adattár **Actions** lapját, és figyelje a munkafolyamat futását `azd provision` és `azd deploy` automatikus végrehajtását.

> **Miért fontosak az összevont hitelesítő adatok?:** A korábbi folyamatokban ügyfél-titkos kulcsot tároltak a GitHubon. Az OIDC összevont hitelesítő adatai teljesen megszüntetik ezt a titkos kulcsot – a GitHub futás közben rövid élettartamú tokent kér, ami biztonságosabb, és nem kell megújítani vagy attól tartani, hogy kiszivárog. Ezt állítja be alapértelmezés szerint a `azd pipeline config` parancs.

> **Titkos kulcsok és változók:** A nem érzékeny azonosítók (`AZURE_CLIENT_ID`és hasonlók) az adattár **változói közé kerülnek**. Ha az alkalmazásának valóban szüksége van titkos kulcsra a buildeléskor, adja hozzá GitHub- **titkos kulcsként** és hivatkozzon rá ezzel: `${{ secrets.NAME }}`– futásidőben azonban inkább a Key Vaultot és a felügyelt identitást részesítse előnyben (lásd: [3. fejezet](../chapter-03-configuration/authsecurity.md)).

**Éles munkafolyamat a folyamat konfigurálásával:**

```bash
# 1. Set up production environment
azd env new production
azd env set AZURE_OPENAI_CAPACITY 100

# 2. Configure the pipeline
azd pipeline config --provider github

# 3. Review the generated trigger, provisioning/deployment steps, and approvals
```

#### Lépésről lépésre: Azure DevOps Pipelines

A GitHub Actions helyett inkább az Azure DevOpsot használja? Az azd natív módon támogatja a `azdo` szolgáltatót. A folyamat szinte azonos – az azd létrehozza a folyamatfájlt, létrehoz egy szolgáltatáskapcsolatot, és beállítja a hitelesítést.

**1. Ellenőrizze, hogy van-e Azure DevOps-projektje**

Szüksége van egy szervezetre és egy projektre itt: `https://dev.azure.com/<your-org>`. Hozzon létre egy személyes hozzáférési tokent (PAT) a következő hatókörökkel: **Build (Olvasás és végrehajtás)**, **Code (Olvasás és írás)**, valamint **Service Connections (Olvasás, lekérdezés és kezelés)** – az azd kérni fogja a tokent.

**2. Konfigurálja a folyamatot**

```bash
azd pipeline config --provider azdo
```

Az azd a következőket végzi el:
- Bekéri az Azure DevOps-szervezetet és -projektet
- Létrehoz (vagy újra felhasznál) egy **szolgáltatáskapcsolatot** az Azure-hoz, szolgáltatásnév használatával
- Konfigurálja a **munkaterhelés-identitás összevonását (OIDC)** protokollt, így nem tárol ügyfél-titkos kulcsot
- Konfigurál egy folyamatdefiníciót (jellemzően `.azdo/pipelines/azure-dev.yml`) a projekt folyamatának sablonjából

**3. Ellenőrizze a létrehozott folyamatot**

Használja a projekt létrehozott folyamatát, beleértve a **Azure-szolgáltatáskapcsolatot és az AZD-hitelesítési lépéseket**. Hivatalos [Azure Pipelines beállítási útmutatója](https://learn.microsoft.com/azure/developer/azure-developer-cli/pipeline-azure-pipelines) az alábbi telepítőrészt mutatja be; ez **csak telepítés**, , nem futtatható, hitelesített üzembehelyezési munkafolyamat:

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

Telepítse az AZD Azure DevOps-bővítményt, ha ez a feladat nem érhető el a szervezetében. Foundry-feladatok esetén ellenőrizze, hogy az AZD 1.37.0+ verziójú-e, és telepítse a következőt: `microsoft.foundry` a futtatókörnyezetre, továbbá telepítse a következőt: `azure.ai.evaluations` ha értékelésekre van szükség. Ne másoljon be csupasz `azd provision`/`azd deploy` shell-lépéseket hitelesítés nélkül: a szolgáltatáskapcsolat konfigurálása önmagában nem hitelesít automatikusan minden folyamatot az AZD-ben. Kövesse a létrehozott sablon OIDC-bejelentkezési lépéseit és az engedélyezett feladatkörnyezetet, majd adja meg a kiválasztott környezetet, az/előfizetést/és a helyet.

**4. Honnan származnak a változók?**

Az azd a környezeti értékeket (`AZURE_ENV_NAME`, `AZURE_LOCATION`, `AZURE_SUBSCRIPTION_ID`) egy **változócsoportként** tárolja az Azure DevOpsban, hogy a folyamat hozzáférhessen. Megtekintheti és szerkesztheti őket itt: **Pipelines → Library**.

> **Ugyanaz az OIDC-előny, mint a GitHub esetében:** az `azdo` szolgáltató alapértelmezés szerint szintén beállítja a munkaterhelés-identitás összevonását, így a szolgáltatáskapcsolat nem tárol ügyfél-titkos kulcsot – az Azure DevOps futásidőben rövid élettartamú tokent vált be. Csak akkor adja meg a `--auth-type client-credentials` paramétert, ha a szervezete még nem tud OIDC-t használni.

**5. Futtassa**

```bash
git commit -am "Add Azure DevOps pipeline" --allow-empty
git push
```

Nyissa meg a **Pipelines** lapot az Azure DevOpsban, és figyelje `azd provision` a `azd deploy` futást.

### Összetevők hozzáadása a következővel: `azd add`

Fokozatosan adjon Azure-szolgáltatásokat egy meglévő projekthez:

```bash
# Add a new service component interactively
azd add
```

Ez különösen hasznos éles AI-alkalmazások bővítésekor – például vektorkereső szolgáltatás, új ügynökvégpont vagy monitorozási összetevő hozzáadásakor egy meglévő üzembe helyezéshez.

## További források

- **Azure Well-Architected Framework**: [AI-munkaterhelések útmutatója](https://learn.microsoft.com/azure/well-architected/ai/)
- **Microsoft Foundry-dokumentáció**: [Hivatalos dokumentáció](https://learn.microsoft.com/azure/ai-studio/)
- **Közösségi sablonok**: [Azure-minták](https://github.com/Azure-Samples)
- **Discord-közösség**: [#Azure-csatorna](https://discord.gg/microsoft-azure)
- **Ügynökképességek az Azure-hoz**: [microsoft/github-copilot-for-azure a skills.sh webhelyen](https://skills.sh/microsoft/github-copilot-for-azure) – Újrafelhasználható ügynökképességek az Azure AI-hoz, a Foundryhoz, az üzembe helyezéshez, a költségoptimalizáláshoz és a diagnosztikához. Telepítés a szerkesztőben:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

**Fejezetek közötti navigáció:**
- **📚 A kurzus főoldala**: [AZD kezdőknek](../../README.md)
- **📖 Aktuális fejezet**: 8. fejezet – Éles és nagyvállalati minták
- **⬅️ Előző fejezet**: [7. fejezet: Hibaelhárítás](../chapter-07-troubleshooting/debugging.md)
- **⬅️ Kapcsolódó tartalom**: [AI Workshop Lab](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 A kurzus befejeződött**: [AZD kezdőknek](../../README.md)

**Ne feledd**: Az éles AI-munkaterhelések gondos tervezést, felügyeletet és folyamatos optimalizálást igényelnek. Indulj ki ezekből a mintákból, és igazítsd őket a saját követelményeidhez.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->