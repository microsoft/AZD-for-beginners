# ਅਧਿਆਇ 4: ਕੋਡ ਵਜੋਂ ਬੁਨਿਆਦੀ ਢਾਂਚਾ ਅਤੇ ਡਿਪਲੌਇਮੈਂਟ

**📚 ਕੋਰਸ**: [ਸ਼ੁਰੂਆਤ ਕਰਨ ਵਾਲਿਆਂ ਲਈ AZD](../../README.md) | **⏱️ ਮਿਆਦ**: 2-3 ਘੰਟੇ ਪੜ੍ਹਨ ਲਈ; ਡਿਪਲੌਇਮੈਂਟ ਅਭਿਆਸਾਂ ਲਈ ਵਾਧੂ ਸਮਾਂ ਰੱਖੋ | **⭐ ਜਟਿਲਤਾ**: ਦਰਮਿਆਨਾ

---

## ਸੰਖੇਪ ਜਾਣਕਾਰੀ

ਇਸ ਅਧਿਆਇ ਵਿੱਚ ਕੋਡ ਵਜੋਂ ਬੁਨਿਆਦੀ ਢਾਂਚੇ (IaC) ਦੇ ਪੈਟਰਨ, Bicep ਟੈਂਪਲੇਟਾਂ, ਸਰੋਤਾਂ ਦੀ ਵਿਵਸਥਾ ਅਤੇ Azure Developer CLI ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਡਿਪਲੌਇਮੈਂਟ ਰਣਨੀਤੀਆਂ ਬਾਰੇ ਦੱਸਿਆ ਗਿਆ ਹੈ।

> **ਸਮੀਖਿਆ ਦਾ ਦਾਇਰਾ:** ਅਧਿਆਇ ਦੇ ਕਮਾਂਡਾਂ ਦੀ ਸਮੀਖਿਆ `azd 1.37.2` ਨਵੰਬਰ ਵਿੱਚ ਕੀਤੀ ਗਈ ਸੀ।
> ਵੱਖਰੀ [ਦਸੰਬਰ ਦੇ ਨਮੂਨਾ ਪ੍ਰਮਾਣੀਕਰਨ](../../examples/VALIDATION.md) ਵਿੱਚ
> `azd 1.40.2` ਅਤੇ ਇਸ ਵਿੱਚ ਚੁਣੀਆਂ ਹੋਈਆਂ ਲਾਈਵ Azure ਜਾਂਚਾਂ ਸ਼ਾਮਲ ਹਨ, ਹਰ ਪਾਠ ਦੇ ਟੁਕੜੇ ਦੀ ਨਹੀਂ।

## ਸਿੱਖਣ ਦੇ ਉਦੇਸ਼

ਇਸ ਅਧਿਆਇ ਨੂੰ ਪੂਰਾ ਕਰਨ ਤੋਂ ਬਾਅਦ, ਤੁਸੀਂ:
- Bicep ਟੈਂਪਲੇਟ ਦੀ ਬਣਤਰ ਅਤੇ ਸਿੰਟੈਕਸ ਸਮਝੋਗੇ
- Azure ਸਰੋਤਾਂ ਦੀ ਵਿਵਸਥਾ ਕਰੋਗੇ `azd provision`
- ਐਪਲੀਕੇਸ਼ਨਾਂ ਨੂੰ ਡਿਪਲੌਇ ਕਰੋਗੇ `azd deploy`
- ਬਲੂ-ਗ੍ਰੀਨ ਅਤੇ ਰੋਲਿੰਗ ਡਿਪਲੌਇਮੈਂਟ ਰਣਨੀਤੀਆਂ ਲਾਗੂ ਕਰੋਗੇ

---

## 📚 ਪਾਠ

| # | ਪਾਠ | ਵੇਰਵਾ | ਸਮਾਂ |
|---|--------|-------------|------|
| 1 | [ਸਰੋਤਾਂ ਦੀ ਵਿਵਸਥਾ](provisioning.md) | AZD ਨਾਲ Azure ਸਰੋਤਾਂ ਦਾ ਪ੍ਰਬੰਧਨ | 45 ਮਿੰਟ |
| 2 | [ਡਿਪਲੌਇਮੈਂਟ ਗਾਈਡ](deployment-guide.md) | ਐਪਲੀਕੇਸ਼ਨ ਡਿਪਲੌਇਮੈਂਟ ਰਣਨੀਤੀਆਂ | 45 ਮਿੰਟ |
| 3 | [ਆਪਣਾ ਟੈਂਪਲੇਟ ਬਣਾਉਣਾ](custom-templates.md) | ਮੁੜ ਵਰਤਣਯੋਗ azd ਟੈਂਪਲੇਟ ਬਣਾਓ ਅਤੇ ਪ੍ਰਕਾਸ਼ਿਤ ਕਰੋ | 30 ਮਿੰਟ |

