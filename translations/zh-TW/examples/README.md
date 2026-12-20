# 範例 — 英文原始碼與 Azure 範例

這些是學習範例，並非通過正式環境認證的應用程式。執行指令前，請先閱讀各
範例的先決條件、限制、費用與清理指示。請確認 Azure 在您的訂用帳戶中是否提供相關服務，以及配額是否足夠。
。

- [課程首頁](../README.md)
- [安裝](../docs/chapter-01-foundation/installation.md)
- [疑難排解](../docs/chapter-07-troubleshooting/common-issues.md)

## 本機實際包含的內容

共有 <strong>四個應用程式範例</strong> 以及 <strong>一個基礎結構樣板</strong>:

| 範例 | 本機實作 | 學習重點 | 難度 |
|---|---|---|---|
| [簡易 Flask API](../../../examples/container-app/simple-flask-api) | Flask CRUD API、Dockerfile、Bicep、 `azure.yaml` | 容器部署、探測、記錄 | 初學者 |
| [雙服務微服務](../../../examples/container-app/microservices) | Node.js 閘道與唯讀 Python 產品服務、Dockerfile、Bicep、 `azure.yaml` | 內部 HTTPS 通訊、獨立擴充 | 中級 |
| [資料庫應用程式](../../../examples/database-app) | Flask 讀取 API、Azure SQL、App Service、Bicep、 `azure.yaml` | SQL 連線、初始化、記錄 | 中級 |
| [Azure OpenAI 聊天](../../../examples/azure-openai-chat) | 本機 Python CLI、免密碼 Foundry 帳戶/專案/模型 Bicep，僅限基礎結構 `azure.yaml` | Entra 驗證、v1 Responses、聊天記錄 | 中級 |
| [零售基礎結構](../../../examples/retail-multiagent-arm-template) | ARM 範本、參數、Bash 部署指令碼； **僅包含 hello-world 容器** | 供未來多代理程式應用程式使用的基礎結構 | 進階 |

此 [零售情境](retail-scenario.md) 是 <strong>架構藍圖</strong>, ，而非
完整的多代理程式實作。未包含零售代理程式程式碼、聊天前端、路由器
API、搜尋資料管線、評估 CLI、自動容錯移轉或正式環境
強化措施。這些都必須另行設計、建置與測試。

這份 [微服務概覽](microservices/README.md) 指向可執行的
雙服務範例；它不是另一個部署目錄。

## 已驗證的項目

這份 [2026 年 12 月 10 日驗證紀錄](VALIDATION.md) 列出各本機應用程式的確切檢查項目
使用 azd 1.40.2 進行驗證。這些檢查包括實際 HTTP 檢查、
免密碼模型呼叫、SQL 持續性與受控識別檢查，以及
已實作的跨服務遙測。聊天應用程式仍是
呼叫 Azure 的本機 CLI，而非託管式 Web 應用程式。

零售範例有成功的庫存與嵌入推論證據，但其
完整的多區域樣板仍受阻，且未提供可運作的代理程式應用程式。
完整的開發容器映像建置也已通過，並記錄了
建立後預設的套件網路限制。請將原始碼建置、映像
建置、即時服務檢查與完整 Azure 部署視為不同的結果。

## 建議的學習路徑

1. 部署 Flask API，並驗證 `/health` 與 CRUD 作業。
2. 部署資料庫應用程式，並驗證已植入的五項產品。
3. 部署雙服務範例，並驗證閘道至產品服務的請求。
4. 佈建聊天資源，並在本機執行互動式 CLI **。**.
5. 完成可運作的範例後，再研讀零售藍圖。

每個應用程式範例約需 30–60 分鐘，包含先決條件與
驗證。零售範例的實作是獨立的開發專案，並非
30 分鐘的工作坊。閱讀其架構約需 2–3 小時；實作
與正式環境就緒所需時間，可能遠超過指南中所示的
80–120 小時開發時間。

## 快速入門

在存放庫根目錄中，執行第一個容器範例：

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

預期結果：HTTP 200，且 JSON 內容包含 `"status": "healthy"`.
您需要先啟動 Docker，才能在本機建置容器。

聊天範例請依照 [聊天 README](azure-openai-chat/README.md)中的指示操作：使用
`azd provision`，載入非機密端點/部署輸出，使用
Azure CLI 登入、安裝 `src/requirements.txt`，然後執行 `python src/chat.py`.
此範例沒有託管式聊天服務，也沒有可供取得的 API 金鑰。

