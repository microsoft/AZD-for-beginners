# 設定指南

**章節導覽:**
- **📚 課程首頁**: [AZD 初學者指南](../../README.md)
- **📖 目前章節**: 第 3 章－設定與驗證
- **⬅上一節**: [你的第一個專案](../chapter-01-foundation/first-project.md)
- **➡下一節**: [部署指南](../chapter-04-infrastructure/deployment-guide.md)
- **🚀 下一章**: [第 4 章：基礎結構即程式碼](../chapter-04-infrastructure/deployment-guide.md)

## 簡介

> 已依下列版本檢視： `azd 1.37.2` (2026 年 11 月)。Bash 命令假設專案已使用 azd 初始化。除非明確說明為完整檔案，否則 YAML/Bicep 程式碼片段應合併至對應的專案檔案中，並非可獨立執行的專案。

本完整指南涵蓋 Azure Developer CLI 設定的各個面向，協助你打造最佳的開發與部署工作流程。你將學習設定階層、環境管理、驗證方法，以及能實現高效率且安全的 Azure 部署的進階設定模式。

## 學習目標

完成本課程後，你將能：
- 掌握 azd 設定階層，了解設定的優先順序
- 有效設定全域與專案專屬設定
- 管理多個具有不同設定的環境
- 實作安全的驗證與授權模式
- 了解複雜情境下的進階設定模式

## 學習成果

完成本課程後，你將能夠：
- 設定 azd，打造最佳開發工作流程
- 建立並管理多個部署環境
- 實施安全的設定管理作法
- 疑難排解設定相關問題
- 根據特定組織需求自訂 azd 行為

本完整指南涵蓋 Azure Developer CLI 設定的各個面向，協助你打造最佳的開發與部署工作流程。

## 了解 azd 專案中的 AI 代理程式

如果你剛接觸 AI 代理程式，以下提供一個在 azd 環境中理解它們的簡單方式。

### 什麼是代理程式？

代理程式是一種能夠接收請求、推理並採取行動的軟體，通常會呼叫 AI 模型、查詢資料或叫用其他服務。在 azd 專案中，代理程式只是另一個 <strong>服務</strong> 與你的網頁前端或 API 後端並列。

### 代理程式如何融入 azd 專案結構

azd 專案由三個層次組成： <strong>基礎結構</strong>, <strong>程式碼</strong>, 以及 <strong>設定</strong>. 代理程式與其他服務一樣，會整合到這些層次中：

| 層次 | 在傳統應用程式中的作用 | 在代理程式中的作用 |
|-------|-------------------------------------|---------------------------|
| <strong>基礎結構</strong> (`infra/`) | 佈建網頁應用程式和資料庫 | 佈建 AI 模型端點、搜尋索引或代理程式主機 |
| <strong>程式碼</strong> (`src/`) | 包含前端和 API 原始碼 | 包含代理程式邏輯和提示定義 |
| <strong>設定</strong> (`azure.yaml`) | 列出服務及其託管目標 | 將代理程式列為服務，並指向其程式碼和主機 |

### 角色： `azure.yaml`

你現在不必記住語法。從概念上來說， `azure.yaml` 是你用來告訴 azd 下列資訊的檔案： *"這些是組成我的應用程式的服務，而這裡是它們的程式碼位置."*

當專案包含 AI 代理程式時， `azure.yaml` 只要將該代理程式列為其中一項服務即可。azd 便知道要佈建適當的基礎結構 (例如 Microsoft Foundry Models 端點或用來託管代理程式的 Container App) 並部署代理程式的程式碼，就像部署網頁應用程式或 API 一樣。

這表示你不需要學習本質上全新的知識。如果你了解 azd 如何管理網頁服務，就已經了解它如何管理代理程式。

## 設定階層

azd 有不同的設定位置，而不是一套通用的覆蓋機制：
- <strong>全域使用者偏好設定</strong>: `~/.azd/config.json`，由下列工具管理： `azd config`.
- <strong>專案定義</strong>: `azure.yaml` 指定服務、基礎結構和掛鉤。
- <strong>本機環境選擇</strong>: `.azure/config.json`.
- <strong>各環境的值</strong>: `.azure/<name>/.env`，由下列工具管理： `azd env`；其他設定存放在該環境的以下檔案中： `config.json`.
- <strong>旗標和程序變數</strong>: 只會覆寫特定命令/提供者支援的設定。

任意的 `azd env set` 值不會自動成為基礎結構參數或已部署應用程式的設定。請在參數檔案、受支援的服務設定或掛鉤中明確參照它。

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

