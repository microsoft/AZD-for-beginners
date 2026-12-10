# App Service 上的 Flask 和 Azure SQL

**难度:** 中级 · **时间:** 包含先决条件共 30–60 分钟

此示例将 Python Flask 读取 API 部署到 **Linux App Service** 和 Basic
Azure SQL 数据库。包含源代码、Bicep 和 azd 配置。这是一个
学习应用程序，而非可用于生产环境的数据库架构。

## 你将学到

- 使用 Bicep 预配 App Service、SQL 和监视资源。
- 配置加密的 SQL 连接，而不提交凭据。
- 在启动 Gunicorn 工作进程之前初始化架构。
- 验证已填充的数据、未找到响应和数据库运行状况。

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service — Flask]
    Web -->|ODBC + encrypted SQL connection| SQL[Azure SQL — products table]
    Web -. application log traces .-> AI[Application Insights]
```

资源：专用资源组、B1 Linux App Service 计划、Python 3.11 Web
应用、SQL 服务器和 Basic 2 GB 数据库、Application Insights 以及 Log Analytics。
Web App 使用 **源代码/ZIP 部署和 Oryx 依赖项安装**;
`azd deploy` 不会构建或部署可选的 Dockerfile。

## 先决条件

- 当前稳定版 [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
  (审核时发布的版本：1.37.2).
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) 用于验证。
- Azure 订阅、创建所列资源的权限以及区域配额。
- Python **3.11** 用于本地开发；已提交的 `pyodbc==5.0.1` 可能需要
  在较新的 Python 版本上使用本机生成工具。
- Microsoft ODBC Driver 18 (或 17) 用于本地计算机上的 SQL Server。 `pip install
  pyodbc` 不会安装系统驱动程序。请参阅
  [ODBC 安装](https://learn.microsoft.com/sql/connect/odbc/download-odbc-driver-for-sql-server).
- 仅当要在本地测试可选容器时才需要 Docker。

```bash
azd version
az version
azd auth login
az login
```

在两种工具中使用同一订阅。以下命令使用 Bash。

## 部署

在存储库根目录中：

```bash
cd examples/database-app
azd env new sql-demo
azd provision
azd deploy
WEB_URL=$(azd env get-value WEB_APP_URI)
WEB_NAME=$(azd env get-value WEB_APP_NAME)
RG_NAME=$(azd env get-value AZURE_RESOURCE_GROUP)
```

选择受支持的区域。 `sqlAdminLogin` 默认为 `sqladmin`；必需的
`sqlAdminPassword` 是一个安全参数。出现提示时，请提供强密码。
不要将部署凭据放入 Git 或问题报告中。当前连接
字符串插值要求密码不含连接字符串分隔符，例如
这样的字符 `;`；使用此类值之前，请调整转义方式。

Bicep 设置了一个启动命令，用于运行 `init_database()` <strong>然后</strong> Gunicorn
工作进程才会启动。这是必要的，因为导入 `app:app` 不会执行
Python 的 `if __name__ == '__main__'` 代码块。在全新的数据库上，初始化过程
会创建 `products` 并插入五行数据。这是用于教学的简单种子数据，不是
并发迁移框架；横向扩展实例前，请使用适当的迁移工具。

如果连接
字符串未明确指定驱动程序，应用会先选择已安装的 Microsoft ODBC Driver 18，然后选择 17。如果两者都不存在，启动将失败并显示
可操作的安装错误。请在所选的
App Service 运行时中验证驱动程序是否可用，而不要想当然。

## 验证

```bash
curl --fail-with-body "${WEB_URL}/"
curl --fail-with-body "${WEB_URL}/health"
curl --fail-with-body "${WEB_URL}/products"
curl --fail-with-body "${WEB_URL}/products/1"
curl -i "${WEB_URL}/products/999"
```

预期结果：

- `/` 返回端点信息。
- `/health` 返回 200，并包含 `{"status":"healthy","database":"connected"}`.
- `/products` 在全新数据库上返回五种已填充的产品。
- `/products/1` 返回价格为 1299.99 的 Laptop。
- 不存在的产品返回 404，并包含 `{"error":"Product not found"}`.

该 API 仅支持读取。没有 POST/PUT/DELETE 路由或浏览器界面。
数据库连接失败时， `/health`会返回 503；这不代表成功。

## 文件和配置

```text
azure.yaml                         # Python App Service source deployment
infra/main.bicep
infra/main.parameters.json
infra/abbreviations.json
infra/resources/sql-server.bicep
infra/resources/sql-database.bicep
infra/resources/app-service-plan.bicep
infra/resources/web-app.bicep       # Settings + initialization/startup command
infra/resources/app-insights.bicep
src/web/app.py
src/web/requirements.txt
src/web/Dockerfile                 # Optional local container, not the azd target
.env.sample
```

`SQL_CONNECTION_STRING` 作为安全的 Bicep 参数传递给 Web App 模块
并存储在 App Service 设置中，而不是部署输出中。
`APPLICATIONINSIGHTS_CONNECTION_STRING` 配置日志导出。
`SCM_DO_BUILD_DURING_DEPLOYMENT=true` 启用服务器端依赖项安装。
设置任意 `azd env` 值不会自动更改应用设置。

SQL 防火墙的 `0.0.0.0` 规则允许来自 **Azure 服务的连接，
包括其他客户的订阅**, 但仍需通过 SQL 身份验证。它
并未限制为仅允许此应用或订阅访问。SQL 公共网络访问已启用。
投入生产前，请使用范围受限的网络和非管理员应用标识。

## 本地开发

使用 Python 3.11 和已安装的 Microsoft SQL ODBC 驱动程序：

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/web/requirements.txt
export SQL_CONNECTION_STRING='Server=tcp:YOUR_SERVER.database.windows.net,1433;Database=YOUR_DATABASE;UID=YOUR_USER;PWD=YOUR_PASSWORD;Encrypt=yes;TrustServerCertificate=no;Connection Timeout=30;'
python src/web/app.py
```

