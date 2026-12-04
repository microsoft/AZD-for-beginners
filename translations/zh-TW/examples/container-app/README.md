# 使用 AZD 的容器應用程式部署範例

此目錄包含兩個帶有原始碼、Dockerfiles、  
Bicep 基礎架構以及 `azure.yaml` 的學習範例。兩者皆非生產硬化。  

## 選擇一個範例  

| 範例 | 已實作內容 | 前置條件 |  
|---|---|---|  
| [簡易 Flask API](../../../../examples/container-app/simple-flask-api) | 單一 Python CRUD API，記憶體項目，健康檢查，HTTP 縮放 | 基本 CLI 和 HTTP 知識 |  
| [雙服務微服務](../../../../examples/container-app/microservices) | Node.js 閘道，內部唯讀 Python 產品服務，遙測與縮放 | 請先完成單服務範例 |  

預留 30–60 分鐘，包括設定與驗證。Azure 佈建時間會有差異。  

## 前置條件  

- [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) 用於驗證命令
- 運行中 daemon 的 Docker，用於構建這些容器映像
- 具有資源創建權限和充足區域配額的 Azure 訂閱
- 用於 shell 範例的 Bash，或等效的 PowerShell 命令

```bash
azd version
az version
docker info
azd auth login
az login
```

這兩個工具具有獨立的登入會話。請使用穩定版的 azd；審查本文時發布的
版本為 1.37.2。較舊的最低版本說明並不保證相容性。


## 快速開始

從存放庫根目錄開始：

```bash
cd examples/container-app/simple-flask-api
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

預期：HTTP 200 且包含 `"status": "healthy"`。請依照範例 README 建立、
讀取、更新與刪除項目，以及檢視日誌。

```mermaid
flowchart LR
    Code[Source + Dockerfile] --> Build[azd builds and publishes image]
    Bicep[Bicep infrastructure] --> Azure[Registry + Container Apps environment]
    Build --> Deploy[Service Bicep deploys image, ingress and probes]
    Azure --> Deploy
    Deploy --> Verify[Test endpoint + inspect logs]
```

初始佈署使用位於 80 埠的公開 hello-world 映像檔。服務專屬
Bicep 參數檔讓 `azd deploy` 用已建置的應用程式映像來取代它
以及正確的應用埠/偵測（Flask/產品為 8000，閘道為 8080）。
將這些檔案保持其 `azure.yaml` `module` 設定。

## 配置：什麼會改變什麼

`azure.yaml` 選擇來源目錄、語言、主機和部署模組。
容器 CPU/記憶體、入口、偵測、副本數量和縮放規則是被定義的
在 **Bicep** 中，不是任意的 `resources`、`scale` 或 `regions` 服務屬性。

`azd env set SOME_VALUE ...` 在本地儲存一個值。它只會更改已部署的
當參數、環境映射或掛鉤明確消耗該
值時的資源。這些範例不會消耗 `MAX_REPLICAS`、`SCALE_TO_ZERO_TIMEOUT`，
`CONTAINER_APP_REPLICA_TYPE`，或來自 azd 環境值的自訂金絲雀設定。
編輯相關的 Bicep，然後執行 `azd up` 以重新配置和部署。

不要將應用程式原始碼放在 `infra/` 下。`project` 必須指向包含 Dockerfile 和依賴清單的原始碼目錄。


## 監控與成本

- `azd monitor --logs` 打開一個入口檢視；它不是終端機日誌串流。
  使用帶有實際資源名稱的 `az containerapp logs show --follow`。
- 簡易 API 寫入透過 Container Apps/Log Analytics 收集的 stdout 日誌。
  它所配置的 Application Insights 資源不會自動進行監測。
- 微服務閘道使用 Node.js Application Insights SDK；Python
  服務匯出應用程式日誌追蹤。未設定完整的 Python 請求/相依性追蹤。

- 零規模擴展可以降低運算費用，但登錄和日誌擷取/儲存
  仍可能會產生費用。微服務的預設設定會保持副本執行。
  請在
  [Azure 價格計算器](https://azure.microsoft.com/pricing/calculator/) 估算您的區域和用量。

## 進階模式 — 未包含的實作

這些是設計方向，而非額外的本地專案或可複製執行的程式碼片段：

- **持久化資料和身份驗證：** 在正式環境前取代記憶體內存儲並加入
  Microsoft Entra ID 身份驗證/授權。
- **藍綠部署／金絲雀發佈：** 使用 Container Apps 的多版本模式、版本
  標籤、流量權重、健康檢查及回滾程序。
  這些範例中沒有 `deploymentStrategy: canary` azd 設定。
  請參見 [版本管理](https://learn.microsoft.com/azure/container-apps/revisions)。
- **多區域：** 在 Bicep 中建立獨立環境和應用，並設計
  全球路由及資料一致性。服務 `regions` 清單不是 azd
  部署機制。
- **佇列工作者：** 新增工作者來源、相依性、佇列資源、具有資料平面角色的託管
  身份，以及經身份驗證的擴展規則。不要複製
  空的 `src/worker` 路徑並期望得到可執行的專案。
- **Dapr：** 佈建元件、設定 sidecar、安裝相容 SDK，
  並實作狀態/發布-訂閱錯誤處理。
- **機密管理：** 盡可能使用託管身份和角色指派。僅
  建立金鑰保管庫並不授予應用程式存取權或載入機密。

## 清理

從範例目錄開始：

```bash
azd down
```

請檢查刪除提示並確認專用資源群組已移除。
不要在未經額外設計和測試的情況下，將這些範例用作正式生產基準。

[範例索引](../README.md) · [課程首頁](../../README.md) ·
[Container Apps 文件](https://learn.microsoft.com/azure/container-apps/) ·
[回報問題](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->