# 安裝及設定指南

**章節導覽:**
- **📚 課程首頁**: [AZD 初學者指南](../../README.md)
- **📖 目前章節**: 第 1 章－基礎知識及快速入門
- **⬅️ 上一章**: [AZD 基礎知識](azd-basics.md)
- **➡️ 下一章**: [您的第一個專案](first-project.md)
- **🚀 下一章**: [第 2 章：AI 優先開發](../chapter-02-ai-development/microsoft-foundry-integration.md)

## 簡介

本指南將逐步引導您在系統上安裝及設定 Azure Developer CLI (azd) 。您將了解適用於不同作業系統的多種安裝方法、驗證設定，以及初始設定，以便為 Azure 部署準備開發環境。

## 學習目標

完成本課後，您將能夠：
- 在您的作業系統上成功安裝 Azure Developer CLI
- 使用多種方法設定 Azure 驗證
- 使用所需的先決條件設定開發環境
- 了解不同的安裝選項，以及各選項的適用時機
- 排解常見的安裝及設定問題

## 學習成果

完成本課後，您將能夠：
- 使用適合您平台的方法安裝 azd
- 使用 azd auth login 驗證 Azure 身分
- 確認安裝並測試基本的 azd 命令
- 設定開發環境，以最佳方式使用 azd
- 自行解決常見的安裝問題

無論您使用哪種作業系統或開發環境，本指南都會協助您在系統上安裝及設定 Azure Developer CLI。

## 先決條件

