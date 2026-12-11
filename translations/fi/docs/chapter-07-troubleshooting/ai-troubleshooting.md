# Tekoälyratkaisujen vianmääritysopas

**Luvun navigointi:**
- **📚 Kurssin etusivu**: [AZD aloittelijoille](../../README.md)
- **📖 Nykyinen luku**: Luku 7 – Vianmääritys ja virheenkorjaus
- **⬅️ Edellinen**: [Virheenkorjausopas](debugging.md)
- **➡️ Seuraava luku**: [Luku 8: Tuotanto- ja yrityskäytännöt](../chapter-08-production/production-ai-practices.md)
- **🤖 Aiheeseen liittyvää**: [Luku 2: Tekoäly ensin -kehitys](../chapter-02-ai-development/microsoft-foundry-integration.md)

Tässä kattavassa vianmääritysoppaassa käsitellään yleisiä ongelmia, joita ilmenee tekoälyratkaisuja AZD:llä käyttöönotettaessa, ja annetaan Azure AI -palveluihin liittyviä ratkaisuja ja virheenkorjaustekniikoita.

> **Rajaus:** Komentojen resurssienimet ovat esimerkkejä. Korvaa ne ja valitse oikea tilaus. Bicep-lohkot ovat olemassa olevaan malliin yhdistettäviä katkelmia, eivät itsenäisiä käyttöönottoja. Python-katkelmat edellyttävät mainittuja SDK:ita ja sovelluksen määrityksiä. Tätä tarkistusta varten ei tehty reaaliaikaista Azure-käyttöönottoa.

## Sisällysluettelo

