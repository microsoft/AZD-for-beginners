# 双服务微服务 — Azure Container Apps

**级别:** 中级 · **时长:** 包括设置在内需 45–60 分钟

此学习示例实现了一个 **Node.js API Gateway** 和一个 **只读的 Python
Product Service**. 包含源代码、Dockerfile、Bicep 和 azd 配置。
这不是经过生产环境加固的系统。

## 你将学到

- 独立部署两个服务。
- 通过 HTTPS 使用内部后端 FQDN。
- 验证成功、未找到和服务不可用时的响应。
- 了解遥测和独立扩缩容边界。

```mermaid
flowchart LR
    Client -->|HTTPS| Gateway[Public Node.js gateway — port 8080]
    Gateway -->|HTTPS internal FQDN| Product[Internal Python product API — port 8000]
    Gateway -. request/dependency telemetry .-> Insights[Application Insights]
    Product -. application log traces .-> Insights
```

产品目录包含内存中的五个固定产品。这里 **没有 POST、
PUT 或 DELETE 处理程序**, 数据库、Service Bus、订单/用户/通知服务，
C#或 Go 代码。这些是未来的开发构想，并非已包含的功能。
网关不会对用户进行身份验证；内部入口不能替代
应用程序授权。

## 先决条件

请先完成 [单体 Flask API](../../../../../examples/container-app/simple-flask-api) 示例。
安装当前稳定版 azd (审核时发布的版本：1.37.2)、Azure CLI，
以及已启动守护进程的 Docker。你需要 Azure 订阅、资源
创建权限和 Container Apps 区域配额。

```bash
azd version
az version
docker info
azd auth login
az login
```

两个 CLI 工具都使用同一个订阅。以下命令使用 Bash。

## 部署并验证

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

**成功:** 健康检查返回 200；列表返回 200，包含 <strong>五个</strong> 产品；产品 1 是一台笔记本电脑
价格为 999.99，库存为 50；未知产品返回 404。
响应中包含描述；时间戳会有所不同。

初次预配使用端口 80 上的公共 hello-world 镜像，因此不会尝试
从空镜像仓库拉取不存在的镜像。服务专用的 Bicep 模块
和参数文件会用已构建的镜像及应用端口替换它们/以及探针
`azd deploy`。主参数会保留已发布的镜像名称，以供之后预配使用。

## 服务和网络

| 服务 | 公开的端点 | 默认资源 |
|---|---|---|
| 网关 | GET `/`, `/health`, `/api/products`, `/api/products/:id` | 1 个 vCPU、2 GiB、2–20 个副本 |
| 产品 | GET `/`, `/health`, `/products`, `/products/<id>` | 0.5 个 vCPU、1 GiB、1–10 个副本 |

产品入口使用 `external: false` 和 `allowInsecure: false`。Bicep 会将
`PRODUCT_SERVICE_URL=https://<actual-internal-fqdn>` 注入网关。HTTP 会
重定向；HTTPS 与配置的入口相匹配。短 DNS 名称必须与
**实际 Container App 名称**, 相匹配，而不是逻辑服务键 `product-service`.
不要尝试从笔记本电脑直接调用内部 URL。

