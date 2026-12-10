# マルチエージェントの基礎 - 初めての協調型AIシステムをデプロイする

**章のナビゲーション:**
- **📚 コースのホーム**: [AZD For Beginners](../../README.md)
- **📖 現在の章**: 第5章 - マルチエージェントAIソリューション
- **⬅️ 前へ**: [第4章：インフラストラクチャ](../chapter-04-infrastructure/README.md)
- **➡️ 次へ**: [協調パターン](../chapter-06-pre-deployment/coordination-patterns.md)

> コマンドの説明は、リリース済みの `azd 1.37.2` リファレンスに照らして確認済みです。クラウドへのデプロイは実行していません。

## はじめに

これまでの章では単一のアプリケーションをデプロイし、第2章では単一のAIエージェントをデプロイしました。このレッスンでは次のステップとして、複数の専門エージェントが連携して、1つのエージェントだけではうまく解決できない問題に取り組む <strong>マルチエージェントシステム</strong>, をデプロイします。

初心者にうれしいことに、 **新しいコマンドは必要ありません.** マルチエージェントソリューションも引き続きazdプロジェクトです。これまでどおり `azd init`, `azd up`テストし、 `azd down`できます。ワークフローはまったく同じです。変わるのは、アプリの内部の <em>構成</em> です。

## 学習目標

このレッスンを終えると、次のことができるようになります。
- 「マルチエージェント」の意味と、複雑さを増やす価値がある状況を理解する
- マルチエージェントシステムでよく使われる役割を把握する (オーケストレーター＋専門エージェント)
- 実際に動作するマルチエージェントテンプレートをデプロイする `azd up`
- マルチエージェントアプリを支えるAzureリソースを理解する
- ソリューションを安全に検証、カスタマイズ、削除する方法を把握する

## 学習成果

このレッスンを終えると、次のことができるようになります。
- 単一エージェントとマルチエージェントシステムの違いを説明する
- ツールを使う単一エージェントと、本格的なマルチエージェント設計のどちらを選ぶか判断する
- azdを使ってマルチエージェントテンプレートを最初から最後までデプロイし、テストする
- 各エージェントの実行場所と通信方法を特定する
- 継続的な料金を避けるため、すべてのリソースをクリーンアップする

---

## マルチエージェントシステムとは？

単一のAIエージェントは、1つのモデルと一連の指示、そして (必要に応じて) いくつかのツールで構成されます。対象が明確なタスクには適しています。しかし、タスクが調査、執筆、編集、事実確認へと広がると、すべてを1つのプロンプトに詰め込むことで、エージェントの速度や信頼性が低下し、デバッグも難しくなります。

マルチエージェントシステムは、作業をそれぞれの役割を得意とする専門エージェントに分担させ、オーケストレーターがそれらを連携させます。 <strong>マルチエージェントシステム</strong> ：

```mermaid
graph TD
    User([User request]) --> Orchestrator[Orchestrator Agent<br/>Plans and routes the work]
    Orchestrator --> Researcher[Researcher Agent<br/>Gathers facts]
    Orchestrator --> Writer[Writer Agent<br/>Drafts content]
    Orchestrator --> Editor[Editor Agent<br/>Reviews and refines]
    Researcher --> Orchestrator
    Writer --> Orchestrator
    Editor --> Orchestrator
    Orchestrator --> Result([Final answer])
```

### 必ず登場する2つの役割

| 役割 | 役目 | 例 |
|------|-----|---------|
| <strong>オーケストレーター</strong> | 次に何をするかを *決定し、* エージェント間で作業を振り分ける | 「まず調査し、次に執筆し、その後編集する」 |
| <strong>専門エージェント</strong> | 特定の作業を1つ担当し、結果を返す | 事実の収集だけを行う「調査担当」 |

### 本当に複数のエージェントが必要ですか？

まずはシンプルに始めましょう。マルチエージェントを検討するのは、次のいずれかに当てはまる <strong>場合に</strong> 限ります。

- ✅ タスクに、 <strong>異なる指示を使うことで効果が高まる</strong> 個別の段階がある (調査と執筆とレビュー)
- ✅ 時間を節約するために、専門エージェントを <strong>並列で</strong> 実行したい
- ✅ 手順ごとに、 <strong>異なるツールやデータソースが必要</strong>
- ✅ 各手順を **個別にテスト、デバッグできる必要がある**

タスクが単一の質疑応答や簡単なツール呼び出しなら、ツールを使う <strong>単一エージェント</strong> (（第2章）) のほうがシンプルで安価、運用も簡単です。

> **初心者向けのヒント:** 「エージェントが多い」ことは「優れている」ことを意味しません。エージェントを増やすたびに、遅延やコストが増え、新たな監視対象も増えます。問題を明確に分割できる場合にだけ、エージェントを追加しましょう。

---

## Azureでマルチエージェントを構築する2つの方法

| アプローチ | 概要 | 最適な用途 |
|----------|-----------|----------|
| **単一エージェント＋ツール** | 関数を呼び出す1つのFoundryエージェント/ツール | シンプルなワークフロー、入門 |
| <strong>複数の協調エージェント</strong> | オーケストレーターを備えた複数のエージェント | 明確に分かれた段階、並列作業、専門化 |

