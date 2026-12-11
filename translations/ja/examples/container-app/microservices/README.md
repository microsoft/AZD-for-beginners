# 2サービスのマイクロサービス — Azure Container Apps

**レベル:** 中級 · **所要時間:** セットアップを含めて45～60分

この学習用サンプルでは、 **Node.js API Gateway** と **読み取り専用のPython
Product Service**. ソースコード、Dockerfile、Bicep、azdの構成が含まれています。
本番環境向けに強化されたシステムではありません。

## 学べること

- 2つのサービスを個別にデプロイする。
- HTTPS経由で内部バックエンドのFQDNを使用する。
- 成功、未検出、サービス利用不可の応答を確認する。
- テレメトリと個別スケーリングの境界を理解する。

```mermaid
flowchart LR
    Client -->|HTTPS| Gateway[Public Node.js gateway — port 8080]
    Gateway -->|HTTPS internal FQDN| Product[Internal Python product API — port 8000]
    Gateway -. request/dependency telemetry .-> Insights[Application Insights]
    Product -. application log traces .-> Insights
```

製品カタログには、メモリ上に固定の製品が5つ格納されています。 **POST、
PUT、DELETEのハンドラーはなく、**, データベース、Service Bus、注文/ユーザー/通知サービス、
C#、Goのコードもありません。これらは今後の開発案であり、含まれる機能ではありません。
ゲートウェイはユーザーを認証しません。内部イングレスは、アプリケーションの認可の代わりにはなりません。
アプリケーションの認可の代わりにはなりません。

## 前提条件

まず [単一のFlask API](../../../../../examples/container-app/simple-flask-api) を完了してください。
現在の安定版azdをインストールしてください (レビュー時点の公開リリース：1.37.2)、Azure CLI、
Docker（デーモンが実行中であること）が必要です。また、Azureサブスクリプション、リソースの
作成権限、Container Appsのリージョンクォータが必要です。

```bash
azd version
az version
docker info
azd auth login
az login
```

両方のCLIツールで同じサブスクリプションを使用してください。以下のコマンドはBash用です。

## デプロイと確認

リポジトリのルートから実行します。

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

**成功条件:** ヘルスチェックが200、一覧が **5件の** 製品を返すこと。製品1は在庫50のLaptopで、価格は999.99です。
不明な製品は404を返します。
応答には説明が含まれます。タイムスタンプは実行ごとに異なります。

初回のプロビジョニングでは、空のレジストリから存在しないイメージを取得しようとしないよう、ポート80で公開されているhello-worldイメージを使用します。
サービス固有のBicepモジュールとパラメーターファイルで、ビルド済みイメージとアプリのポートに置き換えます。
また、/プローブは
`azd deploy`に設定します。メインのパラメーターでは、後続のプロビジョニングに備えて公開イメージ名を保持します。

## サービスとネットワーク

| サービス | 公開エンドポイント | 既定のリソース |
|---|---|---|
| Gateway | GET `/`, `/health`, `/api/products`, `/api/products/:id` | 1 vCPU、2 GiB、2～20レプリカ |
| Product | GET `/`, `/health`, `/products`, `/products/<id>` | 0.5 vCPU、1 GiB、1～10レプリカ |

Productのイングレスは `external: false` と `allowInsecure: false`を使用します。Bicepはこれを
`PRODUCT_SERVICE_URL=https://<actual-internal-fqdn>` ゲートウェイに設定します。HTTPでは
リダイレクトされます。HTTPSは構成済みのイングレスと一致します。短いDNS名は、
**実際のContainer App名**, （論理サービスキーではありません） `product-service`.
ノートPCから内部URLに直接アクセスしようとしないでください。

