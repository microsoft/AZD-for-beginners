# よくある問題と解決策

**章のナビゲーション:**
- **📚 コースホーム**: [初心者向け AZD](../../README.md)
- **📖 現在の章**: 第7章 - トラブルシューティングとデバッグ
- **⬅️ 前の章**: [第6章: デプロイ前チェック](../chapter-06-pre-deployment/preflight-checks.md)
- **➡️ 次へ**: [デバッグガイド](debugging.md)
- **🚀 次の章**: [第8章: 本番環境とエンタープライズのパターン](../chapter-08-production/production-ai-practices.md)

## はじめに

この包括的なトラブルシューティングガイドでは、Azure Developer CLI の使用時に最も頻繁に発生する問題を取り上げます。認証、デプロイ、インフラストラクチャのプロビジョニング、アプリケーションの構成に関する一般的な問題の診断、トラブルシューティング、解決方法を学びましょう。各問題には、詳細な症状、根本原因、段階的な解決手順が含まれています。

## 学習目標

このガイドを完了すると、次のことができるようになります。
- Azure Developer CLI の問題に対する診断手法を習得する
- 一般的な認証とアクセス許可の問題、およびその解決策を理解する
- デプロイの失敗、インフラストラクチャのプロビジョニングエラー、構成の問題を解決する
- 事前対応型の監視とデバッグ戦略を実装する
- 複雑な問題に体系的なトラブルシューティング手法を適用する
- 将来の問題を防ぐために適切なログ記録と監視を構成する

## 学習成果

完了すると、次のことができるようになります。
- 組み込みの診断ツールを使用して Azure Developer CLI の問題を診断する
- 認証、サブスクリプション、アクセス許可に関する問題を自力で解決する
- デプロイの失敗やインフラストラクチャのプロビジョニングエラーを効果的にトラブルシューティングする
- アプリケーションの構成に関する問題や環境固有の問題をデバッグする
- 潜在的な問題を事前に特定するために、監視とアラートを実装する
- ログ記録、デバッグ、問題解決のワークフローに関するベストプラクティスを適用する

## クイック診断

> 例の名前や ID は、環境の値に置き換えてください。Bash、Bicep、JavaScript、パラメーターファイルの断片は以下で個別に示しており、1 つの実行可能なスクリプトではありません。破壊的な操作を確認し、診断情報を共有する前にシークレットを削除してください。`azd monitor --logs` はブラウザーを開きます。ターミナルログをストリーミングするものではありません。

個別の問題を詳しく調べる前に、次のコマンドを実行して診断情報を収集してください。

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

## 認証の問題

### 問題: 「アクセストークンの取得に失敗しました」
**症状:**
- `azd up` が認証エラーで失敗する
- コマンドが「未承認」または「アクセス拒否」を返す

**解決策:**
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

### 問題: デプロイ中に「特権が不足しています」
**症状:**
- デプロイがアクセス許可エラーで失敗する
- 特定の Azure リソースを作成できない

**解決策:**
```bash
# 1. Check your Azure role assignments
az role assignment list --assignee $(az account show --query user.name -o tsv)

# 2. Ensure you have required roles
# - Contributor (for resource creation)
# - User Access Administrator (for role assignments)

# 3. Contact your Azure administrator for proper permissions
```

### 問題: マルチテナント認証の問題
**解決策:**
```bash
# 1. Login with specific tenant
az login --tenant "your-tenant-id"

# 2. Authenticate azd with that tenant too
azd auth login --tenant-id "your-tenant-id"

# 3. Clear tenant cache if switching tenants
az account clear
```

## 🏗️ インフラストラクチャのプロビジョニングエラー

### 問題: リソース名の競合
**症状:**
- 「リソース名はすでに存在します」というエラー
- リソースの作成中にデプロイが失敗する

**解決策:**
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

### 問題: 場所/リージョンが利用できない
**症状:**
- 「場所 'xyz' はこのリソースの種類では利用できません」
- 選択したリージョンで特定の SKU が利用できない

**解決策:**
```bash
# 1. Check available locations for resource types
az provider show --namespace Microsoft.Web --query "resourceTypes[?resourceType=='sites'].locations" -o table

# 2. For a NEW environment choose a region supported by all required services
azd env set AZURE_LOCATION eastus2

# 3. Check service availability by region
# Visit: https://azure.microsoft.com/global-infrastructure/services/
```

場所変数を変更しても、既存のリソースは移行されません。既存のリソースグループまたはリソースでは場所の変更が拒否されることがあります。リージョンを変更して再デプロイする場合は、別の環境を使用してください。

### 問題: クォータ超過エラー
**症状:**
- 「リソースの種類のクォータを超過しました」
- 「リソースの最大数に達しました」

**解決策:**
```bash
# 1. Check current quota usage
az vm list-usage --location eastus2 -o table

# 2. Request quota increase through Azure portal
# Go to: Subscriptions > Usage + quotas

```

