# 4. ਟੈਂਪਲੇਟ ਕੌਂਫਿਗਰ ਕਰੋ

> [!TIP]
> **ਇਸ ਮੋਡੀਊਲ ਦੇ ਅੰਤ ਤੱਕ, ਤੁਸੀਂ ਇਹ ਕਰ ਸਕੋਗੇ:**

    - [ ] Explain the purpose and structure of `azure.yaml`
    - [ ] Distinguish application services, infrastructure parameters, and lifecycle hooks
    - [ ] Configure the selected environment using inputs supported by the template
    - [ ] **Lab 4:** Review a configuration change before provisioning it

---

## 1. ਅਸਲ ਟੈਂਪਲੇਟ ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ

ਖੋਲ੍ਹੋ [`azure.yaml` AI ਏਜੰਟਾਂ ਨਾਲ ਸ਼ੁਰੂਆਤ ਕਰੋ ਵਿੱਚ](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/azure.yaml) ਉਸ ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ ਜਿਸਨੂੰ ਤੁਸੀਂ ਸ਼ੁਰੂ ਕੀਤਾ ਸੀ। ਅੱਪਸਟ੍ਰੀਮ ਟੈਂਪਲੇਟ ਇਸ ਵਰਕਸ਼ਾਪ ਤੋਂ ਸੁਤੰਤਰ ਤੌਰ 'ਤੇ ਬਦਲ ਸਕਦਾ ਹੈ। ਹੇਠਾਂ ਦਿੱਤੇ **ਅੰਸ਼** 4 ਨਵੰਬਰ, 2026 ਨੂੰ ਜਾਂਚਿਆ ਗਿਆ ਸੀ; ਇਹ ਪੂਰੀ ਫ਼ਾਈਲ ਦਾ ਬਦਲ ਨਹੀਂ ਹੈ:

```yaml
# yaml-language-server: $schema=https://raw.githubusercontent.com/Azure/azure-dev/main/schemas/v1.0/azure.yaml.json
name: azd-get-started-with-ai-agents
metadata:
  template: azd-get-started-with-ai-agents@2.5.0
requiredVersions:
  azd: ">=1.14.0"
services:
  api_and_frontend:
    project: ./src
    language: py
    host: containerapp
    docker:
      image: api_and_frontend
      remoteBuild: true
```

- `name` AZD ਪ੍ਰੋਜੈਕਟ ਦੀ ਪਛਾਣ ਕਰਦਾ ਹੈ; `metadata.template` ਟੈਂਪਲੇਟ ਦਾ ਵਰਜਨ ਦਰਜ ਕਰਦਾ ਹੈ।
- `requiredVersions.azd` ਟੈਂਪਲੇਟ ਲਈ ਘੱਟੋ-ਘੱਟ ਲੋੜ ਹੈ, ਪੁਰਾਣੇ CLI 'ਤੇ ਟਿਕੇ ਰਹਿਣ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਨਹੀਂ। AZD ਦਾ ਮੌਜੂਦਾ ਸਮਰਥਿਤ ਰਿਲੀਜ਼ ਵਰਤੋ।
- `services` ਐਪਲੀਕੇਸ਼ਨ ਡਿਪਲੌਇਮੈਂਟ ਟਾਰਗੇਟ ਪਰਿਭਾਸ਼ਿਤ ਕਰਦਾ ਹੈ। ਇਹ ਟੈਂਪਲੇਟ ਆਪਣੇ Python API ਅਤੇ ਫਰੰਟਐਂਡ ਨੂੰ ਇੱਕ Container Apps ਸੇਵਾ ਵਜੋਂ ਡਿਪਲੌਇ ਕਰਦਾ ਹੈ।
- `project` ਦੇ ਮੁਕਾਬਲੇ ਸਾਪੇਖ ਹੈ `azure.yaml`.
- `remoteBuild` ਰਿਮੋਟ ਕੰਟੇਨਰ ਬਿਲਡ ਦੀ ਬੇਨਤੀ ਕਰਦਾ ਹੈ। ਤੁਹਾਡੀ ਪਛਾਣ ਕੋਲ ਅਜੇ ਵੀ ਲੋੜੀਂਦੀਆਂ Azure ਇਜਾਜ਼ਤਾਂ ਹੋਣੀਆਂ ਚਾਹੀਦੀਆਂ ਹਨ।

