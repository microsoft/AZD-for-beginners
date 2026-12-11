# AZD 初学者：结构化学习之旅

![AZD 初学者](../../translated_images/zh-CN/azdbeginners.5527441dd9f74068.webp) 

[![GitHub 关注者](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![GitHub 复刻数](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![GitHub 星标数](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![Azure Discord](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### 自动翻译 (始终保持最新)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[阿拉伯语](../ar/README.md) | [孟加拉语](../bn/README.md) | [保加利亚语](../bg/README.md) | [缅甸语 (缅甸)](../my/README.md) | [中文 (简体)](./README.md) | [中文 (繁体，香港)](../zh-HK/README.md) | [中文 (繁体，澳门)](../zh-MO/README.md) | [中文 (繁体，台湾)](../zh-TW/README.md) | [克罗地亚语](../hr/README.md) | [捷克语](../cs/README.md) | [丹麦语](../da/README.md) | [荷兰语](../nl/README.md) | [爱沙尼亚语](../et/README.md) | [芬兰语](../fi/README.md) | [法语](../fr/README.md) | [德语](../de/README.md) | [希腊语](../el/README.md) | [希伯来语](../he/README.md) | [印地语](../hi/README.md) | [匈牙利语](../hu/README.md) | [印度尼西亚语](../id/README.md) | [意大利语](../it/README.md) | [日语](../ja/README.md) | [卡纳达语](../kn/README.md) | [高棉语](../km/README.md) | [韩语](../ko/README.md) | [立陶宛语](../lt/README.md) | [马来语](../ms/README.md) | [马拉雅拉姆语](../ml/README.md) | [马拉地语](../mr/README.md) | [尼泊尔语](../ne/README.md) | [尼日利亚皮钦语](../pcm/README.md) | [挪威语](../no/README.md) | [波斯语 (波斯语)](../fa/README.md) | [波兰语](../pl/README.md) | [葡萄牙语 (巴西)](../pt-BR/README.md) | [葡萄牙语 (葡萄牙)](../pt-PT/README.md) | [旁遮普语 (古尔穆基文)](../pa/README.md) | [罗马尼亚语](../ro/README.md) | [俄语](../ru/README.md) | [塞尔维亚语 (西里尔字母)](../sr/README.md) | [斯洛伐克语](../sk/README.md) | [斯洛文尼亚语](../sl/README.md) | [西班牙语](../es/README.md) | [斯瓦希里语](../sw/README.md) | [瑞典语](../sv/README.md) | [他加禄语 (菲律宾语)](../tl/README.md) | [泰米尔语](../ta/README.md) | [泰卢固语](../te/README.md) | [泰语](../th/README.md) | [土耳其语](../tr/README.md) | [乌克兰语](../uk/README.md) | [乌尔都语](../ur/README.md) | [越南语](../vi/README.md)

> **更愿意在本地克隆?**
>
> 此存储库包含 50 多种语言的翻译，会显著增加下载大小。若要在不下载翻译的情况下克隆，请使用稀疏检出：
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> 这样即可获得完成课程所需的一切，同时大幅加快下载速度。
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 azd 今日新动态

> 📌 **Foundry 正式发布更新 (2026-11-09):** 该 **`microsoft.foundry` 1.0 bundle 已正式发布**, 已于 [2026 年 11 月 5 日](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)。使用 **`azd >= 1.37.0`** 并通过以下方式安装 `azd ext install microsoft.foundry`。请按照 [托管代理操作指南](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) 完成设置、本地测试和部署。本次更新基于已发布的指南，并非实时 Azure 部署；bundle 正式发布并不意味着所有可选功能、扩展或 SDK 都已正式发布。

Azure Developer CLI 通过受支持的主机、模板和扩展，支持多种应用类型，包括 Web 应用、API 和 AI 代理。

这对你意味着：

- **用于 Foundry 开发的正式版 bundle.** `microsoft.foundry` 会安装七个核心扩展，包括代理、项目和 Agent Inspector。代理代码和部署设置会保存在 `azure.yaml`.
- **先在本地测试，再部署代码.** 使用 `azd ai agent init --deploy-mode code`, `azd provision`，以及 `azd ai agent run` 来检查本地请求和响应。然后使用 `azd deploy` 在 Foundry 中进行远程生成，无需在本地生成容器。
- **单独衡量质量.** 安装 **`azure.ai.evaluations`** 以获得 `azd ai eval generate`, `init`，以及 `run start`；它不包含在 bundle 中。请将经过审核的数据集和评分准则与代码一同保存。旧项目应按照 [评估和优化迁移指南](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **在 CI/CD 中复用配置/CD.** 成功完成 `azd up`后，使用 `azd pipeline config`配置管道。在运行器上安装 bundle，并保留生成的身份验证和环境设置。
- **让日常使用更加顺畅.** 近期版本使 `azd init` 具备幂等性 (可安全地重复运行)，使 `azd auth login` 能够自动清除过期令牌，并新增了友好的 `azd tool` 首次运行设置提示。
- **核心工作流没有改变.** 无论你部署的是待办事项应用、微服务还是多代理 AI 解决方案，使用的命令都相同。

> **Aspire 用户须知:** Microsoft 现在将该产品简称为 **Aspire** (原名为“.NET Aspire”)。azd 对 Aspire 的支持没有变化——仅名称更新了。

如果你以前用过 azd，AI 支持是它自然的扩展，而不是独立工具或高级学习路线。如果你是从头开始学习，就会掌握一套适用于各种场景的工作流。

---

## 🚀 什么是 Azure Developer CLI (azd)?

**Azure Developer CLI (azd)** 是一款对开发者友好的命令行工具，可让你轻松将应用部署到 Azure。你无需手动创建并连接数十个 Azure 资源，只需一条命令即可部署整个应用。

### 神奇之处在于 `azd up`

```bash
# This single command does everything:
# ✅ Creates all Azure resources  
# ✅ Configures networking and security
# ✅ Builds your application code
# ✅ Deploys to Azure
# ✅ Gives you a working URL
azd up
```

模板提供应用和基础设施配置。要成功部署，仍需使用受支持的服务/和模型，并具备足够的配额和权限，提供正确的输入，并验证已部署的应用。 `azd up` 并不会自动让模板变得安全、合规或可用于生产环境。

---

## ❓ Azure Developer CLI 与 Azure CLI：有何区别？

这是初学者最常问的问题。简单来说：

| 功能 | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| <strong>用途</strong> | 管理单个 Azure 资源 | 部署完整应用 |
| <strong>思路</strong> | 以基础设施为中心 | 以应用为中心 |
| <strong>示例</strong> | `az webapp create --name myapp...` | `azd up` |
| <strong>学习曲线</strong> | 需要了解 Azure 服务 | 只需了解自己的应用 |
| <strong>最适合</strong> | DevOps、基础设施 | 开发者、原型设计 |

### 简单类比

- **Azure CLI** 就像拥有建造房屋所需的所有工具——锤子、锯子、钉子。你可以建造任何东西，但需要懂得建筑。
- **Azure Developer CLI** 就像聘请承包商——你描述想要什么，他们负责建造。

### 何时使用哪种工具

| 场景 | 使用此工具 |
|----------|----------|
| “我想快速部署 Web 应用” | `azd up` |
| “我只需要创建一个存储帐户” | `az storage account create` |
| “我正在构建完整的 AI 应用” | `azd init --template azure-search-openai-demo` |
| “我需要调试特定的 Azure 资源” | `az resource show` |
| “我想部署到已配置的生产环境” | 在继续之前，请检查配置、访问权限、成本和运维方面的关卡 `azd up --environment production` |

### 它们可以协同工作!

AZD 和 Azure CLI 使用独立的身份验证和配置。使用 `azd auth login` 来运行 AZD，并在钩子或诊断命令明确需要 Azure CLI 时使用 `az login` 。你可以同时使用两者：
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 在 Awesome AZD 中查找模板

无需从头开始! **Awesome AZD** 是社区整理的即用型部署模板集合：

| 资源 | 说明 |
|----------|-------------|
| 🔗 [**Awesome AZD 模板库**](https://azure.github.io/awesome-azd/) | 浏览 200 多个模板，一键部署 |
| 🔗 [<strong>提交模板</strong>](https://github.com/Azure/awesome-azd/issues) | 向社区贡献你自己的模板 |
| 🔗 [**GitHub 存储库**](https://github.com/Azure/awesome-azd) | 为项目点星并浏览源代码 |

### Awesome AZD 中的热门 AI 模板

请在各自的空目录中选择一个模板；下面的命令是可选方案。末尾的 `.` 用于初始化该目录。

```bash
# RAG Chat with Microsoft Foundry Models + AI Search
azd init --template azure-search-openai-demo .

# Quick AI Chat Application
azd init --template openai-chat-app-quickstart .

# AI Agents with Foundry Agents
azd init --template get-started-with-ai-agents .
```

---

## 🎯 三步快速入门

开始之前，请确保你的计算机已为要部署的模板做好准备：

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

如果任何必需的检查未通过，请先解决问题，然后再继续快速入门。

### 步骤 1：安装 AZD (2 分钟)

**Windows:**
```powershell
winget install microsoft.azd
```

**macOS:**
```bash
brew tap azure/azd && brew install azd
```

**Linux:**
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

### 步骤 2：为 AZD 进行身份验证

```bash
# Optional if you plan to use Azure CLI commands directly in this course
az login

# Required for AZD workflows
azd auth login
```

如果不确定需要哪一种，请按照 [安装与设置](docs/chapter-01-foundation/installation.md#authentication-setup).

### 中的完整设置流程操作。

```bash
# Initialize from a template
azd init --template todo-nodejs-mongo .

# Deploy to Azure (creates everything!)
azd up
```

**🎉 步骤 3：部署你的第一个应用!** 就这么简单

### 你的应用现在已上线 Azure。 (清理!)

```bash
# Remove all resources when done experimenting
azd down --force --purge
```

---

## 📚 如何使用本课程

本课程专为 <strong>循序渐进的学习</strong> 而设计——从你熟悉的内容开始，逐步深入：

| 你的经验 | 从这里开始 |
|-----------------|------------|
| **刚接触 Azure** | [第 1 章：基础知识](#-chapter-1-foundation--quick-start) |
| **了解 Azure，刚开始使用 AZD** | [第 1 章：基础知识](#-chapter-1-foundation--quick-start) |
| **想要部署 AI 应用** | [第 2 章：AI 优先开发](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| <strong>想要动手实践</strong> | [🎓 交互式研讨会](workshop/README.md) ——3 到 4 小时的指导式实验 |
| <strong>需要生产环境模式</strong> | [第 8 章：生产与企业](#-chapter-8-production--enterprise-patterns) |

### 快速设置

1. <strong>复刻此存储库</strong>: [![GitHub 复刻数](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. <strong>克隆它</strong>: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. <strong>获取帮助</strong>: [Azure Discord 社区](https://discord.com/invite/ByRwuEEgH4)

> **更愿意在本地克隆?**

> 此仓库包含 50 多种语言的翻译，这会显著增加下载大小。若要在克隆时不包含翻译，请使用稀疏检出：
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> 这样你就能获得完成课程所需的一切，同时大幅缩短下载时间。


## 课程概览

通过为循序渐进学习而设计的结构化章节，掌握 Azure Developer CLI (azd)。**特别关注与 Microsoft Foundry 集成的 AI 应用部署。**

### 为什么这门课程对现代开发人员至关重要

部署 AI 工作负载的开发人员通常需要以下方面的指导：
- 复杂的多服务 AI 架构
- 生产环境中的 AI 部署最佳实践  
- Azure AI 服务集成和配置
- AI 工作负载的成本优化
- 排查 AI 特有的部署问题

### 学习目标

完成本结构化课程后，你将能够：
- **掌握 AZD 基础知识**：核心概念、安装和配置
- **部署 AI 应用**：将 AZD 与 Microsoft Foundry 服务配合使用
- <strong>实施基础设施即代码</strong>：使用 Bicep 模板管理 Azure 资源
- <strong>排查部署问题</strong>：解决常见问题并调试故障
- <strong>针对生产环境进行优化</strong>：安全、扩展、监视和成本管理
- <strong>构建多代理解决方案</strong>：部署复杂的 AI 架构

## 开始之前：帐户、访问权限和前提条件

开始第 1 章之前，请确保已准备好以下事项。本指南后续的安装步骤假定这些基本事项已处理妥当。

- **Azure 订阅**：你可以使用现有的工作订阅或个人帐户，也可以创建一个[免费试用版](https://aka.ms/azurefreetrial)以开始使用。
- **创建 Azure 资源的权限**：对于大多数练习，你应至少拥有目标订阅或资源组的<strong>参与者</strong>访问权限。部分章节还可能假定你可以创建资源组、托管标识和 RBAC 分配。
- [**GitHub 帐户**](https://github.com)：这有助于派生存储库、跟踪自己的更改，以及在研讨会中使用 GitHub Codespaces。
- <strong>模板运行时先决条件</strong>：某些模板需要 Node.js、Python、Java 或 Docker 等本地工具。开始之前请运行设置验证程序，以便及早发现缺失的工具。
- <strong>基本的终端使用经验</strong>：你不必是专家，但应能够熟练运行诸如 `git clone`、`azd auth login` 和 `azd up` 这样的命令。

> **在企业订阅中工作？**
> 如果 Azure 环境由管理员管理，请提前确认你可以在计划使用的订阅或资源组中部署资源。如果不能，请在开始之前申请沙盒订阅或参与者访问权限。

> **刚接触 Azure？**
> 请从自己的 Azure 试用版或即用即付订阅开始，网址为 https://aka.ms/azurefreetrial，这样你就可以端到端完成练习，而不必等待租户级别的审批。

## 🗺️ 课程地图：按章节快速导航

每章都有专门的 README，其中包含学习目标、快速入门和练习：

| 章节 | 主题 | 课程 | 时长 | 难度 |
|---------|-------|---------|----------|------------|
| **[第 1 章：基础](docs/chapter-01-foundation/README.md)** | 入门 | [AZD 基础知识](docs/chapter-01-foundation/azd-basics.md) &#124; [安装](docs/chapter-01-foundation/installation.md) &#124; [第一个项目](docs/chapter-01-foundation/first-project.md) | 30-45 分钟 | ⭐ |
| **[第 2 章：AI 开发](docs/chapter-02-ai-development/README.md)** | AI 优先应用 | [Foundry 集成](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [AI 代理](docs/chapter-02-ai-development/agents.md) &#124; [模型部署](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [研讨会](docs/chapter-02-ai-development/ai-workshop-lab.md) | 1-2 小时 | ⭐⭐ |
| **[第 3 章：配置](docs/chapter-03-configuration/README.md)** | 身份验证与安全 | [配置](docs/chapter-03-configuration/configuration.md) &#124; [身份验证与安全](docs/chapter-03-configuration/authsecurity.md) | 45-60 分钟 | ⭐⭐ |
| **[第 4 章：基础设施](docs/chapter-04-infrastructure/README.md)** | IaC 与部署 | [部署指南](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [资源预配](docs/chapter-04-infrastructure/provisioning.md) | 1-1.5 小时 | ⭐⭐⭐ |
| **[第 5 章：多代理](docs/chapter-05-multi-agent/README.md)** | AI 代理解决方案 | [零售场景](examples/retail-scenario.md) &#124; [协调模式](docs/chapter-06-pre-deployment/coordination-patterns.md) | 2-3 小时 | ⭐⭐⭐⭐ |
| **[第 6 章：部署前准备](docs/chapter-06-pre-deployment/README.md)** | 规划与验证 | [预检](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [容量规划](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [SKU 选择](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [应用程序见解](docs/chapter-06-pre-deployment/application-insights.md) | 1 小时 | ⭐⭐ |
| **[第 7 章：故障排除](docs/chapter-07-troubleshooting/README.md)** | 调试与修复 | [常见问题](docs/chapter-07-troubleshooting/common-issues.md) &#124; [调试](docs/chapter-07-troubleshooting/debugging.md) &#124; [AI 问题](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | 1-1.5 小时 | ⭐⭐ |
| **[第 8 章：生产环境](docs/chapter-08-production/README.md)** | 企业模式 | [生产环境实践](docs/chapter-08-production/production-ai-practices.md) | 2-3 小时 | ⭐⭐⭐⭐ |
| **[🎓 研讨会](workshop/README.md)** | 动手实验 | [简介](workshop/docs/instructions/0-Introduction.md) &#124; [选择](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [验证](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [解构](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [配置](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [自定义](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [拆除](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [总结](workshop/docs/instructions/7-Wrap-up.md) | 3-4 小时 | ⭐⭐ |

<strong>课程总时长：</strong>约 10-14 小时 | <strong>技能进阶：</strong>初学者 → 可用于生产环境

---

## 📚 学习章节

<em>根据经验水平和目标选择学习路径</em>

### 🚀 第 1 章：基础与快速入门
<strong>先决条件</strong>：Azure 订阅、基本命令行知识  
<strong>时长</strong>：30-45 分钟  
<strong>难度</strong>：⭐

#### 你将学到什么
- 了解 Azure Developer CLI 基础知识
- 在你的平台上安装 AZD
- 成功部署你的第一个应用

#### 学习资源
- **🎯 从这里开始**：[什么是 Azure Developer CLI？](#-what-is-azure-developer-cli-azd)
- **📖 理论**：[AZD 基础知识](docs/chapter-01-foundation/azd-basics.md) - 核心概念和术语
- **⚙️ 设置**：[安装与设置](docs/chapter-01-foundation/installation.md) - 特定平台的指南
- **🛠️ 动手实践**：[你的第一个项目](docs/chapter-01-foundation/first-project.md) - 分步教程
- **📋 快速参考**：[命令速查表](resources/cheat-sheet.md)

#### 实践练习
```bash
# Quick installation check
azd version

# Deploy your first application
azd init --template todo-nodejs-mongo .
azd up
```

**💡 本章成果**：使用 AZD 成功将简单的 Web 应用部署到 Azure

**✅ 成功验证：**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd init --template todo-nodejs-mongo  # Initializes project
azd up                  # Deploys to Azure
azd show                # Displays running app URL
# Application opens in browser and works
azd down --force --purge  # Cleans up resources
```

**📊 投入时间：**30-45 分钟  
<strong>📈 完成后的技能水平：</strong>能够独立部署基本应用

---

### 🤖 第 2 章：AI 优先开发（推荐 AI 开发人员学习）
<strong>先决条件</strong>：已完成第 1 章  
<strong>时长</strong>：1-2 小时  
<strong>难度</strong>：⭐⭐

#### 你将学到什么
- Microsoft Foundry 与 AZD 的集成
- 部署 AI 驱动的应用
- 了解 AI 服务配置

#### 学习资源
- **🎯 从这里开始**：[Microsoft Foundry 集成](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 AI 代理**：[AI 代理指南](docs/chapter-02-ai-development/agents.md) - 使用 AZD 部署智能代理
- **📖 模式**：[AI 模型部署](docs/chapter-02-ai-development/ai-model-deployment.md) - 部署和管理 AI 模型
- **🛠️ 研讨会**：[AI 研讨会实验](docs/chapter-02-ai-development/ai-workshop-lab.md) - 让你的 AI 解决方案做好使用 AZD 的准备
- **🎥 交互式指南**：[研讨会材料](workshop/README.md) - 基于浏览器的学习，使用 MkDocs * DevContainer 环境
- **📋 模板**：[Microsoft Foundry 模板](#featured-microsoft-foundry-templates)
- **📝 示例**：[AZD 部署示例](examples/README.md)

#### 实践练习
```bash
# Deploy your first AI application
azd init --template azure-search-openai-demo .
azd up

# Try additional AI templates
azd init --template openai-chat-app-quickstart .
azd init --template agent-openai-python-prompty .
```

**💡 本章成果**：部署并配置具备 RAG 功能的 AI 驱动聊天应用

**✅ 成功验证：**
```bash
# After Chapter 2, you should be able to:
azd init --template azure-search-openai-demo .
azd up
# Test the AI chat interface
# Ask questions and get AI-powered responses with sources
# Verify search integration works
azd monitor  # Check Application Insights shows telemetry
azd down --force --purge
```

**📊 投入时间：**1-2 小时  
<strong>📈 完成后的技能水平：</strong>能够部署 AI 学习应用，并识别生产就绪所需的其他要求
<strong>💰 成本认知：</strong>了解每月 80-150 美元的开发成本和每月 300-3500 美元的生产环境成本

#### 💰 AI 部署的成本注意事项

**开发环境（估算每月 80-150 美元）：**
- Microsoft Foundry 模型（即用即付）：每月 0-50 美元（按令牌用量计算）
- AI Search（基本层）：每月 75 美元
- Container Apps（消耗型）：每月 0-20 美元
- 存储（标准）：每月 1-5 美元

**生产环境（估算每月 300-3,500 美元以上）：**
- Microsoft Foundry 模型（PTU，可确保稳定性能）：每月 3,000 美元以上，或在用量较大时采用即用即付
- AI Search（标准层）：每月 250 美元
- Container Apps（专用）：每月 50-100 美元
- Application Insights：每月 5-50 美元
- 存储（高级）：每月 10-50 美元

**💡 成本优化提示：**
- 查看模型推理定价和特定帐户的额度；Azure OpenAI 不提供通用的每月 50,000 个令牌免费额度
- 在不再需要资源时运行 `azd down` 删除资源；操作前请检查选定的环境
- 从基于消耗量的计费开始，仅在生产环境中升级到 PTU
- 使用 `azd provision --preview` 检查计划的基础设施，然后使用 Azure 定价计算器为生成的资源估算价格
- 启用自动缩放：只为实际用量付费

**成本监视：**
```bash
# Inspect planned resources (this does not calculate prices)
azd provision --preview

# Monitor actual costs in Azure Portal
az consumption budget list --resource-group <your-rg>
```

---

### ⚙️ 第 3 章：配置与身份验证
<strong>先决条件</strong>：已完成第 1 章  
<strong>时长</strong>：45-60 分钟  
<strong>难度</strong>：⭐⭐

#### 你将学到什么
- 环境配置和管理
- 身份验证和安全最佳实践
- 资源命名和组织

#### 学习资源
- **📖 配置**：[配置指南](docs/chapter-03-configuration/configuration.md) - 环境设置
- **🔐 安全**：[身份验证模式和托管标识](docs/chapter-03-configuration/authsecurity.md) - 身份验证模式
- **📝 示例**：[数据库应用示例](examples/database-app/README.md) - AZD 数据库示例

#### 实践练习
- 配置多个环境（开发、暂存、生产）
- 设置托管标识身份验证
- 实施特定于环境的配置

**💡 本章成果**：通过适当的身份验证和安全措施管理多个环境

---

### 🏗️ 第 4 章：基础设施即代码与部署
<strong>先决条件</strong>：已完成第 1-3 章  
<strong>时长</strong>：1-1.5 小时  
<strong>难度</strong>：⭐⭐⭐

#### 你将学到什么
- 高级部署模式
- 使用 Bicep 实现基础设施即代码
- 资源预配策略

#### 学习资源
- **📖 部署**：[部署指南](docs/chapter-04-infrastructure/deployment-guide.md) - 完整工作流
- **🏗️ 资源预配**：[预配资源](docs/chapter-04-infrastructure/provisioning.md) - Azure 资源管理
- **📝 示例**：[容器应用示例](../../examples/container-app) - 容器化部署

#### 实践练习
- 创建自定义 Bicep 模板
- 部署多服务应用
- 实施蓝绿部署策略

**💡 本章成果**：使用自定义基础设施模板部署复杂的多服务应用

---

### 🎯 第 5 章：多代理 AI 解决方案（高级）
<strong>先决条件</strong>：已完成第 1-2 章  
<strong>时长</strong>：2-3 小时  
<strong>难度</strong>：⭐⭐⭐⭐

#### 你将学到什么
- 多代理架构模式
- 代理编排与协调
- 可用于生产环境的 AI 部署

#### 学习资源
- **🤖 精选设计**: [零售多智能体解决方案](examples/retail-scenario.md) - 架构蓝图，并非完整应用程序
- **🛠️ ARM 模板**: [ARM 模板包](../../examples/retail-multiagent-arm-template) - 基础设施脚手架；请检查先决条件和缺失的应用程序组件
- **📖 架构**: [多智能体协调模式](docs/chapter-06-pre-deployment/coordination-patterns.md) - 模式

#### 实践练习
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 章节成果**: 了解多智能体设计，并确定基础设施脚手架之外所需的实现、验证和运维工作

---

### 🔍 第 6 章：部署前验证与规划
<strong>先决条件</strong>: 已完成第 4 章  
<strong>时长</strong>: 1 小时  
<strong>复杂度</strong>: ⭐⭐

#### 你将学到什么
- 容量规划和资源验证
- SKU 选择策略
- 部署前检查和自动化

#### 学习资源
- **📊 规划**: [容量规划](docs/chapter-06-pre-deployment/capacity-planning.md) - 资源验证
- **💰 选择**: [SKU 选择](docs/chapter-06-pre-deployment/sku-selection.md) - 高性价比的选择
- **✅ 验证**: [部署前检查](docs/chapter-06-pre-deployment/preflight-checks.md) - 自动化脚本

#### 实践练习
- 运行容量验证脚本
- 优化 SKU 选择以降低成本
- 实施自动化部署前检查

**💡 章节成果**: 在执行部署前验证并优化部署

---

### 🚨 第 7 章：故障排除与调试
<strong>先决条件</strong>: 已完成任一部署章节  
<strong>时长</strong>: 1-1.5 小时  
<strong>复杂度</strong>: ⭐⭐

#### 你将学到什么
- 系统化调试方法
- 常见问题及解决方案
- AI 专项故障排除

#### 学习资源
- **🔧 常见问题**: [常见问题](docs/chapter-07-troubleshooting/common-issues.md) - 常见问题解答和解决方案
- **🕵️ 调试**: [调试指南](docs/chapter-07-troubleshooting/debugging.md) - 分步策略
- **🤖 AI 问题**: [AI 专项故障排除](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - AI 服务问题

#### 实践练习
- 诊断部署失败
- 解决身份验证问题
- 调试 AI 服务连接

**💡 章节成果**: 独立诊断并解决常见部署问题

---

### 🏢 第 8 章：生产与企业级模式
<strong>先决条件</strong>: 已完成第 1-4 章  
<strong>时长</strong>: 2-3 小时  
<strong>复杂度</strong>: ⭐⭐⭐⭐

#### 你将学到什么
- 生产部署策略
- 企业级安全模式
- 监控和成本优化

#### 学习资源
- **🏭 生产**: [生产环境 AI 最佳实践](docs/chapter-08-production/production-ai-practices.md) - 企业级模式
- **📝 示例**: [微服务示例](../../examples/microservices) - 复杂架构
- **📊 监控**: [Application Insights 集成](docs/chapter-06-pre-deployment/application-insights.md) - 监控

#### 实践练习
- 实施企业级安全模式
- 设置全面的监控
- 通过适当的治理部署到生产环境

**💡 章节成果**: 部署具备完整生产能力、可用于企业的应用程序

---

## 🎓 Workshop 概览：动手学习体验

> **⚠️ Workshop 状态：正在积极开发**  
> Workshop 材料目前正在开发和完善中。核心模块已可使用，但部分高级章节尚未完成。我们正在积极完善所有内容。[跟踪进度 →](workshop/README.md)

### 互动式 Workshop 材料
<strong>通过基于浏览器的工具和引导练习开展全面的动手学习</strong>

我们的 Workshop 材料提供结构化的互动学习体验，与上面的章节式课程相辅相成。Workshop 既适用于自主学习，也适用于讲师指导的课程。

#### 🛠️ Workshop 特性
- <strong>基于浏览器的界面</strong>: 完整的 MkDocs 驱动 Workshop，支持搜索、复制和主题功能
- **GitHub Codespaces 集成**: 一键设置开发环境
- <strong>结构化学习路径</strong>: 8 个模块的引导练习（总计 3-4 小时）
- <strong>渐进式方法</strong>: 简介 → 选择 → 验证 → 解构 → 配置 → 自定义 → 拆除 → 总结
- **互动式 DevContainer 环境**: 预配置的工具和依赖项

#### 📚 Workshop 模块结构
Workshop 采用 **8 个模块的渐进式方法**，带你从探索入门，逐步掌握部署：

| 模块 | 主题 | 学习内容 | 时长 |
|--------|-------|----------------|----------|
| **0. 简介** | Workshop 概览 | 了解学习目标、先决条件和 Workshop 结构 | 15 分钟 |
| **1. 选择** | 模板探索 | 浏览 AZD 模板，并为你的场景选择合适的 AI 模板 | 20 分钟 |
| **2. 验证** | 部署与验证 | 使用 `azd up` 部署模板，并验证基础设施是否正常运行 | 30 分钟 |
| **3. 解构** | 了解结构 | 使用 GitHub Copilot 探索模板架构、Bicep 文件和代码组织 | 30 分钟 |
| **4. 配置** | 深入了解 azure.yaml | 掌握 `azure.yaml` 配置、生命周期挂钩和环境变量 | 30 分钟 |
| **5. 自定义** | 按需定制 | 启用 AI Search、跟踪和评估，并根据你的场景进行自定义 | 45 分钟 |
| **6. 拆除** | 清理 | 使用 `azd down --purge` 安全地取消预配资源 | 15 分钟 |
| **7. 总结** | 后续步骤 | 回顾已完成的内容和关键概念，并继续你的学习之旅 | 15 分钟 |

**Workshop 流程：**
```
Introduction → Selection → Validation → Deconstruction → Configuration → Customization → Teardown → Wrap-up
     ↓            ↓           ↓              ↓               ↓              ↓            ↓           ↓
  Overview    Find the     Deploy &      Explore        Master         Customize     Clean up    Review &
             right        verify        code &        azure.yaml      for your      resources   next steps
             template                   structure                     scenario
```

#### 🚀 开始 Workshop
```bash
# Option 1: GitHub Codespaces (Recommended)
# Click "Code" → "Create codespace on main" in the repository

# Option 2: Local Development
git clone https://github.com/microsoft/azd-for-beginners.git
cd azd-for-beginners/workshop
# Follow the setup instructions in workshop/README.md
```

#### 🎯 Workshop 学习成果
完成 Workshop 后，参与者将能够：
- **部署生产级 AI 应用程序**: 将 AZD 与 Microsoft Foundry 服务搭配使用
- <strong>掌握多智能体架构</strong>: 实施协调式 AI 智能体解决方案
- <strong>实施安全最佳实践</strong>: 配置身份验证和访问控制
- <strong>优化以适应规模扩展</strong>: 设计经济高效、性能出色的部署
- <strong>排查部署问题</strong>: 独立解决常见问题

#### 📖 Workshop 资源
- **🎥 互动指南**: [Workshop 材料](workshop/README.md) - 基于浏览器的学习环境
- **📋 按模块划分的说明**:
  - [0. 简介](workshop/docs/instructions/0-Introduction.md) - Workshop 概览和目标
  - [1. 选择](workshop/docs/instructions/1-Select-AI-Template.md) - 查找并选择 AI 模板
  - [2. 验证](workshop/docs/instructions/2-Validate-AI-Template.md) - 部署并验证模板
  - [3. 解构](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - 探索模板架构
  - [4. 配置](workshop/docs/instructions/4-Configure-AI-Template.md) - 掌握 azure.yaml
  - [5. 自定义](workshop/docs/instructions/5-Customize-AI-Template.md) - 根据你的场景进行自定义
  - [6. 拆除](workshop/docs/instructions/6-Teardown-Infrastructure.md) - 清理资源
  - [7. 总结](workshop/docs/instructions/7-Wrap-up.md) - 回顾和后续步骤
- **🛠️ AI Workshop 实验室**: [AI Workshop 实验室](docs/chapter-02-ai-development/ai-workshop-lab.md) - 聚焦 AI 的练习
- **💡 快速入门**: [Workshop 设置指南](workshop/README.md#browser-based-guide) - 环境配置

<strong>非常适合</strong>: 企业培训、大学课程、自主学习和开发者训练营。

---

## 📖 深入了解：AZD 功能

除了基础功能，AZD 还为生产部署提供强大的特性：

- <strong>基于模板的部署</strong> - 使用预构建模板实现常见应用程序模式
- <strong>基础设施即代码</strong> - 使用 Bicep 或 Terraform 管理 Azure 资源  
- <strong>集成工作流</strong> - 无缝预配、部署和监控应用程序
- <strong>对开发者友好</strong> - 优化开发者生产力和体验

### **AZD + Microsoft Foundry：AI 部署的理想选择**

**为什么 AI 解决方案要使用 AZD？** AZD 能应对 AI 开发者面临的主要挑战：

- **适用于 AI 的模板** - 为 Microsoft Foundry Models、Azure AI Services 和 ML 工作负载预先配置的模板
- **安全的 AI 部署** - 为 AI 服务、API 密钥和模型终结点内置的安全模式  
- **生产级 AI 模式** - 可扩展且经济高效的 AI 应用程序部署最佳实践
- **端到端 AI 工作流** - 从模型开发到生产部署，并提供适当的监控
- <strong>成本优化</strong> - 针对 AI 工作负载的智能资源分配和扩展策略
- **Microsoft Foundry 集成** - 无缝连接到 Microsoft Foundry 模型目录和终结点

---

## 🎯 模板与示例库

### 精选：Microsoft Foundry 模板
**如果你要部署 AI 应用程序，请从这里开始！**

> **注意：** 这些模板展示了各种 AI 模式。其中一些来自外部 Azure Samples，另一些是本地实现。

| 模板 | 章节 | 复杂度 | 服务 | 类型 |
|----------|---------|------------|----------|------|
| [**开始使用 AI 聊天**](https://github.com/Azure-Samples/get-started-with-ai-chat) | 第 2 章 | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | 外部 |
| [**开始使用 AI 智能体**](https://github.com/Azure-Samples/get-started-with-ai-agents) | 第 2 章 | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| 外部 |
| [**Azure Search + OpenAI 演示**](https://github.com/Azure-Samples/azure-search-openai-demo) | 第 2 章 | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps（默认）+ Storage | 外部 |
| [**OpenAI 聊天应用快速入门**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | 第 2 章 | ⭐ | AzureOpenAI + Container Apps + Application Insights | 外部 |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | 第 5 章 | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | 外部 |
| [**Contoso 聊天 RAG**](https://github.com/Azure-Samples/contoso-chat) | 第 8 章 | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | 外部 |
| [<strong>零售多智能体解决方案</strong>](examples/retail-scenario.md) | 第 5 章 | ⭐⭐⭐⭐ | 提议的架构和基础设施脚手架；需要实现应用程序 | <strong>本地蓝图</strong> |

### 精选：完整学习场景
<strong>与学习章节对应的生产就绪型应用程序模板</strong>

| 模板 | 学习章节 | 复杂度 | 主要学习内容 |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | 第 2 章 | ⭐ | 基本 AI 部署模式 |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | 第 2 章 | ⭐⭐ | 使用 Azure AI Search 实现 RAG |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | 第 2 章 | ⭐⭐ | 基于智能体的聊天和特定于示例的评估测试 |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | 第 5 章 | ⭐⭐⭐ | 智能体框架和函数调用 |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | 第 8 章 | ⭐⭐⭐ | 企业级 AI 编排 |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | 第 5 章 | ⭐⭐⭐⭐ | 由 Customer 和 Inventory 智能体组成的多智能体架构 |

### 按示例类型学习

> **📌 本地与外部示例：**  
> <strong>本地示例</strong>（在此存储库中）= 查看示例的 README，了解实现状态和先决条件
> <strong>外部示例</strong>（Azure Samples）= 从链接的存储库克隆

#### 本地示例（可直接使用）
- [<strong>零售多智能体解决方案</strong>](examples/retail-scenario.md) - 带有 ARM 基础设施脚手架的架构蓝图
  - 提议的 Customer 和 Inventory 智能体角色
  - 必须实现并验证监控、评估和应用程序代码
  - 仅预配资源并不能生成可运行的零售应用程序

#### 本地示例 - 容器应用程序（第 2-5 章）
**此存储库中的全面容器部署示例：**
- [<strong>容器应用示例</strong>](examples/container-app/README.md) - 容器化部署完整指南
  - [简单 Flask API](../../examples/container-app/simple-flask-api) - 支持缩放至零的基本 REST API
  - [微服务架构](../../examples/container-app/microservices) - 双服务学习示例；生产级加固需要额外工作
  - 快速入门、生产级和高级部署模式
  - 监控、安全和成本优化指南

#### 外部示例 - 简单应用程序（第 1-2 章）
**克隆这些 Azure Samples 存储库以开始使用：**
- [简单 Web 应用 - Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - 基本部署模式
- [静态网站 - React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - 静态内容部署
- [容器应用 - Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - REST API 部署

#### 外部示例 - 数据库集成 (第 3-4 章)  
- [数据库应用 - C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - 数据库连接模式
- [函数 + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - 无服务器数据工作流

#### 外部示例 - 高级模式 (第 4-8 章)
- [Java 微服务](https://github.com/Azure-Samples/java-microservices-aca-lab) - 多服务架构
- [容器应用作业](https://github.com/Azure-Samples/container-apps-jobs) - 后台处理  
- [企业级 ML 管道](https://github.com/Azure/mlops-v2) - MLOps 参考模式；不能直接用作 AZD 模板

### 外部模板集合
- [**官方 AZD 模板库**](https://azure.github.io/awesome-azd/) - 精选的官方和社区模板集合
- [**Azure Developer CLI 模板**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) - Microsoft Learn 模板文档
- [<strong>示例目录</strong>](examples/README.md) - 本地学习示例，附有详细说明

---

## 📚 学习资源与参考资料

### 快速参考
- [<strong>命令速查表</strong>](resources/cheat-sheet.md) - 按章节整理的基本 azd 命令
- [<strong>术语表</strong>](resources/glossary.md) - Azure 和 azd 术语  
- [<strong>常见问题</strong>](resources/faq.md) - 按学习章节整理的常见问题
- [<strong>学习指南</strong>](resources/study-guide.md) - 全面的练习题

### 动手实践研讨会
- [**AI 研讨会实验室**](docs/chapter-02-ai-development/ai-workshop-lab.md) - 让你的 AI 解决方案支持 AZD 部署 (2-3 小时)
- [<strong>互动式研讨会</strong>](workshop/README.md) - 使用 MkDocs 和 GitHub Codespaces 完成 8 个引导式练习模块
  - 流程：简介 → 选择 → 验证 → 解构 → 配置 → 自定义 → 拆除 → 总结

### 外部学习资源
- [Azure Developer CLI 文档](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure 架构中心](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure 定价计算器](https://azure.microsoft.com/pricing/calculator/)
- [Azure 状态](https://status.azure.com/)

### 适用于编辑器的 AI 代理技能
- [**skills.sh 上的 Microsoft Azure 技能**](https://skills.sh/microsoft/github-copilot-for-azure) - 37 项开放的代理技能，涵盖 Azure AI、Foundry、部署、诊断、成本优化等。可将其安装到 GitHub Copilot、Cursor、Claude Code 或任何受支持的代理中：
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 快速故障排除指南

**初学者常见问题及其即时解决方案:**

<details>
<summary><strong>❌ “azd: command not found”</strong></summary>

```bash
# Install AZD first
# Windows (PowerShell):
winget install microsoft.azd

# macOS:
brew tap azure/azd && brew install azd

# Linux:
curl -fsSL https://aka.ms/install-azd.sh | bash

# Verify installation
azd version
```
</details>

<details>
<summary><strong>❌ “No subscription found”或“Subscription not set”</strong></summary>

```bash
# List available subscriptions
az account list --output table

# Set default subscription
az account set --subscription "<subscription-id-or-name>"

# Set for AZD environment
azd env set AZURE_SUBSCRIPTION_ID "<subscription-id>"

# Verify
az account show
```
</details>

<details>
<summary><strong>❌ “InsufficientQuota”或“Quota exceeded”</strong></summary>

```bash
# Try different Azure region
azd env set AZURE_LOCATION "westus2"
azd up

# Or use smaller SKUs in development
# Edit infra/main.parameters.json:
{
  "sku": "B1"  // Instead of "P1V2"
}
```
</details>

<details>
<summary><strong>❌ “azd up”执行到一半失败</strong></summary>

```bash
# Option 1: Inspect the error and retry after correcting its cause
azd show
azd up --debug

# Option 2: Just fix infrastructure
azd provision

# Option 3: Check detailed status
azd show

# Option 4: Check logs in Azure Monitor
azd monitor --logs
```
</details>

<details>
<summary><strong>❌ “Authentication failed”或“Token expired”</strong></summary>

```bash
# Re-authenticate for AZD
azd auth logout
azd auth login

# Optional: refresh Azure CLI too if you are running az commands
az logout
az login

# Verify authentication
az account show
```
</details>

<details>
<summary><strong>❌ “Resource already exists”或命名冲突</strong></summary>

```bash
# Inspect the conflicting resource before changing or deleting anything.
# For an isolated new deployment, create a separate environment:
azd env new dev-v2
azd up
```
</details>

<details>
<summary><strong>❌ 模板部署耗时过长</strong></summary>

**正常等待时间:**
- 简单 Web 应用：5-10 分钟
- 带数据库的应用：10-15 分钟
- AI 应用：15-25 分钟 (OpenAI 资源预配速度较慢)

```bash
# Check progress
azd show

# If stuck >30 minutes, check Azure Portal:
azd monitor --overview
# Look for failed deployments
```
</details>

<details>
<summary><strong>❌ “Permission denied”或“Forbidden”</strong></summary>

```bash
# Check your Azure role
az role assignment list --assignee $(az account show --query user.name -o tsv)

# You need at least "Contributor" role
# Ask your Azure admin to grant:
# - Contributor (for resources)
# - User Access Administrator (for role assignments)
```
</details>

<details>
<summary><strong>❌ 找不到已部署应用的 URL</strong></summary>

```bash
# Show all service endpoints
azd show

# Or open Azure Portal
azd monitor

# Check specific service
azd env get-values
# Look for *_URL variables
```
</details>

### 📚 完整故障排除资源

- **常见问题指南:** [详细解决方案](docs/chapter-07-troubleshooting/common-issues.md)
- **AI 专属问题:** [AI 故障排除](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **调试指南:** [分步调试](docs/chapter-07-troubleshooting/debugging.md)
- **获取帮助:** [Azure Discord](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 课程完成与认证

### 进度跟踪
跟踪你在各章节中的学习进度：

- [ ] **第 1 章**: 基础知识与快速入门 ✅
- [ ] **第 2 章**: AI 优先开发 ✅  
- [ ] **第 3 章**: 配置与身份验证 ✅
- [ ] **第 4 章**: 基础设施即代码与部署 ✅
- [ ] **第 5 章**: 多代理 AI 解决方案 ✅
- [ ] **第 6 章**: 部署前验证与规划 ✅
- [ ] **第 7 章**: 故障排除与调试 ✅
- [ ] **第 8 章**: 生产与企业级模式 ✅

### 学习效果验证
完成每一章后，请通过以下方式验证你的知识：
1. <strong>实践练习</strong>: 完成本章的动手部署
2. <strong>知识检查</strong>: 查看本章的常见问题部分
3. <strong>社区讨论</strong>: 在 Azure Discord 分享你的经验
4. <strong>下一章</strong>: 进入下一个难度级别

### 完成课程的收获
完成所有章节后，你将获得：
- <strong>生产实践经验</strong>: 已将真实 AI 应用部署到 Azure
- <strong>专业技能</strong>: 具备可用于企业的部署能力  
- <strong>社区认可</strong>: 成为 Azure 开发者社区的活跃成员
- <strong>职业发展</strong>: 市场紧缺的 AZD 和 AI 部署专业技能

---

## 🤝 社区与支持

### 获取帮助与支持
- <strong>技术问题</strong>: [报告错误并请求新功能](https://github.com/microsoft/azd-for-beginners/issues)
- <strong>学习问题</strong>: [Microsoft Azure Discord 社区](https://discord.gg/microsoft-azure) 和 [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **AI 专属帮助**: 加入 [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- <strong>文档</strong>: [Azure Developer CLI 官方文档](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### Microsoft Foundry Discord 社区分享

**社区讨论的主题:**
- 多服务部署、凭据管理和生产就绪情况
- AI 专属模板、故障排除指南和最佳实践

**加入我们的社区，你可以:**
- 分享 AZD + AI 经验并获取帮助
- 抢先体验新的 AI 模板
- 为 AI 部署最佳实践做出贡献
- 影响未来 AI + AZD 功能的开发

### 为课程做出贡献
欢迎大家为课程做出贡献! 详情请参阅我们的 [贡献指南](CONTRIBUTING.md) 内容包括：
- <strong>改进内容</strong>: 完善现有章节和示例
- <strong>新增示例</strong>: 添加真实场景和模板  
- <strong>翻译</strong>: 协助维护多语言支持
- <strong>错误报告</strong>: 提高准确性和清晰度
- <strong>社区规范</strong>: 遵守我们包容性的社区准则

---

## 📄 课程信息

### 许可证
本项目采用 MIT 许可证 - 详情请参阅 [LICENSE](../../LICENSE) 文件。

### 相关 Microsoft 学习资源

我们的团队还制作了其他全面的学习课程：

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j 初学者课程](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js 初学者课程](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain 初学者课程](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / 代理
[![AZD 初学者课程](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI 初学者课程](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP 初学者课程](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI 代理初学者课程](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### 生成式 AI 系列
[![生成式 AI 初学者课程](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![生成式 AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![生成式 AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![生成式 AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### 核心学习课程
[![机器学习初学者课程](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![数据科学初学者课程](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI 初学者课程](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![网络安全初学者课程](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Web 开发初学者课程](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![物联网初学者课程](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![XR 开发初学者课程](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot 系列
[![Copilot AI 结对编程课程](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot for C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot 探索之旅](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ 课程导航

**🚀 准备好开始学习了吗?**

<strong>初学者</strong>: 从这里开始 [第 1 章：基础知识与快速入门](#-chapter-1-foundation--quick-start)  
**AI 开发者**: 跳转到 [第 2 章：AI 优先开发](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
<strong>有经验的开发者</strong>: 从这里开始 [第 3 章：配置与身份验证](#️-chapter-3-configuration--authentication)

<strong>后续步骤</strong>: [开始第 1 章 - AZD 基础知识](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->