# 你的第一个项目 - 实战教程

**章节导航:**
- **📚 课程主页**: [AZD 初学者指南](../../README.md)
- **📖 当前章节**: 第 1 章 - 基础与快速入门
- **⬅️ 上一章**: [安装与设置](installation.md)
- **➡️ 下一章**: [使用你自己的应用](bring-your-own-app.md)
- **🚀 下一章**: [第 2 章：AI 优先开发](../chapter-02-ai-development/microsoft-foundry-integration.md)

## 简介

欢迎开始你的第一个 Azure Developer CLI 项目! 你将部署一个待办事项应用，其中包含 React 前端、Node.js API 和 Azure Cosmos DB。该模板沿用了历史名称 `todo-nodejs-mongo`；其当前基础设施使用 Cosmos DB for NoSQL，因此请检查下载的 README 和 `infra/` ，不要仅凭名称推断数据库 API。

> 审阅依据： `azd 1.37.2` 以及 2026 年 11 月的公开模板。以下示例使用 Bash；提取 JSON 还需要 `jq`。本次审阅期间未执行 Azure 部署，部署会产生费用。

> **已归档模板公告 (2026-12-10):** 本历史演练中使用的外部 `todo-*` 仓库
> 现已归档。其依赖项/运行时
> 兼容性未经本课程当前示例测试验证。若要进行受维护的首次部署，请遵循
> 维护中的首次部署指南：
> [本地 Flask API 演练](../../examples/container-app/simple-flask-api/README.md).
> 请勿将下面的旧模板命令视为当前推荐方案。

## 学习目标

完成本教程后，你将能够：
- 掌握使用模板初始化 azd 项目的工作流程
- 了解 Azure Developer CLI 项目结构和配置文件
- 执行完整的应用部署并预配基础设施
- 实施应用更新和重新部署策略
- 管理用于开发和暂存的多个环境
- 应用资源清理和成本管理实践

## 学习成果

完成后，你将能够：
- 独立从模板初始化和配置 azd 项目
- 有效浏览和修改 azd 项目结构
- 使用单条命令将全栈应用部署到 Azure
- 排查常见部署问题和身份验证问题
- 管理用于不同部署阶段的多个 Azure 环境
- 为应用更新实施持续部署工作流

## 开始使用

### 先决条件清单
- ✅ 已安装 Azure Developer CLI ([安装指南](installation.md))
- ✅ 已完成 AZD 身份验证，使用 `azd auth login`
- ✅ 系统中已安装 Git
- ✅ Node.js 22 LTS (或下载模板所需的受支持版本)
- ✅ Visual Studio Code (推荐)

继续之前，请在仓库根目录运行设置验证程序：

**Windows:** `./validate-setup.ps1`

**macOS / Linux:** `bash ./validate-setup.sh`

### 验证设置
```bash
# Check azd installation
azd version

# Check AZD authentication
azd auth login --check-status
```

### 验证可选的 Azure CLI 身份验证

```bash
az account show
```

### 检查 Node.js 版本
```bash
node --version
```

## 步骤 1：选择并初始化模板

我们从一个广受欢迎的待办事项应用模板开始，其中包含 React 前端和 Node.js API 后端。

```bash
# Browse available templates
azd template list

# Initialize the todo app template
mkdir my-first-azd-app
cd my-first-azd-app
azd init --template todo-nodejs-mongo .

# Follow the prompts:
# - Enter an environment name: "dev"
# - Choose a subscription (if you have multiple)
# - Choose a region: "East US 2" (or your preferred region)
```

### 刚才发生了什么？
- 已将模板代码下载到本地目录
- 创建了一个 `azure.yaml` 文件，其中包含服务定义
- 在 `infra/` 目录中设置了基础设施代码
- 创建了环境配置

## 步骤 2：浏览项目结构

我们来看看 azd 为我们创建了什么：

```bash
# View the project structure
tree /f   # Windows
# or
find . -type f | head -20   # macOS/Linux
```

