# 簡易 Flask API — Azure Container Apps

**程度:** 初級 · **時間:** 包括設定需時 30–45 分鐘

使用 Azure Developer CLI 部署 Python Flask CRUD API (azd)。已包括原始碼、Dockerfile、
Bicep 和部署參數。這是一個 <strong>學習範例</strong>, 而非
可供正式環境使用的 API。

## 你將學到

- 使用 azd 建置及發佈容器。
- 設定 ingress 和存活/就緒探測。
- 驗證 CRUD 回應及檢視應用程式記錄。
- 了解為何記憶體內資料不適合需要持久性的應用程式。

```mermaid
flowchart LR
    Client -->|HTTPS| API[Flask API — Container App]
    API --> Memory[Process-local item dictionary]
    API -->|stdout| Logs[Container Apps / Log Analytics]
```

**重要事項:** 項目會儲存在單一程序中。預設為 **一個 Gunicorn 工作程序，
0–1 個複本**, 以避免不同工作程序之間的資料不一致/複本。
重新啟動、修訂版本變更或縮減至零時，項目會遺失。增加複本
需要共用持久性儲存空間。此 API 沒有驗證或授權功能。

## 先決條件

- [目前穩定版 azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
  (截至審核時（2026-12-10）已驗證的版本：1.40.1).
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) 以供驗證。
- Docker（其 daemon 必須正在執行）；預設的本機映像建置需要 Docker。
- Azure 訂用帳戶、建立資源及指派角色的權限，以及 Container Apps 區域配額。
- 用於以下命令的 Bash (或相應的 PowerShell).
- Python 3.15（供選用的本機開發使用）。

```bash
azd version
az version
docker info
azd auth login
az login
```

CLI 工具各自使用不同的登入工作階段。請在兩者中使用相同的訂用帳戶。

## 快速開始

在存放庫根目錄執行：

```bash
cd examples/container-app/simple-flask-api
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
RG_NAME=$(azd env get-value AZURE_RESOURCE_GROUP)
API_NAME=$(azd env get-value API_NAME)
curl --fail-with-body "${API_URL}/health"
```

預期結果：HTTP 200 及包含 `"status":"healthy"`,
`"service":"simple-flask-api"`和目前 UTC 時間戳記的 JSON。
佈建及映像建置通常需時數分鐘；所需時間會有所不同。

初始佈建會使用在連接埠 80 接聽的公開 hello-world 映像。
`azure.yaml` 會選取 `infra/app/api.bicep` 及其相應的參數檔案，以進行
服務部署；此部署會將映像、ingress 和探測切換至連接埠 8000。
請勿刪除這些部署參數。

如要進行整合，主要 Bicep 輸入仍為 `environmentName`, `location`,
及選用的 `apiImage`. `main.parameters.json` 會將這些項目繫結至 `AZURE_ENV_NAME`,
`AZURE_LOCATION`和 `SERVICE_API_IMAGE_NAME` (並使用啟動備用設定).
服務部署會使用主要輸出 `AZURE_CONTAINER_ENVIRONMENT_ID`,
`AZURE_CONTAINER_REGISTRY_NAME`和 `AZURE_CONTAINER_REGISTRY_ENDPOINT`.
使用 `API_NAME`, `API_ENDPOINT`和 `AZURE_RESOURCE_GROUP` 以作驗證。
沒有新增由使用者提供的認證或佈建參數。

## 驗證 CRUD

在同一個複本仍然運作期間，依次執行以下操作：

```bash
# Create: HTTP 201; note the returned id (1 for a fresh process).
curl -i -X POST "${API_URL}/api/items" \
  -H "Content-Type: application/json" \
  -d '{"name":"Test Item","description":"My first item"}'

# Read list: HTTP 200, total 1 in a fresh process.
curl --fail-with-body "${API_URL}/api/items"

# Replace 1 if your create response returned another id.
curl --fail-with-body "${API_URL}/api/items/1"
curl -i -X PUT "${API_URL}/api/items/1" \
  -H "Content-Type: application/json" -d '{"name":"Updated Item"}'
curl -i -X DELETE "${API_URL}/api/items/1"
curl -i "${API_URL}/api/items/1"
```

成功時：POST 201，讀取/PUT 200、DELETE 204（沒有內文），然後找不到項目時回傳 404。
格式錯誤的/非物件 JSON、空白/非字串名稱，或非字串描述
會回傳 400。無效要求不會建立或修改項目。
如果項目在要求之間消失，請檢查是否發生重新啟動或縮減至零；
這是記憶體內儲存的限制，並非持久性儲存。

| 端點 | 方法 |
|---|---|
| `/` | GET — 服務資訊 |
| `/health` | GET — 存活狀態/就緒狀態 |
| `/api/items` | GET、POST |
| `/api/items/{id}` | GET、PUT、DELETE |

## 記錄和設定

```bash
az containerapp logs show --name "$API_NAME" --resource-group "$RG_NAME" --follow
```

預期結果：Gunicorn 啟動、要求存取記錄及應用程式訊息。
`azd monitor --logs` 會開啟入口網站檢視畫面；不會將記錄串流至終端機。
已佈建 Application Insights，但 **此 Flask 程式碼並未加入監測功能**;
請使用 Container Apps 的/Log Analytics 檢視 stdout 記錄。