- [Microsoft Foundry -mallipalvelun ongelmat](#microsoft-foundry-models-service-issues)
- [Azure AI Searchin ongelmat](#azure-ai-search-problems)
- [Container Apps -käyttöönoton ongelmat](#container-apps-deployment-issues)
- [Todennus- ja käyttöoikeusvirheet](#authentication-and-permission-errors)
- [Mallin käyttöönoton epäonnistumiset](#model-deployment-failures)
- [Suorituskyky- ja skaalausongelmat](#performance-and-scaling-issues)
- [Kustannusten ja kiintiöiden hallinta](#cost-and-quota-management)
- [Virheenkorjaustyökalut ja -tekniikat](#debugging-tools-and-techniques)

## Microsoft Foundry -mallipalvelun ongelmat

### Ongelma: OpenAI-palvelu ei ole käytettävissä alueella

**Oireet:**
```
Error: The requested resource type is not available in the location 'westus'
```

**Syyt:**
- Microsoft Foundry -mallit eivät ole käytettävissä valitulla alueella
- Kiintiö on käytetty loppuun ensisijaisilla alueilla
- Alueelliset kapasiteettirajoitukset

**Ratkaisut:**

1. **Tarkista alueiden saatavuus:**
```bash
# Inspect model/deployment-type offerings in a candidate region
az cognitiveservices model list --location eastus2 --output json
# Availability in the catalog does not guarantee quota or physical capacity.
```

2. **Päivitä AZD-määritys:**
```bash
# For a new environment: choose a supported region with available quota
azd env set AZURE_LOCATION eastus2
# Templates with a separate model-location parameter must wire that value
# through infra/main.parameters.json as documented by the template.
```

3. **Käytä vaihtoehtoisia alueita:**
```bicep
// infra/main.bicep - Explicit location selection, NOT automatic fallback
@allowed([
  'eastus2'
  'francecentral'
  'canadaeast'
  'swedencentral'
])
param openAiLocation string = 'eastus2'
```

### Ongelma: Mallin käyttöönoton kiintiö ylitetty

**Oireet:**
```
Error: Deployment failed due to insufficient quota
```

**Ratkaisut:**

1. **Tarkista nykyinen kiintiö:**
```bash
# Check quota usage
az cognitiveservices usage list \
  --location eastus2 --output table
```

2. **Pyydä kiintiön korotusta:**
Käytä Foundry-portaalin kiintiönhallinnan työnkulkua kyseiselle tilaukselle, alueelle, mallille ja käyttöönottotyypille. Katso [virallinen kiintiöohje](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/quota). Virtuaalikoneiden kiintiöpyyntö ei kasvata mallikiintiötä.

3. **Optimoi mallin kapasiteetti:**
```bicep
// Reduce initial capacity
resource deployment 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAi // Existing account resource declared in your template
  name: 'chat-model'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'gpt-4.1-mini'
      version: '2025-04-14'
    }
  }
  sku: {
    name: 'GlobalStandard' // Verify this model/version/type in the target region
    capacity: 1  // Capacity units are model/deployment-type specific
  }
}
```

### Ongelma: Virheellinen API-versio

**Oireet:**
```
Error: The API version '2023-05-15' is not available for OpenAI
```

**Ratkaisut:**

1. **Käytä tuettua API-versiota:**
```python
# Stable dated Azure OpenAI data-plane API, where supported by your feature
AZURE_OPENAI_API_VERSION = "2024-10-21"
```

2. **Tarkista API-version yhteensopivuus:**
Katso [Azure OpenAI API:n elinkaaren viite](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle). ARM-resurssintarjoajan API-versiot eivät **luettele** päättelykäyttöliittymän/datatasotason API-versioita. Uudet v1-asiakasohjelmat käyttävät versiota `/openai/v1/` ilman päivämäärällä varustettua `api-version`; älä sekoita näitä kahta asiakasohjelman määritystä.

## Azure AI Searchin ongelmat

### Ongelma: Search-palvelun hinnoittelutaso ei riitä

**Oireet:**
```
Error: Semantic search requires Basic tier or higher
```

**Ratkaisut:**

1. **Käytä tuettua hinnoittelutasoa:**

Semanttinen järjestys edellyttää Basic-tasoa tai sitä korkeampaa. Siirtyminen Free-tasolta/Basic-tasolle tai toiseen tasoon saattaa edellyttää uuden hakupalvelun luomista ja indeksien uudelleenrakentamista. SKU:n muokkaaminen ei takaa päivitystä paikan päällä.
```bicep
// infra/main.bicep - Use Basic tier
resource searchService 'Microsoft.Search/searchServices@2023-11-01' = {
  name: searchServiceName
  location: location
  location: location
  sku: {
    name: 'basic'  // Minimum for semantic search
  }
  properties: {
    replicaCount: 1
    partitionCount: 1
    hostingMode: 'default'
    semanticSearch: 'standard'
  }
}
```

2. **Poista semanttinen haku käytöstä (Kehitys):**
```bicep
// For development environments
resource searchService 'Microsoft.Search/searchServices@2023-11-01' = {
  name: searchServiceName
  sku: {
    name: 'free'
  }
  properties: {
    semanticSearch: 'disabled'
  }
}
```

### Ongelma: Indeksin luominen epäonnistuu

**Oireet:**
```
Error: Cannot create index, insufficient permissions
```

**Ratkaisut:**

1. **Varmista Search-palvelun avaimet:**
```bash
# Get search service admin key
az search admin-key show \
  --service-name YOUR_SEARCH_SERVICE \
  --resource-group YOUR_RG
```

2. **Tarkista indeksin skeema:**
```python
# Validate index schema
from azure.search.documents.indexes import SearchIndexClient
from azure.search.documents.indexes.models import SearchIndex

def validate_index_schema(index_definition):
    """Validate index schema before creation."""
    # These are this application's requirements, not universal Search fields.
    required_fields = ['id', 'content']
    field_names = [field.name for field in index_definition.fields]
    
    for required in required_fields:
        if required not in field_names:
            raise ValueError(f"Missing required field: {required}")
```

3. **Käytä hallittua identiteettiä:**
```bicep
// Grant index-definition management permissions to the managed identity.
// Search Index Data Contributor manages documents, not index definitions.
resource searchContributor 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  scope: searchService
  name: guid(searchService.id, containerApp.id, 'Search Service Contributor')
  properties: {
    principalId: containerApp.identity.principalId
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '7ca78c08-252a-4471-8644-bb5ff32d4ba0')
    principalType: 'ServicePrincipal'
  }
}
```

## Container Apps -käyttöönoton ongelmat

### Ongelma: Säilön koonti epäonnistuu

**Oireet:**
```
Error: Failed to build container image
```

**Ratkaisut:**

1. **Tarkista Dockerfile-syntaksi:**
```dockerfile
# Dockerfile - Python AI app example
FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first for better caching
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

2. **Vahvista riippuvuudet:**
```txt
# Dependency names for these snippets. Resolve supported versions in your
# project's environment, test together, then commit a lock/pinned requirements file.
fastapi
uvicorn
openai
azure-identity
azure-keyvault-secrets
azure-search-documents
azure-cosmos
```

3. **Lisää kuntotarkistus:**
```python
# main.py - Add health check endpoint
from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
```

### Ongelma: Container App ei käynnisty

**Oireet:**
```
Error: Container failed to start within timeout period
```

**Ratkaisut:**

1. **Pidennä käynnistymisen aikakatkaisua:**
```bicep
resource containerApp 'Microsoft.App/containerApps@2024-03-01' = {
  properties: {
    template: {
      containers: [
        {
          name: 'main'
          image: containerImage
          resources: {
            cpu: json('0.5')
            memory: '1Gi'
          }
          probes: [
            {
              type: 'Startup'
              httpGet: {
                path: '/health'
                port: 8000
              }
              initialDelaySeconds: 30
              periodSeconds: 10
              timeoutSeconds: 5
              failureThreshold: 10  // Allow more time for AI models to load
            }
          ]
        }
      ]
    }
  }
}
```

2. **Optimoi mallin lataaminen:**
```python
# Lazy load models to reduce startup time
# Illustrative skeleton: implement _initialize_client and synchronize concurrent
# initialization before using this pattern in an application.
import asyncio
from contextlib import asynccontextmanager
from fastapi import FastAPI

class ModelManager:
    def __init__(self):
        self._client = None
        
    async def get_client(self):
        if self._client is None:
            self._client = await self._initialize_client()
        return self._client
        
    async def _initialize_client(self):
        # Initialize AI client here
        pass

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    app.state.model_manager = ModelManager()
    yield
    # Shutdown
    pass

app = FastAPI(lifespan=lifespan)
```

## Todennus- ja käyttöoikeusvirheet

### Ongelma: Hallitun identiteetin käyttö estetty

**Oireet:**
```
Error: Authentication failed for Microsoft Foundry Models Service
```

**Ratkaisut:**

1. **Varmista roolimäärittelyt:**
```bash
# Check current role assignments
az role assignment list \
  --assignee YOUR_MANAGED_IDENTITY_ID \
  --scope /subscriptions/YOUR_SUBSCRIPTION/resourceGroups/YOUR_RG
```

2. **Määritä tarvittavat roolit:**
```bicep
// Required role assignments for AI services
var cognitiveServicesOpenAIUserRole = subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '5e0bd9bd-7b93-4f28-af87-19fc36ad61bd')
var searchIndexDataContributorRole = subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '8ebe5a00-799e-43f5-93ac-243d3dce84a7')

resource openAiRoleAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  scope: openAi
  name: guid(openAi.id, containerApp.id, cognitiveServicesOpenAIUserRole)
  properties: {
    principalId: containerApp.identity.principalId
    roleDefinitionId: cognitiveServicesOpenAIUserRole
    principalType: 'ServicePrincipal'
  }
}
```

3. **Testaa todennus:**
```python
# Test managed identity authentication
from azure.identity import DefaultAzureCredential
from azure.core.exceptions import ClientAuthenticationError

def test_authentication():
    try:
        with DefaultAzureCredential() as credential:
            token = credential.get_token("https://cognitiveservices.azure.com/.default")
            print(f"Token acquired; expires at Unix time {token.expires_on}")
    except ClientAuthenticationError as e:
        print(f"Authentication failed: {e}")

test_authentication()
```

Tunnuksen hankkiminen todistaa todennuksen mutta ei sitä, että käyttäjällä on oikeus kutsua mallia. Testaa aiottu toiminto erikseen. Paikallisesti `DefaultAzureCredential` voi käyttää kehittäjän tunnistetietoja; varmista Azuressa, että käytössä on aiottu hallittu identiteetti.

### Ongelma: Key Vaultin käyttö estetty

**Oireet:**
```
Error: The user, group or application does not have secrets get permission
```

**Ratkaisut:**

1. **Myönnä Key Vault -käyttöoikeudet:**

Käytä seuraavaa käyttöoikeuskäytäntökatkelmaa vain holvissa, jossa on käytössä `enableRbacAuthorization: false`. Käytä vaihtoehtoa 2 RBAC-yhteensopivalle holville; käyttöoikeuskäytännön lisääminen ei myönnä datatason käyttöoikeutta RBAC-tilassa.
```bicep
resource keyVaultAccessPolicy 'Microsoft.KeyVault/vaults/accessPolicies@2023-07-01' = {
  parent: keyVault
  name: 'add'
  properties: {
    accessPolicies: [
      {
        tenantId: subscription().tenantId
        objectId: containerApp.identity.principalId
        permissions: {
          secrets: ['get', 'list']
        }
      }
    ]
  }
}
```

2. **Käytä RBAC:ia käyttöoikeuskäytäntöjen sijaan:**

Holvissa on oltava käytössä `enableRbacAuthorization: true`; käyttöoikeusmallin vaihtaminen edellyttää olemassa olevien käyttöoikeuksien suunniteltua siirtoa.
```bicep
resource keyVaultSecretsUserRole 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  scope: keyVault
  name: guid(keyVault.id, containerApp.id, 'Key Vault Secrets User')
  properties: {
    principalId: containerApp.identity.principalId
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '4633458b-17de-408a-b874-0445c86b69e6')
    principalType: 'ServicePrincipal'
  }
}
```

## Mallin käyttöönoton epäonnistumiset

### Ongelma: Malliversio ei ole käytettävissä

**Oireet:**
```
Error: Model version 'gpt-4-32k' is not available
```

**Ratkaisut:**

1. **Tarkista käytettävissä olevat mallit:**
```bash
# List available models
az cognitiveservices account list-models \
  --name YOUR_OPENAI_RESOURCE \
  --resource-group YOUR_RG \
  --query "[].{name:name, version:version}" \
  --output table
```

2. **Valitse käytettävissä oleva malli suoraan:**
```bicep
// Example model selection; verify version and deployment type in the catalog.
@description('Primary model configuration')
param primaryModel object = {
  name: 'gpt-4.1-mini'
  version: '2025-04-14'
}

// Bicep does not catch provisioning failures and retry a fallback model.
resource primaryDeployment 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAi
  name: 'chat-model'
  properties: {
    model: {
      format: 'OpenAI'
      name: primaryModel.name
      version: primaryModel.version
    }
  }
  sku: {
    name: 'GlobalStandard'
    capacity: 10
  }
}
```

3. **Vahvista malli ennen käyttöönottoa:**
```bash
# Management-plane catalog for the actual account
az cognitiveservices account list-models \
  --name YOUR_OPENAI_RESOURCE --resource-group YOUR_RG --output json
# Inspect model/version and supported SKUs; check regional quota separately.
```

## Suorituskyky- ja skaalausongelmat

### Ongelma: Vastaukset viipyvät pitkään

**Oireet:**
- Vastausajat > 30 sekuntia
- Aikakatkaisuvirheet
- Huono käyttökokemus

**Ratkaisut:**

1. **Toteuta pyyntöjen aikakatkaisut:**
```python
# Configure proper timeouts
import httpx

client = httpx.AsyncClient(
    timeout=httpx.Timeout(
        connect=5.0,
        read=30.0,
        write=10.0,
        pool=10.0
    )
)
```

2. **Lisää vastausten välimuistitus:**
```python
# Redis cache for responses
import redis.asyncio as redis
import json

class ResponseCache:
    def __init__(self, redis_url: str):
        self.redis = redis.from_url(redis_url)
        
    async def get_cached_response(self, query_hash: str) -> str | None:
        """Get cached response if available."""
        cached = await self.redis.get(f"ai_response:{query_hash}")
        return cached.decode() if cached else None
        
    async def cache_response(self, query_hash: str, response: str, ttl: int = 3600):
        """Cache AI response with TTL."""
        await self.redis.setex(f"ai_response:{query_hash}", ttl, response)
```

3. **Määritä automaattinen skaalaus:**
```bicep
resource containerApp 'Microsoft.App/containerApps@2024-03-01' = {
  properties: {
    template: {
      scale: {
        minReplicas: 2
        maxReplicas: 20
        rules: [
          {
            name: 'http-requests'
            http: {
              metadata: {
                concurrentRequests: '5'  // Scale aggressively for AI workloads
              }
            }
          }
          {
            name: 'cpu-utilization'
            custom: {
              type: 'cpu'
              metadata: {
                type: 'Utilization'
                value: '60'  // Lower threshold for AI apps
              }
            }
          }
        ]
      }
    }
  }
}
```

### Ongelma: Muisti loppuu

**Oireet:**
```
Error: Container killed due to memory limit exceeded
```

**Ratkaisut:**

1. **Kasvata muistin varausta:**
```bicep
resource containerApp 'Microsoft.App/containerApps@2024-03-01' = {
  properties: {
    template: {
      containers: [
        {
          name: 'main'
          resources: {
            cpu: json('1.0')
            memory: '2Gi'  // Increase for AI workloads
          }
        }
      ]
    }
  }
}
```

2. **Optimoi muistin käyttö:**
```python
# Memory-efficient model handling
import gc
import psutil

class MemoryOptimizedAI:
    def __init__(self):
        self.max_memory_percent = 80
        
    async def _process_ai_request(self, request):
        raise NotImplementedError("Supply the application's AI operation")

    async def process_request(self, request):
        """Process request with memory monitoring."""
        # Check memory usage before processing
        memory_percent = psutil.virtual_memory().percent
        if memory_percent > self.max_memory_percent:
            gc.collect()  # Force garbage collection
            
        result = await self._process_ai_request(request)
        
        # Clean up after processing
        gc.collect()
        return result
```

## Kustannusten ja kiintiöiden hallinta

### Ongelma: Odottamattoman suuret kustannukset

**Oireet:**
- Azure-lasku on odotettua suurempi
- Tunnusten käyttö ylittää arviot
- Budjettihälytykset laukeavat

**Ratkaisut:**

1. **Ota kustannusten hallintakeinot käyttöön:**
```python
# Token usage tracking
class TokenTracker:
    def __init__(self, monthly_limit: int = 100000):
        self.monthly_limit = monthly_limit
        self.current_usage = 0
        
    async def track_usage(self, prompt_tokens: int, completion_tokens: int):
        """Track token usage with limits."""
        total_tokens = prompt_tokens + completion_tokens
        self.current_usage += total_tokens
        
        if self.current_usage > self.monthly_limit:
            raise Exception("Monthly token limit exceeded")
            
        return total_tokens
```

Tämä muistissa oleva laskuri on havainnollistava esimerkki, ei kuukausittainen kulutuksen hallintakeino: se nollautuu uudelleenkäynnistyksen yhteydessä, ei ole jaettu replikoiden kesken ja tarkistaa käytön vasta kutsun jälkeen. Todellinen raja edellyttää pysyvää kirjanpitoa, samanaikaisuuden huomioivia varauksia ennen pyyntöjä ja kuukausittaista nollauskäytäntöä. Säilön muistimittareissa on myös huomioitava cgroup-rajoitukset; `psutil.virtual_memory()` ei ole luotettava tapa mitata säilön rajaa, eikä roskienkeruu aseta muistirajaa.

2. **Määritä kustannushälytykset:**
```bicep
resource budgetAlert 'Microsoft.Consumption/budgets@2023-05-01' = {
  name: 'ai-workload-budget'
  properties: {
    timePeriod: {
      startDate: budgetStartDate // Parameter: first day of a supported budget period
      endDate: budgetEndDate     // Parameter: a future date
    }
    timeGrain: 'Monthly'
    amount: 500  // Notification threshold in the subscription's billing currency
    category: 'Cost'
    notifications: {
      Actual_GreaterThan_80_Percent: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 80
        thresholdType: 'Actual'
        contactEmails: ['admin@company.com']
        contactRoles: ['Owner']
      }
    }
  }
}
```

Määritä `budgetStartDate` ja `budgetEndDate` mallissasi. Budjetit lähettävät ilmoituksia; ne eivät pysäytä resursseja eivätkä aseta kiinteää kulutusrajaa.

3. **Optimoi mallin valinta:**
```python
# Cost-aware model selection
MODEL_COST_TIERS = {
  'gpt-4.1-mini': 'low',
  'gpt-4.1': 'high'
}

def select_model_by_cost(complexity: str, budget_remaining: float) -> str:
    """Select model based on complexity and budget."""
    if complexity == 'simple' or budget_remaining < 10:
        return 'gpt-4.1-mini'
    else:
        return 'gpt-4.1'
```

## Virheenkorjaustyökalut ja -tekniikat

### AZD:n virheenkorjauskomennot

```bash
# Enable verbose logging
azd up --debug

# Check deployment status
azd show

# View application logs (opens monitoring dashboard)
azd monitor --logs

# View live metrics
azd monitor --live

# Check environment variables
azd env get-values
```

### AZD:n AI-laajennuksen diagnostiikkakomennot

Jos otit agentteja käyttöön komennolla `azd ai agent init`, nämä lisätyökalut ovat käytettävissä:

```bash
# Install the GA Foundry bundle (requires azd >= 1.37.0)
azd ext install microsoft.foundry

# Check project storage permissions and agent configuration
azd ai agent doctor

# Inspect the deployed endpoint
azd ai agent endpoint show

# Stream hosted-agent logs
azd ai agent monitor --follow

# Use the MCP server to let AI tools query project state
azd mcp start

# Generate infrastructure files for review and audit
azd infra generate
```

> **Vinkki:** Käytä komentoa `azd infra generate` kirjoittaaksesi IaC:n levylle, jotta voit tarkastaa tarkasti, mitkä resurssit otettiin käyttöön. Tämä on erittäin hyödyllistä resurssimääritysten ongelmien virheenkorjauksessa. Lisätietoja on ohjeessa [AZD AI CLI -viite](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) .

**Yleisesti saatavilla olevan työnkulun diagnostiikka (2026-11-09):** Varmista, että `azd version` versio on vähintään 1.37.0, ja tarkasta `azd ext list --installed`. Päivitä ensin ydin-CLI komennolla `azd update` tai sen asennusohjelmalla ja päivitä sitten paketti komennolla `azd ext upgrade microsoft.foundry`. Paikallisten ongelmien selvittämiseksi tarkista käytössä olevat uv ja Python 3.13+ perusesimerkkiä varten, `PYTHONNOUSERSITE: "1"` sen palvelumäärityksessä sekä komennon `DefaultAzureCredential`käyttämät Azure-tunnistetiedot. Pidä `azd ai agent run` käynnissä, kun suoritat komennon `--local` projektihakemiston toisesta päätelaitteesta.

Käyttöönoton onnistuminen ei todista, että kehittäjällä on datatason käyttöoikeudet. Tarkista RBAC-varoitukset ja [isännöityjen agenttien käyttöoikeusmatriisi](https://learn.microsoft.com/azure/foundry/agents/concepts/hosted-agent-permissions). Aikakatkaisu ei todista käyttöönoton epäonnistumista: tarkista yritetty versio ja lokit ennen uudelleenyritystä. Aiempi agenttien beta.23 paransi näitä varoituksia ja A2A-tulostetta; näistä historiallisista korjauksista kerrotaan [julkaisutiedoissa](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes), eikä kyseisen beetaversion asentaminen ole edellytys.

Jos `azd ai eval` ei ole käytettävissä, asenna `azure.ai.evaluations` erikseen; GA-paketti ei sisällä sitä. Jos vanhemman opetusohjelman agenttien arviointikomento näyttää vain siirto-ohjeet, käytä erillistä `azd ai eval` työnkulkua. Optimoinnin komento `--config` ei enää hyväksy vanhoja arviointitiedostoja. Katso [arvioinnin siirto-ohjeet](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) ja [optimoinnin siirto-ohjeet](../chapter-08-production/production-ai-practices.md#optimization-configuration-migration).

### Sovelluksen virheenkorjaus

1. **Rakenteinen lokikirjaus:**
```python
import logging
import json

# Configure structured logging for AI applications
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)

