# AI 開發人員 AZD 工作坊

> 資料指引已於 2026 年 11 月 4 日根據 AZD 1.37.2 核對。螢幕截圖僅供參考；服務供應情況、入口網站標籤和範本預設值可能會變更。

> [!IMPORTANT]  
> **本工作坊附有工作坊指南，你可以在本機瀏覽器中預覽。開始使用前，請在 GitHub Codespaces、開發容器或已安裝 MkDocs 的本機複本中開啟此存放庫，然後等到看到作用中的 VS Code 終端機，再輸入：**  
> 在課程存放庫根目錄中，安裝 `requirements-dev.txt`，然後在前景執行 `python -m mkdocs serve --config-file workshop/mkdocs.yml`。
> **你應該會看到一個彈出對話方塊，提示你在瀏覽器中開啟預覽頁面。**

歡迎參加這個實作工作坊，學習 Azure Developer CLI (AZD)，並專注於 AI 應用程式部署。本工作坊會透過 3 個步驟，協助你實際了解 AZD 範本：

1. <strong>探索</strong> - 找出適合你的範本。
1. <strong>部署</strong> - 部署並驗證其是否正常運作
1. <strong>自訂</strong> - 修改並反覆調整，打造專屬於你的範本！

在本工作坊中，你亦會認識核心開發人員工具和工作流程，協助你簡化端對端開發旅程。

| | | 
|:---|:---|
| **📚 課程首頁**| [初學者 AZD](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md)|
| **📖 說明文件** | [開始使用 AI 範本](https://learn.microsoft.com/en-us/azure/ai-foundry/how-to/develop/ai-template-get-started)|
| **🛠️AI 範本** | [Microsoft Foundry 範本](https://ai.azure.com/templates) |
|**🚀 後續步驟** | [接受挑戰](instructions/7-Wrap-up.md#4-workshop-challenge) |
| | |

## 工作坊概覽

**時長：** 3-4 小時  
**程度：** 初級至中級  
**先決條件：** 熟悉 Azure、AI 概念、VS Code 和命令列工具。

這是一個實作工作坊，讓你透過動手操作來學習。完成練習後，我們建議你檢視初學者 AZD 課程，繼續學習安全性和生產力最佳做法。

| 時間| 模組  | 目標 |
|:---|:---|:---|
| 15 分鐘 | 簡介 | 奠定基礎，了解目標 |
| 30 分鐘 | 選擇 AI 範本 | 探索選項並挑選入門範本 | 
| 30 分鐘 | 驗證 AI 範本 | 將預設解決方案部署至 Azure |
| 30 分鐘 | 拆解 AI 範本 | 探索結構和設定 |
| 30 分鐘 | 設定 AI 範本 | 啟用並試用可用功能 |
| 30 分鐘 | 自訂 AI 範本 | 按照你的需要調整範本 |
| 30 分鐘 | 拆除基礎結構 | 清理並釋放資源 |
| 15 分鐘 | 總結及後續步驟 | 學習資源、工作坊挑戰 |
| | |

## 你將學到甚麼

你可以將 AZD 範本視為學習沙盒，用來探索 Microsoft Foundry 端對端開發的各種功能和工具。完成本工作坊後，你應該會對這個範疇的各種工具和概念有直觀的認識。

| 概念  | 目標 |
|:---|:---|
| **Azure Developer CLI** | 了解工具命令和工作流程|
| **AZD 範本**| 了解專案結構和設定|
| **Azure AI Agent**| 設定並部署 Microsoft Foundry 專案  |
| **Azure AI Search**| 透過代理程式啟用上下文工程 |
| <strong>可觀測性</strong>| 探索追蹤、監視和評估 |
| <strong>紅隊測試</strong>| 探索對抗性測試和緩解措施 |
| | |

## 工作坊模組

準備好開始了嗎？瀏覽工作坊模組：

- [模組 1：選擇 AI 範本](instructions/1-Select-AI-Template.md)
- [模組 2：驗證 AI 範本](instructions/2-Validate-AI-Template.md) 
- [模組 3：拆解 AI 範本](instructions/3-Deconstruct-AI-Template.md)
- [模組 4：設定 AI 範本](instructions/4-Configure-AI-Template.md)
- [模組 5：自訂 AI 範本](instructions/5-Customize-AI-Template.md)
- [模組 6：拆除基礎結構](instructions/6-Teardown-Infrastructure.md)
- [模組 7：總結及後續步驟](instructions/7-Wrap-up.md)

## 有意見嗎？

在此存放庫提交問題（加上標籤 `Workshop`），或加入我們的 [Discord](https://aka.ms/foundry/discord) 並在 `#get-help` 頻道發文

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->