# 雙服務微服務 — Azure Container Apps

**程度:** 中級 · **時間:** 包括設定需時 45–60 分鐘

此學習範例實作一個 **Node.js API Gateway** 及一個 **唯讀的 Python
Product Service**. 包含原始碼、Dockerfile、Bicep 及 azd 設定。
這並非經過正式環境強化的系統。

## 您將學到

- 獨立部署兩項服務。
- 透過 HTTPS 使用內部後端 FQDN。
- 驗證成功、找不到及服務無法使用時的回應。
- 了解遙測資料及獨立擴展的界線。

```mermaid
flowchart LR
    Client -->|HTTPS| Gateway[Public Node.js gateway — port 8080]
    Gateway -->|HTTPS internal FQDN| Product[Internal Python product API — port 8000]
    Gateway -. request/dependency telemetry .-> Insights[Application Insights]
    Product -. application log traces .-> Insights
```

產品目錄在記憶體中包含五件固定產品。當中沒有 **POST、
PUT 或 DELETE 處理常式**, 資料庫、Service Bus、訂單/使用者/通知服務、
C#或 Go 程式碼。這些是未來的開發構想，並非本範例包含的功能。
閘道不會驗證使用者；內部入口並不能取代
應用程式授權。

## 先決條件

請先完成 [單一 Flask API](../../../../../examples/container-app/simple-flask-api) 範例。
安裝目前穩定版本的 azd (在審閱時發佈的版本：1.37.2)、Azure CLI，
以及已啟動背景程式的 Docker。您需要 Azure 訂用帳戶、資源
建立權限，以及 Container Apps 區域配額。

```bash
azd version
az version
docker info
azd auth login
az login
```

在兩個 CLI 工具中使用相同的訂用帳戶。以下指令使用 Bash。

## 部署及驗證

在存放庫根目錄執行：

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

**成功:** health 回應 200；清單回應 200，並包含 <strong>五</strong> 件產品；產品 1 是一部 Laptop，
售價 999.99，庫存 50；未知產品會回傳 404。
回應中包含描述；時間戳記會有所不同。

初始佈建會在連接埠 80 使用公開的 hello-world 映像，以免嘗試
從空的登錄檔提取不存在的映像。各服務專用的 Bicep 模組
及參數檔會在/期間以建置映像、應用程式連接埠及探測設定取代這些映像
`azd deploy`。主要參數會保留已發佈的映像名稱，以供日後佈建使用。

## 服務及網絡

| 服務 | 公開的端點 | 預設資源 |
|---|---|---|
| 閘道 | GET `/`, `/health`, `/api/products`, `/api/products/:id` | 1 vCPU、2 GiB、2–20 個複本 |
| 產品 | GET `/`, `/health`, `/products`, `/products/<id>` | 0.5 vCPU、1 GiB、1–10 個複本 |

產品入口使用 `external: false` 及 `allowInsecure: false`。Bicep 會將
`PRODUCT_SERVICE_URL=https://<actual-internal-fqdn>` 注入閘道。HTTP 會
重新導向；HTTPS 則符合已設定的入口。簡短的 DNS 名稱必須與
**實際的 Container App 名稱**, 而非邏輯服務金鑰 `product-service`.
請勿嘗試直接從手提電腦呼叫內部 URL。

閘道對產品呼叫設有五秒逾時。找不到產品 ID 時
會傳遞 404；傳輸失敗及/其他後端故障則會回傳 503。閘道
`/health` 只會檢查閘道本身，不會檢查後端是否可用。

## 檔案及設定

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

擴展、CPU、/記憶體、連接埠及探測設定均在 `infra/app/*.bicep`中設定。修改這些
檔案並執行 `azd up` 以套用基礎架構並重新部署。本範例沒有
`GATEWAY_MAX_REPLICAS` 環境變數參數。

如只變更程式碼：

```bash
azd deploy product-service
azd deploy api-gateway
```

Node 映像使用 Node 22；Python 映像使用 Python 3.11。兩者均繫結至
`0.0.0.0`。入口/探測使用連接埠 8080 (閘道) 及 8000 (產品)，次序如上。

## 使用 Docker 進行本機開發

在此範例目錄中執行。請使用使用者自訂網絡， **而非 `localhost`
從一個容器連接另一個容器**:

```bash
docker network create azd-microservices-demo
docker build -t local-product ./src/product-service
docker build -t local-gateway ./src/api-gateway
docker run -d --name azd-product --network azd-microservices-demo local-product
docker run -d --name azd-gateway --network azd-microservices-demo \
  -p 8080:8080 -e PRODUCT_SERVICE_URL=http://azd-product:8000 local-gateway
curl --fail-with-body http://localhost:8080/api/products
```

預期結果：五件產品。此處只會在這個本機 Docker 網絡中使用 HTTP。

```bash
docker stop azd-product azd-gateway
docker rm azd-product azd-gateway
docker network rm azd-microservices-demo
```

