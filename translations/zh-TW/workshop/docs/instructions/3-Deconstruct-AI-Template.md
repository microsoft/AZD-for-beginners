# 3. 解構範本

> [!TIP]
> **完成本模組後，您將能夠：**

    - [ ] Use GitHub Copilot and optional MCP tools for Azure documentation and read-only exploration
    - [ ] Identify the template's application, infrastructure, configuration, and test entry points
    - [ ] Verify generated explanations against actual repository files
    - [ ] **Lab 3:** Trace one request and one configuration input through the project

---

## 1. 啟用 GitHub Copilot

在 VS Code 中開啟已初始化的 AI 範例，並啟用 [GitHub Copilot](https://code.visualstudio.com/docs/copilot/chat/chat-agent-mode)。使用具有適用方案的帳戶登入；使用量限制因方案而異。授權變更前，先請 Copilot 說明此存放庫。

### 選用的 MCP 伺服器

這些服務可提供額外工具：

- [Azure MCP Server](https://learn.microsoft.com/azure/developer/azure-mcp-server/overview)
- [Microsoft Learn MCP Server](https://learn.microsoft.com/training/support/mcp)

在 VS Code 中檢閱 [MCP 設定指引](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)，並視需要建立 `.vscode/mcp.json`：

```json
{
  "servers": {
    "Azure MCP Server": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@azure/mcp@latest", "server", "start"]
    },
    "microsoft.docs.mcp": {
      "type": "http",
      "url": "https://learn.microsoft.com/api/mcp"
    }
  }
}
```

`npx` 命令需要受支援的 Node.js/npm 安裝，並會下載可執行程式碼。請檢閱套件，並固定使用核准的版本，以建立可重現的團隊設定。使用 VS Code 的 MCP 控制項啟動伺服器，並檢查可用工具；名稱可能會因版本而異。

**驗證是獨立的。** AZD 請使用 `azd auth login`。Azure MCP 工具請遵循其文件所述的驗證流程；僅登入 AZD 並不會建立 MCP 工作階段。如果練習或掛鉤會呼叫 Azure CLI，請另外使用 `az login`。

試試唯讀提示：

1. 「使用 Microsoft Learn MCP 尋找 Azure Developer CLI 設定文件。」
2. 「說明此存放庫的 `azure.yaml`；引用實作各個掛鉤的檔案。」
3. 「使用可用的 Azure MCP 工具，列出我已部署的資源，不要進行任何修改。」

請確認所選的租用戶／訂用帳戶以及每個提議的工具呼叫。不要只為了探索架構，就核准建立或刪除資源，或變更存取權。

## 2. 了解架構

此範例會在 Azure Container Apps 中託管 Python FastAPI 後端和 React/TypeScript 前端。後端會與 Microsoft Foundry 專案中的代理程式通訊。檢索和可觀測性取決於啟用的範本功能及設定是否成功；不能只因為應用程式已部署，就認定這些功能一定可用。

![架構示意圖](../../../../../translated_images/zh-TW/architecture.8cec470ec15c65c7.webp)

請將此圖與[目前的上游部署指南](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deployment.md)及您的實際資源進行比較。檢查已設定的模型部署、代理程式工具、受控識別、角色指派，以及選用的 AI Search/Application Insights 資源。

**練習：** 請 Copilot 追蹤一個聊天要求如何從前端經過 API 傳送至 Foundry，並提供檔案和函式參照。開啟這些參照並確認說明內容。不要只根據圖表推斷已實作驗證、路由或授權。

## 3. 存放庫結構

以下所列路徑已於 2026 年 11 月 4 日與此範例核對。您初始化的修訂版本仍是判斷依據：

```text
get-started-with-ai-agents/
  azure.yaml
  docker-compose.yaml
  requirements-dev.txt
  .devcontainer/
  infra/
    main.bicep
    main.parameters.json
    api.bicep
    core/
  src/
    Dockerfile
    pyproject.toml
    requirements.txt
    api/
      main.py
      routes.py
      search_index_manager.py
    frontend/
      package.json
      src/
    files/
  scripts/
    validate_env_vars.sh
    validate_env_vars.ps1
    postdeploy.sh
    postdeploy.ps1
  tests/
    test_evaluation.py
    test_red_teaming.py
  docs/
    deployment.md
    deploy_customization.md
    ai_search.md
    observability.md
    local_development.md
    troubleshooting.md
```

### 基礎結構和設定

`infra/main.bicep` 負責協調資源；`main.parameters.json` 將範本輸入連結至 AZD 環境值。`azure.yaml` 會選取應用程式服務和生命週期掛鉤。請追蹤 `USE_AZURE_AI_SEARCH_SERVICE` 這類輸入在這些檔案中的流向，以找出實際會變更的內容。

### 應用程式和身分識別

一起閱讀 `src/api/` 和 `src/frontend/`。找出代理程式的建立或擷取位置、指示／工具的設定位置，以及每個 Azure 呼叫所使用的身分識別。`src/files/` 下的範例檔案僅供示範，並非正式環境的目錄或授權模型。

### 測試和可觀測性

目前的評估和紅隊測試入口位於 `tests/`；較舊的 `evals/` 和 `airedteaming/` 目錄參照不適用於此範例。執行雲端測試前，請閱讀 `docs/observability.md`，了解必要條件和費用。這些 Python 測試與選用的 `azure.ai.evaluations` AZD 擴充功能無關。

## 4. 驗證您的發現

- 找出一個範例問題所使用的 API 路由、代理程式互動和檢索程式碼。
- 說明哪個身分識別會存取 Foundry，以及哪個設定會選取其端點。
- 找出實際的部署前和部署後指令碼，並說明其錯誤處理方式。
- 列出部署中缺少的任何相依項目或選用功能。

繼續前往[設定範本](4-Configure-AI-Template.md)。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->