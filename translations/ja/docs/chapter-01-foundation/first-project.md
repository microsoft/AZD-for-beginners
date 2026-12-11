# 初めてのプロジェクト - ハンズオンチュートリアル

**章ナビゲーション:**
- **📚 コースホーム**: [初心者向けAZD](../../README.md)
- **📖 現在の章**: 第1章 - 基礎とクイックスタート
- **⬅️ 前へ**: [インストールとセットアップ](installation.md)
- **➡️ 次へ**: [独自のアプリを使用する](bring-your-own-app.md)
- **🚀 次の章**: [第2章：AIファースト開発](../chapter-02-ai-development/microsoft-foundry-integration.md)

## はじめに

初めてのAzure Developer CLIプロジェクトへようこそ! Reactフロントエンド、Node.js API、Azure Cosmos DBを使用したToDoアプリケーションをデプロイします。テンプレートには従来の名前である `todo-nodejs-mongo`が引き続き使用されていますが、現在のインフラストラクチャではCosmos DB for NoSQLが使われています。名前からデータベースAPIを推測せず、ダウンロードしたREADMEと `infra/` を確認してください。

> 次のものを参照して確認しました： `azd 1.37.2` および2026年11月時点の公開テンプレート。以下の例ではBashを使用します。JSONの抽出には次のものも必要です： `jq`。Azureへのデプロイには料金が発生するため、この確認では実行していません。

## 学習目標

このチュートリアルを完了すると、次のことができます：
- テンプレートを使ったazdプロジェクトの初期化ワークフローを習得する
- Azure Developer CLIのプロジェクト構造と構成ファイルを理解する
- インフラストラクチャのプロビジョニングを含め、アプリケーションをAzureに完全にデプロイする
- アプリケーションの更新と再デプロイの戦略を実践する
- 開発用とステージング用の複数の環境を管理する
- リソースのクリーンアップとコスト管理の方法を実践する

## 学習成果

完了後は、次のことができるようになります：
- テンプレートからazdプロジェクトを自力で初期化し、構成する
- azdプロジェクトの構造を把握し、効率的に変更する
- 単一のコマンドでフルスタックアプリケーションをAzureにデプロイする
- 一般的なデプロイの問題や認証の問題をトラブルシューティングする
- デプロイ段階に応じた複数のAzure環境を管理する
- アプリケーション更新のための継続的デプロイワークフローを実装する

## はじめに

### 前提条件チェックリスト
- ✅ Azure Developer CLIがインストールされている ([インストールガイド](installation.md))
- ✅ 次のコマンドでAZDの認証が完了している： `azd auth login`
- ✅ システムにGitがインストールされている
- ✅ Node.js 22 LTS (またはダウンロードしたテンプレートが要求するサポート対象のバージョン)
- ✅ Visual Studio Code (推奨)

続行する前に、リポジトリのルートからセットアップ検証ツールを実行してください：

**Windows:** `./validate-setup.ps1`

**macOS / Linux:** `bash ./validate-setup.sh`

### セットアップの確認
```bash
# Check azd installation
azd version

# Check AZD authentication
azd auth login --check-status
```

### 必要に応じてAzure CLIの認証を確認する

```bash
az account show
```

### Node.jsのバージョンを確認する
```bash
node --version
```

## ステップ1：テンプレートの選択と初期化

まず、ReactフロントエンドとNode.js APIバックエンドを含む、人気のToDoアプリケーションテンプレートを使用します。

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

### 何が行われたのか？
- テンプレートコードがローカルディレクトリにダウンロードされました
- サービス定義を含む `azure.yaml` ファイルが作成されました
- インフラストラクチャコードが `infra/` ディレクトリに設定されました
- 環境構成が作成されました

## ステップ2：プロジェクト構造の確認

azdによって作成されたものを確認しましょう：

```bash
# View the project structure
tree /f   # Windows
# or
find . -type f | head -20   # macOS/Linux
```

次のように表示されます：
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

### 理解しておくべき主要ファイル

**azure.yaml** - azdプロジェクトの中心となるファイル：
```bash
# View the project configuration
cat azure.yaml
```

**infra/main.bicep** - インフラストラクチャの定義：
```bash
# View the infrastructure code
head -30 infra/main.bicep
```

## ステップ3：プロジェクトのカスタマイズ (任意)

デプロイする前に、アプリケーションをカスタマイズできます：

### フロントエンドの変更
```bash
# Open the React app component
code src/web/src/layout/header.tsx
```

簡単な変更を加えます：
```tsx
// Replace the existing <Text variant="xLarge">ToDo</Text> element
<Text variant="xLarge">My Awesome Todo App</Text>
```

### 環境変数の構成
```bash
# Set custom environment variables
azd env set WEBSITE_TITLE "My First AZD App"
azd env set API_VERSION "v1.18"
# View all environment variables
azd env get-values
```

