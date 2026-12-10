# 設定指南

**章節導覽:**
- **📚 課程首頁**: [AZD 初學者指南](../../README.md)
- **📖 目前章節**: 第 3 章 - 設定與驗證
- **⬅️ 上一節**: [你的第一個專案](../chapter-01-foundation/first-project.md)
- **➡️ 下一節**: [部署指南](../chapter-04-infrastructure/deployment-guide.md)
- **🚀 下一章**: [第 4 章：基礎設施即程式碼](../chapter-04-infrastructure/deployment-guide.md)

## 簡介

> 已根據以下版本審核： `azd 1.37.2` (2026 年 11 月)。Bash 指令假設你已初始化 azd 專案。除非明確說明是完整檔案，否則 YAML/Bicep 程式碼片段均需合併至相應的專案檔案，並非可獨立執行的專案。

本全面指南涵蓋如何設定 Azure Developer CLI，以優化開發及部署工作流程。你將了解設定階層、環境管理、驗證方法及進階設定模式，從而實現高效安全的 Azure 部署。

## 學習目標

完成本課後，你將會：
- 掌握 azd 設定階層，並了解設定的優先次序
- 有效設定全域及專案專屬設定
- 管理具有不同設定的多個環境
- 實施安全的驗證及授權模式
- 了解適用於複雜情境的進階設定模式

## 學習成果

完成本課後，你將能夠：
- 設定 azd 以優化開發工作流程
- 建立及管理多個部署環境
- 實施安全的設定管理措施
- 排解與設定相關的問題
- 按特定組織需求自訂 azd 的行為

本全面指南涵蓋如何設定 Azure Developer CLI，以優化開發及部署工作流程。

## 了解 azd 專案中的 AI 代理

如果你剛接觸 AI 代理，以下是一個在 azd 世界中理解它們的簡單方法。

### 甚麼是代理？

代理是一種軟件，能夠接收請求、推理並採取行動，通常會呼叫 AI 模型、查詢資料或調用其他服務。在 azd 專案中，代理只是另一個 <strong>服務</strong> 與你的網頁前端或 API 後端並列。

### 代理如何融入 azd 專案結構

azd 專案由三個層面組成： <strong>基礎設施</strong>, <strong>程式碼</strong>, 以及 <strong>設定</strong>. 代理與其他服務一樣，會融入這些層面：

| 層面 | 對傳統應用程式的作用 | 對代理的作用 |
|-------|-------------------------------------|---------------------------|
| <strong>基礎設施</strong> (`infra/`) | 佈建網頁應用程式及資料庫 | 佈建 AI 模型端點、搜尋索引或代理主機 |
| <strong>程式碼</strong> (`src/`) | 包含前端及 API 原始碼 | 包含代理邏輯及提示詞定義 |
| <strong>設定</strong> (`azure.yaml`) | 列出服務及其託管目標 | 將代理列為服務，並指向其程式碼及主機 |

### 以下檔案的作用： `azure.yaml`

你現在不需要記住語法。概念上， `azure.yaml` 是用來告訴 azd 以下資訊的檔案： *"這些是組成我的應用程式的服務，以及其程式碼的位置."*

當你的專案包含 AI 代理時， `azure.yaml` 只需將該代理列為其中一個服務。azd 便會知道要佈建適當的基礎設施 (例如 Microsoft Foundry Models 端點或用來託管代理的 Container App) 並部署你的代理程式碼，就像處理網頁應用程式或 API 一樣。

這表示你無需學習任何根本不同的東西。如果你了解 azd 如何管理網頁服務，就已經了解它如何管理代理。

## 設定階層

azd 有多個不同的設定位置，而非單一通用的覆蓋層：
- <strong>全域使用者偏好設定</strong>: `~/.azd/config.json`，由以下項目管理： `azd config`.
- <strong>專案定義</strong>: `azure.yaml` 指定服務、基礎設施及鉤點。
- <strong>本機環境選擇</strong>: `.azure/config.json`.
- <strong>各環境的值</strong>: `.azure/<name>/.env`，由以下項目管理： `azd env`；其他設定則存放在該環境的以下項目中： `config.json`.
- <strong>旗標及程序變數</strong>: 只覆蓋特定指令/供應器支援的設定。

