# 第 7 章：疑難排解與偵錯

**📚 課程**: [AZD 初學者指南](../../README.md) | **⏱️ 時長**: 1–1.5 小時 | **⭐ 難度**: 中級

---

## 概覽

本章將協助您診斷並解決使用 Azure Developer CLI 時常見的問題，涵蓋部署失敗及 AI 專屬問題。

> **檢閱範圍:** 本章的命令指引已對照 `azd 1.37.2`
> 於 11 月檢閱。另行進行的 [12 月範例驗證](../../examples/VALIDATION.md)
> 使用 `azd 1.40.2` 並記錄實際的服務失敗情況與限制。
> 請替換範例中的資源名稱和 ID；切勿公開未經處理的私人診斷資訊。

## 學習目標

完成本章後，您將能夠：
- 診斷常見的 AZD 部署失敗問題
- 偵錯驗證與權限問題
- 解決 AI 服務連線問題
- 使用 Azure 入口網站和 CLI 進行疑難排解

---

## 📚 課程內容

| # | 課程 | 說明 | 時間 |
|---|--------|-------------|------|
| 1 | [常見問題](common-issues.md) | 常見問題 | 30 分鐘 |
| 2 | [偵錯指南](debugging.md) | 逐步偵錯策略 | 45 分鐘 |
| 3 | [AI 疑難排解](ai-troubleshooting.md) | AI 專屬問題 | 30 分鐘 |

---

## 🚨 快速修正

### 驗證問題
```bash
# Required for AZD workflows
azd auth login

# Optional if you are also using Azure CLI commands directly
az login

azd auth login --check-status
```

### 佈建失敗
```bash
azd show
azd monitor --logs
az deployment sub list --query "[?properties.provisioningState!='Succeeded']"
```

### 資源衝突
請先檢查現有資源和部署錯誤。請勿為了解決名稱衝突而刪除共用或正式環境。若要建立 **新的可拋棄式環境，**, 請使用唯一名稱：

```bash
azd env new different-name
azd up
```

### 超出配額
```bash
az vm list-usage --location eastus --output table
# Check the affected service's own quotas, not just VM quotas.
# For a new environment only, choose a supported region with available quota.
```

變更 `AZURE_LOCATION` 不會移動現有資源，且可能導致重新部署時發生位置衝突。

---

## 📋 錯誤代碼參考

| 錯誤 | 原因 | 解決方案 |
|-------|-------|----------|
| `AuthenticationError` | 尚未登入 | `azd auth login` |
| `ResourceNotFound` | 缺少資源 | 檢查資源名稱 |
| `QuotaExceeded` | 訂用帳戶限制 | 申請提高配額 |
| `InvalidTemplate` | Bicep 語法錯誤 | `az bicep build` |
| `Conflict` | 資源已存在 | 使用新名稱或刪除資源 |
| `Forbidden` | 權限不足 | 檢查 RBAC 角色 |

---

## 🔄 重設與復原

```bash
# Soft reset (keep resources, redeploy code)
azd deploy

# Hard reset (delete everything, start fresh)
azd down
azd up
```

完整重設會刪除資料，且可能變更端點。請先備份，並檢閱互動式刪除提示。 `--force --purge` 只有在預計進行不可復原的刪除作業時，才適用於可拋棄式環境。

---

## 🔗 導覽

| 方向 | 章節 |
|-----------|---------|
| <strong>上一章</strong> | [第 6 章：部署前準備](../chapter-06-pre-deployment/README.md) |
| <strong>下一章</strong> | [第 8 章：正式環境](../chapter-08-production/README.md) |

---

## 📖 相關資源

- [部署前檢查](../chapter-06-pre-deployment/preflight-checks.md)
- [設定指南](../chapter-03-configuration/configuration.md)
- [AZD GitHub 問題](https://github.com/Azure/azure-dev/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->