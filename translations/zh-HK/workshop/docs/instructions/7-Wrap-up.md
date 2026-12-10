# 7. 總結及後續步驟

> [!TIP]
> <strong>主要重點如下</strong>

    - [ ] AZD templates accelerate AI application development from days to hours
    - [ ] The Discovery → Deployment → Customization methodology provides a structured learning path
    - [ ] GitHub Copilot with MCP servers enables natural language exploration of complex codebases
    - [ ] Microsoft Foundry provides built-in observability, evaluation, and security testing

---

## 1. 你已完成的事項

恭喜！在本工作坊中，你已成功：

| 模組 | 成就 |
|:---|:---|
| **模組 1** | 認識 Azure Developer CLI 並選取 AI 範本 |
| **模組 2** | 部署並驗證完整的 AI 代理程式解決方案 |
| **模組 3** | 解構範本以了解其架構 |
| **模組 4** | 探索 `azure.yaml` 設定和生命週期掛鉤 |
| **模組 5** | 為你自己的情境自訂範本 |
| **模組 6** | 安全地拆除基礎結構並管理資源 |

---

## 2. 已掌握的核心概念

### Azure Developer CLI (azd)
- `azd init` - 從範本初始化專案
- `azd up` - 使用一個命令佈建和部署
- `azd env` - 管理環境變數
- `azd down` - 安全地清理資源

### AZD 範本結構
- `azure.yaml` - 設定和部署掛鉤
- `infra/` - Bicep 基礎結構即程式碼
- `src/` - 應用程式原始程式碼
- `scripts/` - 自動化和設定指令碼

### Microsoft Foundry 功能
- AI Agent Service 可建立智能助理
- File Search 和 Azure AI Search 可擷取知識
- 內置追蹤、監控和評估功能
- 紅隊測試可驗證 AI 安全性

---

## 3. 繼續你的學習旅程

### 建議的後續步驟

| 路徑 | 資源 | 時間 |
|:---|:---|:---|
| <strong>完成課程</strong> | [AZD 初學者課程](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) | 自訂進度 |
| <strong>試用其他範本</strong> | [Microsoft Foundry 範本](https://ai.azure.com/templates) | 1-2 小時 |
| <strong>深入了解</strong> | [Azure Developer CLI 文件](https://learn.microsoft.com/azure/developer/azure-developer-cli/) | 持續進行 |
| <strong>社群</strong> | [Azure Discord](https://aka.ms/foundry/discord) | 立即加入！ |

### 建議接下來試用的範本

1. **[開始使用 AI 聊天](https://github.com/Azure-Samples/get-started-with-ai-chat)** - 使用你的資料進行基本聊天
2. **[Azure Search OpenAI 示範](https://github.com/Azure-Samples/azure-search-openai-demo)** - 進階 RAG 模式
3. **[Contoso Chat](https://github.com/Azure-Samples/contoso-chat)** - 企業零售情境

---

## 4. 工作坊挑戰

準備好測試你的技能了嗎？試試以下挑戰：

| 挑戰 | 說明 | 難度 |
|:---|:---|:---|
| **1. 多代理程式情境** | 為其他行業部署並自訂（例如醫療保健、金融） | ⭐⭐ |
| **2. 自訂知識庫** | 新增你自己的資料檔案並建立自訂搜尋索引 | ⭐⭐⭐ |
| **3. 正式環境部署** | 使用 `azd pipeline config` 設定 GitHub Actions CI/CD | ⭐⭐⭐⭐ |

---

## 5. 分享你的意見

你的意見有助我們改進這個工作坊！

- **GitHub Issues**: [發佈意見](https://github.com/microsoft/azd-for-beginners/issues) - 加上 `Workshop` 標籤
- **Discord**: 加入 [Microsoft Foundry Discord](https://aka.ms/foundry/discord) - 在 `#get-help` 發佈
- <strong>貢獻</strong>: 提交提取要求，協助改進工作坊！

---

## 多謝！🎉

感謝你完成 AZD for AI Developers 工作坊。我們希望這次體驗讓你具備在 Azure 上建置和部署 AI 應用程式所需的技能和信心。

**繼續建置、繼續學習，歡迎加入 Azure AI 開發人員社群！**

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
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->