# 第 6 章：部署前規劃與驗證

**📚 課程**: [AZD For Beginners](../../README.md) | **⏱️ 時間**: 閱讀需時 2–4 小時；適配實驗另需時間 | **⭐ 難度**: 中級至高級

---

## 概覽

本章涵蓋部署應用程式前的重要規劃和驗證步驟。了解如何透過妥善的容量規劃、SKU 選擇和部署前檢查，避免代價高昂的錯誤。

> **審閱範圍:** 本章的命令指引已對照 `azd 1.37.2`
> 於 11 月審閱。獨立的 [12 月範例驗證](../../examples/VALIDATION.md)
> 使用 `azd 1.40.2` ，並示範預覽和配額並非容量
> 預留。較長的課程片段並非完整的部署專案。

## 學習目標

完成本章後，你將能夠：
- 在部署前執行部署前檢查
- 規劃容量並估算資源需求
- 選擇合適的 SKU 以優化成本
- 設定 Application Insights 以進行監察
- 了解多代理協調模式及其部署要求

---

## 📚 課程

| # | 課程 | 說明 | 時間 |
|---|--------|-------------|------|
| 1 | [部署前檢查](preflight-checks.md) | 在部署前驗證設定 | 15 分鐘 |
| 2 | [容量規劃](capacity-planning.md) | 估算資源需求 | 20 分鐘 |
| 3 | [SKU 選擇](sku-selection.md) | 選擇合適的定價層級 | 15 分鐘 |
| 4 | [Application Insights](application-insights.md) | 設定監察 | 20 分鐘 |
| 5 | [協調模式](coordination-patterns.md) | 進階多代理協調設計 | 60–75 分鐘 |

---

## 🚀 快速入門

```bash
# Check subscription quotas
az vm list-usage --location eastus --output table

# Preview infrastructure changes (inspect template hooks before running)
azd provision --preview

# Validate Bicep syntax
az bicep build --file infra/main.bicep

# Check environment configuration
azd env get-values
```

---

## ☑️ 部署前檢查清單

### 之前 `azd provision`

- [ ] 已驗證區域配額
- [ ] 已選擇合適的 SKU
- [ ] 已檢視成本估算
- [ ] 命名慣例一致
- [ ] 安全性/已設定 RBAC

### 之前 `azd deploy`

- [ ] 已設定環境變數
- [ ] 機密資料已存放於 Key Vault
- [ ] 已驗證連接字串
- [ ] 已設定健康狀況檢查

---

## 💰 SKU 選擇指南

| 工作負載 | 開發 | 生產環境 |
|----------|-------------|------------|
| Container Apps | Consumption | Consumption 或專用工作負載設定檔，視乎測量所得的負載而定 |
| App Service | B1/B2 | P1v3+ |
| Azure OpenAI 模型 | 支援的隨用隨付部署類型 | 隨用隨付或已佈建輸送量；模型/視乎區域而定 |
| AI Search | 免費/限制範圍內的 Basic | 根據索引、複本和查詢負載選用合適規格的 Basic 或 Standard 層級 |

---

## 🔗 導覽

| 方向 | 章節 |
|-----------|---------|
| <strong>上一章</strong> | [第 5 章：多代理](../chapter-05-multi-agent/README.md) |
| <strong>下一章</strong> | [第 7 章：疑難排解](../chapter-07-troubleshooting/README.md) |

---

## 📖 相關資源

- [設定指南](../chapter-03-configuration/configuration.md)
- [部署指南](../chapter-04-infrastructure/deployment-guide.md)
- [常見問題](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->