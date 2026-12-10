# Azure Developer CLI ಮೂಲಕ AI ಮಾದರಿಗಳ ನಿಯೋಜನೆ

**ಅಧ್ಯಾಯದ ನ್ಯಾವಿಗೇಶನ್:**
- **📚 ಕೋರ್ಸ್ ಮುಖಪುಟ**: [ಆರಂಭಿಕರಿಗಾಗಿ AZD](../../README.md)
- **📖 ಪ್ರಸ್ತುತ ಅಧ್ಯಾಯ**: ಅಧ್ಯಾಯ 2 - AI-ಪ್ರಥಮ ಅಭಿವೃದ್ಧಿ
- **⬅ಹಿಂದಿನದು**: [AI ಏಜೆಂಟ್‌ಗಳು](agents.md)
- **➡ಮುಂದಿನದು**: [AI ಕಾರ್ಯಾಗಾರ ಪ್ರಯೋಗಾಲಯ](ai-workshop-lab.md)
- **🚀 ಮುಂದಿನ ಅಧ್ಯಾಯ**: [ಅಧ್ಯಾಯ 3: ಸಂರಚನೆ](../chapter-03-configuration/configuration.md)

ಈ ಮಾರ್ಗದರ್ಶಿಯು ಮಾದರಿ ಆಯ್ಕೆಯಿಂದ ಹಿಡಿದು ಉತ್ಪಾದನಾ ನಿಯೋಜನೆ ಮಾದರಿಗಳವರೆಗೆ, AZD ಟೆಂಪ್ಲೇಟ್‌ಗಳನ್ನು ಬಳಸಿಕೊಂಡು AI ಮಾದರಿಗಳನ್ನು ನಿಯೋಜಿಸಲು ಸಮಗ್ರ ಸೂಚನೆಗಳನ್ನು ಒದಗಿಸುತ್ತದೆ.

