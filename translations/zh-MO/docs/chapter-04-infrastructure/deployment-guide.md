# 部署指南 - 掌握 AZD 部署

**章節導覽:**
- **📚 課程首頁**: [AZD 入門](../../README.md)
- **📖 目前章節**: 第 4 章 - 基礎架構即程式碼與部署
- **⬅上一章**: [第 3 章：設定](../chapter-03-configuration/configuration.md)
- **➡下一節**: [佈建資源](provisioning.md)
- **🧩 本章其他內容**: [編寫自己的範本](custom-templates.md)
- **🚀 下一章**: [第 5 章：多代理 AI 解決方案](../../examples/retail-scenario.md)

## 簡介

> 已對照 `azd 1.37.2` (2026 年 11 月)進行審閱。命令使用 Bash；JSON 範例需要 `jq`。除了已明確初始化的 todo 練習外，進階範例均為 <strong>整合片段</strong>: 請自行提供原始碼、基礎架構、測試和指令碼。本次審閱未執行任何 Azure 部署。

本指南全面介紹使用 Azure Developer CLI 部署應用程式所需的知識，從基本的單一命令部署，到使用自訂掛鈎、多個環境及 CI/CD 整合的進階正式環境場景。透過實用範例和最佳實踐，掌握完整的部署生命週期。

## 學習目標

完成本指南後，你將會：
- 掌握所有 Azure Developer CLI 部署命令和工作流程
- 了解從佈建到監察的完整部署生命週期
- 實作自訂部署掛鈎，以自動化部署前後的作業
- 使用環境專屬參數設定多個環境
- 建立藍綠部署和金絲雀部署等進階部署策略
- 將 azd 部署與 CI/CD 管線及 DevOps 工作流程整合

## 學習成果

完成後，你將能夠：
- 獨立執行所有 azd 部署工作流程並排除故障
- 使用掛鈎設計和實作自訂部署自動化
- 設定具備適當安全性和監察功能、可用於正式環境的部署
- 管理複雜的多環境部署場景
- 優化部署效能並實作回滾策略
- 將 azd 部署整合到企業 DevOps 實踐中

## 部署概覽

Azure Developer CLI 提供多個部署命令：
- `azd up` - 完整工作流程 (佈建 + 部署)
- `azd provision` - 僅建立/更新 Azure 資源
- `azd deploy` - 僅部署應用程式碼
- `azd package` - 建置及封裝應用程式

## 基本部署工作流程

### 完整部署 (azd up)
新專案最常用的工作流程：
```bash
# Deploy everything from scratch
azd up

# Deploy with specific environment
azd up --environment production

# Configure a location for the selected environment before first provisioning
azd env set AZURE_LOCATION westus2
# SKU changes must be wired into your template's parameter file/Bicep.
azd up
```

### 僅部署基礎架構
只需要更新 Azure 資源時：
```bash
# Provision/update infrastructure
azd provision

# Provision with dry-run to preview changes
azd provision --preview

# Provisioning applies infrastructure, not an azure.yaml service selection.
# In a configured layered project, use: azd provision <layer-name>
```

### 僅部署程式碼
快速更新應用程式時：
```bash
# Deploy all services
azd deploy

# Expected output:
# Deploying services (azd deploy)
# - web: Deploying... Done
# - api: Deploying... Done
# SUCCESS: Your deployment completed in 2 minutes 15 seconds

# Deploy specific service
azd deploy web
azd deploy api

# Docker build arguments belong in azure.yaml: services.api.docker.buildArgs
# They are not an azd deploy --build-arg flag.

# Verify deployment
azd show --output json | jq '.services'
```

### ✅ 部署驗證

每次部署後，請驗證是否成功：

```bash
# Inspect configured service targets and ingress URLs (not a health check)
azd show

# Test health endpoints
WEB_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
API_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')

curl -f "$WEB_URL" || { echo "❌ Web request failed"; exit 1; }
# For the todo-nodejs-mongo template, /lists exists; /health does not.
curl -f "$API_URL/lists" || { echo "❌ API request failed"; exit 1; }

# Monitor for errors (opens in browser by default)
azd monitor --logs
```

**成功標準:**
- ✅ `azd show` 可解析出預期的服務目標/URL
- ✅ 對實際應用程式路由的請求會傳回預期狀態及回應內容
- ✅ 過去 5 分鐘沒有錯誤日誌
- ✅ 應用程式會回應測試請求

