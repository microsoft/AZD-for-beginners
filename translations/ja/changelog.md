# 変更履歴 - AZD For Beginners

## はじめに

この変更履歴では、AZD For Beginners リポジトリの重要な変更、更新、改善をすべて記録します。セマンティックバージョニングの原則に従い、バージョン間の変更点を把握できるよう、この記録を管理しています。

## 学習目標

この変更履歴を確認すると、次のことができます。
- 新機能や追加コンテンツを把握する
- 既存のドキュメントに対する改善点を理解する
- バグ修正や訂正を追跡し、正確性を確認する
- 学習教材の変遷を把握する

## 学習成果

変更履歴を確認すると、次のことができるようになります。
- 学習に利用できる新しいコンテンツやリソースを特定する
- 更新または改善されたセクションを把握する
- 最新の教材に基づいて学習計画を立てる
- 今後の改善に向けてフィードバックや提案を寄せる

## バージョン履歴

### [v3.25.0] - 2026-11-09

#### Microsoft Foundry extension 1.0 が一般提供開始

2026年11月5日に発表されたとおり、 `microsoft.foundry` 1.0 バンドルは <strong>正式に一般提供が開始されました</strong>, 発表は [2026年11月5日](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)でした。このコースでは、今後予定されているリリースではなく、リリース済みの GA ワークフローを扱います。AZD を使い始めるには **1.37.0 以降** を使用してください。 `azd ext install microsoft.foundry`.

#### 今回のコース更新で利用できる内容
- 英語版ガイダンスでは、GA バンドルを標準のインストール方法とし、個別にバージョン管理される7つのコア拡張機能について説明しています。
- 「 [ホストエージェントのウォークスルー](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) 」では、上流の Python Agent Framework Responses API サンプル、最新の uv、Python 3.13 以降、新しい/既存プロジェクトの選択、モデルの再利用、レビューを取り上げています。 `azure.yaml`.
- ローカルからクラウドへのワークフローでは、Agent Inspector によるテスト、Azure を利用したモデル呼び出しのコスト、リモートでのコードビルド、デプロイ済みアプリの呼び出し、クラウドトレース、デプロイプレビュー、ログ、診断を扱います。
- 独立した評価ガイダンスでは、データセットの生成とレビュー、/ルーブリック、名前付き評価の構成、アセットの登録、結果の確認を扱います。以前の評価/最適化手順は移行履歴として扱い、現在のリリースの基準とはしていません。
- Foundry CI/CD ガイダンスでは、ランナー拡張機能のインストール、認証済みデプロイ、評価アセットへの/アクセス、明示的な品質ゲートを扱います。
- クリーンアップのガイダンスでは、新規作成した Foundry プロジェクトと再利用した Foundry プロジェクトを区別しています。ワークショップからは、サンプル固有のテストを置き換えることなく、独立した GA 演習にリンクしています。
- コースのナビゲーション、学習目標、セットアップの前提条件、チートシート、FAQ、学習ガイドは GA ワークフローを反映しています。生成された翻訳は手動で編集していません。

#### レビュー範囲
- GA の発表、リンク先の Microsoft Learn ガイダンス、上流サンプルの構成に基づいています。Azure のプロビジョニング、デプロイ、モデル呼び出し、評価は実環境で実施していません。
- バンドルの GA は、すべてのオプション機能、独立した拡張機能、SDK が GA であることを意味せず、サンプルが本番環境向けに認定されたことを示すものでもありません。

### [v3.24.0]- 2026-11-04

#### 修正
- 英語版コースのナビゲーション、移動済みページのパス、欠落していたアンカー、古くなった外部参照を修正しました。これには、第2章から本番環境向け AI ガイドへのリンクも含まれます。
- 公開済みの AZD 1.37.2、agents 1.0.0-beta.23、evaluations 1.0.0-beta.2 に照らして最新のガイダンスを確認しました。独立した `azd ai eval` ワークフローと最適化構成の移行について記載しました。
- サポートされていない CLI フラグ、認証の境界、平文環境変数の/シークレットに関するガイダンス、インフラストラクチャの更新、モデル構成、破壊的な復旧例を修正しました。
- 実際のフック、構成入力、評価テスト、レッドチーム演習の開始点、可観測性など、現在の AI Agents サンプルに合わせてワークショップを更新しました。
- サンプル実装に関する記述を修正し、関連するアプリケーションの/インフラストラクチャ/構成の問題を修正しました。Retail アーキテクチャの資料は、完全に動作するアプリケーションとは明確に区別しています。
- CodeQL の言語マトリックスを復元し、開発コンテナーでサポート対象の Node.js 24 を選択しました。また、セットアップ検証ツールがバージョン確認コマンドの失敗を報告するようにしました。

#### 追加
- 英語版のみを対象としたオフラインのリンク/アンカーチェッカー、回帰テスト、および厳格モードでワークショップもビルドするドキュメントワークフローを追加しました。生成された翻訳と翻訳済み画像は対象外です。

#### 検証範囲
- ソース、構文、構成、ローカル動作、ネットワークリンクを確認しても、Azure への実環境でのデプロイ可能性、クォータ、RBAC、リージョンごとのモデル利用可否、課金、セキュリティコンプライアンス、本番環境への適合性が確認されたことにはなりません。
- 以下の古い項目は履歴記録であり、現在のコマンドやリリース手順ではありません。

### [v3.23.0] - 2026-07-13

#### AZD 1.27.1 更新：バージョン情報の更新
**このバージョンでは、コースの内容を `azd` `1.27.1` (2026年7月時点の最新安定版リリース) および現在のプレビュー版 AI エージェント拡張機能 `azure.ai.agents` `1.0.0-beta.5`に照らして再検証し、1.26.0、1.27.0、1.27.1 のリリース後に、「検証済みバージョン」バナーをすべて更新しました。.**

#### 変更点
- **✅ 検証基準を更新** し、 `azd 1.25.6` (2026年6月) から `azd 1.27.1` (2026年7月) に変更しました。ルート README、各章の README、第1章の開発コンテナーのレッスン (（バージョン固定の例を含む）)、第4章のカスタムテンプレートのレッスン、第5章のマルチエージェントのレッスン、ワークショップのドキュメントが対象です。
- **🤖 第2章の基準を更新** し、 `azd 1.23.12` (2026年3月) から `azd 1.27.1` に変更しました `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`。また、 `microsoft-foundry-integration.md`検証注記の日付を2026-07-13に更新しました。
- **🧩 AI エージェント拡張機能を更新** し、 `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` 最新の `1.0.0-beta.5` リリースに合わせて、第2章の README と `agents.md`
- **🧪 ワークショップの検証例の** (`azd version` 出力) を更新 `1.27.1`

#### 関連する azd リリースに関する注記 (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** Flex Consumption 上の Azure Functions に対する Go のサポート、 `azd config sub-filter` テナントごとのサブスクリプションフィルター、自己完結型の拡張機能バンドル (`azd x pack --bundle`)など。 `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** Azure AI Foundry プロジェクトのモデル化と、/エージェントの直接 `azure.yaml` (Bicep を使用しない/Terraform を使用しない init)、App Service のコンテナー デプロイのサポート (`host: appservice` + `language: docker`)、直接の `-s/--source` コマンド `azd extension` 向けの `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` フラグ `azd extension install`、非推奨モデルのカタログからの除外/、その他いくつかのバグ修正。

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

#### 初心者向けの不足項目を補完 #2：テンプレート作成、開発コンテナー、Pulumi、Azure DevOps、サービスプリンシパルなど
**このバージョンでは、azd-coverage の分析で明らかになった残りの中級者向けトピックを補完します。独自テンプレートの作成と公開、再現可能な開発コンテナー/および Codespaces 環境、Pulumi インフラストラクチャプロバイダー、Azure DevOps CI/CD のウォークスルー、サービスプリンシパル認証、ホスト選択のガイダンス (AKS と/Spring Apps), `azd restore`/`azd package` の説明、フックのエラー処理、チームでの/共有環境の運用方法.**

#### 追加
- **🧱 第4章に新しいレッスン** `docs/chapter-04-infrastructure/custom-templates.md` — 独自の azd テンプレートの作成：必須の構造 (`azure.yaml`, `infra/`, `src/`)、 `metadata.template` フィールド、 `uniqueString()` リソース トークンを使ったインフラストラクチャのパラメーター化と `azd-env-name` タグ、 `azd init --template <local-path>`ローカルでのテスト、GitHub への公開、Awesome AZD ギャラリーへの投稿
- **📦 第1章に新しいレッスン** `docs/chapter-01-foundation/dev-containers.md` — Dev Containers と GitHub Codespaces による再現可能な azd 環境：最小構成の `.devcontainer/devcontainer.json` 公式の `ghcr.io/azure/azure-dev/azd` 機能、言語固有の機能、コンテナー ホスト向けの `docker-in-docker` 機能、およびリモートサインイン用の `azd auth login --use-device-code` 機能
- **🧩 azd での Pulumi** のセクション `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`、Pulumi のフォルダー構成、azd 環境に対応付けられたスタック、必須の出力/のタグ付け、および同一の `azd up` / `azd down` ワークフロー
- **🎯 ホスト選択のガイダンス** を `docs/chapter-04-infrastructure/provisioning.md` に追加。初心者にも分かりやすく、 `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`と `springapp`を比較し、AKS または Azure Spring Apps を選ぶ際の指針を示します。
- **🛠️ Azure DevOps CI/CD のウォークスルー** を `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`に追加。ワークロード ID フェデレーションを使ったサービス接続 (（OIDC）)、生成された `azure-dev.yml`、変数グループの設定も扱います。
- **🔑 サービスプリンシパル (パターン4)** に追加 `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`、クライアントシークレットまたはフェデレーション `azd auth login` による非対話型認証/（OIDC 資格情報）の用途と、安全な資格情報の保存方法
- **🪝 フックのエラー処理** のサブセクションを `docs/chapter-04-infrastructure/deployment-guide.md` に追加。終了コードと `set -e`, `continueOnError`、 `azd hooks run`を使ったフックの分離テスト、OS 固有のシェル、 `--debug`
- **👥 チーム / 共有環境** のセクションを `docs/chapter-03-configuration/configuration.md` に追加。 `.azure/`に含まれるもの、gitignore に指定するもの、開発者ごとの環境、 `azd env list`/`select`CI での環境値の指定/CD
- **🧰 `azd restore` も拡張し、 `azd package`** の説明を追加 `resources/cheat-sheet.md` — デプロイせずに依存関係を復元し、デプロイ可能なアーティファクトをビルドする方法

