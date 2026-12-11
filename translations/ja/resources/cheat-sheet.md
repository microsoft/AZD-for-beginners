# コマンドチートシート — AZDの必須コマンド

<strong>全章クイックリファレンス</strong>
- **📚 コースホーム**: [AZD入門](../README.md)
- **📖 クイックスタート**: [第1章：基礎とクイックスタート](../README.md#-chapter-1-foundation--quick-start)
- **🤖 AIコマンド**: [第2章：AIファースト開発](../README.md#-chapter-2-ai-first-development-recommended-for-ai-developers)
- **🔧 上級編**: [第4章：Infrastructure as Code](../README.md#️-chapter-4-infrastructure-as-code--deployment)

## はじめに

この包括的なチートシートでは、Azure Developer CLIのよく使われるコマンドをカテゴリ別に整理し、実践的な例とともにすぐに参照できます。開発中の確認、トラブルシューティング、azdプロジェクトの日常的な運用に役立ちます。

## 学習目標

このチートシートを使うと、次のことができるようになります。
- Azure Developer CLIの必須コマンドと構文をすぐに確認する
- 機能カテゴリや用途ごとのコマンド構成を理解する
- 一般的な開発やデプロイのシナリオで使える実践例を参照する
- 問題をすばやく解決するためのトラブルシューティングコマンドにアクセスする
- 高度な構成やカスタマイズのオプションを効率よく見つける
- 環境管理やマルチ環境ワークフローのコマンドを確認する

## 学習成果

このチートシートを定期的に参照することで、次のことができるようになります。
- 完全なドキュメントを参照せずに、自信を持ってazdコマンドを実行する
- 適切な診断コマンドを使って、よくある問題をすばやく解決する
- 複数の環境やデプロイシナリオを効率よく管理する
- 必要に応じてazdの高度な機能や構成オプションを適用する
- 体系的なコマンド手順でデプロイの問題をトラブルシューティングする
- azdのショートカットやオプションを効果的に使ってワークフローを最適化する

## 開始時に使うコマンド

### 認証
```bash
# Login to Azure via AZD
azd auth login

# Optional: login separately for exercises or hooks that run Azure CLI
az login

# Check Azure CLI's current account (not AZD's login)
az account show

# Set default subscription
az account set --subscription "your-subscription-id"
azd config set defaults.subscription "your-subscription-id"

# Logout from AZD
azd auth logout

# Logout from Azure CLI
az logout
```

### プロジェクトの初期化
```bash
# Browse available templates
azd template list

# Initialize from a template in the current empty directory (alternatives)
azd init --template todo-nodejs-mongo .
azd init --template <template-name> .

# Initialize in current directory
azd init .

# Initialize with custom name
azd init --template todo-nodejs-mongo my-awesome-app
cd my-awesome-app
```

## 主要なデプロイコマンド

### デプロイの一連の手順
```bash
# Deploy everything (provision + deploy)
azd up

# Deploy with confirmation prompts disabled
azd up --no-prompt

# Deploy to specific environment
azd up --environment production

# Persist the region before deployment
azd env set AZURE_LOCATION westus2
azd up
```

### インフラストラクチャのみ
```bash
# Provision Azure resources
azd provision

# 🧪 Preview infrastructure changes
azd provision --preview
# Uses provider-specific planning (Bicep what-if / Terraform plan)
# It can require Azure reads and can run configured lifecycle hooks
```

### アプリケーションのみ
```bash
# Deploy application code
azd deploy

# Deploy specific service
azd deploy web
azd deploy api

# Deploy all services
azd deploy --all
```

### ビルドとパッケージ化
```bash
# Restore (download) application dependencies
azd restore

# Restore a specific service
azd restore api

# Build a deployable artifact without deploying
azd package

# Build specific service
azd package api
```

> **`azd restore`** アプリの依存関係をダウンロードします (npm、pip、NuGet、Mavenなど)。これは次の処理中に自動的に実行されます `azd package` および `azd deploy`のため、通常は直接呼び出す必要はありません。依存関係を事前に取得するには手動で実行します (たとえば、CIキャッシュを準備したり、その後オフラインで作業したりする場合です).

> **`azd package`** アプリケーションサービスをデプロイせずに、デプロイ可能な成果物を準備します。動作は言語やホストによって異なります。コンテナのパッケージ化ではAzureのリモートビルドを使用してイメージをレジストリに公開する場合があるため、必ずしもオフラインで実行できるとは限らず、Azureへの書き込みが発生しないとも限りません。 `azd deploy` 自動的にパッケージ化できます。成果物やビルド確認が必要な場合は、別途パッケージ化の手順を使用してください。


## 🌍 環境管理

### 環境の操作
```bash
# List all environments
azd env list

# Create new environment
azd env new development
azd env new staging --location westus2

# Select environment
azd env select production

# Show available environments
azd env list

# Refresh environment state
azd env refresh
```

### 環境変数
```bash
# Set environment variable
azd env set LOG_LEVEL info
azd env set DEBUG true

# Get environment variable
azd env get-value LOG_LEVEL

# List all environment variables
azd env get-values

# Remove environment variable (beta in AZD 1.37.0+)
azd env unset DEBUG
```

環境ファイルは平文です。 `azd env set` シークレットの保存先として扱わないでください。必要に応じて、Key Vault参照またはマネージドIDを使用してください。

## ⚙️ 構成コマンド

### グローバル構成
```bash
# List all configuration
azd config show

# Set global defaults
azd config set defaults.location eastus2
azd config set defaults.subscription "sub-id"

# Remove configuration
azd config unset defaults.location

# Reset all configuration
azd config reset
```

### プロジェクト構成
```bash
# Inspect user configuration (this is not azure.yaml validation)
azd config show

# Show project information
azd show

# Get service endpoints
azd show --output json
```

## 📊 監視と診断

### 監視ダッシュボード
```bash
# Open Azure portal monitoring dashboard
azd monitor

# Open Application Insights live metrics
azd monitor --live

# Open Application Insights logs blade
azd monitor --logs

# Open Application Insights overview
azd monitor --overview
```

Application Insightsはテンプレートで構成する必要があります。AZDのLive Metricsオプションは現在、Pythonアプリケーションではサポートされていません。代わりに概要、ログ、またはサンプルで説明されているトレース手順を使用してください。

### コンテナログの表示
```bash
# View logs via Azure CLI (for Container Apps)
az containerapp logs show --name <app-name> --resource-group <rg-name>

# Follow logs in real-time
az containerapp logs show --name <app-name> --resource-group <rg-name> --follow

# View logs from Azure Portal
azd monitor --logs
```

### Log Analyticsクエリ
```bash
# Access Log Analytics via Azure Portal
azd monitor --logs

# Query logs using Azure CLI
az monitor log-analytics query \
  --workspace <workspace-id> \
  --analytics-query "AppTraces | where TimeGenerated > ago(1h)"
```

## 🛠️ メンテナンスコマンド

### クリーンアップ
```bash
# Remove all Azure resources
azd down

# Force delete without confirmation
azd down --force

# Purge soft-deleted resources
azd down --purge

# Complete cleanup
azd down --force --purge
```

### 更新
```bash
# Check for azd updates
azd version

# Get current version
azd version

# View current configuration
azd config show
```

## 🔧 高度なコマンド

### パイプラインとCI/CD
```bash
# Configure GitHub Actions
azd pipeline config

# Configure Azure DevOps
azd pipeline config --provider azdo

# Inspect supported pipeline configuration options
azd pipeline config --help
```

### インフラストラクチャの管理
```bash
# Generate infrastructure templates
azd infra generate

# 🧪 Infrastructure Preview & Planning
azd provision --preview
# Simulates infrastructure provisioning without deploying
# Analyzes Bicep/Terraform templates and shows:
# - Resources to be added (green +)
# - Resources to be modified (yellow ~) 
# - Resources to be deleted (red -)
# Review provider behavior and configured hooks before treating preview as read-only

# Inspect supported infrastructure operations
azd infra --help
```

### プロジェクト情報
```bash
# Show project status and endpoints
azd show

# Show detailed project info as JSON
azd show --output json

# Get service endpoints
azd show --output json | jq '.services'
```

## 🤖 AIと拡張機能のコマンド

### AZD拡張機能

Foundry GAリファレンスを2026-11-09に更新： `microsoft.foundry` bundle 1.0は [2026年11月5日](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)に発表されました。 `azd >= 1.37.0`を使用してください。コンポーネントはそれぞれ独立したバージョンで管理され、プレビュー機能はそれぞれ独自のステータスを維持します。

```bash
# List all available extensions (including AI)
azd extension list

# Check/update the core CLI before updating extensions
azd version
azd update

# Install the GA bundle (agents, connections, inspector, projects,
# routines, skills, and toolboxes)
azd ext install microsoft.foundry

# Install the separate evaluations extension
azd extension install azure.ai.evaluations

# Install the fine-tuning extension
azd extension install azure.ai.finetune

# Install the custom models extension
azd extension install azure.ai.models

# Inspect installed versions and upgrade the bundle
azd ext list --installed
azd ext upgrade microsoft.foundry
```

このbundleには、評価、データセット、ファインチューニング、カスタムモデルは含まれません。個々のコア拡張機能のインストールは引き続きサポートされています。 [GAホスト型エージェントのチュートリアル](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) には、Python 3.13以降、最新のuv、権限、モデルクォータを備えた実行可能なサンプルがあります。

### AIエージェントコマンド
```bash
# Initialize an agent project interactively
azd ai agent init

# Or adopt a current azure.yaml agent project template
azd ai agent init --template <path-to-azure.yaml>

# Target a specific Foundry project
azd ai agent init --template <path-to-azure.yaml> --project-id <foundry-project-id>

# Adopt into a specified directory, then follow the printed cd next step
azd ai agent init --template <path-to-azure.yaml> --src ./agents/my-agent

# For a code-based hosted agent, add --deploy-mode code during init
# Review azure.yaml, then provision before running locally
azd provision
azd ai agent run

# In a second terminal in the same project directory
azd ai agent invoke --local "Explain how this agent is deployed."

# Upload source for a remote Foundry build (code mode)
azd deploy

# Test a deployed agent (prints latency + time-to-first-byte)
azd ai agent invoke

# Show the live endpoint configuration
azd ai agent endpoint show

# Review hosted-agent changes, stream logs, or diagnose permissions
azd deploy --preview
azd ai agent monitor --follow
azd ai agent doctor

# Download the deployed source of a code-based hosted agent
azd ai agent code download

# Delete a hosted agent and all its versions (--force ends active sessions)
azd ai agent delete --force
```

`--template`/`-t` 非推奨の `--manifest`/`-m` 表記に置き換わります。従来のマニフェストは移行が必要です。現在、agent-init `--host containerapp` オプションはありません。マネージドハーネス、音声、長時間実行のプレビュー機能には、それぞれ個別のシェル/CI環境でのオプトイン設定が必要です。 [AI CLIリファレンス](../docs/chapter-08-production/production-ai-practices.md#optional-preview-features).

を参照してください。ローカルテストでもAzureモデルのデプロイを使用するため、料金が発生します。クリーンアップでは、 `azd down` 新規作成したFoundryプロジェクトのリソースグループを削除しますが、既存プロジェクトのリソースはそのまま残ります。自分が所有するリソースのうち不要なものだけを別途削除してください。

### AI評価と最適化
```bash
# Generate and review a draft dataset and rubric (Dataset and evaluator / Turn)
azd ai eval generate

# In the initialized agent project, select those assets and a judge model
azd ai eval init --name quality

# Register datasets/evaluators/eval groups, then run and inspect results
azd up
azd ai eval run start --eval quality --wait
azd ai eval run list
azd ai eval run show <run-id>
azd ai eval run output list <run-id>

# Reuse a compatible turn-level dataset evaluation for optimization
azd ai agent optimize --eval-config ./evals/azure.eval.yaml --eval <evaluation-name> --optimize-model <optimizer-deployment>
```

Agents beta.22では、従来の評価コマンドが `azd ai eval` に置き換えられました `azure.ai.evaluations`。新しい評価構成ではcamelCase形式のキーを使います。最適化の `--config` には、単独の最適化APIリクエストを指定します。 <strong>ではなく</strong> 従来の `eval.yaml` または新しい `azure.eval.yaml`を使用してください。評価設定の再利用には `--eval`/`--eval-config` を使います。 [評価の設定](../docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) と [最適化の移行](../docs/chapter-08-production/production-ai-practices.md#optimization-configuration-migration).

### FoundryのCI/CD
```bash
# After a successful local deployment, generate and review the pipeline
azd up
azd pipeline config

# Runner steps: install extensions, authenticate, then deploy
azd ext install microsoft.foundry azure.ai.evaluations
# Keep the generated OIDC sign-in and environment settings here
azd up --no-prompt
azd ai eval run start --eval quality --wait --no-prompt --fail-on "pass-rate=0.9"
```

ランナー部分は、完全なワークフローではありません。レビュー済みの評価設定とシークレットではないアセットをコミットし、データセットへのアクセス権を付与し、/評価者に/モデルへのアクセス権を付与して、ステージごとに環境を使用してください。 [認証を含むCI/CDの例](../docs/chapter-08-production/production-ai-practices.md#cicd-pipeline-configuration).

### MCPサーバー (アルファ)
```bash
# Start the MCP server for your project
azd mcp start

# Manage tool consent for MCP operations
azd copilot consent list
```

### インフラストラクチャの生成
```bash
# Generate IaC files from your project definition
azd infra generate

# Inspect supported infrastructure operations
azd infra --help
```

---

## 🎯 クイックワークフロー

### 開発ワークフロー
```bash
# Start a new project in an explicit directory
azd init --template todo-nodejs-mongo my-project
cd my-project

# Deploy to development
azd env new dev
azd up

# Make changes and redeploy
azd deploy

# Open monitoring dashboard
azd monitor --live
```

### マルチ環境ワークフロー
```bash
# Set up environments
azd env new dev
azd env new staging  
azd env new production

# Deploy to dev
azd env select dev
azd up

# Test and promote to staging
azd env select staging
azd up

# Deploy to production
azd env select production
azd up
```

### トラブルシューティングのワークフロー
```bash
# Check deployment status
azd show --debug

# Validate configuration
azd config show

# Open monitoring dashboard for logs
azd monitor --logs

# Check resource status
azd show --output json
```

## 🔍 デバッグコマンド

### デバッグ情報
```bash
# Enable debug output for a command
azd <command> --debug

# Disable telemetry for cleaner output
export AZURE_DEV_COLLECT_TELEMETRY=no

# Check current configuration
azd config show

# Reauthenticate AZD if needed (Azure CLI has a separate login)
azd auth login
```

### テンプレートのデバッグ
```bash
# List available templates with details
azd template list --output json

# Show template information
azd template show <template-name>

# Inspect supported template operations
azd template --help
```

## 📁 ファイルとディレクトリのコマンド

### プロジェクト構成
```bash
# Show current directory structure
tree /f  # Windows
find . -type f  # Linux/macOS

# Navigate to your project's directory
cd /path/to/your/project

# Show azd configuration directory
echo $AZD_CONFIG_DIR  # Usually ~/.azd
```

## 🎨 出力形式

### JSON出力
```bash
# Get JSON output for scripting
azd show --output json
azd env list --output json
azd config show --output json

# Parse with jq
azd show --output json | jq -r '.services.web.ingressUrl'
azd env get-values --output json | jq -r '.DATABASE_URL'
```

### テーブル出力
```bash
# Human-readable environment table
azd env list

# View deployed services
azd show --output json | jq '.services | keys'
```

## 🔧 よく使うコマンドの組み合わせ

### ヘルスチェックのスクリプト
```bash
#!/bin/bash
# Quick health check
azd show
azd env get-values
azd monitor --logs
```

### デプロイの検証
```bash
#!/bin/bash
# Pre-deployment validation
azd show
azd provision --preview  # Preview changes before deploying
az account show
```

### 環境の比較
```bash
#!/bin/bash
# Compare environments
for env in dev staging production; do
    echo "=== $env ==="
    azd show --environment "$env" --output json | jq '.services'
done
```

### リソースクリーンアップのスクリプト
```bash
#!/bin/bash
# Review environments, then explicitly select the one to remove
azd env list
azd down --environment <environment-name>
```

## 📝 環境変数

### よく使う環境変数
```bash
# Azure configuration
export AZURE_SUBSCRIPTION_ID="your-subscription-id"
export AZURE_LOCATION="eastus2"
export AZURE_ENV_NAME="development"

# AZD configuration
export AZURE_DEV_COLLECT_TELEMETRY=no
export AZD_CONFIG_DIR="$HOME/.azd"

# Application configuration
export NODE_ENV="production"
export LOG_LEVEL="info"
```

## 🚨 緊急時のコマンド

### クイック修正
```bash
# Reauthenticate AZD without changing Azure CLI's account cache
azd auth login

# Force refresh environment
azd env refresh

# Redeploy all services
azd deploy

# Check deployment status
azd show --output json
```

### 復旧コマンド
```bash
# Inspect before retrying; deletion/purge is not a routine recovery step
azd show
azd provision --debug

# Reprovision infrastructure only
azd provision

# Redeploy application only
azd deploy
```

## 💡 プロのヒント

### ワークフローを効率化するエイリアス
```bash
# Add to your .bashrc or .zshrc
alias azdup='azd up'
alias azdm='azd monitor --live'
alias azds='azd show --output json'
alias azde='azd env'
```

### 関数のショートカット
```bash
# Quick environment switching
azd-env() {
    azd env select "$1" && azd show
}

# Quick deployment with monitoring
azd-deploy-watch() {
    azd deploy "$1" && azd monitor --overview
}

# Environment status
azd-status() {
    echo "Current environment:"
    azd env get-values
    echo "Services:"
    azd show --output json | jq -r '.services | keys[]'
}
```

## 📖 ヘルプとドキュメント

### ヘルプの利用
```bash
# General help
azd --help
azd help

# Command-specific help
azd up --help
azd env --help
azd config --help

# Show version and build info
azd version
azd version --output json
```

### ドキュメントへのリンク
```bash
# Open documentation in browser
azd docs

# Show template documentation
azd template show <template-name> --docs
```

---

<strong>ヒント</strong>: このチートシートをブックマークして、 `Ctrl+F` 必要なコマンドをすばやく見つけるために活用してください!

---

<strong>ナビゲーション</strong>
- <strong>前のレッスン</strong>: [事前チェック](../docs/chapter-06-pre-deployment/preflight-checks.md)
- <strong>次のレッスン</strong>: [用語集](glossary.md)

---

> **💡 Azureコマンドのヘルプをエディターで利用したいですか?** 次をインストールしてください： [Microsoft Azure Agent Skills](https://skills.sh/microsoft/github-copilot-for-azure) 。 `npx skills add microsoft/github-copilot-for-azure` AI、Foundry、デプロイ、診断などに対応する37のスキルを利用できます。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->