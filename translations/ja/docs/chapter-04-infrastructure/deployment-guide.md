# デプロイガイド - AZDデプロイをマスターする

**章のナビゲーション:**
- **📚 コースホーム**: [初心者のためのAZD](../../README.md)
- **📖 現在の章**: 第4章 - Infrastructure as Codeとデプロイ
- **⬅️ 前の章**: [第3章：構成](../chapter-03-configuration/configuration.md)
- **➡️ 次へ**: [リソースのプロビジョニング](provisioning.md)
- **🧩 この章の他の内容**: [独自のテンプレートの作成](custom-templates.md)
- **🚀 次の章**: [第5章：マルチエージェントAIソリューション](../../examples/retail-scenario.md)

## はじめに

> 次のバージョンに照らしてレビュー済み： `azd 1.37.2` (2026年11月)。コマンドにはBashを使用し、JSONの例には次のツールが必要です： `jq`。明示的に初期化するtodo演習を除き、高度な例は <strong>統合用の断片</strong>: です。ソース、インフラ、テスト、スクリプトは各自で用意してください。このレビューではAzureへのデプロイは実行していません。

この包括的なガイドでは、Azure Developer CLIを使ったアプリケーションのデプロイについて、基本的な単一コマンドでのデプロイから、カスタムフック、複数環境、CI/CD統合を伴う高度な本番シナリオまで、必要な知識を網羅します。実践的な例とベストプラクティスを通じて、デプロイのライフサイクル全体を習得しましょう。

## 学習目標

このガイドを修了すると、次のことを学べます：
- Azure Developer CLIのすべてのデプロイコマンドとワークフローを習得する
- プロビジョニングから監視まで、デプロイのライフサイクル全体を理解する
- デプロイ前後の自動化のためにカスタムデプロイフックを実装する
- 環境固有のパラメーターを使って複数の環境を構成する
- ブルーグリーンデプロイやカナリアデプロイなど、高度なデプロイ戦略を設定する
- azdのデプロイをCI/CDパイプラインやDevOpsワークフローと統合する

## 学習成果

修了後は、次のことができるようになります：
- すべてのazdデプロイワークフローを独力で実行し、トラブルシューティングする
- フックを使ったカスタムデプロイ自動化を設計・実装する
- 適切なセキュリティと監視を備えた本番対応のデプロイを構成する
- 複雑なマルチ環境のデプロイシナリオを管理する
- デプロイのパフォーマンスを最適化し、ロールバック戦略を実装する
- azdのデプロイを企業のDevOpsプラクティスに統合する

## デプロイの概要

Azure Developer CLIには、いくつかのデプロイコマンドがあります：
- `azd up` - 完全なワークフロー (プロビジョニング＋デプロイ)
- `azd provision` - Azureリソースの作成/更新のみ
- `azd deploy` - アプリケーションコードのデプロイのみ
- `azd package` - アプリケーションのビルドとパッケージ化

## 基本的なデプロイワークフロー

### 完全なデプロイ (azd up)
新規プロジェクトで最も一般的なワークフロー：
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

### インフラのみのデプロイ
Azureリソースだけを更新する場合：
```bash
# Provision/update infrastructure
azd provision

# Provision with dry-run to preview changes
azd provision --preview

# Provisioning applies infrastructure, not an azure.yaml service selection.
# In a configured layered project, use: azd provision <layer-name>
```

### コードのみのデプロイ
アプリケーションを素早く更新する場合：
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

### ✅ デプロイの検証

デプロイ後は必ず成功を確認します：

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

**成功条件:**
- ✅ `azd show` が想定されるサービスのターゲット/URLを解決する
- ✅ 実際のアプリケーションルートへのリクエストが、期待されるステータスと本文を返す
- ✅ 過去5分間にエラーログがない
- ✅ アプリケーションがテストリクエストに応答する

## 🏗️ デプロイプロセスを理解する

### フックが初めての方はこちら

