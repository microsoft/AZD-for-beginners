# 編寫自己的 azd 範本

**章節導覽:**
- **📚 課程首頁**: [AZD 初學者指南](../../README.md)
- **📖 目前章節**: 第 4 章 - 基礎結構即程式碼與部署
- **⬅上一頁**: [部署指南](deployment-guide.md)
- **🚀 下一章**: [第 5 章：多代理人解決方案](../chapter-05-multi-agent/README.md)

> 已依據以下版本檢閱： `azd 1.37.2` (2026 年 11 月)。這是一份 <strong>使用部分檔案的編寫教學</strong>, 而非完整範本：部署前，您必須提供應用程式程式碼及 `modules/web.bicep` ，其中須包含環境、登錄、Container App 和輸出。本次檢閱並未執行 Azure 資源佈建。

## 簡介

到目前為止，您已使用 <em>現成的</em> 範本，搭配 `azd init --template <name>`。但一旦您的團隊確定了喜歡的專案配置，例如包含 Cosmos DB 和適當監控的 Container App，您就會想將它製作成自己的可重複使用範本。範本其實就是一個具有固定結構、可供 azd 讀取的 Git 儲存庫。本課程將說明如何從頭建立範本、測試它，並 (視需要) 將它發佈到社群資源庫。

## 學習目標

完成本課程後，您將：
- 了解資料夾成為「azd 範本」所需具備的條件
- 知道必要的檔案與資料夾配置
- 新增可供他人重複使用的 `azure.yaml` 和 `infra/` 。
- 在分享前於本機測試範本
- 發佈範本並 (視需要) 將它提交至 Awesome AZD

## 學習成果

完成本課程後，您將能夠：
- 建立新的範本儲存庫骨架
- 將基礎結構參數化，使其能在任何訂用帳戶中運作
- 使用 `azd init` 和 `azd up`
- 新增社群資源庫所需的中繼資料

---

## 範本究竟是什麼？

azd 範本是一個 **Git 儲存庫** ，至少包含：

| 檔案 / 資料夾 | 用途 | 是否必要？ |
|---------------|---------|-----------|
| `azure.yaml` | 描述服務、主機及基礎結構提供者 | ✅ 必要 |
| `infra/` | Bicep 或 Terraform 佈建定義 | 此明確使用 IaC 的範例必須具備；產生基礎結構的專案可省略 |
| `src/` (或您的程式碼) | azd 部署的應用程式程式碼 | 以原始碼為基礎的服務必須具備；並非所有範本都包含應用程式程式碼 |
| `README.md` | 範本使用方式 | ✅ 強烈建議 |
| `.azdo/` 或 `.github/` | CI/CD 管線定義 | 選用 |
| `.devcontainer/` | 可重現的開發環境 | 選用 |
| `azure.yaml` `metadata` | 範本識別資訊/遙測資訊 | 建議提供；發佈 Git 儲存庫不需要此項 |

這裡沒有什麼神奇之處：執行 `azd init --template you/your-repo`時，azd 會複製儲存庫並讀取 `azure.yaml`.

---

## 步驟 1：建立儲存庫骨架

手動建立資料夾結構，或從最精簡的範本開始並加以編輯：

```bash
mkdir my-azd-template && cd my-azd-template
git init

# Create the standard layout
mkdir -p src infra
```

典型的完整配置如下：

```
my-azd-template/
├── azure.yaml              # ← template definition
├── README.md               # ← how to use it
├── infra/
│   ├── main.bicep          # entry point
│   ├── main.parameters.json
│   └── modules/
│       └── web.bicep
├── src/
│   └── app/                # your application code
└── .github/
    └── workflows/
        └── azure-dev.yml   # optional CI/CD
```

---

## 步驟 2：編寫 `azure.yaml`

這是範本的核心。它會告訴 azd 要部署什麼以及如何部署：

```yaml
# azure.yaml
# yaml-language-server: $schema=https://raw.githubusercontent.com/Azure/azure-dev/main/schemas/v1.0/azure.yaml.json
name: my-azd-template
metadata:
  template: my-azd-template@1.0.0   # name@version — used by the gallery and telemetry
infra:
  provider: bicep                   # built-in alternative: terraform
  path: infra
services:
  web:
    project: ./src/app
    language: js                    # js | python | dotnet | java | go
    host: containerapp              # appservice | containerapp | function | aks | staticwebapp
```

> 資源庫遙測會使用 `metadata.template` 欄位來統計使用次數。請遵循 `name@version` 慣例。

---

## 步驟 3：將基礎結構參數化

建立 <em>可重複使用</em> 範本時最重要的規則： **絕不硬式編碼名稱、區域或訂用帳戶專屬值.** 使用參數和資源權杖模式，讓同一個範本能在任何人的訂用帳戶中運作。

```bicep
// infra/main.bicep
targetScope = 'subscription'

@minLength(1)
@description('Primary location for all resources')
param location string

@minLength(1)
@maxLength(64)
@description('Name of the environment (used to generate resource names)')
param environmentName string

// Generate globally-unique, stable names from the environment + subscription
var resourceToken = uniqueString(subscription().id, environmentName, location)
var tags = { 'azd-env-name': environmentName }

resource rg 'Microsoft.Resources/resourceGroups@2021-04-01' = {
  name: 'rg-${environmentName}'
  location: location
  tags: tags
}

module web 'modules/web.bicep' = {
  name: 'web'
  scope: rg
  params: {
    name: 'app-${resourceToken}'
    location: location
    tags: tags
  }
}

output SERVICE_WEB_ENDPOINT_URL string = web.outputs.uri
```

