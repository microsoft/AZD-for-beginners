# 自備應用程式：將 azd 加入現有專案

**章節導覽:**
- **📚 課程首頁**: [AZD 初學者指南](../../README.md)
- **📖 目前章節**: 第 1 章－基礎與快速入門
- **⬅️ 上一章**: [您的第一個專案](first-project.md)
- **➡️ 下一章**: [開發容器與 Codespaces](dev-containers.md)

> 命令與設定檢視基準： `azd 1.37.2` (2026 年 11 月)。產生的檔案會依偵測到的應用程式而有所不同；本次檢視未執行 Azure 部署。

## 簡介

在 [您的第一個專案](first-project.md) 中，您是從範本開始部署應用程式。不過，多數時候您早已 <em>有</em> 一個應用程式，例如 Node.js API、Python Flask 服務或 .NET Web 應用程式，放在電腦上的某個資料夾中。本課程將說明如何將 azd 加入現有程式碼，讓您不必使用範本也能部署應用程式 `azd up`。

## 學習目標

完成本課程後，您將能：
- 了解啟動 azd 專案的三種方式
- 在 `azd init` 現有程式碼庫中執行
- 了解 `azure.yaml` 和 `infra/` 資料夾對應用程式的用途
- 知道何時讓 azd 產生基礎架構，以及何時自行撰寫
- 使用以下方式將現有應用程式部署至 Azure： `azd up`

## 學習成果

完成本課程後，您將能夠：
- 在現有專案中初始化 azd
- 讀取並編輯基本的 `azure.yaml` 檔案
- 使用以下工具產生基礎架構起始範本： `azd infra generate`
- 為您的應用程式選擇合適的 Azure 裝載服務
- 部署並清除自己的應用程式

---

## 啟動 azd 專案的三種方式

| 起始狀態 | 命令 | 適用情境 |
|----------------|---------|-------------|
| <strong>使用範本</strong> | `azd init --template <name> .` (空白目錄) | 學習使用，或以經過驗證的範例開始建立新應用程式 |
| <strong>使用現有程式碼</strong> | `azd init` (在您的專案資料夾中) | 您已有應用程式，並想要部署它 |
| **使用 Git 存放庫** | `azd init --from-code` (在複製下來的存放庫中) | 將 azd 導入現有存放庫 |

您已經練習過第一種方式。本課程將介紹第二種方式，也就是最常見的實際情境。

---

## 步驟 1：執行 `azd init` （在您的專案中）

開啟終端機 <strong>並進入您現有的專案資料夾</strong> 然後執行：

```bash
cd my-existing-app
azd init
```

azd 會詢問您想如何初始化。請選擇：

```
? How do you want to initialize your app?
> Use code in the current directory
  Select a template
```

選取 **"使用目前目錄中的程式碼."** 接著 azd 會掃描您的資料夾、偵測語言和架構，並建議適合的裝載服務。

### azd 會偵測哪些項目

azd 會搜尋應用程式線索，例如 `package.json`, `requirements.txt`, `pom.xml`, `*.csproj`，或 `Dockerfile`。以程式碼初始化的流程並非適用於所有支援部署目標的一般裝載服務選擇精靈：

| 您的應用程式 | 可能偵測到的裝載服務 |
|----------|----------------------|
| 支援的 Node.js 應用程式 / Python 應用程式 / .NET Web 應用程式 | 通常是 Azure Container Apps；請檢查產生的定義 |
| 容器化應用程式 (`Dockerfile`) | Azure Container Apps |
| Functions 應用程式或 Static Web Apps 專案 | 使用相符的範本，或自行撰寫 `azure.yaml` 如果以程式碼初始化不支援您的配置，請自行撰寫基礎架構 |

確認偵測到的服務(數)量後，azd 就會建立所需的檔案。

---

## 步驟 2：了解 azd 建立的內容

初始化後，請檢查 `azure.yaml`。使用產生基礎架構的流程時，在您執行 `azd infra generate`之前，基礎架構可能不會明確產生；請勿假設 `infra/` 已存在：

```
my-existing-app/
├── azure.yaml          # ← NEW: tells azd what to deploy and where
├── infra/              # Materialized with azd infra generate when using implicit infrastructure
│   ├── main.bicep
│   └── main.parameters.json
├── src/ (your code)    # unchanged
└── ...                 # your existing files, untouched
```

### `azure.yaml` — 專案定義

