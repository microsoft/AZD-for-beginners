# 使用 AZD 的 Container App 部署範例

此目錄包含兩個學習範例，附有原始碼、Dockerfile、
Bicep 基礎結構，以及 `azure.yaml`。兩者都未針對正式環境作強化。

## 選擇範例

| 範例 | 已實作內容 | 先決條件 |
|---|---|---|
| [簡易 Flask API](../../../../examples/container-app/simple-flask-api) | 單一 Python CRUD API、記憶體內項目、健康狀態探測、HTTP 自動調整 | 基本 CLI 和 HTTP 知識 |
| [兩服務微服務](../../../../examples/container-app/microservices) | Node.js 閘道、內部唯讀 Python 產品服務、遙測和自動調整 | 先完成單一服務範例 |

設定和驗證需預留 30–60 分鐘。Azure 資源佈建時間因情況而異。

## 先決條件

- [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) 用於驗證命令
- Docker，並確保其 daemon 正在執行，以建置這些容器映像
- 具有建立資源權限及足夠區域配額的 Azure 訂用帳戶
- 用於 shell 範例的 Bash，或對等的 PowerShell 命令

```bash
azd version
az version
docker info
azd auth login
az login
```

這兩個工具有各自獨立的登入工作階段。請使用目前穩定版 azd；截至審閱時，目前
發佈版本為 1.37.2。較舊的最低版本說法並非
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

預期結果：HTTP 200，並包含 `"status": "healthy"`。請按照範例 README 建立、
讀取、更新及刪除項目，並檢視記錄。

```mermaid
flowchart LR
    Code[Source + Dockerfile] --> Build[azd builds and publishes image]
    Bicep[Bicep infrastructure] --> Azure[Registry + Container Apps environment]
    Build --> Deploy[Service Bicep deploys image, ingress and probes]
    Azure --> Deploy
    Deploy --> Verify[Test endpoint + inspect logs]
```

初始佈建會使用連接埠 80 上的公開 hello-world 映像。服務專用的
Bicep 參數檔可讓 `azd deploy` 將其替換為已建置的應用程式映像
及正確的應用程式連接埠/探測 (8000 適用於 Flask/產品服務，閘道則使用 8080).
請將這些檔案與其 `azure.yaml` `module` 設定一同保留。

## 設定：哪些內容會影響哪些項目

`azure.yaml` 會選取原始碼目錄、語言、主機和部署模組。
容器 CPU/記憶體、輸入流量、探測、複本數和自動調整規則定義於
定義於 **Bicep**, 而非任意的 `resources`, `scale`，或 `regions` 服務屬性。

`azd env set SOME_VALUE ...` 會在本機儲存值。只有在參數、環境對應或 hook 明確使用該
值時，它才會變更已部署的
資源。這些範例不會使用 `MAX_REPLICAS`, `SCALE_TO_ZERO_TIMEOUT`,
`CONTAINER_APP_REPLICA_TYPE`，亦不會使用 azd 環境值中的自訂 Canary 設定。
編輯相關的 Bicep，然後執行 `azd up` 以重新佈建和部署。

請勿將應用程式原始碼放在 `infra/`. `project` 必須指向包含 Dockerfile 和相依項目資訊清單的原始碼
目錄。

## 監視和成本

- `azd monitor --logs` 會開啟入口網站檢視；它不是終端機記錄串流。
  使用 `az containerapp logs show --follow` 並填入實際資源名稱。
- 簡易 API 會寫入 stdout 記錄，並透過 Container Apps/Log Analytics 收集。
  其佈建的 Application Insights 資源不會自動進行檢測。
- 微服務閘道使用 Node.js Application Insights SDK；Python
  服務會匯出應用程式記錄追蹤。完整的 Python 要求/相依性追蹤
  未有設定。
- 自動縮減至零個複本可降低運算費用，但容器登錄和記錄擷取/儲存空間
  仍可能產生費用。微服務的預設設定會讓複本持續執行。
  請使用
  [Azure 定價計算機](https://azure.microsoft.com/pricing/calculator/).

## 進階模式 — 不包括的實作

這些是設計方向，並非額外的本機專案或可直接複製執行的程式碼片段：

- **持續性資料和驗證:** 取代記憶體內儲存區，並加入
  Microsoft Entra ID 驗證/和授權，然後才投入正式環境。
- **藍綠部署/Canary 部署:** 使用 Container Apps 多修訂版本模式、修訂版本
  標籤、流量權重、健康狀態驗證及復原程序。
  這些範例沒有 `deploymentStrategy: canary` azd 設定。
  請參閱 [修訂版本管理](https://learn.microsoft.com/azure/container-apps/revisions).
- **多區域:** 在 Bicep 中建立獨立環境和應用程式，並設計
  全域路由和資料一致性。服務 `regions` 清單並非 azd
  部署機制。
- **佇列背景工作角色:** 加入背景工作角色原始碼、相依項目、佇列資源，以及具備資料平面角色的受控
  身分識別，並設定已驗證的自動調整規則。請勿複製
  空白的 `src/worker` 路徑並期望取得可執行的專案。
- **Dapr:** 佈建元件、設定 sidecar、安裝相符的 SDK，
  並實作狀態/發佈／訂閱錯誤處理。
- **秘密:** 盡可能使用受控識別和角色指派。單純
  建立 Key Vault 並不會授予應用程式存取權或載入秘密。

## 清理

在範例目錄中執行：

```bash
azd down
```

檢查刪除提示，並確認專用資源群組已移除。
未經額外設計和測試，請勿將這些範例用作正式環境基準。

[範例索引](../README.md) · [課程首頁](../../README.md) ·
[Container Apps 文件](https://learn.microsoft.com/azure/container-apps/) ·
[回報問題](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->