# 構成ガイド

**章のナビゲーション:**
- **📚 コースホーム**: [AZD For Beginners](../../README.md)
- **📖 現在の章**: 第3章 - 構成と認証
- **⬅️ 前へ**: [最初のプロジェクト](../chapter-01-foundation/first-project.md)
- **➡️ 次へ**: [デプロイガイド](../chapter-04-infrastructure/deployment-guide.md)
- **🚀 次の章**: [第4章：Infrastructure as Code](../chapter-04-infrastructure/deployment-guide.md)

## はじめに

> レビュー基準： `azd 1.37.2` (2026年11月)。Bashコマンドは、初期化済みのazdプロジェクトを前提としています。完全なファイルとして明記されていない限り、YAML/とBicepのスニペットは、単独で実行できるプロジェクトではなく、対応するプロジェクトファイルに組み込む断片です。

この包括的なガイドでは、最適な開発およびデプロイのワークフローを実現するために、Azure Developer CLIの構成に関するあらゆる側面を解説します。構成の階層、環境管理、認証方法、効率的で安全なAzureデプロイを可能にする高度な構成パターンについて学びます。

## 学習目標

このレッスンを終えると、次のことができるようになります。
- azdの構成階層を理解し、設定の優先順位を把握する
- グローバル設定とプロジェクト固有の設定を効果的に構成する
- 構成の異なる複数の環境を管理する
- 安全な認証および認可のパターンを実装する
- 複雑なシナリオに対応する高度な構成パターンを理解する

## 学習成果

このレッスンを完了すると、次のことができるようになります。
- 最適な開発ワークフローに合わせてazdを構成する
- 複数のデプロイ環境を設定して管理する
- 安全な構成管理のプラクティスを実装する
- 構成関連の問題をトラブルシューティングする
- 組織固有の要件に合わせてazdの動作をカスタマイズする

この包括的なガイドでは、最適な開発およびデプロイのワークフローを実現するために、Azure Developer CLIの構成に関するあらゆる側面を解説します。

## azdプロジェクトにおけるAIエージェントの理解

AIエージェントに初めて触れる方のために、azdの世界でのエージェントを簡単に説明します。

### エージェントとは？

エージェントとは、要求を受け取り、その内容を推論してアクションを実行できるソフトウェアです。多くの場合、AIモデルの呼び出し、データの検索、ほかのサービスの呼び出しなどを行います。azdプロジェクトでは、エージェントも <strong>サービス</strong> の一つであり、WebフロントエンドやAPIバックエンドと並んで存在します。

### azdプロジェクト構造におけるエージェントの位置づけ

azdプロジェクトは、次の3つのレイヤーで構成されます。 <strong>インフラストラクチャ</strong>, <strong>コード</strong>, と <strong>構成</strong>. エージェントも、ほかのサービスと同じようにこれらのレイヤーに組み込まれます。

| レイヤー | 従来型アプリでの役割 | エージェントでの役割 |
|-------|-------------------------------------|---------------------------|
| <strong>インフラストラクチャ</strong> (`infra/`) | Webアプリとデータベースをプロビジョニングする | AIモデルのエンドポイント、検索インデックス、またはエージェントのホストをプロビジョニングする |
| <strong>コード</strong> (`src/`) | フロントエンドとAPIのソースコードを含む | エージェントのロジックとプロンプト定義を含む |
| <strong>構成</strong> (`azure.yaml`) | サービスとそのホスティング先を列挙する | エージェントをサービスとして登録し、そのコードとホストを指定する |

### の役割 `azure.yaml`

今は構文を覚える必要はありません。概念的には、 `azure.yaml` はazdに次のことを伝えるファイルです。 *"アプリケーションを構成するサービスと、それぞれのコードの場所はこちらです."*

プロジェクトにAIエージェントが含まれる場合、 `azure.yaml` そのエージェントをサービスの一つとして列挙するだけです。するとazdは、適切なインフラストラクチャをプロビジョニングすることを認識します (たとえば、エージェントをホストするMicrosoft Foundry ModelsのエンドポイントやContainer Appなどです) そして、WebアプリやAPIの場合と同様に、エージェントのコードをデプロイします。

つまり、根本的に新しいことを学ぶ必要はありません。azdがWebサービスを管理する方法を理解していれば、エージェントの管理方法もすでに理解しています。

## 構成の階層