這是 azd 專案的核心。以下是 **App Service 定義範例** ，它需要相符的 App Service 基礎架構；若不調整基礎架構，就不應因此將產生的 Container Apps 裝載服務更改為 App Service：

```yaml
# azure.yaml
name: my-existing-app
services:
  web:
    project: ./src           # path to your app code
    language: js             # js | python | dotnet | java
    host: appservice         # appservice | containerapp | function | staticwebapp
```

此 `services` 區塊是重點：每個項目都會將一個程式碼資料夾對應到 Azure 裝載服務。如果您的應用程式同時有前端和 API，就會有兩個服務。

### `infra/` — 將 Azure 資源以程式碼定義

這個 `infra/` 資料夾會存放定義應用程式所需 Azure 資源的 Bicep 檔案 (例如 App Service、資料庫等)。您不必手動撰寫這些檔案，azd 會產生可用的起始版本。您 <em>可以</em> 稍後再編輯它們，以新增資源或強化安全性 (相關內容請見 [第 4 章](../chapter-04-infrastructure/README.md)).

> **提示:** 想在部署前查看或自訂產生的基礎架構嗎？請執行 `azd infra generate` (也可以使用 `azd infra synth`) 將 IaC 寫入磁碟，方便您檢視並進行版本控制。

---

## 步驟 3：設定必要組態

如果您的應用程式需要設定值或秘密 (（例如連線字串、API 金鑰）)，請勿將其寫死在程式碼中。請使用環境值：

```bash
# Create an environment
azd env new dev

# Set a non-secret value
azd env set API_VERSION 1.0.0
```

這只會儲存本機值。若要讓應用程式使用該值，請在基礎架構參數、受支援的服務設定或 Hook 中明確取用；設定任意變數並不會設定已部署的執行階段。

若要儲存真正的秘密，請將其存放在 Key Vault，並在基礎架構中參照；詳情請見 [第 3 章：組態與驗證](../chapter-03-configuration/authsecurity.md).

---

## 步驟 4：部署

現在使用您已熟悉的相同工作流程：

```bash
# Authenticate (required for azd)
azd auth login

# Preview the resources that will be created
azd provision --preview

# Provision infrastructure and deploy your code
azd up
```

完成後，azd 會輸出應用程式的 URL。請像驗證任何 azd 應用程式一樣確認它：

```bash
azd show           # show endpoints
azd monitor --logs # check logs if needed
```

---

## 初次使用時常見問題

| 症狀 | 可能原因 | 修正方式 |
|---------|--------------|-----|
| azd 未偵測到我的應用程式 | 缺少資訊清單 (例如： `package.json`) | 新增資訊清單，或在 `azd init` |
| 期間手動選取裝載服務 `azd up` | 建置失敗 | 應用程式需要建置步驟 `prepackage` 請設定應用程式的套件指令碼或服務 `dist` Hook；部署輸出請使用 `buildCommand`/`outputPath` |
| ，而非 | 應用程式啟動，但傳回錯誤/缺少組態 | 秘密 `azd env set` 請將值連結至執行階段應用程式設定，或設定 Key Vault 參照；僅使用 |
| 並不足夠 | 選錯裝載服務 | 自動偵測結果不符合需求 `host:` 請同時更改 |

以及對應的基礎架構，或選擇相符的範本 [如需更多資訊，請參閱](../chapter-07-troubleshooting/README.md).

---

## 第 7 章：疑難排解

```bash
azd down --force --purge
```

---

## 清除資源

- `azd init` → **"摘要"** 使用目前目錄中的程式碼
- `azure.yaml` 會將 azd 加入您現有的應用程式。 `infra/` 會將程式碼資料夾對應至 Azure 裝載服務；
- `azd infra generate` 則會使用 Bicep 定義資源。
- 可讓您檢視或自訂產生的基礎架構。 `azd up` / `azd down` 初始化後，您的現有應用程式會使用與範本應用程式完全相同的

---

## 工作流程。

| 🔗 導覽 | 方向 |
|-----------|--------|
| <strong>課程</strong> | [上一章](first-project.md) |
| <strong>您的第一個專案</strong> | [下一章](dev-containers.md) |

## 開發容器與 Codespaces

- [📖 相關資源](azd-basics.md)
- [AZD 基礎](../chapter-04-infrastructure/README.md)
- [第 4 章：基礎架構即程式碼](../chapter-03-configuration/authsecurity.md)
- [組態與驗證](../../resources/cheat-sheet.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->