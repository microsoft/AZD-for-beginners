# AI-ਵਿਸ਼ੇਸ਼ ਸਮੱਸਿਆ-ਨਿਵਾਰਣ ਗਾਈਡ

**ਅਧਿਆਇ ਨੈਵੀਗੇਸ਼ਨ:**
- **📚 ਕੋਰਸ ਮੁੱਖ ਪੰਨਾ**: [ਸ਼ੁਰੂਆਤੀਆਂ ਲਈ AZD](../../README.md)
- **📖 ਮੌਜੂਦਾ ਅਧਿਆਇ**: ਅਧਿਆਇ 7 - ਸਮੱਸਿਆ-ਨਿਵਾਰਣ ਅਤੇ ਡੀਬੱਗਿੰਗ
- **⬅️ ਪਿਛਲਾ**: [ਡੀਬੱਗਿੰਗ ਗਾਈਡ](debugging.md)
- **➡️ ਅਗਲਾ ਅਧਿਆਇ**: [ਅਧਿਆਇ 8: ਉਤਪਾਦਨ ਅਤੇ ਐਂਟਰਪ੍ਰਾਈਜ਼ ਪੈਟਰਨ](../chapter-08-production/production-ai-practices.md)
- **🤖 ਸੰਬੰਧਿਤ**: [ਅਧਿਆਇ 2: AI-ਪਹਿਲਾਂ ਵਿਕਾਸ](../chapter-02-ai-development/microsoft-foundry-integration.md)

ਇਹ ਵਿਸਤ੍ਰਿਤ ਸਮੱਸਿਆ-ਨਿਵਾਰਣ ਗਾਈਡ, AZD ਨਾਲ AI ਹੱਲ ਤੈਨਾਤ ਕਰਦੇ ਸਮੇਂ ਆਉਣ ਵਾਲੀਆਂ ਆਮ ਸਮੱਸਿਆਵਾਂ ਬਾਰੇ ਦੱਸਦੀ ਹੈ ਅਤੇ Azure AI ਸੇਵਾਵਾਂ ਲਈ ਖਾਸ ਹੱਲ ਅਤੇ ਡੀਬੱਗਿੰਗ ਤਕਨੀਕਾਂ ਦਿੰਦੀ ਹੈ।

> **ਦਾਇਰਾ:** ਕਮਾਂਡਾਂ ਵਿੱਚ ਉਦਾਹਰਨ ਵਜੋਂ ਸਰੋਤਾਂ ਦੇ ਨਾਮ ਵਰਤੇ ਗਏ ਹਨ; ਉਨ੍ਹਾਂ ਨੂੰ ਬਦਲੋ ਅਤੇ ਸਹੀ ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਚੁਣੋ। Bicep ਬਲਾਕ ਮੌਜੂਦਾ ਟੈਂਪਲੇਟ ਵਿੱਚ ਜੋੜਨ ਲਈ ਹਿੱਸੇ ਹਨ, ਇਕੱਲੇ ਤੈਨਾਤ ਕਰਨ ਲਈ ਨਹੀਂ। Python ਸਨਿੱਪਟਾਂ ਲਈ ਦੱਸੇ ਗਏ SDK ਅਤੇ ਐਪਲੀਕੇਸ਼ਨ ਸੰਰਚਨਾ ਦੀ ਲੋੜ ਹੈ। ਇਸ ਸਮੀਖਿਆ ਲਈ Azure ਉੱਤੇ ਕੋਈ ਲਾਈਵ ਤੈਨਾਤੀ ਨਹੀਂ ਕੀਤੀ ਗਈ।

## ਵਿਸ਼ਾ-ਸੂਚੀ