ਟੈਂਪਲੇਟ ਦੀਆਂ Bicep ਫ਼ਾਈਲਾਂ `infra/`ਵਿੱਚ, ਸਿਰਫ਼ `services` ਸੂਚੀ ਹੀ ਨਹੀਂ, Microsoft Foundry, ਮਾਡਲ ਡਿਪਲੌਇਮੈਂਟ, ਸਟੋਰੇਜ ਅਤੇ ਵਿਕਲਪਿਕ AI Search ਵਰਗੇ ਸਰੋਤ ਵੀ ਘੋਸ਼ਿਤ ਕਰਦੀਆਂ ਹਨ।

## 2. ਲਾਈਫ਼ਸਾਈਕਲ ਹੁੱਕ ਸਮਝੋ

ਜਾਂਚੋ `hooks` ਸੈਕਸ਼ਨ ਅਤੇ ਇਸਦੇ ਹਵਾਲੇ ਕੀਤੇ ਸਕ੍ਰਿਪਟਾਂ ਨੂੰ ਟੈਂਪਲੇਟ ਚਲਾਉਣ ਤੋਂ ਪਹਿਲਾਂ। ਜਾਂਚੇ ਗਏ ਵਰਜਨ ਵਿੱਚ ਇਹ ਸ਼ਾਮਲ ਹਨ:

| ਹੁੱਕ | ਮਕਸਦ | ਮਹੱਤਵਪੂਰਨ ਵਿਹਾਰ |
|------|---------|--------------------|
| `preup` | ਟੈਂਪਲੇਟ ਦੇ ਇਨਪੁੱਟਾਂ ਦੀ ਜਾਂਚ ਕਰੋ, ਇਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿ `up` ਵਰਕਫ਼ਲੋ | ਪਲੇਟਫ਼ਾਰਮ-ਵਿਸ਼ੇਸ਼ ਸ਼ੈੱਲ ਸਕ੍ਰਿਪਟਾਂ ਅਸਫਲਤਾ ਹੋਣ 'ਤੇ ਵਰਕਫ਼ਲੋ ਰੋਕ ਸਕਦੀਆਂ ਹਨ |
| `postdeploy` | ਐਪਲੀਕੇਸ਼ਨ ਡਿਪਲੌਇਮੈਂਟ ਤੋਂ ਬਾਅਦ ਟੈਂਪਲੇਟ-ਵਿਸ਼ੇਸ਼ ਸੈੱਟਅੱਪ ਚਲਾਓ | ਜਾਂਚੋ `continueOnError` ਅਤੇ ਸਕ੍ਰਿਪਟ ਦਾ ਆਉਟਪੁੱਟ; ਸਫਲ ਡਿਪਲੌਇਮੈਂਟ ਇਸ ਗੱਲ ਦਾ ਸਬੂਤ ਨਹੀਂ ਕਿ ਹਰ ਸੈੱਟਅੱਪ ਕੰਮ ਸਫਲ ਹੋਇਆ |

ਇਸ ਵਰਜਨ ਵਿੱਚ **ਨਹੀਂ** ਪੁਰਾਣਾ `postprovision` / `write_env` ਹੁੱਕ ਸ਼ਾਮਲ ਹੈ, ਜੋ ਵਰਕਸ਼ਾਪ ਦੀ ਪਹਿਲਾਂ ਦੀ ਸਮੱਗਰੀ ਵਿੱਚ ਦਿਖਾਇਆ ਗਿਆ ਸੀ। ਹੁੱਕ ਦੇ ਉਹ ਹਵਾਲੇ ਨਾ ਕਾਪੀ ਕਰੋ ਜੋ ਹੁਣ ਮੌਜੂਦ ਨਾ ਰਹੀਆਂ ਸਕ੍ਰਿਪਟਾਂ ਵੱਲ ਇਸ਼ਾਰਾ ਕਰਦੇ ਹਨ।

