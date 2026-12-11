# Microsoft Foundry 与 AZD 集成

**章节导航:**
- **📚 课程主页**: [AZD 初学者指南](../../README.md)
- **📖 当前章节**: 第 2 章 - AI 优先开发
- **⬅️ 上一章**: [第 1 章：你的第一个项目](../chapter-01-foundation/first-project.md)
- **➡️ 下一章**: [AI 智能体](agents.md)
- **🚀 下一章**: [第 3 章：配置](../chapter-03-configuration/configuration.md)

## 概述

本指南演示如何将 Microsoft Foundry 服务与 Azure Developer CLI (AZD) 集成，以简化 AI 应用的部署流程。Microsoft Foundry 提供了用于构建、部署和管理 AI 应用的综合平台，而 AZD 则简化了基础设施和部署流程。

## 什么是 Microsoft Foundry？

Microsoft Foundry 是 Microsoft 统一的 AI 开发平台，包括：

- <strong>模型目录</strong>: 访问最先进的 AI 模型
- **Prompt Flow**: AI 工作流的可视化设计器
- **Microsoft Foundry 门户**: AI 应用的集成开发环境
- <strong>部署选项</strong>: 多种托管和扩展选项
- <strong>安全与保障</strong>: 内置负责任 AI 功能

## AZD + Microsoft Foundry：强强联手

| 功能 | Microsoft Foundry | AZD 集成优势 |
|---------|-----------------|------------------------|
| <strong>模型部署</strong> | 通过门户手动部署 | 自动化、可重复的部署 |
| <strong>基础设施</strong> | 项目和资源配置 | 从 `azure.yaml`开始；需要时可导出 Bicep 或 Terraform |
| <strong>环境管理</strong> | 专注于单一环境 | 多环境 (开发/预发布/生产) |
| **CI/CD 集成** | 部署和评估服务 | 在 GitHub Actions 或 Azure DevOps 中重复使用配置 |
| <strong>成本管理</strong> | 基本监控 | 针对特定环境优化成本 |

## 先决条件

- 具有适当权限的 Azure 订阅
- Azure Developer CLI 1.37.0 或更高版本，以使用正式发布的 Foundry 工作流
- 能够访问 Microsoft Foundry Models 服务
- 基本了解 Microsoft Foundry

> **Foundry 正式发布更新 (2026-11-09):** 该 `microsoft.foundry` 扩展包已达到 1.0 版本，并于 [2026 年 11 月 5 日](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)正式发布。以下演练依据该公告和链接中的 Microsoft Learn 快速入门编写。这是文档审查，并非实时部署验证。可选预览功能和独立发布的扩展仍保持各自的发布状态。

