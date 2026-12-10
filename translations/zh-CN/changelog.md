# 更新日志 - AZD 入门

## 简介

本更新日志记录 AZD For Beginners 仓库中的所有重要变更、更新和改进。我们遵循语义化版本控制原则，并维护此日志，帮助用户了解各版本之间的变化。

## 学习目标

通过查看本更新日志，您将：
- 及时了解新功能和新增内容
- 了解对现有文档所做的改进
- 跟踪错误修复和更正，确保内容准确
- 了解学习材料随时间的演变

## 学习成果

查看更新日志条目后，您将能够：
- 识别可用于学习的新内容和资源
- 了解哪些章节已更新或改进
- 根据最新材料规划学习路径
- 为未来的改进提供反馈和建议

## 版本历史

### [v3.25.0] - 2026-11-09

#### Microsoft Foundry 扩展 1.0 现已正式发布

该 `microsoft.foundry` 1.0 扩展包 <strong>现已正式发布并普遍可用</strong>, 相关公告发布于 [2026 年 11 月 5 日](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)。本课程现已讲解正式发布的 GA 工作流，而非即将发布的版本。请使用 AZD **1.37.0 或更高版本** 以及 `azd ext install microsoft.foundry`.

#### 本次课程更新包含的内容
- 英文指南将 GA 扩展包作为默认安装方式，并介绍其七个独立版本控制的核心扩展。
- 一篇 [托管代理操作指南](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) 涵盖上游 Python Agent Framework Responses API 示例、当前版本的 uv、Python 3.13+、新建/选择现有项目、模型复用，以及对以下内容的审查： `azure.yaml`.
- 本地到云端工作流涵盖 Agent Inspector 测试、Azure 支持的模型调用费用、远程代码构建、已部署应用的调用、云端跟踪、部署预览、日志和诊断。
- 独立的评估指南涵盖数据集的生成与审查/评分标准、命名评估的配置、资产注册和结果检查。旧版评估/优化说明仅作为迁移历史记录，不是当前版本的基准。
- Foundry CI/CD 指南包括运行器扩展安装、经过身份验证的部署、评估资产/访问，以及明确的质量门禁。
- 清理指南区分了新建和复用的 Foundry 项目。研讨会链接到独立的 GA 练习，但不会替换其示例专用测试。
- 课程导航、学习目标、设置先决条件、速查表、常见问题和学习指南均反映了 GA 工作流。生成的翻译不进行手动编辑。

#### 审查范围
- 基于 GA 公告、链接的 Microsoft Learn 指南和上游示例配置。未实际执行 Azure 资源预配、部署、模型调用或评估。
- 扩展包正式发布并不意味着所有可选功能、独立扩展或 SDK 均已正式发布，也不代表示例已获生产环境认证。

### [v3.24.0]- 2026-11-04

#### 修复
- 修复了英文课程导航、已移动页面的路径、缺失的锚点和过时的外部引用，包括第 2 章中指向生产环境 AI 指南的链接。
- 根据已发布的 AZD 1.37.2、agents 1.0.0-beta.23 和 evaluations 1.0.0-beta.2 审查了当前指南。记录了独立的 `azd ai eval` 工作流及优化配置迁移。
- 更正了不受支持的 CLI 标志、身份验证边界、明文环境/机密指南、基础设施更新、模型配置和具有破坏性的恢复示例。
- 根据当前 AI Agents 示例更新了研讨会，包括实际钩子、配置输入、评估测试、红队测试入口和可观测性。
- 更正了对示例实现的描述，并修复了相关的应用程序/基础设施/配置问题。零售架构材料已明确标注，并非完整可运行的应用程序。
- 恢复了 CodeQL 语言矩阵，为开发容器选择了受支持的 Node.js 24，并让设置验证程序报告版本命令的执行失败。

#### 新增
- 仅适用于英文的离线链接/锚点检查工具、回归测试，以及同时以严格模式构建研讨会的文档工作流。不包括生成的翻译和翻译后的图像。

#### 验证范围
- 源代码、语法、配置、本地行为和网络链接检查不能证明 Azure 实际部署可行性、配额、RBAC、区域模型可用性、计费、安全合规性或生产就绪程度。
- 下方较早的条目是历史记录，并非当前的命令或版本说明。

### [v3.23.0] - 2026-07-13

#### AZD 1.27.1 刷新：版本时效性更新
**此版本重新根据以下版本验证了课程： `azd` `1.27.1` (2026 年 7 月，最新稳定版) 以及当前预览版 AI 代理扩展 `azure.ai.agents` `1.0.0-beta.5`，在 1.26.0、1.27.0 和 1.27.1 发布后，将所有“验证依据”横幅更新至最新.**

#### 变更
- **✅ 更新验证基准** 从 `azd 1.25.6` (2026 年 6 月) 更新为 `azd 1.27.1` (2026 年 7 月) 涉及根目录 README、所有章节的 README、第 1 章开发容器课程 (包括固定版本的示例)、第 4 章自定义模板课程、第 5 章多代理课程和研讨会文档
- **🤖 刷新第 2 章基准** 从 `azd 1.23.12` (2026 年 3 月) 更新为 `azd 1.27.1` 涉及 `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`以及 `microsoft-foundry-integration.md`；验证说明日期更新为 2026-07-13
- **🧩 升级 AI 代理扩展** 从 `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` 升级至当前的 `1.0.0-beta.5` 版本，涉及第 2 章 README 和 `agents.md`
- **🧪 研讨会验证示例** (`azd version` 输出) 更新为 `1.27.1`

#### 相关 azd 版本说明 (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** Azure Functions Flex Consumption 计划的 Go 支持、 `azd config sub-filter` 按租户筛选订阅、自包含扩展包 (`azd x pack --bundle`)以及 `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** 直接对 Azure AI Foundry 项目/代理建模，使用 `azure.yaml` (无需 Bicep/无需 Terraform 的初始化)、App Service 容器部署支持 (`host: appservice` + `language: docker`)、直接使用 `-s/--source` 来执行 `azd extension` 命令，以及 `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` 标志，用于 `azd extension install`、默认从目录中排除已弃用的模型/配额提示以及多项错误修复

#### 更新的文件
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md`
- `docs/chapter-01-foundation/dev-containers.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/ai-model-deployment.md`
- `docs/chapter-02-ai-development/ai-workshop-lab.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-04-infrastructure/custom-templates.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-08-production/README.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`

### [v3.22.0] - 2026-06-16

#### 初学者知识补充 #2：模板编写、开发容器、Pulumi、Azure DevOps、服务主体等
**此版本填补了 azd 覆盖率分析发现的剩余中级知识空白：如何编写和发布自己的模板、可复现的开发容器/Codespaces 环境、Pulumi 基础设施提供程序、Azure DevOps CI/CD 操作指南、服务主体身份验证、主机选择指南 (AKS/Spring Apps), `azd restore`/`azd package` 说明、钩子错误处理，以及团队/共享环境实践.**

#### 新增
- **🧱 第 4 章新课程** `docs/chapter-04-infrastructure/custom-templates.md` ——编写自己的 azd 模板：必需的结构 (`azure.yaml`, `infra/`, `src/`)、 `metadata.template` 字段、使用以下资源令牌对基础设施进行参数化： `uniqueString()` 以及标签 `azd-env-name` 、使用以下命令进行本地测试： `azd init --template <local-path>`、发布到 GitHub 以及提交到 Awesome AZD 资源库
- **📦 第 1 章新课程** `docs/chapter-01-foundation/dev-containers.md` ——使用 Dev Containers 和 GitHub Codespaces 创建可复现的 azd 环境：一个精简的 `.devcontainer/devcontainer.json` ，使用官方 `ghcr.io/azure/azure-dev/azd` 功能、语言专用功能、 `docker-in-docker` 用于容器主机，以及 `azd auth login --use-device-code` 用于远程登录
- **🧩 将 Pulumi 与 azd 配合使用** 新增章节，位于 `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`，涵盖 Pulumi 文件夹布局、映射到 azd 环境的堆栈、必需的输出/标记，以及相同的 `azd up` / `azd down` 工作流
- **🎯 主机选择指南** 位于 `docs/chapter-04-infrastructure/provisioning.md` ——面向初学者的比较，涵盖 `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`以及 `springapp`，并提供何时选择 AKS 或 Azure Spring Apps 的指南
- **🛠️ Azure DevOps CI/CD 操作指南** 位于 `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`，涵盖使用工作负载身份联合的服务连接 (OIDC)、生成的 `azure-dev.yml`以及变量组设置
- **🔑 服务主体 (模式 4)** 新增至 `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`，涵盖非交互式 `azd auth login` ，比较客户端机密与联合/OIDC 凭据、适用场景以及安全的凭据存储
- **🪝 钩子错误处理** 新增小节，位于 `docs/chapter-04-infrastructure/deployment-guide.md` ——涵盖退出代码和 `set -e`, `continueOnError`、使用以下工具单独测试钩子： `azd hooks run`、特定于操作系统的 Shell，以及 `--debug`
- **👥 团队 / 共享环境** 新增章节，位于 `docs/chapter-03-configuration/configuration.md` ——涵盖其中存放的内容： `.azure/`、应加入 gitignore 的内容、各开发人员的独立环境、 `azd env list`/`select`，以及在 CI/CD 中提供环境值
- **🧰 `azd restore` 以及扩展的 `azd package`** 说明，位于 `resources/cheat-sheet.md` ——还原依赖项并构建可部署的工件，但不执行部署

#### 变更
- **🧭 第 4 章课程表** 更新以包含新的“编写自己的模板”课程 (第 3 课)
- **🧭 第 1 章课程表** 更新以包含新的“Dev Containers 与 Codespaces”课程 (第 5 课)；导航页脚已连接 `bring-your-own-app.md` 和 `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### 初学者知识补充：多代理实战课程、“自带应用”、Terraform 和 CI/CD 操作指南
**此版本通过新增两门实战课程，填补了完整初学者指南中最大的知识空白 (可部署的多代理操作指南，以及向现有应用添加 azd)，同时新增面向初学者的钩子介绍、Terraform 与 azd 配合使用章节、GitHub Actions 流水线分步操作指南、新预览扩展说明，以及明确的部署验证清单.**

