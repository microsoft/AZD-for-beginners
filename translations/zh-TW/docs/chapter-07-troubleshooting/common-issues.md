# 常見問題與解決方案

**章節導覽：**
- **📚 課程首頁**： [AZD For Beginners](../../README.md)
- **📖 目前章節**：第 7 章 - 疑難排解與偵錯
- **⬅️ 上一章**： [第 6 章：飛行前檢查](../chapter-06-pre-deployment/preflight-checks.md)
- **➡️ 下一項**： [偵錯指南](debugging.md)
- **🚀 下一章**： [第 8 章：正式環境與企業模式](../chapter-08-production/production-ai-practices.md)

## 簡介

本疑難排解指南涵蓋使用 Azure Developer CLI 時最常遇到的問題。學習診斷、排解並解決驗證、部署、基礎結構佈建和應用程式組態方面的常見問題。每個問題都包含詳細的症狀、根本原因和逐步解決程序。

## 學習目標

完成本指南後，您將能夠：
- 熟悉 Azure Developer CLI 問題的診斷技巧
- 了解常見的驗證與權限問題及其解決方案
- 解決部署失敗、基礎結構佈建錯誤和組態問題
- 實作主動式監視和偵錯策略
- 將系統化的疑難排解方法應用於複雜問題
- 設定適當的記錄和監視，以防止未來發生問題

## 學習成果

完成本指南後，您將能夠：
- 使用內建診斷工具診斷 Azure Developer CLI 問題
- 獨立解決驗證、訂用帳戶和權限相關問題
- 有效排解部署失敗和基礎結構佈建錯誤
- 偵錯應用程式組態問題和特定環境問題
- 實作監視和警示，以主動識別潛在問題
- 在記錄、偵錯和問題解決工作流程中採用最佳做法

## 快速診斷

> 將範例名稱/識別碼替換為您環境中的值。下方會分別標示 Bash、Bicep、JavaScript 和參數檔案片段；它們並非可執行的單一指令碼。檢閱具破壞性的作業，並在分享診斷資訊前遮蔽機密。`azd monitor --logs` 會開啟瀏覽器；它不會串流終端機記錄。

在深入了解特定問題前，請執行下列命令以收集診斷資訊：

```bash
# Check azd version and health
azd version
azd config show

# Verify Azure authentication
az account show
az account list

# Check current environment
azd env list
azd env get-values

# Enable debug logging for the command being investigated
azd <command> --debug
```

## 驗證問題

### 問題：「Failed to get access token」
**症狀：**
- `azd up` 因驗證錯誤而失敗
- 命令傳回「unauthorized」或「access denied」

**解決方案：**
```bash
# 1. Authenticate azd separately (Azure CLI login alone may not authenticate azd)
azd auth login
azd auth login --check-status --output json

# 2. Authenticate Azure CLI when using az commands
az login
az account show

# 2. Clear cached credentials
az account clear
az login

# 3. Use device code flow (for headless systems)
az login --use-device-code

# 4. Set explicit subscription
az account set --subscription "your-subscription-id"
azd env set AZURE_SUBSCRIPTION_ID "your-subscription-id"
```

### 問題：部署期間發生「Insufficient privileges」
**症狀：**
- 部署因權限錯誤而失敗
- 無法建立特定 Azure 資源

**解決方案：**
```bash
# 1. Check your Azure role assignments
az role assignment list --assignee $(az account show --query user.name -o tsv)

# 2. Ensure you have required roles
# - Contributor (for resource creation)
# - User Access Administrator (for role assignments)

# 3. Contact your Azure administrator for proper permissions
```

### 問題：多租用戶驗證問題
**解決方案：**
```bash
# 1. Login with specific tenant
az login --tenant "your-tenant-id"

# 2. Authenticate azd with that tenant too
azd auth login --tenant-id "your-tenant-id"

# 3. Clear tenant cache if switching tenants
az account clear
```

## 🏗️ 基礎結構佈建錯誤

### 問題：資源名稱衝突
**症狀：**
- 發生「The resource name already exists」錯誤
- 在建立資源期間部署失敗

