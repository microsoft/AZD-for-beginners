# 使用 AZD 部署 Container App 的範例

此目錄包含兩個教學範例，內含原始碼、Dockerfile、
Bicep 基礎架構，以及 `azure.yaml`。兩者都未達正式環境所需的安全強化程度。

## 選擇範例

| 範例 | 實作內容 | 先決條件 |
|---|---|---|
| [簡易 Flask API](../../../../examples/container-app/simple-flask-api) | 單一 Python CRUD API、記憶體內項目、健康探查、HTTP 擴縮 | 基本 CLI 和 HTTP 知識 |
| [雙服務微服務](../../../../examples/container-app/microservices) | Node.js 閘道、僅供內部讀取的 Python 產品服務、遙測與擴縮 | 請先完成單一服務範例 |

包含設定與驗證，請預留 30–60 分鐘。Azure 佈建所需時間不一。

## 先決條件

- [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) 供驗證命令使用
- 已啟動背景程式的 Docker，用於建置這些容器映像
- 具備資源建立權限及足夠區域配額的 Azure 訂用帳戶
- 用於 Shell 範例的 Bash，或相應的 PowerShell 命令

```bash
azd version
az version
docker info
azd auth login
az login
```

這兩項工具的登入工作階段彼此獨立。請使用目前的穩定版 azd；截至審查時，
目前經驗證的版本 (2026-12-10) 為 1.40.1。舊版最低版本的說法並不構成
相容性保證。

## 快速入門

在存放庫根目錄執行：

```bash
cd examples/container-app/simple-flask-api
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

預期結果：HTTP 200，並包含 `"status": "healthy"`。請依照範例 README 建立、
讀取、更新及刪除項目，並檢視記錄。

```mermaid
flowchart LR
    Code[Source + Dockerfile] --> Build[azd builds and publishes image]
    Bicep[Bicep infrastructure] --> Azure[Registry + Container Apps environment]
    Build --> Deploy[Service Bicep deploys image, ingress and probes]
    Azure --> Deploy
    Deploy --> Verify[Test endpoint + inspect logs]
