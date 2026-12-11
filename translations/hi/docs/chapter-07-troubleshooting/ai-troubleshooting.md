# AI-विशिष्ट समस्या निवारण मार्गदर्शिका

**अध्याय नेविगेशन:**
- **📚 पाठ्यक्रम का मुख्य पृष्ठ**: [शुरुआती लोगों के लिए AZD](../../README.md)
- **📖 वर्तमान अध्याय**: अध्याय 7 - समस्या निवारण और डिबगिंग
- **⬅️ पिछला**: [डिबगिंग मार्गदर्शिका](debugging.md)
- **➡️ अगला अध्याय**: [अध्याय 8: प्रोडक्शन और एंटरप्राइज़ पैटर्न](../chapter-08-production/production-ai-practices.md)
- **🤖 संबंधित**: [अध्याय 2: AI-प्रथम विकास](../chapter-02-ai-development/microsoft-foundry-integration.md)

यह व्यापक समस्या निवारण मार्गदर्शिका AZD के साथ AI समाधान डिप्लॉय करते समय आने वाली सामान्य समस्याओं को संबोधित करती है और Azure AI सेवाओं के लिए विशिष्ट समाधान और डिबगिंग तकनीकें प्रदान करती है।

> **दायरा:** कमांड में उदाहरण के तौर पर संसाधन नामों का उपयोग किया गया है; उन्हें बदलें और सही सब्सक्रिप्शन चुनें। Bicep ब्लॉक किसी मौजूदा टेम्पलेट में मिलाने के लिए अंश हैं, स्वतंत्र डिप्लॉयमेंट नहीं। Python स्निपेट के लिए बताए गए SDK और एप्लिकेशन कॉन्फ़िगरेशन आवश्यक हैं। इस समीक्षा के लिए कोई लाइव Azure डिप्लॉयमेंट नहीं किया गया।

## विषय सूची

