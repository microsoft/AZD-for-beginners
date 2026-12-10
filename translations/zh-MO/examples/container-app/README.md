# 使用 AZD 部署 Container App 的範例

此目錄包含兩個學習範例，提供原始碼、Dockerfile、
Bicep 基礎架構，以及 `azure.yaml`。兩者均未針對生產環境進行安全加固。

## 選擇範例

| 範例 | 實作內容 | 先決條件 |
|---|---|---|
| [簡單 Flask API](../../../../examples/container-app/simple-flask-api) | 單一 Python CRUD API、記憶體內項目、健康探查、HTTP 擴縮 | 基本命令列介面及 HTTP 知識 |
| [雙服務微服務](../../../../examples/container-app/microservices) | Node.js 閘道、僅供內部使用的唯讀 Python 產品服務、遙測及擴縮 | 請先完成單一服務範例 |

包括設定和驗證，需時 30–60 分鐘。Azure 佈建時間因情況而異。

## 先決條件

- [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) 供驗證命令使用
- Docker，且其背景服務正在執行，以便建置這些容器映像
- 具備建立資源權限且區域配額充足的 Azure 訂用帳戶
- Shell 範例需使用 Bash，或使用相應的 PowerShell 命令

```bash
azd version
az version
docker info
azd auth login
az login
```

這兩項工具的登入工作階段各自獨立。請使用目前的穩定版 azd；截至審查時，
已發佈的最新版本為 1.37.2。較舊的最低版本聲明並不代表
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

預期結果：HTTP 200，並傳回 `"status": "healthy"`。請依照範例 README 建立、
讀取、更新及刪除項目，並檢視日誌。

```mermaid
flowchart LR
    Code[Source + Dockerfile] --> Build[azd builds and publishes image]
    Bicep[Bicep infrastructure] --> Azure[Registry + Container Apps environment]
    Build --> Deploy[Service Bicep deploys image, ingress and probes]
    Azure --> Deploy
    Deploy --> Verify[Test endpoint + inspect logs]
```

初始佈建會使用連接埠 80 上的公開 hello-world 映像。服務專屬的
Bicep 參數檔案可讓 `azd deploy` 以建置的應用程式映像取代它
並設定正確的應用程式連接埠/探查 (Flask 使用 8000/產品服務使用 8000，閘道使用 8080).
請將這些檔案與其 `azure.yaml` `module` 設定一併保留。

## 設定：哪些內容會變更哪些項目

`azure.yaml` 用來選取原始碼目錄、語言、主機及部署模組。
容器 CPU/記憶體、輸入流量、探查、副本數目及擴縮規則皆定義於
在 **Bicep**, 而非任意的 `resources`, `scale`或 `regions` 服務屬性。

`azd env set SOME_VALUE ...` 會在本機儲存值。只有參數、環境對應或掛勾明確使用該值時，才會變更已部署的
資源。只有參數、環境對應或掛勾明確使用該值時，才會變更已部署的
值。這些範例不會使用 `MAX_REPLICAS`, `SCALE_TO_ZERO_TIMEOUT`,
`CONTAINER_APP_REPLICA_TYPE`，也不會使用 azd 環境值中的自訂金絲雀設定。
編輯相關的 Bicep 檔案，然後執行 `azd up` 以重新佈建及部署。

請勿將應用程式原始碼放在 `infra/`. `project` 必須指向包含 Dockerfile 和相依性資訊清單的原始碼
目錄。

## 監視與成本

- `azd monitor --logs` 會開啟入口網站檢視畫面；並非終端機日誌串流。
  請使用 `az containerapp logs show --follow` 並填入實際資源名稱。
- 簡單 API 會寫入 stdout 日誌，並透過 Container Apps/Log Analytics 收集。
  其佈建的 Application Insights 資源不會自動進行檢測。
- 微服務閘道使用 Node.js Application Insights SDK；Python
  服務會匯出應用程式日誌追蹤。完整的 Python 請求/相依性追蹤
  並未設定。
- 縮至零可減少計算費用，但容器登錄及日誌擷取/儲存
  仍可能產生費用。微服務的預設設定會讓副本持續執行。
  請使用
  [Azure 價格計算機](https://azure.microsoft.com/pricing/calculator/).

## 進階模式 — 範例未包含的實作

以下是設計方向，並非額外的本機專案或可直接複製執行的程式碼片段：

- **持續性資料與驗證:** 取代記憶體內儲存區，並加入
  Microsoft Entra ID 驗證/及授權機制，再用於生產環境。
- **藍綠部署/金絲雀部署:** 使用 Container Apps 多修訂版本模式、修訂版本
  標籤、流量權重、健康狀態驗證及復原程序。
  這些範例中沒有 `deploymentStrategy: canary` azd 設定。
  請參閱 [修訂版本管理](https://learn.microsoft.com/azure/container-apps/revisions).
- **多區域:** 在 Bicep 中建立個別環境及應用程式，並設計
  全域路由及資料一致性。服務 `regions` 清單並非 azd
  部署機制。
- **佇列背景工作者:** 加入背景工作者原始碼、相依性、佇列資源、具備資料平面角色的受控
  識別，以及經驗證的擴縮規則。請勿複製
  空白的 `src/worker` 路徑，並期待它成為可執行專案。
- **Dapr:** 佈建元件、設定 sidecar、安裝相符的 SDK，
  並實作狀態及/pub-sub 錯誤處理。
- **秘密:** 盡可能使用受控識別及角色指派。僅僅
  建立 Key Vault，並不會授予應用程式存取權或載入秘密。

## 清理

在範例目錄中執行：

```bash
azd down
```

檢查刪除提示，並確認已移除專用資源群組。
未經額外設計及測試，請勿將這些範例作為生產環境基準。

[範例索引](../README.md) · [課程首頁](../../README.md) ·
[Container Apps 文件](https://learn.microsoft.com/azure/container-apps/) ·
[回報問題](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->