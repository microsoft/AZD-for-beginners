# Flask 與 Azure SQL on App Service

**級別:** 中級 · **時間:** 包括先決條件在內 30–60 分鐘

此範例會將 Python Flask 讀取 API 部署至 **Linux App Service** 及 Basic
Azure SQL 資料庫。包含原始碼、Bicep 及 azd 設定。這是一個
學習用途的應用程式，並非可供正式環境使用的資料庫架構。

## 你將學到

- 使用 Bicep 佈建 App Service、SQL 及監控資源。
- 設定已加密的 SQL 連線，而不將認證資料提交至版本控制。
- 在啟動 Gunicorn 工作程序前初始化結構描述。
- 驗證已植入的資料、找不到項目的回應及資料庫健康狀況。

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service — Flask]
    Web -->|ODBC + encrypted SQL connection| SQL[Azure SQL — products table]
    Web -. application log traces .-> AI[Application Insights]
```

資源：專用資源群組、B1 Linux App Service 方案、Python 3.11 Web
App、SQL 伺服器及 Basic 2-GB 資料庫、Application Insights 和 Log Analytics。
Web App 使用 **來源/ZIP 部署及 Oryx 相依套件安裝**;
`azd deploy` 不會建置或部署可選的 Dockerfile。

## 先決條件

- 目前穩定版 [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
  (審閱時發布的版本：1.37.2).
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) 用於驗證。
- Azure 訂用帳戶、建立所列資源的權限，以及足夠的區域配額。
- Python **3.11** 用於本機開發；已提交的 `pyodbc==5.0.1` 可能需要
  在較新版本的 Python 上使用原生建置工具。
- Microsoft ODBC Driver 18 (或 17) 供本機電腦上的 SQL Server 使用。 `pip install
  pyodbc` 不會安裝系統驅動程式。請參閱
  [ODBC 安裝](https://learn.microsoft.com/sql/connect/odbc/download-odbc-driver-for-sql-server).
- 只有在本機測試可選容器時才需要 Docker。

```bash
azd version
az version
azd auth login
az login
```

請在兩個工具中使用相同的訂用帳戶。以下指令使用 Bash。

## 部署

在存放庫根目錄執行：

```bash
cd examples/database-app
azd env new sql-demo
azd provision
azd deploy
WEB_URL=$(azd env get-value WEB_APP_URI)
WEB_NAME=$(azd env get-value WEB_APP_NAME)
RG_NAME=$(azd env get-value AZURE_RESOURCE_GROUP)
```

選擇受支援的區域。 `sqlAdminLogin` 預設為 `sqladmin`；必填的
`sqlAdminPassword` 是一個安全參數。系統提示時，請提供強密碼。
請勿將部署認證資料放入 Git 或問題回報中。目前的連線
字串插值預期密碼不含連線字串分隔符號，
例如 `;`；使用這類值前，請調整轉義方式。

Bicep 會設定啟動命令，以執行 `init_database()` <strong>之前</strong> Gunicorn
工作程序會啟動。這是必要的，因為匯入 `app:app` 不會執行
Python 的 `if __name__ == '__main__'` 區塊。在全新的資料庫上，初始化
會建立 `products` 並插入五筆資料。這是簡單的教學用初始資料，不是
並行移轉架構；在擴展執行個體之前，請使用適當的移轉機制。

如果連線字串未明確指定驅動程式，應用程式會選擇已安裝的 Microsoft ODBC Driver 18，其次是 17。
如果兩者皆不存在，啟動時會顯示可採取行動的安裝錯誤。請在所選的
App Service 執行階段中確認驅動程式是否可用，
而不要想當然地認定它已可用。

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
- `/health` 會傳回 200 及 `{"status":"healthy","database":"connected"}`.
- `/products` 在全新的資料庫上會傳回五個已植入的產品。
- `/products/1` 會傳回 Laptop，價格為 1299.99。
- 不存在的產品會傳回 404，並附有 `{"error":"Product not found"}`.

此 API 為唯讀。沒有 POST/PUT/DELETE 路由或瀏覽器介面。
資料庫連線失敗時， `/health`會傳回 503；這並非成功。

## 檔案及設定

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
並儲存在 App Service 設定中，而非部署輸出中。
`APPLICATIONINSIGHTS_CONNECTION_STRING` 設定記錄匯出。
`SCM_DO_BUILD_DURING_DEPLOYMENT=true` 啟用伺服器端相依套件安裝。
設定任意 `azd env` 值不會自動變更應用程式設定。

SQL 防火牆的 `0.0.0.0` 規則允許來自 **Azure 服務的連線，
包括其他客戶的訂用帳戶，**, 但須通過 SQL 驗證。它
並非只限於此應用程式或訂用帳戶。SQL 公用網路存取已啟用。
正式環境使用前，請改用範圍受限的網路及非管理員應用程式身分識別。

## 本機開發

請使用 Python 3.11 及已安裝的 Microsoft SQL ODBC 驅動程式：

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/web/requirements.txt
export SQL_CONNECTION_STRING='Server=tcp:YOUR_SERVER.database.windows.net,1433;Database=YOUR_DATABASE;UID=YOUR_USER;PWD=YOUR_PASSWORD;Encrypt=yes;TrustServerCertificate=no;Connection Timeout=30;'
python src/web/app.py
```

請以安全方式取代佔位符。複製的 `.env` 檔案 <strong>不會由此應用程式自動載入</strong>
。請改為在目前的 Shell 中匯出環境變數。
如要從手提電腦連線至 Azure SQL，請暫時只允許自己的公用 IP：

