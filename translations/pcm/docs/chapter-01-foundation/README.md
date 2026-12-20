# Chapter 1: Foundation & Quick Start

**📚 Course**: [AZD For Beginners](../../README.md) | **⏱️ Duration**: 75-120 minutes, count di first deployment; extra exercises go take more time | **⭐ Complexity**: Beginner

---

## Overview

Dis chapter go introduce you to Azure Developer CLI (azd) fundamentals. You go learn di main concepts, install di tools, and deploy your first application to Azure.

> **Review scope:** Dem check di chapter commands against `azd 1.37.2` for November.
> Di separate [December sample validation](../../examples/VALIDATION.md) dey use
> `azd 1.40.2` and e include some live Azure checks, no be every lesson fragment.

## Learning Objectives

When you finish dis chapter, you go fit:
- Understand wetin Azure Developer CLI be and how e different from Azure CLI
- Install and configure AZD for your platform
- Deploy your first application to Azure with `azd up`
- Clean up resources with `azd down`

---

## 📚 Lessons

| # | Lesson | Description | Time |
|---|--------|-------------|------|
| 1 | [AZD Basics](azd-basics.md) | Main concepts, terms, and project structure | 15 min |
| 2 | [Installation & Setup](installation.md) | Installation guides for different platforms | 10 min |
| 3 | [Your First Project](first-project.md) | Practical work: Deploy one web app to Azure | 20 min |
| 4 | [Bring Your Own App](bring-your-own-app.md) | Add azd to one existing project wey you already get | 15 min |
| 5 | [Dev Containers & Codespaces](dev-containers.md) | Repeatable azd environments with dev containers | 15 min |

---

## ✅ Start Here: Check Say Your Setup Ready

Before you start, make sure say your local machine dey ready for di Chapter 1 template:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

If di script report say some tools dey miss, fix dem first, then continue with di chapter.

---

## 🚀 Quick Start

Run dese Bash commands from di repository root while Docker dey run. Use di
maintained local Flask sample; dem don archive di older todo templates.

```bash
# Check installation
azd version

# Authenticate for AZD
# Optional: az login if you plan to run Azure CLI commands directly
azd auth login

# Review and deploy the local sample
cd examples/container-app/simple-flask-api
azd up

# Verify before cleanup
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"

# Review the selected environment before confirming removal
azd down
```

Di health response wey you suppose see na: HTTP 200 wit `"status": "healthy"`. Follow di
[sample guide](../../../../examples/container-app/simple-flask-api) for CRUD checks.
Confirm say dem don remove di resources for Azure; no use force or purge as di default.

---

## ✅ Success Criteria

After you finish dis chapter, you suppose fit:

```bash
azd version              # Shows installed version
azd env list             # Lists the initialized environment
azd up                   # Deploys to Azure
azd show                 # Displays running app URL
azd down                 # Review and remove the selected environment
```

---

## 🔗 Navigation

| Direction | Chapter |
|-----------|---------|
| **Next** | [Chapter 2: AI-First Development](../chapter-02-ai-development/README.md) |
| **Skip go** | [Chapter 3: Configuration](../chapter-03-configuration/README.md) |

---

## 📖 Related Resources

- [Command Cheat Sheet](../../resources/cheat-sheet.md)
- [FAQ](../../resources/faq.md)
- [Glossary](../../resources/glossary.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->