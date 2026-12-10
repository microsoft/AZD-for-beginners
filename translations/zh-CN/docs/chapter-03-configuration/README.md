# 第 3 章：配置与身份验证

**📚 课程**: [AZD 初学者指南](../../README.md) | **⏱️ 时长**: 90-150 分钟（包括集成练习） | **⭐ 难度**: 中级

---

## 概述

本章介绍 Azure Developer CLI 部署的环境配置、身份验证模式和安全最佳实践。

> 命令和配置审查目标：`azd 1.37.2`（2026 年 11 月）。审查期间未运行实时 Azure 资源预配。

## 学习目标

完成本章后，你将能够：
- 掌握 AZD 配置层次结构
- 管理多个环境（dev、staging、prod）
- 使用托管标识实现安全身份验证
- 配置特定于环境的设置

---

## 📚 课程

| # | 课程 | 说明 | 时间 |
|---|--------|-------------|------|
| 1 | [配置指南](configuration.md) | 环境设置与管理 | 30 分钟 |
| 2 | [身份验证与安全](authsecurity.md) | 托管标识和 RBAC 模式 | 30 分钟 |

---

## 🚀 快速开始

请在<strong>已初始化的 azd 应用程序</strong>根目录下运行，而不是在课程代码库中运行。如果这些环境名称已存在，请使用未占用的名称。

```bash
# Create multiple environments
azd env new dev
azd env new staging
azd env new prod

# Switch environments
azd env select prod

# Set environment variables
azd env set AZURE_LOCATION eastus
azd env set SKU_NAME P1v3

# View configuration
azd env get-values
```

`SKU_NAME` 仅供说明：只有在模板明确使用它时，它才会影响基础设施。普通的 `azd env set` 值会以明文形式保存在本地；它们不是安全的机密存储方式。

---

## 🔧 配置层次结构

请区分三种不同的配置面：全局首选项（`azd config`）、项目结构（`azure.yaml`）和每个环境的值（`azd env`）。标志只会覆盖其实际支持的设置；任意环境变量不会通用地覆盖 `azure.yaml` 或 Bicep。

---

## 🔐 安全最佳实践

```bash
# Runtime managed identity must be enabled in infrastructure and granted RBAC.
# To authenticate azd itself on an Azure host with an assigned identity:
# azd auth login --managed-identity

# Check AZD authentication status
azd auth login --check-status

# Optional: verify Azure CLI context if you plan to run az commands
az account show

# Re-authenticate if needed
azd auth login

# Optional: refresh Azure CLI authentication for az commands
az login
```

---

## 🔗 导航

| 方向 | 章节 |
|-----------|---------|
| <strong>上一章</strong> | [第 2 章：AI 开发](../chapter-02-ai-development/README.md) |
| <strong>下一章</strong> | [第 4 章：基础设施](../chapter-04-infrastructure/README.md) |

---

## 📖 相关资源

- [部署前检查](../chapter-06-pre-deployment/README.md)
- [故障排除](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->