### 常見的全域設定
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
下列 `azure.yaml` 檔案是 azd 專案的核心：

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

這是 <strong>專案定義範例</strong>, 而非隨附的入門專案。執行前，請建立所參照的原始碼目錄、掛鉤指令碼、套件指令碼及對應的 `infra/main.bicep`/`main.parameters.json` 。資料庫屬於基礎結構； `postgres` 不是內建的服務主機。基礎結構參數應放在提供者的參數檔案中，而非 `infra.parameters`.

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

#### 特定語言的建置掛鉤

以下服務片段示範掛鉤；請將它們與各服務實際的 `project` 和 `host`. `buildCommand` 和 `startCommand` 不是通用的 azd 服務屬性。請在應用程式、Dockerfile 或主機基礎結構中設定啟動方式。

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
核心環境值存放在 `.azure/<env-name>/.env`，包括 `AZURE_ENV_NAME`, `AZURE_SUBSCRIPTION_ID`和 `AZURE_LOCATION`。使用 `azd env config get/set` 設定其他環境 JSON 設定。以下 JSON 是 <strong>概念性的應用程式狀態</strong>, 而非 azd 設定結構描述；請勿將它複製到 azd 的檔案中：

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

**僅供明文示範.** 一般的 `azd env set` 值會寫入 `.azure/<name>/.env` ，並可能由讀取命令輸出。請勿將範例 API 金鑰用作真實認證。機密資料請使用 `azd env set-secret` 並明確設定執行階段的連接。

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
在專案根目錄建立 **不含機密資料、手動維護的** `.env.example` 以確保設定一致。azd 不會自動載入名為以下名稱的檔案： `env.template`:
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

### 在團隊間共用環境

當多人共同開發專案時，你們需要就下列事項達成共識： **哪些內容隨存放庫共用，哪些內容保留在本機**. azd 將每個環境保存在 `.azure/` 資料夾下，但其中並非所有內容都應提交。

**內容： `.azure/`:**

```
.azure/
├── config.json              # which env is currently selected (local)
└── <env-name>/
    ├── config.json          # additional environment settings
    └── .env                 # subscription, location, outputs; may contain secrets!
```

**應加入 gitignore 的項目.** azd 預設的 `.gitignore` 已排除 `.azure/`。請維持這項設定，因為 `.env` 檔案可能包含機密資料，而資源 ID 是由佈建資源的個別使用者所專屬。每位團隊成員都應在本機建立 <strong>自己的</strong> 環境：

```bash
# Every developer runs this once to get their own isolated environment
azd env new dev-alice
azd up
```

**切換環境.** 管理多個環境的開發人員應在執行命令前選取作用中的環境：

```bash
azd env list                 # see all local environments and which is default
azd env select staging       # make 'staging' the active environment
azd env get-values           # confirm you're pointed at the right one
```

**向團隊提供不含機密資料的預設值.** 提交 `.env.example` 至遭忽略的以下目錄之外： `.azure/` 。新團隊成員將它複製到本機遭忽略的檔案、填入值，並使用下列命令明確匯入： `azd env set --file <local-file>`。切勿將空白預留值匯入並覆寫運作中的環境。

**CI/CD 中的環境.** 管線不會讀取本機的 `.azure/` 資料夾。請改為將環境值設為管線變數/機密資料，azd 便會從程序環境中讀取：

```bash
# In CI, azd reads these from the environment, not from .azure/
export AZURE_ENV_NAME=production
export AZURE_LOCATION=eastus2
export AZURE_SUBSCRIPTION_ID="<sub-id>"
azd provision --no-prompt
azd deploy --no-prompt
```

> **一般原則:** 基礎結構程式碼 (`infra/`, `azure.yaml`) 會在 Git 中共用；環境 <em>狀態和機密資料</em> (`.azure/`) 則由各開發人員和各管線分別管理。 `azd pipeline config` 會自動為你設定管線變數。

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
適用於 Azure 託管的環境：
```bash
# Enable managed identity authentication
azd auth login --managed-identity
# Alternative: choose an identity assigned to the host by client ID
azd auth login --managed-identity --client-id "<managed-identity-client-id>"
```

## 🏗️ 基礎結構設定

### Bicep 參數
在以下檔案中設定基礎結構參數： `infra/main.parameters.json`:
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
對於 Terraform 專案，azd 會替換以下檔案中的預留位置： `infra/main.tfvars.json`。這些名稱必須與宣告的 Terraform 輸入變數相符：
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
路徑是相對於服務專案的路徑。Dockerfile 必須宣告它使用的所有 `ARG` 值。對於多階段建置，請將可部署的階段放在最後，或使用自訂封裝工作流程； `docker.target` 不是所檢視的結構描述中支援的屬性。

