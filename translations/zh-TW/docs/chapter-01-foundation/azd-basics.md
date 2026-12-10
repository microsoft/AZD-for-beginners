# AZD 基礎 - 核心概念與基礎知識

**章節導覽：**
- **📚 課程首頁**: [AZD 初學者指南](../../README.md)
- **📖 目前章節**: 第 1 章 - 基礎與快速入門
- **⬅️ 上一章**: [課程總覽](../../README.md#-chapter-1-foundation--quick-start)
- **➡️ 下一章**: [安裝與設定](installation.md)
- **🚀 下一章**: [第 2 章：AI 優先開發](../chapter-02-ai-development/microsoft-foundry-integration.md)

## 簡介

> 已根據 `azd 1.37.2` 審閱（2026 年 11 月）。Bash 命令使用必須替換的引號括住的預留位置。範本工作流程使用 `.` 初始化目前目錄；若未提供目錄引數，範本初始化會建立子目錄，且不會變更 Shell 的工作目錄。進階程式碼片段僅供說明，並非完整專案。

本課程將介紹 Azure Developer CLI (azd)，這是一款功能強大的命令列工具，可加速您從本機開發到部署至 Azure 的歷程。您將學習基本概念與核心功能，並了解 azd 如何簡化雲端原生應用程式的部署。

## 學習目標

完成本課程後，您將能夠：
- 了解 Azure Developer CLI 是什麼以及其主要用途
- 學習範本、環境和服務的核心概念
- 探索範本導向開發和基礎架構即程式碼等重要功能
- 了解 azd 專案結構和工作流程
- 做好準備，為您的開發環境安裝並設定 azd

## 學習成果

完成本課程後，您將能夠：
- 說明 azd 在現代雲端開發工作流程中的角色
- 識別 azd 專案結構中的元件
- 說明範本、環境和服務如何協同運作
- 了解使用 azd 實作基礎架構即程式碼的優點
- 辨識不同的 azd 命令及其用途

## 什麼是 Azure Developer CLI (azd)？

Azure Developer CLI (azd) 是一款命令列工具，旨在加速您從本機開發到部署至 Azure 的歷程。它能簡化在 Azure 上建置、部署和管理雲端原生應用程式的流程。

### 使用 azd 可以部署什麼？

azd 支援各式各樣的工作負載，而且支援範圍持續擴大。目前，您可以使用 azd 部署：

| 工作負載類型 | 範例 | 工作流程相同嗎？ |
|---------------|----------|----------------|
| <strong>傳統應用程式</strong> | Web 應用程式、REST API、靜態網站 | ✅ `azd up` |
| <strong>服務和微服務</strong> | Container Apps、Function Apps、多服務後端 | ✅ `azd up` |
| **AI 驅動的應用程式** | 使用 Microsoft Foundry Models 的聊天應用程式、使用 AI Search 的 RAG 解決方案 | ✅ `azd up` |
| <strong>智慧代理程式</strong> | 由 Foundry 託管的代理程式、多代理程式協調流程 | ✅ `azd up` |

關鍵在於，**無論您部署什麼，azd 的生命週期都維持不變**。您會初始化專案、佈建基礎架構、部署程式碼、監視應用程式，並在完成後清除資源，無論是簡單的網站還是精密的 AI 代理程式皆然。

這種一致性是刻意設計的。azd 將 AI 功能視為應用程式可使用的另一種服務，而不是根本上有所不同的事物。從 azd 的角度來看，由 Microsoft Foundry Models 支援的聊天端點，只是另一個需要設定和部署的服務。

### 🎯 為什麼使用 AZD？實際比較

讓我們比較部署含資料庫的簡單 Web 應用程式：

#### ❌ 不使用 AZD：手動部署至 Azure（30 分鐘以上）

**僅供說明的 Bash 比較範例，並非可執行的應用程式入門範本。** 此範例假設已有應用程式程式碼、唯一的資源名稱、Azure CLI 驗證，以及所需的任何 CLI 擴充功能。若要使用受支援的端對端流程，請使用下方的範本練習。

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

**問題：**
- ❌ 必須記住並依序執行 15 個以上的命令
- ❌ 需要 30-45 分鐘的手動作業
- ❌ 容易出錯（拼字錯誤、參數錯誤）
- ❌ 認證資料需要明確處理；偵錯記錄和 Shell 追蹤可能會暴露這些資料
- ❌ 發生故障時沒有自動復原功能
- ❌ 難以供團隊成員重複執行
- ❌ 每次都不一樣（無法重現）

#### ✅ 使用 AZD：自動化部署（5 個命令，10-15 分鐘）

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

**優點：**
- ✅ **5 個命令**，相較於 15 個以上的手動步驟
- ✅ **總計 10-15 分鐘**（大部分時間是在等候 Azure）
- ✅ <strong>減少手動錯誤</strong> - 一致的範本導向工作流程
- ✅ <strong>安全的祕密管理</strong> - 許多範本會使用 Azure 管理的祕密儲存體
- ✅ <strong>可重複的部署</strong> - 每次都使用相同的工作流程
- ✅ <strong>可重複的基礎架構定義</strong> - 仍受配額、區域可用性和範本版本影響
- ✅ <strong>適合團隊使用</strong> - 任何人都可以使用相同的命令進行部署
- ✅ <strong>基礎架構即程式碼</strong> - 使用版本控制的 Bicep 範本
- ✅ <strong>由範本定義的監視功能</strong> - 範本包含時使用 Application Insights

### 時間與可靠性

上述時間是估算值，並非基準測試。azd 可減少您需要協調的命令數量，但不保證部署時間、不會消除錯誤，也不會提供自動應用程式／資料庫復原功能。請在原始程式碼控制中保留可運作的版本，並測試復原程序。

## 核心概念

### 範本
範本是 azd 的基礎。範本包含：
- <strong>應用程式程式碼</strong> - 您的原始程式碼和相依性
- <strong>基礎架構定義</strong> - 使用 Bicep 或 Terraform 定義的 Azure 資源
- <strong>設定檔</strong> - 設定和環境變數
- <strong>部署指令碼</strong> - 自動化部署工作流程

### 環境
環境代表不同的部署目標：
- <strong>開發</strong> - 用於測試和開發
- <strong>預備</strong> - 正式環境前的環境
- <strong>正式環境</strong> - 上線運作的正式環境

每個環境都會維護自己的：
- 環境名稱和值；資源隔離取決於基礎架構範本
- 設定
- 部署狀態

### 服務
`azure.yaml` 中的服務描述可部署的應用程式元件：
- <strong>前端</strong> - Web 應用程式、SPA
- <strong>後端</strong> - API、微服務

資料庫和儲存體通常是以基礎架構資源的形式佈建，而不是虛構 `host: postgres` 這類服務主機。

## 重要功能

### 1. 範本導向開發
```bash
# Browse available templates
azd template list

# Initialize from a template
azd init --template "<template-name>" .
```

### 2. 基礎架構即程式碼
- **Bicep** - Azure 專屬領域的語言
- **Terraform** - 多雲端基礎架構工具
- Bicep 會編譯成 ARM 範本；原始 ARM JSON 並非獨立內建的 `infra.provider`。

### 3. 整合式工作流程
```bash
# Complete deployment workflow
azd up            # Provision + Deploy this is hands off for first time setup

# 🧪 NEW: Preview infrastructure changes before deployment (SAFE)
azd provision --preview    # Simulate infrastructure deployment without making changes

azd provision     # Create Azure resources if you update the infrastructure use this
azd deploy        # Deploy application code or redeploy application code once update
azd down          # Clean up resources
```

#### 🛡️ 使用預覽安全地規劃基礎架構
`azd provision --preview` 命令讓安全部署大幅進步：
- <strong>模擬執行分析</strong> - 顯示將要建立、修改或刪除的項目
- <strong>不會套用基礎架構變更</strong> - 檢視提供者的變更；請先檢查專案掛勾，因為掛勾可能會執行具有副作用的命令
- <strong>團隊協作</strong> - 在部署前分享預覽結果
- <strong>成本規劃的參考資料</strong> - 檢查提議的 SKU，再使用 Azure 定價計算機估算價格；預覽不會計算價格

```bash
# Example preview workflow
azd provision --preview           # See what will change
# Review the output, discuss with team
azd provision                     # Apply changes with confidence
```

### 📊 視覺化：AZD 開發工作流程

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

**工作流程說明：**
1. <strong>初始化</strong> - 從範本或新專案開始
2. <strong>驗證</strong> - 使用 Azure 進行驗證
3. <strong>環境</strong> - 建立隔離的部署環境
4. <strong>預覽</strong> - 🆕 一律先預覽基礎架構變更（安全作法）
5. <strong>佈建</strong> - 建立／更新 Azure 資源
6. <strong>部署</strong> - 推送您的應用程式程式碼
7. <strong>監視</strong> - 觀察應用程式效能
8. <strong>反覆調整</strong> - 進行變更並重新部署程式碼
9. <strong>清除</strong> - 完成後移除資源

### 4. 環境管理
```bash
# Create and manage environments
azd env new "<environment-name>"
azd env select "<environment-name>"
azd env list
```

### 5. 擴充功能和 AI 命令

azd 使用擴充功能系統，在核心 CLI 之外新增功能。這對 AI 工作負載尤其實用：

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

**代理程式的完整生命週期。** GA `microsoft.foundry` 套件包含 `azure.ai.agents` 和其他六個核心擴充功能。若要進行評估，請另外安裝 `azure.ai.evaluations`。此工作流程請使用 `azd >= 1.37.0`。您不需要在一開始就使用所有這些功能：

| 階段 | 命令 | 功能 |
|-------|---------|--------------|
| <strong>建置範本</strong> | `azd ai agent init --template <path-to-azure.yaml>` | 採用最新的代理程式專案範本 |
| <strong>在本機執行</strong> | `azd ai agent run`，然後在另一個終端機中執行 `azd ai agent invoke --local "Test prompt"` | 在 Agent Inspector 中檢查本機活動；模型呼叫仍會使用 Azure |
| <strong>部署</strong> | `azd deploy` | 對於程式碼模式的託管代理程式，上傳原始碼以進行遠端 Foundry 建置 |
| <strong>測試</strong> | `azd ai agent invoke` | 呼叫代理程式並檢視回應時間 |
| <strong>評估</strong> | `azd ai eval init`、`generate`、`run start` | 使用獨立擴充功能設定、部署並執行評估 |
| <strong>改善</strong> | `azd ai agent optimize --eval <evaluation-name> --optimize-model <optimizer-deployment>` | 重複使用相容的評估來最佳化代理程式 |
| <strong>檢查</strong> | `azd ai agent endpoint show` | 檢視即時端點設定 |
| <strong>清除</strong> | `azd ai agent delete` | 刪除託管代理程式及其所有版本 |

> 請從 [GA 託管代理程式逐步指南](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) 開始，其中涵蓋先決條件、佈建和安全清除。請參閱 [AZD AI CLI 命令](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) 參考資料，進一步了解擴充功能。

## 📁 專案結構

一般的 azd 專案結構：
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

## 🔧 設定檔

### azure.yaml
主要的專案設定檔：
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
專案本機的預設環境選擇（僅供說明；由 azd 管理）：
```json
{
  "defaultEnvironment": "dev"
}
```

## 🎪 常見工作流程與實作練習

> **💡 學習提示：** 請依序完成這些練習，逐步培養 AZD 技能。

### 🎯 練習 1：初始化您的第一個專案

**目標：** 建立 AZD 專案並探索其結構

**步驟：**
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

**✅ 成功：** 您已有 azure.yaml、infra/ 和 src/ 目錄

---

### 🎯 練習 2：部署至 Azure

**目標：** 完成端對端部署

**步驟：**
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

**預計時間：** 10-15 分鐘  
**✅ 成功：** 應用程式 URL 可在瀏覽器中開啟

---

### 🎯 練習 3：多個環境

**目標：** 部署至開發和預備環境

**步驟：**
```bash
# Already have dev, create staging
azd env new staging
azd env set AZURE_LOCATION westus2
azd up

# Switch between them
azd env list
azd env select dev
```

**✅ 成功：** Azure 入口網站中有兩個獨立的資源群組

**清除：** 練習 3 會建立第二個需要付費的部署。完成後請刪除兩者：

```bash
azd down --environment dev
azd down --environment staging
```

---

### 🛡️ 破壞性清除：`azd down --force --purge`

若您確定要刪除所選環境的 Azure 資源：

```bash
azd down --force --purge
```

**功能說明：**
- `--force`：不會顯示確認提示
- `--purge`：也會永久刪除支援軟刪除的資源（例如 Key Vault），但須符合清除保護條件。此操作不會刪除本機的 `.azure/` 目錄。

**使用時機：** 不再需要暫時性環境時。發生驗證、配額或設定錯誤時，請勿將破壞性清除視為第一個處理方式。

---

## 🎪 原始工作流程參考

### 開始新專案
```bash
# Method 1: Use existing template
azd init --template todo-nodejs-mongo .

# Method 2: Start from scratch
azd init

# Method 3: Use current directory
azd init .
```

### 開發週期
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
`azd down --force --purge` 命令能徹底移除您的 azd 環境及所有相關資源。以下說明各個旗標的功能：
```
--force
```
- 略過確認提示。
- 適用於不便手動輸入的自動化或指令碼。
- 不會略過權限、清除保護或刪除失敗等狀況。

```
--purge
```
永久刪除支援軟刪除的 Azure 資源，不會另外要求確認。仍須符合清除保護和權限條件。此操作<strong>不會</strong>移除本機環境或 `.azure/` 資料夾。


### 為什麼要同時使用兩者？
只有在您確定要刪除所選環境的 Azure 資源並清除可復原的資源時，才同時使用兩者。這是破壞性清除，不是一般的修復方式或本機狀態重設方式。

在 Azure 入口網站中手動刪除資源後，或切換範本、環境或資源群組命名慣例時，這項功能特別實用。


### 管理多個環境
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

## 🔐 驗證與認證資料

請區分部署驗證（`azd auth login`）和應用程式 SDK 驗證（`DefaultAzureCredential`）。兩者彼此獨立。azd 預設不會使用 Azure CLI 認證資料。

### Azure CLI 驗證（`az login`）

執行 `azd auth login` 以供 azd 使用。下列 Azure CLI 命令為選用，且會另外驗證 `az` 命令：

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

### 驗證流程
1. <strong>互動式登入</strong>：開啟您的預設瀏覽器以進行驗證
2. <strong>裝置代碼流程</strong>：適用於無法存取瀏覽器的環境
3. <strong>服務主體</strong>：適用於自動化和 CI/CD 情境
4. <strong>受控識別</strong>：適用於裝載於 Azure 的應用程式

### DefaultAzureCredential 鏈

`DefaultAzureCredential` 是一種認證類型，會依照特定順序自動嘗試多個認證來源，提供簡化的驗證體驗：

#### 應用程式 SDK 認證鏈

實際的鏈取決於 Azure Identity SDK 的語言、版本、已安裝的外掛程式和選項。此圖僅為概念示意，並非固定的 azd 驗證順序；近期的 SDK 也可能包含 Azure Developer CLI 認證。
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

#### 1. 環境變數
```bash
# Set environment variables for service principal
export AZURE_CLIENT_ID="<app-id>"
export AZURE_CLIENT_SECRET="<password>"
export AZURE_TENANT_ID="<tenant-id>"
```

#### 2. 工作負載身分識別 (Kubernetes/GitHub Actions)
以下情況會自動使用：
- 使用工作負載身分識別的 Azure Kubernetes Service (AKS)
- 使用 OIDC 同盟的 GitHub Actions
- 其他同盟身分識別情境

#### 3. 受控識別
適用於下列 Azure 資源：
- 虛擬機器
- App Service
- Azure Functions
- Container Instances

```bash
# Inspect a deployed Container App's configured identity (requires az login)
az containerapp show --name "<app-name>" --resource-group "<rg-name>" --query identity
```

#### 4. 開發人員工具整合
- **Visual Studio**：自動使用已登入的帳戶
- **VS Code**：是否支援取決於 SDK 及其支援的代理程式／外掛程式設定
- **Azure CLI**：使用 `az login` 認證（本機開發最常見）

### AZD 驗證設定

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

### 驗證最佳做法

#### 本機開發
```bash
# 1. Log in to azd
azd auth login

# 2. Select the subscription for this initialized environment
azd env set AZURE_SUBSCRIPTION_ID "<subscription-id>"

# 3. Check azd sign-in details (read the status message)
azd auth login --check-status
```

#### CI/CD 管線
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

#### 生產環境
- 在 Azure 資源上執行時，使用 <strong>受控識別</strong>
- 在自動化情境中使用 <strong>服務主體</strong>
- 避免將認證儲存在程式碼或設定檔中
- 使用 **Azure Key Vault** 儲存敏感設定

### 常見驗證問題與解決方法

#### 問題：「找不到訂用帳戶」
```bash
# Solution: Set default subscription
az account list --output table
az account set --subscription "<subscription-id>"
azd env set AZURE_SUBSCRIPTION_ID "<subscription-id>"
```

#### 問題：「權限不足」
```bash
# Solution: Check and assign required roles
az role assignment list --assignee $(az account show --query user.name --output tsv)

# Common required roles:
# - Contributor (for resource management)
# - User Access Administrator (for role assignments)
```

#### 問題：「權杖已過期」
```bash
# Solution: Re-authenticate
az logout
az login
azd auth logout
azd auth login
```

### 不同情境中的驗證

#### 本機開發
```bash
# Personal development account
az login
azd auth login
```

#### 團隊開發
```bash
# Use specific tenant for organization
az login --tenant contoso.onmicrosoft.com
azd auth login --tenant-id "<tenant-id>"
```

#### 多租用戶情境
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

### 安全性考量

1. <strong>認證儲存</strong>：絕不將認證儲存在原始程式碼中
2. <strong>限制範圍</strong>：服務主體應遵循最低權限原則
3. <strong>權杖輪替</strong>：定期輪替服務主體密碼
4. <strong>稽核軌跡</strong>：監控驗證和部署活動
5. <strong>網路安全性</strong>：盡可能使用私人端點

### 驗證疑難排解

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

## 命令探索

### 探索
```bash
azd template list              # Browse templates
azd template list --help       # Template discovery options
azd init --help               # Initialization options
```

### 專案管理
```bash
azd show                     # Project overview
azd env list                # Available environments and selected default
azd config show            # Configuration settings
```

### 監控
```bash
azd monitor                  # Open Azure portal monitoring
azd monitor --logs           # View application logs
azd monitor --live           # View live metrics
azd pipeline config          # Set up CI/CD
```

## 最佳做法

### 1. 使用有意義的名稱
```bash
# Good
azd env new production-east
azd init --template todo-nodejs-mongo .

# Avoid
azd env new env1
azd init --template template1 .
```

### 2. 善用範本
- 從現有範本開始
- 依照需求自訂
- 為組織建立可重複使用的範本

### 3. 環境隔離
- 為開發／預備／生產環境使用個別環境
- 絕不從本機電腦直接部署至生產環境
- 使用 CI/CD 管線進行生產環境部署

### 4. 設定管理
- 使用受控識別和 Key Vault 管理祕密；一般的 `azd env set` 值會以純文字儲存在本機
- 將設定保存在版本控制中
- 記錄環境專屬設定

## 學習進程

### 初學者（第 1-2 週）
1. 安裝 azd 並完成驗證
2. 部署簡單的範本
3. 了解專案結構
4. 學習基本命令（up、down、deploy）

### 中級（第 3-4 週）
1. 自訂範本
2. 管理多個環境
3. 了解基礎結構程式碼
4. 設定 CI/CD 管線

### 進階（第 5 週以上）
1. 建立自訂範本
2. 進階基礎結構模式
3. 多區域部署
4. 企業級設定

## 下一步

**📖 繼續學習第 1 章：**
- [安裝與設定](installation.md) - 安裝並設定 azd
- [您的第一個專案](first-project.md) - 完成實作教學課程
- [設定指南](../chapter-03-configuration/configuration.md) - 進階設定選項

**🎯 準備好進入下一章了嗎？**
- [第 2 章：AI 優先開發](../chapter-02-ai-development/microsoft-foundry-integration.md) - 開始建置 AI 應用程式

## 其他資源

- [Azure Developer CLI 概觀](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [範本庫](https://azure.github.io/awesome-azd/)
- [社群範例](https://github.com/Azure-Samples)

---

## 🙋 常見問題

### 一般問題

**問：AZD 和 Azure CLI 有什麼不同？**

答：Azure CLI (`az`) 用於管理個別 Azure 資源。AZD (`azd`) 則用於管理整個應用程式：

```bash
# Azure CLI - Low-level resource management
az webapp create --name myapp --resource-group rg
az sql server create --name myserver --resource-group rg
# ...many more commands needed

# AZD - Application-level management
azd up  # Deploys entire app with all resources
```

**可以這樣想：**
- `az` = 操作個別樂高積木
- `azd` = 使用完整的樂高套裝

---

**問：使用 AZD 需要懂 Bicep 或 Terraform 嗎？**

答：不需要！從範本開始：
```bash
# Use existing template - no IaC knowledge needed
azd init --template todo-nodejs-mongo .
azd up
```

之後可以學習 Bicep 來自訂基礎結構。範本提供可供學習的實用範例。

---

**問：執行 AZD 範本的費用是多少？**

答：費用會因區域、SKU、運作時間、資料庫模式和模型使用量而異。即使處於閒置狀態，開發環境每月也可能產生可觀費用；請勿假設費用一定落在 $50-150 的通用範圍內：

```bash
# Preview resource changes (not prices)
azd provision --preview

# Always cleanup when not using
azd down --force --purge  # Removes all resources
```

**專業提示：** 在可用時使用免費層：
- App Service：F1（免費）層
- Azure OpenAI：沒有一般適用且保證每月提供的免費權杖額度；請查詢目前的模型與優惠定價
- Cosmos DB：符合資格的佈建輸送量帳戶可選擇免費層；無伺服器範本不會自動符合資格

---

**問：可以將 AZD 用於現有的 Azure 資源嗎？**

答：可以，但從頭開始會比較容易。AZD 在管理完整生命週期時效果最佳。若要使用現有資源：

```bash
# Option 1: Import existing resources (advanced)
azd init
# Then modify infra/ to reference existing resources

# Option 2: Start fresh (recommended)
azd init --template "<verified-template-name>" .
azd up  # Creates new environment
```

---

**問：如何與隊友分享我的專案？**

答：將 AZD 專案提交至 Git（但不要提交 .azure 資料夾）：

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

每個人都會從相同的範本取得完全相同的基礎結構。

---

### 疑難排解問題

**問：「azd up」執行到一半失敗了，該怎麼辦？**

答：檢查錯誤、修正問題，然後重試：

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

**最常見的問題：** 選取了錯誤的 Azure 訂用帳戶
```bash
az account list --output table
az account set --subscription "<correct-subscription>"
azd env set AZURE_SUBSCRIPTION_ID "<correct-subscription-id>"
```

---

**問：如何只部署程式碼變更而不重新佈建？**

答：使用 `azd deploy`，而非 `azd up`：

```bash
azd up          # First time: provision + deploy (slow)

# Make code changes...

azd deploy      # Subsequent times: deploy only (fast)
```

速度比較：
- `azd up`：10-15 分鐘（佈建基礎結構）
- `azd deploy`：2-5 分鐘（僅程式碼）

---

**問：可以自訂基礎結構範本嗎？**

答：可以！編輯 `infra/` 中的 Bicep 檔案：

```bash
# After azd init
cd infra/
code main.bicep  # Edit in VS Code

# Preview changes
azd provision --preview

# Apply changes
azd provision
```

**提示：** 從小處著手——先變更 SKU：
```bicep
// infra/main.bicep
sku: {
  name: 'B1'  // Change to 'P1V2' for production
}
```

---

**問：如何刪除 AZD 建立的所有項目？**

答：一個命令即可移除所有資源：

```bash
azd down --force --purge

# This deletes:
# - Azure resources/resource groups discovered for the selected environment
# - Supported soft-deleted resources, if purge protection allows
# Local .azure files remain; shared/external resources may remain too.
```

**以下情況務必執行：**
- 完成範本測試後
- 切換至其他專案時
- 想要重新開始時

**費用檢查：** 在 Azure 中確認刪除作業，並檢查是否有保留或共用的資源。先前已產生的費用仍須支付。

---

**問：如果我不小心在 Azure 入口網站刪除了資源，該怎麼辦？**

答：AZD 狀態可能會不同步。可採用清除後重新開始的做法：

```bash
# 1. Delete remaining resources only if that is your intent
azd down --force --purge

# 2. Start fresh
azd up

# Alternative: Let AZD detect and fix
azd provision  # Will create missing resources
```

---

### 進階問題

**問：可以在 CI/CD 管線中使用 AZD 嗎？**

答：可以！以下是 GitHub Actions 範例：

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

**問：如何處理祕密和敏感資料？**

答：明確使用 Key Vault。`azd env set` 會將一般值寫入本機環境檔案；它不會自動建立保存庫、指派角色，或將祕密注入應用程式。

```bash
# Interactive: create/select a Key Vault secret and save its reference
azd env set-secret DATABASE_PASSWORD
```

您需要適當的保存庫權限。您的基礎結構／應用程式仍必須將祕密連接至其使用端，並授予執行階段身分存取權。請勿在記錄中輸出解析後的祕密值。

**絕不可提交：**
- `.azure/` 資料夾（包含環境資料）
- `.env` 檔案（本機祕密）
- 連接字串

---

**問：可以部署至多個區域嗎？**

答：可以，請為每個區域建立一個環境：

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

若要建置真正的多區域應用程式，請自訂 Bicep 範本，以同時部署至多個區域。

---

**問：遇到問題時可以在哪裡尋求協助？**

1. **AZD 文件：** https://learn.microsoft.com/azure/developer/azure-developer-cli/
2. **GitHub 問題：** https://github.com/Azure/azure-dev/issues
3. **Discord：** [Azure Discord](https://discord.gg/microsoft-azure) - #azure-developer-cli 頻道
4. **Stack Overflow：** 標記 `azure-developer-cli`
5. **本課程：** [疑難排解指南](../chapter-07-troubleshooting/common-issues.md)

**專業提示：** 提問前，請先執行：
```bash
azd show       # Shows current state
azd version    # Shows your version
```
在提問中附上這些資訊，以便更快獲得協助。

---

## 🎓 接下來呢？

現在您已了解 AZD 基礎知識。請選擇您的學習路徑：

### 🎯 初學者：
1. **下一步：** [安裝與設定](installation.md) - 在您的電腦上安裝 AZD
2. **接著：** [您的第一個專案](first-project.md) - 部署您的第一個應用程式
3. **練習：** 完成本課程中的所有 3 個練習

### 🚀 AI 開發人員：
1. **直接前往：** [第 2 章：AI 優先開發](../chapter-02-ai-development/microsoft-foundry-integration.md)
2. **部署：** 在空白的專案目錄中，從 `azd init --template get-started-with-ai-chat .` 開始
3. **學習：** 邊部署邊建置

### 🏗️ 資深開發人員：
1. **複習：** [設定指南](../chapter-03-configuration/configuration.md) - 進階設定
2. **探索：** [基礎結構即程式碼](../chapter-04-infrastructure/provisioning.md) - 深入了解 Bicep
3. **建置：** 為您的技術堆疊建立自訂範本

---

**章節導覽：**
- **📚 課程首頁**：[AZD 初學者指南](../../README.md)
- **📖 目前章節**：第 1 章 - 基礎與快速入門  
- **⬅️ 上一頁**：[課程概觀](../../README.md#-chapter-1-foundation--quick-start)
- **➡️ 下一頁**：[安裝與設定](installation.md)
- **🚀 下一章**：[第 2 章：AI 優先開發](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->