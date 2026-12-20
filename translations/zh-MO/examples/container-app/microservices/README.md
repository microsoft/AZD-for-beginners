# 雙服務微服務 — Azure Container Apps

**級別:** 中級 · **時間:** 包括設定需時 45–60 分鐘

此學習範例實作一個 **Node.js API Gateway** 以及一個 **唯讀 Python
Product Service**. 包含原始碼、Dockerfiles、Bicep 及 azd 設定。
這不是經過生產環境強化的系統。

## 你將學到

- 獨立部署兩項服務。
- 透過 HTTPS 使用內部後端 FQDN。
- 驗證成功、找不到及服務無法使用時的回應。
- 了解遙測及獨立擴展邊界。

```mermaid
flowchart LR
    Client -->|HTTPS| Gateway[Public Node.js gateway — port 8080]
    Gateway -->|HTTPS internal FQDN| Product[Internal Python product API — port 8000]
    Gateway -. request/dependency telemetry .-> Insights[Application Insights]
    Product -. OpenTelemetry requests/dependencies/logs .-> Insights
```

產品目錄在記憶體中包含五項固定產品。沒有 **POST、
PUT 或 DELETE 處理程式**, 資料庫、Service Bus、訂單/使用者/通知服務、
C#或 Go 程式碼。這些是未來開發構想，並非已包含的功能。
閘道不會驗證使用者；內部輸入並不能取代
應用程式授權。

## 先決條件

請先完成 [單一 Flask API](../../../../../examples/container-app/simple-flask-api) 。
安裝目前穩定版本的 azd (於 2026-12-10 驗證的版本：1.40.1)、Azure CLI，
以及已啟動守護程序的 Docker。你需要 Azure 訂用帳戶、資源
建立及角色指派權限，以及 Container Apps 區域配額。

```bash
azd version
az version
docker info
azd auth login
az login
```

在兩個 CLI 工具中使用相同的訂用帳戶。以下指令使用 Bash。

## 部署及驗證

在儲存庫根目錄執行：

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

**成功:** 健康狀態 200；清單 200，包含 <strong>五項</strong> 產品；產品 1 是一部 Laptop，
價格為 999.99，庫存為 50；未知產品會回傳 404。
回應中包含描述；時間戳記會有所不同。

初次佈建會使用公開的 hello-world 映像，並使用連接埠 80，避免嘗試
從空的登錄檔提取不存在的映像。服務專用的 Bicep 模組
及參數檔會在/期間以建置好的映像及應用程式連接埠
`azd deploy`取代它們。主要參數會保留已發佈的映像名稱，以便日後佈建。

整合時，主要輸入仍為 `environmentName`, `location`,
`apiGatewayImage`，以及 `productServiceImage`。映像值會繫結至
`SERVICE_API_GATEWAY_IMAGE_NAME` 及 `SERVICE_PRODUCT_SERVICE_IMAGE_NAME`.
服務參數會使用 `AZURE_CONTAINER_ENVIRONMENT_NAME`,
`AZURE_CONTAINER_REGISTRY_NAME`, `APPLICATIONINSIGHTS_NAME`, `API_GATEWAY_NAME`,
`PRODUCT_SERVICE_NAME`，以及 `PRODUCT_SERVICE_HOST` 輸出。登錄檔端點
是 `AZURE_CONTAINER_REGISTRY_ENDPOINT`；公開驗證端點是
`API_GATEWAY_URL`. `PRODUCT_SERVICE_URL` 一個內部 HTTPS URL。
沒有新增使用者提供的憑證或佈建參數。

## 服務及網絡

| 服務 | 公開的端點 | 預設資源 |
|---|---|---|
| Gateway | GET `/`, `/health`, `/api/products`, `/api/products/:id` | 1 vCPU、2 GiB、2–20 個複本 |
| Product | GET `/`, `/health`, `/products`, `/products/<id>` | 0.5 vCPU、1 GiB、1–10 個複本 |

Product ingress 使用 `external: false` 及 `allowInsecure: false`。Bicep 會將
`PRODUCT_SERVICE_URL=https://<actual-internal-fqdn>` 注入 gateway。HTTP 會
重新導向；HTTPS 則符合已設定的 ingress。短 DNS 名稱必須符合
**實際的 Container App 名稱，**, 而非邏輯服務索引鍵。 `product-service`.
請勿嘗試從手提電腦直接呼叫內部 URL。

