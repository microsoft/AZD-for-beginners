# ਅਧਿਆਇ 1: ਬੁਨਿਆਦ ਅਤੇ ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ

**📚 ਕੋਰਸ**: [ਸ਼ੁਰੂਆਤ ਕਰਨ ਵਾਲਿਆਂ ਲਈ AZD](../../README.md) | **⏱️ ਮਿਆਦ**: ਪਹਿਲੀ ਡਿਪਲੌਇਮੈਂਟ ਸਮੇਤ 75-120 ਮਿੰਟ; ਵਾਧੂ ਅਭਿਆਸਾਂ ਲਈ ਹੋਰ ਸਮਾਂ ਲੱਗੇਗਾ | **⭐ ਜਟਿਲਤਾ**: ਸ਼ੁਰੂਆਤੀ

---

## ਸੰਖੇਪ ਜਾਣਕਾਰੀ

ਇਹ ਅਧਿਆਇ Azure Developer CLI (azd) ਦੇ ਬੁਨਿਆਦੀ ਸਿਧਾਂਤਾਂ ਨਾਲ ਜਾਣੂ ਕਰਵਾਉਂਦਾ ਹੈ। ਤੁਸੀਂ ਮੁੱਖ ਧਾਰਨਾਵਾਂ ਸਿੱਖੋਗੇ, ਟੂਲ ਸਥਾਪਤ ਕਰੋਗੇ ਅਤੇ ਆਪਣੀ ਪਹਿਲੀ ਐਪਲੀਕੇਸ਼ਨ Azure 'ਤੇ ਡਿਪਲੌਇ ਕਰੋਗੇ।

> **ਸਮੀਖਿਆ ਦਾ ਦਾਇਰਾ:** ਅਧਿਆਇ ਦੇ ਕਮਾਂਡਾਂ ਦੀ ਸਮੀਖਿਆ `azd 1.37.2` ਨਵੰਬਰ ਵਿੱਚ ਕੀਤੀ ਗਈ।
> ਵੱਖਰੀ [ਦਸੰਬਰ ਦੇ ਨਮੂਨੇ ਦੀ ਜਾਂਚ](../../examples/VALIDATION.md) ਵਰਤਦੀ ਹੈ
> `azd 1.40.2` ਅਤੇ ਇਸ ਵਿੱਚ ਚੁਣੀਆਂ ਹੋਈਆਂ ਲਾਈਵ Azure ਜਾਂਚਾਂ ਸ਼ਾਮਲ ਹਨ, ਹਰ ਪਾਠ ਦੇ ਟੁਕੜੇ ਦੀ ਨਹੀਂ।

## ਸਿੱਖਣ ਦੇ ਉਦੇਸ਼

ਇਸ ਅਧਿਆਇ ਨੂੰ ਪੂਰਾ ਕਰਨ 'ਤੇ, ਤੁਸੀਂ:
- ਸਮਝੋਗੇ ਕਿ Azure Developer CLI ਕੀ ਹੈ ਅਤੇ ਇਹ Azure CLI ਤੋਂ ਕਿਵੇਂ ਵੱਖਰਾ ਹੈ
- ਆਪਣੇ ਪਲੇਟਫਾਰਮ 'ਤੇ AZD ਸਥਾਪਤ ਅਤੇ ਕੌਂਫਿਗਰ ਕਰੋਗੇ
- ਆਪਣੀ ਪਹਿਲੀ ਐਪਲੀਕੇਸ਼ਨ Azure 'ਤੇ ਡਿਪਲੌਇ ਕਰੋਗੇ `azd up`
- ਸਰੋਤਾਂ ਨੂੰ ਸਾਫ਼ ਕਰੋਗੇ `azd down`

---

## 📚 ਪਾਠ

| # | ਪਾਠ | ਵੇਰਵਾ | ਸਮਾਂ |
|---|--------|-------------|------|
| 1 | [AZD ਦੀਆਂ ਬੁਨਿਆਦੀ ਗੱਲਾਂ](azd-basics.md) | ਮੁੱਖ ਧਾਰਨਾਵਾਂ, ਸ਼ਬਦਾਵਲੀ ਅਤੇ ਪ੍ਰੋਜੈਕਟ ਦੀ ਬਣਤਰ | 15 ਮਿੰਟ |
| 2 | [ਸਥਾਪਨਾ ਅਤੇ ਸੈੱਟਅੱਪ](installation.md) | ਪਲੇਟਫਾਰਮ-ਵਿਸ਼ੇਸ਼ ਸਥਾਪਨਾ ਗਾਈਡਾਂ | 10 ਮਿੰਟ |
| 3 | [ਤੁਹਾਡਾ ਪਹਿਲਾ ਪ੍ਰੋਜੈਕਟ](first-project.md) | ਵਿਹਾਰਕ ਅਭਿਆਸ: Azure 'ਤੇ ਵੈੱਬ ਐਪ ਡਿਪਲੌਇ ਕਰੋ | 20 ਮਿੰਟ |
| 4 | [ਆਪਣੀ ਐਪ ਲਿਆਓ](bring-your-own-app.md) | ਆਪਣੇ ਮੌਜੂਦਾ ਪ੍ਰੋਜੈਕਟ ਵਿੱਚ azd ਸ਼ਾਮਲ ਕਰੋ | 15 ਮਿੰਟ |
| 5 | [Dev Containers ਅਤੇ Codespaces](dev-containers.md) | dev containers ਨਾਲ ਦੁਹਰਾਏ ਜਾ ਸਕਣ ਵਾਲੇ azd ਵਾਤਾਵਰਣ | 15 ਮਿੰਟ |

