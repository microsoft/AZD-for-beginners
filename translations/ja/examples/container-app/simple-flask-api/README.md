# シンプルな Flask API — Azure Container Apps

**レベル:** 初級 · **所要時間:** セットアップを含めて30～45分

Azure Developer CLI を使って Python Flask CRUD API をデプロイする (azd)。ソース、Dockerfile、
Bicep とデプロイ パラメーターが含まれています。これは **学習用サンプルで、**, 本番環境向けではない
API です。

## 学べること

- azd を使ってコンテナーをビルドし、公開する。
- イングレスとライブネス/／レディネス プローブを設定する。
- CRUD の応答を確認し、アプリケーション ログを調べる。
- インメモリ データが永続性の必要なアプリケーションに適さない理由を理解する。

```mermaid
flowchart LR
    Client -->|HTTPS| API[Flask API — Container App]
    API --> Memory[Process-local item dictionary]
    API -->|stdout| Logs[Container Apps / Log Analytics]
```

**重要:** 項目は1つのプロセス内に保持されます。デフォルトは **Gunicorn ワーカー1つで、
レプリカ数は0～1に制限され、**, ワーカー間でデータに一貫性がなくなるのを意図的に避けています/レプリカ間でも同様です。
再起動、リビジョンの変更、またはゼロスケールで項目は失われます。レプリカ数を増やすには、
共有の永続ストレージが必要です。この API には認証も認可もありません。

## 前提条件

- [azd の最新安定版](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
  (レビュー時点（2026-12-10）で検証済みのリリース：1.40.1).
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) 検証用。
- Docker と、起動中の Docker デーモン。デフォルトのローカル イメージ ビルドに必要です。
- Azure サブスクリプション、リソース作成およびロール割り当ての権限、Container Apps のリージョン クォータ。
- 以下のコマンドを実行するための Bash (または同等の PowerShell).
- ローカル開発を行う場合は Python 3.15。

```bash
azd version
az version
docker info
azd auth login
az login
```

CLI ツールはそれぞれ別のログイン セッションを使用します。両方で同じサブスクリプションを使用してください。

## クイック スタート

リポジトリのルートから実行します：

```bash
cd examples/container-app/simple-flask-api
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
RG_NAME=$(azd env get-value AZURE_RESOURCE_GROUP)
API_NAME=$(azd env get-value API_NAME)
curl --fail-with-body "${API_URL}/health"
```

期待される結果：HTTP 200 と、以下を含む JSON： `"status":"healthy"`,
`"service":"simple-flask-api"`および現在の UTC タイムスタンプ。
プロビジョニングとイメージのビルドには通常数分かかります。所要時間は状況によって異なります。

初回のプロビジョニングでは、ポート80でリッスンする公開 hello-world イメージを使用します。
`azure.yaml` を選択し `infra/app/api.bicep` と対応するパラメーター ファイルを選択して
サービスをデプロイします。これにより、イメージ、イングレス、プローブがポート8000用に切り替わります。
これらのデプロイ パラメーターを削除しないでください。

統合に使用する主要な Bicep 入力は引き続き `environmentName`, `location`,
で、オプションの `apiImage`. `main.parameters.json` はこれらを `AZURE_ENV_NAME`,
`AZURE_LOCATION`に設定し、 `SERVICE_API_IMAGE_NAME` (はブートストラップ時のフォールバックとします。).
サービスのデプロイでは主要な出力の `AZURE_CONTAINER_ENVIRONMENT_ID`,
`AZURE_CONTAINER_REGISTRY_NAME`と `AZURE_CONTAINER_REGISTRY_ENDPOINT`.
を使用して `API_NAME`, `API_ENDPOINT`および `AZURE_RESOURCE_GROUP` 検証します。
新たにユーザーが指定する認証情報やプロビジョニング パラメーターはありません。

## CRUD の検証

同じレプリカがアクティブな間に、以下を順番に実行します：

```bash
# Create: HTTP 201; note the returned id (1 for a fresh process).
curl -i -X POST "${API_URL}/api/items" \
  -H "Content-Type: application/json" \
  -d '{"name":"Test Item","description":"My first item"}'

# Read list: HTTP 200, total 1 in a fresh process.
curl --fail-with-body "${API_URL}/api/items"

# Replace 1 if your create response returned another id.
curl --fail-with-body "${API_URL}/api/items/1"
curl -i -X PUT "${API_URL}/api/items/1" \
  -H "Content-Type: application/json" -d '{"name":"Updated Item"}'
curl -i -X DELETE "${API_URL}/api/items/1"
curl -i "${API_URL}/api/items/1"
```

成功時：POST は201、読み取りは/PUT は200、DELETE は本文なしで204、その後、存在しない項目へのアクセスは404です。
不正な形式の/オブジェクト以外の JSON、空の/文字列以外の名前、または文字列以外の説明
は400を返します。不正なリクエストによって項目が作成または変更されることはありません。
リクエスト間で項目が消えた場合は、再起動またはゼロスケールを確認してください。
これは意図的なインメモリの制約であり、永続化の問題ではありません。

| エンドポイント | メソッド |
|---|---|
| `/` | GET — サービス情報 |
| `/health` | GET — ライブネス/レディネス |
| `/api/items` | GET、POST |
| `/api/items/{id}` | GET、PUT、DELETE |

## ログと構成

```bash
az containerapp logs show --name "$API_NAME" --resource-group "$RG_NAME" --follow
```

期待される内容：Gunicorn の起動、リクエストのアクセス ログ、アプリケーション メッセージ。
`azd monitor --logs` を実行するとポータルのビューが開きます。ターミナルへのストリーミングではありません。
Application Insights はプロビジョニングされていますが、 **この Flask コードでは計装されていません**;
標準出力ログには Container Apps の/Log Analytics を使用してください。

