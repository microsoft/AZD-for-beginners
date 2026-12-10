# App Service 上の Flask と Azure SQL

**レベル:** 中級 · **所要時間:** 前提条件を含めて30～60分

このサンプルでは、Python Flask の読み取り専用 API を **Linux App Service** と Basic
Azure SQL データベースにデプロイします。ソース、Bicep、azd の構成が含まれています。これは学習用アプリケーションであり、本番環境に対応したデータベース アーキテクチャではありません。
これは本番環境に対応したデータベース アーキテクチャではありません。

## 学習内容

- Bicep を使用して App Service、SQL、監視リソースをプロビジョニングする。
- 認証情報をコミットせずに、暗号化された SQL 接続を構成する。
- Gunicorn ワーカーの起動前にスキーマを初期化する。
- シードデータ、見つからない場合の応答、データベースの正常性を確認する。

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service — Flask]
    Web -->|ODBC + encrypted SQL connection| SQL[Azure SQL — products table]
    Web -. application log traces .-> AI[Application Insights]
```

リソース: 専用リソース グループ、B1 Linux App Service プラン、Python 3.11 Web
アプリ、SQL サーバーと Basic 2 GB データベース、Application Insights、Log Analytics。
Web App は **ソース/ZIP デプロイと Oryx による依存関係のインストールを使用し**;
`azd deploy` オプションの Dockerfile はビルドもデプロイもしません。

## 前提条件

- レビュー時点での最新安定版 [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
  (リリース: 1.37.2).
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) 検証に使用します。
- Azure サブスクリプション、記載されたリソースを作成する権限、およびリージョンのクォータ。
- Python **3.11** ローカル開発用。コミットされている `pyodbc==5.0.1` には、
  新しい Python バージョンではネイティブ ビルド ツールが必要になる場合があります。
- Microsoft ODBC Driver 18 (または 17) をローカル マシンで SQL Server に接続するために使用します。 `pip install
  pyodbc` システム ドライバーはインストールされません。
  [ODBC のインストール](https://learn.microsoft.com/sql/connect/odbc/download-odbc-driver-for-sql-server).
- オプションのコンテナーをローカルでテストする場合のみ Docker。

```bash
azd version
az version
azd auth login
az login
```

両方のツールで同じサブスクリプションを使用してください。以下のコマンドは Bash を使用します。

## デプロイ

リポジトリのルートから実行します。

```bash
cd examples/database-app
azd env new sql-demo
azd provision
azd deploy
WEB_URL=$(azd env get-value WEB_APP_URI)
WEB_NAME=$(azd env get-value WEB_APP_NAME)
RG_NAME=$(azd env get-value AZURE_RESOURCE_GROUP)
```

サポートされているリージョンを選択します。 `sqlAdminLogin` 既定値は `sqladmin`です。必須の
`sqlAdminPassword` はセキュアなパラメーターです。プロンプトが表示されたら強力なパスワードを入力してください。
デプロイ用の認証情報を Git や問題報告に含めないでください。現在の接続
文字列の補間処理では、パスワードに接続文字列の区切り文字（
など）が含まれないことを想定しています。 `;`このような値を使用する場合は、エスケープ処理を調整してください。

Bicep は、 `init_database()` **を実行する起動コマンドを設定してから、** Gunicorn
ワーカーを起動します。これは、 `app:app` をインポートしても、Python の
ブロックが実行されないため、 `if __name__ == '__main__'` 新しいデータベースでは初期化によって
が作成され、 `products` 5 行が挿入されます。これは学習用の簡単なシードデータであり、
並行実行に対応したマイグレーション フレームワークではありません。インスタンスをスケールアウトする前に、適切なマイグレーションを使用してください。

接続文字列でドライバーが明示的に指定されていない場合、アプリはインストール済みの Microsoft ODBC Driver 18、次に 17 を選択します。
どちらもない場合、起動時に対処方法が明確なインストール エラーが発生します。
選択した App Service ランタイムでドライバーが使用可能かどうかを確認してください。
使用可能だと決めつけないでください。

## 検証

```bash
curl --fail-with-body "${WEB_URL}/"
curl --fail-with-body "${WEB_URL}/health"
curl --fail-with-body "${WEB_URL}/products"
curl --fail-with-body "${WEB_URL}/products/1"
curl -i "${WEB_URL}/products/999"
```

想定される結果:

- `/` はエンドポイント情報を返します。
- `/health` は 200 と `{"status":"healthy","database":"connected"}`.
- `/products` を返し、新しいデータベースではシードされた商品を5件返します。
- `/products/1` は価格1299.99の Laptop を返します。
- 存在しない商品は 404 と `{"error":"Product not found"}`.

API は読み取り専用です。POST/PUT/DELETE ルートやブラウザー UI はありません。
データベース接続に失敗すると、 `/health`から 503 が返されます。これは成功ではありません。

## ファイルと構成

```text
azure.yaml                         # Python App Service source deployment
infra/main.bicep
infra/main.parameters.json
infra/abbreviations.json
infra/resources/sql-server.bicep
infra/resources/sql-database.bicep
infra/resources/app-service-plan.bicep
infra/resources/web-app.bicep       # Settings + initialization/startup command
infra/resources/app-insights.bicep
src/web/app.py
src/web/requirements.txt
src/web/Dockerfile                 # Optional local container, not the azd target
.env.sample
```

`SQL_CONNECTION_STRING` はセキュアな Bicep パラメーターとして Web App モジュールに渡され、
デプロイ出力ではなく App Service の設定に保存されます。
`APPLICATIONINSIGHTS_CONNECTION_STRING` ログのエクスポートを構成します。
`SCM_DO_BUILD_DURING_DEPLOYMENT=true` サーバー側の依存関係のインストールを有効にします。
任意の `azd env` 値を設定しても、アプリの設定が自動的に変更されるわけではありません。

SQL ファイアウォールの `0.0.0.0` 規則では、 **Azure サービスからの接続を許可します。
これには他の顧客のサブスクリプションも含まれ、**, SQL 認証が必要です。これは
このアプリまたはサブスクリプションだけに制限されていません。SQL のパブリック ネットワーク アクセスは有効になっています。
本番環境では、スコープを限定したネットワークと、管理者権限のないアプリケーション ID を使用してください。

## ローカル開発

Python 3.11 と、インストール済みの Microsoft SQL ODBC ドライバーを使用します。

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/web/requirements.txt
export SQL_CONNECTION_STRING='Server=tcp:YOUR_SERVER.database.windows.net,1433;Database=YOUR_DATABASE;UID=YOUR_USER;PWD=YOUR_PASSWORD;Encrypt=yes;TrustServerCertificate=no;Connection Timeout=30;'
python src/web/app.py
```

