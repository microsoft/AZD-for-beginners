# AZD ಜೊತೆ Microsoft Foundry ಏಕೀಕರಣ

**ಅಧ್ಯಾಯ ಸಂಚರಣೆ:**
- **📚 ಕೋರ್ಸ್ ಮುಖಪುಟ**: [ಆರಂಭಿಕರಿಗಾಗಿ AZD](../../README.md)
- **📖 ಪ್ರಸ್ತುತ ಅಧ್ಯಾಯ**: ಅಧ್ಯಾಯ 2 - AI-ಮೊದಲ ಅಭಿವೃದ್ಧಿ
- **⬅️ ಹಿಂದಿನ ಅಧ್ಯಾಯ**: [ಅಧ್ಯಾಯ 1: ನಿಮ್ಮ ಮೊದಲ ಪ್ರಾಜೆಕ್ಟ್](../chapter-01-foundation/first-project.md)
- **➡️ ಮುಂದಿನದು**: [AI ಏಜೆಂಟ್‌ಗಳು](agents.md)
- **🚀 ಮುಂದಿನ ಅಧ್ಯಾಯ**: [ಅಧ್ಯಾಯ 3: ಸಂರಚನೆ](../chapter-03-configuration/configuration.md)

## ಅವಲೋಕನ

ಈ ಮಾರ್ಗದರ್ಶಿ, Azure Developer CLI ಜೊತೆ Microsoft Foundry ಸೇವೆಗಳನ್ನು ಹೇಗೆ ಏಕೀಕರಿಸುವುದು ಎಂಬುದನ್ನು ತೋರಿಸುತ್ತದೆ (AZD) AI ಅಪ್ಲಿಕೇಶನ್‌ಗಳ ನಿಯೋಜನೆಯನ್ನು ಸುಗಮಗೊಳಿಸಲು. Microsoft Foundry AI ಅಪ್ಲಿಕೇಶನ್‌ಗಳನ್ನು ನಿರ್ಮಿಸಲು, ನಿಯೋಜಿಸಲು ಮತ್ತು ನಿರ್ವಹಿಸಲು ಸಮಗ್ರ ವೇದಿಕೆಯನ್ನು ಒದಗಿಸುತ್ತದೆ; AZD ಮೂಲಸೌಕರ್ಯ ಮತ್ತು ನಿಯೋಜನೆ ಪ್ರಕ್ರಿಯೆಯನ್ನು ಸರಳಗೊಳಿಸುತ್ತದೆ.

## Microsoft Foundry ಎಂದರೇನು?

Microsoft Foundry ಎಂಬುದು AI ಅಭಿವೃದ್ಧಿಗಾಗಿ Microsoft ಒದಗಿಸುವ ಏಕೀಕೃತ ವೇದಿಕೆಯಾಗಿದ್ದು, ಇದರಲ್ಲಿ ಇವು ಸೇರಿವೆ:

- **ಮಾದರಿ ಕ್ಯಾಟಲಾಗ್**: ಅತ್ಯಾಧುನಿಕ AI ಮಾದರಿಗಳಿಗೆ ಪ್ರವೇಶ
- **Prompt Flow**: AI ಕಾರ್ಯಪ್ರವಾಹಗಳಿಗಾಗಿ ದೃಶ್ಯ ವಿನ್ಯಾಸಕ
- **Microsoft Foundry ಪೋರ್ಟಲ್**: AI ಅಪ್ಲಿಕೇಶನ್‌ಗಳಿಗಾಗಿ ಏಕೀಕೃತ ಅಭಿವೃದ್ಧಿ ಪರಿಸರ
- **ನಿಯೋಜನೆ ಆಯ್ಕೆಗಳು**: ಬಹು ಹೋಸ್ಟಿಂಗ್ ಮತ್ತು ಸ್ಕೇಲಿಂಗ್ ಆಯ್ಕೆಗಳು
- **ಸುರಕ್ಷತೆ ಮತ್ತು ಭದ್ರತೆ**: ಅಂತರ್ನಿರ್ಮಿತ ಜವಾಬ್ದಾರಿಯುತ AI ವೈಶಿಷ್ಟ್ಯಗಳು

## AZD + Microsoft Foundry: ಒಟ್ಟಾಗಿ ಇನ್ನಷ್ಟು ಉತ್ತಮ

| ವೈಶಿಷ್ಟ್ಯ | Microsoft Foundry | AZD ಏಕೀಕರಣದ ಪ್ರಯೋಜನ |
|---------|-----------------|------------------------|
| **ಮಾದರಿ ನಿಯೋಜನೆ** | ಪೋರ್ಟಲ್‌ನಲ್ಲಿ ಕೈಯಾರೆ ನಿಯೋಜನೆ | ಸ್ವಯಂಚಾಲಿತ, ಪುನರಾವರ್ತಿಸಬಹುದಾದ ನಿಯೋಜನೆಗಳು |
| **ಮೂಲಸೌಕರ್ಯ** | ಪ್ರಾಜೆಕ್ಟ್ ಮತ್ತು ಸಂಪನ್ಮೂಲ ಸಂರಚನೆ | ಇದರೊಂದಿಗೆ ಪ್ರಾರಂಭಿಸಿ `azure.yaml`; ಅಗತ್ಯವಿದ್ದಾಗ Bicep ಅಥವಾ Terraform ಹೊರತೆಗೆಯಿರಿ |
| **ಪರಿಸರ ನಿರ್ವಹಣೆ** | ಒಂದೇ ಪರಿಸರದ ಮೇಲೆ ಗಮನ | ಬಹು-ಪರಿಸರ (ಅಭಿವೃದ್ಧಿ/ಸ್ಟೇಜಿಂಗ್/ಉತ್ಪಾದನೆ) |
| **CI/CD ಏಕೀಕರಣ** | ನಿಯೋಜನೆ ಮತ್ತು ಮೌಲ್ಯಮಾಪನ ಸೇವೆಗಳು | GitHub Actions ಅಥವಾ Azure DevOps ನಲ್ಲಿ ಸಂರಚನೆಯನ್ನು ಮರುಬಳಸಿ |
| **ವೆಚ್ಚ ನಿರ್ವಹಣೆ** | ಮೂಲಭೂತ ಮೇಲ್ವಿಚಾರಣೆ | ಪರಿಸರ-ನಿರ್ದಿಷ್ಟ ವೆಚ್ಚ ಆಪ್ಟಿಮೈಸೇಶನ್ |

## ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು

- ಸೂಕ್ತ ಅನುಮತಿಗಳಿರುವ Azure ಚಂದಾದಾರಿಕೆ
- GA Foundry ಕಾರ್ಯಪ್ರವಾಹಕ್ಕಾಗಿ Azure Developer CLI 1.37.0 ಅಥವಾ ನಂತರದ ಆವೃತ್ತಿ
- Microsoft Foundry Models ಸೇವೆಗಳಿಗೆ ಪ್ರವೇಶ
- Microsoft Foundry ಕುರಿತು ಮೂಲಭೂತ ಪರಿಚಯ

> **Foundry GA ನವೀಕರಣ (2026-11-09):** ಇದು `microsoft.foundry` ವಿಸ್ತರಣೆ ಬಂಡಲ್ 1.0 ಆವೃತ್ತಿಯನ್ನು ತಲುಪಿತು ಮತ್ತು ಸಾಮಾನ್ಯ ಲಭ್ಯತೆಗೆ ಬಂದಿತು [ನವೆಂಬರ್ 5, 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). ಕೆಳಗಿನ ಮಾರ್ಗದರ್ಶನವು ಆ ಪ್ರಕಟಣೆ ಮತ್ತು ಲಿಂಕ್ ಮಾಡಲಾದ Microsoft Learn ತ್ವರಿತ ಪ್ರಾರಂಭವನ್ನು ಅನುಸರಿಸುತ್ತದೆ. ಇದು ದಸ್ತಾವೇಜಿನ ಪರಿಶೀಲನೆಯೇ ಹೊರತು ನೇರ ನಿಯೋಜನೆಯ ದೃಢೀಕರಣವಲ್ಲ. ಐಚ್ಛಿಕ ಪೂರ್ವವೀಕ್ಷಣೆ ವೈಶಿಷ್ಟ್ಯಗಳು ಮತ್ತು ಪ್ರತ್ಯೇಕವಾಗಿ ಬಿಡುಗಡೆಗೊಂಡ ವಿಸ್ತರಣೆಗಳು ತಮ್ಮದೇ ಬಿಡುಗಡೆ ಸ್ಥಿತಿಯನ್ನು ಹೊಂದಿರುತ್ತವೆ.