これら2つのカスタム値はローカルへの保存を示すだけです。標準テンプレートは `WEBSITE_TITLE` や `API_VERSION`を使用しないため、アプリは変わりません。上記のソースを直接編集する操作によって、表示されるタイトルが変わります。

## ステップ4：Azureへのデプロイ

いよいよ、すべてをAzureにデプロイします!

```bash
# Deploy infrastructure and application
azd up

# This command will:
# 1. Provision Azure resources (App Service, Cosmos DB, etc.)
# 2. Build your application
# 3. Deploy to the provisioned resources
# 4. Display the application URL
```

### デプロイ中に何が起こるのか？

このワークフローでは、インフラストラクチャをプロビジョニングし、コードをパッケージ化/してデプロイします。正確な順序は、次の設定でカスタマイズできます： `workflows.up` （設定先： `azure.yaml`）。このテンプレートではプロビジョニングの後にデプロイを行います。すべてのテンプレートでフェーズの順序が同じだとは考えないでください。

### 期待される出力
```
Packaging services (azd package)

SUCCESS: Your up workflow to provision and deploy to Azure completed in 4 minutes 32 seconds.

You can view the resources created under the resource group rg-my-first-azd-app-dev in the Azure portal:
https://portal.azure.com/#@/resource/subscriptions/{subscription-id}/resourceGroups/rg-my-first-azd-app-dev

Navigate to the Todo app at:
https://app-web-abc123def.azurewebsites.net
```

## ステップ5：アプリケーションのテスト

### アプリケーションへのアクセス
デプロイ出力に表示されたURLをクリックするか、いつでも次のコマンドで取得できます：
```bash
# Get application endpoints
azd show

# Open the application in your browser
azd show --output json | jq -er '.services.web.ingressUrl'
```

### ToDoアプリのテスト
1. **ToDo項目を追加する** - 「Add Todo」をクリックしてタスクを入力します
2. <strong>完了としてマークする</strong> - 完了した項目にチェックを付けます
3. <strong>項目を削除する</strong> - 不要になったToDoを削除します

### アプリケーションの監視
```bash
# Open Azure portal for your resources
azd monitor

# View application logs
azd monitor --logs

# View live metrics
azd monitor --live
```

### ✅ デプロイの確認

次に進む前に、この簡単なチェックリストで実際にすべてが動作することを確認してください。「デプロイに成功した」ことが「アプリが動作する」ことを意味するとは限りません：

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

**次の条件を満たしたらデプロイは確認済みです:**
- ✅ `azd show` にアクセス可能なエンドポイントURLが表示される
- ✅ ブラウザーでURLをエラーなく開ける
- ✅ 主な機能が動作する (ToDoの追加/完了/削除)
- ✅ `azd monitor --logs` に予期しないエラーがなく、リクエストが到着していることが表示される

いずれかの確認に失敗した場合は、次を参照してください： [第7章：トラブルシューティング](../chapter-07-troubleshooting/README.md).

## ステップ6：変更と再デプロイ

変更を加えて、更新がどれほど簡単か確認しましょう：

### APIの変更
```bash
# Edit the API code
code src/api/src/routes/lists.ts
```

カスタムレスポンスヘッダーを追加します：
```javascript
// Find a route handler and add:
res.header('X-Powered-By', 'Azure Developer CLI');
```

### コードの変更のみをデプロイする
```bash
# Deploy only the application code (skip infrastructure)
azd deploy

# This is much faster than 'azd up' since infrastructure already exists
```

## ステップ7：複数の環境の管理

本番環境に反映する前に変更をテストするため、ステージング環境を作成します：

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

## ステップ8：リソースのクリーンアップ

試用が終わったら、継続的な課金を避けるためにクリーンアップします：

```bash
# Review and delete BOTH environments created in this tutorial
azd down --environment dev
azd down --environment staging

# Automation alternative for a selected disposable environment:
# azd down --environment dev --force --purge
# --purge affects supported soft-deleted Azure resources, not local .azure files.
```

## 従来型アプリとAI搭載アプリ：同じワークフロー

ここまでで従来型のWebアプリケーションをデプロイしました。では、Microsoft Foundry Modelsを利用したチャットアプリケーションのような、AI搭載アプリをデプロイする場合はどうでしょうか？

うれしいことに、 **ワークフローは同じです.**

| ステップ | 従来型ToDoアプリ | AIチャットアプリ |
|------|-----------------|-------------|
| 初期化 (空のディレクトリ) | `azd init --template todo-nodejs-mongo .` | `azd init --template azure-search-openai-demo .` |
| 認証 | `azd auth login` | `azd auth login` |
| デプロイ | `azd up` | `azd up` |
| 監視 | `azd monitor` | `azd monitor` |
| クリーンアップ | `azd down --force --purge` | `azd down --force --purge` |

ライフサイクルのコマンドは同じですが、前提条件は異なります。AIテンプレートでは、モデルへのアクセス、リージョンのクォータ、データ取り込み、追加の構成が必要になる場合があります。デプロイ前にそのREADMEを読んでください。 `azd up` では不足しているアクセス許可やクォータを補うことはできません。