```

初始佈建會在連接埠 80 使用公開的 hello-world 映像。各服務專屬的
Bicep 參數檔可讓您 `azd deploy` 將其替換為建置好的應用程式映像
以及正確的應用程式連接埠/探查 (Flask 為 8000/產品服務，閘道為 8080).
請將這些檔案與其 `azure.yaml` `module` 設定一併保留。

## 設定：哪些項目會影響哪些內容

`azure.yaml` 用來選擇原始碼目錄、語言、主機和部署模組。
容器 CPU/記憶體、輸入流量、探查、複本數量及擴縮規則定義於
中， **Bicep**, 而非任意的 `resources`, `scale`或 `regions` 服務屬性。

`azd env set SOME_VALUE ...` 會在本機儲存值。只有在參數、環境對應或 Hook 明確使用該值時，它才會變更已部署的
資源。這些範例不會使用
這些值，也不會使用 azd 環境值中的 `MAX_REPLICAS`, `SCALE_TO_ZERO_TIMEOUT`,
`CONTAINER_APP_REPLICA_TYPE`或自訂 Canary 設定。
編輯相關的 Bicep，然後執行 `azd up` 以重新佈建及部署。

請勿將應用程式原始碼放在 `infra/`. `project` 必須指向包含 Dockerfile 和相依性資訊清單的原始碼
目錄。

## 監視與成本

- `azd monitor --logs` 會開啟入口網站檢視畫面；它不是終端機記錄串流。
  請搭配實際資源名稱使用 `az containerapp logs show --follow` 。
- 簡易 API 會寫入 stdout 記錄，並透過 Container Apps/Log Analytics 收集。
  其佈建的 Application Insights 資源不會自動進行檢測。
- 微服務閘道使用 Node.js Application Insights SDK；Python
  服務則在設定連接字串後，使用受支援的 Microsoft OpenTelemetry 發行套件處理 Flask 要求、
  受支援的相依項目及應用程式記錄。
- 縮減至零可降低運算費用，但登錄和記錄擷取/儲存
  仍可能產生費用。微服務的預設設定會讓複本持續執行。
  請使用下列工具估算您所在區域及使用量的費用：
  [Azure 定價計算機](https://azure.microsoft.com/pricing/calculator/).

## 進階模式 — 範例中未包含的實作

以下是設計方向，不是額外的本機專案，也不是可直接複製執行的程式碼片段：

- **持續性資料與驗證:** 取代記憶體內儲存區，並新增
  Microsoft Entra ID 驗證/及授權功能，再用於正式環境。
- **藍綠部署/Canary 部署:** 使用 Container Apps 多修訂模式、修訂
  標籤、流量權重、健康狀態驗證及復原程序。
  這些範例中沒有 `deploymentStrategy: canary` azd 設定。
  請參閱 [修訂管理](https://learn.microsoft.com/azure/container-apps/revisions).
- **多區域:** 在 Bicep 中建立個別環境和應用程式，並設計
  全域路由和資料一致性。服務 `regions` 清單並不是 azd
  部署機制。
- **佇列背景工作:** 新增背景工作原始碼、相依性、佇列資源、具資料平面角色的受控
  識別，以及經驗證的擴縮規則。請勿複製一個空的
  路徑，然後期待它會成為可執行的專案。 `src/worker` 。
- **Dapr:** 佈建元件、設定 Sidecar、安裝相符的 SDK，
  並實作狀態/及 Pub/Sub 錯誤處理。
- **祕密:** 盡可能使用受控識別和角色指派。僅僅
  建立 Key Vault，並不會授予應用程式存取權，也不會載入祕密。

## 版本與本機迴歸檢查

映像使用 Node.js 26 LTS 和 Python 3.15。Microsoft OpenTelemetry 1.6.0
宣告 `Python >=3.10` 且未設定上限；其 PyPI 分類器目前
列出的版本最高至 3.14，但這並未明確排除 3.15。
相依項目已固定為截至 2026-12-10 驗證過的穩定版本。

• **Python API**: Flask 3.1.3、Werkzeug 3.1.9 和 Gunicorn 27.0.1。
• <strong>閘道</strong>: Express 5.3.0、Axios 1.22.0 和 Application Insights 3.17.1。
  `npm ci` 使用已提交且經完整性檢查的鎖定檔。
  相容性覆寫保留了 exporter `1.0.0-beta.47` 和 OpenTelemetry API
  `1.9.1` 以符合 SDK 的 OpenTelemetry 2.x 相依性圖；exporter `beta.48` 則會引入
  不相容的 3.x 相依性圖。實際啟用 SDK 的迴歸測試會檢查此界線。
• **Python 遙測**: `microsoft-opentelemetry` 1.6.0 取代了已淘汰的
  `opencensus-ext-azure`。其穩定版發行套件包含上游預先發行版本的
  OpenTelemetry 檢測套件/和 exporters；這是受支援套件的
  相依性集合，並不表示所有傳遞相依套件都已正式推出。
• <strong>映像提取</strong>: 每個應用程式都有自己的使用者指派受控識別，並具備
  限定登錄範圍的 `AcrPull`權限；登錄管理員密碼已停用。執行部署的
  主體除了資源建立權限外，也需要建立角色指派的權限。
  `LegacyRegistryPermissions` 明確選取 ACR 的 RBAC 模式，以便 `AcrPull`;
  切換至 ABAC 時，必須使用不同的存放庫角色。

請先執行各範例的原始碼測試命令。接著，在存放庫根目錄執行共用 HTTP 冒煙測試，測試對象為
您的本機容器 <strong>僅限</strong>:

```bash
FLASK_URL=http://localhost:8000 \
PRODUCT_URL=http://localhost:8001 \
GATEWAY_URL=http://localhost:8080 \
python -m unittest discover -s examples/container-app/tests -p 'test_http.py' -v
```

將產品服務的 8000 連接埠發佈為主機的 8001 連接埠，以進行直接產品服務檢查。
未設定 URL 時會略過該範例。僅停止您的產品容器，然後使用
測試錯誤處理 `GATEWAY_URL=http://localhost:8080 TEST_BACKEND_UNAVAILABLE=1`
以及相同的 unittest 命令 (保持 `PRODUCT_URL` 未設定)。之後重新啟動容器。
測試涵蓋實際 CRUD、唯讀產品服務、閘道轉送，以及經過清理的
503 錯誤。不需要 Azure 作業或認證。

