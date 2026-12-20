# 使用 AZD 的 Container Apps 部署範例

此目錄包含兩個教學範例，附有原始程式碼、Dockerfile、
Bicep 基礎架構，以及 `azure.yaml`。兩者都未達生產環境標準。

## 選擇範例

| 範例 | 已實作內容 | 先決條件 |
|---|---|---|
| [簡易 Flask API](../../../../examples/container-app/simple-flask-api) | 單一 Python CRUD API、記憶體內項目、健康探測、HTTP 擴展 | 基本 CLI 和 HTTP 知識 |
| [雙服務微服務](../../../../examples/container-app/microservices) | Node.js 閘道、內部唯讀 Python 產品服務、遙測和擴展 | 先完成單一服務範例 |

預留 30–60 分鐘，包括設定和驗證。Azure 佈建所需時間各有不同。

## 先決條件

- [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) 以便執行驗證指令
- Docker 及正在執行的 Docker daemon，以建置這些容器映像
- 具備建立資源權限及充足區域配額的 Azure 訂用帳戶
- Shell 範例使用 Bash，或使用相應的 PowerShell 指令

```bash
azd version
az version
docker info
azd auth login
az login
```

這兩個工具使用各自獨立的登入工作階段。請使用目前的穩定版 azd；截至目前
審閱時經驗證的版本 (2026-12-10) 為 1.40.1。較舊的最低版本聲稱並非
相容性保證。

## 快速開始

在存放庫根目錄執行：

```bash
cd examples/container-app/simple-flask-api
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

預期結果：HTTP 200，並有 `"status": "healthy"`。請按照範例 README 建立、
讀取、更新和刪除項目，並檢視記錄。

```mermaid
flowchart LR
    Code[Source + Dockerfile] --> Build[azd builds and publishes image]
    Bicep[Bicep infrastructure] --> Azure[Registry + Container Apps environment]
    Build --> Deploy[Service Bicep deploys image, ingress and probes]
    Azure --> Deploy
    Deploy --> Verify[Test endpoint + inspect logs]
