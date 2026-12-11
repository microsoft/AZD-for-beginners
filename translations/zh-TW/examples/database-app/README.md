# Flask 與 Azure SQL 搭配 App Service

**難度:** 中級 · **時間:** 30–60 分鐘（含先決條件）

此範例會將 Python Flask 唯讀 API 部署至 **Linux App Service** 和 Basic
Azure SQL 資料庫。包含原始程式碼、Bicep 和 azd 設定。這是一個
學習用應用程式，並非可供正式環境使用的資料庫架構。

## 您將學到

- 使用 Bicep 佈建 App Service、SQL 和監視資源。
- 設定加密的 SQL 連線，不將認證提交至版本控制。
- 在啟動 Gunicorn 工作程序前初始化結構描述。
- 驗證植入的資料、找不到項目的回應，以及資料庫健康狀態。

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service — Flask]
    Web -->|ODBC + encrypted SQL connection| SQL[Azure SQL — products table]
    Web -. application log traces .-> AI[Application Insights]
```

資源：專用資源群組、B1 Linux App Service 方案、Python 3.11 Web
App、SQL 伺服器和 Basic 2 GB 資料庫、Application Insights 及 Log Analytics。
Web 應用程式使用 **原始程式碼/ZIP 部署和 Oryx 相依性安裝**;
`azd deploy` 不會建置或部署選用的 Dockerfile。

## 先決條件

- 目前穩定版 [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
  (審閱時發布的版本：1.37.2).
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) 以供驗證。
- Azure 訂用帳戶、建立所列資源的權限，以及區域配額。
- Python **3.11** 供本機開發使用；已提交的 `pyodbc==5.0.1` 可能需要
  較新 Python 版本的原生建置工具。
- Microsoft ODBC Driver 18 (或 17) 供本機電腦上的 SQL Server 使用。 `pip install
  pyodbc` 不會安裝系統驅動程式。請參閱
  [ODBC 安裝說明](https://learn.microsoft.com/sql/connect/odbc/download-odbc-driver-for-sql-server).
- 只有在本機測試選用容器時才需要 Docker。

```bash
azd version
az version
azd auth login
az login
```

請在兩個工具中使用相同的訂用帳戶。以下命令使用 Bash。

## 部署

在存放庫根目錄中執行：

```bash
cd examples/database-app
azd env new sql-demo
azd provision
azd deploy
WEB_URL=$(azd env get-value WEB_APP_URI)
WEB_NAME=$(azd env get-value WEB_APP_NAME)
RG_NAME=$(azd env get-value AZURE_RESOURCE_GROUP)
```

選擇支援的區域。 `sqlAdminLogin` 預設為 `sqladmin`；必要的
`sqlAdminPassword` 是安全參數。出現提示時，請提供強密碼。
請勿將部署認證放入 Git 或問題回報中。目前的連線
字串插值預期密碼不含連線字串分隔符號，例如
例如 `;`；使用這類值前，請調整跳脫處理方式。

Bicep 設定的啟動命令會執行 `init_database()` <strong>再</strong> Gunicorn
工作程序才會啟動。這是必要的，因為匯入 `app:app` 不會執行
Python 的 `if __name__ == '__main__'` 區塊。在全新的資料庫中，初始化程序
會建立 `products` 並插入五筆資料。這只是簡單的教學用種子資料，並非
並行移轉架構；擴增執行個體前，請使用適當的移轉機制。

如果連線字串未明確指定驅動程式，應用程式會先選取已安裝的 Microsoft ODBC Driver 18，接著選取 17。
如果兩者都不存在，啟動時會顯示明確的安裝錯誤。請在所選的
App Service 執行階段中確認驅動程式是否可用，
不要想當然地認定它已存在。

## 驗證

```bash
curl --fail-with-body "${WEB_URL}/"
curl --fail-with-body "${WEB_URL}/health"
curl --fail-with-body "${WEB_URL}/products"
curl --fail-with-body "${WEB_URL}/products/1"
curl -i "${WEB_URL}/products/999"
```

預期結果：

- `/` 會傳回端點資訊。
- `/health` 會傳回 200，並包含 `{"status":"healthy","database":"connected"}`.
- `/products` 在全新的資料庫中會傳回五筆植入的產品。
- `/products/1` 會傳回價格為 1299.99 的 Laptop。
- 不存在的產品會傳回 404，並附上 `{"error":"Product not found"}`.

此 API 僅供讀取。沒有 POST/PUT/DELETE 路由或瀏覽器介面。
資料庫連線失敗時，會由 `/health`傳回 503；這不代表成功。

## 檔案與設定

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

`SQL_CONNECTION_STRING` 會以安全的 Bicep 參數傳遞至 Web App 模組
並儲存在 App Service 設定中，而不會出現在部署輸出中。
`APPLICATIONINSIGHTS_CONNECTION_STRING` 設定記錄匯出。
`SCM_DO_BUILD_DURING_DEPLOYMENT=true` 啟用伺服器端相依性安裝。
設定任意的 `azd env` 值不會自動變更應用程式設定。

SQL 防火牆的 `0.0.0.0` 規則允許來自 **Azure 服務的連線，
包括其他客戶的訂用帳戶**, 但仍須通過 SQL 驗證。它
不限於此應用程式或訂用帳戶。SQL 公用網路存取已啟用。
正式環境使用前，請採用範圍受限的網路設定和非管理員應用程式身分識別。

## 本機開發

使用 Python 3.11 和已安裝的 Microsoft SQL ODBC 驅動程式：

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/web/requirements.txt
export SQL_CONNECTION_STRING='Server=tcp:YOUR_SERVER.database.windows.net,1433;Database=YOUR_DATABASE;UID=YOUR_USER;PWD=YOUR_PASSWORD;Encrypt=yes;TrustServerCertificate=no;Connection Timeout=30;'
python src/web/app.py
```