ਹੁੱਕ ਕੁੰਜੀਆਂ ਲਾਈਫ਼ਸਾਈਕਲ ਇਵੈਂਟ ਚੁਣਦੀਆਂ ਹਨ; `posix` ਅਤੇ `windows` ਪਲੇਟਫ਼ਾਰਮ ਦੇ ਲਾਗੂਕਰਨ ਚੁਣਦੀਆਂ ਹਨ। `shell`, `run`, `interactive`ਅਤੇ `continueOnError` ਚਲਾਉਣ ਨੂੰ ਨਿਯੰਤਰਿਤ ਕਰਦੇ ਹਨ। ਇਹ ਤੁਹਾਡੀਆਂ ਇਜਾਜ਼ਤਾਂ ਨਾਲ ਚੱਲਣ ਵਾਲੀਆਂ ਸਕ੍ਰਿਪਟਾਂ ਹਨ, ਇਸ ਲਈ ਇਨ੍ਹਾਂ ਦੀ ਵੀ ਉਸੇ ਤਰ੍ਹਾਂ ਸਮੀਖਿਆ ਕਰੋ ਜਿਵੇਂ ਐਪਲੀਕੇਸ਼ਨ ਕੋਡ ਦੀ ਕਰਦੇ ਹੋ।

ਪੂਰੇ ਲਾਈਫ਼ਸਾਈਕਲ ਲਈ [AZD ਹੁੱਕ ਦਸਤਾਵੇਜ਼](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility) ਵੇਖੋ।

## 3. ਇਨਪੁੱਟਾਂ ਨੂੰ ਇਨਫ਼ਰਾਸਟ੍ਰਕਚਰ ਤੱਕ ਟ੍ਰੇਸ ਕਰੋ

ਇਹ ਕਮਾਂਡਾਂ ਸ਼ੁਰੂ ਕੀਤੀ ਨਮੂਨਾ ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚੋਂ ਚਲਾਓ:

```bash
azd env list
azd env get-value AZURE_ENV_NAME
azd env get-value AZURE_LOCATION
```

ਜਾਂਚੋ `infra/main.parameters.json` ਇਹ ਦੇਖਣ ਲਈ ਕਿ ਟੈਂਪਲੇਟ ਅਸਲ ਵਿੱਚ ਕਿਹੜੇ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਵਰਤਦਾ ਹੈ। ਕੋਈ ਮਨਮਾਨਾ ਨਾਮ `azd env set` ਨਾਲ ਸੈੱਟ ਕਰਨ ਨਾਲ Azure ਸਰੋਤ ਆਪਣੇ ਆਪ ਨਹੀਂ ਬਦਲਦਾ।

ਜਾਂਚੇ ਗਏ ਡਿਫ਼ਾਲਟ ਵਿੱਚ ਸ਼ਾਮਲ ਹਨ:

