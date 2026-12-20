# 你的第一個專案－實作教學

**章節導覽:**
- **📚 課程首頁**: [AZD For Beginners](../../README.md)
- **📖 目前章節**: 第 1 章－基礎與快速入門
- **⬅️ 上一章**: [安裝與設定](installation.md)
- **➡️ 下一章**: [使用你自己的應用程式](bring-your-own-app.md)
- **🚀 下一章**: [第 2 章：AI 優先開發](../chapter-02-ai-development/microsoft-foundry-integration.md)

## 簡介

歡迎來到你的第一個 Azure Developer CLI 專案! 你將部署一個待辦事項應用程式，包含 React 前端、Node.js API 及 Azure Cosmos DB。此範本保留了歷史名稱 `todo-nodejs-mongo`；其目前的基礎架構使用 Cosmos DB for NoSQL，因此請檢視下載的 README 和 `infra/` 而不要根據名稱推斷資料庫 API。

> 於 `azd 1.37.2` 及 2026 年 11 月的公開範本進行檢視。以下範例使用 Bash；擷取 JSON 亦需要 `jq`。Azure 部署會產生費用，本次檢視期間並未執行部署。

> **已封存範本通知 (2026-12-10):** 外部 `todo-*` 儲存庫
> 此歷史教學所使用的現已封存。其依賴項/執行階段
> 相容性未經本課程目前的範例測試驗證。如要進行一個
> 有維護的首次部署，請參閱
> [本機 Flask API 教學](../../examples/container-app/simple-flask-api/README.md).
> 請勿將以下較舊的範本指令視為目前建議的做法。

## 學習目標

完成本教學後，你將能夠：
- 掌握使用範本初始化 azd 專案的工作流程
- 了解 Azure Developer CLI 專案結構及設定檔
- 執行完整的應用程式部署至 Azure，並佈建基礎架構
- 實作應用程式更新及重新部署策略
- 管理多個用於開發和預備的環境
- 應用資源清理和成本管理做法

## 學習成果

完成後，你將能夠：
- 獨立從範本初始化及設定 azd 專案
- 有效瀏覽及修改 azd 專案結構
- 使用單一指令將全端應用程式部署至 Azure
- 疑難排解常見的部署問題和驗證問題
- 管理用於不同部署階段的多個 Azure 環境
- 為應用程式更新實作持續部署工作流程

## 開始使用

### 先決條件檢查清單
- ✅ 已安裝 Azure Developer CLI ([安裝指南](installation.md))
- ✅ 已使用以下項目完成 AZD 驗證： `azd auth login`
- ✅ 系統已安裝 Git
- ✅ Node.js 22 LTS (或下載的範本所要求的受支援版本)
- ✅ Visual Studio Code (建議使用)

繼續之前，請在儲存庫根目錄執行設定驗證工具：

**Windows:** `./validate-setup.ps1`

**macOS / Linux:** `bash ./validate-setup.sh`

### 驗證你的設定
```bash
# Check azd installation
azd version

# Check AZD authentication
azd auth login --check-status
```

### 驗證選用的 Azure CLI 驗證

```bash
az account show
```

### 檢查 Node.js 版本
```bash
node --version
```

## 步驟 1：選擇並初始化範本

我們先從一個熱門的待辦事項應用程式範本開始，其中包含 React 前端和 Node.js API 後端。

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

### 剛才發生了甚麼？
- 已將範本程式碼下載至你的本機目錄
- 已建立一個 `azure.yaml` 檔案，其中包含服務定義
- 已在 `infra/` 目錄中設定基礎架構程式碼
- 已建立環境設定

## 步驟 2：探索專案結構

讓我們檢視 azd 為我們建立的內容：

```bash
# View the project structure
tree /f   # Windows
# or
find . -type f | head -20   # macOS/Linux
```

你應該會看到：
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

### 需要了解的重要檔案

**azure.yaml** －azd 專案的核心：
```bash
# View the project configuration
cat azure.yaml
```

**infra/main.bicep** －基礎架構定義：
```bash
# View the infrastructure code
head -30 infra/main.bicep
```

## 步驟 3：自訂專案 (選用)

部署之前，你可以自訂應用程式：

### 修改前端
```bash
# Open the React app component
code src/web/src/layout/header.tsx
```

進行簡單的變更：
```tsx
// Replace the existing <Text variant="xLarge">ToDo</Text> element
<Text variant="xLarge">My Awesome Todo App</Text>
```

### 設定環境變數
```bash
# Set custom environment variables
azd env set WEBSITE_TITLE "My First AZD App"
azd env set API_VERSION "v1.18"
# View all environment variables
azd env get-values
```

這兩個自訂值只示範本機儲存。原始範本不會使用 `WEBSITE_TITLE` 或 `API_VERSION`，因此它們不會改變應用程式。上方明確進行的原始碼編輯則會更改顯示的標題。

