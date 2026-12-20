# 変更履歴 - AZD For Beginners

## はじめに

この変更履歴では、AZD For Beginnersリポジトリにおける重要な変更、更新、改善をすべて記録しています。セマンティックバージョニングの原則に従い、バージョン間の変更点を理解できるよう、この記録を管理しています。

## 学習目標

この変更履歴を確認すると、次のことができます。
- 新機能や追加コンテンツを把握する
- 既存のドキュメントに加えられた改善を理解する
- 正確性を確保するため、バグ修正や訂正を追跡する
- 学習教材が時間とともにどのように進化してきたかを確認する

## 学習成果

変更履歴を確認すると、次のことができるようになります。
- 学習に利用できる新しいコンテンツやリソースを特定する
- どのセクションが更新または改善されたかを理解する
- 最新の教材に基づいて学習計画を立てる
- 今後の改善に向けて、フィードバックや提案を寄せる

## バージョン履歴

### [Unreleased] - 2026-12-10

#### サンプルのモダナイズと検証
- 記録されたazd **1.40.2**, 現在のローカルアプリケーションの依存関係、および現行のコアリリースとFoundryバンドルの最小バージョンとの差。
- 4つのローカルアプリケーションをモダナイズし、ドキュメントに記載されたAzure連携動作を検証しました。Flask CRUD、ゲートウェイの/製品リクエストと相関テレメトリ、適切なマネージドIDを使用したSQL永続化、会話履歴に対応したパスワードレスチャット。
- 小売モデルの/バージョン、/SKUの既定値を修正し、完了応答、完全一致の回答、埋め込み形状、リダイレクト、プライベートエラーに対する保護機能を備えた合成Entraベースの推論チェッカーを追加しました。ドキュメントCIでは、Azure資格情報なしで小売関連の11件の回帰テストを実行します。
- Bookworm dev-containerの機能イメージを完全に構築し、Docker機能、オプションのNodeパッケージのインストール、Azure CLIのパッケージングに関する問題を修正しました。
- 外部リポジトリ10件の参照先を固定し、全20のコンポーネントの結果を記録しました。内訳は、イメージ4件、# C APIのコンパイル2件、Javaモジュールのビルド5件、/テストチェックが完了し、9ユニットは未解決のままです。

#### ドキュメントと学習パス
- コースと各章のエントリーポイントから、 [サンプル検証記録](examples/VALIDATION.md) へリンクし、過去の各章レビューと新たに実行したサンプルチェックを分けました。
- を更新し、 [学習ガイド](resources/study-guide.md) と初心者向けクイックスタートで、アーカイブ済みのtodoテンプレートではなく、保守されているFlaskサンプルを使用するようにしました。
- 実行可能なローカルアプリケーション、小売用プレースホルダー、外部ソースのビルド、モデル推論、本番環境対応の作業を区別しました。
- 外部デプロイ計画を5種類に分けて記録し、合成データのみの使用、パスワードレス認証、明示的なクリーンアップ責任を記載しました。

#### 制限事項とプライバシー
- 小売環境の完全なマルチリージョンプロビジョニングは、サービス容量の不足とサービス側のプロビジョニング制限によりブロックされています。在庫の/埋め込み推論が成功しても、小売アプリケーション全体の認証にはなりません。
- 既定のdev-container post-createでは、公開PyPIのTLSエラーが発生しました。証明書を検証する明示的なミラー経路は正常に動作しました。特権を要するDocker-in-Dockerのランタイムと、対話型Codespacesの起動はテストしていません。
- 外部ビルドチェックにはクリーンな公開ソースを使用し、代替の公開パッケージ転送手段は明示的に記載しました。外部クラウドへのデプロイ、プライベートデータ、保存されたAPIキーやパスワードは使用していません。
- 公開記録では、非公開のアカウントや/リソース識別子、エンドポイント値、環境ダンプ、トークン、モデル出力、ベクトルを省略しています。アーカイブ済みの参照や以前の変更履歴は過去の記録であり、現在のデプロイ推奨事項ではありません。
- 別途承認された小売環境のクリーンアップは完了し、リソースグループが存在しないことも明示的に確認しました。専用のチャット用Foundryグループは引き続き存在し、保持されています。元の一時グループと未使用のフォールバックグループは存在しません。削除は再申請しておらず、無関係なリソースの削除や論理削除済みリソースの消去も行っていません。

### [v3.25.0] - 2026-11-09

#### Microsoft Foundry拡張機能1.0が一般提供開始

この `microsoft.foundry` 1.0バンドルは **正式リリースされ、一般提供が開始されました**, と発表されたのは [2026年11月5日](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)です。コースでは今後のリリースではなく、リリース済みのGAワークフローを解説します。AZDの利用を開始するには **1.37.0以降** を使用し、 `azd ext install microsoft.foundry`.

#### 今回のコース更新で利用可能になった内容
- 英語版のガイダンスでは、GAバンドルを既定のインストール方法として扱い、個別にバージョン管理される7つのコア拡張機能について説明しています。
- 「 [ホステッドエージェントのチュートリアル](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) 」では、上流のPython Agent Framework Responses APIサンプル、現行のuv、Python 3.13以降、新規または/既存プロジェクトの選択、モデルの再利用、レビューを扱います。 `azure.yaml`.
- ローカルからクラウドへのワークフローでは、Agent Inspectorによるテスト、Azure連携のモデル呼び出しコスト、リモートでのコードビルド、デプロイ済みアプリケーションの呼び出し、クラウドトレース、デプロイプレビュー、ログ、診断について扱います。
- 別途、評価に関するガイダンスでは、データセットの生成とレビュー、/ルーブリック、名前付き評価の構成、アセットの登録、結果の確認を扱います。以前の評価/最適化手順は移行履歴であり、現在のリリースの基準ではありません。
- Foundry CI/CDガイダンスでは、ランナーへの拡張機能のインストール、認証済みデプロイ、評価アセットへの/アクセス、明示的な品質ゲートについて扱います。
- クリーンアップのガイダンスでは、新規作成したFoundryプロジェクトと再利用したプロジェクトを区別します。ワークショップから別個のGA演習にリンクしていますが、サンプル固有のテストは置き換えていません。
- コースのナビゲーション、学習目標、セットアップの前提条件、チートシート、FAQ、学習ガイドはGAワークフローに合わせて更新されています。生成された翻訳は手動で編集していません。

#### レビュー範囲
- GA発表、リンク先のMicrosoft Learnガイダンス、上流サンプルの構成に基づいています。Azure環境の実プロビジョニング、デプロイ、モデル呼び出し、評価は行っていません。
- バンドルのGAは、すべてのオプション機能、個別の拡張機能、SDKのGAを意味するものではなく、例が本番環境に適していることを保証するものでもありません。

### [v3.24.0]- 2026-11-04

#### 修正
- 英語版コースのナビゲーション、移動したページのパス、欠落したアンカー、古くなった外部参照を修正しました。これには、Chapter 2から本番AIガイドへのリンクも含まれます。
- 公開済みのAZD 1.37.2、agents 1.0.0-beta.23、evaluations 1.0.0-beta.2に照らして現行のガイダンスを確認しました。別個の `azd ai eval` ワークフローと最適化構成の移行について記載しました。
- 未対応のCLIフラグ、認証の境界、平文の環境変数や/シークレットに関するガイダンス、インフラストラクチャの更新、モデル構成、破壊的な復旧例を修正しました。
- 実際のフック、構成入力、評価テスト、レッドチームの開始方法、可観測性など、現行のAI Agentsサンプルに合わせてワークショップを更新しました。
- サンプル実装に関する主張を修正し、関連するアプリケーションの/インフラストラクチャ/構成の問題を修正しました。小売アーキテクチャの資料は、完全に動作するアプリケーションとは明確に区別しています。
- CodeQLの言語マトリックスを復元し、dev containerでサポート対象のNode.js 24を選択するとともに、バージョン確認コマンドが失敗した場合にセットアップ検証ツールがその旨を報告するようにしました。

#### 追加した内容
- 英語版のみのオフラインリンク/アンカーチェッカー、回帰テスト、厳格モードでワークショップもビルドするドキュメントワークフローを追加しました。生成された翻訳と翻訳済み画像は対象外です。

#### 検証範囲
- ソース、構文、構成、ローカルでの動作、ネットワークリンクのチェックでは、Azureへの実デプロイ可能性、クォータ、RBAC、リージョンごとのモデル提供状況、課金、セキュリティコンプライアンス、本番環境への対応は確認できません。
- 以下の過去の記録は履歴であり、現在のコマンドやリリースの手順ではありません。

### [v3.23.0] - 2026-07-13

#### AZD 1.27.1更新：バージョン情報の最新化
**このバージョンでは、コースを次のものに照らして再検証しています。 `azd` `1.27.1` (2026年7月時点の最新安定版リリース) および現行のプレビュー版AI agent拡張機能 `azure.ai.agents` `1.0.0-beta.5`。1.26.0、1.27.0、1.27.1のリリースを受けて、「検証済み」バナーをすべて最新の状態にしました。.**

#### 変更点
- **✅ 検証の基準を更新** し、 `azd 1.25.6` (2026年6月) から `azd 1.27.1` (2026年7月) へ変更しました。ルートREADME、各章のREADME、Chapter 1のdev-containerレッスン (（バージョン固定の例を含む）)、Chapter 4のカスタムテンプレートレッスン、Chapter 5のマルチエージェントレッスン、ワークショップのドキュメントが対象です。
- **🤖 Chapter 2の基準を更新** し、 `azd 1.23.12` (2026年3月) から `azd 1.27.1` に変更しました。 `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`検証メモの日付も更新し、 `microsoft-foundry-integration.md`2026-07-13に更新しました。
- **🧩 AI agent拡張機能を更新** し、 `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` Chapter 2のREADMEと `1.0.0-beta.5` ワークショップの検証例で現行の `agents.md`
- **🧪 リリースを使用しました。** (`azd version` 出力も) 更新しました。 `1.27.1`

#### 関連するazdリリースの注記 (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** Azure FunctionsのFlex ConsumptionでのGoサポート、 `azd config sub-filter` テナント単位のサブスクリプションフィルター、自己完結型の拡張機能バンドル (`azd x pack --bundle`)、および `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** Azure AI Foundryプロジェクトのモデリング、/agentsの直接操作、 `azure.yaml` (Bicepを使わない/Terraformを使わないinit)、App Serviceのコンテナー デプロイのサポート (`host: appservice` + `language: docker`)、コマンド用の直接 `-s/--source` コマンド `azd extension` 、および `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` フラグ。 `azd extension install`非推奨モデルはカタログから除外/され、クォータの確認は既定で省略されます。また、複数のバグが修正されました。

