# 多智能体基础——部署你的首个协同 AI 系统

**章节导航:**
- **📚 课程主页**: [AZD 初学者指南](../../README.md)
- **📖 当前章节**: 第 5 章 - 多智能体 AI 解决方案
- **⬅️ 上一章**: [第 4 章：基础设施](../chapter-04-infrastructure/README.md)
- **➡️ 下一章**: [协作模式](../chapter-06-pre-deployment/coordination-patterns.md)

> 命令说明已根据已发布的 `azd 1.37.2` 参考资料进行了审核。未执行云部署。

## 简介

在前面的章节中，你部署了一个应用——并在第 2 章中部署了一个 AI 智能体。本课将更进一步：部署一个 <strong>多智能体系统</strong>, 让多个专门的智能体协同解决单个智能体无法很好处理的问题。

对初学者来说，好消息是： **你不需要学习新命令.** 多智能体解决方案仍然是一个 azd 项目。你仍然可以 `azd init`, `azd up`、测试并 `azd down`——工作流程与你已熟悉的完全相同。变化的是应用内部的 <em>结构</em> 。

## 学习目标

完成本课后，你将能够：
- 理解“多智能体”的含义，以及何时值得承担额外的复杂性
- 识别多智能体系统中的常见角色 (编排器 + 专家智能体)
- 部署一个真实可用的多智能体模板，使用 `azd up`
- 了解支撑多智能体应用的 Azure 资源
- 知道如何验证、自定义并安全地拆除解决方案

## 学习成果

完成本课后，你将能够：
- 解释单智能体与多智能体系统之间的区别
- 在带工具的单智能体与真正的多智能体设计之间做出选择
- 使用 azd 端到端部署并测试多智能体模板
- 确定每个智能体的运行位置以及它们如何通信
- 清理所有资源，避免持续产生费用

---

## 什么是多智能体系统？

单个 AI 智能体由一个模型、一组指令以及 (可选的) 一些工具组成。这适用于目标明确的任务。但随着任务变得复杂——先研究，再撰写，然后编辑，最后核查事实——把所有内容都塞进一个提示词，会让智能体变慢、可靠性降低，也更难调试。

一个 <strong>多智能体系统</strong> 会把工作拆分给各自擅长一项任务的专家智能体，并由一个编排器协调它们：

```mermaid
graph TD
    User([User request]) --> Orchestrator[Orchestrator Agent<br/>Plans and routes the work]
    Orchestrator --> Researcher[Researcher Agent<br/>Gathers facts]
    Orchestrator --> Writer[Writer Agent<br/>Drafts content]
    Orchestrator --> Editor[Editor Agent<br/>Reviews and refines]
    Researcher --> Orchestrator
    Writer --> Orchestrator
    Editor --> Orchestrator
    Orchestrator --> Result([Final answer])
```

### 你总会看到的两种角色

| 角色 | 职责 | 示例 |
|------|-----|---------|
| <strong>编排器</strong> | 决定 <em>接下来要做什么</em> 并在智能体之间分配工作 | “先研究，再撰写，最后编辑” |
| <strong>专家智能体</strong> | 专注完成一项工作并返回结果 | 只负责收集事实的“研究员” |

### 你真的需要多个智能体吗？

从简单方案开始。只有在以下情况之一成立时，才考虑使用多智能体 <strong>仅当</strong> 符合以下任一条件时：

- ✅ 任务包含 <strong>明确区分的阶段</strong> 而且不同阶段适合使用不同指令 (研究 vs. 撰写 vs. 审阅)
- ✅ 你希望专家智能体 <strong>并行运行</strong> 以节省时间
- ✅ 不同步骤需要使用 <strong>不同的工具或数据源</strong>
- ✅ 你需要让每个步骤都能 <strong>独立测试和调试</strong>

如果你的任务只是一个简单的问答或工具调用，那么使用 <strong>带工具的单智能体</strong> (第 2 章) 会更简单、更便宜，也更容易运维。

> **初学者提示:** “智能体更多”不等于“更好”。每增加一个智能体，都会增加延迟、成本，以及一个需要监控的新对象。只有在问题明确可以拆分时才添加智能体。

---

## 在 Azure 上构建多智能体系统的两种方式

| 方案 | 说明 | 适用场景 |
|----------|-----------|----------|
| **单智能体 + 工具** | 一个调用函数的 Foundry 智能体/工具 | 简单工作流、入门使用 |
| <strong>多个协同智能体</strong> | 多个智能体由一个编排器协调 | 有明确阶段、并行工作或专业分工的任务 |

