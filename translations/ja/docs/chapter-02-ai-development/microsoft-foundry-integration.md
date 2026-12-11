# AZD と Microsoft Foundry の統合

**章ナビゲーション:**
- **📚 コースのホーム**: [初心者向け AZD](../../README.md)
- **📖 現在の章**: 第2章 &#45; AI ファースト開発
- **⬅️ 前の章**: [第1章：最初のプロジェクト](../chapter-01-foundation/first-project.md)
- **➡️ 次へ**: [AI エージェント](agents.md)
- **🚀 次の章**: [第3章：構成](../chapter-03-configuration/configuration.md)

## 概要

このガイドでは、Azure Developer CLI と Microsoft Foundry サービスを統合する方法を説明します (AZD) を使用して、AI アプリケーションのデプロイを効率化します。Microsoft Foundry は、AI アプリケーションの構築、デプロイ、管理のための包括的なプラットフォームを提供し、AZD はインフラストラクチャとデプロイのプロセスを簡素化します。

## Microsoft Foundry とは？

Microsoft Foundry は、次の機能を備えた Microsoft の統合 AI 開発プラットフォームです。

- **モデル カタログ**: 最先端の AI モデルへのアクセス
- **Prompt Flow**: AI ワークフローのビジュアル デザイナー
- **Microsoft Foundry ポータル**: AI アプリケーション向けの統合開発環境
- **デプロイ オプション**: 複数のホスティングおよびスケーリング オプション
- <strong>安全性とセキュリティ</strong>: 責任ある AI 機能を標準搭載

## AZD &#43; Microsoft Foundry：組み合わせてより強力に

| 機能 | Microsoft Foundry | AZD 統合のメリット |
|---------|-----------------|------------------------|
| <strong>モデルのデプロイ</strong> | ポータルから手動でデプロイ | 自動化された、再現可能なデプロイ |
| <strong>インフラストラクチャ</strong> | プロジェクトとリソースの構成 | から開始 `azure.yaml`。必要に応じて Bicep または Terraform を出力 |
| <strong>環境管理</strong> | 単一環境に注力 | 複数環境 (開発/ステージング/本番) |
| **CI/CD 統合** | デプロイおよび評価サービス | GitHub Actions または Azure DevOps で構成を再利用 |
| <strong>コスト管理</strong> | 基本的な監視 | 環境ごとのコスト最適化 |

## 前提条件

- 適切なアクセス許可を持つ Azure サブスクリプション
- GA 版 Foundry ワークフローには Azure Developer CLI 1&#46;37&#46;0 以降
- Microsoft Foundry Models サービスへのアクセス
- Microsoft Foundry の基本的な知識

> **Foundry GA アップデート (2026-11-09):** は `microsoft.foundry` 拡張機能バンドルがバージョン 1&#46;0 に到達し、一般提供が開始されたことを発表しました。 [2026年11月5日](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)。以下の手順は、その発表とリンク先の Microsoft Learn クイックスタートに沿っています。これはドキュメントのレビューであり、実環境へのデプロイ検証ではありません。オプションのプレビュー機能および個別にリリースされた拡張機能は、それぞれ独自のリリース状況を維持します。