你应该会看到：
```
my-first-azd-app/
├── .azure/
│   ├── config.json              # Selected local environment
│   └── dev/                     # Environment-specific files
├── .devcontainer/               # Development container config
├── .github/workflows/           # GitHub Actions CI/CD
├── .vscode/                     # VS Code settings
├── infra/                       # Infrastructure as code (Bicep)
│   ├── main.bicep              # Main infrastructure template
│   ├── main.parameters.json     # Parameters for deployment
│   └── app/                    # Application infrastructure modules
├── src/
│   ├── api/                    # Node.js backend API
│   │   ├── src/               # API source code
│   │   └── package.json       # Node.js dependencies
│   └── web/                   # React frontend
│       ├── src/               # React source code
│       └── package.json       # React dependencies
├── azure.yaml                  # azd project configuration
└── README.md                   # Project documentation
```

### 需要了解的关键文件

**azure.yaml** - azd 项目的核心：
```bash
# View the project configuration
cat azure.yaml
```

**infra/main.bicep** - 基础设施定义：
```bash
# View the infrastructure code
head -30 infra/main.bicep
```

## 步骤 3：自定义项目 (可选)

部署之前，你可以自定义应用：

### 修改前端
```bash
# Open the React app component
code src/web/src/layout/header.tsx
```

进行一项简单更改：
```tsx
// Replace the existing <Text variant="xLarge">ToDo</Text> element
<Text variant="xLarge">My Awesome Todo App</Text>
```

### 配置环境变量
```bash
# Set custom environment variables
azd env set WEBSITE_TITLE "My First AZD App"
azd env set API_VERSION "v1.18"
# View all environment variables
azd env get-values
```

这两个自定义值仅用于演示本地存储。原始模板不会使用 `WEBSITE_TITLE` 或 `API_VERSION`，因此它们不会改变应用。上面明确进行的源代码编辑会更改显示的标题。

## 步骤 4：部署到 Azure

现在开始激动人心的部分——将所有内容部署到 Azure!

```bash
# Deploy infrastructure and application
azd up

# This command will:
# 1. Provision Azure resources (App Service, Cosmos DB, etc.)
# 2. Build your application
# 3. Deploy to the provisioned resources
# 4. Display the application URL
```

### 部署期间会发生什么？

此工作流会预配基础设施并打包/部署代码。可以通过 `workflows.up` 在 `azure.yaml`中自定义具体顺序；此模板指定先预配再部署。不要假定所有模板的阶段顺序都相同。

### 预期输出
```
Packaging services (azd package)

SUCCESS: Your up workflow to provision and deploy to Azure completed in 4 minutes 32 seconds.

You can view the resources created under the resource group rg-my-first-azd-app-dev in the Azure portal:
https://portal.azure.com/#@/resource/subscriptions/{subscription-id}/resourceGroups/rg-my-first-azd-app-dev

Navigate to the Todo app at:
https://app-web-abc123def.azurewebsites.net
```

## 步骤 5：测试应用

### 访问应用
单击部署输出中提供的 URL，也可以随时获取该地址：
```bash
# Get application endpoints
azd show

# Open the application in your browser
azd show --output json | jq -er '.services.web.ingressUrl'
```

### 测试待办事项应用
1. <strong>添加待办事项</strong> - 单击“Add Todo”并输入任务
2. <strong>标记为已完成</strong> - 勾选已完成的事项
3. <strong>删除事项</strong> - 删除不再需要的待办事项

### 监视应用
```bash
# Open Azure portal for your resources
azd monitor

# View application logs
azd monitor --logs

# View live metrics
azd monitor --live
```

### ✅ 验证部署

继续之前，请完成此快速检查清单，确认所有内容确实正常运行——不要想当然地认为“部署成功”就意味着“应用可用”：

```bash
# 1. Confirm the endpoint exists and is reachable
azd show

# 2. Smoke-test the endpoint (expects HTTP 200)
WEB_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
curl --fail --show-error --location "$WEB_URL"

# 3. Test the API's actual list route (the template has no /health route)
API_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')
curl --fail --show-error "$API_URL/lists"
```

**满足以下条件即可视为部署已通过验证:**
- ✅ `azd show` 列出可访问的终结点 URL
- ✅ URL 可在浏览器中打开，且不会出错
- ✅ 核心功能正常 (添加/完成/删除待办事项)
- ✅ `azd monitor --logs` 显示收到的请求，且没有意外错误

如果任何检查未通过，请跳转到 [第 7 章：故障排除](../chapter-07-troubleshooting/README.md).

## 步骤 6：进行更改并重新部署

我们来进行一项更改，看看更新有多简单：

### 修改 API
```bash
# Edit the API code
code src/api/src/routes/lists.ts
```