零售範例請參閱 [ARM 指南](retail-multiagent-arm-template/README.md).
。該範例沒有 `azure.yaml` ，而且 <strong>並未</strong> 部署或移除。 `azd up`/`azd down`.

## 費用與限制

- 所有部署都會建立需付費的 Azure 資源。僅將計算資源縮減至零，並不適用於其他資源；
  也無法免除登錄、資料庫、儲存體、搜尋或記錄的費用。
- 確切價格取決於區域、幣別、流量、模型/SKU
  與保留期限。請在部署前使用 [Azure 定價計算機](https://azure.microsoft.com/pricing/calculator/)
  ，並在 Azure 成本管理中設定預算。
- Flask CRUD 資料儲存在記憶體中，預設僅限一個工作者，且最多一個複本。
  重新啟動或縮減至零時，資料會消失。這不是持久性儲存體。
- 產品微服務僅提供 GET 端點。未包含訂單服務、使用者
  服務、資料庫、Service Bus、C##
- Application Insights 資源不會自動為每個應用程式加入檢測。
  請參閱各範例，了解實際發出的遙測資料。
- 範例未實作應用程式驗證。正式上線前，請加入身分識別、授權、
  持續性儲存體、網路控制、測試與作業程序。

## 外部 Azure 範例 — 請另行複製

這些連結指向獨立的存放庫， <strong>並非本機範例</strong>.
其維護者負責設定指示、實作、相依項目與費用。

| 範例 | 重點 |
|---|---|
| [Node.js + MongoDB 待辦事項](https://github.com/Azure-Samples/todo-nodejs-mongo) | 搭配資料庫的 Node.js 應用程式 |
| [C# + SQL 待辦事項](https://github.com/Azure-Samples/todo-csharp-sql) | C# 與 Azure SQL |
| [Static Web Apps + Functions](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) | 含 C# Functions 與 SQL 的靜態前端 |
| [Python Functions + MongoDB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) | Python 無伺服器應用程式 |
| [Container Apps 商店 API](https://github.com/Azure-Samples/container-apps-store-api-microservice) | 容器化商店後端 |
| [AI 聊天快速入門](https://github.com/Azure-Samples/get-started-with-ai-chat) | AI 聊天應用程式 |
| [AI 代理程式快速入門](https://github.com/Azure-Samples/get-started-with-ai-agents) | 代理程式應用程式 |
| [搜尋 + OpenAI 示範](https://github.com/Azure-Samples/azure-search-openai-demo) | 結合搜尋與引用的 RAG |
| [Contoso Chat](https://github.com/Azure-Samples/contoso-chat) | 對話式 AI 範例 |
| [Container Apps 上的 Java](https://github.com/Azure-Samples/java-on-aca) | Java 微服務 |

**上游狀態檢查日期：2026 年 12 月 10 日:** 四個 `todo-*` 存放庫
以及 `contoso-chat` 此表中的項目都已 <strong>封存</strong>. 。請僅將它們保留為歷史
參考資料，不要作為目前部署的起點。其他五個存放庫
並未封存。這份 [後續追蹤紀錄](VALIDATION.md#external-source-pins-and-validation-scope)
記載 11 項已完成的元件建置/測試檢查（共 20 項），包括替代的
公開套件傳輸方式。仍有九個單元受阻；本次稽核並未為這些外部
應用程式進行新的 Azure 部署。

在以下位置探索更多專案： [AZD 範本庫](https://azure.github.io/awesome-azd/).
請勿假設外部專案支援 `azd` ；請先查看其最新 README。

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

本索引未承諾提供共用的 `configurations/`, `scripts/`或測試目錄
。實際檔案與選用的擴充構想均列於各指南中。

## 清理

對於四個 AZD 範例，請在所選範例目錄中執行此 <strong>指令</strong>:

```bash
azd down
```

請確認刪除提示。對於零售範例，請依照其 ARM 指南中的指示，只刪除
您建立的專用資源群組。清理後請查看 Azure 成本管理；
計費資料可能會延遲顯示。請確認刪除作業已完成，
而不只是已提交。除非另行確認所有權並取得明確核准，否則請勿移除重複使用的 Foundry 專案，也不要清除
已軟刪除的項目。

## 參與貢獻

每個應用程式範例都應包含原始碼、基礎結構、部署設定、可執行的設定與
驗證步驟、限制及清理指示。
請明確標示僅供架構參考的內容與未完成的程式碼片段。
未經部署、功能與作業測試，不得宣稱已適用於正式環境。

[常見問題](../resources/faq.md) · [學習指南](../resources/study-guide.md) ·
[回報問題](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->