#### 新增
- **🤝 第 5 章新课程** `docs/chapter-05-multi-agent/multi-agent-basics.md` ——完全动手实践、可部署的双代理操作指南 (协调器 + 专家代理) 使用真实模板 (`contoso-creative-writer`)，涵盖多代理的适用场景、 `azd up` 工作流、理解已部署的资源、跨代理跟踪、自定义和清理
- **📦 第 1 章新课程** `docs/chapter-01-foundation/bring-your-own-app.md` ——如何使用以下命令向现有项目添加 azd： `azd init` (“使用当前目录中的代码”)，以及理解 `azure.yaml` 和 `infra/`, `azd infra generate`、主机检测，以及使用以下命令部署： `azd up`
- **🌐 将 Terraform 与 azd 配合使用** 新增章节，位于 `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` 配置、 `.tf` 文件夹布局、必需的 `AZURE_*` 输出和 `azd-env-name` 标记，以及相同的 `azd up` / `azd down` 工作流 (填补了声称支持 Terraform 却只展示 Bicep 的内容空白)
- **⚙️ GitHub Actions 分步指南** 在 `docs/chapter-08-production/production-ai-practices.md` — 从 GitHub 仓库到自动化部署： `azd pipeline config`，OIDC 联合凭据 (无需存储机密)，生成的 `azure-dev.yml`，以及机密与变量使用指南
- **🪝 面向初学者的“刚接触钩子？”介绍** 在 `docs/chapter-04-infrastructure/deployment-guide.md` — 介绍钩子的概念、钩子阶段表、第一个最简钩子，以及如何手动运行钩子 `azd hooks run`
- **✅ "“验证部署”检查清单** 已添加到第 5 步 `docs/chapter-01-foundation/first-project.md` — 冒烟测试、健康端点检查和明确的成功标准
- **🧩 面向新用户的预览版扩展说明** `azure.ai.skills` 和 `azure.ai.connections` (它们是什么，以及何时使用它们) 在 `docs/chapter-08-production/production-ai-practices.md`

#### 变更
- **🧭 第 5 章课程表** 已更正： `multi-agent-basics.md` 现在是第 1 课 (唯一一节完全动手实践的课程)，并明确说明第 2 课位于第 6 章，而 Retail 场景是架构蓝图，并非一键式模板
- **🧭 第 1 章课程表** 现在包含新的“自带应用”课程 (第 4 课)
- **🔗 导航页脚** 已更新： `first-project.md` 现在链接到 `bring-your-own-app.md`

#### 修复
- **🧱 补上了 Terraform 中“提到但未展示”的内容** — 课程之前提到了 Terraform 支持，却没有展示相关内容
- **🔀 更正了容易引起误解的第 5 章交叉链接** 这些链接曾让人以为已有完整的多代理实现，实际上只有架构蓝图

#### 已更新文件
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md` *(新增)*
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md` *(新增)*
- `docs/chapter-08-production/production-ai-practices.md`

---

### [v3.20.0] - 2026-06-16

#### AZD 1.25.6 更新、完整代理生命周期命令与 Aspire 品牌更名
**此版本根据 `azd` `1.25.6` (2026 年 6 月) 对课程进行了重新验证，并根据 `azure.ai.agents` `0.1.40-preview` 扩展，将 AI 指南从“搭建代理脚手架”扩展到完整的代理生命周期 (测试 → 评估 → 优化 → 检查 → 删除)，介绍了新的 `azure.ai.skills` 和 `azure.ai.connections` 预览版扩展，并说明产品名称从“.NET Aspire”更名为“Aspire”。.**

#### 新增
- **🔁 完整的代理生命周期内容** 面向初学者和 AI 工程师，涵盖各处文档：
  - `docs/chapter-01-foundation/azd-basics.md` — 生命周期表 (搭建脚手架 → 测试 → 衡量 → 改进 → 检查 → 清理) 已添加到“扩展和 AI 命令”部分
  - `docs/chapter-08-production/production-ai-practices.md` — 新增“管理代理生命周期”部分，涵盖 `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`和 `delete --force`
  - `resources/cheat-sheet.md` — 扩展了 AI 代理命令，新增 `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`和 `delete --force`
- **🧩 新的预览版扩展** 文档已补充： `azure.ai.skills` (可复用的代理技能) 和 `azure.ai.connections` (Foundry 连接) 已添加到扩展表和速查表
- **⏱️ 响应时间指导** — `azd ai agent invoke` 示例现在注明会输出总延迟和首字节时间
- **📌 版本横幅** 已添加到根目录 README，提示学习者查看 `azd version` 和 `azd upgrade`

#### 变更
- **✅ 验证基线已更新** 从 `azd 1.23.12` (2026 年 3 月) 到 `azd 1.25.6` (2026 年 6 月) 适用于所有章节 README 和研讨会文档
- **🤖 第 2 章扩展说明** 已从 `azure.ai.agents` `0.1.18-preview` 更新为 `0.1.40-preview`
- **🧪 研讨会验证示例** (`azd version` 输出) 已更新为 `1.25.6`
- **🧭 README《azd 今日新功能》"** 已更新，重点介绍端到端代理生命周期、新的 AI 扩展，以及近期提升易用性的修复 (`azd init` 幂等性、 `azd auth login` 清除过期令牌、 `azd tool` 首次运行提示)
- **📖 第 2 章 agents.md (选项 4)** 现在会引导学习者使用部署后生命周期命令，而不是止步于 `azd up`

#### 修复
- **🏷️ 产品命名** — 添加了 Aspire 品牌更名说明 (“.NET Aspire”现在简称为“Aspire”)；azd 对 Aspire 的支持保持不变
- **🔎 实时发布验证** 已根据 Azure Developer CLI 发布源确认：稳定版 CLI `1.25.6` (2026-06-12) 和 `azure.ai.agents` `0.1.40-preview` (2026-06-15)

#### 已更新文件
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-08-production/README.md`
- `docs/chapter-08-production/production-ai-practices.md`
- `resources/cheat-sheet.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`

---

### [v3.19.1] - 2026-03-27

#### 初学者入门说明、设置验证与 AZD 命令最终清理
**此版本在 AZD 1.23 验证检查之后，进一步面向初学者完善文档：明确以 AZD 为先的身份验证指南，添加本地设置验证脚本，根据实时 AZD CLI 核对关键命令，并移除变更日志之外最后几处过时的英文源命令引用.**

#### 新增
- **🧪 初学者设置验证脚本** 包含 `validate-setup.ps1` 和 `validate-setup.sh` 让学习者能在开始第 1 章之前确认所需工具是否齐备
- **✅ 前置设置验证步骤** 已添加到根目录 README 和第 1 章 README，以便在……之前发现缺少的先决条件 `azd up`

#### 变更
- **🔐 初学者身份验证指南** 现在始终将 `azd auth login` 作为 AZD 工作流的首选方式，并将 `az login` 标注为可选，除非直接使用 Azure CLI 命令
- **📚 第 1 章入门流程** 现在会引导学习者在安装、身份验证和首次部署之前验证本地设置
- **🛠️ 验证器提示信息** 现在会清楚区分阻断性要求与可选的 Azure CLI 警告，适用于仅使用 AZD 的初学者流程
- **📖 配置、故障排除和示例文档** 现在会区分必需的 AZD 身份验证与可选的 Azure CLI 登录；之前两者并列呈现时没有提供背景说明

#### 修复
- **📋 剩余的英文源命令引用** 已更新为当前 AZD 格式，包括 `azd config show` 速查表中的相关命令，以及 `azd monitor --overview` 适用于原本意在介绍 Azure 门户概览的内容
- **🧭 第 1 章中针对初学者的表述** 已调整，避免过度承诺所有模板和 Azure 资源都能保证零错误或回滚行为
- **🔎 实时 CLI 验证** 已确认当前支持 `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`以及 `azd down --force --purge`

#### 已更新文件
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-01-foundation/installation.md`
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `examples/container-app/README.md`
- `examples/database-app/README.md`
- `resources/cheat-sheet.md`
- `validate-setup.ps1`
- `validate-setup.sh`

---

### [v3.19.0] - 2026-03-26

#### AZD 1.23.12 验证、研讨会环境扩展与 AI 模型更新
**此版本根据 `azd` `1.23.12`对文档进行验证检查，更新过时的 AZD 命令示例，将 AI 模型指南更新为当前默认设置，并将研讨会说明扩展到 GitHub Codespaces 之外，也支持开发容器和本地克隆.**

#### 新增
- **✅ 核心章节和研讨会文档中的验证说明** 明确说明经过测试的 AZD 基线，让使用较新或较旧 CLI 版本的学习者心中有数
- **⏱️ 部署超时指南** 适用于使用……进行长时间运行的 AI 应用部署 `azd deploy --timeout 1800`
- **🔎 扩展检查步骤** 使用 `azd extension show azure.ai.agents` 已添加到 AI 工作流文档
- **🌐 更广泛的研讨会环境指南** 涵盖 GitHub Codespaces、开发容器和使用 MkDocs 的本地克隆

#### 变更
- **📚 章节导言 README** 现在统一注明已根据 `azd 1.23.12` 完成验证，涵盖基础、配置、基础设施、多代理、部署前、故障排除和生产部分
- **🛠️ AZD 命令引用** 已在各处文档中更新为当前格式：
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` 或 `azd env get-value(s)` 视上下文而定
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` 适用于原本意在介绍 Application Insights 概览的内容
- **🧪 预配预览版示例** 已简化为当前支持的用法，例如 `azd provision --preview` 和 `azd provision --preview -e production`
- **🧭 研讨会流程** 已更新，学习者现在可以在 Codespaces、开发容器或本地克隆中完成实验，不再假定只能在 Codespaces 中运行
- **🔐 身份验证指南** 现在优先使用 `azd auth login` 处理 AZD 工作流，并将 `az login` 列为可选方式，适用于直接使用 Azure CLI 命令的情况