- [Microsoft Foundry Models ਸੇਵਾ ਦੀਆਂ ਸਮੱਸਿਆਵਾਂ](#microsoft-foundry-models-service-issues)
- [Azure AI Search ਦੀਆਂ ਸਮੱਸਿਆਵਾਂ](#azure-ai-search-problems)
- [Container Apps ਤੈਨਾਤੀ ਦੀਆਂ ਸਮੱਸਿਆਵਾਂ](#container-apps-deployment-issues)
- [ਪ੍ਰਮਾਣੀਕਰਨ ਅਤੇ ਅਨੁਮਤੀ ਦੀਆਂ ਗਲਤੀਆਂ](#authentication-and-permission-errors)
- [ਮਾਡਲ ਤੈਨਾਤੀ ਦੀਆਂ ਅਸਫਲਤਾਵਾਂ](#model-deployment-failures)
- [ਕਾਰਗੁਜ਼ਾਰੀ ਅਤੇ ਸਕੇਲਿੰਗ ਦੀਆਂ ਸਮੱਸਿਆਵਾਂ](#performance-and-scaling-issues)
- [ਲਾਗਤ ਅਤੇ ਕੋਟਾ ਪ੍ਰਬੰਧਨ](#cost-and-quota-management)
- [ਡੀਬੱਗਿੰਗ ਦੇ ਸਾਧਨ ਅਤੇ ਤਕਨੀਕਾਂ](#debugging-tools-and-techniques)

## Microsoft Foundry Models ਸੇਵਾ ਦੀਆਂ ਸਮੱਸਿਆਵਾਂ

### ਸਮੱਸਿਆ: ਖੇਤਰ ਵਿੱਚ OpenAI ਸੇਵਾ ਉਪਲਬਧ ਨਹੀਂ

**ਲੱਛਣ:**
```
Error: The requested resource type is not available in the location 'westus'
```

**ਕਾਰਨ:**
- ਚੁਣੇ ਹੋਏ ਖੇਤਰ ਵਿੱਚ Microsoft Foundry Models ਉਪਲਬਧ ਨਹੀਂ
- ਤਰਜੀਹੀ ਖੇਤਰਾਂ ਵਿੱਚ ਕੋਟਾ ਖਤਮ ਹੋ ਗਿਆ
- ਖੇਤਰੀ ਸਮਰੱਥਾ ਦੀਆਂ ਪਾਬੰਦੀਆਂ

**ਹੱਲ:**

1. **ਖੇਤਰ ਦੀ ਉਪਲਬਧਤਾ ਦੀ ਜਾਂਚ ਕਰੋ:**
```bash
# Inspect model/deployment-type offerings in a candidate region
az cognitiveservices model list --location eastus2 --output json
# Availability in the catalog does not guarantee quota or physical capacity.
```

2. **AZD ਸੰਰਚਨਾ ਅੱਪਡੇਟ ਕਰੋ:**
```bash
# For a new environment: choose a supported region with available quota
azd env set AZURE_LOCATION eastus2
# Templates with a separate model-location parameter must wire that value
# through infra/main.parameters.json as documented by the template.
```

3. **ਵਿਕਲਪਕ ਖੇਤਰ ਵਰਤੋ:**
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

### ਸਮੱਸਿਆ: ਮਾਡਲ ਤੈਨਾਤੀ ਦਾ ਕੋਟਾ ਪਾਰ ਹੋ ਗਿਆ

**ਲੱਛਣ:**
```
Error: Deployment failed due to insufficient quota
```

**ਹੱਲ:**

1. **ਮੌਜੂਦਾ ਕੋਟੇ ਦੀ ਜਾਂਚ ਕਰੋ:**
```bash
# Check quota usage
az cognitiveservices usage list \
  --location eastus2 --output table
```

2. **ਕੋਟਾ ਵਧਾਉਣ ਦੀ ਬੇਨਤੀ ਕਰੋ:**
ਪ੍ਰਭਾਵਿਤ ਸਬਸਕ੍ਰਿਪਸ਼ਨ, ਖੇਤਰ, ਮਾਡਲ ਅਤੇ ਤੈਨਾਤੀ ਕਿਸਮ ਲਈ Foundry ਪੋਰਟਲ ਦਾ ਕੋਟਾ ਪ੍ਰਬੰਧਨ ਵਰਕਫਲੋ ਵਰਤੋ। ਵੇਖੋ [ਅਧਿਕਾਰਤ ਕੋਟਾ ਮਾਰਗਦਰਸ਼ਨ](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/quota)। VM ਕੋਟੇ ਦੀ ਬੇਨਤੀ ਨਾਲ ਮਾਡਲ ਕੋਟਾ ਨਹੀਂ ਵਧਦਾ।

3. **ਮਾਡਲ ਸਮਰੱਥਾ ਨੂੰ ਅਨੁਕੂਲ ਬਣਾਓ:**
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

### ਸਮੱਸਿਆ: API ਸੰਸਕਰਣ ਅਵੈਧ ਹੈ

**ਲੱਛਣ:**
```
Error: The API version '2023-05-15' is not available for OpenAI
```

**ਹੱਲ:**

1. **ਸਮਰਥਿਤ API ਸੰਸਕਰਣ ਵਰਤੋ:**
```python
# Stable dated Azure OpenAI data-plane API, where supported by your feature
AZURE_OPENAI_API_VERSION = "2024-10-21"
```

2. **API ਸੰਸਕਰਣ ਦੀ ਅਨੁਕੂਲਤਾ ਜਾਂਚੋ:**
ਵੇਖੋ [Azure OpenAI API ਜੀਵਨ-ਚੱਕਰ ਸੰਦਰਭ](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle)। ARM ਸਰੋਤ-ਪ੍ਰਦਾਤਾ ਦੇ API ਸੰਸਕਰਣਾਂ ਵਿੱਚ **ਨਹੀਂ** ਇਨਫਰੈਂਸ/ਡੇਟਾ-ਪਲੇਨ API ਸੰਸਕਰਣਾਂ ਦੀ ਸੂਚੀ ਨਹੀਂ ਹੁੰਦੀ। ਨਵੇਂ v1 ਕਲਾਇੰਟ ਵਰਤਦੇ ਹਨ `/openai/v1/` ਬਿਨਾਂ ਮਿਤੀ ਵਾਲੇ `api-version`; ਦੋਵੇਂ ਕਲਾਇੰਟ ਸੰਰਚਨਾਵਾਂ ਨੂੰ ਮਿਲਾ ਕੇ ਨਾ ਵਰਤੋ।

## Azure AI Search ਦੀਆਂ ਸਮੱਸਿਆਵਾਂ

### ਸਮੱਸਿਆ: Search ਸੇਵਾ ਦੀ ਕੀਮਤ-ਟੀਅਰ ਨਾਕਾਫ਼ੀ ਹੈ

**ਲੱਛਣ:**
```
Error: Semantic search requires Basic tier or higher
```

**ਹੱਲ:**

1. **ਸਮਰਥਿਤ ਕੀਮਤ-ਟੀਅਰ ਵਰਤੋ:**

Semantic ranker ਲਈ Basic ਜਾਂ ਇਸ ਤੋਂ ਉੱਚਾ ਟੀਅਰ ਲੋੜੀਂਦਾ ਹੈ। Free ਤੋਂ/Basic ਜਾਂ ਕਿਸੇ ਹੋਰ ਟੀਅਰ ਉੱਤੇ ਜਾਣ ਲਈ ਨਵੀਂ search ਸੇਵਾ ਬਣਾਉਣੀ ਅਤੇ ਇੰਡੈਕਸ ਮੁੜ ਬਣਾਉਣੇ ਪੈ ਸਕਦੇ ਹਨ; SKU ਬਦਲਣ ਨਾਲ ਬਿਨਾਂ ਮੁੜ-ਤੈਨਾਤੀ ਅੱਪਗ੍ਰੇਡ ਹੋਣ ਦੀ ਗਾਰੰਟੀ ਨਹੀਂ।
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

2. **Semantic Search ਬੰਦ ਕਰੋ (ਵਿਕਾਸ):**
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

### ਸਮੱਸਿਆ: ਇੰਡੈਕਸ ਬਣਾਉਣ ਵਿੱਚ ਅਸਫਲਤਾ

**ਲੱਛਣ:**
```
Error: Cannot create index, insufficient permissions
```

**ਹੱਲ:**

1. **Search ਸੇਵਾ ਦੀਆਂ ਕੁੰਜੀਆਂ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ:**
```bash
# Get search service admin key
az search admin-key show \
  --service-name YOUR_SEARCH_SERVICE \
  --resource-group YOUR_RG
```

2. **ਇੰਡੈਕਸ ਸਕੀਮਾ ਦੀ ਜਾਂਚ ਕਰੋ:**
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

3. **Managed Identity ਵਰਤੋ:**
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

## Container Apps ਤੈਨਾਤੀ ਦੀਆਂ ਸਮੱਸਿਆਵਾਂ

### ਸਮੱਸਿਆ: ਕੰਟੇਨਰ ਬਿਲਡ ਅਸਫਲਤਾਵਾਂ

**ਲੱਛਣ:**
```
Error: Failed to build container image
```

**ਹੱਲ:**

1. **Dockerfile ਸਿੰਟੈਕਸ ਦੀ ਜਾਂਚ ਕਰੋ:**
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

2. **ਨਿਰਭਰਤਾਵਾਂ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ:**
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

3. **ਹੈਲਥ ਚੈੱਕ ਸ਼ਾਮਲ ਕਰੋ:**
```python
# main.py - Add health check endpoint
from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
```

### ਸਮੱਸਿਆ: Container App ਸ਼ੁਰੂ ਹੋਣ ਵਿੱਚ ਅਸਫਲਤਾਵਾਂ

**ਲੱਛਣ:**
```
Error: Container failed to start within timeout period
```

**ਹੱਲ:**

1. **ਸ਼ੁਰੂਆਤੀ ਟਾਈਮਆਉਟ ਵਧਾਓ:**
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

2. **ਮਾਡਲ ਲੋਡਿੰਗ ਨੂੰ ਅਨੁਕੂਲ ਬਣਾਓ:**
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

## ਪ੍ਰਮਾਣੀਕਰਨ ਅਤੇ ਅਨੁਮਤੀ ਦੀਆਂ ਗਲਤੀਆਂ

### ਸਮੱਸਿਆ: Managed Identity ਦੀ ਅਨੁਮਤੀ ਰੱਦ ਹੋਈ

**ਲੱਛਣ:**
```
Error: Authentication failed for Microsoft Foundry Models Service
```

**ਹੱਲ:**

1. **ਭੂਮਿਕਾ ਅਸਾਈਨਮੈਂਟਾਂ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ:**
```bash
# Check current role assignments
az role assignment list \
  --assignee YOUR_MANAGED_IDENTITY_ID \
  --scope /subscriptions/YOUR_SUBSCRIPTION/resourceGroups/YOUR_RG
```

2. **ਲੋੜੀਂਦੀਆਂ ਭੂਮਿਕਾਵਾਂ ਅਸਾਈਨ ਕਰੋ:**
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

3. **ਪ੍ਰਮਾਣੀਕਰਨ ਦੀ ਜਾਂਚ ਕਰੋ:**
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

ਟੋਕਨ ਪ੍ਰਾਪਤ ਹੋਣਾ ਪ੍ਰਮਾਣੀਕਰਨ ਦੀ ਪੁਸ਼ਟੀ ਕਰਦਾ ਹੈ, ਮਾਡਲ ਚਲਾਉਣ ਦੀ ਅਨੁਮਤੀ ਦੀ ਨਹੀਂ। ਇੱਛਿਤ ਕਾਰਵਾਈ ਨੂੰ ਵੱਖਰੇ ਤੌਰ 'ਤੇ ਜਾਂਚੋ। ਸਥਾਨਕ ਤੌਰ 'ਤੇ, `DefaultAzureCredential` ਡਿਵੈਲਪਰ ਦੇ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਵਰਤੇ ਜਾ ਸਕਦੇ ਹਨ; Azure ਵਿੱਚ ਜਾਂਚੋ ਕਿ ਇੱਛਿਤ managed identity ਚੁਣੀ ਗਈ ਹੈ।

### ਸਮੱਸਿਆ: Key Vault ਤੱਕ ਪਹੁੰਚ ਰੱਦ ਹੋਈ

**ਲੱਛਣ:**
```
Error: The user, group or application does not have secrets get permission
```

**ਹੱਲ:**

1. **Key Vault ਦੀਆਂ ਅਨੁਮਤੀਆਂ ਦਿਓ:**

ਹੇਠਾਂ ਦਿੱਤਾ access-policy ਹਿੱਸਾ ਸਿਰਫ਼ ਉਸ vault ਲਈ ਵਰਤੋ ਜਿਸ ਵਿੱਚ `enableRbacAuthorization: false`। RBAC-ਸਮਰਥਿਤ vault ਲਈ ਵਿਕਲਪ 2 ਵਰਤੋ; RBAC ਮੋਡ ਵਿੱਚ access policy ਜੋੜਨ ਨਾਲ ਡੇਟਾ-ਪਲੇਨ ਤੱਕ ਪਹੁੰਚ ਨਹੀਂ ਮਿਲਦੀ।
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

2. **Access Policies ਦੀ ਥਾਂ RBAC ਵਰਤੋ:**

Vault ਵਿੱਚ ਇਹ ਹੋਣਾ ਲਾਜ਼ਮੀ ਹੈ `enableRbacAuthorization: true`; ਅਨੁਮਤੀ ਮਾਡਲ ਬਦਲਣ ਲਈ ਮੌਜੂਦਾ ਪਹੁੰਚ ਦੀ ਯੋਜਨਾਬੱਧ ਮਾਈਗ੍ਰੇਸ਼ਨ ਲੋੜੀਂਦੀ ਹੈ।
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

## ਮਾਡਲ ਤੈਨਾਤੀ ਦੀਆਂ ਅਸਫਲਤਾਵਾਂ

### ਸਮੱਸਿਆ: ਮਾਡਲ ਸੰਸਕਰਣ ਉਪਲਬਧ ਨਹੀਂ

**ਲੱਛਣ:**
```
Error: Model version 'gpt-4-32k' is not available
```

**ਹੱਲ:**

1. **ਉਪਲਬਧ ਮਾਡਲਾਂ ਦੀ ਜਾਂਚ ਕਰੋ:**
```bash
# List available models
az cognitiveservices account list-models \
  --name YOUR_OPENAI_RESOURCE \
  --resource-group YOUR_RG \
  --query "[].{name:name, version:version}" \
  --output table
```

2. **ਉਪਲਬਧ ਮਾਡਲ ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ ਚੁਣੋ:**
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

3. **ਤੈਨਾਤੀ ਤੋਂ ਪਹਿਲਾਂ ਮਾਡਲ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ:**
```bash
# Management-plane catalog for the actual account
az cognitiveservices account list-models \
  --name YOUR_OPENAI_RESOURCE --resource-group YOUR_RG --output json
# Inspect model/version and supported SKUs; check regional quota separately.
```

## ਕਾਰਗੁਜ਼ਾਰੀ ਅਤੇ ਸਕੇਲਿੰਗ ਦੀਆਂ ਸਮੱਸਿਆਵਾਂ

### ਸਮੱਸਿਆ: ਜਵਾਬਾਂ ਵਿੱਚ ਵੱਧ ਦੇਰੀ

**ਲੱਛਣ:**
- ਜਵਾਬ ਦੇਣ ਦਾ ਸਮਾਂ > 30 ਸਕਿੰਟ
- ਟਾਈਮਆਉਟ ਗਲਤੀਆਂ
- ਮਾੜਾ ਯੂਜ਼ਰ ਅਨੁਭਵ

**ਹੱਲ:**

1. **ਬੇਨਤੀ ਟਾਈਮਆਉਟ ਲਾਗੂ ਕਰੋ:**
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

2. **ਜਵਾਬਾਂ ਦੀ ਕੈਸ਼ਿੰਗ ਸ਼ਾਮਲ ਕਰੋ:**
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

3. **ਆਟੋ-ਸਕੇਲਿੰਗ ਸੰਰਚਿਤ ਕਰੋ:**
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

### ਸਮੱਸਿਆ: ਮੈਮੋਰੀ ਖਤਮ ਹੋਣ ਦੀਆਂ ਗਲਤੀਆਂ

**ਲੱਛਣ:**
```
Error: Container killed due to memory limit exceeded
```

**ਹੱਲ:**

1. **ਮੈਮੋਰੀ ਅਲਾਟਮੈਂਟ ਵਧਾਓ:**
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

2. **ਮੈਮੋਰੀ ਦੀ ਵਰਤੋਂ ਨੂੰ ਅਨੁਕੂਲ ਬਣਾਓ:**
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

## ਲਾਗਤ ਅਤੇ ਕੋਟਾ ਪ੍ਰਬੰਧਨ

### ਸਮੱਸਿਆ: ਅਚਾਨਕ ਵੱਧ ਲਾਗਤਾਂ

**ਲੱਛਣ:**
- Azure ਦਾ ਬਿੱਲ ਉਮੀਦ ਤੋਂ ਵੱਧ
- ਟੋਕਨ ਦੀ ਵਰਤੋਂ ਅੰਦਾਜ਼ੇ ਤੋਂ ਵੱਧ
- ਬਜਟ ਚੇਤਾਵਨੀਆਂ ਚਾਲੂ ਹੋਈਆਂ

**ਹੱਲ:**

1. **ਲਾਗਤ ਨਿਯੰਤਰਣ ਲਾਗੂ ਕਰੋ:**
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

ਇਹ ਇਨ-ਮੈਮਰੀ ਕਾਊਂਟਰ ਸਿਰਫ਼ ਸਮਝਾਉਣ ਲਈ ਹੈ, ਮਹੀਨਾਵਾਰ ਖਰਚ ਨਿਯੰਤਰਣ ਨਹੀਂ: ਇਹ ਰੀਸਟਾਰਟ ਹੋਣ 'ਤੇ ਰੀਸੈੱਟ ਹੋ ਜਾਂਦਾ ਹੈ, ਕਈ ਰੈਪਲਿਕਾਵਾਂ ਵਿੱਚ ਸਾਂਝਾ ਨਹੀਂ ਹੁੰਦਾ ਅਤੇ ਵਰਤੋਂ ਦੀ ਜਾਂਚ ਸਿਰਫ਼ ਕਾਲ ਤੋਂ ਬਾਅਦ ਕਰਦਾ ਹੈ। ਅਸਲੀ ਸੀਮਾ ਲਈ ਟਿਕਾਊ ਲੇਖਾ-ਜੋਖਾ, ਬੇਨਤੀਆਂ ਤੋਂ ਪਹਿਲਾਂ ਸਮਕਾਲੀ-ਸੁਰੱਖਿਅਤ ਰਿਜ਼ਰਵੇਸ਼ਨ ਅਤੇ ਮਹੀਨਾਵਾਰ ਰੀਸੈੱਟ ਨੀਤੀ ਲੋੜੀਂਦੀ ਹੈ। ਕੰਟੇਨਰ ਮੈਮੋਰੀ ਮੈਟ੍ਰਿਕਸ ਵਿੱਚ cgroup ਸੀਮਾਵਾਂ ਦਾ ਵੀ ਧਿਆਨ ਰੱਖਣਾ ਲਾਜ਼ਮੀ ਹੈ; `psutil.virtual_memory()` ਕੰਟੇਨਰ-ਸੀਮਾ ਨੂੰ ਭਰੋਸੇਯੋਗ ਢੰਗ ਨਾਲ ਨਹੀਂ ਮਾਪਦਾ, ਅਤੇ garbage collection ਮੈਮੋਰੀ ਦੀ ਹੱਦ ਲਾਗੂ ਨਹੀਂ ਕਰਦਾ।

2. **ਲਾਗਤ ਚੇਤਾਵਨੀਆਂ ਸੈੱਟ ਅੱਪ ਕਰੋ:**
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

ਆਪਣੇ ਟੈਂਪਲੇਟ ਵਿੱਚ `budgetStartDate` ਅਤੇ `budgetEndDate` ਘੋਸ਼ਿਤ ਕਰੋ। ਬਜਟ ਸੂਚਨਾਵਾਂ ਭੇਜਦੇ ਹਨ; ਉਹ ਸਰੋਤਾਂ ਨੂੰ ਰੋਕਦੇ ਜਾਂ ਖਰਚ ਦੀ ਸਖ਼ਤ ਹੱਦ ਲਾਗੂ ਨਹੀਂ ਕਰਦੇ।

3. **ਮਾਡਲ ਦੀ ਚੋਣ ਨੂੰ ਅਨੁਕੂਲ ਬਣਾਓ:**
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

## ਡੀਬੱਗਿੰਗ ਦੇ ਸਾਧਨ ਅਤੇ ਤਕਨੀਕਾਂ

### AZD ਡੀਬੱਗਿੰਗ ਕਮਾਂਡਾਂ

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

### ਜਾਂਚ ਲਈ AZD AI ਐਕਸਟੈਂਸ਼ਨ ਕਮਾਂਡਾਂ

ਜੇ ਤੁਸੀਂ ਏਜੰਟ ਤੈਨਾਤ ਕੀਤੇ ਹਨ, ਤਾਂ `azd ai agent init`ਇਹ ਵਾਧੂ ਸਾਧਨ ਉਪਲਬਧ ਹਨ:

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

> **ਸੁਝਾਅ:** ਵਰਤੋ `azd infra generate` IaC ਨੂੰ ਡਿਸਕ 'ਤੇ ਲਿਖਣ ਲਈ, ਤਾਂ ਜੋ ਤੁਸੀਂ ਜਾਂਚ ਸਕੋ ਕਿ ਅਸਲ ਵਿੱਚ ਕਿਹੜੇ ਸਰੋਤ ਤਿਆਰ ਕੀਤੇ ਗਏ ਸਨ। ਸਰੋਤ ਸੰਰਚਨਾ ਦੀਆਂ ਸਮੱਸਿਆਵਾਂ ਡੀਬੱਗ ਕਰਦੇ ਸਮੇਂ ਇਹ ਬਹੁਤ ਕੰਮ ਆਉਂਦਾ ਹੈ। ਪੂਰੇ ਵੇਰਵਿਆਂ ਲਈ ਵੇਖੋ [AZD AI CLI ਸੰਦਰਭ](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) ।

**GA ਵਰਕਫਲੋ ਜਾਂਚ (2026-11-09):** ਪੁਸ਼ਟੀ ਕਰੋ ਕਿ `azd version` ਘੱਟੋ-ਘੱਟ 1.37.0 ਹੈ ਅਤੇ `azd ext list --installed`ਦੀ ਜਾਂਚ ਕਰੋ। ਪਹਿਲਾਂ core CLI ਨੂੰ `azd update` ਜਾਂ ਇਸ ਦੇ installer ਨਾਲ ਅੱਪਡੇਟ ਕਰੋ, ਫਿਰ bundle ਨੂੰ `azd ext upgrade microsoft.foundry`ਨਾਲ ਅੱਪਡੇਟ ਕਰੋ। ਸਥਾਨਕ ਅਸਫਲਤਾਵਾਂ ਲਈ ਮੌਜੂਦਾ uv, ਮੁੱਢਲੇ ਨਮੂਨੇ ਲਈ Python 3.13+, `PYTHONNOUSERSITE: "1"` ਦੀ ਸੇਵਾ ਸੰਰਚਨਾ ਵਿੱਚ, ਅਤੇ ਵਰਤੇ ਗਏ Azure ਪ੍ਰਮਾਣ-ਪੱਤਰਾਂ ਦੀ ਜਾਂਚ ਕਰੋ `DefaultAzureCredential`। `azd ai agent run` ਨੂੰ ਚੱਲਦਾ ਰੱਖੋ ਅਤੇ ਪ੍ਰੋਜੈਕਟ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ ਦੂਜੇ ਟਰਮੀਨਲ ਤੋਂ ਚਲਾਓ `--local` ।

ਪ੍ਰੋਵਿਜ਼ਨਿੰਗ ਦੀ ਸਫਲਤਾ ਇਸ ਗੱਲ ਦੀ ਪੁਸ਼ਟੀ ਨਹੀਂ ਕਰਦੀ ਕਿ ਡਿਵੈਲਪਰ ਕੋਲ ਡੇਟਾ-ਪਲੇਨ ਦੀ ਪਹੁੰਚ ਹੈ। RBAC ਚੇਤਾਵਨੀਆਂ ਅਤੇ [ਹੋਸਟ ਕੀਤੇ ਏਜੰਟਾਂ ਦੀ ਅਨੁਮਤੀ ਸਾਰਣੀ](https://learn.microsoft.com/azure/foundry/agents/concepts/hosted-agent-permissions)ਦੀ ਸਮੀਖਿਆ ਕਰੋ। ਟਾਈਮਆਉਟ ਨਾਲ ਤੈਨਾਤੀ ਦੀ ਅਸਫਲਤਾ ਸਾਬਤ ਨਹੀਂ ਹੁੰਦੀ: ਮੁੜ ਕੋਸ਼ਿਸ਼ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਕੋਸ਼ਿਸ਼ ਕੀਤੇ ਸੰਸਕਰਣ ਅਤੇ ਲੌਗਾਂ ਦੀ ਜਾਂਚ ਕਰੋ। ਪਹਿਲਾਂ ਦੇ agents beta.23 ਵਿੱਚ ਇਨ੍ਹਾਂ ਚੇਤਾਵਨੀਆਂ ਅਤੇ A2A ਆਉਟਪੁੱਟ ਨੂੰ ਸੁਧਾਰਿਆ ਗਿਆ ਸੀ; ਉਹ ਪੁਰਾਣੇ ਸੁਧਾਰ [ਰੀਲੀਜ਼ ਨੋਟਾਂ](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes)ਵਿੱਚ ਦਰਜ ਹਨ, ਨਾ ਕਿ ਉਸ ਬੀਟਾ ਨੂੰ ਇੰਸਟਾਲ ਕਰਨ ਦੀ ਲੋੜ ਵਜੋਂ।

ਜੇ `azd ai eval` ਉਪਲਬਧ ਨਹੀਂ ਹੈ, ਤਾਂ `azure.ai.evaluations` ਨੂੰ ਵੱਖਰੇ ਤੌਰ 'ਤੇ ਇੰਸਟਾਲ ਕਰੋ; GA bundle ਵਿੱਚ ਇਹ ਸ਼ਾਮਲ ਨਹੀਂ ਹੈ। ਜੇ ਕਿਸੇ ਪੁਰਾਣੇ ਟਿਊਟੋਰਿਅਲ ਦੀ agent-evaluation ਕਮਾਂਡ ਸਿਰਫ਼ ਮਾਈਗ੍ਰੇਸ਼ਨ ਬਾਰੇ ਹਦਾਇਤ ਦਿਖਾਉਂਦੀ ਹੈ, ਤਾਂ ਵੱਖਰਾ `azd ai eval` ਵਰਕਫਲੋ ਵਰਤੋ। Optimization ਦਾ `--config` ਹੁਣ ਪੁਰਾਣੀਆਂ evaluation ਫਾਈਲਾਂ ਸਵੀਕਾਰ ਨਹੀਂ ਕਰਦਾ। ਵੇਖੋ [evaluation ਮਾਈਗ੍ਰੇਸ਼ਨ](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) ਅਤੇ [optimization ਮਾਈਗ੍ਰੇਸ਼ਨ](../chapter-08-production/production-ai-practices.md#optimization-configuration-migration).

### ।

1. **ਐਪਲੀਕੇਸ਼ਨ ਡੀਬੱਗਿੰਗ:**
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

2. **ਸੰਰਚਿਤ ਲੌਗਿੰਗ:**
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

3. **ਹੈਲਥ ਚੈੱਕ ਐਂਡਪੁਆਇੰਟ:**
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

## ਕਾਰਗੁਜ਼ਾਰੀ ਦੀ ਨਿਗਰਾਨੀ

| ਆਮ ਗਲਤੀ ਕੋਡ ਅਤੇ ਹੱਲ | ਗਲਤੀ ਕੋਡ | ਵੇਰਵਾ |
|------------|-------------|----------|
| 401 | ਹੱਲ | ਅਣਅਧਿਕਾਰਤ |
| 403 | API ਕੁੰਜੀਆਂ ਅਤੇ managed identity ਸੰਰਚਨਾ ਦੀ ਜਾਂਚ ਕਰੋ | ਮਨਾਹੀਸ਼ੁਦਾ |
| 429 | RBAC ਭੂਮਿਕਾ ਅਸਾਈਨਮੈਂਟਾਂ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ | ਰੇਟ ਸੀਮਾ ਲਾਗੂ |
| 500 | ਘਾਤੀ ਬੈਕਆਫ਼ ਨਾਲ ਮੁੜ ਕੋਸ਼ਿਸ਼ ਕਰਨ ਦਾ ਤਰਕ ਲਾਗੂ ਕਰੋ | ਅੰਦਰੂਨੀ ਸਰਵਰ ਗਲਤੀ |
| 503 | ਮਾਡਲ ਤੈਨਾਤੀ ਦੀ ਸਥਿਤੀ ਅਤੇ ਲੌਗਾਂ ਦੀ ਜਾਂਚ ਕਰੋ | ਸੇਵਾ ਉਪਲਬਧ ਨਹੀਂ |

## ਸੇਵਾ ਦੀ ਸਿਹਤ ਅਤੇ ਖੇਤਰੀ ਉਪਲਬਧਤਾ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ

1. **ਅਗਲੇ ਕਦਮ [AI ਮਾਡਲ ਤੈਨਾਤੀ ਗਾਈਡ](../chapter-02-ai-development/ai-model-deployment.md)** ਤੈਨਾਤੀ ਦੇ ਸਭ ਤੋਂ ਚੰਗੇ ਤਰੀਕਿਆਂ ਲਈ
2. **ਪੂਰਾ ਕਰੋ [ਉਤਪਾਦਨ AI ਅਭਿਆਸ](../chapter-08-production/production-ai-practices.md)** ਐਂਟਰਪ੍ਰਾਈਜ਼ ਲਈ ਤਿਆਰ ਹੱਲਾਂ ਵਾਸਤੇ
3. **ਸ਼ਾਮਲ ਹੋਵੋ [Microsoft Foundry Discord ਵਿੱਚ](https://aka.ms/foundry/discord)** ਕਮਿਊਨਿਟੀ ਸਹਾਇਤਾ ਲਈ
4. **ਸਮੱਸਿਆਵਾਂ ਦਰਜ ਕਰੋ** ਵਿੱਚ [AZD GitHub ਰਿਪੋਜ਼ਟਰੀ](https://github.com/Azure/azure-dev) AZD ਨਾਲ ਸੰਬੰਧਿਤ ਸਮੱਸਿਆਵਾਂ ਲਈ

## ਸਰੋਤ

- [Azure OpenAI ਕੋਟਾ ਅਤੇ ਥਰੌਟਲਿੰਗ ਸਮੱਸਿਆ-ਨਿਵਾਰਣ](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/quota)
- [Container Apps ਸਮੱਸਿਆ-ਨਿਵਾਰਣ](https://learn.microsoft.com/azure/container-apps/troubleshooting)
- [Azure AI Search ਸਮੱਸਿਆ-ਨਿਵਾਰਣ](https://learn.microsoft.com/azure/search/search-monitor-logs)
- [**Azure ਡਾਇਗਨੌਸਟਿਕਸ ਏਜੰਟ ਸਕਿੱਲ**](https://skills.sh/microsoft/github-copilot-for-azure/azure-diagnostics) - ਆਪਣੇ ਐਡੀਟਰ ਵਿੱਚ Azure ਸਮੱਸਿਆ-ਨਿਵਾਰਣ ਸਕਿੱਲ ਇੰਸਟਾਲ ਕਰੋ: `npx skills add microsoft/github-copilot-for-azure`

---

**ਅਧਿਆਇ ਨੈਵੀਗੇਸ਼ਨ:**
- **📚 ਕੋਰਸ ਮੁੱਖ ਪੰਨਾ**: [ਸ਼ੁਰੂਆਤੀਆਂ ਲਈ AZD](../../README.md)
- **📖 ਮੌਜੂਦਾ ਅਧਿਆਇ**: ਅਧਿਆਇ 7 - ਸਮੱਸਿਆ-ਨਿਵਾਰਣ ਅਤੇ ਡੀਬੱਗਿੰਗ
- **⬅️ ਪਿਛਲਾ**: [ਡੀਬੱਗਿੰਗ ਗਾਈਡ](debugging.md)
- **➡️ ਅਗਲਾ ਅਧਿਆਇ**: [ਅਧਿਆਇ 8: ਉਤਪਾਦਨ ਅਤੇ ਐਂਟਰਪ੍ਰਾਈਜ਼ ਪੈਟਰਨ](../chapter-08-production/production-ai-practices.md)
- **🤖 ਸੰਬੰਧਿਤ**: [ਅਧਿਆਇ 2: AI-ਪਹਿਲਾਂ ਵਿਕਾਸ](../chapter-02-ai-development/microsoft-foundry-integration.md)
- **📖 ਹਵਾਲਾ**: [Azure Developer CLI ਸਮੱਸਿਆ-ਨਿਵਾਰਣ](https://learn.microsoft.com/azure/developer/azure-developer-cli/troubleshoot)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->