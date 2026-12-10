# 零售多智能体基础设施脚手架

**高级架构示例——不是可运行的多智能体应用程序.**

[课程主页](../../README.md) ·
[第 5 章](../../docs/chapter-05-multi-agent/README.md) ·
[架构蓝图](../retail-scenario.md)

## 此部署会创建什么

此目录包含 ARM 模板、参数和 Bash 部署脚本。
此处 **没有 `azure.yaml` 零售应用程序源代码**.

| 资源 | 预配后的实际状态 |
|---|---|
| 主 Azure OpenAI 帐户 | `gpt-4.1-chat` 使用 `gpt-4.1` 版本的部署 `2025-04-14`, `GlobalStandard` |
| 辅助 OpenAI 帐户 (可选) | `gpt-4.1-mini-inventory`，模型 `gpt-4.1-mini` 版本 `2025-04-14`, `GlobalStandard` |
| 嵌入帐户 (可选) | `text-embedding-ada-002` 版本 `2`, `Standard`；没有索引管道 |
| 评分器 OpenAI 帐户 | `gpt-4.1-grader`，模型 `gpt-4.1` 版本 `2025-04-14`, `GlobalStandard`；没有评估器 |
| AI Search | 空服务；没有索引或文档 |
| 存储 | 为空 `documents` 和 `uploads` Blob 容器 |
| Cosmos DB | 无服务器帐户、 `chathistory` 数据库、 `conversations` 按以下项分区的容器： `/userId`，项 TTL 为 30 天 |
| Container Apps | 路由器和前端均运行 `mcr.microsoft.com/azuredocs/containerapps-helloworld:latest` 在端口 80 上 |
| Key Vault (可选) | 空的、启用了 RBAC 的保管库； <strong>没有机密或角色分配</strong> |
| Application Insights / Log Analytics (可选) | 资源和环境日志收集；没有自定义应用程序检测、警报或仪表板 |
| Document Intelligence | S0 帐户；没有文档处理工作流 |

旧版 Bing Search v7 已于 2025 年 8 月 11 日停用，且 <strong>未预配</strong>.
未实现替代的 Web 接地集成。

**不包括:** 客户/库存智能体、路由器 `/chat` API、前端聊天 UI、
搜索架构或引入脚本、Azure Container Registry、专用终结点、
托管标识、RBAC 分配、自动故障转移、Front Door、红队
扫描器、评估 CLI、身份验证或 CI/CD。

ARM 成功消息只能确认资源已预配，不能证明
应用程序功能、安全性、可用性或生产就绪性。

## 先决条件和成本

- Bash (Git Bash/Windows 上的 WSL) 以及
  [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli).