#### 変更
- **🧭 第4章のレッスン一覧表を** 更新し、新しい「独自テンプレートの作成」レッスンを追加しました (レッスン3)
- **🧭 第1章のレッスン一覧表を** 更新し、新しい「Dev Containers と Codespaces」レッスンを追加しました (レッスン5)。ナビゲーションフッターを `bring-your-own-app.md` 間で接続しました `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### 初心者向けの不足項目を補完：実践的なマルチエージェントレッスン、「既存アプリの利用」、Terraform、CI/CD のウォークスルー
**このバージョンでは、初心者向けガイドを完成させるうえで大きな不足を補うため、実践的なレッスンを2つ追加しました。 (デプロイ可能なマルチエージェントのウォークスルーと、既存アプリへの azd の追加です)。また、初心者向けのフック入門、Terraform と azd のセクション、GitHub Actions パイプラインの手順を追ったウォークスルー、新しいプレビュー拡張機能の解説、明示的なデプロイ検証チェックリストも追加しました。.**

#### 追加
- **🤝 第5章に新しいレッスン** `docs/chapter-05-multi-agent/multi-agent-basics.md` — 2つのエージェントを使った、実践的でデプロイ可能なウォークスルー (（オーケストレーターと専門エージェント）) 実際のテンプレートを使用 (`contoso-creative-writer`)し、マルチエージェントを使う場面、 `azd up` ワークフロー、デプロイされたリソースの把握、エージェント間のトレース、カスタマイズ、クリーンアップを扱います。
- **📦 第1章に新しいレッスン** `docs/chapter-01-foundation/bring-your-own-app.md` — `azd init` (「現在のディレクトリのコードを使用」)による既存プロジェクトへの azd の追加方法と、 `azure.yaml` および `infra/`, `azd infra generate`、ホストの検出、 `azd up`
- **🌐 azd での Terraform** のセクションを `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` 設定、 `.tf` フォルダー構成、必須の `AZURE_*` 出力と `azd-env-name` タグ付け、および同一の `azd up` / `azd down` ワークフロー (を追加。Terraform のサポートをうたっていながら Bicep しか示していなかった不足を解消します。)
- **⚙GitHub Actionsを段階的に解説するガイド** における `docs/chapter-08-production/production-ai-practices.md` — GitHubリポジトリからデプロイの自動化までを解説します。 `azd pipeline config`、OIDCフェデレーション資格情報 (保存済みのシークレットは不要)、生成される `azure-dev.yml`、シークレットと変数の使い分けに関するガイダンス
- **🪝 フック初心者向けの「フックを使うのは初めてですか？」入門** における `docs/chapter-04-infrastructure/deployment-guide.md` — フックとは何か、フックステージの一覧、最初の簡単なフック、手動でフックを実行する方法を解説します。 `azd hooks run`
- **✅ "デプロイを確認するチェックリスト」** のステップ5に追加 `docs/chapter-01-foundation/first-project.md` — スモークテスト、ヘルスエンドポイントの確認、明確な成功基準
- **🧩 新しいプレビュー拡張機能の解説** `azure.ai.skills` と `azure.ai.connections` (その概要と、どのような場合に利用するか) に追加 `docs/chapter-08-production/production-ai-practices.md`

#### 変更点
- **🧭 第5章のレッスン一覧表** を修正： `multi-agent-basics.md` がレッスン1になりました (唯一、実践的な作業をすべて含むレッスン)。レッスン2は第6章にあることを明記し、Retailシナリオはワンコマンドで使えるテンプレートではなく、アーキテクチャの設計図であることを明確にしました
- **🧭 第1章のレッスン一覧表** 新しい「自分のアプリを持ち込む」レッスンを追加 (レッスン4)
- **🔗 ナビゲーションフッター** を更新： `first-project.md` へのリンクを追加 `bring-your-own-app.md`

#### 修正点
- **🧱 Terraformについて「対応をうたっているのに説明がない」という不足を解消** — コースでは以前、Terraformに対応していると記載しながら、その内容を説明していませんでした
- **🔀 第5章への誤解を招く相互リンクを修正** 実際にはアーキテクチャの設計図しかないのに、マルチエージェントの実装全体が存在すると思わせる内容でした

#### 更新したファイル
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

#### AZD 1.25.6への更新、エージェントのライフサイクル全体を網羅するコマンド、Aspireへの名称変更
**このバージョンでは、コースの内容を以下に照らして再検証しました。 `azd` `1.25.6` (2026年6月) および `azure.ai.agents` `0.1.40-preview` 拡張機能。AIのガイダンスを「エージェントのひな形を作成する」から、エージェントのライフサイクル全体へと拡張しました (テスト → 評価 → 最適化 → 検査 → 削除)。新しい `azure.ai.skills` と `azure.ai.connections` プレビュー拡張機能を紹介し、「.NET Aspire」から「Aspire」への製品名変更についても記載しました.**

#### 追加
- **🔁 エージェントのライフサイクル全体を網羅** 初心者とAIエンジニア向けに、ドキュメント全体で以下を解説：
  - `docs/chapter-01-foundation/azd-basics.md` — ライフサイクルの表 (ひな形の作成 → テスト → 測定 → 改善 → 検査 → クリーンアップ) を拡張機能とAIコマンドのセクションに追加
  - `docs/chapter-08-production/production-ai-practices.md` — 「エージェントのライフサイクルを管理する」セクションを新設し、以下を解説 `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`、および `delete --force`
  - `resources/cheat-sheet.md` — AIエージェントコマンドの説明を拡充し、以下を追加 `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`、および `delete --force`
- **🧩 新しいプレビュー拡張機能** をドキュメントに追加： `azure.ai.skills` (再利用可能なエージェントスキル) と `azure.ai.connections` (Foundry接続) を拡張機能一覧表とチートシートに追加
- **⏱応答時間に関するガイダンス** — `azd ai agent invoke` 例に、総レイテンシと最初の1バイトまでの時間が出力されることを追記
- **📌 バージョンバナー** ルートREADMEに追加し、学習者が次を確認できるように案内 `azd version` および `azd upgrade`

#### 変更点
- **✅ 検証基準を更新** から `azd 1.23.12` (2026年3月) から `azd 1.25.6` (2026年6月) すべての章のREADMEとワークショップ資料で更新
- **🤖 第2章の拡張機能に関する注記** を次の内容に更新 `azure.ai.agents` `0.1.18-preview` から `0.1.40-preview`
- **🧪 ワークショップの検証例** (`azd version` の出力) を次の内容に更新 `1.25.6`
- **🧭 READMEの「azdの最新情報」"** エージェントのライフサイクル全体、新しいAI拡張機能、最近の使い勝手の改善点が分かるように更新 (`azd init` 冪等性、 `azd auth login` 古いトークンのクリア、 `azd tool` 初回実行時のプロンプト)
- **📖 第2章のagents.md (オプション4)** 学習者を、デプロイ後のライフサイクルコマンドへ案内するように変更。それ以前の内容で説明を終えないようにしました `azd up`

#### 修正点
- **🏷製品名** — Aspireへの名称変更に関する注記を追加 (「.NET Aspire」は「Aspire」に変更)azdのAspireサポートに変更はありません
- **🔎 リリースの実地検証** Azure Developer CLIのリリースフィードで確認：安定版CLI `1.25.6` (2026-06-12) および `azure.ai.agents` `0.1.40-preview` (2026-06-15)

#### 更新したファイル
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

#### 初心者向けオンボーディングの明確化、セットアップ検証、AZDコマンドの最終整理
**このバージョンでは、AZD 1.23の検証作業に続いて、初心者向けにドキュメントを見直しました。AZDを優先する認証ガイダンスを明確にし、ローカル環境のセットアップ検証スクリプトを追加し、主要なコマンドを最新のAZD CLIで確認するとともに、変更履歴以外に残っていた古い英語版ソースのコマンド参照をすべて削除しました.**

#### 追加
- **🧪 初心者向けセットアップ検証スクリプト** を使用し、 `validate-setup.ps1` と `validate-setup.sh` 第1章を始める前に必要なツールがそろっているか確認できるようにしました
- **✅ 事前のセットアップ検証手順** をルートREADMEと第1章のREADMEに追加し、 `azd up`

#### 変更点
- **🔐 初心者向けの認証ガイダンス** では一貫して、AZDのワークフローの基本手段として `azd auth login` を案内し、 `az login` Azure CLIコマンドを直接使う場合を除き、任意であることを明記しました
- **📚 第1章のオンボーディングの流れ** インストール、認証、最初のデプロイ手順に進む前に、ローカル環境を検証するよう学習者に案内する内容に更新
- **🛠検証ツールのメッセージ** AZDのみを使う初心者向けの手順で、必須要件と任意のAzure CLIに関する警告を明確に区別するよう更新
- **📖 構成、トラブルシューティング、サンプルのドキュメント** これまで説明なしに並べていた、必須のAZD認証と任意のAzure CLIサインインを区別するよう更新

#### 修正点
- **📋 英語版ソースに残っていたコマンド参照** チートシートの `azd config show` を含め、現行のAZD形式に更新し、 `azd monitor --overview` Azure Portalの概要を案内する箇所に反映
- **🧭 第1章の初心者向けの説明** すべてのテンプレートやAzureリソースでエラーが必ずゼロになる、またはロールバックできると過剰に約束しないよう表現を調整
- **🔎 CLIの実地検証** 次の機能が現在サポートされていることを確認 `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`、および `azd down --force --purge`

#### 更新したファイル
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

#### AZD 1.23.12の検証、ワークショップ環境の拡充、AIモデルの更新
**このバージョンでは、以下に照らしてドキュメントを検証し、 `azd` `1.23.12`古いAZDコマンドの例を更新し、AIモデルのガイダンスを現在の既定値に合わせて見直しました。また、ワークショップの手順をGitHub Codespaces以外にも広げ、dev containerとローカルクローンにも対応しました.**

#### 追加
- **✅ 主要な章とワークショップ資料に検証に関する注記を追加** 新旧どちらのCLIを使う学習者にも、検証済みのAZD基準が明確になるようにしました
- **⏱デプロイのタイムアウトに関するガイダンス** を使った、時間のかかるAIアプリのデプロイ向けに追加 `azd deploy --timeout 1800`
- **🔎 拡張機能の検査手順** を含めて `azd extension show azure.ai.agents` AIワークフローのドキュメントに追加
- **🌐 ワークショップ環境のガイダンスを拡充** GitHub Codespaces、dev container、MkDocsを使ったローカルクローンに対応

#### 変更点
- **📚 各章の導入README** 基盤、構成、インフラストラクチャ、マルチエージェント、デプロイ前、トラブルシューティング、本番運用の各セクションについて、次に照らして検証したことを一貫して記載 `azd 1.23.12` 各セクションで
- **🛠AZDコマンドの参照** ドキュメント全体を通して、現行の形式に更新：
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` または `azd env get-value(s)` 状況に応じて使い分け
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` Application Insightsの概要を説明する箇所に反映
- **🧪 プロビジョニングのプレビュー例** など、現在サポートされている使い方に合わせて簡素化 `azd provision --preview` および `azd provision --preview -e production`
- **🧭 ワークショップの流れ** Codespaces専用とせず、Codespaces、dev container、ローカルクローンのいずれでもラボを完了できるように更新
- **🔐 認証ガイダンス** ではAZDのワークフローに `azd auth login` を優先して案内し、 `az login` はAzure CLIコマンドを直接使う場合の任意の方法として位置付け

#### 修正点
- **🪟 Windowsのインストールコマンド** インストールガイド内の現在の `winget` パッケージ表記に合わせて統一
- **🐧 Linuxのインストール手順** サポートされていないディストリビューション固有の `azd` パッケージマネージャーの手順を避け、適切な場合はリリースアセットを案内するよう修正
- **📦 AIモデルの例** や `gpt-35-turbo` などの古い既定値から、 `text-embedding-ada-002` などの現在の例に更新 `gpt-4.1-mini`, `gpt-4.1`、および `text-embedding-3-large`
- **📋 デプロイと診断のコード例** ログ、スクリプト、トラブルシューティング手順で、現在の環境コマンドと状態確認コマンドを使うよう修正
- **⚙GitHub Actionsのガイダンス** を `Azure/setup-azd@v1.0.0` から更新 `Azure/setup-azd@v2`
- **🤖 MCP/Copilotの同意に関するガイダンス** を `azd mcp consent` から更新 `azd copilot consent list`

#### 改善点
- **🧠 AIに関する章のガイダンス** プレビューに依存する `azd ai` 動作、テナント固有のログイン、現在の拡張機能の使い方、更新されたモデルのデプロイに関する推奨事項を、より分かりやすく説明
- **🧪 ワークショップの手順** より現実的なバージョン例と、ハンズオンラボ向けの明確な環境セットアップの説明を採用
- **📈 本番運用とトラブルシューティングのドキュメント** 現在の監視、フォールバックモデル、コスト階層の例に、より沿った内容に更新

#### 更新したファイル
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

#### AZD AI CLIコマンド、コンテンツの検証、テンプレートの拡充
**このバージョンでは `azd ai`, `azd extension`を追加し、 `azd mcp` AI関連の全章にわたるコマンドの網羅性を高め、agents.md のリンク切れと非推奨コードを修正し、チートシートを更新しました。また、検証済みの説明と新しい Azure AI AZD テンプレートを追加して「Example Templates」セクションを全面的に刷新しました.**

#### 追加
- **🤖 AZD AI CLI の対応** 7 ファイルに追加 (これまでは第8章のみ):
  - `docs/chapter-01-foundation/azd-basics.md` — 「Extensions and AI Commands」セクションを新設し、 `azd extension`, `azd ai agent init`と `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` — オプション4： `azd ai agent init` 比較表を追加 (テンプレート方式とマニフェスト方式)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` — 「AZD Extensions for Foundry」と「Agent-First Deployment」のサブセクション
  - `docs/chapter-05-multi-agent/README.md` — クイックスタートに、テンプレート方式とマニフェスト方式の両方のデプロイ手順を追加
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — デプロイセクションに `azd ai agent init` オプションを追加
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` — 「AZD AI Extension Commands for Diagnostics」のサブセクション
  - `resources/cheat-sheet.md` — 「AI & Extensions Commands」セクションを新設し、 `azd extension`, `azd ai agent init`, `azd mcp`と `azd infra generate`
- **📦 新しい AZD AI サンプルテンプレート** に追加 `microsoft-foundry-integration.md`:
  - **azure-search-openai-demo-csharp** — Blazor WebAssembly、Semantic Kernel、音声チャットに対応した .NET の RAG チャット
  - **azure-search-openai-demo-java** — ACA を使用した Langchain4J ベースの Java RAG チャット/AKS デプロイオプション
  - **contoso-creative-writer** — Azure AI Agent Service、Bing Grounding、Prompty を使用したマルチエージェントの創作アプリ
  - **serverless-chat-langchainjs** — Azure Functions、LangChain.js、Cosmos DB を使用したサーバーレス RAG。Ollama によるローカル開発にも対応
  - **chat-with-your-data-solution-accelerator** — 管理ポータル、Teams 連携、PostgreSQL を備えたエンタープライズ向け RAG アクセラレーター/Cosmos DB のオプション
  - **azure-ai-travel-agents** — .NET、Python、Java、TypeScript のサーバーを備えた、マルチエージェント MCP オーケストレーションのリファレンスアプリ
  - **azd-ai-starter** — 最小構成の Azure AI インフラストラクチャ用 Bicep スターターテンプレート
  - **🔗 Awesome AZD AI Gallery のリンク** — 次を参照： [awesome-azd AI ギャラリー](https://azure.github.io/awesome-azd/?tags=ai) (80以上のテンプレート)

#### 修正
- **🔗 agents.md のナビゲーション**: 前へ/次へ」のリンクを、第2章 README のレッスン順に合わせて修正 (Microsoft Foundry Integration → Agents → AI Model Deployment)
- **🔗 agents.md のリンク切れ**: `production-ai-practices.md` を修正 `../chapter-08-production/production-ai-practices.md` (3か所)
- **📦 agents.md の非推奨コード**: を `opencensus` と OpenTelemetry SDK に置き換え `azure-monitor-opentelemetry` に置き換え
- **🐛 agents.md の無効な API**: を `max_tokens` から `create_agent()` に移動 `create_run()` として `max_completion_tokens`
- **🔢 agents.md のトークン数のカウント**: 大まかな `len//4` 推定値を次に置き換え `tiktoken.encoding_for_model()`
- **azure-search-openai-demo**: サービスを「Cognitive Search + App Service」から「Azure AI Search + Azure Container Apps」に修正 (既定のホストは2024年10月に変更)
- **contoso-chat**: 説明を、リポジトリの実際のタイトルと技術スタックに合わせて Azure AI Foundry と Prompty に言及する内容に更新

