# AZD初心者向け：体系的な学習の道のり

![AZD-for-beginners](../../translated_images/ja/azdbeginners.5527441dd9f74068.webp) 

[![GitHubのウォッチャー](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![GitHubのフォーク](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![GitHubのスター](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![Azure Discord](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### 自動翻訳 (常に最新)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[アラビア語](../ar/README.md) | [ベンガル語](../bn/README.md) | [ブルガリア語](../bg/README.md) | [ビルマ語 (ミャンマー)](../my/README.md) | [中国語 (簡体字)](../zh-CN/README.md) | [中国語 (繁体字、香港)](../zh-HK/README.md) | [中国語 (繁体字、マカオ)](../zh-MO/README.md) | [中国語 (繁体字、台湾)](../zh-TW/README.md) | [クロアチア語](../hr/README.md) | [チェコ語](../cs/README.md) | [デンマーク語](../da/README.md) | [オランダ語](../nl/README.md) | [エストニア語](../et/README.md) | [フィンランド語](../fi/README.md) | [フランス語](../fr/README.md) | [ドイツ語](../de/README.md) | [ギリシャ語](../el/README.md) | [ヘブライ語](../he/README.md) | [ヒンディー語](../hi/README.md) | [ハンガリー語](../hu/README.md) | [インドネシア語](../id/README.md) | [イタリア語](../it/README.md) | [日本語](./README.md) | [カンナダ語](../kn/README.md) | [クメール語](../km/README.md) | [韓国語](../ko/README.md) | [リトアニア語](../lt/README.md) | [マレー語](../ms/README.md) | [マラヤーラム語](../ml/README.md) | [マラーティー語](../mr/README.md) | [ネパール語](../ne/README.md) | [ナイジェリア・ピジン語](../pcm/README.md) | [ノルウェー語](../no/README.md) | [ペルシア語 (ファルシー語)](../fa/README.md) | [ポーランド語](../pl/README.md) | [ポルトガル語 (ブラジル)](../pt-BR/README.md) | [ポルトガル語 (ポルトガル)](../pt-PT/README.md) | [パンジャーブ語 (グルムキー文字)](../pa/README.md) | [ルーマニア語](../ro/README.md) | [ロシア語](../ru/README.md) | [セルビア語 (キリル文字)](../sr/README.md) | [スロバキア語](../sk/README.md) | [スロベニア語](../sl/README.md) | [スペイン語](../es/README.md) | [スワヒリ語](../sw/README.md) | [スウェーデン語](../sv/README.md) | [タガログ語 (フィリピン語)](../tl/README.md) | [タミル語](../ta/README.md) | [テルグ語](../te/README.md) | [タイ語](../th/README.md) | [トルコ語](../tr/README.md) | [ウクライナ語](../uk/README.md) | [ウルドゥー語](../ur/README.md) | [ベトナム語](../vi/README.md)

> **ローカルにクローンする?**
>
> このリポジトリには50以上の言語への翻訳が含まれているため、ダウンロードサイズが大幅に増加します。翻訳を除いてクローンするには、スパースチェックアウトを使用します。
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> これで、ダウンロードを大幅に高速化しながら、コースを完了するために必要なものをすべて取得できます。
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 azdの最新情報

> **サンプル検証の基準 (2026-12-10):** 最新の安定版コアリリースは
> [azd 1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
> このリリースでは、環境変数の置換時に引用符、バックスラッシュ、
> BicepおよびTerraformのパラメーター内の改行が保持されるようになりました。既存のパイプラインでは再実行して/BicepおよびTerraformのパラメーター
> `azd pipeline config` 生成された変更を確認してください。新しい
> `azd infra generate` 拡張機能プロバイダーのサポートは引き続き <strong>プレビュー段階です</strong>.
> 実際に [確認されたサンプル検証記録](examples/VALIDATION.md) を確認してください。リリースのレビューは、クラウドへのデプロイが成功した証拠ではありません。
> 実際に

### 12月のサンプル検証が学習に意味すること

まずは [4つのローカルアプリケーションサンプル](examples/README.md)から始めましょう。これらには
日付付きのAzure環境での検証証跡があります。小売在庫と埋め込みの呼び出しも
成功しましたが、複数リージョンの小売環境全体のデプロイは引き続きブロックされています。
そのコンテナーはプレースホルダーであり、動作するマルチエージェントアプリケーションではありません。

Bookwormの完全版 [開発コンテナーイメージは](docs/chapter-01-foundation/dev-containers.md)
ビルドできます。検証ネットワークでは、既定の作成後処理で公開PyPIへのTLS接続に失敗しました。証明書を明示的に検証するミラーを使用するとセットアップが完了しました。固定された
10個の外部リポジトリでは、コンポーネントのビルドテスト20件のうち11件が完了し、9件は
引き続きブロックされています。これらの結果は、外部のAzure環境へのデプロイを保証するものではありません。/これらの結果は、外部のAzure環境へのデプロイを保証するものではありません。
これらの結果は、外部のAzure環境へのデプロイを保証するものではありません。
練習の進め方には [学習ガイド](resources/study-guide.md) を、正確な証拠と制限事項には
[検証記録](examples/VALIDATION.md) を参照してください。

> 📌 **FoundryのGAに関する更新 (2026-11-09):** 2026年11月5日に発表された **`microsoft.foundry` 1.0バンドルが一般提供開始**, 2026年11月5日に発表されました。 [2026年11月5日](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)。 **`azd >= 1.37.0`** を使用し、 `azd ext install microsoft.foundry`とともにインストールしてください。 [ホステッドエージェントのチュートリアル](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) でセットアップ、ローカルテスト、デプロイの手順を確認できます。この更新は公開されているガイダンスに基づくもので、Azureへのライブデプロイに基づくものではありません。バンドルのGA化によって、すべてのオプション機能、拡張機能、SDKが一般提供になるわけではありません。

Azure Developer CLIは、サポート対象のホスト、テンプレート、拡張機能を通じて、Webアプリ、API、AIエージェントなど、さまざまな種類のアプリケーションに対応しています。

これが意味することは次のとおりです。

- **Foundry開発向けGAバンドル.** `microsoft.foundry` をインストールすると、エージェント、プロジェクト、Agent Inspectorなどの7つのコア拡張機能がインストールされます。エージェントのコードとデプロイ設定は `azure.yaml`.
- **まずローカルでテストし、その後コードをデプロイ.** を使用して `azd ai agent init --deploy-mode code`, `azd provision`、 `azd ai agent run` を使用してローカルの要求と応答を調べます。その後、 `azd deploy` を使用すると、ローカルでコンテナーをビルドせずにFoundry上でリモートビルドできます。
- **品質の測定は個別に実施.** をインストールして **`azure.ai.evaluations`** 、 `azd ai eval generate`, `init`と `run start`を利用できます。これらはバンドルには含まれていません。レビュー済みのデータセットと評価基準をコードとともに管理してください。以前のプロジェクトについては、 [評価と最適化の移行ガイド](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **CI/CDで構成を再利用/／CD.** が成功した後、 `azd up`を使用してパイプラインを構成します。 `azd pipeline config`ランナーにバンドルをインストールし、生成された認証情報と環境設定を保持してください。
- **日々の基本操作がよりスムーズに.** 最近のリリースでは、 `azd init` 冪等性を持たせ、 (安全に再実行できるようにし、)古いトークンを自動的に `azd auth login` 消去するようにしたほか、親切な `azd tool` 初回セットアップのプロンプトを追加しました。
- **コアのワークフローは変わっていません.** ToDoアプリ、マイクロサービス、マルチエージェントAIソリューションのいずれをデプロイする場合も、コマンドは同じです。

> **Aspireユーザーへのお知らせ:** Microsoftは現在、この製品を単に **Aspire** (（以前は「.NET Aspire」）)と呼んでいます。azdのAspireサポートに変更はなく、名称のみが更新されました。

以前にazdを使ったことがある方にとって、AIサポートは自然な拡張機能であり、別のツールや上級者向けの学習コースではありません。初めての方は、あらゆる用途に使える1つのワークフローを学べます。

---

## 🚀 Azure Developer CLI (azd)?

**Azure Developer CLI（ (azd)** ）は、Azureへのアプリケーションのデプロイを簡単にする、開発者に使いやすいコマンドラインツールです。多数のAzureリソースを手作業で作成して接続する代わりに、1つのコマンドでアプリケーション全体をデプロイできます。

### の魔法 `azd up`

```bash
# This single command does everything:
# ✅ Creates all Azure resources  
# ✅ Configures networking and security
# ✅ Builds your application code
# ✅ Deploys to Azure
# ✅ Gives you a working URL
azd up
```

テンプレートには、アプリケーションとインフラストラクチャの構成が含まれています。デプロイを成功させるには、サポート対象のサービス、/モデル、十分なクォータとアクセス許可、正しい入力値、およびデプロイ済みアプリケーションの検証が引き続き必要です。 `azd up` を使えば、テンプレートが自動的にセキュア、コンプライアンス準拠、本番環境対応になるわけではありません。

---

## ❓ Azure Developer CLIとAzure CLIの違いとは？

初心者から最もよく寄せられる質問です。簡単に言うと、次のとおりです。

| 機能 | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| <strong>目的</strong> | 個々のAzureリソースを管理 | アプリケーション全体をデプロイ |
| <strong>考え方</strong> | インフラストラクチャ重視 | アプリケーション重視 |
| <strong>例</strong> | `az webapp create --name myapp...` | `azd up` |
| <strong>学習曲線</strong> | Azureサービスの知識が必要 | アプリのことだけ分かればよい |
| <strong>最適な用途</strong> | DevOps、インフラストラクチャ | 開発者、プロトタイプ作成 |

### 簡単なたとえ

- **Azure CLI** は家を建てるための工具一式、つまりハンマー、のこぎり、釘を持っているようなものです。何でも作れますが、建築の知識が必要です。
- **Azure Developer CLI** は建築業者に依頼するようなものです。作りたいものを伝えれば、建築を任せられます。

### それぞれを使う場面

| 状況 | 使用するもの |
|----------|----------|
| 「Webアプリをすぐにデプロイしたい」 | `azd up` |
| 「ストレージアカウントだけ作成したい」 | `az storage account create` |
| 「AIアプリケーション全体を構築している」 | `azd init --template azure-search-openai-demo` |
| 「特定のAzureリソースをデバッグしたい」 | `az resource show` |
| 「構成済みの本番環境にデプロイしたい」 | 実行前に構成、アクセス権、コスト、運用上のゲートを確認してください `azd up --environment production` |

### これらは連携して動作します!

AZDとAzure CLIでは、認証と構成が別々です。AZDには `azd auth login` を使用し、 `az login` フックまたは診断コマンドでAzure CLIが明示的に必要な場合は、それを使用してください。両方を併用できます。
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 Awesome AZDでテンプレートを探す

ゼロから始める必要はありません! **Awesome AZD** は、すぐにデプロイできるテンプレートを集めたコミュニティコレクションです。

| リソース | 説明 |
|----------|-------------|
| 🔗 [**Awesome AZDギャラリー**](https://azure.github.io/awesome-azd/) | ワンクリックでデプロイできる200以上のテンプレートを閲覧 |
| 🔗 [<strong>テンプレートを投稿</strong>](https://github.com/Azure/awesome-azd/issues) | 独自のテンプレートをコミュニティに提供 |
| 🔗 [**GitHubリポジトリ**](https://github.com/Azure/awesome-azd) | スターを付けてソースを確認 |

### Awesome AZDの人気AIテンプレート

各テンプレートは専用の空のディレクトリで1つ選んでください。以下のコマンドは代替手段です。末尾の `.` は、そのディレクトリを初期化します。

```bash
# RAG Chat with Microsoft Foundry Models + AI Search
azd init --template azure-search-openai-demo .

# Quick AI Chat Application
azd init --template openai-chat-app-quickstart .

# AI Agents with Foundry Agents
azd init --template get-started-with-ai-agents .
```

---

## 🎯 3つのステップで始める

始める前に、デプロイするテンプレートに合わせてマシンの準備ができていることを確認してください。

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

必須項目のチェックに失敗した場合は、まず問題を修正してからクイックスタートに進んでください。

### ステップ1：AZDをインストール (2分)

**Windows:**
```powershell
winget install microsoft.azd
```

**macOS:**
```bash
brew tap azure/azd && brew install azd
```

**Linux:**
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

### ステップ2：AZDの認証

```bash
# Optional if you plan to use Azure CLI commands directly in this course
az login

# Required for AZD workflows
azd auth login
```

どちらが必要か分からない場合は、 [インストールとセットアップ](docs/chapter-01-foundation/installation.md#authentication-setup).

### ステップ 3: 最初のアプリをデプロイする

```bash
# From a checkout of this repository; Docker must be running
cd examples/container-app/simple-flask-api

# Review and create the sample's resources
azd up

# Verify the deployed application
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

期待される結果: HTTP 200 と `"status": "healthy"`が表示されます。デプロイ完了メッセージだけでは、アプリケーションが動作している証拠にはなりません。古い
テンプレートはアーカイブされています。このクイックスタートでは、メンテナンスされているローカルサンプルを使用してください。 `todo-nodejs-mongo`
このクイックスタートでは、メンテナンスされているローカルサンプルを使用してください。

### クリーンアップ (忘れずに!)

```bash
# Review the resources before confirming their removal
azd down
```

選択したサンプルのディレクトリからクリーンアップを実行し、確定する前に環境
とリソースグループが正しいことを確認してください。Azure で削除を確認しましょう。削除を送信しただけでは、
削除が完了したことにはなりません。再利用される Foundry リソースと Retail ARM
デプロイには、それぞれ個別の [クリーンアップ確認](examples/README.md#cleanup).
資格情報、プライベートアカウントの/リソース識別子、環境ダンプは
コミット、イシュー、プルリクエストに含めないでください。

---

## 📚 このコースの利用方法

このコースは、 <strong>段階的に学習できるように</strong> 設計されています。無理のないところから始めて、少しずつ進めましょう。

| 経験レベル | こちらから開始 |
|-----------------|------------|
| **Azure は初めて** | [第 1 章: 基礎](#-chapter-1-foundation--quick-start) |
| **Azure は知っているが、AZD は初めて** | [第 1 章: 基礎](#-chapter-1-foundation--quick-start) |
| **AI アプリをデプロイしたい** | [第 2 章: AI ファースト開発](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| <strong>実践的な練習をしたい</strong> | [🎓 対話型ワークショップ](workshop/README.md) — 3～4 時間のガイド付きラボ |
| <strong>本番環境のパターンが必要</strong> | [第 8 章: 本番環境とエンタープライズ](#-chapter-8-production--enterprise-patterns) |

### クイックセットアップ

1. <strong>このリポジトリをフォークする</strong>: [![GitHub フォーク](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. <strong>クローンする</strong>: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. <strong>サポートを受ける</strong>: [Azure Discord コミュニティ](https://discord.com/invite/ByRwuEEgH4)

> **ローカルにクローンする場合?**

> このリポジトリには 50 以上の言語への翻訳が含まれているため、ダウンロードサイズが大きくなっています。翻訳を除外してクローンするには、スパースチェックアウトを使用してください:
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> これで、ダウンロードを大幅に高速化しながら、コースの完了に必要なものをすべて取得できます。


## コース概要

Azure Developer CLI (azd) を、段階的に学習できるよう構成された各章を通して習得します。 **Microsoft Foundry との統合による AI アプリケーションのデプロイに特に重点を置いています。.**

### 現代の開発者にこのコースが不可欠な理由

AI ワークロードをデプロイする開発者には、次のようなガイダンスがよく必要になります:
- 複雑なマルチサービス AI アーキテクチャ
- 本番環境における AI デプロイのベストプラクティス  
- Azure AI サービスの統合と構成
- AI ワークロードのコスト最適化
- AI 固有のデプロイ問題のトラブルシューティング

### 学習目標

この体系的なコースを修了すると、次のことができるようになります:
- **AZD の基礎を習得する**: 基本概念、インストール、構成
- **AI アプリケーションをデプロイする**: AZD を Microsoft Foundry サービスとともに使用する
- **Infrastructure as Code を実装する**: Bicep テンプレートで Azure リソースを管理する
- <strong>デプロイのトラブルシューティングを行う</strong>: 一般的な問題を解決し、問題をデバッグする
- <strong>本番環境向けに最適化する</strong>: セキュリティ、スケーリング、監視、コスト管理
- <strong>マルチエージェントソリューションを構築する</strong>: 複雑な AI アーキテクチャをデプロイする

## 開始前に: アカウント、アクセス権、前提条件

第 1 章を始める前に、以下の準備ができていることを確認してください。このガイドの後半にあるインストール手順は、これらの基本事項がすでに整っていることを前提としています。

- **Azure サブスクリプション**: 職場または個人の既存のサブスクリプションを使用するか、 [無料試用版](https://aka.ms/azurefreetrial) を作成して始めることができます。
- **Azure リソースを作成する権限**: ほとんどの演習では、対象のサブスクリプションまたはリソースグループに少なくとも <strong>共同作成者</strong> アクセス権が必要です。一部の章では、リソースグループ、マネージド ID、RBAC 割り当てを作成できることも前提としています。
- [**GitHub アカウント**](https://github.com): リポジトリのフォーク、自分の変更の追跡、ワークショップでの GitHub Codespaces の利用に役立ちます。
- <strong>テンプレートの実行に必要なもの</strong>: テンプレートによっては、Node.js、Python、Java、Docker などのローカルツールが必要です。不足しているツールを早めに確認できるよう、開始前にセットアップ検証ツールを実行してください。
- <strong>基本的なターミナル操作の知識</strong>: 専門家である必要はありませんが、次のようなコマンドを実行できる程度には慣れておく必要があります: `git clone`, `azd auth login`や `azd up`.

> **エンタープライズサブスクリプションを使用する場合?**
> Azure 環境が管理者によって管理されている場合、使用予定のサブスクリプションまたはリソースグループにリソースをデプロイできるか、事前に確認してください。できない場合は、開始前にサンドボックスサブスクリプションまたは共同作成者アクセスを依頼してください。

> **Azure を初めて使う方?**
> Azure の無料試用版または従量課金制サブスクリプションを https://aka.ms/azurefreetrial 利用すれば、テナントレベルの承認を待たずに、演習を最初から最後まで完了できます。

## 🗺️ コースマップ: 章別クイックナビゲーション

各章には、学習目標、クイックスタート、演習をまとめた専用の README があります:

| 章 | トピック | レッスン | 所要時間 | 難易度 |
|---------|-------|---------|----------|------------|
| **[第 1 章: 基礎](docs/chapter-01-foundation/README.md)** | はじめに | [AZD の基本](docs/chapter-01-foundation/azd-basics.md) &#124; [インストール](docs/chapter-01-foundation/installation.md) &#124; [最初のプロジェクト](docs/chapter-01-foundation/first-project.md) | 30～45 分 | ⭐ |
| **[第 2 章: AI 開発](docs/chapter-02-ai-development/README.md)** | AI ファーストアプリ | [Foundry の統合](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [AI エージェント](docs/chapter-02-ai-development/agents.md) &#124; [モデルのデプロイ](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [ワークショップ](docs/chapter-02-ai-development/ai-workshop-lab.md) | 1～2 時間 | ⭐⭐ |
| **[第 3 章: 構成](docs/chapter-03-configuration/README.md)** | 認証とセキュリティ | [構成](docs/chapter-03-configuration/configuration.md) &#124; [認証とセキュリティ](docs/chapter-03-configuration/authsecurity.md) | 45～60 分 | ⭐⭐ |
| **[第 4 章: インフラストラクチャ](docs/chapter-04-infrastructure/README.md)** | IaC とデプロイ | [デプロイガイド](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [プロビジョニング](docs/chapter-04-infrastructure/provisioning.md) | 1～1.5 時間 | ⭐⭐⭐ |
| **[第 5 章: マルチエージェント](docs/chapter-05-multi-agent/README.md)** | AI エージェントソリューション | [小売シナリオ](examples/retail-scenario.md) &#124; [連携パターン](docs/chapter-06-pre-deployment/coordination-patterns.md) | 2～3 時間 | ⭐⭐⭐⭐ |
| **[第 6 章: デプロイ前](docs/chapter-06-pre-deployment/README.md)** | 計画と検証 | [事前チェック](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [容量計画](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [SKU の選択](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [App Insights](docs/chapter-06-pre-deployment/application-insights.md) | 1 時間 | ⭐⭐ |
| **[第 7 章: トラブルシューティング](docs/chapter-07-troubleshooting/README.md)** | デバッグと修正 | [一般的な問題](docs/chapter-07-troubleshooting/common-issues.md) &#124; [デバッグ](docs/chapter-07-troubleshooting/debugging.md) &#124; [AI の問題](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | 1～1.5 時間 | ⭐⭐ |
| **[第 8 章: 本番環境](docs/chapter-08-production/README.md)** | エンタープライズパターン | [本番環境のプラクティス](docs/chapter-08-production/production-ai-practices.md) | 2～3 時間 | ⭐⭐⭐⭐ |
| **[🎓 ワークショップ](workshop/README.md)** | ハンズオンラボ | [概要](workshop/docs/instructions/0-Introduction.md) &#124; [選択](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [検証](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [分解](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [構成](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [カスタマイズ](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [リソースの削除](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [まとめ](workshop/docs/instructions/7-Wrap-up.md) | 3～4 時間 | ⭐⭐ |

**コース全体の所要時間:** ~10～14 時間 | **スキルの習得段階:** 初心者 → 本番対応可能

---

## 📚 学習の各章

<em>経験レベルと目標に合わせて学習パスを選択してください</em>

### 🚀 第 1 章: 基礎とクイックスタート
<strong>前提条件</strong>: Azure サブスクリプション、基本的なコマンドラインの知識  
<strong>所要時間</strong>: 30～45 分  
<strong>難易度</strong>: ⭐

#### 学習内容
- Azure Developer CLI の基本を理解する
- 使用するプラットフォームに AZD をインストールする
- 最初のデプロイを成功させる

#### 学習リソース
- **🎯 ここから開始**: [Azure Developer CLI とは?](#-what-is-azure-developer-cli-azd)
- **📖 理論**: [AZD の基本](docs/chapter-01-foundation/azd-basics.md) — 基本概念と用語
- **⚙️ セットアップ**: [インストールとセットアップ](docs/chapter-01-foundation/installation.md) — プラットフォーム別ガイド
- **🛠️ ハンズオン**: [最初のプロジェクト](docs/chapter-01-foundation/first-project.md) — 手順を追ったチュートリアル
- **📋 クイックリファレンス**: [コマンド早見表](resources/cheat-sheet.md)

#### 実践演習
```bash
# Quick installation check
azd version

# From a checkout of this repository, with Docker running
cd examples/container-app/simple-flask-api
azd up
```

**💡 この章の学習成果**: AZD を使用してシンプルな Web アプリケーションを Azure に正常にデプロイする

**✅ 成功の確認:**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd up                  # From the local Flask sample directory
azd show                # Displays deployment information
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
azd down                # Review before confirming cleanup
```

**📊 所要時間:** 30～45 分  
**📈 修了後のスキルレベル:** 基本的なアプリケーションを独力でデプロイできる

---

### 🤖 第 2 章: AI ファースト開発 (AI 開発者におすすめ)
<strong>前提条件</strong>: 第 1 章を修了していること  
<strong>所要時間</strong>: 1～2 時間  
<strong>難易度</strong>: ⭐⭐

#### 学習内容
- AZD と Microsoft Foundry の統合
- AI 搭載アプリケーションのデプロイ
- AI サービスの構成を理解する

#### 学習リソース
- **🎯 ここから開始**: [Microsoft Foundry の統合](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 AI エージェント**: [AI エージェントガイド](docs/chapter-02-ai-development/agents.md) — AZD でインテリジェントエージェントをデプロイする
- **📖 パターン**: [AI モデルのデプロイ](docs/chapter-02-ai-development/ai-model-deployment.md) — AI モデルをデプロイして管理する
- **🛠️ ワークショップ**: [AI ワークショップラボ](docs/chapter-02-ai-development/ai-workshop-lab.md) — AI ソリューションを AZD 対応にする
- **🎥 対話型ガイド**: [ワークショップ資料](workshop/README.md) — MkDocs によるブラウザー上での学習 * DevContainer 環境
- **📋 テンプレート**: [Microsoft Foundry テンプレート](#featured-microsoft-foundry-templates)
- **📝 サンプル**: [AZD デプロイのサンプル](examples/README.md)

#### 実践演習
```bash
# Deploy your first AI application
azd init --template azure-search-openai-demo .
azd up

# Try additional AI templates
azd init --template openai-chat-app-quickstart .
azd init --template agent-openai-python-prompty .
```

**💡 この章の学習成果**: RAG 機能を備えた AI 搭載チャットアプリケーションをデプロイして構成する

**✅ 成功の確認:**
```bash
# After Chapter 2, you should be able to:
azd init --template azure-search-openai-demo .
azd up
# Test the AI chat interface
# Ask questions and get AI-powered responses with sources
# Verify search integration works
azd monitor  # Check Application Insights shows telemetry
azd down --force --purge
```

**📊 所要時間:** 1～2 時間  
**📈 修了後のスキルレベル:** AI 学習用アプリケーションをデプロイし、本番対応に向けて追加で必要な要件を特定できる
**💰 コストに関する理解:** 把握する $80-150/か月あたりの開発コスト、 $300-3500/か月あたりの本番環境コスト

#### 💰 AI デプロイのコストに関する考慮事項

**開発環境 (推定 $80-150/か月あたり):**
- Microsoft Foundry モデル (従量課金制): $0-50/か月あたり (トークン使用量に基づく)
- AI Search (Basic レベル): $75/か月あたり
- Container Apps (従量課金): $0-20/か月あたり
- ストレージ (Standard): $1-5/か月あたり

**本番環境 (推定 $300-3,500+/か月あたり):**
- Microsoft Foundry モデル (安定したパフォーマンスを実現する PTU): $3,000+/か月あたり、または大量利用時は従量課金
- AI Search (Standard レベル): $250/か月あたり
- Container Apps (専用): $50-100/か月あたり
- Application Insights: $5-50/か月あたり
- ストレージ (Premium): $10-50/か月あたり

**💡 コスト最適化のヒント:**
- モデル推論の料金とアカウント固有のクレジットを確認してください。Azure OpenAI に、毎月 50,000 トークンまでの共通無料枠はありません
- 不要になったリソースを削除するには `azd down` を実行してください。事前に選択した環境を確認してください
- まず従量課金から始め、本番環境でのみ PTU にアップグレードする
- を使用して `azd provision --preview` 予定されているインフラストラクチャを確認し、その後 Azure 料金計算ツールで作成されるリソースの料金を見積もる
- 自動スケーリングを有効にする: 実際の使用量に応じてのみ料金が発生します

**コストの監視:**
```bash
# Inspect planned resources (this does not calculate prices)
azd provision --preview

# Monitor actual costs in Azure Portal
az consumption budget list --resource-group <your-rg>
```

---

### ⚙️ 第 3 章: 構成と認証
<strong>前提条件</strong>: 第 1 章を修了していること  
<strong>所要時間</strong>: 45～60 分  
<strong>難易度</strong>: ⭐⭐

#### 学習内容
- 環境の構成と管理
- 認証とセキュリティのベストプラクティス
- リソースの命名と整理

#### 学習リソース
- **📖 構成**: [構成ガイド](docs/chapter-03-configuration/configuration.md) - 環境のセットアップ
- **🔐 セキュリティ**: [認証パターンとマネージド ID](docs/chapter-03-configuration/authsecurity.md) - 認証パターン
- **📝 サンプル**: [データベースアプリのサンプル](examples/database-app/README.md) - AZD データベースのサンプル

#### 実践演習
- 複数の環境を構成する (開発、ステージング、本番)
- マネージド ID 認証を設定する
- 環境ごとの構成を実装する

**💡 章の成果**: 適切な認証とセキュリティを備えた複数の環境を管理する

---

### 🏗️ 第4章: Infrastructure as Code とデプロイ
<strong>前提条件</strong>: 第1～3章を完了  
<strong>所要時間</strong>: 1～1.5時間  
<strong>難易度</strong>: ⭐⭐⭐

#### 学習内容
- 高度なデプロイパターン
- Bicep による Infrastructure as Code
- リソースのプロビジョニング戦略

#### 学習リソース
- **📖 デプロイ**: [デプロイガイド](docs/chapter-04-infrastructure/deployment-guide.md) - 一連のワークフロー
- **🏗プロビジョニング**: [リソースのプロビジョニング](docs/chapter-04-infrastructure/provisioning.md) - Azure リソース管理
- **📝 サンプル**: [コンテナーアプリのサンプル](../../examples/container-app) - コンテナー化されたデプロイ

#### 実践演習
- カスタム Bicep テンプレートを作成する
- 複数サービスのアプリケーションをデプロイする
- ブルーグリーンデプロイ戦略を実装する

**💡 章の成果**: カスタムのインフラストラクチャテンプレートを使用して、複雑な複数サービスのアプリケーションをデプロイする

---

### 🎯 第5章: マルチエージェント AI ソリューション (上級)
<strong>前提条件</strong>: 第1～2章を完了  
<strong>所要時間</strong>: 2～3時間  
<strong>難易度</strong>: ⭐⭐⭐⭐

#### 学習内容
- マルチエージェントアーキテクチャのパターン
- エージェントのオーケストレーションと連携
- 本番環境に対応した AI のデプロイ

#### 学習リソース
- **🤖 注目の設計**: [小売業向けマルチエージェントソリューション](examples/retail-scenario.md) - アーキテクチャの設計図であり、完成したアプリケーションではありません
- **🛠ARM テンプレート**: [ARM テンプレートパッケージ](../../examples/retail-multiagent-arm-template) - インフラストラクチャのひな型。前提条件と不足しているアプリケーションコンポーネントを確認してください
- **📖 アーキテクチャ**: [マルチエージェント連携パターン](docs/chapter-06-pre-deployment/coordination-patterns.md) - パターン

#### 実践演習
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 章の成果**: マルチエージェント設計を理解し、インフラストラクチャのひな型を超えて必要となる実装、検証、運用の作業を把握する

---

### 🔍 第6章: デプロイ前の検証と計画
<strong>前提条件</strong>: 第4章を完了  
<strong>所要時間</strong>: 1時間  
<strong>難易度</strong>: ⭐⭐

#### 学習内容
- 容量計画とリソースの検証
- SKU の選択戦略
- 事前チェックと自動化

#### 学習リソース
- **📊 計画**: [容量計画](docs/chapter-06-pre-deployment/capacity-planning.md) - リソースの検証
- **💰 選択**: [SKU の選択](docs/chapter-06-pre-deployment/sku-selection.md) - 費用対効果の高い選択
- **✅ 検証**: [事前チェック](docs/chapter-06-pre-deployment/preflight-checks.md) - 自動化スクリプト

#### 実践演習
- 容量検証スクリプトを実行する
- コストを抑えるために SKU の選択を最適化する
- デプロイ前の自動チェックを実装する

**💡 章の成果**: 実行前にデプロイを検証し、最適化する

---

### 🚨 第7章: トラブルシューティングとデバッグ
<strong>前提条件</strong>: いずれかのデプロイ章を完了  
<strong>所要時間</strong>: 1～1.5時間  
<strong>難易度</strong>: ⭐⭐

#### 学習内容
- 体系的なデバッグ手法
- よくある問題と解決策
- AI 固有のトラブルシューティング

#### 学習リソース
- **🔧 よくある問題**: [よくある問題](docs/chapter-07-troubleshooting/common-issues.md) - FAQ と解決策
- **🕵デバッグ**: [デバッグガイド](docs/chapter-07-troubleshooting/debugging.md) - 段階的な対処法
- **🤖 AI の問題**: [AI 固有のトラブルシューティング](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - AI サービスの問題

#### 実践演習
- デプロイの失敗を診断する
- 認証の問題を解決する
- AI サービスの接続をデバッグする

**💡 章の成果**: よくあるデプロイの問題を自力で診断し、解決する

---

### 🏢 第8章: 本番環境とエンタープライズのパターン
<strong>前提条件</strong>: 第1～4章を完了  
<strong>所要時間</strong>: 2～3時間  
<strong>難易度</strong>: ⭐⭐⭐⭐

#### 学習内容
- 本番デプロイ戦略
- エンタープライズ向けセキュリティパターン
- 監視とコスト最適化

#### 学習リソース
- **🏭 本番環境**: [本番環境向け AI のベストプラクティス](docs/chapter-08-production/production-ai-practices.md) - エンタープライズのパターン
- **📝 サンプル**: [マイクロサービスのサンプル](../../examples/microservices) - 複雑なアーキテクチャ
- **📊 監視**: [Application Insights の統合](docs/chapter-06-pre-deployment/application-insights.md) - 監視

#### 実践演習
- エンタープライズ向けセキュリティパターンを実装する
- 包括的な監視を設定する
- 適切なガバナンスのもとで本番環境にデプロイする

**💡 章の成果**: 本番環境に必要な機能をすべて備えた、エンタープライズ対応のアプリケーションをデプロイする

---

## 🎓 ワークショップ概要: 実践的な学習体験

> **⚠ワークショップの状況: 開発中**  
> ワークショップの教材は現在開発・改良中です。主要なモジュールは利用できますが、一部の高度なセクションは未完成です。すべてのコンテンツを完成させるため、現在も積極的に作業を進めています。 [進捗を確認 →](workshop/README.md)

### インタラクティブなワークショップ教材
**ブラウザー上のツールとガイド付き演習を使った、包括的な実践学習**

ワークショップ教材では、上記の章ごとのカリキュラムを補完する、体系的でインタラクティブな学習体験を提供します。自分のペースで進める学習と、講師主導のセッションのどちらにも対応しています。

#### 🛠️ ワークショップの機能
- <strong>ブラウザーベースのインターフェイス</strong>: 検索、コピー、テーマ機能を備えた MkDocs ベースのワークショップ一式
- **GitHub Codespaces との統合**: ワンクリックで開発環境をセットアップ
- <strong>体系的な学習パス</strong>: 8つのモジュールで構成されたガイド付き演習 (合計3～4時間)
- <strong>段階的な学習方法</strong>: 概要 → 選択 → 検証 → 構造の理解 → 構成 → カスタマイズ → リソースの削除 → まとめ
- **インタラクティブな DevContainer 環境**: 事前構成済みのツールと依存関係

#### 📚 ワークショップのモジュール構成
このワークショップでは **8つのモジュールからなる段階的な学習方法** に沿って、発見からデプロイの習熟まで進みます。

| モジュール | トピック | 学習内容 | 所要時間 |
|--------|-------|----------------|----------|
| **0. はじめに** | ワークショップの概要 | 学習目標、前提条件、ワークショップの構成を理解する | 15分 |
| **1. 選択** | テンプレートの探索 | AZD テンプレートを調べ、シナリオに適した AI テンプレートを選ぶ | 20分 |
| **2. 検証** | デプロイと確認 | テンプレートをデプロイし、 `azd up` インフラストラクチャが動作することを検証する | 30分 |
| **3. 構造の理解** | 構成を理解する | GitHub Copilot を使って、テンプレートのアーキテクチャ、Bicep ファイル、コード構成を調べる | 30分 |
| **4. 構成** | azure.yaml の詳細 | 習得する `azure.yaml` 構成、ライフサイクルフック、環境変数 | 30分 |
| **5. カスタマイズ** | 自分に合わせてカスタマイズ | AI Search、トレース、評価を有効にし、シナリオに合わせてカスタマイズする | 45分 |
| **6. リソースの削除** | クリーンアップ | を使用してリソースを安全にプロビジョニング解除する `azd down --purge` | 15分 |
| **7. まとめ** | 次のステップ | 成果と重要な概念を振り返り、学習を続ける | 15分 |

**ワークショップの流れ:**
```
Introduction → Selection → Validation → Deconstruction → Configuration → Customization → Teardown → Wrap-up
     ↓            ↓           ↓              ↓               ↓              ↓            ↓           ↓
  Overview    Find the     Deploy &      Explore        Master         Customize     Clean up    Review &
             right        verify        code &        azure.yaml      for your      resources   next steps
             template                   structure                     scenario
```

#### 🚀 ワークショップを始める
```bash
# Option 1: GitHub Codespaces (Recommended)
# Click "Code" → "Create codespace on main" in the repository

# Option 2: Local Development
git clone https://github.com/microsoft/azd-for-beginners.git
cd azd-for-beginners/workshop
# Follow the setup instructions in workshop/README.md
```

#### 🎯 ワークショップの学習成果
ワークショップを完了すると、参加者は次のことができるようになります。
- **本番環境向け AI アプリケーションのデプロイ**: AZD と Microsoft Foundry サービスを使用する
- <strong>マルチエージェントアーキテクチャの習得</strong>: 連携する AI エージェントソリューションを実装する
- <strong>セキュリティのベストプラクティスを実装する</strong>: 認証とアクセス制御を構成する
- <strong>スケールに合わせた最適化</strong>: 費用対効果とパフォーマンスに優れたデプロイを設計する
- <strong>デプロイのトラブルシューティング</strong>: よくある問題を自力で解決する

#### 📖 ワークショップのリソース
- **🎥 インタラクティブガイド**: [ワークショップ教材](workshop/README.md) - ブラウザーベースの学習環境
- **📋 モジュール別の手順**:
  - [0. はじめに](workshop/docs/instructions/0-Introduction.md) - ワークショップの概要と目標
  - [1. 選択](workshop/docs/instructions/1-Select-AI-Template.md) - AI テンプレートを探して選択する
  - [2. 検証](workshop/docs/instructions/2-Validate-AI-Template.md) - テンプレートをデプロイして確認する
  - [3. 構造の理解](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - テンプレートのアーキテクチャを調べる
  - [4. 構成](workshop/docs/instructions/4-Configure-AI-Template.md) - azure.yaml を習得する
  - [5. カスタマイズ](workshop/docs/instructions/5-Customize-AI-Template.md) - シナリオに合わせてカスタマイズする
  - [6. リソースの削除](workshop/docs/instructions/6-Teardown-Infrastructure.md) - リソースをクリーンアップする
  - [7. まとめ](workshop/docs/instructions/7-Wrap-up.md) - 振り返りと次のステップ
- **🛠AI ワークショップラボ**: [AI ワークショップラボ](docs/chapter-02-ai-development/ai-workshop-lab.md) - AI に特化した演習
- **💡 クイックスタート**: [ワークショップのセットアップガイド](workshop/README.md#browser-based-guide) - 環境の構成

<strong>最適な対象</strong>: 企業研修、大学の授業、自分のペースで進める学習、開発者向け集中講座。

---

## 📖 詳細解説: AZD の機能

基本機能に加え、AZD は本番デプロイ向けの強力な機能を提供します。

- <strong>テンプレートベースのデプロイ</strong> - 一般的なアプリケーションパターンには、事前構築済みテンプレートを使用
- **Infrastructure as Code** - Bicep または Terraform を使用して Azure リソースを管理  
- <strong>統合されたワークフロー</strong> - アプリケーションのプロビジョニング、デプロイ、監視をシームレスに実施
- <strong>開発者に優しい設計</strong> - 開発者の生産性と使いやすさを最適化

### **AZD + Microsoft Foundry: AI デプロイに最適**

**AI ソリューションに AZD を使う理由?** AZD は、AI 開発者が直面する主な課題に対応します。

- **AI 対応テンプレート** - Microsoft Foundry Models、Azure AI Services、ML ワークロード向けの事前構成済みテンプレート
- **セキュアな AI デプロイ** - AI サービス、API キー、モデルエンドポイント向けの組み込みセキュリティパターン  
- **本番環境向け AI パターン** - スケーラブルで費用対効果の高い AI アプリケーションのデプロイに関するベストプラクティス
- **エンドツーエンドの AI ワークフロー** - モデル開発から、適切な監視を備えた本番デプロイまで
- <strong>コスト最適化</strong> - AI ワークロード向けのスマートなリソース割り当てとスケーリング戦略
- **Microsoft Foundry との統合** - Microsoft Foundry のモデルカタログとエンドポイントにシームレスに接続

---

## 🎯 テンプレートとサンプルのライブラリ

### 注目の Microsoft Foundry テンプレート
**AI アプリケーションをデプロイする場合は、ここから始めましょう!**

> **注記:** これらのテンプレートはさまざまな AI パターンを示しています。Azure Samples の外部プロジェクトもあれば、ローカル実装もあります。

| テンプレート | 章 | 難易度 | サービス | 種類 |
|----------|---------|------------|----------|------|
| [**AI チャットを始める**](https://github.com/Azure-Samples/get-started-with-ai-chat) | 第2章 | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | 外部 |
| [**AI エージェントを始める**](https://github.com/Azure-Samples/get-started-with-ai-agents) | 第2章 | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| 外部 |
| [**Azure Search + OpenAI デモ**](https://github.com/Azure-Samples/azure-search-openai-demo) | 第2章 | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (既定) + Storage | 外部 |
| [**OpenAI チャットアプリのクイックスタート**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | 第2章 | ⭐ | AzureOpenAI + Container Apps + Application Insights | 外部 |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | 第5章 | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | 外部 |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | 第8章 | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | 外部 |
| [<strong>小売業向けマルチエージェントソリューション</strong>](examples/retail-scenario.md) | 第5章 | ⭐⭐⭐⭐ | 提案されたアーキテクチャとインフラストラクチャのひな型。アプリケーションの実装が必要 | <strong>ローカルの設計図</strong> |

### 注目の完全な学習シナリオ
**各章に対応する学習テンプレート。各上流プロジェクトの状況を確認してください**

次の `todo-nodejs-mongo`, `todo-csharp-sql`, `todo-csharp-sql-swa-func`,
`todo-python-mongo-swa-func`、および `contoso-chat` リポジトリは <strong>アーカイブされています</strong>
2026年12月10日時点で確認済みです。以下のリンクは過去の参照用であり、
現在も保守されているデプロイ推奨例ではありません。
[ローカルアプリケーション](examples/README.md) 、または前提条件を
確認したうえで、現在も有効なテンプレートを使用してください。ここでは外部テンプレートが本番環境対応として認定されているわけではありません。

| テンプレート | 学習する章 | 難易度 | 主な学習内容 |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | 第2章 | ⭐ | 基本的なAIデプロイパターン |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | 第2章 | ⭐⭐ | Azure AI Searchを使用したRAGの実装 |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | 第2章 | ⭐⭐ | エージェントを活用したチャットとサンプル固有の評価テスト |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | 第5章 | ⭐⭐⭐ | エージェントフレームワークと関数呼び出し |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | 第8章 | ⭐⭐⭐ | エンタープライズAIオーケストレーション |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | 第5章 | ⭐⭐⭐⭐ | 顧客エージェントと在庫エージェントによるマルチエージェントアーキテクチャ |

### 学習例の種類

> **📌 ローカルの例と外部の例:**  
> <strong>ローカルの例</strong> (このリポジトリ内) = 実装状況と前提条件については、例のREADMEを確認してください
> <strong>外部の例</strong> (Azure Samples) = リンク先のリポジトリをクローンしてください

#### ローカルの例 (すぐに利用可能)
- [**Retail Multi-Agent Solution**](examples/retail-scenario.md) - ARMインフラストラクチャのひな形を含むアーキテクチャ設計図
  - 提案されている顧客エージェントと在庫エージェントの役割
  - 監視、評価、アプリケーションコードは実装と検証が必要です
  - リソースをプロビジョニングしただけでは、動作する小売アプリケーションにはなりません

#### ローカルの例 - コンテナーアプリケーション (第2～5章)
**このリポジトリにある包括的なコンテナーデプロイの例:**
- [**Container Appの例**](examples/container-app/README.md) - コンテナー化されたデプロイの完全ガイド
  - [シンプルなFlask API](../../examples/container-app/simple-flask-api) - スケール・トゥ・ゼロに対応した基本的なREST API
  - [マイクロサービスアーキテクチャ](../../examples/container-app/microservices) - 学習用の2サービスサンプル。本番環境向けの強化は別途必要です
  - クイックスタート、本番環境、上級者向けのデプロイパターン
  - 監視、セキュリティ、コスト最適化に関するガイダンス

#### 外部の例 - シンプルなアプリケーション (第1～2章)
**過去の参考例と現在も利用可能なコンテナーの例 (使用前に状態を確認してください):**
- [シンプルなWebアプリ - Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - 基本的なデプロイパターン
- [静的Webサイト - React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - 静的コンテンツのデプロイ
- [Container App - Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - REST APIのデプロイ

#### 外部の例 - データベース統合 (第3～4章)  
- [データベースアプリ - C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - データベース接続パターン
- [Functions + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - サーバーレスのデータワークフロー

#### 外部の例 - 高度なパターン (第4～8章)
- [Javaマイクロサービス](https://github.com/Azure-Samples/java-microservices-aca-lab) - マルチサービスアーキテクチャ
- [Container Apps Jobs](https://github.com/Azure-Samples/container-apps-jobs) - バックグラウンド処理  
- [エンタープライズMLパイプライン](https://github.com/Azure/mlops-v2) - MLOpsの参考パターン。すぐに使えるAZDテンプレートではありません

### 外部テンプレートコレクション
- [**公式AZDテンプレートギャラリー**](https://azure.github.io/awesome-azd/) - 公式およびコミュニティのテンプレートを厳選して収録
- [**Azure Developer CLIテンプレート**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) - Microsoft Learnのテンプレートドキュメント
- [**Examplesディレクトリ**](examples/README.md) - 詳細な解説付きのローカル学習用例

---

## 📚 学習リソースと参考資料

### クイックリファレンス
- [<strong>コマンド早見表</strong>](resources/cheat-sheet.md) - 章ごとに整理したazdの必須コマンド
- [<strong>用語集</strong>](resources/glossary.md) - Azureおよびazdの用語  
- [<strong>よくある質問</strong>](resources/faq.md) - 学習する章ごとに整理した一般的な質問
- [<strong>学習ガイド</strong>](resources/study-guide.md) - 総合的な演習問題

### 実践ワークショップ
- [**AIワークショップラボ**](docs/chapter-02-ai-development/ai-workshop-lab.md) - AIソリューションをAZDでデプロイできるようにする (2～3時間)
- [<strong>インタラクティブワークショップ</strong>](workshop/README.md) - MkDocsとGitHub Codespacesを使った、8モジュールのガイド付き演習
  - 次の順で進みます: はじめに → 選択 → 検証 → 分解 → 構成 → カスタマイズ → 削除 → まとめ

### 外部の学習リソース
- [Azure Developer CLIのドキュメント](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure料金計算ツール](https://azure.microsoft.com/pricing/calculator/)
- [Azureの状態](https://status.azure.com/)

### エディター向けAIエージェントスキル
- [**skills.shのMicrosoft Azureスキル**](https://skills.sh/microsoft/github-copilot-for-azure) - Azure AI、Foundry、デプロイ、診断、コスト最適化などに対応する37個のオープンエージェントスキル。GitHub Copilot、Cursor、Claude Code、またはサポート対象のエージェントにインストールできます:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 クイックトラブルシューティングガイド

**初心者によくある問題と、すぐにできる解決方法:**

<details>
<summary><strong>❌ 「azd: command not found」</strong></summary>

```bash
# Install AZD first
# Windows (PowerShell):
winget install microsoft.azd

# macOS:
brew tap azure/azd && brew install azd

# Linux:
curl -fsSL https://aka.ms/install-azd.sh | bash

# Verify installation
azd version
```
</details>

<details>
<summary><strong>❌ 「No subscription found」または「Subscription not set」</strong></summary>

```bash
# List available subscriptions
az account list --output table

# Set default subscription
az account set --subscription "<subscription-id-or-name>"

# Set for AZD environment
azd env set AZURE_SUBSCRIPTION_ID "<subscription-id>"

# Verify
az account show
```
</details>

<details>
<summary><strong>❌ 「InsufficientQuota」または「Quota exceeded」</strong></summary>

```bash
# Try different Azure region
azd env set AZURE_LOCATION "westus2"
azd up

# Or use smaller SKUs in development
# Edit infra/main.parameters.json:
{
  "sku": "B1"  // Instead of "P1V2"
}
```
</details>

<details>
<summary><strong>❌ 「azd up」が途中で失敗する</strong></summary>

```bash
# Option 1: Inspect the error and retry after correcting its cause
azd show
azd up --debug

# Option 2: Just fix infrastructure
azd provision

# Option 3: Check detailed status
azd show

# Option 4: Check logs in Azure Monitor
azd monitor --logs
```
</details>

<details>
<summary><strong>❌ 「Authentication failed」または「Token expired」</strong></summary>

```bash
# Re-authenticate for AZD
azd auth logout
azd auth login

# Optional: refresh Azure CLI too if you are running az commands
az logout
az login

# Verify authentication
az account show
```
</details>

<details>
<summary><strong>❌ 「Resource already exists」または名前の競合</strong></summary>

```bash
# Inspect the conflicting resource before changing or deleting anything.
# For an isolated new deployment, create a separate environment:
azd env new dev-v2
azd up
```
</details>

<details>
<summary><strong>❌ テンプレートのデプロイに時間がかかりすぎる</strong></summary>

**通常の待ち時間:**
- シンプルなWebアプリ: 5～10分
- データベース付きアプリ: 10～15分
- AIアプリケーション: 15～25分 (OpenAIのプロビジョニングには時間がかかります)

```bash
# Check progress
azd show

# If stuck >30 minutes, check Azure Portal:
azd monitor --overview
# Look for failed deployments
```
</details>

<details>
<summary><strong>❌ 「Permission denied」または「Forbidden」</strong></summary>

```bash
# Check your Azure role
az role assignment list --assignee $(az account show --query user.name -o tsv)

# You need at least "Contributor" role
# Ask your Azure admin to grant:
# - Contributor (for resources)
# - User Access Administrator (for role assignments)
```
</details>

<details>
<summary><strong>❌ デプロイしたアプリケーションのURLが見つからない</strong></summary>

```bash
# Show all service endpoints
azd show

# Or open Azure Portal
azd monitor

# Check specific service
azd env get-values
# Look for *_URL variables
```
</details>

### 📚 トラブルシューティングの総合リソース

- **一般的な問題のガイド:** [詳しい解決方法](docs/chapter-07-troubleshooting/common-issues.md)
- **AI固有の問題:** [AIのトラブルシューティング](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **デバッグガイド:** [ステップごとのデバッグ](docs/chapter-07-troubleshooting/debugging.md)
- **サポートを受ける:** [Azure Discord](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 コースの修了と認定

### 進捗状況の確認
各章の学習の進捗状況を記録しましょう:

- [ ] **第1章**: 基礎とクイックスタート ✅
- [ ] **第2章**: AIファースト開発 ✅  
- [ ] **第3章**: 構成と認証 ✅
- [ ] **第4章**: コードとしてのインフラストラクチャとデプロイ ✅
- [ ] **第5章**: マルチエージェントAIソリューション ✅
- [ ] **第6章**: デプロイ前の検証と計画 ✅
- [ ] **第7章**: トラブルシューティングとデバッグ ✅
- [ ] **第8章**: 本番環境とエンタープライズのパターン ✅

### 学習内容の確認
各章を完了したら、次の方法で知識を確認しましょう:
1. <strong>実践演習</strong>: その章の実践的なデプロイを完了する
2. <strong>理解度チェック</strong>: 該当する章のよくある質問を確認する
3. <strong>コミュニティでのディスカッション</strong>: Azure Discordで経験を共有する
4. <strong>次の章</strong>: 次の難易度に進む

### コース修了のメリット
すべての章を完了すると、次のことを達成できます:
- <strong>本番環境での経験</strong>: 実際のAIアプリケーションをAzureにデプロイした経験
- <strong>専門的なスキル</strong>: エンタープライズ対応のデプロイ能力  
- <strong>コミュニティでの評価</strong>: Azure開発者コミュニティの積極的なメンバー
- <strong>キャリアアップ</strong>: 需要の高いAZDとAIのデプロイに関する専門知識

---

## 🤝 コミュニティとサポート

### ヘルプとサポートを受ける
- <strong>技術的な問題</strong>: [バグを報告し、機能をリクエストする](https://github.com/microsoft/azd-for-beginners/issues)
- <strong>学習に関する質問</strong>: [Microsoft Azure Discordコミュニティ](https://discord.gg/microsoft-azure) および [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **AIに関するサポート**: こちらに参加してください: [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- <strong>ドキュメント</strong>: [Azure Developer CLIの公式ドキュメント](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### Microsoft Foundry Discordコミュニティからの知見

**コミュニティで話し合われているトピック:**
- マルチサービスのデプロイ、認証情報の管理、本番環境への準備
- AI固有のテンプレート、トラブルシューティングガイド、ベストプラクティス

**コミュニティに参加して、次のことをしましょう:**
- AZDとAIの活用経験を共有し、サポートを受ける
- 新しいAIテンプレートの先行プレビューを利用する
- AIデプロイのベストプラクティスに貢献する
- 今後のAIとAZDの機能開発に意見を反映する

### コースへの貢献
皆さんからの貢献を歓迎します! 詳細については [貢献ガイド](CONTRIBUTING.md) をお読みください。内容:
- <strong>コンテンツの改善</strong>: 既存の章や例を改善する
- <strong>新しい例</strong>: 実際のシナリオやテンプレートを追加する  
- <strong>翻訳</strong>: 多言語サポートの維持に協力する
- <strong>バグ報告</strong>: 正確性と明瞭さを高める
- <strong>コミュニティ基準</strong>: 誰もが参加できるコミュニティガイドラインに従う

---

## 📄 コース情報

### ライセンス
このプロジェクトはMITライセンスの下でライセンスされています。詳細は [LICENSE](../../LICENSE) ファイルを参照してください。

### 関連するMicrosoftの学習リソース

私たちのチームは、ほかにも包括的な学習コースを提供しています:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![初心者向けLangChain4j](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![初心者向けLangChain.js](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![初心者向けLangChain](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / エージェント
[![初心者向けAZD](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![初心者向けEdge AI](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![初心者向けMCP](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![初心者向けAIエージェント](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### 生成AIシリーズ
[![初心者向け生成AI](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![生成AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![生成AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![生成AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### 基礎学習
[![初心者向け機械学習](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![初心者向けデータサイエンス](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![初心者向けAI](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![初心者向けサイバーセキュリティ](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![初心者向けWeb開発](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![初心者向けIoT](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![初心者向けXR開発](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilotシリーズ
[![AIペアプログラミング向けCopilot](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot for C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot Adventure](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ コースナビゲーション

**🚀 学習を始める準備はできていますか?**

<strong>初心者</strong>: まずは [第1章：基礎とクイックスタート](#-chapter-1-foundation--quick-start)  
**AI開発者**: こちらへ [第2章：AIファースト開発](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
<strong>経験豊富な開発者</strong>: まずは [第3章：構成と認証](#️-chapter-3-configuration--authentication)

<strong>次のステップ</strong>: [第1章を始める — AZDの基礎](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->