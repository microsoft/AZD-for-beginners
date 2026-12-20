# 在 App Service 上使用 Flask 和 Azure SQL

**程度:** 中級 · **時間:** 完成必要條件後需 30–60 分鐘

使用 Azure Developer CLI 部署唯讀 Flask API (`azd`)。此範例使用
Microsoft Entra 權杖，而非 SQL 密碼。受控識別是指派給應用程式的 Azure
識別身分；Azure 會提供其認證。

相同的 **Dockerfile 可在本機與 Linux App Service 上執行**. 不同於來源/ZIP
部署方式，此方式會安裝實際的 Microsoft SQL ODBC 系統驅動程式，以及
Python 套件。不需要密碼、API 金鑰或登錄管理員認證。
。

## 您將學到什麼

您將佈建基礎結構，以部署管理員身分初始化資料庫，接著以獨立的唯讀
識別身分執行 API。

您也會分辨產品不存在 (404) 與資料庫中斷 (就緒端點上的 503
狀態)，並在沒有 Azure 訂用帳戶的情況下執行本機測試。

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service container — Flask]
    Web -->|Entra managed identity + encrypted ODBC| SQL[Azure SQL — products]
    Bootstrap[Deployer's CLI identity — bootstrap only] --> SQL
    ACR[Container Registry] -->|Managed identity pull| Web
    Web -. OpenTelemetry requests and application logs .-> AI[Application Insights]
```

資源：專用資源群組、B1 Linux App Service 方案、容器 Web App、
Basic Azure Container Registry、使用者指派的受控識別、僅限 Entra 的 SQL
伺服器、Basic 2-GB SQL 資料庫、Application Insights 和 Log Analytics。

## 必要條件

部署前請先安裝下列工具。Docker 必須以 Linux 容器模式執行。
主機上的 Python 僅用於標準程式庫部署 Hook；不需要安裝
Flask、pyodbc 或本機 ODBC 驅動程式。

請在 **相同的 Azure 帳戶、租用戶和訂用帳戶** 中使用 `az` 與 `azd`.
預設範本預期使用者是人員部署帳戶，而非 CI 服務主體。

• **Azure Developer CLI:** 穩定版 `azd` **1.40.1 或更新版本**, 並支援 App Service 容器部署。
• **Azure CLI:** 使用可設為 SQL Entra 管理員的識別身分登入。
• **Docker:** 建置並執行 Linux `amd64` 容器，包括在 ARM 開發電腦上。
• **Python:** 主機上需有 Python 3.10+ 以執行 Hook；應用程式映像使用 **3.15.3**, 截至 2026-12-10 已驗證的最新穩定版本。
• **PowerShell 7:** Windows azd Hook 必備。POSIX Hook 使用 `sh` 和 `python3`.
• **Azure 權限:** 建立資源，以及 `Microsoft.Authorization/roleAssignments/write`，例如在部署範圍內具有 Contributor 和 Role Based Access Control Administrator 角色。佈建時會指派 ACR 範圍的 AcrPull 給應用程式，並指派 AcrPush 給部署者。
• **網路:** 請確認電腦的公用輸出 IPv4 位址。VPN 或企業 Proxy 可能會變更 SQL 看到的位址。

```powershell
azd version
az version
docker version
azd auth login
az login
```

Python 相依套件已固定為截至 2026-12-10 檢查過的穩定版本：
Flask 3.1.3、pyodbc 5.5.0、Gunicorn 27.0.1、azure-identity 1.27.1，以及
microsoft-opentelemetry 1.6.0。映像使用 Debian 13 (Trixie)，此版本受
Microsoft ODBC Driver 18 支援，並會從 `msodbcsql18` Microsoft 的 Debian 13 套件庫安裝目前的套件。建置時會接受該驅動程式的 EULA。
。
Docker 建置預設使用公用 PyPI 索引； `PYTHON_PACKAGE_INDEX` 是
組織信任之 HTTPS 套件鏡像的選用建置引數。
請勿將鏡像認證放入建置引數。

## 部署與初始化

以下命令是在存放庫根目錄中使用 PowerShell。請私下提供自己的
公用 IPv4 位址；請勿將帳戶資訊或權杖貼到
Git、問題追蹤或記錄中。 `azd` 會將環境值儲存在遭忽略的 `.azure`
目錄中。

佈建會變更 Azure 資源，並建立本文所述的角色指派。
執行前請先檢閱範本及成本影響。

```powershell
Set-Location examples\database-app
azd env new sql-demo
azd env set SQL_CLIENT_IP (Read-Host "Your public outbound IPv4 address")
azd provision
azd deploy
$WebUrl = azd env get-value WEB_APP_URI
```

出現提示時，請選擇支援的區域。 `AZURE_PRINCIPAL_ID`由 azd 提供的
會成為 SQL Entra 管理員。SQL 密碼驗證已停用。
佈建後會留下待處理的容器映像參考；只有在
建置、推送並選取映像後，網站才會開始提供應用程式服務。 `azd deploy` 。

此 `postprovision` Hook：

1. 建置具有唯一標籤的應用程式映像本機副本。
2. 使用已佈建的訂用帳戶，從 Azure CLI 工作階段取得 SQL 範圍的存取權杖。
   。
3. 將權杖透過 <strong>標準輸入</strong>, 傳入短期執行的容器，而非命令引數、
   環境檔案、映像層或部署輸出。
4. 建立 `dbo.products` 資料表，並且只在資料表為空時加入五筆資料。
5. 為應用程式的受控識別建立包含式資料庫使用者，並授予
   **對 `dbo.products` 的 SELECT 權限**. 。明確依 SID 建立，可避免 SQL 伺服器識別身分需要
   目錄讀取權限。對於 `TYPE = E`
   受控識別，此 SID 會編碼該識別的 **用戶端 ID**, 而非其
   物件/主體 ID。Hook 會讀取 `WEB_IDENTITY_CLIENT_ID`；應用程式則透過
   選取相同的識別身分。 `AZURE_CLIENT_ID`主體 ID 對 Azure 角色指派仍然正確，但不可用於此 SQL SID。
   。
6. 以原子方式提交，或在失敗時復原，然後移除容器和具有唯一標籤的映像。交易式應用程式鎖會序列化 Bootstrap 執行作業。
   。
   交易由 ODBC (`autocommit=False` 與
   `commit()`/`rollback()`)負責；不會額外加入明確的 SQL `BEGIN TRANSACTION` 。
   只有在提交和關閉連線都完成後，才會記錄成功。

應用程式不會在啟動時初始化結構描述或加入資料，也沒有 DDL/寫入
權限。Gunicorn 只負責提供要求服務。Bootstrap 會短暫重試，等待 SQL
就緒。如果失敗，請檢查 CLI 識別身分、SQL Entra 管理員和
防火牆位址，然後重試：

```powershell
azd hooks run postprovision
azd deploy
```

刪除並/取代應用程式識別身分，不會自動重新對應現有的
SQL 使用者：Bootstrap 會失敗，以便管理員先檢查該使用者。
從此範例的舊版密碼驗證版本遷移時，應使用
**新的 azd 環境**; 。將現有伺服器的驗證方式和使用者轉換
是另一項管理遷移作業。

## 驗證已部署的 API

部署後，呼叫下列端點。API 沒有瀏覽器 UI 或寫入
路由。資料表為空是有效狀態；對尚未修改的資料庫，應會看到五個
產品。

`/health` 會檢查應用程式是否能查詢 **實際的 products 資料表**, ，而不只是
開啟連線。因此，它除了連線失敗，也能偵測結構描述不存在及缺少 SELECT
權限。

```powershell
curl.exe --fail-with-body "$WebUrl/"
curl.exe --fail-with-body "$WebUrl/health"
curl.exe --fail-with-body "$WebUrl/products"
curl.exe --fail-with-body "$WebUrl/products/1"
curl.exe -i "$WebUrl/products/999"
```

預期結果：首頁 200；健康狀態 200，並包含 `status: healthy`；五個產品；Laptop 價格為
1299.99；不存在的 ID 回傳 404。資料庫失敗時，健康狀態回傳 503、查詢回傳 500，
且通用錯誤訊息不會回顯連線/帳戶詳細資料。

## 不連線 Azure 的本機驗證

這些命令會建置實際的執行環境，並執行標準程式庫單元測試。
測試會模擬 SQL 連線與認證， <strong>而非</strong> Flask 路由或回應序列化。測試不需要 Azure 登入、SQL 服務、祕密或遙測目的地。
。
。

下方的 HTTP 測試夾具會明確使用 **模擬的 SQL**: ；它會驗證 Gunicorn 和
HTTP 合約，而非 Azure SQL 驗證或 SQL 語法。測試檔案不會納入應用程式映像。
。

```powershell
docker build --platform linux/amd64 -t database-app:local .\src\web
$Sample = (Get-Location).Path
docker run --rm --platform linux/amd64 --mount "type=bind,source=$Sample,target=/sample,readonly" `
  database-app:local python -m unittest discover -s /sample/tests -v
```

如要進行即時本機 HTTP 冒煙測試，請選擇唯一的容器名稱和未使用的連接埠：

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

請稍候，讓 Gunicorn 啟動後再傳送要求。如要檢查失敗情況，
請正常執行映像 **且不提供 SQL 設定**: `/` 仍會回傳 200，而 `/health`
則會回傳 503。刻意不提供任何可啟用假資料庫的執行階段開關。

不進行佈建即可編譯基礎結構：

```powershell
az bicep build --file .\infra\main.bicep --stdout | Out-Null
```

## 使用真實 SQL 進行本機開發

原生開發環境請使用已安裝的 Python 3.15 和 Microsoft ODBC Driver 18。
若未設定 `AZURE_CLIENT_ID` ，應用程式會使用您的 Azure CLI 識別身分。Azure 會在已部署的容器中，將
該變數設為指派的受控識別。

請以已佈建的 SQL Entra 管理員身分登入，或請管理員
建立具有適當資料庫權限的獨立開發人員使用者。請確認
開發人員防火牆規則符合目前的輸出位址。

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --index-url https://pypi.org/simple -r .\src\web\requirements.txt
$env:SQL_SERVER = azd env get-value SQL_SERVER
$env:SQL_DATABASE = azd env get-value SQL_DATABASE
Remove-Item Env:AZURE_CLIENT_ID -ErrorAction SilentlyContinue
python .\src\web\app.py
```

`.env.sample` 是參考， <strong>不會自動載入</strong>. 。應用程式會從個別的主機名稱
和資料庫設定建構/加密的連線字串，並為每個連線提供
新的 Entra 存取權杖。ODBC 連線共用已停用，因此不會意外重複使用已關閉且經權杖驗證的連線。
。

## 監視與疑難排解

應用程式使用 **Microsoft OpenTelemetry Distro**, ，這是
Microsoft Learn 目前建議用於新的 Python 檢測及 OpenCensus 遷移的方案。
它會在 Flask 之前初始化，且只選取指定的 `database_app` 記錄器。
Application Insights 設定由基礎結構提供，不會提交
連線字串，也不會列印部署輸出。

若有設定
`APPLICATIONINSIGHTS_CONNECTION_STRING` ，便會啟用自動 Flask 要求遙測和具名應用程式記錄。這不會 <strong>設定</strong> SQL 稽核、SQL 相依性 Span、警示或私人網路。
本機測試會停用遙測。請勿在同一個程序中同時初始化 Microsoft 和 Azure Monitor
發行套件，也不要啟用重複的 App Service 自動檢測。
。

傳送要求後，請檢查 Application Insights Logs，並預留資料擷取延遲時間：

```kusto
requests
| where timestamp > ago(1h)
| project timestamp, name, resultCode, success
```

• **映像部署失敗:** 請檢查 azd 版本、Docker、ACR 端點輸出和登錄角色指派傳播狀況。傳播完成後再重試 `azd deploy` ；請勿啟用登錄管理員密碼。
• **ODBC 錯誤:** 映像會安裝 Driver 18 和 `libgssapi-krb5-2`。原生開發需要相同的支援驅動程式；只安裝 pyodbc 並不足夠。
• **Bootstrap 失敗:** 確認 CLI 識別身分和訂用帳戶與 azd 相符，檢查 `SQL_CLIENT_IP`，然後重新執行 Hook。Hook 刻意不顯示原始認證/驅動程式例外。
  失敗資訊只會回報 SQLSTATE 和數字 SQL 錯誤碼，不會顯示驅動程式的
  訊息。SQLSTATE `42000` 搭配 SQL 錯誤碼 `40615` 表示 SQL 防火牆拒絕連線。
  透過 Proxy 存取的 HTTPS IP 回聲服務，可能會回報不同於 SQL 使用之輸出位址的公用
  IP/TDS 連線。請私下確認實際的
  SQL 用戶端輸出位址，並且只允許該確切的 IPv4 位址；
  疑難排解時絕不可將防火牆放寬至允許所有用戶端位址。
• **健康狀態 503:** 檢查結構描述、包含式使用者 SID、SELECT 授權和 SQL 防火牆。絕不可為了略過連線錯誤而停用 TLS 驗證。
  執行階段記錄只包含 SQLSTATE 和數字 SQL 錯誤碼。若登入失敗，請確認 SQL SID 編碼的是所選受控識別的
  用戶端 ID **。**.
  Bootstrap 會刻意拒絕 SID 不同的現有使用者；管理員必須檢查並重新建立該範例使用者，而不能逕自
  重新對應。
  。
• **結構描述變更:** 請更新管理 Bootstrap/遷移並重新執行 Hook。 `azd deploy` 本身刻意無法變更結構描述。

## 練習、成本與清除

嘗試查詢不存在的產品 ID，然後以管理員身分透過 SQL Query
Editor 將某項產品的價格設為零。 `/products/1` 應回傳 `0.0`，而非 `null`.
。完成後請還原原始價格。請勿使用正式環境資料進行練習。

B1 App Service、Basic SQL 和 Basic ACR 會持續產生費用；Log Analytics
擷取和儲存也可能增加成本。停止 Web App 並不會停止 App Service
方案費用。請參閱 [價格計算機](https://azure.microsoft.com/pricing/calculator/).

**教學上的簡化處:** SQL 已啟用公用網路。 `AllowAzureServices`
允許來自其他客戶訂用帳戶的 Azure 流量，以及
此應用程式的流量，但仍須通過 Entra 授權。 `DeveloperBootstrap` 允許
您提供的單一 IP 位址，且該規則會持續保留，讓重新執行 Bootstrap 時/仍可進行本機開發。
不再需要時請移除此規則，或使用 azd 移除整個範例。
正式環境還需要 API 驗證、私人/範圍網路、正式的
遷移、可觀測性檢視、備份/復原測試，以及相依套件更新。

```powershell
$Group = azd env get-value AZURE_RESOURCE_GROUP
$Server = azd env get-value SQL_SERVER_NAME
az sql server firewall-rule delete -g $Group -s $Server -n DeveloperBootstrap
# A future azd provision recreates the declared firewall rule.
azd down
```

檢查刪除提示，並且只移除此範例的專用資源。
使用 `docker image rm database-app:local`.

## 官方參考資料

本實作於 **2026-12-10**.
雲端部署、Entra 驗證/權限和遙測資料擷取，仍
須使用實際訂用帳戶驗證；本機模擬無法證明這些項目。

• [Python 穩定版本](https://www.python.org/downloads/)
• [Microsoft OpenTelemetry：Python 設定](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)
• [Microsoft OpenTelemetry Distro 原始碼](https://github.com/microsoft/opentelemetry-distro-python)
• [使用 azd 的 App Service 容器](https://learn.microsoft.com/azure/developer/azure-developer-cli/app-service-containers)
• [azd Hook](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility)
• [Linux 上的 ODBC Driver 18](https://learn.microsoft.com/sql/connect/odbc/linux-mac/installing-the-microsoft-odbc-driver-for-sql-server)
• [ODBC Entra 存取權杖](https://learn.microsoft.com/sql/connect/odbc/using-azure-active-directory)
• [使用 SID 和 TYPE 的 CREATE USER](https://learn.microsoft.com/sql/t-sql/statements/create-user-transact-sql)
• [Azure SQL Entra 設定](https://learn.microsoft.com/azure/azure-sql/database/authentication-aad-configure)

[容器範例](../../../../examples/container-app) · [課程首頁](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->