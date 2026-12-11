# 建立自己的 azd 範本

**章節導覽:**
- **📚 課程首頁**: [AZD 初學者指南](../../README.md)
- **📖 目前章節**: 第 4 章－基礎設施即程式碼與部署
- **⬅️ 上一篇**: [部署指南](deployment-guide.md)
- **🚀 下一章**: [第 5 章：多代理方案](../chapter-05-multi-agent/README.md)

> 審核時所依據的版本： `azd 1.37.2` (2026 年 11 月)。這是一份 <strong>只含部分檔案的範本編寫教學</strong>, ，並非完整範本：部署前，你必須提供應用程式碼及 `modules/web.bicep` ，當中須包含環境、登錄服務、Container App 和輸出。本次審核並無執行 Azure 資源佈建。

## 簡介

到目前為止，你一直在 <em>使用</em> 範本，透過 `azd init --template <name>`。但當你有了團隊滿意的專案結構，例如包含 Cosmos DB 和適當監控的 Container App，就會想把它變成可重用的自家範本。範本其實就是一個具有固定結構、供 azd 讀取的 Git 儲存庫。本課會示範如何從零開始建立及測試範本，並 (按需要) 將它發佈到社群範本庫。

## 學習目標

完成本課後，你將會：
- 了解資料夾具備甚麼條件才算是「azd 範本」
- 認識必需的檔案和資料夾結構
- 加入其他人可重用的 `azure.yaml` 和 `infra/` 檔案
- 在分享前於本機測試範本
- 發佈範本並 (按需要) 提交至 Awesome AZD

## 學習成果

完成本課後，你將能夠：
- 建立新範本儲存庫的基本結構
- 將基礎設施參數化，使其適用於任何訂閱
- 使用 `azd init` 和 `azd up`
- 加入社群範本庫要求的中繼資料

---

## 範本究竟是甚麼？

azd 範本是 **一個 Git 儲存庫** ，至少包含：

| 檔案 / 資料夾 | 用途 | 是否必需？ |
|---------------|---------|-----------|
| `azure.yaml` | 描述服務、主機和基礎設施提供者 | ✅ 是 |
| `infra/` | Bicep 或 Terraform 佈建定義 | 本明確使用 IaC 的例子需要；使用產生式基礎設施的專案可省略 |
| `src/` (或你的程式碼) | azd 部署的應用程式碼 | 以原始碼為基礎的服務需要；並非所有範本都包含應用程式碼 |
| `README.md` | 如何使用範本 | ✅ 強烈建議 |
| `.azdo/` 或 `.github/` | CI/CD 管線定義 | 可選 |
| `.devcontainer/` | 可重現的開發環境 | 可選 |
| `azure.yaml` `metadata` | 範本識別資料/遙測資訊 | 建議提供；發佈 Git 儲存庫並不需要 |

這並沒有甚麼神奇之處：當你執行 `azd init --template you/your-repo`時，azd 會複製儲存庫並讀取 `azure.yaml`.

---

## 步驟 1：建立儲存庫基本結構

手動建立資料夾結構，或從最簡範本開始修改：

```bash
mkdir my-azd-template && cd my-azd-template
git init

# Create the standard layout
mkdir -p src infra
```

典型的完成結構如下：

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

這是範本的核心，告訴 azd 要部署甚麼以及如何部署：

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

> 範本庫遙測功能會使用 `metadata.template` 欄位來統計使用次數。請使用 `name@version` 命名慣例。

---

## 步驟 3：將基礎設施參數化

對於 <em>可重用</em> 範本，最重要的規則是： **切勿將名稱、區域或訂閱專屬的值硬編碼.** 使用參數和資源權杖模式，令同一範本適用於任何人的訂閱。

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

以下兩點令範本更易重用：

1. **`azd-env-name` 標籤** — azd 用它按環境追蹤及清理資源。
2. **`uniqueString(...)` 資源權杖** — 產生穩定的雜湊後綴以減少衝突，但不保證全域唯一。

