# 使用 AZD 的生产级 AI 工作负载最佳实践

**章节导航:**
- **📚 课程主页**: [AZD 初学者指南](../../README.md)
- **📖 当前章节**: 第 8 章 - 生产与企业级模式
- **⬅️ 上一章**: [第 7 章：故障排除](../chapter-07-troubleshooting/debugging.md)
- **⬅️ 另请参阅**: [AI Workshop Lab](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 课程完成**: [AZD 初学者指南](../../README.md)

## 概述

本指南介绍使用 Azure Developer CLI (AZD)构建生产级 AI 设计模式。这是一份设计参考，不是可部署的应用程序，也不代表已通过生产认证。

**示例范围:** 除非明确说明是完整示例，否则 Bicep 片段假定参数和所引用的资源来自一个包含它们的模板。它们省略了主机映像/计划、标识、角色分配、DNS、输出以及其他必需的集成。YAML 服务路径和钩子/测试脚本只是示意文件，需要自行创建 <strong>自己的应用程序中</strong>; 它们并非本课程提供的内容。请以可运行的 AZD 示例为基础，编译完整的基础设施，并在隔离环境中测试后再用于生产。

## 要解决的关键挑战

常见的生产环境问题包括多服务部署、标识与机密管理、扩展、成本控制和监控。这里不声称这些问题的发生率经过测量。

## 生产级 AI 架构模式

### 模式 1：微服务 AI 架构

<strong>适用场景</strong>: 具有多种功能的复杂 AI 应用程序

```mermaid
graph TD
    Frontend[Web Frontend] --- Gateway[API Gateway] --- LB[Load Balancer]
    Gateway --> Chat[Chat Service]
    Gateway --> Image[Image Service]
    Gateway --> Text[Text Service]
    Chat --> OpenAI[Microsoft Foundry Models]
    Image --> Vision[Computer Vision]
    Text --> DocIntel[Document Intelligence]
```

**AZD 实现**:

```yaml
# azure.yaml
name: enterprise-ai-platform
services:
  web:
    project: ./web
    host: staticwebapp
  api-gateway:
    project: ./api-gateway
    host: containerapp
  chat-service:
    project: ./services/chat
    host: containerapp
  vision-service:
    project: ./services/vision
    host: containerapp
  text-service:
    project: ./services/text
    host: containerapp
```

### 模式 2：事件驱动的 AI 处理

<strong>适用场景</strong>: 批处理、文档分析、异步工作流

```bicep
// Event Hub for AI processing pipeline
resource eventHub 'Microsoft.EventHub/namespaces@2024-01-01' = {
  name: eventHubNamespaceName
  location: location
  sku: {
    name: 'Standard'
    tier: 'Standard'
    capacity: 1
  }
}

// Service Bus for reliable message processing
resource serviceBus 'Microsoft.ServiceBus/namespaces@2024-01-01' = {
  name: serviceBusNamespaceName
  location: location
  sku: {
    name: 'Premium'
    tier: 'Premium'
    capacity: 1
  }
}

// Function App for processing
resource functionApp 'Microsoft.Web/sites@2023-01-01' = {
  name: functionAppName
  location: location
  kind: 'functionapp,linux'
  properties: {
    siteConfig: {
      appSettings: [
        {
          name: 'FUNCTIONS_EXTENSION_VERSION'
          value: '~4'
        }
        {
          name: 'AZURE_OPENAI_ENDPOINT'
          value: '@Microsoft.KeyVault(VaultName=${keyVault.name};SecretName=openai-endpoint)'
        }
      ]
    }
  }
}
```

这只会创建命名空间片段，不会创建中心、队列、订阅或 Function 触发器。可运行的 Function 还需要托管计划、运行时/存储配置、关联的标识、RBAC 和网络访问权限。Key Vault 引用需要具有读取机密的权限；端点 URL 本身不是凭据。

## 了解 AI 代理的运行状况

传统 Web 应用出故障时，症状通常很熟悉：页面无法加载、API 返回错误，或部署失败。AI 应用可能以这些相同的方式出故障，但也可能出现更隐蔽的异常行为，不会产生明显的错误消息。

本节将帮助你建立监控 AI 工作负载的思维模型，以便在出现异常时知道该从哪里着手。

### 代理运行状况与传统应用运行状况的区别

传统应用也可能出现不易察觉的正确性问题。除了常见的可用性和正确性问题外，AI 代理还存在响应质量不确定的问题。可以从两个层面看待代理运行状况：

| 层面 | 监控内容 | 查看位置 |
|-------|--------------|---------------|
| <strong>基础设施运行状况</strong> | 服务是否正在运行？资源是否已预配？端点是否可访问？ | `azd monitor`，Azure Portal 资源运行状况、容器/应用日志 |
| <strong>行为运行状况</strong> | 代理的响应是否准确？响应是否及时？模型调用是否正确？ | Application Insights 跟踪、模型调用延迟指标、响应质量日志 |

基础设施运行状况很熟悉——所有 azd 应用都是如此。行为运行状况则是 AI 工作负载带来的新层面。

### AI 应用表现异常时该从哪里着手

如果 AI 应用没有产生预期结果，可以参考以下概念性检查清单：

1. **从基础检查开始.** 应用是否正在运行？能否访问其依赖项？像检查任何应用一样，检查 `azd monitor` 和资源运行状况。
2. **检查模型连接.** 应用是否成功调用了 AI 模型？模型调用失败或超时是 AI 应用问题最常见的原因，会显示在应用日志中。
3. **安全地检查输入和依据.** 错误答案可能源于检索、指令、模型局限性或工具执行。请使用受访问控制且经过脱敏的诊断数据；不要启用不加区分的提示词/和响应日志记录功能用于生产环境。
4. **检查响应延迟.** AI 模型调用比一般 API 调用更慢。如果应用感觉迟缓，请检查模型响应时间是否增加——这可能表明出现了限流、容量限制或区域级拥塞。
5. **留意成本信号.** 令牌使用量或 API 调用量意外激增，可能表明存在循环、提示词配置错误或重试过多。

你不必马上掌握可观测性工具。关键是要知道 AI 应用多了一个需要监控的行为层面，而 azd 内置的监控功能 (`azd monitor`) 可以作为排查这两个层面的起点。

---

## 安全最佳实践

### 1. 零信任安全模型

<strong>实施策略</strong>:
- 服务间通信必须经过身份验证
- 所有 API 调用都使用托管标识
- 通过专用端点隔离网络
- 遵循最小特权原则的访问控制

```bicep
// Managed Identity for each service
resource chatServiceIdentity 'Microsoft.ManagedIdentity/userAssignedIdentities@2023-01-31' = {
  name: 'chat-service-identity'
  location: location
}

// Role assignments with minimal permissions
resource openAIUserRole 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  scope: openAIAccount
  name: guid(openAIAccount.id, chatServiceIdentity.id, '5e0bd9bd-7b93-4f28-af87-19fc36ad61bd')
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '5e0bd9bd-7b93-4f28-af87-19fc36ad61bd')
    principalId: chatServiceIdentity.properties.principalId
    principalType: 'ServicePrincipal'
  }
}
```

### 2. 安全的机密管理

**Key Vault 集成模式**:

```bicep
// Key Vault with proper access policies
resource keyVault 'Microsoft.KeyVault/vaults@2023-02-01' = {
  name: keyVaultName
  location: location
  properties: {
    tenantId: tenant().tenantId
    sku: {
      family: 'A'
      name: 'standard' // Premium is needed for HSM-backed keys, not ordinary secrets
    }
    enableRbacAuthorization: true  // Use RBAC instead of access policies
    enablePurgeProtection: true    // Prevent accidental deletion
    enableSoftDelete: true
    softDeleteRetentionInDays: 90
  }
}

// Optional legacy key-auth alternative; omit when using Entra ID.
resource openAIKeySecret 'Microsoft.KeyVault/vaults/secrets@2023-02-01' = {
  parent: keyVault
  name: 'openai-api-key'
  properties: {
    value: openAIAccount.listKeys().key1
    attributes: {
      enabled: true
    }
  }
}
```

分配运行时标识 `Key Vault Secrets User` 并在适当的范围内将其关联到主机； `enableRbacAuthorization` 本身不会授予任何访问权限。优先使用 OpenAI 托管标识身份验证，并配合 `disableLocalAuth: true`。可选的密钥机密仅适用于有意启用密钥的账户，预配主体也需要具有写入机密的权限。

### 3. 网络安全

<strong>专用端点配置</strong>:

```bicep
// Virtual Network for AI services
resource virtualNetwork 'Microsoft.Network/virtualNetworks@2023-04-01' = {
  name: vnetName
  location: location
  properties: {
    addressSpace: {
      addressPrefixes: ['10.0.0.0/16']
    }
    subnets: [
      {
        name: 'ai-services-subnet'
        properties: {
          addressPrefix: '10.0.1.0/24'
          privateEndpointNetworkPolicies: 'Disabled'
        }
      }
      {
        name: 'app-services-subnet'
        properties: {
          addressPrefix: '10.0.2.0/24'
          delegations: [
            {
              name: 'Microsoft.Web/serverFarms'
              properties: {
                serviceName: 'Microsoft.Web/serverFarms'
              }
            }
          ]
        }
      }
    ]
  }
}

// Private endpoints for all AI services
resource openAIPrivateEndpoint 'Microsoft.Network/privateEndpoints@2023-04-01' = {
  name: '${openAIAccountName}-pe'
  location: location
  properties: {
    subnet: {
      id: virtualNetwork.properties.subnets[0].id
    }
    privateLinkServiceConnections: [
      {
        name: 'openai-connection'
        properties: {
          privateLinkServiceId: openAIAccount.id
          groupIds: ['account']
        }
      }
    ]
  }
}
```

专用端点还需要专用 DNS 区域组/VNet 链接和应用程序 VNet 集成。它们不会自动阻止公共访问：验证专用连接和部署访问后，明确禁用 AI 账户的公共网络访问。

## 性能与扩展

### 1. 自动缩放策略

**Container Apps 自动缩放**:

```bicep
resource containerApp 'Microsoft.App/containerApps@2023-05-01' = {
  name: containerAppName
  location: location
  properties: {
    configuration: {
      ingress: {
        external: true
        targetPort: 8000
        transport: 'http'
      }
    }
    template: {
      scale: {
        minReplicas: 2  // Always have 2 instances minimum
        maxReplicas: 50 // Scale up to 50 for high load
        rules: [
          {
            name: 'http-scaling'
            http: {
              metadata: {
                concurrentRequests: '20'  // Scale when >20 concurrent requests
              }
            }
          }
          {
            name: 'cpu-scaling'
            custom: {
              type: 'cpu'
              metadata: {
                type: 'Utilization'
                value: '70'  // Scale when CPU >70%
              }
            }
          }
        ]
      }
    }
  }
}
```

### 2. 缓存策略

**用于 AI 响应的 Redis 缓存**:

```bicep
// Legacy Azure Cache for Redis example (not recommended for new deployments)
resource redisCache 'Microsoft.Cache/redis@2023-04-01' = {
  name: redisCacheName
  location: location
  properties: {
    sku: {
      name: 'Premium'
      family: 'P'
      capacity: 1
    }
    enableNonSslPort: false
    minimumTlsVersion: '1.2'
    redisConfiguration: {
      'maxmemory-policy': 'allkeys-lru'
    }
    // Sharding distributes data; replication/failover provides availability.
    shardCount: 2
  }
}

// Cache configuration in application
var cacheConnectionString = '${redisCache.properties.hostName}:6380,password=${redisCache.listKeys().primaryKey},ssl=True,abortConnect=False'
```

Azure Cache for Redis Basic/Standard/Premium 正处于 [退役阶段](https://learn.microsoft.com/azure/azure-cache-for-redis/retirement-faq)。新设计请使用 Azure Managed Redis 及其文档规定的 SKU、标识和 TLS 配置，而不要将这个旧资源照搬到新的生产系统中。连接字符串所在行只是无效占位符，并非凭据。缓存键应按授权、模型/指令和检索版本进行分区，并设置过期时间；仅按查询共享缓存可能会暴露其他用户的数据。

### 3. 负载均衡与流量管理

**带有 WAF 的 Application Gateway**:

```bicep
// Application Gateway with Web Application Firewall
resource applicationGateway 'Microsoft.Network/applicationGateways@2023-04-01' = {
  name: appGatewayName
  location: location
  properties: {
    sku: {
      name: 'WAF_v2'
      tier: 'WAF_v2'
      capacity: 2
    }
    webApplicationFirewallConfiguration: {
      enabled: true
      firewallMode: 'Prevention'
      ruleSetType: 'OWASP'
      ruleSetVersion: '3.2'
    }
    // Backend pools for AI services
    backendAddressPools: [
      {
        name: 'ai-services-pool'
        properties: {
          backendAddresses: [
            {
              fqdn: '${containerApp.properties.configuration.ingress.fqdn}'
            }
          ]
        }
      }
    ]
  }
}
```

这是不完整的网关资源：实际部署还需要网关子网/IP 配置、前端 IP 和端口、TLS 侦听器/证书、后端 HTTP 设置/探测、路由规则和优先级，以及经过审核的 WAF 策略。TLS 主机名/SNI 和身份验证必须与 Container App 后端匹配。

## 💰 成本优化

### 1. 资源规格调整

<strong>特定环境的配置</strong>:

这些名称是 <strong>示意性的自定义模板输入</strong>, 并非 AZD 自动设置。请先将每项映射到 `infra/main.parameters.json`/Bicep 和主机配置中。例如，RAG 示例使用 `AZURE_SEARCH_SERVICE_SKU` 和 `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY`，而不是下面的通用名称。为 Container Apps 内存指定受支持的单位，例如 `1Gi` 在实际资源中。使用 `azd up` 或 `azd provision`; `azd deploy` 单独执行并不会应用 Bicep 更改。

```bash
# Development environment
azd env new development
azd env set AZURE_OPENAI_SKU "S0"
azd env set AZURE_OPENAI_CAPACITY 10
azd env set AZURE_SEARCH_SKU "basic"
azd env set CONTAINER_CPU 0.5
azd env set CONTAINER_MEMORY 1.0

# Production environment  
azd env new production
azd env set AZURE_OPENAI_SKU "S0"
azd env set AZURE_OPENAI_CAPACITY 100
azd env set AZURE_SEARCH_SKU "standard"
azd env set CONTAINER_CPU 2.0
azd env set CONTAINER_MEMORY 4.0
```

### 2. 成本监控与预算

```bicep
// Supply the first day of the current UTC month, e.g. 2026-11-01T00:00:00Z.
param budgetStartDate string

// Cost management and budgets
resource budget 'Microsoft.Consumption/budgets@2024-08-01' = {
  name: 'ai-workload-budget'
  properties: {
    timePeriod: {
      startDate: budgetStartDate
    }
    timeGrain: 'Monthly'
    amount: 2000  // In the billing currency, not necessarily USD
    category: 'Cost'
    notifications: {
      warning: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 80
        contactEmails: [
          'finance@company.com'
          'engineering@company.com'
        ]
        contactRoles: [
          'Owner'
          'Contributor'
        ]
      }
      critical: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 95
        contactEmails: [
          'cto@company.com'
        ]
      }
    }
  }
}
```

替换示例收件人并检查范围/权限。预算警报使用延迟的计费数据，不能强制执行支出上限。

### 3. 令牌使用优化

**OpenAI 成本管理**:

这只是用于 UI 预览的基于字符数的启发式方法， <strong>并非</strong> 模型令牌限制验证器。生产代码必须使用适用于已部署模型的分词器，并将系统指令、工具架构、历史记录和输出预算纳入计算。对于超出大小限制的用户消息，应予以拒绝，而不是静默截断。

```typescript
// Application-level token optimization
class TokenOptimizer {
  private readonly maxTokens = 4000;
  private readonly reserveTokens = 500;
  
  optimizePrompt(userInput: string, context: string): string {
    const availableTokens = this.maxTokens - this.reserveTokens;
    if (this.estimateTokens(userInput) + 8 >= availableTokens) {
      throw new Error("User input exceeds the illustrative prompt budget");
    }
    const estimatedTokens = this.estimateTokens(userInput + context) + 8;
    
    if (estimatedTokens > availableTokens) {
      // Truncate context, not user input
      context = this.truncateContext(context, Math.max(0, availableTokens - this.estimateTokens(userInput) - 8));
    }
    
    return `${context}\n\nUser: ${userInput}`;
  }
  
  private estimateTokens(text: string): number {
    // Rough estimation: 1 token ≈ 4 characters
    return Math.ceil(text.length / 4);
  }

  private truncateContext(text: string, estimatedBudget: number): string {
    return text.slice(0, Math.max(0, estimatedBudget) * 4);
  }
}
```

## 监控与可观测性

### 1. 全面的 Application Insights

```bicep
// Application Insights with advanced features
resource applicationInsights 'Microsoft.Insights/components@2020-02-02' = {
  name: applicationInsightsName
  location: location
  kind: 'web'
  properties: {
    Application_Type: 'web'
    WorkspaceResourceId: logAnalyticsWorkspace.id
    SamplingPercentage: 100  // Ingestion setting; review cost and SDK sampling separately
    DisableIpMasking: false  // Retain IP masking
  }
}

// Custom metrics for AI operations
resource aiMetricAlerts 'Microsoft.Insights/metricAlerts@2018-03-01' = {
  name: 'ai-high-error-rate'
  location: 'global'
  properties: {
    description: 'Alert when failed request count exceeds 10 in five minutes'
    severity: 2
    enabled: true
    scopes: [
      applicationInsights.id
    ]
    evaluationFrequency: 'PT1M'
    windowSize: 'PT5M'
    criteria: {
      'odata.type': 'Microsoft.Azure.Monitor.SingleResourceMultipleMetricCriteria'
      allOf: [
        {
          name: 'high-error-rate'
          metricName: 'requests/failed'
          operator: 'GreaterThan'
          threshold: 10
          timeAggregation: 'Count'
        }
      ]
    }
  }
}
```

### 2. AI 专项监控

**AI 指标自定义仪表板**:

```json
{
  "dashboard": {
    "name": "AI Application Monitoring",
    "tiles": [
      {
        "name": "OpenAI Request Volume",
        "query": "dependencies | where target contains 'openai' | summarize count() by bin(timestamp, 5m)"
      },
      {
        "name": "AI Response Latency",
        "query": "dependencies | where target contains 'openai' | summarize avg(duration) by bin(timestamp, 5m)"
      },
      {
        "name": "Token Usage",
        "query": "customMetrics | where name == 'openai_tokens_used' | summarize sum(value) by bin(timestamp, 1h)"
      },
      {
        "name": "Cost per Hour",
        "query": "customMetrics | where name == 'openai_cost' | summarize sum(value) by bin(timestamp, 1h)"
      }
    ]
  }
}
```

此 JSON 是应用程序自定义的示意结构，不是可导入的 Azure 门户仪表板架构。令牌/成本查询要求应用发出完全匹配的自定义指标；AZD 不会创建这些指标。请根据实际模型端点调整依赖项筛选条件/跨度名称。

### 3. 运行状况检查与正常运行时间监控

```bicep
// Application Insights availability tests
resource availabilityTest 'Microsoft.Insights/webtests@2022-06-15' = {
  name: 'ai-app-availability-test'
  location: location
  tags: {
    'hidden-link:${applicationInsights.id}': 'Resource'
  }
  properties: {
    SyntheticMonitorId: 'ai-app-availability-test'
    Name: 'AI Application Availability Test'
    Description: 'Tests AI application endpoints'
    Enabled: true
    Frequency: 300  // 5 minutes
    Timeout: 120    // 2 minutes
    Kind: 'standard'
    Locations: [
      {
        Id: 'us-east-2-azr'
      }
      {
        Id: 'us-west-2-azr'
      }
    ]
    Request: {
      RequestUrl: 'https://${webApp.properties.defaultHostName}/health'
      HttpVerb: 'GET'
      FollowRedirects: true
      ParseDependentRequests: false
    }
    ValidationRules: {
      ExpectedHttpStatusCode: 200
      SSLCheck: true
      SSLCertRemainingLifetimeCheck: 7
    }
  }
}
```

## 灾难恢复与高可用性

前面的测试假设已有 App Service `webApp` 和 Application Insights 资源。标准可用性测试会产生费用，并且要求端点可访问；仅限专用访问的应用需要采用合适的专用监控方案。URL ping 测试已弃用；请改用 [标准可用性测试](https://learn.microsoft.com/azure/azure-monitor/app/availability).

### 1. 多区域部署

```yaml
# azure.yaml - Multi-region configuration
name: ai-app-multiregion
services:
  api-primary:
    project: ./api
    host: containerapp
    env:
      AZURE_REGION: eastus
  api-secondary:
    project: ./api
    host: containerapp
    env:
      AZURE_REGION: westus2
```

```bicep
// Separate App Service topology, not the Container Apps declarations above
resource trafficManager 'Microsoft.Network/trafficManagerProfiles@2022-04-01' = {
  name: trafficManagerProfileName
  location: 'global'
  properties: {
    profileStatus: 'Enabled'
    trafficRoutingMethod: 'Priority'
    dnsConfig: {
      relativeName: trafficManagerProfileName
      ttl: 30
    }
    monitorConfig: {
      protocol: 'HTTPS'
      port: 443
      path: '/health'
      intervalInSeconds: 30
      toleratedNumberOfFailures: 3
      timeoutInSeconds: 10
    }
    endpoints: [
      {
        name: 'primary-endpoint'
        type: 'Microsoft.Network/trafficManagerProfiles/azureEndpoints'
        properties: {
          targetResourceId: primaryAppService.id
          endpointStatus: 'Enabled'
          priority: 1
        }
      }
      {
        name: 'secondary-endpoint'
        type: 'Microsoft.Network/trafficManagerProfiles/azureEndpoints'
        properties: {
          targetResourceId: secondaryAppService.id
          endpointStatus: 'Enabled'
          priority: 2
        }
      }
    ]
  }
}
```

环境变量不会选择资源位置。IaC 必须预配不同区域的主机，并使用 `resourceName` 或 `azd-service-name` 标记绑定每项服务。Traffic Manager 示例属于 **独立的 App Service 拓扑** (`primaryAppService`/`secondaryAppService`)，并非用于路由 Container Apps 声明。Container Apps 需要配置适当的外部端点/front door、TLS/自定义域路由和运行状况探测。

### 2. 数据备份与恢复

```bicep
// Backup configuration for critical data
resource backupVault 'Microsoft.DataProtection/backupVaults@2023-05-01' = {
  name: backupVaultName
  location: location
  identity: {
    type: 'SystemAssigned'
  }
  properties: {
    storageSettings: [
      {
        datastoreType: 'VaultStore'
        type: 'LocallyRedundant'
      }
    ]
  }
}

```

仅有保管库并不会备份任何内容。请使用 <strong>适用于特定工作负载且受支持的策略和备份实例</strong>, 源权限、保留期限和还原测试，并参照 [Azure Backup 支持矩阵](https://learn.microsoft.com/azure/backup/backup-support-matrix)。Azure 托管 OpenAI 模型部署没有通用的 Azure Backup 策略。请将基础设施/和模型部署定义保存在源代码管理中；使用各个后端服务支持的备份/和导出功能保护上传的文档、应用程序数据和微调构件。明确定义并测试 RPO/和 RTO。

## DevOps 与 CI/CD 集成

### 1. GitHub Actions 工作流

```yaml
# .github/workflows/deploy-ai-app.yml
name: Deploy AI Application

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Setup Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'
          
      - name: Install dependencies
        run: |
          pip install -r requirements.txt
          pip install pytest
          
      - name: Run tests
        run: pytest tests/
        
      - name: AI Safety Tests
        run: |
          python scripts/test_ai_safety.py
          python scripts/validate_prompts.py

```

这是工作流中的 <strong>仅用于测试的部分</strong> ，并假定你已创建 `requirements.txt`, `tests/`以及两个安全检查脚本。添加经过身份验证的 OIDC 预配/部署作业，参考 [CI/CD 流水线配置](#cicd-pipeline-configuration)，并配置 `needs: test`、受信任的推送/手动触发器和受保护的 GitHub 环境。不要使用云凭据部署不受信任的拉取请求代码。全新运行器没有选定的本地 AZD 环境；请提供环境/订阅/和位置输入，并使用 `azd auth login`，而不只是 `azure/login`.

### 2. 基础设施验证

```bash
# scripts/validate_infrastructure.sh
#!/bin/bash
set -euo pipefail

echo "Validating AI infrastructure deployment..."

# Requires Azure CLI login and the resource group selected explicitly.
: "${AZURE_RESOURCE_GROUP:?Set AZURE_RESOURCE_GROUP}"
: "${AZURE_OPENAI_NAME:?Set AZURE_OPENAI_NAME}"
: "${AZURE_OPENAI_CHAT_DEPLOYMENT:?Set the actual deployment name}"

# A successful empty list is not proof that resources exist.
types=("Microsoft.CognitiveServices/accounts" "Microsoft.Search/searchServices"
       "Microsoft.Storage/storageAccounts" "Microsoft.KeyVault/vaults")
for resource_type in "${types[@]}"; do
    count=$(az resource list --resource-group "$AZURE_RESOURCE_GROUP" \
        --resource-type "$resource_type" --query "length(@)" -o tsv)
    if [[ "$count" -lt 1 ]]; then
        echo "ERROR: No $resource_type found in $AZURE_RESOURCE_GROUP"
        exit 1
    fi
done

# Validate OpenAI model deployments
echo "Validating OpenAI model deployments..."
state=$(az cognitiveservices account deployment show \
  --name "$AZURE_OPENAI_NAME" --resource-group "$AZURE_RESOURCE_GROUP" \
  --deployment-name "$AZURE_OPENAI_CHAT_DEPLOYMENT" \
  --query "properties.provisioningState" -o tsv)
if [[ "$state" != "Succeeded" ]]; then
    echo "ERROR: Required model deployment is not provisioned successfully"
    exit 1
fi

echo "Infrastructure validation completed successfully!"
```

预期结果：仅当所有预期类型都存在且指定的模型部署已完成预配时，才会以零退出代码结束并显示完成消息。这会检查资源清单/预配状态， <strong>而不是</strong> 资源运行状况、确切拓扑、RBAC、网络可达性或模型行为。请根据架构调整预期类型，然后单独执行经过身份验证的应用就绪性测试。

## 生产就绪清单

### 安全性 ✅
- [ ] 所有服务都使用托管标识
- [ ] 机密存储在 Key Vault 中
- [ ] 已配置专用端点
- [ ] 已实施网络安全组
- [ ] 遵循最小特权原则的 RBAC
- [ ] 已在公共端点启用 WAF

### 性能 ✅
- [ ] 已配置自动缩放
- [ ] 已实施缓存
- [ ] 已设置负载均衡
- [ ] 静态内容已配置 CDN
- [ ] 已配置数据库连接池
- [ ] 已优化令牌使用

### 监控 ✅
- [ ] 已配置 Application Insights
- [ ] 已定义自定义指标
- [ ] 已设置警报规则
- [ ] 已创建仪表板
- [ ] 已实施运行状况检查
- [ ] 日志保留策略

### 可靠性 ✅
- [ ] 多区域部署
- [ ] 备份与恢复计划
- [ ] 已实施断路器
- [ ] 已配置重试策略
- [ ] 优雅降级
- [ ] 运行状况检查端点

### 成本管理 ✅
- [ ] 已配置预算警报
- [ ] 已调整资源规格
- [ ] 开发/已应用测试折扣
- [ ] 已购买预留实例
- [ ] 成本监控仪表板
- [ ] 定期审查成本

### 合规性 ✅
- [ ] 满足数据驻留要求
- [ ] 已启用审计日志记录
- [ ] 已应用合规策略
- [ ] 已实施安全基线
- [ ] 定期进行安全评估
- [ ] 事件响应计划

## 性能基准

### 示例性生产目标

这些是需要协商并通过负载测试验证的示例 SLO，并非实测基准或保证。响应延迟取决于模型/输出长度；每月令牌支出取决于流量和价格，而不仅仅是令牌数量。

| 指标 | 目标 | 监控方式 |
|--------|--------|------------|
| <strong>响应时间</strong> | < 2 秒 | Application Insights |
| <strong>可用性</strong> | 99.9% | 正常运行时间监控 |
| <strong>错误率</strong> | < 0.1% | 应用日志 |
| <strong>模型支出</strong> | < $500/月 (示例预算) | 成本管理 |
| <strong>并发用户数</strong> | 1000+ | 1000+ |
| <strong>恢复时间</strong> | < 1 小时 | 灾难恢复测试 |

### 负载测试

以下是负载测试脚本的接口草图 <strong>必须实现</strong>; 本仓库不提供 `scripts/load_test.py`。请先在你选择的负载测试工具中定义请求负载、身份验证、有代表性的工作负载、百分位延迟/错误断言和支出上限，然后再运行：

```bash
# Load testing script for AI applications
python scripts/load_test.py \
  --endpoint https://your-ai-app.azurewebsites.net \
  --concurrent-users 100 \
  --duration 300 \
  --ramp-up 60
```

## 🤝 社区最佳实践

根据 Microsoft Foundry Discord 社区的反馈：

### 社区的首要建议：

1. **从小规模开始，逐步扩展**: 从基本 SKU 开始，根据实际使用情况扩展
2. <strong>监控一切</strong>: 从一开始就设置全面的监控
3. <strong>自动化安全</strong>: 使用基础设施即代码，确保安全配置一致
4. <strong>全面测试</strong>: 在流水线中加入 AI 专项测试
5. <strong>规划成本</strong>: 尽早监控令牌用量并设置预算警报

### 应避免的常见陷阱：

- ❌ 在代码中硬编码 API 密钥
- ❌ 未设置适当的监控
- ❌ 忽视成本优化
- ❌ 未测试故障场景
- ❌ 未进行运行状况检查就部署

## AZD AI CLI 命令和扩展

AZD 包含一系列不断增加的 AI 专用命令和扩展，可简化生产环境中的 AI 工作流。这些工具弥合了 AI 工作负载从本地开发到生产部署之间的差距。

> **Foundry GA 更新 (2026-11-09):** 此 `microsoft.foundry` 套件已达到 **1.0 / 正式发布** 日期为 [2026 年 11 月 5 日](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)。此工作流请使用 **`azd >= 1.37.0`** 。下文保留了早先对 `azd 1.37.2`、agents beta.23 和 evaluations beta.2 的审查，作为迁移历史记录，而非当前套件版本。这是文档/来源审查，并非实时部署验证，也不表示每个可选扩展、API 或预览功能都已正式发布。

### 面向 AI 的 AZD 扩展

AZD 使用扩展系统添加 AI 专用功能。使用以下命令安装和管理扩展：

```bash
# List all available extensions (including AI)
azd extension list

# Inspect installed versions
azd version
azd ext list --installed

# Install the GA Foundry bundle
azd ext install microsoft.foundry

# Install the separate Foundry evaluations extension
azd extension install azure.ai.evaluations

# Install the fine-tuning extension
azd extension install azure.ai.finetune

# Install the custom models extension
azd extension install azure.ai.models

# Upgrade the Foundry bundle
azd ext upgrade microsoft.foundry
```

**可用的 AI 扩展:**

| 扩展 | 用途 | 状态 |
|-----------|---------|--------|
| `microsoft.foundry` | 元包，用于安装下方七个核心扩展；自身不提供命令组 | GA 套件 1.0 |
| `azure.ai.agents` | `azd ai agent`：代理设置、本地执行和运维 | 已包含；独立版本控制 |
| `azure.ai.connections` | `azd ai connection`：项目连接 | 已包含；独立版本控制 |
| `azure.ai.inspector` | `azd ai inspector`：本地 Agent Inspector UI | 已包含；独立版本控制 |
| `azure.ai.projects` | `azd ai project`：项目资源和模型部署 | 已包含；独立版本控制 |
| `azure.ai.routines` | `azd ai routine`：计划和触发器 | 已包含；独立版本控制 |
| `azure.ai.skills` | `azd ai skill`：可复用的行为准则 | 已包含；独立版本控制 |
| `azure.ai.toolboxes` | `azd ai toolbox`：有版本控制的工具集合 | 已包含；独立版本控制 |
| `azure.ai.evaluations` | 评估数据集、评估器、评估组和运行 | 单独安装/版本 |
| `azure.ai.dataset` | 数据集注册和版本控制 | 单独安装/版本 |
| `azure.ai.finetune` | Foundry 模型微调 | 单独安装/版本 |
| `azure.ai.models` | Foundry 自定义模型 | 单独安装/版本 |

单独安装 `azure.ai.agents` 仍受支持，并会安装其依赖项；对于本课程的 GA 工作流，默认使用套件。套件达到 GA 并不意味着其组件的可选功能都已发布。请参阅 [扩展打包与验证](https://learn.microsoft.com/azure/foundry/agents/how-to/install-cli-foundry-extensions) 并在使用前查看已安装命令的帮助信息。

> 先升级核心 CLI，使用 `azd update` 或相应的 [安装/更新方法](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)，然后运行 `azd ext upgrade microsoft.foundry`。如有需要，请使用 `azd ext upgrade azure.ai.evaluations`单独更新已单独安装的 evaluations。核心中没有 `azd upgrade` 命令。在生产自动化中记录并审查独立版本控制的扩展；升级不会自动迁移旧配置。

### 近期发布变更和修复

| 版本 | 对本课程的影响 |
|---------|------------------------------|
| `microsoft.foundry` 1.0 GA (2026-11-05) | 默认使用七扩展套件，将代理/部署设置保存在 `azure.yaml`中，使用 Agent Inspector 进行本地测试，并上传代码以在远程 Foundry 中构建。单独安装 evaluations，并在 CI 运行器上重新安装所需扩展。 |
| `azd 1.37.0` | 新增稳定的部署预览 API，并修复扩展编辑时会改写无关 `azure.yaml` 设置的问题。 |
| `azd 1.37.1` | 修复扩展间 Ctrl+C 信号传播问题，并将取消超时与一般故障区分开来。/改进预配验证：无人值守运行中，严重警告默认 |
| `azd 1.37.2` | 为 <strong>否</strong>, ，未确认时将失败；取消操作会跳过预配后钩子。还修复了启用 Deployment Stacks 拒绝列表这一 alpha 功能时，环境值无法解析的问题。 |
| Agents `beta.22` | 将评估迁移至 `azd ai eval`，将优化改为 GA v1 API，要求使用复数形式的 `toolboxes`，并将托管运行框架、语音和长时间运行的预览功能设为独立选择加入项。修复了特定环境的模型选择和工具箱身份验证问题。 |
| Agents `beta.23` | 公开 `init --harness`；修复 A2A 0.3 答案输出、无效的 prompt-agent 路径/在基础设施层之间的模块、激活超时诊断，以及保留开发人员 RBAC 警告的问题。 |
| Evaluations `beta.2` | 要求评估配置使用 camelCase，新增静态/模拟对话编写和显式本地文件来源，并修复数据集身份/版本处理、质量门计数和运行失败诊断问题。 |

代理激活超时 <strong>并不</strong> 能证明部署失败：重试前请检查已尝试的版本及其状态。即使预配成功，开发人员 RBAC 警告仍可能存在；以该开发人员身份调用之前，请先解决缺失的访问权限。

上方的 beta 行描述的是早期修复和迁移界限，并不要求新项目固定使用这些版本。

来源： [Foundry GA 公告](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/), [AZD 发布记录](https://github.com/Azure/azure-dev/releases), [agents beta.23 发布说明](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.23), [agents beta.22 迁移说明](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.22)以及 [evaluations beta.2 发布说明](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-evaluations_1.0.0-beta.2).

**套件中的 `skills` 和 `connections` 扩展是什么？?**

这些扩展会随核心套件一起安装，但用途各不相同：

- **`azure.ai.skills`** — <strong>技能</strong> 为代理打包可复用的行为准则。可在多个代理间共享经过审查的指令，无需复制。技能本身不会实现工具，也不会授予数据访问权限；工具执行应使用工具箱和应用程序代码。
- **`azure.ai.connections`** — <strong>连接</strong> 是从 Foundry 项目到代理所需外部资源的托管链接，例如数据源 (（如 Azure AI Search）)、工具终结点或其他服务。连接集中管理 <em>代理访问数据的</em> 位置 <em>和</em> 方式，让凭据和终结点统一保存在受治理的位置，而不是散落在代码中。

部署第一个代理不需要配置套件中的每项功能。当多个代理需要共享行为准则时，可以使用技能；当它们需要共享外部资源时，可以使用连接。

### 使用 `azd ai agent init`

命令初始化代理项目 `azd ai agent init` 命令会搭建 Microsoft Foundry 代理项目的脚手架。如需一个可运行的代码部署示例（需要 Python 3.13+ 和当前版本的 uv），请参阅 [GA 托管代理教程](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)。以下命令则演示如何采用 <strong>你自己的</strong> 当前 `azure.yaml` 项目模板；本课程不提供所述的本地模板：

```bash
# Initialize a new agent project from a local project template
azd ai agent init --template ./templates/support-agent/azure.yaml

# Initialize and target a specific Foundry project
azd ai agent init --template ./templates/support-agent/azure.yaml --project-id <foundry-project-id>

# Adopt the template into a different directory
azd ai agent init --template ./templates/support-agent/azure.yaml --src ./agents/my-agent
```

**关键标志:**

| 标志 | 说明 |
|------|-------------|
| `-t, --template` | 指向 `azure.yaml` 项目文档的路径或受支持的 GitHub URI |
| `-p, --project-id` | 现有 Microsoft Foundry 项目的 ID，用于你的 azd 环境 |
| `-s, --src` | 生成的代理源代码目录；采用项目时则为目标目录 |
| `--deploy-mode code` | 上传源代码以进行 Foundry 远程构建，而不是构建本地容器 |
| `--model-deployment` | 初始化时复用一个已命名的现有模型部署 |
| `--kind` | 初始化一个 `hosted`, `prompt`，或预览 `prompt-voice` 代理 |
| `--harness` | 适用于 `--kind prompt`的可选执行运行框架；需要选择启用其预览功能 |
| `-e, --environment` | 要使用的 azd 环境 |

`--manifest`/`-m` 是 `--template`/`-t`的弃用别名；重命名标志不会将旧清单转换为当前项目文档。 `--host containerapp` 不是当前的 agent-init 标志。对于普通的 Container Apps 应用，请使用 `azd init --template` 并采用声明了 `host: containerapp`.

的模板。对于恰好只有一个 `azure.ai.project` 服务的现有项目， `azd ai agent add support-agent --file ./agents/support-agent.yaml` 会添加或更新直接代理定义，但不会进行预配或部署。运行时命令会拒绝旧版的隐式 `agent.yaml`/AgentManifest 和嵌套服务 `config:` 定义；请将它们迁移到当前的 `azure.ai.agent` 服务。如果 init 输出了一个 `cd` 后续步骤，请在执行 `azd up`之前先运行该步骤：init 不会更改 shell 当前目录。

<strong>生产环境提示</strong>: 使用 `--project-id` 直接连接到现有 Foundry 项目，从一开始就将代理代码与云资源关联起来。

#### 可选预览功能

默认情况下，托管运行框架、语音和长时间运行的调用分别处于禁用状态。请仅在 **shell/进程环境中**, 而非 `azd env set`:

| 功能 | 进程环境变量 |
|---------|------------------------------|
| 托管运行框架 (`init --kind prompt --harness ...`) | `AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` |
| 语音 (`init --kind prompt-voice`) | `AZD_ALPHA_ENABLE_AGENTS_VOICE=true` |
| 长时间运行的调用 | `AZD_ALPHA_ENABLE_AGENTS_LONG_RUNNING=true` |

例如，在运行相关命令前，可在 Bash 中使用 `export AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` ，或在 PowerShell 中使用 `$env:AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS = "true"` 。一个开关不会启用其他开关。所有预览开关和限制请参阅 [已发布的 agents README](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/README.md) 。

### 管理代理生命周期

套件中的 `azure.ai.agents` 扩展支持本地测试和已部署代理的运维。请单独安装 `azure.ai.evaluations` 以评估质量：

```bash
# Start the local agent and Agent Inspector (leave running)
azd ai agent run

# From a second terminal in the project directory
azd ai agent invoke --local "Explain how this agent is deployed."

# Invoke a deployed agent and view server response timing
# (total latency and time to first byte)
azd ai agent invoke

# Show the live endpoint configuration before changing it
azd ai agent endpoint show

# Download the deployed source of a code-based hosted agent
# (with SHA-256 verification)
azd ai agent code download

# Delete a hosted agent and all of its versions
# (--force terminates active sessions)
azd ai agent delete --force
```

**生命周期一览:**

| 阶段 | 命令 | 生产用途 |
|-------|---------|----------------|
| 本地测试 | `azd ai agent run`，然后 `azd ai agent invoke --local "Test prompt"` | 在部署前检查请求和响应；调用 Azure 模型仍会产生费用 |
| 部署 | `azd deploy` | 在代码模式下，于 Foundry 中远程构建上传的源代码 |
| 测试 | `azd ai agent invoke` | 在发布前验证响应并测量延迟 |
| 诊断 | `azd ai agent doctor`, `azd ai agent monitor --follow` | 检查设置/权限并流式查看代理日志 |
| 检查 | `azd ai agent endpoint show` | 审查终结点身份验证/配置；及早发现破坏性变更 |
| 测量 | `azd ai eval init`, `generate`, `run start` | 定义、部署并执行可重复的评估 |
| 改进 | `azd ai agent optimize --eval <evaluation-name> --optimize-model <optimizer-deployment>` | 复用兼容的评估来优化代理 |
| 恢复 | `azd ai agent code download` | 检索确切的已部署源代码，以供审计/和回滚 |
| 退役 | `azd ai agent delete --force` | 彻底删除代理及其版本 |

> 运行 `azd ai agent --help` 以查看已安装版本中的命令。套件已正式发布；由独立开关控制的预览功能仍需选择启用。清理前，请区分删除代理和删除项目： `azd down` 会删除新创建项目的资源组，但会保留复用项目中的资源。请遵循 [清理指南](../chapter-02-ai-development/microsoft-foundry-integration.md#7-clean-up-deliberately).

`endpoint show` 支持托管、提示和语音代理，但只有托管代理支持终结点更新；工作流代理不受支持。代码下载和上文的托管代理退役示例并非适用于所有代理类型的通用操作。

#### 评估迁移和质量检查

从 agents **1.0.0-beta.22 (2026-10-23)**, 版本开始，旧版 `azd ai agent eval` 命令会提供迁移指导，取代之前的评估工作流。不要复制旧的 `eval generate --dataset ...` 示例：评估现已归入 **`azd ai eval`**.

在已初始化的代理项目中，使用 `azd auth login`确认所选环境/Foundry 项目，并安装 `azure.ai.evaluations`。基于模型的评分需要部署裁判模型；生成和对话模拟可能需要各自选择模型，并产生额外费用。

```bash
# Generate a draft rubric and dataset from the deployed agent
azd ai eval generate

# After reviewing the assets, configure a named evaluation
azd ai eval init --name quality

# Review generated files, then register datasets, evaluators, and eval groups
azd up

# Start an evaluation and wait for its results
azd ai eval run start --eval quality --wait

# Inspect runs and available test-case output
azd ai eval run list
azd ai eval run show <run-id>
azd ai eval run output list <run-id>
```

对于 GA 公告中的示例，请在生成期间选择 <strong>数据集和评估器</strong> 和 <strong>轮次</strong> ，然后在初始化期间选择这些已审核的资源以及裁判模型。请遵循打印出的后续步骤，不要假设生成的资源已注册。你也可以针对现有的已审核数据集进行初始化/评分标准，而无需生成新数据。评估配置通常位于 `evals/azure.eval.yaml`中，由 `azure.ai.eval` 服务在 `azure.yaml`中引用。键采用 **camelCase** (`evaluationLevel`, `maxSamples`, `initializationParameters`, `dataMapping`)；旧版 snake_case 配置键会被拒绝。被引用配置中的路径相对于该文件解析，而不是相对于仓库根目录。

对于对话评估，请选择 **static** ，以便在不调用代理的情况下为已完成的对话记录评分；或者选择 **simulation** ，根据场景种子生成对话。模拟需要代理目标、模拟器模型以及单独选择裁判模型。对于无人值守的命令，请提供 `azd ai eval init --help` 和 `azd ai eval generate --help`列出的输入；不要假设生成模型同时也是裁判模型或模拟器模型。

对于 CI，请使用 `azd ai eval run start --help` (`--fail-on`) 配置明确的质量策略，并将宿主进程的非零退出码视为失败。运行完成并不自动代表质量合格。请检查失败的/、出错的行和诊断信息；结果计数缺失或不一致不能作为成功的证据。已注册的数据集会保留其服务标识/和版本； `--max-samples` 无法对已注册的数据集进行子集筛选。请有意发布较小的数据集，或使用受支持的本地文件源。

```bash
# Example CI policy: at least 90% of all test cases must pass
azd ai eval run start --eval quality --wait --no-prompt --fail-on "pass-rate=0.9"
```

通过率门槛使用通过的测试用例数除以测试用例总数计算；失败、出错、跳过以及其他未通过的行都会拉低通过率。不要将门槛与 `--no-wait`结合使用，因为它会在得出判定之前返回。

#### 优化配置迁移

优化现在使用 GA v1 API。要在新工作流中重复使用兼容的 <strong>基于轮次级数据集</strong> 的评估：

```bash
# Replace placeholders with the evaluation name and optimizer model deployment
azd ai agent optimize --eval-config ./evals/azure.eval.yaml --eval <evaluation-name> --optimize-model <optimizer-deployment>
```

`--eval` 选择评估； `--eval-config` 选择其配置文件 (包括基于文件的定义). `--config` 则需要使用 **独立的优化 API 请求** （YAML 或 JSON 格式）。不要传入旧版代理 `eval.yaml` 或新版 `azure.eval.yaml` 给 `--config`，也不要将 `--config` 与 `--eval`/`--eval-config`结合使用。对话、基于跟踪记录或模拟评估不能替代基于数据集的优化快捷方式；对于这些场景，请使用受支持的优化请求格式。应用或部署候选项之前，请先进行审核。

请参阅 [已审核版本的评估参考](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-evaluations_1.0.0-beta.2/cli/azd/extensions/azure.ai.evaluations/README.md) 以及 [已审核版本的优化命令源代码](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/internal/cmd/optimize.go) ，了解准确的选项。

#### 只读托管代理部署预览

对于已绑定 Foundry 且具有统一 `azure.ai.agent` 服务的现有环境 `kind: hosted`，请在部署前比较受支持的配置：

```bash
azd deploy <service-name> --preview --no-prompt
```

此预览不会部署代理。它不是完整的基础设施或/安全差异对比：提示/语音/工作流代理、旧版配置布局以及某些托管设置不在其范围内。 `unknown` 结果不代表已获准部署。没有独立的 `azd ai agent deploy` 或代理 `--dry-run` 命令；请使用核心部署工作流。

### 模型上下文协议 (MCP) 集成 `azd mcp`

AZD 内置了对 MCP 服务器的支持 (（Alpha）)，使 AI 代理和工具能够通过标准化协议与 Azure 资源交互：

```bash
# Start the MCP server for your project
azd mcp start

# Review current Copilot consent rules for tool execution
azd copilot consent list
```

MCP 服务器会向 AI 开发工具公开 azd 项目上下文，包括环境、服务和 Azure 资源。这有助于实现：

- **AI 辅助部署**: 让编程代理查询项目状态并触发部署
- <strong>资源发现</strong>: AI 工具可以发现项目使用的 Azure 资源
- <strong>环境管理</strong>: 代理可以在开发/、预发布/和生产环境之间切换

### 使用 `azd infra generate`

生成并自定义基础设施即代码，而不是依赖自动预配，适用于生产 AI 工作负载：

```bash
# Generate supported infrastructure for this project type
azd infra generate
```

支持情况取决于项目/宿主和已安装的提供程序；这不是适用于任意 Azure 资源的通用反向工程命令，也不保证同时生成 Bicep 和 Terraform。运行 `azd infra generate --help` 并检查生成的格式。在支持的情况下，将 IaC 写入磁盘可让你：
- 在部署前审核基础设施
- 添加自定义安全策略 (网络规则、专用终结点)
- 集成现有的 IaC 审核流程
- 将基础设施变更与应用程序代码分开进行版本控制

### 生产生命周期挂钩

AZD 挂钩允许你在部署生命周期的每个阶段注入自定义逻辑，这对生产 AI 工作流至关重要：

```yaml
# azure.yaml - Production hooks example
name: ai-production-app
hooks:
  preprovision:
    shell: sh
    run: scripts/validate-quotas.sh    # Check AI model quota before provisioning
  postprovision:
    shell: sh
    run: scripts/verify-networking.sh  # Verify IaC-provisioned private connectivity
  predeploy:
    shell: sh
    run: scripts/run-ai-safety-tests.sh  # Run prompt safety checks
  postdeploy:
    shell: sh
    run: scripts/smoke-test.sh           # Verify agent responses post-deploy
services:
  agent-api:
    project: ./src/agent
    host: containerapp
    hooks:
      predeploy:
        shell: sh
        run: scripts/validate-model-access.sh  # Per-service hook
```

```bash
# Run a specific hook manually during development
azd hooks run predeploy
```

**AI 工作负载的生产环境推荐挂钩:**

| 挂钩 | 用途 |
|------|----------|
| `preprovision` | 验证订阅的 AI 模型容量配额 |
| `postprovision` | 验证专用连接和所需的资源输出 |
| `predeploy` | 运行 AI 安全测试，验证提示模板 |
| `postdeploy` | 对代理响应进行冒烟测试，验证模型连接 |

### CI/CD 流水线配置

首先在本地验证项目，并成功完成一次 `azd up`。然后使用 `azd pipeline config` 通过安全的 Azure 身份验证将其连接到 GitHub Actions 或 Azure Pipelines：

```bash
# Configure CI/CD pipeline (interactive)
azd pipeline config

# Configure with a specific provider
azd pipeline config --provider github
```

此命令将：
- 创建或配置流水线身份；请审核其生成的角色范围/权限，不要假设其遵循最小特权原则
- 配置联合凭据 (不存储机密)
- 生成或更新流水线定义文件
- 在 CI/CD 系统中设置所需的环境变量

#### 分步指南：创建你的第一个 GitHub Actions 流水线

下面将完整介绍如何从可运行的 azd 项目开始，配置为每次推送时自动部署。

**1. 确保你的项目位于 GitHub 上**

```bash
git init
git add .
git commit -m "Initial azd project"
gh repo create my-ai-app --private --source=. --push
```

**2. 运行流水线配置**

```bash
azd pipeline config --provider github
```

azd 将以交互方式：
- 询问要使用哪个 Azure 订阅和环境
- 为流水线创建 Entra **应用注册 + 服务主体** 设置
- 联合凭据 **OIDC (，这样 GitHub 就可以通过短期令牌向 Azure 进行身份验证，并且)**—不会存储任何机密 <strong>将所需的</strong>
- 变量 **推送到你的 GitHub 仓库** 3. 了解生成的工作流 (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`, `AZURE_ENV_NAME`, `AZURE_LOCATION`)

**对于受支持的模板，请配置**

并审核/。以下 Foundry 示例保留了检出、OIDC 登录和目标环境设置，并会在运行器上安装 GA 套件及 evaluations。请根据应用添加所需的工具链和基础设施提供程序；对于 Terraform，请保留其生成的设置、远程状态和身份验证步骤。选择并固定一个经过审核且版本不低于 1.37.0 的 AZD；本示例采用公告中提到的最低版本。 `.github/workflows/azure-dev.yml`评估步骤需要提交的

```yaml
# .github/workflows/azure-dev.yml
on:
  push:
    branches: [ main ]
  workflow_dispatch:        # lets you run it manually too

permissions:
  id-token: write           # required for OIDC federated login
  contents: read

concurrency:
  group: foundry-production-deployment
  cancel-in-progress: false

jobs:
  build:
    runs-on: ubuntu-latest
    env:
      AZURE_CLIENT_ID: ${{ vars.AZURE_CLIENT_ID }}
      AZURE_TENANT_ID: ${{ vars.AZURE_TENANT_ID }}
      AZURE_SUBSCRIPTION_ID: ${{ vars.AZURE_SUBSCRIPTION_ID }}
      AZURE_ENV_NAME: ${{ vars.AZURE_ENV_NAME }}
      AZURE_LOCATION: ${{ vars.AZURE_LOCATION }}
    steps:
      - uses: actions/checkout@v4
      - name: Install azd
        uses: Azure/setup-azd@v2
        with:
          version: 1.37.0
      - name: Install Foundry extensions
        run: azd ext install microsoft.foundry azure.ai.evaluations
      - name: Log in with OIDC
        run: azd auth login --client-id "$AZURE_CLIENT_ID" --federated-credential-provider "github" --tenant-id "$AZURE_TENANT_ID"
      - name: Provision infrastructure
        run: azd provision --no-prompt
      - name: Deploy application
        run: azd deploy --no-prompt
      - name: Evaluate deployed agent
        run: azd ai eval run start --eval quality --wait --no-prompt --fail-on "pass-rate=0.9"
```

、在 `evals/azure.eval.yaml`中的服务引用、已审核的非机密测试资源，以及流水线对所引用数据集、评估器和模型部署的访问权限。启用此步骤之前，请先配置 `azure.yaml`评估；如果项目不使用评估，请同时省略该步骤和 evaluations 安装。本示例要求至少 90% 的所有用例通过；仅仅运行完成并不能构成质量门槛。 `quality` 每个阶段都使用独立的 AZD 环境，并设置适当的审批。并发组只会串行执行此工作流，不会限制其他工具或仓库更新同一代理。向流水线身份授予所需的资源和 Foundry 权限，并将任何必要的运行时凭据存储在机密中，而不是提交到配置文件。请参阅

完整的 Foundry CI [CD 指南/，了解提供程序专属的要求。](https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli) 4. 验证运行效果

**在 GitHub 仓库中打开**

```bash
# Push a change to trigger the pipeline
git commit -am "Trigger pipeline" --allow-empty
git push
```

Actions **选项卡，观察工作流运行** 和 `azd provision` 自动执行。 `azd deploy` 联合凭据为何重要

> **较早的流水线会将客户端机密存储在 GitHub 中。OIDC 联合凭据彻底移除了此机密——GitHub 会在运行时请求短期令牌，这样更安全，也无需轮换或担心泄露。这是:** 设置的默认方式。 `azd pipeline config` 机密与变量

> **非敏感标识符:** 等 (`AZURE_CLIENT_ID`应放在仓库) 变量 **中。如果应用确实需要在构建时使用机密，请将其添加为 GitHub**. 机密 **，并通过** 引用它；但在运行时应优先使用 Key Vault + 托管标识 `${{ secrets.NAME }}`，详见 (第 3 章 [。](../chapter-03-configuration/authsecurity.md)).

**使用流水线配置的生产工作流:**

```bash
# 1. Set up production environment
azd env new production
azd env set AZURE_OPENAI_CAPACITY 100

# 2. Configure the pipeline
azd pipeline config --provider github

# 3. Review the generated trigger, provisioning/deployment steps, and approvals
```

#### 分步指南：Azure DevOps Pipelines

如果你更喜欢 Azure DevOps 而非 GitHub Actions，azd 原生支持 `azdo` 提供程序。流程几乎相同——azd 会生成流水线文件、创建服务连接并配置身份验证。

**1. 确保你有一个 Azure DevOps 项目**

你需要一个组织和一个项目，位于 `https://dev.azure.com/<your-org>`。生成一个具有以下范围的个人访问令牌 (PAT) ： **Build (Read & execute)**, **Code (Read & write)**, 以及 **Service Connections (Read, query & manage)** ——azd 会提示你输入该令牌。

**2. 配置流水线**

```bash
azd pipeline config --provider azdo
```

azd 将：
- 询问你的 Azure DevOps 组织和项目
- 创建 (或重复使用) 一个 <strong>服务连接</strong> ，使用服务主体连接到 Azure
- 配置 **工作负载标识联合 (（OIDC）)** ，这样就不会存储客户端机密
- 配置流水线定义 (通常 `.azdo/pipelines/azure-dev.yml`) 基于项目的流水线模板

**3. 审核生成的流水线**

使用项目生成的流水线，包括其中的 **Azure 服务连接和 AZD 身份验证步骤**. 官方的 [Azure Pipelines 设置指南](https://learn.microsoft.com/azure/developer/azure-developer-cli/pipeline-azure-pipelines) 展示了下面的安装程序片段；这只是 <strong>安装步骤</strong>, ，并非可运行且已完成身份验证的部署工作流：

```yaml
# .azdo/pipelines/azure-dev.yml (installer fragment only)
trigger:
  - main

pool:
  vmImage: ubuntu-latest

steps:
  - task: setup-azd@0
    displayName: Install azd
```

如果组织中没有该任务，请安装 AZD Azure DevOps 扩展。对于 Foundry 作业，请确认 AZD 版本为 1.37.0 或更高，并在运行器上安装 `microsoft.foundry` ；需要评估时，还要安装 `azure.ai.evaluations` 。不要复制缺少身份验证的裸 `azd provision`/`azd deploy` shell 步骤：配置了服务连接并不意味着每个进程都会自动登录 AZD。请遵循生成模板中的 OIDC 登录和已授权任务上下文，并提供所选环境/订阅/和区域。

**4. 变量的来源**

azd 会将环境值 (`AZURE_ENV_NAME`, `AZURE_LOCATION`, `AZURE_SUBSCRIPTION_ID`) 作为 <strong>变量组</strong> 存储在 Azure DevOps 中，以便流水线读取。你可以在 **Pipelines → Library**.

> **OIDC 对 GitHub 的同样优势:** 此 `azdo` 提供程序也默认配置工作负载标识联合，因此服务连接中不存储客户端机密——Azure DevOps 会在运行时交换短期令牌。只有在组织目前无法使用 OIDC 时，才传入 `--auth-type client-credentials` 。

**5. 运行**

```bash
git commit -am "Add Azure DevOps pipeline" --allow-empty
git push
```

在 Azure DevOps 中打开 **Pipelines** ，查看 `azd provision` 和 `azd deploy` 运行。

### 使用 `azd add`

逐步向现有项目添加 Azure 服务：

```bash
# Add a new service component interactively
azd add
```

这对于扩展生产 AI 应用尤其有用，例如，向现有部署添加向量搜索服务、新的代理终结点或监控组件。

## 其他资源

- **Azure Well-Architected Framework**: [AI 工作负载指南](https://learn.microsoft.com/azure/well-architected/ai/)
- **Microsoft Foundry 文档**: [官方文档](https://learn.microsoft.com/azure/ai-studio/)
- <strong>社区模板</strong>: [Azure 示例](https://github.com/Azure-Samples)
- **Discord 社区**: [#Azure 频道](https://discord.gg/microsoft-azure)
- **Azure 代理技能**: [microsoft/skills.sh 上的 github-copilot-for-azure](https://skills.sh/microsoft/github-copilot-for-azure) - 可复用的 Azure AI、Foundry、部署、成本优化和诊断代理技能。在编辑器中安装：
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

**章节导航:**
- **📚 课程主页**: [AZD 入门课程](../../README.md)
- **📖 当前章节**: 第 8 章 - 生产与企业模式
- **⬅️ 上一章**: [第 7 章：故障排除](../chapter-07-troubleshooting/debugging.md)
- **⬅️ 相关内容**: [AI Workshop Lab](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 课程已完成**: [AZD 初学者指南](../../README.md)

<strong>请记住</strong>：生产环境中的 AI 工作负载需要周密的规划、监控和持续优化。请从这些模式入手，并根据具体需求进行调整。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->