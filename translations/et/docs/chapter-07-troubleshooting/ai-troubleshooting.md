# Tehisintellektipõhine tõrkeotsingu juhend

**Peatüki navigeerimine:**
- **📚 Kursuse avaleht**: [AZD algajatele](../../README.md)
- **📖 Praegune peatükk**: Peatükk 7 – tõrkeotsing ja silumine
- **⬅️ Eelmine**: [Silumisjuhend](debugging.md)
- **➡️ Järgmine peatükk**: [Peatükk 8: tootmis- ja ettevõttemustrid](../chapter-08-production/production-ai-practices.md)
- **🤖 Seotud**: [Peatükk 2: tehisintellektikeskne arendus](../chapter-02-ai-development/microsoft-foundry-integration.md)

See põhjalik tõrkeotsingu juhend käsitleb levinud probleeme, mis tekivad tehisintellektilahenduste juurutamisel AZD abil, ning pakub Azure AI teenustele kohandatud lahendusi ja silumisvõtteid.

> **Ulatus:** Käskudes kasutatakse näidisressursside nimesid; asendage need enda omadega ja valige õige tellimus. Bicepi plokid on olemasolevasse malli lisatavad fragmendid, mitte eraldiseisvad juurutused. Pythoni koodinäited eeldavad nimetatud SDK-sid ja rakenduse konfiguratsiooni. Selle ülevaatuse käigus Azure'i tegelikku juurutust ei tehtud.

## Sisukord