#### 修复
- **🪟 Windows 安装命令** 已统一为当前的 `winget` 安装指南中的包名大小写
- **🐧 Linux 安装指南** 已更正，避免使用不受支持的特定发行版 `azd` 包管理器安装说明，并在适当情况下改为指向发布资源
- **📦 AI 模型示例** 已从较旧的默认设置（如 `gpt-35-turbo` 和 `text-embedding-ada-002` ）更新为当前示例，例如 `gpt-4.1-mini`, `gpt-4.1`以及 `text-embedding-3-large`
- **📋 部署与诊断代码片段** 已更正，在日志、脚本和故障排除步骤中使用当前的环境和状态命令
- **⚙️ GitHub Actions 指南** 已从 `Azure/setup-azd@v1.0.0` 更新为 `Azure/setup-azd@v2`
- **🤖 MCP/Copilot 授权说明** 已从 `azd mcp consent` 更新为 `azd copilot consent list`

#### 改进
- **🧠 AI 章节指南** 现在更清楚地说明了受预览版影响的 `azd ai` 行为、特定租户的登录、当前扩展用法，以及更新后的模型部署建议
- **🧪 研讨会说明** 现在采用更贴近实际的版本示例，并使用更清晰的环境设置表述，便于动手实验
- **📈 生产和故障排除文档** 现在更好地符合当前的监控、备用模型和成本层级示例

#### 已更新文件
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-01-foundation/installation.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/ai-model-deployment.md`
- `docs/chapter-02-ai-development/ai-workshop-lab.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-03-configuration/configuration.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-06-pre-deployment/preflight-checks.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `docs/chapter-07-troubleshooting/common-issues.md`
- `docs/chapter-08-production/README.md`
- `docs/chapter-08-production/production-ai-practices.md`
- `workshop/README.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/1-Select-AI-Template.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`
- `workshop/docs/instructions/3-Deconstruct-AI-Template.md`
- `workshop/docs/instructions/5-Customize-AI-Template.md`

---

### [v3.18.0] - 2026-03-16

#### AZD AI CLI 命令、内容验证与模板扩展
**此版本在所有 AI 相关章节中添加了 `azd ai`、`azd extension` 和 `azd mcp` 命令覆盖，修复了 agents.md 中失效的链接和已弃用代码，更新了速查表，并通过经过验证的描述和新的 Azure AI AZD 模板全面改版了示例模板部分。**

#### 新增
- **🤖 AZD AI CLI 覆盖** 涉及 7 个文件（此前仅在第 8 章中提供）：
  - `docs/chapter-01-foundation/azd-basics.md` — 新增“扩展和 AI 命令”部分，介绍 `azd extension`、`azd ai agent init` 和 `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` — 选项 4：`azd ai agent init`，附比较表（模板方案与清单方案）
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` — “Foundry 的 AZD 扩展”和“以代理为先的部署”子部分
  - `docs/chapter-05-multi-agent/README.md` — 快速入门现已展示基于模板和基于清单的两种部署路径
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — 部署部分现已包含 `azd ai agent init` 选项
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` — “用于诊断的 AZD 扩展命令”子部分
  - `resources/cheat-sheet.md` — 新增“AI 和扩展命令”部分，包含 `azd extension`、`azd ai agent init`、`azd mcp` 和 `azd infra generate`
