# 初めてのプロジェクト - 実践チュートリアル

**章のナビゲーション:**
- **📚 コースホーム**: [AZD For Beginners](../../README.md)
- **📖 現在の章**: 第1章 - 基礎とクイックスタート
- **⬅️ 前へ**: [インストールとセットアップ](installation.md)
- **➡️ 次へ**: [既存のアプリを使用する](bring-your-own-app.md)
- **🚀 次の章**: [第2章：AIファースト開発](../chapter-02-ai-development/microsoft-foundry-integration.md)

## はじめに

Azure Developer CLI を使った初めてのプロジェクトへようこそ! React フロントエンド、Node.js API、Azure Cosmos DB を使用する ToDo アプリケーションをデプロイします。このテンプレートには以前から使われている名前が残っています `todo-nodejs-mongo`。現在のインフラストラクチャでは NoSQL 用 Cosmos DB を使用しているため、ダウンロードした README と `infra/` を確認し、名前からデータベース API を推測しないでください。

> レビュー時点 `azd 1.37.2` および公開テンプレートを 2026 年 11 月に確認しました。以下の例では Bash を使用します。JSON の抽出には `jq`も必要です。Azure のデプロイには料金が発生します。このレビューではデプロイを実行していません。

> **アーカイブ済みテンプレートに関する注意 (2026-12-10):** この歴史的な手順で使用している外部 `todo-*` リポジトリ
> は現在アーカイブされています。依存関係の/ランタイム
> 互換性は、このコースの現在のサンプルテストでは検証されていません。保守されている初回デプロイ手順については、
> を参照してください。
> [ローカル Flask API のチュートリアル](../../examples/container-app/simple-flask-api/README.md).
> 以下の古いテンプレートコマンドを、現在推奨されている方法として扱わないでください。

## 学習目標

このチュートリアルを完了すると、次のことができるようになります。
- テンプレートを使った azd プロジェクト初期化の手順を習得する
- Azure Developer CLI のプロジェクト構造と構成ファイルを理解する
- インフラストラクチャのプロビジョニングを含むアプリケーションの完全な Azure デプロイを実行する
- アプリケーションの更新と再デプロイの方法を実践する
- 開発およびステージング用の複数の環境を管理する
- リソースのクリーンアップとコスト管理の手法を適用する

## 学習成果

完了すると、次のことができるようになります。
- テンプレートから azd プロジェクトを自力で初期化し、構成する
- azd プロジェクトの構造を把握し、効果的に変更する
- 単一のコマンドでフルスタックアプリケーションを Azure にデプロイする
- 一般的なデプロイの問題と認証の問題をトラブルシューティングする
- デプロイの各段階に応じて複数の Azure 環境を管理する
- アプリケーション更新用の継続的デプロイ ワークフローを実装する

## はじめに

### 前提条件チェックリスト
- ✅ Azure Developer CLI がインストールされている ([インストールガイド](installation.md))
- ✅ 次のコマンドで AZD の認証が完了している `azd auth login`
- ✅ システムに Git がインストールされている
- ✅ Node.js 22 LTS (またはダウンロードしたテンプレートで必要とされるサポート対象バージョン)
- ✅ Visual Studio Code (推奨)

続行する前に、リポジトリのルートからセットアップ検証ツールを実行してください。

**Windows:** `./validate-setup.ps1`

**macOS / Linux:** `bash ./validate-setup.sh`

### セットアップを確認する
```bash
# Check azd installation
azd version

# Check AZD authentication
azd auth login --check-status
```

### Azure CLI のオプション認証を確認する

```bash
az account show
```

### Node.js のバージョンを確認する
```bash
node --version
```

## ステップ 1：テンプレートを選択して初期化する

まず、React フロントエンドと Node.js API バックエンドを含む、人気の ToDo アプリケーションテンプレートから始めましょう。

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

### ここで実行されたこと
- テンプレートコードがローカルディレクトリにダウンロードされた
- サービス定義を含む `azure.yaml` ファイルが作成された
- 次のディレクトリにインフラストラクチャコードが設定された `infra/` ディレクトリ
- 環境構成が作成された