任意的 `azd env set` 值不會自動成為基礎設施參數或已部署應用程式的設定。請在參數檔案、支援的服務設定或鉤點中明確參照它。

## 全域設定

### 設定全域預設值
```bash
# Set default subscription
azd config set defaults.subscription "12345678-1234-1234-1234-123456789abc"

# Set default location
azd config set defaults.location "eastus2"

# View all global configuration
azd config show

# Remove a configuration
azd config unset defaults.location
```

### 常見全域設定
```bash
# Discover supported settings instead of inventing configuration keys
azd config options
azd config list-alpha

# Explicit opt-in only: use Azure CLI credentials rather than azd's default login
azd config set auth.useAzCliAuth true
# Restore azd's default credential behavior
azd config unset auth.useAzCliAuth

# Use per-command flags for supported behavior
azd show --output json
azd deploy --timeout 1800   # seconds; stops waiting, not the Azure-side deployment
```

## 🏗️ 專案設定

### azure.yaml 結構
以下 `azure.yaml` 檔案是 azd 專案的核心：

```yaml
# Minimum configuration
name: my-awesome-app
metadata:
  template: my-template@1.0.0

# Service definitions
services:
  # Frontend service
  web:
    project: ./src/web              # Source code location
    language: js                    # Programming language
    host: appservice               # Azure service type
    dist: dist                     # Build output directory
    
  # Backend API service  
  api:
    project: ./src/api
    language: python
    host: containerapp
    docker:
      context: .
      path: Dockerfile
    
# Infrastructure configuration
infra:
  provider: bicep                   # Infrastructure provider
  path: ./infra                    # Infrastructure code location

# Deployment hooks
hooks:
  preprovision:                    # Before infrastructure deployment
    shell: sh
    run: |
      echo "Preparing infrastructure..."
      ./scripts/validate-config.sh
      
  postprovision:                   # After infrastructure deployment
    shell: pwsh
    run: |
      Write-Host "Infrastructure deployed successfully"
      ./scripts/setup-database.ps1
      
  predeploy:                       # Before application deployment
    shell: sh
    run: |
      echo "Building application..."
      npm run build
      
  postdeploy:                      # After application deployment
    shell: sh
    run: |
      echo "Running post-deployment tests..."
      npm run test:integration

# Pipeline configuration
pipeline:
  provider: github                 # CI/CD provider
  variables:
    - AZURE_CLIENT_ID
    - AZURE_TENANT_ID
  secrets:
    - AZURE_CLIENT_SECRET
```

這是 <strong>專案定義範例</strong>, 而非隨附的起始專案。執行前，請建立所參照的原始碼目錄、鉤點指令碼、套件指令碼及相應的 `infra/main.bicep`/`main.parameters.json` 。資料庫屬於基礎設施； `postgres` 並非內建服務主機。基礎設施參數應放在供應器的參數檔案中，而非 `infra.parameters`.

### 服務設定選項

#### 主機類型
```yaml
services:
  web-static:
    host: staticwebapp           # Azure Static Web Apps
    
  web-dynamic:
    host: appservice            # Azure App Service
    
  api-containers:
    host: containerapp          # Azure Container Apps
    
  api-functions:
    host: function              # Azure Functions
    
  api-spring:
    host: springapp             # Azure Spring Apps
```

#### 語言專屬建置鉤點

以下服務片段用來示範鉤點；請將它們合併至各服務實際的 `project` 及 `host`. `buildCommand` 和 `startCommand` 並非通用的 azd 服務屬性。請在應用程式、Dockerfile 或主機基礎設施中設定啟動方式。

```yaml
services:
  node-app:
    project: ./src/node
    host: appservice
    language: js
    hooks:
      prepackage:
        shell: sh
        run: npm run build
    
  python-app:
    project: ./src/python
    host: appservice
    language: python
    
  dotnet-app:
    project: ./src/dotnet
    host: appservice
    language: csharp
    
  java-app:
    project: ./src/java
    host: appservice
    language: java
```