## 步驟 4：部署至 Azure

現在來到令人期待的部分－將所有內容部署至 Azure!

```bash
# Deploy infrastructure and application
azd up

# This command will:
# 1. Provision Azure resources (App Service, Cosmos DB, etc.)
# 2. Build your application
# 3. Deploy to the provisioned resources
# 4. Display the application URL
```

### 部署期間會發生甚麼事？

此工作流程會佈建基礎架構並封裝/部署程式碼。你可以透過 `workflows.up` 中的 `azure.yaml`自訂確切順序；此範本指定先佈建再部署。請勿假設所有範本都採用同一個階段順序。

### 預期輸出
```
Packaging services (azd package)

SUCCESS: Your up workflow to provision and deploy to Azure completed in 4 minutes 32 seconds.

You can view the resources created under the resource group rg-my-first-azd-app-dev in the Azure portal:
https://portal.azure.com/#@/resource/subscriptions/{subscription-id}/resourceGroups/rg-my-first-azd-app-dev

Navigate to the Todo app at:
https://app-web-abc123def.azurewebsites.net
```

## 步驟 5：測試應用程式

### 存取應用程式
按一下部署輸出中提供的 URL，或隨時取得：
```bash
# Get application endpoints
azd show

# Open the application in your browser
azd show --output json | jq -er '.services.web.ingressUrl'
```

### 測試待辦事項應用程式
1. <strong>新增待辦事項</strong> －按一下「Add Todo」並輸入工作
2. <strong>標記為已完成</strong> －勾選已完成的項目
3. <strong>刪除項目</strong> －移除不再需要的待辦事項

### 監察應用程式
```bash
# Open Azure portal for your resources
azd monitor

# View application logs
azd monitor --logs

# View live metrics
azd monitor --live
```

### ✅ 驗證部署

繼續之前，請完成這份快速檢查清單，確認所有項目確實運作正常——不要以為「部署成功」就代表「應用程式正常運作」：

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

**符合以下條件即表示已驗證部署:**
- ✅ `azd show` 列出可連線的端點 URL
- ✅ URL 可在瀏覽器中開啟，且沒有錯誤
- ✅ 核心功能正常運作 (新增/完成/刪除待辦事項)
- ✅ `azd monitor --logs` 顯示有請求傳入，且沒有非預期錯誤

如果任何檢查未能通過，請前往 [第 7 章：疑難排解](../chapter-07-troubleshooting/README.md).

## 步驟 6：進行變更並重新部署

讓我們進行一些變更，看看更新有多簡單：

### 修改 API
```bash
# Edit the API code
code src/api/src/routes/lists.ts
```

新增自訂回應標頭：
```javascript
// Find a route handler and add:
res.header('X-Powered-By', 'Azure Developer CLI');
```

### 只部署程式碼變更
```bash
# Deploy only the application code (skip infrastructure)
azd deploy

# This is much faster than 'azd up' since infrastructure already exists
```

## 步驟 7：管理多個環境

建立預備環境，在正式環境前測試變更：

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

### 環境比較
```bash
# View dev environment
azd env select dev
azd show

# View staging environment  
azd env select staging
azd show
```

## 步驟 8：清理資源

完成試驗後，請清理資源以避免持續產生費用：

```bash
# Review and delete BOTH environments created in this tutorial
azd down --environment dev
azd down --environment staging

# Automation alternative for a selected disposable environment:
# azd down --environment dev --force --purge
# --purge affects supported soft-deleted Azure resources, not local .azure files.
```

## 傳統應用程式與 AI 應用程式：工作流程相同

你剛才部署了一個傳統網絡應用程式。但如果你想部署 AI 應用程式，例如由 Microsoft Foundry Models 支援的聊天應用程式，又會怎樣？

好消息是： **工作流程完全相同.**

| 步驟 | 傳統待辦事項應用程式 | AI 聊天應用程式 |
|------|-----------------|-------------|
| 初始化 (空目錄) | `azd init --template todo-nodejs-mongo .` | `azd init --template azure-search-openai-demo .` |
| 驗證 | `azd auth login` | `azd auth login` |
| 部署 | `azd up` | `azd up` |
| 監察 | `azd monitor` | `azd monitor` |
| 清理 | `azd down --force --purge` | `azd down --force --purge` |

生命週期指令相同，但先決條件各有不同。AI 範本可能需要模型存取權、區域配額、資料擷取及額外設定。部署前請閱讀其 README； `azd up` 無法提供缺少的權限或配額。

這是 azd 的核心原則： **一套工作流程，適用任何工作負載.** 你在本教學中練習的技能——初始化、部署、監察、重新部署和清理——同樣適用於 AI 應用程式及代理程式。

---

## 你已學會的內容

