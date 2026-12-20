# 雙服務微服務 — Azure Container Apps

**程度:** 中級 · **時間:** 包括設定在內需時 45–60 分鐘

這個學習範例實作一個 **Node.js API Gateway** 及一個 **唯讀 Python
Product Service**. 包括原始碼、Dockerfiles、Bicep 及 azd 設定。
這不是經過生產環境強化的系統。

## 你將學到

- 獨立部署兩個服務。
- 透過 HTTPS 使用內部後端 FQDN。
- 驗證成功、找不到資源及服務不可用時的回應。
- 了解遙測及獨立擴展的界線。

```mermaid
flowchart LR
    Client -->|HTTPS| Gateway[Public Node.js gateway — port 8080]
    Gateway -->|HTTPS internal FQDN| Product[Internal Python product API — port 8000]
    Gateway -. request/dependency telemetry .-> Insights[Application Insights]
    Product -. OpenTelemetry requests/dependencies/logs .-> Insights
```

產品目錄在記憶體中包含五款固定產品。當中 **沒有 POST、
PUT 或 DELETE 處理常式**, 資料庫、Service Bus、訂單/使用者/通知服務、
C#，亦沒有 Go 程式碼。這些是未來的開發構想，並非本範例包含的功能。
閘道不會驗證使用者；內部輸入流量並不能取代
應用程式授權。

## 先決條件

請先完成 [單一 Flask API](../../../../../examples/container-app/simple-flask-api) 範例。
安裝目前穩定版本的 azd (於 2026-12-10 驗證的版本：1.40.1)、Azure CLI，
以及已啟動 Docker daemon 的 Docker。你需要 Azure 訂用帳戶、資源
建立及角色指派權限，以及 Container Apps 區域配額。

```bash
azd version
az version
docker info
azd auth login
az login
```

兩個 CLI 工具請使用相同的訂用帳戶。以下指令使用 Bash。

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

**成功:** health 回應 200；清單回應 200，包含 <strong>五</strong> 款產品；產品 1 是一部 Laptop，
價格為 999.99，庫存為 50；未知產品會回應 404。
回應中會包含描述；時間戳記則會有所不同。

首次佈建會使用連接埠 80 上的公開 hello-world 映像檔，避免從空的登錄檔
提取不存在的映像檔。服務專屬的 Bicep 模組
及參數檔會在/期間以已建置的映像檔、應用程式連接埠和探測設定取代它們
`azd deploy`。主要參數會保留已發布的映像檔名稱，供日後佈建使用。

整合時，主要輸入仍然是 `environmentName`, `location`,
`apiGatewayImage`，以及 `productServiceImage`。映像檔值會綁定至
`SERVICE_API_GATEWAY_IMAGE_NAME` 及 `SERVICE_PRODUCT_SERVICE_IMAGE_NAME`.
。服務參數會使用 `AZURE_CONTAINER_ENVIRONMENT_NAME`,
`AZURE_CONTAINER_REGISTRY_NAME`, `APPLICATIONINSIGHTS_NAME`, `API_GATEWAY_NAME`,
`PRODUCT_SERVICE_NAME`，以及 `PRODUCT_SERVICE_HOST` 輸出。登錄檔端點
是 `AZURE_CONTAINER_REGISTRY_ENDPOINT`；公開驗證端點
`API_GATEWAY_URL`. `PRODUCT_SERVICE_URL` 則是內部 HTTPS URL。
沒有新增由使用者提供的認證或佈建參數。

## 服務及網絡

| 服務 | 公開端點 | 預設資源 |
|---|---|---|
| 閘道 | GET `/`, `/health`, `/api/products`, `/api/products/:id` | 1 個 vCPU、2 GiB、2–20 個複本 |
| 產品 | GET `/`, `/health`, `/products`, `/products/<id>` | 0.5 個 vCPU、1 GiB、1–10 個複本 |

產品輸入流量使用 `external: false` 及 `allowInsecure: false`。Bicep 會將
`PRODUCT_SERVICE_URL=https://<actual-internal-fqdn>` 注入閘道。HTTP 會
重新導向；HTTPS 則符合已設定的輸入流量。短 DNS 名稱必須符合
**實際的 Container App 名稱**, 而非邏輯服務索引鍵 `product-service`.
請勿嘗試直接從手提電腦呼叫內部 URL。

閘道呼叫產品服務時設有五秒逾時。缺少的產品 ID
會傳回 404；傳輸失敗及/其他後端失敗則會傳回 503。閘道
`/health` 只會檢查閘道本身，不會檢查後端是否可用。
回應不會公開後端地址或例外詳細資料。格式錯誤的 JSON
會傳回 400，過大的 JSON 主體會傳回 413，而未知路徑會傳回 JSON 404。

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