azdには構成の適用箇所が複数あり、すべてを覆う単一のオーバーレイがあるわけではありません。
- <strong>グローバルなユーザー設定</strong>: `~/.azd/config.json`。管理対象は `azd config`.
- <strong>プロジェクト定義</strong>: `azure.yaml` で、サービス、インフラストラクチャ、フックを指定します。
- <strong>ローカル環境の選択</strong>: `.azure/config.json`.
- <strong>環境ごとの値</strong>: `.azure/<name>/.env`。管理対象は `azd env`。追加の設定は、その環境の `config.json`.
- <strong>フラグとプロセス変数</strong>: 特定のコマンドがサポートする設定のみを上書きします/プロバイダー。

任意の `azd env set` 値が自動的にインフラストラクチャのパラメーターやデプロイ済みアプリケーションの設定になるわけではありません。パラメーターファイル、サポート対象のサービス構成、またはフックで明示的に参照してください。

## グローバル構成

### グローバルな既定値の設定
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

### よく使われるグローバル設定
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

## 🏗️ プロジェクト構成

### azure.yamlの構造
azdプロジェクトの中心となるのが、 `azure.yaml` ファイルです。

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

これは **プロジェクト定義の例であり、**, 用意されたスターターではありません。実行する前に、参照されているソースディレクトリ、フックスクリプト、パッケージスクリプト、および対応する `infra/main.bicep`/`main.parameters.json` を作成してください。データベースはインフラストラクチャに定義します。 `postgres` は組み込みのサービスホストではありません。インフラストラクチャのパラメーターは `infra.parameters`.

### サービス構成のオプション

#### ホストの種類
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

#### 言語別のビルドフック

以下のサービス断片はフックの例です。各サービスの実際の `project` および `host`. `buildCommand` と組み合わせてください。 `startCommand` は汎用的なazdサービスプロパティではありません。アプリケーション、Dockerfile、またはホストのインフラストラクチャで起動を構成してください。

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

### 環境の作成
```bash
# Create a new environment
azd env new development

# Create with specific location
azd env new staging --location "westus2"

# Create from template
azd env new production --subscription "prod-sub-id" --location "eastus"
```

### 環境構成
環境の基本的な値は `.azure/<env-name>/.env`に保存します。これには `AZURE_ENV_NAME`, `AZURE_SUBSCRIPTION_ID`と `AZURE_LOCATION`が含まれます。追加の環境JSON設定には `azd env config get/set` を使用してください。以下のJSONは **概念上のアプリケーション状態を示すものであり、**, azdの構成スキーマではありません。azdのファイルにコピーしないでください。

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

### 環境変数

**平文で示すデモのみ.** 通常の `azd env set` 値は `.azure/<name>/.env` に書き込まれ、読み取りコマンドで表示されることがあります。例のAPIキーを実際の認証情報として使用しないでください。シークレットには `azd env set-secret` を使用し、実行時に明示的に接続してください。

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

### 環境テンプレート
プロジェクトのルートに、 <strong>シークレットを含まない手動管理の</strong> `.env.example` を作成して、一貫したセットアップを実現しましょう。azdは `env.template`:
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

### という名前のファイルを自動的に読み込みません。

チームでの環境共有 <strong>リポジトリに含めるものとローカルにとどめるもの</strong>. 複数人でプロジェクトを進める場合は、何を共有するか決める必要があります。azdは各環境を `.azure/` フォルダーに保存しますが、そのすべてをコミットすべきではありません。

**に含まれるもの `.azure/`:**

```
.azure/
├── config.json              # which env is currently selected (local)
└── <env-name>/
    ├── config.json          # additional environment settings
    └── .env                 # subscription, location, outputs; may contain secrets!
```

**gitignoreに含めるもの.** azdの既定の `.gitignore` では、すでに `.azure/`が除外されています。この設定は維持してください。 `.env` ファイルにはシークレットが含まれる可能性があり、リソースIDはプロビジョニングしたユーザーごとに異なるためです。チームメンバーはそれぞれローカルに <strong>独自の</strong> 環境を作成します。

```bash
# Every developer runs this once to get their own isolated environment
azd env new dev-alice
azd up
```

**環境の切り替え.** 複数の環境を管理する開発者は、コマンドを実行する前にアクティブな環境を選択します。

```bash
azd env list                 # see all local environments and which is default
azd env select staging       # make 'staging' the active environment
azd env get-values           # confirm you're pointed at the right one
```