#### 更新したファイル
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md`
- `docs/chapter-01-foundation/dev-containers.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/ai-model-deployment.md`
- `docs/chapter-02-ai-development/ai-workshop-lab.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-04-infrastructure/custom-templates.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-08-production/README.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`

### [v3.22.0] - 2026-06-16

#### 初心者向けの不足部分を補完 #2：テンプレート作成、Dev Containers、Pulumi、Azure DevOps、サービスプリンシパルなど
**このバージョンでは、azd-coverage分析で見つかった残りの中級者向けの不足を補っています。独自テンプレートの作成と公開、再現可能なdev-container/およびCodespaces環境、Pulumiインフラストラクチャプロバイダー、Azure DevOps CI/CDのチュートリアル、サービスプリンシパル認証、ホスト選択のガイダンス、 (AKS/Spring Apps、), `azd restore`/`azd package` フックのエラー処理、チームで/共有する環境の運用方法について扱います。.**

#### 追加した内容
- **🧱 Chapter 4に新しいレッスンを追加** `docs/chapter-04-infrastructure/custom-templates.md` — 独自のazdテンプレートの作成：必須の構造 (`azure.yaml`, `infra/`, `src/`)、 `metadata.template` フィールド、 `uniqueString()` リソーストークンと `azd-env-name` タグを使ったインフラストラクチャのパラメーター化、 `azd init --template <local-path>`によるローカルテスト、GitHubへの公開、Awesome AZDギャラリーへの投稿。
- **📦 Chapter 1に新しいレッスンを追加** `docs/chapter-01-foundation/dev-containers.md` — Dev ContainersとGitHub Codespacesを使った再現可能なazd環境：最小構成の `.devcontainer/devcontainer.json` と公式の `ghcr.io/azure/azure-dev/azd` 機能、言語固有の機能、 `docker-in-docker` コンテナーホスト向け `azd auth login --use-device-code` リモートサインイン向け
- **🧩 azdでのPulumi** セクションを `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`に追加。Pulumiのフォルダー構成、azd環境に対応付けたスタック、必須の出力値/のタグ付け、同一の `azd up` / `azd down` ワークフローについて扱います。
- **🎯 ホスト選択のガイダンス** を `docs/chapter-04-infrastructure/provisioning.md` に追加。 `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`、および `springapp`の初心者向け比較に加え、AKSまたはAzure Spring Appsを選択する際のガイダンスを記載しています。
- **🛠️ Azure DevOps CI/CDのチュートリアル** を `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`に追加。ワークロードIDフェデレーションを使ったサービス接続 (（OIDC）)、生成される `azure-dev.yml`、変数グループの設定について扱います。
- **🔑 サービスプリンシパル (パターン4)** を `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`に追加。 `azd auth login` クライアントシークレットを使う方法とフェデレーション/OIDC資格情報を使う方法、使用する場面、安全な資格情報の保管について扱います。
- **🪝 フックのエラー処理** サブセクションを `docs/chapter-04-infrastructure/deployment-guide.md` に追加。終了コードと `set -e`, `continueOnError`、フックの単独テストを `azd hooks run`で実施する方法、OS固有のシェルについて扱います。 `--debug`
- **👥 チームで / 共有する環境** セクションを `docs/chapter-03-configuration/configuration.md` に追加。何を `.azure/`に置くか、gitignoreに追加するもの、開発者ごとの環境、 `azd env list`/`select`、CI/CDでの環境値の指定方法について扱います。
- **🧰 `azd restore` および拡充 `azd package`** 内の説明を `resources/cheat-sheet.md` — 依存関係を復元し、デプロイせずにデプロイ可能な成果物をビルド

#### 変更点
- **🧭 第4章のレッスン表** 新しい「独自テンプレートの作成」レッスンを追加 (レッスン3)
- **🧭 第1章のレッスン表** 新しい「Dev Containers と Codespaces」レッスンを追加 (レッスン5)。ナビゲーションフッターを相互に接続し、 `bring-your-own-app.md` と `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### 初心者向けギャップ補完：実践的なマルチエージェントレッスン、「既存アプリの活用」、Terraform、CI/CD の手順解説
**このバージョンでは、初心者向けガイドを完成させるうえで大きな不足点を補うため、2つの実践的な新レッスンを追加しました (デプロイ可能なマルチエージェントの手順解説と、既存アプリへの azd の追加)に加え、初心者向けのフック入門、azd を使った Terraform のセクション、GitHub Actions パイプラインの段階的な手順解説、新しいプレビュー拡張機能の解説、明示的なデプロイ検証チェックリストを追加.**

#### 追加
- **🤝 第5章に新しいレッスン** `docs/chapter-05-multi-agent/multi-agent-basics.md` — 実践形式でデプロイ可能な2エージェントの手順解説 (オーケストレーター＋専門エージェント) 実際のテンプレートを使用 (`contoso-creative-writer`)。マルチエージェントを使う場面、 `azd up` ワークフロー、デプロイされたリソースの理解、エージェント間のトレース、カスタマイズ、クリーンアップを扱います
- **📦 第1章に新しいレッスン** `docs/chapter-01-foundation/bring-your-own-app.md` — 既存のプロジェクトに azd を追加する方法 `azd init` (「現在のディレクトリのコードを使用」)の理解 `azure.yaml` と `infra/`, `azd infra generate`、ホストの検出、 `azd up`
- **🌐 azd を使った Terraform** のセクションを `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` 設定、 `.tf` フォルダー構成、必須の `AZURE_*` 出力と `azd-env-name` タグ付け、および同一の `azd up` / `azd down` ワークフロー (Terraform がサポートされていると説明しながら Bicep しか示していなかったギャップを解消)
- **⚙️ GitHub Actions の段階的な手順解説** の `docs/chapter-08-production/production-ai-practices.md` — GitHub リポジトリから自動デプロイまで： `azd pipeline config`、OIDC フェデレーション資格情報 (保存済みシークレット不要)、生成された `azure-dev.yml`、シークレットと変数の使い分けに関するガイダンス
- **🪝 初心者向け「フックは初めてですか？」入門** の `docs/chapter-04-infrastructure/deployment-guide.md` — フックとは何か、フックステージの一覧、最小構成の最初のフック、手動でフックを実行する方法 `azd hooks run`
- **✅ "デプロイの検証」チェックリスト** のステップ5に追加 `docs/chapter-01-foundation/first-project.md` — スモークテスト、ヘルスエンドポイントの確認、明示的な成功条件
- **🧩 新しいプレビュー拡張機能の解説** `azure.ai.skills` および `azure.ai.connections` (その概要と利用する場面) に追加 `docs/chapter-08-production/production-ai-practices.md`

#### 変更点
- **🧭 第5章のレッスン表** を修正： `multi-agent-basics.md` レッスン1になりました (唯一の完全な実践形式のレッスン)。レッスン2は第6章にあること、および Retail シナリオはワンコマンドで使えるテンプレートではなく、アーキテクチャの設計図であることを正確に表示
- **🧭 第1章のレッスン表** 新しい「既存アプリの活用」レッスンを追加 (レッスン4)
- **🔗 ナビゲーションフッター** を更新： `first-project.md` 次のページへのリンクを追加 `bring-your-own-app.md`

#### 修正
- **🧱 「説明されているが不足している」Terraform のギャップを解消** — これまでのコースでは、実例を示さずに Terraform のサポートに言及していました
- **🔀 誤解を招く第5章の相互リンクを修正** アーキテクチャの設計図しかないにもかかわらず、マルチエージェントの完全な実装があるかのように示していました

#### 更新ファイル
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md` *(新規)*
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md` *(新規)*
- `docs/chapter-08-production/production-ai-practices.md`

---

### [v3.20.0] - 2026-06-16

#### AZD 1.25.6 の更新、エージェントのライフサイクル全コマンド、Aspire への名称変更
**このバージョンでは、コースを次の内容に照らして再検証し `azd` `1.25.6` (2026年6月) および `azure.ai.agents` `0.1.40-preview` 拡張機能を反映するとともに、AI ガイダンスを「エージェントのスキャフォールド作成」からエージェントのライフサイクル全体へと拡充 (テスト → 評価 → 最適化 → 検査 → 削除)を紹介し、新しい `azure.ai.skills` および `azure.ai.connections` プレビュー拡張機能を取り上げ、「.NET Aspire」から「Aspire」への製品名変更について記載.**

#### 追加
- **🔁 エージェントのライフサイクル全体を網羅** ドキュメント全体を通して、初心者と AI エンジニア向けに説明：
  - `docs/chapter-01-foundation/azd-basics.md` — ライフサイクル表 (スキャフォールド作成 → テスト → 測定 → 改善 → 検査 → クリーンアップ) を拡張機能と AI コマンドのセクションに追加
  - `docs/chapter-08-production/production-ai-practices.md` — 「エージェントのライフサイクル管理」セクションを新設し、以下を解説： `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`および `delete --force`
  - `resources/cheat-sheet.md` — AI エージェントコマンドを拡充し、以下を追加： `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`および `delete --force`
- **🧩 新しいプレビュー拡張機能** をドキュメント化： `azure.ai.skills` (再利用可能なエージェントスキル) および `azure.ai.connections` (Foundry 接続) を拡張機能一覧とチートシートに追加
- **⏱️ 応答時間に関するガイダンス** — `azd ai agent invoke` の例に、合計レイテンシーと最初のバイトまでの時間が出力されることを追記
- **📌 バージョンバナー** をルート README に追加し、学習者に `azd version` および `azd upgrade`

#### 変更点
- **✅ 検証の基準を更新** から `azd 1.23.12` (2026年3月) から `azd 1.25.6` (2026年6月) へ。すべての章の README とワークショップのドキュメントを更新
- **🤖 第2章の拡張機能に関する注記** を以下から更新 `azure.ai.agents` `0.1.18-preview` へ `0.1.40-preview`
- **🧪 ワークショップの検証例** (`azd version` の出力) を以下に更新 `1.25.6`
- **🧭 README の「azd の最新情報」"** を更新し、エージェントのライフサイクル全体、新しい AI 拡張機能、最近の使い勝手の改善を紹介 (`azd init` 冪等性、 `azd auth login` 古いトークンのクリア、 `azd tool` 初回実行時のプロンプト)
- **📖 第2章の agents.md (オプション4)** で、デプロイ後のライフサイクルコマンドを学習者に案内するように変更。それ以前の `azd up`

#### 修正
- **🏷️ 製品名** — Aspire の名称変更に関する注記を追加 (「.NET Aspire」は「Aspire」に変更)。azd の Aspire サポートに変更はありません
- **🔎 リリースの実地検証** Azure Developer CLI のリリースフィードで確認：安定版 CLI `1.25.6` (2026-06-12) および `azure.ai.agents` `0.1.40-preview` (2026-06-15)

#### 更新ファイル
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-08-production/README.md`
- `docs/chapter-08-production/production-ai-practices.md`
- `resources/cheat-sheet.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`

---

### [v3.19.1] - 2026-03-27

#### 初心者向けオンボーディングの明確化、セットアップ検証、AZD コマンドの最終整理
**このバージョンでは、AZD 1.23 の検証一巡を受けて、初心者向けにドキュメントを見直しました。AZD を優先する認証ガイダンスを明確にし、ローカルセットアップ検証スクリプトを追加し、主要コマンドを最新の AZD CLI で確認するとともに、変更履歴以外に残っていた古い英語ソースのコマンド表記をすべて削除しました.**

#### 追加
- **🧪 初心者向けセットアップ検証スクリプト** を追加 `validate-setup.ps1` および `validate-setup.sh` 第1章を始める前に必要なツールがそろっているか、学習者が確認できるようにしました
- **✅ セットアップ検証手順を冒頭に追加** ルート README と第1章の README に追加し、不足している前提条件を `azd up`

#### 前に検出できるようにしました
- **🔐 変更点** 初心者向けの認証ガイダンス `azd auth login` を AZD ワークフローの主要な方法として一貫して扱うよう変更 `az login` Azure CLI コマンドを直接使用する場合を除き、任意であることを明記
- **📚 第1章のオンボーディングの流れ** インストール、認証、初回デプロイの手順に進む前に、ローカル環境のセットアップを検証するよう学習者を案内
- **🛠️ 検証ツールのメッセージ** AZD のみを使う初心者向け手順において、必須要件と任意の Azure CLI 警告を明確に区別
- **📖 設定、トラブルシューティング、サンプルのドキュメント** 以前は文脈なしに並べていた、必須の AZD 認証と任意の Azure CLI サインインを区別するよう変更

#### 修正
- **📋 英語ソースに残っていたコマンド表記** チートシートの `azd config show` を含め、現在の AZD の形式に更新 `azd monitor --overview` Azure Portal の概要に関するガイダンスを意図した箇所を修正
- **🧭 第1章の初心者向けの説明** すべてのテンプレートと Azure リソースでエラーが一切発生しない、またはロールバックされると保証するような過剰な表現を緩和
- **🔎 CLI の実地検証** 以下の現在のサポート状況を確認： `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`および `azd down --force --purge`

#### 更新ファイル
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-01-foundation/installation.md`
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `examples/container-app/README.md`
- `examples/database-app/README.md`
- `resources/cheat-sheet.md`
- `validate-setup.ps1`
- `validate-setup.sh`