---

## 🚀 ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ

ਰਿਪੋਜ਼ਟਰੀ ਦੇ ਰੂਟ ਤੋਂ, Docker ਚੱਲਦਾ ਰੱਖ ਕੇ ਸੰਭਾਲਿਆ ਹੋਇਆ Flask ਨਮੂਨਾ ਵਰਤੋ।
ਪਹਿਲਾਂ ਪ੍ਰੀਵਿਊ ਕਰੋ, ਫਿਰ ਸਿਰਫ਼ ਆਪਣੇ ਚੁਣੇ ਹੋਏ ਸਿੱਖਣ ਵਾਤਾਵਰਣ ਵਿੱਚ ਸਰੋਤਾਂ ਦੀ ਵਿਵਸਥਾ ਕਰੋ ਅਤੇ ਡਿਪਲੌਇ ਕਰੋ।

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new infrastructure-practice

# Preview what will be created
azd provision --preview

# Provision infrastructure only
azd provision

# Deploy code only
azd deploy

# Verify the application, not just provisioning
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

ਇਸ ਦੀ ਬਜਾਏ, `azd up` ਵਿਵਸਥਾ ਅਤੇ ਡਿਪਲੌਇਮੈਂਟ ਦੋਵੇਂ ਕਰਦਾ ਹੈ; ਇਸਨੂੰ
ਇੱਕ ਹੋਰ ਲਾਜ਼ਮੀ ਕਦਮ ਵਜੋਂ ਨਾ ਚਲਾਓ। ਪੁਸ਼ਟੀ ਕਰਨ ਤੋਂ ਬਾਅਦ, ਸਮੀਖਿਆ ਕਰੋ `azd down` ਅਤੇ ਪੁਸ਼ਟੀ ਕਰੋ
ਚੁਣੇ ਹੋਏ ਵਾਤਾਵਰਣ ਦੇ ਸਰੋਤਾਂ ਨੂੰ ਹਟਾਉਣ ਦੀ।

---

## 📁 AZD ਪ੍ਰੋਜੈਕਟ ਦੀ ਬਣਤਰ

```
my-project/
├── azure.yaml            # ← Project definition
├── infra/                # ← Infrastructure as Code
│   ├── main.bicep        # Entry point
│   ├── main.parameters.json
│   └── modules/          # Reusable components
│       ├── web.bicep
│       └── database.bicep
└── src/                  # Application code
    └── api/
```

---

## 🔧 ਜ਼ਰੂਰੀ ਕਮਾਂਡਾਂ

| ਕਮਾਂਡ | ਵੇਰਵਾ |
|---------|-------------|
| `azd init` | ਪ੍ਰੋਜੈਕਟ ਸ਼ੁਰੂ ਕਰੋ |
| `azd provision` | Azure ਸਰੋਤ ਬਣਾਓ |
| `azd deploy` | ਐਪਲੀਕੇਸ਼ਨ ਕੋਡ ਡਿਪਲੌਇ ਕਰੋ |
| `azd up` | ਵਿਵਸਥਾ + ਡਿਪਲੌਇਮੈਂਟ |
| `azd down` | ਚੁਣੇ ਹੋਏ ਵਾਤਾਵਰਣ ਦੇ ਪ੍ਰਬੰਧਿਤ ਸਰੋਤਾਂ ਦੀ ਸਮੀਖਿਆ ਕਰੋ ਅਤੇ ਮਿਟਾਓ |

---

## 🔗 ਨੈਵੀਗੇਸ਼ਨ

| ਦਿਸ਼ਾ | ਅਧਿਆਇ |
|-----------|---------|
| **ਪਿਛਲਾ** | [ਅਧਿਆਇ 3: ਸੰਰਚਨਾ](../chapter-03-configuration/README.md) |
| **ਅਗਲਾ** | [ਅਧਿਆਇ 5: ਬਹੁ-ਏਜੰਟ ਹੱਲ](../chapter-05-multi-agent/README.md) |

---

## 📖 ਸੰਬੰਧਿਤ ਸਰੋਤ

- [ਡਿਪਲੌਇਮੈਂਟ ਤੋਂ ਪਹਿਲਾਂ ਦੀਆਂ ਜਾਂਚਾਂ](../chapter-06-pre-deployment/README.md)
- [ਕੰਟੇਨਰ ਐਪ ਦੀਆਂ ਉਦਾਹਰਨਾਂ](../../examples/container-app/README.md)
- [ਡਾਟਾਬੇਸ ਐਪ ਦੀ ਉਦਾਹਰਨ](../../examples/database-app/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->