**学习成果:** 安装正式发布的扩展包，查看智能体的 `azure.yaml`，比较本地和已部署的响应，并说明评估、CI/CD 和清理的界限。如需逐步了解智能体部署，请参阅 [托管智能体演练](#hosted-agent-walkthrough-ga)。以下资源片段介绍其他集成模式。

## 核心集成模式

**示例范围:** 以下 Bicep 代码仅包含示意性的资源片段，并非完整的可部署模板。外围模板必须定义名称、 `location`、引用的资源、标识、输出和应用托管。请使用链接中的示例作为可运行的起点。Bash 示例需要单独进行 Azure CLI 身份验证，不能依赖 `azd auth login`.

### 模式 1：Microsoft Foundry Models 集成

<strong>使用场景</strong>: 使用 Microsoft Foundry 中的 Azure OpenAI 模型部署聊天应用

```yaml
# azure.yaml
name: ai-chat-app
services:
  api:
    project: ./api
    host: containerapp
    env:
      AZURE_OPENAI_ENDPOINT: ${AZURE_OPENAI_ENDPOINT}
```

**基础设施 (main.bicep):**
```bicep
// Microsoft Foundry Models Account
resource openAIAccount 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: openAIAccountName
  location: location
  kind: 'OpenAI'
  sku: {
    name: 'S0'
  }
  properties: {
    customSubDomainName: openAIAccountName
    disableLocalAuth: true
  }
}

// Deploy GPT model
resource gptDeployment 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAIAccount
  name: 'gpt-4.1-mini'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'gpt-4.1-mini'
      version: '2025-04-14'
    }
  }
  sku: {
    name: 'Standard'
    capacity: 30 // 30,000 TPM for this text-model deployment type
  }
}
```

调用方需要关联托管标识，并在帐户范围内拥有 `Cognitive Services OpenAI User` ；禁用密钥不会授予访问权限。部署前请确认区域、/模型/SKU 可用性和配额。

### 模式 2：AI Search + RAG 集成

<strong>使用场景</strong>: 部署检索增强生成 (RAG) 应用

```bicep
// Azure AI Search
resource searchService 'Microsoft.Search/searchServices@2023-11-01' = {
  name: searchServiceName
  location: location
  sku: {
    name: 'basic'
  }
  properties: {
    replicaCount: 1
    partitionCount: 1
    hostingMode: 'default'
  }
}

```

此集成没有 `Microsoft.Search/searchServices/dataConnections` ARM 资源。请通过受支持的 Search 数据平面 API 配置 Search 索引、数据源、索引器/技能组或向量化器。如果 Search 调用嵌入模型，请启用其托管标识、授予相应的模型角色，并配置其嵌入技能/向量化器。请参阅 [集成向量化](https://learn.microsoft.com/azure/search/vector-search-integrated-vectorization).

### 模式 3：Document Intelligence 集成

<strong>使用场景</strong>: 文档处理和分析工作流

```bicep
// Document Intelligence service
resource documentIntelligence 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: documentIntelligenceName
  location: location
  kind: 'FormRecognizer'
  sku: {
    name: 'S0'
  }
  properties: {
    customSubDomainName: documentIntelligenceName
  }
}

// Storage for document processing
resource storageAccount 'Microsoft.Storage/storageAccounts@2023-01-01' = {
  name: storageAccountName
  location: location
  sku: {
    name: 'Standard_LRS'
  }
  kind: 'StorageV2'
  properties: {
    accessTier: 'Hot'
    allowBlobPublicAccess: false
  }
}
```

## 🔧 配置模式

### 环境变量设置

除已记录的 AZD 设置（例如 `AZURE_LOCATION`）外，这些都是 <strong>自定义模板输入名称</strong>. 只有当模板/通过参数和主机环境映射使用这些名称时，它们才会生效。对于 `azure-search-openai-demo`，请改用其实际名称，例如 `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY` 和 `AZURE_SEARCH_SERVICE_SKU` 。模型容量不是帐户 SKU。

**生产环境配置:**
```bash
# Core AI services
azd env set AZURE_OPENAI_ENDPOINT "https://your-openai.openai.azure.com/"
azd env set AZURE_SEARCH_ENDPOINT "https://your-search.search.windows.net"
azd env set AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT "https://your-formrec.cognitiveservices.azure.com/"

# Model configurations
azd env set AZURE_OPENAI_MODEL "gpt-4.1-mini"
azd env set AZURE_OPENAI_EMBEDDING_MODEL "text-embedding-3-large"

# Performance settings
azd env set AZURE_OPENAI_CAPACITY 30
azd env set AZURE_SEARCH_SKU "standard"
```

**开发环境配置:**
```bash
# Cost-optimized settings for development
azd env set AZURE_OPENAI_CAPACITY 10
azd env set AZURE_SEARCH_SKU "basic"
azd env set AZURE_DOCUMENT_INTELLIGENCE_SKU "F0"  # Free tier
```

### 使用 Key Vault 的安全配置

优先使用 Entra ID，并禁用本地密钥身份验证。以下内容仅是 <strong>旧式密钥身份验证替代方案</strong> ，适用于需要密钥的应用：它要求帐户启用了密钥身份验证、应用标识已关联到其主机，并且 Key Vault 访问/网络正常工作。不要将密钥检索与 `disableLocalAuth: true` 结合使用并期待密钥身份验证调用成功。

```bicep
// Key Vault for secrets
resource keyVault 'Microsoft.KeyVault/vaults@2023-02-01' = {
  name: keyVaultName
  location: location
  properties: {
    tenantId: tenant().tenantId
    enableRbacAuthorization: false // This fragment deliberately uses access policies
    sku: {
      family: 'A'
      name: 'standard'
    }
    accessPolicies: [
      {
        tenantId: tenant().tenantId
        objectId: webAppIdentity.properties.principalId
        permissions: {
          secrets: ['get']
        }
      }
    ]
  }
}

// Store OpenAI key securely
resource openAIKeySecret 'Microsoft.KeyVault/vaults/secrets@2023-02-01' = {
  parent: keyVault
  name: 'openai-api-key'
  properties: {
    value: openAIAccount.listKeys().key1
  }
}
```

## 部署工作流

### Foundry 的 AZD 扩展

对于正式发布的工作流，请安装 `microsoft.foundry` 扩展包，而不是逐个组装核心扩展：

```bash
# Check the core CLI, then sign in and install the GA bundle
azd version
azd auth login
azd ext install microsoft.foundry

# Verify installation and update the bundle when needed
azd ext list --installed
azd ext upgrade microsoft.foundry
```

该扩展包会安装 agents、connections、inspector、projects、routines、skills 和 toolboxes。它不会添加 `microsoft.foundry` 命令组。需要时，可单独安装 evaluations、datasets、fine-tuning 和 custom models。请参阅 [扩展打包参考](https://learn.microsoft.com/azure/foundry/agents/how-to/install-cli-foundry-extensions).

### 托管智能体演练 (正式发布)

一个 <strong>托管智能体</strong> 在 Foundry 管理的计算资源上运行你的智能体代码。本练习使用上游的基础 Python Agent Framework Responses API 示例，而不是其他课程中的经典 Agent Service SDK 代码片段。

#### 1. 准备并初始化

在本课程检出目录之外创建一个空目录。安装 Python 3.13 或更高版本，以及最新的 [uv 版本](https://docs.astral.sh/uv/getting-started/installation/)。独立安装的 uv 可以使用 `uv self update`。在订阅和区域中预配资源之前，请检查 [托管智能体权限](https://learn.microsoft.com/azure/foundry/agents/concepts/hosted-agent-permissions)、模型可用性和配额。Azure 资源和本地模型调用会产生费用。

完成上文的 `azd auth login` 和扩展包安装。本地示例代码使用 `DefaultAzureCredential`；如果使用 Azure CLI 凭据，请使用 `az login` 登录，并确保使用的帐户和租户与 AZD 相同。仅登录 AZD 并不等于登录 Azure CLI。

在 Bash 或 PowerShell 中运行以下单行命令：

```text
azd ai agent init --template https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml --deploy-mode code --src .
```

选择一个新的或现有的 Foundry 项目，以及预期的订阅和区域。要重复使用模型部署，请将 `--model-deployment <existing-deployment-name>` 添加到初始化命令中 <strong>然后再运行该命令</strong>, 并选择现有项目。后续命令都在包含生成的 `azure.yaml` 的目录中运行。

#### 2. 查看部署定义

打开 `azure.yaml` 并在 [上游示例](https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml):

| 设置 | 检查内容 |
|---------|---------------|
| `host: azure.ai.project` 和 `deployments` | 预期的 Foundry 项目和模型名称、版本、部署 SKU 及容量 |
| `host: azure.ai.agent` 和 `project` | 托管智能体及其源代码所在目录 |
| `codeConfiguration` | Python 运行时和入口点；审查的示例使用 `python_3_13` 和 `main.py` |
| `uses` | 对 Foundry 项目服务的依赖 |
| `container.resources` | CPU 和内存分配，即使代码是在远程构建的 |
| `env` | 模型部署映射和 `PYTHONNOUSERSITE: "1"` 以禁用用户站点包加载 |
| `infra.provider` | `microsoft.foundry`，该文件会生成所需的基础设施 |

将审查过的 `azure.yaml` 与智能体代码一同提交。开始时不需要手写基础设施；如需可编辑的预配文件，请按照 [导出基础设施](https://learn.microsoft.com/azure/foundry/agents/concepts/cli-infrastructure) 以使用 Bicep 或 Terraform，并继续使用 `azd provision`。不要提交凭据或 `.azure/` 环境状态。

#### 3. 预配并在本地测试

```bash
azd provision
azd ai agent run
```

即使是在重复使用的项目中，预配也可能会创建缺失的模型部署 **。**. 查看模型提示，并选择可用的在线部署类型，例如 Global Standard 或 Data Zone Standard；配额和区域支持各不相同。

本地运行会准备依赖项并打开 **Agent Inspector**, ，你可以在其中检查请求、响应以及工具/和模型活动。让它保持运行，并在同一项目目录中打开第二个终端：

```bash
azd ai agent invoke --local "Explain one benefit of keeping agent deployment settings with application code."
```

**检查点:** 确认你收到了相关响应，并能够检查相关的本地活动。本地执行仍会调用 Azure 模型部署；它不是离线或免费的测试。请使用合成提示，并避免在 Inspector 输出中暴露机密或敏感数据。

#### 4. 部署并比较

完成后，按 Ctrl+C 停止本地运行。在远程调用之前，配置或验证项目的 [Application Insights 连接和跟踪读取访问权限](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources#connect-application-insights-for-agent-tracing).

```bash
azd deploy
azd ai agent invoke "Explain one benefit of keeping agent deployment settings with application code."
```

在代码部署模式下，AZD 会上传源代码以供 Foundry 远程构建；此路径不需要本地容器构建。部署输出会提供 Playground 和终结点链接。请验证已部署的智能体能够响应，并检查其云端跟踪记录；仅有本地 Inspector 事件并不能证明云端跟踪正常。

后续更改时，使用 `azd deploy --preview`查看受支持的托管智能体配置。使用 `azd ai agent monitor --follow`流式查看日志，或使用 `azd ai agent doctor`诊断设置和访问问题。部署预览并不等同于完整的基础设施或安全审查。

#### 5. 添加可重复的质量检查

安装独立发布的 evaluations 扩展，然后生成测试资产草案：

```bash
azd ext install azure.ai.evaluations
azd ai eval generate
```

描述智能体的预期行为，并选择 <strong>数据集和评估器</strong>, 然后 <strong>切换</strong>. 配置评估前，先审查并编辑生成的用例和评分标准，包括一个针对不受支持问题的用例：

```bash
azd ai eval init --name quality
```

选择经过审查的数据集和评分标准，并确认评审模型部署。检查 `evals/azure.eval.yaml` 以及 `azure.yaml`中对评估服务的引用，然后注册资产并执行：

```bash
azd up
azd ai eval run start --eval quality
```

检查评分以及失败或出错的用例；评估完成并不自动代表质量达标。生成和评分也会产生模型费用。请提交不含机密的配置、数据集和评分标准，以便团队成员比较更改。 `azd ai agent optimize` 可以将兼容的评估作为基准重复使用，但在明确部署候选项之前，请先审查。请参阅 [质量门禁和迁移](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) ，了解旧项目和 CI。

#### 6. 在 CI/CD 中重复使用此工作流

成功完成 `azd up`后，运行 `azd pipeline config` 并查看生成的 GitHub Actions 或 Azure DevOps 工作流。在运行器上安装 `microsoft.foundry` ，如果要运行评估，还需安装 `azure.ai.evaluations` 。保留生成的检出、登录和环境设置；仅安装扩展并不能让管道完成身份验证。

每个阶段使用单独的 AZD 环境，向管道标识授予所需的资源和 Foundry 权限，并将凭据保存在管道机密中或使用联合身份。提交评估资产，并验证该标识能够访问所引用的数据集/和评估器。请参阅 [课程管道示例](../chapter-08-production/production-ai-practices.md#cicd-pipeline-configuration) 和 [Foundry CI/CD 指南](https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli).

#### 7. 谨慎清理

对于由此环境创建的 <strong>新项目</strong>, 请在确认之前查看 `azd down` 列出的资源：它会删除资源组及其中的所有内容。

对于 <strong>重复使用的项目</strong>, `azd down` ，则会保留项目、托管智能体和其他资源。请按照 [快速入门清理指南](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources)，仅删除你拥有且不需要的资源；不要为了清理一个练习而删除共享资源组。

**完成检查:** 说明哪些设置控制本地和云端行为，展示本地和已部署的响应，查看评估结果，并指出清理后哪些资源仍会保留。

### 可选：使用 Microsoft Foundry Skill 搭建脚手架

为你的编码智能体宿主安装 [Microsoft Foundry Skill](https://learn.microsoft.com/azure/foundry/how-to/develop/use-microsoft-foundry-skill) ，然后打开另一个空文件夹。让它以代码部署模式搭建基础 Python Agent Framework Responses API 示例，解释生成的 `azure.yaml`，并提出订阅、区域、项目和模型部署方案。要求在 **创建 Azure 资源之前**, 先在本地测试，并在部署前停止。检查其输出，并仅在准备就绪后继续执行上文的部署步骤。

对于现有项目，`--template`/`-t` 会替代已弃用的 `--manifest`/`-m` 写法；更改此标志不会迁移旧清单或嵌套的代理配置。请参阅 [AI CLI 参考](../chapter-08-production/production-ai-practices.md#initializing-agent-projects-with-azd-ai-agent-init)。

### 单命令部署

```bash
# Deploy everything with one command
azd up

# Or deploy incrementally
azd provision  # Infrastructure only
azd deploy     # Application only

# For long-running AI app deployments in azd 1.23.11+
azd deploy --timeout 1800
```

### 特定环境的部署

```bash
# Development environment
azd env new development
azd env set AZURE_LOCATION eastus
azd env set ENVIRONMENT_TYPE dev
azd up

# Production environment
azd env new production
azd env set AZURE_LOCATION westus2
azd env set ENVIRONMENT_TYPE prod
azd env set AZURE_OPENAI_CAPACITY 100
azd up
```

## 监控和可观测性

### Application Insights 集成

```bicep
// Application Insights for AI application monitoring
resource applicationInsights 'Microsoft.Insights/components@2020-02-02' = {
  name: applicationInsightsName
  location: location
  kind: 'web'
  properties: {
    Application_Type: 'web'
    WorkspaceResourceId: logAnalyticsWorkspace.id
  }
}

// Custom metrics for AI operations
```

此操作会预配 Insights 资源，而不是遥测检测。应用开始发出出站模型调用跨度后，请在 Application Insights Logs 中运行此示例查询（根据实际跨度名称调整筛选条件）：

```kusto
dependencies
| where target contains "openai"
| summarize RequestCount = count(), AvgDuration = avg(duration),
    SuccessRate = countif(success == true) * 100.0 / count()
  by bin(timestamp, 5m)
```

### 成本监控

```bicep
// Supply the first day of the current UTC month, e.g. 2026-11-01T00:00:00Z.
param budgetStartDate string

// Budget alert for AI services
resource budget 'Microsoft.Consumption/budgets@2024-08-01' = {
  name: 'ai-services-budget'
  properties: {
    timePeriod: {
      startDate: budgetStartDate
    }
    timeGrain: 'Monthly'
    amount: 500
    category: 'Cost'
    notifications: {
      notification1: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 80
        contactEmails: [
          'admin@company.com'
        ]
      }
    }
  }
}
```

请使用真实的收件人，并确认具有计费范围权限。预算会发送警报，但并非支出上限。

## 🔐 安全最佳做法

### 托管标识配置

```bicep
// Managed identity for the web application
resource webAppIdentity 'Microsoft.ManagedIdentity/userAssignedIdentities@2023-01-31' = {
  name: '${appName}-identity'
  location: location
}

// Assign OpenAI User role
resource openAIRoleAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  scope: openAIAccount
  name: guid(openAIAccount.id, webAppIdentity.id, 'Cognitive Services OpenAI User')
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '5e0bd9bd-7b93-4f28-af87-19fc36ad61bd')
    principalId: webAppIdentity.properties.principalId
    principalType: 'ServicePrincipal'
  }
}
```

### 网络安全

此端点片段还需要专用 DNS 区域/组、VNet 链接、应用程序 VNet 连接以及明确的公共访问策略。仅创建专用终结点并不会禁用公共访问。

```bicep
// Private endpoints for AI services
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

## 性能优化

### 缓存策略

```yaml
# azure.yaml - Redis cache integration
services:
  api:
    project: ./api
    host: containerapp
    env:
      REDIS_CONNECTION_STRING: ${REDIS_CONNECTION_STRING}
      CACHE_TTL: "3600"
```

```bicep
// Existing Azure Cache for Redis example; use Azure Managed Redis for new designs.
resource redisCache 'Microsoft.Cache/redis@2023-04-01' = {
  name: redisCacheName
  location: location
  properties: {
    sku: {
      name: 'Basic'
      family: 'C'
      capacity: 1
    }
    enableNonSslPort: false
    minimumTlsVersion: '1.2'
  }
}
```

Azure Cache for Redis Basic/Standard/Premium [即将停用](https://learn.microsoft.com/azure/azure-cache-for-redis/retirement-faq)；新部署请使用 Azure Managed Redis，并遵循其当前的模板/身份验证指南。缓存 AI 响应时，请按授权、模型/指令和数据版本进行范围限定，并设置过期时间；切勿仅凭查询文本共享私有响应。

### 自动缩放配置

**部分资源：** 将这些缩放/入口设置合并到完整的 Container App 中，并提供托管环境、容器映像和资源限制。增加副本不会提高模型配额。

```bicep
// Container App with auto-scaling
resource containerApp 'Microsoft.App/containerApps@2023-05-01' = {
  name: containerAppName
  location: location
  properties: {
    configuration: {
      ingress: {
        external: true
        targetPort: 8000
      }
    }
    template: {
      scale: {
        minReplicas: 1
        maxReplicas: 10
        rules: [
          {
            name: 'http-scaling'
            http: {
              metadata: {
                concurrentRequests: '30'
              }
            }
          }
        ]
      }
    }
  }
}
```

## 常见问题排查

### 问题 1：OpenAI 配额超限

**症状：**
- 部署因配额错误而失败
- 应用程序日志中出现 429 错误

**解决方案：**
```bash
# Check current quota usage
az cognitiveservices usage list --location eastus

# Try a different region in a NEW disposable environment, not by moving resources
azd env new quota-region-test
azd env set AZURE_LOCATION westus2
azd up

# Alternative: select the ORIGINAL environment before reducing its capacity
# azd env select <original-environment>
azd env set AZURE_OPENAI_CAPACITY 10
azd provision
```

上述容量变量仅适用于配置为使用它的自定义模板。对于 RAG 示例，请使用 `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY`。不要更改 `AZURE_LOCATION` 来就地移动现有资源；请为新区域创建单独的环境，并规划迁移/清理。

### 问题 2：身份验证失败

**症状：**
- 调用 AI 服务时出现 401/403 错误
- 出现“访问被拒绝”消息

**解决方案：**
```bash
# Verify role assignments
az role assignment list --scope /subscriptions/YOUR_SUB/resourceGroups/YOUR_RG

# Check managed identity configuration
az containerapp identity show --name YOUR_APP --resource-group YOUR_RG

# Validate Key Vault access
az keyvault secret show --vault-name YOUR_KV --name openai-api-key --query id -o tsv
```

### 问题 3：模型部署问题

**症状：**
- 部署中没有可用模型
- 特定模型版本失败

**解决方案：**
```bash
# List available models by region
az cognitiveservices model list --location eastus

# Update model version in bicep template
# Check model capacity requirements
```

## 示例模板

这些是可选方案，而非按顺序执行的命令。请在各自独立的空目录中启动每个方案。明确指定 `.` 目标可确保在当前目录中进行初始化；否则，当前版本的 AZD 可能会创建一个以模板命名的子目录，而不会更改 shell 的工作目录。

### RAG 聊天应用程序（Python）

<strong>存储库</strong>：[azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo)

<strong>服务</strong>：Azure OpenAI + Azure AI Search + Azure Container Apps + Azure Blob Storage

<strong>说明</strong>：用于针对文档提问的 RAG 聊天参考应用程序，使用 Azure AI Search 检索内容。使用前，请查看当前示例支持的模型、可选功能、成本指南和生产环境加固指南；部署示例并不意味着应用程序已达到生产就绪状态。

<strong>快速入门</strong>：
```bash
azd init --template azure-search-openai-demo .
azd up
```

### RAG 聊天应用程序（.NET）

<strong>存储库</strong>：[azure-search-openai-demo-csharp](https://github.com/Azure-Samples/azure-search-openai-demo-csharp)

<strong>服务</strong>：Azure OpenAI + Azure AI Search + Azure Container Apps + Semantic Kernel

<strong>说明</strong>：Python RAG 聊天示例的 .NET/C# 版本。使用 ASP.NET Core Minimal API 和 Blazor WebAssembly 前端构建。包括语音聊天、GPT-4o-mini 视觉支持，以及配套的 .NET MAUI Blazor Hybrid 桌面/移动客户端。

<strong>快速入门</strong>：
```bash
azd init --template azure-search-openai-demo-csharp .
azd up
```

### RAG 聊天应用程序（Java）

<strong>存储库</strong>：[azure-search-openai-demo-java](https://github.com/Azure-Samples/azure-search-openai-demo-java)

<strong>服务</strong>：Azure OpenAI + Azure AI Search + Azure Container Apps / AKS + Langchain4J + Azure Cosmos DB

<strong>说明</strong>：使用 Langchain4J 进行 AI 编排的 RAG 聊天示例 Java 版本。支持微服务事件驱动架构、多种搜索策略（文本、向量、混合）、使用 Azure Document Intelligence 上传文档，以及部署到 Azure Container Apps 或 Azure Kubernetes Service。

<strong>快速入门</strong>：
```bash
azd init --template azure-search-openai-demo-java .
azd up
```

### 使用 Microsoft Foundry 的企业零售 Copilot

<strong>存储库</strong>：[contoso-chat](https://github.com/Azure-Samples/contoso-chat)

<strong>服务</strong>：Azure OpenAI + Microsoft Foundry + Prompty + Azure AI Search + Azure Container Apps + Azure Cosmos DB

<strong>说明</strong>：使用 Microsoft Foundry 和 Prompty 构建的端到端零售 RAG Copilot。Contoso Outdoor 零售商聊天机器人，可依据产品目录和客户订单数据生成回答。展示完整的 GenAIOps 工作流——使用 Prompty 进行原型设计、使用 AI 辅助评估器进行评估，并通过 AZD 部署到 Container Apps。

<strong>快速入门</strong>：
```bash
azd init --template contoso-chat .
azd up
```

### 创意写作多代理应用程序

<strong>存储库</strong>：[contoso-creative-writer](https://github.com/Azure-Samples/contoso-creative-writer)

<strong>服务</strong>：Azure OpenAI + Azure AI Agent Service + Bing Grounding + Azure AI Search + Azure Container Apps

<strong>说明</strong>：使用 Prompty 展示 AI 代理编排的多代理示例。该示例使用研究代理（Azure AI Agent Service 中的 Bing Grounding）、产品代理（Azure AI Search）、写作代理和编辑代理，协作生成经过充分研究的文章。包括通过 GitHub Actions 实现的 CI/CD 和评估。

<strong>快速入门</strong>：
```bash
azd init --template contoso-creative-writer .
azd up
```

### 无服务器 RAG 聊天（JavaScript/TypeScript）

<strong>存储库</strong>：[serverless-chat-langchainjs](https://github.com/Azure-Samples/serverless-chat-langchainjs)

<strong>服务</strong>：Azure OpenAI + Azure Functions + Azure Static Web Apps + Azure Cosmos DB for NoSQL + LangChain.js

<strong>说明</strong>：使用 LangChain.js 构建的完全无服务器 RAG 聊天机器人，使用 Azure Functions 提供 API，并使用 Azure Static Web Apps 进行托管。使用 Azure Cosmos DB 同时作为向量存储和聊天历史记录数据库。支持使用 Ollama 进行本地开发，实现零成本测试。

<strong>快速入门</strong>：
```bash
azd init --template serverless-chat-langchainjs .
azd up
```

### Chat with Your Data 解决方案加速器

<strong>存储库</strong>：[chat-with-your-data-solution-accelerator](https://github.com/Azure-Samples/chat-with-your-data-solution-accelerator)

<strong>服务</strong>：Microsoft Foundry + Azure Container Apps（Web/API/引入）+ Azure AI Search 与 Cosmos DB，或 PostgreSQL 与 pgvector

<strong>说明</strong>：带引用的文档依据型聊天加速器。当前示例在 Container Apps 上托管 React 前端、FastAPI 后端和 Functions 引入工作器；编排器选项包括 Agent Framework 和 LangGraph。数据库/检索选项在部署时选择。它是一个起点，而非开箱即用的生产系统；不要假设较早的 App Service、Semantic Kernel 或 Prompt Flow 变体描述的是当前默认配置。

<strong>快速入门</strong>：
```bash
azd init --template chat-with-your-data-solution-accelerator .
azd up
```

### AI 旅行代理 — 多代理 MCP 编排

<strong>存储库</strong>：[azure-ai-travel-agents](https://github.com/Azure-Samples/azure-ai-travel-agents)

<strong>服务</strong>：Azure OpenAI + Microsoft Foundry + Azure Container Apps + MCP 服务器（.NET、Python、Java、TypeScript）

<strong>说明</strong>：使用三种框架（LangChain.js、LlamaIndex.TS 和 Microsoft Agent Framework）进行多代理 AI 编排的参考应用程序。包含四种语言的 MCP（模型上下文协议）服务器，以无服务器 Azure Container Apps 形式部署，并使用 OpenTelemetry 进行监控。

<strong>快速入门</strong>：
```bash
azd init --template azure-ai-travel-agents .
azd up
```

> <strong>浏览更多模板</strong>：访问 [Awesome AZD AI 模板库](https://azure.github.io/awesome-azd/?tags=ai)，查看目前提供的不同语言和场景模板。每个链接示例都是外部存储库，并非本课程提供的本地示例；部署前请检查其当前先决条件和生产环境指南。

## 后续步骤

1. <strong>试用示例</strong>：从符合你用例的预构建模板开始
2. <strong>根据需求自定义</strong>：修改基础结构和应用程序代码
3. <strong>添加监控</strong>：实现全面的可观测性
4. <strong>优化成本</strong>：微调配置以符合预算
5. <strong>保护部署安全</strong>：实施企业安全模式
6. <strong>扩展到生产环境</strong>：添加多区域和高可用性功能

## 🎯 动手练习

### 练习 1：部署 Microsoft Foundry Models 聊天应用（30 分钟）
<strong>目标</strong>：部署并测试 AI 聊天参考应用程序

```bash
# Initialize template
mkdir ai-chat-demo && cd ai-chat-demo
azd init --template azure-search-openai-demo .

# Set environment variables
azd env set AZURE_LOCATION eastus2
azd env set AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY 30

# Deploy
azd up

# Test the application
azd show
# Open the web endpoint shown; do not assume a service name/JSON shape.

# Monitor AI operations
azd monitor

# Review the listed resources and confirm cleanup
azd down
```

**成功标准：**
- [ ] 部署完成且没有配额错误
- [ ] 可以在浏览器中访问聊天界面
- [ ] 可以提问并获得 AI 生成的回答
- [ ] Application Insights 显示遥测数据
- [ ] 成功清理资源

<strong>成本：</strong>部署前请查看示例当前的成本指南和所选 SKU。资源删除前会持续计费；并非所有配置都适用固定的 30 分钟估算。

### 练习 2：配置多模型部署（45 分钟）
<strong>目标</strong>：使用不同配置部署多个 AI 模型

<strong>起点：</strong>现有 Azure OpenAI 帐户，以及能够调用此文件的 AZD 资源组模块。使用编辑器创建 `infra/ai-models.bicep`，并填入以下内容。仅仅因为文件位于 `infra/` 下，并不会自动部署它。

```bicep
param openAiAccountName string

resource openAi 'Microsoft.CognitiveServices/accounts@2023-05-01' existing = {
  name: openAiAccountName
}

// gpt-4.1-mini for general chat
resource gpt4omini 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAi
  name: 'gpt-4.1-mini'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'gpt-4.1-mini'
      version: '2025-04-14'
    }
  }
  sku: {
    name: 'Standard'
    capacity: 30
  }
}

// Text embedding for search
resource embedding 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAi
  name: 'text-embedding-3-large'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'text-embedding-3-large'
      version: '1'
    }
  }
  sku: {
    name: 'Standard'
    capacity: 50
  }
  dependsOn: [gpt4omini]
}
```

从拥有该帐户的资源组范围模块中添加模块调用（根据实际帐户调整符号名称）：

```bicep
module additionalModels 'ai-models.bicep' = {
  name: 'additional-models'
  params: {
    openAiAccountName: openAIAccount.name
  }
}
```

不要在两个模块中都声明相同的部署。如果 AZD 入口点的范围是订阅，请从其资源组范围的子模块调用此模块，并调整相对路径。使用 `az bicep build --file <path-to-containing-module>` 构建包含此模块的模块，然后：

```bash
azd provision
az cognitiveservices account deployment list \
  --name YOUR_OPENAI_ACCOUNT --resource-group YOUR_RG \
  --query "[].{deployment:name,model:properties.model.name,version:properties.model.version,capacity:sku.capacity}" -o table
```

**成功标准：**
- [ ] 成功部署多个模型
- [ ] 应用了不同的容量设置
- [ ] 可通过 API 访问模型
- [ ] 可以从应用程序调用这两个模型

### 练习 3：实施成本监控（20 分钟）
<strong>目标</strong>：设置预算警报和成本跟踪

<strong>起点：</strong>上述预算模式和一个资源组范围的基础结构模块。使用编辑器添加此资源；从参数映射中传入 `budgetStartDate`（如果已声明该参数，则不要重复声明）。替换收件人，并确认你拥有预算写入权限。

```bicep
param budgetStartDate string
resource budget 'Microsoft.Consumption/budgets@2024-08-01' = {
  name: 'ai-monthly-budget'
  properties: {
    timePeriod: {
      startDate: budgetStartDate
    }
    timeGrain: 'Monthly'
    amount: 200
    category: 'Cost'
    notifications: {
      notification1: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 80
        contactEmails: ['your-email@example.com']
      }
      notification2: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 100
        contactEmails: ['your-email@example.com']
      }
    }
  }
}
```

```bash
# Deploy budget alert
azd provision

# Verify the budget at its resource-group scope
az rest --method get \
  --url "https://management.azure.com/subscriptions/YOUR_SUB/resourceGroups/YOUR_RG/providers/Microsoft.Consumption/budgets/ai-monthly-budget?api-version=2024-08-01"
```

预期结果：响应包含 `amount: 200`、两个阈值和你的收件人。在门户中查看成本管理中的实际费用；成本数据存在延迟，而且短时间练习期间未必会触发警报。

**成功标准：**
- [ ] 已在 Azure 中创建预算警报
- [ ] 已配置电子邮件通知
- [ ] 可以在 Azure 门户中查看成本数据
- [ ] 已妥善设置预算阈值

## 💡 常见问题

<details>
<summary><strong>如何在开发期间降低 Microsoft Foundry Models 的成本？</strong></summary>

1. <strong>查看定价</strong>：Azure OpenAI 模型并没有通用的每月免费 50,000 个令牌额度
2. <strong>合理设置容量</strong>：对于这些 Standard 文本模型，容量 `10` 通常表示 10,000 TPM，而不是 10 TPM。降低此速率限制不会降低每个令牌的价格
3. **使用 azd down**：不再积极开发时，删除临时资源（这并非解除分配）
4. <strong>缓存响应</strong>：针对重复查询实施 Redis 缓存
5. <strong>使用提示词工程</strong>：通过高效的提示词减少令牌用量

```bash
# Development configuration
azd env set AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY 10
azd provision
# Caching requires application code and infrastructure; no universal AZD toggle.
```
</details>

<details>
<summary><strong>Microsoft Foundry Models 和 OpenAI API 有什么区别？</strong></summary>

**Microsoft Foundry Models**：
- 企业安全性和合规性
- 专用网络集成
- SLA 保证
- 托管标识身份验证
- 可提供更高配额

**OpenAI API**：一个独立的提供商/API，拥有自己的模型可用性、定价、身份验证和企业连接选项。请比较当前提供的功能，而不要假设它只能通过公共互联网访问，或始终最先发布模型。

请根据组织的需求进行选择；本课程中 Azure 特定的托管标识和专用链接示例适用于托管在 Azure 上的服务，并不适用于 Foundry 目录中的每个模型/提供商。
</details>

<details>
<summary><strong>如何处理 Microsoft Foundry Models 配额超限错误？</strong></summary>

```bash
# Check current quota
az cognitiveservices usage list --location eastus2

# Try different region
azd env new quota-region-test
azd env set AZURE_LOCATION westus2
azd up

# Alternative: select the original environment before reducing capacity
# azd env select <original-environment>
azd env set AZURE_OPENAI_CAPACITY 10
azd provision

# Request quota increase
# Go to Azure Portal > Quotas > Request increase
```
</details>

<details>
<summary><strong>我可以将自己的数据与 Microsoft Foundry Models 配合使用吗？</strong></summary>

可以！使用 **Azure AI Search** 实现 RAG（检索增强生成）：

```yaml
# azure.yaml
services:
  ai:
    project: ./api
    host: containerapp
    env:
      AZURE_SEARCH_ENDPOINT: ${AZURE_SEARCH_ENDPOINT}
      AZURE_SEARCH_INDEX: ${AZURE_SEARCH_INDEX}
      AZURE_OPENAI_ENDPOINT: ${AZURE_OPENAI_ENDPOINT}
```

请参阅 [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) 模板。
</details>

<details>
<summary><strong>如何保护 AI 模型终结点？</strong></summary>

<strong>最佳实践</strong>：
1. 使用托管标识（无需 API 密钥）
2. 启用专用终结点
3. 配置网络安全组
4. 实施速率限制
5. 使用 Azure Key Vault 存储机密

```bicep
// Managed Identity authentication
resource webAppIdentity 'Microsoft.ManagedIdentity/userAssignedIdentities@2023-01-31' = {
  name: 'web-identity'
  location: location
}

resource openAIRoleAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  scope: openAIAccount
  name: guid(openAIAccount.id, webAppIdentity.id)
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '5e0bd9bd-7b93-4f28-af87-19fc36ad61bd')
    principalId: webAppIdentity.properties.principalId
  }
}
```
</details>

## 社区和支持

- **Microsoft Foundry Discord**: [#Azure 频道](https://discord.gg/microsoft-azure)
- **AZD GitHub**: [问题和讨论](https://github.com/Azure/azure-dev)
- **Microsoft Learn**: [官方文档](https://learn.microsoft.com/azure/ai-studio/)
- **Agent Skills**: [skills.sh 上的 Microsoft Foundry 技能](https://skills.sh/microsoft/github-copilot-for-azure/microsoft-foundry) - 在编辑器中安装 Azure + Foundry 智能体技能，使用 `npx skills add microsoft/github-copilot-for-azure`

---

**章节导航：**
- **📚 课程主页**: [AZD 入门](../../README.md)
- **📖 当前章节**: 第 2 章 - AI 优先开发
- **⬅️ 上一章**: [第 1 章：你的第一个项目](../chapter-01-foundation/first-project.md)
- **➡️ 下一节**: [AI 智能体](agents.md)
- **🚀 下一章**: [第 3 章：配置](../chapter-03-configuration/configuration.md)

**需要帮助？** 加入我们的社区讨论，或在代码库中提交问题。Azure AI + AZD 社区随时为你提供帮助，助你取得成功！

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->