gateway 對產品呼叫設有五秒逾時。找不到的產品 ID
會回傳 404；傳輸失敗及/其他後端故障會回傳 503。Gateway
`/health` 只會檢查 gateway，不會檢查後端是否可用。
回應不會公開後端位址或例外詳細資料。格式錯誤的 JSON
會回傳 400，過大的 JSON 主體會回傳 413，而未知路由會回傳 JSON 404。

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
src/api-gateway/{app.js,app.test.js,telemetry.test.js,package.json,package-lock.json,Dockerfile}
src/product-service/{main.py,requirements.txt,Dockerfile}
```

擴展、CPU、/記憶體、連接埠及探測設定在 `infra/app/*.bicep`中。變更這些
檔案並執行 `azd up` 以套用基礎架構並重新部署。此範例沒有
`GATEWAY_MAX_REPLICAS` 環境變數參數。

若只變更程式碼：

```bash
azd deploy product-service
azd deploy api-gateway
```

Node 映像使用 Node 26 LTS；Python 映像使用 Python 3.15，符合
Microsoft OpenTelemetry 1.6.0 的 `Python >=3.10` 要求。兩者均以非 root 使用者執行，並繫結至
`0.0.0.0`。Ingress/探測分別使用連接埠 8080 (gateway) 及 8000 (product)。
私人映像提取會使用各自獨立、範圍限於登錄檔的受控識別 `AcrPull`,
而非登錄檔管理員密碼。登錄檔管理員帳戶已停用。

執行原始碼回歸測試時，請在本機使用 Python 3.15 及 Node.js 26.12.1 或更新的 26.x 版本：

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/product-service/requirements.txt
python -m unittest discover -s src/product-service -p 'test_main.py' -v
cd src/api-gateway
npm ci
npm test
```

預期結果：六項產品測試及八項 Node 測試結果均通過。Gateway 測試
會測試本機測試後端，包括逾時、斷線、後端 500、
404、無效 ID、格式錯誤的 JSON 及過大的輸入。測試不需要 Azure
憑證。啟用遙測的回歸測試也會在全新
程序中測試實際 SDK，並在本機擷取 spans，而不會傳送至 Azure。
請參閱 [版本及 HTTP 測試指南](../README.md#versions-and-local-regression-checks)
以了解確切的穩定版本、官方來源及可選的套件鏡像建置引數。

## 使用 Docker 進行本機開發

在此範例目錄中執行。請使用使用者定義的網絡， **而非 `localhost`
透過一個容器連接另一個容器**:

```bash
docker network create azd-microservices-demo
docker build -t local-product ./src/product-service
docker build -t local-gateway ./src/api-gateway
docker run -d --name azd-product --network azd-microservices-demo \
  -p 127.0.0.1:8001:8000 local-product
docker run -d --name azd-gateway --network azd-microservices-demo \
  -p 127.0.0.1:8080:8080 -e PRODUCT_SERVICE_URL=http://azd-product:8000 local-gateway
curl --fail-with-body http://localhost:8080/api/products
```

預期結果：五項產品。HTTP 僅用於此本機 Docker 網絡。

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

`azd monitor --logs` 會開啟入口網站檢視；不會串流顯示終端機記錄。
Node SDK 必須在載入 **Express 和 Axios 之前啟動**. Application
Insights 3.17.1 支援已測試的 Node.js 26.15.0 執行階段 (其 Node 26 引擎
版本範圍為 `^26.12.1`)。npm overrides 刻意將其 exporter 保持在
`1.0.0-beta.47`，以符合 Azure Monitor 1.21.0 的依賴項，並將 OpenTelemetry API
保持在 `1.9.1`，符合 SDK 2.x 的 peer 範圍。Exporter `beta.48` 會引入 SDK 3.x
依賴項；在此依賴圖中同時允許兩代 API，會導致註冊
錯誤及 no-op tracer provider。請維持這些相容性限制，直至
SDK 更新通過已啟用遙測的回歸測試。
HTTP instrumentation override 將 `@opentelemetry/instrumentation-http` 固定至
`0.222.0` 以修正 [CVE-2026-128080](https://github.com/advisories/GHSA-3v2p-hm54-8qcq).
此版本會從傳入要求 spans 中遮蔽已知的敏感查詢參數，例如已簽署 URL
憑證。遙測回歸測試會檢查此遮蔽功能，
同時保留非敏感查詢參數。

Node SDK 會收集 gateway 要求/及依賴項。Python 使用受支援的
`microsoft-opentelemetry` distro，而非已棄用的 OpenCensus。在建立 Flask 之前，
`use_microsoft_opentelemetry(enable_azure_monitor=True, logger_name=__name__)`
會設定 Flask 要求的自動 instrumentation、受支援的依賴項
instrumentation 及應用程式記錄。請在該呼叫 `Flask` <strong>之後</strong> 匯入：該
instrumentor 會取代 `flask.Flask`，因此較早的 `from flask import Flask`
會保留未經 instrumentation 的類別，即使記錄及 HTTP 依賴項正常運作亦然。
distro 會從環境中讀取
`APPLICATIONINSIGHTS_CONNECTION_STRING` ，Bicep 會將其注入為
Container Apps secret。若沒有此值，就不會啟動遙測 exporter，
因此本機測試可離線執行。Node 和 Python instrumentation 應
傳播標準 trace context；仍需透過部署驗證 Azure 擷取及跨服務關聯。
仍須透過部署驗證。

傳入的 HTTP SERVER spans 應填入 `requests`；傳出的 HTTP CLIENT
spans 則填入 `dependencies`。Python `logger.info` 訊息會填入 `traces`,
而非 `requests`，即使其文字寫有「Request」亦然。Gateway `console.log`
訊息會保留為 stdout 記錄；不會啟用 console telemetry。抽樣及
擷取延遲表示這些資料表的資料列數不一定相同。
未設定的執行階段 `OTEL_SERVICE_NAME` 會產生後備角色，例如
`unknown_service:python3.15`；這本身並不代表要求追蹤已失效。
目前不會由 Bicep 注入此執行階段變數，也不會從 azd env 對應此變數。

在 Application Insights Logs 中產生要求並檢查：

```kusto
requests
| where timestamp > ago(1h)
| where name contains "products"
| summarize RequestCount=count(), AvgDuration=avg(duration) by bin(timestamp, 5m)
```

Python 應用程式訊息：

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products"
| project timestamp, message, severityLevel
```

請預留擷取延遲並考慮抽樣；不要預期要求數量準確或
延遲時間必定有保證。未設定自訂警示或儀表板。

## 實作練習

### 練習 1：修改目錄

**起點:** `src/product-service/main.py`.
**目標:** 驗證服務是否獨立部署。
將固定 `products` 清單中 Laptop 的庫存由 50 改為 49，執行
`azd deploy product-service`，然後要求 `${GATEWAY_URL}/api/products/1`.

**成功標準 / 解答:** HTTP 200，且包含 `"stock":49`。還原為 50 並重新部署。
**常見問題:** 修改了 gateway，而非擁有目錄的服務。
此操作修改的是來源資料，而非持久化庫存資料庫。

### 練習 2：驗證複本設定

**起點:** `infra/app/product-service.bicep`.
**目標:** 觀察基礎架構變更，而非猜測自動擴展情況。
將 `minReplicas: 1` 改為 `minReplicas: 2`，執行 `azd up`，然後：

```bash
az containerapp show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" \
  --query properties.template.scale -o json
```

**成功標準:** 已設定的最小值為 2，而最大值仍為 10。
將最小值還原為 1 並執行 `azd up`.
**常見問題:** `azd deploy` 單獨執行不會套用至其他共用
基礎架構的變更。請勿將 `maxReplicas` 設為零來模擬故障。
此操作驗證的是設定，而非負載測試或保證複本數會即時變更。

### 練習 3：在本機測試服務無法使用時的處理方式

**起點:** 上文的兩個本機 Docker 容器均正在執行。
**目標:** 區分後端故障與找不到產品。
只停止 product 容器：

```bash
docker stop azd-product
curl -i http://localhost:8080/api/products
docker start azd-product
curl --fail-with-body http://localhost:8080/api/products
```

**成功標準:** 停止期間，gateway 會回傳 503，並包含
`"error":"Product service unavailable"`；重新啟動後，清單會回傳 200。
如有需要，請在短暫啟動延遲後重試。
**常見問題:** 停止 gateway 測試的是另一種故障； (不會收到 HTTP 回應).

## 成本及生產環境的不足之處

預設的最小複本數會令運算資源持續運行。登錄檔及監控亦會產生
費用。尚無經驗證的固定 $50/月費總額：請估算區域 CPU/記憶體、
複本時數、要求、登錄檔及記錄保留費用，並使用
[Azure 定價計算器](https://azure.microsoft.com/pricing/calculator/).
請盡快刪除學習資源。

生產環境所需工作包括驗證、/授權、範圍受限的受控識別、
持久化資料、輸入/回應驗證、可觀測性驗證、
負載/及故障測試、CI/CD、警示及復原程序。新增訂單
服務、佇列或資料庫是另一項實作工作，並非已完成的
練習，也不是此處已有的功能。

## 疑難排解及清理

- **首次佈建時找不到映像:** bootstrap 應使用公開映像；
  請驗證主要映像參數預設值及部署模組對應。
- **產品回傳 503:** 請檢查 product 記錄、映像修訂版本及注入的內部 HTTPS URL。
- **路徑回傳非預期的 404:** product API 為唯讀；請驗證路由，而非不存在的 CRUD 處理程式。
- **沒有遙測資料:** 檢查執行階段連接字串，但不要公開這些資料，並
  預留擷取延遲。啟動前確認連接字串環境變數
  已設定；本機執行時刻意停用遙測。
  保持 SDK 在框架匯入前啟動，並安裝已提交的鎖定檔
  搭配 `npm ci`；混用不同世代的 OpenTelemetry API 可能會在不知不覺間停用
  Node provider。單靠記錄追蹤資料，不能證明 Flask 要求 instrumentation 正常運作。

在此範例目錄中執行：

```bash
azd down
```

檢查刪除提示，並確認專用資源群組已移除。

[上一項：Flask API](../../../../../examples/container-app/simple-flask-api) · [下一項：資料庫應用程式](../../../../../examples/database-app) ·
[AI 開發](../../../docs/chapter-02-ai-development/README.md) ·
[課程首頁](../../../README.md) · [回報問題](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->