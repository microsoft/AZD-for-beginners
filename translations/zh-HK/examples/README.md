# 範例 — 英文來源及 Azure 範例

這些是學習範例，並非經生產環境認證的應用程式。執行指令前，請先閱讀每個
範例的先決條件、限制、成本及清理指示。
請在你的訂用帳戶中確認 Azure 的可用性及配額。

- [課程首頁](../README.md)
- [安裝](../docs/chapter-01-foundation/installation.md)
- [疑難排解](../docs/chapter-07-troubleshooting/common-issues.md)

## 本機實際包含的內容

共有 <strong>四個應用程式範例</strong> 及 <strong>一個基礎架構範本</strong>:

| 範例 | 本機實作 | 學習重點 | 程度 |
|---|---|---|---|
| [簡易 Flask API](../../../examples/container-app/simple-flask-api) | Flask CRUD API、Dockerfile、Bicep、 `azure.yaml` | 容器部署、探測、記錄 | 初級 |
| [雙服務微服務](../../../examples/container-app/microservices) | Node.js 閘道及唯讀 Python 產品服務、Dockerfile、Bicep、 `azure.yaml` | 內部 HTTPS 通訊、獨立調整規模 | 中級 |
| [資料庫應用程式](../../../examples/database-app) | Flask 讀取 API、Azure SQL、App Service、Bicep、 `azure.yaml` | SQL 連線、初始化、記錄 | 中級 |
| [Azure OpenAI 聊天](../../../examples/azure-openai-chat) | 本機 Python CLI、免密碼 Foundry 帳戶/專案/模型 Bicep，僅限基礎架構 `azure.yaml` | Entra 驗證、v1 Responses、聊天記錄 | 中級 |
| [零售基礎架構](../../../examples/retail-multiagent-arm-template) | ARM 範本、參數、Bash 部署指令碼； **只有 hello-world 容器** | 為未來多代理程式應用程式準備的基礎架構 | 高級 |

這個 [零售情境](retail-scenario.md) 是一份 <strong>架構藍圖</strong>, 而非
完整的多代理程式實作。當中不包括零售代理程式程式碼、聊天前端、路由器
API、搜尋資料管道、評估 CLI、自動容錯移轉或生產環境
強化措施。這些都必須另行設計、建置及測試。

這份 [微服務概覽](microservices/README.md) 指向可執行的
雙服務範例；它並非另一個部署目錄。

## 已驗證的內容

這份 [2026 年 12 月 10 日驗證記錄](VALIDATION.md) 列出每個本機應用程式的具體檢查項目，使用 azd 1.40.2。
其中包括實際 HTTP 檢查、免密碼模型呼叫、SQL 持續性及受控識別檢查，以及
已實作的跨服務遙測。聊天應用程式仍是
呼叫 Azure 的本機 CLI，並非託管網頁應用程式。
零售範例有成功的庫存及嵌入推論證據，但

其完整多區域範本仍受阻，亦未提供可正常運作的代理程式應用程式。
完整的開發容器映像檔建置亦已通過，並記錄了預設 post-create 套件網絡的限制。
請將原始碼建置、映像檔建置、即時服務檢查，以及完整 Azure 部署
視為不同的結果。
建議學習路徑

## 部署 Flask API 並驗證

1. 及 CRUD 操作。 `/health` 部署資料庫應用程式，並驗證已植入的五項產品。
2. 部署雙服務範例，並驗證閘道至產品服務的要求。
3. 佈建聊天資源，並在本機執行互動式 CLI
4. 本機 **完成可運作的範例後，再研習零售藍圖。**.
5. 每個應用程式範例連同先決條件及驗證，預留約 30–60 分鐘。

零售實作是獨立的開發專案，並非
30 分鐘工作坊。閱讀其架構約需 2–3 小時；實作
及達到生產就緒狀態，所需時間可能遠超指南中列出的示例
80–120 小時開發時間。
快速入門

## 在存放庫根目錄中，執行以下指令以使用第一個容器範例：

預期結果：HTTP 200，並包含以下內容的 JSON

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

你需要啟動 Docker，才能在本機建置容器。 `"status": "healthy"`.
如要使用聊天功能，請按照

聊天 README [的指示：使用](azure-openai-chat/README.md)，載入非機密端點
`azd provision`部署輸出，使用/Azure CLI 登入，安裝
，然後執行 `src/requirements.txt`沒有託管聊天服務，也不需要擷取 API 金鑰。 `python src/chat.py`.
如要使用零售範例，請參閱