次の <strong>フック</strong> は、プロビジョニングやコードのデプロイの前後など、デプロイプロセスの特定のタイミングでazdが自動実行するコマンドです。データベースへの初期データ投入、マイグレーションの実行、アセットのビルド、稼働中のアプリのスモークテストなど、デプロイに伴う細かな作業を自動化できます。

| フック | 実行タイミング | 主な用途 |
|------|-------|------------|
| `preprovision` | リソースの作成前 | 前提条件の検証、レジストリへのログイン |
| `postprovision` | リソースの作成後 | リソースの構成、データベースのセットアップ |
| `predeploy` | コードのデプロイ前 | フロントエンドアセットのビルド、単体テストの実行 |
| `postdeploy` | コードの稼働開始後 | DBマイグレーションの実行、エンドポイントのスモークテスト |

フックは次のファイルに記述します： `azure.yaml`。以下はデプロイ後にメッセージを表示するだけの、最小限の例です：

```yaml
# azure.yaml
hooks:
  postdeploy:
    shell: sh
    run: echo "Deployment finished! 🎉"
```

これだけです。次回、次のコマンドを実行すると `azd up`、メッセージが自動的に表示されます。また、フックを完全なデプロイなしで単独実行することもでき、テストに便利です：

```bash
azd hooks run postdeploy
```

以下のフェーズでは、各段階で使う実用的なフック (マイグレーション、テスト、検証) を紹介します。

### フェーズ1：プロビジョニング前のフック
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

### フェーズ2：インフラのプロビジョニング
- インフラテンプレートを読み込む (Bicep/Terraform)
- Azureリソースを作成または更新する
- ネットワークとセキュリティを構成する
- 監視とログ記録を設定する

### フェーズ3：プロビジョニング後のフック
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

### フェーズ4：アプリケーションのパッケージ化
- アプリケーションコードをビルドする
- デプロイ成果物を作成する
- 対象プラットフォーム向けにパッケージ化する (コンテナー、ZIPファイルなど)

### フェーズ5：デプロイ前のフック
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

### フェーズ6：アプリケーションのデプロイ
- パッケージ化されたアプリケーションをAzureサービスにデプロイする
- 構成設定を更新する
- サービスを開始/再起動する

### フェーズ7：デプロイ後のフック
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

### フックエラーの処理

デフォルトでは、 **フックコマンドがゼロ以外のコードで終了すると、azdは操作全体を停止します.** 通常はこれが望ましい動作です。マイグレーションが失敗した場合、壊れたアプリを公開せずにデプロイを停止すべきです。そのため、フックは慎重に記述する必要があります。

**1. 失敗を明確かつ意図的に扱う.** フックの最後のコマンドがゼロ以外の終了コードを返すと、フックは失敗します。シェルスクリプトに次を追加すると、 `set -e` フックはエラーを無視して続行せず、最初に失敗したコマンドで停止します：

```yaml
hooks:
  predeploy:
    shell: sh
    run: |
      set -e                      # stop on the first error
      npm run test:unit           # if tests fail, the deploy halts here
      npm run db:migrate
```

**2. azdを停止せずにフックの失敗を許容する.** 重要度の低い処理 (任意のキャッシュウォームアップや、可能な範囲で行う通知)では、次を設定します： `continueOnError: true`。azdは失敗をログに記録しますが、処理を続行します：

```yaml
hooks:
  postdeploy:
    shell: sh
    continueOnError: true         # a failure here won't fail 'azd up'
    run: curl -f "$WEB_URL/warmup"
```

**3. 完全な実行前にフックを単独でテストする.** フックのデバッグに次のコマンドを実行する必要はありません： `azd up` 。単独で実行して素早く修正を繰り返せます：

```bash
azd hooks run predeploy          # runs the matching project/service hooks
azd hooks run postdeploy --service api
```

**4. OS固有のシェルに注意する.** 次を使用するフックは、 `shell: pwsh` 実行するマシンにPowerShellがインストールされている必要があります (CIエージェントを含む)。移植性を最大限に高めるには次を使うか、 `shell: sh` 両方のバージョンを用意します： `windows` と `posix` ：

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