**解決方案：**
```bicep
// 1. Fragment inside your Bicep template
var resourceToken = toLower(uniqueString(subscription().id, environmentName, location))
// Inside a resource declaration:
name: '${applicationName}-${resourceToken}'
```

```bash
# 2. Change environment name
azd env new my-app-dev-$(whoami)-$(date +%s)

# 3. Delete ONLY a disposable environment after inspecting it and backing up data
azd down
```

### 問題：位置/區域無法使用
**症狀：**
- 「The location 'xyz' is not available for resource type」
- 所選區域不提供某些 SKU

**解決方案：**
```bash
# 1. Check available locations for resource types
az provider show --namespace Microsoft.Web --query "resourceTypes[?resourceType=='sites'].locations" -o table

# 2. For a NEW environment choose a region supported by all required services
azd env set AZURE_LOCATION eastus2

# 3. Check service availability by region
# Visit: https://azure.microsoft.com/global-infrastructure/services/
```

變更位置變數不會遷移現有資源。現有資源群組或資源可能會拒絕位置變更；請使用個別環境進行區域重新部署。

### 問題：超出配額錯誤
**症狀：**
- 「Quota exceeded for resource type」
- 「Maximum number of resources reached」

**解決方案：**
```bash
# 1. Check current quota usage
az vm list-usage --location eastus2 -o table

# 2. Request quota increase through Azure portal
# Go to: Subscriptions > Usage + quotas

```

若要進行開發，請在 `infra/main.parameters.json` 中選擇受支援且較小的 SKU：

```json
{
  "appServiceSku": {
    "value": "B1"
  }
}
```

```bash
# 4. Clean up unused resources
az resource list --query "[?contains(name, 'unused')]" -o table
```

### 問題：Bicep 範本錯誤
**症狀：**
- 範本驗證失敗
- Bicep 檔案中有語法錯誤

**解決方案：**
```bash
# 1. Validate Bicep syntax
az bicep build --file infra/main.bicep

# 2. Use Bicep linter
az bicep lint --file infra/main.bicep

# 3. Check parameter file syntax
cat infra/main.parameters.json | jq '.'

# 4. Preview deployment changes
azd provision --preview
```

## 🚀 部署失敗

### 問題：組建失敗
**症狀：**
- 部署期間應用程式組建失敗
- 套件安裝錯誤

**解決方案：**
```bash
# 1. Check build output with debug flag
azd deploy web --debug

# 2. View deployed service status
azd show

# 3. Test build locally
cd src/web
npm install
npm run build

# 3. Check Node.js/Python version compatibility
node --version  # Should match azure.yaml settings
python --version

# 4. Clear build cache
# Preserve the committed dependency lock for reproducibility
npm ci

# 5. Check Dockerfile if using containers
docker build -t test-image .
docker run --rm test-image
```

### 問題：容器部署失敗
**症狀：**
- 容器應用程式無法啟動
- 映像檔提取錯誤

**解決方案：**
```bash
# 1. Test Docker build locally
docker build -t my-app:latest .
docker run --rm -p 3000:3000 my-app:latest

# 2. Check container logs using Azure CLI
az containerapp logs show --name my-app --resource-group my-rg --follow

# 3. Monitor application through azd
azd monitor --logs

# 3. Verify container registry access
az acr login --name myregistry

# 4. Check container app configuration
az containerapp show --name my-app --resource-group my-rg
```

### 問題：資料庫連線失敗
**症狀：**
- 應用程式無法連線至資料庫
- 連線逾時錯誤

**解決方案：**
```bash
# 1. Check database firewall rules
az postgres flexible-server firewall-rule list --name mydb --resource-group myrg

# 2. Test connectivity from application
# Add to your app temporarily:
curl -v telnet://mydb.postgres.database.azure.com:5432

# 3. Verify connection string format
azd env get-values | grep DATABASE

# 4. Check database server status
az postgres flexible-server show --name mydb --resource-group myrg --query state
```

## 🔧 組態問題

### 問題：環境變數無法運作
**症狀：**
- 應用程式無法讀取組態值
- 環境變數顯示為空白

