# 更新日志 - AZD 初学者

## 简介

本更新日志记录 AZD 初学者仓库中所有值得关注的变更、更新和改进。我们遵循语义化版本控制原则，并维护此日志，帮助用户了解不同版本之间的变化。

## 学习目标

通过查看此更新日志，你将能够：
- 了解新功能和新增内容
- 了解现有文档的改进
- 跟踪错误修复和更正，确保内容准确
- 了解学习材料随时间的演进

## 学习成果

查看更新日志条目后，你将能够：
- 识别可用于学习的新内容和资源
- 了解哪些章节已更新或改进
- 根据最新材料规划学习路径
- 为未来的改进提供反馈和建议

## 版本历史

### [Unreleased] - 2026-12-10

#### 示例现代化与验证
- 记录了 azd **1.40.2**, 当前本地应用依赖项，以及当前核心版本与 Foundry 捆绑包最低版本之间的差异。
- 对四个本地应用进行了现代化改造，并验证了文档中说明的 Azure 支持行为：Flask CRUD、网关/产品请求及关联遥测、使用正确托管身份的 SQL 持久化，以及带对话历史记录的无密码聊天。
- 更正了零售模型/版本/SKU 默认值，并添加了基于合成 Entra 数据的推理检查器，其中包含已完成响应、精确答案、嵌入形状、重定向和私密错误防护。文档 CI 中运行了 11 项零售回归测试，且无需 Azure 凭据。
- 构建了完整的 Bookworm 开发容器功能映像，并修正了 Docker 功能、可选 Node 软件包安装和 Azure CLI 打包问题。
- 固定了十个外部仓库的版本，并记录了全部 20 项组件结果：四个映像、两个 C# API 编译和五项 Java 模块构建/测试检查已完成；九个单元仍受阻。

#### 文档与学习路径
- 链接了 [示例验证记录](examples/VALIDATION.md) 课程和章节入口中的内容，并将历史章节审阅与新执行的示例检查分开。
- 更新了 [学习指南](resources/study-guide.md) 和初学者快速入门指南，改为使用维护中的 Flask 示例，而不是已归档的待办事项模板。
- 区分了可运行的本地应用、零售占位内容、外部源代码构建、模型推理和生产就绪工作。
- 记录了五个独立的外部部署计划、仅使用合成输入、无密码身份验证以及明确的清理责任。

#### 限制与隐私
- 由于服务容量不足和服务端配置限制，完整的多区域零售资源配置仍受阻。成功的库存/嵌入推理并不能证明完整零售应用可正常运行。
- 默认开发容器的 post-create 遇到公共 PyPI TLS 故障；显式的证书验证镜像路径已通过测试。未测试特权 Docker-in-Docker 运行时和交互式 Codespaces 启动。
- 外部构建检查使用干净的公共源代码，并明确标注了替代公共软件包传输方式；未进行外部云部署，未使用私有数据、已存储的 API 密钥或密码。
- 公开记录不包含私有帐户/资源标识符、终结点值、环境转储、令牌、模型输出和向量。归档引用和较早的更新日志条目仍属历史记录，并非当前部署建议。
- 另行批准的零售资源清理已完成，并明确验证了资源组不存在。专用聊天 Foundry 组仍然存在并予以保留；原始临时组和未使用的备用组均已不存在。未重新提交删除操作，也未删除无关资源或清除软删除内容。

### [v3.25.0] - 2026-11-09

#### Microsoft Foundry 扩展 1.0 现已正式发布

该 `microsoft.foundry` 1.0 捆绑包已 <strong>正式发布并全面推出</strong>, 正如 [2026 年 11 月 5 日](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)发布的公告所述。本课程现在讲授已发布的正式版工作流，而非即将发布的版本。开始使用 AZD **1.37.0 或更高版本** 以及 `azd ext install microsoft.foundry`.

#### 本课程更新包含的内容
- 英文指南默认采用 GA 捆绑包作为安装路径，并说明其七个独立版本控制的核心扩展。
- 一个 [托管代理演练](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) 涵盖上游 Python Agent Framework Responses API 示例、当前版本的 uv、Python 3.13+、新的/现有项目选择、模型复用，以及对 `azure.yaml`.
- 本地到云端工作流涵盖 Agent Inspector 测试、Azure 支持的模型调用成本、远程代码构建、已部署调用、云端跟踪、部署预览、日志和诊断。
- 独立的评估指南涵盖生成和审阅数据集/评分标准、配置命名评估、注册资产和检查结果。较早的评估/优化说明属于迁移历史记录，并非当前发布基线。
- Foundry CI/CD 指南涵盖运行器扩展安装、经过身份验证的部署、评估资产/访问权限和明确的质量门禁。
- 清理指南区分了新建和重复使用的 Foundry 项目。研讨会链接到独立的 GA 练习，但不会替代其特定于示例的测试。
- 课程导航、学习目标、设置先决条件、速查表、常见问题解答和学习指南均反映了 GA 工作流。生成的译文不会进行人工编辑。

#### 审阅范围
- 依据 GA 公告、链接的 Microsoft Learn 指南和上游示例配置。未执行实时 Azure 资源配置、部署、模型调用或评估。
- 捆绑包正式发布并不意味着每项可选功能、独立扩展或 SDK 都已正式发布，也不代表示例已通过生产环境认证。

### [v3.24.0]- 2026-11-04

#### 修复
- 修复了英文课程导航、已移动页面的路径、缺失的锚点和过时的外部引用，包括第 2 章指向生产级 AI 指南的链接。
- 根据已发布的 AZD 1.37.2、agents 1.0.0-beta.23 和 evaluations 1.0.0-beta.2 审阅了当前指南。记录了单独的 `azd ai eval` 工作流和优化配置迁移。
- 更正了不受支持的 CLI 标志、身份验证边界、明文环境/机密指南、基础设施更新、模型配置和破坏性恢复示例。
- 根据当前 AI Agents 示例更新了研讨会内容，包括实际钩子、配置输入、评估测试、红队测试入口和可观测性。
- 更正了示例实现方面的说明，并修复了相关应用的/基础设施/配置问题。零售架构材料明确区别于完整的可运行应用。
- 恢复了 CodeQL 语言矩阵，为开发容器选择了受支持的 Node.js 24，并使设置验证器在版本命令失败时报告错误。

#### 添加了
- 仅限英文的离线链接/锚点检查器、回归测试，以及一个也会以严格模式构建研讨会内容的文档工作流。生成的译文和已翻译图像不在其中。

#### 验证范围
- 源代码、语法、配置、本地行为和网络链接检查，无法证明可实时部署到 Azure、配额、RBAC、区域模型可用性、计费、安全合规性或生产就绪情况。
- 以下较早的条目是历史记录，并非当前命令或发布说明。

### [v3.23.0] - 2026-07-13

#### AZD 1.27.1 更新：版本信息刷新
**此版本根据以下内容重新验证课程： `azd` `1.27.1` (2026 年 7 月的最新稳定版本) 以及当前预览版 AI 代理扩展 `azure.ai.agents` `1.0.0-beta.5`，在 1.26.0、1.27.0 和 1.27.1 发布后，更新了所有“已根据以下版本验证”横幅.**

#### 变更
- **✅ 更新了验证基线** 从 `azd 1.25.6` (2026 年 6 月) 到 `azd 1.27.1` (2026 年 7 月) 涵盖根目录 README、所有章节 README、第 1 章开发容器课程 (包括固定版本示例)、第 4 章自定义模板课程、第 5 章多代理课程和研讨会文档
- **🤖 刷新了第 2 章基线** 从 `azd 1.23.12` (2026 年 3 月) 到 `azd 1.27.1` 涵盖 `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`以及 `microsoft-foundry-integration.md`；验证说明日期已更新为 2026-07-13
- **🧩 升级了 AI 代理扩展** 从 `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` 至当前版本 `1.0.0-beta.5` ，涉及第 2 章 README 和 `agents.md`
- **🧪 研讨会验证示例** (`azd version` 输出) 已更新为 `1.27.1`

#### 相关 azd 版本说明 (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** 支持在 Azure Functions Flex Consumption 上运行 Go， `azd config sub-filter` 按租户筛选订阅，以及独立的扩展捆绑包 (`azd x pack --bundle`)，以及 `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** 为 Azure AI Foundry 项目建模/直接在 `azure.yaml` (无需 Bicep 的/无需 Terraform 的 init)、支持将容器部署到 App Service (`host: appservice` + `language: docker`)、直接 `-s/--source` 用于 `azd extension` 命令，以及 `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` 用于 `azd extension install`默认从目录中排除已弃用模型的标志/配额提示，以及若干错误修复

#### 已更新文件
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

#### 填补初学者知识空白 #2：模板创作、开发容器、Pulumi、Azure DevOps、服务主体及更多内容
**此版本弥补了 azd-coverage 分析发现的其余中级知识空白：如何创作和发布自己的模板、可复现的开发容器/Codespaces 环境、Pulumi 基础设施提供程序、Azure DevOps CI/CD 演练、服务主体身份验证、主机选择指南 (AKS/Spring Apps), `azd restore`/`azd package` 说明、钩子错误处理，以及团队/共享环境实践.**

