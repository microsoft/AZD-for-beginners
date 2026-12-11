# AI-विशिष्ट समस्यानिवारण मार्गदर्शक

**प्रकरण नेव्हिगेशन:**
- **📚 अभ्यासक्रमाचे मुख्यपृष्ठ**: [नवशिक्यांसाठी AZD](../../README.md)
- **📖 सध्याचे प्रकरण**: प्रकरण ७ - समस्यानिवारण आणि डीबगिंग
- **⬅️ मागील**: [डीबगिंग मार्गदर्शक](debugging.md)
- **➡️ पुढील प्रकरण**: [प्रकरण ८: उत्पादन आणि एंटरप्राइझ पद्धती](../chapter-08-production/production-ai-practices.md)
- **🤖 संबंधित**: [प्रकरण २: AI-केंद्रित विकास](../chapter-02-ai-development/microsoft-foundry-integration.md)

या सर्वसमावेशक समस्यानिवारण मार्गदर्शकात AZD वापरून AI सोल्यूशन्स तैनात करताना उद्भवणाऱ्या सामान्य समस्यांसाठी उपाय आणि Azure AI सेवांसाठी खास डीबगिंग तंत्रे दिली आहेत.

> **व्याप्ती:** कमांडमध्ये उदाहरणार्थ संसाधनांची नावे वापरली आहेत; ती बदला आणि योग्य सबस्क्रिप्शन निवडा. Bicep ब्लॉक्स हे विद्यमान टेम्पलेटमध्ये विलीन करण्यासाठीचे तुकडे आहेत, स्वतंत्र तैनाती नाहीत. Python स्निपेट्ससाठी नमूद केलेले SDK आणि ॲप्लिकेशन कॉन्फिगरेशन आवश्यक आहे. या पुनरावलोकनासाठी Azure वर प्रत्यक्ष तैनाती केलेली नाही.

## अनुक्रमणिका

