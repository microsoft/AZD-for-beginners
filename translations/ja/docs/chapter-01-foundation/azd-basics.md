# AZDの基礎 - 中核概念と基本事項

**章のナビゲーション:**
- **📚 コースホーム**: [AZD初心者向け](../../README.md)
- **📖 現在の章**: 第1章 - 基礎とクイックスタート
- **⬅️ 前へ**: [コース概要](../../README.md#-chapter-1-foundation--quick-start)
- **➡️ 次へ**: [インストールとセットアップ](installation.md)
- **🚀 次の章**: [第2章：AIファースト開発](../chapter-02-ai-development/microsoft-foundry-integration.md)

## はじめに

> レビュー日： `azd 1.37.2` (2026年11月). Bashコマンドでは、置き換えが必要なプレースホルダーを引用符で囲んでいます。テンプレートのワークフローでは `.` を使って現在のディレクトリを初期化します。ディレクトリ引数を省略すると、テンプレートはサブディレクトリに初期化され、シェルの作業ディレクトリは変わりません。高度なコード例は説明用であり、完全なプロジェクトではありません。

このレッスンでは、Azure Developer CLI (azd)を紹介します。これは、ローカルでの開発からAzureへのデプロイまでを加速する強力なコマンドラインツールです。基本的な概念や主要機能を学び、azdがクラウドネイティブアプリケーションのデプロイをどのように簡素化するかを理解します。

## 学習目標

このレッスンを終えると、次のことができるようになります。
- Azure Developer CLIとは何か、その主な目的を理解する
- テンプレート、環境、サービスの基本概念を学ぶ
- テンプレート駆動開発やInfrastructure as Codeなどの主要機能を確認する
- azdのプロジェクト構造とワークフローを理解する
- 開発環境にazdをインストールして設定する準備をする

## 学習成果

このレッスンを修了すると、次のことができるようになります。
- 現代のクラウド開発ワークフローにおけるazdの役割を説明する
- azdプロジェクト構造の構成要素を特定する
- テンプレート、環境、サービスがどのように連携するかを説明する
- azdでInfrastructure as Codeを利用する利点を理解する
- さまざまなazdコマンドとその目的を認識する

## Azure Developer CLIとは (azd)?

Azure Developer CLI (azd) は、ローカルでの開発からAzureへのデプロイまでを加速するために設計されたコマンドラインツールです。Azure上でクラウドネイティブアプリケーションを構築、デプロイ、管理するプロセスを簡素化します。

### azdでデプロイできるもの

azdは幅広いワークロードに対応しており、その対象は広がり続けています。現在、azdでは次のものをデプロイできます。

| ワークロードの種類 | 例 | 同じワークフロー？ |
|---------------|----------|----------------|
| <strong>従来型アプリケーション</strong> | Webアプリ、REST API、静的サイト | ✅ `azd up` |
| <strong>サービスとマイクロサービス</strong> | Container Apps、Function Apps、複数サービスのバックエンド | ✅ `azd up` |
| **AI搭載アプリケーション** | Microsoft Foundry Modelsを使ったチャットアプリ、AI Searchを使ったRAGソリューション | ✅ `azd up` |
| <strong>インテリジェントエージェント</strong> | Foundryでホストされるエージェント、マルチエージェントのオーケストレーション | ✅ `azd up` |

重要なのは、 **何をデプロイする場合でも、azdのライフサイクルは変わらない**. という点です。シンプルなWebサイトでも高度なAIエージェントでも、プロジェクトを初期化し、インフラストラクチャをプロビジョニングし、コードをデプロイし、アプリを監視して、最後にリソースをクリーンアップします。

これは意図的な設計です。azdはAI機能を、アプリケーションが利用できる別種のサービスとして扱い、根本的に異なるものとは見なしません。Microsoft Foundry Modelsをバックエンドとするチャットエンドポイントも、azdの観点では設定してデプロイするもう一つのサービスにすぎません。

### 🎯 AZDを使う理由：実際の比較

データベースを備えたシンプルなWebアプリのデプロイを比較してみましょう。

#### ❌ AZDなし：Azureへの手動デプロイ (30分以上)

**実行可能なアプリケーションのひな型ではなく、説明用のBash比較例です.** 既存のアプリケーションコード、一意なリソース名、Azure CLIの認証、および必要なCLI拡張機能があることを前提としています。エンドツーエンドでサポートされる手順には、以下のテンプレート演習を使用してください。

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

**問題点:**
- ❌ 順番どおりに覚えて実行するコマンドが15個以上
- ❌ 手作業で30～45分
- ❌ ミスをしやすい (誤字、パラメーターの間違い)
- ❌ 資格情報を明示的に扱う必要があり、デバッグログやシェルトレースで漏えいする可能性がある
- ❌ 失敗時に自動でロールバックされない
- ❌ チームメンバーが同じ手順を再現しにくい
- ❌ 毎回手順が異なる (再現性がない)

#### ✅ AZDあり：自動デプロイ (5つのコマンド、10～15分)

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

**メリット:**
- ✅ **5つのコマンド** 手動の15以上の手順と比較
- ✅ **10～15分** 合計時間 (大半はAzureの処理待ち)
- ✅ <strong>手作業によるミスを削減</strong> - 一貫性のあるテンプレート駆動のワークフロー
- ✅ <strong>シークレットを安全に扱う</strong> - 多くのテンプレートはAzureで管理されるシークレットストレージを利用
- ✅ <strong>デプロイを再現可能</strong> - 毎回同じワークフロー
- ✅ **再利用可能なInfrastructure as Code定義** - クォータ、リージョンの利用可否、テンプレートのバージョンに左右されます
- ✅ <strong>チームですぐに利用可能</strong> - 誰でも同じコマンドでデプロイ可能
- ✅ **Infrastructure as Code** - バージョン管理されたBicepテンプレート
- ✅ <strong>テンプレートで定義された監視</strong> - テンプレートに含まれる場合はApplication Insightsを利用

### 所要時間と信頼性

上記の時間は推定値であり、ベンチマークではありません。azdは連携させる必要があるコマンドを減らしますが、デプロイ時間を保証したり、エラーをなくしたり、アプリケーションや/データベースの自動ロールバックを提供したりするものではありません。動作するバージョンはソース管理に保存し、復旧手順をテストしてください。

## 基本概念

### テンプレート
テンプレートはazdの基盤です。次のものが含まれます。
- <strong>アプリケーションコード</strong> - ソースコードと依存関係
- <strong>インフラストラクチャ定義</strong> - BicepまたはTerraformで定義されたAzureリソース
- <strong>構成ファイル</strong> - 設定と環境変数
- <strong>デプロイスクリプト</strong> - デプロイワークフローの自動化

### 環境
環境は、異なるデプロイ先を表します。
- <strong>開発</strong> - テストと開発用
- <strong>ステージング</strong> - 本番前の環境
- <strong>本番</strong> - 稼働中の本番環境

各環境は、次のものを個別に保持します。
- 環境名と値。リソースの分離はインフラストラクチャテンプレートによって異なります
- 構成設定
- デプロイ状態

### サービス
azdのサービスは、 `azure.yaml` デプロイ可能なアプリケーションコンポーネントを表します。
- <strong>フロントエンド</strong> - Webアプリケーション、SPA
- <strong>バックエンド</strong> - API、マイクロサービス

データベースとストレージは通常、インフラストラクチャリソースとしてプロビジョニングします。 `host: postgres`.

## 主な機能

### 1. テンプレート駆動開発
```bash
# Browse available templates
azd template list

# Initialize from a template
azd init --template "<template-name>" .
```

### 2. Infrastructure as Code
- **Bicep** - Azureのドメイン固有言語
- **Terraform** - マルチクラウド対応のインフラストラクチャツール
- BicepはARMテンプレートにコンパイルされます。生のARM JSONは組み込み機能として別途用意されているわけではありません `infra.provider`.

### 3. 統合ワークフロー
```bash
# Complete deployment workflow
azd up            # Provision + Deploy this is hands off for first time setup

# 🧪 NEW: Preview infrastructure changes before deployment (SAFE)
azd provision --preview    # Simulate infrastructure deployment without making changes

azd provision     # Create Azure resources if you update the infrastructure use this
azd deploy        # Deploy application code or redeploy application code once update
azd down          # Clean up resources
```

#### 🛡️ プレビューで安全にインフラストラクチャを計画
この `azd provision --preview` コマンドは、安全なデプロイを大きく変えるものです。
- <strong>ドライラン分析</strong> - 作成、変更、削除されるものを表示
- <strong>インフラストラクチャを適用しない</strong> - プロバイダーの変更内容を確認します。フックは副作用のあるコマンドを実行できるため、まずプロジェクトのフックを確認してください
- <strong>チームでの共同作業</strong> - デプロイ前にプレビュー結果を共有
- <strong>コスト計画の参考情報</strong> - 提案されたSKUを確認し、Azure料金計算ツールで価格を調べます。プレビューでは料金は計算されません

```bash
# Example preview workflow
azd provision --preview           # See what will change
# Review the output, discuss with team
azd provision                     # Apply changes with confidence
```

### 📊 図：AZD開発ワークフロー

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

**ワークフローの説明:**
1. <strong>初期化</strong> - テンプレートまたは新規プロジェクトから開始
2. <strong>認証</strong> - Azureで認証
3. <strong>環境</strong> - 分離されたデプロイ環境を作成
4. <strong>プレビュー</strong> - 🆕 インフラストラクチャの変更は必ず最初にプレビュー (安全な実践方法)
5. <strong>プロビジョニング</strong> - Azureリソースを作成/更新
6. <strong>デプロイ</strong> - アプリケーションコードをプッシュ
7. <strong>監視</strong> - アプリケーションのパフォーマンスを確認
8. <strong>反復</strong> - 変更を加えてコードを再デプロイ
9. <strong>クリーンアップ</strong> - 不要になったリソースを削除

### 4. 環境管理
```bash
# Create and manage environments
azd env new "<environment-name>"
azd env select "<environment-name>"
azd env list
```

### 5. 拡張機能とAIコマンド

azdは拡張機能システムを使って、コアCLIの機能を拡張します。これはAIワークロードで特に役立ちます。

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

**エージェントのライフサイクル全体.** GA `microsoft.foundry` バンドルには `azure.ai.agents` と、その他6つのコア拡張機能が含まれます。評価には `azure.ai.evaluations` を別途インストールしてください。このワークフローでは `azd >= 1.37.0` を使用します。最初からすべてをそろえる必要はありません。

| 段階 | コマンド | 機能 |
|-------|---------|--------------|
| <strong>ひな型作成</strong> | `azd ai agent init --template <path-to-azure.yaml>` | 最新のエージェントプロジェクトテンプレートを採用 |
| <strong>ローカルで実行</strong> | `azd ai agent run`を実行してから、 `azd ai agent invoke --local "Test prompt"` を別のターミナルで実行 | Agent Inspectorでローカルの動作を確認。モデル呼び出しには引き続きAzureを使用 |
| <strong>デプロイ</strong> | `azd deploy` | コードモードのホスト型エージェントでは、ソースをアップロードしてFoundry上でリモートビルド |
| <strong>テスト</strong> | `azd ai agent invoke` | エージェントを呼び出し、応答時間を確認 |
| <strong>測定</strong> | `azd ai eval init`, `generate`, `run start` | 別の拡張機能を使って評価を構成、デプロイ、実行 |
| <strong>改善</strong> | `azd ai agent optimize --eval <evaluation-name> --optimize-model <optimizer-deployment>` | 互換性のある評価を再利用してエージェントを最適化 |
| <strong>確認</strong> | `azd ai agent endpoint show` | 稼働中のエンドポイント構成を表示 |
| <strong>クリーンアップ</strong> | `azd ai agent delete` | ホスト型エージェントとそのすべてのバージョンを削除 |

> まず [GAホスト型エージェントのチュートリアル](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)を参照してください。前提条件、プロビジョニング、安全なクリーンアップについて説明しています。拡張機能の詳細については、 [AZD AI CLIコマンド](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) のリファレンスを参照してください。

## 📁 プロジェクト構造

一般的なazdプロジェクトの構造：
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

## 🔧 構成ファイル

### azure.yaml
プロジェクトのメイン構成ファイル：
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
既定の環境を選択するプロジェクトローカルの設定 (説明用。azdによって管理されます):
```json
{
  "defaultEnvironment": "dev"
}
```

## 🎪 実践演習で学ぶ一般的なワークフロー

> **💡 学習のヒント:** AZDのスキルを段階的に身につけるため、これらの演習を順番に進めてください。

### 🎯 演習1：最初のプロジェクトを初期化する

**目標:** AZDプロジェクトを作成し、その構造を確認する

**手順:**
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

**✅ 成功条件:** azure.yaml、infra/、src/ ディレクトリがある

---

### 🎯 演習2：Azureにデプロイする

**目標:** エンドツーエンドのデプロイを完了する

**手順:**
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

**所要時間の目安:** 10～15分  
**✅ 成功条件:** アプリケーションURLがブラウザーで開く

---

### 🎯 演習3：複数の環境

**目標:** 開発環境とステージング環境にデプロイする

**手順:**
```bash
# Already have dev, create staging
azd env new staging
azd env set AZURE_LOCATION westus2
azd up

# Switch between them
azd env list
azd env select dev
```

**✅ 成功条件:** Azure Portalに2つの別個のリソースグループがある

**クリーンアップ:** 演習3では、課金対象となるデプロイがもう1つ作成されます。完了したら両方を削除してください。

```bash
azd down --environment dev
azd down --environment staging
```

---

### 🛡️ 破壊的なクリーンアップ： `azd down --force --purge`

選択した環境のAzureリソースを意図的に削除する場合：

```bash
azd down --force --purge
```

**実行内容:**
- `--force`：確認プロンプトを表示しない
- `--purge`：サポート対象の論理削除リソースも完全に削除する (たとえばKey Vaultなど。)パージ保護で許可される場合に限ります。また、ローカルの `.azure/` ディレクトリは削除されません。

**使用するタイミング:** 使い捨ての環境で作業を終えたときに使用します。認証、クォータ、構成のエラーに対する最初の対応として、破壊的なクリーンアップを行わないでください。

---

## 🎪 元のワークフローのリファレンス

### 新しいプロジェクトを開始する
```bash
# Method 1: Use existing template
azd init --template todo-nodejs-mongo .

# Method 2: Start from scratch
azd init

# Method 3: Use current directory
azd init .
```

### 開発サイクル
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

## の説明 `azd down --force --purge`
この `azd down --force --purge` コマンドを使うと、azd環境と関連するすべてのリソースを完全に削除できます。各フラグの機能は次のとおりです。
```
--force
```
- 確認プロンプトを省略します。
- 手動入力が難しい自動化やスクリプトで役立ちます。
- 権限、パージ保護、削除の失敗を回避するものではありません。

```
--purge
```
サポート対象の論理削除されたAzureリソースを、追加の確認なしで完全に削除します。パージ保護と権限は引き続き適用されます。これは <strong>削除しません</strong> 。ローカル環境や `.azure/` フォルダーを


### 両方使う理由
選択した環境のAzureリソースと復旧可能なリソースを削除する意図がある場合に限り、両方を使用してください。これは破壊的なクリーンアップであり、一般的な修復やローカル状態のリセットではありません。

Azureポータルでリソースを手動削除した後や、テンプレート、環境、リソースグループの命名規則を切り替える際に特に役立ちます。


### 複数の環境を管理する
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

## 🔐 認証と資格情報

デプロイの認証 (`azd auth login`) とアプリケーションSDKの認証を区別してください (`DefaultAzureCredential`)。これらは別のものです。azdは既定ではAzure CLIの資格情報を使用しません。

### Azure CLI認証 (`az login`)

次を実行して `azd auth login` azdの認証を行います。以下のAzure CLIコマンドは任意であり、 `az` コマンドを別途認証するものです。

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

### 認証の流れ
1. <strong>対話型ログイン</strong>: 認証のために既定のブラウザーを開く
2. <strong>デバイスコードフロー</strong>: ブラウザーにアクセスできない環境向け
3. <strong>サービスプリンシパル</strong>: 自動化およびCI/CDのシナリオ向け
4. **マネージドID**: Azureでホストされるアプリケーション向け

### DefaultAzureCredentialチェーン

`DefaultAzureCredential` は、複数の資格情報ソースを特定の順序で自動的に試すことで、認証を簡素化する資格情報の種類です。

#### アプリケーションSDKの資格情報チェーン

実際のチェーンは、Azure Identity SDKの言語、バージョン、インストール済みプラグイン、オプションによって異なります。この図は概念図であり、固定されたazdの認証手順ではありません。最近のSDKにはAzure Developer CLIの資格情報も含まれる場合があります。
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

#### 1. 環境変数
```bash
# Set environment variables for service principal
export AZURE_CLIENT_ID="<app-id>"
export AZURE_CLIENT_SECRET="<password>"
export AZURE_TENANT_ID="<tenant-id>"
```

#### 2. ワークロードID (Kubernetes/GitHub Actions)
次の環境で自動的に使用されます。
- Azure Kubernetes Service (AKS) でワークロードIDを使用する場合
- OIDCフェデレーションを使用するGitHub Actions
- その他のフェデレーションIDシナリオ

#### 3. マネージドID
次のようなAzureリソース向けです。
- 仮想マシン
- App Service
- Azure Functions
- Container Instances

```bash
# Inspect a deployed Container App's configured identity (requires az login)
az containerapp show --name "<app-name>" --resource-group "<rg-name>" --query identity
```

#### 4. 開発者ツールとの統合
- **Visual Studio**: サインイン済みアカウントを自動的に使用
- **VS Code**: サポートはSDKと、対応するブローカー/プラグインの設定によって異なります
- **Azure CLI**: 次の `az login` の資格情報を使用 (ローカル開発で最も一般的)

### AZDの認証設定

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

### 認証のベストプラクティス

#### ローカル開発の場合
```bash
# 1. Log in to azd
azd auth login

# 2. Select the subscription for this initialized environment
azd env set AZURE_SUBSCRIPTION_ID "<subscription-id>"

# 3. Check azd sign-in details (read the status message)
azd auth login --check-status
```

#### CI/CDパイプラインの場合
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

#### 運用環境の場合
- Azureリソース上で実行する場合は **マネージドID** を使用する
- 自動化シナリオでは <strong>サービスプリンシパル</strong> を使用する
- コードや構成ファイルに資格情報を保存しない
- 機密性の高い構成情報には **Azure Key Vault** を使用する

### よくある認証の問題と解決策

#### 問題：「サブスクリプションが見つかりません」
```bash
# Solution: Set default subscription
az account list --output table
az account set --subscription "<subscription-id>"
azd env set AZURE_SUBSCRIPTION_ID "<subscription-id>"
```

#### 問題：「アクセス許可が不足しています」
```bash
# Solution: Check and assign required roles
az role assignment list --assignee $(az account show --query user.name --output tsv)

# Common required roles:
# - Contributor (for resource management)
# - User Access Administrator (for role assignments)
```

#### 問題：「トークンの有効期限が切れています」
```bash
# Solution: Re-authenticate
az logout
az login
azd auth logout
azd auth login
```

### さまざまなシナリオでの認証

#### ローカル開発
```bash
# Personal development account
az login
azd auth login
```

#### チーム開発
```bash
# Use specific tenant for organization
az login --tenant contoso.onmicrosoft.com
azd auth login --tenant-id "<tenant-id>"
```

#### マルチテナントのシナリオ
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

### セキュリティ上の考慮事項

1. <strong>資格情報の保存</strong>: 資格情報をソースコードに保存しない
2. <strong>スコープの制限</strong>: サービスプリンシパルには最小権限の原則を適用する
3. <strong>トークンのローテーション</strong>: サービスプリンシパルのシークレットを定期的にローテーションする
4. <strong>監査証跡</strong>: 認証とデプロイのアクティビティを監視する
5. <strong>ネットワークセキュリティ</strong>: 可能な場合はプライベートエンドポイントを使用する

### 認証のトラブルシューティング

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

## コマンドの探索

### コマンドの探索
```bash
azd template list              # Browse templates
azd template list --help       # Template discovery options
azd init --help               # Initialization options
```

### プロジェクト管理
```bash
azd show                     # Project overview
azd env list                # Available environments and selected default
azd config show            # Configuration settings
```

### 監視
```bash
azd monitor                  # Open Azure portal monitoring
azd monitor --logs           # View application logs
azd monitor --live           # View live metrics
azd pipeline config          # Set up CI/CD
```

## ベストプラクティス

### 1. わかりやすい名前を使用する
```bash
# Good
azd env new production-east
azd init --template todo-nodejs-mongo .

# Avoid
azd env new env1
azd init --template template1 .
```

### 2. テンプレートを活用する
- 既存のテンプレートから始める
- ニーズに合わせてカスタマイズする
- 組織で再利用できるテンプレートを作成する

### 3. 環境の分離
- 開発/ステージング/本番にはそれぞれ別の環境を使用する
- ローカルマシンから本番環境に直接デプロイしない
- 本番環境へのデプロイにはCI/CDパイプラインを使用する

### 4. 構成管理
- シークレットにはマネージドIDとKey Vaultを使用する。通常の `azd env set` 値はローカルに平文で保存される
- 構成をバージョン管理する
- 環境固有の設定を文書化する

## 学習の進め方

### 初級 (第1〜2週)
1. azdをインストールして認証する
2. シンプルなテンプレートをデプロイする
3. プロジェクト構造を理解する
4. 基本的なコマンドを学ぶ (up、down、deploy)

### 中級 (第3〜4週)
1. テンプレートをカスタマイズする
2. 複数の環境を管理する
3. インフラストラクチャコードを理解する
4. CI/CDパイプラインを設定する

### 上級 (第5週以降)
1. カスタムテンプレートを作成する
2. 高度なインフラストラクチャパターン
3. 複数リージョンへのデプロイ
4. エンタープライズグレードの構成

## 次のステップ

**📖 第1章の学習を続ける:**
- [インストールとセットアップ](installation.md) — azdをインストールして構成する
- [最初のプロジェクト](first-project.md) — ハンズオンチュートリアルを完了する
- [構成ガイド](../chapter-03-configuration/configuration.md) — 高度な構成オプション

**🎯 次の章に進む準備はできましたか?**
- [第2章：AIファースト開発](../chapter-02-ai-development/microsoft-foundry-integration.md) — AIアプリケーションの構築を始める

## その他のリソース

- [Azure Developer CLIの概要](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [テンプレートギャラリー](https://azure.github.io/awesome-azd/)
- [コミュニティサンプル](https://github.com/Azure-Samples)

---

## 🙋 よくある質問

### 一般的な質問

**Q: AZDとAzure CLIの違いは何ですか?**

A: Azure CLI (`az`) は個々のAzureリソースを管理するためのものです。AZD (`azd`) はアプリケーション全体を管理するためのものです。

```bash
# Azure CLI - Low-level resource management
az webapp create --name myapp --resource-group rg
az sql server create --name myserver --resource-group rg
# ...many more commands needed

# AZD - Application-level management
azd up  # Deploys entire app with all resources
```

**次のように考えてください:**
- `az` ＝個々のレゴブロックを操作する
- `azd` ＝完成したレゴセットを扱う

---

**Q: AZDを使うにはBicepやTerraformを知っている必要がありますか?**

A: いいえ! テンプレートから始めましょう。
```bash
# Use existing template - no IaC knowledge needed
azd init --template todo-nodejs-mongo .
azd up
```

インフラストラクチャをカスタマイズするために、後からBicepを学ぶことができます。テンプレートには、学習に役立つ動作する例が用意されています。

---

**Q: AZDテンプレートの実行にはどのくらいの費用がかかりますか?**

A: 費用はリージョン、SKU、稼働時間、データベースモード、モデルの使用量によって異なります。開発環境はアイドル状態でも月額料金が高額になることがあります。一律に $50〜150の範囲に収まるとは考えないでください。

```bash
# Preview resource changes (not prices)
azd provision --preview

# Always cleanup when not using
azd down --force --purge  # Removes all resources
```

**ヒント:** 利用可能な場合は無料レベルを使用しましょう。
- App Service: F1 (無料) レベル
- Azure OpenAI: 一般に保証された月間無料トークン枠はありません。現在のモデルとオファーの料金を確認してください
- Cosmos DB: 対象となるプロビジョニング済みスループットアカウントは無料レベルを選択できます。サーバーレステンプレートが自動的に対象になるわけではありません

---

**Q: 既存のAzureリソースでAZDを使用できますか?**

A: はい。ただし、新規に始める方が簡単です。AZDはライフサイクル全体を管理する場合に最も効果を発揮します。既存のリソースについては次のとおりです。

```bash
# Option 1: Import existing resources (advanced)
azd init
# Then modify infra/ to reference existing resources

# Option 2: Start fresh (recommended)
azd init --template "<verified-template-name>" .
azd up  # Creates new environment
```

---

**Q: プロジェクトをチームメンバーと共有するにはどうすればよいですか?**

A: AZDプロジェクトをGitにコミットします (.azureフォルダーは含めないでください):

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

全員が同じテンプレートから同一のインフラストラクチャを取得できます。

---

### トラブルシューティングに関する質問

**Q: 「azd up」が途中で失敗しました。どうすればよいですか?**

A: エラーを確認して修正し、再試行してください。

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

**最も一般的な問題:** 誤ったAzureサブスクリプションが選択されている
```bash
az account list --output table
az account set --subscription "<correct-subscription>"
azd env set AZURE_SUBSCRIPTION_ID "<correct-subscription-id>"
```

---

**Q: 再プロビジョニングせずにコードの変更だけをデプロイするにはどうすればよいですか?**

A: 使用するコマンドは `azd deploy` であり、次のコマンドではありません。 `azd up`:

```bash
azd up          # First time: provision + deploy (slow)

# Make code changes...

azd deploy      # Subsequent times: deploy only (fast)
```

所要時間の比較：
- `azd up`: 10〜15分 (インフラストラクチャをプロビジョニング)
- `azd deploy`: 2〜5分 (コードのみ)

---

**Q: インフラストラクチャテンプレートをカスタマイズできますか?**

A: はい! 次の場所にあるBicepファイルを編集します。 `infra/`:

```bash
# After azd init
cd infra/
code main.bicep  # Edit in VS Code

# Preview changes
azd provision --preview

# Apply changes
azd provision
```

**ヒント:** 小さな変更から始めましょう。まずSKUを変更します。
```bicep
// infra/main.bicep
sku: {
  name: 'B1'  // Change to 'P1V2' for production
}
```

---

**Q: AZDが作成したものをすべて削除するにはどうすればよいですか?**

A: 1つのコマンドですべてのリソースを削除できます。

```bash
azd down --force --purge

# This deletes:
# - Azure resources/resource groups discovered for the selected environment
# - Supported soft-deleted resources, if purge protection allows
# Local .azure files remain; shared/external resources may remain too.
```

**次の場合は必ず実行してください:**
- テンプレートのテストが終了した場合
- 別のプロジェクトに切り替える場合
- 最初からやり直したい場合

**費用の確認:** Azureで削除を確認し、残存するリソース/共有リソースを確認してください。すでに発生した料金は引き続き請求されます。

---

**Q: Azure Portalで誤ってリソースを削除した場合はどうなりますか?**

A: AZDの状態が実際の状態と一致しなくなることがあります。いったんすべてを初期化する方法は次のとおりです。

```bash
# 1. Delete remaining resources only if that is your intent
azd down --force --purge

# 2. Start fresh
azd up

# Alternative: Let AZD detect and fix
azd provision  # Will create missing resources
```

---

### 高度な質問

**Q: AZDをCI/CDパイプラインで使用できますか?**

A: はい! GitHub Actionsの例です。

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

**Q: シークレットや機密データはどのように扱えばよいですか?**

A: Key Vaultを明示的に使用してください。 `azd env set` は通常の値をローカル環境ファイルに書き込みます。コンテナーの作成、ロールの割り当て、アプリケーションへのシークレットの注入は自動的には行いません。

```bash
# Interactive: create/select a Key Vault secret and save its reference
azd env set-secret DATABASE_PASSWORD
```

コンテナーに対する適切なアクセス許可が必要です。インフラストラクチャ/アプリケーションで、シークレットをその利用先に接続し、実行時IDにアクセス権を付与する必要があります。解決済みのシークレット値をログに出力しないでください。

**絶対にコミットしないもの:**
- `.azure/` フォルダー (環境データを含む)
- `.env` ファイル (ローカルのシークレット)
- 接続文字列

---

**Q: 複数のリージョンにデプロイできますか?**

A: はい。リージョンごとに環境を作成します。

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

真のマルチリージョンアプリの場合は、Bicepテンプレートをカスタマイズして複数のリージョンに同時にデプロイします。

---

**Q: 行き詰まった場合、どこで助けを求められますか?**

1. **AZDドキュメント:** https://learn.microsoft.com/azure/developer/azure-developer-cli/
2. **GitHub Issues:** https://github.com/Azure/azure-dev/issues
3. **Discord:** [Azure Discord](https://discord.gg/microsoft-azure) - #azure-developer-cliチャンネル
4. **Stack Overflow:** タグ `azure-developer-cli`
5. **このコース:** [トラブルシューティングガイド](../chapter-07-troubleshooting/common-issues.md)

**ヒント:** 質問する前に次を実行してください。
```bash
azd show       # Shows current state
azd version    # Shows your version
```
この情報を質問に含めると、より迅速にサポートを受けられます。

---

## 🎓 次は何をしますか

これでAZDの基礎を理解できました。進む道を選びましょう。

### 🎯 初心者の方：
1. **次へ:** [インストールとセットアップ](installation.md) — マシンにAZDをインストールする
2. **その後:** [最初のプロジェクト](first-project.md) — 最初のアプリをデプロイする
3. **練習:** このレッスンの3つの演習をすべて完了する

### 🚀 AI開発者の方：
1. **移動先:** [第2章：AIファースト開発](../chapter-02-ai-development/microsoft-foundry-integration.md)
2. **デプロイ:** 空のプロジェクトディレクトリで、次のコマンドから始める `azd init --template get-started-with-ai-chat .`
3. **学習:** デプロイしながら構築する

### 🏗️ 経験豊富な開発者の方：
1. **確認:** [構成ガイド](../chapter-03-configuration/configuration.md) — 高度な設定
2. **探索:** [Infrastructure as Code](../chapter-04-infrastructure/provisioning.md) — Bicepの詳細解説
3. **構築:** ご自身の技術スタック用にカスタムテンプレートを作成する

---

**章のナビゲーション:**
- **📚 コースホーム**: [初心者向けAZD](../../README.md)
- **📖 現在の章**: 第1章：基礎とクイックスタート  
- **⬅前へ**: [コース概要](../../README.md#-chapter-1-foundation--quick-start)
- **➡次へ**: [インストールとセットアップ](installation.md)
- **🚀 次の章**: [第2章：AIファースト開発](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->