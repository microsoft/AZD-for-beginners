# Gamybinės DI apkrovos geriausia praktika naudojant AZD

**Skyriaus navigacija:**
- **📚 Kurso pradžia**: [AZD pradedantiesiems](../../README.md)
- **📖 Dabartinis skyrius**: 8 skyrius – Gamybinė aplinka ir įmonių šablonai
- **⬅️ Ankstesnis skyrius**: [7 skyrius: Trikčių šalinimas](../chapter-07-troubleshooting/debugging.md)
- **⬅️ Taip pat susiję**: [DI praktinis seminaras](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 Kursas baigtas**: [AZD pradedantiesiems](../../README.md)

## Apžvalga

Šiame vadove paaiškinami gamybinės aplinkos DI projektavimo šablonai, naudojant „Azure Developer CLI“ (AZD). Tai projektavimo nuoroda, o ne diegiama programa ar gamybinės aplinkos sertifikatas.

**Pavyzdžių ribos:** Jei aiškiai nenurodyta kitaip, „Bicep“ fragmentuose daroma prielaida, kad parametrai ir nurodyti ištekliai pateikti juos apimančiame šablone. Juose nepateikiami pagrindinio kompiuterio atvaizdai / planai, tapatybės, vaidmenų priskyrimai, DNS, išvestys ir kita būtina integracija. YAML paslaugų keliai bei kabliai / bandymo scenarijai yra pavyzdiniai failai, kuriuos reikia sukurti **savo programoje**; šis kursas jų nepateikia. Kaip pagrindą naudokite veikiantį AZD pavyzdį, sukompiliuokite visą infrastruktūrą ir prieš naudodami gamybinėje aplinkoje išbandykite izoliuotoje aplinkoje.

## Sprendžiami pagrindiniai iššūkiai

Dažniausi gamybinės aplinkos klausimai apima kelių paslaugų diegimą, tapatybės ir slaptųjų duomenų valdymą, mastelio keitimą, išlaidų kontrolę ir stebėjimą. Čia neteigiama, kaip dažnai šie klausimai pasitaiko.

## Gamybinės aplinkos DI architektūros šablonai

### 1 šablonas: mikropaslaugų DI architektūra

**Kada naudoti**: sudėtingoms DI programoms, turinčioms kelias funkcijas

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

**AZD įgyvendinimas**:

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

### 2 šablonas: įvykiais grindžiamas DI apdorojimas

**Kada naudoti**: paketiniam apdorojimui, dokumentų analizei, asinchroninėms darbo eigoms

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

Taip sukuriami vardų srities fragmentai, bet ne telkiniai, eilės, prenumeratos ar „Function“ aktyvikliai. Veikiančiai „Function“ taip pat reikia prieglobos plano, vykdymo aplinkos / saugyklos konfigūracijos, prijungtos tapatybės, RBAC ir prieigos prie tinklo. Nuorodai į „Key Vault“ reikia leidimo nuskaityti slaptąjį duomenį; galinio punkto URL nėra kredencialas.

## DI agento būsenos stebėjimas

Sutrikus įprastai žiniatinklio programai, simptomai gerai pažįstami: puslapis neįkeliamas, API pateikia klaidą arba diegimas nepavyksta. DI pagrįstos programos gali sugesti visais tais pačiais būdais, tačiau jos gali ir subtiliau veikti netinkamai, nepateikdamos akivaizdžių klaidos pranešimų.

Šis skyrius padės susidaryti DI apkrovų stebėjimo vaizdą, kad žinotumėte, kur ieškoti, kai kas nors veikia ne taip, kaip tikėtasi.

### Kuo skiriasi agento ir įprastos programos būsenos stebėjimas

Įprastose programose taip pat gali pasitaikyti subtilių teisingumo klaidų. DI agentas prie įprastų pasiekiamumo ir teisingumo klausimų prideda nedeterministinę atsakymų kokybę. Apie agento būseną galvokite dviem lygmenimis:

| Lygmuo | Ką stebėti | Kur ieškoti |
|-------|--------------|---------------|
| **Infrastruktūros būsena** | Ar paslauga veikia? Ar ištekliai parengti? Ar pasiekiami galiniai punktai? | `azd monitor`, „Azure Portal“ išteklių būsena, konteinerių / programų žurnalai |
| **Veikimo būsena** | Ar agentas atsako tiksliai? Ar atsakymai pateikiami laiku? Ar modelis iškviečiamas tinkamai? | „Application Insights“ pėdsakai, modelio iškvietimo delsos metrikos, atsakymų kokybės žurnalai |

Infrastruktūros būsena pažįstama – ji tokia pati kaip ir bet kurioje azd programoje. Veikimo būsena yra naujas lygmuo, kurį įveda DI apkrovos.

### Kur ieškoti, kai DI programos veikia ne taip, kaip tikėtasi

Jei DI programa nepateikia tokių rezultatų, kokių tikitės, vadovaukitės šiuo konceptualiu kontroliniu sąrašu:

1. **Pradėkite nuo pagrindų.** Ar programa veikia? Ar ji gali pasiekti savo priklausomybes? Patikrinkite `azd monitor` ir išteklių būseną taip pat, kaip tikrintumėte bet kurią kitą programą.
2. **Patikrinkite ryšį su modeliu.** Ar programa sėkmingai iškviečia DI modelį? Nesėkmingi arba laiku neįvykę modelio iškvietimai yra dažniausia DI programų problemų priežastis; jie bus matomi programos žurnaluose.
3. **Saugiai patikrinkite įvestį ir pagrindžiančią informaciją.** Neteisingus atsakymus gali lemti informacijos gavimas, instrukcijos, modelio apribojimai arba įrankių vykdymas. Naudokite prieigos teisėmis apsaugotus, nuasmenintus diagnostikos duomenis; gamybinėje aplinkoje neįjunkite nekontroliuojamo raginimų / atsakymų registravimo.
4. **Peržiūrėkite atsakymų delsą.** DI modelių iškvietimai trunka ilgiau nei įprasti API iškvietimai. Jei programa veikia lėtai, patikrinkite, ar nepailgėjo modelio atsakymo laikas – tai gali rodyti užklausų ribojimą, pajėgumo apribojimus arba regiono perkrovą.
5. **Stebėkite išlaidų signalus.** Netikėtai išaugęs žetonų naudojimas arba API iškvietimų skaičius gali reikšti ciklą, netinkamai sukonfigūruotą raginimą arba per daug pakartotinių bandymų.

Nereikia iš karto įvaldyti stebimumo įrankių. Svarbiausia suprasti, kad DI programos turi papildomą veikimo lygmenį, kurį reikia stebėti, o azd integruota stebėsena (`azd monitor`) yra pradinis taškas tiriant abu lygmenis.

---

## Geriausia saugumo praktika

### 1. Nulinio pasitikėjimo saugumo modelis

**Įgyvendinimo strategija**:
- Paslaugos negali tarpusavyje bendrauti be autentifikavimo
- Visi API iškvietimai naudoja valdomas tapatybes
- Tinklo izoliavimas naudojant privačius galinius punktus
- Mažiausių teisių prieigos valdymas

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

### 2. Saugus slaptųjų duomenų valdymas

**„Key Vault“ integravimo šablonas**:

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

Priskirkite vykdymo aplinkos tapatybei `Key Vault Secrets User` atitinkamoje srityje ir prijunkite ją prie pagrindinio kompiuterio; vien `enableRbacAuthorization` prieigos nesuteikia. Pirmenybę teikite „OpenAI“ autentifikavimui naudojant valdomą tapatybę su `disableLocalAuth: true`. Pasirinktinis rakto slaptasis duomuo prasmingas tik paskyrai, kurioje sąmoningai įgalinti raktai; be to, slaptuosius duomenis įrašantis parengimo subjektas taip pat turi turėti tam leidimą.

### 3. Tinklo saugumas

**Privataus galinio punkto konfigūracija**:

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

Privatiems galiniams punktams taip pat reikia privačių DNS zonų grupių / VNet saitų ir programos VNet integravimo. Jie automatiškai neužblokuoja viešosios prieigos: aiškiai išjunkite DI paskyros prieigą per viešąjį tinklą, prieš tai patikrinę privačiojo ryšio ir diegimo prieigą.

## Našumas ir mastelio keitimas

### 1. Automatinio mastelio keitimo strategijos

**„Container Apps“ automatinis mastelio keitimas**:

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

### 2. Spartinančiosios talpyklos strategijos

**„Redis“ talpykla DI atsakymams**:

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

„Azure Cache for Redis“ „Basic“ / „Standard“ / „Premium“ yra [numatoma nutraukti](https://learn.microsoft.com/azure/azure-cache-for-redis/retirement-faq). Naujų sprendimų atveju naudokite „Azure Managed Redis“ ir jo dokumentuotą SKU, tapatybės bei TLS konfigūraciją, o ne kopijuokite šį pasenusį išteklių į naują gamybinę sistemą. Ryšio eilutės eilutė yra neveikiantis rezervuotosios vietos tekstas, o ne kredencialas. Talpyklos raktus skaidykite pagal autorizaciją, modelį / instrukcijas ir informacijos gavimo versiją, nustatydami galiojimo laiką; tik užklausa pagrįsta bendra talpykla gali atskleisti kito naudotojo duomenis.

### 3. Apkrovos balansavimas ir srauto valdymas

**„Application Gateway“ su WAF**:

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

Tai tik dalinis šliuzo išteklius: realiam diegimui taip pat reikia šliuzo potinklio / IP konfigūracijos, sąsajos IP adresų ir prievadų, TLS klausytojų / sertifikatų, vidinės sąsajos HTTP parametrų / zondų, maršrutizavimo taisyklių ir prioritetų bei peržiūrėtos WAF strategijos. TLS pagrindinio kompiuterio vardas / SNI ir autentifikavimas turi atitikti „Container App“ vidinę sąsają.

## 💰 Išlaidų optimizavimas

### 1. Tinkamo dydžio išteklių parinkimas

**Aplinkai pritaikytos konfigūracijos**:

Šie pavadinimai yra **pavyzdinės pasirinktinio šablono įvestys**, o ne automatiniai AZD parametrai. Pirmiausia susiekite kiekvieną jų su `infra/main.parameters.json` / „Bicep“ ir pagrindinio kompiuterio konfigūracija. Pavyzdžiui, RAG pavyzdyje naudojami `AZURE_SEARCH_SERVICE_SKU` ir `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY`, o ne toliau pateikti bendrieji pavadinimai. Faktiniame išteklyje nurodykite „Container Apps“ atminties dydį su palaikomu vienetu, pavyzdžiui, `1Gi`. Infrastruktūros pakeitimus pritaikykite naudodami `azd up` arba `azd provision`; vien `azd deploy` „Bicep“ pakeitimų nepritaiko.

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

### 2. Išlaidų stebėjimas ir biudžetai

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

Pakeiskite pavyzdinius gavėjus ir patikrinkite aprėptį / teises. Biudžeto įspėjimai grindžiami vėluojančiais atsiskaitymo duomenimis ir neriboja išlaidų.

### 3. Žetonų naudojimo optimizavimas

**„OpenAI“ išlaidų valdymas**:

Tai tik simboliais grindžiama euristika naudotojo sąsajos peržiūrai, **o ne modelio žetonų limito tikrintuvas**. Gamybinis kodas turi naudoti įdiegtam modeliui tinkamą žetonų skaitiklį ir atsižvelgti į sistemos instrukcijas, įrankių schemas, istoriją bei išvesties biudžetą. Per didelės naudotojo žinutės atmetamos, o ne tyliai sutrumpinamos.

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

## Stebėsena ir stebimumas

### 1. Išsami „Application Insights“ konfigūracija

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

### 2. DI skirtas stebėjimas

**Pasirinktinės DI metrikų ataskaitų sritys**:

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

Šis JSON yra programoje apibrėžtas eskizas, o ne į „Azure“ portalą importuojamos ataskaitų srities schema. Žetonų / išlaidų užklausoms reikia, kad programa generuotų būtent šias pasirinktines metrikas; AZD jų nesukuria. Priklausomybių filtrus pritaikykite prie faktinių modelio galinio punkto / apimties pavadinimų.

### 3. Sveikatos patikros ir veikimo laiko stebėjimas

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

## Atkūrimas po nelaimių ir didelis pasiekiamumas

Ankstesniame bandyme daroma prielaida, kad jau yra „App Service“ `webApp` ir „Application Insights“ ištekliai. Už standartinius pasiekiamumo bandymus imamas mokestis, jiems reikia pasiekiamo galinio punkto; tik privačią prieigą turinčioms programoms reikia tinkamo privataus stebėjimo sprendimo. URL pasiekiamumo bandymai nebenaudojami; naudokite [standartinius pasiekiamumo bandymus](https://learn.microsoft.com/azure/azure-monitor/app/availability).

### 1. Kelių regionų diegimas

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

Aplinkos kintamieji nenustato išteklių vietų. Infrastruktūros kaip kodo aprašas turi parengti atskirus regioninius pagrindinius kompiuterius ir susieti kiekvieną paslaugą naudodamas žymas `resourceName` arba `azd-service-name`. „Traffic Manager“ pavyzdys yra **atskira „App Service“ topologija** (`primaryAppService` / `secondaryAppService`), o ne „Container Apps“ deklaracijų srauto maršrutizavimas. „Container Apps“ reikia tinkamai sukonfigūruoto išorinio galinio punkto / prieigos valdiklio, TLS / pasirinktinio domeno maršrutizavimo ir būklės zondų.

### 2. Duomenų atsarginis kopijavimas ir atkūrimas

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

Vien saugykla nieko nekuria atsarginėmis kopijomis. Sukonfigūruokite **konkrečiam apkrovos tipui skirtą palaikomą strategiją ir atsarginio kopijavimo egzempliorių**, šaltinio teises, saugojimo laikotarpį ir atkūrimo bandymus pagal [„Azure Backup“ palaikymo matricas](https://learn.microsoft.com/azure/backup/backup-support-matrix). „Azure“ priglobtiems „OpenAI“ modelių diegimams nėra bendrosios „Azure Backup“ strategijos. Infrastruktūros ir modelių diegimo aprašus laikykite šaltinio kodo saugykloje; įkeltus dokumentus, programos duomenis ir tikslinimo artefaktus apsaugokite naudodami kiekvienos pagrindinės paslaugos palaikomas atsarginio kopijavimo / eksportavimo funkcijas. Aiškiai apibrėžkite ir išbandykite RPO / RTO.

## „DevOps“ ir CI/CD integravimas

### 1. „GitHub Actions“ darbo eiga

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

Tai yra **tik bandymams skirta darbo eigos dalis**; daroma prielaida, kad sukūrėte `requirements.txt`, `tests/` ir abu saugos scenarijus. Pridėkite autentifikuotas OIDC parengimo / diegimo užduotis iš [CI/CD konvejerio konfigūravimo](#cicd-pipeline-configuration), naudodami `needs: test`, patikimą „push“ / rankinį paleidiklį ir apsaugotas „GitHub“ aplinkas. Nediekite nepatikimo traukimo užklausos kodo naudodami debesijos kredencialus. Naujame vykdymo įrenginyje nėra pasirinktos vietinės AZD aplinkos; pateikite aplinkos / prenumeratos / vietos įvestis ir naudokite `azd auth login`, o ne vien `azure/login`.

### 2. Infrastruktūros tikrinimas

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

Tikėtinas rezultatas: nulinis išėjimo kodas ir užbaigimo pranešimas pateikiami tik tada, kai yra visi tikėtini tipai ir nurodytas modelio diegimas yra parengtas. Tikrinama išteklių apskaita / parengimo būsena, **o ne** išteklių būklė, tiksli topologija, RBAC, tinklo pasiekiamumas ar modelio veikimas. Pritaikykite tikėtinus tipus savo architektūrai, tada atskirai atlikite autentifikuotą programos parengties bandymą.

## Parengties gamybinei aplinkai kontrolinis sąrašas

### Saugumas ✅
- [ ] Visos paslaugos naudoja valdomas tapatybes
- [ ] Slaptieji duomenys saugomi „Key Vault“
- [ ] Sukonfigūruoti privatūs galiniai punktai
- [ ] Įdiegtos tinklo saugos grupės
- [ ] RBAC taikant mažiausių teisių principą
- [ ] Viešuosiuose galiniuose punktuose įjungta WAF

### Našumas ✅
- [ ] Sukonfigūruotas automatinis mastelio keitimas
- [ ] Įdiegta spartinančioji talpykla
- [ ] Nustatytas apkrovos balansavimas
- [ ] Statiniam turiniui naudojamas CDN
- [ ] Sukurtas duomenų bazės ryšių telkinys
- [ ] Optimizuotas žetonų naudojimas

### Stebėsena ✅
- [ ] Sukonfigūruota „Application Insights“
- [ ] Apibrėžtos pasirinktinės metrikos
- [ ] Nustatytos perspėjimo taisyklės
- [ ] Sukurta ataskaitų sritis
- [ ] Įdiegtos sveikatos patikros
- [ ] Nustatytos žurnalų saugojimo strategijos

### Patikimumas ✅
- [ ] Diegimas keliuose regionuose
- [ ] Atsarginio kopijavimo ir atkūrimo planas
- [ ] Įdiegtos grandinės pertraukimo priemonės
- [ ] Sukonfigūruotos pakartotinių bandymų strategijos
- [ ] Užtikrintas sklandus funkcionalumo sumažėjimas
- [ ] Sveikatos patikros galiniai punktai

### Išlaidų valdymas ✅
- [ ] Sukonfigūruoti biudžeto įspėjimai
- [ ] Parinktas tinkamas išteklių dydis
- [ ] Pritaikytos nuolaidos kūrimo / bandymo aplinkoms
- [ ] Įsigytos rezervuotosios instancijos
- [ ] Sukurta išlaidų stebėjimo ataskaitų sritis
- [ ] Reguliariai peržiūrimos išlaidos

### Atitiktis ✅
- [ ] Laikomasi duomenų buvimo vietos reikalavimų
- [ ] Įjungtas audito registravimas
- [ ] Taikomos atitikties strategijos
- [ ] Įgyvendintos saugumo bazinės nuostatos
- [ ] Reguliariai atliekami saugumo vertinimai
- [ ] Reagavimo į incidentus planas

## Našumo palyginamieji rodikliai

### Pavyzdiniai gamybinės aplinkos tikslai

Tai pavyzdiniai SLO, kuriuos reikia suderinti ir patikrinti apkrovos bandymais, o ne išmatuoti palyginamieji rodikliai ar garantijos. Atsakymo delsa priklauso nuo modelio / išvesties ilgio; mėnesinės išlaidos už žetonus priklauso nuo srauto ir kainų, ne vien nuo žetonų skaičiaus.

| Metrika | Tikslas | Stebėjimas |
|--------|--------|------------|
| **Atsakymo laikas** | < 2 sekundės | „Application Insights“ |
| **Pasiekiamumas** | 99.9% | Veikimo laiko stebėjimas |
| **Klaidų dažnis** | < 0.1% | Programos žurnalai |
| **Išlaidos modeliui** | < 500 USD per mėnesį (pavyzdinis biudžetas) | Išlaidų valdymas |
| **Vienalaikiai naudotojai** | 1000+ | Apkrovos bandymai |
| **Atkūrimo trukmė** | < 1 valanda | Atkūrimo po nelaimių bandymai |

### Apkrovos testavimas

Toliau pateiktas apkrovos testavimo scenarijaus sąsajos pavyzdys, **kurį turite įgyvendinti**; ši saugykla nepateikia `scripts/load_test.py`. Prieš paleisdami pasirinktame apkrovos testavimo įrankyje apibrėžkite užklausų duomenis, autentifikavimą, reprezentatyvias apkrovas, percentilinę delsą/klaidų patikras ir išlaidų ribą:

```bash
# Load testing script for AI applications
python scripts/load_test.py \
  --endpoint https://your-ai-app.azurewebsites.net \
  --concurrent-users 100 \
  --duration 300 \
  --ramp-up 60
```

## 🤝 Geriausia bendruomenės praktika

Remiantis Microsoft Foundry Discord bendruomenės atsiliepimais:

### Svarbiausios bendruomenės rekomendacijos:

1. **Pradėkite nuo mažų apimčių, plėskite palaipsniui**: Pradėkite nuo bazinių SKU ir didinkite pajėgumą pagal faktinį naudojimą
2. **Stebėkite viską**: Nuo pirmos dienos nustatykite išsamią stebėseną
3. **Automatizuokite saugą**: Naudokite infrastruktūrą kaip kodą, kad užtikrintumėte nuoseklią saugą
4. **Kruopščiai testuokite**: Įtraukite DI skirtus testus į savo konvejerį
5. **Planuokite išlaidas**: Stebėkite tokenų naudojimą ir iš anksto nustatykite biudžeto įspėjimus

### Dažnos klaidos, kurių reikėtų vengti:

- ❌ Tiesiogiai kode įrašomi API raktai
- ❌ Nenustatoma tinkama stebėsena
- ❌ Nepaisoma išlaidų optimizavimo
- ❌ Netestuojami gedimų scenarijai
- ❌ Diegiama be būklės patikrų

## AZD DI CLI komandos ir plėtiniai

AZD apima vis didėjantį DI skirtų komandų ir plėtinių rinkinį, kuris supaprastina DI darbo eigas gamybinėje aplinkoje. Šie įrankiai sujungia vietinį DI kūrimą ir diegimą gamybinėje aplinkoje.

> **Foundry GA naujinys (2026-11-09):** Paketas `microsoft.foundry` pasiekė **1.0 / bendrąjį prieinamumą** šią dieną: [2026 m. lapkričio 5 d.](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Šiai darbo eigai naudokite **`azd >= 1.37.0`** . Ankstesnė `azd 1.37.2`, agents beta.23 ir evaluations beta.2 apžvalga toliau palikta kaip migravimo istorija, o ne dabartinė paketo versija. Tai dokumentacijos/šaltinių apžvalga, o ne veikiančio diegimo patvirtinimas ar teiginys, kad kiekvienas pasirinktinis plėtinys, API ar peržiūros funkcija yra visuotinai prieinami.

### AZD plėtiniai DI

AZD naudoja plėtinių sistemą DI skirtoms galimybėms pridėti. Plėtinius diekite ir valdykite taip:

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

**Galimi DI plėtiniai:**

| Plėtinys | Paskirtis | Būsena |
|-----------|---------|--------|
| `microsoft.foundry` | Metapaketas, įdiegiantis septynis toliau nurodytus pagrindinius plėtinius; neturi atskiros komandų grupės | GA paketas 1.0 |
| `azure.ai.agents` | `azd ai agent`: agentų sąranka, vietinis vykdymas ir operacijos | Įtrauktas; versija tvarkoma atskirai |
| `azure.ai.connections` | `azd ai connection`: projekto ryšiai | Įtrauktas; versija tvarkoma atskirai |
| `azure.ai.inspector` | `azd ai inspector`: vietinė Agent Inspector naudotojo sąsaja | Įtrauktas; versija tvarkoma atskirai |
| `azure.ai.projects` | `azd ai project`: projekto ištekliai ir modelių diegimai | Įtrauktas; versija tvarkoma atskirai |
| `azure.ai.routines` | `azd ai routine`: tvarkaraščiai ir paleidikliai | Įtrauktas; versija tvarkoma atskirai |
| `azure.ai.skills` | `azd ai skill`: pakartotinai naudojamos elgsenos gairės | Įtrauktas; versija tvarkoma atskirai |
| `azure.ai.toolboxes` | `azd ai toolbox`: versijuojami įrankių rinkiniai | Įtrauktas; versija tvarkoma atskirai |
| `azure.ai.evaluations` | Vertinimo duomenų rinkiniai, vertintuvai, vertinimo grupės ir vykdymai | Atskirai diegiama/laida |
| `azure.ai.dataset` | Duomenų rinkinių registravimas ir versijavimas | Atskirai diegiama/laida |
| `azure.ai.finetune` | Foundry modelių papildomas derinimas | Atskirai diegiama/laida |
| `azure.ai.models` | Pasirinktiniai Foundry modeliai | Atskirai diegiama/laida |

Plėtinį `azure.ai.agents` vis dar galima įdiegti atskirai kartu su jo priklausomybėmis; GA darbo eigai šiame kurse pagal numatytuosius nustatymus naudojamas paketas. Paketo GA būsena negarantuoja visų jo komponentų pasirinktinių funkcijų išleidimo būsenos. Žr. [plėtinių paketavimą ir tikrinimą](https://learn.microsoft.com/azure/foundry/agents/how-to/install-cli-foundry-extensions) ir prieš naudodami komandas peržiūrėkite įdiegtų komandų žinyną.

> Pirmiausia atnaujinkite pagrindinę CLI naudodami `azd update` arba tinkamą [diegimo/naujinimo būdą](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd), tada paleiskite `azd ext upgrade microsoft.foundry`. Prireikus atskirai įdiegtą evaluations atnaujinkite naudodami `azd ext upgrade azure.ai.evaluations`. Pagrindinės `azd upgrade` komandos nėra. Gamybinės aplinkos automatizavimo procesuose registruokite ir peržiūrėkite atskirai versijuojamus plėtinius; naujinimas automatiškai nemigruoja senosios konfigūracijos.

### Naujausi laidų pakeitimai ir pataisymai

| Laida | Kas keičiasi šiame kurse |
|---------|------------------------------|
| `microsoft.foundry` 1.0 GA (2026-11-05) | Pagal numatytuosius nustatymus naudokite septynių plėtinių paketą, agentų/diegimo nuostatas laikykite `azure.yaml`, testuokite vietoje naudodami Agent Inspector ir įkelkite kodą nuotolinei Foundry komponuotei. Evaluations įdiekite atskirai, o būtinuosius plėtinius iš naujo įdiekite CI vykdyklėse. |
| `azd 1.37.0` | Prideda stabilias diegimo peržiūros API ir ištaiso problemą, kai redaguojant plėtinius buvo perrašomos nesusijusios `azure.yaml` nuostatos. |
| `azd 1.37.1` | Ištaiso Ctrl+C signalo perdavimą tarp plėtinių ir atskiria atšaukimą/skirtojo laiko pabaigą nuo bendrųjų trikčių. |
| `azd 1.37.2` | Pagerina išteklių parengimo patikrą: svarbių įspėjimų numatytasis atsakymas yra **Ne**, vykdymas be priežiūros nutrūksta negavus patvirtinimo, o atšaukus praleidžiami po išteklių parengimo vykdomi veiksmai. Taip pat ištaisomos neišspręstos aplinkos reikšmės Deployment Stacks draudimų sąrašuose, kai įjungta ši alfa funkcija. |
| Agents `beta.22` | Perkelia vertinimą į `azd ai eval`, optimizavimui naudoja GA v1 API, reikalauja daugiskaitos formos `toolboxes`ir atskirai leidžia pasirinktinai įjungti valdomos vykdymo aplinkos, balso ir ilgai trunkančių operacijų peržiūros funkcijas. Ištaiso aplinkai būdingą modelio pasirinkimą ir įrankių rinkinio autentifikavimą. |
| Agents `beta.23` | Pateikia `init --harness`; ištaiso A2A 0.3 atsakymų išvestį, netinkamus prompt-agent kelius/modulius įvairiuose infrastruktūros sluoksniuose, aktyvinimo skirtojo laiko pabaigos diagnostiką ir išliekančius kūrėjo RBAC įspėjimus. |
| Evaluations `beta.2` | Reikalauja camelCase vertinimo konfigūracijos, prideda statinių/imituojamų pokalbių kūrimą ir aiškiai nurodytus vietinių failų šaltinius bei ištaiso duomenų rinkinio tapatybės/versijų apdorojimą, kokybės kontrolės kriterijų skaičiavimą ir nesėkmingų vykdymų diagnostiką. |

Pasibaigęs agento aktyvinimui skirtas laikas **neįrodo** kad diegimas nepavyko: prieš bandydami dar kartą patikrinkite naudotą versiją ir jos būseną. Kūrėjo RBAC įspėjimai gali išlikti net sėkmingai parengus išteklius; prieš vykdydami veiksmus to kūrėjo vardu suteikite trūkstamą prieigą.

Pirmiau pateiktose beta eilutėse aprašomi ankstesni pataisymai ir migravimo ribos, o ne reikalavimas naujuose projektuose fiksuoti tas versijas.

Šaltiniai: [Foundry GA pranešimas](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/), [AZD laidos](https://github.com/Azure/azure-dev/releases), [agents beta.23 laida](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.23), [agents beta.22 migravimas](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.22)ir [evaluations beta.2 laida](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-evaluations_1.0.0-beta.2).

**Kokie yra į paketą įtraukti `skills` ir `connections` plėtiniai?**

Jie įdiegiami su pagrindiniu paketu, bet atlieka skirtingas funkcijas:

- **`azure.ai.skills`** — **Įgūdis** supakuoja pakartotinai naudojamas agentų elgsenos gaires. Užuot kopijavę, bendrinkite patikrintas instrukcijas tarp agentų. Pats įgūdis neįgyvendina įrankio ir nesuteikia prieigos prie duomenų; įrankiams vykdyti naudokite įrankių rinkinius ir programos kodą.
- **`azure.ai.connections`** — **Ryšys** yra valdomas jūsų Foundry projekto susiejimas su agentams reikalingu išoriniu ištekliumi: duomenų šaltiniu (pavyzdžiui, Azure AI Search), įrankio galiniu punktu ar kita paslauga. Ryšiai centralizuoja informaciją apie tai, *kur* ir *kaip* agentai pasiekia duomenis, todėl kredencialai ir galiniai punktai saugomi vienoje valdomoje vietoje, o ne išbarstyti po kodą.

Norint įdiegti pirmąjį agentą, nebūtina sukonfigūruoti visų į paketą įtrauktų galimybių. Naudokite įgūdžius, kai agentai dalijasi elgsenos gairėmis, o ryšius – kai jie dalijasi išoriniais ištekliais.

### Agentų projektų inicijavimas naudojant `azd ai agent init`

Komanda `azd ai agent init` sukuria pradinę Microsoft Foundry agento projekto struktūrą. Jei reikia vykdomo kodo diegimo pavyzdžio su Python 3.13+ ir dabartine uv versija, vadovaukitės [GA prieglobos agento instrukcija](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). Toliau pateiktos komandos iliustruoja, kaip perimti **savo** dabartinį `azure.yaml` projekto šabloną; šiame kurse nurodytas vietinis šablonas nepateikiamas:

```bash
# Initialize a new agent project from a local project template
azd ai agent init --template ./templates/support-agent/azure.yaml

# Initialize and target a specific Foundry project
azd ai agent init --template ./templates/support-agent/azure.yaml --project-id <foundry-project-id>

# Adopt the template into a different directory
azd ai agent init --template ./templates/support-agent/azure.yaml --src ./agents/my-agent
```

**Pagrindinės vėliavėlės:**

| Vėliavėlė | Aprašymas |
|------|-------------|
| `-t, --template` | Kelias arba palaikomas GitHub URI į `azure.yaml` projekto dokumentą |
| `-p, --project-id` | Esamo Microsoft Foundry projekto ID jūsų azd aplinkoje |
| `-s, --src` | Sugeneruotų agentų šaltinio katalogas arba tikslinis katalogas perimant projektą |
| `--deploy-mode code` | Įkelti šaltinį nuotolinei Foundry komponuotei, o ne kurti vietinį konteinerį |
| `--model-deployment` | Inicijuojant pakartotinai naudoti nurodytą esamą modelio diegimą |
| `--kind` | Inicijuoti `hosted`, `prompt`arba peržiūros `prompt-voice` agentą |
| `--harness` | Pasirinktinė vykdymo aplinka, skirta `--kind prompt`; reikia pasirinktinai įjungti jos peržiūros funkciją |
| `-e, --environment` | Naudotina azd aplinka |

`--manifest`/`-m` yra nebenaudojamas alternatyvus pavadinimas, reiškiantis `--template`/`-t`; pervadinus vėliavėlę senas manifestas netampa dabartiniu projekto dokumentu. `--host containerapp` nėra dabartinė agento inicijavimo vėliavėlė. Įprastai Container Apps programai naudokite `azd init --template` su šablonu, kuriame deklaruota `host: containerapp`.

Esamame projekte, kuriame yra lygiai viena `azure.ai.project` tarnyba, `azd ai agent add support-agent --file ./agents/support-agent.yaml` prideda arba atnaujina tiesioginę agento apibrėžtį neparengdamas išteklių ir nediegdamas. Vykdymo komandos atmeta senąsias numanomas `agent.yaml`/AgentManifest ir įdėtosios tarnybos `config:` apibrėžtis; perkelkite jas į dabartinę `azure.ai.agent` tarnybą. Kai init pateikia `cd` kaip kitą veiksmą, paleiskite jį prieš `azd up`: init nekeičia jūsų apvalkalo katalogo.

**Patarimas gamybinei aplinkai**: Naudokite `--project-id` tiesiogiai prisijungti prie esamo Foundry projekto, kad jūsų agento kodas ir debesijos ištekliai būtų susieti nuo pat pradžių.

#### Pasirinktinės peržiūros funkcijos

Valdoma vykdymo aplinka, balsas ir ilgai trunkantis iškvietimas pagal numatytuosius nustatymus yra atskirai išjungti. Nustatykite tik reikiamos funkcijos jungiklį **apvalkalo/CI proceso aplinkoje**, o ne naudodami `azd env set`:

| Funkcija | Proceso aplinkos kintamasis |
|---------|------------------------------|
| Valdoma vykdymo aplinka (`init --kind prompt --harness ...`) | `AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` |
| Balsas (`init --kind prompt-voice`) | `AZD_ALPHA_ENABLE_AGENTS_VOICE=true` |
| Ilgai trunkantis iškvietimas | `AZD_ALPHA_ENABLE_AGENTS_LONG_RUNNING=true` |

Pavyzdžiui, prieš paleisdami atitinkamą komandą naudokite `export AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` Bash aplinkoje arba `$env:AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS = "true"` PowerShell aplinkoje. Vienas jungiklis neįjungia kitų. Visus peržiūros jungiklius ir apribojimus rasite [išleistos agents versijos README](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/README.md) dokumente.

### Agento gyvavimo ciklo valdymas

Paketo plėtinys `azure.ai.agents` palaiko vietinį testavimą ir įdiegtų agentų operacijas. Norėdami įvertinti kokybę, atskirai įdiekite `azure.ai.evaluations` :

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

**Gyvavimo ciklo apžvalga:**

| Etapas | Komanda | Naudojimas gamybinėje aplinkoje |
|-------|---------|----------------|
| Vietinis testavimas | `azd ai agent run`, tada `azd ai agent invoke --local "Test prompt"` | Prieš diegdami patikrinkite užklausas ir atsakymus; Azure modelių iškvietimai vis tiek apmokestinami |
| Diegimas | `azd deploy` | Kodo režimu įkeltą šaltinį komponuokite nuotoliniu būdu Foundry aplinkoje |
| Testavimas | `azd ai agent invoke` | Prieš išleisdami patikrinkite atsakymus ir išmatuokite delsą |
| Diagnostika | `azd ai agent doctor`, `azd ai agent monitor --follow` | Patikrinkite sąranką/leidimus ir perduokite agento žurnalus srautu |
| Patikra | `azd ai agent endpoint show` | Peržiūrėkite galinio punkto autentifikavimo/konfigūraciją; iš anksto aptikite suderinamumą pažeidžiančius pakeitimus |
| Matavimas | `azd ai eval init`, `generate`, `run start` | Apibrėžkite, įdiekite ir vykdykite pakartojamus vertinimus |
| Tobulinimas | `azd ai agent optimize --eval <evaluation-name> --optimize-model <optimizer-deployment>` | Pakartotinai naudokite suderinamą vertinimą agentui optimizuoti |
| Atkūrimas | `azd ai agent code download` | Gaukite tikslų įdiegtą šaltinį auditui/ankstesnei versijai atkurti |
| Eksploatavimo nutraukimas | `azd ai agent delete --force` | Tvarkingai pašalinkite agentą ir jo versijas |

> Paleiskite `azd ai agent --help` kad peržiūrėtumėte savo įdiegtos versijos komandas. Paketas yra GA, tačiau atskirai valdomas peržiūros funkcijas vis dar reikia pasirinktinai įjungti. Prieš šalindami išteklius atskirkite agento ištrynimą nuo projekto ištrynimo: `azd down` ištrina naujai sukurto projekto išteklių grupę, bet palieka pakartotinai naudojamo projekto išteklius. Vadovaukitės [išteklių šalinimo gairėmis](../chapter-02-ai-development/microsoft-foundry-integration.md#7-clean-up-deliberately).

`endpoint show` palaiko prieglobos, užklausų ir balso agentus, bet galinių punktų naujinimai galimi tik prieglobos agentams; darbo eigos agentai nepalaikomi. Kodo atsisiuntimas ir pirmiau pateiktas prieglobos agento eksploatavimo nutraukimo pavyzdys nėra visų rūšių agentams bendros operacijos.

#### Vertinimo migravimas ir kokybės patikros

Nuo agents **1.0.0-beta.22 (2026-10-23)**, senosios `azd ai agent eval` komandos vietoje ankstesnės vertinimo darbo eigos pateikia migravimo gaires. Nekopijuokite senų `eval generate --dataset ...` pavyzdžių: vertinimas dabar yra po **`azd ai eval`**.

Inicijuotame agento projekte autentifikuokitės naudodami `azd auth login`, patvirtinkite pasirinktą aplinką/Foundry projektą ir įdiekite `azure.ai.evaluations`. Modeliu pagrįstam vertinimui reikia teisėjo modelio diegimo; generavimui ir pokalbių simuliacijai gali reikėti atskirai pasirinkti modelius ir gali būti taikomi papildomi mokesčiai.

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

GA pranešimo pavyzdyje pasirinkite **Dataset and evaluator** ir **Turn** generavimo metu, o tada inicijuodami pasirinkite šiuos peržiūrėtus išteklius ir teisėjo modelį. Vadovaukitės pateiktais tolesniais veiksmais, o ne manykite, kad sugeneruoti ištekliai jau užregistruoti. Taip pat galite inicijuoti naudodami esamą peržiūrėtą duomenų rinkinį/rubriką negeneruodami naujų duomenų. Vertinimo konfigūracija paprastai saugoma faile `evals/azure.eval.yaml`, į kurį nurodo `azure.ai.eval` paslauga faile `azure.yaml`. Raktai yra **camelCase** (`evaluationLevel`, `maxSamples`, `initializationParameters`, `dataMapping`); seni snake_case konfigūracijos raktai atmetami. Nurodytoje konfigūracijoje esančių failų kelių pradžios taškas yra tas failas, o ne saugyklos šakninis katalogas.

Pokalbių vertinimams pasirinkite **static** norėdami įvertinti užbaigtus transkriptus neiškviesdami agento, arba **simulation** norėdami generuoti pokalbius pagal scenarijų pradines sąlygas. Simuliacijai reikia agento paskirties vietos, simuliatoriaus modelio ir atskiro teisėjo modelio pasirinkimo. Vykdydami komandas be priežiūros, pateikite įvestis, nurodytas skiltyse `azd ai eval init --help` ir `azd ai eval generate --help`; nemanykite, kad generavimo modelis kartu yra ir teisėjo arba simuliatoriaus modelis.

CI aplinkoje sukonfigūruokite aiškią kokybės politiką naudodami `azd ai eval run start --help` (`--fail-on`) ir laikykite ne nulinį pagrindinio proceso išėjimo kodą nesėkme. Užbaigtas vykdymas savaime nereiškia, kad kokybės patikra sėkminga. Peržiūrėkite nesėkmingas/klaidų turinčias eilutes ir diagnostikos duomenis; trūkstami arba nenuoseklūs rezultatų skaičiai nėra sėkmės įrodymas. Užregistruoti duomenų rinkiniai išlaiko savo paslaugos tapatybę/versiją; `--max-samples` negali pasirinkti dalies užregistruoto duomenų rinkinio. Sąmoningai paskelbkite mažesnį duomenų rinkinį arba naudokite palaikomą vietinio failo šaltinį.

```bash
# Example CI policy: at least 90% of all test cases must pass
azd ai eval run start --eval quality --wait --no-prompt --fail-on "pass-rate=0.9"
```

Sėkmės rodiklio patikra apskaičiuojama sėkmingai išlaikytų testų atvejų skaičių dalijant iš bendro testų atvejų skaičiaus; nesėkmingos, klaidų turinčios, praleistos ir kitaip neišlaikytos eilutės mažina rodiklį. Nederinkite patikros su `--no-wait`, nes ši komanda grąžina rezultatą dar negavus vertinimo.

#### Optimizavimo konfigūracijos perkėlimas

Optimizavimas dabar naudoja GA v1 API. Norėdami pakartotinai naudoti suderinamą **turn lygmens, duomenų rinkiniu pagrįstą** vertinimą naujoje darbo eigoje:

```bash
# Replace placeholders with the evaluation name and optimizer model deployment
azd ai agent optimize --eval-config ./evals/azure.eval.yaml --eval <evaluation-name> --optimize-model <optimizer-deployment>
```

`--eval` pasirenka vertinimą; `--eval-config` pasirenka jo konfigūracijos failą (įskaitant faile apibrėžtas nuostatas). `--config` vietoj to pateikia **savarankišką optimizavimo API užklausą** YAML arba JSON formatu. Nepateikite seno agento `eval.yaml` arba naujojo `azure.eval.yaml` komandai `--config`ir nederinkite `--config` su `--eval`/`--eval-config`. Pokalbių, pėdsakais pagrįsti arba simuliacijos vertinimai nėra lygiaverčiai duomenų rinkiniu pagrįstam optimizavimo trumpiniui; tokiais atvejais naudokite palaikomą optimizavimo užklausos formatą. Prieš pritaikydami arba diegdami kandidatus, juos peržiūrėkite.

Žr. [peržiūrėto leidimo vertinimų nuorodų skiltį](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-evaluations_1.0.0-beta.2/cli/azd/extensions/azure.ai.evaluations/README.md) ir [peržiūrėto leidimo optimizavimo komandos šaltinį](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/internal/cmd/optimize.go) tikslioms parinktims.

#### Tik skaitymo režimu veikianti priglobto agento diegimo peržiūra

Esamoje su Foundry susietoje aplinkoje, kurioje naudojama vieninga `azure.ai.agent` paslauga, prieš diegdami palyginkite palaikomą konfigūraciją: `kind: hosted`, palyginkite palaikomą konfigūraciją prieš diegdami:

```bash
azd deploy <service-name> --preview --no-prompt
```

Ši peržiūra agento nediegia. Tai nėra išsamus infrastruktūros/saugumo skirtumų palyginimas: raginimai/balso/darbo eigos agentai, pasenę konfigūracijos išdėstymai ir kai kurie priglobtos aplinkos parametrai nepatenka į jos aprėptį. Rezultatas `unknown` nereiškia, kad diegimas patvirtintas. Atskiros `azd ai agent deploy` arba agento komandos nėra; naudokite pagrindinę diegimo darbo eigą. `--dry-run` naudokite pagrindinę diegimo darbo eigą.

### Model Context Protocol (MCP) su `azd mcp`

AZD turi integruotą MCP serverio palaikymą (Alpha), kuris leidžia DI agentams ir įrankiams sąveikauti su Azure ištekliais naudojant standartizuotą protokolą:

```bash
# Start the MCP server for your project
azd mcp start

# Review current Copilot consent rules for tool execution
azd copilot consent list
```

MCP serveris pateikia DI pagrįstiems kūrimo įrankiams jūsų azd projekto kontekstą – aplinkas, paslaugas ir Azure išteklius. Tai suteikia galimybę:

- **DI padedamas diegimas**: Leisti programavimo agentams gauti projekto būseną ir pradėti diegimus
- **Išteklių aptikimas**: DI įrankiai gali aptikti, kokius Azure išteklius naudoja jūsų projektas
- **Aplinkų valdymas**: Agentai gali perjungti kūrimo/parengimo/ir gamybines aplinkas

### Infrastruktūros generavimas naudojant `azd infra generate`

Gamybinėms DI apkrovoms galite generuoti ir tinkinti infrastruktūrą kaip kodą, užuot pasikliovę automatiniu parengimu:

```bash
# Generate supported infrastructure for this project type
azd infra generate
```

Palaikymas priklauso nuo projekto/pagrindinio įrankio ir įdiegtų teikėjų; tai nėra universali savavališkų Azure išteklių atvirkštinės inžinerijos komanda ir negarantuoja, kad bus sugeneruoti ir Bicep, ir Terraform failai. Vykdykite `azd infra generate --help` ir patikrinkite sugeneruotą formatą. Jei palaikoma, įrašę IaC į diską galėsite:
- Peržiūrėti ir audituoti infrastruktūrą prieš diegiant
- Pridėti pasirinktines saugos strategijas (tinklo taisykles, privačius galinius taškus)
- Integruoti su esamais IaC peržiūros procesais
- Infrastruktūros pakeitimus versijuoti atskirai nuo programos kodo

### Gamybinės aplinkos gyvavimo ciklo kabliai

AZD kabliai leidžia įterpti pasirinktinę logiką kiekviename diegimo gyvavimo ciklo etape – tai itin svarbu gamybinėms DI darbo eigoms:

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

**Rekomenduojami gamybinių DI apkrovų kabliai:**

| Kablys | Paskirtis |
|------|----------|
| `preprovision` | Patikrinti DI modelių pajėgumo prenumeratos kvotas |
| `postprovision` | Patikrinti privatų ryšį ir reikiamų išteklių rezultatus |
| `predeploy` | Vykdyti DI saugos testus, patikrinti raginimų šablonus |
| `postdeploy` | Atlikti agento atsakymų dūmų testus, patikrinti ryšį su modeliu |

### CI/CD konvejerio konfigūracija

Pirmiausia patikrinkite projektą vietoje ir sėkmingai užbaikite `azd up`. Tada naudokite `azd pipeline config` norėdami susieti jį su GitHub Actions arba Azure Pipelines, naudodami saugų Azure autentifikavimą:

```bash
# Configure CI/CD pipeline (interactive)
azd pipeline config

# Configure with a specific provider
azd pipeline config --provider github
```

Ši komanda:
- Sukuria arba sukonfigūruoja konvejerio tapatybę; peržiūrėkite jos sugeneruotą vaidmens apimtį/ir teises, o ne manykite, kad jos suteikia tik būtiniausias teises
- Sukonfigūruoja federacinius kredencialus (be išsaugotų paslapčių)
- Sugeneruoja arba atnaujina konvejerio aprašo failą
- CI aplinkoje nustato reikalingus aplinkos kintamuosius/CD sistemoje

#### Žingsnis po žingsnio: pirmasis GitHub Actions konvejeris

Pateikiame visą eigą nuo veikiančio azd projekto iki automatinių diegimų su kiekvienu pakeitimu.

**1. Įsitikinkite, kad jūsų projektas yra GitHub platformoje**

```bash
git init
git add .
git commit -m "Initial azd project"
gh repo create my-ai-app --private --source=. --push
```

**2. Vykdykite pipeline config**

```bash
azd pipeline config --provider github
```

azd interaktyviai:
- paklaus, kurią Azure prenumeratą ir aplinką naudoti
- Sukurs Entra **programos registraciją ir paslaugos pagrindinį objektą** konvejeriui
- Sukonfigūruos **federacinius kredencialus (OIDC)**—kad GitHub autentifikuotųsi Azure platformoje trumpalaikiais prieigos žetonais ir **nebūtų saugoma jokių paslapčių**
- Įkels reikalingus **kintamuosius** į jūsų GitHub saugyklą (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`, `AZURE_ENV_NAME`, `AZURE_LOCATION`)

**3. Supraskite sugeneruotą darbo eigą**

Palaikomam šablonui sukonfigūruokite/peržiūrėkite `.github/workflows/azure-dev.yml`. Toliau pateiktame Foundry pavyzdyje išsaugomi iš saugyklos paimami failai, OIDC prisijungimas ir paskirties aplinkos parametrai; vykdyklėje įdiegiamas GA paketas ir vertinimai. Pridėkite savo programos įrankių grandinės ir infrastruktūros teikėjo reikalavimus; jei naudojate Terraform, išsaugokite jo sugeneruotus sąrankos, nuotolinės būsenos ir autentifikavimo veiksmus. Pasirinkite ir užfiksuokite peržiūrėtą AZD versiją, ne senesnę nei 1.37.0; šiame fragmente naudojama pranešime nurodyta minimali versija.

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

Vertinimo veiksmui reikia įtraukti į saugyklą `evals/azure.eval.yaml`, jo paslaugos nuorodą faile `azure.yaml`, peržiūrėtus ne slaptus testavimo išteklius ir konvejerio prieigą prie nurodytų duomenų rinkinių, vertintojų ir modelių diegimų. Prieš įjungdami šį veiksmą, sukonfigūruokite `quality` vertinimą; jei projektas jo nenaudoja, pašalinkite ir šį veiksmą, ir vertinimų diegimą. Vien užbaigtas vykdymas nėra kokybės patikra: šiame pavyzdyje reikalaujama, kad būtų išlaikyta bent 90 % visų atvejų.

Kiekvienam etapui naudokite atskirą AZD aplinką ir atitinkamus patvirtinimus. Lygiagretumo grupė serializuoja tik šią darbo eigą, o ne kitus įrankius ar saugyklas, atnaujinančias tą patį agentą. Suteikite konvejerio tapatybei reikiamas išteklių ir Foundry teises, o reikalingus vykdymo kredencialus saugokite paslapčių saugykloje, o ne įtrauktus į konfigūraciją. Žr. [išsamų Foundry CI/CD vadovą](https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli) konkrečių teikėjų reikalavimams.

**4. Patikrinkite, ar viskas veikia**

```bash
# Push a change to trigger the pipeline
git commit -am "Trigger pipeline" --allow-empty
git push
```

Atidarykite savo GitHub saugyklos skirtuką **Actions** ir stebėkite darbo eigos vykdymą `azd provision` bei `azd deploy` automatinį paleidimą.

> **Kodėl svarbūs federaciniai kredencialai:** senesniuose konvejeriuose kliento paslaptis būdavo saugoma GitHub platformoje. OIDC federaciniai kredencialai visiškai pašalina šią paslaptį – GitHub vykdymo metu paprašo trumpalaikio prieigos žetono, todėl sprendimas yra saugesnis ir nereikia nieko keisti ar saugotis nutekėjimo. Tai yra numatytoji konfigūracija, kurią `azd pipeline config` nustato.

> **Paslaptys ir kintamieji:** neskelbtini identifikatoriai (`AZURE_CLIENT_ID`, ir pan.) įrašomi į saugyklos **kintamuosius**. Jei programai iš tiesų reikia paslapties kūrimo metu, pridėkite ją kaip GitHub **paslaptį** ir nurodykite ją naudodami `${{ secrets.NAME }}`– tačiau vykdymo metu verčiau naudokite Key Vault ir valdomąją tapatybę (žr. [3 skyrių](../chapter-03-configuration/authsecurity.md)).

**Gamybinė darbo eiga naudojant pipeline config:**

```bash
# 1. Set up production environment
azd env new production
azd env set AZURE_OPENAI_CAPACITY 100

# 2. Configure the pipeline
azd pipeline config --provider github

# 3. Review the generated trigger, provisioning/deployment steps, and approvals
```

#### Žingsnis po žingsnio: Azure DevOps Pipelines

Pirmenybę teikiate Azure DevOps, o ne GitHub Actions? azd jį palaiko tiesiogiai, naudodamas `azdo` teikėją. Procesas beveik toks pat – azd sugeneruoja konvejerio failą, sukuria paslaugos ryšį ir sukonfigūruoja autentifikavimą.

**1. Įsitikinkite, kad turite Azure DevOps projektą**

Jums reikia organizacijos ir projekto, esančių `https://dev.azure.com/<your-org>`. Sugeneruokite asmeninį prieigos žetoną (PAT) su šiomis apimtimis: **Build (skaitymas ir vykdymas)**, **Code (skaitymas ir rašymas)**, bei **Service Connections (skaitymas, užklausos ir valdymas)** – azd paprašys jį pateikti.

**2. Sukonfigūruokite konvejerį**

```bash
azd pipeline config --provider azdo
```

azd:
- paprašys nurodyti Azure DevOps organizaciją ir projektą
- sukurs (arba pakartotinai naudos) „Azure“ **paslaugos ryšį** naudodamas paslaugos pagrindinį objektą
- sukonfigūruos **darbo krūvio tapatybės federaciją (OIDC)** kad nebūtų saugoma kliento paslaptis
- sukonfigūruos konvejerio aprašą (paprastai `.azdo/pipelines/azure-dev.yml`) pagal projekto konvejerio šabloną

**3. Peržiūrėkite sugeneruotą konvejerį**

Naudokite projekto sugeneruotą konvejerį, įskaitant **Azure paslaugos ryšį ir AZD autentifikavimo veiksmus**. Oficialiame [Azure Pipelines sąrankos vadove](https://learn.microsoft.com/azure/developer/azure-developer-cli/pipeline-azure-pipelines) pateiktas toliau nurodytas diegimo programos fragmentas; tai yra tik **diegimas**, o ne vykdoma autentifikuoto diegimo darbo eiga:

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

Įdiekite AZD Azure DevOps plėtinį, jei jūsų organizacijoje ši užduotis nepasiekiama. Foundry užduotims patikrinkite, ar naudojama AZD 1.37.0 arba naujesnė versija, ir vykdyklėje įdiekite `microsoft.foundry` , taip pat `azure.ai.evaluations` kai reikia vertinimų. Nekopijuokite atskirų `azd provision`/`azd deploy` apvalkalo veiksmų be autentifikavimo: vien sukonfigūravus paslaugos ryšį, AZD nėra automatiškai prijungiamas prie kiekvieno proceso. Vadovaukitės sugeneruoto šablono OIDC prisijungimo ir autorizuotos užduoties kontekstu, taip pat nurodykite pasirinktą aplinką/prenumeratą/ir vietą.

**4. Iš kur gaunami kintamieji**

azd aplinkos reikšmes saugo (`AZURE_ENV_NAME`, `AZURE_LOCATION`, `AZURE_SUBSCRIPTION_ID`) kaip **kintamųjų grupę** Azure DevOps, kad konvejeris galėtų jas nuskaityti. Jas galite peržiūrėti ir redaguoti skiltyje **Pipelines → Library**.

> **Ta pati OIDC nauda kaip ir naudojant GitHub:** teikėjas pagal numatytuosius nustatymus taip pat sukonfigūruoja darbo krūvio tapatybės federaciją, todėl paslaugos ryšyje nesaugoma kliento paslaptis – vykdymo metu Azure DevOps apsikeičia trumpalaikiu prieigos žetonu. Nurodykite `azdo` tik tuo atveju, jei jūsų organizacija dar negali naudoti OIDC. `--auth-type client-credentials` tik tuo atveju, jei jūsų organizacija dar negali naudoti OIDC.

**5. Paleiskite**

```bash
git commit -am "Add Azure DevOps pipeline" --allow-empty
git push
```

Atidarykite Azure DevOps skiltį **Pipelines** ir stebėkite, kaip veikia `azd provision` bei `azd deploy` vykdoma darbo eiga.

### Komponentų pridėjimas naudojant `azd add`

Palaipsniui pridėkite Azure paslaugų prie esamo projekto:

```bash
# Add a new service component interactively
azd add
```

Tai ypač naudinga plečiant gamybines DI programas, pavyzdžiui, pridedant vektorinės paieškos paslaugą, naują agento galinį tašką arba stebėjimo komponentą prie esamo diegimo.

## Papildomi ištekliai

- **Azure Well-Architected Framework**: [DI apkrovų gairės](https://learn.microsoft.com/azure/well-architected/ai/)
- **Microsoft Foundry dokumentacija**: [Oficiali dokumentacija](https://learn.microsoft.com/azure/ai-studio/)
- **Bendruomenės šablonai**: [Azure pavyzdžiai](https://github.com/Azure-Samples)
- **Discord bendruomenė**: [#Azure kanalas](https://discord.gg/microsoft-azure)
- **Agentų įgūdžiai Azure platformai**: [microsoft/github-copilot-for-azure svetainėje skills.sh](https://skills.sh/microsoft/github-copilot-for-azure) – pakartotinai naudojami agentų įgūdžiai, skirti Azure DI, Foundry, diegimui, sąnaudų optimizavimui ir diagnostikai. Įdiekite savo redaktoriuje:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

**Skyriaus naršymas:**
- **📚 Kurso pradžia**: [AZD pradedantiesiems](../../README.md)
- **📖 Dabartinis skyrius**: 8 skyrius – Gamybinės ir įmonių taikomosios nuostatos
- **⬅️ Ankstesnis skyrius**: [7 skyrius: Trikčių šalinimas](../chapter-07-troubleshooting/debugging.md)
- **⬅️ Taip pat susiję**: [AI dirbtuvės laboratorija](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 Kursas baigtas**: [AZD pradedantiesiems](../../README.md)

**Prisiminkite**: Gamybinėms DI apkrovoms reikia kruopštaus planavimo, stebėjimo ir nuolatinio optimizavimo. Pradėkite nuo šių šablonų ir pritaikykite juos konkretiems savo poreikiams.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->