## 🏗️ 了解部署流程

### 初次接觸掛鈎？從這裏開始

所謂 <strong>掛鈎</strong> ，是 azd 在部署流程的特定時刻自動執行的命令，例如佈建前後或部署程式碼前後。掛鈎可自動處理部署周邊的日常工作，例如填入資料庫初始資料、執行遷移、建置資源，或對上線的應用程式進行冒煙測試。

| 掛鈎 | 執行時機 | 常見用途 |
|------|-------|------------|
| `preprovision` | 建立資源之前 | 驗證先決條件、登入登錄檔 |
| `postprovision` | 建立資源之後 | 設定資源、建立資料庫 |
| `predeploy` | 部署程式碼之前 | 建置前端資源、執行單元測試 |
| `postdeploy` | 程式碼上線之後 | 執行資料庫遷移、對端點進行冒煙測試 |

掛鈎定義在 `azure.yaml`中。以下是最精簡的範例，只會在部署後輸出訊息：

```yaml
# azure.yaml
hooks:
  postdeploy:
    shell: sh
    run: echo "Deployment finished! 🎉"
```

就這麼簡單，下次執行 `azd up`時，訊息便會自動輸出。你也可以單獨執行掛鈎，無須完整部署，非常適合測試：

```bash
azd hooks run postdeploy
```

以下各階段展示實際使用的掛鈎 (遷移、測試、驗證) 。

### 階段 1：佈建前掛鈎
```yaml
# azure.yaml
hooks:
  preprovision:
    shell: sh
    run: |
      echo "Validating configuration..."
      ./scripts/validate-prereqs.sh
      
      echo "Setting up secrets..."
      ./scripts/setup-secrets.sh
```

### 階段 2：基礎架構佈建
- 讀取基礎架構範本 (Bicep/Terraform)
- 建立或更新 Azure 資源
- 設定網絡和安全性
- 設定監察和日誌記錄

### 階段 3：佈建後掛鈎
```yaml
hooks:
  postprovision:
    shell: pwsh
    run: |
      Write-Host "Infrastructure ready, setting up databases..."
      ./scripts/setup-database.ps1
      
      Write-Host "Configuring application settings..."
      ./scripts/configure-app-settings.ps1
```

### 階段 4：應用程式封裝
- 建置應用程式碼
- 建立部署成品
- 為目標平台封裝 (容器、ZIP 檔案等)

### 階段 5：部署前掛鈎
```yaml
hooks:
  predeploy:
    shell: sh
    run: |
      echo "Running pre-deployment tests..."
      npm run test:unit
      
      echo "Database migrations..."
      npm run db:migrate
```

### 階段 6：應用程式部署
- 將已封裝的應用程式部署至 Azure 服務
- 更新設定
- 啟動/重新啟動服務

### 階段 7：部署後掛鈎
```yaml
hooks:
  postdeploy:
    shell: sh
    run: |
      echo "Running integration tests..."
      npm run test:integration
      
      echo "Warming up applications..."
      curl --fail "$WEB_URL/health"
```

### 處理掛鈎錯誤

預設情況下， **如果掛鈎命令以非零代碼結束，azd 會停止整個操作.** 這通常是你想要的行為：遷移失敗應停止部署，而不是上線有問題的應用程式。但這也表示必須謹慎編寫掛鈎。

**1. 讓失敗明確且符合預期.** 當掛鈎的最後一個命令傳回非零結束代碼時，掛鈎便會失敗。在 Shell 指令碼中加入 `set -e` ，讓掛鈎在第一個命令失敗時停止，而不是默默繼續：

```yaml
hooks:
  predeploy:
    shell: sh
    run: |
      set -e                      # stop on the first error
      npm run test:unit           # if tests fail, the deploy halts here
      npm run db:migrate
```

**2. 允許掛鈎失敗而不停止 azd.** 對於非關鍵步驟 (例如可選的快取預熱或盡力而為的通知)，請設定 `continueOnError: true`。azd 會記錄失敗並繼續執行：

```yaml
hooks:
  postdeploy:
    shell: sh
    continueOnError: true         # a failure here won't fail 'azd up'
    run: curl -f "$WEB_URL/warmup"
```

**3. 完整執行前先單獨測試掛鈎.** 除錯掛鈎時不必執行 `azd up` ，可單獨執行並快速反覆調整：

```bash
azd hooks run predeploy          # runs the matching project/service hooks
azd hooks run postdeploy --service api
```