プレースホルダーは安全に置き換えてください。コピーした `.env` ファイルは、このアプリケーションによって **自動的に読み込まれるわけではありません。**
代わりに、現在のシェルで環境変数をエクスポートしてください。
ノート PC から Azure SQL に接続する場合は、自分のパブリック IP アドレスだけを一時的に許可します。

```bash
SQL_SERVER=$(azd env get-value SQL_SERVER_NAME)
MY_IP=YOUR_PUBLIC_IP
az sql server firewall-rule create -g "$RG_NAME" -s "$SQL_SERVER" \
  -n AllowMyLearningIP --start-ip-address "$MY_IP" --end-ip-address "$MY_IP"
```

テスト後に規則を削除します。

```bash
az sql server firewall-rule delete -g "$RG_NAME" -s "$SQL_SERVER" -n AllowMyLearningIP
```

このサンプル ディレクトリからのオプションのコンテナー テスト:

```bash
docker build -t sql-flask:local src/web
docker run --rm -p 8000:8000 -e SQL_CONNECTION_STRING sql-flask:local
```

このイメージは、Bookworm ベースに合った Debian 12 のパッケージ リポジトリを使って Driver 18 をインストールし、
データベースを一度初期化してから Gunicorn を起動します。

## 監視とトラブルシューティング

起動時の問題を診断する際は、/を有効にして App Service のファイルシステム アプリケーション ログをストリーミングします。

```bash
az webapp log config --name "$WEB_NAME" --resource-group "$RG_NAME" \
  --application-logging filesystem --level information
az webapp log tail --name "$WEB_NAME" --resource-group "$RG_NAME"
```

このコードは、アプリケーションの **ログ トレース** をレガシーな OpenCensus ハンドラー経由でエクスポートします。
Flask のリクエストに関する自動トレース、/依存関係のトレース、Live Metrics、
SQL 監査、診断設定、アラートは構成しません。これらには個別の設定が必要です。
新しいインストルメンテーションでは、Azure Monitor OpenTelemetry を推奨します。

