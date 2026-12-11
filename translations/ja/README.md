# AZD初心者向け：体系的な学習の旅

![AZD初心者向け](../../translated_images/ja/azdbeginners.5527441dd9f74068.webp) 

[![GitHubのウォッチャー数](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![GitHubのフォーク数](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![GitHubのスター数](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![Azure Discord](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### 自動翻訳 (常に最新)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[アラビア語](../ar/README.md) | [ベンガル語](../bn/README.md) | [ブルガリア語](../bg/README.md) | [ビルマ語 (ミャンマー)](../my/README.md) | [中国語 (簡体字)](../zh-CN/README.md) | [中国語 (繁体字（香港）)](../zh-HK/README.md) | [中国語 (繁体字（マカオ）)](../zh-MO/README.md) | [中国語 (繁体字（台湾）)](../zh-TW/README.md) | [クロアチア語](../hr/README.md) | [チェコ語](../cs/README.md) | [デンマーク語](../da/README.md) | [オランダ語](../nl/README.md) | [エストニア語](../et/README.md) | [フィンランド語](../fi/README.md) | [フランス語](../fr/README.md) | [ドイツ語](../de/README.md) | [ギリシャ語](../el/README.md) | [ヘブライ語](../he/README.md) | [ヒンディー語](../hi/README.md) | [ハンガリー語](../hu/README.md) | [インドネシア語](../id/README.md) | [イタリア語](../it/README.md) | [日本語](./README.md) | [カンナダ語](../kn/README.md) | [クメール語](../km/README.md) | [韓国語](../ko/README.md) | [リトアニア語](../lt/README.md) | [マレー語](../ms/README.md) | [マラヤーラム語](../ml/README.md) | [マラーティー語](../mr/README.md) | [ネパール語](../ne/README.md) | [ナイジェリア・ピジン語](../pcm/README.md) | [ノルウェー語](../no/README.md) | [ペルシア語 (ファルシー語)](../fa/README.md) | [ポーランド語](../pl/README.md) | [ポルトガル語 (ブラジル)](../pt-BR/README.md) | [ポルトガル語 (ポルトガル)](../pt-PT/README.md) | [パンジャーブ語 (グルムキー文字)](../pa/README.md) | [ルーマニア語](../ro/README.md) | [ロシア語](../ru/README.md) | [セルビア語 (キリル文字)](../sr/README.md) | [スロバキア語](../sk/README.md) | [スロベニア語](../sl/README.md) | [スペイン語](../es/README.md) | [スワヒリ語](../sw/README.md) | [スウェーデン語](../sv/README.md) | [タガログ語 (フィリピン語)](../tl/README.md) | [タミル語](../ta/README.md) | [テルグ語](../te/README.md) | [タイ語](../th/README.md) | [トルコ語](../tr/README.md) | [ウクライナ語](../uk/README.md) | [ウルドゥー語](../ur/README.md) | [ベトナム語](../vi/README.md)

> **ローカルにクローンする?**
>
> このリポジトリには50以上の言語への翻訳が含まれているため、ダウンロードサイズが大幅に増加します。翻訳を含めずにクローンするには、スパースチェックアウトを使用してください：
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
> ダウンロード時間を大幅に短縮しながら、コースを完了するために必要なものをすべて取得できます。
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 今日のazdの新情報

> 📌 **FoundryのGAアップデート (2026-11-09):** は **`microsoft.foundry` 1.0バンドルが一般提供開始となったことを**, が発表しました。発表日は [2026年11月5日](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)です。 **`azd >= 1.37.0`** を使用して `azd ext install microsoft.foundry`、インストールしてください。セットアップ、ローカルテスト、デプロイについては、 [ホスト型エージェントの手順](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) を参照してください。このアップデートは公開済みのガイダンスに基づいており、稼働中のAzure環境へのデプロイを行ったものではありません。バンドルのGA化によって、すべてのオプション機能、拡張機能、SDKが一般提供になるわけではありません。

Azure Developer CLIは、サポート対象のホスト、テンプレート、拡張機能を通じて、Webアプリ、API、AIエージェントなど、さまざまな種類のアプリケーションに対応しています。

具体的には、次のようなことができます。

- **Foundry開発向けのGAバンドル.** `microsoft.foundry` をインストールすると、エージェント、プロジェクト、Agent Inspectorを含む7つのコア拡張機能がインストールされます。エージェントのコードとデプロイ設定は `azure.yaml`.
- **ローカルでテストしてから、コードをデプロイ.** するには `azd ai agent init --deploy-mode code`, `azd provision`を使い、 `azd ai agent run` ローカルのリクエストとレスポンスを確認します。その後、 `azd deploy` を使えば、ローカルでコンテナーをビルドせずにFoundryでリモートビルドできます。
- **品質の測定は個別に行う.** をインストールして、 **`azure.ai.evaluations`** 用の `azd ai eval generate`, `init`と `run start`を使います。これらはバンドルに含まれていません。レビュー済みのデータセットと評価基準はコードとともに管理しましょう。以前のプロジェクトについては、 [評価と最適化の移行ガイド](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **CI/CDで構成を再利用/する.** の実行が成功したら、 `azd up`を使ってパイプラインを構成します。 `azd pipeline config`ランナーにバンドルをインストールし、生成された認証情報と環境設定を保持してください。
- **日常的な操作もよりスムーズに.** 最近のリリースでは、 `azd init` 冪等性が確保され、 (安全に再実行できるようになりました)。また、 `azd auth login` 古いトークンを自動的に消去し、使いやすい `azd tool` 初回セットアップのプロンプトも追加されました。
- **基本的なワークフローは変わりません.** todoアプリ、マイクロサービス、マルチエージェントAIソリューションのいずれをデプロイする場合も、コマンドは同じです。

> **Aspireユーザーへのお知らせ:** Microsoftは現在、製品を単に **Aspire** (以前の「.NET Aspire」)と呼んでいます。azdのAspireサポートに変更はなく、名称のみが更新されました。

以前からazdを使っている方にとって、AIサポートは自然な拡張であり、別のツールや上級者向けコースではありません。初めて使う方も、あらゆる用途に使える1つのワークフローを学べます。

---

## 🚀 Azure Developer CLIとは (azd)?

**Azure Developer CLI (azd)** は、Azureへのアプリケーションのデプロイを簡単にする、開発者にとって使いやすいコマンドラインツールです。何十ものAzureリソースを手作業で作成して接続する代わりに、1つのコマンドでアプリケーション全体をデプロイできます。

### の仕組み `azd up`

```bash
# This single command does everything:
# ✅ Creates all Azure resources  
# ✅ Configures networking and security
# ✅ Builds your application code
# ✅ Deploys to Azure
# ✅ Gives you a working URL
azd up
```

テンプレートには、アプリケーションとインフラストラクチャの構成が含まれています。デプロイを成功させるには、サポート対象のサービス、/モデル、十分なクォータとアクセス許可、正しい入力値が必要です。また、デプロイされたアプリケーションの検証も必要です。 `azd up` を使っても、テンプレートのセキュリティやコンプライアンス、本番環境への対応が自動的に保証されるわけではありません。

---

## ❓ Azure Developer CLIとAzure CLIの違いとは？

これは初心者から最もよく寄せられる質問です。簡単に言うと、次のとおりです。

| 機能 | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| <strong>目的</strong> | 個々のAzureリソースを管理する | アプリケーション全体をデプロイする |
| <strong>考え方</strong> | インフラストラクチャ重視 | アプリケーション重視 |
| <strong>例</strong> | `az webapp create --name myapp...` | `azd up` |
| <strong>学習曲線</strong> | Azureサービスの知識が必要 | 自分のアプリのことだけ分かればよい |
| <strong>最適な用途</strong> | DevOps、インフラストラクチャ | 開発者、プロトタイピング |

### 簡単なたとえ

- **Azure CLI** は、家を建てるためのあらゆる道具、つまりハンマー、のこぎり、釘を持っているようなものです。何でも作れますが、建築の知識が必要です。
- **Azure Developer CLI** は、請負業者に依頼するようなものです。作りたいものを伝えれば、建築を任せられます。

### 使い分け

| シナリオ | 使うもの |
|----------|----------|
| 「Webアプリを手早くデプロイしたい」 | `azd up` |
| 「ストレージアカウントだけを作成したい」 | `az storage account create` |
| 「AIアプリケーションを一から構築している」 | `azd init --template azure-search-openai-demo` |
| 「特定のAzureリソースをデバッグしたい」 | `az resource show` |
| 「構成済みの本番環境にデプロイしたい」 | 構成、アクセス権、コスト、運用上の確認事項を確認してから `azd up --environment production` |

### 両者を組み合わせて使う!

AZDとAzure CLIでは認証と構成が別々です。AZDには `azd auth login` を使い、 `az login` フックや診断コマンドでAzure CLIが明示的に必要な場合にはこちらを使います。両方を併用できます：
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 Awesome AZDでテンプレートを探す

ゼロから始める必要はありません! **Awesome AZD** は、すぐにデプロイできるテンプレートを集めたコミュニティコレクションです：

| リソース | 説明 |
|----------|-------------|
| 🔗 [**Awesome AZDギャラリー**](https://azure.github.io/awesome-azd/) | ワンクリックでデプロイできる200以上のテンプレートを閲覧 |
| 🔗 [<strong>テンプレートを投稿</strong>](https://github.com/Azure/awesome-azd/issues) | 自分のテンプレートをコミュニティに提供 |
| 🔗 [**GitHubリポジトリ**](https://github.com/Azure/awesome-azd) | スターを付けてソースを確認 |

### Awesome AZDの人気AIテンプレート

テンプレートごとに、空のディレクトリを1つ用意してください。以下のコマンドはそれぞれ別の選択肢です。末尾の `.` は、そのディレクトリを初期化します。

```bash
# RAG Chat with Microsoft Foundry Models + AI Search
azd init --template azure-search-openai-demo .

# Quick AI Chat Application
azd init --template openai-chat-app-quickstart .

# AI Agents with Foundry Agents
azd init --template get-started-with-ai-agents .
```

---

## 🎯 3ステップで始める

始める前に、デプロイしたいテンプレートに合わせてマシンの準備ができていることを確認してください：

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

必要な確認項目に失敗した場合は、まず問題を解決してからクイックスタートに進んでください。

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

どれが必要か分からない場合は、 [インストールとセットアップ](docs/chapter-01-foundation/installation.md#authentication-setup).

### の詳しい手順に従ってください。

```bash
# Initialize from a template
azd init --template todo-nodejs-mongo .

# Deploy to Azure (creates everything!)
azd up
```

**🎉 これだけです!** これでアプリがAzure上で稼働しています。

### クリーンアップ (忘れずに!)

```bash
# Remove all resources when done experimenting
azd down --force --purge
```

---

## 📚 このコースの使い方

このコースは <strong>段階的な学習</strong> を目的に構成されています。自分に合ったところから始め、少しずつ進めましょう：

| 経験 | ここから始める |
|-----------------|------------|
| **Azureは初めて** | [第1章：基礎](#-chapter-1-foundation--quick-start) |
| **Azureは知っているが、AZDは初めて** | [第1章：基礎](#-chapter-1-foundation--quick-start) |
| **AIアプリをデプロイしたい** | [第2章：AIファーストの開発](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| <strong>実践的に学びたい</strong> | [🎓 インタラクティブワークショップ](workshop/README.md) — 3～4時間のガイド付きラボ |
| <strong>本番環境向けのパターンが必要</strong> | [第8章：本番環境とエンタープライズ](#-chapter-8-production--enterprise-patterns) |

### クイックセットアップ

1. <strong>このリポジトリをフォーク</strong>: [![GitHubのフォーク数](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. <strong>クローンする</strong>: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. <strong>ヘルプを得る</strong>: [Azure Discordコミュニティ](https://discord.com/invite/ByRwuEEgH4)

> **ローカルにクローンしますか？?**

> このリポジトリには50以上の言語への翻訳が含まれており、ダウンロードサイズが大幅に増加します。翻訳を除いてクローンするには、スパースチェックアウトを使用してください。
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> これにより、コースの修了に必要なものをすべて、はるかに短いダウンロード時間で取得できます。


## コース概要

Azure Developer CLI (azd) を、段階的に学習できるよう構成された章を通じて習得します。 **Microsoft Foundryとの統合によるAIアプリケーションのデプロイに特に重点を置いています.**

### 現代の開発者にとってこのコースが不可欠な理由

AIワークロードをデプロイする開発者は、一般的に次の項目についてのガイダンスを必要とします。
- 複雑なマルチサービスAIアーキテクチャ
- AIの本番デプロイに関するベストプラクティス  
- Azure AIサービスの統合と構成
- AIワークロードのコスト最適化
- AI固有のデプロイ問題のトラブルシューティング

### 学習目標

この体系的なコースを修了すると、次のことができるようになります。
- **AZDの基礎を習得する**: 基本概念、インストール、構成
- **AIアプリケーションをデプロイする**: Microsoft FoundryサービスとともにAZDを使用する
- **Infrastructure as Codeを実装する**: BicepテンプレートでAzureリソースを管理する
- <strong>デプロイのトラブルシューティングを行う</strong>: 一般的な問題を解決し、不具合をデバッグする
- <strong>本番環境向けに最適化する</strong>: セキュリティ、スケーリング、監視、コスト管理
- <strong>マルチエージェントソリューションを構築する</strong>: 複雑なAIアーキテクチャをデプロイする

## 始める前に：アカウント、アクセス、前提条件

第1章を始める前に、以下が整っていることを確認してください。このガイドの後半にあるインストール手順は、これらの基本事項がすでに対応済みであることを前提としています。

- **Azureサブスクリプション**: 職場や個人の既存のサブスクリプションを使用するか、 [無料試用版](https://aka.ms/azurefreetrial) を作成して始めることができます。
- **Azureリソースを作成する権限**: ほとんどの演習では、対象のサブスクリプションまたはリソースグループに対して、少なくとも **Contributor** のアクセス権が必要です。また、リソースグループ、マネージドID、RBACの割り当てを作成できることを前提とする章もあります。
- [**GitHubアカウント**](https://github.com)：リポジトリのフォーク、自分の変更の追跡、ワークショップでのGitHub Codespacesの使用に役立ちます。
- <strong>テンプレートの実行環境の前提条件</strong>: 一部のテンプレートには、Node.js、Python、Java、Dockerなどのローカルツールが必要です。開始前にセットアップ検証ツールを実行し、不足しているツールを早めに確認してください。
- <strong>ターミナルの基本的な知識</strong>: 専門家である必要はありませんが、次のようなコマンドを問題なく実行できることが必要です： `git clone`, `azd auth login`、および `azd up`.

> **企業のサブスクリプションを使用していますか?**
> Azure環境が管理者によって管理されている場合は、使用予定のサブスクリプションまたはリソースグループにリソースをデプロイできることを事前に確認してください。できない場合は、開始前にサンドボックスサブスクリプションまたはContributorアクセス権を依頼してください。

> **Azureは初めてですか?**
> 次の場所で個人用のAzure試用版または従量課金制サブスクリプションを使い始めてください： https://aka.ms/azurefreetrial これにより、テナントレベルの承認を待たずに演習を最初から最後まで完了できます。

## 🗺️ コースマップ：章別クイックナビゲーション

各章には、学習目標、クイックスタート、演習を記載した専用のREADMEがあります。

| 章 | トピック | レッスン | 所要時間 | 難易度 |
|---------|-------|---------|----------|------------|
| **[第1章：基礎](docs/chapter-01-foundation/README.md)** | はじめに | [AZDの基礎](docs/chapter-01-foundation/azd-basics.md) &#124; [インストール](docs/chapter-01-foundation/installation.md) &#124; [最初のプロジェクト](docs/chapter-01-foundation/first-project.md) | 30〜45分 | ⭐ |
| **[第2章：AI開発](docs/chapter-02-ai-development/README.md)** | AIファーストアプリ | [Foundryとの統合](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [AIエージェント](docs/chapter-02-ai-development/agents.md) &#124; [モデルのデプロイ](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [ワークショップ](docs/chapter-02-ai-development/ai-workshop-lab.md) | 1〜2時間 | ⭐⭐ |
| **[第3章：構成](docs/chapter-03-configuration/README.md)** | 認証とセキュリティ | [構成](docs/chapter-03-configuration/configuration.md) &#124; [認証とセキュリティ](docs/chapter-03-configuration/authsecurity.md) | 45〜60分 | ⭐⭐ |
| **[第4章：インフラストラクチャ](docs/chapter-04-infrastructure/README.md)** | IaCとデプロイ | [デプロイガイド](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [プロビジョニング](docs/chapter-04-infrastructure/provisioning.md) | 1〜1.5時間 | ⭐⭐⭐ |
| **[第5章：マルチエージェント](docs/chapter-05-multi-agent/README.md)** | AIエージェントソリューション | [小売業のシナリオ](examples/retail-scenario.md) &#124; [連携パターン](docs/chapter-06-pre-deployment/coordination-patterns.md) | 2〜3時間 | ⭐⭐⭐⭐ |
| **[第6章：デプロイ前の準備](docs/chapter-06-pre-deployment/README.md)** | 計画と検証 | [事前チェック](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [キャパシティ計画](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [SKUの選択](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [App Insights](docs/chapter-06-pre-deployment/application-insights.md) | 1時間 | ⭐⭐ |
| **[第7章：トラブルシューティング](docs/chapter-07-troubleshooting/README.md)** | デバッグと修正 | [一般的な問題](docs/chapter-07-troubleshooting/common-issues.md) &#124; [デバッグ](docs/chapter-07-troubleshooting/debugging.md) &#124; [AIに関する問題](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | 1〜1.5時間 | ⭐⭐ |
| **[第8章：本番環境](docs/chapter-08-production/README.md)** | エンタープライズパターン | [本番環境のプラクティス](docs/chapter-08-production/production-ai-practices.md) | 2〜3時間 | ⭐⭐⭐⭐ |
| **[🎓 ワークショップ](workshop/README.md)** | ハンズオンラボ | [はじめに](workshop/docs/instructions/0-Introduction.md) &#124; [選択](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [検証](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [分解](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [構成](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [カスタマイズ](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [後片付け](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [まとめ](workshop/docs/instructions/7-Wrap-up.md) | 3〜4時間 | ⭐⭐ |

**コース全体の所要時間:** ~10〜14時間 | **スキルの成長:** 初心者から本番対応レベルへ

---

## 📚 学習する章

<em>経験レベルと目標に応じて学習パスを選択してください</em>

### 🚀 第1章：基礎とクイックスタート
<strong>前提条件</strong>: Azureサブスクリプション、コマンドラインの基本知識  
<strong>所要時間</strong>: 30〜45分  
<strong>難易度</strong>: ⭐

#### 学習内容
- Azure Developer CLIの基礎を理解する
- 使用するプラットフォームにAZDをインストールする
- 初めてのデプロイを成功させる

#### 学習リソース
- **🎯 ここから始める**: [Azure Developer CLIとは](#-what-is-azure-developer-cli-azd)
- **📖 理論**: [AZDの基礎](docs/chapter-01-foundation/azd-basics.md) — 基本概念と用語
- **⚙セットアップ**: [インストールとセットアップ](docs/chapter-01-foundation/installation.md) — プラットフォーム別ガイド
- **🛠ハンズオン**: [最初のプロジェクト](docs/chapter-01-foundation/first-project.md) — ステップバイステップのチュートリアル
- **📋 クイックリファレンス**: [コマンドチートシート](resources/cheat-sheet.md)

#### 実践演習
```bash
# Quick installation check
azd version

# Deploy your first application
azd init --template todo-nodejs-mongo .
azd up
```

**💡 この章の到達目標**: AZDを使用してシンプルなWebアプリケーションをAzureにデプロイする

**✅ 達成の確認:**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd init --template todo-nodejs-mongo  # Initializes project
azd up                  # Deploys to Azure
azd show                # Displays running app URL
# Application opens in browser and works
azd down --force --purge  # Cleans up resources
```

**📊 必要な時間:** 30〜45分  
**📈 学習後のスキルレベル:** 基本的なアプリケーションを自力でデプロイできる

---

### 🤖 第2章：AIファースト開発 (AI開発者におすすめ)
<strong>前提条件</strong>: 第1章を修了していること  
<strong>所要時間</strong>: 1〜2時間  
<strong>難易度</strong>: ⭐⭐

#### 学習内容
- Microsoft FoundryとAZDの統合
- AI搭載アプリケーションのデプロイ
- AIサービスの構成の理解

#### 学習リソース
- **🎯 ここから始める**: [Microsoft Foundryとの統合](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 AIエージェント**: [AIエージェントガイド](docs/chapter-02-ai-development/agents.md) — AZDでインテリジェントエージェントをデプロイする
- **📖 パターン**: [AIモデルのデプロイ](docs/chapter-02-ai-development/ai-model-deployment.md) — AIモデルをデプロイして管理する
- **🛠ワークショップ**: [AIワークショップラボ](docs/chapter-02-ai-development/ai-workshop-lab.md) — AIソリューションをAZDに対応させる
- **🎥 インタラクティブガイド**: [ワークショップ教材](workshop/README.md) — MkDocsを使用したブラウザベースの学習 * DevContainer環境
- **📋 テンプレート**: [Microsoft Foundryテンプレート](#featured-microsoft-foundry-templates)
- **📝 サンプル**: [AZDデプロイサンプル](examples/README.md)

#### 実践演習
```bash
# Deploy your first AI application
azd init --template azure-search-openai-demo .
azd up

# Try additional AI templates
azd init --template openai-chat-app-quickstart .
azd init --template agent-openai-python-prompty .
```

**💡 この章の到達目標**: RAG機能を備えたAI搭載チャットアプリケーションをデプロイして構成する

**✅ 達成の確認:**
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

**📊 必要な時間:** 1〜2時間  
**📈 学習後のスキルレベル:** AI学習用アプリケーションをデプロイし、本番環境への対応に必要な追加要件を特定できる
**💰 コストの把握:** 次のコストを理解する：開発環境は月額 $80-150/、本番環境は月額 $300-3500/のコスト

#### 💰 AIデプロイにおけるコストの考慮事項

**開発環境 (推定月額 $80-150/月):**
- Microsoft Foundry Models (従量課金制): $0-50/月 (トークン使用量に基づく)
- AI Search (Basicレベル): $75/月
- Container Apps (従量課金): $0-20/月
- Storage (Standard): $1-5/月

**本番環境 (推定月額 $300-3,500+/月):**
- Microsoft Foundry Models (安定したパフォーマンスのためのPTU): $3,000+/月、または大量利用の従量課金
- AI Search (Standardレベル): $250/月
- Container Apps (専用): $50-100/月
- Application Insights： $5-50/月
- Storage (Premium): $10-50/月

**💡 コスト最適化のヒント:**
- モデル推論の料金とアカウント固有のクレジットを確認してください。Azure OpenAIには、すべての利用者に適用される月50,000トークンの無料枠はありません。
- 選択した環境を確認したうえで、不要になったリソースを削除するには `azd down` を実行します。
- 従量課金から始め、本番環境でのみPTUにアップグレードします。
- 次を使用して `azd provision --preview` 予定されているインフラストラクチャを確認し、作成されるリソースの料金をAzure Pricing Calculatorで見積もります。
- 自動スケーリングを有効にし、実際の使用量に対してのみ支払います。

**コストの監視:**
```bash
# Inspect planned resources (this does not calculate prices)
azd provision --preview

# Monitor actual costs in Azure Portal
az consumption budget list --resource-group <your-rg>
```

---

### ⚙️ 第3章：構成と認証
<strong>前提条件</strong>: 第1章を修了していること  
<strong>所要時間</strong>: 45〜60分  
<strong>難易度</strong>: ⭐⭐

#### 学習内容
- 環境の構成と管理
- 認証とセキュリティのベストプラクティス
- リソースの命名と整理

#### 学習リソース
- **📖 構成**: [構成ガイド](docs/chapter-03-configuration/configuration.md) — 環境のセットアップ
- **🔐 セキュリティ**: [認証パターンとマネージドID](docs/chapter-03-configuration/authsecurity.md) — 認証パターン
- **📝 サンプル**: [データベースアプリのサンプル](examples/database-app/README.md) — AZDデータベースサンプル

#### 実践演習
- 複数の環境を構成する (dev、staging、prod)
- マネージドID認証を設定する
- 環境ごとの構成を実装する

**💡 この章の到達目標**: 適切な認証とセキュリティを用いて複数の環境を管理する

---

### 🏗️ 第4章：Infrastructure as Codeとデプロイ
<strong>前提条件</strong>: 第1〜3章を修了していること  
<strong>所要時間</strong>: 1〜1.5時間  
<strong>難易度</strong>: ⭐⭐⭐

#### 学習内容
- 高度なデプロイパターン
- Bicepを使用したInfrastructure as Code
- リソースのプロビジョニング戦略

#### 学習リソース
- **📖 デプロイ**: [デプロイガイド](docs/chapter-04-infrastructure/deployment-guide.md) — 完全なワークフロー
- **🏗プロビジョニング**: [リソースのプロビジョニング](docs/chapter-04-infrastructure/provisioning.md) — Azureリソースの管理
- **📝 サンプル**: [コンテナーアプリのサンプル](../../examples/container-app) — コンテナー化されたデプロイ

#### 実践演習
- カスタムBicepテンプレートを作成する
- マルチサービスアプリケーションをデプロイする
- ブルーグリーンデプロイ戦略を実装する

**💡 この章の到達目標**: カスタムインフラストラクチャテンプレートを使用して複雑なマルチサービスアプリケーションをデプロイする

---

### 🎯 第5章：マルチエージェントAIソリューション (上級)
<strong>前提条件</strong>: 第1〜2章を修了していること  
<strong>所要時間</strong>: 2〜3時間  
<strong>難易度</strong>: ⭐⭐⭐⭐

#### 学習内容
- マルチエージェントアーキテクチャのパターン
- エージェントのオーケストレーションと連携
- 本番環境に対応したAIデプロイ

#### 学習リソース
- **🤖 注目の設計**: [小売業向けマルチエージェントソリューション](examples/retail-scenario.md) - 完全なアプリケーションではなく、アーキテクチャの設計図
- **🛠️ ARM テンプレート**: [ARM テンプレート パッケージ](../../examples/retail-multiagent-arm-template) - インフラストラクチャのひな型。前提条件と不足しているアプリケーション コンポーネントを確認してください
- **📖 アーキテクチャ**: [マルチエージェントの連携パターン](docs/chapter-06-pre-deployment/coordination-patterns.md) - パターン

#### 実践演習
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 章の成果**: マルチエージェント設計を理解し、インフラストラクチャのひな型だけでは不足する実装、検証、運用の作業を特定する

---

### 🔍 第 6 章: デプロイ前の検証と計画
<strong>前提条件</strong>: 第 4 章を完了済み  
<strong>所要時間</strong>: 1 時間  
<strong>難易度</strong>: ⭐⭐

#### 学習内容
- 容量計画とリソースの検証
- SKU 選択の戦略
- デプロイ前チェックと自動化

#### 学習リソース
- **📊 計画**: [容量計画](docs/chapter-06-pre-deployment/capacity-planning.md) - リソースの検証
- **💰 選択**: [SKU の選択](docs/chapter-06-pre-deployment/sku-selection.md) - コスト効率に優れた選択肢
- **✅ 検証**: [デプロイ前チェック](docs/chapter-06-pre-deployment/preflight-checks.md) - 自動化スクリプト

#### 実践演習
- 容量検証スクリプトを実行する
- コストを考慮して SKU の選択を最適化する
- デプロイ前の自動チェックを実装する

**💡 章の成果**: 実行前にデプロイを検証して最適化する

---

### 🚨 第 7 章: トラブルシューティングとデバッグ
<strong>前提条件</strong>: いずれかのデプロイ章を完了済み  
<strong>所要時間</strong>: 1～1.5 時間  
<strong>難易度</strong>: ⭐⭐

#### 学習内容
- 体系的なデバッグ手法
- よくある問題と解決策
- AI 固有のトラブルシューティング

#### 学習リソース
- **🔧 よくある問題**: [よくある問題](docs/chapter-07-troubleshooting/common-issues.md) - FAQ と解決策
- **🕵️ デバッグ**: [デバッグ ガイド](docs/chapter-07-troubleshooting/debugging.md) - ステップごとの手順
- **🤖 AI の問題**: [AI 固有のトラブルシューティング](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - AI サービスの問題

#### 実践演習
- デプロイの失敗を診断する
- 認証の問題を解決する
- AI サービスの接続をデバッグする

**💡 章の成果**: よくあるデプロイの問題を自力で診断して解決する

---

### 🏢 第 8 章: 本番環境とエンタープライズのパターン
<strong>前提条件</strong>: 第 1～4 章を完了済み  
<strong>所要時間</strong>: 2～3 時間  
<strong>難易度</strong>: ⭐⭐⭐⭐

#### 学習内容
- 本番環境へのデプロイ戦略
- エンタープライズのセキュリティ パターン
- 監視とコストの最適化

#### 学習リソース
- **🏭 本番環境**: [本番環境向け AI のベスト プラクティス](docs/chapter-08-production/production-ai-practices.md) - エンタープライズ パターン
- **📝 例**: [マイクロサービスの例](../../examples/microservices) - 複雑なアーキテクチャ
- **📊 監視**: [Application Insights の統合](docs/chapter-06-pre-deployment/application-insights.md) - 監視

#### 実践演習
- エンタープライズのセキュリティ パターンを実装する
- 包括的な監視を設定する
- 適切なガバナンスのもとで本番環境にデプロイする

**💡 章の成果**: 本番環境のすべての機能を備えた、エンタープライズ対応アプリケーションをデプロイする

---

## 🎓 ワークショップ概要: 実践的な学習体験

> **⚠️ ワークショップの状況: 開発中**  
> ワークショップの教材は現在開発・改良中です。主要なモジュールは利用できますが、一部の高度なセクションは未完成です。すべてのコンテンツを完成させるため、現在も作業を進めています。[進捗を確認 →](workshop/README.md)

### インタラクティブなワークショップ教材
**ブラウザー ベースのツールとガイド付き演習による、包括的な実践学習**

ワークショップ教材では、上記の章ごとのカリキュラムを補完する、体系的でインタラクティブな学習体験を提供します。このワークショップは、自分のペースで学ぶ場合にも、講師主導のセッションにも対応するよう設計されています。

#### 🛠️ ワークショップの特長
- **ブラウザー ベースのインターフェイス**: 検索、コピー、テーマ機能を備えた、MkDocs を活用したワークショップ
- **GitHub Codespaces との統合**: ワンクリックで開発環境をセットアップ
- <strong>体系的な学習パス</strong>: 8 モジュールのガイド付き演習 (合計 3～4 時間)
- <strong>段階的な学習方法</strong>: 導入 → 選択 → 検証 → 構造の理解 → 構成 → カスタマイズ → 削除 → まとめ
- **インタラクティブな DevContainer 環境**: ツールと依存関係を事前構成済み

#### 📚 ワークショップのモジュール構成
このワークショップは、テンプレートの発見からデプロイの習熟までを導く<strong>8 モジュールの段階的な学習方法</strong>に沿って進みます。

| モジュール | トピック | 実施内容 | 所要時間 |
|--------|-------|----------------|----------|
| **0. 導入** | ワークショップの概要 | 学習目標、前提条件、ワークショップの構成を理解する | 15 分 |
| **1. 選択** | テンプレートの発見 | AZD テンプレートを調べ、シナリオに適した AI テンプレートを選択する | 20 分 |
| **2. 検証** | デプロイと確認 | `azd up` を使用してテンプレートをデプロイし、インフラストラクチャが動作することを検証する | 30 分 |
| **3. 構造の理解** | 構造を把握する | GitHub Copilot を使って、テンプレートのアーキテクチャ、Bicep ファイル、コードの構成を調べる | 30 分 |
| **4. 構成** | azure.yaml の詳細 | `azure.yaml` の構成、ライフサイクル フック、環境変数を習得する | 30 分 |
| **5. カスタマイズ** | 自分の用途に合わせる | AI Search、トレース、評価を有効にし、シナリオに合わせてカスタマイズする | 45 分 |
| **6. 削除** | クリーンアップ | `azd down --purge` を使ってリソースを安全にプロビジョニング解除する | 15 分 |
| **7. まとめ** | 次のステップ | 達成事項と重要な概念を振り返り、学習を続ける | 15 分 |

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
- **本番環境向け AI アプリケーションをデプロイする**: AZD と Microsoft Foundry サービスを使用する
- **マルチエージェント アーキテクチャを習得する**: 連携する AI エージェント ソリューションを実装する
- **セキュリティのベスト プラクティスを実装する**: 認証とアクセス制御を構成する
- <strong>スケールに合わせて最適化する</strong>: コスト効率が高く、高性能なデプロイを設計する
- <strong>デプロイのトラブルシューティングを行う</strong>: よくある問題を自力で解決する

#### 📖 ワークショップのリソース
- **🎥 インタラクティブ ガイド**: [ワークショップ教材](workshop/README.md) - ブラウザー ベースの学習環境
- **📋 モジュールごとの手順**:
  - [0. 導入](workshop/docs/instructions/0-Introduction.md) - ワークショップの概要と目標
  - [1. 選択](workshop/docs/instructions/1-Select-AI-Template.md) - AI テンプレートを検索して選択する
  - [2. 検証](workshop/docs/instructions/2-Validate-AI-Template.md) - テンプレートをデプロイして確認する
  - [3. 構造の理解](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - テンプレートのアーキテクチャを調べる
  - [4. 構成](workshop/docs/instructions/4-Configure-AI-Template.md) - azure.yaml を習得する
  - [5. カスタマイズ](workshop/docs/instructions/5-Customize-AI-Template.md) - シナリオに合わせてカスタマイズする
  - [6. 削除](workshop/docs/instructions/6-Teardown-Infrastructure.md) - リソースをクリーンアップする
  - [7. まとめ](workshop/docs/instructions/7-Wrap-up.md) - 振り返りと次のステップ
- **🛠️ AI ワークショップ ラボ**: [AI ワークショップ ラボ](docs/chapter-02-ai-development/ai-workshop-lab.md) - AI に特化した演習
- **💡 クイック スタート**: [ワークショップ セットアップ ガイド](workshop/README.md#browser-based-guide) - 環境の構成

<strong>最適な対象</strong>: 企業研修、大学の講座、自分のペースでの学習、開発者向けブートキャンプ。

---

## 📖 詳細解説: AZD の機能

基本機能に加え、AZD は本番環境へのデプロイに役立つ強力な機能を提供します。

- **テンプレート ベースのデプロイ** - 一般的なアプリケーション パターン向けの事前構築済みテンプレートを使用
- **Infrastructure as Code** - Bicep または Terraform を使用して Azure リソースを管理  
- <strong>統合されたワークフロー</strong> - アプリケーションのプロビジョニング、デプロイ、監視をシームレスに実行
- <strong>開発者に優しい設計</strong> - 開発者の生産性と使いやすさを最適化

### **AZD + Microsoft Foundry: AI デプロイに最適**

**AI ソリューションに AZD を使う理由** AZD は AI 開発者が直面する主な課題に対応します。

- **AI 対応テンプレート** - Microsoft Foundry Models、Azure AI Services、ML ワークロード向けの事前構成済みテンプレート
- **セキュアな AI デプロイ** - AI サービス、API キー、モデル エンドポイント向けの組み込みセキュリティ パターン  
- **本番環境向け AI パターン** - スケーラブルでコスト効率の高い AI アプリケーション デプロイのベスト プラクティス
- **エンドツーエンドの AI ワークフロー** - モデル開発から適切な監視を備えた本番環境へのデプロイまで
- <strong>コストの最適化</strong> - AI ワークロード向けのスマートなリソース割り当てとスケーリング戦略
- **Microsoft Foundry との統合** - Microsoft Foundry のモデル カタログおよびエンドポイントにシームレスに接続

---

## 🎯 テンプレートとサンプルのライブラリ

### 注目: Microsoft Foundry テンプレート
**AI アプリケーションをデプロイする場合は、ここから始めましょう。**

> **注:** これらのテンプレートはさまざまな AI パターンを示しています。Azure Samples の外部テンプレートもあれば、ローカルで実装されたものもあります。

| テンプレート | 章 | 難易度 | サービス | 種類 |
|----------|---------|------------|----------|------|
| [**AI チャットを始める**](https://github.com/Azure-Samples/get-started-with-ai-chat) | 第 2 章 | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | 外部 |
| [**AI エージェントを始める**](https://github.com/Azure-Samples/get-started-with-ai-agents) | 第 2 章 | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| 外部 |
| [**Azure Search + OpenAI デモ**](https://github.com/Azure-Samples/azure-search-openai-demo) | 第 2 章 | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (既定) + Storage | 外部 |
| [**OpenAI チャット アプリのクイック スタート**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | 第 2 章 | ⭐ | AzureOpenAI + Container Apps + Application Insights | 外部 |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | 第 5 章 | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | 外部 |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | 第 8 章 | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | 外部 |
| [<strong>小売業向けマルチエージェントソリューション</strong>](examples/retail-scenario.md) | 第 5 章 | ⭐⭐⭐⭐ | 提案されたアーキテクチャとインフラストラクチャのひな型。アプリケーションの実装が必要 | <strong>ローカル設計図</strong> |

### 注目: 学習シナリオ一式
**学習する章に対応付けられた、本番環境対応のアプリケーション テンプレート**

| テンプレート | 学習する章 | 難易度 | 主な学習内容 |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | 第 2 章 | ⭐ | 基本的な AI デプロイ パターン |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | 第 2 章 | ⭐⭐ | Azure AI Search を使った RAG の実装 |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | 第 2 章 | ⭐⭐ | エージェントを活用したチャットと、サンプル固有の評価テスト |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | 第 5 章 | ⭐⭐⭐ | エージェント フレームワークと関数呼び出し |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | 第 8 章 | ⭐⭐⭐ | エンタープライズ AI オーケストレーション |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | 第 5 章 | ⭐⭐⭐⭐ | Customer エージェントと Inventory エージェントを使用するマルチエージェント アーキテクチャ |

### サンプルの種類別に学ぶ

> **📌 ローカル サンプルと外部サンプル:**  
> **ローカル サンプル** (このリポジトリ内) = 実装状況と前提条件について、サンプルの README を確認してください
> <strong>外部サンプル</strong> (Azure Samples) = リンク先のリポジトリをクローンしてください

#### ローカル サンプル (すぐに使用可能)
- [<strong>小売業向けマルチエージェントソリューション</strong>](examples/retail-scenario.md) - ARM インフラストラクチャのひな型を備えたアーキテクチャ設計図
  - 提案されている Customer エージェントと Inventory エージェントの役割
  - 監視、評価、アプリケーション コードは実装して検証する必要があります
  - リソースをプロビジョニングするだけでは、動作する小売業アプリケーションは完成しません

#### ローカル サンプル - コンテナー アプリケーション (第 2～5 章)
**このリポジトリには、コンテナー デプロイの包括的なサンプルがあります。**
- [**Container App のサンプル**](examples/container-app/README.md) - コンテナー化されたデプロイの完全ガイド
  - [シンプルな Flask API](../../examples/container-app/simple-flask-api) - ゼロへのスケーリングに対応した基本的な REST API
  - [マイクロサービス アーキテクチャ](../../examples/container-app/microservices) - 学習用の 2 サービス サンプル。本番環境向けの強化作業は別途必要です
  - クイック スタート、本番環境、上級者向けのデプロイ パターン
  - 監視、セキュリティ、コスト最適化のガイダンス

#### 外部サンプル - シンプルなアプリケーション (第 1～2 章)
**まずは、これらの Azure Samples リポジトリをクローンしてください。**
- [シンプルな Web アプリ - Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - 基本的なデプロイ パターン
- [静的 Web サイト - React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - 静的コンテンツのデプロイ
- [コンテナー アプリ - Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - REST API のデプロイ

#### 外部の例 - データベース統合 (第3～4章)  
- [データベースアプリ - C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - データベース接続のパターン
- [Functions + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - サーバーレスのデータ ワークフロー

#### 外部の例 - 高度なパターン (第4～8章)
- [Java マイクロサービス](https://github.com/Azure-Samples/java-microservices-aca-lab) - マルチサービス アーキテクチャ
- [Container Apps ジョブ](https://github.com/Azure-Samples/container-apps-jobs) - バックグラウンド処理  
- [エンタープライズ向け ML パイプライン](https://github.com/Azure/mlops-v2) - MLOps の参考パターン。すぐに使える AZD テンプレートではありません

### 外部テンプレート コレクション
- [**公式 AZD テンプレート ギャラリー**](https://azure.github.io/awesome-azd/) - 厳選された公式およびコミュニティ テンプレートのコレクション
- [**Azure Developer CLI テンプレート**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) - Microsoft Learn のテンプレート ドキュメント
- [**Examples ディレクトリ**](examples/README.md) - 詳細な解説付きのローカル学習用サンプル

---

## 📚 学習リソースと参考資料

### クイック リファレンス
- [<strong>コマンド早見表</strong>](resources/cheat-sheet.md) - 章ごとに整理された必須の azd コマンド
- [<strong>用語集</strong>](resources/glossary.md) - Azure および azd の用語  
- [<strong>よくある質問</strong>](resources/faq.md) - 学習する章ごとに整理されたよくある質問
- [<strong>学習ガイド</strong>](resources/study-guide.md) - 総合的な演習問題

### 実践ワークショップ
- [**AI ワークショップ ラボ**](docs/chapter-02-ai-development/ai-workshop-lab.md) - AI ソリューションを AZD でデプロイできるようにする (2～3時間)
- [**インタラクティブ ワークショップ**](workshop/README.md) - MkDocs と GitHub Codespaces を使った、8モジュールのガイド付き演習
  - 内容: 導入 → 選択 → 検証 → 分解 → 構成 → カスタマイズ → 削除 → まとめ

### 外部の学習リソース
- [Azure Developer CLI のドキュメント](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure アーキテクチャ センター](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure 料金計算ツール](https://azure.microsoft.com/pricing/calculator/)
- [Azure の状態](https://status.azure.com/)

### エディター向け AI エージェント スキル
- [**skills.sh の Microsoft Azure スキル**](https://skills.sh/microsoft/github-copilot-for-azure) - Azure AI、Foundry、デプロイ、診断、コスト最適化などに役立つ、オープンなエージェント スキル37個。GitHub Copilot、Cursor、Claude Code、または対応する任意のエージェントにインストールできます:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 トラブルシューティング クイック ガイド

**初心者によくある問題と、すぐにできる解決策:**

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
<summary><strong>❌ 「サブスクリプションが見つかりません」または「サブスクリプションが設定されていません」</strong></summary>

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
<summary><strong>❌ 「InsufficientQuota」または「クォータを超過しました」</strong></summary>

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
<summary><strong>❌ 「認証に失敗しました」または「トークンの有効期限が切れています」</strong></summary>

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
<summary><strong>❌ 「リソースは既に存在します」または名前の競合</strong></summary>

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
- シンプルな Web アプリ: 5～10分
- データベースを含むアプリ: 10～15分
- AI アプリケーション: 15～25分 (OpenAI のプロビジョニングには時間がかかります)

```bash
# Check progress
azd show

# If stuck >30 minutes, check Azure Portal:
azd monitor --overview
# Look for failed deployments
```
</details>

<details>
<summary><strong>❌ 「アクセス許可が拒否されました」または「許可されていません」</strong></summary>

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
<summary><strong>❌ デプロイしたアプリケーションの URL が見つからない</strong></summary>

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

- **よくある問題ガイド:** [詳しい解決策](docs/chapter-07-troubleshooting/common-issues.md)
- **AI 固有の問題:** [AI のトラブルシューティング](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **デバッグ ガイド:** [ステップごとのデバッグ](docs/chapter-07-troubleshooting/debugging.md)
- **サポートを受ける:** [Azure Discord](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 コースの修了と認定

### 進捗状況の確認
各章の学習進捗を記録しましょう:

- [ ] **第1章**: 基礎とクイック スタート ✅
- [ ] **第2章**: AI ファーストの開発 ✅  
- [ ] **第3章**: 構成と認証 ✅
- [ ] **第4章**: Infrastructure as Code とデプロイ ✅
- [ ] **第5章**: マルチエージェント AI ソリューション ✅
- [ ] **第6章**: デプロイ前の検証と計画 ✅
- [ ] **第7章**: トラブルシューティングとデバッグ ✅
- [ ] **第8章**: 本番環境とエンタープライズのパターン ✅

### 学習内容の確認
各章を終えたら、次の方法で知識を確認しましょう:
1. <strong>実践演習</strong>: その章のハンズオン デプロイを完了する
2. <strong>理解度チェック</strong>: その章のよくある質問のセクションを確認する
3. <strong>コミュニティでのディスカッション</strong>: Azure Discord で体験を共有する
4. <strong>次の章</strong>: 次の難易度レベルに進む

### コース修了のメリット
すべての章を修了すると、次のことを達成できます:
- <strong>本番環境での経験</strong>: 実際の AI アプリケーションを Azure にデプロイした経験
- **プロフェッショナル スキル**: エンタープライズ対応のデプロイ能力  
- <strong>コミュニティでの評価</strong>: Azure 開発者コミュニティの積極的なメンバー
- <strong>キャリアアップ</strong>: 需要の高い AZD と AI のデプロイに関する専門知識

---

## 🤝 コミュニティとサポート

### ヘルプとサポートを受ける
- <strong>技術的な問題</strong>: [バグの報告や機能のリクエスト](https://github.com/microsoft/azd-for-beginners/issues)
- <strong>学習に関する質問</strong>: [Microsoft Azure Discord コミュニティ](https://discord.gg/microsoft-azure) および [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **AI に関するサポート**: こちらに参加してください: [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- <strong>ドキュメント</strong>: [Azure Developer CLI の公式ドキュメント](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### Microsoft Foundry Discord のコミュニティから得られる知見

**コミュニティで話題になっているトピック:**
- マルチサービスのデプロイ、資格情報の管理、本番環境への対応
- AI 固有のテンプレート、トラブルシューティング ガイド、ベスト プラクティス

**コミュニティに参加して、次のことをしましょう:**
- AZD と AI の活用経験を共有し、サポートを受ける
- 新しい AI テンプレートの先行プレビューにアクセスする
- AI のデプロイに関するベスト プラクティスに貢献する
- AI と AZD の今後の機能開発に意見を反映する

### コースへの貢献
皆さんからの貢献を歓迎します! 詳細については、 [貢献ガイド](CONTRIBUTING.md) をお読みください。対象となる内容:
- <strong>コンテンツの改善</strong>: 既存の章やサンプルを充実させる
- <strong>新しいサンプル</strong>: 実際のシナリオやテンプレートを追加する  
- <strong>翻訳</strong>: 多言語対応の維持に協力する
- <strong>バグ報告</strong>: 正確性と明確さを向上させる
- <strong>コミュニティの行動規範</strong>: 誰もが参加できるコミュニティのガイドラインに従う

---

## 📄 コース情報

### ライセンス
このプロジェクトは MIT License の下でライセンスされています。詳細については [LICENSE](../../LICENSE) ファイルをご覧ください。

### Microsoft の関連学習リソース

私たちのチームは、ほかにも包括的な学習コースを提供しています:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![初心者向け LangChain4j](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![初心者向け LangChain.js](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![初心者向け LangChain](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agents
[![初心者向け AZD](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![初心者向け Edge AI](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![初心者向け MCP](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![初心者向け AI エージェント](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### 生成 AI シリーズ
[![初心者向け生成 AI](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![生成 AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![生成 AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![生成 AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### コア学習
[![初心者向け機械学習](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![初心者向けデータ サイエンス](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![初心者向け AI](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![初心者向けサイバーセキュリティ](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![初心者向け Web 開発](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![初心者向け IoT](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![初心者向け XR 開発](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot シリーズ
[![AI ペア プログラミング向け Copilot](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![C 向け Copilot#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot アドベンチャー](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ コースのナビゲーション

**🚀 学習を始める準備はできましたか?**

<strong>初心者の方</strong>: こちらから始めましょう: [第1章: 基礎とクイック スタート](#-chapter-1-foundation--quick-start)  
**AI 開発者の方**: こちらへ進みましょう: [第2章: AI ファーストの開発](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
<strong>経験豊富な開発者の方</strong>: こちらから始めましょう: [第3章: 構成と認証](#️-chapter-3-configuration--authentication)

<strong>次のステップ</strong>: [第1章を始める - AZD の基礎](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->