def log_ai_request(model: str, tokens: int, latency: float, success: bool):
    """Log AI request details."""
    logger.info(json.dumps({
        'event': 'ai_request',
        'model': model,
        'tokens': tokens,
        'latency_ms': latency,
        'success': success
    }))
```

2. **Kuntotarkistuksen päätepisteet:**
```python
# Integration fragment: add to an existing FastAPI app, protect this diagnostic
# endpoint, and configure AZURE_SEARCH_ENDPOINT. This tests Search index-list
# authorization, not Azure OpenAI inference.
import os
from azure.identity.aio import DefaultAzureCredential
from azure.search.documents.indexes.aio import SearchIndexClient
from fastapi import Response

@app.get("/debug/health")
async def detailed_health_check(response: Response):
    """Comprehensive health check for debugging."""
    checks = {}
    
    # Check Search service
    try:
        async with DefaultAzureCredential() as credential:
            async with SearchIndexClient(
                endpoint=os.environ['AZURE_SEARCH_ENDPOINT'],
                credential=credential
            ) as search_client:
                # AsyncItemPaged is iterated asynchronously, not awaited as a list.
                async for _ in search_client.list_index_names():
                    break
        checks['search'] = {'status': 'healthy'}
    except Exception:
        response.status_code = 503
        checks['search'] = {'status': 'unhealthy'}
    
    return checks
