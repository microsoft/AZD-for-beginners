# 例 — 英語のソースと Azure サンプル

これらは学習用サンプルであり、本番環境向けに認定されたアプリケーションではありません。各
例の前提条件、制限事項、費用、クリーンアップ手順を確認してから、
コマンドを実行してください。Azure の利用可能状況とクォータは、ご利用のサブスクリプションで確認してください。

- [コースホーム](../README.md)
- [インストール](../docs/chapter-01-foundation/installation.md)
- [トラブルシューティング](../docs/chapter-07-troubleshooting/common-issues.md)

## ローカルに実際に存在するもの

ここには **4 つのアプリケーションサンプル** と **1 つのインフラストラクチャのひな型**:

| 例 | ローカル実装 | 学習内容 | レベル |
|---|---|---|---|
| [シンプルな Flask API](../../../examples/container-app/simple-flask-api) | Flask CRUD API、Dockerfile、Bicep、 `azure.yaml` | コンテナーのデプロイ、プローブ、ログ | 初級 |
| [2 サービスのマイクロサービス](../../../examples/container-app/microservices) | Node.js ゲートウェイと読み取り専用の Python 製品サービス、Dockerfile、Bicep、 `azure.yaml` | 内部 HTTPS 通信、個別スケーリング | 中級 |
| [データベースアプリ](../../../examples/database-app) | Flask 読み取り API、Azure SQL、App Service、Bicep、 `azure.yaml` | SQL 接続、初期化、ログ | 中級 |
| [Azure OpenAI チャット](../../../examples/azure-openai-chat) | ローカルの Python CLI、パスワードレスの Foundry アカウント/プロジェクト/モデル用 Bicep、インフラストラクチャのみ `azure.yaml` | Entra 認証、v1 Responses、チャット履歴 | 中級 |
| [小売インフラストラクチャ](../../../examples/retail-multiagent-arm-template) | ARM テンプレート、パラメーター、Bash デプロイスクリプト。 **hello-world コンテナーのみ** | 将来のマルチエージェントアプリケーション向けインフラストラクチャ | 上級 |

この [小売シナリオ](retail-scenario.md) は <strong>アーキテクチャの設計図</strong>, であり、
完全なマルチエージェント実装ではありません。小売エージェントのコード、チャットのフロントエンド、ルーター
API、検索データパイプライン、評価 CLI、自動フェールオーバー、本番環境向けの
強化策は含まれていません。これらは個別に設計、構築、テストする必要があります。

この [マイクロサービスの概要](microservices/README.md) は、実行可能な
2 サービスのサンプルを案内するものであり、別のデプロイディレクトリではありません。

## 検証済みの内容

2026 年 12 月 10 日の [検証記録](VALIDATION.md) には、azd 1.40.2 を使用した各ローカルアプリケーションの正確なチェック項目が記載されています。
実際の HTTP チェック、パスワードレスのモデル呼び出し、SQL の永続化とマネージド ID のチェック、
実装されている場合のサービス間テレメトリが含まれます。チャットアプリケーションは、引き続き
Azure を呼び出すローカル CLI であり、ホストされた Web アプリケーションではありません。
。

小売サンプルでは、在庫と埋め込み推論が正常に動作した証拠がありますが、
完全なマルチリージョンのひな型は依然として実行不能で、動作するエージェントアプリケーションも
提供されていません。dev-container イメージ全体のビルドは成功しますが、作成後の既定のパッケージ
ネットワークに関する制限事項が文書化されています。ソースのビルド、イメージの
ビルド、ライブサービスのチェック、完全な Azure デプロイは、それぞれ異なる結果として扱ってください。

## 推奨する学習手順

1. Flask API をデプロイし、 `/health` と CRUD 操作を検証します。
2. データベースアプリをデプロイし、シードされた 5 つの製品を検証します。
3. 2 サービスのサンプルをデプロイし、ゲートウェイから製品サービスへのリクエストを検証します。
4. チャットのリソースをプロビジョニングし、対話型 CLI を <strong>ローカルで</strong>.
5. 実行します。動作するサンプルを終えてから、小売の設計図を学習してください。

前提条件と検証を含め、アプリケーションサンプル 1 つにつき約 30～60 分を見込んでください。
小売の実装は別の開発プロジェクトであり、
30 分のワークショップではありません。アーキテクチャを読むには約 2～3 時間かかり、実装
と本番運用への準備には、このガイドに記載された目安の
開発時間 80～120 時間を大幅に超える時間がかかる可能性があります。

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

期待される結果: HTTP 200 と、次を含む JSON `"status": "healthy"`.
ローカルのコンテナービルドには Docker の起動が必要です。

チャットについては、 [チャットの README](azure-openai-chat/README.md)に従います。以下を使用します。
`azd provision`。シークレットではないエンドポイントを読み込み、/デプロイの出力から取得して、
Azure CLI にサインインし、 `src/requirements.txt`をインストールして、 `python src/chat.py`.
を実行します。ホストされたチャットサービスはなく、取得する API キーもありません。

小売サンプルについては、 [ARM ガイド](retail-multiagent-arm-template/README.md).
を使用します。ここには `azure.yaml` がなく、 <strong>また</strong> によってデプロイも削除もされません。 `azd up`/`azd down`.

