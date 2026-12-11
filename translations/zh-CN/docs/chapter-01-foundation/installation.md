# 安装与设置指南

**章节导航:**
- **📚 课程主页**: [面向初学者的 AZD](../../README.md)
- **📖 当前章节**: 第 1 章 - 基础与快速入门
- **⬅️ 上一章**: [AZD 基础知识](azd-basics.md)
- **➡️ 下一章**: [你的第一个项目](first-project.md)
- **🚀 下一章**: [第 2 章：AI 优先开发](../chapter-02-ai-development/microsoft-foundry-integration.md)

## 简介

本指南将带你完成 Azure Developer CLI 的安装和配置 (azd) 在你的系统上。你将了解适用于不同操作系统的多种安装方法、身份验证设置以及初始配置，为 Azure 部署准备好开发环境。

## 学习目标

完成本课后，你将能够：
- 在你的操作系统上成功安装 Azure Developer CLI
- 使用多种方法配置 Azure 身份验证
- 使用必要的先决条件设置开发环境
- 了解不同的安装选项及其适用场景
- 排查常见的安装和设置问题

## 学习成果

完成本课后，你将能够：
- 使用适合你平台的方法安装 azd
- 使用 azd auth login 向 Azure 进行身份验证
- 验证安装并测试基本的 azd 命令
- 配置开发环境，以便高效使用 azd
- 独立解决常见安装问题

无论你使用何种操作系统或开发环境，本指南都将帮助你在系统上安装和配置 Azure Developer CLI。

## 先决条件

