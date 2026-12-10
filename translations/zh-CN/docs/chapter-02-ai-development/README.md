# 第 2 章：AI 优先开发

**📚 课程**: [AZD 初学者指南](../../README.md) | **⏱️ 时长**: 4-5 小时（含研讨会） | **⭐ 难度**: 中级

---

## 概述

本章重点介绍如何使用 Azure Developer CLI 和 Microsoft Foundry 服务部署 AI 应用。内容涵盖从简单的 AI 聊天应用到配备工具的智能代理。

> **Foundry GA 更新 (2026-11-09):** 该 `microsoft.foundry` 1.0 捆绑包已 [正式发布](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)。请使用 `azd >= 1.37.0`；评估仍需单独安装。 [托管代理演练](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) 介绍如何使用 Agent Inspector 在本地测试，以及如何将代码部署到远程环境。这是文档审查，并非实时部署验证；可选预览功能仍保持各自的状态。

## 学习目标

完成本章后，你将能够：
- 使用预构建的 AZD 模板部署 AI 应用
- 了解 Microsoft Foundry 与 AZD 的集成
- 安装 GA 捆绑包，在本地测试托管代理，然后再将其源代码部署到 Foundry
- 查看 `azure.yaml`、评估资源，以及新建项目与复用项目的清理方式
- 使用工具配置和自定义 AI 代理
- 部署 RAG (检索增强生成) 应用

---

## 📚 课程

| # | 课程 | 说明 | 时长 |
|---|--------|-------------|------|
| 1 | [Microsoft Foundry 集成](microsoft-foundry-integration.md) | GA 捆绑包、托管代理从本地到云端的工作流，以及评估 | 60 分钟 |
| 2 | [AI 代理指南](agents.md) | 部署配备工具的智能代理 | 45 分钟 |
| 3 | [AI 模型部署](ai-model-deployment.md) | 部署和配置 AI 模型 | 30 分钟 |
| 4 | [AI 研讨会实验](ai-workshop-lab.md) | 动手实践：探索模板并规划转换 | 2-3 小时 |

---

## 🚀 快速入门

在新的空目录中选择一个选项。末尾的 `.` 会初始化当前目录；否则 AZD 可以创建子目录，而不会更改 shell 的工作目录。

对于 **GA 托管代理代码部署路径，**, 请从 [分步演练](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)开始。此流程需要 AZD 1.37.0 或更高版本、当前版本的 uv、Python 3.13 或更高版本、Foundry 权限和模型配额。以下完整应用模板是其他选择，并非该演练的前置条件。

```bash
# Option 1: RAG Chat Application
azd init --template azure-search-openai-demo .
azd up

# Option 2: AI Agents
azd init --template get-started-with-ai-agents .
azd up

# Option 3: Quick Chat App
azd init --template openai-chat-app-quickstart .
azd up
```

---

## 🤖 精选 AI 模板

| 模板 | 说明 | 服务 |
|----------|-------------|----------|
| [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) | 带引用的 RAG 聊天 | OpenAI + AI Search |
| [get-started-with-ai-agents](https://github.com/Azure-Samples/get-started-with-ai-agents) | 配备工具的 AI 代理 | AI Agent Service |
| [openai-chat-app-quickstart](https://github.com/Azure-Samples/openai-chat-app-quickstart) | 基础 AI 聊天 | OpenAI + Container Apps |

---

## 💰 成本提示

这些只是示意性范围，并非报价或上限；模型流量、Search/计算 SKU、区域和可选功能都可能导致费用超出这些范围。预配资源前，请查看所选示例当前的定价指南。

| 环境 | 预计每月费用 |
|-------------|----------------------|
| 开发 | $80-150 |
| 预发布 | $150-300 |
| 生产 | $300-3,500+ |

**清理:** 请先查看 `azd down` 再确认：对于新建的 Foundry 项目，这会删除资源组及其中的所有内容。对于复用的 Foundry 项目，则会保留该项目和代理资源；请按照 [演练中的清理指南](microsoft-foundry-integration.md#7-clean-up-deliberately) 单独删除不需要的资源。

---

## 🔗 导航

| 方向 | 章节 |
|-----------|---------|
| <strong>上一章</strong> | [第 1 章：基础](../chapter-01-foundation/README.md) |
| <strong>下一章</strong> | [第 3 章：配置](../chapter-03-configuration/README.md) |
| <strong>跳转到</strong> | [第 8 章：生产模式](../chapter-08-production/README.md) |

---

## 📖 相关资源

- [AI 故障排除](../chapter-07-troubleshooting/ai-troubleshooting.md)
- [生产环境 AI 实践](../chapter-08-production/production-ai-practices.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->