```bash
SQL_SERVER=$(azd env get-value SQL_SERVER_NAME)
MY_IP=YOUR_PUBLIC_IP
az sql server firewall-rule create -g "$RG_NAME" -s "$SQL_SERVER" \
  -n AllowMyLearningIP --start-ip-address "$MY_IP" --end-ip-address "$MY_IP"
```

測試後移除規則：

```bash
az sql server firewall-rule delete -g "$RG_NAME" -s "$SQL_SERVER" -n AllowMyLearningIP
```

在此範例目錄中進行可選的容器測試：

```bash
docker build -t sql-flask:local src/web
docker run --rm -p 8000:8000 -e SQL_CONNECTION_STRING sql-flask:local
```

此映像會使用與其 Bookworm 基礎映像相符的 Debian 12 套件存放庫安裝 Driver 18，
執行一次資料庫初始化，然後啟動 Gunicorn。

## 監控及疑難排解

啟用/診斷啟動問題時，請追蹤 App Service 檔案系統應用程式記錄：

```bash
az webapp log config --name "$WEB_NAME" --resource-group "$RG_NAME" \
  --application-logging filesystem --level information
az webapp log tail --name "$WEB_NAME" --resource-group "$RG_NAME"
```

此程式碼會透過舊版 OpenCensus 處理常式匯出應用程式 <strong>記錄追蹤</strong> 。
它不會設定自動 Flask 請求/相依性追蹤、Live Metrics、
SQL 稽核、診斷設定或警示。這些項目需要另行設定。
如需新的檢測，建議使用 Azure Monitor OpenTelemetry。

在 Application Insights Logs 中，發出 API 要求後：

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products" or message contains "Health check"
| project timestamp, message, severityLevel
```

請預留資料擷取延遲時間。對於僅記錄檔的檢測方式，Request 資料表或 Live Metrics 活動並非完成
條件。

- **找不到驅動程式:** 請檢查 `pyodbc.drivers()` 執行階段中的設定，並安裝
  受支援的 Microsoft ODBC 驅動程式。只有 Python 套件並不足夠。
- **連線失敗:** 請檢查 SQL 設定、認證資料、防火牆及所選的
  訂用帳戶。請勿停用加密來規避錯誤。
- **找不到 products 資料表:** 請確認已部署 Bicep 啟動命令；
  單獨啟動 `gunicorn app:app` 會略過初始化。
- **套件建置失敗:** 請使用 Python 3.11，或提供原生建置所需的先決條件。
- **零價格資料:** 零是有效的小數價格；序列化後必須為 0.0，
  而非 `null`.

## 實作練習

### 練習 1：驗證找不到產品時的行為

**起點:** 已部署的 API 及 `WEB_URL` 以上內容。
**目標:** 區分資料列不存在與資料庫故障。
使用以上指令提出 `/health` 及 `/products/999` 要求。
**成功條件 / 回應:** 健康狀況為 200，不存在的產品為 404 (而非 500 或 503).
**常見問題:** 誤以為找不到項目的回應代表 SQL 連線故障。

### 練習 2：變更已植入的值

**起點:** Azure SQL 查詢編輯器，已連線至範例資料庫。
**目標:** 顯示 API 資料儲存在 SQL，而非程序記憶體中。

```sql
UPDATE products SET price = 0 WHERE id = 1;
SELECT id, name, price FROM products WHERE id = 1;
```

提出 `${WEB_URL}/products/1`. **成功條件:** 價格為 `0.0`，而非 `null`.
還原該值：

```sql
UPDATE products SET price = 1299.99 WHERE id = 1;
```

**常見問題:** 編輯 Python 初始資料清單不會更新 SQL 中現有的資料列。
請勿對正式環境資料庫執行結構描述/或資料練習。

### 練習 3：新增唯讀計數端點

**起點:** `src/web/app.py`.
**目標:** 使用不含參數的彙總查詢擴充 API。
區塊之前加入以下內容： `if __name__ == '__main__':` 區塊：

```python
@app.route('/product-count')
def product_count():
    from contextlib import closing
    with closing(get_db_connection()) as conn, closing(conn.cursor()) as cursor:
        cursor.execute("SELECT COUNT(*) FROM products")
        return jsonify({'count': cursor.fetchone()[0]})
```

執行 `azd deploy web`，然後提出 `${WEB_URL}/product-count`.
**成功條件:** 傳回 200 及 `{"count":5}` （資料庫尚未修改時）。
**常見問題:** 變更路由後忘記重新部署。
正式環境應加入錯誤處理/及測試；此簡短練習著重於查詢。

## 成本、正式環境不足之處及清理

B1 App Service 和 Basic 資料庫在佈建期間會持續收費。停止
Web App 並 <strong>不會</strong> 停止 App Service 方案的收費。記錄和儲存空間亦可能增加成本。
請使用 [Azure 價格計算機](https://azure.microsoft.com/pricing/calculator/)
查閱目前的區域價格。改用 F1 方案亦需要停用 `alwaysOn`;
它並非可直接替換的一行設定。SQL 無伺服器方案不會自動免費。

正式環境的工作包括使用最低權限的應用程式身分識別 (而非 SQL 管理員),
驗證、/授權、私人網路、安全的移轉機制、連線
集區、/生命週期審查、遙測、稽核、警示、測試及復原程序。
Redis 快取及額外資料表是開發構想，並非已實作的練習。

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
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->