# Azure Developer CLI ಬಳಸಿ AI ಮಾದರಿ ನಿಯೋಜನೆ

**ಅಧ್ಯಾಯ ನ್ಯಾವಿಗೇಶನ್:**
- **📚 ಕೋರ್ಸ್ ಮುಖಪುಟ**: [ಆರಂಭಿಕರಿಗಾಗಿ AZD](../../README.md)
- **📖 ಪ್ರಸ್ತುತ ಅಧ್ಯಾಯ**: ಅಧ್ಯಾಯ 2 - AI-ಪ್ರಥಮ ಅಭಿವೃದ್ಧಿ
- **⬅️ ಹಿಂದಿನದು**: [AI ಏಜೆಂಟ್‌ಗಳು](agents.md)
- **➡️ ಮುಂದಿನದು**: [AI ಕಾರ್ಯಾಗಾರ ಪ್ರಯೋಗಾಲಯ](ai-workshop-lab.md)
- **🚀 ಮುಂದಿನ ಅಧ್ಯಾಯ**: [ಅಧ್ಯಾಯ 3: ಸಂರಚನೆ](../chapter-03-configuration/configuration.md)

ಈ ಮಾರ್ಗದರ್ಶಿ, ಮಾದರಿ ಆಯ್ಕೆಯಿಂದ ಹಿಡಿದು ಉತ್ಪಾದನಾ ನಿಯೋಜನೆ ಮಾದರಿಗಳವರೆಗೆ, AZD ಟೆಂಪ್ಲೇಟ್‌ಗಳನ್ನು ಬಳಸಿಕೊಂಡು AI ಮಾದರಿಗಳನ್ನು ನಿಯೋಜಿಸಲು ಸಮಗ್ರ ಸೂಚನೆಗಳನ್ನು ಒದಗಿಸುತ್ತದೆ.

