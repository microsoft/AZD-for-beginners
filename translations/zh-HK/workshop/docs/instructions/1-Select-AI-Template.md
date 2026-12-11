# 1. 選擇範本

> [!TIP]
> **完成本模組後，你將能夠:**

    - [ ] Describe what AZD templates are
    - [ ] Discover and use AZD templates for AI
    - [ ] Get started with the AI Agents template
    - [ ] **Lab 1:** AZD Quickstart in Codespaces or a dev container

---

## 1. 建築師的比喻

要 _從零開始_ 建立現代化、可供企業使用的 AI 應用程式，可能令人望而生畏。這有點像獨力一磚一瓦建造新家。沒錯，這是可以做到的! 但這並非達成理想成果最有效的方法! 

相反，我們通常會先採用現有的 _設計藍圖_, ，再與建築師合作，按個人需求加以調整。建立智能應用程式時，也應採取同樣的方法。首先，找出適合你所要解決問題的設計架構。然後與解決方案架構師合作，針對你的特定情境調整並開發解決方案。

但我們可以在哪裏找到這些設計藍圖？又如何找到願意教我們自行調整及部署這些藍圖的架構師？在這個工作坊中，我們會介紹三項技術來解答這些問題：

1. [Azure Developer CLI](https://aka.ms/azd) — 一款開源工具，加快開發人員從本機開發 (建置) 到雲端部署 (交付).
1. [Microsoft Foundry Templates](https://ai.azure.com/templates) — 標準化的開源儲存庫，包含部署 AI 解決方案架構所需的範例程式碼、基礎架構和設定檔。
1. [GitHub Copilot Agent Mode](https://code.visualstudio.com/docs/copilot/chat/chat-agent-mode) — 一個以 Azure 知識為基礎的程式編寫代理，可使用自然語言引導我們了解程式碼庫並作出修改。

有了這些工具，我們現在可以 _尋找_ 合適的範本、 _部署_ 範本以驗證其運作正常，然後 _調整_ 範本以配合我們的特定情境。讓我們深入了解它們如何運作。


---

## 2. Azure Developer CLI

以下的 [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/) (或稱 `azd`) 是一款開源命令列工具，提供一組適合開發人員使用的命令，可在 IDE (開發) 及 CI/CD (DevOps) 環境中以一致的方式運作，加快你從程式碼到雲端的旅程。

使用 `azd`，部署過程可以簡單至：

- `azd init` — 從現有的 AZD 範本初始化新的 AI 專案。
- `azd up` — 一步佈建基礎架構並部署應用程式。
- `azd monitor` — 為已部署的應用程式取得即時監察和診斷資訊。
- `azd pipeline config` — 設定 CI/CD 管線，將部署至 Azure 的流程自動化。

**🎯 | 練習**: <br/> 現在就在你目前的工作坊環境中探索 `azd` 命令列工具。環境可以是 GitHub Codespaces、開發容器，或已安裝先決條件的本機複本。先輸入以下命令，看看這個工具可以做甚麼：

```bash title="" linenums="0"
azd help
```

![流程](../../../../../translated_images/zh-HK/azd-flow.19ea67c2f81eaa66.webp)

---

## 3. AZD 範本

為了讓 `azd` 做到這一點，它需要知道要佈建的基礎架構、要強制執行的設定，以及要部署的應用程式。這正是 [AZD 範本](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates?tabs=csharp) 的用武之地。 

AZD 範本是開源儲存庫，結合了範例程式碼與部署解決方案架構所需的基礎架構及設定檔。
透過採用 _基礎架構即程式碼_ (IaC) 的方法，範本資源定義和設定便可進行版本控制 (就像應用程式原始碼一樣) — 為該專案的使用者建立可重用且一致的工作流程。

為 _你的_ 情境建立或重用 AZD 範本時，請考慮以下問題：

1. 你正在建立甚麼？→ 是否有包含該情境入門程式碼的範本？
1. 你的解決方案採用甚麼架構？→ 是否有包含所需資源的範本？
1. 如何部署你的解決方案？→ 考慮使用 `azd deploy` 及前置/後置處理掛鈎!
1. 如何進一步優化？→ 考慮使用內建監察和自動化管線!

**🎯 | 練習**: <br/> 
瀏覽 [Awesome AZD](https://azure.github.io/awesome-azd/) 範本庫，使用篩選條件探索目前提供的 250 多個範本。看看能否找到符合 _你_ 的情境需求的範本。

![程式碼](../../../../../translated_images/zh-HK/azd-code-to-cloud.2d9503d69d3400da.webp)

---

## 4. AI 應用程式範本

針對 AI 驅動的應用程式，Microsoft 提供以 **Microsoft Foundry** 和 **Foundry Agents**. 為特色的專門範本。這些範本可加快建立可用於生產環境的智能應用程式。

### Microsoft Foundry 和 Foundry Agents 範本

選擇以下其中一個範本進行部署。每個範本都可在 [Awesome AZD](https://azure.github.io/awesome-azd/) 找到，並可使用單一命令初始化。

| 範本 | 描述 | 部署命令 |
|----------|-------------|----------------|
| **[使用 RAG 的 AI 聊天](https://github.com/Azure-Samples/azure-search-openai-demo)** | 以搜尋結果為依據的聊天應用程式 | `azd init -t Azure-Samples/azure-search-openai-demo .` |
| **[開始使用 AI 代理](https://github.com/Azure-Samples/get-started-with-ai-agents)** | 由代理支援的聊天應用程式；貫穿本工作坊使用 | `azd init -t Azure-Samples/get-started-with-ai-agents .` |
| **[開始使用 AI 聊天](https://github.com/Azure-Samples/get-started-with-ai-chat)** | AI 聊天入門應用程式 | `azd init -t Azure-Samples/get-started-with-ai-chat .` |

這些範本是不同的選項：請在獨立的空目錄中初始化 <strong>一個</strong> 範本。結尾的 `.` 用於選取該目錄；在目前的 AZD 版本中省略它，會建立以範本命名的子目錄。初始化會下載專案； `azd up` 則會在你檢查先決條件、資源、區域支援和配額後執行收費部署。

### 快速入門

1. <strong>瀏覽範本</strong>: 前往 [https://azure.github.io/awesome-azd/](https://azure.github.io/awesome-azd/) 並按以下項目篩選： `AI`, `Agents`或 `Microsoft Foundry`
2. <strong>選擇範本</strong>: 選擇符合你使用情境的範本
3. <strong>初始化</strong>: 為所選範本執行 `azd init` 命令
4. <strong>部署</strong>: 執行 `azd up` 以佈建及部署

**🎯 | 練習**: <br/>
根據你的情境選擇以上其中一個範本：

- **繼續本工作坊?** → 選擇 **開始使用 AI 代理**
- **建立以搜尋結果為依據的聊天應用程式?** → 另行探索 **使用 RAG 的 AI 聊天** 範本
- **需要其他架構?** → 搜尋範本庫，並確認實際儲存庫、實作狀態及先決條件

```bash title="Initialize the workshop template in an empty directory" linenums="0"
azd init -t Azure-Samples/get-started-with-ai-agents .
azd auth login
azd up
```

> [!NOTE]
> <strong>探索更多範本</strong>
> 以下的 [Awesome AZD 範本庫](https://azure.github.io/awesome-azd/) 包含 250 多個範本。使用篩選條件，找出符合你對語言、框架及 Azure 服務的特定要求的範本。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->