# ਉਦਾਹਰਨਾਂ — ਅੰਗਰੇਜ਼ੀ ਸਰੋਤ ਅਤੇ Azure ਨਮੂਨੇ

ਇਹ ਸਿੱਖਣ ਲਈ ਨਮੂਨੇ ਹਨ, ਉਤਪਾਦਨ ਲਈ ਪ੍ਰਮਾਣਿਤ ਐਪਲੀਕੇਸ਼ਨਾਂ ਨਹੀਂ। ਹਰੇਕ
ਉਦਾਹਰਨ ਦੀਆਂ ਪੂਰਵ-ਲੋੜਾਂ, ਸੀਮਾਵਾਂ, ਲਾਗਤਾਂ ਅਤੇ ਸਫ਼ਾਈ ਹਦਾਇਤਾਂ
ਕਮਾਂਡਾਂ ਚਲਾਉਣ ਤੋਂ ਪਹਿਲਾਂ ਪੜ੍ਹੋ। ਆਪਣੀ ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਵਿੱਚ Azure ਦੀ ਉਪਲਬਧਤਾ ਅਤੇ ਕੋਟੇ ਦੀ ਜਾਂਚ ਕਰੋ।

- [ਕੋਰਸ ਦਾ ਮੁੱਖ ਪੰਨਾ](../README.md)
- [ਸਥਾਪਨਾ](../docs/chapter-01-foundation/installation.md)
- [ਸਮੱਸਿਆ ਨਿਵਾਰਣ](../docs/chapter-07-troubleshooting/common-issues.md)

## ਲੋਕਲ ਤੌਰ 'ਤੇ ਅਸਲ ਵਿੱਚ ਕੀ ਮੌਜੂਦ ਹੈ

ਇੱਥੇ ਹਨ **ਚਾਰ ਐਪਲੀਕੇਸ਼ਨ ਨਮੂਨੇ** ਅਤੇ **ਇੱਕ ਬੁਨਿਆਦੀ ਢਾਂਚੇ ਦਾ ਖਾਕਾ**:

| ਉਦਾਹਰਨ | ਲੋਕਲ ਇੰਪਲੀਮੈਂਟੇਸ਼ਨ | ਸਿੱਖਣ ਦਾ ਮੁੱਖ ਵਿਸ਼ਾ | ਪੱਧਰ |
|---|---|---|---|
| [ਸਧਾਰਨ Flask API](../../../examples/container-app/simple-flask-api) | Flask CRUD API, Dockerfile, Bicep, `azure.yaml` | ਕੰਟੇਨਰ ਡਿਪਲੋਇਮੈਂਟ, ਪ੍ਰੋਬ, ਲੌਗ | ਸ਼ੁਰੂਆਤੀ |
| [ਦੋ-ਸੇਵਾ ਮਾਈਕ੍ਰੋਸਰਵਿਸਿਜ਼](../../../examples/container-app/microservices) | Node.js ਗੇਟਵੇ ਅਤੇ ਸਿਰਫ਼ ਪੜ੍ਹਨ ਲਈ Python ਉਤਪਾਦ ਸੇਵਾ, Dockerfiles, Bicep, `azure.yaml` | ਅੰਦਰੂਨੀ HTTPS ਸੰਚਾਰ, ਸੁਤੰਤਰ ਸਕੇਲਿੰਗ | ਦਰਮਿਆਨਾ |
| [ਡੇਟਾਬੇਸ ਐਪ](../../../examples/database-app) | Flask ਰੀਡ API, Azure SQL, App Service, Bicep, `azure.yaml` | SQL ਕਨੈਕਟੀਵਿਟੀ, ਸ਼ੁਰੂਆਤੀਕਰਨ, ਲੌਗ | ਦਰਮਿਆਨਾ |
| [Azure OpenAI ਚੈਟ](../../../examples/azure-openai-chat) | ਲੋਕਲ Python CLI, Azure OpenAI ਅਤੇ Key Vault Bicep, ਸਿਰਫ਼ ਬੁਨਿਆਦੀ ਢਾਂਚਾ `azure.yaml` | ਮਾਡਲ ਪ੍ਰੋਵਿਜ਼ਨਿੰਗ, ਚੈਟ ਇਤਿਹਾਸ, ਟੋਕਨ ਅਨੁਮਾਨ | ਦਰਮਿਆਨਾ |
| [ਰਿਟੇਲ ਬੁਨਿਆਦੀ ਢਾਂਚਾ](../../../examples/retail-multiagent-arm-template) | ARM ਟੈਂਪਲੇਟ, ਪੈਰਾਮੀਟਰ, Bash ਡਿਪਲੋਇਮੈਂਟ ਸਕ੍ਰਿਪਟ; **ਸਿਰਫ਼ hello-world ਕੰਟੇਨਰ** | ਭਵਿੱਖ ਦੀ ਮਲਟੀ-ਏਜੰਟ ਐਪਲੀਕੇਸ਼ਨ ਲਈ ਬੁਨਿਆਦੀ ਢਾਂਚਾ | ਉੱਨਤ |