恭喜! 你已成功完成：
- ✅ 從範本初始化 azd 專案
- ✅ 探索專案結構及重要檔案
- ✅ 將全端應用程式部署至 Azure
- ✅ 修改程式碼並重新部署
- ✅ 管理多個環境
- ✅ 清理資源

## 🎯 技能驗證練習

### 練習 1：部署不同範本 (15 分鐘)
<strong>目標</strong>: 展示對 azd init 及部署工作流程的掌握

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

**成功準則:**
- [ ] 應用程式部署時沒有錯誤
- [ ] 可在瀏覽器中存取應用程式 URL
- [ ] 應用程式正常運作 (新增/移除待辦事項)
- [ ] 成功清理所有資源

### 練習 2：自訂設定 (20 分鐘)
<strong>目標</strong>: 練習儲存本機環境值，並避免將其誤當作執行階段設定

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

**成功準則:**
- [ ] 成功建立自訂環境
- [ ] 已設定環境變數，並可擷取
- [ ] `azd env get-value APP_TITLE` 會輸出 `My Custom Todo App`
- [ ] 能夠解釋為何這些值不會改變原始應用程式，除非程式碼/或基礎架構會使用這些值

### 練習 3：多環境工作流程 (25 分鐘)
<strong>目標</strong>: 掌握環境管理及部署策略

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

**成功準則:**
- [ ] 已建立兩個設定不同的環境
- [ ] 兩個環境均已成功部署
- [ ] 可使用以下項目切換環境： `azd env select`
- [ ] 不同環境的環境變數各不相同
- [ ] 成功清理兩個環境

## 📊 你的進度

<strong>投入時間</strong>: ~60–90 分鐘  
<strong>已掌握的技能</strong>:
- ✅ 以範本初始化專案
- ✅ 佈建 Azure 資源
- ✅ 應用程式部署工作流程
- ✅ 環境管理
- ✅ 設定管理
- ✅ 資源清理及成本管理

<strong>下一階段</strong>: 你已準備好前往 [設定指南](../chapter-03-configuration/configuration.md) 學習進階設定模式!

## 常見問題疑難排解

### 驗證錯誤
```bash
# Re-authenticate with azd (az login does not refresh azd's default credentials)
azd auth login

# Verify the selected environment's subscription
azd env get-value AZURE_SUBSCRIPTION_ID
```

### 部署失敗
```bash
# Enable debug logging
azd up --debug

# View application logs in Azure
azd monitor --logs

# For Container Apps, use Azure CLI:
# az containerapp logs show --name <app-name> --resource-group <rg-name> --follow
```

### 資源名稱衝突
```bash
# Use a unique environment name
azd env new dev-$(whoami)-$(date +%s)
```

### 連接埠/網絡問題
```bash
# Check if ports are available
netstat -an | grep :3000
netstat -an | grep :3100
```

## 下一步

完成第一個專案後，請探索以下進階主題：

### 1. 自訂基礎架構
- [基礎架構即程式碼](../chapter-04-infrastructure/provisioning.md)
- [新增資料庫基礎架構](../chapter-04-infrastructure/provisioning.md#%EF%B8%8F-database-provisioning)

### 2. 設定 CI/CD
- [部署指南](../chapter-04-infrastructure/deployment-guide.md) －完整的 CI/CD 工作流程
- [Azure Developer CLI 文件](https://learn.microsoft.com/azure/developer/azure-developer-cli/configure-devops-pipeline) －管線設定

### 3. 正式環境最佳做法
- [部署指南](../chapter-04-infrastructure/deployment-guide.md) －安全性、效能及監察

### 4. 探索更多範本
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

## 其他資源

### 學習材料
- [Azure Developer CLI 文件](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure 架構中心](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure Well-Architected Framework](https://learn.microsoft.com/en-us/azure/well-architected/)

### 社群與支援
- [Azure Developer CLI GitHub](https://github.com/Azure/azure-dev)
- [Azure 開發人員社群](https://techcommunity.microsoft.com/t5/azure-developer-community/ct-p/AzureDevCommunity)
- [Stack Overflow－azure-developer-cli](https://stackoverflow.com/questions/tagged/azure-developer-cli)

### 範本與範例
- [官方範本庫](https://azure.github.io/awesome-azd/)
- [社群範本投稿](https://github.com/Azure/awesome-azd)
- [待辦事項範本來源](https://github.com/Azure-Samples/todo-nodejs-mongo)

---

**恭喜你完成第一個 azd 專案!** 你現在已準備好充滿信心地在 Azure 上建置及部署出色的應用程式。

---

**章節導覽:**
- **📚 課程首頁**: [AZD For Beginners](../../README.md)
- **📖 目前章節**: 第 1 章－基礎與快速入門
- **⬅️ 上一章**: [安裝與設定](installation.md)
- **➡️ 下一章**: [使用你自己的應用程式](bring-your-own-app.md)
- **🚀 下一章**: [第 2 章：AI 優先開發](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->