官方參考資料： [Python 生命週期](https://devguide.python.org/versions/),
[Node.js 發行版本](https://nodejs.org/en/about/previous-releases),
[Flask](https://pypi.org/project/Flask/3.1.3/),
[Werkzeug](https://pypi.org/project/Werkzeug/3.1.9/),
[Gunicorn](https://pypi.org/project/gunicorn/27.0.1/),
[Express](https://www.npmjs.com/package/express/v/5.3.0),
[Axios](https://www.npmjs.com/package/axios/v/1.22.0),
[Application Insights](https://www.npmjs.com/package/applicationinsights/v/3.17.1),
[Microsoft OpenTelemetry 1.6.0 API 與執行階段支援](https://pypi.org/project/microsoft-opentelemetry/1.6.0/),
[上游發行記錄](https://github.com/microsoft/opentelemetry-distro-python/blob/main/CHANGELOG.md),
以及 [Microsoft 的入門建議](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).

Docker 建置預設會使用公開的 PyPI/和 npm。如果您的環境使用經核准的
匿名鏡像，請傳入 `--build-arg PYTHON_PACKAGE_INDEX=<index-url>` 或
`--build-arg NPM_CONFIG_REGISTRY=<registry-url>`。請勿將認證放入建置
引數、鎖定檔、 `.env` 檔案或已提交的原始碼中。請使用
重新產生 npm 鎖定檔， `npm install --package-lock-only --omit-lockfile-registry-resolved` 以確保
環境專用的套件來源/帳戶 URL 不會被記錄；完整性雜湊會保留。

Bicep 範本使用穩定版 API：
[Container Apps/環境 2026-07-01](https://learn.microsoft.com/azure/templates/microsoft.app/2026-07-01/containerapps),
[登錄 2026-11-01](https://learn.microsoft.com/azure/templates/microsoft.containerregistry/2026-11-01/registries),
[Log Analytics 2026-03-01](https://learn.microsoft.com/azure/templates/microsoft.operationalinsights/2026-03-01/workspaces),
以及 [資源群組 2025-04-01](https://learn.microsoft.com/azure/templates/microsoft.resources/2025-04-01/resourcegroups).
本機編譯無法證明部署成功；較舊的 Bicep 型別套件可能會
警告 Registry 的最新結構描述無法使用。

### 驗證快照 — 2026-12-10

閘道映像已在本機 ARM64 Docker 引擎上成功建置
(Node.js 26.15.0)。兩個 Python 映像都已重新建置並使用
`--platform linux/amd64`執行測試，所用 Python 版本為 3.15.3。所有映像均以 UID 1000 執行。由於測試環境與公開套件 CDN 的 TLS 交握失敗，因此使用經核准的匿名
套件鏡像；未停用任何憑證檢查，也未降級任何版本。
。
`azd` Container Apps 預設會將映像建置為 AMD64；本機映像測試不能取代在 Azure 中驗證部署及遙測擷取。
。

• <strong>原始碼測試</strong>: Flask 5 項/5 項、產品服務 6/6 項、閘道 8/8 項測試通過，其中包含每個閘道產品路由都實際等待
  五秒的逾時測試。兩個 Python 映像都通過
  `python -m pip check`；閘道 `npm ls --omit=dev` 回報沒有問題。
• **HTTP 冒煙測試**: 三套測試全數通過，並在建置完成的容器上使用
  動態指派的迴路位址連接埠執行。僅停止產品容器後，
  閘道會傳回經清理的 503 回應；重新啟動容器後則恢復為 200 回應。
  停止後/重新啟動的測試刻意略過了兩套無關的測試。
  這些完整堆疊檢查一開始使用 Python 3.14；更新至 3.15.3 後，
  兩個 Python 映像都再次通過原始碼測試、相依性檢查，以及實際的
  Gunicorn HTTP CRUD/唯讀檢查，並在 AMD64 上執行。
• <strong>遙測啟動</strong>: 已安裝的 Microsoft 發行套件之主控台 exporter
  在離線狀態下輸出了實際的 Flask 要求 span。未測試 Azure 匯出和擷取。
  後續啟用遙測的迴歸測試，重現了修正架構匯入順序前缺少
  SERVER span 的問題。Node 也需要乾淨且相容的 OpenTelemetry 相依性圖：先前混用的 API 版本
  即使通過僅限 HTTP 的測試，仍會導致 Provider 成為 No-op。修正後的鎖定檔
  不再出現先前的 Peer 相依性解析警告，且實際 SDK
  現在會匯出本機擷取的要求
  相依性 span，並共用追蹤 ID。/。
• <strong>基礎結構</strong>: 這些僅限本機執行的命令使用 Bicep 0.48.1 編譯了兩個主要範本
  及其服務模組：

```bash
az bicep build --file examples/container-app/simple-flask-api/infra/main.bicep --stdout
az bicep build --file examples/container-app/microservices/infra/main.bicep --stdout
```

編譯器針對 `BCP081` Registry API 2026-11-01 的 (型別尚未納入
該本機編譯器套件中一事發出警告，) 並提示有較新版 Bicep；沒有更新任何全域工具。
。 `git diff --check -- examples/container-app` 已通過。存放庫的
離線連結檢查工具驗證了三個已編輯的 README：15 個本機連結，零
失敗。 (由於主機缺少 Markdown，因此在一次性容器中).
執行。沒有對 Azure 資源進行
作業、雲端部署、映像發佈或即時遙測驗證。這些範例的佈建、
部署及 Azure RBAC 傳播/仍須另行進行整合檢查。
。

## 清除

在範例目錄中執行：

```bash
azd down
```

檢閱刪除提示，並確認已移除專用的資源群組。
若未進一步設計與測試，請勿將這些範例作為正式環境的基準。

[範例索引](../README.md) · [課程首頁](../../README.md) ·
[Container Apps 文件](https://learn.microsoft.com/azure/container-apps/) ·
[回報問題](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->