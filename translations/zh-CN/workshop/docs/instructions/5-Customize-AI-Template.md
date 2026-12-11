# 5. 自定义模板

[!TIP]
> **完成本模块后，你将能够：**

    - [ ] Distinguish configuration changes from application implementation
    - [ ] Plan a grounded retrieval customization
    - [ ] Enable and inspect tracing without unnecessarily capturing sensitive content
    - [ ] Locate and run the sample's current evaluation and red-teaming tests
    - [ ] **Lab 5:** Build a customization and validation plan

---

## 5.1 建立基线

使用前面模块中初始化的 [Get Started with AI Agents](https://github.com/Azure-Samples/get-started-with-ai-agents) 存储库。在进行任何更改之前，记录模板修订版本、AZD 版本、所选环境、模型部署以及可正常使用的示例问题。

该示例实现了一个由代理支持的聊天应用。它<strong>不会</strong>仅仅通过设置环境变量或保存额外的指令文件，就变成双代理零售系统。额外的代理、工具处理程序、路由、授权和数据访问都需要应用程序代码。

在 Foundry 中检查当前已部署代理的指令和工具。测试一个事实性问题、一个检索问题，以及一个示例数据无法回答的问题。根据实际源文档核实引用，不要仅凭回答流畅就认定其正确。

## 5.2 自定义知识检索

此模板支持基于文件的检索和可选的 Azure AI Search 集成。按照[当前 AI Search 指南](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/ai_search.md)配置索引和工具。

```bash
# Infrastructure settings; these can add charges
azd env set USE_AZURE_AI_SEARCH_SERVICE true
azd provision --preview
azd up
```

启用服务只是检索工作的一部分。在上传自己的数据之前：

1. 确认你有权使用这些文档，并删除敏感信息。
2. 选择在你所在区域受支持的嵌入模型，并设置与之兼容的版本、部署类型和向量维度。
3. 使用示例中记录的流程创建/填充索引。
4. 配置代理的检索工具以使用该索引。
5. 测试检索、引用、授权，以及不存在相关文档时的行为。

未检查维度并按需重建/重新索引向量之前，不要从 `text-embedding-3-small` 切换到其他嵌入模型。像 `retail-products` 这样的名称并不是已实现的目录，也不是访问控制策略。

## 5.3 跟踪和监控

按照[示例的可观测性指南](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#tracing-and-monitoring)操作。确保所需的 Application Insights 资源和连接已存在；如果要更改基础设施设置，请使用 `azd up`。

```bash
azd env set ENABLE_AZURE_MONITOR_TRACING true
azd up
```

发送测试请求，然后检查 Container App 的应用程序日志以及 Foundry 中代理的跟踪视图。检查延迟、工具调用、错误以及请求与跟踪之间的关联。不要仅仅因为部署成功就假定遥测已连接。

除非你已明确审查同意、脱敏、保留期限和访问控制，否则请保持 `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` 禁用。即使普通应用程序日志看起来无害，跟踪也可能包含敏感的工具参数或文档内容。

## 5.4 代理评估

该示例的评估入口现在是 [`tests/test_evaluation.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_evaluation.py)，而不是 `evals/` 目录。从示例根目录开始，使用符合其文档要求的 Python 环境：

```bash
python -m pip install -r src/requirements.txt
pytest tests/test_evaluation.py -s
```

运行之前，请完成[评估先决条件](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md)。测试会从所选的 `.azure/<environment>/.env` 加载配置；请确认已选择预期的环境。重要输入包括：

- `AZURE_EXISTING_AIPROJECT_ENDPOINT`
- `AZURE_EXISTING_AGENT_ID`，使用当前示例要求的格式（经审查的版本使用 `agent_name:agent_version`）
- `AZURE_AI_AGENT_DEPLOYMENT_NAME`，用作评审模型部署

检查测试以了解评估器选择、阈值、所需角色和模型成本。运行完成并不自动意味着通过了质量门槛；请检查分数、失败/出错的案例以及关联的 Foundry 结果。

### 单独的 AZD 评估扩展

上面的 Python 测试是一个<strong>特定于示例的工作流</strong>。可选的 `azure.ai.evaluations` 扩展是另一种工作流，有自己的 `evals/azure.eval.yaml` 配置。它需要单独安装，不包含在普遍可用的 `microsoft.foundry` 1.0 包中：

```bash
azd extension install azure.ai.evaluations
azd ai eval --help
```

有关完整的扩展设置，请参阅[评估工作流和迁移](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-08-production/production-ai-practices.md)。从 agents extension beta.22 开始，请勿使用已移除的 `azd ai agent eval` 命令。安装评估扩展不会转换示例的 Python 测试，也不会自动创建评估配置。

如需单独进行<strong>正式发布版托管代理练习</strong>，请在本研讨会示例之外的空文件夹中，按照 [Foundry 本地到云端演练](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)操作。它使用 AZD 1.37.0+、`microsoft.foundry` 包、Python 3.13+ 和当前版本的 uv。你将检查 `azure.yaml`，使用 Agent Inspector 在本地测试，为远程 Foundry 构建部署源代码，并在配置 `azd ai eval init --name quality` 之前生成/审查数据集和评分标准。不要替换此示例的测试，也不要假定安装该包会改变其托管模型。

## 5.5 AI 红队测试和持续评估

当前示例提供 [`tests/test_red_teaming.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_red_teaming.py)。完成其先决条件，并在运行前审查预期目标和成本：

```bash
pytest tests/test_red_teaming.py -s
```

使用经过授权的测试部署和合成数据。审查生成的攻击和结果；此扫描并不能证明应用程序安全或合规。

[可观测性指南](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#continuous-evaluation)还介绍了在容器启动时配置的持续评估。它评估真实用户交互，而非生成的测试流量，并且不同区域支持的评估器有所不同。没有交互就不会有评估条目。请核实已安装的示例版本和评估器配置，而不要假定每次部署都具有相同的默认值。

身份验证与评估是相互独立的。请按照示例中记录的身份/访问设置操作。没有文档记录的“基本身份验证回退”可用于保护公共端点。

## 5.6 设计练习：零售定制

> [!WARNING]
> **设计练习，并非已完成的部署**

    The workshop does not provide a complete Shopper/Loyalty multi-agent implementation. Do not claim that additional agents, models, catalogs, or policies exist until you have implemented and verified them.

编写一份简短计划，涵盖以下内容：

| 领域 | 决策及要收集的证据 |
|------|----------------------------------|
| 代理职责 | 从一个代理开始，或说明 Shopper 和 Loyalty 代理分离及路由逻辑的理由 |
| 数据 | 定义合成目录/奖励数据集以及更新责任归属 |
| 工具 | 先实现只读处理程序；明确任何写入操作的授权和验证要求 |
| 模型 | 选择可用的模型/版本/SKU 组合并核实配额；避免预配未使用的模型 |
| 检索 | 定义索引、嵌入维度、引用和文档级访问控制 |
| 评估 | 添加预期答案、无依据问题、工具使用和安全案例，并设置明确的阈值 |
| 运维 | 定义遥测、延迟/错误预算、成本限制和清理责任归属 |

保存 `custom-agents/shopper-agent-instructions.md` 并不会让示例加载它。找到创建/更新代理的应用程序代码，在其中接入经审查的指令，并在测试之前验证生成的代理版本。指令无法授予你尚未实现的数据或工具访问权限。

每次只应用一项更改，重新部署受影响的组件，并重新运行基线问题和评估。保留一个可用版本以供比较。有关架构灵感，请参阅[零售蓝图](https://github.com/microsoft/AZD-for-beginners/blob/main/examples/retail-scenario.md)，它同样不是完整的零售应用程序。

> [!NOTE]
> **完成本实验后，你应该已经拥有**

    - [ ] A documented customization scope and cost/region checks
    - [ ] Evidence that retrieval and tracing work for your selected environment
    - [ ] Reviewed evaluation/red-teaming results, or a clear explanation of unmet prerequisites
    - [ ] A list of missing implementation work rather than a claim of automatic production readiness

继续学习[拆除基础设施](6-Teardown-Infrastructure.md)。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->