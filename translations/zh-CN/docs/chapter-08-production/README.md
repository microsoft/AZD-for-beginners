# 第 8 章：生产与企业级模式

**📚 课程**: [AZD 入门](../../README.md) | **⏱时长**: 2–3 小时 | **⭐ 复杂度**: 高级

---

## 概述

本章介绍适用于生产环境 AI 工作负载的企业级部署模式、安全强化、监控和成本优化。

这是一份架构参考，而非完整的可部署生产模板。示例省略了必须在你自己的应用中补充并测试的集成细节；阅读检查清单并不代表已达到生产就绪状态。

> **Foundry 正式发布更新 (2026-11-09):** 使用 `azd >= 1.37.0` 以及正式发布的 `microsoft.foundry` 1.0 bundle 来完成 Foundry 工作流；评估功能需单独安装。请参阅 [发布范围与迁移](production-ai-practices.md#recent-release-changes-and-fixes) 以及 [经过身份验证的流水线示例](production-ai-practices.md#cicd-pipeline-configuration)。这是一项文档审查，并非对实时部署的验证，也不表示可选预览功能均已全面正式发布。

> **示例证据 (2026-12-10):** 请参阅 [azd 1.40.2 验证记录](../../examples/VALIDATION.md)
> ，了解具体的实时应用检查及尚存差距。这些检查并不能
> 证明已达到生产就绪状态、具备弹性，或已部署此处介绍的模式。

## 学习目标

完成本章后，你将能够：
- 部署具备多区域弹性的应用
- 实施企业级安全模式
- 配置全面的监控
- 大规模优化成本
- 设置 CI/使用 AZD 配置 CD 流水线

---

## 📚 课程

| # | 课程 | 说明 | 时长 |
|---|--------|-------------|------|
| 1 | [生产环境 AI 实践](production-ai-practices.md) | 企业级部署模式 | 90 分钟 |

---

## 🚀 生产环境检查清单

- [ ] 部署到多个区域以提高弹性
- [ ] 使用托管标识进行身份验证 (无需密钥)
- [ ] 使用 Application Insights 进行监控
- [ ] 已配置成本预算和警报
- [ ] 已启用安全扫描
- [ ] CI/CD 流水线集成
- [ ] 灾难恢复计划

---

## 🏗️ 架构模式

### 模式 1：微服务 AI

```mermaid
graph LR
    Gateway[API Gateway] --> AI[AI Service] --> Models[Microsoft Foundry Models]
    Gateway --> Auth[Auth Service]
    AI --> Data[Data Store]
```

### 模式 2：事件驱动型 AI

```mermaid
graph LR
    EventGrid[Event Grid] --> Functions[Functions] --> Pipeline[AI Pipeline]
```

---

## 🔐 安全最佳实践

```bicep
// Illustrative properties from different resources, NOT a standalone Bicep file.
// Attach identity to the application host:
identity: {
  type: 'SystemAssigned'
}

// AI account properties (also require private endpoints, DNS and app connectivity):
properties: {
  publicNetworkAccess: 'Disabled'
  networkAcls: {
    defaultAction: 'Deny'
  }
}
```

---

## 💰 成本优化

| 策略 | 主要限制 |
|----------|---------|
| 缩减至零 (Container Apps) | 需要合适的触发条件；其他服务仍会产生费用 |
| 开发环境使用按消耗量计费层 | 比较所选服务的定价与工作负载 |
| 计划式缩放 | 通过受支持的基础设施进行缩放/自动化 |
| 预留实例/预配容量 | 仅在受支持时使用；承诺用量可能增加闲置成本 |

使用 [完整的预算资源模式](production-ai-practices.md#2-cost-monitoring-and-budgets) 并提供有效的开始日期、计费范围、收件人和权限。预算会发送警报，但不会限制支出。节省金额取决于实测利用率，不能保证达到特定比例。

---

## 📊 监控设置

```bash
# Open the Application Insights logs view (requires configured monitoring)
azd monitor --logs

# Check Application Insights
azd monitor --overview

# View metrics
az monitor metrics list --resource <resource-id>
```

---

## 🔗 导航

| 方向 | 章节 |
|-----------|---------|
| <strong>上一章</strong> | [第 7 章：故障排除](../chapter-07-troubleshooting/README.md) |
| <strong>课程完成</strong> | [课程主页](../../README.md) |

---

## 📖 相关资源

- [AI 代理指南](../chapter-02-ai-development/agents.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)
- [多代理解决方案](../chapter-05-multi-agent/README.md)
- [微服务示例](../../examples/microservices/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->