請以安全方式替換預留位置。複製的 `.env` 檔案 <strong>不會自動載入</strong>
至此應用程式。請改為在目前的殼層中匯出變數。
若要從筆記型電腦連線至 Azure SQL，請暫時只允許您自己的公用 IP：

```bash
SQL_SERVER=$(azd env get-value SQL_SERVER_NAME)
MY_IP=YOUR_PUBLIC_IP
az sql server firewall-rule create -g "$RG_NAME" -s "$SQL_SERVER" \
  -n AllowMyLearningIP --start-ip-address "$MY_IP" --end-ip-address "$MY_IP"
```

測試後請移除規則：

```bash
az sql server firewall-rule delete -g "$RG_NAME" -s "$SQL_SERVER" -n AllowMyLearningIP
```

在此範例目錄中進行選用的容器測試：

```bash
docker build -t sql-flask:local src/web
docker run --rm -p 8000:8000 -e SQL_CONNECTION_STRING sql-flask:local
```

此映像會使用與 Debian 12 套件存放庫相符的 Driver 18，而該存放庫對應其
Bookworm 基礎映像；接著初始化一次資料庫，然後啟動 Gunicorn。

## 監視與疑難排解

啟用/診斷啟動問題時，請檢視 App Service 檔案系統應用程式記錄：

```bash
az webapp log config --name "$WEB_NAME" --resource-group "$RG_NAME" \
  --application-logging filesystem --level information
az webapp log tail --name "$WEB_NAME" --resource-group "$RG_NAME"
```

此程式碼會透過舊版 OpenCensus 處理常式匯出應用程式 <strong>記錄追蹤</strong> 。
它不會設定自動 Flask 要求/相依性追蹤、Live Metrics、
SQL 稽核、診斷設定或警示。這些功能需要另外設定。
若要加入新的檢測，建議使用 Azure Monitor OpenTelemetry。

