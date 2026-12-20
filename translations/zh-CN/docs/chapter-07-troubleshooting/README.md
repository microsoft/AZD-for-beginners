# 第 7 章：故障排除与调试

**📚 课程**: [AZD 初学者指南](../../README.md) | **⏱时长**: 1–1.5 小时 | **⭐ 难度**: 中级

---

## 概述

本章将帮助你诊断并解决使用 Azure Developer CLI 时的常见问题，涵盖部署失败和 AI 特有问题。

> **审查范围:** 本章中的命令指南已根据 `azd 1.37.2`
> 于 11 月审查。单独的 [12 月示例验证](../../examples/VALIDATION.md)
> 使用 `azd 1.40.2` 并记录实际的服务故障和边界情况。
> 请替换示例资源名称和 ID；切勿公开未经处理的私人诊断信息。

## 学习目标

完成本章后，你将能够：
- 诊断常见的 AZD 部署失败问题
- 调试身份验证和权限问题
- 解决 AI 服务连接问题
- 使用 Azure 门户和 CLI 进行故障排除

---

## 📚 课程

| # | 课程 | 说明 | 时间 |
|---|--------|-------------|------|
| 1 | [常见问题](common-issues.md) | 经常遇到的问题 | 30 分钟 |
| 2 | [调试指南](debugging.md) | 循序渐进的调试策略 | 45 分钟 |
| 3 | [AI 故障排除](ai-troubleshooting.md) | AI 特有问题 | 30 分钟 |

---

## 🚨 快速修复

### 身份验证问题
```bash
# Required for AZD workflows
azd auth login

# Optional if you are also using Azure CLI commands directly
az login

azd auth login --check-status
```

### 预配失败
```bash
azd show
azd monitor --logs
az deployment sub list --query "[?properties.provisioningState!='Succeeded']"
```

### 资源冲突
先检查现有资源和部署错误。不要为了消除名称冲突而删除共享环境或生产环境。对于 <strong>新的临时环境</strong>, 请使用唯一名称：

```bash
azd env new different-name
azd up
```

### 超出配额
```bash
az vm list-usage --location eastus --output table
# Check the affected service's own quotas, not just VM quotas.
# For a new environment only, choose a supported region with available quota.
```

更改 `AZURE_LOCATION` 不会迁移现有资源，并可能在重新部署时导致位置冲突。

---

## 📋 错误代码参考

| 错误 | 原因 | 解决方案 |
|-------|-------|----------|
| `AuthenticationError` | 尚未登录 | `azd auth login` |
| `ResourceNotFound` | 缺少资源 | 检查资源名称 |
| `QuotaExceeded` | 订阅限制 | 申请提高配额 |
| `InvalidTemplate` | Bicep 语法错误 | `az bicep build` |
| `Conflict` | 资源已存在 | 使用新名称或删除资源 |
| `Forbidden` | 权限不足 | 检查 RBAC 角色 |

---

## 🔄 重置与恢复

```bash
# Soft reset (keep resources, redeploy code)
azd deploy

# Hard reset (delete everything, start fresh)
azd down
azd up
```

硬重置会删除数据，并可能更改终结点。请先备份，并仔细查看交互式删除提示。 `--force --purge` 仅当确定要执行不可逆删除时，才适用于临时环境。

---

## 🔗 导航

| 方向 | 章节 |
|-----------|---------|
| <strong>上一章</strong> | [第 6 章：部署前准备](../chapter-06-pre-deployment/README.md) |
| <strong>下一章</strong> | [第 8 章：生产环境](../chapter-08-production/README.md) |

---

## 📖 相关资源

- [部署前检查](../chapter-06-pre-deployment/preflight-checks.md)
- [配置指南](../chapter-03-configuration/configuration.md)
- [AZD GitHub 问题](https://github.com/Azure/azure-dev/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->