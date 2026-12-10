# 使用 Azure Developer CLI 的 AI 代理

**章节导航：**
- **📚 课程主页**：[AZD 初学者指南](../../README.md)
- **📖 当前章节**：第 2 章 - AI 优先开发
- **⬅️ 上一章**：[Microsoft Foundry 集成](microsoft-foundry-integration.md)
- **➡️ 下一章**：[AI 模型部署](ai-model-deployment.md)
- **🚀 进阶**：[多代理解决方案](../../examples/retail-scenario.md)

---

## 简介

AI 代理是自主程序，能够感知环境、做出决策并采取行动，以实现特定目标。与响应提示的简单聊天机器人不同，代理可以：

- <strong>使用工具</strong> - 调用 API、搜索数据库、执行代码
- <strong>规划和推理</strong> - 将复杂任务分解为多个步骤
- <strong>从上下文中学习</strong> - 保留记忆并调整行为
- <strong>协作</strong> - 与其他代理协同工作（多代理系统）

本指南将介绍如何使用 Azure Developer CLI (azd) 将 AI 代理部署到 Azure。

使用对话上下文并不等同于模型训练：持久记忆、访问控制和保留策略必须由应用程序实现/配置。

> **Foundry GA 更新（2026-11-09）：** 使用 `microsoft.foundry` 通过 `azd >= 1.37.0` 安装正式发布的 1.0 捆绑包。评估需单独安装；可选预览功能和下方的经典 SDK 片段不会因该捆绑包公告而升级为 GA。此指南依据[GA 公告](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)和文档编写，并非基于实时 Azure 部署。

## 学习目标

完成本指南后，你将能够：
- 了解什么是 AI 代理，以及它们与聊天机器人的区别
- 使用 AZD 部署预构建的 AI 代理模板
- 为自定义代理配置 Foundry Agents
- 实现基本代理模式（工具使用、RAG、多代理）
- 监控和调试已部署的代理

## 学习成果

完成本指南后，你将能够：
- 使用一条命令将 AI 代理应用程序部署到 Azure
- 配置代理工具和功能
- 使用代理实现检索增强生成 (RAG)
- 为复杂工作流设计多代理架构
- 排查常见代理部署问题

---

## 🤖 代理与聊天机器人有何不同？

| 特性 | 聊天机器人 | AI 代理 |
|---------|---------|----------|
| <strong>行为</strong> | 响应提示 | 自主采取行动 |
| <strong>工具</strong> | 可能使用检索或工具 | 通常在目标导向的循环中使用工具 |
| <strong>记忆</strong> | 取决于应用程序 | 仅在明确实现时才具有持久记忆 |
| <strong>规划</strong> | 单次响应 | 多步推理 |
| <strong>协作</strong> | 单一实体 | 可以与其他代理协作 |

### 简单类比

- <strong>聊天机器人</strong> = 在服务台回答问题的热心工作人员
- **AI 代理** = 能够为你拨打电话、预约并完成任务的私人助理

---

## 🚀 快速开始：部署你的第一个代理

在<strong>新的空工作目录</strong>中选择一个选项。末尾的 `.` 会在该目录中初始化；如果不显式指定目标目录，当前版本的 AZD 可能会创建一个以模板命名的子目录，并且不会更改 shell 的当前目录。请将不同的模板/环境分别放在不同目录中。

下方的时间/成本范围仅供参考，并非经过验证的报价。部署前，请检查每个示例当前的先决条件、定价、模型配额和可选服务。

### 选项 1：Foundry Agents 模板（推荐）

```bash
# Initialize the AI agents template
azd init --template get-started-with-ai-agents .

# Deploy to Azure
azd up
```

**将部署的内容：** 示例当前的基础设施和所选选项决定模型、工具、托管和监控资源。预配前请查看其 README 和 `infra/`；不要假设每个代理模板都包含 Search 或 Web 界面。

<strong>时间：</strong>约 15-20 分钟
<strong>成本：</strong>约 $100-150/月（开发）

### 选项 2：使用 Prompty 的创意写作代理

```bash
# Initialize the Prompty-based agent template
azd init --template https://github.com/Azure-Samples/contoso-creative-writer .

# Deploy to Azure
azd up
```

