# AI Workshop Lab: AI ソリューションを AZD でデプロイ可能にする

**章ナビゲーション:**
- **📚 コースホーム**: [AZD For Beginners](../../README.md)
- **📖 現在の章**: 第2章 - AI ファースト開発
- **⬅️ 前へ**: [AI モデルのデプロイ](ai-model-deployment.md)
- **➡️ 次へ**: [本番環境向け AI のベストプラクティス](../chapter-08-production/production-ai-practices.md)
- **🚀 次の章**: [第3章: 構成](../chapter-03-configuration/configuration.md)

## ワークショップの概要

このハンズオンラボでは、既存の AI テンプレートを Azure Developer CLI を使ってデプロイする手順を開発者向けに解説します (AZD)。Microsoft Foundry サービスを使用した本番環境向け AI デプロイに欠かせないパターンを学びます。

> **リリースレビュー (2026-11-04):** AZD コマンドの説明とサンプル構成名を、 `azd` `1.37.2` リリースおよびリンク先サンプルの現在の構成に照らして確認しました。これはドキュメントのレビューであり、実際のデプロイ検証ではありません。RAG ラボではエージェント拡張機能は必要ありません。エージェントの評価には、別途用意されている `azure.ai.evaluations` 拡張機能と [現在の評価ワークフロー](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks)を使用してください。従来のエージェント評価コマンドは使用しないでください。

**所要時間:** 2～3 時間  
**レベル:** 中級  
**前提条件:** Azure の基礎知識、AI の知識/ML の概念

## 🎓 学習目標

このワークショップを終えると、次のことができるようになります。
- ✅ 既存の AI AZD テンプレートを調べ、自分のアプリケーションを変換する計画を立てる
- ✅ AZD で Microsoft Foundry サービスを構成する
- ✅ AI サービス向けの安全な認証情報管理を実装する
- ✅ 監視機能を備えた AI リファレンスアプリケーションをデプロイする
- ✅ よくある AI デプロイの問題をトラブルシューティングする

## 前提条件