**解決方案：**
```bash
# 1. Verify environment variables are set
azd env get-values
azd env get-value DATABASE_URL

# 2. Check how your Bicep/template maps values into the deployed app.
# azd env set updates local environment values; it does not directly update runtime settings.

# 3. Restart the application
azd deploy web

# 4. Check app service configuration
az webapp config appsettings list --name myapp --resource-group myrg
```

### 問題：SSL/TLS 憑證問題
**症狀：**
- HTTPS 無法運作
- 憑證驗證錯誤

**解決方案：**
```bash
# 1. Check SSL certificate status
az webapp config ssl list --resource-group myrg

# 2. Enable HTTPS only
az webapp update --name myapp --resource-group myrg --https-only true

# 3. Add custom domain (if needed)
az webapp config hostname add --webapp-name myapp --resource-group myrg --hostname mydomain.com
```

### 問題：CORS 組態問題
**症狀：**
- 前端無法呼叫 API
- 跨來源要求遭到封鎖

**解決方案：**
```bash
# 1. Configure CORS for App Service
az webapp cors add --name myapi --resource-group myrg --allowed-origins https://myapp.azurewebsites.net

```

2. 更新現有的 Express 應用程式（已匯入 `cors`）：

```javascript
app.use(cors({
  origin: process.env.FRONTEND_URL,
  credentials: true
}));
```

```bash
# 3. Check if running on correct URLs
azd show
```

## 🌍 環境管理問題

### 問題：環境切換問題
**症狀：**
- 使用了錯誤的環境
- 組態未正確切換

**解決方案：**
```bash
# 1. List all environments
azd env list

# 2. Explicitly select environment
azd env select production

# 3. Verify current environment
azd env list

# 4. Create new environment if corrupted
azd env new production-new
azd env select production-new
```

### 問題：環境損毀
**症狀：**
- 環境顯示為無效狀態
- 資源與組態不符

**解決方案：**
```bash
# 1. Refresh environment state
azd env refresh

# 2. Reset environment configuration
azd env new production-reset
# Copy over required environment variables
azd env set DATABASE_URL "your-value"

# 3. azd env refresh reads outputs of a previous deployment; it does not
# import arbitrary existing resources or reconcile template drift.
# To adopt resources, use the template's documented existing-resource parameters.
```

## 🔍 效能問題

### 問題：部署時間過長
**症狀：**
- 部署耗時過久
- 部署期間逾時

**解決方案：**
```bash
# 1. Deploy specific services for faster iteration
azd deploy web
azd deploy api

# 2. Use code-only deployment when infrastructure unchanged
azd deploy  # Faster than azd up

# 3. Optimize the project's actual build script and image layers.

# 4. Check resource locations (use same region)
# Do not change AZURE_LOCATION to fix the latency of an existing deployment.
```

### 問題：應用程式效能問題
**症狀：**
- 回應時間過長
- 資源使用率偏高

**解決方案：**
```bash
# 1. Scale up resources
# Update the SKU parameter in infra/main.parameters.json, then review and
# provision infrastructure changes. azd deploy alone does not apply SKU changes.
azd provision --preview

# 2. Enable Application Insights monitoring
azd monitor --overview

# 3. Check application logs in Azure
az webapp log tail --name myapp --resource-group myrg
# or for Container Apps:
az containerapp logs show --name myapp --resource-group myrg --follow

# 4. Implement caching
# Add Redis cache to your infrastructure
```

## 🛠️ 疑難排解工具和命令

### 偵錯命令
```bash
# Comprehensive debugging
# Only rerun a mutating command when retrying is appropriate.
azd show --debug

# Check azd version
azd version

# View current configuration
azd config show

# Test connectivity
curl -v https://myapp.azurewebsites.net/health
```

### 記錄分析
```bash
# Application logs via Azure CLI
az webapp log tail --name myapp --resource-group myrg

# Monitor application with azd
azd monitor --logs
azd monitor --live

# Azure resource logs
az monitor activity-log list --resource-group myrg --offset 1h --max-events 50

# Container logs (for Container Apps)
az containerapp logs show --name myapp --resource-group myrg --follow
```

