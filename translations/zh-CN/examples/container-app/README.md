# 使用 AZD 部署 Container App 的示例

此目录包含两个带有源代码、Dockerfile、
Bicep 基础设施的学习示例， `azure.yaml`。两者均未达到生产环境的安全加固要求。

## 选择一个示例

| 示例 | 实现内容 | 前置知识 |
|---|---|---|
| [简单 Flask API](../../../../examples/container-app/simple-flask-api) | 单一 Python CRUD API、内存中的条目、运行状况探测、HTTP 扩缩 | 基本的 CLI 和 HTTP 知识 |
| [双服务微服务](../../../../examples/container-app/microservices) | Node.js 网关、内部只读 Python 产品服务、遥测和扩缩 | 先完成单服务示例 |

预留 30–60 分钟，包括设置和验证。Azure 资源预配所需时间各不相同。

## 前置条件

- [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) 用于验证命令
- 安装了 Docker 且守护程序正在运行，以便构建这些容器映像
- 具有资源创建权限且区域配额充足的 Azure 订阅
- 用于 shell 示例的 Bash，或等效的 PowerShell 命令

```bash
azd version
az version
docker info
azd auth login
az login
```

这两个工具的登录会话相互独立。请使用当前稳定版 azd；截至
审核时验证的最新版本 (2026-12-10) 为 1.40.1。有关更早最低版本的声明并不构成
兼容性保证。

## 快速入门

在存储库根目录中执行：

```bash
cd examples/container-app/simple-flask-api
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

预期结果：HTTP 200，且 `"status": "healthy"`。按照示例 README 创建、
读取、更新和删除条目，并查看日志。

```mermaid
flowchart LR
    Code[Source + Dockerfile] --> Build[azd builds and publishes image]
    Bicep[Bicep infrastructure] --> Azure[Registry + Container Apps environment]
    Build --> Deploy[Service Bicep deploys image, ingress and probes]
    Azure --> Deploy
    Deploy --> Verify[Test endpoint + inspect logs]