```

3. **Suorituskyvyn seuranta:**
```python
import time
from functools import wraps

def monitor_performance(func):
    """Decorator to monitor function performance."""
    @wraps(func)
    async def wrapper(*args, **kwargs):
        start_time = time.time()
        try:
            result = await func(*args, **kwargs)
            success = True
        except Exception as e:
            result = None
            success = False
            raise
        finally:
            end_time = time.time()
            latency = (end_time - start_time) * 1000
            
            logger.info(json.dumps({
                'function': func.__name__,
                'latency_ms': latency,
                'success': success
            }))
        
        return result
    return wrapper
```

## Yleiset virhekoodit ja ratkaisut

| Virhekoodi | Kuvaus | Ratkaisu |
|------------|-------------|----------|
| 401 | Ei valtuutettu | Tarkista API-avaimet ja hallitun identiteetin määritykset |
| 403 | Kielletty | Varmista RBAC-roolimäärittelyt |
| 429 | Nopeusrajoitus saavutettu | Toteuta uudelleenyritys eksponentiaalisella viiveellä |
| 500 | Sisäinen palvelinvirhe | Tarkista mallin käyttöönoton tila ja lokit |
| 503 | Palvelu ei ole käytettävissä | Varmista palvelun kunto ja alueellinen saatavuus |

## Seuraavat vaiheet

1. **Tutustu oppaaseen [Tekoälymallien käyttöönotto-opas](../chapter-02-ai-development/ai-model-deployment.md)** käyttöönoton parhaista käytännöistä
2. **Suorita [Tuotannon tekoälykäytännöt](../chapter-08-production/production-ai-practices.md)** yrityskäyttöön soveltuvia ratkaisuja varten
3. **Liity [Microsoft Foundry Discord -palvelimeen](https://aka.ms/foundry/discord)** saadaksesi yhteisön tukea
4. **Lähetä ongelmia** AZD:n [GitHub-repositorioon](https://github.com/Azure/azure-dev) AZD-kohtaisista ongelmista

## Resurssit

- [Azure OpenAI -kiintiöiden ja pyyntöjen rajoituksen vianmääritys](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/quota)
- [Container Apps -vianmääritys](https://learn.microsoft.com/azure/container-apps/troubleshooting)
- [Azure AI Searchin vianmääritys](https://learn.microsoft.com/azure/search/search-monitor-logs)
- [**Azure-diagnostiikka-agentin taito**](https://skills.sh/microsoft/github-copilot-for-azure/azure-diagnostics) – Asenna Azure-vianmääritystaidot editoriisi: `npx skills add microsoft/github-copilot-for-azure`

---

**Luvun navigointi:**
- **📚 Kurssin etusivu**: [AZD aloittelijoille](../../README.md)
- **📖 Nykyinen luku**: Luku 7 – Vianmääritys ja virheenkorjaus
- **⬅️ Edellinen**: [Virheenkorjausopas](debugging.md)
- **➡️ Seuraava luku**: [Luku 8: Tuotanto- ja yrityskäytännöt](../chapter-08-production/production-ai-practices.md)
- **🤖 Aiheeseen liittyvää**: [Luku 2: Tekoäly ensin -kehitys](../chapter-02-ai-development/microsoft-foundry-integration.md)
- **📖 Viite**: [Azure Developer CLI:n vianmääritys](https://learn.microsoft.com/azure/developer/azure-developer-cli/troubleshoot)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->