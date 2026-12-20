# Chapter 8: Patterns for Production and Enterprise

**📚 Course**: [AZD For Beginners](../../README.md) | **⏱⏱ Duration**: 2-3 hours | **⭐ Complexity**: Advanced

---

## Overview

This chapter cover deployment patterns wey ready for enterprise use, security hardening, monitoring, and cost optimization for AI workloads wey dey run for production.

Dis na architectural reference, e no be complete production template wey you fit deploy. Examples no include integration details wey you gats add and test for your own application; to read the checklist no mean say your system ready for production.

> **Foundry GA update (2026-11-09):** Use `azd >= 1.37.0` and the generally available `microsoft.foundry` 1.0 bundle for the Foundry workflow; e dey install evaluations separately. See [release scope and migration](production-ai-practices.md#recent-release-changes-and-fixes) and the [authenticated pipeline example](production-ai-practices.md#cicd-pipeline-configuration). Dis na documentation review, no be live deployment validation or general GA status for optional preview features.

> **Sample evidence (2026-12-10):** See the [azd 1.40.2 validation record](../../examples/VALIDATION.md)
> for specific live application checks and the gaps wey remain. Those checks no
> show say e ready for production, resilient, or say dem don deploy the patterns wey dey here.

## Learning Objectives

When you finish dis chapter, you go fit:
- Deploy applications wey fit handle problems across multiple regions
- Use enterprise security patterns
- Set up complete monitoring
- Optimize costs as you scale
- Set up CI/CD pipelines wit AZD

---

## 📚 Lessons

| # | Lesson | Description | Time |
|---|--------|-------------|------|
| 1 | [AI practices for production](production-ai-practices.md) | Enterprise deployment patterns | 90 min |

---

## 🚀 Production Checklist

- [ ] Deploy across multiple regions so service fit continue if problem happen
- [ ] Use managed identity for authentication (no keys)
- [ ] Use Application Insights for monitoring
- [ ] Set up cost budgets and alerts
- [ ] Turn on security scanning
- [ ] CI/CD pipeline integration
- [ ] Disaster recovery plan

---

## 🏗️ Architecture Patterns

### Pattern 1: Microservices AI

```mermaid
graph LR
    Gateway[API Gateway] --> AI[AI Service] --> Models[Microsoft Foundry Models]
    Gateway --> Auth[Auth Service]
    AI --> Data[Data Store]
```

### Pattern 2: Event-Driven AI

```mermaid
graph LR
    EventGrid[Event Grid] --> Functions[Functions] --> Pipeline[AI Pipeline]
```

---

## 🔐 Security Best Practices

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

## 💰 Cost Optimization

| Strategy | Main Constraint |
|----------|---------|
| Scale to zero (Container Apps) | E need a suitable trigger; other services still dey cost money |
| Use consumption tiers for development | Compare pricing for the services you choose and your workload |
| Scheduled scaling | Scale using infrastructure wey dem support/automation |
| Reservations/provisioned capacity | Na only when dem support am; commitments fit increase costs when resources dey idle |

Use the [complete budget resource pattern](production-ai-practices.md#2-cost-monitoring-and-budgets) wit valid start date, billing scope, recipients, and permissions. Budget go send alerts; e no go limit spending. Savings depend on measured utilization, and dem no guarantee any percentages.

---

## 📊 Monitoring Setup

```bash
# Open the Application Insights logs view (requires configured monitoring)
azd monitor --logs

# Check Application Insights
azd monitor --overview

# View metrics
az monitor metrics list --resource <resource-id>
```

---

## 🔗 Navigation

| Direction | Chapter |
|-----------|---------|
| **Previous** | [Chapter 7: Troubleshooting](../chapter-07-troubleshooting/README.md) |
| **Course don finish** | [Course Home](../../README.md) |

---

## 📖 Related Resources

- [AI Agents Guide](../chapter-02-ai-development/agents.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)
- [Multi-Agent Solutions](../chapter-05-multi-agent/README.md)
- [Microservices Example](../../examples/microservices/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->