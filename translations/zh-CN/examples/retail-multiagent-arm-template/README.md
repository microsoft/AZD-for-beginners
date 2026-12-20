# 零售多智能体基础设施脚手架

**高级架构示例——并非可运行的多智能体应用程序.**

[课程主页](../../README.md) ·
[第 5 章](../../docs/chapter-05-multi-agent/README.md) ·
[架构蓝图](../retail-scenario.md)

## 此部署会创建什么

此目录包含 ARM 模板、参数和 Bash 部署脚本。
这里 **没有 `azure.yaml` ，也没有零售应用程序源代码**.

| 资源 | 配置后的实际状态 |
|---|---|
| 主要 Azure OpenAI 帐户 | `chat` 部署，使用 `gpt-6.1-sol` 版本 `2026-09-29`, `GlobalStandard` |
| 次要 OpenAI 帐户 (可选) | `inventory` 部署、模型 `gpt-5.4-mini` 版本 `2026-03-17`, `GlobalStandard` |
| 嵌入帐户 (可选) | `embedding` 部署， `text-embedding-3-small` 版本 `1`, `GlobalStandard`；没有索引管道 |
| 评估器 OpenAI 帐户 | `grader` 部署、模型 `gpt-6.1-sol` 版本 `2026-09-29`, `GlobalStandard`；没有评估器 |
| AI Search | 空服务；没有索引或文档 |
| 存储 | 空 `documents` 和 `uploads` Blob 容器 |
| Cosmos DB | 无服务器帐户， `chathistory` 数据库， `conversations` 容器按 `/userId`分区，项目 TTL 为 30 天 |
| Container Apps | 路由器和前端均运行 `mcr.microsoft.com/azuredocs/containerapps-helloworld:latest` 在端口 80 上 |
| Key Vault (可选) | 空的、启用了 RBAC 的保管库； <strong>没有机密或角色分配</strong> |
| Application Insights / Log Analytics (可选) | 资源和环境日志收集；没有自定义应用程序检测、警报或仪表板 |
| Document Intelligence | S0 帐户；没有文档处理工作流 |

旧版 Bing Search v7 已于 2025 年 8 月 11 日停用，且 <strong>不会配置</strong>.
未实现替代性的 Web 信息 grounding 集成。

**不包含:** 客户/库存智能体、路由器 `/chat` API、前端聊天界面、
搜索架构或摄取脚本、Azure Container Registry、专用终结点、
托管标识、RBAC 分配、自动故障转移、Front Door、红队
扫描器、评估 CLI、身份验证或 CI/CD。

ARM 成功消息仅确认资源配置完成，并不证明
应用程序功能、安全性、可用性或生产就绪状态。

## 先决条件和费用

- Bash (Git Bash/Windows 上的 WSL) 以及
  [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli).
- Python **3.11+**, 可用作 `python3`，用于只读模型生命周期/SKU/配额
  预检。它仅使用 Python 标准库。
