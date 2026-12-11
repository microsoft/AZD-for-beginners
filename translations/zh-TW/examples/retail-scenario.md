# 多代理程式客戶支援 — 零售架構藍圖

**第 5 章：多代理程式 AI 解決方案**

- [課程首頁](../README.md)
- [第 5 章](../docs/chapter-05-multi-agent/README.md)
- [先備條件：AI 整合](../docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- [下一章：容量規劃](../docs/chapter-06-pre-deployment/capacity-planning.md)
- [ARM 基礎架構架構](retail-multiagent-arm-template/README.md)

> **架構指南，並非可運作的應用程式。** 唯一的零售實作
> 檔案是 `azuredeploy.json`、`azuredeploy.parameters.json` 和 `deploy.sh`，位於
> `retail-multiagent-arm-template/`。路由器／前端容器是 hello-world
> 佔位範例。本機不存在零售代理程式、UI、擷取管線、評估器、掃描器或
> 應用程式測試套件。

## 概觀

<strong>目標：</strong>設計一個包含客戶代理程式和庫存
代理程式的客戶支援系統，辨識基礎架構提供的功能，並規劃缺少的應用程式
契約與驗證。

<strong>適用對象：</strong>已完成本機
[聊天範例](../../../examples/azure-openai-chat)和[雙服務容器範例](../../../examples/container-app/microservices)的開發人員。
架構研究時間約需 2–3 小時。建置應用程式是獨立的
專案：對有經驗的開發人員而言，80–120 小時是說明性規劃估算，
<strong>並非交付承諾</strong>；正式環境強化、測試、
安全性審查和營運都需要額外投入。

### 學習成果

- 說明路由、依據資料、工具權限和對話所有權。
- 區分模型識別碼、部署名稱、API 版本和 ARM 版本。
- 設計文件擷取與檢索，並確保向量維度相符。
- 定義可驗證的功能、評估和失敗復原需求。
- 區分選用的架構目標與實際佈建的資源。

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

這是<strong>目標應用程式架構</strong>，並非執行中代理程式
服務的示意圖。ARM 架構範本僅建立底層服務和兩個佔位
容器。不包含 Front Door、登錄、受控識別、角色指派、
私人端點、容錯移轉、應用程式檢測和警示。

### 職責與契約

| 元件 | 所需行為 | 判定完成前的佐證 |
|---|---|---|
| 前端 | 驗證使用者、呈現聊天介面、安全地上傳文件 | UI 和上傳測試、無障礙錯誤訊息 |
| 路由器 | 授權請求、選擇代理程式、限制工具呼叫／逾時 | 路由測試、授權檢查、失敗測試 |
| 客戶代理程式 | 根據核准來源提供政策／產品答覆 | 正確引用；資料不存在時拒絕作答 |
| 庫存工具 | 使用受限權限讀取權威庫存資料 | 確定性庫存測試；不得捏造供貨狀況 |
| 文件管線 | 擷取、分塊、嵌入、建立索引、更新／刪除 | 已建立索引的測試資料，以及重試／死信行為 |
| 對話儲存體 | 隔離使用者、強制執行保留期限 | 跨使用者授權和 TTL 測試 |
| 評估執行器 | 將輸出與標準答案及評分規準比較 | 涵蓋率、失敗數量、可重現的報告 |

可以把路由器想成接待櫃台，把工具想成受限的內部系統：
選擇專家並不代表獲得存取所有客戶記錄的授權。
請在應用程式程式碼和資料服務中強制執行身分識別與權限，而非依賴提示。

## 基礎架構與應用程式

佈建前請先閱讀[架構範本 README](retail-multiagent-arm-template/README.md)。
其中列出確切資源、模式、成本和限制。

| 邏輯用途 | ARM 部署名稱 | 模型／版本 | 預設區域 |
|---|---|---|---|
| 客戶聊天 | `gpt-4.1-chat` | `gpt-4.1` / `2025-04-14` | `eastus2` |
| 庫存 | `gpt-4.1-mini-inventory` | `gpt-4.1-mini` / `2025-04-14` | `westus2`，選用 |
| 嵌入 | `text-embedding-ada-002` | `text-embedding-ada-002` / `2` | `francecentral`，選用 |
| 評估 | `gpt-4.1-grader` | `gpt-4.1` / `2025-04-14` | 預設為主要區域 |

請在<strong>每個區域</strong>檢查模型／版本／SKU 的可用性和配額。聊天／mini／評分器
使用 `GlobalStandard`；嵌入使用 `Standard`。容量單位換算為 TPM 的方式
依模型而異。請勿將不同類型的容量單位相加，並視為通用的配額保證。

Azure OpenAI 要求中的 `model` 引數是<strong>部署名稱</strong>，不一定是
目錄中的模型識別碼。資料平面 API 版本 `2024-10-21`
與模型版本 `2025-04-14` 及 ARM 資源 `apiVersion` 不同。
模型無法使用時，不能只變更資料平面 API 版本來解決。

`--no-multi-region` 會略過次要帳戶和嵌入帳戶。仍會保留主要聊天帳戶和
獨立評分器帳戶。分開的模型帳戶不會提供自動
容錯移轉；這需要應用程式路由、相容的部署、健康狀態檢查、
重試限制和資料落地檢查。

## 實作路線圖

### 1. 從一個經過測試的互動開始

在佈建大型架構範本之前，先使用本機聊天範例確認
推論連線能力。定義一個具代表性的客戶問題、核准的
答案來源、預期引用，以及來源不存在時的失敗處理方式。

### 2. 定義路由與工具邊界

建立自己的路由器原始碼、相依性清單、Dockerfile 和測試。舉例來說，
契約可以是 `POST /chat`，並搭配 `{"message":"...","conversation_id":"..."}`。
**該端點是設計提案；ARM 範本並未實作它。**

驗證本文型別／限制、從驗證資訊取得使用者身分、強制執行
對話所有權、套用請求逾時，並回傳有意義的錯誤碼。
不要將 HTTP 失敗或空白回覆視為成功的代理程式結果。

### 3. 實作依據資料與擷取

ARM 範本不會建立搜尋索引。以下是**可在自己的索引定義中
調整的參考 JSON 片段**，並非儲存庫中已存在的檔案：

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
實際的嵌入輸出（此 `ada-002` 部署為 1536）。使用 Python 檢索時，
請使用 `azure.search.documents.models.VectorizedQuery`，而非缺少向量查詢種類的
不完整字典：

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

建立獨立的擷取實作，並執行以下工作：

1. 授權上傳存取，並驗證內容類型和大小。
2. 使用經驗證的 SDK 呼叫讀取私人 Blob。私人 Blob URL 本身
   **並非可讀取的 Document Intelligence 輸入**；請使用
   `AnalyzeDocumentRequest(bytes_source=...)` 傳送下載的位元組，或在檢視存取需求後，
   使用範圍適當且效期短的 SAS。
3. 擷取文字、將內容分塊至符合嵌入限制，並產生嵌入向量。
4. 建立穩定且有效的文件索引鍵，並上傳具有相符向量的分塊。
5. 檢查每份文件的索引結果、處理重試，並更新／刪除過時資料。

不要將任意使用者索引鍵／值直接插入 OData 篩選條件。請將欄位加入允許清單、
驗證值的型別，並跳脫字串引號。布林和數值篩選條件需要
有型別的常值，而非加上引號的字串。

### 4. 網頁依據資料

**Bing Search v7 已於 2025 年 8 月 11 日退役。** 舊的 `Microsoft.Bing/accounts`
資源和 `api.bing.microsoft.com/v7.0/search` 範例並非受支援的
實作途徑。請在 Microsoft Foundry 中評估目前受支援的依據資料整合方式及其 SDK、
權限、計費和引用需求；
此處並未實作任何此類方式。它並非可直接替代已退役端點的方案。

### 5. 加入遙測與評估

建立 Application Insights 並不代表已為程式碼加上檢測。建置新應用程式時，請使用受支援的 Azure Monitor
OpenTelemetry 檢測，在服務之間傳遞追蹤
脈絡，並避免記錄客戶提示、文件或機密。
截短查詢<strong>並不會</strong>將其匿名化。

請衡量請求持續時間、路由／工具失敗、檢索相關性、引用
正確性、權杖用量和拒絕作答情況。將庫存／政策事實標準答案
與評估案例一同儲存：評分器無法只根據問題和答案
可靠判斷事實正確性。

評分器部署不等於評估執行器。請實作具版本控管的評分規準、
結構化輸出／結構描述驗證、分數範圍檢查、傳輸失敗計數，
以及經人工審查的案例。請分別回報未完成／錯誤案例；不要將
它們轉成成功評分，或默默將其列為零品質模型回應。

同樣地，少量關鍵字檢查並非安全認證。HTTP 請求失敗、
缺少測試策略或回應空白，都必須使測試變成**無法判定或
失敗**，而非得出「100% 安全」的分數。請先使用適當
工具並經人工審查進行授權測試，再宣稱已可投入正式環境。

### 6. 部署應用程式

建立自己的原始碼目錄、清單、測試、登錄和映像檔提取
權限。以建置好的映像檔取代佔位範例，並更新輸入規則／探查設定，
使其符合各應用程式的監聽連接埠。在 Bicep
或明確且受支援的 azd 環境對應中設定執行階段環境變數。

azd 服務底下沒有通用的 `config` 字典會自動
建立執行階段環境變數。`azd env set` 只會變更
明確使用這些值的資源。此架構範本並未實作金絲雀部署、區域清單或微調掛鉤。


## 實務設計練習

這些是<strong>架構練習</strong>，並非宣稱提供可執行的零售入門程式碼。

### 練習 1：驗證邊界

**起點：**`retail-multiagent-arm-template/` 中的三個檔案。
<strong>目標：</strong>區分資源佈建與應用程式功能。
開啟 `azuredeploy.json`，找出兩個容器映像檔和 `targetPort` 值，
然後列出儲存庫中缺少的應用程式元件。

<strong>成功標準／答案：</strong>兩個映像檔都是監聽
連接埠 80 的 hello-world 佔位範例；代理程式、聊天 UI、路由器處理常式、索引／擷取、評估器和掃描器
都不存在。佔位範例根路徑請求成功，並不能驗證 `/chat`。
<strong>常見問題：</strong>將 `retail-router` 等資源名稱誤認為可運作的程式碼。

### 練習 2：追蹤向量組態

<strong>起點：</strong>上述索引 JSON。
<strong>目標：</strong>了解欄位 → 設定檔 → 演算法之間的關係。
找出切換至輸出維度不同的嵌入模型時，哪些值必須變更，
然後檢查 `retrieve` 函式。

<strong>成功標準／答案：</strong>將欄位 `dimensions` 變更為實際向量長度；
確認 `vectorSearchProfile` 與宣告的設定檔及其演算法相符；
查詢 `fields` 必須指定向量欄位。嵌入模型變更時，
請重新產生現有文件的向量。
<strong>常見問題：</strong>只變更模型名稱，卻保留不相容的向量。

### 練習 3：定義失敗測試

<strong>起點：</strong>職責表。
<strong>目標：</strong>避免誤判為成功。
撰寫庫存 API 無法使用、搜尋索引中沒有相符文件，以及
評估請求傳回 HTTP 503 時的預期行為。

<strong>成功標準／答案：</strong>不得捏造庫存值；缺少脈絡時明確拒絕作答或
升級處理；評估結果應回報傳輸失敗，
而非品質或安全性通過。建置應用程式時，請加入可執行的測試。
<strong>常見問題：</strong>捕捉所有例外後，以空白答案繼續執行。

## 成本、疑難排解與清除

- 即使搜尋索引為空且應用程式只是佔位範例，基礎架構仍會持續產生費用。
  請採用最新的區域價格；「最低用量」或多區域都不代表免費。
- 權杖成本取決於模型、快取／未快取輸入、輸出和部署 SKU。
  只有在實測工作負載和品質結果證明合理時，路由才能節省成本；
  並不保證固定節省 60–80%。
- 佈建前請檢查模型可用性和配額；區分權限、
  部署名稱、區域、模型版本和 API 版本錯誤。
- 請勿執行不存在的 `setup-data.sh`、評估器 CLI 或 `pytest tests/` 命令。
  這些實作屬於你的開發待辦事項。
- 此架構範本僅使用 ARM：請遵循其
  [驗證與清除指示](retail-multiagent-arm-template/README.md)。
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
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->