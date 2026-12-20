# ਅਧਿਆਇ 3: ਕੌਂਫਿਗਰੇਸ਼ਨ ਅਤੇ ਪ੍ਰਮਾਣੀਕਰਨ

**📚 ਕੋਰਸ**: [AZD For Beginners](../../README.md) | **⏱️ ਮਿਆਦ**: ਇੰਟੀਗ੍ਰੇਸ਼ਨ ਅਭਿਆਸ ਸਮੇਤ 90-150 ਮਿੰਟ | **⭐ ਜਟਿਲਤਾ**: ਦਰਮਿਆਨਾ

---

## ਸੰਖੇਪ ਜਾਣਕਾਰੀ

ਇਸ ਅਧਿਆਇ ਵਿੱਚ Azure Developer CLI ਡਿਪਲੌਇਮੈਂਟਾਂ ਲਈ ਵਾਤਾਵਰਣ ਕੌਂਫਿਗਰੇਸ਼ਨ, ਪ੍ਰਮਾਣੀਕਰਨ ਦੇ ਤਰੀਕੇ ਅਤੇ ਸੁਰੱਖਿਆ ਦੇ ਸਭ ਤੋਂ ਵਧੀਆ ਅਮਲ ਸ਼ਾਮਲ ਹਨ।

> **ਸਮੀਖਿਆ ਦਾ ਦਾਇਰਾ:** ਅਧਿਆਇ ਦੀਆਂ ਕਮਾਂਡਾਂ ਦੀ ਸਮੀਖਿਆ ਇਸ ਦੇ ਮੁਤਾਬਕ ਕੀਤੀ ਗਈ `azd 1.37.2` ਨਵੰਬਰ ਵਿੱਚ।
> ਵੱਖਰੀ [ਦਸੰਬਰ ਦੇ ਨਮੂਨਾ ਪ੍ਰਮਾਣੀਕਰਨ](../../examples/VALIDATION.md) ਵਰਤਦੀ ਹੈ
> `azd 1.40.2` ਅਤੇ ਇਸ ਵਿੱਚ ਚੁਣੀਆਂ ਹੋਈਆਂ ਲਾਈਵ Azure ਜਾਂਚਾਂ ਸ਼ਾਮਲ ਹਨ, ਹਰ ਪਾਠ ਦਾ ਹਰ ਅੰਸ਼ ਨਹੀਂ।

## ਸਿੱਖਣ ਦੇ ਉਦੇਸ਼

ਇਸ ਅਧਿਆਇ ਨੂੰ ਪੂਰਾ ਕਰਨ ਤੋਂ ਬਾਅਦ, ਤੁਸੀਂ:
- AZD ਕੌਂਫਿਗਰੇਸ਼ਨ ਦੀ ਪਦਅਨੁਕ੍ਰਮ ਨੂੰ ਸਮਝੋਗੇ
- ਕਈ ਵਾਤਾਵਰਣਾਂ ਦਾ ਪ੍ਰਬੰਧਨ ਕਰੋਗੇ (ਵਿਕਾਸ, ਸਟੇਜਿੰਗ, ਪ੍ਰੋਡ)
- ਪ੍ਰਬੰਧਿਤ ਪਛਾਣਾਂ ਨਾਲ ਸੁਰੱਖਿਅਤ ਪ੍ਰਮਾਣੀਕਰਨ ਲਾਗੂ ਕਰੋਗੇ
- ਵਾਤਾਵਰਣ-ਵਿਸ਼ੇਸ਼ ਸੈਟਿੰਗਾਂ ਕੌਂਫਿਗਰ ਕਰੋਗੇ

---

## 📚 ਪਾਠ

| # | ਪਾਠ | ਵੇਰਵਾ | ਸਮਾਂ |
|---|--------|-------------|------|
| 1 | [ਕੌਂਫਿਗਰੇਸ਼ਨ ਗਾਈਡ](configuration.md) | ਵਾਤਾਵਰਣ ਸੈੱਟਅੱਪ ਅਤੇ ਪ੍ਰਬੰਧਨ | 30 ਮਿੰਟ |
| 2 | [ਪ੍ਰਮਾਣੀਕਰਨ ਅਤੇ ਸੁਰੱਖਿਆ](authsecurity.md) | ਪ੍ਰਬੰਧਿਤ ਪਛਾਣ ਅਤੇ RBAC ਦੇ ਤਰੀਕੇ | 30 ਮਿੰਟ |

---

## 🚀 ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ

ਦੇ ਰੂਟ ਤੋਂ ਚਲਾਓ **ਪਹਿਲਾਂ ਤੋਂ ਸ਼ੁਰੂਆਤੀਕ੍ਰਿਤ azd ਐਪਲੀਕੇਸ਼ਨ**, ਕੋਰਸ ਰਿਪੋਜ਼ਟਰੀ ਤੋਂ ਨਹੀਂ। ਜੇ ਇਹ ਪਹਿਲਾਂ ਹੀ ਮੌਜੂਦ ਹੋਣ ਤਾਂ ਅਣਵਰਤੇ ਵਾਤਾਵਰਣ ਨਾਮ ਵਰਤੋ।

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

`SKU_NAME` ਸਿਰਫ਼ ਉਦਾਹਰਨ ਵਜੋਂ ਹੈ: ਇਹ ਬੁਨਿਆਦੀ ਢਾਂਚੇ ਨੂੰ ਤਦ ਹੀ ਪ੍ਰਭਾਵਿਤ ਕਰਦਾ ਹੈ ਜੇ ਤੁਹਾਡਾ ਟੈਮਪਲੇਟ ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ ਇਸਦੀ ਵਰਤੋਂ ਕਰਦਾ ਹੋਵੇ। ਆਮ `azd env set` ਮੁੱਲ ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਸਾਦੇ ਪਾਠ ਵਿੱਚ ਸੰਭਾਲੇ ਜਾਂਦੇ ਹਨ; ਇਹ ਸੁਰੱਖਿਅਤ ਗੁਪਤ ਜਾਣਕਾਰੀ ਸਟੋਰ ਕਰਨ ਦੀ ਵਿਵਸਥਾ ਨਹੀਂ ਹੈ।

---

## 🔧 ਕੌਂਫਿਗਰੇਸ਼ਨ ਦੀ ਪਦਅਨੁਕ੍ਰਮ

ਕੌਂਫਿਗਰੇਸ਼ਨ ਦੇ ਤਿੰਨ ਵੱਖ-ਵੱਖ ਪੱਧਰਾਂ ਨੂੰ ਵੱਖਰਾ ਰੱਖੋ: ਗਲੋਬਲ ਪਸੰਦਾਂ (`azd config`), ਪ੍ਰੋਜੈਕਟ ਢਾਂਚਾ (`azure.yaml`), ਅਤੇ ਹਰੇਕ ਵਾਤਾਵਰਣ ਦੇ ਮੁੱਲ (`azd env`). ਫਲੈਗ ਸਿਰਫ਼ ਉਹਨਾਂ ਸੈਟਿੰਗਾਂ ਨੂੰ ਓਵਰਰਾਈਡ ਕਰਦੇ ਹਨ ਜਿਨ੍ਹਾਂ ਦਾ ਉਹ ਅਸਲ ਵਿੱਚ ਸਮਰਥਨ ਕਰਦੇ ਹਨ; ਵਾਤਾਵਰਣ ਦੇ ਮਨਮਾਨੇ ਵੇਰੀਏਬਲਾਂ ਨੂੰ `azure.yaml` ਜਾਂ Bicep ਉੱਤੇ ਲਾਗੂ ਕਰਨ ਲਈ ਕੋਈ ਸਰਬਵਿਆਪੀ ਓਵਰਲੇਅ ਨਹੀਂ ਹੈ।

---

## 🔐 ਸੁਰੱਖਿਆ ਦੇ ਸਭ ਤੋਂ ਵਧੀਆ ਅਮਲ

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

## 🔗 ਨੇਵੀਗੇਸ਼ਨ

| ਦਿਸ਼ਾ | ਅਧਿਆਇ |
|-----------|---------|
| **ਪਿਛਲਾ** | [ਅਧਿਆਇ 2: AI ਵਿਕਾਸ](../chapter-02-ai-development/README.md) |
| **ਅਗਲਾ** | [ਅਧਿਆਇ 4: ਬੁਨਿਆਦੀ ਢਾਂਚਾ](../chapter-04-infrastructure/README.md) |

---

## 📖 ਸੰਬੰਧਿਤ ਸਰੋਤ

- [ਡਿਪਲੌਇਮੈਂਟ ਤੋਂ ਪਹਿਲਾਂ ਦੀਆਂ ਜਾਂਚਾਂ](../chapter-06-pre-deployment/README.md)
- [ਸਮੱਸਿਆ-ਨਿਵਾਰਨ](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->