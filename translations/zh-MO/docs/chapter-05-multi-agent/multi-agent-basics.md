# 多代理程式入門－部署您的首個協同運作 AI 系統

**章節導覽:**
- **📚 課程首頁**: [AZD For Beginners](../../README.md)
- **📖 目前章節**: 第 5 章－多代理程式 AI 解決方案
- **⬅️ 上一章**: [第 4 章：基礎設施](../chapter-04-infrastructure/README.md)
- **➡️ 下一章**: [協調模式](../chapter-06-pre-deployment/coordination-patterns.md)

> 命令指引已根據已發布的 `azd 1.37.2` 參考資料核對。未執行雲端部署。

## 簡介

在之前的章節中，您部署了一個應用程式；而在第 2 章，您部署了一個 AI 代理程式。本課程將帶您更進一步：部署一個 <strong>多代理程式系統</strong>, 由多個專門代理程式協同合作，解決單一代理程式難以獨力處理的問題。

對初學者來說，好消息是： **您不需要學習新的命令.** 多代理程式解決方案仍然是一個 azd 專案。您會 `azd init`, `azd up`、測試及 `azd down`——工作流程完全跟您已熟悉的一樣。改變的是應用程式內部的 <em>架構</em> 。

## 學習目標

完成本課程後，您將能夠：
- 了解「多代理程式」的意思，以及何時值得承受額外的複雜性
- 辨識多代理程式系統中的常見角色 (協調器 + 專門代理程式)
- 部署一個真實可用的多代理程式範本，並使用 `azd up`
- 了解支援多代理程式應用程式的 Azure 資源
- 懂得如何安全地驗證、自訂及拆除解決方案

## 學習成果

完成本課程後，您將能夠：
- 說明單一代理程式與多代理程式系統之間的差異
- 選擇使用配備工具的單一代理程式，還是真正的多代理程式設計
- 使用 azd 從頭到尾部署及測試多代理程式範本
- 辨識各代理程式的執行位置及其通訊方式
- 清理所有資源以避免持續產生費用

---

## 甚麼是多代理程式系統？

單一 AI 代理程式由一個模型及一組指示組成，並 (可選擇) 配備一些工具。這很適合處理範圍明確的任務。但隨著任務變得複雜——先研究、再撰寫、再編輯，最後查核事實——把所有事情塞進一個提示中，會令代理程式速度變慢、可靠性降低，也更難除錯。

多 <strong>代理程式系統</strong> 會將工作拆分給各自擅長一項工作的專門代理程式，再由協調器統籌：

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

### 您必定會看到的兩種角色

| 角色 | 工作 | 例子 |
|------|-----|---------|
| <strong>協調器</strong> | 決定 <em>下一步要做甚麼</em> 並在各代理程式之間分配工作 | 「先研究，再撰寫，然後編輯」 |
| <strong>專門代理程式</strong> | 專注處理一項工作並返回結果 | 只負責蒐集事實的「研究員」 |

### 您真的需要多個代理程式嗎？

由簡單做起。只有在以下情況之一成立時，才考慮使用多代理程式： <strong>只有</strong> 在以下情況之一成立時：

- ✅ 任務有 <strong>明確的階段</strong> 而不同階段適合使用不同指示 (研究 vs. 撰寫 vs. 審閱)
- ✅ 您希望專門代理程式 <strong>並行執行</strong> 以節省時間
- ✅ 不同步驟需要 <strong>不同工具或資料來源</strong>
- ✅ 您需要每個步驟都能 <strong>獨立測試及除錯</strong>

如果您的任務只是回答單一問題或呼叫簡單工具，使用配備工具的 <strong>單一代理程式</strong> (第 2 章) 會更簡單、更便宜，也更容易操作。

> **初學者提示:** 「代理程式越多」不等於「越好」。每增加一個代理程式，都會增加延遲、成本，以及一項需要監察的事項。只有在問題明確分成不同部分時，才增加代理程式。

---

## 在 Azure 上建置多代理程式系統的兩種方式

| 方法 | 內容 | 最適合 |
|----------|-----------|----------|
| **單一代理程式 + 工具** | 一個可呼叫函式的 Foundry 代理程式/工具 | 簡單工作流程、入門 |
| <strong>多個協同運作的代理程式</strong> | 多個代理程式加上一個協調器 | 明確的階段、並行工作、專門分工 |