擴展、CPU/記憶體、連接埠及探測設定均在 `infra/app/*.bicep`中設定。修改這些
檔案並執行 `azd up` 以套用基礎架構並重新部署。本範例沒有
`GATEWAY_MAX_REPLICAS` 環境變數參數。

如只變更程式碼：

```bash
azd deploy product-service
azd deploy api-gateway
```

Node 映像檔使用 Node 26 LTS；Python 映像檔使用 Python 3.15，符合
Microsoft OpenTelemetry 1.6.0 的 `Python >=3.10` 要求。兩者均以非 root 使用者執行，並繫結至
`0.0.0.0`。輸入流量/探測分別使用連接埠 8080 (（閘道）) 及 8000 (（產品）)。
私有映像檔提取會使用各自獨立、範圍限定至登錄檔的受控識別 `AcrPull`,
，而非登錄檔管理員密碼。登錄檔管理員帳戶已停用。

如要進行原始碼回歸測試，請在本機使用 Python 3.15 及 Node.js 26.12.1 或更新的 26.x 版本：

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/product-service/requirements.txt
python -m unittest discover -s src/product-service -p 'test_main.py' -v
cd src/api-gateway
npm ci
npm test
```

預期結果：六項產品測試及八項 Node 測試結果均通過。閘道測試
會使用本機測試後端進行測試，包括逾時、斷線、後端 500、
404、無效 ID、格式錯誤的 JSON 及過大的輸入。測試不需要 Azure
認證。啟用遙測的回歸測試亦會在全新程序中測試實際 SDK，
並在本機擷取 spans，而不會傳送至 Azure。
請參閱 [版本及 HTTP 測試指南](../README.md#versions-and-local-regression-checks)
，了解確切的穩定版本、官方來源，以及可選的套件鏡像建置引數。

## 使用 Docker 進行本機開發

請在此範例目錄中執行。使用使用者自訂網絡， **而非 `localhost`
從一個容器連接另一個容器**:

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

預期結果：五款產品。HTTP 僅用於此本機 Docker 網絡。

```bash
docker stop azd-product azd-gateway
docker rm azd-product azd-gateway
docker network rm azd-microservices-demo
```

## 監察

```bash
az containerapp logs show --name "$GATEWAY_NAME" --resource-group "$RG_NAME" --follow
# In a separate terminal:
az containerapp logs show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" --tail 100
```

`azd monitor --logs` 會開啟入口網站檢視畫面；不會串流顯示終端機記錄。
Node SDK 必須在載入 Express 及 Axios <strong>之前啟動</strong>. Application
Insights 3.17.1 支援經測試的 Node.js 26.15.0 執行階段 (其 Node 26 引擎
範圍為 `^26.12.1`)。npm overrides 刻意將其 exporter 固定在
`1.0.0-beta.47`，以符合 Azure Monitor 1.21.0 的相依性；OpenTelemetry API 則固定
在 `1.9.1`，處於 SDK 2.x 的 peer 範圍內。Exporter `beta.48` 會引入 SDK 3.x
相依性；在此相依圖中同時允許兩代 API，會導致註冊
錯誤及 no-op tracer provider。請維持這些相容性限制，直至
SDK 更新通過啟用遙測的回歸測試。
HTTP instrumentation override 將 `@opentelemetry/instrumentation-http` 固定
`0.222.0` 至 [以修正 CVE-2026-128080](https://github.com/advisories/GHSA-3v2p-hm54-8qcq).
此版本會從傳入要求 spans 中遮蓋已知的敏感查詢參數，例如已簽署 URL
認證。遙測回歸測試會檢查此遮蓋功能，同時保留非敏感查詢參數。
。

Node SDK 會收集閘道要求/及相依項目。Python 使用受支援的
`microsoft-opentelemetry` distro，而非已淘汰的 OpenCensus。在建立 Flask 之前，
`use_microsoft_opentelemetry(enable_azure_monitor=True, logger_name=__name__)`
會設定 Flask 要求自動 instrumentation、受支援的相依項目
instrumentation 及應用程式記錄。請在該呼叫 `Flask` <strong>之後</strong> 匯入；此
instrumentor 會取代 `flask.Flask`，因此若在之前 `from flask import Flask`
匯入，即使記錄及 HTTP 相依項目正常運作，仍會保留未經 instrumentation 的類別。
distro 會從環境讀取
`APPLICATIONINSIGHTS_CONNECTION_STRING` ，Bicep 會將其注入為
Container Apps secret。若沒有此值，就不會啟動遙測 exporter，因此本機測試可離線運作。Node 及 Python instrumentation 應
傳播標準 trace context；Azure 擷取及跨服務關聯仍需透過部署驗證。
。
。

傳入的 HTTP SERVER spans 應填入 `requests`；傳出的 HTTP CLIENT
spans 則會填入 `dependencies`。Python `logger.info` 訊息會填入 `traces`,
而非 `requests`，即使訊息文字寫着「Request」亦一樣。閘道 `console.log`
訊息仍會保留為 stdout 記錄；未有啟用主控台遙測。抽樣及
擷取延遲代表這些資料表的資料列數目未必相同。
未設定執行階段 `OTEL_SERVICE_NAME` 時，會產生如
`unknown_service:python3.15`等後備角色；單憑此情況並不代表要求追蹤失效。
目前 Bicep 不會注入此執行階段變數，azd env 亦不會將其映射。

在 Application Insights Logs 中產生要求並檢查：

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

請預留擷取延遲及抽樣時間；不要預期要求數目或延遲時間會完全準確，亦
不保證一定會取得。未有設定自訂警示或儀表板。

## 實作練習

### 練習 1：修改目錄

**起點:** `src/product-service/main.py`.
**目標:** 驗證服務可獨立部署。
將固定 `products` 清單中 Laptop 的庫存由 50 改為 49，執行
`azd deploy product-service`，然後要求 `${GATEWAY_URL}/api/products/1`.

**成功條件 / 回應為 HTTP 200，並包含:** 。還原為 50 並重新部署。 `"stock":49`。
**常見問題:** 修改了閘道，而非擁有產品目錄的服務。
這會變更原始資料，而非持續保存的庫存資料庫。

### 練習 2：驗證複本設定

**起點:** `infra/app/product-service.bicep`.
**目標:** 觀察基礎架構變更，而非猜測自動擴展結果。
將 `minReplicas: 1` 改為 `minReplicas: 2`，執行 `azd up`，然後：

```bash
az containerapp show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" \
  --query properties.template.scale -o json
