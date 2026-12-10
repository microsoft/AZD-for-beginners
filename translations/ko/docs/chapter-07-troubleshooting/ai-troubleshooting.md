# AI 전용 문제 해결 가이드

**챕터 탐색:**
- **📚 강좌 홈**: [초보자를 위한 AZD](../../README.md)
- **📖 현재 챕터**: 챕터 7 - 문제 해결 및 디버깅
- **⬅️ 이전**: [디버깅 가이드](debugging.md)
- **➡️ 다음 챕터**: [챕터 8: 프로덕션 및 엔터프라이즈 패턴](../chapter-08-production/production-ai-practices.md)
- **🤖 관련 항목**: [챕터 2: AI 우선 개발](../chapter-02-ai-development/microsoft-foundry-integration.md)

이 포괄적인 문제 해결 가이드는 AZD로 AI 솔루션을 배포할 때 흔히 발생하는 문제를 다루며, Azure AI 서비스에 특화된 해결 방법과 디버깅 기법을 제공합니다.

> **범위:** 명령에는 예시 리소스 이름이 사용됩니다. 해당 이름을 바꾸고 올바른 구독을 선택하세요. Bicep 블록은 기존 템플릿에 병합할 조각이며, 독립 실행형 배포가 아닙니다. Python 코드 조각을 실행하려면 명시된 SDK와 애플리케이션 구성이 필요합니다. 이 검토에서는 Azure에 실제 배포를 수행하지 않았습니다.

## 목차