**学習目標:** GA バンドルをインストールし、エージェントの `azure.yaml`を確認し、ローカルとデプロイ済みの応答を比較して、評価、CI/CD、およびクリーンアップの範囲を説明します。エージェントを段階的にデプロイする手順は、 [ホステッド エージェントの手順](#hosted-agent-walkthrough-ga)を参照してください。以下のリソース断片では、その他の統合パターンを説明します。

## 主な統合パターン

**サンプルの対象範囲:** 以下の Bicep は、完全なデプロイ可能テンプレートではなく、説明用のリソース断片です。これを含むテンプレートでは、名前、 `location`参照先リソース、ID、出力、およびアプリケーションのホスティングを定義する必要があります。実行可能な出発点として、リンク先のサンプルを使用してください。Bash の例では、別途 Azure CLI 認証が必要です。 `azd auth login`.

### パターン 1：Microsoft Foundry Models の統合

**ユース ケース**: Microsoft Foundry の Azure OpenAI モデルを使用するチャット アプリケーションをデプロイする

```yaml
# azure.yaml
name: ai-chat-app
services:
  api:
    project: ./api
    host: containerapp
    env:
      AZURE_OPENAI_ENDPOINT: ${AZURE_OPENAI_ENDPOINT}
```

**インフラストラクチャ (main.bicep):**
```bicep
// Microsoft Foundry Models Account
resource openAIAccount 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: openAIAccountName
  location: location
  kind: 'OpenAI'
  sku: {
    name: 'S0'
  }
  properties: {
    customSubDomainName: openAIAccountName
    disableLocalAuth: true
  }
}

// Deploy GPT model
resource gptDeployment 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAIAccount
  name: 'gpt-4.1-mini'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'gpt-4.1-mini'
      version: '2025-04-14'
    }
  }
  sku: {
    name: 'Standard'
    capacity: 30 // 30,000 TPM for this text-model deployment type
  }
}
```

呼び出し元には、アタッチされたマネージド ID と `Cognitive Services OpenAI User` アカウント スコープでの権限が必要です。キーを無効にしてもアクセス権は付与されません。デプロイ前にリージョン/モデル/の SKU の提供状況とクォータを確認してください。

### パターン 2：AI Search &#43; RAG の統合

**ユース ケース**: 検索拡張生成 (RAG) アプリケーションをデプロイする

```bicep
// Azure AI Search
resource searchService 'Microsoft.Search/searchServices@2023-11-01' = {
  name: searchServiceName
  location: location
  sku: {
    name: 'basic'
  }
  properties: {
    replicaCount: 1
    partitionCount: 1
    hostingMode: 'default'
  }
}

```

この統合用の `Microsoft.Search/searchServices/dataConnections` ARM リソースはありません。サポートされている Search データ プレーン API を使用して、Search インデックス、データ ソース、インデクサー、/スキルセットまたはベクトライザーを構成します。Search が埋め込みモデルを呼び出す場合は、そのマネージド ID を有効にして、該当するモデル ロールを付与し、埋め込みスキル/またはベクトライザーを構成します。 [統合ベクトル化](https://learn.microsoft.com/azure/search/vector-search-integrated-vectorization).

### を参照してください。

**パターン 3：Document Intelligence の統合**: ユース ケース

```bicep
// Document Intelligence service
resource documentIntelligence 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: documentIntelligenceName
  location: location
  kind: 'FormRecognizer'
  sku: {
    name: 'S0'
  }
  properties: {
    customSubDomainName: documentIntelligenceName
  }
}

// Storage for document processing
resource storageAccount 'Microsoft.Storage/storageAccounts@2023-01-01' = {
  name: storageAccountName
  location: location
  sku: {
    name: 'Standard_LRS'
  }
  kind: 'StorageV2'
  properties: {
    accessTier: 'Hot'
    allowBlobPublicAccess: false
  }
}
```

## ドキュメント処理および分析のワークフロー

### 🔧 構成パターン

環境変数の設定 `AZURE_LOCATION`など、文書化されている AZD 設定を除き、これらは **カスタム テンプレートの入力名**. です。テンプレートが/パラメーターとホスト環境のマッピングを通じてアプリケーションで使用しない限り、効果はありません。 `azure-search-openai-demo`の場合は、 `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY` や `AZURE_SEARCH_SERVICE_SKU` などの実際の名前を使用してください。モデルの容量はアカウントの SKU ではありません。

**本番環境の構成:**
```bash
# Core AI services
azd env set AZURE_OPENAI_ENDPOINT "https://your-openai.openai.azure.com/"
azd env set AZURE_SEARCH_ENDPOINT "https://your-search.search.windows.net"
azd env set AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT "https://your-formrec.cognitiveservices.azure.com/"

# Model configurations
azd env set AZURE_OPENAI_MODEL "gpt-4.1-mini"
azd env set AZURE_OPENAI_EMBEDDING_MODEL "text-embedding-3-large"

# Performance settings
azd env set AZURE_OPENAI_CAPACITY 30
azd env set AZURE_SEARCH_SKU "standard"
```

**開発環境の構成:**
```bash
# Cost-optimized settings for development
azd env set AZURE_OPENAI_CAPACITY 10
azd env set AZURE_SEARCH_SKU "basic"
azd env set AZURE_DOCUMENT_INTELLIGENCE_SKU "F0"  # Free tier
```

### Key Vault を使用した安全な構成

ローカルでのキー認証を無効にした Entra ID を優先してください。以下は、 <strong>従来のキー認証の代替手段</strong> にすぎません。キーを必要とするアプリケーション向けであり、キー認証が有効なアカウント、ホストにアタッチされたアプリケーション ID、および正常に機能する Key Vault アクセスが必要です。/ネットワーク設定も必要です。 `disableLocalAuth: true` とキー取得を組み合わせても、キーを使った呼び出しが機能するとは限りません。

```bicep
// Key Vault for secrets
resource keyVault 'Microsoft.KeyVault/vaults@2023-02-01' = {
  name: keyVaultName
  location: location
  properties: {
    tenantId: tenant().tenantId
    enableRbacAuthorization: false // This fragment deliberately uses access policies
    sku: {
      family: 'A'
      name: 'standard'
    }
    accessPolicies: [
      {
        tenantId: tenant().tenantId
        objectId: webAppIdentity.properties.principalId
        permissions: {
          secrets: ['get']
        }
      }
    ]
  }
}

// Store OpenAI key securely
resource openAIKeySecret 'Microsoft.KeyVault/vaults/secrets@2023-02-01' = {
  parent: keyVault
  name: 'openai-api-key'
  properties: {
    value: openAIAccount.listKeys().key1
  }
}
```

## デプロイ ワークフロー

### Foundry 用 AZD 拡張機能

GA ワークフローでは、コア拡張機能を個別に組み合わせるのではなく、 `microsoft.foundry` バンドルをインストールしてください。

```bash
# Check the core CLI, then sign in and install the GA bundle
azd version
azd auth login
azd ext install microsoft.foundry

# Verify installation and update the bundle when needed
azd ext list --installed
azd ext upgrade microsoft.foundry
```

このバンドルは agents、connections、inspector、projects、routines、skills、toolboxes をインストールします。 `microsoft.foundry` コマンド グループは追加されません。評価、データセット、ファインチューニング、カスタム モデルは必要に応じて個別にインストールします。 [拡張機能のパッケージ化に関するリファレンス](https://learn.microsoft.com/azure/foundry/agents/how-to/install-cli-foundry-extensions).

### を参照してください。 (GA)

ホステッド エージェント **は、Foundry が管理するコンピューティング環境でエージェント コードを実行します。** この演習では、上流の基本的な Python Agent Framework Responses API サンプルを使用します。他のレッスンにある従来の Agent Service SDK の断片は使用しません。

#### 1&#46; 準備と初期化

このコースのチェックアウト先の外にある空のディレクトリを使用してください。Python 3&#46;13 以降と最新の [uv リリース](https://docs.astral.sh/uv/getting-started/installation/)をインストールしてください。uv を単独でインストールした場合は `uv self update`を使用できます。 [ホステッド エージェントのアクセス許可](https://learn.microsoft.com/azure/foundry/agents/concepts/hosted-agent-permissions)を確認し、リソースをプロビジョニングする前に、サブスクリプションとリージョンでモデルの提供状況とクォータを確認してください。Azure リソースとローカルでのモデル呼び出しには料金が発生します。

上記の `azd auth login` とバンドルのインストールを完了してください。ローカルのサンプル コードでは `DefaultAzureCredential`を使用します。Azure CLI の資格情報を使用する場合は、 `az login` で、AZD と同じアカウントおよびテナントを使ってサインインしてください。AZD へのサインインだけでは、Azure CLI にサインインしたことにはなりません。

Bash または PowerShell で、次の1行コマンドを実行します。

```text
azd ai agent init --template https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml --deploy-mode code --src .
```

新規または既存の Foundry プロジェクトと、使用するサブスクリプションおよびリージョンを選択してください。モデルのデプロイを再利用するには、初期化コマンドに `--model-deployment <existing-deployment-name>` を追加し、 <strong>実行する前に</strong>, 既存のプロジェクトを選択してください。以降のコマンドでは、生成された `azure.yaml` があるディレクトリにとどまります。

#### 2&#46; デプロイ定義を確認する

を開き、 `azure.yaml` 内で次の設定を確認します。 [上流のサンプル](https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml):

| 設定 | 確認する内容 |
|---------|---------------|
| `host: azure.ai.project` および `deployments` | 対象となる Foundry プロジェクトとモデル名、バージョン、デプロイ SKU、および容量 |
| `host: azure.ai.agent` および `project` | ホステッド エージェントと、そのソースがあるディレクトリ |
| `codeConfiguration` | Python ランタイムとエントリ ポイント。レビューしたサンプルでは `python_3_13` および `main.py` |
| `uses` | Foundry プロジェクト サービスへの依存関係 |
| `container.resources` | コードはリモートでビルドされますが、CPU とメモリの割り当てを確認 |
| `env` | モデルのデプロイ マッピングと `PYTHONNOUSERSITE: "1"` ユーザー サイト パッケージの読み込みを無効にする設定 |
| `infra.provider` | `microsoft.foundry`。必要なインフラストラクチャはこれによって生成されます。 |

レビュー済みの `azure.yaml` とエージェント コードを一緒にコミットします。開始時に手書きのインフラストラクチャは不要です。編集可能なプロビジョニング ファイルが必要になったら、 [インフラストラクチャの出力手順](https://learn.microsoft.com/azure/foundry/agents/concepts/cli-infrastructure) に従って Bicep または Terraform を生成し、引き続き `azd provision`を使用してください。資格情報や `.azure/` 環境の状態をコミットしないでください。

#### 3&#46; プロビジョニングしてローカルでテストする

```bash
azd provision
azd ai agent run
```

プロビジョニングによって、再利用するプロジェクトであっても、不足しているモデルのデプロイが作成される場合があります。 **再利用するプロジェクトでも同様です。**. モデルのプロンプトを確認し、Global Standard や Data Zone Standard など、利用可能なオンライン デプロイ タイプを選択してください。クォータとリージョンのサポート状況は異なります。

ローカル実行では依存関係を準備し、 **Agent Inspector**, が開きます。ここで要求、応答、ツール、/モデルのアクティビティを確認できます。起動したままにして、同じプロジェクト ディレクトリで2つ目のターミナルを開きます。

```bash
azd ai agent invoke --local "Explain one benefit of keeping agent deployment settings with application code."
```

**確認ポイント:** 関連性のある応答が得られ、関連するローカル アクティビティを確認できることを確認してください。ローカル実行でも Azure モデルのデプロイが呼び出されます。オフラインでも無料のテストでもありません。合成プロンプトを使用し、Inspector の出力に秘密情報や機密データを含めないでください。

#### 4&#46; デプロイして比較する

完了したら Ctrl&#43;C でローカル実行を停止します。リモートから呼び出す前に、プロジェクトの [Application Insights の接続とトレース読み取りアクセス](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources#connect-application-insights-for-agent-tracing).

```bash
azd deploy
azd ai agent invoke "Explain one benefit of keeping agent deployment settings with application code."
```

を構成または確認してください。コード デプロイ モードでは、AZD がソースをアップロードして Foundry 上でリモート ビルドするため、この経路ではローカルでコンテナーをビルドする必要はありません。デプロイの出力には、プレイグラウンドとエンドポイントへのリンクが含まれます。デプロイ済みエージェントの応答とクラウド トレースを確認してください。ローカル Inspector のイベントだけでは、クラウド トレースが機能する証明にはなりません。

以降の変更については、サポートされているホステッド エージェントの構成を `azd deploy --preview`で確認してください。 `azd ai agent monitor --follow`でログをストリーミングするか、 `azd ai agent doctor`でセットアップやアクセスの問題を診断します。デプロイのプレビューは、インフラストラクチャやセキュリティのレビューを完全に行うものではありません。

#### 5&#46; 再現可能な品質チェックを追加する

個別にリリースされている評価拡張機能をインストールし、テスト用のアセット案を生成します。

```bash
azd ext install azure.ai.evaluations
azd ai eval generate
```

エージェントに期待する動作を説明し、 <strong>データセットと評価器</strong>, を選択してから、 **を切り替えます。**. 評価を設定する前に、サポート対象外の質問のケースも含め、生成されたケースと採点基準を確認して編集してください。

```bash
azd ai eval init --name quality
```

レビュー済みのデータセットと採点基準を選択し、判定モデルのデプロイを確認します。 `evals/azure.eval.yaml` と、 `azure.yaml`にある評価サービスの参照を確認してから、アセットを登録し、実行します。

```bash
azd up
azd ai eval run start --eval quality
```

スコアと、失敗またはエラーになったケースを確認してください。評価が完了しても、自動的に品質基準を満たしたことにはなりません。生成と採点にもモデル利用料金が発生します。チームメイトが変更を比較できるよう、秘密情報を含まない構成、データセット、採点基準をコミットしてください。 `azd ai agent optimize` は互換性のある評価をベースラインとして再利用できますが、候補を確認してから明示的にデプロイしてください。 [品質ゲートと移行](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) を参照してください。これは旧プロジェクトと CI 向けです。

#### 6&#46; CI/CD でワークフローを再利用する

が成功したら、 `azd up`を実行して、生成された GitHub Actions または Azure DevOps ワークフローを確認します。 `azd pipeline config` をランナーにインストールし、評価を実行する場合は `microsoft.foundry` もインストールします。 `azure.ai.evaluations` 生成されたチェックアウト、サインイン、環境設定を保持してください。インストールだけではパイプラインの認証は行われません。

ステージごとに個別の AZD 環境を使用し、パイプライン ID に必要なリソースと Foundry のアクセス許可を付与します。資格情報はパイプラインのシークレットに保管するか、フェデレーション ID を使用してください。評価アセットをコミットし、ID が参照先のデータセットや/評価器にアクセスできることを確認します。 [コースのパイプライン例](../chapter-08-production/production-ai-practices.md#cicd-pipeline-configuration) および [Foundry CI/CD ガイド](https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli).

#### を参照してください。

7&#46; 慎重にクリーンアップする <strong>この環境で作成した</strong>, 新しいプロジェクトの場合、 `azd down` に記載されているリソースを確認してから確定してください。リソース グループ内のすべてが削除されます。

既存の **プロジェクトの場合、**, `azd down` はプロジェクト、ホステッド エージェント、その他のリソースをそのまま残します。所有する不要なリソースだけを、 [クイックスタートのクリーンアップ手順](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources)に従って削除してください。この演習のクリーンアップのために、共有リソース グループを削除しないでください。

**完了チェック:** ローカルとクラウドの動作を制御する設定を説明し、ローカルとデプロイ済みの応答を示し、評価結果を確認し、クリーンアップ後にどのリソースが残るかを特定してください。

### オプション：Microsoft Foundry Skill でひな形を作成する

をインストールしてください。 [Microsoft Foundry Skill](https://learn.microsoft.com/azure/foundry/how-to/develop/use-microsoft-foundry-skill) をコーディング エージェントのホストにインストールしてから、別の空のフォルダーを開きます。コード デプロイ モードで基本的な Python Agent Framework Responses API サンプルをひな形から作成するよう依頼し、生成された `azure.yaml`を説明させ、サブスクリプション、リージョン、プロジェクト、モデルのデプロイを提案させます。 **Azure リソースを作成する前に承認を必須にし、**, ローカル テストを依頼して、デプロイの前に停止させてください。出力を確認し、準備ができてから上記のデプロイ手順を続行してください。

既存のプロジェクトでは、`--template`/`-t`が非推奨の`--manifest`/`-m`表記に置き換わります。フラグを変更しても、レガシーマニフェストやネストされたエージェント構成は移行されません。[AI CLI リファレンス](../chapter-08-production/production-ai-practices.md#initializing-agent-projects-with-azd-ai-agent-init)を参照してください。

### 単一コマンドでのデプロイ

```bash
# Deploy everything with one command
azd up

# Or deploy incrementally
azd provision  # Infrastructure only
azd deploy     # Application only

# For long-running AI app deployments in azd 1.23.11+
azd deploy --timeout 1800
```

### 環境別のデプロイ

```bash
# Development environment
azd env new development
azd env set AZURE_LOCATION eastus
azd env set ENVIRONMENT_TYPE dev
azd up

# Production environment
azd env new production
azd env set AZURE_LOCATION westus2
azd env set ENVIRONMENT_TYPE prod
azd env set AZURE_OPENAI_CAPACITY 100
azd up
```

## 監視と可観測性

### Application Insights の統合

```bicep
// Application Insights for AI application monitoring
resource applicationInsights 'Microsoft.Insights/components@2020-02-02' = {
  name: applicationInsightsName
  location: location
  kind: 'web'
  properties: {
    Application_Type: 'web'
    WorkspaceResourceId: logAnalyticsWorkspace.id
  }
}

// Custom metrics for AI operations
```

これは Insights リソースをプロビジョニングするものであり、テレメトリの計測機能ではありません。アプリがモデル呼び出しのアウトバウンド スパンを出力するようになったら、Application Insights Logs でこの例示クエリを実行してください（フィルターは実際のスパン名に合わせて調整してください）。

```kusto
dependencies
| where target contains "openai"
| summarize RequestCount = count(), AvgDuration = avg(duration),
    SuccessRate = countif(success == true) * 100.0 / count()
  by bin(timestamp, 5m)
```

### コストの監視

```bicep
// Supply the first day of the current UTC month, e.g. 2026-11-01T00:00:00Z.
param budgetStartDate string

// Budget alert for AI services
resource budget 'Microsoft.Consumption/budgets@2024-08-01' = {
  name: 'ai-services-budget'
  properties: {
    timePeriod: {
      startDate: budgetStartDate
    }
    timeGrain: 'Monthly'
    amount: 500
    category: 'Cost'
    notifications: {
      notification1: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 80
        contactEmails: [
          'admin@company.com'
        ]
      }
    }
  }
}
```

実在する受信者を指定し、請求スコープのアクセス許可を確認してください。予算はアラートを送信するものであり、支出上限ではありません。

## 🔐 セキュリティのベスト プラクティス

### マネージド ID の構成

```bicep
// Managed identity for the web application
resource webAppIdentity 'Microsoft.ManagedIdentity/userAssignedIdentities@2023-01-31' = {
  name: '${appName}-identity'
  location: location
}

// Assign OpenAI User role
resource openAIRoleAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  scope: openAIAccount
  name: guid(openAIAccount.id, webAppIdentity.id, 'Cognitive Services OpenAI User')
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '5e0bd9bd-7b93-4f28-af87-19fc36ad61bd')
    principalId: webAppIdentity.properties.principalId
    principalType: 'ServicePrincipal'
  }
}
```

### ネットワーク セキュリティ

このエンドポイントの断片では、プライベート DNS ゾーン/グループ、VNet リンク、アプリケーションの VNet 接続、明示的なパブリック アクセス ポリシーも必要です。プライベート エンドポイントを作成しただけでは、パブリック アクセスは無効になりません。

```bicep
// Private endpoints for AI services
resource openAIPrivateEndpoint 'Microsoft.Network/privateEndpoints@2023-04-01' = {
  name: '${openAIAccountName}-pe'
  location: location
  properties: {
    subnet: {
      id: virtualNetwork.properties.subnets[0].id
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

## パフォーマンスの最適化

### キャッシュ戦略

```yaml
# azure.yaml - Redis cache integration
services:
  api:
    project: ./api
    host: containerapp
    env:
      REDIS_CONNECTION_STRING: ${REDIS_CONNECTION_STRING}
      CACHE_TTL: "3600"
```

```bicep
// Existing Azure Cache for Redis example; use Azure Managed Redis for new designs.
resource redisCache 'Microsoft.Cache/redis@2023-04-01' = {
  name: redisCacheName
  location: location
  properties: {
    sku: {
      name: 'Basic'
      family: 'C'
      capacity: 1
    }
    enableNonSslPort: false
    minimumTlsVersion: '1.2'
  }
}
```

Azure Cache for Redis Basic/Standard/Premium は[廃止に向けた移行期間](https://learn.microsoft.com/azure/azure-cache-for-redis/retirement-faq)にあります。新しいデプロイには Azure Managed Redis を使用し、最新のテンプレート/認証ガイダンスに従ってください。キャッシュされた AI 応答は、認可、モデル/指示、データのバージョンでスコープを設定し、有効期限を設けてください。クエリ テキストだけを使ってプライベートな応答を共有しないでください。

### 自動スケーリングの構成

**部分的なリソース:** これらのスケール/イングレス設定を、マネージド環境、コンテナー イメージ、リソース制限を含む完全な Container App に統合してください。レプリカを増やしてもモデルのクォータは増えません。

```bicep
// Container App with auto-scaling
resource containerApp 'Microsoft.App/containerApps@2023-05-01' = {
  name: containerAppName
  location: location
  properties: {
    configuration: {
      ingress: {
        external: true
        targetPort: 8000
      }
    }
    template: {
      scale: {
        minReplicas: 1
        maxReplicas: 10
        rules: [
          {
            name: 'http-scaling'
            http: {
              metadata: {
                concurrentRequests: '30'
              }
            }
          }
        ]
      }
    }
  }
}
```

## よくある問題のトラブルシューティング

### 問題 1: OpenAI クォータ超過

**症状:**
- クォータ エラーでデプロイに失敗する
- アプリケーション ログに 429 エラーが記録される

**解決策:**
```bash
# Check current quota usage
az cognitiveservices usage list --location eastus

# Try a different region in a NEW disposable environment, not by moving resources
azd env new quota-region-test
azd env set AZURE_LOCATION westus2
azd up

# Alternative: select the ORIGINAL environment before reducing its capacity
# azd env select <original-environment>
azd env set AZURE_OPENAI_CAPACITY 10
azd provision
```

上記の容量変数は、それを使用するように配線されたカスタム テンプレートにのみ適用されます。RAG サンプルでは、`AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY`を使用してください。既存のリソースをその場で移動するために`AZURE_LOCATION`を変更しないでください。新しいリージョンには別の環境を作成し、移行/クリーンアップを計画してください。

### 問題 2: 認証エラー

**症状:**
- AI サービスの呼び出し時に 401/403 エラーが発生する
- 「アクセスが拒否されました」というメッセージが表示される

**解決策:**
```bash
# Verify role assignments
az role assignment list --scope /subscriptions/YOUR_SUB/resourceGroups/YOUR_RG

# Check managed identity configuration
az containerapp identity show --name YOUR_APP --resource-group YOUR_RG

# Validate Key Vault access
az keyvault secret show --vault-name YOUR_KV --name openai-api-key --query id -o tsv
```

### 問題 3: モデルのデプロイに関する問題

**症状:**
- デプロイでモデルを利用できない
- 特定のモデル バージョンでエラーが発生する

**解決策:**
```bash
# List available models by region
az cognitiveservices model list --location eastus

# Update model version in bicep template
# Check model capacity requirements
```

## テンプレートの例

これらは順番に実行するコマンドではなく、代替案です。それぞれ別の空のディレクトリで開始してください。明示的な`.`の宛先により、初期化は現在のディレクトリで行われます。指定しない場合、現在の AZD はシェルの作業ディレクトリを変更せずに、テンプレート名の子ディレクトリを作成することがあります。

### RAG チャット アプリケーション (Python)

<strong>リポジトリ</strong>: [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo)

<strong>サービス</strong>: Azure OpenAI + Azure AI Search + Azure Container Apps + Azure Blob Storage

<strong>説明</strong>: Azure AI Search による検索機能を備えた、ドキュメントに関する質問に答える RAG チャットのリファレンス アプリケーションです。使用前に、現在のサンプルでサポートされているモデル、オプション機能、コストに関するガイダンス、本番環境向けの強化策を確認してください。サンプルをデプロイしただけでは、アプリケーションが本番環境対応になるわけではありません。

**クイック スタート**:
```bash
azd init --template azure-search-openai-demo .
azd up
```

### RAG チャット アプリケーション (.NET)

<strong>リポジトリ</strong>: [azure-search-openai-demo-csharp](https://github.com/Azure-Samples/azure-search-openai-demo-csharp)

<strong>サービス</strong>: Azure OpenAI + Azure AI Search + Azure Container Apps + Semantic Kernel

<strong>説明</strong>: Python RAG チャット サンプルに相当する .NET/C# 版です。ASP.NET Core Minimal API と Blazor WebAssembly フロントエンドで構築されています。音声チャット、GPT-4o-mini のビジョン サポート、付属の .NET MAUI Blazor Hybrid デスクトップ/モバイル クライアントが含まれています。

**クイック スタート**:
```bash
azd init --template azure-search-openai-demo-csharp .
azd up
```

### RAG チャット アプリケーション (Java)

<strong>リポジトリ</strong>: [azure-search-openai-demo-java](https://github.com/Azure-Samples/azure-search-openai-demo-java)

<strong>サービス</strong>: Azure OpenAI + Azure AI Search + Azure Container Apps / AKS + Langchain4J + Azure Cosmos DB

<strong>説明</strong>: AI オーケストレーションに Langchain4J を使用する、RAG チャット サンプルの Java 版です。マイクロサービスのイベント駆動型アーキテクチャ、複数の検索戦略 (テキスト、ベクトル、ハイブリッド)、Azure Document Intelligence を使ったドキュメントのアップロードに対応し、Azure Container Apps または Azure Kubernetes Service のいずれにもデプロイできます。

**クイック スタート**:
```bash
azd init --template azure-search-openai-demo-java .
azd up
```

### Microsoft Foundry を使用したエンタープライズ小売業向け Copilot

<strong>リポジトリ</strong>: [contoso-chat](https://github.com/Azure-Samples/contoso-chat)

<strong>サービス</strong>: Azure OpenAI + Microsoft Foundry + Prompty + Azure AI Search + Azure Container Apps + Azure Cosmos DB

<strong>説明</strong>: Microsoft Foundry と Prompty を使用した、エンドツーエンドの小売業向け RAG Copilot です。Contoso Outdoor の小売業者チャットボットで、製品カタログと顧客の注文データに基づいた応答を生成します。完全な GenAIOps ワークフローを実演します。Prompty でプロトタイプを作成し、AI 支援評価ツールで評価し、AZD を介して Container Apps にデプロイします。

**クイック スタート**:
```bash
azd init --template contoso-chat .
azd up
```

### クリエイティブ ライティング マルチエージェント アプリケーション

<strong>リポジトリ</strong>: [contoso-creative-writer](https://github.com/Azure-Samples/contoso-creative-writer)

<strong>サービス</strong>: Azure OpenAI + Azure AI Agent Service + Bing Grounding + Azure AI Search + Azure Container Apps

<strong>説明</strong>: Prompty を使った AI エージェントのオーケストレーションを実演するマルチエージェント サンプルです。リサーチ エージェント (Azure AI Agent Service の Bing Grounding)、製品エージェント (Azure AI Search)、ライター エージェント、エディター エージェントが連携して、十分に調査された記事を作成します。GitHub Actions での評価を含む CI/CD も備えています。

**クイック スタート**:
```bash
azd init --template contoso-creative-writer .
azd up
```

### サーバーレス RAG チャット (JavaScript/TypeScript)

<strong>リポジトリ</strong>: [serverless-chat-langchainjs](https://github.com/Azure-Samples/serverless-chat-langchainjs)

<strong>サービス</strong>: Azure OpenAI + Azure Functions + Azure Static Web Apps + Azure Cosmos DB for NoSQL + LangChain.js

<strong>説明</strong>: API に Azure Functions、ホスティングに Azure Static Web Apps を使用する、LangChain.js ベースの完全なサーバーレス RAG チャットボットです。Azure Cosmos DB をベクトル ストアとチャット履歴データベースの両方として使用します。Ollama を使ったローカル開発に対応しており、無料でテストできます。

**クイック スタート**:
```bash
azd init --template serverless-chat-langchainjs .
azd up
```

### Chat with Your Data ソリューション アクセラレータ

<strong>リポジトリ</strong>: [chat-with-your-data-solution-accelerator](https://github.com/Azure-Samples/chat-with-your-data-solution-accelerator)

<strong>サービス</strong>: Microsoft Foundry + Azure Container Apps (web/API/ingestion) + Cosmos DB を使用した Azure AI Search、または pgvector を使用した PostgreSQL

<strong>説明</strong>: 引用付きのドキュメントに基づくチャット アクセラレータです。現在のサンプルでは、React フロントエンド、FastAPI バックエンド、Functions 取り込みワーカーを Container Apps 上でホストします。オーケストレーターには Agent Framework と LangGraph の選択肢があります。データベース/検索オプションはデプロイ時に選択します。本番環境向けの完成済みシステムではなく、出発点となるものです。以前の App Service、Semantic Kernel、Prompt Flow のバージョンが現在の既定構成を表していると想定しないでください。

**クイック スタート**:
```bash
azd init --template chat-with-your-data-solution-accelerator .
azd up
```

### AI Travel Agents — マルチエージェント MCP オーケストレーション

<strong>リポジトリ</strong>: [azure-ai-travel-agents](https://github.com/Azure-Samples/azure-ai-travel-agents)

<strong>サービス</strong>: Azure OpenAI + Microsoft Foundry + Azure Container Apps + MCP Servers (.NET、Python、Java、TypeScript)

<strong>説明</strong>: 3 つのフレームワーク (LangChain.js、LlamaIndex.TS、Microsoft Agent Framework) を使用したマルチエージェント AI オーケストレーションのリファレンス アプリケーションです。4 つの言語で実装された MCP (Model Context Protocol) サーバーを、OpenTelemetry による監視機能付きのサーバーレス Azure Container Apps としてデプロイします。

**クイック スタート**:
```bash
azd init --template azure-ai-travel-agents .
azd up
```

> <strong>その他のテンプレートを見る</strong>: [Awesome AZD AI Template Gallery](https://azure.github.io/awesome-azd/?tags=ai)にアクセスして、言語やシナリオ別の現在利用可能なテンプレートを確認してください。リンク先の各例は外部リポジトリであり、このコースに付属するローカルの例ではありません。デプロイする前に、現在の前提条件と本番環境向けガイダンスを確認してください。

## 次のステップ

1. <strong>サンプルを試す</strong>: ユース ケースに合った事前構築済みテンプレートから始める
2. <strong>ニーズに合わせてカスタマイズする</strong>: インフラストラクチャとアプリケーション コードを変更する
3. <strong>監視を追加する</strong>: 包括的な可観測性を実装する
4. <strong>コストを最適化する</strong>: 予算に合わせて構成を微調整する
5. <strong>デプロイを保護する</strong>: エンタープライズ セキュリティ パターンを実装する
6. <strong>本番環境に向けてスケーリングする</strong>: マルチリージョンと高可用性の機能を追加する

## 🎯 実践演習

### 演習 1: Microsoft Foundry Models チャット アプリをデプロイする (30 分)
<strong>目標</strong>: AI チャットのリファレンス アプリケーションをデプロイしてテストする

```bash
# Initialize template
mkdir ai-chat-demo && cd ai-chat-demo
azd init --template azure-search-openai-demo .

# Set environment variables
azd env set AZURE_LOCATION eastus2
azd env set AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY 30

# Deploy
azd up

# Test the application
azd show
# Open the web endpoint shown; do not assume a service name/JSON shape.

# Monitor AI operations
azd monitor

# Review the listed resources and confirm cleanup
azd down
```

**成功基準:**
- [ ] クォータ エラーなしでデプロイが完了する
- [ ] ブラウザーでチャット インターフェイスにアクセスできる
- [ ] 質問して AI による回答を得られる
- [ ] Application Insights にテレメトリ データが表示される
- [ ] リソースを正常にクリーンアップできる

**コスト:** デプロイ前に、サンプルの最新のコスト ガイドと選択した SKU を確認してください。リソースを削除するまで課金は継続されます。すべての構成に適用される固定の 30 分間の見積もりはありません。

### 演習 2: マルチモデル デプロイを構成する (45 分)
<strong>目標</strong>: 異なる構成で複数の AI モデルをデプロイする

**開始点:** 既存の Azure OpenAI アカウントと、このファイルを呼び出せる AZD リソース グループ モジュールを用意します。エディターを使って、次の内容で`infra/ai-models.bicep`を作成してください。`infra/`の下に置いただけで自動的にデプロイされるわけではありません。

```bicep
param openAiAccountName string

resource openAi 'Microsoft.CognitiveServices/accounts@2023-05-01' existing = {
  name: openAiAccountName
}

// gpt-4.1-mini for general chat
resource gpt4omini 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAi
  name: 'gpt-4.1-mini'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'gpt-4.1-mini'
      version: '2025-04-14'
    }
  }
  sku: {
    name: 'Standard'
    capacity: 30
  }
}

// Text embedding for search
resource embedding 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAi
  name: 'text-embedding-3-large'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'text-embedding-3-large'
      version: '1'
    }
  }
  sku: {
    name: 'Standard'
    capacity: 50
  }
  dependsOn: [gpt4omini]
}
```

アカウントを所有するリソース グループ スコープのモジュールから、モジュール呼び出しを追加してください (シンボル名は実際のアカウントに合わせて調整してください)。

```bicep
module additionalModels 'ai-models.bicep' = {
  name: 'additional-models'
  params: {
    openAiAccountName: openAIAccount.name
  }
}
```

両方のモジュールで同じデプロイを宣言しないでください。AZD エントリ ポイントがサブスクリプション スコープの場合は、リソース グループ スコープの子モジュールからこれを呼び出し、相対パスを調整してください。これを含むモジュールを`az bicep build --file <path-to-containing-module>`でビルドしてから、次の手順に進みます。

```bash
azd provision
az cognitiveservices account deployment list \
  --name YOUR_OPENAI_ACCOUNT --resource-group YOUR_RG \
  --query "[].{deployment:name,model:properties.model.name,version:properties.model.version,capacity:sku.capacity}" -o table
```

**成功基準:**
- [ ] 複数のモデルが正常にデプロイされる
- [ ] 異なる容量設定が適用される
- [ ] API 経由でモデルにアクセスできる
- [ ] アプリケーションから両方のモデルを呼び出せる

### 演習 3: コスト監視を実装する (20 分)
<strong>目標</strong>: 予算アラートとコスト追跡を設定する

**開始点:** 上記の予算パターンと、リソース グループ スコープのインフラストラクチャ モジュールを用意します。エディターを使ってこのリソースを追加し、パラメーター マッピングから`budgetStartDate`を渡してください (すでに宣言されている場合はパラメーターを重複させないでください)。受信者を置き換え、予算を書き込むアクセス許可があることを確認してください。

```bicep
param budgetStartDate string
resource budget 'Microsoft.Consumption/budgets@2024-08-01' = {
  name: 'ai-monthly-budget'
  properties: {
    timePeriod: {
      startDate: budgetStartDate
    }
    timeGrain: 'Monthly'
    amount: 200
    category: 'Cost'
    notifications: {
      notification1: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 80
        contactEmails: ['your-email@example.com']
      }
      notification2: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 100
        contactEmails: ['your-email@example.com']
      }
    }
  }
}
```

```bash
# Deploy budget alert
azd provision

