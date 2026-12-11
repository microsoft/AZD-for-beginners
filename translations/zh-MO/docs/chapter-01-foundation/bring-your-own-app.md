# 自備應用程式 — 將 azd 加入現有專案

**章節導覽:**
- **📚 課程首頁**: [AZD 初學者指南](../../README.md)
- **📖 目前章節**: 第 1 章 — 基礎與快速入門
- **⬅️ 上一章**: [你的第一個專案](first-project.md)
- **➡️ 下一章**: [開發容器與 Codespaces](dev-containers.md)

> 命令與設定檢視目標： `azd 1.37.2` (2026 年 11 月)。產生的檔案取決於偵測到的應用程式；本次檢視並未執行 Azure 部署。

## 簡介

在 [你的第一個專案](first-project.md) 一課中，你從範本開始部署了應用程式。但大多數時候，你已經有 <em>一個</em> 應用程式——例如 Node.js API、Python Flask 服務或 .NET 網頁應用程式——放在電腦上的某個資料夾中。本課將說明如何把 azd 加入現有程式碼，讓你可以部署該應用程式 `azd up`，無需使用範本。

## 學習目標

完成本課後，你將能夠：
- 了解啟動 azd 專案的三種方式
- 在現有程式碼庫中執行 `azd init` 了解
- 以及 `azure.yaml` 資料夾對應用程式的用途 `infra/` 知道何時讓 azd 產生基礎架構，何時自行編寫
- 使用
- 將現有應用程式部署至 Azure `azd up`

## 學習成果

完成本課後，你將能夠：
- 在現有專案中初始化 azd
- 讀取及編輯基本的 `azure.yaml` 檔案
- 使用 `azd infra generate`
- 為應用程式選擇合適的 Azure 託管服務
- 部署及清理自己的應用程式

---

## 啟動 azd 專案的三種方式

| 起點 | 命令 | 適用情況 |
|----------------|---------|-------------|
| <strong>使用範本</strong> | `azd init --template <name> .` (空目錄) | 學習，或以經驗證的範例開始建立新應用程式 |
| <strong>使用現有程式碼</strong> | `azd init` (在你的專案資料夾中) | 你已有應用程式，並想部署它 |
| **使用 Git 存放庫** | `azd init --from-code` (在複製的存放庫中) | 為現有存放庫採用 azd |

你已經練習過第一種方式。本課將介紹第二種方式——最常見的實際情境。

---

## 步驟 1：在專案中執行 `azd init` 指令

開啟終端機 <strong>並進入現有專案資料夾</strong> 然後執行：

```bash
cd my-existing-app
azd init
```

azd 會詢問你想如何初始化。請選擇：

```
? How do you want to initialize your app?
> Use code in the current directory
  Select a template
```

選擇 **"使用目前目錄中的程式碼."** 接著，azd 會掃描你的資料夾、偵測語言及架構，並建議一種託管服務。

### azd 會偵測甚麼

azd 會尋找應用程式訊號，例如 `package.json`, `requirements.txt`, `pom.xml`, `*.csproj`，或 `Dockerfile`。以程式碼初始化的流程並不是適用於所有支援部署目標的一般託管服務選擇精靈：

| 你的應用程式 | 可能偵測到的託管服務 |
|----------|----------------------|
| 支援的 Node.js / Python / .NET 網頁應用程式 | 通常是 Azure Container Apps；請檢查產生的定義 |
| 容器化應用程式 (`Dockerfile`) | Azure Container Apps |
| Function App 或 Static Web Apps 專案 | 如果以程式碼初始化不支援你的配置，請使用相符的範本或自行編寫 `azure.yaml` 及基礎架構 |

確認偵測到的服務(項目)，azd 便會建立所需的檔案。

---

## 步驟 2：了解 azd 建立的內容

初始化後，請檢查 `azure.yaml`。在你執行 `azd infra generate`之前，產生基礎架構的流程可以讓基礎架構保持隱含狀態；不要假設 `infra/` 已經存在：

```
my-existing-app/
├── azure.yaml          # ← NEW: tells azd what to deploy and where
├── infra/              # Materialized with azd infra generate when using implicit infrastructure
│   ├── main.bicep
│   └── main.parameters.json
├── src/ (your code)    # unchanged
└── ...                 # your existing files, untouched
```

### `azure.yaml` ——專案定義

