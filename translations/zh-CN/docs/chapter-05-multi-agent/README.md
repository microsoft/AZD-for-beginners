# 第 5 章：多智能体 AI 解决方案

**📚 课程**: [面向初学者的 AZD](../../README.md) | **⏱️ 时长**: 2-3 小时 | **⭐ 复杂度**: 高级

---

## 概述

本章介绍高级多智能体架构模式、智能体编排，以及生产环境部署所需的设计工作。

> **审查范围:** 本章的命令指南已根据 `azd 1.37.2`
> 于 11 月审查。 [12 月样例验证](../../examples/VALIDATION.md)
> 使用 `azd 1.40.2`；零售模型调用并不能证明多智能体应用可以正常运行。

## 学习目标

完成本章后，你将能够：
- 了解多智能体架构模式
- 部署协同工作的 AI 智能体系统
- 实现智能体间通信
- 在投入生产前确定实施和运维要求

---

## 📚 课程

| # | 课程 | 说明 | 时长 |
|---|--------|-------------|------|
| 1 | [多智能体基础](multi-agent-basics.md) | 动手实践：部署可运行的多智能体应用，使用 `azd up` | 45 分钟 |
| 2 | [协调模式](../chapter-06-pre-deployment/coordination-patterns.md) | 智能体编排策略 (将在第 6 章继续介绍) | 30 分钟 |
| 3 | [ARM 模板部署](../../examples/retail-multiagent-arm-template/README.md) | 基础设施框架和合成模型检查；不包含智能体应用 | 视计划而定 |

> **从第 1 课开始.** 这是本章中唯一一节可完整动手操作并可部署的课程。第 2 课位于第 6 章 (它与部署前规划共用)，而 [零售多智能体解决方案](../../examples/retail-scenario.md) 是一份架构蓝图——用于参考设计，而不是可通过一条命令运行的模板。

---

## 🚀 快速入门

```bash
# Option 1: Deploy the multi-agent template used in Lesson 1
azd init --template Azure-Samples/contoso-creative-writer .
azd up

# Option 2: Initialize a Foundry agent interactively with the GA bundle
azd ext install microsoft.foundry
azd ai agent init
azd up
```

> **哪种方法?** 使用 `azd init --template` 从可运行的示例开始。使用 `azd ai agent init` 进行交互式操作，或使用 `azd ai agent init --template <path-to-azure.yaml>` 采用当前的智能体项目。请参阅 [AZD AI CLI 参考](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) 了解版本要求和评估迁移信息。

请在不同的空文件夹中运行这些替代方案。GA Foundry 工作流要求 `azd >= 1.37.0`；其交互流程不会生成协调课程中的自定义 Service Bus 管道。如需本地测试、代码部署，以及清理新项目与复用项目，请按照 [托管智能体操作指南](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga).

---

## 🤖 多智能体架构

```mermaid
graph TD
    Orchestrator[Orchestrator Agent<br/>Routes requests, manages workflow] --> Customer[Customer Agent<br/>User queries, preferences]
    Orchestrator --> Inventory[Inventory Agent<br/>Stock levels, orders]
```

---

## 🎯 特色解决方案：零售多智能体

该 [零售多智能体解决方案](../../examples/retail-scenario.md) 提出了
以下架构；这些智能体并未通过其占位
容器实现：

- <strong>客户智能体</strong>: 处理用户交互和偏好
- <strong>库存智能体</strong>: 管理库存和订单处理
- <strong>编排器</strong>: 协调各智能体之间的工作
- <strong>共享记忆</strong>: 跨智能体上下文管理

### 使用的服务

| 服务 | 用途 |
|---------|---------|
| Microsoft Foundry 模型 | 语言理解 |
| Azure AI Search | 产品目录 |
| Cosmos DB | 智能体状态和记忆 |
| Container Apps | 智能体托管 |
| Application Insights | 监控 |

---

## 🔗 导航

| 方向 | 章节 |
|-----------|---------|
| <strong>上一章</strong> | [第 4 章：基础设施](../chapter-04-infrastructure/README.md) |
| <strong>下一章</strong> | [第 6 章：部署前准备](../chapter-06-pre-deployment/README.md) |

---

## 📖 相关资源

- [AI 智能体指南](../chapter-02-ai-development/agents.md)
- [生产环境 AI 实践](../chapter-08-production/production-ai-practices.md)
- [AI 故障排查](../chapter-07-troubleshooting/ai-troubleshooting.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->