**将部署的内容：** 一个使用 Azure OpenAI、Bing Grounding 和 Azure AI Search 的 FastAPI/Prompty 多代理写作示例。原来的 `agent-openai-python-prompty` 仓库会重定向到此处；它并不是精简的 Azure Functions 天气代理模板。有关托管、模型配额和 Bing Grounding 先决条件，请遵循其当前 README。

<strong>时间：</strong>约 10-15 分钟
<strong>成本：</strong>约 $50-100/月（开发）

### 选项 3：RAG 聊天代理

```bash
# Initialize RAG chat template
azd init --template azure-search-openai-demo .

# Deploy to Azure
azd up
```

**将部署的内容：**
- ✅ Microsoft Foundry Models
- ✅ 包含示例数据的 Azure AI Search
- ✅ 文档处理管道
- ✅ 带引用的聊天界面

<strong>时间：</strong>约 15-25 分钟
<strong>成本：</strong>约 $80-150/月（开发）

### 选项 4：使用 GA Foundry 捆绑包托管代理

对于基本的 Python Agent Framework Responses API 示例，请使用[完整的托管代理分步指南](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)。此代码部署路径需要 Python 3.13+、当前版本的 uv、Foundry 权限和区域模型配额。使用 Azure CLI 凭据时，请单独对本地 SDK 调用进行身份验证。

```bash
azd auth login
azd ext install microsoft.foundry
```

在空目录中初始化示例：

```text
azd ai agent init --template https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml --deploy-mode code --src .
```

选择一个新项目或现有项目，查看 `azure.yaml`，然后运行 `azd provision`。使用 `azd ai agent run` 打开 Agent Inspector，并在该目录的另一个终端中运行 `azd ai agent invoke --local "Explain how this agent is hosted."`。完成本地验证后，使用 `azd deploy` 和 `azd ai agent invoke "Explain how this agent is hosted."` 比较已部署的响应。Foundry 会在远程构建上传的源代码；无需在本地构建容器。

**何时使用 `azd ai agent init`，何时使用 `azd init --template`：**

| 方法 | 最适合 | 工作方式 |
|----------|----------|------|
| `azd init --template` | 从可运行的示例应用入手 | 克隆包含代码和基础设施的完整模板仓库 |
| `azd ai agent init --template` | 采用当前的 Foundry 代理项目 | 使用 `azure.yaml` 项目文档及其定义 |