# Verify the budget at its resource-group scope
az rest --method get \
  --url "https://management.azure.com/subscriptions/YOUR_SUB/resourceGroups/YOUR_RG/providers/Microsoft.Consumption/budgets/ai-monthly-budget?api-version=2024-08-01"
```

期待される結果: 応答に`amount: 200`、両方のしきい値、受信者が含まれます。実際の料金はポータルの Cost Management で確認してください。コスト データの反映には時間がかかり、短時間の演習中にアラートが発生するとは限りません。

**成功基準:**
- [ ] Azure で予算アラートが作成されている
- [ ] メール通知が構成されている
- [ ] Azure Portal でコスト データを表示できる
- [ ] 予算のしきい値が適切に設定されている

## 💡 よくある質問

<details>
<summary><strong>開発中に Microsoft Foundry Models のコストを削減するにはどうすればよいですか?</strong></summary>

1. <strong>価格を確認する</strong>: Azure OpenAI モデルに、どの環境にも適用される月間 50,000 トークンの無料枠はありません
2. <strong>容量を適正化する</strong>: これらの Standard テキスト モデルでは、容量`10`は通常 10 TPM ではなく 10,000 TPM を表します。このレート制限を下げても、トークン単価は下がりません
3. **azd down を使用する**: 積極的に開発していないときは、使い捨てのリソースを削除します (これは割り当て解除ではありません)
4. <strong>応答をキャッシュする</strong>: 繰り返し行われるクエリに Redis キャッシュを実装する
5. **プロンプト エンジニアリングを使用する**: 効率的なプロンプトでトークンの使用量を減らす

```bash
# Development configuration
azd env set AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY 10
azd provision
# Caching requires application code and infrastructure; no universal AZD toggle.
```
</details>

<details>
<summary><strong>Microsoft Foundry Models と OpenAI API の違いは何ですか?</strong></summary>

**Microsoft Foundry Models**:
- エンタープライズ セキュリティとコンプライアンス
- プライベート ネットワークとの統合
- SLA の保証
- マネージド ID 認証
- より高いクォータを利用可能

**OpenAI API**: 独自のモデル利用可能状況、価格、認証、エンタープライズ接続オプションを持つ、別個のプロバイダー/API サービスです。常にパブリック インターネット専用である、またはモデルが常に最初にリリースされると想定せず、現在のサービスを比較してください。

組織の要件に基づいて選択してください。このコースにある Azure 固有のマネージド ID とプライベート リンクの例は、Azure でホストされるサービスに適用されるものであり、Foundry カタログ内のすべてのモデル/プロバイダーに適用されるわけではありません。
</details>

<details>
<summary><strong>Microsoft Foundry Models のクォータ超過エラーにはどう対処すればよいですか?</strong></summary>

```bash
# Check current quota
az cognitiveservices usage list --location eastus2

