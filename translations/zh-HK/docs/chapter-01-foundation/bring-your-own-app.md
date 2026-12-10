# 自帶應用程式：為現有專案加入 azd

**章節導覽:**
- **📚 課程首頁**: [AZD 初學者指南](../../README.md)
- **📖 目前章節**: 第 1 章：基礎與快速入門
- **⬅️ 上一課**: [你的第一個專案](first-project.md)
- **➡️ 下一課**: [開發容器與 Codespaces](dev-containers.md)

> 命令和設定的檢視基準： `azd 1.37.2` (2026 年 11 月)。產生的檔案取決於偵測到的應用程式；本次檢視並未執行 Azure 部署。

## 簡介

在 [你的第一個專案](first-project.md) 中，你從範本開始部署了應用程式。但大多數時候，你其實已經 <em>有</em> 一個應用程式，例如 Node.js API、Python Flask 服務或 .NET 網頁應用程式，存放在電腦的資料夾中。本課會示範如何將 azd 加入現有程式碼，讓你可以使用 `azd up`進行部署，無須範本。

## 學習目標

完成本課後，你將會：
- 了解啟動 azd 專案的三種方式
- 在現有程式碼庫中執行 `azd init` 命令
- 了解 `azure.yaml` 和 `infra/` 資料夾對應用程式的作用
- 知道何時應讓 azd 產生基礎設施，何時應自行編寫
- 使用以下命令將現有應用程式部署至 Azure： `azd up`

## 學習成果

完成本課後，你將能夠：
- 在現有專案中初始化 azd
- 讀取和編輯基本的 `azure.yaml` 檔案
- 使用以下命令產生入門基礎設施： `azd infra generate`
- 為應用程式選擇合適的 Azure 主機
- 部署並清理自己的應用程式

---

## 啟動 azd 專案的三種方式

| 起點 | 命令 | 適用情況 |
|----------------|---------|-------------|
| <strong>從範本開始</strong> | `azd init --template <name> .` (空資料夾) | 學習，或從經驗證的範例建立新應用程式 |
| <strong>從現有程式碼開始</strong> | `azd init` (在專案資料夾中) | 已有應用程式並想部署 |
| **從 Git 儲存庫開始** | `azd init --from-code` (在已複製的儲存庫中) | 為現有儲存庫採用 azd |

你已經練習過第一種方式。本課介紹第二種，亦即實際工作中最常見的情況。

---

## 步驟 1：在專案中執行 `azd init` 命令

開啟終端機， <strong>進入現有專案資料夾</strong> 並執行：

```bash
cd my-existing-app
azd init
```

azd 會詢問你想如何初始化。選擇：

```
? How do you want to initialize your app?
> Use code in the current directory
  Select a template
```

選擇 **"使用目前目錄中的程式碼."** azd 隨後會掃描資料夾，偵測語言和框架，並建議主機。

### azd 會偵測甚麼

azd 會尋找應用程式的識別特徵，例如 `package.json`, `requirements.txt`, `pom.xml`, `*.csproj`或 `Dockerfile`。從程式碼開始的流程並非涵蓋所有支援部署目標的通用主機選擇精靈：

| 你的應用程式 | 可能偵測到的主機 |
|----------|----------------------|
| 受支援的 Node.js / Python / .NET 網頁應用程式 | 通常為 Azure Container Apps；請檢查產生的定義 |
| 容器化應用程式 (`Dockerfile`) | Azure Container Apps |
| Function app 或 Static Web Apps 專案 | 如果從程式碼開始的流程不支援你的專案結構，請使用相符的範本，或自行編寫 `azure.yaml` 及基礎設施 |

確認偵測到的服務(一個或多個)後，azd 便會建立所需的檔案。

---

## 步驟 2：了解 azd 建立了甚麼

初始化後，檢查 `azure.yaml`。產生基礎設施的流程可能會在你執行 `azd infra generate`之前，讓基礎設施保持隱含狀態；不要假設 `infra/` 已經存在：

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