**4. 留意作業系統專用的 Shell.** 使用 `shell: pwsh` 的掛鈎需要在執行該掛鈎的機器上安裝 PowerShell (包括 CI 代理程式)。使用 `shell: sh` 可獲得最廣泛的可攜性，或者同時提供 `windows` 及 `posix` 版本：

```yaml
hooks:
  postprovision:
    posix:
      shell: sh
      run: ./scripts/setup.sh
    windows:
      shell: pwsh
      run: ./scripts/setup.ps1
```

> **除錯提示:** 執行任何 azd 命令時加上 `--debug` ，即可查看確切的掛鈎命令列及其完整輸出。當掛鈎在本機正常運作卻在 CI 中失敗時，這非常有用。

## 🎛️ 部署設定

### 服務專屬部署設定
```yaml
# azure.yaml
services:
  web:
    project: ./src/web
    host: staticwebapp
    language: js
    dist: dist
    
  api:
    project: ./src/api
    host: containerapp
    language: js
    docker:
      context: .
      path: Dockerfile
    env:
      NODE_ENV: production
      API_VERSION: "1.0.0"
        
  worker:
    project: ./src/worker
    host: function
    language: js
```

### 環境專屬設定

這些只是本機 azd 值。請明確將它們映射至基礎架構/執行階段設定。 `NODE_ENV` 通常為 `production` ，適用於已部署的 Node 應用程式，包括預備環境部署；請使用另一個應用程式專屬變數來區分部署階段。

```bash
# Development environment
azd env set NODE_ENV development
azd env set DEBUG true
azd env set LOG_LEVEL debug

# Staging environment
azd env new staging
azd env set NODE_ENV production
azd env set DEBUG false
azd env set LOG_LEVEL info

# Production environment
azd env new production
azd env set NODE_ENV production
azd env set DEBUG false
azd env set LOG_LEVEL error
```

## 🔧 進階部署場景

### 多服務應用程式
```yaml
# Complex application with multiple services
services:
  # Frontend applications
  web-app:
    project: ./src/web
    host: staticwebapp
  
  admin-portal:
    project: ./src/admin
    host: appservice
    
  # Backend services
  user-api:
    project: ./src/services/users
    host: containerapp
    
  order-api:
    project: ./src/services/orders
    host: containerapp
    
  payment-api:
    project: ./src/services/payments
    host: function
    
  # Background processing
  notification-worker:
    project: ./src/workers/notifications
    host: containerapp
    
  report-worker:
    project: ./src/workers/reports
    host: function
```

### 藍綠部署

**示意性操作概要:** 你必須自行提供兩個環境、共用流量路由層及以下兩個指令碼。azd 不會自動切換流量或驗證回滾準備狀態。在藍色環境通過測試且不再需要回滾之前，請保留綠色環境。

```bash
# Create blue environment
azd env new production-blue
azd up --environment production-blue

# Test blue environment
./scripts/test-environment.sh production-blue

# Switch traffic to blue (manual DNS/load balancer update)
./scripts/switch-traffic.sh production-blue

# Clean up green environment
azd env select production-green
azd down --force
```

### 金絲雀部署
```bash
# Requires an existing Container App in multiple-revision mode and two
# ready revisions. Replace placeholders with actual revision names.
az containerapp ingress traffic set \
  --name "<app-name>" --resource-group "<rg-name>" \
  --revision-weight "<stable-revision>=90" "<canary-revision>=10"
```

流量分配屬於 Container Apps 設定 (Bicep 或 Azure CLI)，而不是 `azure.yaml` `trafficSplit` 屬性。預覽/佈建和後續部署必須保留你所選的修訂版本模式及路由規則。

### 分階段部署
```bash
#!/bin/bash
# deploy-staged.sh
set -e

echo "Deploying to development..."
azd env select dev
azd up --no-prompt

echo "Running dev tests..."
./scripts/test-environment.sh dev

echo "Deploying to staging..."
azd env select staging
azd up --no-prompt

echo "Running staging tests..."
./scripts/test-environment.sh staging

echo "Manual approval required for production..."
read -p "Deploy to production? (y/N): " confirm
if [[ $confirm == [yY] ]]; then
    echo "Deploying to production..."
    azd env select production
    azd up --no-prompt
    
    echo "Running production smoke tests..."
    ./scripts/test-environment.sh production
fi
```

## 🐳 容器部署