這是 azd 專案的核心。以下的 **App Service 定義範例** 需要相符的 App Service 基礎架構；若不更改基礎架構，就不應因此改用不同於已產生的 Container Apps 託管服務：

```yaml
# azure.yaml
name: my-existing-app
services:
  web:
    project: ./src           # path to your app code
    language: js             # js | python | dotnet | java
    host: appservice         # appservice | containerapp | function | staticwebapp
```

其中的 `services` 區塊是關鍵部分：每個項目都會將一個程式碼資料夾對應至 Azure 託管服務。如果你的應用程式同時有前端和 API，就會有兩個服務。

### `infra/` ——以程式碼定義 Azure 資源

這個 `infra/` 資料夾內有定義應用程式所需 Azure 資源的 Bicep 檔案 (例如 App Service、資料庫等)。你不必手動編寫這些檔案——azd 會產生可用的初始版本。你 <em>可以</em> 稍後再編輯這些檔案，以新增資源或加強安全性 (詳情見 [第 4 章](../chapter-04-infrastructure/README.md)).

> **提示:** 想在部署前查看或自訂產生的基礎架構？請執行 `azd infra generate` (亦可使用 `azd infra synth`) 將 IaC 寫入磁碟，以便檢視及進行版本控制。

---

## 步驟 3：設定必要組態

如果你的應用程式需要設定或密碼 (例如連接字串、API 金鑰)，請勿將它們硬編碼。請使用環境變數：

```bash
# Create an environment
azd env new dev

# Set a non-secret value
azd env set API_VERSION 1.0.0
```

這只會儲存本機值。若要讓它影響應用程式，必須明確地在基礎架構參數、受支援的服務設定或 hook 中使用該值；設定任意變數並不會設定已部署的執行階段。

如需儲存真正的密碼，請將它們存放在 Key Vault，並在基礎架構中引用——詳情請參閱 [第 3 章：組態與驗證](../chapter-03-configuration/authsecurity.md).

---

## 步驟 4：部署

現在使用你已熟悉的相同工作流程：

```bash
# Authenticate (required for azd)
azd auth login

# Preview the resources that will be created
azd provision --preview

# Provision infrastructure and deploy your code
azd up
```

完成後，azd 會顯示應用程式的 URL。請像驗證任何 azd 應用程式一樣進行驗證：

```bash
azd show           # show endpoints
azd monitor --logs # check logs if needed
```

---

## 首次使用常見問題

| 症狀 | 可能原因 | 解決方法 |
|---------|--------------|-----|
| azd 沒有偵測到我的應用程式 | 缺少資訊清單 (例如， `package.json`) | 新增資訊清單，或在 `azd init` |
| 期間手動選擇託管服務 `azd up` | 建置失敗 | 應用程式需要建置步驟 `prepackage` hook；使用 `dist` 輸出部署內容，而非 `buildCommand`/`outputPath` |
| 應用程式已啟動，但回傳錯誤 | 缺少組態/密碼 | 將值連接至執行階段應用程式設定，或 Key Vault 參照；單靠 `azd env set` 並不足夠 |
| 選錯託管服務 | 自動偵測結果不符合你的需求 | 修改 `host:` 及相應的基礎架構，或選擇相符的範本 |

更多資訊請參閱 [第 7 章：疑難排解](../chapter-07-troubleshooting/README.md).

---

## 清理資源

```bash
azd down --force --purge
```

---

## 摘要

- `azd init` → **"使用目前目錄中的程式碼"** 可將 azd 加入你已有的應用程式。
- `azure.yaml` 會將程式碼資料夾對應至 Azure 託管服務； `infra/` 則會以 Bicep 定義資源。
- `azd infra generate` 可讓你檢視或自訂產生的基礎架構。
- 初始化後，你現有的應用程式便會使用與範本式應用程式 `azd up` / `azd down` 完全相同的工作流程。

---

## 🔗 導覽

| 方向 | 課程 |
|-----------|--------|
| <strong>上一章</strong> | [你的第一個專案](first-project.md) |
| <strong>下一章</strong> | [開發容器與 Codespaces](dev-containers.md) |

## 📖 相關資源

- [AZD 基礎知識](azd-basics.md)
- [第 4 章：基礎架構即程式碼](../chapter-04-infrastructure/README.md)
- [組態與驗證](../chapter-03-configuration/authsecurity.md)
- [命令速查表](../../resources/cheat-sheet.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->