## ステップ 2：プロジェクト構造を確認する

azd が作成したファイルを確認しましょう。

```bash
# View the project structure
tree /f   # Windows
# or
find . -type f | head -20   # macOS/Linux
```

次のものが表示されます。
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

### 理解しておくべき主なファイル

**azure.yaml** - azd プロジェクトの中心となるファイル：
```bash
# View the project configuration
cat azure.yaml
```

**infra/main.bicep** - インフラストラクチャの定義：
```bash
# View the infrastructure code
head -30 infra/main.bicep
```

## ステップ 3：プロジェクトをカスタマイズする (任意)

デプロイの前に、アプリケーションをカスタマイズできます。

### フロントエンドを変更する
```bash
# Open the React app component
code src/web/src/layout/header.tsx
```

簡単な変更を加えてみましょう。
```tsx
// Replace the existing <Text variant="xLarge">ToDo</Text> element
<Text variant="xLarge">My Awesome Todo App</Text>
```

### 環境変数を構成する
```bash
# Set custom environment variables
azd env set WEBSITE_TITLE "My First AZD App"
azd env set API_VERSION "v1.18"
# View all environment variables
azd env get-values
```

この 2 つのカスタム値は、ローカルに保存されるだけであることを示しています。標準テンプレートは `WEBSITE_TITLE` も `API_VERSION`も使用しないため、アプリには影響しません。上記のようにソースを明示的に編集すると、表示されるタイトルが変わります。

## ステップ 4：Azure にデプロイする

いよいよ、すべてを Azure にデプロイします。!

```bash
# Deploy infrastructure and application
azd up

# This command will:
# 1. Provision Azure resources (App Service, Cosmos DB, etc.)
# 2. Build your application
# 3. Deploy to the provisioned resources
# 4. Display the application URL
```

### デプロイ中に行われること

このワークフローではインフラストラクチャをプロビジョニングし、/コードをパッケージ化してデプロイします。正確な順序は `workflows.up` 内でカスタマイズできます。 `azure.yaml`このテンプレートでは、プロビジョニングの後にデプロイを行うよう指定されています。すべてのテンプレートで共通のフェーズ順序が適用されるとは限らないため、注意してください。

### 想定される出力
```
Packaging services (azd package)

SUCCESS: Your up workflow to provision and deploy to Azure completed in 4 minutes 32 seconds.

You can view the resources created under the resource group rg-my-first-azd-app-dev in the Azure portal:
https://portal.azure.com/#@/resource/subscriptions/{subscription-id}/resourceGroups/rg-my-first-azd-app-dev

Navigate to the Todo app at:
https://app-web-abc123def.azurewebsites.net
```

## ステップ 5：アプリケーションをテストする

### アプリケーションにアクセスする
デプロイ出力に表示された URL をクリックするか、いつでも次の方法で取得できます。
```bash
# Get application endpoints
azd show

# Open the application in your browser
azd show --output json | jq -er '.services.web.ingressUrl'
```

### ToDo アプリをテストする
1. **ToDo 項目を追加する** - 「Add Todo」をクリックしてタスクを入力する
2. <strong>完了としてマークする</strong> - 完了した項目にチェックを付ける
3. <strong>項目を削除する</strong> - 不要になった ToDo を削除する

### アプリケーションを監視する
```bash
# Open Azure portal for your resources
azd monitor

# View application logs
azd monitor --logs

# View live metrics
azd monitor --live
```

### ✅ デプロイを検証する

先に進む前に、この簡単なチェックリストを確認して、すべてが実際に動作することを確かめてください。「デプロイ成功」が「アプリが動作する」ことを意味するとは限りません。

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

**次の状態になれば、デプロイは検証済みです:**
- ✅ `azd show` アクセス可能なエンドポイント URL が表示される
- ✅ URL をブラウザーで開いてもエラーが発生しない
- ✅ 主要機能が動作する (ToDo の追加/完了/ToDo の削除)
- ✅ `azd monitor --logs` 予期しないエラーなしでリクエストの到着が表示される

いずれかの確認に失敗した場合は、 [第7章：トラブルシューティング](../chapter-07-troubleshooting/README.md).

