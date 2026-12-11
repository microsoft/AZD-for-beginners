# 安裝及設定指南

**章節導覽:**
- **📚 課程首頁**: [AZD 初學者指南](../../README.md)
- **📖 目前章節**: 第 1 章 — 基礎與快速入門
- **⬅️ 上一章**: [AZD 基礎](azd-basics.md)
- **➡️ 下一章**: [你的第一個專案](first-project.md)
- **🚀 下一章**: [第 2 章：AI 優先開發](../chapter-02-ai-development/microsoft-foundry-integration.md)

## 簡介

本指南將逐步講解如何在系統上安裝及設定 Azure Developer CLI (azd) 。你會學習適用於不同作業系統的多種安裝方法、驗證設定，以及初始設定，以準備好開發環境並部署至 Azure。

## 學習目標

完成本課後，你將能夠：
- 在你的作業系統上成功安裝 Azure Developer CLI
- 使用多種方法設定 Azure 驗證
- 使用所需先決條件設定開發環境
- 了解不同的安裝選項，以及各自的適用時機
- 排解常見的安裝及設定問題

## 學習成果

完成本課後，你將能夠：
- 使用適合你平台的方法安裝 azd
- 使用 azd auth login 登入 Azure
- 驗證安裝並測試基本 azd 指令
- 設定開發環境，以便更有效地使用 azd
- 自行解決常見的安裝問題

無論你使用哪種作業系統或開發環境，本指南都能協助你在系統上安裝及設定 Azure Developer CLI。

## 先決條件

