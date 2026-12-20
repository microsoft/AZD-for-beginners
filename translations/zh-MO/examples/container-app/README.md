# 使用 AZD 部署 Container Apps 的範例

此目錄包含兩個教學範例，附有原始碼、Dockerfile、
Bicep 基礎架構，以及 `azure.yaml`。

## 選擇範例

| 範例 | 實作內容 | 先決條件 |
|---|---|---|
| [簡易 Flask API](../../../../examples/container-app/simple-flask-api) | 單一 Python CRUD API、記憶體內項目、健康狀態探測、HTTP 擴展 | 基本 CLI 及 HTTP 知識 |
| [雙服務微服務](../../../../examples/container-app/microservices) | Node.js 閘道、內部唯讀 Python 產品服務、遙測及擴展 | 請先完成單一服務範例 |

包括設定及驗證，請預留 30–60 分鐘。Azure 佈建所需時間視乎情況而異。

## 先決條件

- [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) （用於驗證命令）
- Docker（其 daemon 必須正在執行），用於建置這些容器映像
- 具備資源建立權限及足夠區域配額的 Azure 訂用帳戶
- 用於 shell 範例的 Bash，或相應的 PowerShell 命令

```bash
azd version
az version
docker info
azd auth login
az login
```

兩個工具的登入工作階段彼此獨立。請使用目前穩定版的 azd；截至目前，
審核時已驗證的版本 (2026-12-10) 為 1.40.1。較舊版本的最低要求聲明並非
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

初始佈建會使用在連接埠 80 上執行的公開 hello-world 映像。各服務專用的
Bicep 參數檔案可讓你 `azd deploy` 將其替換為建置的應用程式映像
及正確的應用程式連接埠/探測 (Flask 使用 8000/產品服務使用 8080，閘道使用 8080).
請將這些檔案與其 `azure.yaml` `module` 設定一併保留。

## 設定：變更項目及其影響

`azure.yaml` 用於選擇原始碼目錄、語言、主機及部署模組。
容器 CPU/記憶體、輸入流量、探測、複本數量及擴展規則均定義於
中 **Bicep**, 而非任意的 `resources`, `scale`，或 `regions` 服務屬性。

`azd env set SOME_VALUE ...` 會在本機儲存值。只有當參數、環境對應或 hook 明確使用該值時，它才會變更已部署的
資源。只有當參數、環境對應或 hook 明確使用該值時，才會消耗該值。這些範例不會使用
這些範例不會使用 `MAX_REPLICAS`, `SCALE_TO_ZERO_TIMEOUT`,
`CONTAINER_APP_REPLICA_TYPE`，也不會使用 azd 環境值中的自訂 canary 設定。
編輯相關的 Bicep，然後執行 `azd up` 以重新佈建及部署。

請勿將應用程式原始碼放在 `infra/`. `project` 必須指向包含 Dockerfile 及相依性清單的原始碼
目錄。

## 監察及費用

- `azd monitor --logs` 會開啟入口網站檢視畫面；它並非終端機記錄串流。
  請使用 `az containerapp logs show --follow` 及實際的資源名稱。
- 簡易 API 會寫入 stdout 記錄，並透過 Container Apps/Log Analytics 收集。
  其已佈建的 Application Insights 資源不會自動進行檢測。
- 微服務閘道使用 Node.js Application Insights SDK；Python
  服務會使用受支援的 Microsoft OpenTelemetry 發行套件，以收集 Flask 請求、
  受支援的相依性及應用程式記錄（須設定其連接字串）。