添加自定义响应标头：
```javascript
// Find a route handler and add:
res.header('X-Powered-By', 'Azure Developer CLI');
```

### 仅部署代码更改
```bash
# Deploy only the application code (skip infrastructure)
azd deploy

# This is much faster than 'azd up' since infrastructure already exists
```

## 步骤 7：管理多个环境

创建暂存环境，以便在生产环境之前测试更改：

```bash
# Create a new staging environment
azd env new staging

# Deploy to staging
azd up

# Switch back to dev environment
azd env select dev

# List all environments
azd env list
```

### 环境比较
```bash
# View dev environment
azd env select dev
azd show

# View staging environment  
azd env select staging
azd show
```

## 步骤 8：清理资源

完成试验后，请进行清理，以避免持续产生费用：

```bash
# Review and delete BOTH environments created in this tutorial
azd down --environment dev
azd down --environment staging

# Automation alternative for a selected disposable environment:
# azd down --environment dev --force --purge
# --purge affects supported soft-deleted Azure resources, not local .azure files.
```

## 经典应用与 AI 应用：工作流程相同

你刚刚部署了一个传统 Web 应用。但如果要部署 AI 应用呢？比如由 Microsoft Foundry Models 支持的聊天应用？

好消息是： **工作流程完全相同.**

| 步骤 | 经典待办事项应用 | AI 聊天应用 |
|------|-----------------|-------------|
| 初始化 (空目录) | `azd init --template todo-nodejs-mongo .` | `azd init --template azure-search-openai-demo .` |
| 身份验证 | `azd auth login` | `azd auth login` |
| 部署 | `azd up` | `azd up` |
| 监视 | `azd monitor` | `azd monitor` |
| 清理 | `azd down --force --purge` | `azd down --force --purge` |

生命周期命令相同，但先决条件不同。AI 模板可能需要模型访问权限、区域配额、数据引入和额外配置。部署前请阅读其 README； `azd up` 无法补足缺失的权限或配额。

这是 azd 的核心原则： **一个工作流程，适用于任何工作负载.** 你在本教程中练习的技能——初始化、部署、监视、重新部署和清理——同样适用于 AI 应用和代理。

---

## 你学到的内容

恭喜! 你已成功完成：
- ✅ 从模板初始化 azd 项目
- ✅ 浏览项目结构和关键文件
- ✅ 将全栈应用部署到 Azure
- ✅ 修改代码并重新部署
- ✅ 管理多个环境
- ✅ 清理资源

## 🎯 技能验证练习

### 练习 1：部署其他模板 (15 分钟)
<strong>目标</strong>: 展示对 azd init 和部署工作流程的掌握程度

```bash
# Try Python + MongoDB stack
mkdir todo-python && cd todo-python
azd init --template todo-python-mongo .
azd up

# Verify deployment
azd show
curl --fail "$(azd show --output json | jq -er '.services.web.ingressUrl')"

# Clean up
azd down --force --purge
```

**成功标准:**
- [ ] 应用部署成功，且没有错误
- [ ] 可在浏览器中访问应用 URL
- [ ] 应用运行正常 (添加/移除待办事项)
- [ ] 成功清理所有资源

### 练习 2：自定义配置 (20 分钟)
<strong>目标</strong>: 练习存储本地环境值，同时避免将其误认为运行时配置

```bash
# Return to your original my-first-azd-app directory first

# Create custom environment
azd env new custom-config

# Set custom variables
azd env set APP_TITLE "My Custom Todo App"
azd env set API_VERSION "2.0.0"
azd env set ENABLE_DEBUG "true"

# Verify variables
azd env get-values | grep APP_TITLE

# Check one value exactly; expected: My Custom Todo App
azd env get-value APP_TITLE
```

**成功标准:**
- [ ] 成功创建自定义环境
- [ ] 设置并可读取环境变量
- [ ] `azd env get-value APP_TITLE` 输出 `My Custom Todo App`
- [ ] 能够解释为何这些值不会更改原始应用，除非代码/或基础设施使用这些值

### 练习 3：多环境工作流程 (25 分钟)
<strong>目标</strong>: 掌握环境管理和部署策略

