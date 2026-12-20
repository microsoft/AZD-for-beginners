# AZD を使用した Container App のデプロイ例

このディレクトリには、ソースコード、Dockerfile、
Bicep インフラストラクチャ、そして `azure.yaml`が含まれる2つの学習用サンプルがあります。どちらも本番環境向けに強化されていません。

## サンプルを選択

| サンプル | 実装内容 | 前提知識 |
|---|---|---|
| [シンプルな Flask API](../../../../examples/container-app/simple-flask-api) | 単一の Python CRUD API、メモリ内アイテム、ヘルスプローブ、HTTP スケーリング | 基本的な CLI と HTTP の知識 |
| [2サービスのマイクロサービス](../../../../examples/container-app/microservices) | Node.js ゲートウェイ、内部専用の読み取り専用 Python 製品サービス、テレメトリとスケーリング | 最初に単一サービスのサンプルを完了してください |

セットアップと確認を含めて30～60分を見込んでください。Azure のプロビジョニング時間は異なります。

## 前提条件

- [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) 確認コマンド用
- これらのコンテナーイメージをビルドするための、デーモンが起動している Docker
- リソース作成権限と十分なリージョンクォータがある Azure サブスクリプション
- シェルの例を実行するための Bash、または同等の PowerShell コマンド

```bash
azd version
az version
docker info
azd auth login
az login
```

2つのツールではログインセッションが別々です。現行の安定版 azd を使用してください。現時点で
レビュー時に検証済みのリリース (2026-12-10) は 1.40.1 です。以前に示された最小バージョンの主張は、
互換性を保証するものではありません。

## クイックスタート

リポジトリのルートから実行します。

```bash
cd examples/container-app/simple-flask-api
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

期待される結果: HTTP 200 と `"status": "healthy"`。サンプルの README に従って、作成、
アイテムの読み取り、更新、削除を行い、ログを確認してください。

```mermaid
flowchart LR
    Code[Source + Dockerfile] --> Build[azd builds and publishes image]
    Bicep[Bicep infrastructure] --> Azure[Registry + Container Apps environment]
    Build --> Deploy[Service Bicep deploys image, ingress and probes]
    Azure --> Deploy
    Deploy --> Verify[Test endpoint + inspect logs]