| ਇਨਪੁੱਟ | ਡਿਫ਼ਾਲਟ / ਮਕਸਦ |
|-------|-------------------|
| `AZURE_AI_AGENT_MODEL_NAME` | `gpt-5-mini` |
| `AZURE_AI_AGENT_MODEL_VERSION` | `2025-08-07` |
| `AZURE_AI_AGENT_DEPLOYMENT_SKU` | `GlobalStandard` |
| `AZURE_AI_AGENT_DEPLOYMENT_CAPACITY` | `80`; ਕੋਟੇ ਦੀਆਂ ਇਕਾਈਆਂ ਮਾਡਲ ਅਤੇ ਡਿਪਲੌਇਮੈਂਟ ਕਿਸਮ 'ਤੇ ਨਿਰਭਰ ਕਰਦੀਆਂ ਹਨ |
| `AZURE_AI_EMBED_MODEL_NAME` | `text-embedding-3-small` |
| `AZURE_AI_EMBED_DIMENSIONS` | `1536` |
| `USE_APPLICATION_INSIGHTS` | `true` |
| `USE_AZURE_AI_SEARCH_SERVICE` | `false` |
| `ENABLE_AZURE_MONITOR_TRACING` | `false` |
| `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` | `false`; ਡਾਟਾ ਸੰਭਾਲ ਦੀ ਸਮੀਖਿਆ ਹੋਣ ਤੱਕ ਇਸਨੂੰ ਅਸਮਰੱਥ ਰੱਖੋ |

