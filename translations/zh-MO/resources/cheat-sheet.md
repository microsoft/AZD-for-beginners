# 命令速查表－AZD 必備命令

<strong>所有章節快速參考</strong>
- **📚 課程首頁**: [AZD 初學者指南](../README.md)
- **📖 快速入門**: [第 1 章：基礎與快速入門](../README.md#-chapter-1-foundation--quick-start)
- **🤖 AI 命令**: [第 2 章：AI 優先開發](../README.md#-chapter-2-ai-first-development-recommended-for-ai-developers)
- **🔧 進階**: [第 4 章：基礎架構即程式碼](../README.md#️-chapter-4-infrastructure-as-code--deployment)

## 簡介

這份全面的速查表按類別整理最常用的 Azure Developer CLI 命令，並提供實用範例，方便快速查閱。無論是在開發、疑難排解，還是日常使用 azd 專案時，都十分適用。

## 學習目標

使用這份速查表，你將能夠：
- 即時查閱重要的 Azure Developer CLI 命令及其語法
- 了解命令如何按功能類別和用途分類
- 參考常見開發及部署情境的實用範例
- 使用疑難排解命令，迅速解決問題
- 有效查找進階設定及自訂選項
- 查找環境管理及多環境工作流程命令

## 學習成果

經常參考這份速查表後，你將能夠：
- 無需查閱完整文件，也能熟練執行 azd 命令
- 使用適當的診斷命令，迅速解決常見問題
- 有效管理多個環境及部署情境
- 按需要套用 azd 的進階功能及設定選項
- 透過有系統的命令步驟，疑難排解部署問題
- 善用 azd 捷徑及選項，改善工作流程

## 開始使用的命令

### 驗證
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

### 初始化專案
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

### 完整部署工作流程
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

### 僅限基礎架構
```bash
# Provision Azure resources
azd provision

# 🧪 Preview infrastructure changes
azd provision --preview
# Uses provider-specific planning (Bicep what-if / Terraform plan)
# It can require Azure reads and can run configured lifecycle hooks
```

### 僅限應用程式
```bash
# Deploy application code
azd deploy

# Deploy specific service
azd deploy web
azd deploy api

# Deploy all services
azd deploy --all
```

### 建置及封裝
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

> **`azd restore`** 下載應用程式的相依套件 (例如 npm、pip、NuGet、Maven 等。)。它會在 `azd package` 和 `azd deploy`期間自動執行，因此你很少需要直接呼叫它；手動執行可預先取得相依套件 (例如，預先暖機 CI 快取，或方便之後離線工作).

> **`azd package`** 準備可部署的成品，但不會部署應用程式服務。實際行為視乎語言及主機而定：容器封裝可以使用 Azure 遠端建置並將映像發佈至登錄，因此不一定能離線執行，也不一定不會對 Azure 寫入資料。 `azd deploy` 可以自動封裝；如需成品或建置檢查，請使用獨立的封裝步驟。


## 🌍 環境管理

### 環境操作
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

### 環境變數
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

環境檔案是純文字。切勿將 `azd env set` 視為機密儲存空間；請按需要使用 Key Vault 參考或受控識別。

## ⚙️ 設定命令

### 全域設定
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

### 專案設定
```bash
# Inspect user configuration (this is not azure.yaml validation)
azd config show

# Show project information
azd show

# Get service endpoints
azd show --output json
```

## 📊 監視及診斷

### 監視儀表板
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

Application Insights 必須由範本設定。目前 AZD 的 Live Metrics 選項不支援 Python 應用程式；請改用概覽、記錄，或範例中記載的追蹤工作流程。

### 查看容器記錄
```bash
# View logs via Azure CLI (for Container Apps)
az containerapp logs show --name <app-name> --resource-group <rg-name>

# Follow logs in real-time
az containerapp logs show --name <app-name> --resource-group <rg-name> --follow

# View logs from Azure Portal
azd monitor --logs
```

### Log Analytics 查詢
```bash
# Access Log Analytics via Azure Portal
azd monitor --logs

# Query logs using Azure CLI
az monitor log-analytics query \
  --workspace <workspace-id> \
  --analytics-query "AppTraces | where TimeGenerated > ago(1h)"
```

## 🛠️ 維護命令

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

## 🔧 進階命令

### 管線及 CI/CD
```bash
# Configure GitHub Actions
azd pipeline config

# Configure Azure DevOps
azd pipeline config --provider azdo

# Inspect supported pipeline configuration options
azd pipeline config --help
```

### 基礎架構管理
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

### 專案資訊
```bash
# Show project status and endpoints
azd show

# Show detailed project info as JSON
azd show --output json

# Get service endpoints
azd show --output json | jq '.services'
```

## 🤖 AI 及擴充功能命令

### AZD 擴充功能

Foundry GA 參考資料已於 2026-11-09 更新： `microsoft.foundry` 已公布的 1.0 套件 [2026 年 11 月 5 日](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)。請使用 `azd >= 1.37.0`；元件各自獨立版本化，可選的預覽功能亦維持其各自的狀態。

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

此套件不包括評估、資料集、微調或自訂模型。仍可安裝個別核心擴充功能。請參閱 [GA 託管代理程式操作指南](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) 以取得可執行的範例，當中使用 Python 3.13+、最新版 uv、權限及模型配額。

### AI 代理程式命令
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

`--template`/`-t` 取代已棄用的 `--manifest`/`-m` 拼法；舊版資訊清單需要遷移。目前沒有 agent-init `--host containerapp` 選項。受控執行環境、語音及長時間執行的預覽功能，需要在各自的 shell/CI 環境中選擇啟用；請參閱 [AI CLI 參考資料](../docs/chapter-08-production/production-ai-practices.md#optional-preview-features).

本機測試仍會使用 Azure 模型部署，並產生費用。如需清理， `azd down` 會刪除新建立的 Foundry 專案資源群組，但會保留重用專案中的資源；請另行只移除你擁有且不需要的資源。

### AI 評估及最佳化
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

Agents beta.22 以 `azd ai eval` 取代舊版評估命令，來自 `azure.ai.evaluations`。新的評估設定使用 camelCase 鍵。最佳化 `--config` 需要獨立的最佳化 API 要求， <strong>而非</strong> 舊版 `eval.yaml` 或新版 `azure.eval.yaml`；如要重用評估，請使用 `--eval`/`--eval-config` 。請參閱 [評估設定](../docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) 及 [最佳化遷移](../docs/chapter-08-production/production-ai-practices.md#optimization-configuration-migration).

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

執行器片段並非完整工作流程。請提交已審核的評估設定及非機密資產，授予資料集/評估器/模型存取權，並為每個階段使用一個環境。請參閱 [已驗證的 CI/CD 範例](../docs/chapter-08-production/production-ai-practices.md#cicd-pipeline-configuration).

### MCP 伺服器 (Alpha)
```bash
# Start the MCP server for your project
azd mcp start

# Manage tool consent for MCP operations
azd copilot consent list
```

### 基礎架構產生
```bash
# Generate IaC files from your project definition
azd infra generate

# Inspect supported infrastructure operations
azd infra --help
```

---

## 🎯 快速工作流程

### 開發工作流程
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

### 多環境工作流程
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

### 疑難排解工作流程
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

## 🔍 偵錯命令

### 偵錯資訊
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

### 範本偵錯
```bash
# List available templates with details
azd template list --output json

# Show template information
azd template show <template-name>

# Inspect supported template operations
azd template --help
```

## 📁 檔案及目錄命令

### 專案結構
```bash
# Show current directory structure
tree /f  # Windows
find . -type f  # Linux/macOS

# Navigate to your project's directory
cd /path/to/your/project

# Show azd configuration directory
echo $AZD_CONFIG_DIR  # Usually ~/.azd
```

## 🎨 輸出格式

### JSON 輸出
```bash
# Get JSON output for scripting
azd show --output json
azd env list --output json
azd config show --output json

# Parse with jq
azd show --output json | jq -r '.services.web.ingressUrl'
azd env get-values --output json | jq -r '.DATABASE_URL'
```

### 表格輸出
```bash
# Human-readable environment table
azd env list

# View deployed services
azd show --output json | jq '.services | keys'
```

## 🔧 常用命令組合

### 健康狀態檢查指令碼
```bash
#!/bin/bash
# Quick health check
azd show
azd env get-values
azd monitor --logs
```

### 部署驗證
```bash
#!/bin/bash
# Pre-deployment validation
azd show
azd provision --preview  # Preview changes before deploying
az account show
```

### 環境比較
```bash
#!/bin/bash
# Compare environments
for env in dev staging production; do
    echo "=== $env ==="
    azd show --environment "$env" --output json | jq '.services'
done
```

### 資源清理指令碼
```bash
#!/bin/bash
# Review environments, then explicitly select the one to remove
azd env list
azd down --environment <environment-name>
```

## 📝 環境變數

### 常用環境變數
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

## 🚨 緊急命令

### 快速修正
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

### 復原命令
```bash
# Inspect before retrying; deletion/purge is not a routine recovery step
azd show
azd provision --debug

# Reprovision infrastructure only
azd provision

# Redeploy application only
azd deploy
```

## 💡 實用提示

### 加快工作流程的別名
```bash
# Add to your .bashrc or .zshrc
alias azdup='azd up'
alias azdm='azd monitor --live'
alias azds='azd show --output json'
alias azde='azd env'
```

### 函式捷徑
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

## 📖 說明及文件

### 取得說明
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

### 文件連結
```bash
# Open documentation in browser
azd docs

# Show template documentation
azd template show <template-name> --docs
```

---

<strong>提示</strong>: 將這份速查表加入書籤，並使用 `Ctrl+F` 快速找出所需的命令!

---

<strong>導覽</strong>
- <strong>上一課</strong>: [預檢](../docs/chapter-06-pre-deployment/preflight-checks.md)
- <strong>下一課</strong>: [詞彙表](glossary.md)

---

> **💡 想在編輯器中取得 Azure 命令說明?** 請安裝 [Microsoft Azure Agent Skills](https://skills.sh/microsoft/github-copilot-for-azure) ，當中包括 `npx skills add microsoft/github-copilot-for-azure` — 涵蓋 AI、Foundry、部署、診斷等範疇的 37 項技能。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->