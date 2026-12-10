# 雙服務微服務 — Azure Container Apps

**程度:** 中級 · **時間:** 包括設定需時 45–60 分鐘

這個學習範例實作了一個 **Node.js API 閘道** 及一個 **唯讀的 Python
產品服務**. 包含原始碼、Dockerfile、Bicep 及 azd 設定。
這不是經過生產環境強化的系統。

## 你將學到

- 獨立部署兩項服務。
- 透過 HTTPS 使用內部後端 FQDN。
- 驗證成功、找不到資源及服務無法使用時的回應。
- 了解遙測資料及獨立擴展的界線。

```mermaid
flowchart LR
    Client -->|HTTPS| Gateway[Public Node.js gateway — port 8080]
    Gateway -->|HTTPS internal FQDN| Product[Internal Python product API — port 8000]
    Gateway -. request/dependency telemetry .-> Insights[Application Insights]
    Product -. application log traces .-> Insights
```

產品目錄在記憶體中包含五項固定產品。範例沒有 **POST、
PUT 或 DELETE 處理常式**, 資料庫、Service Bus、訂單/使用者/通知服務、
C#或 Go 程式碼。這些是未來的開發構想，並非範例功能。
閘道不會驗證使用者；內部輸入流量並不能取代
應用程式授權。

## 先決條件

請先完成 [單一 Flask API](../../../../../examples/container-app/simple-flask-api) 範例。
安裝目前穩定版本的 azd (（審閱時公布的版本為 1.37.2）、Azure CLI，)以及已啟動守護程式的 Docker。你需要 Azure 訂用帳戶、資源
建立權限，以及 Container Apps 區域配額。
兩個 CLI 工具請使用相同的訂用帳戶。以下指令使用 Bash。

```bash
azd version
az version
docker info
azd auth login
az login
```

部署及驗證

## 在存放庫根目錄執行：

成功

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

**健康狀態回應 200；清單回應 200，並有:** 五 **項產品；產品 1 是 Laptop** ，價格為 999.99，庫存為 50；未知產品會回應 404。
回應中包含描述；時間戳記會有所不同。
初次佈建會使用連接埠 80 的公開 hello-world 映像，以免從空的登錄檔

提取不存在的映像。服務專用的 Bicep 模組
及參數檔會在佈建期間以建置好的映像、應用程式連接埠及
探測設定取代這些映像，/並在
`azd deploy`期間使用。主要參數會保留已發布的映像名稱，供日後佈建使用。

## 服務及網絡

| 服務 | 公開的端點 | 預設資源 |
|---|---|---|
| 閘道 | GET `/`, `/health`, `/api/products`, `/api/products/:id` | 1 vCPU、2 GiB、2–20 個複本 |
| 產品 | GET `/`, `/health`, `/products`, `/products/<id>` | 0.5 vCPU、1 GiB、1–10 個複本 |

產品輸入流量使用 `external: false` 及 `allowInsecure: false`。Bicep 會注入
`PRODUCT_SERVICE_URL=https://<actual-internal-fqdn>` 至閘道。HTTP 會
重新導向；HTTPS 則符合已設定的輸入流量。簡短 DNS 名稱必須符合
**實際的 Container App 名稱，**, 而非邏輯服務金鑰。 `product-service`.
請勿嘗試從手提電腦直接呼叫內部 URL。

閘道呼叫產品服務時設有五秒逾時。找不到產品 ID 時
會傳回 404；傳輸失敗及/其他後端故障會傳回 503。閘道
`/health` 只檢查閘道本身，不檢查後端是否可用。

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

擴展、CPU、/記憶體、連接埠及探測設定於 `infra/app/*.bicep`。修改這些
檔案並執行 `azd up` 以套用基礎結構並重新部署。本範例沒有
`GATEWAY_MAX_REPLICAS` 環境變數參數。

只修改程式碼時：

```bash
azd deploy product-service
azd deploy api-gateway
```

Node 映像使用 Node 22；Python 映像使用 Python 3.11。兩者都會繫結至
`0.0.0.0`。輸入流量/探測使用連接埠 8080 (（閘道）) 及 8000 (（產品）)。

## 使用 Docker 進行本機開發

在此範例目錄中執行。請使用使用者自訂網絡， **不要 `localhost`
透過一個容器連接另一個容器**:

```bash
docker network create azd-microservices-demo
docker build -t local-product ./src/product-service
docker build -t local-gateway ./src/api-gateway
docker run -d --name azd-product --network azd-microservices-demo local-product
docker run -d --name azd-gateway --network azd-microservices-demo \
  -p 8080:8080 -e PRODUCT_SERVICE_URL=http://azd-product:8000 local-gateway
curl --fail-with-body http://localhost:8080/api/products
```

預期結果：五項產品。HTTP 僅用於這個本機 Docker 網絡。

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

