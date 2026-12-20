# 第5章：多代理 AI 解決方案

**📚 課程**: [AZD For Beginners](../../README.md) | **⏱時長**: 2–3 小時 | **⭐ 複雜程度**: 進階

---

## 概覽

本章涵蓋進階多代理架構模式、代理協調，以及正式環境部署所需的設計工作。

> **檢視範圍:** 章節指令指南已根據 `azd 1.37.2`
> 於11月進行檢視。該 [12月範例驗證](../../examples/VALIDATION.md)
> 使用 `azd 1.40.2`；零售模型呼叫並不能證明多代理應用程式可正常運作。

## 學習目標

完成本章後，您將能夠：
- 了解多代理架構模式
- 部署協同運作的 AI 代理系統
- 實作代理之間的通訊
- 在正式環境部署前識別實作與營運要求

---

## 📚 課程

| # | 課程 | 說明 | 時間 |
|---|--------|-------------|------|
| 1 | [多代理基礎](multi-agent-basics.md) | 實作：使用以下項目部署可正常運作的多代理應用程式： `azd up` | 45 分鐘 |
| 2 | [協調模式](../chapter-06-pre-deployment/coordination-patterns.md) | 代理協調策略 (將於第6章繼續) | 30 分鐘 |
| 3 | [ARM 範本部署](../../examples/retail-multiagent-arm-template/README.md) | 基礎架構樣板與合成模型檢查；不包含代理應用程式 | 視計劃而定 |

> **從第1課開始.** 這是本章中唯一一課完全提供實作體驗且可部署。第2課位於第6章 (其內容與部署前規劃共用)，而 [Retail Multi-Agent Solution](../../examples/retail-scenario.md) 是一份架構藍圖，作為設計參考，而非一鍵部署範本。

---

## 🚀 快速入門

```bash
# Option 1: Deploy the multi-agent template used in Lesson 1
azd init --template Azure-Samples/contoso-creative-writer .
azd up

# Option 2: Initialize a Foundry agent interactively with the GA bundle
azd ext install microsoft.foundry
azd ai agent init
azd up
```

> **採用哪種方法?** 使用 `azd init --template` 從可正常運作的範例開始。可互動地使用 `azd ai agent init` ，或 `azd ai agent init --template <path-to-azure.yaml>` 採用現有代理專案。請參閱 [AZD AI CLI 參考資料](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) 以了解版本要求和評估遷移資訊。

請在各自的空白資料夾中執行這些替代方案。GA Foundry 工作流程需要 `azd >= 1.37.0`；其互動流程不會產生協調課程中的自訂 Service Bus 管道。如需本機測試、程式碼部署，以及新專案與重用專案的清理指引，請參閱 [託管代理逐步指南](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga).

---

## 🤖 多代理架構

```mermaid
graph TD
    Orchestrator[Orchestrator Agent<br/>Routes requests, manages workflow] --> Customer[Customer Agent<br/>User queries, preferences]
    Orchestrator --> Inventory[Inventory Agent<br/>Stock levels, orders]
```

---

## 🎯 精選解決方案：Retail Multi-Agent

此 [Retail Multi-Agent Solution](../../examples/retail-scenario.md) 提出了
以下架構；這些代理並未透過其佔位用的
容器實作：

- <strong>客戶代理</strong>: 處理使用者互動與偏好設定
- <strong>庫存代理</strong>: 管理庫存與訂單處理
- <strong>協調器</strong>: 協調代理之間的運作
- <strong>共用記憶體</strong>: 跨代理的內容管理

### 使用的服務

| 服務 | 用途 |
|---------|---------|
| Microsoft Foundry Models | 語言理解 |
| Azure AI Search | 產品目錄 |
| Cosmos DB | 代理狀態與記憶體 |
| Container Apps | 代理託管 |
| Application Insights | 監控 |

---

## 🔗 導覽

| 方向 | 章節 |
|-----------|---------|
| <strong>上一章</strong> | [第4章：基礎架構](../chapter-04-infrastructure/README.md) |
| <strong>下一章</strong> | [第6章：部署前準備](../chapter-06-pre-deployment/README.md) |

---

## 📖 相關資源

- [AI 代理指南](../chapter-02-ai-development/agents.md)
- [正式環境 AI 實務](../chapter-08-production/production-ai-practices.md)
- [AI 疑難排解](../chapter-07-troubleshooting/ai-troubleshooting.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->