# AI Workshop Lab：让您的 AI 解决方案可通过 AZD 部署

**章节导航：**
- **📚 课程主页**：[AZD 初学者指南](../../README.md)
- **📖 当前章节**：第 2 章 - AI 优先开发
- **⬅️ 上一章**：[AI 模型部署](ai-model-deployment.md)
- **➡️ 下一章**：[生产环境 AI 最佳实践](../chapter-08-production/production-ai-practices.md)
- **🚀 下一章**：[第 3 章：配置](../chapter-03-configuration/configuration.md)

## 工作坊概述

本动手实验将引导开发人员了解如何使用 Azure Developer CLI (AZD) 部署现有 AI 模板。您将学习使用 Microsoft Foundry 服务进行生产环境 AI 部署的基本模式。

> **发布审查（2026-11-04）：** 已根据 `azd` `1.37.2` 发布版和所链接示例的当前配置，检查 AZD 命令指南和示例配置名称。这是文档审查，并非实时部署验证。RAG 实验不需要代理扩展；对于代理评估，请使用单独的 `azure.ai.evaluations` 扩展和[当前评估工作流](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks)，而不要使用旧版代理评估命令。

**时长：** 2-3 小时  
**级别：** 中级  
**先决条件：** 具备基本的 Azure 知识，熟悉 AI/ML 概念

## 🎓 学习目标

完成本工作坊后，您将能够：
- ✅ 浏览现有 AI AZD 模板，并规划将您自己的应用程序转换为 AZD 模板
- ✅ 使用 AZD 配置 Microsoft Foundry 服务
- ✅ 为 AI 服务实现安全的凭据管理
- ✅ 部署包含监视功能的 AI 参考应用程序
- ✅ 排查常见的 AI 部署问题

## 先决条件

