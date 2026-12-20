# 第 8 章：生產環境與企業模式

**📚 課程**: [AZD 初學者指南](../../README.md) | **⏱️ 時長**: 2 至 3 小時 | **⭐ 複雜程度**: 進階

---

## 概覽

本章介紹適用於企業的部署模式、安全強化、監控，以及生產環境 AI 工作負載的成本最佳化。

這是一份架構參考資料，並非可直接完整部署的生產環境範本。範例省略了必須在你自己的應用程式中補充並測試的整合細節；閱讀檢查清單並不代表已獲認證可供生產環境使用。

> **Foundry GA 更新 (2026-11-09):** 使用 `azd >= 1.37.0` 以及正式推出的 `microsoft.foundry` 1.0 套件來處理 Foundry 工作流程；評估功能須另外安裝。請參閱 [版本範圍與遷移](production-ai-practices.md#recent-release-changes-and-fixes) 以及 [已驗證管線範例](production-ai-practices.md#cicd-pipeline-configuration)。這是文件審查，並非即時部署驗證，亦不代表所有可選預覽功能均已正式推出。

> **範例證據 (2026-12-10):** 請參閱 [azd 1.40.2 驗證記錄](../../examples/VALIDATION.md)
> ，了解特定即時應用程式檢查項目及尚待解決的問題。這些檢查並不能
> 證明已達到生產環境就緒狀態、具備復原能力，或已部署此處所述的模式。

## 學習目標

完成本章後，你將能夠：
- 部署具備多區域復原能力的應用程式
- 實作企業安全模式
- 設定全面的監控
- 大規模最佳化成本
- 設定 CI/CD 管線並使用 AZD

---

## 📚 課程

| # | 課程 | 說明 | 時間 |
|---|--------|-------------|------|
| 1 | [生產環境 AI 實務](production-ai-practices.md) | 企業部署模式 | 90 分鐘 |

---

## 🚀 生產環境檢查清單

- [ ] 部署至多個區域以提升復原能力
- [ ] 使用受管理識別進行驗證 (不需金鑰)
- [ ] 使用 Application Insights 進行監控
- [ ] 已設定成本預算及警示
- [ ] 已啟用安全性掃描
- [ ] CI/CD 管線整合
- [ ] 災難復原計劃

---

## 🏗️ 架構模式

### 模式 1：微服務 AI

```mermaid
graph LR
    Gateway[API Gateway] --> AI[AI Service] --> Models[Microsoft Foundry Models]
    Gateway --> Auth[Auth Service]
    AI --> Data[Data Store]
```

### 模式 2：事件驅動 AI

```mermaid
graph LR
    EventGrid[Event Grid] --> Functions[Functions] --> Pipeline[AI Pipeline]
```

---

## 🔐 安全性最佳實務

```bicep
// Illustrative properties from different resources, NOT a standalone Bicep file.
// Attach identity to the application host:
identity: {
  type: 'SystemAssigned'
}

// AI account properties (also require private endpoints, DNS and app connectivity):
properties: {
  publicNetworkAccess: 'Disabled'
  networkAcls: {
    defaultAction: 'Deny'
  }
}
```

---

## 💰 成本最佳化

| 策略 | 主要限制 |
|----------|---------|
| 縮至零 (Container Apps) | 需要合適的觸發條件；其他服務仍會產生費用 |
| 開發環境使用用量方案 | 比較所選服務的定價及工作負載 |
| 排程式擴展 | 透過支援的基礎架構/自動化進行擴展 |
| 預留/已佈建容量 | 僅限支援此功能的情況；承諾用量可能會增加閒置成本 |

使用 [完整預算資源模式](production-ai-practices.md#2-cost-monitoring-and-budgets) 並設定有效的開始日期、計費範圍、收件者及權限。預算會發出警示，但不會限制支出。節省金額取決於實際使用率，亦不保證可達到特定百分比。

---

## 📊 監控設定

```bash
# Open the Application Insights logs view (requires configured monitoring)
azd monitor --logs

# Check Application Insights
azd monitor --overview

# View metrics
az monitor metrics list --resource <resource-id>
```

---

## 🔗 導覽

| 方向 | 章節 |
|-----------|---------|
| <strong>上一章</strong> | [第 7 章：疑難排解](../chapter-07-troubleshooting/README.md) |
| <strong>課程完成</strong> | [課程首頁](../../README.md) |

---

## 📖 相關資源

- [AI 代理程式指南](../chapter-02-ai-development/agents.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)
- [多代理程式解決方案](../chapter-05-multi-agent/README.md)
- [微服務範例](../../examples/microservices/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->