### Container App 部署
```yaml
services:
  api:
    project: ./src/api
    host: containerapp
    language: js
    docker:
      context: .
      path: Dockerfile
      buildArgs:
        - BUILD_VERSION=${BUILD_VERSION}
        - NODE_ENV=production
    env:
      NODE_ENV: production
```

使用 `configuration.secrets`/`secretRef` (或 Key Vault 參照) 設定執行階段密碼，並在 Container App 基礎架構中使用 `template.scale` 設定擴縮。不要在 `secrets` 或 `scale` 中自行創造服務層級的屬性： `azure.yaml`.

### 多階段 Dockerfile 優化
```dockerfile
# Dockerfile
FROM node:22-alpine AS base
WORKDIR /app
COPY package*.json ./

FROM base AS development
RUN npm ci
COPY . .
CMD ["npm", "run", "dev"]

FROM base AS build
RUN npm ci
COPY . .
RUN npm run build
RUN npm prune --omit=dev

FROM node:22-alpine AS production
WORKDIR /app
COPY --from=build /app/dist ./dist
COPY --from=build /app/node_modules ./node_modules
COPY package*.json ./
EXPOSE 3000
CMD ["npm", "start"]
```

## ⚡ 效能優化

### 服務專屬部署
```bash
# Deploy a specific service for faster iteration
azd deploy web
azd deploy api

# Deploy all services
azd deploy
```

### 建置快取
```yaml
# azure.yaml fragment - assumes package.json has a build script
services:
  web:
    project: ./src/web
    language: js
    host: appservice
    dist: dist
```

標準 Node 工作流程使用套件指令碼；服務的 `prepackage` 掛鈎可加入所需步驟。Docker 層快取與定義服務建置命令是兩回事。

### 高效率程式碼部署
```bash
# Use azd deploy (not azd up) for code-only changes
# This skips infrastructure provisioning and is much faster
azd deploy

# Deploy specific service for fastest iteration
azd deploy api
```

## 🔍 部署監察

### 即時部署監察
```bash
# Monitor application in real-time
azd monitor --live

# View application logs
azd monitor --logs

# Check deployment status
azd show
```

### 健康狀態檢查
```bicep
// Partial Container App container definition:
// merge into properties.template.containers[] in your Bicep resource.
probes: [
  {
    type: 'Readiness'
    httpGet: {
      path: '/health'
      port: 3000
      scheme: 'HTTP'
    }
    initialDelaySeconds: 10
    periodSeconds: 30
    timeoutSeconds: 10
    failureThreshold: 3
  }
]
```

你的應用程式必須實作 `/health`；azd 不會自動提供。不存在通用的 `azure.yaml` `healthCheck` 服務屬性。

### 部署後驗證
```bash
#!/bin/bash
# scripts/validate-deployment.sh
set -e

echo "Validating deployment..."

# Check application health
WEB_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
API_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')

echo "Testing web application..."
if curl -f "$WEB_URL"; then
    echo "✅ Web application is healthy"
else
    echo "❌ Web application health check failed"
    exit 1
fi

echo "Testing API..."
if curl -f "$API_URL/lists"; then
    echo "✅ API is healthy"
else
    echo "❌ API health check failed"
    exit 1
fi

echo "Running integration tests..."
npm run test:integration

echo "✅ Deployment validation completed successfully"
```

## 🔐 安全性考量

### 密碼管理
```bash
# Interactive Key Vault reference setup; requires appropriate vault permissions
azd env set-secret DATABASE_PASSWORD
azd env set-secret JWT_SECRET
azd env set-secret API_KEY
```

`azd env set ... --secret` 無效。一般環境值以純文字儲存在本機；不要假設讀取命令會遮蓋這些值。上述命令會儲存 Key Vault 參照，但你的基礎架構/應用程式仍須使用這些密碼，並授予執行階段身分存取權。

### 網絡安全
在 Bicep 中宣告及使用網絡參數，並在 `infra/main.parameters.json`中映射這些參數。不存在通用的 `infra.parameters` 疊加設定於 `azure.yaml`中。文件範例範圍 `203.0.113.0/24` 及 `198.51.100.0/24` 不是真正的辦公室/VPN 網絡；請替換為獲授權的網絡範圍。

### 身分與存取管理
在 Bicep 中啟用 Container App 的 `identity` ，並在保存庫範圍指派所需的 Key Vault 資料平面角色。在該資源中設定具名的 Key Vault 密碼及執行階段參照； `identity` 和 `keyVault` 並非通用 azd 服務屬性。請參閱 [驗證與受控身分](../chapter-03-configuration/authsecurity.md).

