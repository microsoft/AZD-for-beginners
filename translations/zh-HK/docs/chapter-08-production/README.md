# 第 8 章：生產環境與企業模式

**📚 課程**: [AZD For Beginners](../../README.md) | **⏱️ 時長**: 2–3 小時 | **⭐ 複雜程度**: 進階

---

## 概覽

本章涵蓋適用於企業的部署模式、安全強化、生產環境 AI 工作負載的監控及成本最佳化。

這是架構參考資料，並非可完整部署的生產環境範本。範例省略了必須在你的應用程式中補充並測試的整合細節；閱讀檢查清單並不代表已獲認證適用於生產環境。

> **Foundry 正式推出更新 (2026-11-09):** 使用 `azd >= 1.37.0` 以及正式推出的 `microsoft.foundry` 1.0 套件來執行 Foundry 工作流程；評估功能需另外安裝。請參閱 [發行範圍與遷移](production-ai-practices.md#recent-release-changes-and-fixes) 以及 [已驗證管線範例](production-ai-practices.md#cicd-pipeline-configuration)。這是文件審核，並非即時部署驗證，也不代表所有選用的預覽功能均已正式推出。

> **範例證據 (2026-12-10):** 請參閱 [azd 1.40.2 驗證記錄](../../examples/VALIDATION.md)
> ，了解特定即時應用程式檢查及尚待解決的問題。這些檢查並不能
> 證明已準備好投入生產環境、具備復原能力，或已部署此處的模式。

## 學習目標

完成本章後，你將能夠：
- 部署具備多區域復原能力的應用程式
- 實作企業級安全模式
- 設定全面的監控
- 大規模最佳化成本
- 設定 CI/使用 AZD 設定 CD 管線

---

## 📚 課程

| # | 課程 | 說明 | 時間 |
|---|--------|-------------|------|
| 1 | [生產環境 AI 實務](production-ai-practices.md) | 企業部署模式 | 90 分鐘 |

---

## 🚀 生產環境檢查清單

- [ ] 部署至多個區域以提升復原能力
- [ ] 使用受控識別進行驗證 (不使用金鑰)
- [ ] 使用 Application Insights 進行監控
- [ ] 設定成本預算與警示
- [ ] 啟用安全性掃描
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

## 🔐 安全最佳做法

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
| 縮減至零 (Container Apps) | 需要合適的觸發程序；其他服務仍會產生成本 |
| 開發環境使用用量層級 | 比較所選服務的定價與工作負載 |
| 排程縮放 | 透過受支援的基礎架構進行縮放/自動化 |
| 預留容量/佈建容量 | 僅在受支援時使用；承諾用量可能增加閒置成本 |

使用 [完整的預算資源模式](production-ai-practices.md#2-cost-monitoring-and-budgets) 並設定有效的開始日期、計費範圍、收件者及權限。預算會傳送警示，但不會限制支出。節省金額取決於實際使用率，並不保證可達指定百分比。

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
| <strong>課程已完成</strong> | [課程首頁](../../README.md) |

---

## 📖 相關資源

- [AI 代理程式指南](../chapter-02-ai-development/agents.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)
- [多代理程式解決方案](../chapter-05-multi-agent/README.md)
- [微服務範例](../../examples/microservices/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->