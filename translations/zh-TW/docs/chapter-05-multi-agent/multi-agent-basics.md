# 多代理程式入門－部署你的第一個協作式 AI 系統

**章節導覽:**
- **📚 課程首頁**: [AZD 初學者指南](../../README.md)
- **📖 目前章節**: 第 5 章－多代理程式 AI 解決方案
- **⬅️ 上一章**: [第 4 章：基礎架構](../chapter-04-infrastructure/README.md)
- **➡️ 下一章**: [協作模式](../chapter-06-pre-deployment/coordination-patterns.md)

> 命令指引已依據已發布的 `azd 1.37.2` 參考資料進行審查。未執行雲端部署。

## 簡介

在前面的章節中，你已部署單一應用程式，也在第 2 章部署了單一 AI 代理程式。本課程將帶你更進一步：部署一個 <strong>多代理程式系統</strong>, 由多個專門代理程式協同合作，解決任何單一代理程式都難以獨自妥善處理的問題。

對初學者來說，好消息是： **你不需要學新的命令.** 多代理程式解決方案仍然是 azd 專案。你仍然會 `azd init`, `azd up`、測試，以及 `azd down`——完全沿用你已熟悉的工作流程。改變的是應用程式內部的 <em>架構</em> 。

## 學習目標

完成本課程後，你將能夠：
- 了解「多代理程式」的意義，以及何時值得承擔額外的複雜度
- 辨識多代理程式系統中的常見角色 (協調器 + 專家代理程式)
- 部署一個真實可用的多代理程式範本，並使用 `azd up`
- 了解支援多代理程式應用程式的 Azure 資源
- 知道如何安全地驗證、自訂及拆除解決方案

## 學習成果

完成本課程後，你將能夠：
- 說明單一代理程式與多代理程式系統之間的差異
- 選擇使用具備工具的單一代理程式，或真正的多代理程式設計
- 使用 azd 從頭到尾部署並測試多代理程式範本
- 辨識各代理程式的執行位置及彼此的通訊方式
- 清除所有資源，避免持續產生費用

---

## 什麼是多代理程式系統？

單一 AI 代理程式是由一個模型、一組指示，以及 (視需要提供的) 一些工具所組成。這適合處理目標明確的工作。但當任務變得複雜，例如先研究、再撰寫、接著編輯，最後查證事實時，把所有內容塞進一個提示詞會讓代理程式變慢、可靠性降低，也更難偵錯。

一個 <strong>多代理程式系統</strong> 會將工作拆分給各自擅長一項工作的專家代理程式，再由協調器統籌：

```mermaid
graph TD
    User([User request]) --> Orchestrator[Orchestrator Agent<br/>Plans and routes the work]
    Orchestrator --> Researcher[Researcher Agent<br/>Gathers facts]
    Orchestrator --> Writer[Writer Agent<br/>Drafts content]
    Orchestrator --> Editor[Editor Agent<br/>Reviews and refines]
    Researcher --> Orchestrator
    Writer --> Orchestrator
    Editor --> Orchestrator
    Orchestrator --> Result([Final answer])
```

### 你一定會看到的兩種角色

| 角色 | 工作內容 | 範例 |
|------|-----|---------|
| <strong>協調器</strong> | 決定 <em>接下來要做什麼</em> 並在代理程式之間分派工作 | 「先研究，再撰寫，然後編輯」 |
| <strong>專家代理程式</strong> | 專注完成一項工作並回傳結果 | 只負責蒐集事實的「研究員」 |

### 你真的需要多個代理程式嗎？

從簡單的做法開始。只有在以下任一情況成立時，才考慮採用多代理程式 <strong>設計</strong> ：

- ✅ 任務包含 <strong>不同階段</strong> 且不同階段適合採用不同指示 (研究 vs. 撰寫 vs. 審查)
- ✅ 你希望專家代理程式 <strong>平行執行</strong> 以節省時間
- ✅ 不同步驟需要 <strong>不同的工具或資料來源</strong>
- ✅ 你需要讓每個步驟都能 <strong>獨立測試與偵錯</strong>

如果你的任務只是單一問答或簡單的工具呼叫，那麼使用 <strong>具備工具的單一代理程式</strong> (第 2 章) 會更簡單、成本更低，也更容易操作。

> **初學者提示:** 「更多代理程式」不代表「更好」。每個代理程式都會增加延遲、成本，以及一項需要監控的項目。只有在問題明確可拆分時，才加入代理程式。

---

## 在 Azure 上建置多代理程式系統的兩種方式

