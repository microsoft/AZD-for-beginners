# AI-க்கான சரிசெய்தல் வழிகாட்டி

**அத்தியாய வழிசெலுத்தல்:**
- **📚 பாடநெறி முகப்பு**: [தொடக்கநிலையாளர்களுக்கான AZD](../../README.md)
- **📖 தற்போதைய அத்தியாயம்**: அத்தியாயம் 7 - சரிசெய்தலும் பிழைத்திருத்தமும்
- **⬅️ முந்தையது**: [பிழைத்திருத்த வழிகாட்டி](debugging.md)
- **➡️ அடுத்த அத்தியாயம்**: [அத்தியாயம் 8: உற்பத்தி மற்றும் நிறுவன வடிவங்கள்](../chapter-08-production/production-ai-practices.md)
- **🤖 தொடர்புடையவை**: [அத்தியாயம் 2: AI-முதன்மை மேம்பாடு](../chapter-02-ai-development/microsoft-foundry-integration.md)

AZD மூலம் AI தீர்வுகளைப் பயன்படுத்தும்போது ஏற்படும் பொதுவான சிக்கல்களுக்கான தீர்வுகளையும், Azure AI சேவைகளுக்கான குறிப்பிட்ட பிழைத்திருத்த நுட்பங்களையும் இந்த விரிவான சரிசெய்தல் வழிகாட்டி வழங்குகிறது.

> **வரம்பு:** கட்டளைகளில் எடுத்துக்காட்டு வளப் பெயர்கள் பயன்படுத்தப்பட்டுள்ளன; அவற்றை மாற்றி, சரியான சந்தாவைத் தேர்ந்தெடுக்கவும். Bicep தொகுதிகள் ஏற்கனவே உள்ள வார்ப்புருவுடன் இணைக்க வேண்டிய துண்டுகள்; தனித்துப் பயன்படுத்தக்கூடிய வரிசைப்படுத்தல்கள் அல்ல. Python குறியீட்டுத் துணுக்குகளுக்குக் குறிப்பிடப்பட்ட SDK-களும் பயன்பாட்டு உள்ளமைவும் தேவை. இந்த மதிப்பாய்வுக்காக Azure-இல் நேரடி வரிசைப்படுத்தல் எதுவும் மேற்கொள்ளப்படவில்லை.

## உள்ளடக்க அட்டவணை

