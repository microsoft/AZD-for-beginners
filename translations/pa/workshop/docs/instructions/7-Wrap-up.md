# 7. ਸਮਾਪਤੀ ਅਤੇ ਅਗਲੇ ਕਦਮ

> [!TIP]
> **ਮੁੱਖ ਸਿੱਖਣਯੋਗ ਗੱਲਾਂ ਹਨ**

    - [ ] AZD templates accelerate AI application development from days to hours
    - [ ] The Discovery → Deployment → Customization methodology provides a structured learning path
    - [ ] GitHub Copilot with MCP servers enables natural language exploration of complex codebases
    - [ ] Microsoft Foundry provides built-in observability, evaluation, and security testing

---

## 1. ਤੁਸੀਂ ਕੀ ਹਾਸਲ ਕੀਤਾ

ਵਧਾਈਆਂ! ਇਸ ਵਰਕਸ਼ਾਪ ਵਿੱਚ, ਤੁਸੀਂ ਸਫਲਤਾਪੂਰਵਕ:

| ਮੋਡੀਊਲ | ਪ੍ਰਾਪਤੀ |
|:---|:---|
| **ਮੋਡੀਊਲ 1** | Azure Developer CLI ਬਾਰੇ ਜਾਣਿਆ ਅਤੇ ਇੱਕ AI ਟੈਂਪਲੇਟ ਚੁਣਿਆ |
| **ਮੋਡੀਊਲ 2** | AI ਏਜੰਟਾਂ ਦਾ ਪੂਰਾ ਹੱਲ ਡਿਪਲੌਇ ਅਤੇ ਪ੍ਰਮਾਣਿਤ ਕੀਤਾ |
| **ਮੋਡੀਊਲ 3** | ਇਸਦੀ ਆਰਕੀਟੈਕਚਰ ਸਮਝਣ ਲਈ ਟੈਂਪਲੇਟ ਨੂੰ ਖੋਲ੍ਹ ਕੇ ਦੇਖਿਆ |
| **ਮੋਡੀਊਲ 4** | `azure.yaml` ਕੌਂਫਿਗਰੇਸ਼ਨ ਅਤੇ ਲਾਈਫਸਾਈਕਲ ਹੁੱਕਾਂ ਦੀ ਪੜਚੋਲ ਕੀਤੀ |
| **ਮੋਡੀਊਲ 5** | ਆਪਣੇ ਖ਼ਾਸ ਮਾਮਲੇ ਲਈ ਟੈਂਪਲੇਟ ਨੂੰ ਅਨੁਕੂਲਿਤ ਕੀਤਾ |
| **ਮੋਡੀਊਲ 6** | ਬੁਨਿਆਦੀ ਢਾਂਚੇ ਨੂੰ ਸੁਰੱਖਿਅਤ ਢੰਗ ਨਾਲ ਹਟਾਇਆ ਅਤੇ ਸਰੋਤਾਂ ਦਾ ਪ੍ਰਬੰਧਨ ਕੀਤਾ |

---

## 2. ਮੁਹਾਰਤ ਹਾਸਲ ਕੀਤੇ ਮੁੱਖ ਸੰਕਲਪ

### Azure Developer CLI (azd)
- `azd init` - ਟੈਂਪਲੇਟਾਂ ਤੋਂ ਪ੍ਰੋਜੈਕਟ ਸ਼ੁਰੂ ਕਰੋ
- `azd up` - ਇੱਕ ਕਮਾਂਡ ਨਾਲ ਸਰੋਤ ਮੁਹੱਈਆ ਕਰੋ ਅਤੇ ਡਿਪਲੌਇ ਕਰੋ
- `azd env` - ਵਾਤਾਵਰਨ ਵੇਰੀਏਬਲਾਂ ਦਾ ਪ੍ਰਬੰਧਨ ਕਰੋ
- `azd down` - ਸਰੋਤਾਂ ਨੂੰ ਸੁਰੱਖਿਅਤ ਢੰਗ ਨਾਲ ਸਾਫ਼ ਕਰੋ