尚未提供的 `modules/web.bicep` 必須接受 `name`, `location`，以及 `tags`，佈建 Container Apps 環境/、登錄服務和應用程式，並以 `azd-service-name: web`標記應用程式，以及匯出 `uri`。它亦必須提供所選建置/部署流程所需的登錄服務值 (例如 `AZURE_CONTAINER_REGISTRY_ENDPOINT` ，來自根模組)。單靠端點輸出並不會連接服務探索、應用程式設定或登錄服務驗證。

提供相應的參數檔案，以讀取 azd 從環境注入的值：

將以下內容儲存為 `infra/main.parameters.json`:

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

分享前，先確認範本可在全新狀態下運作。

<strong>從本機資料夾測試</strong> (無須推送至 Git):

```bash
# From an empty directory, initialize using your local template path
mkdir /tmp/test-run && cd /tmp/test-run
azd init --template /path/to/my-azd-template .

# Provision + deploy end to end
azd auth login
azd up
```

<strong>然後測試拆除流程</strong>—好的範本會徹底清理資源：

```bash
azd down --force --purge
```

如果 `azd down` 留下資源，請檢查環境/資源群組探索、外部/共用資源、權限、鎖定及清除保護。 `--purge` 不會刪除本機 `.azure/` 狀態。

> **提示:** 提供所有缺少的檔案後，先執行 `azd provision --preview` 。預覽前請檢查掛鈎，因為它們可能執行有副作用的命令。預覽並非價格估算，亦不保證佈建會成功。

---

## 步驟 5：發佈範本

將儲存庫推送至 GitHub (若想讓其他人使用，請設為公開):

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

## 步驟 6 (可選)：提交至 Awesome AZD

在 [Awesome AZD 範本庫](https://azure.github.io/awesome-azd/) 中列有社群範本。要獲收錄，你的儲存庫應包含：

- ✅ 清晰的 `README.md` ，列明先決條件、架構圖和成本說明
- ✅ 可運作的 `azure.yaml` ，包含 `metadata.template`
- ✅ 能在全新訂閱中順利佈建的基礎設施
- ✅ 一個 `LICENSE` 檔案
- ✅ (建議) 一個 `.devcontainer/` ，以支援一鍵啟動 Codespaces

請按照 [Awesome AZD 儲存庫](https://github.com/Azure/awesome-azd).

---

## 常見問題

| 問題 | 解決方法 |
|---------|-----|
| 硬編碼的資源名稱 | 使用 `uniqueString()` 資源權杖 |
| `azd down` 留下資源 | 為每項資源 (或資源群組) 加上標籤 `azd-env-name` |
| 範本對你有效，對其他人卻失效 | 移除訂閱 ID、租用戶 ID 和對區域的假設 |
| 輸出未連接到應用程式 | 配合 `azd-service-name`/`resourceName` 進行部署，並明確將輸出對應至應用程式設定 |
| 範本庫提交遭拒 | 加入 `README.md`, `LICENSE`和 `metadata.template` |

---

## 總結

- 範本就是一個包含以下內容的 Git 儲存庫： `azure.yaml`, `infra/`，以及你的程式碼。
- 將所有內容參數化，包括名稱、區域和 ID，令範本可在任何地方執行。
- 務必用 `azd-env-name` 標記資源，讓 `azd down` 正常運作。
- 發佈前先在本機使用 `azd init --template <local-path>` 測試。
- 加入中繼資料和 README，然後提交至 Awesome AZD。

---

## 🔗 導覽

| 方向 | 資源 |
|-----------|----------|
| <strong>上一篇</strong> | [部署指南](deployment-guide.md) |
| <strong>章節首頁</strong> | [第 4 章：基礎設施即程式碼](README.md) |
| <strong>下一章</strong> | [第 5 章：多代理方案](../chapter-05-multi-agent/README.md) |

## 📖 相關資源

- [佈建資源](provisioning.md)
- [Awesome AZD 範本庫](https://azure.github.io/awesome-azd/)
- [azd 範本官方文件](https://learn.microsoft.com/azure/developer/azure-developer-cli/make-azd-compatible)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->