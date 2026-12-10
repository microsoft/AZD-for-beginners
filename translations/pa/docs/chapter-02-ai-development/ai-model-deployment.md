# Azure Developer CLI ਨਾਲ AI ਮਾਡਲ ਤੈਨਾਤ ਕਰਨਾ

**ਅਧਿਆਇ ਨੈਵੀਗੇਸ਼ਨ:**
- **📚 ਕੋਰਸ ਮੁੱਖ-ਪੰਨਾ**: [ਸ਼ੁਰੂਆਤੀਆਂ ਲਈ AZD](../../README.md)
- **📖 ਮੌਜੂਦਾ ਅਧਿਆਇ**: ਅਧਿਆਇ 2 - AI-ਪਹਿਲਾਂ ਵਿਕਾਸ
- **⬅️ ਪਿਛਲਾ**: [AI ਏਜੰਟ](agents.md)
- **➡️ ਅੱਗੇ**: [AI ਵਰਕਸ਼ਾਪ ਲੈਬ](ai-workshop-lab.md)
- **🚀 ਅਗਲਾ ਅਧਿਆਇ**: [ਅਧਿਆਇ 3: ਸੰਰਚਨਾ](../chapter-03-configuration/configuration.md)

ਇਹ ਗਾਈਡ AZD ਟੈਂਪਲੇਟਾਂ ਦੀ ਵਰਤੋਂ ਕਰਕੇ AI ਮਾਡਲ ਤੈਨਾਤ ਕਰਨ ਲਈ ਵਿਸਤ੍ਰਿਤ ਹਦਾਇਤਾਂ ਦਿੰਦੀ ਹੈ, ਜਿਸ ਵਿੱਚ ਮਾਡਲ ਚੁਣਨ ਤੋਂ ਲੈ ਕੇ ਉਤਪਾਦਨ ਤੈਨਾਤੀ ਦੇ ਤਰੀਕਿਆਂ ਤੱਕ ਸਭ ਕੁਝ ਸ਼ਾਮਲ ਹੈ।

