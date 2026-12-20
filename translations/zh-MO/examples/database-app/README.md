# Flask 和 App Service 上的 Azure SQL

**程度:** 中級 · **時間:** 完成先決條件後需 30–60 分鐘

使用 Azure Developer CLI 部署唯讀 Flask API (`azd`)。此範例使用
Microsoft Entra 權杖，而非 SQL 密碼。受控識別是指派給應用程式的 Azure
識別；Azure 會提供其認證。

此 **相同的 Dockerfile 可在本機和 Linux App Service 上執行**. 與原始碼/ZIP
部署不同，此方式會安裝實際的 Microsoft SQL ODBC 系統驅動程式，以及
Python 套件。無需密碼、API 金鑰或登錄管理員認證。
。

## 你將學到甚麼

你會佈建基礎結構、以部署管理員身分初始化資料庫，然後以獨立的唯讀識別
執行 API。

你亦會分辨產品不存在 (404) 與資料庫中斷 (就緒端點上的 503
，並在沒有 Azure 訂用帳戶的情況下執行本機測試。)。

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

## 先決條件

部署前，請安裝以下工具。Docker 必須正在執行 Linux 容器。
主機上的 Python 只會執行標準程式庫部署掛鈎；無需安裝
Flask、pyodbc 或本機 ODBC 驅動程式。

使用 **相同的 Azure 帳戶、租用戶和訂用帳戶** 執行 `az` 和 `azd`.
預設範本需要人員部署使用者，而非 CI 服務主體。

• **Azure Developer CLI:** 穩定版 `azd` **1.40.1 或更新版本**, 並支援 App Service 容器部署。
• **Azure CLI:** 使用可成為 SQL Entra 管理員的識別登入。
• **Docker:** 建置並執行 Linux `amd64` 容器，包括在 ARM 開發機器上。
• **Python:** 主機上需有 Python 3.10+ 以執行掛鈎；應用程式映像會使用 **3.15.3**, 截至 2026-12-10 已驗證的最新穩定版本。
• **PowerShell 7:** Windows azd 掛鈎必需。POSIX 掛鈎使用 `sh` 和 `python3`.
• **Azure 權限:** 建立資源，以及 `Microsoft.Authorization/roleAssignments/write`（例如在部署範圍內具有 Contributor 和 Role Based Access Control Administrator 權限）。佈建時會將範圍限定於 ACR 的 AcrPull 指派給應用程式，並將 AcrPush 指派給部署者。
• **網絡:** 請了解你機器的公用對外 IPv4 位址。VPN 或公司 Proxy 可能會改變 SQL 所見的位址。

```powershell
azd version
az version
docker version
azd auth login
az login
```

Python 相依套件已固定為截至 2026-12-10 檢查過的穩定版本：
Flask 3.1.3、pyodbc 5.5.0、Gunicorn 27.0.1、azure-identity 1.27.1，以及
microsoft-opentelemetry 1.6.0。映像使用 Debian 13 (Trixie)，由
Microsoft ODBC Driver 18 支援，並從 `msodbcsql18` 安裝目前的套件
Microsoft 的 Debian 13 套件庫。建置時會接受該驅動程式的 EULA。
Docker 建置預設使用公用 PyPI 索引； `PYTHON_PACKAGE_INDEX` 是
組織信任的 HTTPS 套件鏡像的選用建置引數。
切勿將鏡像認證放在建置引數中。

## 部署及初始化

以下命令在存放庫根目錄中使用 PowerShell。請私下提供你自己的
公用 IPv4 位址；切勿將帳戶資料或權杖貼到
Git、問題追蹤或記錄中。 `azd` 會將環境值儲存在遭忽略的 `.azure`
目錄中。

佈建會變更 Azure 資源，並建立文件所述的角色指派。
執行前請檢視範本及成本影響。

```powershell
Set-Location examples\database-app
azd env new sql-demo
azd env set SQL_CLIENT_IP (Read-Host "Your public outbound IPv4 address")
azd provision
azd deploy
$WebUrl = azd env get-value WEB_APP_URI
```