## 🌟 環境管理

### 建立環境
```bash
# Create a new environment
azd env new development

# Create with specific location
azd env new staging --location "westus2"

# Create from template
azd env new production --subscription "prod-sub-id" --location "eastus"
```

### 環境設定
核心環境值存放在 `.azure/<env-name>/.env`，包括 `AZURE_ENV_NAME`, `AZURE_SUBSCRIPTION_ID`及 `AZURE_LOCATION`。如需設定其他環境 JSON 設定，請使用 `azd env config get/set` 。以下 JSON 是 <strong>概念性的應用程式狀態</strong>, 並非 azd 設定結構；請勿將它複製到 azd 的檔案中：

```json
{
  "version": 1,
  "environmentName": "development",
  "subscriptionId": "12345678-1234-1234-1234-123456789abc",
  "location": "eastus2",
  "resourceGroupName": "rg-myapp-dev-eastus2",
  "services": {
    "web": {
      "resourceId": "/subscriptions/.../resourceGroups/.../providers/Microsoft.Web/sites/web-abc123",
      "endpoints": ["https://web-abc123.azurewebsites.net"]
    },
    "api": {
      "resourceId": "/subscriptions/.../resourceGroups/.../providers/Microsoft.App/containerApps/api-def456",
      "endpoints": ["https://api-def456.azurecontainerapps.io"]
    }
  }
}
```

### 環境變數

**僅作純文字示範.** 一般的 `azd env set` 值會寫入 `.azure/<name>/.env` ，並可能由讀取指令列印出來。請勿將範例 API 金鑰用作真實憑證。機密資料請使用 `azd env set-secret` 並明確設定執行時連接。

```bash
# Set environment-specific variables
azd env set DATABASE_URL "postgresql://user:pass@host:5432/db"
azd env set API_KEY "secret-api-key"
azd env set DEBUG "true"

# View environment variables
azd env get-values

# Expected output:
# DATABASE_URL=postgresql://user:pass@host:5432/db
# API_KEY=secret-api-key
# DEBUG=true

# Remove environment variable
azd env unset DEBUG

# Verify removal
azd env get-values | grep DEBUG
# (should return nothing)
```

### 環境範本
在專案根目錄建立一個 **不含機密資料、手動維護的** `.env.example` ，以確保設定一致。azd 不會自動載入名為以下名稱的檔案： `env.template`:
```bash
# Required variables
AZURE_SUBSCRIPTION_ID=
AZURE_LOCATION=

# Application settings
DATABASE_NAME=
API_BASE_URL=
STORAGE_ACCOUNT_NAME=

# Optional development settings
DEBUG=false
LOG_LEVEL=info
```

### 在團隊中共用環境

當多人共同處理專案時，必須先商定 **哪些內容隨儲存庫共用，哪些保留在本機**. azd 將每個環境存放在 `.azure/` 資料夾中，但並非所有內容都應提交。

**以下項目的內容： `.azure/`:**

```
.azure/
├── config.json              # which env is currently selected (local)
└── <env-name>/
    ├── config.json          # additional environment settings
    └── .env                 # subscription, location, outputs; may contain secrets!
```

**應加入 gitignore 的內容.** azd 的預設 `.gitignore` 已排除 `.azure/`。請保持這個設定，因為 `.env` 檔案可能包含機密資料，而資源 ID 專屬於佈建資源的人。每位團隊成員都應在本機建立 <strong>自己的</strong> 環境：

```bash
# Every developer runs this once to get their own isolated environment
azd env new dev-alice
azd up
```

**在環境之間切換.** 管理多個環境的開發人員應在執行指令前選擇啟用的環境：

```bash
azd env list                 # see all local environments and which is default
azd env select staging       # make 'staging' the active environment
azd env get-values           # confirm you're pointed at the right one
```

