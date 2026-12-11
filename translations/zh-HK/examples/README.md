# 範例 — 英文原始碼及 Azure 範例

這些是學習範例，並非經生產環境認證的應用程式。執行命令前，請先閱讀每個
範例的先決條件、限制、費用及清理指示。
必須在你的訂用帳戶中檢查 Azure 的可用性及配額。

- [課程首頁](../README.md)
- [安裝](../docs/chapter-01-foundation/installation.md)
- [疑難排解](../docs/chapter-07-troubleshooting/common-issues.md)

## 本機實際包含的內容

共有 <strong>四個應用程式範例</strong> 及 <strong>一個基礎結構骨架</strong>:

| 範例 | 本機實作 | 學習重點 | 程度 |
|---|---|---|---|
| [簡易 Flask API](../../../examples/container-app/simple-flask-api) | Flask CRUD API、Dockerfile、Bicep， `azure.yaml` | 容器部署、探測、記錄 | 初級 |
| [雙服務微服務](../../../examples/container-app/microservices) | Node.js 閘道及唯讀 Python 產品服務、Dockerfile、Bicep， `azure.yaml` | 內部 HTTPS 通訊、獨立擴展 | 中級 |
| [資料庫應用程式](../../../examples/database-app) | Flask 唯讀 API、Azure SQL、App Service、Bicep， `azure.yaml` | SQL 連線、初始化、記錄 | 中級 |
| [Azure OpenAI 聊天](../../../examples/azure-openai-chat) | 本機 Python CLI、Azure OpenAI 和 Key Vault Bicep；僅包含基礎結構 `azure.yaml` | 模型佈建、聊天記錄、Token 估算 | 中級 |
| [零售業基礎結構](../../../examples/retail-multiagent-arm-template) | ARM 範本、參數、Bash 部署指令碼； **僅包含 hello-world 容器** | 為未來多代理程式應用程式準備的基礎結構 | 高級 |

這個 [零售業情境](retail-scenario.md) 是一份 <strong>架構藍圖</strong>, 而非
完整的多代理程式實作。不包含零售業代理程式程式碼、聊天前端、路由器
API、搜尋資料管道、評估 CLI、自動容錯移轉或生產環境加固。這些項目
必須另外設計、建置及測試。

這份 [微服務概覽](microservices/README.md) 指向可執行的
雙服務範例；它並非另一個部署目錄。

## 建議學習路徑

1. 部署 Flask API，並確認 `/health` 及 CRUD 操作。
2. 部署資料庫應用程式，並確認已預先填入的五項產品。
3. 部署雙服務範例，並確認閘道至產品服務的請求。
4. 佈建聊天所需資源，並在 <strong>本機</strong>.
5. 完成可運作的範例後，再研習零售業藍圖。

每個應用程式範例連同先決條件及驗證，約需 30–60 分鐘。零售業實作是
另一個開發專案，並非 30 分鐘工作坊。閱讀其架構約需 2–3 小時；實作
及達到生產環境就緒狀態，所需時間可能遠超指南中
所舉例的
80–120 小時開發時間。

## 快速入門

在存放庫根目錄執行以下命令，以執行第一個容器範例：

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

預期結果：HTTP 200，且 JSON 包含 `"status": "healthy"`.
你需要先啟動 Docker，才能在本機建置容器。

如要使用聊天功能，請按照 [聊天 README](azure-openai-chat/README.md)的指示：使用
`azd provision`，從 Key Vault 將 API 金鑰載入目前的 shell，安裝
`src/requirements.txt`，然後執行 `python src/chat.py`。此處並沒有代管的聊天服務。

如要使用零售業範例，請參閱 [ARM 指南](retail-multiagent-arm-template/README.md).
其中沒有 `azure.yaml` ，而且 <strong>不會</strong> 透過以下方式部署或移除： `azd up`/`azd down`.

## 費用及限制

- 所有部署都會建立需要付費的 Azure 資源。縮減至零僅適用於
  應用程式運算資源；並不會免除登錄、資料庫、儲存體、搜尋或記錄的費用。
- 實際價格視乎區域、貨幣、流量、模型/SKU 及保留期而定。
  部署前請使用 [Azure 價格計算機](https://azure.microsoft.com/pricing/calculator/)
  估算費用，並在 Azure Cost Management 中設定預算。
- Flask CRUD 資料儲存在記憶體中，預設僅限一個工作者及最多一個複本。
  重新啟動或縮減至零時，資料便會消失。這並非持久性儲存體。
- 產品微服務只提供 GET 端點。不包含訂單服務、使用者
  服務、資料庫、Service Bus、C## 或 Go 實作。
- Application Insights 資源不會自動為每個應用程式加入檢測。
  請參閱各範例，了解實際輸出的遙測資料。
- 範例並未實作應用程式驗證。投入生產環境前，請加入身分識別、授權、
  持久性儲存體、網絡控制、測試及營運程序。

## 外部 Azure Samples — 需另外複製

這些連結指向獨立存放庫， <strong>並非本機範例</strong>.
其維護者負責設定指示、實作、相依項目及費用。

| 範例 | 重點 |
|---|---|
| [Node.js + MongoDB 待辦事項](https://github.com/Azure-Samples/todo-nodejs-mongo) | 採用資料庫的 Node.js 應用程式 |
| [C# + SQL 待辦事項](https://github.com/Azure-Samples/todo-csharp-sql) | C# 及 Azure SQL |
| [Static Web Apps + Functions](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) | 採用 C# Functions 和 SQL 的靜態前端 |
| [Python Functions + MongoDB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) | Python 無伺服器應用程式 |
| [Container Apps 商店 API](https://github.com/Azure-Samples/container-apps-store-api-microservice) | 容器化商店後端 |
| [AI 聊天快速入門](https://github.com/Azure-Samples/get-started-with-ai-chat) | AI 聊天應用程式 |
| [AI 代理程式快速入門](https://github.com/Azure-Samples/get-started-with-ai-agents) | 代理程式應用程式 |
| [搜尋 + OpenAI 示範](https://github.com/Azure-Samples/azure-search-openai-demo) | 結合搜尋及引文的 RAG |
| [Contoso Chat](https://github.com/Azure-Samples/contoso-chat) | 對話式 AI 範例 |
| [Container Apps 上的 Java](https://github.com/Azure-Samples/java-on-aca) | Java 微服務 |

到以下位置探索更多專案： [AZD 範本庫](https://azure.github.io/awesome-azd/).
未確認其最新 README 前， `azd` 請勿假設外部專案支援

## 存放庫結構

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

這份索引未承諾提供共用的 `configurations/`, `scripts/`或測試目錄，
實際檔案及可選擴充構想會在各指南中列明。

## 清理

對於四個 AZD 範例，請在所選範例目錄中執行以下 <strong>命令</strong>:

```bash
azd down
```

請檢查刪除提示。如要清理零售業範例，請按照其 ARM 指南中的指示，僅刪除
你建立的專用資源群組。清理後請檢查 Azure Cost Management；帳單資料可能會稍後才顯示。
。

## 貢獻

每個應用程式範例均須附上原始碼、基礎結構、部署設定、可執行的設定及
驗證步驟、限制和清理指示。請明確標示僅包含架構的內容及未完成的程式碼片段。
。
未經部署、功能及營運測試，不要聲稱已達生產環境就緒狀態。

[常見問題](../resources/faq.md) · [學習指南](../resources/study-guide.md) ·
[回報問題](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->