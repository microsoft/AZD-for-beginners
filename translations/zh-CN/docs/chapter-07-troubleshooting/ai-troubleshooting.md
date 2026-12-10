# AI 专项故障排除指南

**章节导航:**
- **📚 课程主页**: [AZD 初学者指南](../../README.md)
- **📖 当前章节**: 第 7 章 - 故障排除与调试
- **⬅️ 上一章**: [调试指南](debugging.md)
- **➡️ 下一章**: [第 8 章：生产环境与企业级模式](../chapter-08-production/production-ai-practices.md)
- **🤖 相关内容**: [第 2 章：AI 优先开发](../chapter-02-ai-development/microsoft-foundry-integration.md)

本综合故障排除指南介绍了使用 AZD 部署 AI 解决方案时的常见问题，并提供针对 Azure AI 服务的解决方案和调试技巧。

> **范围:** 命令中使用的是示例资源名称；请替换为实际名称并选择正确的订阅。Bicep 代码块是需要合并到现有模板中的片段，并非独立部署。Python 代码片段需要使用指定的 SDK 和应用程序配置。本次审查未执行任何实时 Azure 部署。

## 目录

- [Microsoft Foundry Models 服务问题](#microsoft-foundry-models-service-issues)
- [Azure AI Search 问题](#azure-ai-search-problems)
- [Container Apps 部署问题](#container-apps-deployment-issues)
- [身份验证和权限错误](#authentication-and-permission-errors)
- [模型部署失败](#model-deployment-failures)
- [性能和扩缩问题](#performance-and-scaling-issues)
- [成本和配额管理](#cost-and-quota-management)
- [调试工具和技巧](#debugging-tools-and-techniques)

## Microsoft Foundry Models 服务问题

### 问题：该区域无法使用 OpenAI 服务

**症状:**
```
Error: The requested resource type is not available in the location 'westus'
```

**原因:**
- 所选区域不提供 Microsoft Foundry Models
- 首选区域的配额已用尽
- 区域容量限制

**解决方案:**

1. **检查区域可用性:**
```bash
# Inspect model/deployment-type offerings in a candidate region
az cognitiveservices model list --location eastus2 --output json
# Availability in the catalog does not guarantee quota or physical capacity.
```

2. **更新 AZD 配置:**
```bash
# For a new environment: choose a supported region with available quota
azd env set AZURE_LOCATION eastus2
# Templates with a separate model-location parameter must wire that value
# through infra/main.parameters.json as documented by the template.
```

3. **使用其他区域:**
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

### 问题：超出模型部署配额

**症状:**
```
Error: Deployment failed due to insufficient quota
```

**解决方案:**

1. **检查当前配额:**
```bash
# Check quota usage
az cognitiveservices usage list \
  --location eastus2 --output table
```

2. **申请增加配额:**
使用 Foundry 门户的配额管理工作流，为受影响的订阅、区域、模型和部署类型申请配额增加。请参见 [官方配额指南](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/quota)。VM 配额申请不会增加模型配额。

3. **优化模型容量:**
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

### 问题：API 版本无效

**症状:**
```
Error: The API version '2023-05-15' is not available for OpenAI
```

**解决方案:**

1. **使用受支持的 API 版本:**
```python
# Stable dated Azure OpenAI data-plane API, where supported by your feature
AZURE_OPENAI_API_VERSION = "2024-10-21"
```

2. **检查 API 版本兼容性:**
查看 [Azure OpenAI API 生命周期参考](https://learn.microsoft.com/azure/ai-foundry/openai/api-version-lifecycle)。ARM 资源提供程序的 API 版本并 <strong>不</strong> 列出推理/数据平面 API 版本。新的 v1 客户端使用 `/openai/v1/` 而不使用带日期的版本 `api-version`；不要混用这两种客户端配置。

## Azure AI Search 问题

### 问题：Search 服务定价层级不足

**症状:**
```
Error: Semantic search requires Basic tier or higher
```

**解决方案:**

1. **使用受支持的定价层级:**

语义排序器需要 Basic 或更高层级。从 Free 升级到/Basic 或其他层级时，可能需要创建新的搜索服务并重建索引；编辑 SKU 并不能保证原地升级成功。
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

2. **禁用语义搜索 (开发):**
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

### 问题：索引创建失败

**症状:**
```
Error: Cannot create index, insufficient permissions
```

**解决方案:**

1. **验证 Search 服务密钥:**
```bash
# Get search service admin key
az search admin-key show \
  --service-name YOUR_SEARCH_SERVICE \
  --resource-group YOUR_RG
```

2. **检查索引架构:**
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

3. **使用托管标识:**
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

## Container Apps 部署问题

### 问题：容器构建失败

**症状:**
```
Error: Failed to build container image
```

**解决方案:**

1. **检查 Dockerfile 语法:**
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

2. **验证依赖项:**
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

3. **添加运行状况检查:**
```python
# main.py - Add health check endpoint
from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
```

### 问题：容器应用启动失败

**症状:**
```
Error: Container failed to start within timeout period
```

**解决方案:**

1. **延长启动超时时间:**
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

2. **优化模型加载:**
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

## 身份验证和权限错误

### 问题：托管标识权限被拒绝

**症状:**
```
Error: Authentication failed for Microsoft Foundry Models Service
```

**解决方案:**

1. **验证角色分配:**
```bash
# Check current role assignments
az role assignment list \
  --assignee YOUR_MANAGED_IDENTITY_ID \
  --scope /subscriptions/YOUR_SUBSCRIPTION/resourceGroups/YOUR_RG
```

2. **分配所需角色:**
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

3. **测试身份验证:**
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

获取令牌可以证明身份验证成功，但不能证明有权调用模型。请单独测试预期操作。在本地， `DefaultAzureCredential` 可以使用开发人员凭据；在 Azure 中，请确认已选择预期的托管标识。

### 问题：Key Vault 访问被拒绝

**症状:**
```
Error: The user, group or application does not have secrets get permission
```

**解决方案:**

1. **授予 Key Vault 权限:**

仅当保管库使用 `enableRbacAuthorization: false`时，才使用以下访问策略片段。对于启用了 RBAC 的保管库，请使用方案 2；在 RBAC 模式下，添加访问策略不会授予数据平面访问权限。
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

2. **使用 RBAC 代替访问策略:**

保管库必须使用 `enableRbacAuthorization: true`；更改权限模型需要规划现有访问权限的迁移。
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

## 模型部署失败

### 问题：模型版本不可用

**症状:**
```
Error: Model version 'gpt-4-32k' is not available
```

**解决方案:**

1. **检查可用模型:**
```bash
# List available models
az cognitiveservices account list-models \
  --name YOUR_OPENAI_RESOURCE \
  --resource-group YOUR_RG \
  --query "[].{name:name, version:version}" \
  --output table
```

2. **明确选择可用模型:**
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

3. **部署前验证模型:**
```bash
# Management-plane catalog for the actual account
az cognitiveservices account list-models \
  --name YOUR_OPENAI_RESOURCE --resource-group YOUR_RG --output json
# Inspect model/version and supported SKUs; check regional quota separately.
```

## 性能和扩缩问题

### 问题：响应延迟高

**症状:**
- 响应时间 > 30 秒
- 超时错误
- 用户体验不佳

**解决方案:**

1. **实现请求超时:**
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

2. **添加响应缓存:**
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

3. **配置自动扩缩:**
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

### 问题：内存不足错误

**症状:**
```
Error: Container killed due to memory limit exceeded
```

**解决方案:**

1. **增加内存分配:**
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

2. **优化内存使用:**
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

## 成本和配额管理

### 问题：成本意外偏高

**症状:**
- Azure 账单高于预期
- 令牌使用量超出估算
- 触发预算警报

**解决方案:**

1. **实施成本控制:**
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

此内存计数器仅用于演示，并非月度支出控制：它会在重启时重置，不会在多个副本间共享，而且只会在调用后检查用量。真正的限制需要持久化记账、在请求前进行线程安全的预留，以及月度重置策略。容器内存指标还必须考虑 cgroup 限制； `psutil.virtual_memory()` 并不是可靠的容器限制测量方式，而且垃圾回收也无法强制执行内存上限。

2. **设置成本警报:**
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

在模板中声明 `budgetStartDate` 和 `budgetEndDate` 。预算会发送通知；但不会停止资源，也不会设置硬性支出上限。

3. **优化模型选择:**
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

## 调试工具和技巧

### AZD 调试命令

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

### AZD AI 扩展诊断命令

如果你使用 `azd ai agent init`部署了代理，还可以使用以下工具：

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

> **提示:** 使用 `azd infra generate` 将 IaC 写入磁盘，以便检查实际预配的资源。这在调试资源配置问题时非常有用。完整详情请参见 [AZD AI CLI 参考](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) 。

**GA 工作流诊断 (2026-11-09):** 确认 `azd version` 版本至少为 1.37.0，并检查 `azd ext list --installed`。先使用 `azd update` 或其安装程序更新核心 CLI，然后使用 `azd ext upgrade microsoft.foundry`更新捆绑包。对于本地故障，请检查当前的 uv、基本示例所需的 Python 3.13+、服务配置中的 `PYTHONNOUSERSITE: "1"` ，以及 `DefaultAzureCredential`所使用的 Azure 凭据。请保持 `azd ai agent run` 运行，并在项目目录中打开另一个终端来调用 `--local` 。

预配成功并不能证明开发人员具有数据平面访问权限。请查看 RBAC 警告和 [托管代理权限矩阵](https://learn.microsoft.com/azure/foundry/agents/concepts/hosted-agent-permissions)。超时并不能证明部署失败：重试前请检查尝试使用的版本和日志。较早的代理 beta.23 改进了这些警告和 A2A 输出；这些历史修复记录在 [发行说明](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes)中，并不意味着必须安装该 beta 版本。

如果 `azd ai eval` 不可用，请单独安装 `azure.ai.evaluations` ；GA 捆绑包不包含它。如果旧教程中的代理评估命令只输出迁移指南，请改用单独的 `azd ai eval` 工作流。优化功能的 `--config` 不再接受旧版评估文件。请参见 [评估迁移](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) 和 [优化迁移](../chapter-08-production/production-ai-practices.md#optimization-configuration-migration).

### 。

1. **结构化日志记录:**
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

2. **运行状况检查终结点:**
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

3. **性能监控:**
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

## 常见错误代码及解决方案

| 错误代码 | 说明 | 解决方案 |
|------------|-------------|----------|
| 401 | 未经授权 | 检查 API 密钥和托管标识配置 |
| 403 | 禁止访问 | 验证 RBAC 角色分配 |
| 429 | 受到速率限制 | 使用指数退避实现重试逻辑 |
| 500 | 内部服务器错误 | 检查模型部署状态和日志 |
| 503 | 服务不可用 | 验证服务运行状况和区域可用性 |

## 后续步骤

1. **查看 [AI 模型部署指南](../chapter-02-ai-development/ai-model-deployment.md)** ，了解部署最佳实践
2. **完成 [生产环境 AI 实践](../chapter-08-production/production-ai-practices.md)** ，构建适用于企业的解决方案
3. **加入 [Microsoft Foundry Discord](https://aka.ms/foundry/discord)** 获取社区支持
4. <strong>向</strong> 提交问题 [AZD GitHub 存储库](https://github.com/Azure/azure-dev) ，反馈 AZD 相关问题

## 资源

- [Azure OpenAI 配额与限流故障排除](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/quota)
- [Container Apps 故障排除](https://learn.microsoft.com/azure/container-apps/troubleshooting)
- [Azure AI Search 故障排除](https://learn.microsoft.com/azure/search/search-monitor-logs)
- [**Azure 诊断代理技能**](https://skills.sh/microsoft/github-copilot-for-azure/azure-diagnostics) - 在编辑器中安装 Azure 故障排除技能： `npx skills add microsoft/github-copilot-for-azure`

---

**章节导航:**
- **📚 课程主页**: [AZD 初学者指南](../../README.md)
- **📖 当前章节**: 第 7 章 - 故障排除与调试
- **⬅️ 上一章**: [调试指南](debugging.md)
- **➡️ 下一章**: [第 8 章：生产环境与企业级模式](../chapter-08-production/production-ai-practices.md)
- **🤖 相关内容**: [第 2 章：AI 优先开发](../chapter-02-ai-development/microsoft-foundry-integration.md)
- **📖 参考资料**: [Azure Developer CLI 故障排除](https://learn.microsoft.com/azure/developer/azure-developer-cli/troubleshoot)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->