### 資源調查
```bash
# List all resources
az resource list --resource-group myrg -o table

# Check resource status
az webapp show --name myapp --resource-group myrg --query state

# Network diagnostics
az network watcher test-connectivity --source-resource myvm --dest-address myapp.azurewebsites.net --dest-port 443
```

## 🆘 取得更多協助

### 何時升級處理
- 嘗試所有解決方案後，驗證問題仍然存在
- Azure 服務的基礎結構問題
- 帳單或訂用帳戶相關問題
- 安全性疑慮或事件

### 支援管道
```bash
# 1. Check Azure Service Health
az rest --method get --uri "https://management.azure.com/subscriptions/{subscription-id}/providers/Microsoft.ResourceHealth/availabilityStatuses?api-version=2020-05-01"

# 2. Create Azure support ticket
# Go to: https://portal.azure.com -> Help + support

# 3. Community resources
# - Stack Overflow: azure-developer-cli tag
# - GitHub Issues: https://github.com/Azure/azure-dev/issues
# - Microsoft Q&A: https://learn.microsoft.com/en-us/answers/
```

### 要收集的資訊
聯絡支援人員前，請收集：
- `azd version` 輸出
- `azd config show` 輸出
- `azd show` 輸出（目前部署狀態）
- 錯誤訊息（完整文字）
- 重現問題的步驟
- 已遮蔽的環境詳細資料（絕不可分享原始的 `azd env get-values`，其中可能包含機密）
- 問題開始發生的時間軸

### 記錄收集指令碼
```bash
#!/bin/bash
# collect-debug-info.sh

echo "Collecting azd debug information..."
mkdir -p debug-logs

echo "System Information:" > debug-logs/system-info.txt
azd version >> debug-logs/system-info.txt
az --version >> debug-logs/system-info.txt

echo "Configuration:" > debug-logs/config.txt
azd config show >> debug-logs/config.txt
azd env list >> debug-logs/config.txt
# Do not collect environment values automatically: they can contain credentials.

echo "Current deployment status:" > debug-logs/status.txt
azd show >> debug-logs/status.txt

echo "Debug information collected in debug-logs/"
```

## 📊 問題預防

### 部署前檢查清單
```bash
# 1. Validate authentication
az account show

# 2. Check quotas and limits
az vm list-usage --location eastus2

# 3. Validate templates
az bicep build --file infra/main.bicep

# 4. Test locally first
npm run build
npm run test

# 5. Use dry-run deployments
azd provision --preview
```

### 監視設定
```bicep
// Illustrative fragment, not a complete resource definition:
resource appInsights 'Microsoft.Insights/components@2020-02-02' = {
  // ... configuration
}
```

```bash
# Example App Service PLAN CPU alert (not a site metric)
az monitor metrics alert create \
  --name "High CPU Usage" \
  --resource-group myrg \
  --scopes /subscriptions/{id}/resourceGroups/myrg/providers/Microsoft.Web/serverfarms/myplan \
  --condition "avg CpuPercentage > 80"
```

### 定期維護
```bash
# Weekly health checks (project-specific script you must implement)
./scripts/health-check.sh

# Monthly cost review
# Review current Cost Management data in the portal; Consumption API support
# depends on your billing agreement.

# Quarterly security review
az security assessment list
```

## 相關資源

- [偵錯指南](debugging.md) - 進階偵錯技巧
- [佈建資源](../chapter-04-infrastructure/provisioning.md) - 基礎結構疑難排解
- [容量規劃](../chapter-06-pre-deployment/capacity-planning.md) - 資源規劃指引
- [SKU 選擇](../chapter-06-pre-deployment/sku-selection.md) - 服務層級建議

---

<strong>提示</strong>：將本指南加入書籤，並在遇到問題時隨時參考。大多數問題都曾經發生過，而且已有既定的解決方案！

---

<strong>導覽</strong>
- <strong>上一課</strong>： [佈建資源](../chapter-04-infrastructure/provisioning.md)
- <strong>下一課</strong>： [偵錯指南](debugging.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->