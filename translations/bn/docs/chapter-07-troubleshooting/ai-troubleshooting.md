# AI-নির্দিষ্ট সমস্যা সমাধানের নির্দেশিকা

**অধ্যায় নেভিগেশন:**
- **📚 কোর্সের হোম**: [নতুনদের জন্য AZD](../../README.md)
- **📖 বর্তমান অধ্যায়**: অধ্যায় ৭ - সমস্যা সমাধান ও ডিবাগিং
- **⬅️ আগের**: [ডিবাগিং নির্দেশিকা](debugging.md)
- **➡️ পরের অধ্যায়**: [অধ্যায় ৮: প্রোডাকশন ও এন্টারপ্রাইজ প্যাটার্ন](../chapter-08-production/production-ai-practices.md)
- **🤖 সম্পর্কিত**: [অধ্যায় ২: AI-প্রথম ডেভেলপমেন্ট](../chapter-02-ai-development/microsoft-foundry-integration.md)

এই বিস্তৃত সমস্যা সমাধানের নির্দেশিকায় AZD দিয়ে AI সমাধান স্থাপন করার সময় দেখা দেওয়া সাধারণ সমস্যাগুলোর সমাধান এবং Azure AI পরিষেবার জন্য নির্দিষ্ট ডিবাগিং কৌশল তুলে ধরা হয়েছে।

> **পরিধি:** কমান্ডে উদাহরণ হিসেবে রিসোর্সের নাম ব্যবহার করা হয়েছে; সেগুলো পরিবর্তন করে সঠিক সাবস্ক্রিপশন নির্বাচন করুন। Bicep ব্লকগুলো বিদ্যমান টেমপ্লেটে যুক্ত করার অংশ, স্বতন্ত্র ডেপ্লয়মেন্ট নয়। Python স্নিপেটগুলোর জন্য উল্লেখিত SDK এবং অ্যাপ্লিকেশন কনফিগারেশন প্রয়োজন। এই পর্যালোচনার জন্য Azure-এ কোনো লাইভ ডেপ্লয়মেন্ট চালানো হয়নি।

## সূচিপত্র