安全地替换占位符。复制的 `.env` 文件 <strong>不会由此应用自动加载</strong>
请改为在当前 shell 中导出变量。
要从笔记本电脑连接 Azure SQL，请仅临时允许你自己的公网 IP：

```bash
SQL_SERVER=$(azd env get-value SQL_SERVER_NAME)
MY_IP=YOUR_PUBLIC_IP
az sql server firewall-rule create -g "$RG_NAME" -s "$SQL_SERVER" \
  -n AllowMyLearningIP --start-ip-address "$MY_IP" --end-ip-address "$MY_IP"
```

测试后删除该规则：

```bash
az sql server firewall-rule delete -g "$RG_NAME" -s "$SQL_SERVER" -n AllowMyLearningIP
```

在此示例目录中进行可选的容器测试：

```bash
docker build -t sql-flask:local src/web
docker run --rm -p 8000:8000 -e SQL_CONNECTION_STRING sql-flask:local
```

此映像使用与其 Bookworm 基础映像匹配的 Debian 12 软件包存储库安装 Driver 18，然后初始化一次数据库，最后启动 Gunicorn。
此映像使用与其 Bookworm 基础映像匹配的 Debian 12 软件包存储库安装 Driver 18，然后初始化一次数据库，最后启动 Gunicorn。

## 监视和故障排除

启用/在诊断启动问题时，跟踪 App Service 文件系统应用程序日志：

```bash
az webapp log config --name "$WEB_NAME" --resource-group "$RG_NAME" \
  --application-logging filesystem --level information
az webapp log tail --name "$WEB_NAME" --resource-group "$RG_NAME"
```

此代码通过旧版 OpenCensus 处理程序导出应用程序 <strong>日志跟踪</strong> 。
它不会配置自动 Flask 请求/依赖项跟踪、实时指标、
SQL 审核、诊断设置或警报。这些需要单独配置。
对于新的检测，建议使用 Azure Monitor OpenTelemetry。

