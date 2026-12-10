# AI-నిర్దిష్ట సమస్యల పరిష్కార మార్గదర్శిని

**అధ్యాయ నావిగేషన్:**
- **📚 కోర్సు హోమ్**: [ప్రారంభకుల కోసం AZD](../../README.md)
- **📖 ప్రస్తుత అధ్యాయం**: అధ్యాయం 7 - సమస్యల పరిష్కారం మరియు డీబగ్గింగ్
- **⬅️ మునుపటి**: [డీబగ్గింగ్ మార్గదర్శిని](debugging.md)
- **➡️ తదుపరి అధ్యాయం**: [అధ్యాయం 8: ఉత్పత్తి మరియు ఎంటర్‌ప్రైజ్ నమూనాలు](../chapter-08-production/production-ai-practices.md)
- **🤖 సంబంధిత**: [అధ్యాయం 2: AI-ప్రథమ అభివృద్ధి](../chapter-02-ai-development/microsoft-foundry-integration.md)

ఈ సమగ్ర సమస్యల పరిష్కార మార్గదర్శిని, AZDతో AI పరిష్కారాలను అమలు చేసేటప్పుడు ఎదురయ్యే సాధారణ సమస్యలకు పరిష్కారాలను మరియు Azure AI సేవలకు ప్రత్యేకమైన డీబగ్గింగ్ పద్ధతులను అందిస్తుంది.

> **పరిధి:** కమాండ్లలో ఉదాహరణ వనరు పేర్లు ఉపయోగించబడ్డాయి; వాటిని మీ పేర్లతో మార్చి, సరైన సబ్‌స్క్రిప్షన్‌ను ఎంచుకోండి. Bicep బ్లాక్‌లు ఇప్పటికే ఉన్న టెంప్లేట్‌లో విలీనం చేయాల్సిన భాగాలు, స్వతంత్ర డిప్లాయ్‌మెంట్‌లు కావు. Python స్నిప్పెట్‌లకు పేర్కొన్న SDKలు మరియు అప్లికేషన్ కాన్ఫిగరేషన్ అవసరం. ఈ సమీక్ష కోసం Azureలో ప్రత్యక్ష డిప్లాయ్‌మెంట్ ఏదీ నిర్వహించలేదు.

## విషయ సూచిక

