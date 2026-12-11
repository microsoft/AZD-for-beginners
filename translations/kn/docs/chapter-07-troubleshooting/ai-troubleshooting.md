# AI-ನಿರ್ದಿಷ್ಟ ದೋಷನಿವಾರಣೆ ಮಾರ್ಗದರ್ಶಿ

**ಅಧ್ಯಾಯ ನ್ಯಾವಿಗೇಶನ್:**
- **📚 ಕೋರ್ಸ್ ಮುಖಪುಟ**: [ಆರಂಭಿಕರಿಗಾಗಿ AZD](../../README.md)
- **📖 ಪ್ರಸ್ತುತ ಅಧ್ಯಾಯ**: ಅಧ್ಯಾಯ 7 - ದೋಷನಿವಾರಣೆ ಮತ್ತು ಡೀಬಗ್ಗಿಂಗ್
- **⬅️ ಹಿಂದಿನದು**: [ಡೀಬಗ್ಗಿಂಗ್ ಮಾರ್ಗದರ್ಶಿ](debugging.md)
- **➡️ ಮುಂದಿನ ಅಧ್ಯಾಯ**: [ಅಧ್ಯಾಯ 8: ಉತ್ಪಾದನೆ ಮತ್ತು ಎಂಟರ್‌ಪ್ರೈಸ್ ಮಾದರಿಗಳು](../chapter-08-production/production-ai-practices.md)
- **🤖 ಸಂಬಂಧಿತ**: [ಅಧ್ಯಾಯ 2: AI-ಮೊದಲ ಅಭಿವೃದ್ಧಿ](../chapter-02-ai-development/microsoft-foundry-integration.md)

ಈ ಸಮಗ್ರ ದೋಷನಿವಾರಣೆ ಮಾರ್ಗದರ್ಶಿಯು AZD ಮೂಲಕ AI ಪರಿಹಾರಗಳನ್ನು ನಿಯೋಜಿಸುವಾಗ ಎದುರಾಗುವ ಸಾಮಾನ್ಯ ಸಮಸ್ಯೆಗಳನ್ನು ಪರಿಹರಿಸುತ್ತದೆ; Azure AI ಸೇವೆಗಳಿಗೆ ನಿರ್ದಿಷ್ಟವಾದ ಪರಿಹಾರಗಳು ಮತ್ತು ಡೀಬಗ್ಗಿಂಗ್ ತಂತ್ರಗಳನ್ನು ಒದಗಿಸುತ್ತದೆ.

> **ವ್ಯಾಪ್ತಿ:** ಕಮಾಂಡ್‌ಗಳಲ್ಲಿ ಉದಾಹರಣೆಯ ಸಂಪನ್ಮೂಲ ಹೆಸರುಗಳನ್ನು ಬಳಸಲಾಗಿದೆ; ಅವುಗಳನ್ನು ಬದಲಾಯಿಸಿ ಸರಿಯಾದ subscription ಆಯ್ಕೆಮಾಡಿ. Bicep ಬ್ಲಾಕ್‌ಗಳು ಅಸ್ತಿತ್ವದಲ್ಲಿರುವ ಟೆಂಪ್ಲೇಟ್‌ಗೆ ಸೇರಿಸಬೇಕಾದ ತುಣುಕುಗಳೇ ಹೊರತು, ಸ್ವತಂತ್ರ ನಿಯೋಜನೆಗಳಲ್ಲ. Python ತುಣುಕುಗಳಿಗೆ ನಿರ್ದಿಷ್ಟಪಡಿಸಿದ SDKಗಳು ಮತ್ತು ಅಪ್ಲಿಕೇಶನ್ ಕಾನ್ಫಿಗರೇಶನ್ ಅಗತ್ಯವಿದೆ. ಈ ಪರಿಶೀಲನೆಗಾಗಿ Azureಗೆ ನೇರ ನಿಯೋಜನೆ ಮಾಡಲಾಗಿಲ್ಲ.

## ವಿಷಯ ಸೂಚಿ

