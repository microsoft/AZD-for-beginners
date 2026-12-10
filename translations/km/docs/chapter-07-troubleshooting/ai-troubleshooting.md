# មគ្គុទ្ទេសក៍ដោះស្រាយបញ្ហាជាក់លាក់សម្រាប់ AI

**ការរុករកជំពូក:**
- **📚 ទំព័រដើមវគ្គសិក្សា**: [AZD សម្រាប់អ្នកចាប់ផ្តើម](../../README.md)
- **📖 ជំពូកបច្ចុប្បន្ន**: ជំពូកទី 7 - ការដោះស្រាយបញ្ហា និងការបំបាត់កំហុស
- **⬅️ មុន**: [មគ្គុទ្ទេសក៍បំបាត់កំហុស](debugging.md)
- **➡️ ជំពូកបន្ទាប់**: [ជំពូកទី 8៖ លំនាំសម្រាប់ផលិតកម្ម និងសហគ្រាស](../chapter-08-production/production-ai-practices.md)
- **🤖 ពាក់ព័ន្ធ**: [ជំពូកទី 2៖ ការអភិវឌ្ឍន៍ផ្តោតលើ AI ជាដំបូង](../chapter-02-ai-development/microsoft-foundry-integration.md)

មគ្គុទ្ទេសក៍ដោះស្រាយបញ្ហាដ៏ទូលំទូលាយនេះ ដោះស្រាយបញ្ហាទូទៅនៅពេលដាក់ពង្រាយដំណោះស្រាយ AI ជាមួយ AZD ដោយផ្តល់ដំណោះស្រាយ និងបច្ចេកទេសបំបាត់កំហុសជាក់លាក់សម្រាប់សេវាកម្ម Azure AI។

> **វិសាលភាព:** ពាក្យបញ្ជាប្រើឈ្មោះធនធានជាឧទាហរណ៍; សូមជំនួសឈ្មោះទាំងនោះ ហើយជ្រើសរើស subscription ឱ្យបានត្រឹមត្រូវ។ ប្លុក Bicep ជាផ្នែកតូចៗសម្រាប់បញ្ចូលទៅក្នុង template ដែលមានស្រាប់ មិនមែនជាការដាក់ពង្រាយដោយឡែកទេ។ អត្ថបទកូដ Python ត្រូវការកញ្ចប់ SDK និងការកំណត់រចនាសម្ព័ន្ធកម្មវិធីដែលបានបញ្ជាក់។ មិនមានការដាក់ពង្រាយ Azure ពិតប្រាកដសម្រាប់ការពិនិត្យនេះទេ។

## តារាងមាតិកា