ਇਹ [ਰਿਟੇਲ ਦ੍ਰਿਸ਼](retail-scenario.md) ਇੱਕ **ਆਰਕੀਟੈਕਚਰ ਦਾ ਖਾਕਾ ਹੈ**, ਨਾ ਕਿ
ਪੂਰੀ ਮਲਟੀ-ਏਜੰਟ ਇੰਪਲੀਮੈਂਟੇਸ਼ਨ। ਕੋਈ ਰਿਟੇਲ ਏਜੰਟ ਕੋਡ, ਚੈਟ ਫਰੰਟਐਂਡ, ਰਾਊਟਰ
API, ਸਰਚ ਡੇਟਾ ਪਾਈਪਲਾਈਨ, ਮੁਲਾਂਕਣ CLI, ਆਟੋਮੈਟਿਕ ਫੇਲਓਵਰ ਜਾਂ ਉਤਪਾਦਨ ਲਈ
ਮਜ਼ਬੂਤੀਕਰਨ ਸ਼ਾਮਲ ਨਹੀਂ ਹੈ। ਇਨ੍ਹਾਂ ਨੂੰ ਵੱਖਰੇ ਤੌਰ 'ਤੇ ਡਿਜ਼ਾਈਨ, ਤਿਆਰ ਅਤੇ ਟੈਸਟ ਕਰਨਾ ਪਵੇਗਾ।

ਇਹ [ਮਾਈਕ੍ਰੋਸਰਵਿਸਿਜ਼ ਦੀ ਸੰਖੇਪ ਜਾਣਕਾਰੀ](microservices/README.md) ਚਲਾਏ ਜਾ ਸਕਣ ਵਾਲੇ
ਦੋ-ਸੇਵਾ ਨਮੂਨੇ ਵੱਲ ਇਸ਼ਾਰਾ ਕਰਦੀ ਹੈ; ਇਹ ਕੋਈ ਹੋਰ ਡਿਪਲੋਇਮੈਂਟ ਡਾਇਰੈਕਟਰੀ ਨਹੀਂ ਹੈ।

## ਸਿਫ਼ਾਰਸ਼ੀ ਸਿੱਖਣ ਦਾ ਕ੍ਰਮ

1. Flask API ਡਿਪਲੋਇ ਕਰੋ ਅਤੇ ਜਾਂਚੋ `/health` ਅਤੇ CRUD ਕਾਰਵਾਈਆਂ।
2. ਡੇਟਾਬੇਸ ਐਪ ਡਿਪਲੋਇ ਕਰੋ ਅਤੇ ਇਸ ਦੇ ਪਹਿਲਾਂ ਤੋਂ ਦਰਜ ਪੰਜ ਉਤਪਾਦਾਂ ਦੀ ਜਾਂਚ ਕਰੋ।
3. ਦੋ-ਸੇਵਾ ਉਦਾਹਰਨ ਡਿਪਲੋਇ ਕਰੋ ਅਤੇ ਗੇਟਵੇ ਤੋਂ ਉਤਪਾਦ ਸੇਵਾ ਤੱਕ ਦੀਆਂ ਬੇਨਤੀਆਂ ਦੀ ਜਾਂਚ ਕਰੋ।
4. ਚੈਟ ਸਰੋਤ ਪ੍ਰੋਵਿਜ਼ਨ ਕਰੋ ਅਤੇ ਇੰਟਰਐਕਟਿਵ CLI ਚਲਾਓ **ਲੋਕਲ ਤੌਰ 'ਤੇ**.
5. ਕਾਰਜਸ਼ੀਲ ਉਦਾਹਰਨਾਂ ਪੂਰੀਆਂ ਕਰਨ ਤੋਂ ਬਾਅਦ ਰਿਟੇਲ ਖਾਕੇ ਦਾ ਅਧਿਐਨ ਕਰੋ।