> **ಬಿಡುಗಡೆ ಪರಿಶೀಲನೆ (2026-11-04):** ಸಂಬಂಧಿತ CLI ಬದಲಾವಣೆಗಳನ್ನು ಇವುಗಳೊಂದಿಗೆ ಪರಿಶೀಲಿಸಲಾಗಿದೆ `azd` `1.37.2`; ಮಾದರಿಗಳ ಲಭ್ಯತೆ, ಆವೃತ್ತಿಗಳು ಮತ್ತು ಕೋಟಾ ಪ್ರದೇಶ ಹಾಗೂ ಚಂದಾದಾರಿಕೆಯನ್ನು ಅವಲಂಬಿಸಿರುತ್ತವೆ. `azd deploy --timeout <seconds>` ಸೇವೆಯ ನಿಯೋಜನೆ ಅವಧಿಯನ್ನು ನಿಯಂತ್ರಿಸುತ್ತದೆ; ಏಜೆಂಟ್ ಸಕ್ರಿಯಗೊಳ್ಳುವುದಕ್ಕೆ ಇದು ಖಾತರಿಯಲ್ಲ. ನೋಡಿ [ಪ್ರಸ್ತುತ ಬಿಡುಗಡೆ ಟಿಪ್ಪಣಿಗಳು ಮತ್ತು AI ವಲಸೆ ಮಾರ್ಗದರ್ಶನ](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

> **ಮಾದರಿ ನವೀಕರಣ (2026-12-10):** ಕೆಳಗಿನ ಉದಾಹರಣೆಗಳು ಕ್ಯಾಟಲಾಗ್‌ನಲ್ಲಿ ಪರಿಶೀಲಿಸಲಾದ GA ಮಾದರಿಗಳನ್ನು ಬಳಸುತ್ತವೆ,
> ಈಗ GPT-4.1 ಆವೃತ್ತಿಗಳೆಂದು ಗುರುತಿಸಲ್ಪಟ್ಟಿರುವುದನ್ನು ಅಲ್ಲ `Legacy`. ಜೀವನಚಕ್ರವನ್ನು ಪರಿಶೀಲಿಸಿ **ಮತ್ತು** SKU/ಕೋಟಾವನ್ನು,
> ಪ್ರತಿ ನಿಯೋಜನೆಗೂ ಮೊದಲು; ಹಳೆಯ, ಅಸಮ್ಮತಿಗೊಳಿಸಲಾದ ಮತ್ತು ನಿವೃತ್ತ ಆವೃತ್ತಿಗಳನ್ನು ಹೊರತುಪಡಿಸಿ. ಸಂಪೂರ್ಣ
> ಪಾಸ್‌ವರ್ಡ್‌ರಹಿತ ಪ್ರಾಜೆಕ್ಟ್ ಮತ್ತು ಪ್ರಸ್ತುತ v1 ಕ್ಲೈಂಟ್‌ಗಾಗಿ, ಬಳಸಿ
> [ಸ್ಥಳೀಯ ಚಾಟ್ ಮಾದರಿ](../../examples/azure-openai-chat/README.md).

## ವಿಷಯ ಸೂಚಿ

- [ಮಾದರಿ ಆಯ್ಕೆ ತಂತ್ರ](#model-selection-strategy)
- [AI ಮಾದರಿಗಳಿಗಾಗಿ AZD ಸಂರಚನೆ](#azd-configuration-for-ai-models)
- [ನಿಯೋಜನೆ ಮಾದರಿಗಳು](#deployment-patterns)
- [ಮಾದರಿ ನಿರ್ವಹಣೆ](#model-management)
- [ಉತ್ಪಾದನಾ ಪರಿಗಣನೆಗಳು](#production-considerations)
- [ಮೇಲ್ವಿಚಾರಣೆ ಮತ್ತು ವೀಕ್ಷಣೀಯತೆ](#monitoring-and-observability)

## ಮಾದರಿ ಆಯ್ಕೆ ತಂತ್ರ

### Microsoft Foundryಯಲ್ಲಿನ Azure OpenAI ಮಾದರಿಗಳು

ನಿಮ್ಮ ಬಳಕೆಯ ಉದ್ದೇಶಕ್ಕೆ ಸರಿಯಾದ ಮಾದರಿಯನ್ನು ಆರಿಸಿ:

Bicepನಲ್ಲಿ ಮಾದರಿ ನಿಯೋಜನೆಗಳನ್ನು ಘೋಷಿಸಿ (ಕೆಳಗೆ), ಮನಬಂದಂತೆ ಆಯ್ಕೆ ಮಾಡಿದ `services.*.config.AZURE_OPENAI_MODELS` ಸೆಟ್ಟಿಂಗ್‌ಗಳಲ್ಲಿ ಅಲ್ಲ. ಇಂತಹ ಸೆಟ್ಟಿಂಗ್ ಅನ್ನು ಮಾದರಿ ಸಂಪನ್ಮೂಲಗಳ ಪಟ್ಟಿಯೆಂದು AZD ಅರ್ಥೈಸುವುದಿಲ್ಲ. ಸೇವೆಯ `project` ಅಪ್ಲಿಕೇಶನ್ ಮೂಲಕ್ಕೆ ಸೂಚಿಸುತ್ತದೆ; ಅದರ `infra/` ಡೈರೆಕ್ಟರಿಗೆ ಅಲ್ಲ.

ಉದಾಹರಣೆಗಳಲ್ಲಿ ಬಳಸಿರುವುದು `gpt-5.4-mini` ಆವೃತ್ತಿ **`2026-03-17`**, `gpt-6.1-sol` ಆವೃತ್ತಿ
**`2026-09-29`**, ಮತ್ತು ಎಂಬೆಡಿಂಗ್ ಆವೃತ್ತಿ **`1`**. ಅವುಗಳನ್ನು ಹೀಗೆ ಪಟ್ಟಿ ಮಾಡಲಾಗಿತ್ತು
`GenerallyAvailable` ಪರಿಶೀಲನೆಯ ಸಮಯದಲ್ಲಿ East US 2ನಲ್ಲಿ. ಒದಗಿಸುವ ಮೊದಲು ಪ್ರತಿಯೊಂದು ನಿಖರ ಮಾದರಿ ಆವೃತ್ತಿಯನ್ನು ದೃಢೀಕರಿಸಿ
ಮತ್ತು ನಿಮ್ಮ ಪ್ರದೇಶದ ನಿಯೋಜನೆ SKU ಅನ್ನು/ಖಾತೆಯಲ್ಲಿ ಪರಿಶೀಲಿಸಿ.

### ಮಾದರಿ ಸಾಮರ್ಥ್ಯ ಯೋಜನೆ

| ಮಾದರಿ ಪ್ರಕಾರ | ಬಳಕೆಯ ಉದ್ದೇಶ | ಸೂಚಕ ಟೋಕನ್ ಬೇಡಿಕೆ | ವೆಚ್ಚದ ಪರಿಗಣನೆಗಳು |
|------------|----------|---------------------|-------------------|
| gpt-5.4-mini | ಚಾಟ್, ಪ್ರಶ್ನೋತ್ತರ | 10,000-50,000 TPM | ನಿಮ್ಮ ಕಾರ್ಯಭಾರಕ್ಕೆ ವೆಚ್ಚ ಮತ್ತು ಗುಣಮಟ್ಟವನ್ನು ಮಾನದಂಡಗಳ ಮೂಲಕ ಹೋಲಿಸಿ |
| gpt-6.1-sol | ಸಂಕೀರ್ಣ ಕಾರ್ಯಗಳು | 20,000-100,000 TPM | ಟೋಕನ್ ವೆಚ್ಚಕ್ಕೆ ಹೋಲಿಸಿ ಗುಣಮಟ್ಟದ ಸುಧಾರಣೆಗಳನ್ನು ಮೌಲ್ಯಮಾಪನ ಮಾಡಿ |
| text-embedding-3-large | ಹುಡುಕಾಟ, RAG | 30,000-120,000 TPM | ಪ್ರಶ್ನೆಗಳ ಸಂಚಾರದ ಜೊತೆಗೆ ಡೇಟಾ ಒಳಸೇರಿಸುವಿಕೆಯನ್ನೂ ಪರಿಗಣಿಸಿ |
| Whisper | ಧ್ವನಿಯಿಂದ ಪಠ್ಯಕ್ಕೆ | ಆಡಿಯೊ ಅವಧಿ ಮತ್ತು ವಿನಂತಿ ಮಿತಿಗಳ ಆಧಾರದಲ್ಲಿ ಯೋಜಿಸಿ | ಪಠ್ಯ ಮಾದರಿಯ TPM ಸಾಮರ್ಥ್ಯ ಸೂತ್ರವನ್ನು ಅನ್ವಯಿಸಬೇಡಿ |

TPM ಎಂದರೆ ನಿಮಿಷಕ್ಕೆ ಟೋಕನ್‌ಗಳು. ARM `sku.capacity` ಬಳಸುವುದು **ಮಾದರಿ/SKU-ನಿರ್ದಿಷ್ಟ ಘಟಕಗಳನ್ನು**,
ಕಚ್ಚಾ TPM ಅಲ್ಲ. ಆಧುನಿಕ ತಾರ್ಕಿಕ
ಮಾದರಿಗಾಗಿ ಒಂದು ಘಟಕ ಎಂದರೆ ಯಾವಾಗಲೂ 1,000 TPM ಎಂದು ಊಹಿಸಬೇಡಿ. ಪ್ರತಿ ಘಟಕದ TPM ಮತ್ತು ಪ್ರತಿ ಘಟಕದ RPM ಅನ್ನು
[ಕೋಟಾ ದಸ್ತಾವೇಜನ್ನು](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic).
ಪರಿಶೀಲಿಸಿ. ಈ ವ್ಯಾಪ್ತಿಗಳು ಸೂಚಕ ಬೇಡಿಕೆಯನ್ನು ತೋರಿಸುತ್ತವೆ; ಸಾಮರ್ಥ್ಯ ಗಾತ್ರದ ಶಿಫಾರಸುಗಳಲ್ಲ.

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

ಇದು ಸಂಪನ್ಮೂಲ ಗುಂಪಿನ ವ್ಯಾಪ್ತಿಯ **ಅಭಿವೃದ್ಧಿ ಮೂಲಸೌಕರ್ಯದ ಉದಾಹರಣೆ**, ಸಂಪೂರ್ಣ AZD ಅಪ್ಲಿಕೇಶನ್ ಟೆಂಪ್ಲೇಟ್ ಅಲ್ಲ. ಖಾತೆಯು ಸಾರ್ವಜನಿಕ ನೆಟ್‌ವರ್ಕ್ ಪ್ರವೇಶವನ್ನು ಅನುಮತಿಸುತ್ತದೆ ಮತ್ತು Entra ID/RBAC ದೃಢೀಕರಣವನ್ನು (`Cognitive Services OpenAI User` ಕರೆಮಾಡುವವರಿಗೆ ಅಗತ್ಯವಾಗಿರುತ್ತದೆ). ಉತ್ಪಾದನೆಗೆ ಅಧ್ಯಾಯ 8ರಲ್ಲಿ ವಿವರಿಸಿದ ಖಾಸಗಿ ಎಂಡ್‌ಪಾಯಿಂಟ್, DNS ಮತ್ತು ಅಪ್ಲಿಕೇಶನ್ ಸಂಪರ್ಕ ಅಗತ್ಯ. AZDಗೆ ಮುಖ್ಯ ಟೆಂಪ್ಲೇಟ್‌ನ/ಪ್ಯಾರಾಮೀಟರ್ ಮ್ಯಾಪಿಂಗ್ ಮತ್ತು ಅಪ್ಲಿಕೇಶನ್-ಹೋಸ್ಟ್ ಸಂಪನ್ಮೂಲಗಳೂ ಬೇಕಾಗುತ್ತವೆ; ಸಂಪೂರ್ಣ ನಿಯೋಜನೆಗಾಗಿ ಕಾರ್ಯನಿರ್ವಹಿಸುವ ಮಾದರಿಯನ್ನು ಬಳಸಿ.

### ಪರಿಸರ ವೇರಿಯೇಬಲ್‌ಗಳು

ನಿಮ್ಮ ಅಪ್ಲಿಕೇಶನ್ ಪರಿಸರವನ್ನು ಸಂರಚಿಸಿ:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-5.4-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

ಇವು ಅಪ್ಲಿಕೇಶನ್ ವ್ಯಾಖ್ಯಾನಿಸಿದ ಹೆಸರುಗಳು; ಅವುಗಳನ್ನು ನಿಮ್ಮ ಹೋಸ್ಟ್ ಸಂರಚನೆಗೆ ಜೋಡಿಸಿ. ಕೆಳಗಿನ ಆರೋಗ್ಯ ಪರಿಶೀಲನೆಯಲ್ಲಿ ಬಳಸುವ Azure OpenAI v1 ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗೆ ದಿನಾಂಕಸಹಿತ `api-version` ಪ್ರಶ್ನೆ ಪ್ಯಾರಾಮೀಟರ್ ಅಗತ್ಯವಿಲ್ಲ; ಹಳೆಯ `AzureOpenAI` ಕ್ಲೈಂಟ್‌ಗಳಿಗೆ ಅದು ಬೇಕಾಗುತ್ತದೆ, ಆದ್ದರಿಂದ ನಿಮ್ಮ ಅಪ್ಲಿಕೇಶನ್ ಬಳಸುವ API ಪೀಳಿಗೆಯ ಮಾರ್ಗಸೂಚಿಯನ್ನು ಅನುಸರಿಸಿ.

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
      AZURE_OPENAI_CHAT_DEPLOYMENT: gpt-5.4-mini
```

ಇದಕ್ಕೆ ಸೂಕ್ತ:
- ಅಭಿವೃದ್ಧಿ ಮತ್ತು ಪರೀಕ್ಷೆ
- ಏಕ-ಮಾರುಕಟ್ಟೆಯ ಅಪ್ಲಿಕೇಶನ್‌ಗಳು
- ವೆಚ್ಚ ಆಪ್ಟಿಮೈಸೇಶನ್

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

ಬಿಡಲಾದ ಖಾತೆ ಗುಣಲಕ್ಷಣಗಳು/SKU ಅನ್ನು ಒದಗಿಸಬೇಕು; ಬರೆದಿರುವಂತೆ ಈ ತುಣುಕನ್ನು ನಿಯೋಜಿಸಲಾಗುವುದಿಲ್ಲ. ಪ್ರತಿಯೊಂದು ಖಾತೆಯಲ್ಲೂ ಮಾದರಿಗಳನ್ನು ನಿಯೋಜಿಸಿ, ಮಾರ್ಗನಿರ್ದೇಶನವನ್ನು ಜಾರಿಗೊಳಿಸಿ/ಫೇಲ್‌ಓವರ್ ಮತ್ತು ಡೇಟಾ-ನಿವಾಸ ನಿಯಂತ್ರಣಗಳನ್ನು ಪ್ರತ್ಯೇಕವಾಗಿ.

ಇದಕ್ಕೆ ಸೂಕ್ತ:
- ಜಾಗತಿಕ ಅಪ್ಲಿಕೇಶನ್‌ಗಳು
- ಹೆಚ್ಚಿನ ಲಭ್ಯತೆಯ ಅಗತ್ಯತೆಗಳು
- ಲೋಡ್ ವಿತರಣೆ

### ಮಾದರಿ 3: ಹೈಬ್ರಿಡ್ ನಿಯೋಜನೆ

Microsoft Foundry ಮಾದರಿಗಳನ್ನು ಇತರ AI ಸೇವೆಗಳೊಂದಿಗೆ ಸಂಯೋಜಿಸಿ:

ಕೆಳಗಿನ ತುಣುಕುಗಳಿಗೆ ಹೆಸರುಗಳು ಮತ್ತು `location` ಒಳಗೊಂಡಿರುವ ಟೆಂಪ್ಲೇಟ್‌ನಿಂದ ಒದಗಿಸಲಾಗುತ್ತದೆ ಎಂದು ಊಹಿಸಲಾಗಿದೆ.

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

ನಿಮ್ಮ ಅಪ್ಲಿಕೇಶನ್‌ನ ಸಂರಚನೆ ಅಥವಾ IaCನಲ್ಲಿ ಮಾದರಿ ಆವೃತ್ತಿಗಳನ್ನು ಟ್ರ್ಯಾಕ್ ಮಾಡಿ. ಈ JSON ಒಂದು **ಅಪ್ಲಿಕೇಶನ್ ವ್ಯಾಖ್ಯಾನಿಸಿದ ಉದಾಹರಣೆ**, ಅಂತರ್ನಿರ್ಮಿತ AZD ಮಾದರಿ ಸ್ಕೀಮಾ ಅಲ್ಲ; ಫಾಲ್‌ಬ್ಯಾಕ್ ಅನ್ನು ಸ್ಪಷ್ಟವಾಗಿ ಜಾರಿಗೊಳಿಸಿ ನಿಯೋಜಿಸಬೇಕು:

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

### ಮಾದರಿ ನವೀಕರಣಗಳು

ಓದಲು ಮಾತ್ರ ಲಭ್ಯತೆ ಪರಿಶೀಲನೆಗಾಗಿ AZD ಹುಕ್ ಬಳಸಿ, ನಂತರ IaC ನವೀಕರಿಸಿ ಮತ್ತು ಒದಗಿಸಿ:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-5.4-mini' && lifecycleStatus=='GenerallyAvailable']"

```

ಚಲಾಯಿಸಿ `azd up` **ಹೊರಗೆ** ಬದಲಾದ ಮಾದರಿ ಮೂಲಸೌಕರ್ಯವನ್ನು ಅನ್ವಯಿಸಲು ಮತ್ತು ಕೋಡ್ ನಿಯೋಜಿಸಲು ಹುಕ್. ಎಂದಿಗೂ ಕರೆಮಾಡಬೇಡಿ `azd deploy` ಒಂದು `predeploy` ಹುಕ್‌ನಿಂದ: ಅದು ಅದೇ ಹುಕ್ ಅನ್ನು ಪುನರಾವರ್ತಿತವಾಗಿ ಪ್ರಚೋದಿಸುತ್ತದೆ. `azd deploy --timeout 1800` ಅಪ್ಲಿಕೇಶನ್ ನಿಯೋಜನೆಯ ಕಾಲಾವಧಿಯನ್ನು ವಿಸ್ತರಿಸುತ್ತದೆ; ಅದು Bicep ಸಂಪನ್ಮೂಲಗಳನ್ನು ನವೀಕರಿಸುವುದಿಲ್ಲ.

### A/B ಪರೀಕ್ಷೆ

ಕೆಳಗಿನ ಸೂಚಕ ಸಂಪನ್ಮೂಲವು ನಿಯೋಜನೆಯ ಹೆಸರು ಮತ್ತು ಸಾಮರ್ಥ್ಯವನ್ನು ಆಯ್ಕೆಮಾಡುತ್ತದೆ; ಇದು ರಚಿಸುವುದು **ಒಂದು** ನಿಯೋಜನೆ, A/B ಪರೀಕ್ಷೆಯಲ್ಲ. ನಿಜವಾದ ಪ್ರಯೋಗಕ್ಕಾಗಿ, ಎರಡು ವಿಭಿನ್ನ ನಿಯೋಜನಾ ಸಂಪನ್ಮೂಲಗಳನ್ನು ಒದಗಿಸಿ, ನಿಯಂತ್ರಿತ ಪ್ರಮಾಣದ ವಿನಂತಿಗಳನ್ನು ಪ್ರತಿಯೊಂದಕ್ಕೂ ಮಾರ್ಗನಿರ್ದೇಶಿಸಿ, ಗುಣಮಟ್ಟ, ವಿಳಂಬ ಮತ್ತು ವೆಚ್ಚವನ್ನು ಹೋಲಿಸಿ. ಇದು ಖಾತೆಯ ಉದಾಹರಣೆಯಿಂದ ಬಂದ `openAi` ಅನ್ನು ಬಳಸುತ್ತದೆ:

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

## ಉತ್ಪಾದನಾ ಪರಿಗಣನೆಗಳು

### ಸಾಮರ್ಥ್ಯ ಯೋಜನೆ

ಬಳಕೆಯ ಮಾದರಿಗಳ ಆಧಾರದ ಮೇಲೆ ಅಗತ್ಯ ಸಾಮರ್ಥ್ಯವನ್ನು ಲೆಕ್ಕಹಾಕಿ:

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

ನಿರೀಕ್ಷಿತ ಔಟ್‌ಪುಟ್: `Required capacity: 9100 TPM`. ಆಯ್ದ ಮಾದರಿಯ/SKUಯ
ದಾಖಲಿತ ಪ್ರತಿ-ಘಟಕ TPM ಆಧಾರದ ಮೇಲೆ ಭಾಗಿಸಿ, ಮುಂದಿನ ಪೂರ್ಣ ಸಂಖ್ಯೆಗೆ ಏರಿಸಿ, RPM ಮತ್ತು ಸೇವಾ ದರ-ಮಿತಿ ಅಂದಾಜನ್ನು ಪರಿಶೀಲಿಸಿ,
ಕೋರಲಾದ ಔಟ್‌ಪುಟ್ ಬಜೆಟ್‌ನ್ನೂ ಒಳಗೊಂಡಂತೆ. ಈ ಅಂದಾಜು ಥ್ರಾಟ್ಲಿಂಗ್ ಆಗುವುದಿಲ್ಲ ಎಂಬ ಖಾತರಿಯಲ್ಲ.

### ಸ್ವಯಂ-ಸ್ಕೇಲಿಂಗ್ ಸಂರಚನೆ

Container Appsಗಾಗಿ ಸ್ವಯಂ-ಸ್ಕೇಲಿಂಗ್ ಅನ್ನು ಸಂರಚಿಸಿ:

**ಅಪೂರ್ಣ ಸಂಪನ್ಮೂಲ:** ಅನ್ನು ಸಂಪೂರ್ಣ Container Appಗೆ ಸೇರಿಸಿ `template.scale` ಸ್ಥಳ, ನಿರ್ವಹಿತ ಪರಿಸರ, ಕಂಟೇನರ್ ಇಮೇಜ್, ಸಂಪನ್ಮೂಲಗಳು ಮತ್ತು ಇನ್‌ಗ್ರೆಸ್ ಸೆಟ್ಟಿಂಗ್‌ಗಳೊಂದಿಗೆ. ರೆಪ್ಲಿಕಾ ಸ್ಕೇಲ್ ಮಾಡುವುದರಿಂದ ಮಾದರಿ ಕೋಟಾ ಹೆಚ್ಚುವುದಿಲ್ಲ.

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

### ವೆಚ್ಚ ಆಪ್ಟಿಮೈಸೇಶನ್

ವೆಚ್ಚ ನಿಯಂತ್ರಣಗಳನ್ನು ಜಾರಿಗೊಳಿಸಿ:

**ಸೂಚಕ ಬಜೆಟ್ ಸಂಪನ್ಮೂಲ:** ವ್ಯಾಖ್ಯಾನಿಸಿ `budgetStartDate` UTCಯಲ್ಲಿ ಪ್ರಸ್ತುತ ತಿಂಗಳ ಮೊದಲ ದಿನವಾಗಿ (ಉದಾಹರಣೆಗೆ `2026-11-01T00:00:00Z` ಈ ಪರಿಶೀಲನೆಗಾಗಿ), ಮತ್ತು ಸಂಪರ್ಕ ವಿಳಾಸವನ್ನು ಬದಲಾಯಿಸಿ. ಪ್ರಾರಂಭದ ದಿನಾಂಕವು ಸೇವೆಯ ಪ್ರಸ್ತುತ ದಿನಾಂಕ ನಿರ್ಬಂಧಗಳನ್ನು ಪೂರೈಸಬೇಕು. ಬಜೆಟ್‌ಗಳು ವಿಳಂಬಿತ ಬಿಲ್ಲಿಂಗ್ ಡೇಟಾದ ಕುರಿತು ಎಚ್ಚರಿಕೆ ನೀಡುತ್ತವೆ; ವೆಚ್ಚವನ್ನು ನಿಲ್ಲಿಸುವುದಿಲ್ಲ.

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

AI ಕಾರ್ಯಭಾರಗಳ ಮೇಲ್ವಿಚಾರಣೆಯನ್ನು ಸಂರಚಿಸಿ:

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

ಈ ಸಂಪನ್ಮೂಲ ತುಣುಕುಗೆ `applicationInsightsName`, `location`ಮತ್ತು ಈಗಾಗಲೇ ಇರುವ `logAnalyticsWorkspace`ಅಗತ್ಯ. ಇದು ಮೇಲ್ವಿಚಾರಣೆಯನ್ನು ಒದಗಿಸುತ್ತದೆ; ಆದರೆ ಅಪ್ಲಿಕೇಶನ್‌ಗೆ ಇನ್‌ಸ್ಟ್ರುಮೆಂಟೇಶನ್ ಸೇರಿಸುವುದಿಲ್ಲ ಅಥವಾ ಕಸ್ಟಮ್ ಮೆಟ್ರಿಕ್‌ಗಳನ್ನು ರಚಿಸುವುದಿಲ್ಲ.

### ಕಸ್ಟಮ್ ಮೆಟ್ರಿಕ್‌ಗಳು

AI-ನಿರ್ದಿಷ್ಟ ಮೆಟ್ರಿಕ್‌ಗಳನ್ನು ಟ್ರ್ಯಾಕ್ ಮಾಡಿ:

ಬೆಂಬಲಿತ [Azure Monitor OpenTelemetry ವಿತರಣೆಯನ್ನು](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)ಬಳಸಿ; ಹಳೆಯ `applicationinsights` Python SDK ಅನ್ನು ಅಲ್ಲ. ಸ್ಥಾಪಿಸಿ `azure-monitor-opentelemetry`, ಸಂರಚಿಸಿ `APPLICATIONINSIGHTS_CONNECTION_STRING`, ಮತ್ತು ಆರಂಭದಲ್ಲಿ ಒಮ್ಮೆ ಪ್ರಾರಂಭಿಸಿ:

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

ಇದು ಗುಣಲಕ್ಷಣಗಳ ಹೊರಸೂಸುವಿಕೆಯನ್ನು ತೋರಿಸುತ್ತದೆ; ನಿಜವಾದ ಮಾದರಿ-ಕರೆ ಇನ್‌ಸ್ಟ್ರುಮೆಂಟೇಶನ್ ಅಲ್ಲ. ಅವಧಿಯನ್ನು ಅಳೆಯಲು ನೈಜ ವಿನಂತಿಯನ್ನು ಸ್ಪ್ಯಾನ್‌ನಲ್ಲಿ ಸುತ್ತಿ; ಪರಿಶೀಲಿಸಿ `dependencies`/`traces` Application Insightsನಲ್ಲಿ. ಸೂಕ್ಷ್ಮ ಡೇಟಾ ಹೊಂದಿರಬಹುದಾದ ಪ್ರಾಂಪ್ಟ್‌ಗಳು, ಪ್ರತಿಕ್ರಿಯೆಗಳು, ಕೀಗಳು ಅಥವಾ ಕಚ್ಚಾ ವಿನಾಯಿತಿ ಸಂದೇಶಗಳನ್ನು ಕಳುಹಿಸಬೇಡಿ.

### ಆರೋಗ್ಯ ಪರಿಶೀಲನೆಗಳು

AI ಸೇವೆಯ ಆರೋಗ್ಯ ಮೇಲ್ವಿಚಾರಣೆಯನ್ನು ಜಾರಿಗೊಳಿಸಿ:

ಸ್ಥಾಪಿಸಿ `fastapi`, `uvicorn`, `httpx`, ಮತ್ತು `azure-identity`. ಎಂಡ್‌ಪಾಯಿಂಟ್ ಅನ್ನು ಹೊಂದಿಸಿ/ಮೇಲಿನ ನಿಯೋಜನಾ ವೇರಿಯೇಬಲ್‌ಗಳು ಮತ್ತು ಕರೆಮಾಡುವವರಿಗೆ ನೀಡಬೇಕಾದ ಅನುಮತಿಯನ್ನು `Cognitive Services OpenAI User`. ಈ **ಸಿದ್ಧತಾ ಪ್ರೋಬ್** Entra ID ಬಳಸಿ Azure OpenAI v1 ಡೇಟಾ ಪ್ಲೇನ್ ಅನ್ನು ಬಳಸುತ್ತದೆ; ಇದು ಶುಲ್ಕ ವಿಧಿಸಬಹುದಾದ ಮಾದರಿ ಕರೆಯನ್ನು ಮಾಡುತ್ತದೆ. ಹೀಗೆ ಚಲಾಯಿಸಿ `uvicorn health:app` ಇದನ್ನು ಹೀಗೆ ಉಳಿಸಿದ ನಂತರ `health.py`. ಪ್ರತ್ಯೇಕ ಹಗುರವಾದ ಲೈವ್‌ನೆಸ್ ಪರಿಶೀಲನೆಯನ್ನು ಬಳಸಿ, ದರ-ಮಿತಿಗೊಳಿಸಿ/ಸಿದ್ಧತಾ ಫಲಿತಾಂಶಗಳನ್ನು ಕ್ಯಾಶ್ ಮಾಡಿ, ಮತ್ತು ಪ್ರವೇಶ ನಿಯಂತ್ರಣಗಳಿಲ್ಲದೆ ಈ ಮಾರ್ಗವನ್ನು ಸಾರ್ವಜನಿಕವಾಗಿ ಬಹಿರಂಗಪಡಿಸಬೇಡಿ.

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

ನಿರೀಕ್ಷಿತ ಫಲಿತಾಂಶ: `GET /health/ai-models` ಹಿಂತಿರುಗಿಸುತ್ತದೆ `200 {"status":"healthy"}` ಸಂರಚಿಸಿದ ಚಾಟ್ ನಿಯೋಜನೆ ಬಳಸಲು ಸಾಧ್ಯವಾದಾಗ, ಅಥವಾ `503` ಅಪ್‌ಸ್ಟ್ರೀಮ್ ವಿವರಗಳನ್ನು ಬಹಿರಂಗಪಡಿಸದೆ. ನಿಯೋಜನೆಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡುವುದು ನಿರ್ವಹಣಾ-ಪ್ಲೇನ್ ಕಾರ್ಯಾಚರಣೆ; ಅದು ಮಾನ್ಯ ಡೇಟಾ-ಪ್ಲೇನ್ ಆರೋಗ್ಯ ಪ್ರೋಬ್ ಅಲ್ಲ.

## ಮುಂದಿನ ಹಂತಗಳು

1. **ಪರಿಶೀಲಿಸಿ [Microsoft Foundry ಏಕೀಕರಣ ಮಾರ್ಗದರ್ಶಿ](microsoft-foundry-integration.md)** ಸೇವಾ ಏಕೀಕರಣ ಮಾದರಿಗಳಿಗಾಗಿ
2. **ಪೂರ್ಣಗೊಳಿಸಿ [AI ಕಾರ್ಯಾಗಾರ ಪ್ರಯೋಗಾಲಯ](ai-workshop-lab.md)** ಪ್ರಾಯೋಗಿಕ ಅನುಭವಕ್ಕಾಗಿ
3. **ಜಾರಿಗೊಳಿಸಿ [ಉತ್ಪಾದನಾ AI ಅಭ್ಯಾಸಗಳು](../chapter-08-production/production-ai-practices.md)** ಉದ್ಯಮ ನಿಯೋಜನೆಗಳಿಗಾಗಿ
4. **ಅನ್ವೇಷಿಸಿ [AI ದೋಷನಿವಾರಣೆ ಮಾರ್ಗದರ್ಶಿ](../chapter-07-troubleshooting/ai-troubleshooting.md)** ಸಾಮಾನ್ಯ ಸಮಸ್ಯೆಗಳಿಗಾಗಿ

## ಸಂಪನ್ಮೂಲಗಳು

- [Microsoft Foundry ಮಾದರಿಗಳ ಲಭ್ಯತೆ](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Azure Developer CLI ದಸ್ತಾವೇಜು](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Container Apps ಸ್ಕೇಲಿಂಗ್](https://learn.microsoft.com/azure/container-apps/scale-app)
- [AI ಮಾದರಿ ವೆಚ್ಚ ಆಪ್ಟಿಮೈಸೇಶನ್](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**ಅಧ್ಯಾಯ ನ್ಯಾವಿಗೇಶನ್:**
- **📚 ಕೋರ್ಸ್ ಮುಖಪುಟ**: [ಆರಂಭಿಕರಿಗಾಗಿ AZD](../../README.md)
- **📖 ಪ್ರಸ್ತುತ ಅಧ್ಯಾಯ**: ಅಧ್ಯಾಯ 2 - AI-ಪ್ರಥಮ ಅಭಿವೃದ್ಧಿ
- **⬅️ ಹಿಂದಿನದು**: [AI ಏಜೆಂಟ್‌ಗಳು](agents.md)
- **➡️ ಮುಂದಿನದು**: [AI ಕಾರ್ಯಾಗಾರ ಪ್ರಯೋಗಾಲಯ](ai-workshop-lab.md)
- **🚀 ಮುಂದಿನ ಅಧ್ಯಾಯ**: [ಅಧ್ಯಾಯ 3: ಸಂರಚನೆ](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->