**ಕಲಿಕೆಯ ಫಲಿತಾಂಶಗಳು:** GA ಬಂಡಲ್ ಅನ್ನು ಸ್ಥಾಪಿಸಿ, ಏಜೆಂಟ್‌ನ `azure.yaml`ಅನ್ನು ಪರಿಶೀಲಿಸಿ, ಸ್ಥಳೀಯ ಮತ್ತು ನಿಯೋಜಿತ ಪ್ರತಿಕ್ರಿಯೆಗಳನ್ನು ಹೋಲಿಸಿ, ಮೌಲ್ಯಮಾಪನ, CI/CD ಮತ್ತು ಸ್ವಚ್ಛಗೊಳಿಸುವಿಕೆಯ ಗಡಿಗಳನ್ನು ವಿವರಿಸಿ. ಏಜೆಂಟ್ ನಿಯೋಜನೆಯ ಹಂತ-ಹಂತದ ಮಾರ್ಗದರ್ಶನಕ್ಕಾಗಿ, ಇಲ್ಲಿಗೆ ಹೋಗಿ [ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್ ಮಾರ್ಗದರ್ಶಿ](#hosted-agent-walkthrough-ga). ಕೆಳಗಿನ ಸಂಪನ್ಮೂಲ ತುಣುಕುಗಳು ಇತರ ಏಕೀಕರಣ ಮಾದರಿಗಳನ್ನು ಒಳಗೊಂಡಿವೆ.

## ಪ್ರಮುಖ ಏಕೀಕರಣ ಮಾದರಿಗಳು

**ಉದಾಹರಣೆಗಳ ವ್ಯಾಪ್ತಿ:** ಕೆಳಗಿನ Bicep ಕೋಡ್ ಸಂಪೂರ್ಣವಾಗಿ ನಿಯೋಜಿಸಬಹುದಾದ ಟೆಂಪ್ಲೇಟ್ ಅಲ್ಲ; ಇದು ಉದಾಹರಣಾರ್ಥ ಸಂಪನ್ಮೂಲ ತುಣುಕುಗಳನ್ನು ಒಳಗೊಂಡಿದೆ. ಒಳಗೊಂಡಿರುವ ಟೆಂಪ್ಲೇಟ್ ಹೆಸರುಗಳು, `location`, ಉಲ್ಲೇಖಿತ ಸಂಪನ್ಮೂಲಗಳು, ಗುರುತುಗಳು, ಔಟ್‌ಪುಟ್‌ಗಳು ಮತ್ತು ಅಪ್ಲಿಕೇಶನ್ ಹೋಸ್ಟಿಂಗ್ ಅನ್ನು ವ್ಯಾಖ್ಯಾನಿಸಬೇಕು. ಕಾರ್ಯನಿರ್ವಹಿಸಬಹುದಾದ ಆರಂಭಿಕ ಮಾದರಿಗಾಗಿ ಲಿಂಕ್ ಮಾಡಲಾದ ಮಾದರಿಯನ್ನು ಬಳಸಿ. Bash ಉದಾಹರಣೆಗಳಿಗೆ ಪ್ರತ್ಯೇಕವಾಗಿ Azure CLI ದೃಢೀಕರಣ ಅಗತ್ಯವಿದೆ `azd auth login`.

### ಮಾದರಿ 1: Microsoft Foundry Models ಏಕೀಕರಣ

**ಬಳಕೆಯ ಸಂದರ್ಭ**: Microsoft Foundry ಯಲ್ಲಿನ Azure OpenAI ಮಾದರಿಗಳೊಂದಿಗೆ ಚಾಟ್ ಅಪ್ಲಿಕೇಶನ್‌ಗಳನ್ನು ನಿಯೋಜಿಸಿ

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

**ಮೂಲಸೌಕರ್ಯ (main.bicep):**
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

ಕರೆ ಮಾಡುವವರಿಗೆ ಲಗತ್ತಿಸಲಾದ ನಿರ್ವಹಿತ ಗುರುತು ಮತ್ತು `Cognitive Services OpenAI User` ಖಾತೆಯ ವ್ಯಾಪ್ತಿಯಲ್ಲಿ ಅಗತ್ಯವಿದೆ; ಕೀಗಳನ್ನು ನಿಷ್ಕ್ರಿಯಗೊಳಿಸುವುದರಿಂದ ಪ್ರವೇಶ ಸಿಗುವುದಿಲ್ಲ. ಪ್ರದೇಶ/ಮಾದರಿ/SKU ಲಭ್ಯತೆ ಮತ್ತು ಕೋಟಾವನ್ನು ನಿಯೋಜಿಸುವ ಮೊದಲು ಪರಿಶೀಲಿಸಿ.

### ಮಾದರಿ 2: AI Search + RAG ಏಕೀಕರಣ

**ಬಳಕೆಯ ಸಂದರ್ಭ**: ಮರುಪಡೆಯುವಿಕೆ-ವರ್ಧಿತ ಉತ್ಪಾದನೆ (RAG) ಅಪ್ಲಿಕೇಶನ್‌ಗಳನ್ನು ನಿಯೋಜಿಸಿ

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

ಇಲ್ಲ `Microsoft.Search/searchServices/dataConnections` ಈ ಏಕೀಕರಣಕ್ಕಾಗಿ ARM ಸಂಪನ್ಮೂಲವಿದೆ. ಬೆಂಬಲಿತ Search ಡೇಟಾ-ಪ್ಲೇನ್ APIಗಳ ಮೂಲಕ Search ಸೂಚ್ಯಂಕ, ಡೇಟಾ ಮೂಲ, ಸೂಚ್ಯಂಕಕಾರ/ಸ್ಕಿಲ್‌ಸೆಟ್ ಅಥವಾ ವೆಕ್ಟರೈಸರ್ ಅನ್ನು ಸಂರಚಿಸಿ. Search ಎಂಬೆಡಿಂಗ್ ಮಾದರಿಗೆ ಕರೆ ಮಾಡಿದರೆ, ಅದರ ನಿರ್ವಹಿತ ಗುರುತನ್ನು ಸಕ್ರಿಯಗೊಳಿಸಿ, ಸಂಬಂಧಿತ ಮಾದರಿ ಪಾತ್ರವನ್ನು ನೀಡಿ ಮತ್ತು ಅದರ ಎಂಬೆಡಿಂಗ್ ಸ್ಕಿಲ್ ಅನ್ನು ಸಂರಚಿಸಿ/ವೆಕ್ಟರೈಸರ್. ನೋಡಿ [ಏಕೀಕೃತ ವೆಕ್ಟರೈಸೇಶನ್](https://learn.microsoft.com/azure/search/vector-search-integrated-vectorization).

### ಮಾದರಿ 3: Document Intelligence ಏಕೀಕರಣ

**ಬಳಕೆಯ ಸಂದರ್ಭ**: ದಾಖಲೆ ಸಂಸ್ಕರಣೆ ಮತ್ತು ವಿಶ್ಲೇಷಣೆಯ ಕಾರ್ಯಪ್ರವಾಹಗಳು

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

## 🔧 ಸಂರಚನಾ ಮಾದರಿಗಳು

### ಪರಿಸರ ವೇರಿಯೇಬಲ್‌ಗಳ ಸೆಟಪ್

ದಾಖಲಿಸಲಾದ AZD ಸೆಟ್ಟಿಂಗ್‌ಗಳನ್ನು ಹೊರತುಪಡಿಸಿ, ಉದಾಹರಣೆಗೆ `AZURE_LOCATION`, ಇವು **ಕಸ್ಟಮ್ ಟೆಂಪ್ಲೇಟ್ ಇನ್‌ಪುಟ್ ಹೆಸರುಗಳು**. ಟೆಂಪ್ಲೇಟ್/ಅಪ್ಲಿಕೇಶನ್ ಅವುಗಳನ್ನು ಪ್ಯಾರಾಮೀಟರ್ ಮತ್ತು ಹೋಸ್ಟ್-ಪರಿಸರ ಮ್ಯಾಪಿಂಗ್‌ಗಳ ಮೂಲಕ ಬಳಸಿದಾಗ ಮಾತ್ರ ಇವು ಪರಿಣಾಮ ಬೀರುತ್ತವೆ. ಇದಕ್ಕಾಗಿ `azure-search-openai-demo`, ಅದರ ನಿಜವಾದ ಹೆಸರುಗಳಾದ `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY` ಮತ್ತು `AZURE_SEARCH_SERVICE_SKU` ಬಳಸಿ. ಮಾದರಿ ಸಾಮರ್ಥ್ಯವು ಖಾತೆಯ SKU ಅಲ್ಲ.

**ಉತ್ಪಾದನಾ ಸಂರಚನೆ:**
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

**ಅಭಿವೃದ್ಧಿ ಸಂರಚನೆ:**
```bash
# Cost-optimized settings for development
azd env set AZURE_OPENAI_CAPACITY 10
azd env set AZURE_SEARCH_SKU "basic"
azd env set AZURE_DOCUMENT_INTELLIGENCE_SKU "F0"  # Free tier
```

### Key Vault ಜೊತೆಗೆ ಸುರಕ್ಷಿತ ಸಂರಚನೆ

ಸ್ಥಳೀಯ ಕೀ ದೃಢೀಕರಣವನ್ನು ನಿಷ್ಕ್ರಿಯಗೊಳಿಸಿ Entra ID ಬಳಸುವುದು ಉತ್ತಮ. ಕೆಳಗಿನದು ಕೇವಲ **ಪಾರಂಪರಿಕ ಕೀ-ದೃಢೀಕರಣದ ಪರ್ಯಾಯ** ಕೀಗಳ ಅಗತ್ಯವಿರುವ ಅಪ್ಲಿಕೇಶನ್‌ಗಳಿಗಾಗಿ: ಇದಕ್ಕೆ ಕೀ ದೃಢೀಕರಣ ಸಕ್ರಿಯವಾಗಿರುವ ಖಾತೆ, ಅದರ ಹೋಸ್ಟ್‌ಗೆ ಲಗತ್ತಿಸಿದ ಅಪ್ಲಿಕೇಶನ್ ಗುರುತು ಮತ್ತು ಕಾರ್ಯನಿರ್ವಹಿಸುವ Key Vault ಪ್ರವೇಶ ಅಗತ್ಯ/ನೆಟ್‌ವರ್ಕಿಂಗ್. ಕೀ ಮರುಪಡೆಯುವಿಕೆಯನ್ನು `disableLocalAuth: true` ಜೊತೆಗೆ ಸೇರಿಸಿ, ಕೀ-ಆಧಾರಿತ ಕರೆಗಳು ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತವೆ ಎಂದು ನಿರೀಕ್ಷಿಸಬೇಡಿ.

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

## ನಿಯೋಜನೆ ಕಾರ್ಯಪ್ರವಾಹಗಳು

### Foundry ಗಾಗಿ AZD ವಿಸ್ತರಣೆಗಳು

GA ಕಾರ್ಯಪ್ರವಾಹಕ್ಕಾಗಿ, ಪ್ರತ್ಯೇಕವಾಗಿ ಪ್ರಮುಖ ವಿಸ್ತರಣೆಗಳನ್ನು ಜೋಡಿಸುವ ಬದಲು `microsoft.foundry` ಬಂಡಲ್ ಅನ್ನು ಸ್ಥಾಪಿಸಿ:

```bash
# Check the core CLI, then sign in and install the GA bundle
azd version
azd auth login
azd ext install microsoft.foundry

# Verify installation and update the bundle when needed
azd ext list --installed
azd ext upgrade microsoft.foundry
```

ಬಂಡಲ್ ಏಜೆಂಟ್‌ಗಳು, ಸಂಪರ್ಕಗಳು, ಇನ್‌ಸ್ಪೆಕ್ಟರ್, ಪ್ರಾಜೆಕ್ಟ್‌ಗಳು, ರೂಟೀನ್‌ಗಳು, ಸ್ಕಿಲ್‌ಗಳು ಮತ್ತು ಟೂಲ್‌ಬಾಕ್ಸ್‌ಗಳನ್ನು ಸ್ಥಾಪಿಸುತ್ತದೆ. ಇದು `microsoft.foundry` ಕಮಾಂಡ್ ಗುಂಪನ್ನು ಸೇರಿಸುವುದಿಲ್ಲ. ಅಗತ್ಯವಿದ್ದಾಗ ಮೌಲ್ಯಮಾಪನಗಳು, ಡೇಟಾಸೆಟ್‌ಗಳು, ಫೈನ್-ಟ್ಯೂನಿಂಗ್ ಮತ್ತು ಕಸ್ಟಮ್ ಮಾದರಿಗಳನ್ನು ಪ್ರತ್ಯೇಕವಾಗಿ ಸ್ಥಾಪಿಸಲಾಗುತ್ತದೆ. ನೋಡಿ [ವಿಸ್ತರಣೆ ಪ್ಯಾಕೇಜಿಂಗ್ ಉಲ್ಲೇಖ](https://learn.microsoft.com/azure/foundry/agents/how-to/install-cli-foundry-extensions).

### ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್ ಮಾರ್ಗದರ್ಶನ (GA)

ಒಂದು **ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್** Foundry ನಿರ್ವಹಿಸುವ ಕಂಪ್ಯೂಟ್‌ನಲ್ಲಿ ನಿಮ್ಮ ಏಜೆಂಟ್ ಕೋಡ್ ಅನ್ನು ಚಲಾಯಿಸುತ್ತದೆ. ಈ ಅಭ್ಯಾಸದಲ್ಲಿ ಮೂಲಭೂತ Python Agent Framework Responses API ಯ ಮೇಲ್ದರ್ಜೆಯ ಮಾದರಿಯನ್ನು ಬಳಸಲಾಗುತ್ತದೆ; ಇತರ ಪಾಠಗಳಲ್ಲಿರುವ ಹಳೆಯ Agent Service SDK ತುಣುಕುಗಳನ್ನು ಬಳಸುವುದಿಲ್ಲ.

#### 1. ಸಿದ್ಧಪಡಿಸಿ ಮತ್ತು ಆರಂಭಿಸಿ

ಈ ಕೋರ್ಸ್ ಚೆಕ್‌ಔಟ್‌ನ ಹೊರಗಿನ ಖಾಲಿ ಡೈರೆಕ್ಟರಿಯನ್ನು ಬಳಸಿ. Python 3.13 ಅಥವಾ ನಂತರದ ಆವೃತ್ತಿ ಮತ್ತು ಪ್ರಸ್ತುತ [uv ಬಿಡುಗಡೆ](https://docs.astral.sh/uv/getting-started/installation/)ಅನ್ನು ಸ್ಥಾಪಿಸಿ. ಸ್ವತಂತ್ರ uv ಸ್ಥಾಪನೆಗಳು ಇದನ್ನು ಬಳಸಬಹುದು `uv self update`. ಪರಿಶೀಲಿಸಿ [ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್ ಅನುಮತಿಗಳು](https://learn.microsoft.com/azure/foundry/agents/concepts/hosted-agent-permissions)ಮತ್ತು ಸಂಪನ್ಮೂಲಗಳನ್ನು ಒದಗಿಸುವ ಮೊದಲು ನಿಮ್ಮ ಚಂದಾದಾರಿಕೆ ಮತ್ತು ಪ್ರದೇಶದಲ್ಲಿ ಮಾದರಿ ಲಭ್ಯತೆ ಹಾಗೂ ಕೋಟಾವನ್ನು ಪರಿಶೀಲಿಸಿ. Azure ಸಂಪನ್ಮೂಲಗಳು ಮತ್ತು ಸ್ಥಳೀಯ ಮಾದರಿ ಕರೆಗಳಿಗೆ ಶುಲ್ಕ ವಿಧಿಸಲಾಗುತ್ತದೆ.

ಮೇಲಿನ `azd auth login` ಮತ್ತು ಬಂಡಲ್ ಸ್ಥಾಪನೆಯನ್ನು ಪೂರ್ಣಗೊಳಿಸಿ. ಸ್ಥಳೀಯ ಮಾದರಿ ಕೋಡ್ ಬಳಸುತ್ತದೆ `DefaultAzureCredential`; Azure CLI ರುಜುವಾತುಗಳನ್ನು ಬಳಸುತ್ತಿದ್ದರೆ, ಇದರೊಂದಿಗೆ ಸೈನ್ ಇನ್ ಮಾಡಿ `az login` AZD ಬಳಸುವ ಅದೇ ಖಾತೆ ಮತ್ತು ಟೆನೆಂಟ್ ಬಳಸಿ. AZD ಸೈನ್-ಇನ್ ಮಾಡಿದ ಮಾತ್ರಕ್ಕೆ Azure CLI ಸೈನ್-ಇನ್ ಆಗುವುದಿಲ್ಲ.

Bash ಅಥವಾ PowerShell ನಲ್ಲಿ ಈ ಒಂದೇ ಸಾಲಿನ ಆಜ್ಞೆಯನ್ನು ಚಲಾಯಿಸಿ:

```text
azd ai agent init --template https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml --deploy-mode code --src .
```

ಹೊಸ ಅಥವಾ ಈಗಿರುವ Foundry ಪ್ರಾಜೆಕ್ಟ್ ಹಾಗೂ ಉದ್ದೇಶಿತ ಚಂದಾದಾರಿಕೆ ಮತ್ತು ಪ್ರದೇಶವನ್ನು ಆಯ್ಕೆಮಾಡಿ. ಮಾದರಿ ನಿಯೋಜನೆಯನ್ನು ಮರುಬಳಸಲು, ಆರಂಭಿಸುವ ಆಜ್ಞೆಗೆ ಇದನ್ನು ಸೇರಿಸಿ `--model-deployment <existing-deployment-name>` ಆರಂಭಿಸುವ ಆಜ್ಞೆಗೆ **ಚಲಾಯಿಸುವ ಮೊದಲು**, ಮತ್ತು ಈಗಿರುವ ಪ್ರಾಜೆಕ್ಟ್ ಆಯ್ಕೆಮಾಡಿ. ರಚಿಸಿದ `azure.yaml` ಹೊಂದಿರುವ ಡೈರೆಕ್ಟರಿಯಲ್ಲೇ ಉಳಿದು, ಉಳಿದ ಆಜ್ಞೆಗಳನ್ನು ಚಲಾಯಿಸಿ.

#### 2. ನಿಯೋಜನೆ ವ್ಯಾಖ್ಯಾನವನ್ನು ಪರಿಶೀಲಿಸಿ

ತೆರೆಯಿರಿ `azure.yaml` ಮತ್ತು ಈ ಸೆಟ್ಟಿಂಗ್‌ಗಳನ್ನು ಇಲ್ಲಿ ಹುಡುಕಿ [ಮೇಲ್ದರ್ಜೆಯ ಮಾದರಿ](https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml):

| ಸೆಟ್ಟಿಂಗ್ | ಪರಿಶೀಲಿಸಬೇಕಾದದ್ದು |
|---------|---------------|
| `host: azure.ai.project` ಮತ್ತು `deployments` | ಉದ್ದೇಶಿತ Foundry ಪ್ರಾಜೆಕ್ಟ್ ಮತ್ತು ಮಾದರಿ ಹೆಸರು, ಆವೃತ್ತಿ, ನಿಯೋಜನೆ SKU ಹಾಗೂ ಸಾಮರ್ಥ್ಯ |
| `host: azure.ai.agent` ಮತ್ತು `project` | ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್ ಮತ್ತು ಅದರ ಮೂಲ ಕೋಡ್ ಇರುವ ಡೈರೆಕ್ಟರಿ |
| `codeConfiguration` | Python ರನ್‌ಟೈಮ್ ಮತ್ತು ಪ್ರವೇಶ ಬಿಂದು; ಪರಿಶೀಲಿಸಿದ ಮಾದರಿ ಇದನ್ನು ಬಳಸುತ್ತದೆ `python_3_13` ಮತ್ತು `main.py` |
| `uses` | Foundry ಪ್ರಾಜೆಕ್ಟ್ ಸೇವೆಯ ಮೇಲಿನ ಅವಲಂಬನೆ |
| `container.resources` | ಕೋಡ್ ಅನ್ನು ದೂರದಿಂದ ನಿರ್ಮಿಸಿದರೂ CPU ಮತ್ತು ಮೆಮೊರಿ ಹಂಚಿಕೆ |
| `env` | ಮಾದರಿ ನಿಯೋಜನೆ ಮ್ಯಾಪಿಂಗ್ ಮತ್ತು `PYTHONNOUSERSITE: "1"` ಬಳಕೆದಾರ-ಸೈಟ್ ಪ್ಯಾಕೇಜ್ ಲೋಡಿಂಗ್ ನಿಷ್ಕ್ರಿಯಗೊಳಿಸಲು |
| `infra.provider` | `microsoft.foundry`, ಇದು ಅಗತ್ಯ ಮೂಲಸೌಕರ್ಯವನ್ನು ಸೃಷ್ಟಿಸುತ್ತದೆ |

ಪರಿಶೀಲಿಸಿದ `azure.yaml` ಮತ್ತು ಏಜೆಂಟ್ ಕೋಡ್ ಅನ್ನು ಒಟ್ಟಿಗೆ ಕಮಿಟ್ ಮಾಡಿ. ಆರಂಭಿಸಲು ಕೈಯಾರೆ ಬರೆದ ಮೂಲಸೌಕರ್ಯ ಅಗತ್ಯವಿಲ್ಲ; ಸಂಪಾದಿಸಬಹುದಾದ ಒದಗಿಸುವಿಕೆ ಫೈಲ್‌ಗಳು ಬೇಕಾದಾಗ, ಇದನ್ನು ಅನುಸರಿಸಿ [ಮೂಲಸೌಕರ್ಯ ಹೊರತೆಗೆಯುವಿಕೆ](https://learn.microsoft.com/azure/foundry/agents/concepts/cli-infrastructure) Bicep ಅಥವಾ Terraform ಗಾಗಿ, ಮತ್ತು ಬಳಸುವುದನ್ನು ಮುಂದುವರಿಸಿ `azd provision`. ರುಜುವಾತುಗಳು ಅಥವಾ `.azure/` ಪರಿಸರ ಸ್ಥಿತಿಯನ್ನು ಕಮಿಟ್ ಮಾಡಬೇಡಿ.

#### 3. ಸಂಪನ್ಮೂಲ ಒದಗಿಸಿ ಮತ್ತು ಸ್ಥಳೀಯವಾಗಿ ಪರೀಕ್ಷಿಸಿ

```bash
azd provision
azd ai agent run
```

ಸಂಪನ್ಮೂಲ ಒದಗಿಸುವಾಗ ಕಾಣೆಯಾಗಿರುವ ಮಾದರಿ ನಿಯೋಜನೆಗಳನ್ನು ರಚಿಸಬಹುದು **ಮರುಬಳಸಿದ ಪ್ರಾಜೆಕ್ಟ್‌ನಲ್ಲಿಯೂ ಸಹ**. ಮಾದರಿ ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸಿ, Global Standard ಅಥವಾ Data Zone Standard ನಂತಹ ಲಭ್ಯವಿರುವ ಆನ್‌ಲೈನ್ ನಿಯೋಜನೆ ಪ್ರಕಾರವನ್ನು ಆಯ್ಕೆಮಾಡಿ; ಕೋಟಾ ಮತ್ತು ಪ್ರಾದೇಶಿಕ ಬೆಂಬಲ ಬದಲಾಗುತ್ತದೆ.

ಸ್ಥಳೀಯ ರನ್ ಅವಲಂಬನೆಗಳನ್ನು ಸಿದ್ಧಪಡಿಸಿ ತೆರೆಯುತ್ತದೆ **Agent Inspector**, ಅಲ್ಲಿ ನೀವು ವಿನಂತಿಗಳು, ಪ್ರತಿಕ್ರಿಯೆಗಳು ಮತ್ತು ಉಪಕರಣಗಳ/ಮಾದರಿ ಚಟುವಟಿಕೆಯನ್ನು ಪರಿಶೀಲಿಸಬಹುದು. ಅದನ್ನು ಚಾಲನೆಯಲ್ಲಿರಿಸಿ, ಅದೇ ಪ್ರಾಜೆಕ್ಟ್ ಡೈರೆಕ್ಟರಿಯಲ್ಲಿ ಎರಡನೇ ಟರ್ಮಿನಲ್ ತೆರೆಯಿರಿ:

```bash
azd ai agent invoke --local "Explain one benefit of keeping agent deployment settings with application code."
```

**ಪರಿಶೀಲನಾ ಹಂತ:** ಸಂಬಂಧಿತ ಪ್ರತಿಕ್ರಿಯೆ ದೊರೆಯುತ್ತದೆ ಮತ್ತು ಸಂಬಂಧಿತ ಸ್ಥಳೀಯ ಚಟುವಟಿಕೆಯನ್ನು ಪರಿಶೀಲಿಸಬಹುದು ಎಂಬುದನ್ನು ಖಚಿತಪಡಿಸಿ. ಸ್ಥಳೀಯವಾಗಿ ಚಲಾಯಿಸಿದರೂ ನಿಮ್ಮ Azure ಮಾದರಿ ನಿಯೋಜನೆಗೆ ಕರೆ ಮಾಡಲಾಗುತ್ತದೆ; ಇದು ಆಫ್‌ಲೈನ್ ಅಥವಾ ಉಚಿತ ಪರೀಕ್ಷೆಯಲ್ಲ. ಕೃತಕ ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಬಳಸಿ ಮತ್ತು Inspector ಔಟ್‌ಪುಟ್‌ನಲ್ಲಿ ರಹಸ್ಯಗಳು ಅಥವಾ ಸೂಕ್ಷ್ಮ ಡೇಟಾವನ್ನು ಬಹಿರಂಗಪಡಿಸಬೇಡಿ.

#### 4. ನಿಯೋಜಿಸಿ ಮತ್ತು ಹೋಲಿಸಿ

ಮುಗಿದ ಬಳಿಕ Ctrl+C ಒತ್ತಿ ಸ್ಥಳೀಯ ರನ್ ನಿಲ್ಲಿಸಿ. ದೂರಸ್ಥವಾಗಿ ಕಾರ್ಯಗತಗೊಳಿಸುವ ಮೊದಲು, ಪ್ರಾಜೆಕ್ಟ್‌ನ [Application Insights ಸಂಪರ್ಕ ಮತ್ತು ಟ್ರೇಸ್ ಓದುವ ಪ್ರವೇಶವನ್ನು](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources#connect-application-insights-for-agent-tracing).

```bash
azd deploy
azd ai agent invoke "Explain one benefit of keeping agent deployment settings with application code."
```

ಕೋಡ್ ನಿಯೋಜನೆ ಕ್ರಮದಲ್ಲಿ, AZD ಮೂಲ ಕೋಡ್ ಅನ್ನು ದೂರಸ್ಥ Foundry ಬಿಲ್ಡ್‌ಗಾಗಿ ಅಪ್‌ಲೋಡ್ ಮಾಡುತ್ತದೆ; ಈ ಮಾರ್ಗಕ್ಕೆ ಸ್ಥಳೀಯ ಕಂಟೇನರ್ ಬಿಲ್ಡ್ ಅಗತ್ಯವಿಲ್ಲ. ನಿಯೋಜನೆಯ ಔಟ್‌ಪುಟ್ ಪ್ಲೇಗ್ರೌಂಡ್ ಮತ್ತು ಎಂಡ್‌ಪಾಯಿಂಟ್ ಲಿಂಕ್‌ಗಳನ್ನು ಒದಗಿಸುತ್ತದೆ. ನಿಯೋಜಿತ ಏಜೆಂಟ್‌ನಿಂದ ಪ್ರತಿಕ್ರಿಯೆ ಮತ್ತು ಅದರ ಕ್ಲೌಡ್ ಟ್ರೇಸ್ ಪರಿಶೀಲಿಸಿ; ಸ್ಥಳೀಯ ಇನ್‌ಸ್ಪೆಕ್ಟರ್ ಘಟನೆಗಳು ಮಾತ್ರ ಕ್ಲೌಡ್ ಟ್ರೇಸಿಂಗ್ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ ಎಂದು ಸಾಬೀತುಪಡಿಸುವುದಿಲ್ಲ.

ಮುಂದಿನ ಬದಲಾವಣೆಗಳಿಗಾಗಿ, ಬೆಂಬಲಿತ ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್ ಸಂರಚನೆಯನ್ನು ಇದರೊಂದಿಗೆ ಪರಿಶೀಲಿಸಿ `azd deploy --preview`. ಇದರೊಂದಿಗೆ ಲಾಗ್‌ಗಳನ್ನು ಸ್ಟ್ರೀಮ್ ಮಾಡಿ `azd ai agent monitor --follow`, ಅಥವಾ ಸೆಟಪ್ ಮತ್ತು ಪ್ರವೇಶ ಸಮಸ್ಯೆಗಳನ್ನು ಇದರೊಂದಿಗೆ ಪತ್ತೆಹಚ್ಚಿ `azd ai agent doctor`. ನಿಯೋಜನೆ ಪೂರ್ವವೀಕ್ಷಣೆ ಸಂಪೂರ್ಣ ಮೂಲಸೌಕರ್ಯ ಅಥವಾ ಭದ್ರತಾ ಪರಿಶೀಲನೆಯಲ್ಲ.

#### 5. ಪುನರಾವರ್ತಿಸಬಹುದಾದ ಗುಣಮಟ್ಟ ಪರಿಶೀಲನೆ ಸೇರಿಸಿ

ಪ್ರತ್ಯೇಕವಾಗಿ ಬಿಡುಗಡೆಗೊಂಡ ಮೌಲ್ಯಮಾಪನ ವಿಸ್ತರಣೆಯನ್ನು ಸ್ಥಾಪಿಸಿ, ನಂತರ ಕರಡು ಪರೀಕ್ಷಾ ಸಂಪನ್ಮೂಲಗಳನ್ನು ರಚಿಸಿ:

```bash
azd ext install azure.ai.evaluations
azd ai eval generate
```

ಏಜೆಂಟ್‌ನ ಉದ್ದೇಶಿತ ನಡವಳಿಕೆಯನ್ನು ವಿವರಿಸಿ ಮತ್ತು ಆಯ್ಕೆಮಾಡಿ **ಡೇಟಾಸೆಟ್ ಮತ್ತು ಮೌಲ್ಯಮಾಪಕ**, ನಂತರ **ಆನ್ ಮಾಡಿ**. ಮೌಲ್ಯಮಾಪನವನ್ನು ಸಂರಚಿಸುವ ಮೊದಲು, ಬೆಂಬಲವಿಲ್ಲದ ಪ್ರಶ್ನೆಯ ಪ್ರಕರಣವನ್ನೂ ಒಳಗೊಂಡಂತೆ ರಚಿಸಿದ ಪ್ರಕರಣಗಳು ಮತ್ತು ಶ್ರೇಯಾಂಕ ಮಾನದಂಡವನ್ನು ಪರಿಶೀಲಿಸಿ ಮತ್ತು ಸಂಪಾದಿಸಿ:

```bash
azd ai eval init --name quality
```

ಪರಿಶೀಲಿಸಿದ ಡೇಟಾಸೆಟ್ ಮತ್ತು ಶ್ರೇಯಾಂಕ ಮಾನದಂಡವನ್ನು ಆಯ್ಕೆಮಾಡಿ, ನ್ಯಾಯನಿರ್ಣಾಯಕ ಮಾದರಿ ನಿಯೋಜನೆಯನ್ನು ಖಚಿತಪಡಿಸಿ. ಪರಿಶೀಲಿಸಿ `evals/azure.eval.yaml` ಮತ್ತು ಅದರ ಮೌಲ್ಯಮಾಪನ-ಸೇವೆಯ ಉಲ್ಲೇಖವನ್ನು `azure.yaml`ನಲ್ಲಿ, ನಂತರ ಸಂಪನ್ಮೂಲಗಳನ್ನು ನೋಂದಾಯಿಸಿ ಮತ್ತು ಕಾರ್ಯಗತಗೊಳಿಸಿ:

```bash
azd up
azd ai eval run start --eval quality
```

ಅಂಕಗಳು ಹಾಗೂ ವಿಫಲ ಅಥವಾ ದೋಷಗೊಂಡ ಪ್ರಕರಣಗಳನ್ನು ಪರಿಶೀಲಿಸಿ; ಮೌಲ್ಯಮಾಪನ ಪೂರ್ಣಗೊಂಡಿದೆ ಎಂದ ಮಾತ್ರಕ್ಕೆ ಗುಣಮಟ್ಟದಲ್ಲಿ ಉತ್ತೀರ್ಣವಾಗಿದೆ ಎಂದರ್ಥವಲ್ಲ. ರಚನೆ ಮತ್ತು ಅಂಕ ನೀಡುವಿಕೆಗೆ ಮಾದರಿ ಶುಲ್ಕವೂ ವಿಧಿಸಲಾಗುತ್ತದೆ. ತಂಡದವರು ಬದಲಾವಣೆಗಳನ್ನು ಹೋಲಿಸಲು ರಹಸ್ಯವಲ್ಲದ ಸಂರಚನೆ, ಡೇಟಾಸೆಟ್‌ಗಳು ಮತ್ತು ಶ್ರೇಯಾಂಕ ಮಾನದಂಡಗಳನ್ನು ಕಮಿಟ್ ಮಾಡಿ. `azd ai agent optimize` ಹೊಂದಾಣಿಕೆಯಾಗುವ ಮೌಲ್ಯಮಾಪನವನ್ನು ಮೂಲಮಾನದಂತೆ ಮರುಬಳಸಬಹುದು, ಆದರೆ ಒಂದನ್ನು ಸ್ಪಷ್ಟವಾಗಿ ನಿಯೋಜಿಸುವ ಮೊದಲು ಅಭ್ಯರ್ಥಿಗಳನ್ನು ಪರಿಶೀಲಿಸಿ. ನೋಡಿ [ಗುಣಮಟ್ಟದ ಗೇಟ್‌ಗಳು ಮತ್ತು ವರ್ಗಾವಣೆ](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) ಹಳೆಯ ಪ್ರಾಜೆಕ್ಟ್‌ಗಳು ಮತ್ತು CI ಗಾಗಿ.

#### 6. CI ಯಲ್ಲಿ ಕಾರ್ಯಪ್ರವಾಹವನ್ನು ಮರುಬಳಸಿ/CD

ಯಶಸ್ವಿಯಾದ ನಂತರ `azd up`, ಚಲಾಯಿಸಿ `azd pipeline config` ಮತ್ತು ರಚಿಸಿದ GitHub Actions ಅಥವಾ Azure DevOps ಕಾರ್ಯಪ್ರವಾಹವನ್ನು ಪರಿಶೀಲಿಸಿ. ರನ್ನರ್‌ನಲ್ಲಿ ಸ್ಥಾಪಿಸಿ `microsoft.foundry` , ಮತ್ತು ಮೌಲ್ಯಮಾಪನಗಳನ್ನು ಚಲಾಯಿಸುತ್ತಿದ್ದರೆ `azure.ai.evaluations` . ರಚಿಸಿದ ಚೆಕ್‌ಔಟ್, ಸೈನ್-ಇನ್ ಮತ್ತು ಪರಿಸರ ಸೆಟ್ಟಿಂಗ್‌ಗಳನ್ನು ಉಳಿಸಿಕೊಳ್ಳಿ; ಸ್ಥಾಪನೆಯೊಂದರಿಂದಲೇ ಪೈಪ್‌ಲೈನ್‌ಗೆ ದೃಢೀಕರಣ ದೊರೆಯುವುದಿಲ್ಲ.

ಪ್ರತಿ ಹಂತಕ್ಕೂ ಪ್ರತ್ಯೇಕ AZD ಪರಿಸರ ಬಳಸಿ, ಪೈಪ್‌ಲೈನ್ ಗುರುತಿಗೆ ಅಗತ್ಯ ಸಂಪನ್ಮೂಲ ಮತ್ತು Foundry ಅನುಮತಿಗಳನ್ನು ನೀಡಿ, ಮತ್ತು ರುಜುವಾತುಗಳನ್ನು ಪೈಪ್‌ಲೈನ್ ಸೀಕ್ರೆಟ್‌ಗಳಲ್ಲಿ ಇರಿಸಿ ಅಥವಾ ಫೆಡರೇಟೆಡ್ ಗುರುತನ್ನು ಬಳಸಿ. ಮೌಲ್ಯಮಾಪನ ಸಂಪನ್ಮೂಲಗಳನ್ನು ಕಮಿಟ್ ಮಾಡಿ, ಉಲ್ಲೇಖಿತ ಡೇಟಾಸೆಟ್‌ಗಳು/ಮೌಲ್ಯಮಾಪಕರನ್ನು ಗುರುತು ಪ್ರವೇಶಿಸಬಹುದೆಂದು ಖಚಿತಪಡಿಸಿ. ನೋಡಿ [ಕೋರ್ಸ್ ಪೈಪ್‌ಲೈನ್ ಉದಾಹರಣೆ](../chapter-08-production/production-ai-practices.md#cicd-pipeline-configuration) ಮತ್ತು [Foundry CI/CD ಮಾರ್ಗದರ್ಶಿ](https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli).

#### 7. ಉದ್ದೇಶಪೂರ್ವಕವಾಗಿ ಸ್ವಚ್ಛಗೊಳಿಸಿ

ಇದಕ್ಕಾಗಿ **ಈ ಪರಿಸರದಿಂದ ರಚಿಸಲಾದ ಹೊಸ ಪ್ರಾಜೆಕ್ಟ್**, ಇವುಗಳೊಂದಿಗೆ ಪಟ್ಟಿ ಮಾಡಿರುವ ಸಂಪನ್ಮೂಲಗಳನ್ನು ಪರಿಶೀಲಿಸಿ `azd down` ಖಚಿತಪಡಿಸುವ ಮೊದಲು: ಇದು ಸಂಪನ್ಮೂಲ ಗುಂಪನ್ನು ಮತ್ತು ಅದರಲ್ಲಿರುವ ಎಲ್ಲವನ್ನೂ ಅಳಿಸುತ್ತದೆ.

ಇದಕ್ಕಾಗಿ **ಮರುಬಳಸಿದ ಪ್ರಾಜೆಕ್ಟ್**, `azd down` ಪ್ರಾಜೆಕ್ಟ್, ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್ ಮತ್ತು ಇತರ ಸಂಪನ್ಮೂಲಗಳನ್ನು ಹಾಗೆಯೇ ಉಳಿಸುತ್ತದೆ. ಇದರ ಮೂಲಕ ನಿಮ್ಮ ಮಾಲೀಕತ್ವದ, ಅಗತ್ಯವಿಲ್ಲದ ಸಂಪನ್ಮೂಲಗಳನ್ನು ಮಾತ್ರ ತೆಗೆದುಹಾಕಿ [ತ್ವರಿತ ಪ್ರಾರಂಭದ ಸ್ವಚ್ಛಗೊಳಿಸುವ ಮಾರ್ಗದರ್ಶನ](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources); ಒಂದು ಅಭ್ಯಾಸದ ಸ್ವಚ್ಛತೆಗೆ ಹಂಚಿಕೆಯ ಸಂಪನ್ಮೂಲ ಗುಂಪನ್ನು ಅಳಿಸಬೇಡಿ.

**ಪೂರ್ಣಗೊಳಿಸುವಿಕೆ ಪರಿಶೀಲನೆ:** ಸ್ಥಳೀಯ ಮತ್ತು ಕ್ಲೌಡ್ ನಡವಳಿಕೆಯನ್ನು ಯಾವ ಸೆಟ್ಟಿಂಗ್‌ಗಳು ನಿಯಂತ್ರಿಸುತ್ತವೆ ಎಂಬುದನ್ನು ವಿವರಿಸಿ, ಸ್ಥಳೀಯ ಮತ್ತು ನಿಯೋಜಿತ ಪ್ರತಿಕ್ರಿಯೆಗಳನ್ನು ತೋರಿಸಿ, ಮೌಲ್ಯಮಾಪನ ಫಲಿತಾಂಶವನ್ನು ಪರಿಶೀಲಿಸಿ, ಮತ್ತು ಸ್ವಚ್ಛಗೊಳಿಸಿದ ನಂತರ ಯಾವ ಸಂಪನ್ಮೂಲಗಳು ಉಳಿಯುತ್ತವೆ ಎಂದು ಗುರುತಿಸಿ.

### ಐಚ್ಛಿಕ: Microsoft Foundry Skill ಬಳಸಿ ಮೂಲ ರಚಿಸಿ

ಸ್ಥಾಪಿಸಿ [Microsoft Foundry Skill](https://learn.microsoft.com/azure/foundry/how-to/develop/use-microsoft-foundry-skill) ನಿಮ್ಮ ಕೋಡಿಂಗ್ ಏಜೆಂಟ್ ಹೋಸ್ಟ್‌ಗಾಗಿ, ನಂತರ ಪ್ರತ್ಯೇಕ ಖಾಲಿ ಫೋಲ್ಡರ್ ತೆರೆಯಿರಿ. ಕೋಡ್ ನಿಯೋಜನೆ ಕ್ರಮದಲ್ಲಿ ಮೂಲಭೂತ Python Agent Framework Responses API ಮಾದರಿಯನ್ನು ಮೂಲಸೌಕರ್ಯ ರೂಪಿಸಲು, ರಚಿಸಲಾದ `azure.yaml`ಅನ್ನು ವಿವರಿಸಲು ಮತ್ತು ಚಂದಾದಾರಿಕೆ, ಪ್ರದೇಶ, ಪ್ರಾಜೆಕ್ಟ್ ಹಾಗೂ ಮಾದರಿ ನಿಯೋಜನೆಯನ್ನು ಸೂಚಿಸಲು ಕೇಳಿ. ಅನುಮೋದನೆ ಅಗತ್ಯವಿರಲಿ **Azure ಸಂಪನ್ಮೂಲಗಳನ್ನು ರಚಿಸುವ ಮೊದಲು**, ಸ್ಥಳೀಯ ಪರೀಕ್ಷೆಯನ್ನು ಕೇಳಿ, ಮತ್ತು ನಿಯೋಜಿಸುವುದನ್ನು ನಿಲ್ಲಿಸಿ. ಅದರ ಔಟ್‌ಪುಟ್ ಪರಿಶೀಲಿಸಿ, ಸಿದ್ಧವಾದಾಗ ಮಾತ್ರ ಮೇಲಿನ ನಿಯೋಜನೆ ಹಂತಗಳನ್ನು ಮುಂದುವರಿಸಿ.

ಅಸ್ತಿತ್ವದಲ್ಲಿರುವ ಯೋಜನೆಗಳಿಗಾಗಿ, `--template`/`-t` ಬಳಕೆಯಲ್ಲಿಲ್ಲದ `--manifest`/`-m` ಬರವಣಿಗೆಯ ರೂಪವನ್ನು ಬದಲಿಸುತ್ತದೆ; ಫ್ಲ್ಯಾಗ್ ಬದಲಾಯಿಸುವುದರಿಂದ ಹಳೆಯ ಮ್ಯಾನಿಫೆಸ್ಟ್‌ಗಳು ಅಥವಾ ಒಳಗಿರುವ ಏಜೆಂಟ್ ಕಾನ್ಫಿಗರೇಶನ್‌ಗಳು ಸ್ಥಳಾಂತರಗೊಳ್ಳುವುದಿಲ್ಲ. ನೋಡಿ [AI CLI ಉಲ್ಲೇಖ](../chapter-08-production/production-ai-practices.md#initializing-agent-projects-with-azd-ai-agent-init).

### ಏಕ ಆಜ್ಞೆಯ ನಿಯೋಜನೆ

```bash
# Deploy everything with one command
azd up

# Or deploy incrementally
azd provision  # Infrastructure only
azd deploy     # Application only

# For long-running AI app deployments in azd 1.23.11+
azd deploy --timeout 1800
```

### ಪರಿಸರ-ನಿರ್ದಿಷ್ಟ ನಿಯೋಜನೆಗಳು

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

## ಮೇಲ್ವಿಚಾರಣೆ ಮತ್ತು ಗಮನಾರ್ಹತೆ

### Application Insights ಏಕೀಕರಣ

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

ಇದು Insights ಸಂಪನ್ಮೂಲವನ್ನು ಒದಗಿಸುತ್ತದೆ; ಟೆಲಿಮೆಟ್ರಿ ಇನ್‌ಸ್ಟ್ರುಮೆಂಟೇಶನ್‌ ಅಲ್ಲ. ನಿಮ್ಮ ಅಪ್ಲಿಕೇಶನ್ ಹೊರಹೋಗುವ ಮಾದರಿ-ಕರೆ ಸ್ಪ್ಯಾನ್‌ಗಳನ್ನು ಕಳುಹಿಸಿದ ಬಳಿಕ, Application Insights Logs‌ನಲ್ಲಿ ಈ ಉದಾಹರಣಾತ್ಮಕ ಕ್ವೆರಿಯನ್ನು ಚಲಾಯಿಸಿ (ಫಿಲ್ಟರ್ ಅನ್ನು ನಿಮ್ಮ ನಿಜವಾದ ಸ್ಪ್ಯಾನ್ ಹೆಸರುಗಳಿಗೆ ಹೊಂದಿಸಿ):

```kusto
dependencies
| where target contains "openai"
| summarize RequestCount = count(), AvgDuration = avg(duration),
    SuccessRate = countif(success == true) * 100.0 / count()
  by bin(timestamp, 5m)
```

### ವೆಚ್ಚ ಮೇಲ್ವಿಚಾರಣೆ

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

ನಿಜವಾದ ಸ್ವೀಕರಿಸುವವರನ್ನು ಬಳಸಿ, ಬಿಲ್ಲಿಂಗ್-ಸ್ಕೋಪ್ ಅನುಮತಿಗಳನ್ನು ಪರಿಶೀಲಿಸಿ. ಬಜೆಟ್ ಎಚ್ಚರಿಕೆಗಳನ್ನು ಕಳುಹಿಸುತ್ತದೆ; ಅದು ವೆಚ್ಚದ ಮಿತಿಯಲ್ಲ.

## 🔐 ಭದ್ರತೆಯ ಉತ್ತಮ ಅಭ್ಯಾಸಗಳು

### ನಿರ್ವಹಿತ ಗುರುತಿನ ಕಾನ್ಫಿಗರೇಶನ್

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

### ನೆಟ್‌ವರ್ಕ್ ಭದ್ರತೆ

ಈ ಎಂಡ್‌ಪಾಯಿಂಟ್ ತುಣುಕಿಗೆ ಖಾಸಗಿ DNS ವಲಯದ/ಗುಂಪು, VNet ಲಿಂಕ್‌ಗಳು, ಅಪ್ಲಿಕೇಶನ್ VNet ಸಂಪರ್ಕ ಮತ್ತು ಸ್ಪಷ್ಟ ಸಾರ್ವಜನಿಕ-ಪ್ರವೇಶ ನೀತಿಯೂ ಅಗತ್ಯ. ಖಾಸಗಿ ಎಂಡ್‌ಪಾಯಿಂಟ್ ರಚಿಸುವುದರಿಂದ ಮಾತ್ರ ಸಾರ್ವಜನಿಕ ಪ್ರವೇಶ ನಿಷ್ಕ್ರಿಯವಾಗುವುದಿಲ್ಲ.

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

## ಕಾರ್ಯಕ್ಷಮತೆ ಆಪ್ಟಿಮೈಸೇಶನ್

### ಕ್ಯಾಶಿಂಗ್ ತಂತ್ರಗಳು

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

Azure Cache for Redis Basic/Standard/Premium ನಿವೃತ್ತಿಯ ಹಾದಿಯಲ್ಲಿದೆ [ನಿವೃತ್ತಿಯ ಹಾದಿ](https://learn.microsoft.com/azure/azure-cache-for-redis/retirement-faq); ಹೊಸ ನಿಯೋಜನೆಗಳಿಗಾಗಿ Azure Managed Redis ಬಳಸಿ ಮತ್ತು ಅದರ ಪ್ರಸ್ತುತ ಟೆಂಪ್ಲೇಟ್‌ನ/ದೃಢೀಕರಣ ಮಾರ್ಗದರ್ಶನವನ್ನು ಅನುಸರಿಸಿ. ಕ್ಯಾಶ್ ಮಾಡಿದ AI ಪ್ರತಿಕ್ರಿಯೆಗಳನ್ನು ಅನುಮತಿ, ಮಾದರಿ/ಸೂಚನೆಗಳು ಮತ್ತು ಡೇಟಾ ಆವೃತ್ತಿಯ ಆಧಾರದಲ್ಲಿ ಪ್ರತ್ಯೇಕಿಸಿ; ಅವಧಿ ಮುಕ್ತಾಯವನ್ನು ಹೊಂದಿಸಿ. ಕ್ವೆರಿ ಪಠ್ಯವನ್ನಷ್ಟೇ ಆಧರಿಸಿ ಖಾಸಗಿ ಪ್ರತಿಕ್ರಿಯೆಗಳನ್ನು ಎಂದಿಗೂ ಹಂಚಿಕೊಳ್ಳಬೇಡಿ.

### ಸ್ವಯಂ-ಸ್ಕೇಲಿಂಗ್ ಕಾನ್ಫಿಗರೇಶನ್

**ಭಾಗಶಃ ಸಂಪನ್ಮೂಲ:** ಈ ಸ್ಕೇಲ್/ಇನ್‌ಗ್ರೆಸ್ ಸೆಟ್ಟಿಂಗ್‌ಗಳನ್ನು ನಿರ್ವಹಿತ ಪರಿಸರ, ಕಂಟೇನರ್ ಇಮೇಜ್ ಮತ್ತು ಸಂಪನ್ಮೂಲ ಮಿತಿಗಳಿರುವ ಸಂಪೂರ್ಣ Container App‌ಗೆ ವಿಲೀನಗೊಳಿಸಿ. ಹೆಚ್ಚಿನ ರೆಪ್ಲಿಕಾಗಳಿಂದ ಮಾದರಿಯ ಕೋಟಾ ಹೆಚ್ಚುವುದಿಲ್ಲ.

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

## ಸಾಮಾನ್ಯ ಸಮಸ್ಯೆಗಳ ದೋಷನಿವಾರಣೆ

### ಸಮಸ್ಯೆ 1: OpenAI ಕೋಟಾ ಮೀರಿದೆ

**ಲಕ್ಷಣಗಳು:**
- ಕೋಟಾ ದೋಷಗಳಿಂದ ನಿಯೋಜನೆ ವಿಫಲವಾಗುತ್ತದೆ
- ಅಪ್ಲಿಕೇಶನ್ ಲಾಗ್‌ಗಳಲ್ಲಿ 429 ದೋಷಗಳು

**ಪರಿಹಾರಗಳು:**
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

ಮೇಲಿನ ಸಾಮರ್ಥ್ಯ ವೇರಿಯಬಲ್ ಅದನ್ನು ಬಳಸುವಂತೆ ಜೋಡಿಸಲಾದ ಕಸ್ಟಮ್ ಟೆಂಪ್ಲೇಟ್‌ಗೆ ಮಾತ್ರ ಅನ್ವಯಿಸುತ್ತದೆ. RAG ಮಾದರಿಗಾಗಿ, ಬಳಸಿ `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY`. ಅಸ್ತಿತ್ವದಲ್ಲಿರುವ ಸಂಪನ್ಮೂಲಗಳನ್ನು ಸ್ಥಳದಲ್ಲೇ ಸರಿಸಲು `AZURE_LOCATION` ಬದಲಾಯಿಸಬೇಡಿ; ಹೊಸ ಪ್ರದೇಶಕ್ಕಾಗಿ ಪ್ರತ್ಯೇಕ ಪರಿಸರವನ್ನು ರಚಿಸಿ, ಸ್ಥಳಾಂತರ ಮತ್ತು/ಸ್ವಚ್ಛಗೊಳಿಸುವಿಕೆಯನ್ನು ಯೋಜಿಸಿ.

### ಸಮಸ್ಯೆ 2: ದೃಢೀಕರಣ ವೈಫಲ್ಯಗಳು

**ಲಕ್ಷಣಗಳು:**
- 401/AI ಸೇವೆಗಳಿಗೆ ಕರೆ ಮಾಡುವಾಗ 403 ದೋಷಗಳು
- ಪ್ರವೇಶ ನಿರಾಕರಿಸಲಾಗಿದೆ ಎಂಬ ಸಂದೇಶಗಳು

**ಪರಿಹಾರಗಳು:**
```bash
# Verify role assignments
az role assignment list --scope /subscriptions/YOUR_SUB/resourceGroups/YOUR_RG

# Check managed identity configuration
az containerapp identity show --name YOUR_APP --resource-group YOUR_RG

# Validate Key Vault access
az keyvault secret show --vault-name YOUR_KV --name openai-api-key --query id -o tsv
```

### ಸಮಸ್ಯೆ 3: ಮಾದರಿ ನಿಯೋಜನೆ ಸಮಸ್ಯೆಗಳು

**ಲಕ್ಷಣಗಳು:**
- ನಿಯೋಜನೆಯಲ್ಲಿ ಮಾದರಿಗಳು ಲಭ್ಯವಿಲ್ಲ
- ನಿರ್ದಿಷ್ಟ ಮಾದರಿ ಆವೃತ್ತಿಗಳು ವಿಫಲವಾಗುತ್ತವೆ

**ಪರಿಹಾರಗಳು:**
```bash
# List available models by region
az cognitiveservices model list --location eastus

# Update model version in bicep template
# Check model capacity requirements
```

## ಉದಾಹರಣೆ ಟೆಂಪ್ಲೇಟ್‌ಗಳು

ಇವು ಪರ್ಯಾಯಗಳೇ ಹೊರತು ಕ್ರಮವಾಗಿ ಚಲಾಯಿಸುವ ಆಜ್ಞೆಗಳಲ್ಲ. ಪ್ರತಿಯೊಂದನ್ನೂ ಪ್ರತ್ಯೇಕ ಖಾಲಿ ಡೈರೆಕ್ಟರಿಯಲ್ಲಿ ಪ್ರಾರಂಭಿಸಿ. ಸ್ಪಷ್ಟವಾದ `.` ಗಮ್ಯಸ್ಥಾನವು ಪ್ರಸ್ತುತ ಡೈರೆಕ್ಟರಿಯಲ್ಲೇ ಇನಿಷಿಯಲೈಸೇಶನ್ ನಡೆಸುತ್ತದೆ; ಇಲ್ಲದಿದ್ದರೆ, ನಿಮ್ಮ ಶೆಲ್‌ನ ಕಾರ್ಯನಿರ್ವಹಣಾ ಡೈರೆಕ್ಟರಿಯನ್ನು ಬದಲಾಯಿಸದೆ ಪ್ರಸ್ತುತ AZD ಟೆಂಪ್ಲೇಟ್-ಹೆಸರಿನ ಉಪಡೈರೆಕ್ಟರಿಯನ್ನು ರಚಿಸಬಹುದು.

### RAG ಚಾಟ್ ಅಪ್ಲಿಕೇಶನ್ (Python)

**ರೆಪೊಸಿಟರಿ**: [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo)

**ಸೇವೆಗಳು**: Azure OpenAI + Azure AI Search + Azure Container Apps + Azure Blob Storage

**ವಿವರಣೆ**: Azure AI Search ಮರುಪಡೆಯುವಿಕೆಯನ್ನು ಬಳಸಿಕೊಂಡು ನಿಮ್ಮ ದಾಖಲೆಗಳ ಕುರಿತ ಪ್ರಶ್ನೆಗಳಿಗೆ ಉತ್ತರಿಸುವ RAG ಚಾಟ್ ಉಲ್ಲೇಖ ಅಪ್ಲಿಕೇಶನ್. ಬಳಸುವ ಮೊದಲು ಪ್ರಸ್ತುತ ಮಾದರಿ ಬೆಂಬಲಿಸುವ ಮಾದರಿಗಳು, ಐಚ್ಛಿಕ ವೈಶಿಷ್ಟ್ಯಗಳು, ವೆಚ್ಚ ಮಾರ್ಗದರ್ಶನ ಮತ್ತು ಉತ್ಪಾದನಾ-ಸಿದ್ಧತಾ ಕ್ರಮಗಳನ್ನು ಪರಿಶೀಲಿಸಿ; ಮಾದರಿಯನ್ನು ನಿಯೋಜಿಸಿದ ಮಾತ್ರಕ್ಕೆ ಅಪ್ಲಿಕೇಶನ್ ಉತ್ಪಾದನೆಗೆ ಸಿದ್ಧವಾಗುವುದಿಲ್ಲ.

**ತ್ವರಿತ ಪ್ರಾರಂಭ**:
```bash
azd init --template azure-search-openai-demo .
azd up
```

### RAG ಚಾಟ್ ಅಪ್ಲಿಕೇಶನ್ (.NET)

**ರೆಪೊಸಿಟರಿ**: [azure-search-openai-demo-csharp](https://github.com/Azure-Samples/azure-search-openai-demo-csharp)

**ಸೇವೆಗಳು**: Azure OpenAI + Azure AI Search + Azure Container Apps + Semantic Kernel

**ವಿವರಣೆ**: .NET/C# Python RAG ಚಾಟ್ ಮಾದರಿಗೆ ಸಮಾನವಾದದ್ದು. ASP.NET Core Minimal API ಮತ್ತು Blazor WebAssembly ಮುಂಭಾಗದ ಭಾಗದೊಂದಿಗೆ ನಿರ್ಮಿಸಲಾಗಿದೆ. ಧ್ವನಿ ಚಾಟ್, GPT-4o-mini ದೃಷ್ಟಿ ಬೆಂಬಲ ಮತ್ತು ಜೊತೆಯ .NET MAUI Blazor Hybrid ಡೆಸ್ಕ್‌ಟಾಪ್/ಮೊಬೈಲ್ ಕ್ಲೈಂಟ್ ಒಳಗೊಂಡಿದೆ.

**ತ್ವರಿತ ಪ್ರಾರಂಭ**:
```bash
azd init --template azure-search-openai-demo-csharp .
azd up
```

### RAG ಚಾಟ್ ಅಪ್ಲಿಕೇಶನ್ (Java)

**ರೆಪೊಸಿಟರಿ**: [azure-search-openai-demo-java](https://github.com/Azure-Samples/azure-search-openai-demo-java)

**ಸೇವೆಗಳು**: Azure OpenAI + Azure AI Search + Azure Container Apps / AKS + Langchain4J + Azure Cosmos DB

**ವಿವರಣೆ**: AI ಸಂಯೋಜನೆಗಾಗಿ Langchain4J ಬಳಸುವ RAG ಚಾಟ್ ಮಾದರಿಯ Java ಆವೃತ್ತಿ. ಮೈಕ್ರೋಸರ್ವಿಸ್ ಈವೆಂಟ್-ಚಾಲಿತ ಆರ್ಕಿಟೆಕ್ಚರ್ ಮತ್ತು ಹಲವು ಹುಡುಕಾಟ ತಂತ್ರಗಳನ್ನು ಬೆಂಬಲಿಸುತ್ತದೆ (ಪಠ್ಯ, ವೆಕ್ಟರ್, ಹೈಬ್ರಿಡ್), Azure Document Intelligence ಬಳಸಿ ದಾಖಲೆ ಅಪ್‌ಲೋಡ್ ಮಾಡುವುದನ್ನು, ಹಾಗೆಯೇ Azure Container Apps ಅಥವಾ Azure Kubernetes Service‌ನಲ್ಲಿ ನಿಯೋಜಿಸುವುದನ್ನು ಬೆಂಬಲಿಸುತ್ತದೆ.

**ತ್ವರಿತ ಪ್ರಾರಂಭ**:
```bash
azd init --template azure-search-openai-demo-java .
azd up
```

### Microsoft Foundry ಜೊತೆಗೆ ಎಂಟರ್‌ಪ್ರೈಸ್ ರಿಟೇಲ್ ಕಾಪೈಲಟ್

**ರೆಪೊಸಿಟರಿ**: [contoso-chat](https://github.com/Azure-Samples/contoso-chat)

**ಸೇವೆಗಳು**: Azure OpenAI + Microsoft Foundry + Prompty + Azure AI Search + Azure Container Apps + Azure Cosmos DB

**ವಿವರಣೆ**: Microsoft Foundry ಮತ್ತು Prompty ಬಳಸುವ, ಅಂತ್ಯದಿಂದ ಅಂತ್ಯದವರೆಗಿನ ರಿಟೇಲ್ RAG ಕಾಪೈಲಟ್. ಉತ್ಪನ್ನ ಕ್ಯಾಟಲಾಗ್ ಮತ್ತು ಗ್ರಾಹಕರ ಆರ್ಡರ್ ಡೇಟಾವನ್ನು ಆಧರಿಸಿ ಪ್ರತಿಕ್ರಿಯೆ ನೀಡುವ Contoso Outdoor ರಿಟೇಲರ್ ಚಾಟ್‌ಬಾಟ್. ಸಂಪೂರ್ಣ GenAIOps ಕಾರ್ಯಪ್ರವಾಹವನ್ನು ತೋರಿಸುತ್ತದೆ — Prompty ಮೂಲಕ ಮಾದರಿ ರೂಪಿಸಿ, AI-ಸಹಾಯಕ ಮೌಲ್ಯಮಾಪಕರಿಂದ ಮೌಲ್ಯಮಾಪನ ಮಾಡಿ, AZD ಮೂಲಕ Container Apps‌ಗೆ ನಿಯೋಜಿಸಿ.

**ತ್ವರಿತ ಪ್ರಾರಂಭ**:
```bash
azd init --template contoso-chat .
azd up
```

### ಸೃಜನಾತ್ಮಕ ಬರವಣಿಗೆಯ ಬಹು-ಏಜೆಂಟ್ ಅಪ್ಲಿಕೇಶನ್

**ರೆಪೊಸಿಟರಿ**: [contoso-creative-writer](https://github.com/Azure-Samples/contoso-creative-writer)

**ಸೇವೆಗಳು**: Azure OpenAI + Azure AI Agent Service + Bing Grounding + Azure AI Search + Azure Container Apps

**ವಿವರಣೆ**: Prompty ಬಳಸಿ AI ಏಜೆಂಟ್ ಸಂಯೋಜನೆಯನ್ನು ತೋರಿಸುವ ಬಹು-ಏಜೆಂಟ್ ಮಾದರಿ. ಇದು ಸಂಶೋಧನಾ ಏಜೆಂಟ್ ಅನ್ನು ಬಳಸುತ್ತದೆ (Azure AI Agent Service‌ನಲ್ಲಿನ Bing Grounding), ಉತ್ಪನ್ನ ಏಜೆಂಟ್ (Azure AI Search), ಲೇಖಕ ಏಜೆಂಟ್ ಮತ್ತು ಸಂಪಾದಕ ಏಜೆಂಟ್‌ಗಳು ಸಹಯೋಗದಿಂದ ಉತ್ತಮ ಸಂಶೋಧನೆಯ ಲೇಖನಗಳನ್ನು ರಚಿಸುತ್ತವೆ. GitHub Actions‌ನಲ್ಲಿ ಮೌಲ್ಯಮಾಪನದೊಂದಿಗೆ CI/CD ಒಳಗೊಂಡಿದೆ.

**ತ್ವರಿತ ಪ್ರಾರಂಭ**:
```bash
azd init --template contoso-creative-writer .
azd up
```

### ಸರ್ವರ್‌ಲೆಸ್ RAG ಚಾಟ್ (JavaScript/TypeScript)

**ರೆಪೊಸಿಟರಿ**: [serverless-chat-langchainjs](https://github.com/Azure-Samples/serverless-chat-langchainjs)

**ಸೇವೆಗಳು**: Azure OpenAI + Azure Functions + Azure Static Web Apps + Azure Cosmos DB for NoSQL + LangChain.js

**ವಿವರಣೆ**: APIಗಾಗಿ Azure Functions ಮತ್ತು ಹೋಸ್ಟಿಂಗ್‌ಗಾಗಿ Azure Static Web Apps ಬಳಸುವ LangChain.js ಆಧಾರಿತ ಸಂಪೂರ್ಣ ಸರ್ವರ್‌ಲೆಸ್ RAG ಚಾಟ್‌ಬಾಟ್. Azure Cosmos DB ಅನ್ನು ವೆಕ್ಟರ್ ಸ್ಟೋರ್ ಮತ್ತು ಚಾಟ್ ಇತಿಹಾಸದ ಡೇಟಾಬೇಸ್ ಎರಡಕ್ಕೂ ಬಳಸುತ್ತದೆ. ಶೂನ್ಯ ವೆಚ್ಚದ ಪರೀಕ್ಷೆಗಾಗಿ Ollama ಬಳಸಿ ಸ್ಥಳೀಯ ಅಭಿವೃದ್ಧಿಯನ್ನು ಬೆಂಬಲಿಸುತ್ತದೆ.

**ತ್ವರಿತ ಪ್ರಾರಂಭ**:
```bash
azd init --template serverless-chat-langchainjs .
azd up
```

### ನಿಮ್ಮ ಡೇಟಾದೊಂದಿಗೆ ಚಾಟ್ ಪರಿಹಾರ ವೇಗವರ್ಧಕ

**ರೆಪೊಸಿಟರಿ**: [chat-with-your-data-solution-accelerator](https://github.com/Azure-Samples/chat-with-your-data-solution-accelerator)

**ಸೇವೆಗಳು**: Microsoft Foundry + Azure Container Apps (ವೆಬ್/API/ಇನ್‌ಜೆಷನ್) + Cosmos DB ಹೊಂದಿರುವ Azure AI Search, ಅಥವಾ pgvector ಹೊಂದಿರುವ PostgreSQL

**ವಿವರಣೆ**: ಉಲ್ಲೇಖಗಳೊಂದಿಗೆ ದಾಖಲೆಗಳನ್ನು ಆಧರಿಸಿದ ಚಾಟ್ ವೇಗವರ್ಧಕ. ಪ್ರಸ್ತುತ ಮಾದರಿಯು React ಮುಂಭಾಗದ ಭಾಗ, FastAPI ಹಿಂಬದಿಯ ಭಾಗ ಮತ್ತು Functions ಇನ್‌ಜೆಷನ್ ವರ್ಕರ್ ಅನ್ನು Container Apps‌ನಲ್ಲಿ ಹೋಸ್ಟ್ ಮಾಡುತ್ತದೆ; ಸಂಯೋಜಕ ಆಯ್ಕೆಗಳು Agent Framework ಮತ್ತು LangGraph. ಡೇಟಾಬೇಸ್/ಮರುಪಡೆಯುವಿಕೆ ಆಯ್ಕೆಗಳನ್ನು ನಿಯೋಜನೆಯ ಸಮಯದಲ್ಲಿ ಆಯ್ಕೆ ಮಾಡಲಾಗುತ್ತದೆ. ಇದು ಪ್ರಾರಂಭದ ಹಂತವೇ ಹೊರತು ಸಿದ್ಧ-ಬಳಕೆಯ ಉತ್ಪಾದನಾ ವ್ಯವಸ್ಥೆಯಲ್ಲ; ಹಳೆಯ App Service, Semantic Kernel ಅಥವಾ Prompt Flow ರೂಪಾಂತರಗಳೇ ಪ್ರಸ್ತುತ ಡೀಫಾಲ್ಟ್ ಎಂದು ಊಹಿಸಬೇಡಿ.

**ತ್ವರಿತ ಪ್ರಾರಂಭ**:
```bash
azd init --template chat-with-your-data-solution-accelerator .
azd up
```

### AI ಪ್ರಯಾಣ ಏಜೆಂಟ್‌ಗಳು — ಬಹು-ಏಜೆಂಟ್ MCP ಸಂಯೋಜನೆ

**ರೆಪೊಸಿಟರಿ**: [azure-ai-travel-agents](https://github.com/Azure-Samples/azure-ai-travel-agents)

**ಸೇವೆಗಳು**: Azure OpenAI + Microsoft Foundry + Azure Container Apps + MCP Servers (.NET, Python, Java, TypeScript)

**ವಿವರಣೆ**: ಮೂರು ಫ್ರೇಮ್‌ವರ್ಕ್‌ಗಳನ್ನು ಬಳಸುವ ಬಹು-ಏಜೆಂಟ್ AI ಸಂಯೋಜನೆಗಾಗಿ ಉಲ್ಲೇಖ ಅಪ್ಲಿಕೇಶನ್ (LangChain.js, LlamaIndex.TS ಮತ್ತು Microsoft Agent Framework). ಇದು MCP (Model Context Protocol) ಸರ್ವರ್‌ಗಳನ್ನು ನಾಲ್ಕು ಭಾಷೆಗಳಲ್ಲಿ, OpenTelemetry ಮೇಲ್ವಿಚಾರಣೆಯೊಂದಿಗೆ ಸರ್ವರ್‌ಲೆಸ್ Azure Container Apps ಆಗಿ ನಿಯೋಜಿಸುತ್ತದೆ.

**ತ್ವರಿತ ಪ್ರಾರಂಭ**:
```bash
azd init --template azure-ai-travel-agents .
azd up
```

> **ಇನ್ನಷ್ಟು ಟೆಂಪ್ಲೇಟ್‌ಗಳನ್ನು ವೀಕ್ಷಿಸಿ**: ಭೇಟಿ ನೀಡಿ [Awesome AZD AI Template Gallery](https://azure.github.io/awesome-azd/?tags=ai) ಭಾಷೆಗಳು ಮತ್ತು ಸನ್ನಿವೇಶಗಳಾದ್ಯಂತ ಪ್ರಸ್ತುತ ಲಭ್ಯವಿರುವ ಟೆಂಪ್ಲೇಟ್‌ಗಳಿಗಾಗಿ. ಲಿಂಕ್ ಮಾಡಲಾದ ಪ್ರತಿಯೊಂದು ಉದಾಹರಣೆಯೂ ಬಾಹ್ಯ ರೆಪೊಸಿಟರಿಯಾಗಿದೆ; ಈ ಕೋರ್ಸ್ ಒದಗಿಸುವ ಸ್ಥಳೀಯ ಉದಾಹರಣೆಯಲ್ಲ. ನಿಯೋಜಿಸುವ ಮೊದಲು ಅದರ ಪ್ರಸ್ತುತ ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು ಮತ್ತು ಉತ್ಪಾದನಾ ಮಾರ್ಗದರ್ಶನವನ್ನು ಪರಿಶೀಲಿಸಿ.

## ಮುಂದಿನ ಹಂತಗಳು

1. **ಉದಾಹರಣೆಗಳನ್ನು ಪ್ರಯತ್ನಿಸಿ**: ನಿಮ್ಮ ಬಳಕೆಯ ಸಂದರ್ಭಕ್ಕೆ ಹೊಂದುವ ಪೂರ್ವನಿರ್ಮಿತ ಟೆಂಪ್ಲೇಟ್‌ನಿಂದ ಪ್ರಾರಂಭಿಸಿ
2. **ನಿಮ್ಮ ಅಗತ್ಯಗಳಿಗೆ ಹೊಂದಿಸಿ**: ಮೂಲಸೌಕರ್ಯ ಮತ್ತು ಅಪ್ಲಿಕೇಶನ್ ಕೋಡ್ ಅನ್ನು ಮಾರ್ಪಡಿಸಿ
3. **ಮೇಲ್ವಿಚಾರಣೆ ಸೇರಿಸಿ**: ಸಮಗ್ರ ಗಮನಾರ್ಹತೆಯನ್ನು ಅಳವಡಿಸಿ
4. **ವೆಚ್ಚಗಳನ್ನು ಆಪ್ಟಿಮೈಸ್ ಮಾಡಿ**: ನಿಮ್ಮ ಬಜೆಟ್‌ಗೆ ತಕ್ಕಂತೆ ಕಾನ್ಫಿಗರೇಶನ್‌ಗಳನ್ನು ಸೂಕ್ಷ್ಮವಾಗಿ ಹೊಂದಿಸಿ
5. **ನಿಮ್ಮ ನಿಯೋಜನೆಯನ್ನು ಸುರಕ್ಷಿತಗೊಳಿಸಿ**: ಎಂಟರ್‌ಪ್ರೈಸ್ ಭದ್ರತಾ ಮಾದರಿಗಳನ್ನು ಅಳವಡಿಸಿ
6. **ಉತ್ಪಾದನೆಗೆ ವಿಸ್ತರಿಸಿ**: ಬಹು-ಪ್ರದೇಶ ಮತ್ತು ಹೆಚ್ಚಿನ ಲಭ್ಯತೆಯ ವೈಶಿಷ್ಟ್ಯಗಳನ್ನು ಸೇರಿಸಿ

## 🎯 ಪ್ರಾಯೋಗಿಕ ಅಭ್ಯಾಸಗಳು

### ಅಭ್ಯಾಸ 1: Microsoft Foundry Models ಚಾಟ್ ಅಪ್ಲಿಕೇಶನ್ ನಿಯೋಜಿಸಿ (30 ನಿಮಿಷಗಳು)
**ಗುರಿ**: AI ಚಾಟ್ ಉಲ್ಲೇಖ ಅಪ್ಲಿಕೇಶನ್ ಅನ್ನು ನಿಯೋಜಿಸಿ ಪರೀಕ್ಷಿಸಿ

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

**ಯಶಸ್ಸಿನ ಮಾನದಂಡಗಳು:**
- [ ] ಕೋಟಾ ದೋಷಗಳಿಲ್ಲದೆ ನಿಯೋಜನೆ ಪೂರ್ಣಗೊಳ್ಳುತ್ತದೆ
- [ ] ಬ್ರೌಸರ್‌ನಲ್ಲಿ ಚಾಟ್ ಇಂಟರ್‌ಫೇಸ್ ತೆರೆಯಬಹುದು
- [ ] ಪ್ರಶ್ನೆಗಳನ್ನು ಕೇಳಿ AI ಆಧಾರಿತ ಉತ್ತರಗಳನ್ನು ಪಡೆಯಬಹುದು
- [ ] Application Insights ಟೆಲಿಮೆಟ್ರಿ ಡೇಟಾವನ್ನು ತೋರಿಸುತ್ತದೆ
- [ ] ಸಂಪನ್ಮೂಲಗಳನ್ನು ಯಶಸ್ವಿಯಾಗಿ ಸ್ವಚ್ಛಗೊಳಿಸಲಾಗಿದೆ

**ವೆಚ್ಚ:** ನಿಯೋಜಿಸುವ ಮೊದಲು ಮಾದರಿಯ ಪ್ರಸ್ತುತ ವೆಚ್ಚ ಮಾರ್ಗದರ್ಶಿ ಮತ್ತು ಆಯ್ಕೆ ಮಾಡಿದ SKUಗಳನ್ನು ಪರಿಶೀಲಿಸಿ. ಸಂಪನ್ಮೂಲಗಳನ್ನು ಅಳಿಸುವವರೆಗೆ ಬಿಲ್ಲಿಂಗ್ ಮುಂದುವರಿಯುತ್ತದೆ; ಪ್ರತಿಯೊಂದು ಕಾನ್ಫಿಗರೇಶನ್‌ಗೂ ಅನ್ವಯಿಸುವ ನಿಗದಿತ 30 ನಿಮಿಷಗಳ ಅಂದಾಜು ಇಲ್ಲ.

### ಅಭ್ಯಾಸ 2: ಬಹು-ಮಾದರಿ ನಿಯೋಜನೆಯನ್ನು ಕಾನ್ಫಿಗರ್ ಮಾಡಿ (45 ನಿಮಿಷಗಳು)
**ಗುರಿ**: ವಿಭಿನ್ನ ಕಾನ್ಫಿಗರೇಶನ್‌ಗಳೊಂದಿಗೆ ಹಲವು AI ಮಾದರಿಗಳನ್ನು ನಿಯೋಜಿಸಿ

**ಪ್ರಾರಂಭಿಕ ಸ್ಥಿತಿ:** ಈ ಫೈಲ್ ಅನ್ನು ಕರೆಯಬಲ್ಲ ಅಸ್ತಿತ್ವದಲ್ಲಿರುವ Azure OpenAI ಖಾತೆ ಮತ್ತು AZD resource-group ಮಾಡ್ಯೂಲ್. ನಿಮ್ಮ ಸಂಪಾದಕವನ್ನು ಬಳಸಿ ಕೆಳಗಿನ ವಿಷಯದೊಂದಿಗೆ `infra/ai-models.bicep` ರಚಿಸಿ. ಅದು `infra/`.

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

ಖಾತೆಯನ್ನು ಹೊಂದಿರುವ resource-group-ಸ್ಕೋಪ್ ಮಾಡ್ಯೂಲ್‌ನಿಂದ, ಮಾಡ್ಯೂಲ್ ಆಹ್ವಾನವನ್ನು ಸೇರಿಸಿ (ಚಿಹ್ನೆಯ ಹೆಸರನ್ನು ನಿಮ್ಮ ನಿಜವಾದ ಖಾತೆಗೆ ಹೊಂದಿಸಿ):

```bicep
module additionalModels 'ai-models.bicep' = {
  name: 'additional-models'
  params: {
    openAiAccountName: openAIAccount.name
  }
}
```

ಅದೇ ನಿಯೋಜನೆಗಳನ್ನು ಎರಡೂ ಮಾಡ್ಯೂಲ್‌ಗಳಲ್ಲಿ ಘೋಷಿಸಬೇಡಿ. AZD ಪ್ರವೇಶ ಬಿಂದು subscription-ಸ್ಕೋಪ್‌ನದ್ದಾಗಿದ್ದರೆ, ಅದರ resource-group-ಸ್ಕೋಪ್‌ನ ಚೈಲ್ಡ್ ಮಾಡ್ಯೂಲ್‌ನಿಂದ ಇದನ್ನು ಆಹ್ವಾನಿಸಿ ಮತ್ತು ಸಂಬಂಧಿತ ಪಥವನ್ನು ಹೊಂದಿಸಿ. ಒಳಗೊಂಡಿರುವ ಆ ಮಾಡ್ಯೂಲ್ ಅನ್ನು ಇದರೊಂದಿಗೆ ನಿರ್ಮಿಸಿ `az bicep build --file <path-to-containing-module>`, ನಂತರ:

```bash
azd provision
az cognitiveservices account deployment list \
  --name YOUR_OPENAI_ACCOUNT --resource-group YOUR_RG \
  --query "[].{deployment:name,model:properties.model.name,version:properties.model.version,capacity:sku.capacity}" -o table
```

**ಯಶಸ್ಸಿನ ಮಾನದಂಡಗಳು:**
- [ ] ಹಲವು ಮಾದರಿಗಳು ಯಶಸ್ವಿಯಾಗಿ ನಿಯೋಜಿಸಲ್ಪಟ್ಟಿವೆ
- [ ] ವಿಭಿನ್ನ ಸಾಮರ್ಥ್ಯ ಸೆಟ್ಟಿಂಗ್‌ಗಳನ್ನು ಅನ್ವಯಿಸಲಾಗಿದೆ
- [ ] API ಮೂಲಕ ಮಾದರಿಗಳನ್ನು ಪ್ರವೇಶಿಸಬಹುದು
- [ ] ಅಪ್ಲಿಕೇಶನ್‌ನಿಂದ ಎರಡೂ ಮಾದರಿಗಳನ್ನು ಕರೆಯಬಹುದು

### ಅಭ್ಯಾಸ 3: ವೆಚ್ಚ ಮೇಲ್ವಿಚಾರಣೆಯನ್ನು ಅಳವಡಿಸಿ (20 ನಿಮಿಷಗಳು)
**ಗುರಿ**: ಬಜೆಟ್ ಎಚ್ಚರಿಕೆಗಳು ಮತ್ತು ವೆಚ್ಚ ಟ್ರ್ಯಾಕಿಂಗ್ ಅನ್ನು ಹೊಂದಿಸಿ

**ಪ್ರಾರಂಭಿಕ ಸ್ಥಿತಿ:** ಮೇಲಿನ ಬಜೆಟ್ ಮಾದರಿ ಮತ್ತು resource-group-ಸ್ಕೋಪ್‌ನ ಮೂಲಸೌಕರ್ಯ ಮಾಡ್ಯೂಲ್. ನಿಮ್ಮ ಸಂಪಾದಕವನ್ನು ಬಳಸಿ ಈ ಸಂಪನ್ಮೂಲವನ್ನು ಸೇರಿಸಿ; ನಿಮ್ಮ ಪ್ಯಾರಾಮೀಟರ್ ಮ್ಯಾಪಿಂಗ್‌ನಿಂದ `budgetStartDate` ರವಾನಿಸಿ (ಈಗಾಗಲೇ ಘೋಷಿಸಿದ್ದರೆ ಪ್ಯಾರಾಮೀಟರ್ ಅನ್ನು ಮತ್ತೆ ಸೇರಿಸಬೇಡಿ). ಸ್ವೀಕರಿಸುವವರನ್ನು ಬದಲಿಸಿ, ಬಜೆಟ್ ಬರೆಯುವ ಅನುಮತಿ ನಿಮಗಿದೆ ಎಂದು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ.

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

ನಿರೀಕ್ಷಿತ ಫಲಿತಾಂಶ: ಪ್ರತಿಕ್ರಿಯೆಯಲ್ಲಿ `amount: 200`ಎರಡೂ ಮಿತಿಗಳು ಮತ್ತು ನಿಮ್ಮ ಸ್ವೀಕರಿಸುವವರು ಇರುತ್ತಾರೆ. ನಿಜವಾದ ಶುಲ್ಕಗಳನ್ನು ಪರಿಶೀಲಿಸಲು ಪೋರ್ಟಲ್‌ನ Cost Management ನೋಡಿ; ವೆಚ್ಚದ ಡೇಟಾ ತಡವಾಗಿ ಲಭ್ಯವಾಗುತ್ತದೆ ಮತ್ತು ಚಿಕ್ಕ ಅಭ್ಯಾಸದ ಅವಧಿಯಲ್ಲಿ ಎಚ್ಚರಿಕೆ ಬರಲೇಬೇಕೆಂದಿಲ್ಲ.

**ಯಶಸ್ಸಿನ ಮಾನದಂಡಗಳು:**
- [ ] Azure‌ನಲ್ಲಿ ಬಜೆಟ್ ಎಚ್ಚರಿಕೆ ರಚಿಸಲಾಗಿದೆ
- [ ] ಇಮೇಲ್ ಅಧಿಸೂಚನೆಗಳನ್ನು ಕಾನ್ಫಿಗರ್ ಮಾಡಲಾಗಿದೆ
- [ ] Azure Portal‌ನಲ್ಲಿ ವೆಚ್ಚದ ಡೇಟಾವನ್ನು ವೀಕ್ಷಿಸಬಹುದು
- [ ] ಬಜೆಟ್ ಮಿತಿಗಳನ್ನು ಸೂಕ್ತವಾಗಿ ಹೊಂದಿಸಲಾಗಿದೆ

## 💡 ಪದೇಪದೇ ಕೇಳಲಾಗುವ ಪ್ರಶ್ನೆಗಳು

<details>
<summary><strong>ಅಭಿವೃದ್ಧಿಯ ಸಮಯದಲ್ಲಿ Microsoft Foundry Models ವೆಚ್ಚವನ್ನು ಹೇಗೆ ಕಡಿಮೆ ಮಾಡಲಿ?</strong></summary>

1. **ಬೆಲೆಯನ್ನು ಪರಿಶೀಲಿಸಿ**: Azure OpenAI ಮಾದರಿಗಳಿಗೆ ಎಲ್ಲರಿಗೂ ಅನ್ವಯಿಸುವ ಉಚಿತ 50,000-ಟೋಕನ್ ಮಾಸಿಕ ಭತ್ಯೆ ಇಲ್ಲ
2. **ಸಾಮರ್ಥ್ಯವನ್ನು ಅಗತ್ಯಕ್ಕೆ ತಕ್ಕಂತೆ ಹೊಂದಿಸಿ**: ಸಾಮರ್ಥ್ಯ `10` ಸಾಮಾನ್ಯವಾಗಿ ಈ Standard ಪಠ್ಯ ಮಾದರಿಗಳಿಗೆ 10 TPM ಅಲ್ಲ, 10,000 TPM ಅನ್ನು ಸೂಚಿಸುತ್ತದೆ. ಈ ದರ ಮಿತಿಯನ್ನು ಕಡಿಮೆ ಮಾಡುವುದರಿಂದ ಪ್ರತಿ ಟೋಕನ್ ಬೆಲೆ ಕಡಿಮೆಯಾಗುವುದಿಲ್ಲ
3. **azd down ಬಳಸಿ**: ಸಕ್ರಿಯವಾಗಿ ಅಭಿವೃದ್ಧಿ ಮಾಡದಿರುವಾಗ ತಾತ್ಕಾಲಿಕ ಸಂಪನ್ಮೂಲಗಳನ್ನು ಅಳಿಸಿ (ಇದು ಸಂಪನ್ಮೂಲ ಹಂಚಿಕೆಯನ್ನು ನಿಲ್ಲಿಸುವುದಲ್ಲ)
4. **ಪ್ರತಿಕ್ರಿಯೆಗಳನ್ನು ಕ್ಯಾಶ್ ಮಾಡಿ**: ಪುನರಾವರ್ತಿತ ಕ್ವೆರಿಗಳಿಗಾಗಿ Redis ಕ್ಯಾಶ್ ಅಳವಡಿಸಿ
5. **ಪ್ರಾಂಪ್ಟ್ ಎಂಜಿನಿಯರಿಂಗ್ ಬಳಸಿ**: ದಕ್ಷ ಪ್ರಾಂಪ್ಟ್‌ಗಳ ಮೂಲಕ ಟೋಕನ್ ಬಳಕೆಯನ್ನು ಕಡಿಮೆ ಮಾಡಿ

```bash
# Development configuration
azd env set AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY 10
azd provision
# Caching requires application code and infrastructure; no universal AZD toggle.
```
</details>

<details>
<summary><strong>Microsoft Foundry Models ಮತ್ತು OpenAI API ನಡುವಿನ ವ್ಯತ್ಯಾಸವೇನು?</strong></summary>

**Microsoft Foundry Models**:
- ಎಂಟರ್‌ಪ್ರೈಸ್ ಭದ್ರತೆ ಮತ್ತು ಅನುಸರಣೆ
- ಖಾಸಗಿ ನೆಟ್‌ವರ್ಕ್ ಏಕೀಕರಣ
- SLA ಖಾತರಿಗಳು
- ನಿರ್ವಹಿತ ಗುರುತು ದೃಢೀಕರಣ
- ಹೆಚ್ಚಿನ ಕೋಟಾಗಳು ಲಭ್ಯ

**OpenAI API**: ಪ್ರತ್ಯೇಕ ಪೂರೈಕೆದಾರರ/ಸ್ವಂತ ಮಾದರಿ ಲಭ್ಯತೆ, ಬೆಲೆ, ದೃಢೀಕರಣ ಮತ್ತು ಎಂಟರ್‌ಪ್ರೈಸ್ ಸಂಪರ್ಕ ಆಯ್ಕೆಗಳಿರುವ API ಕೊಡುಗೆ. ಇದು ಸಾರ್ವಜನಿಕ ಇಂಟರ್ನೆಟ್‌ಗೆ ಮಾತ್ರ ಸೀಮಿತ ಅಥವಾ ಯಾವಾಗಲೂ ಮೊದಲು ಮಾದರಿಗಳನ್ನು ಒದಗಿಸುತ್ತದೆ ಎಂದು ಊಹಿಸದೆ, ಪ್ರಸ್ತುತ ಕೊಡುಗೆಗಳನ್ನು ಹೋಲಿಸಿ.

ನಿಮ್ಮ ಸಂಸ್ಥೆಯ ಅಗತ್ಯಗಳಿಗೆ ಅನುಗುಣವಾಗಿ ಆಯ್ಕೆಮಾಡಿ; ಈ ಕೋರ್ಸ್‌ನ Azure-ನಿರ್ದಿಷ್ಟ ನಿರ್ವಹಿತ ಗುರುತು ಮತ್ತು ಖಾಸಗಿ-ಲಿಂಕ್ ಉದಾಹರಣೆಗಳು Azure‌ನಲ್ಲಿ ಹೋಸ್ಟ್ ಮಾಡಿದ ಸೇವೆಗಳಿಗೆ ಅನ್ವಯಿಸುತ್ತವೆ; ಪ್ರತಿಯೊಂದು ಮಾದರಿ/Foundry ಕ್ಯಾಟಲಾಗ್‌ನ ಪೂರೈಕೆದಾರರಿಗೂ ಅಲ್ಲ.
</details>

<details>
<summary><strong>Microsoft Foundry Models ಕೋಟಾ ಮೀರಿದ ದೋಷಗಳನ್ನು ಹೇಗೆ ನಿರ್ವಹಿಸಲಿ?</strong></summary>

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
<summary><strong>Microsoft Foundry Models‌ನೊಂದಿಗೆ ನನ್ನದೇ ಡೇಟಾವನ್ನು ಬಳಸಬಹುದೇ?</strong></summary>

ಹೌದು! ಬಳಸಿ **Azure AI Search** RAG ಗಾಗಿ (ಮರುಪಡೆಯುವಿಕೆ ವರ್ಧಿತ ರಚನೆ):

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

ನೋಡಿ [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) ಟೆಂಪ್ಲೇಟ್ ಅನ್ನು.
</details>

<details>
<summary><strong>AI ಮಾದರಿಯ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗಳನ್ನು ಸುರಕ್ಷಿತಗೊಳಿಸುವುದು ಹೇಗೆ?</strong></summary>

**ಉತ್ತಮ ಅಭ್ಯಾಸಗಳು**:
1. ನಿರ್ವಹಿತ ಗುರುತನ್ನು ಬಳಸಿ (API ಕೀಗಳಿಲ್ಲದೆ)
2. ಖಾಸಗಿ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗಳನ್ನು ಸಕ್ರಿಯಗೊಳಿಸಿ
3. ನೆಟ್‌ವರ್ಕ್ ಭದ್ರತಾ ಗುಂಪುಗಳನ್ನು ಕಾನ್ಫಿಗರ್ ಮಾಡಿ
4. ದರ ಮಿತಿಯನ್ನು ಜಾರಿಗೊಳಿಸಿ
5. ರಹಸ್ಯಗಳಿಗಾಗಿ Azure Key Vault ಬಳಸಿ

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

## ಸಮುದಾಯ ಮತ್ತು ಬೆಂಬಲ

- **Microsoft Foundry Discord**: [#Azure ಚಾನಲ್](https://discord.gg/microsoft-azure)
- **AZD GitHub**: [ಸಮಸ್ಯೆಗಳು ಮತ್ತು ಚರ್ಚೆಗಳು](https://github.com/Azure/azure-dev)
- **Microsoft Learn**: [ಅಧಿಕೃತ ದಸ್ತಾವೇಜುಗಳು](https://learn.microsoft.com/azure/ai-studio/)
- **ಏಜೆಂಟ್ ಕೌಶಲ್ಯಗಳು**: [skills.sh ನಲ್ಲಿನ Microsoft Foundry ಕೌಶಲ್ಯ](https://skills.sh/microsoft/github-copilot-for-azure/microsoft-foundry) - ನಿಮ್ಮ ಸಂಪಾದಕದಲ್ಲಿ Azure + Foundry ಏಜೆಂಟ್ ಕೌಶಲ್ಯಗಳನ್ನು ಇದರೊಂದಿಗೆ ಸ್ಥಾಪಿಸಿ `npx skills add microsoft/github-copilot-for-azure`

---

**ಅಧ್ಯಾಯ ಸಂಚಾರ:**
- **📚 ಕೋರ್ಸ್ ಮುಖಪುಟ**: [ಆರಂಭಿಕರಿಗಾಗಿ AZD](../../README.md)
- **📖 ಪ್ರಸ್ತುತ ಅಧ್ಯಾಯ**: ಅಧ್ಯಾಯ 2 - AI-ಆದ್ಯತೆಯ ಅಭಿವೃದ್ಧಿ
- **⬅️ ಹಿಂದಿನ ಅಧ್ಯಾಯ**: [ಅಧ್ಯಾಯ 1: ನಿಮ್ಮ ಮೊದಲ ಪ್ರಾಜೆಕ್ಟ್](../chapter-01-foundation/first-project.md)
- **➡️ ಮುಂದಿನದು**: [AI ಏಜೆಂಟ್‌ಗಳು](agents.md)
- **🚀 ಮುಂದಿನ ಅಧ್ಯಾಯ**: [ಅಧ್ಯಾಯ 3: ಕಾನ್ಫಿಗರೇಶನ್](../chapter-03-configuration/configuration.md)

**ಸಹಾಯ ಬೇಕೇ?** ನಮ್ಮ ಸಮುದಾಯದ ಚರ್ಚೆಗಳಿಗೆ ಸೇರಿ ಅಥವಾ ರೆಪೊಸಿಟರಿಯಲ್ಲಿ ಸಮಸ್ಯೆಯನ್ನು ದಾಖಲಿಸಿ. ನೀವು ಯಶಸ್ವಿಯಾಗಲು Azure AI + AZD ಸಮುದಾಯವು ಸಹಾಯ ಮಾಡಲು ಇಲ್ಲಿದೆ!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->