# Bedste praksis for produktions-AI-arbejdsbelastninger med AZD

**Kapitelnavigation:**
- **📚 Kursusstartside**: [AZD for begyndere](../../README.md)
- **📖 Aktuelt kapitel**: Kapitel 8 – Produktions- og virksomhedsmønstre
- **⬅️ Forrige kapitel**: [Kapitel 7: Fejlfinding](../chapter-07-troubleshooting/debugging.md)
- **⬅️ Også relateret**: [AI Workshop Lab](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 Kurset er gennemført**: [AZD for begyndere](../../README.md)

## Oversigt

Denne vejledning forklarer designmønstre til produktions-AI ved hjælp af Azure Developer CLI (AZD). Den er en designreference, ikke et program, der kan udrulles, eller en produktionscertificering.

**Eksemplernes afgrænsning:** Medmindre det udtrykkeligt beskrives som komplet, forudsætter Bicep-fragmenter parametre og refererede ressourcer fra en overordnet skabelon. De udelader værtsafbildninger/planer, identiteter, rolletildelinger, DNS, output og anden nødvendig integration. YAML-tjenestestier og hook-/testscript er illustrative filer, der skal oprettes i **din egen applikation**; de leveres ikke af dette kursus. Brug et fungerende AZD-eksempel som udgangspunkt, kompilér den komplette infrastruktur, og test den i et isoleret miljø før produktion.

## Vigtige udfordringer, der håndteres

Almindelige produktionshensyn omfatter udrulninger med flere tjenester, identitets- og hemmelighedshåndtering, skalering, omkostningsstyring og overvågning. Her fremsættes ingen påstande om målt udbredelse.

## Arkitekturmønstre til produktions-AI

### Mønster 1: AI-arkitektur med mikrotjenester

**Bruges når**: komplekse AI-applikationer med flere funktioner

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

**AZD-implementering**:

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

### Mønster 2: Hændelsesdrevet AI-behandling

**Bruges når**: batchbehandling, dokumentanalyse, asynkrone arbejdsgange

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

Dette opretter kun navneområdefragmenter, ikke hubs, køer, abonnementer eller Function-udløsere. En kørbar Function kræver også en hostingplan, runtime-/lagerkonfiguration, en tilknyttet identitet, RBAC og netværksadgang. Key Vault-referencen kræver tilladelse til at læse hemmeligheden; en endpoint-URL er ikke i sig selv en legitimationsoplysning.

## Sådan vurderer du AI-agenters tilstand

Når en traditionel webapp går i stykker, er symptomerne velkendte: En side indlæses ikke, et API returnerer en fejl, eller en udrulning mislykkes. AI-drevne applikationer kan have alle de samme problemer – men de kan også opføre sig forkert på mere subtile måder, der ikke giver tydelige fejlmeddelelser.

Dette afsnit hjælper dig med at opbygge en mental model for overvågning af AI-arbejdsbelastninger, så du ved, hvor du skal lede, når noget ikke virker, som det skal.

### Hvordan agenters tilstand adskiller sig fra traditionelle appsa

Traditionelle apps kan også have subtile korrekthedsproblemer. En AI-agent føjer ikke-deterministisk svarkvalitet til de sædvanlige hensyn til tilgængelighed og korrekthed. Tænk på agentens tilstand i to lag:

| Lag | Hvad skal overvåges | Hvor skal du se |
|-------|--------------|---------------|
| **Infrastrukturens tilstand** | Kører tjenesten? Er ressourcerne klargjort? Kan der oprettes forbindelse til endpoints? | `azd monitor`, Azure Portal-ressourcetilstand, container-/applogfiler |
| **Adfærdstilstand** | Svarer agenten præcist? Kommer svarene rettidigt? Kaldes modellen korrekt? | Application Insights-spor, målinger af latenstid for modelkald, logfiler med svarkvalitet |

Infrastrukturens tilstand er velkendt – den er den samme for enhver azd-app. Adfærdstilstanden er det nye lag, som AI-arbejdsbelastninger introducerer.

### Hvor skal du lede, når AI-apps ikke opfører sig som forventet

Hvis din AI-applikation ikke leverer de resultater, du forventer, er her en konceptuel tjekliste:

1. **Begynd med det grundlæggende.** Kører appen? Kan den få adgang til sine afhængigheder? Kontrollér `azd monitor` og ressourcernes tilstand, ligesom du ville gøre for enhver app.
2. **Kontrollér modeltilslutningen.** Kalder din applikation AI-modellen korrekt? Mislykkede modelkald eller modelkald med timeout er den mest almindelige årsag til problemer med AI-apps, og de vises i dine applikationslogfiler.
3. **Undersøg input og grounding på sikker vis.** Forkerte svar kan skyldes hentning, instruktioner, modelbegrænsninger eller værktøjsudførelse. Brug adgangskontrollerede, redigerede diagnosticeringsdata; aktivér ikke ukritisk logning af prompts/og svar i produktion.
4. **Gennemgå svarlatenstiden.** AI-modelkald er langsommere end typiske API-kald. Hvis din app virker langsom, skal du kontrollere, om modellens svartider er steget – det kan tyde på begrænsning af hastigheden, kapacitetsbegrænsninger eller overbelastning på regionsniveau.
5. **Hold øje med omkostningssignaler.** Uventede stigninger i tokenforbrug eller API-kald kan tyde på en løkke, en forkert konfigureret prompt eller for mange gentagne forsøg.

Du behøver ikke at mestre værktøjer til observerbarhed med det samme. Det vigtigste er, at AI-applikationer har et ekstra adfærdslag, der skal overvåges, og azd's indbyggede overvågning (`azd monitor`) giver dig et udgangspunkt for at undersøge begge lag.

---

## Bedste praksis for sikkerhed

### 1. Sikkerhedsmodel med nul tillid

**Implementeringsstrategi**:
- Ingen kommunikation mellem tjenester uden godkendelse
- Alle API-kald bruger administrerede identiteter
- Netværksisolering med private endpoints
- Adgangskontroller med mindst mulige rettigheder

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

### 2. Sikker håndtering af hemmeligheder

**Mønster for Key Vault-integration**:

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

Tildel runtime-identiteten `Key Vault Secrets User` det relevante omfang, og tilknyt den til værten; `enableRbacAuthorization` giver alene ingen adgang. Foretræk OpenAI-godkendelse med administreret identitet sammen med `disableLocalAuth: true`. Den valgfrie nøglehemmelighed giver kun mening for en konto, hvor brug af nøgler bevidst er aktiveret, og klargøringsidentiteten skal også have tilladelse til at skrive hemmeligheder.

### 3. Netværkssikkerhed

**Konfiguration af Private Endpoint**:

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

Private endpoints kræver også private DNS-zonegrupper/VNet-links og VNet-integration for applikationen. De blokerer ikke automatisk offentlig adgang: Deaktiver udtrykkeligt offentlig netværksadgang til AI-kontoen, når du har valideret privat forbindelse og adgang til udrulning.

## Ydeevne og skalering

### 1. Strategier for automatisk skalering

**Automatisk skalering af Container Apps**:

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

### 2. Cachingstrategier

**Redis-cache til AI-svar**:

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

Azure Cache for Redis Basic/Standard/Premium er på vej mod [udfasning](https://learn.microsoft.com/azure/azure-cache-for-redis/retirement-faq). Brug Azure Managed Redis til nye designs og følg den dokumenterede SKU-, identitets- og TLS-konfiguration i stedet for at kopiere denne ældre ressource ind i et nyt produktionssystem. Linjen med forbindelsesstrengen er en ikke-funktionel pladsholder, ikke en legitimationsoplysning. Opdel cache-nøgler efter autorisation, model-/instruktioner og hentningsversion, og brug udløbstider; en fælles cache, der kun bruger forespørgslen som nøgle, kan blotlægge en anden brugers data.

### 3. Belastningsfordeling og trafikstyring

**Application Gateway med WAF**:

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

Dette er en delvis gateway-ressource: En faktisk udrulning kræver også gateway-undernet/IP-konfiguration, frontend-IP'er og porte, TLS-lyttere/certifikater, backend-HTTP-indstillinger/prober, routingsregler og prioriteter samt en gennemgået WAF-politik. TLS-værtsnavn/SNI og godkendelse skal stemme overens med Container App-backenden.

## 💰 Optimering af omkostninger

### 1. Tilpasning af ressourcer til behovet

**Miljøspecifikke konfigurationer**:

Disse navne er **illustrative input til brugerdefinerede skabeloner**, ikke automatiske AZD-indstillinger. Tilknyt først hver enkelt til `infra/main.parameters.json`/Bicep- og værtskonfigurationen. RAG-eksemplet bruger for eksempel `AZURE_SEARCH_SERVICE_SKU` og `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY`, ikke de generiske navne nedenfor. Angiv en understøttet enhed for Container Apps-hukommelsen, f.eks. `1Gi` i den faktiske ressource. Anvend infrastrukturændringer med `azd up` eller `azd provision`; `azd deploy` anvender ikke Bicep-ændringer alene.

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

### 2. Omkostningsovervågning og budgetter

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

Erstat eksempelmottagerne, og kontrollér omfangs-/tilladelserne. Budgetadvarsler bruger forsinkede faktureringsdata og håndhæver ikke et udgiftsloft.

### 3. Optimering af tokenforbrug

**OpenAI-omkostningsstyring**:

Dette er kun en tegnbaseret heuristik til en forhåndsvisning i brugergrænsefladen, **ikke** en validator af modellens tokenbegrænsning. Produktionskode skal bruge en tokenizer, der passer til den installerede model, og tage højde for systeminstruktioner, værktøjsskemaer, historik og outputbudget. Afvis en brugermeddelelse, der er for stor, i stedet for at afkorte den uden varsel.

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

## Overvågning og observerbarhed

### 1. Omfattende Application Insights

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

### 2. AI-specifik overvågning

**Brugerdefinerede dashboards til AI-målinger**:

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

Denne JSON er en skitse defineret af applikationen, ikke et skema til et dashboard, der kan importeres i Azure Portal. Token-/omkostningsforespørgslerne kræver, at din app udsender præcis disse brugerdefinerede målinger; de oprettes ikke af AZD. Tilpas afhængighedsfiltrene til dit faktiske model-endpoint/og span-navne.

### 3. Tilstandskontroller og overvågning af oppetid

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

## Katastrofeberedskab og høj tilgængelighed

Den foregående test forudsætter, at der allerede findes en App Service- `webApp` og Application Insights-ressource. Standardtilgængelighedstests er betalingspligtige og kræver et endpoint, der kan nås; apps, der kun er private, kræver et passende design til privat overvågning. URL-ping-tests er udfaset; brug [standardtilgængelighedstests](https://learn.microsoft.com/azure/azure-monitor/app/availability).

### 1. Udrulning i flere regioner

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

Miljøvariabler vælger ikke ressourceplaceringer. IaC skal klargøre værter i særskilte regioner og knytte hver tjeneste til dem med `resourceName` eller `azd-service-name` tags. Traffic Manager-eksemplet beskriver en **separat App Service-topologi** (`primaryAppService`/`secondaryAppService`), ikke routing til Container Apps-erklæringerne. Container Apps kræver et korrekt konfigureret eksternt endpoint/front door, TLS-/routing for brugerdefinerede domæner og sundhedsprober.

### 2. Sikkerhedskopiering og gendannelse af data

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

Vaulten sikkerhedskopierer ikke noget i sig selv. Konfigurer en **understøttet politik og en backupinstans, der passer til den specifikke arbejdsbelastning**, kildetilladelser, opbevaring og gendannelsestests ved hjælp af [oversigterne over understøttelse af Azure Backup](https://learn.microsoft.com/azure/backup/backup-support-matrix). Der findes ingen generisk Azure Backup-politik for hostede Azure OpenAI-modelinstallationer. Opbevar definitioner af infrastruktur-/og modelinstallationer i versionsstyring; beskyt uploadede dokumenter, applikationsdata og finjusteringsartefakter med hver enkelt underliggende tjenestes understøttede funktioner til sikkerhedskopiering/og eksport. Definér og test RPO-/og RTO-mål eksplicit.

## DevOps og/CD-integration

### 1. GitHub Actions-arbejdsgang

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

Dette er **den del af arbejdsgangen, der kun vedrører test** og forudsætter, at du har oprettet `requirements.txt`, `tests/`samt de to sikkerhedsscripts. Tilføj de godkendte OIDC-klargørings-/og udrulningsjob fra [CI-/CD-pipelinekonfiguration](#cicd-pipeline-configuration), med `needs: test`, en betroet push-/og en manuel udløser samt beskyttede GitHub-miljøer. Udrul ikke kode fra ikke-betroede pull requests med cloud-legitimationsoplysninger. En ny runner har ikke noget valgt lokalt AZD-miljø; angiv input for miljø/abonnement/placering, og brug `azd auth login`, ikke kun `azure/login`.

### 2. Validering af infrastruktur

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

Forventet resultat: afslutningskoden er nul, og fuldførelsesmeddelelsen vises kun, når alle forventede typer findes, og den navngivne modelinstallation er klargjort. Dette kontrollerer ressourceoversigten/klargøringstilstand, **ikke** ressourcernes tilstand, den præcise topologi, RBAC, netværkstilgængelighed eller modellens adfærd. Tilpas de forventede typer til din arkitektur, og udfør derefter en separat, godkendt test af applikationens parathed.

## Tjekliste til produktionsparathed

### Sikkerhed ✅
- [ ] Alle tjenester bruger administrerede identiteter
- [ ] Hemmeligheder opbevares i Key Vault
- [ ] Private endpoints konfigureret
- [ ] Netværkssikkerhedsgrupper implementeret
- [ ] RBAC med mindst mulige rettigheder
- [ ] WAF aktiveret på offentlige endpoints

### Ydeevne ✅
- [ ] Automatisk skalering konfigureret
- [ ] Caching implementeret
- [ ] Belastningsfordeling konfigureret
- [ ] CDN til statisk indhold
- [ ] Forbindelsespooling for databaser
- [ ] Optimering af tokenforbrug

### Overvågning ✅
- [ ] Application Insights konfigureret
- [ ] Brugerdefinerede målinger defineret
- [ ] Advarselsregler konfigureret
- [ ] Dashboard oprettet
- [ ] Tilstandskontroller implementeret
- [ ] Politikker for logopbevaring

### Pålidelighed ✅
- [ ] Udrulning i flere regioner
- [ ] Plan for sikkerhedskopiering og gendannelse
- [ ] Kredsløbsafbrydere implementeret
- [ ] Politikker for gentagne forsøg konfigureret
- [ ] Kontrolleret funktionsforringelse
- [ ] Endpoints til tilstandskontrol

### Omkostningsstyring ✅
- [ ] Budgetadvarsler konfigureret
- [ ] Ressourcer tilpasset behovet
- [ ] Dev-/og testmiljørabatter anvendt
- [ ] Reserverede instanser købt
- [ ] Dashboard til omkostningsovervågning
- [ ] Regelmæssige omkostningsgennemgange

### Overholdelse ✅
- [ ] Krav til datalokalitet opfyldt
- [ ] Revisionslogning aktiveret
- [ ] Overholdelsespolitikker anvendt
- [ ] Sikkerhedsgrundlinjer implementeret
- [ ] Regelmæssige sikkerhedsvurderinger
- [ ] Plan for hændelsesberedskab

## Ydeevnebenchmarks

### Vejledende produktionsmål

Dette er eksempler på SLO'er, der skal forhandles om og belastningstestes, ikke målte benchmarks eller garantier. Svartiden afhænger af modellens/outputlængde; de månedlige tokenomkostninger afhænger af trafikken og priserne, ikke kun af antallet af tokens.

| Måling | Mål | Overvågning |
|--------|--------|------------|
| **Svartid** | < 2 sekunder | Application Insights |
| **Tilgængelighed** | 99.9% | Oppetidsovervågning |
| **Fejlrate** | < 0.1% | Applikationslogfiler |
| **Modelomkostninger** | < $500/måned (eksempelbudget) | Omkostningsstyring |
| **Samtidige brugere** | 1000+ | Belastningstest |
| **Gendannelsestid** | < 1 time | Katastrofegendannelsestests |

### Belastningstest

Følgende er en skitse af et interface til et belastningstestscript **skal du implementere**; dette repository leverer ikke `scripts/load_test.py`. Definér anmodningspayloads, godkendelse, repræsentative arbejdsbelastninger, percentillatens/fejlpåstande og et udgiftsloft i dit valgte belastningstestværktøj, før du kører det:

```bash
# Load testing script for AI applications
python scripts/load_test.py \
  --endpoint https://your-ai-app.azurewebsites.net \
  --concurrent-users 100 \
  --duration 300 \
  --ramp-up 60
```

## 🤝 Bedste praksis i fællesskabet

Baseret på tilbagemeldinger fra Microsoft Foundry Discord-fællesskabet:

### Fællesskabets vigtigste anbefalinger:

1. **Start i det små, og skalér gradvist**: Begynd med grundlæggende SKU'er, og skalér ud fra det faktiske forbrug
2. **Overvåg alt**: Opsæt omfattende overvågning fra dag ét
3. **Automatisér sikkerheden**: Brug infrastruktur som kode for ensartet sikkerhed
4. **Test grundigt**: Inkludér AI-specifik test i din pipeline
5. **Planlæg omkostningerne**: Overvåg tokenforbruget, og opsæt budgetalarmer tidligt

### Almindelige faldgruber, du bør undgå:

- ❌ Hardkodning af API-nøgler i kode
- ❌ Ikke at opsætte ordentlig overvågning
- ❌ At ignorere omkostningsoptimering
- ❌ Ikke at teste fejlscenarier
- ❌ At implementere uden sundhedstjek

## AZD AI CLI-kommandoer og udvidelser

AZD indeholder et voksende sæt AI-specifikke kommandoer og udvidelser, der effektiviserer AI-arbejdsgange i produktion. Disse værktøjer bygger bro mellem lokal udvikling og implementering i produktion af AI-arbejdsbelastninger.

> **Opdatering om Foundry GA (2026-11-09):** Den `microsoft.foundry` pakke nåede **1.0 / generel tilgængelighed** den [5. november 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Brug **`azd >= 1.37.0`** til denne arbejdsgang. Den tidligere `azd 1.37.2`, gennemgangen af agents beta.23 og evaluations beta.2 bevares nedenfor som migreringshistorik, ikke som den aktuelle pakkeversion. Dette er en dokumentations/gennemgang af kilder, ikke en livevalidering af implementeringen eller en påstand om, at alle valgfrie udvidelser, API'er eller preview-funktioner er GA.

### AZD-udvidelser til AI

AZD bruger et udvidelsessystem til at tilføje AI-specifikke funktioner. Installér og administrér udvidelser med:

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

**Tilgængelige AI-udvidelser:**

| Udvidelse | Formål | Status |
|-----------|---------|--------|
| `microsoft.foundry` | Metapakke, der installerer de syv centrale udvidelser nedenfor; har ingen egen kommandogruppe | GA-pakke 1.0 |
| `azure.ai.agents` | `azd ai agent`: agentopsætning, lokal kørsel og drift | Inkluderet; versionsstyres uafhængigt |
| `azure.ai.connections` | `azd ai connection`: projektforbindelser | Inkluderet; versionsstyres uafhængigt |
| `azure.ai.inspector` | `azd ai inspector`: lokal brugergrænseflade til Agent Inspector | Inkluderet; versionsstyres uafhængigt |
| `azure.ai.projects` | `azd ai project`: projektressourcer og modelimplementeringer | Inkluderet; versionsstyres uafhængigt |
| `azure.ai.routines` | `azd ai routine`: tidsplaner og udløsere | Inkluderet; versionsstyres uafhængigt |
| `azure.ai.skills` | `azd ai skill`: genanvendelige adfærdsretningslinjer | Inkluderet; versionsstyres uafhængigt |
| `azure.ai.toolboxes` | `azd ai toolbox`: versionsstyrede værktøjssamlinger | Inkluderet; versionsstyres uafhængigt |
| `azure.ai.evaluations` | Evalueringsdatasæt, evaluatorer, evalueringsgrupper og kørsler | Separat installation/udgivelse |
| `azure.ai.dataset` | Registrering og versionsstyring af datasæt | Separat installation/udgivelse |
| `azure.ai.finetune` | Finjustering af Foundry-modeller | Separat installation/udgivelse |
| `azure.ai.models` | Foundry-brugerdefinerede modeller | Separat installation/udgivelse |

Installation `azure.ai.agents` hver for sig understøttes fortsat og installerer afhængighederne; pakken er kursets standard for GA-arbejdsgangen. Pakke-GA er ikke en generel garanti for udgivelsesstatus for komponenternes valgfrie funktioner. Se [pakning og verifikation af udvidelser](https://learn.microsoft.com/azure/foundry/agents/how-to/install-cli-foundry-extensions) og undersøg hjælp til de installerede kommandoer, før du bruger dem.

> Opgradér først den centrale CLI med `azd update` eller den relevante [installations/opdateringsmetode](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd), og kør derefter `azd ext upgrade microsoft.foundry`. Opdatér separat installerede evalueringer efter behov med `azd ext upgrade azure.ai.evaluations`. Der findes ingen central `azd upgrade` kommando. Registrér og gennemgå uafhængigt versionsstyrede udvidelser i automatisering til produktion; en opgradering migrerer ikke automatisk gammel konfiguration.

### Seneste ændringer og rettelser i udgivelser

| Udgivelse | Hvad ændres for dette kursus |
|---------|------------------------------|
| `microsoft.foundry` 1.0 GA (2026-11-05) | Brug pakken med syv udvidelser som standard, og behold agentens/implementeringsindstillinger i `azure.yaml`, test lokalt med Agent Inspector, og upload kode til et eksternt Foundry-build. Installér evalueringer separat, og installér de nødvendige udvidelser igen på CI-kørselsmiljøer. |
| `azd 1.37.0` | Tilføjer stabile API'er til forhåndsvisning af implementeringer og retter, at redigering af udvidelser omskriver uvedkommende `azure.yaml` indstillinger. |
| `azd 1.37.1` | Retter videreformidling af Ctrl+C på tværs af udvidelser og skelner mellem annullering/og timeout som generiske fejl. |
| `azd 1.37.2` | Forbedrer validering af klargøring: kritiske advarsler er som standard sat til **Nej**, fejler uden bekræftelse ved uovervågede kørsler, og annullering springer hooks efter klargøring over. Retter også uløste miljøværdier i Deployment Stacks' deny-lister, når denne alfafunktion er aktiveret. |
| Agenter `beta.22` | Migrerer evaluering til `azd ai eval`, ændrer optimering til GA v1-API'et, kræver pluralformen `toolboxes`og adskiller opt-in for administreret harness, tale og preview af langvarige kørsler. Retter valg af modelspecifikke miljøer og godkendelse af værktøjskassen. |
| Agenter `beta.23` | Gør `init --harness`tilgængelig; retter A2A 0.3-svaroutput, ugyldige stier til prompt-agenter/moduler på tværs af infrastrukturlag, diagnosticering af aktiveringstimeout og bevarede RBAC-advarsler for udviklere. |
| Evalueringer `beta.2` | Kræver camelCase-evalueringskonfiguration, tilføjer statisk/forfatning af simulerede samtaler og eksplicitte kilder til lokale filer, og retter håndtering af datasætidentitet/og -versioner, antal for kvalitetsporte og diagnosticering af mislykkede kørsler. |

En timeout ved agentaktivering **beviser ikke** at implementeringen er mislykket: Undersøg den version, der blev forsøgt, og dens tilstand, før du prøver igen. RBAC-advarsler for udviklere kan stadig forekomme, selv når klargøringen lykkes; afhjælp den manglende adgang, før du kalder den som den pågældende udvikler.

Betarækkerne ovenfor beskriver tidligere rettelser og migreringsgrænser, ikke et krav om at fastlåse nye projekter til disse versioner.

Kilder: [Bekendtgørelse om Foundry GA](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/), [AZD-udgivelser](https://github.com/Azure/azure-dev/releases), [agents beta.23-udgivelse](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.23), [agents beta.22-migrering](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.22), og [evaluations beta.2-udgivelse](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-evaluations_1.0.0-beta.2).

**Hvad er de medfølgende `skills` og `connections` udvidelser?**

Disse installeres med den centrale pakke, men tjener forskellige formål:

- **`azure.ai.skills`** — En **færdighed** samler genanvendelige adfærdsretningslinjer til agenter. Del gennemgåede instruktioner mellem agenter i stedet for at kopiere dem. En færdighed implementerer ikke i sig selv et værktøj og giver ikke adgang til data; brug værktøjskasser og applikationskode til at udføre værktøjer.
- **`azure.ai.connections`** — En **forbindelse** er et administreret link fra dit Foundry-projekt til en ekstern ressource, som dine agenter har brug for — en datakilde (såsom Azure AI Search), et værktøjsslutpunkt eller en anden tjeneste. Forbindelser samler *hvor* og *hvordan* agenter får adgang til data, så legitimationsoplysninger og slutpunkter findes ét centralt, styret sted i stedet for spredt i koden.

Du behøver ikke at konfigurere alle de medfølgende funktioner for at implementere din første agent. Brug færdigheder, når agenter deler adfærdsretningslinjer, og forbindelser, når de deler eksterne ressourcer.

### Initialisering af agentprojekter med `azd ai agent init`

Kommandoen `azd ai agent init` opretter et skelet til et Microsoft Foundry-agentprojekt. Følg [GA-vejledningen til hostede agenter](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)for et kørbart eksempel på kodebaseret implementering med Python 3.13+ og en aktuel version af uv. Kommandoerne nedenfor viser i stedet, hvordan du tager **din egen** aktuelle `azure.yaml` projektskabelon i brug; den navngivne lokale skabelon leveres ikke af dette kursus:

```bash
# Initialize a new agent project from a local project template
azd ai agent init --template ./templates/support-agent/azure.yaml

# Initialize and target a specific Foundry project
azd ai agent init --template ./templates/support-agent/azure.yaml --project-id <foundry-project-id>

# Adopt the template into a different directory
azd ai agent init --template ./templates/support-agent/azure.yaml --src ./agents/my-agent
```

**Vigtige flag:**

| Flag | Beskrivelse |
|------|-------------|
| `-t, --template` | Sti eller understøttet GitHub-URI til et `azure.yaml` projektdokument |
| `-p, --project-id` | Eksisterende Microsoft Foundry-projekt-id til dit azd-miljø |
| `-s, --src` | Kildemappe til genererede agenter eller målmappen, når et projekt tages i brug |
| `--deploy-mode code` | Upload kildekoden til et eksternt Foundry-build i stedet for at bygge en lokal container |
| `--model-deployment` | Genbrug en navngiven eksisterende modelimplementering under initialiseringen |
| `--kind` | Initialisér en `hosted`, `prompt`, eller en preview- `prompt-voice` agent |
| `--harness` | Valgfrit eksekveringsharness til `--kind prompt`; kræver tilvalg af preview-funktionen |
| `-e, --environment` | Det azd-miljø, der skal bruges |

`--manifest`/`-m` er et forældet alias for `--template`/`-t`; omdøbning af flaget konverterer ikke et gammelt manifest til et aktuelt projektdokument. `--host containerapp` er ikke et aktuelt agent-init-flag. Til en almindelig Container Apps-applikation skal du bruge `azd init --template` med en skabelon, der erklærer `host: containerapp`.

For et eksisterende projekt med præcis én `azure.ai.project` tjeneste `azd ai agent add support-agent --file ./agents/support-agent.yaml` tilføjer eller opdaterer en direkte agentdefinition uden at klargøre eller implementere. Kørselskommandoer afviser ældre implicitte `agent.yaml`/AgentManifest- og indlejrede tjeneste `config:` definitioner; migrér dem til en aktuel `azure.ai.agent` tjeneste. Når init viser et `cd` næste trin, skal du køre det, før du kører `azd up`: init ændrer ikke shellens aktuelle mappe.

**Tip til produktion**: Brug `--project-id` til at oprette direkte forbindelse til et eksisterende Foundry-projekt, så din agentkode og dine cloudressourcer er knyttet sammen fra starten.

#### Valgfrie preview-funktioner

Administreret harness, tale og langvarig kørsel er som standard deaktiveret hver for sig. Angiv kun den kontakt, der hører til den funktion, du har brug for, i **shellens/CI-processens miljø**, ikke med `azd env set`:

| Funktion | Miljøvariabel for processen |
|---------|------------------------------|
| Administreret harness (`init --kind prompt --harness ...`) | `AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` |
| Tale (`init --kind prompt-voice`) | `AZD_ALPHA_ENABLE_AGENTS_VOICE=true` |
| Langvarig kørsel | `AZD_ALPHA_ENABLE_AGENTS_LONG_RUNNING=true` |

Brug for eksempel `export AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` i Bash eller `$env:AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS = "true"` i PowerShell, før du kører den relevante kommando. Én kontakt aktiverer ikke de andre. Se [README-filen til den udgivne agents-version](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/README.md) for alle preview-kontakter og begrænsninger.

### Administration af agentens livscyklus

Pakkens `azure.ai.agents` udvidelse understøtter lokal test og drift af implementerede agenter. Installér `azure.ai.evaluations` separat for at måle kvaliteten:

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

**Livscyklussen kort fortalt:**

| Fase | Kommando | Anvendelse i produktion |
|-------|---------|----------------|
| Lokal test | `azd ai agent run`, og derefter `azd ai agent invoke --local "Test prompt"` | Undersøg anmodninger og svar før implementering; Azure-modelkald medfører stadig omkostninger |
| Implementér | `azd deploy` | I kodetilstand bygges den uploadede kildekode eksternt i Foundry |
| Test | `azd ai agent invoke` | Validér svar, og mål latenstiden før udgivelse |
| Diagnosticér | `azd ai agent doctor`, `azd ai agent monitor --follow` | Kontrollér opsætning og/tilladelser, og strøm agentlogfiler |
| Undersøg | `azd ai agent endpoint show` | Gennemgå godkendelse af slutpunkt/konfiguration; opdag ændringer, der kan medføre brud, tidligt |
| Mål | `azd ai eval init`, `generate`, `run start` | Definér, implementér og kør gentagelige evalueringer |
| Forbedr | `azd ai agent optimize --eval <evaluation-name> --optimize-model <optimizer-deployment>` | Genbrug en kompatibel evaluering til at optimere agenten |
| Gendan | `azd ai agent code download` | Hent den præcise implementerede kildekode til revision/og tilbagerulning |
| Nedlæg | `azd ai agent delete --force` | Fjern en agent og dens versioner på en ryddig måde |

> Kør `azd ai agent --help` for at undersøge kommandoerne i din installerede version. Pakken er GA; preview-funktioner, der styres uafhængigt, kræver stadig tilvalg. Før oprydning skal du skelne mellem sletning af agenten og sletning af projektet: `azd down` sletter ressourcegruppen for et nyoprettet projekt, men lader ressourcer i genbrugte projekter være. Følg [vejledningen til oprydning](../chapter-02-ai-development/microsoft-foundry-integration.md#7-clean-up-deliberately).

`endpoint show` understøtter hostede agenter, prompt-agenter og taleagenter, men opdatering af slutpunkter understøttes kun for hostede agenter; workflow-agenter understøttes ikke. Kodedownload og eksemplet ovenfor på nedlæggelse af en hostet agent er ikke generelle handlinger for alle agenttyper.

#### Migrering af evalueringer og kvalitetstjek

Fra og med agents **1.0.0-beta.22 (2026-10-23)**, leverer de ældre `azd ai agent eval` kommandoer migreringsvejledning i stedet for den tidligere evalueringsarbejdsgang. Kopiér ikke gamle `eval generate --dataset ...` eksempler: evaluering findes nu under **`azd ai eval`**.

I et initialiseret agentprojekt skal du godkende med `azd auth login`bekræfte det valgte miljø/Foundry-projekt og installere `azure.ai.evaluations`. Der kræves en udrulning af en bedømmelsesmodel til modelbaseret scoring; generering og samtalesimulering kan kræve separate modelvalg og medføre ekstra omkostninger.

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

Til eksemplet i GA-meddelelsen skal du vælge **datasæt og evaluator** og **tur** under genereringen og derefter vælge disse gennemgåede aktiver og en bedømmelsesmodel under initialiseringen. Følg de udskrevne næste trin i stedet for at antage, at genererede aktiver allerede er registreret. Du kan også initialisere med et eksisterende gennemgået datasæt/og rubric uden at generere nye data. Evalueringskonfigurationen findes normalt i `evals/azure.eval.yaml`, som refereres af `azure.ai.eval` tjenesten i `azure.yaml`. Nøglerne er **camelCase** (`evaluationLevel`, `maxSamples`, `initializationParameters`, `dataMapping`); gamle snake_case konfigurationsnøgler afvises. Stier i en refereret konfiguration fortolkes relativt til den pågældende fil, ikke til roden af lageret.

Til samtaleevalueringer skal du vælge **statisk** for at score fuldførte transskriptioner uden at starte en agent eller **simulering** for at generere samtaler ud fra scenarier. Simulering kræver et agentmål, en simulatormodel og et separat valg af bedømmelsesmodel. Til kommandoer uden brugerinput skal du angive de input, der er anført af `azd ai eval init --help` og `azd ai eval generate --help`; antag ikke, at genereringsmodellen også er bedømmeren eller simulatoren.

Til CI skal du konfigurere en eksplicit kvalitetspolitik med `azd ai eval run start --help` (`--fail-on`) og behandle en værtsafslutning med en statuskode, der ikke er nul, som en fejl. En fuldført kørsel er ikke automatisk godkendt kvalitetsmæssigt. Gennemgå fejlslagne/rækker med fejl og diagnosticeringer; manglende eller inkonsistente resultattællinger er ikke tegn på succes. Registrerede datasæt bevarer deres tjenesteidentitet/og version; `--max-samples` kan ikke vælge et deludsnit af et registreret datasæt. Udgiv et mindre datasæt med vilje, eller brug en understøttet lokal filkilde.

```bash
# Example CI policy: at least 90% of all test cases must pass
azd ai eval run start --eval quality --wait --no-prompt --fail-on "pass-rate=0.9"
```

Grænsen for beståelsesprocenten bruger antallet af beståede testtilfælde divideret med det samlede antal testtilfælde; fejlslagne, fejlbehæftede, oversprungne og på anden måde ikke-beståede rækker tæller med imod grænsen. Kombinér den ikke med `--no-wait`, som returnerer, før der foreligger en afgørelse.

#### Migrering af optimeringskonfiguration

Optimering bruger nu GA v1-API'en. Sådan genbruger du en kompatibel evaluering på **tursniveau, baseret på et datasæt** fra det nye workflow:

```bash
# Replace placeholders with the evaluation name and optimizer model deployment
azd ai agent optimize --eval-config ./evals/azure.eval.yaml --eval <evaluation-name> --optimize-model <optimizer-deployment>
```

`--eval` vælger en evaluering; `--eval-config` vælger dens konfigurationsfil (herunder filbaserede definitioner). `--config` bruger i stedet en **selvstændig anmodning til optimerings-API'en** i YAML eller JSON. Videregiv ikke en gammel agent `eval.yaml` eller den nye `azure.eval.yaml` til `--config`, og kombinér ikke `--config` med `--eval`/`--eval-config`. Samtale-, sporingsbaserede eller simuleringsbaserede evalueringer kan ikke bruges i stedet for genvejen til optimering baseret på datasæt; brug det understøttede format til optimeringsanmodninger i disse scenarier. Gennemgå kandidaterne, før du anvender eller udruller dem.

Se [evalueringsreferencen for den gennemgåede udgivelse](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-evaluations_1.0.0-beta.2/cli/azd/extensions/azure.ai.evaluations/README.md) og [kildekoden til optimeringskommandoen for den gennemgåede udgivelse](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/internal/cmd/optimize.go) for de præcise indstillinger.

#### Forhåndsvisning af skrivebeskyttet udrulning af hostet agent

Sammenlign understøttede konfigurationer før udrulning i et eksisterende miljø, der er knyttet til Foundry, med en samlet `azure.ai.agent` tjeneste på `kind: hosted`:

```bash
azd deploy <service-name> --preview --no-prompt
```

Denne forhåndsvisning udruller ikke agenten. Den er ikke en komplet infrastruktur-/eller sikkerhedsdiff: prompt-,/stemme-/og workflowagenter, ældre konfigurationslayout og visse hostede indstillinger er uden for dens omfang. Et `unknown` resultat er ikke en godkendelse til udrulning. Der findes ingen selvstændig `azd ai agent deploy` eller agent- `--dry-run` kommando; brug den grundlæggende udrulningsarbejdsgang.

### Model Context Protocol (MCP) med `azd mcp`

AZD har indbygget understøttelse af MCP-servere ((alfa)), som gør det muligt for AI-agenter og værktøjer at interagere med dine Azure-ressourcer via en standardiseret protokol:

```bash
# Start the MCP server for your project
azd mcp start

# Review current Copilot consent rules for tool execution
azd copilot consent list
```

MCP-serveren viser konteksten for dit azd-projekt – miljøer, tjenester og Azure-ressourcer – for AI-baserede udviklingsværktøjer. Det gør følgende muligt:

- **AI-assisteret udrulning**: Lad kodeagenter forespørge på projektets tilstand og starte udrulninger
- **Ressourceopdagelse**: AI-værktøjer kan finde ud af, hvilke Azure-ressourcer dit projekt bruger
- **Miljøstyring**: Agenter kan skifte mellem udviklings-,/test- og/produktionsmiljøer

### Infrastrukturgenerering med `azd infra generate`

Til AI-arbejdsbelastninger i produktion kan du generere og tilpasse Infrastructure as Code i stedet for at være afhængig af automatisk klargøring:

```bash
# Generate supported infrastructure for this project type
azd infra generate
```

Understøttelsen afhænger af projektets/vært og installerede udbydere; dette er ikke en generel kommando til reverse engineering af vilkårlige Azure-ressourcer eller et løfte om at generere både Bicep og Terraform. Kør `azd infra generate --help` og undersøg det genererede format. Når det understøttes, giver det at skrive IaC til disk mulighed for at:
- Gennemgå og revidere infrastrukturen før udrulning
- Tilføje brugerdefinerede sikkerhedspolitikker (netværksregler og private slutpunkter)
- Integrere med eksisterende processer til gennemgang af IaC
- Versionsstyre infrastrukturændringer separat fra programkode

### Hooks til produktionslivscyklussen

AZD-hooks giver dig mulighed for at indsætte brugerdefineret logik på hvert trin i udrulningens livscyklus – hvilket er afgørende for AI-arbejdsforløb i produktion:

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

**Anbefalede produktionshooks til AI-arbejdsbelastninger:**

| Hook | Anvendelse |
|------|----------|
| `preprovision` | Validér abonnementskvoter for AI-modelkapacitet |
| `postprovision` | Bekræft privat forbindelse og nødvendige ressourceoutput |
| `predeploy` | Kør AI-sikkerhedstest, og validér promptskabeloner |
| `postdeploy` | Røgsitest agentsvar, og bekræft modeltilslutning |

### Konfiguration af CI/CD-pipeline

Validér først projektet lokalt, og gennemfør en vellykket `azd up`. Brug derefter `azd pipeline config` til at forbinde det med GitHub Actions eller Azure Pipelines via sikker Azure-godkendelse:

```bash
# Configure CI/CD pipeline (interactive)
azd pipeline config

# Configure with a specific provider
azd pipeline config --provider github
```

Denne kommando:
- Opretter eller konfigurerer en pipelineidentitet; gennemgå dens genererede rolleafgrænsning og/tilladelser i stedet for at antage, at de følger princippet om færrest mulige rettigheder
- Konfigurerer fødererede legitimationsoplysninger (ingen gemte hemmeligheder)
- Genererer eller opdaterer pipelinedefinitionsfilen
- Angiver de nødvendige miljøvariabler i dit CI/CD-system

#### Trin for trin: din første GitHub Actions-pipeline

Her er hele gennemgangen fra et fungerende azd-projekt til automatiske udrulninger ved hver push.

**1. Sørg for, at dit projekt ligger på GitHub**

```bash
git init
git add .
git commit -m "Initial azd project"
gh repo create my-ai-app --private --source=. --push
```

**2. Kør pipeline config**

```bash
azd pipeline config --provider github
```

azd vil interaktivt:
- Spørge, hvilket Azure-abonnement og miljø der skal bruges
- Oprette en Entra- **appregistrering og serviceprincipal** til pipelinen
- Konfigurere **fødererede legitimationsoplysninger (OIDC)**—så GitHub godkender over for Azure med kortlivede tokens, og **der ikke gemmes nogen hemmeligheder**
- Skubbe de nødvendige **variabler** til dit GitHub-lager (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`, `AZURE_ENV_NAME`, `AZURE_LOCATION`)

**3. Forstå det genererede workflow**

Konfigurér/gennemgå `.github/workflows/azure-dev.yml`for en understøttet skabelon. Følgende Foundry-eksempel bevarer checkout, OIDC-logon og indstillingerne for målmiljøet og installerer GA-pakken samt evalueringer på runneren. Tilføj de værktøjskæde- og infrastrukturudbyderkrav, der gælder for din app; hvis du bruger Terraform, skal du bevare de genererede trin til opsætning, fjerntilstand og godkendelse. Vælg og fastlås en gennemgået AZD-version på 1.37.0 eller nyere; dette uddrag bruger meddelelsens minimumsversion.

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

Evalueringstrinnet kræver en indchecket `evals/azure.eval.yaml`, en tjenestereference i `azure.yaml`, gennemgåede testaktiver uden hemmeligheder og pipelineadgang til de refererede datasæt, evalueringer og modeludrulninger. Konfigurér `quality` evalueringen, før du aktiverer dette trin; udelad både trinnet og installationen af evalueringer, hvis dit projekt ikke bruger dem. En fuldført kørsel er ikke i sig selv en kvalitetsport: Dette eksempel kræver, at mindst 90 % af alle testtilfælde består.

Brug et separat AZD-miljø og passende godkendelser for hvert trin. Samtidighedsgruppen serialiserer kun dette workflow, ikke andre værktøjer eller lagre, der opdaterer den samme agent. Giv pipelineidentiteten de nødvendige ressourcetilladelser og Foundry-tilladelser, og gem eventuelle nødvendige legitimationsoplysninger til kørsel i hemmeligheder, ikke i indchecket konfiguration. Se [den komplette Foundry-vejledning til CI/CD](https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli) for krav, der er specifikke for udbyderen.

**4. Kontrollér, at det virker**

```bash
# Push a change to trigger the pipeline
git commit -am "Trigger pipeline" --allow-empty
git push
```

Åbn fanen **Actions** i dit GitHub-lager, og følg kørslen af workflowet `azd provision` og `azd deploy` automatisk.

> **Derfor er fødererede legitimationsoplysninger vigtige:** I ældre pipelines blev en klienthemmelighed gemt på GitHub. Fødererede OIDC-legitimationsoplysninger fjerner denne hemmelighed helt – GitHub anmoder om et kortlivet token under kørslen, hvilket både er mere sikkert og ikke skal roteres eller kan lække. Dette konfigureres som standard af `azd pipeline config` .

> **Hemmeligheder kontra variabler:** Ikke-følsomme identifikatorer (`AZURE_CLIENT_ID`osv.) placeres i lagerets **variabler**. Hvis din app reelt har brug for en hemmelighed under bygningen, skal du tilføje den som en GitHub- **hemmelighed** og referere til den med `${{ secrets.NAME }}`— men foretræk Key Vault og administreret identitet under kørsel (se [kapitel 3](../chapter-03-configuration/authsecurity.md)).

**Produktionsworkflow med pipeline config:**

```bash
# 1. Set up production environment
azd env new production
azd env set AZURE_OPENAI_CAPACITY 100

# 2. Configure the pipeline
azd pipeline config --provider github

# 3. Review the generated trigger, provisioning/deployment steps, and approvals
```

#### Trin for trin: Azure DevOps Pipelines

Foretrækker du Azure DevOps frem for GitHub Actions? azd understøtter det indbygget med `azdo` udbyderen. Forløbet er næsten identisk – azd genererer pipelinefilen, opretter en tjenesteforbindelse og konfigurerer godkendelsen.

**1. Sørg for, at du har et Azure DevOps-projekt**

Du skal have en organisation og et projekt på `https://dev.azure.com/<your-org>`. Generér et personligt adgangstoken (PAT) med **Build (Read & execute)**, **Code (Read & write)**, og **Service Connections (Read, query & manage)** -omfang; azd beder dig om det.

**2. Konfigurér pipelinen**

```bash
azd pipeline config --provider azdo
```

azd vil:
- Bede om din Azure DevOps-organisation og dit projekt
- Oprette (eller genbruge) en **tjenesteforbindelse** til Azure ved hjælp af en serviceprincipal
- Konfigurere **føderation af arbejdsbelastningsidentitet (OIDC)** så ingen klienthemmelighed gemmes
- Konfigurere en pipelinedefinition (typisk `.azdo/pipelines/azure-dev.yml`) fra projektets pipelineskabelon

**3. Gennemgå den genererede pipeline**

Brug projektets genererede pipeline, herunder dets **Azure-tjenesteforbindelse og AZD-godkendelsestrin**. Den officielle [vejledning til opsætning af Azure Pipelines](https://learn.microsoft.com/azure/developer/azure-developer-cli/pipeline-azure-pipelines) viser installationsuddraget nedenfor; dette er kun **installation**, og ikke et kørbart, godkendt udrulningsworkflow:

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

Installér AZD Azure DevOps-udvidelsen, hvis denne opgave ikke er tilgængelig i din organisation. Kontrollér for Foundry-job, at AZD er version 1.37.0 eller nyere, og installér `microsoft.foundry` på runneren samt `azure.ai.evaluations` når evalueringer er påkrævet. Kopiér ikke ubeskyttede `azd provision`/`azd deploy` shelltrin uden godkendelse: Det betyder ikke automatisk, at alle processer logger på AZD, blot fordi en tjenesteforbindelse er konfigureret. Følg den genererede skabelons OIDC-logon og den godkendte opgavekontekst, og angiv det valgte miljøs/abonnement og/placering.

**4. Hvor variablerne kommer fra**

azd gemmer miljøværdierne (`AZURE_ENV_NAME`, `AZURE_LOCATION`, `AZURE_SUBSCRIPTION_ID`) som en **variabelgruppe** i Azure DevOps, så pipelinen kan læse dem. Du kan se og redigere dem under **Pipelines → Library**.

> **Den samme OIDC-fordel som med GitHub:** Azure DevOps- `azdo` udbyderen konfigurerer også som standard føderation af arbejdsbelastningsidentitet, så der ikke gemmes nogen klienthemmelighed i tjenesteforbindelsen – Azure DevOps udveksler et kortlivet token under kørslen. Videregiv `--auth-type client-credentials` kun, hvis din organisation endnu ikke kan bruge OIDC.

**5. Kør den**

```bash
git commit -am "Add Azure DevOps pipeline" --allow-empty
git push
```

Åbn **Pipelines** i Azure DevOps for at følge `azd provision` og `azd deploy` køre den.

### Tilføjelse af komponenter med `azd add`

Tilføj Azure-tjenester trinvist til et eksisterende projekt:

```bash
# Add a new service component interactively
azd add
```

Dette er især nyttigt til at udvide AI-programmer i produktion – for eksempel ved at føje en vektorsøgningstjeneste, et nyt agentendepunkt eller en overvågningskomponent til en eksisterende udrulning.

## Yderligere ressourcer

- **Azure Well-Architected Framework**: [Vejledning til AI-arbejdsbelastninger](https://learn.microsoft.com/azure/well-architected/ai/)
- **Microsoft Foundry-dokumentation**: [Officiel dokumentation](https://learn.microsoft.com/azure/ai-studio/)
- **Fællesskabsskabeloner**: [Azure Samples](https://github.com/Azure-Samples)
- **Discord-fællesskab**: [#Azure-kanal](https://discord.gg/microsoft-azure)
- **Agentfærdigheder til Azure**: [microsoft/github-copilot-for-azure på skills.sh](https://skills.sh/microsoft/github-copilot-for-azure) - Genanvendelige agentfærdigheder til Azure AI, Foundry, udrulning, omkostningsoptimering og diagnosticering. Installér i dit redigeringsprogram:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

**Kapitelnavigation:**
- **📚 Kursets startside**: [AZD for begyndere](../../README.md)
- **📖 Aktuelt kapitel**: Kapitel 8 – Produktions- og virksomhedsmønstre
- **⬅️ Forrige kapitel**: [Kapitel 7: Fejlfinding](../chapter-07-troubleshooting/debugging.md)
- **⬅️ Også relateret**: [AI Workshop Lab](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 Kursus gennemført**: [AZD for begyndere](../../README.md)

**Husk**: Produktionsbaserede AI-arbejdsbelastninger kræver omhyggelig planlægning, overvågning og løbende optimering. Start med disse mønstre, og tilpas dem til dine specifikke krav.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->