#### 新增
- **🧱 第 4 章新增课程** `docs/chapter-04-infrastructure/custom-templates.md` — 创作自己的 azd 模板：必需的结构 (`azure.yaml`, `infra/`, `src/`)、 `metadata.template` 字段、使用以下内容对基础设施进行参数化： `uniqueString()` 资源令牌和 `azd-env-name` 标记、在本地使用以下内容进行测试： `azd init --template <local-path>`、发布到 GitHub，以及提交到 Awesome AZD 展示库
- **📦 第 1 章新增课程** `docs/chapter-01-foundation/dev-containers.md` — 使用 Dev Containers 和 GitHub Codespaces 创建可复现的 azd 环境：最小化 `.devcontainer/devcontainer.json` 使用官方 `ghcr.io/azure/azure-dev/azd` 功能、特定语言的功能、 `docker-in-docker` 用于容器主机，以及 `azd auth login --use-device-code` 用于远程登录
- **🧩 使用 Pulumi 与 azd** 中的部分内容 `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`、Pulumi 文件夹布局、映射到 azd 环境的堆栈、必需的输出/标记，以及相同的 `azd up` / `azd down` 工作流
- **🎯 主机选择指南** 位于 `docs/chapter-04-infrastructure/provisioning.md` — 对以下选项进行便于初学者理解的比较： `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`，以及 `springapp`，并说明何时选择 AKS 或 Azure Spring Apps
- **🛠️ Azure DevOps CI/CD 演练** 位于 `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`、使用工作负载身份联合的服务连接 (OIDC)、生成的 `azure-dev.yml`，以及变量组设置
- **🔑 服务主体 (模式 4)** 已添加到 `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`、非交互式 `azd auth login` 客户端密钥与联合身份验证的比较/OIDC 凭据、使用场景和安全凭据存储
- **🪝 钩子错误处理** 中的子章节 `docs/chapter-04-infrastructure/deployment-guide.md` — 退出代码和 `set -e`, `continueOnError`、使用以下内容单独测试钩子： `azd hooks run`、特定于操作系统的 Shell，以及 `--debug`
- **👥 团队 / 共享环境** 中的部分内容 `docs/chapter-03-configuration/configuration.md` — 以下内容存放的位置： `.azure/`、需要加入 gitignore 的内容、每位开发者各自的环境、 `azd env list`/`select`，以及在 CI 中提供环境值/CD
- **🧰 `azd restore` 并补充 `azd package`** 中的说明 `resources/cheat-sheet.md` ——恢复依赖项并构建可部署的制品，但不进行部署

#### 已更改
- **🧭 第 4 章课程表** 已更新，加入新的“编写自己的模板”课程 (第 3 课)
- **🧭 第 1 章课程表** 已更新，加入新的“开发容器与 Codespaces”课程 (第 5 课)；导航页脚已连接 `bring-your-own-app.md` 和 `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### 初学者内容补全：多智能体实操课程、“自带应用”、Terraform 和 CI/CD 演练
**此版本新增两门实操课程，弥补完整初学者指南中的主要内容缺口 (一套可部署的多智能体演练，以及在现有应用中添加 azd)，还有适合初学者的 hooks 入门介绍、Terraform 与 azd 专题、逐步讲解的 GitHub Actions 流水线演练、新预览扩展说明，以及明确的部署验证清单.**

#### 新增
- **🤝 第 5 章新课程** `docs/chapter-05-multi-agent/multi-agent-basics.md` ——一套完全实操、可部署的双智能体演练 (编排器 + 专家智能体) 使用真实模板 (`contoso-creative-writer`)，涵盖何时使用多智能体、 `azd up` 工作流、了解已部署的资源、跨智能体跟踪、自定义和清理
- **📦 第 1 章新课程** `docs/chapter-01-foundation/bring-your-own-app.md` ——介绍如何使用 `azd init` (“使用当前目录中的代码”)、了解 `azure.yaml` 和 `infra/`, `azd infra generate`、主机检测，以及使用以下工具进行部署： `azd up`
- **🌐 使用 azd 的 Terraform** 新增章节，介绍 `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` 配置、 `.tf` 文件夹布局、必需的 `AZURE_*` 输出和 `azd-env-name` 标记，以及相同的 `azd up` / `azd down` 工作流 (弥补了此前声称支持 Terraform、却只展示 Bicep 的内容缺口)
- **⚙️ 逐步讲解 GitHub Actions** 中的 `docs/chapter-08-production/production-ai-practices.md` ——从 GitHub 仓库到自动化部署： `azd pipeline config`、OIDC 联合凭据 (无需存储机密)、生成的 `azure-dev.yml`，以及机密与变量的使用指南
- **🪝 初学者“不了解 hooks？”入门介绍** 中的 `docs/chapter-04-infrastructure/deployment-guide.md` ——介绍 hook 的含义、hook 阶段表、最精简的首个 hook，以及如何手动运行 hooks： `azd hooks run`
- **✅ "验证部署”** 已添加到 `docs/chapter-01-foundation/first-project.md` ——冒烟测试、健康端点检查和明确的成功标准
- **🧩 新预览扩展说明** `azure.ai.skills` 和 `azure.ai.connections` (介绍它们是什么以及何时使用) 中 `docs/chapter-08-production/production-ai-practices.md`

#### 已更改
- **🧭 第 5 章课程表** 已更正： `multi-agent-basics.md` 现在是第 1 课 (唯一一门完全实操的课程)，并明确标注第 2 课位于第 6 章，Retail 场景是架构蓝图，而不是一键式模板
- **🧭 第 1 章课程表** 现已包含新的“自带应用”课程 (第 4 课)
- **🔗 导航页脚** 已更新： `first-project.md` 现已链接至 `bring-your-own-app.md`

#### 已修复
- **🧱 弥补了“声称支持但内容缺失”的 Terraform 缺口** ——课程此前提及支持 Terraform，却没有展示相关内容
- **🔀 更正了容易误导的第 5 章交叉链接** 这些链接曾让人误以为已有完整的多智能体实现，实际上只有架构蓝图

#### 已更新的文件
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

#### AZD 1.25.6 更新、完整智能体生命周期命令与 Aspire 品牌更名
**此版本重新依据以下版本验证课程： `azd` `1.25.6` (2026 年 6 月) 以及 `azure.ai.agents` `0.1.40-preview` 扩展，并将 AI 指南从“搭建智能体脚手架”扩展到完整的智能体生命周期 (测试 → 评估 → 优化 → 检查 → 删除)，介绍新的 `azure.ai.skills` 和 `azure.ai.connections` 预览扩展，并说明产品品牌已从“.NET Aspire”更名为“Aspire”.**

#### 新增
- **🔁 完整的智能体生命周期内容** 面向文档中的初学者和 AI 工程师：
  - `docs/chapter-01-foundation/azd-basics.md` ——生命周期表 (搭建脚手架 → 测试 → 测量 → 改进 → 检查 → 清理) 已添加到“扩展和 AI 命令”部分
  - `docs/chapter-08-production/production-ai-practices.md` ——新增“管理智能体生命周期”部分，涵盖 `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`，以及 `delete --force`
  - `resources/cheat-sheet.md` ——扩展 AI 智能体命令，加入 `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`，以及 `delete --force`
- **🧩 新的预览扩展** 已记录： `azure.ai.skills` (可重复使用的智能体技能) 和 `azure.ai.connections` (Foundry 连接) 已添加到扩展表和速查表
- **⏱️ 响应时间说明** — `azd ai agent invoke` 示例现在注明会输出总延迟和首字节时间
- **📌 版本横幅** 已添加到根目录 README，引导学习者查看 `azd version` 和 `azd upgrade`

#### 已更改
- **✅ 已更新验证基线** 从 `azd 1.23.12` (2026 年 3 月) 更新为 `azd 1.25.6` (2026 年 6 月) 覆盖所有章节 README 和研讨会文档
- **🤖 第 2 章扩展说明** 已从 `azure.ai.agents` `0.1.18-preview` 更新为 `0.1.40-preview`
- **🧪 研讨会验证示例** (`azd version` 输出) 已更新为 `1.25.6`
- **🧭 README“azd 今日新动态"** 已更新，重点介绍端到端智能体生命周期、新的 AI 扩展和近期的易用性修复 (`azd init` 幂等性、 `azd auth login` 清除过期令牌、 `azd tool` 首次运行提示)
- **📖 第 2 章 agents.md (选项 4)** 现在会引导学习者使用部署后的生命周期命令，而不是止步于 `azd up`

#### 已修复
- **🏷️ 产品命名** ——新增 Aspire 品牌更名说明 (“.NET Aspire”现已简化为“Aspire”)；azd 对 Aspire 的支持没有变化
- **🔎 实时发布验证** 已根据 Azure Developer CLI 发布源确认：稳定版 CLI `1.25.6` (2026-06-12) 和 `azure.ai.agents` `0.1.40-preview` (2026-06-15)

#### 已更新的文件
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
**此版本在 AZD 1.23 验证检查之后，进一步完善了面向初学者的文档：明确以 AZD 为先的身份验证指南，添加本地设置验证脚本，根据实时 AZD CLI 验证关键命令，并移除变更日志之外最后几处过时的英文源命令引用.**

#### 新增
- **🧪 初学者设置验证脚本** 包含 `validate-setup.ps1` 和 `validate-setup.sh` 帮助学习者在开始第 1 章前确认所需工具
- **✅ 前置设置验证步骤** 已添加到根目录 README 和第 1 章 README，以便在……之前发现缺失的先决条件 `azd up`

#### 已更改
- **🔐 初学者身份验证指南** 现在始终将 `azd auth login` 视为 AZD 工作流的主要方式，并将 `az login` 标注为可选，除非直接使用 Azure CLI 命令
- **📚 第 1 章入门流程** 现在会引导学习者在安装、身份验证和首次部署之前验证本地设置
- **🛠️ 验证器提示信息** 现在会明确区分阻断性要求与可选的 Azure CLI 警告，适用于仅使用 AZD 的初学者路径
- **📖 配置、故障排除和示例文档** 现在会区分必需的 AZD 身份验证与可选的 Azure CLI 登录；此前两者均有介绍，但缺少背景说明

#### 已修复
- **📋 遗留的英文源命令引用** 已更新为当前 AZD 格式，包括速查表中的 `azd config show` 以及速查表中的 `azd monitor --overview` 原本意在介绍 Azure 门户概览的内容
- **🧭 第 1 章中的初学者相关表述** 已调整措辞，避免过度承诺所有模板和 Azure 资源都能保证零错误或回滚
- **🔎 实时 CLI 验证** 已确认当前支持 `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`，以及 `azd down --force --purge`

#### 已更新的文件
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
**此版本根据以下版本对文档进行验证检查： `azd` `1.23.12`，更新过时的 AZD 命令示例，将 AI 模型指南更新为当前默认设置，并扩展研讨会说明，使其除支持 GitHub Codespaces 外，也支持开发容器和本地克隆.**

#### 新增
- **✅ 核心章节和研讨会文档中的验证说明** 明确说明经过测试的 AZD 基线，方便使用较新或较旧 CLI 版本的学习者参考
- **⏱️ 部署超时指南** 适用于使用以下工具部署的长时间运行的 AI 应用： `azd deploy --timeout 1800`
- **🔎 扩展检查步骤** 使用 `azd extension show azure.ai.agents` 介绍 AI 工作流的文档
- **🌐 更广泛的研讨会环境指南** 介绍如何使用 MkDocs 配置 GitHub Codespaces、开发容器和本地克隆

#### 已更改
- **📚 章节介绍 README** 现在统一注明已针对以下版本进行验证： `azd 1.23.12` 涵盖基础、配置、基础设施、多智能体、部署前、故障排除和生产等部分
- **🛠️ AZD 命令引用** 已在文档中更新为当前格式：
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` 或 `azd env get-value(s)` 具体取决于上下文
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` 原本意在介绍 Application Insights 概览的内容
- **🧪 预配预览示例** 已简化为当前支持的用法，例如 `azd provision --preview` 和 `azd provision --preview -e production`
- **🧭 研讨会流程** 已更新，学习者可以在 Codespaces、开发容器或本地克隆中完成实验，而不再假定只能在 Codespaces 中运行
- **🔐 身份验证指南** 现在优先推荐 `azd auth login` 用于 AZD 工作流，并将 `az login` 标注为可选，适用于直接使用 Azure CLI 命令的情况

#### 已修复
- **🪟 Windows 安装命令** 已统一为安装指南中当前的 `winget` 软件包大小写格式
- **🐧 Linux 安装指南** 已更正，避免提供不受支持的特定发行版 `azd` 软件包管理器安装说明，并在适当情况下改为指向发布资源
- **📦 AI 模型示例** 已从较旧的默认示例（例如 `gpt-35-turbo` 和 `text-embedding-ada-002` ）更新为当前示例，例如 `gpt-4.1-mini`, `gpt-4.1`和 `text-embedding-3-large`
- **📋 部署与诊断代码片段** 已修正为在日志、脚本和故障排除步骤中使用当前环境变量和状态命令
- **⚙GitHub Actions 指南** 已从 `Azure/setup-azd@v1.0.0` 更新为 `Azure/setup-azd@v2`
- **🤖 MCP/Copilot 同意指南** 已从 `azd mcp consent` 更新为 `azd copilot consent list`

#### 改进
- **🧠 AI 章节指南** 现在更清楚地说明了对预览版敏感的 `azd ai` 行为、租户专属登录、当前扩展用法，以及更新后的模型部署建议
- **🧪 研讨会说明** 现在采用更实际的版本示例，并使用更清晰的环境设置说明，便于动手实验
- **📈 生产环境与故障排除文档** 现在与当前监控、回退模型和成本层级示例更加一致

#### 已更新的文件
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
**此版本新增了 `azd ai`, `azd extension`，并 `azd mcp` 为所有 AI 相关章节补充了命令说明，修复了 agents.md 中失效的链接和已弃用代码，更新了速查表，并全面改进了示例模板部分，加入经过验证的说明和新的 Azure AI AZD 模板.**

#### 新增
- **🤖 AZD AI CLI 内容** 覆盖 7 个文件 (此前仅在第 8 章中介绍):
  - `docs/chapter-01-foundation/azd-basics.md` — 新增“扩展和 AI 命令”部分，介绍 `azd extension`, `azd ai agent init`和 `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` — 选项 4： `azd ai agent init` 并附比较表 (模板与清单方式)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` —“Foundry 的 AZD 扩展”和“以代理为先的部署”小节
  - `docs/chapter-05-multi-agent/README.md` —“快速入门”现在同时展示基于模板和基于清单的部署路径
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` —“部署”部分现在包含 `azd ai agent init` 选项
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` —“用于诊断的 AZD AI 扩展命令”小节
  - `resources/cheat-sheet.md` — 新增“AI 与扩展命令”部分，介绍 `azd extension`, `azd ai agent init`, `azd mcp`和 `azd infra generate`
