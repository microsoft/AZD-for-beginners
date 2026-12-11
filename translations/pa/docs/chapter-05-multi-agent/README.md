# ਅਧਿਆਇ 5: ਬਹੁ-ਏਜੰਟ AI ਹੱਲ

**📚 ਕੋਰਸ**: [ਸ਼ੁਰੂਆਤੀਆਂ ਲਈ AZD](../../README.md) | **⏱️ ਮਿਆਦ**: 2-3 ਘੰਟੇ | **⭐ ਜਟਿਲਤਾ**: ਉੱਨਤ

---

## ਸੰਖੇਪ ਜਾਣਕਾਰੀ

ਇਸ ਅਧਿਆਇ ਵਿੱਚ ਗੁੰਝਲਦਾਰ ਦ੍ਰਿਸ਼ਾਂ ਲਈ ਉੱਨਤ ਬਹੁ-ਏਜੰਟ ਆਰਕੀਟੈਕਚਰ ਪੈਟਰਨਾਂ, ਏਜੰਟ ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ ਅਤੇ ਉਤਪਾਦਨ ਲਈ ਤਿਆਰ AI ਤੈਨਾਤੀਆਂ ਬਾਰੇ ਦੱਸਿਆ ਗਿਆ ਹੈ।

> ਕਮਾਂਡ ਮਾਰਗਦਰਸ਼ਨ ਜਾਰੀ ਕੀਤੇ `azd 1.37.2` ਹਵਾਲੇ ਨਾਲ ਜਾਂਚਿਆ ਗਿਆ ਹੈ। ਕਲਾਊਡ ਤੈਨਾਤੀਆਂ ਨਹੀਂ ਕੀਤੀਆਂ ਗਈਆਂ।

## ਸਿੱਖਣ ਦੇ ਉਦੇਸ਼

ਇਸ ਅਧਿਆਇ ਨੂੰ ਪੂਰਾ ਕਰਨ ਤੋਂ ਬਾਅਦ, ਤੁਸੀਂ:
- ਬਹੁ-ਏਜੰਟ ਆਰਕੀਟੈਕਚਰ ਪੈਟਰਨਾਂ ਨੂੰ ਸਮਝੋਗੇ
- ਤਾਲਮੇਲ ਵਾਲੇ AI ਏਜੰਟ ਸਿਸਟਮ ਤੈਨਾਤ ਕਰੋਗੇ
- ਏਜੰਟਾਂ ਵਿਚਕਾਰ ਸੰਚਾਰ ਲਾਗੂ ਕਰੋਗੇ
- ਉਤਪਾਦਨ ਲਈ ਤਿਆਰ ਬਹੁ-ਏਜੰਟ ਹੱਲ ਬਣਾਓਗੇ

---

## 📚 ਪਾਠ

| # | ਪਾਠ | ਵੇਰਵਾ | ਸਮਾਂ |
|---|--------|-------------|------|
| 1 | [ਬਹੁ-ਏਜੰਟ ਦੇ ਮੂਲ ਸਿਧਾਂਤ](multi-agent-basics.md) | ਅਭਿਆਸ: `azd up` ਨਾਲ ਚੱਲ ਰਹੀ ਬਹੁ-ਏਜੰਟ ਐਪ ਤੈਨਾਤ ਕਰੋ | 45 ਮਿੰਟ |
| 2 | [ਤਾਲਮੇਲ ਪੈਟਰਨ](../chapter-06-pre-deployment/coordination-patterns.md) | ਏਜੰਟ ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ ਰਣਨੀਤੀਆਂ (ਅਧਿਆਇ 6 ਵਿੱਚ ਜਾਰੀ) | 30 ਮਿੰਟ |
| 3 | [ARM ਟੈਂਪਲੇਟ ਤੈਨਾਤੀ](../../examples/retail-multiagent-arm-template/README.md) | ਇੱਕ-ਕਲਿੱਕ ਤੈਨਾਤੀ ਦੀ ਉਦਾਹਰਨ | 30 ਮਿੰਟ |

> **ਪਾਠ 1 ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ।** ਇਹ ਇਸ ਅਧਿਆਇ ਦਾ ਇਕੱਲਾ ਪੂਰੀ ਤਰ੍ਹਾਂ ਅਭਿਆਸ-ਆਧਾਰਿਤ, ਤੈਨਾਤ ਕਰਨ ਯੋਗ ਪਾਠ ਹੈ। ਪਾਠ 2 ਅਧਿਆਇ 6 ਵਿੱਚ ਹੈ (ਇਹ ਤੈਨਾਤੀ-ਪੂਰਵ ਯੋਜਨਾਬੰਦੀ ਨਾਲ ਸਾਂਝਾ ਹੈ), ਅਤੇ [ਰਿਟੇਲ ਬਹੁ-ਏਜੰਟ ਹੱਲ](../../examples/retail-scenario.md) ਇੱਕ ਆਰਕੀਟੈਕਚਰ ਬਲੂਪ੍ਰਿੰਟ ਹੈ—ਇੱਕ ਡਿਜ਼ਾਈਨ ਹਵਾਲਾ, ਨਾ ਕਿ ਇੱਕ-ਕਮਾਂਡ ਟੈਂਪਲੇਟ।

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

