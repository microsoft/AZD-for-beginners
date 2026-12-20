# Azure Developer CLI ਨਾਲ AI ਮਾਡਲ ਡਿਪਲੌਇ ਕਰਨਾ

**ਅਧਿਆਇ ਨੇਵੀਗੇਸ਼ਨ:**
- **📚 ਕੋਰਸ ਮੁੱਖ ਪੰਨਾ**: [ਸ਼ੁਰੂਆਤੀਆਂ ਲਈ AZD](../../README.md)
- **📖 ਮੌਜੂਦਾ ਅਧਿਆਇ**: ਅਧਿਆਇ 2 - AI-ਪਹਿਲਾਂ ਵਿਕਾਸ
- **⬅️ ਪਿਛਲਾ**: [AI ਏਜੰਟ](agents.md)
- **➡️ ਅਗਲਾ**: [AI ਵਰਕਸ਼ਾਪ ਲੈਬ](ai-workshop-lab.md)
- **🚀 ਅਗਲਾ ਅਧਿਆਇ**: [ਅਧਿਆਇ 3: ਸੰਰਚਨਾ](../chapter-03-configuration/configuration.md)

ਇਹ ਗਾਈਡ AZD ਟੈਂਪਲੇਟਾਂ ਦੀ ਵਰਤੋਂ ਕਰਕੇ AI ਮਾਡਲ ਡਿਪਲੌਇ ਕਰਨ ਲਈ ਵਿਸਤ੍ਰਿਤ ਹਦਾਇਤਾਂ ਦਿੰਦੀ ਹੈ, ਜਿਸ ਵਿੱਚ ਮਾਡਲ ਚੁਣਨ ਤੋਂ ਲੈ ਕੇ ਉਤਪਾਦਨ ਡਿਪਲੌਇਮੈਂਟ ਦੇ ਤਰੀਕਿਆਂ ਤੱਕ ਸਭ ਕੁਝ ਸ਼ਾਮਲ ਹੈ।

