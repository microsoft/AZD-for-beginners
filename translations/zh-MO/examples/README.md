# 範例 — 英文原文及 Azure Samples

這些是學習範例，並非經生產環境認證的應用程式。請在
執行指令前，閱讀每個範例的先決條件、限制、費用及清理指示。
必須在你的訂閱中檢查 Azure 的可用性及配額。

- [課程首頁](../README.md)
- [安裝](../docs/chapter-01-foundation/installation.md)
- [疑難排解](../docs/chapter-07-troubleshooting/common-issues.md)

## 本機實際包含的內容

共有 <strong>四個應用程式範例</strong> 及 <strong>一個基礎設施框架</strong>:

| 範例 | 本機實作 | 學習重點 | 程度 |
|---|---|---|---|
| [簡單 Flask API](../../../examples/container-app/simple-flask-api) | Flask CRUD API、Dockerfile、Bicep、 `azure.yaml` | 容器部署、探針、日誌 | 初級 |
| [雙服務微服務](../../../examples/container-app/microservices) | Node.js 閘道及唯讀 Python 產品服務、Dockerfile、Bicep、 `azure.yaml` | 內部 HTTPS 通訊、獨立擴展 | 中級 |
| [資料庫應用程式](../../../examples/database-app) | Flask 讀取 API、Azure SQL、App Service、Bicep、 `azure.yaml` | SQL 連線、初始化、日誌 | 中級 |
| [Azure OpenAI 聊天](../../../examples/azure-openai-chat) | 本機 Python CLI、Azure OpenAI 及 Key Vault Bicep，僅含基礎設施 `azure.yaml` | 模型佈建、聊天記錄、Token 估算 | 中級 |
| [零售基礎設施](../../../examples/retail-multiagent-arm-template) | ARM 範本、參數、Bash 部署指令碼； **僅含 hello-world 容器** | 供日後多代理應用程式使用的基礎設施 | 進階 |

此 [零售情境](retail-scenario.md) 是一個 <strong>架構藍圖</strong>, 而非
完整的多代理實作。它不包含零售代理程式碼、聊天前端、路由器
API、搜尋資料管線、評估 CLI、自動故障轉移或生產環境
強化措施。這些都必須另外設計、建置及測試。

此 [微服務概覽](microservices/README.md) 指向可執行的
雙服務範例；它不是另一個部署目錄。

## 建議學習路徑

1. 部署 Flask API，並驗證 `/health` 及 CRUD 操作。
2. 部署資料庫應用程式，並驗證其五項預先載入的產品。
3. 部署雙服務範例，並驗證從閘道發往產品服務的請求。
4. 佈建聊天資源，並執行互動式 CLI， <strong>在本機執行</strong>.
5. 完成可運作的範例後，再研究零售藍圖。

每個應用程式範例連同先決條件及驗證，約需
30–60 分鐘。零售實作是一個獨立的開發專案，而非
30 分鐘的工作坊。閱讀其架構約需 2–3 小時；實作
及達到生產就緒狀態所需的時間，可能遠超指南中作示例的
80–120 小時開發時間。

## 快速開始

從儲存庫根目錄開始，針對第一個容器範例：

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

預期結果：HTTP 200 及包含以下內容的 JSON： `"status": "healthy"`.
本機容器建置需要 Docker 正在運行。

對於聊天範例，請依照 [聊天 README](azure-openai-chat/README.md)：使用
`azd provision`，將 API 金鑰從 Key Vault 載入目前的命令列環境，安裝
`src/requirements.txt`，然後執行 `python src/chat.py`。此範例沒有託管的聊天服務。

對於零售範例，請使用 [ARM 指南](retail-multiagent-arm-template/README.md).
它沒有 `azure.yaml` ，而且 <strong>不會</strong> 透過以下指令部署或移除： `azd up`/`azd down`.

## 費用及限制

- 所有部署都會建立需收費的 Azure 資源。縮減至零僅適用於
  應用程式運算資源；這不會免除登錄服務、資料庫、儲存、搜尋或日誌的費用。
- 實際價格取決於區域、貨幣、流量、模型/SKU 及保留期限。
  部署前請使用 [Azure 價格計算機](https://azure.microsoft.com/pricing/calculator/)
  ，並在 Azure Cost Management 中設定預算。
- Flask CRUD 資料存放在記憶體中，預設僅限一個工作程序及最多一個
  複本。重新啟動或縮減至零時，資料便會消失。這並非持久儲存。
- 產品微服務只提供 GET 端點。不包含訂單服務、使用者
  服務、資料庫、Service Bus、C#或 Go 實作。
- Application Insights 資源不會自動為每個應用程式加入監測功能。
  請查閱各範例，了解實際產生的遙測資料。
- 範例並未實作應用程式驗證。投入生產前，請加入身分識別、授權、
  持久儲存、網絡控制、測試及營運程序。

## 外部 Azure Samples — 需另行複製

這些連結指向獨立儲存庫， <strong>並非本機範例</strong>.
其維護者負責設定指示、實作、依賴項及費用。

| 範例 | 重點 |
|---|---|
| [Node.js + MongoDB 待辦事項](https://github.com/Azure-Samples/todo-nodejs-mongo) | 使用資料庫的 Node.js 應用程式 |
| [C# + SQL 待辦事項](https://github.com/Azure-Samples/todo-csharp-sql) | C# 及 Azure SQL |
| [Static Web Apps + Functions](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) | 使用 C# Functions 及 SQL 的靜態前端 |
| [Python Functions + MongoDB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) | Python 無伺服器應用程式 |
| [Container Apps 商店 API](https://github.com/Azure-Samples/container-apps-store-api-microservice) | 容器化商店後端 |
| [AI 聊天快速入門](https://github.com/Azure-Samples/get-started-with-ai-chat) | AI 聊天應用程式 |
| [AI 代理快速入門](https://github.com/Azure-Samples/get-started-with-ai-agents) | 代理應用程式 |
| [Search + OpenAI 示範](https://github.com/Azure-Samples/azure-search-openai-demo) | 結合搜尋及引用的 RAG |
| [Contoso Chat](https://github.com/Azure-Samples/contoso-chat) | 對話式 AI 範例 |
| [Container Apps 上的 Java](https://github.com/Azure-Samples/java-on-aca) | Java 微服務 |

在以下位置探索更多專案： [AZD 範本庫](https://azure.github.io/awesome-azd/).
在查看外部專案目前的 README 前， `azd` 不要假設它支援上述功能。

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

本索引並不保證設有共用的 `configurations/`, `scripts/`或測試目錄。
每份指南都列明了實際檔案及可選的擴充構想。

## 清理

對於四個 AZD 範例，請在 <strong>所選範例目錄中執行以下指令</strong>:

```bash
azd down
```

請檢視刪除確認提示。對於零售範例，請依照其 ARM 指南中的指示，
只刪除你建立的專用資源群組。清理後請檢查 Azure Cost Management；
帳單資料可能會稍後才出現。

## 參與貢獻

每個應用程式範例都應包含原始碼、基礎設施、部署設定、可實際執行的設定及
驗證步驟、限制及清理指示。
請明確標示純架構內容及未完成的程式碼片段。
未經部署、功能及營運測試前，請勿聲稱已可投入生產。

[常見問題](../resources/faq.md) · [學習指南](../resources/study-guide.md) ·
[回報問題](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->