# 例 — 英語の原文と Azure サンプル

これらは学習用サンプルであり、本番環境での使用が認定されたアプリケーションではありません。各
サンプルの前提条件、制限事項、費用、クリーンアップ手順を確認してから
コマンドを実行してください。Azure の利用可否とクォータは、ご利用のサブスクリプションで確認してください。

- [コースのホーム](../README.md)
- [インストール](../docs/chapter-01-foundation/installation.md)
- [トラブルシューティング](../docs/chapter-07-troubleshooting/common-issues.md)

## ローカルに実際に存在するもの

ここには **4 つのアプリケーションサンプル** と **1 つのインフラストラクチャのひな型**:

| サンプル | ローカル実装 | 学習内容 | レベル |
|---|---|---|---|
| [シンプルな Flask API](../../../examples/container-app/simple-flask-api) | Flask CRUD API、Dockerfile、Bicep、 `azure.yaml` | コンテナーのデプロイ、プローブ、ログ | 初級 |
| [2 サービスのマイクロサービス](../../../examples/container-app/microservices) | Node.js ゲートウェイと読み取り専用の Python 製商品サービス、Dockerfile、Bicep、 `azure.yaml` | 内部 HTTPS 通信、個別のスケーリング | 中級 |
| [データベースアプリ](../../../examples/database-app) | Flask 読み取り API、Azure SQL、App Service、Bicep、 `azure.yaml` | SQL 接続、初期化、ログ | 中級 |
| [Azure OpenAI チャット](../../../examples/azure-openai-chat) | ローカル Python CLI、Azure OpenAI と Key Vault の Bicep、インフラストラクチャのみ `azure.yaml` | モデルのプロビジョニング、チャット履歴、トークン数の見積もり | 中級 |
| [小売インフラストラクチャ](../../../examples/retail-multiagent-arm-template) | ARM テンプレート、パラメーター、Bash デプロイスクリプト。 **hello-world コンテナーのみ** | 将来のマルチエージェントアプリケーション向けインフラストラクチャ | 上級 |

この [小売シナリオ](retail-scenario.md) は <strong>アーキテクチャの設計図であり</strong>, 、
完全なマルチエージェント実装ではありません。小売エージェントのコード、チャットフロントエンド、ルーター
API、検索データパイプライン、評価 CLI、自動フェールオーバー、本番環境向けの
強化は含まれていません。これらは個別に設計、構築、テストする必要があります。

この [マイクロサービスの概要](microservices/README.md) は、実行可能な
2 サービスのサンプルを示すもので、別のデプロイディレクトリではありません。

## 推奨される学習手順

1. Flask API をデプロイし、 `/health` と CRUD 操作を確認します。
2. データベースアプリをデプロイし、シード済みの 5 つの商品を確認します。
3. 2 サービスのサンプルをデプロイし、ゲートウェイから商品へのリクエストを確認します。
4. チャットのリソースをプロビジョニングし、対話型 CLI を <strong>ローカルで</strong>.
5. 実行中のサンプルを完了してから、小売の設計図を学習します。

前提条件の確認と検証を含め、アプリケーションサンプルごとにおよそ 30～60 分を
見込んでください。小売の実装は別個の開発プロジェクトであり、
30 分のワークショップではありません。そのアーキテクチャを読むには約 2～3 時間かかります。実装
と本番運用への準備には、ガイドに示された参考値の
80～120 時間を大幅に超える時間がかかる場合があります。

## クイックスタート

最初のコンテナーサンプルを実行するには、リポジトリのルートから次を実行します。

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

期待される結果: HTTP 200 と、次の内容を含む JSON `"status": "healthy"`.
ローカルでコンテナーをビルドするには、Docker が起動している必要があります。

チャットについては、 [チャットの README](azure-openai-chat/README.md)に従ってください。
`azd provision`、Key Vault から API キーを現在のシェルに読み込み、
`src/requirements.txt`をインストールして、 `python src/chat.py`を実行します。ホスト型チャットサービスはありません。

小売については、 [ARM ガイド](retail-multiagent-arm-template/README.md).
を使用してください。 `azure.yaml` はなく、 <strong>デプロイも</strong> 削除もされません。 `azd up`/`azd down`.

## 費用と制限事項

- すべてのデプロイで、課金対象の Azure リソースが作成されます。ゼロへのスケールは
  アプリのコンピューティングにのみ適用され、レジストリ、データベース、ストレージ、検索、ログの費用はなくなりません。
