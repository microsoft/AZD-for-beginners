# 雙服務微服務 — Azure Container Apps

**程度:** 中級 · **時間:** 包含設定在內 45–60 分鐘

此學習範例實作了一個 **Node.js API 閘道** 以及一個 **唯讀的 Python
產品服務**. 包含原始碼、Dockerfile、Bicep 和 azd 設定。
這不是經過正式環境強化的系統。

## 您將學到

- 獨立部署兩個服務。
- 透過 HTTPS 使用內部後端 FQDN。
- 驗證成功、找不到和服務無法使用時的回應。
- 了解遙測和獨立擴展的界線。

```mermaid
flowchart LR
    Client -->|HTTPS| Gateway[Public Node.js gateway — port 8080]
    Gateway -->|HTTPS internal FQDN| Product[Internal Python product API — port 8000]
    Gateway -. request/dependency telemetry .-> Insights[Application Insights]
    Product -. OpenTelemetry requests/dependencies/logs .-> Insights
```

產品目錄在記憶體中包含五項固定產品。沒有 **POST、
PUT 或 DELETE 處理常式**, 資料庫、Service Bus、訂單/使用者/通知服務、
C#或 Go 程式碼。這些都是未來開發構想，並非目前包含的功能。
閘道不會驗證使用者；內部輸入不等於
應用程式授權。

## 必要條件

請先完成 [單一 Flask API](../../../../../examples/container-app/simple-flask-api) 範例。
安裝目前穩定版的 azd (經驗證的版本（2026-12-10）：1.40.1)、Azure CLI，
以及已啟動守護程式的 Docker。您需要 Azure 訂用帳戶、資源
建立和角色指派權限，以及 Container Apps 區域配額。

```bash
azd version
az version
docker info
azd auth login
az login
```

在兩個 CLI 工具中使用相同的訂用帳戶。以下命令使用 Bash。

## 部署與驗證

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

**成功:** health 回應 200；清單回應 200，且包含 <strong>五個</strong> 產品；產品 1 是筆記型電腦
價格為 999.99、庫存為 50；未知產品則回應 404。
回應中會包含描述；時間戳記則可能不同。

初次佈建會使用連接埠 80 上的公開 hello-world 映像，以避免嘗試
從空的登錄推送不存在的映像。服務專用的 Bicep 模組
和參數檔會在/期間以建置後的映像、應用程式連接埠和探查設定取代它們
`azd deploy`。主要參數會保留已發布的映像名稱，供日後佈建使用。

整合時，主要輸入仍為 `environmentName`, `location`,
`apiGatewayImage`和 `productServiceImage`。映像值會繫結至
`SERVICE_API_GATEWAY_IMAGE_NAME` 和 `SERVICE_PRODUCT_SERVICE_IMAGE_NAME`.
。服務參數會使用 `AZURE_CONTAINER_ENVIRONMENT_NAME`,
`AZURE_CONTAINER_REGISTRY_NAME`, `APPLICATIONINSIGHTS_NAME`, `API_GATEWAY_NAME`,
`PRODUCT_SERVICE_NAME`和 `PRODUCT_SERVICE_HOST` 輸出。登錄端點
是 `AZURE_CONTAINER_REGISTRY_ENDPOINT`；公開驗證端點
`API_GATEWAY_URL`. `PRODUCT_SERVICE_URL` 是內部 HTTPS URL。
沒有新的使用者提供憑證或佈建參數。

## 服務與網路

| 服務 | 公開端點 | 預設資源 |
|---|---|---|
| 閘道 | GET `/`, `/health`, `/api/products`, `/api/products/:id` | 1 vCPU、2 GiB、2–20 個複本 |
| 產品 | GET `/`, `/health`, `/products`, `/products/<id>` | 0.5 vCPU、1 GiB、1–10 個複本 |

產品輸入具有 `external: false` 和 `allowInsecure: false`。Bicep 會將
`PRODUCT_SERVICE_URL=https://<actual-internal-fqdn>` 注入閘道。HTTP 會
重新導向；HTTPS 符合已設定的輸入。簡短的 DNS 名稱必須符合
**實際的 Container App 名稱**, 而非邏輯服務索引鍵 `product-service`.
請勿嘗試直接從筆記型電腦呼叫內部 URL。

閘道呼叫產品時的逾時為五秒。找不到產品 ID 時
會傳回 404；傳輸失敗或/其他後端失敗則傳回 503。閘道
`/health` 只會檢查閘道，不會檢查後端是否可用。
回應不會揭露後端位址或例外詳細資料。格式錯誤的 JSON
會傳回 400，過大的 JSON 主體會傳回 413，而未知路由會傳回 JSON 404。

## 檔案與設定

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

擴展、CPU、/記憶體、連接埠和探查設定都在 `infra/app/*.bicep`中設定。請修改這些
檔案並執行 `azd up` 以套用基礎結構並重新部署。本範例沒有
`GATEWAY_MAX_REPLICAS` 環境變數參數。

