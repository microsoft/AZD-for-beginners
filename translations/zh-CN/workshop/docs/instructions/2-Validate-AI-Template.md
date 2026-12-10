# 2. 验证模板

> 截至 2026 年 11 月 4 日，已根据 AZD 1.37.2 和当前示例审查源指南。屏幕截图仅供说明；门户导航、模板默认值和服务可用性可能会发生变化。本次审查未执行实时 Azure 部署。

> [!TIP]
> **完成本模块后，你将能够：**

    - [ ] Identify the sample's prerequisites and intended resources
    - [ ] Deploy the selected template into an intentional environment
    - [ ] Verify the application and agent behavior separately from deployment success
    - [ ] **Lab 2:** Record evidence of a working baseline, or an actionable deployment blocker

---

## 1. 检查先决条件

[Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/) 使用模板的配置、基础结构和代码来管理应用程序部署。检查已安装的版本：

```bash
azd version
```

如有必要，请使用[当前安装/更新说明](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)。经过审查的示例声明使用 AZD `>=1.14.0`，但建议使用当前受支持的版本。可选的 AI 扩展有各自的版本要求；此示例的常规 `azd up` 工作流不需要 agents 扩展。

在预配之前，请阅读示例的 [Azure 帐户设置](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/azure_account_setup.md)和[部署指南](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deployment.md)。确认订阅、权限、模型可用性、区域配额和预期费用。Azure 免费帐户并不保证能够使用所有必需服务，也不保证这些服务都可免费使用。

## 2. 打开所选示例