- [បញ្ហាសេវាកម្ម Microsoft Foundry Models](#microsoft-foundry-models-service-issues)
- [បញ្ហា Azure AI Search](#azure-ai-search-problems)
- [បញ្ហាការដាក់ពង្រាយ Container Apps](#container-apps-deployment-issues)
- [កំហុសក្នុងការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ និងសិទ្ធិ](#authentication-and-permission-errors)
- [ការដាក់ពង្រាយម៉ូដែលបរាជ័យ](#model-deployment-failures)
- [បញ្ហាប្រតិបត្តិការ និងការពង្រីកទំហំ](#performance-and-scaling-issues)
- [ការគ្រប់គ្រងថ្លៃដើម និងកូតា](#cost-and-quota-management)
- [ឧបករណ៍ និងបច្ចេកទេសបំបាត់កំហុស](#debugging-tools-and-techniques)

## បញ្ហាសេវាកម្ម Microsoft Foundry Models

### បញ្ហា៖ សេវា OpenAI មិនមានក្នុងតំបន់

**រោគសញ្ញា:**
```
Error: The requested resource type is not available in the location 'westus'
```

**មូលហេតុ:**
- Microsoft Foundry Models មិនមានក្នុងតំបន់ដែលបានជ្រើសរើស
- កូតាអស់នៅក្នុងតំបន់ដែលពេញចិត្ត
- កម្រិតសមត្ថភាពតាមតំបន់

**ដំណោះស្រាយ:**

1. **ពិនិត្យភាពអាចរកបានតាមតំបន់:**
```bash
# Inspect model/deployment-type offerings in a candidate region
az cognitiveservices model list --location eastus2 --output json
# Availability in the catalog does not guarantee quota or physical capacity.
```

2. **ធ្វើបច្ចុប្បន្នភាពការកំណត់រចនាសម្ព័ន្ធ AZD:**
```bash
# For a new environment: choose a supported region with available quota
azd env set AZURE_LOCATION eastus2
# Templates with a separate model-location parameter must wire that value
# through infra/main.parameters.json as documented by the template.
```

3. **ប្រើតំបន់ជំនួស:**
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

### បញ្ហា៖ លើសកូតាសម្រាប់ការដាក់ពង្រាយម៉ូដែល

**រោគសញ្ញា:**
```
Error: Deployment failed due to insufficient quota
```

**ដំណោះស្រាយ:**

1. **ពិនិត្យកូតាបច្ចុប្បន្ន:**
```bash
# Check quota usage
az cognitiveservices usage list \
  --location eastus2 --output table
```

2. **ស្នើសុំបង្កើនកូតា:**
ប្រើលំហូរការងារគ្រប់គ្រងកូតារបស់វិបផតថល Foundry សម្រាប់ subscription តំបន់ ម៉ូដែល និងប្រភេទការដាក់ពង្រាយដែលរងផលប៉ះពាល់។ សូមមើល [ការណែនាំផ្លូវការអំពីកូតា](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/quota)។ សំណើកូតា VM មិនបង្កើនកូតាម៉ូដែលទេ។

3. **បង្កើនប្រសិទ្ធភាពសមត្ថភាពម៉ូដែល:**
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

### បញ្ហា៖ កំណែ API មិនត្រឹមត្រូវ

**រោគសញ្ញា:**
```
Error: The API version '2023-05-15' is not available for OpenAI
```

**ដំណោះស្រាយ:**

1. **ប្រើកំណែ API ដែលគាំទ្រ:**
```python
# Stable dated Azure OpenAI data-plane API, where supported by your feature
AZURE_OPENAI_API_VERSION = "2024-10-21"
```

2. **ពិនិត្យភាពឆបគ្នានៃកំណែ API:**
ពិនិត្យ [ឯកសារយោងអំពីវដ្តជីវិត API របស់ Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle)។ កំណែ API របស់ ARM resource provider មិន **បាន** រាយបញ្ជីកំណែ API នៃ/data plane សម្រាប់ការសន្និដ្ឋានទេ។ ម៉ាស៊ីនភ្ញៀវ v1 ថ្មីប្រើ `/openai/v1/` ដោយគ្មានកំណែដែលមានកាលបរិច្ឆេទ `api-version`; កុំលាយការកំណត់រចនាសម្ព័ន្ធម៉ាស៊ីនភ្ញៀវទាំងពីរ។

## បញ្ហា Azure AI Search

### បញ្ហា៖ កម្រិតតម្លៃសេវា Search មិនគ្រប់គ្រាន់

**រោគសញ្ញា:**
```
Error: Semantic search requires Basic tier or higher
```

**ដំណោះស្រាយ:**

1. **ប្រើកម្រិតតម្លៃដែលគាំទ្រ:**

Semantic ranker ត្រូវការ Basic ឬខ្ពស់ជាងនេះ។ ការប្តូរពី Free/ទៅ Basic ឬកម្រិតផ្សេងអាចតម្រូវឱ្យបង្កើតសេវា search ថ្មី និងបង្កើត indexes ឡើងវិញ; ការកែ SKU មិនធានាថាអាចធ្វើឱ្យប្រសើរឡើងដោយមិនប្តូរទីតាំងបានទេ។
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

2. **បិទ Semantic Search (ការអភិវឌ្ឍន៍):**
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

### បញ្ហា៖ ការបង្កើត Index បរាជ័យ

**រោគសញ្ញា:**
```
Error: Cannot create index, insufficient permissions
```

**ដំណោះស្រាយ:**

1. **ផ្ទៀងផ្ទាត់សោសេវា Search:**
```bash
# Get search service admin key
az search admin-key show \
  --service-name YOUR_SEARCH_SERVICE \
  --resource-group YOUR_RG
```

2. **ពិនិត្យគ្រោងការណ៍ Index:**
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

3. **ប្រើ Managed Identity:**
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

## បញ្ហាការដាក់ពង្រាយ Container Apps

### បញ្ហា៖ ការបង្កើត Container បរាជ័យ

**រោគសញ្ញា:**
```
Error: Failed to build container image
```

**ដំណោះស្រាយ:**

1. **ពិនិត្យវាក្យសម្ព័ន្ធ Dockerfile:**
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

2. **ផ្ទៀងផ្ទាត់ Dependencies:**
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

3. **បន្ថែម Health Check:**
```python
# main.py - Add health check endpoint
from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
```

### បញ្ហា៖ Container App ចាប់ផ្តើមបរាជ័យ

**រោគសញ្ញា:**
```
Error: Container failed to start within timeout period
```

**ដំណោះស្រាយ:**

1. **បង្កើនពេលអនុញ្ញាតពេលចាប់ផ្តើម:**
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

2. **បង្កើនប្រសិទ្ធភាពការផ្ទុកម៉ូដែល:**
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

## កំហុសក្នុងការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ និងសិទ្ធិ

### បញ្ហា៖ សិទ្ធិ Managed Identity ត្រូវបានបដិសេធ

**រោគសញ្ញា:**
```
Error: Authentication failed for Microsoft Foundry Models Service
```

**ដំណោះស្រាយ:**

1. **ផ្ទៀងផ្ទាត់ការកំណត់តួនាទី:**
```bash
# Check current role assignments
az role assignment list \
  --assignee YOUR_MANAGED_IDENTITY_ID \
  --scope /subscriptions/YOUR_SUBSCRIPTION/resourceGroups/YOUR_RG
```

2. **ផ្តល់តួនាទីដែលត្រូវការ:**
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

3. **សាកល្បងការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ:**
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

ការទទួលបាន Token បញ្ជាក់តែការផ្ទៀងផ្ទាត់អត្តសញ្ញាណប៉ុណ្ណោះ មិនមែនសិទ្ធិហៅប្រើម៉ូដែលទេ។ សាកល្បងប្រតិបត្តិការដែលចង់ប្រើដោយឡែក។ នៅក្នុងម៉ាស៊ីនមូលដ្ឋាន `DefaultAzureCredential` អាចប្រើព័ត៌មានសម្គាល់របស់អ្នកអភិវឌ្ឍន៍; នៅក្នុង Azure សូមផ្ទៀងផ្ទាត់ថាបានជ្រើសរើស managed identity ដែលចង់ប្រើ។

### បញ្ហា៖ ការចូលប្រើ Key Vault ត្រូវបានបដិសេធ

**រោគសញ្ញា:**
```
Error: The user, group or application does not have secrets get permission
```

**ដំណោះស្រាយ:**

1. **ផ្តល់សិទ្ធិ Key Vault:**

ប្រើផ្នែកគោលការណ៍ចូលប្រើខាងក្រោមតែសម្រាប់ vault ដែលមាន `enableRbacAuthorization: false`។ សម្រាប់ vault ដែលបើក RBAC សូមប្រើជម្រើសទី 2; ការបន្ថែមគោលការណ៍ចូលប្រើមិនផ្តល់សិទ្ធិចូលប្រើ data plane ក្នុងរបៀប RBAC ទេ។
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

2. **ប្រើ RBAC ជំនួសគោលការណ៍ចូលប្រើ:**

Vault ត្រូវតែមាន `enableRbacAuthorization: true`; ការផ្លាស់ប្តូរគំរូសិទ្ធិតម្រូវឱ្យមានផែនការផ្ទេរសិទ្ធិចូលប្រើដែលមានស្រាប់។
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

## ការដាក់ពង្រាយម៉ូដែលបរាជ័យ

### បញ្ហា៖ កំណែម៉ូដែលមិនមាន

**រោគសញ្ញា:**
```
Error: Model version 'gpt-4-32k' is not available
```

**ដំណោះស្រាយ:**

1. **ពិនិត្យម៉ូដែលដែលមាន:**
```bash
# List available models
az cognitiveservices account list-models \
  --name YOUR_OPENAI_RESOURCE \
  --resource-group YOUR_RG \
  --query "[].{name:name, version:version}" \
  --output table
```

2. **ជ្រើសរើសម៉ូដែលដែលមានដោយច្បាស់លាស់:**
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

3. **ផ្ទៀងផ្ទាត់ម៉ូដែលមុនពេលដាក់ពង្រាយ:**
```bash
# Management-plane catalog for the actual account
az cognitiveservices account list-models \
  --name YOUR_OPENAI_RESOURCE --resource-group YOUR_RG --output json
# Inspect model/version and supported SKUs; check regional quota separately.
```

## បញ្ហាប្រតិបត្តិការ និងការពង្រីកទំហំ

### បញ្ហា៖ ការឆ្លើយតបមានភាពយឺតយ៉ាវខ្ពស់

**រោគសញ្ញា:**
- រយៈពេលឆ្លើយតប > 30 វិនាទី
- កំហុសអស់ពេល
- បទពិសោធន៍អ្នកប្រើប្រាស់មិនល្អ

**ដំណោះស្រាយ:**

1. **អនុវត្តពេលអស់កំណត់សំណើ:**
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

2. **បន្ថែមឃ្លាំងសម្ងាត់ការឆ្លើយតប:**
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

3. **កំណត់រចនាសម្ព័ន្ធការធ្វើមាត្រដ្ឋានស្វ័យប្រវត្តិ:**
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

### បញ្ហា៖ កំហុសអស់អង្គចងចាំ

**រោគសញ្ញា:**
```
Error: Container killed due to memory limit exceeded
```

**ដំណោះស្រាយ:**

1. **បង្កើនការបែងចែកអង្គចងចាំ:**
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

2. **បង្កើនប្រសិទ្ធភាពការប្រើប្រាស់អង្គចងចាំ:**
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

## ការគ្រប់គ្រងថ្លៃដើម និងកូតា

### បញ្ហា៖ ថ្លៃដើមខ្ពស់មិនរំពឹងទុក

**រោគសញ្ញា:**
- វិក្កយបត្រ Azure ខ្ពស់ជាងការរំពឹងទុក
- ការប្រើ Token លើសពីការប៉ាន់ស្មាន
- ការជូនដំណឹងអំពីថវិកាត្រូវបានកេះ

**ដំណោះស្រាយ:**

1. **អនុវត្តការគ្រប់គ្រងថ្លៃដើម:**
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

ចំនួនរាប់ក្នុងអង្គចងចាំនេះគ្រាន់តែជាឧទាហរណ៍ មិនមែនជាការគ្រប់គ្រងចំណាយប្រចាំខែទេ៖ វាត្រូវបានកំណត់ឡើងវិញនៅពេលចាប់ផ្តើមឡើងវិញ មិនត្រូវបានចែករំលែករវាង replicas ហើយពិនិត្យការប្រើប្រាស់តែក្រោយការហៅប៉ុណ្ណោះ។ កម្រិតកំណត់ពិតប្រាកដត្រូវការការកត់ត្រាទិន្នន័យជាប់លាប់ ការកក់ទុកមុនសំណើដែលមានសុវត្ថិភាពចំពោះការប្រតិបត្តិព្រមគ្នា និងគោលការណ៍កំណត់ឡើងវិញប្រចាំខែ។ ម៉ែត្រអង្គចងចាំរបស់ Container ក៏ត្រូវគិតពីដែនកំណត់ cgroup ផងដែរ; `psutil.virtual_memory()` មិនមែនជាការវាស់វែងដែនកំណត់របស់ Container ដែលអាចទុកចិត្តបានទេ ហើយការប្រមូលសំរាមក៏មិនអនុវត្តដែនកំណត់អង្គចងចាំដែរ។

2. **រៀបចំការជូនដំណឹងអំពីថ្លៃដើម:**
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

ប្រកាស `budgetStartDate` និង `budgetEndDate` នៅក្នុង template របស់អ្នក។ ថវិកាផ្ញើការជូនដំណឹង; វាមិនបញ្ឈប់ធនធាន ឬកំណត់ពិដានចំណាយរឹងទេ។

3. **បង្កើនប្រសិទ្ធភាពការជ្រើសរើសម៉ូដែល:**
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

## ឧបករណ៍ និងបច្ចេកទេសបំបាត់កំហុស

### ពាក្យបញ្ជាបំបាត់កំហុស AZD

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

### ពាក្យបញ្ជា AZD AI Extension សម្រាប់ការវិនិច្ឆ័យ

ប្រសិនបើអ្នកបានដាក់ពង្រាយ agents ដោយប្រើ `azd ai agent init`នោះឧបករណ៍បន្ថែមទាំងនេះអាចប្រើបាន៖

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

> **គន្លឹះ:** ប្រើ `azd infra generate` ដើម្បីសរសេរ IaC ទៅក្នុងថាស ដូច្នេះអ្នកអាចពិនិត្យធនធានដែលបានផ្តល់ជាក់ស្តែងបាន។ វាមានប្រយោជន៍ខ្លាំងសម្រាប់បំបាត់កំហុសបញ្ហាការកំណត់រចនាសម្ព័ន្ធធនធាន។ សូមមើល [ឯកសារយោង AZD AI CLI](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) សម្រាប់ព័ត៌មានលម្អិតទាំងអស់។

**ការវិនិច្ឆ័យលំហូរការងារ GA (2026-11-09):** ផ្ទៀងផ្ទាត់ថា `azd version` យ៉ាងហោចណាស់ជា 1.37.0 ហើយពិនិត្យ `azd ext list --installed`។ ធ្វើបច្ចុប្បន្នភាព core CLI ជាមុនដោយប្រើ `azd update` ឬកម្មវិធីដំឡើងរបស់វា បន្ទាប់មកធ្វើបច្ចុប្បន្នភាព bundle ដោយប្រើ `azd ext upgrade microsoft.foundry`។ សម្រាប់បញ្ហាមូលដ្ឋាន សូមពិនិត្យ uv បច្ចុប្បន្ន, Python 3.13+ សម្រាប់គំរូមូលដ្ឋាន, `PYTHONNOUSERSITE: "1"` នៅក្នុងការកំណត់រចនាសម្ព័ន្ធសេវាកម្មរបស់វា និងព័ត៌មានសម្គាល់ Azure ដែលប្រើដោយ `DefaultAzureCredential`។ ទុក `azd ai agent run` ឱ្យដំណើរការ ខណៈពេលហៅ `--local` ពី terminal ទីពីរនៅក្នុងថតគម្រោង។

ការផ្តល់ធនធានបានជោគជ័យ មិនបញ្ជាក់ថាអ្នកអភិវឌ្ឍន៍មានសិទ្ធិ data-plane ទេ។ ពិនិត្យការព្រមាន RBAC និង [តារាងសិទ្ធិរបស់ hosted-agent](https://learn.microsoft.com/azure/foundry/agents/concepts/hosted-agent-permissions)។ ការអស់ពេលមិនបញ្ជាក់ថាការដាក់ពង្រាយបរាជ័យទេ៖ ពិនិត្យកំណែដែលបានសាកល្បង និងកំណត់ហេតុ មុនពេលសាកល្បងម្តងទៀត។ agents ជំនាន់មុន beta.23 បានកែលម្អការព្រមានទាំងនេះ និងលទ្ធផល A2A; ការកែតម្រូវប្រវត្តិសាស្ត្រទាំងនោះត្រូវបានពិពណ៌នានៅក្នុង [កំណត់ចំណាំចេញផ្សាយ](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes)មិនមែនជាតម្រូវការឱ្យដំឡើង beta នោះទេ។

ប្រសិនបើ `azd ai eval` មិនមានទេ សូមដំឡើង `azure.ai.evaluations` ដោយឡែក; GA bundle មិនរួមបញ្ចូលវាទេ។ ប្រសិនបើពាក្យបញ្ជាវាយតម្លៃ agent ក្នុងមេរៀនចាស់បង្ហាញតែការណែនាំអំពីការផ្លាស់ប្តូរ សូមប្រើ `azd ai eval` លំហូរការងារដោយឡែក។ ការបង្កើនប្រសិទ្ធភាព `--config` លែងទទួលយកឯកសារវាយតម្លៃចាស់ទៀតហើយ។ សូមមើល [ការផ្លាស់ប្តូរការវាយតម្លៃ](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) និង [ការផ្លាស់ប្តូរការបង្កើនប្រសិទ្ធភាព](../chapter-08-production/production-ai-practices.md#optimization-configuration-migration).

### ការបំបាត់កំហុសកម្មវិធី

1. **ការកត់ត្រាកំណត់ហេតុមានរចនាសម្ព័ន្ធ:**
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

2. **ចំណុចបញ្ចប់ Health Check:**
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

3. **ការត្រួតពិនិត្យប្រតិបត្តិការ:**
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

## កូដកំហុសទូទៅ និងដំណោះស្រាយ

| កូដកំហុស | ការពិពណ៌នា | ដំណោះស្រាយ |
|------------|-------------|----------|
| 401 | មិនបានផ្ទៀងផ្ទាត់អត្តសញ្ញាណ | ពិនិត្យសោ API និងការកំណត់រចនាសម្ព័ន្ធ managed identity |
| 403 | ហាមឃាត់ | ផ្ទៀងផ្ទាត់ការកំណត់តួនាទី RBAC |
| 429 | លើសកំណត់អត្រា | អនុវត្តតក្កវិធីសាកល្បងម្តងទៀតដោយបង្កើនពេលរង់ចាំជាបន្តបន្ទាប់ |
| 500 | កំហុសម៉ាស៊ីនមេខាងក្នុង | ពិនិត្យស្ថានភាព និងកំណត់ហេតុនៃការដាក់ពង្រាយម៉ូដែល |
| 503 | សេវាកម្មមិនអាចប្រើបាន | ផ្ទៀងផ្ទាត់ស្ថានភាពសេវាកម្ម និងភាពអាចរកបានតាមតំបន់ |

## ជំហានបន្ទាប់

1. **ពិនិត្យមើល [មគ្គុទ្ទេសក៍ការដាក់ពង្រាយម៉ូដែល AI](../chapter-02-ai-development/ai-model-deployment.md)** សម្រាប់ការអនុវត្តល្អបំផុតក្នុងការដាក់ពង្រាយ
2. **បញ្ចប់ [ការអនុវត្ត AI សម្រាប់ផលិតកម្ម](../chapter-08-production/production-ai-practices.md)** សម្រាប់ដំណោះស្រាយដែលត្រៀមរួចសម្រាប់សហគ្រាស
3. **ចូលរួមក្នុង [Microsoft Foundry Discord](https://aka.ms/foundry/discord)** ដើម្បីទទួលបានជំនួយពីសហគមន៍
4. **ដាក់ស្នើបញ្ហា** ទៅកាន់ [ឃ្លាំង AZD GitHub](https://github.com/Azure/azure-dev) សម្រាប់បញ្ហាជាក់លាក់របស់ AZD

## ធនធាន

- [ការដោះស្រាយបញ្ហាកូតា និងការកំណត់អត្រារបស់ Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/quota)
- [ការដោះស្រាយបញ្ហា Container Apps](https://learn.microsoft.com/azure/container-apps/troubleshooting)
- [ការដោះស្រាយបញ្ហា Azure AI Search](https://learn.microsoft.com/azure/search/search-monitor-logs)
- [**ជំនាញ Azure Diagnostics Agent**](https://skills.sh/microsoft/github-copilot-for-azure/azure-diagnostics) - ដំឡើងជំនាញដោះស្រាយបញ្ហា Azure ក្នុងកម្មវិធីកែសម្រួលកូដរបស់អ្នក៖ `npx skills add microsoft/github-copilot-for-azure`

---

**ការរុករកជំពូក:**
- **📚 ទំព័រដើមវគ្គសិក្សា**: [AZD សម្រាប់អ្នកចាប់ផ្តើម](../../README.md)
- **📖 ជំពូកបច្ចុប្បន្ន**: ជំពូកទី 7 - ការដោះស្រាយបញ្ហា និងការបំបាត់កំហុស
- **⬅️ មុន**: [មគ្គុទ្ទេសក៍បំបាត់កំហុស](debugging.md)
- **➡️ ជំពូកបន្ទាប់**: [ជំពូកទី 8៖ លំនាំសម្រាប់ផលិតកម្ម និងសហគ្រាស](../chapter-08-production/production-ai-practices.md)
- **🤖 ពាក់ព័ន្ធ**: [ជំពូកទី 2៖ ការអភិវឌ្ឍន៍ផ្តោតលើ AI ជាដំបូង](../chapter-02-ai-development/microsoft-foundry-integration.md)
- **📖 ឯកសារយោង**: [ការដោះស្រាយបញ្ហា Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/troubleshoot)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->