若只變更程式碼：

```bash
azd deploy product-service
azd deploy api-gateway
```

Node 映像使用 Node 26 LTS；Python 映像使用 Python 3.15，符合
Microsoft OpenTelemetry 1.6.0 的 `Python >=3.10` 需求。兩者皆以非 root 使用者執行，並繫結至
`0.0.0.0`。輸入/探查分別使用連接埠 8080 (（閘道）) 和 8000 (（產品）)。
私有映像提取使用各自獨立、限定於登錄範圍的受控識別 `AcrPull`,
而非登錄管理員密碼。登錄管理員帳戶已停用。

若要執行原始碼回歸測試，請在本機使用 Python 3.15 和 Node.js 26.12.1 或更新的 26.x 版本：

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/product-service/requirements.txt
python -m unittest discover -s src/product-service -p 'test_main.py' -v
cd src/api-gateway
npm ci
npm test
```

預期結果：六項產品測試和八項 Node 測試結果皆通過。閘道測試
會測試本機測試後端，包括逾時、斷線、後端 500、
404、無效 ID、格式錯誤的 JSON，以及過大的輸入。測試不需要 Azure
憑證。啟用遙測的回歸測試也會在全新
程序中測試實際的 SDK，於本機擷取追蹤，而不傳送至 Azure。
請參閱 [版本與 HTTP 測試指南](../README.md#versions-and-local-regression-checks)
以了解確切的穩定版本、官方來源，以及選用的套件鏡像建置引數。

## 使用 Docker 進行本機開發

請從此範例目錄執行。使用使用者定義的網路， **而非 `localhost`
從一個容器連線到另一個容器**:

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

預期結果：五項產品。僅在此本機 Docker 網路中使用 HTTP。

```bash
docker stop azd-product azd-gateway
docker rm azd-product azd-gateway
docker network rm azd-microservices-demo
```

## 監視

```bash
az containerapp logs show --name "$GATEWAY_NAME" --resource-group "$RG_NAME" --follow
# In a separate terminal:
az containerapp logs show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" --tail 100
```

`azd monitor --logs` 會開啟入口網站檢視；不會串流終端機記錄。
Node SDK 必須在 **載入 Express 和 Axios 之前啟動**. Application
Insights 3.17.1 支援已測試的 Node.js 26.15.0 執行階段 (其 Node 26 引擎
範圍為 `^26.12.1`)。npm 覆寫設定刻意讓其匯出器維持在
`1.0.0-beta.47`，以符合 Azure Monitor 1.21.0 的相依性，並讓 OpenTelemetry API 維持在
版本 `1.9.1`，位於 SDK 2.x 對等相依性範圍內。匯出器 `beta.48` 會引入 SDK 3.x
相依性；在此相依性圖中同時允許兩代 API，會造成註冊
錯誤和無作用的追蹤提供者。在啟用遙測的回歸測試通過之前，請維持這些相容性限制。
遙測的回歸測試通過之前，請維持這些相容性限制。
HTTP 插樁覆寫會將 `@opentelemetry/instrumentation-http` 固定在
`0.222.0` 以修正 [CVE-2026-128080](https://github.com/advisories/GHSA-3v2p-hm54-8qcq).
此版本會從傳入要求追蹤中遮蔽已知的敏感查詢參數，例如已簽署 URL
憑證。遙測回歸測試會檢查此遮蔽行為，
同時保留非敏感查詢參數。

Node SDK 會收集閘道要求/相依性。Python 使用受支援的
`microsoft-opentelemetry` 發行版，而非已淘汰的 OpenCensus。在建立 Flask 之前，
`use_microsoft_opentelemetry(enable_azure_monitor=True, logger_name=__name__)`
會設定 Flask 要求自動插樁、受支援的相依性
插樁和應用程式記錄。請在 `Flask` <strong>之後</strong> 匯入；該
插樁器會取代 `flask.Flask`，因此若提前匯入， `from flask import Flask`
即使記錄和 HTTP 相依性正常，仍會保留未插樁的類別。
該發行版會從環境中讀取
`APPLICATIONINSIGHTS_CONNECTION_STRING` ，此值由 Bicep 注入為
Container Apps 秘密。若未提供此值，就不會啟動任何遙測匯出器，
因此本機測試可離線執行。Node 和 Python 插樁應
傳播標準追蹤內容；仍需透過部署驗證 Azure 擷取和跨服務關聯。
仍需透過部署驗證 Azure 擷取和跨服務關聯。

傳入的 HTTP SERVER 跨度應填入 `requests`；傳出的 HTTP CLIENT
跨度則填入 `dependencies`。Python `logger.info` 訊息會填入 `traces`,
而非 `requests`，即使其文字寫著「Request」也一樣。閘道 `console.log`
訊息仍是 stdout 記錄；未啟用主控台遙測。取樣和
擷取延遲表示這些資料表的資料列數不一定相同。
未設定的執行階段 `OTEL_SERVICE_NAME` 會產生如
`unknown_service:python3.15`這樣的後援角色；這本身不代表要求追蹤已損毀。
Bicep 目前不會注入此執行階段變數，也不會從 azd env 對應此變數。

在 Application Insights Logs 中產生要求並檢查：

```kusto
requests
| where timestamp > ago(1h)
| where name contains "products"
| summarize RequestCount=count(), AvgDuration=avg(duration) by bin(timestamp, 5m)
```

若要查看 Python 應用程式訊息：

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products"
| project timestamp, message, severityLevel
```

