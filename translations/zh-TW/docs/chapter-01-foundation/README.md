# 第 1 章：基礎與快速入門

**📚 課程**: [AZD 初學者指南](../../README.md) | **⏱️ 時長**: 包含首次部署需 75–120 分鐘；額外練習需要更長時間 | **⭐ 難度**: 初學者

---

## 概覽

本章將介紹 Azure Developer CLI (azd) 的基礎知識。您將學習核心概念、安裝工具，並將第一個應用程式部署至 Azure。

> **檢閱範圍:** 本章指令已依照 `azd 1.37.2` 於 11 月檢閱。
> 另行進行的 [12 月範例驗證](../../examples/VALIDATION.md) 使用
> `azd 1.40.2` ，並包含部分 Azure 即時檢查，而非每個課程片段。

## 學習目標

完成本章後，您將能夠：
- 了解 Azure Developer CLI 是什麼，以及它與 Azure CLI 有何不同
- 在您的平台上安裝並設定 AZD
- 使用 `azd up`
- 使用 `azd down`

---

## 📚 課程

| # | 課程 | 說明 | 時間 |
|---|--------|-------------|------|
| 1 | [AZD 基礎](azd-basics.md) | 核心概念、術語與專案結構 | 15 分鐘 |
| 2 | [安裝與設定](installation.md) | 依平台區分的安裝指南 | 10 分鐘 |
| 3 | [您的第一個專案](first-project.md) | 實作：將 Web 應用程式部署至 Azure | 20 分鐘 |
| 4 | [使用您自己的應用程式](bring-your-own-app.md) | 將 azd 加入您現有的專案 | 15 分鐘 |
| 5 | [開發容器與 Codespaces](dev-containers.md) | 使用開發容器打造可重現的 azd 環境 | 15 分鐘 |

---

## ✅ 從這裡開始：驗證您的設定

開始之前，請確認您的本機電腦已準備好使用第 1 章範本：

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

如果指令碼指出有缺少的工具，請先安裝這些工具，再繼續本章內容。

---

## 🚀 快速入門

在 Docker 執行中時，從存放庫根目錄執行這些 Bash 指令。請使用
維護中的本機 Flask 範例；較舊的 todo 範本已封存。

```bash
# Check installation
azd version

# Authenticate for AZD
# Optional: az login if you plan to run Azure CLI commands directly
azd auth login

# Review and deploy the local sample
cd examples/container-app/simple-flask-api
azd up

# Verify before cleanup
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"

# Review the selected environment before confirming removal
azd down
```

預期的健康狀態回應：HTTP 200，且 `"status": "healthy"`。請參閱
[範例指南](../../../../examples/container-app/simple-flask-api) 以進行 CRUD 檢查。
請在 Azure 中確認資源已移除；請勿將強制刪除或清除作為預設做法。

---

## ✅ 成功標準

完成本章後，您應該能夠：

```bash
azd version              # Shows installed version
azd env list             # Lists the initialized environment
azd up                   # Deploys to Azure
azd show                 # Displays running app URL
azd down                 # Review and remove the selected environment
```

---

## 🔗 導覽

| 方向 | 章節 |
|-----------|---------|
| <strong>下一章</strong> | [第 2 章：AI 優先開發](../chapter-02-ai-development/README.md) |
| <strong>跳至</strong> | [第 3 章：設定](../chapter-03-configuration/README.md) |

---

## 📖 相關資源

- [指令速查表](../../resources/cheat-sheet.md)
- [常見問題](../../resources/faq.md)
- [詞彙表](../../resources/glossary.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->