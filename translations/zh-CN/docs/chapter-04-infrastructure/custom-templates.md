# 编写你自己的 azd 模板

**章节导航:**
- **📚 课程主页**: [AZD 入门](../../README.md)
- **📖 当前章节**: 第 4 章 - 基础设施即代码与部署
- **⬅上一章**: [部署指南](deployment-guide.md)
- **🚀 下一章**: [第 5 章：多智能体解决方案](../chapter-05-multi-agent/README.md)

> 审阅基准 `azd 1.37.2` (2026 年 11 月)。这是一份 <strong>带有部分文件的编写教程</strong>, 并非完整模板：你必须提供应用程序代码，并 `modules/web.bicep` 提供其环境、容器注册表、Container App 和输出，然后才能进行部署。本次审阅未执行 Azure 资源预配。

## 简介

到目前为止，你已经 <em>使用过</em> 带有 `azd init --template <name>`的模板。但当你有了团队喜欢的项目布局——比如一个配有 Cosmos DB 和适当监控的 Container App——你可能会想把它变成自己的可复用模板。模板其实就是一个具有可预测结构、azd 知道如何读取的 Git 存储库。本课将介绍如何从头构建模板、测试它，并 (可选地) 将其发布到社区库。

## 学习目标

完成本课后，你将能够：
- 了解一个文件夹成为“azd 模板”需要具备什么
- 了解必需的文件和文件夹布局
- 添加一个 `azure.yaml` 和 `infra/` 供他人复用
- 在分享前于本地测试模板
- 发布模板并 (可选地) 将其提交到 Awesome AZD

## 学习成果

完成本课后，你将能够：
- 搭建新的模板存储库框架
- 参数化基础设施，使其能在任何订阅中使用
- 使用 `azd init` 和 `azd up`
- 添加社区库所需的元数据

---

## 模板究竟是什么？

azd 模板是一个 **Git 存储库** 至少包含以下内容：

| 文件 / 文件夹 | 用途 | 是否必需？ |
|---------------|---------|-----------|
| `azure.yaml` | 描述服务、主机和基础设施提供程序 | ✅ 是 |
| `infra/` | Bicep 或 Terraform 资源预配定义 | 此显式 IaC 示例需要；生成基础设施的项目可以省略 |
| `src/` (或你的代码) | azd 部署的应用程序代码 | 基于源代码的服务必需；并非所有模板都包含应用程序代码 |
| `README.md` | 如何使用模板 | ✅ 强烈推荐 |
| `.azdo/` 或 `.github/` | CI/CD 管道定义 | 可选 |
| `.devcontainer/` | 可复现的开发环境 | 可选 |
| `azure.yaml` `metadata` | 模板标识信息/遥测信息 | 建议提供；发布 Git 存储库并不要求提供 |

这里没有什么魔法：运行 `azd init --template you/your-repo`时，azd 会克隆存储库并读取 `azure.yaml`.

---

## 步骤 1：搭建存储库框架

手动创建文件夹结构，或从最简模板开始并进行编辑：

```bash
mkdir my-azd-template && cd my-azd-template
git init

# Create the standard layout
mkdir -p src infra
```

典型的完整布局如下：

```
my-azd-template/
├── azure.yaml              # ← template definition
├── README.md               # ← how to use it
├── infra/
│   ├── main.bicep          # entry point
│   ├── main.parameters.json
│   └── modules/
│       └── web.bicep
├── src/
│   └── app/                # your application code
└── .github/
    └── workflows/
        └── azure-dev.yml   # optional CI/CD
```

---

## 步骤 2：编写 `azure.yaml`

这是模板的核心。它会告诉 azd 要部署什么以及如何部署：

```yaml
# azure.yaml
# yaml-language-server: $schema=https://raw.githubusercontent.com/Azure/azure-dev/main/schemas/v1.0/azure.yaml.json
name: my-azd-template
metadata:
  template: my-azd-template@1.0.0   # name@version — used by the gallery and telemetry
infra:
  provider: bicep                   # built-in alternative: terraform
  path: infra
services:
  web:
    project: ./src/app
    language: js                    # js | python | dotnet | java | go
    host: containerapp              # appservice | containerapp | function | aks | staticwebapp
```

> 这个 `metadata.template` 字段供图库遥测统计使用情况。请遵循 `name@version` 约定。

---

## 步骤 3：参数化基础设施

对于一个 <em>可复用的</em> 模板，最重要的规则是： **绝不要对名称、区域或特定订阅的值进行硬编码.** 使用参数和资源令牌模式，让同一个模板适用于任何人的订阅。

```bicep
// infra/main.bicep
targetScope = 'subscription'

@minLength(1)
@description('Primary location for all resources')
param location string

@minLength(1)
@maxLength(64)
@description('Name of the environment (used to generate resource names)')
param environmentName string

// Generate globally-unique, stable names from the environment + subscription
var resourceToken = uniqueString(subscription().id, environmentName, location)
var tags = { 'azd-env-name': environmentName }

resource rg 'Microsoft.Resources/resourceGroups@2021-04-01' = {
  name: 'rg-${environmentName}'
  location: location
  tags: tags
}

module web 'modules/web.bicep' = {
  name: 'web'
  scope: rg
  params: {
    name: 'app-${resourceToken}'
    location: location
    tags: tags
  }
}

output SERVICE_WEB_ENDPOINT_URL string = web.outputs.uri
```

