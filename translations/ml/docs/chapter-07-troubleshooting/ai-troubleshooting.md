# AI-നിർദ്ദിഷ്ട ട്രബിൾഷൂട്ടിംഗ് ഗൈഡ്

**അധ്യായ നാവിഗേഷൻ:**
- **📚 കോഴ്‌സ് ഹോം**: [തുടക്കക്കാർക്കുള്ള AZD](../../README.md)
- **📖 നിലവിലെ അധ്യായം**: അധ്യായം 7 - ട്രബിൾഷൂട്ടിംഗും ഡീബഗ്ഗിംഗും
- **⬅️ മുമ്പത്തേത്**: [ഡീബഗ്ഗിംഗ് ഗൈഡ്](debugging.md)
- **➡️ അടുത്ത അധ്യായം**: [അധ്യായം 8: പ്രൊഡക്ഷനും എന്റർപ്രൈസ് മാതൃകകളും](../chapter-08-production/production-ai-practices.md)
- **🤖 ബന്ധപ്പെട്ടവ**: [അധ്യായം 2: AI-ആദ്യ വികസനം](../chapter-02-ai-development/microsoft-foundry-integration.md)

AZD ഉപയോഗിച്ച് AI പരിഹാരങ്ങൾ വിന്യസിക്കുമ്പോൾ നേരിടുന്ന സാധാരണ പ്രശ്നങ്ങളും Azure AI സേവനങ്ങൾക്കുള്ള പ്രത്യേക പരിഹാരങ്ങളും ഡീബഗ്ഗിംഗ് സാങ്കേതികവിദ്യകളും ഈ സമഗ്ര ട്രബിൾഷൂട്ടിംഗ് ഗൈഡ് വിശദീകരിക്കുന്നു.

> **പരിധി:** കമാൻഡുകളിൽ ഉദാഹരണ റിസോഴ്‌സ് പേരുകളാണ് ഉപയോഗിച്ചിരിക്കുന്നത്; അവ മാറ്റി ശരിയായ സബ്‌സ്‌ക്രിപ്ഷൻ തിരഞ്ഞെടുക്കുക. Bicep ബ്ലോക്കുകൾ നിലവിലുള്ള ടെംപ്ലേറ്റിൽ ചേർക്കാനുള്ള ഭാഗങ്ങളാണ്, ഒറ്റയ്ക്ക് വിന്യസിക്കാവുന്നവയല്ല. Python സ്നിപ്പറ്റുകൾക്ക് സൂചിപ്പിച്ച SDK-കളും ആപ്ലിക്കേഷൻ കോൺഫിഗറേഷനും ആവശ്യമാണ്. ഈ പരിശോധനയ്ക്കായി Azure-ൽ തത്സമയ വിന്യാസമൊന്നും നടത്തിയിട്ടില്ല.

## ഉള്ളടക്കപ്പട്ടിക

