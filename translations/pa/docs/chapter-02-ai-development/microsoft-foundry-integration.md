# AZD ਨਾਲ Microsoft Foundry ਦਾ ਏਕੀਕਰਨ

**ਅਧਿਆਇ ਨੈਵੀਗੇਸ਼ਨ:**
- **📚 ਕੋਰਸ ਦਾ ਮੁੱਖ ਪੰਨਾ**: [ਸ਼ੁਰੂਆਤ ਕਰਨ ਵਾਲਿਆਂ ਲਈ AZD](../../README.md)
- **📖 ਮੌਜੂਦਾ ਅਧਿਆਇ**: ਅਧਿਆਇ 2 - AI-ਪਹਿਲਾ ਵਿਕਾਸ
- **⬅️ ਪਿਛਲਾ ਅਧਿਆਇ**: [ਅਧਿਆਇ 1: ਤੁਹਾਡਾ ਪਹਿਲਾ ਪ੍ਰੋਜੈਕਟ](../chapter-01-foundation/first-project.md)
- **➡️ ਅੱਗੇ**: [AI ਏਜੰਟ](agents.md)
- **🚀 ਅਗਲਾ ਅਧਿਆਇ**: [ਅਧਿਆਇ 3: ਸੰਰਚਨਾ](../chapter-03-configuration/configuration.md)

## ਸੰਖੇਪ ਜਾਣਕਾਰੀ

ਇਹ ਗਾਈਡ ਦਿਖਾਉਂਦੀ ਹੈ ਕਿ Microsoft Foundry ਸੇਵਾਵਾਂ ਨੂੰ Azure Developer CLI ਨਾਲ ਕਿਵੇਂ ਜੋੜਿਆ ਜਾਵੇ (AZD) ਤਾਂ ਜੋ AI ਐਪਲੀਕੇਸ਼ਨਾਂ ਦੀ ਡਿਪਲੌਇਮੈਂਟ ਸੁਚਾਰੂ ਹੋ ਸਕੇ। Microsoft Foundry AI ਐਪਲੀਕੇਸ਼ਨਾਂ ਬਣਾਉਣ, ਡਿਪਲੌਇ ਕਰਨ ਅਤੇ ਪ੍ਰਬੰਧਿਤ ਕਰਨ ਲਈ ਇੱਕ ਵਿਆਪਕ ਪਲੇਟਫਾਰਮ ਦਿੰਦਾ ਹੈ, ਜਦਕਿ AZD ਬੁਨਿਆਦੀ ਢਾਂਚੇ ਅਤੇ ਡਿਪਲੌਇਮੈਂਟ ਦੀ ਪ੍ਰਕਿਰਿਆ ਨੂੰ ਸਰਲ ਬਣਾਉਂਦਾ ਹੈ।

## Microsoft Foundry ਕੀ ਹੈ?

Microsoft Foundry AI ਵਿਕਾਸ ਲਈ Microsoft ਦਾ ਏਕੀਕ੍ਰਿਤ ਪਲੇਟਫਾਰਮ ਹੈ, ਜਿਸ ਵਿੱਚ ਇਹ ਸ਼ਾਮਲ ਹਨ:

- **ਮਾਡਲ ਕੈਟਾਲਾਗ**: ਅਤਿ-ਆਧੁਨਿਕ AI ਮਾਡਲਾਂ ਤੱਕ ਪਹੁੰਚ
- **Prompt Flow**: AI ਵਰਕਫਲੋ ਲਈ ਵਿਜ਼ੂਅਲ ਡਿਜ਼ਾਈਨਰ
- **Microsoft Foundry ਪੋਰਟਲ**: AI ਐਪਲੀਕੇਸ਼ਨਾਂ ਲਈ ਏਕੀਕ੍ਰਿਤ ਵਿਕਾਸ ਵਾਤਾਵਰਣ
- **ਡਿਪਲੌਇਮੈਂਟ ਵਿਕਲਪ**: ਹੋਸਟਿੰਗ ਅਤੇ ਸਕੇਲਿੰਗ ਦੇ ਕਈ ਵਿਕਲਪ
- **ਸੁਰੱਖਿਆ ਅਤੇ ਰੱਖਿਆ**: ਜ਼ਿੰਮੇਵਾਰ AI ਦੀਆਂ ਬਿਲਟ-ਇਨ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ

## AZD + Microsoft Foundry: ਇਕੱਠੇ ਹੋਰ ਬਿਹਤਰ

| ਵਿਸ਼ੇਸ਼ਤਾ | Microsoft Foundry | AZD ਏਕੀਕਰਨ ਦਾ ਲਾਭ |
|---------|-----------------|------------------------|
| **ਮਾਡਲ ਡਿਪਲੌਇਮੈਂਟ** | ਪੋਰਟਲ ਰਾਹੀਂ ਮੈਨੂਅਲ ਡਿਪਲੌਇਮੈਂਟ | ਸਵੈਚਾਲਿਤ, ਦੁਹਰਾਈਆਂ ਜਾ ਸਕਣ ਵਾਲੀਆਂ ਡਿਪਲੌਇਮੈਂਟਾਂ |
| **ਬੁਨਿਆਦੀ ਢਾਂਚਾ** | ਪ੍ਰੋਜੈਕਟ ਅਤੇ ਸਰੋਤ ਸੰਰਚਨਾ | ਇਸ ਤੋਂ ਸ਼ੁਰੂ ਕਰੋ `azure.yaml`; ਲੋੜ ਪੈਣ ’ਤੇ Bicep ਜਾਂ Terraform ਬਾਹਰ ਕੱਢੋ |
| **ਵਾਤਾਵਰਣ ਪ੍ਰਬੰਧਨ** | ਇੱਕ ਵਾਤਾਵਰਣ ’ਤੇ ਧਿਆਨ | ਬਹੁ-ਵਾਤਾਵਰਣ (ਵਿਕਾਸ/ਸਟੇਜਿੰਗ/ਪ੍ਰੋਡਕਸ਼ਨ) |
| **CI/CD ਏਕੀਕਰਨ** | ਡਿਪਲੌਇਮੈਂਟ ਅਤੇ ਮੁਲਾਂਕਣ ਸੇਵਾਵਾਂ | GitHub Actions ਜਾਂ Azure DevOps ਵਿੱਚ ਸੰਰਚਨਾ ਮੁੜ ਵਰਤੋ |
| **ਲਾਗਤ ਪ੍ਰਬੰਧਨ** | ਬੁਨਿਆਦੀ ਨਿਗਰਾਨੀ | ਵਾਤਾਵਰਣ ਮੁਤਾਬਕ ਲਾਗਤ ਅਨੁਕੂਲਨ |

## ਪੂਰਵ-ਲੋੜਾਂ

- ਢੁਕਵੀਆਂ ਇਜਾਜ਼ਤਾਂ ਵਾਲੀ Azure ਸਬਸਕ੍ਰਿਪਸ਼ਨ
- GA Foundry ਵਰਕਫਲੋ ਲਈ Azure Developer CLI 1.37.0 ਜਾਂ ਇਸ ਤੋਂ ਬਾਅਦ ਦਾ ਸੰਸਕਰਣ
- Microsoft Foundry Models ਸੇਵਾਵਾਂ ਤੱਕ ਪਹੁੰਚ
- Microsoft Foundry ਦੀ ਬੁਨਿਆਦੀ ਜਾਣਕਾਰੀ

> **Foundry GA ਅੱਪਡੇਟ (2026-11-09):** ਇਹ `microsoft.foundry` ਐਕਸਟੈਂਸ਼ਨ ਬੰਡਲ ਸੰਸਕਰਣ 1.0 ਅਤੇ ਆਮ ਉਪਲਬਧਤਾ ਤੱਕ ਇਸ ਮਿਤੀ ਨੂੰ ਪਹੁੰਚਿਆ: [5 ਨਵੰਬਰ, 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)। ਹੇਠਾਂ ਦਿੱਤਾ ਵਾਕਥਰੂ ਉਸ ਐਲਾਨ ਅਤੇ ਲਿੰਕ ਕੀਤੀ Microsoft Learn ਤਤਕਾਲ ਸ਼ੁਰੂਆਤੀ ਗਾਈਡ ਦੀ ਪਾਲਣਾ ਕਰਦਾ ਹੈ। ਇਹ ਦਸਤਾਵੇਜ਼ੀ ਸਮੀਖਿਆ ਹੈ, ਲਾਈਵ ਡਿਪਲੌਇਮੈਂਟ ਦੀ ਪੁਸ਼ਟੀ ਨਹੀਂ। ਵਿਕਲਪਿਕ ਪ੍ਰੀਵਿਊ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਅਤੇ ਸੁਤੰਤਰ ਤੌਰ ’ਤੇ ਜਾਰੀ ਐਕਸਟੈਂਸ਼ਨਾਂ ਦੀ ਆਪਣੀ ਰਿਲੀਜ਼ ਸਥਿਤੀ ਰਹਿੰਦੀ ਹੈ।