- 縮減至零個複本可降低計算費用，但容器登錄及記錄擷取/儲存
  仍可能產生費用。微服務的預設設定會讓複本持續執行。
  請在
  [Azure 定價計算機](https://azure.microsoft.com/pricing/calculator/).

## 進階模式——未包含的實作

以下是設計方向，並非額外的本機專案或可直接複製執行的程式碼片段：

- **持久化資料及驗證:** 替換記憶體內儲存區，並加入
  Microsoft Entra ID 驗證/及授權，然後才用於生產環境。
- **藍綠部署/canary 部署:** 使用 Container Apps 多修訂模式、修訂
  標籤、流量權重、健康狀態驗證及回復程序。
  這些範例中沒有 `deploymentStrategy: canary` azd 設定。
  請參閱 [修訂管理](https://learn.microsoft.com/azure/container-apps/revisions).
- **多區域:** 在 Bicep 中建立不同的環境及應用程式，並設計
  全域路由及資料一致性。服務 `regions` 清單並非 azd
  部署機制。
- **佇列背景工作者:** 加入背景工作者原始碼、相依性、佇列資源、具資料平面角色的受控
  識別，以及經驗證的擴展規則。不要複製空的
  路徑，並期望它成為可執行的專案。 `src/worker` 路徑，並期望它成為可執行的專案。
- **Dapr:** 佈建元件、設定 sidecar、安裝相符的 SDK，
  並實作狀態/及 pub-sub 錯誤處理。
- **機密:** 盡可能使用受控識別及角色指派。單是
  建立 Key Vault 並不會授予應用程式存取權或載入機密。

## 版本及本機迴歸檢查

映像使用 Node.js 26 LTS 及 Python 3.15。Microsoft OpenTelemetry 1.6.0
宣告 `Python >=3.10` 時沒有設定上限；其 PyPI 分類器目前
列出的版本截至 3.14，但這並不明確代表排除 3.15。
相依性已鎖定為截至 2026-12-10 經驗證的穩定版本。

• **Python API**: Flask 3.1.3、Werkzeug 3.1.9 及 Gunicorn 27.0.1。
• <strong>閘道</strong>: Express 5.3.0、Axios 1.22.0 及 Application Insights 3.17.1。
  `npm ci` 使用已提交且經完整性檢查的鎖定檔。
  相容性覆寫會保留 exporter `1.0.0-beta.47` 及 OpenTelemetry API
  `1.9.1` 以配合 SDK 的 OpenTelemetry 2.x 相依性圖；exporter `beta.48` 會引入
  不相容的 3.x 相依性圖。已啟用 SDK 的實際迴歸測試會檢查此界限。
• **Python 遙測**: `microsoft-opentelemetry` 1.6.0 會取代已淘汰的
  `opencensus-ext-azure`。其穩定發行版包含上游預發行版的
  OpenTelemetry instrumentation/及 exporter；這是受支援套件的
  相依性組合，並非聲稱所有傳遞相依套件均為 GA。
• <strong>映像擷取</strong>: 每個應用程式均有自己的使用者指派受控識別，並具備
  限於登錄範圍的 `AcrPull`；容器登錄管理員密碼已停用。執行部署的
  主體除了需要建立資源的權限，亦需要建立角色指派的權限。
  `LegacyRegistryPermissions` 明確選擇 ACR 的 RBAC 模式，以便 `AcrPull`;
  切換至 ABAC 時，必須使用不同的存放庫角色。

請先依照各範例的原始碼測試命令操作。然後在存放庫根目錄執行
共用 HTTP 冒煙測試，並以 <strong>僅限本機容器進行</strong>:

```bash
FLASK_URL=http://localhost:8000 \
PRODUCT_URL=http://localhost:8001 \
GATEWAY_URL=http://localhost:8080 \
python -m unittest discover -s examples/container-app/tests -p 'test_http.py' -v
```

將產品服務的連接埠 8000 發佈為主機連接埠 8001，以直接測試產品服務。
未設定的 URL 會略過該範例。只停止你的產品容器，然後使用
測試錯誤處理 `GATEWAY_URL=http://localhost:8080 TEST_BACKEND_UNAVAILABLE=1`
及相同的 unittest 命令 (保持 `PRODUCT_URL` 未設定)。之後重新啟動容器。
測試涵蓋實際 CRUD、唯讀產品、閘道轉送，以及已清理的
503 錯誤。無須執行 Azure 操作或提供認證。

官方參考資料： [Python 生命週期](https://devguide.python.org/versions/),
[Node.js 發行版本](https://nodejs.org/en/about/previous-releases),
[Flask](https://pypi.org/project/Flask/3.1.3/),
[Werkzeug](https://pypi.org/project/Werkzeug/3.1.9/),
[Gunicorn](https://pypi.org/project/gunicorn/27.0.1/),
[Express](https://www.npmjs.com/package/express/v/5.3.0),
[Axios](https://www.npmjs.com/package/axios/v/1.22.0),
[Application Insights](https://www.npmjs.com/package/applicationinsights/v/3.17.1),
[Microsoft OpenTelemetry 1.6.0 API 及執行階段支援](https://pypi.org/project/microsoft-opentelemetry/1.6.0/),
[上游發行記錄](https://github.com/microsoft/opentelemetry-distro-python/blob/main/CHANGELOG.md),
及 [Microsoft 的導入建議](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).

Docker 建置預設使用公開 PyPI/npm。如果你的環境使用核准的
匿名鏡像，請傳入 `--build-arg PYTHON_PACKAGE_INDEX=<index-url>` 或
`--build-arg NPM_CONFIG_REGISTRY=<registry-url>`。切勿將認證放入建置
引數、鎖定檔、 `.env` 檔案或已提交的原始碼。使用
重新產生 npm 鎖定檔 `npm install --package-lock-only --omit-lockfile-registry-resolved` 以確保
環境專用的套件來源/帳戶 URL 不會被記錄；完整性雜湊值則會保留。

Bicep 範本使用穩定版 API：
[Container Apps/環境 2026-07-01](https://learn.microsoft.com/azure/templates/microsoft.app/2026-07-01/containerapps),
[Container Registry 2026-11-01](https://learn.microsoft.com/azure/templates/microsoft.containerregistry/2026-11-01/registries),
[Log Analytics 2026-03-01](https://learn.microsoft.com/azure/templates/microsoft.operationalinsights/2026-03-01/workspaces),
以及 [資源群組 2025-04-01](https://learn.microsoft.com/azure/templates/microsoft.resources/2025-04-01/resourcegroups).
本機編譯並不能證明部署成功；較舊的 Bicep 型別套件可能會
警告尚未提供最新的 Registry 結構描述。

### 驗證快照——2026-12-10

閘道映像已在本機 ARM64 Docker 引擎上成功建置
(Node.js 26.15.0)。兩個 Python 映像均已重建並使用
`--platform linux/amd64`執行 Python 3.15.3。所有映像均以 UID 1000 執行。由於測試環境無法完成公開套件 CDN 的 TLS 交握，因此使用了經核准的匿名
套件鏡像；沒有停用憑證檢查，也沒有降級任何版本。
未停用憑證檢查，也沒有降級任何版本。
`azd` Container Apps 映像建置預設使用 AMD64；本機映像測試並不能取代在 Azure 中驗證部署及遙測擷取。
本機映像測試並不能取代在 Azure 中驗證部署及遙測擷取。

• <strong>原始碼測試</strong>: Flask 5 項/5 項、產品服務 6 項/6 項、閘道 8 項/8 項全部通過，包括實際測試
  每條閘道產品服務路由均逾時五秒。兩個 Python 映像均通過
  `python -m pip check`；閘道 `npm ls --omit=dev` 沒有回報問題。
• **HTTP 冒煙測試**: 三組測試套件均在建置完成的容器上，使用
  動態指派的 loopback 連接埠全部通過。只停止產品容器
  會產生已清理的閘道 503 回應；重新啟動容器後則恢復 200 回應。
  停止及/重新啟動的測試刻意略過了兩個不相關的測試套件。
  這些全堆疊檢查最初使用 Python 3.14；更新至 3.15.3 後，
  兩個 Python 映像均再次通過其原始碼測試、相依性檢查及實際的
  Gunicorn HTTP CRUD/唯讀檢查（使用 AMD64）。
• <strong>遙測啟動</strong>: 已安裝的 Microsoft 發行套件之主控台 exporter
  在離線狀態下輸出了實際的 Flask 請求 span。Azure 匯出及擷取並未
  進行測試。後續啟用遙測的迴歸測試，在修正框架匯入順序前重現了 SERVER span 遺失的問題。
  Node 也需要乾淨且相容的 OpenTelemetry 相依性圖：先前混用的 API 版本
  即使 HTTP 專用測試通過，仍會導致 provider 變成 no-op。
  修正後的鎖定檔產生過程不再出現先前的 peer-resolution 警告，實際 SDK
  現已能匯出本機擷取的請求
  及相依性 span，並使用共用的 trace ID。/及相依性 span，並使用共用的 trace ID。
• <strong>基礎架構</strong>: 這些僅限本機的命令使用 Bicep 0.48.1 編譯了兩個主範本
  及其服務模組：

```bash
az bicep build --file examples/container-app/simple-flask-api/infra/main.bicep --stdout
az bicep build --file examples/container-app/microservices/infra/main.bicep --stdout
```

編譯器針對 `BCP081` Registry API 2026-11-01 的 (型別尚未包含在
該本機編譯器套件中) 發出警告，並提示有更新版本的 Bicep；沒有更新任何全域工具。
已通過。 `git diff --check -- examples/container-app` 存放庫的
離線連結檢查工具驗證了所有三份已編輯的 README：15 個本機連結，零個
失敗 (由於主機缺少 Markdown，因此在一次性容器中執行。).
沒有執行任何 Azure 資源
操作、雲端部署、映像發佈或即時遙測驗證。佈建
部署及 Azure RBAC 權限傳播/仍需另外進行整合檢查。
仍需另外進行整合檢查。

## 清理

在範例目錄中執行：

```bash
azd down
```

檢視刪除提示，並確認專用資源群組已移除。
未經額外設計及測試，請勿將這些範例作為生產環境的基準。

[範例索引](../README.md) · [課程首頁](../../README.md) ·
[Container Apps 文件](https://learn.microsoft.com/azure/container-apps/) ·
[回報問題](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->