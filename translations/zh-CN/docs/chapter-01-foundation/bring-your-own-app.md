# 自带应用：为现有项目添加 azd

**章节导航:**
- **📚 课程主页**: [AZD 入门](../../README.md)
- **📖 当前章节**: 第 1 章：基础与快速入门
- **⬅上一节**: [你的第一个项目](first-project.md)
- **➡下一节**: [开发容器与 Codespaces](dev-containers.md)

> 命令和配置审查目标： `azd 1.37.2` (2026 年 11 月)。生成的文件取决于检测到的应用；本次审查未执行 Azure 部署。

## 简介

在 [你的第一个项目](first-project.md) 中，你从模板开始部署了一个应用。但大多数时候，你已经 <em>有</em> 一个应用，例如 Node.js API、Python Flask 服务或 .NET Web 应用，存放在本机的某个文件夹中。本课将介绍如何为现有代码添加 azd，以便使用 `azd up`进行部署，无需模板。

## 学习目标

完成本课后，你将：
- 了解启动 azd 项目的三种方式
- 在现有代码库中运行 `azd init` 命令
- 了解 `azure.yaml` 和 `infra/` 文件夹对应用的作用
- 知道何时让 azd 生成基础设施，何时自行编写
- 使用以下命令将现有应用部署到 Azure： `azd up`

## 学习成果

完成本课后，你将能够：
- 在已有项目中初始化 azd
- 读取和编辑基本的 `azure.yaml` 文件
- 使用以下命令生成初始基础设施： `azd infra generate`
- 为应用选择合适的 Azure 托管服务
- 部署并清理自己的应用

---

## 启动 azd 项目的三种方式

| 起点 | 命令 | 适用场景 |
|----------------|---------|-------------|
| <strong>从模板开始</strong> | `azd init --template <name> .` (空目录) | 学习，或基于经过验证的示例启动新应用 |
| <strong>从现有代码开始</strong> | `azd init` (在项目文件夹中) | 已有应用并希望部署 |
| **从 Git 仓库开始** | `azd init --from-code` (在克隆的仓库中) | 为现有仓库采用 azd |

你已经练习过第一种方式。本课介绍第二种，即实际工作中最常见的场景。

---

## 第 1 步：在项目中运行 `azd init` 命令

打开终端， <strong>进入现有项目文件夹</strong> 并运行：

```bash
cd my-existing-app
azd init
```

azd 会询问你希望如何初始化。请选择：

```
? How do you want to initialize your app?
> Use code in the current directory
  Select a template
```

选择 **"使用当前目录中的代码."** 随后，azd 会扫描文件夹，检测使用的语言和框架，并建议一个托管服务。

### azd 会检测什么

azd 会查找应用特征，例如 `package.json`, `requirements.txt`, `pom.xml`, `*.csproj`或 `Dockerfile`。从代码初始化的流程并不是适用于所有受支持部署目标的通用托管服务选择向导：

| 你的应用 | 可能检测到的托管服务 |
|----------|----------------------|
| 受支持的 Node.js / Python / .NET Web 应用 | 通常是 Azure Container Apps；请检查生成的定义 |
| 容器化应用 (`Dockerfile`) | Azure Container Apps |
| 函数应用或 Static Web Apps 项目 | 如果从代码初始化不支持你的项目结构，请使用匹配的模板，或自行编写 `azure.yaml` 和基础设施 |

确认检测到的服务(一个或多个)后，azd 会搭建所需的文件。

---

## 第 2 步：了解 azd 创建的内容

初始化后，检查 `azure.yaml`。生成基础设施的流程可能会在你运行 `azd infra generate`之前保持基础设施隐式定义；不要假定 `infra/` 已经存在：

```
my-existing-app/
├── azure.yaml          # ← NEW: tells azd what to deploy and where
├── infra/              # Materialized with azd infra generate when using implicit infrastructure
│   ├── main.bicep
│   └── main.parameters.json
├── src/ (your code)    # unchanged
└── ...                 # your existing files, untouched
```

### `azure.yaml` — 项目定义

