# 双服务微服务 — Azure Container Apps

**级别:** 中级 · **时间:** 包含设置时间在内 45–60 分钟

此学习示例实现了一个 **Node.js API Gateway** 和一个 **只读 Python
Product Service**. 包含源代码、Dockerfiles、Bicep 和 azd 配置。
这不是经过生产环境强化的系统。

## 你将学到什么

- 独立部署两个服务。
- 通过 HTTPS 使用内部后端 FQDN。
- 验证成功、未找到和服务不可用时的响应。
- 了解遥测和独立扩缩边界。

```mermaid
flowchart LR
    Client -->|HTTPS| Gateway[Public Node.js gateway — port 8080]
    Gateway -->|HTTPS internal FQDN| Product[Internal Python product API — port 8000]
    Gateway -. request/dependency telemetry .-> Insights[Application Insights]
    Product -. OpenTelemetry requests/dependencies/logs .-> Insights
```

产品目录在内存中包含五个固定产品。这里 **没有 POST、
PUT 或 DELETE 处理程序**, 数据库、Service Bus、订单/用户/通知服务、
C#或 Go 代码。这些是未来的开发设想，并非已包含的功能。
网关不会验证用户身份；内部入口并不能取代
应用授权。

## 先决条件

请先完成 [单一 Flask API](../../../../../examples/container-app/simple-flask-api) 示例。
安装当前稳定版 azd (经验证的版本（2026-12-10）：1.40.1)、Azure CLI，
以及已启动守护进程的 Docker。你需要 Azure 订阅、创建资源
和分配角色的权限，以及 Container Apps 区域配额。

```bash
azd version
az version
docker info
azd auth login
az login
```

在两个 CLI 工具中使用同一订阅。以下命令使用 Bash。

## 部署和验证

在仓库根目录中运行：

```bash
cd examples/container-app/microservices
azd env new microservices-demo
azd up
GATEWAY_URL=$(azd env get-value API_GATEWAY_URL)
RG_NAME=$(azd env get-value AZURE_RESOURCE_GROUP)
GATEWAY_NAME=$(azd env get-value API_GATEWAY_NAME)
PRODUCT_NAME=$(azd env get-value PRODUCT_SERVICE_NAME)

curl --fail-with-body "${GATEWAY_URL}/health"
curl --fail-with-body "${GATEWAY_URL}/api/products"
curl --fail-with-body "${GATEWAY_URL}/api/products/1"
curl -i "${GATEWAY_URL}/api/products/999"
```

**成功:** 健康检查返回 200；列表返回 200，包含 **五个** 产品；产品 1 是一台笔记本电脑
价格为 999.99，库存为 50；未知产品返回 404。
响应中包含描述；时间戳会有所不同。

初次配置使用公开的 hello-world 镜像，端口为 80，因此不会尝试
从空仓库拉取不存在的镜像。服务专用的 Bicep 模块
和参数文件会将其替换为构建好的镜像和应用端口，/探测配置则在
`azd deploy`期间生效。主参数会保留已发布的镜像名称，供后续配置使用。

用于集成时，主输入仍为 `environmentName`, `location`,
`apiGatewayImage`，以及 `productServiceImage`。镜像值会绑定到
`SERVICE_API_GATEWAY_IMAGE_NAME` 和 `SERVICE_PRODUCT_SERVICE_IMAGE_NAME`.
服务参数会使用 `AZURE_CONTAINER_ENVIRONMENT_NAME`,
`AZURE_CONTAINER_REGISTRY_NAME`, `APPLICATIONINSIGHTS_NAME`, `API_GATEWAY_NAME`,
`PRODUCT_SERVICE_NAME`，以及 `PRODUCT_SERVICE_HOST` 输出。仓库端点
是 `AZURE_CONTAINER_REGISTRY_ENDPOINT`；公开验证端点
`API_GATEWAY_URL`. `PRODUCT_SERVICE_URL` 是一个内部 HTTPS URL。
没有新增用户提供的凭据或配置参数。

