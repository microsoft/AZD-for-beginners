# 範例 — 英文原始碼及 Azure 範例

這些是學習範例，並非經生產環境認證的應用程式。執行指令前，請閱讀每個
範例的先決條件、限制、費用及清理指示。
請在您的訂用帳戶中確認 Azure 的可用性及配額。

- [課程首頁](../README.md)
- [安裝](../docs/chapter-01-foundation/installation.md)
- [疑難排解](../docs/chapter-07-troubleshooting/common-issues.md)

## 本機實際包含的內容

這裏有 <strong>四個應用程式範例</strong> 以及 <strong>一個基礎架構樣板</strong>:

| 範例 | 本機實作 | 學習重點 | 程度 |
|---|---|---|---|
| [簡易 Flask API](../../../examples/container-app/simple-flask-api) | Flask CRUD API、Dockerfile、Bicep、 `azure.yaml` | 容器部署、探針、記錄 | 初級 |
| [雙服務微服務](../../../examples/container-app/microservices) | Node.js 閘道及唯讀 Python 產品服務、Dockerfile、Bicep、 `azure.yaml` | 內部 HTTPS 通訊、獨立擴充 | 中級 |
| [資料庫應用程式](../../../examples/database-app) | Flask 讀取 API、Azure SQL、App Service、Bicep、 `azure.yaml` | SQL 連線、初始化、記錄 | 中級 |
| [Azure OpenAI 聊天](../../../examples/azure-openai-chat) | 本機 Python CLI、免密碼 Foundry 帳戶/專案/模型 Bicep，僅限基礎架構 `azure.yaml` | Entra 驗證、v1 Responses、聊天記錄 | 中級 |
| [零售基礎架構](../../../examples/retail-multiagent-arm-template) | ARM 範本、參數、Bash 部署指令碼； **僅有 hello-world 容器** | 供未來多代理程式應用程式使用的基礎架構 | 高級 |

此 [零售情境](retail-scenario.md) 是一份 <strong>架構藍圖</strong>, 而非
完整的多代理程式實作。當中不包括零售代理程式程式碼、聊天前端、路由器
API、搜尋資料管線、評估 CLI、自動容錯移轉或生產環境
強化功能。這些項目必須另外設計、建置及測試。

此 [微服務概覽](microservices/README.md) 指向可執行的
雙服務範例；它並非另一個部署目錄。

## 已驗證的內容

此處的 [2026 年 12 月 10 日驗證記錄](VALIDATION.md) 列出各本機應用程式的確切檢查項目
，使用 azd 1.40.2 執行。當中包括實際 HTTP 檢查、
免密碼模型呼叫、SQL 持續性及受控識別檢查，以及
已實作的跨服務遙測。聊天應用程式仍是
呼叫 Azure 的本機 CLI，而非託管網頁應用程式。

零售範例有成功的庫存及嵌入推論證據，但其
完整多區域樣板仍受阻，亦沒有提供可運作的代理程式應用程式。
完整的開發容器映像檔建置亦已通過，並記錄了
建立後預設的套件網絡限制。請將原始碼建置、映像檔
建置、即時服務檢查及完整 Azure 部署視為不同的結果。

## 建議學習路徑

1. 部署 Flask API 並驗證 `/health` 及 CRUD 操作。
2. 部署資料庫應用程式，並驗證五項預先植入的產品。
3. 部署雙服務範例，並驗證閘道至產品服務的請求。
4. 佈建聊天資源，並在本機執行互動式 CLI **。**.
5. 完成可運作的範例後，再研習零售藍圖。

每個應用程式範例連同先決條件及
驗證，預留約 30–60 分鐘。零售範例的實作是獨立的開發專案，並非
30 分鐘工作坊。閱讀其架構約需 2–3 小時；實作
及投入生產環境所需時間，可能遠超指南中所示的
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

預期結果：HTTP 200，且 JSON 內含 `"status": "healthy"`.
您需要啟動 Docker，才能在本機建置容器。

如要使用聊天功能，請按照 [聊天 README](azure-openai-chat/README.md)的指示：使用
`azd provision`，載入非機密的端點/部署輸出、登入
Azure CLI、安裝 `src/requirements.txt`，然後執行 `python src/chat.py`.
此範例沒有託管聊天服務，也無須取得 API 金鑰。

如要使用零售範例，請參閱 [ARM 指南](retail-multiagent-arm-template/README.md).
。它沒有 `azure.yaml` ，而且 <strong>不會</strong> 透過以下方式部署或移除 `azd up`/`azd down`.