```

初始预配会在端口 80 上使用公开的 hello-world 映像。各服务专用的
Bicep 参数文件允许 `azd deploy` 将其替换为构建的应用程序映像
以及正确的应用端口/探测 (Flask 为 8000/产品服务，网关为 8080).
将这些文件与其 `azure.yaml` `module` 设置一并保留。

## 配置：不同设置的作用

`azure.yaml` 选择源目录、语言、主机和部署模块。
容器 CPU/内存、入口、探测、副本数和扩缩规则都定义在
中 **Bicep**, 而非任意的 `resources`, `scale`，或 `regions` 服务属性。

`azd env set SOME_VALUE ...` 在本地存储一个值。只有当参数、环境映射或钩子明确使用该值时，它才会更改已部署的
资源。只有参数、环境映射或钩子明确使用该值时，它才会更改已部署的资源。
这些示例不会使用 `MAX_REPLICAS`, `SCALE_TO_ZERO_TIMEOUT`,
`CONTAINER_APP_REPLICA_TYPE`，也不会使用 azd 环境值中的自定义金丝雀设置。
编辑相关的 Bicep，然后运行 `azd up` 以重新预配和部署。

请勿将应用程序源代码放在 `infra/`. `project` 必须指向包含 Dockerfile 和依赖项清单的源代码
目录。

## 监控与成本

- `azd monitor --logs` 会打开门户视图；它不是终端日志流。
  使用 `az containerapp logs show --follow` 并填入实际资源名称。
- 简单 API 会写入 stdout 日志，这些日志通过 Container Apps/Log Analytics 收集。
  其预配的 Application Insights 资源不会自动进行检测。
- 微服务网关使用 Node.js Application Insights SDK；Python
  服务使用受支持的 Microsoft OpenTelemetry Flask 请求分发包，来处理请求、
  受支持的依赖项和应用程序日志（前提是已设置其连接字符串）。
- 缩放至零可以降低计算费用，但注册表和日志摄取/存储
  仍可能产生费用。微服务的默认设置会让副本保持运行。
  请在
  [Azure 定价计算器](https://azure.microsoft.com/pricing/calculator/).

## 中估算所在区域和用量。

高级模式——示例中未实现

- **持久化数据与身份验证:** 替换内存存储，并添加
  Microsoft Entra ID 身份验证/和授权，然后再用于生产环境。
- **蓝绿部署/金丝雀部署:** 使用 Container Apps 多修订模式、修订版本
  标签、流量权重、运行状况验证和回滚流程。
  这些示例中没有 `deploymentStrategy: canary` azd 配置。
  请参阅 [修订版本管理](https://learn.microsoft.com/azure/container-apps/revisions).
- **多区域:** 在 Bicep 中创建单独的环境和应用，并设计
  全局路由和数据一致性。服务 `regions` 列表不是 azd
  部署机制。
- **队列工作进程:** 添加工作进程源代码、依赖项、队列资源、具有数据平面角色的托管
  标识，以及经过身份验证的扩缩规则。不要照搬一个空的
  路径， `src/worker` 并指望得到可运行的项目。
- **Dapr:** 预配组件、配置边车、安装匹配的 SDK，
  并实现状态管理/和发布/订阅错误处理。
- **机密:** 尽可能使用托管标识和角色分配。仅仅
  创建 Key Vault 并不会授予应用程序访问权限，也不会加载机密。

## 版本和本地回归检查

映像使用 Node.js 26 LTS 和 Python 3.15。Microsoft OpenTelemetry 1.6.0
声明 `Python >=3.10` 时未设置上限；其 PyPI 分类器目前
列出的版本截至 3.14，但这并不明确排除 3.15。
依赖项固定为在 2026-12-10 验证过的稳定版本。

• **Python API**: Flask 3.1.3、Werkzeug 3.1.9 和 Gunicorn 27.0.1。
• <strong>网关</strong>: Express 5.3.0、Axios 1.22.0 和 Application Insights 3.17.1。
  `npm ci` 使用已提交且经过完整性校验的锁定文件。
  兼容性覆盖项保留了导出器 `1.0.0-beta.47` 和 OpenTelemetry API
  `1.9.1` 以适配 SDK 的 OpenTelemetry 2.x 依赖图；导出器 `beta.48` 会引入
  不兼容的 3.x 依赖图。启用真实 SDK 的回归测试会对此边界进行保护。
• **Python 遥测**: `microsoft-opentelemetry` 1.6.0 替代了已弃用的
  `opencensus-ext-azure`。其稳定版分发包包含上游预发布版
  OpenTelemetry 检测组件/导出器；这是受支持软件包的
  依赖项集合，并不表示每个传递依赖包都已达到 GA 阶段。
• <strong>映像拉取</strong>: 每个应用都有自己的用户分配托管标识，且该标识具有
  注册表范围的 `AcrPull`权限；注册表管理员密码已禁用。执行部署的
  主体除了资源权限之外，还需要创建角色分配的权限。
  `LegacyRegistryPermissions` 明确为 ACR 选择 RBAC 模式； `AcrPull`;
  切换到 ABAC 需要使用不同的存储库角色。

先运行各示例的源代码测试命令。然后，在存储库根目录中
对 **仅在本地容器中运行共享 HTTP 冒烟测试**:

```bash
FLASK_URL=http://localhost:8000 \
PRODUCT_URL=http://localhost:8001 \
GATEWAY_URL=http://localhost:8080 \
python -m unittest discover -s examples/container-app/tests -p 'test_http.py' -v
```

将产品端口 8000 发布为主机端口 8001，以便直接检查产品服务。
未设置 URL 时会跳过相应示例。仅停止产品容器，然后使用
测试故障处理 `GATEWAY_URL=http://localhost:8080 TEST_BACKEND_UNAVAILABLE=1`
以及相同的 unittest 命令 (保持 `PRODUCT_URL` 未设置)。之后重新启动该容器。
这些测试覆盖真实 CRUD、只读产品服务、网关转发以及经过清理的
503 故障。无需执行任何 Azure 操作或提供凭据。