---

### [v3.19.0] - 2026-03-26

#### AZD 1.23.12 の検証、ワークショップ環境の拡充、AI モデルの更新
**このバージョンでは、ドキュメントを次の内容に照らして検証し `azd` `1.23.12`、古くなった AZD コマンドの例を更新し、AI モデルのガイダンスを最新の既定値に合わせるとともに、ワークショップの手順を GitHub Codespaces 以外にも広げ、dev containers とローカルクローンにも対応しました.**

#### 追加
- **✅ 主要な章とワークショップのドキュメントに検証メモを追加** 新旧の CLI ビルドを使用する学習者に、検証済みの AZD 基準を明示
- **⏱️ デプロイのタイムアウトに関するガイダンス** を使った時間のかかる AI アプリのデプロイ向けに追加 `azd deploy --timeout 1800`
- **🔎 拡張機能の検査手順** に `azd extension show azure.ai.agents` を加え、AI ワークフローのドキュメントに追加
- **🌐 ワークショップ環境のガイダンスを拡充** MkDocs を使った GitHub Codespaces、dev containers、ローカルクローンを対象に

#### 変更点
- **📚 章の導入 README** の検証に基づくことを一貫して記載 `azd 1.23.12` 基礎、設定、インフラストラクチャ、マルチエージェント、デプロイ前、トラブルシューティング、本番運用の各セクションを対象
- **🛠️ AZD コマンドの参照** ドキュメント全体で現在の形式に更新：
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` または `azd env get-value(s)` 状況に応じて使い分け
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` Application Insights の概要を意図した箇所
- **🧪 プレビュー環境のプロビジョニング例** など、現在サポートされている使い方に合わせて簡素化 `azd provision --preview` および `azd provision --preview -e production`
- **🧭 ワークショップの流れ** Codespaces だけでの実行を前提とせず、Codespaces、dev container、ローカルクローンのいずれでも学習者がラボを完了できるよう更新
- **🔐 認証ガイダンス** を AZD ワークフローで優先するよう変更 `azd auth login` Azure CLI コマンドを直接使用する場合は任意として扱う `az login` よう整理

#### 修正
- **🪟 Windows のインストールコマンド** 現在のパッケージ表記に統一 `winget` をインストールガイドで使用
- **🐧 Linux のインストールガイダンス** サポートされていないディストリビューション固有の `azd` パッケージマネージャーの手順を避け、適切な場合はリリースアセットを案内するよう修正
- **📦 AIモデルの例** 次のような古いデフォルト設定から更新 `gpt-35-turbo` および `text-embedding-ada-002` 次のような最新の例へ `gpt-4.1-mini`, `gpt-4.1`および `text-embedding-3-large`
- **📋 デプロイと診断のスニペット** ログ、スクリプト、トラブルシューティング手順で、最新の環境コマンドと状態確認コマンドを使用するよう修正
- **⚙️ GitHub Actions のガイダンス** 次のものから更新 `Azure/setup-azd@v1.0.0` 次のものへ `Azure/setup-azd@v2`
- **🤖 MCP/Copilot の同意に関するガイダンス** 次のものから更新 `azd mcp consent` 次のものへ `azd copilot consent list`

#### 改善点
- **🧠 AI の章のガイダンス** プレビューの影響を受けやすい動作について、より適切に説明するようになりました `azd ai` 動作、テナント固有のログイン、最新の拡張機能の使用方法、および更新されたモデルのデプロイに関する推奨事項
- **🧪 ワークショップの手順** より現実的なバージョンの例を使用し、実習ラボ向けの環境設定の説明を明確化
- **📈 本番環境およびトラブルシューティングのドキュメント** 最新の監視、フォールバックモデル、コスト階層の例により適合

#### 更新されたファイル
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-01-foundation/installation.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/ai-model-deployment.md`
- `docs/chapter-02-ai-development/ai-workshop-lab.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-03-configuration/configuration.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-06-pre-deployment/preflight-checks.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `docs/chapter-07-troubleshooting/common-issues.md`
- `docs/chapter-08-production/README.md`
- `docs/chapter-08-production/production-ai-practices.md`
- `workshop/README.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/1-Select-AI-Template.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`
- `workshop/docs/instructions/3-Deconstruct-AI-Template.md`
- `workshop/docs/instructions/5-Customize-AI-Template.md`

---

### [v3.18.0] - 2026-03-16

#### AZD AI CLI コマンド、コンテンツ検証、テンプレートの拡充
**このバージョンでは、次の内容が追加されます `azd ai`, `azd extension`および `azd mcp` AI 関連のすべての章におけるコマンドの網羅性を高め、agents.md の壊れたリンクと非推奨コードを修正し、チートシートを更新するとともに、検証済みの説明と新しい Azure AI AZD テンプレートを使って Example Templates セクションを全面的に刷新しました.**

#### 追加
- **🤖 AZD AI CLI の対応** 7 個のファイルにわたって (以前は第 8 章のみ):
  - `docs/chapter-01-foundation/azd-basics.md` — 「Extensions and AI Commands」セクションを新設し、次を紹介 `azd extension`, `azd ai agent init`および `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` — オプション 4: `azd ai agent init` 比較表付き (テンプレート方式とマニフェスト方式)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` — 「AZD Extensions for Foundry」および「Agent-First Deployment」のサブセクション
  - `docs/chapter-05-multi-agent/README.md` — クイックスタートに、テンプレートベースとマニフェストベースの両方のデプロイ方法を掲載
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — デプロイセクションに次を追加 `azd ai agent init` オプション
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` — 「診断のための AZD AI 拡張機能コマンド」サブセクション
  - `resources/cheat-sheet.md` — 次を含む「AI と拡張機能のコマンド」セクションを新設 `azd extension`, `azd ai agent init`, `azd mcp`および `azd infra generate`