以下两点让此模板适用于模板化使用：

1. **`azd-env-name` 标签** ——azd 使用它按环境跟踪和清理资源。
2. **`uniqueString(...)` 资源令牌** ——生成稳定的哈希后缀以减少冲突；但不能保证全局唯一。

缺失的 `modules/web.bicep` 必须接受 `name`, `location`，并且 `tags`预配 Container Apps 环境/注册表和应用，并使用 `azd-service-name: web`标记应用，并导出 `uri`。它还必须公开所选构建/部署流程 (所需的注册表值 `AZURE_CONTAINER_REGISTRY_ENDPOINT` 例如)来自根模块的输出。仅有终结点输出并不能配置服务发现、应用程序设置或注册表身份验证。

提供匹配的参数文件，以读取 azd 从环境中注入的值：

将以下内容保存为 `infra/main.parameters.json`:

```json
{
  "$schema": "https://schema.management.azure.com/schemas/2019-04-01/deploymentParameters.json#",
  "contentVersion": "1.0.0.0",
  "parameters": {
    "environmentName": { "value": "${AZURE_ENV_NAME}" },
    "location": { "value": "${AZURE_LOCATION}" }
  }
}
```

azd 会自动从当前环境替换 `${AZURE_ENV_NAME}` 和 `${AZURE_LOCATION}` 。

---

## 步骤 4：在本地测试模板

分享前，先验证模板在干净状态下能正常工作。

<strong>从本地文件夹进行测试</strong> (无需推送到 Git):

```bash
# From an empty directory, initialize using your local template path
mkdir /tmp/test-run && cd /tmp/test-run
azd init --template /path/to/my-azd-template .

# Provision + deploy end to end
azd auth login
azd up
```

<strong>然后测试拆除</strong>—优秀的模板应能彻底清理资源：

```bash
azd down --force --purge
```

如果 `azd down` 后仍有资源残留，请检查环境/资源组发现、外部/共享资源、权限、锁和清除保护。 `--purge` 不会删除本地 `.azure/` 状态。

> **提示:** 补齐所有缺失文件后，先运行 `azd provision --preview` 。由于钩子可能会执行产生副作用的命令，请在预览前检查钩子。预览并非价格估算，也不保证资源预配一定成功。

---

## 步骤 5：发布模板

将存储库推送到 GitHub (如果希望他人使用，请设为公开):

```bash
# Return to the SOURCE template folder, not /tmp/test-run.
# Review .gitignore and staged content; never commit .azure/ or secrets.
git add azure.yaml infra src README.md .gitignore
git commit -m "Add reusable azd template"
gh repo create my-azd-template --public --source=. --push
```

现在任何人都可以使用它：

```bash
azd init --template your-github-username/my-azd-template .
```

---

## 步骤 6 (可选)：提交到 Awesome AZD

这个 [Awesome AZD 图库](https://azure.github.io/awesome-azd/) 收录社区模板。若要被收录，你的存储库应包含：

- ✅ 清晰的 `README.md` ，其中包含前置条件、架构图和成本说明
- ✅ 可运行的 `azure.yaml` 以及 `metadata.template`
- ✅ 能在全新订阅中顺利完成资源预配的基础设施
- ✅ 一个 `LICENSE` 文件
- ✅ (推荐) 用于一键启动 Codespaces 的 `.devcontainer/` 配置

按照贡献指南，通过提交拉取请求将模板添加到图库的数据文件中；贡献指南位于 [Awesome AZD 存储库](https://github.com/Azure/awesome-azd).

---

## 常见问题

| 问题 | 解决方法 |
|---------|-----|
| 资源名称硬编码 | 使用 `uniqueString()` 资源令牌 |
| `azd down` 后仍有资源残留 | 为每个资源添加标签 (或资源组) 并使用 `azd-env-name` |
| 模板对你有效，对其他人却失败 | 移除订阅 ID、租户 ID，并避免假设特定区域 |
| 输出未连接到应用 | 匹配 `azd-service-name`/`resourceName` 以用于部署，并将输出显式映射到应用设置 |
| 图库提交被拒 | 添加 `README.md`, `LICENSE`，并且 `metadata.template` |

---

## 总结

- 模板就是一个 Git 存储库，其中包含 `azure.yaml`, `infra/`以及你的代码。
- 将所有内容参数化——名称、区域和 ID——确保它能在任何地方运行。
- 始终使用 `azd-env-name` 标记资源，这样 `azd down` 才能正常工作。
- 发布前使用 `azd init --template <local-path>` 在本地测试。
- 添加元数据和 README，然后提交到 Awesome AZD。

---

## 🔗 导航

| 方向 | 资源 |
|-----------|----------|
| <strong>上一章</strong> | [部署指南](deployment-guide.md) |
| <strong>章节主页</strong> | [第 4 章：基础设施即代码](README.md) |
| <strong>下一章</strong> | [第 5 章：多智能体解决方案](../chapter-05-multi-agent/README.md) |

## 📖 相关资源

- [预配资源](provisioning.md)
- [Awesome AZD 图库](https://azure.github.io/awesome-azd/)
- [azd 官方模板文档](https://learn.microsoft.com/azure/developer/azure-developer-cli/make-azd-compatible)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->