## 🚨 回滾策略

### 快速回滾
```bash
# AZD doesn't have built-in rollback. Recommended approaches:

# Option 1: Redeploy from Git (recommended)
git revert HEAD  # Revert the problematic commit
git push
azd deploy

# Option 2: Redeploy specific commit
git checkout "<previous-commit-hash>"
azd deploy
git checkout main
```

### 基礎架構回滾
```bash
# Preview infrastructure changes before applying
azd provision --preview

# For infrastructure rollback, use version control:
git revert HEAD  # Revert infrastructure changes
azd provision    # Apply previous infrastructure state
```

### 資料庫遷移回滾
```bash
#!/bin/bash
# scripts/rollback-database.sh

echo "Rolling back database migrations..."
npm run db:rollback

echo "Validating database state..."
npm run db:validate

echo "Database rollback completed"
```

## 📊 部署指標

### 追蹤部署效能
```bash
# View current deployment status
azd show

# Monitor application with Application Insights
azd monitor --overview

# View live metrics
azd monitor --live
```

### 自訂指標收集
```yaml
# azure.yaml - Configure custom metrics
hooks:
  postdeploy:
    shell: sh
    run: |
      # Record deployment metrics
      DEPLOY_TIME=$(date +%s)
      SERVICE_COUNT=$(azd show --output json | jq '.services | length')
      
      # Send to monitoring system
      curl -X POST "https://metrics.company.com/deployments" \
        -H "Content-Type: application/json" \
        -d "{\"timestamp\": $DEPLOY_TIME, \"service_count\": $SERVICE_COUNT}"
```

## 🎯 最佳實踐

### 1. 環境一致性
```bash
# Use consistent naming
azd env new dev-$(whoami)
azd env new staging-$(git rev-parse --short HEAD)
azd env new production-v1

# Maintain environment parity
./scripts/sync-environments.sh
```

### 2. 基礎架構驗證
```bash
# Preview infrastructure changes before deployment
azd provision --preview

# Use ARM/Bicep linting
az bicep lint --file infra/main.bicep

# Validate Bicep syntax
az bicep build --file infra/main.bicep
```

### 3. 測試整合
```yaml
hooks:
  predeploy:
    shell: sh
    run: |
      # Unit tests
      npm run test:unit
      
      # Security scanning
      npm audit
      
      # Code quality checks
      npm run lint
      npm run type-check
      
  postdeploy:
    shell: sh
    run: |
      # Integration tests
      npm run test:integration
      
      # Performance tests
      npm run test:performance
      
      # Smoke tests
      npm run test:smoke
```

### 4. 文件與日誌記錄
```bash
# Document deployment procedures
echo "# Deployment Log - $(date)" >> DEPLOYMENT.md
echo "Environment: $(azd env get-value AZURE_ENV_NAME)" >> DEPLOYMENT.md
echo "Services deployed: $(azd show --output json | jq -r '.services | keys | join(", ")')" >> DEPLOYMENT.md
```

## 後續步驟

- [佈建資源](provisioning.md) - 深入了解基礎架構管理
- [部署前規劃](../chapter-06-pre-deployment/capacity-planning.md) - 規劃部署策略
- [常見問題](../chapter-07-troubleshooting/common-issues.md) - 解決部署問題
- [最佳實踐](../chapter-07-troubleshooting/debugging.md) - 可用於正式環境的部署策略

## 🎯 部署實作練習

### 練習 1：增量部署工作流程 (20 分鐘)
<strong>目標</strong>: 掌握完整部署與增量部署之間的差異

**起始條件:** Bash、Node.js 22、Git、azd 登入，以及具有部署權限的 Azure 訂閱。在新目錄中執行；預期會產生 App Service/Cosmos DB 資源費用。所需時間取決於區域和範本。

```bash
# Initial deployment
mkdir deployment-practice && cd deployment-practice
azd init --template todo-nodejs-mongo .
time azd up

# Record initial deployment time
echo "Full deployment: $(date)" > deployment-log.txt

# Make a code change
echo "// Updated $(date)" >> src/api/src/index.ts

# Deploy only code (fast)
time azd deploy
echo "Code-only deployment: $(date)" >> deployment-log.txt

# Compare times
cat deployment-log.txt

# Clean up
azd down --force --purge
```

