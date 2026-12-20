# 2サービスのマイクロサービス — Azure Container Apps

**レベル:** 中級 · **所要時間:** セットアップを含めて45～60分

この学習用サンプルでは、 **Node.js API Gateway** と **読み取り専用のPython
Product Service**. ソースコード、Dockerfile、Bicep、azd構成が含まれています。
本番環境向けに強化されたシステムではありません。

## 学習内容

- 2つのサービスを個別にデプロイする。
- HTTPS経由で内部バックエンドのFQDNを使用する。
- 成功、見つからない場合、サービスが利用できない場合の応答を確認する。
- テレメトリと個別のスケーリング境界を理解する。

```mermaid
flowchart LR
    Client -->|HTTPS| Gateway[Public Node.js gateway — port 8080]
    Gateway -->|HTTPS internal FQDN| Product[Internal Python product API — port 8000]
    Gateway -. request/dependency telemetry .-> Insights[Application Insights]
    Product -. OpenTelemetry requests/dependencies/logs .-> Insights
```

製品カタログには、メモリ内に固定の5つの製品が含まれています。 **POST、
PUT、DELETEハンドラーはありません**, データベース、Service Bus、注文/ユーザー/通知サービス、
C#やGoのコードはありません。これらは今後の開発案であり、含まれる機能ではありません。
ゲートウェイはユーザーを認証しません。内部イングレスは、アプリケーションの認可の代わりにはなりません。
。

## 前提条件

まず [単一のFlask API](../../../../../examples/container-app/simple-flask-api) を完了してください。
現行の安定版azdをインストールします (2026-12-10に検証済みのリリース：1.40.1)、Azure CLI、
およびデーモンが起動しているDockerを用意してください。Azureサブスクリプション、リソース作成とロール割り当ての権限、およびContainer Appsのリージョンクォータが必要です。
。

```bash
azd version
az version
docker info
azd auth login
az login
```

両方のCLIツールで同じサブスクリプションを使用してください。以下のコマンドはBashを使用します。

## デプロイと確認

リポジトリのルートから実行します：

```bash
cd examples/container-app/microservices
azd env new microservices-demo
azd up
GATEWAY_URL=$(azd env get-value API_GATEWAY_URL)
RG_NAME=$(azd env get-value AZURE_RESOURCE_GROUP)
GATEWAY_NAME=$(azd env get-value API_GATEWAY_NAME)
PRODUCT_NAME=$(azd env get-value PRODUCT_SERVICE_NAME)

curl --fail-with-body "${GATEWAY_URL}/health"
curl --fail-with-body "${GATEWAY_URL}/api/products"
curl --fail-with-body "${GATEWAY_URL}/api/products/1"
curl -i "${GATEWAY_URL}/api/products/999"
```

**成功時:** healthは200、一覧は200で、 **5つの** 製品が返ります。製品1は価格999.99、在庫50のLaptopです
。不明な製品は404を返します。
応答には説明が含まれます。タイムスタンプは変動します。

初回のプロビジョニングでは、ポート80のパブリックなhello-worldイメージを使用します。これにより、空のレジストリから存在しないイメージをプルしようとしません。サービス固有のBicepモジュール
とパラメーターファイルで、ビルド済みイメージとアプリのポートに置き換えます
。/プローブは
`azd deploy`で設定します。メインのパラメーターは、後続のプロビジョニングに備えて公開イメージ名を保持します。

統合のため、メインの入力は引き続き `environmentName`, `location`,
`apiGatewayImage`、および `productServiceImage`です。イメージの値は
`SERVICE_API_GATEWAY_IMAGE_NAME` と `SERVICE_PRODUCT_SERVICE_IMAGE_NAME`.
にバインドされます。サービスのパラメーターは `AZURE_CONTAINER_ENVIRONMENT_NAME`,
`AZURE_CONTAINER_REGISTRY_NAME`, `APPLICATIONINSIGHTS_NAME`, `API_GATEWAY_NAME`,
`PRODUCT_SERVICE_NAME`、および `PRODUCT_SERVICE_HOST` の出力を使用します。レジストリのエンドポイント
は `AZURE_CONTAINER_REGISTRY_ENDPOINT`です。公開された確認用エンドポイントは
`API_GATEWAY_URL`. `PRODUCT_SERVICE_URL` 内部HTTPS URLです。
新たにユーザーが指定する認証情報やプロビジョニングパラメーターはありません。

## サービスとネットワーク

