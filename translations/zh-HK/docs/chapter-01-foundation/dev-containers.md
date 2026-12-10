# azd 的 Dev Containers 與 GitHub Codespaces

**章節導覽：**
- **📚 課程首頁**： [AZD For Beginners](../../README.md)
- **📖 目前章節**：第 1 章 - 基礎與快速入門
- **⬅️ 上一章**： [Bring Your Own App](bring-your-own-app.md)
- **🚀 下一章**： [第 2 章：AI 優先開發](../chapter-02-ai-development/README.md)

> 命令與設定的審查目標：`azd 1.37.2`（2026 年 11 月）。本次審查並未執行容器建置和 Azure 部署。

## 簡介

在每部機器上安裝 azd、適用的語言執行環境、Docker 和 Azure CLI 是件苦差事，也是教學範例「在我的機器上可以運作」但在別人那裏失敗的首要原因。<strong>開發容器</strong>透過在一個檔案中描述整套工具鏈，解決了這個問題。任何人在 VS Code 或 GitHub Codespaces 中開啟專案，都會取得完全相同的環境，而且已預先安裝 azd。本課程會示範如何新增開發容器。

## 學習目標

完成本課程後，你將能夠：
- 了解甚麼是開發容器，以及它如何協助使用 azd
- 將最精簡的 `.devcontainer/devcontainer.json` 加入專案
- 透過 Dev Container <em>功能</em>加入 azd、Azure CLI 和 Docker
- 在 GitHub Codespaces 或 VS Code 中開啟專案

## 學習成果

完成本課程後，你將能夠：
- 為 azd 專案編寫 `devcontainer.json`
- 無需手動安裝即可加入 azd 和 Azure 工具
- 在容器或 Codespace 中執行 `azd up`

---

## 甚麼是開發容器？

開發容器是以 Docker 為基礎的開發環境，由儲存庫中的 `.devcontainer/devcontainer.json` 檔案定義。開啟專案時：

- **VS Code**（搭配 Dev Containers 擴充功能）會建置容器並連接至容器。
- **GitHub Codespaces** 會在雲端建置相同的容器，並提供以瀏覽器為基礎的編輯器。

無論哪種方式，每位協作者都會取得相同的工具，不必再排查「你有沒有安裝 azd？」這類問題。

```mermaid
graph LR
    Repo[Your Repo<br/>+ devcontainer.json] --> VSCode[VS Code<br/>Dev Containers]
    Repo --> Codespaces[GitHub<br/>Codespaces]
    VSCode --> Env[Identical environment:<br/>azd + az + Docker]
    Codespaces --> Env
```

---

## 步驟 1：建立 devcontainer 檔案

在專案根目錄建立 `.devcontainer/devcontainer.json`：

```json
{
  "name": "azd-project",
  "image": "mcr.microsoft.com/devcontainers/base:bookworm",
  "features": {
    "ghcr.io/devcontainers/features/azure-cli:1": {},
    "ghcr.io/azure/azure-dev/azd:0": { "version": "1.37.2" },
    "ghcr.io/devcontainers/features/docker-in-docker:2": {},
    "ghcr.io/devcontainers/features/node:1": {}
  },
  "customizations": {
    "vscode": {
      "extensions": [
        "ms-azuretools.azure-dev",
        "ms-azuretools.vscode-bicep"
      ]
    }
  },
  "forwardPorts": [3000],
  "postCreateCommand": "azd version"
}
```

各部分的用途：

| 鍵 | 用途 |
|-----|---------|
| `image` | 容器的基礎作業系統 |
| `features` | 預先建置的安裝程式——此處包括 Azure CLI、**azd**、Docker 和 Node.js |
| `customizations.vscode.extensions` | 自動安裝 azd 和 Bicep VS Code 擴充功能 |
| `forwardPorts` | 將應用程式的連接埠公開給瀏覽器 |
| `postCreateCommand` | 容器建置後執行一次（此處用作健全性檢查） |

> 功能版本（`azd:0`）與已安裝的 CLI 版本並不相同。將功能的 `version` 選項設為 `"1.37.2"` 以固定 CLI 版本；請勿使用 CLI 版本作為功能標籤。

---

## 步驟 2：配合應用程式的語言選擇功能

將 `node` 功能換成應用程式所使用的功能：

```jsonc
// Python project
"ghcr.io/devcontainers/features/python:1": {},

// .NET project
"ghcr.io/devcontainers/features/dotnet:2": {},

// Java project
"ghcr.io/devcontainers/features/java:1": {},

// Go project
"ghcr.io/devcontainers/features/go:1": {}
```

在本機建置映像時，請保留 `docker-in-docker`。設定遠端 ACR 建置（`docker.remoteBuild: true`）是另一種做法；僅憑主機類型，並不一定需要使用本機 Docker。

---

## 步驟 3：開啟專案

**在 VS Code 中：**
1. 安裝 **Dev Containers** 擴充功能。
2. 開啟專案資料夾。
3. 出現提示時，按一下 <strong>在容器中重新開啟</strong>（或執行 *Dev Containers: Reopen in Container*）。

**在 GitHub Codespaces 中：**
1. 將儲存庫推送至 GitHub。
2. 按一下 **Code → Codespaces → Create codespace on main**。
3. 等待容器建置完成——azd 已可在終端機中使用。

---

## 步驟 4：在容器內部署

容器已預先安裝 azd，因此一般工作流程可直接使用：

```bash
azd auth login --use-device-code   # device code is handy inside Codespaces
azd up
```

> **為甚麼使用 `--use-device-code`？** 遠端容器或 Codespace 中沒有本機瀏覽器可供重新導向，因此使用裝置代碼登入是可靠的做法。你需要將代碼貼到瀏覽器分頁以完成登入。

---

## 常見問題

| 問題 | 解決方法 |
|---------|-----|
| `azd up` 無法建置映像 | 加入 `docker-in-docker` 功能 |
| Codespaces 中的瀏覽器登入停滯 | 使用 `azd auth login --use-device-code` |
| 組員之間的工具版本不一致 | 透過 azd 功能的 `version` 選項固定 CLI 版本，並固定語言執行環境的版本 |
| 無法在瀏覽器中存取應用程式 | 將連接埠加入 `forwardPorts` |

---

## 摘要

- 開發容器可讓所有人使用可重現的 azd 工具鏈。
- 透過 Dev Container <em>功能</em>加入 azd、Azure CLI 和 Docker。
- 配合應用程式選擇語言功能，並在容器主機中保留 `docker-in-docker`。
- 在 Codespaces 中執行時，使用裝置代碼登入。

---

## 🔗 導覽

| 方向 | 資源 |
|-----------|----------|
| <strong>上一章</strong> | [Bring Your Own App](bring-your-own-app.md) |
| <strong>章節首頁</strong> | [第 1 章：基礎與快速入門](README.md) |
| <strong>下一章</strong> | [第 2 章：AI 優先開發](../chapter-02-ai-development/README.md) |

## 📖 相關資源

- [安裝與設定](installation.md)
- [命令速查表](../../resources/cheat-sheet.md)
- [Dev Containers 官方規格](https://containers.dev/)
- [azd Dev Container 功能](https://github.com/Azure/azure-dev/tree/main/ext/devcontainer)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->