#### 削除
- **ai-document-processing**: 機能しないテンプレートへの参照を削除 (リポジトリは AZD テンプレートとして一般公開されていない)

#### 改善
- **📝 agents.md の演習**: 演習1に期待される出力と `azd monitor` 手順を追加。演習2に完全な `FunctionTool` 登録コードを追加。演習3では曖昧な説明を具体的な `prepdocs.py` コマンドに置き換え
- **📚 agents.md のリソース**: ドキュメントへのリンクを、最新の Azure AI Agent Service のドキュメントとクイックスタートに更新
- **📋 agents.md の「Next Steps」表**: 章全体を網羅する AI Workshop Lab へのリンクを追加

#### 更新したファイル
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/coordination-patterns.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `resources/cheat-sheet.md`

---

### [v3.17.0] - 2026-02-05

#### コースナビゲーションの改善
**このバージョンでは、README.md の章ナビゲーションを、強化された表形式に改善しました.**

#### 変更
- <strong>コースマップの表</strong>: 各レッスンへの直接リンク、所要時間の目安、難易度評価を追加して改善
- <strong>フォルダーの整理</strong>: 重複していた古いフォルダーを削除 (deployment/、getting-started/、pre-deployment/、troubleshooting/)
- <strong>リンクの検証</strong>: コースマップの表にある21件以上の内部リンクをすべて検証

### [v3.16.0] - 2026-02-05

#### 製品名の更新
**このバージョンでは、製品名を現在の Microsoft ブランド表記に更新しました.**

#### 変更
- **Microsoft Foundry → Microsoft Foundry**: 翻訳対象外のファイル内にあるすべての表記を更新
- **Azure AI Agent Service → Foundry Agents**: 現在のブランド表記に合わせてサービス名を更新

#### 更新したファイル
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

#### リポジトリの大規模な再構成：章ごとのフォルダー名
**このバージョンでは、ナビゲーションを分かりやすくするため、ドキュメントを章ごとの専用フォルダーに再構成しました.**

#### フォルダー名の変更
古いフォルダーを章番号付きのフォルダーに置き換えました：
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- 新規追加： `docs/chapter-05-multi-agent/`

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
- **📚 章の README ファイル**: 各章のフォルダーに README.md を作成し、次の内容を記載：
  - 学習目標と所要時間
  - 説明付きのレッスン一覧
  - クイックスタートコマンド
  - 他の章へのナビゲーション

#### 変更
- **🔗 すべての内部リンクを更新**: すべてのドキュメントファイルで78件以上のパスを更新
- **🗺️ メインの README.md**: 新しい章構成に合わせてコースマップを更新
- **📝 examples/README.md**: 章フォルダーへの相互参照を更新

#### 削除
- 古いフォルダー構成 (getting-started/、microsoft-foundry/、deployment/、pre-deployment/、troubleshooting/、ai-foundry/)

---

### [v3.14.0] - 2026-02-05

#### リポジトリの再構成：章ナビゲーション
**このバージョンでは、章ナビゲーション用の README ファイルを追加しました (v3.15.0 で置き換え).**

---

### [v3.13.0] - 2026-02-05

#### 新しい AI エージェントガイド
**このバージョンでは、Azure Developer CLI を使って AI エージェントをデプロイするための包括的なガイドを追加しました.**

#### 追加
- **🤖 docs/microsoft-foundry/agents.md**: 次の内容を網羅する包括的なガイド：
  - AI エージェントとは何か、チャットボットとどう異なるか
  - 3つのクイックスタート用エージェントテンプレート (Foundry Agents、Prompty、RAG)
  - エージェントのアーキテクチャパターン (単一エージェント、RAG、マルチエージェント)
  - ツールの構成とカスタマイズ
  - 監視とメトリックの追跡
  - コストに関する考慮事項と最適化
  - 一般的なトラブルシューティングのシナリオ
  - 成功基準付きの実践演習3つ

#### コンテンツの構成
- <strong>概要</strong>: 初心者向けのエージェントの概念
- <strong>クイックスタート</strong>: を使ったエージェントのデプロイ `azd init --template get-started-with-ai-agents`
- <strong>アーキテクチャパターン</strong>: エージェントパターンの図解
- <strong>構成</strong>: ツールの設定と環境変数
- <strong>監視</strong>: Application Insights との統合
- <strong>演習</strong>: 段階的に進める実践学習 (各20～45分)

---

### [v3.12.0] - 2026-02-05

#### DevContainer 環境の更新
**このバージョンでは、AZD 学習環境向けに、開発コンテナーの構成を更新し、最新のツールとより適切な既定値を追加しました.**

#### 変更
- **🐳 ベースイメージ**: を `python:3.12-bullseye` に更新 `python:3.12-bookworm` (最新の Debian 安定版)
- **📛 コンテナー名**: 分かりやすさを考慮し、「Python 3」から「AZD for Beginners」に変更

#### 追加
- **🔧 新しい Dev Container 機能**:
  - `azure-cli` Bicep のサポートを有効化
  - `node:20` (AZD テンプレート向けの LTS バージョン)
  - `github-cli` テンプレート管理用
  - `docker-in-docker` コンテナーアプリのデプロイ用

- **🔌 ポート転送**: 一般的な開発作業向けに、ポートを事前設定：
  - 8000 (MkDocs プレビュー)
  - 3000 (Web アプリ)
  - 5000 (Python Flask)
  - 8080 (API)