- [Microsoft Foundry Models सेवा समस्या](#microsoft-foundry-models-service-issues)
- [Azure AI Search समस्या](#azure-ai-search-problems)
- [Container Apps तैनाती समस्या](#container-apps-deployment-issues)
- [प्रमाणीकरण आणि परवानगी त्रुटी](#authentication-and-permission-errors)
- [मॉडेल तैनातीतील अपयश](#model-deployment-failures)
- [कार्यक्षमता आणि स्केलिंग समस्या](#performance-and-scaling-issues)
- [खर्च आणि कोटा व्यवस्थापन](#cost-and-quota-management)
- [डीबगिंग साधने आणि तंत्रे](#debugging-tools-and-techniques)

## Microsoft Foundry Models सेवा समस्या

### समस्या: प्रदेशात OpenAI सेवा उपलब्ध नाही

**लक्षणे:**
```
Error: The requested resource type is not available in the location 'westus'
```

**कारणे:**
- निवडलेल्या प्रदेशात Microsoft Foundry Models उपलब्ध नाहीत
- पसंतीच्या प्रदेशांमधील कोटा संपला आहे
- प्रादेशिक क्षमता मर्यादा

**उपाय:**

1. **प्रदेशाची उपलब्धता तपासा:**
```bash
# Inspect model/deployment-type offerings in a candidate region
az cognitiveservices model list --location eastus2 --output json
# Availability in the catalog does not guarantee quota or physical capacity.
```

2. **AZD कॉन्फिगरेशन अद्ययावत करा:**
```bash
# For a new environment: choose a supported region with available quota
azd env set AZURE_LOCATION eastus2
# Templates with a separate model-location parameter must wire that value
# through infra/main.parameters.json as documented by the template.
```

3. **पर्यायी प्रदेश वापरा:**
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

### समस्या: मॉडेल तैनातीचा कोटा ओलांडला

**लक्षणे:**
```
Error: Deployment failed due to insufficient quota
```

**उपाय:**

1. **सध्याचा कोटा तपासा:**
```bash
# Check quota usage
az cognitiveservices usage list \
  --location eastus2 --output table
```

2. **कोटा वाढवण्याची विनंती करा:**
प्रभावित सबस्क्रिप्शन, प्रदेश, मॉडेल आणि तैनाती प्रकारासाठी Foundry पोर्टलमधील कोटा व्यवस्थापन कार्यप्रवाह वापरा. यासाठी पहा [अधिकृत कोटा मार्गदर्शन](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/quota). VM कोट्यासाठी केलेल्या विनंतीमुळे मॉडेलचा कोटा वाढत नाही.

3. **मॉडेल क्षमता ऑप्टिमाइझ करा:**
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

### समस्या: अवैध API आवृत्ती

**लक्षणे:**
```
Error: The API version '2023-05-15' is not available for OpenAI
```

**उपाय:**

1. **समर्थित API आवृत्ती वापरा:**
```python
# Stable dated Azure OpenAI data-plane API, where supported by your feature
AZURE_OPENAI_API_VERSION = "2024-10-21"
```

2. **API आवृत्तीची सुसंगतता तपासा:**
पहा [Azure OpenAI API जीवनचक्र संदर्भ](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle). ARM संसाधन-प्रदाता API आवृत्त्यांमध्ये इनफरन्स **यादीत नाहीत** डेटा-प्लेन API आवृत्त्या. नवीन v1 क्लायंट वापरतात/दिनांक नसलेल्या आवृत्तीसह `/openai/v1/` दिनांकित आवृत्ती `api-version`; क्लायंटची ही दोन कॉन्फिगरेशन्स एकत्र वापरू नका.

## Azure AI Search समस्या

### समस्या: Search सेवेचा किंमत स्तर अपुरा आहे

**लक्षणे:**
```
Error: Semantic search requires Basic tier or higher
```

**उपाय:**

1. **समर्थित किंमत स्तर वापरा:**

सेमँटिक रँकरसाठी Basic किंवा त्यावरील स्तर आवश्यक आहे. Free वरून/Basic किंवा अन्य स्तरावर जाण्यासाठी नवीन Search सेवा तयार करून इंडेक्स पुन्हा तयार करावे लागू शकतात; SKU संपादित केल्याने त्याच ठिकाणी अपग्रेड होईल याची खात्री नसते.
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

2. **सेमँटिक सर्च अक्षम करा (विकास):**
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

### समस्या: इंडेक्स तयार करण्यात अपयश

**लक्षणे:**
```
Error: Cannot create index, insufficient permissions
```

**उपाय:**

1. **Search सेवा की तपासा:**
```bash
# Get search service admin key
az search admin-key show \
  --service-name YOUR_SEARCH_SERVICE \
  --resource-group YOUR_RG
```

2. **इंडेक्स स्कीमा तपासा:**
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

3. **व्यवस्थापित ओळख वापरा:**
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

## Container Apps तैनाती समस्या

### समस्या: कंटेनर बिल्ड अयशस्वी

**लक्षणे:**
```
Error: Failed to build container image
```

**उपाय:**

1. **Dockerfile वाक्यरचना तपासा:**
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

2. **अवलंबित्वे प्रमाणित करा:**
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

3. **हेल्थ चेक जोडा:**
```python
# main.py - Add health check endpoint
from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
```

### समस्या: Container App सुरू होण्यात अपयश

**लक्षणे:**
```
Error: Container failed to start within timeout period
```

**उपाय:**

1. **स्टार्टअपची कालमर्यादा वाढवा:**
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

2. **मॉडेल लोडिंग ऑप्टिमाइझ करा:**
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

## प्रमाणीकरण आणि परवानगी त्रुटी

### समस्या: व्यवस्थापित ओळखीला परवानगी नाकारली

**लक्षणे:**
```
Error: Authentication failed for Microsoft Foundry Models Service
```

**उपाय:**

1. **भूमिका असाइनमेंट तपासा:**
```bash
# Check current role assignments
az role assignment list \
  --assignee YOUR_MANAGED_IDENTITY_ID \
  --scope /subscriptions/YOUR_SUBSCRIPTION/resourceGroups/YOUR_RG
```

2. **आवश्यक भूमिका असाइन करा:**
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

3. **प्रमाणीकरणाची चाचणी करा:**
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

टोकन मिळणे हे प्रमाणीकरण सिद्ध करते; मॉडेल वापरण्याची परवानगी नव्हे. अपेक्षित ऑपरेशनची स्वतंत्रपणे चाचणी करा. स्थानिक पातळीवर, `DefaultAzureCredential` डेव्हलपरची क्रेडेन्शियल्स वापरली जाऊ शकतात; Azure मध्ये अपेक्षित व्यवस्थापित ओळख निवडली आहे याची खात्री करा.

### समस्या: Key Vault मध्ये प्रवेश नाकारला

**लक्षणे:**
```
Error: The user, group or application does not have secrets get permission
```

**उपाय:**

1. **Key Vault परवानग्या द्या:**

खालील access-policy तुकडा फक्त अशा vault साठी वापरा ज्यात `enableRbacAuthorization: false`आहे. RBAC-सक्षम vault साठी पर्याय २ वापरा; access policy जोडल्याने RBAC मोडमध्ये डेटा-प्लेनचा प्रवेश मिळत नाही.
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

2. **Access Policies ऐवजी RBAC वापरा:**

Vault मध्ये `enableRbacAuthorization: true`असणे आवश्यक आहे; परवानगीचे मॉडेल बदलण्यासाठी विद्यमान प्रवेशाचे नियोजित स्थलांतर आवश्यक आहे.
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

## मॉडेल तैनातीतील अपयश

### समस्या: मॉडेल आवृत्ती उपलब्ध नाही

**लक्षणे:**
```
Error: Model version 'gpt-4-32k' is not available
```

**उपाय:**

1. **उपलब्ध मॉडेल तपासा:**
```bash
# List available models
az cognitiveservices account list-models \
  --name YOUR_OPENAI_RESOURCE \
  --resource-group YOUR_RG \
  --query "[].{name:name, version:version}" \
  --output table
```

2. **उपलब्ध मॉडेल स्पष्टपणे निवडा:**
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

3. **तैनातीपूर्वी मॉडेल प्रमाणित करा:**
```bash
# Management-plane catalog for the actual account
az cognitiveservices account list-models \
  --name YOUR_OPENAI_RESOURCE --resource-group YOUR_RG --output json
# Inspect model/version and supported SKUs; check regional quota separately.
```

## कार्यक्षमता आणि स्केलिंग समस्या

### समस्या: प्रतिसादाला जास्त विलंब

**लक्षणे:**
- प्रतिसादाचा कालावधी > ३० सेकंद
- कालमर्यादा ओलांडल्याच्या त्रुटी
- वापरकर्त्याचा खराब अनुभव

**उपाय:**

1. **विनंतीसाठी कालमर्यादा लागू करा:**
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

2. **प्रतिसाद कॅशिंग जोडा:**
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

3. **ऑटो-स्केलिंग कॉन्फिगर करा:**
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

### समस्या: मेमरी संपल्याच्या त्रुटी

**लक्षणे:**
```
Error: Container killed due to memory limit exceeded
```

**उपाय:**

1. **मेमरी वाटप वाढवा:**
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

2. **मेमरीचा वापर ऑप्टिमाइझ करा:**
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

## खर्च आणि कोटा व्यवस्थापन

### समस्या: अनपेक्षितपणे जास्त खर्च

**लक्षणे:**
- Azure चे बिल अपेक्षेपेक्षा जास्त
- टोकनचा वापर अंदाजापेक्षा जास्त
- बजेटचे अलर्ट सक्रिय झाले

**उपाय:**

1. **खर्च नियंत्रणे लागू करा:**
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

मेमरीतील हा काउंटर केवळ उदाहरणासाठी आहे; तो मासिक खर्च नियंत्रित करत नाही: रीस्टार्ट झाल्यावर तो शून्यावर येतो, अनेक प्रतिकृतींमध्ये सामायिक नसतो आणि कॉलनंतरच वापर तपासतो. वास्तविक मर्यादेसाठी टिकाऊ लेखांकन, विनंत्यांपूर्वी समांतरतेची सुरक्षितता राखून केलेली आरक्षणे आणि मासिक रीसेट धोरण आवश्यक आहे. कंटेनर मेमरी मेट्रिक्समध्ये cgroup मर्यादांचाही विचार केला पाहिजे; `psutil.virtual_memory()` कंटेनर मर्यादेचे विश्वसनीय मोजमाप नाही, आणि garbage collection मेमरीची कमाल मर्यादा लागू करत नाही.

2. **खर्चाचे अलर्ट सेट करा:**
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

तुमच्या टेम्पलेटमध्ये `budgetStartDate` आणि `budgetEndDate` घोषित करा. बजेटमुळे सूचना मिळतात; संसाधने थांबत नाहीत किंवा खर्चाची कठोर मर्यादा लागू होत नाही.

3. **मॉडेल निवड ऑप्टिमाइझ करा:**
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

## डीबगिंग साधने आणि तंत्रे

### AZD डीबगिंग कमांड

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

### निदानासाठी AZD AI विस्ताराच्या कमांड

तुम्ही एजंट तैनात केले असल्यास `azd ai agent init`, ही अतिरिक्त साधने उपलब्ध आहेत:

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

> **सूचना:** वापरा `azd infra generate` IaC डिस्कवर लिहिण्यासाठी, म्हणजे नेमकी कोणती संसाधने तरतूद केली आहेत हे तपासता येईल. संसाधन कॉन्फिगरेशनमधील समस्या डीबग करताना हे अत्यंत उपयुक्त ठरते. संपूर्ण तपशीलांसाठी पहा [AZD AI CLI संदर्भ](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) .

**GA कार्यप्रवाह निदान (2026-11-09):** तपासा की `azd version` ची आवृत्ती किमान 1.37.0 आहे आणि `azd ext list --installed`तपासा. प्रथम मुख्य CLI अद्ययावत करा— `azd update` किंवा त्याच्या इंस्टॉलरचा वापर करून—आणि नंतर बंडल अद्ययावत करा `azd ext upgrade microsoft.foundry`. स्थानिक अपयशांसाठी, सध्याचे uv, मूलभूत नमुन्यासाठी Python 3.13+, त्याच्या सेवा कॉन्फिगरेशनमधील `PYTHONNOUSERSITE: "1"` , आणि वापरलेली Azure क्रेडेन्शियल्स तपासा `DefaultAzureCredential`. `azd ai agent run` चालू ठेवा आणि `--local` प्रोजेक्टच्या डिरेक्टरीतील दुसऱ्या टर्मिनलमधून चालवा.

तरतूद यशस्वी झाली याचा अर्थ डेव्हलपरला डेटा-प्लेनचा प्रवेश आहे असा होत नाही. RBAC चेतावण्या आणि [होस्ट केलेल्या एजंटसाठी परवानग्यांचा तक्ता](https://learn.microsoft.com/azure/foundry/agents/concepts/hosted-agent-permissions)पहा. कालमर्यादा संपली म्हणजे तैनाती अयशस्वी झाली असे सिद्ध होत नाही: पुन्हा प्रयत्न करण्यापूर्वी प्रयत्न केलेली आवृत्ती आणि लॉग तपासा. पूर्वीच्या agents beta.23 मध्ये या चेतावण्या आणि A2A आउटपुट सुधारले होते; त्या ऐतिहासिक दुरुस्त्यांचे वर्णन [रिलीज नोट्समध्ये](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes)आहे; तो बीटा इन्स्टॉल करणे आवश्यक नाही.

जर `azd ai eval` उपलब्ध नसेल, तर `azure.ai.evaluations` स्वतंत्रपणे इन्स्टॉल करा; GA बंडलमध्ये ते समाविष्ट नाही. जुन्या ट्युटोरियलमधील एजंट-मूल्यांकन कमांड फक्त स्थलांतर मार्गदर्शन दाखवत असल्यास, स्वतंत्र `azd ai eval` कार्यप्रवाह वापरा. Optimization चे `--config` आता लेगसी मूल्यांकन फाइल्स स्वीकारत नाही. पहा [मूल्यांकन स्थलांतर](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) आणि [ऑप्टिमायझेशन स्थलांतर](../chapter-08-production/production-ai-practices.md#optimization-configuration-migration).

### ॲप्लिकेशन डीबगिंग

1. **संरचित लॉगिंग:**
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

2. **हेल्थ चेक एंडपॉइंट्स:**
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

3. **कार्यक्षमता निरीक्षण:**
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

## सामान्य त्रुटी कोड आणि उपाय

| त्रुटी कोड | वर्णन | उपाय |
|------------|-------------|----------|
| 401 | अनधिकृत | API की आणि व्यवस्थापित ओळखीचे कॉन्फिगरेशन तपासा |
| 403 | प्रतिबंधित | RBAC भूमिका असाइनमेंट तपासा |
| 429 | विनंती दर मर्यादित | एक्स्पोनेंशियल बॅकऑफसह पुनःप्रयत्न लॉजिक लागू करा |
| 500 | अंतर्गत सर्व्हर त्रुटी | मॉडेल तैनातीची स्थिती आणि लॉग तपासा |
| 503 | सेवा अनुपलब्ध | सेवेची स्थिती आणि प्रादेशिक उपलब्धता तपासा |

## पुढील पायऱ्या

1. **पहा [AI मॉडेल तैनाती मार्गदर्शक](../chapter-02-ai-development/ai-model-deployment.md)** तैनातीच्या सर्वोत्तम पद्धतींसाठी
2. **पूर्ण करा [उत्पादनासाठी AI पद्धती](../chapter-08-production/production-ai-practices.md)** एंटरप्राइझसाठी सज्ज सोल्यूशन्ससाठी
3. **सामील व्हा [Microsoft Foundry Discord](https://aka.ms/foundry/discord)** समुदायाच्या मदतीसाठी
4. **समस्या नोंदवा** येथे [AZD GitHub repository](https://github.com/Azure/azure-dev) AZD-विशिष्ट समस्यांसाठी

## संसाधने

- [Azure OpenAI कोटा आणि थ्रॉटलिंगचे समस्यानिवारण](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/quota)
- [Container Apps चे समस्यानिवारण](https://learn.microsoft.com/azure/container-apps/troubleshooting)
- [Azure AI Search चे समस्यानिवारण](https://learn.microsoft.com/azure/search/search-monitor-logs)
- [**Azure Diagnostics Agent Skill**](https://skills.sh/microsoft/github-copilot-for-azure/azure-diagnostics) - तुमच्या एडिटरमध्ये Azure समस्यानिवारण कौशल्ये इन्स्टॉल करा: `npx skills add microsoft/github-copilot-for-azure`

---

**प्रकरण नेव्हिगेशन:**
- **📚 अभ्यासक्रमाचे मुख्यपृष्ठ**: [नवशिक्यांसाठी AZD](../../README.md)
- **📖 सध्याचे प्रकरण**: प्रकरण ७ - समस्यानिवारण आणि डीबगिंग
- **⬅️ मागील**: [डीबगिंग मार्गदर्शक](debugging.md)
- **➡️ पुढील प्रकरण**: [प्रकरण ८: उत्पादन आणि एंटरप्राइझ पद्धती](../chapter-08-production/production-ai-practices.md)
- **🤖 संबंधित**: [प्रकरण २: AI-केंद्रित विकास](../chapter-02-ai-development/microsoft-foundry-integration.md)
- **📖 संदर्भ**: [Azure Developer CLI समस्यानिवारण](https://learn.microsoft.com/azure/developer/azure-developer-cli/troubleshoot)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->