- [Microsoft Foundry Models சேவைச் சிக்கல்கள்](#microsoft-foundry-models-service-issues)
- [Azure AI Search சிக்கல்கள்](#azure-ai-search-problems)
- [Container Apps வரிசைப்படுத்தல் சிக்கல்கள்](#container-apps-deployment-issues)
- [அங்கீகாரம் மற்றும் அனுமதிப் பிழைகள்](#authentication-and-permission-errors)
- [மாதிரி வரிசைப்படுத்தல் தோல்விகள்](#model-deployment-failures)
- [செயல்திறன் மற்றும் அளவிடுதல் சிக்கல்கள்](#performance-and-scaling-issues)
- [செலவு மற்றும் ஒதுக்கீட்டு மேலாண்மை](#cost-and-quota-management)
- [பிழைத்திருத்தக் கருவிகளும் நுட்பங்களும்](#debugging-tools-and-techniques)

## Microsoft Foundry Models சேவைச் சிக்கல்கள்

### சிக்கல்: பிராந்தியத்தில் OpenAI சேவை கிடைக்கவில்லை

**அறிகுறிகள்:**
```
Error: The requested resource type is not available in the location 'westus'
```

**காரணங்கள்:**
- தேர்ந்தெடுத்த பிராந்தியத்தில் Microsoft Foundry Models கிடைக்கவில்லை
- விருப்பமான பிராந்தியங்களில் ஒதுக்கீடு தீர்ந்துவிட்டது
- பிராந்தியத் திறன் கட்டுப்பாடுகள்

**தீர்வுகள்:**

1. **பிராந்தியக் கிடைப்பைச் சரிபார்க்கவும்:**
```bash
# Inspect model/deployment-type offerings in a candidate region
az cognitiveservices model list --location eastus2 --output json
# Availability in the catalog does not guarantee quota or physical capacity.
```

2. **AZD உள்ளமைவைப் புதுப்பிக்கவும்:**
```bash
# For a new environment: choose a supported region with available quota
azd env set AZURE_LOCATION eastus2
# Templates with a separate model-location parameter must wire that value
# through infra/main.parameters.json as documented by the template.
```

3. **மாற்றுப் பிராந்தியங்களைப் பயன்படுத்தவும்:**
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

### சிக்கல்: மாதிரி வரிசைப்படுத்தல் ஒதுக்கீடு மீறப்பட்டது

**அறிகுறிகள்:**
```
Error: Deployment failed due to insufficient quota
```

**தீர்வுகள்:**

1. **தற்போதைய ஒதுக்கீட்டைச் சரிபார்க்கவும்:**
```bash
# Check quota usage
az cognitiveservices usage list \
  --location eastus2 --output table
```

2. **ஒதுக்கீட்டு அதிகரிப்பைக் கோரவும்:**
பாதிக்கப்பட்ட சந்தா, பிராந்தியம், மாதிரி மற்றும் வரிசைப்படுத்தல் வகைக்கான Foundry போர்ட்டலின் ஒதுக்கீட்டு மேலாண்மை பணிச்செயல்முறையைப் பயன்படுத்தவும். பார்க்கவும் [அதிகாரப்பூர்வ ஒதுக்கீட்டு வழிகாட்டுதலை](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/quota). VM ஒதுக்கீட்டுக் கோரிக்கை மாதிரி ஒதுக்கீட்டை அதிகரிக்காது.

3. **மாதிரித் திறனை மேம்படுத்தவும்:**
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

### சிக்கல்: தவறான API பதிப்பு

**அறிகுறிகள்:**
```
Error: The API version '2023-05-15' is not available for OpenAI
```

**தீர்வுகள்:**

1. **ஆதரிக்கப்படும் API பதிப்பைப் பயன்படுத்தவும்:**
```python
# Stable dated Azure OpenAI data-plane API, where supported by your feature
AZURE_OPENAI_API_VERSION = "2024-10-21"
```

2. **API பதிப்புப் பொருந்துதலைச் சரிபார்க்கவும்:**
பார்க்கவும் [Azure OpenAI API வாழ்க்கைச்சுழற்சி குறிப்பை](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle). ARM வள வழங்குநரின் API பதிப்புகள், ஊக **தரவு தள API பதிப்புகளை** பட்டியலிடுவதில்லை/புதிய v1 கிளையண்டுகள் தேதியிடப்பட்ட பதிப்பில்லாத `/openai/v1/` பதிப்பைப் பயன்படுத்துகின்றன `api-version`; இரண்டு கிளையண்ட் உள்ளமைவுகளையும் ஒன்றாகக் கலக்க வேண்டாம்.

## Azure AI Search சிக்கல்கள்

### சிக்கல்: Search சேவையின் விலைநிலை போதுமானதாக இல்லை

**அறிகுறிகள்:**
```
Error: Semantic search requires Basic tier or higher
```

**தீர்வுகள்:**

1. **ஆதரிக்கப்படும் விலைநிலையைப் பயன்படுத்தவும்:**

Semantic ranker-க்கு Basic அல்லது அதற்கு மேற்பட்ட நிலை தேவை. Free நிலையிலிருந்து/Basic அல்லது வேறு நிலைக்கு மாற, புதிய search சேவையை உருவாக்கி, குறியீடுகளை மீண்டும் உருவாக்க வேண்டியிருக்கலாம்; SKU-வைத் திருத்துவது, அதே சேவையிலேயே மேம்படுத்தலாம் என்பதற்கு உத்தரவாதமல்ல.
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

2. **Semantic Search-ஐ முடக்கவும் (மேம்பாடு):**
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

### சிக்கல்: குறியீடு உருவாக்கத் தோல்விகள்

**அறிகுறிகள்:**
```
Error: Cannot create index, insufficient permissions
```

**தீர்வுகள்:**

1. **Search சேவை விசைகளைச் சரிபார்க்கவும்:**
```bash
# Get search service admin key
az search admin-key show \
  --service-name YOUR_SEARCH_SERVICE \
  --resource-group YOUR_RG
```

2. **குறியீட்டுத் திட்டவடிவத்தைச் சரிபார்க்கவும்:**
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

3. **Managed Identity-ஐப் பயன்படுத்தவும்:**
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

## Container Apps வரிசைப்படுத்தல் சிக்கல்கள்

### சிக்கல்: கண்டெய்னர் உருவாக்கத் தோல்விகள்

**அறிகுறிகள்:**
```
Error: Failed to build container image
```

**தீர்வுகள்:**

1. **Dockerfile தொடரியலைச் சரிபார்க்கவும்:**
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

2. **சார்புகளைச் சரிபார்க்கவும்:**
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

3. **நலநிலைச் சரிபார்ப்பைச் சேர்க்கவும்:**
```python
# main.py - Add health check endpoint
from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
```

### சிக்கல்: Container App தொடக்கத் தோல்விகள்

**அறிகுறிகள்:**
```
Error: Container failed to start within timeout period
```

**தீர்வுகள்:**

1. **தொடக்க நேரவரம்பை அதிகரிக்கவும்:**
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

2. **மாதிரி ஏற்றுதலை மேம்படுத்தவும்:**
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

## அங்கீகாரம் மற்றும் அனுமதிப் பிழைகள்

### சிக்கல்: Managed Identity அனுமதி மறுக்கப்பட்டது

**அறிகுறிகள்:**
```
Error: Authentication failed for Microsoft Foundry Models Service
```

**தீர்வுகள்:**

1. **பங்கு ஒதுக்கீடுகளைச் சரிபார்க்கவும்:**
```bash
# Check current role assignments
az role assignment list \
  --assignee YOUR_MANAGED_IDENTITY_ID \
  --scope /subscriptions/YOUR_SUBSCRIPTION/resourceGroups/YOUR_RG
```

2. **தேவையான பங்குகளை ஒதுக்கவும்:**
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

3. **அங்கீகாரத்தைச் சோதிக்கவும்:**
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

டோக்கனைப் பெறுவது அங்கீகாரத்தை நிரூபிக்கிறது; ஒரு மாதிரியைப் பயன்படுத்துவதற்கான அனுமதியை அல்ல. தேவையான செயல்பாட்டைத் தனியாகச் சோதிக்கவும். உள்ளூரில், `DefaultAzureCredential` டெவலப்பர் சான்றுகளைப் பயன்படுத்தலாம்; Azure-இல், தேவையான managed identity தேர்ந்தெடுக்கப்பட்டுள்ளதா எனச் சரிபார்க்கவும்.

### சிக்கல்: Key Vault அணுகல் மறுக்கப்பட்டது

**அறிகுறிகள்:**
```
Error: The user, group or application does not have secrets get permission
```

**தீர்வுகள்:**

1. **Key Vault அனுமதிகளை வழங்கவும்:**

கீழுள்ள அணுகல்-கொள்கைத் துண்டை, இதைக் கொண்டுள்ள vault-இல் மட்டுமே பயன்படுத்தவும் `enableRbacAuthorization: false`. RBAC-செயல்படுத்தப்பட்ட vault-க்கு, விருப்பம் 2-ஐப் பயன்படுத்தவும்; RBAC பயன்முறையில் அணுகல் கொள்கையைச் சேர்ப்பது தரவு-தள அணுகலை வழங்காது.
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

2. **அணுகல் கொள்கைகளுக்குப் பதிலாக RBAC-ஐப் பயன்படுத்தவும்:**

vault-இல் இது இருக்க வேண்டும் `enableRbacAuthorization: true`; அனுமதி மாதிரிகளை மாற்றும்போது, ஏற்கனவே உள்ள அணுகலுக்கான திட்டமிட்ட இடமாற்றம் தேவை.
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

## மாதிரி வரிசைப்படுத்தல் தோல்விகள்

### சிக்கல்: மாதிரிப் பதிப்பு கிடைக்கவில்லை

**அறிகுறிகள்:**
```
Error: Model version 'gpt-4-32k' is not available
```

**தீர்வுகள்:**

1. **கிடைக்கக்கூடிய மாதிரிகளைச் சரிபார்க்கவும்:**
```bash
# List available models
az cognitiveservices account list-models \
  --name YOUR_OPENAI_RESOURCE \
  --resource-group YOUR_RG \
  --query "[].{name:name, version:version}" \
  --output table
```

2. **கிடைக்கக்கூடிய மாதிரியை வெளிப்படையாகத் தேர்ந்தெடுக்கவும்:**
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

3. **வரிசைப்படுத்துவதற்கு முன் மாதிரியைச் சரிபார்க்கவும்:**
```bash
# Management-plane catalog for the actual account
az cognitiveservices account list-models \
  --name YOUR_OPENAI_RESOURCE --resource-group YOUR_RG --output json
# Inspect model/version and supported SKUs; check regional quota separately.
```

## செயல்திறன் மற்றும் அளவிடுதல் சிக்கல்கள்

### சிக்கல்: அதிக தாமதமுள்ள பதில்கள்

**அறிகுறிகள்:**
- பதில் நேரங்கள் > 30 வினாடிகள்
- நேரவரம்புப் பிழைகள்
- பயனருக்கு மோசமான அனுபவம்

**தீர்வுகள்:**

1. **கோரிக்கை நேரவரம்புகளைச் செயல்படுத்தவும்:**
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

2. **பதில் தேக்ககத்தைச் சேர்க்கவும்:**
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

3. **தானியங்கு அளவிடுதலை உள்ளமைக்கவும்:**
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

### சிக்கல்: நினைவகப் பிழைகள்

**அறிகுறிகள்:**
```
Error: Container killed due to memory limit exceeded
```

**தீர்வுகள்:**

1. **நினைவக ஒதுக்கீட்டை அதிகரிக்கவும்:**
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

2. **நினைவகப் பயன்பாட்டை மேம்படுத்தவும்:**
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

## செலவு மற்றும் ஒதுக்கீட்டு மேலாண்மை

### சிக்கல்: எதிர்பாராத அதிகச் செலவுகள்

**அறிகுறிகள்:**
- எதிர்பார்த்ததை விட அதிகமான Azure கட்டணம்
- மதிப்பீட்டை விட அதிகமான டோக்கன் பயன்பாடு
- பட்ஜெட் எச்சரிக்கைகள் தூண்டப்பட்டன

**தீர்வுகள்:**

1. **செலவுக் கட்டுப்பாடுகளைச் செயல்படுத்தவும்:**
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

இந்த நினைவகத்திலுள்ள கவுண்டர் விளக்கத்திற்கானது; மாதாந்திரச் செலவுக் கட்டுப்பாடு அல்ல: மறுதொடக்கத்தில் இது மீட்டமைக்கப்படும், பல பிரதிகளிடையே பகிரப்படாது, மேலும் அழைப்புக்குப் பிறகே பயன்பாட்டைச் சரிபார்க்கும். உண்மையான வரம்புக்கு நீடித்த கணக்குப் பதிவு, கோரிக்கைகளுக்கு முன்பான ஒரேநேரப் பாதுகாப்பான ஒதுக்கீடுகள், மாதாந்திர மீட்டமைப்புக் கொள்கை ஆகியவை தேவை. கண்டெய்னர் நினைவக அளவீடுகள் cgroup வரம்புகளையும் கணக்கில் கொள்ள வேண்டும்; `psutil.virtual_memory()` கண்டெய்னர் வரம்பை அளவிடுவதற்கு இது நம்பகமானதல்ல; மேலும் garbage collection நினைவக உச்சவரம்பைச் செயல்படுத்தாது.

2. **செலவு எச்சரிக்கைகளை அமைக்கவும்:**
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

உங்கள் வார்ப்புருவில் `budgetStartDate` மற்றும் `budgetEndDate` என்பவற்றை அறிவிக்கவும். பட்ஜெட்டுகள் அறிவிப்புகளை வழங்கும்; ஆனால் அவை வளங்களை நிறுத்தவோ, செலவுக்கு கடுமையான உச்சவரம்பை விதிக்கவோ செய்யாது.

3. **மாதிரித் தேர்வை மேம்படுத்தவும்:**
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

## பிழைத்திருத்தக் கருவிகளும் நுட்பங்களும்

### AZD பிழைத்திருத்தக் கட்டளைகள்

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

### கண்டறிதலுக்கான AZD AI Extension கட்டளைகள்

நீங்கள் முகவர்களை வரிசைப்படுத்தியிருந்தால் `azd ai agent init`, இந்தக் கூடுதல் கருவிகள் கிடைக்கும்:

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

> **குறிப்பு:** பயன்படுத்தி `azd infra generate` IaC-ஐ வட்டில் எழுதினால், வழங்கப்பட்ட வளங்கள் எவை என்பதைத் துல்லியமாக ஆய்வு செய்யலாம். வள உள்ளமைவுச் சிக்கல்களைப் பிழைத்திருத்தும்போது இது மிகவும் பயனுள்ளதாக இருக்கும். முழு விவரங்களுக்கு பார்க்கவும் [AZD AI CLI குறிப்பை](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) .

**பொதுப் பயன்பாட்டு பணிச்செயல்முறை கண்டறிதல் (2026-11-09):** சரிபார்க்கவும் `azd version` குறைந்தது 1.37.0 ஆக உள்ளதா என்பதை; மேலும் `azd ext list --installed`ஐ ஆய்வு செய்யவும். முதலில் `azd update` அல்லது அதன் நிறுவியைப் பயன்படுத்தி முதன்மை CLI-ஐப் புதுப்பிக்கவும்; பின்னர் `azd ext upgrade microsoft.foundry`ஐப் பயன்படுத்தி தொகுப்பைப் புதுப்பிக்கவும். உள்ளூர் தோல்விகளுக்கு, தற்போதைய uv, அடிப்படை மாதிரிக்கான Python 3.13+, அதன் சேவை உள்ளமைவில் உள்ள `PYTHONNOUSERSITE: "1"` மற்றும் `DefaultAzureCredential`பயன்படுத்தும் Azure சான்றுகளைச் சரிபார்க்கவும். இயக்கத்தில் வைத்திருங்கள் `azd ai agent run` ; திட்டக் கோப்பகத்தில் உள்ள இரண்டாவது முனையத்திலிருந்து `--local` ஐ இயக்கவும்.

வளங்களை வழங்குவது வெற்றியடைந்தாலும், டெவலப்பருக்கு தரவு-தள அணுகல் இருப்பது நிரூபிக்கப்படாது. RBAC எச்சரிக்கைகளையும் [hosted-agent அனுமதி அட்டவணையையும்](https://learn.microsoft.com/azure/foundry/agents/concepts/hosted-agent-permissions)பரிசீலிக்கவும். நேரவரம்பு ஏற்பட்டது என்பதால் வரிசைப்படுத்தல் தோல்வியடைந்தது என முடிவுசெய்ய முடியாது: மீண்டும் முயற்சிப்பதற்கு முன் முயற்சித்த பதிப்பையும் பதிவுகளையும் ஆய்வு செய்யவும். முந்தைய agents beta.23 இந்த எச்சரிக்கைகளையும் A2A வெளியீட்டையும் மேம்படுத்தியது; அந்த வரலாற்றுத் திருத்தங்கள் [வெளியீட்டுக் குறிப்புகளில்](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes)விவரிக்கப்பட்டுள்ளன; அந்த beta-வை நிறுவ வேண்டிய அவசியமில்லை.

இது `azd ai eval` கிடைக்கவில்லை என்றால், `azure.ai.evaluations` ஐத் தனியாக நிறுவவும்; GA தொகுப்பில் அது இல்லை. பழைய பயிற்சியின் agent-evaluation கட்டளை இடமாற்ற வழிகாட்டுதலை மட்டும் காட்டினால், தனியான `azd ai eval` பணிச்செயல்முறையைப் பயன்படுத்தவும். Optimization-இன் `--config` பழைய evaluation கோப்புகளை இனி ஏற்காது. பார்க்கவும் [evaluation இடமாற்றம்](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) மற்றும் [optimization இடமாற்றம்](../chapter-08-production/production-ai-practices.md#optimization-configuration-migration).

### பயன்பாட்டுப் பிழைத்திருத்தம்

1. **கட்டமைக்கப்பட்ட பதிவு:**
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

2. **நலநிலைச் சரிபார்ப்பு முனைப்புள்ளிகள்:**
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

3. **செயல்திறன் கண்காணிப்பு:**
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

## பொதுவான பிழைக் குறியீடுகளும் தீர்வுகளும்

| பிழைக் குறியீடு | விளக்கம் | தீர்வு |
|------------|-------------|----------|
| 401 | அங்கீகரிக்கப்படவில்லை | API விசைகளையும் managed identity உள்ளமைவையும் சரிபார்க்கவும் |
| 403 | தடைசெய்யப்பட்டது | RBAC பங்கு ஒதுக்கீடுகளைச் சரிபார்க்கவும் |
| 429 | கோரிக்கை வரம்பு மீறப்பட்டது | அதிகரிக்கும் இடைவெளியுடன் மீண்டும் முயற்சிக்கும் தர்க்கத்தைச் செயல்படுத்தவும் |
| 500 | உள் சேவையகப் பிழை | மாதிரி வரிசைப்படுத்தல் நிலை மற்றும் பதிவுகளைச் சரிபார்க்கவும் |
| 503 | சேவை கிடைக்கவில்லை | சேவை நலநிலையையும் பிராந்தியக் கிடைப்பையும் சரிபார்க்கவும் |

## அடுத்த படிகள்

1. **மறுபரிசீலனை செய்யவும் [AI மாதிரி வரிசைப்படுத்தல் வழிகாட்டியை](../chapter-02-ai-development/ai-model-deployment.md)** வரிசைப்படுத்தல் சிறந்த நடைமுறைகளுக்கு
2. **நிறைவு செய்யவும் [உற்பத்தி AI நடைமுறைகளை](../chapter-08-production/production-ai-practices.md)** நிறுவனத் தயார்நிலைத் தீர்வுகளுக்காக
3. **சேரவும் [Microsoft Foundry Discord-இல்](https://aka.ms/foundry/discord)** சமூக ஆதரவுக்காக
4. **சிக்கல்களைச் சமர்ப்பிக்கவும்** இதில் உள்ள [AZD GitHub களஞ்சியத்திற்கு](https://github.com/Azure/azure-dev) AZD தொடர்பான சிக்கல்களுக்காக

## வளங்கள்

- [Azure OpenAI ஒதுக்கீடு மற்றும் கோரிக்கை வரம்புக் கட்டுப்பாட்டுச் சரிசெய்தல்](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/quota)
- [Container Apps சரிசெய்தல்](https://learn.microsoft.com/azure/container-apps/troubleshooting)
- [Azure AI Search சரிசெய்தல்](https://learn.microsoft.com/azure/search/search-monitor-logs)
- [**Azure Diagnostics Agent Skill**](https://skills.sh/microsoft/github-copilot-for-azure/azure-diagnostics) - உங்கள் திருத்தியில் Azure சரிசெய்தல் திறன்களை நிறுவவும்: `npx skills add microsoft/github-copilot-for-azure`

---

**அத்தியாய வழிசெலுத்தல்:**
- **📚 பாடநெறி முகப்பு**: [தொடக்கநிலையாளர்களுக்கான AZD](../../README.md)
- **📖 தற்போதைய அத்தியாயம்**: அத்தியாயம் 7 - சரிசெய்தலும் பிழைத்திருத்தமும்
- **⬅️ முந்தையது**: [பிழைத்திருத்த வழிகாட்டி](debugging.md)
- **➡️ அடுத்த அத்தியாயம்**: [அத்தியாயம் 8: உற்பத்தி மற்றும் நிறுவன வடிவங்கள்](../chapter-08-production/production-ai-practices.md)
- **🤖 தொடர்புடையவை**: [அத்தியாயம் 2: AI-முதன்மை மேம்பாடு](../chapter-02-ai-development/microsoft-foundry-integration.md)
- **📖 குறிப்பு**: [Azure Developer CLI சரிசெய்தல்](https://learn.microsoft.com/azure/developer/azure-developer-cli/troubleshoot)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->