# 7. 總結與後續步驟

!!! tip "主要重點摘要"

    - [ ] AZD templates accelerate AI application development from days to hours
    - [ ] The Discovery → Deployment → Customization methodology provides a structured learning path
    - [ ] GitHub Copilot with MCP servers enables natural language exploration of complex codebases
    - [ ] Microsoft Foundry provides built-in observability, evaluation, and security testing

---

## 1. 你所達成的事項

恭喜你！在這次工作坊中，你已成功：

| 模組 | 達成內容 |
|:---|:---|
| **模組 1** | 探索 Azure Developer CLI 並選擇 AI 模板 |
| **模組 2** | 部署並驗證完整的 AI 代理方案 |
| **模組 3** | 解構模板以理解其架構 |
| **模組 4** | 探索 `azure.yaml` 配置與生命週期鉤子 |
| **模組 5** | 根據自己的場景自訂模板 |
| **模組 6** | 安全拆除基礎設施並管理資源 |

---

## 2. 掌握的關鍵概念

### Azure Developer CLI (azd)
- `azd init` - 從模板初始化專案
- `azd up` - 一鍵佈署與部署
- `azd env` - 管理環境變數
- `azd down` - 安全清理資源

### AZD 模板結構
- `azure.yaml` - 配置與部署鉤子
- `infra/` - Bicep 基礎設施即程式碼
- `src/` - 應用程式原始碼
- `scripts/` - 自動化與安裝腳本

### Microsoft Foundry 功能
- AI 代理服務用於智慧助理
- 檔案搜尋與 Azure AI Search 用於知識檢索
- 內建追蹤、監控與評估
- 紅隊測試用於 AI 安全驗證

---

## 3. 繼續你的學習之旅

### 建議的下一步

| 路徑 | 資源 | 時間 |
|:---|:---|:---|
| <strong>完成課程</strong> | [AZD 初學者課程](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) | 自主學習 |
| <strong>嘗試其他模板</strong> | [Microsoft Foundry 模板](https://ai.azure.com/templates) | 1-2 小時 |
| <strong>深入探索</strong> | [Azure Developer CLI 文件](https://learn.microsoft.com/azure/developer/azure-developer-cli/) | 持續進行 |
| <strong>社群</strong> | [Azure Discord](https://aka.ms/foundry/discord) | 立即加入！ |

### 建議接下來嘗試的模板

1. **[開始使用 AI 聊天](https://github.com/Azure-Samples/get-started-with-ai-chat)** - 使用您的資料進行基礎聊天
2. **[Azure Search OpenAI 演示](https://github.com/Azure-Samples/azure-search-openai-demo)** - 進階 RAG 模式
3. **[Contoso 聊天](https://github.com/Azure-Samples/contoso-chat)** - 企業零售場景

---

## 4. 工作坊挑戰

準備好考驗你的技能了嗎？嘗試以下挑戰：

| 挑戰 | 描述 | 難度 |
|:---|:---|:---|
| **1. 多代理場景** | 部署並自訂適用於不同產業（如醫療、金融） | ⭐⭐ |
| **2. 自訂知識庫** | 新增自己的資料檔案並建立自訂搜尋索引 | ⭐⭐⭐ |
| **3. 正式佈署** | 使用 `azd pipeline config` 設定 GitHub Actions 的 CI/CD | ⭐⭐⭐⭐ |

---

## 5. 分享你的回饋

你的回饋將幫助我們改進此工作坊！

- **GitHub 問題**: [發表回饋](https://github.com/microsoft/azd-for-beginners/issues) - 標註 `Workshop`
- **Discord**：加入 [Microsoft Foundry Discord](https://aka.ms/foundry/discord) - 發佈於 `#get-help`
- <strong>貢獻</strong>：透過提交拉取請求幫助改進工作坊！

---

## 感謝你！🎉

感謝你完成 AZD for AI Developers 工作坊。我們希望這次經驗能讓你獲得打造和部署 Azure AI 應用程式的技能和信心。

**持續構建，持續學習，歡迎加入 Azure AI 開發者社群！**

---

| | |
|:---|:---|
| **📚 課程首頁** | [AZD 新手指南](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) |
| **📖 文件** | [Azure Developer CLI 文件](https://learn.microsoft.com/azure/developer/azure-developer-cli/) |
| **🛠️ AI 範本** | [Microsoft Foundry 範本](https://ai.azure.com/templates) |
| **💬 社區** | [Azure Discord](https://aka.ms/foundry/discord) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->