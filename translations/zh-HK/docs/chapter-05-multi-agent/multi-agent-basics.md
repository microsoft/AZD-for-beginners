# 多代理程式入門——部署你的第一個協作式 AI 系統

**章節導覽:**
- **📚 課程首頁**: [AZD For Beginners](../../README.md)
- **📖 目前章節**: 第 5 章：多代理程式 AI 解決方案
- **⬅️ 上一章**: [第 4 章：基礎架構](../chapter-04-infrastructure/README.md)
- **➡️ 下一章**: [協作模式](../chapter-06-pre-deployment/coordination-patterns.md)

> 指令指南已根據已發布的 `azd 1.37.2` 參考資料核對。未有執行雲端部署。

## 簡介

在前幾章中，你部署了一個應用程式，而在第 2 章中，你部署了一個 AI 代理程式。本課程會帶你更進一步：部署一個 <strong>多代理程式系統</strong>, 由多個專門代理程式協同合作，解決任何單一代理程式都難以獨自妥善處理的問題。

對初學者來說，好消息是： **你不需要使用新指令.** 多代理程式解決方案仍然是一個 azd 專案。你仍會 `azd init`, `azd up`、測試及 `azd down`——完全沿用你已熟悉的工作流程。改變的是應用程式內部的 <em>架構</em> 。

## 學習目標

完成本課程後，你將能夠：
- 了解「多代理程式」的意思，以及何時值得承擔額外的複雜性
- 識別多代理程式系統中的常見角色 (協調者 + 專家代理程式)
- 部署一個真正可運作的多代理程式範本，並 `azd up`
- 了解支援多代理程式應用程式的 Azure 資源
- 了解如何安全地驗證、自訂及拆除解決方案

## 學習成果

完成本課程後，你將能夠：
- 說明單一代理程式與多代理程式系統之間的分別
- 選擇使用配備工具的單一代理程式，還是真正的多代理程式設計
- 使用 azd 端到端部署及測試多代理程式範本
- 識別每個代理程式的執行位置及彼此的通訊方式
- 清理所有資源，以免持續產生費用

---

## 甚麼是多代理程式系統？

單一 AI 代理程式是一個模型，配有一組指示和 (（可選的）) 一些工具。這很適合處理目標明確的任務。但任務愈來愈複雜——先研究，再撰寫，然後編輯，最後查核事實——把所有內容都塞進一個提示，會令代理程式變慢、可靠性降低，也更難除錯。

一個 <strong>多代理程式系統</strong> 會把工作分配給各自擅長一項工作的專家代理程式，並由協調者統籌：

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

### 你一定會見到的兩種角色

| 角色 | 工作 | 例子 |
|------|-----|---------|
| <strong>協調者</strong> | 決定 <em>下一步該做甚麼</em> 並在代理程式之間分派工作 | 「先研究，再撰寫，然後編輯」 |
| <strong>專家代理程式</strong> | 專注處理一項工作並傳回結果 | 只負責蒐集資料的「研究員」 |

### 你真的需要多個代理程式嗎？

由簡單開始。只有在以下情況之一成立時，才考慮使用多代理程式 <strong>才</strong> 值得採用：

- ✅ 任務有 <strong>不同階段</strong> 並且各階段適合採用不同指示 (研究 vs. 撰寫 vs. 審閱)
- ✅ 你希望專家代理程式 <strong>並行執行</strong> 以節省時間
- ✅ 不同步驟需要 <strong>不同工具或資料來源</strong>
- ✅ 你需要每個步驟都能 <strong>獨立測試及除錯</strong>

如果你的任務只是回答單一問題，或進行簡單的工具呼叫，那麼使用 <strong>配備工具的單一代理程式</strong> (第 2 章) 會更簡單、成本更低，也更容易操作。

> **初學者提示:** 「代理程式愈多」不代表「愈好」。每個代理程式都會增加延遲、成本，以及一項需要監察的新事物。只有在問題明確可分拆成不同部分時，才增加代理程式。

---

## 在 Azure 上建置多代理程式系統的兩種方式

