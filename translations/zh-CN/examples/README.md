# 示例——英文源码与 Azure Samples

这些是学习示例，而非经过生产认证的应用程序。运行命令之前，请阅读每个
示例的先决条件、限制、费用和清理说明。
必须在你的订阅中检查 Azure 的可用性和配额。

- [课程主页](../README.md)
- [安装](../docs/chapter-01-foundation/installation.md)
- [故障排查](../docs/chapter-07-troubleshooting/common-issues.md)

## 本地实际包含的内容

共有 <strong>四个应用程序示例</strong> 和 <strong>一个基础设施脚手架</strong>:

| 示例 | 本地实现 | 学习重点 | 级别 |
|---|---|---|---|
| [简单 Flask API](../../../examples/container-app/simple-flask-api) | Flask CRUD API、Dockerfile、Bicep， `azure.yaml` | 容器部署、探针、日志 | 初级 |
| [双服务微服务](../../../examples/container-app/microservices) | Node.js 网关和只读 Python 产品服务、Dockerfile、Bicep， `azure.yaml` | 内部 HTTPS 通信、独立扩缩容 | 中级 |
| [数据库应用](../../../examples/database-app) | Flask 读取 API、Azure SQL、App Service、Bicep， `azure.yaml` | SQL 连接、初始化、日志 | 中级 |
| [Azure OpenAI 聊天](../../../examples/azure-openai-chat) | 本地 Python CLI、Azure OpenAI 和 Key Vault Bicep，仅含基础设施 `azure.yaml` | 模型预配、聊天记录、令牌数量估算 | 中级 |
| [零售基础设施](../../../examples/retail-multiagent-arm-template) | ARM 模板、参数、Bash 部署脚本； **仅含 hello-world 容器** | 未来多智能体应用的基础设施 | 高级 |

该 [零售场景](retail-scenario.md) 是一个 <strong>架构蓝图</strong>, 而非
完整的多智能体实现。不包含零售智能体代码、聊天前端、路由
API、搜索数据管道、评估 CLI、自动故障转移或生产环境
加固。这些内容必须单独设计、构建和测试。

该 [微服务概述](microservices/README.md) 指向可运行的
双服务示例；它不是另一个部署目录。

## 推荐学习路径

1. 部署 Flask API 并验证 `/health` 和 CRUD 操作。
2. 部署数据库应用并验证其中预置的五个产品。
3. 部署双服务示例并验证从网关到产品服务的请求。
4. 预配聊天资源并运行交互式 CLI，运行位置为 <strong>本地</strong>.
5. 完成可运行的示例后，研究零售蓝图。

每个应用程序示例大约需要 30–60 分钟，包括准备先决条件和
验证。零售实现是一个独立的开发项目，不是
30 分钟的工作坊。阅读其架构大约需要 2–3 小时；实现
和达到生产就绪状态所需的时间可能远远超过指南中示例性的
80–120 个开发小时。

## 快速入门

对于第一个容器示例，在仓库根目录下运行：

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

预期结果：HTTP 200 和包含以下内容的 JSON： `"status": "healthy"`.
本地构建容器需要 Docker 正在运行。

对于聊天，请按照 [聊天 README](azure-openai-chat/README.md)中的说明：使用
`azd provision`，将 API 密钥从 Key Vault 加载到当前 shell 中，安装
`src/requirements.txt`，然后运行 `python src/chat.py`。不存在托管的聊天服务。

对于零售，请使用 [ARM 指南](retail-multiagent-arm-template/README.md).
它没有 `azure.yaml` ，并且 <strong>不会</strong> 由以下命令部署或移除： `azd up`/`azd down`.

## 费用与限制

- 所有部署都会创建产生费用的 Azure 资源。缩容到零仅适用于
  应用计算资源；它不会消除注册表、数据库、存储、搜索或日志费用。
- 具体价格取决于区域、货币、流量、模型/SKU 和保留期限。
  部署前请使用 [Azure 定价计算器](https://azure.microsoft.com/pricing/calculator/)
  ，并在 Azure Cost Management 中配置预算。
- Flask CRUD 数据存储在内存中，默认限制为一个工作进程，
  最多一个副本。重启或缩容到零时数据会消失。这不是持久存储。
- 产品微服务仅提供 GET 端点。不包含订单服务、用户
  服务、数据库、Service Bus、C#或 Go 实现。
- Application Insights 资源不会自动为每个应用程序添加检测。
  请查阅各个示例，了解实际发出的遥测数据。
- 示例未实现应用程序身份验证。在投入生产之前，请添加身份管理、授权、
  持久存储、网络控制、测试和运维流程。

## 外部 Azure Samples——需单独克隆

这些链接指向独立仓库，仅供参考， <strong>不是本地示例</strong>.
其维护者负责设置说明、实现、依赖项和费用。

| 示例 | 重点 |
|---|---|
| [Node.js + MongoDB 待办事项](https://github.com/Azure-Samples/todo-nodejs-mongo) | 带数据库的 Node.js 应用程序 |
| [C# + SQL 待办事项](https://github.com/Azure-Samples/todo-csharp-sql) | C# 和 Azure SQL |
| [Static Web Apps + Functions](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) | 使用 C# Functions 和 SQL 的静态前端 |
| [Python Functions + MongoDB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) | Python 无服务器应用程序 |
| [Container Apps 商店 API](https://github.com/Azure-Samples/container-apps-store-api-microservice) | 容器化商店后端 |
| [AI 聊天快速入门](https://github.com/Azure-Samples/get-started-with-ai-chat) | AI 聊天应用程序 |
| [AI 智能体快速入门](https://github.com/Azure-Samples/get-started-with-ai-agents) | 智能体应用程序 |
| [Search + OpenAI 演示](https://github.com/Azure-Samples/azure-search-openai-demo) | 使用搜索和引用的 RAG |
| [Contoso Chat](https://github.com/Azure-Samples/contoso-chat) | 对话式 AI 示例 |
| [Container Apps 上的 Java](https://github.com/Azure-Samples/java-on-aca) | Java 微服务 |

在以下位置发现更多项目： [AZD 模板库](https://azure.github.io/awesome-azd/).
在查看外部项目当前的 README 之前，不要假设它支持 `azd` 。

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

本索引不承诺提供共享的 `configurations/`, `scripts/`或测试目录。
实际文件和可选的扩展思路在各个指南中列出。

## 清理

对于四个 AZD 示例，请运行以下命令，运行位置为 <strong>所选示例目录</strong>:

```bash
azd down
```

请查看删除提示。对于零售示例，请按照其 ARM 指南中的说明，
仅删除你创建的专用资源组。清理后请检查 Azure Cost Management；
计费数据可能会稍后显示。

## 贡献

每个应用程序示例都应包含源码、基础设施、部署配置、可操作的设置和
验证步骤、限制以及清理说明。
请明确标注仅含架构的材料和不完整的代码片段。
未经部署、功能和运维测试，不要声称已具备生产就绪状态。

[常见问题](../resources/faq.md) · [学习指南](../resources/study-guide.md) ·
[报告问题](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->