**成功標準:**
- [ ] 記錄兩個命令的執行時間 (不保證所需時間)
- [ ] 兩個命令均成功完成
- [ ] API 維持正常運作；只修改註解不會造成可見的介面變更
- [ ] 執行後基礎架構維持不變： `azd deploy`

<strong>學習成果</strong>: `azd deploy` 會跳過基礎架構佈建。請比較實際測得的時間，而不要假設有固定百分比的加速。

### 練習 2：自訂部署掛鈎 (30 分鐘)
<strong>目標</strong>: 實作部署前後的自動化

**起始條件:** 上述已初始化的 `deployment-practice` 專案。如果已清理該專案，請在測試僅部署程式碼之前再次執行 `azd up` 。以下驗證使用 API 實際的建置指令碼，而不是不存在的根目錄 `test:unit` 指令碼。範本的 API 測試需要設定資料庫存取權；它們並非隔離的單元測試。

```bash
# Create pre-deploy validation script
mkdir -p scripts
cat > scripts/pre-deploy-check.sh << 'EOF'
#!/bin/bash
set -e
echo "⚠️ Running pre-deployment checks..."

# Install API dependencies and check its actual lint/TypeScript build
npm --prefix src/api ci
if ! npm --prefix src/api run build; then
    echo "❌ Build validation failed! Aborting deployment."
    exit 1
fi

# Check for uncommitted changes
if [[ -n $(git status -s) ]]; then
    echo "⚠️ Warning: Uncommitted changes detected"
fi

echo "✅ Pre-deployment checks passed!"
EOF

chmod +x scripts/pre-deploy-check.sh

# Create post-deploy smoke test
cat > scripts/post-deploy-test.sh << 'EOF'
#!/bin/bash
set -e
echo "💨 Running smoke tests..."

WEB_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')

if curl -f "$WEB_URL"; then
    echo "✅ Health check passed!"
else
    echo "❌ Health check failed!"
    exit 1
fi

echo "✅ Smoke tests completed!"
EOF

chmod +x scripts/post-deploy-test.sh

# Merge the following into the EXISTING azure.yaml using your editor.
# If hooks already exists, merge its children; never append a duplicate YAML key.
```

```yaml

hooks:
  predeploy:
    shell: sh
    run: ./scripts/pre-deploy-check.sh
    
  postdeploy:
    shell: sh
    run: ./scripts/post-deploy-test.sh
```

```bash
# Test deployment with hooks
azd deploy
```

**成功標準:**
- [ ] 部署前指令碼在部署之前執行
- [ ] 建置驗證失敗時，部署會中止
- [ ] 部署後冒煙測試會驗證健康狀態
- [ ] 掛鈎按正確順序執行

### 練習 3：多環境部署策略 (45 分鐘)
<strong>目標</strong>: 實作分階段部署工作流程 (開發 → 預備 → 正式環境)

**起始狀態:** 同一個已初始化的 todo 專案，並包含 `jq`。建立以下環境，並使用真實的訂閱/位置值 (或在 `AZURE_SUBSCRIPTION_ID`/`AZURE_LOCATION` 每個環境中) <strong>之前</strong> 執行無提示工作流程。此流程會刻意失敗，而不會自行填補缺失值。只使用可棄置的培訓環境，切勿使用實際的正式環境訂閱。

```bash
# Create deployment script
cat > deploy-staged.sh << 'EOF'
#!/bin/bash
set -e

echo "🚀 Staged Deployment Workflow"
echo "=============================="

# Step 1: Deploy to dev
echo "
🛠️ Step 1: Deploying to development..."
azd env select dev
azd up --no-prompt

echo "Running dev tests..."
curl -f "$(azd show --output json | jq -er '.services.web.ingressUrl')"

# Step 2: Deploy to staging
echo "
🔍 Step 2: Deploying to staging..."
azd env select staging
azd up --no-prompt

echo "Running staging tests..."
curl -f "$(azd show --output json | jq -er '.services.web.ingressUrl')"

# Step 3: Manual approval for production
echo "
✅ Dev and staging deployments successful!"
read -p "Deploy to production? (yes/no): " confirm

if [[ $confirm == "yes" ]]; then
    echo "
🎉 Step 3: Deploying to production..."
    azd env select production
    azd up --no-prompt
    
    echo "Running production smoke tests..."
    curl -f "$(azd show --output json | jq -er '.services.web.ingressUrl')"
    
    echo "
✅ Production deployment completed!"
else
    echo "❌ Production deployment cancelled"
fi
EOF

chmod +x deploy-staged.sh

# Create environments
# Reuse existing dev if you completed Exercise 1; create unused environments
azd env select dev
azd env new staging --subscription "<subscription-id>" --location eastus2
azd env new production --subscription "<subscription-id>" --location eastus2

# Run staged deployment
./deploy-staged.sh

# After verification, delete each disposable deployment (review prompts)
azd down --environment dev
azd down --environment staging
azd down --environment production
```

