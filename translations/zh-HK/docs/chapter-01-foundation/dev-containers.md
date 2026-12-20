# 適用於 azd 的開發容器與 GitHub Codespaces

**章節導覽:**
- **📚 課程首頁**: [AZD 初學者課程](../../README.md)
- **📖 目前章節**: 第 1 章－基礎知識與快速入門
- **⬅️ 上一章**: [使用你自己的應用程式](bring-your-own-app.md)
- **🚀 下一章**: [第 2 章：AI 優先開發](../chapter-02-ai-development/README.md)

> 指令與設定審查目標： `azd 1.37.2` (2026 年 11 月)。本次審查未執行容器建置或 Azure 部署。

## 簡介

在每部電腦上安裝 azd、合適的語言執行階段、Docker 和 Azure CLI 都很麻煩——這也是教學內容「在我的電腦上可行」卻無法在其他人電腦上運作的首要原因。 <strong>開發容器</strong> 只要在檔案中描述整套工具鏈，就能解決這個問題。任何人在 VS Code 或 GitHub Codespaces 中開啟專案，都會取得完全相同的環境，而且已安裝 azd。本課會示範如何加入開發容器。

## 學習目標

完成本課後，你將能夠：
- 了解開發容器是甚麼，以及它如何協助使用 azd
- 為專案加入精簡的 `.devcontainer/devcontainer.json` 設定
- 透過開發容器功能加入 azd、Azure CLI 和 Docker <em>功能</em>
- 在 GitHub Codespaces 或 VS Code 中開啟專案

## 學習成果

完成本課後，你將能夠：
- 為 azd 專案編寫 `devcontainer.json` 設定
- 無需手動安裝，即可加入 azd 和 Azure 工具
- 在容器或 Codespace 中執行 `azd up` 指令

---

## 甚麼是開發容器？

開發容器是一種以 Docker 為基礎的開發環境，由儲存庫中的 `.devcontainer/devcontainer.json` 檔案定義。當你開啟專案時：

- **VS Code** (會透過 Dev Containers 擴充功能) 建置容器並連接至容器。
- **GitHub Codespaces** 會在雲端建置相同的容器，並提供以瀏覽器為基礎的編輯器。

無論使用哪種方式，每位協作者都會取得相同的工具——再也無須排查「你有沒有安裝 azd？」之類的問題。

```mermaid
graph LR
    Repo[Your Repo<br/>+ devcontainer.json] --> VSCode[VS Code<br/>Dev Containers]
    Repo --> Codespaces[GitHub<br/>Codespaces]
    VSCode --> Env[Identical environment:<br/>azd + az + Docker]
    Codespaces --> Env
```

---

## 步驟 1：建立 devcontainer 檔案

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

各部分的用途：

| 項目 | 用途 |
|-----|---------|
| `image` | 容器的基礎作業系統 |
| `features` | 預先建置的安裝程式——此處包括：Azure CLI、 **azd**, Docker 和 Node.js |
| `customizations.vscode.extensions` | 自動安裝 azd 和 Bicep VS Code 擴充功能 |
| `forwardPorts` | 將應用程式連接埠公開至瀏覽器 |
| `postCreateCommand` | 在容器建置完成後執行一次 (此處用作基本檢查) |

> 功能版本 (`azd:0`) 和已安裝的 CLI 版本並不相同。將功能的 `version` 選項設為 `"1.40.2"` 以鎖定 CLI 版本；請勿將 CLI 版本用作功能標籤。此鎖定版本已於 2026 年 12 月 10 日更新；上方的 11 月審查仍屬歷史紀錄。

課程儲存庫使用已發布的 Python 3.15/Debian Bookworm 開發
映像和 Node.js 26 LTS。應用程式映像已另行測試；
這並不代表完整的 Codespaces 或 Dev Containers 功能建置已獲認證。

---

## 步驟 2：按應用程式的語言選擇功能

將 `node` 功能換成應用程式所用的功能：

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

在本機建置映像時，請保留 `docker-in-docker` 。已設定的遠端 ACR 建置 (`docker.remoteBuild: true`) 亦是另一種選擇；僅憑主機類型，並不代表一定要使用本機 Docker。

---

## 步驟 3：開啟容器

**在 VS Code 中:**
1. 安裝 **Dev Containers** 擴充功能。
2. 開啟專案資料夾。
3. 在出現提示時，按一下 <strong>在容器中重新開啟</strong> ； (或執行 *Dev Containers: Reopen in Container*).

**在 GitHub Codespaces 中:**
1. 將儲存庫推送至 GitHub。
2. 按一下 **Code → Codespaces → Create codespace on main**.
3. 等待容器建置完成——終端機中即可使用 azd。

如果儲存庫的建立後指令因 TLS 交握失敗而無法下載 Python 套件，
請先檢查網絡和機構指引。
如果你信任並獲准使用清華 PyPI 公開鏡像站，可以
在容器終端機中重新執行一次該指令，而無須更改容器
設定：

```bash
PIP_INDEX_URL=https://pypi.tuna.tsinghua.edu.cn/simple pip3 install --user -r requirements-dev.txt && azd version && az --version
```

這會將套件請求傳送至該第三方鏡像站，並保持 TLS
驗證功能啟用。這是可自行選用的替代做法，並非必要步驟。

---

## 步驟 4：在容器內部署

容器已預先安裝 azd，因此一般工作流程可直接使用：

```bash
azd auth login --use-device-code   # device code is handy inside Codespaces
azd up
```

> **為甚麼 `--use-device-code`?** 在遠端容器或 Codespace 中，沒有本機瀏覽器可供重新導向，因此使用裝置代碼登入是可靠的做法。你需要在瀏覽器分頁中輸入代碼，完成登入。

---

## 常見問題

| 問題 | 解決方法 |
|---------|-----|
| `azd up` 無法建置映像 | 加入 `docker-in-docker` 功能 |
| 在 Codespaces 中瀏覽器登入一直停滯 | 使用 `azd auth login --use-device-code` |
| 團隊成員使用的工具各不相同 | 透過 azd 功能的 `version` 選項鎖定 CLI 版本，並鎖定語言執行階段版本 |
| 無法在瀏覽器中連線至應用程式 | 將連接埠加入 `forwardPorts` |

---

## 摘要

- 開發容器可讓每個人都能重現相同的 azd 工具鏈。
- 透過開發容器功能加入 azd、Azure CLI 和 Docker <em>功能</em>.
- 按應用程式選擇語言功能，並在容器主機上保留 `docker-in-docker` 設定。
- 在 Codespaces 中執行時，請使用裝置代碼登入。

---

## 🔗 導覽

| 方向 | 資源 |
|-----------|----------|
| <strong>上一章</strong> | [使用你自己的應用程式](bring-your-own-app.md) |
| <strong>章節首頁</strong> | [第 1 章：基礎知識與快速入門](README.md) |
| <strong>下一章</strong> | [第 2 章：AI 優先開發](../chapter-02-ai-development/README.md) |

## 📖 相關資源

- [安裝與設定](installation.md)
- [指令速查表](../../resources/cheat-sheet.md)
- [Dev Containers 官方規格](https://containers.dev/)
- [azd 開發容器功能](https://github.com/Azure/azure-dev/tree/main/ext/devcontainer)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->