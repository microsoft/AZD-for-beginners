# 示例 — 英文源代码和 Azure 示例

这些是学习示例，并非经过生产环境认证的应用程序。运行命令前，请阅读每个
示例的先决条件、限制、费用和清理说明。请在你的订阅中检查 Azure 的可用性和配额。
后再运行命令。

- [课程主页](../README.md)
- [安装](../docs/chapter-01-foundation/installation.md)
- [故障排除](../docs/chapter-07-troubleshooting/common-issues.md)

## 本地实际包含的内容

这里有 <strong>四个应用程序示例</strong> 和 <strong>一个基础设施脚手架</strong>:

| 示例 | 本地实现 | 学习重点 | 级别 |
|---|---|---|---|
| [简单 Flask API](../../../examples/container-app/simple-flask-api) | Flask CRUD API、Dockerfile、Bicep， `azure.yaml` | 容器部署、探针、日志 | 初级 |
| [双服务微服务](../../../examples/container-app/microservices) | Node.js 网关和只读 Python 产品服务、Dockerfile、Bicep， `azure.yaml` | 内部 HTTPS 通信、独立扩展 | 中级 |
| [数据库应用](../../../examples/database-app) | Flask 读取 API、Azure SQL、App Service、Bicep， `azure.yaml` | SQL 连接、初始化、日志 | 中级 |
| [Azure OpenAI 聊天](../../../examples/azure-openai-chat) | 本地 Python CLI、无密码 Foundry 帐户/项目/模型 Bicep，仅包含基础设施 `azure.yaml` | Entra 身份验证、v1 Responses、聊天记录 | 中级 |
| [零售基础设施](../../../examples/retail-multiagent-arm-template) | ARM 模板、参数、Bash 部署脚本； **仅包含 hello-world 容器** | 面向未来多智能体应用的基础设施 | 高级 |

这个 [零售场景](retail-scenario.md) 是一个 <strong>架构蓝图</strong>, 而不是
完整的多智能体实现。不包含零售智能体代码、聊天前端、路由器
API、搜索数据管道、评估 CLI、自动故障转移或生产环境
加固。这些内容必须单独设计、构建和测试。

这个 [微服务概述](microservices/README.md) 指向可运行的
双服务示例；它不是另一个部署目录。

## 已验证的内容

这份 [2026 年 12 月 10 日验证记录](VALIDATION.md) 列出了
使用 azd 1.40.2 对每个本地应用程序执行的具体检查。其中包括真实 HTTP 检查、
无密码模型调用、SQL 持久化和托管身份检查，以及
已实现部分的跨服务遥测。聊天应用仍然是一个
调用 Azure 的本地 CLI，而不是托管式 Web 应用程序。

零售示例有成功的库存和嵌入推理证据，但其
完整的多区域脚手架仍受阻，且未提供可运行的智能体应用程序。完整的 dev-container 映像构建也已通过，但存在已记录的
默认 post-create 包网络限制。请将源代码构建、映像
构建、在线服务检查和完整的 Azure 部署视为不同的结果。
。

## 建议的学习路径

1. 部署 Flask API 并验证 `/health` 和 CRUD 操作。
2. 部署数据库应用，并验证已植入的五种产品。
3. 部署双服务示例，并验证网关到产品服务的请求。
4. 预配聊天资源并在本地运行交互式 CLI <strong>本地</strong>.
5. 完成可运行示例后，再学习零售蓝图。

每个应用程序示例（包括先决条件和验证）大约需要 30–60 分钟。
零售实现是一个独立的开发项目，而不是
30 分钟的工作坊。阅读其架构约需 2–3 小时；实现
和达到生产就绪状态可能需要比指南中所示的
80–120 个开发小时长得多。

## 快速入门

在仓库根目录中，运行以下命令来启动第一个容器示例：

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

预期结果：HTTP 200，且 JSON 中包含 `"status": "healthy"`.
你需要先启动 Docker，才能在本地构建容器。

对于聊天示例，请按照 [聊天 README](azure-openai-chat/README.md)中的说明操作：使用
`azd provision`，加载非机密终结点/部署输出，使用
Azure CLI 登录，安装 `src/requirements.txt`，然后运行 `python src/chat.py`.
没有托管式聊天服务，也无需获取 API 密钥。

对于零售示例，请参阅 [ARM 指南](retail-multiagent-arm-template/README.md).
它没有 `azure.yaml` ，并且 <strong>未</strong> 通过 `azd up`/`azd down`.

## 费用和限制

- 所有部署都会创建需要付费的 Azure 资源。缩放到零仅适用于
  应用计算资源；它不会消除注册表、数据库、存储、搜索或日志费用。