- [Microsoft Foundry Models सेवा की समस्याएं](#microsoft-foundry-models-service-issues)
- [Azure AI Search की समस्याएं](#azure-ai-search-problems)
- [Container Apps डिप्लॉयमेंट की समस्याएं](#container-apps-deployment-issues)
- [प्रमाणीकरण और अनुमति त्रुटियां](#authentication-and-permission-errors)
- [मॉडल डिप्लॉयमेंट विफलताएं](#model-deployment-failures)
- [प्रदर्शन और स्केलिंग की समस्याएं](#performance-and-scaling-issues)
- [लागत और कोटा प्रबंधन](#cost-and-quota-management)
- [डिबगिंग टूल और तकनीकें](#debugging-tools-and-techniques)

## Microsoft Foundry Models सेवा की समस्याएं

### समस्या: क्षेत्र में OpenAI सेवा अनुपलब्ध

**लक्षण:**
```
Error: The requested resource type is not available in the location 'westus'
```

**कारण:**
- चुने गए क्षेत्र में Microsoft Foundry Models उपलब्ध नहीं है
- पसंदीदा क्षेत्रों में कोटा समाप्त हो गया है
- क्षेत्रीय क्षमता सीमाएं

**समाधान:**

1. **क्षेत्र की उपलब्धता जांचें:**
```bash
# Inspect model/deployment-type offerings in a candidate region
az cognitiveservices model list --location eastus2 --output json
# Availability in the catalog does not guarantee quota or physical capacity.
```

2. **AZD कॉन्फ़िगरेशन अपडेट करें:**
```bash
# For a new environment: choose a supported region with available quota
azd env set AZURE_LOCATION eastus2
# Templates with a separate model-location parameter must wire that value
# through infra/main.parameters.json as documented by the template.
```

3. **वैकल्पिक क्षेत्रों का उपयोग करें:**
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

### समस्या: मॉडल डिप्लॉयमेंट कोटा पार हो गया

**लक्षण:**
```
Error: Deployment failed due to insufficient quota
```

**समाधान:**

1. **वर्तमान कोटा जांचें:**
```bash
# Check quota usage
az cognitiveservices usage list \
  --location eastus2 --output table
```

2. **कोटा बढ़ाने का अनुरोध करें:**
प्रभावित सब्सक्रिप्शन, क्षेत्र, मॉडल और डिप्लॉयमेंट प्रकार के लिए Foundry पोर्टल के कोटा प्रबंधन वर्कफ़्लो का उपयोग करें। देखें: [आधिकारिक कोटा मार्गदर्शन](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/quota)। VM कोटा अनुरोध से मॉडल कोटा नहीं बढ़ता।

3. **मॉडल क्षमता अनुकूलित करें:**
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

**लक्षण:**
```
Error: The API version '2023-05-15' is not available for OpenAI
```

**समाधान:**

1. **समर्थित API संस्करण का उपयोग करें:**
```python
# Stable dated Azure OpenAI data-plane API, where supported by your feature
AZURE_OPENAI_API_VERSION = "2024-10-21"
```

2. **API संस्करण की संगतता जांचें:**
देखें: [Azure OpenAI API जीवनचक्र संदर्भ](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle)। ARM संसाधन-प्रदाता API संस्करण **नहीं** सूचीबद्ध करते हैं इन्फ़ेरेंस/डेटा-प्लेन API संस्करणों को। नए v1 क्लाइंट उपयोग करते हैं `/openai/v1/` बिना किसी दिनांकित `api-version`के; दोनों क्लाइंट कॉन्फ़िगरेशन को आपस में न मिलाएं।

## Azure AI Search की समस्याएं

### समस्या: Search सेवा का मूल्य निर्धारण स्तर अपर्याप्त

**लक्षण:**
```
Error: Semantic search requires Basic tier or higher
```

**समाधान:**

1. **समर्थित मूल्य निर्धारण स्तर का उपयोग करें:**

Semantic ranker के लिए Basic या उच्च स्तर आवश्यक है। Free/Basic से किसी दूसरे स्तर पर जाने के लिए नई Search सेवा बनानी और इंडेक्स दोबारा बनाने पड़ सकते हैं; SKU संपादित करने से उसी सेवा में अपग्रेड की गारंटी नहीं मिलती।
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

2. **Semantic Search अक्षम करें (विकास):**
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

### समस्या: इंडेक्स बनाने में विफलता

**लक्षण:**
```
Error: Cannot create index, insufficient permissions
```

**समाधान:**

1. **Search सेवा की कुंजियां सत्यापित करें:**
```bash
# Get search service admin key
az search admin-key show \
  --service-name YOUR_SEARCH_SERVICE \
  --resource-group YOUR_RG
```

2. **इंडेक्स स्कीमा जांचें:**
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

3. **प्रबंधित पहचान का उपयोग करें:**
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

## Container Apps डिप्लॉयमेंट की समस्याएं

### समस्या: कंटेनर बिल्ड विफलता

**लक्षण:**
```
Error: Failed to build container image
```

**समाधान:**

1. **Dockerfile सिंटैक्स जांचें:**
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

2. **निर्भरताएं सत्यापित करें:**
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

3. **हेल्थ चेक जोड़ें:**
```python
# main.py - Add health check endpoint
from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
```

### समस्या: कंटेनर ऐप शुरू होने में विफल

**लक्षण:**
```
Error: Container failed to start within timeout period
```

**समाधान:**

1. **स्टार्टअप टाइमआउट बढ़ाएं:**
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

2. **मॉडल लोडिंग अनुकूलित करें:**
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

## प्रमाणीकरण और अनुमति त्रुटियां

### समस्या: प्रबंधित पहचान की अनुमति अस्वीकृत

**लक्षण:**
```
Error: Authentication failed for Microsoft Foundry Models Service
```

**समाधान:**

1. **भूमिका असाइनमेंट सत्यापित करें:**
```bash
# Check current role assignments
az role assignment list \
  --assignee YOUR_MANAGED_IDENTITY_ID \
  --scope /subscriptions/YOUR_SUBSCRIPTION/resourceGroups/YOUR_RG
```

2. **आवश्यक भूमिकाएं असाइन करें:**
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

3. **प्रमाणीकरण जांचें:**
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

टोकन प्राप्त होना प्रमाणीकरण साबित करता है, मॉडल को कॉल करने की अनुमति नहीं। इच्छित ऑपरेशन को अलग से जांचें। स्थानीय रूप से, `DefaultAzureCredential` डेवलपर क्रेडेंशियल का उपयोग कर सकता है; Azure में सत्यापित करें कि इच्छित प्रबंधित पहचान चुनी गई है।

### समस्या: Key Vault पहुंच अस्वीकृत

**लक्षण:**
```
Error: The user, group or application does not have secrets get permission
```

**समाधान:**

1. **Key Vault अनुमतियां प्रदान करें:**

निम्न एक्सेस-पॉलिसी अंश का उपयोग केवल उस वॉल्ट के लिए करें जिसमें `enableRbacAuthorization: false`हो। RBAC-सक्षम वॉल्ट के लिए विकल्प 2 का उपयोग करें; RBAC मोड में एक्सेस पॉलिसी जोड़ने से डेटा-प्लेन पहुंच नहीं मिलती।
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

2. **एक्सेस पॉलिसी के बजाय RBAC का उपयोग करें:**

वॉल्ट में `enableRbacAuthorization: true`होना चाहिए; अनुमति मॉडल बदलने के लिए मौजूदा पहुंच का नियोजित माइग्रेशन आवश्यक है।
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

## मॉडल डिप्लॉयमेंट विफलताएं

### समस्या: मॉडल संस्करण उपलब्ध नहीं है

**लक्षण:**
```
Error: Model version 'gpt-4-32k' is not available
```

**समाधान:**

1. **उपलब्ध मॉडल जांचें:**
```bash
# List available models
az cognitiveservices account list-models \
  --name YOUR_OPENAI_RESOURCE \
  --resource-group YOUR_RG \
  --query "[].{name:name, version:version}" \
  --output table
```

2. **स्पष्ट रूप से उपलब्ध मॉडल चुनें:**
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

3. **डिप्लॉयमेंट से पहले मॉडल सत्यापित करें:**
```bash
# Management-plane catalog for the actual account
az cognitiveservices account list-models \
  --name YOUR_OPENAI_RESOURCE --resource-group YOUR_RG --output json
# Inspect model/version and supported SKUs; check regional quota separately.
```

## प्रदर्शन और स्केलिंग की समस्याएं

### समस्या: प्रतिक्रियाओं में अधिक विलंब

**लक्षण:**
- प्रतिक्रिया समय > 30 सेकंड
- टाइमआउट त्रुटियां
- खराब उपयोगकर्ता अनुभव

**समाधान:**

1. **अनुरोध टाइमआउट लागू करें:**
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

2. **प्रतिक्रिया कैशिंग जोड़ें:**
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

3. **ऑटो-स्केलिंग कॉन्फ़िगर करें:**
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

### समस्या: मेमोरी समाप्त होने की त्रुटियां

**लक्षण:**
```
Error: Container killed due to memory limit exceeded
```

**समाधान:**

1. **मेमोरी आवंटन बढ़ाएं:**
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

2. **मेमोरी उपयोग अनुकूलित करें:**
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

## लागत और कोटा प्रबंधन

### समस्या: अप्रत्याशित रूप से अधिक लागत

**लक्षण:**
- Azure बिल अपेक्षा से अधिक है
- टोकन उपयोग अनुमान से अधिक है
- बजट अलर्ट ट्रिगर हुए हैं

**समाधान:**

1. **लागत नियंत्रण लागू करें:**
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

यह इन-मेमोरी काउंटर केवल उदाहरण है, मासिक खर्च नियंत्रण नहीं: यह रीस्टार्ट पर रीसेट होता है, रेप्लिका के बीच साझा नहीं होता और केवल कॉल के बाद उपयोग जांचता है। वास्तविक सीमा के लिए टिकाऊ लेखांकन, अनुरोधों से पहले समवर्ती-सुरक्षित आरक्षण और मासिक रीसेट नीति आवश्यक है। कंटेनर मेमोरी मेट्रिक्स में cgroup सीमाओं को भी ध्यान में रखना चाहिए; `psutil.virtual_memory()` कंटेनर सीमा का विश्वसनीय माप नहीं है और गार्बेज कलेक्शन मेमोरी सीमा लागू नहीं करता।

2. **लागत अलर्ट सेट करें:**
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

अपने टेम्पलेट में घोषित करें `budgetStartDate` और `budgetEndDate` । बजट सूचित करते हैं; वे संसाधनों को रोकते नहीं या खर्च की सख्त सीमा नहीं लगाते।

3. **मॉडल चयन अनुकूलित करें:**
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

## डिबगिंग टूल और तकनीकें

### AZD डिबगिंग कमांड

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

### निदान के लिए AZD AI एक्सटेंशन कमांड

यदि आपने एजेंट डिप्लॉय किए हैं `azd ai agent init`का उपयोग करके, तो ये अतिरिक्त टूल उपलब्ध हैं:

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

> **सुझाव:** उपयोग करें `azd infra generate` ताकि IaC डिस्क पर लिखा जाए और आप जांच सकें कि वास्तव में कौन से संसाधन प्रोविज़न किए गए थे। संसाधन कॉन्फ़िगरेशन की समस्याएं डिबग करते समय यह बहुत उपयोगी है। पूरी जानकारी के लिए देखें: [AZD AI CLI संदर्भ](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) ।

**GA वर्कफ़्लो निदान (2026-11-09):** सत्यापित करें कि `azd version` कम से कम 1.37.0 है और जांचें `azd ext list --installed`। पहले मुख्य CLI अपडेट करें `azd update` या उसके इंस्टॉलर से, फिर बंडल अपडेट करें `azd ext upgrade microsoft.foundry`से। स्थानीय विफलताओं के लिए मौजूदा uv, बुनियादी सैंपल के लिए Python 3.13+, `PYTHONNOUSERSITE: "1"` उसके सेवा कॉन्फ़िगरेशन में, और उपयोग किए जाने वाले Azure क्रेडेंशियल जांचें `DefaultAzureCredential`द्वारा। चालू रखें `azd ai agent run` को, जब आप कॉल करें `--local` को प्रोजेक्ट डायरेक्टरी में दूसरे टर्मिनल से।

प्रोविज़निंग की सफलता यह साबित नहीं करती कि डेवलपर के पास डेटा-प्लेन पहुंच है। RBAC चेतावनियों और [होस्टेड एजेंट अनुमति मैट्रिक्स](https://learn.microsoft.com/azure/foundry/agents/concepts/hosted-agent-permissions)की समीक्षा करें। टाइमआउट से डिप्लॉयमेंट की विफलता सिद्ध नहीं होती: दोबारा प्रयास करने से पहले प्रयुक्त संस्करण और लॉग जांचें। पहले के agents beta.23 ने इन चेतावनियों और A2A आउटपुट को बेहतर बनाया था; उन ऐतिहासिक सुधारों का वर्णन [रिलीज़ नोट्स](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes)में है; उस बीटा को इंस्टॉल करना आवश्यक नहीं है।

यदि `azd ai eval` उपलब्ध नहीं है, तो इंस्टॉल करें `azure.ai.evaluations` को अलग से; GA बंडल में यह शामिल नहीं है। यदि किसी पुराने ट्यूटोरियल का एजेंट-मूल्यांकन कमांड केवल माइग्रेशन मार्गदर्शन प्रिंट करता है, तो अलग `azd ai eval` वर्कफ़्लो का उपयोग करें। Optimization का `--config` अब पुराने मूल्यांकन फ़ाइलों को स्वीकार नहीं करता। देखें [मूल्यांकन माइग्रेशन](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) और [अनुकूलन माइग्रेशन](../chapter-08-production/production-ai-practices.md#optimization-configuration-migration).

### एप्लिकेशन डिबगिंग

1. **स्ट्रक्चर्ड लॉगिंग:**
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

2. **हेल्थ चेक एंडपॉइंट:**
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

3. **प्रदर्शन निगरानी:**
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

## सामान्य त्रुटि कोड और समाधान

| त्रुटि कोड | विवरण | समाधान |
|------------|-------------|----------|
| 401 | अप्रमाणित | API कुंजियां और प्रबंधित पहचान कॉन्फ़िगरेशन जांचें |
| 403 | पहुंच निषिद्ध | RBAC भूमिका असाइनमेंट सत्यापित करें |
| 429 | दर सीमा लागू | एक्सपोनेंशियल बैकऑफ़ के साथ पुनः प्रयास लॉजिक लागू करें |
| 500 | आंतरिक सर्वर त्रुटि | मॉडल डिप्लॉयमेंट की स्थिति और लॉग जांचें |
| 503 | सेवा अनुपलब्ध | सेवा की स्थिति और क्षेत्रीय उपलब्धता सत्यापित करें |

## अगले चरण

1. **समीक्षा करें [AI मॉडल डिप्लॉयमेंट मार्गदर्शिका](../chapter-02-ai-development/ai-model-deployment.md)** की, डिप्लॉयमेंट की सर्वोत्तम प्रथाओं के लिए
2. **पूरा करें [प्रोडक्शन AI प्रथाएं](../chapter-08-production/production-ai-practices.md)** को, एंटरप्राइज़-तैयार समाधानों के लिए
3. **जुड़ें [Microsoft Foundry Discord](https://aka.ms/foundry/discord)** से, समुदाय के सहयोग के लिए
4. **समस्याएं दर्ज करें** यहां: [AZD GitHub रिपॉज़िटरी](https://github.com/Azure/azure-dev) में, AZD-विशिष्ट समस्याओं के लिए

## संसाधन

- [Azure OpenAI कोटा और थ्रॉटलिंग समस्या निवारण](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/quota)
- [Container Apps समस्या निवारण](https://learn.microsoft.com/azure/container-apps/troubleshooting)
- [Azure AI Search समस्या निवारण](https://learn.microsoft.com/azure/search/search-monitor-logs)
- [**Azure Diagnostics Agent Skill**](https://skills.sh/microsoft/github-copilot-for-azure/azure-diagnostics) - अपने एडिटर में Azure समस्या निवारण स्किल इंस्टॉल करें: `npx skills add microsoft/github-copilot-for-azure`

---

**अध्याय नेविगेशन:**
- **📚 पाठ्यक्रम का मुख्य पृष्ठ**: [शुरुआती लोगों के लिए AZD](../../README.md)
- **📖 वर्तमान अध्याय**: अध्याय 7 - समस्या निवारण और डिबगिंग
- **⬅️ पिछला**: [डिबगिंग मार्गदर्शिका](debugging.md)
- **➡️ अगला अध्याय**: [अध्याय 8: प्रोडक्शन और एंटरप्राइज़ पैटर्न](../chapter-08-production/production-ai-practices.md)
- **🤖 संबंधित**: [अध्याय 2: AI-प्रथम विकास](../chapter-02-ai-development/microsoft-foundry-integration.md)
- **📖 संदर्भ**: [Azure Developer CLI समस्या निवारण](https://learn.microsoft.com/azure/developer/azure-developer-cli/troubleshoot)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->