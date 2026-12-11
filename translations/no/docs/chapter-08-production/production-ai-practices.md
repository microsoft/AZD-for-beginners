# Beste praksis for produksjons-AI-arbeidsbelastninger med AZD

**Kapittelnavigasjon:**
- **📚 Kursforside**: [AZD for nybegynnere](../../README.md)
- **📖 Gjeldende kapittel**: Kapittel 8 – Produksjon og mønstre for virksomheter
- **⬅️ Forrige kapittel**: [Kapittel 7: Feilsøking](../chapter-07-troubleshooting/debugging.md)
- **⬅️ Også relatert**: [AI Workshop Lab](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 Kurset er fullført**: [AZD for nybegynnere](../../README.md)

## Oversikt

Denne veiledningen forklarer designmønstre for produksjons-AI ved hjelp av Azure Developer CLI (AZD). Den er en designreferanse, ikke en applikasjon som kan distribueres eller en produksjonssertifisering.

**Avgrensninger for eksemplene:** Med mindre det uttrykkelig beskrives som komplett, forutsetter Bicep-fragmenter parametere og refererte ressurser fra en overordnet mal. De utelater vertsavbildninger/planer, identiteter, rolletilordninger, DNS, utdata og annen nødvendig integrasjon. YAML-tjenestebaner og hook-/testskript er eksempelfiler som må opprettes i **din egen applikasjon**; de leveres ikke av dette kurset. Bruk et fungerende AZD-eksempel som utgangspunkt, kompiler den fullstendige infrastrukturen og test den i et isolert miljø før produksjonssetting.

## Viktige utfordringer som dekkes

Vanlige hensyn i produksjon omfatter distribusjoner med flere tjenester, identitets- og hemmelighetshåndtering, skalering, kostnadskontroll og overvåking. Det hevdes ikke her at dette er målt utbredelse.

## Arkitekturmønstre for produksjons-AI

### Mønster 1: AI-arkitektur med mikrotjenester

**Når det bør brukes**: Komplekse AI-applikasjoner med flere funksjoner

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

### Mønster 2: Hendelsesdrevet AI-behandling

**Når det bør brukes**: Batchbehandling, dokumentanalyse, asynkrone arbeidsflyter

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

Dette oppretter navneområdefragmenter, ikke huber, køer, abonnementer eller Function-utløsere. En kjørbar Function trenger også en vertsplan, kjøretid/lagringskonfigurasjon, tilknyttet identitet, RBAC og nettverkstilgang. Key Vault-referansen trenger tillatelse til å lese hemmeligheten; en endepunkt-URL er ikke i seg selv en legitimasjon.

## Vurdering av AI-agenters tilstand

Når en tradisjonell nettapp slutter å fungere, er symptomene velkjente: en side lastes ikke, et API returnerer en feil, eller en distribusjon mislykkes. AI-drevne applikasjoner kan få alle de samme problemene – men de kan også oppføre seg feil på mer subtile måter som ikke gir tydelige feilmeldinger.

Denne delen hjelper deg med å bygge en mental modell for overvåking av AI-arbeidsbelastninger, slik at du vet hvor du skal lete når noe ikke virker som det skal.

### Hvordan agenters tilstand skiller seg fra tradisjonelle applikasjoners tilstand

Tradisjonelle apper kan også ha subtile korrekthetsfeil. En AI-agent legger til ikke-deterministisk svarkvalitet i de vanlige hensynene til tilgjengelighet og korrekthet. Tenk på agenttilstand i to lag:

| Lag | Hva du bør følge med på | Hvor du bør lete |
|-------|--------------|---------------|
| **Infrastrukturtilstand** | Kjører tjenesten? Er ressursene klargjort? Er endepunktene tilgjengelige? | `azd monitor`, tilstandsstatus for ressurser i Azure Portal, container/app-logger |
| **Atferdstilstand** | Svarer agenten nøyaktig? Kommer svarene i tide? Kalles modellen riktig? | Application Insights-spor, måleverdier for ventetid ved modellkall, logger for svarkvalitet |

Infrastrukturtilstand er kjent – den er den samme for enhver azd-app. Atferdstilstand er det nye laget som AI-arbeidsbelastninger introduserer.

### Hvor du bør lete når AI-apper ikke oppfører seg som forventet

Hvis AI-applikasjonen din ikke gir resultatene du forventer, kan du bruke denne konseptuelle sjekklisten:

1. **Begynn med det grunnleggende.** Kjører appen? Får den tilgang til avhengighetene sine? Kontroller `azd monitor` og ressursenes tilstand, slik du ville gjort for enhver app.
2. **Kontroller modelltilkoblingen.** Kaller applikasjonen AI-modellen uten feil? Mislykkede modellkall eller modellkall med tidsavbrudd er den vanligste årsaken til problemer med AI-apper og vil vises i programloggene.
3. **Undersøk inndata og forankring på en sikker måte.** Feil svar kan skyldes informasjonsinnhenting, instruksjoner, modellbegrensninger eller verktøykjøring. Bruk diagnostiske data med tilgangskontroll og redigert innhold; ikke aktiver ukritisk logging av spørsmål og/svar i produksjon.
4. **Se på svarforsinkelsen.** AI-modellkall er tregere enn vanlige API-kall. Hvis appen virker treg, bør du kontrollere om modellens svartider har økt – det kan tyde på struping, kapasitetsbegrensninger eller overbelastning på regionsnivå.
5. **Se etter kostnadssignaler.** Uventede økninger i tokenbruk eller API-kall kan tyde på en løkke, en feilkonfigurert instruksjon eller for mange nye forsøk.

Du trenger ikke å mestre verktøy for observerbarhet med en gang. Det viktigste er at AI-applikasjoner har et ekstra atferdslag som må overvåkes, og AZDs innebygde overvåking (`azd monitor`) gir deg et utgangspunkt for å undersøke begge lagene.

---

## Beste praksis for sikkerhet

### 1. Sikkerhetsmodell med null tillit

**Implementeringsstrategi**:
- Ingen kommunikasjon mellom tjenester uten autentisering
- Alle API-kall bruker administrerte identiteter
- Nettverksisolering med private endepunkter
- Tilgangskontroller med minste privilegium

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

### 2. Sikker håndtering av hemmeligheter

**Mønster for Key Vault-integrasjon**:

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

Tilordne kjøretidsidentiteten `Key Vault Secrets User` på riktig omfang, og knytt den til verten; `enableRbacAuthorization` alene gir ingen tilgang. Foretrekk OpenAI-autentisering med administrert identitet ved hjelp av `disableLocalAuth: true`. Den valgfrie nøkkelhemmeligheten er bare relevant for en konto der nøkler bevisst er aktivert, og klargjøringsidentiteten må også ha tillatelse til å skrive hemmeligheter.

### 3. Nettverkssikkerhet

**Konfigurasjon av privat endepunkt**:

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

Private endepunkter krever også private DNS-soner/VNet-koblinger og VNet-integrasjon for applikasjonen. De blokkerer ikke offentlig tilgang automatisk: deaktiver eksplisitt offentlig nettverkstilgang for AI-kontoen etter at du har validert privat tilkobling og distribusjonstilgang.

## Ytelse og skalering

### 1. Strategier for automatisk skalering

**Automatisk skalering av Container Apps**:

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

### 2. Strategier for hurtigbufring

**Redis-hurtigbuffer for AI-svar**:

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

Azure Cache for Redis Basic/Standard/Premium er på vei mot [utfasing](https://learn.microsoft.com/azure/azure-cache-for-redis/retirement-faq). Bruk Azure Managed Redis for nye design og følg den dokumenterte SKU-en, identiteten og TLS-konfigurasjonen, i stedet for å kopiere denne eldre ressursen inn i et nytt produksjonssystem. Linjen med tilkoblingsstreng er en ikke-funksjonell plassholder, ikke en legitimasjon. Del hurtigbufferens nøkler etter autorisasjon, modell/instruksjoner og versjon for informasjonsinnhenting, og angi utløpstid; en delt hurtigbuffer som bare bruker spørringen som nøkkel, kan eksponere en annen brukers data.

### 3. Lastbalansering og trafikkstyring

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

Dette er en delvis gateway-ressurs: en faktisk distribusjon trenger også et gateway-undernett/IP-konfigurasjon, front-end-IP-adresser og -porter, TLS-lyttere/sertifikater, innstillinger for HTTP-bakender/prober, rutingsregler og prioriteter samt en gjennomgått WAF-policy. TLS-vertsnavn/SNI og autentisering må samsvare med Container App-bakenden.

## 💰 Kostnadsoptimalisering

### 1. Riktig dimensjonering av ressurser

**Miljøspesifikke konfigurasjoner**:

Disse navnene er **eksempler på egendefinerte inndata for maler**, ikke automatiske AZD-innstillinger. Knytt dem først til `infra/main.parameters.json`/Bicep- og vertskonfigurasjon. RAG-eksemplet bruker for eksempel `AZURE_SEARCH_SERVICE_SKU` og `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY`, ikke de generiske navnene nedenfor. Angi minne for Container Apps med en støttet enhet, for eksempel `1Gi` i den faktiske ressursen. Bruk infrastrukturendringer med `azd up` eller `azd provision`; `azd deploy` bruker ikke Bicep-endringer alene.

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

### 2. Kostnadsovervåking og budsjetter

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

Bytt ut eksempeladressatene og kontroller tillatelsene for omfanget/. Budsjettvarsler bruker forsinkede faktureringsdata og håndhever ikke en utgiftsgrense.

### 3. Optimalisering av tokenbruk

**Kostnadsstyring for OpenAI**:

Dette er bare en tegntellingsbasert heuristikk for forhåndsvisning i et brukergrensesnitt, **ikke** en validator for tokenbegrensninger i en modell. Produksjonskode må bruke en tokeniserer som passer til den distribuerte modellen, og ta hensyn til systeminstruksjoner, verktøyskjemaer, historikk og budsjett for utdata. Avvis en brukermelding som er for stor, i stedet for å avkorte den i stillhet.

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

## Overvåking og observerbarhet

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

### 2. AI-spesifikk overvåking

**Egendefinerte instrumentbord for AI-måleverdier**:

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

Denne JSON-en er en skisse definert av applikasjonen, ikke et skjema for instrumentbord som kan importeres i Azure-portalen. Token-/kostnadsspørringene krever at appen sender ut nøyaktig disse egendefinerte måleverdiene; de opprettes ikke av AZD. Tilpass avhengighetsfiltrene til det faktiske modellendepunktet/og sporingsnavnene.

### 3. Tilstandskontroller og overvåking av oppetid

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

## Katastrofegjenoppretting og høy tilgjengelighet

Den foregående testen forutsetter at det allerede finnes en App Service- `webApp` og Application Insights-ressurs. Standard tilgjengelighetstester er fakturerbare og krever et tilgjengelig endepunkt; apper som bare er private, trenger et egnet privat overvåkingsdesign. URL-ping-tester er foreldet; bruk [standard tilgjengelighetstester](https://learn.microsoft.com/azure/azure-monitor/app/availability).

### 1. Distribusjon til flere regioner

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

Miljøvariabler velger ikke ressursplasseringer. IaC må klargjøre separate verter i hver region og knytte hver tjeneste til dem med `resourceName` eller `azd-service-name` koder. Traffic Manager-eksemplet viser en **separat App Service-topologi** (`primaryAppService`/`secondaryAppService`), ikke ruting for Container Apps-deklarasjonene. Container Apps krever et riktig konfigurert eksternt endepunkt/front door, TLS/egendefinert domenestyring og tilstandskontroller.

### 2. Sikkerhetskopiering og gjenoppretting av data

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

Selve hvelvet sikkerhetskopierer ingenting. Konfigurer en **støttet policy og sikkerhetskopiinstans som er spesifikk for arbeidsbelastningen**, kildetillatelser, oppbevaring og gjenopprettingstester ved hjelp av [støttematrisene for Azure Backup](https://learn.microsoft.com/azure/backup/backup-support-matrix). Det finnes ingen generell Azure Backup-policy for Azure OpenAI-modellutrullinger som driftes som en tjeneste. Oppbevar infrastruktur-/og modelldefinisjoner for distribusjon i kildekontroll; beskytt opplastede dokumenter, applikasjonsdata og finjusteringsartefakter ved hjelp av sikkerhetskopierings-/og eksportfunksjonene som støttes av hver enkelt lagringstjeneste. Definer og test RPO/og RTO uttrykkelig.

## DevOps og/CD-integrasjon

### 1. GitHub Actions-arbeidsflyt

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

Dette er **delen av arbeidsflyten som bare utfører tester** og forutsetter at du har opprettet `requirements.txt`, `tests/`og de to sikkerhetsskriptene. Legg til de autentiserte OIDC-jobbene for klargjøring og/distribusjon fra [CI/CD-pipelinekonfigurasjon](#cicd-pipeline-configuration), med `needs: test`, en klarert push-/utløser eller manuell utløser, og beskyttede GitHub-miljøer. Ikke distribuer kode fra ikke-klarerte pull-forespørsler med skylegitimasjon. En ny kjører har ikke noe valgt lokalt AZD-miljø; oppgi inndata for miljø/abonnement/og plassering, og bruk `azd auth login`, ikke bare `azure/login`.

### 2. Validering av infrastruktur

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

Forventet: avslutningskode null og fullføringsmeldingen vises bare når alle forventede typer finnes og den navngitte modellutrullingen er klargjort. Dette kontrollerer beholdningen/og klargjøringstilstanden, **ikke** ressursenes tilstand, den nøyaktige topologien, RBAC, nettverkstilgjengelighet eller modellatferd. Tilpass de forventede typene til arkitekturen din, og utfør deretter en separat, autentisert test av applikasjonens beredskap.

## Sjekkliste for produksjonsberedskap

### Sikkerhet ✅
- [ ] Alle tjenester bruker administrerte identiteter
- [ ] Hemmeligheter lagres i Key Vault
- [ ] Private endepunkter er konfigurert
- [ ] Nettverkssikkerhetsgrupper er implementert
- [ ] RBAC følger minste privilegium
- [ ] WAF er aktivert på offentlige endepunkter

### Ytelse ✅
- [ ] Automatisk skalering er konfigurert
- [ ] Hurtigbufring er implementert
- [ ] Lastbalansering er satt opp
- [ ] CDN for statisk innhold
- [ ] Samling av databasetilkoblinger
- [ ] Optimalisering av tokenbruk

### Overvåking ✅
- [ ] Application Insights er konfigurert
- [ ] Egendefinerte måleverdier er definert
- [ ] Varslingsregler er satt opp
- [ ] Instrumentbord er opprettet
- [ ] Tilstandskontroller er implementert
- [ ] Regler for loggoppbevaring

### Pålitelighet ✅
- [ ] Distribusjon til flere regioner
- [ ] Plan for sikkerhetskopiering og gjenoppretting
- [ ] Effektbrytere er implementert
- [ ] Policyer for nye forsøk er konfigurert
- [ ] Kontrollert degradering
- [ ] Endepunkter for tilstandskontroll

### Kostnadsstyring ✅
- [ ] Budsjettvarsler er konfigurert
- [ ] Ressurser er riktig dimensjonert
- [ ] Utviklings-/og testprisavslag er tatt i bruk
- [ ] Reserverte instanser er kjøpt
- [ ] Instrumentbord for kostnadsovervåking
- [ ] Regelmessige kostnadsgjennomganger

### Samsvar ✅
- [ ] Krav til dataoppholdssted er oppfylt
- [ ] Revisjonslogging er aktivert
- [ ] Samsvarspolicyer er tatt i bruk
- [ ] Sikkerhetsgrunnlinjer er implementert
- [ ] Regelmessige sikkerhetsvurderinger
- [ ] Plan for hendelsesrespons

## Ytelsesreferanser

### Veiledende produksjonsmål

Dette er eksempler på SLO-er som må avtales og belastningstestes, ikke målte referanseverdier eller garantier. Svarforsinkelsen avhenger av modellens/utdatalengde; månedlige tokenkostnader avhenger av trafikk og priser, ikke bare antall token.

| Måleparameter | Mål | Overvåking |
|--------|--------|------------|
| **Svartid** | < 2 sekunder | Application Insights |
| **Tilgjengelighet** | 99.9% | Oppetidsovervåking |
| **Feilrate** | < 0.1% | Programlogger |
| **Modellkostnad** | < $500/måned (eksempelbudsjett) | Kostnadsstyring |
| **Samtidige brukere** | 1000+ | Belastningstesting |
| **Gjenopprettingstid** | < 1 time | Katastrofegjenopprettingstester |

### Lasttesting

Følgende er en skisse av et grensesnitt for et lasttestskript **må du implementere**; dette repositoriet leverer ikke `scripts/load_test.py`. Definer forespørselsnyttelaster, autentisering, representative arbeidsbelastninger, persentillatens/feilassertjoner og en utgiftsgrense i det valgte lasttestverktøyet før du kjører det:

```bash
# Load testing script for AI applications
python scripts/load_test.py \
  --endpoint https://your-ai-app.azurewebsites.net \
  --concurrent-users 100 \
  --duration 300 \
  --ramp-up 60
```

## 🤝 Anbefalte fremgangsmåter fra fellesskapet

Basert på tilbakemeldinger fra Microsoft Foundry Discord-fellesskapet:

### De viktigste anbefalingene fra fellesskapet:

1. **Start i det små, og skaler gradvis**: Begynn med grunnleggende SKU-er, og skaler opp basert på faktisk bruk
2. **Overvåk alt**: Sett opp omfattende overvåking fra første dag
3. **Automatiser sikkerheten**: Bruk infrastruktur som kode for å sikre konsekvent sikkerhet
4. **Test grundig**: Inkluder AI-spesifikk testing i pipelinen
5. **Planlegg kostnadene**: Overvåk tokenbruk og sett opp budsjettvarsler tidlig

### Vanlige fallgruver du bør unngå:

- ❌ Hardkode API-nøkler i kode
- ❌ Ikke sette opp riktig overvåking
- ❌ Ignorere kostnadsoptimalisering
- ❌ Ikke teste feilscenarioer
- ❌ Distribuere uten helsesjekker

## AZD AI CLI-kommandoer og utvidelser

AZD omfatter et voksende sett med AI-spesifikke kommandoer og utvidelser som effektiviserer produksjonsarbeidsflyter for AI. Disse verktøyene bygger bro mellom lokal utvikling og produksjonsdistribusjon for AI-arbeidsbelastninger.

> **Oppdatering om Foundry GA (2026-11-09):** pakken nådde `microsoft.foundry` generell tilgjengelighet **1.0 / generell tilgjengelighet** den [5. november 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Bruk **`azd >= 1.37.0`** for denne arbeidsflyten. Den tidligere `azd 1.37.2`, agents beta.23 og evaluations beta.2-omtalen beholdes nedenfor som migreringshistorikk, ikke som den gjeldende pakkeversjonen. Dette er en dokumentasjons/gjennomgang av kilder, ikke en validering av en aktiv distribusjon eller en påstand om at alle valgfrie utvidelser, API-er eller forhåndsversjonsfunksjoner er GA.

### AZD-utvidelser for AI

AZD bruker et utvidelsessystem for å legge til AI-spesifikke funksjoner. Installer og administrer utvidelser med:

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

**Tilgjengelige AI-utvidelser:**

| Utvidelse | Formål | Status |
|-----------|---------|--------|
| `microsoft.foundry` | Metapakke som installerer de sju kjerneutvidelsene nedenfor; har ingen egen kommandogruppe | GA-pakke 1.0 |
| `azure.ai.agents` | `azd ai agent`: oppsett av agenter, lokal kjøring og drift | Inkludert; versjoneres uavhengig |
| `azure.ai.connections` | `azd ai connection`: prosjektforbindelser | Inkludert; versjoneres uavhengig |
| `azure.ai.inspector` | `azd ai inspector`: lokalt Agent Inspector-grensesnitt | Inkludert; versjoneres uavhengig |
| `azure.ai.projects` | `azd ai project`: prosjektressurser og modelldistribusjoner | Inkludert; versjoneres uavhengig |
| `azure.ai.routines` | `azd ai routine`: tidsplaner og utløsere | Inkludert; versjoneres uavhengig |
| `azure.ai.skills` | `azd ai skill`: gjenbrukbare retningslinjer for atferd | Inkludert; versjoneres uavhengig |
| `azure.ai.toolboxes` | `azd ai toolbox`: versjonerte verktøysamlinger | Inkludert; versjoneres uavhengig |
| `azure.ai.evaluations` | Evalueringsdatasett, evaluatorer, evalueringsgrupper og kjøringer | Separat installasjon/utgivelse |
| `azure.ai.dataset` | Registrering og versjonering av datasett | Separat installasjon/utgivelse |
| `azure.ai.finetune` | Finjustering av Foundry-modeller | Separat installasjon/utgivelse |
| `azure.ai.models` | Tilpassede Foundry-modeller | Separat installasjon/utgivelse |

Installasjon `azure.ai.agents` enkeltvis støttes fortsatt og installerer avhengighetene; pakken er kursets standard for GA-arbeidsflyten. GA-status for pakken er ingen generell garanti for utgivelsesstatusen til de valgfrie funksjonene i komponentene. Se [utvidelsespakking og verifisering](https://learn.microsoft.com/azure/foundry/agents/how-to/install-cli-foundry-extensions) og undersøk hjelpeteksten for installerte kommandoer før du bruker dem.

> Oppgrader først kjerne-CLI-et med `azd update` eller den aktuelle [installasjons-/oppdateringsmetoden](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd), og kjør deretter `azd ext upgrade microsoft.foundry`. Oppdater separat installerte evaluations ved behov med `azd ext upgrade azure.ai.evaluations`. Det finnes ingen kjerne- `azd upgrade` kommando. Registrer og gjennomgå uavhengig versjonerte utvidelser i produksjonsautomatiseringen; en oppgradering migrerer ikke automatisk gammel konfigurasjon.

### Nylige utgivelsesendringer og feilrettinger

| Utgivelse | Hva endres for dette kurset |
|---------|------------------------------|
| `microsoft.foundry` 1.0 GA (2026-11-05) | Bruk pakken med sju utvidelser som standard, behold agentens/distribusjonsinnstillinger i `azure.yaml`, test lokalt med Agent Inspector, og last opp kode for et eksternt Foundry-bygg. Installer evaluations separat, og installer de nødvendige utvidelsene på nytt på CI-kjørere. |
| `azd 1.37.0` | Legger til stabile API-er for forhåndsvisning av distribusjon og retter feil der redigering av utvidelser skrev om uvedkommende `azure.yaml` innstillinger. |
| `azd 1.37.1` | Retter Ctrl+C-videresending på tvers av utvidelser og skiller kansellering/fra tidsavbrudd og generelle feil. |
| `azd 1.37.2` | Forbedrer validering ved klargjøring: kritiske advarsler har som standard **Nei**, mislykkes uten bekreftelse i uovervåkede kjøringer, og kansellering hopper over kroker etter klargjøring. Retter også uavklarte miljøverdier i avvisningslister for Deployment Stacks når denne alfafunksjonen er aktivert. |
| Agents `beta.22` | Migrerer evaluering til `azd ai eval`, endrer optimalisering til GA v1 API, krever flertallsformen `toolboxes`, og skiller mellom forhåndsvalg for administrert testmiljø, tale og langvarig kjøring. Retter miljøspesifikt modellvalg og verktøykasseautentisering. |
| Agents `beta.23` | Eksponerer `init --harness`; retter A2A 0.3-svarutdata, ugyldige stier for prompt-agenter/moduler på tvers av infrastrukturlag, diagnostikk for aktiveringstidsavbrudd og bevarte RBAC-advarsler for utviklere. |
| Evaluations `beta.2` | Krever evalueringskonfigurasjon med camelCase, legger til statisk/forfatting av simulerte samtaler og eksplisitte kilder fra lokale filer, og retter håndtering av datasettidentitet/og -versjoner, antall for kvalitetsporter og diagnostikk for mislykkede kjøringer. |

Et tidsavbrudd ved aktivering av en agent **beviser ikke** at distribusjonen mislyktes: undersøk forsøkt versjon og tilstanden dens før du prøver på nytt. RBAC-advarsler for utviklere kan fortsatt vises selv om klargjøringen lykkes; løs det manglende tilgangsproblemet før du utfører handlinger som den utvikleren.

Betaradene ovenfor beskriver tidligere feilrettinger og migreringsgrenser, ikke et krav om å låse nye prosjekter til disse versjonene.

Kilder: [Kunngjøring om Foundry GA](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/), [AZD-utgivelser](https://github.com/Azure/azure-dev/releases), [agents beta.23-utgivelse](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.23), [agents beta.22-migrering](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.22), og [evaluations beta.2-utgivelse](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-evaluations_1.0.0-beta.2).

**Hva er de medfølgende `skills` og `connections` utvidelsene?**

Disse installeres sammen med kjernepakken, men har ulike formål:

- **`azure.ai.skills`** — En **ferdighet** pakker gjenbrukbare retningslinjer for agentatferd. Del gjennomgåtte instruksjoner mellom agenter i stedet for å kopiere dem. En ferdighet implementerer ikke i seg selv et verktøy eller gir tilgang til data; bruk verktøykasser og programkode for verktøyutføring.
- **`azure.ai.connections`** — En **forbindelse** er en administrert kobling fra Foundry-prosjektet ditt til en ekstern ressurs agentene trenger – en datakilde (som Azure AI Search), et verktøyendepunkt eller en annen tjeneste. Forbindelser sentraliserer *hvor* og *hvordan* agenter får tilgang til data, slik at legitimasjon og endepunkter ligger på ett styrt sted i stedet for å være spredt rundt i koden.

Du trenger ikke å konfigurere alle de medfølgende funksjonene for å distribuere den første agenten. Bruk ferdigheter når agenter deler retningslinjer for atferd, og forbindelser når de deler eksterne ressurser.

### Initialisere agentprosjekter med `azd ai agent init`

Kommandoen `azd ai agent init` oppretter skjelettet for et Microsoft Foundry-agentprosjekt. Følg [GA-veiledningen for vertsbaserte agenter](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)for et kjørbart eksempel på kodedistribusjon med Python 3.13+ og en oppdatert versjon av uv. Kommandoene nedenfor viser i stedet hvordan du tar i bruk **din egen** gjeldende `azure.yaml` prosjektmal; den navngitte lokale malen følger ikke med dette kurset:

```bash
# Initialize a new agent project from a local project template
azd ai agent init --template ./templates/support-agent/azure.yaml

# Initialize and target a specific Foundry project
azd ai agent init --template ./templates/support-agent/azure.yaml --project-id <foundry-project-id>

# Adopt the template into a different directory
azd ai agent init --template ./templates/support-agent/azure.yaml --src ./agents/my-agent
```

**Viktige flagg:**

| Flagg | Beskrivelse |
|------|-------------|
| `-t, --template` | Sti eller støttet GitHub-URI til et `azure.yaml` prosjektdokument |
| `-p, --project-id` | Eksisterende Microsoft Foundry-prosjekt-ID for azd-miljøet ditt |
| `-s, --src` | Kildemappe for genererte agenter, eller målkatalog når du tar i bruk et prosjekt |
| `--deploy-mode code` | Last opp kildekoden for et eksternt Foundry-bygg i stedet for å bygge en lokal beholder |
| `--model-deployment` | Gjenbruk en navngitt, eksisterende modelldistribusjon under initialiseringen |
| `--kind` | Initialiser en `hosted`, `prompt`, eller forhåndsvis en `prompt-voice` agent |
| `--harness` | Valgfritt kjøremiljø for `--kind prompt`; krever at forhåndsversjonsvalget aktiveres |
| `-e, --environment` | azd-miljøet som skal brukes |

`--manifest`/`-m` er et foreldet alias for `--template`/`-t`; å gi flagget nytt navn konverterer ikke et gammelt manifest til et gjeldende prosjektdokument. `--host containerapp` er ikke et gjeldende agent-init-flagg. For en vanlig Container Apps-applikasjon bruker du `azd init --template` med en mal som erklærer `host: containerapp`.

For et eksisterende prosjekt med nøyaktig én `azure.ai.project` tjeneste `azd ai agent add support-agent --file ./agents/support-agent.yaml` legger til eller oppdaterer en direkte agentdefinisjon uten klargjøring eller distribusjon. Kjøretidskommandoer avviser eldre, implisitte `agent.yaml`/AgentManifest- og nestede tjeneste `config:` definisjoner; migrer dem til en gjeldende `azure.ai.agent` tjeneste. Når init skriver ut et `cd` neste trinn, kjører du det før `azd up`: init endrer ikke gjeldende katalog i skallet ditt.

**Produksjonstips**: Bruk `--project-id` for å koble direkte til et eksisterende Foundry-prosjekt, slik at agentkoden og skyressursene dine er knyttet sammen fra starten.

#### Valgfrie forhåndsversjonsfunksjoner

Administrert testmiljø, tale og langvarig kjøring er deaktivert som standard hver for seg. Angi bare bryteren for funksjonen du trenger i **skallets/prosessmiljø for CI**, ikke med `azd env set`:

| Funksjon | Miljøvariabel for prosess |
|---------|------------------------------|
| Administrert testmiljø (`init --kind prompt --harness ...`) | `AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` |
| Tale (`init --kind prompt-voice`) | `AZD_ALPHA_ENABLE_AGENTS_VOICE=true` |
| Langvarig kjøring | `AZD_ALPHA_ENABLE_AGENTS_LONG_RUNNING=true` |

Bruk for eksempel `export AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` i Bash eller `$env:AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS = "true"` i PowerShell før du kjører den aktuelle kommandoen. Én bryter aktiverer ikke de andre. Se [README-filen for utgitte agents](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/README.md) for alle forhåndsversjonsbrytere og begrensninger.

### Administrere agentens livssyklus

Pakkens `azure.ai.agents` utvidelse støtter lokal testing og drift av distribuerte agenter. Installer `azure.ai.evaluations` separat for å måle kvalitet:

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

**Livssyklusen i korte trekk:**

| Fase | Kommando | Bruk i produksjon |
|-------|---------|----------------|
| Lokal test | `azd ai agent run`, deretter `azd ai agent invoke --local "Test prompt"` | Undersøk forespørsler og svar før distribusjon; kall til Azure-modeller medfører fortsatt kostnader |
| Distribuer | `azd deploy` | I kodemodus bygger du den opplastede kildekoden eksternt i Foundry |
| Test | `azd ai agent invoke` | Valider svar og mål latenstid før utgivelse |
| Diagnostiser | `azd ai agent doctor`, `azd ai agent monitor --follow` | Kontroller oppsett/tillatelser og strøm agentlogger |
| Undersøk | `azd ai agent endpoint show` | Gjennomgå endepunktautentisering/konfigurasjon; oppdag bruddgivende endringer tidlig |
| Mål | `azd ai eval init`, `generate`, `run start` | Definer, distribuer og kjør repeterbare evalueringer |
| Forbedre | `azd ai agent optimize --eval <evaluation-name> --optimize-model <optimizer-deployment>` | Gjenbruk en kompatibel evaluering for å optimalisere agenten |
| Gjenopprett | `azd ai agent code download` | Hent den nøyaktige distribuerte kilden for revisjon/tilbakerulling |
| Avvikle | `azd ai agent delete --force` | Fjern en agent og versjonene dens på en ryddig måte |

> Kjør `azd ai agent --help` for å undersøke kommandoene i den installerte versjonen. Pakken er GA; forhåndsversjonsfunksjoner som styres separat, må fortsatt aktiveres. Før opprydding må du skille mellom sletting av agenten og sletting av prosjektet: `azd down` sletter ressursgruppen til et nyopprettet prosjekt, men lar ressurser i gjenbrukte prosjekter være på plass. Følg [veiledningen for opprydding](../chapter-02-ai-development/microsoft-foundry-integration.md#7-clean-up-deliberately).

`endpoint show` støtter vertsbaserte agenter, prompt-agenter og taleagenter, men oppdatering av endepunkter støttes bare for vertsbaserte agenter; arbeidsflytagenter støttes ikke. Nedlasting av kode og eksemplet ovenfor for avvikling av vertsbaserte agenter er ikke generelle operasjoner for alle agenttyper.

#### Migrering av evalueringer og kvalitetssjekker

Fra og med agents **1.0.0-beta.22 (2026-10-23)**, gir eldre `azd ai agent eval` kommandoer migreringsveiledning i stedet for den tidligere evalueringsarbeidsflyten. Ikke kopier gamle `eval generate --dataset ...` eksempler: evaluering ligger nå under **`azd ai eval`**.

I et initialisert agentprosjekt autentiserer du med `azd auth login`, bekrefter det valgte miljøet/Foundry-prosjektet og installerer `azure.ai.evaluations`. En modelldistribusjon for judge er nødvendig for modellbasert poengsetting; generering og samtalesimulering kan kreve egne modellvalg og medføre ekstra kostnader.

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

For eksempelet i GA-kunngjøringen velger du **datasett og evaluator** og **tur** under genereringen, og velger deretter disse gjennomgåtte ressursene og en judge-modell under initialiseringen. Følg de viste neste trinnene i stedet for å anta at genererte ressurser allerede er registrert. Du kan også initialisere mot et eksisterende, gjennomgått datasett/rubrikk uten å generere nye data. Evalueringskonfigurasjonen ligger vanligvis i `evals/azure.eval.yaml`, som refereres til av `azure.ai.eval` tjenesten i `azure.yaml`. Nøkler er **camelCase** (`evaluationLevel`, `maxSamples`, `initializationParameters`, `dataMapping`); gamle snake_case konfigurasjonsnøkler avvises. Stier i en referert konfigurasjon løses relativt til den filen, ikke til roten av repositoriet.

For samtaleevalueringer velger du **statisk** for å poengsette fullførte transkripsjoner uten å kalle en agent, eller **simulering** for å generere samtaler fra scenarioutgangspunkt. Simulering krever et agentmål, en simulatormodell og et separat valg av judge-modell. For kommandoer uten tilsyn oppgir du inndataene som er oppført av `azd ai eval init --help` og `azd ai eval generate --help`; ikke anta at genereringsmodellen også er judge- eller simulatormodellen.

For CI konfigurerer du en eksplisitt kvalitetspolicy med `azd ai eval run start --help` (`--fail-on`) og behandler en vertsprosess som avsluttes med en statuskode ulik null, som en feil. En fullført kjøring betyr ikke automatisk at kvalitetskravene er bestått. Gå gjennom mislykkede/feilaktige rader og diagnostikk; manglende eller inkonsistente resultattall er ikke bevis på at kjøringen var vellykket. Registrerte datasett beholder tjenesteidentiteten sin/og versjonen; `--max-samples` kan ikke hente et delutvalg av et registrert datasett. Publiser et mindre datasett med hensikt, eller bruk en støttet kilde fra en lokal fil.

```bash
# Example CI policy: at least 90% of all test cases must pass
azd ai eval run start --eval quality --wait --no-prompt --fail-on "pass-rate=0.9"
```

Beståttprosentgrensen beregnes som antall beståtte testtilfeller delt på totalt antall testtilfeller; mislykkede, feilaktige, hoppede over og ellers ikke beståtte rader teller negativt. Ikke kombiner en grense med `--no-wait`, som returnerer før en vurdering er tilgjengelig.

#### Migrering av optimaliseringskonfigurasjon

Optimalisering bruker nå GA v1 API. Slik gjenbruker du en kompatibel **turbasert evaluering med datasett** fra den nye arbeidsflyten:

```bash
# Replace placeholders with the evaluation name and optimizer model deployment
azd ai agent optimize --eval-config ./evals/azure.eval.yaml --eval <evaluation-name> --optimize-model <optimizer-deployment>
```

`--eval` velger en evaluering; `--eval-config` velger konfigurasjonsfilen dens (inkludert filbaserte definisjoner). `--config` bruker i stedet en **selvstendig API-forespørsel for optimalisering** i YAML eller JSON. Ikke send inn en gammel agent `eval.yaml` eller den nye `azure.eval.yaml` til `--config`, og ikke kombiner `--config` med `--eval`/`--eval-config`. Samtale-, sporbaserte eller simuleringsbaserte evalueringer kan ikke brukes om hverandre med den datasettbaserte snarveien for optimalisering; bruk det støttede forespørselsformatet for optimalisering i slike scenarioer. Gå gjennom kandidatene før du tar dem i bruk eller distribuerer dem.

Se [referansen for evalueringer for den gjennomgåtte utgaven](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-evaluations_1.0.0-beta.2/cli/azd/extensions/azure.ai.evaluations/README.md) og [kildekoden for optimaliseringskommandoen for den gjennomgåtte utgaven](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/internal/cmd/optimize.go) for nøyaktige alternativer.

#### Forhåndsvisning av skrivebeskyttet distribusjon av vertsbasert agent

For et eksisterende miljø som er knyttet til Foundry, med en enhetlig `azure.ai.agent` tjeneste av typen `kind: hosted`, sammenligner du støttede konfigurasjoner før distribusjon:

```bash
azd deploy <service-name> --preview --no-prompt
```

Denne forhåndsvisningen distribuerer ikke agenten. Den er ikke en fullstendig infrastruktur-/eller sikkerhetsforskjell: ledetekst/stemme/arbeidsflytagenter, eldre konfigurasjonsoppsett og enkelte vertsinnstillinger er utenfor omfanget. Et `unknown` resultat betyr ikke at det er godkjent for distribusjon. Det finnes ingen frittstående `azd ai agent deploy` - eller agent- `--dry-run` kommando; bruk den grunnleggende distribusjonsarbeidsflyten.

### Model Context Protocol (MCP) med `azd mcp`

AZD har innebygd støtte for MCP-servere (alfa), som gjør det mulig for KI-agenter og verktøy å samhandle med Azure-ressursene dine gjennom en standardisert protokoll:

```bash
# Start the MCP server for your project
azd mcp start

# Review current Copilot consent rules for tool execution
azd copilot consent list
```

MCP-serveren gir KI-baserte utviklingsverktøy tilgang til prosjektkonteksten i azd – miljøer, tjenester og Azure-ressurser. Dette gjør det mulig å:

- **KI-assistert distribusjon**: La kodeagenter hente informasjon om prosjektstatusen og utløse distribusjoner
- **Ressursoppdagelse**: KI-verktøy kan finne ut hvilke Azure-ressurser prosjektet bruker
- **Miljøadministrasjon**: Agenter kan bytte mellom utviklings-,/test- og/produksjonsmiljøer

### Infrastrukturgenerering med `azd infra generate`

For KI-arbeidsbelastninger i produksjon kan du generere og tilpasse infrastruktur som kode i stedet for å være avhengig av automatisk klargjøring:

```bash
# Generate supported infrastructure for this project type
azd infra generate
```

Støtten avhenger av prosjekttypen/og installerte leverandører; dette er ikke en generell kommando for omvendt utvikling av vilkårlige Azure-ressurser, og den garanterer heller ikke at både Bicep og Terraform genereres. Kjør `azd infra generate --help` og kontroller det genererte formatet. Der dette støttes, gjør det å skrive IaC til disk at du kan:
- Gå gjennom og kontrollere infrastrukturen før distribusjon
- Legge til egendefinerte sikkerhetspolicyer (nettverksregler, private endepunkter)
- Integrere med eksisterende prosesser for IaC-gjennomgang
- Versjonskontrollere infrastrukturendringer separat fra programkoden

### Kroker for produksjonslivssyklusen

AZD-kroker lar deg sette inn egendefinert logikk på hvert trinn i distribusjonens livssyklus – noe som er avgjørende for KI-arbeidsflyter i produksjon:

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

**Anbefalte produksjonskroker for KI-arbeidsbelastninger:**

| Krok | Bruksområde |
|------|----------|
| `preprovision` | Kontroller kvoter for abonnementet for kapasitet til KI-modeller |
| `postprovision` | Kontroller privat tilkobling og nødvendige ressursutdata |
| `predeploy` | Kjør sikkerhetstester for KI og valider ledetekstmaler |
| `postdeploy` | Test agentsvar og kontroller modelltilkoblingen |

### CI/konfigurasjon av CD-pipeline

Valider først prosjektet lokalt, og fullfør en vellykket `azd up`. Bruk deretter `azd pipeline config` for å koble det til GitHub Actions eller Azure Pipelines med sikker Azure-autentisering:

```bash
# Configure CI/CD pipeline (interactive)
azd pipeline config

# Configure with a specific provider
azd pipeline config --provider github
```

Denne kommandoen:
- Oppretter eller konfigurerer en pipeline-identitet; gå gjennom omfanget av de genererte rollene og/tilhørende tillatelser i stedet for å anta at de følger prinsippet om minste privilegium
- Konfigurerer fødererte legitimasjoner (ingen lagrede hemmeligheter)
- Genererer eller oppdaterer pipeline-definisjonsfilen
- Angir nødvendige miljøvariabler i CI-/CD-systemet

#### Trinn for trinn: din første GitHub Actions-pipeline

Her er en fullstendig gjennomgang fra et fungerende azd-prosjekt til automatiske distribusjoner ved hver push.

**1. Kontroller at prosjektet ligger på GitHub**

```bash
git init
git add .
git commit -m "Initial azd project"
gh repo create my-ai-app --private --source=. --push
```

**2. Kjør pipeline config**

```bash
azd pipeline config --provider github
```

azd vil interaktivt:
- Spørre hvilken Azure-abonnement og hvilket miljø som skal brukes
- Opprette en Entra- **appregistrering og tjenestekontohaver** for pipelinen
- Konfigurere **fødererte legitimasjoner (OIDC)**—slik at GitHub autentiserer mot Azure med kortvarige token, og **ingen hemmeligheter lagres**
- Sende nødvendige **variabler** til GitHub-repositoriet ditt (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`, `AZURE_ENV_NAME`, `AZURE_LOCATION`)

**3. Forstå den genererte arbeidsflyten**

For en støttet mal konfigurerer du/og gjennomgår `.github/workflows/azure-dev.yml`. Følgende Foundry-eksempel beholder utsjekking, OIDC-pålogging og innstillinger for målmiljøet, og installerer GA-pakken samt evalueringer på runneren. Legg til verktøykjeden for appen og kravene fra infrastrukturleverandøren; for Terraform beholder du de genererte trinnene for oppsett, ekstern tilstand og autentisering. Velg og lås en gjennomgått AZD-versjon på 1.37.0 eller nyere; dette utdraget bruker minimumsversjonen fra kunngjøringen.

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

Evalueringstrinnet krever en innsjekket `evals/azure.eval.yaml`, en tjenestereferanse i `azure.yaml`, gjennomgåtte testressurser uten hemmeligheter og pipeline-tilgang til refererte datasett, evaluatorer og modelldistribusjoner. Konfigurer `quality` evalueringen før du aktiverer dette trinnet; utelat både trinnet og installasjonen av evalueringer hvis prosjektet ikke bruker dette. En fullført kjøring alene er ikke en kvalitetsgrense: Dette eksempelet krever at minst 90 % av alle testtilfellene består.

Bruk et eget AZD-miljø og nødvendige godkjenninger for hvert trinn. Samtidighetsgruppen serialiserer bare denne arbeidsflyten, ikke andre verktøy eller repositorier som oppdaterer den samme agenten. Gi pipeline-identiteten nødvendige ressurs- og Foundry-tillatelser, og lagre nødvendige legitimasjoner for kjøretid som hemmeligheter, ikke i innsjekket konfigurasjon. Se [den fullstendige Foundry-veiledningen for CI/og CD](https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli) for leverandørspesifikke krav.

**4. Kontroller at det fungerer**

```bash
# Push a change to trigger the pipeline
git commit -am "Trigger pipeline" --allow-empty
git push
```

Åpne fanen **Actions** i GitHub-repositoriet ditt, og følg kjøringen av arbeidsflyten `azd provision` og `azd deploy` automatisk.

> **Hvorfor fødererte legitimasjoner er viktige:** Eldre pipelines lagret en klienthemmelighet i GitHub. OIDC-fødererte legitimasjoner fjerner denne hemmeligheten helt – GitHub ber om et kortvarig token ved kjøretid, noe som både er sikrere og ikke trenger å roteres eller risikerer å lekke. Dette er standardoppsettet `azd pipeline config` konfigurerer.

> **Hemmeligheter kontra variabler:** ikke-sensitive identifikatorer (`AZURE_CLIENT_ID`osv.) legges i repositoriets **variabler**. Hvis appen faktisk trenger en hemmelighet ved bygging, legger du den til som en GitHub- **hemmelighet** og refererer til den med `${{ secrets.NAME }}`– men foretrekk Key Vault og administrert identitet ved kjøretid (se [kapittel 3](../chapter-03-configuration/authsecurity.md)).

**Produksjonsarbeidsflyt med pipeline config:**

```bash
# 1. Set up production environment
azd env new production
azd env set AZURE_OPENAI_CAPACITY 100

# 2. Configure the pipeline
azd pipeline config --provider github

# 3. Review the generated trigger, provisioning/deployment steps, and approvals
```

#### Trinn for trinn: Azure DevOps Pipelines

Foretrekker du Azure DevOps fremfor GitHub Actions? azd støtter det innebygd med `azdo` leverandøren. Flyten er nesten identisk – azd genererer pipeline-filen, oppretter en tjenestetilkobling og setter opp autentisering.

**1. Kontroller at du har et Azure DevOps-prosjekt**

Du trenger en organisasjon og et prosjekt på `https://dev.azure.com/<your-org>`. Generer et personlig tilgangstoken (PAT) med omfangene **Build (Read & execute)**, **Code (Read & write)**, og **Service Connections (Read, query & manage)** – azd ber deg om det.

**2. Konfigurer pipelinen**

```bash
azd pipeline config --provider azdo
```

azd vil:
- Be om Azure DevOps-organisasjonen og prosjektet ditt
- Opprette (eller gjenbruke) en **tjenestetilkobling** til Azure ved hjelp av en tjenestekontohaver
- Konfigurere **føderering av arbeidslastidentitet (OIDC)** slik at ingen klienthemmelighet lagres
- Konfigurere en pipeline-definisjon (vanligvis `.azdo/pipelines/azure-dev.yml`) fra prosjektets pipeline-mal

**3. Gå gjennom den genererte pipelinen**

Bruk den genererte pipelinen for prosjektet, inkludert dens **Azure-tjenestetilkobling og AZD-autentiseringstrinn**. Den offisielle [veiledningen for Azure Pipelines-oppsett](https://learn.microsoft.com/azure/developer/azure-developer-cli/pipeline-azure-pipelines) viser installasjonsutdraget nedenfor; dette er **bare installasjon**, ikke en kjørbar, autentisert distribusjonsarbeidsflyt:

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

Installer AZD-utvidelsen for Azure DevOps hvis denne oppgaven ikke er tilgjengelig i organisasjonen din. For Foundry-jobber må du kontrollere at AZD er versjon 1.37.0 eller nyere og installere `microsoft.foundry` på runneren, samt `azure.ai.evaluations` når evalueringer er nødvendige. Ikke kopier frittstående `azd provision`/`azd deploy` skalltrinn uten autentisering: Det at en tjenestetilkobling er konfigurert, logger ikke automatisk alle prosesser på i AZD. Følg OIDC-påloggingen og den autoriserte oppgavekonteksten i den genererte malen, og oppgi det valgte miljøet,/abonnementet og/plasseringen.

**4. Hvor variablene kommer fra**

azd lagrer miljøverdiene (`AZURE_ENV_NAME`, `AZURE_LOCATION`, `AZURE_SUBSCRIPTION_ID`) som en **variabelgruppe** i Azure DevOps, slik at pipelinen kan lese dem. Du kan vise og redigere dem under **Pipelines → Library**.

> **Samme OIDC-fordel som med GitHub:** Azure DevOps- `azdo` leverandøren konfigurerer også føderering av arbeidslastidentitet som standard, så ingen klienthemmelighet lagres i tjenestetilkoblingen – Azure DevOps utveksler et kortvarig token ved kjøretid. Send bare med `--auth-type client-credentials` hvis organisasjonen din ennå ikke kan bruke OIDC.

**5. Kjør den**

```bash
git commit -am "Add Azure DevOps pipeline" --allow-empty
git push
```

Åpne **Pipelines** i Azure DevOps for å følge med på `azd provision` og `azd deploy` kjøringen.

### Legge til komponenter med `azd add`

Legg til Azure-tjenester trinnvis i et eksisterende prosjekt:

```bash
# Add a new service component interactively
azd add
```

Dette er spesielt nyttig for å utvide KI-applikasjoner i produksjon – for eksempel ved å legge til en vektorsøketjeneste, et nytt agentendepunkt eller en overvåkingskomponent i en eksisterende distribusjon.

## Flere ressurser

- **Azure Well-Architected Framework**: [Veiledning for KI-arbeidsbelastninger](https://learn.microsoft.com/azure/well-architected/ai/)
- **Microsoft Foundry-dokumentasjon**: [Offisiell dokumentasjon](https://learn.microsoft.com/azure/ai-studio/)
- **Fellesskapsmaler**: [Azure Samples](https://github.com/Azure-Samples)
- **Discord-fellesskapet**: [#Azure-kanalen](https://discord.gg/microsoft-azure)
- **Agent Skills for Azure**: [microsoft/github-copilot-for-azure på skills.sh](https://skills.sh/microsoft/github-copilot-for-azure) - Gjenbrukbare agentferdigheter for Azure KI, Foundry, distribusjon, kostnadsoptimalisering og diagnostikk. Installer i redigeringsprogrammet ditt:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

**Kapittelnavigasjon:**
- **📚 Kursoversikt**: [AZD for nybegynnere](../../README.md)
- **📖 Gjeldende kapittel**: Kapittel 8 – Mønstre for produksjon og virksomheter
- **⬅️ Forrige kapittel**: [Kapittel 7: Feilsøking](../chapter-07-troubleshooting/debugging.md)
- **⬅️ Også relatert**: [AI-verksted](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 Kurset er fullført**: [AZD for nybegynnere](../../README.md)

**Husk**: AI-arbeidsbelastninger i produksjon krever nøye planlegging, overvåking og kontinuerlig optimalisering. Begynn med disse mønstrene, og tilpass dem til dine spesifikke behov.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->