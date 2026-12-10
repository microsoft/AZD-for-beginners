# 常见问题 (FAQ)

<strong>按章节获取帮助</strong>
- **📚 课程主页**: [AZD For Beginners](../README.md)
- **🚆 安装问题**: [第 1 章：安装与设置](../docs/chapter-01-foundation/installation.md)
- **🤖 AI 问题**: [第 2 章：AI 优先开发](../docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🔧 故障排查**: [第 7 章：故障排查与调试](../docs/chapter-07-troubleshooting/common-issues.md)

## 简介

本综合 FAQ 解答有关 Azure Developer CLI (azd) 和 Azure 部署的常见问题。您可以快速找到常见问题的解决方案，了解最佳实践，并澄清有关 azd 概念和工作流的疑问。

## 学习目标

阅读本 FAQ 后，您将：
- 快速找到常见 Azure Developer CLI 问题的答案
- 通过实用的问答形式理解关键概念和术语
- 获取常见问题和错误场景的故障排查方案
- 通过有关优化的常见问题学习最佳实践
- 通过专家级问题了解高级功能和能力
- 高效查阅成本、安全和部署策略方面的指导

## 学习成果

通过经常参考本 FAQ，您将能够：
- 使用提供的解决方案独立解决常见 Azure Developer CLI 问题
- 就部署策略和配置做出明智决策
- 理解 azd 与其他 Azure 工具和服务之间的关系
- 根据社区经验和专家建议应用最佳实践
- 有效排查身份验证、部署和配置问题
- 利用 FAQ 中的见解和建议优化成本和性能

## 目录

- [入门](#getting-started)
- [身份验证与访问](#authentication--access)
- [模板与项目](#templates--projects)
- [部署与基础设施](#deployment--infrastructure)
- [配置与环境](#configuration--environments)
- [故障排查](#troubleshooting)
- [成本与计费](#cost--billing)
- [最佳实践](#best-practices)
- [高级主题](#advanced-topics)

---

## 入门

### 问：什么是 Azure Developer CLI (azd)?
<strong>答</strong>: Azure Developer CLI (azd) 是一款以开发人员为中心的命令行工具，可缩短将应用程序从本地开发环境部署到 Azure 所需的时间。它通过模板提供最佳实践，并协助完成整个部署生命周期。

### 问：azd 与 Azure CLI 有何不同？
<strong>答</strong>: 
- **Azure CLI**: 用于管理 Azure 资源的通用工具
- **azd**: 面向开发人员的应用程序部署工作流工具
- azd 有自己的身份验证和部署工作流；Azure CLI 是一个独立的互补工具
- azd 包含模板、环境管理和部署自动化功能

### 问：使用 azd 是否需要安装 Azure CLI？
<strong>答</strong>: 核心 AZD 工作流不需要。使用以下命令进行身份验证： `azd auth login`。当模板钩子或练习明确运行 `az` 命令时，请单独安装 Azure CLI。

### 问：azd 支持哪些编程语言？
<strong>答</strong>: azd 不限于特定语言，支持：
- Node.js/JavaScript/TypeScript
- Python
- .NET/C#
- Java
- Go
- PHP
- 静态网站
- 容器化应用程序

### 问：我可以在现有项目中使用 azd 吗？
<strong>答</strong>: 可以! 您可以选择：
1. 使用 `azd init` 为现有项目添加 azd 配置
2. 调整现有项目，使其符合 azd 模板结构
3. 基于现有架构创建自定义模板

### 问：Foundry 扩展正式发布后有哪些变化？
<strong>答</strong>: 该 `microsoft.foundry` 扩展包于 2026 年 11 月 5 日达到 1.0 版本并正式发布。使用 AZD 1.37.0 或更高版本时，可使用 `azd ext install microsoft.foundry` 安装 agents、connections、inspector、projects、routines、skills 和 toolboxes 七个核心扩展。它不是新的命令命名空间，其组件分别管理版本。评估、数据集、微调和自定义模型需单独安装；可选预览功能不会因为扩展包正式发布而自动成为正式功能。

该 [托管代理演练](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) 使用 Python 3.13 或更高版本以及当前版本的 uv。 `azd ai agent run` 会在本地打开 Agent Inspector，但模型调用仍使用 Azure 并产生费用。代码模式下的 `azd deploy` 会上传源代码进行远程构建，无需在本地构建容器。

### 问： `azd down` 会从现有 Foundry 项目中移除托管代理吗？
<strong>答</strong>: 对于托管代理快速入门中所述的复用项目路径，不会：项目、托管代理和其他资源都会保留。请单独移除不需要的资源，不要删除共享资源。如果环境创建了新的 Foundry 项目， `azd down` 会删除其资源组及其中的所有内容。确认前请查看 [清理指南](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#7-clean-up-deliberately) 和删除提示。

---

## 身份验证与访问

### 问：如何使用 azd 向 Azure 进行身份验证？
<strong>答</strong>: 使用 `azd auth login` ，这会打开浏览器窗口进行 Azure 身份验证。对于 CI/CD 场景，请使用服务主体或托管标识。

### 问：我可以将 azd 与多个 Azure 订阅一起使用吗？
<strong>答</strong>: 可以。使用 `azd env set AZURE_SUBSCRIPTION_ID <subscription-id>` 指定每个环境要使用的订阅。

### 问：使用 azd 部署需要哪些权限？
<strong>答</strong>: 通常需要：
- **Contributor** 资源组或订阅上的角色
- **User Access Administrator** 如果部署需要角色分配的资源，则需要此角色
- 具体权限因模板和部署的资源而异

### 问：我可以在 CI/CD 管道中使用 azd 吗？
<strong>答</strong>: 当然可以! azd 专为 CI/CD 集成而设计。使用服务主体进行身份验证，并通过环境变量进行配置。

### 问：如何在 GitHub Actions 中处理身份验证？
<strong>答</strong>: 优先使用工作负载标识联合 (OIDC)，并通过以下方式配置： `azd pipeline config`。生成的工作流会安装 AZD，并使用联合标识直接对 AZD 进行身份验证。仅使用 `azure/login` 步骤不会建立 AZD 登录。现有作业中的登录步骤如下：
```yaml
permissions:
  contents: read
  id-token: write
steps:
  - uses: actions/checkout@v7
  - uses: Azure/setup-azd@v2
  - run: >-
      azd auth login
      --client-id "${{ vars.AZURE_CLIENT_ID }}"
      --tenant-id "${{ vars.AZURE_TENANT_ID }}"
      --federated-credential-provider github
```

登录后，配置预期的 AZD 环境、订阅和位置，然后预配或部署。标识的联合凭据必须信任工作流的存储库/引用或 GitHub 环境，其 Azure 角色也必须允许所请求的操作。

---

## 模板与项目

### 问：在哪里可以找到 azd 模板？
<strong>答</strong>: 
- 官方和社区模板： [Awesome AZD](https://azure.github.io/awesome-azd/)
- 社区模板：在 GitHub 中搜索“azd-template”
- 使用 `azd template list` 浏览可用模板

### 问：如何创建自定义模板？
<strong>答</strong>: 
1. 从现有模板结构入手
2. 修改 `azure.yaml`、基础设施文件和应用程序代码
3. 使用以下命令进行充分测试： `azd up`
4. 使用适当的标签发布到 GitHub

### 问：我可以不使用模板直接使用 azd 吗？
<strong>答</strong>: 可以，在现有项目中使用 `azd init` 创建必要的配置文件。您需要手动配置 `azure.yaml` 和基础设施文件。

### 问：官方模板和社区模板有什么区别？
<strong>答</strong>: 
- <strong>官方模板</strong>: 由 Microsoft 维护，定期更新，并提供全面的文档
- <strong>社区模板</strong>: 由开发人员创建，可能针对特定用例，质量和维护情况各不相同

### 问：如何更新项目中的模板？
<strong>答</strong>: 模板不会自动更新。您可以：
1. 手动比较并合并源模板中的更改
2. 使用更新后的模板通过以下命令重新开始： `azd init` 并使用更新后的模板
3. 从更新后的模板中挑选特定改进并合并

---

## 部署与基础设施

### 问：azd 可以部署哪些 Azure 服务？
<strong>答</strong>: azd 可以通过 Bicep/ARM 模板部署任何 Azure 服务，包括：
- App Services、Container Apps、Functions
- 数据库 (SQL、PostgreSQL、Cosmos DB)
- Storage、Key Vault、Application Insights
- 网络、安全和监视资源

### 问：我可以部署到多个区域吗？
<strong>答</strong>: 可以，在 Bicep 模板中配置多个区域，并为每个环境适当地设置位置参数。

### 问：如何处理数据库架构迁移？
<strong>答</strong>: 在以下文件中使用部署钩子： `azure.yaml`:
```yaml
hooks:
  postdeploy:
    posix:
      run: ./scripts/migrate-database.sh
    windows:
      run: ./scripts/migrate-database.ps1
```

### 问：我可以只部署基础设施而不部署应用程序吗？
<strong>答</strong>: 可以，使用 `azd provision` 仅部署模板中定义的基础设施组件。

### 问：如何部署到现有 Azure 资源？
<strong>答</strong>: 如果模板支持，就可以。使用 Bicep 的 `existing` 声明或模板文档中指定的现有资源参数引用现有资源，并将应用程序服务映射到预期目标。这不会导入资源所有权，也不会自动创建缺失的权限。部署前请检查模板。

### 问：我可以使用 Terraform 代替 Bicep 吗？
<strong>答</strong>: 可以。AZD 同时支持 Terraform 和 Bicep。选择基于 Terraform 的模板，或在 `infra.provider: terraform` 中配置 `azure.yaml`，并提供适当的 Terraform 文件和状态/后端配置。请参阅 [Terraform 工作流](https://learn.microsoft.com/azure/developer/azure-developer-cli/use-terraform-for-azd).

---

## 配置与环境

### 问：如何管理不同的环境 (开发、预发布、生产)?
<strong>答</strong>: 使用以下命令创建独立环境： `azd env new <environment-name>` 并为每个环境配置不同的设置：
```bash
azd env new development
azd env new staging  
azd env new production
```

### 问：环境配置存储在哪里？
<strong>答</strong>: 存储在项目目录中的 `.azure` 文件夹中。每个环境都有自己的文件夹，其中包含配置文件。

### 问：如何设置特定于环境的配置？
<strong>答</strong>: 使用 `azd env set` 配置环境变量：
```bash
azd env set AZURE_LOCATION eastus
azd env set DATABASE_TIER Basic
```

### 问：我可以在团队成员之间共享环境配置吗？
<strong>答</strong>: 该 `.azure` 文件夹包含敏感信息，不应提交到版本控制。请改为：
1. 记录所需的环境变量
2. 使用部署脚本设置环境
3. 使用 Azure Key Vault 存储敏感配置

### 问：如何覆盖模板默认值？
<strong>答</strong>: 设置与模板参数对应的环境变量：
```bash
azd env set AZURE_LOCATION westus2
azd env set SKU_NAME "B1"
```

只有模板使用的变量才会影响部署。 `SKU_NAME` 上方是自定义输入示例，并非通用 AZD 设置。

---

## 故障排查

### 问：为什么 `azd up` 失败？
<strong>答</strong>: 常见原因：
1. <strong>身份验证问题</strong>: 运行 `azd auth login`
2. <strong>权限不足</strong>: 检查 Azure 角色分配
3. <strong>资源命名冲突</strong>: 检查冲突的资源和模板的命名输入；需要隔离时，使用 `azd env new` 创建独立环境
4. **配额/容量问题**: 检查区域可用性
5. <strong>模板错误</strong>: 验证 Bicep 模板

### 问：如何调试部署失败问题？
<strong>答</strong>: 
1. 使用 `azd deploy --debug` 获取详细输出
2. 检查 Azure 门户中的部署历史记录
3. 查看 Azure 门户中的活动日志
4. 使用 `azd show` 显示当前环境状态

### 问：为什么我的环境变量不起作用？
<strong>答</strong>: 请检查：
1. 变量名称与模板参数完全匹配
2. 包含空格的值已正确加引号
3. 已选择环境： `azd env select <environment>`
4. 变量设置在正确的环境中

### 问：如何清理失败的部署？
<strong>答</strong>: 
```bash
azd down
```
请先检查所选环境和删除确认信息。这会删除已预配的 Azure 资源，但不会删除本地 `.azure` 环境配置。 `--purge` 还会请求永久删除支持的软删除资源，并且可能受到保留策略/清除保护的阻止；这不是常规恢复步骤。

### 问：为什么部署后无法访问我的应用程序？
<strong>答</strong>: 请检查：
1. 部署已成功完成
2. 应用程序正在运行 (检查 Azure 门户中的日志)
3. 网络安全组允许流量
4. DNS/自定义域已正确配置

---

## 成本与计费

### 问：azd 部署会产生多少费用？
<strong>答</strong>: 费用取决于：
- 部署的 Azure 服务
- 服务层级/所选 SKU
- 区域定价差异
- 使用模式

使用 [Azure 定价计算器](https://azure.microsoft.com/pricing/calculator/) 估算费用。

### 问：如何控制 azd 部署的成本？
<strong>答</strong>: 
1. 为开发环境使用较低层级的 SKU
2. 设置 Azure 预算和警报
3. 使用 `azd down` 在不需要时移除资源
4. 选择合适的区域 (费用因位置而异)
5. 使用 Azure 成本管理工具

### 问：azd 模板有免费层选项吗？
<strong>答</strong>：某些服务提供免费 SKU 或每月额度，但需符合资格要求，并受托管计划、区域和订阅限制的约束。这并不意味着整个模板都是免费的：数据库、搜索、网络、注册表、遥测和模型推理都可能单独产生费用。部署前，请查看 [Azure 免费服务列表](https://azure.microsoft.com/free/)，并确认每项资源的当前定价。

### 问：如何在部署前估算成本？
<strong>答</strong>： 
1. 查看模板的 `main.bicep`，了解会创建哪些资源
2. 使用 Azure 定价计算器并选择具体的 SKU
3. 先部署到开发环境，以监控实际成本
4. 使用 Azure 成本管理进行详细的成本分析

---

## 最佳实践

### 问：azd 项目结构有哪些最佳实践？
<strong>答</strong>： 
1. 将应用程序代码与基础设施分开
2. 在 `azure.yaml` 中使用有意义的服务名称
3. 在构建脚本中实现适当的错误处理
4. 使用特定于环境的配置
5. 编写全面的文档

### 问：如何在 azd 中组织多个服务？
<strong>答</strong>：使用推荐的结构：
```
├── src/
│   ├── web/          # Frontend service
│   ├── api/          # Backend service  
│   └── worker/       # Background service
├── infra/            # Infrastructure templates
├── azure.yaml        # azd configuration
└── README.md         # Project documentation
```

### 问：是否应该将 `.azure` 文件夹提交到版本控制？
<strong>答</strong>：**不应该！** `.azure` 文件夹包含敏感信息。请将它添加到 `.gitignore`：
```gitignore
.azure/
```

### 问：如何处理机密和敏感配置？
<strong>答</strong>： 
1. 使用 Azure Key Vault 存储机密
2. 在应用程序配置中引用 Key Vault 机密
3. 切勿将机密提交到版本控制
4. 使用托管标识进行服务到服务的身份验证

### 问：使用 azd 进行 CI/CD 的推荐方法是什么？
<strong>答</strong>： 
1. 为每个阶段使用单独的环境（开发/预演/生产）
2. 在部署前实施自动化测试
3. 使用服务主体进行身份验证
4. 将敏感配置存储在管道机密/变量中
5. 为生产部署设置审批关卡

---

## 高级主题

### 问：我可以通过自定义功能扩展 azd 吗？
<strong>答</strong>：可以，通过 `azure.yaml` 中的部署挂钩：
```yaml
hooks:
  predeploy:
    run: ./scripts/custom-setup.sh
  postdeploy:
    run: ./scripts/custom-config.sh
```

### 问：如何将 azd 集成到现有的 DevOps 流程中？
<strong>答</strong>： 
1. 在现有管道脚本中使用 azd 命令
2. 在各个团队中统一使用 azd 模板
3. 与现有的监控和警报系统集成
4. 使用 azd 的 JSON 输出进行管道集成

### 问：我可以将 azd 与 Azure DevOps 配合使用吗？
<strong>答</strong>：可以，azd 适用于任何 CI/CD 系统。创建使用 azd 命令的 Azure DevOps 管道。

### 问：如何为 azd 做贡献或创建社区模板？
<strong>答</strong>： 
1. **azd 工具**：为 [Azure/azure-dev](https://github.com/Azure/azure-dev) 做贡献
2. <strong>模板</strong>：遵循 [Awesome AZD 展示库的贡献说明](https://github.com/Azure/awesome-azd#3-contribute-to-gallery)
3. <strong>文档</strong>：为 [MicrosoftDocs/azure-dev-docs](https://github.com/MicrosoftDocs/azure-dev-docs) 中的文档做贡献

### 问：azd 的路线图是什么？
<strong>答</strong>：查看[官方路线图](https://github.com/Azure/azure-dev/projects)，了解计划推出的功能和改进。

### 问：如何从其他部署工具迁移到 azd？
<strong>答</strong>： 
1. 分析当前的部署架构
2. 创建对应的 Bicep 模板
3. 配置 `azure.yaml`，使其与当前服务相匹配
4. 在开发环境中进行全面测试
5. 逐步迁移各个环境

---

## 还有疑问？

### <strong>先搜索</strong>
- 查看[官方文档](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- 搜索 [GitHub 问题](https://github.com/Azure/azure-dev/issues)，查找类似问题

### <strong>获取帮助</strong>
- [GitHub 讨论区](https://github.com/Azure/azure-dev/discussions) - 社区支持
- [Stack Overflow](https://stackoverflow.com/questions/tagged/azure-developer-cli) - 技术问题
- [Azure Discord](https://discord.gg/azure) - 实时社区聊天

### <strong>报告问题</strong>
- [GitHub 问题](https://github.com/Azure/azure-dev/issues/new) - 错误报告和功能请求
- 请附上相关日志、错误消息和重现步骤

### <strong>了解更多</strong>
- [Azure Developer CLI 文档](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure 架构中心](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure Well-Architected Framework](https://learn.microsoft.com/en-us/azure/well-architected/)

---

*技术指南审核日期：2026 年 11 月 4 日。请根据你的订阅和区域确认云服务的可用性和定价。*

---

<strong>导航</strong>
- <strong>上一课</strong>：[术语表](glossary.md)
- <strong>下一课</strong>：[学习指南](study-guide.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->