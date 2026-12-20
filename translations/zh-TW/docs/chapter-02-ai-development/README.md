# 第 2 章：AI 優先開發

**📚 課程**: [AZD 初學者指南](../../README.md) | **⏱️ 時長**: 包含工作坊共 4 至 5 小時 | **⭐ 難度**: 中級

---

## 概觀

本章著重於使用 Azure Developer CLI 和 Microsoft Foundry 服務部署 AI 應用程式，從簡易的 AI 聊天應用程式到搭配工具的智慧型代理程式。

> **Foundry 正式推出更新 (2026-11-09):** 此 `microsoft.foundry` 1.0 套件已 [正式推出](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)。 `azd >= 1.37.0`；評估功能仍需另外安裝。此 [代管代理程式操作指南](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) 涵蓋本機 Agent Inspector 測試及遠端程式碼部署。這是文件檢視，而非即時部署驗證；選用的預覽功能仍維持各自的狀態。

> **範例佐證 (2026-12-10):** 這份 [azd 1.40.2 驗證記錄](../../examples/VALIDATION.md)
> 包含無密碼的本機聊天 CLI 推論。這並未驗證
> 代管代理程式操作指南、評估功能或完整的外部 RAG/代理程式應用程式。

## 學習目標

完成本章後，您將能夠：
- 使用預先建置的 AZD 範本部署 AI 應用程式
- 了解 Microsoft Foundry 與 AZD 的整合
- 安裝正式版套件，並在將代管代理程式的原始碼部署至 Foundry 前於本機測試
- 檢視 `azure.yaml`、評估資產，以及新建與重複使用專案時的清理方式
- 設定及自訂搭配工具的 AI 代理程式
- 部署 RAG (檢索增強生成) 應用程式

---

## 📚 課程

| # | 課程 | 說明 | 時間 |
|---|--------|-------------|------|
| 1 | [Microsoft Foundry 整合](microsoft-foundry-integration.md) | 正式版套件、代管代理程式從本機到雲端的工作流程，以及評估功能 | 60 分鐘 |
| 2 | [AI 代理程式指南](agents.md) | 部署搭配工具的智慧型代理程式 | 45 分鐘 |
| 3 | [AI 模型部署](ai-model-deployment.md) | 部署及設定 AI 模型 | 30 分鐘 |
| 4 | [AI 工作坊實驗室](ai-workshop-lab.md) | 實作：探索範本並規劃轉換方式 | 2 至 3 小時 |

---

## 🚀 快速入門

在新的空白目錄中選擇一個選項。結尾的 `.` 會初始化目前目錄；否則 AZD 可以建立子目錄，而不會變更 Shell 的工作目錄。

若要採用 <strong>正式版代管代理程式程式碼部署流程</strong>, 請從 [引導式操作指南](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)開始。此流程需要 AZD 1.37.0 以上版本、最新版 uv、Python 3.13 以上版本、Foundry 權限及模型配額。下方的完整應用程式範本是其他選項，並非使用該操作指南的必要條件。

```bash
# Option 1: RAG Chat Application
azd init --template azure-search-openai-demo .
azd up

# Option 2: AI Agents
azd init --template get-started-with-ai-agents .
azd up

# Option 3: Quick Chat App
azd init --template openai-chat-app-quickstart .
azd up
```

---

## 🤖 精選 AI 範本

| 範本 | 說明 | 服務 |
|----------|-------------|----------|
| [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) | 附有引用來源的 RAG 聊天 | OpenAI + AI Search |
| [get-started-with-ai-agents](https://github.com/Azure-Samples/get-started-with-ai-agents) | 搭配工具的 AI 代理程式 | AI Agent Service |
| [openai-chat-app-quickstart](https://github.com/Azure-Samples/openai-chat-app-quickstart) | 基本 AI 聊天 | OpenAI + Container Apps |

---

## 💰 成本注意事項

這些僅為示意範圍，並非報價或上限；模型流量、Search/運算 SKU、區域及選用功能都可能使成本超出此範圍。佈建前，請先查看所選範例目前的定價指引。

| 環境 | 每月預估成本 |
|-------------|----------------------|
| 開發 | $80-150 |
| 預備 | $150-300 |
| 正式環境 | $300-3,500+ |

**清理:** 確認前請先檢視 `azd down` ：若是新建立的 Foundry 專案，這會刪除資源群組及其中的所有內容。若是重複使用的 Foundry 專案，則會保留專案和代理程式資源；請依照 [操作指南中的清理指引](microsoft-foundry-integration.md#7-clean-up-deliberately) 另行移除不需要的資源。

---

## 🔗 導覽

| 方向 | 章節 |
|-----------|---------|
| <strong>上一章</strong> | [第 1 章：基礎](../chapter-01-foundation/README.md) |
| <strong>下一章</strong> | [第 3 章：設定](../chapter-03-configuration/README.md) |
| <strong>跳至</strong> | [第 8 章：正式環境模式](../chapter-08-production/README.md) |

---

## 📖 相關資源

- [AI 疑難排解](../chapter-07-troubleshooting/ai-troubleshooting.md)
- [正式環境 AI 實務](../chapter-08-production/production-ai-practices.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->