ゲートウェイはProductへの呼び出しに5秒のタイムアウトを設定しています。製品IDが存在しない場合は404が
そのまま返されます。通信エラーや/その他のバックエンド障害は503を返します。ゲートウェイは、
`/health` ゲートウェイ自体のみを確認し、バックエンドの可用性は確認しません。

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
src/api-gateway/{app.js,package.json,Dockerfile}
src/product-service/{main.py,requirements.txt,Dockerfile}
```

スケーリング、CPU、/メモリ、ポート、プローブは `infra/app/*.bicep`で設定されています。これらの
ファイルを変更し、 `azd up` を実行してインフラストラクチャを適用し、再デプロイしてください。このサンプルには、
`GATEWAY_MAX_REPLICAS` 環境変数のパラメーターはありません。

コードのみを変更する場合：

```bash
azd deploy product-service
azd deploy api-gateway
```

NodeイメージはNode 22を使用し、PythonイメージはPython 3.11を使用します。どちらも
`0.0.0.0`にバインドします。イングレスの/プローブは、それぞれポート8080 (ゲートウェイ) と8000 (Product)を使用します。

## Dockerを使ったローカル開発

このサンプルのディレクトリから実行します。ユーザー定義ネットワークを使い、 **ではなく `localhost`
一方のコンテナーからもう一方へアクセスします。**:

```bash
docker network create azd-microservices-demo
docker build -t local-product ./src/product-service
docker build -t local-gateway ./src/api-gateway
docker run -d --name azd-product --network azd-microservices-demo local-product
docker run -d --name azd-gateway --network azd-microservices-demo \
  -p 8080:8080 -e PRODUCT_SERVICE_URL=http://azd-product:8000 local-gateway
curl --fail-with-body http://localhost:8080/api/products
```

想定される結果：製品が5件表示されます。HTTPを使用するのは、このローカルDockerネットワーク内だけです。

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

`azd monitor --logs` を実行するとポータル画面が開きます。ターミナルにログがストリーミングされるわけではありません。
Node SDKはゲートウェイのリクエストと/依存関係を収集します。Pythonの `AzureLogHandler`
は **ログトレースを出力しますが、**, Flaskのリクエスト、SQL依存関係、完全な分散トレースは自動では記録されません。
OpenCensusはレガシーSDKです。このサンプルを拡張する際は、Azure Monitor OpenTelemetryを使用してください。
このサンプルを拡張する際は、Azure Monitor OpenTelemetryを使用してください。

Application Insightsのログでリクエストを生成し、次を確認します。

```kusto
requests
| where timestamp > ago(1h)
| where name contains "products"
| summarize RequestCount=count(), AvgDuration=avg(duration) by bin(timestamp, 5m)
```

Pythonアプリケーションのメッセージを確認するには：

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products"
| project timestamp, message, severityLevel
```

取り込み遅延とサンプリングを考慮してください。正確なリクエスト数や
保証されたレイテンシーを期待しないでください。カスタムアラートやダッシュボードは構成されていません。

## 実践演習

### 演習1：カタログを変更する

**開始時の状態:** `src/product-service/main.py`.
**目標:** サービスを個別にデプロイできることを確認する。
固定の `products` リストでLaptopの在庫を50から49に変更し、
`azd deploy product-service`を実行してからリクエストします。 `${GATEWAY_URL}/api/products/1`.

**成功条件 / 解決策:** がHTTP 200を返し、 `"stock":49`となること。50に戻して再デプロイしてください。
**よくある問題:** カタログを所有するサービスではなく、ゲートウェイを編集してしまうこと。
これはソースデータの変更であり、永続化された在庫データベースではありません。

### 演習2：レプリカ構成を確認する

**開始時の状態:** `infra/app/product-service.bicep`.
**目標:** オートスケーリングを推測に頼らず、インフラストラクチャの変更を確認する。
を `minReplicas: 1` に変更し、 `minReplicas: 2`を実行してから、 `azd up`次を実行します。

```bash
az containerapp show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" \
  --query properties.template.scale -o json
```

**成功条件:** 構成された最小数が2で、最大数は10のままであること。
最小数を1に戻して、 `azd up`.
**よくある問題:** `azd deploy` だけでは、関連のない共有インフラストラクチャには変更が適用されません。
を `maxReplicas` ゼロにして障害をシミュレートしないでください。
これは構成の確認であり、負荷テストや、レプリカ数が即座に変わることの保証ではありません。

### 演習3：ローカルでサービス利用不可時の処理をテストする

**開始時の状態:** 上記のローカルDockerコンテナーが両方とも実行中であること。
**目標:** バックエンド障害と製品未検出を区別する。
Productコンテナーだけを停止します。

```bash
docker stop azd-product
curl -i http://localhost:8080/api/products
docker start azd-product
curl --fail-with-body http://localhost:8080/api/products
```

**成功条件:** 停止中に、ゲートウェイが503と
`"error":"Product service unavailable"`を返し、再起動後は一覧が200を返すこと。
必要に応じて、起動後しばらく待ってから再試行してください。
**よくある問題:** ゲートウェイを停止すると、別の障害をテストすることになります (HTTP応答がありません).

## コストと本番環境で不足しているもの

既定の最小レプリカ数では、コンピューティングリソースが稼働し続けます。レジストリとモニタリングにも
料金が発生します。妥当性を確認した固定の $50/月額合計はありません。リージョンごとのCPU、/メモリ、
レプリカの稼働時間、リクエスト、レジストリ、ログの保持期間を
[Azure料金計算ツール](https://azure.microsoft.com/pricing/calculator/).
で見積もってください。学習用リソースは速やかに削除してください。

本番環境に向けては、認証、/認可、スコープを限定したマネージドID、
永続データ、入力と/応答の検証、サポートされている可観測性の計装、
負荷・/障害テスト、CI//CD、アラート、復旧手順が必要です。注文
サービス、キュー、データベースの追加は別途実装するタスクであり、完成済みの演習でも、ここで既に利用できる機能でもありません。
完成済みの演習でも、ここで既に利用できる機能でもありません。

## トラブルシューティングとクリーンアップ

- **初回のプロビジョニング時にイメージが見つからない:** ブートストラップでは公開イメージを使うはずです。
  メインのイメージパラメーターの既定値と、デプロイモジュールのマッピングを確認してください。
- **503：製品を取得できない:** Productのログ、イメージのリビジョン、注入された内部HTTPS URLを確認してください。
- **予期しないパスで404が返る:** Product APIは読み取り専用です。存在しないCRUDハンドラーではなく、ルートを確認してください。
- **テレメトリがない:** ランタイムの接続文字列を公開せずに確認し、
  取り込みに時間がかかることを考慮してください。Pythonのリクエストテーブルは、そのログハンドラーによっては作成されません。

このサンプルのディレクトリから実行します。

```bash
azd down
```

削除確認のプロンプトに従い、専用のリソースグループが削除されたことを確認してください。

[前へ：Flask API](../../../../../examples/container-app/simple-flask-api) · [次へ：データベースアプリ](../../../../../examples/database-app) ·
[AI開発](../../../docs/chapter-02-ai-development/README.md) ·
[コースのホーム](../../../README.md) · [問題を報告する](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->