| サービス | 公開エンドポイント | 既定のリソース |
|---|---|---|
| Gateway | GET `/`, `/health`, `/api/products`, `/api/products/:id` | 1 vCPU、2 GiB、レプリカ数2～20 |
| Product | GET `/`, `/health`, `/products`, `/products/<id>` | 0.5 vCPU、1 GiB、レプリカ数1～10 |

Productのイングレスには `external: false` と `allowInsecure: false`があります。Bicepは
`PRODUCT_SERVICE_URL=https://<actual-internal-fqdn>` をゲートウェイに注入します。HTTPではリダイレクトが発生するため
、HTTPSは構成されたイングレスに一致します。短いDNS名は、
**実際のContainer App名**, ではなく論理サービスキー `product-service`.
に一致させる必要があります。内部URLをノートPCから直接呼び出そうとしないでください。

ゲートウェイの製品呼び出しには5秒のタイムアウトがあります。製品IDが見つからない場合は404が伝播し、
トランスポート障害や/その他のバックエンド障害は503を返します。ゲートウェイは
`/health` ゲートウェイ自体のみを確認し、バックエンドの可用性は確認しません。
応答にバックエンドのアドレスや例外の詳細は含まれません。不正なJSONは400、サイズ超過のJSON本文は413、不明なルートはJSON形式の404を返します。
。

## ファイルと構成

```text
azure.yaml
infra/main.bicep
infra/main.parameters.json
infra/abbreviations.json
infra/core/container-apps-environment.bicep
infra/core/monitor.bicep
infra/app/api-gateway.bicep
infra/app/api-gateway.parameters.json
infra/app/product-service.bicep
infra/app/product-service.parameters.json
src/api-gateway/{app.js,app.test.js,telemetry.test.js,package.json,package-lock.json,Dockerfile}
src/product-service/{main.py,requirements.txt,Dockerfile}
```

スケーリング、CPU、/メモリ、ポート、プローブは `infra/app/*.bicep`で設定されています。これらの
ファイルを変更して `azd up` を実行すると、インフラストラクチャを適用して再デプロイできます。このサンプルには
`GATEWAY_MAX_REPLICAS` 環境変数のパラメーターはありません。

コードのみを変更する場合：

```bash
azd deploy product-service
azd deploy api-gateway
```

NodeイメージはNode 26 LTSを使用します。PythonイメージはPython 3.15を使用し、これは
Microsoft OpenTelemetry 1.6.0の要件を満たします。どちらも非rootユーザーとして実行し、 `Python >=3.10` にバインドします。
`0.0.0.0`イングレスの/プローブは、それぞれポート8080（ (ゲートウェイ) ）と8000（ (製品)）を使用します。
プライベートイメージのプルには、レジストリ管理者のパスワードではなく、レジストリにスコープを限定した個別のマネージドIDを使用します。 `AcrPull`,
。レジストリ管理者アカウントは無効になっています。

ソースの回帰テストでは、ローカルにPython 3.15とNode.js 26.12.1以降の26.xを使用します：

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/product-service/requirements.txt
python -m unittest discover -s src/product-service -p 'test_main.py' -v
cd src/api-gateway
npm ci
npm test
```

期待される結果：製品テスト6件とNodeテスト結果8件がすべて成功します。ゲートウェイテストでは、タイムアウト、切断、バックエンドの500、404、無効なID、不正なJSON、サイズ超過の入力など、ローカルのテストバックエンドを検証します。
Azureの認証情報は不要です。有効化したテレメトリの回帰テストでは、新しいプロセスで実際のSDKも検証し、Azureに送信せずにスパンをローカルで取得します。
。
。
。
正確な [バージョンとHTTPテストのガイド](../README.md#versions-and-local-regression-checks)
で、安定版の正確なリリース、公式ソース、および任意のパッケージミラー用ビルド引数を確認してください。

## Dockerを使ったローカル開発

このサンプルのディレクトリから実行します。ユーザー定義ネットワークを使用し、 **コンテナ間の通信に `localhost`
は使用しません**:

```bash
docker network create azd-microservices-demo
docker build -t local-product ./src/product-service
docker build -t local-gateway ./src/api-gateway
docker run -d --name azd-product --network azd-microservices-demo \
  -p 127.0.0.1:8001:8000 local-product
docker run -d --name azd-gateway --network azd-microservices-demo \
  -p 127.0.0.1:8080:8080 -e PRODUCT_SERVICE_URL=http://azd-product:8000 local-gateway