- 具有创建所有所列资源权限的订阅。
- 检查 **每个模型/版本/SKU 在每个所选区域中的可用性** 以及
  订阅的配额。默认值仅供示例，不作保证。
  请查阅 [模型可用性](https://learn.microsoft.com/azure/ai-services/openai/concepts/models).
- 选择一个专用资源组，测试后可以将其删除。

```bash
az version
az login
az account show --query "{subscription:id,name:name}" -o table
az cognitiveservices usage list --location eastus2 -o table
```

默认位置：主区域 `eastus2`、次要区域 `westus3`、嵌入区域 `francecentral`;
除非提供 `graderLocation` ，否则评估器默认使用主区域。
`--no-multi-region` 会跳过次要和嵌入帐户；但不会跳过
评估器帐户。

即使为空，配置搜索服务期间仍会产生费用。Container Apps 最小副本数、
存储冗余、Cosmos DB 请求/存储、模型令牌、Document Intelligence
调用和日志摄取/存储都可能增加费用。没有 **固定或经验证的
月度总费用**. 请在
[Azure 定价计算器](https://azure.microsoft.com/pricing/calculator/) 中估算确切的 SKU，并
在部署前配置预算。

### 部署模式

这些设置表示资源规格， **并非生产环境或 SLA 认证**:

| 模式 | 聊天 / mini / 嵌入 / 评估器容量单位 | 路由器副本 | 前端副本 | Search 层级 | 存储 |
|---|---|---|---|---|---|
| 最小 | 10 / 10 / 20 / 5 | 0–3 | 1–2 | 基本，1 个副本 | Standard_LRS |
| 标准 | 20 / 15 / 30 / 15 | 1–3 | 1–2 | 标准，1 个副本 | Standard_ZRS |
| 高级 | 40 / 30 / 60 / 30 | 1–10 | 1–5 | standard2，2 个副本 | Standard_GRS |

模型容量单位取决于模型的/特定 SKU；不要将它们相加并视为通用 TPM
保证。高级层不会启用区域冗余的 Container Apps：这需要
额外的网络设计。Basic Search 支持向量搜索，但受
服务限制约束；它并非本质上与向量不兼容。

`GlobalStandard` 处理并不局限于帐户所在区域。如果你有
数据驻留要求，请选择受支持的区域/数据区域 SKU，并在使用前更新
部署及其对应的预检检查。

## 🚀 快速部署

请先检查 `azuredeploy.json` 和 `azuredeploy.parameters.json` 。以下命令
会 **创建会产生费用的 Azure 资源**; 而非离线检查。

从存储库根目录运行：

```bash
cd examples/retail-multiagent-arm-template
bash deploy.sh --help
bash deploy.sh -g retail-learning-rg -m minimal --no-multi-region
```

脚本使用相对于自身目录的路径，并检查登录状态、/工具/参数，
拒绝未列为所在区域正式发布版本的模型/SKU，检查
模型总容量是否在可用配额范围内；如果资源组
不存在，则创建它；然后验证部署、配置资源，并
显示非机密输出。不需要也不会执行 `jq`、数据填充、机密检索或
部署后的应用程序设置。

使用 `--subscription "$SUBSCRIPTION_ID"` 可指定订阅，而不更改
Azure CLI 的共享默认设置。如需只读模型检查，请运行
`python3 validate_models.py --location eastus2 --mode minimal --no-multi-region`.
使用以下命令运行离线回归测试
`python3 -m unittest discover -s . -p "test_*.py"`.

脚本的默认命令行值会覆盖参数
文件中对应的值。若要设置次要/和第三级
区域等选项，请编辑参数文件；如果需要任意参数覆盖，请直接使用 CLI 部署：

```bash
az group create --name retail-learning-rg --location eastus2
az deployment group create \
  --resource-group retail-learning-rg \
  --name retail-learning \
  --template-file azuredeploy.json \
  --parameters azuredeploy.parameters.json \
  --parameters projectName=retail environmentName=dev \
    deploymentMode=minimal enableMultiRegion=false
```

资源配置可能需要 15–45 分钟或更久，也可能因区域配额或
模型生命周期限制而失败。不要盲目重试：先查看失败的操作。

## 配置选项

| 参数 | 模板默认值 | 含义 |
|---|---|---|
| `projectName` | 必需 (`retail` 在参数文件中) | 3–10 个小写字母/数字 |
| `location` | 资源组位置 | 主区域 (`eastus2` 在参数文件中) |
| `secondaryLocation` | `westus3` | Mini 模型帐户区域 |
| `tertiaryLocation` | `francecentral` | 嵌入帐户区域 |
| `graderLocation` | 主区域 | 独立评估器帐户区域 |
| `environmentName` | `dev` | `dev`, `staging`，或 `prod`；仅为名称，不是加固开关 |
| `deploymentMode` | `standard` | SKU/容量选择 |
| `enableMultiRegion` | `true` | 添加次要和嵌入帐户 |
| `enableMonitoring` | `true` | 添加 Insights/工作区和环境日志收集 |
| `enableSecurity` | `true` | 仅创建一个启用 RBAC 的空保管库 |

容易引起误解的 `openAiApiVersion` 参数已移除：数据平面 API 版本
不会控制 ARM 资源版本或模型版本。模型名称/和版本配对
位于 `variables.modelDeployments`中；请结合部署 SKU 一并检查。

## 验证资源配置

使用脚本输出中的部署名称，或 `az deployment group list`.
对于上面的直接部署：

```bash
RG=retail-learning-rg
DEPLOYMENT=retail-learning
az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.provisioningState -o tsv
az deployment operation group list -g "$RG" -n "$DEPLOYMENT" -o table
az resource list -g "$RG" -o table
```

预期：部署状态为 `Succeeded`。如果失败，请检查操作错误
详情。仅凭资源列表输出，无法可靠地检查资源配置状态。

测试占位符 <strong>根</strong>, 而不是一个不存在的智能体终结点：

```bash
ROUTER_URL=$(az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.outputs.routerUrl.value -o tsv)
curl --fail-with-body "$ROUTER_URL"
```

预期：HTTP 200 hello-world 页面， <strong>而不是聊天响应</strong>. HTTP 错误并
不算验证成功。

若要使用 <strong>仅合成输入</strong> (且会产生费用的方式),
测试全部四个模型部署，请使用无密码冒烟检查器。已登录的身份需要具有推理
角色，例如 **Cognitive Services OpenAI User**, ，并将其范围限定到新帐户或
其专用组。仅有管理平面权限并不会授予模型
推理权限。模板不会替你分配该角色。

```bash
python3 verify_inference.py \
  --subscription "$SUBSCRIPTION_ID" \
  --resource-group "$RG"
```

完成 <strong>多区域</strong> 部署后，在此示例目录中运行此命令。
单区域快速入门有意跳过库存和嵌入，因此
无法通过这项四部署检查。请设置 `SUBSCRIPTION_ID` 和 `RG` ，并妥善保密；
不要提交其值或部署输出。

预期：已完成的聊天、/库存、/评估器检查，并显示正数令牌用量，以及
两个有限且非零的 1,536 维嵌入向量。库存检查使用
虚构产品并验证其 SKU。检查器会在内存中使用短期 Entra
令牌，不会检索 API 密钥、拒绝重定向，也不会
打印终结点、资源标识符、模型文本或嵌入值。

响应请求会设置 `store: false`；这不会禁用 Azure 适用的
服务日志记录或滥用监控策略。Azure 会收到合成测试
请求，而且 `GlobalStandard` 处理可能会在帐户所在区域之外进行。
推理令牌计入输出上限；不完整的响应属于
检查失败，而非仅凭 HTTP 成功的测试。这些是部署冒烟测试，
并不能证明已实现智能体、库存集成、检索管道，
或跨区域故障转移。

## 🔧 部署后：后续步骤

这是一份 <strong>开发待办清单</strong>, 并非已完成的练习：

1. 实现经过身份验证的客户/库存智能体和路由器契约。
2. 实现前端并验证其配置。
3. 创建并填充搜索索引，并使用维度/与您的
   嵌入模型匹配的配置文件，同时处理文档失败和更新。
4. 创建注册表并配置映像拉取标识/权限。
5. 构建并推送实际映像。测试前，请更改 Container App 入口端口和探测，以
   匹配这些映像；此处的端口 80 属于占位符。
6. 配置机密或托管标识以及限定范围的数据平面角色。不要
   引用虚构的机密名称：此模板不会创建任何应用程序机密。
7. 为应用程序添加检测、配置警报、测试故障/恢复，并使用具有代表性的真实数据和人工审核来评估
   结果。

有关设计边界，请参阅 [架构蓝图](../retail-scenario.md) 。

## 故障排除和安全边界

- **模型不可用:** 请同时更新模型/版本/SKU 和区域。脚本会在
  无法确认生命周期、SKU 或配额时，于创建资源前停止。
  直接 `az deployment` 命令会绕过脚本的模型预检。
- **搜索区域容量:** `InsufficientResourcesAvailable` 可能仍会遇到问题，即使
  ARM 验证成功。请检查失败的部署操作；模型
  配额检查不会预留 Search 容量。请使用获准的受支持区域，
  或仅在容量发生变化后重试，并删除部分创建的测试资源。
- **监控已禁用:** 环境日志目标为 `none`，而非
  无效的空 Log Analytics 配置。
- **仅有占位符:** `/chat`、智能体评估和文件摄取均未实现。
- **网络/身份:** 已启用公共终结点和本地身份验证。
  仅启用 Key Vault RBAC 并不会创建角色分配或标识。
- **生产环境:** 需添加身份验证、限定范围的标识、机密管理，
  适当的专用网络、可用性设计和运维测试。
  多区域模型帐户本身并不能提供故障转移。

## 清理

此处没有 AZD 项目； `azd down` 不是清理命令。
确认资源组中仅包含学习资源后：

```bash
az group delete --name retail-learning-rg --yes
az group exists --name retail-learning-rg
```

删除完成后的预期结果： `false`。Key Vault 和 Cognitive Services
软删除的资源可能会保留名称；清除资源需要相应权限。
请在 Cost Management 中检查可能延迟显示的使用费用。

[报告问题](https://github.com/microsoft/AZD-for-beginners/issues) ·
[Azure AI Search](https://learn.microsoft.com/azure/search/) ·
[Container Apps](https://learn.microsoft.com/azure/container-apps/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->