- **📦 新しい AZD AI サンプルテンプレート** 内 `microsoft-foundry-integration.md`:
  - **azure-search-openai-demo-csharp** Blazor WebAssembly、Semantic Kernel、音声チャットに対応した .NET RAG チャット
  - **azure-search-openai-demo-java** Langchain4J と ACA を使用した Java RAG チャット/AKS のデプロイオプション
  - **contoso-creative-writer** Azure AI Agent Service、Bing Grounding、Prompty を使用したマルチエージェント型の創作アプリ
  - **serverless-chat-langchainjs** Azure Functions + LangChain.js + Cosmos DB を使ったサーバーレス RAG。Ollama によるローカル開発にも対応
  - **chat-with-your-data-solution-accelerator** 管理ポータル、Teams 連携、PostgreSQL を備えたエンタープライズ RAG アクセラレーター/Cosmos DB オプション
  - **azure-ai-travel-agents** .NET、Python、Java、TypeScript のサーバーを使用した、マルチエージェント MCP オーケストレーションのリファレンスアプリ
  - **azd-ai-starter** Azure AI インフラストラクチャ向けの最小構成 Bicep スターターテンプレート
  - **🔗 Awesome AZD AI ギャラリーへのリンク** — 次への参照 [awesome-azd AI ギャラリー](https://azure.github.io/awesome-azd/?tags=ai) (80 以上のテンプレート)

#### 修正
- **🔗 agents.md のナビゲーション**: 前へ/次へ」のリンクを、第 2 章の README のレッスン順に合わせて修正 (Microsoft Foundry Integration → Agents → AI Model Deployment)
- **🔗 agents.md の壊れたリンク**: `production-ai-practices.md` 次のように修正 `../chapter-08-production/production-ai-practices.md` (3 か所)
- **📦 agents.md の非推奨コード**: 次のように置換 `opencensus` を `azure-monitor-opentelemetry` + OpenTelemetry SDK
- **🐛 agents.md の無効な API**: 次のように移動 `max_tokens` から `create_agent()` へ `create_run()` として `max_completion_tokens`
- **🔢 agents.md のトークン数のカウント**: 大まかな見積もりを `len//4` 次のものに置換 `tiktoken.encoding_for_model()`
- **azure-search-openai-demo**: サービスを「Cognitive Search + App Service」から「Azure AI Search + Azure Container Apps」に修正 (デフォルトのホストは 2024 年 10 月に変更)
- **contoso-chat**: リポジトリの実際のタイトルと技術スタックに合わせ、説明を Azure AI Foundry + Prompty に言及する内容に更新

#### 削除
- **ai-document-processing**: 機能しないテンプレートへの参照を削除 (リポジトリは AZD テンプレートとして一般公開されていません)

#### 改善
- **📝 agents.md の演習**: 演習 1 に期待される出力と `azd monitor` 手順を追加。演習 2 には完全な `FunctionTool` 登録コードを追加。演習 3 では曖昧なガイダンスを具体的な `prepdocs.py` コマンドに置換
- **📚 agents.md のリソース**: ドキュメントへのリンクを、最新の Azure AI Agent Service ドキュメントおよびクイックスタートに更新
- **📋 agents.md の次のステップの表**: 章全体を網羅する AI Workshop Lab リンクを追加

#### 更新されたファイル
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/coordination-patterns.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `resources/cheat-sheet.md`

---

### [v3.17.0] - 2026-02-05

#### コースナビゲーションの強化
**このバージョンでは、README.md の章ナビゲーションを、拡張された表形式で改善しました.**

#### 変更
- <strong>コースマップの表</strong>: レッスンへの直接リンク、所要時間の目安、難易度評価を追加して強化
- <strong>フォルダーの整理</strong>: 重複していた古いフォルダーを削除 (デプロイ/はじめに/デプロイ前/トラブルシューティング/)
- <strong>リンクの検証</strong>: コースマップの表にある 21 件以上の内部リンクをすべて検証

### [v3.16.0] - 2026-02-05

#### 製品名の更新
**このバージョンでは、製品への言及を現在の Microsoft ブランドに更新しました.**

#### 変更
- **Microsoft Foundry → Microsoft Foundry**: 翻訳対象外のファイル全体にわたって、すべての記載を更新
- **Azure AI Agent Service → Foundry Agents**: 現在のブランドに合わせてサービス名を更新

#### 更新されたファイル
- `README.md` - コースのメインランディングページ
- `changelog.md` - バージョン履歴
- `course-outline.md` - コース構成
- `docs/chapter-02-ai-development/agents.md` - AI エージェントガイド
- `examples/README.md` - サンプルのドキュメント
- `workshop/README.md` - ワークショップのランディングページ
- `workshop/docs/index.md` - ワークショップのインデックス
- `workshop/docs/instructions/*.md` - すべてのワークショップ手順ファイル

---

### [v3.15.0] - 2026-02-05

#### リポジトリの大規模な再構成: 章ごとのフォルダー名
**このバージョンでは、ナビゲーションをわかりやすくするため、ドキュメントを専用の章フォルダーに再構成しました.**

#### フォルダー名の変更
古いフォルダーを章番号付きのフォルダーに置き換えました:
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- 新規追加: `docs/chapter-05-multi-agent/`

#### ファイルの移行
| ファイル | 移行元 | 移行先 |
|------|------|---|
| azd-basics.md | getting-started/ | chapter-01-foundation/ |
| installation.md | getting-started/ | chapter-01-foundation/ |
| first-project.md | getting-started/ | chapter-01-foundation/ |
| configuration.md | getting-started/ | chapter-03-configuration/ |
| authsecurity.md | getting-started/ | chapter-03-configuration/ |
| microsoft-foundry-integration.md | microsoft-foundry/ | chapter-02-ai-development/ |
| agents.md | microsoft-foundry/ | chapter-02-ai-development/ |
| ai-model-deployment.md | microsoft-foundry/ | chapter-02-ai-development/ |
| ai-workshop-lab.md | microsoft-foundry/ | chapter-02-ai-development/ |
| production-ai-practices.md | microsoft-foundry/ | chapter-08-production/ |
| deployment-guide.md | deployment/ | chapter-04-infrastructure/ |
| provisioning.md | deployment/ | chapter-04-infrastructure/ |
| すべてのデプロイ前ファイル | pre-deployment/ | chapter-06-pre-deployment/ |
| すべてのトラブルシューティングファイル | troubleshooting/ | chapter-07-troubleshooting/ |

#### 追加
- **📚 章の README ファイル**: 各章フォルダーに README.md を作成し、次の内容を記載:
  - 学習目標と所要時間
  - 説明付きのレッスン一覧
  - クイックスタートコマンド
  - 他の章へのナビゲーション

#### 変更
- **🔗 すべての内部リンクを更新**: すべてのドキュメントファイルで 78 件以上のパスを更新
- **🗺️ メインの README.md**: 新しい章構成に合わせてコースマップを更新
- **📝 examples/README.md**: 章フォルダーへの相互参照を更新

#### 削除
- 古いフォルダー構成 (getting-started/microsoft-foundry/deployment/pre-deployment/troubleshooting/ai-foundry/)

---

### [v3.14.0] - 2026-02-05

#### リポジトリの再構成: 章ナビゲーション
**このバージョンでは、章ナビゲーション用の README ファイルを追加しました (v3.15.0 で置き換え).**

---

### [v3.13.0] - 2026-02-05

#### 新しい AI エージェントガイド
**このバージョンでは、Azure Developer CLI を使用した AI エージェントのデプロイに関する包括的なガイドを追加しました.**

#### 追加
- **🤖 ドキュメント/microsoft-foundry/agents.md**: 以下を網羅する完全ガイド:
  - AI エージェントとは何か、チャットボットとどう異なるか
  - 3 つのクイックスタート用エージェントテンプレート (Foundry Agents、Prompty、RAG)
  - エージェントのアーキテクチャパターン (単一エージェント、RAG、マルチエージェント)
  - ツールの構成とカスタマイズ
  - 監視とメトリックの追跡
  - コストに関する考慮事項と最適化
  - 一般的なトラブルシューティングのシナリオ
  - 成功基準付きの 3 つの実践演習

#### コンテンツ構成
- <strong>概要</strong>: 初心者向けのエージェントの概念
- <strong>クイックスタート</strong>: を使ったエージェントのデプロイ `azd init --template get-started-with-ai-agents`
- <strong>アーキテクチャパターン</strong>: エージェントパターンの図解
- <strong>構成</strong>: ツールの設定と環境変数
- <strong>監視</strong>: Application Insights との統合
- <strong>演習</strong>: 段階的に進める実践的な学習 (各 20～45 分)

---

### [v3.12.0] - 2026-02-05

#### Dev Container 環境の更新
**このバージョンでは、AZD の学習環境に最新のツールとより適切なデフォルト設定を取り入れるため、開発コンテナーの構成を更新しました.**

#### 変更
- **🐳 ベースイメージ**: 次のものから更新 `python:3.12-bullseye` 次のものへ `python:3.12-bookworm` (最新の Debian 安定版)
- **📛 コンテナー名**: わかりやすさを考慮し、「Python 3」から「AZD for Beginners」に変更

#### 追加
- **🔧 新しい Dev Container 機能**:
  - `azure-cli` Bicep のサポートを有効にした状態で
  - `node:20` (AZD テンプレート向けの LTS バージョン)
  - `github-cli` テンプレート管理用
  - `docker-in-docker` コンテナーアプリのデプロイ用

- **🔌 ポートフォワーディング**: 一般的な開発用に事前設定されたポート:
  - 8000 (MkDocs プレビュー)
  - 3000 (Web アプリ)
  - 5000 (Python Flask)
  - 8080 (API)

- **🧩 新しい VS Code 拡張機能**:
  - `ms-python.vscode-pylance` - Python IntelliSense の強化
  - `ms-azuretools.vscode-azurefunctions` - Azure Functions のサポート
  - `ms-azuretools.vscode-docker` - Dockerのサポート
  - `ms-azuretools.vscode-bicep` - Bicep言語のサポート
  - `ms-azure-devtools.azure-resource-groups` - Azureリソース管理
  - `yzhang.markdown-all-in-one` - Markdown編集
  - `DavidAnson.vscode-markdownlint` - MarkdownのLint
  - `bierner.markdown-mermaid` - Mermaid図のサポート
  - `redhat.vscode-yaml` - YAMLのサポート (azure.yaml向け)
  - `eamodio.gitlens` - Gitの可視化
  - `mhutchie.git-graph` - Git履歴

- **⚙️ VS Codeの設定**: Pythonインタープリター、保存時のフォーマット、空白のトリミングに関する既定の設定を追加

- **📦 requirements-dev.txtを更新**:
  - MkDocs minifyプラグインを追加
  - コード品質向上のためpre-commitを追加
  - Azure SDKパッケージを追加 (azure-identity、azure-mgmt-resource)

#### 修正
- <strong>作成後のコマンド</strong>: コンテナーの起動時にAZDとAzure CLIがインストールされていることを確認するように変更

---

### [v3.11.0] - 2026-02-05

#### 初心者にもわかりやすいREADMEへの刷新
**このバージョンではREADME.mdを大幅に改善して初心者にもわかりやすくし、AI開発者に不可欠なリソースを追加しました.**

#### 追加
- **🆚 Azure CLIとAZDの比較**: 実践的な例を使って、各ツールをいつ使うべきかを明確に説明
- **🌟 Awesome AZDのリンク**: コミュニティテンプレートギャラリーと貢献リソースへの直接リンク：
  - [Awesome AZDギャラリー](https://azure.github.io/awesome-azd/) - すぐにデプロイできる200以上のテンプレート
  - [テンプレートを投稿](https://github.com/Azure/awesome-azd/issues) - コミュニティへの貢献
- **🎯 クイックスタートガイド**: 3ステップで簡単に始められるセクション (インストール → ログイン → デプロイ)
- **📊 経験に基づくナビゲーション表**: 開発者の経験に応じた開始場所を明確に案内

#### 変更
- **READMEの構成**: 重要な情報を先に示す段階的な構成に再編成
- <strong>導入セクション</strong>: 初心者にもわかるよう「The Magic of `azd up`」を説明する内容に書き直し
- <strong>重複コンテンツの削除</strong>: 重複していたトラブルシューティングセクションを削除
- <strong>トラブルシューティングのコマンド</strong>: 修正 `azd logs` 有効なものを使用するように参照を `azd monitor --logs`

#### 修正
- **🔐 認証コマンド**: 追加 `azd auth login` および `azd auth logout` をcheat-sheet.mdに追加
- <strong>無効なコマンドへの参照</strong>: READMEのトラブルシューティングセクションに残っていた `azd logs` を削除

#### 注記
- <strong>範囲</strong>: 変更はメインのREADME.mdとリソースに適用/cheat-sheet.md
- <strong>対象読者</strong>: AZDを初めて使う開発者を特に対象とした改善

---

### [v3.10.0] - 2026-02-05

#### Azure Developer CLIコマンドの正確性に関する更新
**このバージョンではドキュメント全体から存在しないAZDコマンドを修正し、すべてのコード例が有効なAzure Developer CLI構文を使うようにしました.**

#### 修正
- **🔧 存在しないAZDコマンドを削除**: 無効なコマンドを包括的に監査し、修正：
  - `azd logs` (は存在しない) → 次のものに置き換え `azd monitor --logs` またはAzure CLIの代替コマンド
  - `azd service` サブコマンドは (存在しない) → 次のものに置き換え `azd show` およびAzure CLIに置き換え
  - `azd infra import/export/validate` (は存在しない) → 削除するか、有効な代替コマンドに置き換え
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` フラグは (存在しない) → 削除
  - `azd provision --what-if/--rollback` フラグは (存在しない) → 次を使うように更新 `--preview`
  - `azd config validate` (は存在しない) → 次のものに置き換え `azd config list`
  - `azd info`, `azd history`, `azd metrics` (は存在しない) → 削除

- **📚 コマンド修正に伴い更新したファイル**:
  - `resources/cheat-sheet.md`: コマンドリファレンスを大幅に見直し
  - `docs/deployment/deployment-guide.md`: ロールバックとデプロイ戦略を修正
  - `docs/troubleshooting/debugging.md`: ログ分析セクションを修正
  - `docs/troubleshooting/common-issues.md`: トラブルシューティングコマンドを更新
  - `docs/troubleshooting/ai-troubleshooting.md`: AZDデバッグセクションを修正
  - `docs/getting-started/azd-basics.md`: 監視コマンドを修正
  - `docs/getting-started/first-project.md`: 監視とデバッグの例を更新
  - `docs/getting-started/installation.md`: ヘルプとバージョンの例を修正
  - `docs/pre-deployment/application-insights.md`: ログ表示コマンドを修正
  - `docs/pre-deployment/coordination-patterns.md`: エージェントのデバッグコマンドを修正

- **📝 バージョン参照を更新**: 
  - `docs/getting-started/installation.md`: 固定されていた `1.5.0` バージョンを汎用的なものに変更し、 `1.x.x` リリースへのリンクを追加

#### 変更
- <strong>ロールバック戦略</strong>: Gitベースのロールバックを使うようにドキュメントを更新 (AZDにはネイティブのロールバック機能がない)
- <strong>ログの表示</strong>: への参照を `azd logs` への参照に置き換え `azd monitor --logs`, `azd monitor --live`およびAzure CLIコマンドを使用
- <strong>パフォーマンスセクション</strong>: 存在しない並列/および増分デプロイのフラグを削除し、有効な代替手段を提示

#### 技術的な詳細
- **有効なAZDコマンド**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- **有効なazd monitorフラグ**: `--live`, `--logs`, `--overview`
- <strong>削除した機能</strong>: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### 注記
- <strong>検証</strong>: コマンドはAzure Developer CLI v1.23.xで検証済み

---

### [v3.9.0] - 2026-02-05

#### ワークショップの完了とドキュメント品質の更新
**このバージョンでは対話型ワークショップのモジュールを完成させ、ドキュメント内の壊れたリンクをすべて修正し、Microsoft AZDを使用するAI開発者向けにコンテンツ全体の品質を向上させました.**

#### 追加
- **📝 CONTRIBUTING.md**: 以下を含む新しい貢献ガイドライン文書：
  - 問題の報告と変更の提案に関する明確な手順
  - 新しいコンテンツのドキュメント標準
  - コード例のガイドラインとコミットメッセージの規約
  - コミュニティへの参加に関する情報

#### 完了
- **🎯 ワークショップモジュール7 (まとめ)**: 以下を含むまとめモジュールを完全に作成：
  - ワークショップで達成した内容の包括的な概要
  - AZD、テンプレート、Microsoft Foundryを扱う習得した主要概念のセクション
  - 学習を続けるための推奨事項
  - 難易度評価付きのワークショップ課題
  - コミュニティのフィードバックとサポートへのリンク

- **📚 ワークショップモジュール3 (仕組みを理解する)**: 以下の内容を含む学習目標に更新：
  - MCPサーバーを使ったGitHub Copilotの有効化ガイド
  - AZDテンプレートのフォルダー構成の理解
  - Infrastructure as Code (Bicep) 構成パターン
  - 実践ラボの手順

- **🔧 ワークショップモジュール6 (リソースの削除)**: 以下を含む内容で完成：
  - リソースのクリーンアップとコスト管理の目標
  - `azd down` 安全なインフラストラクチャのプロビジョニング解除に使う方法
  - 論理削除されたCognitive Servicesの復旧ガイド
  - GitHub CopilotとAzure Portalをさらに探索するための課題

#### 修正
- **🔗 壊れたリンクの修正**: 15件以上の壊れた内部ドキュメントリンクを解決：
  - `docs/ai-foundry/ai-model-deployment.md`: microsoft-foundry-integration.mdへのパスを修正
  - `docs/troubleshooting/ai-troubleshooting.md`: ai-model-deployment.mdおよびproduction-ai-practices.mdへのパスを修正
  - `docs/getting-started/first-project.md`: 存在しないcicd-integration.mdをdeployment-guide.mdに置き換え
  - `examples/retail-scenario.md`: FAQとトラブルシューティングガイドへのパスを修正
  - `examples/container-app/microservices/README.md`: コースのホームとデプロイガイドへのパスを修正
  - `resources/faq.md` および `resources/glossary.md`: AI章への参照を更新
  - `course-outline.md`: 講師ガイドとAIワークショップラボへの参照を修正

- **📅 ワークショップのステータスバナー**: 「Under Construction」から、2026年2月の日付付きの開催中ステータスに更新

- **🔗 ワークショップのナビゲーション**: 存在しないlab-1-azd-basicsフォルダーを指していたワークショップのREADME.md内の壊れたナビゲーションリンクを修正

#### 変更
- <strong>ワークショップのプレゼンテーション</strong>: 「under construction」の警告を削除。ワークショップは完成し、利用できる状態になりました
- <strong>ナビゲーションの一貫性</strong>: すべてのワークショップモジュール間に適切なナビゲーションがあることを確認
- <strong>学習パスの参照</strong>: 章間の相互参照を正しいmicrosoft-foundryパスに更新

#### 検証済み
- ✅ すべての英語Markdownファイルの内部リンクが有効
- ✅ ワークショップモジュール0～7が学習目標を含めて完成
- ✅ 章とモジュール間のナビゲーションが正しく機能
- ✅ Microsoft AZDを使うAI開発者に適したコンテンツ
- ✅ 全体を通じて初心者にわかりやすい言葉遣いと構成を維持
- ✅ CONTRIBUTING.mdでコミュニティ貢献者向けの明確なガイダンスを提供

#### 技術的な実装
- <strong>リンクの検証</strong>: 自動PowerShellスクリプトですべての.md内部リンクを検証
- <strong>コンテンツの監査</strong>: ワークショップの完成度と初心者への適合性を手動で確認
- <strong>ナビゲーションシステム</strong>: 一貫性のある章・モジュール間のナビゲーションパターンを適用

#### 注記
- <strong>範囲</strong>: 変更は英語のドキュメントのみに適用
- <strong>翻訳</strong>: このバージョンでは翻訳フォルダーを更新していません (自動翻訳は後日同期されます)
- <strong>ワークショップの所要時間</strong>: 完成したワークショップでは、3～4時間の実践的な学習を提供

---

### [v3.8.0] - 2025-11-19

#### 高度なドキュメント：監視、セキュリティ、マルチエージェントパターン
**このバージョンでは、Application Insightsの統合、認証パターン、本番デプロイ向けのマルチエージェント連携に関する包括的なA評価相当のレッスンを追加.**

#### 追加
- **📊 Application Insights統合レッスン**: の `docs/pre-deployment/application-insights.md`:
  - AZDに特化したデプロイと自動プロビジョニング
  - Application InsightsとLog Analytics用の完全なBicepテンプレート
  - カスタムテレメトリを備えた動作するPythonアプリケーション (1,200行以上)
  - AI/LLM監視パターン (Microsoft Foundry Modelsのトークン/コスト追跡)
  - Mermaid図6点 (アーキテクチャ、分散トレース、テレメトリの流れ)
  - 実践演習3つ (アラート、ダッシュボード、AI監視)
  - Kustoクエリの例とコスト最適化戦略
  - ライブメトリックのストリーミングとリアルタイムデバッグ
  - 本番環境対応パターンを含む40～50分の学習時間

- **🔐 認証とセキュリティのパターンに関するレッスン**: の `docs/getting-started/authsecurity.md`:
  - 3つの認証パターン (接続文字列、Key Vault、マネージドID)
  - セキュアなデプロイのための完全なBicepインフラストラクチャテンプレート
  - Azure SDKを統合したNode.jsアプリケーションコード
  - 3つの完全な演習 (マネージドIDの有効化、ユーザー割り当てID、Key Vaultのローテーション)
  - セキュリティのベストプラクティスとRBACの構成
  - トラブルシューティングガイドとコスト分析
  - 本番環境対応のパスワードレス認証パターン

- **🤖 マルチエージェント連携パターンに関するレッスン**: の `docs/pre-deployment/coordination-patterns.md`:
  - 5つの連携パターン (逐次、並列、階層型、イベント駆動、コンセンサス)
  - 完全なオーケストレーターサービスの実装 (Python/Flask、1,500行以上)
  - 3つの特化型エージェントの実装 (Research、Writer、Editor)
  - メッセージキューイングのためのService Bus統合
  - 分散システムのためのCosmos DB状態管理
  - エージェント間の連携を示すMermaid図6点
  - 高度な演習3つ (タイムアウト処理、再試行ロジック、サーキットブレーカー)
  - コストの内訳 ($240-565/月) 最適化戦略付き
  - 監視のためのApplication Insights統合

#### 強化
- <strong>デプロイ前の章</strong>: 包括的な監視と連携パターンを追加
- <strong>はじめにの章</strong>: プロフェッショナルな認証パターンで強化
- <strong>本番環境への対応</strong>: セキュリティから可観測性までを網羅
- <strong>コースの概要</strong>: 第3章と第6章の新しいレッスンを参照するよう更新

#### 変更
- <strong>学習の進行</strong>: コース全体を通じてセキュリティと監視をより適切に統合
- <strong>ドキュメントの品質</strong>: 一貫したA評価相当の基準 (95-97%) 新しいレッスン全体で
- <strong>本番環境向けパターン</strong>: エンタープライズデプロイのための包括的なエンドツーエンド対応

#### 改善
- <strong>開発者エクスペリエンス</strong>: 開発から本番環境の監視までの明確な道筋
- <strong>セキュリティ標準</strong>: 認証とシークレット管理のためのプロフェッショナルなパターン
- <strong>可観測性</strong>: AZDとApplication Insightsの完全な統合
- **AIワークロード**: Microsoft Foundry Modelsとマルチエージェントシステムに特化した監視

#### 検証済み
- ✅ すべてのレッスンに完全に動作するコードを掲載 (コードスニペットではなく)
- ✅ 視覚的な学習のためのMermaid図 (3つのレッスン合計19点)
- ✅ 検証手順付きの実践演習 (合計9つ)
- ✅ 本番環境対応のBicepテンプレートを次を介してデプロイ可能 `azd up`
- ✅ コスト分析と最適化戦略
- ✅ トラブルシューティングガイドとベストプラクティス
- ✅ 検証コマンド付きの知識確認ポイント

#### ドキュメント評価結果
- **docs/pre-deployment/application-insights.md**: - 包括的な監視ガイド
- **docs/getting-started/authsecurity.md**: - プロフェッショナルなセキュリティパターン
- **docs/pre-deployment/coordination-patterns.md**: - 高度なマルチエージェントアーキテクチャ
- <strong>全体的な新規コンテンツ</strong>: - 一貫した高品質基準

#### 技術的な実装
- **Application Insights**: Log Analytics + カスタムテレメトリ + 分散トレーシング
- <strong>認証</strong>: マネージド ID + Key Vault + RBAC パターン
- <strong>マルチエージェント</strong>: Service Bus + Cosmos DB + Container Apps + オーケストレーション
- <strong>監視</strong>: ライブメトリック + Kusto クエリ + アラート + ダッシュボード
- <strong>コスト管理</strong>: サンプリング戦略、保持ポリシー、予算管理

### [v3.7.0] - 2025-11-19

#### ドキュメント品質の向上と新しい Microsoft Foundry Models の例
**このバージョンでは、リポジトリ全体のドキュメント品質を向上させ、gpt-4.1 チャットインターフェイスを備えた Microsoft Foundry Models の完全なデプロイ例を追加しました.**

#### 追加
- **🤖 Microsoft Foundry Models チャットの例**: 次の場所に実際に動作する実装を備えた、gpt-4.1 の完全なデプロイ `examples/azure-openai-chat/`:
  - Microsoft Foundry Models の完全なインフラストラクチャ (gpt-4.1 モデルのデプロイ)
  - 会話履歴に対応した Python コマンドラインチャットインターフェイス
  - API キーを安全に保存するための Key Vault 連携
  - トークン使用量の追跡とコストの見積もり
  - レート制限とエラー処理
  - 35～45 分でデプロイできる、包括的な README ガイド
  - 本番環境に対応した 11 個のファイル (Bicep テンプレート、Python アプリ、構成)
- **📚 ドキュメント演習**: 構成ガイドに実践演習を追加:
  - 演習 1: 複数環境の構成 (15 分)
  - 演習 2: シークレット管理の実践 (10 分)
  - 明確な成功基準と確認手順
- **✅ デプロイの検証**: デプロイガイドに検証セクションを追加:
  - ヘルスチェック手順
  - 成功基準のチェックリスト
  - すべてのデプロイコマンドの想定出力
  - トラブルシューティングのクイックリファレンス

#### 強化
- **例/README.md**: 品質を A 評価に向上 (93%):
  - 関連するすべてのセクションに azure-openai-chat を追加
  - ローカルの例の数を 3 から 4 に更新
  - AI アプリケーションの例の表に追加
  - 中級ユーザー向けクイックスタートに統合
  - Microsoft Foundry テンプレートのセクションに追加
  - 比較マトリックスとテクノロジー調査セクションを更新
- <strong>ドキュメント品質</strong>: B+ を改善 (87%) → A- (92%) docs フォルダー全体で:
  - 重要なコマンド例に想定出力を追加
  - 構成変更の確認手順を追加
  - 実践演習により、実地学習を強化

#### 変更点
- <strong>学習の進行</strong>: 中級学習者向けに AI の例をより適切に統合
- <strong>ドキュメント構成</strong>: 明確な成果を伴う、より実践的な演習
- <strong>検証プロセス</strong>: 主要なワークフローに明示的な成功基準を追加

#### 改善
- <strong>開発者エクスペリエンス</strong>: Microsoft Foundry Models のデプロイが 35～45 分で完了 (複雑な代替手段では 60～90 分)
- <strong>コストの透明性</strong>: 明確なコスト見積もり ($50-200/月) Microsoft Foundry Models の例の場合
- <strong>学習パス</strong>: AI 開発者向けに azure-openai-chat を明確な導入点として用意
- <strong>ドキュメント基準</strong>: 想定出力と検証手順を統一

#### 検証済み
- ✅ Microsoft Foundry Models の例が次の内容で完全に動作 `azd up`
- ✅ 11 個すべての実装ファイルの構文が正しい
- ✅ README の手順が実際のデプロイ手順と一致
- ✅ 8 か所以上でドキュメントのリンクを更新
- ✅ 例のインデックスにローカルの 4 例が正しく反映
- ✅ 表に外部リンクの重複なし
- ✅ すべてのナビゲーション参照が正しい

#### 技術的な実装
- **Microsoft Foundry Models のアーキテクチャ**: gpt-4.1 + Key Vault + Container Apps パターン
- <strong>セキュリティ</strong>: マネージド ID に対応し、シークレットは Key Vault に保存
- <strong>監視</strong>: Application Insights との連携
- <strong>コスト管理</strong>: トークンの追跡と使用量の最適化
- <strong>デプロイ</strong>: 単一の `azd up` コマンドでセットアップ全体を実行

### [v3.6.0] - 2025-11-19

#### 大幅な更新: Container App のデプロイ例
**このバージョンでは、Azure Developer CLI（AZD）を使用した包括的で本番環境に対応するコンテナーアプリケーションのデプロイ例を追加します (AZD)。完全なドキュメントを用意し、学習パスに統合しました.**

#### 追加
- **🚀 Container App の例**: 新しいローカルの例を `examples/container-app/`:
  - [総合ガイド](examples/container-app/README.md): コンテナー化されたデプロイの概要、クイックスタート、本番環境向けおよび高度なパターン
  - [シンプルな Flask API](../../examples/container-app/simple-flask-api): スケール・トゥ・ゼロ、ヘルスプローブ、監視、トラブルシューティングに対応した初心者向け REST API
  - [マイクロサービスアーキテクチャ](../../examples/container-app/microservices): 本番環境に対応した複数サービスのデプロイ (API Gateway、Product、Order、User、Notification)、非同期メッセージング、Service Bus、Cosmos DB、Azure SQL、分散トレーシング、ブルーグリーン/カナリア デプロイ
- <strong>ベストプラクティス</strong>: セキュリティ、監視、コスト最適化、CI/コンテナー化されたワークロードの CD ガイダンス
- <strong>コードサンプル</strong>: 完全な `azure.yaml`、Bicep テンプレート、複数言語によるサービス実装 (Python、Node.js、C#、Go)
- <strong>テストとトラブルシューティング</strong>: エンドツーエンドのテストシナリオ、監視コマンド、トラブルシューティングガイダンス

#### 変更点
- **README.md**: 「ローカルの例 - コンテナーアプリケーション」に新しい Container App の例を掲載し、リンクするよう更新
- **例/README.md**: Container App の例の紹介、比較マトリックス項目の追加、テクノロジー/アーキテクチャの参照情報を更新
- <strong>コース概要と学習ガイド</strong>: 関連する章で、新しい Container App の例とデプロイパターンを参照するよう更新

#### 検証済み
- ✅ 新しい例はすべて `azd up` でデプロイ可能で、ベストプラクティスに準拠
- ✅ ドキュメント間のリンクとナビゲーションを更新
- ✅ 初心者から上級者までのシナリオを網羅。本番環境向けのマイクロサービスも含む

#### 注記
- <strong>対象範囲</strong>: 英語のドキュメントと例のみ
- <strong>次のステップ</strong>: 将来のリリースで、高度なコンテナーパターンと CI/CD の自動化を追加

### [v3.5.0] - 2025-11-19

#### 製品名の変更: Microsoft Foundry
**このバージョンでは、Microsoft の公式なブランド変更を反映し、英語のドキュメント全体で製品名を「Microsoft Foundry」から「Microsoft Foundry」へ包括的に変更します.**

#### 変更点
- **🔄 製品名の更新**: 「Microsoft Foundry」から「Microsoft Foundry」への全面的なブランド変更
  - 英語ドキュメント内のすべての参照を更新（ `docs/` フォルダー）
  - フォルダー名を変更: `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - ファイル名を変更: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - ドキュメント 7 ファイル内のコンテンツ参照を合計 23 件更新

- **📁 フォルダー構成の変更**:
  - `docs/ai-foundry/` を次の名前に変更 `docs/microsoft-foundry/`
  - 新しいフォルダー構成を反映するよう、相互参照をすべて更新
  - すべてのドキュメントでナビゲーションリンクを検証

- **📄 ファイル名の変更**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - 新しいファイル名を参照するよう、内部リンクをすべて更新

#### 更新したファイル
- <strong>章のドキュメント</strong> (7 ファイル):
  - `docs/microsoft-foundry/ai-model-deployment.md` - ナビゲーションリンクを 3 件更新
  - `docs/microsoft-foundry/ai-workshop-lab.md` - 製品名の参照を 4 件更新
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - 以前の更新ですでに Microsoft Foundry を使用 (から)
  - `docs/microsoft-foundry/production-ai-practices.md` - 参照を 3 件更新 (概要、コミュニティからのフィードバック、ドキュメント)
  - `docs/getting-started/azd-basics.md` - 相互参照リンクを 4 件更新
  - `docs/getting-started/first-project.md` - 章のナビゲーションリンクを 2 件更新
  - `docs/getting-started/installation.md` - 次の章へのリンクを 2 件更新
  - `docs/troubleshooting/ai-troubleshooting.md` - 参照を 3 件更新 (ナビゲーション、Discord コミュニティ)
  - `docs/troubleshooting/common-issues.md` - ナビゲーションリンクを 1 件更新
  - `docs/troubleshooting/debugging.md` - ナビゲーションリンクを 1 件更新

- <strong>コース構成ファイル</strong> (2 ファイル):
  - `README.md` - 参照を 17 件更新 (コース概要、章タイトル、テンプレートセクション、コミュニティの知見)
  - `course-outline.md` - 参照を 14 件更新 (概要、学習目標、章のリソース)

#### 検証済み
- ✅ 英語ドキュメント内に「ai-foundry」フォルダーパスの残存参照なし
- ✅ 英語ドキュメント内に「Microsoft Foundry」製品名の残存参照なし
- ✅ 新しいフォルダー構成ですべてのナビゲーションリンクが機能
- ✅ ファイルとフォルダーの名前変更が正常に完了
- ✅ 章間の相互参照を検証

#### 注記
- <strong>対象範囲</strong>: 英語ドキュメントに変更を適用（ `docs/` フォルダーのみ）
- <strong>翻訳</strong>: 翻訳フォルダー (`translations/`) このバージョンでは未更新
- <strong>ワークショップ</strong>: ワークショップ資料 (`workshop/`) このバージョンでは未更新
- <strong>例</strong>: 例のファイルには旧名称が残っている場合あり (今後の更新で対応予定)
- <strong>外部リンク</strong>: 外部 URL と GitHub リポジトリの参照は変更なし

#### コントリビューター向け移行ガイド
古い構成を参照するローカルブランチやドキュメントがある場合:
1. フォルダー参照を更新: `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. ファイル参照を更新: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. 製品名を置き換え:「Microsoft Foundry」→「Microsoft Foundry」
4. すべての内部ドキュメントリンクが引き続き機能することを確認

---

### [v3.4.0] - 2025-10-24

#### インフラストラクチャのプレビューと検証機能の強化
**このバージョンでは、新しい Azure Developer CLI のプレビュー機能を包括的にサポートし、ワークショップのユーザーエクスペリエンスを向上させます.**

#### 追加
- **🧪 azd provision --preview 機能のドキュメント**: 新しいインフラストラクチャプレビュー機能を包括的に解説
  - チートシートにコマンドリファレンスと使用例を追加
  - ユースケースと利点を含め、プロビジョニングガイドに詳しく統合
  - より安全なデプロイ検証のため、事前チェックに統合
  - 安全性を優先したデプロイ手順を取り入れ、入門ガイドを更新
- **🚧 ワークショップのステータスバナー**: ワークショップの開発状況を示す、洗練された HTML バナー
  - 工事中であることを示すグラデーションデザインで、ユーザーに状況を明確に伝達
  - 透明性を高める最終更新日時
  - あらゆるデバイスに対応するモバイルレスポンシブデザイン

#### 強化
- <strong>インフラストラクチャの安全性</strong>: デプロイ関連ドキュメント全体にプレビュー機能を統合
- <strong>デプロイ前の検証</strong>: 自動スクリプトにインフラストラクチャのプレビューテストを追加
- <strong>開発者ワークフロー</strong>: ベストプラクティスとしてプレビューを含めるよう、コマンド手順を更新
- <strong>ワークショップのエクスペリエンス</strong>: コンテンツの開発状況について、ユーザーに明確な見通しを提示

#### 変更点
- <strong>デプロイのベストプラクティス</strong>: プレビューを先に行うワークフローを推奨方式に
- <strong>ドキュメントの流れ</strong>: 学習プロセスの早い段階にインフラストラクチャの検証を移動
- <strong>ワークショップの表示</strong>: 開発スケジュールを明示し、状況を洗練された形で伝達

#### 改善
- <strong>安全性を最優先するアプローチ</strong>: デプロイ前にインフラストラクチャの変更を検証可能に
- <strong>チームでの共同作業</strong>: プレビュー結果を共有してレビューや承認が可能に
- <strong>コストの把握</strong>: プロビジョニング前にリソースコストをより正確に把握
- <strong>リスクの軽減</strong>: 事前検証によってデプロイ失敗を削減

#### 技術的な実装
- <strong>複数ドキュメントへの統合</strong>: 4 つの主要ファイルでプレビュー機能を文書化
- <strong>コマンドパターン</strong>: ドキュメント全体で構文と例を統一
- <strong>ベストプラクティスとの統合</strong>: 検証ワークフローとスクリプトにプレビューを追加
- <strong>視覚的な目印</strong>: 見つけやすいよう、新機能であることを明確に表示

#### ワークショップのインフラストラクチャ
- <strong>状況の伝達</strong>: グラデーションスタイルを採用した、洗練された HTML バナー
- <strong>ユーザーエクスペリエンス</strong>: 開発状況を明確に示し、混乱を防止
- <strong>洗練された表示</strong>: 期待事項を伝えながらリポジトリの信頼性を維持
- <strong>スケジュールの透明性</strong>: 説明責任を明確にする、2025 年 10 月の最終更新日時

### [v3.3.0] - 2025-09-24

#### ワークショップ資料とインタラクティブな学習体験を強化
**このバージョンでは、ブラウザーで利用できるインタラクティブガイドと体系的な学習パスを備えた、包括的なワークショップ資料を追加します.**

#### 追加
- **🎥 インタラクティブなワークショップガイド**: MkDocs のプレビュー機能を備えた、ブラウザーベースのワークショップ体験
- **📝 体系的なワークショップ手順**: 調査からカスタマイズまでを案内する 7 ステップの学習パス
  - 0-Introduction: ワークショップの概要とセットアップ
  - 1-Select-AI-Template: テンプレートの調査と選択手順
  - 2-Validate-AI-Template: デプロイと検証の手順
  - 3-Deconstruct-AI-Template: テンプレートのアーキテクチャを理解
  - 4-Configure-AI-Template: 構成とカスタマイズ
  - 5-Customize-AI-Template: 高度な変更と反復
  - 6-Teardown-Infrastructure: クリーンアップとリソース管理
  - 7-Wrap-up: まとめと次のステップ
- **🛠️ ワークショップツール**: 学習体験を向上させる Material テーマ付き MkDocs 構成
- **🎯 実践的な学習パス**: 3 ステップの方法論 (調査 → デプロイ → カスタマイズ)
- **📱 GitHub Codespaces との統合**: 開発環境をシームレスにセットアップ

#### 強化
- **AI ワークショップラボ**: 包括的な 2～3 時間の体系的な学習体験を追加
- <strong>ワークショップのドキュメント</strong>: ナビゲーションと視覚的な補助を備えた、洗練された構成
- <strong>学習の進行</strong>: テンプレートの選択から本番環境へのデプロイまで、明確な段階的ガイダンス
- <strong>開発者エクスペリエンス</strong>: 開発ワークフローを効率化するツールを統合

#### 改善
- <strong>アクセシビリティ</strong>: 検索、コピー機能、テーマ切り替えに対応したブラウザーベースのインターフェイス
- <strong>自分のペースで学習</strong>: さまざまな学習速度に対応できる柔軟なワークショップ構成
- <strong>実践的な応用</strong>: 実際の AI テンプレートのデプロイシナリオ
- <strong>コミュニティとの連携</strong>: ワークショップのサポートと共同作業に Discord を統合

#### ワークショップの機能
- <strong>組み込み検索</strong>: キーワードやレッスンをすばやく検索
- <strong>コードブロックをコピー</strong>: すべてのコード例にホバーしてコピーする機能
- <strong>テーマ切り替え</strong>: ダーク/さまざまな好みに対応したライトモード
- <strong>ビジュアル素材</strong>: 理解を深めるスクリーンショットと図
- <strong>ヘルプとの連携</strong>: コミュニティサポートのためのDiscordへの直接アクセス

### [v3.2.0] - 2025-09-17

#### 大規模なナビゲーション再編と章ベースの学習システム
**このバージョンでは、リポジトリ全体のナビゲーションを強化し、包括的な章ベースの学習構成を導入します。.**

#### 追加
- **📚 章ベースの学習システム**: コース全体を8つの段階的な学習章に再構成
  - 第1章：基礎とクイックスタート (⭐ - 30～45分)
  - 第2章：AIファースト開発 (⭐⭐ - 1～2時間)
  - 第3章：構成と認証 (⭐⭐ - 45～60分)
  - 第4章：Infrastructure as Codeとデプロイ (⭐⭐⭐ - 1～1.5時間)
  - 第5章：マルチエージェントAIソリューション (⭐⭐⭐⭐ - 2～3時間)
  - 第6章：デプロイ前の検証と計画 (⭐⭐ - 1時間)
  - 第7章：トラブルシューティングとデバッグ (⭐⭐ - 1～1.5時間)
  - 第8章：本番環境とエンタープライズのパターン (⭐⭐⭐⭐ - 2～3時間)
- **📚 包括的なナビゲーションシステム**: すべてのドキュメントで一貫したナビゲーションヘッダーとフッターを提供
- **🎯 進捗状況の追跡**: コース完了チェックリストと学習内容の確認システム
- **🗺️ 学習パスのガイダンス**: 経験レベルや目標に応じた明確な開始地点
- **🔗 相互参照ナビゲーション**: 関連する章と前提条件への明確なリンク

#### 強化
- **READMEの構成**: 章ベースの構成を採用した体系的な学習プラットフォームに刷新
- <strong>ドキュメントのナビゲーション</strong>: すべてのページに章の位置づけと学習の進め方を追加
- <strong>テンプレートの構成</strong>: サンプルとテンプレートを適切な学習章に対応づけ
- <strong>リソースの統合</strong>: チートシート、FAQ、学習ガイドを関連する章に接続
- <strong>ワークショップの統合</strong>: 実践型ラボを複数の章の学習目標に対応づけ

#### 変更
- <strong>学習の進め方</strong>: 直線的なドキュメントから、柔軟な章ベースの学習へ移行
- <strong>構成ガイドの配置</strong>: 学習の流れを改善するため、構成ガイドを第3章に再配置
- **AIコンテンツの統合**: 学習の過程全体でAI関連コンテンツをより適切に統合
- <strong>本番環境向けコンテンツ</strong>: エンタープライズ学習者向けに、高度なパターンを第8章に集約

#### 改善
- <strong>ユーザーエクスペリエンス</strong>: 明確なナビゲーションのパンくずリストと章の進捗インジケーター
- <strong>アクセシビリティ</strong>: コースを簡単に進められる一貫したナビゲーションパターン
- <strong>プロフェッショナルな構成</strong>: 学術研修や企業研修に適した大学形式のコース構成
- <strong>学習効率</strong>: 構成の改善により、関連コンテンツを見つける時間を短縮

#### 技術的な実装
- <strong>ナビゲーションヘッダー</strong>: 40以上のドキュメントファイルで章ナビゲーションを標準化
- <strong>フッターナビゲーション</strong>: 一貫した学習進行ガイダンスと章の完了インジケーター
- <strong>相互リンク</strong>: 関連する概念を結びつける包括的な内部リンクシステム
- <strong>章の対応づけ</strong>: テンプレートとサンプルを学習目標に明確に関連づけ

#### 学習ガイドの強化
- **📚 包括的な学習目標**: 8章構成に沿うよう学習ガイドを再構成
- **🎯 章ベースの評価**: 各章に具体的な学習目標と実践的な演習を用意
- **📋 進捗状況の追跡**: 測定可能な成果と完了チェックリストを備えた週間学習スケジュール
- **❓ 評価問題**: 専門的な成果につながる、各章の知識確認問題
- **🛠️ 実践演習**: 実際のデプロイシナリオとトラブルシューティングを用いた実践的なアクティビティ
- **📊 スキルの段階的な習得**: キャリア開発に重点を置き、基礎概念からエンタープライズのパターンまで明確に進歩
- **🎓 認定フレームワーク**: 専門能力開発の成果とコミュニティ表彰システム
- **⏱️ 学習期間の管理**: マイルストーンの確認を含む、体系的な10週間の学習計画

### [v3.1.0] - 2025-09-17

#### マルチエージェントAIソリューションの強化
**このバージョンでは、エージェントの命名を改善し、ドキュメントを強化することで、小売業向けマルチエージェントソリューションを改善します。.**

#### 変更
- <strong>マルチエージェント用語</strong>: 小売業向けマルチエージェントソリューション全体で「Cora agent」を「Customer agent」に置き換え、わかりやすさを向上
- <strong>エージェントアーキテクチャ</strong>: すべてのドキュメント、ARMテンプレート、コード例を更新し、一貫して「Customer agent」という名称を使用
- <strong>構成例</strong>: 名称の規則を更新し、最新のエージェント構成パターンに刷新
- <strong>ドキュメントの一貫性</strong>: すべての参照で、専門的かつ説明的なエージェント名を使用するよう統一

#### 強化
- **ARMテンプレートパッケージ**: retail-multiagent-arm-template内のCustomer agentの参照を更新
- <strong>アーキテクチャ図</strong>: エージェント名を更新してMermaid図を刷新
- <strong>コード例</strong>: Pythonのクラスと実装例でCustomerAgentという名前を使用
- <strong>環境変数</strong>: すべてのデプロイスクリプトを更新し、 CUSTOMER_AGENT_NAME 規則に準拠

#### 改善
- <strong>開発者エクスペリエンス</strong>: ドキュメントでエージェントの役割と責任をより明確に説明
- <strong>本番環境への対応</strong>: エンタープライズの命名規則との整合性を向上
- <strong>学習教材</strong>: 教育目的に合わせ、より直感的なエージェント名を採用
- <strong>テンプレートの使いやすさ</strong>: エージェントの機能とデプロイパターンをわかりやすく整理

#### 技術的な詳細
- CustomerAgentの参照を含めてMermaidアーキテクチャ図を更新
- Pythonの例でクラス名CoraAgentをCustomerAgentに置き換え
- ARMテンプレートのJSON構成を変更し、エージェントの種類に「customer」を使用
- 環境変数をCORAから_AGENT_* CUSTOMERへ_AGENT_* のパターンに変更
- すべてのデプロイコマンドとコンテナー構成を刷新

### [v3.0.0] - 2025-09-12

#### 主な変更点 - AI開発者に重点を置き、Microsoft Foundryと統合
**このバージョンでは、リポジトリをMicrosoft Foundryと統合した、AIに特化した包括的な学習リソースへと刷新します。.**

#### 追加
- **🤖 AIファーストの学習パス**: AI開発者とエンジニアを優先して全体を再構成
- **Microsoft Foundry統合ガイド**: AZDをMicrosoft Foundryサービスに接続するための包括的なドキュメント
- **AIモデルのデプロイパターン**: モデル選択、構成、本番デプロイ戦略を詳しく解説するガイド
- **AIワークショップラボ**: AIアプリケーションをAZDでデプロイ可能なソリューションに変換する、2～3時間の実践型ワークショップ
- **本番環境向けAIのベストプラクティス**: AIワークロードのスケーリング、監視、セキュリティ確保に適したエンタープライズ対応パターン
- **AI専用トラブルシューティングガイド**: Microsoft Foundry Models、Cognitive Services、AIのデプロイに関する問題を包括的にトラブルシューティング
- **AIテンプレートギャラリー**: 複雑度の評価を含む、Microsoft Foundryテンプレートの厳選コレクション
- <strong>ワークショップ資料</strong>: 実践型ラボと参考資料を含む、完全なワークショップ構成

#### 強化
- **READMEの構成**: Microsoft Foundry Discordのコミュニティ関心データ45%を反映し、AI開発者に重点を置いた構成
- <strong>学習パス</strong>: 学生やDevOpsエンジニア向けの従来の学習パスに加え、AI開発者専用の学習パスを用意
- <strong>テンプレートの推奨</strong>: azure-search-openai-demo、contoso-chat、openai-chat-app-quickstartなど、厳選したAIテンプレートを紹介
- <strong>コミュニティとの連携</strong>: AI専用のチャンネルとディスカッションを用意し、Discordコミュニティのサポートを強化

#### セキュリティと本番環境への重点
- **マネージドIDのパターン**: AI専用の認証とセキュリティ構成
- <strong>コストの最適化</strong>: AIワークロード向けのトークン使用量追跡と予算管理
- <strong>マルチリージョンデプロイ</strong>: AIアプリケーションをグローバルにデプロイするための戦略
- <strong>パフォーマンス監視</strong>: AI専用メトリックとApplication Insightsの統合

#### ドキュメントの品質
- <strong>段階的なコース構成</strong>: 初級から高度なAIデプロイパターンまで、論理的に学習を進行
- **URLの検証**: すべての外部リポジトリリンクを確認し、アクセス可能であることを検証
- <strong>完全な参照情報</strong>: すべての内部ドキュメントリンクを検証し、正常に機能することを確認
- <strong>本番環境に対応</strong>: 実際の例を含むエンタープライズデプロイパターン

### [v2.0.0] - 2025-09-09

#### 主な変更点 - リポジトリの再構成と専門性の向上
**このバージョンでは、リポジトリの構成とコンテンツの見せ方を大幅に見直しました。.**

#### 追加
- <strong>体系的な学習フレームワーク</strong>: すべてのドキュメントページに「概要」「学習目標」「学習成果」のセクションを追加
- <strong>ナビゲーションシステム</strong>: 追加：前の/すべてのドキュメントに次のレッスンへのリンクを追加し、段階的な学習を支援
- <strong>学習ガイド</strong>: 学習目標、練習問題、評価資料を含む包括的なstudy-guide.md
- <strong>プロフェッショナルな構成</strong>: アクセシビリティと専門的な外観を向上させるため、絵文字アイコンをすべて削除
- <strong>コンテンツ構成の強化</strong>: 学習教材の構成と流れを改善

#### 変更
- <strong>ドキュメント形式</strong>: 学習に重点を置いた一貫性のある構成に、すべてのドキュメントを標準化
- <strong>ナビゲーションの流れ</strong>: すべての学習教材を論理的な順序で進められるように構成
- <strong>コンテンツの表示</strong>: 装飾的な要素を取り除き、明快でプロフェッショナルな書式に変更
- <strong>リンク構造</strong>: 新しいナビゲーションシステムに対応するよう、すべての内部リンクを更新

#### 改善
- <strong>アクセシビリティ</strong>: スクリーンリーダーとの互換性を高めるため、絵文字への依存を解消
- <strong>プロフェッショナルな外観</strong>: 企業向け学習に適した、すっきりとした学術的な構成
- <strong>学習体験</strong>: 各レッスンの目標と成果を明確にした体系的なアプローチ
- <strong>コンテンツの構成</strong>: 関連トピック間の論理的な流れとつながりを改善

### [v1.0.0] - 2025-09-09

#### 初回リリース - AZD学習のための包括的なリポジトリ

#### 追加
- <strong>中核となるドキュメント構成</strong>
  - 完全な入門ガイドシリーズ
  - デプロイとプロビジョニングに関する包括的なドキュメント
  - 詳細なトラブルシューティング資料とデバッグガイド
  - デプロイ前の検証ツールと手順

- <strong>入門モジュール</strong>
  - AZDの基礎：中核となる概念と用語
  - インストールガイド：プラットフォームごとのセットアップ手順
  - 構成ガイド：環境のセットアップと認証
  - 最初のプロジェクトのチュートリアル：ステップごとの実践学習

- <strong>デプロイとプロビジョニングのモジュール</strong>
  - デプロイガイド：ワークフロー全体のドキュメント
  - プロビジョニングガイド：Bicepを使用したInfrastructure as Code
  - 本番環境へのデプロイに関するベストプラクティス
  - マルチサービスアーキテクチャのパターン

- <strong>デプロイ前検証モジュール</strong>
  - キャパシティプランニング：Azureリソースの利用可能性を検証
  - SKUの選択：サービス階層に関する包括的なガイダンス
  - 事前チェック：自動検証スクリプト (PowerShellとBash)
  - コスト見積もりと予算計画のツール

- <strong>トラブルシューティングモジュール</strong>
  - よくある問題：頻繁に発生する問題と解決策
  - デバッグガイド：体系的なトラブルシューティング手法
  - 高度な診断技術とツール
  - パフォーマンスの監視と最適化

- <strong>リソースと参考情報</strong>
  - コマンドチートシート：必須コマンドのクイックリファレンス
  - 用語集：用語と頭字語の包括的な定義
  - FAQ：よくある質問への詳細な回答
  - 外部リソースへのリンクとコミュニティの紹介

- <strong>サンプルとテンプレート</strong>
  - シンプルなWebアプリケーションのサンプル
  - 静的Webサイトのデプロイテンプレート
  - コンテナーアプリケーションの構成
  - データベース統合パターン
  - マイクロサービスアーキテクチャのサンプル
  - サーバーレス関数の実装例

#### 機能
- <strong>マルチプラットフォーム対応</strong>: Windows、macOS、Linux向けのインストールおよび構成ガイド
- <strong>複数のスキルレベルに対応</strong>: 学生からプロの開発者までを対象としたコンテンツ
- <strong>実践重視</strong>: 実践的なサンプルと現実的なシナリオ
- <strong>包括的な内容</strong>: 基礎概念から高度なエンタープライズパターンまで
- <strong>セキュリティを最優先</strong>: 全体を通じてセキュリティのベストプラクティスを取り入れる
- <strong>コストの最適化</strong>: 費用対効果の高いデプロイとリソース管理に関するガイダンス

#### ドキュメントの品質
- <strong>詳細なコード例</strong>: 実用的でテスト済みのコードサンプル
- <strong>ステップごとの手順</strong>: 明確で実行可能なガイダンス
- <strong>包括的なエラー処理</strong>: よくある問題のトラブルシューティング
- <strong>ベストプラクティスの統合</strong>: 業界標準と推奨事項
- <strong>バージョン互換性</strong>: 最新のAzureサービスとazd機能に対応

## 今後予定されている機能強化

### バージョン3.1.0 (予定)
#### AIプラットフォームの拡張
- <strong>複数モデルのサポート</strong>: Hugging Face、Azure Machine Learning、カスタムモデルとの統合パターン
- **AIエージェントフレームワーク**: LangChain、Semantic Kernel、AutoGenのデプロイ用テンプレート
- **高度なRAGパターン**: Azure AI Search以外のベクトルデータベースの選択肢 (Pinecone、Weaviateなど)
- **AIの可観測性**: モデルのパフォーマンス、トークン使用量、応答品質の監視を強化

#### 開発者エクスペリエンス
- **VS Code拡張機能**: AZDとMicrosoft Foundryを統合した開発エクスペリエンス
- **GitHub Copilotとの統合**: AIを活用したAZDテンプレートの生成
- <strong>インタラクティブなチュートリアル</strong>: AIシナリオ向けの自動検証を備えた実践的なコーディング演習
- <strong>動画コンテンツ</strong>: AIのデプロイに重点を置いた、視覚的に学ぶ方向けの補足動画チュートリアル

### バージョン4.0.0 (予定)
#### エンタープライズAIパターン
- <strong>ガバナンスフレームワーク</strong>: AIモデルのガバナンス、コンプライアンス、監査証跡
- **マルチテナントAI**: AIサービスを分離して複数の顧客に提供するためのパターン
- **エッジAIのデプロイ**: Azure IoT Edgeおよびコンテナーインスタンスとの統合
- **ハイブリッドクラウドAI**: AIワークロード向けのマルチクラウドおよびハイブリッドデプロイパターン

#### 高度な機能
- **AIパイプラインの自動化**: Azure Machine LearningパイプラインとのMLOps統合
- <strong>高度なセキュリティ</strong>: ゼロトラストパターン、プライベートエンドポイント、高度な脅威保護
- <strong>パフォーマンスの最適化</strong>: 高スループットのAIアプリケーション向けの高度なチューニングとスケーリング戦略
- <strong>グローバルな配信</strong>: AIアプリケーション向けのコンテンツ配信とエッジキャッシュのパターン

### バージョン3.0.0 (予定) - 現行リリースにより置き換え済み
#### 提案された追加機能 - v3.0.0で実装済み
- ✅ **AIに特化したコンテンツ**: Microsoft Foundryとの包括的な統合 (完了)
- ✅ <strong>インタラクティブなチュートリアル</strong>: 実践型AIワークショップラボ (完了)
- ✅ <strong>高度なセキュリティモジュール</strong>: AI専用のセキュリティパターン (完了)
- ✅ <strong>パフォーマンスの最適化</strong>: AI ワークロードのチューニング戦略 (完了)

### バージョン 2.1.0 (予定) - v3.0.0 で一部実装
#### マイナーな改善 - 一部は現行リリースで完了
- ✅ <strong>追加の例</strong>: AI に特化したデプロイシナリオ (完了)
- ✅ **FAQ の拡充**: AI に関する質問とトラブルシューティング (完了)
- <strong>ツール統合</strong>: IDE およびエディターとの統合ガイドの強化
- ✅ <strong>監視の拡充</strong>: AI に特化した監視とアラートのパターン (完了)

#### 今後のリリースで予定されている項目
- <strong>モバイル対応ドキュメント</strong>: モバイルで学習しやすいレスポンシブデザイン
- <strong>オフラインアクセス</strong>: ダウンロード可能なドキュメントパッケージ
- **IDE 統合の強化**: AZD + AI ワークフロー向け VS Code 拡張機能
- <strong>コミュニティダッシュボード</strong>: コミュニティの指標と貢献状況のリアルタイム追跡

## 変更履歴への貢献

### 変更内容の報告
このリポジトリに貢献する際は、変更履歴の項目に次の内容を含めてください:

1. <strong>バージョン番号</strong>: セマンティック バージョニングに従う (major.minor.patch)
2. <strong>日付</strong>: リリース日または更新日を YYYY-MM-DD 形式で記載
3. <strong>カテゴリ</strong>: 追加、変更、非推奨、削除、修正、セキュリティ
4. <strong>明確な説明</strong>: 変更内容を簡潔に説明
5. <strong>影響の評価</strong>: 変更が既存のユーザーに与える影響

### 変更カテゴリ

#### 追加
- 新機能、ドキュメントのセクション、または機能
- 新しい例、テンプレート、または学習リソース
- 追加のツール、スクリプト、またはユーティリティ

#### 変更
- 既存の機能またはドキュメントの変更
- 明確さや正確性を向上させる更新
- コンテンツや構成の再編成

#### 非推奨
- 段階的に廃止される機能や手法
- 削除が予定されているドキュメントのセクション
- より良い代替手段がある方法

#### 削除
- 関連性がなくなった機能、ドキュメント、または例
- 古い情報や非推奨の手法
- 重複または統合されたコンテンツ

#### 修正
- ドキュメントまたはコードの誤りの修正
- 報告された問題や不具合の解決
- 正確性や機能の改善

#### セキュリティ
- セキュリティ関連の改善や修正
- セキュリティのベストプラクティスの更新
- セキュリティの脆弱性の解決

### セマンティック バージョニングのガイドライン

#### メジャーバージョン (X.0.0)
- ユーザーによる対応が必要な破壊的変更
- コンテンツや構成の大幅な再編成
- 基本的なアプローチや手法を変更する内容

#### マイナーバージョン (X.Y.0)
- 新機能やコンテンツの追加
- 後方互換性を維持する機能強化
- 追加の例、ツール、またはリソース

#### パッチバージョン (X.Y.Z)
- バグ修正と訂正
- 既存コンテンツの軽微な改善
- 明確化と小規模な機能強化

## コミュニティからのフィードバックと提案

この学習リソースを改善するため、コミュニティからのフィードバックを積極的にお待ちしています:

### フィードバックの提供方法
- **GitHub Issues**: 問題の報告や改善案の提案 (AI に関する問題も歓迎します)
- **Discord でのディスカッション**: Microsoft Foundry コミュニティでアイデアを共有し、交流する
- <strong>プルリクエスト</strong>: コンテンツ、特に AI テンプレートやガイドの改善に直接貢献する
- **Microsoft Foundry Discord**: 参加する #AZD + AI に関する Azure チャンネルのディスカッション
- <strong>コミュニティフォーラム</strong>: Azure 開発者全般のディスカッションに参加する

### フィードバックのカテゴリ
- **AI コンテンツの正確性**: AI サービスの統合とデプロイに関する情報の訂正
- <strong>学習体験</strong>: AI 開発者向けの学習の流れを改善する提案
- **不足している AI コンテンツ**: AI テンプレート、パターン、または例の追加リクエスト
- <strong>アクセシビリティ</strong>: 多様な学習ニーズに対応するための改善
- **AI ツールの統合**: AI 開発ワークフローとの統合を改善する提案
- **本番環境向け AI パターン**: エンタープライズ AI デプロイパターンのリクエスト

### 対応方針
- <strong>問題への対応</strong>: 報告された問題には 48 時間以内に対応
- <strong>機能リクエスト</strong>: 1 週間以内に評価
- <strong>コミュニティからの貢献</strong>: 1 週間以内にレビュー
- <strong>セキュリティの問題</strong>: 優先的に即時対応

## メンテナンススケジュール

### 定期的な更新
- <strong>月次レビュー</strong>: コンテンツの正確性とリンクの検証
- <strong>四半期ごとの更新</strong>: 主要なコンテンツの追加と改善
- <strong>半年ごとのレビュー</strong>: 包括的な再編成と機能強化
- <strong>年次リリース</strong>: 大幅な改善を伴うメジャーバージョンの更新

### 監視と品質保証
- <strong>自動テスト</strong>: コード例とリンクの定期的な検証
- <strong>コミュニティからのフィードバックの反映</strong>: ユーザーの提案を定期的に取り入れる
- <strong>テクノロジーの更新</strong>: 最新の Azure サービスおよび azd リリースとの整合性
- <strong>アクセシビリティ監査</strong>: インクルーシブデザインの原則に基づく定期的なレビュー

## バージョンサポートポリシー

### 現行バージョンのサポート
- <strong>最新のメジャーバージョン</strong>: 定期的な更新を含む全面的なサポート
- <strong>以前のメジャーバージョン</strong>: 12 か月間のセキュリティ更新と重要な修正
- <strong>レガシーバージョン</strong>: コミュニティサポートのみ。公式の更新はありません

### 移行ガイド
メジャーバージョンのリリース時には、次のものを提供します:
- <strong>移行ガイド</strong>: 段階的な移行手順
- <strong>互換性に関する注意事項</strong>: 破壊的変更の詳細
- <strong>ツールのサポート</strong>: 移行を支援するスクリプトやユーティリティ
- <strong>コミュニティサポート</strong>: 移行に関する質問専用のフォーラム

---

<strong>ナビゲーション</strong>
- <strong>前のレッスン</strong>: [学習ガイド](resources/study-guide.md)
- <strong>次のレッスン</strong>: 戻る [メイン README](README.md)

<strong>最新情報を入手</strong>: このリポジトリをウォッチして、新しいリリースや学習教材の重要な更新に関する通知を受け取りましょう。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->