## 🔧 進階設定

### 自訂資源命名
```yaml
# azure.yaml fragment: override resource-group discovery where appropriate
resourceGroup: rg-${AZURE_ENV_NAME}
```

在 Bicep/Terraform 中定義實際資源名稱，並確保資源群組的建立方式與此設定一致。不存在通用的 `naming.storageAccount` 或 `naming.keyVault` 設定索引鍵。

### 網路設定
```json
{
  "vnetAddressPrefix": { "value": "10.0.0.0/16" },
  "subnetAddressPrefix": { "value": "10.0.1.0/24" },
  "enablePrivateEndpoints": { "value": true }
}
```

將這些 <strong>示範用參數項目</strong> 合併至 `infra/main.parameters.json` 中，放在 `parameters`之下，並在 Bicep 中宣告及使用對應的參數。這些項目本身不會產生任何作用。

### 監視設定
在 Bicep/Terraform 中佈建 Application Insights 和 Log Analytics，並在 SDK 中設定應用程式遙測。 `monitoring` 中沒有通用的頂層 `azure.yaml` 區塊可建立這些資源。請參閱 [監視基礎結構](../chapter-04-infrastructure/provisioning.md#-monitoring-and-observability).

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

### 正式環境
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
在以下位置建立驗證指令碼 `scripts/`:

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

避免將敏感值硬式編碼 (獨立的示範設定，而非同一檔案中的第二個 `database` 索引鍵):

```yaml
# Avoid: Hardcode sensitive values
database:
  connectionString: "Server=myserver;Database=mydb;User=myuser;Password=mypassword"
```

### 2. 組織設定檔案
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
在以下檔案中記錄你的設定 `CONFIG.md`:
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

## 🎯 實作練習

### 練習 1：多環境設定 (15 分鐘)

<strong>目標</strong>: 建立並設定三個具有不同值的本機環境。請從已初始化的專案開始；如果這些名稱已存在，請使用尚未使用的名稱。在範本使用這些應用程式專屬值之前，它們不會變更遙測/執行階段設定。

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

**成功條件:**
- [ ] 成功建立三個環境
- [ ] 每個環境都有獨特的設定
- [ ] 可以在環境之間切換而不發生錯誤
- [ ] `azd env list` 顯示所有三個環境

### 練習 2：Key Vault 機密參照 (10 至 20 分鐘)

<strong>目標</strong>: 儲存 Key Vault 參照，而不是明文。 **起始條件:** 已初始化的環境、Azure 登入，以及可存取的 Key Vault，並具有建立/讀取測試用機密的權限。保存庫操作可能會產生費用。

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

**成功條件:**
- [ ] 互動式命令會顯示所選保存庫與機密參照
- [ ] 本機的 `.env` 包含參照，而非測試用機密
- [ ] 能說明執行階段識別/RBAC 和使用方式仍須設定

**常見問題:** 遇到 403 時，需要正確的保存庫資料平面角色，並等待權限傳播； `azd env set ... --secret` 不是有效的命令。不可假設一般的 `get-values`/`get-value` 輸出已遮蔽敏感資料。請使用以下命令移除練習用參照： `azd env unset TRAINING_API_KEY`；這不會刪除保存庫中的機密，如果是你建立的，必須另行清除。

## 後續步驟

- [你的第一個專案](../chapter-01-foundation/first-project.md) －實際套用設定
- [部署指南](../chapter-04-infrastructure/deployment-guide.md) －使用設定進行部署
- [佈建資源](../chapter-04-infrastructure/provisioning.md) －適用於正式環境的設定

## 參考資料

- [azd 設定參考](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/reference)
- [azure.yaml 結構描述](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-schema)
- [環境變數](https://learn.microsoft.com/azure/developer/azure-developer-cli/manage-environment-variables)

---

**章節導覽:**
- **📚 課程首頁**: [AZD 初學者指南](../../README.md)
- **📖 目前章節**: 第 3 章 - 設定與驗證
- **⬅️ 上一章**: [您的第一個專案](../chapter-01-foundation/first-project.md)
- **➡️ 下一章**: [第 4 章：基礎架構即程式碼](../chapter-04-infrastructure/deployment-guide.md)
- <strong>下一課</strong>: [驗證與安全性](authsecurity.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->