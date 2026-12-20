# 第 6 章：部署前规划与验证

**📚 课程**: [AZD 初学者指南](../../README.md) | **⏱️ 时长**: 阅读 2–4 小时；完成调整后的实验还需额外时间 | **⭐ 复杂度**: 中级至高级

---

## 概述

本章介绍应用程序部署前的重要规划和验证步骤。学习如何通过妥善的容量规划、SKU 选择和部署前检查来避免代价高昂的错误。

> **审查范围:** 本章的命令指南已根据 `azd 1.37.2`
> 于 11 月审查。单独的 [12 月示例验证](../../examples/VALIDATION.md)
> 使用 `azd 1.40.2` ，并证明预览和配额并非容量
> 预留。较长的课程片段并非完整的部署项目。

## 学习目标

完成本章后，你将能够：
- 在部署前运行部署前检查
- 规划容量并估算资源需求
- 选择合适的 SKU 以优化成本
- 配置 Application Insights 进行监视
- 了解多代理协调模式及其部署要求

---

## 📚 课程

| # | 课程 | 说明 | 时长 |
|---|--------|-------------|------|
| 1 | [部署前检查](preflight-checks.md) | 在部署前验证配置 | 15 分钟 |
| 2 | [容量规划](capacity-planning.md) | 估算资源需求 | 20 分钟 |
| 3 | [SKU 选择](sku-selection.md) | 选择合适的定价层 | 15 分钟 |
| 4 | [Application Insights](application-insights.md) | 配置监视 | 20 分钟 |
| 5 | [协调模式](coordination-patterns.md) | 高级多代理编排设计 | 60–75 分钟 |

---

## 🚀 快速入门

```bash
# Check subscription quotas
az vm list-usage --location eastus --output table

# Preview infrastructure changes (inspect template hooks before running)
azd provision --preview

# Validate Bicep syntax
az bicep build --file infra/main.bicep

# Check environment configuration
azd env get-values
```

---

## ☑️ 部署前检查清单

### 在 `azd provision`

- [ ] 已确认区域配额
- [ ] 已选择合适的 SKU
- [ ] 已审核成本估算
- [ ] 命名约定一致
- [ ] 安全/已配置 RBAC

### 在 `azd deploy`

- [ ] 已设置环境变量
- [ ] 机密已存储在 Key Vault 中
- [ ] 已验证连接字符串
- [ ] 已配置运行状况检查

---

## 💰 SKU 选择指南

| 工作负载 | 开发 | 生产 |
|----------|-------------|------------|
| Container Apps | 消耗型 | 消耗型或专用工作负载配置文件，具体取决于测得的负载 |
| App Service | B1/B2 | P1v3+ |
| Azure OpenAI 模型 | 支持的按需付费部署类型 | 按需付费或预配吞吐量；模型/取决于区域 |
| AI Search | 免费/限制范围内的基本层 | 根据索引、副本和查询负载选择合适规模的基本层或标准层 |

---

## 🔗 导航

| 方向 | 章节 |
|-----------|---------|
| <strong>上一章</strong> | [第 5 章：多代理](../chapter-05-multi-agent/README.md) |
| <strong>下一章</strong> | [第 7 章：故障排除](../chapter-07-troubleshooting/README.md) |

---

## 📖 相关资源

- [配置指南](../chapter-03-configuration/configuration.md)
- [部署指南](../chapter-04-infrastructure/deployment-guide.md)
- [常见问题](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->