### 必需工具
- 已安装 [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
- 已安装 [Azure CLI](https://docs.microsoft.com/cli/azure/install-azure-cli)
- 已安装 [Git](https://git-scm.com/)
- 代码编辑器（推荐使用 VS Code）

这些命令块使用 Bash 语法（包括续行和 `grep`）。在 Windows 上，请使用 Git Bash/WSL，或将其转换为 PowerShell 命令。还要安装[示例的本地环境设置](https://github.com/Azure-Samples/azure-search-openai-demo#local-environment)中列出的语言、包管理器和容器工具。

### Azure 资源
- Azure 订阅，具有资源预配和角色分配权限（仅有 Contributor 角色无法创建 RBAC 分配；请使用获授权的角色管理员或示例文档中说明的等效方式）
- 有权使用 Microsoft Foundry Models 服务（或能够申请访问权限）
- 创建资源组的权限

### 知识先决条件
- 对 Azure 服务有基本了解
- 熟悉命令行界面
- 了解基本 AI/ML 概念（API、模型、提示）

## 实验设置

### 步骤 1：准备环境

1. **验证工具是否已安装：**
```bash
# Check AZD installation
azd version

# Check Azure CLI
az --version

# Login to Azure for AZD workflows
azd auth login

# Login to Azure CLI only if you plan to run az commands during diagnostics
az login
```

如果您需要在多个租户之间操作，或系统未自动检测到您的订阅，请使用 `azd auth login --tenant-id <tenant-id>` 重试。

2. **克隆工作坊存储库：**
```bash
git clone https://github.com/Azure-Samples/azure-search-openai-demo
cd azure-search-openai-demo
```

## 模块 1：了解 AI 应用的 AZD 结构

### AI 就绪 AZD 模板剖析

浏览 AI 就绪 AZD 模板中的关键文件：

```
azure-search-openai-demo/
├── azure.yaml              # AZD configuration
├── infra/                   # Infrastructure as Code
│   ├── main.bicep          # Main infrastructure template
│   ├── main.parameters.json # Environment parameters
│   ├── core/               # Shared infrastructure modules
│   └── app/                # Application-specific infrastructure
├── app/                    # Backend, frontend, and optional ingestion functions
├── scripts/               # Deployment scripts
└── .azure/               # AZD environment files
```

已检出的示例可能会有所变化；`.azure/` 会在环境初始化后出现，不一定存在于刚克隆的目录中。请检查实际检出的内容，而不要为了符合此示意图而创建缺失的目录。

### **实验练习 1.1：浏览配置**

1. **检查 azure.yaml 文件：**
```bash
cat azure.yaml
```

**要查看的内容：**
- AI 组件的服务定义
- 环境变量映射
- 主机配置

2. **查看 main.bicep 基础结构：**
```bash
cat infra/main.bicep
```

**要识别的关键 AI 模式：**
- Microsoft Foundry Models 服务预配
- Azure AI Search 集成
- 安全密钥管理
- 网络安全配置

### **讨论要点：这些模式为何对 AI 很重要**

- <strong>服务依赖项</strong>：AI 应用通常需要多个服务协同工作
- <strong>安全性</strong>：API 密钥和终结点需要安全管理
- <strong>可伸缩性</strong>：AI 工作负载具有独特的扩展要求
- <strong>成本管理</strong>：如果配置不当，AI 服务的成本可能很高

## 模块 2：部署您的第一个 AI 应用程序

### 步骤 2.1：初始化环境

1. **创建新的 AZD 环境：**
```bash
azd env new myai-workshop
```

2. **设置所需参数：**
```bash
# Set your preferred Azure region
azd env set AZURE_LOCATION eastus

# Optional: select a chat model supported by your region and quota
azd env set AZURE_OPENAI_CHATGPT_MODEL gpt-4.1-mini
```

### 步骤 2.2：部署基础结构和应用程序

1. **使用 AZD 部署：**
```bash
azd up
```

**`azd up` 期间会发生什么：**
- ✅ 预配 Microsoft Foundry Models 服务
- ✅ 创建 Azure AI Search 服务
- ✅ 为后端和捆绑的前端设置 Azure Container Apps（当前示例默认配置）
- ✅ 配置网络和安全性
- ✅ 部署应用程序代码
- ✅ 设置监视和日志记录

2. <strong>监视部署进度</strong>，并记录正在创建的资源。

### 步骤 2.3：验证部署

1. **检查已部署的资源：**
```bash
azd show
```

2. **打开已部署的应用程序：**
```bash
azd show
```

打开 `azd show` 输出中显示的 Web 终结点。

3. **测试 AI 功能：**
   - 导航到 Web 应用程序
   - 尝试示例查询
   - 验证 AI 响应是否正常

### **实验练习 2.1：故障排除练习**

<strong>场景</strong>：部署已成功，但 AI 没有响应。

**要检查的常见问题：**
1. <strong>身份验证</strong>：验证托管标识和角色分配；只有在您有意启用基于密钥的身份验证时才检查 API 密钥
2. <strong>模型可用性</strong>：检查您的区域是否支持该模型
3. <strong>网络连接</strong>：确保服务能够相互通信
4. **RBAC 权限**：验证应用是否可以访问 OpenAI

**调试命令：**
```bash
# Check environment variables
azd env get-values

# Open the selected environment's logging view
azd monitor --logs

# Check OpenAI deployment status
az cognitiveservices account deployment list --name YOUR_OPENAI_NAME --resource-group YOUR_RG
```

## 模块 3：根据需求自定义 AI 应用程序

### 步骤 3.1：修改 AI 配置

1. **更新 OpenAI 模型：**
```bash
# Change to a different model (if available in your region)
azd env set AZURE_OPENAI_CHATGPT_MODEL gpt-4.1

# Apply the model infrastructure change, then deploy the application
azd up
```

2. **添加其他 AI 服务：**

编辑 `infra/main.bicep` 以添加 Document Intelligence：

以下是说明性片段，并非完整模板。示例可能已经预配了文档处理服务：添加重复资源之前，请检查其当前基础结构。自定义添加内容需要连接输出、标识和应用程序配置。

```bicep
// Add to main.bicep
resource documentIntelligence 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: 'doc-intel-${uniqueString(resourceGroup().id)}'
  location: location
  kind: 'FormRecognizer'
  sku: {
    name: 'F0'  // Free tier for workshop
  }
  properties: {
    customSubDomainName: 'doc-intel-${uniqueString(resourceGroup().id)}'
  }
}
```

### 步骤 3.2：特定于环境的配置

<strong>最佳实践</strong>：为开发环境和生产环境使用不同的配置。

1. **创建生产环境：**
```bash
azd env new myai-production
```

2. **设置特定于生产环境的参数：**
```bash
# Use the sample's actual Search SKU parameter
azd env set AZURE_SEARCH_SERVICE_SKU standard

# Enable private endpoints using the sample's parameter
azd env set AZURE_USE_PRIVATE_ENDPOINT true
```

这些名称来自示例的 [main.parameters.json](https://github.com/Azure-Samples/azure-search-openai-demo/blob/main/infra/main.parameters.json)。`azd env set` 会存储一个值，但不会让任意变量生效：模板必须使用该变量。禁用公共访问之前，请查看示例的[网络隔离指南](https://github.com/Azure-Samples/azure-search-openai-demo/blob/main/docs/deploy_private.md)，并使用 `azd up` 应用基础结构更改。仅凭 OpenAI SKU `S0` 无法确定模型吞吐量；模型部署类型和容量也会产生影响。

### **实验练习 3.1：成本优化**

<strong>挑战</strong>：将模板配置为适用于经济高效的开发。

**任务：**
1. 选择可随时销毁的工作坊环境：`azd env select myai-workshop`。
2. 从 `infra/main.parameters.json` 和所选环境中记录当前 Search SKU 和模型容量。
3. 确认模型/区域配额后，使用以下受支持的输入：
   ```bash
   azd env set AZURE_SEARCH_SERVICE_SKU basic
   azd env set AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY 10
   azd up
   ```
4. 在门户中验证 Search SKU 和部署容量，并使用定价计算器估算差异。请勿预期计费数据会立即更新。

**成功标准：** Search 使用 Basic，聊天部署具有所请求且受支持的容量，并且应用仍能回答示例问题。容量 `10` 是速率限制分配，而非令牌价格折扣。Search 层级的更改可能受到限制或需要重新创建；请勿在生产资源上进行试验。F0 是特定于服务的层级，并非 Azure OpenAI 模型 SKU。

## 模块 4：安全性和生产环境最佳实践

### 步骤 4.1：安全的凭据管理

<strong>当前挑战</strong>：许多 AI 应用会将 API 密钥硬编码，或使用不安全的存储方式。

**AZD 解决方案**：托管标识 + Key Vault 集成。

1. **查看模板中的安全配置：**
```bash
# Look for Key Vault and Managed Identity configuration
grep -r "keyVault\|managedIdentity" infra/
```

2. **验证托管标识是否正常工作：**
```bash
# For the sample's default Container Apps host
az containerapp identity show --name YOUR_CONTAINER_APP_NAME --resource-group YOUR_RG
```

### 步骤 4.2：网络安全

1. <strong>启用专用终结点</strong>，并使用示例支持的网络配置（如果尚未配置）。

对于您自己的模板，以下说明性片段展示了 OpenAI 终结点连接。它还需要 VNet、专用 DNS 配置和应用程序连接；请勿将其原样粘贴到示例中，因为示例已经包含专用终结点模块：
```bicep
// Private endpoint for OpenAI
resource openAIPrivateEndpoint 'Microsoft.Network/privateEndpoints@2023-04-01' = {
  name: 'pe-openai-${uniqueString(resourceGroup().id)}'
  location: location
  properties: {
    subnet: {
      id: vnet.properties.subnets[0].id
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

### 步骤 4.3：监视和可观测性

1. **配置 Application Insights：**
```bash
# Application Insights should be automatically configured
# Check the configuration:
az monitor app-insights component show --app YOUR_APP_INSIGHTS_NAME --resource-group YOUR_RG
```

2. **启用示例的 Application Insights 集成：**
```bash
azd env set AZURE_USE_APPLICATION_INSIGHTS true
azd up
azd monitor --overview
```

示例的检测功能会发出遥测数据；任意的 `OPENAI_MONITOR_ENABLED` 设置都不会启用 AI 指标。请检查模型调用、延迟、故障和令牌使用情况的跟踪信息，并避免记录敏感提示或响应。

### **实验练习 4.1：安全审计**

<strong>任务</strong>：根据安全最佳实践检查您的部署。

**检查清单：**
- [ ] 代码或配置中没有硬编码的机密信息
- [ ] 使用托管标识进行服务到服务的身份验证
- [ ] 使用 Key Vault 存储敏感配置
- [ ] 正确限制网络访问
- [ ] 已启用监视和日志记录

## 模块 5：转换您自己的 AI 应用程序

### 步骤 5.1：评估工作表

<strong>转换应用之前</strong>，请回答以下问题：

1. **应用程序架构：**
   - 您的应用使用哪些 AI 服务？
   - 它需要哪些计算资源？
   - 它是否需要数据库？
   - 服务之间有哪些依赖关系？

2. **安全要求：**
   - 您的应用会处理哪些敏感数据？
   - 您有哪些合规性要求？
   - 您是否需要专用网络？

3. **扩展要求：**
   - 您预计的负载是多少？
   - 您是否需要自动缩放？
   - 是否有区域要求？

### 步骤 5.2：创建 AZD 模板

**按照此模式转换您的应用：**

**仅搭建框架：** 本节不提供 API/Web 应用程序源代码、主机基础结构、模型部署、标识/RBAC 或完整的 `main.parameters.json`。资源组范围的 Bicep 示例演示了模块组合；典型的 AZD 订阅范围入口点必须创建资源组，并在该范围内调用此模板。仅复制这些片段后，不要指望 `azd up` 能部署完整应用。若要使用可运行的基线，请继续使用模块 1 中的 RAG 模板。

1. **创建基本结构：**
```bash
mkdir my-ai-app-azd
cd my-ai-app-azd

# Initialize AZD template
azd init --template minimal .
```

2. **创建 azure.yaml：**
```yaml
# Metadata
name: my-ai-app
metadata:
  template: my-ai-app-template@0.0.1-beta

# Services definition
services:
  api:
    project: ./api
    host: containerapp
  web:
    project: ./web
    host: staticwebapp
    
# Hooks for custom deployment logic  
hooks:
  predeploy:
    shell: sh
    run: echo "Preparing AI models..."
```

3. **创建基础结构模板：**

**infra/main.bicep** - 主模板：
```bicep
@description('Primary location for all resources')
param location string = resourceGroup().location

@description('Name of the OpenAI service')
param openAIServiceName string = 'openai-${uniqueString(resourceGroup().id)}'

// Your AI services here
module openAI 'modules/openai.bicep' = {
  name: 'openai'
  params: {
    name: openAIServiceName
    location: location
  }
}
```

**infra/modules/openai.bicep** - OpenAI 模块：
```bicep
@description('Name of the OpenAI service')
param name string

@description('Location for the OpenAI service')
param location string

resource openAIAccount 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: name
  location: location
  kind: 'OpenAI'
  sku: {
    name: 'S0'
  }
  properties: {
    customSubDomainName: name
    disableLocalAuth: true
  }
}

output endpoint string = openAIAccount.properties.endpoint
output name string = openAIAccount.name
```

### **实验练习 5.1：模板创建挑战**

<strong>挑战</strong>：为文档处理 AI 应用创建 AZD 模板。

**要求：**
- 用于内容分析的 Microsoft Foundry Models
- 用于 OCR 的 Document Intelligence
- 用于文档上传的存储帐户
- 用于处理逻辑的 Function App
- 用于用户界面的 Web 应用

**加分项：**
- 添加适当的错误处理
- 包含成本估算
- 设置监视仪表板

## 模块 6：排查常见问题

### 常见部署问题

#### 问题 1：OpenAI 服务配额超限
**症状：** 部署因配额错误而失败
**解决方案：**
```bash
# Check current quotas
az cognitiveservices usage list --location eastus

# Request quota increase, OR try a new disposable environment in another region.
# Azure resources cannot be relocated merely by changing AZURE_LOCATION.
azd env new myai-quota-test
azd env set AZURE_LOCATION westus2
azd up
```

#### 问题 2：该区域不提供此模型
**症状：** AI 响应失败或模型部署出错
**解决方案：**
```bash
# Check model availability by region
az cognitiveservices model list --location eastus

# Update to available model
azd env set AZURE_OPENAI_CHATGPT_MODEL gpt-4.1-mini
azd up
```

#### 问题 3：权限问题
**症状：** 调用 AI 服务时出现 403 Forbidden 错误
**解决方案：**
```bash
# Check role assignments
az role assignment list --scope /subscriptions/YOUR_SUB/resourceGroups/YOUR_RG

# Add missing roles
az role assignment create \
  --assignee YOUR_PRINCIPAL_ID \
  --role "Cognitive Services OpenAI User" \
  --scope /subscriptions/YOUR_SUB/resourceGroups/YOUR_RG
```

### 性能问题

#### 问题 4：AI 响应缓慢
**调查步骤：**
1. 在 Application Insights 中检查性能指标
2. 在 Azure 门户中查看 OpenAI 服务指标
3. 验证网络连接和延迟

**解决方案：**
- 为常见查询实施缓存
- 根据您的使用场景选择适当的 OpenAI 模型
- 仅在检查模型 RPM/TPM 限制后扩展应用程序副本；Azure OpenAI 部署没有通用的数据库式“读取副本”设置

### **实验练习 6.1：调试挑战**

<strong>场景</strong>：部署已成功，但应用程序返回 500 错误。

**调试任务：**
1. 检查应用程序日志
2. 验证服务连接
3. 测试身份验证
4. 查看配置

**要使用的工具：**
- `azd show` 用于部署概览
- Azure 门户，用于查看详细的服务日志
- Application Insights，用于应用程序遥测

## 模块 7：监控与优化

### 步骤 7.1：设置全面监控

1. **创建自定义仪表板：**

导航到 Azure 门户并创建一个仪表板，其中包含：
- OpenAI 请求数和延迟
- 应用程序错误率
- 资源利用率
- 成本跟踪

2. **设置警报：**
```bash
# Failed-request count on the Application Insights component (not a percentage)
az monitor metrics alert create \
  --name "AI-App-Failed-Requests" \
  --resource-group YOUR_RG \
  --scopes YOUR_APPLICATION_INSIGHTS_RESOURCE_ID \
  --condition "count requests/failed > 10" \
  --window-size 5m \
  --evaluation-frequency 1m \
  --description "More than 10 failed requests in five minutes"
```

验证该组件是否会发出请求遥测数据；如果需要通知，请添加操作组。此指标是计数，而不是故障百分比；要设置比率警报，需要使用合适的查询和分母。

### 步骤 7.2：成本优化

1. **分析当前成本：**
```bash
# Set a recent reporting window supported by your billing account.
az consumption usage list --start-date YYYY-MM-DD --end-date YYYY-MM-DD
```

替换日期占位符。消耗 API 的支持情况因计费协议而异；如果无法获取使用详情，请在门户中使用 Cost Management。成本数据有延迟，并非实时测试依据。

2. **实施成本控制：**
- 设置预算警报
- 使用自动缩放策略
- 实施请求缓存
- 监控 OpenAI 的令牌用量

### **实验练习 7.1：性能优化**

<strong>任务</strong>：优化 AI 应用程序的性能和成本。

**需要改进的指标：**
- 将平均响应时间缩短 20%
- 将月度成本降低 15%
- 定义 99.9% 的可用性 SLO 和测量窗口（短期实验无法证明月度正常运行时间）

**可尝试的策略：**
- 实施响应缓存
- 优化提示以提高令牌效率
- 使用合适的计算 SKU
- 设置适当的自动缩放

## 最终挑战：端到端实施

### 挑战场景

这是一个<strong>可选的架构/设计挑战</strong>，并非提供了可运行的练习或生产认证。提出一个 AI 驱动的客户服务聊天机器人方案，并记录哪些要求需要进一步实施和提供证据：

**功能性要求：**
- 用于客户交互的 Web 界面
- 集成 Microsoft Foundry Models 以生成回复
- 使用 Azure AI Search 搜索文档
- 与现有客户数据库集成
- 支持多种语言

**非功能性要求：**
- 支持 1000 个并发用户
- 99.9% 正常运行时间 SLA
- 符合 SOC 2
- 成本低于 $500/月
- 部署到多个环境（dev、staging、prod）

这些是假设的利益相关者约束条件，并非能够同时保证的结果。估算成本前，请定义请求速率、提示/输出大小和会话时长；1,000 个并发用户并不能确定工作负载，也无法证明 $500 的预算可行。SOC 2 是组织级别的审计结果，而不是通过启用 AZD 模板就能实现的功能。识别权衡，并根据证据拒绝不可行的约束条件。

### 实施步骤

1. <strong>设计架构</strong>
2. **创建 AZD 模板**
3. <strong>实施安全措施</strong>
4. <strong>设置监控和警报</strong>
5. <strong>创建部署管道</strong>
6. <strong>记录解决方案</strong>

### 评估标准

- ✅ <strong>功能性</strong>：是否展示了已实施的功能，并明确说明了剩余差距？
- ✅ <strong>安全性</strong>：是否实施了最佳实践？
- ✅ <strong>可扩展性</strong>：能否处理相应负载？
- ✅ <strong>可维护性</strong>：代码和基础设施是否组织良好？
- ✅ <strong>成本</strong>：是否在预算范围内？

## 其他资源

### Microsoft 文档
- [Azure Developer CLI 文档](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Microsoft Foundry Models 服务文档](https://learn.microsoft.com/azure/cognitive-services/openai/)
- [Microsoft Foundry 文档](https://learn.microsoft.com/azure/ai-studio/)

### 示例模板
- [Microsoft Foundry Models 聊天应用](https://github.com/Azure-Samples/azure-search-openai-demo)
- [OpenAI 聊天应用快速入门](https://github.com/Azure-Samples/openai-chat-app-quickstart)
- [Contoso 聊天](https://github.com/Azure-Samples/contoso-chat)

### 社区资源
- [Microsoft Foundry Discord](https://discord.gg/microsoft-azure)
- [Azure Developer CLI GitHub](https://github.com/Azure/azure-dev)
- [精选 AZD 模板](https://azure.github.io/awesome-azd/)

## 🎓 完成检查点

恭喜！你已完成 AI Workshop Lab。现在，你应该能够：

- ✅ 说明如何将现有 AI 应用程序改编为 AZD 模板
- ✅ 部署并测试 AI 参考应用程序
- ✅ 为 AI 工作负载实施安全最佳实践
- ✅ 监控和优化 AI 应用程序性能
- ✅ 排查常见部署问题

<strong>清理：</strong>运行 `azd env list`，选择本实验中创建的每个一次性环境（`myai-workshop`，以及在已部署的情况下选择 `myai-production`/`myai-quota-test`），并在每个环境中运行 `azd down`。查看删除计划；仅删除环境的本地配置并不会删除 Azure 资源。除非你了解不可逆的软删除资源移除操作，否则请避免使用 `--purge`。

### 后续步骤
1. 将这些模式应用于你自己的 AI 项目
2. 向社区贡献模板
3. 加入 Microsoft Foundry Discord 获取持续支持
4. 探索多区域部署等高级主题

---

<strong>研讨会反馈</strong>：请在 [Microsoft Foundry Discord #Azure 频道](https://discord.gg/microsoft-azure)分享你的体验，帮助我们改进本研讨会。

---

**章节导航：**
- **📚 课程主页**：[AZD 初学者指南](../../README.md)
- **📖 当前章节**：第 2 章 - AI 优先开发
- **⬅️ 上一章**：[AI 模型部署](ai-model-deployment.md)
- **➡️ 下一章**：[生产环境 AI 最佳实践](../chapter-08-production/production-ai-practices.md)
- **🚀 下一章**：[第 3 章：配置](../chapter-03-configuration/configuration.md)

<strong>需要帮助？</strong>加入我们的社区，获取有关 AZD 和 AI 部署的支持并参与讨论。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->