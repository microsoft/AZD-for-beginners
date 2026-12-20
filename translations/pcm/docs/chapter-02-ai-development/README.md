# Chapter 2: Development wey AI dey lead

**📚 Course**: [AZD For Beginners](../../README.md) | **⏱️ Duration**: 4-5 hours, workshop join am | **⭐ Complexity**: Intermediate

---

## Overview

Dis chapter focus on deploying apps wey AI power, using Azure Developer CLI and Microsoft Foundry services. From simple AI chat apps to smart agents wey get tools.

> **Foundry GA update (2026-11-09):** Di `microsoft.foundry` 1.0 bundle don [dey generally available](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Use `azd >= 1.37.0`; evaluations still dey as separate installation. Di [hosted-agent walkthrough](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) show how to test am locally wit Agent Inspector and deploy code remotely. Dis na documentation review, no be live deployment validation; optional preview features still get dia own status.

> **Sample evidence (2026-12-10):** Di [azd 1.40.2 validation record](../../examples/VALIDATION.md)
> get passwordless local chat CLI inference. Dat no validate di
> hosted-agent walkthrough, evaluations, or complete external RAG/agent applications.

## Learning Objectives

When you complete dis chapter, you go fit:
- Deploy AI applications using pre-built AZD templates
- Understand how Microsoft Foundry integrate wit AZD
- Install di GA bundle and test hosted agent locally before you deploy im source to Foundry
- Check `azure.yaml`, evaluation assets, and cleanup for new and reused projects
- Configure and customize AI agents wey get tools
- Deploy RAG (Retrieval-Augmented Generation) applications

---

## 📚 Lessons

| # | Lesson | Description | Time |
|---|--------|-------------|------|
| 1 | [Microsoft Foundry Integration](microsoft-foundry-integration.md) | GA bundle, hosted-agent workflow from local to cloud, and evaluations | 60 min |
| 2 | [AI Agents Guide](agents.md) | Deploy smart agents wey get tools | 45 min |
| 3 | [AI Model Deployment](ai-model-deployment.md) | Deploy and configure AI models | 30 min |
| 4 | [AI Workshop Lab](ai-workshop-lab.md) | Practical work: Explore template and plan how you go convert am | 2-3 hours |

---

## 🚀 Quick Start

Choose one option inside new empty directory. Di ending `.` initialize di current directory; if not, AZD fit create subdirectory without changing your shell working directory.

For di **GA hosted-agent code-deployment path**, start wit di [guided walkthrough](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). E need AZD 1.37.0+, current uv, Python 3.13+, Foundry permissions, and model quota. Di full application templates below na alternatives, no be requirements for dat walkthrough.

```bash
# Option 1: RAG Chat Application
azd init --template azure-search-openai-demo .
azd up

# Option 2: AI Agents
azd init --template get-started-with-ai-agents .
azd up

# Option 3: Quick Chat App
azd init --template openai-chat-app-quickstart .
azd up
```

---

## 🤖 Featured AI Templates

| Template | Description | Services |
|----------|-------------|----------|
| [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) | RAG chat wit citations | OpenAI + AI Search |
| [get-started-with-ai-agents](https://github.com/Azure-Samples/get-started-with-ai-agents) | AI agent wey get tools | AI Agent Service |
| [openai-chat-app-quickstart](https://github.com/Azure-Samples/openai-chat-app-quickstart) | Basic AI chat | OpenAI + Container Apps |

---

## 💰 Cost Awareness

Na example ranges, no be quotes or limits; model traffic, Search/compute SKUs, region, and optional features fit pass dem. Check di current pricing guidance for di sample wey you choose before provisioning.

| Environment | Estimated Monthly Cost |
|-------------|----------------------|
| Development | $80-150 |
| Staging | $150-300 |
| Production | $300-3,500+ |

**Cleanup:** Check `azd down` am before you confirm: for new Foundry project wey you create, e go delete di resource group and everything wey dey inside. For Foundry project wey you reuse, e go leave di project and agent resources as dem dey; follow di [walkthrough cleanup guidance](microsoft-foundry-integration.md#7-clean-up-deliberately) to remove any resources wey you no want separately.

---

## 🔗 Navigation

| Direction | Chapter |
|-----------|---------|
| **Previous** | [Chapter 1: Foundation](../chapter-01-foundation/README.md) |
| **Next** | [Chapter 3: Configuration](../chapter-03-configuration/README.md) |
| **Skip to** | [Chapter 8: Production Patterns](../chapter-08-production/README.md) |

---

## 📖 Related Resources

- [AI Troubleshooting](../chapter-07-troubleshooting/ai-troubleshooting.md)
- [Production AI Practices](../chapter-08-production/production-ai-practices.md)
- [Application Insights](../chapter-06-pre-deployment/application-insights.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->