```

**成功條件:** 已設定的最小值為 2，最大值仍為 10。
將最小值還原為 1 並執行 `azd up`.
**。:** `azd deploy` 常見問題
單獨執行 `maxReplicas` 不會套用至其他共用基礎架構的變更。請勿將
設為零來模擬故障。這只會驗證設定，並非負載測試，也不保證複本數目會即時更新。

### 練習 3：在本機測試服務不可用時的處理方式

**起點:** 上述兩個本機 Docker 容器均正在執行。
**目標:** 分辨後端故障與找不到產品。
只停止產品容器：

```bash
docker stop azd-product
curl -i http://localhost:8080/api/products
docker start azd-product
curl --fail-with-body http://localhost:8080/api/products
```

**成功條件:** 停止期間，閘道會回應 503，並包含
`"error":"Product service unavailable"`；重新啟動後，清單會回應 200。
如有需要，請稍候片刻再重試。
**。:** 常見問題 (停止閘道會測試另一種故障情況).

## 沒有 HTTP 回應

費用及生產環境缺口
預設的最小複本數會令運算資源持續運作。登錄檔及監察亦會產生 $50/費用。沒有經驗證的固定每月/總額：請在
中估算區域 CPU、記憶體、
[複本時數、要求、登錄檔及記錄保留費用。](https://azure.microsoft.com/pricing/calculator/).
請盡快刪除學習資源。

生產環境工作包括驗證/授權、範圍受限的受控識別、
持續性資料、輸入/及回應驗證、可觀測性驗證、
負載及/故障測試、CI/CD、警示及復原程序。新增訂單/服務、佇列或資料庫屬於獨立的實作工作，並非已完成的
練習，也不是此處已提供的功能。
。

## 疑難排解及清理

- **首次佈建時找不到映像檔:** bootstrap 應使用公開映像檔；
  請驗證主要映像檔參數預設值及部署模組映射。
- **產品回應 503:** 請檢查產品記錄、映像檔修訂版本及注入的內部 HTTPS URL。
- **意外收到 404:** 產品 API 為唯讀；請驗證路由，而非不存在的 CRUD 處理常式。
- **沒有遙測資料:** 檢查執行階段連接字串，但切勿公開它們，並
  預留擷取延遲。啟動前請確認連接字串環境變數
  已設定；本機執行會刻意停用遙測。
  請確保 SDK 在框架匯入前啟動，並使用已提交的 lockfile
  及 `npm ci`；混用不同世代的 OpenTelemetry API 可能會在沒有提示下停用
  Node provider。記錄中有 traces 並不能證明 Flask 要求 instrumentation 正常運作。

請在此範例目錄中執行：

```bash
azd down
```

請檢閱刪除提示，並確認專用資源群組已移除。

[上一頁：Flask API](../../../../../examples/container-app/simple-flask-api) · [下一頁：資料庫應用程式](../../../../../examples/database-app) ·
[AI 開發](../../../docs/chapter-02-ai-development/README.md) ·
[課程首頁](../../../README.md) · [回報問題](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->