curl --fail-with-body http://localhost:8080/api/products
```

期待される結果：製品が5件返ります。HTTPはこのローカルDockerネットワーク内でのみ使用します。

```bash
docker stop azd-product azd-gateway
docker rm azd-product azd-gateway
docker network rm azd-microservices-demo
```

## モニタリング

```bash
az containerapp logs show --name "$GATEWAY_NAME" --resource-group "$RG_NAME" --follow
# In a separate terminal:
az containerapp logs show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" --tail 100
```

`azd monitor --logs` を開くとポータルのビューが表示されます。ターミナルログがストリーミングされるわけではありません。
Node SDKは、 **ExpressとAxiosが読み込まれる前に起動する必要があります**. 。Application
Insights 3.17.1は、テスト対象のNode.js 26.15.0ランタイムと互換性があります (。そのNode 26のエンジン
範囲は `^26.12.1`)です。npmのoverridesにより、エクスポーターは
`1.0.0-beta.47`に固定され、Azure Monitor 1.21.0の依存関係に一致します。また、OpenTelemetry APIは
に固定され、SDK 2.xのピア範囲内に収まります。エクスポーターは `1.9.1`を導入し、 `beta.48` SDK 3.xの依存関係を導入します
。この依存関係グラフで両方のAPI世代を許可すると、登録エラーとno-opのトレーサープロバイダーが発生しました。
有効化したテレメトリの回帰テストに合格するSDK更新が行われるまでは、これらの互換性制約を維持してください。
。
HTTP instrumentationのoverrideは、 `@opentelemetry/instrumentation-http` を
`0.222.0` に固定して、 [CVE-2026-128080](https://github.com/advisories/GHSA-3v2p-hm54-8qcq).
このリリースでは、署名付きURLの認証情報など、既知の機密クエリパラメーターを受信リクエストスパンから秘匿します。テレメトリの回帰テストでは、
機密でないクエリパラメーターを保持しつつ、この秘匿化が行われることを確認します。
。

Node SDKはゲートウェイのリクエストと/依存関係を収集します。Pythonでは、廃止されたOpenCensusではなく、サポート対象の
`microsoft-opentelemetry` distroを使用します。Flaskを作成する前に、
`use_microsoft_opentelemetry(enable_azure_monitor=True, logger_name=__name__)`
がFlaskリクエストの自動instrumentation、サポート対象の依存関係のinstrumentation、およびアプリケーションログを構成します。
をインポートするのは `Flask` <strong>その呼び出しの</strong> 後にしてください。
instrumentorは `flask.Flask`を置き換えるため、それより前に行うと、ログやHTTP依存関係が機能していても `from flask import Flask`
instrumentationされていないクラスが残ります。
distroは、
`APPLICATIONINSIGHTS_CONNECTION_STRING` を環境から読み取ります。BicepによってContainer Appsのシークレットとして注入されます。この値が
存在しない場合、テレメトリエクスポーターは起動しないため、ローカルテストはオフラインで動作します。NodeとPythonのinstrumentationでは標準のトレースコンテキストが伝播されますが、Azureへの取り込みとサービス間の相関関係は、
デプロイして確認する必要があります。
。
。

受信HTTP SERVERスパンでは `requests`が設定され、送信HTTP CLIENT
スパンでは `dependencies`が設定されます。Pythonの `logger.info` メッセージは `traces`,
ではなく `requests`に記録されます。メッセージ本文に「Request」とあっても同様です。ゲートウェイのメッセージは引き続きstdoutログであり、コンソールテレメトリは有効になっていません。サンプリングや取り込みの遅延により、これらのテーブルの行数は必ずしも一致しません。 `console.log`
。
。
ランタイムの `OTEL_SERVICE_NAME` が未設定の場合、
`unknown_service:python3.15`などのフォールバックロールが使用されます。それだけでリクエストトレースが壊れているとは限りません。
このランタイム変数は、現在Bicepによって注入されず、azd envからもマッピングされません。

Application Insights Logsでリクエストを生成し、次を確認します：

```kusto
requests
| where timestamp > ago(1h)
| where name contains "products"
| summarize RequestCount=count(), AvgDuration=avg(duration) by bin(timestamp, 5m)
```

Pythonのアプリケーションメッセージの場合：

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products"
| project timestamp, message, severityLevel
```

取り込みの遅延とサンプリングを考慮してください。リクエスト数が正確に一致することやレイテンシが保証されることは期待できません。
カスタムアラートやダッシュボードは構成されていません。

## 実践演習

### 演習1：カタログを変更する