安装 azd 之前，请确保你具备以下条件：
- **Azure 订阅** - [创建免费帐户](https://azure.microsoft.com/free/)
- **Azure CLI** (可选) - 对于明确运行 `az`的示例；azd 会独立进行身份验证
- **Git** - 用于克隆模板和进行版本控制
- **Docker** (可选) - 用于容器化应用程序

**第 2 章 Foundry GA 路径:** 使用 AZD **1.37.0 或更高版本**, 安装捆绑包，并使用 `azd ext install microsoft.foundry`，并使用 Python **3.13+** 和当前版本的 **uv** 运行托管代理示例。其代码部署模式会在远程构建，因此不需要在本地使用 Docker 构建。仍然需要 Foundry 权限、区域模型可用性和配额；请参阅 [托管代理设置](../chapter-02-ai-development/microsoft-foundry-integration.md#1-prepare-and-initialize).

## 安装方法

### Windows

#### 选项 1：Windows 包管理器 (推荐)
```cmd
winget install microsoft.azd
```

#### 选项 2：PowerShell 安装脚本
```powershell
# Useful when winget is unavailable
powershell -ex AllSigned -c "Invoke-RestMethod 'https://aka.ms/install-azd.ps1' | Invoke-Expression"
```

#### 选项 3：Chocolatey
```cmd
choco install azd
```

#### 选项 4：手动安装
1. 从以下位置下载最新版本： [GitHub](https://github.com/Azure/azure-dev/releases)
2. 解压到 `C:\Program Files\azd\`
3. 添加到 PATH 环境变量

### macOS

#### 选项 1：Homebrew (推荐)
```bash
brew tap azure/azd
brew install azd
```

#### 选项 2：安装脚本
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

#### 选项 3：手动安装
从以下位置下载适用于你的 macOS 架构的压缩包： [发布资源](https://github.com/Azure/azure-dev/releases)，解压后，将 `azd` 二进制文件添加到你的 `PATH`.

### Linux

#### 选项 1：安装脚本 (推荐)
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

#### 选项 2：包管理器

**从发布资源手动安装:**
```bash
# Download the latest archive for your Linux architecture from:
# https://github.com/Azure/azure-dev/releases
# Then extract it and add the azd binary to your PATH.
```

### GitHub Codespaces

某些 Codespaces 和开发容器环境已包含 `azd`，但请务必验证，而不要想当然地认为它已包含：

```bash
azd version
```

如果 `azd` 缺失，请使用适用于该环境的标准脚本进行安装。

### Docker

```bash
# Run azd in a container
docker run --rm -it -v "$(pwd):/workspace" -w /workspace mcr.microsoft.com/azure-dev-cli-tools:latest

# Create an alias for easier use
alias azd='docker run --rm -it -v "$(pwd):/workspace" -w /workspace mcr.microsoft.com/azure-dev-cli-tools:latest azd'
```

此临时容器不会在不同运行之间保留登录状态。如需重复部署，请使用 [开发容器设置](dev-containers.md)；容器构建还需要能够从容器内部访问 Docker 守护进程。

## ✅ 验证安装

安装完成后，请验证 azd 是否正常工作：

```bash
# Check version
azd version

# View help
azd --help

# List available templates
azd template list
```

预期输出：
```
azd version 1.x.x (commit xxxxxx)
```

<strong>注意</strong>: 实际版本号可能有所不同。请查看 [Azure Developer CLI 发布版本](https://github.com/Azure/azure-dev/releases) 以获取最新版本。

**✅ 安装成功检查清单:**
- [ ] `azd version` 显示版本号且没有错误
- [ ] `azd --help` 显示命令文档
- [ ] `azd template list` 显示可用模板
- [ ] 你可以创建一个测试目录并运行 `azd init` 且运行成功

**如果所有检查都通过，就可以继续进行 [你的第一个项目](first-project.md)!**

## 身份验证设置

### 推荐的初学者设置

对于以 AZD 为主的工作流，请使用 `azd auth login`.

```bash
# Required for AZD commands such as azd up
azd auth login

# Verify AZD authentication status
azd auth login --check-status
```

仅当你计划在课程中自行运行 `az` 命令时，才使用 Azure CLI 登录。

### Azure CLI 身份验证 (可选)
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

### 应该使用哪种登录流程？

- 如果你正在学习初学者 AZD 路径，主要运行 `azd auth login` 命令，请使用 `azd` 。
- 如果你还想运行 Azure CLI 命令（例如 `az login` 或直接检查资源），也请使用 `az account show` 。
- 如果练习同时包含 `azd` 和 `az` 命令，请在开始时各运行一次登录命令。

### 设备代码身份验证
如果你使用的是无头系统或遇到浏览器问题：
```bash
azd auth login --use-device-code
```

### 服务主体 (CI/CD)
适用于自动化环境：
```bash
azd auth login \
  --client-id "<client-id>" \
  --client-secret "<client-secret>" \
  --tenant-id "<tenant-id>"
```

### 验证完整设置

如果你想在开始第 1 章前快速检查是否已准备就绪：

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

## 配置

### 全局配置
```bash
# Set default subscription
azd config set defaults.subscription "<subscription-id>"

# Set default location
azd config set defaults.location eastus2

# View all configuration
azd config show
```

### 环境变量
添加到 shell 配置文件 (`.bashrc`, `.zshrc`, `.profile`):
```bash
# Azure configuration
export AZURE_SUBSCRIPTION_ID="your-subscription-id"
export AZURE_LOCATION="eastus2"

# Enable diagnostics per command rather than relying on undocumented variables
azd version --debug
```

## IDE 集成

### Visual Studio Code
安装 Azure Developer CLI 扩展：
1. 打开 VS Code
2. 转到扩展 (Ctrl+Shift+X)
3. 搜索“Azure Developer CLI”
4. 安装扩展

功能：
- azure.yaml 的 IntelliSense
- 集成终端命令
- 浏览模板
- 部署监控

### GitHub Codespaces
创建一个 `.devcontainer/devcontainer.json`:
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
1. 安装 Azure 插件
2. 配置 Azure 凭据
3. 使用集成终端运行 azd 命令

## 🐛 安装故障排除

### 常见问题

#### 权限被拒绝 (Windows)
```powershell
# Run PowerShell as Administrator
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

#### PATH 问题
手动将 azd 添加到 PATH：

**Windows:**
```cmd
setx PATH "%PATH%;C:\Program Files\azd\"
```

**macOS/Linux:**
```bash
echo 'export PATH=$PATH:/usr/local/bin' >> ~/.bashrc
source ~/.bashrc
```

#### 网络/代理问题
```bash
# Configure standard proxy environment variables for the current Bash session
export HTTP_PROXY="http://proxy:8080"
export HTTPS_PROXY="http://proxy:8080"
# Use your organization's trusted CA configuration; do not disable TLS validation.
```

#### 版本冲突
```bash
# Remove old installations
# Windows: winget uninstall microsoft.azd
# macOS: brew uninstall azd
# Linux: remove the previous azd binary or symlink before reinstalling

# Clean configuration
rm -rf ~/.azd
```

### 获取更多帮助
```bash
# Enable debug logging
azd show --debug

# View current configuration
azd config show

# View current deployment status
azd show
```

## 更新 azd

### 检查更新
有较新版本可用时，azd 会发出警告；你也可以通过以下命令确认当前安装的版本：
```bash
azd version
```

### 手动更新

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

## 💡 常见问题

<details>
<summary><strong>azd 和 az CLI 有什么区别？</strong></summary>

**Azure CLI (az)**: 用于管理单个 Azure 资源的底层工具
- `az webapp create`, `az storage account create`
- 一次处理一个资源
- 侧重于基础设施管理

**Azure Developer CLI (azd)**: 用于完整应用部署的高级工具
- `azd up` 可部署包含所有资源的完整应用
- 基于模板的工作流
- 侧重于提高开发人员的工作效率

<strong>两者相互独立</strong>: 默认情况下，azd 使用自己的身份验证。仅在需要运行 `az` 命令时才安装并登录 Azure CLI，或者明确选择使用 `azd config set auth.useAzCliAuth true`.
</details>

<details>
<summary><strong>我可以将 azd 用于现有 Azure 资源吗？</strong></summary>

可以! 你可以：
1. 将现有资源导入 azd 环境
2. 在 Bicep 模板中引用现有资源
3. 在现有基础设施旁使用 azd 进行新部署

详情请参阅 [配置指南](../chapter-03-configuration/configuration.md) 。
</details>

<details>
<summary><strong>azd 能否与 Azure Government 或 Azure China 配合使用？</strong></summary>

可以，配置云环境：
```bash
# Azure Government (azd)
azd config set cloud.name AzureUSGovernment
azd auth login

# Azure China (alternative)
azd config set cloud.name AzureChinaCloud
azd auth login
```

如果你也使用 Azure CLI，请单独配置 `az cloud set --name ...` 。模板服务和模型的可用情况因云环境而异。
</details>

<details>
<summary><strong>我可以在 CI/CD 管道中使用 azd 吗？</strong></summary>

当然可以! azd 专为自动化而设计：
- 集成 GitHub Actions
- 支持 Azure DevOps
- 服务主体身份验证
- 非交互模式

请参阅 [部署指南](../chapter-04-infrastructure/deployment-guide.md) 了解 CI/CD 模式。
</details>

<details>
<summary><strong>使用 azd 需要多少费用？</strong></summary>

azd 本身 <strong>完全免费</strong> 且为开源软件。你只需为以下内容付费：
- 你部署的 Azure 资源
- Azure 资源使用费用 (计算、存储等)

使用 `azd provision --preview` 检查计划创建的资源，然后通过 [Azure 定价计算器](https://azure.microsoft.com/pricing/calculator/)估算费用。预览不会计算价格。
</details>

## 后续步骤

1. <strong>完成身份验证</strong>: 确保你能够访问 Azure 订阅
2. <strong>尝试首次部署</strong>: 按照 [首个项目指南](first-project.md)
3. <strong>探索模板</strong>: 使用以下命令浏览可用模板： `azd template list`
4. **配置 IDE**: 设置开发环境

## 支持

如果遇到问题：
- [官方文档](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [报告问题](https://github.com/Azure/azure-dev/issues)
- [社区讨论](https://github.com/Azure/azure-dev/discussions)
- [Azure 支持](https://azure.microsoft.com/support/)
- [**Azure Agent Skills**](https://skills.sh/microsoft/github-copilot-for-azure) - 直接在编辑器中获取 Azure 命令指导，方法是使用 `npx skills add microsoft/github-copilot-for-azure`

---

**章节导航:**
- **📚 课程主页**: [面向初学者的 AZD](../../README.md)
- **📖 当前章节**: 第 1 章 - 基础与快速入门
- **⬅️ 上一章**: [AZD 基础知识](azd-basics.md) 
- **➡️ 下一章**: [你的第一个项目](first-project.md)
- **🚀 下一章**: [第 2 章：AI 优先开发](../chapter-02-ai-development/microsoft-foundry-integration.md)

**✅ 安装完成!** 继续学习 [你的第一个项目](first-project.md) ，开始使用 azd 构建项目。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->