# Try different region
azd env new quota-region-test
azd env set AZURE_LOCATION westus2
azd up

# Alternative: select the original environment before reducing capacity
# azd env select <original-environment>
azd env set AZURE_OPENAI_CAPACITY 10
azd provision

# Request quota increase
# Go to Azure Portal > Quotas > Request increase
```
</details>

<details>
<summary><strong>Microsoft Foundry Models で独自のデータを使用できますか?</strong></summary>

はい! RAG (Retrieval Augmented Generation) には **Azure AI Search** を使用します。

```yaml
# azure.yaml
services:
  ai:
    project: ./api
    host: containerapp
    env:
      AZURE_SEARCH_ENDPOINT: ${AZURE_SEARCH_ENDPOINT}
      AZURE_SEARCH_INDEX: ${AZURE_SEARCH_INDEX}
      AZURE_OPENAI_ENDPOINT: ${AZURE_OPENAI_ENDPOINT}
```

[azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) テンプレートを参照してください。
</details>


<summary><strong>AIモデルのエンドポイントを保護するにはどうすればよいですか？</strong></summary>

<strong>ベストプラクティス</strong>:
1. マネージド ID を使用する（API キーは使用しない）
2. プライベート エンドポイントを有効にする
3. ネットワーク セキュリティ グループを構成する
4. レート制限を実装する
5. シークレットには Azure Key Vault を使用する

```bicep
// Managed Identity authentication
resource webAppIdentity 'Microsoft.ManagedIdentity/userAssignedIdentities@2023-01-31' = {
  name: 'web-identity'
  location: location
}

