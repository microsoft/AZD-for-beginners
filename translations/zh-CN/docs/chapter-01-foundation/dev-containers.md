# 面向 azd 的开发容器与 GitHub Codespaces

**章节导航:**
- **📚 课程主页**: [AZD 初学者指南](../../README.md)
- **📖 当前章节**: 第 1 章 - 基础与快速入门
- **⬅️ 上一章**: [自带应用](bring-your-own-app.md)
- **🚀 下一章**: [第 2 章：AI 优先开发](../chapter-02-ai-development/README.md)

> 命令和配置审查目标： `azd 1.37.2` (2026 年 11 月)。本次审查未执行容器构建或 Azure 部署。

## 简介

在每台机器上安装 azd、适用的语言运行时、Docker 和 Azure CLI 是件麻烦事，也是教程“在我的机器上能运行”却无法在其他人机器上运行的首要原因。一个 <strong>开发容器</strong> 通过在文件中描述整套工具链来解决这个问题。任何人在 VS Code 或 GitHub Codespaces 中打开项目，都能获得完全相同的环境，并且已安装 azd。本课将展示如何添加开发容器。

## 学习目标

完成本课后，你将能够：
- 了解什么是开发容器，以及它为何有助于使用 azd
- 向项目添加一个最简的 `.devcontainer/devcontainer.json` 文件
- 通过开发容器功能包含 azd、Azure CLI 和 Docker <em>功能</em>
- 在 GitHub Codespaces 或 VS Code 中打开项目

## 学习成果

完成本课后，你将能够：
- 为 azd 项目编写 `devcontainer.json` 配置文件
- 无需手动安装即可添加 azd 和 Azure 工具
- 在容器或 Codespace 内运行 `azd up` 命令

---

## 什么是开发容器？

开发容器是一种基于 Docker 的开发环境，由存储库中的一个 `.devcontainer/devcontainer.json` 文件定义。打开项目时：

- **VS Code** (会借助 Dev Containers 扩展) 构建容器并连接到容器。
- **GitHub Codespaces** 会在云端构建相同的容器，并提供基于浏览器的编辑器。

无论采用哪种方式，每位贡献者使用的工具都完全相同——无需再排查“你安装 azd 了吗？”之类的问题。

```mermaid
graph LR
    Repo[Your Repo<br/>+ devcontainer.json] --> VSCode[VS Code<br/>Dev Containers]
    Repo --> Codespaces[GitHub<br/>Codespaces]
    VSCode --> Env[Identical environment:<br/>azd + az + Docker]
    Codespaces --> Env
```

---

## 步骤 1：创建 devcontainer 文件

在项目根目录中创建 `.devcontainer/devcontainer.json` 文件：

```json
{
  "name": "azd-project",
  "image": "mcr.microsoft.com/devcontainers/base:bookworm",
  "features": {
    "ghcr.io/devcontainers/features/azure-cli:1": {},
    "ghcr.io/azure/azure-dev/azd:0": { "version": "1.40.2" },
    "ghcr.io/devcontainers/features/docker-in-docker:2": {},
    "ghcr.io/devcontainers/features/node:1": {}
  },
  "customizations": {
    "vscode": {
      "extensions": [
        "ms-azuretools.azure-dev",
        "ms-azuretools.vscode-bicep"
      ]
    }
  },
  "forwardPorts": [3000],
  "postCreateCommand": "azd version"
}
```

各部分的作用：

| 键 | 用途 |
|-----|---------|
| `image` | 容器的基础操作系统 |
| `features` | 预先构建的安装程序——此处包括：Azure CLI、 **azd**, Docker 和 Node.js |
| `customizations.vscode.extensions` | 自动安装 azd 和 Bicep 的 VS Code 扩展 |
| `forwardPorts` | 将应用的端口公开给浏览器 |
| `postCreateCommand` | 在容器构建完成后运行一次 (此处用于进行健全性检查) |

