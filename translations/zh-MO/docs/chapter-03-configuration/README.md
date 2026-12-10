# 第 3 章：設定與驗證

**📚 課程**: [適合初學者的 AZD](../../README.md) | **⏱️ 時長**: 包括整合實踐在內，共 90-150 分鐘 | **⭐ 難度**: 中級

---

## 概覽

本章涵蓋 Azure Developer CLI 部署的環境設定、驗證模式及安全最佳實踐。

> 命令及設定審查目標：`azd 1.37.2`（2026 年 11 月）。審查期間未執行即時 Azure 資源佈建。

## 學習目標

完成本章後，你將能夠：
- 掌握 AZD 設定階層
- 管理多個環境（開發、預備、正式）
- 使用受管理身分實作安全驗證
- 設定環境專屬設定

---

## 📚 課程

| # | 課程 | 說明 | 時間 |
|---|--------|-------------|------|
| 1 | [設定指南](configuration.md) | 環境設定與管理 | 30 分鐘 |
| 2 | [驗證與安全性](authsecurity.md) | 受管理身分與 RBAC 模式 | 30 分鐘 |

---

## 🚀 快速入門

請在<strong>已初始化的 azd 應用程式</strong>根目錄執行，而非在課程儲存庫中執行。如果以下環境名稱已存在，請使用未被佔用的名稱。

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

`SKU_NAME` 僅供示範：只有在範本明確使用它時，才會影響基礎結構。一般的 `azd env set` 值會以純文字儲存在本機；它們並非安全的秘密儲存方式。

---

## 🔧 設定階層

請將三種不同的設定介面分開處理：全域偏好設定（`azd config`）、專案結構（`azure.yaml`）及各環境的值（`azd env`）。旗標只會覆寫其實際支援的設定；不存在可將任意環境變數普遍套用到 `azure.yaml` 或 Bicep 的疊加機制。

---

## 🔐 安全最佳實踐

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
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->