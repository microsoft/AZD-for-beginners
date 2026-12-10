# マルチエージェント顧客サポート — 小売アーキテクチャ設計図

**第5章：マルチエージェントAIソリューション**

- [コースホーム](../README.md)
- [第5章](../docs/chapter-05-multi-agent/README.md)
- [前提条件：AI統合](../docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- [次へ：キャパシティ計画](../docs/chapter-06-pre-deployment/capacity-planning.md)
- [ARMインフラストラクチャのひな型](retail-multiagent-arm-template/README.md)

> **アーキテクチャガイドであり、動作するアプリケーションではありません.** 小売向け実装は
> ファイルであり、 `azuredeploy.json`, `azuredeploy.parameters.json`と `deploy.sh` は
> `retail-multiagent-arm-template/`Router/フロントエンドのコンテナーはhello-worldの
> プレースホルダーです。小売エージェント、UI、取り込みパイプライン、評価器、スキャナー、
> アプリケーションテストスイートはローカルに存在しません。

## 概要

**目標:** 顧客エージェントと在庫エージェントを備えたカスタマーサポートシステムを設計し、インフラストラクチャが提供するものを特定して、不足しているアプリケーションの
契約と検証を計画する。
。

**対象者:** ローカルの
[チャットサンプル](../../../examples/azure-openai-chat) と [2サービスのコンテナーサンプル](../../../examples/container-app/microservices).
を完了した開発者。アーキテクチャの検討には2～3時間を見込んでください。アプリケーションの構築は別の
プロジェクトです。経験豊富な開発者の場合、開発に80～120時間というのは計画用の参考値であり、
、 <strong>納期の約束ではありません</strong>; 。本番環境向けの強化、テスト、
セキュリティレビュー、運用には追加作業が必要です。

### 学習成果

- ルーティング、グラウンディング、ツールの権限、会話の所有権について説明する。
- モデル識別子、デプロイ名、APIバージョン、ARMバージョンを区別する。
- ベクトルの次元数を一致させたドキュメント取り込みと検索を設計する。
- 検証可能な機能要件、評価要件、障害復旧要件を定義する。
- 任意のアーキテクチャ目標と、実際にプロビジョニングされるリソースを区別する。

## ソリューションアーキテクチャ

```mermaid
flowchart TB
    User[Customer] --> Frontend[Frontend — must build]
    Frontend --> Router[Authenticated router — must build]
    Router --> Customer[Customer agent — must build]
    Router --> Inventory[Inventory agent — must build]
    Customer --> Chat[Primary chat deployment]
    Inventory --> Mini[Optional mini deployment]
    Customer --> Search[AI Search — empty service]
    Inventory --> Stock[Inventory source + tool — must build]
    Search --> Index[Index + ingestion — must build]
    Blob[Blob documents] --> Processor[Document pipeline — must build]
    Processor --> DocAI[Document Intelligence]
    Processor --> Embeddings[Optional embeddings deployment]
    Processor --> Index
    Router --> Cosmos[Cosmos DB chat-history container]
    Router -. instrument .-> Insights[Optional Application Insights]
    Customer -. instrument .-> Insights
    Eval[Evaluation runner — must build] --> Grader[Grader deployment]
```

これは **目標とするアプリケーションアーキテクチャであり、**, 稼働中のエージェント
サービスの図ではありません。ARMのひな型が作成するのは基盤となるサービスと、2つのプレースホルダー
コンテナーのみです。Front Door、レジストリ、マネージドID、ロール割り当て、
プライベートエンドポイント、フェールオーバー、アプリケーションの計測、アラートは含まれません。

### 責務と契約

| コンポーネント | 必要な動作 | 完了と判断する前に確認する証拠 |
|---|---|---|
| フロントエンド | ユーザー認証、チャット表示、安全なドキュメントアップロード | UIとアップロードのテスト、アクセシブルなエラー表示 |
| Router | リクエストの認可、エージェントの選択、ツール呼び出しの制限/タイムアウト | ルーティングテスト、認可チェック、障害テスト |
| 顧客エージェント | ポリシーに基づいて根拠付けられた/承認済みソースに基づく製品情報への回答 | 正確な引用、データがない場合の回答保留 |
| 在庫ツール | 適切に限定された権限で、信頼できる在庫情報を読み取る | 決定論的な在庫テスト。利用可能数を捏造しない |
| ドキュメントパイプライン | 抽出、分割、埋め込み、インデックス作成、更新/削除 | インデックス済みのテストデータと再試行/デッドレターの動作 |
| 会話ストレージ | ユーザーを分離し、保持期間を適用する | ユーザー間の認可とTTLのテスト |
| 評価ランナー | 出力を正解データと評価基準に照らして比較する | 網羅率、失敗数、再現可能なレポート |

Routerは受付デスク、ツールはアクセスが制限された社内システムと考えてください。
専門担当者を選ぶことは、すべての顧客記録へのアクセスを許可することではありません。
プロンプトではなく、アプリケーションコードとデータサービスでIDと権限を適用してください。

## インフラストラクチャとアプリケーション

プロビジョニングする [ひな型のREADME](retail-multiagent-arm-template/README.md) 前に
確認してください。正確なリソース、モード、コスト、制限事項が記載されています。

| 論理上の用途 | ARMデプロイ名 | モデル / バージョン | 既定のリージョン |
|---|---|---|---|
| 顧客チャット | `gpt-4.1-chat` | `gpt-4.1` / `2025-04-14` | `eastus2` |
| 在庫 | `gpt-4.1-mini-inventory` | `gpt-4.1-mini` / `2025-04-14` | `westus2`（任意） |
| 埋め込み | `text-embedding-ada-002` | `text-embedding-ada-002` / `2` | `francecentral`（任意） |
| 評価 | `gpt-4.1-grader` | `gpt-4.1` / `2025-04-14` | 既定ではプライマリリージョン |

モデルの/バージョン、/SKUの利用可否とクォータを <strong>各リージョンで</strong>. Chat/mini/grader
を使用します。 `GlobalStandard`、埋め込みには `Standard`を使用します。キャパシティユニットからTPMへの換算は
モデルごとに異なります。異なるキャパシティユニットを合算して、あらゆる場合に適用されるクォータ保証と考えてはいけません。

Azure OpenAIリクエストの `model` 引数は **デプロイ名であり、**, 必ずしも
カタログ上のモデル識別子とは限りません。データプレーンAPIバージョンは `2024-10-21`
モデルバージョンとは別であり、 `2025-04-14` ARMリソースのバージョンとも異なります。 `apiVersion`.
データプレーンAPIバージョンだけを変更しても、利用できないモデルの問題は解決しません。

`--no-multi-region` セカンダリアカウントと埋め込みアカウントを省略します。プライマリのチャットアカウントと、
独立した評価器アカウントは残ります。モデルアカウントを分けても自動的に
フェールオーバーされるわけではありません。アプリケーションのルーティング、互換性のあるデプロイ、ヘルスチェック、
再試行回数の制限、データ所在地の確認が必要です。

## 実装ロードマップ

### 1. テスト済みのやり取りを1つから始める

大規模なひな型をプロビジョニングする前に、ローカルのチャットサンプルを使って
推論への接続を確立します。代表的な顧客の質問、承認済みの
回答ソース、期待される引用、ソースがない場合の障害時の動作を定義します。

### 2. ルーティングとツールの境界を定義する

独自のRouterソース、依存関係マニフェスト、Dockerfile、テストを作成します。
契約の例として、次のようなものが考えられます。 `POST /chat` を使う `{"message":"...","conversation_id":"..."}`.
**このエンドポイントは設計案であり、ARMテンプレートには実装されていません。.**

リクエスト本文の型と/上限を検証し、認証からユーザーIDを取得して、
会話の所有権を適用し、リクエストのタイムアウトを設定して、意味のあるエラーコードを返します。
HTTPエラーや空の応答を、エージェントが正常に処理した結果として扱わないでください。

### 3. グラウンディングと取り込みを実装する

ARMテンプレートは検索インデックスを作成しません。以下は **参考用のJSON
断片であり、独自のインデックス定義に合わせて調整するものです。**, リポジトリにすでに存在するファイルではありません。

```json
{
  "name": "retail-product-index",
  "fields": [
    {"name": "id", "type": "Edm.String", "key": true},
    {"name": "title", "type": "Edm.String", "searchable": true},
    {"name": "content", "type": "Edm.String", "searchable": true},
    {"name": "category", "type": "Edm.String", "filterable": true},
    {
      "name": "content_vector",
      "type": "Collection(Edm.Single)",
      "searchable": true,
      "dimensions": 1536,
      "vectorSearchProfile": "retail-profile"
    }
  ],
  "vectorSearch": {
    "algorithms": [{"name": "retail-hnsw", "kind": "hnsw"}],
    "profiles": [{"name": "retail-profile", "algorithm": "retail-hnsw"}]
  }
}
```

プロファイルはベクトルフィールドをそのアルゴリズムに関連付けます。次元数は
実際の埋め込み出力（ (この `ada-002` デプロイでは1536）)と一致させます。Pythonで検索する場合は、
次を使用してください。 `azure.search.documents.models.VectorizedQuery` ベクトルクエリの種類を欠いた不完全な
辞書ではなく、以下を使用します。

```python
# Reference function only: supply an authenticated async SearchClient and an embedding.
from azure.search.documents.models import VectorizedQuery

async def retrieve(search_client, embedding):
    results = await search_client.search(
        search_text=None,
        vector_queries=[VectorizedQuery(
            vector=embedding,
            k_nearest_neighbors=5,
            fields="content_vector"
        )],
        select=["id", "title", "content"]
    )
    return [document async for document in results]
```

取り込み処理は別途実装し、次の要件を満たしてください。

1. アップロード権限を認可し、コンテンツの種類とサイズを検証する。
2. 認証済みSDK呼び出しでプライベートBlobを読み取る。プライベートBlobのURLだけでは、
   Document Intelligenceが入力として <strong>読み取れる</strong> わけではありません。アクセス要件を確認したうえで、ダウンロードしたバイト列を
   `AnalyzeDocumentRequest(bytes_source=...)` 使って送信するか、適切な範囲に限定した
   短期間有効なSASを使用してください。
3. テキストを抽出し、埋め込みの上限に収まるように分割して、埋め込みを生成する。
4. 安定した有効なドキュメントキーを作成し、一致するベクトルとともにチャンクをアップロードする。
5. ドキュメントごとのインデックス作成結果を確認し、再試行に対応して、更新・/削除時には古いデータを処理する。

任意のユーザーキーの/値をODataフィルターに埋め込まないでください。フィールドを許可リストに登録し、
値の型を検証して、文字列の引用符をエスケープしてください。真偽値および数値のフィルターには、
引用符で囲んだ文字列ではなく、型に合ったリテラルを使用します。

### 4. Webグラウンディング

**Bing Search v7は2025年8月11日に廃止されました。.** 以前の `Microsoft.Bing/accounts`
リソースと `api.bing.microsoft.com/v7.0/search` サンプルは、サポートされている
実装方法ではありません。Microsoft Foundryで現在サポートされているグラウンディング統合と、その
SDK、権限、課金、引用要件を評価してください。ここではいずれも実装されていません。
廃止されたエンドポイントの代替として、そのまま置き換えられるものではありません。

### 5. テレメトリと評価を追加する

Application Insightsを作成しただけでは、コードは計測されません。新しいアプリケーションを構築する際は、サポートされているAzure Monitor
OpenTelemetry計測を使用し、サービス間でトレースコンテキストを伝播させ、
顧客のプロンプト、ドキュメント、シークレットをログに記録しないでください。
クエリを切り詰めても、 <strong>それだけで</strong> 匿名化にはなりません。

リクエスト所要時間、ルーティング、/ツールの失敗、検索の関連性、引用の
正確性、トークン使用量、回答保留を測定します。評価ケースには、在庫情報の/ポリシー上の事実も
正解データとともに保存します。評価器は、質問と回答だけから事実の正確性を
確実に判断できません。

評価器のデプロイは評価ランナーではありません。バージョン管理された評価基準、
構造化出力、/スキーマ検証、スコア範囲のチェック、通信障害の件数、
人がレビューしたケースを実装します。不完全な/エラーケースは別に報告し、
正常な評価として扱ったり、品質ゼロのモデル応答に黙って含めたりしないでください。

同様に、いくつかのキーワードチェックだけではセキュリティ認証になりません。HTTP
リクエストの失敗、テスト戦略の欠如、空の応答があった場合、テスト結果は **判定不能または
失敗**, とし、「セキュリティ100%」というスコアを出してはいけません。本番対応を主張する前に、適切な
ツールと人によるレビューを用いて、許可されたテストを実施してください。

### 6. アプリケーションをデプロイする

独自のソースディレクトリ、マニフェスト、テスト、レジストリ、イメージ取得の
権限を用意します。プレースホルダーをビルド済みイメージに置き換え、イングレスの/プローブを各アプリのリスニングポートに
合わせて更新します。Bicep、または明示的にサポートされたazd環境マッピングで、実行時環境変数を設定します。
。

azdサービス内に汎用の `config` 辞書があり、それが自動的に
実行時環境変数を作成するわけではありません。 `azd env set` 値を明示的に使用するリソースのみを変更します。このひな型には、カナリア、リージョンリスト、ファインチューニング用フックは
実装されていません。
。

## 実践的な設計演習

これらは **アーキテクチャの演習であり、**, 実行可能な小売向けスターターコードだという主張ではありません。

### 演習1：境界を確認する

**出発点：:** 内の3つのファイル。 `retail-multiagent-arm-template/`.
**目標：:** プロビジョニングとアプリケーション機能を区別する。
を開き、 `azuredeploy.json`両方のコンテナーイメージと `targetPort` 値を特定してから、リポジトリに欠けているアプリケーションコンポーネントを列挙します。
。

**成功基準： / と答えること。:** 両方のイメージはポート80でリッスンするhello-worldのプレースホルダーであり、エージェント、
チャットUI、Routerハンドラー、インデックス/取り込み、評価器、スキャナー
は存在しません。プレースホルダーのルートリクエストが成功しても、 `/chat`.
**よくある問題：:** などのリソース名を、動作するコードと誤解すること。 `retail-router` 。

### 演習2：ベクトル設定をたどる

**出発点：:** 上記のインデックスJSON。
**目標：:** フィールド → プロファイル → アルゴリズムの関係を理解する。
出力次元数の異なる埋め込みモデルに切り替えるとき、どの値を変更する必要があるかを特定し、
関数を確認します。 `retrieve` 。

**成功基準： / と答えること。:** フィールドの `dimensions` を実際のベクトル長に変更し、
を `vectorSearchProfile` 宣言済みのプロファイルとそのアルゴリズムに一致させ、
クエリで `fields` ベクトルフィールドを指定する必要があります。埋め込みモデルを変更する場合は、既存のドキュメントベクトルを
再生成してください。
**よくある問題：:** 互換性のないベクトルをそのままにして、モデル名だけを変更すること。

### 演習3：障害テストを定義する

**出発点：:** 責務の表。
**目標：:** 誤った成功判定を防ぐ。
在庫APIが利用できない場合、一致するドキュメントが検索インデックスにない場合、
評価リクエストがHTTP 503を返す場合の期待される動作を記述します。

**成功基準： / と答えること。:** 在庫数を捏造しない。コンテキストがない場合は明示的に回答を保留するか
エスカレーションする。評価では通信障害を報告し、品質またはセキュリティの合格とはしない。
アプリケーションを構築する際に実行可能なテストを追加します。
**よくある問題：:** すべての例外を捕捉して、空の回答のまま処理を続けること。

## コスト、トラブルシューティング、クリーンアップ

- 空の検索インデックスやプレースホルダーアプリだけでも、インフラストラクチャには継続的な費用がかかります。
  最新のリージョン別料金を確認してください。「最小構成」やマルチリージョンが無料を意味するわけではありません。
- トークン費用は、モデル、/キャッシュされた入力とキャッシュされていない入力、出力、デプロイSKUによって異なります。
  ルーティングによるコスト削減が妥当なのは、測定したワークロードと品質の結果が裏付けとなる場合のみです。
  60～80%の固定的な削減が保証されるわけではありません。
- プロビジョニングの前にモデルの利用可否とクォータを確認し、権限、
  デプロイ名、リージョン、モデルバージョン、APIバージョンに関するエラーを区別してください。
- 存在しない `setup-data.sh`や評価器CLI、 `pytest tests/` コマンドを実行しないでください。
  それらの実装は、今後の開発バックログに含まれます。
- このひな型はARMのみです。その
  [検証とクリーンアップの手順](retail-multiagent-arm-template/README.md).
  `azd down` では、それらのリソースは管理されません。

## 関連リソース

- [動作するローカルチャットサンプル](../../../examples/azure-openai-chat)
- [動作する2サービスのコンテナーサンプル](../../../examples/container-app/microservices)
- [AI Searchのベクトルインデックス](https://learn.microsoft.com/azure/search/vector-search-how-to-create-index)
- [Container Appsのドキュメント](https://learn.microsoft.com/azure/container-apps/)
- [トラブルシューティング](../docs/chapter-07-troubleshooting/common-issues.md)
- [問題を報告する](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->