| 方法 | 說明 | 適用情境 |
|----------|-----------|----------|
| **單一代理程式 + 工具** | 一個會呼叫函式的 Foundry 代理程式/工具 | 簡單工作流程、入門使用 |
| <strong>多個協調合作的代理程式</strong> | 多個代理程式搭配一個協調器 | 不同階段、平行工作、專業分工 |

本課程將使用 <strong>現成範本</strong>, 介紹第二種方法，讓你在自行建置之前，先看看實際運作中的多代理程式系統。

---

## 實作：部署可運作的多代理程式應用程式

我們將部署 **Contoso Creative Writer**, 這是 Microsoft 官方 Azure 範例，會協調研究、產品、撰寫與編輯代理程式來產生文章。繼續之前，請先查看 [範例的先決條件與費用](https://github.com/Azure-Samples/contoso-creative-writer#azure-account-requirements)：範例需要模型配額、Azure AI Search、Bing Grounding 存取權、Python、Docker，以及相容 Bash 的掛鉤。模型與區域的可用性取決於你的訂用帳戶；選擇特定區域並不保證部署成功。

### 步驟 1：初始化範本

```bash
# Create a working folder
mkdir creative-writer && cd creative-writer

# Initialize from the official multi-agent template
azd init --template Azure-Samples/contoso-creative-writer .
```

> 你也可以隨時在以下位置瀏覽更多多代理程式範本： [Awesome AZD AI 資源庫](https://azure.github.io/awesome-azd/?tags=ai)。其他適合初學者的選項包括 `get-started-with-ai-agents` 和 `azure-ai-travel-agents`.

### 步驟 2：驗證身分

```bash
# Required for azd workflows
azd auth login

# Also required by this sample's Azure CLI hooks
az login
```

### 步驟 3：檢查環境

```bash
# init normally creates/selects an environment; confirm it before proceeding
azd env list
# Only if you need an additional environment:
# azd env new dev
```

### 步驟 4：預覽後再部署

```bash
# See what will be created before spending anything (recommended)
azd provision --preview

# Provision infrastructure and deploy all agents in one step
azd up
```

`azd up` 會提示你設定缺少的訂用帳戶與區域設定，接著佈建資源並部署應用程式。預覽不會保留配額，也不保證部署成功；佈建預覽期間仍可能執行範本掛鉤，因此請先檢查掛鉤內容。若要延長 azd 等待每個 <strong>服務部署</strong> (（而非模型佈建）):

```bash
azd deploy --timeout 1800
```

逾時只會停止 azd 的等待，不會取消 Azure 中的部署。再次嘗試之前，請先檢查資源狀態。

> **費用與容量注意事項:** 多代理程式應用程式會部署 AI 模型，這些模型會消耗配額並產生費用。如果 `azd up` 因模型配額而失敗，請參閱 [AI 疑難排解](../chapter-07-troubleshooting/ai-troubleshooting.md) 以解決區域與配額問題，並參閱第 6 章 [容量規劃](../chapter-06-pre-deployment/capacity-planning.md).

---

## 了解你部署的內容

像這樣的典型多代理程式應用程式會佈建一組 Azure 資源，這些資源與上方圖表中的職責直接對應：

| 資源 | 用途 |
|----------|----------------|
| **Microsoft Foundry / 模型** | 託管各代理程式使用的語言模型 |
| **Azure AI Search** | 提供有依據的資料供研究員代理程式搜尋 |
| **Container Apps** (或 App Service) | 託管協調器與代理程式程式碼 |
| **Cosmos DB** (部分範例會使用) | 儲存共用狀態/在代理程式之間傳遞的記憶體 |
| **Application Insights** | 追蹤跨越 <em>各個</em> 代理程式的要求，方便你偵錯整個流程 |

### 代理程式之間如何互相溝通

在大多數 azd 多代理程式範例中， <strong>協調器會在你的應用程式程式碼中執行</strong> (例如使用 Semantic Kernel 或 Microsoft Agent Framework 等架構)。協調器會依序呼叫各個專家代理程式、傳遞結果，並整理出最終答案。代理程式會透過以下方式共用脈絡：

- **函式/工具呼叫** — 協調器呼叫專家代理程式並取得結果
- <strong>共用記憶體</strong> — 資料庫 (通常是 Cosmos DB) 用來儲存兩個代理程式都能讀取的狀態
- **訊息/事件** — 若要降低耦合，代理程式可透過佇列或 Service Bus 溝通

> **這對偵錯的重要性:** 由於每個步驟都是分開的，Application Insights 能顯示 <em>哪個</em> 代理程式速度較慢或發生失敗。這是將工作拆分給不同代理程式的一個重要原因。

---

## 驗證部署

繼續之前，請確認系統確實正常運作：

```bash
# Show the deployed endpoints
azd show

# Open the app's monitoring dashboard
azd monitor

# Open Application Insights Logs (not a terminal log stream)
azd monitor --logs
```

接著開啟來自 `azd show` 的應用程式 URL，並要求產生一篇短文。使用範例的偵錯檢視來檢查代理程式工作流程。只有在範例有加入檢測並建立關聯時，Application Insights 交易搜尋才會顯示個別步驟；azd 不會自動加入代理程式追蹤跨度。

**成功標準:**
- ✅ `azd show` 列出可連線的端點
- ✅ 要求會產生明確經過多個階段的結果
- ✅ 偵錯檢視會顯示多個代理程式步驟；若已啟用追蹤，請在資料擷取後確認對應的遙測資料

---

## 自訂：新增或調整代理程式

由於每個代理程式都只是指示加上工具，因此自訂起來並不困難：

1. <strong>在範本中找出代理程式定義</strong> 範本中 (通常是 `prompts/`, `agents/`，或是 `*.prompty` 一組檔案).
2. <strong>調整代理程式的指示</strong> — 例如，要求編輯代理程式採用特定語氣或字數。
3. <strong>只重新部署程式碼</strong> (基礎架構維持不變):

   ```bash
   azd deploy
   ```

若要進一步開發你的 <em>自有</em> Foundry 代理程式專案，請在另一個空目錄中使用搭配 AZD 1.37.0+ 的 GA 套件：

```bash
azd ext install microsoft.foundry
azd ai agent init
azd up
azd ai agent invoke      # test, with response timing
```

請參閱 [GA 託管代理程式操作指南](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) 了解 Agent Inspector 本機測試、遠端程式碼部署與清理責任歸屬。 [AZD AI CLI 參考資料](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) 也涵蓋獨立的評估擴充功能、最佳化及代理程式刪除。

---

## 清理

多代理程式應用程式會執行多個計費服務。完成後請拆除所有資源：

```bash
# Review the resources and confirm deletion interactively
azd down
```

刪除會造成破壞。對於一次性的實驗環境， `azd down --force --purge` 會略過刪除作業及支援的軟刪除清除確認；在支援的情況下，清除後無法復原，且可能受到清除保護的限制。軟刪除主要涉及復原與名稱重複使用的問題，本身並不能證明仍會產生費用。請在清理後檢查保留的資源與帳單。/名稱重複使用的疑慮本身並不能證明仍會產生費用。請在清理後檢查保留的資源與帳單。

如果你也將託管代理程式初始化至現有的 Foundry 專案， `azd down` 會保留該專案中的代理程式與其他資源。請只移除你另外擁有且不需要的資源。若你使用其 AZD 環境建立了新的 Foundry 專案， `azd down` 會刪除資源群組及其中的所有內容。

---

## 關於正式環境多代理程式系統的說明

此存放庫中的 [Retail Multi-Agent Solution](../../examples/retail-scenario.md) 是一份 <strong>架構藍圖</strong>, ，而不是一鍵部署範本；它說明了正式環境的零售系統 <em>將會</em> 如何建置 (，並明確指出完整建置需要投入大量心力)。請在此部署並運作範例之後，將它作為設計參考。 <em>之後</em> 再考慮正式環境的需求 (：恢復能力、成本、監控、治理)，請接著參閱 [第 8 章：正式環境 AI 實務](../chapter-08-production/production-ai-practices.md).

---

## 摘要

- 多代理程式系統會將工作拆分給專家代理程式，再由協調器統籌。
- 只有在任務包含不同階段、需要平行處理，或各步驟需要不同工具時才使用；否則請優先選擇單一代理程式。
- azd 工作流程維持不變： `azd init` → `azd up` → 測試 → `azd down`.
- 像 `contoso-creative-writer` 這樣的真實範本，能讓你立即查看並自訂可運作的多代理程式應用程式。
- Application Insights 對代理程式的追蹤，是多代理程式設計最重要的實際優勢之一。

---

## 🔗 導覽

| 方向 | 課程 |
|-----------|--------|
| <strong>上一章</strong> | [第 4 章：基礎架構](../chapter-04-infrastructure/README.md) |
| <strong>下一章</strong> | [協作模式](../chapter-06-pre-deployment/coordination-patterns.md) |

## 📖 相關資源

- [AI 代理程式指南](../chapter-02-ai-development/agents.md)
- [協作模式](../chapter-06-pre-deployment/coordination-patterns.md)
- [正式環境 AI 實務](../chapter-08-production/production-ai-practices.md)
- [AI 疑難排解](../chapter-07-troubleshooting/ai-troubleshooting.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->