# AI کے لیے مخصوص مسائل حل کرنے کی رہنما

**باب کی نیویگیشن:**
- **📚 کورس کا ہوم**: [ابتدائی افراد کے لیے AZD](../../README.md)
- **📖 موجودہ باب**: باب 7 - مسائل کا حل اور ڈیبگنگ
- **⬅️ پچھلا**: [ڈیبگنگ کی رہنما](debugging.md)
- **➡️ اگلا باب**: [باب 8: پروڈکشن اور انٹرپرائز پیٹرنز](../chapter-08-production/production-ai-practices.md)
- **🤖 متعلقہ**: [باب 2: AI-اوّل ترقی](../chapter-02-ai-development/microsoft-foundry-integration.md)

یہ جامع رہنما AZD کے ذریعے AI حل تعینات کرتے وقت پیش آنے والے عام مسائل کا احاطہ کرتی ہے، اور Azure AI سروسز سے متعلق حل اور ڈیبگنگ کی تکنیکیں فراہم کرتی ہے۔

> **دائرۂ کار:** کمانڈز میں مثال کے طور پر وسائل کے نام استعمال کیے گئے ہیں؛ انہیں اپنے ناموں سے بدلیں اور درست سبسکرپشن منتخب کریں۔ Bicep بلاکس کسی موجودہ ٹیمپلیٹ میں شامل کرنے کے ٹکڑے ہیں، خودمختار تعیناتیاں نہیں۔ Python کے ٹکڑوں کے لیے بیان کردہ SDKs اور ایپلیکیشن کی تشکیل درکار ہے۔ اس جائزے کے لیے Azure پر کوئی لائیو تعیناتی نہیں کی گئی۔

## فہرستِ مضامین

