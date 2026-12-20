# Chapta 3: Configuration & Authentication

**📚 Kurs**: [AZD For Beginners](../../README.md) | **⏱️ Diureishon**: 90-150 minutes, include integration practice | **⭐ Complexity**: Intermediate

---

## Ovaaview

Dis chapta cover environment configuration, authentication patterns, and security best practices for Azure Developer CLI deployments.

> **Review scope:** Dem don review chapta commands against `azd 1.37.2` for November.
> Di separate [December sample validation](../../examples/VALIDATION.md) dey use
> `azd 1.40.2` and e include selected live Azure checks, no be every lesson fragment.

## Wetín You Go Learn

When you complete dis chapta, you go fit:
- Sabi AZD configuration hierarchy well
- Manage plenty environments (dev, staging, prod)
- Set up secure authentication wit managed identities
- Configure settings wey dey specific to each environment

---

## 📚 Lessons

| # | Lesson | Description | Time |
|---|--------|-------------|------|
| 1 | [Configuration Guide](configuration.md) | Environment setup and management | 30 min |
| 2 | [Authentication & Security](authsecurity.md) | Managed identity and RBAC patterns | 30 min |

---

## 🚀 Quick Start

Run am from the root folder of one **azd application wey dem don initialize already**, no be from the course repository. Use environment names wey nobody don use if these ones already dey.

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

`SKU_NAME` na example: e go affect infrastructure only if your template explicitly use am. Normal `azd env set` values dey save locally as plaintext; dem no be secure secret storage.

---

## 🔧 Configuration Hierarchy

Keep these three different configuration surfaces separate: global preferences (`azd config`)project structure (`azure.yaml`)and values for each environment (`azd env`). Flags go override only the settings wey dem actually support; no be every arbitrary environment variable dey overlay onto `azure.yaml` or Bicep.

---

## 🔐 Security Best Practices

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

## 🔗 Navigation

| Direction | Chapter |
|-----------|---------|
| **Previous** | [Chapta 2: AI Development](../chapter-02-ai-development/README.md) |
| **Next** | [Chapta 4: Infrastructure](../chapter-04-infrastructure/README.md) |

---

## 📖 Related Resources

- [Checks Before Deployment](../chapter-06-pre-deployment/README.md)
- [Troubleshooting](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->