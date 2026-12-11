# AZD を使用した Container App デプロイの例

このディレクトリには、ソースコード、Dockerfile、
Bicep インフラストラクチャを含む 2 つの学習用サンプルがあり、 `azure.yaml`。どちらも本番環境向けに強化されていません。

## サンプルを選択

| サンプル | 実装内容 | 前提条件 |
|---|---|---|
| [シンプルな Flask API](../../../../examples/container-app/simple-flask-api) | 単一の Python CRUD API、インメモリ項目、ヘルスプローブ、HTTP スケーリング | CLI と HTTP の基本知識 |
| [2 サービスのマイクロサービス](../../../../examples/container-app/microservices) | Node.js ゲートウェイ、内部専用の読み取り専用 Python 製品サービス、テレメトリとスケーリング | 先に単一サービスのサンプルを完了してください |

セットアップと検証を含めて 30～60 分を見込んでください。Azure のプロビジョニングにかかる時間は異なります。

## 前提条件

- [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) 検証コマンドで使用
- これらのコンテナー イメージをビルドするため、Docker と実行中のデーモン
- リソース作成権限と十分なリージョンクォータを持つ Azure サブスクリプション
- シェルの例には Bash、または同等の PowerShell コマンド

```bash
azd version
az version
docker info
azd auth login
az login
```

2 つのツールではログイン セッションが別々です。最新の安定版 azd を使用してください。レビュー時点での
公開済みリリースは 1.37.2 です。以前に記載された最小バージョンは、
互換性を保証するものではありません。

## クイック スタート

リポジトリのルートから実行します:

```bash
cd examples/container-app/simple-flask-api
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

期待される結果: HTTP 200 と `"status": "healthy"`。サンプルの README に従って、項目の作成、
読み取り、更新、削除を行い、ログを確認します。

```mermaid
flowchart LR
    Code[Source + Dockerfile] --> Build[azd builds and publishes image]
    Bicep[Bicep infrastructure] --> Azure[Registry + Container Apps environment]
    Build --> Deploy[Service Bicep deploys image, ingress and probes]
    Azure --> Deploy
    Deploy --> Verify[Test endpoint + inspect logs]
```

初回のプロビジョニングでは、ポート 80 で公開されている hello-world イメージを使用します。サービス固有の
Bicep パラメーター ファイルを使用すると、 `azd deploy` これをビルド済みアプリケーション イメージに置き換え、
正しいアプリ ポートと/プローブを指定できます (（Flask 製品では 8000、/ゲートウェイでは 8080）。).
これらのファイルは、対応する `azure.yaml` `module` 設定とともに保持してください。

## 構成: 何が何を変更するか

`azure.yaml` ソース ディレクトリ、言語、ホスト、デプロイ モジュールを選択します。
コンテナーの CPU/とメモリ、イングレス、プローブ、レプリカ数、スケール ルールは、
次で定義します: **Bicep**, 任意の `resources`, `scale`または `regions` サービス プロパティではありません。

`azd env set SOME_VALUE ...` 値をローカルに保存します。パラメーター、環境マッピング、またはフックが明示的に値を使用しない限り、デプロイ済みの
リソースは変更されません。これらのサンプルでは、この
値を使用しません。また、azd 環境値から `MAX_REPLICAS`, `SCALE_TO_ZERO_TIMEOUT`,
`CONTAINER_APP_REPLICA_TYPE`やカスタムのカナリア設定を読み込みません。
関連する Bicep を編集し、 `azd up` を実行して再プロビジョニングとデプロイを行います。

アプリケーションのソースを `infra/`. `project` の下に置かないでください。Dockerfile と依存関係マニフェストを含むソース
ディレクトリを指定する必要があります。

## 監視とコスト

- `azd monitor --logs` ポータルの画面を開きます。ターミナルのログ ストリームではありません。
  実際のリソース名を指定して `az containerapp logs show --follow` を使用します。
- シンプルな API は stdout ログを書き込み、Container Apps Log Analytics を通じて収集されます。/Log Analytics。
  プロビジョニングされた Application Insights リソースは、自動的には計測されません。
- マイクロサービスのゲートウェイでは Node.js Application Insights SDK を使用します。Python
  サービスはアプリケーションのログ トレースをエクスポートします。Python のリクエスト全体の/依存関係トレース
  は構成されていません。
- ゼロへのスケーリングによりコンピューティング料金を削減できますが、レジストリとログ取り込みの/ストレージには
  引き続き料金が発生する場合があります。マイクロサービスの既定値では、レプリカが実行状態に保たれます。
  リージョンと使用量を
  [Azure 料金計算ツール](https://azure.microsoft.com/pricing/calculator/).

## で見積もってください。

高度なパターン — 実装には含まれません

- **永続データと認証:** インメモリ ストアを置き換え、
  Microsoft Entra ID 認証と/認可を追加してから本番環境で使用します。
- **ブルーグリーン/カナリア:** では Container Apps の複数リビジョン モード、リビジョン
  ラベル、トラフィックの重み付け、ヘルス検証、ロールバック手順を使用します。
  これらのサンプルには `deploymentStrategy: canary` azd の構成はありません。
  こちらを参照してください: [リビジョン管理](https://learn.microsoft.com/azure/container-apps/revisions).
- **マルチリージョン:** では、Bicep で個別の環境とアプリを作成し、
  グローバル ルーティングとデータの一貫性を設計します。サービスの `regions` 一覧は azd の
  デプロイ メカニズムではありません。
- **キュー ワーカー:** では、ワーカーのソース、依存関係、キュー リソース、データ プレーンのロールを持つマネージド
  ID、認証済みのスケール ルールを追加します。空の
  パスをコピーしても、実行可能なプロジェクトには `src/worker` ならないので注意してください。
- **Dapr:** では、コンポーネントをプロビジョニングし、サイドカーを構成し、対応する SDK をインストールして、
  状態管理と/Pub/Sub のエラー処理を実装します。
- **シークレット:** 可能な限りマネージド ID とロール割り当てを使用します。単に
  Key Vault を作成しただけでは、アプリケーションにアクセス権が付与されたり、シークレットが読み込まれたりすることはありません。

## クリーンアップ

サンプルのディレクトリから実行します:

```bash
azd down
```

削除の確認メッセージを確認し、専用のリソース グループが削除されることを確かめてください。
追加の設計とテストを行わずに、これらのサンプルを本番環境のベースラインとして使用しないでください。

[サンプル一覧](../README.md) · [コースのホーム](../../README.md) ·
[Container Apps のドキュメント](https://learn.microsoft.com/azure/container-apps/) ·
[問題を報告する](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->