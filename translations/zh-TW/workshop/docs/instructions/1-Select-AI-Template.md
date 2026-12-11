# 1. 選擇範本

> [!TIP]
> **完成本單元後，您將能夠:**

    - [ ] Describe what AZD templates are
    - [ ] Discover and use AZD templates for AI
    - [ ] Get started with the AI Agents template
    - [ ] **Lab 1:** AZD Quickstart in Codespaces or a dev container

---

## 1. 建造房屋的比喻

從頭開始建置現代化、適用於企業的 AI 應用程式 _就像_ 自己一磚一瓦地蓋新家一樣，可能會讓人望之卻步。沒錯，這樣做確實可行! 但這並不是達成理想成果最有效的方法! 

我們通常會先從現有的 _設計藍圖_, 著手，再與建築師合作，依照個人需求進行調整。建置智慧型應用程式時，採用的正是這種方法。首先，找到適合您問題領域的良好設計架構。接著，與解決方案架構師合作，針對您的特定情境自訂並開發解決方案。

但要去哪裡找這些設計藍圖？又要如何找到願意教我們自行自訂和部署這些藍圖的架構師？在本工作坊中，我們將介紹三項技術，為您解答這些問題：

1. [Azure Developer CLI](https://aka.ms/azd) — 一款開放原始碼工具，可加速開發人員從本機開發 (建置) 到雲端部署 (發佈).
1. [Microsoft Foundry 範本](https://ai.azure.com/templates) — 標準化的開放原始碼儲存庫，其中包含部署 AI 解決方案架構所需的範例程式碼、基礎架構和組態檔。
1. [GitHub Copilot Agent Mode](https://code.visualstudio.com/docs/copilot/chat/chat-agent-mode) — 以 Azure 知識為基礎的程式碼代理程式，可透過自然語言引導我們瀏覽程式碼庫並進行變更。

有了這些工具，我們現在可以 _尋找_ 合適的範本、 _部署_ 範本以驗證其是否運作，並 _自訂_ 範本以符合特定情境。讓我們開始深入了解這些工具的運作方式。


---

## 2. Azure Developer CLI

此 [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/) (（簡稱 `azd`) 是一款開放原始碼命令列工具，提供一組方便開發人員使用的命令，可在不同 IDE (開發) 及 CI/CD (DevOps) 環境中一致運作，加速您從程式碼到雲端的流程。

使用 `azd`，部署流程就能簡化為：

- `azd init` — 從現有的 AZD 範本初始化新的 AI 專案。
- `azd up` — 一個步驟即可佈建基礎架構並部署應用程式。
- `azd monitor` — 取得已部署應用程式的即時監控與診斷資訊。
- `azd pipeline config` 設定 CI/／CD 管線，自動將應用程式部署至 Azure。

**🎯 | 練習**: <br/> 現在，請在目前的工作坊環境中探索 `azd` 命令列工具。您可以使用 GitHub Codespaces、開發容器，或已安裝必要條件的本機複本。請先輸入以下命令，看看這項工具可以做些什麼：

```bash title="" linenums="0"
azd help
```

![流程](../../../../../translated_images/zh-TW/azd-flow.19ea67c2f81eaa66.webp)

---

## 3. AZD 範本

若要讓 `azd` 達成此目標，它必須知道要佈建哪些基礎架構、要套用哪些組態設定，以及要部署哪個應用程式。這正是 [AZD 範本](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates?tabs=csharp) 派上用場之處。 

AZD 範本是開放原始碼儲存庫，結合了範例程式碼，以及部署解決方案架構所需的基礎架構和組態檔。
採用 _基礎架構即程式碼_ (（IaC）) 的方法後，範本資源定義和組態設定就能像應用程式原始碼一樣進行版本控制 (一樣) — 為專案使用者建立可重複使用且一致的工作流程。

為 _您的_ 情境建立或重複使用 AZD 範本時，請考慮以下問題：

1. 您要建置什麼？→ 是否有適用於該情境的入門程式碼範本？
1. 您的解決方案採用什麼架構？→ 是否有包含所需資源的範本？
1. 如何部署您的解決方案？→ 考慮 `azd deploy` 搭配前置/／後置處理掛鉤！!
1. 如何進一步最佳化？→ 考慮內建監控和自動化管線!

**🎯 | 練習**: <br/> 
前往 [Awesome AZD](https://azure.github.io/awesome-azd/) 資源庫，並使用篩選器探索目前提供的 250 多個範本。看看能否找到符合 _您的_ 情境需求的範本。

![程式碼](../../../../../translated_images/zh-TW/azd-code-to-cloud.2d9503d69d3400da.webp)

---

## 4. AI 應用程式範本

針對 AI 驅動的應用程式，Microsoft 提供了專用範本，內含 **Microsoft Foundry** 和 **Foundry Agents**. 這些範本可加速您建置智慧型、可供正式環境使用的應用程式。

### Microsoft Foundry 與 Foundry Agents 範本

選擇下方的範本進行部署。每個範本都可在 [Awesome AZD](https://azure.github.io/awesome-azd/) 上取得，並可透過單一命令初始化。

| 範本 | 描述 | 部署命令 |
|----------|-------------|----------------|
| **[使用 RAG 的 AI 聊天](https://github.com/Azure-Samples/azure-search-openai-demo)** | 以搜尋結果為依據的聊天應用程式 | `azd init -t Azure-Samples/azure-search-openai-demo .` |
| **[開始使用 AI 代理程式](https://github.com/Azure-Samples/get-started-with-ai-agents)** | 以代理程式為基礎的聊天應用程式；本工作坊全程會使用此範本 | `azd init -t Azure-Samples/get-started-with-ai-agents .` |
| **[開始使用 AI 聊天](https://github.com/Azure-Samples/get-started-with-ai-chat)** | 入門 AI 聊天應用程式 | `azd init -t Azure-Samples/get-started-with-ai-chat .` |

以下是可替代的範本：請在各自的空白目錄中初始化 <strong>一個</strong> 範本。結尾的 `.` 會指定該目錄；在目前版本的 AZD 中省略它，則會建立以範本命名的子目錄。初始化會下載專案； `azd up` 則會執行可能產生費用的部署，請先確認必要條件、資源、區域支援情況和配額。

### 快速入門

1. <strong>瀏覽範本</strong>: 前往 [https://azure.github.io/awesome-azd/](https://azure.github.io/awesome-azd/) 並依據 `AI`, `Agents`篩選，或 `Microsoft Foundry`
2. <strong>選擇您的範本</strong>: 選擇符合您使用情境的範本
3. <strong>初始化</strong>: 執行您所選範本的 `azd init` 命令
4. <strong>部署</strong>: 執行 `azd up` 以佈建並部署

**🎯 | 練習**: <br/>
根據您的情境，從上方選擇一個範本：

- **繼續本工作坊?** → 選擇 **開始使用 AI 代理程式**
- **建置以搜尋結果為依據的聊天應用程式?** → 探索 **使用 RAG 的 AI 聊天** 範本
- **需要其他架構?** → 搜尋資源庫，並確認實際的儲存庫、實作狀態和必要條件

```bash title="Initialize the workshop template in an empty directory" linenums="0"
azd init -t Azure-Samples/get-started-with-ai-agents .
azd auth login
azd up
```

> [!NOTE]
> <strong>探索更多範本</strong>
> 此 [Awesome AZD 資源庫](https://azure.github.io/awesome-azd/) 提供 250 多個範本。使用篩選器，尋找符合您對語言、架構和 Azure 服務等特定需求的範本。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->