**向團隊提供不含機密資料的預設值.** 提交 `.env.example` ，並將它放在被忽略的 `.azure/` 目錄以外。新團隊成員將它複製到本機被忽略的檔案，填入數值，然後使用以下指令明確匯入： `azd env set --file <local-file>`。切勿將空白佔位值匯入並覆蓋運作中的環境。

**CI/CD 中的環境.** 管線不會讀取你本機的 `.azure/` 資料夾。請改為將環境值設為管線變數/機密資料，azd 便會從程序環境讀取：

```bash
# In CI, azd reads these from the environment, not from .azure/
export AZURE_ENV_NAME=production
export AZURE_LOCATION=eastus2
export AZURE_SUBSCRIPTION_ID="<sub-id>"
azd provision --no-prompt
azd deploy --no-prompt
```

> **一般原則:** 基礎設施程式碼 (`infra/`, `azure.yaml`) 在 Git 中共用；環境 <em>狀態及機密資料</em> (`.azure/`) 則由各開發人員及管線各自管理。 `azd pipeline config` 會自動為你設定管線變數。

## 🔐 驗證設定

### Azure CLI 整合
```bash
# Explicit opt-in; NOT the default
azd config set auth.useAzCliAuth true

# Login with specific tenant
az login --tenant "<tenant-id>"

# Set default subscription
az account set --subscription "<subscription-id>"
```

### 服務主體驗證
適用於 CI/CD 管線：
```bash
# Set environment variables
export AZURE_CLIENT_ID="your-client-id"
export AZURE_CLIENT_SECRET="your-client-secret"
export AZURE_TENANT_ID="your-tenant-id"

# Authenticate azd explicitly (prefer pipeline federation over a long-lived secret)
azd auth login --client-id "$AZURE_CLIENT_ID" \
  --client-secret "$AZURE_CLIENT_SECRET" --tenant-id "$AZURE_TENANT_ID"
```

### 受控識別
適用於 Azure 託管環境：
```bash
# Enable managed identity authentication
azd auth login --managed-identity
# Alternative: choose an identity assigned to the host by client ID
azd auth login --managed-identity --client-id "<managed-identity-client-id>"
```

## 🏗️ 基礎設施設定

### Bicep 參數
在以下檔案中設定基礎設施參數： `infra/main.parameters.json`:
```json
{
  "$schema": "https://schema.management.azure.com/schemas/2019-04-01/deploymentParameters.json#",
  "contentVersion": "1.0.0.0",
  "parameters": {
    "environmentName": {
      "value": "${AZURE_ENV_NAME}"
    },
    "location": {
      "value": "${AZURE_LOCATION}"
    },
    "appServiceSkuName": {
      "value": "B1"
    },
    "databaseSkuName": {
      "value": "Standard_B1ms"
    }
  }
}
```

### Terraform 設定
對於 Terraform 專案，azd 會替換以下檔案中的佔位符： `infra/main.tfvars.json`。這些名稱必須與已宣告的 Terraform 輸入變數相符：
```json
{
  "environment_name": "${AZURE_ENV_NAME}",
  "location": "${AZURE_LOCATION}",
  "app_service_sku": "B1"
}
```

## 🚀 部署設定

### 建置設定
```yaml
# In azure.yaml
services:
  web:
    project: ./src/web
    host: appservice
    language: js
    dist: build
    hooks:
      prepackage:
        shell: sh
        run: |
          set -e
          NODE_ENV=production REACT_APP_API_URL="$API_URL" npm run build:prod
    
  api:
    project: ./src/api
    host: appservice
    language: python
    hooks:
      prepackage:
        shell: sh
        run: |
          set -e
          python -m pip install -r requirements.txt
          PYTHONPATH=src python -m pytest tests/
```

### Docker 設定
```yaml
services:
  api:
    project: ./src/api
    host: containerapp
    docker:
      context: .
      path: Dockerfile
      buildArgs:
        - NODE_ENV=production
        - API_VERSION=v1.0.0
```
路徑是相對於服務專案的。Dockerfile 必須宣告其使用的任何 `ARG` 值。對於多階段建置，請將可部署階段放在最後，或使用自訂封裝工作流程； `docker.target` 並非所審核結構中支援的屬性。