网关对产品调用设置了五秒超时。缺失的产品 ID
会作为 404 传递；传输故障/以及其他后端故障会返回 503。网关
`/health` 只检查网关，不检查后端是否可用。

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
src/api-gateway/{app.js,package.json,Dockerfile}
src/product-service/{main.py,requirements.txt,Dockerfile}
```

扩缩容、CPU/内存、端口和探针都在 `infra/app/*.bicep`中设置。修改这些
文件并运行 `azd up` 以应用基础设施变更并重新部署。本示例没有
`GATEWAY_MAX_REPLICAS` 环境变量参数。

仅更改代码时：

```bash
azd deploy product-service
azd deploy api-gateway
```

Node 镜像使用 Node 22；Python 镜像使用 Python 3.11。两者都绑定到
`0.0.0.0`。入口/探针使用端口 8080 (（网关）) 和 8000 (（产品）)。

## 使用 Docker 进行本地开发

从此示例目录运行。使用用户定义的网络， **而不是 `localhost`
从一个容器访问另一个容器**:

```bash
docker network create azd-microservices-demo
docker build -t local-product ./src/product-service
docker build -t local-gateway ./src/api-gateway
docker run -d --name azd-product --network azd-microservices-demo local-product
docker run -d --name azd-gateway --network azd-microservices-demo \
  -p 8080:8080 -e PRODUCT_SERVICE_URL=http://azd-product:8000 local-gateway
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

`azd monitor --logs` 会打开门户视图；不会流式传输终端日志。
Node SDK 会收集网关请求/及依赖项。Python 的 `AzureLogHandler`
会导出 <strong>日志跟踪</strong>, 但不会自动收集 Flask 请求、SQL 依赖项或完整的
分布式跟踪。OpenCensus 是旧版 SDK；扩展此示例时，建议使用 Azure Monitor OpenTelemetry
。

在 Application Insights 日志中生成请求并检查：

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

请考虑数据摄取延迟和采样；不要期待精确的请求计数或
有保证的延迟。未配置自定义警报或仪表板。

## 实践练习

### 练习 1：修改目录

**起点:** `src/product-service/main.py`.
**目标:** 验证服务可独立部署。
将固定 `products` 列表中笔记本电脑的库存从 50 改为 49，运行
`azd deploy product-service`，然后请求 `${GATEWAY_URL}/api/products/1`.

**成功标准 / 解决方案:** HTTP 200，且 `"stock":49`。恢复为 50 并重新部署。
**常见问题:** 修改了网关，而不是拥有目录的服务。
这会更改源数据，而不是持久化的库存数据库。

### 练习 2：验证副本配置

**起点:** `infra/app/product-service.bicep`.
**目标:** 在不猜测自动扩缩容行为的情况下观察基础设施变更。
将 `minReplicas: 1` 改为 `minReplicas: 2`，运行 `azd up`，然后：

```bash
az containerapp show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" \
  --query properties.template.scale -o json
```

**成功标准:** 配置的最小值为 2，最大值仍为 10。
将最小值恢复为 1 并运行 `azd up`.
**常见问题:** `azd deploy` 单独运行并不会将变更应用到其他共享
基础设施。不要将 `maxReplicas` 设为 0 来模拟故障。
这只能验证配置，不能验证负载测试，也不能保证副本数会立即变化。

### 练习 3：在本地测试服务不可用时的处理

**起点:** 上文提到的两个本地 Docker 容器都在运行。
**目标:** 区分后端故障与产品未找到。
只停止产品容器：

```bash
docker stop azd-product
curl -i http://localhost:8080/api/products
docker start azd-product
curl --fail-with-body http://localhost:8080/api/products
```

**成功标准:** 停止期间，网关返回 503，并带有
`"error":"Product service unavailable"`；重启后，列表返回 200。
如有需要，在短暂启动延迟后重试。
**常见问题:** 停止网关测试的是另一种故障 (（无 HTTP 响应）。).

## 成本和生产环境差距

默认的最小副本数会让计算资源持续运行。镜像仓库和监控也会产生
费用。无法给出经验证的固定 $50/每月总费用：请估算相应区域的 CPU/、内存、
副本运行时长、请求、镜像仓库和日志保留费用，请使用
[Azure 定价计算器](https://azure.microsoft.com/pricing/calculator/).
。请及时删除学习资源。

生产环境还需要实现身份验证/、范围受限的托管标识、
持久化数据、输入/和响应验证，以及受支持的可观测性监控工具，
负载/和故障测试、CI/／CD、警报和恢复流程。添加订单
服务、队列或数据库属于单独的实现任务，并非已完成的
练习，也不是此处已有的功能。

## 故障排查和清理

- **首次预配时找不到镜像:** 引导部署应使用公共镜像；
  请检查主镜像参数默认值和部署模块映射。
- **产品返回 503:** 检查产品日志、镜像修订版本以及注入的内部 HTTPS URL。
- **出现意外的 404 路径:** 产品 API 为只读；请检查路由，而不是不存在的 CRUD 处理程序。
- **没有遥测数据:** 在不暴露连接字符串的前提下检查运行时连接字符串，并
  留出数据摄取延迟。Python 的请求表不会由其日志处理程序填充。

从此示例目录运行：

```bash
azd down
```

查看删除提示，并确认专用资源组已被删除。

[上一节：Flask API](../../../../../examples/container-app/simple-flask-api) · [下一节：数据库应用](../../../../../examples/database-app) ·
[AI 开发](../../../docs/chapter-02-ai-development/README.md) ·
[课程主页](../../../README.md) · [报告问题](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->