本課程會使用一個 <strong>現成範本</strong>, 介紹第二種方法，讓您在自行建置之前，先看看真實的多代理程式系統如何運作。

---

## 實作：部署可運作的多代理程式應用程式

我們將部署 **Contoso Creative Writer**, 這是一個官方 Azure 範例，會協調研究、產品、撰寫及編輯代理程式來產生文章。繼續之前，請先查看 [範例的先決條件及費用](https://github.com/Azure-Samples/contoso-creative-writer#azure-account-requirements)：此範例需要模型配額、Azure AI Search、Bing Grounding 存取權、Python、Docker 及相容 Bash 的 hook。模型和區域的供應情況取決於您的訂閱；選擇特定區域並不保證部署成功。

### 步驟 1：初始化範本

```bash
# Create a working folder
mkdir creative-writer && cd creative-writer

# Initialize from the official multi-agent template
azd init --template Azure-Samples/contoso-creative-writer .
```

> 您隨時都可以在以下位置瀏覽更多多代理程式範本： [Awesome AZD AI gallery](https://azure.github.io/awesome-azd/?tags=ai)。其他適合初學者的選項包括 `get-started-with-ai-agents` 及 `azure-ai-travel-agents`.

### 步驟 2：驗證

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

### 步驟 4：先預覽，再部署

```bash
# See what will be created before spending anything (recommended)
azd provision --preview

# Provision infrastructure and deploy all agents in one step
azd up
```

`azd up` 會提示您填寫缺少的訂閱及區域設定，然後佈建資源並部署應用程式。預覽不會預留配額，也不保證部署成功；佈建預覽期間，範本 hook 仍可能執行，因此請先檢查 hook。若要延長 azd 等候每個 <strong>服務部署</strong> (而非模型佈建):

```bash
azd deploy --timeout 1800
```

逾時只會停止 azd 等候，不會取消 Azure 中的部署。重試前請先檢查資源狀態。

> **費用及容量提示:** 多代理程式應用程式會部署消耗配額並產生費用的 AI 模型。如果 `azd up` 因模型配額而失敗，請參閱 [AI 疑難排解](../chapter-07-troubleshooting/ai-troubleshooting.md) 了解區域及配額的解決方法，並參閱第 6 章 [容量規劃](../chapter-06-pre-deployment/capacity-planning.md).

---

## 了解您部署的內容

這類多代理程式應用程式通常會佈建一組 Azure 資源，並直接對應到上方圖示中的各項職責：

| 資源 | 用途 |
|----------|----------------|
| **Microsoft Foundry / 模型** | 託管各代理程式使用的語言模型 |
| **Azure AI Search** | 為研究員代理程式提供可搜尋的佐證資料 |
| **Container Apps** (或 App Service) | 託管協調器及代理程式程式碼 |
| **Cosmos DB** (在某些範例中) | 儲存共用狀態/在代理程式之間傳遞的記憶體 |
| **Application Insights** | 追蹤請求 <em>跨</em> 代理程式的流程，方便您除錯 |

### 代理程式如何互相通訊

在大多數 azd 多代理程式範例中， <strong>協調器會在您的應用程式程式碼中執行</strong> (例如使用 Semantic Kernel 或 Microsoft Agent Framework 等架構)。協調器會依次呼叫各個專門代理程式、傳遞結果，並組合最終答案。代理程式會透過以下方式共用內容：

- **函式/工具呼叫** — 協調器呼叫專門代理程式並取得結果
- <strong>共用記憶體</strong> — 資料庫 (通常是 Cosmos DB) 儲存兩個代理程式都能讀取的狀態
- **訊息/事件** — 為減少耦合，代理程式會透過佇列或 Service Bus 通訊

> **這對除錯的重要性:** 由於每個步驟都各自獨立，Application Insights 會顯示 <em>哪個</em> 代理程式速度較慢或失敗。這正是最初將工作拆分給不同代理程式的一個重要原因。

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

接著，開啟以下位置的應用程式 URL： `azd show` 並要求它撰寫一篇短文。使用範例的除錯檢視來檢查代理程式工作流程。只有在範例有加入檢測並關聯追蹤資料時，Application Insights 交易搜尋才會顯示個別步驟；azd 不會自動加入代理程式追蹤跨度。

**成功準則:**
- ✅ `azd show` 列出可連線的端點
- ✅ 請求會產生明確經過多個階段的結果
- ✅ 除錯檢視會顯示多個代理程式步驟；如果已啟用追蹤，請在資料擷取後驗證相應的遙測資料

---

## 自訂：新增或調整代理程式

由於每個代理程式都只是指示加上工具，因此自訂起來並不難：

1. <strong>在範本中找到代理程式定義</strong> 的位置 (通常是 `prompts/`, `agents/`，或 `*.prompty` 一組檔案).
2. <strong>調整代理程式的指示</strong> — 例如，指示編輯代理程式採用特定語氣或遵守字數限制。
3. <strong>只重新部署程式碼</strong> (基礎設施並沒有改變):

   ```bash
   azd deploy
   ```

若要進一步建置您自己的 <em>專屬</em> Foundry 代理程式專案，請在另一個空目錄中使用 AZD 1.37.0+ 的 GA 套件：

```bash
azd ext install microsoft.foundry
azd ai agent init
azd up
azd ai agent invoke      # test, with response timing
```

請參閱 [GA 託管代理程式操作指南](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) 了解 Agent Inspector 本機測試、遠端程式碼部署及清理資源的責任歸屬。 [AZD AI CLI 參考資料](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) 亦涵蓋獨立的評估擴充功能、最佳化及代理程式刪除。

---

## 清理

多代理程式應用程式會執行多項會產生費用的服務。完成後，請拆除所有資源：

```bash
# Review the resources and confirm deletion interactively
azd down
```

刪除作業具破壞性。若是可棄置的實驗環境， `azd down --force --purge` 會略過刪除操作及其支援的軟刪除清除確認；在支援清除的情況下，清除作業不可逆，而且可能受清除保護限制。軟刪除涉及的是資源復原及名稱重用問題，本身並不能證明仍會產生費用。請在清理後檢查是否有保留的資源及相關帳單。/，而非本身就能證明仍會產生費用。請在清理後檢查是否有保留的資源及相關帳單。

如果您也曾使用現有的 Foundry 專案初始化託管代理程式， `azd down` 會保留該專案的代理程式及其他資源。請只移除由您另行擁有且不需要的資源。若是由其 AZD 環境建立的新 Foundry 專案， `azd down` 則會刪除資源群組及其中所有項目。

---

## 關於正式環境多代理程式系統的說明

本儲存庫中的 [Retail Multi-Agent Solution](../../examples/retail-scenario.md) 是一份 <strong>架構藍圖</strong>, 而非一個命令即可部署的範本——它說明正式環境零售系統 <em>將會</em> 如何建置 (並明確指出完整建置需要投入大量工作)。請在此部署並運行範例之後，將其作為設計參考 <em>之後</em> 。如需了解正式環境的考量事項 (韌性、成本、監控、治理)，請繼續閱讀 [第 8 章：正式環境 AI 實務](../chapter-08-production/production-ai-practices.md).

---

## 摘要

- 多代理程式系統會將工作拆分給多個專門代理程式，並由協調器統籌。
- 只有在任務有明確階段、可並行處理，或每個步驟需要不同工具時才使用；否則請選擇單一代理程式。
- azd 工作流程不變： `azd init` → `azd up` → 測試 → `azd down`.
- 像 `contoso-creative-writer` 這樣的真實範本，能讓您立即查看及自訂可運作的多代理程式應用程式。
- 跨代理程式的 Application Insights 追蹤，是多代理程式設計最重要的實際優勢之一。

---

## 🔗 導覽

| 方向 | 課程 |
|-----------|--------|
| <strong>上一章</strong> | [第 4 章：基礎設施](../chapter-04-infrastructure/README.md) |
| <strong>下一章</strong> | [協調模式](../chapter-06-pre-deployment/coordination-patterns.md) |

## 📖 相關資源

- [AI 代理程式指南](../chapter-02-ai-development/agents.md)
- [協調模式](../chapter-06-pre-deployment/coordination-patterns.md)
- [正式環境 AI 實務](../chapter-08-production/production-ai-practices.md)
- [AI 疑難排解](../chapter-07-troubleshooting/ai-troubleshooting.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->