請留意擷取延遲和取樣；不要預期要求數量完全精確，或
延遲一定有保證。未設定自訂警示或儀表板。

## 實作練習

### 練習 1：修改目錄

**起始狀態:** `src/product-service/main.py`.
**目標:** 驗證服務可獨立部署。
將固定 `products` 清單中 Laptop 的庫存從 50 改為 49，執行
`azd deploy product-service`，然後要求 `${GATEWAY_URL}/api/products/1`.

**成功條件 / 解答:** HTTP 200，且包含 `"stock":49`。將庫存還原為 50 並重新部署。
**常見問題:** 修改了閘道，而非擁有目錄的服務。
這會變更來源資料，而不是持久化的庫存資料庫。

### 練習 2：驗證複本設定

**起始狀態:** `infra/app/product-service.bicep`.
**目標:** 在不臆測自動擴展行為的情況下，觀察基礎結構變更。
將 `minReplicas: 1` 變更為 `minReplicas: 2`，執行 `azd up`，然後：

```bash
az containerapp show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" \
  --query properties.template.scale -o json
```

**成功條件:** 設定的最小值為 2，最大值維持 10。
將最小值還原為 1 並執行 `azd up`.
**常見問題:** `azd deploy` 單獨執行
不會套用至其他共用 `maxReplicas` 基礎結構的變更。請勿將
設為零來模擬故障。

### 這會驗證設定，而非負載測試或保證複本數量立即變更。

**練習 3：在本機測試服務無法使用時的處理方式:** 上述兩個本機 Docker 容器都正在執行。
**目標:** 區分後端故障和找不到產品。
只停止產品容器：

```bash
docker stop azd-product
curl -i http://localhost:8080/api/products
docker start azd-product
curl --fail-with-body http://localhost:8080/api/products
```

**成功條件:** 停止期間，閘道會傳回 503，並包含
`"error":"Product service unavailable"`；重新啟動後，清單會傳回 200。
如有需要，請稍候片刻再重試，讓服務完成啟動。
**常見問題:** 停止閘道測試的是另一種故障 (沒有 HTTP 回應).

## 成本與正式環境缺口

預設的最小複本數會讓運算資源持續運作。登錄和監視也會產生
費用。尚未驗證固定的每月 $50/總費用：請估算區域 CPU/記憶體、
複本時數、要求、登錄和記錄保留的費用，並使用
[Azure 定價計算機](https://azure.microsoft.com/pricing/calculator/).
。請儘速刪除學習資源。

正式環境所需工作包括驗證/授權、範圍受限的受控識別、
持久化資料、輸入/與回應驗證、可觀測性驗證、
負載/與故障測試、CI/／CD、警示和復原程序。新增訂單
服務、佇列或資料庫是另一項實作工作，並非已完成的
練習或此處已提供的功能。

## 疑難排解與清除

- **首次佈建時找不到映像:** 引導程序應使用公開映像；
  請確認主要映像參數預設值和部署模組對應。
- **產品服務傳回 503:** 請檢查產品記錄、映像修訂版本，以及注入的內部 HTTPS URL。
- **路徑意外傳回 404:** 產品 API 為唯讀；請確認路由，而非不存在的 CRUD 處理常式。
- **沒有遙測:** 檢查執行階段連接字串時，請勿將其揭露，並
  等待資料擷取。請確認連接字串環境變數在啟動前
  已存在；本機執行刻意不啟用遙測。
  請確保 SDK 在匯入架構前啟動，並安裝已提交的鎖定檔
  時使用 `npm ci`；混用不同世代的 OpenTelemetry API 可能會悄悄停用
  Node 提供者。只有記錄追蹤並不能證明 Flask 要求插樁正常。

請從此範例目錄執行：

```bash
azd down
```

檢查刪除提示，並確認專用資源群組已移除。

[上一個：Flask API](../../../../../examples/container-app/simple-flask-api) · [下一個：資料庫應用程式](../../../../../examples/database-app) ·
[AI 開發](../../../docs/chapter-02-ai-development/README.md) ·
[課程首頁](../../../README.md) · [回報問題](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->