# Chapter 5: Multi-Agent AI Solutions

**📚 Course**: [AZD For Beginners](../../README.md) | **⏱⏱ Wetaim go take**: 2-3 hours | **⭐ How e hard**: Advanced

---

## Overview

Dis chapter dey cover advanced multi-agent architecture patterns, how to coordinate agents, and the design work wey production deployment need.

> **Wetin dem review:** Dem check the command guidance for dis chapter against `azd 1.37.2`
> for November. The [December sample validation](../../examples/VALIDATION.md)
> dey use `azd 1.40.2`; calls to the retail model no dey confirm say multi-agent application dey work.

## Wetin You Go Learn

When you finish dis chapter, you go fit:
- Understand multi-agent architecture patterns
- Deploy AI agent systems wey dey work together
- Set up communication between agents
- Know wetin implementation and operation need before production

---

## 📚 Lessons

| # | Lesson | Description | Time |
|---|--------|-------------|------|
| 1 | [Multi-Agent Basics](multi-agent-basics.md) | Hands-on: deploy one working multi-agent app with `azd up` | 45 minutes |
| 2 | [Coordination Patterns](../chapter-06-pre-deployment/coordination-patterns.md) | Strategies to coordinate agents (dey continue for Chapter 6) | 30 minutes |
| 3 | [ARM Template Deployment](../../examples/retail-multiagent-arm-template/README.md) | Infrastructure scaffold and synthetic model checks; no agent application | E depend on plan |

> **Start with Lesson 1.** Na the only lesson for dis chapter wey you fit do hands-on and deploy. Lesson 2 dey for Chapter 6 (e dey shared with planning before deployment), and the [Retail Multi-Agent Solution](../../examples/retail-scenario.md) na architecture blueprint—a design reference, no be template wey one command fit run.

---

## 🚀 Quick Start

```bash
# Option 1: Deploy the multi-agent template used in Lesson 1
azd init --template Azure-Samples/contoso-creative-writer .
azd up

# Option 2: Initialize a Foundry agent interactively with the GA bundle
azd ext install microsoft.foundry
azd ai agent init
azd up
```

> **Which approach?** Use `azd init --template` to start from one working sample. Use `azd ai agent init` to run am interactively, or `azd ai agent init --template <path-to-azure.yaml>` to adopt one current agent project. Check the [AZD AI CLI reference](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) for version requirements and migration of evaluation.

Run these options inside separate empty folders. The GA Foundry workflow need `azd >= 1.37.0`; the interactive flow e no dey generate the custom Service Bus pipeline for the coordination lesson. For local testing, code deployment, and cleanup for new and reused projects, follow the [hosted-agent walkthrough](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga).

---

## 🤖 Multi-Agent Architecture

```mermaid
graph TD
    Orchestrator[Orchestrator Agent<br/>Routes requests, manages workflow] --> Customer[Customer Agent<br/>User queries, preferences]
    Orchestrator --> Inventory[Inventory Agent<br/>Stock levels, orders]
```

---

## 🎯 Featured Solution: Retail Multi-Agent

The [Retail Multi-Agent Solution](../../examples/retail-scenario.md) dey propose
the architecture wey dey below; the placeholder
containers no implement these agents:

- **Customer Agent**: E handle user interactions and preferences
- **Inventory Agent**: E manage stock and order processing
- **Orchestrator**: E coordinate between agents
- **Shared Memory**: Management of context across agents

### Services Wey Dem Use

| Service | Wetin E Do |
|---------|---------|
| Microsoft Foundry Models | Understanding of language |
| Azure AI Search | Product catalog |
| Cosmos DB | Agent state and memory |
| Container Apps | Hosting for agents |
| Application Insights | Monitoring |

---

## 🔗 Navigation

| Direction | Chapter |
|-----------|---------|
| **Previous** | [Chapter 4: Infrastructure](../chapter-04-infrastructure/README.md) |
| **Next** | [Chapter 6: Pre-Deployment](../chapter-06-pre-deployment/README.md) |

---

## 📖 Related Resources

- [Guide to AI Agents](../chapter-02-ai-development/agents.md)
- [Good Practices for Production AI](../chapter-08-production/production-ai-practices.md)
- [How to Troubleshoot AI](../chapter-07-troubleshooting/ai-troubleshooting.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->