開発では、`infra/main.parameters.json` でサポートされている小さい SKU を選択してください。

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

### 問題: Bicep テンプレートのエラー
**症状:**
- テンプレートの検証に失敗する
- Bicep ファイルに構文エラーがある

**解決策:**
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

## 🚀 デプロイの失敗

### 問題: ビルドの失敗
**症状:**
- デプロイ中にアプリケーションのビルドが失敗する
- パッケージのインストールエラー

**解決策:**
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

### 問題: コンテナーのデプロイ失敗
**症状:**
- コンテナーアプリの起動に失敗する
- イメージのプルエラー

**解決策:**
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

### 問題: データベース接続の失敗
**症状:**
- アプリケーションがデータベースに接続できない
- 接続タイムアウトエラー

**解決策:**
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

## 🔧 構成の問題

### 問題: 環境変数が機能しない
**症状:**
- アプリが構成値を読み取れない
- 環境変数が空に見える

**解決策:**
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

### 問題: SSL/TLS 証明書の問題
**症状:**
- HTTPS が機能しない
- 証明書の検証エラー

**解決策:**
```bash
# 1. Check SSL certificate status
az webapp config ssl list --resource-group myrg

# 2. Enable HTTPS only
az webapp update --name myapp --resource-group myrg --https-only true

# 3. Add custom domain (if needed)
az webapp config hostname add --webapp-name myapp --resource-group myrg --hostname mydomain.com
```

### 問題: CORS 構成の問題
**症状:**
- フロントエンドから API を呼び出せない
- クロスオリジンリクエストがブロックされる

**解決策:**
```bash
# 1. Configure CORS for App Service
az webapp cors add --name myapi --resource-group myrg --allowed-origins https://myapp.azurewebsites.net

```

2. 既存の Express アプリケーションを更新します（`cors` をインポートした状態）。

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

## 🌍 環境管理の問題

### 問題: 環境の切り替えに関する問題
**症状:**
- 間違った環境が使用される
- 構成が正しく切り替わらない

**解決策:**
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

### 問題: 環境の破損
**症状:**
- 環境が無効な状態として表示される
- リソースが構成と一致しない

**解決策:**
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

## 🔍 パフォーマンスの問題

### 問題: デプロイに時間がかかる
**症状:**
- デプロイに時間がかかりすぎる
- デプロイ中にタイムアウトする

**解決策:**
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

### 問題: アプリケーションのパフォーマンスに関する問題
**症状:**
- 応答時間が遅い
- リソース使用率が高い

**解決策:**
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

## 🛠️ トラブルシューティングのツールとコマンド

### デバッグコマンド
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

### ログ分析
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

### リソースの調査
```bash
# List all resources
az resource list --resource-group myrg -o table

# Check resource status
az webapp show --name myapp --resource-group myrg --query state

# Network diagnostics
az network watcher test-connectivity --source-resource myvm --dest-address myapp.azurewebsites.net --dest-port 443
```

## 🆘 追加のヘルプを得る

### エスカレーションするタイミング
- すべての解決策を試しても認証の問題が解決しない
- Azure サービスに関するインフラストラクチャの問題
- 課金またはサブスクリプションに関する問題
- セキュリティ上の懸念またはインシデント

### サポート窓口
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

### 収集する情報
サポートに問い合わせる前に、次の情報を収集してください。
- `azd version` の出力
- `azd config show` の出力
- `azd show` の出力（現在のデプロイ状態）
- エラーメッセージ（全文）
- 問題を再現する手順
- 編集済みの環境の詳細（シークレットが含まれている可能性があるため、生の `azd env get-values` は絶対に共有しないでください）
- 問題が発生し始めた時期

### ログ収集スクリプト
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

## 📊 問題の予防

### デプロイ前チェックリスト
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

### 監視の設定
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

### 定期メンテナンス
```bash
# Weekly health checks (project-specific script you must implement)
./scripts/health-check.sh

# Monthly cost review
# Review current Cost Management data in the portal; Consumption API support
# depends on your billing agreement.

# Quarterly security review
az security assessment list
```

## 関連リソース

- [デバッグガイド](debugging.md) - 高度なデバッグ手法
- [リソースのプロビジョニング](../chapter-04-infrastructure/provisioning.md) - インフラストラクチャのトラブルシューティング
- [容量計画](../chapter-06-pre-deployment/capacity-planning.md) - リソース計画のガイダンス
- [SKU の選択](../chapter-06-pre-deployment/sku-selection.md) - サービス階層の推奨事項

---

<strong>ヒント</strong>: このガイドをブックマークして、問題が発生したときにいつでも参照できるようにしてください。ほとんどの問題には過去の事例があり、確立された解決策があります。

---

<strong>ナビゲーション</strong>
- <strong>前のレッスン</strong>: [リソースのプロビジョニング](../chapter-04-infrastructure/provisioning.md)
- <strong>次のレッスン</strong>: [デバッグガイド](debugging.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
