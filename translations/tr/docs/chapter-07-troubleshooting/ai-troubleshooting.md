# Yapay zekâya Özgü Sorun Giderme Kılavuzu

**Bölüm Gezintisi:**
- **📚 Kurs Ana Sayfası**: [Yeni Başlayanlar İçin AZD](../../README.md)
- **📖 Geçerli Bölüm**: Bölüm 7 - Sorun Giderme ve Hata Ayıklama
- **⬅️ Önceki**: [Hata Ayıklama Kılavuzu](debugging.md)
- **➡️ Sonraki Bölüm**: [Bölüm 8: Üretim ve Kurumsal Uygulama Örüntüleri](../chapter-08-production/production-ai-practices.md)
- **🤖 İlgili**: [Bölüm 2: Yapay Zekâ Öncelikli Geliştirme](../chapter-02-ai-development/microsoft-foundry-integration.md)

Bu kapsamlı sorun giderme kılavuzu, AZD ile yapay zekâ çözümleri dağıtırken sık karşılaşılan sorunları ele alır ve Azure AI hizmetlerine özgü çözümler ile hata ayıklama teknikleri sunar.

> **Kapsam:** Komutlarda örnek kaynak adları kullanılır; bunları değiştirin ve doğru aboneliği seçin. Bicep blokları, tek başına dağıtım yapmak için değil, mevcut bir şablona eklenecek parçalar olarak sunulmuştur. Python kod parçacıkları, belirtilen SDK'ları ve uygulama yapılandırmasını gerektirir. Bu inceleme kapsamında canlı bir Azure dağıtımı gerçekleştirilmemiştir.

## İçindekiler