## 費用及限制

- 所有部署都會建立需要付費的 Azure 資源。縮至零只適用於
  應用程式運算資源；不會免除容器登錄、資料庫、儲存體、搜尋或記錄的費用。
- 確切價格視乎區域、貨幣、流量、模型/SKU 及保留期限而定。
  部署前請使用 [Azure 定價計算機](https://azure.microsoft.com/pricing/calculator/)
  ，並在 Azure Cost Management 中設定預算。
- Flask CRUD 資料儲存在記憶體中，預設只限一個工作者及最多一個
  複本。重新啟動或縮至零時，資料便會消失。這並非持久儲存體。
- 產品微服務只公開 GET 端點。不包括訂單服務、使用者
  服務、資料庫、Service Bus、C#或 Go 實作。
- Application Insights 資源不會自動為每個應用程式進行檢測。
  請參閱各範例，了解實際發出的遙測資料。
- 範例並未實作應用程式驗證。投入生產環境前，請加入身分識別、授權、
  持久儲存體、網絡控制、測試及營運程序。

## 外部 Azure 範例 — 請另行複製

以下連結指向其他存放庫， <strong>並非本機範例</strong>.
其維護者負責設定指示、實作、相依項目及費用。

| 範例 | 重點 |
|---|---|
| [Node.js + MongoDB 待辦事項](https://github.com/Azure-Samples/todo-nodejs-mongo) | 使用資料庫的 Node.js 應用程式 |
| [C# + SQL 待辦事項](https://github.com/Azure-Samples/todo-csharp-sql) | C# 及 Azure SQL |
| [Static Web Apps + Functions](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) | 靜態前端搭配 C# Functions 及 SQL |
| [Python Functions + MongoDB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) | Python 無伺服器應用程式 |
| [Container Apps 商店 API](https://github.com/Azure-Samples/container-apps-store-api-microservice) | 容器化商店後端 |
| [AI 聊天快速入門](https://github.com/Azure-Samples/get-started-with-ai-chat) | AI 聊天應用程式 |
| [AI 代理程式快速入門](https://github.com/Azure-Samples/get-started-with-ai-agents) | 代理程式應用程式 |
| [搜尋 + OpenAI 示範](https://github.com/Azure-Samples/azure-search-openai-demo) | 搭配搜尋及引文的 RAG |
| [Contoso Chat](https://github.com/Azure-Samples/contoso-chat) | 對話式 AI 範例 |
| [Container Apps 上的 Java](https://github.com/Azure-Samples/java-on-aca) | Java 微服務 |

**上游狀態於 2026 年 12 月 10 日核查:** 四個 `todo-*` 存放庫
以及 `contoso-chat` 本表中的 <strong>已封存</strong>. 僅將其保留作歷史
參考資料，不應作為目前的部署起點。其餘五個存放庫
尚未封存。 [置頂後續記錄](VALIDATION.md#external-source-pins-and-validation-scope)
記載了 20 項組件建置測試檢查中，已有 11 項完成，/包括替代的
公開套件傳輸方式。仍有九個單元受阻；本次稽核並未為這些外部
應用程式進行新的 Azure 部署。

在以下位置探索更多專案： [AZD 範本庫](https://azure.github.io/awesome-azd/).
未查看其現行 README 前，不要假設外部專案支援 `azd` 。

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

此索引並未承諾提供共用的 `configurations/`, `scripts/`、或測試目錄，
實際檔案及可選的擴充構想會在各指南中說明。

## 清理

對於四個 AZD 範例，請在所選範例目錄中執行此 <strong>指令</strong>:

```bash
azd down
```

請查看刪除提示。對於零售範例，只刪除您建立的專用資源群組，
並按照其 ARM 指南中的指示操作。清理後請查看 Azure Cost Management；
帳單資料可能會延遲送達。請確認刪除已完成，
而不只是已提交。未經另行檢視資產擁有權及明確批准，請勿移除重複使用的 Foundry 專案或清除
軟刪除項目。

## 貢獻

每個應用程式範例都應包含原始碼、基礎架構、部署設定、可實際操作的設定及
驗證步驟、限制和清理指示。請明確標示僅含架構的內容及不完整的程式碼片段。
。
未經部署、功能及營運測試，不要宣稱已達生產環境就緒狀態。

[常見問題](../resources/faq.md) · [學習指南](../resources/study-guide.md) ·
[回報問題](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->