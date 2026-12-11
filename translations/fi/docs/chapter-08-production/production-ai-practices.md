# AZD:n tuotanto-AI-kuormien parhaat käytännöt

**Luvun navigointi:**
- **📚 Kurssin etusivu**: [AZD aloittelijoille](../../README.md)
- **📖 Nykyinen luku**: Luku 8 – tuotanto- ja yritysmallit
- **⬅️ Edellinen luku**: [Luku 7: Vianmääritys](../chapter-07-troubleshooting/debugging.md)
- **⬅️ Liittyy myös aiheeseen**: [AI-työpajalaboratorio](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 Kurssi suoritettu**: [AZD aloittelijoille](../../README.md)

## Yleiskatsaus

Tässä oppaassa esitellään tuotantokäyttöön tarkoitettuja AI-suunnittelumalleja Azure Developer CLI:n (AZD)avulla. Tämä on suunnittelun viiteopas, ei käyttöönotettava sovellus eikä tuotantokäyttöön sertifioitu ratkaisu.

**Esimerkkien rajaukset:** Ellei toisin nimenomaisesti sanota, Bicep-katkelmat olettavat, että parametrit ja viitatut resurssit on määritetty ympäröivässä mallissa. Niistä puuttuvat isäntäkuvat/palvelupaketit, identiteetit, roolimääritykset, DNS, tulosteet ja muu tarvittava integrointi. YAML-palvelupolut ja koukkujen/testiskriptit ovat esimerkinomaisia tiedostoja, jotka sinun on luotava **omaan sovellukseesi**; eivätkä ne sisälly tähän kurssiin. Käytä pohjana toimivaa AZD-esimerkkiä, käännä koko infrastruktuuri ja testaa sitä eristetyssä ympäristössä ennen tuotantokäyttöä.

## Keskeiset haasteet

Yleisiä tuotantokäytön huolenaiheita ovat usean palvelun käyttöönotot, identiteettien ja salaisuuksien hallinta, skaalautuvuus, kustannusten hallinta ja valvonta. Tässä ei esitetä väitteitä niiden mitatusta yleisyydestä.

## Tuotantokäytön arkkitehtuurimallit

### Malli 1: mikropalveluihin perustuva AI-arkkitehtuuri

**Käyttökohde**: Monimutkaiset AI-sovellukset, joissa on useita toimintoja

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

**AZD-toteutus**:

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

### Malli 2: tapahtumapohjainen AI-käsittely

**Käyttökohde**: Eräkäsittely, asiakirjojen analysointi ja asynkroniset työnkulut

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

Tämä luo vain nimiavaruuden osia, ei keskittimiä, jonoja, tilauksia tai Function-käynnistimiä. Toimiva Function tarvitsee myös isännöintipalvelupaketin, suoritusympäristön/tallennustilan määrityksen, liitetyn identiteetin, RBAC:n ja verkkoyhteyden. Key Vault -viittaus edellyttää oikeutta salaisuuden lukemiseen; päätepisteen URL-osoite ei itsessään ole tunnistetieto.

## AI-agentin kunnon tarkastelu

Kun perinteinen verkkosovellus hajoaa, oireet ovat tuttuja: sivu ei lataudu, API palauttaa virheen tai käyttöönotto epäonnistuu. AI-pohjaiset sovellukset voivat hajota kaikilla näillä tavoilla, mutta ne voivat myös toimia virheellisesti huomaamattomammin, ilman selkeitä virheilmoituksia.

Tässä osiossa muodostetaan malli AI-kuormien valvontaan, jotta tiedät, mistä etsiä, kun jokin ei tunnu toimivan oikein.

### Miten agentin kunnon valvonta eroaa perinteisen sovelluksen kunnon valvonnasta

Myös perinteisissä sovelluksissa voi esiintyä vaikeasti havaittavia oikeellisuusongelmia. AI-agentti tuo tavanomaisten käytettävyys- ja oikeellisuushuolien rinnalle vasteiden laadun epädeterministisyyden. Ajattele agentin kuntoa kahtena tasona:

| Taso | Mitä tarkkailla | Mistä etsiä |
|-------|--------------|---------------|
| **Infrastruktuurin kunto** | Onko palvelu käynnissä? Onko resurssit valmisteltu? Ovatko päätepisteet tavoitettavissa? | `azd monitor`, Azure-portaalin resurssikunto, säilön/sovelluksen lokit |
| **Toiminnan kunto** | Vastaako agentti oikein? Ovatko vastaukset oikea-aikaisia? Kutsutaanko mallia oikein? | Application Insights -jäljitykset, mallikutsujen viivemittarit, vastausten laatulokit |

Infrastruktuurin kunto on tuttu asia – se on sama kaikissa azd-sovelluksissa. Toiminnan kunto on uusi valvontakerros, jonka AI-kuormat tuovat mukanaan.

### Mistä etsiä, kun AI-sovellukset eivät toimi odotetusti

Jos AI-sovelluksesi ei tuota odottamiasi tuloksia, tässä on käsitteellinen tarkistuslista:

1. **Aloita perusasioista.** Onko sovellus käynnissä? Saako se yhteyden riippuvuuksiinsa? Tarkista `azd monitor` ja resurssien kunto kuten minkä tahansa sovelluksen kohdalla.
2. **Tarkista yhteys malliin.** Kutsuuko sovelluksesi AI-mallia onnistuneesti? Epäonnistuneet tai aikakatkaistut mallikutsut ovat yleisin AI-sovellusten ongelmien syy, ja ne näkyvät sovelluslokeissa.
3. **Tarkastele syötteitä ja maadoitusta turvallisesti.** Väärät vastaukset voivat johtua hausta, ohjeista, mallin rajoituksista tai työkalujen suorittamisesta. Käytä käyttöoikeuksin suojattuja ja arkaluonteisista tiedoista puhdistettuja diagnostiikkatietoja. Älä ota käyttöön kaiken kattavaa kehotteiden/ja vastausten lokitusta tuotantoympäristössä.
4. **Tarkastele vastausviivettä.** AI-mallikutsut ovat hitaampia kuin tavalliset API-kutsut. Jos sovellus tuntuu verkkaiselta, tarkista, ovatko mallin vastausajat pidentyneet – tämä voi kertoa rajoituksista, kapasiteettirajoista tai alueellisesta ruuhkasta.
5. **Tarkkaile kustannusmerkkejä.** Odottamattomat piikit tunnusten käytössä tai API-kutsuissa voivat kertoa silmukasta, väärin määritetystä kehotteesta tai liian monista uusintayrityksistä.

Havainnointityökaluja ei tarvitse ottaa heti haltuun. Tärkeintä on ymmärtää, että AI-sovelluksissa on valvottavana ylimääräinen toimintakerros ja että azd:n sisäinen valvonta (`azd monitor`) antaa lähtökohdan molempien tasojen tutkimiseen.

---

## Tietoturvan parhaat käytännöt

### 1. Nollaluottamuksen tietoturvamalli

**Toteutusstrategia**:
- Palveluiden välistä viestintää ei sallita ilman todennusta
- Kaikissa API-kutsuissa käytetään hallittuja identiteettejä
- Verkon eristäminen yksityisillä päätepisteillä
- Vähimmän oikeuden käyttöoikeuksien hallinta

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

### 2. Salaisuuksien turvallinen hallinta

**Key Vault -integrointimalli**:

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

Määritä suoritusympäristön identiteetti `Key Vault Secrets User` sopivaan laajuuteen ja liitä se isäntään; `enableRbacAuthorization` ei yksinään anna käyttöoikeuksia. Suosi OpenAI:n hallitun identiteetin todennusta käyttämällä `disableLocalAuth: true`. Valinnainen avainsalaisuus on järkevä vain, jos tili on tarkoituksella määritetty käyttämään avainta, ja valmistelun suorittavalla tunnuksella on oltava oikeus kirjoittaa salaisuuksia.

### 3. Verkon tietoturva

**Yksityisen päätepisteen määritys**:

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

Yksityiset päätepisteet edellyttävät myös yksityisen DNS-vyöhykkeen ryhmiä/VNet-linkkejä ja sovelluksen VNet-integrointia. Ne eivät automaattisesti estä julkista käyttöä: poista AI-tilin julkisen verkon käyttö nimenomaisesti käytöstä, kun olet varmistanut yksityisen yhteyden ja käyttöönottokäytön toimivuuden.

## Suorituskyky ja skaalautuvuus

### 1. Automaattisen skaalauksen strategiat

**Container Apps -automaattinen skaalaus**:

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

### 2. Välimuististrategiat

**Redis-välimuisti AI-vastauksille**:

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

Azure Cache for Redis Basic/Standard- ja/Premium-tasot ovat poistumassa käytöstä [-polulla. Käytä uusissa ratkaisuissa Azure Managed Redis -palvelua ja sen dokumentoituja SKU-, identiteetti- ja TLS-määrityksiä sen sijaan, että kopioisit tämän vanhan resurssin uuteen tuotantojärjestelmään. Yhteysmerkkijonorivi on toimimaton paikkamerkki, ei tunnistetieto. Jaa välimuistiavaimet valtuutuksen, mallin](https://learn.microsoft.com/azure/azure-cache-for-redis/retirement-faq)ohjeiden ja haun version mukaan ja määritä niille vanhenemisaika; pelkkään kyselyyn perustuva yhteinen välimuisti voi paljastaa toisen käyttäjän tiedot./4. Kuormantasaus ja liikenteen hallinta

### 3. Kuormantasaus ja liikenteen hallinta

**Application Gateway ja WAF**:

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

Tämä on vain osittainen yhdyskäytäväresurssi: todellinen käyttöönotto tarvitsee lisäksi yhdyskäytävän aliverkon/IP-määrityksen, etupään IP-osoitteet ja portit sekä TLS-kuuntelijat/varmenteet, taustajärjestelmän HTTP-asetukset/koettimet, reitityssäännöt ja prioriteetit sekä tarkistetun WAF-käytännön. TLS-isäntänimen/SNI:n ja todennuksen on vastattava Container Apps -taustajärjestelmää.

## 💰 Kustannusten optimointi

### 1. Resurssien mitoitus tarpeen mukaan

**Ympäristökohtaiset määritykset**:

Nämä nimet ovat **esimerkinomaisia mukautetun mallin syötteitä**, eivätkä automaattisia AZD-asetuksia. Yhdistä kukin niistä ensin `infra/main.parameters.json`/Bicep- ja isäntäasetuksiin. Esimerkiksi RAG-esimerkissä käytetään nimiä `AZURE_SEARCH_SERVICE_SKU` ja `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY`, ei alla olevia yleisnimiä. Määritä Container Apps -muistin yksiköksi jokin tuettu arvo, kuten `1Gi` todellisessa resurssissa. Ota infrastruktuurimuutokset käyttöön komennolla `azd up` tai `azd provision`; `azd deploy` ei yksin ota Bicep-muutoksia käyttöön.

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

### 2. Kustannusten valvonta ja budjetit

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

Vaihda esimerkin vastaanottajat ja tarkista laajuuden/käyttöoikeudet. Budjettihälytykset perustuvat viiveellä päivittyviin laskutustietoihin, eivätkä ne aseta kulutusrajaa.

### 3. Tunnusten käytön optimointi

**OpenAI-kustannusten hallinta**:

Tämä on vain merkkeihin perustuva heuristiikka käyttöliittymän esikatselua varten, **ei** mallin tunnusrajan tarkistin. Tuotantokoodissa on käytettävä käyttöönotetulle mallille sopivaa tokenisoijaa ja huomioitava järjestelmäohjeet, työkalujen skeemat, keskusteluhistoria ja tulosteen budjetti. Hylkää liian pitkä käyttäjän viesti sen sijaan, että katkaisisit sen huomaamatta.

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

## Valvonta ja havainnoitavuus

### 1. Kattava Application Insights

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

### 2. AI-kohtainen valvonta

**AI-mittareiden mukautetut koontinäytöt**:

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

Tämä JSON on sovelluksessa määritelty luonnos, ei Azure-portaalin koontinäyttöön tuotava skeema. Tunnuskustannusten/kyselyt edellyttävät, että sovelluksesi lähettää juuri nämä mukautetut mittarit; AZD ei luo niitä. Muokkaa riippuvuussuodattimet vastaamaan todellista mallin päätepistettä/jäljityksen nimiä.

### 3. Kuntotarkistukset ja käytettävyyden valvonta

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

## Palautuminen katastrofeista ja korkea käytettävyys

Edeltävä testi edellyttää, että App Service `webApp` ja Application Insights -resurssi ovat jo olemassa. Tavalliset käytettävyystestit ovat maksullisia ja edellyttävät tavoitettavaa päätepistettä; vain yksityiseen verkkoon rajatut sovellukset tarvitsevat niille sopivan yksityisen valvontaratkaisun. URL-osoitteen ping-testit ovat vanhentuneita; käytä [tavallisia käytettävyystestejä](https://learn.microsoft.com/azure/azure-monitor/app/availability).

### 1. Usean alueen käyttöönotto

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

Ympäristömuuttujat eivät valitse resurssien sijainteja. IaC:n on valmisteltava erilliset alueelliset isännät ja sidottava kukin palvelu tunnisteilla `resourceName` tai `azd-service-name` Tämä Traffic Manager -esimerkki kuvaa **erillistä App Service -topologiaa** (`primaryAppService`/`secondaryAppService`), ei reititystä Container Apps -määrityksille. Container Apps edellyttää asianmukaisesti määritettyä ulkoista päätepistettä/Front Door -palvelua ja TLS:ää/mukautetun toimialueen reititystä sekä kuntotarkistuksia.

### 2. Tietojen varmuuskopiointi ja palautus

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

Pelkkä holvi ei varmuuskopioi mitään. Määritä **kuormaan sopiva tuettu käytäntö ja varmuuskopiointiesiintymä**, lähteen käyttöoikeudet, säilytysaika ja palautustestit käyttämällä [Azure Backupin tukimatriiseja](https://learn.microsoft.com/azure/backup/backup-support-matrix). Isännöidyille Azure OpenAI -mallin käyttöönottoasetuksille ei ole yleistä Azure Backup -käytäntöä. Säilytä infrastruktuurin/ja mallin käyttöönottojen määritykset lähdekoodinhallinnassa. Suojaa ladatut asiakirjat, sovellustiedot ja hienosäädön aineistot kunkin taustapalvelun tukemilla varmuuskopiointi- ja/vientitoiminnoilla. Määritä ja testaa RPO/ja RTO nimenomaisesti.

## DevOps- ja CI/CD-integrointi

### 1. GitHub Actions -työnkulku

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

Tämä on työnkulun **vain testaukseen tarkoitettu osa** ja edellyttää, että olet luonut `requirements.txt`, `tests/`sekä kaksi turvaskriptiä. Lisää todennetut OIDC-valmistelu- ja/käyttöönottotyöt lähteestä [CI/CD-putken määritys](#cicd-pipeline-configuration), johon sisältyvät `needs: test`, luotettu push-tapahtuma/ja manuaalinen käynnistys sekä suojatut GitHub-ympäristöt. Älä ota käyttöön epäluotettavaa pull request -koodia pilvitunnistetiedoilla. Uudella suorittimella ei ole valittuna paikallista AZD-ympäristöä; anna ympäristön/tilaus- ja/sijaintisyötteet ja käytä asetusta `azd auth login`pelkän `azure/login`.

### 2. Infrastruktuurin validointi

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

Odotettu tulos: poistumiskoodi on nolla ja valmistumisviesti näytetään vain, kun kaikki odotetut tyypit ovat olemassa ja nimetty mallin käyttöönotto on valmisteltu. Tämä tarkistaa resurssiluettelon/valmistelutilan, **ei** resurssien kuntoa, tarkkaa topologiaa, RBAC-määrityksiä, verkkoyhteyttä eikä mallin toimintaa. Mukauta odotetut tyypit arkkitehtuuriisi ja suorita sen jälkeen erillinen todennettu sovelluksen valmiustesti.

## Tuotantovalmiuden tarkistuslista

### Tietoturva ✅
- [ ] Kaikki palvelut käyttävät hallittuja identiteettejä
- [ ] Salaisuudet tallennetaan Key Vaultiin
- [ ] Yksityiset päätepisteet määritetty
- [ ] Verkon suojausryhmät otettu käyttöön
- [ ] RBAC ja vähimmät oikeudet
- [ ] WAF käytössä julkisissa päätepisteissä

### Suorituskyky ✅
- [ ] Automaattinen skaalaus määritetty
- [ ] Välimuisti otettu käyttöön
- [ ] Kuormantasaus määritetty
- [ ] CDN staattiselle sisällölle
- [ ] Tietokantayhteyksien poolaus
- [ ] Tunnusten käytön optimointi

### Valvonta ✅
- [ ] Application Insights määritetty
- [ ] Mukautetut mittarit määritetty
- [ ] Hälytyssäännöt määritetty
- [ ] Koontinäyttö luotu
- [ ] Kuntotarkistukset toteutettu
- [ ] Lokien säilytyskäytännöt

### Luotettavuus ✅
- [ ] Käyttöönotto usealle alueelle
- [ ] Varmuuskopiointi- ja palautussuunnitelma
- [ ] Katkaisijat toteutettu
- [ ] Uusintayrityskäytännöt määritetty
- [ ] Hallittu heikentynyt toimintatila
- [ ] Kuntotarkistusten päätepisteet

### Kustannusten hallinta ✅
- [ ] Budjettihälytykset määritetty
- [ ] Resurssit mitoitettu tarpeen mukaan
- [ ] Kehitys- ja/testausympäristöjen alennukset käytössä
- [ ] Varatut instanssit hankittu
- [ ] Kustannusten valvonnan koontinäyttö
- [ ] Säännölliset kustannuskatselmukset

### Vaatimustenmukaisuus ✅
- [ ] Tietojen sijaintivaatimukset täytetty
- [ ] Tarkastuslokien kirjaaminen käytössä
- [ ] Vaatimustenmukaisuuskäytännöt käytössä
- [ ] Tietoturvan perustasot toteutettu
- [ ] Säännölliset tietoturva-arvioinnit
- [ ] Häiriötilanteiden toimintasuunnitelma

## Suorituskyvyn vertailuarvot

### Esimerkinomaiset tuotantotavoitteet

Nämä ovat esimerkinomaisia SLO-tavoitteita neuvoteltaviksi ja kuormitustestattaviksi, eivät mitattuja vertailuarvoja tai takuita. Vastausviive riippuu mallin/tulosteen pituudesta; kuukausittaiset tunnuskulut riippuvat liikenteestä ja hinnoista, eivät pelkästä tunnusmäärästä.

| Mittari | Tavoite | Valvonta |
|--------|--------|------------|
| **Vastausaika** | < 2 sekuntia | Application Insights |
| **Käytettävyys** | 99.9% | Käytettävyyden valvonta |
| **Virheprosentti** | < 0.1% | Sovelluslokit |
| **Mallin kulut** | < $500/kuukaudessa (esimerkkibudjetti) | Kustannusten hallinta |
| **Samanaikaiset käyttäjät** | 1000+ | 1000+ |
| **Palautumisaika** | < 1 tunti | Palautumisharjoitukset |

### Kuormitustestaus

Seuraava on kuormitustestiskriptin käyttöliittymäluonnos **sinun on toteutettava**; tämä tietovarasto ei tarjoa `scripts/load_test.py`. Määritä pyyntöjen hyötykuormat, todennus, edustavat kuormitukset ja viiveen prosenttipisteet/virheväittämät ja kulutusraja valitsemassasi kuormitustestaustyökalussa ennen suorittamista:

```bash
# Load testing script for AI applications
python scripts/load_test.py \
  --endpoint https://your-ai-app.azurewebsites.net \
  --concurrent-users 100 \
  --duration 300 \
  --ramp-up 60
```

## 🤝 Yhteisön parhaat käytännöt

Microsoft Foundry Discord -yhteisön palautteen perusteella:

### Yhteisön tärkeimmät suositukset:

1. **Aloita pienestä ja kasvata vähitellen**: Aloita perus-SKU:illa ja kasvata käyttöä todellisen käytön perusteella
2. **Valvo kaikkea**: Ota kattava valvonta käyttöön heti alusta alkaen
3. **Automatisoi tietoturva**: Käytä infrastruktuuria koodina tietoturvan yhdenmukaisuuden varmistamiseksi
4. **Testaa perusteellisesti**: Sisällytä tekoälykohtainen testaus putkeesi
5. **Suunnittele kustannukset**: Seuraa tunnusten käyttöä ja määritä budjettihälytykset ajoissa

### Yleisiä sudenkuoppia, joita kannattaa välttää:

- ❌ API-avainten kovakoodaaminen koodiin
- ❌ Asianmukaisen valvonnan käyttöönoton laiminlyönti
- ❌ Kustannusten optimoinnin sivuuttaminen
- ❌ Virhetilanteiden testaamatta jättäminen
- ❌ Käyttöönotto ilman kuntotarkistuksia

## AZD AI CLI -komennot ja laajennukset

AZD sisältää kasvavan joukon tekoälykohtaisia komentoja ja laajennuksia, jotka tehostavat tekoälyn tuotantotyönkulkuja. Nämä työkalut kurovat umpeen paikallisen kehityksen ja tekoälykuormitusten tuotantoon viennin välistä kuilua.

> **Foundryn GA-päivitys (2026-11-09):** paketti `microsoft.foundry` saavutti **1.0 / yleisen saatavuuden** päivänä [5. marraskuuta 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Käytä **`azd >= 1.37.0`** tässä työnkulussa. Aiempi `azd 1.37.2`, agents beta.23- ja evaluations beta.2 -katsaus on säilytetty alla siirtymähistoriana, ei nykyisenä pakettiversiona. Tämä on dokumentaation/lähdekatselmus, ei käynnissä olevan käyttöönoton validointi eikä väite siitä, että jokainen valinnainen laajennus, API tai esiversio-ominaisuus olisi GA.

### AZD:n AI-laajennukset

AZD käyttää laajennusjärjestelmää tekoälykohtaisten toimintojen lisäämiseen. Asenna ja hallitse laajennuksia seuraavasti:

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

**Saatavilla olevat AI-laajennukset:**

| Laajennus | Käyttötarkoitus | Tila |
|-----------|---------|--------|
| `microsoft.foundry` | Metapaketti, joka asentaa alla olevat seitsemän ydinlaajennusta; sillä ei ole omaa komentoryhmää | GA-paketti 1.0 |
| `azure.ai.agents` | `azd ai agent`: agenttien määritys, paikallinen suoritus ja operointi | Sisältyy; versioidaan itsenäisesti |
| `azure.ai.connections` | `azd ai connection`: projektin yhteydet | Sisältyy; versioidaan itsenäisesti |
| `azure.ai.inspector` | `azd ai inspector`: paikallinen Agent Inspector -käyttöliittymä | Sisältyy; versioidaan itsenäisesti |
| `azure.ai.projects` | `azd ai project`: projektin resurssit ja mallien käyttöönotot | Sisältyy; versioidaan itsenäisesti |
| `azure.ai.routines` | `azd ai routine`: aikataulut ja käynnistimet | Sisältyy; versioidaan itsenäisesti |
| `azure.ai.skills` | `azd ai skill`: uudelleenkäytettävät toimintaohjeet | Sisältyy; versioidaan itsenäisesti |
| `azure.ai.toolboxes` | `azd ai toolbox`: versioidut työkalukokoelmat | Sisältyy; versioidaan itsenäisesti |
| `azure.ai.evaluations` | Arviointiaineistot, arvioijat, arviointiryhmät ja suoritukset | Asennetaan erikseen/julkaisu |
| `azure.ai.dataset` | Aineistojen rekisteröinti ja versiointi | Asennetaan erikseen/julkaisu |
| `azure.ai.finetune` | Foundry-mallien hienosäätö | Asennetaan erikseen/julkaisu |
| `azure.ai.models` | Foundryn mukautetut mallit | Asennetaan erikseen/julkaisu |

Asentaminen `azure.ai.agents` yksittäin on edelleen tuettua, ja se asentaa tarvittavat riippuvuudet; paketti on kurssin oletusvalinta GA-työnkulussa. Paketin GA-tila ei takaa kaikkien sen komponenttien valinnaisten ominaisuuksien julkaisutilaa. Katso [laajennusten paketointi ja verifiointi](https://learn.microsoft.com/azure/foundry/agents/how-to/install-cli-foundry-extensions) ja tarkista asennettujen komentojen ohjeet ennen käyttöä.

> Päivitä ensin CLI:n ydin komennolla `azd update` tai sopivalla [asennuksen/päivitysmenetelmällä](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd), suorita sitten `azd ext upgrade microsoft.foundry`. Päivitä erikseen asennetut evaluations-laajennukset tarpeen mukaan komennolla `azd ext upgrade azure.ai.evaluations`. Ytimessä ei ole `azd upgrade` -komentoa. Kirjaa itsenäisesti versioidut laajennukset tuotantoautomaatioon ja tarkista ne; päivitys ei siirrä vanhaa määritystä automaattisesti.

### Viimeaikaiset julkaisut ja korjaukset

| Julkaisu | Mitä tämä muuttaa kurssin kannalta |
|---------|------------------------------|
| `microsoft.foundry` 1.0 GA (2026-11-05) | Käytä oletuksena seitsemän laajennuksen pakettia, säilytä agentin/käyttöönottoasetukset tiedostossa `azure.yaml`, testaa paikallisesti Agent Inspectorilla ja lataa koodi etäkäyttöistä Foundry-koontia varten. Asenna evaluations erikseen ja asenna tarvittavat laajennukset uudelleen CI-ajoympäristöihin. |
| `azd 1.37.0` | Lisää vakaat käyttöönoton esikatselun API:t ja korjaa laajennusten muokkaukset, jotka kirjoittivat uudelleen asiaankuulumattomia `azure.yaml` asetuksia. |
| `azd 1.37.1` | Korjaa Ctrl+C:n välittyminen laajennusten välillä ja erottaa peruutukset/aikakatkaisuista ja yleisistä virheistä. |
| `azd 1.37.2` | Parantaa provisioinnin validointia: kriittisten varoitusten oletusarvo on **Ei**, epäonnistua ilman vahvistusta valvomattomissa suorituksissa, ja peruutus ohittaa provisioinnin jälkeiset koukut. Korjaa myös ympäristöarvojen selvittämättömyyden Deployment Stacks -estoluetteloissa, kun kyseinen alfaominaisuus on käytössä. |
| Agents `beta.22` | Siirtää arvioinnin muotoon `azd ai eval`, muuttaa optimoinnin GA v1 -API:n käyttöön, edellyttää monikollista muotoa `toolboxes`, ja erottaa hallitun suoritusympäristön, äänen ja pitkäkestoisen suorituksen esikatselun käyttöönotot. Korjaa ympäristökohtaisen mallin valinnan ja työkalupakin todennuksen. |
| Agents `beta.23` | Tuo näkyviin `init --harness`; korjaa A2A 0.3 -vastauksen tulosteen ja virheelliset prompt-agenttien polut/moduulit infrastruktuurikerrosten välillä, aktivoinnin aikakatkaisun diagnostiikan ja säilytetyt kehittäjän RBAC-varoitukset. |
| Evaluations `beta.2` | Edellyttää arviointimäärityksessä camelCase-muotoa, lisää staattisen/simuloidun keskustelun luontituen ja eksplisiittiset paikallisten tiedostojen lähteet sekä korjaa aineiston identiteetin/versioiden käsittelyn, laatukynnyksen määrät ja epäonnistuneiden suoritusten diagnostiikan. |

Agentin aktivoinnin aikakatkaisu **ei** todista käyttöönoton epäonnistumista: tarkista yritetty versio ja sen tila ennen uudelleenyritystä. Kehittäjän RBAC-varoitukset voivat jäädä näkyviin, vaikka provisiointi onnistuu; ratkaise puuttuva käyttöoikeus ennen kuin kutsut palvelua kyseisenä kehittäjänä.

Yllä olevat beta-rivit kuvaavat aiempia korjauksia ja siirtymärajoja, eivät vaatimusta lukita uudet projektit näihin versioihin.

Lähteet: [Foundryn GA-julkistus](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/), [AZD-julkaisut](https://github.com/Azure/azure-dev/releases), [agents beta.23 -julkaisu](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.23), [agents beta.22 -siirtymä](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.22)ja [evaluations beta.2 -julkaisu](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-evaluations_1.0.0-beta.2).

**Mitä pakettiin kuuluvat `skills` ja `connections` laajennukset ovat?**

Ne asennetaan ydinpaketin mukana, mutta niillä on eri käyttötarkoitukset:

- **`azure.ai.skills`** — **taito** kokoaa uudelleenkäytettäviä toimintaohjeita agenteille. Jaa tarkistetut ohjeet agenttien kesken sen sijaan, että kopioisit niitä. Taito ei itsessään toteuta työkalua eikä anna pääsyä tietoihin; käytä työkalujen suorittamiseen työkalupakkeja ja sovelluskoodia.
- **`azure.ai.connections`** — **yhteys** on hallittu linkki Foundry-projektistasi agenttien tarvitsemaan ulkoiseen resurssiin – tietolähteeseen (kuten Azure AI Searchiin), työkalun päätepisteeseen tai toiseen palveluun. Yhteydet keskittävät *minne* ja *miten* agentit käyttävät tietoja, jotta tunnistetiedot ja päätepisteet ovat yhdessä hallitussa paikassa eivätkä hajallaan koodissa.

Sinun ei tarvitse määrittää kaikkia paketin toimintoja ensimmäisen agenttisi käyttöönottoa varten. Käytä taitoja, kun agentit jakavat toimintaohjeita, ja yhteyksiä, kun ne käyttävät samoja ulkoisia resursseja.

### Agenttiprojektien alustaminen komennolla `azd ai agent init`

Komento `azd ai agent init` luo Microsoft Foundry -agenttiprojektin rungon. Jos haluat suoritettavan koodikäyttöönoton esimerkin Python 3.13+:lla ja ajantasaisella uv:llä, seuraa [GA-isännöityjen agenttien opasta](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Alla olevat komennot havainnollistavat sen sijaan **oman** ajantasaisen `azure.yaml` projektimallin käyttöönottoa; kurssi ei sisällä nimettyä paikallista mallia:

```bash
# Initialize a new agent project from a local project template
azd ai agent init --template ./templates/support-agent/azure.yaml

# Initialize and target a specific Foundry project
azd ai agent init --template ./templates/support-agent/azure.yaml --project-id <foundry-project-id>

# Adopt the template into a different directory
azd ai agent init --template ./templates/support-agent/azure.yaml --src ./agents/my-agent
```

**Tärkeät liput:**

| Lippu | Kuvaus |
|------|-------------|
| `-t, --template` | Polku tai tuettu GitHub-URI kohteeseen `azure.yaml` projektin asiakirja |
| `-p, --project-id` | Olemassa olevan Microsoft Foundry -projektin tunnus azd-ympäristöllesi |
| `-s, --src` | Luotujen agenttien lähdehakemisto tai projektia käyttöön otettaessa kohdehakemisto |
| `--deploy-mode code` | Lataa lähdekoodi etäkäyttöistä Foundry-koontia varten sen sijaan, että koontaisit paikallisen säilön |
| `--model-deployment` | Käytä alustuksessa uudelleen nimettyä olemassa olevaa mallin käyttöönottoa |
| `--kind` | Alusta `hosted`, `prompt`tai esikatselun `prompt-voice` agentti |
| `--harness` | Valinnainen suoritusympäristö komennolle `--kind prompt`; edellyttää sen esikatselun käyttöönottoa |
| `-e, --environment` | Käytettävä azd-ympäristö |

`--manifest`/`-m` on vanhentunut alias muodolle `--template`/`-t`; lipun uudelleennimeäminen ei muunna vanhaa manifestia nykyiseksi projektiasiakirjaksi. `--host containerapp` ei ole nykyinen agent-init-lippu. Käytä tavalliseen Container Apps -sovellukseen komentoa `azd init --template` ja mallia, jossa määritetään `host: containerapp`.

Projektissa, jossa on täsmälleen yksi `azure.ai.project` palvelu, `azd ai agent add support-agent --file ./agents/support-agent.yaml` lisää tai päivittää suoran agenttimäärityksen ilman provisiointia tai käyttöönottoa. Suoritusympäristön komennot hylkäävät vanhat implisiittiset `agent.yaml`/AgentManifest- ja sisäkkäiset palvelun `config:` määritykset; siirrä ne nykyiseen `azure.ai.agent` palveluun. Kun init tulostaa `cd` seuraavan vaiheen, suorita se ennen komentoa `azd up`: init ei muuta komentotulkin nykyistä hakemistoa.

**Vinkki tuotantokäyttöön**: Käytä komentoa `--project-id` muodostaaksesi suoran yhteyden olemassa olevaan Foundry-projektiin, jolloin agenttikoodisi ja pilviresurssisi yhdistyvät heti alusta lähtien.

#### Valinnaiset esikatseluominaisuudet

Hallittu suoritusympäristö, ääni ja pitkäkestoiset kutsut ovat oletusarvoisesti erikseen pois käytöstä. Aseta tarvitsemasi ominaisuuden kytkin ainoastaan **komentotulkin/CI-prosessin ympäristöön**, älä komennolla `azd env set`:

| Ominaisuus | Prosessin ympäristömuuttuja |
|---------|------------------------------|
| Hallittu suoritusympäristö (`init --kind prompt --harness ...`) | `AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` |
| Ääni (`init --kind prompt-voice`) | `AZD_ALPHA_ENABLE_AGENTS_VOICE=true` |
| Pitkäkestoinen kutsu | `AZD_ALPHA_ENABLE_AGENTS_LONG_RUNNING=true` |

Esimerkiksi suorita `export AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` Bashissa tai `$env:AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS = "true"` PowerShellissä ennen asiaankuuluvan komennon suorittamista. Yhden kytkimen asettaminen ei ota muita käyttöön. Katso [julkaistu agents README](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/README.md) kaikkien esikatselukytkinten ja rajoitusten luettelo.

### Agentin elinkaaren hallinta

Paketin `azure.ai.agents` laajennus tukee paikallista testausta ja käyttöönotettujen agenttien operointia. Asenna `azure.ai.evaluations` erikseen laadun mittaamista varten:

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

**Elinkaari lyhyesti:**

| Vaihe | Komento | Käyttö tuotannossa |
|-------|---------|----------------|
| Paikallinen testi | `azd ai agent run`, sitten `azd ai agent invoke --local "Test prompt"` | Tarkista pyynnöt ja vastaukset ennen käyttöönottoa; Azure-mallikutsut aiheuttavat edelleen kuluja |
| Ota käyttöön | `azd deploy` | Kooditilassa koosta ladattu lähdekoodi etänä Foundryssa |
| Testaa | `azd ai agent invoke` | Vahvista vastaukset ja mittaa viive ennen julkaisua |
| Diagnosoi | `azd ai agent doctor`, `azd ai agent monitor --follow` | Tarkista määritys ja/käyttöoikeudet sekä suoratoista agenttilokeja |
| Tarkasta | `azd ai agent endpoint show` | Tarkista päätepisteen todennuksen/määritys; havaitse rikkovat muutokset ajoissa |
| Mittaa | `azd ai eval init`, `generate`, `run start` | Määritä, ota käyttöön ja suorita toistettavia arviointeja |
| Paranna | `azd ai agent optimize --eval <evaluation-name> --optimize-model <optimizer-deployment>` | Optimoi agentti käyttämällä uudelleen yhteensopivaa arviointia |
| Palauta | `azd ai agent code download` | Nouda täsmälleen käyttöön otettu lähdekoodi auditointia ja/palautusta varten |
| Poista käytöstä | `azd ai agent delete --force` | Pura agentti ja sen versiot siististi |

> Suorita `azd ai agent --help` tarkistaaksesi asennetun versiosi komennot. Paketti on GA; erikseen rajatut esikatseluominaisuudet on edelleen otettava käyttöön erikseen. Ennen siivousta erota agentin poistaminen projektin poistamisesta: `azd down` poistaa uuden projektin resurssiryhmän, mutta jättää uudelleenkäytetyn projektin resurssit paikoilleen. Noudata [siivousohjeita](../chapter-02-ai-development/microsoft-foundry-integration.md#7-clean-up-deliberately).

`endpoint show` tukee isännöityjä agentteja, prompt-agentteja ja ääniagentteja, mutta päätepisteiden päivitykset ovat tuettuja vain isännöidyille agenteille; työnkulkuagentteja ei tueta. Koodin lataaminen ja yllä oleva isännöidyn agentin käytöstäpoiston esimerkki eivät ole yleisiä toimintoja kaikille agenttityypeille.

#### Arvioinnin siirto ja laatutarkistukset

Agents-versiosta **1.0.0-beta.22 (2026-10-23)**, vanhat `azd ai agent eval` komennot tarjoavat siirto-ohjeita aiemman arviointityönkulun sijaan. Älä kopioi vanhoja `eval generate --dataset ...` esimerkkejä: arviointi sijaitsee nyt kohdassa **`azd ai eval`**.

Alustetussa agenttiprojektissa todenna käyttäjä komennolla `azd auth login`, vahvista valittu ympäristö/Foundry-projektiksi ja asenna `azure.ai.evaluations`. Mallipohjaiseen pisteytykseen tarvitaan arvioijamallin käyttöönotto; generointi ja keskustelusimulaatio voivat edellyttää omia mallivalintojaan ja aiheuttaa lisäkustannuksia.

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

GA-julkistuksen esimerkissä valitse **Tietojoukko ja arvioija** ja **Vuoro** generoinnin aikana, ja valitse sitten nämä tarkistetut resurssit sekä arvioijamalli alustuksen aikana. Noudata tulostettuja seuraavia vaiheita sen sijaan, että olettaisit luotujen resurssien olevan jo rekisteröityjä. Voit myös alustaa olemassa olevan tarkistetun tietojoukon/rubriikin avulla luomatta uusia tietoja. Arviointimääritykset sijaitsevat tavallisesti tiedostossa `evals/azure.eval.yaml`, johon `azure.ai.eval` palvelu viittaa tiedostossa `azure.yaml`. Avaimet ovat **camelCase-muodossa** (`evaluationLevel`, `maxSamples`, `initializationParameters`, `dataMapping`); vanhat snake_case määritysavaimet hylätään. Viitatun määritystiedoston sisäiset polut ratkaistaan suhteessa kyseiseen tiedostoon, ei säilön juureen.

Valitse keskusteluarviointeihin **staattinen** valmiiden keskustelujen pisteyttämiseen ilman agentin käynnistämistä tai **simulaatio** keskustelujen luomiseen skenaariopohjista. Simulaatio tarvitsee agenttikohteen, simulaattorimallin ja erillisen arvioijamallin valinnan. Anna automatisoituja komentoja varten syötteet, jotka `azd ai eval init --help` ja `azd ai eval generate --help`edellyttävät; älä oleta, että generointimalli toimii myös arvioijana tai simulaattorina.

Määritä CI:tä varten selkeä laatukäytäntö käyttämällä `azd ai eval run start --help` (`--fail-on`) ja käsittele isäntäprosessin nollasta poikkeavaa poistumiskoodia virheenä. Suorituksen valmistuminen ei automaattisesti tarkoita laatukriteerien täyttymistä. Tarkista epäonnistuneet/ja virheelliset rivit sekä diagnostiikkatiedot; puuttuvat tai ristiriitaiset tulosmäärät eivät ole osoitus onnistumisesta. Rekisteröidyt tietojoukot säilyttävät palvelutunnisteensa/version; `--max-samples` ei voi rajata rekisteröityä tietojoukkoa. Julkaise tarkoituksella pienempi tietojoukko tai käytä tuettua paikallista tiedostolähdettä.

```bash
# Example CI policy: at least 90% of all test cases must pass
azd ai eval run start --eval quality --wait --no-prompt --fail-on "pass-rate=0.9"
```

Hyväksymisraja lasketaan jakamalla läpäisseiden testitapausten määrä kaikkien testitapausten määrällä; epäonnistuneet, virheelliset, ohitetut ja muut läpäisemättömät rivit lasketaan mukaan. Älä käytä hyväksymisrajaa yhdessä asetuksen `--no-wait`kanssa, sillä se palauttaa tuloksen ennen kuin tuomio on saatavilla.

#### Optimoinnin määritysten siirto

Optimointi käyttää nyt GA v1 -rajapintaa. Voit käyttää uudelleen yhteensopivaa **vuorotason, tietojoukkoon perustuvaa** arviointia uudessa työnkulussa seuraavasti:

```bash
# Replace placeholders with the evaluation name and optimizer model deployment
azd ai agent optimize --eval-config ./evals/azure.eval.yaml --eval <evaluation-name> --optimize-model <optimizer-deployment>
```

`--eval` valitsee arvioinnin; `--eval-config` valitsee sen määritystiedoston (mukaan lukien tiedostopohjaiset määritykset). `--config` käyttää sen sijaan **itsenäistä optimoinnin rajapintapyyntöä** YAML- tai JSON-muodossa. Älä välitä vanhaa agenttia `eval.yaml` tai uutta `azure.eval.yaml` komennolle `--config`, äläkä yhdistä asetusta `--config` asetuksen kanssa `--eval`/`--eval-config`. Keskustelu-, jälkipohjaiset tai simulaatioarvioinnit eivät ole keskenään vaihdettavissa tietojoukkoon perustuvan optimoinnin pikavalinnan kanssa; käytä näissä tilanteissa tuettua optimointipyyntömuotoa. Tarkista ehdokkaat ennen niiden käyttöönottoa tai julkaisemista.

Katso [arviointien viitettä tarkistetulle julkaisulle](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-evaluations_1.0.0-beta.2/cli/azd/extensions/azure.ai.evaluations/README.md) ja [optimointikomennon lähdekoodia tarkistetulle julkaisulle](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/internal/cmd/optimize.go) tarkistaaksesi tarkat asetukset.

#### Vain luku -tilassa toimivan isännöidyn agentin käyttöönoton esikatselu

Jos käytössä on olemassa oleva Foundryyn sidottu ympäristö, jossa on yhtenäinen `azure.ai.agent` palvelu, jonka versio on `kind: hosted`, vertaa tuettuja määrityksiä ennen käyttöönottoa:

```bash
azd deploy <service-name> --preview --no-prompt
```

Tämä esikatselu ei ota agenttia käyttöön. Se ei ole kattava infrastruktuurin/tietoturvaerovertailu: kehotteet,/äänet,/työnkulkuagentit, vanhat määritysasettelut ja jotkin isännöidyt asetukset eivät kuulu sen piiriin. Tulos `unknown` ei tarkoita `azd ai agent deploy` käyttöönottoa eikä erillistä `--dry-run` - tai agenttikomentoa ole; käytä ydinkäyttöönottotyönkulkua.

### Model Context Protocol (MCP) ja `azd mcp`

AZD sisältää valmiin tuen MCP-palvelimille (Alfa)-versiona, jonka avulla tekoälyagentit ja työkalut voivat olla vuorovaikutuksessa Azure-resurssiesi kanssa standardoidun protokollan välityksellä:

```bash
# Start the MCP server for your project
azd mcp start

# Review current Copilot consent rules for tool execution
azd copilot consent list
```

MCP-palvelin tarjoaa tekoälypohjaisille kehitystyökaluille pääsyn azd-projektisi kontekstiin — ympäristöihin, palveluihin ja Azure-resursseihin. Tämä mahdollistaa seuraavat:

- **Tekoälyavusteinen käyttöönotto**: Anna koodausagenttien kysellä projektin tilaa ja käynnistää käyttöönottoja
- **Resurssien etsiminen**: Tekoälytyökalut voivat selvittää, mitä Azure-resursseja projektisi käyttää
- **Ympäristön hallinta**: Agentit voivat vaihtaa kehitys-,/esituotanto- ja/tuotantoympäristöjen välillä

### Infrastruktuurin luominen toiminnolla `azd infra generate`

Tuotantokäyttöön tarkoitetuissa tekoälykuormissa voit luoda ja mukauttaa infrastruktuuria koodina sen sijaan, että luottaisit automaattiseen provisiointiin:

```bash
# Generate supported infrastructure for this project type
azd infra generate
```

Tuki riippuu projektin/isännästä ja asennetuista tarjoajista; tämä ei ole yleiskäyttöinen komento mielivaltaisten Azure-resurssien takaisinmallinnukseen eikä lupaus sekä Bicepin että Terraformin luomisesta. Suorita `azd infra generate --help` ja tarkista luotu muoto. Tuetuissa tapauksissa IaC:n tallentaminen levylle mahdollistaa seuraavat:
- Tarkista infrastruktuuri ja auditoi se ennen käyttöönottoa
- Lisää mukautettuja tietoturvakäytäntöjä (verkkosääntöjä ja yksityisiä päätepisteitä)
- Yhdistä olemassa oleviin IaC-tarkistusprosesseihin
- Versioi infrastruktuurimuutokset erillään sovelluskoodista

### Tuotannon elinkaarikoukut

AZD-koukuilla voit lisätä mukautettua logiikkaa käyttöönoton elinkaaren jokaiseen vaiheeseen — tämä on olennaista tuotantokäyttöön tarkoitetuissa tekoälytyönkuluissa:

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

**Suositellut tuotantokoukut tekoälykuormille:**

| Koukku | Käyttötarkoitus |
|------|----------|
| `preprovision` | Vahvista tekoälymallien kapasiteetin tilauskiintiöt |
| `postprovision` | Varmista yksityinen yhteys ja vaadittujen resurssien tulosteet |
| `predeploy` | Suorita tekoälyn turvallisuustestit ja validoi kehotepohjat |
| `postdeploy` | Testaa agentin vastaukset ja varmista malliyhteydet savutesteillä |

### CI/CD-putken määritys

Validoi ensin projekti paikallisesti ja suorita onnistuneesti `azd up`. Yhdistä se sitten komennolla `azd pipeline config` GitHub Actionsiin tai Azure Pipelinesiin suojattua Azure-todennusta käyttäen:

```bash
# Configure CI/CD pipeline (interactive)
azd pipeline config

# Configure with a specific provider
azd pipeline config --provider github
```

Tämä komento:
- Luo tai määrittää putken identiteetin; tarkista sen luoma roolin laajuus ja/käyttöoikeudet sen sijaan, että olettaisit vähimpien oikeuksien periaatteen toteutuvan
- Määrittää federoidut tunnistetiedot (ilman tallennettuja salaisuuksia)
- Luo tai päivittää putken määritystiedoston
- Asettaa vaaditut ympäristömuuttujat CI- ja/CD-järjestelmääsi

#### Vaihe vaiheelta: ensimmäinen GitHub Actions -putkesi

Tässä on koko opastus toimivasta azd-projektista jokaisella pushilla suoritettaviin automaattisiin käyttöönottoihin.

**1. Varmista, että projektisi on GitHubissa**

```bash
git init
git add .
git commit -m "Initial azd project"
gh repo create my-ai-app --private --source=. --push
```

**2. Suorita putken määritys**

```bash
azd pipeline config --provider github
```

azd kysyy vuorovaikutteisesti seuraavat asiat:
- Mitä Azure-tilausta ja ympäristöä käytetään
- Entra-sovelluksen **rekisteröinti ja palvelun päänimi** putkea varten
- Määrittää **federoidut tunnistetiedot (OIDC:tä käyttäen)**—jotta GitHub voi todentautua Azureen lyhytikäisillä tunnisteilla eikä **salaisuuksia tallenneta**
- Lähettää vaaditut **muuttujat** GitHub-säilöösi (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`, `AZURE_ENV_NAME`, `AZURE_LOCATION`)

**3. Perehdy luotuun työnkulkuun**

Määritä tuetussa mallipohjassa/ja tarkista `.github/workflows/azure-dev.yml`. Seuraava Foundry-esimerkki säilyttää uloskuittauksen, OIDC-kirjautumisen ja kohdeympäristön asetukset sekä asentaa GA-paketin ja arvioinnit suorittimeen. Lisää sovelluksesi työkaluketjun ja infrastruktuuritarjoajan vaatimukset; Terraformia käytettäessä säilytä sen luodut määritys-, etätilan ja todennuksen vaiheet. Valitse ja kiinnitä tarkistettu AZD-versio 1.37.0 tai uudempi; tässä katkelmassa käytetään julkistuksen vähimmäisversiota.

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

Arviointivaihe edellyttää, että `evals/azure.eval.yaml`on tallennettu versionhallintaan ja että sen palveluviite on tiedostossa `azure.yaml`, tarkistettuja ei-salaisia testiresursseja sekä putkelle käyttöoikeutta viitattuihin tietojoukkoihin, arvioijiin ja mallien käyttöönottoihin. Määritä `quality` arviointi ennen tämän vaiheen käyttöönottoa; poista sekä vaihe että arviointien asennus, jos projekti ei käytä niitä. Pelkkä suorituksen valmistuminen ei ole laatukriteeri: tämä esimerkki edellyttää, että vähintään 90 % kaikista tapauksista läpäisee.

Käytä kullekin vaiheelle erillistä AZD-ympäristöä ja asianmukaisia hyväksyntöjä. Samanaikaisuusryhmä sarjallistaa vain tämän työnkulun, ei muita työkaluja tai säilöjä, jotka päivittävät samaa agenttia. Myönnä putken identiteetille tarvittavat resurssi- ja Foundry-käyttöoikeudet ja tallenna tarvittavat suorituksenaikaiset tunnistetiedot salaisuuksiin, älä versionhallittuun määritykseen. Katso [Foundryn CI-opasta/CD:tä varten](https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli) tarjoajakohtaiset vaatimukset.

**4. Varmista, että se toimii**

```bash
# Push a change to trigger the pipeline
git commit -am "Trigger pipeline" --allow-empty
git push
```

Avaa GitHub-säilösi **Actions** -välilehti ja seuraa työnkulun suoritusta `azd provision` ja tarkista, että se toimii `azd deploy` automaattisesti.

> **Miksi federoidut tunnistetiedot ovat tärkeitä:** Vanhemmissa putkissa asiakassalaisuus tallennettiin GitHubiin. OIDC:n federoidut tunnistetiedot poistavat salaisuuden kokonaan — GitHub pyytää suorituksen aikana lyhytikäisen tunnisteen, mikä on sekä turvallisempaa että poistaa kierrätettävän tai vuotavan salaisuuden. Tämä on oletusasetus, jonka `azd pipeline config` määrittää.

> **Salaisuudet ja muuttujat:** Ei-arkaluonteiset tunnisteet (`AZURE_CLIENT_ID`, kuten muut vastaavat) kuuluvat säilön **muuttujiin**. Jos sovelluksesi todella tarvitsee salaisuuden koontivaiheessa, lisää se GitHubin **salaisuutena** ja viittaa siihen käyttämällä asetusta `${{ secrets.NAME }}`— mutta suosi ajon aikana Key Vaultia ja hallittua identiteettiä (katso [luku 3](../chapter-03-configuration/authsecurity.md)).

**Tuotantotyönkulku putken määrityksellä:**

```bash
# 1. Set up production environment
azd env new production
azd env set AZURE_OPENAI_CAPACITY 100

# 2. Configure the pipeline
azd pipeline config --provider github

# 3. Review the generated trigger, provisioning/deployment steps, and approvals
```

#### Vaihe vaiheelta: Azure DevOps -putket

Suositko Azure DevOpsia GitHub Actionsin sijaan? azd tukee sitä suoraan `azdo` tarjoajalla. Työnkulku on lähes sama — azd luo putkitiedoston, muodostaa palveluyhteyden ja määrittää todennuksen.

**1. Varmista, että sinulla on Azure DevOps -projekti**

Tarvitset organisaation ja projektin osoitteessa `https://dev.azure.com/<your-org>`. Luo henkilökohtainen käyttöoikeustunnus (PAT) käyttöoikeuksilla **Build (Read & execute)**, **Code (Read & write)**, sekä **Service Connections (Read, query & manage)** — azd pyytää sitä sinulta.

**2. Määritä putki**

```bash
azd pipeline config --provider azdo
```

azd tekee seuraavaa:
- Pyytää Azure DevOps -organisaatiota ja projektia
- Luo (tai käyttää uudelleen) Azureen johtavaa **palveluyhteyttä** palvelun päänimen avulla
- Määrittää **työkuorman identiteetin federaation (OIDC:n)** avulla, jolloin asiakassalaisuutta ei tallenneta
- Määrittää putken kuvauksen (yleensä `.azdo/pipelines/azure-dev.yml`) projektin putkimallista

**3. Tarkista luotu putki**

Käytä projektin luomaa putkea, mukaan lukien sen **Azure-palveluyhteys- ja AZD-todennusvaiheet**. Virallisessa [Azure Pipelinesin asennusoppaassa](https://learn.microsoft.com/azure/developer/azure-developer-cli/pipeline-azure-pipelines) näytetään seuraava asennuskatkelma; kyseessä on vain **asennus**, , ei suoritettavissa oleva todennettu käyttöönottotyönkulku:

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

Asenna AZD Azure DevOps -laajennus, jos tehtävä ei ole organisaatiossasi käytettävissä. Varmista Foundry-töissä, että käytössä on AZD 1.37.0 tai uudempi, ja asenna suorittimeen `microsoft.foundry` sekä lisäksi `azure.ai.evaluations` silloin, kun arviointeja tarvitaan. Älä kopioi pelkkiä `azd provision`/`azd deploy` komentotulkin vaiheita ilman todennusta: määritetty palveluyhteys ei kirjaa kaikkia prosesseja automaattisesti AZD:hen. Noudata luodun mallin OIDC-kirjautumis- ja valtuutetun tehtäväkontekstin asetuksia ja anna valittu ympäristö,/tilaus ja/sijainti.

**4. Muuttujien alkuperä**

azd tallentaa ympäristöarvot (`AZURE_ENV_NAME`, `AZURE_LOCATION`, `AZURE_SUBSCRIPTION_ID`) muuttujaryhmään **Azure DevOpsissa, jotta putki voi lukea ne. Voit tarkastella ja muokata niitä kohdassa** Pipelines → Library **Sama OIDC-etu kuin GitHubissa**.

> **—:** toimittaja määrittää oletuksena myös työkuorman identiteetin federaation, joten palveluyhteyteen ei tallenneta asiakassalaisuutta: Azure DevOps vaihtaa tunnisteen lyhytikäiseen tunnisteeseen suorituksen aikana. Välitä `azdo` vain, jos organisaatiosi ei vielä voi käyttää OIDC:tä. `--auth-type client-credentials` 5. Suorita putki

**Avaa Azure DevOpsissa**

```bash
git commit -am "Add Azure DevOps pipeline" --allow-empty
git push
```

Pipelines **ja seuraa** suoritusta `azd provision` sekä `azd deploy` sen käynnistymistä.

### Komponenttien lisääminen komennolla `azd add`

Lisää Azure-palveluita olemassa olevaan projektiin vaiheittain:

```bash
# Add a new service component interactively
azd add
```

Tämä on erityisen hyödyllistä tuotantokäyttöön tarkoitettujen tekoälysovellusten laajentamisessa — esimerkiksi vektorihakupalvelun, uuden agenttipäätepisteen tai valvontakomponentin lisäämisessä olemassa olevaan käyttöönottoon.

## Lisäresurssit

- **Azure Well-Architected Framework**: [Tekoälykuormien ohjeet](https://learn.microsoft.com/azure/well-architected/ai/)
- **Microsoft Foundry -dokumentaatio**: [Virallinen dokumentaatio](https://learn.microsoft.com/azure/ai-studio/)
- **Yhteisön mallipohjat**: [Azure-esimerkit](https://github.com/Azure-Samples)
- **Discord-yhteisö**: [#Azure-kanava](https://discord.gg/microsoft-azure)
- **Agenttitaidot Azurelle**: [microsoft/github-copilot-for-azure skills.sh-palvelussa](https://skills.sh/microsoft/github-copilot-for-azure) – Uudelleenkäytettäviä agenttitaitoja Azure-tekoälyyn, Foundryyn, käyttöönottoon, kustannusten optimointiin ja diagnostiikkaan. Asenna editoriisi:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

**Luvun navigointi:**
- **📚 Kurssin etusivu**: [AZD aloittelijoille](../../README.md)
- **📖 Nykyinen luku**: Luku 8 – Tuotanto- ja yrityskäytännöt
- **⬅️ Edellinen luku**: [Luku 7: Vianmääritys](../chapter-07-troubleshooting/debugging.md)
- **⬅Aiheeseen liittyy myös**: [AI Workshop Lab](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 Kurssi suoritettu**: [AZD aloittelijoille](../../README.md)

**Muista**: Tuotantokäyttöön tarkoitettujen tekoälytyökuormien käyttöönotto vaatii huolellista suunnittelua, valvontaa ja jatkuvaa optimointia. Aloita näistä malleista ja mukauta niitä omiin tarpeisiisi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->