- [Microsoft Foundry Models ಸೇವೆಯ ಸಮಸ್ಯೆಗಳು](#microsoft-foundry-models-service-issues)
- [Azure AI Search ಸಮಸ್ಯೆಗಳು](#azure-ai-search-problems)
- [Container Apps ನಿಯೋಜನೆಯ ಸಮಸ್ಯೆಗಳು](#container-apps-deployment-issues)
- [ದೃಢೀಕರಣ ಮತ್ತು ಅನುಮತಿ ದೋಷಗಳು](#authentication-and-permission-errors)
- [ಮಾದರಿ ನಿಯೋಜನೆ ವಿಫಲತೆಗಳು](#model-deployment-failures)
- [ಕಾರ್ಯಕ್ಷಮತೆ ಮತ್ತು ಸ್ಕೇಲಿಂಗ್ ಸಮಸ್ಯೆಗಳು](#performance-and-scaling-issues)
- [ವೆಚ್ಚ ಮತ್ತು ಕೋಟಾ ನಿರ್ವಹಣೆ](#cost-and-quota-management)
- [ಡೀಬಗ್ಗಿಂಗ್ ಸಾಧನಗಳು ಮತ್ತು ತಂತ್ರಗಳು](#debugging-tools-and-techniques)

## Microsoft Foundry Models ಸೇವೆಯ ಸಮಸ್ಯೆಗಳು

### ಸಮಸ್ಯೆ: ಈ ಪ್ರದೇಶದಲ್ಲಿ OpenAI ಸೇವೆ ಲಭ್ಯವಿಲ್ಲ

**ಲಕ್ಷಣಗಳು:**
```
Error: The requested resource type is not available in the location 'westus'
```

**ಕಾರಣಗಳು:**
- ಆಯ್ಕೆಮಾಡಿದ ಪ್ರದೇಶದಲ್ಲಿ Microsoft Foundry Models ಲಭ್ಯವಿಲ್ಲ
- ಆದ್ಯತೆಯ ಪ್ರದೇಶಗಳಲ್ಲಿ ಕೋಟಾ ಮುಗಿದಿದೆ
- ಪ್ರಾದೇಶಿಕ ಸಾಮರ್ಥ್ಯದ ಮಿತಿಗಳು

**ಪರಿಹಾರಗಳು:**

1. **ಪ್ರದೇಶದ ಲಭ್ಯತೆ ಪರಿಶೀಲಿಸಿ:**
```bash
# Inspect model/deployment-type offerings in a candidate region
az cognitiveservices model list --location eastus2 --output json
# Availability in the catalog does not guarantee quota or physical capacity.
```

2. **AZD ಕಾನ್ಫಿಗರೇಶನ್ ನವೀಕರಿಸಿ:**
```bash
# For a new environment: choose a supported region with available quota
azd env set AZURE_LOCATION eastus2
# Templates with a separate model-location parameter must wire that value
# through infra/main.parameters.json as documented by the template.
```

3. **ಪರ್ಯಾಯ ಪ್ರದೇಶಗಳನ್ನು ಬಳಸಿ:**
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

### ಸಮಸ್ಯೆ: ಮಾದರಿ ನಿಯೋಜನೆಯ ಕೋಟಾ ಮೀರಿದೆ

**ಲಕ್ಷಣಗಳು:**
```
Error: Deployment failed due to insufficient quota
```

**ಪರಿಹಾರಗಳು:**

1. **ಪ್ರಸ್ತುತ ಕೋಟಾ ಪರಿಶೀಲಿಸಿ:**
```bash
# Check quota usage
az cognitiveservices usage list \
  --location eastus2 --output table
```

2. **ಕೋಟಾ ಹೆಚ್ಚಳಕ್ಕೆ ವಿನಂತಿಸಿ:**
ಬಾಧಿತ subscription, ಪ್ರದೇಶ, ಮಾದರಿ ಮತ್ತು ನಿಯೋಜನೆಯ ಪ್ರಕಾರಕ್ಕೆ Foundry ಪೋರ್ಟಲ್‌ನ ಕೋಟಾ ನಿರ್ವಹಣೆ ಕಾರ್ಯವಿಧಾನವನ್ನು ಬಳಸಿ. ನೋಡಿ [ಅಧಿಕೃತ ಕೋಟಾ ಮಾರ್ಗದರ್ಶನ](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/quota). VM ಕೋಟಾ ವಿನಂತಿಯಿಂದ ಮಾದರಿ ಕೋಟಾ ಹೆಚ್ಚುವುದಿಲ್ಲ.

3. **ಮಾದರಿ ಸಾಮರ್ಥ್ಯವನ್ನು ಉತ್ತಮಗೊಳಿಸಿ:**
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

### ಸಮಸ್ಯೆ: API ಆವೃತ್ತಿ ಅಮಾನ್ಯವಾಗಿದೆ

**ಲಕ್ಷಣಗಳು:**
```
Error: The API version '2023-05-15' is not available for OpenAI
```

**ಪರಿಹಾರಗಳು:**

1. **ಬೆಂಬಲಿತ API ಆವೃತ್ತಿ ಬಳಸಿ:**
```python
# Stable dated Azure OpenAI data-plane API, where supported by your feature
AZURE_OPENAI_API_VERSION = "2024-10-21"
```

2. **API ಆವೃತ್ತಿಯ ಹೊಂದಾಣಿಕೆ ಪರಿಶೀಲಿಸಿ:**
ಇದನ್ನು ಪರಿಶೀಲಿಸಿ: [Azure OpenAI API ಜೀವನಚಕ್ರದ ಉಲ್ಲೇಖ](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle). ARM ಸಂಪನ್ಮೂಲ-ಪೂರೈಕೆದಾರರ API ಆವೃತ್ತಿಗಳು ಇವುಗಳನ್ನು **ಪಟ್ಟಿಮಾಡುವುದಿಲ್ಲ** ಅನುಮಾನ ನಿರ್ವಹಣಾ/ಡೇಟಾ-ಪ್ಲೇನ್ API ಆವೃತ್ತಿಗಳನ್ನು. ಹೊಸ v1 ಕ್ಲೈಂಟ್‌ಗಳು ಬಳಸುವುದು `/openai/v1/` ದಿನಾಂಕ ಹೊಂದಿರುವ `api-version`; ಎರಡೂ ಕ್ಲೈಂಟ್ ಕಾನ್ಫಿಗರೇಶನ್‌ಗಳನ್ನು ಮಿಶ್ರಣ ಮಾಡಬೇಡಿ.

## Azure AI Search ಸಮಸ್ಯೆಗಳು

### ಸಮಸ್ಯೆ: Search ಸೇವೆಯ ಬೆಲೆ ಶ್ರೇಣಿ ಸಾಕಾಗುವುದಿಲ್ಲ

**ಲಕ್ಷಣಗಳು:**
```
Error: Semantic search requires Basic tier or higher
```

**ಪರಿಹಾರಗಳು:**

1. **ಬೆಂಬಲಿತ ಬೆಲೆ ಶ್ರೇಣಿಯನ್ನು ಬಳಸಿ:**

Semantic rankerಗೆ Basic ಅಥವಾ ಅದಕ್ಕಿಂತ ಹೆಚ್ಚಿನ ಶ್ರೇಣಿ ಅಗತ್ಯವಿದೆ. Freeನಿಂದ/Basicಗೆ ಬದಲಾಯಿಸಲು ಹೊಸ search ಸೇವೆಯನ್ನು ರಚಿಸಿ ಸೂಚ್ಯಂಕಗಳನ್ನು ಮರುನಿರ್ಮಿಸಬೇಕಾಗಬಹುದು; SKU ಸಂಪಾದಿಸುವುದರಿಂದ ಅದೇ ಸೇವೆಯಲ್ಲಿ ನವೀಕರಣ ಖಚಿತವಾಗುವುದಿಲ್ಲ.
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

2. **Semantic Search ನಿಷ್ಕ್ರಿಯಗೊಳಿಸಿ (ಅಭಿವೃದ್ಧಿ):**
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

### ಸಮಸ್ಯೆ: ಸೂಚ್ಯಂಕ ರಚನೆ ವಿಫಲವಾಗಿದೆ

**ಲಕ್ಷಣಗಳು:**
```
Error: Cannot create index, insufficient permissions
```

**ಪರಿಹಾರಗಳು:**

1. **Search ಸೇವೆಯ ಕೀಗಳನ್ನು ಪರಿಶೀಲಿಸಿ:**
```bash
# Get search service admin key
az search admin-key show \
  --service-name YOUR_SEARCH_SERVICE \
  --resource-group YOUR_RG
```

2. **ಸೂಚ್ಯಂಕದ ಸ್ಕೀಮಾ ಪರಿಶೀಲಿಸಿ:**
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

3. **Managed Identity ಬಳಸಿ:**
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

## Container Apps ನಿಯೋಜನೆಯ ಸಮಸ್ಯೆಗಳು

### ಸಮಸ್ಯೆ: Container ಬಿಲ್ಡ್ ವಿಫಲತೆಗಳು

**ಲಕ್ಷಣಗಳು:**
```
Error: Failed to build container image
```

**ಪರಿಹಾರಗಳು:**

1. **Dockerfile ಸಿಂಟ್ಯಾಕ್ಸ್ ಪರಿಶೀಲಿಸಿ:**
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

2. **ಅವಲಂಬನೆಗಳನ್ನು ಮೌಲ್ಯೀಕರಿಸಿ:**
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

3. **ಹೆಲ್ತ್ ಚೆಕ್ ಸೇರಿಸಿ:**
```python
# main.py - Add health check endpoint
from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
```

### ಸಮಸ್ಯೆ: Container App ಪ್ರಾರಂಭ ವಿಫಲತೆಗಳು

**ಲಕ್ಷಣಗಳು:**
```
Error: Container failed to start within timeout period
```

**ಪರಿಹಾರಗಳು:**

1. **ಪ್ರಾರಂಭದ ಕಾಲಮಿತಿಯನ್ನು ಹೆಚ್ಚಿಸಿ:**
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

2. **ಮಾದರಿ ಲೋಡಿಂಗ್ ಅನ್ನು ಉತ್ತಮಗೊಳಿಸಿ:**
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

## ದೃಢೀಕರಣ ಮತ್ತು ಅನುಮತಿ ದೋಷಗಳು

### ಸಮಸ್ಯೆ: Managed Identity ಅನುಮತಿ ನಿರಾಕರಿಸಲಾಗಿದೆ

**ಲಕ್ಷಣಗಳು:**
```
Error: Authentication failed for Microsoft Foundry Models Service
```

**ಪರಿಹಾರಗಳು:**

1. **ಪಾತ್ರ ನಿಯೋಜನೆಗಳನ್ನು ಪರಿಶೀಲಿಸಿ:**
```bash
# Check current role assignments
az role assignment list \
  --assignee YOUR_MANAGED_IDENTITY_ID \
  --scope /subscriptions/YOUR_SUBSCRIPTION/resourceGroups/YOUR_RG
```

2. **ಅಗತ್ಯ ಪಾತ್ರಗಳನ್ನು ನಿಯೋಜಿಸಿ:**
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

3. **ದೃಢೀಕರಣವನ್ನು ಪರೀಕ್ಷಿಸಿ:**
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

ಟೋಕನ್ ಪಡೆಯುವುದರಿಂದ ದೃಢೀಕರಣ ಸಾಬೀತಾಗುತ್ತದೆ; ಆದರೆ ಮಾದರಿಯನ್ನು ಬಳಸುವ ಅನುಮತಿ ಸಾಬೀತಾಗುವುದಿಲ್ಲ. ಉದ್ದೇಶಿತ ಕಾರ್ಯಾಚರಣೆಯನ್ನು ಪ್ರತ್ಯೇಕವಾಗಿ ಪರೀಕ್ಷಿಸಿ. ಸ್ಥಳೀಯವಾಗಿ, `DefaultAzureCredential` ಡೆವಲಪರ್ ರುಜುವಾತುಗಳನ್ನು ಬಳಸಬಹುದು; Azureನಲ್ಲಿ ಉದ್ದೇಶಿತ managed identity ಆಯ್ಕೆಯಾಗಿದೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸಿ.

### ಸಮಸ್ಯೆ: Key Vault ಪ್ರವೇಶ ನಿರಾಕರಿಸಲಾಗಿದೆ

**ಲಕ್ಷಣಗಳು:**
```
Error: The user, group or application does not have secrets get permission
```

**ಪರಿಹಾರಗಳು:**

1. **Key Vault ಅನುಮತಿಗಳನ್ನು ನೀಡಿ:**

ಇದರೊಂದಿಗೆ ಇರುವ vaultಗೆ ಮಾತ್ರ ಈ access-policy ತುಣುಕನ್ನು ಬಳಸಿ `enableRbacAuthorization: false`. RBAC-ಸಕ್ರಿಯಗೊಳಿಸಿದ vaultಗಾಗಿ ಆಯ್ಕೆ 2 ಬಳಸಿ; RBAC ಮೋಡ್‌ನಲ್ಲಿ access policy ಸೇರಿಸುವುದರಿಂದ ಡೇಟಾ-ಪ್ಲೇನ್ ಪ್ರವೇಶ ಸಿಗುವುದಿಲ್ಲ.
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

2. **Access Policies ಬದಲಿಗೆ RBAC ಬಳಸಿ:**

Vaultನಲ್ಲಿ ಇದು ಇರಬೇಕು `enableRbacAuthorization: true`ಅನುಮತಿ ಮಾದರಿಗಳನ್ನು ಬದಲಾಯಿಸಲು ಅಸ್ತಿತ್ವದಲ್ಲಿರುವ ಪ್ರವೇಶದ ಯೋಜಿತ ವಲಸೆ ಅಗತ್ಯವಿದೆ.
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

## ಮಾದರಿ ನಿಯೋಜನೆ ವಿಫಲತೆಗಳು

### ಸಮಸ್ಯೆ: ಮಾದರಿ ಆವೃತ್ತಿ ಲಭ್ಯವಿಲ್ಲ

**ಲಕ್ಷಣಗಳು:**
```
Error: Model version 'gpt-4-32k' is not available
```

**ಪರಿಹಾರಗಳು:**

1. **ಲಭ್ಯವಿರುವ ಮಾದರಿಗಳನ್ನು ಪರಿಶೀಲಿಸಿ:**
```bash
# List available models
az cognitiveservices account list-models \
  --name YOUR_OPENAI_RESOURCE \
  --resource-group YOUR_RG \
  --query "[].{name:name, version:version}" \
  --output table
```

2. **ಲಭ್ಯವಿರುವ ಮಾದರಿಯನ್ನು ಸ್ಪಷ್ಟವಾಗಿ ಆಯ್ಕೆಮಾಡಿ:**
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

3. **ನಿಯೋಜಿಸುವ ಮೊದಲು ಮಾದರಿಯನ್ನು ಮೌಲ್ಯೀಕರಿಸಿ:**
```bash
# Management-plane catalog for the actual account
az cognitiveservices account list-models \
  --name YOUR_OPENAI_RESOURCE --resource-group YOUR_RG --output json
# Inspect model/version and supported SKUs; check regional quota separately.
```

## ಕಾರ್ಯಕ್ಷಮತೆ ಮತ್ತು ಸ್ಕೇಲಿಂಗ್ ಸಮಸ್ಯೆಗಳು

### ಸಮಸ್ಯೆ: ಪ್ರತಿಕ್ರಿಯೆಗಳಲ್ಲಿ ಹೆಚ್ಚಿನ ವಿಳಂಬ

**ಲಕ್ಷಣಗಳು:**
- ಪ್ರತಿಕ್ರಿಯೆ ಸಮಯಗಳು > 30 ಸೆಕೆಂಡುಗಳು
- ಕಾಲಮಿತಿ ದೋಷಗಳು
- ಕಳಪೆ ಬಳಕೆದಾರ ಅನುಭವ

**ಪರಿಹಾರಗಳು:**

1. **ವಿನಂತಿ ಕಾಲಮಿತಿಗಳನ್ನು ಜಾರಿಗೊಳಿಸಿ:**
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

2. **ಪ್ರತಿಕ್ರಿಯೆ ಕ್ಯಾಶಿಂಗ್ ಸೇರಿಸಿ:**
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

3. **ಸ್ವಯಂ-ಸ್ಕೇಲಿಂಗ್ ಕಾನ್ಫಿಗರ್ ಮಾಡಿ:**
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

### ಸಮಸ್ಯೆ: ಮೆಮೊರಿ ದೋಷಗಳು

**ಲಕ್ಷಣಗಳು:**
```
Error: Container killed due to memory limit exceeded
```

**ಪರಿಹಾರಗಳು:**

1. **ಮೆಮೊರಿ ಹಂಚಿಕೆಯನ್ನು ಹೆಚ್ಚಿಸಿ:**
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

2. **ಮೆಮೊರಿ ಬಳಕೆಯನ್ನು ಉತ್ತಮಗೊಳಿಸಿ:**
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

## ವೆಚ್ಚ ಮತ್ತು ಕೋಟಾ ನಿರ್ವಹಣೆ

### ಸಮಸ್ಯೆ: ನಿರೀಕ್ಷೆಗಿಂತ ಹೆಚ್ಚಿನ ವೆಚ್ಚ

**ಲಕ್ಷಣಗಳು:**
- Azure ಬಿಲ್ ನಿರೀಕ್ಷೆಗಿಂತ ಹೆಚ್ಚಾಗಿದೆ
- ಟೋಕನ್ ಬಳಕೆ ಅಂದಾಜುಗಳನ್ನು ಮೀರಿದೆ
- ಬಜೆಟ್ ಎಚ್ಚರಿಕೆಗಳು ಸಕ್ರಿಯವಾಗಿವೆ

**ಪರಿಹಾರಗಳು:**

1. **ವೆಚ್ಚ ನಿಯಂತ್ರಣಗಳನ್ನು ಜಾರಿಗೊಳಿಸಿ:**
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

ಈ ಇನ್-ಮೆಮೊರಿ ಕೌಂಟರ್ ಉದಾಹರಣೆಗಾಗಿ ಮಾತ್ರ; ಇದು ಮಾಸಿಕ ವೆಚ್ಚ ನಿಯಂತ್ರಣವಲ್ಲ: ಮರುಪ್ರಾರಂಭಿಸಿದಾಗ ಇದು ಮರುಹೊಂದಿಸಲಾಗುತ್ತದೆ, ಪ್ರತಿಕೃತಿಗಳ ನಡುವೆ ಹಂಚಿಕೊಳ್ಳುವುದಿಲ್ಲ ಮತ್ತು ಕರೆ ಮಾಡಿದ ನಂತರವೇ ಬಳಕೆಯನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ. ನಿಜವಾದ ಮಿತಿಗೆ ಶಾಶ್ವತ ಲೆಕ್ಕಪತ್ರ, ವಿನಂತಿಗಳಿಗೆ ಮುನ್ನ ಸಮಕಾಲೀನತೆಯನ್ನು ಸುರಕ್ಷಿತವಾಗಿ ನಿರ್ವಹಿಸುವ ಮೀಸಲಾತಿಗಳು ಮತ್ತು ಮಾಸಿಕ ಮರುಹೊಂದಿಕೆ ನೀತಿ ಅಗತ್ಯ. Container ಮೆಮೊರಿ ಮೆಟ್ರಿಕ್‌ಗಳು cgroup ಮಿತಿಗಳನ್ನೂ ಪರಿಗಣಿಸಬೇಕು; `psutil.virtual_memory()` ಇದು Container ಮಿತಿಯನ್ನು ಅಳೆಯುವ ವಿಶ್ವಾಸಾರ್ಹ ವಿಧಾನವಲ್ಲ, ಮತ್ತು garbage collection ಮೆಮೊರಿ ಮಿತಿಯನ್ನು ಜಾರಿಗೊಳಿಸುವುದಿಲ್ಲ.

2. **ವೆಚ್ಚ ಎಚ್ಚರಿಕೆಗಳನ್ನು ಹೊಂದಿಸಿ:**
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

ನಿಮ್ಮ ಟೆಂಪ್ಲೇಟ್‌ನಲ್ಲಿ ಇದನ್ನು ಘೋಷಿಸಿ `budgetStartDate` ಮತ್ತು `budgetEndDate` . ಬಜೆಟ್‌ಗಳು ಸೂಚನೆ ನೀಡುತ್ತವೆ; ಆದರೆ ಸಂಪನ್ಮೂಲಗಳನ್ನು ನಿಲ್ಲಿಸುವುದಿಲ್ಲ ಅಥವಾ ಕಠಿಣ ವೆಚ್ಚ ಮಿತಿಯನ್ನು ವಿಧಿಸುವುದಿಲ್ಲ.

3. **ಮಾದರಿ ಆಯ್ಕೆಯನ್ನು ಉತ್ತಮಗೊಳಿಸಿ:**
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

## ಡೀಬಗ್ಗಿಂಗ್ ಸಾಧನಗಳು ಮತ್ತು ತಂತ್ರಗಳು

### AZD ಡೀಬಗ್ಗಿಂಗ್ ಕಮಾಂಡ್‌ಗಳು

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

### ಡಯಾಗ್ನೋಸ್ಟಿಕ್ಸ್‌ಗಾಗಿ AZD AI ವಿಸ್ತರಣೆಯ ಕಮಾಂಡ್‌ಗಳು

ನೀವು ಏಜೆಂಟ್‌ಗಳನ್ನು ನಿಯೋಜಿಸಿದ್ದರೆ `azd ai agent init`, ಈ ಹೆಚ್ಚುವರಿ ಸಾಧನಗಳು ಲಭ್ಯವಿವೆ:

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

> **ಸಲಹೆ:** ಬಳಸಿ `azd infra generate` IaC ಅನ್ನು ಡಿಸ್ಕ್‌ಗೆ ಬರೆಯಲು; ಇದರಿಂದ ನಿಖರವಾಗಿ ಯಾವ ಸಂಪನ್ಮೂಲಗಳನ್ನು ಒದಗಿಸಲಾಗಿದೆ ಎಂಬುದನ್ನು ಪರಿಶೀಲಿಸಬಹುದು. ಸಂಪನ್ಮೂಲ ಕಾನ್ಫಿಗರೇಶನ್ ಸಮಸ್ಯೆಗಳನ್ನು ಡೀಬಗ್ ಮಾಡುವಾಗ ಇದು ಬಹಳ ಉಪಯುಕ್ತ. ಸಂಪೂರ್ಣ ವಿವರಗಳಿಗೆ ನೋಡಿ [AZD AI CLI ಉಲ್ಲೇಖ](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) .

**GA ಕಾರ್ಯಪ್ರವಾಹದ ಡಯಾಗ್ನೋಸ್ಟಿಕ್ಸ್ (2026-11-09):** ಇದನ್ನು ಪರಿಶೀಲಿಸಿ `azd version` ಕನಿಷ್ಠ 1.37.0 ಆಗಿದೆಯೇ ಮತ್ತು ಇದನ್ನು ಪರಿಶೀಲಿಸಿ `azd ext list --installed`. ಮೊದಲು core CLI ಅನ್ನು `azd update` ಅಥವಾ ಅದರ ಸ್ಥಾಪಕದ ಮೂಲಕ ನವೀಕರಿಸಿ; ನಂತರ ಬಂಡಲ್ ಅನ್ನು ನವೀಕರಿಸಿ `azd ext upgrade microsoft.foundry`. ಸ್ಥಳೀಯ ವೈಫಲ್ಯಗಳಿಗಾಗಿ, ಪ್ರಸ್ತುತ uv, ಮೂಲ ಮಾದರಿಗೆ Python 3.13+, ಅದರ ಸೇವಾ ಕಾನ್ಫಿಗರೇಶನ್‌ನಲ್ಲಿನ `PYTHONNOUSERSITE: "1"` ಮತ್ತು ಬಳಸುವ Azure ರುಜುವಾತುಗಳನ್ನು ಪರಿಶೀಲಿಸಿ `DefaultAzureCredential`. ಚಲಾಯಿಸುತ್ತಿರಿ `azd ai agent run` ಮತ್ತು `--local` ಯೋಜನಾ ಡೈರೆಕ್ಟರಿಯಲ್ಲಿರುವ ಎರಡನೇ ಟರ್ಮಿನಲ್‌ನಿಂದ ಚಲಾಯಿಸಿ.

ಒದಗಿಸುವಿಕೆ ಯಶಸ್ವಿಯಾಗಿದೆ ಎಂದರೆ ಡೆವಲಪರ್‌ಗೆ ಡೇಟಾ-ಪ್ಲೇನ್ ಪ್ರವೇಶವಿದೆ ಎಂದರ್ಥವಲ್ಲ. RBAC ಎಚ್ಚರಿಕೆಗಳನ್ನು ಮತ್ತು ಇದನ್ನು ಪರಿಶೀಲಿಸಿ [ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್‌ನ ಅನುಮತಿ ಮ್ಯಾಟ್ರಿಕ್ಸ್](https://learn.microsoft.com/azure/foundry/agents/concepts/hosted-agent-permissions). ಕಾಲಮಿತಿ ಮೀರಿದರೆ ನಿಯೋಜನೆ ವಿಫಲವಾಗಿದೆ ಎಂದು ಸಾಬೀತಾಗುವುದಿಲ್ಲ: ಮತ್ತೆ ಪ್ರಯತ್ನಿಸುವ ಮೊದಲು ಪ್ರಯತ್ನಿಸಿದ ಆವೃತ್ತಿ ಮತ್ತು ಲಾಗ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸಿ. ಹಿಂದಿನ ಏಜೆಂಟ್‌ಗಳ beta.23 ಈ ಎಚ್ಚರಿಕೆಗಳು ಮತ್ತು A2A ಔಟ್‌ಪುಟ್ ಅನ್ನು ಸುಧಾರಿಸಿತ್ತು; ಆ ಹಿಂದಿನ ತಿದ್ದುಪಡಿಗಳನ್ನು [ಬಿಡುಗಡೆ ಟಿಪ್ಪಣಿಗಳಲ್ಲಿ](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes)ವಿವರಿಸಲಾಗಿದೆ; ಆ beta ಅನ್ನು ಸ್ಥಾಪಿಸುವ ಅಗತ್ಯವಿಲ್ಲ.

ಇದು `azd ai eval` ಲಭ್ಯವಿಲ್ಲದಿದ್ದರೆ, ಅದನ್ನು ಪ್ರತ್ಯೇಕವಾಗಿ ಸ್ಥಾಪಿಸಿ `azure.ai.evaluations` ; GA ಬಂಡಲ್‌ನಲ್ಲಿ ಅದು ಸೇರಿಲ್ಲ. ಹಳೆಯ ಟ್ಯುಟೋರಿಯಲ್‌ನ agent-evaluation ಕಮಾಂಡ್ ವಲಸೆ ಮಾರ್ಗದರ್ಶನವನ್ನಷ್ಟೇ ತೋರಿಸಿದರೆ, ಪ್ರತ್ಯೇಕ `azd ai eval` ಕಾರ್ಯಪ್ರವಾಹವನ್ನು ಬಳಸಿ. Optimization‌ನ `--config` ಇನ್ನು ಹಳೆಯ evaluation ಫೈಲ್‌ಗಳನ್ನು ಸ್ವೀಕರಿಸುವುದಿಲ್ಲ. ನೋಡಿ [evaluation ವಲಸೆ](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) ಮತ್ತು [optimization ವಲಸೆ](../chapter-08-production/production-ai-practices.md#optimization-configuration-migration).

### ಅಪ್ಲಿಕೇಶನ್ ಡೀಬಗ್ಗಿಂಗ್

1. **ರಚನಾತ್ಮಕ ಲಾಗಿಂಗ್:**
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

2. **ಹೆಲ್ತ್ ಚೆಕ್ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗಳು:**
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

3. **ಕಾರ್ಯಕ್ಷಮತೆ ಮೇಲ್ವಿಚಾರಣೆ:**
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

## ಸಾಮಾನ್ಯ ದೋಷ ಕೋಡ್‌ಗಳು ಮತ್ತು ಪರಿಹಾರಗಳು

| ದೋಷ ಕೋಡ್ | ವಿವರಣೆ | ಪರಿಹಾರ |
|------------|-------------|----------|
| 401 | ಅಧಿಕೃತತೆ ಇಲ್ಲ | API ಕೀಗಳು ಮತ್ತು managed identity ಕಾನ್ಫಿಗರೇಶನ್ ಪರಿಶೀಲಿಸಿ |
| 403 | ನಿಷೇಧಿಸಲಾಗಿದೆ | RBAC ಪಾತ್ರ ನಿಯೋಜನೆಗಳನ್ನು ಪರಿಶೀಲಿಸಿ |
| 429 | ದರ ಮಿತಿ ಮೀರಿದೆ | ಹೆಚ್ಚುತ್ತಿರುವ ವಿರಾಮದೊಂದಿಗೆ ಮರುಪ್ರಯತ್ನ ತರ್ಕವನ್ನು ಜಾರಿಗೊಳಿಸಿ |
| 500 | ಆಂತರಿಕ ಸರ್ವರ್ ದೋಷ | ಮಾದರಿ ನಿಯೋಜನೆಯ ಸ್ಥಿತಿ ಮತ್ತು ಲಾಗ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸಿ |
| 503 | ಸೇವೆ ಲಭ್ಯವಿಲ್ಲ | ಸೇವೆಯ ಆರೋಗ್ಯ ಮತ್ತು ಪ್ರಾದೇಶಿಕ ಲಭ್ಯತೆಯನ್ನು ಪರಿಶೀಲಿಸಿ |

## ಮುಂದಿನ ಹಂತಗಳು

1. **ಇದನ್ನು ಪರಿಶೀಲಿಸಿ [AI ಮಾದರಿ ನಿಯೋಜನೆ ಮಾರ್ಗದರ್ಶಿ](../chapter-02-ai-development/ai-model-deployment.md)** ನಿಯೋಜನೆಯ ಉತ್ತಮ ಅಭ್ಯಾಸಗಳಿಗಾಗಿ
2. **ಇದನ್ನು ಪೂರ್ಣಗೊಳಿಸಿ [ಉತ್ಪಾದನಾ AI ಅಭ್ಯಾಸಗಳು](../chapter-08-production/production-ai-practices.md)** ಎಂಟರ್‌ಪ್ರೈಸ್‌ಗೆ ಸಿದ್ಧವಾದ ಪರಿಹಾರಗಳಿಗಾಗಿ
3. **ಇಲ್ಲಿ ಸೇರಿ [Microsoft Foundry Discord](https://aka.ms/foundry/discord)** ಸಮುದಾಯದ ಬೆಂಬಲಕ್ಕಾಗಿ
4. **ಸಮಸ್ಯೆಗಳನ್ನು ಸಲ್ಲಿಸಿ** ಇದಕ್ಕೆ [AZD GitHub ರೆಪೊಸಿಟರಿ](https://github.com/Azure/azure-dev) AZD-ನಿರ್ದಿಷ್ಟ ಸಮಸ್ಯೆಗಳಿಗಾಗಿ

## ಸಂಪನ್ಮೂಲಗಳು

- [Azure OpenAI ಕೋಟಾ ಮತ್ತು ದರ-ಮಿತಿ ಸಮಸ್ಯೆಗಳ ದೋಷನಿವಾರಣೆ](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/quota)
- [Container Apps ದೋಷನಿವಾರಣೆ](https://learn.microsoft.com/azure/container-apps/troubleshooting)
- [Azure AI Search ದೋಷನಿವಾರಣೆ](https://learn.microsoft.com/azure/search/search-monitor-logs)
- [**Azure ಡಯಾಗ್ನೋಸ್ಟಿಕ್ಸ್ ಏಜೆಂಟ್ ಸ್ಕಿಲ್**](https://skills.sh/microsoft/github-copilot-for-azure/azure-diagnostics) - ನಿಮ್ಮ ಎಡಿಟರ್‌ನಲ್ಲಿ Azure ದೋಷನಿವಾರಣೆ ಸ್ಕಿಲ್‌ಗಳನ್ನು ಸ್ಥಾಪಿಸಿ: `npx skills add microsoft/github-copilot-for-azure`

---

**ಅಧ್ಯಾಯ ನ್ಯಾವಿಗೇಶನ್:**
- **📚 ಕೋರ್ಸ್ ಮುಖಪುಟ**: [ಆರಂಭಿಕರಿಗಾಗಿ AZD](../../README.md)
- **📖 ಪ್ರಸ್ತುತ ಅಧ್ಯಾಯ**: ಅಧ್ಯಾಯ 7 - ದೋಷನಿವಾರಣೆ ಮತ್ತು ಡೀಬಗ್ಗಿಂಗ್
- **⬅️ ಹಿಂದಿನದು**: [ಡೀಬಗ್ಗಿಂಗ್ ಮಾರ್ಗದರ್ಶಿ](debugging.md)
- **➡️ ಮುಂದಿನ ಅಧ್ಯಾಯ**: [ಅಧ್ಯಾಯ 8: ಉತ್ಪಾದನೆ ಮತ್ತು ಎಂಟರ್‌ಪ್ರೈಸ್ ಮಾದರಿಗಳು](../chapter-08-production/production-ai-practices.md)
- **🤖 ಸಂಬಂಧಿತ**: [ಅಧ್ಯಾಯ 2: AI-ಮೊದಲ ಅಭಿವೃದ್ಧಿ](../chapter-02-ai-development/microsoft-foundry-integration.md)
- **📖 ಉಲ್ಲೇಖ**: [Azure Developer CLI ದೋಷನಿವಾರಣೆ](https://learn.microsoft.com/azure/developer/azure-developer-cli/troubleshoot)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->