**成功準則:**
- [ ] 開發環境部署成功
- [ ] 預備環境部署成功
- [ ] 部署至正式環境需要手動核准
- [ ] 所有環境均有正常運作的健康狀態檢查
- [ ] 需要時可以復原

### 練習 4：復原策略 (25 分鐘)
<strong>目標</strong>: 使用 Git 實作並測試部署復原

**起始狀態:** 一份隔離的 todo 範本培訓檢出版本，所有基準原始碼均已提交，Git 工作樹乾淨，並已配置可棄置的環境。切勿在實際的正式專案中刻意引入故障。 `APP_VERSION` 以下內容僅作記錄用途，除非你明確將其接入應用程式。

```bash
# Deploy v1
azd env set APP_VERSION "1.0.0"
azd up

# Save v1 commit hash
V1_COMMIT=$(git rev-parse HEAD)
echo "v1 commit: $V1_COMMIT"

# Deploy v2 with breaking change
echo "throw new Error('Intentional break');" >> src/api/src/index.ts
git add src/api/src/index.ts
git commit -m "v2 with intentional break"
azd env set APP_VERSION "2.0.0"
DEPLOY_FAILED=false
azd deploy api || DEPLOY_FAILED=true

# Detect failure and rollback
API_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')
if [ "$DEPLOY_FAILED" = true ] || ! curl -f "$API_URL/lists"; then
    echo "❌ v2 deployment failed! Rolling back..."
    
    # Rollback using git
    git revert HEAD --no-edit
    
    # Rollback environment
    azd env set APP_VERSION "1.0.0"
    
    # Redeploy v1
    azd deploy api
    curl --fail "$API_URL/lists"
    
    echo "✅ Rolled back to v1.0.0"
fi

# Clean up the disposable deployment when finished
azd down
```

**成功準則:**
- [ ] 能夠偵測部署失敗
- [ ] 復原指令碼會自動執行
- [ ] 應用程式恢復至正常運作狀態
- [ ] 復原後健康狀態檢查通過

## 📊 部署指標追蹤

### 追蹤部署效能

```bash
# Create deployment metrics script
cat > track-deployment.sh << 'EOF'
#!/bin/bash
START_TIME=$(date +%s)

azd deploy "$@"
DEPLOY_STATUS=$?

END_TIME=$(date +%s)
DURATION=$((END_TIME - START_TIME))

echo "
📊 Deployment Metrics:"
echo "Duration: ${DURATION}s"
echo "Timestamp: $(date)"
echo "Environment: $(azd env get-value AZURE_ENV_NAME)"
echo "Services: $(azd show --output json | jq -r '.services | keys | join(", ")')"

# Log to file
echo "$(date +%Y-%m-%dT%H:%M:%S),$DURATION,$(azd env get-value AZURE_ENV_NAME)" >> deployment-metrics.csv
exit "$DEPLOY_STATUS"
EOF

chmod +x track-deployment.sh

# Use it
./track-deployment.sh
```

**分析你的指標:**
```bash
# View deployment history
cat deployment-metrics.csv

# Calculate average deployment time
awk -F',' '{sum+=$2; count++} END {print "Average: " sum/count "s"}' deployment-metrics.csv
```

## 其他資源

- [Azure Developer CLI 部署參考](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/reference)
- [Azure App Service 部署](https://learn.microsoft.com/en-us/azure/app-service/deploy-local-git)
- [Azure Container Apps 部署](https://learn.microsoft.com/en-us/azure/container-apps/deploy-artifact)
- [Azure Functions 部署](https://learn.microsoft.com/en-us/azure/azure-functions/functions-deployment-slots)

---

<strong>導覽</strong>
- <strong>上一課</strong>: [你的第一個專案](../chapter-01-foundation/first-project.md)
- <strong>下一課</strong>: [佈建資源](provisioning.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->