これがazdの中心的な原則です： **あらゆるワークロードに同じワークフローを.** このチュートリアルで練習した初期化、デプロイ、監視、再デプロイ、クリーンアップのスキルは、AIアプリケーションやエージェントにも同様に適用できます。

---

## 学んだこと

おめでとうございます! 次のことを達成しました：
- ✅ テンプレートからazdプロジェクトを初期化した
- ✅ プロジェクト構造と主要ファイルを確認した
- ✅ フルスタックアプリケーションをAzureにデプロイした
- ✅ コードを変更して再デプロイした
- ✅ 複数の環境を管理した
- ✅ リソースをクリーンアップした

## 🎯 スキル確認演習

### 演習1：別のテンプレートをデプロイする (15分)
<strong>目標</strong>: azd initとデプロイのワークフローを習得したことを示す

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

**達成基準:**
- [ ] アプリケーションがエラーなくデプロイされる
- [ ] ブラウザーでアプリケーションのURLにアクセスできる
- [ ] アプリケーションが正しく動作する (ToDoの追加/削除)
- [ ] すべてのリソースを正常にクリーンアップした

### 演習2：構成をカスタマイズする (20分)
<strong>目標</strong>: ローカル環境への値の保存を、実行時の構成と混同せずに練習する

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

**達成基準:**
- [ ] カスタム環境が正常に作成された
- [ ] 環境変数を設定し、取得できる
- [ ] `azd env get-value APP_TITLE` が次の値を出力する： `My Custom Todo App`
- [ ] コード/インフラストラクチャがこれらの値を使用しない限り、標準アプリが変わらない理由を説明できる

### 演習3：複数環境のワークフロー (25分)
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

**達成基準:**
- [ ] 異なる構成を持つ2つの環境が作成された
- [ ] 両方の環境が正常にデプロイされた
- [ ] 次のコマンドで環境を切り替えられる： `azd env select`
- [ ] 環境変数が環境ごとに異なる
- [ ] 両方の環境を正常にクリーンアップした

## 📊 学習の進捗

<strong>所要時間</strong>: ~60〜90分  
<strong>習得したスキル</strong>:
- ✅ テンプレートを使ったプロジェクトの初期化
- ✅ Azureリソースのプロビジョニング
- ✅ アプリケーションのデプロイワークフロー
- ✅ 環境管理
- ✅ 構成管理
- ✅ リソースのクリーンアップとコスト管理

<strong>次のレベルへ</strong>: 高度な構成パターンを学ぶために、 [構成ガイド](../chapter-03-configuration/configuration.md) に進む準備ができました!

## よくある問題のトラブルシューティング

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

初めてのプロジェクトが完了したので、次の発展的なトピックを学びましょう：

### 1. インフラストラクチャのカスタマイズ
- [Infrastructure as Code](../chapter-04-infrastructure/provisioning.md)
- [データベースインフラストラクチャの追加](../chapter-04-infrastructure/provisioning.md#%EF%B8%8F-database-provisioning)

### 2. CI/CDの設定
- [デプロイガイド](../chapter-04-infrastructure/deployment-guide.md) - 完全なCI/CDワークフロー
- [Azure Developer CLIドキュメント](https://learn.microsoft.com/azure/developer/azure-developer-cli/configure-devops-pipeline) - パイプライン構成

### 3. 本番環境のベストプラクティス
- [デプロイガイド](../chapter-04-infrastructure/deployment-guide.md) - セキュリティ、パフォーマンス、監視

### 4. その他のテンプレートを探す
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
- [Azure Developer CLIドキュメント](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azureアーキテクチャセンター](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure Well-Architected Framework](https://learn.microsoft.com/en-us/azure/well-architected/)

### コミュニティとサポート
- [Azure Developer CLI GitHub](https://github.com/Azure/azure-dev)
- [Azure開発者コミュニティ](https://techcommunity.microsoft.com/t5/azure-developer-community/ct-p/AzureDevCommunity)
- [Stack Overflow - azure-developer-cli](https://stackoverflow.com/questions/tagged/azure-developer-cli)

### テンプレートとサンプル
- [公式テンプレートギャラリー](https://azure.github.io/awesome-azd/)
- [コミュニティによるテンプレートの提供](https://github.com/Azure/awesome-azd)
- [ToDoテンプレートのソース](https://github.com/Azure-Samples/todo-nodejs-mongo)

---

**初めてのazdプロジェクトの完了おめでとうございます!** これで自信を持ってAzure上にすばらしいアプリケーションを構築し、デプロイする準備ができました。

---

**章ナビゲーション:**
- **📚 コースホーム**: [初心者向けAZD](../../README.md)
- **📖 現在の章**: 第1章 - 基礎とクイックスタート
- **⬅️ 前へ**: [インストールとセットアップ](installation.md)
- **➡️ 次へ**: [独自のアプリを使用する](bring-your-own-app.md)
- **🚀 次の章**: [第2章：AIファースト開発](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->