**シークレットを含まない既定値をチームに提供する.** を `.env.example` の外にコミットします。新しいチームメンバーはそれをローカルのgitignore対象ファイルにコピーし、値を入力してから、 `.azure/` を使って明示的にインポートします。 `azd env set --file <local-file>`空のプレースホルダーで、動作中の環境を上書きしないでください。

**CI/CDの環境/パイプライン.** はローカルの `.azure/` フォルダーを読み取りません。代わりに、環境の値をパイプライン変数として渡します/シークレットとして設定すると、azdはプロセス環境から読み取ります。

```bash
# In CI, azd reads these from the environment, not from .azure/
export AZURE_ENV_NAME=production
export AZURE_LOCATION=eastus2
export AZURE_SUBSCRIPTION_ID="<sub-id>"
azd provision --no-prompt
azd deploy --no-prompt
```

> **経験則:** インフラストラクチャのコード (`infra/`, `azure.yaml`) はGitで共有し、環境の <em>状態とシークレット</em> (`.azure/`) は開発者ごと、パイプラインごとに管理します。 `azd pipeline config` がパイプライン変数を自動的に設定します。

## 🔐 認証構成

### Azure CLIとの連携
```bash
# Explicit opt-in; NOT the default
azd config set auth.useAzCliAuth true

# Login with specific tenant
az login --tenant "<tenant-id>"

# Set default subscription
az account set --subscription "<subscription-id>"
```

### サービスプリンシパル認証
CI/CD/パイプラインの場合：
```bash
# Set environment variables
export AZURE_CLIENT_ID="your-client-id"
export AZURE_CLIENT_SECRET="your-client-secret"
export AZURE_TENANT_ID="your-tenant-id"

# Authenticate azd explicitly (prefer pipeline federation over a long-lived secret)
azd auth login --client-id "$AZURE_CLIENT_ID" \
  --client-secret "$AZURE_CLIENT_SECRET" --tenant-id "$AZURE_TENANT_ID"
```

### マネージドID
Azureでホストされる環境の場合：
```bash
# Enable managed identity authentication
azd auth login --managed-identity
# Alternative: choose an identity assigned to the host by client ID
azd auth login --managed-identity --client-id "<managed-identity-client-id>"
```

## 🏗️ インフラストラクチャの構成

### Bicepパラメーター
インフラストラクチャのパラメーターは、 `infra/main.parameters.json`:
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

### Terraformの構成
Terraformプロジェクトでは、azdは `infra/main.tfvars.json`内のプレースホルダーを置換します。これらの名前は、宣言済みのTerraform入力変数と一致させる必要があります。
```json
{
  "environment_name": "${AZURE_ENV_NAME}",
  "location": "${AZURE_LOCATION}",
  "app_service_sku": "B1"
}
```

## 🚀 デプロイの構成

### ビルド構成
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

### Docker構成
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
パスはサービスプロジェクトからの相対パスです。Dockerfileでは、使用する `ARG` 値を宣言する必要があります。マルチステージビルドでは、デプロイ可能なステージを最後に置くか、カスタムのパッケージ化ワークフローを使用してください。 `docker.target` は、レビュー済みのスキーマでサポートされているプロパティではありません。

## 🔧 高度な構成

### カスタムリソース名
```yaml
# azure.yaml fragment: override resource-group discovery where appropriate
resourceGroup: rg-${AZURE_ENV_NAME}
```

Bicepまたは/Terraformで実際のリソース名を定義し、リソースグループの作成もこの設定に合わせてください。汎用的な `naming.storageAccount` や `naming.keyVault` 構成キーはありません。

### ネットワーク構成
```json
{
  "vnetAddressPrefix": { "value": "10.0.0.0/16" },
  "subnetAddressPrefix": { "value": "10.0.1.0/24" },
  "enablePrivateEndpoints": { "value": true }
}
```

以下の <strong>例示的なパラメーター項目を</strong> の下にある `infra/main.parameters.json` に組み込み、Bicepで対応するパラメーターを宣言して使用してください。 `parameters`これらの項目だけでは何も行われません。

