# 第 4 章：基礎設施即程式碼與部署

**📚 課程**: [AZD 初學者指南](../../README.md) | **⏱️ 時長**: 閱讀需時 2–3 小時；部署練習請預留額外時間 | **⭐ 難度**: 中級

---

## 概覽

本章涵蓋基礎設施即程式碼 (IaC) 模式、使用 Bicep 範本佈建資源，以及透過 Azure Developer CLI 採用的部署策略。

> **審閱範圍:** 本章指令已根據 `azd 1.37.2` 於 11 月進行審閱。
> 獨立的 [12 月範例驗證](../../examples/VALIDATION.md) 會使用
> `azd 1.40.2` 並包含部分 Azure 即時檢查，而非涵蓋每個課程片段。

## 學習目標

完成本章後，你將能夠：
- 了解 Bicep 範本的結構和語法
- 使用 `azd provision`
- 使用 `azd deploy`
- 實施藍綠部署和滾動部署策略

---

## 📚 課程

| # | 課程 | 說明 | 時間 |
|---|--------|-------------|------|
| 1 | [佈建資源](provisioning.md) | 使用 AZD 管理 Azure 資源 | 45 分鐘 |
| 2 | [部署指南](deployment-guide.md) | 應用程式部署策略 | 45 分鐘 |
| 3 | [編寫自己的範本](custom-templates.md) | 建置並發佈可重複使用的 azd 範本 | 30 分鐘 |

---

## 🚀 快速入門

在存放庫根目錄執行，使用維護中的 Flask 範例，並確保 Docker 正在執行。
先預覽，再只在你選擇的學習環境中佈建和部署。

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new infrastructure-practice

# Preview what will be created
azd provision --preview

# Provision infrastructure only
azd provision

# Deploy code only
azd deploy

# Verify the application, not just provisioning
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

或者， `azd up` 會同時執行佈建和部署；請勿將其視為
額外的必需步驟。驗證後，檢查 `azd down` 並確認
移除所選環境中的資源。

---

## 📁 AZD 專案結構

```
my-project/
├── azure.yaml            # ← Project definition
├── infra/                # ← Infrastructure as Code
│   ├── main.bicep        # Entry point
│   ├── main.parameters.json
│   └── modules/          # Reusable components
│       ├── web.bicep
│       └── database.bicep
└── src/                  # Application code
    └── api/
```

---

## 🔧 基本指令

| 指令 | 說明 |
|---------|-------------|
| `azd init` | 初始化專案 |
| `azd provision` | 建立 Azure 資源 |
| `azd deploy` | 部署應用程式程式碼 |
| `azd up` | 佈建 + 部署 |
| `azd down` | 檢查並刪除所選環境中受管理的資源 |

---

## 🔗 導覽

| 方向 | 章節 |
|-----------|---------|
| <strong>上一章</strong> | [第 3 章：設定](../chapter-03-configuration/README.md) |
| <strong>下一章</strong> | [第 5 章：多代理程式方案](../chapter-05-multi-agent/README.md) |

---

## 📖 相關資源

- [部署前檢查](../chapter-06-pre-deployment/README.md)
- [容器應用程式範例](../../examples/container-app/README.md)
- [資料庫應用程式範例](../../examples/database-app/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->