```

初期プロビジョニングでは、ポート 80 のパブリックな hello-world イメージを使用します。サービス固有の
Bicep パラメーター ファイルを使うと、 `azd deploy` それをビルド済みアプリケーションのイメージに置き換えられます
また、適切なアプリのポートと/プローブを設定できます。 (Flask は 8000/製品サービス、ゲートウェイは 8080).
これらのファイルは、それぞれの `azure.yaml` `module` 設定と併せて保管してください。

## 構成: 何をどこで変更するか

`azure.yaml` ソースディレクトリ、言語、ホスト、デプロイモジュールを選択します。
コンテナーの CPU/メモリ、イングレス、プローブ、レプリカ数、スケール規則は、
で定義します。 **Bicep**, 任意の `resources`, `scale`や `regions` サービスプロパティではありません。

`azd env set SOME_VALUE ...` 値をローカルに保存します。デプロイ済みの
リソースを変更するのは、パラメーター、環境マッピング、またはフックがその値を明示的に使用する場合のみです。
これらのサンプルでは、 `MAX_REPLICAS`, `SCALE_TO_ZERO_TIMEOUT`,
`CONTAINER_APP_REPLICA_TYPE`や、azd 環境値からのカスタムカナリア設定は使用しません。
該当する Bicep を編集し、 `azd up` を実行して再プロビジョニングとデプロイを行ってください。

アプリケーションのソースを `infra/`. `project` の下に置かないでください。これは、
Dockerfile と依存関係マニフェストを含むソースディレクトリを指す必要があります。

## 監視とコスト

- `azd monitor --logs` ポータルのビューを開きます。ターミナルのログストリームではありません。
  実際のリソース名を指定して `az containerapp logs show --follow` を使用してください。
- シンプルな API は stdout にログを書き込み、Container Apps の/Log Analytics を通じて収集されます。
  プロビジョニングされた Application Insights リソースは、自動的には計測されません。
- マイクロサービスのゲートウェイでは Node.js Application Insights SDK を使用します。Python
  サービスでは、接続文字列が設定されている場合、Flask リクエスト、サポート対象の依存関係、アプリケーションログに、
  サポート対象の Microsoft OpenTelemetry ディストリビューションを使用します。
- スケール・トゥ・ゼロによりコンピューティング料金を抑えられますが、レジストリとログ取り込みの/ストレージ
  には引き続き料金がかかる場合があります。マイクロサービスの既定値では、レプリカが稼働し続けます。
  リージョンと使用量を
  [Azure 料金計算ツール](https://azure.microsoft.com/pricing/calculator/).

## で見積もってください。

高度なパターン — 実装には含まれません

- **永続データと認証:** メモリ内ストアを置き換え、
  Microsoft Entra ID 認証/と認可を追加してから本番環境で使用してください。
- **ブルーグリーン/カナリア:** デプロイでは、Container Apps の複数リビジョンモード、リビジョン
  ラベル、トラフィックの重み付け、ヘルス確認、ロールバック手順を使用します。
  これらのサンプルには `deploymentStrategy: canary` azd 構成はありません。
  詳しくは [リビジョン管理](https://learn.microsoft.com/azure/container-apps/revisions).
- **マルチリージョン:** では、Bicep で個別の環境とアプリを作成し、
  グローバルルーティングとデータ整合性を設計します。サービス `regions` 一覧は azd の
  デプロイ機構ではありません。
- **キューワーカー:** では、ワーカーのソース、依存関係、キューリソース、マネージド
  ID とデータプレーンのロール、認証済みのスケール規則を追加します。空の
  パスをコピーしても、実行可能なプロジェクトには `src/worker` なりません。
- **Dapr:** では、コンポーネントをプロビジョニングし、サイドカーを構成し、対応する SDK をインストールして、
  状態管理と/Pub/Sub のエラー処理を実装します。
- **シークレット:** では、可能な限りマネージド ID とロール割り当てを使用します。単に
  Key Vault を作成しただけでは、アプリケーションにアクセス権が付与されたり、シークレットが読み込まれたりすることはありません。

## バージョンとローカル回帰チェック

イメージでは Node.js 26 LTS と Python 3.15 を使用しています。Microsoft OpenTelemetry 1.6.0 は
上限なしで `Python >=3.10` を宣言しています。PyPI の分類では現在、
3.14 までのバージョンが記載されていますが、これは 3.15 を明示的に除外するものではありません。
依存関係は、2026-12-10 に検証された安定版リリースに固定されています。

• **Python API**: Flask 3.1.3、Werkzeug 3.1.9、Gunicorn 27.0.1。
• <strong>ゲートウェイ</strong>: Express 5.3.0、Axios 1.22.0、Application Insights 3.17.1。
  `npm ci` コミット済みの整合性検証済みロックファイルを使用します。
  互換性オーバーライドにより、エクスポーター `1.0.0-beta.47` と OpenTelemetry API を、
  `1.9.1` SDK の OpenTelemetry 2.x 依存関係グラフに合わせています。エクスポーターの `beta.48` 使用により、
  互換性のない 3.x グラフが取り込まれます。実際に SDK を有効にした回帰テストで、この境界を保護しています。
• **Python テレメトリ**: `microsoft-opentelemetry` 1.6.0 は、廃止された
  `opencensus-ext-azure`を置き換えます。安定版ディストリビューションには、上流のプレリリース版
  OpenTelemetry インストルメンテーションと/エクスポーターが含まれます。これはサポート対象パッケージの
  依存関係セットであり、すべての間接依存パッケージが GA であるという意味ではありません。
• <strong>イメージのプル</strong>: では、各アプリに専用のユーザー割り当てマネージド ID を割り当て、
  レジストリのスコープに限定した `AcrPull`ロールを使用します。レジストリ管理者パスワードは無効になっています。デプロイする
  プリンシパルには、リソースの作成権限に加えて、ロール割り当ての作成権限も必要です。
  `LegacyRegistryPermissions` では、ACR の RBAC モードを明示的に選択しています。 `AcrPull`;
  ABAC に切り替えるには、異なるリポジトリロールが必要です。

まず各サンプルのソーステストコマンドを実行してください。次に、リポジトリのルートから、
に対して共通の HTTP スモークテストを実行します。 <strong>対象はローカルコンテナーのみです</strong>:

```bash
FLASK_URL=http://localhost:8000 \
PRODUCT_URL=http://localhost:8001 \
GATEWAY_URL=http://localhost:8080 \
python -m unittest discover -s examples/container-app/tests -p 'test_http.py' -v
```

製品サービスのポート 8000 をホストポート 8001 として公開し、製品サービスを直接確認します。
URL が設定されていないサンプルはスキップされます。製品サービスのコンテナーだけを停止し、
で障害処理をテストします。 `GATEWAY_URL=http://localhost:8080 TEST_BACKEND_UNAVAILABLE=1`
同じ unittest コマンドを使用し、 (は `PRODUCT_URL` 未設定のままにして)ください。その後、コンテナーを再起動してください。
テストでは、実際の CRUD、読み取り専用製品サービス、ゲートウェイの転送、サニタイズされた
503 エラーを確認します。Azure の操作や認証情報は不要です。