官方参考： [Python 生命周期](https://devguide.python.org/versions/),
[Node.js 版本](https://nodejs.org/en/about/previous-releases),
[Flask](https://pypi.org/project/Flask/3.1.3/),
[Werkzeug](https://pypi.org/project/Werkzeug/3.1.9/),
[Gunicorn](https://pypi.org/project/gunicorn/27.0.1/),
[Express](https://www.npmjs.com/package/express/v/5.3.0),
[Axios](https://www.npmjs.com/package/axios/v/1.22.0),
[Application Insights](https://www.npmjs.com/package/applicationinsights/v/3.17.1),
[Microsoft OpenTelemetry 1.6.0 API 和运行时支持](https://pypi.org/project/microsoft-opentelemetry/1.6.0/),
[上游版本历史](https://github.com/microsoft/opentelemetry-distro-python/blob/main/CHANGELOG.md),
以及 [Microsoft 的入门建议](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).

Docker 构建默认使用公开的 PyPI/和 npm。如果你的环境使用经批准的
匿名镜像，请传入 `--build-arg PYTHON_PACKAGE_INDEX=<index-url>` 或
`--build-arg NPM_CONFIG_REGISTRY=<registry-url>`。切勿将凭据放入构建
参数、锁定文件、 `.env` 文件或已提交的源代码中。使用
重新生成 npm 锁定文件， `npm install --package-lock-only --omit-lockfile-registry-resolved` 以免
特定于环境的软件源/账户 URL 被记录；完整性哈希会保留。

Bicep 模板使用稳定版 API：
[Container Apps/环境 2026-07-01](https://learn.microsoft.com/azure/templates/microsoft.app/2026-07-01/containerapps),
[Registry 2026-11-01](https://learn.microsoft.com/azure/templates/microsoft.containerregistry/2026-11-01/registries),
[Log Analytics 2026-03-01](https://learn.microsoft.com/azure/templates/microsoft.operationalinsights/2026-03-01/workspaces),
以及 [资源组 2025-04-01](https://learn.microsoft.com/azure/templates/microsoft.resources/2025-04-01/resourcegroups).
本地编译并不能证明部署成功；较旧的 Bicep 类型包可能会
警告 Registry 的最新架构不可用。

### 验证快照 — 2026-12-10

网关映像已在本地 ARM64 Docker 引擎上成功构建
(Node.js 26.15.0)。两个 Python 映像均已重新构建并测试，使用
`--platform linux/amd64`运行 Python 3.15.3。所有映像均以 UID 1000 运行。由于测试环境中公开软件包 CDN 的 TLS 握手失败，因此使用了经批准的匿名
软件包镜像；未禁用证书检查，也未降级任何版本。
未禁用证书检查，也未降级任何版本。
`azd` 将 Container Apps 映像构建的默认架构设为 AMD64；本地映像测试不能
替代在 Azure 中验证部署和遥测摄取。

• <strong>源代码测试</strong>: Flask 5/5，产品服务 6/6，网关 8/8 项测试通过，其中包括对每个网关产品路由进行真实的
  五秒超时测试。两个 Python 映像均通过了
  `python -m pip check`；网关 `npm ls --omit=dev` 未报告任何问题。
• **HTTP 冒烟测试**: 所有三个测试套件都在构建的容器上通过，使用的是
  动态分配的环回端口。仅停止产品容器后，网关返回了经过清理的 503 响应；重新启动后则恢复为 200 响应。
  重新启动后则恢复为 200 响应。
  停止后/重新启动的测试有意跳过了两个无关的测试套件。
  这些全栈检查最初使用 Python 3.14；更新到 3.15.3 后，
  两个 Python 映像均再次通过了源代码测试、依赖项检查，以及真实的
  Gunicorn HTTP CRUD/和 AMD64 上的只读检查。
• <strong>遥测启动</strong>: 已安装的 Microsoft 分发包的控制台导出器
  在离线状态下导出了真实的 Flask 请求跨度。未测试 Azure 导出和摄取。
  后续启用遥测的回归测试复现了修复框架导入顺序之前缺少
  SERVER 跨度的问题。Node.js 也需要使用干净且兼容的 OpenTelemetry 依赖图：此前混用的 API 版本
  尽管仅 HTTP 测试通过，仍导致提供程序处于空操作状态。修复后的锁定文件
  不再出现之前的对等依赖解析警告，真实 SDK
  现在可以导出本地捕获的请求
  依赖项跨度，并共享同一个跟踪 ID。/依赖项跨度，并共享同一个跟踪 ID。
• <strong>基础设施</strong>: 这些仅在本地运行的命令使用 Bicep 0.48.1 编译了两个主模板
  及其服务模块：

```bash
az bicep build --file examples/container-app/simple-flask-api/infra/main.bicep --stdout
az bicep build --file examples/container-app/microservices/infra/main.bicep --stdout
```

编译器对 `BCP081` Registry API 2026-11-01 发出警告 (其类型尚未包含在
该本地编译器包中) 并提示有更新版本的 Bicep；没有
更新任何全局工具。 `git diff --check -- examples/container-app` 检查通过。存储库的
离线链接检查器验证了所有三个已编辑的 README：15 个本地链接，零
失败项 (在临时容器中运行，因为主机缺少 Markdown).
这些示例未执行任何 Azure 资源
操作、云部署、映像发布或实时遥测验证。资源预配
和部署以及 Azure RBAC 传播/仍需作为单独的集成检查。
仍需作为单独的集成检查。

## 清理

在示例目录中执行：

```bash
azd down
```

查看删除提示，并确认专用资源组已删除。
未经额外设计和测试，请勿将这些示例用作生产环境基线。

[示例索引](../README.md) · [课程主页](../../README.md) ·
[Container Apps 文档](https://learn.microsoft.com/azure/container-apps/) ·
[报告问题](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->