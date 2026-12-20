# 示例验证记录

审查日期： **2026 年 12 月 10 日**. 此记录区分可执行的本地
应用与基础设施脚手架、示例课程片段以及
外部项目。成功构建或模拟测试并不能证明已部署。

## 计划与发布基线

1. 检查公开发布元数据和受支持的运行时/模型生命周期。
2. 根据需要更新四个本地应用和零售基础设施。
3. 运行针对性应用测试、容器构建、基础设施验证、
   英文链接检查和严格的 workshop 构建。
4. 在身份验证、区域配额和网络
   访问允许的情况下，执行隔离的 Azure 测试；明确记录阻碍因素。
5. 提交拉取请求前，检查差异中是否包含凭据。

当前稳定版 azd 发布版本为
[1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
开发容器固定了此核心 CLI 版本； `azd:0` 功能标签是
单独的版本。Foundry 捆绑包要求的最低核心版本 **1.37.0**, 为
这是最低要求，并不表示它是最新发布版本。

1.40.2 版本在 Bicep 中保留引号、反斜杠和换行符/Terraform
环境替换。请为现有流水线重新运行 `azd pipeline config` 并检查重新生成的变量处理方式。扩展提供程序支持
中的
`azd infra generate` 属于 <strong>预览版</strong>, 不是这些示例的必需项。

| 依赖项 | 已检查的当前发布版本 | 上游来源 |
|---|---|---|
| Python | 测试应用映像中的 3.15.3 | [Python 下载](https://www.python.org/downloads/) |
| Node.js | 26 LTS | [Node.js 发布版本](https://nodejs.org/en/about/previous-releases) |
| Flask | 3.1.3 | [PyPI](https://pypi.org/project/Flask/) |
| Werkzeug | 3.1.9 | [PyPI](https://pypi.org/project/Werkzeug/) |
| Gunicorn | 27.0.1 | [PyPI](https://pypi.org/project/gunicorn/) |
| pyodbc | 5.5.0 | [PyPI](https://pypi.org/project/pyodbc/) |
| OpenAI Python | 3.66.0 | [PyPI](https://pypi.org/project/openai/) |
| Azure Identity | 1.27.1 | [PyPI](https://pypi.org/project/azure-identity/) |
| Microsoft OpenTelemetry 发行版 | 1.6.0 | [PyPI](https://pypi.org/project/microsoft-opentelemetry/) |
| Express | 5.3.0 | [npm](https://www.npmjs.com/package/express) |
| Axios | 1.22.0 | [npm](https://www.npmjs.com/package/axios) |
| Application Insights Node | 3.17.1 | [npm](https://www.npmjs.com/package/applicationinsights) |

注册表元数据并不能证明已安装。首次安装依赖项时使用了
一个缺少较新 OpenAI 版本的索引。公开 PyPI 列出了 3.66.0，但其 wheel
元数据/下载端点在验证主机上 TLS 握手失败。
同一个 **3.66.0 官方 GitHub 发布标签** 已成功安装并通过了
`pip check`、六项模拟回归测试和实时推理。未禁用任何证书检查。
标准 PyPI 安装路径仍取决于你的
网络能否访问软件包 CDN。

## 应用与基础设施矩阵

| 示例 | 范围 | 验证状态 |
|---|---|---|
| [Flask API](../../../examples/container-app/simple-flask-api) | 内存 CRUD 应用 | Python 3.15 AMD64 映像、针对性 CRUD 回归测试、真实本地和已部署 CRUD HTTP 测试、依赖项一致性、Bicep、azd preview 以及完整 Azure 部署均已通过 |
| [微服务](../../../examples/container-app/microservices) | 网关和只读产品 API | Node 26/Python 3.15 映像、针对性回归测试、真实 HTTP/故障恢复、Bicep、Azure 预览/部署、实际服务器请求摄取以及三个跨服务关联操作均已通过 |
| [数据库](../../../examples/database-app) | Flask、ODBC、Azure SQL、App Service | 26 项容器回归测试、原生 ODBC 18、非 root Gunicorn、Bicep/架构、Azure 预览和美国西部 3 部署均已通过。两次引导运行、对五个持久化产品和正确 SQL 身份的全新连接验证，以及实际的托管身份 HTTP 读取均已通过 |
| [聊天](../../../examples/azure-openai-chat) | 本地 CLI、无密码 Foundry 项目/模型 | 六项回归测试、依赖项一致性、Bicep、Azure 模板验证、azd 1.40.2 预览/软件包/预配、实时推理和对话历史均已通过 |
| [零售](../../../examples/retail-multiagent-arm-template) | 基础设施和 hello-world 占位内容 | 标准/美国西部 3 单区域部署以及两个占位 HTTP 检查均已通过。后续验证：11 项模型/响应/隐私回归测试和真实库存/嵌入推理均已通过；完整的多区域预配仍受阻，详情见下文 |

聊天默认模型 `gpt-6.1-sol` (`2026-09-29`) 和零售库存默认模型
`gpt-5.4-mini` (`2026-03-17`) 列在 `GenerallyAvailable` 美国东部 2 的
目录中。零售嵌入使用 `text-embedding-3-small` 版本 `1`，而不是旧版
Ada 嵌入模型。这是有日期的观察结果，并不保证
每个区域或订阅都提供该模型。请分别检查各个区域，并在预配前排除
已弃用的/退役版本。

新的专用 Foundry 帐户/项目/模型已成功预配。实际的
无密码 v1 推理返回了所请求的单词，报告的 token 数为 31；
第二个请求正确使用了先前的对话上下文。该帐户报告
`disableLocalAuth: true`。未检索或保存 API 密钥。

零售测试说明了为什么 ARM 验证和模型配额成功并不
代表容量预留：美国东部 2 的 Search 返回了 `InsufficientResourcesAvailable`.
我们检查了失败的操作。经用户明确批准，另一个独立的
美国西部 3 标准/单区域测试随后成功预配。两个测试的
占位端点均已检查，完整重试中的 Search 资源
报告标准层预配成功。这些初始测试并未
验证多区域预配、库存/嵌入推理或可正常运行的
代理应用。下文的后续验证增加了实际库存和嵌入调用，
但并未声称代理应用已正常运行。

完整的默认模型检查还发现了实际配置缺陷：当前
库存模型在美国西部 2 不可用，所选区域的嵌入 SKU
在法国中部不可用。现在默认使用美国西部 3 作为库存区域，并使用
`GlobalStandard` 作为嵌入区域。四个默认模型的/版本/SKU 和总配额检查在三个已配置区域中均已通过。全局处理并
不意味着数据驻留在该帐户所在区域。
遥测更新涉及行为变化，而不只是升级依赖项：SDK 必须在导入

Web 框架之前启动。Node 的 OpenTelemetry 传递依赖图
还需要采用文档中说明的兼容 API
导出器覆盖项；盲目混用/不同代的提供程序会导致追踪不执行任何操作。现在，真实 SDK span 回归测试覆盖了这一点，
重建后的 Azure 映像也通过两个服务的服务器 span 发出了共享
操作 ID。简单的 Flask 示例仍然只输出到 stdout；Insights 资源
不会自动检测该应用。
SQL 云测试发现了模拟读取未暴露的两个缺陷。

数据库用户必须映射到托管身份的
客户端 ID **，而 ODBC**, 连接必须独占一个事务并显式提交。一个嵌套事务
此前记录了成功，却没有持久化架构、
`BEGIN TRANSACTION` 种子行或用户。现在的有状态回归测试涵盖了提交和回滚。
重建的映像完成了两次引导；随后，一个新的管理员连接
验证了恰好五条持久化记录和客户端 ID SQL 用户。
已部署应用的托管身份返回了预期的运行状况响应、五个
字段和价格完全正确的产品、匹配的产品详情以及
正确的产品缺失 404。已启用仅限 Entra 身份验证的 SQL，
并已禁用注册表管理员身份验证。
第一个 SQL 区域返回了

；经明确批准后， `ProvisioningDisabled`重试美国西部 3 成功。验证主机的 HTTPS 代理地址也
与其 SQL 连接地址不同。仅允许了 SQL 实际观测到的准确客户端
地址用于引导；未公开任何令牌、地址或原始连接错误。
根据用户请求，专用 Foundry 资源予以保留，并可能
继续产生费用。已获授权并提交清理其余六个测试资源组的操作。

现在已确认所有六个原始临时资源组均已不存在，包括先前仍待处理的
微服务资源组。后续验证中的
零售资源最初为审查而保留；随后单独获批的清理
现已完成，并已验证该资源组不存在。未使用的
备用资源组也已确认不存在。专用聊天 Foundry 资源
仍予以保留。未对任何无关资源组采取操作。
仍予以保留。未对任何无关资源组采取操作。
后续覆盖范围与安全部署计划

## 后续验证使用生成的测试文本和干净的公开源代码，而非私有

应用数据。公开证据包括软件包版本、公开提交 ID、
检查及结果；不包含凭据、私有端点、帐户和
资源标识符、原始环境转储、模型文本或向量值。
构建和本地测试与云部署相互独立。以下五个外部

部署计划
未执行，也未获准进行预配； <strong>每个计划</strong>; 都需要重新检查服务可用性、配额、权限和隐私。
实际零售库存与嵌入调用

### 一次隔离的多区域尝试在美国西部 3 创建了库存部署，

并在法国中部创建了嵌入部署。库存模型正确
回答了一个虚构产品
SKU 问题，并成功完成响应且/token 用量为正值。嵌入模型返回了两个索引唯一、有限且非零的
向量，每个有
1,536 个维度 **，且用量为正值。两个调用均使用了短时有效的**, 进程内 Entra 令牌；未检索 API 密钥。
美国东部 2 的标准脚手架在 ARM 验证成功和仅创建预览之后，仍然遇到 Search 容量故障。经明确批准的

美国西部 3 备用方案随后被服务端预配限制阻止；
未创建备用资源组。后续预配尝试已停止。Azure
支持团队必须解决该限制；更换身份、区域或 API
并非解决办法。
根据用户请求，取消了两个原始 ARM 编排，
并确认取消完成

。已完成的后续资源最初予以保留
以供审查。用户随后批准仅删除剩余的 `Canceled`零售验证资源组，并明确保留专用聊天 Foundry 资源组。
零售资源组已删除，之后进行的明确存在性检查确认
该资源组已不存在。保留的 Foundry 资源组仍然存在；所有六个原始
临时资源组和未使用的备用资源组也均已检查并确认不存在。
最终检查为只读：未重新提交删除操作，未清除任何软删除项目，
也未尝试额外预配。保留的 Foundry
资源仍可能产生费用；已删除资源的账单记录可能延迟更新。
新的主
评估员帐户创建和完整的多区域脚手架仍

未获认证/保留的聊天 Foundry 部署未受影响。
<strong>可复用的</strong>. 合成数据冒烟检查器

要求四个部署全部存在，缺少任何一个都会判定失败。该检查器的响应、 [嵌入形状、HTTPS 目标、拒绝重定向和错误信息脱敏检查](../../../examples/retail-multiagent-arm-template/verify_inference.py)
均由零售测试套件覆盖。HTTP 成功响应如果没有预期的完整
文本、正用量或要求的向量形状，就不能算通过。
完整的开发容器映像构建
完整功能映像可在

### Python 3.15 Bookworm

上成功构建。 <strong>该</strong>. Trixie 尝试暴露了两个设置缺陷：Docker 功能需要选择
Docker CE
；该发行版的 Azure CLI 软件包则出现了 (`moby: false`)故障
，且 `monitor` 导入 `rdbms` 失败。Bookworm 使用自己的 Python 环境安装 Microsoft Azure CLI
软件包；CLI 和应用无需使用相同版本的解释器。还
调整了可选 Node 软件包的安装方式，以避免走一条不必要且会失败的 npm 注册表路径。
已完成的映像为

其应用 Python 版本为
`sha256:903a6ae5a5f692894b1ff01ba1e3997f7fb2632aea9f5402eee15a22ef290a8b`.
Azure CLI 版本为 **3.15.2**, 而 CLI 自带的 **2.94.1**, Python 软件包版本为
开发容器映像中的 Python 补丁版本与单独测试的 3.15.3 应用映像不同； **3.14.10**. 版本标签的次版本号相同，并不意味着补丁版本相同。
此开发容器映像中的 Python 补丁版本与单独测试的 3.15.3 应用映像不同；次版本号相同并不意味着补丁版本相同。
该

默认的 post-create 命令仍会因验证网络与公开 PyPI 文件主机之间的 **TLS 握手失败而失败。
显式选择并验证证书的**. 公开镜像后，post-create 和严格的 workshop 编译
均可通过。在该次运行中，
、MySQL 帮助信息和实际的 Bicep 编译 `az monitor --help`也均通过。镜像需选择启用，并未写入默认配置；请参阅
开发容器指南
未禁用任何证书验证。 [构建使用导出的公开检出内容，不包含 Git](../docs/chapter-01-foundation/dev-containers.md).
云状态、用户配置文件、

SSH 代理、注册表身份验证、私有环境文件或挂载的/主机 Docker 套接字。未运行特权容器。Docker 功能安装
和客户端工具均已覆盖；特权 Docker-in-Docker 守护程序行为以及
VS Code
Codespaces 交互式启动均
未/经过这些检查认证。 <strong>外部源代码固定版本与验证范围</strong> 外部后续验证使用以下确切的公开提交，而非会变动的分支。

### 外部源代码固定版本与验证范围

外部后续验证使用以下确切的公开提交，而非会变动的分支。
分母是 **20 个可部署的应用单元**: 分别声明的
服务分别计数，而组合式 API/前端镜像只计一次。
源代码编译、容器镜像创建、本地 HTTP 冒烟测试和 Azure
部署属于不同的证据级别；前一项不能替代后一项。

| 外部仓库 | 已归档 | 单元数 | 固定的公开提交 |
|---|---|---:|---|
| todo-nodejs-mongo | 是 | 2 | [16695b06631a](https://github.com/Azure-Samples/todo-nodejs-mongo/tree/16695b06631a166eb5dc90ea2f0d52b917578013) |
| todo-csharp-sql | 是 | 2 | [e75277cfae02](https://github.com/Azure-Samples/todo-csharp-sql/tree/e75277cfae02bcae40b6d92d7c3e409163aeef4e) |
| todo-csharp-sql-swa-func | 是 | 2 | [1819829b1ca8](https://github.com/Azure-Samples/todo-csharp-sql-swa-func/tree/1819829b1ca8ee89c3e531d51b2f25d130fbd592) |
| todo-python-mongo-swa-func | 是 | 2 | [693242134bb8](https://github.com/Azure-Samples/todo-python-mongo-swa-func/tree/693242134bb817a92fceacfd9866400f62843142) |
| container-apps-store-api-microservice | 否 | 3 | [ac6a0a4f8ba9](https://github.com/Azure-Samples/container-apps-store-api-microservice/tree/ac6a0a4f8ba9da0a089babf116ecbf41554c1ae7) |
| get-started-with-ai-chat | 否 | 1 | [c7db5d671c90](https://github.com/Azure-Samples/get-started-with-ai-chat/tree/c7db5d671c90e6a8ba8b6441697a48dc15023e99) |
| get-started-with-ai-agents | 否 | 1 | [abf8f3dabb2c](https://github.com/Azure-Samples/get-started-with-ai-agents/tree/abf8f3dabb2c30c004e9851dde0dc10f98aee6b3) |
| azure-search-openai-demo | 否 | 1 | [6ea003962ea1](https://github.com/Azure-Samples/azure-search-openai-demo/tree/6ea003962ea1bd3569eaf0c7d78bc5a111da9219) |
| contoso-chat | 是 | 1 | [028921fe3209](https://github.com/Azure-Samples/contoso-chat/tree/028921fe3209db3216075d34ced6c109de132533) |
| java-on-aca | 否 | 5 | [1d28e490dab3](https://github.com/Azure-Samples/java-on-aca/tree/1d28e490dab382de297c1e676a5142ca5bafb159) |

无论构建是否成功，已归档的源代码都仍只是历史参考。
以下五项计划仅适用于仍在维护的参考项目，并不
授权执行云操作或修改其上游代码。

**已完成 20 个单元级检查中的 11 个:** 四个容器镜像、两个 C# API
发布编译，以及五个 Java 模块构建/测试 (七项测试通过).
只有 Go 镜像使用默认的软件包路径；另外三个成功构建的镜像
使用了明确指定的公开 Python 镜像。两个 C# API 均需要使用
备用的官方 NuGet v2 终结点。这 11 项并不是端到端应用
或 Azure 部署测试。Search 的结果仅涵盖其后端镜像，不包括
前端打包或部署钩子。

其余 <strong>九个单元未能完成</strong>. 默认 Python 下载未能通过
公共文件主机的 TLS 验证；npm 仍然出现内部安装错误，或者在启用证书验证并选择 TLS 1.2 时 TLS 失败。npm 的退出代码
为零并不代表成功：如果缺少必需的构建工具，
就不接受为成功。
已归档的 Python todo API 还有一个独立的测试依赖缺陷：
其声明的 requirements 中缺少 `httpx`，因此测试收集在执行任何测试或数据库操作之前就失败了。
。

### 外部单元级构建证据

以下源代码路径均相对于固定的公开仓库。语言
命令在一次性 Linux 容器中、于所列目录内运行；
Java 命令则从仓库根目录运行。镜像行表示从所列公开上下文
`docker build -f Dockerfile .` 构建，使用的是
未将其套接字挂载到容器中的空认证 Docker 客户端配置。未更改任何上游应用代码。Python Dockerfile 的副本仅
调整了软件包传输方式。
。
外部源代码声明的 SDK/基础/运行时版本均经过测试；未进行
现代化改造，也未依据本课程当前的本地发布基线进行认证。

| 单元 | 源代码路径 | 命令和结果 |
|---|---|---|
| Node 待办事项 Web 应用 | `src/web` | `npm ci --include=dev`: npm 内部 exit-handler 出错，但退出代码为 0； `npm run build`: 退出代码为 127，缺少 `tsc` |
| Node 待办事项 API | `src/api` | 安装结果相同； `npm run build`: 退出代码为 127，缺少 prebuild `eslint` |
| C# SQL API | `src/api` | `dotnet restore Todo.Api.csproj --configfile /workspace/NuGet.Config` 和 `dotnet build Todo.Api.csproj -c Release --no-restore`: 均以退出代码 0 结束，有两条可空性警告 |
| C# SQL Web 应用 | `src/web` | `npm ci --include=dev`: 出现内部错误，但退出代码为 0； `npm run build`: 退出代码为 127，缺少 `tsc` |
| C# Function API | `src/api` | 使用相同的显式配置还原：退出代码为 0； `dotnet build Todo.Api.csproj -c Release -p:RestoreSources=https://www.nuget.org/api/v2/`: 退出代码为 0，包括生成的 WorkerExtensions 还原 |
| C# Function Web 应用 | `src/web` | `npm ci --include=dev`: 出现内部错误，但退出代码为 0； `npm run build`: 退出代码为 127，缺少 `tsc` |
| Python 待办事项 API | `src/api` | 默认 Docker 构建：PyPI TLS 失败。使用镜像的 `pip install -r requirements.txt -r requirements-test.txt`: 退出代码为 0； `pytest -s -q tests`: 导入期间退出代码为 4，缺少 `httpx`。未成功构建使用镜像的镜像 |
| Python 待办事项 Web 应用 | `src/web` | `npm ci --include=dev`: 出现内部错误，但退出代码为 0； `npm run build`: 退出代码为 127，缺少 `tsc` |
| Store Node | `node-service` | Dockerfile 构建：在 `npm install`处以退出代码 1 结束；未生成镜像 |
| Store Python | `python-service` | 使用镜像的 Dockerfile 副本构建：退出代码为 0 |
| Store Go | `go-service` | 默认 Dockerfile 构建：退出代码为 0；隔离网络的本地 `GET /inventory?id=smoke` 返回了预期的默认响应 |
| AI Chat 组合镜像 | `src` | 使用镜像的 Dockerfile 副本构建：在 NodeSource/APT 设置阶段（位于 Python 依赖安装之后）以退出代码 1 结束。单独的 pnpm 引导因严格 TLS 验证而失败；未执行前端构建 |
| AI Agents 组合镜像 | `src` | 镜像构建阶段和 pnpm 引导出现相同的失败；未执行前端构建 |
| Search 后端镜像 | `app/backend` | 使用镜像的 Dockerfile 副本构建：退出代码为 0；未运行前端、测试、钩子或云端冒烟测试 |
| Contoso Chat API 镜像 | `src/api` | 使用镜像的 Dockerfile 副本构建：退出代码为 0；未进行推理/评估 |
| Java API 网关 | `src/spring-petclinic-api-gateway` | `mvn -B -f src/pom.xml -pl spring-petclinic-api-gateway -am test`: 退出代码为 0，四项测试 |
| Java customers | `src/spring-petclinic-customers-service` | 使用相同的 Maven 命令，并启用 `-pl spring-petclinic-customers-service`: 退出代码为 0，一项测试 |
| Java vets | `src/spring-petclinic-vets-service` | 使用相同的 Maven 命令，并启用 `-pl spring-petclinic-vets-service`: 退出代码为 0，一项测试 |
| Java visits | `src/spring-petclinic-visits-service` | 使用相同的 Maven 命令，并启用 `-pl spring-petclinic-visits-service`: 退出代码为 0，一项测试 |
| Java chat-agent | `src/spring-petclinic-chat-agent` | 使用相同的 Maven 命令，并启用 `-pl spring-petclinic-chat-agent`: 退出代码为 0；未报告测试，也未调用模型 |

五个待办事项前端/以及 npm 编译失败的 API 使用了
`npm ci --include=dev` 并 `NODE_OPTIONS=--tls-max-v1.2` 仍启用了严格 SSL。供两个 AI
快速入门项目共享的 `npm install -g pnpm@10.6.0` 尝试因 TLS 握手警报而以退出代码 1 结束。语法检查和已完成的
依赖安装不计为成功的应用构建。
。

备用 Python 软件源是
`https://pypi.tuna.tsinghua.edu.cn/simple`，在干净的构建工作区中通过
`--index-url` 明确选择的，而非设置为永久的主机配置。
证书验证始终处于启用状态。使用公共镜像是另一项
软件包供应链信任决策，不是传送私有依赖项或应用数据的方式；
请在自己的工作中使用组织批准的软件源。

两个 C# 构建均使用 .NET 8 SDK 容器和临时的 `/workspace/NuGet.Config`
，其软件包源列表中仅包含 `https://www.nuget.org/api/v2/`.
Function 构建还将该源显式传递给生成的
WorkerExtensions 还原。这些临时设置没有提交到上游。
已归档源代码成功编译，并不代表对其运行时支持的认可。

没有运行外部 AZD 钩子、云部署、模型调用、共享数据库修改
或特权运行时测试。Java 编译/测试不能证明其
容器镜像或服务合格。Go HTTP 冒烟测试是此处唯一的外部服务
运行时冒烟测试；其余成功检查仅为构建/和测试。

### 外部部署计划：Container Apps Store API

在单独获批的区域中使用一个新建的专用资源组。基线需要
一个私有注册表、一个 Container Apps 环境、三个服务、Log Analytics、
Application Insights、Cosmos DB、一个订单数据库/容器和 Dapr 状态存储。
Cosmos 容器的自动扩缩最大值为 4,000 RU/。首次测试时应禁用可选的 API Management，
而不要直接接受其 Bicep 默认值。

在预配之前，先解决上游模板中的注册表用户名和/密码参数
以及基于 Cosmos 密钥的状态组件问题。优先使用范围受限的托管标识拉取注册表镜像，
并使用受支持的基于 Entra 的 Dapr 状态访问。不要将凭据写入
参数文件，也不要悄悄修改外部模板后声称已完成验证。
此计划需要先单独审查无密码配置，然后才能批准。
接着构建/并推送三个镜像，验证审查过的模板和预览结果，
再进行部署和测试， `/`, `/inventory?id=smoke`并明确批准合成
订单的写入与/读取。所有资源都应保留至用户审查；只有在另行批准清理后，才能删除确切指定的
专用资源组。

### 外部部署计划：AI Chat 快速入门

使用一个新资源组和 AI 项目，不要使用保留的课程项目。上游
基线包括一个 AI 帐户、/项目和聊天部署、Storage、注册表、
监控、Container Apps 环境、/应用、工作负载标识和角色授权。
Search 为可选项，默认关闭。应根据当前区域目录检查上游模型/版本和/容量，
而不要假定其默认值仍然合适。
。

运行之前，请审查 `preup` 环境验证和 `postdeploy` 脚本。
`azd up`确认区域、模型配额、角色分配权限和
无密钥工作负载访问；保持 GenAI 内容记录功能关闭。模板
验证和/预览通过且明确批准部署后，测试 UI 根路径以及一个
合成 `/chat` 请求，并确认输出完整。保留新资源直至审查完成；清理时需要针对确切资源组的批准，并考虑软删除行为。
。

### 外部部署计划：AI Agents 快速入门

在另一个新资源组和/项目中部署，并选择固定版 Bicep
(`eastus`, `eastus2`, `swedencentral`, `westus`允许的区域，或 `westus3`)，同时确认当前
代理/模型可用性。基线包含一个 AI 帐户、/项目、模型、
Storage、注册表、监控、一个 Container Apps 环境、/应用、工作负载
标识和角色授权。可选的 Search 和 embeddings 默认关闭。
参数文件和 Bicep 回退模型设置并不一致；请明确解决这一差异。

审查所有 AZD 钩子，禁用消息内容跟踪，并验证选定的
模型/版本、/SKU、/容量；批准前准备仅创建资源的预览。
然后预配/并使用审查过的 `azd up` 流程进行部署和测试， `/`再执行
示例的 `/agent` 端点并使用合成输入。代理评估或
红队工作流是单独计费的操作，并非自动执行的冒烟
检查。保留资源和任何合成测试状态直至审查完成；清理
需要单独授权，并明确指定资源组。

### 外部部署计划：Search + OpenAI 演示

首先选择托管目标：固定版 Bicep 默认使用 App Service 和
B1 计划，尽管其 README 中提到了 Container Apps。初始计划包含一个
新的 B1 计划、/Web App、Basic Search、OpenAI 聊天和/嵌入部署、Storage 以及
监控。关闭可选的 Speech、Cosmos 历史记录、评估和云端数据引入功能。
明确选择当前的模型名称、版本、部署名称、SKU 和
容量；其中的环境替换项并非经过验证的部署默认值。

审查 AZD 钩子和索引行为，仅使用生成的文档，并确认
应用对 Search、/OpenAI 和/Storage 的 Entra 角色访问权限。完成区域检查、
验证、/预览和部署审批后，运行已审查的 `azd up`流程，验证
`/`结果，并检查合成 `/chat` 响应是否包含预期的引用。绝不要将
私有文档放入种子数据目录。即使部署中断，Search 仍可能产生费用。
保留专用资源组以供审查，之后再申请
精确范围的清理批准。

### 外部部署计划：Java on Container Apps

在上游允许的区域中使用一个新建的专用资源组。基线包含
注册表、标识、VNet/子网、Container Apps 环境、三个托管 Java
组件、五个应用服务、MySQL Flexible Server/数据库、监控和
OpenAI。数据库默认配置为 Burstable B1ms、20 GB、七天备份且不启用高可用性。
选择部署配置之前，请根据当前生命周期
和镜像支持情况审查旧版嵌入模型默认值及过时镜像。

还需先解决另一处不一致：参数选择的是过时的预构建 MCR
镜像，而 `azure.yaml` 描述的是源代码构建，其自定义 `up` 工作流
只负责预配。请明确选择预构建镜像还是源代码构建镜像；Maven 构建并未认证这两种
路径。还须在批准前解决管理员密码引导配置，以及范围过宽的 Azure 服务数据库防火墙规则问题。
。
优先采用无密码数据库/引导访问（如果受支持）；本计划不允许使用密码
文件或在命令行中包含机密信息。作出这些
决定后，审查钩子，验证/预览结果，部署所选映像路径，并
测试网关和只读 Petclinic 路由。模拟聊天代理调用是
单独的模型检查。保留所有内容以供审查；后续清理必须
仅限于明确授权的组，不得涉及复用的外部资源。

## 文档与覆盖范围界限

现有的链接检查器单元测试套件通过，并且严格模式下的 MkDocs 工作坊构建
在隔离环境中恢复 `requirements-dev.txt` 后通过。
最终的离线英文检查报告 **67 个文件、725 个本地链接、零失败**;
其中的 272 个外部 URL 已列入清单，但未进行访问。

英文章节包含部分 Bicep/YAML/Python 集成片段、手动
命令以及独立维护的外部模板。它们 **并非全部都是
可独立运行的应用程序**. 不要将每个围栏代码块都作为脚本执行，
也不要声称这些本地测试验证了外部项目。现有的
11 月审查记录仍是历史证据，而非 12 月新执行的测试。

初始审计对根目录 README、英文章节、
资源和工作坊的围栏代码块清单发现了 **42 个 Python 代码块**, 均可由 Python 3.13 的
`ast.parse`解析。此检查
仅验证语法，不验证导入、服务兼容性、缺失的周边应用程序
代码、凭据或运行时行为。同一清单还包含 105 个 Bicep
片段、59 个 YAML 代码块和 474 个普通 Bash 代码块；它们未被批量执行。
Bash setup/retail 脚本和 PowerShell setup 脚本通过了语法检查。
初始审计未端到端构建开发容器映像/功能；
后续结果区分了映像构建、工具正常运行以及创建后
执行这几项情况。

生成的 `translations/` 和 `translated_images/` 均未被编辑。
此验证记录不应包含任何真实凭据、环境转储、账户标识符或连接
字符串。

示例索引中链接的全部十个外部仓库均可访问。其中五个已
归档：四个 `todo-*` 链接和 `contoso-chat`。现在它们被明确标注为
历史参考资料；根目录快速入门使用的是本地维护的 Flask API。
上述固定版本的构建证据并不能证明那五个仍在维护的
外部应用程序能够端到端部署或运行。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->