提示時選擇受支援的區域。 `AZURE_PRINCIPAL_ID`由 azd 提供的此值
會成為 SQL Entra 管理員。SQL 密碼驗證已停用。
佈建會保留待處理的容器映像參照；只有在
建置、推送並選取其映像後，網站才會開始提供應用程式服務。 `azd deploy` 。

此 `postprovision` 掛鈎：

1. 建置並建立唯一標籤的應用程式映像本機副本。
2. 使用 Azure CLI 工作階段取得 SQL 範圍的存取權杖，並使用已
   佈建的訂用帳戶。
3. 將該權杖傳給一個短暫執行的容器，透過 <strong>標準輸入</strong>, 而非命令引數、
   環境檔案、映像層或部署輸出。
4. 建立 `dbo.products` 並只在資料表為空時植入五筆資料。
5. 為應用程式的受控識別建立包含式資料庫使用者，並授予
   **對 `dbo.products` 僅限**. 使用以 SID 明確建立使用者，可避免要求 SQL 伺服器識別具備
   目錄讀取權限。對於 `TYPE = E`
   受控識別，此 SID 會編碼該識別的 **用戶端 ID**, 而非其
   物件/主體 ID。掛鈎會讀取 `WEB_IDENTITY_CLIENT_ID`；應用程式則透過
   選取相同的識別。 `AZURE_CLIENT_ID`主體 ID 對
   Azure 角色指派仍然正確，但不得用於此 SQL SID。
6. 以原子方式提交，或在失敗時回復，然後移除其容器和
   唯一標籤的映像。交易式應用程式鎖會序列化引導程序執行。
   交易擁有權由 ODBC (`autocommit=False` 和
   `commit()`/`rollback()`)維持；不會額外加入明確的 SQL `BEGIN TRANSACTION` 。
   只有在提交及關閉連線完成後，才會記錄成功。

應用程式不會在啟動時初始化結構描述或植入資料，也沒有 DDL/寫入
權限。Gunicorn 只負責提供要求。引導程序會短暫重試，等待 SQL
就緒。如果失敗，請檢查 CLI 識別、SQL Entra 管理員和
防火牆位址，然後重試：

```powershell
azd hooks run postprovision
azd deploy
```

刪除/取代應用程式識別不會自動重新對應現有的
SQL 使用者：引導程序會失敗，讓管理員先檢查該使用者。
從此範例的舊版密碼驗證版本遷移時，應使用
**新的 azd 環境**; 將現有伺服器的驗證方式和使用者轉換
屬於另一項管理遷移。

## 驗證已部署的 API

部署後，呼叫以下端點。此 API 沒有瀏覽器 UI 或寫入
路由。資料表為空亦屬有效狀態；在尚未修改的資料庫上，你應會看到五個
產品。

`/health` 會檢查應用程式能否查詢 **實際的 products 資料表**, 而不只是
開啟連線。因此，它亦會偵測結構描述缺失及 SELECT 權限不足，並檢查連線故障。
。

```powershell
curl.exe --fail-with-body "$WebUrl/"
curl.exe --fail-with-body "$WebUrl/health"
curl.exe --fail-with-body "$WebUrl/products"
curl.exe --fail-with-body "$WebUrl/products/1"
curl.exe -i "$WebUrl/products/999"
```

預期結果：首頁 200；health 200，並包含 `status: healthy`；五個產品；Laptop 售價
1299.99；不存在的 ID 回傳 404。資料庫故障會令 health 回傳 503、query 回傳 500，
並顯示不會洩漏連線/帳戶資料的通用錯誤。

## 無需 Azure 的本機驗證

這些命令會建置實際的執行環境，並執行標準程式庫單元測試。
測試會模擬 SQL 連線和認證， <strong>而非</strong> Flask 路由或回應
序列化。無需 Azure 登入、SQL 服務、密碼或遙測目的地。
。