- [Microsoft Foundry mudelite teenuse probleemid](#microsoft-foundry-models-service-issues)
- [Azure AI Searchi probleemid](#azure-ai-search-problems)
- [Container Appsi juurutamise probleemid](#container-apps-deployment-issues)
- [Autentimise ja õigustega seotud vead](#authentication-and-permission-errors)
- [Mudeli juurutamise tõrked](#model-deployment-failures)
- [Jõudluse ja skaleerimise probleemid](#performance-and-scaling-issues)
- [Kulude ja kvootide haldamine](#cost-and-quota-management)
- [Silumistööriistad ja -võtted](#debugging-tools-and-techniques)

## Microsoft Foundry mudelite teenuse probleemid

### Probleem: OpenAI teenus pole piirkonnas saadaval

**Sümptomid:**
```
Error: The requested resource type is not available in the location 'westus'
```

**Põhjused:**
- Microsoft Foundry mudelid pole valitud piirkonnas saadaval
- Eelistatud piirkondade kvoot on ammendatud
- Piirkondliku läbilaskevõime piirangud

**Lahendused:**

1. **Kontrollige piirkonna saadavust:**
```bash
# Inspect model/deployment-type offerings in a candidate region
az cognitiveservices model list --location eastus2 --output json
# Availability in the catalog does not guarantee quota or physical capacity.
```

2. **Uuendage AZD konfiguratsiooni:**
```bash
# For a new environment: choose a supported region with available quota
azd env set AZURE_LOCATION eastus2
# Templates with a separate model-location parameter must wire that value
# through infra/main.parameters.json as documented by the template.
```

3. **Kasutage alternatiivseid piirkondi:**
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

### Probleem: mudeli juurutamise kvoot on ületatud

**Sümptomid:**
```
Error: Deployment failed due to insufficient quota
```

**Lahendused:**

1. **Kontrollige praegust kvooti:**
```bash
# Check quota usage
az cognitiveservices usage list \
  --location eastus2 --output table
```

2. **Taotlege kvoodi suurendamist:**
Kasutage mõjutatud tellimuse, piirkonna, mudeli ja juurutustüübi jaoks Foundry portaali kvoodihalduse töövoogu. Vt [ametlikke kvoodijuhiseid](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/quota). Virtuaalmasina kvoodi taotlus mudeli kvooti ei suurenda.

3. **Optimeerige mudeli läbilaskevõimet:**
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

### Probleem: API versioon pole kehtiv

**Sümptomid:**
```
Error: The API version '2023-05-15' is not available for OpenAI
```

**Lahendused:**

1. **Kasutage toetatud API versiooni:**
```python
# Stable dated Azure OpenAI data-plane API, where supported by your feature
AZURE_OPENAI_API_VERSION = "2024-10-21"
```

2. **Kontrollige API versioonide ühilduvust:**
Vaadake [Azure OpenAI API elutsükli viidet](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle). ARM-i ressursipakkuja API versioonid **ei** loetle järeldamise andmetasandi API versioone. Uued v1-kliendid kasutavad/Uued v1-kliendid kasutavad `/openai/v1/` kuupäevaga versioonita `api-version`; ärge segage neid kahte kliendikonfiguratsiooni.

## Azure AI Searchi probleemid

### Probleem: Searchi teenuse hinnatase pole piisav

**Sümptomid:**
```
Error: Semantic search requires Basic tier or higher
```

**Lahendused:**

1. **Kasutage toetatud hinnataset:**

Semantiline järjestaja nõuab vähemalt Basicu taset. Üleminek Free-tasemelt/Basicu või mõne muu taseme peale võib nõuda uue Searchi teenuse loomist ja registrite uuesti koostamist; SKU muutmine ei taga kohapealset uuendamist.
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

2. **Keelake semantiline otsing (Arendus):**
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

### Probleem: registri loomine nurjub

**Sümptomid:**
```
Error: Cannot create index, insufficient permissions
```

**Lahendused:**

1. **Kontrollige Searchi teenuse võtmeid:**
```bash
# Get search service admin key
az search admin-key show \
  --service-name YOUR_SEARCH_SERVICE \
  --resource-group YOUR_RG
```

2. **Kontrollige registri skeemi:**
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

3. **Kasutage hallatavat identiteeti:**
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

## Container Appsi juurutamise probleemid

### Probleem: konteineri koostamine nurjub

**Sümptomid:**
```
Error: Failed to build container image
```

**Lahendused:**

1. **Kontrollige Dockerfile'i süntaksit:**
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

2. **Kontrollige sõltuvusi:**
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

3. **Lisage tervisekontroll:**
```python
# main.py - Add health check endpoint
from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
```

### Probleem: Container App ei käivitu

**Sümptomid:**
```
Error: Container failed to start within timeout period
```

**Lahendused:**

1. **Pikendage käivitumise ajalõppu:**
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

2. **Optimeerige mudeli laadimist:**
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

## Autentimise ja õigustega seotud vead

### Probleem: hallatava identiteedi juurdepääs keelatud

**Sümptomid:**
```
Error: Authentication failed for Microsoft Foundry Models Service
```

**Lahendused:**

1. **Kontrollige rollimääranguid:**
```bash
# Check current role assignments
az role assignment list \
  --assignee YOUR_MANAGED_IDENTITY_ID \
  --scope /subscriptions/YOUR_SUBSCRIPTION/resourceGroups/YOUR_RG
```

2. **Määrake vajalikud rollid:**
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

3. **Testige autentimist:**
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

Tõendi hankimine tõendab autentimist, mitte õigust mudelit kasutada. Testige vajalikku toimingut eraldi. Kohalikult võib `DefaultAzureCredential` kasutada arendaja identimisteavet; Azure'is kontrollige, et valitud oleks õige hallatav identiteet.

### Probleem: Key Vaulti juurdepääs keelatud

**Sümptomid:**
```
Error: The user, group or application does not have secrets get permission
```

**Lahendused:**

1. **Andke Key Vaulti õigused:**

Kasutage järgmist juurdepääsupoliitika fragmenti ainult hoidla puhul, millel on `enableRbacAuthorization: false`. RBAC-iga lubatud hoidla puhul kasutage valikut 2; juurdepääsupoliitika lisamine ei anna RBAC-režiimis andmetasandi juurdepääsu.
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

2. **Kasutage juurdepääsupoliitikate asemel RBAC-i:**

Hoidlal peab olema `enableRbacAuthorization: true`; õiguste mudeli muutmine nõuab olemasoleva juurdepääsu kavandatud üleviimist.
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

## Mudeli juurutamise tõrked

### Probleem: mudeli versioon pole saadaval

**Sümptomid:**
```
Error: Model version 'gpt-4-32k' is not available
```

**Lahendused:**

1. **Kontrollige saadaolevaid mudeleid:**
```bash
# List available models
az cognitiveservices account list-models \
  --name YOUR_OPENAI_RESOURCE \
  --resource-group YOUR_RG \
  --query "[].{name:name, version:version}" \
  --output table
```

2. **Valige selgesõnaliselt saadaolev mudel:**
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

3. **Kontrollige mudelit enne juurutamist:**
```bash
# Management-plane catalog for the actual account
az cognitiveservices account list-models \
  --name YOUR_OPENAI_RESOURCE --resource-group YOUR_RG --output json
# Inspect model/version and supported SKUs; check regional quota separately.
```

## Jõudluse ja skaleerimise probleemid

### Probleem: vastuste suur latentsus

**Sümptomid:**
- Vastuseajad > 30 sekundit
- Ajalõpu vead
- Kehv kasutuskogemus

**Lahendused:**

1. **Rakendage päringute ajalõppe:**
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

2. **Lisage vastuste vahemällu salvestamine:**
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

3. **Seadistage automaatne skaleerimine:**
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

### Probleem: mälu otsalõppimise vead

**Sümptomid:**
```
Error: Container killed due to memory limit exceeded
```

**Lahendused:**

1. **Suurendage mälu eraldust:**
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

2. **Optimeerige mälukasutust:**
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

## Kulude ja kvootide haldamine

### Probleem: ootamatult suured kulud

**Sümptomid:**
- Azure'i arve on oodatust suurem
- Tokenite kasutus ületab hinnanguid
- Eelarvehoiatused käivituvad

**Lahendused:**

1. **Rakendage kulude piiramist:**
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

See mälus hoitav loendur on illustratiivne, mitte kuupõhine kulupiirang: see lähtestub taaskäivitamisel, seda ei jagata koopiate vahel ja kasutust kontrollitakse alles pärast päringut. Tegelik piirang eeldab püsivat arvestust, päringueelseid samaaegseid reserveeringuid ja kuupõhist lähtestamispoliitikat. Konteineri mälumõõdikud peavad arvestama ka cgroupi piiranguid; `psutil.virtual_memory()` ei ole konteineri mälupiirangu usaldusväärne mõõt ning prügikoristus ei jõusta mälupiirangut.

2. **Seadistage kuluhäired:**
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

Deklareerige `budgetStartDate` ja `budgetEndDate` mallis. Eelarved saadavad teavitusi; need ei peata ressursse ega kehtesta kindlat kulupiiri.

3. **Optimeerige mudeli valikut:**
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

## Silumistööriistad ja -võtted

### AZD silumiskäsud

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

### AZD AI laienduse diagnostikakäsud

Kui juurutasite agendid käsuga `azd ai agent init`, on saadaval ka järgmised tööriistad:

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

> **Nõuanne:** Kasutage `azd infra generate` IaC kettale kirjutamiseks, et saaksite täpselt kontrollida, millised ressursid ette valmistati. See on hindamatu abivahend ressursikonfiguratsiooni probleemide silumisel. Lisateavet leiate [AZD AI CLI juhendist](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) . Täpsemat teavet leiate juhendist.

**GA töövoo diagnostika (2026-11-09):** Veenduge, et `azd version` versioon on vähemalt 1.37.0, ja kontrollige `azd ext list --installed`. Uuendage esmalt CLI põhiversioon käsuga `azd update` või selle installiprogrammi abil ning seejärel uuendage komplekti käsuga `azd ext upgrade microsoft.foundry`. Kohalike tõrgete korral kontrollige uv praegust versiooni, põhinäite jaoks Pythoni versiooni 3.13 või uuemat, `PYTHONNOUSERSITE: "1"` selle teenuse konfiguratsioonis ja Azure'i identimisteavet, mida kasutab `DefaultAzureCredential`. Hoidke `azd ai agent run` töös, käivitades samal ajal `--local` projekti kataloogis teisest terminalist.

Eraldamise õnnestumine ei tõenda, et arendajal on andmetasandi juurdepääs. Vaadake üle RBAC-i hoiatused ja [hostitud agendi õiguste maatriks](https://learn.microsoft.com/azure/foundry/agents/concepts/hosted-agent-permissions). Ajalõpp ei tähenda, et juurutamine nurjus: kontrollige enne korduskatset kasutatud versiooni ja logisid. Varasemad agendid beta.23 täiustasid neid hoiatusi ja A2A väljundit; neid ajaloolisi parandusi kirjeldatakse [väljalaskemärkmetes](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes), kuid see ei tähenda, et peate selle beetaversiooni installima.

Kui `azd ai eval` pole saadaval, installige `azure.ai.evaluations` eraldi; GA komplekt seda ei sisalda. Kui vanema õpetuse agendi hindamise käsk kuvab ainult migreerimisjuhiseid, kasutage eraldi `azd ai eval` töövoogu. Optimeerimise `--config` ei toeta enam pärandvormingus hindamisfaile. Vt [hindamise migreerimisjuhiseid](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) ja [optimeerimise migreerimisjuhiseid](../chapter-08-production/production-ai-practices.md#optimization-configuration-migration).

### Rakenduse silumine

1. **Struktureeritud logimine:**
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

2. **Tervisekontrolli lõpp-punktid:**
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

3. **Jõudluse jälgimine:**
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

## Levinud veakoodid ja lahendused

| Veakood | Kirjeldus | Lahendus |
|------------|-------------|----------|
| 401 | Volitamata | Kontrollige API võtmeid ja hallatava identiteedi konfiguratsiooni |
| 403 | Juurdepääs keelatud | Kontrollige RBAC-i rollimääranguid |
| 429 | Päringupiirang ületatud | Rakendage korduskatsete loogika koos eksponentsiaalse ooteajaga |
| 500 | Serveri sisemine tõrge | Kontrollige mudeli juurutamise olekut ja logisid |
| 503 | Teenus pole saadaval | Kontrollige teenuse seisundit ja saadavust piirkonnas |

## Järgmised sammud

1. **Vaadake üle [tehisintellektimudeli juurutamise juhend](../chapter-02-ai-development/ai-model-deployment.md)** juurutamise heade tavade kohta
2. **Tutvuge [tootmiskeskkonna tehisintellekti tavadega](../chapter-08-production/production-ai-practices.md)** ettevõttekeskkonda sobivate lahenduste leidmiseks
3. **Liituge [Microsoft Foundry Discordiga](https://aka.ms/foundry/discord)** kogukonna toe saamiseks
4. **Esitage probleemid** aadressil [AZD GitHubi hoidlas](https://github.com/Azure/azure-dev) AZD-ga seotud probleemide kohta

## Ressursid

- [Azure OpenAI kvoodi ja päringupiirangute tõrkeotsing](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/quota)
- [Container Appsi tõrkeotsing](https://learn.microsoft.com/azure/container-apps/troubleshooting)
- [Azure AI Searchi tõrkeotsing](https://learn.microsoft.com/azure/search/search-monitor-logs)
- [**Azure'i diagnostikaagendi oskus**](https://skills.sh/microsoft/github-copilot-for-azure/azure-diagnostics) – installige Azure'i tõrkeotsinguoskused oma redaktorisse: `npx skills add microsoft/github-copilot-for-azure`

---

**Peatüki navigeerimine:**
- **📚 Kursuse avaleht**: [AZD algajatele](../../README.md)
- **📖 Praegune peatükk**: Peatükk 7 – tõrkeotsing ja silumine
- **⬅️ Eelmine**: [Silumisjuhend](debugging.md)
- **➡️ Järgmine peatükk**: [Peatükk 8: tootmis- ja ettevõttemustrid](../chapter-08-production/production-ai-practices.md)
- **🤖 Seotud**: [Peatükk 2: tehisintellektikeskne arendus](../chapter-02-ai-development/microsoft-foundry-integration.md)
- **📖 Viide**: [Azure Developer CLI tõrkeotsing](https://learn.microsoft.com/azure/developer/azure-developer-cli/troubleshoot)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->