> **デバッグのヒント:** 任意のazdコマンドに次のオプションを付けて実行すると、 `--debug` フックの正確なコマンドラインと完全な出力を確認できます。フックがローカルでは動作するのにCIでは失敗する場合に非常に役立ちます。

## 🎛️ デプロイの構成

### サービス固有のデプロイ設定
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

### 環境固有の構成

これらはローカルのazd値にすぎません。インフラ/実行時の構成に明示的にマッピングしてください。 `NODE_ENV` は通常、次の値です： `production` 。これはステージングへのデプロイを含む、デプロイ済みのNodeアプリに適用されます。デプロイステージの区別には、別のアプリ固有変数を使用してください。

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

## 🔧 高度なデプロイシナリオ

### マルチサービスアプリケーション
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

### ブルーグリーンデプロイ

**運用イメージの例:** 両方の環境、共有のトラフィックルーティング層、および以下の2つのスクリプトを自分で用意する必要があります。azdはトラフィックの切り替えやロールバックの準備状況の検証を自動では行いません。blueがテストに合格し、ロールバックが不要になるまでgreenを維持してください。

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

### カナリアデプロイ
```bash
# Requires an existing Container App in multiple-revision mode and two
# ready revisions. Replace placeholders with actual revision names.
az containerapp ingress traffic set \
  --name "<app-name>" --resource-group "<rg-name>" \
  --revision-weight "<stable-revision>=90" "<canary-revision>=10"
```

トラフィックの分割はContainer Appsの構成 (BicepまたはAzure CLI)で行うもので、次の `azure.yaml` `trafficSplit` プロパティではありません。プレビュー/プロビジョニングとその後のデプロイでは、選択したリビジョンモードとルーティングルールを維持する必要があります。

### 段階的デプロイ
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

## 🐳 コンテナーのデプロイ

### Container Appのデプロイ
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

実行時のシークレットは次を使って構成し、 `configuration.secrets`/`secretRef` (またはKey Vault参照) スケーリングはContainer Appインフラ内で次を使って構成します： `template.scale` 。サービスレベルの次のプロパティを勝手に作成してはなりません： `secrets` または `scale` 。対象ファイル： `azure.yaml`.

### マルチステージDockerfileの最適化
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

## ⚡ パフォーマンスの最適化

### サービス固有のデプロイ
```bash
# Deploy a specific service for faster iteration
azd deploy web
azd deploy api

# Deploy all services
azd deploy
```

### ビルドキャッシュ
```yaml
# azure.yaml fragment - assumes package.json has a build script
services:
  web:
    project: ./src/web
    language: js
    host: appservice
    dist: dist
```

標準のNodeワークフローはパッケージスクリプトを使用します。サービスの `prepackage` フックで必要なステップを追加できます。Dockerレイヤーのキャッシュは、サービスのビルドコマンドの定義とは別です。

### 効率的なコードのデプロイ
```bash
# Use azd deploy (not azd up) for code-only changes
# This skips infrastructure provisioning and is much faster
azd deploy

# Deploy specific service for fastest iteration
azd deploy api
```

## 🔍 デプロイの監視

### リアルタイムのデプロイ監視
```bash
# Monitor application in real-time
azd monitor --live

# View application logs
azd monitor --logs

# Check deployment status
azd show
```

### ヘルスチェック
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

アプリは次を実装する必要があります： `/health`。これはazdによって自動的に提供されるものではありません。汎用の次の `azure.yaml` `healthCheck` サービスプロパティは存在しません。

### デプロイ後の検証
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

## 🔐 セキュリティ上の考慮事項

### シークレット管理
```bash
# Interactive Key Vault reference setup; requires appropriate vault permissions
azd env set-secret DATABASE_PASSWORD
azd env set-secret JWT_SECRET
azd env set-secret API_KEY
```

