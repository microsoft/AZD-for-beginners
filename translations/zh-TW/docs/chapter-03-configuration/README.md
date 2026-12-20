# 第 3 章：設定與驗證

**📚 課程**: [AZD 初學者指南](../../README.md) | **⏱️ 時長**: 90–150 分鐘（含整合練習） | **⭐ 難度**: 中級

---

## 概覽

本章涵蓋 Azure Developer CLI 部署的環境設定、驗證模式與安全性最佳做法。

> **檢視範圍:** 本章的命令已於 `azd 1.37.2` 年 11 月檢視。
> 另行進行的 [12 月範例驗證](../../examples/VALIDATION.md) 則使用
> `azd 1.40.2` 並包含部分 Azure 即時檢查，而非涵蓋每個課程片段。

## 學習目標

完成本章後，您將能：
- 熟悉 AZD 設定階層
- 管理多個環境 (開發、預備、正式環境)
- 使用受控識別實作安全驗證
- 設定環境專屬設定

---

## 📚 課程

| # | 課程 | 說明 | 時間 |
|---|--------|-------------|------|
| 1 | [設定指南](configuration.md) | 環境設定與管理 | 30 分鐘 |
| 2 | [驗證與安全性](authsecurity.md) | 受控識別與 RBAC 模式 | 30 分鐘 |

---

## 🚀 快速入門

請在已初始化的 **azd 應用程式根目錄中執行，而非在課程存放庫中。若這些環境名稱已存在，請改用未使用的名稱。**, （這些環境名稱已存在時，請使用未使用的名稱。）

```bash
# Create multiple environments
azd env new dev
azd env new staging
azd env new prod

# Switch environments
azd env select prod

# Set environment variables
azd env set AZURE_LOCATION eastus
azd env set SKU_NAME P1v3

# View configuration
azd env get-values
```

`SKU_NAME` 僅供說明：只有在範本明確使用此值時，它才會影響基礎結構。一般的 `azd env set` 值會以純文字儲存在本機；這不是安全的機密儲存方式。

---

## 🔧 設定階層

請將三種不同的設定範圍分開：全域偏好設定 (`azd config`)、專案結構 (`azure.yaml`)以及每個環境的值 (`azd env`)。旗標只會覆寫其實際支援的設定；任意環境變數不會通用地覆疊到 `azure.yaml` 或 Bicep。

---

## 🔐 安全性最佳做法

```bash
# Runtime managed identity must be enabled in infrastructure and granted RBAC.
# To authenticate azd itself on an Azure host with an assigned identity:
# azd auth login --managed-identity

# Check AZD authentication status
azd auth login --check-status

# Optional: verify Azure CLI context if you plan to run az commands
az account show

# Re-authenticate if needed
azd auth login

# Optional: refresh Azure CLI authentication for az commands
az login
```

---

## 🔗 導覽

| 方向 | 章節 |
|-----------|---------|
| <strong>上一章</strong> | [第 2 章：AI 開發](../chapter-02-ai-development/README.md) |
| <strong>下一章</strong> | [第 4 章：基礎結構](../chapter-04-infrastructure/README.md) |

---

## 📖 相關資源

- [部署前檢查](../chapter-06-pre-deployment/README.md)
- [疑難排解](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->