公式リファレンス: [Python のライフサイクル](https://devguide.python.org/versions/),
[Node.js リリース](https://nodejs.org/en/about/previous-releases),
[Flask](https://pypi.org/project/Flask/3.1.3/),
[Werkzeug](https://pypi.org/project/Werkzeug/3.1.9/),
[Gunicorn](https://pypi.org/project/gunicorn/27.0.1/),
[Express](https://www.npmjs.com/package/express/v/5.3.0),
[Axios](https://www.npmjs.com/package/axios/v/1.22.0),
[Application Insights](https://www.npmjs.com/package/applicationinsights/v/3.17.1),
[Microsoft OpenTelemetry 1.6.0 の API とランタイムのサポート](https://pypi.org/project/microsoft-opentelemetry/1.6.0/),
[上流のリリース履歴](https://github.com/microsoft/opentelemetry-distro-python/blob/main/CHANGELOG.md),
および [Microsoft のオンボーディングに関する推奨事項](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).

Docker ビルドでは、既定でパブリック PyPI と/npm を使用します。環境で承認済みの
匿名ミラーを使用する場合は、 `--build-arg PYTHON_PACKAGE_INDEX=<index-url>` または
`--build-arg NPM_CONFIG_REGISTRY=<registry-url>`を指定します。認証情報をビルド引数、
ロックファイル、 `.env` ファイル、またはコミット済みソースに含めないでください。npm ロックファイルを
を使って再生成し、 `npm install --package-lock-only --omit-lockfile-registry-resolved` 環境固有のフィード
アカウント URL が記録されないようにしてください。整合性ハッシュは保持されます。/Bicep テンプレートでは安定版 API を使用しています:

次の安定版 API を使用します:
[Container Apps/環境 2026-07-01](https://learn.microsoft.com/azure/templates/microsoft.app/2026-07-01/containerapps),
[Registry 2026-11-01](https://learn.microsoft.com/azure/templates/microsoft.containerregistry/2026-11-01/registries),
[Log Analytics 2026-03-01](https://learn.microsoft.com/azure/templates/microsoft.operationalinsights/2026-03-01/workspaces),
および [リソースグループ 2025-04-01](https://learn.microsoft.com/azure/templates/microsoft.resources/2025-04-01/resourcegroups).
ローカルでコンパイルできても、デプロイの成功が証明されたことにはなりません。古い Bicep 型バンドルでは、最新の Registry スキーマが利用できないという
警告が表示される場合があります。

### 検証スナップショット — 2026-12-10

ゲートウェイイメージは、ローカルの ARM64 Docker エンジンで正常にビルドされました
(Node.js 26.15.0)。両方の Python イメージも再ビルドし、
`--platform linux/amd64`Python 3.15.3 で実行しました。すべてのイメージは UID 1000 で実行されます。承認済みの匿名
パッケージミラーを使用しました。テスト環境でパブリックなパッケージ CDN との TLS ハンドシェイクに失敗したためです。
証明書検証は無効化せず、バージョンのダウングレードも行っていません。
`azd` では、Container Apps イメージのビルドは既定で AMD64 になります。ローカルでのイメージテストは、
Azure でデプロイとテレメトリ取り込みを検証する代わりにはなりません。

• <strong>ソーステスト</strong>: Flask は 5/件、製品サービスは 6/件、ゲートウェイは 8/件が合格しました。これには、各ゲートウェイ製品サービスルートで実際に
  5秒のタイムアウトを発生させるテストも含まれます。両方の Python イメージで
  `python -m pip check`が合格し、ゲートウェイは `npm ls --omit=dev` 問題なしと報告しました。
• **HTTP スモークテスト**: 3つのすべてのテストスイートが、ビルド済みコンテナーに対して動的に割り当てられたループバックポートで合格しました。
  製品サービスのコンテナーだけを停止すると、ゲートウェイからサニタイズされた 503 応答が返り、再起動すると 200 応答に戻りました。
  停止中と
  再起動後のテストでは、無関係な2つのテストスイートを意図的にスキップしました。/それらのフルスタック確認は最初に Python 3.14 で行いました。3.15.3 に更新した後、
  両方の Python イメージで、ソーステストと依存関係チェックに加えて、
  実際の
  Gunicorn HTTP CRUD と/読み取り専用の確認も AMD64 上で再び合格しました。
• <strong>テレメトリの起動</strong>: インストール済みの Microsoft ディストリビューションのコンソールエクスポーターが、
  オフラインで実際の Flask リクエストスパンを出力しました。Azure へのエクスポートと取り込みは
  確認していません。テレメトリを有効にした追加の回帰テストでは、フレームワークのインポート順序を修正する前に
  SERVER スパンが欠落することを再現しました。Node.js でも、クリーンで
  互換性のある OpenTelemetry 依存関係グラフが必要でした。以前は API のバージョンが混在し、
  HTTP のみのテストに合格していたにもかかわらず、プロバイダーが no-op になっていました。修正後のロックファイルは、
  以前のピア依存関係解決に関する警告を出さずに生成され、実際の SDK は
  ローカルで取得したリクエストスパンと/依存関係スパンを、共通のトレース ID 付きでエクスポートするようになりました。
• <strong>インフラストラクチャ</strong>: これらのローカル限定コマンドでは、両方のメインテンプレート
  とサービスモジュールを Bicep 0.48.1 でコンパイルしました:

```bash
az bicep build --file examples/container-app/simple-flask-api/infra/main.bicep --stdout
az bicep build --file examples/container-app/microservices/infra/main.bicep --stdout
```

コンパイラーは警告を出しました `BCP081` Registry API 2026-11-01 の型が、 (まだ
ローカルのコンパイラーバンドルに含まれておらず、) 新しい Bicep を推奨していました。グローバルツールは
更新していません。 `git diff --check -- examples/container-app` は合格しました。リポジトリの
オフラインリンクチェッカーは、編集した3つの README のリンクを検証し、ローカルリンク15件、
失敗0件でした。 (Markdown がホストに存在しなかったため、使い捨てコンテナー内で実行しました。).
これらのサンプルでは、Azure リソースの
操作、クラウドへのデプロイ、イメージの公開、ライブテレメトリの検証は行っていません。
プロビジョニング、/デプロイ、Azure RBAC の反映
は、個別に実施する統合確認です。

## クリーンアップ

サンプルのディレクトリから実行します:

```bash
azd down
```

削除の確認プロンプトを確認し、専用のリソースグループが削除されることを確認してください。
追加の設計とテストを行わずに、これらのサンプルを本番環境のベースラインとして使用しないでください。

[サンプル一覧](../README.md) · [コースのホーム](../../README.md) ·
[Container Apps のドキュメント](https://learn.microsoft.com/azure/container-apps/) ·
[問題を報告する](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->