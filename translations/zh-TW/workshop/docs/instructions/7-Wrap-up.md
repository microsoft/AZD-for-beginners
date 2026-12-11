# 7. 總結與後續步驟

> [!TIP]
> <strong>主要重點如下</strong>

    - [ ] AZD templates accelerate AI application development from days to hours
    - [ ] The Discovery → Deployment → Customization methodology provides a structured learning path
    - [ ] GitHub Copilot with MCP servers enables natural language exploration of complex codebases
    - [ ] Microsoft Foundry provides built-in observability, evaluation, and security testing

---

## 1. 您完成的事項

恭喜！在本次工作坊中，您已成功完成：

| 模組 | 完成事項 |
|:---|:---|
| **模組 1** | 探索 Azure Developer CLI 並選擇 AI 範本 |
| **模組 2** | 部署並驗證完整的 AI 代理程式解決方案 |
| **模組 3** | 拆解範本以了解其架構 |
| **模組 4** | 探索 `azure.yaml` 組態和生命週期掛鉤 |
| **模組 5** | 為您自己的情境自訂範本 |
| **模組 6** | 安全地拆除基礎結構並管理資源 |

---

## 2. 已掌握的關鍵概念

### Azure Developer CLI (azd)
- `azd init` - 從範本初始化專案
- `azd up` - 使用一個命令佈建並部署
- `azd env` - 管理環境變數
- `azd down` - 安全地清除資源

### AZD 範本結構
- `azure.yaml` - 組態和部署掛鉤
- `infra/` - Bicep 基礎結構即程式碼
- `src/` - 應用程式原始程式碼
- `scripts/` - 自動化和設定指令碼

### Microsoft Foundry 功能
- 用於智慧助理的 AI 代理程式服務
- 用於知識擷取的 File Search 和 Azure AI Search
- 內建追蹤、監視和評估功能
- 用於 AI 安全性驗證的紅隊測試

---

## 3. 繼續您的學習旅程

### 建議的後續步驟

| 學習路徑 | 資源 | 時間 |
|:---|:---|:---|
| <strong>完成課程</strong> | [AZD 初學者課程](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) | 自行安排進度 |
| <strong>嘗試其他範本</strong> | [Microsoft Foundry 範本](https://ai.azure.com/templates) | 1-2 小時 |
| <strong>深入探索</strong> | [Azure Developer CLI 文件](https://learn.microsoft.com/azure/developer/azure-developer-cli/) | 持續進行 |
| <strong>社群</strong> | [Azure Discord](https://aka.ms/foundry/discord) | 今天就加入！ |

### 建議接著嘗試的範本

1. **[開始使用 AI 聊天](https://github.com/Azure-Samples/get-started-with-ai-chat)** - 使用您的資料進行基本聊天
2. **[Azure Search OpenAI 示範](https://github.com/Azure-Samples/azure-search-openai-demo)** - 進階 RAG 模式
3. **[Contoso Chat](https://github.com/Azure-Samples/contoso-chat)** - 企業零售業情境

---

## 4. 工作坊挑戰

準備好測試您的技能了嗎？試試以下挑戰：

| 挑戰 | 說明 | 難度 |
|:---|:---|:---|
| **1. 多代理程式情境** | 為不同產業（例如醫療保健、金融）部署並自訂解決方案 | ⭐⭐ |
| **2. 自訂知識庫** | 新增您自己的資料檔案並建立自訂搜尋索引 | ⭐⭐⭐ |
| **3. 生產環境部署** | 使用 `azd pipeline config` 透過 GitHub Actions 設定 CI/CD | ⭐⭐⭐⭐ |

---

## 5. 分享您的意見回饋

您的意見回饋有助於我們改進這個工作坊！

- **GitHub 問題**： [提交意見回饋](https://github.com/microsoft/azd-for-beginners/issues) - 加上 `Workshop` 標籤
- **Discord**：加入 [Microsoft Foundry Discord](https://aka.ms/foundry/discord) - 在 `#get-help` 發文
- <strong>貢獻</strong>：提交提取要求，協助改進工作坊！

---

## 感謝您！🎉

感謝您完成 AZD for AI Developers 工作坊。我們希望這段學習經驗能讓您具備在 Azure 上建置和部署 AI 應用程式所需的技能與信心。

**持續建置、持續學習，歡迎加入 Azure AI 開發人員社群！**

---

| | |
|:---|:---|
| **📚 課程首頁** | [AZD 初學者課程](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) |
| **📖 文件** | [Azure Developer CLI 文件](https://learn.microsoft.com/azure/developer/azure-developer-cli/) |
| **🛠️ AI 範本** | [Microsoft Foundry 範本](https://ai.azure.com/templates) |
| **💬 社群** | [Azure Discord](https://aka.ms/foundry/discord) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->