# Flask 和 Azure SQL（App Service）

**级别:** 中级 · **时长:** 完成先决条件后需 30–60 分钟

使用 Azure Developer CLI 部署只读 Flask API (`azd`)。此示例使用
Microsoft Entra 令牌，而非 SQL 密码。托管标识是分配给应用程序的 Azure
标识；Azure 会提供其凭据。

相同的 **Dockerfile 可在本地和 Linux App Service 中运行**. 与源代码/ZIP
部署不同，此方法会安装实际的 Microsoft SQL ODBC 系统驱动程序以及
Python 包。无需密码、API 密钥或注册表管理员凭据。
。

## 你将学到什么

你将预配基础设施，以部署管理员身份初始化数据库，然后以单独的只读
标识运行 API。

你还将了解如何区分产品不存在 (404) 和数据库中断： (就绪情况终结点上的
503)，并在没有 Azure 订阅的情况下运行本地测试。

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service container — Flask]
    Web -->|Entra managed identity + encrypted ODBC| SQL[Azure SQL — products]
    Bootstrap[Deployer's CLI identity — bootstrap only] --> SQL
    ACR[Container Registry] -->|Managed identity pull| Web
    Web -. OpenTelemetry requests and application logs .-> AI[Application Insights]
```

资源：专用资源组、B1 Linux App Service 计划、容器 Web 应用、
Basic Azure Container Registry、用户分配的托管标识、仅限 Entra 的 SQL
服务器、Basic 2-GB SQL 数据库、Application Insights 和 Log Analytics。

## 先决条件

部署时，请安装以下工具。Docker 必须运行 Linux 容器。
主机上的 Python 仅运行标准库部署挂钩；无需安装
Flask、pyodbc 或本地 ODBC 驱动程序。

请使用 **相同的 Azure 帐户、租户和订阅** 来运行 `az` 以及 `azd`.
默认模板要求由人工部署用户执行，而不是 CI 服务主体。

• **Azure Developer CLI:** 稳定版 `azd` **1.40.1 或更高版本**, 并支持 App Service 容器部署。
• **Azure CLI:** 使用可成为 SQL Entra 管理员的标识登录。
• **Docker:** 构建并运行 Linux `amd64` 容器，包括在 ARM 开发机器上。
• **Python:** 主机上用于运行挂钩的 Python 3.10+；应用映像使用 **3.15.3**, 截至 2026-12-10 验证的最新稳定版本。
• **PowerShell 7:** Windows azd 挂钩所需。POSIX 挂钩使用 `sh` 和 `python3`.
• **Azure 权限:** 创建资源以及 `Microsoft.Authorization/roleAssignments/write`，例如在部署范围内具有 Contributor 和 Role Based Access Control Administrator 角色。预配会向应用分配范围限定为 ACR 的 AcrPull，并向部署者分配 AcrPush。
• **网络:** 了解你机器的公共出站 IPv4 地址。VPN 或企业代理可能会改变 SQL 看到的地址。

```powershell
azd version
az version
docker version
azd auth login
az login
```

Python 依赖项固定为截至 2026-12-10 检查过的稳定版本：
Flask 3.1.3、pyodbc 5.5.0、Gunicorn 27.0.1、azure-identity 1.27.1 和
microsoft-opentelemetry 1.6.0。映像使用 Debian 13 (Trixie)，该版本受
Microsoft ODBC Driver 18 支持，并从 `msodbcsql18` Microsoft 的 Debian 13 存储库安装当前
软件包。构建时会接受该驱动程序的 EULA。
Docker 构建默认使用公共 PyPI 索引； `PYTHON_PACKAGE_INDEX` 是一个
可选构建参数，用于指定组织信任的 HTTPS 软件包镜像。
切勿将镜像凭据放入构建参数中。

## 部署并初始化

以下命令在存储库根目录中使用 PowerShell。请私下提供你自己的
公共 IPv4 地址；不要将帐户信息或令牌粘贴到
Git、问题跟踪系统或日志中。 `azd` 会将环境值存储在被忽略的 `.azure`
目录中。

预配会更改 Azure 资源并创建文档中所述的角色分配。
运行前请检查模板和成本影响。

```powershell
Set-Location examples\database-app
azd env new sql-demo
azd env set SQL_CLIENT_IP (Read-Host "Your public outbound IPv4 address")
azd provision
azd deploy
$WebUrl = azd env get-value WEB_APP_URI
```

出现提示时选择受支持的区域。 `AZURE_PRINCIPAL_ID`由 azd 提供的
将成为 SQL Entra 管理员。SQL 密码身份验证已禁用。
预配会留下待处理的容器映像引用；只有在
完成构建、推送并选择映像后，网站才会开始提供应用程序服务。 `azd deploy` 才会完成构建、推送并选择映像。

此 `postprovision` 挂钩：

1. 构建带有唯一标记的应用程序映像本地副本。
2. 使用已预配的订阅，从你的 Azure CLI 会话获取 SQL 范围的访问令牌。
   。
3. 将该令牌通过 <strong>标准输入</strong>, 传递给短期运行的容器，而不是作为命令参数、
   环境文件、映像层或部署输出传递。
4. 创建 `dbo.products` 并仅在表为空时播种五行数据。
5. 为应用的托管标识创建包含数据库用户，并授予
   **仅对 `dbo.products` 的**. SELECT 权限。基于 SID 的显式创建避免要求 SQL 服务器标识具有
   目录读取权限。对于 `TYPE = E`
   托管标识，此 SID 编码的是该标识的 **客户端 ID**, ，而非其
   对象/主体 ID。挂钩读取 `WEB_IDENTITY_CLIENT_ID`；应用通过
   选择相同的标识 `AZURE_CLIENT_ID`。主体 ID 对于
   Azure 角色分配仍然正确，但不得用于此 SQL SID。
6. 以原子方式提交，或者在失败时回滚，然后移除其容器和带有唯一标记的映像。事务应用锁会串行处理引导运行。
   。
   事务所有权由 ODBC (`autocommit=False` 和
   `commit()`/`rollback()`)保持；不会额外添加显式 SQL `BEGIN TRANSACTION` 。
   只有在提交和关闭连接都完成后才会记录成功。

应用不会在启动时初始化架构或播种数据，也没有 DDL/写入
权限。Gunicorn 仅提供请求服务。引导过程会短暂重试，等待 SQL 就绪。如果
失败，请检查 CLI 标识、SQL Entra 管理员和防火墙地址，然后重试：
：

```powershell
azd hooks run postprovision
azd deploy
```

删除/或替换应用程序标识不会自动重新映射现有
SQL 用户：引导会失败，以便管理员先检查该用户。
从此示例的旧密码版本迁移时，应使用
**新的 azd 环境**; 将现有服务器的身份验证和用户转换
属于单独的管理迁移。

## 验证已部署的 API

部署后，请调用以下终结点。此 API 没有浏览器界面或写入
路由。空表是有效状态；对于未经修改的数据库，你应看到五个
产品。

`/health` 会检查应用能否查询 **实际的 products 表**, ，而不只是
建立连接。因此，它还可以检测架构缺失和 SELECT 权限缺失，以及连接故障。
。

```powershell
curl.exe --fail-with-body "$WebUrl/"
curl.exe --fail-with-body "$WebUrl/health"
curl.exe --fail-with-body "$WebUrl/products"
curl.exe --fail-with-body "$WebUrl/products/1"
curl.exe -i "$WebUrl/products/999"
```

预期结果：主页返回 200；运行状况返回 200，且带有 `status: healthy`；五个产品；Laptop 价格为
1299.99；不存在的 ID 返回 404。数据库故障会导致运行状况返回 503、查询返回 500，
并显示不会回显连接/帐户详细信息的通用错误。

## 无需 Azure 的本地验证

这些命令会构建实际的运行时，并运行标准库单元测试。
测试会模拟 SQL 连接和凭据， <strong>而不是</strong> Flask 路由或响应
序列化。无需 Azure 登录、SQL 服务、机密或遥测目标。
。

下面的 HTTP 测试夹具明确使用 **模拟 SQL**: ，用于验证 Gunicorn 和
HTTP 协定，而非 Azure SQL 身份验证或 SQL 语法。测试文件不会包含在应用映像中。
。

```powershell
docker build --platform linux/amd64 -t database-app:local .\src\web
$Sample = (Get-Location).Path
docker run --rm --platform linux/amd64 --mount "type=bind,source=$Sample,target=/sample,readonly" `
  database-app:local python -m unittest discover -s /sample/tests -v
```

如需进行实时本地 HTTP 冒烟测试，请选择唯一的容器名称和未使用的端口：

```powershell
$Name = "database-app-mock-$([guid]::NewGuid().ToString('N').Substring(0,12))"
docker run -d --platform linux/amd64 --name $Name -p 127.0.0.1:18080:8000 `
  --mount "type=bind,source=$Sample\tests,target=/tests,readonly" `
  database-app:local gunicorn --bind 0.0.0.0:8000 --pythonpath /app `
  --chdir /tests mock_wsgi:application
try {
    curl.exe --fail-with-body http://127.0.0.1:18080/health
    curl.exe --fail-with-body http://127.0.0.1:18080/products
} finally {
    docker rm -f $Name
}
```

等待片刻，让 Gunicorn 启动后再发送请求。要检查故障，请正常运行映像，
并且 **不提供 SQL 设置**: `/` 仍返回 200，而 `/health`
会返回 503。我们特意没有提供可在运行时启用虚假数据库的开关。

无需预配即可编译基础设施：

```powershell
az bicep build --file .\infra\main.bicep --stdout | Out-Null
```

## 使用真实 SQL 进行本地开发

进行原生开发时，请使用已安装的 Python 3.15 和 Microsoft ODBC Driver 18。
如果未设置 `AZURE_CLIENT_ID` ，应用会使用你的 Azure CLI 标识。Azure 会在已部署的容器中将该变量设置为已分配的托管标识。
。

以已预配的 SQL Entra 管理员身份登录，或者请管理员创建具有适当数据库权限的独立开发人员用户。确保
开发人员防火墙规则与当前出站地址相匹配。
。

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --index-url https://pypi.org/simple -r .\src\web\requirements.txt
$env:SQL_SERVER = azd env get-value SQL_SERVER
$env:SQL_DATABASE = azd env get-value SQL_DATABASE
Remove-Item Env:AZURE_CLIENT_ID -ErrorAction SilentlyContinue
python .\src\web\app.py
```

`.env.sample` 是一个参考文件， <strong>不会自动加载</strong>. 应用会构建一个
加密连接字符串，其中包含单独的主机名/和数据库设置，并为
每个连接提供新的 Entra 访问令牌。ODBC 连接池已禁用，因此不会意外重用已关闭的基于令牌的连接。
。

## 监视和故障排除

应用程序使用 **Microsoft OpenTelemetry Distro**, ，这是
Microsoft Learn 目前针对新的 Python 检测和 OpenCensus 迁移所推荐的方案。
它会在 Flask 之前初始化，并且仅选择命名的 `database_app` 记录器。
Application Insights 设置通过基础设施提供，不会提交
连接字符串或打印部署输出。

存在时，会启用自动 Flask 请求遥测和命名应用程序日志。
`APPLICATIONINSIGHTS_CONNECTION_STRING` 这不会 <strong>配置</strong> SQL 审核、SQL 依赖关系跨度、警报或专用网络。
本地测试会保持遥测禁用。不要在同一进程中同时初始化 Microsoft 和 Azure Monitor Distro，也不要启用重复的 App Service 自动检测。
。
。

发送请求后，请检查 Application Insights Logs，并留出数据引入延迟时间：

```kusto
requests
| where timestamp > ago(1h)
| project timestamp, name, resultCode, success
```

• **映像部署失败:** 检查 azd 版本、Docker、ACR 终结点输出以及注册表角色分配传播情况。传播完成后 `azd deploy` 重试；不要启用注册表管理员密码。
• **ODBC 错误:** 映像会安装 Driver 18 和 `libgssapi-krb5-2`。原生开发需要相同的受支持驱动程序；仅安装 pyodbc 并不足够。
• **引导失败:** 确认 CLI 标识和订阅与 azd 相符，检查 `SQL_CLIENT_IP`，然后重新运行挂钩。该挂钩会有意抑制原始凭据和/驱动程序异常。
  失败报告仅包含 SQLSTATE 和数字 SQL 错误代码，不包含驱动程序的
  消息。SQLSTATE `42000` 以及 SQL 代码 `40615` 表示 SQL 防火墙拒绝连接。
  通过代理访问的 HTTPS 回显 IP 服务可能会报告不同于 SQL
  TDS 连接所用出站地址的公共 IP。请私下验证实际的/SQL 客户端出口地址，并且只允许该确切的 IPv4 地址；
  排障时切勿将防火墙范围扩大到所有客户端地址。
  。
• **运行状况 503:** 检查架构、包含用户的 SID、SELECT 授权和 SQL 防火墙。切勿通过禁用 TLS 验证来绕过连接错误。
  运行时日志只包含 SQLSTATE 和数字 SQL 代码。对于登录失败，请确认 SQL SID 编码的是所选托管标识的
  客户端 ID **。**.
  引导会有意拒绝 SID 不同的现有用户；管理员必须检查并重新创建该示例用户，而不是悄悄地
  重新映射它。
  。
• **架构更改:** 更新管理引导/迁移并重新运行挂钩。 `azd deploy` 单独运行它不会更改架构。

## 练习、成本和清理

尝试使用不存在的产品 ID，然后以管理员身份通过 SQL Query
Editor 将某个产品的价格设为零。 `/products/1` 应返回 `0.0`，而不是 `null`.
之后恢复原价。不要对生产数据进行练习。

B1 App Service、Basic SQL 和 Basic ACR 会持续产生费用；Log Analytics
数据引入和存储可能会增加成本。停止 Web 应用并不会停止 App Service
计划费用。请参阅 [定价计算器](https://azure.microsoft.com/pricing/calculator/).

**教学上的简化处理:** SQL 已启用公共网络。 `AllowAzureServices`
允许来自其他客户订阅的 Azure 流量，以及
此应用的流量，但仍受 Entra 授权约束。 `DeveloperBootstrap` 允许
一个指定 IP，并会保留该规则，以便重新运行引导时/本地开发仍可正常工作。
不再需要时请删除该规则，或使用 azd 移除整个示例。
生产环境还需要 API 身份验证、专用/范围限定的网络、正式的
迁移、可观测性审查、备份/恢复测试和依赖项更新。

```powershell
$Group = azd env get-value AZURE_RESOURCE_GROUP
$Server = azd env get-value SQL_SERVER_NAME
az sql server firewall-rule delete -g $Group -s $Server -n DeveloperBootstrap
# A future azd provision recreates the declared firewall rule.
azd down
```

检查删除提示，仅删除此示例专用的资源。
使用以下命令移除你自己的本地测试映像： `docker image rm database-app:local`.

## 官方参考资料

已于 **2026-12-10**.
2026-12-10/根据以下来源审核实现。云部署、Entra 身份验证
权限和遥测数据引入仍需通过实际订阅进行验证；本地模拟无法证明这些功能有效。

• [Python 稳定版本](https://www.python.org/downloads/)
• [Microsoft OpenTelemetry：Python 设置](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)
• [Microsoft OpenTelemetry Distro 源代码](https://github.com/microsoft/opentelemetry-distro-python)
• [使用 azd 部署 App Service 容器](https://learn.microsoft.com/azure/developer/azure-developer-cli/app-service-containers)
• [azd 挂钩](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility)
• [Linux 上的 ODBC Driver 18](https://learn.microsoft.com/sql/connect/odbc/linux-mac/installing-the-microsoft-odbc-driver-for-sql-server)
• [ODBC Entra 访问令牌](https://learn.microsoft.com/sql/connect/odbc/using-azure-active-directory)
• [使用 SID 和 TYPE 执行 CREATE USER](https://learn.microsoft.com/sql/t-sql/statements/create-user-transact-sql)
• [Azure SQL Entra 配置](https://learn.microsoft.com/azure/azure-sql/database/authentication-aad-configure)

[容器示例](../../../../examples/container-app) · [课程主页](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->