`azd env set ... --secret` は無効です。通常の環境値はローカルに平文で保存されるため、読み取りコマンドがそれらをマスクするとは限りません。上記のコマンドはKey Vault参照を保存しますが、インフラ/アプリケーション側でシークレットを利用し、実行時IDにアクセス権を付与する必要があります。

### ネットワークセキュリティ
Bicepでネットワークパラメーターを宣言して使用し、次のファイルでマッピングします： `infra/main.parameters.json`。汎用の `infra.parameters` オーバーレイは、次のファイルには存在しません： `azure.yaml`。ドキュメント用のアドレス範囲の例である `203.0.113.0/24` と `198.51.100.0/24` は実際のオフィス/VPNネットワークではありません。承認済みのネットワーク範囲に置き換えてください。

### IDとアクセス管理
Container Appの次の設定をBicepで有効にし、 `identity` 必要なKey Vaultデータプレーンロールをコンテナーのスコープで割り当てます。そのリソースで、名前付きのKey Vaultを利用したシークレットと実行時参照を構成してください。 `identity` と `keyVault` は汎用のazdサービスプロパティではありません。次を参照してください： [認証とマネージドID](../chapter-03-configuration/authsecurity.md).

## 🚨 ロールバック戦略

### 迅速なロールバック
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

### インフラのロールバック
```bash
# Preview infrastructure changes before applying
azd provision --preview

# For infrastructure rollback, use version control:
git revert HEAD  # Revert infrastructure changes
azd provision    # Apply previous infrastructure state
```

### データベースマイグレーションのロールバック
```bash
#!/bin/bash
# scripts/rollback-database.sh

echo "Rolling back database migrations..."
npm run db:rollback

echo "Validating database state..."
npm run db:validate

echo "Database rollback completed"
```

## 📊 デプロイメトリクス

### デプロイパフォーマンスの追跡
```bash
# View current deployment status
azd show

# Monitor application with Application Insights
azd monitor --overview

# View live metrics
azd monitor --live
```

### カスタムメトリクスの収集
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

## 🎯 ベストプラクティス

### 1. 環境の一貫性
```bash
# Use consistent naming
azd env new dev-$(whoami)
azd env new staging-$(git rev-parse --short HEAD)
azd env new production-v1

# Maintain environment parity
./scripts/sync-environments.sh
```

### 2. インフラの検証
```bash
# Preview infrastructure changes before deployment
azd provision --preview

# Use ARM/Bicep linting
az bicep lint --file infra/main.bicep

# Validate Bicep syntax
az bicep build --file infra/main.bicep
```

### 3. テストの統合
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

### 4. ドキュメントとログ記録
```bash
# Document deployment procedures
echo "# Deployment Log - $(date)" >> DEPLOYMENT.md
echo "Environment: $(azd env get-value AZURE_ENV_NAME)" >> DEPLOYMENT.md
echo "Services deployed: $(azd show --output json | jq -r '.services | keys | join(", ")')" >> DEPLOYMENT.md
```

## 次のステップ

- [リソースのプロビジョニング](provisioning.md) - インフラ管理を深く学ぶ
- [デプロイ前の計画](../chapter-06-pre-deployment/capacity-planning.md) - デプロイ戦略を計画する
- [よくある問題](../chapter-07-troubleshooting/common-issues.md) - デプロイの問題を解決する
- [ベストプラクティス](../chapter-07-troubleshooting/debugging.md) - 本番環境に対応したデプロイ戦略

## 🎯 デプロイのハンズオン演習

### 演習1：増分デプロイワークフロー (20分)
<strong>目標</strong>: 完全デプロイと増分デプロイの違いを習得する

**開始条件:** Bash、Node.js 22、Git、azdへのサインイン、およびデプロイ権限を持つAzureサブスクリプション。新しいディレクトリで実行してください。課金対象のApp Service/Cosmos DBリソースが作成されます。所要時間はリージョンとテンプレートによって異なります。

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