- [Microsoft Foundry Models Hizmeti Sorunları](#microsoft-foundry-models-service-issues)
- [Azure AI Search Sorunları](#azure-ai-search-problems)
- [Container Apps Dağıtım Sorunları](#container-apps-deployment-issues)
- [Kimlik Doğrulama ve İzin Hataları](#authentication-and-permission-errors)
- [Model Dağıtım Hataları](#model-deployment-failures)
- [Performans ve Ölçeklendirme Sorunları](#performance-and-scaling-issues)
- [Maliyet ve Kota Yönetimi](#cost-and-quota-management)
- [Hata Ayıklama Araçları ve Teknikleri](#debugging-tools-and-techniques)

## Microsoft Foundry Models Hizmeti Sorunları

### Sorun: OpenAI Hizmeti Bölgede Kullanılamıyor

**Belirtiler:**
```
Error: The requested resource type is not available in the location 'westus'
```

**Nedenler:**
- Microsoft Foundry Models seçilen bölgede kullanılamıyor
- Tercih edilen bölgelerde kota tükendi
- Bölgesel kapasite kısıtlamaları

**Çözümler:**

1. **Bölge Kullanılabilirliğini Denetleyin:**
```bash
# Inspect model/deployment-type offerings in a candidate region
az cognitiveservices model list --location eastus2 --output json
# Availability in the catalog does not guarantee quota or physical capacity.
```

2. **AZD Yapılandırmasını Güncelleyin:**
```bash
# For a new environment: choose a supported region with available quota
azd env set AZURE_LOCATION eastus2
# Templates with a separate model-location parameter must wire that value
# through infra/main.parameters.json as documented by the template.
```

3. **Alternatif Bölgeler Kullanın:**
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

### Sorun: Model Dağıtım Kotası Aşıldı

**Belirtiler:**
```
Error: Deployment failed due to insufficient quota
```

**Çözümler:**

1. **Geçerli Kotayı Denetleyin:**
```bash
# Check quota usage
az cognitiveservices usage list \
  --location eastus2 --output table
```

2. **Kota Artışı Talep Edin:**
Etkilenen abonelik, bölge, model ve dağıtım türü için Foundry portalının kota yönetimi iş akışını kullanın. Bkz. [resmî kota kılavuzu](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/quota). VM kotası talebi model kotasını artırmaz.

3. **Model Kapasitesini En İyi Duruma Getirin:**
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

### Sorun: Geçersiz API Sürümü

**Belirtiler:**
```
Error: The API version '2023-05-15' is not available for OpenAI
```

**Çözümler:**

1. **Desteklenen API Sürümünü Kullanın:**
```python
# Stable dated Azure OpenAI data-plane API, where supported by your feature
AZURE_OPENAI_API_VERSION = "2024-10-21"
```

2. **API Sürümü Uyumluluğunu Denetleyin:**
Bkz. [Azure OpenAI API yaşam döngüsü başvurusu](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle). ARM kaynak sağlayıcısı API sürümleri **çıkarım veri düzlemi API sürümlerini** listelemez. Yeni v1 istemcileri, tarihli bir/olmadan kullanır `/openai/v1/` sürümünü; `api-version`iki istemci yapılandırmasını birbirine karıştırmayın.

## Azure AI Search Sorunları

### Sorun: Search Hizmeti Fiyatlandırma Katmanı Yetersiz

**Belirtiler:**
```
Error: Semantic search requires Basic tier or higher
```

**Çözümler:**

1. **Desteklenen Bir Fiyatlandırma Katmanı Kullanın:**

Anlamsal sıralayıcı Basic veya üzerini gerektirir. Free'den Basic'e geçmek/farklı bir katmana geçmek yeni bir arama hizmeti oluşturmayı ve dizinleri yeniden oluşturmayı gerektirebilir; SKU'yu düzenlemek, yerinde yükseltme yapılacağını garanti etmez.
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

2. **Anlamsal Aramayı Devre Dışı Bırakın (Geliştirme):**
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

### Sorun: Dizin Oluşturma Hataları

**Belirtiler:**
```
Error: Cannot create index, insufficient permissions
```

**Çözümler:**

1. **Search Hizmeti Anahtarlarını Doğrulayın:**
```bash
# Get search service admin key
az search admin-key show \
  --service-name YOUR_SEARCH_SERVICE \
  --resource-group YOUR_RG
```

2. **Dizin Şemasını Denetleyin:**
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

3. **Yönetilen Kimlik Kullanın:**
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

## Container Apps Dağıtım Sorunları

### Sorun: Kapsayıcı Derleme Hataları

**Belirtiler:**
```
Error: Failed to build container image
```

**Çözümler:**

1. **Dockerfile Sözdizimini Denetleyin:**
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

2. **Bağımlılıkları Doğrulayın:**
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

3. **Sağlık Denetimi Ekleyin:**
```python
# main.py - Add health check endpoint
from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
```

### Sorun: Container App Başlatma Hataları

**Belirtiler:**
```
Error: Container failed to start within timeout period
```

**Çözümler:**

1. **Başlangıç Zaman Aşımını Artırın:**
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

2. **Model Yüklemesini İyileştirin:**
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

## Kimlik Doğrulama ve İzin Hataları

### Sorun: Yönetilen Kimlik İzni Reddedildi

**Belirtiler:**
```
Error: Authentication failed for Microsoft Foundry Models Service
```

**Çözümler:**

1. **Rol Atamalarını Doğrulayın:**
```bash
# Check current role assignments
az role assignment list \
  --assignee YOUR_MANAGED_IDENTITY_ID \
  --scope /subscriptions/YOUR_SUBSCRIPTION/resourceGroups/YOUR_RG
```

2. **Gerekli Rolleri Atayın:**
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

3. **Kimlik Doğrulamayı Test Edin:**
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

Belirteç edinilmesi kimlik doğrulamayı kanıtlar; bir modeli çağırma iznini kanıtlamaz. Amaçlanan işlemi ayrıca test edin. Yerel ortamda, `DefaultAzureCredential` geliştirici kimlik bilgileri kullanılabilir; Azure'da amaçlanan yönetilen kimliğin seçildiğini doğrulayın.

### Sorun: Key Vault Erişimi Reddedildi

**Belirtiler:**
```
Error: The user, group or application does not have secrets get permission
```

**Çözümler:**

1. **Key Vault İzinleri Verin:**

Aşağıdaki erişim ilkesi parçasını yalnızca şu yapılandırmaya sahip bir kasa için kullanın: `enableRbacAuthorization: false`. RBAC etkin bir kasa için 2. seçeneği kullanın; erişim ilkesi eklemek, RBAC modunda veri düzlemi erişimi sağlamaz.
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

2. **Erişim İlkeleri Yerine RBAC Kullanın:**

Kasada şu yapılandırma bulunmalıdır: `enableRbacAuthorization: true`; izin modellerini değiştirmek için mevcut erişimin planlı biçimde taşınması gerekir.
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

## Model Dağıtım Hataları

### Sorun: Model Sürümü Kullanılamıyor

**Belirtiler:**
```
Error: Model version 'gpt-4-32k' is not available
```

**Çözümler:**

1. **Kullanılabilir Modelleri Denetleyin:**
```bash
# List available models
az cognitiveservices account list-models \
  --name YOUR_OPENAI_RESOURCE \
  --resource-group YOUR_RG \
  --query "[].{name:name, version:version}" \
  --output table
```

2. **Kullanılabilir Bir Modeli Açıkça Seçin:**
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

3. **Dağıtımdan Önce Modeli Doğrulayın:**
```bash
# Management-plane catalog for the actual account
az cognitiveservices account list-models \
  --name YOUR_OPENAI_RESOURCE --resource-group YOUR_RG --output json
# Inspect model/version and supported SKUs; check regional quota separately.
```

## Performans ve Ölçeklendirme Sorunları

### Sorun: Yanıt Gecikmesi Yüksek

**Belirtiler:**
- Yanıt süreleri > 30 saniye
- Zaman aşımı hataları
- Kötü kullanıcı deneyimi

**Çözümler:**

1. **İstek Zaman Aşımları Uygulayın:**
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

2. **Yanıt Önbelleğe Alma Ekleyin:**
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

3. **Otomatik Ölçeklendirmeyi Yapılandırın:**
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

### Sorun: Bellek Hatası

**Belirtiler:**
```
Error: Container killed due to memory limit exceeded
```

**Çözümler:**

1. **Bellek Ayırmasını Artırın:**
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

2. **Bellek Kullanımını İyileştirin:**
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

## Maliyet ve Kota Yönetimi

### Sorun: Beklenmedik Yüksek Maliyetler

**Belirtiler:**
- Azure faturası beklenenden yüksek
- Belirteç kullanımı tahminleri aşıyor
- Bütçe uyarıları tetiklendi

**Çözümler:**

1. **Maliyet Denetimleri Uygulayın:**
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

Bu bellek içi sayaç yalnızca örnek amaçlıdır; aylık harcamayı denetlemez: yeniden başlatıldığında sıfırlanır, çoğaltmalar arasında paylaşılmaz ve kullanımı yalnızca bir çağrıdan sonra denetler. Gerçek bir sınır için kalıcı kayıt, isteklerden önce eşzamanlılığa dayanıklı rezervasyonlar ve aylık sıfırlama ilkesi gerekir. Kapsayıcı bellek ölçümleri cgroup sınırlarını da hesaba katmalıdır; `psutil.virtual_memory()` güvenilir bir kapsayıcı sınırı ölçümü değildir ve çöp toplama bellek sınırını uygulamaz.

2. **Maliyet Uyarıları Ayarlayın:**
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

Şablonunuzda `budgetStartDate` ve `budgetEndDate` tanımlayın. Bütçeler bildirim gönderir; kaynakları durdurmaz veya kesin bir harcama sınırı koymaz.

3. **Model Seçimini İyileştirin:**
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

## Hata Ayıklama Araçları ve Teknikleri

### AZD Hata Ayıklama Komutları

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

### Tanılama için AZD AI Uzantısı Komutları

Aracıları şu yöntemle dağıttıysanız: `azd ai agent init`, bu ek araçlar kullanılabilir:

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

> **İpucu:** Kaynak olarak sağlanan tam kaynakları inceleyebilmek için IaC'yi diske yazmak üzere `azd infra generate` kullanın. Kaynak yapılandırması sorunlarında hata ayıklarken bu çok değerlidir. Tüm ayrıntılar için bkz. [AZD AI CLI başvurusu](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) .

**GA iş akışı tanılaması (2026-11-09):** şunun en az 1.37.0 olduğunu doğrulayın ve `azd version` öğesini inceleyin. Önce temel CLI'yi `azd ext list --installed`veya yükleyicisiyle güncelleyin, ardından paketi `azd update` ile güncelleyin. Yerel hatalarda geçerli uv sürümünü, temel örnek için Python 3.13+ sürümünü, `azd ext upgrade microsoft.foundry`hizmet yapılandırmasındaki değerini ve tarafından kullanılan Azure kimlik bilgilerini `PYTHONNOUSERSITE: "1"` denetleyin. Proje dizinindeki ikinci bir terminalden çağırırken `DefaultAzureCredential`çalışır durumda kalsın. `azd ai agent run` Sağlama işleminin başarılı olması, geliştiricinin veri düzlemine erişimi olduğunu kanıtlamaz. RBAC uyarılarını ve `--local` barındırılan aracı izin matrisini

inceleyin. Zaman aşımı, dağıtımın başarısız olduğunu göstermez: yeniden denemeden önce denenen sürümü ve günlükleri inceleyin. Önceki agents beta.23 sürümleri bu uyarıları ve A2A çıktısını iyileştirmişti; geçmişteki bu düzeltmeler [sürüm notlarında](https://learn.microsoft.com/azure/foundry/agents/concepts/hosted-agent-permissions)açıklanmıştır; bu beta sürümünü yüklemek zorunlu değildir. [sürüm notları](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes); o beta sürümünü yüklemek zorunlu değildir.

kullanılamıyorsa, `azd ai eval` ayrı olarak yükleyin; GA paketi bunu içermez. Eski bir öğreticideki aracı değerlendirme komutu yalnızca geçiş kılavuzunu gösteriyorsa ayrı `azure.ai.evaluations` iş akışını kullanın. Optimization'ın `azd ai eval` özelliği artık eski değerlendirme dosyalarını kabul etmiyor. Bkz. `--config` değerlendirme geçişi [ve](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) optimizasyon geçişi [.](../chapter-08-production/production-ai-practices.md#optimization-configuration-migration).

### Uygulama Hata Ayıklama

1. **Yapılandırılmış Günlük Kaydı:**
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

2. **Sağlık Denetimi Uç Noktaları:**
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

3. **Performans İzleme:**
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

## Yaygın Hata Kodları ve Çözümleri

| Hata Kodu | Açıklama | Çözüm |
|------------|-------------|----------|
| 401 | Yetkisiz | API anahtarlarını ve yönetilen kimlik yapılandırmasını denetleyin |
| 403 | Yasaklandı | RBAC rol atamalarını doğrulayın |
| 429 | Hız Sınırına Ulaşıldı | Üstel geri çekilmeyle yeniden deneme mantığı uygulayın |
| 500 | İç Sunucu Hatası | Model dağıtım durumunu ve günlükleri denetleyin |
| 503 | Hizmet Kullanılamıyor | Hizmet durumunu ve bölgesel kullanılabilirliği doğrulayın |

## Sonraki Adımlar

1. **En iyi dağıtım uygulamaları için [Yapay Zekâ Modeli Dağıtım Kılavuzu](../chapter-02-ai-development/ai-model-deployment.md)** kılavuzunu inceleyin
2. **Kurumsal kullanıma hazır çözümler için [Üretim Yapay Zekâ Uygulamaları](../chapter-08-production/production-ai-practices.md)** kılavuzunu tamamlayın
3. **Topluluk desteği için [Microsoft Foundry Discord'a](https://aka.ms/foundry/discord)** katılın
4. **AZD'ye özgü sorunları** için [AZD GitHub deposuna](https://github.com/Azure/azure-dev) bildirin

## Kaynaklar

- [Azure OpenAI kota ve hız sınırlaması sorunlarını giderme](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/quota)
- [Container Apps sorunlarını giderme](https://learn.microsoft.com/azure/container-apps/troubleshooting)
- [Azure AI Search sorunlarını giderme](https://learn.microsoft.com/azure/search/search-monitor-logs)
- [**Azure Tanılama Aracısı Becerisi**](https://skills.sh/microsoft/github-copilot-for-azure/azure-diagnostics) - Azure sorun giderme becerilerini düzenleyicinize yükleyin: `npx skills add microsoft/github-copilot-for-azure`

---

**Bölüm Gezintisi:**
- **📚 Kurs Ana Sayfası**: [Yeni Başlayanlar İçin AZD](../../README.md)
- **📖 Geçerli Bölüm**: Bölüm 7 - Sorun Giderme ve Hata Ayıklama
- **⬅️ Önceki**: [Hata Ayıklama Kılavuzu](debugging.md)
- **➡️ Sonraki Bölüm**: [Bölüm 8: Üretim ve Kurumsal Uygulama Örüntüleri](../chapter-08-production/production-ai-practices.md)
- **🤖 İlgili**: [Bölüm 2: Yapay Zekâ Öncelikli Geliştirme](../chapter-02-ai-development/microsoft-foundry-integration.md)
- **📖 Başvuru**: [Azure Developer CLI sorunlarını giderme](https://learn.microsoft.com/azure/developer/azure-developer-cli/troubleshoot)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->