> **ਕਿਹੜਾ ਤਰੀਕਾ?** ਕੰਮ ਕਰਦੇ ਨਮੂਨੇ ਤੋਂ ਸ਼ੁਰੂ ਕਰਨ ਲਈ `azd init --template` ਵਰਤੋ। ਇੰਟਰੈਕਟਿਵ ਤਰੀਕੇ ਨਾਲ `azd ai agent init` ਵਰਤੋ, ਜਾਂ ਮੌਜੂਦਾ ਏਜੰਟ ਪ੍ਰੋਜੈਕਟ ਅਪਣਾਉਣ ਲਈ `azd ai agent init --template <path-to-azure.yaml>` ਵਰਤੋ। ਵਰਜਨ ਲੋੜਾਂ ਅਤੇ ਮੁਲਾਂਕਣ ਮਾਈਗ੍ਰੇਸ਼ਨ ਲਈ [AZD AI CLI ਹਵਾਲਾ](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) ਵੇਖੋ।

ਇਹ ਵਿਕਲਪ ਵੱਖ-ਵੱਖ ਖਾਲੀ ਫੋਲਡਰਾਂ ਵਿੱਚ ਚਲਾਓ। GA Foundry ਵਰਕਫਲੋ ਲਈ `azd >= 1.37.0` ਲਾਜ਼ਮੀ ਹੈ; ਇਸਦਾ ਇੰਟਰੈਕਟਿਵ ਪ੍ਰਵਾਹ ਤਾਲਮੇਲ ਪਾਠ ਵਿੱਚ ਦਿੱਤੀ ਕਸਟਮ Service Bus ਪਾਈਪਲਾਈਨ ਤਿਆਰ ਨਹੀਂ ਕਰਦਾ। ਸਥਾਨਕ ਜਾਂਚ, ਕੋਡ ਤੈਨਾਤੀ ਅਤੇ ਨਵੇਂ ਜਾਂ ਮੁੜ ਵਰਤੇ ਪ੍ਰੋਜੈਕਟ ਦੀ ਸਫ਼ਾਈ ਲਈ, [ਹੋਸਟ ਕੀਤੇ ਏਜੰਟ ਦੀ ਗਾਈਡ](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) ਦੀ ਪਾਲਣਾ ਕਰੋ।

---

## 🤖 ਬਹੁ-ਏਜੰਟ ਆਰਕੀਟੈਕਚਰ

```mermaid
graph TD
    Orchestrator[Orchestrator Agent<br/>Routes requests, manages workflow] --> Customer[Customer Agent<br/>User queries, preferences]
    Orchestrator --> Inventory[Inventory Agent<br/>Stock levels, orders]
```

---

## 🎯 ਪ੍ਰਮੁੱਖ ਹੱਲ: ਰਿਟੇਲ ਬਹੁ-ਏਜੰਟ

[ਰਿਟੇਲ ਬਹੁ-ਏਜੰਟ ਹੱਲ](../../examples/retail-scenario.md) ਇਹ ਦਰਸਾਉਂਦਾ ਹੈ:

- **ਗਾਹਕ ਏਜੰਟ**: ਵਰਤੋਂਕਾਰਾਂ ਨਾਲ ਗੱਲਬਾਤ ਅਤੇ ਉਨ੍ਹਾਂ ਦੀਆਂ ਪਸੰਦਾਂ ਸੰਭਾਲਦਾ ਹੈ
- **ਵਸਤੂ-ਸੂਚੀ ਏਜੰਟ**: ਸਟਾਕ ਅਤੇ ਆਰਡਰ ਪ੍ਰਕਿਰਿਆ ਦਾ ਪ੍ਰਬੰਧਨ ਕਰਦਾ ਹੈ
- **ਆਰਕੈਸਟ੍ਰੇਟਰ**: ਏਜੰਟਾਂ ਵਿਚਕਾਰ ਤਾਲਮੇਲ ਕਰਦਾ ਹੈ
- **ਸਾਂਝੀ ਮੈਮੋਰੀ**: ਏਜੰਟਾਂ ਵਿਚਕਾਰ ਸੰਦਰਭ ਦਾ ਪ੍ਰਬੰਧਨ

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
| **ਪਿਛਲਾ** | [ਅਧਿਆਇ 4: ਬੁਨਿਆਦੀ ਢਾਂਚਾ](../chapter-04-infrastructure/README.md) |
| **ਅਗਲਾ** | [ਅਧਿਆਇ 6: ਤੈਨਾਤੀ-ਪੂਰਵ](../chapter-06-pre-deployment/README.md) |

---

## 📖 ਸੰਬੰਧਿਤ ਸਰੋਤ

- [AI ਏਜੰਟਾਂ ਲਈ ਗਾਈਡ](../chapter-02-ai-development/agents.md)
- [ਉਤਪਾਦਨ AI ਦੇ ਅਮਲ](../chapter-08-production/production-ai-practices.md)
- [AI ਸਮੱਸਿਆ-ਨਿਵਾਰਣ](../chapter-07-troubleshooting/ai-troubleshooting.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->