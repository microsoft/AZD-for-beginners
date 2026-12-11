# 多智能体客户支持——零售架构蓝图

**第 5 章：多智能体 AI 解决方案**

- [课程主页](../README.md)
- [第 5 章](../docs/chapter-05-multi-agent/README.md)
- [先修要求：AI 集成](../docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- [下一章：容量规划](../docs/chapter-06-pre-deployment/capacity-planning.md)
- [ARM 基础设施脚手架](retail-multiagent-arm-template/README.md)

> **架构指南，而非可运行的应用程序.** 唯一的零售实现
> 文件是 `azuredeploy.json`, `azuredeploy.parameters.json`，而 `deploy.sh` 中的
> `retail-multiagent-arm-template/`. 路由器/前端容器是 hello-world
> 占位内容。本地不存在零售智能体、UI、数据摄取管道、评估器、扫描器或
> 应用程序测试套件。

## 概述

**目标:** 设计一个包含客户智能体和库存
智能体的客户支持系统，明确基础设施提供的内容，并规划缺失的应用程序
契约和验证方案。

**受众:** 已完成本地
[聊天示例](../../../examples/azure-openai-chat) 和 [双服务容器示例](../../../examples/container-app/microservices).
架构研究预留 2–3 小时。构建应用程序是一个独立
项目：对于有经验的开发者，80–120 小时是一个用于规划的示例性估算，
而非 <strong>交付承诺</strong>; 生产加固、测试、
安全审查和运维还需要额外工作。

### 学习成果

- 解释路由、内容 grounding、工具权限和对话所有权。
- 区分模型标识符、部署名称、API 版本和 ARM 版本。
- 设计文档摄取与检索，并确保向量维度匹配。
- 定义可验证的功能、评估和故障恢复要求。
- 区分可选的架构目标与实际预配的资源。

## 解决方案架构

```mermaid
flowchart TB
    User[Customer] --> Frontend[Frontend — must build]
    Frontend --> Router[Authenticated router — must build]
    Router --> Customer[Customer agent — must build]
    Router --> Inventory[Inventory agent — must build]
    Customer --> Chat[Primary chat deployment]
    Inventory --> Mini[Optional mini deployment]
    Customer --> Search[AI Search — empty service]
    Inventory --> Stock[Inventory source + tool — must build]
    Search --> Index[Index + ingestion — must build]
    Blob[Blob documents] --> Processor[Document pipeline — must build]
    Processor --> DocAI[Document Intelligence]
    Processor --> Embeddings[Optional embeddings deployment]
    Processor --> Index
    Router --> Cosmos[Cosmos DB chat-history container]
    Router -. instrument .-> Insights[Optional Application Insights]
    Customer -. instrument .-> Insights
    Eval[Evaluation runner — must build] --> Grader[Grader deployment]
```

这是一个 <strong>目标应用程序架构</strong>, 而不是运行中智能体
服务的示意图。ARM 脚手架只会创建底层服务和两个占位
容器。它不包含 Front Door、容器注册表、托管标识、角色分配、
专用终结点、故障转移、应用程序监测或警报。

### 职责与契约

| 组件 | 所需行为 | 认定完成前所需的证据 |
|---|---|---|
| 前端 | 验证用户身份、呈现聊天界面、安全地上传文档 | UI 和上传测试、易于理解的错误提示 |
| 路由器 | 授权请求、选择智能体、限制工具调用/超时 | 路由测试、授权检查、故障测试 |
| 客户智能体 | 基于已批准来源/为产品相关问题提供依据 | 引用准确；缺少数据时拒绝作答 |
| 库存工具 | 使用限定范围的权限读取权威库存数据 | 确定性库存测试；不得虚构可用情况 |
| 文档管道 | 提取、分块、嵌入、索引、更新/删除 | 已索引的测试数据和重试/死信处理行为 |
| 对话存储 | 隔离用户、执行保留期限 | 跨用户授权和 TTL 测试 |
| 评估运行器 | 将输出与真实情况和评分标准进行比较 | 覆盖率、失败次数、可复现的报告 |

可以把路由器看作接待台，把工具看作受限的内部系统：
选择某位专员，并不意味着获准访问所有客户的记录。
应在应用程序代码和数据服务中执行身份验证和权限控制，而不是依赖提示词。

## 基础设施与应用程序

预配之前，请先阅读 [脚手架 README](retail-multiagent-arm-template/README.md) ，了解
其中列出的确切资源、模式、成本和限制。

| 逻辑用途 | ARM 部署名称 | 模型 / 版本 | 默认区域 |
|---|---|---|---|
| 客户聊天 | `gpt-4.1-chat` | `gpt-4.1` / `2025-04-14` | `eastus2` |
| 库存 | `gpt-4.1-mini-inventory` | `gpt-4.1-mini` / `2025-04-14` | `westus2`，可选 |
| 嵌入 | `text-embedding-ada-002` | `text-embedding-ada-002` / `2` | `francecentral`，可选 |
| 评估 | `gpt-4.1-grader` | `gpt-4.1` / `2025-04-14` | 默认使用主区域 |

检查模型/版本/SKU 可用性和配额，并在 <strong>每个区域</strong>. Chat/mini/评分器
使用 `GlobalStandard`；嵌入使用 `Standard`。容量单位与 TPM 的换算关系
因模型而异。不要把不同类型的容量单位相加，并将其视为通用配额保证。

Azure OpenAI 请求的 `model` 参数是 <strong>部署名称</strong>, ，而
不一定是目录中的模型标识符。数据平面 API 版本 `2024-10-21`
不同于模型版本 `2025-04-14` ，也不同于 ARM 资源版本。 `apiVersion`.
仅更改数据平面 API 版本，无法解决模型不可用的问题。

`--no-multi-region` 会跳过次要账户和嵌入账户。主聊天账户和
独立的评分器账户仍会保留。单独的模型账户不会自动提供
故障转移；这需要应用程序路由、兼容的部署、运行状况检查、
重试限制和数据驻留审查。

## 实现路线图

### 1. 从一个经过测试的交互开始

在预配大型脚手架之前，先使用本地聊天示例验证
推理连接。定义一个有代表性的客户问题、获准使用的
答案来源、预期引用，以及缺少该来源时的故障行为。

### 2. 定义路由和工具边界

自行创建路由器源代码、依赖清单、Dockerfile 和测试。一个
示例契约可以是 `POST /chat` 并使用 `{"message":"...","conversation_id":"..."}`.
**该端点是设计提案；ARM 模板并未实现它。.**

验证请求正文类型/和限制，从身份验证中获取用户身份，强制执行
对话所有权，设置请求超时，并返回有意义的错误代码。
不要将 HTTP 失败或空回复视为成功的智能体结果。

### 3. 实现内容 grounding 和数据摄取

ARM 模板不会创建搜索索引。以下是一个 **参考 JSON
片段，需要根据你自己的索引定义进行调整；它**, 不是仓库中已有的文件：

```json
{
  "name": "retail-product-index",
  "fields": [
    {"name": "id", "type": "Edm.String", "key": true},
    {"name": "title", "type": "Edm.String", "searchable": true},
    {"name": "content", "type": "Edm.String", "searchable": true},
    {"name": "category", "type": "Edm.String", "filterable": true},
    {
      "name": "content_vector",
      "type": "Collection(Edm.Single)",
      "searchable": true,
      "dimensions": 1536,
      "vectorSearchProfile": "retail-profile"
    }
  ],
  "vectorSearch": {
    "algorithms": [{"name": "retail-hnsw", "kind": "hnsw"}],
    "profiles": [{"name": "retail-profile", "algorithm": "retail-hnsw"}]
  }
}
```

此配置文件将向量字段关联到其算法。维度必须与
实际嵌入输出 (相匹配；此 `ada-002` 部署的维度为 1536)。对于 Python 检索，
请使用 `azure.search.documents.models.VectorizedQuery` 而不是使用缺少向量查询类型的、不完整的
字典：

```python
# Reference function only: supply an authenticated async SearchClient and an embedding.
from azure.search.documents.models import VectorizedQuery

async def retrieve(search_client, embedding):
    results = await search_client.search(
        search_text=None,
        vector_queries=[VectorizedQuery(
            vector=embedding,
            k_nearest_neighbors=5,
            fields="content_vector"
        )],
        select=["id", "title", "content"]
    )
    return [document async for document in results]
```

创建单独的数据摄取实现，并完成以下工作：

1. 授权上传访问并验证内容类型和大小。
2. 使用经过身份验证的 SDK 调用读取专用 Blob。仅凭专用 Blob URL
   并 <strong>不</strong> 能作为 Document Intelligence 的可读取输入；请发送下载后的字节数据，使用
   `AnalyzeDocumentRequest(bytes_source=...)` ；或者在审查访问要求后，使用范围适当且
   生命周期较短的 SAS。
3. 提取文本，将其分块到符合嵌入限制的大小，并生成嵌入。
4. 创建稳定且有效的文档键，并上传向量匹配的分块。
5. 检查每份文档的索引结果、处理重试，并更新或/删除过期数据。

不要将任意用户键值/插入 OData 筛选条件。应将字段加入允许列表，
验证值类型，并转义字符串中的引号。布尔和数值筛选条件需要使用
带类型的字面值，而不是带引号的字符串。

### 4. Web grounding

**Bing Search v7 已于 2025 年 8 月 11 日退役.** 旧版 `Microsoft.Bing/accounts`
资源和 `api.bing.microsoft.com/v7.0/search` 示例不属于受支持的
实现路径。请在 Microsoft Foundry 中评估当前受支持的 grounding 集成，并检查
其 SDK、权限、计费和引用要求；此处并未实现任何此类集成。
它不能直接替代已退役的终结点。

### 5. 添加遥测和评估

创建 Application Insights 并不意味着代码已完成监测。构建新应用程序时，请使用受支持的 Azure Monitor
OpenTelemetry 监测，在服务之间传递跟踪
上下文，并避免记录客户提示词、文档或机密。
截断查询并 <strong>不</strong> 会使其匿名化。

衡量请求时长、路由/工具故障、检索相关性、引用
准确性、令牌用量和拒绝作答情况。将真实的库存/政策事实
与评估用例一同保存：评分器无法仅凭问题和答案
可靠地判断事实准确性。

评分器部署不等于评估运行器。请实现带版本管理的评分标准、
结构化输出、/架构验证、分数范围检查、传输故障计数，
以及经过人工审核的用例。请单独报告未完成的/错误用例；不要将
它们作为成功评分处理，也不要悄悄地将其纳入低质量模型响应。

同样，少量关键字检查也不能作为安全认证。失败的 HTTP
请求、缺失的测试策略或空响应都必须使测试结果变为“不确定”或 **“失败”，
而不是**, 得出“100% 安全”的分数。在声称已达到生产就绪状态之前，请使用适当的
工具并进行人工审查，开展经授权的测试。

### 6. 部署你的应用程序

创建你自己的源代码目录、清单、测试、容器注册表和镜像拉取
权限。将占位内容替换为构建好的镜像，并更新入口/探针，使其
符合每个应用的侦听端口。在 Bicep 中或通过明确支持的 azd 环境映射配置运行时
环境变量。

不存在通用的 `config` 字典，可以放在 azd 服务下并自动
创建运行时环境变量。 `azd env set` 只有
显式使用这些值的资源才会发生变化。此脚手架未实现 Canary 部署、区域列表或微调挂钩。
。

## 实用设计练习

以下是 **架构练习，**, 并非声称提供可执行的零售入门代码。

### 练习 1：验证边界

**起点：:** 中的三个文件 `retail-multiagent-arm-template/`.
**目标：:** 区分资源预配与应用程序功能。
打开 `azuredeploy.json`，找到两个容器镜像和 `targetPort` 值，
然后列出仓库中缺失的应用程序组件。

**成功标准： / 回答:** 两个镜像都是侦听端口 80 的 hello-world 占位镜像；智能体、聊天 UI、
路由处理程序、索引/摄取、评估器和扫描器
均不存在。占位根请求成功并不能验证 `/chat`.
**常见问题：:** 误以为诸如 `retail-router` 这样的资源名称就代表可运行代码。

### 练习 2：追踪向量配置

**起点：:** 上方的索引 JSON。
**目标：:** 理解字段 → 配置文件 → 算法之间的关系。
确定改用输出维度不同的嵌入模型时，哪些值必须更改，然后检查
函数。 `retrieve` 。

**成功标准： / 回答：:** 将字段 `dimensions` 更改为实际向量长度；
确保 `vectorSearchProfile` 与已声明的配置文件及其算法保持一致；
查询 `fields` 必须指定向量字段。更换嵌入模型时，
重新生成现有文档向量。
**常见问题：:** 只更改模型名称，却保留不兼容的向量。

### 练习 3：定义故障测试

**起点：:** 职责表。
**目标：:** 防止误判为成功。
为库存 API 不可用、搜索索引中没有匹配文档，以及评估请求返回 HTTP 503 的情况，
编写预期行为。

**成功标准： / 回答：:** 不得虚构库存值；缺少上下文时应明确拒绝作答或
升级处理；评估应报告传输故障，不能将其视为质量或安全测试通过。
构建应用程序时，添加可执行测试。
**常见问题：:** 捕获所有异常后继续执行，并返回空答案。

## 成本、故障排除与清理

- 即使搜索索引为空且应用仍是占位内容，基础设施也会持续产生费用。
  请参考当前区域价格；“最低配置”和多区域都不意味着免费。
- 令牌成本取决于模型、缓存/与未缓存的输入、输出以及部署 SKU。
  只有在测量工作负载并确认质量结果值得时，路由才可能节省成本；
  无法保证固定节省 60–80%。
- 预配前请检查模型可用性和配额；并区分权限、
  部署名称、区域、模型版本和 API 版本错误。
- 不要运行并不存在的 `setup-data.sh`、评估器 CLI 或 `pytest tests/` 命令。
  其实现工作属于你的开发待办事项。
- 此脚手架仅使用 ARM：请遵循其中的
  [验证和清理说明](retail-multiagent-arm-template/README.md).
  `azd down` 不会管理这些资源。

## 相关资源

- [可运行的本地聊天示例](../../../examples/azure-openai-chat)
- [可运行的双服务容器示例](../../../examples/container-app/microservices)
- [AI Search 向量索引](https://learn.microsoft.com/azure/search/vector-search-how-to-create-index)
- [Container Apps 文档](https://learn.microsoft.com/azure/container-apps/)
- [故障排除](../docs/chapter-07-troubleshooting/common-issues.md)
- [报告问题](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->