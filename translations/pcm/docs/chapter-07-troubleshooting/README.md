# Chapter 7: How to Find and Fix Problems

**📚 Course**: [AZD For Beginners](../../README.md) | **⏱️ Taim**: 1-1.5 hours | **⭐ How e hard**: Intermediate

---

## Wetin dis chapter cover

Dis chapter go help you find and fix common problems wen you dey use Azure Developer CLI. E cover deployment wahala and problems wey concern AI.

> **Wetin we check:** We check the command guidance for dis chapter against `azd 1.37.2`
> for November. The separate [December sample check](../../examples/VALIDATION.md)
> dey use `azd 1.40.2` and e record real service failures and limits.
> Change example resource names and IDs; no ever publish raw private diagnostics.

## Wetin You Go Learn

Wen you finish dis chapter, you go fit:
- Find common AZD deployment failures
- Debug authentication and permission problems
- Fix AI service connection problems
- Use Azure Portal and CLI to find and fix problems

---

## 📚 Lessons

| # | Lesson | Description | Time |
|---|--------|-------------|------|
| 1 | [Common Problems](common-issues.md) | Problems wey people dey meet often | 30 min |
| 2 | [Debugging Guide](debugging.md) | Step-by-step ways to debug | 45 min |
| 3 | [AI Troubleshooting](ai-troubleshooting.md) | Problems wey concern AI | 30 min |

---

## 🚨 Quick Fixes

### Authentication Problems
```bash
# Required for AZD workflows
azd auth login

# Optional if you are also using Azure CLI commands directly
az login

azd auth login --check-status
```

### Provisioning Failures
```bash
azd show
azd monitor --logs
az deployment sub list --query "[?properties.provisioningState!='Succeeded']"
```

### Resource Wahala
Check the resource wey dey there and deployment errors first. No delete shared or production environment to fix name conflict. For one **new environment wey you fit throway**, use one unique name:

```bash
azd env new different-name
azd up
```

### Quota Don Finish
```bash
az vm list-usage --location eastus --output table
# Check the affected service's own quotas, not just VM quotas.
# For a new environment only, choose a supported region with available quota.
```

Change `AZURE_LOCATION` no go move resources wey don dey there, and e fit cause location conflicts wen you redeploy.

---

## 📋 Error Code Reference

| Error | Cause | Solution |
|-------|-------|----------|
| `AuthenticationError` | You never log in | `azd auth login` |
| `ResourceNotFound` | Resource no dey | Check resource names |
| `QuotaExceeded` | Subscription limits | Ask dem to increase quota |
| `InvalidTemplate` | Bicep syntax error | `az bicep build` |
| `Conflict` | Resource don dey | Use new name or delete am |
| `Forbidden` | Permission no reach | Check RBAC roles |

---

## 🔄 Reset and Recovery

```bash
# Soft reset (keep resources, redeploy code)
azd deploy

# Hard reset (delete everything, start fresh)
azd down
azd up
```

Hard reset dey delete data and e fit change endpoints. Back up your data first, then check the deletion prompts wey go show you. `--force --purge` Na only for environments wey you fit throway, and wen you really want make deletion no fit undo, you suppose use am.

---

## 🔗 Navigation

| Direction | Chapter |
|-----------|---------|
| **Previous** | [Chapter 6: Checks Before Deployment](../chapter-06-pre-deployment/README.md) |
| **Next** | [Chapter 8: Production](../chapter-08-production/README.md) |

---

## 📖 Other Resources

- [Checks Before Deployment](../chapter-06-pre-deployment/preflight-checks.md)
- [Configuration Guide](../chapter-03-configuration/configuration.md)
- [AZD GitHub Issues](https://github.com/Azure/azure-dev/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->