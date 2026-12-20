# ਅਧਿਆਇ 5: ਬਹੁ-ਏਜੰਟ AI ਹੱਲ

**📚 ਕੋਰਸ**: [ਸ਼ੁਰੂਆਤੀਆਂ ਲਈ AZD](../../README.md) | **⏱️ ਮਿਆਦ**: 2-3 ਘੰਟੇ | **⭐ ਜਟਿਲਤਾ**: ਉੱਨਤ

---

## ਸੰਖੇਪ ਜਾਣਕਾਰੀ

ਇਸ ਅਧਿਆਇ ਵਿੱਚ ਉੱਨਤ ਬਹੁ-ਏਜੰਟ ਆਰਕੀਟੈਕਚਰ ਪੈਟਰਨਾਂ, ਏਜੰਟ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ ਅਤੇ ਉਤਪਾਦਨ ਤੈਨਾਤੀਆਂ ਲਈ ਲੋੜੀਂਦੇ ਡਿਜ਼ਾਈਨ ਕੰਮ ਬਾਰੇ ਦੱਸਿਆ ਗਿਆ ਹੈ।

> **ਸਮੀਖਿਆ ਦਾ ਦਾਇਰਾ:** ਅਧਿਆਇ ਦੇ ਕਮਾਂਡ ਮਾਰਗਦਰਸ਼ਨ ਦੀ ਤੁਲਨਾ ਵਿੱਚ ਸਮੀਖਿਆ ਕੀਤੀ ਗਈ `azd 1.37.2`
> ਨਵੰਬਰ ਵਿੱਚ। [ਦਸੰਬਰ ਦੇ ਨਮੂਨੇ ਦੀ ਜਾਂਚ](../../examples/VALIDATION.md)
> ਵਰਤਦੀ ਹੈ `azd 1.40.2`; ਰਿਟੇਲ ਮਾਡਲ ਕਾਲਾਂ ਕਿਸੇ ਕਾਰਜਸ਼ੀਲ ਬਹੁ-ਏਜੰਟ ਐਪਲੀਕੇਸ਼ਨ ਦੀ ਪੁਸ਼ਟੀ ਨਹੀਂ ਕਰਦੀਆਂ।

## ਸਿੱਖਣ ਦੇ ਉਦੇਸ਼

ਇਸ ਅਧਿਆਇ ਨੂੰ ਪੂਰਾ ਕਰਨ ਤੋਂ ਬਾਅਦ, ਤੁਸੀਂ:
- ਬਹੁ-ਏਜੰਟ ਆਰਕੀਟੈਕਚਰ ਪੈਟਰਨਾਂ ਨੂੰ ਸਮਝੋਗੇ
- ਤਾਲਮੇਲ ਵਾਲੇ AI ਏਜੰਟ ਸਿਸਟਮ ਤੈਨਾਤ ਕਰੋਗੇ
- ਏਜੰਟਾਂ ਵਿਚਕਾਰ ਸੰਚਾਰ ਲਾਗੂ ਕਰੋਗੇ
- ਉਤਪਾਦਨ ਤੋਂ ਪਹਿਲਾਂ ਲਾਗੂਕਰਨ ਅਤੇ ਸੰਚਾਲਨ ਦੀਆਂ ਲੋੜਾਂ ਦੀ ਪਛਾਣ ਕਰੋਗੇ

---

## 📚 ਪਾਠ

| # | ਪਾਠ | ਵੇਰਵਾ | ਸਮਾਂ |
|---|--------|-------------|------|
| 1 | [ਬਹੁ-ਏਜੰਟ ਦੀਆਂ ਬੁਨਿਆਦੀ ਗੱਲਾਂ](multi-agent-basics.md) | ਅਭਿਆਸ: ਇੱਕ ਕਾਰਜਸ਼ੀਲ ਬਹੁ-ਏਜੰਟ ਐਪ ਤੈਨਾਤ ਕਰੋ, ਜਿਸ ਵਿੱਚ `azd up` | 45 ਮਿੰਟ |
| 2 | [ਤਾਲਮੇਲ ਪੈਟਰਨ](../chapter-06-pre-deployment/coordination-patterns.md) | ਏਜੰਟ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ ਦੀਆਂ ਰਣਨੀਤੀਆਂ (ਅਧਿਆਇ 6 ਵਿੱਚ ਜਾਰੀ ਹੈ) | 30 ਮਿੰਟ |
| 3 | [ARM ਟੈਂਪਲੇਟ ਤੈਨਾਤੀ](../../examples/retail-multiagent-arm-template/README.md) | ਇਨਫ੍ਰਾਸਟ੍ਰਕਚਰ ਦਾ ਖਾਕਾ ਅਤੇ ਸਿੰਥੈਟਿਕ ਮਾਡਲ ਜਾਂਚਾਂ; ਕੋਈ ਏਜੰਟ ਐਪਲੀਕੇਸ਼ਨ ਨਹੀਂ | ਯੋਜਨਾ ਉੱਤੇ ਨਿਰਭਰ |

