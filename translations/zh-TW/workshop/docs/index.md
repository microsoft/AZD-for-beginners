# AI 開發者的 AZD 工作坊

> 來源指導已根據 2026 年 11 月 4 日的 AZD 1.37.2 進行審核。截圖僅供參考；服務可用性、入口網站標籤和範本默認值可能會有所變動。

> [!IMPORTANT]  
> **本工作坊配備工作坊指南，您可以在本地瀏覽器中預覽。要開始，請在 GitHub Codespaces、開發容器中或已安裝 MkDocs 的本地複製庫中打開倉庫，然後等待看到活動的 VS Code 終端機，並輸入：**  
> 從課程倉庫根目錄，安裝 `requirements-dev.txt`，然後在前臺運行 `python -m mkdocs serve --config-file workshop/mkdocs.yml`。
> **您應該會看到彈出對話框，提示在瀏覽器中打開預覽頁面。**

歡迎來到以部署 AI 應用為重點的 Azure Developer CLI (AZD) 實作工作坊。本工作坊將幫助你透過三個步驟，實際了解 AZD 範本：

1. <strong>發現</strong> - 找到適合你的範本。
1. <strong>部署</strong> - 部署並驗證其正常運作
1. <strong>客製化</strong> - 修改並反覆打磨，讓它成為你的專屬！

在工作坊過程中，您還將接觸到核心開發工具和工作流程，助您優化端到端的開發旅程。

| | | 
|:---|:---|
| **📚 課程首頁**| [AZD 初學者指南](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md)|
| **📖 文件** | [開始使用 AI 範本](https://learn.microsoft.com/en-us/azure/ai-foundry/how-to/develop/ai-template-get-started)|
| **🛠️AI 範本** | [Microsoft Foundry 範本](https://ai.azure.com/templates) |
|**🚀 下一步** | [挑戰任務](instructions/7-Wrap-up.md#4-workshop-challenge) |
| | |

## 工作坊概覽

**時間長度：** 3-4 小時  
**難易度：** 初學至中階  
**先決條件：** 熟悉 Azure、AI 概念、VS Code 及命令列工具。

這是一個透過實作學習的工作坊。完成練習後，我們建議您回顧 AZD 初學者課程，持續深入安全性與生產力的最佳實踐。

| 時間| 模組  | 目標 |
|:---|:---|:---|
| 15 分鐘 | 介紹 | 設定基調、了解目標 |
| 30 分鐘 | 選擇 AI 範本 | 探索選項並挑選起始範本 | 
| 30 分鐘 | 驗證 AI 範本 | 部署預設解決方案至 Azure |
| 30 分鐘 | 拆解 AI 範本 | 探索結構與設定 |
| 30 分鐘 | 配置 AI 範本 | 啟用並嘗試可用功能 |
| 30 分鐘 | 客製化 AI 範本 | 根據需求調整範本 |
| 30 分鐘 | 拆除基礎架構 | 清理並釋放資源 |
| 15 分鐘 | 總結及下一步 | 學習資源、工作坊挑戰 |
| | |

## 你將學到的東西

將 AZD 範本視為一個學習沙盒，用來探索 Microsoft Foundry 的端到端開發各種能力與工具。完成本工作坊後，你應該對相關工具與概念有直覺性的理解。

| 概念  | 目標 |
|:---|:---|
| **Azure Developer CLI** | 理解工具命令與工作流程|
| **AZD 範本**| 理解專案結構與設定|
| **Azure AI Agent**| 預配及部署 Microsoft Foundry 專案  |
| **Azure AI 搜尋**| 利用代理開啟上下文工程 |
| <strong>可觀察性</strong>| 探索追蹤、監控及評估 |
| <strong>紅隊測試</strong>| 探索對抗測試與緩解措施 |
| | |

## 工作坊模組

準備好了嗎？請瀏覽以下工作坊模組：

- [模組 1：選擇 AI 範本](instructions/1-Select-AI-Template.md)
- [模組 2：驗證 AI 範本](instructions/2-Validate-AI-Template.md) 
- [模組 3：拆解 AI 範本](instructions/3-Deconstruct-AI-Template.md)
- [模組 4：配置 AI 範本](instructions/4-Configure-AI-Template.md)
- [模組 5：客製化 AI 範本](instructions/5-Customize-AI-Template.md)
- [模組 6：拆除基礎架構](instructions/6-Teardown-Infrastructure.md)
- [模組 7：總結及後續步驟](instructions/7-Wrap-up.md)

## 有回饋嗎？

在此倉庫發佈問題 (標記 `Workshop`) 或加入我們的 [Discord](https://aka.ms/foundry/discord) 並在我們的 `#get-help` 頻道發佈

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->