| 方法 | 內容 | 最適合 |
|----------|-----------|----------|
| **單一代理程式 + 工具** | 一個會呼叫函式/工具的 Foundry 代理程式 | 簡單工作流程、入門用途 |
| <strong>多個協作代理程式</strong> | 由協調者統籌的多個代理程式 | 不同階段、並行工作、專業分工 |

本課程會使用 <strong>現成範本</strong>, 介紹第二種方法，讓你在自行建置之前，先看看真正運作中的多代理程式系統。

---

## 實作：部署可運作的多代理程式應用程式

我們會部署 **Contoso Creative Writer**, 這是 Azure 官方範例，會協調研究、產品、撰寫及編輯代理程式來產生文章。繼續之前，請查看 [範例的先決條件及費用](https://github.com/Azure-Samples/contoso-creative-writer#azure-account-requirements)：此範例需要模型配額、Azure AI Search、Bing Grounding 存取權、Python、Docker，以及相容 Bash 的掛鈎。模型及區域是否可用取決於你的訂用帳戶；選擇特定區域並不保證部署成功。

### 步驟 1：初始化範本

```bash
# Create a working folder
mkdir creative-writer && cd creative-writer

# Initialize from the official multi-agent template
azd init --template Azure-Samples/contoso-creative-writer .
```

> 你隨時可以在以下位置瀏覽更多多代理程式範本： [Awesome AZD AI gallery](https://azure.github.io/awesome-azd/?tags=ai)。其他適合初學者的選項包括 `get-started-with-ai-agents` 和 `azure-ai-travel-agents`.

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

### 步驟 4：預覽，然後部署

```bash
# See what will be created before spending anything (recommended)
azd provision --preview

# Provision infrastructure and deploy all agents in one step
azd up
```

`azd up` 會提示你設定缺少的訂用帳戶及區域設定，然後佈建資源並部署應用程式。預覽不會預留配額，也不保證部署成功；範本掛鈎在佈建預覽期間仍可能執行，所以請先檢查掛鈎。若要延長 azd 等待每項 <strong>服務部署</strong> (而非模型佈建):

```bash
azd deploy --timeout 1800
```

逾時只會停止 azd 的等待，不會取消 Azure 中的部署。重試之前，請先檢查資源狀態。

> **費用及容量注意事項:** 多代理程式應用程式會部署會消耗配額並產生費用的 AI 模型。如果 `azd up` 因模型配額而失敗，請參閱 [AI 疑難排解](../chapter-07-troubleshooting/ai-troubleshooting.md) 了解區域及配額的解決方法，並參閱第 6 章 [容量規劃](../chapter-06-pre-deployment/capacity-planning.md).

---

## 了解你部署了甚麼

像這樣的典型多代理程式應用程式會佈建一組 Azure 資源，直接對應上方圖表中的各項職責：

| 資源 | 用途 |
|----------|----------------|
| **Microsoft Foundry / 模型** | 託管各代理程式使用的語言模型 |
| **Azure AI Search** | 為研究員代理程式提供可供搜尋的依據資料 |
| **Container Apps** (或 App Service) | 託管協調者及代理程式程式碼 |
| **Cosmos DB** (部分範例會使用) | 儲存共用狀態/在代理程式之間傳遞的記憶體 |
| **Application Insights** | 追蹤要求 <em>跨越</em> 多個代理程式，讓你能夠除錯整個流程 |

### 代理程式如何互相溝通

在大部分 azd 多代理程式範例中， <strong>協調者會在你的應用程式程式碼中執行</strong> (例如使用 Semantic Kernel 或 Microsoft Agent Framework 等架構)。協調者會依次呼叫各個專家代理程式，傳遞結果，並組合最終答案。代理程式會透過以下方式共用上下文：

- **函式/工具呼叫** ——協調者呼叫專家代理程式並取得結果
- <strong>共用記憶體</strong> ——資料庫 (通常是 Cosmos DB) 會儲存兩個代理程式都能讀取的狀態
- **訊息/事件** ——若要減少耦合，代理程式可透過佇列或 Service Bus 溝通

> **這對除錯有甚麼幫助:** 由於每個步驟都是獨立的，Application Insights 會顯示 <em>哪個</em> 代理程式運行緩慢或發生故障。這正是把工作分配給不同代理程式的一個重要原因。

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

然後開啟來自 `azd show` 的應用程式 URL，並要求它撰寫一篇短文。使用範例的偵錯檢視來檢查代理程式工作流程。只有在範例有設定檢測並關聯追蹤資料時，Application Insights 交易搜尋才會顯示個別步驟；azd 不會自動加入代理程式追蹤跨度。

**成功準則:**
- ✅ `azd show` 會列出可連線的端點
- ✅ 要求會產生明顯經過多個階段處理的結果
- ✅ 偵錯檢視會顯示多個代理程式步驟；如果已啟用追蹤，請在資料匯入後確認相應的遙測資料

---

## 自訂：新增或調整代理程式

由於每個代理程式都只是指示加工具，因此自訂起來並不困難：

1. <strong>在範本中尋找代理程式定義</strong> 的位置 (通常是 `prompts/`, `agents/`，或 `*.prompty` 一組檔案).
2. <strong>微調代理程式的指示</strong> ——例如，要求編輯代理程式遵循特定語氣或字數限制。
3. <strong>只重新部署程式碼</strong> (基礎架構不變):

   ```bash
   azd deploy
   ```

若要進一步探索你的 <em>自有</em> Foundry 代理程式專案，請在另一個空目錄中使用 AZD 1.37.0+ 的 GA 套件：

```bash
azd ext install microsoft.foundry
azd ai agent init
azd up
azd ai agent invoke      # test, with response timing
```

請參閱 [GA 託管代理程式操作指南](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) 了解 Agent Inspector 本機測試、遠端程式碼部署及清理責任。 [AZD AI CLI 參考資料](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) 亦介紹獨立的評估擴充功能、最佳化及代理程式刪除。

---

## 清理

多代理程式應用程式會執行多項收費服務。完成後請拆除所有資源：

```bash
# Review the resources and confirm deletion interactively
azd down
```

刪除具破壞性。對於可棄用的實驗環境， `azd down --force --purge` 會略過刪除作業及受支援的軟刪除清除確認；在支援的情況下，清除操作不可復原，而且可能受清除保護阻止。軟刪除涉及的是資源恢復/時的名稱重用問題，並不代表一定會持續產生費用。清理後請檢查保留的資源及帳單。

如果你亦曾針對現有 Foundry 專案初始化託管代理程式， `azd down` 會保留該專案的代理程式及其他資源。請只移除由你擁有且不需要的資源。若 AZD 環境建立了新的 Foundry 專案， `azd down` 則會刪除資源群組及其中的所有內容。

---

## 關於正式環境多代理程式系統的補充說明

本儲存庫中的 [Retail Multi-Agent Solution](../../examples/retail-scenario.md) 是一份 <strong>架構藍圖</strong>, ，而非一鍵部署範本——它說明正式零售系統 <em>會如何</em> 建置 (，並明確指出完整建置需要投入大量工作)。請先在此部署可運作的範例， <em>之後</em> 再把它當作設計參考。若要了解正式環境的相關事項， (包括韌性、成本、監察及治理)，請繼續閱讀 [第 8 章：正式環境 AI 實務](../chapter-08-production/production-ai-practices.md).

---

## 摘要

- 多代理程式系統會把工作分配給多個專家代理程式，並由協調者統籌。
- 只有在任務有明確階段、需要並行處理，或各步驟需要不同工具時才採用；否則請優先使用單一代理程式。
- azd 工作流程維持不變： `azd init` → `azd up` → 測試 → `azd down`.
- 像 `contoso-creative-writer` 這樣的實用範本，讓你今天就能查看並自訂可運作的多代理程式應用程式。
- 跨代理程式的 Application Insights 追蹤，是多代理程式設計最重要的實際優勢之一。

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
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->