> **ಬಿಡುಗಡೆ ಪರಿಶೀಲನೆ (2026-11-04):** ಸಂಬಂಧಿತ CLI ಬದಲಾವಣೆಗಳನ್ನು ಇದರೊಂದಿಗೆ ಪರಿಶೀಲಿಸಲಾಗಿದೆ `azd` `1.37.2`; ಮಾದರಿಗಳ ಲಭ್ಯತೆ, ಆವೃತ್ತಿಗಳು ಮತ್ತು ಕೋಟಾ ಪ್ರದೇಶ ಹಾಗೂ ಚಂದಾದಾರಿಕೆಯನ್ನು ಅವಲಂಬಿಸಿರುತ್ತವೆ. `azd deploy --timeout <seconds>` ಸೇವೆಯ ನಿಯೋಜನಾ ಅವಧಿಯನ್ನು ನಿಯಂತ್ರಿಸುತ್ತದೆ; ಏಜೆಂಟ್ ಸಕ್ರಿಯಗೊಳ್ಳುತ್ತದೆ ಎಂಬ ಖಾತರಿ ನೀಡುವುದಿಲ್ಲ. ನೋಡಿ [ಪ್ರಸ್ತುತ ಬಿಡುಗಡೆ ಟಿಪ್ಪಣಿಗಳು ಮತ್ತು AI ವಲಸೆ ಮಾರ್ಗದರ್ಶನ](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

## ಪರಿವಿಡಿ

- [ಮಾದರಿ ಆಯ್ಕೆ ತಂತ್ರ](#model-selection-strategy)
- [AI ಮಾದರಿಗಳಿಗಾಗಿ AZD ಸಂರಚನೆ](#azd-configuration-for-ai-models)
- [ನಿಯೋಜನೆ ಮಾದರಿಗಳು](#deployment-patterns)
- [ಮಾದರಿ ನಿರ್ವಹಣೆ](#model-management)
- [ಉತ್ಪಾದನಾ ಪರಿಗಣನೆಗಳು](#production-considerations)
- [ಮೇಲ್ವಿಚಾರಣೆ ಮತ್ತು ವೀಕ್ಷಣೀಯತೆ](#monitoring-and-observability)

## ಮಾದರಿ ಆಯ್ಕೆ ತಂತ್ರ

### Microsoft Foundryಯಲ್ಲಿನ Azure OpenAI ಮಾದರಿಗಳು

ನಿಮ್ಮ ಬಳಕೆಯ ಸಂದರ್ಭಕ್ಕೆ ಸೂಕ್ತವಾದ ಮಾದರಿಯನ್ನು ಆಯ್ಕೆಮಾಡಿ:

Bicepನಲ್ಲಿ ಮಾದರಿ ನಿಯೋಜನೆಗಳನ್ನು ಘೋಷಿಸಿ (ಕೆಳಗೆ), ಯಾದೃಚ್ಛಿಕ `services.*.config.AZURE_OPENAI_MODELS` ಸೆಟ್ಟಿಂಗ್‌ಗಳಲ್ಲಿ ಅಲ್ಲ. ಇಂತಹ ಸೆಟ್ಟಿಂಗ್ ಅನ್ನು ಮಾದರಿ ಸಂಪನ್ಮೂಲಗಳ ಪಟ್ಟಿಯೆಂದು AZD ಅರ್ಥೈಸುವುದಿಲ್ಲ. ಸೇವೆಯ `project` ಅಪ್ಲಿಕೇಶನ್ ಮೂಲವನ್ನು ಸೂಚಿಸುತ್ತದೆ; ಅದರ `infra/` ಡೈರೆಕ್ಟರಿಯನ್ನು ಅಲ್ಲ.

ಉದಾಹರಣೆಗಳು ಪ್ರಕಟಿತ `gpt-4.1-mini` ಆವೃತ್ತಿ **`2025-04-14`** ಮತ್ತು ಎಂಬೆಡಿಂಗ್ ಆವೃತ್ತಿಯನ್ನು ಬಳಸುತ್ತವೆ **`1`**. ನಿಮ್ಮ ಗುರಿ ಪ್ರದೇಶದಲ್ಲಿ ಮಾದರಿ ಆವೃತ್ತಿ ಮತ್ತು ನಿಯೋಜನೆ SKU ಬೆಂಬಲಿತವಾಗಿವೆಯೇ ಎಂದು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ/ಸಂಪನ್ಮೂಲಗಳನ್ನು ಒದಗಿಸುವ ಮೊದಲು ಖಾತೆಯನ್ನು ಪರಿಶೀಲಿಸಿ.

### ಮಾದರಿ ಸಾಮರ್ಥ್ಯ ಯೋಜನೆ

| ಮಾದರಿ ಪ್ರಕಾರ | ಬಳಕೆಯ ಸಂದರ್ಭ | ಉದಾಹರಣೆಯ ಟೋಕನ್ ಬೇಡಿಕೆ | ವೆಚ್ಚದ ಪರಿಗಣನೆಗಳು |
|------------|----------|---------------------|-------------------|
| gpt-4.1-mini | ಚಾಟ್, ಪ್ರಶ್ನೋತ್ತರ | 10,000-50,000 TPM | ನಿಮ್ಮ ಕೆಲಸದ ಹೊರೆಗೆ ವೆಚ್ಚ ಮತ್ತು ಗುಣಮಟ್ಟವನ್ನು ಮಾನದಂಡಗಳ ಮೂಲಕ ಪರಿಶೀಲಿಸಿ |
| gpt-4.1 | ಸಂಕೀರ್ಣ ಕಾರ್ಯಗಳು | 20,000-100,000 TPM | ಟೋಕನ್ ವೆಚ್ಚಕ್ಕೆ ಹೋಲಿಸಿ ಗುಣಮಟ್ಟದ ಸುಧಾರಣೆಯನ್ನು ಮೌಲ್ಯಮಾಪನ ಮಾಡಿ |
| text-embedding-3-large | ಹುಡುಕಾಟ, RAG | 30,000-120,000 TPM | ಪ್ರಶ್ನೆಗಳ ಜೊತೆಗೆ ಡೇಟಾ ಒಳಸೇರಿಸುವಿಕೆಯನ್ನೂ ಪರಿಗಣಿಸಿ |
| Whisper | ಧ್ವನಿಯಿಂದ ಪಠ್ಯಕ್ಕೆ | ಆಡಿಯೊ ಅವಧಿ ಮತ್ತು ವಿನಂತಿ ಮಿತಿಗಳ ಆಧಾರದಲ್ಲಿ ಯೋಜಿಸಿ | ಪಠ್ಯ ಮಾದರಿಯ TPM ಸಾಮರ್ಥ್ಯ ಸೂತ್ರವನ್ನು ಅನ್ವಯಿಸಬೇಡಿ |

TPM ಎಂದರೆ ಪ್ರತಿ ನಿಮಿಷದ ಟೋಕನ್‌ಗಳು. ಈ Standard ಪಠ್ಯ ನಿಯೋಜನೆಗಳಿಗೆ, ARM `sku.capacity` ಇದನ್ನು **1,000-TPM ಘಟಕಗಳಲ್ಲಿ**, ಪ್ರತ್ಯೇಕ TPM ಸಾಮರ್ಥ್ಯವಾಗಿ ಅಲ್ಲ (ಸಾಮರ್ಥ್ಯ `10` ಎಂದರೆ 10,000 TPM). RPM-ನಿಂದ-TPM ಅನುಪಾತಗಳು ಮಾದರಿಯನ್ನು ಅವಲಂಬಿಸಿ ಬದಲಾಗುತ್ತವೆ/ನಿಯೋಜನೆ ಪ್ರಕಾರ; ಎರಡೂ ಮಿತಿಗಳನ್ನು ಪರಿಶೀಲಿಸಿ [ಕೋಟಾ ದಸ್ತಾವೇಜೀಕರಣ](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic). ಈ ವ್ಯಾಪ್ತಿಗಳು ಉದಾಹರಣೆಗಳು ಮಾತ್ರ; ಸಾಮರ್ಥ್ಯ ಗಾತ್ರ ನಿರ್ಧಾರಕ್ಕೆ ಶಿಫಾರಸುಗಳಲ್ಲ.

## AI ಮಾದರಿಗಳಿಗಾಗಿ AZD ಸಂರಚನೆ

### Bicep ಟೆಂಪ್ಲೇಟ್ ಸಂರಚನೆ

Bicep ಟೆಂಪ್ಲೇಟ್‌ಗಳ ಮೂಲಕ ಮಾದರಿ ನಿಯೋಜನೆಗಳನ್ನು ರಚಿಸಿ:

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

ಇದು ಸಂಪನ್ಮೂಲ ಗುಂಪಿಗೆ ವ್ಯಾಪ್ತಿಗೊಳಿಸಿದ **ಅಭಿವೃದ್ಧಿ ಮೂಲಸೌಕರ್ಯದ ಉದಾಹರಣೆ**, ಸಂಪೂರ್ಣ AZD ಅಪ್ಲಿಕೇಶನ್ ಟೆಂಪ್ಲೇಟ್ ಅಲ್ಲ. ಈ ಖಾತೆಯು ಸಾರ್ವಜನಿಕ ನೆಟ್‌ವರ್ಕ್ ಪ್ರವೇಶವನ್ನು ಅನುಮತಿಸುತ್ತದೆ ಮತ್ತು ಕರೆ ಮಾಡುವವರಿಗೆ Entra ID/RBAC ದೃಢೀಕರಣವನ್ನು (`Cognitive Services OpenAI User` ಅಗತ್ಯಪಡಿಸುತ್ತದೆ). ಉತ್ಪಾದನಾ ಪರಿಸರಕ್ಕೆ ಅಧ್ಯಾಯ 8ರಲ್ಲಿ ವಿವರಿಸಿರುವ ಖಾಸಗಿ ಎಂಡ್‌ಪಾಯಿಂಟ್, DNS ಮತ್ತು ಅಪ್ಲಿಕೇಶನ್ ಸಂಪರ್ಕದ ಅಗತ್ಯವಿದೆ. AZDಗೆ ಮುಖ್ಯ ಟೆಂಪ್ಲೇಟ್‌ನ/ಪ್ಯಾರಾಮೀಟರ್ ಮ್ಯಾಪಿಂಗ್ ಮತ್ತು ಅಪ್ಲಿಕೇಶನ್ ಹೋಸ್ಟ್ ಸಂಪನ್ಮೂಲಗಳೂ ಬೇಕಾಗುತ್ತವೆ; ಸಂಪೂರ್ಣ ನಿಯೋಜನೆಗಾಗಿ ಕಾರ್ಯನಿರ್ವಹಿಸುವ ಮಾದರಿಯನ್ನು ಬಳಸಿ.

### ಪರಿಸರ ವೇರಿಯೇಬಲ್‌ಗಳು

ನಿಮ್ಮ ಅಪ್ಲಿಕೇಶನ್ ಪರಿಸರವನ್ನು ಸಂರಚಿಸಿ:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-4.1-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

ಇವುಗಳನ್ನು ಅಪ್ಲಿಕೇಶನ್‌ನಲ್ಲಿ ವ್ಯಾಖ್ಯಾನಿಸಿರುವ ಹೆಸರುಗಳಾಗಿವೆ; ಅವುಗಳನ್ನು ನಿಮ್ಮ ಹೋಸ್ಟ್ ಸಂರಚನೆಗೆ ಜೋಡಿಸಿ. ಕೆಳಗಿನ ಆರೋಗ್ಯ ಪರಿಶೀಲನೆಯಲ್ಲಿ ಬಳಸುವ Azure OpenAI v1 ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗೆ ದಿನಾಂಕ ಹೊಂದಿರುವ `api-version` ಪ್ರಶ್ನೆ ಪ್ಯಾರಾಮೀಟರ್ ಅಗತ್ಯವಿಲ್ಲ; ಹಳೆಯ `AzureOpenAI` ಕ್ಲೈಂಟ್‌ಗಳಿಗೆ ಅದು ಬೇಕಾಗುತ್ತದೆ; ಆದ್ದರಿಂದ ನಿಮ್ಮ ಅಪ್ಲಿಕೇಶನ್ ಬಳಸುವ API ತಲೆಮಾರನ್ನು ಅನುಸರಿಸಿ.

## ನಿಯೋಜನೆ ಮಾದರಿಗಳು

### ಮಾದರಿ 1: ಏಕ-ಪ್ರದೇಶ ನಿಯೋಜನೆ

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

ಇದಕ್ಕೆ ಸೂಕ್ತ:
- ಅಭಿವೃದ್ಧಿ ಮತ್ತು ಪರೀಕ್ಷೆ
- ಏಕ ಮಾರುಕಟ್ಟೆಯ ಅಪ್ಲಿಕೇಶನ್‌ಗಳು
- ವೆಚ್ಚ ಆಪ್ಟಿಮೈಜೇಶನ್

### ಮಾದರಿ 2: ಬಹು-ಪ್ರದೇಶ ನಿಯೋಜನೆ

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

ಬಿಡಲಾದ ಖಾತೆ ಗುಣಲಕ್ಷಣಗಳ/SKU ಅನ್ನು ಒದಗಿಸಬೇಕು; ಇಲ್ಲಿ ಬರೆದಿರುವಂತೆ ಈ ತುಣುಕು ನಿಯೋಜನೆಗೆ ಸಿದ್ಧವಾಗಿಲ್ಲ. ಪ್ರತಿ ಖಾತೆಯಲ್ಲೂ ಮಾದರಿಗಳನ್ನು ನಿಯೋಜಿಸಿ, ರೂಟಿಂಗ್/ಫೇಲ್‌ಓವರ್ ಮತ್ತು ಡೇಟಾ-ನಿವಾಸ ನಿಯಂತ್ರಣಗಳನ್ನು ಪ್ರತ್ಯೇಕವಾಗಿ ಅಳವಡಿಸಿ.

ಇದಕ್ಕೆ ಸೂಕ್ತ:
- ಜಾಗತಿಕ ಅಪ್ಲಿಕೇಶನ್‌ಗಳು
- ಹೆಚ್ಚಿನ ಲಭ್ಯತೆಯ ಅಗತ್ಯತೆಗಳು
- ಲೋಡ್ ಹಂಚಿಕೆ

### ಮಾದರಿ 3: ಹೈಬ್ರಿಡ್ ನಿಯೋಜನೆ

Microsoft Foundry ಮಾದರಿಗಳನ್ನು ಇತರ AI ಸೇವೆಗಳೊಂದಿಗೆ ಸಂಯೋಜಿಸಿ:

ಕೆಳಗಿನ ತುಣುಕುಗಳು ಹೆಸರುಗಳು ಮತ್ತು `location` ಅವುಗಳನ್ನು ಒಳಗೊಂಡಿರುವ ಟೆಂಪ್ಲೇಟ್ ಒದಗಿಸುತ್ತದೆ ಎಂದು ಊಹಿಸುತ್ತವೆ.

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

## ಮಾದರಿ ನಿರ್ವಹಣೆ

### ಆವೃತ್ತಿ ನಿಯಂತ್ರಣ

ನಿಮ್ಮ ಅಪ್ಲಿಕೇಶನ್ ಸಂರಚನೆ ಅಥವಾ IaCನಲ್ಲಿ ಮಾದರಿ ಆವೃತ್ತಿಗಳನ್ನು ದಾಖಲಿಸಿ. ಈ JSON ಒಂದು **ಅಪ್ಲಿಕೇಶನ್‌ನಲ್ಲಿ ವ್ಯಾಖ್ಯಾನಿಸಿರುವ ಉದಾಹರಣೆ**, ಅಂತರ್ನಿರ್ಮಿತ AZD ಮಾದರಿ ಸ್ಕೀಮಾ ಅಲ್ಲ; ಫಾಲ್‌ಬ್ಯಾಕ್ ಅನ್ನು ಸ್ಪಷ್ಟವಾಗಿ ಅಳವಡಿಸಿ ನಿಯೋಜಿಸಬೇಕು:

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

### ಮಾದರಿ ನವೀಕರಣಗಳು

ಓದಲು ಮಾತ್ರದ ಲಭ್ಯತೆ ಪರಿಶೀಲನೆಗಾಗಿ AZD ಹುಕ್ ಬಳಸಿ, ನಂತರ IaC ಅನ್ನು ನವೀಕರಿಸಿ ಮತ್ತು ಒದಗಿಸಿ:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-4.1-mini']"

```

ಚಲಾಯಿಸಿ `azd up` **ಹೊರಗೆ** ಬದಲಾಗಿರುವ ಮಾದರಿ ಮೂಲಸೌಕರ್ಯವನ್ನು ಅನ್ವಯಿಸಿ ಕೋಡ್ ನಿಯೋಜಿಸಲು ಹುಕ್‌ನ `azd deploy` ಅನ್ನು ಬಳಸಬೇಡಿ `predeploy` ಹುಕ್‌ನಿಂದ: ಅದು ಅದೇ ಹುಕ್ ಅನ್ನು ಪುನರಾವರ್ತಿತವಾಗಿ ಪ್ರಚೋದಿಸುತ್ತದೆ. `azd deploy --timeout 1800` ಅಪ್ಲಿಕೇಶನ್ ನಿಯೋಜನೆಯ ಕಾಲಮಿತಿಯನ್ನು ವಿಸ್ತರಿಸುತ್ತದೆ; ಅದು Bicep ಸಂಪನ್ಮೂಲಗಳನ್ನು ನವೀಕರಿಸುವುದಿಲ್ಲ.

### A/B ಪರೀಕ್ಷೆ

ಕೆಳಗಿನ ಉದಾಹರಣೆಯ ಸಂಪನ್ಮೂಲವು ನಿಯೋಜನೆಯ ಹೆಸರು ಮತ್ತು ಸಾಮರ್ಥ್ಯವನ್ನು ಆಯ್ಕೆಮಾಡುತ್ತದೆ; ಇದು **ಒಂದು** ನಿಯೋಜನೆಯನ್ನು ಸೃಷ್ಟಿಸುತ್ತದೆ; A/B ಪರೀಕ್ಷೆಯನ್ನಲ್ಲ. ನೈಜ ಪ್ರಯೋಗಕ್ಕಾಗಿ, ಎರಡು ವಿಭಿನ್ನ ನಿಯೋಜನೆ ಸಂಪನ್ಮೂಲಗಳನ್ನು ಒದಗಿಸಿ, ನಿಯಂತ್ರಿತ ಪ್ರಮಾಣದ ವಿನಂತಿಗಳನ್ನು ಪ್ರತಿಯೊಂದಕ್ಕೂ ಕಳುಹಿಸಿ, ಗುಣಮಟ್ಟ, ವಿಳಂಬ ಮತ್ತು ವೆಚ್ಚವನ್ನು ಹೋಲಿಸಿ. ಇದು ಖಾತೆಯ ಉದಾಹರಣೆಯಲ್ಲಿನ `openAi` ಅನ್ನು ಬಳಸುತ್ತದೆ:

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

## ಉತ್ಪಾದನಾ ಪರಿಗಣನೆಗಳು

### ಸಾಮರ್ಥ್ಯ ಯೋಜನೆ

ಬಳಕೆಯ ಮಾದರಿಗಳ ಆಧಾರದಲ್ಲಿ ಅಗತ್ಯವಿರುವ ಸಾಮರ್ಥ್ಯವನ್ನು ಲೆಕ್ಕಹಾಕಿ:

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

ನಿರೀಕ್ಷಿತ ಔಟ್‌ಪುಟ್: `Required capacity: 9100 TPM`. 1,000-TPM ಸಾಮರ್ಥ್ಯ ಘಟಕಗಳನ್ನು ಬಳಸಿ, ಕನಿಷ್ಠ `10`ಕ್ಕೆ ಮೇಲಕ್ಕೆ ಪೂರ್ಣಾಂಕಗೊಳಿಸಿ; ನಂತರ ಮಾದರಿ-ನಿರ್ದಿಷ್ಟ RPM ಮತ್ತು ಸೇವೆಯ ದರ-ಮಿತಿ ಅಂದಾಜನ್ನು ಪರಿಶೀಲಿಸಿ (ಕೋರಿದ ಔಟ್‌ಪುಟ್ ಬಜೆಟ್‌ನ್ನೂ ಒಳಗೊಂಡಂತೆ). ಈ ಟೋಕನ್ ಬೇಡಿಕೆಯ ಅಂದಾಜು ಥ್ರಾಟ್ಲಿಂಗ್ ಆಗುವುದಿಲ್ಲ ಎಂಬ ಖಾತರಿಯಲ್ಲ.

### ಸ್ವಯಂ-ಸ್ಕೇಲಿಂಗ್ ಸಂರಚನೆ

Container Appsಗಾಗಿ ಸ್ವಯಂ-ಸ್ಕೇಲಿಂಗ್ ಅನ್ನು ಸಂರಚಿಸಿ:

**ಅಪೂರ್ಣ ಸಂಪನ್ಮೂಲ:** ಈ `template.scale` ಸೆಟ್ಟಿಂಗ್‌ಗಳನ್ನು ಸ್ಥಳ, ನಿರ್ವಹಿತ ಪರಿಸರ, ಕಂಟೇನರ್ ಇಮೇಜ್, ಸಂಪನ್ಮೂಲಗಳು ಮತ್ತು ಇನ್‌ಗ್ರೆಸ್ ಹೊಂದಿರುವ ಸಂಪೂರ್ಣ Container Appಗೆ ವಿಲೀನಗೊಳಿಸಿ. ರೆಪ್ಲಿಕಾಗಳನ್ನು ಸ್ಕೇಲ್ ಮಾಡುವುದರಿಂದ ಮಾದರಿ ಕೋಟಾ ಹೆಚ್ಚುವುದಿಲ್ಲ.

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

### ವೆಚ್ಚ ಆಪ್ಟಿಮೈಜೇಶನ್

ವೆಚ್ಚ ನಿಯಂತ್ರಣಗಳನ್ನು ಅಳವಡಿಸಿ:

**ಉದಾಹರಣೆಯ ಬಜೆಟ್ ಸಂಪನ್ಮೂಲ:** ಪ್ರಸ್ತುತ ತಿಂಗಳ ಮೊದಲ ದಿನವನ್ನು UTCಯಲ್ಲಿ `budgetStartDate` ಎಂದು ವ್ಯಾಖ್ಯಾನಿಸಿ (ಉದಾಹರಣೆಗೆ `2026-11-01T00:00:00Z` ಈ ಪರಿಶೀಲನೆಗಾಗಿ), ಮತ್ತು ಸಂಪರ್ಕ ವಿಳಾಸವನ್ನು ಬದಲಾಯಿಸಿ. ಪ್ರಾರಂಭ ದಿನಾಂಕವು ಸೇವೆಯ ಪ್ರಸ್ತುತ ದಿನಾಂಕ ನಿರ್ಬಂಧಗಳನ್ನು ಪೂರೈಸಬೇಕು. ತಡವಾಗಿ ಬರುವ ಬಿಲ್ಲಿಂಗ್ ಡೇಟಾದ ಆಧಾರದಲ್ಲಿ ಬಜೆಟ್‌ಗಳು ಎಚ್ಚರಿಕೆ ನೀಡುತ್ತವೆ; ವೆಚ್ಚವನ್ನು ನಿಲ್ಲಿಸುವುದಿಲ್ಲ.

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

## ಮೇಲ್ವಿಚಾರಣೆ ಮತ್ತು ವೀಕ್ಷಣೀಯತೆ

### Application Insights ಏಕೀಕರಣ

AI ಕೆಲಸದ ಹೊರೆಗಳಿಗಾಗಿ ಮೇಲ್ವಿಚಾರಣೆಯನ್ನು ಸಂರಚಿಸಿ:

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

ಈ ಸಂಪನ್ಮೂಲ ತುಣುಕು `applicationInsightsName`, `location`ಮತ್ತು ಈಗಾಗಲೇ ಇರುವ `logAnalyticsWorkspace`ಅನ್ನು ಊಹಿಸುತ್ತದೆ. ಇದು ಮೇಲ್ವಿಚಾರಣೆಯನ್ನು ಒದಗಿಸುತ್ತದೆ; ಆದರೆ ಅಪ್ಲಿಕೇಶನ್‌ಗೆ ಇನ್‌ಸ್ಟ್ರುಮೆಂಟೇಶನ್ ಸೇರಿಸುವುದಿಲ್ಲ ಅಥವಾ ಕಸ್ಟಮ್ ಮೆಟ್ರಿಕ್‌ಗಳನ್ನು ರಚಿಸುವುದಿಲ್ಲ.

### ಕಸ್ಟಮ್ ಮೆಟ್ರಿಕ್‌ಗಳು

AI-ನಿರ್ದಿಷ್ಟ ಮೆಟ್ರಿಕ್‌ಗಳನ್ನು ಟ್ರ್ಯಾಕ್ ಮಾಡಿ:

ಬೆಂಬಲಿತವಾದ [Azure Monitor OpenTelemetry ವಿತರಣೆ](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)ಅನ್ನು ಬಳಸಿ; ಹಳೆಯ `applicationinsights` Python SDK ಅನ್ನು ಅಲ್ಲ. ಸ್ಥಾಪಿಸಿ `azure-monitor-opentelemetry`, ಸಂರಚಿಸಿ `APPLICATIONINSIGHTS_CONNECTION_STRING`, ಮತ್ತು ಆರಂಭದಲ್ಲಿ ಒಮ್ಮೆ ಪ್ರಾರಂಭಿಸಿ:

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

ಇದು ಗುಣಲಕ್ಷಣಗಳ ಹೊರಸೂಸುವಿಕೆಯನ್ನು ತೋರಿಸುತ್ತದೆ; ನೈಜ ಮಾದರಿ-ಕರೆ ಇನ್‌ಸ್ಟ್ರುಮೆಂಟೇಶನ್ ಅನ್ನು ಅಲ್ಲ. ಅದರ ಅವಧಿಯನ್ನು ಅಳೆಯಲು ನೈಜ ವಿನಂತಿಯನ್ನು spanನಲ್ಲಿ ಸುತ್ತಿ; Application Insightsನಲ್ಲಿ `dependencies`/`traces` ಅನ್ನು ಪರಿಶೀಲಿಸಿ. ಸೂಕ್ಷ್ಮ ಡೇಟಾವನ್ನು ಹೊಂದಿರುವ ಪ್ರಾಂಪ್ಟ್‌ಗಳು, ಪ್ರತಿಕ್ರಿಯೆಗಳು, ಕೀಗಳು ಅಥವಾ ಕಚ್ಚಾ ವಿನಾಯಿತಿ ಸಂದೇಶಗಳನ್ನು ಕಳುಹಿಸಬೇಡಿ.

### ಆರೋಗ್ಯ ಪರಿಶೀಲನೆಗಳು

AI ಸೇವೆಯ ಆರೋಗ್ಯ ಮೇಲ್ವಿಚಾರಣೆಯನ್ನು ಅಳವಡಿಸಿ:

ಸ್ಥಾಪಿಸಿ `fastapi`, `uvicorn`, `httpx`, ಮತ್ತು `azure-identity`. ಎಂಡ್‌ಪಾಯಿಂಟ್ ಅನ್ನು ಹೊಂದಿಸಿ/ಮೇಲಿನ ನಿಯೋಜನೆ ವೇರಿಯೇಬಲ್‌ಗಳು ಮತ್ತು ಕರೆ ಮಾಡುವವರಿಗೆ ನೀಡಿ `Cognitive Services OpenAI User`. ಈ **ಸಿದ್ಧತೆ ಪ್ರೋಬ್** Entra ID ಬಳಸಿ Azure OpenAI v1 ಡೇಟಾ ಪ್ಲೇನ್ ಅನ್ನು ಸಂಪರ್ಕಿಸುತ್ತದೆ; ಇದರಿಂದ ಬಿಲ್ ವಿಧಿಸಬಹುದಾದ ಮಾದರಿ ಕರೆ ನಡೆಯುತ್ತದೆ. ಹೀಗೆ ಚಲಾಯಿಸಿ `uvicorn health:app` ಇದಾಗಿ ಉಳಿಸಿದ ನಂತರ `health.py`. ಪ್ರತ್ಯೇಕ, ಲಘುವಾದ ಲೈವ್‌ನೆಸ್ ಪರಿಶೀಲನೆಯನ್ನು ಬಳಸಿ; ದರ-ಮಿತಿಗೊಳಿಸಿ/ಸಿದ್ಧತೆ ಫಲಿತಾಂಶಗಳನ್ನು ಕ್ಯಾಶ್ ಮಾಡಿ; ಪ್ರವೇಶ ನಿಯಂತ್ರಣವಿಲ್ಲದೆ ಈ ಮಾರ್ಗವನ್ನು ಸಾರ್ವಜನಿಕವಾಗಿ ಬಹಿರಂಗಪಡಿಸಬೇಡಿ.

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

ನಿರೀಕ್ಷಿತ ಫಲಿತಾಂಶ: `GET /health/ai-models` ಹಿಂದಿರುಗಿಸುತ್ತದೆ `200 {"status":"healthy"}` ಸಂರಚಿಸಿದ ಚಾಟ್ ನಿಯೋಜನೆ ಬಳಸಲು ಸಾಧ್ಯವಿದ್ದಾಗ, ಅಥವಾ `503` ಅಪ್‌ಸ್ಟ್ರೀಮ್ ವಿವರಗಳನ್ನು ಬಹಿರಂಗಪಡಿಸದೆ. ನಿಯೋಜನೆಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡುವುದು ನಿರ್ವಹಣಾ-ಪ್ಲೇನ್ ಕಾರ್ಯಾಚರಣೆ; ಅದು ಮಾನ್ಯ ಡೇಟಾ-ಪ್ಲೇನ್ ಆರೋಗ್ಯ ಪರಿಶೀಲನೆಯಲ್ಲ.

## ಮುಂದಿನ ಹಂತಗಳು

1. **ಪರಿಶೀಲಿಸಿ [Microsoft Foundry ಏಕೀಕರಣ ಮಾರ್ಗದರ್ಶಿ](microsoft-foundry-integration.md)** ಸೇವಾ ಏಕೀಕರಣದ ಮಾದರಿಗಳಿಗಾಗಿ
2. **ಪೂರ್ಣಗೊಳಿಸಿ [AI ಕಾರ್ಯಾಗಾರ ಪ್ರಯೋಗಾಲಯ](ai-workshop-lab.md)** ಪ್ರಾಯೋಗಿಕ ಅನುಭವಕ್ಕಾಗಿ
3. **ಅಳವಡಿಸಿ [ಉತ್ಪಾದನಾ AI ಅಭ್ಯಾಸಗಳು](../chapter-08-production/production-ai-practices.md)** ಎಂಟರ್‌ಪ್ರೈಸ್ ನಿಯೋಜನೆಗಳಿಗಾಗಿ
4. **ಅನ್ವೇಷಿಸಿ [AI ದೋಷನಿವಾರಣೆ ಮಾರ್ಗದರ್ಶಿ](../chapter-07-troubleshooting/ai-troubleshooting.md)** ಸಾಮಾನ್ಯ ಸಮಸ್ಯೆಗಳಿಗಾಗಿ

## ಸಂಪನ್ಮೂಲಗಳು

- [Microsoft Foundry ಮಾದರಿಗಳ ಲಭ್ಯತೆ](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Azure Developer CLI ದಸ್ತಾವೇಜೀಕರಣ](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Container Apps ಸ್ಕೇಲಿಂಗ್](https://learn.microsoft.com/azure/container-apps/scale-app)
- [AI ಮಾದರಿ ವೆಚ್ಚ ಆಪ್ಟಿಮೈಜೇಶನ್](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**ಅಧ್ಯಾಯದ ನ್ಯಾವಿಗೇಶನ್:**
- **📚 ಕೋರ್ಸ್ ಮುಖಪುಟ**: [ಆರಂಭಿಕರಿಗಾಗಿ AZD](../../README.md)
- **📖 ಪ್ರಸ್ತುತ ಅಧ್ಯಾಯ**: ಅಧ್ಯಾಯ 2 - AI-ಪ್ರಥಮ ಅಭಿವೃದ್ಧಿ
- **⬅ಹಿಂದಿನದು**: [AI ಏಜೆಂಟ್‌ಗಳು](agents.md)
- **➡ಮುಂದಿನದು**: [AI ಕಾರ್ಯಾಗಾರ ಪ್ರಯೋಗಾಲಯ](ai-workshop-lab.md)
- **🚀 ಮುಂದಿನ ಅಧ್ಯಾಯ**: [ಅಧ್ಯಾಯ 3: ಸಂರಚನೆ](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->