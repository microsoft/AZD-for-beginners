# 第 1 章：基础与快速入门

**📚 课程**: [面向初学者的 AZD](../../README.md) | **⏱️ 时长**: 75–120 分钟（包括首次部署）；额外练习需要更长时间 | **⭐ 难度**: 初级

---

## 概述

本章介绍 Azure Developer CLI (azd) 的基础知识。你将学习核心概念、安装工具，并将你的第一个应用程序部署到 Azure。

> **审查范围:** 本章中的命令已于 `azd 1.37.2` 11 月进行审核。
> 单独的 [12 月示例验证](../../examples/VALIDATION.md) 使用
> `azd 1.40.2` 并包含部分实时 Azure 检查，而非对每个课程片段都进行检查。

## 学习目标

完成本章后，你将能够：
- 了解 Azure Developer CLI 是什么，以及它与 Azure CLI 有何不同
- 在你的平台上安装并配置 AZD
- 使用 `azd up`
- 清理资源： `azd down`

---

## 📚 课程

| # | 课程 | 说明 | 时长 |
|---|--------|-------------|------|
| 1 | [AZD 基础知识](azd-basics.md) | 核心概念、术语和项目结构 | 15 分钟 |
| 2 | [安装与设置](installation.md) | 针对不同平台的安装指南 | 10 分钟 |
| 3 | [你的第一个项目](first-project.md) | 实战：将 Web 应用部署到 Azure | 20 分钟 |
| 4 | [使用你自己的应用](bring-your-own-app.md) | 将 azd 添加到你已有的项目中 | 15 分钟 |
| 5 | [开发容器与 Codespaces](dev-containers.md) | 使用开发容器创建可复现的 azd 环境 | 15 分钟 |

---

## ✅ 从这里开始：验证你的设置

开始之前，请确认本地计算机已准备就绪，可以使用第 1 章模板：

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

如果脚本提示缺少工具，请先安装这些工具，然后再继续本章。

---

## 🚀 快速入门

在 Docker 运行时，从仓库根目录运行以下 Bash 命令。请使用
维护中的本地 Flask 示例；较早的 todo 模板已归档。

```bash
# Check installation
azd version

# Authenticate for AZD
# Optional: az login if you plan to run Azure CLI commands directly
azd auth login

# Review and deploy the local sample
cd examples/container-app/simple-flask-api
azd up

# Verify before cleanup
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"

# Review the selected environment before confirming removal
azd down
```

预期的健康检查响应：HTTP 200，且 `"status": "healthy"`。请参阅
[示例指南](../../../../examples/container-app/simple-flask-api) 以执行 CRUD 检查。
请在 Azure 中确认资源已移除；不要默认使用强制删除或清除操作。

---

## ✅ 成功标准

完成本章后，你应该能够：

```bash
azd version              # Shows installed version
azd env list             # Lists the initialized environment
azd up                   # Deploys to Azure
azd show                 # Displays running app URL
azd down                 # Review and remove the selected environment
```

---

## 🔗 导航

| 方向 | 章节 |
|-----------|---------|
| <strong>下一章</strong> | [第 2 章：AI 优先开发](../chapter-02-ai-development/README.md) |
| <strong>跳转至</strong> | [第 3 章：配置](../chapter-03-configuration/README.md) |

---

## 📖 相关资源

- [命令速查表](../../resources/cheat-sheet.md)
- [常见问题](../../resources/faq.md)
- [术语表](../../resources/glossary.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->