# 1. 选择一个模板

> [!TIP]
> **完成本模块后，您将能够:**

    - [ ] Describe what AZD templates are
    - [ ] Discover and use AZD templates for AI
    - [ ] Get started with the AI Agents template
    - [ ] **Lab 1:** AZD Quickstart in Codespaces or a dev container

---

## 1. 构建类比

构建现代化、适用于企业的 AI 应用 _从头开始_ 可能令人望而生畏。这有点像独自一砖一瓦地建造新家。是的，这可以做到! 但这并不是获得理想最终结果的最有效方式! 

相反，我们通常会从现有的 _设计蓝图_, 入手，并与架构师合作，根据我们的个人需求进行定制。构建智能应用正是采用这种方法。首先，找到适合你问题领域的良好设计架构。然后与解决方案架构师合作，针对你的具体场景定制并开发解决方案。

但我们可以在哪里找到这些设计蓝图？又该如何找到愿意教我们如何自行定制和部署这些蓝图的架构师？在本次研讨会中，我们将介绍三项技术来回答这些问题：

1. [Azure Developer CLI](https://aka.ms/azd) ——一款开源工具，可加速开发者从本地开发 (构建) 到云端部署 (发布).
1. [Microsoft Foundry 模板](https://ai.azure.com/templates) ——包含示例代码、基础设施和配置文件的标准化开源代码库，可用于部署 AI 解决方案架构。
1. [GitHub Copilot Agent Mode](https://code.visualstudio.com/docs/copilot/chat/chat-agent-mode) ——一款基于 Azure 知识的编码代理，可通过自然语言指导我们浏览代码库并进行更改。

有了这些工具，我们现在可以 _发现_ 合适的模板， _部署_ 它以验证其是否正常运行，并 _定制_ 它以适应我们的特定场景。让我们深入了解这些工具的工作方式。


---

## 2. Azure Developer CLI

这款 [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/) (也称为 `azd`) 是一款开源命令行工具，提供一组对开发者友好的命令，可在不同 IDE (开发) 和 CI/CD (DevOps) 环境中保持一致，从而加快从代码到云端的整个流程。

借助 `azd`，部署过程可以简单到只需：

- `azd init` - 从现有 AZD 模板初始化一个新的 AI 项目。
- `azd up` - 一步完成基础设施预配和应用部署。
- `azd monitor` - 获取已部署应用的实时监控和诊断信息。
- `azd pipeline config` - 设置 CI/CD 管道，以自动将应用部署到 Azure。

**🎯 | 练习**: <br/> 立即在当前研讨会环境中探索 `azd` 命令行工具。该环境可以是 GitHub Codespaces、开发容器，也可以是已安装先决条件的本地克隆。首先输入此命令，看看该工具能做什么：

```bash title="" linenums="0"
azd help
```

![流程](../../../../../translated_images/zh-CN/azd-flow.19ea67c2f81eaa66.webp)

---

## 3. AZD 模板

要让 `azd` 实现这一点，它需要了解要预配的基础设施、要应用的配置设置以及要部署的应用。这正是 [AZD 模板](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates?tabs=csharp) 发挥作用的地方。 

AZD 模板是开源代码库，其中结合了部署解决方案架构所需的示例代码、基础设施和配置文件。
通过采用 _基础设施即代码_ (（IaC）) 方法，模板资源定义和配置设置可以像应用源代码一样进行版本控制 (就像应用源代码一样) ——为该项目的用户创建可重复使用且一致的工作流。

为 _你的_ 场景创建或复用 AZD 模板时，请考虑以下问题：

1. 你要构建什么？→ 是否有适用于该场景的入门代码模板？
1. 解决方案采用怎样的架构？→ 是否有包含所需资源的模板？
1. 解决方案如何部署？→ 考虑 `azd deploy` 使用预处理/和后处理挂钩!
1. 如何进一步优化？→ 考虑内置监控和自动化管道!

**🎯 | 练习**: <br/> 
访问 [Awesome AZD](https://azure.github.io/awesome-azd/) 模板库，并使用筛选条件浏览目前提供的 250 多个模板。看看能否找到符合 _你的_ 场景需求的模板。

![代码](../../../../../translated_images/zh-CN/azd-code-to-cloud.2d9503d69d3400da.webp)

---

## 4. AI 应用模板

对于 AI 驱动的应用，Microsoft 提供了专用模板，其中包含 **Microsoft Foundry** 和 **Foundry Agents**. 这些模板可加快你构建智能化、可用于生产环境的应用的进程。

### Microsoft Foundry 和 Foundry Agents 模板

选择下面的模板进行部署。每个模板都可在 [Awesome AZD](https://azure.github.io/awesome-azd/) 中找到，并且只需一条命令即可初始化。

| 模板 | 说明 | 部署命令 |
|----------|-------------|----------------|
| **[带 RAG 的 AI 聊天](https://github.com/Azure-Samples/azure-search-openai-demo)** | 以搜索结果为依据的聊天应用 | `azd init -t Azure-Samples/azure-search-openai-demo .` |
| **[开始使用 AI 代理](https://github.com/Azure-Samples/get-started-with-ai-agents)** | 由代理支持的聊天应用；本次研讨会将贯穿使用此模板 | `azd init -t Azure-Samples/get-started-with-ai-agents .` |
| **[开始使用 AI 聊天](https://github.com/Azure-Samples/get-started-with-ai-chat)** | 入门级 AI 聊天应用 | `azd init -t Azure-Samples/get-started-with-ai-chat .` |

这些是可选方案：在各自的空目录中初始化 <strong>一个</strong> 模板。末尾的 `.` 用于选择该目录；在当前版本的 AZD 中省略它会创建一个以模板命名的子目录。初始化会下载项目； `azd up` 则会在你查看先决条件、资源、区域支持情况和配额后，执行会产生费用的部署。

### 快速入门

1. <strong>浏览模板</strong>: 访问 [https://azure.github.io/awesome-azd/](https://azure.github.io/awesome-azd/) 并按 `AI`, `Agents`筛选，或 `Microsoft Foundry`
2. <strong>选择模板</strong>: 选择一个符合你使用场景的模板
3. <strong>初始化</strong>: 运行 `azd init` 所选模板对应的命令
4. <strong>部署</strong>: 运行 `azd up` 以预配资源并进行部署

**🎯 | 练习**: <br/>
根据你的场景，从上面的模板中选择一个：

- **继续本次研讨会?** → 选择 **开始使用 AI 代理**
- **构建以搜索结果为依据的聊天应用?** → 单独探索 **带 RAG 的 AI 聊天** 单独进行
- **需要其他架构?** → 搜索模板库，并核实实际代码库、实现状态和先决条件

```bash title="Initialize the workshop template in an empty directory" linenums="0"
azd init -t Azure-Samples/get-started-with-ai-agents .
azd auth login
azd up
```

> [!NOTE]
> <strong>探索更多模板</strong>
> 其中的 [Awesome AZD 模板库](https://azure.github.io/awesome-azd/) 包含 250 多个模板。使用筛选条件查找符合你对语言、框架和 Azure 服务的具体要求的模板。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->