## 費用と制限事項

- すべてのデプロイで課金対象の Azure リソースが作成されます。ゼロへのスケールダウンが適用されるのは
  アプリのコンピューティングのみです。レジストリ、データベース、ストレージ、検索、ログの費用はなくなりません。
- 正確な料金は、リージョン、通貨、トラフィック、モデルの/SKU、保持期間によって異なります。
  デプロイ前に [Azure 料金計算ツール](https://azure.microsoft.com/pricing/calculator/)
  を使用し、Azure Cost Management で予算を設定してください。
- Flask CRUD のデータはメモリ内にあり、既定ではワーカー 1 つ、レプリカは最大 1 つに制限されています。
  再起動またはゼロへのスケールダウンでデータは消失します。これは永続ストレージではありません。
- 製品マイクロサービスが公開するのは GET エンドポイントのみです。注文サービス、ユーザー
  サービス、データベース、Service Bus、C#、Go の実装は含まれていません。
- Application Insights リソースが、すべてのアプリケーションを自動的に計測するわけではありません。
  実際に出力されるテレメトリについては、各サンプルを確認してください。
- サンプルにはアプリケーション認証が実装されていません。本番環境に移行する前に、ID、認可、
  永続ストレージ、ネットワーク制御、テスト、運用手順を追加してください。

## 外部 Azure Samples — 個別にクローン

これらのリンクは別のリポジトリへの参照であり、 <strong>ローカルのサンプルではありません</strong>.
セットアップ手順、実装、依存関係、費用は、それぞれのメンテナーが管理しています。

| サンプル | 内容 |
|---|---|
| [Node.js + MongoDB の todo](https://github.com/Azure-Samples/todo-nodejs-mongo) | データベースを使用する Node.js アプリケーション |
| [C# + SQL の todo](https://github.com/Azure-Samples/todo-csharp-sql) | C# と Azure SQL |
| [Static Web Apps + Functions](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) | C# Functions と SQL を使用した静的フロントエンド |
| [Python Functions + MongoDB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) | Python のサーバーレスアプリケーション |
| [Container Apps のストア API](https://github.com/Azure-Samples/container-apps-store-api-microservice) | コンテナー化されたストアのバックエンド |
| [AI チャットのクイックスタート](https://github.com/Azure-Samples/get-started-with-ai-chat) | AI チャットアプリケーション |
| [AI エージェントのクイックスタート](https://github.com/Azure-Samples/get-started-with-ai-agents) | エージェントアプリケーション |
| [検索 + OpenAI のデモ](https://github.com/Azure-Samples/azure-search-openai-demo) | 検索と引用を使用する RAG |
| [Contoso Chat](https://github.com/Azure-Samples/contoso-chat) | 会話型 AI のサンプル |
| [Container Apps 上の Java](https://github.com/Azure-Samples/java-on-aca) | Java マイクロサービス |

**2026 年 12 月 10 日に上流の状況を確認:** 4 つの `todo-*` リポジトリ
と `contoso-chat` は、この表に記載されており、 <strong>アーカイブ済みです</strong>. これらは現在のデプロイ開始点ではなく、
過去の参照資料としてのみ扱ってください。他の 5 つのリポジトリはアーカイブされていません。
フォローアップのピン留め記事には、 [を記録しています。](VALIDATION.md#external-source-pins-and-validation-scope)
20 件中 11 件のコンポーネントビルドテスト/が完了しており、代替の
公開パッケージ転送方法も含まれます。9 つのユニットは引き続き実行不能です。これらの外部
アプリケーションはいずれも、今回の監査で新たに Azure へデプロイされていません。

さらにプロジェクトを探すには、 [AZD テンプレート ギャラリー](https://azure.github.io/awesome-azd/).
を参照してください。外部プロジェクトが `azd` に対応していると決めつけず、最新の README を確認してください。

## リポジトリ構成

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

このインデックスが保証する共有の `configurations/`, `scripts/`、テストディレクトリはありません
。実際のファイルと任意の拡張案は、各ガイドに記載されています。

## クリーンアップ

4 つの AZD サンプルでは、選択したサンプルのディレクトリで <strong>次のコマンドを実行します</strong>:

```bash
azd down
```

。削除確認のプロンプトを確認してください。小売サンプルでは、ARM ガイドの手順に従い、自分で作成した専用のリソースグループのみを削除してください。
クリーンアップ後に Azure Cost Management を確認してください。課金データは後から反映される場合があります。
削除が単に申請されたのではなく、完了したことを確認してください。
Foundry プロジェクトを再利用している場合は削除せず、
別途所有者の確認と明示的な承認なしに、論理削除された項目を完全削除しないでください。

## コントリビューション

各アプリケーションサンプルには、ソース、インフラストラクチャ、デプロイ構成、実行可能なセットアップおよび
検証手順、制限事項、クリーンアップ手順を含めてください。
アーキテクチャのみの資料や未完成のスニペットには、その旨を明記してください。
デプロイ、機能、運用のテストを行わずに、本番環境への対応をうたわないでください。

[FAQ](../resources/faq.md) · [学習ガイド](../resources/study-guide.md) ·
[問題を報告する](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->