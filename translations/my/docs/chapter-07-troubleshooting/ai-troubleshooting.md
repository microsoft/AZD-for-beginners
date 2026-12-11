# AI အထူးပြု ပြဿနာဖြေရှင်းခြင်း လမ်းညွှန်

**အခန်းသို့ သွားရန်:**
- **📚 သင်တန်း ပင်မစာမျက်နှာ**: [စတင်လေ့လာသူများအတွက် AZD](../../README.md)
- **📖 လက်ရှိအခန်း**: အခန်း ၇ - ပြဿနာဖြေရှင်းခြင်းနှင့် အမှားရှာဖွေခြင်း
- **⬅️ ယခင်**: [အမှားရှာဖွေခြင်း လမ်းညွှန်](debugging.md)
- **➡️ နောက်အခန်း**: [အခန်း ၈ - ထုတ်လုပ်ရေးနှင့် လုပ်ငန်းအဆင့် ပုံစံများ](../chapter-08-production/production-ai-practices.md)
- **🤖 ဆက်စပ်**: [အခန်း ၂ - AI ကို ဦးစားပေးသော ဖွံ့ဖြိုးရေး](../chapter-02-ai-development/microsoft-foundry-integration.md)

ဤပြည့်စုံသော ပြဿနာဖြေရှင်းခြင်း လမ်းညွှန်တွင် AZD ဖြင့် AI ဖြေရှင်းချက်များကို တပ်ဆင်ရာ၌ ကြုံတွေ့ရလေ့ရှိသော ပြဿနာများအတွက် ဖြေရှင်းနည်းများနှင့် Azure AI ဝန်ဆောင်မှုများအတွက် အထူးသီးသန့် အမှားရှာဖွေသည့် နည်းလမ်းများကို ဖော်ပြထားသည်။

> **အကျုံးဝင်မှု:** ဤနေရာရှိ ညွှန်ကြားချက်များတွင် ဥပမာအရင်းအမြစ်အမည်များကို အသုံးပြုထားသည်။ ၎င်းတို့ကို အစားထိုးပြီး မှန်ကန်သော စာရင်းသွင်းမှုကို ရွေးချယ်ပါ။ Bicep ကုဒ်အပိုင်းများသည် ရှိပြီးသား template ထဲသို့ ပေါင်းထည့်ရန် အစိတ်အပိုင်းများသာဖြစ်ပြီး သီးခြားတပ်ဆင်မှုများ မဟုတ်ပါ။ Python ကုဒ်အတိုများအတွက် ဖော်ပြထားသော SDK များနှင့် အက်ပလီကေးရှင်းဖွဲ့စည်းပုံ သတ်မှတ်မှုများ လိုအပ်သည်။ ဤသုံးသပ်ချက်အတွက် Azure တွင် တိုက်ရိုက်တပ်ဆင်မှု မပြုလုပ်ခဲ့ပါ။

## မာတိကာ