> 功能版本 (`azd:0`) 与已安装的 CLI 版本并不相同。将功能的 `version` 选项 `"1.40.2"` 设为相应值以固定 CLI 版本；不要使用 CLI 版本作为功能标签。此固定版本于 2026 年 12 月 10 日更新；上文的 11 月审查记录仍是历史信息。

课程存储库使用已发布的 Python 3.15/Debian Bookworm 开发
映像和 Node.js 26 LTS。应用映像已单独测试；
这并不代表完整的 Codespaces 或 Dev Containers 功能构建已通过验证。

---

## 步骤 2：使功能与应用所用语言相匹配

将 `node` 功能替换为应用所用语言对应的功能：

```jsonc
// Python project
"ghcr.io/devcontainers/features/python:1": {},

// .NET project
"ghcr.io/devcontainers/features/dotnet:2": {},

// Java project
"ghcr.io/devcontainers/features/java:1": {},

// Go project
"ghcr.io/devcontainers/features/go:1": {}
```

在本地构建映像时保留 `docker-in-docker` 。配置远程 ACR 构建 (`docker.remoteBuild: true`) 也是一种选择；仅凭主机类型并不总是意味着必须使用本地 Docker。

---

## 步骤 3：打开项目

**在 VS Code 中:**
1. 安装 **Dev Containers** 扩展。
2. 打开项目文件夹。
3. 出现提示时，点击 <strong>在容器中重新打开</strong> ， (或者运行 *Dev Containers: Reopen in Container*).

**在 GitHub Codespaces 中:**
1. 将存储库推送到 GitHub。
2. 点击 **Code → Codespaces → Create codespace on main**.
3. 等待容器构建完成——此时 azd 已可在终端中使用。

如果存储库的创建后命令因
TLS 握手失败而无法下载 Python 软件包，请先检查网络并遵循组织的相关指引。
如果你信任并获准使用清华 PyPI 公共镜像，可以
在容器终端中重试一次该命令，而无需更改容器
配置：

```bash
PIP_INDEX_URL=https://pypi.tuna.tsinghua.edu.cn/simple pip3 install --user -r requirements-dev.txt && azd version && az --version
```

这会将软件包请求发送到该第三方镜像，并保持启用 TLS
验证。这是可自行选择的解决方法，并非必需。

---

## 步骤 4：在容器内进行部署

容器中已预装 azd，因此常规工作流程可以直接使用：

```bash
azd auth login --use-device-code   # device code is handy inside Codespaces
azd up
```

> **为什么 `--use-device-code`?** 在远程容器或 Codespace 中，没有本地浏览器可供重定向，因此设备代码登录是可靠的方式。你需要将代码粘贴到浏览器标签页中以完成登录。

---

## 常见问题

| 问题 | 解决方法 |
|---------|-----|
| `azd up` 无法构建映像 | 添加 `docker-in-docker` 功能 |
| 在 Codespaces 中浏览器登录卡住 | 使用 `azd auth login --use-device-code` |
| 团队成员使用的工具不一致 | 通过 azd 功能的 `version` 选项固定 CLI 版本，并固定语言运行时版本 |
| 无法在浏览器中访问应用 | 将端口添加到 `forwardPorts` |

---

## 摘要

- 开发容器能让每个人使用的 azd 工具链都可复现。
- 通过开发容器 *功能添加 azd、Azure CLI 和 Docker*.
- 让语言功能与应用相匹配，并在容器主机上保留 `docker-in-docker` 配置。
- 在 Codespaces 内运行时，使用设备代码登录。

---

## 🔗 导航

| 方向 | 资源 |
|-----------|----------|
| <strong>上一章</strong> | [自带应用](bring-your-own-app.md) |
| <strong>章节主页</strong> | [第 1 章：基础与快速入门](README.md) |
| <strong>下一章</strong> | [第 2 章：AI 优先开发](../chapter-02-ai-development/README.md) |

## 📖 相关资源

- [安装与设置](installation.md)
- [命令速查表](../../resources/cheat-sheet.md)
- [Dev Containers 官方规范](https://containers.dev/)
- [azd Dev Container 功能](https://github.com/Azure/azure-dev/tree/main/ext/devcontainer)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->