# 多代理客戶支援 — 零售架構藍圖

**第 5 章：多代理 AI 方案**

- [課程首頁](../README.md)
- [第 5 章](../docs/chapter-05-multi-agent/README.md)
- [先修條件：AI 整合](../docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- [下一步：容量規劃](../docs/chapter-06-pre-deployment/capacity-planning.md)
- [ARM 基礎設施架構](retail-multiagent-arm-template/README.md)

> **架構指南，並非可執行的應用程式.** 唯一的零售實作
> 檔案 `azuredeploy.json`, `azuredeploy.parameters.json`，而 `deploy.sh` 是
> `retail-multiagent-arm-template/`。Router/frontend 容器是 hello-world
> 佔位項目。本機並不存在零售代理、UI、擷取管道、評估器、掃描器或
> 應用程式測試套件。

## 概覽

**目標:** 設計一個包含客戶代理和庫存
代理的客戶支援系統，識別基礎設施提供的功能，並規劃缺少的應用程式
合約和驗證。

**適合對象:** 已完成本機
[聊天範例](../../../examples/azure-openai-chat) 和 [雙服務容器範例](../../../examples/container-app/microservices).
架構研究預留 2–3 小時。建置應用程式是另一個
專案：對有經驗的開發人員而言，80–120 小時的開發時間只是說明性的規劃估算，
並非交付承諾 **。**; 正式環境強化、測試、
安全性審查和營運都需要額外工作。

### 學習成果

- 說明路由、 grounding、工具權限和對話擁有權。
- 區分模型識別碼、部署名稱、API 版本和 ARM 版本。
- 設計文件擷取和檢索，並確保向量維度相符。
- 定義可驗證的功能、評估和故障復原需求。
- 將選用的架構目標與實際佈建的資源區分開來。

## 解決方案架構

```mermaid
flowchart TB
    User[Customer] --> Frontend[Frontend — must build]
    Frontend --> Router[Authenticated router — must build]
    Router --> Customer[Customer agent — must build]
    Router --> Inventory[Inventory agent — must build]
    Customer --> Chat[Primary chat deployment]
    Inventory --> Mini[Optional mini deployment]
    Customer --> Search[AI Search — empty service]
    Inventory --> Stock[Inventory source + tool — must build]
    Search --> Index[Index + ingestion — must build]
    Blob[Blob documents] --> Processor[Document pipeline — must build]
    Processor --> DocAI[Document Intelligence]
    Processor --> Embeddings[Optional embeddings deployment]
    Processor --> Index
    Router --> Cosmos[Cosmos DB chat-history container]
    Router -. instrument .-> Insights[Optional Application Insights]
    Customer -. instrument .-> Insights
    Eval[Evaluation runner — must build] --> Grader[Grader deployment]
```

這是 <strong>目標應用程式架構</strong>, ，而非執行中代理
服務的示意圖。ARM 架構範本只會建立底層服務和兩個佔位
容器。範本不包含 Front Door、登錄、受控識別、角色指派、
私人端點、容錯移轉、應用程式儀表化和警示。

### 職責和合約

| 元件 | 必要行為 | 視為完成前所需的證據 |
|---|---|---|
| 前端 | 驗證使用者身分、呈現聊天介面、安全地上載文件 | UI 和上載測試、易於使用的錯誤訊息 |
| Router | 授權要求、選擇代理、限制工具呼叫/逾時 | 路由測試、授權檢查、故障測試 |
| 客戶代理 | 以政策為根據，/從核准來源取得產品答案 | 正確引用資料；缺少資料時不作答 |
| 庫存工具 | 以有限權限讀取權威庫存資料 | 確定性的庫存測試；不可虛構供應情況 |
| 文件管道 | 擷取、分塊、嵌入、編製索引、更新/刪除 | 已編製索引的固定測試資料和重試/死信處理行為 |
| 對話儲存 | 隔離使用者、強制執行資料保留政策 | 跨使用者授權和 TTL 測試 |
| 評估執行器 | 將輸出與真值及評分規準比較 | 涵蓋率、故障數、可重現的報告 |

可以把路由器想像成接待處，而工具則是受限制的內部系統：
選擇專家不等於獲准存取每位客戶的紀錄。
在應用程式程式碼和資料服務中強制執行身分和權限，而非依賴提示。

## 基礎設施與應用程式

請先閱讀 [架構範本 README](retail-multiagent-arm-template/README.md) 再
進行佈建。當中列出確切資源、模式、成本和限制。

| 邏輯用途 | ARM 部署名稱 | 模型 / 版本 | 預設區域 |
|---|---|---|---|
| 客戶聊天 | `gpt-4.1-chat` | `gpt-4.1` / `2025-04-14` | `eastus2` |
| 庫存 | `gpt-4.1-mini-inventory` | `gpt-4.1-mini` / `2025-04-14` | `westus2`，選用 |
| 嵌入 | `text-embedding-ada-002` | `text-embedding-ada-002` / `2` | `francecentral`，選用 |
| 評估 | `gpt-4.1-grader` | `gpt-4.1` / `2025-04-14` | 預設主要區域 |

請在/每個區域/檢查模型 **版本、SKU 供應情況和配額**. Chat/mini/grader
使用 `GlobalStandard`；嵌入則使用 `Standard`。容量單位與 TPM 的對應關係因
模型而異。請勿把不同類型的容量單位相加，並視為通用配額保證。

Azure OpenAI 要求中的 `model` 參數是 <strong>部署名稱</strong>, ，而
資料平面 API 版本不 `2024-10-21`
同於模型版本，且 ARM 資源 `2025-04-14` 也有其版本。 `apiVersion`.
僅變更資料平面 API 版本，無法解決模型不可用的問題。

`--no-multi-region` 會略過次要帳戶和嵌入帳戶。仍會保留主要聊天帳戶和
獨立的評分器帳戶。分開的模型帳戶不會自動
容錯移轉；這需要應用程式路由、相容的部署、健康狀態檢查、
重試限制和資料所在地審查。

## 實作路線圖

### 1. 從一個已測試的互動開始

在佈建大型架構範本前，先使用本機聊天範例確認
推論連線能力。定義一個具代表性的客戶問題、核准的
答案來源、預期引用資料，以及來源缺失時的故障行為。

### 2. 定義路由和工具界線

自行建立路由器原始碼、相依性清單、Dockerfile 和測試。以下是
合約範例 `POST /chat` ，可供參考： `{"message":"...","conversation_id":"..."}`.
**這個端點是設計提案；ARM 範本並未實作。.**

驗證本文類型和/限制，從驗證中取得使用者身分，強制執行
對話擁有權，套用要求逾時，並傳回有意義的錯誤代碼。
不可將 HTTP 失敗或空白回覆視為成功的代理結果。

### 3. 實作 grounding 和擷取

ARM 範本不會建立搜尋索引。以下是可供調整的 **參考 JSON
片段，請用於自行定義的索引**, ，並非儲存庫中現有的檔案：

```json
{
  "name": "retail-product-index",
  "fields": [
    {"name": "id", "type": "Edm.String", "key": true},
    {"name": "title", "type": "Edm.String", "searchable": true},
    {"name": "content", "type": "Edm.String", "searchable": true},
    {"name": "category", "type": "Edm.String", "filterable": true},
    {
      "name": "content_vector",
      "type": "Collection(Edm.Single)",
      "searchable": true,
      "dimensions": 1536,
      "vectorSearchProfile": "retail-profile"
    }
  ],
  "vectorSearch": {
    "algorithms": [{"name": "retail-hnsw", "kind": "hnsw"}],
    "profiles": [{"name": "retail-profile", "algorithm": "retail-hnsw"}]
  }
}
```

設定檔會將向量欄位連結至其演算法。維度必須符合
實際嵌入輸出 (；此 `ada-002` 部署的維度為 1536)。如要使用 Python 進行檢索，
請使用 `azure.search.documents.models.VectorizedQuery` ，而非缺少向量查詢類型的不完整
字典：

```python
# Reference function only: supply an authenticated async SearchClient and an embedding.
from azure.search.documents.models import VectorizedQuery

async def retrieve(search_client, embedding):
    results = await search_client.search(
        search_text=None,
        vector_queries=[VectorizedQuery(
            vector=embedding,
            k_nearest_neighbors=5,
            fields="content_vector"
        )],
        select=["id", "title", "content"]
    )
    return [document async for document in results]
```

請建立獨立的擷取實作，並做到以下事項：

1. 授權上載存取權，並驗證內容類型和大小。
2. 使用已驗證的 SDK 呼叫讀取私人 Blob。私人 Blob URL 本身
   並 <strong>非</strong> 可供 Document Intelligence 讀取的輸入；請使用
   `AnalyzeDocumentRequest(bytes_source=...)` 傳送已下載的位元組，或在審查存取需求後使用適當範圍的、
   短效 SAS。
3. 擷取文字、將文字分塊至符合嵌入限制，並產生嵌入。
4. 建立穩定且有效的文件索引鍵，並上載具有相符向量的分塊。
5. 檢查每份文件的索引編製結果、處理重試，以及更新或/刪除過期資料。

切勿將任意使用者索引鍵/值插入 OData 篩選條件。只允許清單中列出的欄位、
驗證值類型，並逸出字串中的引號。布林和數值篩選條件需要
具型別的常值，而非以引號括住的字串。

### 4. 網頁 grounding

**Bing Search v7 已於 2025 年 8 月 11 日退役.** 舊有 `Microsoft.Bing/accounts`
資源和 `api.bing.microsoft.com/v7.0/search` 範例並非受支援的
實作途徑。請在 Microsoft Foundry 評估目前受支援的 grounding 整合及其 SDK、
權限、計費和引用資料要求；此處並未實作任何相關功能。它並非已退役端點的直接替代方案。
此處並未實作任何相關功能。

### 5. 新增遙測和評估

建立 Application Insights 並不會自動為程式碼加入儀表化。建置新應用程式時，請使用受支援的 Azure Monitor
OpenTelemetry 儀表化，在服務之間傳遞追蹤
內容，並避免記錄客戶提示、文件或秘密。
截短查詢並 <strong>不會</strong> 使其匿名。

量度要求持續時間、路由/工具故障、檢索相關性、引用資料
正確性、token 用量和棄答情況。將真值庫存和/政策事實
與評估案例一併儲存：評分器無法只憑問題和答案
可靠地判斷事實準確性。

評分器部署並非評估執行器。請實作有版本管理的評分規準、
結構化輸出/結構描述驗證、分數範圍檢查、傳輸故障計數，
以及經人工審查的案例。請將未完成的/錯誤案例分開報告；不要把
它們轉換成成功評分，或默默納入品質分數為零的模型回應。

同樣地，少量關鍵字檢查並非安全認證。HTTP 要求失敗、缺少測試策略或空白回應，
必須令測試結果成為「未能確定」或 **「失敗」，
不可得出「100% 安全」的分數。作出任何正式環境就緒聲明前，請使用合適的**, 工具並由人工審查，進行獲授權的測試。
作出任何正式環境就緒聲明前，請使用合適的工具並由人工審查，進行獲授權的測試。

### 6. 部署應用程式

建立自己的原始碼目錄、資訊清單、測試、登錄和映像檔提取
權限。以已建置的映像檔取代佔位項目，並更新輸入/探測，以
符合各應用程式的監聽連接埠。在 Bicep 中設定執行階段環境變數，
或明確設定受支援的 azd 環境對應。

並沒有通用的 `config` 字典可放在 azd 服務之下，並自動
建立執行階段環境變數。 `azd env set` 只會變更
明確使用這些值的資源。此架構範本並未實作 Canary、多區域清單或微調掛接。
此架構範本並未實作 Canary、多區域清單或微調掛接。

## 實用設計練習

以下是 **架構練習，**, 並非聲稱提供可執行的零售入門程式碼。

### 練習 1：驗證界線

**起點:** 中的三個檔案 `retail-multiagent-arm-template/`.
**目標:** 區分佈建與應用程式功能。
開啟 `azuredeploy.json`，找出兩個容器映像檔和 `targetPort` 值，
然後列出儲存庫中缺少的應用程式元件。

**成功準則 / 答案:** 是兩個映像檔都是在連接埠 80 上監聽的 hello-world 佔位項目；
代理、聊天 UI、路由器處理常式、索引/擷取、評估器和掃描器
都不存在。佔位項目的根要求成功，並不能驗證 `/chat`.
**常見問題:** 是把 `retail-router` 之類的資源名稱誤當成可運作的程式碼。

### 練習 2：追蹤向量設定

**起點:** 上方的索引 JSON。
**目標:** 了解欄位 → 設定檔 → 演算法之間的關係。
識別切換至輸出維度不同的嵌入模型時，哪些值必須變更，然後檢查
函式。 `retrieve` 函式。

**成功準則 / 答案:** 是將欄位 `dimensions` 變更為實際向量長度；
維持 `vectorSearchProfile` 與已宣告的設定檔及其演算法一致；
查詢 `fields` 必須指定向量欄位。更換嵌入模型時，請重新產生
現有文件向量。
**常見問題:** 是只變更模型名稱，卻保留不相容的向量。

### 練習 3：定義故障測試

**起點:** 職責表。
**目標:** 避免誤判為成功。
為無法使用的庫存 API、沒有相符文件的搜尋索引，以及傳回 HTTP 503 的
評估要求撰寫預期行為。

**成功準則 / 答案:** 是不虛構庫存數值；缺少內容時明確棄答或
轉交處理；評估會報告傳輸故障，而非將其視為品質或安全性通過。
建置應用程式時，請加入可執行的測試。
**常見問題:** 是捕捉所有例外後，繼續以空白答案處理。

## 成本、疑難排解和清理

- 即使搜尋索引為空、應用程式是佔位項目，基礎設施仍會持續產生費用。
  請參考目前的區域價格；「最低限度」或多區域都不代表免費。
- Token 成本取決於模型、已快取的/未快取輸入、輸出和部署 SKU。
  只有在量度結果證明工作負載和品質值得時，路由才可能節省成本；
  不能保證固定節省 60–80%。
- 佈建前請檢查模型供應情況和配額；區分權限、部署名稱、
  區域、模型版本和 API 版本錯誤。
- 請勿執行不存在的 `setup-data.sh`、評估器 CLI 或 `pytest tests/` 命令。
  其實作工作屬於你的開發待辦事項。
- 此架構範本僅使用 ARM：請參閱其中的
  [驗證和清理指示](retail-multiagent-arm-template/README.md).
  `azd down` 不會管理這些資源。

## 相關資源

- [可運作的本機聊天範例](../../../examples/azure-openai-chat)
- [可運作的雙服務容器範例](../../../examples/container-app/microservices)
- [AI Search 向量索引](https://learn.microsoft.com/azure/search/vector-search-how-to-create-index)
- [Container Apps 文件](https://learn.microsoft.com/azure/container-apps/)
- [疑難排解](../docs/chapter-07-troubleshooting/common-issues.md)
- [回報問題](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->