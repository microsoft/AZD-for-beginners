# 第 1 章：基礎與快速入門

**📚 課程**: [AZD 初學者指南](../../README.md) | **⏱️ 時長**: 75–120 分鐘（包括首次部署）；額外練習需要更長時間 | **⭐ 難度**: 初級

---

## 概覽

本章介紹 Azure Developer CLI (azd) 的基礎知識。你將學習核心概念、安裝工具，並將你的第一個應用程式部署至 Azure。

> **審核範圍:** 本章的命令已於 11 月根據 `azd 1.37.2` 進行審核。
> 另外進行的 [12 月範例驗證](../../examples/VALIDATION.md) 會使用
> `azd 1.40.2` ，並包括部分即時 Azure 檢查，而非每個課程片段。

## 學習目標

完成本章後，你將能夠：
- 了解 Azure Developer CLI 是甚麼，以及它與 Azure CLI 有何不同
- 在你的平台上安裝並設定 AZD
- 使用 `azd up`
- 使用 `azd down`

---

## 📚 課程

| # | 課程 | 說明 | 時間 |
|---|--------|-------------|------|
| 1 | [AZD 基礎知識](azd-basics.md) | 核心概念、術語和專案結構 | 15 分鐘 |
| 2 | [安裝與設定](installation.md) | 各平台專用的安裝指南 | 10 分鐘 |
| 3 | [你的第一個專案](first-project.md) | 實作：將網頁應用程式部署至 Azure | 20 分鐘 |
| 4 | [使用你自己的應用程式](bring-your-own-app.md) | 將 azd 加入你已有的專案 | 15 分鐘 |
| 5 | [開發容器與 Codespaces](dev-containers.md) | 使用開發容器建立可重現的 azd 環境 | 15 分鐘 |

---

## ✅ 由此開始：驗證你的設定

開始之前，請確認你的本機電腦已準備就緒，可使用第 1 章範本：

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

如果指令碼指出缺少工具，請先安裝這些工具，再繼續本章。

---

## 🚀 快速入門

在 Docker 執行時，於儲存庫根目錄執行以下 Bash 命令。請使用
目前維護中的本機 Flask 範例；較舊的 todo 範本已封存。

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

預期的健康狀態回應：HTTP 200，並包含 `"status": "healthy"`。請參閱
[範例指南](../../../../examples/container-app/simple-flask-api) 以執行 CRUD 檢查。
請在 Azure 確認資源已移除；不要預設使用 force 或 purge。

---

## ✅ 成功準則

完成本章後，你應該能夠：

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

- [命令速查表](../../resources/cheat-sheet.md)
- [常見問題](../../resources/faq.md)
- [詞彙表](../../resources/glossary.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->