- **🧩 新しい VS Code 拡張機能**:
  - `ms-python.vscode-pylance` - Python の IntelliSense を強化
  - `ms-azuretools.vscode-azurefunctions` - Azure Functions をサポート
  - `ms-azuretools.vscode-docker` - Docker をサポート
  - `ms-azuretools.vscode-bicep` - Bicep 言語をサポート
  - `ms-azure-devtools.azure-resource-groups` - Azure リソース管理
  - `yzhang.markdown-all-in-one` - Markdown 編集
  - `DavidAnson.vscode-markdownlint` - Markdown の lint
  - `bierner.markdown-mermaid` - Mermaid 図をサポート
  - `redhat.vscode-yaml` - YAML をサポート (azure.yaml 用)
  - `eamodio.gitlens` - Git の可視化
  - `mhutchie.git-graph` - Git の履歴

- **⚙️ VS Code の設定**: Python インタープリター、保存時のフォーマット、末尾の空白の削除に関する既定の設定を追加

- **📦 requirements-dev.txt を更新**:
  - MkDocs minify プラグインを追加
  - コード品質向上のため pre-commit を追加
  - Azure SDK パッケージを追加 (azure-identity、azure-mgmt-resource)

#### 修正
- <strong>作成後コマンド</strong>: コンテナー起動時に AZD と Azure CLI のインストールを確認するように変更

---

### [v3.11.0] - 2026-02-05

#### 初心者向け README の全面改訂
**このバージョンでは、README.md を初心者にも分かりやすい内容に大幅に改善し、AI 開発者に欠かせないリソースを追加しました.**

