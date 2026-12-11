# 第 4 章：基础设施即代码与部署

**📚 课程**: [AZD 初学者指南](../../README.md) | **⏱️ 时长**: 阅读需 2-3 小时；部署练习需额外安排时间 | **⭐ 复杂度**: 中级

---

## 概述

本章介绍使用 Azure Developer CLI 的 Bicep 模板基础设施即代码（IaC）模式、资源预配和部署策略。

> 命令和配置审查目标：`azd 1.37.2`（2026 年 11 月）。审查期间未运行实时 Azure 资源预配。

## 学习目标

完成本章后，你将能够：
- 理解 Bicep 模板结构和语法
- 使用 `azd provision` 预配 Azure 资源
- 使用 `azd deploy` 部署应用程序
- 实施蓝绿部署和滚动部署策略

---

## 📚 课程

| # | 课程 | 说明 | 时间 |
|---|--------|-------------|------|
| 1 | [预配资源](provisioning.md) | 使用 AZD 管理 Azure 资源 | 45 分钟 |
| 2 | [部署指南](deployment-guide.md) | 应用程序部署策略 | 45 分钟 |
| 3 | [编写自己的模板](custom-templates.md) | 构建并发布可重复使用的 azd 模板 | 30 分钟 |

---

## 🚀 快速入门

```bash
# Initialize from template
mkdir infrastructure-practice
cd infrastructure-practice
azd init --template todo-nodejs-mongo .
azd auth login

# Preview what will be created
azd provision --preview

# Provision infrastructure only
azd provision

# Deploy code only
azd deploy

# Or both together
azd up
```

---

## 📁 AZD 项目结构

```
my-project/
├── azure.yaml            # ← Project definition
├── infra/                # ← Infrastructure as Code
│   ├── main.bicep        # Entry point
│   ├── main.parameters.json
│   └── modules/          # Reusable components
│       ├── web.bicep
│       └── database.bicep
└── src/                  # Application code
    └── api/
```

---

## 🔧 基本命令

| 命令 | 说明 |
|---------|-------------|
| `azd init` | 初始化项目 |
| `azd provision` | 创建 Azure 资源 |
| `azd deploy` | 部署应用程序代码 |
| `azd up` | 预配 + 部署 |
| `azd down` | 删除所有资源 |

---

## 🔗 导航

| 方向 | 章节 |
|-----------|---------|
| <strong>上一章</strong> | [第 3 章：配置](../chapter-03-configuration/README.md) |
| <strong>下一章</strong> | [第 5 章：多智能体解决方案](../chapter-05-multi-agent/README.md) |

---

## 📖 相关资源

- [部署前检查](../chapter-06-pre-deployment/README.md)
- [容器应用示例](../../examples/container-app/README.md)
- [数据库应用示例](../../examples/database-app/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->