以下 HTTP 測試裝置會明確使用 **模擬的 SQL**: ；它會驗證 Gunicorn 和
HTTP 合約，而非 Azure SQL 驗證或 SQL 語法。測試檔案不會包含在
應用程式映像中。

```powershell
docker build --platform linux/amd64 -t database-app:local .\src\web
$Sample = (Get-Location).Path
docker run --rm --platform linux/amd64 --mount "type=bind,source=$Sample,target=/sample,readonly" `
  database-app:local python -m unittest discover -s /sample/tests -v
```

如要執行本機 HTTP 冒煙測試，請選擇唯一的容器名稱和未使用的連接埠：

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

先稍候片刻，讓 Gunicorn 啟動，再發出要求。如要檢查失敗情況，
請正常執行映像 **但不設定 SQL 設定**: `/` 仍會回傳 200，而 `/health`
會回傳 503。刻意不提供可啟用虛假資料庫的執行階段開關。

不進行佈建而編譯基礎結構：

```powershell
az bicep build --file .\infra\main.bicep --stdout | Out-Null
```

## 使用實際 SQL 進行本機開發

原生開發時，請使用已安裝的 Python 3.15 和 Microsoft ODBC Driver 18。
若未設定 `AZURE_CLIENT_ID` ，應用程式會使用你的 Azure CLI 識別。Azure 會在已部署的容器中將
該變數設為已指派的受控識別。

以已佈建的 SQL Entra 管理員身分登入，或請管理員
建立具有適當資料庫權限的個別開發人員使用者。確保
開發人員防火牆規則符合你目前的對外位址。

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --index-url https://pypi.org/simple -r .\src\web\requirements.txt
$env:SQL_SERVER = azd env get-value SQL_SERVER
$env:SQL_DATABASE = azd env get-value SQL_DATABASE
Remove-Item Env:AZURE_CLIENT_ID -ErrorAction SilentlyContinue
python .\src\web\app.py
```

`.env.sample` 是參照， <strong>不會自動載入</strong>. 應用程式會建立
加密連線字串，使用分開的主機名稱/資料庫設定，並為每個連線提供
新的 Entra 存取權杖。ODBC 連線集區已停用，避免
意外重用已關閉的權杖驗證連線。

## 監控及疑難排解

應用程式使用 **Microsoft OpenTelemetry Distro**, 目前由
Microsoft Learn 推薦用於新的 Python 插樁及 OpenCensus 遷移。
它會在 Flask 之前初始化，且只選取指定的 `database_app` logger。
Application Insights 設定透過基礎結構提供，不會提交
連線字串或輸出部署資料。

提供
`APPLICATIONINSIGHTS_CONNECTION_STRING` 時，系統會啟用 Flask 要求自動遙測和具名應用程式記錄。這不會 <strong>為</strong> 設定
SQL 稽核、SQL 相依性追蹤、警示或私人網絡。本機測試
會停用遙測。切勿在同一個程序中同時初始化 Microsoft 和 Azure Monitor
發行套件，或啟用重複的 App Service 自動插樁。

處理要求後，請查看 Application Insights Logs，並預留資料擷取延遲時間：

```kusto
requests
| where timestamp > ago(1h)
| project timestamp, name, resultCode, success
```

• **映像部署失敗:** 檢查 azd 版本、Docker、ACR 端點輸出及登錄角色指派的傳播情況。待傳播完成後 `azd deploy` 重試；切勿啟用登錄管理員密碼。
• **ODBC 錯誤:** 映像會安裝 Driver 18 和 `libgssapi-krb5-2`。原生開發需要相同的受支援驅動程式；只安裝 pyodbc 並不足夠。
• **引導程序失敗:** 確認 CLI 識別和訂用帳戶與 azd 相符，檢查 `SQL_CLIENT_IP`，然後重新執行掛鈎。掛鈎會刻意隱藏原始認證/驅動程式例外。
  失敗訊息只會回報 SQLSTATE 和數字 SQL 錯誤代碼，絕不會顯示驅動程式的
  訊息。SQLSTATE `42000` 連同 SQL 代碼 `40615` 表示 SQL 防火牆拒絕連線。
  透過 Proxy 存取 HTTPS IP 回應服務時，回報的公用
  IP 可能與 SQL/TDS 連線所使用的對外位址不同。請私下確認實際的
  SQL 用戶端對外位址，並只允許該確切 IPv4 位址；
  疑難排解時，切勿將防火牆範圍擴大至所有用戶端位址。