以下兩項設計讓此範本易於重複使用：

1. **`azd-env-name` 標籤** — azd 使用它來依環境追蹤及清除資源。
2. **`uniqueString(...)` 資源權杖** — 產生穩定的雜湊後綴以減少衝突；但不能保證全域唯一。

缺少的 `modules/web.bicep` 必須接受 `name`, `location`，以及 `tags`，佈建 Container Apps 環境/登錄和應用程式，以 `azd-service-name: web`標記應用程式，並匯出 `uri`。它也必須公開所選建置/部署流程所需的登錄值 (例如 `AZURE_CONTAINER_REGISTRY_ENDPOINT` ，由根模組提供)。僅有端點輸出並不會自動串接服務探索、應用程式設定或登錄驗證。

提供相符的參數檔案，以讀取 azd 從環境注入的值：

將下列內容儲存為 `infra/main.parameters.json`:

```json
{
  "$schema": "https://schema.management.azure.com/schemas/2019-04-01/deploymentParameters.json#",
  "contentVersion": "1.0.0.0",
  "parameters": {
    "environmentName": { "value": "${AZURE_ENV_NAME}" },
    "location": { "value": "${AZURE_LOCATION}" }
  }
}
```

azd 會自動將 `${AZURE_ENV_NAME}` 和 `${AZURE_LOCATION}` 替換為目前環境中的值。

---

## 步驟 4：在本機測試範本

分享之前，先確認範本能在乾淨的狀態下運作。

<strong>從本機資料夾測試</strong> (不需要推送至 Git):

```bash
# From an empty directory, initialize using your local template path
mkdir /tmp/test-run && cd /tmp/test-run
azd init --template /path/to/my-azd-template .

# Provision + deploy end to end
azd auth login
azd up
```

<strong>接著測試資源清除</strong>—好的範本應能完全清除資源：

```bash
azd down --force --purge
```

如果 `azd down` 留下未清除的資源，請檢查環境/資源群組探索、外部/共用資源、權限、鎖定和清除保護。 `--purge` 不會刪除本機 `.azure/` 狀態。

> **提示:** 補齊所有缺少的檔案後，先執行 `azd provision --preview` 。預覽前請檢查掛鉤，因為它們可能執行會產生副作用的命令。預覽不是價格估算，也不保證佈建一定會成功。

---

## 步驟 5：發佈範本

將儲存庫推送至 GitHub (若希望他人使用，請設為公開):

```bash
# Return to the SOURCE template folder, not /tmp/test-run.
# Review .gitignore and staged content; never commit .azure/ or secrets.
git add azure.yaml infra src README.md .gitignore
git commit -m "Add reusable azd template"
gh repo create my-azd-template --public --source=. --push
```

現在任何人都可以使用它：

```bash
azd init --template your-github-username/my-azd-template .
```

---

## 步驟 6 (選用)：提交至 Awesome AZD

在 [Awesome AZD 資源庫](https://azure.github.io/awesome-azd/) 中列有社群範本。若要列入，您的儲存庫應包含：

- ✅ 清楚的 `README.md` ，包含先決條件、架構圖和成本說明
- ✅ 可運作的 `azure.yaml` ，其中包含 `metadata.template`
- ✅ 能在全新訂用帳戶中順利佈建的基礎結構
- ✅ 一個 `LICENSE` 檔案
- ✅ (建議) 用於一鍵啟動 Codespaces 的 `.devcontainer/` 。

請遵循以下位置的貢獻指南，開啟將範本加入資源庫資料檔案的提取要求： [Awesome AZD 儲存庫](https://github.com/Azure/awesome-azd).

---

## 常見陷阱

| 陷阱 | 解決方式 |
|---------|-----|
| 硬式編碼資源名稱 | 使用 `uniqueString()` 資源權杖 |
| `azd down` 留下未清除的資源 | 為每個資源 (或資源群組) 加上標籤 `azd-env-name` |
| 範本對您有效，對他人卻失敗 | 移除訂用帳戶 ID、租用戶 ID 和對區域的假設 |
| 輸出未串接至應用程式 | 部署時確保兩者相符： `azd-service-name`/`resourceName` ，並將輸出明確對應到應用程式設定 |
| 資源庫提交遭拒 | 新增 `README.md`, `LICENSE`和 `metadata.template` |

---

## 摘要

- 範本就是包含以下內容的 Git 儲存庫： `azure.yaml`, `infra/`，以及您的程式碼。
- 將名稱、區域和 ID 等所有項目參數化，讓範本能在任何地方執行。
- 一律使用 `azd-env-name` 標記資源，讓 `azd down` 能夠運作。
- 發佈前先使用 `azd init --template <local-path>` 在本機測試。
- 新增中繼資料和 README，以提交至 Awesome AZD。

---

## 🔗 導覽

| 方向 | 資源 |
|-----------|----------|
| <strong>上一頁</strong> | [部署指南](deployment-guide.md) |
| <strong>章節首頁</strong> | [第 4 章：基礎結構即程式碼](README.md) |
| <strong>下一章</strong> | [第 5 章：多代理人解決方案](../chapter-05-multi-agent/README.md) |

## 📖 相關資源

- [佈建資源](provisioning.md)
- [Awesome AZD 資源庫](https://azure.github.io/awesome-azd/)
- [azd 範本官方文件](https://learn.microsoft.com/azure/developer/azure-developer-cli/make-azd-compatible)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->