> **ਰੀਲੀਜ਼ ਸਮੀਖਿਆ (2026-11-04):** ਸੰਬੰਧਿਤ CLI ਤਬਦੀਲੀਆਂ ਦੀ ਸਮੀਖਿਆ `azd` `1.37.2`ਦੇ ਮੁਤਾਬਕ ਕੀਤੀ ਗਈ; ਮਾਡਲ ਦੀ ਉਪਲਬਧਤਾ, ਵਰਜਨ ਅਤੇ ਕੋਟਾ ਖੇਤਰ ਅਤੇ ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਉੱਤੇ ਨਿਰਭਰ ਕਰਦੇ ਹਨ। `azd deploy --timeout <seconds>` ਸੇਵਾ ਡਿਪਲੌਇਮੈਂਟ ਦੀ ਸਮਾਂ-ਸੀਮਾ ਨਿਰਧਾਰਤ ਕਰਦਾ ਹੈ, ਏਜੰਟ ਦੇ ਸਰਗਰਮ ਹੋਣ ਦੀ ਗਾਰੰਟੀ ਨਹੀਂ। ਵੇਖੋ [ਮੌਜੂਦਾ ਰੀਲੀਜ਼ ਨੋਟਸ ਅਤੇ AI ਮਾਈਗ੍ਰੇਸ਼ਨ ਮਾਰਗਦਰਸ਼ਨ](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

> **ਮਾਡਲ ਰਿਫ੍ਰੈਸ਼ (2026-12-10):** ਹੇਠਾਂ ਦਿੱਤੀਆਂ ਉਦਾਹਰਨਾਂ ਕੈਟਾਲੌਗ ਦੁਆਰਾ ਤਸਦੀਕ ਕੀਤੇ GA ਮਾਡਲ ਵਰਤਦੀਆਂ ਹਨ,
> ਨਾ ਕਿ ਹੁਣ `Legacy`ਲੇਬਲ ਕੀਤੇ GPT-4.1 ਵਰਜਨਾਂ। ਜੀਵਨ-ਚੱਕਰ ਦੀ ਜਾਂਚ ਕਰੋ **ਅਤੇ** SKU/ਤੋਂ ਪਹਿਲਾਂ ਕੋਟਾ
> ਹਰੇਕ ਡਿਪਲੌਇਮੈਂਟ; ਪੁਰਾਣੇ, ਬੰਦ ਕੀਤੇ ਅਤੇ ਰਿਟਾਇਰ ਕੀਤੇ ਵਰਜਨ ਸ਼ਾਮਲ ਨਾ ਕਰੋ। ਪਾਸਵਰਡ-ਰਹਿਤ ਪੂਰੇ ਪ੍ਰੋਜੈਕਟ ਅਤੇ ਮੌਜੂਦਾ v1 ਕਲਾਇੰਟ ਲਈ, ਵਰਤੋ
> ਨਮੂਨਾ ਸਥਾਨਕ ਚੈਟ
> [ਸਥਾਨਕ ਚੈਟ ਨਮੂਨਾ](../../examples/azure-openai-chat/README.md).

## ਵਿਸ਼ਾ-ਸੂਚੀ

- [ਮਾਡਲ ਚੋਣ ਰਣਨੀਤੀ](#model-selection-strategy)
- [AI ਮਾਡਲਾਂ ਲਈ AZD ਸੰਰਚਨਾ](#azd-configuration-for-ai-models)
- [ਡਿਪਲੌਇਮੈਂਟ ਦੇ ਤਰੀਕੇ](#deployment-patterns)
- [ਮਾਡਲ ਪ੍ਰਬੰਧਨ](#model-management)
- [ਉਤਪਾਦਨ ਸੰਬੰਧੀ ਵਿਚਾਰ](#production-considerations)
- [ਨਿਗਰਾਨੀ ਅਤੇ ਅਵਲੋਕਨਯੋਗਤਾ](#monitoring-and-observability)

## ਮਾਡਲ ਚੋਣ ਰਣਨੀਤੀ

### Microsoft Foundry ਵਿੱਚ Azure OpenAI ਮਾਡਲ

ਆਪਣੇ ਵਰਤੋਂ ਦੇ ਮਾਮਲੇ ਲਈ ਢੁਕਵਾਂ ਮਾਡਲ ਚੁਣੋ:

Bicep ਵਿੱਚ ਮਾਡਲ ਡਿਪਲੌਇਮੈਂਟਾਂ ਘੋਸ਼ਿਤ ਕਰੋ (ਹੇਠਾਂ)ਦੀ ਥਾਂ ਮਨਮਾਨੀਆਂ `services.*.config.AZURE_OPENAI_MODELS` ਸੈਟਿੰਗਾਂ ਵਿੱਚ। AZD ਅਜਿਹੀ ਸੈਟਿੰਗ ਨੂੰ ਮਾਡਲ ਸਰੋਤਾਂ ਦੀ ਸੂਚੀ ਵਜੋਂ ਨਹੀਂ ਸਮਝਦਾ। ਕਿਸੇ ਸੇਵਾ ਦੀ `project` ਐਪਲੀਕੇਸ਼ਨ ਸਰੋਤ ਵੱਲ ਸੰਕੇਤ ਕਰਦੀ ਹੈ, ਇਸ ਦੀ `infra/` ਡਾਇਰੈਕਟਰੀ ਵੱਲ ਨਹੀਂ।

ਉਦਾਹਰਨਾਂ ਵਿੱਚ ਵਰਜਨ `gpt-5.4-mini` ਵਰਜਨ **`2026-03-17`**, `gpt-6.1-sol` ਵਰਜਨ
**`2026-09-29`**, ਅਤੇ ਐਂਬੈਡਿੰਗ ਵਰਜਨ **`1`**. ਇਹ ਸਮੀਖਿਆ ਦੇ ਸਮੇਂ East US 2 ਵਿੱਚ
`GenerallyAvailable` ਵਜੋਂ ਸੂਚੀਬੱਧ ਸਨ। ਹਰ ਸਹੀ ਮਾਡਲ ਵਰਜਨ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ
ਅਤੇ ਪ੍ਰੋਵਿਜ਼ਨ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਆਪਣੇ ਖੇਤਰ ਅਤੇ/ਖਾਤੇ ਵਿੱਚ ਡਿਪਲੌਇਮੈਂਟ SKU ਦੀ ਜਾਂਚ ਕਰੋ।

### ਮਾਡਲ ਸਮਰੱਥਾ ਯੋਜਨਾ

| ਮਾਡਲ ਦੀ ਕਿਸਮ | ਵਰਤੋਂ ਦਾ ਮਾਮਲਾ | ਉਦਾਹਰਨ ਵਜੋਂ ਟੋਕਨ ਮੰਗ | ਲਾਗਤ ਸੰਬੰਧੀ ਵਿਚਾਰ |
|------------|----------|---------------------|-------------------|
| gpt-5.4-mini | ਚੈਟ, ਸਵਾਲ-ਜਵਾਬ | 10,000-50,000 TPM | ਆਪਣੇ ਵਰਕਲੋਡ ਲਈ ਲਾਗਤ ਅਤੇ ਗੁਣਵੱਤਾ ਦੀ ਤੁਲਨਾ ਕਰੋ |
| gpt-6.1-sol | ਗੁੰਝਲਦਾਰ ਕੰਮ | 20,000-100,000 TPM | ਟੋਕਨ ਲਾਗਤ ਦੇ ਮੁਕਾਬਲੇ ਗੁਣਵੱਤਾ ਵਿੱਚ ਸੁਧਾਰ ਦਾ ਮੁਲਾਂਕਣ ਕਰੋ |
| text-embedding-3-large | ਖੋਜ, RAG | 30,000-120,000 TPM | ਡਾਟਾ ਇੰਜੈਸ਼ਨ ਅਤੇ ਪੁੱਛਗਿੱਛ ਟ੍ਰੈਫ਼ਿਕ ਦੋਵਾਂ ਨੂੰ ਧਿਆਨ ਵਿੱਚ ਰੱਖੋ |
| Whisper | ਬੋਲੀ ਤੋਂ ਲਿਖਤ | ਆਡੀਓ ਦੀ ਮਿਆਦ ਅਤੇ ਬੇਨਤੀ ਸੀਮਾਵਾਂ ਦੇ ਆਧਾਰ ਉੱਤੇ ਯੋਜਨਾ ਬਣਾਓ | ਟੈਕਸਟ ਮਾਡਲ ਵਾਲਾ TPM ਸਮਰੱਥਾ ਫਾਰਮੂਲਾ ਨਾ ਵਰਤੋ |

TPM ਦਾ ਅਰਥ ਹੈ ਟੋਕਨ ਪ੍ਰਤੀ ਮਿੰਟ। ARM `sku.capacity` ਵਰਤਦਾ ਹੈ **ਮਾਡਲ/SKU-ਵਿਸ਼ੇਸ਼ ਇਕਾਈਆਂ,**,
ਕੱਚਾ TPM ਨਹੀਂ। ਇਹ ਨਾ ਮੰਨੋ ਕਿ ਆਧੁਨਿਕ ਤਰਕਸ਼ੀਲ
ਮਾਡਲ ਲਈ ਇੱਕ ਇਕਾਈ ਹਮੇਸ਼ਾ 1,000 TPM ਦੇ ਬਰਾਬਰ ਹੁੰਦੀ ਹੈ। ਇਸ ਦੀ ਜਾਂਚ ਕਰੋ
[ਕੋਟਾ ਦਸਤਾਵੇਜ਼ਾਂ ਵਿੱਚ](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic).
ਇਹ ਹੱਦਾਂ ਮੰਗ ਦੇ ਸਿਰਫ਼ ਉਦਾਹਰਨ ਹਨ, ਸਮਰੱਥਾ ਨਿਰਧਾਰਤ ਕਰਨ ਦੀਆਂ ਸਿਫ਼ਾਰਸ਼ਾਂ ਨਹੀਂ।

## AI ਮਾਡਲਾਂ ਲਈ AZD ਸੰਰਚਨਾ

### Bicep ਟੈਂਪਲੇਟ ਸੰਰਚਨਾ

Bicep ਟੈਂਪਲੇਟਾਂ ਰਾਹੀਂ ਮਾਡਲ ਡਿਪਲੌਇਮੈਂਟ ਬਣਾਓ:

```bicep
// infra/main.bicep
param openAiAccountName string
param location string = resourceGroup().location

@description('OpenAI model deployments')
param openAiModelDeployments array = [
  {
    name: 'gpt-5.4-mini'
    model: {
      format: 'OpenAI'
      name: 'gpt-5.4-mini'
      version: '2026-03-17'
    }
    sku: {
      name: 'GlobalStandard'
      capacity: 10
    }
  }
  {
    name: 'text-embedding-3-large'
    model: {
      format: 'OpenAI'
      name: 'text-embedding-3-large'
      version: '1'
    }
    sku: {
      name: 'Standard'
      capacity: 30
    }
  }
]

resource openAi 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: openAiAccountName
  location: location
  kind: 'OpenAI'
  properties: {
    customSubDomainName: openAiAccountName
    disableLocalAuth: true
    networkAcls: {
      defaultAction: 'Allow'
    }
    publicNetworkAccess: 'Enabled'
  }
  sku: {
    name: 'S0'
  }
}

@batchSize(1)
resource deployment 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = [for deployment in openAiModelDeployments: {
  parent: openAi
  name: deployment.name
  properties: {
    model: deployment.model
  }
  sku: deployment.sku
}]
```

ਇਹ ਸਰੋਤ-ਸਮੂਹ ਦੇ ਦਾਇਰੇ ਵਾਲੀ **ਵਿਕਾਸ ਬੁਨਿਆਦੀ ਢਾਂਚੇ ਦੀ ਉਦਾਹਰਨ ਹੈ**, ਪੂਰਾ AZD ਐਪਲੀਕੇਸ਼ਨ ਟੈਂਪਲੇਟ ਨਹੀਂ। ਖਾਤਾ ਜਨਤਕ ਨੈੱਟਵਰਕ ਪਹੁੰਚ ਦੀ ਇਜਾਜ਼ਤ ਦਿੰਦਾ ਹੈ ਅਤੇ Entra ID/RBAC ਪ੍ਰਮਾਣੀਕਰਨ ਦੀ ਮੰਗ ਕਰਦਾ ਹੈ (`Cognitive Services OpenAI User` ਕਾਲਰਾਂ ਲਈ). ਉਤਪਾਦਨ ਲਈ ਅਧਿਆਇ 8 ਵਿੱਚ ਦੱਸਿਆ ਨਿੱਜੀ ਐਂਡਪੌਇੰਟ, DNS ਅਤੇ ਐਪਲੀਕੇਸ਼ਨ ਕਨੈਕਟੀਵਿਟੀ ਲੋੜੀਂਦੀ ਹੈ। AZD ਨੂੰ ਮੁੱਖ ਟੈਂਪਲੇਟ ਵਿੱਚ ਪੈਰਾਮੀਟਰ ਮੈਪਿੰਗ/ਅਤੇ ਐਪਲੀਕੇਸ਼ਨ-ਹੋਸਟ ਸਰੋਤਾਂ ਦੀ ਵੀ ਲੋੜ ਹੈ; ਪੂਰੇ ਡਿਪਲੌਇਮੈਂਟ ਲਈ ਕੰਮ ਕਰਨ ਵਾਲਾ ਨਮੂਨਾ ਵਰਤੋ।

### ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ

ਆਪਣੇ ਐਪਲੀਕੇਸ਼ਨ ਵਾਤਾਵਰਣ ਨੂੰ ਸੰਰਚਿਤ ਕਰੋ:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-5.4-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

ਇਹ ਐਪਲੀਕੇਸ਼ਨ ਵੱਲੋਂ ਪਰਿਭਾਸ਼ਿਤ ਕੀਤੇ ਨਾਮ ਹਨ; ਇਨ੍ਹਾਂ ਨੂੰ ਆਪਣੀ ਹੋਸਟ ਸੰਰਚਨਾ ਨਾਲ ਜੋੜੋ। ਹੇਠਾਂ ਦਿੱਤੀ ਹੈਲਥ ਜਾਂਚ ਵਿੱਚ ਵਰਤੇ Azure OpenAI v1 ਐਂਡਪੌਇੰਟ ਲਈ ਮਿਤੀ ਵਾਲੇ `api-version` ਕੁਐਰੀ ਪੈਰਾਮੀਟਰ ਦੀ ਲੋੜ ਨਹੀਂ; ਪੁਰਾਣੇ `AzureOpenAI` ਕਲਾਇੰਟਾਂ ਲਈ ਇਹ ਲੋੜੀਂਦਾ ਹੈ, ਇਸ ਲਈ ਆਪਣੀ ਐਪਲੀਕੇਸ਼ਨ ਵੱਲੋਂ ਵਰਤੀ API ਪੀੜ੍ਹੀ ਅਨੁਸਾਰ ਚੱਲੋ।

## ਡਿਪਲੌਇਮੈਂਟ ਦੇ ਤਰੀਕੇ

### ਤਰੀਕਾ 1: ਇੱਕ-ਖੇਤਰੀ ਡਿਪਲੌਇਮੈਂਟ

```yaml
# azure.yaml - Single region
services:
  ai-app:
    project: ./src
    host: containerapp
    env:
      AZURE_OPENAI_ENDPOINT: ${AZURE_OPENAI_ENDPOINT}
      AZURE_OPENAI_CHAT_DEPLOYMENT: gpt-5.4-mini
```

ਇਸ ਲਈ ਸਭ ਤੋਂ ਵਧੀਆ:
- ਵਿਕਾਸ ਅਤੇ ਜਾਂਚ
- ਇੱਕੋ ਬਾਜ਼ਾਰ ਲਈ ਐਪਲੀਕੇਸ਼ਨਾਂ
- ਲਾਗਤ ਨੂੰ ਅਨੁਕੂਲ ਬਣਾਉਣਾ

### ਤਰੀਕਾ 2: ਬਹੁ-ਖੇਤਰੀ ਡਿਪਲੌਇਮੈਂਟ

```bicep
// Illustrative fragment: extend the complete account declaration above.
// Each region must support the selected model/SKU and have quota.
param regions array = ['eastus2', 'westus2', 'francecentral']

resource openAiMultiRegion 'Microsoft.CognitiveServices/accounts@2023-05-01' = [for region in regions: {
  name: '${openAiAccountName}-${region}'
  location: region
  // ... configuration
}]
```

ਛੱਡੀਆਂ ਗਈਆਂ ਖਾਤਾ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ/ਵਿੱਚ SKU ਦੇਣਾ ਲਾਜ਼ਮੀ ਹੈ; ਇਸ ਤਰ੍ਹਾਂ ਲਿਖਿਆ ਇਹ ਟੁਕੜਾ ਡਿਪਲੌਇ ਕਰਨ ਯੋਗ ਨਹੀਂ। ਹਰ ਖਾਤੇ ਵਿੱਚ ਮਾਡਲ ਡਿਪਲੌਇ ਕਰੋ ਅਤੇ ਰੂਟਿੰਗ/ਫੇਲਓਵਰ ਅਤੇ ਡਾਟਾ-ਰਿਹਾਇਸ਼ ਨਿਯੰਤਰਣ ਵੱਖਰੇ ਤੌਰ ਉੱਤੇ ਲਾਗੂ ਕਰੋ।

ਇਸ ਲਈ ਸਭ ਤੋਂ ਵਧੀਆ:
- ਵਿਸ਼ਵ-ਪੱਧਰੀ ਐਪਲੀਕੇਸ਼ਨਾਂ
- ਉੱਚ ਉਪਲਬਧਤਾ ਦੀਆਂ ਲੋੜਾਂ
- ਲੋਡ ਵੰਡ

### ਤਰੀਕਾ 3: ਹਾਈਬ੍ਰਿਡ ਡਿਪਲੌਇਮੈਂਟ

Microsoft Foundry ਮਾਡਲਾਂ ਨੂੰ ਹੋਰ AI ਸੇਵਾਵਾਂ ਨਾਲ ਜੋੜੋ:

ਹੇਠਾਂ ਦਿੱਤੇ ਟੁਕੜਿਆਂ ਵਿੱਚ ਮੰਨਿਆ ਗਿਆ ਹੈ ਕਿ ਨਾਮ ਅਤੇ `location` ਸ਼ਾਮਲ ਕਰਨ ਵਾਲੇ ਟੈਂਪਲੇਟ ਵੱਲੋਂ ਦਿੱਤੇ ਗਏ ਹਨ।

```bicep
// Hybrid AI services
resource cognitiveServices 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: cognitiveServicesName
  location: location
  kind: 'CognitiveServices'
  properties: {
    customSubDomainName: cognitiveServicesName
  }
  sku: {
    name: 'S0'
  }
}

resource documentIntelligence 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: documentIntelligenceName
  location: location
  kind: 'FormRecognizer'
  properties: {
    customSubDomainName: documentIntelligenceName
  }
  sku: {
    name: 'S0'
  }
}
```

## ਮਾਡਲ ਪ੍ਰਬੰਧਨ

### ਵਰਜਨ ਨਿਯੰਤਰਣ

ਆਪਣੀ ਐਪਲੀਕੇਸ਼ਨ ਦੀ ਸੰਰਚਨਾ ਜਾਂ IaC ਵਿੱਚ ਮਾਡਲ ਵਰਜਨਾਂ ਦਾ ਰਿਕਾਰਡ ਰੱਖੋ। ਇਹ JSON ਇੱਕ **ਐਪਲੀਕੇਸ਼ਨ-ਵੱਲੋਂ ਪਰਿਭਾਸ਼ਿਤ ਉਦਾਹਰਨ ਹੈ,**, ਇਹ AZD ਦਾ ਅੰਦਰੂਨੀ ਮਾਡਲ ਸਕੀਮਾ ਨਹੀਂ; ਫਾਲਬੈਕ ਨੂੰ ਸਪਸ਼ਟ ਤੌਰ ਉੱਤੇ ਲਾਗੂ ਅਤੇ ਡਿਪਲੌਏ ਕਰਨਾ ਲਾਜ਼ਮੀ ਹੈ:

```json
{
  "models": {
    "chat": {
      "name": "gpt-5.4-mini",
      "version": "2026-03-17",
      "fallback": "gpt-6.1-sol"
    },
    "embedding": {
      "name": "text-embedding-3-large",
      "version": "1"
    }
  }
}
```

### ਮਾਡਲ ਅੱਪਡੇਟ

ਸਿਰਫ਼-ਪੜ੍ਹਨ ਵਾਲੀ ਉਪਲਬਧਤਾ ਜਾਂਚ ਲਈ AZD ਹੁੱਕ ਵਰਤੋ, ਫਿਰ IaC ਅੱਪਡੇਟ ਕਰਕੇ ਪ੍ਰੋਵਿਜ਼ਨ ਕਰੋ:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-5.4-mini' && lifecycleStatus=='GenerallyAvailable']"

```

ਚਲਾਓ `azd up` **ਹੁੱਕ ਤੋਂ ਬਾਹਰ** ਬਦਲੇ ਹੋਏ ਮਾਡਲ ਬੁਨਿਆਦੀ ਢਾਂਚੇ ਨੂੰ ਲਾਗੂ ਕਰਨ ਅਤੇ ਕੋਡ ਡਿਪਲੌਏ ਕਰਨ ਲਈ। ਕਦੇ ਵੀ `azd deploy` ਨੂੰ `predeploy` ਹੁੱਕ ਤੋਂ ਨਾ ਚਲਾਓ: ਇਸ ਨਾਲ ਉਹੀ ਹੁੱਕ ਮੁੜ-ਮੁੜ ਚੱਲਦਾ ਹੈ। `azd deploy --timeout 1800` ਐਪਲੀਕੇਸ਼ਨ ਡਿਪਲੌਇਮੈਂਟ ਦਾ ਸਮਾਂ ਵਧਾਉਂਦਾ ਹੈ; ਇਹ Bicep ਸਰੋਤਾਂ ਨੂੰ ਅੱਪਡੇਟ ਨਹੀਂ ਕਰਦਾ।

### A/B ਜਾਂਚ

ਹੇਠਾਂ ਦਿੱਤਾ ਉਦਾਹਰਨ ਸਰੋਤ ਡਿਪਲੌਇਮੈਂਟ ਨਾਮ ਅਤੇ ਸਮਰੱਥਾ ਚੁਣਦਾ ਹੈ; ਇਹ ਬਣਾਉਂਦਾ ਹੈ **ਇੱਕ** ਡਿਪਲੌਇਮੈਂਟ, A/B ਜਾਂਚ ਨਹੀਂ। ਅਸਲ ਪ੍ਰਯੋਗ ਲਈ ਦੋ ਵੱਖਰੇ ਡਿਪਲੌਇਮੈਂਟ ਸਰੋਤ ਪ੍ਰੋਵਿਜ਼ਨ ਕਰੋ, ਬੇਨਤੀਆਂ ਦਾ ਨਿਯੰਤਰਿਤ ਹਿੱਸਾ ਹਰ ਇੱਕ ਵੱਲ ਭੇਜੋ ਅਤੇ ਗੁਣਵੱਤਾ, ਲੇਟੈਂਸੀ ਤੇ ਲਾਗਤ ਦੀ ਤੁਲਨਾ ਕਰੋ। ਇਹ ਮੰਨਦਾ ਹੈ ਕਿ `openAi` ਖਾਤਾ ਉਦਾਹਰਨ ਤੋਂ ਮਿਲਦਾ ਹੈ:

```bicep
param enableABTesting bool = false

resource chatDeployment 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAi
  name: 'gpt-5.4-mini-${enableABTesting ? 'v1' : 'prod'}'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'gpt-5.4-mini'
      version: '2026-03-17'
    }
  }
  sku: {
    name: 'GlobalStandard'
    capacity: enableABTesting ? 5 : 10
  }
}
```

## ਉਤਪਾਦਨ ਸੰਬੰਧੀ ਵਿਚਾਰ

### ਸਮਰੱਥਾ ਯੋਜਨਾ

ਵਰਤੋਂ ਦੇ ਢੰਗਾਂ ਦੇ ਆਧਾਰ ਉੱਤੇ ਲੋੜੀਂਦੀ ਸਮਰੱਥਾ ਦੀ ਗਿਣਤੀ ਕਰੋ:

```python
# Capacity calculation example
import math
def calculate_required_capacity(
    requests_per_minute: int,
    avg_prompt_tokens: int,
    avg_completion_tokens: int,
    safety_margin: float = 0.2
) -> int:
    """Calculate required TPM capacity."""
    total_tokens_per_request = avg_prompt_tokens + avg_completion_tokens
    total_tpm = requests_per_minute * total_tokens_per_request
    return math.ceil(total_tpm * (1 + safety_margin))

# Example usage
required_capacity = calculate_required_capacity(
    requests_per_minute=10,
    avg_prompt_tokens=500,
    avg_completion_tokens=200,
    safety_margin=0.3
)
print(f"Required capacity: {required_capacity} TPM")
```

ਅਨੁਮਾਨਿਤ ਨਤੀਜਾ: `Required capacity: 9100 TPM`. ਚੁਣੇ ਹੋਏ ਮਾਡਲ ਦੀ/SKU ਦੀ
ਦਰਜ ਕੀਤੀ TPM-ਪ੍ਰਤੀ-ਇਕਾਈ ਦਰ ਨਾਲ ਭਾਗ ਕਰੋ, ਉੱਪਰ ਵੱਲ ਪੂਰਨ ਅੰਕ ਕਰੋ ਅਤੇ RPM ਤੇ ਸੇਵਾ ਦਰ-ਸੀਮਾ ਅਨੁਮਾਨ ਦੀ ਜਾਂਚ ਕਰੋ,
ਜਿਸ ਵਿੱਚ ਬੇਨਤੀ ਕੀਤੇ ਆਉਟਪੁੱਟ ਬਜਟ ਨੂੰ ਵੀ ਸ਼ਾਮਲ ਕਰੋ। ਇਹ ਅਨੁਮਾਨ ਥਰੌਟਲਿੰਗ ਨਾ ਹੋਣ ਦੀ ਗਾਰੰਟੀ ਨਹੀਂ ਦਿੰਦਾ।

### ਆਟੋ-ਸਕੇਲਿੰਗ ਸੰਰਚਨਾ

Container Apps ਲਈ ਆਟੋ-ਸਕੇਲਿੰਗ ਸੰਰਚਿਤ ਕਰੋ:

**ਅਧੂਰਾ ਸਰੋਤ:** ਨੂੰ ਇੱਕ ਪੂਰੀ Container App ਵਿੱਚ `template.scale` ਸੈਟਿੰਗਾਂ ਨਾਲ ਮਿਲਾਓ, ਜਿਸ ਵਿੱਚ ਸਥਾਨ, ਪ੍ਰਬੰਧਿਤ ਵਾਤਾਵਰਣ, ਕੰਟੇਨਰ ਇਮੇਜ, ਸਰੋਤ ਅਤੇ ਇਨਗ੍ਰੈੱਸ ਸ਼ਾਮਲ ਹੋਣ। ਰੈਪਲਿਕਾਵਾਂ ਸਕੇਲ ਕਰਨ ਨਾਲ ਮਾਡਲ ਕੋਟਾ ਨਹੀਂ ਵਧਦਾ।

```bicep
resource containerApp 'Microsoft.App/containerApps@2024-03-01' = {
  name: containerAppName
  properties: {
    template: {
      scale: {
        minReplicas: 1
        maxReplicas: 10
        rules: [
          {
            name: 'http-rule'
            http: {
              metadata: {
                concurrentRequests: '10'
              }
            }
          }
          {
            name: 'cpu-rule'
            custom: {
              type: 'cpu'
              metadata: {
                type: 'Utilization'
                value: '70'
              }
            }
          }
        ]
      }
    }
  }
}
```

### ਲਾਗਤ ਅਨੁਕੂਲਨ

ਲਾਗਤ ਨਿਯੰਤਰਣ ਲਾਗੂ ਕਰੋ:

**ਉਦਾਹਰਨੀ ਬਜਟ ਸਰੋਤ:** ਨਿਰਧਾਰਤ ਕਰੋ `budgetStartDate` ਜਿਵੇਂ ਕਿ UTC ਵਿੱਚ ਮੌਜੂਦਾ ਮਹੀਨੇ ਦਾ ਪਹਿਲਾ ਦਿਨ (ਉਦਾਹਰਨ ਵਜੋਂ `2026-11-01T00:00:00Z` ਇਸ ਸਮੀਖਿਆ ਲਈ)ਅਤੇ ਸੰਪਰਕ ਪਤਾ ਬਦਲੋ। ਸ਼ੁਰੂਆਤੀ ਮਿਤੀ ਨੂੰ ਸੇਵਾ ਦੀਆਂ ਮੌਜੂਦਾ ਮਿਤੀ-ਸੰਬੰਧੀ ਸ਼ਰਤਾਂ ਪੂਰੀਆਂ ਕਰਣੀਆਂ ਚਾਹੀਦੀਆਂ ਹਨ। ਬਜਟ ਦੇਰੀ ਨਾਲ ਮਿਲਣ ਵਾਲੇ ਬਿਲਿੰਗ ਡਾਟੇ ਦੇ ਆਧਾਰ ਉੱਤੇ ਚੇਤਾਵਨੀਆਂ ਦਿੰਦੇ ਹਨ; ਇਹ ਖਰਚੇ ਰੋਕਦੇ ਨਹੀਂ।

```bicep
param budgetStartDate string

@description('Enable cost management alerts')
param enableCostAlerts bool = true

resource budgetAlert 'Microsoft.Consumption/budgets@2024-08-01' = if (enableCostAlerts) {
  name: 'ai-budget-alert'
  properties: {
    timePeriod: {
      startDate: budgetStartDate
    }
    timeGrain: 'Monthly'
    amount: 1000
    category: 'Cost'
    notifications: {
      Actual_GreaterThan_80_Percent: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 80
        contactEmails: [
          'admin@yourcompany.com'
        ]
      }
    }
  }
}
```

## ਨਿਗਰਾਨੀ ਅਤੇ ਅਵਲੋਕਨਯੋਗਤਾ

### Application Insights ਏਕੀਕਰਨ

AI ਵਰਕਲੋਡਾਂ ਲਈ ਨਿਗਰਾਨੀ ਸੰਰਚਿਤ ਕਰੋ:

```bicep
resource applicationInsights 'Microsoft.Insights/components@2020-02-02' = {
  name: applicationInsightsName
  location: location
  kind: 'web'
  properties: {
    Application_Type: 'web'
    WorkspaceResourceId: logAnalyticsWorkspace.id
  }
}

```

ਸਰੋਤ ਦੇ ਇਸ ਟੁਕੜੇ ਵਿੱਚ ਮੰਨਿਆ ਗਿਆ ਹੈ ਕਿ `applicationInsightsName`, `location`ਮੌਜੂਦ ਹੈ, ਅਤੇ ਇੱਕ `logAnalyticsWorkspace`ਪਹਿਲਾਂ ਤੋਂ ਮੌਜੂਦ ਹੈ। ਇਹ ਨਿਗਰਾਨੀ ਪ੍ਰੋਵਿਜ਼ਨ ਕਰਦਾ ਹੈ, ਪਰ ਐਪ ਨੂੰ ਇੰਸਟਰੂਮੈਂਟ ਨਹੀਂ ਕਰਦਾ ਅਤੇ ਕਸਟਮ ਮੈਟ੍ਰਿਕਸ ਨਹੀਂ ਬਣਾਉਂਦਾ।

### ਕਸਟਮ ਮੈਟ੍ਰਿਕਸ

AI-ਵਿਸ਼ੇਸ਼ ਮੈਟ੍ਰਿਕਸ ਟ੍ਰੈਕ ਕਰੋ:

ਸਮਰਥਿਤ [Azure Monitor OpenTelemetry ਵੰਡ](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)ਦੀ ਵਰਤੋਂ ਕਰੋ, ਪੁਰਾਣੇ `applicationinsights` Python SDK ਦੀ ਨਹੀਂ। ਇੰਸਟਾਲ ਕਰੋ `azure-monitor-opentelemetry`ਸੰਰਚਿਤ ਕਰੋ `APPLICATIONINSIGHTS_CONNECTION_STRING`ਅਤੇ ਸ਼ੁਰੂਆਤ ਵੇਲੇ ਇੱਕ ਵਾਰ ਸ਼ੁਰੂ ਕਰੋ:

```python
from azure.monitor.opentelemetry import configure_azure_monitor
from opentelemetry import trace

configure_azure_monitor()
tracer = trace.get_tracer(__name__)

def record_request(model: str, tokens: int, latency_ms: int, success: bool):
    with tracer.start_as_current_span("AI_Model_Request") as span:
        span.set_attribute("ai.model", model)
        span.set_attribute("ai.tokens", tokens)
        span.set_attribute("ai.latency_ms", latency_ms)
        span.set_attribute("ai.success", success)
```

ਇਹ ਐਟ੍ਰਿਬਿਊਟ ਭੇਜਣ ਦੀ ਉਦਾਹਰਨ ਹੈ, ਅਸਲ ਮਾਡਲ-ਕਾਲ ਇੰਸਟਰੂਮੈਂਟੇਸ਼ਨ ਦੀ ਨਹੀਂ। ਮਿਆਦ ਮਾਪਣ ਲਈ ਅਸਲ ਬੇਨਤੀ ਨੂੰ ਇੱਕ ਸਪੈਨ ਵਿੱਚ ਲਪੇਟੋ; ਜਾਂਚੋ `dependencies`/`traces` Application Insights ਵਿੱਚ। ਸੰਵੇਦਨਸ਼ੀਲ ਡਾਟਾ ਵਾਲੇ ਪ੍ਰੌਮਪਟ, ਜਵਾਬ, ਕੁੰਜੀਆਂ ਜਾਂ ਕੱਚੇ ਅਪਵਾਦ ਸੁਨੇਹੇ ਨਾ ਭੇਜੋ।

### ਹੈਲਥ ਜਾਂਚਾਂ

AI ਸੇਵਾ ਦੀ ਸਿਹਤ ਨਿਗਰਾਨੀ ਲਾਗੂ ਕਰੋ:

ਇੰਸਟਾਲ ਕਰੋ `fastapi`, `uvicorn`, `httpx`ਅਤੇ `azure-identity`ਐਂਡਪੌਇੰਟ ਨੂੰ ਉੱਪਰ ਦਿੱਤੇ ਡਿਪਲੌਇਮੈਂਟ ਵੇਰੀਏਬਲਾਂ ਨਾਲ ਸੈੱਟ ਕਰੋ ਅਤੇ ਕਾਲਰ ਨੂੰ/ਇਜਾਜ਼ਤ ਦਿਓ `Cognitive Services OpenAI User`. ਇਹ **ਤਿਆਰੀ ਜਾਂਚ** Entra ID ਨਾਲ Azure OpenAI v1 ਡਾਟਾ ਪਲੇਨ ਵਰਤਦੀ ਹੈ; ਇਸ ਨਾਲ ਬਿਲਯੋਗ ਮਾਡਲ ਕਾਲ ਹੁੰਦੀ ਹੈ। ਚਲਾਓ `uvicorn health:app` ਇਸਨੂੰ `health.py`ਵਜੋਂ ਸੰਭਾਲਣ ਤੋਂ ਬਾਅਦ। ਵੱਖਰੀ ਹਲਕੀ ਲਾਈਵਨੈੱਸ ਜਾਂਚ ਵਰਤੋ, ਦਰ-ਸੀਮਾ ਲਾਗੂ ਕਰੋ/ਤਿਆਰੀ ਨਤੀਜੇ ਕੈਸ਼ ਕਰੋ ਅਤੇ ਪਹੁੰਚ ਨਿਯੰਤਰਣ ਬਿਨਾਂ ਇਸ ਰੂਟ ਨੂੰ ਜਨਤਕ ਤੌਰ ਉੱਤੇ ਉਪਲਬਧ ਨਾ ਕਰੋ।

```python
# health.py
import os
from fastapi import FastAPI, HTTPException
import httpx
from azure.identity.aio import DefaultAzureCredential

app = FastAPI()

@app.get("/health/ai-models")
async def check_ai_models():
    """Check AI model availability."""
    try:
        async with DefaultAzureCredential() as credential:
            token = await credential.get_token("https://ai.azure.com/.default")
        endpoint = os.environ["AZURE_OPENAI_ENDPOINT"].rstrip("/")
        async with httpx.AsyncClient(timeout=20.0) as client:
            response = await client.post(
                f"{endpoint}/openai/v1/chat/completions",
                headers={"Authorization": f"Bearer {token.token}"},
                json={
                    "model": os.environ["AZURE_OPENAI_CHAT_DEPLOYMENT"],
                    "messages": [{"role": "user", "content": "Reply OK."}],
                    "max_completion_tokens": 4096,
                },
            )
        response.raise_for_status()
        body = response.json()
        choices = body.get("choices", [])
        if not choices or choices[0].get("finish_reason") != "stop" or not choices[0].get("message", {}).get("content"):
            raise RuntimeError("Model did not complete a text response")
        return {"status": "healthy"}
    except Exception:
        # Record sanitized internal diagnostics, not service responses/tokens.
        raise HTTPException(status_code=503, detail="AI readiness check failed") from None
```

ਉਮੀਦਿਤ ਨਤੀਜਾ: `GET /health/ai-models` ਵਾਪਸ ਕਰਦਾ ਹੈ `200 {"status":"healthy"}` ਜਦੋਂ ਸੰਰਚਿਤ ਚੈਟ ਡਿਪਲੌਇਮੈਂਟ ਵਰਤਣਯੋਗ ਹੋਵੇ, ਜਾਂ `503` ਉੱਪਰੀ ਪੱਧਰ ਦੇ ਵੇਰਵੇ ਉਜਾਗਰ ਕੀਤੇ ਬਿਨਾਂ। ਡਿਪਲੌਇਮੈਂਟਾਂ ਦੀ ਸੂਚੀ ਬਣਾਉਣਾ ਪ੍ਰਬੰਧਨ ਪਲੇਨ ਦਾ ਕੰਮ ਹੈ ਅਤੇ ਡਾਟਾ ਪਲੇਨ ਲਈ ਸਹੀ ਹੈਲਥ ਜਾਂਚ ਨਹੀਂ।

## ਅਗਲੇ ਕਦਮ

1. **ਵੇਖੋ [Microsoft Foundry ਏਕੀਕਰਨ ਗਾਈਡ](microsoft-foundry-integration.md)** ਸੇਵਾ ਏਕੀਕਰਨ ਦੇ ਤਰੀਕਿਆਂ ਲਈ
2. **ਪੂਰੀ ਕਰੋ [AI ਵਰਕਸ਼ਾਪ ਲੈਬ](ai-workshop-lab.md)** ਅਮਲੀ ਤਜਰਬੇ ਲਈ
3. **ਲਾਗੂ ਕਰੋ [ਉਤਪਾਦਨ AI ਅਮਲ](../chapter-08-production/production-ai-practices.md)** ਐਂਟਰਪ੍ਰਾਈਜ਼ ਡਿਪਲੌਇਮੈਂਟਾਂ ਲਈ
4. **ਪੜਚੋਲ ਕਰੋ [AI ਸਮੱਸਿਆ-ਨਿਵਾਰਣ ਗਾਈਡ](../chapter-07-troubleshooting/ai-troubleshooting.md)** ਆਮ ਸਮੱਸਿਆਵਾਂ ਲਈ

## ਸਰੋਤ

- [Microsoft Foundry ਮਾਡਲਾਂ ਦੀ ਉਪਲਬਧਤਾ](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Azure Developer CLI ਦਸਤਾਵੇਜ਼](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Container Apps ਸਕੇਲਿੰਗ](https://learn.microsoft.com/azure/container-apps/scale-app)
- [AI ਮਾਡਲ ਲਾਗਤ ਅਨੁਕੂਲਨ](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**ਅਧਿਆਇ ਨੇਵੀਗੇਸ਼ਨ:**
- **📚 ਕੋਰਸ ਮੁੱਖ ਪੰਨਾ**: [ਸ਼ੁਰੂਆਤੀਆਂ ਲਈ AZD](../../README.md)
- **📖 ਮੌਜੂਦਾ ਅਧਿਆਇ**: ਅਧਿਆਇ 2 - AI-ਪਹਿਲਾਂ ਵਿਕਾਸ
- **⬅️ ਪਿਛਲਾ**: [AI ਏਜੰਟ](agents.md)
- **➡️ ਅਗਲਾ**: [AI ਵਰਕਸ਼ਾਪ ਲੈਬ](ai-workshop-lab.md)
- **🚀 ਅਗਲਾ ਅਧਿਆਇ**: [ਅਧਿਆਇ 3: ਸੰਰਚਨਾ](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->