這是 azd 專案的核心。以下 **App Service 定義範例** 需要相應的 App Service 基礎設施；不能單憑此範例更改產生的 Container Apps 主機而不更改基礎設施：

```yaml
# azure.yaml
name: my-existing-app
services:
  web:
    project: ./src           # path to your app code
    language: js             # js | python | dotnet | java
    host: appservice         # appservice | containerapp | function | staticwebapp
```

其中 `services` 區塊是關鍵：每個項目都會將一個程式碼資料夾對應至一個 Azure 主機。如果應用程式同時有前端和 API，就會有兩個服務。

### `infra/` — 以程式碼定義的 Azure 資源

其中 `infra/` 資料夾存放 Bicep 檔案，用來定義應用程式所需的 Azure 資源 (例如 App Service、資料庫等)。你無須手動編寫這些檔案，azd 會產生一個可用的起點。你 <em>可以</em> 稍後編輯它們以新增資源或加強安全性 (詳見 [第 4 章](../chapter-04-infrastructure/README.md)).

> **提示:** 想在部署前查看或自訂產生的基礎設施？請執行 `azd infra generate` (亦可使用 `azd infra synth`) 將 IaC 寫入磁碟，以便檢視及進行版本控制。

---

## 步驟 3：設定必要的組態

如果應用程式需要設定或秘密資料 (例如連線字串或 API 金鑰)，不要將它們硬編碼。請使用環境值：

```bash
# Create an environment
azd env new dev

# Set a non-secret value
azd env set API_VERSION 1.0.0
```

這只會儲存本機值。若要影響應用程式，必須在基礎設施參數、受支援的服務設定或掛鈎中明確使用該值；設定任意變數並不會配置已部署的執行環境。

真正的秘密資料應儲存在 Key Vault 中，並從基礎設施中參照，詳見 [第 3 章：組態與驗證](../chapter-03-configuration/authsecurity.md).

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

完成後，azd 會顯示應用程式的 URL。以驗證其他 azd 應用程式的相同方式進行驗證：

```bash
azd show           # show endpoints
azd monitor --logs # check logs if needed
```

---

## 首次使用時的常見問題

| 現象 | 可能原因 | 解決方法 |
|---------|--------------|-----|
| azd 沒有偵測到我的應用程式 | 缺少資訊清單 (例如 `package.json`) | 新增資訊清單，或在執行以下命令時手動選擇主機： `azd init` |
| 建置失敗，發生於 `azd up` | 應用程式需要建置步驟 | 設定應用程式的套件指令碼或服務 `prepackage` 掛鈎；部署輸出請使用 `dist` ，而非 `buildCommand`/`outputPath` |
| 應用程式啟動後傳回錯誤 | 缺少組態/秘密資料 | 將值接入執行時的應用程式設定或 Key Vault 參照；單靠 `azd env set` 並不足夠 |
| 選錯主機 | 自動偵測結果不符合需求 | 同時更改 `host:` 和相應的基礎設施，或選擇相符的範本 |

更多資訊請參閱 [第 7 章：疑難排解](../chapter-07-troubleshooting/README.md).

---

## 清理

```bash
azd down --force --purge
```

---

## 總結

- `azd init` → **"使用目前目錄中的程式碼"** 會將 azd 加入現有應用程式。
- `azure.yaml` 將程式碼資料夾對應至 Azure 主機； `infra/` 以 Bicep 定義資源。
- `azd infra generate` 讓你檢視或自訂產生的基礎設施。
- 初始化後，現有應用程式會使用與範本式應用程式完全相同的 `azd up` / `azd down` 工作流程。

---

## 🔗 導覽

| 方向 | 課程 |
|-----------|--------|
| <strong>上一課</strong> | [你的第一個專案](first-project.md) |
| <strong>下一課</strong> | [開發容器與 Codespaces](dev-containers.md) |

## 📖 相關資源

- [AZD 基礎](azd-basics.md)
- [第 4 章：基礎設施即程式碼](../chapter-04-infrastructure/README.md)
- [組態與驗證](../chapter-03-configuration/authsecurity.md)
- [命令速查表](../../resources/cheat-sheet.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->