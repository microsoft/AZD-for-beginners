# 5. テンプレートをカスタマイズする

[!TIP]
> **このモジュールを終えると、次のことができるようになります:**

    - [ ] Distinguish configuration changes from application implementation
    - [ ] Plan a grounded retrieval customization
    - [ ] Enable and inspect tracing without unnecessarily capturing sensitive content
    - [ ] Locate and run the sample's current evaluation and red-teaming tests
    - [ ] **Lab 5:** Build a customization and validation plan

---

## 5.1 ベースラインを確立する

初期化済みの [AI エージェントを使ってみる](https://github.com/Azure-Samples/get-started-with-ai-agents) 前のモジュールで使用したリポジトリを使います。変更を加える前に、テンプレートのリビジョン、AZD のバージョン、選択した環境、モデルのデプロイ、動作確認済みのサンプル質問を記録してください。

このサンプルはエージェントを活用したチャットアプリケーションを実装しています。 <strong>では</strong> 環境変数を設定したり、追加の指示ファイルを保存したりするだけで、2 つのエージェントを使う小売システムになるわけではありません。エージェントの追加、ツールハンドラー、ルーティング、認可、データアクセスにはアプリケーションコードが必要です。

Foundry で、現在デプロイされているエージェントの指示とツールを確認します。事実に関する質問、情報検索に関する質問、サンプルデータでは回答できない質問をそれぞれ 1 つずつテストしてください。流暢な回答が正しいと思い込まず、実際のソース文書と照合して引用を確認してください。

## 5.2 ナレッジ検索をカスタマイズする

このテンプレートは、ファイルベースの検索と、オプションの Azure AI Search 統合をサポートしています。インデックス作成とツールの構成については、 [最新の AI Search ガイド](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/ai_search.md) に従ってください。

```bash
# Infrastructure settings; these can add charges
azd env set USE_AZURE_AI_SEARCH_SERVICE true
azd provision --preview
azd up
```

サービスを有効にすることは、検索の準備の一部にすぎません。独自のデータをアップロードする前に、次のことを行ってください。

1. 文書を使用する権限があることを確認し、機密情報を削除します。
2. お使いのリージョンでサポートされている埋め込みモデルを選択し、互換性のあるバージョン、デプロイの種類、ベクトル次元を設定します。
3. 作成して/サンプルの文書化された手順に従ってインデックスにデータを投入します。
4. そのインデックスを使用するよう、エージェントの検索ツールを構成します。
5. 検索、引用、認可、および関連する文書が存在しない場合の動作をテストします。

次のモデルから `text-embedding-3-small` 別の埋め込みモデルに切り替える場合は、次元を確認し、必要に応じてベクトルを再構築して/インデックスを再作成してください。 `retail-products` のような名前は、実装済みのカタログでもアクセス制御ポリシーでもありません。

## 5.3 トレースと監視

次のガイドに従ってください。 [サンプルの可観測性ガイド](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#tracing-and-monitoring)。必要な Application Insights リソースと接続がすでに存在することを確認してください。インフラストラクチャ設定を変更する場合は、 `azd up`.

```bash
azd env set ENABLE_AZURE_MONITOR_TRACING true
azd up
```

テストリクエストを送信し、Container App のアプリケーションログと Foundry のエージェントのトレースビューを確認します。レイテンシ、ツール呼び出し、エラー、およびリクエストとトレースの相関関係を確認してください。デプロイに成功しただけでテレメトリが接続されていると思い込まないでください。

次を `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` 同意、編集による機密情報の除去、保持期間、アクセス制御を明示的に確認していない場合は、無効のままにしてください。通常のアプリケーションログが無害に見えても、トレースには機密性の高いツール引数や文書の内容が含まれることがあります。

## 5.4 エージェントの評価

サンプルの評価エントリーポイントは現在 [`tests/test_evaluation.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_evaluation.py)であり、 `evals/` ディレクトリではありません。サンプルのルートから、文書化された要件を満たす Python 環境を使用してください。

```bash
python -m pip install -r src/requirements.txt
pytest tests/test_evaluation.py -s
```

実行する前に、 [評価の前提条件](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md)を満たしてください。テストは、選択した `.azure/<environment>/.env`から構成を読み込みます。意図した環境が選択されていることを確認してください。重要な入力には次のものがあります。

- `AZURE_EXISTING_AIPROJECT_ENDPOINT`
- `AZURE_EXISTING_AGENT_ID`。現在のサンプルで指定されている形式を使用します (レビュー済みのバージョンでは、 `agent_name:agent_version`)
- `AZURE_AI_AGENT_DEPLOYMENT_NAME`を判定モデルのデプロイとして使用します

テストを確認し、評価器の選択、しきい値、必要なロール、モデルのコストを把握してください。実行が完了しても、品質ゲートを通過したとは限りません。スコア、失敗したケース、/エラーになったケース、およびリンク先の Foundry の結果を確認してください。

### 独立した AZD Evaluations 拡張機能

上記の Python テストは、 <strong>サンプル固有のワークフロー</strong>. です。オプションの `azure.ai.evaluations` 拡張機能は別のワークフローであり、独自の `evals/azure.eval.yaml` 構成を使用します。別途インストールする必要があり、一般提供されている `microsoft.foundry` 1.0 バンドルには含まれていません。

```bash
azd extension install azure.ai.evaluations
azd ai eval --help
```

拡張機能を完全にセットアップする方法については、 [評価ワークフローと移行](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-08-production/production-ai-practices.md)を参照してください。Agents 拡張機能 beta.22 以降では、削除された `azd ai agent eval` コマンドを使用しないでください。Evaluations 拡張機能をインストールしても、サンプルの Python テストが変換されたり、評価構成が自動的に作成されたりすることはありません。

独立した <strong>一般提供のホスト型エージェント演習</strong>, を行う場合は、このワークショップのサンプルとは別の空のフォルダーを使用し、 [Foundry のローカルからクラウドへのウォークスルー](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)に従ってください。この手順では AZD 1.37.0 以降、 `microsoft.foundry` バンドル、Python 3.13 以降、最新の uv を使用します。 `azure.yaml`を確認し、Agent Inspector でローカルテストを行い、リモートの Foundry ビルド用にソースをデプロイして、/を生成します。構成する前にデータセットとルーブリックを確認してください。 `azd ai eval init --name quality`このサンプルのテストを置き換えたり、バンドルをインストールするとホスティングモデルが変わると思い込んだりしないでください。

## 5.5 AI レッドチームテストと継続的評価

現在のサンプルには [`tests/test_red_teaming.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_red_teaming.py)が用意されています。実行する前に、前提条件を満たし、対象とコストを確認してください。

```bash
pytest tests/test_red_teaming.py -s
```

許可されたテスト環境と合成データを使用してください。生成された攻撃と結果を確認してください。このスキャンを行っても、アプリケーションの安全性やコンプライアンスが確立されるわけではありません。

この [可観測性ガイド](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#continuous-evaluation) では、コンテナーの起動時に構成する継続的評価についても説明しています。これは生成されたテストトラフィックではなく、実際のユーザーインタラクションを評価します。また、評価器のサポート状況はリージョンによって異なります。インタラクションがなければ評価結果もありません。すべてのデプロイで既定値が同じだと思い込まず、インストールされているサンプルのバージョンと評価器の構成を確認してください。

認証は評価とは別です。サンプルで文書化されている ID と/アクセスの設定に従ってください。公開エンドポイントの保護に利用できる、文書化された「基本認証へのフォールバック」はありません。

## 5.6 設計演習: 小売向けカスタマイズ

> [!WARNING]
> **設計演習であり、デプロイ済みの構成ではありません**

    The workshop does not provide a complete Shopper/Loyalty multi-agent implementation. Do not claim that additional agents, models, catalogs, or policies exist until you have implemented and verified them.

次の点を含む短い計画を作成してください。

| 領域 | 決定事項と収集する根拠 |
|------|----------------------------------|
| エージェントの役割 | まず 1 つのエージェントから始めるか、買い物客とロイヤルティ用のエージェントを分け、ルーティングロジックを用意する理由を説明する |
| データ | 合成カタログと/特典データセットを定義し、更新の責任者を明確にする |
| ツール | まず読み取り専用のハンドラーを実装し、書き込みを行う場合は認可と検証の方法を明記する |
| モデル | 利用可能なモデルの/バージョンを選択し、/SKU の組み合わせとクォータを確認する。使用しないモデルのプロビジョニングは避ける |
| 検索 | インデックス作成、埋め込み次元、引用、文書単位のアクセス制御を定義する |
| 評価 | 期待される回答、サポート対象外の質問、ツールの使用、安全性に関するケースを、明示的なしきい値とともに追加する |
| 運用 | テレメトリ、レイテンシ、/エラーバジェット、コスト上限、クリーンアップの責任者を定義する |

保存しても `custom-agents/shopper-agent-instructions.md` サンプルがそれを読み込むわけではありません。/エージェントを作成するアプリケーションコードを見つけ、レビュー済みの指示をそこに接続し、テストの前に結果として得られるエージェントのバージョンを確認してください。指示を追加しても、実装していないデータやツールへのアクセス権は付与されません。

変更は一度に 1 つずつ適用し、影響を受けるコンポーネントを再デプロイして、ベースラインの質問と評価を再実行してください。比較用に動作するリビジョンを保持してください。アーキテクチャの参考として、次を参照してください。 [小売向けブループリント](https://github.com/microsoft/AZD-for-beginners/blob/main/examples/retail-scenario.md)こちらも完全な小売アプリケーションではありません。

> [!NOTE]
> **このラボを終えると、次のものができているはずです**

    - [ ] A documented customization scope and cost/region checks
    - [ ] Evidence that retrieval and tracing work for your selected environment
    - [ ] Reviewed evaluation/red-teaming results, or a clear explanation of unmet prerequisites
    - [ ] A list of missing implementation work rather than a claim of automatic production readiness

続けて [インフラストラクチャを削除する](6-Teardown-Infrastructure.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->