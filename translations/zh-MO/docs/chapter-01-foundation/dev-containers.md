# 適用於 azd 的開發容器與 GitHub Codespaces

**章節導覽:**
- **📚 課程首頁**: [AZD 初學者指南](../../README.md)
- **📖 目前章節**: 第 1 章－基礎與快速入門
- **⬅️ 上一章**: [自備應用程式](bring-your-own-app.md)
- **🚀 下一章**: [第 2 章：AI 優先開發](../chapter-02-ai-development/README.md)

> 命令與設定審查目標： `azd 1.37.2` (2026 年 11 月)。本次審查並未執行容器建置或 Azure 部署。

## 簡介

在每部機器上安裝 azd、正確的語言執行環境、Docker 和 Azure CLI，既麻煩又費時；這也是教學內容「在我的機器上可以正常運作」但其他人卻無法使用的首要原因。開發 <strong>容器</strong> 只要在一個檔案中描述整套工具鏈，便可解決這個問題。任何人在 VS Code 或 GitHub Codespaces 中開啟專案，都會獲得完全相同的環境，而且已預先安裝 azd。本課將示範如何新增一個。

## 學習目標

完成本課後，你將能夠：
- 了解甚麼是開發容器，以及它如何協助使用 azd
- 在專案中新增精簡的 `.devcontainer/devcontainer.json` 設定
- 透過 Dev Container 功能加入 azd、Azure CLI 和 Docker <em>功能</em>
- 在 GitHub Codespaces 或 VS Code 中開啟專案

## 學習成果

完成本課後，你將能夠：
- 為 azd 專案編寫 `devcontainer.json` 設定檔
- 無需手動安裝，即可加入 azd 和 Azure 工具
- 在容器或 Codespace 內執行 `azd up` 命令

---

## 甚麼是開發容器？

開發容器是一個以 Docker 為基礎的開發環境，由儲存庫中的 `.devcontainer/devcontainer.json` 檔案定義。開啟專案時：

- **VS Code** (配合 Dev Containers 擴充功能) 會建置容器並連接至該容器。
- **GitHub Codespaces** 會在雲端建置相同的容器，並提供以瀏覽器為基礎的編輯器。

無論採用哪種方式，每位貢獻者都會獲得相同的工具——無須再排查「你有沒有安裝 azd？」之類的問題。

```mermaid
graph LR
    Repo[Your Repo<br/>+ devcontainer.json] --> VSCode[VS Code<br/>Dev Containers]
    Repo --> Codespaces[GitHub<br/>Codespaces]
    VSCode --> Env[Identical environment:<br/>azd + az + Docker]
    Codespaces --> Env
```

---

## 第 1 步：建立 devcontainer 檔案

在專案根目錄建立 `.devcontainer/devcontainer.json` ：

```json
{
  "name": "azd-project",
  "image": "mcr.microsoft.com/devcontainers/base:bookworm",
  "features": {
    "ghcr.io/devcontainers/features/azure-cli:1": {},
    "ghcr.io/azure/azure-dev/azd:0": { "version": "1.40.2" },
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

| 項目 | 用途 |
|-----|---------|
| `image` | 容器的基礎作業系統 |
| `features` | 預先建置的安裝程式——此處包括 Azure CLI、 **azd**, Docker 和 Node.js |
| `customizations.vscode.extensions` | 自動安裝 azd 和 Bicep 的 VS Code 擴充功能 |
| `forwardPorts` | 將應用程式連接埠開放給瀏覽器 |
| `postCreateCommand` | 在容器建置完成後執行一次 (此處用作基本檢查) |

> 功能版本 (`azd:0`) 與已安裝的 CLI 版本並不相同。請將該功能的 `version` 選項設為 `"1.40.2"` 以固定 CLI 版本；請勿使用 CLI 版本作為功能標籤。此固定版本於 2026 年 12 月 10 日更新；上方 11 月的審查內容仍為歷史紀錄。

課程儲存庫使用已發布的 Python 3.15/Debian Bookworm 開發
映像檔和 Node.js 26 LTS。應用程式映像檔已另行測試；
這並不代表完整的 Codespaces 或 Dev Containers 功能建置已獲認證。

---

## 第 2 步：按應用程式的語言選用功能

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

在本機建置映像檔時，請保留 `docker-in-docker` 。設定遠端 ACR 建置 (`docker.remoteBuild: true`) 亦可作為替代方案；主機類型本身並不總是要求使用本機 Docker。

---

## 第 3 步：開啟容器

**在 VS Code 中:**
1. 安裝 **Dev Containers** 擴充功能。
2. 開啟專案資料夾。
3. 在提示時按一下 <strong>在容器中重新開啟</strong> ， (或執行 *Dev Containers: Reopen in Container*).

**在 GitHub Codespaces 中:**
1. 將儲存庫推送至 GitHub。
2. 按一下 **Code → Codespaces → Create codespace on main**.
3. 等待容器建置完成——azd 已可在終端機中使用。

如果儲存庫的建立後命令因
TLS 握手失敗而無法下載 Python 套件，請先檢查網絡狀況並參閱機構的指引。
如果你信任並獲准使用清華大學的公開 PyPI 鏡像站，可以
在容器終端機中重試該命令一次，而無須變更容器
設定：

```bash
PIP_INDEX_URL=https://pypi.tuna.tsinghua.edu.cn/simple pip3 install --user -r requirements-dev.txt && azd version && az --version
```

這會將套件請求傳送至該第三方鏡像站，並維持啟用 TLS
驗證。這是可選用的替代做法，並非必須。

---

## 第 4 步：在容器內部署

容器已預先安裝 azd，因此一般工作流程可直接使用：

```bash
azd auth login --use-device-code   # device code is handy inside Codespaces
azd up
```

> **為何要使用 `--use-device-code`?** 在遠端容器或 Codespace 中，沒有本機瀏覽器可供重新導向，因此使用裝置代碼登入是最可靠的方法。你需要將代碼貼到瀏覽器分頁中，以完成登入。

---

## 常見問題

| 問題 | 解決方法 |
|---------|-----|
| `azd up` 無法建置映像檔 | 加入 `docker-in-docker` 功能 |
| Codespaces 中的瀏覽器登入停滯 | 使用 `azd auth login --use-device-code` |
| 團隊成員使用的工具不一致 | 透過 azd 功能的 `version` 選項固定 CLI 版本，並固定語言執行環境版本 |
| 無法在瀏覽器中存取應用程式 | 將連接埠加入 `forwardPorts` |

---

## 總結

- 開發容器可讓每個人的 azd 工具鏈都能重現。
- 透過 Dev Container 功能加入 azd、Azure CLI 和 Docker <em>功能</em>.
- 按應用程式選用語言功能，並在容器主機上保留 `docker-in-docker` 。
- 在 Codespaces 中執行時，請使用裝置代碼登入。

---

## 🔗 導覽

| 方向 | 資源 |
|-----------|----------|
| <strong>上一章</strong> | [自備應用程式](bring-your-own-app.md) |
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
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->