### 監視構成
BicepまたはTerraformでApplication InsightsとLog Analyticsをプロビジョニングし、SDKでアプリケーションのテレメトリを構成してください。これらのリソースを作成する汎用的なトップレベルの/ブロックは `monitoring` にはありません。 `azure.yaml` については、 [監視インフラストラクチャ](../chapter-04-infrastructure/provisioning.md#-monitoring-and-observability).

## 🎯 環境固有の構成

### 開発環境
```bash
# .azure/development/.env
DEBUG=true
LOG_LEVEL=debug
ENABLE_HOT_RELOAD=true
MOCK_EXTERNAL_APIS=true
```

### ステージング環境
```bash
# .azure/staging/.env
DEBUG=false
LOG_LEVEL=info
ENABLE_MONITORING=true
USE_PRODUCTION_APIS=true
```

### 本番環境
```bash
# .azure/production/.env
DEBUG=false
LOG_LEVEL=error
ENABLE_MONITORING=true
ENABLE_SECURITY_HEADERS=true
```

## 🔍 構成の検証

### 構成の検証
```bash
# Inspect supported global settings and current project
azd config options
azd show

# Test environment variables
azd env get-values

# Validate infrastructure
azd provision --preview
```

### 構成スクリプト
検証スクリプトを次の場所に作成します： `scripts/`:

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

## 🎓 ベストプラクティス

### 1. 環境変数を使用する
```yaml
# Good: Use environment variables
database:
  connectionString: ${DATABASE_CONNECTION_STRING}

```

機密値をハードコードしない (別個の例示用構成であり、同じファイル内に2つ目の `database` キーを追加するものではありません):

```yaml
# Avoid: Hardcode sensitive values
database:
  connectionString: "Server=myserver;Database=mydb;User=myuser;Password=mypassword"
```

### 2. 構成ファイルを整理する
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

### 3. バージョン管理に関する考慮事項
```bash
# .gitignore
.azure/*/config.json         # Environment configs (contain resource IDs)
.azure/*/.env               # Environment variables (may contain secrets)
.env                        # Local environment file
```

### 4. 構成のドキュメント化
構成を次のファイルに記録します： `CONFIG.md`:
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

## 🎯 実践演習

### 演習1：複数環境の構成 (15分)

<strong>目標</strong>: 値の異なる3つのローカル環境を作成して構成します。初期化済みのプロジェクトから始め、同じ名前の環境がすでに存在する場合は、未使用の名前を使ってください。これらのアプリケーション固有の値は、テンプレートで使用されるまではテレメトリの/実行時設定を変更しません。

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

**成功基準:**
- [ ] 3つの環境が正常に作成されている
- [ ] 各環境に固有の構成が設定されている
- [ ] エラーなく環境を切り替えられる
- [ ] `azd env list` ですべての環境が表示される

### 演習2：Key Vaultシークレットの参照 (10～20分)

<strong>目標</strong>: 平文の値ではなく、Key Vaultへの参照を保存します。 **開始条件:** 初期化済みの環境、Azureへのサインイン、シークレットの作成権限があるKey Vaultへのアクセス/と、ダミーのシークレットを読み取る権限が必要です。Vaultの操作には料金が発生する場合があります。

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

**成功基準:**
- [ ] 対話型コマンドで、選択したVaultとシークレット参照が表示される
- [ ] ローカルの `.env` にダミーのシークレットではなく参照が含まれている
- [ ] 実行時IDの/RBACと使用設定も必要であることを説明できる

**よくある問題：:** 403エラーが発生した場合は、適切なVaultデータプレーンロールと、その設定が反映されるまでの時間が必要です。 `azd env set ... --secret` は有効なコマンドではありません。通常の `get-values`/`get-value` 出力はマスクされるとは限りません。トレーニング用の参照は `azd env unset TRAINING_API_KEY`で削除してください。ただし、Vault内のシークレットは削除されないため、作成した場合は別途クリーンアップが必要です。

## 次のステップ

- [最初のプロジェクト](../chapter-01-foundation/first-project.md) - 構成を実際に適用する
- [デプロイガイド](../chapter-04-infrastructure/deployment-guide.md) - デプロイで構成を活用する
- [リソースのプロビジョニング](../chapter-04-infrastructure/provisioning.md) - 本番環境に対応した構成

## 参考資料

- [azd構成リファレンス](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/reference)
- [azure.yamlスキーマ](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-schema)
- [環境変数](https://learn.microsoft.com/azure/developer/azure-developer-cli/manage-environment-variables)

---

**章のナビゲーション:**
- **📚 コースホーム**: [AZD 初心者向け](../../README.md)
- **📖 現在の章**: 第3章 - 構成と認証
- **⬅️ 前へ**: [最初のプロジェクト](../chapter-01-foundation/first-project.md)
- **➡️ 次の章**: [第4章: Infrastructure as Code](../chapter-04-infrastructure/deployment-guide.md)
- <strong>次のレッスン</strong>: [認証とセキュリティ](authsecurity.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->