を編集して `infra/app/api.bicep` CPU、/メモリ、レプリカの上限、またはスケール ルールを変更し、その後
を実行します `azd up`。デフォルトは0.5 vCPU、1 GiB、最小レプリカ数0 / 最大レプリカ数1、
HTTP のしきい値は同時リクエスト50件です。ゼロスケールによりコールド スタートの遅延が発生することがあります。

レジストリ管理者パスワードは無効になっています。アプリは
独自のマネージド ID と、レジストリにスコープされた `AcrPull` 割り当てを使用して、プライベート イメージをプルします。
この例を応用する場合も、ID とロール割り当てはアプリ モジュールに含めてください。
生成されるアプリ名が
Container Apps の32文字制限に収まるよう、環境名は25文字までに制限されています。

任意の `azd env set MAX_REPLICAS`, `API_KEY`, `LOG_LEVEL`または
`SCALE_TO_ZERO_TIMEOUT` の値は、 **このテンプレートやアプリには接続されていません。**.
値を設定しても、自動的にランタイム環境変数になるわけではありません。
イメージはポート8000に明示的にバインドします。ポートを変更する場合は Dockerfile、Bicep のイングレス、プローブを
まとめて更新してください。

## ファイル

```text
azure.yaml
infra/main.bicep
infra/main.parameters.json
infra/app/container-apps.bicep       # Environment, registry, monitoring
infra/app/api.bicep                  # App, ingress, probes, scale settings
infra/app/api.parameters.json        # Image and resource values for azd deploy
src/app.py
src/Dockerfile
src/requirements.txt
```

## ローカル開発

このサンプルのディレクトリから実行します：

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/requirements.txt
python -m unittest discover -s src -p 'test_app.py' -v
python src/app.py
```

別のターミナルでテストします： `http://localhost:8000/health` と CRUD エンドポイントを。
または、実際のイメージをビルドして実行します：

```bash
docker build -t flask-api:local ./src
docker run --rm -p 8000:8000 flask-api:local
```

期待されるソース テストの結果：5つのテストが成功します。CRUD、不正な JSON、
データを変更しない不正な入力、ヘルス チェック、存在しないルートをテストします。イメージは
非 root ユーザーとして1つの Gunicorn ワーカーで実行されます。プロセス内の辞書を置き換えずに
ワーカー数を増やさないでください。 [バージョンと HTTP テストのガイド](../README.md#versions-and-local-regression-checks)
には、固定されたリリース、公式リファレンス、ミラー構成、実際のコンテナーでのテストが記載されています。

初回デプロイ後にコードのみを変更した場合は、次を実行します： `azd deploy api`.
Bicep を変更した場合は、次を実行します： `azd up` 再プロビジョニングしてデプロイします。

## 実践演習

### 1. 入力の拒否を検証する

**開始点:** デプロイ済み API、 `API_URL` 上記を参照。
**目標:** API が不正な JSON の形式と、名前の欠落を拒否することを確認する。

```bash
curl -i -X POST "${API_URL}/api/items" \
  -H "Content-Type: application/json" -d '[]'
curl -i -X POST "${API_URL}/api/items" \
  -H "Content-Type: application/json" -d '{"name":""}'
```

**成功条件 / 解答:** どちらも500ではなく、JSON エラーを含む400を返す。
**よくある問題:** JSON の Content-Type ヘッダーを省略している。

### 2. 読み取り専用のバージョン エンドポイントを追加する

**開始点:** `src/app.py`. **目標:** API を拡張して再デプロイする。
次のブロックの前に、以下を追加します： `if __name__ == '__main__':` ブロック：

```python
@app.route('/version', methods=['GET'])
def version():
    return jsonify({'version': '1.0.0'})
```

を実行し、 `azd deploy api`を実行します。その後 `curl --fail-with-body "${API_URL}/version"`.
**成功条件:** HTTP 200 と `{"version":"1.0.0"}`.
**よくある問題:** ブロッキング処理の後にルートを配置してしまうこと `app.run()` 次を使って
テストする場合。 `python src/app.py`.

### 理解度チェック

なぜワーカーが1つだけでは永続的なデータを扱えないのでしょうか？1つのプロセスでも、再起動すると
その辞書が失われるためです。本番環境向けのバージョンには、永続的な共有ストレージ、
認証、認可、マイグレーション、テスト、運用監視が必要です。

## コストとトラブルシューティング

これは保証された $ゼロコストのデプロイではありません。Basic レジストリとログ ストレージの/取り込みには、
アプリのコンピューティングがゼロでも料金が発生する場合があります。お使いのリージョンの
[料金計算ツール](https://azure.microsoft.com/pricing/calculator/) を利用してください。

- **Docker ビルドの失敗:** 次を確認してください： `docker info`ネットワーク アクセスと依存関係。
- **アプリが正常でない:** コンソール ログと/システム ログを調べ、イメージのポート、イングレス、
  プローブの設定が一致していることを確認します。Flask のポートにプレースホルダーをプローブしてはいけません。
- **403/権限:** サブスクリプションとリソース作成の権限を確認してください。
- **項目が消える:** 再起動するとインメモリの状態がリセットされ、/ゼロスケールでも同様です。データベースを追加してください
  永続的に動作させるには。

## クリーンアップと次のステップ

```bash
azd down
```

削除の確認プロンプトを確認し、専用のリソース グループが削除されたことを確かめてください。
無関係なデータを含むリソース グループに対して、破壊的なクリーンアップを実行しないでください。

[次へ：データベース アプリ](../../../../../examples/database-app) · [マイクロサービス](../../../../../examples/container-app/microservices) ·
[コンテナーの概要](../README.md) · [コース ホーム](../../../README.md) ·
[問題を報告する](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->