# AZD 基础知识 - 核心概念与基础

**章节导航：**
- **📚 课程主页**：[面向初学者的 AZD](../../README.md)
- **📖 当前章节**：第 1 章 - 基础与快速入门
- **⬅️ 上一章**：[课程概览](../../README.md#-chapter-1-foundation--quick-start)
- **➡️ 下一章**：[安装与设置](installation.md)
- **🚀 下一章**：[第 2 章：AI 优先开发](../chapter-02-ai-development/microsoft-foundry-integration.md)

## 简介

> 已根据 `azd 1.37.2`（2026 年 11 月）进行审查。Bash 命令使用带引号的占位符，必须将其替换。模板工作流使用 `.` 初始化当前目录；如果没有目录参数，模板初始化会创建一个子目录，且不会更改 shell 的工作目录。高级代码片段仅用于说明，并非完整项目。

本课程将介绍 Azure Developer CLI (azd)，这是一款功能强大的命令行工具，可加速你从本地开发到部署到 Azure 的历程。你将学习基础概念和核心功能，并了解 azd 如何简化云原生应用程序的部署。

## 学习目标

完成本课程后，你将能够：
- 了解 Azure Developer CLI 是什么及其主要用途
- 学习模板、环境和服务等核心概念
- 探索模板驱动开发和基础设施即代码等关键功能
- 了解 azd 项目结构和工作流
- 为在开发环境中安装和配置 azd 做好准备

## 学习成果

完成本课程后，你将能够：
- 解释 azd 在现代云开发工作流中的作用
- 识别 azd 项目结构的组成部分
- 描述模板、环境和服务如何协同工作
- 了解使用 azd 实现基础设施即代码的优势
- 识别不同的 azd 命令及其用途

## 什么是 Azure Developer CLI (azd)？

Azure Developer CLI (azd) 是一款命令行工具，旨在加速你从本地开发到部署到 Azure 的历程。它简化了在 Azure 上构建、部署和管理云原生应用程序的流程。

### 使用 azd 可以部署什么？

azd 支持多种工作负载，而且支持范围还在不断扩大。目前，你可以使用 azd 部署：

| 工作负载类型 | 示例 | 工作流相同？ |
|---------------|----------|----------------|
| <strong>传统应用程序</strong> | Web 应用、REST API、静态站点 | ✅ `azd up` |
| <strong>服务和微服务</strong> | Container Apps、Function Apps、多服务后端 | ✅ `azd up` |
| **AI 驱动的应用程序** | 使用 Microsoft Foundry Models 的聊天应用、使用 AI Search 的 RAG 解决方案 | ✅ `azd up` |
| <strong>智能代理</strong> | 托管在 Foundry 上的代理、多代理编排 | ✅ `azd up` |

关键在于，**无论部署什么，azd 生命周期都保持不变**。你初始化项目、预配基础设施、部署代码、监视应用，并在完成后清理资源——无论是简单的网站还是复杂的 AI 代理。

这种一致性是有意为之。azd 将 AI 功能视为应用程序可使用的另一类服务，而不是本质上不同的东西。从 azd 的角度来看，由 Microsoft Foundry Models 提供支持的聊天终结点，只是另一项需要配置和部署的服务。

### 🎯 为什么使用 AZD？真实场景对比

我们来比较一下部署一个带数据库的简单 Web 应用：

#### ❌ 不使用 AZD：手动部署到 Azure（30 分钟以上）

**Bash 对比示例，仅用于说明，并非可运行的应用程序入门模板。** 此示例假设已有应用程序代码、资源名称唯一、已通过 Azure CLI 进行身份验证，并安装了所需的 CLI 扩展。请使用下方的模板练习来完成受支持的端到端流程。

```bash
# Step 1: Create resource group
az group create --name myapp-rg --location eastus

# Step 2: Create App Service Plan
az appservice plan create --name myapp-plan \
  --resource-group myapp-rg \
  --sku B1 --is-linux

# Step 3: Create Web App
az webapp create --name myapp-web-unique123 \
  --resource-group myapp-rg \
  --plan myapp-plan \
  --runtime "NODE:22-lts"

# Step 4: Create Cosmos DB account (10-15 minutes)
az cosmosdb create --name myapp-cosmos-unique123 \
  --resource-group myapp-rg \
  --kind MongoDB

# Step 5: Create database
az cosmosdb mongodb database create \
  --account-name myapp-cosmos-unique123 \
  --resource-group myapp-rg \
  --name tododb

# Step 6: Create collection
az cosmosdb mongodb collection create \
  --account-name myapp-cosmos-unique123 \
  --resource-group myapp-rg \
  --database-name tododb \
  --name todos

# Step 7: Get connection string
CONN_STR=$(az cosmosdb keys list \
  --name myapp-cosmos-unique123 \
  --resource-group myapp-rg \
  --type connection-strings \
  --query "connectionStrings[0].connectionString" -o tsv)

# Step 8: Configure app settings
az webapp config appsettings set \
  --name myapp-web-unique123 \
  --resource-group myapp-rg \
  --settings MONGODB_URI="$CONN_STR"

# Step 9: Enable logging
az webapp log config --name myapp-web-unique123 \
  --resource-group myapp-rg \
  --application-logging filesystem \
  --detailed-error-messages true

# Step 10: Set up Application Insights
az monitor app-insights component create \
  --app myapp-insights \
  --location eastus \
  --resource-group myapp-rg

# Step 11: Link App Insights to Web App
INSTRUMENTATION_KEY=$(az monitor app-insights component show \
  --app myapp-insights \
  --resource-group myapp-rg \
  --query "instrumentationKey" -o tsv)

az webapp config appsettings set \
  --name myapp-web-unique123 \
  --resource-group myapp-rg \
  --settings APPINSIGHTS_INSTRUMENTATIONKEY="$INSTRUMENTATION_KEY"

# Step 12: Build application locally
npm install
npm run build

# Step 13: Create deployment package
zip -r app.zip . -x "*.git*" "node_modules/*"

# Step 14: Deploy application
az webapp deployment source config-zip \
  --resource-group myapp-rg \
  --name myapp-web-unique123 \
  --src app.zip

# Step 15: Wait and pray it works 🙏
# (No automated validation, manual testing required)
```

**问题：**
- ❌ 需要记住并按顺序执行 15 条以上的命令
- ❌ 需要 30-45 分钟的手动操作
- ❌ 容易出错（拼写错误、参数错误）
- ❌ 凭据需要显式处理；调试日志和 shell 跟踪可能会泄露凭据
- ❌ 出错时没有自动回滚
- ❌ 难以让团队成员复现
- ❌ 每次都不一样（不可复现）

#### ✅ 使用 AZD：自动化部署（5 条命令，10-15 分钟）

```bash
# Step 1: Initialize from template
azd init --template todo-nodejs-mongo .

# Step 2: Authenticate
azd auth login

# Step 3: Select the environment created during init
azd env select dev

# Step 4: Preview changes (optional but recommended)
azd provision --preview

# Step 5: Deploy everything
azd up

# ✨ Done! Everything is deployed, configured, and monitored
```

**优势：**
- ✅ **5 条命令**，而非 15 条以上的手动步骤
- ✅ 总耗时 **10-15 分钟**（大部分时间用于等待 Azure）
- ✅ <strong>减少手动错误</strong> - 一致的模板驱动工作流
- ✅ <strong>安全处理机密</strong> - 许多模板使用 Azure 管理的机密存储
- ✅ <strong>可重复部署</strong> - 每次都使用相同的工作流
- ✅ <strong>可重复的基础设施定义</strong> - 受配额、区域可用性和模板版本影响
- ✅ <strong>适合团队使用</strong> - 任何人都可以使用相同的命令进行部署
- ✅ <strong>基础设施即代码</strong> - 使用版本控制的 Bicep 模板
- ✅ <strong>模板定义的监视</strong> - 仅在模板中包含 Application Insights 时提供

### 耗时与可靠性

上述时间是估算值，并非基准测试结果。azd 减少了你需要协调的命令数量，但不保证部署时长、不会消除错误，也不提供自动应用程序/数据库回滚。请在源代码管理中保留可用版本，并测试恢复流程。

## 核心概念

### 模板
模板是 azd 的基础。模板包含：
- <strong>应用程序代码</strong> - 源代码及其依赖项
- <strong>基础设施定义</strong> - 使用 Bicep 或 Terraform 定义的 Azure 资源
- <strong>配置文件</strong> - 设置和环境变量
- <strong>部署脚本</strong> - 自动化部署工作流

### 环境
环境代表不同的部署目标：
- <strong>开发</strong> - 用于测试和开发
- <strong>预发布</strong> - 生产前环境
- <strong>生产</strong> - 正式生产环境

每个环境都有自己的：
- 环境名称和值；资源隔离取决于基础设施模板
- 配置设置
- 部署状态

### 服务
`azure.yaml` 中的服务用于描述可部署的应用程序组件：
- <strong>前端</strong> - Web 应用、SPA
- <strong>后端</strong> - API、微服务

数据库和存储通常作为基础设施资源进行预配，而不是虚构诸如 `host: postgres` 这样的服务主机。

## 关键功能

### 1. 模板驱动开发
```bash
# Browse available templates
azd template list

# Initialize from a template
azd init --template "<template-name>" .
```

### 2. 基础设施即代码
- **Bicep** - Azure 的领域特定语言
- **Terraform** - 多云基础设施工具
- Bicep 会编译为 ARM 模板；原始 ARM JSON 并不是单独内置的 `infra.provider`。

### 3. 集成工作流
```bash
# Complete deployment workflow
azd up            # Provision + Deploy this is hands off for first time setup

# 🧪 NEW: Preview infrastructure changes before deployment (SAFE)
azd provision --preview    # Simulate infrastructure deployment without making changes

azd provision     # Create Azure resources if you update the infrastructure use this
azd deploy        # Deploy application code or redeploy application code once update
azd down          # Clean up resources
```

#### 🛡️ 使用预览安全规划基础设施
`azd provision --preview` 命令为安全部署带来了重大改变：
- <strong>试运行分析</strong> - 显示将要创建、修改或删除的内容
- <strong>不应用基础设施更改</strong> - 审查提供程序的更改；由于项目钩子可能运行会产生副作用的命令，请先检查这些钩子
- <strong>团队协作</strong> - 在部署前分享预览结果
- <strong>成本规划依据</strong> - 检查拟用的 SKU，然后使用 Azure 定价计算器估算价格；预览不会计算价格

```bash
# Example preview workflow
azd provision --preview           # See what will change
# Review the output, discuss with team
azd provision                     # Apply changes with confidence
```

### 📊 示意图：AZD 开发工作流

```mermaid
graph LR
    %% Initialization Phase
    subgraph Setup & Init
        A[azd init] -->|Initialize project| B[azd auth login]
        B -->|Authenticate| C[azd env new]
        C -->|Create environment| D{First deployment?}
    end

    %% Deployment Phase
    D -->|Yes| E[azd up]
    D -->|No| F[azd provision --preview]
    
    F -->|Review changes| G[azd provision]
    
    %% Operational Phase
    E -->|Provisions & deploys| H((Resources running))
    G -->|Updates infrastructure| H
    
    H -->|Monitor logs/metrics| I[azd monitor]
    
    %% Daily Dev Loop
    J[azd deploy] -->|Redeploy code only| H
    H -->|Make code changes| J
    
    %% Cleanup
    H -->|Teardown resources| K[azd down]

    %% Styling
    style A fill:#e1f5fe,stroke:#01579b,stroke-width:2px
    style E fill:#c8e6c9,stroke:#2e7d32,stroke-width:2px
    style F fill:#fff9c4,stroke:#fbc02d,stroke-width:2px
    style H fill:#d1c4e9,stroke:#512da8,stroke-width:2px
    style J fill:#e1f5fe,stroke:#01579b,stroke-width:1px
    style K fill:#ffcdd2,stroke:#c62828,stroke-width:2px
```

**工作流说明：**
1. <strong>初始化</strong> - 从模板或新项目开始
2. <strong>身份验证</strong> - 使用 Azure 进行身份验证
3. <strong>环境</strong> - 创建隔离的部署环境
4. <strong>预览</strong> - 🆕 始终先预览基础设施更改（安全做法）
5. <strong>预配</strong> - 创建/更新 Azure 资源
6. <strong>部署</strong> - 推送应用程序代码
7. <strong>监视</strong> - 观察应用程序性能
8. <strong>迭代</strong> - 进行更改并重新部署代码
9. <strong>清理</strong> - 完成后删除资源

### 4. 环境管理
```bash
# Create and manage environments
azd env new "<environment-name>"
azd env select "<environment-name>"
azd env list
```

### 5. 扩展和 AI 命令

azd 使用扩展系统来添加核心 CLI 之外的功能。这对 AI 工作负载尤其有用：

```bash
# List available extensions
azd extension list

# Install the GA Foundry bundle (requires azd >= 1.37.0)
azd ext install microsoft.foundry

# Initialize an AI agent project interactively
azd ai agent init

# Test a deployed agent (shows latency and time-to-first-byte)
azd ai agent invoke

# Start the MCP server for AI-assisted development (Alpha)
azd mcp start
```

**代理的完整生命周期。** GA `microsoft.foundry` 捆绑包包含 `azure.ai.agents` 和另外六个核心扩展。请单独安装 `azure.ai.evaluations` 以进行评估。此工作流请使用 `azd >= 1.37.0`。你不需要在第一天就用到所有这些功能：

| 阶段 | 命令 | 功能 |
|-------|---------|--------------|
| <strong>搭建脚手架</strong> | `azd ai agent init --template <path-to-azure.yaml>` | 使用当前的代理项目模板 |
| <strong>本地运行</strong> | `azd ai agent run`，然后在另一个终端中运行 `azd ai agent invoke --local "Test prompt"` | 在 Agent Inspector 中检查本地活动；模型调用仍使用 Azure |
| <strong>部署</strong> | `azd deploy` | 对于代码模式的托管代理，上传源代码以在远程 Foundry 中构建 |
| <strong>测试</strong> | `azd ai agent invoke` | 调用代理并查看响应耗时 |
| <strong>评估</strong> | `azd ai eval init`、`generate`、`run start` | 使用单独的扩展配置、部署并运行评估 |
| <strong>改进</strong> | `azd ai agent optimize --eval <evaluation-name> --optimize-model <optimizer-deployment>` | 重用兼容的评估来优化代理 |
| <strong>检查</strong> | `azd ai agent endpoint show` | 查看实时终结点配置 |
| <strong>清理</strong> | `azd ai agent delete` | 删除托管代理及其所有版本 |

> 请从 [GA 托管代理操作指南](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) 开始，其中涵盖先决条件、预配和安全清理。扩展的更多内容请参阅 [AZD AI CLI 命令](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions)参考。

## 📁 项目结构

典型的 azd 项目结构：
```
my-app/
├── .azure/                  # Local environments and selected-environment config
│   ├── config.json
│   └── dev/.env
├── .devcontainer/          # Development container config
├── .github/workflows/      # GitHub Actions
├── .vscode/               # VS Code settings
├── infra/                 # Infrastructure code
│   ├── main.bicep        # Main infrastructure template
│   ├── main.parameters.json
│   └── modules/          # Reusable modules
├── src/                  # Application source code
│   ├── api/             # Backend services
│   └── web/             # Frontend application
├── azure.yaml           # azd project configuration
└── README.md
```

## 🔧 配置文件

### azure.yaml
主要项目配置文件：
```yaml
name: my-awesome-app
metadata:
  template: my-template@1.0.0

services:
  web:
    project: ./src/web
    language: js
    host: appservice
  api:
    project: ./src/api
    language: js
    host: appservice

hooks:
  preprovision:
    shell: pwsh
    run: echo "Preparing to provision..."
```

### .azure/config.json
项目本地的默认环境选择（仅作说明；由 azd 管理）：
```json
{
  "defaultEnvironment": "dev"
}
```

## 🎪 常见工作流与实践练习

> **💡 学习提示：** 按顺序完成这些练习，逐步提升 AZD 技能。

### 🎯 练习 1：初始化你的第一个项目

**目标：** 创建一个 AZD 项目并了解其结构

**步骤：**
```bash
# Use a proven template
mkdir azd-basics-practice
cd azd-basics-practice
# Choose "dev" for the environment name when prompted
azd init --template todo-nodejs-mongo .

# Explore the generated files
ls -la  # View all files including hidden ones

# Key files created:
# - azure.yaml (main config)
# - infra/ (infrastructure code)
# - src/ (application code)
```

**✅ 成功：** 你已拥有 azure.yaml、infra/ 和 src/ 目录

---

### 🎯 练习 2：部署到 Azure

**目标：** 完成端到端部署

**步骤：**
```bash
# 1. Authenticate
azd auth login

# 2. Select the dev environment created in Exercise 1
azd env select dev
azd env set AZURE_LOCATION eastus

# 3. Preview changes (RECOMMENDED)
azd provision --preview

# 4. Deploy everything
azd up

# 5. Verify deployment
azd show    # View your app URL
```

**预计时间：** 10-15 分钟  
**✅ 成功：** 应用程序 URL 可在浏览器中打开

---

### 🎯 练习 3：多个环境

**目标：** 部署到开发和预发布环境

**步骤：**
```bash
# Already have dev, create staging
azd env new staging
azd env set AZURE_LOCATION westus2
azd up

# Switch between them
azd env list
azd env select dev
```

**✅ 成功：** Azure 门户中有两个独立的资源组

**清理：** 练习 3 会创建第二个计费部署。完成后删除两个部署：

```bash
azd down --environment dev
azd down --environment staging
```

---

### 🛡️ 破坏性清理：`azd down --force --purge`

如果你确实要删除所选环境的 Azure 资源：

```bash
azd down --force --purge
```

**此命令的作用：**
- `--force`：不显示确认提示
- `--purge`：还会永久删除受支持的软删除资源（例如 Key Vault），前提是允许清除保护。它不会删除本地 `.azure/` 目录。

**适用场景：** 不再需要临时环境时。不要将破坏性清理作为处理身份验证、配额或配置错误的首选方法。

---

## 🎪 原始工作流参考

### 开始新项目
```bash
# Method 1: Use existing template
azd init --template todo-nodejs-mongo .

# Method 2: Start from scratch
azd init

# Method 3: Use current directory
azd init .
```

### 开发周期
```bash
# Set up development environment
azd auth login
azd env new dev
azd env select dev

# Deploy everything
azd up

# Make changes and redeploy
azd deploy

# Clean up when done
azd down --force --purge # Deletes this environment's discovered Azure resources; review before forcing deletion.
```

## 了解 `azd down --force --purge`
`azd down --force --purge` 命令可以彻底拆除 azd 环境及其所有关联资源。以下是各个标志的作用说明：
```
--force
```
- 跳过确认提示。
- 适用于无法手动输入的自动化或脚本场景。
- 不会绕过权限、清除保护或删除失败。

```
--purge
```
永久删除受支持的软删除 Azure 资源，不再额外确认。清除保护和权限限制仍然适用。它<strong>不会</strong>删除本地环境或 `.azure/` 文件夹。


### 为什么要同时使用两者？
仅当你确实要删除所选环境的 Azure 资源并清除可恢复资源时，才同时使用两者。这是破坏性清理，而不是通用修复或本地状态重置方法。

在 Azure 门户中手动删除资源后，或者切换模板、环境或资源组命名约定时，这尤其有用。


### 管理多个环境
```bash
# Create staging environment
azd env new staging
azd env select staging
azd up

# Switch back to dev
azd env select dev

# Compare environments
azd env list
```

## 🔐 身份验证和凭据

请区分部署身份验证（`azd auth login`）和应用程序 SDK 身份验证（`DefaultAzureCredential`）。二者相互独立。azd 默认不会使用 Azure CLI 凭据。

### Azure CLI 身份验证（`az login`）

对 azd 运行 `azd auth login`。以下 Azure CLI 命令是可选的，用于单独对 `az` 命令进行身份验证：

```bash
# Interactive login (opens browser)
az login

# Login with specific tenant
az login --tenant "<tenant-id>"

# Login with service principal
az login --service-principal -u "<app-id>" -p "<password>" --tenant "<tenant-id>"

# Check current login status
az account show

# List available subscriptions
az account list --output table

# Set default subscription
az account set --subscription "<subscription-id>"
```

### 身份验证流程
1. <strong>交互式登录</strong>：打开默认浏览器进行身份验证
2. <strong>设备代码流</strong>：适用于无法访问浏览器的环境
3. <strong>服务主体</strong>：适用于自动化和 CI/CD 场景
4. <strong>托管标识</strong>：适用于托管在 Azure 上的应用程序

### DefaultAzureCredential 凭据链

`DefaultAzureCredential` 是一种凭据类型，通过按特定顺序自动尝试多个凭据源，简化身份验证体验：

#### 应用程序 SDK 凭据链

凭据链的具体内容取决于 Azure Identity SDK 的语言、版本、已安装的插件和选项。此图仅为概念示意图，并非固定的 azd 身份验证顺序；较新的 SDK 还可能包含 Azure Developer CLI 凭据。
```mermaid
graph TD
    A[DefaultAzureCredential] --> B[Environment Variables]
    B --> C[Workload Identity]
    C --> D[Managed Identity]
    D --> E[Visual Studio]
    E --> F[Visual Studio Code]
    F --> G[Azure CLI]
    G --> H[Azure PowerShell]
    H --> I[Interactive Browser]
```

#### 1. 环境变量
```bash
# Set environment variables for service principal
export AZURE_CLIENT_ID="<app-id>"
export AZURE_CLIENT_SECRET="<password>"
export AZURE_TENANT_ID="<tenant-id>"
```

#### 2. 工作负载标识（Kubernetes/GitHub Actions）
自动用于：
- 配置了工作负载标识的 Azure Kubernetes Service (AKS)
- 使用 OIDC 联合身份验证的 GitHub Actions
- 其他联合身份验证场景

#### 3. 托管标识
适用于以下 Azure 资源：
- 虚拟机
- App Service
- Azure Functions
- Container Instances

```bash
# Inspect a deployed Container App's configured identity (requires az login)
az containerapp show --name "<app-name>" --resource-group "<rg-name>" --query identity
```

#### 4. 开发人员工具集成
- **Visual Studio**：自动使用已登录的帐户
- **VS Code**：支持情况取决于 SDK 及其支持的代理/插件设置
- **Azure CLI**：使用 `az login` 凭据（本地开发中最常见）

### AZD 身份验证设置

```bash
# Method 1: Direct azd authentication (recommended)
azd auth login

# Method 2: Direct azd authentication
azd auth login --use-device-code  # For headless environments

# Method 3: Check authentication status
azd auth login --check-status

# Method 4: Logout and re-authenticate
azd auth logout
azd auth login
```

### 身份验证最佳实践

#### 本地开发
```bash
# 1. Log in to azd
azd auth login

# 2. Select the subscription for this initialized environment
azd env set AZURE_SUBSCRIPTION_ID "<subscription-id>"

# 3. Check azd sign-in details (read the status message)
azd auth login --check-status
```

#### CI/CD 管道
```yaml
# Partial GitHub Actions steps: assumes checkout, azd installation,
# required AZURE_* environment values, and pipeline secret configuration.
- name: Deploy with azd
  run: |
    azd auth login --client-id ${{ secrets.AZURE_CLIENT_ID }} \
                    --client-secret ${{ secrets.AZURE_CLIENT_SECRET }} \
                    --tenant-id ${{ secrets.AZURE_TENANT_ID }}
    azd up --no-prompt
```

#### 生产环境
- 在 Azure 资源上运行时使用<strong>托管标识</strong>
- 在自动化场景中使用<strong>服务主体</strong>
- 避免将凭据存储在代码或配置文件中
- 使用 **Azure Key Vault** 存储敏感配置

### 常见身份验证问题及解决方案

#### 问题："No subscription found"
```bash
# Solution: Set default subscription
az account list --output table
az account set --subscription "<subscription-id>"
azd env set AZURE_SUBSCRIPTION_ID "<subscription-id>"
```

#### 问题："Insufficient permissions"
```bash
# Solution: Check and assign required roles
az role assignment list --assignee $(az account show --query user.name --output tsv)

# Common required roles:
# - Contributor (for resource management)
# - User Access Administrator (for role assignments)
```

#### 问题："Token expired"
```bash
# Solution: Re-authenticate
az logout
az login
azd auth logout
azd auth login
```

### 不同场景中的身份验证

#### 本地开发
```bash
# Personal development account
az login
azd auth login
```

#### 团队开发
```bash
# Use specific tenant for organization
az login --tenant contoso.onmicrosoft.com
azd auth login --tenant-id "<tenant-id>"
```

#### 多租户场景
```bash
# Switch between tenants
az login --tenant tenant1.onmicrosoft.com
azd auth login --tenant-id "<tenant-1-id>"
# Select an environment configured with tenant 1's subscription
azd env select tenant1-dev
# Deploy to tenant 1
azd up

az login --tenant tenant2.onmicrosoft.com  
azd auth login --tenant-id "<tenant-2-id>"
azd env select tenant2-dev
# Deploy to tenant 2
azd up
```

### 安全注意事项

1. <strong>凭据存储</strong>：切勿将凭据存储在源代码中
2. <strong>限制范围</strong>：对服务主体采用最小权限原则
3. <strong>令牌轮换</strong>：定期轮换服务主体机密
4. <strong>审计跟踪</strong>：监控身份验证和部署活动
5. <strong>网络安全</strong>：尽可能使用专用终结点

### 身份验证故障排除

```bash
# Debug authentication issues
azd auth login --check-status
az account show
az account get-access-token

# Common diagnostic commands
whoami                          # Current user context
az ad signed-in-user show      # Microsoft Entra ID user details
az group list                  # Test resource access
```

## 命令发现

### 发现
```bash
azd template list              # Browse templates
azd template list --help       # Template discovery options
azd init --help               # Initialization options
```

### 项目管理
```bash
azd show                     # Project overview
azd env list                # Available environments and selected default
azd config show            # Configuration settings
```

### 监控
```bash
azd monitor                  # Open Azure portal monitoring
azd monitor --logs           # View application logs
azd monitor --live           # View live metrics
azd pipeline config          # Set up CI/CD
```

## 最佳实践

### 1. 使用有意义的名称
```bash
# Good
azd env new production-east
azd init --template todo-nodejs-mongo .

# Avoid
azd env new env1
azd init --template template1 .
```

### 2. 充分利用模板
- 从现有模板开始
- 根据需求进行自定义
- 为组织创建可重复使用的模板

### 3. 环境隔离
- 为开发/预发布/生产环境使用独立环境
- 切勿从本地计算机直接部署到生产环境
- 使用 CI/CD 管道进行生产部署

### 4. 配置管理
- 使用托管标识和 Key Vault 管理机密；普通的 `azd env set` 值是本地明文
- 将配置保存在版本控制中
- 记录特定于环境的设置

## 学习进度

### 初级（第 1-2 周）
1. 安装 azd 并进行身份验证
2. 部署一个简单的模板
3. 了解项目结构
4. 学习基本命令（up、down、deploy）

### 中级（第 3-4 周）
1. 自定义模板
2. 管理多个环境
3. 了解基础结构代码
4. 设置 CI/CD 管道

### 高级（第 5 周及以后）
1. 创建自定义模板
2. 高级基础结构模式
3. 多区域部署
4. 企业级配置

## 后续步骤

**📖 继续学习第 1 章：**
- [安装与设置](installation.md) - 安装并配置 azd
- [你的第一个项目](first-project.md) - 完成实践教程
- [配置指南](../chapter-03-configuration/configuration.md) - 高级配置选项

**🎯 准备好进入下一章了吗？**
- [第 2 章：AI 优先开发](../chapter-02-ai-development/microsoft-foundry-integration.md) - 开始构建 AI 应用程序

## 其他资源

- [Azure Developer CLI 概述](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [模板库](https://azure.github.io/awesome-azd/)
- [社区示例](https://github.com/Azure-Samples)

---

## 🙋 常见问题

### 常见问题

**问：AZD 和 Azure CLI 有什么区别？**

答：Azure CLI (`az`) 用于管理单个 Azure 资源。AZD (`azd`) 用于管理整个应用程序：

```bash
# Azure CLI - Low-level resource management
az webapp create --name myapp --resource-group rg
az sql server create --name myserver --resource-group rg
# ...many more commands needed

# AZD - Application-level management
azd up  # Deploys entire app with all resources
```

**可以这样理解：**
- `az` = 操作单个乐高积木
- `azd` = 使用完整的乐高套装

---

**问：使用 AZD 需要了解 Bicep 或 Terraform 吗？**

答：不需要！从模板开始：
```bash
# Use existing template - no IaC knowledge needed
azd init --template todo-nodejs-mongo .
azd up
```

之后，你可以学习 Bicep 来自定义基础结构。模板提供了可供学习的有效示例。

---

**问：运行 AZD 模板需要多少费用？**

答：费用因区域、SKU、运行时间、数据库模式和模型使用情况而异。即使处于空闲状态，开发环境也可能产生高额月费；不要假设费用普遍处于 50-150 美元范围内：

```bash
# Preview resource changes (not prices)
azd provision --preview

# Always cleanup when not using
azd down --force --purge  # Removes all resources
```

**专业提示：** 尽可能使用免费层：
- App Service：F1（免费）层
- Azure OpenAI：没有普遍保证的每月免费令牌额度；请查看当前模型和优惠的定价
- Cosmos DB：符合条件的预配吞吐量帐户可以选择免费层；无服务器模板不会自动符合条件

---

**问：我可以将 AZD 与现有 Azure 资源配合使用吗？**

答：可以，但从头开始会更容易。AZD 在管理整个生命周期时效果最佳。对于现有资源：

```bash
# Option 1: Import existing resources (advanced)
azd init
# Then modify infra/ to reference existing resources

# Option 2: Start fresh (recommended)
azd init --template "<verified-template-name>" .
azd up  # Creates new environment
```

---

**问：如何与队友共享项目？**

答：将 AZD 项目提交到 Git（但不要提交 .azure 文件夹）：

```bash
# Already in .gitignore by default
.azure/        # Contains secrets and environment data
*.env          # Environment variables

# Team members then:
git clone "<your-repo>"
# Change into the cloned repository before running the remaining commands.
azd auth login
azd env new "<their-name>-dev"
azd up
```

每个人都可以从相同的模板获得完全相同的基础结构。

---

### 故障排除问题

**问："azd up" 执行到一半失败了。我该怎么办？**

答：检查错误并修复，然后重试：

```bash
# Capture detailed diagnostics (redact sensitive values before sharing)
azd up --debug

# Common fixes:

# 1. If quota exceeded:
azd env set AZURE_LOCATION "westus2"  # Try different region

# 2. If resource name conflict:
azd down --force --purge  # Clean slate
azd up  # Retry

# 3. If auth expired:
az login
azd auth login
azd up
```

<strong>最常见的问题：</strong>选择了错误的 Azure 订阅
```bash
az account list --output table
az account set --subscription "<correct-subscription>"
azd env set AZURE_SUBSCRIPTION_ID "<correct-subscription-id>"
```

---

**问：如何只部署代码更改而不重新预配资源？**

答：使用 `azd deploy`，而不是 `azd up`：

```bash
azd up          # First time: provision + deploy (slow)

# Make code changes...

azd deploy      # Subsequent times: deploy only (fast)
```

速度对比：
- `azd up`：10-15 分钟（预配基础结构）
- `azd deploy`：2-5 分钟（仅部署代码）

---

**问：我可以自定义基础结构模板吗？**

答：可以！编辑 `infra/` 中的 Bicep 文件：

```bash
# After azd init
cd infra/
code main.bicep  # Edit in VS Code

# Preview changes
azd provision --preview

# Apply changes
azd provision
```

<strong>提示：</strong>从小处着手——先更改 SKU：
```bicep
// infra/main.bicep
sku: {
  name: 'B1'  // Change to 'P1V2' for production
}
```

---

**问：如何删除 AZD 创建的所有内容？**

答：一条命令即可删除所有资源：

```bash
azd down --force --purge

# This deletes:
# - Azure resources/resource groups discovered for the selected environment
# - Supported soft-deleted resources, if purge protection allows
# Local .azure files remain; shared/external resources may remain too.
```

**以下情况请务必运行此命令：**
- 完成模板测试后
- 切换到其他项目时
- 想要重新开始时

<strong>费用检查：</strong>在 Azure 中确认删除，并检查是否有保留的/共享的资源。之前产生的费用仍需支付。

---

**问：如果我不小心在 Azure 门户中删除了资源怎么办？**

答：AZD 状态可能会变得不同步。可采用彻底清理的方法：

```bash
# 1. Delete remaining resources only if that is your intent
azd down --force --purge

# 2. Start fresh
azd up

# Alternative: Let AZD detect and fix
azd provision  # Will create missing resources
```

---

### 高级问题

**问：我可以在 CI/CD 管道中使用 AZD 吗？**

答：可以！GitHub Actions 示例：

```yaml
# .github/workflows/deploy.yml
name: Deploy with AZD

on:
  push:
    branches: [main]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Install azd
        run: curl -fsSL https://aka.ms/install-azd.sh | bash
      
      - name: Azure Login
        run: |
          azd auth login \
            --client-id ${{ secrets.AZURE_CLIENT_ID }} \
            --client-secret ${{ secrets.AZURE_CLIENT_SECRET }} \
            --tenant-id ${{ secrets.AZURE_TENANT_ID }}
      
      - name: Deploy
        env:
          AZURE_ENV_NAME: dev
          AZURE_LOCATION: ${{ vars.AZURE_LOCATION }}
          AZURE_SUBSCRIPTION_ID: ${{ vars.AZURE_SUBSCRIPTION_ID }}
        run: azd up --no-prompt
```

---

**问：如何处理机密和敏感数据？**

答：明确使用 Key Vault。`azd env set` 会将普通值写入本地环境文件；它不会自动创建保管库、分配角色或将机密注入应用程序。

```bash
# Interactive: create/select a Key Vault secret and save its reference
azd env set-secret DATABASE_PASSWORD
```

你需要具备适当的保管库权限。你的基础结构/应用程序仍需配置机密与其使用方之间的连接，并授予运行时标识访问权限。不要在日志中输出解析后的机密值。

**切勿提交：**
- `.azure/` 文件夹（包含环境数据）
- `.env` 文件（本地机密）
- 连接字符串

---

**问：我可以部署到多个区域吗？**

答：可以，为每个区域创建一个环境：

```bash
# East US environment
azd env new prod-eastus
azd env set AZURE_LOCATION eastus
azd up

# West Europe environment
azd env new prod-westeurope
azd env set AZURE_LOCATION westeurope
azd up

# Each environment is independent
azd env list
```

对于真正的多区域应用，请自定义 Bicep 模板，以同时部署到多个区域。

---

**问：遇到困难时可以在哪里获得帮助？**

1. **AZD 文档：** https://learn.microsoft.com/azure/developer/azure-developer-cli/
2. **GitHub 问题：** https://github.com/Azure/azure-dev/issues
3. **Discord：** [Azure Discord](https://discord.gg/microsoft-azure) - #azure-developer-cli 频道
4. <strong>Stack Overflow：</strong>使用标签 `azure-developer-cli`
5. **本课程：**[故障排除指南](../chapter-07-troubleshooting/common-issues.md)

<strong>专业提示：</strong>提问前，请运行：
```bash
azd show       # Shows current state
azd version    # Shows your version
```
在问题中附上这些信息，以便更快获得帮助。

---

## 🎓 接下来是什么？

现在你已经了解了 AZD 基础知识。请选择你的学习路径：

### 🎯 初学者：
1. **下一步：**[安装与设置](installation.md) - 在你的计算机上安装 AZD
2. **然后：**[你的第一个项目](first-project.md) - 部署你的第一个应用
3. <strong>练习：</strong>完成本课中的全部 3 个练习

### 🚀 AI 开发人员：
1. **跳转到：**[第 2 章：AI 优先开发](../chapter-02-ai-development/microsoft-foundry-integration.md)
2. <strong>部署：</strong>在空项目目录中，从 `azd init --template get-started-with-ai-chat .` 开始
3. <strong>学习：</strong>在部署过程中构建

### 🏗️ 有经验的开发人员：
1. **查看：**[配置指南](../chapter-03-configuration/configuration.md) - 高级设置
2. **探索：**[基础结构即代码](../chapter-04-infrastructure/provisioning.md) - 深入了解 Bicep
3. <strong>构建：</strong>为你的技术栈创建自定义模板

---

**章节导航：**
- **📚 课程主页**：[AZD 初学者教程](../../README.md)
- **📖 当前章节**：第 1 章 - 基础知识与快速入门  
- **⬅️ 上一节**：[课程概述](../../README.md#-chapter-1-foundation--quick-start)
- **➡️ 下一节**：[安装与设置](installation.md)
- **🚀 下一章**：[第 2 章：AI 优先开发](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->