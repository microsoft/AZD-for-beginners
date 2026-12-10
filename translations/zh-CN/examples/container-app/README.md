# 带 AZD 的 Container App 部署示例

此目录包含两个带源代码的学习示例，
Bicep 基础设施以及 `azure.yaml`。两者均未针对生产环境进行强化。

## 选择一个示例

| 示例 | 实现内容 | 前置条件 |
|---|---|---|
| [简单 Flask API](../../../../examples/container-app/simple-flask-api) | 单个 Python CRUD API、内存中的项目、健康探测、HTTP 自动缩放 | 基本 CLI 和 HTTP 知识 |
| [双服务微服务](../../../../examples/container-app/microservices) | Node.js 网关、内部只读 Python 产品服务、遥测和自动缩放 | 请先完成单服务示例 |

设置和验证共需 30–60 分钟。Azure 预配时间各不相同。

## 前置条件

- [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) 用于验证命令
- Docker，且其守护进程正在运行，以便构建这些容器映像
- 具有资源创建权限和充足区域配额的 Azure 订阅
- 用于 shell 示例的 Bash，或等效的 PowerShell 命令

```bash
azd version
az version
docker info
azd auth login
az login
```

这两个工具使用各自独立的登录会话。请使用当前稳定版 azd；截至审阅时当前
发布版本为 1.37.2。旧版声称的最低版本并不构成
兼容性保证。

## 快速入门

在存储库根目录中：

```bash
cd examples/container-app/simple-flask-api
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

预期结果：HTTP 200，且 `"status": "healthy"`。请按照示例 README 创建、
读取、更新和删除一个项目，并检查日志。

```mermaid
flowchart LR
    Code[Source + Dockerfile] --> Build[azd builds and publishes image]
    Bicep[Bicep infrastructure] --> Azure[Registry + Container Apps environment]
    Build --> Deploy[Service Bicep deploys image, ingress and probes]
    Azure --> Deploy
    Deploy --> Verify[Test endpoint + inspect logs]
```

初始预配会在端口 80 上使用公共 hello-world 映像。特定于服务的
Bicep 参数文件允许 `azd deploy` 将其替换为构建的应用程序映像
和正确的应用端口/探测 (Flask 为 8000/产品服务，网关为 8080).
请将这些文件与其 `azure.yaml` `module` 设置一同保留。

## 配置：更改什么会产生什么影响

`azure.yaml` 用于选择源目录、语言、主机和部署模块。
容器 CPU/内存、入口、探测、副本数量和缩放规则均在
中定义 **Bicep**, 而不是任意的 `resources`, `scale`，或 `regions` 服务属性。

`azd env set SOME_VALUE ...` 会在本地存储一个值。只有参数、环境映射或钩子明确使用该值时，它才会更改已部署的
资源。
这些示例不会使用 `MAX_REPLICAS`, `SCALE_TO_ZERO_TIMEOUT`,
`CONTAINER_APP_REPLICA_TYPE`，也不会使用来自 azd 环境值的自定义金丝雀设置。
编辑相关的 Bicep 文件，然后运行 `azd up` 以重新预配和部署。

不要将应用程序源代码放在 `infra/`. `project` 必须指向包含 Dockerfile 和依赖项清单的源代码
目录。

## 监控和成本

- `azd monitor --logs` 打开门户视图；它不是终端日志流。
  使用 `az containerapp logs show --follow` 并提供实际资源名称。
- 简单 API 会写入 stdout 日志，这些日志通过 Container Apps/Log Analytics 收集。
  预配的 Application Insights 资源不会自动进行检测。
- 微服务网关使用 Node.js Application Insights SDK；Python
  服务会导出应用程序日志跟踪。完整的 Python 请求/依赖项跟踪
  尚未配置。
- 缩减到零可降低计算费用，但注册表和日志摄取/存储
  仍可能产生费用。微服务默认配置会让副本持续运行。
  请在
  [Azure 定价计算器](https://azure.microsoft.com/pricing/calculator/).

## 高级模式 — 不包含实现

以下是设计方向，并非额外的本地项目或可直接复制运行的代码片段：

- **持久化数据和身份验证:** 替换内存存储，并添加
  Microsoft Entra ID 身份验证/以及生产环境所需的授权。
- **蓝绿/金丝雀:** 使用 Container Apps 多修订模式、修订
  标签、流量权重、健康验证和回滚流程。
  这些示例中没有 `deploymentStrategy: canary` azd 配置。
  请参阅 [修订管理](https://learn.microsoft.com/azure/container-apps/revisions).
- **多区域:** 在 Bicep 中创建独立环境和应用，并设计
  全局路由和数据一致性。服务 `regions` 列表不是 azd
  部署机制。
- **队列工作进程:** 添加工作进程源代码、依赖项、队列资源、具有数据平面角色的托管
  标识，以及经过身份验证的缩放规则。不要复制
  一个空的 `src/worker` 路径并期待得到可运行的项目。
- **Dapr:** 预配组件、配置 sidecar、安装匹配的 SDK，
  并实现状态/和发布/订阅错误处理。
- **机密:** 尽可能使用托管标识和角色分配。仅仅
  创建 Key Vault 并不会授予应用程序访问权限，也不会加载机密。

## 清理

在示例目录中：

```bash
azd down
```

查看删除提示，并确认专用资源组已删除。
未经额外设计和测试，请勿将这些示例用作生产基线。

[示例索引](../README.md) · [课程主页](../../README.md) ·
[Container Apps 文档](https://learn.microsoft.com/azure/container-apps/) ·
[报告问题](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->