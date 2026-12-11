# 編寫您自己的 azd 範本

**章節導覽:**
- **📚 課程首頁**: [AZD 初學者指南](../../README.md)
- **📖 目前章節**: 第 4 章－基礎設施即程式碼與部署
- **⬅️上一章**: [部署指南](deployment-guide.md)
- **🚀 下一章**: [第 5 章：多代理程式解決方案](../chapter-05-multi-agent/README.md)

> 核對至 `azd 1.37.2` (2026 年 11 月)。這是一份 <strong>附有部分檔案的範本編寫指南</strong>, 並非完整範本：您必須提供應用程式程式碼，並 `modules/web.bicep` 連同其環境、登錄檔、Container App 和輸出一併提供，然後才能部署。本次審閱並未執行 Azure 資源佈建。

## 簡介

到目前為止，您已 <em>使用過</em> 範本 `azd init --template <name>`。但當您有了團隊喜歡的專案配置，例如包含 Cosmos DB 和適當監控功能的 Container App，您便會想將它變成可重複使用的自訂範本。範本只是一個具有固定結構、azd 能夠讀取的 Git 存放庫。本課程會示範如何從零開始建立範本、測試範本，以及 (選擇性地) 將範本發佈至社群圖庫。

## 學習目標

完成本課程後，您將能夠：
- 了解資料夾具備哪些條件才算是「azd 範本」
- 了解必要的檔案和資料夾配置
- 加入 `azure.yaml` 及 `infra/` 供他人重複使用
- 分享前先在本機測試範本
- 發佈範本，並 (選擇性地) 提交至 Awesome AZD

## 學習成果

完成本課程後，您將能夠：
- 建立新的範本存放庫架構
- 將基礎設施參數化，讓它能在任何訂用帳戶中運作
- 使用 `azd init` 和 `azd up`
- 加入社群圖庫所需的中繼資料

---

## 範本究竟是甚麼？

azd 範本是 **一個 Git 存放庫** 至少包含以下內容：

| 檔案 / 資料夾 | 用途 | 是否必要？ |
|---------------|---------|-----------|
| `azure.yaml` | 描述服務、主機和基礎設施提供者 | ✅ 是 |
| `infra/` | Bicep 或 Terraform 資源佈建定義 | 此明確使用 IaC 的範例必須包含；使用產生式基礎設施的專案則可以省略 |
| `src/` (或您的程式碼) | azd 要部署的應用程式程式碼 | 以原始碼為基礎的服務必須包含；並非所有範本都有應用程式程式碼 |
| `README.md` | 如何使用範本 | ✅ 強烈建議 |
| `.azdo/` 或 `.github/` | CI/CD 管線定義 | 可選 |
| `.devcontainer/` | 可重現的開發環境 | 可選 |
| `azure.yaml` `metadata` | 範本識別資料/遙測資訊 | 建議提供；發佈 Git 存放庫並不需要此項目 |

這裡並沒有甚麼特殊之處：執行 `azd init --template you/your-repo`時，azd 會複製存放庫並讀取 `azure.yaml`.

---

## 步驟 1：建立存放庫架構

手動建立資料夾結構，或從最小範本開始再進行編輯：

```bash
mkdir my-azd-template && cd my-azd-template
git init

# Create the standard layout
mkdir -p src infra
```

典型的完成版配置如下：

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

這是範本的核心，會告訴 azd 要部署甚麼以及如何部署：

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

> 此 `metadata.template` 欄位會供圖庫遙測功能用於統計使用次數。請使用 `name@version` 慣例。

---

## 步驟 3：將基礎設施參數化

對於 <em>可重複使用的</em> 範本，最重要的規則是： **絕不要將名稱、區域或特定訂用帳戶的值寫死.** 使用參數和資源權杖模式，讓同一個範本能在任何人的訂用帳戶中運作。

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

以下兩項設計讓此範本適合重複使用：

1. **`azd-env-name` 標籤** — azd 會用它追蹤並清理每個環境的資源。
2. **`uniqueString(...)` 資源權杖** — 會產生穩定的雜湊後綴，以減少名稱衝突；但不保證全域唯一。