## 服务和网络

| 服务 | 公开的端点 | 默认资源 |
|---|---|---|
| 网关 | GET `/`, `/health`, `/api/products`, `/api/products/:id` | 1 vCPU、2 GiB、2–20 个副本 |
| 产品 | GET `/`, `/health`, `/products`, `/products/<id>` | 0.5 vCPU、1 GiB、1–10 个副本 |

产品入口使用 `external: false` 和 `allowInsecure: false`。Bicep 会将
`PRODUCT_SERVICE_URL=https://<actual-internal-fqdn>` 注入网关。HTTP 会
重定向；HTTPS 与配置的入口相符。短 DNS 名称必须与
**实际的 Container App 名称**, 相匹配，而不是逻辑服务键 `product-service`.
请勿尝试直接从笔记本电脑调用内部 URL。

网关调用产品服务时的超时时间为五秒。缺失的产品 ID
会作为 404 传递；传输故障/以及其他后端故障会返回 503。网关
`/health` 只检查网关本身，不检查后端是否可用。
响应不会公开后端地址或异常详情。格式错误的 JSON
会返回 400，过大的 JSON 请求正文会返回 413，未知路由会返回 JSON 404。

## 文件和配置

```text
azure.yaml
infra/main.bicep
infra/main.parameters.json
infra/abbreviations.json
infra/core/container-apps-environment.bicep
infra/core/monitor.bicep
infra/app/api-gateway.bicep
infra/app/api-gateway.parameters.json
infra/app/product-service.bicep
infra/app/product-service.parameters.json
src/api-gateway/{app.js,app.test.js,telemetry.test.js,package.json,package-lock.json,Dockerfile}
src/product-service/{main.py,requirements.txt,Dockerfile}
```

扩缩、CPU、/内存、端口和探测配置在 `infra/app/*.bicep`中设置。修改这些
文件并运行 `azd up` 以应用基础设施变更并重新部署。本示例没有
`GATEWAY_MAX_REPLICAS` 环境变量参数。

仅针对代码变更：

```bash
azd deploy product-service
azd deploy api-gateway
```

Node 镜像使用 Node 26 LTS；Python 镜像使用 Python 3.15，满足
Microsoft OpenTelemetry 1.6.0 的 `Python >=3.10` 要求。两者均以非 root 用户运行，并绑定到
`0.0.0.0`。入口/探测使用端口 8080 (（网关）) 和 8000 (（产品）)。
私有镜像拉取使用单独的托管身份，并将权限限定到仓库范围， `AcrPull`,
而非仓库管理员密码。仓库管理员帐户已禁用。

运行源代码回归测试时，本地请使用 Python 3.15 和 Node.js 26.12.1 或更高版本的 26.x：

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/product-service/requirements.txt
python -m unittest discover -s src/product-service -p 'test_main.py' -v
cd src/api-gateway
npm ci
npm test
```

预期结果：六项产品测试和八项 Node 测试均通过。网关测试
会测试本地测试后端，包括超时、断连、后端 500、
404、无效 ID、格式错误的 JSON 和过大的输入。测试不需要 Azure
凭据。启用遥测的回归测试还会在全新
进程中测试真实 SDK，并在本地捕获跨度，而不将其发送到 Azure。
请参阅 [版本和 HTTP 测试指南](../README.md#versions-and-local-regression-checks)
，了解确切的稳定版本、官方来源，以及可选的软件包镜像构建参数。

## 使用 Docker 进行本地开发

在此示例目录中运行。请使用用户定义的网络， **不要 `localhost`
从一个容器访问另一个容器**:

```bash
docker network create azd-microservices-demo
docker build -t local-product ./src/product-service
docker build -t local-gateway ./src/api-gateway
docker run -d --name azd-product --network azd-microservices-demo \
  -p 127.0.0.1:8001:8000 local-product
