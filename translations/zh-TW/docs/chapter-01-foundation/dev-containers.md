# azd 的 Dev Containers 與 GitHub Codespaces

**章節導覽：**
- **📚 課程首頁**: [AZD 初學者指南](../../README.md)
- **📖 目前章節**: 第 1 章 - 基礎與快速入門
- **⬅️ 上一章**: [自帶應用程式](bring-your-own-app.md)
- **🚀 下一章**: [第 2 章：AI 優先開發](../chapter-02-ai-development/README.md)

> 命令與設定檢查目標：`azd 1.37.2`（2026 年 11 月）。本次檢查未執行容器組建或 Azure 部署。

## 簡介

在每台電腦上安裝 azd、適用的語言執行階段、Docker 和 Azure CLI 是件苦差事，也是教學「在我的電腦上可以運作」卻無法在其他人電腦上運作的首要原因。<strong>開發容器</strong>透過檔案描述整套工具鏈，解決了這個問題。任何人在 VS Code 或 GitHub Codespaces 中開啟專案，都會取得完全相同的環境，而且已預先安裝 azd。本課程將說明如何新增開發容器。

## 學習目標

完成本課程後，你將能夠：
- 了解什麼是開發容器，以及它為何有助於使用 azd
- 將最精簡的 `.devcontainer/devcontainer.json` 新增至專案
- 透過 Dev Container <em>功能</em>加入 azd、Azure CLI 和 Docker
- 在 GitHub Codespaces 或 VS Code 中開啟專案

## 學習成果

完成本課程後，你將能夠：
- 為 azd 專案撰寫 `devcontainer.json`
- 無需手動安裝即可加入 azd 和 Azure 工具
- 在容器或 Codespace 中執行 `azd up`

---

## 什麼是開發容器？

開發容器是在存放庫中以 `.devcontainer/devcontainer.json` 檔案定義的 Docker 型開發環境。開啟專案時：

- **VS Code**（搭配 Dev Containers 擴充功能）會組建容器並連線至該容器。
- **GitHub Codespaces** 會在雲端組建相同的容器，並提供以瀏覽器為基礎的編輯器。

無論使用哪種方式，每位參與者都會取得相同的工具，不必再排查「你有安裝 azd 嗎？」這類問題。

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

各部分的作用：

| 索引鍵 | 用途 |
|-----|---------|
| `image` | 容器的基礎作業系統 |
| `features` | 預先建置的安裝程式——此處包含：Azure CLI、**azd**、Docker 和 Node.js |
| `customizations.vscode.extensions` | 自動安裝 azd 和 Bicep VS Code 擴充功能 |
| `forwardPorts` | 將應用程式的連接埠公開給瀏覽器 |
| `postCreateCommand` | 容器組建後執行一次（此處用於基本檢查） |

> 功能版本（`azd:0`）與已安裝的 CLI 版本不同。將功能的 `version` 選項設為 `"1.37.2"` 以固定 CLI 版本；請勿將 CLI 版本用作功能標籤。

---

## 步驟 2：讓功能符合應用程式的語言

將 `node` 功能替換成應用程式所使用的功能：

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

在本機組建映像時，請保留 `docker-in-docker`。設定遠端 ACR 組建（`docker.remoteBuild: true`）也是一種替代方案；僅憑主機類型，不一定需要本機 Docker。

---

## 步驟 3：開啟專案

**在 VS Code 中：**
1. 安裝 **Dev Containers** 擴充功能。
2. 開啟專案資料夾。
3. 出現提示時，按一下 <strong>在容器中重新開啟</strong>（或執行 *Dev Containers: Reopen in Container*）。

**在 GitHub Codespaces 中：**
1. 將存放庫推送至 GitHub。
2. 按一下 **Code → Codespaces → Create codespace on main**。
3. 等待容器組建完成——終端機中即可使用 azd。

---

## 步驟 4：從容器內部署

容器已預先安裝 azd，因此一般工作流程可直接使用：

```bash
azd auth login --use-device-code   # device code is handy inside Codespaces
azd up
```

> **為什麼使用 `--use-device-code`？** 在遠端容器或 Codespace 中，沒有本機瀏覽器可供重新導向，因此使用裝置碼登入是可靠的方式。你需要將一組代碼貼到瀏覽器分頁中，才能完成登入。

---

## 常見問題

| 問題 | 解決方法 |
|---------|-----|
| `azd up` 無法組建映像 | 加入 `docker-in-docker` 功能 |
| Codespaces 中的瀏覽器登入停滯 | 使用 `azd auth login --use-device-code` |
| 團隊成員使用的工具不一致 | 透過 azd 功能的 `version` 選項固定 CLI 版本，並固定語言執行階段版本 |
| 無法在瀏覽器中連線至應用程式 | 將連接埠加入 `forwardPorts` |

---

## 摘要

- 開發容器可讓每個人使用的 azd 工具鏈都能重現。
- 透過 Dev Container <em>功能</em>加入 azd、Azure CLI 和 Docker。
- 選擇符合應用程式的語言功能，並在容器主機上保留 `docker-in-docker`。
- 在 Codespaces 中執行時，使用裝置碼登入。

---

## 🔗 導覽

| 方向 | 資源 |
|-----------|----------|
| <strong>上一章</strong> | [自帶應用程式](bring-your-own-app.md) |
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
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->