缺少的 `modules/web.bicep` 必須接受 `name`, `location`和 `tags`，佈建 Container Apps 環境/登錄檔和應用程式，為應用程式加上 `azd-service-name: web`標籤，並匯出 `uri`。它也必須公開所選建置/部署流程 (例如 `AZURE_CONTAINER_REGISTRY_ENDPOINT` 根模組中的值)。只有端點輸出並不足以設定服務探索、應用程式設定或登錄檔驗證。

提供相符的參數檔案，以讀取 azd 從環境注入的值：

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

分享前，請從乾淨的狀態確認範本能正常運作。

<strong>從本機資料夾測試</strong> (無需推送至 Git):

```bash
# From an empty directory, initialize using your local template path
mkdir /tmp/test-run && cd /tmp/test-run
azd init --template /path/to/my-azd-template .

# Provision + deploy end to end
azd auth login
azd up
```

<strong>然後測試拆除作業</strong>—優質範本應能完整清理所有資源：

```bash
azd down --force --purge
```

如果 `azd down` 仍留下資源，請檢查環境/資源群組的探索、外部/共用資源、權限、鎖定和清除保護。 `--purge` 不會刪除本機 `.azure/` 狀態。

> **提示:** 提供所有缺少的檔案後，先執行 `azd provision --preview` 。預覽前請先檢查掛鉤，因為它們可能會執行有副作用的命令。預覽並非價格估算，也不保證資源佈建一定成功。

---

## 步驟 5：發佈範本

將存放庫推送至 GitHub (若想讓其他人使用，請設為公開):

```bash
# Return to the SOURCE template folder, not /tmp/test-run.
# Review .gitignore and staged content; never commit .azure/ or secrets.
git add azure.yaml infra src README.md .gitignore
git commit -m "Add reusable azd template"
gh repo create my-azd-template --public --source=. --push
```

現在任何人都可以使用：

```bash
azd init --template your-github-username/my-azd-template .
```

---

## 步驟 6 (可選)：提交至 Awesome AZD

「 [Awesome AZD 圖庫](https://azure.github.io/awesome-azd/) 」收錄社群範本。若要列入圖庫，您的存放庫應包含：

- ✅ 清晰的 `README.md` ，包括先決條件、架構圖和成本說明
- ✅ 可運作的 `azure.yaml` 以及 `metadata.template`
- ✅ 能在全新的訂用帳戶中順利完成資源佈建的基礎設施
- ✅ `LICENSE` 檔案
- ✅ (建議) 一個 `.devcontainer/` 供 Codespaces 一鍵使用的設定

請按照位於以下位置的貢獻指南，提交提取要求，將您的範本加入圖庫的資料檔案： [Awesome AZD 存放庫](https://github.com/Azure/awesome-azd).

---

## 常見問題

| 問題 | 修正方法 |
|---------|-----|
| 資源名稱寫死 | 使用 `uniqueString()` 資源權杖 |
| `azd down` 留下資源 | 為每項資源 (或資源群組) 加上 `azd-env-name` |
| 範本在您這裡能運作，其他人卻無法使用 | 移除訂用帳戶 ID、租用戶 ID，以及對區域的假設 |
| 輸出未連接至應用程式 | 配合 `azd-service-name`/`resourceName` 進行部署，並明確將輸出對應至應用程式設定 |
| 圖庫提交遭拒 | 加入 `README.md`, `LICENSE`，以及 `metadata.template` |

---

## 摘要

- 範本只是一個 Git 存放庫，包含 `azure.yaml`, `infra/`以及您的程式碼。
- 將所有項目參數化，包括名稱、區域和 ID，確保範本能在任何地方執行。
- 務必使用 `azd-env-name` 為資源加上標籤，讓 `azd down` 能正常運作。
- 發佈前，請先在本機使用 `azd init --template <local-path>` 進行測試。
- 加入中繼資料和 README，以便提交至 Awesome AZD。

---

## 🔗 導覽

| 方向 | 資源 |
|-----------|----------|
| <strong>上一章</strong> | [部署指南](deployment-guide.md) |
| <strong>章節首頁</strong> | [第 4 章：基礎設施即程式碼](README.md) |
| <strong>下一章</strong> | [第 5 章：多代理程式解決方案](../chapter-05-multi-agent/README.md) |

## 📖 相關資源

- [資源佈建](provisioning.md)
- [Awesome AZD 圖庫](https://azure.github.io/awesome-azd/)
- [azd 官方範本文檔](https://learn.microsoft.com/azure/developer/azure-developer-cli/make-azd-compatible)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->