docker run -d --name azd-gateway --network azd-microservices-demo \
  -p 127.0.0.1:8080:8080 -e PRODUCT_SERVICE_URL=http://azd-product:8000 local-gateway
curl --fail-with-body http://localhost:8080/api/products
```

预期结果：五个产品。HTTP 仅用于此本地 Docker 网络。

```bash
docker stop azd-product azd-gateway
docker rm azd-product azd-gateway
docker network rm azd-microservices-demo
```

## 监控

```bash
az containerapp logs show --name "$GATEWAY_NAME" --resource-group "$RG_NAME" --follow
# In a separate terminal:
az containerapp logs show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" --tail 100
```

`azd monitor --logs` 会打开门户视图；不会持续输出终端日志。
Node SDK 必须在 **加载 Express 和 Axios 之前启动**. Application
Insights 3.17.1 支持经过测试的 Node.js 26.15.0 运行时 (其 Node 26 引擎
范围为 `^26.12.1`)。npm overrides 有意将其导出器固定在
`1.0.0-beta.47`，以匹配 Azure Monitor 1.21.0 的依赖项；并将 OpenTelemetry API 固定
为 `1.9.1`，处于 SDK 2.x 的对等依赖范围内。导出器 `beta.48` 会引入 SDK 3.x
依赖项；允许此依赖关系图中同时存在两代 API，会导致注册
错误和无操作的 tracer provider。在
启用遥测的回归测试通过之前，请保持这些兼容性限制。
HTTP instrumentation override 将 `@opentelemetry/instrumentation-http` 固定
`0.222.0` 为 [，以修复 CVE-2026-128080](https://github.com/advisories/GHSA-3v2p-hm54-8qcq).
此版本会从传入请求的跨度中清除已知的敏感查询参数，例如已签名 URL
凭据。遥测回归测试会检查此清除操作，
同时确保非敏感查询参数仍然保留。

Node SDK 会收集网关请求/依赖项。Python 使用受支持的
`microsoft-opentelemetry` 发行版，而非已停用的 OpenCensus。在创建 Flask 之前，
`use_microsoft_opentelemetry(enable_azure_monitor=True, logger_name=__name__)`
会配置 Flask 请求自动检测、受支持的依赖项
检测和应用程序日志。调用该函数后再导入 `Flask` **，** 因为该
instrumentor 会替换 `flask.Flask`；因此若提前导入， `from flask import Flask`
即使日志记录和 HTTP 依赖项正常工作，仍会保留未检测的类。
该发行版会从环境中读取
`APPLICATIONINSIGHTS_CONNECTION_STRING` ，Bicep 会将其作为
Container Apps 密钥注入。若该值缺失，则不会启动遥测导出器，
因此本地测试可离线运行。Node 和 Python 检测应
传播标准跟踪上下文；仍需通过部署验证 Azure 数据引入和跨服务关联。
。

传入的 HTTP SERVER 跨度应填入 `requests`；传出的 HTTP CLIENT
跨度应填入 `dependencies`。Python `logger.info` 消息会填入 `traces`,
而非 `requests`，即使消息文本中写着“Request”也是如此。网关 `console.log`
消息仍会作为 stdout 日志输出；未启用控制台遥测。采样和
数据引入延迟意味着这些表的行数不一定相同。
未设置运行时 `OTEL_SERVICE_NAME` 时，会产生类似
`unknown_service:python3.15`的备用角色；这本身并不表示请求跟踪已损坏。
目前 Bicep 不会注入该运行时变量，azd env 也不会映射该变量。

在 Application Insights Logs 中生成请求并检查：

```kusto
requests
| where timestamp > ago(1h)
| where name contains "products"
| summarize RequestCount=count(), AvgDuration=avg(duration) by bin(timestamp, 5m)
```

查看 Python 应用程序消息：

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products"
| project timestamp, message, severityLevel
```