- [Microsoft Foundry Models ဝန်ဆောင်မှု ပြဿနာများ](#microsoft-foundry-models-service-issues)
- [Azure AI Search ပြဿနာများ](#azure-ai-search-problems)
- [Container Apps တပ်ဆင်မှု ပြဿနာများ](#container-apps-deployment-issues)
- [အထောက်အထားစိစစ်ခြင်းနှင့် ခွင့်ပြုချက်ဆိုင်ရာ အမှားများ](#authentication-and-permission-errors)
- [မော်ဒယ်တပ်ဆင်မှု မအောင်မြင်ခြင်း](#model-deployment-failures)
- [စွမ်းဆောင်ရည်နှင့် အလိုအလျောက်ချဲ့ထွင်မှု ပြဿနာများ](#performance-and-scaling-issues)
- [ကုန်ကျစရိတ်နှင့် ခွဲတမ်း စီမံခန့်ခွဲမှု](#cost-and-quota-management)
- [အမှားရှာဖွေရေး ကိရိယာများနှင့် နည်းလမ်းများ](#debugging-tools-and-techniques)

## Microsoft Foundry Models ဝန်ဆောင်မှု ပြဿနာများ

### ပြဿနာ - ဒေသတွင်း OpenAI ဝန်ဆောင်မှု မရနိုင်ခြင်း

**လက္ခဏာများ:**
```
Error: The requested resource type is not available in the location 'westus'
```

**ဖြစ်ရသည့်အကြောင်းရင်းများ:**
- ရွေးချယ်ထားသော ဒေသတွင် Microsoft Foundry Models မရနိုင်ခြင်း
- ဦးစားပေးဒေသများရှိ ခွဲတမ်း ကုန်ဆုံးသွားခြင်း
- ဒေသတွင်း စွမ်းဆောင်ရည် ကန့်သတ်ချက်များ

**ဖြေရှင်းနည်းများ:**

1. **ဒေသ ရရှိနိုင်မှုကို စစ်ဆေးပါ:**
```bash
# Inspect model/deployment-type offerings in a candidate region
az cognitiveservices model list --location eastus2 --output json
# Availability in the catalog does not guarantee quota or physical capacity.
```

2. **AZD ဖွဲ့စည်းပုံသတ်မှတ်မှုကို အပ်ဒိတ်လုပ်ပါ:**
```bash
# For a new environment: choose a supported region with available quota
azd env set AZURE_LOCATION eastus2
# Templates with a separate model-location parameter must wire that value
# through infra/main.parameters.json as documented by the template.
```

3. **အခြားဒေသများကို အသုံးပြုပါ:**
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

### ပြဿနာ - မော်ဒယ်တပ်ဆင်မှု ခွဲတမ်းကျော်လွန်ခြင်း

**လက္ခဏာများ:**
```
Error: Deployment failed due to insufficient quota
```

**ဖြေရှင်းနည်းများ:**

1. **လက်ရှိခွဲတမ်းကို စစ်ဆေးပါ:**
```bash
# Check quota usage
az cognitiveservices usage list \
  --location eastus2 --output table
```

2. **ခွဲတမ်းတိုးမြှင့်ရန် တောင်းဆိုပါ:**
သက်ဆိုင်ရာ စာရင်းသွင်းမှု၊ ဒေသ၊ မော်ဒယ်နှင့် တပ်ဆင်မှုအမျိုးအစားအတွက် Foundry portal ၏ ခွဲတမ်းစီမံခန့်ခွဲမှု လုပ်ငန်းစဉ်ကို အသုံးပြုပါ။ [တရားဝင် ခွဲတမ်းလမ်းညွှန်ချက်](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/quota)ကို ကြည့်ပါ။ VM ခွဲတမ်းတောင်းဆိုမှုသည် မော်ဒယ်ခွဲတမ်းကို တိုးမပေးပါ။

3. **မော်ဒယ်စွမ်းရည်ကို အကောင်းဆုံးဖြစ်အောင် ပြင်ဆင်ပါ:**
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

### ပြဿနာ - API ဗားရှင်း မမှန်ခြင်း

**လက္ခဏာများ:**
```
Error: The API version '2023-05-15' is not available for OpenAI
```

**ဖြေရှင်းနည်းများ:**

1. **ပံ့ပိုးထားသော API ဗားရှင်းကို အသုံးပြုပါ:**
```python
# Stable dated Azure OpenAI data-plane API, where supported by your feature
AZURE_OPENAI_API_VERSION = "2024-10-21"
```

2. **API ဗားရှင်း ကိုက်ညီမှုကို စစ်ဆေးပါ:**
အောက်ပါတို့ကို ကြည့်ပါ [Azure OpenAI API သက်တမ်းစက်ဝန်း ရည်ညွှန်းချက်](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle)။ ARM အရင်းအမြစ်ပံ့ပိုးပေးသူ၏ API ဗားရှင်းများတွင် inference **မ** ဒေတာပလေ့න් API ဗားရှင်းများကို/ဖော်ပြထားပါ။ v1 client အသစ်များတွင် ရက်စွဲမပါသော `/openai/v1/` ကို အသုံးပြုပါ `api-version`။ Client ဖွဲ့စည်းပုံသတ်မှတ်မှု နှစ်မျိုးကို ရောနှောအသုံးမပြုပါနှင့်။

## Azure AI Search ပြဿနာများ

### ပြဿနာ - Search ဝန်ဆောင်မှု၏ ဈေးနှုန်းအဆင့် မလုံလောက်ခြင်း

**လက္ခဏာများ:**
```
Error: Semantic search requires Basic tier or higher
```

**ဖြေရှင်းနည်းများ:**

1. **ပံ့ပိုးထားသော ဈေးနှုန်းအဆင့်ကို အသုံးပြုပါ:**

Semantic ranker အတွက် Basic သို့မဟုတ် ၎င်းထက်မြင့်သောအဆင့် လိုအပ်သည်။ Free မှ/အခြားအဆင့်သို့ ပြောင်းရာတွင် Search ဝန်ဆောင်မှုအသစ်တစ်ခု ဖန်တီးပြီး index များကို ပြန်တည်ဆောက်ရန် လိုအပ်နိုင်သည်။ SKU ကို တည်းဖြတ်ခြင်းဖြင့် လက်ရှိဝန်ဆောင်မှုအတွင်း အဆင့်မြှင့်တင်နိုင်မည်ဟု အာမမခံနိုင်ပါ။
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

2. **Semantic Search ကို ပိတ်ပါ (ဖွံ့ဖြိုးရေး):**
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

### ပြဿနာ - Index ဖန်တီးမှု မအောင်မြင်ခြင်း

**လက္ခဏာများ:**
```
Error: Cannot create index, insufficient permissions
```

**ဖြေရှင်းနည်းများ:**

1. **Search ဝန်ဆောင်မှု ကီးများကို အတည်ပြုပါ:**
```bash
# Get search service admin key
az search admin-key show \
  --service-name YOUR_SEARCH_SERVICE \
  --resource-group YOUR_RG
```

2. **Index Schema ကို စစ်ဆေးပါ:**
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

3. **Managed Identity ကို အသုံးပြုပါ:**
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

## Container Apps တပ်ဆင်မှု ပြဿနာများ

### ပြဿနာ - Container တည်ဆောက်မှု မအောင်မြင်ခြင်း

**လက္ခဏာများ:**
```
Error: Failed to build container image
```

**ဖြေရှင်းနည်းများ:**

1. **Dockerfile အထားအသိုကို စစ်ဆေးပါ:**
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

2. **Dependency များကို အတည်ပြုပါ:**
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

3. **Health Check ထည့်ပါ:**
```python
# main.py - Add health check endpoint
from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
```

### ပြဿနာ - Container App စတင်မှု မအောင်မြင်ခြင်း

**လက္ခဏာများ:**
```
Error: Container failed to start within timeout period
```

**ဖြေရှင်းနည်းများ:**

1. **စတင်မှု အချိန်ကုန်ဆုံးကန့်သတ်ချက်ကို တိုးပါ:**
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

2. **မော်ဒယ်တင်သွင်းမှုကို အကောင်းဆုံးဖြစ်အောင် ပြင်ဆင်ပါ:**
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

## အထောက်အထားစိစစ်ခြင်းနှင့် ခွင့်ပြုချက်ဆိုင်ရာ အမှားများ

### ပြဿနာ - Managed Identity ခွင့်ပြုချက် ငြင်းပယ်ခံရခြင်း

**လက္ခဏာများ:**
```
Error: Authentication failed for Microsoft Foundry Models Service
```

**ဖြေရှင်းနည်းများ:**

1. **Role သတ်မှတ်ပေးမှုများကို အတည်ပြုပါ:**
```bash
# Check current role assignments
az role assignment list \
  --assignee YOUR_MANAGED_IDENTITY_ID \
  --scope /subscriptions/YOUR_SUBSCRIPTION/resourceGroups/YOUR_RG
```

2. **လိုအပ်သော Role များကို သတ်မှတ်ပေးပါ:**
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

3. **အထောက်အထားစိစစ်မှုကို စမ်းသပ်ပါ:**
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

တိုကင်ရယူနိုင်ခြင်းက အထောက်အထားစိစစ်မှု အောင်မြင်ကြောင်းကိုသာ သက်သေပြပြီး မော်ဒယ်ကို ခေါ်ယူအသုံးပြုခွင့် ရှိကြောင်းကို မသက်သေပြပါ။ ရည်ရွယ်ထားသော လုပ်ဆောင်ချက်ကို သီးခြားစမ်းသပ်ပါ။ စက်တွင်းတွင် `DefaultAzureCredential` သည် developer အထောက်အထားများကို အသုံးပြုနိုင်သည်။ Azure တွင် ရည်ရွယ်ထားသော managed identity ကို ရွေးထားကြောင်း အတည်ပြုပါ။

### ပြဿနာ - Key Vault ဝင်ရောက်ခွင့် ငြင်းပယ်ခံရခြင်း

**လက္ခဏာများ:**
```
Error: The user, group or application does not have secrets get permission
```

**ဖြေရှင်းနည်းများ:**

1. **Key Vault ခွင့်ပြုချက်များ ပေးပါ:**

အောက်ပါ access-policy အပိုင်းကို `enableRbacAuthorization: false`ပါသော vault အတွက်သာ အသုံးပြုပါ။ RBAC ဖွင့်ထားသော vault အတွက် ရွေးချယ်စရာ ၂ ကို အသုံးပြုပါ။ RBAC မုဒ်တွင် access policy ထည့်ခြင်းဖြင့် data-plane ဝင်ရောက်ခွင့် မရနိုင်ပါ။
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

2. **Access Policy များအစား RBAC ကို အသုံးပြုပါ:**

Vault တွင် `enableRbacAuthorization: true`ရှိရမည်။ ခွင့်ပြုချက်မော်ဒယ်များကို ပြောင်းလဲရာတွင် ရှိပြီးသား ဝင်ရောက်ခွင့်များကို အစီအစဉ်တကျ ပြောင်းရွှေ့ရန် လိုအပ်သည်။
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

## မော်ဒယ်တပ်ဆင်မှု မအောင်မြင်ခြင်း

### ပြဿနာ - မော်ဒယ်ဗားရှင်း မရနိုင်ခြင်း

**လက္ခဏာများ:**
```
Error: Model version 'gpt-4-32k' is not available
```

**ဖြေရှင်းနည်းများ:**

1. **ရရှိနိုင်သော မော်ဒယ်များကို စစ်ဆေးပါ:**
```bash
# List available models
az cognitiveservices account list-models \
  --name YOUR_OPENAI_RESOURCE \
  --resource-group YOUR_RG \
  --query "[].{name:name, version:version}" \
  --output table
```

2. **ရရှိနိုင်သော မော်ဒယ်တစ်ခုကို အတိအကျ ရွေးပါ:**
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

3. **မတပ်ဆင်မီ မော်ဒယ်ကို အတည်ပြုပါ:**
```bash
# Management-plane catalog for the actual account
az cognitiveservices account list-models \
  --name YOUR_OPENAI_RESOURCE --resource-group YOUR_RG --output json
# Inspect model/version and supported SKUs; check regional quota separately.
```

## စွမ်းဆောင်ရည်နှင့် အလိုအလျောက်ချဲ့ထွင်မှု ပြဿနာများ

### ပြဿနာ - တုံ့ပြန်မှု ကြာချိန်မြင့်ခြင်း

**လက္ခဏာများ:**
- တုံ့ပြန်ချိန်များ > စက္ကန့် ၃၀
- အချိန်ကုန်ဆုံးမှု အမှားများ
- အသုံးပြုသူအတွေ့အကြုံ ညံ့ဖျင်းခြင်း

**ဖြေရှင်းနည်းများ:**

1. **တောင်းဆိုမှု အချိန်ကုန်ဆုံးမှုများ သတ်မှတ်ပါ:**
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

2. **တုံ့ပြန်မှုများကို Cache လုပ်ပါ:**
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

3. **အလိုအလျောက်ချဲ့ထွင်မှုကို ဖွဲ့စည်းသတ်မှတ်ပါ:**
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

### ပြဿနာ - မှတ်ဉာဏ် မလုံလောက်ခြင်းကြောင့် အမှားများဖြစ်ခြင်း

**လက္ခဏာများ:**
```
Error: Container killed due to memory limit exceeded
```

**ဖြေရှင်းနည်းများ:**

1. **မှတ်ဉာဏ် ခွဲဝေပမာဏကို တိုးပါ:**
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

2. **မှတ်ဉာဏ်အသုံးပြုမှုကို အကောင်းဆုံးဖြစ်အောင် ပြင်ဆင်ပါ:**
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

## ကုန်ကျစရိတ်နှင့် ခွဲတမ်း စီမံခန့်ခွဲမှု

### ပြဿနာ - မမျှော်လင့်ထားသော ကုန်ကျစရိတ် မြင့်တက်မှု

**လက္ခဏာများ:**
- Azure ဘေလ်သည် မျှော်မှန်းထားသည်ထက် ပိုများခြင်း
- တိုကင်အသုံးပြုမှုသည် ခန့်မှန်းထားသည်ထက် ကျော်လွန်ခြင်း
- ဘတ်ဂျက်သတိပေးချက်များ ထွက်ပေါ်ခြင်း

**ဖြေရှင်းနည်းများ:**

1. **ကုန်ကျစရိတ် ထိန်းချုပ်မှုများကို အကောင်အထည်ဖော်ပါ:**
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

ဤမှတ်ဉာဏ်အတွင်းရှိ counter သည် ဥပမာပြရန်သာဖြစ်ပြီး လစဉ်အသုံးစရိတ်ကို ထိန်းချုပ်ပေးခြင်း မဟုတ်ပါ။ ပြန်လည်စတင်သည့်အခါ ၎င်းကို ပြန်လည်သုညသတ်မှတ်သည်၊ replica များအကြား မမျှဝေထားဘဲ ခေါ်ဆိုမှုတစ်ခုပြီးမှသာ အသုံးပြုမှုကို စစ်ဆေးသည်။ အမှန်တကယ် ကန့်သတ်ချက်အတွက် တာရှည်ခံသော စာရင်းကိုင်မှု၊ တောင်းဆိုမှုများမပြုမီ တစ်ပြိုင်နက်လုပ်ဆောင်မှုကို လုံခြုံစွာကိုင်တွယ်သည့် ကြိုတင်ခွဲဝေမှုများနှင့် လစဉ်ပြန်လည်သတ်မှတ်သည့် မူဝါဒ လိုအပ်သည်။ Container memory မက်ထရစ်များတွင် cgroup ကန့်သတ်ချက်များကိုလည်း ထည့်သွင်းစဉ်းစားရမည်။ `psutil.virtual_memory()` သည် container ကန့်သတ်ချက်ကို ယုံကြည်စိတ်ချစွာ တိုင်းတာနိုင်သော နည်းလမ်းမဟုတ်သကဲ့သို့ garbage collection ကလည်း မှတ်ဉာဏ်အများဆုံးပမာဏကို အတင်းအကျပ် ကန့်သတ်မပေးပါ။

2. **ကုန်ကျစရိတ် သတိပေးချက်များကို စနစ်ထည့်သွင်းပါ:**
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

သင့် template တွင် `budgetStartDate` နှင့် `budgetEndDate` ကို ကြေညာပါ။ Budget များသည် သတိပေးချက်ပေးသော်လည်း အရင်းအမြစ်များကို ရပ်တန့်ပေးခြင်း သို့မဟုတ် အသုံးစရိတ်ကို အတိအကျ ကန့်သတ်ခြင်း မပြုပါ။

3. **မော်ဒယ်ရွေးချယ်မှုကို အကောင်းဆုံးဖြစ်အောင် ပြင်ဆင်ပါ:**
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

## အမှားရှာဖွေရေး ကိရိယာများနှင့် နည်းလမ်းများ

### AZD အမှားရှာဖွေရေး ညွှန်ကြားချက်များ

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

### ရောဂါရှာဖွေရေးအတွက် AZD AI Extension ညွှန်ကြားချက်များ

အကယ်၍ agent များကို `azd ai agent init`အသုံးပြု၍ တပ်ဆင်ခဲ့ပါက ဤအပိုဆောင်းကိရိယာများကို ရရှိနိုင်သည် -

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

> **အကြံပြုချက်:** ကို အသုံးပြုပြီး IaC ကို disk ထဲသို့ ရေးသားပါ `azd infra generate` ၊ ထို့နောက် မည်သည့်အရင်းအမြစ်များကို တပ်ဆင်ခဲ့ကြောင်း အတိအကျ စစ်ဆေးနိုင်သည်။ အရင်းအမြစ်ဖွဲ့စည်းပုံဆိုင်ရာ ပြဿနာများကို အမှားရှာရာတွင် ဤနည်းသည် အလွန်အသုံးဝင်သည်။ အသေးစိတ်အချက်အလက်များအတွက် [AZD AI CLI ရည်ညွှန်းချက်](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) ကို ကြည့်ပါ။

**GA လုပ်ငန်းစဉ်ဆိုင်ရာ ရောဂါရှာဖွေမှု (2026-11-09):** သည် အနည်းဆုံး 1.37.0 ဖြစ်ကြောင်း အတည်ပြုပြီး `azd version` ကို စစ်ဆေးပါ။ `azd ext list --installed`သို့မဟုတ် ၎င်း၏ installer ကို အသုံးပြု၍ core CLI ကို ဦးစွာ အပ်ဒိတ်လုပ်ပြီးနောက် `azd update` ကို အသုံးပြု၍ bundle ကို အပ်ဒိတ်လုပ်ပါ။ `azd ext upgrade microsoft.foundry`စက်တွင်းတွင် မအောင်မြင်ပါက လက်ရှိ uv၊ အခြေခံနမူနာအတွက် Python 3.13+၊ `PYTHONNOUSERSITE: "1"` ၎င်း၏ ဝန်ဆောင်မှုဖွဲ့စည်းပုံတွင် သတ်မှတ်ထားမှုနှင့် `DefaultAzureCredential`အသုံးပြုသော Azure အထောက်အထားများကို စစ်ဆေးပါ။ `azd ai agent run` ကို ဆက်လက်လည်ပတ်ထားပြီး `--local` ကို project directory အတွင်းရှိ ဒုတိယ terminal မှ ခေါ်ယူပါ။

တပ်ဆင်မှု အောင်မြင်ခြင်းသည် developer တွင် data-plane ဝင်ရောက်ခွင့်ရှိကြောင်း သက်သေမပြပါ။ RBAC သတိပေးချက်များနှင့် [hosted-agent ခွင့်ပြုချက်ဇယား](https://learn.microsoft.com/azure/foundry/agents/concepts/hosted-agent-permissions)ကို ပြန်လည်စစ်ဆေးပါ။ အချိန်ကုန်ဆုံးမှုတစ်ခုတည်းကြောင့် တပ်ဆင်မှု မအောင်မြင်ကြောင်း အတည်မပြုနိုင်ပါ။ ထပ်မံကြိုးစားမီ ကြိုးပမ်းခဲ့သော ဗားရှင်းနှင့် log များကို စစ်ဆေးပါ။ ယခင် agent beta.23 တွင် ဤသတိပေးချက်များနှင့် A2A output ကို ပိုမိုကောင်းမွန်စေခဲ့သည်။ ထိုသမိုင်းဝင် ပြင်ဆင်ချက်များကို [ထုတ်ဝေမှု မှတ်တမ်းများ](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes)တွင် ဖော်ပြထားပြီး ထို beta ကို ထည့်သွင်းရန် လိုအပ်သည်ဟု မဆိုလိုပါ။

ကို `azd ai eval` မရရှိပါက သီးခြားထည့်သွင်းပါ။ `azure.ai.evaluations` ။ GA bundle တွင် ၎င်း မပါဝင်ပါ။ သင်ခန်းစာဟောင်းတစ်ခုရှိ agent-evaluation ညွှန်ကြားချက်က ရွှေ့ပြောင်းခြင်းဆိုင်ရာ လမ်းညွှန်ချက်များကိုသာ ပြသပါက သီးခြား `azd ai eval` လုပ်ငန်းစဉ်ကို အသုံးပြုပါ။ Optimization ၏ `--config` သည် legacy evaluation ဖိုင်များကို လက်မခံတော့ပါ။ [evaluation ရွှေ့ပြောင်းခြင်း](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) နှင့် [optimization ရွှေ့ပြောင်းခြင်း](../chapter-08-production/production-ai-practices.md#optimization-configuration-migration).

### ကို ကြည့်ပါ။

1. **အက်ပလီကေးရှင်း အမှားရှာဖွေခြင်း:**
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

2. **ဖွဲ့စည်းထားသော မှတ်တမ်းရေးသားခြင်း:**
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

3. **ကျန်းမာရေးစစ်ဆေးမှု Endpoint များ:**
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

## စွမ်းဆောင်ရည် စောင့်ကြည့်ခြင်း

| အဖြစ်များသော အမှားကုဒ်များနှင့် ဖြေရှင်းနည်းများ | အမှားကုဒ် | ဖော်ပြချက် |
|------------|-------------|----------|
| 401 | ဖြေရှင်းနည်း | ခွင့်ပြုချက်မရှိခြင်း |
| 403 | API key များနှင့် managed identity ဖွဲ့စည်းပုံသတ်မှတ်မှုကို စစ်ဆေးပါ | ခွင့်ပြုချက်ပိတ်ပင်ခံရခြင်း |
| 429 | RBAC role သတ်မှတ်ပေးမှုများကို အတည်ပြုပါ | တောင်းဆိုမှုနှုန်း ကန့်သတ်ခံရခြင်း |
| 500 | အဆင့်ဆင့်တိုးမြှင့်သည့် စောင့်ဆိုင်းချိန်ဖြင့် ပြန်လည်ကြိုးစားသည့် ယုတ္တိကို အကောင်အထည်ဖော်ပါ | အတွင်းပိုင်း ဆာဗာအမှား |
| 503 | မော်ဒယ်တပ်ဆင်မှု အခြေအနေနှင့် log များကို စစ်ဆေးပါ | ဝန်ဆောင်မှု မရရှိနိုင်ခြင်း |

## ဝန်ဆောင်မှုကျန်းမာရေးနှင့် ဒေသတွင်းရရှိနိုင်မှုကို အတည်ပြုပါ

1. **နောက်တစ်ဆင့်များ [မော်ဒယ်တပ်ဆင်မှု လမ်းညွှန်](../chapter-02-ai-development/ai-model-deployment.md)** ကို ပြန်လည်သုံးသပ်ပြီး တပ်ဆင်မှုဆိုင်ရာ အကောင်းဆုံးကျင့်စဉ်များကို လေ့လာပါ
2. **လုပ်ငန်းသုံး AI အလေ့အကျင့်များ [ကို ပြီးမြောက်အောင် လေ့လာပြီး](../chapter-08-production/production-ai-practices.md)** လုပ်ငန်းအဆင့်သုံး ဖြေရှင်းချက်များကို ရယူပါ
3. **အကူအညီအတွက် [Microsoft Foundry Discord](https://aka.ms/foundry/discord)** သို့ ဝင်ရောက်ပါ
4. **ပြဿနာများကို** တွင် [AZD GitHub repository](https://github.com/Azure/azure-dev) AZD ဆိုင်ရာ ပြဿနာများအတွက် တင်ပြပါ

## အရင်းအမြစ်များ

- [Azure OpenAI ခွဲတမ်းနှင့် တောင်းဆိုမှုနှုန်းကန့်သတ်ခြင်း ပြဿနာဖြေရှင်းခြင်း](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/quota)
- [Container Apps ပြဿနာဖြေရှင်းခြင်း](https://learn.microsoft.com/azure/container-apps/troubleshooting)
- [Azure AI Search ပြဿနာဖြေရှင်းခြင်း](https://learn.microsoft.com/azure/search/search-monitor-logs)
- [**Azure Diagnostics Agent Skill**](https://skills.sh/microsoft/github-copilot-for-azure/azure-diagnostics) - သင့် editor တွင် Azure ပြဿနာဖြေရှင်းရေး skill များကို ထည့်သွင်းပါ - `npx skills add microsoft/github-copilot-for-azure`

---

**အခန်းသို့ သွားရန်:**
- **📚 သင်တန်း ပင်မစာမျက်နှာ**: [စတင်လေ့လာသူများအတွက် AZD](../../README.md)
- **📖 လက်ရှိအခန်း**: အခန်း ၇ - ပြဿနာဖြေရှင်းခြင်းနှင့် အမှားရှာဖွေခြင်း
- **⬅️ ယခင်**: [အမှားရှာဖွေခြင်း လမ်းညွှန်](debugging.md)
- **➡️ နောက်အခန်း**: [အခန်း ၈ - ထုတ်လုပ်ရေးနှင့် လုပ်ငန်းအဆင့် ပုံစံများ](../chapter-08-production/production-ai-practices.md)
- **🤖 ဆက်စပ်**: [အခန်း ၂ - AI ကို ဦးစားပေးသော ဖွံ့ဖြိုးရေး](../chapter-02-ai-development/microsoft-foundry-integration.md)
- **📖 ကိုးကားရန်**: [Azure Developer CLI ပြဿနာဖြေရှင်းခြင်း](https://learn.microsoft.com/azure/developer/azure-developer-cli/troubleshoot)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->