**開始条件:** `src/product-service/main.py`.
**目標:** サービスを個別にデプロイできることを確認する。
固定 `products` リスト内のLaptopの在庫を50から49に変更し、
`azd deploy product-service`を実行してから、 `${GATEWAY_URL}/api/products/1`.

**をリクエストします。 / 成功基準:** HTTP 200と `"stock":49`が返ること。50に戻して再デプロイします。
**よくある問題:** カタログを所有するサービスではなく、ゲートウェイを編集してしまうこと。
これはソースデータを変更するもので、永続的な在庫データベースを変更するものではありません。

### 演習2：レプリカ構成を確認する

**開始条件:** `infra/app/product-service.bicep`.
**目標:** オートスケーリングを推測に頼らず、インフラストラクチャの変更を確認する。
を `minReplicas: 1` に変更し、 `minReplicas: 2`を実行してから `azd up`、次を実行します：

```bash
az containerapp show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" \
  --query properties.template.scale -o json
```

**成功基準:** 構成された最小数が2で、最大数は10のままであること。
最小数を1に戻し、 `azd up`.
**を実行します。:** `azd deploy` だけでは、関連しない共有インフラストラクチャに変更は適用されません。
を `maxReplicas` に設定して障害をシミュレーションしないでください。
これは構成の確認であり、負荷テストやレプリカ数が瞬時に変わることの保証ではありません。

### 演習3：ローカルでサービス利用不可時の処理をテストする

**開始条件:** 上記のローカルDockerコンテナが両方とも実行中であること。
**目標:** バックエンド障害と製品が見つからない場合を区別する。
Productコンテナだけを停止します：

```bash
docker stop azd-product
curl -i http://localhost:8080/api/products
docker start azd-product
curl --fail-with-body http://localhost:8080/api/products
```

**成功基準:** 停止中にゲートウェイが
`"error":"Product service unavailable"`を含む503を返し、再起動後は一覧が200を返すこと。
必要に応じて、起動後しばらく待ってから再試行してください。
**よくある問題:** ゲートウェイを停止すると、別の障害をテストすることになります (HTTP応答がありません).

## コストと本番環境向けの課題

既定では最小レプリカ数が維持されるため、コンピューティング料金が発生し続けます。レジストリとモニタリングにも費用がかかります。
月額の確定額 $50/は検証されていません。リージョンのCPU/メモリ、
レプリカ時間、リクエスト、レジストリ、ログ保持期間を
[Azure料金計算ツール](https://azure.microsoft.com/pricing/calculator/).
で見積もってください。学習用リソースは速やかに削除してください。

本番環境向けには、認証、/認可、スコープを限定したマネージドID、
永続データ、入力と/応答の検証、可観測性の確認、
負荷と/障害テスト、CI/CD、アラート、復旧手順が必要です。注文/サービス、キュー、またはデータベースの追加は、別途実装が必要な作業であり、完成済みの演習でも、
すでに利用できる機能でもありません。
。

## トラブルシューティングとクリーンアップ

- **初回プロビジョニング時にイメージが見つからない:** ブートストラップにはパブリックイメージを使用してください。
  メインのイメージパラメーターの既定値と、デプロイモジュールのマッピングを確認してください。
- **製品が503を返す:** 製品のログ、イメージのリビジョン、注入された内部HTTPS URLを確認してください。
- **予期しない404パス:** 製品APIは読み取り専用です。存在しないCRUDハンドラーではなく、ルートを確認してください。
- **テレメトリがない:** ランタイムの接続文字列を漏えいさせずに確認し、
  取り込みの遅延を考慮してください。接続文字列の環境変数が起動前に
  存在することを確認してください。ローカル実行では意図的にテレメトリを無効にしています。
  SDKはフレームワークのインポートより前に起動し、コミット済みのロックファイルを
  使用して `npm ci`インストールしてください。OpenTelemetry APIの世代が混在すると、Nodeプロバイダーが気づかないうちに無効になることがあります。
  ログにトレースがあるだけでは、Flaskのリクエストinstrumentationが動作している証拠にはなりません。

このサンプルのディレクトリから実行します：

```bash
azd down
```

削除の確認プロンプトを確認し、専用のリソースグループが削除されたことを確かめてください。

[前へ：Flask API](../../../../../examples/container-app/simple-flask-api) · [次へ：データベースアプリ](../../../../../examples/database-app) ·
[AI開発](../../../docs/chapter-02-ai-development/README.md) ·
[コースホーム](../../../README.md) · [問題を報告](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->