**成功条件:**
- [ ] 両方のコマンドの経過時間を記録する (所要時間は保証されません)
- [ ] 両方のコマンドが正常に完了する
- [ ] APIが正常に機能し続ける。コメントのみの編集はUI上の変更としては見えない
- [ ] 次の実行後にインフラが変更されていない： `azd deploy`

<strong>学習成果</strong>: `azd deploy` はインフラのプロビジョニングをスキップします。一定の割合で高速化すると決めつけず、実測時間を比較してください。

### 演習2：カスタムデプロイフック (30分)
<strong>目標</strong>: デプロイ前後の自動化を実装する

**開始条件:** 上記で初期化した `deployment-practice` プロジェクト。クリーンアップ済みの場合は、コードのみのデプロイをテストする前に次を再度実行してください： `azd up` 。以下の検証では、存在しないルートの `test:unit` スクリプトではなく、APIの実際のビルドスクリプトを使用します。テンプレートのAPIテストには構成済みのデータベースアクセスが必要で、独立した単体テストではありません。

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

**成功条件:**
- [ ] デプロイ前スクリプトがデプロイより先に実行される
- [ ] ビルドの検証に失敗するとデプロイが中止される
- [ ] デプロイ後のスモークテストで正常性が検証される
- [ ] フックが正しい順序で実行される

### 演習3：マルチ環境デプロイ戦略 (45分)
<strong>目標</strong>: 段階的デプロイワークフローを実装する (dev → staging → production)

**開始地点:** 以下を備えた、初期化済みの同じ todo プロジェクト `jq`。以下の環境を、実際のサブスクリプション/とロケーションの値を使って作成します (または `AZURE_SUBSCRIPTION_ID`/`AZURE_LOCATION` それぞれに設定します) <strong>前に</strong> プロンプトなしのワークフローを実行します。不足している値を推測して補うのではなく、意図的に失敗します。実際の本番サブスクリプションではなく、使い捨てのトレーニング環境のみを使用してください。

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

**成功基準:**
- [ ] 開発環境のデプロイが正常に完了する
- [ ] ステージング環境のデプロイが正常に完了する
- [ ] 本番環境で手動承認が必要である
- [ ] すべての環境でヘルスチェックが機能する
- [ ] 必要に応じてロールバックできる

### 演習 4：ロールバック戦略 (25 分)
<strong>目標</strong>: Git を使ったデプロイのロールバックを実装し、テストする

**開始地点:** todo テンプレートの分離されたトレーニング用チェックアウトで、ベースラインのソースがすべてコミット済み、Git 作業ツリーがクリーンで、使い捨ての環境が設定済みのもの。実際の本番プロジェクトで意図的な障害を起こしてはいけません。 `APP_VERSION` 以下は、アプリに明示的に組み込まない限り、記録用にすぎません。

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

**成功基準:**
- [ ] デプロイの失敗を検出できる
- [ ] ロールバックスクリプトが自動的に実行される
- [ ] アプリケーションが正常な状態に戻る
- [ ] ロールバック後にヘルスチェックが成功する

## 📊 デプロイ指標の追跡

### デプロイのパフォーマンスを追跡する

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

**指標を分析する:**
```bash
# View deployment history
cat deployment-metrics.csv

# Calculate average deployment time
awk -F',' '{sum+=$2; count++} END {print "Average: " sum/count "s"}' deployment-metrics.csv
```

## その他のリソース

- [Azure Developer CLI のデプロイ リファレンス](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/reference)
- [Azure App Service のデプロイ](https://learn.microsoft.com/en-us/azure/app-service/deploy-local-git)
- [Azure Container Apps のデプロイ](https://learn.microsoft.com/en-us/azure/container-apps/deploy-artifact)
- [Azure Functions のデプロイ](https://learn.microsoft.com/en-us/azure/azure-functions/functions-deployment-slots)

---

<strong>ナビゲーション</strong>
- <strong>前のレッスン</strong>: [最初のプロジェクト](../chapter-01-foundation/first-project.md)
- <strong>次のレッスン</strong>: [リソースのプロビジョニング](provisioning.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->