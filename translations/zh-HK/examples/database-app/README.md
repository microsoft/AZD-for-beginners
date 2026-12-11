# App Service 上的 Flask 和 Azure SQL

**程度:** 中級 · **時間:** 包括先決條件需時 30–60 分鐘

此範例會將 Python Flask 讀取 API 部署至 **Linux App Service** 和 Basic
Azure SQL 資料庫。當中包含原始碼、Bicep 和 azd 設定。這是一個
學習用應用程式，並非可供生產環境使用的資料庫架構。

## 你將學到

- 使用 Bicep 配置 App Service、SQL 和監控資源。
- 設定加密的 SQL 連線，而不將認證提交至版本控制。
- 在啟動 Gunicorn 工作程序前初始化結構描述。
- 驗證預先填入的資料、找不到回應及資料庫健康狀況。

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service — Flask]
    Web -->|ODBC + encrypted SQL connection| SQL[Azure SQL — products table]
    Web -. application log traces .-> AI[Application Insights]
```

資源：專用資源群組、B1 Linux App Service 方案、Python 3.11 Web
App、SQL 伺服器和 Basic 2-GB 資料庫、Application Insights 及 Log Analytics。
Web App 使用 **原始碼/ZIP 部署和 Oryx 相依項目安裝**;
`azd deploy` 不會建置或部署可選的 Dockerfile。

## 前置條件

- 目前最新穩定版本 [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
  (審閱時發布的版本：1.37.2).
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) 以作驗證。
- Azure 訂用帳戶、建立所列資源的權限，以及區域配額。
- Python **3.11** 供本機開發使用；已提交的 `pyodbc==5.0.1` 可能需要
  較新 Python 版本所需的原生建置工具。
- Microsoft ODBC Driver 18 (或 17) 供本機電腦上的 SQL Server 使用。 `pip install
  pyodbc` 不會安裝系統驅動程式。請參閱
  [ODBC 安裝指南](https://learn.microsoft.com/sql/connect/odbc/download-odbc-driver-for-sql-server).
- 只有在本機測試可選容器時才需要 Docker。

```bash
azd version
az version
azd auth login
az login
```

請在兩個工具中使用相同的訂用帳戶。以下命令使用 Bash。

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

選擇支援的區域。 `sqlAdminLogin` 預設為 `sqladmin`；必須提供的
`sqlAdminPassword` 是安全參數。系統提示時，請提供強密碼。
請勿將部署認證放進 Git 或問題回報。此連線字串目前的
插值方式預期密碼不包含連線字串分隔符號，例如
如 `;`；使用這類值前，請調整跳脫處理方式。

Bicep 設定了一個啟動命令，會在 `init_database()` <strong>之前執行</strong> Gunicorn
工作程序啟動。這是必要的，因為匯入 `app:app` 不會執行
Python 的 `if __name__ == '__main__'` 區塊。在全新的資料庫中，初始化程序會
建立 `products` 並插入五筆資料。這只是教學用的簡易種子資料，並非
並行遷移框架；擴展執行個體前，請使用適當的遷移機制。

如果連線字串沒有明確指定驅動程式，應用程式會選用已安裝的 Microsoft ODBC Driver 18，否則選用 17。
若兩者都不存在，啟動時會顯示明確指出如何安裝的錯誤訊息。請在所選的
App Service 執行階段中確認驅動程式是否可用，
而不要想當然地認為它已存在。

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
- `/health` 會傳回 200，並附有 `{"status":"healthy","database":"connected"}`.
- `/products` 在全新的資料庫中會傳回五項預先填入的產品。
- `/products/1` 會傳回價格為 1299.99 的 Laptop。
- 不存在的產品會傳回 404，並附有 `{"error":"Product not found"}`.

此 API 為唯讀。沒有 POST/PUT/DELETE 路由或瀏覽器介面。
資料庫連線失敗時， `/health`會傳回 503；這不代表成功。

## 檔案和設定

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

`SQL_CONNECTION_STRING` 會以 Bicep 安全參數的形式傳遞給 Web App 模組
並儲存在 App Service 設定中，而非部署輸出中。
`APPLICATIONINSIGHTS_CONNECTION_STRING` 設定記錄匯出。
`SCM_DO_BUILD_DURING_DEPLOYMENT=true` 啟用伺服器端相依項目安裝。
設定任意 `azd env` 值不會自動變更應用程式設定。

SQL 防火牆的 `0.0.0.0` 規則允許來自 **Azure 服務的連線，
包括其他客戶訂用帳戶中的服務**, 但須通過 SQL 驗證。它
並未限制為只有此應用程式或訂用帳戶可連線。SQL 公用網絡存取已啟用。
投入生產環境前，請使用範圍受限的網絡和非管理員應用程式身分識別。

## 本機開發

請使用 Python 3.11，並安裝 Microsoft SQL ODBC 驅動程式：

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/web/requirements.txt
export SQL_CONNECTION_STRING='Server=tcp:YOUR_SERVER.database.windows.net,1433;Database=YOUR_DATABASE;UID=YOUR_USER;PWD=YOUR_PASSWORD;Encrypt=yes;TrustServerCertificate=no;Connection Timeout=30;'
python src/web/app.py
```

以安全方式替換佔位符。複製的 `.env` 檔案 <strong>不會由此應用程式自動載入</strong>
。請改為在目前的 Shell 中匯出變數。
如要從手提電腦連線至 Azure SQL，請暫時只允許自己的公用 IP：