編輯 `infra/app/api.bicep` 以設定 CPU/記憶體、副本限制或縮放規則，然後
執行 `azd up`。預設值為 0.5 vCPU、1 GiB、最少 0 個 / 最多 1 個複本，以及
50 個並行要求的 HTTP 閾值。縮減至零可能會增加冷啟動延遲。

已停用登錄管理員密碼。應用程式會使用自己的受控識別，從私人映像登錄
拉取映像，並使用範圍限定於登錄的 `AcrPull` 角色指派。改編此範例時，請將識別
及角色指派保留在應用程式模組中。
環境名稱最多為 25 個字元，讓產生的應用程式名稱符合
Container Apps 的 32 個字元限制。

任意 `azd env set MAX_REPLICAS`, `API_KEY`, `LOG_LEVEL`或
`SCALE_TO_ZERO_TIMEOUT` 值並未連接至此範本或應用程式 **。**.
設定值不會自動令其成為執行階段環境變數。
映像會明確繫結至連接埠 8000；如要更改連接埠，請一併更新 Dockerfile、Bicep ingress 和探測。
。

## 檔案

```text
azure.yaml
infra/main.bicep
infra/main.parameters.json
infra/app/container-apps.bicep       # Environment, registry, monitoring
infra/app/api.bicep                  # App, ingress, probes, scale settings
infra/app/api.parameters.json        # Image and resource values for azd deploy
src/app.py
src/Dockerfile
src/requirements.txt
```

## 本機開發

在此範例目錄中執行：

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/requirements.txt
python -m unittest discover -s src -p 'test_app.py' -v
python src/app.py
```

在另一個終端機中測試 `http://localhost:8000/health` 及 CRUD 端點。
或者建置並執行實際映像：

```bash
docker build -t flask-api:local ./src
docker run --rm -p 8000:8000 flask-api:local
```

預期的原始碼測試結果：五項測試全部通過。測試涵蓋 CRUD、格式錯誤的 JSON、
不會造成變更的無效輸入、健康狀態及不存在的路由。映像會以
非 root 使用者及一個 Gunicorn 工作程序執行；如未取代
程序本機字典，請勿增加工作程序數目。請參閱 [版本及 HTTP 測試指南](../README.md#versions-and-local-regression-checks)
以了解固定版本、官方參考資料、鏡像設定及實際容器測試。

首次部署後如只修改程式碼，請執行 `azd deploy api`.
如修改 Bicep，請執行 `azd up` 以重新佈建及部署。

## 實作練習

### 1. 驗證輸入拒絕

**起點:** 已部署的 API， `API_URL` 見上文。
**目標:** 驗證 API 會拒絕無效的 JSON 結構及缺少名稱的要求。

```bash
curl -i -X POST "${API_URL}/api/items" \
  -H "Content-Type: application/json" -d '[]'
curl -i -X POST "${API_URL}/api/items" \
  -H "Content-Type: application/json" -d '{"name":""}'
```

**成功準則 / 解答:** 兩者均回傳帶有 JSON 錯誤訊息的 400，而非 500。
**常見問題:** 遺漏 JSON content-type 標頭。

### 2. 新增唯讀版本端點

**起點:** `src/app.py`. **目標:** 擴充並重新部署 API。
在此區塊之前加入 `if __name__ == '__main__':` ：

```python
@app.route('/version', methods=['GET'])
def version():
    return jsonify({'version': '1.0.0'})
```

執行 `azd deploy api`，然後 `curl --fail-with-body "${API_URL}/version"`.
**成功準則:** HTTP 200 及 `{"version":"1.0.0"}`.
**常見問題:** 將路由放在阻塞中的 `app.run()` 呼叫之後，於
使用 `python src/app.py`.

### 知識檢查

為何一個工作程序不足以儲存持久資料？因為即使只有一個程序，重新啟動時仍會失去
其字典。正式環境版本需要持久的共用儲存空間、
驗證、授權、資料庫遷移、測試及營運監測。

## 成本及疑難排解

這並非保證免費的 $0 部署：即使應用程式運算量為零，Basic 登錄及記錄儲存空間/擷取
仍可能產生費用。請使用
[定價計算機](https://azure.microsoft.com/pricing/calculator/) 查看你所在區域的費用。

- **Docker 建置失敗:** 請確認 `docker info`、網絡存取及相依項目。
- **應用程式不健康:** 檢查主控台/系統記錄，並確認映像連接埠、ingress、
  及探測設定一致。不可使用 Flask 連接埠探測佔位映像。
- **403/權限:** 請確認訂用帳戶及建立資源的權限。
- **項目消失:** 記憶體內狀態會在重新啟動時重設/或縮減至零時重設；請新增資料庫
  以確保資料持久。

## 清理及後續步驟

```bash
azd down
```

檢視刪除提示，並確認專用資源群組已移除。
請勿對包含無關資料的資源群組執行破壞性清理。

[下一步：資料庫應用程式](../../../../../examples/database-app) · [微服務](../../../../../examples/container-app/microservices) ·
[容器概覽](../README.md) · [課程首頁](../../../README.md) ·
[回報問題](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->