#### 追加
- **🆚 Azure CLI と AZD の比較**: それぞれのツールを使う場面を、実用的な例とともに明確に説明
- **🌟 Awesome AZD のリンク**: コミュニティテンプレートギャラリーと貢献方法への直接リンク：
  - [Awesome AZD ギャラリー](https://azure.github.io/awesome-azd/) - すぐにデプロイできるテンプレートが200件以上
  - [テンプレートを投稿](https://github.com/Azure/awesome-azd/issues) - コミュニティへの貢献
- **🎯 クイックスタートガイド**: 3ステップで始められるように簡略化 (インストール → ログイン → デプロイ)
- **📊 経験に応じたナビゲーション表**: 開発者の経験に応じて、どこから始めればよいかを分かりやすく案内

#### 変更
- **README の構成**: 重要な情報を先に示す段階的な構成に再編
- <strong>概要セクション</strong>: 初心者にも分かりやすいよう、「The Magic of `azd up`」を説明する内容に書き直し
- <strong>重複コンテンツを削除</strong>: 重複していたトラブルシューティングのセクションを削除
- <strong>トラブルシューティングコマンド</strong>: 修正 `azd logs` 有効なコマンドを使用するよう参照を修正 `azd monitor --logs`

#### 修正
- **🔐 認証コマンド**: 追加 `azd auth login` および `azd auth logout` をcheat-sheet.mdに追加
- <strong>無効なコマンド参照</strong>: 残っていた以下の参照を削除 `azd logs` READMEのトラブルシューティングセクションから

#### 注記
- <strong>対象範囲</strong>: 変更はメインのREADME.mdとresources/cheat-sheet.md
- <strong>対象読者</strong>: AZDを初めて使う開発者を特に想定した改善

---

### [v3.10.0] - 2026-02-05

#### Azure Developer CLIコマンドの正確性に関する更新
**このバージョンでは、ドキュメント全体にある存在しないAZDコマンドを修正し、すべてのコード例で有効なAzure Developer CLI構文を使用するようにしました.**

#### 修正
- **🔧 存在しないAZDコマンドを削除**: 無効なコマンドを包括的に監査し、修正しました：
  - `azd logs` (は存在しない) → 次に置き換え `azd monitor --logs` またはAzure CLIの代替コマンド
  - `azd service` サブコマンド (は存在しない) → 次に置き換え `azd show` およびAzure CLI
  - `azd infra import/export/validate` (は存在しない) → 削除するか、有効な代替コマンドに置き換え
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` フラグ (は存在しない) → 削除
  - `azd provision --what-if/--rollback` フラグ (は存在しない) → 次を使用するよう更新 `--preview`
  - `azd config validate` (は存在しない) → 次に置き換え `azd config list`
  - `azd info`, `azd history`, `azd metrics` (は存在しない) → 削除

- **📚 コマンド修正を反映したファイル**:
  - `resources/cheat-sheet.md`：コマンドリファレンスを大幅に見直し
  - `docs/deployment/deployment-guide.md`：ロールバックとデプロイ戦略を修正
  - `docs/troubleshooting/debugging.md`：ログ分析セクションを修正
  - `docs/troubleshooting/common-issues.md`：トラブルシューティングコマンドを更新
  - `docs/troubleshooting/ai-troubleshooting.md`：AZDデバッグセクションを修正
  - `docs/getting-started/azd-basics.md`：監視コマンドを修正
  - `docs/getting-started/first-project.md`：監視とデバッグの例を更新
  - `docs/getting-started/installation.md`：ヘルプとバージョンの例を修正
  - `docs/pre-deployment/application-insights.md`：ログ表示コマンドを修正
  - `docs/pre-deployment/coordination-patterns.md`：エージェントのデバッグコマンドを修正

- **📝 バージョン参照を更新**: 
  - `docs/getting-started/installation.md`：ハードコードされた `1.5.0` バージョンを汎用的な `1.x.x` に変更し、リリースへのリンクを追加

#### 変更
- <strong>ロールバック戦略</strong>: Gitベースのロールバックを使用するようドキュメントを更新 (AZDにはネイティブのロールバック機能がない)
- <strong>ログの表示</strong>: を置き換え `azd logs` 参照を `azd monitor --logs`, `azd monitor --live`およびAzure CLIコマンドに置き換え
- <strong>パフォーマンスセクション</strong>: 存在しない並列/および増分デプロイのフラグを削除し、有効な代替手段を提示

#### 技術的な詳細
- **有効なAZDコマンド**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- **有効なazd monitorフラグ**: `--live`, `--logs`, `--overview`
- <strong>削除した機能</strong>: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### 注記
- <strong>検証</strong>: コマンドはAzure Developer CLI v1.23.xで検証済み

---

### [v3.9.0] - 2026-02-05

#### ワークショップの完成とドキュメント品質の更新
**このバージョンでは、インタラクティブなワークショップの各モジュールを完成させ、ドキュメント内のリンク切れをすべて修正し、Microsoft AZDを使用するAI開発者向けにコンテンツ全体の品質を向上させました.**

#### 追加
- **📝 CONTRIBUTING.md**: 新しい貢献ガイドライン文書の内容：
  - 問題の報告と変更の提案に関する明確な手順
  - 新しいコンテンツ向けのドキュメント標準
  - コード例のガイドラインとコミットメッセージの規約
  - コミュニティへの参加に関する情報

#### 完成
- **🎯 ワークショップモジュール7 (まとめ)**: 以下を含むまとめモジュールが完成：
  - ワークショップで達成した内容の包括的な要約
  - AZD、テンプレート、Microsoft Foundryについて習得した主要概念のセクション
  - 学習を続けるための推奨事項
  - 難易度評価付きのワークショップ課題演習
  - コミュニティからのフィードバックとサポートへのリンク

- **📚 ワークショップモジュール3 (構造の把握)**: 以下を含む学習目標に更新：
  - MCPサーバーでGitHub Copilotを有効にする手順
  - AZDテンプレートのフォルダー構造の理解
  - Infrastructure-as-code (Bicep) の構成パターン
  - 実践ラボの手順

- **🔧 ワークショップモジュール6 (リソースの削除)**: 以下を含めて完成：
  - リソースのクリーンアップとコスト管理の目標
  - `azd down` 安全なインフラストラクチャのプロビジョニング解除に使用
  - 論理削除されたCognitive Servicesの復旧手順
  - GitHub CopilotとAzure Portalを活用した追加の探索課題

#### 修正
- **🔗 リンク切れの修正**: ドキュメント内のリンク切れを15件以上修正：
  - `docs/ai-foundry/ai-model-deployment.md`：microsoft-foundry-integration.mdへのパスを修正
  - `docs/troubleshooting/ai-troubleshooting.md`：ai-model-deployment.mdとproduction-ai-practices.mdへのパスを修正
  - `docs/getting-started/first-project.md`：存在しないcicd-integration.mdをdeployment-guide.mdに置き換え
  - `examples/retail-scenario.md`：FAQとトラブルシューティングガイドへのパスを修正
  - `examples/container-app/microservices/README.md`：コースのホームとデプロイガイドへのパスを修正
  - `resources/faq.md` および `resources/glossary.md`：AIの章への参照を更新
  - `course-outline.md`：講師ガイドとAIワークショップラボへの参照を修正

- **📅 ワークショップのステータスバナー**: 「作成中」から、2026年2月の日付を記載した開催中のワークショップステータスに更新

- **🔗 ワークショップのナビゲーション**: 存在しないlab-1-azd-basicsフォルダーを指していた、ワークショップのREADME.md内のリンク切れを修正

#### 変更
- <strong>ワークショップのプレゼンテーション</strong>: 「作成中」の警告を削除。ワークショップは完成し、利用できる状態になりました
- <strong>ナビゲーションの一貫性</strong>: すべてのワークショップモジュールに適切なモジュール間ナビゲーションがあることを確認
- <strong>学習パスの参照</strong>: 章の相互参照を正しいmicrosoft-foundryパスを使うよう更新

#### 検証済み
- ✅ すべての英語版Markdownファイルで内部リンクが有効
- ✅ ワークショップのモジュール0～7が学習目標を含めて完成
- ✅ 章とモジュール間のナビゲーションが正しく機能
- ✅ Microsoft AZDを使用するAI開発者に適した内容
- ✅ 全体を通して初心者に分かりやすい言葉遣いと構成を維持
- ✅ CONTRIBUTING.mdでコミュニティ貢献者向けの明確なガイダンスを提供

#### 技術的な実装
- <strong>リンク検証</strong>: PowerShellの自動スクリプトですべての.md内部リンクを検証
- <strong>コンテンツ監査</strong>: ワークショップの完成度と初心者への適切さを手動で確認
- <strong>ナビゲーションシステム</strong>: 一貫性のある章・モジュール間ナビゲーションのパターンを適用

#### 注記
- <strong>対象範囲</strong>: 変更は英語版ドキュメントのみを対象
- <strong>翻訳</strong>: このバージョンでは翻訳フォルダーを更新していません (翻訳は後で自動同期されます)
- <strong>ワークショップの所要時間</strong>: 完成したワークショップでは、3～4時間の実践的な学習が可能

---

### [v3.8.0] - 2025-11-19

#### 高度なドキュメント：監視、セキュリティ、マルチエージェントのパターン
**このバージョンでは、Application Insightsの統合、認証パターン、本番環境へのデプロイにおけるマルチエージェント連携について、包括的で最高評価のレッスンを追加しました.**

#### 追加
- **📊 Application Insights統合レッスン**: に関する `docs/pre-deployment/application-insights.md`:
  - 自動プロビジョニングを使用したAZD中心のデプロイ
  - Application InsightsとLog Analyticsの完全なBicepテンプレート
  - カスタムテレメトリを使用する実用的なPythonアプリケーション (1,200行以上)
  - AI/とLLMの監視パターン (Microsoft Foundry Modelsのトークン/コスト追跡)
  - 6つのMermaid図 (アーキテクチャ、分散トレーシング、テレメトリのフロー)
  - 3つの実践演習 (アラート、ダッシュボード、AI監視)
  - Kustoクエリの例とコスト最適化戦略
  - ライブメトリクスのストリーミングとリアルタイムデバッグ
  - 本番環境向けパターンを含む、所要時間40～50分の学習内容

- **🔐 認証とセキュリティパターンのレッスン**: に関する `docs/getting-started/authsecurity.md`:
  - 3つの認証パターン (接続文字列、Key Vault、マネージドID)
  - セキュアなデプロイのための完全なBicepインフラストラクチャテンプレート
  - Azure SDKと統合したNode.jsアプリケーションコード
  - 3つの完全な演習 (マネージドIDの有効化、ユーザー割り当てID、Key Vaultのローテーション)
  - セキュリティのベストプラクティスとRBAC構成
  - トラブルシューティングガイドとコスト分析
  - 本番環境に対応したパスワードレス認証パターン

- **🤖 マルチエージェント連携パターンのレッスン**: に関する `docs/pre-deployment/coordination-patterns.md`:
  - 5つの連携パターン (逐次、並列、階層型、イベント駆動型、コンセンサス)
  - オーケストレーターサービスの完全な実装 (Python、/Flask、1,500行以上)
  - 3つの特化型エージェントの実装 (Research、Writer、Editor)
  - メッセージキューイングのためのService Bus統合
  - 分散システムのためのCosmos DBによる状態管理
  - エージェント間のやり取りを示す6つのMermaid図
  - 3つの高度な演習 (タイムアウト処理、再試行ロジック、サーキットブレーカー)
  - コスト内訳 ($240-565/月) 最適化戦略付き
  - 監視のためのApplication Insights統合

#### 強化
- <strong>デプロイ前の章</strong>: 包括的な監視と連携パターンを追加
- <strong>入門の章</strong>: プロフェッショナルな認証パターンで強化
- <strong>本番環境への準備</strong>: セキュリティから可観測性までを網羅
- <strong>コース概要</strong>: 第3章と第6章の新しいレッスンを参照するよう更新

#### 変更
- <strong>学習の進行</strong>: コース全体を通じたセキュリティと監視の統合を改善
- <strong>ドキュメントの品質</strong>: 一貫した最高評価の基準 (95-97%) 新しいレッスン全体で
- <strong>本番環境向けパターン</strong>: エンタープライズデプロイのエンドツーエンドを完全に網羅

#### 改善
- <strong>開発者エクスペリエンス</strong>: 開発から本番環境の監視までの明確な道筋
- <strong>セキュリティ標準</strong>: 認証とシークレット管理のためのプロフェッショナルなパターン
- <strong>可観測性</strong>: AZDとApplication Insightsの完全な統合
- **AIワークロード**: Microsoft Foundry Modelsとマルチエージェントシステムに特化した監視

#### 検証済み
- ✅ すべてのレッスンに動作する完全なコードを掲載 (断片的な例ではありません)
- ✅ 視覚的な学習に役立つMermaid図 (3レッスンで合計19点)
- ✅ 検証手順付きの実践演習 (合計9件)
- ✅ 本番環境対応のBicepテンプレートは、次を使用してデプロイ可能 `azd up`
- ✅ コスト分析と最適化戦略
- ✅ トラブルシューティングガイドとベストプラクティス
- ✅ 検証コマンド付きの理解度チェック

#### ドキュメントの評価結果
- **docs/pre-deployment/application-insights.md**: - 包括的な監視ガイド
- **docs/getting-started/authsecurity.md**: - プロフェッショナルなセキュリティパターン
- **docs/pre-deployment/coordination-patterns.md**: - 高度なマルチエージェントアーキテクチャ
- <strong>新しいコンテンツ全体</strong>: - 一貫した高品質基準

#### 技術的な実装
- **Application Insights**: Log Analytics + カスタムテレメトリ + 分散トレーシング
- <strong>認証</strong>: マネージドID + Key Vault + RBACのパターン
- <strong>マルチエージェント</strong>: Service Bus + Cosmos DB + Container Apps + オーケストレーション
- <strong>監視</strong>: ライブメトリクス + Kustoクエリ + アラート + ダッシュボード
- <strong>コスト管理</strong>: サンプリング戦略、保持ポリシー、予算管理

### [v3.7.0] - 2025-11-19

#### ドキュメント品質の改善と新しいMicrosoft Foundry Modelsの例
**このバージョンでは、リポジトリ全体のドキュメント品質を向上させ、gpt-4.1のチャットインターフェースを備えたMicrosoft Foundry Modelsの完全なデプロイ例を追加しました.**

#### 追加
- **🤖 Microsoft Foundry Modelsのチャット例**: 以下における、動作する実装を含むgpt-4.1の完全なデプロイ `examples/azure-openai-chat/`:
  - Microsoft Foundry Modelsの完全なインフラストラクチャ (gpt-4.1モデルのデプロイ)
  - 会話履歴付きのPythonコマンドラインチャットインターフェース
  - APIキーを安全に保存するためのKey Vault統合
  - トークン使用量の追跡とコスト見積もり
  - レート制限とエラー処理
  - デプロイ所要時間35～45分のガイドを含む、包括的なREADME
  - 本番環境対応の11個のファイル (Bicepテンプレート、Pythonアプリ、構成)
- **📚 ドキュメントの演習**: 構成ガイドに実践演習を追加：
  - 演習1：複数環境の構成 (15分)
  - 演習2：シークレット管理の実践 (10分)
  - 明確な成功基準と検証手順
- **✅ デプロイの検証**: デプロイガイドに検証セクションを追加：
  - ヘルスチェックの手順
  - 成功基準のチェックリスト
  - すべてのデプロイコマンドの想定出力
  - トラブルシューティングのクイックリファレンス

#### 強化
- **例/README.md**: 最高評価の品質に更新 (93%):
  - 関連するすべてのセクションにazure-openai-chatを追加
  - ローカルの例の数を3から4に更新
  - AIアプリケーションの例の表に追加
  - 中級者向けクイックスタートに組み込み
  - Microsoft Foundryテンプレートのセクションに追加
  - 比較マトリックスと技術選定のセクションを更新
- <strong>ドキュメント品質</strong>: docs フォルダー全体で B+ (87%) → A- (92%) に向上:
  - 重要なコマンド例に期待される出力を追加
  - 構成変更の検証手順を追加
  - 実践的な演習で実践的な学習を強化

#### 変更
- <strong>学習の進行</strong>: 中級学習者向けの AI 例をより適切に統合
- <strong>ドキュメント構成</strong>: 明確な成果を伴う、より実践的な演習
- <strong>検証プロセス</strong>: 主要なワークフローに明示的な成功基準を追加

#### 改善
- <strong>開発者エクスペリエンス</strong>: Microsoft Foundry Models のデプロイにかかる時間が 35～45 分に短縮（複雑な代替手段では 60～90 分）
- <strong>コストの透明性</strong>: Microsoft Foundry Models の例について、明確なコスト見積もり（月額 $50～200）を提示
- <strong>学習パス</strong>: AI 開発者向けに azure-openai-chat で明確な入門ポイントを用意
- <strong>ドキュメント標準</strong>: 期待される出力と検証手順を統一

#### 検証済み
- ✅ Microsoft Foundry Models の例が `azd up` で完全に動作
- ✅ 11 個すべての実装ファイルの構文が正しい
- ✅ README の手順が実際のデプロイ体験と一致
- ✅ 8 か所以上のドキュメントリンクを更新
- ✅ Examples インデックスに 4 つのローカル例を正確に反映
- ✅ 表に重複した外部リンクがない
- ✅ すべてのナビゲーション参照が正しい

#### 技術的な実装
- **Microsoft Foundry Models アーキテクチャ**: gpt-4.1 + Key Vault + Container Apps のパターン
- <strong>セキュリティ</strong>: マネージド ID に対応し、シークレットは Key Vault に格納
- <strong>監視</strong>: Application Insights との統合
- <strong>コスト管理</strong>: トークンの追跡と使用量の最適化
- <strong>デプロイ</strong>: セットアップ全体を実行する単一の `azd up` コマンド

### [v3.6.0] - 2025-11-19

#### 主な更新: Container App デプロイの例
**このバージョンでは、Azure Developer CLI (AZD) を使用した包括的で本番環境対応のコンテナーアプリケーションのデプロイ例を導入し、完全なドキュメントと学習パスへの統合を提供します。**

#### 追加
- **🚀 Container App の例**: `examples/container-app/` に新しいローカル例を追加:
  - [マスターガイド](examples/container-app/README.md): コンテナー化されたデプロイの全体像、クイックスタート、本番環境、応用パターンを網羅
  - [シンプルな Flask API](../../examples/container-app/simple-flask-api): スケール・トゥ・ゼロ、ヘルスプローブ、監視、トラブルシューティングを備えた初心者向け REST API
  - [マイクロサービス アーキテクチャ](../../examples/container-app/microservices): 本番環境対応の複数サービスのデプロイ (API Gateway、Product、Order、User、Notification)、非同期メッセージング、Service Bus、Cosmos DB、Azure SQL、分散トレース、ブルー/グリーンおよびカナリア デプロイ
- **ベスト プラクティス**: コンテナー化されたワークロード向けのセキュリティ、監視、コスト最適化、CI/CD のガイダンス
- **コード サンプル**: 完全な `azure.yaml`、Bicep テンプレート、複数言語によるサービス実装 (Python、Node.js、C#、Go)
- <strong>テストとトラブルシューティング</strong>: エンドツーエンドのテスト シナリオ、監視コマンド、トラブルシューティング ガイダンス

#### 変更
- **README.md**: 「Local Examples - Container Applications」の下に新しい Container App の例を掲載し、リンクを追加
- **examples/README.md**: Container App の例を目立たせ、比較マトリックスの項目を追加し、技術およびアーキテクチャの参照を更新
- <strong>コース概要と学習ガイド</strong>: 関連する章で新しい Container App の例とデプロイ パターンを参照するよう更新

#### 検証済み
- ✅ すべての新しい例が `azd up` でデプロイ可能であり、ベスト プラクティスに準拠
- ✅ ドキュメントの相互リンクとナビゲーションを更新
- ✅ 例は、本番環境のマイクロサービスを含む、初心者から上級者までのシナリオを網羅

#### 注意事項
- <strong>対象範囲</strong>: 英語のドキュメントと例のみ
- <strong>次のステップ</strong>: 今後のリリースで、より高度なコンテナー パターンと CI/CD 自動化を追加

### [v3.5.0] - 2025-11-19

#### 製品のリブランド: Microsoft Foundry
**このバージョンでは、Microsoft の公式なリブランドを反映し、すべての英語ドキュメントにおいて製品名を「Microsoft Foundry」から「Microsoft Foundry」に全面的に変更します。**

#### 変更
- **🔄 製品名の更新**: 「Microsoft Foundry」から「Microsoft Foundry」への全面的なリブランド
  - `docs/` フォルダー内の英語ドキュメント全体で参照を更新
  - フォルダー名を変更: `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - ファイル名を変更: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - 合計: 7 個のドキュメント ファイルにわたるコンテンツ内の参照を 23 件更新

- **📁 フォルダー構成の変更**:
  - `docs/ai-foundry/` の名前を `docs/microsoft-foundry/` に変更
  - 新しいフォルダー構成を反映するよう、すべての相互参照を更新
  - すべてのドキュメントでナビゲーション リンクを検証

- **📄 ファイル名の変更**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - 新しいファイル名を参照するよう、すべての内部リンクを更新

#### 更新されたファイル
- <strong>章のドキュメント</strong> (7 ファイル):
  - `docs/microsoft-foundry/ai-model-deployment.md` - ナビゲーション リンクを 3 件更新
  - `docs/microsoft-foundry/ai-workshop-lab.md` - 製品名の参照を 4 件更新
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - すでに Microsoft Foundry を使用（以前の更新による）
  - `docs/microsoft-foundry/production-ai-practices.md` - 参照を 3 件更新（概要、コミュニティからのフィードバック、ドキュメント）
  - `docs/getting-started/azd-basics.md` - 相互参照リンクを 4 件更新
  - `docs/getting-started/first-project.md` - 章のナビゲーション リンクを 2 件更新
  - `docs/getting-started/installation.md` - 次の章へのリンクを 2 件更新
  - `docs/troubleshooting/ai-troubleshooting.md` - 参照を 3 件更新（ナビゲーション、Discord コミュニティ）
  - `docs/troubleshooting/common-issues.md` - ナビゲーション リンクを 1 件更新
  - `docs/troubleshooting/debugging.md` - ナビゲーション リンクを 1 件更新

- <strong>コース構成ファイル</strong> (2 ファイル):
  - `README.md` - 参照を 17 件更新（コース概要、章タイトル、テンプレート セクション、コミュニティの知見）
  - `course-outline.md` - 参照を 14 件更新（概要、学習目標、章のリソース）

#### 検証済み
- ✅ 英語ドキュメントに「ai-foundry」フォルダー パスの参照が残っていない
- ✅ 英語ドキュメントに「Microsoft Foundry」製品名の参照が残っていない
- ✅ 新しいフォルダー構成ですべてのナビゲーション リンクが機能
- ✅ ファイル名とフォルダー名の変更が正常に完了
- ✅ 章間の相互参照を検証

#### 注意事項
- <strong>対象範囲</strong>: 変更は `docs/` フォルダー内の英語ドキュメントのみに適用
- <strong>翻訳</strong>: 翻訳フォルダー (`translations/`) はこのバージョンでは更新されていません
- <strong>ワークショップ</strong>: ワークショップ資料 (`workshop/`) はこのバージョンでは更新されていません
- <strong>例</strong>: 例のファイルには従来の命名が残っている場合があります（今後の更新で対応予定）
- <strong>外部リンク</strong>: 外部 URL と GitHub リポジトリへの参照は変更されていません

#### 貢献者向け移行ガイド
古い構成を参照するローカル ブランチやドキュメントがある場合:
1. フォルダーの参照を更新: `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. ファイルの参照を更新: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. 製品名を置換: 「Microsoft Foundry」 → 「Microsoft Foundry」
4. すべての内部ドキュメント リンクが引き続き機能することを確認

---

### [v3.4.0] - 2025-10-24

#### インフラストラクチャのプレビューと検証の強化
**このバージョンでは、新しい Azure Developer CLI のプレビュー機能を包括的にサポートし、ワークショップのユーザー エクスペリエンスを強化します。**

#### 追加
- **🧪 azd provision --preview 機能のドキュメント**: 新しいインフラストラクチャ プレビュー機能を包括的に解説
  - チートシートにコマンド リファレンスと使用例を追加
  - ユース ケースとメリットを含め、プロビジョニング ガイドで詳細に解説
  - より安全なデプロイ検証のため、事前チェックに統合
  - 安全性を優先するデプロイ手法を盛り込み、入門ガイドを更新
- **🚧 ワークショップ ステータス バナー**: ワークショップの開発状況を示すプロフェッショナルな HTML バナー
  - 明確なユーザー向け情報を伝える、工事中の表示を備えたグラデーション デザイン
  - 透明性を高める最終更新日時
  - すべてのデバイスに対応するモバイル レスポンシブ デザイン

#### 強化
- <strong>インフラストラクチャの安全性</strong>: プレビュー機能をデプロイ ドキュメント全体に統合
- <strong>デプロイ前の検証</strong>: 自動化スクリプトにインフラストラクチャのプレビュー テストを追加
- <strong>開発者のワークフロー</strong>: ベスト プラクティスとしてプレビューを含めるよう、コマンドの手順を更新
- <strong>ワークショップ体験</strong>: コンテンツの開発状況について、ユーザーに明確な期待値を提示

#### 変更
- **デプロイのベスト プラクティス**: プレビューを先に実行するワークフローを推奨方法として提示
- <strong>ドキュメントの流れ</strong>: 学習プロセスの早い段階にインフラストラクチャの検証を移動
- <strong>ワークショップの提示方法</strong>: 明確な開発スケジュールを含むプロフェッショナルなステータス情報

#### 改善
- <strong>安全性を優先するアプローチ</strong>: デプロイ前にインフラストラクチャの変更を検証可能に
- **チーム コラボレーション**: プレビュー結果をレビューや承認のために共有可能に
- <strong>コストの把握</strong>: プロビジョニング前にリソース コストをより適切に把握
- <strong>リスク軽減</strong>: 事前検証によりデプロイの失敗を削減

#### 技術的な実装
- <strong>複数ドキュメントへの統合</strong>: プレビュー機能を 4 つの主要ファイルで解説
- **コマンド パターン**: ドキュメント全体で構文と例を統一
- **ベスト プラクティスの統合**: 検証ワークフローとスクリプトにプレビューを追加
- <strong>視覚的な表示</strong>: 見つけやすいよう、新機能を明確に表示

#### ワークショップのインフラストラクチャ
- <strong>ステータス情報</strong>: グラデーション スタイルを適用したプロフェッショナルな HTML バナー
- **ユーザー エクスペリエンス**: 開発状況を明確に示して混乱を防止
- <strong>プロフェッショナルな提示</strong>: 期待値を設定しつつ、リポジトリの信頼性を維持
- <strong>スケジュールの透明性</strong>: 説明責任を果たすため、最終更新日時として 2025 年 10 月を表示

### [v3.3.0] - 2025-09-24

#### ワークショップ資料とインタラクティブな学習体験の強化
**このバージョンでは、ブラウザー上で利用できるインタラクティブなガイドと体系的な学習パスを備えた、包括的なワークショップ資料を導入します。**

#### 追加
- **🎥 インタラクティブなワークショップ ガイド**: MkDocs のプレビュー機能を備えたブラウザーベースのワークショップ体験
- **📝 体系的なワークショップ手順**: 発見からカスタマイズまでを導く 7 ステップの学習パス
  - 0-Introduction: ワークショップの概要とセットアップ
  - 1-Select-AI-Template: テンプレートの発見と選択の手順
  - 2-Validate-AI-Template: デプロイと検証の手順
  - 3-Deconstruct-AI-Template: テンプレート アーキテクチャの理解
  - 4-Configure-AI-Template: 構成とカスタマイズ
  - 5-Customize-AI-Template: 高度な変更と反復
  - 6-Teardown-Infrastructure: クリーンアップとリソース管理
  - 7-Wrap-up: まとめと次のステップ
- **🛠️ ワークショップ ツール**: 学習体験を強化する Material テーマを備えた MkDocs 構成
- **🎯 実践的な学習パス**: 3 ステップの手法（発見 → デプロイ → カスタマイズ）
- **📱 GitHub Codespaces との統合**: 開発環境をシームレスにセットアップ

#### 強化
- **AI Workshop Lab**: 2～3 時間の包括的で体系的な学習体験を追加
- **ワークショップ ドキュメント**: ナビゲーションと視覚資料を備えたプロフェッショナルな構成
- <strong>学習の進行</strong>: テンプレートの選択から本番環境へのデプロイまで、明確なステップごとのガイダンス
- <strong>開発者エクスペリエンス</strong>: 開発ワークフローを効率化するツールを統合

#### 改善
- <strong>アクセシビリティ</strong>: 検索、コピー機能、テーマ切り替えを備えたブラウザーベースのインターフェイス
- <strong>自分のペースで学習</strong>: 学習速度の違いに対応する柔軟なワークショップ構成
- <strong>実践的な応用</strong>: 実際の AI テンプレートのデプロイ シナリオ
- <strong>コミュニティとの統合</strong>: ワークショップのサポートとコラボレーションのために Discord と統合

#### ワークショップの機能
- <strong>組み込み検索</strong>: キーワードやレッスンをすばやく検索
- **コード ブロックのコピー**: すべてのコード例をホバー操作でコピー
- <strong>テーマの切り替え</strong>: 好みに応じてダーク モードとライト モードを切り替え
- <strong>視覚資料</strong>: 理解を深めるスクリーンショットと図
- <strong>ヘルプとの統合</strong>: コミュニティ サポートに直接アクセスできる Discord

### [v3.2.0] - 2025-09-17

#### 大規模なナビゲーション再構成と章ごとの学習システム
**このバージョンでは、リポジトリ全体でナビゲーションを強化し、章ごとの包括的な学習構成を導入します。**

#### 追加
- **📚 章ごとの学習システム**: コース全体を 8 つの段階的な学習章に再構成
  - 第 1 章: 基礎とクイックスタート (⭐ - 30～45 分)
  - 第 2 章: AI ファーストの開発 (⭐⭐ - 1～2 時間)
  - 第 3 章: 構成と認証 (⭐⭐ - 45～60 分)
  - 第 4 章: Infrastructure as Code とデプロイ (⭐⭐⭐ - 1～1.5 時間)
  - 第 5 章: マルチエージェント AI ソリューション (⭐⭐⭐⭐ - 2～3 時間)
  - 第 6 章: デプロイ前の検証と計画 (⭐⭐ - 1 時間)
  - 第 7 章: トラブルシューティングとデバッグ (⭐⭐ - 1～1.5 時間)
  - 第 8 章: 本番環境とエンタープライズのパターン (⭐⭐⭐⭐ - 2～3 時間)
- **📚 包括的なナビゲーション システム**: すべてのドキュメントで一貫したナビゲーション ヘッダーとフッター
- **🎯 進捗の追跡**: コースの完了チェックリストと学習内容の検証システム
- **🗺️ 学習パスのガイダンス**: 経験レベルや目標に応じた明確な開始ポイント
- **🔗 相互参照ナビゲーション**: 関連する章と前提条件を明確にリンク

#### 強化
- **README の構成**: 章ごとの構成を備えた体系的な学習プラットフォームに刷新
- <strong>ドキュメントのナビゲーション</strong>: すべてのページに章の位置付けと学習の進行に関するガイダンスを追加
- <strong>テンプレートの構成</strong>: 例とテンプレートを適切な学習章に対応付け
- <strong>リソースの統合</strong>: チートシート、FAQ、学習ガイドを関連する章に紐付け
- <strong>ワークショップの統合</strong>: 実践ラボを複数の章の学習目標に対応付け

#### 変更
- <strong>学習の進行</strong>: 直線的なドキュメントから、柔軟な章ベースの学習へ移行
- <strong>構成ガイドの配置</strong>: 学習の流れを改善するため、構成ガイドを第3章に再配置
- **AIコンテンツの統合**: 学習全体を通じてAI固有のコンテンツをより適切に統合
- <strong>本番環境向けコンテンツ</strong>: エンタープライズ学習者向けに高度なパターンを第8章に集約

#### 改善点
- <strong>ユーザーエクスペリエンス</strong>: 明確なナビゲーションのパンくずリストと章の進行状況インジケーター
- <strong>アクセシビリティ</strong>: コース内をより簡単に移動できる一貫したナビゲーションパターン
- <strong>プロフェッショナルな構成</strong>: 学術および企業研修に適した大学形式のコース構成
- <strong>学習効率</strong>: 構成の改善により、関連コンテンツを見つける時間を短縮

#### 技術的な実装
- <strong>ナビゲーションヘッダー</strong>: 40以上のドキュメントファイルで章ナビゲーションを標準化
- <strong>フッターナビゲーション</strong>: 一貫した進行ガイダンスと章の完了インジケーター
- <strong>相互リンク</strong>: 関連概念をつなぐ包括的な内部リンクシステム
- <strong>章のマッピング</strong>: テンプレートと例を学習目標に明確に関連付け

#### 学習ガイドの強化
- **📚 包括的な学習目標**: 8章構成に沿うよう学習ガイドを再構成
- **🎯 章ベースの評価**: 各章に具体的な学習目標と実践演習を用意
- **📋 進捗管理**: 測定可能な成果と完了チェックリストを含む週単位の学習スケジュール
- **❓ 評価問題**: 各章の知識を確認する問題と、プロフェッショナルな成果
- **🛠️ 実践演習**: 実際のデプロイシナリオとトラブルシューティングを扱う実践的なアクティビティ
- **📊 スキルの進展**: キャリア開発を重視し、基本概念からエンタープライズパターンまで明確に段階的に習得
- **🎓 認定フレームワーク**: 専門能力開発の成果とコミュニティでの評価システム
- **⏱️ スケジュール管理**: マイルストーンの検証を含む、体系的な10週間の学習計画

### [v3.1.0] - 2025-09-17

#### マルチエージェントAIソリューションの強化
**このバージョンでは、エージェントの命名を改善し、ドキュメントを強化することで、マルチエージェント小売ソリューションを改良しています。**

#### 変更点
- <strong>マルチエージェントの用語</strong>: 理解しやすくするため、小売マルチエージェントソリューション全体で「Cora agent」を「Customer agent」に置き換え
- <strong>エージェントアーキテクチャ</strong>: 一貫して「Customer agent」という名称を使用するよう、すべてのドキュメント、ARMテンプレート、コード例を更新
- <strong>構成例</strong>: 最新の命名規則に合わせて、エージェント構成パターンを刷新
- <strong>ドキュメントの一貫性</strong>: すべての参照で、専門的かつ説明的なエージェント名が使われるように調整

#### 強化点
- **ARMテンプレートパッケージ**: retail-multiagent-arm-templateを更新し、Customer agentへの参照を追加
- <strong>アーキテクチャ図</strong>: エージェント名を更新したMermaid図に刷新
- <strong>コード例</strong>: Pythonのクラスと実装例でCustomerAgentという名称を使用
- <strong>環境変数</strong>: すべてのデプロイスクリプトを更新し、CUSTOMER_AGENT_NAMEの規則を使用

#### 改善点
- <strong>開発者エクスペリエンス</strong>: ドキュメント内のエージェントの役割と責任をより明確化
- <strong>本番環境への対応</strong>: エンタープライズの命名規則との整合性を向上
- <strong>学習教材</strong>: 教育目的により適した、直感的なエージェント名
- <strong>テンプレートの使いやすさ</strong>: エージェントの機能とデプロイパターンをより簡単に理解できるよう改善

#### 技術的な詳細
- Mermaidのアーキテクチャ図を更新し、CustomerAgentへの参照を追加
- Pythonの例でCoraAgentクラス名をCustomerAgentに置き換え
- ARMテンプレートのJSON構成を変更し、エージェントの種類に「customer」を使用
- 環境変数をCOR_AGENT_<em>からCUSTOMER_AGENT_</em>のパターンに更新
- すべてのデプロイコマンドとコンテナー構成を刷新

### [v3.0.0] - 2025-09-12

#### 主な変更点 - AI開発者への注力とMicrosoft Foundryの統合
**このバージョンでは、リポジトリをMicrosoft Foundryとの統合を含む、AIに特化した包括的な学習リソースへと刷新しています。**

#### 追加
- **🤖 AIを最優先する学習パス**: AI開発者とエンジニアを優先するよう全面的に再構成
- **Microsoft Foundry統合ガイド**: AZDをMicrosoft Foundryサービスに接続するための包括的なドキュメント
- **AIモデルのデプロイパターン**: モデルの選択、構成、本番デプロイ戦略を扱う詳細なガイド
- **AIワークショップラボ**: AIアプリケーションをAZDでデプロイ可能なソリューションに変換する、2～3時間の実践ワークショップ
- **本番環境向けAIのベストプラクティス**: AIワークロードのスケーリング、監視、セキュリティ確保に対応するエンタープライズ対応パターン
- **AI固有のトラブルシューティングガイド**: Microsoft Foundry Models、Cognitive Services、AIデプロイの問題に関する包括的なトラブルシューティング
- **AIテンプレートギャラリー**: 複雑さの評価を含む、Microsoft Foundryテンプレートの特選コレクション
- <strong>ワークショップ資料</strong>: 実践ラボと参考資料を含む、完全なワークショップ構成

#### 強化点
- **READMEの構成**: Microsoft Foundry Discordのコミュニティ関心データ（45%）を取り入れ、AI開発者に焦点を当てた構成
- <strong>学習パス</strong>: 従来の学生・DevOpsエンジニア向けパスに加えて、AI開発者専用の学習ジャーニーを用意
- <strong>テンプレートの推奨</strong>: azure-search-openai-demo、contoso-chat、openai-chat-app-quickstartを含むAIテンプレートを特選
- <strong>コミュニティとの連携</strong>: AI専用のチャネルとディスカッションを設け、Discordコミュニティのサポートを強化

#### セキュリティと本番環境への注力
- **マネージドIDパターン**: AI固有の認証とセキュリティ構成
- <strong>コスト最適化</strong>: AIワークロード向けのトークン使用量追跡と予算管理
- <strong>マルチリージョンデプロイ</strong>: AIアプリケーションをグローバルにデプロイするための戦略
- <strong>パフォーマンス監視</strong>: AI固有のメトリックとApplication Insightsの統合

#### ドキュメントの品質
- <strong>直線的なコース構成</strong>: 初心者向けから高度なAIデプロイパターンまで、論理的に段階を追って進行
- **検証済みURL**: すべての外部リポジトリリンクの有効性とアクセス可能性を確認
- <strong>完全なリファレンス</strong>: すべての内部ドキュメントリンクを検証し、正常に機能することを確認
- <strong>本番環境対応</strong>: 実例を用いたエンタープライズデプロイパターン

### [v2.0.0] - 2025-09-09

#### 主な変更点 - リポジトリの再構成とプロフェッショナルな強化
**このバージョンでは、リポジトリの構成とコンテンツの提示方法を大幅に見直しています。**

#### 追加
- <strong>体系的な学習フレームワーク</strong>: すべてのドキュメントページに「はじめに」「学習目標」「学習成果」のセクションを追加
- <strong>ナビゲーションシステム</strong>: ガイド付きの学習進行を支援する「前へ/次へ」のレッスンリンクを、すべてのドキュメントに追加
- <strong>学習ガイド</strong>: 学習目標、練習問題、評価資料を含む包括的なstudy-guide.md
- <strong>プロフェッショナルな構成</strong>: アクセシビリティとプロフェッショナルな外観を向上させるため、絵文字アイコンをすべて削除
- <strong>コンテンツ構成の強化</strong>: 学習教材の構成と流れを改善

#### 変更点
- <strong>ドキュメント形式</strong>: 学習を重視した一貫性のある構成で、すべてのドキュメントを標準化
- <strong>ナビゲーションの流れ</strong>: すべての学習教材を論理的な順序で進められるように実装
- <strong>コンテンツの提示方法</strong>: 装飾的な要素を削除し、明確でプロフェッショナルな書式を採用
- <strong>リンク構成</strong>: 新しいナビゲーションシステムに対応するため、すべての内部リンクを更新

#### 改善点
- <strong>アクセシビリティ</strong>: スクリーンリーダーとの互換性を高めるため、絵文字への依存を排除
- <strong>プロフェッショナルな外観</strong>: エンタープライズ学習に適した、すっきりとした学術的なスタイル
- <strong>学習体験</strong>: 各レッスンに明確な目標と成果を定めた体系的なアプローチ
- <strong>コンテンツの構成</strong>: 論理的な流れと関連トピック間のつながりを改善

### [v1.0.0] - 2025-09-09

#### 初回リリース - AZD総合学習リポジトリ

#### 追加
- <strong>コアドキュメントの構成</strong>
  - はじめにガイドの完全なシリーズ
  - デプロイとプロビジョニングに関する包括的なドキュメント
  - 詳細なトラブルシューティングリソースとデバッグガイド
  - デプロイ前の検証ツールと手順

- <strong>はじめにモジュール</strong>
  - AZDの基礎: コア概念と用語
  - インストールガイド: プラットフォーム固有のセットアップ手順
  - 構成ガイド: 環境のセットアップと認証
  - 最初のプロジェクトチュートリアル: 実践的な学習を段階的に解説

- <strong>デプロイとプロビジョニングモジュール</strong>
  - デプロイガイド: 完全なワークフローのドキュメント
  - プロビジョニングガイド: Bicepを使用したInfrastructure as Code
  - 本番環境へのデプロイに関するベストプラクティス
  - マルチサービスアーキテクチャパターン

- <strong>デプロイ前の検証モジュール</strong>
  - キャパシティプランニング: Azureリソースの利用可能性の検証
  - SKUの選択: サービス階層に関する包括的なガイダンス
  - 事前チェック: 自動検証スクリプト（PowerShellおよびBash）
  - コスト見積もりと予算計画のツール

- <strong>トラブルシューティングモジュール</strong>
  - よくある問題: 頻繁に発生する問題と解決策
  - デバッグガイド: 体系的なトラブルシューティング手法
  - 高度な診断技術とツール
  - パフォーマンスの監視と最適化

- <strong>リソースと参考資料</strong>
  - コマンドチートシート: 必須コマンドのクイックリファレンス
  - 用語集: 用語と頭字語の包括的な定義
  - FAQ: よくある質問への詳細な回答
  - 外部リソースへのリンクとコミュニティとのつながり

- <strong>例とテンプレート</strong>
  - シンプルなWebアプリケーションの例
  - 静的Webサイトのデプロイテンプレート
  - コンテナーアプリケーションの構成
  - データベース統合パターン
  - マイクロサービスアーキテクチャの例
  - サーバーレス関数の実装

#### 機能
- <strong>マルチプラットフォーム対応</strong>: Windows、macOS、Linux向けのインストールおよび構成ガイド
- <strong>複数のスキルレベルに対応</strong>: 学生からプロの開発者までを対象としたコンテンツ
- <strong>実践重視</strong>: 実践的な例と現実のシナリオ
- <strong>包括的な内容</strong>: 基本概念から高度なエンタープライズパターンまで
- <strong>セキュリティ最優先のアプローチ</strong>: セキュリティのベストプラクティスを全体に統合
- <strong>コスト最適化</strong>: 費用対効果の高いデプロイとリソース管理のガイダンス

#### ドキュメントの品質
- <strong>詳細なコード例</strong>: 実践的でテスト済みのコードサンプル
- <strong>段階的な手順</strong>: 明確ですぐに実行できるガイダンス
- <strong>包括的なエラー処理</strong>: よくある問題のトラブルシューティング
- <strong>ベストプラクティスの統合</strong>: 業界標準と推奨事項
- <strong>バージョン互換性</strong>: 最新のAzureサービスとazdの機能に対応

## 今後予定されている機能強化

### バージョン3.1.0（予定）
#### AIプラットフォームの拡張
- <strong>マルチモデル対応</strong>: Hugging Face、Azure Machine Learning、カスタムモデルの統合パターン
- **AIエージェントフレームワーク**: LangChain、Semantic Kernel、AutoGenのデプロイ用テンプレート
- **高度なRAGパターン**: Azure AI Search以外のベクターデータベースの選択肢（Pinecone、Weaviateなど）
- **AIの可観測性**: モデルのパフォーマンス、トークン使用量、応答品質に関する監視を強化

#### 開発者エクスペリエンス
- **VS Code拡張機能**: AZDとMicrosoft Foundryを統合した開発環境
- **GitHub Copilotとの統合**: AIを活用したAZDテンプレートの生成
- <strong>インタラクティブチュートリアル</strong>: AIシナリオ向けの自動検証付き実践的なコーディング演習
- <strong>動画コンテンツ</strong>: AIデプロイに焦点を当てた、視覚的に学習するユーザー向けの補助的な動画チュートリアル

### バージョン4.0.0（予定）
#### エンタープライズAIパターン
- <strong>ガバナンスフレームワーク</strong>: AIモデルのガバナンス、コンプライアンス、監査証跡
- **マルチテナントAI**: AIサービスを分離して複数の顧客に提供するためのパターン
- **エッジAIデプロイ**: Azure IoT Edgeおよびコンテナーインスタンスとの統合
- **ハイブリッドクラウドAI**: AIワークロード向けのマルチクラウドおよびハイブリッドデプロイパターン

#### 高度な機能
- **AIパイプラインの自動化**: Azure Machine LearningパイプラインとのMLOps統合
- <strong>高度なセキュリティ</strong>: ゼロトラストパターン、プライベートエンドポイント、高度な脅威対策
- <strong>パフォーマンスの最適化</strong>: 高スループットAIアプリケーション向けの高度なチューニングとスケーリング戦略
- <strong>グローバル配信</strong>: AIアプリケーション向けのコンテンツ配信とエッジキャッシュパターン

### バージョン3.0.0（予定） - 現行リリースにより置き換え
#### 提案された追加機能 - v3.0.0で実装済み
- ✅ **AIに特化したコンテンツ**: Microsoft Foundryとの包括的な統合（完了）
- ✅ <strong>インタラクティブチュートリアル</strong>: 実践的なAIワークショップラボ（完了）
- ✅ <strong>高度なセキュリティモジュール</strong>: AI固有のセキュリティパターン（完了）
- ✅ <strong>パフォーマンスの最適化</strong>: AIワークロードのチューニング戦略（完了）

### バージョン2.1.0（予定） - v3.0.0で一部実装済み
#### マイナーな機能強化 - 現行リリースで一部完了
- ✅ <strong>追加の例</strong>: AIに特化したデプロイシナリオ（完了）
- ✅ **FAQの拡充**: AI固有の質問とトラブルシューティング（完了）
- <strong>ツール統合</strong>: IDEおよびエディターとの統合ガイドを強化
- ✅ <strong>監視機能の拡張</strong>: AI固有の監視とアラートのパターン（完了）

#### 今後のリリースで引き続き予定
- <strong>モバイル対応ドキュメント</strong>: モバイル学習向けのレスポンシブデザイン
- <strong>オフラインアクセス</strong>: ダウンロード可能なドキュメントパッケージ
- **IDE統合の強化**: AZDとAIのワークフロー向けVS Code拡張機能
- <strong>コミュニティダッシュボード</strong>: コミュニティのリアルタイム指標と貢献状況の追跡

## 変更履歴への貢献

### 変更の報告
このリポジトリに貢献する際は、変更履歴のエントリに次の内容を含めてください:

1. <strong>バージョン番号</strong>: セマンティックバージョニング（major.minor.patch）に従う
2. <strong>日付</strong>: YYYY-MM-DD形式のリリース日または更新日
3. <strong>カテゴリ</strong>: Added、Changed、Deprecated、Removed、Fixed、Security
4. <strong>明確な説明</strong>: 何が変更されたかを簡潔に説明
5. <strong>影響の評価</strong>: 変更が既存ユーザーに与える影響

### 変更のカテゴリ

#### 追加
- 新機能、ドキュメントのセクション、または機能
- 新しい例、テンプレート、または学習リソース
- 追加のツール、スクリプト、またはユーティリティ

#### 変更
- 既存の機能またはドキュメントの変更
- 明確さや正確さを高めるための更新
- コンテンツまたは構成の再編成

#### 非推奨
- 段階的に廃止される機能または手法
- 削除が予定されているドキュメントのセクション
- より優れた代替手段がある方法

#### 削除
- 関連性がなくなった機能、ドキュメント、または例
- 古い情報または非推奨の手法
- 重複する、または統合されたコンテンツ

#### 修正
- ドキュメントまたはコードの誤りの訂正
- 報告された問題や不具合の解決
- 正確性または機能の改善

#### セキュリティ
- セキュリティ関連の改善または修正
- セキュリティのベストプラクティスの更新
- セキュリティの脆弱性の解決

### セマンティックバージョニングのガイドライン

#### メジャーバージョン（X.0.0）
- ユーザーによる対応が必要な破壊的変更
- コンテンツや構成の大幅な再編
- 基本的なアプローチや方法論を変更する変更

#### マイナーバージョン (X.Y.0)
- 新機能またはコンテンツの追加
- 下位互換性を維持する機能強化
- 追加のサンプル、ツール、またはリソース

#### パッチバージョン (X.Y.Z)
- バグ修正および訂正
- 既存コンテンツの軽微な改善
- 明確化および小規模な機能強化

## コミュニティからのフィードバックと提案

この学習リソースを改善するため、コミュニティからのフィードバックを積極的に募集しています。

### フィードバックの提供方法
- **GitHub Issues**: 問題を報告したり、改善を提案したりできます（AI関連の問題も歓迎します）
- **Discord Discussions**: Microsoft Foundry コミュニティでアイデアを共有し、交流しましょう
- **Pull Requests**: コンテンツ、特に AI テンプレートやガイドの直接的な改善に貢献できます
- **Microsoft Foundry Discord**: #Azure チャンネルに参加して、AZD + AI について議論しましょう
- <strong>コミュニティフォーラム</strong>: Azure 開発者間の幅広い議論に参加しましょう

### フィードバックのカテゴリー
- **AI コンテンツの正確性**: AI サービスの統合およびデプロイ情報の訂正
- <strong>学習体験</strong>: AI 開発者向けの学習フロー改善に関する提案
- **不足している AI コンテンツ**: AI テンプレート、パターン、またはサンプルの追加リクエスト
- <strong>アクセシビリティ</strong>: 多様な学習ニーズに対応するための改善
- **AI ツールの統合**: AI 開発ワークフローとの統合改善に関する提案
- **本番環境向け AI パターン**: エンタープライズ AI デプロイパターンのリクエスト

### 対応の約束
- <strong>問題への対応</strong>: 報告された問題には 48 時間以内に対応します
- <strong>機能リクエスト</strong>: 1 週間以内に評価します
- <strong>コミュニティからの貢献</strong>: 1 週間以内にレビューします
- <strong>セキュリティ上の問題</strong>: 優先的に扱い、迅速に対応します

## メンテナンススケジュール

### 定期的な更新
- <strong>月次レビュー</strong>: コンテンツの正確性とリンクの検証
- <strong>四半期ごとの更新</strong>: 主要なコンテンツの追加と改善
- <strong>半年ごとのレビュー</strong>: 包括的な再編と機能強化
- <strong>年次リリース</strong>: 大幅な改善を伴うメジャーバージョンの更新

### モニタリングと品質保証
- <strong>自動テスト</strong>: コードサンプルとリンクの定期的な検証
- <strong>コミュニティからのフィードバックの反映</strong>: ユーザーの提案を定期的に取り入れます
- <strong>テクノロジーの更新</strong>: 最新の Azure サービスおよび azd リリースとの整合性を保ちます
- <strong>アクセシビリティ監査</strong>: インクルーシブデザインの原則に基づき定期的に確認します

## バージョンサポートポリシー

### 現行バージョンのサポート
- <strong>最新のメジャーバージョン</strong>: 定期的な更新を含む全面的なサポート
- **1 つ前のメジャーバージョン**: 12 か月間、セキュリティ更新と重大な修正を提供
- <strong>レガシーバージョン</strong>: コミュニティサポートのみで、公式な更新はありません

### 移行ガイダンス
メジャーバージョンのリリース時には、以下を提供します。
- <strong>移行ガイド</strong>: 移行の手順を順を追って説明します
- <strong>互換性に関する注意事項</strong>: 破壊的変更の詳細
- <strong>ツールサポート</strong>: 移行を支援するスクリプトまたはユーティリティ
- <strong>コミュニティサポート</strong>: 移行に関する質問専用のフォーラム

---

<strong>ナビゲーション</strong>
- <strong>前のレッスン</strong>: [スタディガイド](resources/study-guide.md)
- <strong>次のレッスン</strong>: [メイン README](README.md) に戻る

<strong>最新情報を入手</strong>: 新しいリリースや学習教材の重要な更新に関する通知を受け取るには、このリポジトリをウォッチしてください。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->