这是 azd 项目的核心。下面的 **App Service 定义示例** 需要匹配的 App Service 基础设施；不要仅据此更改生成的 Container Apps 托管服务而不更改基础设施：

```yaml
# azure.yaml
name: my-existing-app
services:
  web:
    project: ./src           # path to your app code
    language: js             # js | python | dotnet | java
    host: appservice         # appservice | containerapp | function | staticwebapp
```

其中， `services` 块是关键部分：每个条目都将一个代码文件夹映射到一个 Azure 托管服务。如果应用同时包含前端和 API，就会有两个服务。

### `infra/` — 以代码形式定义的 Azure 资源

其中， `infra/` 文件夹包含定义应用所需 Azure 资源的 Bicep 文件 (例如 App Service、数据库等)。你不必手动编写这些文件，azd 会生成一个可用的起点。你 <em>可以</em> 稍后编辑这些文件，以添加资源或加强安全性 (详见 [第 4 章](../chapter-04-infrastructure/README.md)).

> **提示:** 想在部署前查看或自定义生成的基础设施吗？运行 `azd infra generate` (也可使用 `azd infra synth`) 将 IaC 写入磁盘，以便查看并进行版本控制。

---

## 第 3 步：设置必需的配置

如果应用需要设置或机密 (例如连接字符串或 API 密钥)，不要将其硬编码。请使用环境值：

```bash
# Create an environment
azd env new dev

# Set a non-secret value
azd env set API_VERSION 1.0.0
```

这只会存储一个本地值。要使其影响应用，必须在基础设施参数、受支持的服务设置或钩子中显式使用该值；设置任意变量并不会配置已部署的运行时。

对于真实机密，请将其存储在 Key Vault 中，并从基础设施中引用，参见 [第 3 章：配置与身份验证](../chapter-03-configuration/authsecurity.md).

---

## 第 4 步：部署

现在使用你已经熟悉的同一套工作流：

```bash
# Authenticate (required for azd)
azd auth login

# Preview the resources that will be created
azd provision --preview

# Provision infrastructure and deploy your code
azd up
```

完成后，azd 会输出应用的 URL。像验证其他 azd 应用一样进行验证：

```bash
azd show           # show endpoints
azd monitor --logs # check logs if needed
```

---

## 常见的初次使用问题

| 现象 | 可能原因 | 解决方法 |
|---------|--------------|-----|
| azd 未检测到我的应用 | 缺少清单文件 (例如 `package.json`) | 添加清单文件，或在以下命令执行期间手动选择托管服务： `azd init` |
| 构建在执行以下命令时失败： `azd up` | 应用需要构建步骤 | 配置应用的包脚本或服务的 `prepackage` 钩子；使用 `dist` 指定部署输出，而不是 `buildCommand`/`outputPath` |
| 应用启动但返回错误 | 缺少配置/机密 | 将值接入运行时应用设置或 Key Vault 引用；仅使用 `azd env set` 是不够的 |
| 选择了错误的托管服务 | 自动检测结果不符合需求 | 同时更改 `host:` 和相应的基础设施，或选择匹配的模板 |

更多信息请参见 [第 7 章：故障排除](../chapter-07-troubleshooting/README.md).

---

## 清理

```bash
azd down --force --purge
```

---

## 总结

- `azd init` → **"使用当前目录中的代码"** 可为已有应用添加 azd。
- `azure.yaml` 将代码文件夹映射到 Azure 托管服务； `infra/` 使用 Bicep 定义资源。
- `azd infra generate` 可让你查看或自定义生成的基础设施。
- 初始化后，现有应用使用的 `azd up` / `azd down` 工作流与基于模板的应用完全相同。

---

## 🔗 导航

| 方向 | 课程 |
|-----------|--------|
| <strong>上一节</strong> | [你的第一个项目](first-project.md) |
| <strong>下一节</strong> | [开发容器与 Codespaces](dev-containers.md) |

## 📖 相关资源

- [AZD 基础](azd-basics.md)
- [第 4 章：基础设施即代码](../chapter-04-infrastructure/README.md)
- [配置与身份验证](../chapter-03-configuration/authsecurity.md)
- [命令速查表](../../resources/cheat-sheet.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->