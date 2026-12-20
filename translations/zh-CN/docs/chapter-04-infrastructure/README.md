# 第 4 章：基础设施即代码与部署

**📚 课程**: [AZD 初学者指南](../../README.md) | **⏱️ 时长**: 阅读需 2–3 小时；部署练习还需额外时间 | **⭐ 难度**: 中级

---

## 概述

本章介绍基础设施即代码 (IaC) 模式，包括使用 Bicep 模板、预配资源，以及使用 Azure Developer CLI 的部署策略。

> **审查范围:** 本章命令已于 `azd 1.37.2` 11 月审核。
> 单独的 [12 月示例验证](../../examples/VALIDATION.md) 使用
> `azd 1.40.2` 并包含选定的 Azure 实时检查，并非涵盖每个课程片段。

## 学习目标

完成本章后，你将能够：
- 了解 Bicep 模板的结构和语法
- 使用 `azd provision`
- 使用 `azd deploy`
- 实施蓝绿部署和滚动部署策略

---

## 📚 课程

| # | 课程 | 说明 | 时长 |
|---|--------|-------------|------|
| 1 | [预配资源](provisioning.md) | 使用 AZD 管理 Azure 资源 | 45 分钟 |
| 2 | [部署指南](deployment-guide.md) | 应用程序部署策略 | 45 分钟 |
| 3 | [编写自己的模板](custom-templates.md) | 构建并发布可复用的 azd 模板 | 30 分钟 |

---

## 🚀 快速入门

在存储库根目录下，使用维护中的 Flask 示例，并确保 Docker 正在运行。
先预览，然后仅在你选择的学习环境中预配和部署。

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new infrastructure-practice

# Preview what will be created
azd provision --preview

# Provision infrastructure only
azd provision

# Deploy code only
azd deploy

# Verify the application, not just provisioning
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

或者， `azd up` 会同时执行资源预配和部署；不要将其作为
额外的必需步骤。验证后，请检查 `azd down` 并确认
所选环境资源已移除。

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

## 🔧 必备命令

| 命令 | 说明 |
|---------|-------------|
| `azd init` | 初始化项目 |
| `azd provision` | 创建 Azure 资源 |
| `azd deploy` | 部署应用程序代码 |
| `azd up` | 预配 + 部署 |
| `azd down` | 检查并删除所选环境中由其管理的资源 |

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