**ਸਿੱਖਣ ਦੇ ਨਤੀਜੇ:** GA ਬੰਡਲ ਇੰਸਟਾਲ ਕਰੋ, ਕਿਸੇ ਏਜੰਟ ਦੇ ਇਸ ਦੀ ਸਮੀਖਿਆ ਕਰੋ: `azure.yaml`, ਸਥਾਨਕ ਅਤੇ ਡਿਪਲੌਇ ਕੀਤੇ ਜਵਾਬਾਂ ਦੀ ਤੁਲਨਾ ਕਰੋ, ਅਤੇ ਮੁਲਾਂਕਣ, CI/CD ਅਤੇ ਸਫਾਈ ਦੀਆਂ ਸੀਮਾਵਾਂ ਸਮਝਾਓ। ਕਦਮ-ਦਰ-ਕਦਮ ਏਜੰਟ ਡਿਪਲੌਇਮੈਂਟ ਲਈ ਇਸ ’ਤੇ ਜਾਓ: [ਹੋਸਟ ਕੀਤੇ ਏਜੰਟ ਦਾ ਵਾਕਥਰੂ](#hosted-agent-walkthrough-ga)। ਹੇਠਾਂ ਦਿੱਤੇ ਸਰੋਤ ਅੰਸ਼ ਹੋਰ ਏਕੀਕਰਨ ਪੈਟਰਨਾਂ ਨੂੰ ਕਵਰ ਕਰਦੇ ਹਨ।

## ਮੁੱਖ ਏਕੀਕਰਨ ਪੈਟਰਨ

**ਉਦਾਹਰਨਾਂ ਦਾ ਦਾਇਰਾ:** ਹੇਠਾਂ ਦਿੱਤੇ Bicep ਵਿੱਚ ਉਦਾਹਰਨ ਵਜੋਂ ਸਰੋਤ ਅੰਸ਼ ਹਨ, ਨਾ ਕਿ ਪੂਰਾ ਡਿਪਲੌਇ ਕਰਨ ਯੋਗ ਟੈਂਪਲੇਟ। ਜਿਸ ਟੈਂਪਲੇਟ ਵਿੱਚ ਇਹ ਹਨ, ਉਸ ਨੂੰ ਨਾਮ, `location`, ਹਵਾਲਾ ਦਿੱਤੇ ਸਰੋਤ, ਪਛਾਣਾਂ, ਆਉਟਪੁੱਟ ਅਤੇ ਐਪਲੀਕੇਸ਼ਨ ਹੋਸਟਿੰਗ ਪਰਿਭਾਸ਼ਿਤ ਕਰਨੇ ਚਾਹੀਦੇ ਹਨ। ਚਲਾਉਣ ਯੋਗ ਸ਼ੁਰੂਆਤੀ ਬਿੰਦੂ ਲਈ ਲਿੰਕ ਕੀਤਾ ਨਮੂਨਾ ਵਰਤੋ। Bash ਉਦਾਹਰਨਾਂ ਲਈ ਵੱਖਰੇ ਤੌਰ ’ਤੇ Azure CLI ਪ੍ਰਮਾਣੀਕਰਨ ਲੋੜੀਂਦਾ ਹੈ, ਇਸ ਤੋਂ ਇਲਾਵਾ: `azd auth login`.

### ਪੈਟਰਨ 1: Microsoft Foundry Models ਏਕੀਕਰਨ

**ਵਰਤੋਂ ਦਾ ਮਾਮਲਾ**: Microsoft Foundry ਵਿੱਚ Azure OpenAI ਮਾਡਲਾਂ ਨਾਲ ਚੈਟ ਐਪਲੀਕੇਸ਼ਨਾਂ ਡਿਪਲੌਇ ਕਰੋ

```yaml
# azure.yaml
name: ai-chat-app
services:
  api:
    project: ./api
    host: containerapp
    env:
      AZURE_OPENAI_ENDPOINT: ${AZURE_OPENAI_ENDPOINT}
```

**ਬੁਨਿਆਦੀ ਢਾਂਚਾ (main.bicep):**
```bicep
// Microsoft Foundry Models Account
resource openAIAccount 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: openAIAccountName
  location: location
  kind: 'OpenAI'
  sku: {
    name: 'S0'
  }
  properties: {
    customSubDomainName: openAIAccountName
    disableLocalAuth: true
  }
}

// Deploy GPT model
resource gptDeployment 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAIAccount
  name: 'gpt-4.1-mini'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'gpt-4.1-mini'
      version: '2025-04-14'
    }
  }
  sku: {
    name: 'Standard'
    capacity: 30 // 30,000 TPM for this text-model deployment type
  }
}
```

ਕਾਲਰ ਕੋਲ ਇੱਕ ਜੁੜੀ ਹੋਈ ਪ੍ਰਬੰਧਿਤ ਪਛਾਣ ਅਤੇ ਇਹ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ: `Cognitive Services OpenAI User` ਖਾਤੇ ਦੇ ਦਾਇਰੇ ਵਿੱਚ; ਕੁੰਜੀਆਂ ਅਸਮਰੱਥ ਕਰਨ ਨਾਲ ਪਹੁੰਚ ਨਹੀਂ ਮਿਲਦੀ। ਡਿਪਲੌਇ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਖੇਤਰ/ਮਾਡਲ/SKU ਦੀ ਉਪਲਬਧਤਾ ਅਤੇ ਕੋਟੇ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ।

### ਪੈਟਰਨ 2: AI Search + RAG ਏਕੀਕਰਨ

**ਵਰਤੋਂ ਦਾ ਮਾਮਲਾ**: ਰੀਟਰੀਵਲ-ਔਗਮੈਂਟਡ ਜਨਰੇਸ਼ਨ (RAG) ਐਪਲੀਕੇਸ਼ਨਾਂ ਡਿਪਲੌਇ ਕਰੋ

```bicep
// Azure AI Search
resource searchService 'Microsoft.Search/searchServices@2023-11-01' = {
  name: searchServiceName
  location: location
  sku: {
    name: 'basic'
  }
  properties: {
    replicaCount: 1
    partitionCount: 1
    hostingMode: 'default'
  }
}

```

ਇਸ ਏਕੀਕਰਨ ਲਈ ਕੋਈ `Microsoft.Search/searchServices/dataConnections` ARM ਸਰੋਤ ਨਹੀਂ ਹੈ। ਸਮਰਥਿਤ Search ਡਾਟਾ-ਪਲੇਨ APIs ਰਾਹੀਂ Search ਇੰਡੈਕਸ, ਡਾਟਾ ਸਰੋਤ, ਇੰਡੈਕਸਰ/ਸਕਿਲਸੈੱਟ ਜਾਂ ਵੈਕਟਰਾਈਜ਼ਰ ਕੌਂਫਿਗਰ ਕਰੋ। ਜੇ Search ਕਿਸੇ ਐਮਬੈਡਿੰਗ ਮਾਡਲ ਨੂੰ ਕਾਲ ਕਰਦਾ ਹੈ, ਤਾਂ ਉਸ ਦੀ ਪ੍ਰਬੰਧਿਤ ਪਛਾਣ ਸਮਰੱਥ ਕਰੋ, ਸੰਬੰਧਿਤ ਮਾਡਲ ਭੂਮਿਕਾ ਦਿਓ ਅਤੇ ਉਸ ਦਾ ਐਮਬੈਡਿੰਗ ਸਕਿੱਲ/ਵੈਕਟਰਾਈਜ਼ਰ ਕੌਂਫਿਗਰ ਕਰੋ। ਦੇਖੋ [ਏਕੀਕ੍ਰਿਤ ਵੈਕਟਰਾਈਜ਼ੇਸ਼ਨ](https://learn.microsoft.com/azure/search/vector-search-integrated-vectorization).

### ਪੈਟਰਨ 3: Document Intelligence ਏਕੀਕਰਨ

**ਵਰਤੋਂ ਦਾ ਮਾਮਲਾ**: ਦਸਤਾਵੇਜ਼ ਪ੍ਰੋਸੈਸਿੰਗ ਅਤੇ ਵਿਸ਼ਲੇਸ਼ਣ ਵਰਕਫਲੋ

```bicep
// Document Intelligence service
resource documentIntelligence 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: documentIntelligenceName
  location: location
  kind: 'FormRecognizer'
  sku: {
    name: 'S0'
  }
  properties: {
    customSubDomainName: documentIntelligenceName
  }
}

// Storage for document processing
resource storageAccount 'Microsoft.Storage/storageAccounts@2023-01-01' = {
  name: storageAccountName
  location: location
  sku: {
    name: 'Standard_LRS'
  }
  kind: 'StorageV2'
  properties: {
    accessTier: 'Hot'
    allowBlobPublicAccess: false
  }
}
```

## 🔧 ਸੰਰਚਨਾ ਪੈਟਰਨ

### ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਸੈੱਟਅੱਪ

ਦਸਤਾਵੇਜ਼ੀ AZD ਸੈਟਿੰਗਾਂ ਤੋਂ ਇਲਾਵਾ, ਜਿਵੇਂ ਕਿ `AZURE_LOCATION`, ਇਹ **ਕਸਟਮ-ਟੈਂਪਲੇਟ ਇਨਪੁੱਟ ਨਾਮ ਹਨ**. ਇਨ੍ਹਾਂ ਦਾ ਕੋਈ ਅਸਰ ਨਹੀਂ ਹੁੰਦਾ ਜਦੋਂ ਤੱਕ ਟੈਂਪਲੇਟ/ਐਪਲੀਕੇਸ਼ਨ ਇਨ੍ਹਾਂ ਨੂੰ ਪੈਰਾਮੀਟਰ ਅਤੇ ਹੋਸਟ-ਵਾਤਾਵਰਣ ਮੈਪਿੰਗਾਂ ਰਾਹੀਂ ਨਹੀਂ ਵਰਤਦਾ। ਇਸ ਲਈ `azure-search-openai-demo`, ਇਸ ਦੇ ਅਸਲ ਨਾਮ ਵਰਤੋ, ਜਿਵੇਂ `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY` ਅਤੇ `AZURE_SEARCH_SERVICE_SKU` । ਮਾਡਲ ਸਮਰੱਥਾ ਖਾਤਾ SKU ਨਹੀਂ ਹੈ।

**ਪ੍ਰੋਡਕਸ਼ਨ ਸੰਰਚਨਾ:**
```bash
# Core AI services
azd env set AZURE_OPENAI_ENDPOINT "https://your-openai.openai.azure.com/"
azd env set AZURE_SEARCH_ENDPOINT "https://your-search.search.windows.net"
azd env set AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT "https://your-formrec.cognitiveservices.azure.com/"

# Model configurations
azd env set AZURE_OPENAI_MODEL "gpt-4.1-mini"
azd env set AZURE_OPENAI_EMBEDDING_MODEL "text-embedding-3-large"

# Performance settings
azd env set AZURE_OPENAI_CAPACITY 30
azd env set AZURE_SEARCH_SKU "standard"
```

**ਵਿਕਾਸ ਸੰਰਚਨਾ:**
```bash
# Cost-optimized settings for development
azd env set AZURE_OPENAI_CAPACITY 10
azd env set AZURE_SEARCH_SKU "basic"
azd env set AZURE_DOCUMENT_INTELLIGENCE_SKU "F0"  # Free tier
```

### Key Vault ਨਾਲ ਸੁਰੱਖਿਅਤ ਸੰਰਚਨਾ

ਸਥਾਨਕ ਕੁੰਜੀ ਪ੍ਰਮਾਣੀਕਰਨ ਅਸਮਰੱਥ ਕਰਕੇ Entra ID ਨੂੰ ਤਰਜੀਹ ਦਿਓ। ਹੇਠਾਂ ਦਿੱਤਾ ਸਿਰਫ਼ ਇੱਕ **ਪੁਰਾਣਾ ਕੁੰਜੀ-ਪ੍ਰਮਾਣੀਕਰਨ ਵਿਕਲਪ ਹੈ** ਉਨ੍ਹਾਂ ਐਪਲੀਕੇਸ਼ਨਾਂ ਲਈ ਜਿਨ੍ਹਾਂ ਨੂੰ ਕੁੰਜੀਆਂ ਚਾਹੀਦੀਆਂ ਹਨ: ਇਸ ਲਈ ਕੁੰਜੀ ਪ੍ਰਮਾਣੀਕਰਨ ਸਮਰੱਥ ਖਾਤਾ, ਹੋਸਟ ਨਾਲ ਜੁੜੀ ਐਪਲੀਕੇਸ਼ਨ ਪਛਾਣ ਅਤੇ ਕਾਰਜਸ਼ੀਲ Key Vault ਪਹੁੰਚ/ਨੈੱਟਵਰਕਿੰਗ ਲੋੜੀਂਦੇ ਹਨ। ਕੁੰਜੀ ਪ੍ਰਾਪਤੀ ਨੂੰ ਇਸ ਨਾਲ ਨਾ ਜੋੜੋ: `disableLocalAuth: true` ਅਤੇ ਕੁੰਜੀ-ਅਧਾਰਿਤ ਕਾਲਾਂ ਦੇ ਕੰਮ ਕਰਨ ਦੀ ਉਮੀਦ ਨਾ ਕਰੋ।

```bicep
// Key Vault for secrets
resource keyVault 'Microsoft.KeyVault/vaults@2023-02-01' = {
  name: keyVaultName
  location: location
  properties: {
    tenantId: tenant().tenantId
    enableRbacAuthorization: false // This fragment deliberately uses access policies
    sku: {
      family: 'A'
      name: 'standard'
    }
    accessPolicies: [
      {
        tenantId: tenant().tenantId
        objectId: webAppIdentity.properties.principalId
        permissions: {
          secrets: ['get']
        }
      }
    ]
  }
}

// Store OpenAI key securely
resource openAIKeySecret 'Microsoft.KeyVault/vaults/secrets@2023-02-01' = {
  parent: keyVault
  name: 'openai-api-key'
  properties: {
    value: openAIAccount.listKeys().key1
  }
}
```

## ਡਿਪਲੌਇਮੈਂਟ ਵਰਕਫਲੋ

### Foundry ਲਈ AZD ਐਕਸਟੈਂਸ਼ਨਾਂ

GA ਵਰਕਫਲੋ ਲਈ, ਇਹ ਇੰਸਟਾਲ ਕਰੋ: `microsoft.foundry` ਬੰਡਲ, ਹਰ ਮੁੱਖ ਐਕਸਟੈਂਸ਼ਨ ਨੂੰ ਵੱਖਰੇ ਤੌਰ ’ਤੇ ਜੋੜਨ ਦੀ ਬਜਾਏ:

```bash
# Check the core CLI, then sign in and install the GA bundle
azd version
azd auth login
azd ext install microsoft.foundry

# Verify installation and update the bundle when needed
azd ext list --installed
azd ext upgrade microsoft.foundry
```

ਬੰਡਲ agents, connections, inspector, projects, routines, skills ਅਤੇ toolboxes ਇੰਸਟਾਲ ਕਰਦਾ ਹੈ। ਇਹ ਕੋਈ `microsoft.foundry` ਕਮਾਂਡ ਸਮੂਹ ਨਹੀਂ ਜੋੜਦਾ। Evaluations, datasets, fine-tuning ਅਤੇ custom models ਲੋੜ ਪੈਣ ’ਤੇ ਵੱਖਰੇ ਇੰਸਟਾਲ ਕੀਤੇ ਜਾਂਦੇ ਹਨ। ਦੇਖੋ [ਐਕਸਟੈਂਸ਼ਨ ਪੈਕੇਜਿੰਗ ਹਵਾਲਾ](https://learn.microsoft.com/azure/foundry/agents/how-to/install-cli-foundry-extensions).

### ਹੋਸਟ ਕੀਤੇ ਏਜੰਟ ਦਾ ਵਾਕਥਰੂ (GA)

ਇੱਕ **ਹੋਸਟ ਕੀਤਾ ਏਜੰਟ** ਤੁਹਾਡਾ ਏਜੰਟ ਕੋਡ Foundry-ਪ੍ਰਬੰਧਿਤ ਕੰਪਿਊਟ ’ਤੇ ਚਲਾਉਂਦਾ ਹੈ। ਇਹ ਅਭਿਆਸ ਅੱਪਸਟ੍ਰੀਮ ਬੁਨਿਆਦੀ Python Agent Framework Responses API ਨਮੂਨਾ ਵਰਤਦਾ ਹੈ, ਨਾ ਕਿ ਹੋਰ ਪਾਠਾਂ ਦੇ ਕਲਾਸਿਕ Agent Service SDK ਅੰਸ਼।

#### 1. ਤਿਆਰੀ ਅਤੇ ਸ਼ੁਰੂਆਤ ਕਰੋ

ਇਸ ਕੋਰਸ ਦੇ ਚੈੱਕਆਉਟ ਤੋਂ ਬਾਹਰ ਇੱਕ ਖਾਲੀ ਡਾਇਰੈਕਟਰੀ ਵਰਤੋ। Python 3.13 ਜਾਂ ਇਸ ਤੋਂ ਬਾਅਦ ਦਾ ਸੰਸਕਰਣ ਅਤੇ ਮੌਜੂਦਾ [uv ਰਿਲੀਜ਼](https://docs.astral.sh/uv/getting-started/installation/)ਇੰਸਟਾਲ ਕਰੋ। ਸਟੈਂਡਅਲੋਨ uv ਇੰਸਟਾਲੇਸ਼ਨਾਂ ਇਹ ਵਰਤ ਸਕਦੀਆਂ ਹਨ: `uv self update`। ਪ੍ਰੋਵਿਜ਼ਨਿੰਗ ਤੋਂ ਪਹਿਲਾਂ ਆਪਣੀ ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਅਤੇ ਖੇਤਰ ਵਿੱਚ [ਹੋਸਟ ਕੀਤੇ ਏਜੰਟ ਦੀਆਂ ਇਜਾਜ਼ਤਾਂ](https://learn.microsoft.com/azure/foundry/agents/concepts/hosted-agent-permissions), ਮਾਡਲ ਦੀ ਉਪਲਬਧਤਾ ਅਤੇ ਕੋਟਾ ਜਾਂਚੋ। Azure ਸਰੋਤਾਂ ਅਤੇ ਸਥਾਨਕ ਮਾਡਲ ਕਾਲਾਂ ਲਈ ਖਰਚੇ ਲੱਗਦੇ ਹਨ।

ਪੂਰਾ ਕਰੋ `azd auth login` ਅਤੇ ਉੱਪਰ ਦਿੱਤੀ ਬੰਡਲ ਇੰਸਟਾਲੇਸ਼ਨ ਪੂਰੀ ਕਰੋ। ਸਥਾਨਕ ਨਮੂਨਾ ਕੋਡ ਇਹ ਵਰਤਦਾ ਹੈ: `DefaultAzureCredential`; ਜੇ Azure CLI ਕ੍ਰੈਡੈਂਸ਼ਲ ਵਰਤ ਰਹੇ ਹੋ, ਤਾਂ ਇਸ ਨਾਲ ਸਾਈਨ ਇਨ ਕਰੋ: `az login` ਉਸੇ ਖਾਤੇ ਅਤੇ ਟੈਨੈਂਟ ਨਾਲ ਜੋ AZD ਲਈ ਵਰਤਿਆ ਹੈ। ਸਿਰਫ਼ AZD ਵਿੱਚ ਸਾਈਨ ਇਨ ਕਰਨਾ Azure CLI ਵਿੱਚ ਸਾਈਨ ਇਨ ਕਰਨਾ ਨਹੀਂ ਹੈ।

Bash ਜਾਂ PowerShell ਵਿੱਚ ਇਹ ਇੱਕ-ਲਾਈਨ ਕਮਾਂਡ ਚਲਾਓ:

```text
azd ai agent init --template https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml --deploy-mode code --src .
```

ਨਵਾਂ ਜਾਂ ਮੌਜੂਦਾ Foundry ਪ੍ਰੋਜੈਕਟ ਅਤੇ ਮਨਚਾਹੀ ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਅਤੇ ਖੇਤਰ ਚੁਣੋ। ਮਾਡਲ ਡਿਪਲੌਇਮੈਂਟ ਮੁੜ ਵਰਤਣ ਲਈ, ਇਹ ਜੋੜੋ: `--model-deployment <existing-deployment-name>` ਸ਼ੁਰੂਆਤੀਕਰਨ ਕਮਾਂਡ ਵਿੱਚ **ਇਸ ਨੂੰ ਚਲਾਉਣ ਤੋਂ ਪਹਿਲਾਂ**, ਅਤੇ ਮੌਜੂਦਾ ਪ੍ਰੋਜੈਕਟ ਚੁਣੋ। ਬਾਕੀ ਕਮਾਂਡਾਂ ਲਈ ਉਸ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ ਰਹੋ ਜਿਸ ਵਿੱਚ ਬਣੀ ਹੋਈ ਫਾਈਲ ਹੈ: `azure.yaml` ।

#### 2. ਡਿਪਲੌਇਮੈਂਟ ਪਰਿਭਾਸ਼ਾ ਦੀ ਸਮੀਖਿਆ ਕਰੋ

ਖੋਲ੍ਹੋ `azure.yaml` ਅਤੇ ਇਹ ਸੈਟਿੰਗਾਂ ਇਸ ਵਿੱਚ ਲੱਭੋ: [ਅੱਪਸਟ੍ਰੀਮ ਨਮੂਨਾ](https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml):

| ਸੈਟਿੰਗ | ਕੀ ਜਾਂਚਣਾ ਹੈ |
|---------|---------------|
| `host: azure.ai.project` ਅਤੇ `deployments` | ਮਨਚਾਹਾ Foundry ਪ੍ਰੋਜੈਕਟ ਅਤੇ ਮਾਡਲ ਦਾ ਨਾਮ, ਸੰਸਕਰਣ, ਡਿਪਲੌਇਮੈਂਟ SKU ਅਤੇ ਸਮਰੱਥਾ |
| `host: azure.ai.agent` ਅਤੇ `project` | ਹੋਸਟ ਕੀਤਾ ਏਜੰਟ ਅਤੇ ਇਸ ਦੇ ਸਰੋਤ ਵਾਲੀ ਡਾਇਰੈਕਟਰੀ |
| `codeConfiguration` | Python ਰਨਟਾਈਮ ਅਤੇ ਐਂਟਰੀ ਪੁਆਇੰਟ; ਸਮੀਖਿਆ ਕੀਤਾ ਨਮੂਨਾ ਇਹ ਵਰਤਦਾ ਹੈ: `python_3_13` ਅਤੇ `main.py` |
| `uses` | Foundry ਪ੍ਰੋਜੈਕਟ ਸੇਵਾ ’ਤੇ ਨਿਰਭਰਤਾ |
| `container.resources` | CPU ਅਤੇ ਮੈਮੋਰੀ ਦੀ ਵੰਡ, ਭਾਵੇਂ ਕੋਡ ਰਿਮੋਟ ਤੌਰ ’ਤੇ ਬਣਦਾ ਹੈ |
| `env` | ਮਾਡਲ ਡਿਪਲੌਇਮੈਂਟ ਮੈਪਿੰਗ ਅਤੇ `PYTHONNOUSERSITE: "1"` ਯੂਜ਼ਰ-ਸਾਈਟ ਪੈਕੇਜ ਲੋਡਿੰਗ ਅਸਮਰੱਥ ਕਰਨ ਲਈ |
| `infra.provider` | `microsoft.foundry`, ਜੋ ਲੋੜੀਂਦਾ ਬੁਨਿਆਦੀ ਢਾਂਚਾ ਤਿਆਰ ਕਰਦਾ ਹੈ |

ਸਮੀਖਿਆ ਕੀਤੀ ਫਾਈਲ `azure.yaml` ਅਤੇ ਏਜੰਟ ਕੋਡ ਇਕੱਠੇ ਕਮਿਟ ਕਰੋ। ਸ਼ੁਰੂ ਕਰਨ ਲਈ ਹੱਥ ਨਾਲ ਲਿਖਿਆ ਬੁਨਿਆਦੀ ਢਾਂਚਾ ਲੋੜੀਂਦਾ ਨਹੀਂ; ਜਦੋਂ ਸੋਧਣ ਯੋਗ ਪ੍ਰੋਵਿਜ਼ਨਿੰਗ ਫਾਈਲਾਂ ਚਾਹੀਦੀਆਂ ਹੋਣ, ਤਾਂ ਇਸ ਦੀ ਪਾਲਣਾ ਕਰੋ: [ਬੁਨਿਆਦੀ ਢਾਂਚਾ ਬਾਹਰ ਕੱਢਣਾ](https://learn.microsoft.com/azure/foundry/agents/concepts/cli-infrastructure) Bicep ਜਾਂ Terraform ਲਈ ਅਤੇ ਇਸ ਦੀ ਵਰਤੋਂ ਜਾਰੀ ਰੱਖੋ: `azd provision`। ਕ੍ਰੈਡੈਂਸ਼ਲ ਜਾਂ `.azure/` ਵਾਤਾਵਰਣ ਦੀ ਸਥਿਤੀ ਕਮਿਟ ਨਾ ਕਰੋ।

#### 3. ਪ੍ਰੋਵਿਜ਼ਨ ਕਰੋ ਅਤੇ ਸਥਾਨਕ ਤੌਰ ’ਤੇ ਟੈਸਟ ਕਰੋ

```bash
azd provision
azd ai agent run
```

ਪ੍ਰੋਵਿਜ਼ਨਿੰਗ ਗੁੰਮ ਮਾਡਲ ਡਿਪਲੌਇਮੈਂਟਾਂ ਬਣਾ ਸਕਦੀ ਹੈ **ਮੁੜ ਵਰਤੇ ਪ੍ਰੋਜੈਕਟ ਵਿੱਚ ਵੀ**. ਮਾਡਲ ਪ੍ਰੌਂਪਟਾਂ ਦੀ ਸਮੀਖਿਆ ਕਰੋ ਅਤੇ ਉਪਲਬਧ ਔਨਲਾਈਨ ਡਿਪਲੌਇਮੈਂਟ ਕਿਸਮ ਜਿਵੇਂ Global Standard ਜਾਂ Data Zone Standard ਚੁਣੋ; ਕੋਟਾ ਅਤੇ ਖੇਤਰੀ ਸਹਾਇਤਾ ਵੱਖ-ਵੱਖ ਹੁੰਦੀ ਹੈ।

ਸਥਾਨਕ ਰਨ ਨਿਰਭਰਤਾਵਾਂ ਤਿਆਰ ਕਰਦਾ ਹੈ ਅਤੇ ਖੋਲ੍ਹਦਾ ਹੈ **Agent Inspector**, ਜਿੱਥੇ ਤੁਸੀਂ ਬੇਨਤੀਆਂ, ਜਵਾਬਾਂ ਅਤੇ ਟੂਲ/ਮਾਡਲ ਗਤੀਵਿਧੀ ਦੀ ਜਾਂਚ ਕਰ ਸਕਦੇ ਹੋ। ਇਸ ਨੂੰ ਚੱਲਦਾ ਰੱਖੋ ਅਤੇ ਉਸੇ ਪ੍ਰੋਜੈਕਟ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ ਦੂਜਾ ਟਰਮੀਨਲ ਖੋਲ੍ਹੋ:

```bash
azd ai agent invoke --local "Explain one benefit of keeping agent deployment settings with application code."
```

**ਜਾਂਚ ਬਿੰਦੂ:** ਪੁਸ਼ਟੀ ਕਰੋ ਕਿ ਤੁਹਾਨੂੰ ਢੁਕਵਾਂ ਜਵਾਬ ਮਿਲਦਾ ਹੈ ਅਤੇ ਤੁਸੀਂ ਸੰਬੰਧਿਤ ਸਥਾਨਕ ਗਤੀਵਿਧੀ ਦੀ ਜਾਂਚ ਕਰ ਸਕਦੇ ਹੋ। ਸਥਾਨਕ ਐਗਜ਼ੀਕਿਊਸ਼ਨ ਵੀ ਤੁਹਾਡੀ Azure ਮਾਡਲ ਡਿਪਲੌਇਮੈਂਟ ਨੂੰ ਕਾਲ ਕਰਦਾ ਹੈ; ਇਹ ਆਫਲਾਈਨ ਜਾਂ ਮੁਫ਼ਤ ਟੈਸਟ ਨਹੀਂ ਹੈ। ਸਿੰਥੈਟਿਕ ਪ੍ਰੌਂਪਟ ਵਰਤੋ ਅਤੇ ਇੰਸਪੈਕਟਰ ਆਉਟਪੁੱਟ ਵਿੱਚ ਸੀਕ੍ਰੇਟ ਜਾਂ ਸੰਵੇਦਨਸ਼ੀਲ ਡਾਟਾ ਉਜਾਗਰ ਕਰਨ ਤੋਂ ਬਚੋ।

#### 4. ਡਿਪਲੌਇ ਕਰੋ ਅਤੇ ਤੁਲਨਾ ਕਰੋ

ਮੁਕੰਮਲ ਹੋਣ ’ਤੇ Ctrl+C ਨਾਲ ਸਥਾਨਕ ਰਨ ਰੋਕੋ। ਰਿਮੋਟ ਇਨਵੋਕੇਸ਼ਨ ਤੋਂ ਪਹਿਲਾਂ ਪ੍ਰੋਜੈਕਟ ਦੀ ਇਹ ਸੈਟਿੰਗ ਕੌਂਫਿਗਰ ਕਰੋ ਜਾਂ ਜਾਂਚੋ: [Application Insights ਕਨੈਕਸ਼ਨ ਅਤੇ ਟ੍ਰੇਸ ਪੜ੍ਹਨ ਦੀ ਪਹੁੰਚ](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources#connect-application-insights-for-agent-tracing).

```bash
azd deploy
azd ai agent invoke "Explain one benefit of keeping agent deployment settings with application code."
```

ਕੋਡ ਡਿਪਲੌਇਮੈਂਟ ਮੋਡ ਵਿੱਚ, AZD ਰਿਮੋਟ Foundry ਬਿਲਡ ਲਈ ਸਰੋਤ ਅੱਪਲੋਡ ਕਰਦਾ ਹੈ; ਇਸ ਤਰੀਕੇ ਲਈ ਸਥਾਨਕ ਕੰਟੇਨਰ ਬਿਲਡ ਦੀ ਲੋੜ ਨਹੀਂ। ਡਿਪਲੌਇਮੈਂਟ ਆਉਟਪੁੱਟ ਪਲੇਗ੍ਰਾਊਂਡ ਅਤੇ ਐਂਡਪੁਆਇੰਟ ਲਿੰਕ ਦਿੰਦੀ ਹੈ। ਡਿਪਲੌਇ ਕੀਤੇ ਏਜੰਟ ਦੇ ਜਵਾਬ ਅਤੇ ਉਸ ਦੇ ਕਲਾਊਡ ਟ੍ਰੇਸ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ; ਸਿਰਫ਼ ਸਥਾਨਕ ਇੰਸਪੈਕਟਰ ਇਵੈਂਟ ਇਹ ਸਾਬਤ ਨਹੀਂ ਕਰਦੇ ਕਿ ਕਲਾਊਡ ਟ੍ਰੇਸਿੰਗ ਕੰਮ ਕਰਦੀ ਹੈ।

ਬਾਅਦ ਦੀਆਂ ਤਬਦੀਲੀਆਂ ਲਈ, ਸਮਰਥਿਤ ਹੋਸਟ ਕੀਤੇ ਏਜੰਟ ਦੀ ਸੰਰਚਨਾ ਇਸ ਨਾਲ ਸਮੀਖਿਆ ਕਰੋ: `azd deploy --preview`। ਲੌਗ ਇਸ ਨਾਲ ਸਟ੍ਰੀਮ ਕਰੋ: `azd ai agent monitor --follow`, ਜਾਂ ਸੈੱਟਅੱਪ ਅਤੇ ਪਹੁੰਚ ਸਮੱਸਿਆਵਾਂ ਦੀ ਜਾਂਚ ਇਸ ਨਾਲ ਕਰੋ: `azd ai agent doctor`। ਡਿਪਲੌਇਮੈਂਟ ਪ੍ਰੀਵਿਊ ਬੁਨਿਆਦੀ ਢਾਂਚੇ ਜਾਂ ਸੁਰੱਖਿਆ ਦੀ ਪੂਰੀ ਸਮੀਖਿਆ ਨਹੀਂ ਹੈ।

#### 5. ਦੁਹਰਾਈ ਜਾ ਸਕਣ ਵਾਲੀ ਗੁਣਵੱਤਾ ਜਾਂਚ ਜੋੜੋ

ਸੁਤੰਤਰ ਤੌਰ ’ਤੇ ਜਾਰੀ evaluations ਐਕਸਟੈਂਸ਼ਨ ਇੰਸਟਾਲ ਕਰੋ, ਫਿਰ ਡਰਾਫਟ ਟੈਸਟ ਐਸੈੱਟ ਬਣਾਓ:

```bash
azd ext install azure.ai.evaluations
azd ai eval generate
```

ਏਜੰਟ ਦੇ ਮਨਚਾਹੇ ਵਿਹਾਰ ਦਾ ਵਰਣਨ ਕਰੋ ਅਤੇ ਚੁਣੋ **Dataset and evaluator**, ਫਿਰ **Turn**. ਮੁਲਾਂਕਣ ਕੌਂਫਿਗਰ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਬਣਾਏ ਗਏ ਕੇਸਾਂ ਅਤੇ ਗ੍ਰੇਡਿੰਗ ਰੂਬਰਿਕ ਦੀ ਸਮੀਖਿਆ ਅਤੇ ਸੋਧ ਕਰੋ, ਜਿਸ ਵਿੱਚ ਅਸਮਰਥਿਤ ਸਵਾਲ ਵਾਲਾ ਕੇਸ ਵੀ ਸ਼ਾਮਲ ਹੋਵੇ:

```bash
azd ai eval init --name quality
```

ਸਮੀਖਿਆ ਕੀਤਾ ਡਾਟਾਸੈੱਟ ਅਤੇ ਰੂਬਰਿਕ ਚੁਣੋ ਅਤੇ ਜੱਜ ਮਾਡਲ ਡਿਪਲੌਇਮੈਂਟ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ। ਜਾਂਚੋ `evals/azure.eval.yaml` ਅਤੇ ਇਸ ਦਾ ਮੁਲਾਂਕਣ-ਸੇਵਾ ਹਵਾਲਾ ਇਸ ਵਿੱਚ: `azure.yaml`, ਫਿਰ ਐਸੈੱਟ ਰਜਿਸਟਰ ਕਰੋ ਅਤੇ ਚਲਾਓ:

```bash
azd up
azd ai eval run start --eval quality
```

ਸਕੋਰਾਂ ਅਤੇ ਅਸਫਲ ਜਾਂ ਗਲਤੀ ਵਾਲੇ ਕੇਸਾਂ ਦੀ ਜਾਂਚ ਕਰੋ; ਪੂਰਾ ਹੋਇਆ ਮੁਲਾਂਕਣ ਆਪਣੇ ਆਪ ਗੁਣਵੱਤਾ ਪਾਸ ਨਹੀਂ ਹੁੰਦਾ। ਜਨਰੇਸ਼ਨ ਅਤੇ ਸਕੋਰਿੰਗ ਲਈ ਵੀ ਮਾਡਲ ਖਰਚੇ ਲੱਗਦੇ ਹਨ। ਗੈਰ-ਗੁਪਤ ਸੰਰਚਨਾ, ਡਾਟਾਸੈੱਟ ਅਤੇ ਰੂਬਰਿਕ ਕਮਿਟ ਕਰੋ ਤਾਂ ਜੋ ਟੀਮ ਮੈਂਬਰ ਤਬਦੀਲੀਆਂ ਦੀ ਤੁਲਨਾ ਕਰ ਸਕਣ। `azd ai agent optimize` ਇੱਕ ਅਨੁਕੂਲ ਮੁਲਾਂਕਣ ਨੂੰ ਬੇਸਲਾਈਨ ਵਜੋਂ ਮੁੜ ਵਰਤ ਸਕਦਾ ਹੈ, ਪਰ ਕਿਸੇ ਉਮੀਦਵਾਰ ਨੂੰ ਸਪੱਸ਼ਟ ਤੌਰ ’ਤੇ ਡਿਪਲੌਇ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਉਸ ਦੀ ਸਮੀਖਿਆ ਕਰੋ। ਦੇਖੋ [ਗੁਣਵੱਤਾ ਗੇਟ ਅਤੇ ਮਾਈਗ੍ਰੇਸ਼ਨ](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) ਪੁਰਾਣੇ ਪ੍ਰੋਜੈਕਟਾਂ ਅਤੇ CI ਲਈ।

#### 6. CI ਵਿੱਚ ਵਰਕਫਲੋ ਮੁੜ ਵਰਤੋ/CD

ਸਫਲ `azd up`ਤੋਂ ਬਾਅਦ, ਚਲਾਓ `azd pipeline config` ਅਤੇ ਬਣੇ GitHub Actions ਜਾਂ Azure DevOps ਵਰਕਫਲੋ ਦੀ ਸਮੀਖਿਆ ਕਰੋ। ਇੰਸਟਾਲ ਕਰੋ `microsoft.foundry` ਰਨਰ ’ਤੇ, ਨਾਲ ਹੀ `azure.ai.evaluations` ਜੇ ਮੁਲਾਂਕਣ ਚਲਾ ਰਹੇ ਹੋ। ਬਣੀਆਂ ਚੈੱਕਆਉਟ, ਸਾਈਨ-ਇਨ ਅਤੇ ਵਾਤਾਵਰਣ ਸੈਟਿੰਗਾਂ ਬਰਕਰਾਰ ਰੱਖੋ; ਸਿਰਫ਼ ਇੰਸਟਾਲੇਸ਼ਨ ਪਾਈਪਲਾਈਨ ਨੂੰ ਪ੍ਰਮਾਣਿਤ ਨਹੀਂ ਕਰਦੀ।

ਹਰ ਪੜਾਅ ਲਈ ਵੱਖਰਾ AZD ਵਾਤਾਵਰਣ ਵਰਤੋ, ਪਾਈਪਲਾਈਨ ਪਛਾਣ ਨੂੰ ਲੋੜੀਂਦੀਆਂ ਸਰੋਤ ਅਤੇ Foundry ਇਜਾਜ਼ਤਾਂ ਦਿਓ, ਅਤੇ ਕ੍ਰੈਡੈਂਸ਼ਲ ਪਾਈਪਲਾਈਨ ਸੀਕ੍ਰੇਟਾਂ ਵਿੱਚ ਰੱਖੋ ਜਾਂ ਫੈਡਰੇਟਿਡ ਪਛਾਣ ਵਰਤੋ। ਮੁਲਾਂਕਣ ਐਸੈੱਟ ਕਮਿਟ ਕਰੋ ਅਤੇ ਪੁਸ਼ਟੀ ਕਰੋ ਕਿ ਪਛਾਣ ਹਵਾਲਾ ਦਿੱਤੇ ਡਾਟਾਸੈੱਟਾਂ/ਇਵੈਲੂਏਟਰਾਂ ਤੱਕ ਪਹੁੰਚ ਕਰ ਸਕਦੀ ਹੈ। ਦੇਖੋ [ਕੋਰਸ ਦੀ ਪਾਈਪਲਾਈਨ ਉਦਾਹਰਨ](../chapter-08-production/production-ai-practices.md#cicd-pipeline-configuration) ਅਤੇ [Foundry CI/CD ਗਾਈਡ](https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli).

#### 7. ਧਿਆਨ ਨਾਲ ਸਫਾਈ ਕਰੋ

ਇਸ ਵਾਤਾਵਰਣ ਵੱਲੋਂ **ਬਣਾਏ ਨਵੇਂ ਪ੍ਰੋਜੈਕਟ ਲਈ**, ਪੁਸ਼ਟੀ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਇਸ ਵੱਲੋਂ ਸੂਚੀਬੱਧ ਸਰੋਤਾਂ ਦੀ ਸਮੀਖਿਆ ਕਰੋ: `azd down` ਇਹ ਸਰੋਤ ਸਮੂਹ ਅਤੇ ਉਸ ਵਿਚਲੀ ਹਰ ਚੀਜ਼ ਮਿਟਾ ਦਿੰਦਾ ਹੈ।

ਕਿਸੇ **ਮੁੜ ਵਰਤੇ ਪ੍ਰੋਜੈਕਟ ਲਈ**, `azd down` ਪ੍ਰੋਜੈਕਟ, ਹੋਸਟ ਕੀਤੇ ਏਜੰਟ ਅਤੇ ਹੋਰ ਸਰੋਤਾਂ ਨੂੰ ਥਾਂ ’ਤੇ ਛੱਡਦਾ ਹੈ। ਸਿਰਫ਼ ਆਪਣੇ ਅਣਚਾਹੇ ਸਰੋਤ ਇਸ ਦੀ ਮਦਦ ਨਾਲ ਹਟਾਓ: [ਤਤਕਾਲ ਸ਼ੁਰੂਆਤੀ ਸਫਾਈ ਮਾਰਗਦਰਸ਼ਨ](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources); ਇੱਕ ਅਭਿਆਸ ਦੀ ਸਫਾਈ ਲਈ ਸਾਂਝਾ ਸਰੋਤ ਸਮੂਹ ਨਾ ਮਿਟਾਓ।

**ਪੂਰਤੀ ਜਾਂਚ:** ਸਮਝਾਓ ਕਿ ਕਿਹੜੀਆਂ ਸੈਟਿੰਗਾਂ ਸਥਾਨਕ ਅਤੇ ਕਲਾਊਡ ਵਿਹਾਰ ਨੂੰ ਨਿਯੰਤਰਿਤ ਕਰਦੀਆਂ ਹਨ, ਸਥਾਨਕ ਅਤੇ ਡਿਪਲੌਇ ਕੀਤੇ ਜਵਾਬ ਦਿਖਾਓ, ਮੁਲਾਂਕਣ ਨਤੀਜੇ ਦੀ ਸਮੀਖਿਆ ਕਰੋ ਅਤੇ ਪਛਾਣੋ ਕਿ ਸਫਾਈ ਤੋਂ ਬਾਅਦ ਕਿਹੜੇ ਸਰੋਤ ਬਾਕੀ ਰਹਿੰਦੇ ਹਨ।

### ਵਿਕਲਪਿਕ: Microsoft Foundry Skill ਨਾਲ ਢਾਂਚਾ ਤਿਆਰ ਕਰੋ

ਇੰਸਟਾਲ ਕਰੋ [Microsoft Foundry Skill](https://learn.microsoft.com/azure/foundry/how-to/develop/use-microsoft-foundry-skill) ਆਪਣੇ ਕੋਡਿੰਗ ਏਜੰਟ ਹੋਸਟ ਲਈ, ਫਿਰ ਇੱਕ ਵੱਖਰਾ ਖਾਲੀ ਫੋਲਡਰ ਖੋਲ੍ਹੋ। ਇਸ ਨੂੰ ਕੋਡ ਡਿਪਲੌਇਮੈਂਟ ਮੋਡ ਵਿੱਚ ਬੁਨਿਆਦੀ Python Agent Framework Responses API ਨਮੂਨੇ ਦਾ ਢਾਂਚਾ ਬਣਾਉਣ, ਬਣੀ ਹੋਈ ਫਾਈਲ ਸਮਝਾਉਣ ਲਈ ਕਹੋ: `azure.yaml`, ਅਤੇ ਸਬਸਕ੍ਰਿਪਸ਼ਨ, ਖੇਤਰ, ਪ੍ਰੋਜੈਕਟ ਅਤੇ ਮਾਡਲ ਡਿਪਲੌਇਮੈਂਟ ਦਾ ਪ੍ਰਸਤਾਵ ਦੇਣ ਲਈ ਕਹੋ। ਮਨਜ਼ੂਰੀ ਲਾਜ਼ਮੀ ਕਰੋ **Azure ਸਰੋਤ ਬਣਾਉਣ ਤੋਂ ਪਹਿਲਾਂ**, , ਸਥਾਨਕ ਟੈਸਟ ਦੀ ਬੇਨਤੀ ਕਰੋ ਅਤੇ ਡਿਪਲੌਇਮੈਂਟ ਤੋਂ ਪਹਿਲਾਂ ਰੁਕੋ। ਇਸ ਦੇ ਆਉਟਪੁੱਟ ਦੀ ਸਮੀਖਿਆ ਕਰੋ ਅਤੇ ਤਿਆਰ ਹੋਣ ’ਤੇ ਹੀ ਉੱਪਰ ਦਿੱਤੇ ਡਿਪਲੌਇਮੈਂਟ ਕਦਮਾਂ ਨਾਲ ਅੱਗੇ ਵਧੋ।

ਮੌਜੂਦਾ ਪ੍ਰੋਜੈਕਟਾਂ ਲਈ, `--template`/`-t` ਪੁਰਾਣੇ ਹੋ ਚੁੱਕੇ `--manifest`/`-m` ਲਿਖਣ-ਢੰਗ ਦੀ ਥਾਂ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ; ਫਲੈਗ ਬਦਲਣ ਨਾਲ ਪੁਰਾਣੇ ਮੈਨੀਫੈਸਟਾਂ ਜਾਂ ਨੇਸਟ ਕੀਤੀ ਏਜੰਟ ਕੌਂਫਿਗਰੇਸ਼ਨ ਦਾ ਮਾਈਗ੍ਰੇਸ਼ਨ ਨਹੀਂ ਹੁੰਦਾ। [AI CLI ਹਵਾਲਾ](../chapter-08-production/production-ai-practices.md#initializing-agent-projects-with-azd-ai-agent-init) ਵੇਖੋ।

### ਇੱਕੋ ਕਮਾਂਡ ਨਾਲ ਡਿਪਲੌਇਮੈਂਟ

```bash
# Deploy everything with one command
azd up

# Or deploy incrementally
azd provision  # Infrastructure only
azd deploy     # Application only

# For long-running AI app deployments in azd 1.23.11+
azd deploy --timeout 1800
```

### ਵਾਤਾਵਰਣ-ਵਿਸ਼ੇਸ਼ ਡਿਪਲੌਇਮੈਂਟ

```bash
# Development environment
azd env new development
azd env set AZURE_LOCATION eastus
azd env set ENVIRONMENT_TYPE dev
azd up

# Production environment
azd env new production
azd env set AZURE_LOCATION westus2
azd env set ENVIRONMENT_TYPE prod
azd env set AZURE_OPENAI_CAPACITY 100
azd up
```

## ਨਿਗਰਾਨੀ ਅਤੇ ਅਬਜ਼ਰਵੇਬਿਲਿਟੀ

### Application Insights ਇੰਟੀਗ੍ਰੇਸ਼ਨ

```bicep
// Application Insights for AI application monitoring
resource applicationInsights 'Microsoft.Insights/components@2020-02-02' = {
  name: applicationInsightsName
  location: location
  kind: 'web'
  properties: {
    Application_Type: 'web'
    WorkspaceResourceId: logAnalyticsWorkspace.id
  }
}

// Custom metrics for AI operations
```

ਇਹ ਇੱਕ Insights ਸਰੋਤ ਬਣਾਉਂਦਾ ਹੈ, ਟੈਲੀਮੈਟਰੀ ਇੰਸਟਰੂਮੈਂਟੇਸ਼ਨ ਨਹੀਂ। ਜਦੋਂ ਤੁਹਾਡੀ ਐਪ ਆਊਟਬਾਊਂਡ ਮਾਡਲ-ਕਾਲ ਸਪੈਨ ਭੇਜਣ ਲੱਗੇ, ਤਾਂ Application Insights Logs ਵਿੱਚ ਇਹ ਉਦਾਹਰਨਾਤਮਕ ਕਵੇਰੀ ਚਲਾਓ (ਫਿਲਟਰ ਨੂੰ ਆਪਣੇ ਅਸਲ ਸਪੈਨ ਨਾਵਾਂ ਅਨੁਸਾਰ ਢਾਲੋ):

```kusto
dependencies
| where target contains "openai"
| summarize RequestCount = count(), AvgDuration = avg(duration),
    SuccessRate = countif(success == true) * 100.0 / count()
  by bin(timestamp, 5m)
```

### ਲਾਗਤ ਦੀ ਨਿਗਰਾਨੀ

```bicep
// Supply the first day of the current UTC month, e.g. 2026-11-01T00:00:00Z.
param budgetStartDate string

// Budget alert for AI services
resource budget 'Microsoft.Consumption/budgets@2024-08-01' = {
  name: 'ai-services-budget'
  properties: {
    timePeriod: {
      startDate: budgetStartDate
    }
    timeGrain: 'Monthly'
    amount: 500
    category: 'Cost'
    notifications: {
      notification1: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 80
        contactEmails: [
          'admin@company.com'
        ]
      }
    }
  }
}
```

ਅਸਲ ਪ੍ਰਾਪਤਕਰਤਾ ਵਰਤੋ ਅਤੇ ਬਿਲਿੰਗ-ਸਕੋਪ ਅਨੁਮਤੀਆਂ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ। ਬਜਟ ਅਲਰਟ ਭੇਜਦਾ ਹੈ; ਇਹ ਖਰਚ ਦੀ ਹੱਦ ਨਹੀਂ ਹੈ।

## 🔐 ਸੁਰੱਖਿਆ ਲਈ ਸਭ ਤੋਂ ਵਧੀਆ ਅਭਿਆਸ

### Managed Identity ਕੌਂਫਿਗਰੇਸ਼ਨ

```bicep
// Managed identity for the web application
resource webAppIdentity 'Microsoft.ManagedIdentity/userAssignedIdentities@2023-01-31' = {
  name: '${appName}-identity'
  location: location
}

// Assign OpenAI User role
resource openAIRoleAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  scope: openAIAccount
  name: guid(openAIAccount.id, webAppIdentity.id, 'Cognitive Services OpenAI User')
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '5e0bd9bd-7b93-4f28-af87-19fc36ad61bd')
    principalId: webAppIdentity.properties.principalId
    principalType: 'ServicePrincipal'
  }
}
```

### ਨੈੱਟਵਰਕ ਸੁਰੱਖਿਆ

ਇਸ ਐਂਡਪੌਇੰਟ ਫ੍ਰੈਗਮੈਂਟ ਲਈ ਇੱਕ ਪ੍ਰਾਈਵੇਟ DNS ਜ਼ੋਨ/ਗਰੁੱਪ, VNet ਲਿੰਕ, ਐਪਲੀਕੇਸ਼ਨ VNet ਕਨੈਕਟਿਵਿਟੀ ਅਤੇ ਸਪਸ਼ਟ ਜਨਤਕ-ਪਹੁੰਚ ਨੀਤੀ ਵੀ ਲੋੜੀਂਦੀ ਹੈ। ਸਿਰਫ਼ ਪ੍ਰਾਈਵੇਟ ਐਂਡਪੌਇੰਟ ਬਣਾਉਣ ਨਾਲ ਜਨਤਕ ਪਹੁੰਚ ਬੰਦ ਨਹੀਂ ਹੁੰਦੀ।

```bicep
// Private endpoints for AI services
resource openAIPrivateEndpoint 'Microsoft.Network/privateEndpoints@2023-04-01' = {
  name: '${openAIAccountName}-pe'
  location: location
  properties: {
    subnet: {
      id: virtualNetwork.properties.subnets[0].id
    }
    privateLinkServiceConnections: [
      {
        name: 'openai-connection'
        properties: {
          privateLinkServiceId: openAIAccount.id
          groupIds: ['account']
        }
      }
    ]
  }
}
```

## ਕਾਰਗੁਜ਼ਾਰੀ ਅਨੁਕੂਲਨ

### ਕੈਸ਼ਿੰਗ ਰਣਨੀਤੀਆਂ

```yaml
# azure.yaml - Redis cache integration
services:
  api:
    project: ./api
    host: containerapp
    env:
      REDIS_CONNECTION_STRING: ${REDIS_CONNECTION_STRING}
      CACHE_TTL: "3600"
```

```bicep
// Existing Azure Cache for Redis example; use Azure Managed Redis for new designs.
resource redisCache 'Microsoft.Cache/redis@2023-04-01' = {
  name: redisCacheName
  location: location
  properties: {
    sku: {
      name: 'Basic'
      family: 'C'
      capacity: 1
    }
    enableNonSslPort: false
    minimumTlsVersion: '1.2'
  }
}
```

Azure Cache for Redis Basic/Standard/Premium [ਰਿਟਾਇਰਮੈਂਟ ਵੱਲ ਵਧ ਰਿਹਾ ਹੈ](https://learn.microsoft.com/azure/azure-cache-for-redis/retirement-faq); ਨਵੇਂ ਡਿਪਲੌਇਮੈਂਟਾਂ ਲਈ Azure Managed Redis ਵਰਤੋ ਅਤੇ ਇਸ ਦੀ ਮੌਜੂਦਾ ਟੈਂਪਲੇਟ/ਪ੍ਰਮਾਣੀਕਰਨ ਸੇਧ ਦੀ ਪਾਲਣਾ ਕਰੋ। ਕੈਸ਼ ਕੀਤੇ AI ਜਵਾਬਾਂ ਦਾ ਸਕੋਪ ਅਧਿਕਾਰ, ਮਾਡਲ/ਹਦਾਇਤਾਂ ਅਤੇ ਡਾਟਾ ਵਰਜਨ ਅਨੁਸਾਰ ਰੱਖੋ, ਅਤੇ ਮਿਆਦ-ਪੂਰੀ ਨਿਰਧਾਰਤ ਕਰੋ; ਸਿਰਫ਼ ਕਵੇਰੀ ਟੈਕਸਟ ਦੇ ਆਧਾਰ ’ਤੇ ਨਿੱਜੀ ਜਵਾਬ ਕਦੇ ਵੀ ਸਾਂਝੇ ਨਾ ਕਰੋ।

### ਆਟੋ-ਸਕੇਲਿੰਗ ਕੌਂਫਿਗਰੇਸ਼ਨ

**ਅਧੂਰਾ ਸਰੋਤ:** ਇਹ ਸਕੇਲ/ਇਨਗ੍ਰੈੱਸ ਸੈਟਿੰਗਾਂ ਪੂਰੀ Container App ਵਿੱਚ ਮਿਲਾਓ, ਜਿਸ ਵਿੱਚ managed environment, container image ਅਤੇ ਸਰੋਤ ਸੀਮਾਵਾਂ ਸ਼ਾਮਲ ਹੋਣ। ਵਧੇਰੇ ਰੈਪਲਿਕਾ ਮਾਡਲ ਕੋਟਾ ਨਹੀਂ ਵਧਾਉਂਦੀਆਂ।

```bicep
// Container App with auto-scaling
resource containerApp 'Microsoft.App/containerApps@2023-05-01' = {
  name: containerAppName
  location: location
  properties: {
    configuration: {
      ingress: {
        external: true
        targetPort: 8000
      }
    }
    template: {
      scale: {
        minReplicas: 1
        maxReplicas: 10
        rules: [
          {
            name: 'http-scaling'
            http: {
              metadata: {
                concurrentRequests: '30'
              }
            }
          }
        ]
      }
    }
  }
}
```

## ਆਮ ਸਮੱਸਿਆਵਾਂ ਦਾ ਨਿਪਟਾਰਾ

### ਸਮੱਸਿਆ 1: OpenAI ਕੋਟਾ ਪਾਰ ਹੋ ਗਿਆ

**ਲੱਛਣ:**
- ਕੋਟਾ ਗਲਤੀਆਂ ਨਾਲ ਡਿਪਲੌਇਮੈਂਟ ਅਸਫਲ ਹੁੰਦਾ ਹੈ
- ਐਪਲੀਕੇਸ਼ਨ ਲੌਗਾਂ ਵਿੱਚ 429 ਗਲਤੀਆਂ

**ਹੱਲ:**
```bash
# Check current quota usage
az cognitiveservices usage list --location eastus

# Try a different region in a NEW disposable environment, not by moving resources
azd env new quota-region-test
azd env set AZURE_LOCATION westus2
azd up

# Alternative: select the ORIGINAL environment before reducing its capacity
# azd env select <original-environment>
azd env set AZURE_OPENAI_CAPACITY 10
azd provision
```

ਉੱਪਰ ਦਿੱਤਾ capacity ਵੇਰੀਏਬਲ ਸਿਰਫ਼ ਉਸ ਕਸਟਮ ਟੈਂਪਲੇਟ ’ਤੇ ਲਾਗੂ ਹੁੰਦਾ ਹੈ ਜਿਸ ਨੂੰ ਇਸ ਦੀ ਵਰਤੋਂ ਲਈ ਤਿਆਰ ਕੀਤਾ ਗਿਆ ਹੋਵੇ। RAG ਸੈਂਪਲ ਲਈ `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY` ਵਰਤੋ। ਮੌਜੂਦਾ ਸਰੋਤਾਂ ਨੂੰ ਥਾਂ ’ਤੇ ਮੂਵ ਕਰਨ ਲਈ `AZURE_LOCATION` ਨਾ ਬਦਲੋ; ਨਵੇਂ ਖੇਤਰ ਲਈ ਵੱਖਰਾ ਵਾਤਾਵਰਣ ਬਣਾਓ ਅਤੇ ਮਾਈਗ੍ਰੇਸ਼ਨ/ਸਫ਼ਾਈ ਦੀ ਯੋਜਨਾ ਬਣਾਓ।

### ਸਮੱਸਿਆ 2: ਪ੍ਰਮਾਣੀਕਰਨ ਅਸਫਲਤਾਵਾਂ

**ਲੱਛਣ:**
- AI ਸੇਵਾਵਾਂ ਨੂੰ ਕਾਲ ਕਰਨ ਵੇਲੇ 401/403 ਗਲਤੀਆਂ
- "ਪਹੁੰਚ ਰੱਦ" ਸੁਨੇਹੇ

**ਹੱਲ:**
```bash
# Verify role assignments
az role assignment list --scope /subscriptions/YOUR_SUB/resourceGroups/YOUR_RG

# Check managed identity configuration
az containerapp identity show --name YOUR_APP --resource-group YOUR_RG

# Validate Key Vault access
az keyvault secret show --vault-name YOUR_KV --name openai-api-key --query id -o tsv
```

### ਸਮੱਸਿਆ 3: ਮਾਡਲ ਡਿਪਲੌਇਮੈਂਟ ਦੀਆਂ ਸਮੱਸਿਆਵਾਂ

**ਲੱਛਣ:**
- ਡਿਪਲੌਇਮੈਂਟ ਵਿੱਚ ਮਾਡਲ ਉਪਲਬਧ ਨਹੀਂ
- ਖ਼ਾਸ ਮਾਡਲ ਵਰਜਨ ਅਸਫਲ ਹੋ ਰਹੇ ਹਨ

**ਹੱਲ:**
```bash
# List available models by region
az cognitiveservices model list --location eastus

# Update model version in bicep template
# Check model capacity requirements
```

## ਉਦਾਹਰਨ ਟੈਂਪਲੇਟ

ਇਹ ਵਿਕਲਪ ਹਨ, ਲੜੀਵਾਰ ਕਮਾਂਡਾਂ ਨਹੀਂ। ਹਰ ਇੱਕ ਨੂੰ ਵੱਖਰੀ ਖਾਲੀ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ ਸ਼ੁਰੂ ਕਰੋ। ਸਪਸ਼ਟ `.` ਡੈਸਟੀਨੇਸ਼ਨ ਇਨੀਸ਼ੀਅਲਾਈਜ਼ੇਸ਼ਨ ਨੂੰ ਤੁਹਾਡੀ ਮੌਜੂਦਾ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ ਰੱਖਦਾ ਹੈ; ਨਹੀਂ ਤਾਂ ਮੌਜੂਦਾ AZD ਤੁਹਾਡੇ ਸ਼ੈੱਲ ਦੀ ਮੌਜੂਦਾ ਵਰਕਿੰਗ ਡਾਇਰੈਕਟਰੀ ਬਦਲੇ ਬਿਨਾਂ ਟੈਂਪਲੇਟ ਦੇ ਨਾਂ ਵਾਲੀ ਚਾਈਲਡ ਡਾਇਰੈਕਟਰੀ ਬਣਾ ਸਕਦਾ ਹੈ।

### RAG ਚੈਟ ਐਪਲੀਕੇਸ਼ਨ (Python)

**ਰਿਪੋਜ਼ਟਰੀ**: [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo)

**ਸੇਵਾਵਾਂ**: Azure OpenAI + Azure AI Search + Azure Container Apps + Azure Blob Storage

**ਵੇਰਵਾ**: ਤੁਹਾਡੇ ਦਸਤਾਵੇਜ਼ਾਂ ਬਾਰੇ ਸਵਾਲਾਂ ਲਈ RAG ਚੈਟ ਸੰਦਰਭ ਐਪਲੀਕੇਸ਼ਨ, ਜਿਸ ਵਿੱਚ Azure AI Search ਰੀਟਰੀਵਲ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ। ਵਰਤੋਂ ਤੋਂ ਪਹਿਲਾਂ ਮੌਜੂਦਾ ਸੈਂਪਲ ਦੇ ਸਮਰਥਿਤ ਮਾਡਲਾਂ, ਵਿਕਲਪਿਕ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ, ਲਾਗਤ ਸੇਧ ਅਤੇ ਪ੍ਰੋਡਕਸ਼ਨ ਲਈ ਮਜ਼ਬੂਤੀਕਰਨ ਦੀ ਸਮੀਖਿਆ ਕਰੋ; ਸੈਂਪਲ ਡਿਪਲੌਇ ਕਰਨ ਨਾਲ ਐਪਲੀਕੇਸ਼ਨ ਪ੍ਰੋਡਕਸ਼ਨ ਲਈ ਤਿਆਰ ਨਹੀਂ ਹੋ ਜਾਂਦੀ।

**ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ**:
```bash
azd init --template azure-search-openai-demo .
azd up
```

### RAG ਚੈਟ ਐਪਲੀਕੇਸ਼ਨ (.NET)

**ਰਿਪੋਜ਼ਟਰੀ**: [azure-search-openai-demo-csharp](https://github.com/Azure-Samples/azure-search-openai-demo-csharp)

**ਸੇਵਾਵਾਂ**: Azure OpenAI + Azure AI Search + Azure Container Apps + Semantic Kernel

**ਵੇਰਵਾ**: Python RAG ਚੈਟ ਸੈਂਪਲ ਦਾ .NET/C# ਸਮਕੱਖ। ASP.NET Core Minimal API ਅਤੇ Blazor WebAssembly ਫਰੰਟਐਂਡ ਨਾਲ ਬਣਾਇਆ ਗਿਆ। ਇਸ ਵਿੱਚ ਵੌਇਸ ਚੈਟ, GPT-4o-mini ਵਿਜ਼ਨ ਸਹਾਇਤਾ ਅਤੇ ਸਾਥੀ .NET MAUI Blazor Hybrid ਡੈਸਕਟੌਪ/ਮੋਬਾਈਲ ਕਲਾਇੰਟ ਸ਼ਾਮਲ ਹਨ।

**ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ**:
```bash
azd init --template azure-search-openai-demo-csharp .
azd up
```

### RAG ਚੈਟ ਐਪਲੀਕੇਸ਼ਨ (Java)

**ਰਿਪੋਜ਼ਟਰੀ**: [azure-search-openai-demo-java](https://github.com/Azure-Samples/azure-search-openai-demo-java)

**ਸੇਵਾਵਾਂ**: Azure OpenAI + Azure AI Search + Azure Container Apps / AKS + Langchain4J + Azure Cosmos DB

**ਵੇਰਵਾ**: AI ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ ਲਈ Langchain4J ਵਰਤਣ ਵਾਲੇ RAG ਚੈਟ ਸੈਂਪਲ ਦਾ Java ਸੰਸਕਰਣ। ਮਾਈਕ੍ਰੋਸਰਵਿਸ ਇਵੈਂਟ-ਡ੍ਰਿਵਨ ਆਰਕੀਟੈਕਚਰ, ਕਈ ਖੋਜ ਰਣਨੀਤੀਆਂ (ਟੈਕਸਟ, ਵੈਕਟਰ, ਹਾਈਬ੍ਰਿਡ), Azure Document Intelligence ਨਾਲ ਦਸਤਾਵੇਜ਼ ਅੱਪਲੋਡ ਅਤੇ Azure Container Apps ਜਾਂ Azure Kubernetes Service ’ਤੇ ਡਿਪਲੌਇਮੈਂਟ ਦਾ ਸਮਰਥਨ ਕਰਦਾ ਹੈ।

**ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ**:
```bash
azd init --template azure-search-openai-demo-java .
azd up
```

### Microsoft Foundry ਨਾਲ ਐਂਟਰਪ੍ਰਾਈਜ਼ ਰਿਟੇਲ ਕੋਪਾਇਲਟ

**ਰਿਪੋਜ਼ਟਰੀ**: [contoso-chat](https://github.com/Azure-Samples/contoso-chat)

**ਸੇਵਾਵਾਂ**: Azure OpenAI + Microsoft Foundry + Prompty + Azure AI Search + Azure Container Apps + Azure Cosmos DB

**ਵੇਰਵਾ**: Microsoft Foundry ਅਤੇ Prompty ਵਰਤਣ ਵਾਲਾ ਸ਼ੁਰੂ ਤੋਂ ਅੰਤ ਤੱਕ ਰਿਟੇਲ RAG ਕੋਪਾਇਲਟ। Contoso Outdoor ਰਿਟੇਲਰ ਦਾ ਚੈਟਬੋਟ, ਜੋ ਜਵਾਬਾਂ ਨੂੰ ਉਤਪਾਦ ਕੈਟਾਲੌਗ ਅਤੇ ਗਾਹਕਾਂ ਦੇ ਆਰਡਰ ਡਾਟਾ ’ਤੇ ਆਧਾਰਿਤ ਕਰਦਾ ਹੈ। ਪੂਰਾ GenAIOps ਵਰਕਫ਼ਲੋ ਦਿਖਾਉਂਦਾ ਹੈ — Prompty ਨਾਲ ਪ੍ਰੋਟੋਟਾਈਪ ਬਣਾਉਣਾ, AI-ਸਹਾਇਤਾ ਪ੍ਰਾਪਤ ਮੁਲਾਂਕਣਕਾਰਾਂ ਨਾਲ ਮੁਲਾਂਕਣ ਕਰਨਾ ਅਤੇ AZD ਰਾਹੀਂ Container Apps ’ਤੇ ਡਿਪਲੌਇ ਕਰਨਾ।

**ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ**:
```bash
azd init --template contoso-chat .
azd up
```

### ਰਚਨਾਤਮਕ ਲਿਖਤ ਲਈ ਮਲਟੀ-ਏਜੰਟ ਐਪਲੀਕੇਸ਼ਨ

**ਰਿਪੋਜ਼ਟਰੀ**: [contoso-creative-writer](https://github.com/Azure-Samples/contoso-creative-writer)

**ਸੇਵਾਵਾਂ**: Azure OpenAI + Azure AI Agent Service + Bing Grounding + Azure AI Search + Azure Container Apps

**ਵੇਰਵਾ**: Prompty ਨਾਲ AI ਏਜੰਟ ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ ਦਿਖਾਉਣ ਵਾਲਾ ਮਲਟੀ-ਏਜੰਟ ਸੈਂਪਲ। ਚੰਗੀ ਤਰ੍ਹਾਂ ਖੋਜ ਕੀਤੇ ਲੇਖ ਮਿਲ ਕੇ ਤਿਆਰ ਕਰਨ ਲਈ ਇੱਕ ਖੋਜ ਏਜੰਟ (Azure AI Agent Service ਵਿੱਚ Bing Grounding), ਇੱਕ ਉਤਪਾਦ ਏਜੰਟ (Azure AI Search), ਇੱਕ ਲੇਖਕ ਏਜੰਟ ਅਤੇ ਇੱਕ ਸੰਪਾਦਕ ਏਜੰਟ ਵਰਤਦਾ ਹੈ। ਇਸ ਵਿੱਚ GitHub Actions ਵਿੱਚ ਮੁਲਾਂਕਣ ਸਮੇਤ CI/CD ਵੀ ਸ਼ਾਮਲ ਹੈ।

**ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ**:
```bash
azd init --template contoso-creative-writer .
azd up
```

### ਸਰਵਰਲੈੱਸ RAG ਚੈਟ (JavaScript/TypeScript)

**ਰਿਪੋਜ਼ਟਰੀ**: [serverless-chat-langchainjs](https://github.com/Azure-Samples/serverless-chat-langchainjs)

**ਸੇਵਾਵਾਂ**: Azure OpenAI + Azure Functions + Azure Static Web Apps + Azure Cosmos DB for NoSQL + LangChain.js

**ਵੇਰਵਾ**: API ਲਈ Azure Functions ਅਤੇ ਹੋਸਟਿੰਗ ਲਈ Azure Static Web Apps ਵਰਤਣ ਵਾਲਾ ਪੂਰੀ ਤਰ੍ਹਾਂ ਸਰਵਰਲੈੱਸ RAG ਚੈਟਬੋਟ, ਜੋ LangChain.js ਨਾਲ ਬਣਾਇਆ ਗਿਆ ਹੈ। Azure Cosmos DB ਨੂੰ ਵੈਕਟਰ ਸਟੋਰ ਅਤੇ ਚੈਟ ਇਤਿਹਾਸ ਡਾਟਾਬੇਸ ਦੋਵਾਂ ਵਜੋਂ ਵਰਤਦਾ ਹੈ। ਬਿਨਾਂ ਕਿਸੇ ਖ਼ਰਚੇ ਦੇ ਟੈਸਟਿੰਗ ਲਈ Ollama ਨਾਲ ਸਥਾਨਕ ਵਿਕਾਸ ਦਾ ਸਮਰਥਨ ਕਰਦਾ ਹੈ।

**ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ**:
```bash
azd init --template serverless-chat-langchainjs .
azd up
```

### Chat with Your Data Solution Accelerator

**ਰਿਪੋਜ਼ਟਰੀ**: [chat-with-your-data-solution-accelerator](https://github.com/Azure-Samples/chat-with-your-data-solution-accelerator)

**ਸੇਵਾਵਾਂ**: Microsoft Foundry + Azure Container Apps (web/API/ingestion) + Cosmos DB ਨਾਲ Azure AI Search, ਜਾਂ pgvector ਨਾਲ PostgreSQL

**ਵੇਰਵਾ**: ਹਵਾਲਿਆਂ ਸਮੇਤ ਦਸਤਾਵੇਜ਼ਾਂ ’ਤੇ ਆਧਾਰਿਤ ਚੈਟ ਐਕਸਲਰੇਟਰ। ਮੌਜੂਦਾ ਸੈਂਪਲ Container Apps ’ਤੇ React ਫਰੰਟਐਂਡ, FastAPI ਬੈਕਐਂਡ ਅਤੇ Functions ingestion ਵਰਕਰ ਹੋਸਟ ਕਰਦਾ ਹੈ; ਆਰਕੈਸਟ੍ਰੇਟਰ ਵਿਕਲਪ Agent Framework ਅਤੇ LangGraph ਹਨ। ਡਾਟਾਬੇਸ/ਰੀਟਰੀਵਲ ਵਿਕਲਪ ਡਿਪਲੌਇਮੈਂਟ ਵੇਲੇ ਚੁਣੇ ਜਾਂਦੇ ਹਨ। ਇਹ ਸ਼ੁਰੂਆਤੀ ਆਧਾਰ ਹੈ, ਤਿਆਰ-ਵਰਤੋਂ ਪ੍ਰੋਡਕਸ਼ਨ ਸਿਸਟਮ ਨਹੀਂ; ਇਹ ਨਾ ਮੰਨੋ ਕਿ ਪੁਰਾਣੇ App Service, Semantic Kernel ਜਾਂ Prompt Flow ਰੂਪ ਮੌਜੂਦਾ ਡਿਫਾਲਟ ਦਾ ਵੇਰਵਾ ਦਿੰਦੇ ਹਨ।

**ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ**:
```bash
azd init --template chat-with-your-data-solution-accelerator .
azd up
```

### AI ਟ੍ਰੈਵਲ ਏਜੰਟ — ਮਲਟੀ-ਏਜੰਟ MCP ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ

**ਰਿਪੋਜ਼ਟਰੀ**: [azure-ai-travel-agents](https://github.com/Azure-Samples/azure-ai-travel-agents)

**ਸੇਵਾਵਾਂ**: Azure OpenAI + Microsoft Foundry + Azure Container Apps + MCP ਸਰਵਰ (.NET, Python, Java, TypeScript)

**ਵੇਰਵਾ**: ਤਿੰਨ ਫ੍ਰੇਮਵਰਕਾਂ (LangChain.js, LlamaIndex.TS ਅਤੇ Microsoft Agent Framework) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਮਲਟੀ-ਏਜੰਟ AI ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ ਲਈ ਸੰਦਰਭ ਐਪਲੀਕੇਸ਼ਨ। ਇਸ ਵਿੱਚ ਚਾਰ ਭਾਸ਼ਾਵਾਂ ਵਿੱਚ MCP (Model Context Protocol) ਸਰਵਰ ਹਨ, ਜੋ OpenTelemetry ਨਿਗਰਾਨੀ ਨਾਲ ਸਰਵਰਲੈੱਸ Azure Container Apps ਵਜੋਂ ਡਿਪਲੌਇ ਕੀਤੇ ਜਾਂਦੇ ਹਨ।

**ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ**:
```bash
azd init --template azure-ai-travel-agents .
azd up
```

> **ਹੋਰ ਟੈਂਪਲੇਟ ਵੇਖੋ**: ਵੱਖ-ਵੱਖ ਭਾਸ਼ਾਵਾਂ ਅਤੇ ਦ੍ਰਿਸ਼ਾਂ ਲਈ ਮੌਜੂਦਾ ਉਪਲਬਧ ਟੈਂਪਲੇਟਾਂ ਵਾਸਤੇ [Awesome AZD AI Template Gallery](https://azure.github.io/awesome-azd/?tags=ai) ਵੇਖੋ। ਹਰ ਲਿੰਕ ਕੀਤਾ ਉਦਾਹਰਨ ਇੱਕ ਬਾਹਰੀ ਰਿਪੋਜ਼ਟਰੀ ਹੈ, ਇਸ ਕੋਰਸ ਵੱਲੋਂ ਦਿੱਤੀ ਸਥਾਨਕ ਉਦਾਹਰਨ ਨਹੀਂ; ਡਿਪਲੌਇਮੈਂਟ ਤੋਂ ਪਹਿਲਾਂ ਇਸ ਦੀਆਂ ਮੌਜੂਦਾ ਪੂਰਵ-ਲੋੜਾਂ ਅਤੇ ਪ੍ਰੋਡਕਸ਼ਨ ਸੇਧ ਦੀ ਜਾਂਚ ਕਰੋ।

## ਅਗਲੇ ਕਦਮ

1. **ਉਦਾਹਰਨਾਂ ਅਜ਼ਮਾਓ**: ਆਪਣੇ ਵਰਤੋਂ-ਮਾਮਲੇ ਨਾਲ ਮੇਲ ਖਾਂਦੇ ਪਹਿਲਾਂ ਤੋਂ ਬਣੇ ਟੈਂਪਲੇਟ ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ
2. **ਆਪਣੀਆਂ ਲੋੜਾਂ ਅਨੁਸਾਰ ਢਾਲੋ**: ਇਨਫ੍ਰਾਸਟ੍ਰਕਚਰ ਅਤੇ ਐਪਲੀਕੇਸ਼ਨ ਕੋਡ ਵਿੱਚ ਸੋਧ ਕਰੋ
3. **ਨਿਗਰਾਨੀ ਸ਼ਾਮਲ ਕਰੋ**: ਵਿਆਪਕ ਅਬਜ਼ਰਵੇਬਿਲਿਟੀ ਲਾਗੂ ਕਰੋ
4. **ਲਾਗਤਾਂ ਅਨੁਕੂਲ ਬਣਾਓ**: ਆਪਣੇ ਬਜਟ ਅਨੁਸਾਰ ਕੌਂਫਿਗਰੇਸ਼ਨਾਂ ਨੂੰ ਬਾਰੀਕੀ ਨਾਲ ਢਾਲੋ
5. **ਆਪਣੇ ਡਿਪਲੌਇਮੈਂਟ ਨੂੰ ਸੁਰੱਖਿਅਤ ਕਰੋ**: ਐਂਟਰਪ੍ਰਾਈਜ਼ ਸੁਰੱਖਿਆ ਪੈਟਰਨ ਲਾਗੂ ਕਰੋ
6. **ਪ੍ਰੋਡਕਸ਼ਨ ਤੱਕ ਸਕੇਲ ਕਰੋ**: ਮਲਟੀ-ਰੀਜਨ ਅਤੇ ਉੱਚ-ਉਪਲਬਧਤਾ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਸ਼ਾਮਲ ਕਰੋ

## 🎯 ਵਿਹਾਰਕ ਅਭਿਆਸ

### ਅਭਿਆਸ 1: Microsoft Foundry Models ਚੈਟ ਐਪ ਡਿਪਲੌਇ ਕਰੋ (30 ਮਿੰਟ)
**ਟੀਚਾ**: ਇੱਕ AI ਚੈਟ ਸੰਦਰਭ ਐਪਲੀਕੇਸ਼ਨ ਡਿਪਲੌਇ ਅਤੇ ਟੈਸਟ ਕਰੋ

```bash
# Initialize template
mkdir ai-chat-demo && cd ai-chat-demo
azd init --template azure-search-openai-demo .

# Set environment variables
azd env set AZURE_LOCATION eastus2
azd env set AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY 30

# Deploy
azd up

# Test the application
azd show
# Open the web endpoint shown; do not assume a service name/JSON shape.

# Monitor AI operations
azd monitor

# Review the listed resources and confirm cleanup
azd down
```

**ਸਫਲਤਾ ਦੇ ਮਾਪਦੰਡ:**
- [ ] ਕੋਟਾ ਗਲਤੀਆਂ ਤੋਂ ਬਿਨਾਂ ਡਿਪਲੌਇਮੈਂਟ ਪੂਰਾ ਹੁੰਦਾ ਹੈ
- [ ] ਬ੍ਰਾਊਜ਼ਰ ਵਿੱਚ ਚੈਟ ਇੰਟਰਫੇਸ ਤੱਕ ਪਹੁੰਚ ਕੀਤੀ ਜਾ ਸਕਦੀ ਹੈ
- [ ] ਸਵਾਲ ਪੁੱਛੇ ਜਾ ਸਕਦੇ ਹਨ ਅਤੇ AI-ਆਧਾਰਿਤ ਜਵਾਬ ਮਿਲਦੇ ਹਨ
- [ ] Application Insights ਵਿੱਚ ਟੈਲੀਮੈਟਰੀ ਡਾਟਾ ਦਿਖਾਈ ਦਿੰਦਾ ਹੈ
- [ ] ਸਰੋਤਾਂ ਦੀ ਸਫ਼ਾਈ ਸਫਲਤਾਪੂਰਵਕ ਕੀਤੀ ਗਈ ਹੈ

**ਲਾਗਤ:** ਡਿਪਲੌਇ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਸੈਂਪਲ ਦੀ ਮੌਜੂਦਾ ਲਾਗਤ ਗਾਈਡ ਅਤੇ ਚੁਣੇ ਹੋਏ SKU ਵੇਖੋ। ਸਰੋਤ ਮਿਟਾਏ ਜਾਣ ਤੱਕ ਬਿਲਿੰਗ ਜਾਰੀ ਰਹਿੰਦੀ ਹੈ; ਹਰ ਕੌਂਫਿਗਰੇਸ਼ਨ ਲਈ 30 ਮਿੰਟ ਦਾ ਕੋਈ ਨਿਸ਼ਚਿਤ ਅੰਦਾਜ਼ਾ ਲਾਗੂ ਨਹੀਂ ਹੁੰਦਾ।

### ਅਭਿਆਸ 2: ਮਲਟੀ-ਮਾਡਲ ਡਿਪਲੌਇਮੈਂਟ ਕੌਂਫਿਗਰ ਕਰੋ (45 ਮਿੰਟ)
**ਟੀਚਾ**: ਵੱਖ-ਵੱਖ ਕੌਂਫਿਗਰੇਸ਼ਨਾਂ ਨਾਲ ਕਈ AI ਮਾਡਲ ਡਿਪਲੌਇ ਕਰੋ

**ਸ਼ੁਰੂਆਤੀ ਸਥਿਤੀ:** ਮੌਜੂਦਾ Azure OpenAI ਖਾਤਾ ਅਤੇ AZD resource-group ਮੋਡੀਊਲ, ਜੋ ਇਸ ਫ਼ਾਈਲ ਨੂੰ ਕਾਲ ਕਰ ਸਕੇ। ਆਪਣੇ ਐਡੀਟਰ ਨਾਲ ਹੇਠਾਂ ਦਿੱਤੀ ਸਮੱਗਰੀ ਵਰਤ ਕੇ `infra/ai-models.bicep` ਬਣਾਓ। ਸਿਰਫ਼ `infra/` ਦੇ ਅੰਦਰ ਹੋਣ ਕਰਕੇ ਇਹ ਆਪਣੇ ਆਪ ਡਿਪਲੌਇ ਨਹੀਂ ਹੁੰਦਾ।

```bicep
param openAiAccountName string

resource openAi 'Microsoft.CognitiveServices/accounts@2023-05-01' existing = {
  name: openAiAccountName
}

// gpt-4.1-mini for general chat
resource gpt4omini 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAi
  name: 'gpt-4.1-mini'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'gpt-4.1-mini'
      version: '2025-04-14'
    }
  }
  sku: {
    name: 'Standard'
    capacity: 30
  }
}

// Text embedding for search
resource embedding 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAi
  name: 'text-embedding-3-large'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'text-embedding-3-large'
      version: '1'
    }
  }
  sku: {
    name: 'Standard'
    capacity: 50
  }
  dependsOn: [gpt4omini]
}
```

ਖਾਤੇ ਦੀ ਮਾਲਕੀ ਵਾਲੇ resource-group-ਸਕੋਪਡ ਮੋਡੀਊਲ ਤੋਂ, ਇੱਕ ਮੋਡੀਊਲ ਇਨਵੋਕੇਸ਼ਨ ਸ਼ਾਮਲ ਕਰੋ (ਸਿੰਬਲ ਦਾ ਨਾਂ ਆਪਣੇ ਅਸਲ ਖਾਤੇ ਅਨੁਸਾਰ ਢਾਲੋ):

```bicep
module additionalModels 'ai-models.bicep' = {
  name: 'additional-models'
  params: {
    openAiAccountName: openAIAccount.name
  }
}
```

ਦੋਵਾਂ ਮੋਡੀਊਲਾਂ ਵਿੱਚ ਇੱਕੋ ਡਿਪਲੌਇਮੈਂਟ ਘੋਸ਼ਿਤ ਨਾ ਕਰੋ। ਜੇ AZD ਐਂਟਰੀ ਪੁਆਇੰਟ subscription-ਸਕੋਪਡ ਹੈ, ਤਾਂ ਇਸਨੂੰ ਉਸ ਦੇ resource-group-ਸਕੋਪਡ ਚਾਈਲਡ ਮੋਡੀਊਲ ਤੋਂ ਇਨਵੋਕ ਕਰੋ ਅਤੇ ਰਿਲੇਟਿਵ ਪਾਥ ਠੀਕ ਕਰੋ। ਉਸ ਮੋਡੀਊਲ ਨੂੰ, ਜਿਸ ਵਿੱਚ ਇਹ ਸ਼ਾਮਲ ਹੈ, `az bicep build --file <path-to-containing-module>` ਨਾਲ ਬਿਲਡ ਕਰੋ, ਫਿਰ:

```bash
azd provision
az cognitiveservices account deployment list \
  --name YOUR_OPENAI_ACCOUNT --resource-group YOUR_RG \
  --query "[].{deployment:name,model:properties.model.name,version:properties.model.version,capacity:sku.capacity}" -o table
```

**ਸਫਲਤਾ ਦੇ ਮਾਪਦੰਡ:**
- [ ] ਕਈ ਮਾਡਲ ਸਫਲਤਾਪੂਰਵਕ ਡਿਪਲੌਇ ਹੋਏ
- [ ] ਵੱਖ-ਵੱਖ ਸਮਰੱਥਾ ਸੈਟਿੰਗਾਂ ਲਾਗੂ ਹੋਈਆਂ
- [ ] API ਰਾਹੀਂ ਮਾਡਲਾਂ ਤੱਕ ਪਹੁੰਚ ਕੀਤੀ ਜਾ ਸਕਦੀ ਹੈ
- [ ] ਐਪਲੀਕੇਸ਼ਨ ਤੋਂ ਦੋਵਾਂ ਮਾਡਲਾਂ ਨੂੰ ਕਾਲ ਕੀਤਾ ਜਾ ਸਕਦਾ ਹੈ

### ਅਭਿਆਸ 3: ਲਾਗਤ ਨਿਗਰਾਨੀ ਲਾਗੂ ਕਰੋ (20 ਮਿੰਟ)
**ਟੀਚਾ**: ਬਜਟ ਅਲਰਟ ਅਤੇ ਲਾਗਤ ਟ੍ਰੈਕਿੰਗ ਸੈੱਟ ਅੱਪ ਕਰੋ

**ਸ਼ੁਰੂਆਤੀ ਸਥਿਤੀ:** ਉੱਪਰ ਦਿੱਤਾ ਬਜਟ ਪੈਟਰਨ ਅਤੇ resource-group-ਸਕੋਪਡ ਇਨਫ੍ਰਾਸਟ੍ਰਕਚਰ ਮੋਡੀਊਲ। ਆਪਣੇ ਐਡੀਟਰ ਨਾਲ ਇਹ ਸਰੋਤ ਸ਼ਾਮਲ ਕਰੋ; ਆਪਣੀ ਪੈਰਾਮੀਟਰ ਮੈਪਿੰਗ ਤੋਂ `budgetStartDate` ਦਿਓ (ਜੇ ਪੈਰਾਮੀਟਰ ਪਹਿਲਾਂ ਹੀ ਘੋਸ਼ਿਤ ਹੈ ਤਾਂ ਇਸ ਨੂੰ ਦੁਬਾਰਾ ਨਾ ਜੋੜੋ)। ਪ੍ਰਾਪਤਕਰਤਾ ਬਦਲੋ ਅਤੇ ਪੁਸ਼ਟੀ ਕਰੋ ਕਿ ਤੁਹਾਡੇ ਕੋਲ ਬਜਟ ਲਿਖਣ ਦੀ ਪਹੁੰਚ ਹੈ।

```bicep
param budgetStartDate string
resource budget 'Microsoft.Consumption/budgets@2024-08-01' = {
  name: 'ai-monthly-budget'
  properties: {
    timePeriod: {
      startDate: budgetStartDate
    }
    timeGrain: 'Monthly'
    amount: 200
    category: 'Cost'
    notifications: {
      notification1: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 80
        contactEmails: ['your-email@example.com']
      }
      notification2: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 100
        contactEmails: ['your-email@example.com']
      }
    }
  }
}
```

```bash
# Deploy budget alert
azd provision

# Verify the budget at its resource-group scope
az rest --method get \
  --url "https://management.azure.com/subscriptions/YOUR_SUB/resourceGroups/YOUR_RG/providers/Microsoft.Consumption/budgets/ai-monthly-budget?api-version=2024-08-01"
```

ਉਮੀਦ ਕੀਤੀ ਜਾਂਦੀ ਹੈ: ਜਵਾਬ ਵਿੱਚ `amount: 200`, ਦੋਵੇਂ ਥ੍ਰੈਸ਼ਹੋਲਡ ਅਤੇ ਤੁਹਾਡਾ ਪ੍ਰਾਪਤਕਰਤਾ ਸ਼ਾਮਲ ਹੋਵੇਗਾ। ਅਸਲ ਖਰਚਿਆਂ ਲਈ ਪੋਰਟਲ ਵਿੱਚ Cost Management ਵੇਖੋ; ਲਾਗਤ ਡਾਟਾ ਦੇਰੀ ਨਾਲ ਆਉਂਦਾ ਹੈ ਅਤੇ ਛੋਟੇ ਅਭਿਆਸ ਦੌਰਾਨ ਅਲਰਟ ਆਉਣਾ ਲਾਜ਼ਮੀ ਨਹੀਂ।

**ਸਫਲਤਾ ਦੇ ਮਾਪਦੰਡ:**
- [ ] Azure ਵਿੱਚ ਬਜਟ ਅਲਰਟ ਬਣਾਇਆ ਗਿਆ
- [ ] ਈਮੇਲ ਸੂਚਨਾਵਾਂ ਕੌਂਫਿਗਰ ਕੀਤੀਆਂ ਗਈਆਂ
- [ ] Azure Portal ਵਿੱਚ ਲਾਗਤ ਡਾਟਾ ਵੇਖਿਆ ਜਾ ਸਕਦਾ ਹੈ
- [ ] ਬਜਟ ਥ੍ਰੈਸ਼ਹੋਲਡ ਢੁਕਵੇਂ ਤਰੀਕੇ ਨਾਲ ਸੈੱਟ ਕੀਤੇ ਗਏ

## 💡 ਅਕਸਰ ਪੁੱਛੇ ਜਾਂਦੇ ਸਵਾਲ

<details>
<summary><strong>ਵਿਕਾਸ ਦੌਰਾਨ Microsoft Foundry Models ਦੀ ਲਾਗਤ ਕਿਵੇਂ ਘਟਾਵਾਂ?</strong></summary>

1. **ਕੀਮਤਾਂ ਜਾਂਚੋ**: Azure OpenAI ਮਾਡਲਾਂ ਲਈ ਹਰ ਕਿਸੇ ਵਾਸਤੇ ਲਾਗੂ ਹੋਣ ਵਾਲੀ 50,000 ਟੋਕਨਾਂ ਦੀ ਮਹੀਨਾਵਾਰ ਮੁਫ਼ਤ ਭੱਤਾ-ਸੀਮਾ ਨਹੀਂ ਹੈ
2. **ਸਮਰੱਥਾ ਲੋੜ ਅਨੁਸਾਰ ਰੱਖੋ**: ਇਨ੍ਹਾਂ Standard ਟੈਕਸਟ ਮਾਡਲਾਂ ਲਈ ਸਮਰੱਥਾ `10` ਆਮ ਤੌਰ ’ਤੇ 10,000 TPM ਦਰਸਾਉਂਦੀ ਹੈ, 10 TPM ਨਹੀਂ। ਇਸ ਰੇਟ ਲਿਮਿਟ ਨੂੰ ਘਟਾਉਣ ਨਾਲ ਪ੍ਰਤੀ-ਟੋਕਨ ਕੀਮਤਾਂ ਘੱਟ ਨਹੀਂ ਹੁੰਦੀਆਂ
3. **azd down ਵਰਤੋ**: ਸਰਗਰਮ ਵਿਕਾਸ ਨਾ ਕਰਦੇ ਹੋਵੋ ਤਾਂ ਅਸਥਾਈ ਸਰੋਤ ਮਿਟਾਓ (ਇਹ ਡੀਐਲੋਕੇਸ਼ਨ ਨਹੀਂ ਹੈ)
4. **ਜਵਾਬ ਕੈਸ਼ ਕਰੋ**: ਦੁਹਰਾਈਆਂ ਕਵੇਰੀਆਂ ਲਈ Redis ਕੈਸ਼ ਲਾਗੂ ਕਰੋ
5. **ਪ੍ਰੌਂਪਟ ਇੰਜੀਨੀਅਰਿੰਗ ਵਰਤੋ**: ਕੁਸ਼ਲ ਪ੍ਰੌਂਪਟਾਂ ਨਾਲ ਟੋਕਨ ਦੀ ਵਰਤੋਂ ਘਟਾਓ

```bash
# Development configuration
azd env set AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY 10
azd provision
# Caching requires application code and infrastructure; no universal AZD toggle.
```
</details>

<details>
<summary><strong>Microsoft Foundry Models ਅਤੇ OpenAI API ਵਿੱਚ ਕੀ ਫ਼ਰਕ ਹੈ?</strong></summary>

**Microsoft Foundry Models**:
- ਐਂਟਰਪ੍ਰਾਈਜ਼ ਸੁਰੱਖਿਆ ਅਤੇ ਪਾਲਣਾ
- ਪ੍ਰਾਈਵੇਟ ਨੈੱਟਵਰਕ ਇੰਟੀਗ੍ਰੇਸ਼ਨ
- SLA ਗਾਰੰਟੀਆਂ
- Managed Identity ਪ੍ਰਮਾਣੀਕਰਨ
- ਵੱਧ ਕੋਟਾ ਉਪਲਬਧ

**OpenAI API**: ਇੱਕ ਵੱਖਰੀ ਪ੍ਰਦਾਤਾ/API ਪੇਸ਼ਕਸ਼, ਜਿਸ ਦੇ ਆਪਣੇ ਮਾਡਲਾਂ ਦੀ ਉਪਲਬਧਤਾ, ਕੀਮਤਾਂ, ਪ੍ਰਮਾਣੀਕਰਨ ਅਤੇ ਐਂਟਰਪ੍ਰਾਈਜ਼ ਕਨੈਕਟਿਵਿਟੀ ਵਿਕਲਪ ਹਨ। ਇਹ ਮੰਨਣ ਦੀ ਬਜਾਏ ਕਿ ਇਹ ਸਿਰਫ਼ ਜਨਤਕ ਇੰਟਰਨੈੱਟ ’ਤੇ ਹੀ ਚਲਦਾ ਹੈ ਜਾਂ ਹਮੇਸ਼ਾ ਮਾਡਲ ਸਭ ਤੋਂ ਪਹਿਲਾਂ ਜਾਰੀ ਕਰਦਾ ਹੈ, ਮੌਜੂਦਾ ਪੇਸ਼ਕਸ਼ਾਂ ਦੀ ਤੁਲਨਾ ਕਰੋ।

ਆਪਣੀ ਸੰਸਥਾ ਦੀਆਂ ਲੋੜਾਂ ਅਨੁਸਾਰ ਚੋਣ ਕਰੋ; ਇਸ ਕੋਰਸ ਵਿੱਚ ਦਿੱਤੀਆਂ Azure-ਵਿਸ਼ੇਸ਼ managed identity ਅਤੇ private-link ਉਦਾਹਰਨਾਂ Azure ’ਤੇ ਹੋਸਟ ਕੀਤੀਆਂ ਸੇਵਾਵਾਂ ’ਤੇ ਲਾਗੂ ਹੁੰਦੀਆਂ ਹਨ, Foundry ਕੈਟਾਲੌਗ ਦੇ ਹਰ ਮਾਡਲ/ਪ੍ਰਦਾਤਾ ’ਤੇ ਨਹੀਂ।
</details>

<details>
<summary><strong>Microsoft Foundry Models ਦੇ ਕੋਟਾ ਪਾਰ ਹੋਣ ਵਾਲੀਆਂ ਗਲਤੀਆਂ ਨਾਲ ਕਿਵੇਂ ਨਜਿੱਠਾਂ?</strong></summary>

```bash
# Check current quota
az cognitiveservices usage list --location eastus2

# Try different region
azd env new quota-region-test
azd env set AZURE_LOCATION westus2
azd up

# Alternative: select the original environment before reducing capacity
# azd env select <original-environment>
azd env set AZURE_OPENAI_CAPACITY 10
azd provision

# Request quota increase
# Go to Azure Portal > Quotas > Request increase
```
</details>

<details>
<summary><strong>ਕੀ ਮੈਂ Microsoft Foundry Models ਨਾਲ ਆਪਣਾ ਡਾਟਾ ਵਰਤ ਸਕਦਾ ਹਾਂ?</strong></summary>

ਹਾਂ! RAG (Retrieval Augmented Generation) ਲਈ **Azure AI Search** ਵਰਤੋ:

```yaml
# azure.yaml
services:
  ai:
    project: ./api
    host: containerapp
    env:
      AZURE_SEARCH_ENDPOINT: ${AZURE_SEARCH_ENDPOINT}
      AZURE_SEARCH_INDEX: ${AZURE_SEARCH_INDEX}
      AZURE_OPENAI_ENDPOINT: ${AZURE_OPENAI_ENDPOINT}
```

[azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) ਟੈਂਪਲੇਟ ਵੇਖੋ।
</details>

<details>
<summary><strong>ਮੈਂ AI ਮਾਡਲ ਐਂਡਪੁਆਇੰਟਾਂ ਨੂੰ ਸੁਰੱਖਿਅਤ ਕਿਵੇਂ ਕਰਾਂ?</strong></summary>

**ਸਭ ਤੋਂ ਵਧੀਆ ਅਭਿਆਸ**:
1. ਪ੍ਰਬੰਧਿਤ ਪਛਾਣ (Managed Identity) ਵਰਤੋ (ਕੋਈ API ਕੁੰਜੀਆਂ ਨਹੀਂ)
2. ਪ੍ਰਾਈਵੇਟ ਐਂਡਪੁਆਇੰਟ ਚਾਲੂ ਕਰੋ
3. ਨੈੱਟਵਰਕ ਸੁਰੱਖਿਆ ਸਮੂਹਾਂ ਨੂੰ ਕੌਂਫਿਗਰ ਕਰੋ
4. ਦਰ ਸੀਮਾ ਲਾਗੂ ਕਰੋ
5. ਸੀਕ੍ਰੇਟਾਂ ਲਈ Azure Key Vault ਵਰਤੋ

```bicep
// Managed Identity authentication
resource webAppIdentity 'Microsoft.ManagedIdentity/userAssignedIdentities@2023-01-31' = {
  name: 'web-identity'
  location: location
}

resource openAIRoleAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  scope: openAIAccount
  name: guid(openAIAccount.id, webAppIdentity.id)
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '5e0bd9bd-7b93-4f28-af87-19fc36ad61bd')
    principalId: webAppIdentity.properties.principalId
  }
}
```
</details>

## ਕਮਿਊਨਿਟੀ ਅਤੇ ਸਹਾਇਤਾ

- **Microsoft Foundry Discord**: [#Azure ਚੈਨਲ](https://discord.gg/microsoft-azure)
- **AZD GitHub**: [ਮੁੱਦੇ ਅਤੇ ਚਰਚਾਵਾਂ](https://github.com/Azure/azure-dev)
- **Microsoft Learn**: [ਅਧਿਕਾਰਤ ਦਸਤਾਵੇਜ਼](https://learn.microsoft.com/azure/ai-studio/)
- **Agent Skills**: [skills.sh 'ਤੇ Microsoft Foundry ਸਕਿੱਲ](https://skills.sh/microsoft/github-copilot-for-azure/microsoft-foundry) - `npx skills add microsoft/github-copilot-for-azure` ਨਾਲ ਆਪਣੇ ਐਡੀਟਰ ਵਿੱਚ Azure + Foundry agent skills ਇੰਸਟਾਲ ਕਰੋ

---

**ਅਧਿਆਇ ਨੈਵੀਗੇਸ਼ਨ:**
- **📚 ਕੋਰਸ ਦਾ ਮੁੱਖ ਪੰਨਾ**: [ਸ਼ੁਰੂਆਤੀਆਂ ਲਈ AZD](../../README.md)
- **📖 ਮੌਜੂਦਾ ਅਧਿਆਇ**: ਅਧਿਆਇ 2 - AI-ਕੇਂਦਰਿਤ ਵਿਕਾਸ
- **⬅️ ਪਿਛਲਾ ਅਧਿਆਇ**: [ਅਧਿਆਇ 1: ਤੁਹਾਡਾ ਪਹਿਲਾ ਪ੍ਰੋਜੈਕਟ](../chapter-01-foundation/first-project.md)
- **➡️ ਅਗਲਾ**: [AI ਏਜੰਟ](agents.md)
- **🚀 ਅਗਲਾ ਅਧਿਆਇ**: [ਅਧਿਆਇ 3: ਕੌਂਫਿਗਰੇਸ਼ਨ](../chapter-03-configuration/configuration.md)

**ਮਦਦ ਚਾਹੀਦੀ ਹੈ?** ਸਾਡੀ ਕਮਿਊਨਿਟੀ ਚਰਚਾ ਵਿੱਚ ਸ਼ਾਮਲ ਹੋਵੋ ਜਾਂ ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ ਕੋਈ ਮੁੱਦਾ ਦਰਜ ਕਰੋ। Azure AI + AZD ਕਮਿਊਨਿਟੀ ਤੁਹਾਡੀ ਸਫਲਤਾ ਵਿੱਚ ਮਦਦ ਲਈ ਇੱਥੇ ਹੈ!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->