`azd monitor --logs` 會開啟入口網站檢視畫面，不會串流顯示終端機記錄。
Node SDK 會收集閘道請求/及相依項目。Python 的 `AzureLogHandler`
會輸出 **記錄追蹤資料，**, 不會自動追蹤 Flask 請求、SQL 相依項目或完整的
分散式追蹤。OpenCensus 是舊版 SDK；擴展此範例時，請優先採用 Azure Monitor OpenTelemetry。
在 Application Insights Logs 中產生請求並檢查：

如要查看 Python 應用程式訊息：

```kusto
requests
| where timestamp > ago(1h)
| where name contains "products"
| summarize RequestCount=count(), AvgDuration=avg(duration) by bin(timestamp, 5m)
```

請預留資料匯入延遲時間，並留意取樣機制；不要預期請求數量或延遲時間完全準確，亦不要

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products"
| project timestamp, message, severityLevel
```

假設延遲時間有保證。本範例未設定自訂警示或儀表板。
實作練習

## 練習 1：修改產品目錄

### 起始狀態

**目標:** `src/product-service/main.py`.
**驗證服務能否獨立部署。:** 將固定
清單中 Laptop 的庫存由 50 改為 49，執行 `products` ，然後要求
`azd deploy product-service`。 `${GATEWAY_URL}/api/products/1`.

**成功準則 / 解答:** HTTP 200，且 `"stock":49`。還原為 50 並重新部署。
**常見問題:** 修改了閘道，而不是擁有產品目錄的服務。
此操作會修改來源資料，而非持久化的庫存資料庫。

### 練習 2：驗證複本設定

**起始狀態:** `infra/app/product-service.bicep`.
**目標:** 觀察基礎結構變更，而無須猜測自動擴展行為。
將 `minReplicas: 1` 改為 `minReplicas: 2`，執行 `azd up`，然後：

```bash
az containerapp show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" \
  --query properties.template.scale -o json
```

**成功準則:** 設定的最小值為 2，最大值仍為 10。
將最小值還原為 1，並執行 `azd up`.
**。:** `azd deploy` 單獨執行不會套用至其他共用
基礎結構的變更。請勿將 `maxReplicas` 設為零來模擬故障。
此練習驗證的是設定，不是負載測試，也不保證複本數量會即時變更。

### 練習 3：在本機測試服務無法使用時的處理方式

**起始狀態:** 以上兩個本機 Docker 容器都正在執行。
**目標:** 分辨後端故障與找不到產品的情況。
只停止產品容器：

```bash
docker stop azd-product
curl -i http://localhost:8080/api/products
docker start azd-product
curl --fail-with-body http://localhost:8080/api/products
```

**成功準則:** 停止期間，閘道會傳回 503 及
`"error":"Product service unavailable"`；重新啟動後，清單會傳回 200。
如有需要，請在短暫啟動延遲後重試。
**常見問題:** 停止閘道測試的是另一種故障情況 (（沒有 HTTP 回應）。).

## 成本及生產環境的不足之處

預設的最小複本數會令運算資源持續運行。容器登錄檔及監控亦會產生
費用。目前沒有經驗證的固定 $50/每月總費用：請在 Azure 定價計算機估算區域 CPU、/記憶體、
複本時數、請求、登錄檔及記錄保留所需費用。
[Azure 定價計算機](https://azure.microsoft.com/pricing/calculator/).
學習完畢後請立即刪除相關資源。

生產環境所需工作包括驗證、/授權、具範圍限制的受控識別、
持久化資料、輸入/與回應驗證、受支援的可觀測性檢測、
負載及/故障測試、CI/CD、警示及復原程序。新增訂單
服務、佇列或資料庫屬於另一項實作工作，並非已完成的
練習，也不是此範例現有的功能。

## 疑難排解及清理

- **初次佈建時找不到映像:** 啟動程序應使用公開映像；
  請檢查主要映像參數的預設值及部署模組對應。
- **產品回應 503:** 請檢查產品記錄、映像修訂版本及注入的內部 HTTPS URL。
- **路徑出乎意料地回應 404:** 產品 API 為唯讀；請確認路由，而非不存在的 CRUD 處理常式。
- **沒有遙測資料:** 檢查執行階段連接字串時，請勿洩露其內容，並
  預留資料匯入延遲時間。Python 的記錄處理常式不會填入請求資料表。

在此範例目錄中執行：

```bash
azd down
```

檢查刪除提示，並確認專用資源群組已移除。

[上一頁：Flask API](../../../../../examples/container-app/simple-flask-api) · [下一頁：資料庫應用程式](../../../../../examples/database-app) ·
[AI 開發](../../../docs/chapter-02-ai-development/README.md) ·
[課程首頁](../../../README.md) · [回報問題](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->