> <strong>提示：</strong>选项 1-3 从完整应用程序模板开始；选项 4 介绍 GA 托管代理工作流。两种初始化命令都不会自动迁移旧版代理清单。若要向现有项目添加直接代理定义，请参阅[初始化和迁移指南](../chapter-08-production/production-ai-practices.md#initializing-agent-projects-with-azd-ai-agent-init)。

请单独安装 `azure.ai.evaluations`，以生成并查看测试数据/评分标准、配置评估，并使用 `azd ai eval` 运行评估。优化可以重复使用兼容的评估；显式部署候选方案前，请先进行审核。重复使用旧示例前，请遵循[评估工作流](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks)和[优化迁移指南](../chapter-08-production/production-ai-practices.md#optimization-configuration-migration)。清理时，重复使用的 Foundry 项目资源会在 `azd down` 后保留；新建项目的资源组则会被删除。请参阅[分步指南中的清理说明](microsoft-foundry-integration.md#7-clean-up-deliberately)。

---

## 🏗️ 代理架构模式

### 模式 1：带工具的单代理

最简单的代理模式——一个可以使用多个工具的代理。

```mermaid
graph TD
    UI[User Interface] --> Agent[AI Agent<br/>gpt-4.1]
    Agent --> Search[Search Tool]
    Agent --> Database[Database Tool]
    Agent --> API[API Tool]
```

**适用于：**
- 客户支持机器人
- 研究助理
- 数据分析代理

**相关应用示例：** `azure-search-openai-demo` 展示的是 RAG，而不是通用的任意工具代理循环。

### 模式 2：RAG 代理（检索增强生成）

一种在生成响应前检索相关文档的代理。

```mermaid
graph TD
    Query[User Query] --> RAG[RAG Agent]
    RAG --> Vector[Vector Search]
    RAG --> LLM[LLM<br/>gpt-4.1]
    Vector -- Documents --> LLM
    LLM --> Response[Response with Citations]
```

**适用于：**
- 企业知识库
- 文档问答系统
- 合规与法律研究

**AZD 模板：** `azure-search-openai-demo`

### 模式 3：多代理系统

多个专业代理协同处理复杂任务。

```mermaid
graph TD
    Orchestrator[Orchestrator Agent] --> Research[Research Agent<br/>gpt-4.1]
    Orchestrator --> Writer[Writer Agent<br/>gpt-4.1-mini]
    Orchestrator --> Reviewer[Reviewer Agent<br/>gpt-4.1]
```

**适用于：**
- 复杂内容生成
- 多步骤工作流
- 需要不同专业知识的任务

**了解更多：**[多代理协调模式](../chapter-06-pre-deployment/coordination-patterns.md)

---

## ⚙️ 配置代理工具

代理能够使用工具时会变得更强大。以下介绍如何配置常见工具：

### 在 Foundry Agents 中配置工具

此<strong>经典 Agent Service SDK 代码片段</strong>面向 `azure-ai-projects==1.0.0` 和 `azure-ai-agents==1.1.0`，使用 `azure-identity`。它不是某些当前 Foundry 模板使用的较新版本化代理/Responses API，也不是 `azure.ai.agents` AZD 扩展（这是另一个软件包）。请勿混用这些 API 版本。将 `PROJECT_ENDPOINT` 设置为经典 Foundry 项目终结点，并将 `MODEL_DEPLOYMENT_NAME` 设置为现有的受支持模型部署；在本地使用 `az login` 进行身份验证，并授予所需的项目权限。

```python
# agent_config.py
import os
from azure.ai.projects import AIProjectClient
from azure.ai.agents.models import FunctionTool
from azure.identity import DefaultAzureCredential

def search_knowledge_base(query: str) -> str:
    """Search the demonstration knowledge base.

    :param query: Search text.
    :return: Matching demonstration information.
    """
    # Local fixture only, not a production search implementation.
    return "Demo policy: returns are accepted within 30 days."

project_client = AIProjectClient(
    endpoint=os.environ["PROJECT_ENDPOINT"],
    credential=DefaultAzureCredential(),
)
search_tool = FunctionTool(functions={search_knowledge_base})
project_client.agents.enable_auto_function_calls(search_tool)
agent = project_client.agents.create_agent(
    model=os.environ["MODEL_DEPLOYMENT_NAME"],
    name="Support Agent",
    instructions="Use search_knowledge_base for policy questions. Label results as demo data.",
    tools=search_tool.definitions,
)
```

注册函数架构不会在服务上执行 Python。在此 SDK 中，`enable_auto_function_calls` 与 `agents.runs.create_and_process(...)` 会在客户端进程中运行已注册的回调。请参阅[已发布的 SDK 示例](https://github.com/Azure/azure-sdk-for-python/blob/azure-ai-agents_1.1.0/sdk/ai/azure-ai-agents/samples/agents_tools/sample_agents_auto_function_call.py)。使用完毕后，请关闭客户端并删除演示代理/线程。

### 环境配置

以下名称是<strong>示例自定义模板输入</strong>，不是 AZD 内置开关。首先通过 `infra/main.parameters.json`、基础设施和应用程序代码连接每个值。仅设置 `azd env set` 不会更改代理的工具或指令。

```bash
# Set up agent-specific environment variables
azd env set AZURE_OPENAI_MODEL "gpt-4.1"
azd env set AGENT_INSTRUCTIONS "You are a helpful assistant..."
azd env set ENABLE_CODE_INTERPRETER "true"
azd env set ENABLE_FILE_SEARCH "true"

# Apply wired infrastructure and application changes
azd up
```

---

## 📊 监控代理

### Application Insights 集成

如果所选模板预配了 Application Insights 并配置了检测：

```bash
# Open monitoring dashboard
azd monitor --overview

# Open the Application Insights logs view (not a streaming log tail)
azd monitor --logs

# View live metrics
azd monitor --live
```

### 要跟踪的关键指标

| 指标 | 说明 | 目标 |
|--------|-------------|--------|
| 响应延迟 | 生成响应所需时间 | < 5 秒 |
| Token 使用量 | 每个请求的 Token 数 | 监控成本 |
| 工具调用成功率 | 工具成功执行的百分比 | > 95% |
| 错误率 | 失败的代理请求 | < 1% |
| 用户满意度 | 反馈评分 | > 4.0/5.0 |

### 代理的自定义日志记录

```python
import os
from azure.monitor.opentelemetry import configure_azure_monitor
from opentelemetry import trace

# Configure Azure Monitor with OpenTelemetry
configure_azure_monitor(
    connection_string=os.environ["APPLICATIONINSIGHTS_CONNECTION_STRING"]
)

tracer = trace.get_tracer(__name__)

def log_agent_interaction(user_query, agent_response, tools_used, latency_ms):
    with tracer.start_as_current_span("agent_interaction") as span:
        span.set_attributes({
            "query_length": len(user_query),  # Do not log raw prompts or personal data
            "response_length": len(agent_response),
            "tools_used": tools_used,
            "latency_ms": latency_ms
        })
```

> <strong>注意：</strong>安装所需的软件包：`pip install azure-monitor-opentelemetry`。它会引入 OpenTelemetry 依赖项；无需安装名为 `opentelemetry` 的软件包，导入命名空间并不意味着必须安装该软件包。

---

## 💰 成本注意事项

### 按模式估算的月度成本

这些只是用于规划的参考范围，并非报价或支出上限。区域、模型 Token 数、Search/计算 SKU、工具会话、存储和流量都可能导致成本超出该范围。执行 `azd up` 前，请查看示例中的成本指南和 Azure 定价。

| 模式 | 开发环境 | 生产环境 |
|---------|-----------------|------------|
| 单代理 | $50-100 | $200-500 |
| RAG 代理 | $80-150 | $300-800 |
| 多代理（2-3 个代理） | $150-300 | $500-1,500 |
| 企业级多代理 | $300-500 | $1,500-5,000+ |

### 成本优化技巧

1. **简单任务使用 gpt-4.1-mini**（仅当模板使用此输入时）
   ```bash
   azd env set AZURE_OPENAI_MODEL "gpt-4.1-mini"
   ```

2. <strong>为安全且重复的查询实施有范围限制的缓存。</strong>在缓存键中加入租户/用户授权、模型部署、指令和检索版本；设置过期时间。不要通过进程级的仅查询缓存共享私人对话响应。SDK 代理对象没有通用的 `agent.run()` 方法。

3. **为每次运行设置 Token 限制**
   ```python
   # Set max_completion_tokens when running the agent, not during creation
   run = project_client.agents.runs.create_and_process(
       thread_id=thread.id,
       agent_id=agent.id,
       max_completion_tokens=1000  # Budget across the run; may finish as incomplete
   )
   ```

4. **在不使用时将符合条件的 Container Apps 缩放到零**
   ```bash
   # Custom-template input: must map to template.scale.minReplicas
   azd env set MIN_REPLICAS "0"
   ```
   使用 `azd provision` 或 `azd up` 应用基础设施变更。缩放到零需要合适的触发器，而且不会停止 Search、存储或模型/工具费用。

---

## 🔧 代理故障排除

### 常见问题和解决方案

<details>
<summary><strong>❌ 代理未响应工具调用</strong></summary>

```bash
# Inspect the application deployment (not the agent's registered tools)
azd show

# Verify OpenAI deployment
az cognitiveservices account deployment list \
  --name $AZURE_OPENAI_NAME \
  --resource-group $RG_NAME

# Check agent logs
azd monitor --logs
```

**常见原因：**
- 工具函数签名不匹配
- 缺少所需权限
- 无法访问 API 终结点
</details>

<details>
<summary><strong>❌ 代理响应延迟高</strong></summary>

```bash
# Check Application Insights for bottlenecks
azd monitor --live

# Consider using a faster model
azd env set AZURE_OPENAI_MODEL "gpt-4.1-mini"
azd up
```

**优化技巧：**
- 使用流式响应
- 实现响应缓存
- 减小上下文窗口大小
</details>

<details>
<summary><strong>❌ 代理返回错误或幻觉信息</strong></summary>

```python
# Improve with better system prompts
instructions = """
You are a helpful assistant. IMPORTANT:
- Only answer based on provided context
- If you don't know, say "I don't know"
- Always cite your sources
- Never make up information
"""

# Use these instructions in the agent definition.
# For classic file search, first upload/index documents in a vector store,
# then use FileSearchTool(vector_store_ids=[...]) and pass both its
# .definitions and .resources when creating the agent.
```
指令和检索可以降低风险，但都无法保证答案准确。请针对有已知答案的问题和超出范围的问题进行评估。
</details>

<details>
<summary><strong>❌ 超出 Token 限制错误</strong></summary>

```python
# Implement context window management
def truncate_context(messages, max_tokens=8000, model="gpt-4.1"):
    """Approximate content-only budget for objects with .content strings."""
    import tiktoken
    encoding = tiktoken.encoding_for_model(model)
    total_tokens = 0
    truncated = []
    
    for msg in reversed(messages):
        msg_tokens = len(encoding.encode(msg.content))
        if total_tokens + msg_tokens > max_tokens:
            break
        truncated.insert(0, msg)
        total_tokens += msg_tokens
    
    return truncated
```
此辅助函数不包括角色/工具架构、系统指令、图像 Token 和协议开销。请为这些内容和补全内容预留空间；不要拆分工具调用/结果对，也不要丢弃必需的系统指令。请单独安装 `tiktoken`。它不是通用的上下文窗口验证器。
</details>

---

## 🎓 动手练习

### 练习 1：部署基本代理（20 分钟）

<strong>目标：</strong>使用 AZD 部署你的第一个 AI 代理

```bash
# Step 1: Initialize template
azd init --template get-started-with-ai-agents .

# Step 2: Login to Azure
azd auth login
# If you work across tenants, add --tenant-id <tenant-id>

# Step 3: Deploy
azd up

# Step 4: Test the agent
# Expected output after deployment:
#   Deployment Complete!
#   Endpoint: https://<app-name>.<region>.azurecontainerapps.io
# Open the URL shown in the output and try asking a question

# Step 5: View monitoring
azd monitor --overview

# Step 6: Review the listed resources and confirm cleanup
azd down
```

**成功标准：**
- [ ] 代理能够回答问题
- [ ] 可通过 `azd monitor` 访问监控仪表板
- [ ] 成功清理资源

### 练习 2：添加自定义工具（30 分钟）

<strong>目标：</strong>使用自定义工具扩展代理

<strong>起点：</strong>使用[工具配置](#tool-configuration-in-foundry-agents)中的经典 SDK 客户端，而不是使用其他 SDK 版本的任意模板。

1. 将此确定性测试数据添加到 `agent_config.py`：
   ```python
   def get_weather(location: str) -> str:
       """Return demonstration weather, not live conditions.

       :param location: City name.
       :return: A clearly labelled fixture.
       """
       print(f"TOOL_CALLED: {location}")
       return f"Demo weather in {location}: Sunny, 72°F (fixture, not live)"
   ```
2. 将搜索工具注册和创建代码块替换为：
   ```python
   weather_tool = FunctionTool(functions={get_weather})
   project_client.agents.enable_auto_function_calls(weather_tool)
   agent = project_client.agents.create_agent(
       model=os.environ["MODEL_DEPLOYMENT_NAME"],
       name="Weather Agent",
       instructions="Call get_weather for weather questions; explain that it returns demo data.",
       tools=weather_tool.definitions,
   )
   thread = project_client.agents.threads.create()
   try:
       project_client.agents.messages.create(
           thread_id=thread.id, role="user", content="Use get_weather for Seattle."
       )
       run = project_client.agents.runs.create_and_process(
           thread_id=thread.id, agent_id=agent.id
       )
       if run.status != "completed":
           raise RuntimeError(f"Run status: {run.status}; error: {run.last_error}")
       for message in project_client.agents.messages.list(thread_id=thread.id):
           for text in message.text_messages:
               print(text.text.value)
   finally:
       project_client.agents.threads.delete(thread.id)
       project_client.agents.delete_agent(agent.id)
       project_client.close()
   ```
3. 在本地运行（此操作会调用现有 Azure 项目并产生模型费用）：
   ```bash
   python agent_config.py
   # Expected: TOOL_CALLED: Seattle, then a completed answer labelled demo data.
   ```

**成功标准：**
- [ ] 代理能够识别与天气相关的查询
- [ ] 正确调用工具
- [ ] 响应包含天气信息

### 练习 3：构建 RAG 代理（45 分钟）

<strong>目标：</strong>创建一个能够根据文档回答问题的代理

```bash
# Step 1: Deploy RAG template
azd init --template azure-search-openai-demo .
azd up

# Step 2: Upload your documents
# For the sample's local ingestion path, place supported files in data/.
# Run from the sample root after following its Python environment setup:
./scripts/prepdocs.sh
# Windows PowerShell equivalent: .\\scripts\\prepdocs.ps1

# Step 3: Test with domain-specific questions
# Open the web app URL from the azd up output
# Ask questions about your uploaded documents
# Responses should include citation references like [doc.pdf]
```

**成功标准：**
- [ ] 代理根据上传的文档回答问题
- [ ] 响应包含引用
- [ ] 对于超出范围的测试问题，代理能够妥善处理，不会提出缺乏依据的断言（这不保证未来的每个问题都能如此处理）

如果 `USE_CLOUD_INGESTION=true`，请改用示例中的云端摄取/上传工作流；本地封装有意跳过了摄取步骤。测试完成后，在 RAG 环境中运行 `azd down`，并查看将要删除的资源。

---

## 📚 后续步骤

现在你已了解 AI 代理，可以探索以下高级主题：

| 主题 | 说明 | 链接 |
|-------|-------------|------|
| <strong>多代理系统</strong> | 构建由多个协作代理组成的系统 | [零售多代理示例](../../examples/retail-scenario.md) |
| <strong>协调模式</strong> | 学习编排和通信模式 | [协调模式](../chapter-06-pre-deployment/coordination-patterns.md) |
| <strong>生产环境部署</strong> | 面向企业的代理部署 | [生产环境 AI 实践](../chapter-08-production/production-ai-practices.md) |
| <strong>代理评估</strong> | 测试和评估代理性能 | [AI 故障排除](../chapter-07-troubleshooting/ai-troubleshooting.md) |
| **AI 工作坊实验室** | 动手实践：让你的 AI 解决方案满足 AZD 就绪要求 | [AI 工作坊实验室](ai-workshop-lab.md) |

---

## 📖 其他资源

### 官方文档
- [Microsoft Foundry Agent Service](https://learn.microsoft.com/azure/ai-services/agents/)
- [Microsoft Foundry Agent Service 快速入门](https://learn.microsoft.com/azure/ai-services/agents/quickstart)
- [Semantic Kernel Agent Framework](https://learn.microsoft.com/semantic-kernel/)

### 适用于代理的 AZD 模板
- [开始使用 AI 代理](https://github.com/Azure-Samples/get-started-with-ai-agents)
- [使用 Prompty 的创意写作代理](https://github.com/Azure-Samples/contoso-creative-writer)
- [Azure Search OpenAI 演示](https://github.com/Azure-Samples/azure-search-openai-demo)

### 社区资源
- [Awesome AZD - 代理模板](https://azure.github.io/awesome-azd/?tags=ai-agents)
- [Azure AI Discord](https://discord.gg/microsoft-azure)
- [Microsoft Foundry Discord](https://discord.gg/nTYy5BXMWG)

### 适用于编辑器的代理技能
- [**Microsoft Azure 代理技能**](https://skills.sh/microsoft/github-copilot-for-azure) - 在 GitHub Copilot、Cursor 或任何受支持的代理中安装可复用的 Azure 开发 AI 代理技能。包含适用于 [Azure AI](https://skills.sh/microsoft/github-copilot-for-azure/azure-ai)、[Microsoft Foundry](https://skills.sh/microsoft/github-copilot-for-azure/microsoft-foundry)、[部署](https://skills.sh/microsoft/github-copilot-for-azure/azure-deploy)和[诊断](https://skills.sh/microsoft/github-copilot-for-azure/azure-diagnostics)的技能：
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

<strong>导航</strong>
- <strong>上一课</strong>：[Microsoft Foundry 集成](microsoft-foundry-integration.md)
- <strong>下一课</strong>：[AI 模型部署](ai-model-deployment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->