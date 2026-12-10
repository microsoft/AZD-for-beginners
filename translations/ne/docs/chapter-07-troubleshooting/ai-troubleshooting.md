# AI-विशिष्ट समस्या समाधान मार्गदर्शिका

**अध्याय नेभिगेसन:**
- **📚 पाठ्यक्रमको गृहपृष्ठ**: [AZD For Beginners](../../README.md)
- **📖 हालको अध्याय**: अध्याय ७ - समस्या समाधान र डिबगिङ
- **⬅️ अघिल्लो**: [डिबगिङ मार्गदर्शिका](debugging.md)
- **➡️ अर्को अध्याय**: [अध्याय ८: उत्पादन तथा इन्टरप्राइज ढाँचाहरू](../chapter-08-production/production-ai-practices.md)
- **🤖 सम्बन्धित**: [अध्याय २: AI-प्रथम विकास](../chapter-02-ai-development/microsoft-foundry-integration.md)

यो विस्तृत समस्या समाधान मार्गदर्शिकाले AZD प्रयोग गरेर AI समाधानहरू डिप्लोय गर्दा देखिने सामान्य समस्याहरू सम्बोधन गर्छ र Azure AI सेवाहरूका लागि विशेष समाधान तथा डिबगिङ प्रविधिहरू प्रदान गर्छ।

> **दायरा:** कमाण्डहरूमा उदाहरणका स्रोत नामहरू प्रयोग गरिएका छन्; तिनलाई आफ्नो नामले बदल्नुहोस् र सही सदस्यता चयन गर्नुहोस्। Bicep ब्लकहरू विद्यमान टेम्प्लेटमा गाभ्नका लागि दिइएका अंशहरू हुन्, स्वतन्त्र रूपमा डिप्लोय गर्न मिल्ने वस्तु होइनन्। Python स्निपेटहरूका लागि उल्लेख गरिएका SDK र एप्लिकेसन कन्फिगरेसन आवश्यक हुन्छन्। यो समीक्षाका लागि Azure मा कुनै लाइभ डिप्लोयमेन्ट गरिएको थिएन।

## विषयसूची

