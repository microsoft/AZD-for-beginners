# 第 6 章：部署前規劃及驗證

**📚 課程**: [AZD 初學者指南](../../README.md) | **⏱️ 時長**: 閱讀需時 2–4 小時；改編實驗室需額外時間 | **⭐ 難度**: 中級至進階

---

## 概覽

本章介紹部署應用程式前的重要規劃及驗證步驟。了解如何透過妥善的容量規劃、SKU 選擇及部署前檢查，避免代價高昂的錯誤。

> **審閱範圍:** 本章的命令指引已根據 `azd 1.37.2`
> 於 11 月審閱。獨立的 [12 月範例驗證](../../examples/VALIDATION.md)
> 使用 `azd 1.40.2` ，並證明預覽和配額並非容量預留。
> 較長的課程片段並非完整的部署專案。

## 學習目標

完成本章後，你將能夠：
- 在部署前執行預檢
- 規劃容量並估算資源需求
- 選擇合適的 SKU 以優化成本
- 設定 Application Insights 以進行監察
- 了解多代理協調模式及其部署要求

---

## 📚 課程

| # | 課程 | 說明 | 時間 |
|---|--------|-------------|------|
| 1 | [預檢](preflight-checks.md) | 驗證部署前的設定 | 15 分鐘 |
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

- [ ] 已確認區域配額
- [ ] 已適當選擇 SKU
- [ ] 已檢視成本估算
- [ ] 命名慣例一致
- [ ] 安全性/已設定 RBAC

### 之前 `azd deploy`

- [ ] 已設定環境變數
- [ ] 機密已存於 Key Vault
- [ ] 已驗證連接字串
- [ ] 已設定健康狀態檢查

---

## 💰 SKU 選擇指南

| 工作負載 | 開發 | 正式環境 |
|----------|-------------|------------|
| Container Apps | 消耗型 | 消耗型或專用工作負載設定檔，視乎實際負載而定 |
| App Service | B1/B2 | P1v3 以上 |
| Azure OpenAI 模型 | 支援的隨用隨付部署類型 | 隨用隨付或已佈建輸送量；視乎模型/及地區而定 |
| AI Search | 免費/在限制範圍內使用 Basic | 按索引、複本及查詢負載選擇合適的 Basic 或 Standard 層級 |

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
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->