### AZD ਟੈਂਪਲੇਟ ਦੀ ਬਣਤਰ
- `azure.yaml` - ਕੌਂਫਿਗਰੇਸ਼ਨ ਅਤੇ ਡਿਪਲੌਇਮੈਂਟ ਹੁੱਕ
- `infra/` - Bicep ਇਨਫ੍ਰਾਸਟ੍ਰਕਚਰ-ਐਜ਼-ਕੋਡ
- `src/` - ਐਪਲੀਕੇਸ਼ਨ ਦਾ ਸਰੋਤ ਕੋਡ
- `scripts/` - ਆਟੋਮੇਸ਼ਨ ਅਤੇ ਸੈੱਟਅੱਪ ਸਕ੍ਰਿਪਟਾਂ

### Microsoft Foundry ਦੀਆਂ ਸਮਰੱਥਾਵਾਂ
- ਬੁੱਧੀਮਾਨ ਸਹਾਇਕਾਂ ਲਈ AI Agent Service
- ਗਿਆਨ ਪ੍ਰਾਪਤੀ ਲਈ File Search ਅਤੇ Azure AI Search
- ਬਿਲਟ-ਇਨ ਟ੍ਰੇਸਿੰਗ, ਨਿਗਰਾਨੀ ਅਤੇ ਮੁਲਾਂਕਣ
- AI ਸੁਰੱਖਿਆ ਦੀ ਪੁਸ਼ਟੀ ਲਈ ਰੈੱਡ ਟੀਮਿੰਗ

---

## 3. ਆਪਣੀ ਸਿੱਖਣ ਯਾਤਰਾ ਜਾਰੀ ਰੱਖੋ

### ਅਗਲੇ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੇ ਕਦਮ