resource openAIRoleAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  scope: openAIAccount
  name: guid(openAIAccount.id, webAppIdentity.id)
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '5e0bd9bd-7b93-4f28-af87-19fc36ad61bd')
    principalId: webAppIdentity.properties.principalId
  }
}
```
</details>

## コミュニティとサポート

- **Microsoft Foundry Discord**: [#Azure チャンネル](https://discord.gg/microsoft-azure)
- **AZD GitHub**: [課題とディスカッション](https://github.com/Azure/azure-dev)
- **Microsoft Learn**: [公式ドキュメント](https://learn.microsoft.com/azure/ai-studio/)
- **エージェント スキル**: [skills.sh の Microsoft Foundry スキル](https://skills.sh/microsoft/github-copilot-for-azure/microsoft-foundry) - `npx skills add microsoft/github-copilot-for-azure` を使って、エディターに Azure + Foundry エージェント スキルをインストールします

---

**章のナビゲーション:**
- **📚 コースのホーム**: [初心者向け AZD](../../README.md)
- **📖 現在の章**: 第 2 章 - AI ファースト開発
- **⬅️ 前の章**: [第 1 章: 最初のプロジェクト](../chapter-01-foundation/first-project.md)
- **➡️ 次へ**: [AI エージェント](agents.md)
- **🚀 次の章**: [第 3 章: 構成](../chapter-03-configuration/configuration.md)

**お困りですか？** コミュニティのディスカッションに参加するか、リポジトリで課題を作成してください。Azure AI + AZD コミュニティが皆さんの成功をサポートします！

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->