> **ਰੀਲੀਜ਼ ਸਮੀਖਿਆ (2026-11-04):** ਸੰਬੰਧਿਤ CLI ਤਬਦੀਲੀਆਂ ਦੀ ਸਮੀਖਿਆ ਇਸ ਦੇ ਮੁਕਾਬਲੇ ਕੀਤੀ ਗਈ `azd` `1.37.2`; ਮਾਡਲਾਂ ਦੀ ਉਪਲਬਧਤਾ, ਵਰਜਨ ਅਤੇ ਕੋਟਾ ਖੇਤਰ ਅਤੇ ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਮੁਤਾਬਕ ਵੱਖਰੇ ਹੁੰਦੇ ਹਨ। `azd deploy --timeout <seconds>` ਸੇਵਾ ਤੈਨਾਤੀ ਦੀ ਮਿਆਦ ਨਿਰਧਾਰਤ ਕਰਦਾ ਹੈ, ਏਜੰਟ ਦੇ ਸਰਗਰਮ ਹੋਣ ਦੀ ਗਾਰੰਟੀ ਨਹੀਂ। ਵੇਖੋ [ਮੌਜੂਦਾ ਰੀਲੀਜ਼ ਨੋਟਸ ਅਤੇ AI ਮਾਈਗ੍ਰੇਸ਼ਨ ਮਾਰਗਦਰਸ਼ਨ](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

## ਵਿਸ਼ਾ-ਸੂਚੀ

- [ਮਾਡਲ ਚੋਣ ਰਣਨੀਤੀ](#model-selection-strategy)
- [AI ਮਾਡਲਾਂ ਲਈ AZD ਸੰਰਚਨਾ](#azd-configuration-for-ai-models)
- [ਤੈਨਾਤੀ ਦੇ ਤਰੀਕੇ](#deployment-patterns)
- [ਮਾਡਲ ਪ੍ਰਬੰਧਨ](#model-management)
- [ਉਤਪਾਦਨ ਸੰਬੰਧੀ ਵਿਚਾਰ](#production-considerations)
- [ਨਿਗਰਾਨੀ ਅਤੇ ਅਵਲੋਕਨਯੋਗਤਾ](#monitoring-and-observability)

## ਮਾਡਲ ਚੋਣ ਰਣਨੀਤੀ

### Microsoft Foundry ਵਿੱਚ Azure OpenAI ਮਾਡਲ

ਆਪਣੇ ਵਰਤੋਂ-ਮਾਮਲੇ ਲਈ ਸਹੀ ਮਾਡਲ ਚੁਣੋ:

Bicep ਵਿੱਚ ਮਾਡਲ ਤੈਨਾਤੀਆਂ ਘੋਸ਼ਿਤ ਕਰੋ (ਹੇਠਾਂ), ਮਨਮਾਨੀ `services.*.config.AZURE_OPENAI_MODELS` ਸੈਟਿੰਗਾਂ ਵਿੱਚ ਨਹੀਂ। AZD ਅਜਿਹੀ ਸੈਟਿੰਗ ਨੂੰ ਮਾਡਲ ਸਰੋਤਾਂ ਦੀ ਸੂਚੀ ਵਜੋਂ ਨਹੀਂ ਸਮਝਦਾ। ਕਿਸੇ ਸੇਵਾ ਦਾ `project` ਐਪਲੀਕੇਸ਼ਨ ਸਰੋਤ ਕੋਡ ਵੱਲ ਸੰਕੇਤ ਕਰਦਾ ਹੈ, ਇਸ ਦੀ `infra/` ਡਾਇਰੈਕਟਰੀ ਵੱਲ ਨਹੀਂ।

ਉਦਾਹਰਨਾਂ ਵਿੱਚ ਪ੍ਰਕਾਸ਼ਿਤ `gpt-4.1-mini` ਵਰਜਨ **`2025-04-14`** ਅਤੇ ਐਂਬੈਡਿੰਗ ਵਰਜਨ ਵਰਤੇ ਗਏ ਹਨ **`1`**. ਪ੍ਰੋਵਿਜ਼ਨ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਪੁਸ਼ਟੀ ਕਰੋ ਕਿ ਮਾਡਲ ਵਰਜਨ ਅਤੇ ਤੈਨਾਤੀ SKU ਤੁਹਾਡੇ ਟਾਰਗੇਟ ਖੇਤਰ/ਦੇ ਖਾਤੇ ਵਿੱਚ ਸਮਰਥਿਤ ਹਨ।

### ਮਾਡਲ ਸਮਰੱਥਾ ਦੀ ਯੋਜਨਾ

| ਮਾਡਲ ਦੀ ਕਿਸਮ | ਵਰਤੋਂ-ਮਾਮਲਾ | ਟੋਕਨਾਂ ਦੀ ਅੰਦਾਜ਼ਨ ਮੰਗ | ਲਾਗਤ ਸੰਬੰਧੀ ਵਿਚਾਰ |
|------------|----------|---------------------|-------------------|
| gpt-4.1-mini | ਚੈਟ, ਸਵਾਲ-ਜਵਾਬ | 10,000-50,000 TPM | ਆਪਣੇ ਵਰਕਲੋਡ ਲਈ ਲਾਗਤ ਅਤੇ ਗੁਣਵੱਤਾ ਦਾ ਬੈਂਚਮਾਰਕ ਕਰੋ |
| gpt-4.1 | ਗੁੰਝਲਦਾਰ ਕੰਮ | 20,000-100,000 TPM | ਟੋਕਨ ਲਾਗਤ ਦੇ ਮੁਕਾਬਲੇ ਗੁਣਵੱਤਾ ਵਿੱਚ ਵਾਧੇ ਦਾ ਮੁਲਾਂਕਣ ਕਰੋ |
| text-embedding-3-large | ਖੋਜ, RAG | 30,000-120,000 TPM | ਡਾਟਾ ਭਰਨ ਦੇ ਨਾਲ-ਨਾਲ ਪੁੱਛਗਿੱਛ ਟ੍ਰੈਫਿਕ ਨੂੰ ਵੀ ਧਿਆਨ ਵਿੱਚ ਰੱਖੋ |
| Whisper | ਬੋਲੀ ਤੋਂ ਲਿਖਤ | ਆਡੀਓ ਦੀ ਮਿਆਦ ਅਤੇ ਬੇਨਤੀ ਸੀਮਾਵਾਂ ਦੇ ਆਧਾਰ 'ਤੇ ਯੋਜਨਾ ਬਣਾਓ | ਲਿਖਤੀ-ਮਾਡਲ ਵਾਲਾ TPM ਸਮਰੱਥਾ ਫਾਰਮੂਲਾ ਨਾ ਵਰਤੋ |

TPM ਦਾ ਅਰਥ ਹੈ ਟੋਕਨ ਪ੍ਰਤੀ ਮਿੰਟ। ਇਨ੍ਹਾਂ Standard ਲਿਖਤੀ ਤੈਨਾਤੀਆਂ ਲਈ, ARM `sku.capacity` ਨੂੰ **1,000-TPM ਇਕਾਈਆਂ**, ਨਾ ਕਿ ਵਿਅਕਤੀਗਤ TPM (ਸਮਰੱਥਾ `10` ਦਾ ਅਰਥ 10,000 TPM ਹੈ). RPM-ਤੋਂ-TPM ਅਨੁਪਾਤ ਮਾਡਲ/ਤੈਨਾਤੀ ਦੀ ਕਿਸਮ ਮੁਤਾਬਕ ਵੱਖਰੇ ਹੁੰਦੇ ਹਨ; ਦੋਵੇਂ ਸੀਮਾਵਾਂ ਦੀ ਪੁਸ਼ਟੀ [ਕੋਟਾ ਦਸਤਾਵੇਜ਼ਾਂ](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic)ਵਿੱਚ ਕਰੋ। ਇਹ ਰੇਂਜਾਂ ਸਿਰਫ਼ ਉਦਾਹਰਨਾਂ ਹਨ, ਸਮਰੱਥਾ ਨਿਰਧਾਰਤ ਕਰਨ ਦੀਆਂ ਸਿਫ਼ਾਰਸ਼ਾਂ ਨਹੀਂ।

## AI ਮਾਡਲਾਂ ਲਈ AZD ਸੰਰਚਨਾ

### Bicep ਟੈਂਪਲੇਟ ਸੰਰਚਨਾ

Bicep ਟੈਂਪਲੇਟਾਂ ਰਾਹੀਂ ਮਾਡਲ ਤੈਨਾਤੀਆਂ ਬਣਾਓ:

```bicep
// infra/main.bicep
param openAiAccountName string
param location string = resourceGroup().location

@description('OpenAI model deployments')
param openAiModelDeployments array = [
  {
    name: 'gpt-4.1-mini'
    model: {
      format: 'OpenAI'
      name: 'gpt-4.1-mini'
      version: '2025-04-14'
    }
    sku: {
      name: 'Standard'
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

ਇਹ ਸਰੋਤ-ਸਮੂਹ ਦੇ ਦਾਇਰੇ ਵਾਲੀ **ਵਿਕਾਸ ਬੁਨਿਆਦੀ ਢਾਂਚੇ ਦੀ ਉਦਾਹਰਨ**, ਹੈ, ਪੂਰਾ AZD ਐਪਲੀਕੇਸ਼ਨ ਟੈਂਪਲੇਟ ਨਹੀਂ। ਖਾਤਾ ਜਨਤਕ ਨੈੱਟਵਰਕ ਪਹੁੰਚ ਦੀ ਇਜਾਜ਼ਤ ਦਿੰਦਾ ਹੈ ਅਤੇ ਕਾਲਰਾਂ ਲਈ Entra ID/RBAC ਪ੍ਰਮਾਣਿਕਤਾ (`Cognitive Services OpenAI User` ਲਾਜ਼ਮੀ ਕਰਦਾ ਹੈ). ਉਤਪਾਦਨ ਲਈ ਅਧਿਆਇ 8 ਵਿੱਚ ਦੱਸੇ ਨਿੱਜੀ ਐਂਡਪੋਇੰਟ, DNS ਅਤੇ ਐਪਲੀਕੇਸ਼ਨ ਕਨੈਕਟੀਵਿਟੀ ਦੀ ਲੋੜ ਹੈ। ਪੂਰੀ ਤੈਨਾਤੀ ਲਈ AZD ਨੂੰ ਮੁੱਖ ਟੈਂਪਲੇਟ/ਪੈਰਾਮੀਟਰ ਮੈਪਿੰਗ ਅਤੇ ਐਪਲੀਕੇਸ਼ਨ-ਹੋਸਟ ਸਰੋਤਾਂ ਦੀ ਵੀ ਲੋੜ ਹੈ; ਪੂਰੀ ਤੈਨਾਤੀ ਲਈ ਚੱਲਦਾ ਨਮੂਨਾ ਵਰਤੋ।

### ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ

ਆਪਣੇ ਐਪਲੀਕੇਸ਼ਨ ਵਾਤਾਵਰਣ ਦੀ ਸੰਰਚਨਾ ਕਰੋ:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-4.1-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

ਇਹ ਐਪਲੀਕੇਸ਼ਨ ਵੱਲੋਂ ਪਰਿਭਾਸ਼ਿਤ ਨਾਮ ਹਨ; ਇਨ੍ਹਾਂ ਨੂੰ ਆਪਣੇ ਹੋਸਟ ਦੀ ਸੰਰਚਨਾ ਨਾਲ ਜੋੜੋ। ਹੇਠਾਂ ਦਿੱਤੀ ਹੈਲਥ ਜਾਂਚ ਵੱਲੋਂ ਵਰਤੇ Azure OpenAI v1 ਐਂਡਪੋਇੰਟ ਲਈ ਮਿਤੀ ਵਾਲੇ `api-version` ਕੁਐਰੀ ਪੈਰਾਮੀਟਰ ਦੀ ਲੋੜ ਨਹੀਂ; ਪੁਰਾਣੇ `AzureOpenAI` ਕਲਾਇੰਟਾਂ ਨੂੰ ਇਸ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ, ਇਸ ਲਈ ਆਪਣੀ ਐਪਲੀਕੇਸ਼ਨ ਵੱਲੋਂ ਵਰਤੀ API ਪੀੜ੍ਹੀ ਅਨੁਸਾਰ ਚੱਲੋ।

## ਤੈਨਾਤੀ ਦੇ ਤਰੀਕੇ

### ਤਰੀਕਾ 1: ਇੱਕ-ਖੇਤਰੀ ਤੈਨਾਤੀ

```yaml
# azure.yaml - Single region
services:
  ai-app:
    project: ./src
    host: containerapp
    env:
      AZURE_OPENAI_ENDPOINT: ${AZURE_OPENAI_ENDPOINT}
      AZURE_OPENAI_CHAT_DEPLOYMENT: gpt-4.1-mini
```

ਇਸ ਲਈ ਸਭ ਤੋਂ ਵਧੀਆ:
- ਵਿਕਾਸ ਅਤੇ ਜਾਂਚ
- ਇੱਕੋ ਬਾਜ਼ਾਰ ਲਈ ਐਪਲੀਕੇਸ਼ਨਾਂ
- ਲਾਗਤ ਅਨੁਕੂਲਨ

### ਤਰੀਕਾ 2: ਬਹੁ-ਖੇਤਰੀ ਤੈਨਾਤੀ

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

ਛੱਡੀਆਂ ਗਈਆਂ ਖਾਤਾ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ/ਲਈ SKU ਦੇਣਾ ਲਾਜ਼ਮੀ ਹੈ; ਇਸ ਰੂਪ ਵਿੱਚ ਇਹ ਟੁਕੜਾ ਤੈਨਾਤ ਨਹੀਂ ਕੀਤਾ ਜਾ ਸਕਦਾ। ਹਰ ਖਾਤੇ ਵਿੱਚ ਮਾਡਲ ਤੈਨਾਤ ਕਰੋ ਅਤੇ ਰੂਟਿੰਗ/ਫੇਲਓਵਰ ਅਤੇ ਡਾਟਾ-ਰਿਹਾਇਸ਼ ਨਿਯੰਤਰਣ ਵੱਖਰੇ ਤੌਰ 'ਤੇ ਲਾਗੂ ਕਰੋ।

ਇਸ ਲਈ ਸਭ ਤੋਂ ਵਧੀਆ:
- ਵਿਸ਼ਵ-ਪੱਧਰੀ ਐਪਲੀਕੇਸ਼ਨਾਂ
- ਉੱਚ ਉਪਲਬਧਤਾ ਦੀਆਂ ਲੋੜਾਂ
- ਲੋਡ ਵੰਡ

### ਤਰੀਕਾ 3: ਹਾਈਬ੍ਰਿਡ ਤੈਨਾਤੀ

Microsoft Foundry ਮਾਡਲਾਂ ਨੂੰ ਹੋਰ AI ਸੇਵਾਵਾਂ ਨਾਲ ਜੋੜੋ:

ਹੇਠਾਂ ਦਿੱਤੇ ਟੁਕੜਿਆਂ ਲਈ ਇਹ ਮੰਨਿਆ ਗਿਆ ਹੈ ਕਿ ਨਾਮ ਅਤੇ `location` ਮੌਜੂਦਾ ਟੈਂਪਲੇਟ ਵੱਲੋਂ ਦਿੱਤੇ ਗਏ ਹਨ।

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

ਆਪਣੀ ਐਪਲੀਕੇਸ਼ਨ ਦੀ ਸੰਰਚਨਾ ਜਾਂ IaC ਵਿੱਚ ਮਾਡਲ ਵਰਜਨਾਂ ਦਾ ਰਿਕਾਰਡ ਰੱਖੋ। ਇਹ JSON ਇੱਕ **ਐਪਲੀਕੇਸ਼ਨ ਵੱਲੋਂ ਪਰਿਭਾਸ਼ਿਤ ਉਦਾਹਰਨ**, ਹੈ, AZD ਦੀ ਅੰਦਰੂਨੀ ਮਾਡਲ ਸਕੀਮਾ ਨਹੀਂ; ਫਾਲਬੈਕ ਨੂੰ ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ ਲਾਗੂ ਅਤੇ ਤੈਨਾਤ ਕਰਨਾ ਲਾਜ਼ਮੀ ਹੈ:

```json
{
  "models": {
    "chat": {
      "name": "gpt-4.1-mini",
      "version": "2025-04-14",
      "fallback": "gpt-4.1"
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
  --query "[?name=='gpt-4.1-mini']"

```

ਚਲਾਓ `azd up` **ਹੁੱਕ ਤੋਂ ਬਾਹਰ** ਬਦਲੇ ਹੋਏ ਮਾਡਲ ਬੁਨਿਆਦੀ ਢਾਂਚੇ ਨੂੰ ਲਾਗੂ ਕਰਨ ਅਤੇ ਕੋਡ ਤੈਨਾਤ ਕਰਨ ਲਈ। ਕਦੇ ਵੀ `azd deploy` ਨੂੰ ਕਿਸੇ `predeploy` ਹੁੱਕ ਤੋਂ ਨਾ ਚਲਾਓ: ਇਸ ਨਾਲ ਉਹੀ ਹੁੱਕ ਮੁੜ ਚਾਲੂ ਹੋ ਜਾਂਦਾ ਹੈ। `azd deploy --timeout 1800` ਐਪਲੀਕੇਸ਼ਨ ਤੈਨਾਤੀ ਦਾ ਸਮਾਂ ਵਧਾਉਂਦਾ ਹੈ; ਇਹ Bicep ਸਰੋਤਾਂ ਨੂੰ ਅੱਪਡੇਟ ਨਹੀਂ ਕਰਦਾ।

### A/B ਜਾਂਚ

ਹੇਠਾਂ ਦਿੱਤਾ ਉਦਾਹਰਨੀ ਸਰੋਤ ਤੈਨਾਤੀ ਦਾ ਨਾਮ ਅਤੇ ਸਮਰੱਥਾ ਚੁਣਦਾ ਹੈ; ਇਹ **ਇੱਕ** ਤੈਨਾਤੀ ਬਣਾਉਂਦਾ ਹੈ, A/B ਜਾਂਚ ਨਹੀਂ। ਅਸਲ ਪ੍ਰਯੋਗ ਲਈ ਦੋ ਵੱਖਰੇ ਤੈਨਾਤੀ ਸਰੋਤ ਪ੍ਰੋਵਿਜ਼ਨ ਕਰੋ, ਬੇਨਤੀਆਂ ਦੇ ਨਿਯੰਤਰਿਤ ਹਿੱਸੇ ਨੂੰ ਹਰ ਇੱਕ ਵੱਲ ਭੇਜੋ ਅਤੇ ਗੁਣਵੱਤਾ, ਲੇਟੈਂਸੀ ਤੇ ਲਾਗਤ ਦੀ ਤੁਲਨਾ ਕਰੋ। ਇਸ ਵਿੱਚ ਖਾਤੇ ਦੀ ਉਦਾਹਰਨ ਵਾਲਾ `openAi` ਮੰਨਿਆ ਗਿਆ ਹੈ:

```bicep
param enableABTesting bool = false

resource chatDeployment 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAi
  name: 'gpt-4.1-mini-${enableABTesting ? 'v1' : 'prod'}'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'gpt-4.1-mini'
      version: '2025-04-14'
    }
  }
  sku: {
    name: 'Standard'
    capacity: enableABTesting ? 5 : 10
  }
}
```

## ਉਤਪਾਦਨ ਸੰਬੰਧੀ ਵਿਚਾਰ

### ਸਮਰੱਥਾ ਦੀ ਯੋਜਨਾ

ਵਰਤੋਂ ਦੇ ਪੈਟਰਨਾਂ ਦੇ ਆਧਾਰ 'ਤੇ ਲੋੜੀਂਦੀ ਸਮਰੱਥਾ ਦਾ ਹਿਸਾਬ ਲਗਾਓ:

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

ਅਨੁਮਾਨਿਤ ਆਉਟਪੁੱਟ: `Required capacity: 9100 TPM`. 1,000-TPM ਸਮਰੱਥਾ ਇਕਾਈਆਂ ਨਾਲ ਘੱਟੋ-ਘੱਟ `10`ਤੱਕ ਰਾਊਂਡ ਅੱਪ ਕਰੋ, ਫਿਰ ਮਾਡਲ-ਵਿਸ਼ੇਸ਼ RPM ਅਤੇ ਸੇਵਾ ਦੀ ਦਰ-ਸੀਮਾ ਦਾ ਅੰਦਾਜ਼ਾ ਜਾਂਚੋ (ਮੰਗੇ ਗਏ ਆਉਟਪੁੱਟ ਬਜਟ ਸਮੇਤ). ਟੋਕਨ ਮੰਗ ਦਾ ਇਹ ਅੰਦਾਜ਼ਾ ਥਰੌਟਲਿੰਗ ਤੋਂ ਬਚਾਅ ਦੀ ਗਾਰੰਟੀ ਨਹੀਂ ਦਿੰਦਾ।

### ਆਟੋ-ਸਕੇਲਿੰਗ ਸੰਰਚਨਾ

Container Apps ਲਈ ਆਟੋ-ਸਕੇਲਿੰਗ ਦੀ ਸੰਰਚਨਾ ਕਰੋ:

**ਅੰਸ਼ਕ ਸਰੋਤ:** ਨੂੰ ਮਿਲਾਓ `template.scale` ਪੂਰੀ Container App ਸੈਟਿੰਗਾਂ ਵਿੱਚ, ਜਿਸ ਵਿੱਚ ਟਿਕਾਣਾ, ਪ੍ਰਬੰਧਿਤ ਵਾਤਾਵਰਣ, ਕੰਟੇਨਰ ਇਮੇਜ, ਸਰੋਤ ਅਤੇ ਇਨਗ੍ਰੈੱਸ ਸ਼ਾਮਲ ਹੋਣ। ਰੈਪਲਿਕਾਵਾਂ ਨੂੰ ਸਕੇਲ ਕਰਨ ਨਾਲ ਮਾਡਲ ਕੋਟਾ ਨਹੀਂ ਵਧਦਾ।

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

**ਉਦਾਹਰਨੀ ਬਜਟ ਸਰੋਤ:** ਨੂੰ ਪਰਿਭਾਸ਼ਿਤ ਕਰੋ `budgetStartDate` ਮੌਜੂਦਾ ਮਹੀਨੇ ਦੇ ਪਹਿਲੇ ਦਿਨ ਵਜੋਂ, UTC ਵਿੱਚ (ਉਦਾਹਰਨ ਲਈ `2026-11-01T00:00:00Z` ਇਸ ਸਮੀਖਿਆ ਲਈ), ਅਤੇ ਸੰਪਰਕ ਪਤਾ ਬਦਲੋ। ਸ਼ੁਰੂਆਤੀ ਮਿਤੀ ਸੇਵਾ ਦੀਆਂ ਮੌਜੂਦਾ ਮਿਤੀ-ਸੰਬੰਧੀ ਸ਼ਰਤਾਂ ਪੂਰੀ ਕਰੇ। ਬਜਟ ਦੇਰ ਨਾਲ ਆਉਣ ਵਾਲੇ ਬਿਲਿੰਗ ਡਾਟੇ ਬਾਰੇ ਚੇਤਾਵਨੀ ਦਿੰਦੇ ਹਨ; ਇਹ ਖਰਚਾ ਨਹੀਂ ਰੋਕਦੇ।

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

AI ਵਰਕਲੋਡਾਂ ਲਈ ਨਿਗਰਾਨੀ ਦੀ ਸੰਰਚਨਾ ਕਰੋ:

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

ਸਰੋਤ ਟੁਕੜੇ ਵਿੱਚ `applicationInsightsName`, `location`ਅਤੇ ਮੌਜੂਦਾ `logAnalyticsWorkspace`ਮੰਨੇ ਗਏ ਹਨ। ਇਹ ਨਿਗਰਾਨੀ ਤੈਨਾਤ ਕਰਦਾ ਹੈ, ਪਰ ਐਪ ਨੂੰ ਇੰਸਟਰੂਮੈਂਟ ਨਹੀਂ ਕਰਦਾ ਅਤੇ ਨਾ ਹੀ ਕਸਟਮ ਮੈਟ੍ਰਿਕ ਬਣਾਉਂਦਾ ਹੈ।

### ਕਸਟਮ ਮੈਟ੍ਰਿਕ

AI-ਵਿਸ਼ੇਸ਼ ਮੈਟ੍ਰਿਕਾਂ ਦਾ ਰਿਕਾਰਡ ਰੱਖੋ:

ਸਮਰਥਿਤ [Azure Monitor OpenTelemetry ਡਿਸਟ੍ਰੀਬਿਊਸ਼ਨ](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)ਵਰਤੋ, ਪੁਰਾਣਾ `applicationinsights` Python SDK ਨਹੀਂ। ਇੰਸਟਾਲ ਕਰੋ `azure-monitor-opentelemetry`, ਸੰਰਚਿਤ ਕਰੋ `APPLICATIONINSIGHTS_CONNECTION_STRING`, ਅਤੇ ਸ਼ੁਰੂਆਤ ਵੇਲੇ ਇੱਕ ਵਾਰ ਸ਼ੁਰੂ ਕਰੋ:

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

ਇਹ ਐਟ੍ਰਿਬਿਊਟ ਭੇਜਣ ਦੀ ਉਦਾਹਰਨ ਹੈ, ਅਸਲ ਮਾਡਲ-ਕਾਲ ਇੰਸਟਰੂਮੈਂਟੇਸ਼ਨ ਨਹੀਂ। ਮਿਆਦ ਮਾਪਣ ਲਈ ਅਸਲ ਬੇਨਤੀ ਨੂੰ ਇੱਕ ਸਪੈਨ ਵਿੱਚ ਲਪੇਟੋ; Application Insights ਵਿੱਚ `dependencies`/`traces` ਦੀ ਜਾਂਚ ਕਰੋ। ਸੰਵੇਦਨਸ਼ੀਲ ਡਾਟਾ ਵਾਲੇ ਪ੍ਰੌੰਪਟ, ਜਵਾਬ, ਕੁੰਜੀਆਂ ਜਾਂ ਕੱਚੇ ਅਪਵਾਦ ਸੁਨੇਹੇ ਨਾ ਭੇਜੋ।

### ਹੈਲਥ ਜਾਂਚਾਂ

AI ਸੇਵਾ ਦੀ ਸਿਹਤ ਦੀ ਨਿਗਰਾਨੀ ਲਾਗੂ ਕਰੋ:

ਇੰਸਟਾਲ ਕਰੋ `fastapi`, `uvicorn`, `httpx`, ਅਤੇ `azure-identity`. ਐਂਡਪੋਇੰਟ ਨੂੰ/ਉੱਪਰਲੇ ਤੈਨਾਤੀ ਵੇਰੀਏਬਲਾਂ ਨਾਲ ਸੈੱਟ ਕਰੋ ਅਤੇ ਕਾਲਰ ਨੂੰ `Cognitive Services OpenAI User`ਦਿਓ। ਇਹ **ਤਿਆਰੀ ਜਾਂਚ** Entra ID ਨਾਲ Azure OpenAI v1 ਡਾਟਾ ਪਲੇਨ ਵਰਤਦੀ ਹੈ; ਇਹ ਬਿਲਯੋਗ ਮਾਡਲ ਕਾਲ ਕਰਦੀ ਹੈ। ਇਸ ਨੂੰ `uvicorn health:app` ਨਾਲ ਚਲਾਓ, ਜਦੋਂ ਇਸਨੂੰ `health.py`ਵਜੋਂ ਸੇਵ ਕਰ ਲਵੋ। ਵੱਖਰੀ ਹਲਕੀ ਲਾਈਵਨੈੱਸ ਜਾਂਚ ਵਰਤੋ, ਦਰ-ਸੀਮਾ ਲਗਾਓ/ਤਿਆਰੀ ਦੇ ਨਤੀਜਿਆਂ ਨੂੰ ਕੈਸ਼ ਕਰੋ, ਅਤੇ ਪਹੁੰਚ ਨਿਯੰਤਰਣ ਤੋਂ ਬਿਨਾਂ ਇਹ ਰੂਟ ਜਨਤਕ ਨਾ ਕਰੋ।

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
                    "max_completion_tokens": 8,
                },
            )
        response.raise_for_status()
        return {"status": "healthy"}
    except Exception:
        # Record sanitized internal diagnostics, not service responses/tokens.
        raise HTTPException(status_code=503, detail="AI readiness check failed") from None
```

ਉਮੀਦਿਤ ਨਤੀਜਾ: `GET /health/ai-models` ਉਦੋਂ ਨਤੀਜਾ ਦਿੰਦਾ ਹੈ `200 {"status":"healthy"}` ਜਦੋਂ ਸੰਰਚਿਤ ਚੈਟ ਤੈਨਾਤੀ ਵਰਤਣਯੋਗ ਹੋਵੇ, ਨਹੀਂ ਤਾਂ `503` ਉੱਪਰੀ ਪੱਧਰ ਦੇ ਵੇਰਵੇ ਖੋਲ੍ਹੇ ਬਿਨਾਂ। ਤੈਨਾਤੀਆਂ ਦੀ ਸੂਚੀ ਬਣਾਉਣਾ ਪ੍ਰਬੰਧਨ-ਪਲੇਨ ਕਾਰਵਾਈ ਹੈ, ਅਤੇ ਡਾਟਾ-ਪਲੇਨ ਦੀ ਸਹੀ ਹੈਲਥ ਜਾਂਚ ਨਹੀਂ।

## ਅਗਲੇ ਕਦਮ

1. **ਵੇਖੋ [Microsoft Foundry ਏਕੀਕਰਨ ਗਾਈਡ](microsoft-foundry-integration.md)** ਸੇਵਾ ਏਕੀਕਰਨ ਦੇ ਤਰੀਕਿਆਂ ਲਈ
2. **ਪੂਰੀ ਕਰੋ [AI ਵਰਕਸ਼ਾਪ ਲੈਬ](ai-workshop-lab.md)** ਅਮਲੀ ਤਜਰਬੇ ਲਈ
3. **ਲਾਗੂ ਕਰੋ [ਉਤਪਾਦਨ AI ਅਭਿਆਸ](../chapter-08-production/production-ai-practices.md)** ਐਂਟਰਪ੍ਰਾਈਜ਼ ਤੈਨਾਤੀਆਂ ਲਈ
4. **ਵੇਖੋ [AI ਸਮੱਸਿਆ-ਨਿਵਾਰਣ ਗਾਈਡ](../chapter-07-troubleshooting/ai-troubleshooting.md)** ਆਮ ਸਮੱਸਿਆਵਾਂ ਲਈ

## ਸਰੋਤ

- [Microsoft Foundry ਮਾਡਲਾਂ ਦੀ ਉਪਲਬਧਤਾ](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Azure Developer CLI ਦਸਤਾਵੇਜ਼](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Container Apps ਸਕੇਲਿੰਗ](https://learn.microsoft.com/azure/container-apps/scale-app)
- [AI ਮਾਡਲ ਲਾਗਤ ਅਨੁਕੂਲਨ](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**ਅਧਿਆਇ ਨੈਵੀਗੇਸ਼ਨ:**
- **📚 ਕੋਰਸ ਮੁੱਖ-ਪੰਨਾ**: [ਸ਼ੁਰੂਆਤੀਆਂ ਲਈ AZD](../../README.md)
- **📖 ਮੌਜੂਦਾ ਅਧਿਆਇ**: ਅਧਿਆਇ 2 - AI-ਪਹਿਲਾਂ ਵਿਕਾਸ
- **⬅️ ਪਿਛਲਾ**: [AI ਏਜੰਟ](agents.md)
- **➡️ ਅੱਗੇ**: [AI ਵਰਕਸ਼ਾਪ ਲੈਬ](ai-workshop-lab.md)
- **🚀 ਅਗਲਾ ਅਧਿਆਇ**: [ਅਧਿਆਇ 3: ਸੰਰਚਨਾ](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->