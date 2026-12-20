# Chapter 6: Planning and Validation Bifo Deployment

**📚 Course**: [AZD For Beginners](../../README.md) | **⏱Duration**: 2–4 hours to read; additonal time for adapted labs | **⭐ Complexity**: Intermediate–Advanced

---

## Overview

Dis chapter cover important planning and validation steps wey you need to do before you deploy your application. Learn how to avoid costly mistakes with correct capacity planning, SKU selection, and preflight checks.

> **Review scope:** Dem review the command guidance for dis chapter against `azd 1.37.2`
> for November. The separate [December sample validation](../../examples/VALIDATION.md)
> dey use `azd 1.40.2` and show say previews and quota no be capacity
> reservations. Longer lesson fragments no be complete deployment projects.

## Learning Objectives

When you finish dis chapter, you go fit:
- Run preflight checks before deployment
- Plan capacity and estimate the resources wey you need
- Choose correct SKUs to optimize cost
- Set up Application Insights for monitoring
- Understand multi-agent coordination patterns and wetin dem need for deployment

---

## 📚 Lessons

| # | Lesson | Description | Time |
|---|--------|-------------|------|
| 1 | [Preflight Checks](preflight-checks.md) | Check say configuration correct before deployment | 15 min |
| 2 | [Capacity Planning](capacity-planning.md) | Estimate the resources wey you need | 20 min |
| 3 | [SKU Selection](sku-selection.md) | Choose correct pricing tiers | 15 min |
| 4 | [Application Insights](application-insights.md) | Set up monitoring | 20 min |
| 5 | [Coordination Patterns](coordination-patterns.md) | Advanced multi-agent orchestration design | 60–75 min |

---

## 🚀 Quick Start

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

## ☑️ Pre-Deployment Checklist

### Bifo `azd provision`

- [ ] Confirm say quota don dey verified for the region
- [ ] Choose SKUs wey fit well
- [ ] Review cost estimate
- [ ] Use consistent naming convention
- [ ] Security/Set up RBAC

### Bifo `azd deploy`

- [ ] Set environment variables
- [ ] Put secrets for Key Vault
- [ ] Verify connection strings
- [ ] Set up health checks

---

## 💰 SKU Selection Guide

| Workload | Development | Production |
|----------|-------------|------------|
| Container Apps | Consumption | Consumption or dedicated workload profile, based on measured load |
| App Service | B1/B2 | P1v3+ |
| Azure OpenAI models | Supported pay-as-you-go deployment type | Pay-as-you-go or provisioned throughput; model/depend on region |
| AI Search | Free/Basic if e remain within limits | Basic or Standard tier wey fit the index, replicas, and query load |

---

## 🔗 Navigation

| Direction | Chapter |
|-----------|---------|
| **Previous** | [Chapter 5: Multi-Agent](../chapter-05-multi-agent/README.md) |
| **Next** | [Chapter 7: Troubleshooting](../chapter-07-troubleshooting/README.md) |

---

## 📖 Related Resources

- [Configuration Guide](../chapter-03-configuration/configuration.md)
- [Deployment Guide](../chapter-04-infrastructure/deployment-guide.md)
- [Common Issues](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->