- [Microsoft Foundry Models సేవ సమస్యలు](#microsoft-foundry-models-service-issues)
- [Azure AI Search సమస్యలు](#azure-ai-search-problems)
- [Container Apps డిప్లాయ్‌మెంట్ సమస్యలు](#container-apps-deployment-issues)
- [ప్రామాణీకరణ మరియు అనుమతి లోపాలు](#authentication-and-permission-errors)
- [మోడల్ డిప్లాయ్‌మెంట్ వైఫల్యాలు](#model-deployment-failures)
- [పనితీరు మరియు స్కేలింగ్ సమస్యలు](#performance-and-scaling-issues)
- [ఖర్చు మరియు కోటా నిర్వహణ](#cost-and-quota-management)
- [డీబగ్గింగ్ సాధనాలు మరియు పద్ధతులు](#debugging-tools-and-techniques)

## Microsoft Foundry Models సేవ సమస్యలు

### సమస్య: ఈ ప్రాంతంలో OpenAI సేవ అందుబాటులో లేదు

**లక్షణాలు:**
```
Error: The requested resource type is not available in the location 'westus'
```

**కారణాలు:**
- ఎంచుకున్న ప్రాంతంలో Microsoft Foundry Models అందుబాటులో లేదు
- ప్రాధాన్య ప్రాంతాల్లో కోటా పూర్తిగా వినియోగించబడింది
- ప్రాంతీయ సామర్థ్య పరిమితులు

**పరిష్కారాలు:**

1. **ప్రాంత లభ్యతను తనిఖీ చేయండి:**
```bash
# Inspect model/deployment-type offerings in a candidate region
az cognitiveservices model list --location eastus2 --output json
# Availability in the catalog does not guarantee quota or physical capacity.
```

2. **AZD కాన్ఫిగరేషన్‌ను నవీకరించండి:**
```bash
# For a new environment: choose a supported region with available quota
azd env set AZURE_LOCATION eastus2
# Templates with a separate model-location parameter must wire that value
# through infra/main.parameters.json as documented by the template.
```

3. **ప్రత్యామ్నాయ ప్రాంతాలను ఉపయోగించండి:**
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

### సమస్య: మోడల్ డిప్లాయ్‌మెంట్ కోటా మించిపోయింది

**లక్షణాలు:**
```
Error: Deployment failed due to insufficient quota
```

**పరిష్కారాలు:**

1. **ప్రస్తుత కోటాను తనిఖీ చేయండి:**
```bash
# Check quota usage
az cognitiveservices usage list \
  --location eastus2 --output table
```

2. **కోటా పెంపును అభ్యర్థించండి:**
ప్రభావిత సబ్‌స్క్రిప్షన్, ప్రాంతం, మోడల్ మరియు డిప్లాయ్‌మెంట్ రకం కోసం Foundry పోర్టల్‌లోని కోటా నిర్వహణ విధానాన్ని ఉపయోగించండి. చూడండి [అధికారిక కోటా మార్గదర్శకం](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/quota). VM కోటా అభ్యర్థన మోడల్ కోటాను పెంచదు.

3. **మోడల్ సామర్థ్యాన్ని ఆప్టిమైజ్ చేయండి:**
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

### సమస్య: చెల్లని API వెర్షన్

**లక్షణాలు:**
```
Error: The API version '2023-05-15' is not available for OpenAI
```

**పరిష్కారాలు:**

1. **మద్దతు ఉన్న API వెర్షన్‌ను ఉపయోగించండి:**
```python
# Stable dated Azure OpenAI data-plane API, where supported by your feature
AZURE_OPENAI_API_VERSION = "2024-10-21"
```

2. **API వెర్షన్ అనుకూలతను తనిఖీ చేయండి:**
చూడండి [Azure OpenAI API జీవితచక్ర సూచన](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle)చేయవు **కాదు** ఇన్‌ఫరెన్స్ డేటా-ప్లేన్ API వెర్షన్‌లను జాబితా చేయడం. కొత్త v1 క్లయింట్లు ఉపయోగించేవి/తేదీతో కూడిన `/openai/v1/` లేకుండా `api-version`; ఈ రెండు క్లయింట్ కాన్ఫిగరేషన్‌లను కలిపి ఉపయోగించవద్దు.

## Azure AI Search సమస్యలు

### సమస్య: Search సేవ ధర శ్రేణి సరిపోదు

**లక్షణాలు:**
```
Error: Semantic search requires Basic tier or higher
```

**పరిష్కారాలు:**

1. **మద్దతు ఉన్న ధర శ్రేణిని ఉపయోగించండి:**

సెమాంటిక్ ర్యాంకర్‌కు Basic లేదా అంతకంటే ఎక్కువ స్థాయి అవసరం. Free నుంచి/Basicకు లేదా వేరే శ్రేణికి మారడానికి కొత్త search సేవను సృష్టించి, ఇండెక్స్‌లను మళ్లీ నిర్మించాల్సి రావచ్చు; SKUని సవరించడం ద్వారా అదే సేవలో అప్‌గ్రేడ్ అవుతుందని హామీ లేదు.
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

2. **సెమాంటిక్ సెర్చ్‌ను నిలిపివేయండి (అభివృద్ధి):**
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

### సమస్య: ఇండెక్స్ సృష్టి విఫలమవుతోంది

**లక్షణాలు:**
```
Error: Cannot create index, insufficient permissions
```

**పరిష్కారాలు:**

1. **Search సేవ కీలు ధృవీకరించండి:**
```bash
# Get search service admin key
az search admin-key show \
  --service-name YOUR_SEARCH_SERVICE \
  --resource-group YOUR_RG
```

2. **ఇండెక్స్ స్కీమాను తనిఖీ చేయండి:**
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

3. **మేనేజ్‌డ్ ఐడెంటిటీని ఉపయోగించండి:**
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

## Container Apps డిప్లాయ్‌మెంట్ సమస్యలు

### సమస్య: కంటైనర్ బిల్డ్ విఫలమవుతోంది

**లక్షణాలు:**
```
Error: Failed to build container image
```

**పరిష్కారాలు:**

1. **Dockerfile సింటాక్స్ తనిఖీ చేయండి:**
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

2. **డిపెండెన్సీలను ధృవీకరించండి:**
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

3. **హెల్త్ చెక్ జోడించండి:**
```python
# main.py - Add health check endpoint
from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
```

### సమస్య: Container App ప్రారంభం కావడం లేదు

**లక్షణాలు:**
```
Error: Container failed to start within timeout period
```

**పరిష్కారాలు:**

1. **ప్రారంభ సమయ పరిమితిని పెంచండి:**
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

2. **మోడల్ లోడింగ్‌ను ఆప్టిమైజ్ చేయండి:**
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

## ప్రామాణీకరణ మరియు అనుమతి లోపాలు

### సమస్య: మేనేజ్‌డ్ ఐడెంటిటీకి అనుమతి నిరాకరించబడింది

**లక్షణాలు:**
```
Error: Authentication failed for Microsoft Foundry Models Service
```

**పరిష్కారాలు:**

1. **పాత్ర కేటాయింపులను ధృవీకరించండి:**
```bash
# Check current role assignments
az role assignment list \
  --assignee YOUR_MANAGED_IDENTITY_ID \
  --scope /subscriptions/YOUR_SUBSCRIPTION/resourceGroups/YOUR_RG
```

2. **అవసరమైన పాత్రలను కేటాయించండి:**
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

3. **ప్రామాణీకరణను పరీక్షించండి:**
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

టోకెన్ పొందగలగడం ప్రామాణీకరణను మాత్రమే నిరూపిస్తుంది; మోడల్‌ను పిలిచే అనుమతిని కాదు. ఉద్దేశించిన ఆపరేషన్‌ను విడిగా పరీక్షించండి. స్థానికంగా, `DefaultAzureCredential` డెవలపర్ ఆధారాలను ఉపయోగించవచ్చు; Azureలో ఉద్దేశించిన మేనేజ్‌డ్ ఐడెంటిటీ ఎంచుకోబడిందో ధృవీకరించండి.

### సమస్య: Key Vault యాక్సెస్ నిరాకరించబడింది

**లక్షణాలు:**
```
Error: The user, group or application does not have secrets get permission
```

**పరిష్కారాలు:**

1. **Key Vault అనుమతులను మంజూరు చేయండి:**

ఈ యాక్సెస్-పాలసీ భాగాన్ని ఉన్న వాల్ట్ కోసం మాత్రమే ఉపయోగించండి `enableRbacAuthorization: false`కోసం. RBAC-ప్రారంభించిన వాల్ట్‌కు ఎంపిక 2ను ఉపయోగించండి; RBAC మోడ్‌లో యాక్సెస్ పాలసీని జోడించడం ద్వారా డేటా-ప్లేన్ యాక్సెస్ లభించదు.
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

2. **యాక్సెస్ పాలసీలకు బదులుగా RBACను ఉపయోగించండి:**

వాల్ట్‌లో తప్పనిసరిగా `enableRbacAuthorization: true`ఉండాలి; అనుమతి నమూనాలను మార్చడానికి ఇప్పటికే ఉన్న యాక్సెస్‌ను ప్రణాళికాబద్ధంగా మైగ్రేట్ చేయాలి.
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

## మోడల్ డిప్లాయ్‌మెంట్ వైఫల్యాలు

### సమస్య: మోడల్ వెర్షన్ అందుబాటులో లేదు

**లక్షణాలు:**
```
Error: Model version 'gpt-4-32k' is not available
```

**పరిష్కారాలు:**

1. **అందుబాటులో ఉన్న మోడళ్లను తనిఖీ చేయండి:**
```bash
# List available models
az cognitiveservices account list-models \
  --name YOUR_OPENAI_RESOURCE \
  --resource-group YOUR_RG \
  --query "[].{name:name, version:version}" \
  --output table
```

2. **అందుబాటులో ఉన్న మోడల్‌ను స్పష్టంగా ఎంచుకోండి:**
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

3. **డిప్లాయ్‌మెంట్‌కు ముందు మోడల్‌ను ధృవీకరించండి:**
```bash
# Management-plane catalog for the actual account
az cognitiveservices account list-models \
  --name YOUR_OPENAI_RESOURCE --resource-group YOUR_RG --output json
# Inspect model/version and supported SKUs; check regional quota separately.
```

## పనితీరు మరియు స్కేలింగ్ సమస్యలు

### సమస్య: ప్రతిస్పందనల్లో అధిక ఆలస్యం

**లక్షణాలు:**
- ప్రతిస్పందన సమయాలు > 30 సెకన్లు
- సమయ పరిమితి లోపాలు
- వినియోగదారు అనుభవం పేలవంగా ఉండటం

**పరిష్కారాలు:**

1. **అభ్యర్థన సమయ పరిమితులను అమలు చేయండి:**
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

2. **ప్రతిస్పందన కాషింగ్‌ను జోడించండి:**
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

3. **ఆటో-స్కేలింగ్‌ను కాన్ఫిగర్ చేయండి:**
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

### సమస్య: మెమరీ లోపాలు

**లక్షణాలు:**
```
Error: Container killed due to memory limit exceeded
```

**పరిష్కారాలు:**

1. **మెమరీ కేటాయింపును పెంచండి:**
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

2. **మెమరీ వినియోగాన్ని ఆప్టిమైజ్ చేయండి:**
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

## ఖర్చు మరియు కోటా నిర్వహణ

### సమస్య: ఊహించని అధిక ఖర్చులు

**లక్షణాలు:**
- Azure బిల్లు అంచనాకన్నా ఎక్కువగా ఉంది
- టోకెన్ వినియోగం అంచనాలను మించుతోంది
- బడ్జెట్ హెచ్చరికలు వచ్చాయి

**పరిష్కారాలు:**

1. **ఖర్చు నియంత్రణలను అమలు చేయండి:**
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

ఈ ఇన్-మెమరీ కౌంటర్ ఉదాహరణ కోసం మాత్రమే; ఇది నెలవారీ ఖర్చు నియంత్రణ కాదు: పునఃప్రారంభించినప్పుడు ఇది రీసెట్ అవుతుంది, రెప్లికాల మధ్య పంచుకోబడదు, కాల్ తర్వాత మాత్రమే వినియోగాన్ని తనిఖీ చేస్తుంది. నిజమైన పరిమితికి శాశ్వత లెక్కింపు, అభ్యర్థనలకు ముందు సమకాలీనత-సురక్షిత రిజర్వేషన్‌లు, నెలవారీ రీసెట్ విధానం అవసరం. కంటైనర్ మెమరీ మెట్రిక్‌లలో cgroup పరిమితులను కూడా పరిగణించాలి; `psutil.virtual_memory()` ఇది కంటైనర్ పరిమితిని కొలవడానికి నమ్మదగిన పద్ధతి కాదు; గార్బేజ్ కలెక్షన్ మెమరీ పరిమితిని అమలు చేయదు.

2. **ఖర్చు హెచ్చరికలను ఏర్పాటు చేయండి:**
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

మీ టెంప్లేట్‌లో ప్రకటించండి `budgetStartDate` మరియు `budgetEndDate` . బడ్జెట్‌లు నోటిఫికేషన్‌లు పంపుతాయి; అవి వనరులను ఆపవు లేదా కఠినమైన ఖర్చు పరిమితిని విధించవు.

3. **మోడల్ ఎంపికను ఆప్టిమైజ్ చేయండి:**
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

## డీబగ్గింగ్ సాధనాలు మరియు పద్ధతులు

### AZD డీబగ్గింగ్ కమాండ్లు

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

### నిర్ధారణ కోసం AZD AI ఎక్స్‌టెన్షన్ కమాండ్లు

మీరు ఏజెంట్‌లను డిప్లాయ్ చేసి ఉంటే `azd ai agent init`, ఈ అదనపు సాధనాలు అందుబాటులో ఉన్నాయి:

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

> **చిట్కా:** ఉపయోగించండి `azd infra generate` IaCని డిస్క్‌లో రాయడానికి; తద్వారా ఏ వనరులు కేటాయించబడ్డాయో ఖచ్చితంగా పరిశీలించవచ్చు. వనరు కాన్ఫిగరేషన్ సమస్యలను డీబగ్ చేసేటప్పుడు ఇది ఎంతో ఉపయోగకరం. పూర్తి వివరాల కోసం చూడండి [AZD AI CLI సూచన](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) .

**GA వర్క్‌ఫ్లో నిర్ధారణ (2026-11-09):** తనిఖీ చేయండి `azd version` కనీసం 1.37.0 ఉందని, అలాగే తనిఖీ చేయండి `azd ext list --installed`. ముందుగా కోర్ CLIని `azd update` లేదా దాని ఇన్‌స్టాలర్‌తో నవీకరించండి; ఆ తర్వాత బండిల్‌ను `azd ext upgrade microsoft.foundry`తో నవీకరించండి. స్థానిక వైఫల్యాల కోసం, ప్రస్తుత uv, ప్రాథమిక నమూనాకు Python 3.13+, దాని సేవ కాన్ఫిగరేషన్‌లో `PYTHONNOUSERSITE: "1"` మరియు ఉపయోగించే Azure ఆధారాలను తనిఖీ చేయండి `DefaultAzureCredential`. `azd ai agent run` అమలులో ఉంచండి; అదే సమయంలో `--local` ను ప్రాజెక్ట్ డైరెక్టరీలోని మరో టెర్మినల్ నుంచి ప్రారంభించండి.

ప్రొవిజనింగ్ విజయవంతమవడం వల్ల డెవలపర్‌కు డేటా-ప్లేన్ యాక్సెస్ ఉందని నిరూపించదు. RBAC హెచ్చరికలను మరియు [హోస్ట్ చేసిన ఏజెంట్ అనుమతుల పట్టికను](https://learn.microsoft.com/azure/foundry/agents/concepts/hosted-agent-permissions)సమీక్షించండి. సమయ పరిమితి ముగిసిందంటే డిప్లాయ్‌మెంట్ విఫలమైందని నిర్ధారణ కాదు: మళ్లీ ప్రయత్నించే ముందు ప్రయత్నించిన వెర్షన్‌ను, లాగ్‌లను పరిశీలించండి. గతంలో ఏజెంట్ల beta.23 ఈ హెచ్చరికలను మరియు A2A అవుట్‌పుట్‌ను మెరుగుపరిచింది; ఆ చారిత్రక పరిష్కారాల వివరాలు [విడుదల గమనికల్లో](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes)ఉన్నాయి; ఆ betaను ఇన్‌స్టాల్ చేయడం తప్పనిసరి కాదు.

అందుబాటులో లేకపోతే `azd ai eval` ను విడిగా ఇన్‌స్టాల్ చేయండి; GA బండిల్‌లో అది ఉండదు. పాత ట్యుటోరియల్‌లోని ఏజెంట్-మూల్యాంకన కమాండ్ కేవలం మైగ్రేషన్ సూచనలనే చూపిస్తే, విడిగా ఉన్న `azure.ai.evaluations` వర్క్‌ఫ్లోను ఉపయోగించండి. Optimization యొక్క `azd ai eval` ఇకపై పాత మూల్యాంకన ఫైళ్లను అంగీకరించదు. చూడండి `--config` మూల్యాంకన మైగ్రేషన్ [మరియు](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) ఆప్టిమైజేషన్ మైగ్రేషన్ [వివరాలను.](../chapter-08-production/production-ai-practices.md#optimization-configuration-migration).

### అప్లికేషన్ డీబగ్గింగ్

1. **నిర్మిత లాగింగ్:**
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

2. **హెల్త్ చెక్ ఎండ్‌పాయింట్లు:**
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

3. **పనితీరు పర్యవేక్షణ:**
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

## సాధారణ ఎర్రర్ కోడ్‌లు మరియు పరిష్కారాలు

| ఎర్రర్ కోడ్ | వివరణ | పరిష్కారం |
|------------|-------------|----------|
| 401 | అనధికారిత | API కీలు మరియు మేనేజ్‌డ్ ఐడెంటిటీ కాన్ఫిగరేషన్‌ను తనిఖీ చేయండి |
| 403 | నిషేధించబడింది | RBAC పాత్ర కేటాయింపులను ధృవీకరించండి |
| 429 | అభ్యర్థన పరిమితి మించిపోయింది | ఎక్స్‌పోనెన్షియల్ బ్యాక్‌ఆఫ్‌తో రీట్రై లాజిక్‌ను అమలు చేయండి |
| 500 | అంతర్గత సర్వర్ లోపం | మోడల్ డిప్లాయ్‌మెంట్ స్థితి మరియు లాగ్‌లను తనిఖీ చేయండి |
| 503 | సేవ అందుబాటులో లేదు | సేవ ఆరోగ్యం మరియు ప్రాంతీయ లభ్యతను ధృవీకరించండి |

## తదుపరి చర్యలు

1. **సమీక్షించండి [AI మోడల్ డిప్లాయ్‌మెంట్ మార్గదర్శిని](../chapter-02-ai-development/ai-model-deployment.md)** డిప్లాయ్‌మెంట్ ఉత్తమ పద్ధతుల కోసం
2. **పూర్తి చేయండి [ఉత్పత్తి AI పద్ధతులు](../chapter-08-production/production-ai-practices.md)** ఎంటర్‌ప్రైజ్‌కు సిద్ధమైన పరిష్కారాల కోసం
3. **చేరండి [Microsoft Foundry Discordలో](https://aka.ms/foundry/discord)** సమాజ సహాయం కోసం
4. **సమస్యలను సమర్పించండి** కు [AZD GitHub రిపాజిటరీ](https://github.com/Azure/azure-dev) AZD-సంబంధిత సమస్యల కోసం

## వనరులు

- [Azure OpenAI కోటా మరియు థ్రాట్లింగ్ సమస్యల పరిష్కారం](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/quota)
- [Container Apps సమస్యల పరిష్కారం](https://learn.microsoft.com/azure/container-apps/troubleshooting)
- [Azure AI Search సమస్యల పరిష్కారం](https://learn.microsoft.com/azure/search/search-monitor-logs)
- [**Azure డయాగ్నోస్టిక్స్ ఏజెంట్ స్కిల్**](https://skills.sh/microsoft/github-copilot-for-azure/azure-diagnostics) - మీ ఎడిటర్‌లో Azure సమస్యల పరిష్కార స్కిల్‌లను ఇన్‌స్టాల్ చేయండి: `npx skills add microsoft/github-copilot-for-azure`

---

**అధ్యాయ నావిగేషన్:**
- **📚 కోర్సు హోమ్**: [ప్రారంభకుల కోసం AZD](../../README.md)
- **📖 ప్రస్తుత అధ్యాయం**: అధ్యాయం 7 - సమస్యల పరిష్కారం మరియు డీబగ్గింగ్
- **⬅️ మునుపటి**: [డీబగ్గింగ్ మార్గదర్శిని](debugging.md)
- **➡️ తదుపరి అధ్యాయం**: [అధ్యాయం 8: ఉత్పత్తి మరియు ఎంటర్‌ప్రైజ్ నమూనాలు](../chapter-08-production/production-ai-practices.md)
- **🤖 సంబంధిత**: [అధ్యాయం 2: AI-ప్రథమ అభివృద్ధి](../chapter-02-ai-development/microsoft-foundry-integration.md)
- **📖 సూచన**: [Azure Developer CLI సమస్యల పరిష్కారం](https://learn.microsoft.com/azure/developer/azure-developer-cli/troubleshoot)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->