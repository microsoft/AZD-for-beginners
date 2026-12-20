# 第 5 章：多代理 AI 解決方案

**📚 課程**: [AZD 初學者指南](../../README.md) | **⏱️ 時長**: 2–3 小時 | **⭐ 複雜程度**: 進階

---

## 概覽

本章涵蓋進階多代理架構模式、代理協調，以及正式環境部署所需的設計工作。

> **審閱範圍:** 本章的命令指引已根據 `azd 1.37.2`
> 於 11 月進行審閱。該 [12 月範例驗證](../../examples/VALIDATION.md)
> 使用 `azd 1.40.2`；零售模型呼叫並不能證明多代理應用程式可正常運作。

## 學習目標

完成本章後，你將能夠：
- 了解多代理架構模式
- 部署協同運作的 AI 代理系統
- 實作代理之間的通訊
- 在正式環境部署前，識別實作及營運要求

---

## 📚 課程

| # | 課程 | 說明 | 時間 |
|---|--------|-------------|------|
| 1 | [多代理基礎](multi-agent-basics.md) | 實作：使用以下項目部署可正常運作的多代理應用程式 `azd up` | 45 分鐘 |
| 2 | [協調模式](../chapter-06-pre-deployment/coordination-patterns.md) | 代理協調策略 (會在第 6 章繼續介紹) | 30 分鐘 |
| 3 | [ARM 範本部署](../../examples/retail-multiagent-arm-template/README.md) | 基礎設施骨架及合成模型檢查；不包含代理應用程式 | 視乎計劃而定 |

> **從課程 1 開始.** 這是本章唯一一節可完整動手操作並部署的課程。課程 2 位於第 6 章 (此課程亦適用於部署前規劃)，而 [零售多代理解決方案](../../examples/retail-scenario.md) 則是一份架構藍圖——用作設計參考，而非一鍵範本。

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

> **應採用哪種方法?** 使用 `azd init --template` 以從可運作的範例開始。使用 `azd ai agent init` 以互動方式操作，或 `azd ai agent init --template <path-to-azure.yaml>` 以採用現有代理專案。請參閱 [AZD AI CLI 參考資料](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) 了解版本要求及評估遷移。

請在不同的空資料夾中執行這些替代方案。GA Foundry 工作流程需要 `azd >= 1.37.0`；其互動流程不會產生協調課程中的自訂 Service Bus 管道。如需本機測試、程式碼部署，以及清理新建或重用專案，請參閱 [託管代理逐步指南](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga).

---

## 🤖 多代理架構

```mermaid
graph TD
    Orchestrator[Orchestrator Agent<br/>Routes requests, manages workflow] --> Customer[Customer Agent<br/>User queries, preferences]
    Orchestrator --> Inventory[Inventory Agent<br/>Stock levels, orders]
```

---

## 🎯 精選解決方案：零售多代理

以下 [零售多代理解決方案](../../examples/retail-scenario.md) 提出以下架構；這些代理並未透過其佔位
容器
實作：

- <strong>客戶代理</strong>: 處理使用者互動及偏好設定
- <strong>庫存代理</strong>: 管理庫存及訂單處理
- <strong>協調器</strong>: 協調各代理之間的運作
- <strong>共用記憶體</strong>: 跨代理的上下文管理

### 使用的服務

| 服務 | 用途 |
|---------|---------|
| Microsoft Foundry 模型 | 語言理解 |
| Azure AI Search | 產品目錄 |
| Cosmos DB | 代理狀態及記憶體 |
| Container Apps | 代理託管 |
| Application Insights | 監控 |

---

## 🔗 導覽

| 方向 | 章節 |
|-----------|---------|
| <strong>上一章</strong> | [第 4 章：基礎設施](../chapter-04-infrastructure/README.md) |
| <strong>下一章</strong> | [第 6 章：部署前準備](../chapter-06-pre-deployment/README.md) |

---

## 📖 相關資源

- [AI 代理指南](../chapter-02-ai-development/agents.md)
- [正式環境 AI 實務](../chapter-08-production/production-ai-practices.md)
- [AI 疑難排解](../chapter-07-troubleshooting/ai-troubleshooting.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->