## 監控

```bash
az containerapp logs show --name "$GATEWAY_NAME" --resource-group "$RG_NAME" --follow
# In a separate terminal:
az containerapp logs show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" --tail 100
```

`azd monitor --logs` 會開啟入口網站檢視畫面；不會串流顯示終端機記錄。
Node SDK 會收集閘道請求/依賴項。Python 的 `AzureLogHandler`
會匯出 <strong>記錄追蹤</strong>, 而不會自動記錄 Flask 請求、SQL 依賴項或完整的
分散式追蹤。OpenCensus 是舊版 SDK；擴展此範例時，請優先使用 Azure Monitor OpenTelemetry
。

在 Application Insights Logs 中產生請求並檢查：

```kusto
requests
| where timestamp > ago(1h)
| where name contains "products"
| summarize RequestCount=count(), AvgDuration=avg(duration) by bin(timestamp, 5m)
```

如要查看 Python 應用程式訊息：

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products"
| project timestamp, message, severityLevel
```

請預留資料擷取延遲及抽樣的時間；不要預期請求數目完全準確，亦不要期望
延遲有保證。本範例沒有設定自訂警示或儀表板。

## 實踐練習

### 練習 1：修改目錄

**起點:** `src/product-service/main.py`.
**目標:** 驗證服務可獨立部署。
將固定 `products` 清單中 Laptop 的庫存由 50 改為 49，執行
`azd deploy product-service`，然後提出請求 `${GATEWAY_URL}/api/products/1`.

**成功準則 / 解答:** HTTP 200，並包含 `"stock":49`。還原為 50 並重新部署。
**常見問題:** 修改了閘道，而非擁有產品目錄的服務。
這會變更來源資料，而非持久化的庫存資料庫。

### 練習 2：驗證複本設定

**起點:** `infra/app/product-service.bicep`.
**目標:** 在不猜測自動擴展行為的情況下，觀察基礎架構變更。
將 `minReplicas: 1` 改為 `minReplicas: 2`，執行 `azd up`，然後：

```bash
az containerapp show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" \
  --query properties.template.scale -o json
```

**成功準則:** 已設定的最小值為 2，最大值仍為 10。
將最小值還原為 1，並執行 `azd up`.
**常見問題:** `azd deploy` 單獨執行並不會套用至其他共用
基礎架構的變更。請勿將 `maxReplicas` 設為 0 來模擬故障。
這是驗證設定，並非負載測試，也不保證複本數量會即時變更。

### 練習 3：在本機測試服務無法使用時的處理方式

**起點:** 上述兩個本機 Docker 容器均正在執行。
**目標:** 區分後端故障與找不到產品的情況。
只停止產品容器：

```bash
docker stop azd-product
curl -i http://localhost:8080/api/products
docker start azd-product
curl --fail-with-body http://localhost:8080/api/products
```

**成功準則:** 停止期間，閘道會回傳 503，並包含
`"error":"Product service unavailable"`；重新啟動後，清單會回傳 200。
如有需要，請稍候片刻待服務啟動後再試。
**常見問題:** 停止閘道測試的是另一種故障 (不會收到 HTTP 回應).

## 成本及正式環境的不足之處

預設的最少複本會令運算資源持續運行。容器映像登錄檔及監控亦會產生
費用。每月總費用並無經驗證的固定 $50/金額：請在 Azure 定價計算器中估算區域 CPU/記憶體、
複本時數、請求、登錄檔及記錄保留所產生的費用。請使用
[Azure 定價計算器](https://azure.microsoft.com/pricing/calculator/).
。請盡快刪除學習資源。

正式環境尚需處理驗證、/授權、具範圍限制的受控識別、
持久化資料、輸入/及回應驗證、受支援的可觀測性儀器設定、
負載/及故障測試、CI/／CD、警示及復原程序。新增訂單
服務、佇列或資料庫是另一項實作工作，並非已完成的
練習，也不是此處已提供的功能。

## 疑難排解及清理

- **首次佈建時找不到映像:** 引導設定應使用公開映像；
  請驗證主要映像參數的預設值及部署模組對應。
- **503 products:** 請檢查產品記錄、映像修訂版本及注入的內部 HTTPS URL。
- **路徑出現非預期的 404:** 產品 API 為唯讀；請驗證路由，而非不存在的 CRUD 處理常式。
- **沒有遙測資料:** 請在不公開連接字串的情況下檢查執行階段連接字串，並
  預留資料擷取時間。Python 的請求資料表不會由其記錄處理常式填入。

請在此範例目錄中執行：

```bash
azd down
```

請檢視刪除提示，並確認專用資源組已移除。

[上一頁：Flask API](../../../../../examples/container-app/simple-flask-api) · [下一頁：資料庫應用程式](../../../../../examples/database-app) ·
[AI 開發](../../../docs/chapter-02-ai-development/README.md) ·
[課程首頁](../../../README.md) · [回報問題](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->