ARM 指南 [其中沒有](retail-multiagent-arm-template/README.md).
，而且不會透過 `azure.yaml` 進行 **部署或移除。** 成本與限制 `azd up`/`azd down`.

## 所有部署都會建立需付費的 Azure 資源。僅限計算資源可縮減至零；

- 這不會消除登錄、資料庫、儲存體、搜尋或記錄的成本。
  確切價格視乎區域、貨幣、流量、模型
- SKU 及保留期而定。/部署前請使用
  Azure 價格計算器 [並在 Azure 成本管理中設定預算。](https://azure.microsoft.com/pricing/calculator/)
  Flask CRUD 資料儲存在記憶體中，預設限制為一個背景工作及最多一個複本。
- 重新啟動或縮減至零時，資料便會消失。這不是持久儲存體。
  產品微服務只提供 GET 端點。不包括訂單服務、使用者
- 服務、資料庫、Service Bus、C
  或 Go 實作。#Application Insights 資源不會自動為每個應用程式檢測。
- 請參閱各範例，了解實際發出的遙測資料。
  範例不會實作應用程式驗證。投入生產環境前，請加入身分識別、授權、
- 持久儲存體、網絡控制、測試及營運程序。
  外部 Azure Samples — 請另外複製

## 這些連結指向獨立的存放庫，

並非本機範例 **其維護者負責安裝指示、實作、相依項目及成本。**.
範例

| 重點 | Node.js + MongoDB 待辦事項 |
|---|---|
| [採用資料庫的 Node.js 應用程式](https://github.com/Azure-Samples/todo-nodejs-mongo) | C |
| [+ SQL 待辦事項# C](https://github.com/Azure-Samples/todo-csharp-sql) | 及 Azure SQL# Static Web Apps + Functions |
| [採用 C 的靜態前端](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) | Functions 及 SQL# Python Functions + MongoDB |
| [Python 無伺服器應用程式](https://github.com/Azure-Samples/todo-python-mongo-swa-func) | Container Apps 商店 API |
| [容器化商店後端](https://github.com/Azure-Samples/container-apps-store-api-microservice) | AI 聊天快速入門 |
| [AI 聊天應用程式](https://github.com/Azure-Samples/get-started-with-ai-chat) | AI 代理程式快速入門 |
| [代理程式應用程式](https://github.com/Azure-Samples/get-started-with-ai-agents) | Search + OpenAI 示範 |
| [採用搜尋及引文的 RAG](https://github.com/Azure-Samples/azure-search-openai-demo) | Contoso Chat |
| [對話式 AI 範例](https://github.com/Azure-Samples/contoso-chat) | Container Apps 上的 Java |
| [Java 微服務](https://github.com/Azure-Samples/java-on-aca) | 上游狀態已於 2026 年 12 月 10 日檢查 |

**其中四個:** 存放庫 `todo-*` 以及本表中的
已封存 `contoso-chat` 請只將它們保留作歷史 **參考資料，而非目前部署的起點。其他五個存放庫**. 並未封存。
已置頂的後續記錄
記錄了 11 項已完成的元件建置 [測試檢查（共 20 項），包括替代的](VALIDATION.md#external-source-pins-and-validation-scope)
公開套件傳輸方式。仍有九個單元受阻；本次審核並未為任何一個外部/應用程式重新部署至 Azure。
到
AZD 範本庫

探索更多專案。 [未檢查專案目前的 README 前，不要假設外部專案支援](https://azure.github.io/awesome-azd/).
。 `azd` 存放庫結構

## 本索引並未承諾提供共用的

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

、或測試目錄。 `configurations/`, `scripts/`實際檔案及可選的擴充構想會在各指南中列明。
清理

## 如要清理四個 AZD 範例，請在所選範例目錄中執行此

指令 **請檢視刪除提示。對於零售範例，只刪除你建立的專用資源群組，**:

```bash
azd down
```

並按照其 ARM 指南中的指示操作。清理後請查看 Azure 成本管理；
帳單資料可能會延遲送達。請確認刪除作業已完成，
而不只是已提交。未經另行檢視資源擁有權及明確批准，請勿移除重用的 Foundry 專案或永久刪除
已軟刪除的項目。
貢獻

## 每個應用程式範例都應包含原始碼、基礎架構、部署設定、可操作的安裝及

驗證步驟、限制，以及清理指示。請明確標示僅供架構參考的資料及未完成的程式碼片段。
未經部署、功能及營運測試，不要聲稱已達到生產就緒狀態。
常見問題
學習指南

[回報問題](../resources/faq.md) · [常見問題](../resources/study-guide.md) ·
[回報問題](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->