- **📦 新的 AZD AI 示例模板** 位于 `microsoft-foundry-integration.md`：
  - **azure-search-openai-demo-csharp** — .NET RAG 聊天应用，使用 Blazor WebAssembly、Semantic Kernel，并支持语音聊天
  - **azure-search-openai-demo-java** — 使用 Langchain4J 的 Java RAG 聊天应用，提供 ACA/AKS 部署选项
  - **contoso-creative-writer** — 多代理创意写作应用，使用 Azure AI Agent Service、Bing Grounding 和 Prompty
  - **serverless-chat-langchainjs** — 使用 Azure Functions + LangChain.js + Cosmos DB 的无服务器 RAG，并支持通过 Ollama 进行本地开发
  - **chat-with-your-data-solution-accelerator** — 企业级 RAG 加速器，提供管理门户、Teams 集成以及 PostgreSQL/Cosmos DB 选项
  - **azure-ai-travel-agents** — 多代理 MCP 编排参考应用，提供 .NET、Python、Java 和 TypeScript 服务器
  - **azd-ai-starter** — 精简的 Azure AI 基础设施 Bicep 入门模板
  - **🔗 Awesome AZD AI Gallery 链接** — 参考 [awesome-azd AI gallery](https://azure.github.io/awesome-azd/?tags=ai)（80 多个模板）

#### 修复
- **🔗 agents.md 导航**：上一页/下一页链接现已与第 2 章 README 的课程顺序一致（Microsoft Foundry 集成 → 代理 → AI 模型部署）
- **🔗 agents.md 失效链接**：`production-ai-practices.md` 已更正为 `../chapter-08-production/production-ai-practices.md`（3 处）
- **📦 agents.md 已弃用代码**：将 `opencensus` 替换为 `azure-monitor-opentelemetry` + OpenTelemetry SDK
- **🐛 agents.md 无效 API**：将 `max_tokens` 从 `create_agent()` 移至 `create_run()`，作为 `max_completion_tokens`
- **🔢 agents.md 令牌计数**：将粗略的 `len//4` 估算替换为 `tiktoken.encoding_for_model()`
- **azure-search-openai-demo**：将服务从“认知搜索 + App Service”更正为“Azure AI Search + Azure Container Apps”（默认主机于 2024 年 10 月变更）
- **contoso-chat**：更新描述以引用 Azure AI Foundry + Prompty，与仓库的实际标题和技术栈一致

#### 移除
- **ai-document-processing**：移除了无法使用的模板引用（仓库无法作为 AZD 模板公开访问）

#### 改进
- **📝 agents.md 练习**：练习 1 现已显示预期输出和 `azd monitor` 步骤；练习 2 包含完整的 `FunctionTool` 注册代码；练习 3 将含糊的指导替换为具体的 `prepdocs.py` 命令
- **📚 agents.md 资源**：将文档链接更新为当前的 Azure AI Agent Service 文档和快速入门
- **📋 agents.md 后续步骤表**：添加了 AI Workshop Lab 链接，以涵盖完整章节内容

#### 更新的文件
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/coordination-patterns.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `resources/cheat-sheet.md`

---

### [v3.17.0] - 2026-02-05

#### 课程导航增强
**此版本通过增强的表格格式改进了 README.md 章节导航。**

#### 变更
- <strong>课程地图表</strong>：增强了直接课程链接、时长估算和复杂度评级
- <strong>文件夹清理</strong>：移除了多余的旧文件夹（deployment/、getting-started/、pre-deployment/、troubleshooting/）
- <strong>链接验证</strong>：已验证课程地图表中的全部 21 个以上内部链接

### [v3.16.0] - 2026-02-05

#### 产品名称更新
**此版本将产品引用更新为当前的 Microsoft 品牌名称。**

#### 变更
- **Microsoft Foundry → Microsoft Foundry**：已更新所有非翻译文件中的引用
- **Azure AI Agent Service → Foundry Agents**：更新了服务名称，以体现当前品牌名称

#### 更新的文件
- `README.md` - 课程主页
- `changelog.md` - 版本历史
- `course-outline.md` - 课程结构
- `docs/chapter-02-ai-development/agents.md` - AI 代理指南
- `examples/README.md` - 示例文档
- `workshop/README.md` - Workshop 主页
- `workshop/docs/index.md` - Workshop 索引
- `workshop/docs/instructions/*.md` - 所有 Workshop 说明文件

---

### [v3.15.0] - 2026-02-05

#### 重大仓库重组：基于章节的文件夹名称
**此版本将文档重组到专用的章节文件夹中，以便更清晰地导航。**

#### 文件夹重命名
旧文件夹已替换为带章节编号的文件夹：
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- 新增：`docs/chapter-05-multi-agent/`

#### 文件迁移
| 文件 | 来源 | 目标 |
|------|------|---|
| azd-basics.md | getting-started/ | chapter-01-foundation/ |
| installation.md | getting-started/ | chapter-01-foundation/ |
| first-project.md | getting-started/ | chapter-01-foundation/ |
| configuration.md | getting-started/ | chapter-03-configuration/ |
| authsecurity.md | getting-started/ | chapter-03-configuration/ |
| microsoft-foundry-integration.md | microsoft-foundry/ | chapter-02-ai-development/ |
| agents.md | microsoft-foundry/ | chapter-02-ai-development/ |
| ai-model-deployment.md | microsoft-foundry/ | chapter-02-ai-development/ |
| ai-workshop-lab.md | microsoft-foundry/ | chapter-02-ai-development/ |
| production-ai-practices.md | microsoft-foundry/ | chapter-08-production/ |
| deployment-guide.md | deployment/ | chapter-04-infrastructure/ |
| provisioning.md | deployment/ | chapter-04-infrastructure/ |
| 所有预部署文件 | pre-deployment/ | chapter-06-pre-deployment/ |
| 所有故障排除文件 | troubleshooting/ | chapter-07-troubleshooting/ |

#### 新增
- **📚 章节 README 文件**：在每个章节文件夹中创建 README.md，包含：
  - 学习目标和时长
  - 带有描述的课程表
  - 快速入门命令
  - 前往其他章节的导航

#### 变更
- **🔗 更新了所有内部链接**：在所有文档文件中更新了 78 个以上的路径
- **🗺️ 主 README.md**：使用新的章节结构更新了课程地图
- **📝 examples/README.md**：更新了指向章节文件夹的交叉引用

#### 移除
- 旧文件夹结构（getting-started/、microsoft-foundry/、deployment/、pre-deployment/、troubleshooting/、ai-foundry/）

---

### [v3.14.0] - 2026-02-05

#### 仓库重组：章节导航
**此版本新增了章节导航 README 文件（后由 v3.15.0 取代）。**

---

### [v3.13.0] - 2026-02-05

#### 新的 AI 代理指南
**此版本新增了一份全面指南，介绍如何使用 Azure Developer CLI 部署 AI 代理。**

#### 新增
- **🤖 docs/microsoft-foundry/agents.md**：完整指南，涵盖：
  - 什么是 AI 代理，以及它们与聊天机器人的区别
  - 三种快速入门代理模板（Foundry Agents、Prompty、RAG）
  - 代理架构模式（单代理、RAG、多代理）
  - 工具配置和自定义
  - 监视和指标跟踪
  - 成本考量和优化
  - 常见故障排除场景
  - 三个包含成功标准的动手练习

#### 内容结构
- <strong>简介</strong>：面向初学者的代理概念
- <strong>快速入门</strong>：使用 `azd init --template get-started-with-ai-agents` 部署代理
- <strong>架构模式</strong>：代理模式的可视化图表
- <strong>配置</strong>：工具设置和环境变量
- <strong>监视</strong>：Application Insights 集成
- <strong>练习</strong>：循序渐进的动手学习（每项 20-45 分钟）

---

### [v3.12.0] - 2026-02-05

#### DevContainer 环境更新
**此版本使用现代工具和更合适的默认设置更新了开发容器配置，以改善 AZD 学习体验。**

#### 变更
- **🐳 基础映像**：从 `python:3.12-bullseye` 更新为 `python:3.12-bookworm`（最新的 Debian 稳定版）
- **📛 容器名称**：为清晰起见，从“Python 3”重命名为“AZD 初学者指南”

#### 新增
- **🔧 新的 Dev Container 功能**：
  - `azure-cli`，已启用 Bicep 支持
  - `node:20`（AZD 模板使用的 LTS 版本）
  - `github-cli`，用于模板管理
  - `docker-in-docker`，用于容器应用部署

- **🔌 端口转发**：为常见开发场景预先配置端口：
  - 8000（MkDocs 预览）
  - 3000（Web 应用）
  - 5000（Python Flask）
  - 8080（API）

- **🧩 新的 VS Code 扩展**：
  - `ms-python.vscode-pylance` - 增强的 Python IntelliSense
  - `ms-azuretools.vscode-azurefunctions` - Azure Functions 支持
  - `ms-azuretools.vscode-docker` - Docker 支持
  - `ms-azuretools.vscode-bicep` - Bicep 语言支持
  - `ms-azure-devtools.azure-resource-groups` - Azure 资源管理
  - `yzhang.markdown-all-in-one` - Markdown 编辑
  - `DavidAnson.vscode-markdownlint` - Markdown lint
  - `bierner.markdown-mermaid` - Mermaid 图表支持
  - `redhat.vscode-yaml` - YAML 支持（用于 azure.yaml）
  - `eamodio.gitlens` - Git 可视化
  - `mhutchie.git-graph` - Git 历史记录

- **⚙️ VS Code 设置**：添加了 Python 解释器、保存时格式化和删除多余空白的默认设置

- **📦 更新 requirements-dev.txt**：
  - 添加了 MkDocs minify 插件
  - 添加了用于代码质量检查的 pre-commit
  - 添加了 Azure SDK 包（azure-identity、azure-mgmt-resource）

#### 修复
- <strong>创建后命令</strong>：现在会在容器启动时验证 AZD 和 Azure CLI 是否已安装

---

### [v3.11.0] - 2026-02-05

#### 面向初学者的 README 全面改版
**此版本显著改进了 README.md，使其更便于初学者理解，并为 AI 开发者添加了重要资源。**

#### 新增
- **🆚 Azure CLI 与 AZD 对比**：清晰说明何时使用各工具，并提供实用示例
- **🌟 Awesome AZD 链接**：直接链接到社区模板库和贡献资源：
  - [Awesome AZD Gallery](https://azure.github.io/awesome-azd/) - 200 多个可立即部署的模板
  - [提交模板](https://github.com/Azure/awesome-azd/issues) - 社区贡献
- **🎯 快速入门指南**：简化为 3 步的入门部分（安装 → 登录 → 部署）
- **📊 基于经验的导航表**：根据开发者经验清晰指引从何处开始

#### 变更
- **README 结构**：重新组织内容，以便循序渐进地呈现信息——优先展示关键信息
- <strong>简介部分</strong>：重写内容，为完全的初学者解释“`azd up` 的神奇之处”
- <strong>移除重复内容</strong>：删除了重复的故障排除部分
- <strong>故障排除命令</strong>：修复了 `azd logs` 引用，使其使用有效的 `azd monitor --logs`

#### 已修复
- **🔐 身份验证命令**：在 cheat-sheet.md 中添加了 `azd auth login` 和 `azd auth logout`
- <strong>无效命令引用</strong>：从 README 故障排除部分移除了剩余的 `azd logs`

#### 备注
- <strong>范围</strong>：更改应用于主 README.md 和 resources/cheat-sheet.md
- <strong>目标受众</strong>：这些改进专门面向刚接触 AZD 的开发者

---

### [v3.10.0] - 2026-02-05

#### Azure Developer CLI 命令准确性更新
**此版本更正文档中不存在的 AZD 命令，确保所有代码示例都使用有效的 Azure Developer CLI 语法。**

#### 已修复
- **🔧 移除了不存在的 AZD 命令**：全面审查并更正无效命令：
  - `azd logs`（不存在）→ 替换为 `azd monitor --logs` 或 Azure CLI 替代命令
  - `azd service` 子命令（不存在）→ 替换为 `azd show` 和 Azure CLI
  - `azd infra import/export/validate`（不存在）→ 移除或替换为有效的替代命令
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` 标志（不存在）→ 已移除
  - `azd provision --what-if/--rollback` 标志（不存在）→ 已更新为使用 `--preview`
  - `azd config validate`（不存在）→ 替换为 `azd config list`
  - `azd info`、`azd history`、`azd metrics`（不存在）→ 已移除

- **📚 更正命令的文件**：
  - `resources/cheat-sheet.md`：全面重构命令参考
  - `docs/deployment/deployment-guide.md`：修复回滚和部署策略
  - `docs/troubleshooting/debugging.md`：更正日志分析部分
  - `docs/troubleshooting/common-issues.md`：更新故障排除命令
  - `docs/troubleshooting/ai-troubleshooting.md`：修复 AZD 调试部分
  - `docs/getting-started/azd-basics.md`：更正监控命令
  - `docs/getting-started/first-project.md`：更新监控和调试示例
  - `docs/getting-started/installation.md`：修复帮助和版本示例
  - `docs/pre-deployment/application-insights.md`：更正日志查看命令
  - `docs/pre-deployment/coordination-patterns.md`：修复代理调试命令

- **📝 更新了版本参考**：
  - `docs/getting-started/installation.md`：将硬编码的 `1.5.0` 版本更改为通用的 `1.x.x`，并添加了指向发行版本的链接

#### 已更改
- <strong>回滚策略</strong>：更新文档，改为使用基于 Git 的回滚（AZD 没有内置回滚功能）
- <strong>日志查看</strong>：将 `azd logs` 引用替换为 `azd monitor --logs`、`azd monitor --live` 和 Azure CLI 命令
- <strong>性能部分</strong>：移除了不存在的并行/增量部署标志，并提供了有效的替代方案

#### 技术详情
- **有效的 AZD 命令**：`init`、`up`、`auth`、`deploy`、`down`、`provision`、`publish`、`completion`、`config`、`env`、`show`、`version`、`monitor`
- **有效的 azd monitor 标志**：`--live`、`--logs`、`--overview`
- <strong>已移除的功能</strong>：`azd logs`、`azd service`、`azd infra import/export/validate`、`azd history`、`azd metrics`、`azd info`、`azd config validate`

#### 备注
- <strong>验证</strong>：已根据 Azure Developer CLI v1.23.x 验证命令

---

### [v3.9.0] - 2026-02-05

#### 工作坊完成及文档质量更新
**此版本完成了交互式工作坊模块，修复了所有失效的文档链接，并提升了使用 Microsoft AZD 的 AI 开发者所需内容的整体质量。**

#### 新增
- **📝 CONTRIBUTING.md**：新增贡献指南文档，其中包括：
  - 关于如何报告问题和提出更改的明确说明
  - 新内容的文档标准
  - 代码示例指南和提交消息规范
  - 社区参与信息

#### 已完成
- **🎯 工作坊模块 7（总结）**：已全面完成总结模块，其中包括：
  - 工作坊成果的全面总结
  - 涵盖 AZD、模板和 Microsoft Foundry 的关键概念掌握部分
  - 后续学习旅程建议
  - 含难度评级的工作坊挑战练习
  - 社区反馈和支持链接

- **📚 工作坊模块 3（拆解）**：更新学习目标，包括：
  - 启用带 MCP 服务器的 GitHub Copilot 的指南
  - AZD 模板文件夹结构的理解
  - 基础设施即代码（Bicep）组织模式
  - 动手实验说明

- **🔧 工作坊模块 6（拆除）**：已完成以下内容：
  - 资源清理和成本管理目标
  - 使用 `azd down` 安全取消预配基础设施
  - 软删除认知服务的恢复指南
  - GitHub Copilot 和 Azure 门户的额外探索提示

#### 已修复
- **🔗 修复失效链接**：解决了 15 个以上失效的内部文档链接：
  - `docs/ai-foundry/ai-model-deployment.md`：修复指向 microsoft-foundry-integration.md 的路径
  - `docs/troubleshooting/ai-troubleshooting.md`：更正 ai-model-deployment.md 和 production-ai-practices.md 的路径
  - `docs/getting-started/first-project.md`：将不存在的 cicd-integration.md 替换为 deployment-guide.md
  - `examples/retail-scenario.md`：修复 FAQ 和故障排除指南路径
  - `examples/container-app/microservices/README.md`：更正课程主页和部署指南路径
  - `resources/faq.md` 和 `resources/glossary.md`：更新 AI 章节引用
  - `course-outline.md`：修复讲师指南和 AI 工作坊实验引用

- **📅 工作坊状态横幅**：将状态从“建设中”更新为正在进行的工作坊，并添加 2026 年 2 月日期

- **🔗 工作坊导航**：修复工作坊 README.md 中失效的导航链接，这些链接指向不存在的 lab-1-azd-basics 文件夹

#### 已更改
- <strong>工作坊介绍</strong>：移除了“建设中”警告，工作坊现已完成并可供使用
- <strong>导航一致性</strong>：确保所有工作坊模块都具有适当的模块间导航
- <strong>学习路径引用</strong>：更新章节交叉引用，使其使用正确的 microsoft-foundry 路径

#### 已验证
- ✅ 所有英文 Markdown 文件的内部链接均有效
- ✅ 工作坊模块 0-7 均已完成，并包含学习目标
- ✅ 章节和模块之间的导航运行正常
- ✅ 内容适合使用 Microsoft AZD 的 AI 开发者
- ✅ 始终保持面向初学者的语言和结构
- ✅ CONTRIBUTING.md 为社区贡献者提供了明确指南

#### 技术实现
- <strong>链接验证</strong>：自动化 PowerShell 脚本验证了所有 .md 内部链接
- <strong>内容审查</strong>：人工审查工作坊的完整性和对初学者的适用性
- <strong>导航系统</strong>：采用一致的章节和模块导航模式

#### 备注
- <strong>范围</strong>：更改仅应用于英文文档
- <strong>翻译</strong>：此版本未更新翻译文件夹（稍后将通过自动翻译同步）
- <strong>工作坊时长</strong>：完整工作坊现可提供 3-4 小时的动手学习

---

### [v3.8.0] - 2025-11-19

#### 高级文档：监控、安全和多代理模式
**此版本新增了有关 Application Insights 集成、身份验证模式和生产部署多代理协调的全面 A 级课程。**

#### 新增
- **📊 Application Insights 集成课程**：位于 `docs/pre-deployment/application-insights.md`：
  - 专注于 AZD 并支持自动预配的部署
  - 完整的 Application Insights + Log Analytics Bicep 模板
  - 带自定义遥测的可运行 Python 应用程序（1,200 多行）
  - AI/LLM 监控模式（Microsoft Foundry Models 令牌/成本跟踪）
  - 6 个 Mermaid 图表（架构、分布式跟踪、遥测流）
  - 3 个动手练习（警报、仪表板、AI 监控）
  - Kusto 查询示例和成本优化策略
  - 实时指标流和实时调试
  - 40-50 分钟学习时间，涵盖可用于生产环境的模式

- **🔐 身份验证与安全模式课程**：位于 `docs/getting-started/authsecurity.md`：
  - 3 种身份验证模式（连接字符串、Key Vault、托管标识）
  - 用于安全部署的完整 Bicep 基础设施模板
  - 集成 Azure SDK 的 Node.js 应用程序代码
  - 3 个完整练习（启用托管标识、用户分配的标识、Key Vault 轮换）
  - 安全最佳实践和 RBAC 配置
  - 故障排除指南和成本分析
  - 可用于生产环境的无密码身份验证模式

- **🤖 多代理协调模式课程**：位于 `docs/pre-deployment/coordination-patterns.md`：
  - 5 种协调模式（顺序、并行、分层、事件驱动、共识）
  - 完整的协调器服务实现（Python/Flask，1,500 多行）
  - 3 个专用代理实现（研究、撰写、编辑）
  - 用于消息队列的 Service Bus 集成
  - 用于分布式系统的 Cosmos DB 状态管理
  - 展示代理交互的 6 个 Mermaid 图表
  - 3 个高级练习（超时处理、重试逻辑、断路器）
  - 成本明细（每月 240-565 美元）及优化策略
  - 用于监控的 Application Insights 集成

#### 增强
- <strong>部署前章节</strong>：现已包含全面的监控和协调模式
- <strong>入门章节</strong>：新增专业身份验证模式
- <strong>生产就绪</strong>：全面涵盖从安全到可观测性的内容
- <strong>课程大纲</strong>：已更新，引用第 3 章和第 6 章的新课程

#### 已更改
- <strong>学习进阶</strong>：更好地将安全和监控融入整个课程
- <strong>文档质量</strong>：新课程始终达到 A 级标准（95-97%）
- <strong>生产模式</strong>：全面涵盖企业部署的端到端内容

#### 改进
- <strong>开发者体验</strong>：提供从开发到生产监控的清晰路径
- <strong>安全标准</strong>：提供身份验证和机密管理的专业模式
- <strong>可观测性</strong>：完整集成 Application Insights 与 AZD
- **AI 工作负载**：针对 Microsoft Foundry Models 和多代理系统的专用监控

#### 已验证
- ✅ 所有课程均包含完整的可运行代码（而非代码片段）
- ✅ 用于直观学习的 Mermaid 图表（3 个课程共 19 个）
- ✅ 包含验证步骤的动手练习（共 9 个）
- ✅ 可通过 `azd up` 部署的生产就绪 Bicep 模板
- ✅ 成本分析和优化策略
- ✅ 故障排除指南和最佳实践
- ✅ 带验证命令的知识检查点

#### 文档评分结果
- **docs/pre-deployment/application-insights.md**：- 全面的监控指南
- **docs/getting-started/authsecurity.md**：- 专业安全模式
- **docs/pre-deployment/coordination-patterns.md**：- 高级多代理架构
- <strong>整体新增内容</strong>：- 始终保持高质量标准

#### 技术实现
- **Application Insights**：Log Analytics + 自定义遥测 + 分布式跟踪
- <strong>身份验证</strong>：托管标识 + Key Vault + RBAC 模式
- <strong>多代理</strong>：Service Bus + Cosmos DB + Container Apps + 编排
- <strong>监控</strong>：实时指标 + Kusto 查询 + 警报 + 仪表板
- <strong>成本管理</strong>：采样策略、保留策略、预算控制

### [v3.7.0] - 2025-11-19

#### 文档质量改进和全新的 Microsoft Foundry Models 示例
**此版本提升了整个代码库的文档质量，并新增了一个完整的 Microsoft Foundry Models 部署示例，其中包含 gpt-4.1 聊天界面。**

#### 新增
- **🤖 Microsoft Foundry Models 聊天示例**：在 `examples/azure-openai-chat/` 中提供完整的 gpt-4.1 部署和可运行实现：
  - 完整的 Microsoft Foundry Models 基础设施（gpt-4.1 模型部署）
  - 带对话历史记录的 Python 命令行聊天界面
  - 用于安全存储 API 密钥的 Key Vault 集成
  - 令牌使用量跟踪和成本估算
  - 速率限制和错误处理
  - 全面的 README，包含 35-45 分钟的部署指南
  - 11 个生产就绪文件（Bicep 模板、Python 应用、配置）
- **📚 文档练习**：在配置指南中添加了动手练习：
  - 练习 1：多环境配置（15 分钟）
  - 练习 2：机密管理实践（10 分钟）
  - 明确的成功标准和验证步骤
- **✅ 部署验证**：在部署指南中添加了验证部分：
  - 运行状况检查步骤
  - 成功标准检查清单
  - 所有部署命令的预期输出
  - 故障排除速查参考

#### 增强
- **examples/README.md**：质量提升至 A 级（93%）：
  - 在所有相关部分添加了 azure-openai-chat
  - 将本地示例数量从 3 个更新为 4 个
  - 添加到 AI 应用示例表
  - 集成到中级用户快速入门部分
  - 添加到 Microsoft Foundry 模板部分
  - 更新了比较矩阵和技术发现部分
- <strong>文档质量</strong>: 有所提升，达到 B+ (87%) → A- (92%) ，覆盖文档文件夹：
  - 为关键命令示例添加预期输出
  - 为配置变更添加验证步骤
  - 通过实践练习增强动手学习体验

#### 变更
- <strong>学习进阶</strong>: 更好地将 AI 示例融入中级学习者的学习内容
- <strong>文档结构</strong>: 提供结果明确、可执行性更强的练习
- <strong>验证流程</strong>: 为关键工作流添加明确的成功标准

#### 改进
- <strong>开发者体验</strong>: Microsoft Foundry Models 部署现在需要 35–45 分钟 (复杂替代方案则需要 60–90 分钟)
- <strong>成本透明度</strong>: 明确的成本估算 ($50-200/月) 适用于 Microsoft Foundry Models 示例
- <strong>学习路径</strong>: AI 开发者可通过 azure-openai-chat 明确找到入门入口
- <strong>文档标准</strong>: 统一的预期输出和验证步骤

#### 已验证
- ✅ Microsoft Foundry Models 示例功能完整，可正常运行 `azd up`
- ✅ 所有 11 个实现文件的语法均正确
- ✅ README 说明与实际部署体验一致
- ✅ 已更新 8 个以上位置的文档链接
- ✅ 示例索引准确反映 4 个本地示例
- ✅ 表格中没有重复的外部链接
- ✅ 所有导航引用均正确

#### 技术实现
- **Microsoft Foundry Models 架构**: gpt-4.1 + Key Vault + Container Apps 模式
- <strong>安全性</strong>: 支持托管标识，机密信息存储在 Key Vault 中
- <strong>监控</strong>: 集成 Application Insights
- <strong>成本管理</strong>: 令牌跟踪和使用优化
- <strong>部署</strong>: 单条 `azd up` 命令即可完成完整设置

### [v3.6.0] - 2025-11-19

#### 重大更新：Container App 部署示例
**此版本使用 Azure Developer CLI (AZD)，推出全面且可用于生产环境的容器应用部署示例，并提供完整文档并将其整合到学习路径中.**

#### 新增
- **🚀 Container App 示例**: 新增本地示例，位于 `examples/container-app/`:
  - [主指南](examples/container-app/README.md)：全面概述容器化部署、快速入门、生产环境和高级模式
  - [简单 Flask API](../../examples/container-app/simple-flask-api)：适合初学者的 REST API，支持缩容至零、运行状况探测、监控和故障排除
  - [微服务架构](../../examples/container-app/microservices)：适用于生产环境的多服务部署 (API Gateway、Product、Order、User、Notification)、异步消息、Service Bus、Cosmos DB、Azure SQL、分布式跟踪、蓝绿/金丝雀部署
- <strong>最佳实践</strong>: 容器化工作负载的安全性、监控、成本优化和 CI/CD 指南
- <strong>代码示例</strong>: 完整 `azure.yaml`、Bicep 模板和多语言服务实现 (Python、Node.js、C#、Go)
- <strong>测试与故障排除</strong>: 端到端测试场景、监控命令和故障排除指南

#### 变更
- **README.md**: 已更新，在“本地示例 - 容器应用”下展示并链接新的容器应用示例
- **examples/README.md**: 已更新，重点介绍容器应用示例、添加比较矩阵条目并更新技术/架构引用
- <strong>课程大纲与学习指南</strong>: 已更新，在相关章节中引用新的容器应用示例和部署模式

#### 已验证
- ✅ 所有新示例均可部署，使用 `azd up` 并遵循最佳实践
- ✅ 已更新文档交叉链接和导航
- ✅ 示例涵盖从初学者到高级的场景，包括生产环境微服务

#### 说明
- <strong>范围</strong>: 仅限英文文档和示例
- <strong>后续步骤</strong>: 在未来版本中增加更多高级容器模式和 CI/CD 自动化

### [v3.5.0] - 2025-11-19

#### 产品重新命名：Microsoft Foundry
**此版本将所有英文文档中的产品名称从“Microsoft Foundry”全面更改为“Microsoft Foundry”，以反映 Microsoft 的官方重新命名.**

#### 变更
- **🔄 产品名称更新**: 将“Microsoft Foundry”全面重新命名为“Microsoft Foundry”
  - 已更新英文文档中的所有引用，位于 `docs/` 文件夹
  - 已重命名文件夹： `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - 已重命名文件： `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - 总计：在 7 个文档文件中更新了 23 处内容引用

- **📁 文件夹结构变更**:
  - `docs/ai-foundry/` 重命名为 `docs/microsoft-foundry/`
  - 已更新所有交叉引用，以反映新的文件夹结构
  - 已验证所有文档中的导航链接

- **📄 文件重命名**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - 已更新所有内部链接，使其指向新文件名

#### 已更新的文件
- <strong>章节文档</strong> (7 个文件):
  - `docs/microsoft-foundry/ai-model-deployment.md` - 更新了 3 个导航链接
  - `docs/microsoft-foundry/ai-workshop-lab.md` - 更新了 4 处产品名称引用
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - 已使用 Microsoft Foundry (（此前更新中已处理）)
  - `docs/microsoft-foundry/production-ai-practices.md` - 更新了 3 处引用 (概述、社区反馈、文档)
  - `docs/getting-started/azd-basics.md` - 更新了 4 个交叉引用链接
  - `docs/getting-started/first-project.md` - 更新了 2 个章节导航链接
  - `docs/getting-started/installation.md` - 更新了 2 个下一章链接
  - `docs/troubleshooting/ai-troubleshooting.md` - 更新了 3 处引用 (导航、Discord 社区)
  - `docs/troubleshooting/common-issues.md` - 更新了 1 个导航链接
  - `docs/troubleshooting/debugging.md` - 更新了 1 个导航链接

- <strong>课程结构文件</strong> (2 个文件):
  - `README.md` - 更新了 17 处引用 (课程概述、章节标题、模板部分、社区见解)
  - `course-outline.md` - 更新了 14 处引用 (概述、学习目标、章节资源)

#### 已验证
- ✅ 英文文档中不再包含任何“ai-foundry”文件夹路径引用
- ✅ 英文文档中不再包含任何“Microsoft Foundry”产品名称引用
- ✅ 新文件夹结构中的所有导航链接均可正常使用
- ✅ 文件和文件夹均已成功重命名
- ✅ 已验证章节间的交叉引用

#### 说明
- <strong>范围</strong>: 更改仅应用于英文文档中的 `docs/` 文件夹
- <strong>翻译</strong>: 翻译文件夹 (`translations/`) 此版本未更新
- <strong>研讨会</strong>: 研讨会材料 (`workshop/`) 此版本未更新
- <strong>示例</strong>: 示例文件可能仍引用旧名称 (将在未来更新中处理)
- <strong>外部链接</strong>: 外部 URL 和 GitHub 仓库引用保持不变

#### 贡献者迁移指南
如果你的本地分支或文档引用了旧结构：
1. 更新文件夹引用： `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. 更新文件引用： `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. 替换产品名称：“Microsoft Foundry” → “Microsoft Foundry”
4. 验证所有内部文档链接仍可正常使用

---

### [v3.4.0] - 2025-10-24

#### 基础设施预览和验证增强
**此版本全面支持 Azure Developer CLI 的新预览功能，并改善研讨会用户体验.**

#### 新增
- **🧪 azd provision --preview 功能文档**: 全面介绍新的基础设施预览功能
  - 备忘单中的命令参考和用法示例
  - 在配置指南中详细介绍集成方式、用例和优势
  - 集成部署前检查，以便更安全地验证部署
  - 更新入门指南，采用安全优先的部署实践
- **🚧 研讨会状态横幅**: 专业的 HTML 横幅，用于指示研讨会的开发状态
  - 采用渐变设计和施工标识，让用户清楚了解相关信息
  - 显示最后更新时间，确保信息透明
  - 适配各种设备的响应式移动端设计

#### 增强
- <strong>基础设施安全</strong>: 在整个部署文档中集成预览功能
- <strong>部署前验证</strong>: 自动化脚本现在包含基础设施预览测试
- <strong>开发者工作流</strong>: 更新命令序列，将预览纳入最佳实践
- <strong>研讨会体验</strong>: 向用户清楚说明内容的开发状态和预期

#### 变更
- <strong>部署最佳实践</strong>: 现在推荐优先预览的工作流
- <strong>文档流程</strong>: 将基础设施验证提前至学习流程的早期阶段
- <strong>研讨会展示</strong>: 通过清晰的开发时间线进行专业的状态沟通

#### 改进
- <strong>安全优先的方法</strong>: 现在可在部署前验证基础设施变更
- <strong>团队协作</strong>: 可分享预览结果以供审查和批准
- <strong>成本意识</strong>: 在预配资源之前更好地了解成本
- <strong>风险缓解</strong>: 通过提前验证减少部署失败

#### 技术实现
- <strong>多文档集成</strong>: 在 4 个关键文件中记录预览功能
- <strong>命令模式</strong>: 整个文档中保持语法和示例一致
- <strong>集成最佳实践</strong>: 将预览纳入验证工作流和脚本
- <strong>视觉指示</strong>: 清晰标注“新增”功能，便于发现

#### 研讨会基础设施
- <strong>状态沟通</strong>: 采用渐变样式的专业 HTML 横幅
- <strong>用户体验</strong>: 清晰的开发状态说明可避免产生困惑
- <strong>专业展示</strong>: 在明确说明预期的同时维护仓库的可信度
- <strong>时间线透明度</strong>: 标注 2025 年 10 月的最后更新时间，确保责任明确

### [v3.3.0] - 2025-09-24

#### 增强的研讨会材料和交互式学习体验
**此版本推出全面的研讨会材料，包括基于浏览器的交互式指南和结构化学习路径.**

#### 新增
- **🎥 交互式研讨会指南**: 基于浏览器的研讨会体验，支持 MkDocs 预览功能
- **📝 结构化研讨会说明**: 从探索到自定义的 7 步引导式学习路径
  - 0-Introduction：研讨会概述和设置
  - 1-Select-AI-Template：模板探索和选择流程
  - 2-Validate-AI-Template：部署和验证流程
  - 3-Deconstruct-AI-Template：了解模板架构
  - 4-Configure-AI-Template：配置和自定义
  - 5-Customize-AI-Template：高级修改和迭代
  - 6-Teardown-Infrastructure：清理和资源管理
  - 7-Wrap-up：总结和后续步骤
- **🛠研讨会工具**: 配置 MkDocs 并使用 Material 主题，打造更优质的学习体验
- **🎯 动手学习路径**: 三步方法 (探索 → 部署 → 自定义)
- **📱 GitHub Codespaces 集成**: 无缝设置开发环境

#### 增强
- **AI 研讨会实验室**: 扩展为全面的 2–3 小时结构化学习体验
- <strong>研讨会文档</strong>: 提供专业展示，包含导航和视觉辅助内容
- <strong>学习进阶</strong>: 从选择模板到部署生产环境，提供清晰的分步指导
- <strong>开发者体验</strong>: 集成工具，简化开发工作流

#### 改进
- <strong>易用性</strong>: 基于浏览器的界面，支持搜索、复制和主题切换
- <strong>自主学习</strong>: 灵活的研讨会结构，适应不同的学习速度
- <strong>实践应用</strong>: 真实场景中的 AI 模板部署案例
- <strong>社区集成</strong>: 集成 Discord，为研讨会提供支持并促进协作

#### 研讨会功能
- <strong>内置搜索</strong>: 快速搜索关键词和课程内容
- <strong>复制代码块</strong>: 所有代码示例均支持悬停复制
- <strong>主题切换</strong>: 深色/支持浅色模式，满足不同偏好
- <strong>视觉素材</strong>: 通过屏幕截图和示意图加深理解
- <strong>帮助集成</strong>: 直接访问 Discord，获取社区支持

### [v3.2.0] - 2025-09-17

#### 重大导航重组与基于章节的学习体系
**此版本在整个仓库中引入全面的章节式学习结构，并增强导航体验.**

#### 新增
- **📚 基于章节的学习体系**: 将整个课程重组为 8 个循序渐进的学习章节
  - 第 1 章：基础与快速入门 (⭐ - 30–45 分钟)
  - 第 2 章：AI 优先开发 (⭐⭐ - 1–2 小时)
  - 第 3 章：配置与身份验证 (⭐⭐ - 45–60 分钟)
  - 第 4 章：基础设施即代码与部署 (⭐⭐⭐ - 1–1.5 小时)
  - 第 5 章：多智能体 AI 解决方案 (⭐⭐⭐⭐ - 2–3 小时)
  - 第 6 章：部署前验证与规划 (⭐⭐ - 1 小时)
  - 第 7 章：故障排除与调试 (⭐⭐ - 1–1.5 小时)
  - 第 8 章：生产环境与企业级模式 (⭐⭐⭐⭐ - 2–3 小时)
- **📚 全面的导航系统**: 所有文档均采用一致的导航页眉和页脚
- **🎯 进度跟踪**: 课程完成清单和学习验证系统
- **🗺学习路径指引**: 为不同经验水平和目标提供清晰的入门入口
- **🔗 交叉引用导航**: 清晰链接相关章节和先修内容

#### 增强
- **README 结构**: 改造成基于章节组织的结构化学习平台
- <strong>文档导航</strong>: 每个页面现在都包含章节背景和进度指引
- <strong>模板组织</strong>: 将示例和模板对应到适当的学习章节
- <strong>资源集成</strong>: 将备忘单、常见问题解答和学习指南关联到相关章节
- <strong>研讨会集成</strong>: 将动手实验室对应到多个章节的学习目标

#### 变更
- <strong>学习进度</strong>：从线性文档转变为灵活的基于章节的学习
- <strong>配置位置</strong>：将配置指南调整至第 3 章，以优化学习流程
- **AI 内容集成**：在整个学习过程中更好地集成 AI 专属内容
- <strong>生产环境内容</strong>：将高级模式整合到第 8 章，供企业学习者学习

#### 改进
- <strong>用户体验</strong>：提供清晰的导航面包屑和章节进度指示
- <strong>无障碍性</strong>：采用一致的导航模式，便于浏览课程
- <strong>专业呈现</strong>：采用适用于学术和企业培训的大学式课程结构
- <strong>学习效率</strong>：通过改进组织结构，缩短查找相关内容所需的时间

#### 技术实现
- <strong>导航标题</strong>：在 40 多个文档文件中统一章节导航
- <strong>页脚导航</strong>：提供一致的进度指引和章节完成指示
- <strong>交叉链接</strong>：构建全面的内部链接系统，以连接相关概念
- <strong>章节映射</strong>：将模板和示例与学习目标清晰关联

#### 学习指南增强
- **📚 全面的学习目标**：重构学习指南，使其与 8 章体系保持一致
- **🎯 基于章节的评估**：每章都包含特定的学习目标和实践练习
- **📋 进度跟踪**：提供包含可衡量成果和完成清单的每周学习计划
- **❓ 评估问题**：每章都提供知识验证问题和专业成果
- **🛠️ 实践练习**：通过动手活动体验真实部署场景和故障排除
- **📊 技能进阶**：清晰展示从基本概念到企业模式的进阶过程，并侧重职业发展
- **🎓 认证框架**：提供专业发展成果和社区认可体系
- **⏱️ 时间线管理**：提供结构化的 10 周学习计划，并验证各个里程碑

### [v3.1.0] - 2025-09-17

#### 增强多智能体 AI 解决方案
**此版本通过改进智能体命名和增强文档，优化了多智能体零售解决方案。**

#### 变更
- <strong>多智能体术语</strong>：在整个零售多智能体解决方案中，将“Cora agent”替换为“Customer agent”，以便于理解
- <strong>智能体架构</strong>：更新所有文档、ARM 模板和代码示例，统一使用“Customer agent”命名
- <strong>配置示例</strong>：采用更新后的命名约定，改进智能体配置模式
- <strong>文档一致性</strong>：确保所有引用都使用专业且描述明确的智能体名称

#### 增强
- **ARM 模板包**：更新 retail-multiagent-arm-template，加入 Customer agent 引用
- <strong>架构图</strong>：更新 Mermaid 图表，采用新的智能体命名
- <strong>代码示例</strong>：Python 类和实现示例现已使用 CustomerAgent 命名
- <strong>环境变量</strong>：更新所有部署脚本，使其遵循 CUSTOMER_AGENT_NAME 约定

#### 改进
- <strong>开发者体验</strong>：在文档中更清晰地说明智能体的角色和职责
- <strong>生产就绪性</strong>：更好地遵循企业命名约定
- <strong>学习材料</strong>：采用更直观的智能体命名，便于教学
- <strong>模板易用性</strong>：简化对智能体功能和部署模式的理解

#### 技术细节
- 更新 Mermaid 架构图，加入 CustomerAgent 引用
- 在 Python 示例中，将 CoraAgent 类名替换为 CustomerAgent
- 修改 ARM 模板 JSON 配置，使用“customer”智能体类型
- 将环境变量从 CORA_AGENT_* 模式更新为 CUSTOMER_AGENT_* 模式
- 更新所有部署命令和容器配置

### [v3.0.0] - 2025-09-12

#### 重大变更 - 聚焦 AI 开发者并集成 Microsoft Foundry
**此版本将存储库转变为全面的 AI 学习资源，并集成 Microsoft Foundry。**

#### 新增
- **🤖 AI 优先学习路径**：全面重构，优先面向 AI 开发者和工程师
- **Microsoft Foundry 集成指南**：提供将 AZD 与 Microsoft Foundry 服务连接的完整文档
- **AI 模型部署模式**：详细介绍模型选择、配置和生产部署策略
- **AI 研讨会实验**：提供 2-3 小时的动手研讨会，指导将 AI 应用转换为可通过 AZD 部署的解决方案
- **生产环境 AI 最佳实践**：提供可用于企业的模式，用于扩展、监控和保护 AI 工作负载
- **AI 专属故障排除指南**：全面介绍 Microsoft Foundry Models、Cognitive Services 和 AI 部署问题的故障排除方法
- **AI 模板库**：精选 Microsoft Foundry 模板，并标注复杂度评级
- <strong>研讨会材料</strong>：提供完整的研讨会结构，包括动手实验和参考材料

#### 增强
- **README 结构**：聚焦 AI 开发者，并纳入 Microsoft Foundry Discord 中 45% 的社区兴趣数据
- <strong>学习路径</strong>：除面向学生和 DevOps 工程师的传统路径外，还提供专为 AI 开发者设计的学习旅程
- <strong>模板推荐</strong>：精选 AI 模板，包括 azure-search-openai-demo、contoso-chat 和 openai-chat-app-quickstart
- <strong>社区集成</strong>：增强 Discord 社区支持，新增 AI 专属频道和讨论

#### 安全与生产环境重点
- <strong>托管标识模式</strong>：提供 AI 专属身份验证和安全配置
- <strong>成本优化</strong>：跟踪令牌用量，并为 AI 工作负载提供预算控制
- <strong>多区域部署</strong>：提供全球部署 AI 应用的策略
- <strong>性能监控</strong>：提供 AI 专属指标，并集成 Application Insights

#### 文档质量
- <strong>线性课程结构</strong>：按逻辑顺序从入门到高级 AI 部署模式逐步学习
- **已验证的 URL**：已验证所有外部存储库链接，确保其可访问
- <strong>完整参考资料</strong>：已验证所有内部文档链接，确保其有效
- <strong>生产就绪</strong>：提供包含真实示例的企业部署模式

### [v2.0.0] - 2025-09-09

#### 重大变更 - 存储库重构与专业化增强
**此版本对存储库结构和内容呈现进行了重大改版。**

#### 新增
- <strong>结构化学习框架</strong>：所有文档页面现均包含简介、学习目标和学习成果部分
- <strong>导航系统</strong>：在所有文档中添加“上一课/下一课”链接，引导学习者循序渐进
- <strong>学习指南</strong>：提供全面的 study-guide.md，其中包含学习目标、练习和评估材料
- <strong>专业呈现</strong>：移除所有表情符号图标，以提升无障碍性和专业外观
- <strong>增强的内容结构</strong>：改进学习材料的组织和流程

#### 变更
- <strong>文档格式</strong>：统一所有文档，采用一致的学习导向结构
- <strong>导航流程</strong>：为所有学习材料实现符合逻辑的学习顺序
- <strong>内容呈现</strong>：移除装饰元素，改用清晰、专业的格式
- <strong>链接结构</strong>：更新所有内部链接，以支持新的导航系统

#### 改进
- <strong>无障碍性</strong>：移除对表情符号的依赖，以提高与屏幕阅读器的兼容性
- <strong>专业外观</strong>：采用简洁的学术风格呈现方式，适用于企业学习
- <strong>学习体验</strong>：采用结构化方法，为每节课明确列出目标和成果
- <strong>内容组织</strong>：改进逻辑流程，并加强相关主题之间的联系

### [v1.0.0] - 2025-09-09

#### 初始版本 - 全面的 AZD 学习存储库

#### 新增
- <strong>核心文档结构</strong>
  - 完整的入门指南系列
  - 全面的部署和预配文档
  - 详细的故障排除资源和调试指南
  - 部署前验证工具和流程

- <strong>入门模块</strong>
  - AZD 基础知识：核心概念和术语
  - 安装指南：针对特定平台的设置说明
  - 配置指南：环境设置和身份验证
  - 第一个项目教程：循序渐进的动手学习

- <strong>部署和预配模块</strong>
  - 部署指南：完整的工作流文档
  - 预配指南：使用 Bicep 实现基础设施即代码
  - 生产部署最佳实践
  - 多服务架构模式

- <strong>部署前验证模块</strong>
  - 容量规划：验证 Azure 资源的可用性
  - SKU 选择：全面介绍服务层级
  - 飞行前检查：自动验证脚本（PowerShell 和 Bash）
  - 成本估算和预算规划工具

- <strong>故障排除模块</strong>
  - 常见问题：经常遇到的问题及其解决方案
  - 调试指南：系统化的故障排除方法
  - 高级诊断技术和工具
  - 性能监控和优化

- <strong>资源和参考资料</strong>
  - 命令速查表：常用命令的快速参考
  - 术语表：全面的术语和缩略语释义
  - 常见问题解答：常见问题的详细解答
  - 外部资源链接和社区交流渠道

- <strong>示例和模板</strong>
  - 简单 Web 应用示例
  - 静态网站部署模板
  - 容器应用配置
  - 数据库集成模式
  - 微服务架构示例
  - 无服务器函数实现

#### 功能
- <strong>多平台支持</strong>：提供适用于 Windows、macOS 和 Linux 的安装与配置指南
- <strong>适合多种技能水平</strong>：内容适用于从学生到专业开发者的各类读者
- <strong>注重实践</strong>：提供动手示例和真实场景
- <strong>全面覆盖</strong>：从基本概念到高级企业模式
- <strong>安全优先方法</strong>：在整个内容中融入安全最佳实践
- <strong>成本优化</strong>：提供经济高效的部署和资源管理指南

#### 文档质量
- <strong>详细的代码示例</strong>：实用且经过测试的代码示例
- <strong>分步说明</strong>：清晰且可操作的指导
- <strong>全面的错误处理</strong>：针对常见问题的故障排除说明
- <strong>融入最佳实践</strong>：行业标准和建议
- <strong>版本兼容性</strong>：与最新的 Azure 服务和 azd 功能保持同步

## 未来增强计划

### 版本 3.1.0（计划中）
#### AI 平台扩展
- <strong>多模型支持</strong>：提供 Hugging Face、Azure Machine Learning 和自定义模型的集成模式
- **AI 智能体框架**：提供 LangChain、Semantic Kernel 和 AutoGen 部署模板
- **高级 RAG 模式**：提供 Azure AI Search 以外的向量数据库选项（Pinecone、Weaviate 等）
- **AI 可观测性**：增强对模型性能、令牌用量和响应质量的监控

#### 开发者体验
- **VS Code 扩展**：集成 AZD + Microsoft Foundry 开发体验
- **GitHub Copilot 集成**：借助 AI 辅助生成 AZD 模板
- <strong>交互式教程</strong>：通过自动验证的动手编码练习学习 AI 场景
- <strong>视频内容</strong>：为偏好视觉学习的学习者提供 AI 部署相关的补充视频教程

### 版本 4.0.0（计划中）
#### 企业 AI 模式
- <strong>治理框架</strong>：AI 模型治理、合规性和审计跟踪
- **多租户 AI**：为多个客户提供隔离式 AI 服务的模式
- **边缘 AI 部署**：与 Azure IoT Edge 和容器实例集成
- **混合云 AI**：适用于 AI 工作负载的多云和混合部署模式

#### 高级功能
- **AI 管道自动化**：与 Azure Machine Learning 管道集成，实现 MLOps
- <strong>高级安全性</strong>：零信任模式、专用终结点和高级威胁防护
- <strong>性能优化</strong>：针对高吞吐量 AI 应用的高级调优和扩展策略
- <strong>全球分发</strong>：适用于 AI 应用的内容分发和边缘缓存模式

### 版本 3.0.0（计划中）- 已由当前版本取代
#### 拟议新增内容 - 现已在 v3.0.0 中实现
- ✅ **AI 聚焦内容**：全面集成 Microsoft Foundry（已完成）
- ✅ <strong>交互式教程</strong>：AI 动手研讨会实验（已完成）
- ✅ <strong>高级安全模块</strong>：AI 专属安全模式（已完成）
- ✅ <strong>性能优化</strong>：AI 工作负载调优策略（已完成）

### 版本 2.1.0（计划中）- 已在 v3.0.0 中部分实现
#### 次要增强 - 部分内容已在当前版本中完成
- ✅ <strong>更多示例</strong>：聚焦 AI 的部署场景（已完成）
- ✅ <strong>扩展常见问题解答</strong>：AI 专属问题和故障排除（已完成）
- <strong>工具集成</strong>：增强 IDE 和编辑器集成指南
- ✅ <strong>监控扩展</strong>：AI 专属监控和警报模式（已完成）

#### 仍计划在未来版本中推出
- <strong>适合移动设备的文档</strong>：采用响应式设计，方便在移动设备上学习
- <strong>离线访问</strong>：可下载的文档包
- **增强的 IDE 集成**：适用于 AZD + AI 工作流的 VS Code 扩展
- <strong>社区仪表板</strong>：实时社区指标和贡献跟踪

## 为变更日志做贡献

### 报告变更
为此存储库做出贡献时，请确保变更日志条目包含：

1. <strong>版本号</strong>：遵循语义化版本规范（major.minor.patch）
2. <strong>日期</strong>：以 YYYY-MM-DD 格式填写发布或更新日期
3. <strong>类别</strong>：新增、变更、弃用、移除、修复、安全
4. <strong>清晰描述</strong>：简洁说明变更内容
5. <strong>影响评估</strong>：说明变更对现有用户的影响

### 变更类别

#### 新增
- 新功能、文档章节或功能
- 新示例、模板或学习资源
- 其他工具、脚本或实用程序

#### 变更
- 修改现有功能或文档
- 为提高清晰度或准确性而进行的更新
- 调整内容或组织结构

#### 弃用
- 正在逐步淘汰的功能或方法
- 计划移除的文档章节
- 已有更好替代方案的方法

#### 移除
- 不再相关的功能、文档或示例
- 过时的信息或已弃用的方法
- 冗余或已整合的内容

#### 修复
- 修正文档或代码中的错误
- 解决已报告的问题或故障
- 提高准确性或功能

#### 安全
- 与安全相关的改进或修复
- 更新安全最佳实践
- 修复安全漏洞

### 语义化版本规范指南

#### 主版本（X.0.0）
- 需要用户采取行动的重大更改
- 内容或组织结构的重大调整
- 改变基本方法或方法论的更改

#### 次要版本 (X.Y.0)
- 新功能或新增内容
- 保持向后兼容性的增强
- 补充示例、工具或资源

#### 补丁版本 (X.Y.Z)
- 错误修复和更正
- 对现有内容的小幅改进
- 澄清和小幅增强

## 社区反馈与建议

我们积极鼓励社区提供反馈，以改进此学习资源：

### 如何提供反馈
- **GitHub Issues**：报告问题或提出改进建议（欢迎反馈特定于 AI 的问题）
- **Discord 讨论**：分享想法并参与 Microsoft Foundry 社区交流
- <strong>拉取请求</strong>：直接贡献内容改进，尤其是 AI 模板和指南
- **Microsoft Foundry Discord**：参与 #Azure 频道，讨论 AZD + AI
- <strong>社区论坛</strong>：参与更广泛的 Azure 开发者讨论

### 反馈类别
- **AI 内容准确性**：更正 AI 服务集成和部署信息
- <strong>学习体验</strong>：改进 AI 开发者学习流程的建议
- **缺少的 AI 内容**：请求添加更多 AI 模板、模式或示例
- <strong>无障碍性</strong>：针对不同学习需求的改进
- **AI 工具集成**：改进 AI 开发工作流集成的建议
- **生产环境 AI 模式**：企业级 AI 部署模式请求

### 响应承诺
- <strong>问题响应</strong>：报告的问题将在 48 小时内得到响应
- <strong>功能请求</strong>：将在一周内进行评估
- <strong>社区贡献</strong>：将在一周内进行审核
- <strong>安全问题</strong>：立即优先处理并加快响应

## 维护计划

### 定期更新
- <strong>每月审查</strong>：检查内容准确性并验证链接
- <strong>季度更新</strong>：添加和改进主要内容
- <strong>半年审查</strong>：全面调整结构并进行增强
- <strong>年度发布</strong>：发布包含重大改进的主要版本更新

### 监控与质量保证
- <strong>自动化测试</strong>：定期验证代码示例和链接
- <strong>整合社区反馈</strong>：定期采纳用户建议
- <strong>技术更新</strong>：与最新的 Azure 服务和 azd 版本保持一致
- <strong>无障碍审查</strong>：定期审查是否符合包容性设计原则

## 版本支持政策

### 当前版本支持
- <strong>最新主要版本</strong>：提供全面支持并定期更新
- <strong>前一个主要版本</strong>：提供安全更新和关键修复，期限为 12 个月
- <strong>旧版</strong>：仅提供社区支持，不提供官方更新

### 迁移指南
发布主要版本时，我们会提供：
- <strong>迁移指南</strong>：逐步过渡说明
- <strong>兼容性说明</strong>：有关重大更改的详细信息
- <strong>工具支持</strong>：帮助迁移的脚本或实用工具
- <strong>社区支持</strong>：专门解答迁移问题的论坛

---

<strong>导航</strong>
- <strong>上一课</strong>：[学习指南](resources/study-guide.md)
- <strong>下一课</strong>：返回[主 README](README.md)

<strong>保持更新</strong>：关注此存储库，以接收有关新版本发布和学习材料重要更新的通知。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->