---

## ✅ ਇੱਥੋਂ ਸ਼ੁਰੂ ਕਰੋ: ਆਪਣੇ ਸੈੱਟਅੱਪ ਦੀ ਜਾਂਚ ਕਰੋ

ਸ਼ੁਰੂ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ, ਪੁਸ਼ਟੀ ਕਰੋ ਕਿ ਤੁਹਾਡੀ ਸਥਾਨਕ ਮਸ਼ੀਨ ਅਧਿਆਇ 1 ਦੇ ਟੈਂਪਲੇਟ ਲਈ ਤਿਆਰ ਹੈ:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

ਜੇ ਸਕ੍ਰਿਪਟ ਗੁੰਮ ਟੂਲਾਂ ਦੀ ਰਿਪੋਰਟ ਕਰਦੀ ਹੈ, ਤਾਂ ਪਹਿਲਾਂ ਉਹਨਾਂ ਨੂੰ ਠੀਕ ਕਰੋ ਅਤੇ ਫਿਰ ਅਧਿਆਇ ਜਾਰੀ ਰੱਖੋ।

---

## 🚀 ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ

Docker ਚੱਲਦਾ ਹੋਇਆ ਹੋਵੇ ਤਾਂ ਰਿਪੋਜ਼ਟਰੀ ਦੇ ਰੂਟ ਤੋਂ ਇਹ Bash ਕਮਾਂਡਾਂ ਚਲਾਓ। ਵਰਤੋ
ਸੰਭਾਲਿਆ ਜਾਂਦਾ ਸਥਾਨਕ Flask ਨਮੂਨਾ; ਪੁਰਾਣੇ todo ਟੈਂਪਲੇਟ ਆਰਕਾਈਵ ਕੀਤੇ ਗਏ ਹਨ।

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

ਉਮੀਦ ਕੀਤੀ ਸਿਹਤ ਜਾਂਚ ਦਾ ਜਵਾਬ: HTTP 200 ਅਤੇ `"status": "healthy"`ਦੇ ਨਾਲ।
[ਨਮੂਨਾ ਗਾਈਡ](../../../../examples/container-app/simple-flask-api) CRUD ਜਾਂਚਾਂ ਲਈ।
Azure ਵਿੱਚ ਸਰੋਤ ਹਟਾਏ ਜਾਣ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ; ਮੂਲ ਰੂਪ ਵਿੱਚ force ਜਾਂ purge ਦੀ ਵਰਤੋਂ ਨਾ ਕਰੋ।

---

## ✅ ਸਫਲਤਾ ਦੇ ਮਾਪਦੰਡ

ਇਸ ਅਧਿਆਇ ਨੂੰ ਪੂਰਾ ਕਰਨ ਤੋਂ ਬਾਅਦ, ਤੁਹਾਨੂੰ ਇਹ ਕਰਨ ਦੇ ਯੋਗ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ:

```bash
azd version              # Shows installed version
azd env list             # Lists the initialized environment
azd up                   # Deploys to Azure
azd show                 # Displays running app URL
azd down                 # Review and remove the selected environment
```

---

## 🔗 ਨੈਵੀਗੇਸ਼ਨ

| ਦਿਸ਼ਾ | ਅਧਿਆਇ |
|-----------|---------|
| **ਅਗਲਾ** | [ਅਧਿਆਇ 2: AI-ਪਹਿਲਾ ਵਿਕਾਸ](../chapter-02-ai-development/README.md) |
| **ਇੱਥੇ ਜਾਓ** | [ਅਧਿਆਇ 3: ਕੌਂਫਿਗਰੇਸ਼ਨ](../chapter-03-configuration/README.md) |

---

## 📖 ਸੰਬੰਧਿਤ ਸਰੋਤ

- [ਕਮਾਂਡਾਂ ਦੀ ਸੰਖੇਪ ਸੂਚੀ](../../resources/cheat-sheet.md)
- [ਅਕਸਰ ਪੁੱਛੇ ਜਾਂਦੇ ਸਵਾਲ](../../resources/faq.md)
- [ਸ਼ਬਦਾਵਲੀ](../../resources/glossary.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->