- [Microsoft Foundry Models سروس کے مسائل](#microsoft-foundry-models-service-issues)
- [Azure AI Search کے مسائل](#azure-ai-search-problems)
- [Container Apps کی تعیناتی کے مسائل](#container-apps-deployment-issues)
- [توثیق اور اجازت کی خرابیاں](#authentication-and-permission-errors)
- [ماڈل کی تعیناتی میں ناکامیاں](#model-deployment-failures)
- [کارکردگی اور اسکیلنگ کے مسائل](#performance-and-scaling-issues)
- [لاگت اور کوٹہ کا انتظام](#cost-and-quota-management)
- [ڈیبگنگ کے ٹولز اور تکنیکیں](#debugging-tools-and-techniques)

## Microsoft Foundry Models سروس کے مسائل

### مسئلہ: خطے میں OpenAI سروس دستیاب نہیں

**علامات:**
```
Error: The requested resource type is not available in the location 'westus'
```

**وجوہات:**
- منتخب کردہ خطے میں Microsoft Foundry Models دستیاب نہیں
- ترجیحی خطوں میں کوٹہ ختم ہو گیا
- خطے میں گنجائش کی پابندیاں

**حل:**

1. **خطے کی دستیابی چیک کریں:**
```bash
# Inspect model/deployment-type offerings in a candidate region
az cognitiveservices model list --location eastus2 --output json
# Availability in the catalog does not guarantee quota or physical capacity.
```

2. **AZD کی تشکیل اپ ڈیٹ کریں:**
```bash
# For a new environment: choose a supported region with available quota
azd env set AZURE_LOCATION eastus2
# Templates with a separate model-location parameter must wire that value
# through infra/main.parameters.json as documented by the template.
```

3. **متبادل خطے استعمال کریں:**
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

### مسئلہ: ماڈل کی تعیناتی کا کوٹہ ختم ہو گیا

**علامات:**
```
Error: Deployment failed due to insufficient quota
```

**حل:**

1. **موجودہ کوٹہ چیک کریں:**
```bash
# Check quota usage
az cognitiveservices usage list \
  --location eastus2 --output table
```

2. **کوٹہ بڑھانے کی درخواست کریں:**
متاثرہ سبسکرپشن، خطے، ماڈل اور تعیناتی کی قسم کے لیے Foundry پورٹل کا کوٹہ مینجمنٹ ورک فلو استعمال کریں۔ ملاحظہ کریں [کوٹہ سے متعلق سرکاری رہنمائی](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/quota). VM کوٹہ کی درخواست سے ماڈل کوٹہ نہیں بڑھتا۔

3. **ماڈل کی گنجائش بہتر بنائیں:**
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

### مسئلہ: API ورژن نامعتبر ہے

**علامات:**
```
Error: The API version '2023-05-15' is not available for OpenAI
```

**حل:**

1. **معاون API ورژن استعمال کریں:**
```python
# Stable dated Azure OpenAI data-plane API, where supported by your feature
AZURE_OPENAI_API_VERSION = "2024-10-21"
```

2. **API ورژن کی مطابقت چیک کریں:**
ملاحظہ کریں [Azure OpenAI API لائف سائیکل کا حوالہ](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle). ARM ریسورس پرووائیڈر کے API ورژنز میں انفرنس **شامل نہیں** ڈیٹا پلین کے/API ورژنز۔ نئے v1 کلائنٹس استعمال کرتے ہیں `/openai/v1/` بغیر تاریخ والے `api-version`؛ دونوں کلائنٹ کنفیگریشنز کو آپس میں نہ ملائیں۔

## Azure AI Search کے مسائل

### مسئلہ: Search سروس کا پرائسنگ ٹئیر ناکافی ہے

**علامات:**
```
Error: Semantic search requires Basic tier or higher
```

**حل:**

1. **معاون پرائسنگ ٹئیر استعمال کریں:**

سیمینٹک رینکر کے لیے Basic یا اس سے اعلیٰ ٹئیر درکار ہے۔ Free سے/Basic یا کسی دوسرے ٹئیر پر منتقل ہونے کے لیے نئی Search سروس بنانا اور انڈیکس دوبارہ تیار کرنا پڑ سکتا ہے؛ SKU میں ترمیم کرنے سے یہ یقینی نہیں ہوتا کہ ٹئیر وہیں اپ گریڈ ہو جائے گا۔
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

2. **سیمینٹک سرچ بند کریں (ترقیاتی ماحول):**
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

### مسئلہ: انڈیکس بنانے میں ناکامیاں

**علامات:**
```
Error: Cannot create index, insufficient permissions
```

**حل:**

1. **Search سروس کی کیز کی تصدیق کریں:**
```bash
# Get search service admin key
az search admin-key show \
  --service-name YOUR_SEARCH_SERVICE \
  --resource-group YOUR_RG
```

2. **انڈیکس کا اسکیما چیک کریں:**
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

3. **Managed Identity استعمال کریں:**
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

## Container Apps کی تعیناتی کے مسائل

### مسئلہ: کنٹینر بنانے میں ناکامیاں

**علامات:**
```
Error: Failed to build container image
```

**حل:**

1. **Dockerfile کا نحو چیک کریں:**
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

2. **انحصارات کی توثیق کریں:**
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

3. **ہیلتھ چیک شامل کریں:**
```python
# main.py - Add health check endpoint
from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
```

### مسئلہ: Container App شروع ہونے میں ناکامیاں

**علامات:**
```
Error: Container failed to start within timeout period
```

**حل:**

1. **اسٹارٹ اپ کا ٹائم آؤٹ بڑھائیں:**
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

2. **ماڈل لوڈنگ بہتر بنائیں:**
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

## توثیق اور اجازت کی خرابیاں

### مسئلہ: Managed Identity کو اجازت نہیں ملی

**علامات:**
```
Error: Authentication failed for Microsoft Foundry Models Service
```

**حل:**

1. **رول اسائنمنٹس کی تصدیق کریں:**
```bash
# Check current role assignments
az role assignment list \
  --assignee YOUR_MANAGED_IDENTITY_ID \
  --scope /subscriptions/YOUR_SUBSCRIPTION/resourceGroups/YOUR_RG
```

2. **مطلوبہ رولز تفویض کریں:**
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

3. **توثیق آزمائیں:**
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

ٹوکن حاصل ہونا تو توثیق ثابت کرتا ہے، لیکن ماڈل چلانے کی اجازت نہیں۔ مطلوبہ آپریشن کو الگ سے آزمائیں۔ مقامی طور پر، `DefaultAzureCredential` ڈویلپر کی اسناد استعمال کر سکتا ہے؛ Azure میں تصدیق کریں کہ مطلوبہ managed identity منتخب ہے۔

### مسئلہ: Key Vault تک رسائی مسترد

**علامات:**
```
Error: The user, group or application does not have secrets get permission
```

**حل:**

1. **Key Vault کی اجازتیں دیں:**

درج ذیل access-policy ٹکڑا صرف ایسے vault کے لیے استعمال کریں جس پر `enableRbacAuthorization: false`ہو۔ RBAC فعال vault کے لیے اختیار 2 استعمال کریں؛ RBAC موڈ میں access policy شامل کرنے سے ڈیٹا پلین تک رسائی نہیں ملتی۔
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

2. **Access Policies کے بجائے RBAC استعمال کریں:**

vault پر یہ ہونا ضروری ہے `enableRbacAuthorization: true`؛ اجازتوں کا ماڈل تبدیل کرنے کے لیے موجودہ رسائی کی منصوبہ بند منتقلی درکار ہے۔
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

## ماڈل کی تعیناتی میں ناکامیاں

### مسئلہ: ماڈل کا ورژن دستیاب نہیں

**علامات:**
```
Error: Model version 'gpt-4-32k' is not available
```

**حل:**

1. **دستیاب ماڈلز چیک کریں:**
```bash
# List available models
az cognitiveservices account list-models \
  --name YOUR_OPENAI_RESOURCE \
  --resource-group YOUR_RG \
  --query "[].{name:name, version:version}" \
  --output table
```

2. **دستیاب ماڈل واضح طور پر منتخب کریں:**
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

3. **تعیناتی سے پہلے ماڈل کی توثیق کریں:**
```bash
# Management-plane catalog for the actual account
az cognitiveservices account list-models \
  --name YOUR_OPENAI_RESOURCE --resource-group YOUR_RG --output json
# Inspect model/version and supported SKUs; check regional quota separately.
```

## کارکردگی اور اسکیلنگ کے مسائل

### مسئلہ: جوابات میں زیادہ تاخیر

**علامات:**
- جواب کے اوقات > 30 سیکنڈ
- ٹائم آؤٹ کی خرابیاں
- صارف کا ناقص تجربہ

**حل:**

1. **درخواستوں کے ٹائم آؤٹ نافذ کریں:**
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

2. **جوابات کی کیشنگ شامل کریں:**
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

3. **آٹو اسکیلنگ تشکیل دیں:**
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

### مسئلہ: میموری ختم ہونے کی خرابیاں

**علامات:**
```
Error: Container killed due to memory limit exceeded
```

**حل:**

1. **میموری کی مختص مقدار بڑھائیں:**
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

2. **میموری کا استعمال بہتر بنائیں:**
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

## لاگت اور کوٹہ کا انتظام

### مسئلہ: غیر متوقع طور پر زیادہ اخراجات

**علامات:**
- Azure کا بل توقع سے زیادہ
- ٹوکن کا استعمال اندازوں سے بڑھ گیا
- بجٹ کے انتباہات جاری ہو گئے

**حل:**

1. **لاگت پر کنٹرول نافذ کریں:**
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

میموری میں رکھا یہ کاؤنٹر صرف وضاحت کے لیے ہے، ماہانہ اخراجات کو کنٹرول نہیں کرتا: دوبارہ شروع ہونے پر صفر ہو جاتا ہے، ریپلیکس کے درمیان مشترک نہیں ہوتا، اور استعمال صرف کال کے بعد چیک کرتا ہے۔ حقیقی حد کے لیے پائیدار حساب کتاب، درخواستوں سے پہلے ہم وقتی حالات سے محفوظ ریزرویشنز، اور ماہانہ ری سیٹ کی پالیسی درکار ہے۔ کنٹینر میموری میٹرکس میں cgroup کی حدود کو بھی ملحوظ رکھنا ضروری ہے؛ `psutil.virtual_memory()` کنٹینر کی حد کی قابلِ اعتماد پیمائش نہیں ہے، اور garbage collection میموری کی حد نافذ نہیں کرتا۔

2. **لاگت کے انتباہات ترتیب دیں:**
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

اپنے ٹیمپلیٹ میں `budgetStartDate` اور `budgetEndDate` کا اعلان کریں۔ بجٹس اطلاع دیتے ہیں؛ وہ وسائل بند نہیں کرتے اور نہ ہی اخراجات پر سخت حد لگاتے ہیں۔

3. **ماڈل کا انتخاب بہتر بنائیں:**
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

## ڈیبگنگ کے ٹولز اور تکنیکیں

### AZD ڈیبگنگ کمانڈز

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

### تشخیص کے لیے AZD AI ایکسٹینشن کمانڈز

اگر آپ نے ایجنٹس تعینات کیے ہیں بذریعہ `azd ai agent init`، تو یہ اضافی ٹولز بھی دستیاب ہیں:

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

> **مشورہ:** استعمال کریں `azd infra generate` تاکہ IaC ڈسک پر لکھا جا سکے اور آپ ٹھیک ٹھیک دیکھ سکیں کہ کون سے وسائل فراہم کیے گئے تھے۔ وسائل کی تشکیل کے مسائل ڈیبگ کرتے وقت یہ نہایت کارآمد ہے۔ مکمل تفصیلات کے لیے ملاحظہ کریں [AZD AI CLI کا حوالہ](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) .

**GA ورک فلو کی تشخیص (2026-11-09):** تصدیق کریں کہ `azd version` کا ورژن کم از کم 1.37.0 ہے اور `azd ext list --installed`کا معائنہ کریں۔ پہلے بنیادی CLI کو `azd update` یا اس کے انسٹالر سے اپ ڈیٹ کریں، پھر بنڈل کو `azd ext upgrade microsoft.foundry`سے اپ ڈیٹ کریں۔ مقامی ناکامیوں کے لیے موجودہ uv، بنیادی نمونے کے لیے Python 3.13+، `PYTHONNOUSERSITE: "1"` اس کی سروس کنفیگریشن میں، اور ذریعے استعمال ہونے والی Azure اسناد چیک کریں `DefaultAzureCredential`. `azd ai agent run` چلاتے رہیں، اور پروجیکٹ ڈائریکٹری میں دوسرے ٹرمینل سے چلائیں `--local` .

وسائل فراہم کرنے میں کامیابی سے یہ ثابت نہیں ہوتا کہ ڈویلپر کو ڈیٹا پلین تک رسائی حاصل ہے۔ RBAC انتباہات اور [میزبان کردہ ایجنٹ کی اجازتوں کا جدول](https://learn.microsoft.com/azure/foundry/agents/concepts/hosted-agent-permissions)کا جائزہ لیں۔ ٹائم آؤٹ سے تعیناتی کی ناکامی ثابت نہیں ہوتی: دوبارہ کوشش کرنے سے پہلے آزمائے گئے ورژن اور لاگز کا معائنہ کریں۔ پہلے کے agents beta.23 میں ان انتباہات اور A2A آؤٹ پٹ کو بہتر بنایا گیا تھا؛ ان تاریخی اصلاحات کی تفصیل [ریلیز نوٹس](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes)میں ہے، اور اس beta کو انسٹال کرنا ضروری نہیں۔

اگر `azd ai eval` دستیاب نہ ہو تو `azure.ai.evaluations` کو الگ سے انسٹال کریں؛ GA بنڈل میں یہ شامل نہیں ہے۔ اگر کسی پرانے ٹیوٹوریل کی agent-evaluation کمانڈ صرف منتقلی سے متعلق رہنمائی دکھاتی ہے، تو الگ `azd ai eval` ورک فلو استعمال کریں۔ Optimization کی `--config` اب پرانی evaluation فائلیں قبول نہیں کرتی۔ ملاحظہ کریں [evaluation کی منتقلی](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) اور [optimization کی منتقلی](../chapter-08-production/production-ai-practices.md#optimization-configuration-migration).

### ایپلیکیشن کی ڈیبگنگ

1. **ساختہ لاگنگ:**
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

2. **ہیلتھ چیک اینڈپوائنٹس:**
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

3. **کارکردگی کی نگرانی:**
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

## عام خرابی کے کوڈز اور حل

| خرابی کا کوڈ | تفصیل | حل |
|------------|-------------|----------|
| 401 | اجازت نہیں | API کیز اور managed identity کی کنفیگریشن چیک کریں |
| 403 | ممنوع | RBAC رول اسائنمنٹس کی تصدیق کریں |
| 429 | درخواستوں کی شرح محدود | ایکسپونینشل بیک آف کے ساتھ دوبارہ کوشش کرنے کی منطق نافذ کریں |
| 500 | اندرونی سرور کی خرابی | ماڈل کی تعیناتی کی حالت اور لاگز چیک کریں |
| 503 | سروس دستیاب نہیں | سروس کی صحت اور خطے میں دستیابی کی تصدیق کریں |

## اگلے اقدامات

1. **ملاحظہ کریں [AI ماڈل کی تعیناتی کی رہنما](../chapter-02-ai-development/ai-model-deployment.md)** تعیناتی کے بہترین طریقوں کے لیے
2. **مکمل کریں [پروڈکشن AI کے طریقے](../chapter-08-production/production-ai-practices.md)** انٹرپرائز کے لیے تیار حل کے لیے
3. **شامل ہوں [Microsoft Foundry Discord](https://aka.ms/foundry/discord)** کمیونٹی کی مدد کے لیے
4. **مسائل رپورٹ کریں** کو [AZD GitHub ریپوزٹری](https://github.com/Azure/azure-dev) AZD سے متعلق مسائل کے لیے

## وسائل

- [Azure OpenAI کوٹہ اور تھروٹلنگ کے مسائل حل کرنا](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/quota)
- [Container Apps کے مسائل حل کرنا](https://learn.microsoft.com/azure/container-apps/troubleshooting)
- [Azure AI Search کے مسائل حل کرنا](https://learn.microsoft.com/azure/search/search-monitor-logs)
- [**Azure Diagnostics ایجنٹ کی مہارت**](https://skills.sh/microsoft/github-copilot-for-azure/azure-diagnostics) - اپنے ایڈیٹر میں Azure کے مسائل حل کرنے کی مہارتیں انسٹال کریں: `npx skills add microsoft/github-copilot-for-azure`

---

**باب کی نیویگیشن:**
- **📚 کورس کا ہوم**: [ابتدائی افراد کے لیے AZD](../../README.md)
- **📖 موجودہ باب**: باب 7 - مسائل کا حل اور ڈیبگنگ
- **⬅️ پچھلا**: [ڈیبگنگ کی رہنما](debugging.md)
- **➡️ اگلا باب**: [باب 8: پروڈکشن اور انٹرپرائز پیٹرنز](../chapter-08-production/production-ai-practices.md)
- **🤖 متعلقہ**: [باب 2: AI-اوّل ترقی](../chapter-02-ai-development/microsoft-foundry-integration.md)
- **📖 حوالہ**: [Azure Developer CLI کے مسائل حل کرنا](https://learn.microsoft.com/azure/developer/azure-developer-cli/troubleshoot)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->