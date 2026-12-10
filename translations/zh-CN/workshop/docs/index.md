# 面向 AI 开发者的 AZD 工作坊

> 来源指南已于 2026 年 11 月 4 日对照 AZD 1.37.2 进行审核。截图仅供参考；服务可用性、门户标签和模板默认值可能会发生变化。

> [!IMPORTANT]  
> **本工作坊配有一份工作坊指南，可在本地浏览器中预览。要开始，请在 GitHub Codespaces、开发容器或安装了 MkDocs 的本地克隆中打开该仓库，然后等待 VS Code 终端处于活动状态并输入：**  
> 在课程仓库根目录下，安装 `requirements-dev.txt`，然后在前台运行 `python -m mkdocs serve --config-file workshop/mkdocs.yml`。
> **你应该会看到一个弹出对话框，提示在浏览器中打开预览页面。**

欢迎参加这个动手实践工作坊，学习 Azure Developer CLI (AZD)，重点了解 AI 应用部署。本工作坊通过 3 个步骤，帮助你深入了解 AZD 模板的实际应用：

1. <strong>探索</strong> - 找到适合你的模板。
1. <strong>部署</strong> - 部署并验证其是否正常运行
1. <strong>自定义</strong> - 修改并迭代，让它成为你的专属模板！

在本工作坊中，你还将了解核心开发工具和工作流，帮助你简化端到端的开发历程。

| | | 
|:---|:---|
| **📚 课程主页**| [AZD 初学者指南](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md)|
| **📖 文档** | [开始使用 AI 模板](https://learn.microsoft.com/en-us/azure/ai-foundry/how-to/develop/ai-template-get-started)|
| **🛠️AI 模板** | [Microsoft Foundry 模板](https://ai.azure.com/templates) |
|**🚀 后续步骤** | [接受挑战](instructions/7-Wrap-up.md#4-workshop-challenge) |
| | |

## 工作坊概览

**时长：**3-4 小时  
<strong>级别：</strong>初级到中级  
<strong>先决条件：</strong>熟悉 Azure、AI 概念、VS Code 和命令行工具。

这是一个动手实践工作坊，你将通过实际操作来学习。完成练习后，我们建议你学习《AZD 初学者指南》课程，以继续学习安全性和提高工作效率的最佳实践。

| 时间| 模块  | 目标 |
|:---|:---|:---|
| 15 分钟 | 简介 | 介绍背景，了解目标 |
| 30 分钟 | 选择 AI 模板 | 探索选项并选择入门模板 | 
| 30 分钟 | 验证 AI 模板 | 将默认解决方案部署到 Azure |
| 30 分钟 | 剖析 AI 模板 | 探索结构和配置 |
| 30 分钟 | 配置 AI 模板 | 启用并试用可用功能 |
| 30 分钟 | 自定义 AI 模板 | 根据你的需求调整模板 |
| 30 分钟 | 拆除基础设施 | 清理并释放资源 |
| 15 分钟 | 总结与后续步骤 | 学习资源、工作坊挑战 |
| | |

## 你将学到什么

可以把 AZD 模板看作一个学习沙盒，用于探索在 Microsoft Foundry 上进行端到端开发的各种功能和工具。完成本工作坊后，你应该能直观地了解这一背景下的各种工具和概念。

| 概念  | 目标 |
|:---|:---|
| **Azure Developer CLI** | 了解工具命令和工作流|
| **AZD 模板**| 了解项目结构和配置|
| **Azure AI Agent**| 预配并部署 Microsoft Foundry 项目  |
| **Azure AI Search**| 启用智能体上下文工程 |
| <strong>可观测性</strong>| 探索跟踪、监控和评估 |
| <strong>红队测试</strong>| 探索对抗性测试和缓解措施 |
| | |

## 工作坊模块

准备好开始了吗？浏览以下工作坊模块：

- [模块 1：选择 AI 模板](instructions/1-Select-AI-Template.md)
- [模块 2：验证 AI 模板](instructions/2-Validate-AI-Template.md) 
- [模块 3：剖析 AI 模板](instructions/3-Deconstruct-AI-Template.md)
- [模块 4：配置 AI 模板](instructions/4-Configure-AI-Template.md)
- [模块 5：自定义 AI 模板](instructions/5-Customize-AI-Template.md)
- [模块 6：拆除基础设施](instructions/6-Teardown-Infrastructure.md)
- [模块 7：总结与后续步骤](instructions/7-Wrap-up.md)

## 有反馈意见？

在此仓库中提交问题（添加标签 `Workshop`），或加入我们的 [Discord](https://aka.ms/foundry/discord)，并在 `#get-help` 频道发帖

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->