在 Application Insights 日志中，在发出 API 请求后：

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products" or message contains "Health check"
| project timestamp, message, severityLevel
```

请留出数据引入延迟时间。对于仅记录日志的检测，Request 表或实时指标活动
不作为完成标准。

- **缺少驱动程序:** 检查运行时中的 `pyodbc.drivers()` 并安装受支持的
  Microsoft ODBC 驱动程序。仅安装 Python 包是不够的。
- **连接失败:** 检查 SQL 设置、凭据、防火墙和所选
  订阅。不要通过禁用加密来绕过错误。
- **缺少 products 表:** 确认已部署 Bicep 启动命令；
  单独启动 `gunicorn app:app` 会跳过初始化。
- **包生成失败:** 请使用 Python 3.11，或提供本机生成所需的先决条件。
- **零价格数据:** 零是有效的十进制价格；序列化时必须表示为 0.0，
  而不是 `null`.

## 实践练习

### 练习 1：验证缺少产品时的行为

**起点:** 已部署的 API 和 `WEB_URL` 上述内容。
**目标:** 区分缺少数据行和数据库故障。
使用上述命令请求 `/health` 和 `/products/999` 。
**成功标准 / 结果为:** 运行状况检查返回 200，不存在的产品返回 404 (而不是 500 或 503).
**常见问题:** 误以为未找到响应就能证明 SQL 连接已损坏。

### 练习 2：更改一条种子数据

**起点:** Azure SQL 查询编辑器，已连接到示例数据库。
**目标:** 显示 API 数据存储在 SQL 中，而不是进程内存中。

```sql
UPDATE products SET price = 0 WHERE id = 1;
SELECT id, name, price FROM products WHERE id = 1;
```

请求 `${WEB_URL}/products/1`. **成功标准:** 价格为 `0.0`，而不是 `null`.
还原该值：

```sql
UPDATE products SET price = 1299.99 WHERE id = 1;
```

**常见问题:** 编辑 Python 种子列表不会更新 SQL 中已有的行。
不要对生产数据库运行架构/数据练习。

### 练习 3：添加一个只读计数端点

**起点:** `src/web/app.py`.
**目标:** 使用不带参数的聚合查询扩展 API。
在 `if __name__ == '__main__':` 代码块之前添加以下内容：

```python
@app.route('/product-count')
def product_count():
    from contextlib import closing
    with closing(get_db_connection()) as conn, closing(conn.cursor()) as cursor:
        cursor.execute("SELECT COUNT(*) FROM products")
        return jsonify({'count': cursor.fetchone()[0]})
```

运行 `azd deploy web`，然后请求 `${WEB_URL}/product-count`.
**成功标准:** 返回 200，且包含 `{"count":5}` 在未更改的种子数据库上。
**常见问题:** 更改路由后忘记重新部署。
生产环境中还应添加错误处理和/测试；这个简短练习侧重于查询。

## 成本、生产环境差距和清理

B1 App Service 和 Basic 数据库在预配期间会持续计费。停止
Web App 并 <strong>不</strong> 会停止 App Service 计划的计费。日志和存储也可能产生费用。
请使用 [Azure 定价计算器](https://azure.microsoft.com/pricing/calculator/)
查看当前区域定价。切换到 F1 还需要禁用 `alwaysOn`;
它并非可以直接替换的一行配置。SQL 无服务器也不会自动免费。

生产环境还需完成的工作包括使用最低权限应用标识 (而非 SQL 管理员),
身份验证和授权、专用网络、安全的迁移、连接/池
生命周期审查、遥测、审核、警报、测试和恢复流程。/Redis 缓存和额外数据表是开发想法，并非已实现的练习。
Redis 缓存和额外数据表是开发想法，并非已实现的练习。

在此示例目录中：

```bash
azd down
```

检查删除提示，并确认专用资源组已被删除。
不要删除包含无关数据的资源组。

[容器示例](../../../../examples/container-app) ·
[AI 开发](../../docs/chapter-02-ai-development/README.md) ·
[课程主页](../../README.md) · [报告问题](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->