> **ਪਾਠ 1 ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ.** ਇਹ ਇਸ ਅਧਿਆਇ ਦਾ ਇੱਕੋ-ਇੱਕ ਪੂਰੀ ਤਰ੍ਹਾਂ ਅਭਿਆਸ-ਅਧਾਰਿਤ ਅਤੇ ਤੈਨਾਤ ਕਰਨ ਯੋਗ ਪਾਠ ਹੈ। ਪਾਠ 2 ਅਧਿਆਇ 6 ਵਿੱਚ ਹੈ (ਇਹ ਤੈਨਾਤੀ-ਪੂਰਵ ਯੋਜਨਾਬੰਦੀ ਨਾਲ ਸਾਂਝਾ ਹੈ), ਅਤੇ [Retail Multi-Agent Solution](../../examples/retail-scenario.md) ਇੱਕ ਆਰਕੀਟੈਕਚਰ ਬਲੂਪ੍ਰਿੰਟ ਹੈ—ਡਿਜ਼ਾਈਨ ਦਾ ਹਵਾਲਾ, ਇੱਕ-ਕਮਾਂਡ ਵਾਲਾ ਟੈਂਪਲੇਟ ਨਹੀਂ।

---

## 🚀 ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ

```bash
# Option 1: Deploy the multi-agent template used in Lesson 1
azd init --template Azure-Samples/contoso-creative-writer .
azd up

# Option 2: Initialize a Foundry agent interactively with the GA bundle
azd ext install microsoft.foundry
azd ai agent init
azd up
```

> **ਕਿਹੜਾ ਤਰੀਕਾ?** ਵਰਤੋ `azd init --template` ਕਾਰਜਸ਼ੀਲ ਨਮੂਨੇ ਤੋਂ ਸ਼ੁਰੂ ਕਰਨ ਲਈ। `azd ai agent init` ਇਸਨੂੰ ਇੰਟਰਐਕਟਿਵ ਢੰਗ ਨਾਲ ਵਰਤੋ, ਜਾਂ `azd ai agent init --template <path-to-azure.yaml>` ਮੌਜੂਦਾ ਏਜੰਟ ਪ੍ਰੋਜੈਕਟ ਅਪਣਾਉਣ ਲਈ। ਵੇਖੋ [AZD AI CLI ਹਵਾਲਾ](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) ਵਰਜਨ ਦੀਆਂ ਲੋੜਾਂ ਅਤੇ ਮੁਲਾਂਕਣ ਮਾਈਗ੍ਰੇਸ਼ਨ ਲਈ।

ਇਹ ਵਿਕਲਪ ਵੱਖ-ਵੱਖ ਖਾਲੀ ਫੋਲਡਰਾਂ ਵਿੱਚ ਚਲਾਓ। GA Foundry ਵਰਕਫਲੋ ਲਈ ਲੋੜੀਂਦਾ ਹੈ `azd >= 1.37.0`; ਇਸਦਾ ਇੰਟਰਐਕਟਿਵ ਪ੍ਰਵਾਹ ਤਾਲਮੇਲ ਵਾਲੇ ਪਾਠ ਵਿੱਚ ਕਸਟਮ Service Bus ਪਾਈਪਲਾਈਨ ਤਿਆਰ ਨਹੀਂ ਕਰਦਾ। ਸਥਾਨਕ ਜਾਂਚ, ਕੋਡ ਤੈਨਾਤੀ ਅਤੇ ਨਵੇਂ ਜਾਂ ਮੁੜ ਵਰਤੇ ਪ੍ਰੋਜੈਕਟ ਦੀ ਸਫ਼ਾਈ ਲਈ, ਇਸ ਦੀ ਪਾਲਣਾ ਕਰੋ [ਹੋਸਟ ਕੀਤੇ ਏਜੰਟ ਦੀ ਪੜਾਅ-ਦਰ-ਪੜਾਅ ਜਾਣ-ਪਛਾਣ](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga).