- **📦 新增 AZD AI 示例模板** 位于 `microsoft-foundry-integration.md`:
  - **azure-search-openai-demo-csharp** — 使用 Blazor WebAssembly、Semantic Kernel 和语音聊天支持的 .NET RAG 聊天应用
  - **azure-search-openai-demo-java** — 使用 Langchain4J 和 ACA 的 Java RAG 聊天应用/AKS 部署选项
  - **contoso-creative-writer** — 使用 Azure AI Agent Service、Bing Grounding 和 Prompty 的多代理创意写作应用
  - **serverless-chat-langchainjs** — 使用 Azure Functions + LangChain.js + Cosmos DB 实现无服务器 RAG，并支持 Ollama 本地开发
  - **chat-with-your-data-solution-accelerator** — 企业级 RAG 加速器，包含管理门户、Teams 集成和 PostgreSQL/Cosmos DB 选项
  - **azure-ai-travel-agents** — 多代理 MCP 编排参考应用，包含以 .NET、Python、Java 和 TypeScript 编写的服务器
  - **azd-ai-starter** — 精简的 Azure AI 基础设施 Bicep 入门模板
  - **🔗 Awesome AZD AI Gallery 链接** — 指向 [awesome-azd AI 展示库](https://azure.github.io/awesome-azd/?tags=ai) (80 多个模板)

#### 已修复
- **🔗 agents.md 导航**: “上一页”/和“下一页”链接现在与第 2 章 README 中的课程顺序一致 (Microsoft Foundry 集成 → 代理 → AI 模型部署)
- **🔗 agents.md 中的失效链接**: `production-ai-practices.md` 已更正为 `../chapter-08-production/production-ai-practices.md` (3 处)
- **📦 agents.md 中已弃用的代码**: 已将 `opencensus` 替换为 `azure-monitor-opentelemetry` + OpenTelemetry SDK
- **🐛 agents.md 中无效的 API**: 已将 `max_tokens` 从 `create_agent()` 移至 `create_run()` 作为 `max_completion_tokens`
- **🔢 agents.md 令牌计数**: 已将粗略的 `len//4` 估算替换为 `tiktoken.encoding_for_model()`
- **azure-search-openai-demo**: 已将服务从“认知搜索 + App Service”更正为“Azure AI Search + Azure Container Apps” (默认主机于 2024 年 10 月更改)
- **contoso-chat**: 已更新说明，提及 Azure AI Foundry + Prompty，以匹配仓库的实际标题和技术栈

#### 已移除
- **ai-document-processing**: 已移除无效的模板引用 (该仓库无法作为 AZD 模板公开访问)

#### 已改进
- **📝 agents.md 练习**: 练习 1 现在展示预期输出和 `azd monitor` 步骤；练习 2 包含完整的 `FunctionTool` 注册代码；练习 3 将含糊的指导替换为具体的 `prepdocs.py` 命令
- **📚 agents.md 资源**: 已将文档链接更新为当前 Azure AI Agent Service 文档和快速入门
- **📋 agents.md“后续步骤”表格**: 已添加 AI Workshop Lab 链接，以完整覆盖本章内容

#### 已更新的文件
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
**此版本通过改进表格格式，优化了 README.md 中的章节导航.**

#### 已更改
- <strong>课程地图表格</strong>: 已增强，包含直接课程链接、时长估算和复杂度评级
- <strong>文件夹清理</strong>: 已移除多余的旧文件夹 (部署/入门/部署前/故障排除/)
- <strong>链接验证</strong>: 已验证课程地图表格中的 21 个以上内部链接

### [v3.16.0] - 2026-02-05

#### 产品名称更新
**此版本将产品引用更新为当前的 Microsoft 品牌名称.**

#### 已更改
- **Microsoft Foundry → Microsoft Foundry**: 已更新所有非翻译文件中的引用
- **Azure AI Agent Service → Foundry Agents**: 已更新服务名称以反映当前品牌名称

#### 已更新的文件
- `README.md` - 课程主登录页
- `changelog.md` - 版本历史
- `course-outline.md` - 课程结构
- `docs/chapter-02-ai-development/agents.md` - AI 代理指南
- `examples/README.md` - 示例文档
- `workshop/README.md` - 研讨会登录页
- `workshop/docs/index.md` - 研讨会索引
- `workshop/docs/instructions/*.md` - 所有研讨会说明文件

---

### [v3.15.0] - 2026-02-05

#### 重大仓库重构：按章节命名文件夹
**此版本将文档重组到专用的章节文件夹中，以便更清晰地导航.**

#### 文件夹重命名
旧文件夹已替换为带章节编号的文件夹：
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- 新增： `docs/chapter-05-multi-agent/`

#### 文件迁移
| 文件 | 原位置 | 新位置 |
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
| 所有部署前文件 | pre-deployment/ | chapter-06-pre-deployment/ |
| 所有故障排除文件 | troubleshooting/ | chapter-07-troubleshooting/ |

#### 新增
- **📚 章节 README 文件**: 在每个章节文件夹中创建 README.md，包含：
  - 学习目标和时长
  - 含说明的课程表
  - 快速入门命令
  - 通往其他章节的导航

#### 已更改
- **🔗 已更新所有内部链接**: 所有文档文件中更新了 78 个以上的路径
- **🗺主 README.md**: 已使用新的章节结构更新课程地图
- **📝 示例/README.md**: 已更新指向章节文件夹的交叉引用

#### 已移除
- 旧文件夹结构 (getting-started/microsoft-foundry/deployment/pre-deployment/troubleshooting/ai-foundry/)

---

### [v3.14.0] - 2026-02-05

#### 仓库重构：章节导航
**此版本新增了章节导航 README 文件 (已由 v3.15.0 取代).**

---

### [v3.13.0] - 2026-02-05

#### 新增 AI 代理指南
**此版本新增了一份全面指南，介绍如何使用 Azure Developer CLI 部署 AI 代理.**

#### 新增
- **🤖 docs/microsoft-foundry/agents.md**: 完整指南，涵盖：
  - AI 代理是什么，以及它们与聊天机器人的区别
  - 三个快速入门代理模板 (Foundry Agents、Prompty、RAG)
  - 代理架构模式 (单代理、RAG、多代理)
  - 工具配置与自定义
  - 监控与指标跟踪
  - 成本考量与优化
  - 常见故障排除场景
  - 包含成功标准的三个动手练习

#### 内容结构
- <strong>简介</strong>: 面向初学者的代理概念
- <strong>快速入门</strong>: 使用以下工具部署代理： `azd init --template get-started-with-ai-agents`
- <strong>架构模式</strong>: 代理模式的可视化图表
- <strong>配置</strong>: 工具设置和环境变量
- <strong>监控</strong>: Application Insights 集成
- <strong>练习</strong>: 循序渐进的动手学习 (每项 20–45 分钟)

---

### [v3.12.0] - 2026-02-05

#### DevContainer 环境更新
**此版本更新了开发容器配置，采用现代化工具和更完善的默认设置，改善 AZD 学习体验.**

#### 已更改
- **🐳 基础映像**: 已从 `python:3.12-bullseye` 更新为 `python:3.12-bookworm` (最新的 Debian 稳定版)
- **📛 容器名称**: 为使名称更清晰，已从“Python 3”重命名为“AZD for Beginners”

#### 新增
- **🔧 新的 Dev Container 功能**:
  - `azure-cli` 已启用 Bicep 支持
  - `node:20` (适用于 AZD 模板的 LTS 版本)
  - `github-cli` 用于模板管理
  - `docker-in-docker` 用于容器应用部署

- **🔌 端口转发**: 已为常见开发场景预先配置端口：
  - 8000 (MkDocs 预览)
  - 3000 (Web 应用)
  - 5000 (Python Flask)
  - 8080 (API)

- **🧩 新的 VS Code 扩展**:
  - `ms-python.vscode-pylance` - 增强型 Python IntelliSense
  - `ms-azuretools.vscode-azurefunctions` - Azure Functions 支持
  - `ms-azuretools.vscode-docker` - Docker 支持
  - `ms-azuretools.vscode-bicep` - Bicep 语言支持
  - `ms-azure-devtools.azure-resource-groups` - Azure 资源管理
  - `yzhang.markdown-all-in-one` - Markdown 编辑
  - `DavidAnson.vscode-markdownlint` - Markdown lint
  - `bierner.markdown-mermaid` - Mermaid 图表支持
  - `redhat.vscode-yaml` - YAML 支持 (适用于 azure.yaml)
  - `eamodio.gitlens` - Git 可视化
  - `mhutchie.git-graph` - Git 历史记录

- **⚙️ VS Code 设置**: 添加了 Python 解释器、保存时格式化和去除空白字符的默认设置

- **📦 已更新 requirements-dev.txt**:
  - 添加了 MkDocs minify 插件
  - 添加了用于代码质量检查的 pre-commit
  - 添加了 Azure SDK 包 (azure-identity、azure-mgmt-resource)

#### 修复
- <strong>创建后命令</strong>: 现在会在容器启动时验证 AZD 和 Azure CLI 是否已安装

---

### [v3.11.0] - 2026-02-05

#### 面向初学者的 README 全面改版
**此版本大幅改进了 README.md，使其更便于初学者阅读，并为 AI 开发人员添加了重要资源.**

#### 新增
- **🆚 Azure CLI 与 AZD 对比**: 清晰说明何时使用每种工具，并提供实用示例
- **🌟 Awesome AZD 链接**: 直达社区模板库和贡献资源的链接：
  - [Awesome AZD 模板库](https://azure.github.io/awesome-azd/) - 200 多个可直接部署的模板
  - [提交模板](https://github.com/Azure/awesome-azd/issues) - 社区贡献
- **🎯 快速入门指南**: 简化为 3 步入门流程 (安装 → 登录 → 部署)
- **📊 按经验分类的导航表**: 根据开发人员的经验清楚说明从何处开始

#### 变更
- **README 结构**: 重新组织内容，以循序渐进的方式展示信息——优先呈现关键信息
- <strong>介绍部分</strong>: 重写内容，以便向完全初学者解释“ `azd up`”的魔力
- <strong>删除重复内容</strong>: 删除了重复的故障排除部分
- <strong>故障排除命令</strong>: 修正 `azd logs` 引用，改为使用有效的 `azd monitor --logs`

#### 修复
- **🔐 身份验证命令**: 添加了 `azd auth login` 和 `azd auth logout` 到 cheat-sheet.md
- <strong>无效命令引用</strong>: 从 README 故障排除部分中删除了剩余的 `azd logs` 命令

#### 备注
- <strong>范围</strong>: 已将更改应用于主 README.md 和资源/cheat-sheet.md
- <strong>目标受众</strong>: 这些改进专为刚开始使用 AZD 的开发人员设计

---

### [v3.10.0] - 2026-02-05

#### Azure Developer CLI 命令准确性更新
**此版本修正了文档中不存在的 AZD 命令，确保所有代码示例都使用有效的 Azure Developer CLI 语法.**

#### 已修复
- **🔧 删除不存在的 AZD 命令**: 全面审查并更正无效命令：
  - `azd logs` (不存在) → 替换为 `azd monitor --logs` 或 Azure CLI 替代方案
  - `azd service` 子命令 (不存在) → 替换为 `azd show` 和 Azure CLI
  - `azd infra import/export/validate` (不存在) → 删除或替换为有效的替代命令
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` 标志 (不存在) → 已删除
  - `azd provision --what-if/--rollback` 标志 (不存在) → 已更新为使用 `--preview`
  - `azd config validate` (不存在) → 替换为 `azd config list`
  - `azd info`, `azd history`, `azd metrics` (不存在) → 已删除

- **📚 已更正命令的文件**:
  - `resources/cheat-sheet.md`：全面改进命令参考
  - `docs/deployment/deployment-guide.md`：修正回滚和部署策略
  - `docs/troubleshooting/debugging.md`：更正日志分析部分
  - `docs/troubleshooting/common-issues.md`：更新故障排除命令
  - `docs/troubleshooting/ai-troubleshooting.md`：修复 AZD 调试部分
  - `docs/getting-started/azd-basics.md`：更正监视命令
  - `docs/getting-started/first-project.md`：更新监视和调试示例
  - `docs/getting-started/installation.md`：修复帮助和版本示例
  - `docs/pre-deployment/application-insights.md`：更正日志查看命令
  - `docs/pre-deployment/coordination-patterns.md`：修复代理调试命令

- **📝 版本引用已更新**: 
  - `docs/getting-started/installation.md`：将硬编码的 `1.5.0` 版本更改为通用 `1.x.x` ，并添加指向发行版本的链接

#### 变更
- <strong>回滚策略</strong>: 更新文档，改为使用基于 Git 的回滚 (AZD 没有内置回滚功能)
- <strong>日志查看</strong>: 已将 `azd logs` 引用替换为 `azd monitor --logs`, `azd monitor --live`以及 Azure CLI 命令
- <strong>性能部分</strong>: 删除了不存在的并行/和增量部署标志，并提供了有效的替代方案

#### 技术详情
- **有效的 AZD 命令**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- **有效的 azd monitor 标志**: `--live`, `--logs`, `--overview`
- <strong>已删除的功能</strong>: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### 备注
- <strong>验证</strong>: 已根据 Azure Developer CLI v1.23.x 验证命令

---

### [v3.9.0] - 2026-02-05

#### 研讨会完成情况和文档质量更新
**此版本完成了交互式研讨会模块，修复了所有失效的文档链接，并提升了使用 Microsoft AZD 的 AI 开发人员的整体内容质量.**

#### 新增
- **📝 CONTRIBUTING.md**: 新的贡献指南文档，包含：
  - 清楚说明如何报告问题和提出更改
  - 新内容的文档标准
  - 代码示例指南和提交消息规范
  - 社区参与信息

#### 已完成
- **🎯 研讨会模块 7 (总结)**: 已全面完成总结模块，内容包括：
  - 研讨会成果全面总结
  - 关键概念掌握情况部分，涵盖 AZD、模板和 Microsoft Foundry
  - 继续学习之旅的建议
  - 研讨会挑战练习及难度评级
  - 社区反馈和支持链接

- **📚 研讨会模块 3 (剖析)**: 已更新学习目标，内容包括：
  - 使用 MCP 服务器启用 GitHub Copilot 的指南
  - 了解 AZD 模板文件夹结构
  - 基础设施即代码 (Bicep) 组织模式
  - 动手实验说明

- **🔧 研讨会模块 6 (拆除)**: 已完成，内容包括：
  - 资源清理和成本管理目标
  - `azd down` 使用该功能安全地取消预配基础设施
  - 软删除认知服务的恢复指南
  - GitHub Copilot 和 Azure Portal 的额外探索提示

#### 已修复
- **🔗 失效链接修复**: 已修复 15 个以上失效的内部文档链接：
  - `docs/ai-foundry/ai-model-deployment.md`：修复了指向 microsoft-foundry-integration.md 的路径
  - `docs/troubleshooting/ai-troubleshooting.md`：更正了 ai-model-deployment.md 和 production-ai-practices.md 的路径
  - `docs/getting-started/first-project.md`：将不存在的 cicd-integration.md 替换为 deployment-guide.md
  - `examples/retail-scenario.md`：修复了 FAQ 和故障排除指南的路径
  - `examples/container-app/microservices/README.md`：更正了课程主页和部署指南的路径
  - `resources/faq.md` 和 `resources/glossary.md`：更新了 AI 章节引用
  - `course-outline.md`：修复了讲师指南和 AI 研讨会实验的引用

- **📅 研讨会状态横幅**: 已从“正在建设中”更新为活跃研讨会状态，并添加 2026 年 2 月日期

- **🔗 研讨会导航**: 修复了研讨会 README.md 中指向不存在的 lab-1-azd-basics 文件夹的失效导航链接

#### 变更
- <strong>研讨会介绍</strong>: 移除了“正在建设中”警告，研讨会现已完成并可供使用
- <strong>导航一致性</strong>: 确保所有研讨会模块均包含适当的模块间导航
- <strong>学习路径引用</strong>: 更新章节交叉引用，改用正确的 microsoft-foundry 路径

#### 已验证
- ✅ 所有英文 Markdown 文件的内部链接均有效
- ✅ 研讨会模块 0-7 均已完成并包含学习目标
- ✅ 章节和模块之间的导航运行正常
- ✅ 内容适用于使用 Microsoft AZD 的 AI 开发人员
- ✅ 全程保持适合初学者的语言和结构
- ✅ CONTRIBUTING.md 为社区贡献者提供了清晰的指导

#### 技术实现
- <strong>链接验证</strong>: 自动化 PowerShell 脚本已验证所有 .md 内部链接
- <strong>内容审查</strong>: 人工审核研讨会的完整性及其对初学者的适用性
- <strong>导航系统</strong>: 已采用一致的章节和模块导航模式

#### 备注
- <strong>范围</strong>: 更改仅应用于英文文档
- <strong>翻译</strong>: 此版本未更新翻译文件夹 (之后将通过自动翻译同步)
- <strong>研讨会时长</strong>: 完整研讨会现在可提供 3-4 小时的实践学习

---

### [v3.8.0] - 2025-11-19

#### 高级文档：监视、安全性和多代理模式
**此版本新增了关于 Application Insights 集成、身份验证模式和生产部署中多代理协调的全面 A 级课程.**

#### 新增
- **📊 Application Insights 集成课程**: 中的 `docs/pre-deployment/application-insights.md`:
  - 以 AZD 为核心的部署，并自动预配资源
  - Application Insights + Log Analytics 的完整 Bicep 模板
  - 具有自定义遥测功能的可运行 Python 应用程序 (1,200 多行)
  - AI/LLM 监视模式 (Microsoft Foundry Models 令牌/成本跟踪)
  - 6 个 Mermaid 图表 (架构、分布式跟踪、遥测流)
  - 3 个动手练习 (警报、仪表板、AI 监视)
  - Kusto 查询示例和成本优化策略
  - 实时指标流和实时调试
  - 学习时长 40-50 分钟，涵盖可用于生产环境的模式

- **🔐 身份验证与安全模式课程**: 中的 `docs/getting-started/authsecurity.md`:
  - 3 种身份验证模式 (连接字符串、Key Vault、托管标识)
  - 用于安全部署的完整 Bicep 基础设施模板
  - 集成 Azure SDK 的 Node.js 应用程序代码
  - 3 个完整练习 (启用托管标识、用户分配的标识、Key Vault 轮换)
  - 安全最佳实践和 RBAC 配置
  - 故障排除指南和成本分析
  - 可用于生产环境的无密码身份验证模式

- **🤖 多代理协调模式课程**: 中的 `docs/pre-deployment/coordination-patterns.md`:
  - 5 种协调模式 (顺序、并行、分层、事件驱动、共识)
  - 完整的协调器服务实现 (Python/Flask，1,500 多行)
  - 3 个专用代理实现 (研究、撰写、编辑)
  - 用于消息排队的 Service Bus 集成
  - 用于分布式系统的 Cosmos DB 状态管理
  - 6 个展示代理交互的 Mermaid 图表
  - 3 个高级练习 (超时处理、重试逻辑、断路器)
  - 成本明细 ($240-565/月) 并提供优化策略
  - 用于监视的 Application Insights 集成

#### 增强
- <strong>部署前章节</strong>: 现已包含全面的监视和协调模式
- <strong>入门章节</strong>: 增强了专业级身份验证模式
- <strong>生产就绪</strong>: 涵盖从安全性到可观测性的完整内容
- <strong>课程大纲</strong>: 已更新，引用第 3 章和第 6 章中的新课程

#### 变更
- <strong>学习进度</strong>: 在整个课程中更好地整合安全性和监视
- <strong>文档质量</strong>: 一致的 A 级标准 (95-97%) 适用于新增课程
- <strong>生产模式</strong>: 为企业部署提供端到端的完整覆盖

#### 改进
- <strong>开发人员体验</strong>: 从开发到生产监视的清晰路径
- <strong>安全标准</strong>: 身份验证和机密管理的专业模式
- <strong>可观测性</strong>: 与 AZD 完整集成的 Application Insights
- **AI 工作负载**: 针对 Microsoft Foundry Models 和多代理系统的专用监视

#### 已验证
- ✅ 所有课程均包含完整的可运行代码 (而非代码片段)
- ✅ 用于可视化学习的 Mermaid 图表 (3 个课程共计 19 个)
- ✅ 包含验证步骤的动手练习 (共 9 个)
- ✅ 可通过以下方式部署的、适用于生产环境的 Bicep 模板： `azd up`
- ✅ 成本分析和优化策略
- ✅ 故障排除指南和最佳实践
- ✅ 包含验证命令的知识检查点

#### 文档评分结果
- **docs/pre-deployment/application-insights.md**: - 全面的监视指南
- **docs/getting-started/authsecurity.md**: - 专业安全模式
- **docs/pre-deployment/coordination-patterns.md**: - 高级多代理架构
- <strong>总体新增内容</strong>: - 始终保持高质量标准

#### 技术实现
- **Application Insights**: 日志分析 + 自定义遥测 + 分布式跟踪
- <strong>身份验证</strong>: 托管标识 + Key Vault + RBAC 模式
- <strong>多智能体</strong>: Service Bus + Cosmos DB + Container Apps + 编排
- <strong>监控</strong>: 实时指标 + Kusto 查询 + 警报 + 仪表板
- <strong>成本管理</strong>: 采样策略、保留策略、预算控制

### [v3.7.0] - 2025-11-19

#### 文档质量改进及 Microsoft Foundry Models 新示例
**此版本提升了整个代码库的文档质量，并新增完整的 Microsoft Foundry Models 部署示例，包含 gpt-4.1 聊天界面.**

#### 新增
- **🤖 Microsoft Foundry Models 聊天示例**: 完整的 gpt-4.1 部署，并在以下位置提供可运行的实现 `examples/azure-openai-chat/`:
  - 完整的 Microsoft Foundry Models 基础结构 (gpt-4.1 模型部署)
  - 带对话历史记录的 Python 命令行聊天界面
  - 集成 Key Vault，安全存储 API 密钥
  - 令牌用量跟踪和成本估算
  - 速率限制和错误处理
  - 全面的 README，提供 35–45 分钟部署指南
  - 11 个可用于生产环境的文件 (Bicep 模板、Python 应用、配置)
- **📚 文档练习**: 在配置指南中添加了实践练习：
  - 练习 1：多环境配置 (15 分钟)
  - 练习 2：机密管理实践 (10 分钟)
  - 明确的成功标准和验证步骤
- **✅ 部署验证**: 在部署指南中添加了验证部分：
  - 运行状况检查流程
  - 成功标准清单
  - 所有部署命令的预期输出
  - 故障排除速查

#### 增强
- **示例/README.md**: 更新至 A 级质量 (93%):
  - 在所有相关部分添加了 azure-openai-chat
  - 将本地示例数量从 3 个更新为 4 个
  - 添加到 AI 应用示例表
  - 集成到中级用户快速入门
  - 添加到 Microsoft Foundry 模板部分
  - 更新比较矩阵和技术查找部分
- <strong>文档质量</strong>: 从 B+ 提升 (87%) → A- (92%) 覆盖 docs 文件夹中的内容：
  - 在关键命令示例中添加预期输出
  - 为配置更改添加验证步骤
  - 通过实践练习增强动手学习体验

#### 变更
- <strong>学习进度</strong>: 更好地为中级学习者整合 AI 示例
- <strong>文档结构</strong>: 提供结果明确、可执行性更强的练习
- <strong>验证流程</strong>: 在关键工作流中添加明确的成功标准

#### 改进
- <strong>开发者体验</strong>: Microsoft Foundry Models 部署现在只需 35–45 分钟 (相比复杂替代方案所需的 60–90 分钟)
- <strong>成本透明度</strong>: 明确的成本估算 ($50-200/月) 适用于 Microsoft Foundry Models 示例
- <strong>学习路径</strong>: AI 开发者可通过 azure-openai-chat 轻松入门
- <strong>文档标准</strong>: 预期输出和验证步骤保持一致

#### 已验证
- ✅ Microsoft Foundry Models 示例运行正常，使用 `azd up`
- ✅ 所有 11 个实现文件的语法均正确
- ✅ README 说明与实际部署体验相符
- ✅ 已更新 8 个以上位置的文档链接
- ✅ 示例索引准确反映 4 个本地示例
- ✅ 表格中没有重复的外部链接
- ✅ 所有导航引用均正确

#### 技术实现
- **Microsoft Foundry Models 架构**: gpt-4.1 + Key Vault + Container Apps 模式
- <strong>安全性</strong>: 支持托管标识，机密存储在 Key Vault 中
- <strong>监控</strong>: Application Insights 集成
- <strong>成本管理</strong>: 令牌跟踪和用量优化
- <strong>部署</strong>: 单条 `azd up` 命令即可完成设置

### [v3.6.0] - 2025-11-19

#### 重大更新：Container App 部署示例
**此版本通过 Azure Developer CLI 新增了全面且可用于生产环境的容器应用部署示例 (AZD)，并提供完整文档并将其整合到学习路径中.**

#### 新增
- **🚀 Container App 示例**: 新增的本地示例位于 `examples/container-app/`:
  - [主指南](examples/container-app/README.md)：全面介绍容器化部署、快速入门、生产环境和高级模式
  - [简单 Flask API](../../examples/container-app/simple-flask-api)：适合初学者的 REST API，包含缩容至零、运行状况探测、监控和故障排除
  - [微服务架构](../../examples/container-app/microservices)：可用于生产环境的多服务部署 (API Gateway、Product、Order、User、Notification)、异步消息传递、Service Bus、Cosmos DB、Azure SQL、分布式跟踪、蓝绿/金丝雀部署
- <strong>最佳实践</strong>: 安全性、监控、成本优化和 CI/面向容器化工作负载的 CD 指南
- <strong>代码示例</strong>: 完整的 `azure.yaml`、Bicep 模板和多语言服务实现 (Python、Node.js、C#、Go)
- <strong>测试与故障排除</strong>: 端到端测试场景、监控命令、故障排除指南

#### 变更
- **README.md**: 已更新，新增容器应用示例，并在“本地示例 - 容器应用”下添加链接
- **示例/README.md**: 已更新，重点介绍容器应用示例、添加比较矩阵条目并更新技术/架构引用
- <strong>课程大纲与学习指南</strong>: 已更新，在相关章节中引用新增的容器应用示例和部署模式

#### 已验证
- ✅ 所有新示例均可部署，使用 `azd up` 并遵循最佳实践
- ✅ 已更新文档交叉链接和导航
- ✅ 示例涵盖从初级到高级的场景，包括生产级微服务

#### 说明
- <strong>范围</strong>: 仅限英文文档和示例
- <strong>后续步骤</strong>: 在后续版本中扩展更多高级容器模式和 CI/CD 自动化

### [v3.5.0] - 2025-11-19

#### 产品更名：Microsoft Foundry
**此版本在所有英文文档中全面将产品名称从“Microsoft Foundry”更改为“Microsoft Foundry”，以反映 Microsoft 的官方更名.**

#### 变更
- **🔄 产品名称更新**: 全面将“Microsoft Foundry”更名为“Microsoft Foundry”
  - 更新了英文文档中的所有引用，位于 `docs/` 文件夹
  - 文件夹已重命名： `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - 文件已重命名： `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - 共在 7 个文档文件中更新了 23 处内容引用

- **📁 文件夹结构更改**:
  - `docs/ai-foundry/` 重命名为 `docs/microsoft-foundry/`
  - 已更新所有交叉引用，以反映新的文件夹结构
  - 已验证所有文档中的导航链接

- **📄 文件重命名**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - 已更新所有内部链接，指向新文件名

#### 已更新的文件
- <strong>章节文档</strong> (7 个文件):
  - `docs/microsoft-foundry/ai-model-deployment.md` - 更新了 3 个导航链接
  - `docs/microsoft-foundry/ai-workshop-lab.md` 更新了 4 处产品名称引用
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - 已在此前更新中使用 Microsoft Foundry (的内容)
  - `docs/microsoft-foundry/production-ai-practices.md` - 更新了 3 处引用 (概述、社区反馈、文档)
  - `docs/getting-started/azd-basics.md` - 更新了 4 个交叉引用链接
  - `docs/getting-started/first-project.md` - 更新了 2 个章节导航链接
  - `docs/getting-started/installation.md` - 更新了 2 个下一章节链接
  - `docs/troubleshooting/ai-troubleshooting.md` - 更新了 3 处引用 (导航、Discord 社区)
  - `docs/troubleshooting/common-issues.md` - 更新了 1 个导航链接
  - `docs/troubleshooting/debugging.md` - 更新了 1 个导航链接

- <strong>课程结构文件</strong> (2 个文件):
  - `README.md` - 更新了 17 处引用 (课程概述、章节标题、模板部分、社区见解)
  - `course-outline.md` - 更新了 14 处引用 (概述、学习目标、章节资源)

#### 已验证
- ✅ 英文文档中不再有“ai-foundry”文件夹路径引用
- ✅ 英文文档中不再有“Microsoft Foundry”产品名称引用
- ✅ 新文件夹结构下的所有导航链接均正常
- ✅ 文件和文件夹均已成功重命名
- ✅ 已验证章节之间的交叉引用

#### 说明
- <strong>范围</strong>: 已在英文文档中应用更改，范围仅限于 `docs/` 文件夹
- <strong>翻译</strong>: 翻译文件夹 (`translations/`) 此版本未更新
- <strong>研讨会</strong>: 研讨会材料 (`workshop/`) 此版本未更新
- <strong>示例</strong>: 示例文件中可能仍引用旧名称 (将在未来更新中处理)
- <strong>外部链接</strong>: 外部 URL 和 GitHub 存储库引用保持不变

#### 贡献者迁移指南
如果你的本地分支或文档引用了旧结构：
1. 更新文件夹引用： `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. 更新文件引用： `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. 替换产品名称：“Microsoft Foundry” → “Microsoft Foundry”
4. 验证所有内部文档链接仍然有效

---

### [v3.4.0] - 2025-10-24

#### 基础结构预览和验证增强
**此版本全面支持 Azure Developer CLI 的全新预览功能，并改善研讨会用户体验.**

#### 新增
- **🧪 azd provision --preview 功能文档**: 全面介绍新的基础结构预览功能
  - 备忘单中的命令参考和用法示例
  - 在预配指南中详细介绍集成方式、用例和优势
  - 集成部署前检查，实现更安全的部署验证
  - 更新入门指南，采用安全优先的部署实践
- **🚧 研讨会状态横幅**: 采用专业 HTML 横幅，显示研讨会开发状态
  - 渐变设计并带有施工指示标记，方便清晰地向用户传达信息
  - 显示上次更新时间，提升透明度
  - 适配各种设备类型的响应式移动设计

#### 增强
- <strong>基础结构安全性</strong>: 在整个部署文档中集成预览功能
- <strong>部署前验证</strong>: 自动化脚本现在包含基础结构预览测试
- <strong>开发者工作流</strong>: 更新命令序列，将预览作为最佳实践纳入其中
- <strong>研讨会体验</strong>: 明确告知用户内容的开发状态和预期

#### 变更
- <strong>部署最佳实践</strong>: 现在推荐采用预览优先的工作流
- <strong>文档流程</strong>: 将基础结构验证提前到学习流程中
- <strong>研讨会展示</strong>: 通过专业的状态说明和明确的开发时间线进行沟通

#### 改进
- <strong>安全优先的方法</strong>: 现在可以在部署前验证基础结构更改
- <strong>团队协作</strong>: 可以分享预览结果以供审查和批准
- <strong>成本意识</strong>: 在预配前更好地了解资源成本
- <strong>风险缓解</strong>: 通过提前验证减少部署失败

#### 技术实现
- <strong>多文档集成</strong>: 在 4 个关键文件中记录预览功能
- <strong>命令模式</strong>: 整个文档中的语法和示例保持一致
- <strong>最佳实践集成</strong>: 在验证工作流和脚本中加入预览
- <strong>视觉标识</strong>: 清晰标注 NEW 功能，便于查找

#### 研讨会基础设施
- <strong>状态沟通</strong>: 采用渐变样式的专业 HTML 横幅
- <strong>用户体验</strong>: 清晰说明开发状态，避免产生混淆
- <strong>专业展示</strong>: 在明确预期的同时维护代码库的可信度
- <strong>时间线透明度</strong>: 标注 2025 年 10 月的上次更新时间，确保责任明确

### [v3.3.0] - 2025-09-24

#### 增强的研讨会材料和交互式学习体验
**此版本通过基于浏览器的交互式指南和结构化学习路径，新增全面的研讨会材料.**

#### 新增
- **🎥 交互式研讨会指南**: 基于浏览器的研讨会体验，支持 MkDocs 预览
- **📝 结构化研讨会说明**: 从探索到自定义的 7 步引导式学习路径
  - 0-简介：研讨会概述和设置
  - 1-选择-AI-模板：模板探索和选择流程
  - 2-验证-AI-模板：部署和验证流程
  - 3-解构-AI-模板：了解模板架构
  - 4-配置-AI-模板：配置和自定义
  - 5-自定义-AI-模板：高级修改和迭代
  - 6-拆除基础设施：清理和资源管理
  - 7-总结：总结和后续步骤
- **🛠研讨会工具**: 使用 Material 主题配置 MkDocs，带来更佳学习体验
- **🎯 动手学习路径**: 三步方法 (探索 → 部署 → 自定义)
- **📱 GitHub Codespaces 集成**: 无缝设置开发环境

#### 增强
- **AI 研讨实验室**: 扩展为全面的 2–3 小时结构化学习体验
- <strong>研讨会文档</strong>: 采用专业展示形式，包含导航和视觉辅助内容
- <strong>学习进度</strong>: 从模板选择到生产环境部署，提供清晰的分步指导
- <strong>开发者体验</strong>: 集成工具，简化开发工作流

#### 改进
- <strong>无障碍性</strong>: 基于浏览器的界面，支持搜索、复制功能和主题切换
- <strong>自主节奏学习</strong>: 灵活的研讨会结构，可适应不同的学习速度
- <strong>实践应用</strong>: 真实世界的 AI 模板部署场景
- <strong>社区集成</strong>: 集成 Discord，为研讨会提供支持并促进协作

#### 研讨会功能
- <strong>内置搜索</strong>: 快速查找关键词和课程
- <strong>复制代码块</strong>: 所有代码示例均支持悬停复制
- <strong>主题切换</strong>: 深色/支持浅色模式，满足不同偏好
- <strong>视觉素材</strong>: 通过屏幕截图和图表增强理解
- <strong>帮助集成</strong>: 直接访问 Discord 获取社区支持

### [v3.2.0] - 2025-09-17

#### 重大导航重组与基于章节的学习系统
**此版本引入了全面的章节式学习结构，并增强了整个代码库的导航体验.**

#### 新增
- **📚 章节式学习系统**: 将整个课程重组为 8 个循序渐进的学习章节
  - 第 1 章：基础知识与快速入门 (⭐ - 30-45 分钟)
  - 第 2 章：AI 优先开发 (⭐⭐ - 1-2 小时)
  - 第 3 章：配置与身份验证 (⭐⭐ - 45-60 分钟)
  - 第 4 章：基础设施即代码与部署 (⭐⭐⭐ - 1-1.5 小时)
  - 第 5 章：多智能体 AI 解决方案 (⭐⭐⭐⭐ - 2-3 小时)
  - 第 6 章：部署前验证与规划 (⭐⭐ - 1 小时)
  - 第 7 章：故障排除与调试 (⭐⭐ - 1-1.5 小时)
  - 第 8 章：生产与企业级模式 (⭐⭐⭐⭐ - 2-3 小时)
- **📚 全面的导航系统**: 所有文档均采用一致的导航页眉和页脚
- **🎯 进度跟踪**: 课程完成清单和学习验证系统
- **🗺学习路径指引**: 为不同经验水平和目标提供清晰的入门指引
- **🔗 交叉引用导航**: 清晰链接相关章节和先修内容

#### 增强
- **README 结构**: 转变为采用章节式组织的结构化学习平台
- <strong>文档导航</strong>: 现在每个页面都包含章节背景和学习进度指引
- <strong>模板组织</strong>: 将示例和模板映射到相应的学习章节
- <strong>资源整合</strong>: 将速查表、常见问题和学习指南关联到相关章节
- <strong>工作坊整合</strong>: 实践实验与多个章节的学习目标相对应

#### 变更
- <strong>学习进度安排</strong>: 从线性文档转变为灵活的章节式学习
- <strong>配置内容的位置</strong>: 将配置指南重新安排为第 3 章，以优化学习流程
- **AI 内容整合**: 在整个学习过程中更好地整合 AI 专属内容
- <strong>生产环境内容</strong>: 将高级模式整合到第 8 章，面向企业学习者

#### 改进
- <strong>用户体验</strong>: 清晰的导航面包屑和章节学习进度指示
- <strong>无障碍性</strong>: 采用一致的导航模式，便于浏览课程
- <strong>专业呈现</strong>: 适用于学术和企业培训的大学式课程结构
- <strong>学习效率</strong>: 通过改进组织结构，缩短查找相关内容所需的时间

#### 技术实现
- <strong>导航页眉</strong>: 在 40 多个文档文件中统一章节导航
- <strong>页脚导航</strong>: 提供一致的学习进度指引和章节完成指示
- <strong>交叉链接</strong>: 建立全面的内部链接系统，关联相关概念
- <strong>章节映射</strong>: 模板和示例均与学习目标明确关联

#### 学习指南增强
- **📚 全面的学习目标**: 重组学习指南，使其与 8 章体系保持一致
- **🎯 基于章节的评估**: 每章均包含具体的学习目标和实践练习
- **📋 进度跟踪**: 每周学习计划，包含可衡量的成果和完成清单
- **❓ 评估问题**: 每章均提供知识验证问题，并设定专业成果目标
- **🛠实践练习**: 结合真实部署场景和故障排除的动手活动
- **📊 技能进阶**: 明确地从基础概念进阶到企业级模式，并注重职业发展
- **🎓 认证框架**: 专业发展成果和社区认可体系
- **⏱时间安排管理**: 结构化的 10 周学习计划，包含里程碑验证

### [v3.1.0] - 2025-09-17

#### 增强多智能体 AI 解决方案
**此版本通过改进智能体命名和文档，优化了多智能体零售解决方案.**

#### 变更
- <strong>多智能体术语</strong>: 在整个零售多智能体解决方案中，将“Cora agent”替换为“Customer agent”，使其更易于理解
- <strong>智能体架构</strong>: 更新所有文档、ARM 模板和代码示例，统一使用“Customer agent”命名
- <strong>配置示例</strong>: 采用更新后的命名约定，改进智能体配置模式
- <strong>文档一致性</strong>: 确保所有引用均使用专业且描述明确的智能体名称

#### 增强
- **ARM 模板包**: 更新 retail-multiagent-arm-template 中的 Customer agent 引用
- <strong>架构图</strong>: 更新 Mermaid 图表中的智能体命名
- <strong>代码示例</strong>: Python 类和实现示例现在使用 CustomerAgent 命名
- <strong>环境变量</strong>: 更新所有部署脚本以使用 CUSTOMER_AGENT_NAME 约定

#### 改进
- <strong>开发者体验</strong>: 文档中对智能体角色和职责的说明更加清晰
- <strong>生产就绪性</strong>: 更符合企业命名约定
- <strong>学习材料</strong>: 采用更直观的智能体命名，便于教学
- <strong>模板易用性</strong>: 更容易理解智能体功能和部署模式

#### 技术细节
- 更新 Mermaid 架构图，使用 CustomerAgent 引用
- 在 Python 示例中将 CoraAgent 类名替换为 CustomerAgent
- 修改 ARM 模板 JSON 配置，使用“customer”智能体类型
- 将环境变量从 CORA_AGENT_* 更新为 CUSTOMER_AGENT_* 模式
- 更新所有部署命令和容器配置

### [v3.0.0] - 2025-09-12

#### 重大变更 - 聚焦 AI 开发者并集成 Microsoft Foundry
**此版本将代码库改造为全面的 AI 学习资源，并集成 Microsoft Foundry.**

#### 新增
- **🤖 AI 优先学习路径**: 全面重组内容，优先面向 AI 开发者和工程师
- **Microsoft Foundry 集成指南**: 提供将 AZD 连接到 Microsoft Foundry 服务的完整文档
- **AI 模型部署模式**: 详细介绍模型选择、配置和生产部署策略的指南
- **AI 工作坊实验**: 为期 2-3 小时的动手工作坊，学习如何将 AI 应用转换为可通过 AZD 部署的解决方案
- **AI 生产环境最佳实践**: 可用于企业的模式，支持扩展、监控和保护 AI 工作负载
- **AI 专属故障排除指南**: 全面排查 Microsoft Foundry Models、Cognitive Services 和 AI 部署问题
- **AI 模板库**: 精选 Microsoft Foundry 模板，并标注复杂度评级
- <strong>工作坊材料</strong>: 完整的工作坊结构，包含实践实验和参考资料

#### 增强
- **README 结构**: 面向 AI 开发者，并纳入来自 Microsoft Foundry Discord 的 45% 社区兴趣数据
- <strong>学习路径</strong>: 在面向学生和 DevOps 工程师的传统路径之外，提供专门的 AI 开发者学习路径
- <strong>模板推荐</strong>: 精选 AI 模板，包括 azure-search-openai-demo、contoso-chat 和 openai-chat-app-quickstart
- <strong>社区整合</strong>: 增强 Discord 社区支持，提供 AI 专属频道和讨论

#### 安全与生产环境侧重
- <strong>托管标识模式</strong>: AI 专属身份验证和安全配置
- <strong>成本优化</strong>: 跟踪令牌用量并控制 AI 工作负载预算
- <strong>多区域部署</strong>: 全球部署 AI 应用的策略
- <strong>性能监控</strong>: AI 专属指标和 Application Insights 集成

#### 文档质量
- <strong>线性课程结构</strong>: 按照逻辑顺序，从入门逐步学习高级 AI 部署模式
- **已验证的 URL**: 已验证所有外部代码库链接，确保其可访问
- <strong>完整参考资料</strong>: 已验证所有内部文档链接，确保其有效
- <strong>生产就绪</strong>: 包含真实示例的企业部署模式

### [v2.0.0] - 2025-09-09

#### 重大变更 - 代码库重组与专业化改进
**此版本对代码库结构和内容呈现进行了重大改造.**

#### 新增
- <strong>结构化学习框架</strong>: 所有文档页面现在都包含简介、学习目标和学习成果部分
- <strong>导航系统</strong>: 添加了“上一课”/和“下一课”链接，贯穿所有文档，引导学习者循序渐进
- <strong>学习指南</strong>: 全面的 study-guide.md，包含学习目标、练习和评估材料
- <strong>专业呈现</strong>: 移除所有表情符号图标，以改善无障碍性并提升专业观感
- <strong>增强内容结构</strong>: 改进学习材料的组织方式和逻辑流程

#### 变更
- <strong>文档格式</strong>: 统一所有文档，采用一致的、以学习为中心的结构
- <strong>导航流程</strong>: 为所有学习材料设计了符合逻辑的学习进度
- <strong>内容呈现</strong>: 移除装饰元素，改用清晰、专业的格式
- <strong>链接结构</strong>: 更新所有内部链接，以支持新的导航系统

#### 改进
- <strong>无障碍性</strong>: 移除对表情符号的依赖，以提高屏幕阅读器兼容性
- <strong>专业外观</strong>: 简洁的学术风格呈现，适用于企业学习
- <strong>学习体验</strong>: 采用结构化方法，为每节课明确设定目标和成果
- <strong>内容组织</strong>: 改进逻辑流程，并加强相关主题之间的联系

### [v1.0.0] - 2025-09-09

#### 初始版本 - 全面的 AZD 学习代码库

#### 新增
- <strong>核心文档结构</strong>
  - 完整的入门指南系列
  - 全面的部署和资源预配文档
  - 详细的故障排除资源和调试指南
  - 部署前验证工具和流程

- <strong>入门模块</strong>
  - AZD 基础知识：核心概念和术语
  - 安装指南：针对各平台的设置说明
  - 配置指南：环境设置和身份验证
  - 首个项目教程：循序渐进的动手学习

- <strong>部署和资源预配模块</strong>
  - 部署指南：完整的工作流文档
  - 资源预配指南：使用 Bicep 实现基础设施即代码
  - 生产部署最佳实践
  - 多服务架构模式

- <strong>部署前验证模块</strong>
  - 容量规划：验证 Azure 资源可用性
  - SKU 选择：全面的服务层级指南
  - 飞行前检查：自动化验证脚本 (PowerShell 和 Bash)
  - 成本估算和预算规划工具

- <strong>故障排除模块</strong>
  - 常见问题：经常遇到的问题及解决方案
  - 调试指南：系统化的故障排除方法
  - 高级诊断技术和工具
  - 性能监控和优化

- <strong>资源和参考资料</strong>
  - 命令速查表：常用命令的快速参考
  - 术语表：全面的术语和缩略语释义
  - 常见问题：常见问题的详细解答
  - 外部资源链接和社区资源

- <strong>示例和模板</strong>
  - 简单 Web 应用示例
  - 静态网站部署模板
  - 容器应用配置
  - 数据库集成模式
  - 微服务架构示例
  - 无服务器函数实现

#### 功能特性
- <strong>多平台支持</strong>: 提供适用于 Windows、macOS 和 Linux 的安装与配置指南
- <strong>覆盖多个技能级别</strong>: 内容适用于从学生到专业开发者的不同人群
- <strong>注重实践</strong>: 动手示例和真实场景
- <strong>内容全面</strong>: 涵盖从基础概念到高级企业级模式
- <strong>安全优先的方法</strong>: 在整个内容中融入安全最佳实践
- <strong>成本优化</strong>: 提供经济高效的部署和资源管理指导

#### 文档质量
- <strong>详细的代码示例</strong>: 实用且经过测试的代码示例
- <strong>分步说明</strong>: 清晰且可执行的指导
- <strong>全面的错误处理</strong>: 常见问题的故障排除指南
- <strong>融入最佳实践</strong>: 行业标准和建议
- <strong>版本兼容性</strong>: 与最新 Azure 服务和 azd 功能保持同步

## 未来计划改进

### 版本 3.1.0 (计划中)
#### AI 平台扩展
- <strong>多模型支持</strong>: 适用于 Hugging Face、Azure Machine Learning 和自定义模型的集成模式
- **AI 智能体框架**: LangChain、Semantic Kernel 和 AutoGen 部署模板
- **高级 RAG 模式**: Azure AI Search 以外的向量数据库选项 (Pinecone、Weaviate 等)
- **AI 可观测性**: 增强对模型性能、令牌用量和响应质量的监控

#### 开发者体验
- **VS Code 扩展**: 集成式 AZD + Microsoft Foundry 开发体验
- **GitHub Copilot 集成**: 借助 AI 生成 AZD 模板
- <strong>交互式教程</strong>: 针对 AI 场景的动手编码练习，并提供自动验证
- <strong>视频内容</strong>: 面向视觉型学习者的补充视频教程，聚焦 AI 部署

### 版本 4.0.0 (计划中)
#### 企业级 AI 模式
- <strong>治理框架</strong>: AI 模型治理、合规性和审计追踪
- **多租户 AI**: 为多个客户提供相互隔离的 AI 服务的模式
- **边缘 AI 部署**: 与 Azure IoT Edge 和容器实例集成
- **混合云 AI**: AI 工作负载的多云和混合部署模式

#### 高级功能
- **AI 管道自动化**: 与 Azure Machine Learning 管道集成 MLOps
- <strong>高级安全</strong>: 零信任模式、专用终结点和高级威胁防护
- <strong>性能优化</strong>: 适用于高吞吐量 AI 应用的高级调优和扩展策略
- <strong>全球分发</strong>: AI 应用的内容交付和边缘缓存模式

### 版本 3.0.0 (计划中) - 已由当前版本取代
#### 提议新增内容 - 已在 v3.0.0 中实现
- ✅ **AI 聚焦内容**: 全面集成 Microsoft Foundry (已完成)
- ✅ <strong>交互式教程</strong>: AI 动手工作坊实验 (已完成)
- ✅ <strong>高级安全模块</strong>: AI 专属安全模式 (已完成)
- ✅ <strong>性能优化</strong>: AI 工作负载调优策略 (已完成)

### 版本 2.1.0 (计划中) - 在 v3.0.0 中部分实现
#### 次要增强 - 部分已在当前版本中完成
- ✅ <strong>更多示例</strong>: 面向 AI 的部署场景 (已完成)
- ✅ <strong>扩展常见问题</strong>: AI 特定问题与故障排除 (已完成)
- <strong>工具集成</strong>: 增强的 IDE 和编辑器集成指南
- ✅ <strong>监控扩展</strong>: 针对 AI 的监控和警报模式 (已完成)

#### 仍计划在未来版本中推出
- <strong>移动设备友好型文档</strong>: 适用于移动设备学习的响应式设计
- <strong>离线访问</strong>: 可下载的文档包
- **增强的 IDE 集成**: 适用于 AZD + AI 工作流的 VS Code 扩展
- <strong>社区仪表板</strong>: 实时社区指标和贡献跟踪

## 为变更日志做贡献

### 报告变更
为此存储库做贡献时，请确保变更日志条目包含：

1. <strong>版本号</strong>: 遵循语义化版本控制 (major.minor.patch)
2. <strong>日期</strong>: 以 YYYY-MM-DD 格式表示的发布或更新日期
3. <strong>类别</strong>: Added、Changed、Deprecated、Removed、Fixed、Security
4. <strong>清晰的描述</strong>: 对变更内容的简洁描述
5. <strong>影响评估</strong>: 变更对现有用户的影响

### 变更类别

#### 新增
- 新功能、文档章节或能力
- 新示例、模板或学习资源
- 其他工具、脚本或实用程序

#### 变更
- 对现有功能或文档的修改
- 提升清晰度或准确性的更新
- 内容或组织结构的重组

#### 弃用
- 正在逐步淘汰的功能或方法
- 计划移除的文档章节
- 已有更好替代方案的方法

#### 移除
- 不再相关的功能、文档或示例
- 过时的信息或已弃用的方法
- 冗余或已合并的内容

#### 修复
- 修正文档或代码中的错误
- 解决已报告的问题或故障
- 提高准确性或功能性

#### 安全
- 与安全相关的改进或修复
- 安全最佳实践的更新
- 修复安全漏洞

### 语义化版本控制指南

#### 主版本 (X.0.0)
- 需要用户采取操作的重大变更
- 内容或组织结构的重大重组
- 改变基本方法或方法论的变更

#### 次版本 (X.Y.0)
- 新增功能或内容
- 保持向后兼容性的增强
- 更多示例、工具或资源

#### 补丁版本 (X.Y.Z)
- 错误修复和更正
- 对现有内容的细微改进
- 说明和小幅增强

## 社区反馈与建议

我们积极鼓励社区提供反馈，以改进此学习资源：

### 如何提供反馈
- **GitHub Issues**: 报告问题或提出改进建议 (欢迎反馈 AI 相关问题)
- **Discord 讨论**: 分享想法并参与 Microsoft Foundry 社区交流
- <strong>拉取请求</strong>: 直接贡献内容改进，尤其是 AI 模板和指南
- **Microsoft Foundry Discord**: 参与 #用于 AZD + AI 讨论的 Azure 频道
- <strong>社区论坛</strong>: 参与更广泛的 Azure 开发者讨论

### 反馈类别
- **AI 内容准确性**: 更正有关 AI 服务集成和部署的信息
- <strong>学习体验</strong>: 改进 AI 开发者学习流程的建议
- **缺少的 AI 内容**: 请求提供更多 AI 模板、模式或示例
- <strong>无障碍性</strong>: 满足不同学习需求的改进
- **AI 工具集成**: 改进 AI 开发工作流集成的建议
- **生产环境 AI 模式**: 企业 AI 部署模式请求

### 响应承诺
- <strong>问题响应</strong>: 报告问题后 48 小时内响应
- <strong>功能请求</strong>: 一周内评估
- <strong>社区贡献</strong>: 一周内审核
- <strong>安全问题</strong>: 最高优先级，快速响应

## 维护计划

### 定期更新
- <strong>每月审查</strong>: 内容准确性和链接验证
- <strong>每季度更新</strong>: 重大内容新增和改进
- <strong>每半年审查</strong>: 全面重组和增强
- <strong>年度发布</strong>: 包含重大改进的主版本更新

### 监控与质量保证
- <strong>自动化测试</strong>: 定期验证代码示例和链接
- <strong>整合社区反馈</strong>: 定期采纳用户建议
- <strong>技术更新</strong>: 与最新 Azure 服务和 azd 版本保持一致
- <strong>无障碍性审查</strong>: 定期检查是否符合包容性设计原则

## 版本支持政策

### 当前版本支持
- <strong>最新主版本</strong>: 提供完整支持并定期更新
- <strong>上一个主版本</strong>: 提供 12 个月的安全更新和关键修复
- <strong>旧版本</strong>: 仅提供社区支持，不提供官方更新

### 迁移指南
发布主版本时，我们会提供：
- <strong>迁移指南</strong>: 分步过渡说明
- <strong>兼容性说明</strong>: 有关重大变更的详细信息
- <strong>工具支持</strong>: 协助迁移的脚本或实用程序
- <strong>社区支持</strong>: 专门解答迁移问题的论坛

---

<strong>导航</strong>
- <strong>上一课</strong>: [学习指南](resources/study-guide.md)
- <strong>下一课</strong>: 返回 [主 README](README.md)

<strong>保持最新</strong>: 关注此存储库，以接收有关新版本和学习材料重要更新的通知。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->