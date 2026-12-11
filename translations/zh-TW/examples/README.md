# 範例 — 英文原始內容與 Azure Samples

這些是學習範例，並非經過正式環境認證的應用程式。執行
命令前，請閱讀各範例的先決條件、限制、費用及清理說明。
請確認您的訂用帳戶中 Azure 服務的可用性與配額。

- [課程首頁](../README.md)
- [安裝](../docs/chapter-01-foundation/installation.md)
- [疑難排解](../docs/chapter-07-troubleshooting/common-issues.md)

## 本機實際提供的內容

共有 <strong>四個應用程式範例</strong> 和 <strong>一個基礎架構框架</strong>:

| 範例 | 本機實作 | 學習重點 | 難度 |
|---|---|---|---|
| [簡易 Flask API](../../../examples/container-app/simple-flask-api) | Flask CRUD API、Dockerfile、Bicep、 `azure.yaml` | 容器部署、探查、記錄 | 初級 |
| [雙服務微服務](../../../examples/container-app/microservices) | Node.js 閘道與唯讀 Python 產品服務、Dockerfile、Bicep、 `azure.yaml` | 內部 HTTPS 通訊、獨立調整規模 | 中級 |
| [資料庫應用程式](../../../examples/database-app) | Flask 讀取 API、Azure SQL、App Service、Bicep、 `azure.yaml` | SQL 連線、初始化、記錄 | 中級 |
| [Azure OpenAI 聊天](../../../examples/azure-openai-chat) | 本機 Python CLI、Azure OpenAI 和 Key Vault Bicep，僅含基礎架構 `azure.yaml` | 模型佈建、聊天記錄、Token 估算 | 中級 |
| [零售基礎架構](../../../examples/retail-multiagent-arm-template) | ARM 範本、參數、Bash 部署指令碼； **僅含 hello-world 容器** | 供未來多代理人應用程式使用的基礎架構 | 進階 |

此 [零售情境](retail-scenario.md) 是 <strong>架構藍圖</strong>, ，而非
完整的多代理人實作。不包含零售代理人程式碼、聊天前端、路由器
API、搜尋資料管線、評估 CLI、自動容錯移轉或正式環境
強化措施。這些項目必須另行設計、建置及測試。

此 [微服務概觀](microservices/README.md) 指向可執行的
雙服務範例；它不是另一個部署目錄。

## 建議學習路徑

1. 部署 Flask API 並驗證 `/health` 及 CRUD 操作。
2. 部署資料庫應用程式，並驗證其中預先填入的五項產品。
3. 部署雙服務範例，並驗證從閘道傳往產品服務的要求。
4. 佈建聊天資源並執行互動式 CLI， <strong>在本機</strong>.
5. 完成可運作的範例後，再研究零售藍圖。

每個應用程式範例約需 30–60 分鐘，包含先決作業與
驗證。零售實作是獨立的開發專案，並非
30 分鐘的工作坊。閱讀其架構約需 2–3 小時；實作
及達到正式環境所需的準備程度，可能遠超過指南中作為示例的
80–120 小時開發時間。

## 快速入門

針對第一個容器範例，從儲存庫根目錄執行：

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

預期結果：HTTP 200，以及包含下列內容的 JSON： `"status": "healthy"`.
本機容器建置需要 Docker 處於執行狀態。

聊天功能請依照 [聊天 README](azure-openai-chat/README.md)：使用
`azd provision`，將 API 金鑰從 Key Vault 載入目前的 shell，安裝
`src/requirements.txt`，然後執行 `python src/chat.py`。沒有託管的聊天服務。

零售範例請使用 [ARM 指南](retail-multiagent-arm-template/README.md).
它沒有 `azure.yaml` ，且 <strong>不會</strong> 由下列命令部署或移除： `azd up`/`azd down`.

## 費用與限制

- 所有部署都會建立計費的 Azure 資源。縮減至零僅適用於
  應用程式運算，不會消除登錄、資料庫、儲存體、搜尋或記錄費用。