```bash
# Create dev environment
azd env new dev-$(whoami)
azd env set ENVIRONMENT_TYPE dev
azd env set LOG_LEVEL debug
azd up

# Note dev URL
DEV_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
echo "Dev: $DEV_URL"

# Create staging environment
azd env new staging-$(whoami)
azd env set ENVIRONMENT_TYPE staging
azd env set LOG_LEVEL info
azd up

# Note staging URL
STAGING_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
echo "Staging: $STAGING_URL"

# Compare environments
azd env list

# Test both environments
curl --fail "$DEV_URL"
curl --fail "$STAGING_URL"

# Clean up both
azd env select dev-$(whoami) && azd down --force --purge
azd env select staging-$(whoami) && azd down --force --purge
```

**成功标准:**
- [ ] 创建了两个配置不同的环境
- [ ] 两个环境均成功部署
- [ ] 能够使用以下命令在环境之间切换： `azd env select`
- [ ] 不同环境中的环境变量各不相同
- [ ] 成功清理两个环境

## 📊 你的进度

<strong>投入时间</strong>: ~60-90 分钟  
<strong>掌握的技能</strong>:
- ✅ 基于模板初始化项目
- ✅ Azure 资源预配
- ✅ 应用部署工作流
- ✅ 环境管理
- ✅ 配置管理
- ✅ 资源清理和成本管理

<strong>更进一步</strong>: 你已准备好学习 [配置指南](../chapter-03-configuration/configuration.md) ，了解高级配置模式!

## 常见问题排查

### 身份验证错误
```bash
# Re-authenticate with azd (az login does not refresh azd's default credentials)
azd auth login

# Verify the selected environment's subscription
azd env get-value AZURE_SUBSCRIPTION_ID
```

### 部署失败
```bash
# Enable debug logging
azd up --debug

# View application logs in Azure
azd monitor --logs

# For Container Apps, use Azure CLI:
# az containerapp logs show --name <app-name> --resource-group <rg-name> --follow
```

### 资源名称冲突
```bash
# Use a unique environment name
azd env new dev-$(whoami)-$(date +%s)
```

### 端口/网络问题
```bash
# Check if ports are available
netstat -an | grep :3000
netstat -an | grep :3100
```

## 后续步骤

现在你已完成第一个项目，可以继续探索以下高级主题：

### 1. 自定义基础设施
- [基础设施即代码](../chapter-04-infrastructure/provisioning.md)
- [添加数据库基础设施](../chapter-04-infrastructure/provisioning.md#%EF%B8%8F-database-provisioning)

### 2. 设置 CI/CD
- [部署指南](../chapter-04-infrastructure/deployment-guide.md) - 完整的 CI/CD 工作流
- [Azure Developer CLI 文档](https://learn.microsoft.com/azure/developer/azure-developer-cli/configure-devops-pipeline) - 流水线配置

### 3. 生产环境最佳实践
- [部署指南](../chapter-04-infrastructure/deployment-guide.md) - 安全性、性能和监视

### 4. 探索更多模板
```bash
# Browse templates by category
azd template list --filter web
azd template list --filter api
azd template list --filter database

# Try different technology stacks
# Choose ONE in a new empty directory, not all three in the same project
azd init --template todo-python-mongo .
# azd init --template todo-csharp-sql .
# azd init --template todo-java-mongo .
```

## 其他资源

### 学习资料
- [Azure Developer CLI 文档](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure 架构中心](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure Well-Architected Framework](https://learn.microsoft.com/en-us/azure/well-architected/)

### 社区与支持
- [Azure Developer CLI GitHub](https://github.com/Azure/azure-dev)
- [Azure 开发者社区](https://techcommunity.microsoft.com/t5/azure-developer-community/ct-p/AzureDevCommunity)
- [Stack Overflow - azure-developer-cli](https://stackoverflow.com/questions/tagged/azure-developer-cli)

### 模板与示例
- [官方模板库](https://azure.github.io/awesome-azd/)
- [社区模板贡献](https://github.com/Azure/awesome-azd)
- [待办事项模板源代码](https://github.com/Azure-Samples/todo-nodejs-mongo)

---

**恭喜你完成了第一个 azd 项目!** 现在，你已准备好自信地在 Azure 上构建和部署出色的应用。

---

**章节导航:**
- **📚 课程主页**: [AZD 初学者指南](../../README.md)
- **📖 当前章节**: 第 1 章 - 基础与快速入门
- **⬅️ 上一章**: [安装与设置](installation.md)
- **➡️ 下一章**: [使用你自己的应用](bring-your-own-app.md)
- **🚀 下一章**: [第 2 章：AI 优先开发](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->