安裝 azd 前，請確保你已具備：
- **Azure 訂用帳戶** - [建立免費帳戶](https://azure.microsoft.com/free/)
- **Azure CLI** (選用) - 如需執行明確使用 `az`的範例；azd 會獨立進行驗證
- **Git** - 用於複製範本及進行版本控制
- **Docker** (選用) - 用於容器化應用程式

**第 2 章 Foundry GA 路徑:** 使用 AZD **1.37.0 或更新版本**, 安裝套件組合，並 `azd ext install microsoft.foundry`使用 Python **3.13+** 及目前版本的 **uv** 執行託管代理程式範例。其程式碼部署模式會在遠端建置，因此不需要在本機使用 Docker 建置。仍然需要 Foundry 權限、區域模型可用性及配額；請參閱 [託管代理程式設定](../chapter-02-ai-development/microsoft-foundry-integration.md#1-prepare-and-initialize).

## 安裝方法

### Windows

#### 選項 1：Windows Package Manager (建議)
```cmd
winget install microsoft.azd
```

#### 選項 2：PowerShell 安裝指令碼
```powershell
# Useful when winget is unavailable
powershell -ex AllSigned -c "Invoke-RestMethod 'https://aka.ms/install-azd.ps1' | Invoke-Expression"
```

#### 選項 3：Chocolatey
```cmd
choco install azd
```

#### 選項 4：手動安裝
1. 從以下位置下載最新版本： [GitHub](https://github.com/Azure/azure-dev/releases)
2. 解壓縮至 `C:\Program Files\azd\`
3. 加入 PATH 環境變數

### macOS

#### 選項 1：Homebrew (建議)
```bash
brew tap azure/azd
brew install azd
```

#### 選項 2：安裝指令碼
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

#### 選項 3：手動安裝
下載適用於你的 macOS 架構的壓縮檔，檔案位於 [版本資產](https://github.com/Azure/azure-dev/releases)，然後解壓縮，並將 `azd` 二進位檔加入你的 `PATH`.

### Linux

#### 選項 1：安裝指令碼 (建議)
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

#### 選項 2：套件管理員

**從版本資產手動安裝:**
```bash
# Download the latest archive for your Linux architecture from:
# https://github.com/Azure/azure-dev/releases
# Then extract it and add the azd binary to your PATH.
```

### GitHub Codespaces

部分 Codespaces 和開發容器環境已預先包含 `azd`，但請先確認，而不要想當然：

```bash
azd version
```

如果 `azd` 不存在，請使用適用於該環境的標準指令碼安裝。

### Docker

```bash
# Run azd in a container
docker run --rm -it -v "$(pwd):/workspace" -w /workspace mcr.microsoft.com/azure-dev-cli-tools:latest

# Create an alias for easier use
alias azd='docker run --rm -it -v "$(pwd):/workspace" -w /workspace mcr.microsoft.com/azure-dev-cli-tools:latest azd'
```

此臨時容器不會在不同執行工作之間保留登入狀態。如需重複部署，請使用 [開發容器設定](dev-containers.md)；容器建置亦需要可從容器內存取的 Docker daemon。

## ✅ 驗證安裝

安裝後，請確認 azd 運作正常：

```bash
# Check version
azd version

# View help
azd --help

# List available templates
azd template list
```

預期輸出：
```
azd version 1.x.x (commit xxxxxx)
```

<strong>注意</strong>: 實際版本號可能有所不同。請查看 [Azure Developer CLI 版本](https://github.com/Azure/azure-dev/releases) 以取得最新版本。

**✅ 安裝成功檢查清單:**
- [ ] `azd version` 顯示版本號而沒有錯誤
- [ ] `azd --help` 顯示指令說明文件
- [ ] `azd template list` 顯示可用範本
- [ ] 你可以建立測試目錄，然後執行 `azd init` 成功

**如果所有檢查都通過，就可以繼續前往 [你的第一個專案](first-project.md)!**

## 驗證設定

### 建議的初學者設定

如要採用以 AZD 為主的工作流程，請使用 `azd auth login`.

```bash
# Required for AZD commands such as azd up
azd auth login

# Verify AZD authentication status
azd auth login --check-status
```

只有在課程期間打算自行執行 `az` 指令時，才使用 Azure CLI 登入。

### Azure CLI 驗證 (選用)
```bash
# Install Azure CLI if not already installed
# Windows: winget install Microsoft.AzureCLI
# macOS: brew install azure-cli
# Linux: see the Azure CLI install docs for your distribution

# Login to Azure
az login

# Verify authentication
az account show
```

### 應使用哪種登入流程？

- 如果你正跟隨 AZD 初學者路徑，主要執行 `azd auth login` ，請使用 `azd` 指令。
- 如果你也想執行 Azure CLI 指令，例如 `az login` 或直接檢視資源，亦請使用 `az account show` 。
- 如果練習同時包含 `azd` 和 `az` 指令，請在開始時各執行一次登入指令。

### 裝置代碼驗證
如果你使用無頭系統，或遇到瀏覽器問題：
```bash
azd auth login --use-device-code
```

### 服務主體 (CI/CD)
適用於自動化環境：
```bash
azd auth login \
  --client-id "<client-id>" \
  --client-secret "<client-secret>" \
  --tenant-id "<tenant-id>"
```

### 驗證完整設定

如果你想在開始第 1 章前快速檢查是否已準備就緒：

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

## 設定

### 全域設定
```bash
# Set default subscription
azd config set defaults.subscription "<subscription-id>"

# Set default location
azd config set defaults.location eastus2

# View all configuration
azd config show
```

### 環境變數
加入你的 shell 設定檔 (`.bashrc`, `.zshrc`, `.profile`):
```bash
# Azure configuration
export AZURE_SUBSCRIPTION_ID="your-subscription-id"
export AZURE_LOCATION="eastus2"

# Enable diagnostics per command rather than relying on undocumented variables
azd version --debug
```

## IDE 整合

### Visual Studio Code
安裝 Azure Developer CLI 擴充功能：
1. 開啟 VS Code
2. 前往擴充功能 (Ctrl+Shift+X)
3. 搜尋「Azure Developer CLI」
4. 安裝擴充功能

功能：
- azure.yaml 的 IntelliSense
- 整合式終端機指令
- 瀏覽範本
- 部署監察

### GitHub Codespaces
建立一個 `.devcontainer/devcontainer.json`:
```json
{
  "name": "Azure Developer CLI",
  "image": "mcr.microsoft.com/devcontainers/base:ubuntu",
  "features": {
    "ghcr.io/azure/azure-dev/azd:latest": {}
  },
  "postCreateCommand": "azd version"
}
```

### IntelliJ/JetBrains
1. 安裝 Azure 外掛程式
2. 設定 Azure 認證
3. 使用整合式終端機執行 azd 指令

## 🐛 安裝疑難排解

### 常見問題

#### 權限被拒 (Windows)
```powershell
# Run PowerShell as Administrator
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

#### PATH 問題
手動將 azd 加入 PATH：

**Windows:**
```cmd
setx PATH "%PATH%;C:\Program Files\azd\"
```

**macOS/Linux:**
```bash
echo 'export PATH=$PATH:/usr/local/bin' >> ~/.bashrc
source ~/.bashrc
```

#### 網絡/Proxy 問題
```bash
# Configure standard proxy environment variables for the current Bash session
export HTTP_PROXY="http://proxy:8080"
export HTTPS_PROXY="http://proxy:8080"
# Use your organization's trusted CA configuration; do not disable TLS validation.
```

#### 版本衝突
```bash
# Remove old installations
# Windows: winget uninstall microsoft.azd
# macOS: brew uninstall azd
# Linux: remove the previous azd binary or symlink before reinstalling

# Clean configuration
rm -rf ~/.azd
```

### 取得更多協助
```bash
# Enable debug logging
azd show --debug

# View current configuration
azd config show

# View current deployment status
azd show
```

## 更新 azd

### 檢查更新
有較新版本推出時，azd 會發出提示；你亦可以使用以下指令確認目前的組建版本：
```bash
azd version
```

### 手動更新

**Windows (winget):**
```cmd
winget upgrade microsoft.azd
```

**macOS (Homebrew):**
```bash
brew upgrade azd
```

**Linux:**
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

## 💡 常見問題

<details>
<summary><strong>azd 和 az CLI 有甚麼分別？</strong></summary>

**Azure CLI (az)**: 用於管理個別 Azure 資源的低階工具
- `az webapp create`, `az storage account create`
- 一次處理一項資源
- 專注於基礎結構管理

**Azure Developer CLI (azd)**: 用於完整應用程式部署的高階工具
- `azd up` 部署整個應用程式及其所有資源
- 以範本為本的工作流程
- 專注於提升開發人員生產力

<strong>兩者互相獨立</strong>: azd 預設使用自己的驗證。只有在執行 `az` 指令時才安裝並登入 Azure CLI，或明確選擇使用 `azd config set auth.useAzCliAuth true`.
</details>

<details>
<summary><strong>我可以在現有 Azure 資源上使用 azd 嗎？</strong></summary>

可以! 你可以：
1. 將現有資源匯入 azd 環境
2. 在 Bicep 範本中參照現有資源
3. 在現有基礎結構旁使用 azd 部署新項目

詳情請參閱 [設定指南](../chapter-03-configuration/configuration.md) 。
</details>

<details>
<summary><strong>azd 能否與 Azure Government 或 Azure China 搭配使用？</strong></summary>

可以，請設定雲端：
```bash
# Azure Government (azd)
azd config set cloud.name AzureUSGovernment
azd auth login

# Azure China (alternative)
azd config set cloud.name AzureChinaCloud
azd auth login
```

如果你亦使用 Azure CLI，請另外設定 `az cloud set --name ...` 。範本服務及模型的可用性會因雲端而異。
</details>

<details>
<summary><strong>我可以在 CI/CD 管道中使用 azd 嗎？</strong></summary>

當然可以! azd 專為自動化而設計：
- 整合 GitHub Actions
- 支援 Azure DevOps
- 服務主體驗證
- 非互動模式

請參閱 [部署指南](../chapter-04-infrastructure/deployment-guide.md) 了解 CI/CD 模式。
</details>

<details>
<summary><strong>使用 azd 的成本是多少？</strong></summary>

azd 本身 <strong>完全免費</strong> 而且是開源軟件。你只需支付以下項目的費用：
- 你部署的 Azure 資源
- Azure 使用費用 (運算、儲存等)

使用 `azd provision --preview` 檢視建議部署的資源，然後使用 [Azure 價格計算器](https://azure.microsoft.com/pricing/calculator/)估算費用。預覽功能不會計算價格。
</details>

## 下一步

1. <strong>完成驗證</strong>: 確保你可以存取 Azure 訂用帳戶
2. <strong>試行首次部署</strong>: 按照 [第一個專案指南](first-project.md)
3. <strong>探索範本</strong>: 使用以下指令瀏覽可用範本： `azd template list`
4. **設定你的 IDE**: 設定開發環境

## 支援

如果遇到問題：
- [官方文件](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [回報問題](https://github.com/Azure/azure-dev/issues)
- [社群討論](https://github.com/Azure/azure-dev/discussions)
- [Azure 支援](https://azure.microsoft.com/support/)
- [**Azure Agent Skills**](https://skills.sh/microsoft/github-copilot-for-azure) - 在編輯器中直接取得 Azure 指令指引，使用 `npx skills add microsoft/github-copilot-for-azure`

---

**章節導覽:**
- **📚 課程首頁**: [AZD 初學者指南](../../README.md)
- **📖 目前章節**: 第 1 章 — 基礎與快速入門
- **⬅️ 上一章**: [AZD 基礎](azd-basics.md) 
- **➡️ 下一章**: [你的第一個專案](first-project.md)
- **🚀 下一章**: [第 2 章：AI 優先開發](../chapter-02-ai-development/microsoft-foundry-integration.md)

**✅ 安裝完成!** 繼續前往 [你的第一個專案](first-project.md) ，開始使用 azd 建置。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->