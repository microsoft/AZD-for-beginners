# AZD 初学者指南：结构化学习之旅

![AZD 初学者指南](../../translated_images/zh-CN/azdbeginners.5527441dd9f74068.webp) 

[![GitHub 关注者](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![GitHub 分支](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![GitHub 星标](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![Azure Discord](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### 自动翻译 (始终保持最新)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[阿拉伯语](../ar/README.md) | [孟加拉语](../bn/README.md) | [保加利亚语](../bg/README.md) | [缅甸语 (缅甸)](../my/README.md) | [中文 (简体)](./README.md) | [中文 (繁体，香港)](../zh-HK/README.md) | [中文 (繁体，澳门)](../zh-MO/README.md) | [中文 (繁体，台湾)](../zh-TW/README.md) | [克罗地亚语](../hr/README.md) | [捷克语](../cs/README.md) | [丹麦语](../da/README.md) | [荷兰语](../nl/README.md) | [爱沙尼亚语](../et/README.md) | [芬兰语](../fi/README.md) | [法语](../fr/README.md) | [德语](../de/README.md) | [希腊语](../el/README.md) | [希伯来语](../he/README.md) | [印地语](../hi/README.md) | [匈牙利语](../hu/README.md) | [印度尼西亚语](../id/README.md) | [意大利语](../it/README.md) | [日语](../ja/README.md) | [卡纳达语](../kn/README.md) | [高棉语](../km/README.md) | [韩语](../ko/README.md) | [立陶宛语](../lt/README.md) | [马来语](../ms/README.md) | [马拉雅拉姆语](../ml/README.md) | [马拉地语](../mr/README.md) | [尼泊尔语](../ne/README.md) | [尼日利亚皮钦语](../pcm/README.md) | [挪威语](../no/README.md) | [波斯语 (波斯语)](../fa/README.md) | [波兰语](../pl/README.md) | [葡萄牙语 (巴西)](../pt-BR/README.md) | [葡萄牙语 (葡萄牙)](../pt-PT/README.md) | [旁遮普语 (古尔穆基文)](../pa/README.md) | [罗马尼亚语](../ro/README.md) | [俄语](../ru/README.md) | [塞尔维亚语 (西里尔字母)](../sr/README.md) | [斯洛伐克语](../sk/README.md) | [斯洛文尼亚语](../sl/README.md) | [西班牙语](../es/README.md) | [斯瓦希里语](../sw/README.md) | [瑞典语](../sv/README.md) | [他加禄语 (菲律宾语)](../tl/README.md) | [泰米尔语](../ta/README.md) | [泰卢固语](../te/README.md) | [泰语](../th/README.md) | [土耳其语](../tr/README.md) | [乌克兰语](../uk/README.md) | [乌尔都语](../ur/README.md) | [越南语](../vi/README.md)

> **想要克隆到本地？?**
>
> 此存储库包含 50 多种语言的翻译，这会显著增加下载大小。若要在克隆时排除翻译，请使用稀疏检出：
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
> 这样就能获取完成课程所需的一切，同时大幅加快下载速度。
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 azd 最新动态

> **示例验证基线 (2026-12-10):** 最新的稳定核心版本是
> [azd 1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
> 此版本更改了环境替换方式，以保留引号、反斜杠
> 以及 Bicep 中的换行符/Terraform 参数。现有管道应重新运行
> `azd pipeline config` 并检查生成的更改。新的
> `azd infra generate` 扩展提供程序支持仍处于 <strong>预览阶段</strong>.
> 请查看 [示例验证记录](examples/VALIDATION.md) ，了解实际
> 检查过的内容；发布审查并不能证明云部署成功。

### 十二月示例检查结果对学习的意义

从 [四个本地应用程序示例](examples/README.md)开始，这些示例有
带日期的 Azure 验证证据。零售库存和嵌入调用
也通过了检查，但完整的多区域零售部署仍受阻；
其中的容器只是占位符，并非可运行的多智能体应用程序。

完整的 Bookworm [开发容器映像](docs/chapter-01-foundation/dev-containers.md)
可以成功构建。在验证网络上，默认的创建后步骤遇到了公共 PyPI TLS 故障；
显式指定经过证书验证的镜像后，设置顺利完成。在十个固定版本的
外部存储库中，20 项组件构建测试里有 11 项/检查已完成，另有 9 项
仍受阻。这些结果并不能证明外部 Azure 部署已通过验证。
请使用 [学习指南](resources/study-guide.md) 规划练习路径，并使用
[验证记录](examples/VALIDATION.md) 查看确切的证据和限制。

> 📌 **Foundry 正式发布更新 (2026-11-09):** 此 **`microsoft.foundry` 1.0 捆绑包现已正式发布**, ，相关公告发布于 [2026 年 11 月 5 日](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)。请使用 **`azd >= 1.37.0`** 并安装该捆绑包 `azd ext install microsoft.foundry`。按照 [托管代理演练](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) 完成设置、本地测试和部署。本次更新基于已发布的指导，而非实时 Azure 部署；捆绑包正式发布并不意味着所有可选功能、扩展或 SDK 都已正式发布。

Azure Developer CLI 通过受支持的主机、模板和扩展支持多种应用程序类型，包括 Web 应用、API 和 AI 代理。

这对你意味着：

- **用于 Foundry 开发的正式版捆绑包.** `microsoft.foundry` 会安装七个核心扩展，包括代理、项目和 Agent Inspector。代理代码和部署设置会一起保存在 `azure.yaml`.
- **先在本地测试，再部署代码.** 使用 `azd ai agent init --deploy-mode code`, `azd provision`、 `azd ai agent run` 检查本地请求和响应。然后使用 `azd deploy` 在 Foundry 中进行远程构建，无需在本地构建容器。
- **单独衡量质量.** 安装 **`azure.ai.evaluations`** 以使用 `azd ai eval generate`, `init`和 `run start`；它不包含在该捆绑包中。将经过审核的数据集和评分标准与代码放在一起。旧项目应遵循 [评估与优化迁移指南](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **在 CI 中重复使用配置/和 CD.** 在成功完成 `azd up`后，使用 `azd pipeline config`配置管道。在运行程序上安装该捆绑包，并保留生成的身份验证和环境设置。
- **日常基础操作更加顺畅.** 近期版本使 `azd init` 具备幂等性 (，可以安全地重复运行)；还会自动 `azd auth login` 清除过期令牌，并添加了友好的 `azd tool` 首次运行设置提示。
- **核心工作流没有改变.** 无论你部署的是待办事项应用、微服务还是多智能体 AI 解决方案，使用的命令都相同。

> **Aspire 用户须知:** Microsoft 现在将该产品简称为 **Aspire** (，以前称为“.NET Aspire”)。azd 对 Aspire 的支持没有变化——只是更新了名称。

如果你以前用过 azd，AI 支持是自然的扩展，而不是独立工具或高级学习路径。如果你是从头开始学习，就会掌握一个适用于所有场景的工作流。

---

## 🚀 什么是 Azure Developer CLI (azd)?

**Azure Developer CLI (azd)** 是一款面向开发者的命令行工具，可让你轻松将应用程序部署到 Azure。你无需手动创建并连接数十个 Azure 资源，只需一个命令即可部署整个应用程序。

### 的神奇之处 `azd up`

```bash
# This single command does everything:
# ✅ Creates all Azure resources  
# ✅ Configures networking and security
# ✅ Builds your application code
# ✅ Deploys to Azure
# ✅ Gives you a working URL
azd up
```

模板提供应用程序和基础结构配置。要成功部署，仍需具备受支持的服务/和模型、足够的配额与权限、正确的输入，以及对已部署应用程序进行验证。 `azd up` 并不会自动让模板变得安全、合规或适用于生产环境。

---

## ❓ Azure Developer CLI 与 Azure CLI：有什么区别？

这是初学者最常提出的问题。简单来说：

| 功能 | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| <strong>用途</strong> | 管理单个 Azure 资源 | 部署完整应用程序 |
| <strong>思维方式</strong> | 以基础结构为中心 | 以应用程序为中心 |
| <strong>示例</strong> | `az webapp create --name myapp...` | `azd up` |
| <strong>学习曲线</strong> | 必须了解 Azure 服务 | 只需了解你的应用 |
| <strong>最适合</strong> | DevOps、基础结构 | 开发人员、原型开发 |

### 简单类比

- **Azure CLI** 就像拥有建造房屋所需的所有工具——锤子、锯子、钉子。你可以建造任何东西，但需要懂得建筑。
- **Azure Developer CLI** 就像雇用了承包商——你描述想要什么，他们负责建造。

### 何时使用哪种工具

| 场景 | 使用此工具 |
|----------|----------|
| “我想快速部署 Web 应用” | `azd up` |
| “我只需要创建一个存储帐户” | `az storage account create` |
| “我正在构建完整的 AI 应用程序” | `azd init --template azure-search-openai-demo` |
| “我需要调试特定的 Azure 资源” | `az resource show` |
| “我想部署到已配置的生产环境” | 之前，请检查配置、访问权限、成本和运维门槛 `azd up --environment production` |

### 它们可以协同工作!

AZD 和 Azure CLI 使用独立的身份验证和配置。AZD 使用 `azd auth login` ，而在钩子或诊断命令明确需要 Azure CLI 时使用 `az login` 。两者可以一起使用：
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 在 Awesome AZD 中查找模板

不要从头开始! **Awesome AZD** 是社区整理的可直接部署模板集合：

| 资源 | 说明 |
|----------|-------------|
| 🔗 [**Awesome AZD 模板库**](https://azure.github.io/awesome-azd/) | 浏览 200 多个模板，一键部署 |
| 🔗 [<strong>提交模板</strong>](https://github.com/Azure/awesome-azd/issues) | 向社区贡献你自己的模板 |
| 🔗 [**GitHub 存储库**](https://github.com/Azure/awesome-azd) | 为项目点星并浏览源代码 |

### Awesome AZD 中的热门 AI 模板

在各自的空目录中选择一个模板；以下命令是不同的选项。末尾的 `.` 用于初始化该目录。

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

开始之前，请确保你的计算机已准备好运行想要部署的模板：

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

如果任何必需检查未通过，请先解决问题，然后再继续快速入门。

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

### 第 3 步：部署你的第一个应用

```bash
# From a checkout of this repository; Docker must be running
cd examples/container-app/simple-flask-api

# Review and create the sample's resources
azd up

# Verify the deployed application
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

预期结果：HTTP 200，且包含 `"status": "healthy"`。部署完成消息
本身并不能证明应用正常运行。较旧的 `todo-nodejs-mongo`
模板已归档；此快速入门请使用维护中的本地示例。

### 清理 (别忘了!)

```bash
# Review the resources before confirming their removal
azd down
```

请从所选示例目录运行清理，并在确认前仔细检查确切的环境
和资源组。在 Azure 中验证资源是否已删除；提交
删除请求并不代表删除已完成。重复使用的 Foundry 资源和零售 ARM
部署需要单独进行 [清理检查](examples/README.md#cleanup).
请勿将凭据、私人帐户/资源标识符和环境转储
提交到代码提交、问题或拉取请求中。

---

## 📚 如何使用本课程

本课程旨在帮助你 <strong>循序渐进地学习</strong> ——从你熟悉的内容开始，逐步深入：

| 你的经验 | 从这里开始 |
|-----------------|------------|
| **刚接触 Azure** | [第 1 章：基础](#-chapter-1-foundation--quick-start) |
| **了解 Azure，但刚接触 AZD** | [第 1 章：基础](#-chapter-1-foundation--quick-start) |
| **想要部署 AI 应用** | [第 2 章：AI 优先开发](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| <strong>想要动手实践</strong> | [🎓 互动式研讨会](workshop/README.md) — 3–4 小时的指导式实验 |
| <strong>需要生产环境模式</strong> | [第 8 章：生产与企业](#-chapter-8-production--enterprise-patterns) |

### 快速设置

1. <strong>派生此存储库</strong>: [![GitHub 派生存储库](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. <strong>克隆存储库</strong>: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. <strong>获取帮助</strong>: [Azure Discord 社区](https://discord.com/invite/ByRwuEEgH4)

> **更喜欢在本地克隆？?**

> 此存储库包含 50 多种语言的翻译文件，会显著增加下载大小。若要在克隆时排除翻译文件，请使用稀疏检出：
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> 这样即可获得完成课程所需的全部内容，同时大幅加快下载速度。


## 课程概览

掌握 Azure Developer CLI (azd) 通过循序渐进的章节来学习。 **特别关注通过 Microsoft Foundry 集成部署 AI 应用.**

### 本课程对现代开发人员至关重要的原因

部署 AI 工作负载的开发人员通常需要以下方面的指导：
- 复杂的多服务 AI 架构
- AI 生产环境部署最佳实践  
- Azure AI 服务集成与配置
- 优化 AI 工作负载成本
- 排查 AI 专属部署问题

### 学习目标

完成这门结构化课程后，你将能够：
- **掌握 AZD 基础知识**: 核心概念、安装和配置
- **部署 AI 应用**: 将 AZD 与 Microsoft Foundry 服务配合使用
- <strong>实施基础设施即代码</strong>: 使用 Bicep 模板管理 Azure 资源
- <strong>排查部署问题</strong>: 解决常见问题并调试故障
- <strong>针对生产环境进行优化</strong>: 安全性、扩展、监视和成本管理
- <strong>构建多智能体解决方案</strong>: 部署复杂的 AI 架构

## 开始之前：帐户、访问权限和前提条件

开始第 1 章之前，请确保已准备好以下内容。本指南后续的安装步骤假设你已完成这些基本准备。

- **Azure 订阅**: 你可以使用现有的工作订阅或个人帐户，也可以创建 [免费试用](https://aka.ms/azurefreetrial) 以开始使用。
- **创建 Azure 资源的权限**: 对于大多数练习，你至少需要对目标订阅或资源组具有 <strong>参与者</strong> 访问权限。有些章节还假设你能够创建资源组、托管标识和 RBAC 分配。
- [**GitHub 帐户**](https://github.com)：这有助于派生存储库、跟踪自己的更改，并在研讨会中使用 GitHub Codespaces。
- <strong>模板运行时先决条件</strong>: 有些模板需要 Node.js、Python、Java 或 Docker 等本地工具。请在开始前运行设置验证器，以便尽早发现缺少的工具。
- <strong>基本的终端使用经验</strong>: 你不必是专家，但应熟悉运行如下命令： `git clone`, `azd auth login`以及 `azd up`.

> **在企业订阅中工作?**
> 如果 Azure 环境由管理员管理，请提前确认你可以在计划使用的订阅或资源组中部署资源。如果不能，请在开始前申请沙盒订阅或参与者访问权限。

> **刚接触 Azure？?**
> 请从个人 Azure 试用版或即用即付订阅开始，访问 https://aka.ms/azurefreetrial 这样你就可以从头到尾完成练习，无需等待租户级别的审批。

## 🗺️ 课程地图：按章节快速导航

每章都设有专门的 README，其中包含学习目标、快速入门和练习：

| 章节 | 主题 | 课程内容 | 时长 | 难度 |
|---------|-------|---------|----------|------------|
| **[第 1 章：基础](docs/chapter-01-foundation/README.md)** | 入门 | [AZD 基础](docs/chapter-01-foundation/azd-basics.md) &#124; [安装](docs/chapter-01-foundation/installation.md) &#124; [第一个项目](docs/chapter-01-foundation/first-project.md) | 30–45 分钟 | ⭐ |
| **[第 2 章：AI 开发](docs/chapter-02-ai-development/README.md)** | AI 优先应用 | [Foundry 集成](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [AI 智能体](docs/chapter-02-ai-development/agents.md) &#124; [模型部署](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [研讨会](docs/chapter-02-ai-development/ai-workshop-lab.md) | 1–2 小时 | ⭐⭐ |
| **[第 3 章：配置](docs/chapter-03-configuration/README.md)** | 身份验证与安全 | [配置](docs/chapter-03-configuration/configuration.md) &#124; [身份验证与安全](docs/chapter-03-configuration/authsecurity.md) | 45–60 分钟 | ⭐⭐ |
| **[第 4 章：基础设施](docs/chapter-04-infrastructure/README.md)** | IaC 与部署 | [部署指南](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [预配](docs/chapter-04-infrastructure/provisioning.md) | 1–1.5 小时 | ⭐⭐⭐ |
| **[第 5 章：多智能体](docs/chapter-05-multi-agent/README.md)** | AI 智能体解决方案 | [零售场景](examples/retail-scenario.md) &#124; [协调模式](docs/chapter-06-pre-deployment/coordination-patterns.md) | 2–3 小时 | ⭐⭐⭐⭐ |
| **[第 6 章：部署前准备](docs/chapter-06-pre-deployment/README.md)** | 规划与验证 | [预检](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [容量规划](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [SKU 选择](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [应用程序见解](docs/chapter-06-pre-deployment/application-insights.md) | 1 小时 | ⭐⭐ |
| **[第 7 章：故障排除](docs/chapter-07-troubleshooting/README.md)** | 调试与修复 | [常见问题](docs/chapter-07-troubleshooting/common-issues.md) &#124; [调试](docs/chapter-07-troubleshooting/debugging.md) &#124; [AI 问题](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | 1–1.5 小时 | ⭐⭐ |
| **[第 8 章：生产环境](docs/chapter-08-production/README.md)** | 企业模式 | [生产实践](docs/chapter-08-production/production-ai-practices.md) | 2–3 小时 | ⭐⭐⭐⭐ |
| **[🎓 研讨会](workshop/README.md)** | 动手实验 | [简介](workshop/docs/instructions/0-Introduction.md) &#124; [选择](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [验证](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [拆解](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [配置](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [自定义](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [拆除](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [总结](workshop/docs/instructions/7-Wrap-up.md) | 3–4 小时 | ⭐⭐ |

**课程总时长:** ~10–14 小时 | **技能进阶:** 从初学者到可胜任生产环境

---

## 📚 学习章节

<em>根据经验水平和目标选择学习路径</em>

### 🚀 第 1 章：基础与快速入门
<strong>先决条件</strong>: Azure 订阅、基本命令行知识  
<strong>时长</strong>: 30–45 分钟  
<strong>难度</strong>: ⭐

#### 你将学到什么
- 了解 Azure Developer CLI 的基础知识
- 在你的平台上安装 AZD
- 成功部署你的第一个应用

#### 学习资源
- **🎯 从这里开始**: [什么是 Azure Developer CLI？](#-what-is-azure-developer-cli-azd)
- **📖 理论**: [AZD 基础](docs/chapter-01-foundation/azd-basics.md) — 核心概念和术语
- **⚙️ 设置**: [安装与设置](docs/chapter-01-foundation/installation.md) — 特定平台的指南
- **🛠️ 动手实践**: [你的第一个项目](docs/chapter-01-foundation/first-project.md) — 分步教程
- **📋 快速参考**: [命令速查表](resources/cheat-sheet.md)

#### 实践练习
```bash
# Quick installation check
azd version

# From a checkout of this repository, with Docker running
cd examples/container-app/simple-flask-api
azd up
```

**💡 本章成果**: 使用 AZD 成功将简单的 Web 应用部署到 Azure

**✅ 成功验证:**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd up                  # From the local Flask sample directory
azd show                # Displays deployment information
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
azd down                # Review before confirming cleanup
```

**📊 所需时间:** 30–45 分钟  
**📈 完成后的技能水平:** 能够独立部署基本应用

---

### 🤖 第 2 章：AI 优先开发 (推荐给 AI 开发人员)
<strong>先决条件</strong>: 已完成第 1 章  
<strong>时长</strong>: 1–2 小时  
<strong>难度</strong>: ⭐⭐

#### 你将学到什么
- Microsoft Foundry 与 AZD 的集成
- 部署 AI 驱动的应用
- 了解 AI 服务配置

#### 学习资源
- **🎯 从这里开始**: [Microsoft Foundry 集成](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 AI 智能体**: [AI 智能体指南](docs/chapter-02-ai-development/agents.md) — 使用 AZD 部署智能体
- **📖 模式**: [AI 模型部署](docs/chapter-02-ai-development/ai-model-deployment.md) — 部署和管理 AI 模型
- **🛠️ 研讨会**: [AI 研讨会实验](docs/chapter-02-ai-development/ai-workshop-lab.md) — 让你的 AI 解决方案支持 AZD
- **🎥 交互式指南**: [研讨会材料](workshop/README.md) — 使用 MkDocs 在浏览器中学习 * DevContainer 环境
- **📋 模板**: [Microsoft Foundry 模板](#featured-microsoft-foundry-templates)
- **📝 示例**: [AZD 部署示例](examples/README.md)

#### 实践练习
```bash
# Deploy your first AI application
azd init --template azure-search-openai-demo .
azd up

# Try additional AI templates
azd init --template openai-chat-app-quickstart .
azd init --template agent-openai-python-prompty .
```

**💡 本章成果**: 部署并配置具有 RAG 功能的 AI 聊天应用

**✅ 成功验证:**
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

**📊 所需时间:** 1–2 小时  
**📈 完成后的技能水平:** 能够部署 AI 学习应用，并确定其他生产就绪要求
**💰 成本意识:** 了解 $80-150/每月开发成本、 $300-3500/每月生产成本

#### 💰 AI 部署成本注意事项

**开发环境 (预计 $80-150/每月):**
- Microsoft Foundry 模型 (即用即付): $0-50/每月 (根据令牌用量计费)
- AI 搜索 (基本层): $75/每月
- Container Apps (消耗型): $0-20/每月
- 存储 (标准): $1-5/每月

**生产环境 (预计 $300-3,500+/每月):**
- Microsoft Foundry 模型 (使用 PTU 保持稳定性能): $3,000+/每月，或在高用量时采用即用即付
- AI 搜索 (标准层): $250/每月
- Container Apps (专用): $50-100/每月
- Application Insights： $5-50/每月
- 存储 (高级): $10-50/每月

**💡 成本优化建议:**
- 检查模型推理定价和帐户专属额度；Azure OpenAI 不提供统一的每月 50,000 个令牌免费额度
- 运行 `azd down` 以便在不再需要资源时将其删除；请先检查所选环境
- 从按消耗量计费开始，仅在生产环境中升级到 PTU
- 使用 `azd provision --preview` 检查规划的基础设施，然后使用 Azure 定价计算器估算生成的资源费用
- 启用自动缩放：只为实际用量付费

**成本监视:**
```bash
# Inspect planned resources (this does not calculate prices)
azd provision --preview

# Monitor actual costs in Azure Portal
az consumption budget list --resource-group <your-rg>
```

---

### ⚙️ 第 3 章：配置与身份验证
<strong>先决条件</strong>: 已完成第 1 章  
<strong>时长</strong>: 45–60 分钟  
<strong>复杂度</strong>: ⭐⭐

#### 你将学到
- 环境配置与管理
- 身份验证和安全最佳实践
- 资源命名与组织

#### 学习资源
- **📖 配置**: [配置指南](docs/chapter-03-configuration/configuration.md) - 环境设置
- **🔐 安全**: [身份验证模式和托管标识](docs/chapter-03-configuration/authsecurity.md) - 身份验证模式
- **📝 示例**: [数据库应用示例](examples/database-app/README.md) - AZD 数据库示例

#### 实践练习
- 配置多个环境 (开发、预发布、生产)
- 设置托管标识身份验证
- 实现特定于环境的配置

**💡 章节成果**: 通过适当的身份验证和安全措施管理多个环境

---

### 🏗️ 第 4 章：基础设施即代码与部署
<strong>先决条件</strong>: 已完成第 1–3 章  
<strong>时长</strong>: 1–1.5 小时  
<strong>复杂度</strong>: ⭐⭐⭐

#### 你将学到
- 高级部署模式
- 使用 Bicep 实现基础设施即代码
- 资源预配策略

#### 学习资源
- **📖 部署**: [部署指南](docs/chapter-04-infrastructure/deployment-guide.md) - 完整工作流
- **🏗️ 预配**: [预配资源](docs/chapter-04-infrastructure/provisioning.md) - Azure 资源管理
- **📝 示例**: [容器应用示例](../../examples/container-app) - 容器化部署

#### 实践练习
- 创建自定义 Bicep 模板
- 部署多服务应用程序
- 实现蓝绿部署策略

**💡 章节成果**: 使用自定义基础设施模板部署复杂的多服务应用程序

---

### 🎯 第 5 章：多智能体 AI 解决方案 (高级)
<strong>先决条件</strong>: 已完成第 1–2 章  
<strong>时长</strong>: 2–3 小时  
<strong>复杂度</strong>: ⭐⭐⭐⭐

#### 你将学到
- 多智能体架构模式
- 智能体编排与协调
- 可用于生产环境的 AI 部署

#### 学习资源
- **🤖 精选设计**: [零售多智能体解决方案](examples/retail-scenario.md) - 架构蓝图，并非完整应用程序
- **🛠️ ARM 模板**: [ARM 模板包](../../examples/retail-multiagent-arm-template) - 基础设施框架；请检查先决条件和缺失的应用程序组件
- **📖 架构**: [多智能体协调模式](docs/chapter-06-pre-deployment/coordination-patterns.md) - 模式

#### 实践练习
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 章节成果**: 了解多智能体设计，并识别基础设施框架之外所需的实现、验证和运维工作

---

### 🔍 第 6 章：部署前验证与规划
<strong>先决条件</strong>: 已完成第 4 章  
<strong>时长</strong>: 1 小时  
<strong>复杂度</strong>: ⭐⭐

#### 你将学到
- 容量规划和资源验证
- SKU 选择策略
- 部署前检查和自动化

#### 学习资源
- **📊 规划**: [容量规划](docs/chapter-06-pre-deployment/capacity-planning.md) - 资源验证
- **💰 选择**: [SKU 选择](docs/chapter-06-pre-deployment/sku-selection.md) - 经济高效的选择
- **✅ 验证**: [部署前检查](docs/chapter-06-pre-deployment/preflight-checks.md) - 自动化脚本

#### 实践练习
- 运行容量验证脚本
- 优化 SKU 选择以降低成本
- 实现自动化部署前检查

**💡 章节成果**: 在执行部署前对其进行验证和优化

---

### 🚨 第 7 章：故障排除与调试
<strong>先决条件</strong>: 已完成任一部署章节  
<strong>时长</strong>: 1–1.5 小时  
<strong>复杂度</strong>: ⭐⭐

#### 你将学到
- 系统化调试方法
- 常见问题及解决方案
- AI 专项故障排除

#### 学习资源
- **🔧 常见问题**: [常见问题](docs/chapter-07-troubleshooting/common-issues.md) - 常见问题与解决方案
- **🕵️ 调试**: [调试指南](docs/chapter-07-troubleshooting/debugging.md) - 分步策略
- **🤖 AI 问题**: [AI 专项故障排除](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - AI 服务问题

#### 实践练习
- 诊断部署失败
- 解决身份验证问题
- 调试 AI 服务连接

**💡 章节成果**: 独立诊断并解决常见部署问题

---

### 🏢 第 8 章：生产与企业模式
<strong>先决条件</strong>: 已完成第 1–4 章  
<strong>时长</strong>: 2–3 小时  
<strong>复杂度</strong>: ⭐⭐⭐⭐

#### 你将学到
- 生产部署策略
- 企业安全模式
- 监控与成本优化

#### 学习资源
- **🏭 生产环境**: [生产环境 AI 最佳实践](docs/chapter-08-production/production-ai-practices.md) - 企业模式
- **📝 示例**: [微服务示例](../../examples/microservices) - 复杂架构
- **📊 监控**: [Application Insights 集成](docs/chapter-06-pre-deployment/application-insights.md) - 监控

#### 实践练习
- 实现企业安全模式
- 设置全面的监控
- 通过适当的治理部署到生产环境

**💡 章节成果**: 部署具备完整生产环境能力的企业级应用程序

---

## 🎓 工作坊概览：动手学习体验

> **⚠️ 工作坊状态：正在积极开发**  
> 工作坊材料目前正在开发和完善中。核心模块已可使用，但部分高级章节尚未完成。我们正在积极完善所有内容。 [查看进度 →](workshop/README.md)

### 交互式工作坊材料
<strong>借助基于浏览器的工具和引导式练习进行全面的动手学习</strong>

我们的工作坊材料提供结构化的交互式学习体验，与上文按章节组织的课程相辅相成。工作坊既适合自主学习，也适合讲师授课。

#### 🛠️ 工作坊特色
- <strong>基于浏览器的界面</strong>: 基于 MkDocs 的完整工作坊，支持搜索、复制和主题功能
- **GitHub Codespaces 集成**: 一键设置开发环境
- <strong>结构化学习路径</strong>: 8 个模块的引导式练习 (总计 3–4 小时)
- <strong>循序渐进的方法</strong>: 介绍 → 选择 → 验证 → 解构 → 配置 → 自定义 → 拆除 → 总结
- **交互式 DevContainer 环境**: 预配置的工具和依赖项

#### 📚 工作坊模块结构
工作坊采用 **8 模块循序渐进的方法** 带你从探索逐步掌握部署：

| 模块 | 主题 | 学习内容 | 时长 |
|--------|-------|----------------|----------|
| **0. 简介** | 工作坊概览 | 了解学习目标、先决条件和工作坊结构 | 15 分钟 |
| **1. 选择** | 模板探索 | 探索 AZD 模板，并为你的场景选择合适的 AI 模板 | 20 分钟 |
| **2. 验证** | 部署与验证 | 使用 `azd up` 部署模板并验证基础设施是否正常运行 | 30 分钟 |
| **3. 解构** | 了解结构 | 使用 GitHub Copilot 探索模板架构、Bicep 文件和代码组织 | 30 分钟 |
| **4. 配置** | 深入了解 azure.yaml | 掌握 `azure.yaml` 配置、生命周期挂钩和环境变量 | 30 分钟 |
| **5. 自定义** | 打造专属方案 | 启用 AI Search、跟踪和评估，并根据你的场景进行自定义 | 45 分钟 |
| **6. 拆除** | 清理 | 使用 `azd down --purge` | 15 分钟 |
| **7. 总结** | 后续步骤 | 回顾成果和关键概念，继续你的学习之旅 | 15 分钟 |

**工作坊流程:**
```
Introduction → Selection → Validation → Deconstruction → Configuration → Customization → Teardown → Wrap-up
     ↓            ↓           ↓              ↓               ↓              ↓            ↓           ↓
  Overview    Find the     Deploy &      Explore        Master         Customize     Clean up    Review &
             right        verify        code &        azure.yaml      for your      resources   next steps
             template                   structure                     scenario
```

#### 🚀 开始参加工作坊
```bash
# Option 1: GitHub Codespaces (Recommended)
# Click "Code" → "Create codespace on main" in the repository

# Option 2: Local Development
git clone https://github.com/microsoft/azd-for-beginners.git
cd azd-for-beginners/workshop
# Follow the setup instructions in workshop/README.md
```

#### 🎯 工作坊学习成果
完成工作坊后，参与者将能够：
- **部署生产级 AI 应用程序**: 将 AZD 与 Microsoft Foundry 服务配合使用
- <strong>掌握多智能体架构</strong>: 实现协同工作的 AI 智能体解决方案
- <strong>实施安全最佳实践</strong>: 配置身份验证和访问控制
- <strong>针对规模进行优化</strong>: 设计经济高效且高性能的部署
- <strong>排查部署问题</strong>: 独立解决常见问题

#### 📖 工作坊资源
- **🎥 交互式指南**: [工作坊材料](workshop/README.md) - 基于浏览器的学习环境
- **📋 按模块划分的说明**:
  - [0. 简介](workshop/docs/instructions/0-Introduction.md) - 工作坊概览和目标
  - [1. 选择](workshop/docs/instructions/1-Select-AI-Template.md) - 查找并选择 AI 模板
  - [2. 验证](workshop/docs/instructions/2-Validate-AI-Template.md) - 部署并验证模板
  - [3. 解构](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - 探索模板架构
  - [4. 配置](workshop/docs/instructions/4-Configure-AI-Template.md) - 掌握 azure.yaml
  - [5. 自定义](workshop/docs/instructions/5-Customize-AI-Template.md) - 根据你的场景进行自定义
  - [6. 拆除](workshop/docs/instructions/6-Teardown-Infrastructure.md) - 清理资源
  - [7. 总结](workshop/docs/instructions/7-Wrap-up.md) - 回顾与后续步骤
- **🛠️ AI 工作坊实验室**: [AI 工作坊实验室](docs/chapter-02-ai-development/ai-workshop-lab.md) - AI 专项练习
- **💡 快速入门**: [工作坊设置指南](workshop/README.md#browser-based-guide) - 环境配置

<strong>适用于</strong>: 企业培训、大学课程、自主学习和开发者训练营。

---

## 📖 深入了解：AZD 功能

除了基础功能外，AZD 还提供强大的生产部署功能：

- <strong>基于模板的部署</strong> - 使用预构建模板应对常见应用模式
- <strong>基础设施即代码</strong> - 使用 Bicep 或 Terraform 管理 Azure 资源  
- <strong>集成工作流</strong> - 无缝预配、部署和监控应用程序
- <strong>开发者友好</strong> - 专为提升开发者生产力和体验而优化

### **AZD + Microsoft Foundry：AI 部署的理想组合**

**为什么 AI 解决方案要使用 AZD?** AZD 能够应对 AI 开发者面临的主要挑战：

- **面向 AI 的模板** - 为 Microsoft Foundry 模型、Azure AI 服务和机器学习工作负载预配置的模板
- **安全的 AI 部署** - 针对 AI 服务、API 密钥和模型终结点的内置安全模式  
- **生产级 AI 模式** - 可扩展、经济高效的 AI 应用程序部署最佳实践
- **端到端 AI 工作流** - 从模型开发到生产部署，并配备适当的监控
- <strong>成本优化</strong> - 针对 AI 工作负载的智能资源分配和扩缩策略
- **Microsoft Foundry 集成** - 无缝连接到 Microsoft Foundry 模型目录和终结点

---

## 🎯 模板与示例库

### 精选：Microsoft Foundry 模板
**如果你要部署 AI 应用程序，请从这里开始!**

> **注意:** 这些模板展示了各种 AI 模式。有些来自外部 Azure Samples，另一些则是本地实现。

| 模板 | 章节 | 复杂度 | 服务 | 类型 |
|----------|---------|------------|----------|------|
| [**开始使用 AI 聊天**](https://github.com/Azure-Samples/get-started-with-ai-chat) | 第 2 章 | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | 外部 |
| [**开始使用 AI 智能体**](https://github.com/Azure-Samples/get-started-with-ai-agents) | 第 2 章 | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| 外部 |
| [**Azure Search + OpenAI 演示**](https://github.com/Azure-Samples/azure-search-openai-demo) | 第 2 章 | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (默认) + Storage | 外部 |
| [**OpenAI 聊天应用快速入门**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | 第 2 章 | ⭐ | AzureOpenAI + Container Apps + Application Insights | 外部 |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | 第 5 章 | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | 外部 |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | 第 8 章 | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | 外部 |
| [<strong>零售多智能体解决方案</strong>](examples/retail-scenario.md) | 第 5 章 | ⭐⭐⭐⭐ | 拟议架构和基础设施框架；需要实现应用程序 | <strong>本地蓝图</strong> |

### 精选：完整学习场景
**按章节映射的学习模板；请确认各上游项目的状态**

以下 `todo-nodejs-mongo`, `todo-csharp-sql`, `todo-csharp-sql-swa-func`,
`todo-python-mongo-swa-func`和 `contoso-chat` 存储库在 <strong>已归档</strong>
2026 年 12 月 10 日检查时。这些链接仅供历史参考，
并非仍在维护的部署建议。请使用
[本地应用程序](examples/README.md) 或已审核其先决条件的活跃模板。此处没有任何外部模板被认证为可用于生产环境。
此处没有任何外部模板被认证为可用于生产环境。

| 模板 | 学习章节 | 复杂度 | 主要学习内容 |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | 第 2 章 | ⭐ | 基础 AI 部署模式 |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | 第 2 章 | ⭐⭐ | 使用 Azure AI Search 实现 RAG |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | 第 2 章 | ⭐⭐ | 基于智能体的聊天和特定示例评估测试 |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | 第 5 章 | ⭐⭐⭐ | 智能体框架和函数调用 |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | 第 8 章 | ⭐⭐⭐ | 企业级 AI 编排 |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | 第 5 章 | ⭐⭐⭐⭐ | 由客户和库存智能体组成的多智能体架构 |

### 示例学习类型

> **📌 本地示例与外部示例:**  
> <strong>本地示例</strong> (在此存储库中) = 查看示例的 README，了解实现状态和先决条件
> <strong>外部示例</strong> (Azure 示例) = 从链接的存储库克隆

#### 本地示例 (可直接使用)
- [<strong>零售多智能体解决方案</strong>](examples/retail-scenario.md) - 包含 ARM 基础设施脚手架的架构蓝图
  - 拟议的客户和库存智能体角色
  - 监视、评估和应用程序代码必须实现并经过验证
  - 仅预配资源并不能生成可正常运行的零售应用程序

#### 本地示例 - 容器应用 (第 2–5 章)
**本存储库中的综合容器部署示例:**
- [<strong>容器应用示例</strong>](examples/container-app/README.md) - 容器化部署完整指南
  - [简单 Flask API](../../examples/container-app/simple-flask-api) - 可缩减至零的基本 REST API
  - [微服务架构](../../examples/container-app/microservices) - 两服务学习示例；生产环境加固需要额外工作
  - 快速入门、生产环境和高级部署模式
  - 监视、安全和成本优化指南

#### 外部示例 - 简单应用程序 (第 1–2 章)
**历史参考资料和一个活跃的容器示例 (使用前请检查状态):**
- [简单 Web 应用 - Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - 基本部署模式
- [静态网站 - React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - 静态内容部署
- [容器应用 - Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - REST API 部署

#### 外部示例 - 数据库集成 (第 3–4 章)  
- [数据库应用 - C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - 数据库连接模式
- [Functions + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - 无服务器数据工作流

#### 外部示例 - 高级模式 (第 4–8 章)
- [Java 微服务](https://github.com/Azure-Samples/java-microservices-aca-lab) - 多服务架构
- [Container Apps Jobs](https://github.com/Azure-Samples/container-apps-jobs) - 后台处理  
- [企业级 ML 管道](https://github.com/Azure/mlops-v2) - MLOps 参考模式；不是可直接使用的 AZD 模板

### 外部模板集合
- [**官方 AZD 模板库**](https://azure.github.io/awesome-azd/) - 精选的官方和社区模板集合
- [**Azure Developer CLI 模板**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) - Microsoft Learn 模板文档
- [<strong>示例目录</strong>](examples/README.md) - 包含详细说明的本地学习示例

---

## 📚 学习资源与参考资料

### 快速参考
- [<strong>命令速查表</strong>](resources/cheat-sheet.md) - 按章节整理的基本 azd 命令
- [<strong>术语表</strong>](resources/glossary.md) - Azure 和 azd 术语  
- [<strong>常见问题</strong>](resources/faq.md) - 按学习章节整理的常见问题
- [<strong>学习指南</strong>](resources/study-guide.md) - 综合练习题

### 动手实践研讨会
- [**AI 研讨会实验室**](docs/chapter-02-ai-development/ai-workshop-lab.md) - 让 AI 解决方案能够通过 AZD 部署 (2–3 小时)
- [<strong>互动研讨会</strong>](workshop/README.md) - 使用 MkDocs 和 GitHub Codespaces 完成 8 个模块的指导练习
  - 流程：简介 → 选择 → 验证 → 解构 → 配置 → 自定义 → 拆除 → 总结

### 外部学习资源
- [Azure Developer CLI 文档](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure 架构中心](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure 定价计算器](https://azure.microsoft.com/pricing/calculator/)
- [Azure 状态](https://status.azure.com/)

### 适用于编辑器的 AI 智能体技能
- [**skills.sh 上的 Microsoft Azure 技能**](https://skills.sh/microsoft/github-copilot-for-azure) - 37 个开放的智能体技能，涵盖 Azure AI、Foundry、部署、诊断、成本优化等。可将其安装到 GitHub Copilot、Cursor、Claude Code 或任何受支持的智能体中：
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 快速故障排除指南

**初学者常遇到的问题及即时解决方案:**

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
- 简单 Web 应用：5–10 分钟
- 带数据库的应用：10–15 分钟
- AI 应用：15–25 分钟 (OpenAI 预配速度较慢)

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
<summary><strong>❌ 找不到已部署的应用程序 URL</strong></summary>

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
- [ ] **第 5 章**: 多智能体 AI 解决方案 ✅
- [ ] **第 6 章**: 部署前验证与规划 ✅
- [ ] **第 7 章**: 故障排除与调试 ✅
- [ ] **第 8 章**: 生产环境与企业级模式 ✅

### 学习效果验证
完成每章后，请通过以下方式验证所学内容：
1. <strong>实践练习</strong>: 完成本章的动手部署
2. <strong>知识检查</strong>: 查看本章的常见问题部分
3. <strong>社区讨论</strong>: 在 Azure Discord 分享你的经验
4. <strong>下一章</strong>: 进入下一个复杂度级别

### 完成课程的收获
完成所有章节后，你将获得：
- <strong>生产环境经验</strong>: 已将真实 AI 应用程序部署到 Azure
- <strong>专业技能</strong>: 企业级部署能力  
- <strong>社区认可</strong>: 成为 Azure 开发者社区的活跃成员
- <strong>职业发展</strong>: 备受需求的 AZD 和 AI 部署专业知识

---

## 🤝 社区与支持

### 获取帮助与支持
- <strong>技术问题</strong>: [报告错误并申请功能](https://github.com/microsoft/azd-for-beginners/issues)
- <strong>学习相关问题</strong>: [Microsoft Azure Discord 社区](https://discord.gg/microsoft-azure) 和 [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **AI 专属帮助**: 加入 [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- <strong>文档</strong>: [Azure Developer CLI 官方文档](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### Microsoft Foundry Discord 社区见解

**社区讨论的主题:**
- 多服务部署、凭据管理和生产环境就绪情况
- AI 专属模板、故障排除指南和最佳实践

**加入我们的社区即可:**
- 分享你的 AZD + AI 经验并获取帮助
- 抢先体验新的 AI 模板
- 为 AI 部署最佳实践作出贡献
- 影响未来 AI + AZD 功能的开发

### 为课程作出贡献
欢迎你作出贡献! 请阅读我们的 [贡献指南](CONTRIBUTING.md) 了解以下事项的详细信息：
- <strong>改进内容</strong>: 完善现有章节和示例
- <strong>新增示例</strong>: 添加真实场景和模板  
- <strong>翻译</strong>: 帮助维护多语言支持
- <strong>错误报告</strong>: 提高准确性和清晰度
- <strong>社区规范</strong>: 遵守我们的包容性社区准则

---

## 📄 课程信息

### 许可证
本项目采用 MIT 许可证授权 - 详情请参阅 [LICENSE](../../LICENSE) 文件。

### 相关 Microsoft 学习资源

我们的团队还制作了其他综合学习课程：

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j 初学者教程](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js 初学者教程](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain 初学者教程](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / 智能体
[![AZD 初学者教程](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI 初学者教程](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP 初学者教程](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI 智能体初学者教程](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### 生成式 AI 系列
[![生成式 AI 初学者教程](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![生成式 AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![生成式 AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![生成式 AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### 核心学习
[![机器学习初学者教程](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![数据科学初学者教程](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI 初学者教程](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![网络安全初学者教程](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Web 开发初学者教程](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![物联网初学者教程](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![XR 开发初学者教程](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot 系列
[![AI 结对编程 Copilot](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![C 的 Copilot#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot 探索之旅](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ 课程导航

**🚀 🚀 准备好开始学习了吗?**

<strong>初学者</strong>: 从以下内容开始 [第 1 章：基础与快速入门](#-chapter-1-foundation--quick-start)  
**AI 开发者**: 跳转至 [第 2 章：AI 优先开发](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
<strong>经验丰富的开发者</strong>: 从以下内容开始 [第 3 章：配置与身份验证](#️-chapter-3-configuration--authentication)

<strong>下一步</strong>: [开始第 1 章 - AZD 基础知识](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->