- [Microsoft Foundry Models 서비스 문제](#microsoft-foundry-models-service-issues)
- [Azure AI Search 문제](#azure-ai-search-problems)
- [Container Apps 배포 문제](#container-apps-deployment-issues)
- [인증 및 권한 오류](#authentication-and-permission-errors)
- [모델 배포 실패](#model-deployment-failures)
- [성능 및 확장 문제](#performance-and-scaling-issues)
- [비용 및 할당량 관리](#cost-and-quota-management)
- [디버깅 도구 및 기법](#debugging-tools-and-techniques)

## Microsoft Foundry Models 서비스 문제

### 문제: 해당 지역에서 OpenAI 서비스를 사용할 수 없음

**증상:**
```
Error: The requested resource type is not available in the location 'westus'
```

**원인:**
- 선택한 지역에서 Microsoft Foundry Models를 사용할 수 없음
- 선호 지역의 할당량 소진
- 지역 용량 제약

**해결 방법:**

1. **지역 사용 가능 여부 확인:**
```bash
# Inspect model/deployment-type offerings in a candidate region
az cognitiveservices model list --location eastus2 --output json
# Availability in the catalog does not guarantee quota or physical capacity.
```

2. **AZD 구성 업데이트:**
```bash
# For a new environment: choose a supported region with available quota
azd env set AZURE_LOCATION eastus2
# Templates with a separate model-location parameter must wire that value
# through infra/main.parameters.json as documented by the template.
```

3. **대체 지역 사용:**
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

### 문제: 모델 배포 할당량 초과

**증상:**
```
Error: Deployment failed due to insufficient quota
```

**해결 방법:**

1. **현재 할당량 확인:**
```bash
# Check quota usage
az cognitiveservices usage list \
  --location eastus2 --output table
```

2. **할당량 증액 요청:**
영향을 받는 구독, 지역, 모델 및 배포 유형에 대해 Foundry 포털의 할당량 관리 워크플로를 사용하세요. 자세한 내용은 [공식 할당량 지침](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/quota)을 참조하세요. VM 할당량 요청으로는 모델 할당량이 늘어나지 않습니다.

3. **모델 용량 최적화:**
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

### 문제: 잘못된 API 버전

**증상:**
```
Error: The API version '2023-05-15' is not available for OpenAI
```

**해결 방법:**

1. **지원되는 API 버전 사용:**
```python
# Stable dated Azure OpenAI data-plane API, where supported by your feature
AZURE_OPENAI_API_VERSION = "2024-10-21"
```

2. **API 버전 호환성 확인:**
다음을 확인하세요: [Azure OpenAI API 수명 주기 참조](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle). ARM 리소스 공급자 API 버전은 <strong>추론</strong> 데이터 평면 API 버전을 나열하지 않습니다. 새 v1 클라이언트는/날짜가 지정된 `/openai/v1/` 버전 없이 사용합니다. `api-version`두 클라이언트 구성을 혼용하지 마세요.

## Azure AI Search 문제

### 문제: Search 서비스 가격 책정 계층이 충분하지 않음

**증상:**
```
Error: Semantic search requires Basic tier or higher
```

**해결 방법:**

1. **지원되는 가격 책정 계층 사용:**

의미 체계 순위 지정기를 사용하려면 Basic 이상이 필요합니다. Free에서 Basic으로 변경하거나/다른 계층으로 변경하려면 새 Search 서비스를 만들고 인덱스를 다시 빌드해야 할 수 있습니다. SKU를 수정해도 기존 서비스에서 바로 업그레이드된다고 보장할 수는 없습니다.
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

2. **의미 체계 검색 사용 안 함 (개발):**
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

### 문제: 인덱스 생성 실패

**증상:**
```
Error: Cannot create index, insufficient permissions
```

**해결 방법:**

1. **Search 서비스 키 확인:**
```bash
# Get search service admin key
az search admin-key show \
  --service-name YOUR_SEARCH_SERVICE \
  --resource-group YOUR_RG
```

2. **인덱스 스키마 확인:**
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

3. **관리 ID 사용:**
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

## Container Apps 배포 문제

### 문제: 컨테이너 빌드 실패

**증상:**
```
Error: Failed to build container image
```

**해결 방법:**

1. **Dockerfile 구문 확인:**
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

2. **종속성 검증:**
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

3. **상태 확인 추가:**
```python
# main.py - Add health check endpoint
from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
```

### 문제: 컨테이너 앱 시작 실패

**증상:**
```
Error: Container failed to start within timeout period
```

**해결 방법:**

1. **시작 시간 제한 늘리기:**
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

2. **모델 로드 최적화:**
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

## 인증 및 권한 오류

### 문제: 관리 ID 권한 거부

**증상:**
```
Error: Authentication failed for Microsoft Foundry Models Service
```

**해결 방법:**

1. **역할 할당 확인:**
```bash
# Check current role assignments
az role assignment list \
  --assignee YOUR_MANAGED_IDENTITY_ID \
  --scope /subscriptions/YOUR_SUBSCRIPTION/resourceGroups/YOUR_RG
```

2. **필요한 역할 할당:**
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

3. **인증 테스트:**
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

토큰을 가져올 수 있다는 것은 인증이 된다는 뜻이지, 모델을 호출할 권한이 있다는 뜻은 아닙니다. 의도한 작업을 별도로 테스트하세요. 로컬 환경에서는 `DefaultAzureCredential` 개발자 자격 증명을 사용할 수 있습니다. Azure에서는 의도한 관리 ID가 선택되었는지 확인하세요.

### 문제: Key Vault 액세스 거부

**증상:**
```
Error: The user, group or application does not have secrets get permission
```

**해결 방법:**

1. **Key Vault 권한 부여:**

다음 액세스 정책 조각은 `enableRbacAuthorization: false`을 사용하는 볼트에만 사용하세요. RBAC를 사용하는 볼트에서는 옵션 2를 사용하세요. RBAC 모드에서는 액세스 정책을 추가해도 데이터 평면 액세스 권한이 부여되지 않습니다.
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

2. **액세스 정책 대신 RBAC 사용:**

볼트는 `enableRbacAuthorization: true`을 사용해야 합니다. 권한 모델을 변경하려면 기존 액세스를 계획적으로 마이그레이션해야 합니다.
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

## 모델 배포 실패

### 문제: 모델 버전을 사용할 수 없음

**증상:**
```
Error: Model version 'gpt-4-32k' is not available
```

**해결 방법:**

1. **사용 가능한 모델 확인:**
```bash
# List available models
az cognitiveservices account list-models \
  --name YOUR_OPENAI_RESOURCE \
  --resource-group YOUR_RG \
  --query "[].{name:name, version:version}" \
  --output table
```

2. **사용 가능한 모델을 명시적으로 선택:**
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

3. **배포 전에 모델 검증:**
```bash
# Management-plane catalog for the actual account
az cognitiveservices account list-models \
  --name YOUR_OPENAI_RESOURCE --resource-group YOUR_RG --output json
# Inspect model/version and supported SKUs; check regional quota separately.
```

## 성능 및 확장 문제

### 문제: 응답 지연 시간이 높음

**증상:**
- 응답 시간 > 30초
- 시간 초과 오류
- 사용자 경험 저하

**해결 방법:**

1. **요청 시간 제한 구현:**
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

2. **응답 캐싱 추가:**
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

3. **자동 크기 조정 구성:**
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

### 문제: 메모리 부족 오류

**증상:**
```
Error: Container killed due to memory limit exceeded
```

**해결 방법:**

1. **메모리 할당량 늘리기:**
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

2. **메모리 사용량 최적화:**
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

## 비용 및 할당량 관리

### 문제: 예상보다 비용이 높음

**증상:**
- Azure 청구액이 예상보다 높음
- 토큰 사용량이 예상치를 초과함
- 예산 경고가 트리거됨

**해결 방법:**

1. **비용 제어 구현:**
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

이 메모리 내 카운터는 예시일 뿐, 월별 지출 제어 기능이 아닙니다. 재시작 시 초기화되고, 복제본 간에 공유되지 않으며, 호출이 끝난 뒤에만 사용량을 확인합니다. 실제 한도를 설정하려면 영구 저장되는 사용량 기록, 요청 전 동시성 안전 예약, 월별 초기화 정책이 필요합니다. 컨테이너 메모리 지표는 cgroup 제한도 고려해야 합니다. `psutil.virtual_memory()` 는 신뢰할 수 있는 컨테이너 제한 측정 방법이 아니며, 가비지 컬렉션으로 메모리 상한을 강제할 수도 없습니다.

2. **비용 경고 설정:**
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

템플릿에서 `budgetStartDate` 및 `budgetEndDate` 을 선언하세요. 예산은 알림을 보내지만 리소스를 중지하거나 지출 상한을 강제하지는 않습니다.

3. **모델 선택 최적화:**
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

## 디버깅 도구 및 기법

### AZD 디버깅 명령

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

### 진단용 AZD AI 확장 명령

다음을 사용해 에이전트를 배포했다면 `azd ai agent init`추가 도구를 사용할 수 있습니다:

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

> **팁:** 을 사용하면 IaC를 디스크에 기록하여 프로비저닝된 리소스를 정확히 확인할 수 있습니다. 리소스 구성 문제를 디버깅할 때 매우 유용합니다. 자세한 내용은 `azd infra generate` AZD AI CLI 참조 [를 참조하세요.](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) 자세한 내용은 AZD AI CLI 참조를 확인하세요.

**GA 워크플로 진단 (2026-11-09):** 을 확인하세요. `azd version` 버전이 1.37.0 이상인지 확인하고 `azd ext list --installed`을 살펴보세요. 먼저 `azd update` 또는 해당 설치 프로그램을 사용해 핵심 CLI를 업데이트한 다음, `azd ext upgrade microsoft.foundry`으로 번들을 업데이트하세요. 로컬 오류가 발생하면 최신 uv, 기본 샘플에 필요한 Python 3.13 이상, 서비스 구성의 `PYTHONNOUSERSITE: "1"` 및 `DefaultAzureCredential`에서 사용하는 Azure 자격 증명을 확인하세요. 프로젝트 디렉터리에서 두 번째 터미널을 열고 `azd ai agent run` 을 실행하는 동안 `--local` 을 실행 상태로 유지하세요.

프로비저닝이 성공했다고 해서 개발자에게 데이터 평면 액세스 권한이 있다는 뜻은 아닙니다. RBAC 경고와 [호스팅 에이전트 권한 매트릭스](https://learn.microsoft.com/azure/foundry/agents/concepts/hosted-agent-permissions)를 확인하세요. 시간 초과만으로 배포가 실패했다고 단정할 수는 없습니다. 재시도하기 전에 시도한 버전과 로그를 확인하세요. 이전 에이전트 베타.23에서는 이러한 경고와 A2A 출력이 개선되었습니다. 해당 과거 수정 사항은 [릴리스 노트](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes)에 설명되어 있으며, 해당 베타를 설치해야 하는 것은 아닙니다.

을 사용할 수 없다면 `azd ai eval` 을 별도로 설치하세요. GA 번들에는 포함되어 있지 않습니다. 이전 튜토리얼의 에이전트 평가 명령이 마이그레이션 안내만 출력한다면 별도의 `azure.ai.evaluations` 워크플로를 사용하세요. 최적화의 `azd ai eval` 는 더 이상 레거시 평가 파일을 허용하지 않습니다. 자세한 내용은 `--config` 평가 마이그레이션 [및](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) 최적화 마이그레이션 [을 참조하세요.](../chapter-08-production/production-ai-practices.md#optimization-configuration-migration).

### 애플리케이션 디버깅

1. **구조화된 로깅:**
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

2. **상태 확인 엔드포인트:**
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

3. **성능 모니터링:**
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

## 일반적인 오류 코드 및 해결 방법

| 오류 코드 | 설명 | 해결 방법 |
|------------|-------------|----------|
| 401 | 인증되지 않음 | API 키와 관리 ID 구성을 확인하세요 |
| 403 | 금지됨 | RBAC 역할 할당을 확인하세요 |
| 429 | 요청 제한 초과 | 지수 백오프를 적용한 재시도 로직을 구현하세요 |
| 500 | 내부 서버 오류 | 모델 배포 상태와 로그를 확인하세요 |
| 503 | 서비스를 사용할 수 없음 | 서비스 상태와 지역별 사용 가능 여부를 확인하세요 |

## 다음 단계

1. **배포 모범 사례는 [AI 모델 배포 가이드](../chapter-02-ai-development/ai-model-deployment.md)** 를 참조하세요
2. **엔터프라이즈에 적합한 솔루션은 [프로덕션 AI 실천 방법](../chapter-08-production/production-ai-practices.md)** 을 완료하세요
3. **커뮤니티 지원을 받으려면 [Microsoft Foundry Discord](https://aka.ms/foundry/discord)** 에 참여하세요
4. **AZD 관련 문제는** 에 [AZD GitHub 리포지토리](https://github.com/Azure/azure-dev) 로 이슈를 제출하세요

## 리소스

- [Azure OpenAI 할당량 및 제한 문제 해결](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/quota)
- [Container Apps 문제 해결](https://learn.microsoft.com/azure/container-apps/troubleshooting)
- [Azure AI Search 문제 해결](https://learn.microsoft.com/azure/search/search-monitor-logs)
- [**Azure 진단 에이전트 스킬**](https://skills.sh/microsoft/github-copilot-for-azure/azure-diagnostics) - 편집기에 Azure 문제 해결 스킬 설치: `npx skills add microsoft/github-copilot-for-azure`

---

**챕터 탐색:**
- **📚 강좌 홈**: [초보자를 위한 AZD](../../README.md)
- **📖 현재 챕터**: 챕터 7 - 문제 해결 및 디버깅
- **⬅️ 이전**: [디버깅 가이드](debugging.md)
- **➡️ 다음 챕터**: [챕터 8: 프로덕션 및 엔터프라이즈 패턴](../chapter-08-production/production-ai-practices.md)
- **🤖 관련 항목**: [챕터 2: AI 우선 개발](../chapter-02-ai-development/microsoft-foundry-integration.md)
- **📖 참조**: [Azure Developer CLI 문제 해결](https://learn.microsoft.com/azure/developer/azure-developer-cli/troubleshoot)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->