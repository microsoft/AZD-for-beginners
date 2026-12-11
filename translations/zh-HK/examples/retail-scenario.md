# 多代理客戶支援 — 零售架構藍圖

**第 5 章：多代理 AI 解決方案**

- [課程首頁](../README.md)
- [第 5 章](../docs/chapter-05-multi-agent/README.md)
- [先修：AI 整合](../docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- [下一步：容量規劃](../docs/chapter-06-pre-deployment/capacity-planning.md)
- [ARM 基礎架構腳手架](retail-multiagent-arm-template/README.md)

> **架構指南，並非可運作的應用程式.** 唯一的零售實作
> 檔案是 `azuredeploy.json`, `azuredeploy.parameters.json`，而且 `deploy.sh` 內的
> `retail-multiagent-arm-template/`。Router/frontend 容器是 hello-world
> 佔位項目。本機並不存在任何零售代理、UI、資料擷取管道、評估器、掃描器，或
> 應用程式測試套件。

## 概覽

**目標:** 設計一個由客戶代理和庫存代理組成的客戶支援系統，識別基礎架構提供的功能，並規劃尚欠的應用程式
合約及驗證工作。
並規劃尚欠的應用程式合約及驗證工作。

**對象:** 已完成本機
[聊天範例](../../../examples/azure-openai-chat) 及 [雙服務容器範例](../../../examples/container-app/microservices).
預留 2–3 小時作架構研究。建立應用程式是另一個
項目：對有經驗的開發人員而言，80–120 小時開發時間只是說明性的規劃估算，
並非交付承諾 <strong>並非交付承諾</strong>; 生產環境加固、測試、
安全審查及營運工作還需要額外時間。

### 學習成果

- 解釋路由、基礎資料、工具權限及對話擁有權。
- 區分模型識別碼、部署名稱、API 版本及 ARM 版本。
- 設計維度相符的文件擷取及檢索流程。
- 定義可驗證的功能、評估及故障復原要求。
- 區分可選的架構目標與實際已佈建的資源。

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

這是 <strong>目標應用程式架構</strong>, 並非運作中代理
服務的示意圖。ARM 腳手架只會建立底層服務及兩個佔位
容器。當中不包括 Front Door、容器登錄、受控識別、角色指派、
私人端點、容錯移轉、應用程式監測及警示。

### 職責與合約

| 元件 | 必要行為 | 完成前的證據 |
|---|---|---|
| 前端 | 驗證使用者、顯示聊天介面、安全地上載文件 | UI 及上載測試、無障礙錯誤提示 |
| 路由器 | 授權要求、選擇代理、限制工具呼叫/逾時 | 路由測試、授權檢查、故障測試 |
| 客戶代理 | 以政策資料為依據/產品答案須以核准來源為依據 | 正確引用；缺少資料時拒絕作答 |
| 庫存工具 | 以受限權限讀取權威庫存資料 | 確定性的庫存測試；不得捏造供貨情況 |
| 文件管道 | 擷取、分塊、嵌入、編製索引、更新/刪除 | 已編入索引的固定測試資料及重試/死信處理行為 |
| 對話儲存 | 隔離使用者、執行保留期限 | 跨使用者授權及 TTL 測試 |
| 評估執行器 | 將輸出與標準答案及評分準則比較 | 覆蓋率、故障數目、可重現報告 |

可以將路由器想像成接待處，而工具則是受限制的內部系統：
選擇專家不代表獲授權存取每位客戶的記錄。
在應用程式程式碼及資料服務中執行身份和權限檢查，而非依賴提示。

## 基礎架構與應用程式

佈建前請先閱讀 [腳手架 README](retail-multiagent-arm-template/README.md) 再
列出確切的資源、模式、成本及限制。

| 邏輯用途 | ARM 部署名稱 | 模型 / 版本 | 預設區域 |
|---|---|---|---|
| 客戶聊天 | `gpt-4.1-chat` | `gpt-4.1` / `2025-04-14` | `eastus2` |
| 庫存 | `gpt-4.1-mini-inventory` | `gpt-4.1-mini` / `2025-04-14` | `westus2`，可選 |
| 嵌入 | `text-embedding-ada-002` | `text-embedding-ada-002` / `2` | `francecentral`，可選 |
| 評估 | `gpt-4.1-grader` | `gpt-4.1` / `2025-04-14` | 預設為主要區域 |

檢查模型/版本/在 **每個區域的 SKU 供應情況及配額**. 聊天/mini/評分器
使用 `GlobalStandard`；嵌入則使用 `Standard`。容量單位與 TPM 的換算關係視乎模型而定。不要將不同類型的容量單位相加，並視之為通用配額保證。
容量單位與 TPM 的換算關係視乎模型而定。不要將不同類型的容量單位相加，並視之為通用配額保證。

Azure OpenAI 要求的 `model` 引數是 <strong>部署名稱</strong>, 而
未必是目錄中的模型識別碼。資料平面 API 版本 `2024-10-21`
與模型版本不同 `2025-04-14` ，亦不同於 ARM 資源 `apiVersion`.
只更改資料平面 API 版本，無法解決模型無法使用的問題。

`--no-multi-region` 會略過次要帳戶及嵌入帳戶。主要聊天帳戶和
獨立評分器帳戶仍會保留。分開的模型帳戶不會自動提供
容錯移轉；這需要應用程式路由、相容的部署、健康狀況檢查、
重試限制，以及資料所在地審查。

## 實作路線圖

### 1. 由一個經測試的互動開始

在佈建大型腳手架之前，先使用本機聊天範例確認
推論連線正常。定義一個具代表性的客戶問題、核准的
答案來源、預期引用，以及缺少該來源時的故障處理方式。

### 2. 定義路由及工具界線

建立自己的路由器原始碼、相依性清單、Dockerfile 及測試。以下是一個
說明性的合約 `POST /chat` 其 `{"message":"...","conversation_id":"..."}`.
**該端點只是設計提案；ARM 範本並未實作它。.**

驗證本文類型/限制，從驗證取得使用者身份，執行
對話擁有權檢查、設定要求逾時，並傳回有意義的錯誤碼。
不要將 HTTP 失敗或空白回覆視為成功的代理結果。

### 3. 實作基礎資料及資料擷取

ARM 範本不會建立搜尋索引。以下是一段 **參考 JSON
片段，可按需要改編至自己的索引定義**, 並非儲存庫內現有的檔案：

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

設定檔會將向量欄位連結至其演算法。維度必須與
實際嵌入輸出 (相符；此 `ada-002` 部署的維度為 1536)。如使用 Python 進行檢索，
請使用 `azure.search.documents.models.VectorizedQuery` 而非缺少向量查詢類型的不完整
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

建立獨立的資料擷取實作，並：

1. 授權上載存取，並驗證內容類型及大小。
2. 使用經驗證的 SDK 呼叫讀取私人 Blob。私人 Blob URL 本身
   並 <strong>非</strong> Document Intelligence 可讀取的輸入；請傳送已下載的位元組，使用
   `AnalyzeDocumentRequest(bytes_source=...)` ，或先審查存取要求，再使用權限範圍適當、
   有效期短的 SAS。
3. 擷取文字、將文字分塊至符合嵌入限制，並產生嵌入。
4. 建立穩定且有效的文件索引鍵，並上載具有相符向量的文字區塊。
5. 檢查每份文件的索引結果、處理重試，並更新或/刪除過時資料。

不要將任意使用者索引鍵/值插入 OData 篩選器。只允許列出的欄位，
驗證值類型，並逸出字串引號。布林值及數值篩選器需要
具類型的常值，而非加上引號的字串。

### 4. 網頁資料基礎

**Bing Search v7 已於 2025 年 8 月 11 日退役.** 舊有 `Microsoft.Bing/accounts`
資源及 `api.bing.microsoft.com/v7.0/search` 範例並非受支援的
實作途徑。請評估 Microsoft Foundry 目前支援的資料基礎整合，以及
其 SDK、權限、計費和引用要求；此處並未實作任何相關功能。
它並非已退役端點的直接替代品。

### 5. 加入遙測及評估

建立 Application Insights 並不會自動監測程式碼。建立新應用程式時，請使用受支援的 Azure Monitor
OpenTelemetry 監測方式，在服務之間傳遞追蹤
上下文，並避免記錄客戶提示、文件或密碼。
截短查詢並 <strong>不會</strong> 將其匿名化。

量度要求時長、路由/工具故障、檢索相關性、引用
正確性、Token 用量及拒絕作答情況。將庫存標準答案和/政策事實
一併儲存於評估案例中：評分器無法單憑問題和答案
可靠地判斷事實準確性。

評分器部署並不是評估執行器。請實作有版本控制的評分準則、
結構化輸出/結構驗證、分數範圍檢查、傳輸故障計數，
以及經人工審查的案例。請將未完成的/錯誤案例分開報告；不要將
它們轉換成成功評分，亦不要默默將其當成零品質的模型回應納入。

同樣，少量關鍵字檢查也不代表已獲安全認證。HTTP
要求失敗、缺少測試策略或空白回覆，都必須令測試結果變成「無法判定」或 **「失敗」，
而**, 非得出「100% 安全」的分數。聲稱已達到生產就緒狀態前，請使用合適的
工具及人工審查，並進行獲授權的測試。

### 6. 部署應用程式

建立自己的原始碼目錄、清單、測試、容器登錄及映像檔提取
權限。以已建置的映像檔取代佔位項目，並更新入口/探測，
使其符合各應用程式的監聽連接埠。在 Bicep 中設定執行階段環境變數，
或明確使用 azd 支援的環境對應方式。

不存在通用的 `config` 字典可放在 azd 服務之下，並自動
建立執行階段環境變數。 `azd env set` 只會更改
明確使用這些值的資源。此腳手架並未實作 Canary、多區域清單或微調掛接點。
此腳手架並未實作 Canary、多區域清單或微調掛接點。

## 實用設計練習

以下是 <strong>架構練習</strong>, 並非聲稱提供可執行的零售入門程式碼。

### 練習 1：驗證界線

**起點:** 中的三個檔案 `retail-multiagent-arm-template/`.
**目標:** 區分佈建與應用程式功能。
開啟 `azuredeploy.json`，找出兩個容器映像檔及其 `targetPort` 值，
然後列出儲存庫中缺少的應用程式元件。

**成功準則 / 答案應指出:** 兩個映像檔都是監聽連接埠 80 的 hello-world 佔位項目；
代理、聊天 UI、路由器處理常式、索引/資料擷取、評估器及掃描器
均不存在。佔位項目的根路徑要求成功，並不能驗證 `/chat`.
**常見問題:** 將 `retail-router` 等資源名稱誤當作可運作的程式碼。

### 練習 2：追蹤向量設定

**起點:** 以上的索引 JSON。
**目標:** 了解欄位 → 設定檔 → 演算法之間的關係。
識別改用輸出維度不同的嵌入模型時，需要更改哪些值，然後檢查
函式。 `retrieve` 函式。

**成功準則 / 答案應指出:** 將欄位 `dimensions` 改為實際向量長度；
並讓 `vectorSearchProfile` 與已宣告的設定檔及其演算法保持一致；
查詢 `fields` 必須指定向量欄位。更換嵌入模型時，請重新產生現有文件的向量。
更換嵌入模型時，請重新產生現有文件的向量。
**常見問題:** 只更改模型名稱，卻保留不相容的向量。

### 練習 3：定義故障測試

**起點:** 職責表。
**目標:** 防止錯誤地判定成功。
撰寫庫存 API 無法使用、搜尋索引沒有相符文件，以及評估要求傳回 HTTP 503 時的
預期行為。

**成功準則 / 答案應指出:** 不得捏造庫存數值；缺少上下文時，須明確拒絕作答或
轉交處理；評估須回報傳輸失敗，
而非判定品質或安全測試通過。建立應用程式時，請加入可執行的測試。
**常見問題:** 捕捉所有例外，然後以空白答案繼續處理。

## 成本、疑難排解及清理

- 即使搜尋索引為空、應用程式仍是佔位項目，基礎架構仍會持續產生費用。
  請參考目前的區域價格；「最低配置」或多區域都不代表免費。
- Token 成本視乎模型、已快取/及未快取輸入、輸出，以及部署 SKU 而定。
  只有在實測工作負載及品質結果證明合理時，路由才有助節省成本；
  不能保證節省固定的 60–80%。
- 佈建前請檢查模型供應情況及配額；並分辨權限、
  部署名稱、區域、模型版本及 API 版本錯誤。
- 請勿執行不存在的 `setup-data.sh`、評估器 CLI 或 `pytest tests/` 指令。
  其實作工作屬於你的開發待辦事項。
- 此腳手架僅支援 ARM：請遵循其
  [驗證及清理指示](retail-multiagent-arm-template/README.md).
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
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->