このレッスンでは、 <strong>すぐに使えるテンプレート</strong>, を使って2つ目のアプローチに取り組み、独自のものを構築する前に、実際のマルチエージェントシステムが動作する様子を確認します。

---

## 実践：動作するマルチエージェントアプリをデプロイする

ここでは **Contoso Creative Writer**, をデプロイします。これは調査、製品、執筆、編集の各エージェントを連携させて記事を作成する、公式のAzureサンプルです。始める前に、 [サンプルの前提条件と費用](https://github.com/Azure-Samples/contoso-creative-writer#azure-account-requirements)を確認してください。モデルクォータ、Azure AI Search、Bing Groundingへのアクセス、Python、Docker、Bash互換のフックが必要です。モデルとリージョンの利用可否はサブスクリプションによって異なります。特定のリージョンを選んでもデプロイが保証されるわけではありません。

### ステップ1：テンプレートを初期化する

```bash
# Create a working folder
mkdir creative-writer && cd creative-writer

# Initialize from the official multi-agent template
azd init --template Azure-Samples/contoso-creative-writer .
```

> マルチエージェントテンプレートは、いつでも [Awesome AZD AIギャラリー](https://azure.github.io/awesome-azd/?tags=ai)で探せます。初心者向けの他の選択肢には、 `get-started-with-ai-agents` と `azure-ai-travel-agents`.

### ステップ2：認証する

```bash
# Required for azd workflows
azd auth login

# Also required by this sample's Azure CLI hooks
az login
```

### ステップ3：環境を確認する

```bash
# init normally creates/selects an environment; confirm it before proceeding
azd env list
# Only if you need an additional environment:
# azd env new dev
```

### ステップ4：プレビューしてからデプロイする

```bash
# See what will be created before spending anything (recommended)
azd provision --preview

# Provision infrastructure and deploy all agents in one step
azd up
```

`azd up` は、不足しているサブスクリプションとリージョンの設定を求めた後、リソースをプロビジョニングしてアプリケーションをデプロイします。プレビューではクォータは確保されず、成功も保証されません。また、プロビジョニングのプレビュー中にもテンプレートのフックが実行されることがあるため、事前に確認してください。 <strong>サービスのデプロイ</strong> (モデルのプロビジョニングではありません):

```bash
azd deploy --timeout 1800
```

タイムアウトしてもazdの待機が止まるだけで、Azureでのデプロイはキャンセルされません。再試行する前にリソースの状態を確認してください。

> **コストと容量に関する注意:** マルチエージェントアプリは、クォータを消費しコストが発生するAIモデルをデプロイします。 `azd up` でモデルクォータのエラーが発生した場合は、 [AIのトラブルシューティング](../chapter-07-troubleshooting/ai-troubleshooting.md) でリージョンとクォータの解決方法を確認し、第6章の [容量計画](../chapter-06-pre-deployment/capacity-planning.md).

---

## デプロイしたものを理解する

このような一般的なマルチエージェントアプリでは、上の図に示した役割に直接対応する一連のAzureリソースがプロビジョニングされます。

| リソース | 用途 |
|----------|----------------|
| **Microsoft Foundry / モデル** | 各エージェントが使用する言語モデルをホストする |
| **Azure AI Search** | 調査エージェントが根拠のあるデータを検索できるようにする |
| **Container Apps** (または App Service) | オーケストレーターとエージェントのコードをホストする |
| **Cosmos DB** (一部のサンプルで使用) | エージェント間で共有する状態を保存する/エージェント間で受け渡すメモリ |
| **Application Insights** | リクエストをトレースする <em>エージェント</em> 全体の流れをデバッグできるようにする |

### エージェント同士の通信方法

azdのマルチエージェントサンプルでは、ほとんどの場合、 <strong>オーケストレーターはアプリケーションコード内で実行されます</strong> (たとえば、Semantic KernelやMicrosoft Agent Frameworkなどのフレームワークを使用します)。オーケストレーターは各専門エージェントを順番に呼び出し、結果を渡して、最終的な回答をまとめます。エージェントは次の方法でコンテキストを共有します。

- **関数／/ツール呼び出し** — オーケストレーターが専門エージェントを呼び出し、結果を受け取る
- <strong>共有メモリ</strong> — データベースに (（多くの場合はCosmos DB）) 両方のエージェントが読み取れる状態を保持する
- **メッセージ／/イベント** — 疎結合にする場合、エージェントはキューまたはService Busを介して通信する

> **デバッグにおける重要性:** 各手順が独立しているため、Application Insightsで、 <em>どの</em> エージェントが遅いのか、失敗したのかを確認できます。これこそ、作業をエージェント間で分割する大きな理由です。

---

## デプロイを検証する

次に進む前に、システムが実際に動作していることを確認してください。

```bash
# Show the deployed endpoints
azd show

# Open the app's monitoring dashboard
azd monitor

# Open Application Insights Logs (not a terminal log stream)
azd monitor --logs
```

次に、 `azd show` からアプリのURLを開き、短い記事を作成するようリクエストします。サンプルのデバッグビューでエージェントのワークフローを確認します。Application Insightsのトランザクション検索で個々の手順を確認できるのは、サンプルがそれらを計測し、相関付けている場合に限られます。azdがエージェントのスパンを自動で追加することはありません。

**成功の基準:**
- ✅ `azd show` アクセス可能なエンドポイントが表示される
- ✅ リクエストに対して、複数の段階を経たことが明確に分かる結果が返る
- ✅ デバッグビューに複数のエージェント手順が表示される。トレースが有効な場合は、取り込み後に対応するテレメトリを確認する

---

## カスタマイズ：エージェントを追加または調整する

各エージェントは指示とツールで構成されているため、カスタマイズは難しくありません。

1. <strong>テンプレート内でエージェント定義を見つける</strong> 。 (多くの場合、 `prompts/`, `agents/`または `*.prompty` ファイル一式にあります。).
2. <strong>エージェントの指示を調整する</strong> — たとえば、編集エージェントに特定の文体や文字数を守るよう指示します。
3. <strong>コードだけを再デプロイする</strong> (インフラストラクチャに変更はありません):

   ```bash
   azd deploy
   ```

独自の *Foundryエージェントプロジェクトをさらに活用するには、空の別ディレクトリで、AZD 1.37.0以降とGAバンドルを使用してください。* 独自のFoundryエージェントプロジェクト

```bash
azd ext install microsoft.foundry
azd ai agent init
azd up
azd ai agent invoke      # test, with response timing
```

詳しくは、 [GAホスト型エージェントのチュートリアル](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) で、Agent Inspectorによるローカルテスト、リモートコードのデプロイ、クリーンアップの責任について確認してください。 [AZD AI CLIリファレンス](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) では、別途提供される評価機能の拡張、最適化、エージェントの削除についても説明しています。

---

## クリーンアップ

マルチエージェントアプリは、料金が発生する複数のサービスを実行します。使い終わったら、すべて削除してください。

```bash
# Review the resources and confirm deletion interactively
azd down
```

削除は元に戻せません。使い捨ての検証環境では、 `azd down --force --purge` 削除と、対応しているソフト削除済みリソースの完全消去確認をスキップします。完全消去は、対応している場合でも取り消せず、完全消去保護によってブロックされることがあります。ソフト削除は、名前を再利用する際の問題であり、それだけで料金が継続している証拠にはなりません。クリーンアップ後にリソースが残っていないか、課金状況を確認してください。/名前の再利用に関する問題であり、それだけで継続課金の証拠にはなりません。クリーンアップ後に、リソースの残存と課金状況を確認してください。

既存のFoundryプロジェクトに対してホスト型エージェントも初期化した場合、 `azd down` そのプロジェクトのエージェントやその他のリソースはそのまま残ります。自分が個別に所有する不要なリソースだけを削除してください。AZD環境で新しいFoundryプロジェクトを作成した場合は、 `azd down` リソースグループとその中のすべてを削除します。

---

## 本番環境のマルチエージェントシステムに関する注意

このリポジトリにある [Retail Multi-Agent Solution](../../examples/retail-scenario.md) は、 <strong>アーキテクチャの設計指針</strong>, であり、1つのコマンドで使えるテンプレートではありません。本番用の小売システムをどのように <em>構築するかを</em> 説明したもので、 (完全な実装には相当な作業が必要であることも明記しています。)設計の参考資料として活用してください。 <em>このサンプルを使って動作するものをデプロイした</em> 後に、本番環境の課題である、 (回復性、コスト、監視、ガバナンス)については、 [第8章：本番環境のAI運用プラクティス](../chapter-08-production/production-ai-practices.md).

---

## まとめ

- マルチエージェントシステムは、オーケストレーターが連携させる専門エージェント間で作業を分担します。
- タスクに明確な段階や並列処理がある場合、または手順ごとに異なるツールが必要な場合に限って使いましょう。そうでなければ、単一エージェントを選びましょう。
- azdのワークフローは変わりません。 `azd init` → `azd up` → テスト → `azd down`.
- のような実際のテンプレートを使えば、 `contoso-creative-writer` 動作するマルチエージェントアプリを今すぐ確認し、カスタマイズできます。
- エージェント全体を通じたApplication Insightsのトレースは、マルチエージェント設計の実用上の大きな利点の1つです。

---

## 🔗 ナビゲーション

| 方向 | レッスン |
|-----------|--------|
| <strong>前へ</strong> | [第4章：インフラストラクチャ](../chapter-04-infrastructure/README.md) |
| <strong>次へ</strong> | [協調パターン](../chapter-06-pre-deployment/coordination-patterns.md) |

## 📖 関連リソース

- [AIエージェントガイド](../chapter-02-ai-development/agents.md)
- [協調パターン](../chapter-06-pre-deployment/coordination-patterns.md)
- [本番環境のAI運用プラクティス](../chapter-08-production/production-ai-practices.md)
- [AIのトラブルシューティング](../chapter-07-troubleshooting/ai-troubleshooting.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->