ਪੂਰਵ-ਲੋੜਾਂ ਅਤੇ ਤਸਦੀਕ ਸਮੇਤ ਹਰੇਕ ਐਪਲੀਕੇਸ਼ਨ ਨਮੂਨੇ ਲਈ ਲਗਭਗ
30–60 ਮਿੰਟ ਰੱਖੋ। ਰਿਟੇਲ ਇੰਪਲੀਮੈਂਟੇਸ਼ਨ ਇੱਕ ਵੱਖਰਾ ਵਿਕਾਸ ਪ੍ਰੋਜੈਕਟ ਹੈ,
30 ਮਿੰਟ ਦੀ ਵਰਕਸ਼ਾਪ ਨਹੀਂ। ਇਸ ਦਾ ਆਰਕੀਟੈਕਚਰ ਪੜ੍ਹਨ ਲਈ ਲਗਭਗ 2–3 ਘੰਟੇ ਲੱਗਦੇ ਹਨ; ਇੰਪਲੀਮੈਂਟੇਸ਼ਨ
ਅਤੇ ਉਤਪਾਦਨ ਲਈ ਤਿਆਰੀ ਵਿੱਚ ਗਾਈਡ ਵਿੱਚ ਦਿੱਤੇ ਮਿਸਾਲੀ
80–120 ਵਿਕਾਸ ਘੰਟਿਆਂ ਨਾਲੋਂ ਕਾਫ਼ੀ ਵੱਧ ਸਮਾਂ ਲੱਗ ਸਕਦਾ ਹੈ।

## ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ

ਪਹਿਲੇ ਕੰਟੇਨਰ ਨਮੂਨੇ ਲਈ, ਰਿਪੋਜ਼ਟਰੀ ਦੇ ਰੂਟ ਤੋਂ:

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

ਉਮੀਦ ਕੀਤੀ ਜਾਂਦੀ ਹੈ: HTTP 200 ਅਤੇ ਇਸ ਨੂੰ ਰੱਖਣ ਵਾਲਾ JSON `"status": "healthy"`.
ਲੋਕਲ ਕੰਟੇਨਰ ਬਿਲਡ ਲਈ Docker ਚੱਲਣਾ ਲਾਜ਼ਮੀ ਹੈ।

ਚੈਟ ਲਈ, ਪਾਲਣਾ ਕਰੋ [ਚੈਟ README ਦੀ](azure-openai-chat/README.md): ਵਰਤੋ
`azd provision`, Key Vault ਤੋਂ ਮੌਜੂਦਾ ਸ਼ੈੱਲ ਵਿੱਚ API ਕੁੰਜੀ ਲੋਡ ਕਰੋ, ਇੰਸਟਾਲ ਕਰੋ
`src/requirements.txt`, ਅਤੇ ਚਲਾਓ `python src/chat.py`। ਕੋਈ ਹੋਸਟ ਕੀਤੀ ਚੈਟ ਸੇਵਾ ਨਹੀਂ ਹੈ।

ਰਿਟੇਲ ਲਈ, ਵਰਤੋ [ARM ਗਾਈਡ](retail-multiagent-arm-template/README.md).
ਇਸ ਵਿੱਚ ਨਹੀਂ ਹੈ `azure.yaml` ਅਤੇ ਇਸ ਨੂੰ **ਨਹੀਂ** ਡਿਪਲੋਇ ਜਾਂ ਹਟਾਇਆ ਜਾਂਦਾ ਇਨ੍ਹਾਂ ਨਾਲ `azd up`/`azd down`.

## ਲਾਗਤਾਂ ਅਤੇ ਸੀਮਾਵਾਂ