```

初始佈建會在連接埠 80 使用公開的 hello-world 映像。各服務專用的
Bicep 參數檔讓你可以 `azd deploy` 將其替換為建置好的應用程式映像
以及正確的應用程式連接埠/探測 (Flask 使用 8000/產品服務，閘道使用 8080).
請保留這些檔案及其 `azure.yaml` `module` 設定。

## 設定：各項設定的作用

`azure.yaml` 選取來源目錄、語言、主機和部署模組。
容器 CPU/記憶體、輸入流量、探測、複本數量和擴展規則均定義在
於 **Bicep**, 而非任意的 `resources`, `scale`，或 `regions` 服務屬性。

`azd env set SOME_VALUE ...` 會在本機儲存值。只有在參數、環境對應或 Hook 明確使用該值時，才會變更已部署的
資源。
這些範例不會使用 `MAX_REPLICAS`, `SCALE_TO_ZERO_TIMEOUT`,
`CONTAINER_APP_REPLICA_TYPE`，也不會使用 azd 環境值中的自訂 Canary 設定。
編輯相關的 Bicep，然後執行 `azd up` 以重新佈建和部署。

請勿將應用程式原始碼放在 `infra/`. `project` 必須指向包含 Dockerfile 和相依性清單的來源
目錄。

## 監視和成本

- `azd monitor --logs` 會開啟入口網站檢視畫面；它並非終端機記錄串流。
  請使用 `az containerapp logs show --follow` 及實際資源名稱。
- 簡易 API 會寫入 stdout 記錄，並透過 Container Apps/Log Analytics 收集。
  其佈建的 Application Insights 資源不會自動進行檢測。
- 微服務閘道使用 Node.js Application Insights SDK；Python
  服務使用受支援的 Microsoft OpenTelemetry 發行套件，以收集 Flask 要求、
  受支援的相依項目及應用程式記錄（設定連接字串時）。
- 縮減至零複本可降低運算費用，但 Registry 和記錄擷取/儲存
  仍可能產生費用。微服務的預設設定會讓複本持續執行。
  請在
  [Azure 定價計算機](https://azure.microsoft.com/pricing/calculator/).

## 進階模式 — 並非已實作功能

以下是設計方向，並非額外的本機專案或可直接複製執行的程式碼片段：

- **持續性資料和驗證:** 替換記憶體內儲存區，並加入
  Microsoft Entra ID 驗證/和授權，然後才用於生產環境。
- **藍綠部署/Canary 部署:** 使用 Container Apps 多修訂模式、修訂
  標籤、流量權重、健康狀態驗證和復原程序。
  這些範例沒有 `deploymentStrategy: canary` azd 設定。
  請參閱 [修訂管理](https://learn.microsoft.com/azure/container-apps/revisions).
- **多區域:** 在 Bicep 中建立個別環境和應用程式，並設計
  全域路由和資料一致性。服務 `regions` 清單並非 azd
  部署機制。
- **佇列背景工作:** 加入背景工作原始碼、相依項目、佇列資源、具資料平面角色的受控
  身分識別，以及經驗證的擴展規則。請勿複製一個空的
  路徑，然後期望它成為可執行的專案。 `src/worker` 。
- **Dapr:** 佈建元件、設定 Sidecar、安裝相符的 SDK，
  並實作狀態/和 Pub/Sub 錯誤處理。
- **密碼:** 盡可能使用受控識別和角色指派。單純
  建立 Key Vault 並不會授予應用程式存取權或載入密碼。

## 版本和本機回歸檢查

映像使用 Node.js 26 LTS 和 Python 3.15。Microsoft OpenTelemetry 1.6.0
聲明其 `Python >=3.10` 沒有上限；其 PyPI 分類器目前
列出至 3.14 的版本，但這並不代表明確排除 3.15。
相依項目已固定為截至 2026-12-10 經驗證的穩定版本。

• **Python API**: Flask 3.1.3、Werkzeug 3.1.9 和 Gunicorn 27.0.1。
• <strong>閘道</strong>: Express 5.3.0、Axios 1.22.0 和 Application Insights 3.17.1。
  `npm ci` 使用已提交並經完整性檢查的鎖定檔。
  相容性覆寫會保留 exporter `1.0.0-beta.47` 和 OpenTelemetry API
  `1.9.1` 以配合 SDK 的 OpenTelemetry 2.x 相依圖；exporter `beta.48` 會引入一個
  不相容的 3.x 相依圖。實際啟用 SDK 的回歸測試會檢查此界線。
• **Python 遙測**: `microsoft-opentelemetry` 1.6.0 取代已淘汰的
  `opencensus-ext-azure`。其穩定版發行套件包含上游的預發行版本
  OpenTelemetry instrumentations/和 exporters；這是受支援套件的
  相依項目集合，並不表示所有轉移相依套件都已正式推出。
• <strong>映像提取</strong>: 每個應用程式都有自己的使用者指派受控識別，並具備
  限定至 Registry 範圍的 `AcrPull`角色；Registry 管理員密碼已停用。負責部署的
  主體除了需要建立資源的權限，還需要建立角色指派的權限。
  `LegacyRegistryPermissions` 明確選取 ACR 的 RBAC 模式，以便 `AcrPull`;
  切換至 ABAC 時需要使用不同的存放庫角色。

請先按照各範例的原始碼測試指令操作。然後在存放庫根目錄執行，
針對 <strong>僅限本機容器</strong>:

```bash
FLASK_URL=http://localhost:8000 \
PRODUCT_URL=http://localhost:8001 \
GATEWAY_URL=http://localhost:8080 \
python -m unittest discover -s examples/container-app/tests -p 'test_http.py' -v
```

將產品服務的連接埠 8000 發佈為主機連接埠 8001，以進行直接產品檢查。
未設定 URL 時會略過該範例。只停止你的產品容器，然後使用
測試故障處理 `GATEWAY_URL=http://localhost:8080 TEST_BACKEND_UNAVAILABLE=1`
及相同的 unittest 指令 (保持 `PRODUCT_URL` 未設定)。之後重新啟動容器。
測試涵蓋實際 CRUD、唯讀產品服務、閘道轉送，以及經清理的
503 錯誤。無需 Azure 操作或認證。