---

## 🤖 ਬਹੁ-ਏਜੰਟ ਆਰਕੀਟੈਕਚਰ

```mermaid
graph TD
    Orchestrator[Orchestrator Agent<br/>Routes requests, manages workflow] --> Customer[Customer Agent<br/>User queries, preferences]
    Orchestrator --> Inventory[Inventory Agent<br/>Stock levels, orders]
```

---

## 🎯 ਵਿਸ਼ੇਸ਼ ਹੱਲ: Retail Multi-Agent

ਇਹ [Retail Multi-Agent Solution](../../examples/retail-scenario.md) ਹੇਠਾਂ ਦਿੱਤੇ ਆਰਕੀਟੈਕਚਰ ਦਾ ਪ੍ਰਸਤਾਵ ਰੱਖਦਾ ਹੈ; ਇਹ ਏਜੰਟ ਇਸਦੇ ਸਥਾਨਾਪਨ
ਕੰਟੇਨਰਾਂ ਵਿੱਚ ਲਾਗੂ ਨਹੀਂ ਕੀਤੇ ਗਏ
:

- **ਗਾਹਕ ਏਜੰਟ**: ਵਰਤੋਂਕਾਰ ਦੀਆਂ ਬੇਨਤੀਆਂ ਅਤੇ ਪਸੰਦਾਂ ਸੰਭਾਲਦਾ ਹੈ
- **ਵਸਤੂ-ਸੂਚੀ ਏਜੰਟ**: ਸਟਾਕ ਅਤੇ ਆਰਡਰ ਦੀ ਪ੍ਰਕਿਰਿਆ ਸੰਭਾਲਦਾ ਹੈ
- **ਆਰਕੇਸਟ੍ਰੇਟਰ**: ਏਜੰਟਾਂ ਵਿਚਕਾਰ ਤਾਲਮੇਲ ਕਰਦਾ ਹੈ
- **ਸਾਂਝੀ ਮੈਮੋਰੀ**: ਏਜੰਟਾਂ ਵਿਚਕਾਰ ਸੰਦਰਭ ਪ੍ਰਬੰਧਨ

### ਵਰਤੀਆਂ ਗਈਆਂ ਸੇਵਾਵਾਂ

| ਸੇਵਾ | ਉਦੇਸ਼ |
|---------|---------|
| Microsoft Foundry Models | ਭਾਸ਼ਾ ਦੀ ਸਮਝ |
| Azure AI Search | ਉਤਪਾਦ ਕੈਟਾਲਾਗ |
| Cosmos DB | ਏਜੰਟ ਦੀ ਸਥਿਤੀ ਅਤੇ ਮੈਮੋਰੀ |
| Container Apps | ਏਜੰਟ ਹੋਸਟਿੰਗ |
| Application Insights | ਨਿਗਰਾਨੀ |

---

## 🔗 ਨੈਵੀਗੇਸ਼ਨ

| ਦਿਸ਼ਾ | ਅਧਿਆਇ |
|-----------|---------|
| **ਪਿਛਲਾ** | [ਅਧਿਆਇ 4: ਇਨਫ੍ਰਾਸਟ੍ਰਕਚਰ](../chapter-04-infrastructure/README.md) |
| **ਅਗਲਾ** | [ਅਧਿਆਇ 6: ਤੈਨਾਤੀ-ਪੂਰਵ](../chapter-06-pre-deployment/README.md) |

---

## 📖 ਸੰਬੰਧਿਤ ਸਰੋਤ

- [AI ਏਜੰਟ ਮਾਰਗਦਰਸ਼ਿਕਾ](../chapter-02-ai-development/agents.md)
- [ਉਤਪਾਦਨ AI ਦੇ ਅਮਲ](../chapter-08-production/production-ai-practices.md)
- [AI ਸਮੱਸਿਆ-ਨਿਵਾਰਣ](../chapter-07-troubleshooting/ai-troubleshooting.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->