使用模块 1 中初始化的 [Get Started with AI Agents](https://github.com/Azure-Samples/get-started-with-ai-agents)存储库。如果尚未初始化，请选择以下任一替代方案：

- 打开[示例的 Codespace](https://github.com/codespaces/new/Azure-Samples/get-started-with-ai-agents)。
- 克隆示例并按照其本地/开发容器设置说明操作。
- 在<strong>空目录</strong>中运行：

```bash
azd init --template Azure-Samples/get-started-with-ai-agents .
```

请勿在现有项目上再次初始化模板。后续命令应从包含 `azure.yaml` 的示例根目录运行，而不是从课程存储库根目录运行。

此示例在 Container Apps 中托管由智能体支持的聊天应用，并预配支持性的 Foundry 资源。请查看当前架构和可选服务，不要将旧屏幕截图视为确切的资源清单。

![架构示意图](../../../../../translated_images/zh-CN/architecture.8cec470ec15c65c7.webp)

## 3. 有意进行部署

```bash
azd auth login
azd up
```

查看提示：

1. 选择唯一的 AZD 环境名称。
2. 选择预期使用的订阅，而不只是选择最先显示的订阅。
3. 选择支持所需模型/版本/SKU 且符合配额要求的区域。
4. 阅读预配、部署和部署后挂钩的输出。

经审查的默认值包括 `gpt-5-mini`、版本 `2025-08-07` 和 `GlobalStandard`。请检查已初始化的模板以及[受支持的模型/区域组合](https://learn.microsoft.com/azure/ai-services/agents/concepts/model-region-support)。没有任何区域能保证始终可用。

部署所需时间各不相同。如果预配失败，请保留错误信息，并在重试前修复原因。不要将删除部署或永久清除资源作为通用故障排除步骤。

## 4. 验证应用程序

```bash
azd show
```

打开 `api_and_frontend` 的终结点，或在[Azure 门户](https://portal.azure.com/)的部署资源组中查找 Container App。如果需要登录，请按照示例的访问/身份验证说明操作；不要为了通过冒烟测试而禁用身份验证。

![应用程序屏幕示意图](../../../../../translated_images/zh-CN/03-test-application.471910da12c3038e.webp)

尝试几个[示例问题](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/sample_questions.md)：

- 一个常见的事实性问题。
- 一个答案应存在于示例上传文档中的问题。
- 一个无法根据这些文档回答的问题。

验证 UI 是否加载、API 是否响应、检索是否使用了预期数据、引用是否与源内容相符，以及是否恰当地处理了无法回答的问题。仅收到成功的 `azd up` 消息并不能证明这些结果都已实现。

## 5. 检查已部署的智能体

在 [Foundry 门户](https://ai.azure.com/)中打开项目。在经过审查的门户工作流中，选择 **Build**，然后选择 **Agents**，并找到示例创建的智能体。导航标签可能会发生变化。

记录以下信息：

- 智能体名称和版本。
- 配置的模型部署。
- 实际指令和已启用的工具。
- 已连接的文件或搜索索引，以及设置是否成功完成。

经审查的示例在其评估测试中使用 `agent_name:agent_version` 格式的智能体标识符。不要将旧屏幕截图中的经典智能体/线程标识符复制到较新的 API 工作流中。

将上传的文档与已初始化版本中的 `src/files/` 进行比较。较早的屏幕截图显示有 32 个文件；此数量并不保证是当前默认值。请根据实际合成源数据验证任何关于示例客户/产品的回答，并且不要为本练习上传真实客户数据。

## 6. 与 Playground 进行比较

在 Foundry 中打开所选智能体的 Playground，并提出相同的检索问题。比较已配置的智能体版本、工具、引用和回答质量与已部署应用程序的差异。

响应具有概率性；逐字匹配并非评判标准。如果结果存在显著差异，请检查应用和 Playground 是否指向同一项目、智能体/版本和知识源。

## 7. 检查可观测性先决条件

示例的[可观测性指南](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md)是跟踪、评估和红队测试设置的权威依据。

在经过审查的基础结构默认设置中，Application Insights 已启用，但<strong>客户端跟踪已禁用</strong>（`ENABLE_AZURE_MONITOR_TRACING=false`）。创建监视资源并不能证明应用程序正在导出跟踪数据。模块 5 将介绍如何启用跟踪并生成测试请求。

使用 Container App 的应用程序日志调查启动/API 错误。在 Foundry 中，检查智能体可用的跟踪和监视视图。评估条目需要相应配置、受支持的评估器/区域以及实际请求；并不保证每次运行都会自动显示这些条目。

除非已审查内容隐私、保留期限、访问权限和编辑要求，否则请勿启用提示/响应内容捕获。

## 8. 了解环境值

AZD 将所选环境存储在 `.azure/<environment-name>/` 下。可使用以下命令读取持久化输入和部署输出：

```bash
azd env list
azd env get-value AZURE_ENV_NAME
azd env get-value AZURE_LOCATION
```

`azd env get-values` 会列出所有值，其中可能包含敏感配置。请勿将该输出粘贴到公开问题或日志中。

AZD 在运行命令/挂钩时使用所选环境，而进程环境变量也会影响命令和模板。但这<strong>不会</strong>将值导出到父 shell 或每个独立启动的 Python 进程中。请按照示例的[本地开发说明](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/local_development.md)操作。

模板默认值可能会在 `infra/main.parameters.json` 中应用，而不会显示为显式本地值。设置任意变量并不会改变基础结构，除非模板使用该变量。

例如，若要显式选择经过审查的模型默认值：

```bash
azd env set AZURE_AI_AGENT_MODEL_NAME gpt-5-mini
azd env set AZURE_AI_AGENT_MODEL_VERSION 2025-08-07
azd env set AZURE_AI_AGENT_DEPLOYMENT_SKU GlobalStandard
azd provision --preview
azd up
```

请先检查兼容性、容量、可用性和计划变更。基础结构更新需要预配；仅运行 `azd deploy` 并不足够。通常，切换到受支持的模型不需要拆除整个应用程序。

`azd env refresh` 会检索可访问环境的部署输出；它不会重建所有自定义输入、同步机密，也不能替代配置管理。

## 9. 记录基线

- [ ] 已验证环境、订阅、区域和模型正确无误。
- [ ] 预配、部署和必需的设置挂钩均已完成，且没有未解决的错误。
- [ ] 已检查应用程序访问、聊天、检索和引用。
- [ ] 已确定智能体/版本和知识源。
- [ ] 已记录可观测性先决条件和任何剩余阻碍。

继续学习[解构模板](3-Deconstruct-AI-Template.md)。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->