官方參考資料： [Python 生命週期](https://devguide.python.org/versions/),
[Node.js 發行版本](https://nodejs.org/en/about/previous-releases),
[Flask](https://pypi.org/project/Flask/3.1.3/),
[Werkzeug](https://pypi.org/project/Werkzeug/3.1.9/),
[Gunicorn](https://pypi.org/project/gunicorn/27.0.1/),
[Express](https://www.npmjs.com/package/express/v/5.3.0),
[Axios](https://www.npmjs.com/package/axios/v/1.22.0),
[Application Insights](https://www.npmjs.com/package/applicationinsights/v/3.17.1),
[Microsoft OpenTelemetry 1.6.0 API 和執行階段支援](https://pypi.org/project/microsoft-opentelemetry/1.6.0/),
[上游發行版本記錄](https://github.com/microsoft/opentelemetry-distro-python/blob/main/CHANGELOG.md),
及 [Microsoft 的入門建議](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).

Docker 建置預設使用公開的 PyPI/和 npm。如果你的環境使用獲批准的
匿名鏡像，請傳入 `--build-arg PYTHON_PACKAGE_INDEX=<index-url>` 或
`--build-arg NPM_CONFIG_REGISTRY=<registry-url>`。切勿將認證資料放入建置
引數、鎖定檔、 `.env` 檔案或已提交的原始碼。請使用
重新產生 npm 鎖定檔， `npm install --package-lock-only --omit-lockfile-registry-resolved` 以確保
環境專用的套件來源/帳戶 URL 不會被記錄；完整性雜湊則會保留。

Bicep 範本使用穩定 API：
[Container Apps/環境 2026-07-01](https://learn.microsoft.com/azure/templates/microsoft.app/2026-07-01/containerapps),
[Registry 2026-11-01](https://learn.microsoft.com/azure/templates/microsoft.containerregistry/2026-11-01/registries),
[Log Analytics 2026-03-01](https://learn.microsoft.com/azure/templates/microsoft.operationalinsights/2026-03-01/workspaces),
和 [資源群組 2025-04-01](https://learn.microsoft.com/azure/templates/microsoft.resources/2025-04-01/resourcegroups).
本機編譯並不能證明部署成功；較舊的 Bicep 型別套件可能會
警告尚未提供最新的 Registry 結構描述。

### 驗證快照 — 2026-12-10

閘道映像在本機 ARM64 Docker 引擎上成功建置
(Node.js 26.15.0)。兩個 Python 映像均已重新建置並測試，使用
`--platform linux/amd64`執行 Python 3.15.3。所有映像均以 UID 1000 執行。由於測試環境中的公開套件 CDN TLS 交握失敗，因此使用了經批准的匿名
套件鏡像；沒有停用憑證檢查，也沒有降級任何版本。
。
`azd` Container Apps 映像建置預設為 AMD64；本機映像測試並不能
取代在 Azure 中驗證部署和遙測擷取。

• <strong>原始碼測試</strong>: Flask 5/5、產品服務 6/6、閘道 8/8 項測試全部通過，包括實際
  在每個閘道產品路由上設定五秒逾時。兩個 Python 映像都通過測試
  `python -m pip check`；閘道 `npm ls --omit=dev` 沒有回報問題。
• **HTTP 冒煙測試**: 三個測試套件均在已建置容器上，使用
  動態指派的迴路連接埠通過。只停止產品容器後
  會產生經清理的閘道 503 回應；重新啟動後則恢復 200 回應。
  停止後再/啟動的測試刻意略過了兩個無關的測試套件。
  這些全堆疊檢查最初使用 Python 3.14；更新至 3.15.3 後，
  兩個 Python 映像再次通過原始碼測試、相依性檢查及實際的
  Gunicorn HTTP CRUD/和唯讀檢查，並在 AMD64 上執行。
• <strong>遙測啟動</strong>: 已安裝的 Microsoft 發行套件之主控台 exporter
  在離線情況下輸出了實際的 Flask 要求 Span。未測試 Azure 匯出和擷取。
  後續啟用遙測的回歸測試發現，在修正框架匯入順序前，缺少
  SERVER Span。Node.js 亦需要乾淨且相容的 OpenTelemetry 相依圖：先前混用的 API 版本
  令 Provider 即使通過純 HTTP 測試，仍維持為 no-op。修復後的鎖定檔
  產生時不再出現先前的 Peer 相依性解析警告，而實際 SDK
  現在會匯出本機擷取的要求
  及相依項目 Span，並共用同一個 Trace ID。/。
• <strong>基礎架構</strong>: 這些僅限本機執行的指令使用 Bicep 0.48.1 編譯了兩個主範本
  及其服務模組：

```bash
az bicep build --file examples/container-app/simple-flask-api/infra/main.bicep --stdout
az bicep build --file examples/container-app/microservices/infra/main.bicep --stdout
```

編譯器發出警告 `BCP081` Registry API 2026-11-01 的 (型別尚未收錄於
該本機編譯器套件) ，並提示有較新版本的 Bicep；沒有更新任何全域工具。
。 `git diff --check -- examples/container-app` 通過。存放庫的
離線連結檢查工具驗證了三份已編輯的 README：15 個本機連結，零個
失敗 (由於主機缺少 Markdown，因此在一次性容器中執行).
。沒有進行任何 Azure 資源
操作、雲端部署、映像發佈或即時遙測驗證。這些範例的佈建
、部署和 Azure RBAC 傳播/仍屬不同的整合檢查。
。

## 清理

在範例目錄中執行：

```bash
azd down
```

檢視刪除提示，並確認專用資源群組已移除。
未經額外設計和測試，請勿將這些範例用作生產環境基準。

[範例索引](../README.md) · [課程首頁](../../README.md) ·
[Container Apps 文件](https://learn.microsoft.com/azure/container-apps/) ·
[回報問題](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->