- [Microsoft Foundry Models സേവനത്തിലെ പ്രശ്നങ്ങൾ](#microsoft-foundry-models-service-issues)
- [Azure AI Search പ്രശ്നങ്ങൾ](#azure-ai-search-problems)
- [Container Apps വിന്യാസത്തിലെ പ്രശ്നങ്ങൾ](#container-apps-deployment-issues)
- [പ്രാമാണീകരണവും അനുമതികളുമായി ബന്ധപ്പെട്ട പിശകുകളും](#authentication-and-permission-errors)
- [മോഡൽ വിന്യാസത്തിലെ പരാജയങ്ങൾ](#model-deployment-failures)
- [പ്രകടനവും സ്കെയിലിംഗും സംബന്ധിച്ച പ്രശ്നങ്ങൾ](#performance-and-scaling-issues)
- [ചെലവും ക്വോട്ടാ മാനേജ്മെന്റും](#cost-and-quota-management)
- [ഡീബഗ്ഗിംഗ് ഉപകരണങ്ങളും സാങ്കേതികവിദ്യകളും](#debugging-tools-and-techniques)

## Microsoft Foundry Models സേവനത്തിലെ പ്രശ്നങ്ങൾ

### പ്രശ്നം: മേഖലയിൽ OpenAI സേവനം ലഭ്യമല്ല

**ലക്ഷണങ്ങൾ:**
```
Error: The requested resource type is not available in the location 'westus'
```

**കാരണങ്ങൾ:**
- തിരഞ്ഞെടുത്ത മേഖലയിൽ Microsoft Foundry Models ലഭ്യമല്ല
- ആവശ്യമുള്ള മേഖലകളിലെ ക്വോട്ട തീർന്നു
- മേഖലയിലെ ശേഷി പരിമിതികൾ

**പരിഹാരങ്ങൾ:**

1. **മേഖലാ ലഭ്യത പരിശോധിക്കുക:**
```bash
# Inspect model/deployment-type offerings in a candidate region
az cognitiveservices model list --location eastus2 --output json
# Availability in the catalog does not guarantee quota or physical capacity.
```

2. **AZD കോൺഫിഗറേഷൻ അപ്ഡേറ്റ് ചെയ്യുക:**
```bash
# For a new environment: choose a supported region with available quota
azd env set AZURE_LOCATION eastus2
# Templates with a separate model-location parameter must wire that value
# through infra/main.parameters.json as documented by the template.
```

3. **മറ്റു മേഖലകൾ ഉപയോഗിക്കുക:**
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

### പ്രശ്നം: മോഡൽ വിന്യാസ ക്വോട്ട കവിഞ്ഞു

**ലക്ഷണങ്ങൾ:**
```
Error: Deployment failed due to insufficient quota
```

**പരിഹാരങ്ങൾ:**

1. **നിലവിലെ ക്വോട്ട പരിശോധിക്കുക:**
```bash
# Check quota usage
az cognitiveservices usage list \
  --location eastus2 --output table
```

2. **ക്വോട്ട വർധന അഭ്യർത്ഥിക്കുക:**
ബാധിച്ച സബ്‌സ്‌ക്രിപ്ഷൻ, മേഖല, മോഡൽ, വിന്യാസ തരം എന്നിവയ്ക്കായി Foundry പോർട്ടലിലെ ക്വോട്ട മാനേജ്മെന്റ് പ്രവർത്തനക്രമം ഉപയോഗിക്കുക. കാണുക [ഔദ്യോഗിക ക്വോട്ടാ മാർഗനിർദേശം](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/quota). VM ക്വോട്ടയ്ക്കുള്ള അഭ്യർത്ഥന മോഡൽ ക്വോട്ട വർധിപ്പിക്കില്ല.

3. **മോഡൽ ശേഷി ഒപ്റ്റിമൈസ് ചെയ്യുക:**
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

### പ്രശ്നം: അസാധുവായ API പതിപ്പ്

**ലക്ഷണങ്ങൾ:**
```
Error: The API version '2023-05-15' is not available for OpenAI
```

**പരിഹാരങ്ങൾ:**

1. **പിന്തുണയ്ക്കുന്ന API പതിപ്പ് ഉപയോഗിക്കുക:**
```python
# Stable dated Azure OpenAI data-plane API, where supported by your feature
AZURE_OPENAI_API_VERSION = "2024-10-21"
```

2. **API പതിപ്പ് അനുയോജ്യത പരിശോധിക്കുക:**
കാണുക [Azure OpenAI API ജീവിതചക്ര റഫറൻസ്](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle). ARM റിസോഴ്‌സ് പ്രൊവൈഡറിന്റെ API പതിപ്പുകളിൽ **ഉൾപ്പെടില്ല** inference/ഡാറ്റാ പ്ലെയിൻ API പതിപ്പുകൾ. പുതിയ v1 ക്ലയന്റുകൾ ഉപയോഗിക്കുന്നത് `/openai/v1/` തീയതിയോടുകൂടിയ പതിപ്പില്ലാതെ `api-version`ആണ്; രണ്ട് ക്ലയന്റ് കോൺഫിഗറേഷനുകളും കൂട്ടിക്കലർത്തരുത്.

## Azure AI Search പ്രശ്നങ്ങൾ

### പ്രശ്നം: Search സേവനത്തിന്റെ വിലനില മതിയാകുന്നില്ല

**ലക്ഷണങ്ങൾ:**
```
Error: Semantic search requires Basic tier or higher
```

**പരിഹാരങ്ങൾ:**

1. **പിന്തുണയ്ക്കുന്ന വിലനില ഉപയോഗിക്കുക:**

Semantic ranker-ന് Basic അല്ലെങ്കിൽ അതിനുമുകളിലുള്ള നിര ആവശ്യമാണ്. Free-യിൽ നിന്ന്/Basic-ലേക്ക് മാറുമ്പോൾ പുതിയ search service സൃഷ്ടിച്ച് ഇൻഡക്സുകൾ വീണ്ടും നിർമ്മിക്കേണ്ടിവരാം; SKU തിരുത്തിയാൽ അതേ സേവനത്തിൽ അപ്‌ഗ്രേഡ് ഉറപ്പാകില്ല.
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

2. **Semantic Search പ്രവർത്തനരഹിതമാക്കുക (വികസനം):**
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

### പ്രശ്നം: ഇൻഡക്സ് സൃഷ്ടിക്കൽ പരാജയങ്ങൾ

**ലക്ഷണങ്ങൾ:**
```
Error: Cannot create index, insufficient permissions
```

**പരിഹാരങ്ങൾ:**

1. **Search സേവനത്തിന്റെ കീകൾ പരിശോധിക്കുക:**
```bash
# Get search service admin key
az search admin-key show \
  --service-name YOUR_SEARCH_SERVICE \
  --resource-group YOUR_RG
```

2. **ഇൻഡക്സ് സ്കീമ പരിശോധിക്കുക:**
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

3. **Managed Identity ഉപയോഗിക്കുക:**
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

## Container Apps വിന്യാസത്തിലെ പ്രശ്നങ്ങൾ

### പ്രശ്നം: കണ്ടെയ്‌നർ നിർമ്മാണം പരാജയപ്പെടുന്നു

**ലക്ഷണങ്ങൾ:**
```
Error: Failed to build container image
```

**പരിഹാരങ്ങൾ:**

1. **Dockerfile വാക്യഘടന പരിശോധിക്കുക:**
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

2. **ഡിപൻഡൻസികൾ സാധൂകരിക്കുക:**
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

3. **ഹെൽത്ത് ചെക്ക് ചേർക്കുക:**
```python
# main.py - Add health check endpoint
from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
```

### പ്രശ്നം: Container App ആരംഭിക്കുന്നതിൽ പരാജയം

**ലക്ഷണങ്ങൾ:**
```
Error: Container failed to start within timeout period
```

**പരിഹാരങ്ങൾ:**

1. **ആരംഭ സമയപരിധി വർധിപ്പിക്കുക:**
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

2. **മോഡൽ ലോഡിംഗ് ഒപ്റ്റിമൈസ് ചെയ്യുക:**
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

## പ്രാമാണീകരണവും അനുമതികളുമായി ബന്ധപ്പെട്ട പിശകുകളും

### പ്രശ്നം: Managed Identity-യുടെ അനുമതി നിഷേധിച്ചു

**ലക്ഷണങ്ങൾ:**
```
Error: Authentication failed for Microsoft Foundry Models Service
```

**പരിഹാരങ്ങൾ:**

1. **റോൾ അസൈൻമെന്റുകൾ പരിശോധിക്കുക:**
```bash
# Check current role assignments
az role assignment list \
  --assignee YOUR_MANAGED_IDENTITY_ID \
  --scope /subscriptions/YOUR_SUBSCRIPTION/resourceGroups/YOUR_RG
```

2. **ആവശ്യമായ റോളുകൾ നൽകുക:**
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

3. **പ്രാമാണീകരണം പരീക്ഷിക്കുക:**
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

ടോക്കൺ ലഭ്യമാക്കാൻ കഴിയുന്നത് പ്രാമാണീകരണം ശരിയാണെന്ന് തെളിയിക്കുന്നു; മോഡൽ പ്രവർത്തിപ്പിക്കാനുള്ള അനുമതിയുണ്ടെന്ന് അതുകൊണ്ട് തെളിയിക്കാനാവില്ല. ഉദ്ദേശിച്ച പ്രവർത്തനം പ്രത്യേകം പരീക്ഷിക്കുക. പ്രാദേശികമായി, `DefaultAzureCredential` ഡെവലപ്പർ ക്രെഡൻഷ്യലുകൾ ഉപയോഗിച്ചേക്കാം; Azure-ൽ, ഉദ്ദേശിച്ച managed identity തന്നെയാണ് തിരഞ്ഞെടുത്തിരിക്കുന്നതെന്ന് ഉറപ്പാക്കുക.

### പ്രശ്നം: Key Vault-ലേക്കുള്ള പ്രവേശനം നിഷേധിച്ചു

**ലക്ഷണങ്ങൾ:**
```
Error: The user, group or application does not have secrets get permission
```

**പരിഹാരങ്ങൾ:**

1. **Key Vault അനുമതികൾ നൽകുക:**

ഇനിപ്പറയുന്ന access-policy ഭാഗം ഉപയോഗിക്കുക, അതും `enableRbacAuthorization: false`ഉള്ള vault-ന് മാത്രമായി. RBAC സജ്ജമാക്കിയ vault-നായി ഓപ്ഷൻ 2 ഉപയോഗിക്കുക; access policy ചേർത്താൽ RBAC മോഡിൽ ഡാറ്റാ പ്ലെയിൻ പ്രവേശനം ലഭിക്കില്ല.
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

2. **Access Policies-നു പകരം RBAC ഉപയോഗിക്കുക:**

Vault-ൽ `enableRbacAuthorization: true`ഉണ്ടായിരിക്കണം; അനുമതി മോഡൽ മാറ്റുമ്പോൾ നിലവിലുള്ള പ്രവേശന ക്രമീകരണങ്ങളുടെ ആസൂത്രിത മൈഗ്രേഷൻ ആവശ്യമാണ്.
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

## മോഡൽ വിന്യാസത്തിലെ പരാജയങ്ങൾ

### പ്രശ്നം: മോഡൽ പതിപ്പ് ലഭ്യമല്ല

**ലക്ഷണങ്ങൾ:**
```
Error: Model version 'gpt-4-32k' is not available
```

**പരിഹാരങ്ങൾ:**

1. **ലഭ്യമായ മോഡലുകൾ പരിശോധിക്കുക:**
```bash
# List available models
az cognitiveservices account list-models \
  --name YOUR_OPENAI_RESOURCE \
  --resource-group YOUR_RG \
  --query "[].{name:name, version:version}" \
  --output table
```

2. **ലഭ്യമായ ഒരു മോഡൽ വ്യക്തമായി തിരഞ്ഞെടുക്കുക:**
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

3. **വിന്യസിക്കുന്നതിന് മുമ്പ് മോഡൽ സാധൂകരിക്കുക:**
```bash
# Management-plane catalog for the actual account
az cognitiveservices account list-models \
  --name YOUR_OPENAI_RESOURCE --resource-group YOUR_RG --output json
# Inspect model/version and supported SKUs; check regional quota separately.
```

## പ്രകടനവും സ്കെയിലിംഗും സംബന്ധിച്ച പ്രശ്നങ്ങൾ

### പ്രശ്നം: പ്രതികരണങ്ങളിൽ ഉയർന്ന ലേറ്റൻസി

**ലക്ഷണങ്ങൾ:**
- പ്രതികരണ സമയങ്ങൾ > 30 സെക്കൻഡ്
- സമയപരിധി കഴിഞ്ഞുള്ള പിശകുകൾ
- ഉപയോക്തൃ അനുഭവം മോശമാകുന്നു

**പരിഹാരങ്ങൾ:**

1. **അഭ്യർത്ഥനകൾക്കുള്ള സമയപരിധികൾ നടപ്പിലാക്കുക:**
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

2. **പ്രതികരണ കാഷിംഗ് ചേർക്കുക:**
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

3. **ഓട്ടോ-സ്കെയിലിംഗ് കോൺഫിഗർ ചെയ്യുക:**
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

### പ്രശ്നം: മെമ്മറി പിശകുകൾ

**ലക്ഷണങ്ങൾ:**
```
Error: Container killed due to memory limit exceeded
```

**പരിഹാരങ്ങൾ:**

1. **മെമ്മറി അനുവദിക്കൽ വർധിപ്പിക്കുക:**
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

2. **മെമ്മറി ഉപയോഗം ഒപ്റ്റിമൈസ് ചെയ്യുക:**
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

## ചെലവും ക്വോട്ടാ മാനേജ്മെന്റും

### പ്രശ്നം: പ്രതീക്ഷിച്ചതിലും കൂടുതലായ ചെലവ്

**ലക്ഷണങ്ങൾ:**
- Azure ബിൽ പ്രതീക്ഷിച്ചതിലും കൂടുതലാണ്
- ടോക്കൺ ഉപയോഗം കണക്കുകൂട്ടലുകൾ കവിയുന്നു
- ബജറ്റ് അലേർട്ടുകൾ പ്രവർത്തനക്ഷമമായി

**പരിഹാരങ്ങൾ:**

1. **ചെലവ് നിയന്ത്രണങ്ങൾ നടപ്പിലാക്കുക:**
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

ഈ ഇൻ-മെമ്മറി കൗണ്ടർ ഉദാഹരണത്തിന് മാത്രമുള്ളതാണ്; പ്രതിമാസ ചെലവ് നിയന്ത്രിക്കില്ല: പുനരാരംഭിക്കുമ്പോൾ ഇത് പുനഃക്രമീകരിക്കപ്പെടും, റെപ്ലിക്കകൾക്കിടയിൽ പങ്കിടില്ല, ഒരു കോൾ കഴിഞ്ഞാണ് ഉപയോഗം പരിശോധിക്കുന്നത്. യഥാർത്ഥ പരിധിക്ക് സ്ഥിരമായ അക്കൗണ്ടിംഗ്, അഭ്യർത്ഥനകൾക്ക് മുമ്പുള്ള സമകാലികത സുരക്ഷിതമാക്കിയ റിസർവേഷനുകൾ, പ്രതിമാസ പുനഃക്രമീകരണ നയം എന്നിവ ആവശ്യമാണ്. കണ്ടെയ്‌നർ മെമ്മറി മെട്രിക്കുകൾ cgroup പരിധികളും കണക്കിലെടുക്കണം; `psutil.virtual_memory()` കണ്ടെയ്‌നർ പരിധി അളക്കാൻ വിശ്വസനീയമല്ല, കൂടാതെ garbage collection മെമ്മറി പരിധി നടപ്പിലാക്കുന്നുമില്ല.

2. **ചെലവ് അലേർട്ടുകൾ സജ്ജീകരിക്കുക:**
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

ടെംപ്ലേറ്റിൽ `budgetStartDate` ഉം `budgetEndDate` ഉം നിർവചിക്കുക. ബജറ്റുകൾ അറിയിപ്പുകൾ നൽകും; അവ റിസോഴ്‌സുകൾ നിർത്തുകയോ കർശനമായ ചെലവ് പരിധി ഏർപ്പെടുത്തുകയോ ചെയ്യില്ല.

3. **മോഡൽ തിരഞ്ഞെടുപ്പ് ഒപ്റ്റിമൈസ് ചെയ്യുക:**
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

## ഡീബഗ്ഗിംഗ് ഉപകരണങ്ങളും സാങ്കേതികവിദ്യകളും

### AZD ഡീബഗ്ഗിംഗ് കമാൻഡുകൾ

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

### ഡയഗ്നോസ്റ്റിക്സിനുള്ള AZD AI എക്സ്റ്റൻഷൻ കമാൻഡുകൾ

ഉപയോഗിച്ച് ഏജന്റുകൾ വിന്യസിച്ചിട്ടുണ്ടെങ്കിൽ `azd ai agent init`, ഈ അധിക ഉപകരണങ്ങളും ലഭ്യമാണ്:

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

> **നുറുങ്ങ്:** ഉപയോഗിച്ച് `azd infra generate` IaC ഡിസ്കിലേക്ക് എഴുതാം; അങ്ങനെ ഏതെല്ലാം റിസോഴ്‌സുകളാണ് പ്രൊവിഷൻ ചെയ്തതെന്ന് കൃത്യമായി പരിശോധിക്കാം. റിസോഴ്‌സ് കോൺഫിഗറേഷൻ പ്രശ്നങ്ങൾ ഡീബഗ്ഗ് ചെയ്യുമ്പോൾ ഇത് ഏറെ പ്രയോജനകരമാണ്. പൂർണ്ണ വിവരങ്ങൾക്ക് കാണുക [AZD AI CLI റഫറൻസ്](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) വിശദാംശങ്ങൾക്ക്.

**GA പ്രവർത്തനക്രമ ഡയഗ്നോസ്റ്റിക്സ് (2026-11-09):** പരിശോധിക്കുക `azd version` കുറഞ്ഞത് 1.37.0 ആണെന്ന് ഉറപ്പാക്കി `azd ext list --installed`പരിശോധിക്കുക. ആദ്യം `azd update` അല്ലെങ്കിൽ അതിന്റെ ഇൻസ്റ്റാളർ ഉപയോഗിച്ച് കോർ CLI അപ്ഡേറ്റ് ചെയ്യുക; തുടർന്ന് `azd ext upgrade microsoft.foundry`ഉപയോഗിച്ച് ബണ്ടിൽ അപ്ഡേറ്റ് ചെയ്യുക. പ്രാദേശിക പരാജയങ്ങൾക്ക്, നിലവിലെ uv, അടിസ്ഥാന സാമ്പിളിന് Python 3.13+, സേവന കോൺഫിഗറേഷനിലെ `PYTHONNOUSERSITE: "1"` എന്നതും `DefaultAzureCredential`ഉപയോഗിക്കുന്ന Azure ക്രെഡൻഷ്യലുകളും പരിശോധിക്കുക. പ്രോജക്റ്റ് ഡയറക്ടറിയിലെ മറ്റൊരു ടെർമിനലിൽ നിന്ന് `azd ai agent run` വിളിക്കുമ്പോൾ `--local` പ്രവർത്തിപ്പിച്ചുകൊണ്ടിരിക്കുക.

പ്രൊവിഷനിംഗ് വിജയിച്ചതുകൊണ്ട് ഡെവലപ്പർക്ക് ഡാറ്റാ പ്ലെയിൻ പ്രവേശനമുണ്ടെന്ന് തെളിയില്ല. RBAC മുന്നറിയിപ്പുകളും [ഹോസ്റ്റ് ചെയ്ത ഏജന്റിന്റെ അനുമതി മാട്രിക്സും](https://learn.microsoft.com/azure/foundry/agents/concepts/hosted-agent-permissions)പരിശോധിക്കുക. സമയപരിധി കഴിഞ്ഞതുകൊണ്ട് വിന്യാസം പരാജയപ്പെട്ടെന്ന് ഉറപ്പിക്കാനാവില്ല: വീണ്ടും ശ്രമിക്കുന്നതിന് മുമ്പ് ശ്രമിച്ച പതിപ്പും ലോഗുകളും പരിശോധിക്കുക. മുമ്പത്തെ ഏജന്റുകളിലെ beta.23 പതിപ്പ് ഈ മുന്നറിയിപ്പുകളും A2A ഔട്ട്പുട്ടും മെച്ചപ്പെടുത്തിയിരുന്നു; ആ ചരിത്രപരമായ പരിഹാരങ്ങൾ വിവരിച്ചിരിക്കുന്നത് [റിലീസ് കുറിപ്പുകളിലാണ്](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes); ആ beta ഇൻസ്റ്റാൾ ചെയ്യേണ്ടതില്ല.

ലഭ്യമല്ലെങ്കിൽ `azd ai eval` വേർതിരിച്ച് ഇൻസ്റ്റാൾ ചെയ്യുക; GA ബണ്ടിലിൽ അത് ഉൾപ്പെടുന്നില്ല. പഴയ ട്യൂട്ടോറിയലിലെ ഏജന്റ് മൂല്യനിർണയ കമാൻഡ് മൈഗ്രേഷൻ മാർഗനിർദേശം മാത്രം കാണിക്കുന്നുവെങ്കിൽ, വേറിട്ട `azure.ai.evaluations` പ്രവർത്തനക്രമം ഉപയോഗിക്കുക. Optimization-ന്റെ `azd ai eval` ഇനി പിന്തുണയ്ക്കുന്നില്ല `--config` പഴയ മൂല്യനിർണയ ഫയലുകൾ. കാണുക [മൂല്യനിർണയ മൈഗ്രേഷൻ](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) കൂടാതെ [ഒപ്റ്റിമൈസേഷൻ മൈഗ്രേഷൻ](../chapter-08-production/production-ai-practices.md#optimization-configuration-migration).

### ആപ്ലിക്കേഷൻ ഡീബഗ്ഗിംഗ്

1. **ഘടനാപരമായ ലോഗിംഗ്:**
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

2. **ഹെൽത്ത് ചെക്ക് എൻഡ്‌പോയിന്റുകൾ:**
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

3. **പ്രകടന നിരീക്ഷണം:**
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

## സാധാരണ പിശക് കോഡുകളും പരിഹാരങ്ങളും

| പിശക് കോഡ് | വിവരണം | പരിഹാരം |
|------------|-------------|----------|
| 401 | അനധികൃതം | API കീകളും managed identity കോൺഫിഗറേഷനും പരിശോധിക്കുക |
| 403 | നിരോധിച്ചിരിക്കുന്നു | RBAC റോൾ അസൈൻമെന്റുകൾ പരിശോധിക്കുക |
| 429 | അഭ്യർത്ഥന നിരക്ക് പരിധി കവിഞ്ഞു | എക്സ്പോണൻഷ്യൽ ബാക്ക്ഓഫോടുകൂടിയ റിട്രൈ ലോജിക് നടപ്പിലാക്കുക |
| 500 | ആന്തരിക സെർവർ പിശക് | മോഡൽ വിന്യാസത്തിന്റെ നിലയും ലോഗുകളും പരിശോധിക്കുക |
| 503 | സേവനം ലഭ്യമല്ല | സേവനത്തിന്റെ നിലയും മേഖലയിലെ ലഭ്യതയും പരിശോധിക്കുക |

## അടുത്ത ഘട്ടങ്ങൾ

1. **പരിശോധിക്കുക [AI മോഡൽ വിന്യാസ ഗൈഡ്](../chapter-02-ai-development/ai-model-deployment.md)** വിന്യാസത്തിലെ മികച്ച രീതികൾക്കായി
2. **പൂർത്തിയാക്കുക [പ്രൊഡക്ഷൻ AI രീതികൾ](../chapter-08-production/production-ai-practices.md)** എന്റർപ്രൈസിന് അനുയോജ്യമായ പരിഹാരങ്ങൾക്കായി
3. **ചേരുക [Microsoft Foundry Discord-ൽ](https://aka.ms/foundry/discord)** കമ്മ്യൂണിറ്റി പിന്തുണയ്ക്കായി
4. **പ്രശ്നങ്ങൾ സമർപ്പിക്കുക** ലേക്ക് [AZD GitHub ശേഖരം](https://github.com/Azure/azure-dev) AZD-നിർദ്ദിഷ്ട പ്രശ്നങ്ങൾക്കായി

## വിഭവങ്ങൾ

- [Azure OpenAI ക്വോട്ടയും ത്രോട്ടിലിംഗും സംബന്ധിച്ച ട്രബിൾഷൂട്ടിംഗ്](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/quota)
- [Container Apps ട്രബിൾഷൂട്ടിംഗ്](https://learn.microsoft.com/azure/container-apps/troubleshooting)
- [Azure AI Search ട്രബിൾഷൂട്ടിംഗ്](https://learn.microsoft.com/azure/search/search-monitor-logs)
- [**Azure Diagnostics Agent Skill**](https://skills.sh/microsoft/github-copilot-for-azure/azure-diagnostics) - നിങ്ങളുടെ എഡിറ്ററിൽ Azure ട്രബിൾഷൂട്ടിംഗ് സ്കില്ലുകൾ ഇൻസ്റ്റാൾ ചെയ്യുക: `npx skills add microsoft/github-copilot-for-azure`

---

**അധ്യായ നാവിഗേഷൻ:**
- **📚 കോഴ്‌സ് ഹോം**: [തുടക്കക്കാർക്കുള്ള AZD](../../README.md)
- **📖 നിലവിലെ അധ്യായം**: അധ്യായം 7 - ട്രബിൾഷൂട്ടിംഗും ഡീബഗ്ഗിംഗും
- **⬅️ മുമ്പത്തേത്**: [ഡീബഗ്ഗിംഗ് ഗൈഡ്](debugging.md)
- **➡️ അടുത്ത അധ്യായം**: [അധ്യായം 8: പ്രൊഡക്ഷനും എന്റർപ്രൈസ് മാതൃകകളും](../chapter-08-production/production-ai-practices.md)
- **🤖 ബന്ധപ്പെട്ടവ**: [അധ്യായം 2: AI-ആദ്യ വികസനം](../chapter-02-ai-development/microsoft-foundry-integration.md)
- **📖 റഫറൻസ്**: [Azure Developer CLI ട്രബിൾഷൂട്ടിംഗ്](https://learn.microsoft.com/azure/developer/azure-developer-cli/troubleshoot)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->