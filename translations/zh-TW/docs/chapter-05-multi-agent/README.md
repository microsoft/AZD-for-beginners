# 第 5 章：多代理程式 AI 解決方案

**📚 課程**: [AZD 初學者指南](../../README.md) | **⏱️ 課程時間**: 2–3 小時 | **⭐ 難度**: 進階

---

## 概觀

本章涵蓋進階多代理程式架構模式、代理程式協調，以及生產環境部署所需的設計工作。

> **檢閱範圍:** 本章命令指南已依據 `azd 1.37.2`
> 於 11 月檢閱。該 [12 月範例驗證](../../examples/VALIDATION.md)
> 使用 `azd 1.40.2`；零售模型呼叫並不能證明多代理程式應用程式可正常運作。

## 學習目標

完成本章後，您將能夠：
- 了解多代理程式架構模式
- 部署協調式 AI 代理程式系統
- 實作代理程式對代理程式通訊
- 在正式環境部署前，確認實作與作業需求

---

## 📚 課程

| # | 課程 | 說明 | 時間 |
|---|--------|-------------|------|
| 1 | [多代理程式基礎](multi-agent-basics.md) | 實作：使用以下項目部署可運作的多代理程式應用程式 `azd up` | 45 分鐘 |
| 2 | [協調模式](../chapter-06-pre-deployment/coordination-patterns.md) | 代理程式協調策略 (將於第 6 章繼續) | 30 分鐘 |
| 3 | [ARM 範本部署](../../examples/retail-multiagent-arm-template/README.md) | 基礎架構雛形與合成模型檢查；不包含代理程式應用程式 | 視方案而定 |

> **從第 1 課開始.** 這是本章唯一可完整動手操作並部署的課程。第 2 課位於第 6 章 (此內容與部署前規劃共用)，而 [零售多代理程式解決方案](../../examples/retail-scenario.md) 是一份架構藍圖，也就是設計參考資料，而不是一鍵部署範本。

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

> **哪種方式?** 使用 `azd init --template` 從可運作的範例開始。使用 `azd ai agent init` 進行互動操作，或 `azd ai agent init --template <path-to-azure.yaml>` 採用目前的代理程式專案。請參閱 [AZD AI CLI 參考資料](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) 以了解版本需求與評估遷移資訊。

請在不同的空資料夾中分別執行這些替代方案。GA Foundry 工作流程需要 `azd >= 1.37.0`；其互動流程不會產生協調課程中的自訂 Service Bus 管線。如需本機測試、程式碼部署，以及新專案與重複使用專案的清理方式，請依照 [託管代理程式逐步指南](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga).

---

## 🤖 多代理程式架構

```mermaid
graph TD
    Orchestrator[Orchestrator Agent<br/>Routes requests, manages workflow] --> Customer[Customer Agent<br/>User queries, preferences]
    Orchestrator --> Inventory[Inventory Agent<br/>Stock levels, orders]
```

---

## 🎯 精選解決方案：零售多代理程式

此 [零售多代理程式解決方案](../../examples/retail-scenario.md) 提出
以下架構；這些代理程式並未透過其佔位
容器實作：

- <strong>客戶代理程式</strong>: 處理使用者互動與偏好設定
- <strong>庫存代理程式</strong>: 管理庫存與訂單處理
- <strong>協調器</strong>: 協調各代理程式之間的作業
- <strong>共享記憶體</strong>: 跨代理程式的脈絡管理

### 使用的服務

| 服務 | 用途 |
|---------|---------|
| Microsoft Foundry 模型 | 語言理解 |
| Azure AI Search | 產品目錄 |
| Cosmos DB | 代理程式狀態與記憶體 |
| Container Apps | 代理程式託管 |
| Application Insights | 監視 |

---

## 🔗 導覽

| 方向 | 章節 |
|-----------|---------|
| <strong>上一章</strong> | [第 4 章：基礎架構](../chapter-04-infrastructure/README.md) |
| <strong>下一章</strong> | [第 6 章：部署前](../chapter-06-pre-deployment/README.md) |

---

## 📖 相關資源

- [AI 代理程式指南](../chapter-02-ai-development/agents.md)
- [正式環境 AI 實務](../chapter-08-production/production-ai-practices.md)
- [AI 疑難排解](../chapter-07-troubleshooting/ai-troubleshooting.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->