在 Application Insights Logs 中提出 API 要求後：

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products" or message contains "Health check"
| project timestamp, message, severityLevel
```

請預留資料擷取延遲時間。Request 資料表或 Live Metrics 活動並非此純記錄檢測的完成
判定條件。

- **缺少驅動程式:** 檢查 `pyodbc.drivers()` 執行階段中的設定，並安裝
  受支援的 Microsoft ODBC 驅動程式。只有 Python 套件並不足夠。
- **連線失敗:** 請檢查 SQL 設定、認證、防火牆和所選的
  訂用帳戶。請勿為了繞過錯誤而停用加密。
- **缺少 products 資料表:** 請確認已部署 Bicep 啟動命令；
  只執行 `gunicorn app:app` 會略過初始化。
- **套件建置失敗:** 請使用 Python 3.11，或提供原生建置所需的先決條件。
- **價格為零的資料:** 零是有效的十進位價格；序列化時必須是 0.0，
  而不是 `null`.

## 實作練習

### 練習 1：驗證找不到產品時的行為

**起始狀態:** 已部署的 API 和 `WEB_URL` 上方的內容。
**目標:** 區分資料列不存在與資料庫故障。
使用上方的命令提出 `/health` 和 `/products/999` 要求。
**成功條件 / 答案:** health 為 200，不存在的產品為 404 (而非 500 或 503).
**常見問題:** 誤以為找不到項目的回應代表 SQL 連線故障。

### 練習 2：變更植入的值

**起始狀態:** 已連線至範例資料庫的 Azure SQL 查詢編輯器。
**目標:** 證明 API 資料儲存在 SQL 中，而非處理程序記憶體中。

```sql
UPDATE products SET price = 0 WHERE id = 1;
SELECT id, name, price FROM products WHERE id = 1;
```

提出要求 `${WEB_URL}/products/1`. **成功條件:** 價格為 `0.0`，而不是 `null`.
還原該值：

```sql
UPDATE products SET price = 1299.99 WHERE id = 1;
```

**常見問題:** 編輯 Python 種子資料清單不會更新 SQL 中已有的資料列。
請勿在正式環境資料庫上執行結構描述/或資料練習。

### 練習 3：新增唯讀計數端點

**起始狀態:** `src/web/app.py`.
**目標:** 使用不含參數的彙總查詢擴充 API。
在以下區塊之前加入 `if __name__ == '__main__':` 區塊：

```python
@app.route('/product-count')
def product_count():
    from contextlib import closing
    with closing(get_db_connection()) as conn, closing(conn.cursor()) as cursor:
        cursor.execute("SELECT COUNT(*) FROM products")
        return jsonify({'count': cursor.fetchone()[0]})
```

執行 `azd deploy web`，然後提出 `${WEB_URL}/product-count`.
**成功條件:** 傳回 200，並包含 `{"count":5}` 在未變更的植入資料庫中。
**常見問題:** 變更路由後忘記重新部署。
正式環境中請加入錯誤處理和/測試；這個簡短練習著重於查詢。

## 成本、正式環境尚待處理事項與清除

佈建期間，B1 App Service 和 Basic 資料庫都會計費。停止
Web App 並 <strong>不會</strong> 停止 App Service 方案的計費。記錄和儲存體也可能產生額外費用。
請使用 [Azure 定價計算機](https://azure.microsoft.com/pricing/calculator/)
查詢目前的區域定價。切換至 F1 也需要停用 `alwaysOn`;
這並非只改一行就能直接替換的方案。SQL 無伺服器不會自動免費。

正式環境工作包括採用最小權限的應用程式身分識別， (而非 SQL 管理員),
驗證、/授權、私人網路、安全的移轉、連線
集區/生命週期檢視、遙測、稽核、警示、測試和復原程序。
Redis 快取和新增資料表是開發構想，並非已實作的練習。

在此範例目錄中執行：

```bash
azd down
```

檢查刪除提示，並確認已移除專用資源群組。
請勿刪除包含無關資料的群組。

[容器範例](../../../../examples/container-app) ·
[AI 開發](../../docs/chapter-02-ai-development/README.md) ·
[課程首頁](../../README.md) · [回報問題](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->