- 實際價格取決於區域、貨幣、流量、模型/SKU 及保留期間。
  部署前請使用 [Azure 定價計算機](https://azure.microsoft.com/pricing/calculator/)
  ，並在 Azure Cost Management 中設定預算。
- Flask CRUD 資料存放於記憶體中，預設限用一個背景工作處理程序及
  最多一個複本。重新啟動或縮減至零時，資料就會消失。這不是持久性儲存體。
- 產品微服務僅公開 GET 端點。不包含訂單服務、使用者
  服務、資料庫、Service Bus、C#或 Go 實作。
- Application Insights 資源不會自動為每個應用程式加入檢測。
  請查閱各範例，瞭解實際產生的遙測資料。
- 範例未實作應用程式驗證。投入正式環境前，請加入身分識別、授權、
  持久性儲存體、網路控制、測試及維運程序。

## 外部 Azure Samples — 請另行複製

這些連結指向獨立儲存庫， <strong>並非本機範例</strong>.
其維護者負責設定說明、實作、相依項目及費用。

| 範例 | 重點 |
|---|---|
| [Node.js + MongoDB 待辦事項](https://github.com/Azure-Samples/todo-nodejs-mongo) | 使用資料庫的 Node.js 應用程式 |
| [C# + SQL 待辦事項](https://github.com/Azure-Samples/todo-csharp-sql) | C# 與 Azure SQL |
| [Static Web Apps + Functions](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) | 搭配 C# Functions 和 SQL 的靜態前端 |
| [Python Functions + MongoDB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) | Python 無伺服器應用程式 |
| [Container Apps 商店 API](https://github.com/Azure-Samples/container-apps-store-api-microservice) | 容器化商店後端 |
| [AI 聊天快速入門](https://github.com/Azure-Samples/get-started-with-ai-chat) | AI 聊天應用程式 |
| [AI 代理人快速入門](https://github.com/Azure-Samples/get-started-with-ai-agents) | 代理人應用程式 |
| [Search + OpenAI 示範](https://github.com/Azure-Samples/azure-search-openai-demo) | 使用搜尋與引用來源的 RAG |
| [Contoso Chat](https://github.com/Azure-Samples/contoso-chat) | 對話式 AI 範例 |
| [Container Apps 上的 Java](https://github.com/Azure-Samples/java-on-aca) | Java 微服務 |

在下列位置探索更多專案： [AZD 範本庫](https://azure.github.io/awesome-azd/).
未查閱外部專案目前的 README 前，請勿假設其支援 `azd` 。

## 儲存庫結構

```text
examples/
├── azure-openai-chat/               # Local CLI + model infrastructure
├── container-app/
│   ├── simple-flask-api/            # Single Flask API
│   └── microservices/               # Gateway + read-only product service
├── database-app/                    # Flask + Azure SQL on App Service
├── microservices/README.md          # Navigation to the canonical example
├── retail-multiagent-arm-template/  # Infrastructure scaffold only
└── retail-scenario.md               # Architecture blueprint
```

本索引不保證提供共用的 `configurations/`, `scripts/`或測試目錄。
實際檔案與可選擴充構想均列於各指南中。

## 清理

針對四個 AZD 範例，請執行此命令， <strong>並從所選範例目錄執行</strong>:

```bash
azd down
```

請檢視刪除提示。零售範例請依照其 ARM 指南中的說明，僅刪除
您建立的專用資源群組。清理後請檢查 Azure Cost Management；
帳單資料可能稍後才會顯示。

## 貢獻

每個應用程式範例都應包含原始碼、基礎架構、部署設定、可操作的設定
與驗證步驟、限制及清理說明。
請明確標示僅含架構的材料及不完整的程式碼片段。
未經部署、功能及維運測試，請勿宣稱已準備好投入正式環境。

[常見問題](../resources/faq.md) · [學習指南](../resources/study-guide.md) ·
[回報問題](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->