安裝 azd 前，請確保您具備：
- **Azure 訂用帳戶** - [建立免費帳戶](https://azure.microsoft.com/free/)
- **Azure CLI** (選用) －適用於明確執行 `az`；azd 會使用自己的驗證方式
- **Git** －用於複製範本及進行版本控制
- **Docker** (選用) －適用於容器化應用程式

**第 2 章 Foundry GA 路徑:** 使用 AZD **1.37.0 或更新版本**, 安裝套件 `azd ext install microsoft.foundry`，並使用 Python **3.13+** 及最新版本的 **uv** 來執行託管代理程式範例。其程式碼部署模式會在遠端建置，因此不需要在本機使用 Docker 建置。您仍須具備 Foundry 權限、區域模型可用性及配額；請參閱 [託管代理程式設定](../chapter-02-ai-development/microsoft-foundry-integration.md#1-prepare-and-initialize).

## 安裝方法

### Windows

#### 選項 1：Windows 套件管理員 (建議)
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
從以下位置下載適用於您 macOS 架構的壓縮檔： [版本資產](https://github.com/Azure/azure-dev/releases)，將其解壓縮，然後將 `azd` 二進位檔加入您的 `PATH`.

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

部分 Codespaces 及開發容器環境已包含 `azd`，但請先確認，不要直接假設已有安裝：

```bash
azd version
```

如果 `azd` 不存在，請使用該環境的標準指令碼安裝。

### Docker

```bash
# Run azd in a container
docker run --rm -it -v "$(pwd):/workspace" -w /workspace mcr.microsoft.com/azure-dev-cli-tools:latest

# Create an alias for easier use
alias azd='docker run --rm -it -v "$(pwd):/workspace" -w /workspace mcr.microsoft.com/azure-dev-cli-tools:latest azd'
```

此暫時性容器不會在不同執行之間保留登入狀態。若要重複部署，請使用 [開發容器設定](dev-containers.md)；容器建置亦需要可從容器內存取的 Docker 常駐程式。

## ✅ 確認安裝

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

<strong>注意</strong>: 實際版本號可能有所不同。請查看 [Azure Developer CLI 版本](https://github.com/Azure/azure-dev/releases) 以了解最新版本。

**✅ 安裝成功檢查清單:**
- [ ] `azd version` 顯示版本號且沒有錯誤
- [ ] `azd --help` 顯示命令文件
- [ ] `azd template list` 顯示可用範本
- [ ] 您可以建立測試目錄並執行 `azd init` 成功

**如果所有檢查均通過，您便可以繼續前往 [您的第一個專案](first-project.md)!**

## 驗證設定

### 建議的初學者設定

若要以 AZD 為主進行工作流程，請使用 `azd auth login`.

```bash
# Required for AZD commands such as azd up
azd auth login

# Verify AZD authentication status
azd auth login --check-status
```

登入。只有在課程中打算自行執行 `az` 命令時，才使用 Azure CLI 登入。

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

- 若您依循 AZD 初學者路徑，並主要執行 `azd auth login` 命令，請使用 `azd` 。
- 若您亦想執行 Azure CLI 命令，例如 `az login` 或直接檢視資源，請同時使用 `az account show` 。
- 如果練習同時包含 `azd` 及 `az` 命令，請在開始時各執行一次登入命令。

### 裝置代碼驗證
如果您使用無頭系統或遇到瀏覽器問題：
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

若要在開始第 1 章前快速檢查是否已準備就緒：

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
加入您的殼層設定檔 (`.bashrc`, `.zshrc`, `.profile`):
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
3. 搜尋 Azure Developer CLI
4. 安裝擴充功能

功能：
- azure.yaml 的 IntelliSense
- 整合式終端機命令
- 瀏覽範本
- 監控部署

### GitHub Codespaces
建立 `.devcontainer/devcontainer.json`:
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
3. 使用整合式終端機執行 azd 命令

## 🐛 安裝疑難排解

### 常見問題

#### 權限遭拒 (Windows)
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
azd 會在有較新版本時發出提示，您亦可使用以下命令確認目前的組建版本：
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
<summary><strong>azd 與 az CLI 有何分別？</strong></summary>

**Azure CLI (az)**: 用於管理個別 Azure 資源的低階工具
- `az webapp create`, `az storage account create`
- 一次管理一項資源
- 著重基礎結構管理

**Azure Developer CLI (azd)**: 用於完整應用程式部署的高階工具
- `azd up` 部署整個應用程式及其所有資源
- 以範本為基礎的工作流程
- 著重提升開發人員生產力

<strong>兩者互相獨立</strong>: azd 預設使用自己的驗證方式。只有在需要執行 `az` 命令時才安裝並登入 Azure CLI，或明確選擇使用 `azd config set auth.useAzCliAuth true`.
</details>

<details>
<summary><strong>可以在現有 Azure 資源中使用 azd 嗎？</strong></summary>

可以! 您可以：
1. 將現有資源匯入 azd 環境
2. 在 Bicep 範本中參照現有資源
3. 在現有基礎結構旁使用 azd 進行新部署

詳情請參閱 [設定指南](../chapter-03-configuration/configuration.md) 。
</details>

<details>
<summary><strong>azd 能否搭配 Azure Government 或 Azure China 使用？</strong></summary>

可以，請設定雲端：
```bash
# Azure Government (azd)
azd config set cloud.name AzureUSGovernment
azd auth login

# Azure China (alternative)
azd config set cloud.name AzureChinaCloud
azd auth login
```

如果您亦使用 Azure CLI，請另外設定 `az cloud set --name ...` 。不同雲端的範本服務及模型可用性各異。
</details>

<details>
<summary><strong>可以在 CI/CD 管道中使用 azd 嗎？</strong></summary>

當然可以! azd 專為自動化而設計：
- 整合 GitHub Actions
- 支援 Azure DevOps
- 服務主體驗證
- 非互動模式

請參閱 [部署指南](../chapter-04-infrastructure/deployment-guide.md) 以了解 CI/CD 模式。
</details>

<details>
<summary><strong>使用 azd 的費用是多少？</strong></summary>

azd 本身 <strong>完全免費</strong> 而且是開放原始碼。您只需支付：
- 您部署的 Azure 資源
- Azure 使用費用 (運算、儲存體等)

使用 `azd provision --preview` 檢視建議部署的資源，然後使用 [Azure 價格計算器](https://azure.microsoft.com/pricing/calculator/)估算其費用。預覽不會計算價格。
</details>

## 下一步

1. <strong>完成驗證</strong>: 確保您可以存取 Azure 訂用帳戶
2. <strong>嘗試首次部署</strong>: 依照 [第一個專案指南](first-project.md)
3. <strong>探索範本</strong>: 使用以下命令瀏覽可用範本 `azd template list`
4. **設定 IDE**: 設定您的開發環境

## 支援

如果您遇到問題：
- [官方文件](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [回報問題](https://github.com/Azure/azure-dev/issues)
- [社群討論](https://github.com/Azure/azure-dev/discussions)
- [Azure 支援](https://azure.microsoft.com/support/)
- [**Azure 代理程式技能**](https://skills.sh/microsoft/github-copilot-for-azure) －直接在編輯器中取得 Azure 命令指引，方法是使用 `npx skills add microsoft/github-copilot-for-azure`

---

**章節導覽:**
- **📚 課程首頁**: [AZD 初學者指南](../../README.md)
- **📖 目前章節**: 第 1 章－基礎知識及快速入門
- **⬅️ 上一章**: [AZD 基礎知識](azd-basics.md) 
- **➡️ 下一章**: [您的第一個專案](first-project.md)
- **🚀 下一章**: [第 2 章：AI 優先開發](../chapter-02-ai-development/microsoft-foundry-integration.md)

**✅ 安裝完成!** 繼續前往 [您的第一個專案](first-project.md) ，開始使用 azd 建置。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->