| ਰਾਹ | ਸਰੋਤ | ਸਮਾਂ |
|:---|:---|:---|
| **ਪੂਰਾ ਕੋਰਸ** | [ਸ਼ੁਰੂਆਤੀਆਂ ਲਈ AZD ਪਾਠਕ੍ਰਮ](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) | ਆਪਣੀ ਰਫ਼ਤਾਰ ਨਾਲ |
| **ਹੋਰ ਟੈਂਪਲੇਟ ਅਜ਼ਮਾਓ** | [Microsoft Foundry Templates](https://ai.azure.com/templates) | 1-2 ਘੰਟੇ |
| **ਡੂੰਘਾਈ ਨਾਲ ਜਾਣੋ** | [Azure Developer CLI ਦਸਤਾਵੇਜ਼](https://learn.microsoft.com/azure/developer/azure-developer-cli/) | ਲਗਾਤਾਰ |
| **ਭਾਈਚਾਰਾ** | [Azure Discord](https://aka.ms/foundry/discord) | ਅੱਜ ਹੀ ਸ਼ਾਮਲ ਹੋਵੋ! |

### ਅਗਲੇ ਅਜ਼ਮਾਉਣ ਲਈ ਸੁਝਾਏ ਟੈਂਪਲੇਟ

1. **[AI ਚੈਟ ਨਾਲ ਸ਼ੁਰੂਆਤ ਕਰੋ](https://github.com/Azure-Samples/get-started-with-ai-chat)** - ਆਪਣੇ ਡੇਟਾ ਨਾਲ ਬੁਨਿਆਦੀ ਚੈਟ
2. **[Azure Search OpenAI ਡੈਮੋ](https://github.com/Azure-Samples/azure-search-openai-demo)** - ਉੱਨਤ RAG ਪੈਟਰਨ
3. **[Contoso Chat](https://github.com/Azure-Samples/contoso-chat)** - ਐਂਟਰਪ੍ਰਾਈਜ਼ ਰਿਟੇਲ ਦੇ ਮਾਮਲੇ

---

## 4. ਵਰਕਸ਼ਾਪ ਚੁਣੌਤੀ

ਆਪਣੇ ਹੁਨਰਾਂ ਦੀ ਪਰਖ ਕਰਨ ਲਈ ਤਿਆਰ ਹੋ? ਇਹ ਚੁਣੌਤੀਆਂ ਅਜ਼ਮਾਓ:

| ਚੁਣੌਤੀ | ਵੇਰਵਾ | ਮੁਸ਼ਕਲਤਾ |
|:---|:---|:---|
| **1. ਮਲਟੀ-ਏਜੰਟ ਦ੍ਰਿਸ਼** | ਕਿਸੇ ਹੋਰ ਉਦਯੋਗ (ਜਿਵੇਂ ਕਿ ਸਿਹਤ ਸੰਭਾਲ, ਵਿੱਤ) ਲਈ ਡਿਪਲੌਇ ਅਤੇ ਅਨੁਕੂਲਿਤ ਕਰੋ | ⭐⭐ |
| **2. ਕਸਟਮ ਗਿਆਨ ਅਧਾਰ** | ਆਪਣੀਆਂ ਡੇਟਾ ਫਾਈਲਾਂ ਸ਼ਾਮਲ ਕਰੋ ਅਤੇ ਇੱਕ ਕਸਟਮ ਖੋਜ ਇੰਡੈਕਸ ਬਣਾਓ | ⭐⭐⭐ |
| **3. ਪ੍ਰੋਡਕਸ਼ਨ ਡਿਪਲੌਇਮੈਂਟ** | `azd pipeline config` ਦੀ ਵਰਤੋਂ ਕਰਕੇ GitHub Actions ਨਾਲ CI/CD ਸੈੱਟ ਅੱਪ ਕਰੋ | ⭐⭐⭐⭐ |

---

## 5. ਆਪਣਾ ਫੀਡਬੈਕ ਸਾਂਝਾ ਕਰੋ

ਤੁਹਾਡਾ ਫੀਡਬੈਕ ਇਸ ਵਰਕਸ਼ਾਪ ਨੂੰ ਬਿਹਤਰ ਬਣਾਉਣ ਵਿੱਚ ਸਾਡੀ ਮਦਦ ਕਰਦਾ ਹੈ!

- **GitHub Issues**: [ਫੀਡਬੈਕ ਦਿਓ](https://github.com/microsoft/azd-for-beginners/issues) - `Workshop` ਟੈਗ ਲਗਾਓ
- **Discord**: [Microsoft Foundry Discord](https://aka.ms/foundry/discord) ਨਾਲ ਜੁੜੋ - `#get-help` ਵਿੱਚ ਪੋਸਟ ਕਰੋ
- **ਯੋਗਦਾਨ**: ਪੁਲ ਰਿਕਵੈਸਟ ਭੇਜ ਕੇ ਵਰਕਸ਼ਾਪ ਨੂੰ ਬਿਹਤਰ ਬਣਾਉਣ ਵਿੱਚ ਮਦਦ ਕਰੋ!

---

## ਧੰਨਵਾਦ! 🎉

AZD for AI Developers ਵਰਕਸ਼ਾਪ ਪੂਰੀ ਕਰਨ ਲਈ ਤੁਹਾਡਾ ਧੰਨਵਾਦ। ਸਾਨੂੰ ਉਮੀਦ ਹੈ ਕਿ ਇਸ ਤਜਰਬੇ ਨੇ ਤੁਹਾਨੂੰ Azure 'ਤੇ AI ਐਪਲੀਕੇਸ਼ਨਾਂ ਬਣਾਉਣ ਅਤੇ ਡਿਪਲੌਇ ਕਰਨ ਲਈ ਹੁਨਰ ਅਤੇ ਆਤਮ-ਵਿਸ਼ਵਾਸ ਦਿੱਤਾ ਹੈ।

**ਬਣਾਉਂਦੇ ਰਹੋ, ਸਿੱਖਦੇ ਰਹੋ, ਅਤੇ Azure AI ਡਿਵੈਲਪਰ ਭਾਈਚਾਰੇ ਵਿੱਚ ਤੁਹਾਡਾ ਸਵਾਗਤ ਹੈ!**

---

| | |
|:---|:---|
| **📚 ਕੋਰਸ ਦਾ ਮੁੱਖ ਪੰਨਾ** | [ਸ਼ੁਰੂਆਤੀਆਂ ਲਈ AZD](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) |
| **📖 ਦਸਤਾਵੇਜ਼** | [Azure Developer CLI ਦਸਤਾਵੇਜ਼](https://learn.microsoft.com/azure/developer/azure-developer-cli/) |
| **🛠️ AI ਟੈਂਪਲੇਟ** | [Microsoft Foundry Templates](https://ai.azure.com/templates) |
| **💬 ਭਾਈਚਾਰਾ** | [Azure Discord](https://aka.ms/foundry/discord) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->