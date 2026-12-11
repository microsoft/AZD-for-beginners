# 1. 選擇範本

> [!TIP]
> **完成本單元後，您將能夠:**

    - [ ] Describe what AZD templates are
    - [ ] Discover and use AZD templates for AI
    - [ ] Get started with the AI Agents template
    - [ ] **Lab 1:** AZD Quickstart in Codespaces or a dev container

---

## 1. 建造房屋的比喻

從頭開始建置現代化、符合企業需求的 AI 應用程式 _從零開始_ 可能令人望而生畏。這有點像獨自一磚一瓦地建造新居。沒錯，這是做得到的! 但這並非達成理想成果的最有效方法! 

相反，我們通常會先採用現有的 _設計藍圖_, 再與建築師合作，按照個人需求加以調整。建置智能應用程式也正是採用這種方法。首先，找出符合問題領域的良好設計架構，然後與解決方案架構師合作，針對您的特定情境調整並開發解決方案。

但我們可以在哪裡找到這些設計藍圖？又該如何找到願意教我們自行調整及部署這些藍圖的架構師？在本工作坊中，我們會介紹三項技術，來解答這些問題：

1. [Azure Developer CLI](https://aka.ms/azd) ——這是一款開放原始碼工具，可加快開發人員從本機開發 (建置) 到雲端部署 (發布).
1. [Microsoft Foundry 範本](https://ai.azure.com/templates) ——標準化的開放原始碼存放庫，包含部署 AI 解決方案架構所需的範例程式碼、基礎結構和組態檔。
1. [GitHub Copilot Agent Mode](https://code.visualstudio.com/docs/copilot/chat/chat-agent-mode) ——以 Azure 知識為基礎的程式設計代理程式，可使用自然語言引導我們瀏覽程式碼庫並進行變更。

有了這些工具，我們現在可以 _尋找_ 合適的範本， _部署_ 範本以驗證其是否可正常運作，並 _自訂_ 範本以符合我們的特定情境。現在就一起深入了解它們的運作方式。


---

## 2. Azure Developer CLI

Azure Developer CLI [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/) (簡稱 `azd`) 是一款開放原始碼命令列工具，提供一組方便開發人員使用的命令，並可在不同 IDE (開發) 及 CI/CD (DevOps) 環境中一致地運作，讓您加快從程式碼到雲端的流程。

透過 `azd`，您的部署流程可以簡單到只需：

- `azd init` - 從現有的 AZD 範本初始化新的 AI 專案。
- `azd up` - 一次完成基礎結構佈建和應用程式部署。
- `azd monitor` - 取得已部署應用程式的即時監視和診斷資訊。
- `azd pipeline config` - 設定 CI/CD 管線，以自動將應用程式部署至 Azure。

**🎯 | 練習**: <br/> 現在，請在目前的工作坊環境中探索這款 `azd` 命令列工具。您可以使用 GitHub Codespaces、開發容器，或已安裝必要條件的本機複本。請先輸入以下命令，查看此工具的功能：

```bash title="" linenums="0"
azd help
```

![流程](../../../../../translated_images/zh-MO/azd-flow.19ea67c2f81eaa66.webp)

---

## 3. AZD 範本

若要使用 `azd` 達成這個目標，AZD 需要知道要佈建的基礎結構、要套用的組態設定，以及要部署的應用程式。這就是 [AZD 範本](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates?tabs=csharp) 的用途。 

AZD 範本是開放原始碼存放庫，結合了範例程式碼，以及部署解決方案架構所需的基礎結構和組態檔。
採用 _基礎結構即程式碼_ (（IaC）) 的方法後，範本中的資源定義和組態設定便可像應用程式原始碼一樣納入版本控制 (就像應用程式原始碼一樣) ——為該專案的使用者建立可重複使用且一致的工作流程。

為 _您的_ 情境建立或重複使用 AZD 範本時，請考慮以下問題：

1. 您要建置什麼？→ 是否有適用於該情境的入門程式碼範本？
1. 解決方案的架構如何？→ 是否有包含所需資源的範本？
1. 如何部署解決方案？→ 可考慮使用 `azd deploy` 前置/及後置處理掛勾!
1. 如何進一步最佳化？→ 可考慮內建監視功能和自動化管線!

**🎯 | 練習**: <br/> 
前往 [Awesome AZD](https://azure.github.io/awesome-azd/) 範本集，並使用篩選器探索目前提供的 250 多個範本。看看能否找到符合 _您的_ 情境需求的範本。

![程式碼](../../../../../translated_images/zh-MO/azd-code-to-cloud.2d9503d69d3400da.webp)

---

## 4. AI 應用程式範本

對於 AI 支援的應用程式，Microsoft 提供專用範本，當中包含 **Microsoft Foundry** 和 **Foundry Agents**. 這些範本可加快您建置智能、適合正式環境使用的應用程式。

### Microsoft Foundry 和 Foundry Agents 範本

選擇下方的範本進行部署。每個範本都可在 [Awesome AZD](https://azure.github.io/awesome-azd/) 找到，並可透過單一命令初始化。

| 範本 | 描述 | 部署命令 |
|----------|-------------|----------------|
| **[使用 RAG 的 AI 聊天](https://github.com/Azure-Samples/azure-search-openai-demo)** | 以搜尋結果為依據的聊天應用程式 | `azd init -t Azure-Samples/azure-search-openai-demo .` |
| **[開始使用 AI 代理程式](https://github.com/Azure-Samples/get-started-with-ai-agents)** | 由代理程式支援的聊天應用程式；本工作坊將全程使用此範本 | `azd init -t Azure-Samples/get-started-with-ai-agents .` |
| **[開始使用 AI 聊天](https://github.com/Azure-Samples/get-started-with-ai-chat)** | 入門 AI 聊天應用程式 | `azd init -t Azure-Samples/get-started-with-ai-chat .` |

以上範本是可供選擇的替代方案：請在各自的空目錄中初始化 <strong>一個</strong> 範本。結尾的 `.` 會指定該目錄；在目前版本的 AZD 中省略此參數，則會建立以範本命名的子目錄。初始化會下載專案； `azd up` 則會在您檢查必要條件、資源、區域支援和配額後，執行會產生費用的部署。

### 快速入門

1. <strong>瀏覽範本</strong>: 前往 [https://azure.github.io/awesome-azd/](https://azure.github.io/awesome-azd/) 並使用篩選器 `AI`, `Agents`，或 `Microsoft Foundry`
2. <strong>選擇範本</strong>: 選擇符合您使用情境的範本
3. <strong>初始化</strong>: 執行 `azd init` 您所選範本的命令
4. <strong>部署</strong>: 執行 `azd up` 以佈建資源並部署

**🎯 | 練習**: <br/>
根據您的情境，選擇上方其中一個範本：

- **繼續本工作坊?** → 選擇 **開始使用 AI 代理程式**
- **建置以搜尋結果為依據的聊天應用程式?** → 探索 **使用 RAG 的 AI 聊天** 範本
- **需要其他架構?** → 搜尋範本集，並確認存放庫、實作狀態及必要條件

```bash title="Initialize the workshop template in an empty directory" linenums="0"
azd init -t Azure-Samples/get-started-with-ai-agents .
azd auth login
azd up
```

> [!NOTE]
> <strong>探索更多範本</strong>
> 這個 [Awesome AZD 範本集](https://azure.github.io/awesome-azd/) 包含 250 多個範本。使用篩選器，依據語言、架構和 Azure 服務尋找符合您特定需求的範本。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->