### 必要なツール
- [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd) インストール済み
- [Azure CLI](https://docs.microsoft.com/cli/azure/install-azure-cli) インストール済み
- [Git](https://git-scm.com/) インストール済み
- コードエディター (VS Code を推奨)

これらのコマンドブロックでは Bash 構文を使用します (行継続を含みます。 `grep`)。Windows では Git Bash/または WSL を使用するか、PowerShell 用に書き換えてください。また、サンプルの [ローカル環境のセットアップ](https://github.com/Azure-Samples/azure-search-openai-demo#local-environment).

### に記載されている言語、パッケージマネージャー、コンテナツールもインストールしてください。
- Azure リソース (リソースのプロビジョニングとロール割り当てを行う権限のある Azure サブスクリプション)
- Microsoft Foundry Models サービスへのアクセス (またはアクセスを申請できること)
- リソースグループを作成する権限

### 必要な知識
- Azure サービスの基礎知識
- コマンドラインインターフェイスの使用経験
- AI と/ML の基礎知識 (API、モデル、プロンプト)

## ラボのセットアップ

### ステップ 1: 環境の準備

1. **ツールがインストールされていることを確認する:**
```bash
# Check AZD installation
azd version

# Check Azure CLI
az --version

# Login to Azure for AZD workflows
azd auth login

# Login to Azure CLI only if you plan to run az commands during diagnostics
az login
```

複数のテナントを利用している場合や、サブスクリプションが自動検出されない場合は、次のコマンドを再実行してください: `azd auth login --tenant-id <tenant-id>`.

2. **ワークショップのリポジトリをクローンする:**
```bash
git clone https://github.com/Azure-Samples/azure-search-openai-demo
cd azure-search-openai-demo
```

## モジュール 1: AI アプリケーション向け AZD 構造を理解する

### AI 対応 AZD テンプレートの構成

AI 対応 AZD テンプレートの主要なファイルを確認します。

```
azure-search-openai-demo/
├── azure.yaml              # AZD configuration
├── infra/                   # Infrastructure as Code
│   ├── main.bicep          # Main infrastructure template
│   ├── main.parameters.json # Environment parameters
│   ├── core/               # Shared infrastructure modules
│   └── app/                # Application-specific infrastructure
├── app/                    # Backend, frontend, and optional ingestion functions
├── scripts/               # Deployment scripts
└── .azure/               # AZD environment files
```

チェックアウトしたサンプルは変更される場合があります。 `.azure/` は環境の初期化後に表示されるもので、新規クローン時に必ず存在するとは限りません。この模式図に合わせて不足するディレクトリを作成するのではなく、実際にチェックアウトした内容を確認してください。

### **ラボ演習 1.1: 構成を確認する**

1. **azure.yaml ファイルを確認する:**
```bash
cat azure.yaml
```

**確認するポイント:**
- AI コンポーネントのサービス定義
- 環境変数のマッピング
- ホストの構成

2. **main.bicep のインフラストラクチャを確認する:**
```bash
cat infra/main.bicep
```

**特定する主な AI パターン:**
- Microsoft Foundry Models サービスのプロビジョニング
- Azure AI Search との統合
- 安全なキー管理
- ネットワークセキュリティの構成

### **ディスカッションのポイント:** これらのパターンが AI で重要な理由

- <strong>サービスの依存関係</strong>: AI アプリでは、複数のサービスを連携させる必要があることがよくあります
- <strong>セキュリティ</strong>: API キーとエンドポイントを安全に管理する必要があります
- <strong>スケーラビリティ</strong>: AI ワークロードには固有のスケーリング要件があります
- <strong>コスト管理</strong>: AI サービスは、適切に構成しないと高額になることがあります

## モジュール 2: 最初の AI アプリケーションをデプロイする

### ステップ 2.1: 環境を初期化する

1. **新しい AZD 環境を作成する:**
```bash
azd env new myai-workshop
```

2. **必須パラメーターを設定する:**
```bash
# Set your preferred Azure region
azd env set AZURE_LOCATION eastus

# Optional: select a chat model supported by your region and quota
azd env set AZURE_OPENAI_CHATGPT_MODEL gpt-4.1-mini
```

### ステップ 2.2: インフラストラクチャとアプリケーションをデプロイする

1. **AZD でデプロイする:**
```bash
azd up
```

**デプロイ中に実行される処理 `azd up`:**
- ✅ Microsoft Foundry Models サービスをプロビジョニングする
- ✅ Azure AI Search サービスを作成する
- ✅ バックエンドと同梱のフロントエンド用に Azure Container Apps をセットアップする (現在のサンプルの既定値)
- ✅ ネットワークとセキュリティを構成する
- ✅ アプリケーションコードをデプロイする
- ✅ 監視とログ記録をセットアップする

2. <strong>デプロイの進行状況を監視する</strong> 作成されるリソースを記録してください。

### ステップ 2.3: デプロイを確認する

1. **デプロイされたリソースを確認する:**
```bash
azd show
```

2. **デプロイされたアプリケーションを開く:**
```bash
azd show
```

に表示された Web エンドポイントを開きます `azd show` 出力。

3. **AI の機能をテストする:**
   - Web アプリケーションに移動する
   - サンプルのクエリを試す
   - AI の応答が正常に動作することを確認する

### **ラボ演習 2.1: トラブルシューティングの練習**

<strong>シナリオ</strong>: デプロイは成功しましたが、AI が応答しません。

**確認する一般的な問題:**
1. <strong>認証</strong>: マネージド ID とロールの割り当てを確認してください。API キーを確認するのは、キーによる認証を意図的に有効にした場合のみです
2. <strong>モデルの利用可能性</strong>: お使いのリージョンがそのモデルに対応しているか確認してください
3. <strong>ネットワーク接続</strong>: サービス間で通信できることを確認してください
4. **RBAC のアクセス許可**: アプリが OpenAI にアクセスできることを確認してください

**デバッグ用コマンド:**
```bash
# Check environment variables
azd env get-values

# Open the selected environment's logging view
azd monitor --logs

# Check OpenAI deployment status
az cognitiveservices account deployment list --name YOUR_OPENAI_NAME --resource-group YOUR_RG
```

## モジュール 3: AI アプリケーションをニーズに合わせてカスタマイズする

### ステップ 3.1: AI の構成を変更する

1. **OpenAI モデルを更新する:**
```bash
# Change to a different model (if available in your region)
azd env set AZURE_OPENAI_CHATGPT_MODEL gpt-4.1

# Apply the model infrastructure change, then deploy the application
azd up
```

2. **AI サービスを追加する:**

を編集して `infra/main.bicep` Document Intelligence を追加します。

以下は説明用の断片であり、完全なテンプレートではありません。サンプルにはすでにドキュメント処理サービスがプロビジョニングされている場合があります。重複するリソースを追加する前に、現在のインフラストラクチャを確認してください。カスタムの追加には、出力、ID、アプリケーション構成の接続が必要です。

```bicep
// Add to main.bicep
resource documentIntelligence 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: 'doc-intel-${uniqueString(resourceGroup().id)}'
  location: location
  kind: 'FormRecognizer'
  sku: {
    name: 'F0'  // Free tier for workshop
  }
  properties: {
    customSubDomainName: 'doc-intel-${uniqueString(resourceGroup().id)}'
  }
}
```

### ステップ 3.2: 環境ごとの構成

<strong>ベストプラクティス</strong>: 開発環境と本番環境で異なる構成を使用します。

1. **本番環境を作成する:**
```bash
azd env new myai-production
```

2. **本番環境固有のパラメーターを設定する:**
```bash
# Use the sample's actual Search SKU parameter
azd env set AZURE_SEARCH_SERVICE_SKU standard

# Enable private endpoints using the sample's parameter
azd env set AZURE_USE_PRIVATE_ENDPOINT true
```

これらの名前はサンプルの [main.parameters.json](https://github.com/Azure-Samples/azure-search-openai-demo/blob/main/infra/main.parameters.json). `azd env set` には値が保存されますが、任意の変数を設定するだけでは有効になりません。テンプレート側でその値を使用する必要があります。サンプルの [ネットワーク分離ガイド](https://github.com/Azure-Samples/azure-search-openai-demo/blob/main/docs/deploy_private.md) を確認してからパブリックアクセスを無効にし、インフラストラクチャの変更には `azd up` を使用してください。OpenAI SKU `S0` だけではモデルのスループットは決まりません。モデルのデプロイの種類と容量も影響します。

### **ラボ演習 3.1: コストの最適化**

<strong>課題</strong>: 開発環境でコストを抑えられるようにテンプレートを構成します。

**タスク:**
1. 使い捨てのワークショップ環境を選択します: `azd env select myai-workshop`.
2. 現在の Search SKU とモデル容量を `infra/main.parameters.json` および選択した環境から記録します。
3. モデルの/リージョンクォータを確認したうえで、以下のサポート対象の入力値を使用します:
   ```bash
   azd env set AZURE_SEARCH_SERVICE_SKU basic
   azd env set AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY 10
   azd up
   ```
4. ポータルで Search SKU とデプロイ容量を確認し、料金計算ツールで差額を見積もります。課金データがすぐに更新されることは期待しないでください。

**成功条件:** Search が Basic を使用し、チャットデプロイが要求されたサポート対象の容量を使用し、アプリが引き続きサンプルの質問に回答できること。容量は `10` トークン価格の割引ではなく、レート制限の割り当てです。Search のレベル変更は制限されている場合や、リソースの再作成が必要な場合があります。本番リソースでは試さないでください。F0 はサービス固有であり、Azure OpenAI のモデル SKU ではありません。

## モジュール 4: セキュリティと本番環境向けのベストプラクティス

### ステップ 4.1: 認証情報を安全に管理する

<strong>現在の課題</strong>: 多くの AI アプリは API キーをコードに直接記述したり、安全でないストレージを使用したりしています。

**AZD のソリューション**: マネージド ID と Key Vault の統合。

1. **テンプレートのセキュリティ構成を確認する:**
```bash
# Look for Key Vault and Managed Identity configuration
grep -r "keyVault\|managedIdentity" infra/
```

2. **マネージド ID が機能していることを確認する:**
```bash
# For the sample's default Container Apps host
az containerapp identity show --name YOUR_CONTAINER_APP_NAME --resource-group YOUR_RG
```

### ステップ 4.2: ネットワークセキュリティ

1. **プライベート エンドポイントを有効にする** サンプルでサポートされているネットワーク構成を使用します (まだ構成されていない場合).

独自のテンプレート向けに、以下の説明用断片では OpenAI エンドポイントの接続を示しています。VNet、プライベート DNS の構成、アプリケーションの接続性も必要です。プライベート エンドポイント用モジュールがすでに含まれているサンプルに、そのまま貼り付けないでください。
```bicep
// Private endpoint for OpenAI
resource openAIPrivateEndpoint 'Microsoft.Network/privateEndpoints@2023-04-01' = {
  name: 'pe-openai-${uniqueString(resourceGroup().id)}'
  location: location
  properties: {
    subnet: {
      id: vnet.properties.subnets[0].id
    }
    privateLinkServiceConnections: [
      {
        name: 'openai-connection'
        properties: {
          privateLinkServiceId: openAIAccount.id
          groupIds: ['account']
        }
      }
    ]
  }
}
```

### ステップ 4.3: 監視と可観測性

1. **Application Insights を構成する:**
```bash
# Application Insights should be automatically configured
# Check the configuration:
az monitor app-insights component show --app YOUR_APP_INSIGHTS_NAME --resource-group YOUR_RG
```

2. **サンプルの Application Insights 統合を有効にする:**
```bash
azd env set AZURE_USE_APPLICATION_INSIGHTS true
azd up
azd monitor --overview
```

サンプルの計測機能はテレメトリを出力しますが、任意の `OPENAI_MONITOR_ENABLED` 設定によって AI メトリックが有効になるわけではありません。トレースでモデル呼び出し、レイテンシ、失敗、トークン使用量を確認し、機密性の高いプロンプトや応答は記録しないようにしてください。

### **ラボ演習 4.1: セキュリティ監査**

<strong>タスク</strong>: デプロイがセキュリティのベストプラクティスに従っているか確認します。

**チェックリスト:**
- [ ] コードや構成にシークレットを直接記述していない
- [ ] サービス間認証にマネージド ID を使用している
- [ ] Key Vault に機密性の高い構成を保存している
- [ ] ネットワークアクセスを適切に制限している
- [ ] 監視とログ記録を有効にしている

## モジュール 5: 独自の AI アプリケーションを変換する

### ステップ 5.1: 評価ワークシート

<strong>アプリを変換する前に</strong>, 次の質問に答えてください。

1. **アプリケーションのアーキテクチャ:**
   - アプリではどの AI サービスを使用しますか?
   - どのようなコンピューティングリソースが必要ですか?
   - データベースは必要ですか?
   - サービス間にはどのような依存関係がありますか?

2. **セキュリティ要件:**
   - アプリはどのような機密データを扱いますか?
   - どのようなコンプライアンス要件がありますか?
   - プライベートネットワークが必要ですか?

3. **スケーリング要件:**
   - 想定される負荷はどの程度ですか?
   - 自動スケーリングが必要ですか?
   - リージョンに関する要件はありますか?

### ステップ 5.2: AZD テンプレートを作成する

**このパターンに従ってアプリを変換します:**

**ひな型のみ:** このセクションでは、API、/Web アプリケーションのソース、ホストのインフラストラクチャ、モデルのデプロイ、ID、/RBAC、または完成済みのものは提供しません `main.parameters.json`。このリソースグループ スコープの Bicep はモジュール構成を示しています。一般的な AZD のサブスクリプション スコープのエントリポイントでは、リソースグループを作成し、そのスコープでこのモジュールを呼び出す必要があります。 `azd up` これらの断片をコピーしただけで完全なアプリがデプロイされると期待しないでください。すぐに実行できるベースラインとして、モジュール 1 の RAG テンプレートを引き続き使用してください。

1. **基本構造を作成する:**
```bash
mkdir my-ai-app-azd
cd my-ai-app-azd

# Initialize AZD template
azd init --template minimal .
```

2. **azure.yaml を作成する:**
```yaml
# Metadata
name: my-ai-app
metadata:
  template: my-ai-app-template@0.0.1-beta

# Services definition
services:
  api:
    project: ./api
    host: containerapp
  web:
    project: ./web
    host: staticwebapp
    
# Hooks for custom deployment logic  
hooks:
  predeploy:
    shell: sh
    run: echo "Preparing AI models..."
```

3. **インフラストラクチャのテンプレートを作成する:**

**infra/main.bicep** - メインテンプレート:
```bicep
@description('Primary location for all resources')
param location string = resourceGroup().location

@description('Name of the OpenAI service')
param openAIServiceName string = 'openai-${uniqueString(resourceGroup().id)}'

// Your AI services here
module openAI 'modules/openai.bicep' = {
  name: 'openai'
  params: {
    name: openAIServiceName
    location: location
  }
}
```

**infra/modules/openai.bicep** - OpenAI モジュール:
```bicep
@description('Name of the OpenAI service')
param name string

@description('Location for the OpenAI service')
param location string

resource openAIAccount 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: name
  location: location
  kind: 'OpenAI'
  sku: {
    name: 'S0'
  }
  properties: {
    customSubDomainName: name
    disableLocalAuth: true
  }
}

output endpoint string = openAIAccount.properties.endpoint
output name string = openAIAccount.name
```

### **ラボ演習 5.1: テンプレート作成の課題**

<strong>課題</strong>: ドキュメント処理 AI アプリ向けの AZD テンプレートを作成します。

**要件:**
- コンテンツ分析に Microsoft Foundry Models を使用する
- OCR に Document Intelligence を使用する
- ドキュメントのアップロード用に Storage Account を使用する
- 処理ロジックに Function App を使用する
- ユーザーインターフェイス用の Web アプリ

**加点項目:**
- 適切なエラー処理を追加する
- コスト見積もりを含める
- 監視ダッシュボードをセットアップする

## モジュール 6: よくある問題のトラブルシューティング

### よくあるデプロイの問題

#### 問題 1: OpenAI サービスのクォータ超過
**症状:** クォータエラーでデプロイが失敗する
**解決策:**
```bash
# Check current quotas
az cognitiveservices usage list --location eastus

# Request quota increase, OR try a new disposable environment in another region.
# Azure resources cannot be relocated merely by changing AZURE_LOCATION.
azd env new myai-quota-test
azd env set AZURE_LOCATION westus2
azd up
```

#### 問題 2: リージョンでモデルを利用できない
**症状:** AI の応答に失敗する、またはモデルのデプロイでエラーが発生する
**解決策:**
```bash
# Check model availability by region
az cognitiveservices model list --location eastus

# Update to available model
azd env set AZURE_OPENAI_CHATGPT_MODEL gpt-4.1-mini
azd up
```

#### 問題 3: アクセス許可の問題
**症状:** AI サービスの呼び出し時に 403 Forbidden エラーが発生する
**解決策:**
```bash
# Check role assignments
az role assignment list --scope /subscriptions/YOUR_SUB/resourceGroups/YOUR_RG

# Add missing roles
az role assignment create \
  --assignee YOUR_PRINCIPAL_ID \
  --role "Cognitive Services OpenAI User" \
  --scope /subscriptions/YOUR_SUB/resourceGroups/YOUR_RG
```

### パフォーマンスの問題

#### 問題 4: AI の応答が遅い
**調査手順:**
1. Application Insights でパフォーマンスメトリックを確認する
2. Azure ポータルで OpenAI サービスのメトリックを確認する
3. ネットワーク接続とレイテンシを確認する

**解決策:**
- よくあるクエリにキャッシュを実装する
- ユースケースに適した OpenAI モデルを使用する
- モデルの RPM を確認してからアプリケーションのレプリカをスケーリングする/TPM の制限。Azure OpenAI のデプロイには、データベースのような汎用的な「読み取りレプリカ」設定はありません

### **ラボ演習 6.1: デバッグの課題**

<strong>シナリオ</strong>: デプロイは成功しましたが、アプリケーションが 500 エラーを返します。

**デバッグタスク:**
1. アプリケーションログを確認する
2. サービスへの接続を確認する
3. 認証をテストする
4. 構成を確認する

**使用するツール:**
- `azd show` デプロイの概要
- 詳細なサービスログを確認する Azure ポータル
- アプリケーションのテレメトリを確認する Application Insights

## モジュール 7: 監視と最適化

### ステップ 7.1: 包括的な監視を設定する

1. **カスタム ダッシュボードを作成する:**

Azure ポータルに移動し、次の項目を含むダッシュボードを作成します:
- OpenAI のリクエスト数とレイテンシ
- アプリケーションのエラー率
- リソース使用率
- コスト追跡

2. **アラートを設定する:**
```bash
# Failed-request count on the Application Insights component (not a percentage)
az monitor metrics alert create \
  --name "AI-App-Failed-Requests" \
  --resource-group YOUR_RG \
  --scopes YOUR_APPLICATION_INSIGHTS_RESOURCE_ID \
  --condition "count requests/failed > 10" \
  --window-size 5m \
  --evaluation-frequency 1m \
  --description "More than 10 failed requests in five minutes"
```

コンポーネントがリクエストのテレメトリを出力することを確認し、通知が必要な場合はアクション グループを追加します。このメトリックはカウントであり、失敗率ではありません。率に基づくアラートには、適切なクエリと分母が必要です。

### ステップ 7.2: コストの最適化

1. **現在のコストを分析する:**
```bash
# Set a recent reporting window supported by your billing account.
az consumption usage list --start-date YYYY-MM-DD --end-date YYYY-MM-DD
```

日付のプレースホルダーを置き換えてください。Consumption API のサポートは請求契約によって異なります。使用状況の詳細を利用できない場合は、ポータルの Cost Management を使用してください。コストのデータ反映には遅延があり、リアルタイムのテスト判定基準にはなりません。

2. **コスト管理を実装する:**
- 予算アラートを設定する
- 自動スケーリング ポリシーを使用する
- リクエスト キャッシュを実装する
- OpenAI のトークン使用量を監視する

### **ラボ演習 7.1: パフォーマンスの最適化**

<strong>タスク</strong>: AI アプリケーションのパフォーマンスとコストの両方を最適化します。

**改善する指標:**
- 平均応答時間を 20% 短縮する
- 月額コストを 15% 削減する
- 99.9% の可用性 SLO と測定期間を定義する（短時間のラボでは月間稼働率を実証できません）

**試す戦略:**
- 応答キャッシュを実装する
- トークン効率を高めるようプロンプトを最適化する
- 適切なコンピューティング SKU を使用する
- 適切な自動スケーリングを設定する

## 最終課題: エンドツーエンドの実装

### 課題のシナリオ

これは<strong>任意のアーキテクチャ/設計課題</strong>であり、提供されている実行可能な演習や本番環境向けの認定ではありません。AI を活用したカスタマー サービス チャットボットを提案し、さらに実装と証拠が必要な要件を文書化します:

**機能要件:**
- 顧客とのやり取りのための Web インターフェイス
- 応答のための Microsoft Foundry Models との統合
- Azure AI Search を使用したドキュメント検索機能
- 既存の顧客データベースとの統合
- 多言語サポート

**非機能要件:**
- 1000 人の同時ユーザーに対応する
- 99.9% の稼働時間 SLA
- SOC 2 への準拠
- 月額 500 ドル未満のコスト
- 複数の環境 (dev、staging、prod) にデプロイする

これらは仮定上のステークホルダー制約であり、すべての結果が同時に保証されるわけではありません。コストを見積もる前に、リクエスト レート、プロンプト/出力のサイズ、セッション時間を定義してください。1,000 人の同時ユーザーという条件だけではワークロードは定まらず、500 ドルの予算が実現可能であることも証明されません。SOC 2 は組織の監査結果であり、AZD テンプレートで有効にできるスイッチではありません。トレードオフを明らかにし、実現不可能な制約は証拠を示して退けてください。

### 実装手順

1. <strong>アーキテクチャを設計する</strong>
2. **AZD テンプレートを作成する**
3. <strong>セキュリティ対策を実装する</strong>
4. <strong>監視とアラートを設定する</strong>
5. **デプロイ パイプラインを作成する**
6. <strong>ソリューションを文書化する</strong>

### 評価基準

- ✅ <strong>機能</strong>: 実装された機能が実証され、残るギャップが明示されていますか?
- ✅ <strong>セキュリティ</strong>: ベスト プラクティスが実装されていますか?
- ✅ <strong>スケーラビリティ</strong>: 負荷に対応できますか?
- ✅ <strong>保守性</strong>: コードとインフラストラクチャは適切に整理されていますか?
- ✅ <strong>コスト</strong>: 予算内に収まっていますか?

## その他のリソース

### Microsoft のドキュメント
- [Azure Developer CLI のドキュメント](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Microsoft Foundry Models サービスのドキュメント](https://learn.microsoft.com/azure/cognitive-services/openai/)
- [Microsoft Foundry のドキュメント](https://learn.microsoft.com/azure/ai-studio/)

### サンプル テンプレート
- [Microsoft Foundry Models チャット アプリ](https://github.com/Azure-Samples/azure-search-openai-demo)
- [OpenAI チャット アプリのクイックスタート](https://github.com/Azure-Samples/openai-chat-app-quickstart)
- [Contoso Chat](https://github.com/Azure-Samples/contoso-chat)

### コミュニティ リソース
- [Microsoft Foundry Discord](https://discord.gg/microsoft-azure)
- [Azure Developer CLI GitHub](https://github.com/Azure/azure-dev)
- [優れた AZD テンプレート集](https://azure.github.io/awesome-azd/)

## 🎓 完了チェックポイント

おめでとうございます! AI ワークショップ ラボを完了しました。これで、次のことができるようになりました:

- ✅ 既存の AI アプリケーションを AZD テンプレートに適合させる方法を説明する
- ✅ AI リファレンス アプリケーションをデプロイしてテストする
- ✅ AI ワークロードにセキュリティのベスト プラクティスを実装する
- ✅ AI アプリケーションのパフォーマンスを監視して最適化する
- ✅ 一般的なデプロイの問題をトラブルシューティングする

**クリーンアップ:** `azd env list` を実行し、このラボで作成した破棄可能な各環境 (`myai-workshop` と、デプロイした場合は `myai-production`/`myai-quota-test`) を選択して、それぞれで `azd down` を実行します。削除計画を確認してください。環境のローカル構成を削除しただけでは、Azure リソースは削除されません。ソフト削除されたリソースの削除は取り消せないため、理解していない場合は `--purge` を使用しないでください。

### 次のステップ
1. これらのパターンを独自の AI プロジェクトに適用する
2. テンプレートをコミュニティに還元する
3. 継続的なサポートを受けるために Microsoft Foundry Discord に参加する
4. マルチリージョン デプロイなどの高度なトピックを調べる

---

<strong>ワークショップへのフィードバック</strong>: [Microsoft Foundry Discord #Azure channel](https://discord.gg/microsoft-azure) で体験を共有し、このワークショップの改善にご協力ください。

---

**章のナビゲーション:**
- **📚 コース ホーム**: [AZD 初心者向け](../../README.md)
- **📖 現在の章**: 第 2 章 - AI ファースト開発
- **⬅️ 前へ**: [AI モデルのデプロイ](ai-model-deployment.md)
- **➡️ 次へ**: [本番環境の AI ベスト プラクティス](../chapter-08-production/production-ai-practices.md)
- **🚀 次の章**: [第 3 章: 構成](../chapter-03-configuration/configuration.md)

**お困りですか?** AZD と AI のデプロイに関するサポートやディスカッションのために、コミュニティに参加してください。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->