本课重点介绍第二种方案，并使用一个 <strong>现成模板</strong>, 让你在构建自己的系统之前，先看看真实运行的多智能体系统。

---

## 动手实践：部署一个可运行的多智能体应用

我们将部署 **Contoso Creative Writer**, 这是 Azure 官方示例，它会协调研究、产品、撰写和编辑智能体来生成文章。在继续之前，请检查 [示例的先决条件和费用](https://github.com/Azure-Samples/contoso-creative-writer#azure-account-requirements)：它需要模型配额、Azure AI Search、Bing Grounding 访问权限、Python、Docker 和兼容 Bash 的钩子。模型和区域是否可用取决于你的订阅；选择某个特定区域并不能保证部署成功。

### 步骤 1：初始化模板

```bash
# Create a working folder
mkdir creative-writer && cd creative-writer

# Initialize from the official multi-agent template
azd init --template Azure-Samples/contoso-creative-writer .
```

> 随时可以在以下位置浏览更多多智能体模板： [Awesome AZD AI 展示库](https://azure.github.io/awesome-azd/?tags=ai)。其他适合初学者的选项包括 `get-started-with-ai-agents` 和 `azure-ai-travel-agents`.

### 步骤 2：进行身份验证

```bash
# Required for azd workflows
azd auth login

# Also required by this sample's Azure CLI hooks
az login
```

### 步骤 3：检查环境

```bash
# init normally creates/selects an environment; confirm it before proceeding
azd env list
# Only if you need an additional environment:
# azd env new dev
```

### 步骤 4：预览，然后部署

```bash
# See what will be created before spending anything (recommended)
azd provision --preview

# Provision infrastructure and deploy all agents in one step
azd up
```

`azd up` 会提示你补充缺失的订阅和区域设置，然后预配资源并部署应用。预览不会预留配额，也不能保证部署成功；预配预览期间，模板钩子仍可能运行，因此请先检查钩子。若要延长 azd 等待每个 <strong>服务部署</strong> (而非模型预配):

```bash
azd deploy --timeout 1800
```

超时只会停止 azd 的等待，不会取消 Azure 中的部署。重试之前，请检查资源状态。

> **关于费用和容量的注意事项:** 多智能体应用会部署消耗配额并产生费用的 AI 模型。如果 `azd up` 因模型配额问题而失败，请参阅 [AI 故障排除](../chapter-07-troubleshooting/ai-troubleshooting.md) 了解区域和配额问题的解决方法，并参阅第 6 章 [容量规划](../chapter-06-pre-deployment/capacity-planning.md).

---

## 了解已部署的内容

类似这样的典型多智能体应用会预配一组 Azure 资源，这些资源与上方示意图中的各项职责直接对应：

| 资源 | 用途 |
|----------|----------------|
| **Microsoft Foundry / 模型** | 托管各个智能体使用的语言模型 |
| **Azure AI Search** | 为研究员智能体提供可搜索的有依据的数据 |
| **Container Apps** (或 App Service) | 托管编排器和智能体代码 |
| **Cosmos DB** (在某些示例中) | 存储共享状态/在智能体之间传递的记忆 |
| **Application Insights** | 跟踪请求 <em>跨越</em> 各个智能体的请求，以便调试整个流程 |

### 智能体如何相互通信

在大多数 azd 多智能体示例中， <strong>编排器运行在你的应用程序代码中</strong> (例如，使用 Semantic Kernel 或 Microsoft Agent Framework 这样的框架)。编排器会依次调用各个专家智能体，传递结果，并汇总最终答案。智能体通过以下方式共享上下文：

- **函数/工具调用** ——编排器调用某个专家智能体并获取其结果
- <strong>共享内存</strong> ——数据库 (通常是 Cosmos DB) 用于存储两个智能体都能读取的状态
- **消息/事件** ——为实现较松散的耦合，智能体通过队列或 Service Bus 通信

> **这对调试为何重要:** 因为每个步骤都是独立的，Application Insights 可以显示 <em>哪个</em> 智能体运行缓慢或发生故障。这也是最初将工作拆分给多个智能体的一个重要原因。

---

## 验证部署

继续之前，请确认系统确实正常运行：

```bash
# Show the deployed endpoints
azd show

# Open the app's monitoring dashboard
azd monitor

# Open Application Insights Logs (not a terminal log stream)
azd monitor --logs
```

然后打开来自 `azd show` 的应用 URL，并请求生成一篇短文。使用示例的调试视图检查其智能体工作流。只有在示例对各步骤进行了检测并建立了关联时，Application Insights 事务搜索才能显示各个步骤；azd 不会自动添加智能体跨度。

**成功标准:**
- ✅ `azd show` 列出了可访问的终结点
- ✅ 请求能够生成结果，而且明显经过了多个阶段
- ✅ 调试视图显示了多个智能体步骤；如果启用了跟踪，请在遥测数据写入后验证相应数据

---

## 自定义：添加或调整智能体

由于每个智能体都只是指令加工具，因此自定义起来并不难：

1. <strong>找到智能体定义</strong> 它们位于模板中 (通常是一个 `prompts/`, `agents/`，或 `*.prompty` 一组文件).
2. <strong>调整智能体的指令</strong> ——例如，要求编辑智能体遵循特定的语气或字数限制。
3. <strong>仅重新部署代码</strong> (基础设施保持不变):

   ```bash
   azd deploy
   ```

若要进一步探索你的 <em>自有</em> Foundry 智能体项目，请在一个单独的空目录中使用 GA 套件和 AZD 1.37.0+：

```bash
azd ext install microsoft.foundry
azd ai agent init
azd up
azd ai agent invoke      # test, with response timing
```

请参阅 [GA 托管智能体操作指南](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) ，了解 Agent Inspector 本地测试、远程代码部署和清理责任。 [AZD AI CLI 参考](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) 还介绍了独立的评估扩展、优化和智能体删除。

---

## 清理

多智能体应用会运行多个计费服务。完成后，请拆除所有资源：

```bash
# Review the resources and confirm deletion interactively
azd down
```

删除操作不可逆。对于一次性实验环境， `azd down --force --purge` 会跳过删除操作和受支持的软删除清除确认；在受支持的情况下，清除操作不可逆，也可能被清除保护阻止。软删除涉及的是名称重用问题，本身并不能证明仍在产生费用。清理后请检查是否有保留的资源以及是否仍有费用。/名称重用问题本身不代表仍在产生费用。清理后请检查是否有保留的资源以及是否仍有费用。

如果你还针对现有 Foundry 项目初始化了一个托管智能体， `azd down` 会保留该项目中的智能体和其他资源。只删除由你单独拥有且不再需要的资源。对于由其 AZD 环境创建的新 Foundry 项目， `azd down` 会删除资源组及其中的所有内容。

---

## 关于生产环境多智能体系统的说明

本仓库中的 [Retail Multi-Agent Solution](../../examples/retail-scenario.md) 是一个 <strong>架构蓝图</strong>, 而不是一条命令即可部署的模板——它记录了生产级零售系统 <em>将会</em> 如何构建 (并明确指出，完整构建需要付出大量工作)。请将其用作设计参考 <em>在</em> 你已在此处部署一个可运行的示例之后。对于生产环境相关事项 (韧性、成本、监控、治理)，请继续阅读 [第 8 章：生产环境 AI 实践](../chapter-08-production/production-ai-practices.md).

---

## 总结

- 多智能体系统将工作拆分给多个专家智能体，并由编排器协调。
- 只有当任务包含明确的不同阶段、并行工作，或每个步骤需要不同工具时才使用它；否则应优先选择单智能体。
- azd 工作流保持不变： `azd init` → `azd up` → 测试 → `azd down`.
- 像 `contoso-creative-writer` 这样的真实模板，能让你现在就查看并自定义一个可运行的多智能体应用。
- 跨智能体的 Application Insights 跟踪，是多智能体设计最显著的实际优势之一。

---

## 🔗 导航

| 方向 | 课程 |
|-----------|--------|
| <strong>上一章</strong> | [第 4 章：基础设施](../chapter-04-infrastructure/README.md) |
| <strong>下一章</strong> | [协作模式](../chapter-06-pre-deployment/coordination-patterns.md) |

## 📖 相关资源

- [AI 智能体指南](../chapter-02-ai-development/agents.md)
- [协作模式](../chapter-06-pre-deployment/coordination-patterns.md)
- [生产环境 AI 实践](../chapter-08-production/production-ai-practices.md)
- [AI 故障排除](../chapter-07-troubleshooting/ai-troubleshooting.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->