## 🔧 進階設定

### 自訂資源命名
```yaml
# azure.yaml fragment: override resource-group discovery where appropriate
resourceGroup: rg-${AZURE_ENV_NAME}
```

在 Bicep/Terraform 中定義實際資源名稱，並確保資源群組的建立方式與此設定一致。並不存在通用的 `naming.storageAccount` 或 `naming.keyVault` 設定鍵。

### 網絡設定
```json
{
  "vnetAddressPrefix": { "value": "10.0.0.0/16" },
  "subnetAddressPrefix": { "value": "10.0.1.0/24" },
  "enablePrivateEndpoints": { "value": true }
}
```

將這些 <strong>示範用的參數項目</strong> 合併至 `infra/main.parameters.json` 中的 `parameters`之下，並在 Bicep 中宣告及使用相應參數。它們本身不會產生任何作用。

### 監察設定
在 Bicep/Terraform 中佈建 Application Insights 及 Log Analytics，並在 SDK 中設定應用程式遙測。 `monitoring` 中並沒有可建立這些資源的通用頂層 `azure.yaml` 區塊。請參閱 [監察基礎設施](../chapter-04-infrastructure/provisioning.md#-monitoring-and-observability).

## 🎯 環境專屬設定

### 開發環境
```bash
# .azure/development/.env
DEBUG=true
LOG_LEVEL=debug
ENABLE_HOT_RELOAD=true
MOCK_EXTERNAL_APIS=true
```

### 預備環境
```bash
# .azure/staging/.env
DEBUG=false
LOG_LEVEL=info
ENABLE_MONITORING=true
USE_PRODUCTION_APIS=true
```

### 生產環境
```bash
# .azure/production/.env
DEBUG=false
LOG_LEVEL=error
ENABLE_MONITORING=true
ENABLE_SECURITY_HEADERS=true
```

## 🔍 設定驗證

### 驗證設定
```bash
# Inspect supported global settings and current project
azd config options
azd show

# Test environment variables
azd env get-values

# Validate infrastructure
azd provision --preview
```

### 設定指令碼
在以下位置建立驗證指令碼： `scripts/`:

```bash
#!/bin/bash
# scripts/validate-config.sh

echo "Validating configuration..."

# Check required environment variables
if [ -z "$AZURE_SUBSCRIPTION_ID" ]; then
  echo "Error: AZURE_SUBSCRIPTION_ID not set"
  exit 1
fi

# Ask azd to load the project (not full schema or infrastructure validation)
if ! azd show --output json; then
  echo "Error: Could not load the azd project"
  exit 1
fi

echo "Configuration validation passed!"
```

## 🎓 最佳做法

### 1. 使用環境變數
```yaml
# Good: Use environment variables
database:
  connectionString: ${DATABASE_CONNECTION_STRING}

```

避免將敏感值寫死 (這是獨立的示範設定，並非同一檔案中的第二個 `database` 鍵):

```yaml
# Avoid: Hardcode sensitive values
database:
  connectionString: "Server=myserver;Database=mydb;User=myuser;Password=mypassword"
```

### 2. 整理設定檔案
```
.azure/
├── config.json              # Global project config
├── development/
│   ├── config.json         # Dev environment config
│   └── .env                # Dev environment variables
├── staging/
│   ├── config.json         # Staging environment config
│   └── .env                # Staging environment variables
└── production/
    ├── config.json         # Production environment config
    └── .env                # Production environment variables
```

### 3. 版本控制注意事項
```bash
# .gitignore
.azure/*/config.json         # Environment configs (contain resource IDs)
.azure/*/.env               # Environment variables (may contain secrets)
.env                        # Local environment file
```

### 4. 設定文件
在以下位置記錄你的設定： `CONFIG.md`:
```markdown
# Configuration Guide

## Required Environment Variables
- `DATABASE_CONNECTION_STRING`: Connection string for the database
- `API_KEY`: API key for external service
- `STORAGE_ACCOUNT_KEY`: Azure Storage account key

## Environment-Specific Settings
- Development: Uses local database, debug logging enabled
- Staging: Uses staging database, info logging
- Production: Uses production database, error logging only
```

## 🎯 動手實作練習

### 練習 1：多環境設定 (15 分鐘)

<strong>目標</strong>: 建立及設定三個具有不同值的本機環境。從已初始化的專案開始；如果這些名稱已存在，請使用未使用的名稱。在範本使用這些應用程式專屬值之前，它們不會改變遙測/執行時設定。

```bash
# Create development environment
azd env new dev
azd env set LOG_LEVEL debug
azd env set ENABLE_TELEMETRY false
azd env set APP_INSIGHTS_SAMPLING 100

# Create staging environment
azd env new staging
azd env set LOG_LEVEL info
azd env set ENABLE_TELEMETRY true
azd env set APP_INSIGHTS_SAMPLING 50

# Create production environment
azd env new production
azd env set LOG_LEVEL error
azd env set ENABLE_TELEMETRY true
azd env set APP_INSIGHTS_SAMPLING 10

# Verify each environment
azd env select dev && azd env get-values
azd env select staging && azd env get-values
azd env select production && azd env get-values
```

**成功準則:**
- [ ] 成功建立三個環境
- [ ] 每個環境均有獨特的設定
- [ ] 能夠在環境之間切換而不出錯
- [ ] `azd env list` 顯示全部三個環境

### 練習 2：Key Vault 機密參照 (10 至 20 分鐘)

<strong>目標</strong>: 儲存 Key Vault 參照，而非純文字。 **起點:** 已初始化的環境、Azure 登入狀態，以及可存取的 Key Vault，並具備建立/讀取虛設機密的權限。Vault 操作可能產生費用。

```bash
# Follow the interactive prompts; use a dummy training value, not a production key
azd env set-secret TRAINING_API_KEY

# Set non-secret config
azd env set DB_HOST "mydb.postgres.database.azure.com"
azd env set DB_NAME "production_db"

# Inspect .azure/<environment>/.env locally: TRAINING_API_KEY should
# contain an azd Key Vault reference, not the dummy secret text.
# Do not print resolved values in CI or shared terminal logs.
```

**成功準則:**
- [ ] 互動式指令會顯示所選的 Vault 及機密參照
- [ ] 本機的 `.env` 包含參照，而非虛設機密
- [ ] 能夠解釋仍須設定執行時識別/RBAC 及使用方式

**常見問題:** 403 錯誤表示需要正確的 Vault 資料平面角色及權限傳播時間； `azd env set ... --secret` 不是有效指令。不可假設一般的 `get-values`/`get-value` 輸出已遮蓋敏感資料。使用以下指令移除練習用參照： `azd env unset TRAINING_API_KEY`；這不會刪除 Vault 機密，如果你建立了該機密，必須另行清理。

## 後續步驟

- [你的第一個專案](../chapter-01-foundation/first-project.md) - 在實作中應用設定
- [部署指南](../chapter-04-infrastructure/deployment-guide.md) - 使用設定進行部署
- [佈建資源](../chapter-04-infrastructure/provisioning.md) - 適用於生產環境的設定

## 參考資料

- [azd 設定參考](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/reference)
- [azure.yaml 結構](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-schema)
- [環境變數](https://learn.microsoft.com/azure/developer/azure-developer-cli/manage-environment-variables)

---

**章節導覽:**
- **📚 課程首頁**: [AZD 初學者](../../README.md)
- **📖 目前章節**: 第 3 章 - 設定與驗證
- **⬅️ 上一章**: [你的第一個專案](../chapter-01-foundation/first-project.md)
- **➡️ 下一章**: [第 4 章：基礎架構即程式碼](../chapter-04-infrastructure/deployment-guide.md)
- <strong>下一課</strong>: [驗證與安全性](authsecurity.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->