## ステップ 6：変更を加えて再デプロイする

変更を加えて、どれほど簡単に更新できるか確認しましょう。

### API を変更する
```bash
# Edit the API code
code src/api/src/routes/lists.ts
```

カスタム応答ヘッダーを追加します。
```javascript
// Find a route handler and add:
res.header('X-Powered-By', 'Azure Developer CLI');
```

### コードの変更だけをデプロイする
```bash
# Deploy only the application code (skip infrastructure)
azd deploy

# This is much faster than 'azd up' since infrastructure already exists
```

## ステップ 7：複数の環境を管理する

運用環境に反映する前に変更をテストするため、ステージング環境を作成します。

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

### 環境の比較
```bash
# View dev environment
azd env select dev
azd show

# View staging environment  
azd env select staging
azd show
```

## ステップ 8：リソースをクリーンアップする

試用が終わったら、継続的な料金を避けるためリソースをクリーンアップします。

```bash
# Review and delete BOTH environments created in this tutorial
azd down --environment dev
azd down --environment staging

# Automation alternative for a selected disposable environment:
# azd down --environment dev --force --purge
# --purge affects supported soft-deleted Azure resources, not local .azure files.
```

## 従来型アプリと AI 搭載アプリ：同じワークフロー

従来型の Web アプリケーションをデプロイしました。では、Microsoft Foundry Models をバックエンドに使うチャットアプリケーションなど、AI 搭載アプリをデプロイする場合はどうでしょうか。

朗報です。 **ワークフローは同じです.**

| 手順 | 従来型 ToDo アプリ | AI チャットアプリ |
|------|-----------------|-------------|
| 初期化 (空のディレクトリ) | `azd init --template todo-nodejs-mongo .` | `azd init --template azure-search-openai-demo .` |
| 認証 | `azd auth login` | `azd auth login` |
| デプロイ | `azd up` | `azd up` |
| 監視 | `azd monitor` | `azd monitor` |
| クリーンアップ | `azd down --force --purge` | `azd down --force --purge` |

ライフサイクルのコマンドは同じですが、前提条件は異なります。AI テンプレートでは、モデルへのアクセス、リージョンのクォータ、データの取り込み、追加の構成が必要になる場合があります。デプロイ前に README を確認してください。 `azd up` 不足している権限やクォータを補うことはできません。

これが azd の基本原則です。 **1 つのワークフローで、あらゆるワークロードに対応.** このチュートリアルで練習した初期化、デプロイ、監視、再デプロイ、クリーンアップのスキルは、AI アプリケーションやエージェントにも同様に適用できます。

---

## 学んだこと

おめでとうございます! 次のことを無事に完了しました。
- ✅ テンプレートから azd プロジェクトを初期化した
- ✅ プロジェクト構造と主要ファイルを確認した
- ✅ フルスタックアプリケーションを Azure にデプロイした
- ✅ コードを変更して再デプロイした
- ✅ 複数の環境を管理した
- ✅ リソースをクリーンアップした

## 🎯 スキル確認演習

### 演習 1：別のテンプレートをデプロイする (15 分)
<strong>目標</strong>: azd init とデプロイのワークフローを習得したことを示す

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

**成功基準:**
- [ ] エラーなしでアプリケーションがデプロイされる
- [ ] ブラウザーでアプリケーションの URL にアクセスできる
- [ ] アプリケーションが正しく動作する (ToDo の追加/ToDo の削除)
- [ ] すべてのリソースを正常にクリーンアップできる

### 演習 2：構成をカスタマイズする (20 分)
<strong>目標</strong>: ローカル環境値の保存を練習し、それをランタイム構成と混同しない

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

**成功基準:**
- [ ] カスタム環境が正常に作成される
- [ ] 環境変数を設定し、取得できる
- [ ] `azd env get-value APP_TITLE` 次を出力する `My Custom Todo App`
- [ ] コードまたは/インフラストラクチャで使用されない限り、これらの値が標準アプリに影響しない理由を説明できる

### 演習 3：複数環境のワークフロー (25 分)
<strong>目標</strong>: 環境管理とデプロイ戦略を習得する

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

