# 命令速查表 - AZD 核心命令

<strong>全章节快速参考</strong>
- **📚 课程主页**: [AZD 入门](../README.md)
- **📖 快速入门**: [第 1 章：基础与快速入门](../README.md#-chapter-1-foundation--quick-start)
- **🤖 AI 命令**: [第 2 章：AI 优先开发](../README.md#-chapter-2-ai-first-development-recommended-for-ai-developers)
- **🔧 高级**: [第 4 章：基础设施即代码](../README.md#️-chapter-4-infrastructure-as-code--deployment)

## 简介

这份全面的速查表按类别整理了最常用的 Azure Developer CLI 命令，并附有实用示例，供快速查阅。在开发、故障排除以及使用 azd 项目进行日常操作时，它都能派上用场。

## 学习目标

使用这份速查表，你将能够：
- 随时查阅 Azure Developer CLI 核心命令及其语法
- 了解按功能类别和使用场景组织的命令
- 参考常见开发和部署场景的实用示例
- 使用故障排除命令快速解决问题
- 高效查找高级配置和自定义选项
- 查找环境管理和多环境工作流命令

## 学习成果

经常查阅这份速查表后，你将能够：
- 无需查阅完整文档即可自信地执行 azd 命令
- 使用合适的诊断命令快速解决常见问题
- 高效管理多个环境和部署场景
- 根据需要应用 azd 高级功能和配置选项
- 通过系统化的命令序列排查部署问题
- 有效使用 azd 快捷方式和选项，优化工作流

## 入门命令

### 身份验证
```bash
# Login to Azure via AZD
azd auth login

# Optional: login separately for exercises or hooks that run Azure CLI
az login

# Check Azure CLI's current account (not AZD's login)
az account show

# Set default subscription
az account set --subscription "your-subscription-id"
azd config set defaults.subscription "your-subscription-id"

# Logout from AZD
azd auth logout

# Logout from Azure CLI
az logout
```

### 项目初始化
```bash
# Browse available templates
azd template list

# Initialize from a template in the current empty directory (alternatives)
azd init --template todo-nodejs-mongo .
azd init --template <template-name> .

# Initialize in current directory
azd init .

# Initialize with custom name
azd init --template todo-nodejs-mongo my-awesome-app
cd my-awesome-app
```

## 核心部署命令

### 完整部署工作流
```bash
# Deploy everything (provision + deploy)
azd up

# Deploy with confirmation prompts disabled
azd up --no-prompt

# Deploy to specific environment
azd up --environment production

# Persist the region before deployment
azd env set AZURE_LOCATION westus2
azd up
```

### 仅基础设施
```bash
# Provision Azure resources
azd provision

# 🧪 Preview infrastructure changes
azd provision --preview
# Uses provider-specific planning (Bicep what-if / Terraform plan)
# It can require Azure reads and can run configured lifecycle hooks
```

### 仅应用程序
```bash
# Deploy application code
azd deploy

# Deploy specific service
azd deploy web
azd deploy api

# Deploy all services
azd deploy --all
```

### 构建和打包
```bash
# Restore (download) application dependencies
azd restore

# Restore a specific service
azd restore api

# Build a deployable artifact without deploying
azd package

# Build specific service
azd package api
```

> **`azd restore`** 下载应用的依赖项 (例如 npm、pip、NuGet、Maven 等。)。它会在 `azd package` 和 `azd deploy`期间自动运行，因此你很少需要直接调用它——手动运行可预先获取依赖项 (例如，预热 CI 缓存，或为之后离线工作做准备).

> **`azd package`** 准备可部署的构件，但不会部署应用服务。具体行为取决于语言和主机：容器打包可能会使用 Azure 远程构建并将映像发布到注册表，因此不一定能离线执行，也不一定不会写入 Azure。 `azd deploy` 可以自动完成打包；如果需要构件或构建检查，请使用单独的打包步骤。


## 🌍 环境管理

### 环境操作
```bash
# List all environments
azd env list

# Create new environment
azd env new development
azd env new staging --location westus2

# Select environment
azd env select production

# Show available environments
azd env list

# Refresh environment state
azd env refresh
```

### 环境变量
```bash
# Set environment variable
azd env set LOG_LEVEL info
azd env set DEBUG true

# Get environment variable
azd env get-value LOG_LEVEL

# List all environment variables
azd env get-values

# Remove environment variable (beta in AZD 1.37.0+)
azd env unset DEBUG
```

环境文件是纯文本。不要将 `azd env set` 用作机密存储；请酌情使用 Key Vault 引用或托管标识。

## ⚙️ 配置命令

### 全局配置
```bash
# List all configuration
azd config show

# Set global defaults
azd config set defaults.location eastus2
azd config set defaults.subscription "sub-id"

# Remove configuration
azd config unset defaults.location

# Reset all configuration
azd config reset
```

### 项目配置
```bash
# Inspect user configuration (this is not azure.yaml validation)
azd config show

# Show project information
azd show

# Get service endpoints
azd show --output json
```

## 📊 监视和诊断

### 监视仪表板
```bash
# Open Azure portal monitoring dashboard
azd monitor

# Open Application Insights live metrics
azd monitor --live

# Open Application Insights logs blade
azd monitor --logs

# Open Application Insights overview
azd monitor --overview
```

必须由模板配置 Application Insights。目前 AZD 的 Live Metrics 选项不支持 Python 应用程序；请改用概述、日志或示例中记录的跟踪工作流。

### 查看容器日志
```bash
# View logs via Azure CLI (for Container Apps)
az containerapp logs show --name <app-name> --resource-group <rg-name>

# Follow logs in real-time
az containerapp logs show --name <app-name> --resource-group <rg-name> --follow

# View logs from Azure Portal
azd monitor --logs
```

### Log Analytics 查询
```bash
# Access Log Analytics via Azure Portal
azd monitor --logs

# Query logs using Azure CLI
az monitor log-analytics query \
  --workspace <workspace-id> \
  --analytics-query "AppTraces | where TimeGenerated > ago(1h)"
```

## 🛠️ 维护命令

### 清理
```bash
# Remove all Azure resources
azd down

# Force delete without confirmation
azd down --force

# Purge soft-deleted resources
azd down --purge

# Complete cleanup
azd down --force --purge
```

### 更新
```bash
# Check for azd updates
azd version

# Get current version
azd version

# View current configuration
azd config show
```

## 🔧 高级命令

### 管道和 CI/CD
```bash
# Configure GitHub Actions
azd pipeline config

# Configure Azure DevOps
azd pipeline config --provider azdo

# Inspect supported pipeline configuration options
azd pipeline config --help
```

### 基础设施管理
```bash
# Generate infrastructure templates
azd infra generate

# 🧪 Infrastructure Preview & Planning
azd provision --preview
# Simulates infrastructure provisioning without deploying
# Analyzes Bicep/Terraform templates and shows:
# - Resources to be added (green +)
# - Resources to be modified (yellow ~) 
# - Resources to be deleted (red -)
# Review provider behavior and configured hooks before treating preview as read-only

# Inspect supported infrastructure operations
azd infra --help
```

### 项目信息
```bash
# Show project status and endpoints
azd show

# Show detailed project info as JSON
azd show --output json

# Get service endpoints
azd show --output json | jq '.services'
```

## 🤖 AI 和扩展命令

### AZD 扩展

Foundry GA 参考已于 2026-11-09 更新： `microsoft.foundry` bundle 1.0，已于 [2026 年 11 月 5 日](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)发布。请使用 `azd >= 1.37.0`；各组件独立版本控制，可选的预览功能仍保留各自的状态。

```bash
# List all available extensions (including AI)
azd extension list

# Check/update the core CLI before updating extensions
azd version
azd update

# Install the GA bundle (agents, connections, inspector, projects,
# routines, skills, and toolboxes)
azd ext install microsoft.foundry

# Install the separate evaluations extension
azd extension install azure.ai.evaluations

# Install the fine-tuning extension
azd extension install azure.ai.finetune

# Install the custom models extension
azd extension install azure.ai.models

# Inspect installed versions and upgrade the bundle
azd ext list --installed
azd ext upgrade microsoft.foundry
```

该 bundle 不包含评估、数据集、微调或自定义模型。仍支持单独安装核心扩展。请参阅 [GA 托管代理演练指南](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) ，其中提供了可运行的示例，要求 Python 3.13+、当前版本的 uv、相应权限和模型配额。

### AI 代理命令
```bash
# Initialize an agent project interactively
azd ai agent init

# Or adopt a current azure.yaml agent project template
azd ai agent init --template <path-to-azure.yaml>

# Target a specific Foundry project
azd ai agent init --template <path-to-azure.yaml> --project-id <foundry-project-id>

# Adopt into a specified directory, then follow the printed cd next step
azd ai agent init --template <path-to-azure.yaml> --src ./agents/my-agent

# For a code-based hosted agent, add --deploy-mode code during init
# Review azure.yaml, then provision before running locally
azd provision
azd ai agent run

# In a second terminal in the same project directory
azd ai agent invoke --local "Explain how this agent is deployed."

# Upload source for a remote Foundry build (code mode)
azd deploy

# Test a deployed agent (prints latency + time-to-first-byte)
azd ai agent invoke

# Show the live endpoint configuration
azd ai agent endpoint show

# Review hosted-agent changes, stream logs, or diagnose permissions
azd deploy --preview
azd ai agent monitor --follow
azd ai agent doctor

# Download the deployed source of a code-based hosted agent
azd ai agent code download

# Delete a hosted agent and all its versions (--force ends active sessions)
azd ai agent delete --force
```

`--template`/`-t` 取代了已弃用的 `--manifest`/`-m` 拼写形式；旧版清单需要迁移。目前没有 agent-init `--host containerapp` 选项。托管运行框架、语音和长时间运行的预览功能需要分别启用 shell/CI 环境选择加入；请参阅 [AI CLI 参考](../docs/chapter-08-production/production-ai-practices.md#optional-preview-features).

本地测试仍会使用 Azure 模型部署并产生费用。清理时， `azd down` 会删除新建 Foundry 项目的资源组，但会保留重复使用项目中的资源；请单独删除仅由你拥有且不再需要的资源。

### AI 评估和优化
```bash
# Generate and review a draft dataset and rubric (Dataset and evaluator / Turn)
azd ai eval generate

# In the initialized agent project, select those assets and a judge model
azd ai eval init --name quality

# Register datasets/evaluators/eval groups, then run and inspect results
azd up
azd ai eval run start --eval quality --wait
azd ai eval run list
azd ai eval run show <run-id>
azd ai eval run output list <run-id>

# Reuse a compatible turn-level dataset evaluation for optimization
azd ai agent optimize --eval-config ./evals/azure.eval.yaml --eval <evaluation-name> --optimize-model <optimizer-deployment>
```

Agents beta.22 使用 `azd ai eval` 取代了旧版评估命令，来源为 `azure.ai.evaluations`。新的评估配置使用 camelCase 键。优化 `--config` 接收独立的优化 API 请求， <strong>而不是</strong> 旧版的 `eval.yaml` 或新版的 `azure.eval.yaml`；评估复用请使用 `--eval`/`--eval-config` 。请参阅 [评估设置](../docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) 和 [优化迁移指南](../docs/chapter-08-production/production-ai-practices.md#optimization-configuration-migration).

### Foundry CI/CD
```bash
# After a successful local deployment, generate and review the pipeline
azd up
azd pipeline config

# Runner steps: install extensions, authenticate, then deploy
azd ext install microsoft.foundry azure.ai.evaluations
# Keep the generated OIDC sign-in and environment settings here
azd up --no-prompt
azd ai eval run start --eval quality --wait --no-prompt --fail-on "pass-rate=0.9"
```

运行器片段并不是完整工作流。提交经过审查的评估配置和非机密资源，授予数据集/评估器/模型访问权限，并为每个阶段使用单独的环境。请参阅 [经过身份验证的 CI/CD 示例](../docs/chapter-08-production/production-ai-practices.md#cicd-pipeline-configuration).

### MCP 服务器 (Alpha)
```bash
# Start the MCP server for your project
azd mcp start

# Manage tool consent for MCP operations
azd copilot consent list
```

### 基础设施生成
```bash
# Generate IaC files from your project definition
azd infra generate

# Inspect supported infrastructure operations
azd infra --help
```

---

## 🎯 快速工作流

### 开发工作流
```bash
# Start a new project in an explicit directory
azd init --template todo-nodejs-mongo my-project
cd my-project

# Deploy to development
azd env new dev
azd up

# Make changes and redeploy
azd deploy

# Open monitoring dashboard
azd monitor --live
```

### 多环境工作流
```bash
# Set up environments
azd env new dev
azd env new staging  
azd env new production

# Deploy to dev
azd env select dev
azd up

# Test and promote to staging
azd env select staging
azd up

# Deploy to production
azd env select production
azd up
```

### 故障排除工作流
```bash
# Check deployment status
azd show --debug

# Validate configuration
azd config show

# Open monitoring dashboard for logs
azd monitor --logs

# Check resource status
azd show --output json
```

## 🔍 调试命令

### 调试信息
```bash
# Enable debug output for a command
azd <command> --debug

# Disable telemetry for cleaner output
export AZURE_DEV_COLLECT_TELEMETRY=no

# Check current configuration
azd config show

# Reauthenticate AZD if needed (Azure CLI has a separate login)
azd auth login
```

### 模板调试
```bash
# List available templates with details
azd template list --output json

# Show template information
azd template show <template-name>

# Inspect supported template operations
azd template --help
```

## 📁 文件和目录命令

### 项目结构
```bash
# Show current directory structure
tree /f  # Windows
find . -type f  # Linux/macOS

# Navigate to your project's directory
cd /path/to/your/project

# Show azd configuration directory
echo $AZD_CONFIG_DIR  # Usually ~/.azd
```

## 🎨 输出格式

### JSON 输出
```bash
# Get JSON output for scripting
azd show --output json
azd env list --output json
azd config show --output json

# Parse with jq
azd show --output json | jq -r '.services.web.ingressUrl'
azd env get-values --output json | jq -r '.DATABASE_URL'
```

### 表格输出
```bash
# Human-readable environment table
azd env list

# View deployed services
azd show --output json | jq '.services | keys'
```

## 🔧 常见命令组合

### 运行状况检查脚本
```bash
#!/bin/bash
# Quick health check
azd show
azd env get-values
azd monitor --logs
```

### 部署验证
```bash
#!/bin/bash
# Pre-deployment validation
azd show
azd provision --preview  # Preview changes before deploying
az account show
```

### 环境比较
```bash
#!/bin/bash
# Compare environments
for env in dev staging production; do
    echo "=== $env ==="
    azd show --environment "$env" --output json | jq '.services'
done
```

### 资源清理脚本
```bash
#!/bin/bash
# Review environments, then explicitly select the one to remove
azd env list
azd down --environment <environment-name>
```

## 📝 环境变量

### 常见环境变量
```bash
# Azure configuration
export AZURE_SUBSCRIPTION_ID="your-subscription-id"
export AZURE_LOCATION="eastus2"
export AZURE_ENV_NAME="development"

# AZD configuration
export AZURE_DEV_COLLECT_TELEMETRY=no
export AZD_CONFIG_DIR="$HOME/.azd"

# Application configuration
export NODE_ENV="production"
export LOG_LEVEL="info"
```

## 🚨 紧急命令

### 快速修复
```bash
# Reauthenticate AZD without changing Azure CLI's account cache
azd auth login

# Force refresh environment
azd env refresh

# Redeploy all services
azd deploy

# Check deployment status
azd show --output json
```

### 恢复命令
```bash
# Inspect before retrying; deletion/purge is not a routine recovery step
azd show
azd provision --debug

# Reprovision infrastructure only
azd provision

# Redeploy application only
azd deploy
```

## 💡 专业提示

### 加快工作流的别名
```bash
# Add to your .bashrc or .zshrc
alias azdup='azd up'
alias azdm='azd monitor --live'
alias azds='azd show --output json'
alias azde='azd env'
```

### 函数快捷方式
```bash
# Quick environment switching
azd-env() {
    azd env select "$1" && azd show
}

# Quick deployment with monitoring
azd-deploy-watch() {
    azd deploy "$1" && azd monitor --overview
}

# Environment status
azd-status() {
    echo "Current environment:"
    azd env get-values
    echo "Services:"
    azd show --output json | jq -r '.services | keys[]'
}
```

## 📖 帮助和文档

### 获取帮助
```bash
# General help
azd --help
azd help

# Command-specific help
azd up --help
azd env --help
azd config --help

# Show version and build info
azd version
azd version --output json
```

### 文档链接
```bash
# Open documentation in browser
azd docs

# Show template documentation
azd template show <template-name> --docs
```

---

<strong>提示</strong>: 将这份速查表加入书签，并使用 `Ctrl+F` 快速查找所需命令!

---

<strong>导航</strong>
- <strong>上一课</strong>: [预检](../docs/chapter-06-pre-deployment/preflight-checks.md)
- <strong>下一课</strong>: [术语表](glossary.md)

---

> **💡 想在编辑器中获取 Azure 命令帮助吗?** 安装 [Microsoft Azure Agent Skills](https://skills.sh/microsoft/github-copilot-for-azure) ，并使用 `npx skills add microsoft/github-copilot-for-azure` ——包含 37 项技能，涵盖 AI、Foundry、部署、诊断等内容。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->