- [Microsoft Foundry Models सेवाका समस्याहरू](#microsoft-foundry-models-service-issues)
- [Azure AI Search का समस्याहरू](#azure-ai-search-problems)
- [Container Apps डिप्लोयमेन्टका समस्याहरू](#container-apps-deployment-issues)
- [प्रमाणीकरण र अनुमति त्रुटिहरू](#authentication-and-permission-errors)
- [मोडेल डिप्लोयमेन्ट विफलताहरू](#model-deployment-failures)
- [कार्यसम्पादन र स्केलिङका समस्याहरू](#performance-and-scaling-issues)
- [लागत र कोटा व्यवस्थापन](#cost-and-quota-management)
- [डिबगिङका उपकरण र प्रविधिहरू](#debugging-tools-and-techniques)

## Microsoft Foundry Models सेवाका समस्याहरू

### समस्या: क्षेत्रमा OpenAI सेवा उपलब्ध छैन

**लक्षणहरू:**
```
Error: The requested resource type is not available in the location 'westus'
```

**कारणहरू:**
- चयन गरिएको क्षेत्रमा Microsoft Foundry Models उपलब्ध छैन
- रुचाइएका क्षेत्रहरूको कोटा सकिएको
- क्षेत्रीय क्षमता सीमितता

**समाधानहरू:**

1. **क्षेत्रको उपलब्धता जाँच गर्नुहोस्:**
```bash
# Inspect model/deployment-type offerings in a candidate region
az cognitiveservices model list --location eastus2 --output json
# Availability in the catalog does not guarantee quota or physical capacity.
```

2. **AZD कन्फिगरेसन अद्यावधिक गर्नुहोस्:**
```bash
# For a new environment: choose a supported region with available quota
azd env set AZURE_LOCATION eastus2
# Templates with a separate model-location parameter must wire that value
# through infra/main.parameters.json as documented by the template.
```

3. **वैकल्पिक क्षेत्रहरू प्रयोग गर्नुहोस्:**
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

### समस्या: मोडेल डिप्लोयमेन्ट कोटा नाघ्यो

**लक्षणहरू:**
```
Error: Deployment failed due to insufficient quota
```

**समाधानहरू:**

1. **हालको कोटा जाँच गर्नुहोस्:**
```bash
# Check quota usage
az cognitiveservices usage list \
  --location eastus2 --output table
```

2. **कोटा वृद्धि अनुरोध गर्नुहोस्:**
सम्बन्धित सदस्यता, क्षेत्र, मोडेल र डिप्लोयमेन्ट प्रकारका लागि Foundry पोर्टलको कोटा व्यवस्थापन कार्यप्रवाह प्रयोग गर्नुहोस्। हेर्नुहोस् [आधिकारिक कोटा मार्गदर्शन](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/quota)। VM कोटाको अनुरोधले मोडेल कोटा बढाउँदैन।

3. **मोडेल क्षमता अनुकूलन गर्नुहोस्:**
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

### समस्या: अमान्य API संस्करण

**लक्षणहरू:**
```
Error: The API version '2023-05-15' is not available for OpenAI
```

**समाधानहरू:**

1. **समर्थित API संस्करण प्रयोग गर्नुहोस्:**
```python
# Stable dated Azure OpenAI data-plane API, where supported by your feature
AZURE_OPENAI_API_VERSION = "2024-10-21"
```

2. **API संस्करणको अनुकूलता जाँच गर्नुहोस्:**
हेर्नुहोस् [Azure OpenAI API को जीवनचक्र सन्दर्भ](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle)। ARM स्रोत-प्रदायकका API संस्करणहरूले इन्फरेन्स **गर्दैनन्** डाटा-प्लेन API संस्करणहरू सूचीबद्ध। नयाँ v1 क्लाइन्टहरूले/प्रयोग गर्छन्, मिति दिइएको संस्करणबिनाको `/openai/v1/` साथ `api-version`; दुई क्लाइन्ट कन्फिगरेसनलाई नमिसाउनुहोस्।

## Azure AI Search का समस्याहरू

### समस्या: Search सेवाको मूल्य निर्धारण तह अपर्याप्त

**लक्षणहरू:**
```
Error: Semantic search requires Basic tier or higher
```

**समाधानहरू:**

1. **समर्थित मूल्य निर्धारण तह प्रयोग गर्नुहोस्:**

Semantic ranker का लागि Basic वा त्योभन्दा माथिको तह चाहिन्छ। Free बाट/अर्को तहमा जाँदा नयाँ search सेवा सिर्जना गरी इन्डेक्सहरू पुनःनिर्माण गर्नुपर्ने हुन सक्छ; SKU सम्पादन गर्दा त्यहीँ अपग्रेड हुन्छ भन्ने ग्यारेन्टी हुँदैन।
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

2. **Semantic Search निष्क्रिय गर्नुहोस् (विकास):**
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

### समस्या: इन्डेक्स सिर्जना विफलता

**लक्षणहरू:**
```
Error: Cannot create index, insufficient permissions
```

**समाधानहरू:**

1. **Search सेवाका कुञ्जीहरू जाँच गर्नुहोस्:**
```bash
# Get search service admin key
az search admin-key show \
  --service-name YOUR_SEARCH_SERVICE \
  --resource-group YOUR_RG
```

2. **इन्डेक्स स्किमा जाँच गर्नुहोस्:**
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

3. **Managed Identity प्रयोग गर्नुहोस्:**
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

## Container Apps डिप्लोयमेन्टका समस्याहरू

### समस्या: कन्टेनर बिल्ड विफलता

**लक्षणहरू:**
```
Error: Failed to build container image
```

**समाधानहरू:**

1. **Dockerfile को सिन्ट्याक्स जाँच गर्नुहोस्:**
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

2. **निर्भरताहरू प्रमाणीकरण गर्नुहोस्:**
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

3. **हेल्थ चेक थप्नुहोस्:**
```python
# main.py - Add health check endpoint
from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
```

### समस्या: Container App सुरु हुन विफल

**लक्षणहरू:**
```
Error: Container failed to start within timeout period
```

**समाधानहरू:**

1. **स्टार्टअप टाइमआउट बढाउनुहोस्:**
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

2. **मोडेल लोडिङ अनुकूलन गर्नुहोस्:**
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

## प्रमाणीकरण र अनुमति त्रुटिहरू

### समस्या: Managed Identity लाई अनुमति अस्वीकार

**लक्षणहरू:**
```
Error: Authentication failed for Microsoft Foundry Models Service
```

**समाधानहरू:**

1. **भूमिका असाइनमेन्टहरू प्रमाणीकरण गर्नुहोस्:**
```bash
# Check current role assignments
az role assignment list \
  --assignee YOUR_MANAGED_IDENTITY_ID \
  --scope /subscriptions/YOUR_SUBSCRIPTION/resourceGroups/YOUR_RG
```

2. **आवश्यक भूमिकाहरू असाइन गर्नुहोस्:**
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

3. **प्रमाणीकरण परीक्षण गर्नुहोस्:**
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

टोकन प्राप्त हुनुले प्रमाणीकरण भएको प्रमाणित गर्छ, मोडेल चलाउने अनुमति भएको होइन। लक्षित कार्य छुट्टै परीक्षण गर्नुहोस्। स्थानीय रूपमा, `DefaultAzureCredential` ले विकासकर्ता प्रमाणहरू प्रयोग गर्न सक्छ; Azure मा लक्षित managed identity चयन भएको छ कि छैन जाँच गर्नुहोस्।

### समस्या: Key Vault मा पहुँच अस्वीकृत

**लक्षणहरू:**
```
Error: The user, group or application does not have secrets get permission
```

**समाधानहरू:**

1. **Key Vault अनुमतिहरू प्रदान गर्नुहोस्:**

पहुँच-नीति अंश तलको अवस्थामा मात्र प्रयोग गर्नुहोस्: भल्टमा `enableRbacAuthorization: false`। RBAC-सक्षम भल्टका लागि विकल्प २ प्रयोग गर्नुहोस्; पहुँच नीति थप्दा RBAC मोडमा डाटा-प्लेन पहुँच प्राप्त हुँदैन।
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

2. **पहुँच नीतिको सट्टा RBAC प्रयोग गर्नुहोस्:**

भल्टमा `enableRbacAuthorization: true`हुनुपर्छ; अनुमति मोडेल परिवर्तन गर्दा विद्यमान पहुँचको योजनाबद्ध स्थानान्तरण आवश्यक हुन्छ।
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

## मोडेल डिप्लोयमेन्ट विफलताहरू

### समस्या: मोडेल संस्करण उपलब्ध छैन

**लक्षणहरू:**
```
Error: Model version 'gpt-4-32k' is not available
```

**समाधानहरू:**

1. **उपलब्ध मोडेलहरू जाँच गर्नुहोस्:**
```bash
# List available models
az cognitiveservices account list-models \
  --name YOUR_OPENAI_RESOURCE \
  --resource-group YOUR_RG \
  --query "[].{name:name, version:version}" \
  --output table
```

2. **उपलब्ध मोडेल स्पष्ट रूपमा चयन गर्नुहोस्:**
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

3. **डिप्लोयमेन्टअघि मोडेल प्रमाणीकरण गर्नुहोस्:**
```bash
# Management-plane catalog for the actual account
az cognitiveservices account list-models \
  --name YOUR_OPENAI_RESOURCE --resource-group YOUR_RG --output json
# Inspect model/version and supported SKUs; check regional quota separately.
```

## कार्यसम्पादन र स्केलिङका समस्याहरू

### समस्या: उच्च विलम्बताका प्रतिक्रियाहरू

**लक्षणहरू:**
- प्रतिक्रिया समय > ३० सेकेन्ड
- टाइमआउट त्रुटिहरू
- प्रयोगकर्ताको अनुभव कमजोर

**समाधानहरू:**

1. **अनुरोध टाइमआउट लागू गर्नुहोस्:**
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

2. **प्रतिक्रिया क्यासिङ थप्नुहोस्:**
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

3. **अटो-स्केलिङ कन्फिगर गर्नुहोस्:**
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

### समस्या: मेमोरी त्रुटिहरू

**लक्षणहरू:**
```
Error: Container killed due to memory limit exceeded
```

**समाधानहरू:**

1. **मेमोरी आवंटन बढाउनुहोस्:**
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

2. **मेमोरी प्रयोग अनुकूलन गर्नुहोस्:**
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

## लागत र कोटा व्यवस्थापन

### समस्या: अप्रत्याशित रूपमा उच्च लागत

**लक्षणहरू:**
- Azure बिल अपेक्षाभन्दा बढी
- टोकन प्रयोग अनुमानभन्दा बढी
- बजेट अलर्टहरू सक्रिय

**समाधानहरू:**

1. **लागत नियन्त्रण लागू गर्नुहोस्:**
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

यो मेमोरीभित्रको काउन्टर केवल उदाहरणका लागि हो, मासिक खर्च नियन्त्रण होइन: यो पुनःसुरु हुँदा शून्यमा फर्कन्छ, प्रतिकृतिहरूबीच साझा हुँदैन र कलपछि मात्र प्रयोग जाँच गर्छ। वास्तविक सीमा निर्धारण गर्न टिकाउ लेखाजोखा, अनुरोधअघि समवर्ती-सुरक्षित आरक्षण र मासिक रिसेट नीति चाहिन्छ। कन्टेनर मेमोरी मेट्रिक्समा cgroup सीमाहरू पनि समेटिनुपर्छ; `psutil.virtual_memory()` कन्टेनरको सीमा नाप्ने भरपर्दो उपाय होइन, र garbage collection ले मेमोरी सीमा लागू गर्दैन।

2. **लागत अलर्टहरू सेटअप गर्नुहोस्:**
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

घोषणा गर्नुहोस् `budgetStartDate` र `budgetEndDate` आफ्नो टेम्प्लेटमा। बजेटले सूचना दिन्छ; यसले स्रोतहरू रोक्दैन वा खर्चमा कडा सीमा लगाउँदैन।

3. **मोडेल छनोट अनुकूलन गर्नुहोस्:**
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

## डिबगिङका उपकरण र प्रविधिहरू

### AZD डिबगिङ कमाण्डहरू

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

### डायग्नोस्टिक्सका लागि AZD AI एक्सटेन्सन कमाण्डहरू

यदि तपाईंले एजेन्टहरू डिप्लोय गर्नुभएको छ भने `azd ai agent init`, यी थप उपकरणहरू उपलब्ध छन्:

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

> **सुझाव:** प्रयोग गर्नुहोस् `azd infra generate` IaC लाई डिस्कमा लेख्न, ताकि प्रावधान गरिएका स्रोतहरू ठ्याक्कै के हुन् भनेर जाँच्न सकियोस्। स्रोत कन्फिगरेसनका समस्या डिबग गर्दा यो अत्यन्त उपयोगी हुन्छ। पूरा विवरणका लागि हेर्नुहोस् [AZD AI CLI सन्दर्भ](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) ।

**GA कार्यप्रवाह डायग्नोस्टिक्स (2026-11-09):** पुष्टि गर्नुहोस् कि `azd version` कम्तीमा 1.37.0 छ र जाँच गर्नुहोस् `azd ext list --installed`। पहिले core CLI लाई `azd update` वा यसको इन्स्टलरबाट अद्यावधिक गर्नुहोस्, त्यसपछि बन्डललाई `azd ext upgrade microsoft.foundry`बाट अद्यावधिक गर्नुहोस्। स्थानीय विफलताका लागि हालको uv, आधारभूत नमुनाका लागि Python 3.13+, यसको सेवा कन्फिगरेसनमा रहेको `PYTHONNOUSERSITE: "1"` र `DefaultAzureCredential`ले प्रयोग गरेका Azure प्रमाणहरू जाँच गर्नुहोस्। परियोजना डाइरेक्टरीमा रहेको अर्को टर्मिनलबाट `azd ai agent run` चलाउँदै `--local` चलाउनुहोस्।

प्रावधान सफल हुनुको अर्थ विकासकर्तासँग डाटा-प्लेन पहुँच छ भन्ने प्रमाणित हुँदैन। RBAC चेतावनीहरू र [होस्ट गरिएको एजेन्टको अनुमति म्याट्रिक्स](https://learn.microsoft.com/azure/foundry/agents/concepts/hosted-agent-permissions)जाँच गर्नुहोस्। टाइमआउटले डिप्लोयमेन्ट विफल भएको प्रमाणित गर्दैन: पुनःप्रयास गर्नुअघि प्रयास गरिएको संस्करण र लगहरू जाँच गर्नुहोस्। पहिलेका agent beta.23 ले यी चेतावनीहरू र A2A आउटपुट सुधार गरेका थिए; ती ऐतिहासिक सुधारहरू [रिलिज नोटहरू](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes)मा वर्णन गरिएका छन्, त्यो बिटा इन्स्टल गर्नुपर्ने आवश्यकता होइन।

यदि `azd ai eval` उपलब्ध छैन भने, `azure.ai.evaluations` लाई छुट्टै इन्स्टल गर्नुहोस्; GA बन्डलमा यो समावेश छैन। पुरानो ट्युटोरियलको agent-evaluation कमाण्डले केवल माइग्रेसनसम्बन्धी मार्गदर्शन देखाउँछ भने छुट्टै `azd ai eval` कार्यप्रवाह प्रयोग गर्नुहोस्। Optimization को `--config` ले अब पुराना evaluation फाइलहरू स्वीकार गर्दैन। हेर्नुहोस् [evaluation माइग्रेसन](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) र [optimization माइग्रेसन](../chapter-08-production/production-ai-practices.md#optimization-configuration-migration).

### एप्लिकेसन डिबगिङ

1. **संरचित लगिङ:**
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

2. **हेल्थ चेक एन्डपोइन्टहरू:**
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

3. **कार्यसम्पादन अनुगमन:**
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

## सामान्य त्रुटि कोड र समाधानहरू

| त्रुटि कोड | विवरण | समाधान |
|------------|-------------|----------|
| 401 | प्रमाणीकरण असफल | API कुञ्जीहरू र managed identity कन्फिगरेसन जाँच गर्नुहोस् |
| 403 | निषेधित | RBAC भूमिका असाइनमेन्टहरू जाँच गर्नुहोस् |
| 429 | दर सीमा नाघ्यो | घातीय ब्याकअफसहित पुनःप्रयास तर्क लागू गर्नुहोस् |
| 500 | आन्तरिक सर्भर त्रुटि | मोडेल डिप्लोयमेन्टको स्थिति र लगहरू जाँच गर्नुहोस् |
| 503 | सेवा उपलब्ध छैन | सेवाको स्वास्थ्य र क्षेत्रीय उपलब्धता जाँच गर्नुहोस् |

## अर्का चरणहरू

1. **समीक्षा गर्नुहोस् [AI मोडेल डिप्लोयमेन्ट मार्गदर्शिका](../chapter-02-ai-development/ai-model-deployment.md)** डिप्लोयमेन्टका उत्कृष्ट अभ्यासहरूका लागि
2. **पूरा गर्नुहोस् [उत्पादनका लागि AI अभ्यासहरू](../chapter-08-production/production-ai-practices.md)** इन्टरप्राइज-तयार समाधानहरूका लागि
3. **सामेल हुनुहोस् [Microsoft Foundry Discord](https://aka.ms/foundry/discord)** समुदायको सहयोगका लागि
4. **समस्याहरू दर्ता गर्नुहोस्** मा [AZD GitHub repository](https://github.com/Azure/azure-dev) AZD-विशिष्ट समस्याहरूका लागि

## स्रोतहरू

- [Azure OpenAI कोटा र थ्रोटलिङसम्बन्धी समस्या समाधान](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/quota)
- [Container Apps समस्या समाधान](https://learn.microsoft.com/azure/container-apps/troubleshooting)
- [Azure AI Search समस्या समाधान](https://learn.microsoft.com/azure/search/search-monitor-logs)
- [**Azure Diagnostics Agent Skill**](https://skills.sh/microsoft/github-copilot-for-azure/azure-diagnostics) - आफ्नो सम्पादकमा Azure समस्या समाधानका सीपहरू इन्स्टल गर्नुहोस्: `npx skills add microsoft/github-copilot-for-azure`

---

**अध्याय नेभिगेसन:**
- **📚 पाठ्यक्रमको गृहपृष्ठ**: [AZD For Beginners](../../README.md)
- **📖 हालको अध्याय**: अध्याय ७ - समस्या समाधान र डिबगिङ
- **⬅️ अघिल्लो**: [डिबगिङ मार्गदर्शिका](debugging.md)
- **➡️ अर्को अध्याय**: [अध्याय ८: उत्पादन तथा इन्टरप्राइज ढाँचाहरू](../chapter-08-production/production-ai-practices.md)
- **🤖 सम्बन्धित**: [अध्याय २: AI-प्रथम विकास](../chapter-02-ai-development/microsoft-foundry-integration.md)
- **📖 सन्दर्भ**: [Azure Developer CLI समस्या समाधान](https://learn.microsoft.com/azure/developer/azure-developer-cli/troubleshoot)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->