请考虑数据引入延迟和采样；不要期待精确的请求数量或
有保证的延迟。未配置自定义警报或仪表板。

## 实用练习

### 练习 1：修改目录

**起点:** `src/product-service/main.py`.
**目标:** 验证服务的独立部署。
将固定 `products` 列表中 Laptop 的库存从 50 改为 49，运行
`azd deploy product-service`，然后请求 `${GATEWAY_URL}/api/products/1`.

**成功标准 / 结果为 HTTP 200，且包含:** 。将库存恢复为 50 并重新部署。 `"stock":49`常见问题
**修改了网关，而不是拥有目录数据的服务。:** 这会更改源数据，而不是持久化库存数据库。
。

### 练习 2：验证副本配置

**起点:** `infra/app/product-service.bicep`.
**目标:** 观察基础设施变更，而非猜测自动扩缩行为。
将 `minReplicas: 1` 改为 `minReplicas: 2`，运行 `azd up`，然后：

```bash
az containerapp show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" \
  --query properties.template.scale -o json
```

**成功标准:** 配置的最小值为 2，最大值仍为 10。
将最小值恢复为 1 并运行 `azd up`.
**常见问题:** `azd deploy` 单独运行
不会应用到其他共享 `maxReplicas` 基础设施的变更。请勿将
设为零来模拟故障。这验证的是配置，不是负载测试或对副本数量即时变化的保证。

### 练习 3：在本地测试服务不可用时的处理

**起点:** 上文的两个本地 Docker 容器都正在运行。
**目标:** 区分后端故障和缺失的产品。
只停止产品容器：

```bash
docker stop azd-product
curl -i http://localhost:8080/api/products
docker start azd-product
curl --fail-with-body http://localhost:8080/api/products
```

**成功标准:** 停止期间，网关返回 503，并包含
`"error":"Product service unavailable"`；重启后，列表返回 200。
如有需要，请在短暂的启动延迟后重试。
**常见问题:** 停止网关会测试另一种故障； (不会收到 HTTP 响应).

## 成本和生产环境差距

默认的最小副本数会让计算资源持续运行。仓库和监控也会产生
费用。没有经过验证的固定 $50/月度总费用：请估算所在区域的 CPU/、内存、
副本小时数、请求数、仓库和日志保留费用，使用
[Azure 定价计算器](https://azure.microsoft.com/pricing/calculator/).
。请及时删除学习资源。

生产环境还需实现身份验证、/授权、限定范围的托管身份、
持久化数据、输入/和响应验证、可观测性验证、
负载/与故障测试、CI/和 CD、警报及恢复流程。添加订单
服务、队列或数据库属于单独的实现任务，并非已完成的
练习，也不是此处已有的功能。

## 故障排除和清理

- **初次配置时找不到镜像:** 引导阶段应使用公开镜像；
  请检查主镜像参数的默认值和部署模块映射。
- **产品请求返回 503:** 请检查产品日志、镜像修订版本和注入的内部 HTTPS URL。
- **意外的 404 路径:** 产品 API 为只读；请检查路由，而非不存在的 CRUD 处理程序。
- **没有遥测数据:** 检查运行时连接字符串，但不要将其公开；并
  等待数据引入。确认连接字符串环境变量在启动前
  已存在；本地运行会有意禁用遥测。
  保持 SDK 在框架导入之前启动，并使用已提交的锁定文件安装
  ， `npm ci`；混用不同代的 OpenTelemetry API 可能会悄然禁用
  Node provider。仅记录跟踪信息并不能证明 Flask 请求检测正常。

在此示例目录中运行：

```bash
azd down
```

检查删除提示，并确认专用资源组已移除。

[上一页：Flask API](../../../../../examples/container-app/simple-flask-api) · [下一页：数据库应用](../../../../../examples/database-app) ·
[AI 开发](../../../docs/chapter-02-ai-development/README.md) ·
[课程主页](../../../README.md) · [报告问题](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->