```bash
SQL_SERVER=$(azd env get-value SQL_SERVER_NAME)
MY_IP=YOUR_PUBLIC_IP
az sql server firewall-rule create -g "$RG_NAME" -s "$SQL_SERVER" \
  -n AllowMyLearningIP --start-ip-address "$MY_IP" --end-ip-address "$MY_IP"
```

測試後移除此規則：

```bash
az sql server firewall-rule delete -g "$RG_NAME" -s "$SQL_SERVER" -n AllowMyLearningIP
```

在此範例目錄中進行可選的容器測試：

```bash
docker build -t sql-flask:local src/web
docker run --rm -p 8000:8000 -e SQL_CONNECTION_STRING sql-flask:local
```

此映像會使用與其 Bookworm 基礎映像相符的 Debian 12 套件存放庫安裝
Driver 18，初始化資料庫一次，然後啟動 Gunicorn。

## 監控和疑難排解

啟用/疑難排解啟動問題時，請追蹤 App Service 檔案系統應用程式記錄：

```bash
az webapp log config --name "$WEB_NAME" --resource-group "$RG_NAME" \
  --application-logging filesystem --level information
az webapp log tail --name "$WEB_NAME" --resource-group "$RG_NAME"
```

此程式碼會透過舊版 OpenCensus 處理常式匯出應用程式 <strong>記錄追蹤</strong> 。
它不會設定自動的 Flask 請求/相依性追蹤、Live Metrics、
SQL 稽核、診斷設定或警示。這些都需要另外設定。
如需新的檢測，建議使用 Azure Monitor OpenTelemetry。

在 Application Insights Logs 中發出 API 要求後：

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products" or message contains "Health check"
| project timestamp, message, severityLevel
```

請預留資料擷取延遲時間。Request 資料表或 Live Metrics 活動並非此純記錄檢測的
完成準則。

- **找不到驅動程式:** 請在執行階段檢查 `pyodbc.drivers()` 並安裝受支援的 Microsoft ODBC 驅動程式。單靠 Python 套件並不足夠。
  。
- **連線失敗:** 請檢查 SQL 設定、認證、防火牆及所選的
  訂用帳戶。請勿為了繞過錯誤而停用加密。
- **找不到 products 資料表:** 請確認已部署 Bicep 啟動命令；
  單獨啟動 `gunicorn app:app` 會略過初始化。
- **套件建置失敗:** 請使用 Python 3.11，或提供原生建置所需的先決條件。
- **零價格資料:** 零是有效的十進制價格；序列化時必須表示為 0.0，
  而非 `null`.

## 實作練習

### 練習 1：驗證找不到產品時的行為

**起點:** 已部署的 API 和 `WEB_URL` 以上內容。
**目標:** 分辨資料列不存在和資料庫故障。
使用以上命令要求 `/health` 以及 `/products/999` 。
**成功準則 / 回應:** 健康狀態為 200，不存在的產品為 404 (而非 500 或 503).
**常見問題:** 誤以為找不到回應代表 SQL 連線故障。

### 練習 2：變更預先填入的值

**起點:** 已連線至範例資料庫的 Azure SQL 查詢編輯器。
**目標:** 展示 API 資料儲存在 SQL 中，而非處理程序記憶體中。

```sql
UPDATE products SET price = 0 WHERE id = 1;
SELECT id, name, price FROM products WHERE id = 1;
```

要求 `${WEB_URL}/products/1`. **成功準則:** 價格為 `0.0`，而非 `null`.
還原該值：

```sql
UPDATE products SET price = 1299.99 WHERE id = 1;
```

**常見問題:** 編輯 Python 種子資料清單不會更新 SQL 中已有的資料列。
請勿對生產資料庫執行結構描述/或資料練習。

### 練習 3：新增唯讀計數端點

**起點:** `src/web/app.py`.
**目標:** 使用不含參數的彙總查詢擴充 API。
請在 `if __name__ == '__main__':` 區塊之前加入：

```python
@app.route('/product-count')
def product_count():
    from contextlib import closing
    with closing(get_db_connection()) as conn, closing(conn.cursor()) as cursor:
        cursor.execute("SELECT COUNT(*) FROM products")
        return jsonify({'count': cursor.fetchone()[0]})
```

執行 `azd deploy web`，然後要求 `${WEB_URL}/product-count`.
**成功準則:** 傳回 200，並附有 `{"count":5}` ，且資料庫仍是原本預先填入資料的狀態。
**常見問題:** 變更路由後忘記重新部署。
生產環境中請加入錯誤處理/和測試；此簡短練習著重於查詢。

## 成本、生產環境缺漏及清理

佈建期間，B1 App Service 和 Basic 資料庫都會收費。停止
Web App 並 <strong>不會</strong> 停止 App Service 方案的收費。記錄和儲存空間也可能增加費用。
請使用 [Azure 定價計算機](https://azure.microsoft.com/pricing/calculator/)
查閱目前的區域定價。切換至 F1 也需要停用 `alwaysOn`;
這並非只需一行設定即可直接替換的方案。SQL 無伺服器不會自動免費。

生產環境工作包括採用最低權限原則的應用程式身分識別 (而非 SQL 管理員),
驗證/授權、私人網絡、安全的遷移、連線
集區/生命週期檢視、遙測、稽核、警示、測試及復原程序。
Redis 快取和額外資料表是開發構想，並非已實作的練習。

在此範例目錄中執行：

```bash
azd down
```

查看刪除提示，並確認專用資源群組已移除。
請勿刪除包含無關資料的群組。

[容器範例](../../../../examples/container-app) ·
[AI 開發](../../docs/chapter-02-ai-development/README.md) ·
[課程首頁](../../README.md) · [回報問題](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->