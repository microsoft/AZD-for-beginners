# App Service での Flask と Azure SQL

**レベル:** 中級・ **所要時間:** 前提条件を満たした状態で30～60分

Azure Developer CLI を使って読み取り専用の Flask API をデプロイする (`azd`)。このサンプルでは
SQL パスワードの代わりに Microsoft Entra トークンを使用します。マネージド ID は、アプリケーションに割り当てられる Azure
ID です。Azure がその資格情報を提供します。

同じ **Dockerfile をローカルと Linux App Service の両方で実行します**. ソース/ZIP
デプロイとは異なり、Python パッケージに加えて実際の Microsoft SQL ODBC システムドライバーもインストールします。
パスワード、API キー、レジストリ管理者の資格情報は
不要です。

## 学習内容

インフラストラクチャをプロビジョニングし、デプロイ管理者としてデータベースを初期化した後、
別の読み取り専用 ID として API を実行します。

また、製品が存在しない場合とデータベース障害を区別する方法を学びます。 (404) 準備状況エンドポイントで (503
が返る場合)と、Azure サブスクリプションなしでローカルテストを実行する方法も学びます。

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service container — Flask]
    Web -->|Entra managed identity + encrypted ODBC| SQL[Azure SQL — products]
    Bootstrap[Deployer's CLI identity — bootstrap only] --> SQL
    ACR[Container Registry] -->|Managed identity pull| Web
    Web -. OpenTelemetry requests and application logs .-> AI[Application Insights]
```

リソース: 専用リソースグループ、B1 Linux App Service プラン、コンテナー Web アプリ、
Basic Azure Container Registry、ユーザー割り当てマネージド ID、Entra 専用 SQL
サーバー、Basic 2 GB SQL データベース、Application Insights、Log Analytics。

## 前提条件

デプロイするには、以下のツールをインストールしてください。Docker は Linux コンテナーを実行できる必要があります。
ホスト上の Python は標準ライブラリのデプロイフックのみを実行します。
Flask、pyodbc、ローカルにインストールされた ODBC ドライバーは不要です。

デプロイでは **同じ Azure アカウント、テナント、サブスクリプション** を `az` と `azd`.
使用してください。既定のテンプレートが想定するのは、CI サービスプリンシパルではなく、人間のデプロイユーザーです。

• **Azure Developer CLI:** 安定版 `azd` **1.40.1 以降**, で、App Service コンテナーのデプロイに対応していること。
• **Azure CLI:** SQL Entra 管理者になれる ID でサインインします。
• **Docker:** ARM 開発マシンを含め、Linux `amd64` コンテナーをビルドして実行します。
• **Python:** フック用にホストへ Python 3.10 以降をインストールします。アプリケーションイメージでは、 **3.15.3**, 2026-12-10 時点で検証済みの最新安定版を使用します。
• **PowerShell 7:** Windows の azd フックに必要です。POSIX フックでは `sh` と `python3`.
• **Azure のアクセス許可:** リソース作成に加えて、 `Microsoft.Authorization/roleAssignments/write`たとえば、デプロイ対象スコープでの共同作成者とロールベースのアクセス制御管理者が必要です。プロビジョニング時に、アプリには ACR スコープの AcrPull、デプロイ実行者には AcrPush が割り当てられます。
• **ネットワーク:** マシンのパブリック送信 IPv4 アドレスを確認します。VPN や企業プロキシにより、SQL から見えるアドレスが変わる場合があります。

```powershell
azd version
az version
docker version
azd auth login
az login
```

Python の依存関係には、2026-12-10 に確認した安定版を固定しています:
Flask 3.1.3、pyodbc 5.5.0、Gunicorn 27.0.1、azure-identity 1.27.1、
microsoft-opentelemetry 1.6.0。イメージでは Debian 13 (Trixie)を使用します。これは
Microsoft ODBC Driver 18 がサポートするバージョンであり、現在の `msodbcsql18` パッケージを
Microsoft の Debian 13 リポジトリからインストールします。ビルド時にこのドライバーの EULA に同意します。
Docker ビルドでは、既定で公開 PyPI インデックスを使用します。 `PYTHON_PACKAGE_INDEX` は
組織が信頼する HTTPS パッケージミラーを指定するための任意のビルド引数です。
ミラーの資格情報をビルド引数に含めないでください。

## デプロイと初期化

以下のコマンドは、リポジトリのルートから PowerShell を使って実行します。
自身のパブリック IPv4 アドレスは非公開で入力してください。アカウント情報やトークンを
Git、課題、ログに貼り付けないでください。 `azd` は環境値を無視対象の `.azure`
ディレクトリに保存します。

プロビジョニングにより Azure リソースが変更され、記載されたロール割り当てが作成されます。
実行前にテンプレートと費用への影響を確認してください。

```powershell
Set-Location examples\database-app
azd env new sql-demo
azd env set SQL_CLIENT_IP (Read-Host "Your public outbound IPv4 address")
azd provision
azd deploy
$WebUrl = azd env get-value WEB_APP_URI
```

プロンプトが表示されたら、サポートされているリージョンを選択します。 `AZURE_PRINCIPAL_ID`azd から渡される
が SQL Entra 管理者になります。SQL パスワード認証は無効です。
プロビジョニングでは、保留中のコンテナーイメージ参照が残ります。サイトがアプリケーションの提供を開始するのは、
が `azd deploy` イメージをビルド、プッシュし、選択した後です。

この `postprovision` フックは次の処理を行います:

1. アプリケーションイメージの一意なタグ付きローカルコピーをビルドします。
2. プロビジョニングされたサブスクリプションを使い、Azure CLI セッションから SQL スコープのアクセストークンを取得します。
   プロビジョニング済みのサブスクリプションを使用します。
3. そのトークンを、短時間だけ実行するコンテナーの <strong>標準入力</strong>, に渡します。コマンド引数、
   環境ファイル、イメージレイヤー、デプロイ出力には渡しません。
4. を作成し、 `dbo.products` テーブルが空の場合に限り、5 行をシードします。
5. アプリのマネージド ID 用に包含データベースユーザーを作成し、
   **の SELECT 権限を付与します。 `dbo.products` それだけに**. 明示的な SID ベースの作成により、SQL サーバー ID にディレクトリ読み取り
   権限を要求せずに済みます。 `TYPE = E`
   マネージド ID の場合、この SID に含まれるのは ID の **クライアント ID**, であり、
   オブジェクト/プリンシパル ID ではありません。フックは `WEB_IDENTITY_CLIENT_ID`を読み取り、アプリは
   を通じて同じ ID を選択します。 `AZURE_CLIENT_ID`プリンシパル ID は
   Azure ロールの割り当てには引き続き正しい値ですが、この SQL SID には使用できません。
6. アトミックにコミットし、失敗時にはロールバックした後、コンテナーと
   一意なタグ付きイメージを削除します。トランザクションアプリケーションロックにより、ブートストラップの同時実行を直列化します。
   トランザクションの所有権は ODBC と (`autocommit=False` に
   `commit()`/`rollback()`)あります。明示的な SQL `BEGIN TRANSACTION` は追加されません。
   コミットと接続のクローズが完了した後にのみ、成功がログに記録されます。

アプリは起動時にスキーマの初期化やデータのシードを行わず、DDL の/書き込み
権限も持ちません。Gunicorn は単にリクエストを処理します。ブートストラップは SQL の準備が整うまで短時間再試行します。失敗した場合は、CLI ID、SQL Entra 管理者、
ファイアウォールのアドレスを確認してから、再試行してください:
以下を実行します:

```powershell
azd hooks run postprovision
azd deploy
```

アプリケーション ID を削除して置き換えても、既存の/SQL ユーザーが暗黙的に再マッピングされることはありません。管理者がそのユーザーを先に確認できるよう、ブートストラップは失敗します。
このサンプルの旧バージョンからパスワード認証を移行する場合は、
新しい azd 環境を使用してください。
**既存サーバーの認証とユーザーの変換は、**; 別個の管理上の移行作業です。
ご注意ください。

## デプロイした API を確認する

デプロイ後、以下のエンドポイントを呼び出します。API にはブラウザー UI も書き込み
ルートもありません。テーブルが空でも問題ありません。未使用のデータベースでは
5 つの製品が表示されます。

`/health` は、アプリが **実際の products テーブル**, に
接続できるだけでなく、クエリを実行できることを確認します。そのため、接続エラーだけでなく、スキーマや SELECT 権限の不足も検出できます。
詳細は次のとおりです。

```powershell
curl.exe --fail-with-body "$WebUrl/"
curl.exe --fail-with-body "$WebUrl/health"
curl.exe --fail-with-body "$WebUrl/products"
curl.exe --fail-with-body "$WebUrl/products/1"
curl.exe -i "$WebUrl/products/999"
```

期待される結果: home は 200、health は 200 で `status: healthy`を含み、製品は 5 件、Laptop の価格は
1299.99、存在しない ID は 404。データベース障害の場合、health は 503、query は 500 を返します。一般的なエラーのみが返され、接続
アカウントの/詳細は表示されません。

## Azure を使わずにローカルで検証する

以下のコマンドは、実際のランタイムをビルドし、標準ライブラリの単体テストを実行します。
テストでは SQL 接続と資格情報をモックします。 <strong>対象は</strong> Flask のルーティングやレスポンスの
シリアライズではありません。Azure へのログイン、SQL サービス、シークレット、テレメトリの送信先は
不要です。

以下の HTTP フィクスチャでは、 **SQL を明示的にモックします。**: Gunicorn と
HTTP の契約を検証するものであり、Azure SQL 認証や SQL 構文は検証しません。テストファイルは
アプリケーションイメージから除外されます。

```powershell
docker build --platform linux/amd64 -t database-app:local .\src\web
$Sample = (Get-Location).Path
docker run --rm --platform linux/amd64 --mount "type=bind,source=$Sample,target=/sample,readonly" `
  database-app:local python -m unittest discover -s /sample/tests -v
```

ローカルで実際の HTTP スモークテストを行う場合は、一意なコンテナー名と未使用のポートを選択します:

```powershell
$Name = "database-app-mock-$([guid]::NewGuid().ToString('N').Substring(0,12))"
docker run -d --platform linux/amd64 --name $Name -p 127.0.0.1:18080:8000 `
  --mount "type=bind,source=$Sample\tests,target=/tests,readonly" `
  database-app:local gunicorn --bind 0.0.0.0:8000 --pythonpath /app `
  --chdir /tests mock_wsgi:application
try {
    curl.exe --fail-with-body http://127.0.0.1:18080/health
    curl.exe --fail-with-body http://127.0.0.1:18080/products
} finally {
    docker rm -f $Name
}
```

リクエストを送る前に、Gunicorn の起動を少し待ちます。失敗時の動作を確認するには、
イメージを通常どおり実行します。 **SQL の設定なしで**: `/` は 200 のまま、 `/health`
は 503 を返します。偽のデータベースを有効にする実行時スイッチは、意図的に用意していません。

プロビジョニングせずにインフラストラクチャをコンパイルします:

```powershell
az bicep build --file .\infra\main.bicep --stdout | Out-Null
```

## 実際の SQL を使ったローカル開発

ネイティブ開発には、インストール済みの Python 3.15 と Microsoft ODBC Driver 18 を使用します。
が未設定の場合、アプリは Azure CLI の ID を使用します。 `AZURE_CLIENT_ID` Azure はデプロイ済みコンテナー内で、割り当てられたマネージド ID にこの変数を設定します。
プロビジョニング済みの SQL Entra 管理者としてサインインするか、適切なデータベース権限を持つ別の開発者ユーザーを管理者に作成してもらいます。

開発者のファイアウォール規則が現在の送信アドレスと一致することを確認してください。
次を確認します:
以下は参照用で、

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --index-url https://pypi.org/simple -r .\src\web\requirements.txt
$env:SQL_SERVER = azd env get-value SQL_SERVER
$env:SQL_DATABASE = azd env get-value SQL_DATABASE
Remove-Item Env:AZURE_CLIENT_ID -ErrorAction SilentlyContinue
python .\src\web\app.py
```

`.env.sample` 自動的には読み込まれません。 <strong>アプリは</strong>. を組み立てます。
暗号化された接続文字列をホスト名、/データベース設定から作成し、
接続ごとに新しい Entra アクセストークンを提供します。ODBC プーリングは無効化されているため、閉じたトークン認証済み接続が予期せず再利用されることはありません。
を設定します。

## 監視とトラブルシューティング

アプリケーションでは、 **Microsoft OpenTelemetry Distro**, を使用します。これは
新しい Python 計装と OpenCensus の移行向けに、Microsoft Learn が現在推奨しているものです。
Flask の前に初期化され、指定された `database_app` ロガーのみを選択します。
Application Insights の設定はインフラストラクチャから渡され、接続文字列がコミットされたり、
デプロイ出力に表示されたりすることはありません。

が存在する場合、自動的な Flask リクエストテレメトリと名前付きアプリケーションログが有効になります。これは
`APPLICATIONINSIGHTS_CONNECTION_STRING` 次の設定を **行わず、** また
SQL 監査、SQL 依存関係スパン、アラート、プライベートネットワークを構成しません。ローカルテストではテレメトリは無効です。
同じプロセスで Microsoft と Azure Monitor の両方の Distro を初期化したり、App Service の自動計装を重複して有効にしたりしないでください。
リクエストを実行した後、取り込みの遅延を考慮して Application Insights Logs を確認します:

以下を確認します:

```kusto
requests
| where timestamp > ago(1h)
| project timestamp, name, resultCode, success
```

• **イメージのデプロイに失敗する:** azd のバージョン、Docker、ACR エンドポイントの出力、レジストリのロール割り当てが反映されるまでの時間を確認します。 `azd deploy` 反映後に再試行してください。レジストリ管理者パスワードを有効にしないでください。
• **ODBC エラー:** イメージには Driver 18 がインストールされています。 `libgssapi-krb5-2`。ネイティブ開発でも同じサポート対象ドライバーが必要です。pyodbc だけをインストールしても不十分です。
• **ブートストラップに失敗する:** CLI ID とサブスクリプションが azd と一致することを確認し、 `SQL_CLIENT_IP`を確認してから、フックを再実行します。このフックでは、資格情報に関する生の/ドライバー例外を意図的に抑制します。
  エラーでは SQLSTATE と数値の SQL エラーコードのみを報告し、ドライバーの
  メッセージは表示しません。SQLSTATE `42000` と SQL コード `40615` は SQL ファイアウォールによる拒否を示します。
  プロキシ経由で HTTPS の IP 確認サービスにアクセスすると、SQL の送信に使われるアドレスとは異なるパブリック
  IP が報告されることがあります。/TDS 接続で実際に使われる SQL クライアントの
  送信 IP アドレスを非公開で確認し、その IPv4 アドレスだけを許可してください。
  トラブルシューティングのために、すべてのクライアントアドレスに対してファイアウォールを開放しないでください。
• **Health が 503 を返す:** スキーマ、包含ユーザーの SID、SELECT 権限、SQL ファイアウォールを確認します。接続エラーを回避するために TLS 検証を無効化しないでください。
  ランタイムログには SQLSTATE と数値の SQL コードのみが記録されます。ログインに失敗する場合は、SQL SID に選択したマネージド ID の
  が含まれていることを確認してください。 **クライアント ID**.
  ブートストラップは SID が異なる既存ユーザーを意図的に拒否します。管理者はそのサンプルユーザーを暗黙的に再マッピングするのではなく、
  確認して再作成する必要があります。
  ご注意ください。
• **スキーマの変更:** 管理用ブートストラップの/移行を更新し、フックを再実行します。 `azd deploy` だけでは、意図的にスキーマを変更できません。

## 演習、費用、クリーンアップ

存在しない製品 ID を試した後、管理者として SQL Query
Editor から製品の価格をゼロに設定します。 `/products/1` は `0.0`ではなく `null`.
を返すはずです。その後、元の価格に戻してください。本番データを使って試さないでください。

B1 App Service、Basic SQL、Basic ACR には継続的な料金が発生します。Log Analytics の取り込みと保存にも費用がかかる場合があります。Web アプリを停止しても、App Service
プランの料金は止まりません。
については [料金計算ツール](https://azure.microsoft.com/pricing/calculator/).

**を参照してください。:** 教育目的の簡略化 `AllowAzureServices`
SQL のパブリックネットワークが有効です。
では、Entra 認証が適用されるものの、このアプリだけでなく、他の顧客のサブスクリプションからの Azure 発トラフィックも許可されます。 `DeveloperBootstrap` は、指定した
単一の IP を許可し、ブートストラップを再実行しても保持されるため、/ローカル開発で機能します。
不要になったらその規則を削除するか、azd でサンプル全体を削除してください。
本番環境には、API 認証、スコープを限定したプライベート/ネットワーク、正式な
移行、可観測性のレビュー、バックアップ、/復旧テスト、依存関係の更新も必要です。

```powershell
$Group = azd env get-value AZURE_RESOURCE_GROUP
$Server = azd env get-value SQL_SERVER_NAME
az sql server firewall-rule delete -g $Group -s $Server -n DeveloperBootstrap
# A future azd provision recreates the declared firewall rule.
azd down
```

削除の確認プロンプトを確認し、サンプル専用のリソースのみを削除してください。
次のコマンドで、自分のローカルテストイメージを削除します: `docker image rm database-app:local`.

## 公式リファレンス

実装は、以下の情報源に照らして **2026-12-10**.
2026-12-10 にレビュー済みです。/クラウドデプロイ、Entra 認証の
アクセス許可、テレメトリの取り込みを確認するには、実際のサブスクリプションが必要です。ローカルのモックでは検証できません。

• [Python 安定版リリース](https://www.python.org/downloads/)
• [Microsoft OpenTelemetry: Python のセットアップ](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)
• [Microsoft OpenTelemetry Distro のソース](https://github.com/microsoft/opentelemetry-distro-python)
• [azd を使った App Service コンテナー](https://learn.microsoft.com/azure/developer/azure-developer-cli/app-service-containers)
• [azd フック](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility)
• [Linux 上の ODBC Driver 18](https://learn.microsoft.com/sql/connect/odbc/linux-mac/installing-the-microsoft-odbc-driver-for-sql-server)
• [ODBC Entra アクセストークン](https://learn.microsoft.com/sql/connect/odbc/using-azure-active-directory)
• [SID と TYPE を指定した CREATE USER](https://learn.microsoft.com/sql/t-sql/statements/create-user-transact-sql)
• [Azure SQL の Entra 構成](https://learn.microsoft.com/azure/azure-sql/database/authentication-aad-configure)

[コンテナの例](../../../../examples/container-app) · [コースホーム](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->