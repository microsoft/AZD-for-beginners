# 使用 Azure Developer CLI 部署 AI 模型

**章节导航:**
- **📚 课程主页**: [AZD 初学者指南](../../README.md)
- **📖 当前章节**: 第 2 章 - AI 优先开发
- **⬅️ 上一章**: [AI 代理](agents.md)
- **➡️ 下一章**: [AI Workshop Lab](ai-workshop-lab.md)
- **🚀 下一章**: [第 3 章：配置](../chapter-03-configuration/configuration.md)

本指南全面介绍如何使用 AZD 模板部署 AI 模型，涵盖从模型选择到生产部署模式的所有内容。

> **发布审查 (2026-11-04):** 已根据 `azd` `1.37.2`审查相关 CLI 变更；模型可用性、版本和配额仍取决于区域和订阅。 `azd deploy --timeout <seconds>` 控制服务部署时段，而不保证代理会激活。请参阅 [当前发行说明和 AI 迁移指南](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

> **模型更新 (2026-12-10):** 以下示例使用经目录验证的 GA 模型，
> 而非现在标记为 `Legacy`的 GPT-4.1 版本。请在 <strong>和</strong> SKU/配额后再进行
> 每次部署；排除旧版、已弃用和已退役的版本。完整的
> 无密码项目和当前 v1 客户端示例，请使用
> [本地聊天示例](../../examples/azure-openai-chat/README.md).

## 目录

- [模型选择策略](#model-selection-strategy)
- [AI 模型的 AZD 配置](#azd-configuration-for-ai-models)
- [部署模式](#deployment-patterns)
- [模型管理](#model-management)
- [生产环境注意事项](#production-considerations)
- [监控和可观测性](#monitoring-and-observability)

## 模型选择策略

### Microsoft Foundry 中的 Azure OpenAI 模型

根据使用场景选择合适的模型：

在 Bicep 中声明模型部署 (如下所示)，而不要放在任意的 `services.*.config.AZURE_OPENAI_MODELS` 设置中。AZD 不会将此类设置解释为模型资源列表。服务的 `project` 指向应用程序源代码，而不是其 `infra/` 目录。

这些示例使用 `gpt-5.4-mini` 版本 **`2026-03-17`**, `gpt-6.1-sol` 版本
**`2026-09-29`**, 和嵌入模型版本 **`1`**. 在审查时，它们在美国东部 2 区列为
`GenerallyAvailable` 。在预配之前，请确认每个确切的模型版本
以及部署 SKU 是否适用于你的区域/帐户。

### 模型容量规划

| 模型类型 | 使用场景 | 示例性令牌需求 | 成本注意事项 |
|------------|----------|---------------------|-------------------|
| gpt-5.4-mini | 聊天、问答 | 10,000-50,000 TPM | 根据你的工作负载对成本和质量进行基准测试 |
| gpt-6.1-sol | 复杂任务 | 20,000-100,000 TPM | 评估质量提升是否值得相应的令牌成本 |
| text-embedding-3-large | 搜索、RAG | 30,000-120,000 TPM | 将数据摄取流量和查询流量都纳入考虑 |
| Whisper | 语音转文本 | 根据音频时长和请求限制进行规划 | 不要套用文本模型的 TPM 容量公式 |

TPM 表示每分钟令牌数。ARM `sku.capacity` 使用 **模型/特定于 SKU 的单位，**,
而不是原始 TPM。不要假设对于现代推理
模型，一个单位始终等于 1,000 TPM。请根据
[配额文档](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic).
核实每单位 TPM 和每单位 RPM。这些范围仅为示例性需求，并非容量规划建议。

## AI 模型的 AZD 配置

### Bicep 模板配置

通过 Bicep 模板创建模型部署：

```bicep
// infra/main.bicep
param openAiAccountName string
param location string = resourceGroup().location

@description('OpenAI model deployments')
param openAiModelDeployments array = [
  {
    name: 'gpt-5.4-mini'
    model: {
      format: 'OpenAI'
      name: 'gpt-5.4-mini'
      version: '2026-03-17'
    }
    sku: {
      name: 'GlobalStandard'
      capacity: 10
    }
  }
  {
    name: 'text-embedding-3-large'
    model: {
      format: 'OpenAI'
      name: 'text-embedding-3-large'
      version: '1'
    }
    sku: {
      name: 'Standard'
      capacity: 30
    }
  }
]

resource openAi 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: openAiAccountName
  location: location
  kind: 'OpenAI'
  properties: {
    customSubDomainName: openAiAccountName
    disableLocalAuth: true
    networkAcls: {
      defaultAction: 'Allow'
    }
    publicNetworkAccess: 'Enabled'
  }
  sku: {
    name: 'S0'
  }
}

@batchSize(1)
resource deployment 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = [for deployment in openAiModelDeployments: {
  parent: openAi
  name: deployment.name
  properties: {
    model: deployment.model
  }
  sku: deployment.sku
}]
```

这是一个资源组范围的 <strong>开发基础设施示例</strong>, ，并非完整的 AZD 应用程序模板。该帐户允许公共网络访问，并要求使用 Entra ID/RBAC 身份验证 (`Cognitive Services OpenAI User` 进行调用)。生产环境需要第 8 章所述的专用终结点、DNS 和应用程序连接。AZD 还需要主模板/参数映射和应用程序托管资源；完整部署请使用可运行的示例。

### 环境变量

配置应用程序环境：

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-5.4-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

这些是应用程序自定义的名称；请将它们接入主机配置。下面健康检查使用的 Azure OpenAI v1 终结点不需要带日期的 `api-version` 查询参数；旧版 `AzureOpenAI` 客户端则需要，因此请遵循应用程序所使用的 API 代际。

## 部署模式

### 模式 1：单区域部署

```yaml
# azure.yaml - Single region
services:
  ai-app:
    project: ./src
    host: containerapp
    env:
      AZURE_OPENAI_ENDPOINT: ${AZURE_OPENAI_ENDPOINT}
      AZURE_OPENAI_CHAT_DEPLOYMENT: gpt-5.4-mini
```

适用于：
- 开发和测试
- 面向单一市场的应用程序
- 成本优化

### 模式 2：多区域部署

```bicep
// Illustrative fragment: extend the complete account declaration above.
// Each region must support the selected model/SKU and have quota.
param regions array = ['eastus2', 'westus2', 'francecentral']

resource openAiMultiRegion 'Microsoft.CognitiveServices/accounts@2023-05-01' = [for region in regions: {
  name: '${openAiAccountName}-${region}'
  location: region
  // ... configuration
}]
```

省略的帐户属性/必须提供 SKU；按当前写法，此片段无法部署。请在每个帐户中部署模型，并单独实现路由、/故障转移和数据驻留控制。

适用于：
- 全球化应用程序
- 高可用性要求
- 负载分配

### 模式 3：混合部署

将 Microsoft Foundry 模型与其他 AI 服务结合使用：

以下片段假设名称和 `location` 由包含它们的模板提供。

```bicep
// Hybrid AI services
resource cognitiveServices 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: cognitiveServicesName
  location: location
  kind: 'CognitiveServices'
  properties: {
    customSubDomainName: cognitiveServicesName
  }
  sku: {
    name: 'S0'
  }
}

resource documentIntelligence 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: documentIntelligenceName
  location: location
  kind: 'FormRecognizer'
  properties: {
    customSubDomainName: documentIntelligenceName
  }
  sku: {
    name: 'S0'
  }
}
```

## 模型管理

### 版本控制

在应用程序配置或 IaC 中跟踪模型版本。此 JSON 是一个 <strong>应用程序自定义示例</strong>, ，并非 AZD 内置的模型架构；必须显式实现和部署回退机制：

```json
{
  "models": {
    "chat": {
      "name": "gpt-5.4-mini",
      "version": "2026-03-17",
      "fallback": "gpt-6.1-sol"
    },
    "embedding": {
      "name": "text-embedding-3-large",
      "version": "1"
    }
  }
}
```

### 模型更新

使用 AZD 钩子进行只读可用性检查，然后更新 IaC 并进行预配：

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-5.4-mini' && lifecycleStatus=='GenerallyAvailable']"

```

运行 `azd up` <strong>在钩子之外</strong> 以应用已更改的模型基础设施并部署代码。切勿在 `azd deploy` 钩子中调用 `predeploy` ：这会递归触发同一个钩子。 `azd deploy --timeout 1800` 会延长应用程序部署超时时间；它不会更新 Bicep 资源。

### A/B 测试

以下示例资源选择部署名称和容量；它会创建 <strong>一个</strong> 部署，而不是 A/B 测试。要进行实际实验，请预配两个不同的部署资源，将受控比例的请求路由到各个部署，并比较质量、延迟和成本。它假设使用 `openAi` 帐户示例中的

```bicep
param enableABTesting bool = false

resource chatDeployment 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAi
  name: 'gpt-5.4-mini-${enableABTesting ? 'v1' : 'prod'}'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'gpt-5.4-mini'
      version: '2026-03-17'
    }
  }
  sku: {
    name: 'GlobalStandard'
    capacity: enableABTesting ? 5 : 10
  }
}
```

## 生产环境注意事项

### 容量规划

根据使用模式计算所需容量：

```python
# Capacity calculation example
import math
def calculate_required_capacity(
    requests_per_minute: int,
    avg_prompt_tokens: int,
    avg_completion_tokens: int,
    safety_margin: float = 0.2
) -> int:
    """Calculate required TPM capacity."""
    total_tokens_per_request = avg_prompt_tokens + avg_completion_tokens
    total_tpm = requests_per_minute * total_tokens_per_request
    return math.ceil(total_tpm * (1 + safety_margin))

# Example usage
required_capacity = calculate_required_capacity(
    requests_per_minute=10,
    avg_prompt_tokens=500,
    avg_completion_tokens=200,
    safety_margin=0.3
)
print(f"Required capacity: {required_capacity} TPM")
```

预期输出： `Required capacity: 9100 TPM`。除以所选模型/SKU 的
文档所述每单位 TPM，向上取整，并核实 RPM 和服务速率限制估算，
包括请求的输出预算。此估算不能保证不会发生限流。

### 自动缩放配置

为 Container Apps 配置自动缩放：

**部分资源。:** 将这些 `template.scale` 设置合并到包含位置、托管环境、容器映像、资源和入口的完整 Container App 中。扩展副本不会增加模型配额。

```bicep
resource containerApp 'Microsoft.App/containerApps@2024-03-01' = {
  name: containerAppName
  properties: {
    template: {
      scale: {
        minReplicas: 1
        maxReplicas: 10
        rules: [
          {
            name: 'http-rule'
            http: {
              metadata: {
                concurrentRequests: '10'
              }
            }
          }
          {
            name: 'cpu-rule'
            custom: {
              type: 'cpu'
              metadata: {
                type: 'Utilization'
                value: '70'
              }
            }
          }
        ]
      }
    }
  }
}
```

### 成本优化

实施成本控制：

**示例预算资源。:** 将 `budgetStartDate` 定义为当前月份 UTC 时间的第一天 (，例如 `2026-11-01T00:00:00Z` 本次审查所用的值)，并替换联系人地址。开始日期必须符合服务当前的日期限制。预算会根据延迟的计费数据发出警报；不会停止支出。

```bicep
param budgetStartDate string

@description('Enable cost management alerts')
param enableCostAlerts bool = true

resource budgetAlert 'Microsoft.Consumption/budgets@2024-08-01' = if (enableCostAlerts) {
  name: 'ai-budget-alert'
  properties: {
    timePeriod: {
      startDate: budgetStartDate
    }
    timeGrain: 'Monthly'
    amount: 1000
    category: 'Cost'
    notifications: {
      Actual_GreaterThan_80_Percent: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 80
        contactEmails: [
          'admin@yourcompany.com'
        ]
      }
    }
  }
}
```

## 监控和可观测性

### Application Insights 集成

为 AI 工作负载配置监控：

```bicep
resource applicationInsights 'Microsoft.Insights/components@2020-02-02' = {
  name: applicationInsightsName
  location: location
  kind: 'web'
  properties: {
    Application_Type: 'web'
    WorkspaceResourceId: logAnalyticsWorkspace.id
  }
}

```

此资源片段假设已存在 `applicationInsightsName`, `location`，以及一个现有的 `logAnalyticsWorkspace`。它会预配监控，但不会为应用添加检测功能或创建自定义指标。

### 自定义指标

跟踪 AI 专属指标：

使用受支持的 [Azure Monitor OpenTelemetry 分发包](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)，而非旧版 `applicationinsights` Python SDK。安装 `azure-monitor-opentelemetry`，配置 `APPLICATIONINSIGHTS_CONNECTION_STRING`，并在启动时初始化一次：

```python
from azure.monitor.opentelemetry import configure_azure_monitor
from opentelemetry import trace

configure_azure_monitor()
tracer = trace.get_tracer(__name__)

def record_request(model: str, tokens: int, latency_ms: int, success: bool):
    with tracer.start_as_current_span("AI_Model_Request") as span:
        span.set_attribute("ai.model", model)
        span.set_attribute("ai.tokens", tokens)
        span.set_attribute("ai.latency_ms", latency_ms)
        span.set_attribute("ai.success", success)
```

此示例演示的是属性发出，而非实际的模型调用检测。请将实际请求封装在 Span 中以测量其持续时间；在 Application Insights 中检查 `dependencies`/`traces` 。请勿发送提示、响应、密钥或包含敏感数据的原始异常消息。

### 运行状况检查

实施 AI 服务运行状况监控：

安装 `fastapi`, `uvicorn`, `httpx`和 `azure-identity`。设置终结点/为上文中的部署变量，并授予调用方 `Cognitive Services OpenAI User`。此 <strong>就绪探测</strong> 使用带 Entra ID 的 Azure OpenAI v1 数据平面；它会发起一个计费的模型调用。将其保存为 `uvicorn health:app` 后运行 `health.py`。使用单独的轻量级存活检查，对就绪结果进行速率限制和/缓存；未设置访问控制时，请勿公开此路由。

```python
# health.py
import os
from fastapi import FastAPI, HTTPException
import httpx
from azure.identity.aio import DefaultAzureCredential

app = FastAPI()

@app.get("/health/ai-models")
async def check_ai_models():
    """Check AI model availability."""
    try:
        async with DefaultAzureCredential() as credential:
            token = await credential.get_token("https://ai.azure.com/.default")
        endpoint = os.environ["AZURE_OPENAI_ENDPOINT"].rstrip("/")
        async with httpx.AsyncClient(timeout=20.0) as client:
            response = await client.post(
                f"{endpoint}/openai/v1/chat/completions",
                headers={"Authorization": f"Bearer {token.token}"},
                json={
                    "model": os.environ["AZURE_OPENAI_CHAT_DEPLOYMENT"],
                    "messages": [{"role": "user", "content": "Reply OK."}],
                    "max_completion_tokens": 4096,
                },
            )
        response.raise_for_status()
        body = response.json()
        choices = body.get("choices", [])
        if not choices or choices[0].get("finish_reason") != "stop" or not choices[0].get("message", {}).get("content"):
            raise RuntimeError("Model did not complete a text response")
        return {"status": "healthy"}
    except Exception:
        # Record sanitized internal diagnostics, not service responses/tokens.
        raise HTTPException(status_code=503, detail="AI readiness check failed") from None
```

预期结果： `GET /health/ai-models` 在已配置的聊天部署可用时返回 `200 {"status":"healthy"}` ，否则返回 `503` ，且不会泄露上游详细信息。列出部署是管理平面操作，不是有效的数据平面运行状况探测。

## 后续步骤

1. **查看 [Microsoft Foundry 集成指南](microsoft-foundry-integration.md)** 了解服务集成模式
2. **完成 [AI Workshop Lab](ai-workshop-lab.md)** 获取实践经验
3. **实施 [生产环境 AI 实践](../chapter-08-production/production-ai-practices.md)** 用于企业部署
4. **浏览 [AI 故障排除指南](../chapter-07-troubleshooting/ai-troubleshooting.md)** 了解常见问题

## 资源

- [Microsoft Foundry 模型可用性](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Azure Developer CLI 文档](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Container Apps 缩放](https://learn.microsoft.com/azure/container-apps/scale-app)
- [AI 模型成本优化](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**章节导航:**
- **📚 课程主页**: [AZD 初学者指南](../../README.md)
- **📖 当前章节**: 第 2 章 - AI 优先开发
- **⬅️ 上一章**: [AI 代理](agents.md)
- **➡️ 下一章**: [AI Workshop Lab](ai-workshop-lab.md)
- **🚀 下一章**: [第 3 章：配置](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->