- [Microsoft Foundry Models পরিষেবার সমস্যা](#microsoft-foundry-models-service-issues)
- [Azure AI Search-এর সমস্যা](#azure-ai-search-problems)
- [Container Apps ডেপ্লয়মেন্টের সমস্যা](#container-apps-deployment-issues)
- [প্রমাণীকরণ ও অনুমতি সংক্রান্ত ত্রুটি](#authentication-and-permission-errors)
- [মডেল ডেপ্লয়মেন্ট ব্যর্থতা](#model-deployment-failures)
- [পারফরম্যান্স ও স্কেলিংয়ের সমস্যা](#performance-and-scaling-issues)
- [খরচ ও কোটা ব্যবস্থাপনা](#cost-and-quota-management)
- [ডিবাগিংয়ের সরঞ্জাম ও কৌশল](#debugging-tools-and-techniques)

## Microsoft Foundry Models পরিষেবার সমস্যা

### সমস্যা: অঞ্চলে OpenAI পরিষেবা অনুপলব্ধ

**লক্ষণ:**
```
Error: The requested resource type is not available in the location 'westus'
```

**কারণ:**
- নির্বাচিত অঞ্চলে Microsoft Foundry Models উপলব্ধ নয়
- পছন্দের অঞ্চলে কোটা শেষ হয়ে গেছে
- আঞ্চলিক সক্ষমতার সীমাবদ্ধতা

**সমাধান:**

1. **অঞ্চলের প্রাপ্যতা যাচাই করুন:**
```bash
# Inspect model/deployment-type offerings in a candidate region
az cognitiveservices model list --location eastus2 --output json
# Availability in the catalog does not guarantee quota or physical capacity.
```

2. **AZD কনফিগারেশন আপডেট করুন:**
```bash
# For a new environment: choose a supported region with available quota
azd env set AZURE_LOCATION eastus2
# Templates with a separate model-location parameter must wire that value
# through infra/main.parameters.json as documented by the template.
```

3. **বিকল্প অঞ্চল ব্যবহার করুন:**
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

### সমস্যা: মডেল ডেপ্লয়মেন্টের কোটা অতিক্রম হয়েছে

**লক্ষণ:**
```
Error: Deployment failed due to insufficient quota
```

**সমাধান:**

1. **বর্তমান কোটা যাচাই করুন:**
```bash
# Check quota usage
az cognitiveservices usage list \
  --location eastus2 --output table
```

2. **কোটা বৃদ্ধির অনুরোধ করুন:**
প্রভাবিত সাবস্ক্রিপশন, অঞ্চল, মডেল এবং ডেপ্লয়মেন্টের ধরনের জন্য Foundry পোর্টালের কোটা ব্যবস্থাপনার প্রক্রিয়া ব্যবহার করুন। দেখুন [কোটার আনুষ্ঠানিক নির্দেশিকা](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/quota)। VM কোটার অনুরোধ করলে মডেলের কোটা বাড়ে না।

3. **মডেলের সক্ষমতা অপ্টিমাইজ করুন:**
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

### সমস্যা: API সংস্করণ অবৈধ

**লক্ষণ:**
```
Error: The API version '2023-05-15' is not available for OpenAI
```

**সমাধান:**

1. **সমর্থিত API সংস্করণ ব্যবহার করুন:**
```python
# Stable dated Azure OpenAI data-plane API, where supported by your feature
AZURE_OPENAI_API_VERSION = "2024-10-21"
```

2. **API সংস্করণের সামঞ্জস্যতা যাচাই করুন:**
দেখুন [Azure OpenAI API-এর জীবনচক্র-সংক্রান্ত রেফারেন্স](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle)। ARM রিসোর্স-প্রোভাইডারের API সংস্করণে **নেই** ইনফারেন্স/ডেটা-প্লেন API সংস্করণ। নতুন v1 ক্লায়েন্ট ব্যবহার করে `/openai/v1/` তারিখযুক্ত সংস্করণ ছাড়া `api-version`; দুটি ক্লায়েন্ট কনফিগারেশন একসঙ্গে মেশাবেন না।

## Azure AI Search-এর সমস্যা

### সমস্যা: Search পরিষেবার প্রাইসিং টিয়ার অপর্যাপ্ত

**লক্ষণ:**
```
Error: Semantic search requires Basic tier or higher
```

**সমাধান:**

1. **সমর্থিত প্রাইসিং টিয়ার ব্যবহার করুন:**

সেম্যান্টিক র‍্যাঙ্কারের জন্য Basic বা তার চেয়ে উচ্চ টিয়ার প্রয়োজন। Free থেকে/অন্য কোনো টিয়ারে যেতে নতুন Search পরিষেবা তৈরি করে ইনডেক্সগুলো আবার তৈরি করতে হতে পারে; SKU সম্পাদনা করে একই পরিষেবায় আপগ্রেড করা যাবে—এমন নিশ্চয়তা নেই।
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

2. **সেম্যান্টিক সার্চ বন্ধ করুন (ডেভেলপমেন্ট):**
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

### সমস্যা: ইনডেক্স তৈরি ব্যর্থ

**লক্ষণ:**
```
Error: Cannot create index, insufficient permissions
```

**সমাধান:**

1. **Search পরিষেবার কী যাচাই করুন:**
```bash
# Get search service admin key
az search admin-key show \
  --service-name YOUR_SEARCH_SERVICE \
  --resource-group YOUR_RG
```

2. **ইনডেক্স স্কিমা যাচাই করুন:**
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

3. **Managed Identity ব্যবহার করুন:**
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

## Container Apps ডেপ্লয়মেন্টের সমস্যা

### সমস্যা: কনটেইনার বিল্ড ব্যর্থ

**লক্ষণ:**
```
Error: Failed to build container image
```

**সমাধান:**

1. **Dockerfile-এর সিনট্যাক্স যাচাই করুন:**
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

2. **নির্ভরতা যাচাই করুন:**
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

3. **হেলথ চেক যোগ করুন:**
```python
# main.py - Add health check endpoint
from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
```

### সমস্যা: Container App চালু হতে ব্যর্থ

**লক্ষণ:**
```
Error: Container failed to start within timeout period
```

**সমাধান:**

1. **স্টার্টআপের সময়সীমা বাড়ান:**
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

2. **মডেল লোডিং অপ্টিমাইজ করুন:**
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

## প্রমাণীকরণ ও অনুমতি সংক্রান্ত ত্রুটি

### সমস্যা: Managed Identity-এর অনুমতি প্রত্যাখ্যাত

**লক্ষণ:**
```
Error: Authentication failed for Microsoft Foundry Models Service
```

**সমাধান:**

1. **রোল অ্যাসাইনমেন্ট যাচাই করুন:**
```bash
# Check current role assignments
az role assignment list \
  --assignee YOUR_MANAGED_IDENTITY_ID \
  --scope /subscriptions/YOUR_SUBSCRIPTION/resourceGroups/YOUR_RG
```

2. **প্রয়োজনীয় রোল বরাদ্দ করুন:**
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

3. **প্রমাণীকরণ পরীক্ষা করুন:**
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

টোকেন সংগ্রহ করা প্রমাণ করে যে প্রমাণীকরণ হয়েছে, কিন্তু মডেল ব্যবহারের অনুমতি আছে—তা নয়। যে অপারেশনটি করতে চান, সেটি আলাদাভাবে পরীক্ষা করুন। স্থানীয়ভাবে, `DefaultAzureCredential` ডেভেলপারের ক্রেডেনশিয়াল ব্যবহার করতে পারে; Azure-এ যাচাই করুন যে কাঙ্ক্ষিত managed identity-টিই নির্বাচিত হয়েছে।

### সমস্যা: Key Vault-এ প্রবেশাধিকার প্রত্যাখ্যাত

**লক্ষণ:**
```
Error: The user, group or application does not have secrets get permission
```

**সমাধান:**

1. **Key Vault-এর অনুমতি দিন:**

নিচের access-policy অংশটি কেবল এমন vault-এর জন্য ব্যবহার করুন যার `enableRbacAuthorization: false`। RBAC-সক্ষম vault-এর ক্ষেত্রে বিকল্প ২ ব্যবহার করুন; access policy যোগ করলে RBAC মোডে ডেটা-প্লেনে প্রবেশাধিকার দেওয়া হয় না।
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

2. **Access Policy-এর বদলে RBAC ব্যবহার করুন:**

Vault-এ অবশ্যই `enableRbacAuthorization: true`থাকতে হবে; অনুমতির মডেল পরিবর্তন করতে বিদ্যমান অ্যাক্সেসের পরিকল্পিত মাইগ্রেশন প্রয়োজন।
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

## মডেল ডেপ্লয়মেন্ট ব্যর্থতা

### সমস্যা: মডেলের সংস্করণ অনুপলব্ধ

**লক্ষণ:**
```
Error: Model version 'gpt-4-32k' is not available
```

**সমাধান:**

1. **উপলব্ধ মডেল যাচাই করুন:**
```bash
# List available models
az cognitiveservices account list-models \
  --name YOUR_OPENAI_RESOURCE \
  --resource-group YOUR_RG \
  --query "[].{name:name, version:version}" \
  --output table
```

2. **উপলব্ধ মডেলটি স্পষ্টভাবে নির্বাচন করুন:**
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

3. **ডেপ্লয়মেন্টের আগে মডেল যাচাই করুন:**
```bash
# Management-plane catalog for the actual account
az cognitiveservices account list-models \
  --name YOUR_OPENAI_RESOURCE --resource-group YOUR_RG --output json
# Inspect model/version and supported SKUs; check regional quota separately.
```

## পারফরম্যান্স ও স্কেলিংয়ের সমস্যা

### সমস্যা: প্রতিক্রিয়ায় উচ্চ ল্যাটেন্সি

**লক্ষণ:**
- প্রতিক্রিয়ার সময় > ৩০ সেকেন্ড
- টাইমআউট ত্রুটি
- ব্যবহারকারীর অভিজ্ঞতা খারাপ

**সমাধান:**

1. **অনুরোধের টাইমআউট নির্ধারণ করুন:**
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

2. **প্রতিক্রিয়া ক্যাশ করুন:**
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

3. **অটো-স্কেলিং কনফিগার করুন:**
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

### সমস্যা: মেমরির ত্রুটি

**লক্ষণ:**
```
Error: Container killed due to memory limit exceeded
```

**সমাধান:**

1. **মেমরি বরাদ্দ বাড়ান:**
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

2. **মেমরির ব্যবহার অপ্টিমাইজ করুন:**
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

## খরচ ও কোটা ব্যবস্থাপনা

### সমস্যা: অপ্রত্যাশিতভাবে বেশি খরচ

**লক্ষণ:**
- Azure বিল প্রত্যাশার চেয়ে বেশি
- টোকেনের ব্যবহার অনুমানের চেয়ে বেশি
- বাজেট সতর্কতা সক্রিয় হয়েছে

**সমাধান:**

1. **খরচ নিয়ন্ত্রণ চালু করুন:**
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

এই ইন-মেমরি কাউন্টারটি কেবল উদাহরণ, মাসিক খরচ নিয়ন্ত্রণের ব্যবস্থা নয়: পুনরায় চালু হলে এটি রিসেট হয়, একাধিক রেপ্লিকার মধ্যে ভাগ করা হয় না এবং কলের পরেই ব্যবহার যাচাই করে। প্রকৃত সীমার জন্য টেকসই হিসাবরক্ষণ, অনুরোধের আগে কনকারেন্সি-নিরাপদ রিজার্ভেশন এবং মাসিক রিসেট নীতি দরকার। কনটেইনারের মেমরি মেট্রিকে cgroup সীমাও বিবেচনায় নিতে হবে; `psutil.virtual_memory()` কনটেইনারের সীমা মাপার নির্ভরযোগ্য উপায় নয়, আর garbage collection মেমরির সর্বোচ্চ সীমা কার্যকর করে না।

2. **খরচের সতর্কতা সেট আপ করুন:**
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

টেমপ্লেটে `budgetStartDate` এবং `budgetEndDate` ঘোষণা করুন। বাজেট শুধু বিজ্ঞপ্তি দেয়; এটি রিসোর্স বন্ধ করে না বা খরচের কঠোর সীমা আরোপ করে না।

3. **মডেল নির্বাচন অপ্টিমাইজ করুন:**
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

## ডিবাগিংয়ের সরঞ্জাম ও কৌশল

### AZD ডিবাগিং কমান্ড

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

### ডায়াগনস্টিকের জন্য AZD AI এক্সটেনশন কমান্ড

আপনি যদি এজেন্ট ডেপ্লয় করে থাকেন `azd ai agent init`, তাহলে এই অতিরিক্ত সরঞ্জামগুলোও পাওয়া যাবে:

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

> **পরামর্শ:** ব্যবহার করুন `azd infra generate` IaC ডিস্কে লিখতে, যাতে ঠিক কোন রিসোর্সগুলো প্রোভিশন করা হয়েছে তা পরীক্ষা করতে পারেন। রিসোর্স কনফিগারেশনের সমস্যা ডিবাগ করার সময় এটি অত্যন্ত কার্যকর। বিস্তারিত জানতে দেখুন [AZD AI CLI রেফারেন্স](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) ।

**GA ওয়ার্কফ্লোর ডায়াগনস্টিক (2026-11-09):** যাচাই করুন যে `azd version` কমপক্ষে 1.37.0 সংস্করণে আছে, এবং পরীক্ষা করুন `azd ext list --installed`। প্রথমে `azd update` অথবা এর ইনস্টলার দিয়ে মূল CLI আপডেট করুন, তারপর `azd ext upgrade microsoft.foundry`দিয়ে বান্ডল আপডেট করুন। স্থানীয় সমস্যার ক্ষেত্রে বর্তমান uv, সাধারণ নমুনার জন্য Python 3.13 বা তার পরের সংস্করণ, পরিষেবার কনফিগারেশনে `PYTHONNOUSERSITE: "1"` এবং `DefaultAzureCredential`যে Azure ক্রেডেনশিয়াল ব্যবহার করে তা যাচাই করুন। `azd ai agent run` চালু রাখুন এবং প্রজেক্ট ডিরেক্টরিতে দ্বিতীয় টার্মিনাল থেকে `--local` চালান।

প্রোভিশনিং সফল হওয়া মানেই ডেভেলপারের ডেটা-প্লেনে প্রবেশাধিকার আছে—এমন নয়। RBAC সতর্কতাগুলো এবং [হোস্টেড-এজেন্টের অনুমতি ম্যাট্রিক্স](https://learn.microsoft.com/azure/foundry/agents/concepts/hosted-agent-permissions)পর্যালোচনা করুন। টাইমআউট মানেই ডেপ্লয়মেন্ট ব্যর্থ হয়েছে—এমন নয়: আবার চেষ্টা করার আগে যে সংস্করণটি ব্যবহারের চেষ্টা হয়েছে এবং তার লগ পরীক্ষা করুন। আগের এজেন্টদের beta.23 সংস্করণে এসব সতর্কতা এবং A2A আউটপুট উন্নত হয়েছিল; ঐতিহাসিক সংশোধনগুলো [রিলিজ নোটে](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes)বর্ণিত আছে, তবে সেই beta ইনস্টল করা বাধ্যতামূলক নয়।

যদি `azd ai eval` না থাকে, তাহলে আলাদাভাবে `azure.ai.evaluations` ইনস্টল করুন; GA বান্ডলে এটি অন্তর্ভুক্ত নেই। পুরোনো টিউটোরিয়ালের এজেন্ট-ইভ্যালুয়েশন কমান্ডটি যদি শুধু মাইগ্রেশনের নির্দেশনা দেখায়, তাহলে আলাদা `azd ai eval` ওয়ার্কফ্লো ব্যবহার করুন। Optimization-এর `--config` এখন আর পুরোনো ইভ্যালুয়েশন ফাইল গ্রহণ করে না। দেখুন [ইভ্যালুয়েশন মাইগ্রেশন](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) এবং [অপ্টিমাইজেশন মাইগ্রেশন](../chapter-08-production/production-ai-practices.md#optimization-configuration-migration).

### অ্যাপ্লিকেশন ডিবাগিং

1. **স্ট্রাকচার্ড লগিং:**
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

2. **হেলথ চেক এন্ডপয়েন্ট:**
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

3. **পারফরম্যান্স মনিটরিং:**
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

## সাধারণ ত্রুটি কোড ও সমাধান

| ত্রুটি কোড | বর্ণনা | সমাধান |
|------------|-------------|----------|
| 401 | অননুমোদিত | API কী এবং managed identity কনফিগারেশন যাচাই করুন |
| 403 | অনুমতি নেই | RBAC রোল অ্যাসাইনমেন্ট যাচাই করুন |
| 429 | অনুরোধের হার সীমিত | এক্সপোনেনশিয়াল ব্যাকঅফসহ পুনরায় চেষ্টা করার লজিক যুক্ত করুন |
| 500 | অভ্যন্তরীণ সার্ভার ত্রুটি | মডেল ডেপ্লয়মেন্টের অবস্থা এবং লগ পরীক্ষা করুন |
| 503 | পরিষেবা অনুপলব্ধ | পরিষেবার স্বাস্থ্য এবং আঞ্চলিক প্রাপ্যতা যাচাই করুন |

## পরবর্তী পদক্ষেপ

1. **পর্যালোচনা করুন [AI মডেল ডেপ্লয়মেন্ট নির্দেশিকা](../chapter-02-ai-development/ai-model-deployment.md)** ডেপ্লয়মেন্টের সেরা অনুশীলন সম্পর্কে জানতে
2. **সম্পূর্ণ করুন [প্রোডাকশনে AI ব্যবহারের অনুশীলন](../chapter-08-production/production-ai-practices.md)** এন্টারপ্রাইজ-উপযোগী সমাধানের জন্য
3. **যোগ দিন [Microsoft Foundry Discord-এ](https://aka.ms/foundry/discord)** কমিউনিটির সহায়তা পেতে
4. **সমস্যা জানান** এখানে [AZD GitHub রিপোজিটরিতে](https://github.com/Azure/azure-dev) AZD-নির্দিষ্ট সমস্যার জন্য

## রিসোর্স

- [Azure OpenAI কোটা ও থ্রটলিং সমস্যা সমাধান](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/quota)
- [Container Apps-এর সমস্যা সমাধান](https://learn.microsoft.com/azure/container-apps/troubleshooting)
- [Azure AI Search-এর সমস্যা সমাধান](https://learn.microsoft.com/azure/search/search-monitor-logs)
- [**Azure Diagnostics Agent Skill**](https://skills.sh/microsoft/github-copilot-for-azure/azure-diagnostics) - আপনার এডিটরে Azure সমস্যা সমাধানের স্কিল ইনস্টল করুন: `npx skills add microsoft/github-copilot-for-azure`

---

**অধ্যায় নেভিগেশন:**
- **📚 কোর্সের হোম**: [নতুনদের জন্য AZD](../../README.md)
- **📖 বর্তমান অধ্যায়**: অধ্যায় ৭ - সমস্যা সমাধান ও ডিবাগিং
- **⬅️ আগের**: [ডিবাগিং নির্দেশিকা](debugging.md)
- **➡️ পরের অধ্যায়**: [অধ্যায় ৮: প্রোডাকশন ও এন্টারপ্রাইজ প্যাটার্ন](../chapter-08-production/production-ai-practices.md)
- **🤖 সম্পর্কিত**: [অধ্যায় ২: AI-প্রথম ডেভেলপমেন্ট](../chapter-02-ai-development/microsoft-foundry-integration.md)
- **📖 রেফারেন্স**: [Azure Developer CLI সমস্যা সমাধান](https://learn.microsoft.com/azure/developer/azure-developer-cli/troubleshoot)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->