ਇਹ ਨਮੂਨੇ-ਵਿਸ਼ੇਸ਼ ਇਨਪੁੱਟ ਹਨ, ਗਲੋਬਲ AZD ਸੈਟਿੰਗਾਂ ਨਹੀਂ। ਮਾਡਲ ਚੁਣਨ ਤੋਂ ਪਹਿਲਾਂ [ਮਾਡਲ ਅਤੇ ਖੇਤਰ ਦੀ ਸਮਰਥਨ ਸੰਬੰਧੀ ਦਸਤਾਵੇਜ਼](https://learn.microsoft.com/azure/ai-services/agents/concepts/model-region-support) ਅਤੇ ਆਪਣੀ ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਦਾ ਕੋਟਾ ਵੇਖੋ; ਇਸ ਤੋਂ ਬਾਅਦ ਹੀ ਮਾਡਲ, SKU, ਸਮਰੱਥਾ ਜਾਂ ਟਿਕਾਣਾ ਚੁਣੋ। ਹਰ ਸਮਰੱਥਾ ਇਕਾਈ ਨੂੰ 1,000 ਟੋਕਨ ਪ੍ਰਤੀ ਮਿੰਟ ਨਾ ਸਮਝੋ।

ਕੋਈ ਹੋਰ ਚੈਟ ਮਾਡਲ ਚੁਣਨ ਲਈ, ਇਸਦੇ ਅਨੁਕੂਲ **ਨਾਮ, ਵਰਜਨ, ਫਾਰਮੈਟ, SKU ਅਤੇ ਸਮਰੱਥਾ ਨੂੰ ਇਕੱਠੇ ਅੱਪਡੇਟ ਕਰੋ**, ਦੀ ਪਾਲਣਾ ਕਰਦਿਆਂ [ਨਮੂਨੇ ਦੀ ਕਸਟਮਾਈਜ਼ੇਸ਼ਨ ਗਾਈਡ](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deploy_customization.md)। ਸਿਰਫ਼ ਨਾਮ ਬਦਲਣ ਨਾਲ ਅਣਅਨੁਕੂਲ ਵਰਜਨ ਜਾਂ ਡਿਪਲੌਇਮੈਂਟ ਕਿਸਮ ਰਹਿ ਸਕਦੀ ਹੈ।

## 4. ਲੈਬ: ਵਿਕਲਪਿਕ ਖੋਜ ਅਤੇ ਟ੍ਰੇਸਿੰਗ ਚਾਲੂ ਕਰੋ

> [!WARNING]
> **ਇਹ ਸੈਟਿੰਗਾਂ ਬਿਲ ਦੇਣਯੋਗ ਸਰੋਤ ਜੋੜ ਸਕਦੀਆਂ ਹਨ**

    Check the planned resources and current Azure prices first. Provisioning preview is not a cost estimator. Enabling search does not create your custom document index or ingest a product catalog automatically.

```bash
azd env set USE_AZURE_AI_SEARCH_SERVICE true
azd env set USE_APPLICATION_INSIGHTS true
azd env set ENABLE_AZURE_MONITOR_TRACING true

# Inspect the infrastructure changes and any configured preview hooks
azd provision --preview

# Apply the resource changes and deploy the application
azd up
```

ਇਨਫ਼ਰਾਸਟ੍ਰਕਚਰ ਵਿੱਚ ਤਬਦੀਲੀਆਂ ਲਈ ਪ੍ਰੋਵੀਜ਼ਨਿੰਗ ਲੋੜੀਂਦੀ ਹੈ; `azd deploy` ਸਿਰਫ਼ ਐਪਲੀਕੇਸ਼ਨ ਸੇਵਾਵਾਂ ਡਿਪਲੌਇ ਕਰਦਾ ਹੈ। ਖੋਜ ਇੰਡੈਕਸਿੰਗ ਅਤੇ ਸਮਰਥਿਤ ਰੀਟਰੀਵਲ ਵਿਕਲਪਾਂ ਲਈ, ਇਹ ਗਾਈਡ ਵਰਤੋ: [AI Search ਗਾਈਡ](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/ai_search.md)। ਮਾਨੀਟਰਿੰਗ ਲਈ, ਇਹ ਗਾਈਡ ਵਰਤੋ: [ਆਬਜ਼ਰਵੇਬਿਲਿਟੀ ਗਾਈਡ](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md).

ਪ੍ਰੌਂਪਟ/ਅਤੇ ਜਵਾਬ ਦੀ ਸਮੱਗਰੀ ਕੈਪਚਰ ਕਰਨ ਦੀ ਸਹਿਮਤੀ, ਪਹੁੰਚ ਨਿਯੰਤਰਣ, ਰਿਟੈਂਸ਼ਨ ਨੀਤੀ ਅਤੇ ਸੰਵੇਦਨਸ਼ੀਲ ਜਾਣਕਾਰੀ ਹਟਾਉਣ ਦੀ ਪ੍ਰਕਿਰਿਆ ਲੋੜੀਂਦੀ ਹੋਵੇ ਤਾਂ, ਅਸਲ ਗਾਹਕ ਡਾਟਾ 'ਤੇ ਇਸਨੂੰ ਚਾਲੂ ਨਾ ਕਰੋ।

## 5. ਮੌਜੂਦਾ ਸਰੋਤ ਅਤੇ CI/CD

ਮੌਜੂਦਾ Foundry ਪ੍ਰੋਜੈਕਟ ਮੁੜ ਵਰਤਣ ਲਈ, ਨਮੂਨੇ ਦੀਆਂ [ਮੌਜੂਦਾ ਸਰੋਤਾਂ ਸੰਬੰਧੀ ਹਦਾਇਤਾਂ](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deploy_customization.md#use-existing-resources)ਦੀ ਪਾਲਣਾ ਕਰੋ। `AZURE_EXISTING_AIPROJECT_RESOURCE_ID` ਡਿਪਲੌਇਮੈਂਟ ਦਾ ਰਾਹ ਬਦਲਦਾ ਹੈ; ਇਸ ਸਥਿਤੀ ਵਿੱਚ, ਟੈਂਪਲੇਟ ਤੁਹਾਡੇ ਲਈ Application Insights ਜਾਂ AI Search ਨਹੀਂ ਬਣਾਉਂਦਾ। ਨਿਰਭਰਤਾਵਾਂ, ਭੂਮਿਕਾ ਅਸਾਈਨਮੈਂਟਾਂ ਅਤੇ ਮਾਡਲ ਡਿਪਲੌਇਮੈਂਟਾਂ ਦੀ ਖ਼ਾਸ ਤੌਰ 'ਤੇ ਪੁਸ਼ਟੀ ਕਰੋ।

ਇਹ `pipeline.variables` ਸੈਕਸ਼ਨ ਤਿਆਰ ਕੀਤੀ ਪਾਈਪਲਾਈਨ ਨੂੰ ਭੇਜੀਆਂ ਜਾਣ ਵਾਲੀਆਂ ਵੈਲਿਊਆਂ ਨੂੰ ਨਿਯੰਤਰਿਤ ਕਰਦਾ ਹੈ; ਇਹ ਸੀਕ੍ਰੇਟ ਸਟੋਰ ਨਹੀਂ ਹੈ ਅਤੇ Azure ਸਰੋਤ ਨਹੀਂ ਬਣਾਉਂਦਾ। ਐਪ ਵਿੱਚ managed identity ਅਤੇ CI/CD ਲਈ OIDC ਨੂੰ ਤਰਜੀਹ ਦਿਓ। AZD ਵਾਤਾਵਰਣ ਫ਼ਾਈਲਾਂ ਸਾਦੇ ਟੈਕਸਟ ਵਿੱਚ ਹੁੰਦੀਆਂ ਹਨ ਅਤੇ ਇਨ੍ਹਾਂ ਨੂੰ ਕਮਿਟ ਨਹੀਂ ਕਰਨਾ ਚਾਹੀਦਾ।

AZD ਇੱਕ ਭਰੋਸੇਯੋਗ, ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਤਿਆਰ ਕੀਤੀ dotenv ਫ਼ਾਈਲ ਇੰਪੋਰਟ ਕਰਨ ਦੀ ਸਹੂਲਤ ਦਿੰਦਾ ਹੈ:

```bash
azd env set --file .env
```

ਇੰਪੋਰਟ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਉਸ ਫ਼ਾਈਲ ਦੀ ਸਮੀਖਿਆ ਕਰੋ ਅਤੇ ਸਾਂਝੇ ਟਰਮੀਨਲਾਂ ਜਾਂ CI ਲੌਗਾਂ ਵਿੱਚ ਸੀਕ੍ਰੇਟ ਵਾਲੀਆਂ ਵਾਤਾਵਰਣ ਫ਼ਾਈਲਾਂ ਨਾ ਛਾਪੋ।

## 6. ਆਪਣੀ ਸਮਝ ਦੀ ਜਾਂਚ ਕਰੋ

- ਕਿਹੜੀ `azure.yaml` ਸੇਵਾ ਐਪਲੀਕੇਸ਼ਨ ਨੂੰ ਡਿਪਲੌਇ ਕਰਦੀ ਹੈ?
- ਤੁਹਾਡੇ ਵੱਲੋਂ ਬਦਲੀ ਹਰ ਵੈਲਿਊ ਕਿਹੜਾ ਇਨਫ਼ਰਾਸਟ੍ਰਕਚਰ ਪੈਰਾਮੀਟਰ ਵਰਤਦਾ ਹੈ?
- ਕਿਹੜੀਆਂ ਤਬਦੀਲੀਆਂ ਲਈ ਸਿਰਫ਼ ਡਿਪਲੌਇਮੈਂਟ ਦੀ ਬਜਾਏ ਪ੍ਰੋਵੀਜ਼ਨਿੰਗ ਲੋੜੀਂਦੀ ਹੈ?
- ਕੀ ਚੁਣਿਆ ਹੋਇਆ ਖੇਤਰ ਅਤੇ ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਮਾਡਲ ਅਤੇ ਕੋਟੇ ਦਾ ਸਮਰਥਨ ਕਰਦੇ ਸਨ?
- ਕੀ ਸਾਰੇ ਸੈੱਟਅੱਪ ਹੁੱਕ ਸਫਲ ਹੋਏ, ਅਤੇ ਕੀ ਤੁਸੀਂ ਡਿਪਲੌਇ ਕੀਤੀ ਐਪਲੀਕੇਸ਼ਨ ਦੇ ਵਿਹਾਰ ਦੀ ਪੁਸ਼ਟੀ ਕਰ ਸਕਦੇ ਹੋ?

ਅੱਗੇ ਵਧੋ: [ਟੈਂਪਲੇਟ ਨੂੰ ਕਸਟਮਾਈਜ਼ ਕਰੋ](5-Customize-AI-Template.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->