- 具有创建所有所列资源权限的订阅。
- 检查 **每个模型/版本/在所选区域中的 SKU 是否可用，** 以及
  订阅配额。默认值仅供示例，不作保证。
  请参阅 [模型可用性](https://learn.microsoft.com/azure/ai-services/openai/concepts/models).
- 选择一个专用资源组，以便测试后删除。

```bash
az version
az login
az account show --query "{subscription:id,name:name}" -o table
az cognitiveservices usage list --location eastus2 -o table
```

默认位置：主区域 `eastus2`、辅助区域 `westus2`、嵌入区域 `francecentral`;
评分器默认使用主区域，除非提供 `graderLocation` 。
`--no-multi-region` 会跳过辅助帐户和嵌入帐户；不会跳过
评分器帐户。

即使 Search 为空，只要已预配就会产生费用。Container Apps 最小副本数、
存储冗余、Cosmos DB 请求/存储、模型令牌、Document Intelligence
调用和日志引入/存储都可能增加费用。不存在 **固定或经过验证的
月度总费用**. 请使用以下工具估算确切 SKU 的费用：
[Azure 定价计算器](https://azure.microsoft.com/pricing/calculator/) 并
在部署前配置预算。

### 部署模式

这些设置表示资源规模， **并非生产或 SLA 认证**:

| 模式 | 聊天 / mini / 嵌入 / 评分器容量单位 | 路由器副本数 | 前端副本数 | Search 层级 | 存储 |
|---|---|---|---|---|---|
| 最小 | 10 / 10 / 20 / 5 | 0–3 | 1–2 | basic，1 个副本 | Standard_LRS |
| 标准 | 20 / 15 / 30 / 15 | 1–3 | 1–2 | standard，1 个副本 | Standard_ZRS |
| 高级 | 40 / 30 / 60 / 30 | 1–10 | 1–5 | standard2，2 个副本 | Standard_GRS |

模型容量单位因模型/SKU 而异；不要将它们相加并视为通用 TPM
保证。Premium 不会启用具有区域冗余的 Container Apps：这需要
额外的网络设计。Basic Search 支持向量搜索，但受
服务限制约束；它并非天生与向量不兼容。

## 🚀 快速部署

请先查看 `azuredeploy.json` 和 `azuredeploy.parameters.json` 。以下命令
会 **创建会产生费用的 Azure 资源，**; 并非离线检查。

在存储库根目录中运行：

```bash
cd examples/retail-multiagent-arm-template
bash deploy.sh --help
bash deploy.sh -g retail-learning-rg -m minimal --no-multi-region
```

此脚本使用相对于脚本自身目录的路径，检查登录状态/工具/参数，
在资源组不存在时创建该资源组，验证部署、预配资源，并
显示非机密输出。无需也不会执行 `jq`、数据填充、机密检索或
部署后应用程序设置。

脚本的默认命令行值会覆盖参数文件中的对应值。要设置辅助
和第三级/区域等选项，请编辑参数文件；如果需要任意参数覆盖，请使用直接 CLI 部署：
。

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

预配可能需要 15–45 分钟或更长时间，也可能因区域配额或
模型生命周期限制而失败。不要盲目重试：先查看失败的操作。

## 配置选项

| 参数 | 模板中的默认值 | 含义 |
|---|---|---|
| `projectName` | 必需 (`retail` 在参数文件中) | 3–10 个小写字母/数字 |
| `location` | 资源组位置 | 主区域 (`eastus2` 在参数文件中) |
| `secondaryLocation` | `westus2` | Mini 模型帐户区域 |
| `tertiaryLocation` | `francecentral` | 嵌入帐户区域 |
| `graderLocation` | 主区域 | 独立评分器帐户区域 |
| `environmentName` | `dev` | `dev`, `staging`，或 `prod`；仅为名称，不是强化安全设置 |
| `deploymentMode` | `standard` | SKU/容量选择 |
| `enableMultiRegion` | `true` | 添加辅助帐户和嵌入帐户 |
| `enableMonitoring` | `true` | 添加 Insights/工作区和环境日志收集 |
| `enableSecurity` | `true` | 仅创建一个空的、启用了 RBAC 的保管库 |

容易引起误解的 `openAiApiVersion` 参数已移除：数据平面 API 版本
不会控制 ARM 资源版本或模型版本。模型名称/与版本的配对
位于 `variables.modelDeployments`中；请将它们与部署 SKU 一并检查。

## 验证预配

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

预期结果：部署状态为 `Succeeded`。如果失败，请检查操作错误
详细信息。仅查看资源列表并不能可靠地检查预配状态。

测试占位符 **根页面，**, 而不是不存在的智能体终结点：

```bash
ROUTER_URL=$(az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.outputs.routerUrl.value -o tsv)
curl --fail-with-body "$ROUTER_URL"
```

预期结果：HTTP 200 的 hello-world 页面， <strong>而不是聊天响应</strong>. HTTP 错误
不算验证成功。

若要测试实际的主模型推理 (（会产生费用）：):

```bash
OPENAI_ENDPOINT=$(az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.outputs.openAiEndpointPrimary.value -o tsv)
OPENAI_NAME=$(az cognitiveservices account list -g "$RG" \
  --query "[?kind=='OpenAI' && contains(name, '-openai-primary-')].name | [0]" -o tsv)
OPENAI_KEY=$(az cognitiveservices account keys list -g "$RG" -n "$OPENAI_NAME" \
  --query key1 -o tsv)
curl --fail-with-body \
  "${OPENAI_ENDPOINT%/}/openai/deployments/gpt-4.1-chat/chat/completions?api-version=2024-10-21" \
  -H "Content-Type: application/json" -H "api-key: $OPENAI_KEY" \
  -d '{"messages":[{"role":"user","content":"Say hello"}],"max_tokens":20}'
unset OPENAI_KEY
```

预期结果：包含 `choices` 和 `usage`的 JSON。部署名称为
`gpt-4.1-chat`，而不是底层模型名称 `gpt-4.1`.

## 🔧 部署后：后续步骤

这是一个 <strong>开发待办事项</strong>, 而不是已完成的练习：

1. 实现经过身份验证的客户/库存智能体和路由器契约。
2. 实现前端并验证其配置。
3. 创建并填充搜索索引，其维度/配置文件应与
   嵌入模型相匹配，并处理文档失败和更新。
4. 创建注册表并配置映像拉取标识/权限。
5. 构建并推送实际映像。测试前，应更改 Container App 的入口端口和探测设置，使其
   与这些映像相匹配；此处的端口 80 属于占位符。
6. 配置机密或托管标识，以及范围受限的数据平面角色。不要
   引用虚构的机密名称：此模板不会创建任何应用程序机密。
7. 为应用程序添加检测、配置警报、测试故障/恢复，并使用有代表性的真实样本和人工审核来评估
   结果。

有关设计边界，请参阅 [架构蓝图](../retail-scenario.md) 。

## 故障排除和安全边界

- **模型不可用:** 请检查模型/版本、/SKU、区域和订阅配额；
  脚本不会预先检查模型目录。
- **监视已禁用:** 环境日志目标是 `none`，而不是
  无效的空 Log Analytics 配置。
- **仅有占位符:** `/chat`，智能体评估和文件引入均未实现。
- **网络/和标识:** 已启用公共终结点和本地身份验证。
  仅启用 Key Vault RBAC 并不会创建角色分配或标识。
- **生产环境:** 应添加身份验证、范围受限的标识、机密管理、
  适当的专用网络、可用性设计和运维测试。
  仅有多区域模型帐户并不能提供故障转移。

## 清理

此处没有 AZD 项目； `azd down` 不是清理命令。
确认该资源组中仅包含用于学习的资源后：

```bash
az group delete --name retail-learning-rg --yes
az group exists --name retail-learning-rg
```

删除完成后的预期结果： `false`。Key Vault 和 Cognitive Services
已软删除的资源可能会保留名称；清除它们需要适当的权限。
请在 Cost Management 中检查延迟产生的使用费用。

[报告问题](https://github.com/microsoft/AZD-for-beginners/issues) ·
[Azure AI Search](https://learn.microsoft.com/azure/search/) ·
[Container Apps](https://learn.microsoft.com/azure/container-apps/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->