- 确切价格取决于区域、货币、流量、模型/SKU 和保留期。
  部署前请使用 [Azure 定价计算器](https://azure.microsoft.com/pricing/calculator/)
  并在 Azure 成本管理中配置预算。
- Flask CRUD 数据存储在内存中，默认情况下仅限一个工作进程和最多一个副本。
  重启或缩放到零后，数据会消失。这不是持久化存储。
- 产品微服务仅公开 GET 端点。不包含订单服务、用户
  服务、数据库、Service Bus、C## 或 Go 实现。
- Application Insights 资源不会自动对每个应用程序进行检测。
  请查阅各个示例，了解实际发出的遥测数据。
- 这些示例未实现应用程序身份验证。在投入生产前，请添加身份、授权、
  持久化存储、网络控制、测试和运维流程。

## 外部 Azure 示例 — 需单独克隆

这些链接指向独立的仓库， <strong>并非本地示例</strong>.
其维护者负责安装说明、实现、依赖项和费用。

| 示例 | 重点 |
|---|---|
| [Node.js + MongoDB 待办事项](https://github.com/Azure-Samples/todo-nodejs-mongo) | 带数据库的 Node.js 应用程序 |
| [C# + SQL 待办事项](https://github.com/Azure-Samples/todo-csharp-sql) | C# 和 Azure SQL |
| [Static Web Apps + Functions](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) | 带有 C# Functions 和 SQL 的静态前端 |
| [Python Functions + MongoDB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) | Python 无服务器应用程序 |
| [Container Apps 商店 API](https://github.com/Azure-Samples/container-apps-store-api-microservice) | 容器化商店后端 |
| [AI 聊天快速入门](https://github.com/Azure-Samples/get-started-with-ai-chat) | AI 聊天应用程序 |
| [AI 智能体快速入门](https://github.com/Azure-Samples/get-started-with-ai-agents) | 智能体应用程序 |
| [搜索 + OpenAI 演示](https://github.com/Azure-Samples/azure-search-openai-demo) | 使用搜索和引文的 RAG |
| [Contoso Chat](https://github.com/Azure-Samples/contoso-chat) | 对话式 AI 示例 |
| [Container Apps 上的 Java](https://github.com/Azure-Samples/java-on-aca) | Java 微服务 |

**上游状态已于 2026 年 12 月 10 日检查:** 四个 `todo-*` 本表中的仓库
以及 `contoso-chat` 均已 <strong>归档</strong>. 。请仅将它们作为历史
参考资料，而非当前部署的起点。其他五个仓库
未归档。 [置顶后续记录](VALIDATION.md#external-source-pins-and-validation-scope)
记录了 11 项已完成的组件构建/测试检查（共 20 项），包括备用
公共包传输方式。还有九个单元仍受阻；本次审计未对这些外部
应用程序进行新的 Azure 部署。

在此处发现更多项目： [AZD 模板库](https://azure.github.io/awesome-azd/).
请勿假设外部项目支持 `azd` ；请先查看其当前 README。

## 仓库结构

```text
examples/
├── azure-openai-chat/               # Local CLI + model infrastructure
├── container-app/
│   ├── simple-flask-api/            # Single Flask API
│   └── microservices/               # Gateway + read-only product service
├── database-app/                    # Flask + Azure SQL on App Service
├── microservices/README.md          # Navigation to the canonical example
├── retail-multiagent-arm-template/  # Infrastructure scaffold only
└── retail-scenario.md               # Architecture blueprint
```

这里没有承诺提供共享的 `configurations/`, `scripts/`目录，也没有由此索引承诺的测试目录，
实际文件和可选扩展思路请参阅各指南。

## 清理

对于四个 AZD 示例，请在所选示例目录中运行此 <strong>命令</strong>:

```bash
azd down
```

请查看删除提示。对于零售示例，仅删除你创建的专用资源组，
并按照其 ARM 指南中的说明操作。清理后请检查 Azure 成本管理；
计费数据可能会延迟到达。请确认删除已经完成，
而不仅仅是已提交。未经单独的所有权审核和明确批准，
请勿删除重复使用的 Foundry 项目或清除软删除项。

## 贡献

每个应用程序示例都应包含源代码、基础设施、部署配置、可执行的设置和
验证步骤、限制和清理说明。
明确标注仅包含架构的材料和未完成的代码片段。
未经部署、功能和运维测试，不要声称已达到生产就绪状态。

[常见问题](../resources/faq.md) · [学习指南](../resources/study-guide.md) ·
[报告问题](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->