- ਸਾਰੀਆਂ ਡਿਪਲੋਇਮੈਂਟਾਂ ਬਿਲਯੋਗ Azure ਸਰੋਤ ਬਣਾਉਂਦੀਆਂ ਹਨ। ਜ਼ੀਰੋ ਤੱਕ ਸਕੇਲਿੰਗ ਸਿਰਫ਼
  ਐਪ ਕੰਪਿਊਟ 'ਤੇ ਲਾਗੂ ਹੁੰਦੀ ਹੈ; ਇਹ ਰਜਿਸਟਰੀ, ਡੇਟਾਬੇਸ, ਸਟੋਰੇਜ, ਸਰਚ ਜਾਂ ਲੌਗ ਦੀਆਂ ਲਾਗਤਾਂ ਖਤਮ ਨਹੀਂ ਕਰਦੀ।
- ਸਹੀ ਕੀਮਤਾਂ ਖੇਤਰ, ਮੁਦਰਾ, ਟ੍ਰੈਫ਼ਿਕ, ਮਾਡਲ/SKU ਅਤੇ ਰਿਟੈਂਸ਼ਨ 'ਤੇ ਨਿਰਭਰ ਕਰਦੀਆਂ ਹਨ।
  ਵਰਤੋ [Azure ਕੀਮਤ ਕੈਲਕੁਲੇਟਰ](https://azure.microsoft.com/pricing/calculator/)
  ਡਿਪਲੋਇਮੈਂਟ ਤੋਂ ਪਹਿਲਾਂ ਅਤੇ Azure Cost Management ਵਿੱਚ ਬਜਟ ਕੌਂਫਿਗਰ ਕਰੋ।
- Flask CRUD ਡੇਟਾ ਮੈਮਰੀ ਵਿੱਚ ਹੁੰਦਾ ਹੈ ਅਤੇ ਡਿਫਾਲਟ ਤੌਰ 'ਤੇ ਇੱਕ ਵਰਕਰ ਅਤੇ ਵੱਧ ਤੋਂ ਵੱਧ ਇੱਕ ਰੈਪਲਿਕਾ ਤੱਕ
  ਸੀਮਿਤ ਹੈ। ਰੀਸਟਾਰਟ ਕਰਨ ਜਾਂ ਜ਼ੀਰੋ ਤੱਕ ਸਕੇਲ ਕਰਨ 'ਤੇ ਇਹ ਗਾਇਬ ਹੋ ਜਾਂਦਾ ਹੈ। ਇਹ ਟਿਕਾਊ ਸਟੋਰੇਜ ਨਹੀਂ ਹੈ।
- ਉਤਪਾਦ ਮਾਈਕ੍ਰੋਸਰਵਿਸ ਸਿਰਫ਼ GET ਐਂਡਪੌਇੰਟ ਉਪਲਬਧ ਕਰਵਾਉਂਦੀ ਹੈ। ਕੋਈ ਆਰਡਰ ਸੇਵਾ, ਯੂਜ਼ਰ
  ਸੇਵਾ, ਡੇਟਾਬੇਸ, Service Bus, C#, ਜਾਂ Go ਇੰਪਲੀਮੈਂਟੇਸ਼ਨ ਸ਼ਾਮਲ ਨਹੀਂ ਹੈ।
- Application Insights ਸਰੋਤ ਹਰ ਐਪਲੀਕੇਸ਼ਨ ਵਿੱਚ ਆਪਣੇ ਆਪ ਇੰਸਟਰੂਮੈਂਟੇਸ਼ਨ ਨਹੀਂ ਜੋੜਦੇ।
  ਅਸਲ ਵਿੱਚ ਕਿਹੜੀ ਟੈਲੀਮੈਟਰੀ ਭੇਜੀ ਜਾਂਦੀ ਹੈ, ਇਸ ਲਈ ਹਰੇਕ ਉਦਾਹਰਨ ਦੇਖੋ।
- ਨਮੂਨੇ ਐਪਲੀਕੇਸ਼ਨ ਪ੍ਰਮਾਣਿਕਤਾ ਲਾਗੂ ਨਹੀਂ ਕਰਦੇ। ਉਤਪਾਦਨ ਤੋਂ ਪਹਿਲਾਂ ਪਛਾਣ, ਅਧਿਕਾਰ,
  ਸਥਾਈ ਸਟੋਰੇਜ, ਨੈੱਟਵਰਕ ਨਿਯੰਤਰਣ, ਟੈਸਟ ਅਤੇ ਸੰਚਾਲਨ ਪ੍ਰਕਿਰਿਆਵਾਂ ਜੋੜੋ।

## ਬਾਹਰੀ Azure ਨਮੂਨੇ — ਵੱਖਰੇ ਤੌਰ 'ਤੇ ਕਲੋਨ ਕਰੋ

ਇਹ ਲਿੰਕ ਵੱਖਰੀਆਂ ਰਿਪੋਜ਼ਟਰੀਆਂ ਦੇ ਹਵਾਲੇ ਹਨ, **ਲੋਕਲ ਉਦਾਹਰਨਾਂ ਨਹੀਂ**.
ਉਨ੍ਹਾਂ ਦੇ ਰੱਖ-ਰਖਾਅਕਰਤਾ ਸੈੱਟਅੱਪ ਹਦਾਇਤਾਂ, ਇੰਪਲੀਮੈਂਟੇਸ਼ਨ, ਨਿਰਭਰਤਾਵਾਂ ਅਤੇ ਲਾਗਤਾਂ ਲਈ ਜ਼ਿੰਮੇਵਾਰ ਹਨ।

| ਨਮੂਨਾ | ਮੁੱਖ ਵਿਸ਼ਾ |
|---|---|
| [Node.js + MongoDB ਟੂਡੂ](https://github.com/Azure-Samples/todo-nodejs-mongo) | ਡੇਟਾਬੇਸ ਨਾਲ Node.js ਐਪਲੀਕੇਸ਼ਨ |
| [C# + SQL ਟੂਡੂ](https://github.com/Azure-Samples/todo-csharp-sql) | C# ਅਤੇ Azure SQL |
| [Static Web Apps + Functions](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) | C ਨਾਲ ਸਟੈਟਿਕ ਫਰੰਟਐਂਡ# Functions ਅਤੇ SQL |
| [Python Functions + MongoDB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) | Python ਸਰਵਰਲੈੱਸ ਐਪਲੀਕੇਸ਼ਨ |
| [Container Apps ਸਟੋਰ API](https://github.com/Azure-Samples/container-apps-store-api-microservice) | ਕੰਟੇਨਰਾਈਜ਼ਡ ਸਟੋਰ ਬੈਕਐਂਡ |
| [AI ਚੈਟ ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ](https://github.com/Azure-Samples/get-started-with-ai-chat) | AI ਚੈਟ ਐਪਲੀਕੇਸ਼ਨ |
| [AI ਏਜੰਟਾਂ ਦੀ ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ](https://github.com/Azure-Samples/get-started-with-ai-agents) | ਏਜੰਟ ਐਪਲੀਕੇਸ਼ਨ |
| [Search + OpenAI ਡੈਮੋ](https://github.com/Azure-Samples/azure-search-openai-demo) | ਸਰਚ ਅਤੇ ਹਵਾਲਿਆਂ ਨਾਲ RAG |
| [Contoso Chat](https://github.com/Azure-Samples/contoso-chat) | ਗੱਲਬਾਤੀ AI ਨਮੂਨਾ |
| [Container Apps 'ਤੇ Java](https://github.com/Azure-Samples/java-on-aca) | Java ਮਾਈਕ੍ਰੋਸਰਵਿਸਿਜ਼ |

ਹੋਰ ਪ੍ਰੋਜੈਕਟ ਲੱਭੋ [AZD ਟੈਂਪਲੇਟ ਗੈਲਰੀ ਵਿੱਚ](https://azure.github.io/awesome-azd/).
ਇਹ ਨਾ ਮੰਨੋ ਕਿ ਕੋਈ ਬਾਹਰੀ ਪ੍ਰੋਜੈਕਟ ਸਮਰਥਨ ਕਰਦਾ ਹੈ `azd` ਜਦੋਂ ਤੱਕ ਉਸ ਦਾ ਮੌਜੂਦਾ README ਨਹੀਂ ਦੇਖ ਲੈਂਦੇ।

## ਰਿਪੋਜ਼ਟਰੀ ਦੀ ਬਣਤਰ

```text
examples/
├── azure-openai-chat/               # Local CLI + model infrastructure
├── container-app/
│   ├── simple-flask-api/            # Single Flask API
│   └── microservices/               # Gateway + read-only product service
├── database-app/                    # Flask + Azure SQL on App Service
├── microservices/README.md          # Navigation to the canonical example
├── retail-multiagent-arm-template/  # Infrastructure scaffold only
└── retail-scenario.md               # Architecture blueprint
```

ਇੱਥੇ ਕੋਈ ਸਾਂਝਾ `configurations/`, `scripts/`, ਜਾਂ ਟੈਸਟ ਡਾਇਰੈਕਟਰੀ ਹੋਣ ਦਾ ਵਾਅਦਾ ਨਹੀਂ ਕਰਦਾ
ਇਹ ਸੂਚੀ-ਪੱਤਰ। ਅਸਲ ਫਾਈਲਾਂ ਅਤੇ ਵਿਕਲਪਿਕ ਵਿਸਥਾਰ ਦੇ ਵਿਚਾਰ ਹਰੇਕ ਗਾਈਡ ਵਿੱਚ ਦਰਸਾਏ ਗਏ ਹਨ।

## ਸਫ਼ਾਈ

ਚਾਰ AZD ਨਮੂਨਿਆਂ ਲਈ, ਇਹ ਚਲਾਓ **ਚੁਣੀ ਹੋਈ ਨਮੂਨਾ ਡਾਇਰੈਕਟਰੀ ਤੋਂ**:

```bash
azd down
```

ਮਿਟਾਉਣ ਦੇ ਪ੍ਰੌਂਪਟ ਦੀ ਸਮੀਖਿਆ ਕਰੋ। ਰਿਟੇਲ ਲਈ, ਸਿਰਫ਼ ਉਹ ਸਮਰਪਿਤ ਰਿਸੋਰਸ ਗਰੁੱਪ ਮਿਟਾਓ
ਜੋ ਤੁਸੀਂ ਬਣਾਇਆ ਸੀ, ਇਸ ਦੀ ARM ਗਾਈਡ ਦੀਆਂ ਹਦਾਇਤਾਂ ਵਰਤ ਕੇ। Azure Cost Management ਦੀ ਜਾਂਚ ਕਰੋ
ਸਫ਼ਾਈ ਤੋਂ ਬਾਅਦ; ਬਿਲਿੰਗ ਡੇਟਾ ਬਾਅਦ ਵਿੱਚ ਆ ਸਕਦਾ ਹੈ।

## ਯੋਗਦਾਨ

ਹਰੇਕ ਐਪਲੀਕੇਸ਼ਨ ਨਮੂਨੇ ਨਾਲ ਸਰੋਤ, ਬੁਨਿਆਦੀ ਢਾਂਚਾ, ਡਿਪਲੋਇਮੈਂਟ ਕੌਂਫਿਗਰੇਸ਼ਨ, ਅਮਲਯੋਗ ਸੈੱਟਅੱਪ ਅਤੇ
ਤਸਦੀਕ ਦੇ ਕਦਮ, ਸੀਮਾਵਾਂ ਅਤੇ ਸਫ਼ਾਈ ਹਦਾਇਤਾਂ
ਸ਼ਾਮਲ ਕਰੋ। ਸਿਰਫ਼ ਆਰਕੀਟੈਕਚਰ ਵਾਲੀ ਸਮੱਗਰੀ ਅਤੇ ਅਧੂਰੇ ਸਨਿੱਪਟ ਸਪੱਸ਼ਟ ਤੌਰ 'ਤੇ ਲੇਬਲ ਕਰੋ।
ਡਿਪਲੋਇਮੈਂਟ, ਕਾਰਜਸ਼ੀਲਤਾ ਅਤੇ ਸੰਚਾਲਨ ਦੇ ਟੈਸਟਾਂ ਤੋਂ ਬਿਨਾਂ ਉਤਪਾਦਨ ਲਈ ਤਿਆਰ ਹੋਣ ਦਾ ਦਾਅਵਾ ਨਾ ਕਰੋ।

[ਅਕਸਰ ਪੁੱਛੇ ਜਾਂਦੇ ਸਵਾਲ](../resources/faq.md) · [ਅਧਿਐਨ ਗਾਈਡ](../resources/study-guide.md) ·
[ਸਮੱਸਿਆ ਦੀ ਰਿਪੋਰਟ ਕਰੋ](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->