• **Health 503:** 檢查結構描述、包含式使用者 SID、SELECT 授權和 SQL 防火牆。切勿為繞過連線錯誤而停用 TLS 驗證。
  執行階段記錄只包含 SQLSTATE 和數字 SQL 代碼。如登入失敗，
  請確認 SQL SID 編碼的是所選受控識別的 **用戶端 ID**.
  引導程序會刻意拒絕 SID 不同的現有使用者；管理員
  必須檢查並重新建立該範例使用者，而非在未經確認的情況下
  重新對應。
• **結構描述變更:** 更新管理員引導程序/遷移並重新執行掛鈎。 `azd deploy` 本身刻意無法變更結構描述。

## 練習、成本及清理

嘗試使用不存在的產品 ID，然後以管理員身分透過 SQL Query
Editor 將某個產品的價格設為零。 `/products/1` 應回傳 `0.0`，而非 `null`.
之後還原原本價格。切勿在生產資料上練習。

B1 App Service、Basic SQL 和 Basic ACR 會持續產生費用；Log Analytics
資料擷取和儲存亦可能增加成本。停止 Web App 不會停止 App Service
方案費用。請參閱 [定價計算器](https://azure.microsoft.com/pricing/calculator/).

**教學上的簡化做法:** 已啟用 SQL 公用網絡。 `AllowAzureServices`
允許來自其他客戶訂用帳戶的 Azure 流量，以及
此應用程式的流量，但仍須通過 Entra 授權。 `DeveloperBootstrap` 會允許你提供的
單一 IP，並會保留該規則，方便重新執行引導程序時/進行本機開發。
不再需要時請移除該規則，或使用 azd 移除整個範例。
生產環境亦需要 API 驗證、範圍/受限的網絡、正式的
遷移、可觀測性檢視、備份/復原測試及相依套件更新。

```powershell
$Group = azd env get-value AZURE_RESOURCE_GROUP
$Server = azd env get-value SQL_SERVER_NAME
az sql server firewall-rule delete -g $Group -s $Server -n DeveloperBootstrap
# A future azd provision recreates the declared firewall rule.
azd down
```

檢視刪除提示，只移除範例的專用資源。
使用以下命令移除你自己的本機測試映像： `docker image rm database-app:local`.

## 官方參考資料

此實作已根據以下來源於 **2026-12-10**.
檢視。雲端部署、Entra 驗證/權限及遙測資料擷取仍
需使用實際訂用帳戶驗證；本機模擬無法證明這些項目有效。

• [Python 穩定版本](https://www.python.org/downloads/)
• [Microsoft OpenTelemetry：Python 設定](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)
• [Microsoft OpenTelemetry Distro 原始碼](https://github.com/microsoft/opentelemetry-distro-python)
• [使用 azd 的 App Service 容器](https://learn.microsoft.com/azure/developer/azure-developer-cli/app-service-containers)
• [azd 掛鈎](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility)
• [Linux 上的 ODBC Driver 18](https://learn.microsoft.com/sql/connect/odbc/linux-mac/installing-the-microsoft-odbc-driver-for-sql-server)
• [ODBC Entra 存取權杖](https://learn.microsoft.com/sql/connect/odbc/using-azure-active-directory)
• [使用 SID 和 TYPE 的 CREATE USER](https://learn.microsoft.com/sql/t-sql/statements/create-user-transact-sql)
• [Azure SQL Entra 設定](https://learn.microsoft.com/azure/azure-sql/database/authentication-aad-configure)

[容器示例](../../../../examples/container-app) · [課程首頁](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->