**成功基準:**
- [ ] 異なる構成の環境が 2 つ作成される
- [ ] 両方の環境が正常にデプロイされる
- [ ] を使って環境を切り替えられる `azd env select`
- [ ] 環境ごとに環境変数が異なる
- [ ] 両方の環境を正常にクリーンアップできる

## 📊 進捗状況

<strong>所要時間</strong>: ~60～90 分  
<strong>習得したスキル</strong>:
- ✅ テンプレートベースのプロジェクト初期化
- ✅ Azure リソースのプロビジョニング
- ✅ アプリケーションのデプロイ ワークフロー
- ✅ 環境管理
- ✅ 構成管理
- ✅ リソースのクリーンアップとコスト管理

<strong>次のステップ</strong>: 次の内容に進む準備ができました： [構成ガイド](../chapter-03-configuration/configuration.md) 高度な構成パターンを学ぶ!

## 一般的な問題のトラブルシューティング

### 認証エラー
```bash
# Re-authenticate with azd (az login does not refresh azd's default credentials)
azd auth login

# Verify the selected environment's subscription
azd env get-value AZURE_SUBSCRIPTION_ID
```

### デプロイの失敗
```bash
# Enable debug logging
azd up --debug

# View application logs in Azure
azd monitor --logs

# For Container Apps, use Azure CLI:
# az containerapp logs show --name <app-name> --resource-group <rg-name> --follow
```

### リソース名の競合
```bash
# Use a unique environment name
azd env new dev-$(whoami)-$(date +%s)
```

### ポート/ネットワークの問題
```bash
# Check if ports are available
netstat -an | grep :3000
netstat -an | grep :3100
```

## 次のステップ

初めてのプロジェクトを完了したら、次の高度なトピックを確認しましょう。

### 1. インフラストラクチャをカスタマイズする
- [Infrastructure as Code](../chapter-04-infrastructure/provisioning.md)
- [データベースのインフラストラクチャを追加する](../chapter-04-infrastructure/provisioning.md#%EF%B8%8F-database-provisioning)

### 2. CI をセットアップする/CD
- [デプロイガイド](../chapter-04-infrastructure/deployment-guide.md) - CI の完全な/CD ワークフロー
- [Azure Developer CLI のドキュメント](https://learn.microsoft.com/azure/developer/azure-developer-cli/configure-devops-pipeline) - パイプラインの構成

### 3. 本番環境のベストプラクティス
- [デプロイガイド](../chapter-04-infrastructure/deployment-guide.md) - セキュリティ、パフォーマンス、監視

### 4. さらにテンプレートを試す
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

## その他のリソース

### 学習資料
- [Azure Developer CLI のドキュメント](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure アーキテクチャ センター](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure Well-Architected Framework](https://learn.microsoft.com/en-us/azure/well-architected/)

### コミュニティとサポート
- [Azure Developer CLI の GitHub](https://github.com/Azure/azure-dev)
- [Azure Developer コミュニティ](https://techcommunity.microsoft.com/t5/azure-developer-community/ct-p/AzureDevCommunity)
- [Stack Overflow - azure-developer-cli](https://stackoverflow.com/questions/tagged/azure-developer-cli)

### テンプレートとサンプル
- [公式テンプレートギャラリー](https://azure.github.io/awesome-azd/)
- [コミュニティによるテンプレートの投稿](https://github.com/Azure/awesome-azd)
- [ToDo テンプレートのソース](https://github.com/Azure-Samples/todo-nodejs-mongo)

---

**初めての azd プロジェクトの完了、おめでとうございます!** これで、自信を持って Azure 上に素晴らしいアプリケーションを構築し、デプロイする準備ができました。

---

**章のナビゲーション:**
- **📚 コースホーム**: [AZD For Beginners](../../README.md)
- **📖 現在の章**: 第1章 - 基礎とクイックスタート
- **⬅️ 前へ**: [インストールとセットアップ](installation.md)
- **➡️ 次へ**: [既存のアプリを使用する](bring-your-own-app.md)
- **🚀 次の章**: [第2章：AIファースト開発](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->