- 正確な料金は、リージョン、通貨、トラフィック、モデルの/SKU、保持期間によって異なります。
  デプロイ前に [Azure 料金計算ツール](https://azure.microsoft.com/pricing/calculator/)
  を使い、Azure Cost Management で予算を設定してください。
- Flask CRUD のデータはメモリ内にあり、既定ではワーカー数 1、レプリカ数最大 1 に制限されています。
  再起動またはゼロへのスケールでデータは失われます。永続ストレージではありません。
- 商品マイクロサービスが公開するのは GET エンドポイントのみです。注文サービス、ユーザー
  サービス、データベース、Service Bus、C#、Go の実装は含まれていません。
- Application Insights リソースによって、すべてのアプリケーションが自動的に計測されるわけではありません。
  実際に出力されるテレメトリについては、各サンプルを参照してください。
- サンプルにはアプリケーション認証が実装されていません。本番環境に移行する前に、ID、認可、
  永続ストレージ、ネットワーク制御、テスト、運用手順を追加してください。

## 外部の Azure サンプル — 個別にクローン

これらのリンクは、別個のリポジトリへの参照であり、 **ローカルのサンプルではありません。**.
セットアップ手順、実装、依存関係、費用は、それぞれのリポジトリのメンテナーが管理しています。

| サンプル | 内容 |
|---|---|
| [Node.js + MongoDB の ToDo](https://github.com/Azure-Samples/todo-nodejs-mongo) | データベースを使った Node.js アプリケーション |
| [C# + SQL の ToDo](https://github.com/Azure-Samples/todo-csharp-sql) | C# と Azure SQL |
| [Static Web Apps + Functions](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) | C による静的フロントエンド# Functions と SQL |
| [Python Functions + MongoDB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) | Python のサーバーレスアプリケーション |
| [Container Apps のストア API](https://github.com/Azure-Samples/container-apps-store-api-microservice) | コンテナー化されたストアのバックエンド |
| [AI チャットのクイックスタート](https://github.com/Azure-Samples/get-started-with-ai-chat) | AI チャットアプリケーション |
| [AI エージェントのクイックスタート](https://github.com/Azure-Samples/get-started-with-ai-agents) | エージェントアプリケーション |
| [検索 + OpenAI のデモ](https://github.com/Azure-Samples/azure-search-openai-demo) | 検索と引用を使った RAG |
| [Contoso Chat](https://github.com/Azure-Samples/contoso-chat) | 会話型 AI のサンプル |
| [Container Apps 上の Java](https://github.com/Azure-Samples/java-on-aca) | Java マイクロサービス |

次の場所で、さらに多くのプロジェクトをご覧ください: [AZD テンプレートギャラリー](https://azure.github.io/awesome-azd/).
外部プロジェクトが `azd` に対応していると、最新の README を確認せずに判断しないでください。

## リポジトリの構成

```text
examples/
├── azure-openai-chat/               # Local CLI + model infrastructure
├── container-app/
│   ├── simple-flask-api/            # Single Flask API
│   └── microservices/               # Gateway + read-only product service
├── database-app/                    # Flask + Azure SQL on App Service
├── microservices/README.md          # Navigation to the canonical example
├── retail-multiagent-arm-template/  # Infrastructure scaffold only
└── retail-scenario.md               # Architecture blueprint
```

このインデックスが案内している共通の `configurations/`, `scripts/`ディレクトリやテストディレクトリは
ありません。実際のファイルと任意の拡張アイデアは、それぞれのガイドに記載されています。

## クリーンアップ

4 つの AZD サンプルでは、選択したサンプルディレクトリから次を <strong>実行してください</strong>:

```bash
azd down
```

削除確認のプロンプトを確認してください。小売については、ARM ガイドの手順に従い、自分で作成した専用のリソースグループ
のみを削除してください。クリーンアップ後に Azure Cost Management を確認してください。
請求データの反映には時間がかかる場合があります。

## コントリビューション

各アプリケーションサンプルには、ソース、インフラストラクチャ、デプロイ構成、実行可能なセットアップと
検証手順、制限事項、クリーンアップ手順を含めてください。
アーキテクチャのみの資料や未完成のコード片は、明確にその旨を表示してください。
デプロイ、機能、運用の各テストを行わずに、本番運用の準備ができていると主張しないでください。

[よくある質問](../resources/faq.md) · [学習ガイド](../resources/study-guide.md) ·
[問題を報告する](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->