API リクエストを行った後、Application Insights のログで次を確認します。

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products" or message contains "Health check"
| project timestamp, message, severityLevel
```

取り込みには時間がかかることがあります。リクエスト テーブルや Live Metrics のアクティビティは、
このログのみのインストルメンテーションの完了条件ではありません。

- **ドライバーが見つからない:** ランタイムで `pyodbc.drivers()` を確認し、
  サポートされている Microsoft ODBC ドライバーをインストールしてください。Python パッケージだけでは不十分です。
- **接続エラー:** SQL の設定、認証情報、ファイアウォール、選択した
  サブスクリプションを確認してください。エラーを回避するために暗号化を無効にしないでください。
- **products テーブルが見つからない:** Bicep の起動コマンドがデプロイされていることを確認してください。
  だけを `gunicorn app:app` 起動しても初期化は行われません。
- **パッケージのビルドに失敗する:** Python 3.11 を使用するか、ネイティブ ビルドの前提条件を用意してください。
- **価格がゼロのデータ:** ゼロは有効な小数価格です。シリアル化するときは 0.0 にし、
  ではなく `null`.

## 実践演習

### 演習 1: 商品が見つからない場合の動作を確認する

**開始地点:** デプロイ済み API と `WEB_URL` 上記のコマンド。
**目標:** レコードが見つからない場合と、データベースが壊れている場合を区別する。
上記のコマンドを使って `/health` と `/products/999` にリクエストを送信します。
**成功条件 / 回答は:** ヘルス チェックが 200、存在しない商品が 404 (であり、500 や 503 ではないこと。).
**よくある問題:** 見つからないという応答は、SQL 接続が壊れている証拠だと思い込むこと。

### 演習 2: シード値を変更する

**開始地点:** サンプル データベースに接続した Azure SQL クエリ エディター。
**目標:** API のデータがプロセスのメモリではなく SQL に保存されていることを示す。

```sql
UPDATE products SET price = 0 WHERE id = 1;
SELECT id, name, price FROM products WHERE id = 1;
```

次のリクエストを実行します。 `${WEB_URL}/products/1`. **成功条件:** price が `0.0`であり、 `null`.
ではないこと。値を元に戻します。

```sql
UPDATE products SET price = 1299.99 WHERE id = 1;
```

**よくある問題:** Python のシード リストを編集しても、すでに SQL にある行は更新されません。
本番データベースに対してスキーマの/データ演習を実行しないでください。

### 演習 3: 読み取り専用の件数エンドポイントを追加する

**開始地点:** `src/web/app.py`.
**目標:** パラメーター不要の集計クエリを使って API を拡張する。
ブロックの前に、次を `if __name__ == '__main__':` 追加します。

```python
@app.route('/product-count')
def product_count():
    from contextlib import closing
    with closing(get_db_connection()) as conn, closing(conn.cursor()) as cursor:
        cursor.execute("SELECT COUNT(*) FROM products")
        return jsonify({'count': cursor.fetchone()[0]})
```

を実行し、次に `azd deploy web`へリクエストを送信します。 `${WEB_URL}/product-count`.
**成功条件:** 変更していないシード済みデータベースで `{"count":5}` を含む 200 が返ること。
**よくある問題:** ルートを変更しても、再デプロイを忘れること。
本番環境ではエラー処理と/テストを追加してください。この短い演習ではクエリに焦点を当てます。

## コスト、本番環境での不足点、クリーンアップ

B1 App Service と Basic データベースは、プロビジョニング中に課金されます。
Web App を停止しても、App Service プランの課金は <strong>停止</strong> しません。ログやストレージにも追加料金がかかる場合があります。
現在のリージョン別料金については、 [Azure 料金計算ツール](https://azure.microsoft.com/pricing/calculator/)
を使用してください。F1 に切り替える場合も、 `alwaysOn`;
を無効にする必要があります。これは一行の変更でそのまま置き換えられるものではありません。SQL Serverless が自動的に無料になるわけではありません。

本番環境で必要となる作業には、最小権限のアプリ ID（ (SQL 管理者ではないもの）、),
認証、/認可、プライベート ネットワーク、安全なマイグレーション、接続
プーリング、/ライフサイクルのレビュー、テレメトリ、監査、アラート、テスト、復旧手順が含まれます。
Redis キャッシュやテーブルの追加は開発上のアイデアであり、実装済みの演習ではありません。

このサンプル ディレクトリから実行します。

```bash
azd down
```

削除プロンプトを確認し、専用リソース グループが削除されたことを確認してください。
無関係なデータを含むグループは削除しないでください。

[コンテナーのサンプル](../../../../examples/container-app) ·
[AI 開発](../../docs/chapter-02-ai-development/README.md) ·
[コースのホーム](../../README.md) · [問題を報告する](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->