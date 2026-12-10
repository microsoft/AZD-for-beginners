# AZD ಬಳಸಿ ಉತ್ಪಾದನಾ AI ವರ್ಕ್‌ಲೋಡ್‌ಗಳ ಉತ್ತಮ ಅಭ್ಯಾಸಗಳು

**ಅಧ್ಯಾಯ ಸಂಚಾರ:**
- **📚 ಕೋರ್ಸ್ ಮುಖಪುಟ**: [ಆರಂಭಿಕರಿಗಾಗಿ AZD](../../README.md)
- **📖 ಪ್ರಸ್ತುತ ಅಧ್ಯಾಯ**: ಅಧ್ಯಾಯ 8 - ಉತ್ಪಾದನೆ ಮತ್ತು ಎಂಟರ್‌ಪ್ರೈಸ್ ಮಾದರಿಗಳು
- **⬅ಹಿಂದಿನ ಅಧ್ಯಾಯ**: [ಅಧ್ಯಾಯ 7: ದೋಷನಿವಾರಣೆ](../chapter-07-troubleshooting/debugging.md)
- **⬅ಇದಕ್ಕೂ ಸಂಬಂಧಿಸಿದೆ**: [AI ಕಾರ್ಯಾಗಾರ ಪ್ರಯೋಗಾಲಯ](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 ಕೋರ್ಸ್ ಪೂರ್ಣಗೊಂಡಿದೆ**: [ಆರಂಭಿಕರಿಗಾಗಿ AZD](../../README.md)

## ಅವಲೋಕನ

ಈ ಮಾರ್ಗದರ್ಶಿ Azure Developer CLI ಬಳಸುವ ಉತ್ಪಾದನಾ AI ವಿನ್ಯಾಸ ಮಾದರಿಗಳನ್ನು ವಿವರಿಸುತ್ತದೆ (AZD). ಇದು ವಿನ್ಯಾಸ ಉಲ್ಲೇಖವಾಗಿದ್ದು, ನಿಯೋಜಿಸಬಹುದಾದ ಅಪ್ಲಿಕೇಶನ್ ಅಥವಾ ಉತ್ಪಾದನಾ ಪ್ರಮಾಣೀಕರಣವಲ್ಲ.

**ಉದಾಹರಣೆಗಳ ವ್ಯಾಪ್ತಿ:** ಪೂರ್ಣವಾಗಿದೆ ಎಂದು ಸ್ಪಷ್ಟವಾಗಿ ವಿವರಿಸದಿದ್ದರೆ, Bicep ತುಣುಕುಗಳು ಒಳಗೊಂಡಿರುವ ಟೆಂಪ್ಲೇಟ್‌ನಿಂದ ನಿಯತಾಂಕಗಳು ಮತ್ತು ಉಲ್ಲೇಖಿತ ಸಂಪನ್ಮೂಲಗಳನ್ನು ಊಹಿಸುತ್ತವೆ. ಅವು ಹೋಸ್ಟ್ ಇಮೇಜ್‌ಗಳು/ಪ್ಲಾನ್‌ಗಳು, ಗುರುತುಗಳು, ಪಾತ್ರ ನಿಯೋಜನೆಗಳು, DNS, ಔಟ್‌ಪುಟ್‌ಗಳು ಮತ್ತು ಅಗತ್ಯವಿರುವ ಇತರ ಏಕೀಕರಣಗಳನ್ನು ಒಳಗೊಂಡಿರುವುದಿಲ್ಲ. YAML ಸೇವಾ ಮಾರ್ಗಗಳು ಮತ್ತು ಹುಕ್/ಪರೀಕ್ಷಾ ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳು ರಚಿಸಬೇಕಾದ ಮಾದರಿ ಫೈಲ್‌ಗಳಾಗಿವೆ **ನಿಮ್ಮದೇ ಅಪ್ಲಿಕೇಶನ್‌ನಲ್ಲಿ**; ಈ ಕೋರ್ಸ್ ಅವುಗಳನ್ನು ಒದಗಿಸುವುದಿಲ್ಲ. ಕಾರ್ಯನಿರ್ವಹಿಸುವ AZD ಮಾದರಿಯನ್ನು ಆಧಾರವಾಗಿ ಬಳಸಿ, ಸಂಪೂರ್ಣ ಮೂಲಸೌಕರ್ಯವನ್ನು ಕಂಪೈಲ್ ಮಾಡಿ, ಉತ್ಪಾದನೆಗೆ ಮುನ್ನ ಪ್ರತ್ಯೇಕಿತ ಪರಿಸರದಲ್ಲಿ ಪರೀಕ್ಷಿಸಿ.

## ಪರಿಹರಿಸಲಾದ ಪ್ರಮುಖ ಸವಾಲುಗಳು

ಬಹು-ಸೇವಾ ನಿಯೋಜನೆಗಳು, ಗುರುತು ಮತ್ತು ರಹಸ್ಯ ನಿರ್ವಹಣೆ, ಸ್ಕೇಲಿಂಗ್, ವೆಚ್ಚ ನಿಯಂತ್ರಣಗಳು ಮತ್ತು ಮೇಲ್ವಿಚಾರಣೆ ಸಾಮಾನ್ಯ ಉತ್ಪಾದನಾ ಕಾಳಜಿಗಳಾಗಿವೆ. ಇಲ್ಲಿ ಅವುಗಳ ಸಂಭವನೀಯತೆಯ ಕುರಿತು ಅಳೆಯಲಾದ ಯಾವುದೇ ದಾವೆ ಮಾಡಲಾಗಿಲ್ಲ.

## ಉತ್ಪಾದನಾ AI ಗಾಗಿ ವಾಸ್ತುಶಿಲ್ಪ ಮಾದರಿಗಳು

### ಮಾದರಿ 1: ಮೈಕ್ರೋಸರ್ವಿಸ್ AI ವಾಸ್ತುಶಿಲ್ಪ

**ಯಾವಾಗ ಬಳಸಬೇಕು**: ಹಲವು ಸಾಮರ್ಥ್ಯಗಳನ್ನು ಹೊಂದಿರುವ ಸಂಕೀರ್ಣ AI ಅಪ್ಲಿಕೇಶನ್‌ಗಳು

```mermaid
graph TD
    Frontend[Web Frontend] --- Gateway[API Gateway] --- LB[Load Balancer]
    Gateway --> Chat[Chat Service]
    Gateway --> Image[Image Service]
    Gateway --> Text[Text Service]
    Chat --> OpenAI[Microsoft Foundry Models]
    Image --> Vision[Computer Vision]
    Text --> DocIntel[Document Intelligence]
```

**AZD ಅನುಷ್ಠಾನ**:

```yaml
# azure.yaml
name: enterprise-ai-platform
services:
  web:
    project: ./web
    host: staticwebapp
  api-gateway:
    project: ./api-gateway
    host: containerapp
  chat-service:
    project: ./services/chat
    host: containerapp
  vision-service:
    project: ./services/vision
    host: containerapp
  text-service:
    project: ./services/text
    host: containerapp
```

### ಮಾದರಿ 2: ಈವೆಂಟ್-ಚಾಲಿತ AI ಸಂಸ್ಕರಣೆ

**ಯಾವಾಗ ಬಳಸಬೇಕು**: ಬ್ಯಾಚ್ ಸಂಸ್ಕರಣೆ, ದಾಖಲೆ ವಿಶ್ಲೇಷಣೆ, ಅಸಮಕಾಲಿಕ ಕಾರ್ಯಪ್ರವಾಹಗಳು

```bicep
// Event Hub for AI processing pipeline
resource eventHub 'Microsoft.EventHub/namespaces@2024-01-01' = {
  name: eventHubNamespaceName
  location: location
  sku: {
    name: 'Standard'
    tier: 'Standard'
    capacity: 1
  }
}

// Service Bus for reliable message processing
resource serviceBus 'Microsoft.ServiceBus/namespaces@2024-01-01' = {
  name: serviceBusNamespaceName
  location: location
  sku: {
    name: 'Premium'
    tier: 'Premium'
    capacity: 1
  }
}

// Function App for processing
resource functionApp 'Microsoft.Web/sites@2023-01-01' = {
  name: functionAppName
  location: location
  kind: 'functionapp,linux'
  properties: {
    siteConfig: {
      appSettings: [
        {
          name: 'FUNCTIONS_EXTENSION_VERSION'
          value: '~4'
        }
        {
          name: 'AZURE_OPENAI_ENDPOINT'
          value: '@Microsoft.KeyVault(VaultName=${keyVault.name};SecretName=openai-endpoint)'
        }
      ]
    }
  }
}
```

ಇದು ನೇಮ್‌ಸ್ಪೇಸ್ ತುಣುಕುಗಳನ್ನು ಮಾತ್ರ ರಚಿಸುತ್ತದೆ; ಹಬ್‌ಗಳು, ಸರತಿ ಸಾಲುಗಳು, ಚಂದಾದಾರಿಕೆಗಳು ಅಥವಾ Function ಟ್ರಿಗರ್‌ಗಳನ್ನು ಅಲ್ಲ. ಕಾರ್ಯನಿರ್ವಹಿಸುವ Function‌ಗೆ ಹೋಸ್ಟಿಂಗ್ ಪ್ಲಾನ್, ರನ್‌ಟೈಮ್ ಕೂಡ ಅಗತ್ಯವಿದೆ/ಸ್ಟೋರೇಜ್ ಕಾನ್ಫಿಗರೇಶನ್, ಲಗತ್ತಿಸಲಾದ ಗುರುತು, RBAC ಮತ್ತು ನೆಟ್‌ವರ್ಕ್ ಪ್ರವೇಶ. Key Vault ಉಲ್ಲೇಖಕ್ಕೆ ರಹಸ್ಯವನ್ನು ಓದುವ ಅನುಮತಿ ಬೇಕು; ಎಂಡ್‌ಪಾಯಿಂಟ್ URL ಸ್ವತಃ ರುಜುವಾತು ಅಲ್ಲ.

## AI ಏಜೆಂಟ್‌ನ ಆರೋಗ್ಯವನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳುವುದು

ಸಾಂಪ್ರದಾಯಿಕ ವೆಬ್ ಅಪ್ಲಿಕೇಶನ್‌ನಲ್ಲಿ ಸಮಸ್ಯೆ ಉಂಟಾದಾಗ, ಲಕ್ಷಣಗಳು ಪರಿಚಿತವಾಗಿರುತ್ತವೆ: ಪುಟ ಲೋಡ್ ಆಗುವುದಿಲ್ಲ, API ದೋಷವನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ ಅಥವಾ ನಿಯೋಜನೆ ವಿಫಲವಾಗುತ್ತದೆ. AI-ಚಾಲಿತ ಅಪ್ಲಿಕೇಶನ್‌ಗಳಲ್ಲಿಯೂ ಇವೆಲ್ಲ ಸಂಭವಿಸಬಹುದು—ಆದರೆ ಸ್ಪಷ್ಟ ದೋಷ ಸಂದೇಶಗಳನ್ನು ನೀಡದ, ಹೆಚ್ಚು ಸೂಕ್ಷ್ಮ ರೀತಿಯಲ್ಲಿ ಅವು ತಪ್ಪಾಗಿ ವರ್ತಿಸಬಹುದು.

ವಿಷಯಗಳು ಸರಿಯಾಗಿ ನಡೆಯುತ್ತಿಲ್ಲವೆಂದು ಅನಿಸಿದಾಗ ಎಲ್ಲಿ ಗಮನಿಸಬೇಕೆಂದು ತಿಳಿಯಲು, AI ವರ್ಕ್‌ಲೋಡ್‌ಗಳನ್ನು ಮೇಲ್ವಿಚಾರಣೆ ಮಾಡುವ ಮಾನಸಿಕ ಮಾದರಿಯನ್ನು ರೂಪಿಸಲು ಈ ವಿಭಾಗ ಸಹಾಯ ಮಾಡುತ್ತದೆ.

### ಸಾಂಪ್ರದಾಯಿಕ ಅಪ್ಲಿಕೇಶನ್ ಆರೋಗ್ಯಕ್ಕಿಂತ ಏಜೆಂಟ್ ಆರೋಗ್ಯ ಹೇಗೆ ಭಿನ್ನವಾಗಿದೆ

ಸಾಂಪ್ರದಾಯಿಕ ಅಪ್ಲಿಕೇಶನ್‌ಗಳಲ್ಲೂ ಸೂಕ್ಷ್ಮವಾದ ನಿಖರತಾ ವೈಫಲ್ಯಗಳು ಸಂಭವಿಸಬಹುದು. ಸಾಮಾನ್ಯ ಲಭ್ಯತೆ ಮತ್ತು ನಿಖರತೆಯ ಕಾಳಜಿಗಳಿಗೆ AI ಏಜೆಂಟ್ ಅನಿರ್ಧಾರಿತ ಪ್ರತಿಕ್ರಿಯೆ ಗುಣಮಟ್ಟವನ್ನು ಸೇರಿಸುತ್ತದೆ. ಏಜೆಂಟ್ ಆರೋಗ್ಯವನ್ನು ಎರಡು ಪದರಗಳಲ್ಲಿ ಪರಿಗಣಿಸಿ:

| ಪದರ | ಏನನ್ನು ಗಮನಿಸಬೇಕು | ಎಲ್ಲಿ ನೋಡಬೇಕು |
|-------|--------------|---------------|
| **ಮೂಲಸೌಕರ್ಯ ಆರೋಗ್ಯ** | ಸೇವೆ ಚಾಲನೆಯಲ್ಲಿದೆಯೇ? ಸಂಪನ್ಮೂಲಗಳನ್ನು ಒದಗಿಸಲಾಗಿದೆಯೇ? ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗಳನ್ನು ತಲುಪಬಹುದೇ? | `azd monitor`, Azure Portal ಸಂಪನ್ಮೂಲ ಆರೋಗ್ಯ, ಕಂಟೇನರ್/ಅಪ್ಲಿಕೇಶನ್ ಲಾಗ್‌ಗಳು |
| **ವರ್ತನೆಯ ಆರೋಗ್ಯ** | ಏಜೆಂಟ್ ನಿಖರವಾಗಿ ಪ್ರತಿಕ್ರಿಯಿಸುತ್ತಿದೆಯೇ? ಪ್ರತಿಕ್ರಿಯೆಗಳು ಸಮಯಕ್ಕೆ ಸರಿಯಾಗಿವೆಯೇ? ಮಾದರಿಯನ್ನು ಸರಿಯಾಗಿ ಕರೆಯಲಾಗುತ್ತಿದೆಯೇ? | Application Insights ಟ್ರೇಸ್‌ಗಳು, ಮಾದರಿ ಕರೆಯುವಿಕೆಯ ವಿಳಂಬ ಮಾಪಕಗಳು, ಪ್ರತಿಕ್ರಿಯೆ ಗುಣಮಟ್ಟದ ಲಾಗ್‌ಗಳು |

ಮೂಲಸೌಕರ್ಯ ಆರೋಗ್ಯ ಪರಿಚಿತವಾದದ್ದು—ಇದು ಯಾವುದೇ azd ಅಪ್ಲಿಕೇಶನ್‌ನಲ್ಲಿರುವಂತೆಯೇ ಇರುತ್ತದೆ. AI ವರ್ಕ್‌ಲೋಡ್‌ಗಳು ಪರಿಚಯಿಸುವ ಹೊಸ ಪದರವೇ ವರ್ತನೆಯ ಆರೋಗ್ಯ.

### AI ಅಪ್ಲಿಕೇಶನ್‌ಗಳು ನಿರೀಕ್ಷೆಯಂತೆ ವರ್ತಿಸದಿದ್ದಾಗ ಎಲ್ಲಿ ನೋಡಬೇಕು

ನಿಮ್ಮ AI ಅಪ್ಲಿಕೇಶನ್ ನಿರೀಕ್ಷಿಸಿದ ಫಲಿತಾಂಶಗಳನ್ನು ನೀಡದಿದ್ದರೆ, ಪರಿಕಲ್ಪನಾತ್ಮಕ ಪರಿಶೀಲನಾ ಪಟ್ಟಿ ಇಲ್ಲಿದೆ:

1. **ಮೂಲಭೂತ ವಿಷಯಗಳಿಂದ ಪ್ರಾರಂಭಿಸಿ.** ಅಪ್ಲಿಕೇಶನ್ ಚಾಲನೆಯಲ್ಲಿದೆಯೇ? ಅದರ ಅವಲಂಬನೆಗಳನ್ನು ತಲುಪಬಹುದೇ? ಯಾವುದೇ ಅಪ್ಲಿಕೇಶನ್‌ಗಾಗಿ ಮಾಡುವಂತೆಯೇ `azd monitor` ಮತ್ತು ಸಂಪನ್ಮೂಲಗಳ ಆರೋಗ್ಯವನ್ನು ಪರಿಶೀಲಿಸಿ.
2. **ಮಾದರಿ ಸಂಪರ್ಕವನ್ನು ಪರಿಶೀಲಿಸಿ.** ನಿಮ್ಮ ಅಪ್ಲಿಕೇಶನ್ AI ಮಾದರಿಯನ್ನು ಯಶಸ್ವಿಯಾಗಿ ಕರೆಯುತ್ತಿದೆಯೇ? ವಿಫಲವಾದ ಅಥವಾ ಸಮಯ ಮೀರಿದ ಮಾದರಿ ಕರೆಗಳು AI ಅಪ್ಲಿಕೇಶನ್ ಸಮಸ್ಯೆಗಳಿಗೆ ಅತ್ಯಂತ ಸಾಮಾನ್ಯ ಕಾರಣವಾಗಿದ್ದು, ನಿಮ್ಮ ಅಪ್ಲಿಕೇಶನ್ ಲಾಗ್‌ಗಳಲ್ಲಿ ಕಾಣಿಸುತ್ತವೆ.
3. **ಇನ್‌ಪುಟ್ ಮತ್ತು ಗ್ರೌಂಡಿಂಗ್ ಅನ್ನು ಸುರಕ್ಷಿತವಾಗಿ ಪರಿಶೀಲಿಸಿ.** ತಪ್ಪು ಉತ್ತರಗಳು ಮರುಪಡೆಯುವಿಕೆ, ಸೂಚನೆಗಳು, ಮಾದರಿಯ ಮಿತಿಗಳು ಅಥವಾ ಟೂಲ್ ಕಾರ್ಯಗತಗೊಳಿಸುವಿಕೆಯಿಂದ ಉಂಟಾಗಬಹುದು. ಪ್ರವೇಶ ನಿಯಂತ್ರಿತ, ಸೂಕ್ಷ್ಮ ಮಾಹಿತಿ ತೆಗೆದುಹಾಕಿದ ರೋಗನಿರ್ಣಯ ಡೇಟಾವನ್ನು ಬಳಸಿ; ಉತ್ಪಾದನೆಯಲ್ಲಿ ಎಲ್ಲ ಪ್ರಾಂಪ್ಟ್‌ಗಳ/ಮತ್ತು ಪ್ರತಿಕ್ರಿಯೆಗಳ ಲಾಗಿಂಗ್ ಅನ್ನು ವಿವೇಚನೆಯಿಲ್ಲದೆ ಸಕ್ರಿಯಗೊಳಿಸಬೇಡಿ.
4. **ಪ್ರತಿಕ್ರಿಯೆ ವಿಳಂಬವನ್ನು ಪರಿಶೀಲಿಸಿ.** AI ಮಾದರಿ ಕರೆಗಳು ಸಾಮಾನ್ಯ API ಕರೆಗಳಿಗಿಂತ ನಿಧಾನವಾಗಿರುತ್ತವೆ. ನಿಮ್ಮ ಅಪ್ಲಿಕೇಶನ್ ಮಂದಗತಿಯಲ್ಲಿ ಅನಿಸಿದರೆ, ಮಾದರಿ ಪ್ರತಿಕ್ರಿಯೆಯ ಸಮಯ ಹೆಚ್ಚಿದೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸಿ—ಇದು ದರ ಮಿತಿ, ಸಾಮರ್ಥ್ಯದ ಮಿತಿಗಳು ಅಥವಾ ಪ್ರದೇಶಮಟ್ಟದ ದಟ್ಟಣೆಯನ್ನು ಸೂಚಿಸಬಹುದು.
5. **ವೆಚ್ಚದ ಸೂಚನೆಗಳನ್ನು ಗಮನಿಸಿ.** ಟೋಕನ್ ಬಳಕೆ ಅಥವಾ API ಕರೆಗಳಲ್ಲಿ ಅನಿರೀಕ್ಷಿತ ಏರಿಕೆ ಕಂಡುಬಂದರೆ, ಅದು ಲೂಪ್, ತಪ್ಪಾಗಿ ಕಾನ್ಫಿಗರ್ ಮಾಡಿದ ಪ್ರಾಂಪ್ಟ್ ಅಥವಾ ಅತಿಯಾದ ಮರುಪ್ರಯತ್ನಗಳನ್ನು ಸೂಚಿಸಬಹುದು.

ತಕ್ಷಣವೇ ವೀಕ್ಷಣೀಯತಾ ಸಾಧನಗಳನ್ನು ಸಂಪೂರ್ಣವಾಗಿ ಕಲಿಯಬೇಕಿಲ್ಲ. AI ಅಪ್ಲಿಕೇಶನ್‌ಗಳಲ್ಲಿ ಮೇಲ್ವಿಚಾರಣೆ ಮಾಡಬೇಕಾದ ಹೆಚ್ಚುವರಿ ವರ್ತನೆಯ ಪದರವಿದೆ ಮತ್ತು azd ನ ಅಂತರ್ನಿರ್ಮಿತ ಮೇಲ್ವಿಚಾರಣೆ (`azd monitor`) ಎರಡೂ ಪದರಗಳನ್ನು ತನಿಖೆ ಮಾಡಲು ಆರಂಭಿಕ ನೆಲೆಯನ್ನು ಒದಗಿಸುತ್ತದೆ ಎಂಬುದೇ ಮುಖ್ಯ ಅಂಶ.

---

## ಭದ್ರತಾ ಉತ್ತಮ ಅಭ್ಯಾಸಗಳು

### 1. ಶೂನ್ಯ-ವಿಶ್ವಾಸ ಭದ್ರತಾ ಮಾದರಿ

**ಅನುಷ್ಠಾನ ತಂತ್ರ**:
- ದೃಢೀಕರಣವಿಲ್ಲದೆ ಯಾವುದೇ ಸೇವೆಯಿಂದ ಸೇವೆಗೆ ಸಂವಹನವಿಲ್ಲ
- ಎಲ್ಲ API ಕರೆಗಳಿಗೂ ನಿರ್ವಹಿತ ಗುರುತುಗಳನ್ನು ಬಳಸಿ
- ಖಾಸಗಿ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗಳೊಂದಿಗೆ ನೆಟ್‌ವರ್ಕ್ ಪ್ರತ್ಯೇಕತೆ
- ಕನಿಷ್ಠ ಸೌಲಭ್ಯದ ಪ್ರವೇಶ ನಿಯಂತ್ರಣಗಳು

```bicep
// Managed Identity for each service
resource chatServiceIdentity 'Microsoft.ManagedIdentity/userAssignedIdentities@2023-01-31' = {
  name: 'chat-service-identity'
  location: location
}

// Role assignments with minimal permissions
resource openAIUserRole 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  scope: openAIAccount
  name: guid(openAIAccount.id, chatServiceIdentity.id, '5e0bd9bd-7b93-4f28-af87-19fc36ad61bd')
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '5e0bd9bd-7b93-4f28-af87-19fc36ad61bd')
    principalId: chatServiceIdentity.properties.principalId
    principalType: 'ServicePrincipal'
  }
}
```

### 2. ಸುರಕ್ಷಿತ ರಹಸ್ಯ ನಿರ್ವಹಣೆ

**Key Vault ಏಕೀಕರಣ ಮಾದರಿ**:

```bicep
// Key Vault with proper access policies
resource keyVault 'Microsoft.KeyVault/vaults@2023-02-01' = {
  name: keyVaultName
  location: location
  properties: {
    tenantId: tenant().tenantId
    sku: {
      family: 'A'
      name: 'standard' // Premium is needed for HSM-backed keys, not ordinary secrets
    }
    enableRbacAuthorization: true  // Use RBAC instead of access policies
    enablePurgeProtection: true    // Prevent accidental deletion
    enableSoftDelete: true
    softDeleteRetentionInDays: 90
  }
}

// Optional legacy key-auth alternative; omit when using Entra ID.
resource openAIKeySecret 'Microsoft.KeyVault/vaults/secrets@2023-02-01' = {
  parent: keyVault
  name: 'openai-api-key'
  properties: {
    value: openAIAccount.listKeys().key1
    attributes: {
      enabled: true
    }
  }
}
```

ರನ್‌ಟೈಮ್ ಗುರುತನ್ನು ನಿಯೋಜಿಸಿ `Key Vault Secrets User` ಸೂಕ್ತ ವ್ಯಾಪ್ತಿಯಲ್ಲಿ ಮತ್ತು ಅದನ್ನು ಹೋಸ್ಟ್‌ಗೆ ಲಗತ್ತಿಸಿ; `enableRbacAuthorization` ಇದೊಂದರಿಂದ ಮಾತ್ರ ಪ್ರವೇಶ ದೊರೆಯುವುದಿಲ್ಲ. ಇದರೊಂದಿಗೆ OpenAI ನಿರ್ವಹಿತ ಗುರುತು ದೃಢೀಕರಣಕ್ಕೆ ಆದ್ಯತೆ ನೀಡಿ `disableLocalAuth: true`. ಐಚ್ಛಿಕ ಕೀ ರಹಸ್ಯವು ಉದ್ದೇಶಪೂರ್ವಕವಾಗಿ ಕೀ ಸಕ್ರಿಯಗೊಳಿಸಿದ ಖಾತೆಗೆ ಮಾತ್ರ ಸೂಕ್ತ; ಒದಗಿಸುವ ಪ್ರಿನ್ಸಿಪಲ್‌ಗೆ ರಹಸ್ಯಗಳನ್ನು ಬರೆಯುವ ಅನುಮತಿಯೂ ಬೇಕು.

### 3. ನೆಟ್‌ವರ್ಕ್ ಭದ್ರತೆ

**ಖಾಸಗಿ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಕಾನ್ಫಿಗರೇಶನ್**:

```bicep
// Virtual Network for AI services
resource virtualNetwork 'Microsoft.Network/virtualNetworks@2023-04-01' = {
  name: vnetName
  location: location
  properties: {
    addressSpace: {
      addressPrefixes: ['10.0.0.0/16']
    }
    subnets: [
      {
        name: 'ai-services-subnet'
        properties: {
          addressPrefix: '10.0.1.0/24'
          privateEndpointNetworkPolicies: 'Disabled'
        }
      }
      {
        name: 'app-services-subnet'
        properties: {
          addressPrefix: '10.0.2.0/24'
          delegations: [
            {
              name: 'Microsoft.Web/serverFarms'
              properties: {
                serviceName: 'Microsoft.Web/serverFarms'
              }
            }
          ]
        }
      }
    ]
  }
}

// Private endpoints for all AI services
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

ಖಾಸಗಿ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗಳಿಗೆ ಖಾಸಗಿ DNS ವಲಯ ಗುಂಪುಗಳೂ ಅಗತ್ಯವಿವೆ/VNet ಲಿಂಕ್‌ಗಳು ಮತ್ತು ಅಪ್ಲಿಕೇಶನ್ VNet ಏಕೀಕರಣ. ಇವು ಸಾರ್ವಜನಿಕ ಪ್ರವೇಶವನ್ನು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ನಿರ್ಬಂಧಿಸುವುದಿಲ್ಲ: ಖಾಸಗಿ ಸಂಪರ್ಕ ಮತ್ತು ನಿಯೋಜನಾ ಪ್ರವೇಶವನ್ನು ಪರಿಶೀಲಿಸಿದ ನಂತರ AI ಖಾತೆಯ ಸಾರ್ವಜನಿಕ ನೆಟ್‌ವರ್ಕ್ ಪ್ರವೇಶವನ್ನು ಸ್ಪಷ್ಟವಾಗಿ ನಿಷ್ಕ್ರಿಯಗೊಳಿಸಿ.

## ಕಾರ್ಯಕ್ಷಮತೆ ಮತ್ತು ಸ್ಕೇಲಿಂಗ್

### 1. ಸ್ವಯಂ-ಸ್ಕೇಲಿಂಗ್ ತಂತ್ರಗಳು

**Container Apps ಸ್ವಯಂ-ಸ್ಕೇಲಿಂಗ್**:

```bicep
resource containerApp 'Microsoft.App/containerApps@2023-05-01' = {
  name: containerAppName
  location: location
  properties: {
    configuration: {
      ingress: {
        external: true
        targetPort: 8000
        transport: 'http'
      }
    }
    template: {
      scale: {
        minReplicas: 2  // Always have 2 instances minimum
        maxReplicas: 50 // Scale up to 50 for high load
        rules: [
          {
            name: 'http-scaling'
            http: {
              metadata: {
                concurrentRequests: '20'  // Scale when >20 concurrent requests
              }
            }
          }
          {
            name: 'cpu-scaling'
            custom: {
              type: 'cpu'
              metadata: {
                type: 'Utilization'
                value: '70'  // Scale when CPU >70%
              }
            }
          }
        ]
      }
    }
  }
}
```

### 2. ಕ್ಯಾಶಿಂಗ್ ತಂತ್ರಗಳು

**AI ಪ್ರತಿಕ್ರಿಯೆಗಳಿಗೆ Redis ಕ್ಯಾಶ್**:

```bicep
// Legacy Azure Cache for Redis example (not recommended for new deployments)
resource redisCache 'Microsoft.Cache/redis@2023-04-01' = {
  name: redisCacheName
  location: location
  properties: {
    sku: {
      name: 'Premium'
      family: 'P'
      capacity: 1
    }
    enableNonSslPort: false
    minimumTlsVersion: '1.2'
    redisConfiguration: {
      'maxmemory-policy': 'allkeys-lru'
    }
    // Sharding distributes data; replication/failover provides availability.
    shardCount: 2
  }
}

// Cache configuration in application
var cacheConnectionString = '${redisCache.properties.hostName}:6380,password=${redisCache.listKeys().primaryKey},ssl=True,abortConnect=False'
```

Azure Cache for Redis Basic/Standard/Premium ಅನ್ನು [ನಿವೃತ್ತಿಗೊಳಿಸುವ ಹಾದಿಯಲ್ಲಿದೆ](https://learn.microsoft.com/azure/azure-cache-for-redis/retirement-faq). ಹೊಸ ವಿನ್ಯಾಸಗಳಿಗೆ Azure Managed Redis ಮತ್ತು ಅದರ ದಾಖಲಿತ SKU, ಗುರುತು ಹಾಗೂ TLS ಕಾನ್ಫಿಗರೇಶನ್ ಬಳಸಿ; ಈ ಹಳೆಯ ಸಂಪನ್ಮೂಲವನ್ನು ಹೊಸ ಉತ್ಪಾದನಾ ವ್ಯವಸ್ಥೆಗೆ ನಕಲಿಸಬೇಡಿ. ಸಂಪರ್ಕ-ಸ್ಟ್ರಿಂಗ್ ಸಾಲು ಕಾರ್ಯರಹಿತ ಪ್ಲೇಸ್‌ಹೋಲ್ಡರ್ ಮಾತ್ರ, ರುಜುವಾತು ಅಲ್ಲ. ಕ್ಯಾಶ್ ಕೀಗಳನ್ನು ದೃಢೀಕರಣ, ಮಾದರಿ/ಸೂಚನೆಗಳು ಮತ್ತು ಮರುಪಡೆಯುವಿಕೆಯ ಆವೃತ್ತಿಯ ಆಧಾರದಲ್ಲಿ ಪ್ರತ್ಯೇಕಿಸಿ, ಅವಧಿ ಮಿತಿಯನ್ನೂ ಹೊಂದಿಸಿ; ಕೇವಲ ಪ್ರಶ್ನೆಯನ್ನು ಆಧರಿಸಿದ ಹಂಚಿಕೆಯ ಕ್ಯಾಶ್ ಮತ್ತೊಬ್ಬ ಬಳಕೆದಾರರ ಡೇಟಾವನ್ನು ಬಹಿರಂಗಪಡಿಸಬಹುದು.

### 3. ಲೋಡ್ ಸಮತೋಲನ ಮತ್ತು ಟ್ರಾಫಿಕ್ ನಿರ್ವಹಣೆ

**WAF ಹೊಂದಿರುವ Application Gateway**:

```bicep
// Application Gateway with Web Application Firewall
resource applicationGateway 'Microsoft.Network/applicationGateways@2023-04-01' = {
  name: appGatewayName
  location: location
  properties: {
    sku: {
      name: 'WAF_v2'
      tier: 'WAF_v2'
      capacity: 2
    }
    webApplicationFirewallConfiguration: {
      enabled: true
      firewallMode: 'Prevention'
      ruleSetType: 'OWASP'
      ruleSetVersion: '3.2'
    }
    // Backend pools for AI services
    backendAddressPools: [
      {
        name: 'ai-services-pool'
        properties: {
          backendAddresses: [
            {
              fqdn: '${containerApp.properties.configuration.ingress.fqdn}'
            }
          ]
        }
      }
    ]
  }
}
```

ಇದು ಭಾಗಶಃ ಗೇಟ್‌ವೇ ಸಂಪನ್ಮೂಲವಾಗಿದೆ: ನೈಜ ನಿಯೋಜನೆಗೆ ಗೇಟ್‌ವೇ ಸಬ್‌ನೆಟ್/IP ಕಾನ್ಫಿಗರೇಶನ್, ಫ್ರಂಟ್‌ಎಂಡ್ IPಗಳು ಮತ್ತು ಪೋರ್ಟ್‌ಗಳು, TLS ಲಿಸನರ್‌ಗಳು/ಪ್ರಮಾಣಪತ್ರಗಳು, ಬ್ಯಾಕ್‌ಎಂಡ್ HTTP ಸೆಟ್ಟಿಂಗ್‌ಗಳು/ಪ್ರೋಬ್‌ಗಳು, ರೂಟಿಂಗ್ ನಿಯಮಗಳು ಮತ್ತು ಆದ್ಯತೆಗಳು ಹಾಗೂ ಪರಿಶೀಲಿಸಲಾದ WAF ನೀತಿಯೂ ಅಗತ್ಯ. TLS ಹೋಸ್ಟ್‌ನೇಮ್/SNI ಮತ್ತು ದೃಢೀಕರಣವು Container App ಬ್ಯಾಕ್‌ಎಂಡ್‌ಗೆ ಹೊಂದಿಕೆಯಾಗಬೇಕು.

## 💰 ವೆಚ್ಚ ಆಪ್ಟಿಮೈಸೇಶನ್

### 1. ಸಂಪನ್ಮೂಲಗಳ ಸರಿಯಾದ ಗಾತ್ರ ಆಯ್ಕೆ

**ಪರಿಸರ-ನಿರ್ದಿಷ್ಟ ಕಾನ್ಫಿಗರೇಶನ್‌ಗಳು**:

ಈ ಹೆಸರುಗಳು **ಉದಾಹರಣೆಗಾಗಿ ರೂಪಿಸಿದ ಕಸ್ಟಮ್ ಟೆಂಪ್ಲೇಟ್ ಇನ್‌ಪುಟ್‌ಗಳು**, ಸ್ವಯಂಚಾಲಿತ AZD ಸೆಟ್ಟಿಂಗ್‌ಗಳಲ್ಲ. ಪ್ರತಿಯೊಂದನ್ನೂ ಮೊದಲು `infra/main.parameters.json`/Bicep ಮತ್ತು ಹೋಸ್ಟ್ ಕಾನ್ಫಿಗರೇಶನ್‌ಗೆ ಹೊಂದಿಸಿ. ಉದಾಹರಣೆಗೆ, RAG ಮಾದರಿ ಬಳಸುವುದು `AZURE_SEARCH_SERVICE_SKU` ಮತ್ತು `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY`; ಕೆಳಗಿನ ಸಾಮಾನ್ಯ ಹೆಸರುಗಳನ್ನು ಅಲ್ಲ. Container Apps ಮೆಮೊರಿಗೆ ಬೆಂಬಲಿತ ಘಟಕವನ್ನು ನೀಡಿ, ಉದಾಹರಣೆಗೆ `1Gi` ನಿಜವಾದ ಸಂಪನ್ಮೂಲದಲ್ಲಿ. ಮೂಲಸೌಕರ್ಯ ಬದಲಾವಣೆಗಳನ್ನು ಇದರೊಂದಿಗೆ ಅನ್ವಯಿಸಿ `azd up` ಅಥವಾ `azd provision`; `azd deploy` ಇದೊಂದರಿಂದ ಮಾತ್ರ Bicep ಬದಲಾವಣೆಗಳು ಅನ್ವಯಿಸುವುದಿಲ್ಲ.

```bash
# Development environment
azd env new development
azd env set AZURE_OPENAI_SKU "S0"
azd env set AZURE_OPENAI_CAPACITY 10
azd env set AZURE_SEARCH_SKU "basic"
azd env set CONTAINER_CPU 0.5
azd env set CONTAINER_MEMORY 1.0

# Production environment  
azd env new production
azd env set AZURE_OPENAI_SKU "S0"
azd env set AZURE_OPENAI_CAPACITY 100
azd env set AZURE_SEARCH_SKU "standard"
azd env set CONTAINER_CPU 2.0
azd env set CONTAINER_MEMORY 4.0
```

### 2. ವೆಚ್ಚ ಮೇಲ್ವಿಚಾರಣೆ ಮತ್ತು ಬಜೆಟ್‌ಗಳು

```bicep
// Supply the first day of the current UTC month, e.g. 2026-11-01T00:00:00Z.
param budgetStartDate string

// Cost management and budgets
resource budget 'Microsoft.Consumption/budgets@2024-08-01' = {
  name: 'ai-workload-budget'
  properties: {
    timePeriod: {
      startDate: budgetStartDate
    }
    timeGrain: 'Monthly'
    amount: 2000  // In the billing currency, not necessarily USD
    category: 'Cost'
    notifications: {
      warning: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 80
        contactEmails: [
          'finance@company.com'
          'engineering@company.com'
        ]
        contactRoles: [
          'Owner'
          'Contributor'
        ]
      }
      critical: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 95
        contactEmails: [
          'cto@company.com'
        ]
      }
    }
  }
}
```

ಉದಾಹರಣೆಯ ಸ್ವೀಕರಿಸುವವರನ್ನು ಬದಲಿಸಿ, ವ್ಯಾಪ್ತಿಯ/ಅನುಮತಿಗಳನ್ನು ಪರಿಶೀಲಿಸಿ. ಬಜೆಟ್ ಎಚ್ಚರಿಕೆಗಳು ವಿಳಂಬಿತ ಬಿಲ್ಲಿಂಗ್ ಡೇಟಾವನ್ನು ಬಳಸುತ್ತವೆ ಮತ್ತು ವೆಚ್ಚದ ಗರಿಷ್ಠ ಮಿತಿಯನ್ನು ಜಾರಿಗೊಳಿಸುವುದಿಲ್ಲ.

### 3. ಟೋಕನ್ ಬಳಕೆಯ ಆಪ್ಟಿಮೈಸೇಶನ್

**OpenAI ವೆಚ್ಚ ನಿರ್ವಹಣೆ**:

ಇದು UI ಪೂರ್ವವೀಕ್ಷಣೆಗಾಗಿ ಅಕ್ಷರಾಧಾರಿತ ಅಂದಾಜು ಮಾತ್ರ, **ಮಾದರಿ** ಟೋಕನ್ ಮಿತಿ ಪರಿಶೀಲಕವಲ್ಲ. ಉತ್ಪಾದನಾ ಕೋಡ್ ನಿಯೋಜಿತ ಮಾದರಿಗೆ ಸೂಕ್ತವಾದ ಟೋಕನೈಜರ್ ಬಳಸಬೇಕು ಮತ್ತು ಸಿಸ್ಟಮ್ ಸೂಚನೆಗಳು, ಟೂಲ್ ಸ್ಕೀಮಾಗಳು, ಇತಿಹಾಸ ಹಾಗೂ ಔಟ್‌ಪುಟ್ ಬಜೆಟ್ ಅನ್ನು ಪರಿಗಣಿಸಬೇಕು. ಬಳಕೆದಾರರ ಸಂದೇಶವು ಮಿತಿಮೀರಿದ್ದರೆ ಮೌನವಾಗಿ ಕತ್ತರಿಸುವ ಬದಲು ಅದನ್ನು ತಿರಸ್ಕರಿಸಿ.

```typescript
// Application-level token optimization
class TokenOptimizer {
  private readonly maxTokens = 4000;
  private readonly reserveTokens = 500;
  
  optimizePrompt(userInput: string, context: string): string {
    const availableTokens = this.maxTokens - this.reserveTokens;
    if (this.estimateTokens(userInput) + 8 >= availableTokens) {
      throw new Error("User input exceeds the illustrative prompt budget");
    }
    const estimatedTokens = this.estimateTokens(userInput + context) + 8;
    
    if (estimatedTokens > availableTokens) {
      // Truncate context, not user input
      context = this.truncateContext(context, Math.max(0, availableTokens - this.estimateTokens(userInput) - 8));
    }
    
    return `${context}\n\nUser: ${userInput}`;
  }
  
  private estimateTokens(text: string): number {
    // Rough estimation: 1 token ≈ 4 characters
    return Math.ceil(text.length / 4);
  }

  private truncateContext(text: string, estimatedBudget: number): string {
    return text.slice(0, Math.max(0, estimatedBudget) * 4);
  }
}
```

## ಮೇಲ್ವಿಚಾರಣೆ ಮತ್ತು ವೀಕ್ಷಣೀಯತೆ

### 1. ಸಮಗ್ರ Application Insights

```bicep
// Application Insights with advanced features
resource applicationInsights 'Microsoft.Insights/components@2020-02-02' = {
  name: applicationInsightsName
  location: location
  kind: 'web'
  properties: {
    Application_Type: 'web'
    WorkspaceResourceId: logAnalyticsWorkspace.id
    SamplingPercentage: 100  // Ingestion setting; review cost and SDK sampling separately
    DisableIpMasking: false  // Retain IP masking
  }
}

// Custom metrics for AI operations
resource aiMetricAlerts 'Microsoft.Insights/metricAlerts@2018-03-01' = {
  name: 'ai-high-error-rate'
  location: 'global'
  properties: {
    description: 'Alert when failed request count exceeds 10 in five minutes'
    severity: 2
    enabled: true
    scopes: [
      applicationInsights.id
    ]
    evaluationFrequency: 'PT1M'
    windowSize: 'PT5M'
    criteria: {
      'odata.type': 'Microsoft.Azure.Monitor.SingleResourceMultipleMetricCriteria'
      allOf: [
        {
          name: 'high-error-rate'
          metricName: 'requests/failed'
          operator: 'GreaterThan'
          threshold: 10
          timeAggregation: 'Count'
        }
      ]
    }
  }
}
```

### 2. AI-ನಿರ್ದಿಷ್ಟ ಮೇಲ್ವಿಚಾರಣೆ

**AI ಮಾಪಕಗಳಿಗಾಗಿ ಕಸ್ಟಮ್ ಡ್ಯಾಶ್‌ಬೋರ್ಡ್‌ಗಳು**:

```json
{
  "dashboard": {
    "name": "AI Application Monitoring",
    "tiles": [
      {
        "name": "OpenAI Request Volume",
        "query": "dependencies | where target contains 'openai' | summarize count() by bin(timestamp, 5m)"
      },
      {
        "name": "AI Response Latency",
        "query": "dependencies | where target contains 'openai' | summarize avg(duration) by bin(timestamp, 5m)"
      },
      {
        "name": "Token Usage",
        "query": "customMetrics | where name == 'openai_tokens_used' | summarize sum(value) by bin(timestamp, 1h)"
      },
      {
        "name": "Cost per Hour",
        "query": "customMetrics | where name == 'openai_cost' | summarize sum(value) by bin(timestamp, 1h)"
      }
    ]
  }
}
```

ಈ JSON ಅಪ್ಲಿಕೇಶನ್ ವ್ಯಾಖ್ಯಾನಿಸಿದ ಕರಡು ಮಾತ್ರ; Azure ಪೋರ್ಟಲ್‌ಗೆ ಆಮದು ಮಾಡಬಹುದಾದ ಡ್ಯಾಶ್‌ಬೋರ್ಡ್ ಸ್ಕೀಮಾ ಅಲ್ಲ. ಟೋಕನ್/ವೆಚ್ಚದ ಪ್ರಶ್ನೆಗಳಿಗೆ ನಿಮ್ಮ ಅಪ್ಲಿಕೇಶನ್ ಆ ನಿಖರ ಕಸ್ಟಮ್ ಮಾಪಕಗಳನ್ನು ಹೊರಸೂಸಬೇಕು; ಅವುಗಳನ್ನು AZD ರಚಿಸುವುದಿಲ್ಲ. ನಿಮ್ಮ ನಿಜವಾದ ಮಾದರಿ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗೆ ಅನುಗುಣವಾಗಿ ಅವಲಂಬನೆ ಫಿಲ್ಟರ್‌ಗಳನ್ನು ಹೊಂದಿಸಿ/ಸ್ಪ್ಯಾನ್ ಹೆಸರುಗಳು.

### 3. ಆರೋಗ್ಯ ಪರಿಶೀಲನೆಗಳು ಮತ್ತು ಅಪ್‌ಟೈಮ್ ಮೇಲ್ವಿಚಾರಣೆ

```bicep
// Application Insights availability tests
resource availabilityTest 'Microsoft.Insights/webtests@2022-06-15' = {
  name: 'ai-app-availability-test'
  location: location
  tags: {
    'hidden-link:${applicationInsights.id}': 'Resource'
  }
  properties: {
    SyntheticMonitorId: 'ai-app-availability-test'
    Name: 'AI Application Availability Test'
    Description: 'Tests AI application endpoints'
    Enabled: true
    Frequency: 300  // 5 minutes
    Timeout: 120    // 2 minutes
    Kind: 'standard'
    Locations: [
      {
        Id: 'us-east-2-azr'
      }
      {
        Id: 'us-west-2-azr'
      }
    ]
    Request: {
      RequestUrl: 'https://${webApp.properties.defaultHostName}/health'
      HttpVerb: 'GET'
      FollowRedirects: true
      ParseDependentRequests: false
    }
    ValidationRules: {
      ExpectedHttpStatusCode: 200
      SSLCheck: true
      SSLCertRemainingLifetimeCheck: 7
    }
  }
}
```

## ವಿಪತ್ತು ಮರುಪಡೆಯುವಿಕೆ ಮತ್ತು ಹೆಚ್ಚಿನ ಲಭ್ಯತೆ

ಹಿಂದಿನ ಪರೀಕ್ಷೆಯು ಈಗಾಗಲೇ ಇರುವ App Service `webApp` ಮತ್ತು Application Insights ಸಂಪನ್ಮೂಲವನ್ನು ಊಹಿಸುತ್ತದೆ. ಪ್ರಮಾಣಿತ ಲಭ್ಯತೆ ಪರೀಕ್ಷೆಗಳಿಗೆ ಶುಲ್ಕ ವಿಧಿಸಲಾಗುತ್ತದೆ ಮತ್ತು ತಲುಪಬಹುದಾದ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಅಗತ್ಯವಿದೆ; ಖಾಸಗಿ-ಮಾತ್ರ ಅಪ್ಲಿಕೇಶನ್‌ಗಳಿಗೆ ಸೂಕ್ತವಾದ ಖಾಸಗಿ ಮೇಲ್ವಿಚಾರಣಾ ವಿನ್ಯಾಸ ಬೇಕು. URL ಪಿಂಗ್ ಪರೀಕ್ಷೆಗಳು ಬಳಕೆಯಿಂದ ತೆಗೆದುಹಾಕಲಾಗುತ್ತಿವೆ; ಬದಲಿಗೆ ಬಳಸಿ [ಪ್ರಮಾಣಿತ ಲಭ್ಯತೆ ಪರೀಕ್ಷೆಗಳು](https://learn.microsoft.com/azure/azure-monitor/app/availability).

### 1. ಬಹು-ಪ್ರದೇಶ ನಿಯೋಜನೆ

```yaml
# azure.yaml - Multi-region configuration
name: ai-app-multiregion
services:
  api-primary:
    project: ./api
    host: containerapp
    env:
      AZURE_REGION: eastus
  api-secondary:
    project: ./api
    host: containerapp
    env:
      AZURE_REGION: westus2
```

```bicep
// Separate App Service topology, not the Container Apps declarations above
resource trafficManager 'Microsoft.Network/trafficManagerProfiles@2022-04-01' = {
  name: trafficManagerProfileName
  location: 'global'
  properties: {
    profileStatus: 'Enabled'
    trafficRoutingMethod: 'Priority'
    dnsConfig: {
      relativeName: trafficManagerProfileName
      ttl: 30
    }
    monitorConfig: {
      protocol: 'HTTPS'
      port: 443
      path: '/health'
      intervalInSeconds: 30
      toleratedNumberOfFailures: 3
      timeoutInSeconds: 10
    }
    endpoints: [
      {
        name: 'primary-endpoint'
        type: 'Microsoft.Network/trafficManagerProfiles/azureEndpoints'
        properties: {
          targetResourceId: primaryAppService.id
          endpointStatus: 'Enabled'
          priority: 1
        }
      }
      {
        name: 'secondary-endpoint'
        type: 'Microsoft.Network/trafficManagerProfiles/azureEndpoints'
        properties: {
          targetResourceId: secondaryAppService.id
          endpointStatus: 'Enabled'
          priority: 2
        }
      }
    ]
  }
}
```

ಪರಿಸರ ವೇರಿಯಬಲ್‌ಗಳು ಸಂಪನ್ಮೂಲಗಳ ಸ್ಥಳವನ್ನು ಆಯ್ಕೆ ಮಾಡುವುದಿಲ್ಲ. IaC ಪ್ರತ್ಯೇಕ ಪ್ರಾದೇಶಿಕ ಹೋಸ್ಟ್‌ಗಳನ್ನು ಒದಗಿಸಿ, ಪ್ರತಿ ಸೇವೆಯನ್ನು ಇವುಗಳೊಂದಿಗೆ ಜೋಡಿಸಬೇಕು `resourceName` ಅಥವಾ `azd-service-name` ಟ್ಯಾಗ್‌ಗಳು. Traffic Manager ಉದಾಹರಣೆಯು **ಪ್ರತ್ಯೇಕ App Service ಟೋಪಾಲಜಿ** (`primaryAppService`/`secondaryAppService`)ಆಗಿದ್ದು, Container Apps ಘೋಷಣೆಗಳಿಗೆ ರೂಟಿಂಗ್ ಮಾಡುವುದಿಲ್ಲ. Container Apps‌ಗೆ ಸೂಕ್ತವಾಗಿ ಕಾನ್ಫಿಗರ್ ಮಾಡಿದ ಬಾಹ್ಯ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಅಗತ್ಯವಿದೆ/ಫ್ರಂಟ್ ಡೋರ್, TLS/ಕಸ್ಟಮ್-ಡೊಮೇನ್ ರೂಟಿಂಗ್ ಮತ್ತು ಆರೋಗ್ಯ ಪ್ರೋಬ್‌ಗಳು.

### 2. ಡೇಟಾ ಬ್ಯಾಕಪ್ ಮತ್ತು ಮರುಪಡೆಯುವಿಕೆ

```bicep
// Backup configuration for critical data
resource backupVault 'Microsoft.DataProtection/backupVaults@2023-05-01' = {
  name: backupVaultName
  location: location
  identity: {
    type: 'SystemAssigned'
  }
  properties: {
    storageSettings: [
      {
        datastoreType: 'VaultStore'
        type: 'LocallyRedundant'
      }
    ]
  }
}

```

ವಾಲ್ಟ್ ಒಂದರಿಂದಲೇ ಯಾವುದಕ್ಕೂ ಬ್ಯಾಕಪ್ ಆಗುವುದಿಲ್ಲ. ಕಾನ್ಫಿಗರ್ ಮಾಡಿ **ವರ್ಕ್‌ಲೋಡ್‌ಗೆ ನಿರ್ದಿಷ್ಟವಾದ ಬೆಂಬಲಿತ ನೀತಿ ಮತ್ತು ಬ್ಯಾಕಪ್ ಇನ್‌ಸ್ಟಾನ್ಸ್**, ಮೂಲದ ಅನುಮತಿಗಳು, ಸಂಗ್ರಹಣಾ ಅವಧಿ ಮತ್ತು ಮರುಸ್ಥಾಪನೆ ಪರೀಕ್ಷೆಗಳನ್ನು ಬಳಸಿ [Azure Backup ಬೆಂಬಲ ಮ್ಯಾಟ್ರಿಕ್ಸ್](https://learn.microsoft.com/azure/backup/backup-support-matrix). ಹೋಸ್ಟ್ ಮಾಡಿದ Azure OpenAI ಮಾದರಿ ನಿಯೋಜನೆಗಳಿಗಾಗಿ ಸಾಮಾನ್ಯ Azure Backup ನೀತಿ ಇಲ್ಲ. ಮೂಲಸೌಕರ್ಯ/ಮಾದರಿ ನಿಯೋಜನಾ ವ್ಯಾಖ್ಯಾನಗಳನ್ನು ಮೂಲ ನಿಯಂತ್ರಣದಲ್ಲಿ ಇರಿಸಿ; ಅಪ್‌ಲೋಡ್ ಮಾಡಿದ ದಾಖಲೆಗಳು, ಅಪ್ಲಿಕೇಶನ್ ಡೇಟಾ ಮತ್ತು ಫೈನ್-ಟ್ಯೂನಿಂಗ್ ಕಲಾಕೃತಿಗಳನ್ನು ಪ್ರತಿಯೊಂದು ಆಧಾರ ಸೇವೆಯ ಬೆಂಬಲಿತ ಬ್ಯಾಕಪ್/ರಫ್ತು ವೈಶಿಷ್ಟ್ಯಗಳನ್ನು ಬಳಸಿ ರಕ್ಷಿಸಿ. RPO/ಮತ್ತು RTO ಅನ್ನು ಸ್ಪಷ್ಟವಾಗಿ ವ್ಯಾಖ್ಯಾನಿಸಿ, ಪರೀಕ್ಷಿಸಿ.

## DevOps ಮತ್ತು CI/CD ಏಕೀಕರಣ

### 1. GitHub Actions ಕಾರ್ಯಪ್ರವಾಹ

```yaml
# .github/workflows/deploy-ai-app.yml
name: Deploy AI Application

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Setup Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'
          
      - name: Install dependencies
        run: |
          pip install -r requirements.txt
          pip install pytest
          
      - name: Run tests
        run: pytest tests/
        
      - name: AI Safety Tests
        run: |
          python scripts/test_ai_safety.py
          python scripts/validate_prompts.py

```

ಇದು ಕಾರ್ಯಪ್ರವಾಹದ **ಪರೀಕ್ಷೆ-ಮಾತ್ರ ಭಾಗ** ಮಾತ್ರವಾಗಿದ್ದು, ನೀವು ರಚಿಸಿರುವುದನ್ನು ಊಹಿಸುತ್ತದೆ `requirements.txt`, `tests/`, ಮತ್ತು ಎರಡು ಸುರಕ್ಷತಾ ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳು. ದೃಢೀಕೃತ OIDC ಒದಗಿಸುವಿಕೆ/ನಿಯೋಜನಾ ಕಾರ್ಯಗಳನ್ನು [CI/CD ಪೈಪ್‌ಲೈನ್ ಕಾನ್ಫಿಗರೇಶನ್](#cicd-pipeline-configuration)ಇದರೊಂದಿಗೆ ಸೇರಿಸಿ `needs: test`, ವಿಶ್ವಾಸಾರ್ಹ ಪುಶ್/ಮತ್ತು ಸಂರಕ್ಷಿತ GitHub ಪರಿಸರಗಳಿಗಾಗಿ ಕೈಯಾರೆ ಟ್ರಿಗರ್ ಹೊಂದಿಸಿ. ವಿಶ್ವಾಸಾರ್ಹವಲ್ಲದ ಪುಲ್ ರಿಕ್ವೆಸ್ಟ್ ಕೋಡ್ ಅನ್ನು ಕ್ಲೌಡ್ ರುಜುವಾತುಗಳೊಂದಿಗೆ ನಿಯೋಜಿಸಬೇಡಿ. ಹೊಸ ರನ್ನರ್‌ನಲ್ಲಿ ಆಯ್ಕೆಮಾಡಿದ ಸ್ಥಳೀಯ AZD ಪರಿಸರವಿರುವುದಿಲ್ಲ; ಪರಿಸರವನ್ನು ಒದಗಿಸಿ/ಚಂದಾದಾರಿಕೆ/ಸ್ಥಳದ ಇನ್‌ಪುಟ್‌ಗಳನ್ನು ಒದಗಿಸಿ ಮತ್ತು ಬಳಸಿ `azd auth login`, ಇದೊಂದನ್ನೇ ಅಲ್ಲ `azure/login`.

### 2. ಮೂಲಸೌಕರ್ಯ ಮೌಲ್ಯೀಕರಣ

```bash
# scripts/validate_infrastructure.sh
#!/bin/bash
set -euo pipefail

echo "Validating AI infrastructure deployment..."

# Requires Azure CLI login and the resource group selected explicitly.
: "${AZURE_RESOURCE_GROUP:?Set AZURE_RESOURCE_GROUP}"
: "${AZURE_OPENAI_NAME:?Set AZURE_OPENAI_NAME}"
: "${AZURE_OPENAI_CHAT_DEPLOYMENT:?Set the actual deployment name}"

# A successful empty list is not proof that resources exist.
types=("Microsoft.CognitiveServices/accounts" "Microsoft.Search/searchServices"
       "Microsoft.Storage/storageAccounts" "Microsoft.KeyVault/vaults")
for resource_type in "${types[@]}"; do
    count=$(az resource list --resource-group "$AZURE_RESOURCE_GROUP" \
        --resource-type "$resource_type" --query "length(@)" -o tsv)
    if [[ "$count" -lt 1 ]]; then
        echo "ERROR: No $resource_type found in $AZURE_RESOURCE_GROUP"
        exit 1
    fi
done

# Validate OpenAI model deployments
echo "Validating OpenAI model deployments..."
state=$(az cognitiveservices account deployment show \
  --name "$AZURE_OPENAI_NAME" --resource-group "$AZURE_RESOURCE_GROUP" \
  --deployment-name "$AZURE_OPENAI_CHAT_DEPLOYMENT" \
  --query "properties.provisioningState" -o tsv)
if [[ "$state" != "Succeeded" ]]; then
    echo "ERROR: Required model deployment is not provisioned successfully"
    exit 1
fi

echo "Infrastructure validation completed successfully!"
```

ನಿರೀಕ್ಷಿತ ಫಲಿತಾಂಶ: ಎಲ್ಲಾ ನಿರೀಕ್ಷಿತ ಪ್ರಕಾರಗಳು ಇದ್ದು, ಹೆಸರಿಸಿದ ಮಾದರಿ ನಿಯೋಜನೆ ಒದಗಿಸಲ್ಪಟ್ಟಿದ್ದರೆ ಮಾತ್ರ ಶೂನ್ಯ ನಿರ್ಗಮನ ಕೋಡ್ ಮತ್ತು ಪೂರ್ಣಗೊಂಡ ಸಂದೇಶ. ಇದು ಸಂಪನ್ಮೂಲಗಳ ಪಟ್ಟಿ/ಒದಗಿಸುವಿಕೆಯ ಸ್ಥಿತಿಯನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ, **ಆದರೆ** ಸಂಪನ್ಮೂಲ ಆರೋಗ್ಯ, ನಿಖರ ಟೋಪಾಲಜಿ, RBAC, ನೆಟ್‌ವರ್ಕ್ ತಲುಪುವಿಕೆ ಅಥವಾ ಮಾದರಿಯ ವರ್ತನೆಯನ್ನು ಅಲ್ಲ. ನಿಮ್ಮ ವಾಸ್ತುಶಿಲ್ಪಕ್ಕೆ ನಿರೀಕ್ಷಿತ ಪ್ರಕಾರಗಳನ್ನು ಹೊಂದಿಸಿ; ನಂತರ ಪ್ರತ್ಯೇಕ ದೃಢೀಕೃತ ಅಪ್ಲಿಕೇಶನ್ ಸಿದ್ಧತೆ ಪರೀಕ್ಷೆ ನಡೆಸಿ.

## ಉತ್ಪಾದನಾ ಸಿದ್ಧತೆಯ ಪರಿಶೀಲನಾ ಪಟ್ಟಿ

### ಭದ್ರತೆ ✅
- [ ] ಎಲ್ಲ ಸೇವೆಗಳೂ ನಿರ್ವಹಿತ ಗುರುತುಗಳನ್ನು ಬಳಸುತ್ತವೆ
- [ ] ರಹಸ್ಯಗಳನ್ನು Key Vault ನಲ್ಲಿ ಸಂಗ್ರಹಿಸಲಾಗಿದೆ
- [ ] ಖಾಸಗಿ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗಳನ್ನು ಕಾನ್ಫಿಗರ್ ಮಾಡಲಾಗಿದೆ
- [ ] ನೆಟ್‌ವರ್ಕ್ ಭದ್ರತಾ ಗುಂಪುಗಳನ್ನು ಜಾರಿಗೊಳಿಸಲಾಗಿದೆ
- [ ] ಕನಿಷ್ಠ ಸೌಲಭ್ಯದೊಂದಿಗೆ RBAC
- [ ] ಸಾರ್ವಜನಿಕ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗಳಲ್ಲಿ WAF ಸಕ್ರಿಯಗೊಳಿಸಲಾಗಿದೆ

### ಕಾರ್ಯಕ್ಷಮತೆ ✅
- [ ] ಸ್ವಯಂ-ಸ್ಕೇಲಿಂಗ್ ಕಾನ್ಫಿಗರ್ ಮಾಡಲಾಗಿದೆ
- [ ] ಕ್ಯಾಶಿಂಗ್ ಜಾರಿಗೊಳಿಸಲಾಗಿದೆ
- [ ] ಲೋಡ್ ಸಮತೋಲನ ವ್ಯವಸ್ಥೆ ಹೊಂದಿಸಲಾಗಿದೆ
- [ ] ಸ್ಥಿರ ವಿಷಯಕ್ಕಾಗಿ CDN
- [ ] ಡೇಟಾಬೇಸ್ ಸಂಪರ್ಕ ಪೂಲಿಂಗ್
- [ ] ಟೋಕನ್ ಬಳಕೆಯ ಆಪ್ಟಿಮೈಸೇಶನ್

### ಮೇಲ್ವಿಚಾರಣೆ ✅
- [ ] Application Insights ಕಾನ್ಫಿಗರ್ ಮಾಡಲಾಗಿದೆ
- [ ] ಕಸ್ಟಮ್ ಮಾಪಕಗಳನ್ನು ವ್ಯಾಖ್ಯಾನಿಸಲಾಗಿದೆ
- [ ] ಎಚ್ಚರಿಕೆ ನಿಯಮಗಳನ್ನು ಹೊಂದಿಸಲಾಗಿದೆ
- [ ] ಡ್ಯಾಶ್‌ಬೋರ್ಡ್ ರಚಿಸಲಾಗಿದೆ
- [ ] ಆರೋಗ್ಯ ಪರಿಶೀಲನೆಗಳನ್ನು ಜಾರಿಗೊಳಿಸಲಾಗಿದೆ
- [ ] ಲಾಗ್ ಸಂಗ್ರಹಣಾ ನೀತಿಗಳು

### ವಿಶ್ವಾಸಾರ್ಹತೆ ✅
- [ ] ಬಹು-ಪ್ರದೇಶ ನಿಯೋಜನೆ
- [ ] ಬ್ಯಾಕಪ್ ಮತ್ತು ಮರುಪಡೆಯುವಿಕೆ ಯೋಜನೆ
- [ ] ಸರ್ಕ್ಯೂಟ್ ಬ್ರೇಕರ್‌ಗಳನ್ನು ಜಾರಿಗೊಳಿಸಲಾಗಿದೆ
- [ ] ಮರುಪ್ರಯತ್ನ ನೀತಿಗಳನ್ನು ಕಾನ್ಫಿಗರ್ ಮಾಡಲಾಗಿದೆ
- [ ] ಸುಗಮವಾಗಿ ಕುಗ್ಗಿದ ಕಾರ್ಯಕ್ಷಮತೆ
- [ ] ಆರೋಗ್ಯ ಪರಿಶೀಲನೆ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗಳು

### ವೆಚ್ಚ ನಿರ್ವಹಣೆ ✅
- [ ] ಬಜೆಟ್ ಎಚ್ಚರಿಕೆಗಳನ್ನು ಕಾನ್ಫಿಗರ್ ಮಾಡಲಾಗಿದೆ
- [ ] ಸಂಪನ್ಮೂಲಗಳ ಸರಿಯಾದ ಗಾತ್ರ ಆಯ್ಕೆ
- [ ] Dev/ಪರೀಕ್ಷಾ ರಿಯಾಯಿತಿಗಳನ್ನು ಅನ್ವಯಿಸಲಾಗಿದೆ
- [ ] ಮೀಸಲು ಇನ್‌ಸ್ಟಾನ್ಸ್‌ಗಳನ್ನು ಖರೀದಿಸಲಾಗಿದೆ
- [ ] ವೆಚ್ಚ ಮೇಲ್ವಿಚಾರಣಾ ಡ್ಯಾಶ್‌ಬೋರ್ಡ್
- [ ] ನಿಯಮಿತ ವೆಚ್ಚ ಪರಿಶೀಲನೆಗಳು

### ಅನುಸರಣೆ ✅
- [ ] ಡೇಟಾ ನೆಲೆಸುವಿಕೆಯ ಅವಶ್ಯಕತೆಗಳನ್ನು ಪೂರೈಸಲಾಗಿದೆ
- [ ] ಆಡಿಟ್ ಲಾಗಿಂಗ್ ಸಕ್ರಿಯಗೊಳಿಸಲಾಗಿದೆ
- [ ] ಅನುಸರಣೆ ನೀತಿಗಳನ್ನು ಅನ್ವಯಿಸಲಾಗಿದೆ
- [ ] ಭದ್ರತಾ ಮೂಲಮಟ್ಟಗಳನ್ನು ಜಾರಿಗೊಳಿಸಲಾಗಿದೆ
- [ ] ನಿಯಮಿತ ಭದ್ರತಾ ಮೌಲ್ಯಮಾಪನಗಳು
- [ ] ಘಟನೆ ಪ್ರತಿಕ್ರಿಯಾ ಯೋಜನೆ

## ಕಾರ್ಯಕ್ಷಮತಾ ಮಾನದಂಡಗಳು

### ಉದಾಹರಣೆಯ ಉತ್ಪಾದನಾ ಗುರಿಗಳು

ಇವು ಚರ್ಚಿಸಿ ಒಪ್ಪಿಕೊಳ್ಳಲು ಮತ್ತು ಲೋಡ್ ಪರೀಕ್ಷೆ ಮಾಡಲು ಇರುವ ಉದಾಹರಣೆಯ SLOಗಳು; ಅಳೆಯಲಾದ ಮಾನದಂಡಗಳು ಅಥವಾ ಖಾತರಿಗಳಲ್ಲ. ಪ್ರತಿಕ್ರಿಯೆಯ ವಿಳಂಬವು ಮಾದರಿಯ/ಔಟ್‌ಪುಟ್ ಉದ್ದವನ್ನು ಅವಲಂಬಿಸಿದೆ; ಮಾಸಿಕ ಟೋಕನ್ ವೆಚ್ಚವು ಟೋಕನ್ ಸಂಖ್ಯೆಯೊಂದನ್ನೇ ಅಲ್ಲ, ಟ್ರಾಫಿಕ್ ಮತ್ತು ಬೆಲೆಗಳನ್ನು ಅವಲಂಬಿಸಿದೆ.

| ಮಾಪಕ | ಗುರಿ | ಮೇಲ್ವಿಚಾರಣೆ |
|--------|--------|------------|
| **ಪ್ರತಿಕ್ರಿಯೆ ಸಮಯ** | < 2 ಸೆಕೆಂಡುಗಳು | Application Insights |
| **ಲಭ್ಯತೆ** | 99.9% | ಅಪ್‌ಟೈಮ್ ಮೇಲ್ವಿಚಾರಣೆ |
| **ದೋಷ ಪ್ರಮಾಣ** | < 0.1% | ಅಪ್ಲಿಕೇಶನ್ ಲಾಗ್‌ಗಳು |
| **ಮಾದರಿ ವೆಚ್ಚ** | < $500/ತಿಂಗಳಿಗೆ (ಉದಾಹರಣೆಯ ಬಜೆಟ್) | ವೆಚ್ಚ ನಿರ್ವಹಣೆ |
| **ಏಕಕಾಲೀನ ಬಳಕೆದಾರರು** | 1000+ | ಲೋಡ್ ಪರೀಕ್ಷೆ |
| **ಮರುಪ್ರಾಪ್ತಿ ಸಮಯ** | < 1 ಗಂಟೆ | ವಿಪತ್ತು ಮರುಪ್ರಾಪ್ತಿ ಪರೀಕ್ಷೆಗಳು |

### ಲೋಡ್ ಪರೀಕ್ಷೆ

ಲೋಡ್-ಪರೀಕ್ಷಾ ಸ್ಕ್ರಿಪ್ಟ್‌ಗಾಗಿ ಕೆಳಗಿನದು ಒಂದು ಇಂಟರ್‌ಫೇಸ್ ರೂಪರೇಖೆ **ನೀವು ಕಾರ್ಯಗತಗೊಳಿಸಬೇಕು**; ಈ ರೆಪೊಸಿಟರಿಯು ಒದಗಿಸುವುದಿಲ್ಲ `scripts/load_test.py`. ನಿಮ್ಮ ಆಯ್ಕೆಯ ಲೋಡ್-ಪರೀಕ್ಷಾ ಸಾಧನದಲ್ಲಿ ಅದನ್ನು ಚಲಾಯಿಸುವ ಮೊದಲು, ವಿನಂತಿಯ ಪೇಲೋಡ್‌ಗಳು, ದೃಢೀಕರಣ, ಪ್ರತಿನಿಧಿ ಕೆಲಸದಭಾರಗಳು, ಶೇಕಡಾವಾರು ಲೇಟೆನ್ಸಿ/ದೋಷಗಳ ಕುರಿತ ಅಸರ್ಷನ್‌ಗಳು ಮತ್ತು ವೆಚ್ಚದ ಮಿತಿಯನ್ನು ನಿರ್ಧರಿಸಿ:

```bash
# Load testing script for AI applications
python scripts/load_test.py \
  --endpoint https://your-ai-app.azurewebsites.net \
  --concurrent-users 100 \
  --duration 300 \
  --ramp-up 60
```

## 🤝 ಸಮುದಾಯದ ಉತ್ತಮ ಅಭ್ಯಾಸಗಳು

Microsoft Foundry Discord ಸಮುದಾಯದ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ಆಧರಿಸಿ:

### ಸಮುದಾಯದ ಪ್ರಮುಖ ಶಿಫಾರಸುಗಳು:

1. **ಚಿಕ್ಕದಾಗಿ ಪ್ರಾರಂಭಿಸಿ, ಕ್ರಮೇಣ ವಿಸ್ತರಿಸಿ**: ಮೂಲ SKUಗಳಿಂದ ಪ್ರಾರಂಭಿಸಿ, ನೈಜ ಬಳಕೆಯ ಆಧಾರದ ಮೇಲೆ ವಿಸ್ತರಿಸಿ
2. **ಎಲ್ಲವನ್ನೂ ಮೇಲ್ವಿಚಾರಣೆ ಮಾಡಿ**: ಮೊದಲ ದಿನದಿಂದಲೇ ಸಮಗ್ರ ಮೇಲ್ವಿಚಾರಣೆಯನ್ನು ಹೊಂದಿಸಿ
3. **ಭದ್ರತೆಯನ್ನು ಸ್ವಯಂಚಾಲಿತಗೊಳಿಸಿ**: ಏಕರೂಪದ ಭದ್ರತೆಗಾಗಿ ಮೂಲಸೌಕರ್ಯವನ್ನು ಕೋಡ್ ರೂಪದಲ್ಲಿ ಬಳಸಿ
4. **ಸಂಪೂರ್ಣವಾಗಿ ಪರೀಕ್ಷಿಸಿ**: ನಿಮ್ಮ ಪೈಪ್‌ಲೈನ್‌ನಲ್ಲಿ AI-ನಿರ್ದಿಷ್ಟ ಪರೀಕ್ಷೆಯನ್ನು ಸೇರಿಸಿ
5. **ವೆಚ್ಚಗಳಿಗೆ ಯೋಜನೆ ಮಾಡಿ**: ಟೋಕನ್ ಬಳಕೆಯನ್ನು ಮೇಲ್ವಿಚಾರಣೆ ಮಾಡಿ ಮತ್ತು ಆರಂಭದಲ್ಲೇ ಬಜೆಟ್ ಎಚ್ಚರಿಕೆಗಳನ್ನು ಹೊಂದಿಸಿ

### ತಪ್ಪಿಸಬೇಕಾದ ಸಾಮಾನ್ಯ ಸಮಸ್ಯೆಗಳು:

- ❌ ಕೋಡ್‌ನಲ್ಲಿ API ಕೀಗಳನ್ನು ನೇರವಾಗಿ ಹಾರ್ಡ್‌ಕೋಡ್ ಮಾಡುವುದು
- ❌ ಸೂಕ್ತ ಮೇಲ್ವಿಚಾರಣೆಯನ್ನು ಹೊಂದಿಸದಿರುವುದು
- ❌ ವೆಚ್ಚ ಆಪ್ಟಿಮೈಸೇಶನ್ ಅನ್ನು ಕಡೆಗಣಿಸುವುದು
- ❌ ವೈಫಲ್ಯದ ಸನ್ನಿವೇಶಗಳನ್ನು ಪರೀಕ್ಷಿಸದಿರುವುದು
- ❌ ಆರೋಗ್ಯ ತಪಾಸಣೆಗಳಿಲ್ಲದೆ ನಿಯೋಜಿಸುವುದು

## AZD AI CLI ಆದೇಶಗಳು ಮತ್ತು ವಿಸ್ತರಣೆಗಳು

ಉತ್ಪಾದನಾ AI ಕೆಲಸದ ಹರಿವುಗಳನ್ನು ಸರಳಗೊಳಿಸುವ AI-ನಿರ್ದಿಷ್ಟ ಆದೇಶಗಳು ಮತ್ತು ವಿಸ್ತರಣೆಗಳ ಬೆಳೆಯುತ್ತಿರುವ ಸಮೂಹವನ್ನು AZD ಒಳಗೊಂಡಿದೆ. ಈ ಸಾಧನಗಳು AI ಕೆಲಸದಭಾರಗಳ ಸ್ಥಳೀಯ ಅಭಿವೃದ್ಧಿ ಮತ್ತು ಉತ್ಪಾದನಾ ನಿಯೋಜನೆಯ ನಡುವಿನ ಅಂತರವನ್ನು ಕಡಿಮೆ ಮಾಡುತ್ತವೆ.

> **Foundry GA ನವೀಕರಣ (2026-11-09):** ಈ `microsoft.foundry` ಬಂಡಲ್ ಈ ದಿನಾಂಕದಂದು ತಲುಪಿತು **1.0 / ಸಾಮಾನ್ಯ ಲಭ್ಯತೆ** ರಂದು [ನವೆಂಬರ್ 5, 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). ಈ ಕೆಲಸದ ಹರಿವಿಗಾಗಿ ಬಳಸಿ **`azd >= 1.37.0`** . ಹಿಂದಿನ `azd 1.37.2`, agents beta.23 ಮತ್ತು evaluations beta.2 ಕುರಿತ ವಿಮರ್ಶೆಯನ್ನು ಪ್ರಸ್ತುತ ಬಂಡಲ್ ಆವೃತ್ತಿಯಾಗಿ ಅಲ್ಲ, ವಲಸೆಯ ಇತಿಹಾಸವಾಗಿ ಕೆಳಗೆ ಉಳಿಸಲಾಗಿದೆ. ಇದು ದಸ್ತಾವೇಜೀಕರಣದ/ಮೂಲ ಪರಿಶೀಲನೆಯಾಗಿದೆ; ನೇರ ನಿಯೋಜನೆ ದೃಢೀಕರಣವೂ ಅಲ್ಲ, ಪ್ರತಿಯೊಂದು ಐಚ್ಛಿಕ ವಿಸ್ತರಣೆ, API ಅಥವಾ ಪೂರ್ವವೀಕ್ಷಣೆ ವೈಶಿಷ್ಟ್ಯ GA ಆಗಿದೆ ಎಂಬ ಹೇಳಿಕೆಯೂ ಅಲ್ಲ.

### AI ಗಾಗಿ AZD ವಿಸ್ತರಣೆಗಳು

AI-ನಿರ್ದಿಷ್ಟ ಸಾಮರ್ಥ್ಯಗಳನ್ನು ಸೇರಿಸಲು AZD ವಿಸ್ತರಣೆ ವ್ಯವಸ್ಥೆಯನ್ನು ಬಳಸುತ್ತದೆ. ವಿಸ್ತರಣೆಗಳನ್ನು ಈ ಮೂಲಕ ಸ್ಥಾಪಿಸಿ ಮತ್ತು ನಿರ್ವಹಿಸಿ:

```bash
# List all available extensions (including AI)
azd extension list

# Inspect installed versions
azd version
azd ext list --installed

# Install the GA Foundry bundle
azd ext install microsoft.foundry

# Install the separate Foundry evaluations extension
azd extension install azure.ai.evaluations

# Install the fine-tuning extension
azd extension install azure.ai.finetune

# Install the custom models extension
azd extension install azure.ai.models

# Upgrade the Foundry bundle
azd ext upgrade microsoft.foundry
```

**ಲಭ್ಯವಿರುವ AI ವಿಸ್ತರಣೆಗಳು:**

| ವಿಸ್ತರಣೆ | ಉದ್ದೇಶ | ಸ್ಥಿತಿ |
|-----------|---------|--------|
| `microsoft.foundry` | ಕೆಳಗಿನ ಏಳು ಕೋರ್ ವಿಸ್ತರಣೆಗಳನ್ನು ಸ್ಥಾಪಿಸುವ ಮೆಟಾ-ಪ್ಯಾಕೇಜ್; ಇದಕ್ಕೇ ಸ್ವಂತ ಆದೇಶ ಗುಂಪು ಇಲ್ಲ | GA ಬಂಡಲ್ 1.0 |
| `azure.ai.agents` | `azd ai agent`: ಏಜೆಂಟ್ ಸೆಟಪ್, ಸ್ಥಳೀಯ ಕಾರ್ಯಗತಗೊಳಿಸುವಿಕೆ ಮತ್ತು ಕಾರ್ಯಾಚರಣೆಗಳು | ಸೇರಿಸಲಾಗಿದೆ; ಸ್ವತಂತ್ರ ಆವೃತ್ತಿ ನಿರ್ವಹಣೆ |
| `azure.ai.connections` | `azd ai connection`: ಪ್ರಾಜೆಕ್ಟ್ ಸಂಪರ್ಕಗಳು | ಸೇರಿಸಲಾಗಿದೆ; ಸ್ವತಂತ್ರ ಆವೃತ್ತಿ ನಿರ್ವಹಣೆ |
| `azure.ai.inspector` | `azd ai inspector`: ಸ್ಥಳೀಯ Agent Inspector UI | ಸೇರಿಸಲಾಗಿದೆ; ಸ್ವತಂತ್ರ ಆವೃತ್ತಿ ನಿರ್ವಹಣೆ |
| `azure.ai.projects` | `azd ai project`: ಪ್ರಾಜೆಕ್ಟ್ ಸಂಪನ್ಮೂಲಗಳು ಮತ್ತು ಮಾದರಿ ನಿಯೋಜನೆಗಳು | ಸೇರಿಸಲಾಗಿದೆ; ಸ್ವತಂತ್ರ ಆವೃತ್ತಿ ನಿರ್ವಹಣೆ |
| `azure.ai.routines` | `azd ai routine`: ವೇಳಾಪಟ್ಟಿಗಳು ಮತ್ತು ಟ್ರಿಗರ್‌ಗಳು | ಸೇರಿಸಲಾಗಿದೆ; ಸ್ವತಂತ್ರ ಆವೃತ್ತಿ ನಿರ್ವಹಣೆ |
| `azure.ai.skills` | `azd ai skill`: ಮರುಬಳಕೆ ಮಾಡಬಹುದಾದ ವರ್ತನಾ ಮಾರ್ಗಸೂಚಿಗಳು | ಸೇರಿಸಲಾಗಿದೆ; ಸ್ವತಂತ್ರ ಆವೃತ್ತಿ ನಿರ್ವಹಣೆ |
| `azure.ai.toolboxes` | `azd ai toolbox`: ಆವೃತ್ತಿ ಹೊಂದಿರುವ ಸಾಧನ ಸಂಗ್ರಹಗಳು | ಸೇರಿಸಲಾಗಿದೆ; ಸ್ವತಂತ್ರ ಆವೃತ್ತಿ ನಿರ್ವಹಣೆ |
| `azure.ai.evaluations` | ಮೌಲ್ಯಮಾಪನ ಡೇಟಾಸೆಟ್‌ಗಳು, ಮೌಲ್ಯಮಾಪಕರು, ಮೌಲ್ಯಮಾಪನ ಗುಂಪುಗಳು ಮತ್ತು ರನ್‌ಗಳು | ಪ್ರತ್ಯೇಕ ಸ್ಥಾಪನೆ/ಬಿಡುಗಡೆ |
| `azure.ai.dataset` | ಡೇಟಾಸೆಟ್ ನೋಂದಣಿ ಮತ್ತು ಆವೃತ್ತಿ ನಿರ್ವಹಣೆ | ಪ್ರತ್ಯೇಕ ಸ್ಥಾಪನೆ/ಬಿಡುಗಡೆ |
| `azure.ai.finetune` | Foundry ಮಾದರಿ ಫೈನ್-ಟ್ಯೂನಿಂಗ್ | ಪ್ರತ್ಯೇಕ ಸ್ಥಾಪನೆ/ಬಿಡುಗಡೆ |
| `azure.ai.models` | Foundry ಕಸ್ಟಮ್ ಮಾದರಿಗಳು | ಪ್ರತ್ಯೇಕ ಸ್ಥಾಪನೆ/ಬಿಡುಗಡೆ |

ಸ್ಥಾಪಿಸುವುದು `azure.ai.agents` ಪ್ರತ್ಯೇಕವಾಗಿ ಇನ್ನೂ ಬೆಂಬಲಿತವಾಗಿದೆ ಮತ್ತು ಅದರ ಅವಲಂಬನೆಗಳನ್ನು ಸ್ಥಾಪಿಸುತ್ತದೆ; GA ಕೆಲಸದ ಹರಿವಿಗೆ ಈ ಕೋರ್ಸ್‌ನ ಡೀಫಾಲ್ಟ್ ಬಂಡಲ್ ಆಗಿದೆ. ಬಂಡಲ್ GA ಆಗಿರುವುದರಿಂದ ಅದರ ಘಟಕಗಳ ಐಚ್ಛಿಕ ವೈಶಿಷ್ಟ್ಯಗಳ ಬಿಡುಗಡೆ ಸ್ಥಿತಿಗೆ ಸಮಗ್ರ ಖಾತರಿ ಸಿಗುವುದಿಲ್ಲ. ನೋಡಿ [ವಿಸ್ತರಣೆ ಪ್ಯಾಕೇಜಿಂಗ್ ಮತ್ತು ಪರಿಶೀಲನೆ](https://learn.microsoft.com/azure/foundry/agents/how-to/install-cli-foundry-extensions) ಮತ್ತು ಅವುಗಳನ್ನು ಬಳಸುವ ಮೊದಲು ಸ್ಥಾಪಿತ ಆದೇಶಗಳ ಸಹಾಯ ಮಾಹಿತಿಯನ್ನು ಪರಿಶೀಲಿಸಿ.

> ಮೊದಲು ಕೋರ್ CLI ಅನ್ನು ಇದರಿಂದ ಅಪ್‌ಗ್ರೇಡ್ ಮಾಡಿ `azd update` ಅಥವಾ ಸೂಕ್ತವಾದ [ಸ್ಥಾಪನೆ/ನವೀಕರಣ ವಿಧಾನ](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd), ನಂತರ ಚಲಾಯಿಸಿ `azd ext upgrade microsoft.foundry`. ಅಗತ್ಯವಿದ್ದಂತೆ ಪ್ರತ್ಯೇಕವಾಗಿ ಸ್ಥಾಪಿಸಿದ evaluations ಅನ್ನು ಇದರಿಂದ ನವೀಕರಿಸಿ `azd ext upgrade azure.ai.evaluations`. ಕೋರ್‌ನಲ್ಲಿ `azd upgrade` ಆದೇಶವಿಲ್ಲ. ಉತ್ಪಾದನಾ ಸ್ವಯಂಚಾಲಿತಗೊಳಿಸುವಿಕೆಯಲ್ಲಿ ಸ್ವತಂತ್ರ ಆವೃತ್ತಿ ಹೊಂದಿರುವ ವಿಸ್ತರಣೆಗಳನ್ನು ದಾಖಲಿಸಿ ಮತ್ತು ಪರಿಶೀಲಿಸಿ; ಅಪ್‌ಗ್ರೇಡ್ ಮಾಡಿದರೆ ಹಳೆಯ ಸಂರಚನೆ ಸ್ವಯಂಚಾಲಿತವಾಗಿ ವಲಸೆ ಹೋಗುವುದಿಲ್ಲ.

### ಇತ್ತೀಚಿನ ಬಿಡುಗಡೆ ಬದಲಾವಣೆಗಳು ಮತ್ತು ದೋಷ ಪರಿಹಾರಗಳು

| ಬಿಡುಗಡೆ | ಈ ಕೋರ್ಸ್‌ಗೆ ಆಗುವ ಬದಲಾವಣೆಗಳು |
|---------|------------------------------|
| `microsoft.foundry` 1.0 GA (2026-11-05) | ಏಳು ವಿಸ್ತರಣೆಗಳ ಬಂಡಲ್ ಅನ್ನು ಡೀಫಾಲ್ಟ್ ಆಗಿ ಬಳಸಿ, ಏಜೆಂಟ್/ನಿಯೋಜನೆ ಸೆಟ್ಟಿಂಗ್‌ಗಳನ್ನು ಇದರಲ್ಲಿ ಇರಿಸಿ `azure.yaml`, Agent Inspector ಮೂಲಕ ಸ್ಥಳೀಯವಾಗಿ ಪರೀಕ್ಷಿಸಿ ಮತ್ತು ರಿಮೋಟ್ Foundry ಬಿಲ್ಡ್‌ಗಾಗಿ ಕೋಡ್ ಅಪ್‌ಲೋಡ್ ಮಾಡಿ. evaluations ಅನ್ನು ಪ್ರತ್ಯೇಕವಾಗಿ ಸ್ಥಾಪಿಸಿ ಮತ್ತು CI ರನ್ನರ್‌ಗಳಲ್ಲಿ ಅಗತ್ಯವಿರುವ ವಿಸ್ತರಣೆಗಳನ್ನು ಮತ್ತೆ ಸ್ಥಾಪಿಸಿ. |
| `azd 1.37.0` | ಸ್ಥಿರ deployment-preview APIಗಳನ್ನು ಸೇರಿಸುತ್ತದೆ ಮತ್ತು ಸಂಬಂಧವಿಲ್ಲದ `azure.yaml` ಸೆಟ್ಟಿಂಗ್‌ಗಳನ್ನು ಮರುಬರೆಯುವ ವಿಸ್ತರಣೆ ಸಂಪಾದನೆಗಳನ್ನು ಸರಿಪಡಿಸುತ್ತದೆ. |
| `azd 1.37.1` | ವಿಸ್ತರಣೆಗಳಾದ್ಯಂತ Ctrl+C ಪ್ರಸರಣವನ್ನು ಸರಿಪಡಿಸುತ್ತದೆ ಮತ್ತು ರದ್ದತಿ/ಸಮಯ ಮೀರಿಕೆಯನ್ನು ಸಾಮಾನ್ಯ ವೈಫಲ್ಯಗಳಿಂದ ಪ್ರತ್ಯೇಕಿಸುತ್ತದೆ. |
| `azd 1.37.2` | ಒದಗಿಸುವಿಕೆಯ ಮಾನ್ಯೀಕರಣವನ್ನು ಸುಧಾರಿಸುತ್ತದೆ: ನಿರ್ಣಾಯಕ ಎಚ್ಚರಿಕೆಗಳಿಗೆ ಡೀಫಾಲ್ಟ್ **ಇಲ್ಲ**, ಎಂದು ಇರುತ್ತದೆ; ಮೇಲ್ವಿಚಾರಣೆಯಿಲ್ಲದ ರನ್‌ಗಳಲ್ಲಿ ದೃಢೀಕರಣವಿಲ್ಲದೆ ವಿಫಲವಾಗುತ್ತದೆ ಮತ್ತು ರದ್ದತಿಯಾದಾಗ ಒದಗಿಸುವಿಕೆಯ ನಂತರದ ಹೂಕ್‌ಗಳನ್ನು ಬಿಟ್ಟುಬಿಡುತ್ತದೆ. ಆ ಆಲ್ಫಾ ವೈಶಿಷ್ಟ್ಯ ಸಕ್ರಿಯವಾಗಿದ್ದಾಗ Deployment Stacks ನಿರಾಕರಣೆ ಪಟ್ಟಿಗಳಲ್ಲಿನ ಪರಿಹರಿಸದ ಪರಿಸರ ಮೌಲ್ಯಗಳನ್ನೂ ಸರಿಪಡಿಸುತ್ತದೆ. |
| ಏಜೆಂಟ್‌ಗಳು `beta.22` | ಮೌಲ್ಯಮಾಪನವನ್ನು ಇದಕ್ಕೆ ವಲಸೆ ಮಾಡುತ್ತದೆ `azd ai eval`, ಆಪ್ಟಿಮೈಸೇಶನ್ ಅನ್ನು GA v1 APIಗೆ ಬದಲಾಯಿಸುತ್ತದೆ, ಬಹುವಚನವನ್ನು ಕಡ್ಡಾಯಗೊಳಿಸುತ್ತದೆ `toolboxes`, ಮತ್ತು managed-harness, voice ಹಾಗೂ ದೀರ್ಘಕಾಲ ನಡೆಯುವ ಪೂರ್ವವೀಕ್ಷಣೆ ಆಯ್ಕೆಗಳನ್ನು ಪ್ರತ್ಯೇಕಿಸುತ್ತದೆ. ಪರಿಸರ-ನಿರ್ದಿಷ್ಟ ಮಾದರಿ ಆಯ್ಕೆ ಮತ್ತು toolbox ದೃಢೀಕರಣವನ್ನು ಸರಿಪಡಿಸುತ್ತದೆ. |
| ಏಜೆಂಟ್‌ಗಳು `beta.23` | ಇದನ್ನು ಒದಗಿಸುತ್ತದೆ `init --harness`; A2A 0.3 ಉತ್ತರದ ಔಟ್‌ಪುಟ್, ಅಮಾನ್ಯ prompt-agent ಮಾರ್ಗಗಳು/ಮೂಲಸೌಕರ್ಯದ ಪದರಗಳಾದ್ಯಂತ ಇರುವ ಮಾಡ್ಯೂಲ್‌ಗಳು, ಸಕ್ರಿಯಗೊಳಿಸುವಿಕೆ-ಸಮಯ ಮೀರಿಕೆಯ ಡಯಾಗ್ನೋಸ್ಟಿಕ್ಸ್ ಮತ್ತು ಉಳಿದಿರುವ ಡೆವಲಪರ್ RBAC ಎಚ್ಚರಿಕೆಗಳನ್ನು ಸರಿಪಡಿಸುತ್ತದೆ. |
| ಮೌಲ್ಯಮಾಪನಗಳು `beta.2` | camelCase ಮೌಲ್ಯಮಾಪನ ಸಂರಚನೆಯನ್ನು ಕಡ್ಡಾಯಗೊಳಿಸುತ್ತದೆ, ಸ್ಥಿರ/ಸಿಮ್ಯುಲೇಟೆಡ್ ಸಂಭಾಷಣೆ ರಚನೆ ಮತ್ತು ಸ್ಪಷ್ಟ ಸ್ಥಳೀಯ-ಫೈಲ್ ಮೂಲಗಳನ್ನು ಸೇರಿಸುತ್ತದೆ; ಡೇಟಾಸೆಟ್ ಗುರುತು/ಆವೃತ್ತಿ ನಿರ್ವಹಣೆ, ಗುಣಮಟ್ಟ-ಗೇಟ್ ಎಣಿಕೆಗಳು ಮತ್ತು ವಿಫಲ-ರನ್ ಡಯಾಗ್ನೋಸ್ಟಿಕ್ಸ್ ಅನ್ನು ಸರಿಪಡಿಸುತ್ತದೆ. |

ಏಜೆಂಟ್ ಸಕ್ರಿಯಗೊಳಿಸುವಿಕೆಯ ಸಮಯ ಮೀರಿಕೆಯು **ಇಲ್ಲ** ನಿಯೋಜನೆ ವಿಫಲವಾಗಿದೆ ಎಂಬುದನ್ನು ಸಾಬೀತುಪಡಿಸುವುದಿಲ್ಲ: ಮರುಪ್ರಯತ್ನಿಸುವ ಮೊದಲು ಪ್ರಯತ್ನಿಸಿದ ಆವೃತ್ತಿ ಮತ್ತು ಅದರ ಸ್ಥಿತಿಯನ್ನು ಪರಿಶೀಲಿಸಿ. ಒದಗಿಸುವಿಕೆ ಯಶಸ್ವಿಯಾದರೂ ಡೆವಲಪರ್ RBAC ಎಚ್ಚರಿಕೆಗಳು ಉಳಿಯಬಹುದು; ಆ ಡೆವಲಪರ್ ಆಗಿ ಕರೆ ಮಾಡುವ ಮೊದಲು ಕೊರತೆಯಿರುವ ಪ್ರವೇಶವನ್ನು ಸರಿಪಡಿಸಿ.

ಮೇಲಿನ ಬೀಟಾ ಸಾಲುಗಳು ಹಿಂದಿನ ಪರಿಹಾರಗಳು ಮತ್ತು ವಲಸೆಯ ಗಡಿಗಳನ್ನು ವಿವರಿಸುತ್ತವೆ; ಹೊಸ ಪ್ರಾಜೆಕ್ಟ್‌ಗಳನ್ನು ಆ ಆವೃತ್ತಿಗಳಿಗೆ ಪಿನ್ ಮಾಡಬೇಕೆಂಬ ಅವಶ್ಯಕತೆಯಲ್ಲ.

ಮೂಲಗಳು: [Foundry GA ಪ್ರಕಟಣೆ](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/), [AZD ಬಿಡುಗಡೆಗಳು](https://github.com/Azure/azure-dev/releases), [agents beta.23 ಬಿಡುಗಡೆ](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.23), [agents beta.22 ವಲಸೆ](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.22), ಮತ್ತು [evaluations beta.2 ಬಿಡುಗಡೆ](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-evaluations_1.0.0-beta.2).

**ಒಟ್ಟುಗೂಡಿಸಿದ `skills` ಮತ್ತು `connections` ವಿಸ್ತರಣೆಗಳು ಯಾವುವು?**

ಇವುಗಳನ್ನು ಕೋರ್ ಬಂಡಲ್ ಜೊತೆಗೆ ಸ್ಥಾಪಿಸಲಾಗುತ್ತದೆ, ಆದರೆ ವಿಭಿನ್ನ ಉದ್ದೇಶಗಳಿಗೆ ಸೇವೆ ಸಲ್ಲಿಸುತ್ತವೆ:

- **`azure.ai.skills`** — ಒಂದು **ಕೌಶಲ್ಯ** ಏಜೆಂಟ್‌ಗಳಿಗಾಗಿ ಮರುಬಳಕೆ ಮಾಡಬಹುದಾದ ವರ್ತನಾ ಮಾರ್ಗಸೂಚಿಗಳನ್ನು ಪ್ಯಾಕೇಜ್ ಮಾಡುತ್ತದೆ. ಪರಿಶೀಲಿಸಿದ ಸೂಚನೆಗಳನ್ನು ನಕಲಿಸುವ ಬದಲು ಏಜೆಂಟ್‌ಗಳ ನಡುವೆ ಹಂಚಿಕೊಳ್ಳಿ. ಕೌಶಲ್ಯವು ಸ್ವತಃ ಸಾಧನವನ್ನು ಕಾರ್ಯಗತಗೊಳಿಸುವುದಿಲ್ಲ ಅಥವಾ ಡೇಟಾಗೆ ಪ್ರವೇಶ ನೀಡುವುದಿಲ್ಲ; ಸಾಧನ ಕಾರ್ಯಗತಗೊಳಿಸಲು toolboxes ಮತ್ತು ಅಪ್ಲಿಕೇಶನ್ ಕೋಡ್ ಬಳಸಿ.
- **`azure.ai.connections`** — ಒಂದು **ಸಂಪರ್ಕ** ನಿಮ್ಮ Foundry ಪ್ರಾಜೆಕ್ಟ್‌ನಿಂದ ನಿಮ್ಮ ಏಜೆಂಟ್‌ಗಳಿಗೆ ಅಗತ್ಯವಿರುವ ಬಾಹ್ಯ ಸಂಪನ್ಮೂಲದವರೆಗಿನ ನಿರ್ವಹಿತ ಕೊಂಡಿಯಾಗಿದೆ—ಡೇಟಾ ಮೂಲ (ಉದಾಹರಣೆಗೆ Azure AI Search), ಸಾಧನ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಅಥವಾ ಇನ್ನೊಂದು ಸೇವೆ. ಸಂಪರ್ಕಗಳು ಕೇಂದ್ರೀಕರಿಸುವುದು *ಎಲ್ಲಿ* ಮತ್ತು *ಹೇಗೆ* ಏಜೆಂಟ್‌ಗಳು ಡೇಟಾವನ್ನು ಪ್ರವೇಶಿಸುತ್ತವೆ ಎಂಬುದನ್ನು; ಹೀಗಾಗಿ ರುಜುವಾತುಗಳು ಮತ್ತು ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗಳು ಕೋಡ್‌ನಾದ್ಯಂತ ಚದುರದೆ, ಆಡಳಿತದ ಒಂದೇ ಸ್ಥಳದಲ್ಲಿರುತ್ತವೆ.

ನಿಮ್ಮ ಮೊದಲ ಏಜೆಂಟ್ ಅನ್ನು ನಿಯೋಜಿಸಲು ಬಂಡಲ್‌ನ ಪ್ರತಿಯೊಂದು ಸಾಮರ್ಥ್ಯವನ್ನೂ ಸಂರಚಿಸುವ ಅಗತ್ಯವಿಲ್ಲ. ಏಜೆಂಟ್‌ಗಳು ವರ್ತನಾ ಮಾರ್ಗಸೂಚಿಗಳನ್ನು ಹಂಚಿಕೊಂಡಾಗ skills ಬಳಸಿ; ಬಾಹ್ಯ ಸಂಪನ್ಮೂಲಗಳನ್ನು ಹಂಚಿಕೊಂಡಾಗ connections ಬಳಸಿ.

### ಇದರೊಂದಿಗೆ ಏಜೆಂಟ್ ಪ್ರಾಜೆಕ್ಟ್‌ಗಳನ್ನು ಪ್ರಾರಂಭಿಸುವುದು `azd ai agent init`

ಈ `azd ai agent init` ಆದೇಶವು Microsoft Foundry ಏಜೆಂಟ್ ಪ್ರಾಜೆಕ್ಟ್‌ಗೆ ಮೂಲ ರಚನೆಯನ್ನು ಸಿದ್ಧಪಡಿಸುತ್ತದೆ. Python 3.13+ ಮತ್ತು ಇತ್ತೀಚಿನ uv ಬಳಸಿ ಚಲಾಯಿಸಬಹುದಾದ ಕೋಡ್-ನಿಯೋಜನೆ ಉದಾಹರಣೆಗಾಗಿ, [GA hosted-agent ಮಾರ್ಗದರ್ಶಿಯನ್ನು ಅನುಸರಿಸಿ](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). ಕೆಳಗಿನ ಆದೇಶಗಳು ಬದಲಿಗೆ **ನಿಮ್ಮದೇ** ಪ್ರಸ್ತುತ `azure.yaml` ಪ್ರಾಜೆಕ್ಟ್ ಟೆಂಪ್ಲೇಟ್ ಅಳವಡಿಸಿಕೊಳ್ಳುವುದನ್ನು ತೋರಿಸುತ್ತವೆ; ಹೆಸರಿಸಲಾದ ಸ್ಥಳೀಯ ಟೆಂಪ್ಲೇಟ್ ಈ ಕೋರ್ಸ್‌ನಲ್ಲಿ ಒದಗಿಸಲಾಗಿಲ್ಲ:

```bash
# Initialize a new agent project from a local project template
azd ai agent init --template ./templates/support-agent/azure.yaml

# Initialize and target a specific Foundry project
azd ai agent init --template ./templates/support-agent/azure.yaml --project-id <foundry-project-id>

# Adopt the template into a different directory
azd ai agent init --template ./templates/support-agent/azure.yaml --src ./agents/my-agent
```

**ಪ್ರಮುಖ ಫ್ಲ್ಯಾಗ್‌ಗಳು:**

| ಫ್ಲ್ಯಾಗ್ | ವಿವರಣೆ |
|------|-------------|
| `-t, --template` | ಇದಕ್ಕೆ ಮಾರ್ಗ ಅಥವಾ ಬೆಂಬಲಿತ GitHub URI `azure.yaml` ಪ್ರಾಜೆಕ್ಟ್ ದಸ್ತಾವೇಜು |
| `-p, --project-id` | ನಿಮ್ಮ azd ಪರಿಸರಕ್ಕೆ ಈಗಾಗಲೇ ಇರುವ Microsoft Foundry Project ID |
| `-s, --src` | ರಚಿಸಲಾದ ಏಜೆಂಟ್‌ಗಳ ಮೂಲ ಡೈರೆಕ್ಟರಿ, ಅಥವಾ ಪ್ರಾಜೆಕ್ಟ್ ಅಳವಡಿಸಿಕೊಳ್ಳುವಾಗ ಗುರಿ ಡೈರೆಕ್ಟರಿ |
| `--deploy-mode code` | ಸ್ಥಳೀಯ ಕಂಟೇನರ್ ನಿರ್ಮಿಸುವ ಬದಲು ರಿಮೋಟ್ Foundry ಬಿಲ್ಡ್‌ಗಾಗಿ ಮೂಲವನ್ನು ಅಪ್‌ಲೋಡ್ ಮಾಡುತ್ತದೆ |
| `--model-deployment` | ಪ್ರಾರಂಭಿಸುವಾಗ ಹೆಸರಿಸಲಾದ, ಈಗಾಗಲೇ ಇರುವ ಮಾದರಿ ನಿಯೋಜನೆಯನ್ನು ಮರುಬಳಕೆ ಮಾಡುತ್ತದೆ |
| `--kind` | ಒಂದನ್ನು ಪ್ರಾರಂಭಿಸಿ `hosted`, `prompt`, ಅಥವಾ ಪೂರ್ವವೀಕ್ಷಣೆಯಲ್ಲಿರುವ `prompt-voice` ಏಜೆಂಟ್ |
| `--harness` | ಇದಕ್ಕಾಗಿ ಐಚ್ಛಿಕ ಕಾರ್ಯಗತಗೊಳಿಸುವ ಹಾರ್ನೆಸ್ `--kind prompt`; ಇದಕ್ಕೆ ಅದರ ಪೂರ್ವವೀಕ್ಷಣೆ ಆಯ್ಕೆಯನ್ನು ಸಕ್ರಿಯಗೊಳಿಸಬೇಕು |
| `-e, --environment` | ಬಳಸಬೇಕಾದ azd ಪರಿಸರ |

`--manifest`/`-m` ಇದು ಇದರ ಅಸಮ್ಮತಿಗೊಳಿಸಲಾದ ಅಲಿಯಾಸ್ ಆಗಿದೆ `--template`/`-t`; ಫ್ಲ್ಯಾಗ್‌ನ ಹೆಸರನ್ನು ಬದಲಾಯಿಸುವುದರಿಂದ ಹಳೆಯ ಮ್ಯಾನಿಫೆಸ್ಟ್ ಪ್ರಸ್ತುತ ಪ್ರಾಜೆಕ್ಟ್ ದಸ್ತಾವೇಜಿಗೆ ಪರಿವರ್ತನೆಯಾಗುವುದಿಲ್ಲ. `--host containerapp` ಪ್ರಸ್ತುತ agent-init ಫ್ಲ್ಯಾಗ್ ಅಲ್ಲ. ಸಾಮಾನ್ಯ Container Apps ಅಪ್ಲಿಕೇಶನ್‌ಗಾಗಿ, ಇದನ್ನು ಬಳಸಿ `azd init --template` ಮತ್ತು template ನಲ್ಲಿ ಇದನ್ನು ಘೋಷಿಸಿ `host: containerapp`.

ನಿಖರವಾಗಿ ಒಂದೇ ಇರುವ ಅಸ್ತಿತ್ವದಲ್ಲಿರುವ ಪ್ರಾಜೆಕ್ಟ್‌ಗಾಗಿ `azure.ai.project` ಸೇವೆ, `azd ai agent add support-agent --file ./agents/support-agent.yaml` ಒದಗಿಸುವಿಕೆ ಅಥವಾ ನಿಯೋಜನೆ ಇಲ್ಲದೆ ನೇರ ಏಜೆಂಟ್ ವ್ಯಾಖ್ಯಾನವನ್ನು ಸೇರಿಸುತ್ತದೆ ಅಥವಾ ನವೀಕರಿಸುತ್ತದೆ. ರನ್‌ಟೈಮ್ ಆದೇಶಗಳು ಹಳೆಯ ಪರೋಕ್ಷ `agent.yaml`/AgentManifest ಮತ್ತು ನೆಸ್ಟೆಡ್ ಸೇವೆಯ `config:` ವ್ಯಾಖ್ಯಾನಗಳನ್ನು ತಿರಸ್ಕರಿಸುತ್ತವೆ; ಅವುಗಳನ್ನು ಪ್ರಸ್ತುತ `azure.ai.agent` ಸೇವೆಗೆ ವಲಸೆ ಮಾಡಿ. init ಒಂದು `cd` ಮುಂದಿನ ಹಂತವನ್ನು ತೋರಿಸಿದರೆ, ಅದನ್ನು ಚಲಾಯಿಸಿ; `azd up`: init ನಿಮ್ಮ ಶೆಲ್‌ನ ಡೈರೆಕ್ಟರಿಯನ್ನು ಬದಲಾಯಿಸುವುದಿಲ್ಲ.

**ಉತ್ಪಾದನಾ ಸಲಹೆ**: ಬಳಸಿ `--project-id` ಅಸ್ತಿತ್ವದಲ್ಲಿರುವ Foundry ಪ್ರಾಜೆಕ್ಟ್‌ಗೆ ನೇರವಾಗಿ ಸಂಪರ್ಕಿಸಲು; ಆರಂಭದಿಂದಲೇ ನಿಮ್ಮ ಏಜೆಂಟ್ ಕೋಡ್ ಮತ್ತು ಕ್ಲೌಡ್ ಸಂಪನ್ಮೂಲಗಳನ್ನು ಜೋಡಿತವಾಗಿರಿಸಬಹುದು.

#### ಐಚ್ಛಿಕ ಪೂರ್ವವೀಕ್ಷಣೆ ವೈಶಿಷ್ಟ್ಯಗಳು

Managed harness, voice ಮತ್ತು ದೀರ್ಘಾವಧಿಯ invocation ವೈಶಿಷ್ಟ್ಯಗಳು ಡೀಫಾಲ್ಟ್ ಆಗಿ ಪ್ರತ್ಯೇಕವಾಗಿ ನಿಷ್ಕ್ರಿಯವಾಗಿವೆ. ನಿಮಗೆ ಬೇಕಾದ ವೈಶಿಷ್ಟ್ಯಕ್ಕಷ್ಟೇ, ಇದರಲ್ಲಿರುವ ಸ್ವಿಚ್ ಅನ್ನು ಹೊಂದಿಸಿ **ಶೆಲ್/CI ಪ್ರಕ್ರಿಯೆಯ ಪರಿಸರದಲ್ಲಿ**, ಇದರೊಂದಿಗೆ ಅಲ್ಲ `azd env set`:

| ವೈಶಿಷ್ಟ್ಯ | ಪ್ರಕ್ರಿಯೆಯ ಪರಿಸರ ಚರ |
|---------|------------------------------|
| Managed harness (`init --kind prompt --harness ...`) | `AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` |
| Voice (`init --kind prompt-voice`) | `AZD_ALPHA_ENABLE_AGENTS_VOICE=true` |
| ದೀರ್ಘಾವಧಿಯ invocation | `AZD_ALPHA_ENABLE_AGENTS_LONG_RUNNING=true` |

ಉದಾಹರಣೆಗೆ, ಬಳಸಿ `export AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` Bash ನಲ್ಲಿ ಅಥವಾ `$env:AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS = "true"` ಸಂಬಂಧಿತ ಆದೇಶವನ್ನು ಚಲಾಯಿಸುವ ಮೊದಲು PowerShell ನಲ್ಲಿ. ಒಂದು ಸ್ವಿಚ್ ಇತರ ಸ್ವಿಚ್‌ಗಳನ್ನು ಸಕ್ರಿಯಗೊಳಿಸುವುದಿಲ್ಲ. ಎಲ್ಲಾ ಪೂರ್ವವೀಕ್ಷಣೆ ಸ್ವಿಚ್‌ಗಳು ಮತ್ತು ಮಿತಿಗಳಿಗಾಗಿ ನೋಡಿ [ಬಿಡುಗಡೆಯಾದ agents README](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/README.md) .

### ಏಜೆಂಟ್ ಜೀವನಚಕ್ರವನ್ನು ನಿರ್ವಹಿಸುವುದು

ಬಂಡಲ್‌ನ `azure.ai.agents` ವಿಸ್ತರಣೆಯು ಸ್ಥಳೀಯ ಪರೀಕ್ಷೆ ಮತ್ತು ನಿಯೋಜಿತ ಏಜೆಂಟ್ ಕಾರ್ಯಾಚರಣೆಗಳನ್ನು ಬೆಂಬಲಿಸುತ್ತದೆ. ಗುಣಮಟ್ಟವನ್ನು ಅಳೆಯಲು ಇದನ್ನು `azure.ai.evaluations` ಪ್ರತ್ಯೇಕವಾಗಿ ಸ್ಥಾಪಿಸಿ:

```bash
# Start the local agent and Agent Inspector (leave running)
azd ai agent run

# From a second terminal in the project directory
azd ai agent invoke --local "Explain how this agent is deployed."

# Invoke a deployed agent and view server response timing
# (total latency and time to first byte)
azd ai agent invoke

# Show the live endpoint configuration before changing it
azd ai agent endpoint show

# Download the deployed source of a code-based hosted agent
# (with SHA-256 verification)
azd ai agent code download

# Delete a hosted agent and all of its versions
# (--force terminates active sessions)
azd ai agent delete --force
```

**ಜೀವನಚಕ್ರದ ಒಂದು ನೋಟ:**

| ಹಂತ | ಆದೇಶ | ಉತ್ಪಾದನಾ ಬಳಕೆ |
|-------|---------|----------------|
| ಸ್ಥಳೀಯ ಪರೀಕ್ಷೆ | `azd ai agent run`, ನಂತರ `azd ai agent invoke --local "Test prompt"` | ನಿಯೋಜಿಸುವ ಮೊದಲು ವಿನಂತಿಗಳು ಮತ್ತು ಪ್ರತಿಕ್ರಿಯೆಗಳನ್ನು ಪರಿಶೀಲಿಸಿ; Azure ಮಾದರಿ ಕರೆಗಳಿಗೆ ಇನ್ನೂ ಶುಲ್ಕ ವಿಧಿಸಲಾಗುತ್ತದೆ |
| ನಿಯೋಜಿಸಿ | `azd deploy` | ಕೋಡ್ ಮೋಡ್‌ನಲ್ಲಿ, ಅಪ್‌ಲೋಡ್ ಮಾಡಿದ ಮೂಲವನ್ನು Foundryಯಲ್ಲಿ ರಿಮೋಟ್ ಆಗಿ ನಿರ್ಮಿಸಿ |
| ಪರೀಕ್ಷಿಸಿ | `azd ai agent invoke` | ಬಿಡುಗಡೆಗೂ ಮೊದಲು ಪ್ರತಿಕ್ರಿಯೆಗಳನ್ನು ಮಾನ್ಯೀಕರಿಸಿ ಮತ್ತು ಲೇಟೆನ್ಸಿ ಅಳೆಯಿರಿ |
| ರೋಗನಿರ್ಣಯ ಮಾಡಿ | `azd ai agent doctor`, `azd ai agent monitor --follow` | ಸೆಟಪ್ ಪರಿಶೀಲಿಸಿ/ಅನುಮತಿಗಳು ಮತ್ತು ಏಜೆಂಟ್ ಲಾಗ್‌ಗಳನ್ನು ಸ್ಟ್ರೀಮ್ ಮಾಡಿ |
| ಪರಿಶೀಲಿಸಿ | `azd ai agent endpoint show` | ಎಂಡ್‌ಪಾಯಿಂಟ್ ದೃಢೀಕರಣವನ್ನು ಪರಿಶೀಲಿಸಿ/ಸಂರಚನೆ; ಬ್ರೇಕಿಂಗ್ ಬದಲಾವಣೆಗಳನ್ನು ಮೊದಲೇ ಪತ್ತೆಹಚ್ಚಿ |
| ಅಳೆಯಿರಿ | `azd ai eval init`, `generate`, `run start` | ಪುನರಾವರ್ತಿಸಬಹುದಾದ ಮೌಲ್ಯಮಾಪನಗಳನ್ನು ವ್ಯಾಖ್ಯಾನಿಸಿ, ನಿಯೋಜಿಸಿ ಮತ್ತು ಕಾರ್ಯಗತಗೊಳಿಸಿ |
| ಸುಧಾರಿಸಿ | `azd ai agent optimize --eval <evaluation-name> --optimize-model <optimizer-deployment>` | ಏಜೆಂಟ್ ಅನ್ನು ಆಪ್ಟಿಮೈಸ್ ಮಾಡಲು ಹೊಂದಾಣಿಕೆಯ ಮೌಲ್ಯಮಾಪನವನ್ನು ಮರುಬಳಕೆ ಮಾಡಿ |
| ಮರುಪಡೆಯಿರಿ | `azd ai agent code download` | ಆಡಿಟ್‌ಗಾಗಿ ನಿಖರವಾಗಿ ನಿಯೋಜಿಸಿದ ಮೂಲವನ್ನು ಹಿಂಪಡೆಯಿರಿ/ಹಿಂದಿನ ಸ್ಥಿತಿಗೆ ಮರಳಿಸಿ |
| ನಿವೃತ್ತಿಗೊಳಿಸಿ | `azd ai agent delete --force` | ಏಜೆಂಟ್ ಮತ್ತು ಅದರ ಆವೃತ್ತಿಗಳನ್ನು ಸ್ವಚ್ಛವಾಗಿ ತೆಗೆದುಹಾಕಿ |

> ಚಲಾಯಿಸಿ `azd ai agent --help` ನಿಮ್ಮ ಸ್ಥಾಪಿತ ಆವೃತ್ತಿಯಲ್ಲಿನ ಆದೇಶಗಳನ್ನು ಪರಿಶೀಲಿಸಲು. ಬಂಡಲ್ GA ಆಗಿದೆ; ಪ್ರತ್ಯೇಕವಾಗಿ ನಿಯಂತ್ರಿಸಲಾದ ಪೂರ್ವವೀಕ್ಷಣೆ ವೈಶಿಷ್ಟ್ಯಗಳನ್ನು ಇನ್ನೂ ಆಯ್ಕೆಯಿಂದ ಸಕ್ರಿಯಗೊಳಿಸಬೇಕು. ಸ್ವಚ್ಛಗೊಳಿಸುವ ಮೊದಲು, ಏಜೆಂಟ್ ಅಳಿಸುವಿಕೆ ಮತ್ತು ಪ್ರಾಜೆಕ್ಟ್ ಅಳಿಸುವಿಕೆಯನ್ನು ಪ್ರತ್ಯೇಕವಾಗಿ ಪರಿಗಣಿಸಿ: `azd down` ಹೊಸದಾಗಿ ರಚಿಸಿದ ಪ್ರಾಜೆಕ್ಟ್‌ನ ಸಂಪನ್ಮೂಲ ಗುಂಪನ್ನು ಅಳಿಸುತ್ತದೆ; ಆದರೆ ಮರುಬಳಸಿದ ಪ್ರಾಜೆಕ್ಟ್‌ನ ಸಂಪನ್ಮೂಲಗಳನ್ನು ಹಾಗೆಯೇ ಬಿಡುತ್ತದೆ. ಅನುಸರಿಸಿ [ಸ್ವಚ್ಛಗೊಳಿಸುವ ಮಾರ್ಗದರ್ಶನ](../chapter-02-ai-development/microsoft-foundry-integration.md#7-clean-up-deliberately).

`endpoint show` hosted, prompt ಮತ್ತು voice ಏಜೆಂಟ್‌ಗಳನ್ನು ಬೆಂಬಲಿಸುತ್ತದೆ; ಆದರೆ ಎಂಡ್‌ಪಾಯಿಂಟ್ ನವೀಕರಣಗಳು hosted ಏಜೆಂಟ್‌ಗಳಿಗೆ ಮಾತ್ರ. workflow ಏಜೆಂಟ್‌ಗಳಿಗೆ ಬೆಂಬಲವಿಲ್ಲ. ಕೋಡ್ ಡೌನ್‌ಲೋಡ್ ಮತ್ತು ಮೇಲಿನ hosted-agent ನಿವೃತ್ತಿ ಉದಾಹರಣೆ ಪ್ರತಿಯೊಂದು ಏಜೆಂಟ್ ಪ್ರಕಾರಕ್ಕೂ ಅನ್ವಯಿಸುವ ಸಾಮಾನ್ಯ ಕಾರ್ಯಾಚರಣೆಗಳಲ್ಲ.

#### ಮೌಲ್ಯಮಾಪನ ವಲಸೆ ಮತ್ತು ಗುಣಮಟ್ಟ ಪರಿಶೀಲನೆಗಳು

agents **1.0.0-beta.22 (2026-10-23)**, ಹಳೆಯ `azd ai agent eval` ಆದೇಶಗಳು ಹಿಂದಿನ ಮೌಲ್ಯಮಾಪನ ಕೆಲಸದ ಹರಿವಿನ ಬದಲಾಗಿ ವಲಸೆ ಮಾರ್ಗದರ್ಶನವನ್ನು ಒದಗಿಸುತ್ತವೆ. ಹಳೆಯ `eval generate --dataset ...` ಉದಾಹರಣೆಗಳನ್ನು ನಕಲಿಸಬೇಡಿ: ಮೌಲ್ಯಮಾಪನ ಈಗ ಇದರ ಅಡಿಯಲ್ಲಿ ಇದೆ **`azd ai eval`**.

ಪ್ರಾರಂಭಿಸಿದ ಏಜೆಂಟ್ ಪ್ರಾಜೆಕ್ಟ್‌ನಲ್ಲಿ, ಇದರೊಂದಿಗೆ ದೃಢೀಕರಿಸಿ `azd auth login`ಆಯ್ಕೆಮಾಡಿದ ಪರಿಸರವನ್ನು ದೃಢಪಡಿಸಿ/Foundry ಪ್ರಾಜೆಕ್ಟ್, ಮತ್ತು ಸ್ಥಾಪಿಸಿ `azure.ai.evaluations`. ಮಾದರಿ ಆಧಾರಿತ ಸ್ಕೋರಿಂಗ್‌ಗೆ judge ಮಾದರಿಯ ನಿಯೋಜನೆ ಅಗತ್ಯವಿದೆ; ರಚನೆ ಮತ್ತು ಸಂಭಾಷಣೆ ಸಿಮ್ಯುಲೇಶನ್‌ಗಳಿಗೆ ಪ್ರತ್ಯೇಕ ಮಾದರಿ ಆಯ್ಕೆಗಳು ಬೇಕಾಗಬಹುದು ಮತ್ತು ಹೆಚ್ಚುವರಿ ಶುಲ್ಕಗಳು ವಿಧಿಸಬಹುದು.

```bash
# Generate a draft rubric and dataset from the deployed agent
azd ai eval generate

# After reviewing the assets, configure a named evaluation
azd ai eval init --name quality

# Review generated files, then register datasets, evaluators, and eval groups
azd up

# Start an evaluation and wait for its results
azd ai eval run start --eval quality --wait

# Inspect runs and available test-case output
azd ai eval run list
azd ai eval run show <run-id>
azd ai eval run output list <run-id>
```

GA ಪ್ರಕಟಣೆಯ ಉದಾಹರಣೆಗೆ, ಆಯ್ಕೆಮಾಡಿ **ಡೇಟಾಸೆಟ್ ಮತ್ತು ಮೌಲ್ಯಮಾಪಕ** ಮತ್ತು **ತಿರುವು** ರಚನೆಯ ಸಮಯದಲ್ಲಿ, ನಂತರ ಆ ಪರಿಶೀಲಿಸಿದ ಸ್ವತ್ತುಗಳು ಮತ್ತು judge ಮಾದರಿಯನ್ನು ಪ್ರಾರಂಭಿಸುವಾಗ ಆಯ್ಕೆಮಾಡಿ. ರಚಿಸಿದ ಸ್ವತ್ತುಗಳು ಈಗಾಗಲೇ ನೋಂದಾಯಿತವಾಗಿವೆ ಎಂದು ಊಹಿಸದೆ, ಮುದ್ರಿತ ಮುಂದಿನ ಹಂತಗಳನ್ನು ಅನುಸರಿಸಿ. ಹೊಸ ಡೇಟಾವನ್ನು ರಚಿಸದೆ, ಈಗಾಗಲೇ ಪರಿಶೀಲಿಸಿದ ಡೇಟಾಸೆಟ್‌ನ್ನೂ ಪ್ರಾರಂಭಿಸಬಹುದು/ರೂಬ್ರಿಕ್. ಮೌಲ್ಯಮಾಪನ ಸಂರಚನೆ ಸಾಮಾನ್ಯವಾಗಿ ಇಲ್ಲಿ ಇರುತ್ತದೆ `evals/azure.eval.yaml`, ಇದನ್ನು ಉಲ್ಲೇಖಿಸುವುದು `azure.ai.eval` ನಲ್ಲಿನ ಸೇವೆ `azure.yaml`. ಕೀಗಳು **camelCase** (`evaluationLevel`, `maxSamples`, `initializationParameters`, `dataMapping`); ಹಳೆಯ snake_case ಸಂರಚನಾ ಕೀಗಳನ್ನು ತಿರಸ್ಕರಿಸಲಾಗುತ್ತದೆ. ಉಲ್ಲೇಖಿತ ಸಂರಚನೆಯೊಳಗಿನ ಮಾರ್ಗಗಳು ರೆಪೊಸಿಟರಿ ರೂಟ್‌ಗೆ ಸಂಬಂಧಿಸಿದಂತೆ ಅಲ್ಲ, ಆ ಫೈಲ್‌ಗೆ ಸಂಬಂಧಿಸಿದಂತೆ ನಿರ್ಧರಿಸಲ್ಪಡುತ್ತವೆ.

ಸಂಭಾಷಣೆ ಮೌಲ್ಯಮಾಪನಗಳಿಗಾಗಿ, ಆಯ್ಕೆಮಾಡಿ **ಸ್ಥಿರ** ಏಜೆಂಟ್ ಅನ್ನು ಕರೆಯದೆ ಪೂರ್ಣಗೊಂಡ ಪ್ರತಿಲಿಪಿಗಳಿಗೆ ಅಂಕ ನೀಡಲು, ಅಥವಾ **ಸಿಮ್ಯುಲೇಶನ್** ಸನ್ನಿವೇಶ ಬೀಜಗಳಿಂದ ಸಂಭಾಷಣೆಗಳನ್ನು ರಚಿಸಲು. ಸಿಮ್ಯುಲೇಶನ್‌ಗೆ ಏಜೆಂಟ್ ಗುರಿ, ಸಿಮ್ಯುಲೇಟರ್ ಮಾದರಿ ಮತ್ತು ಪ್ರತ್ಯೇಕ judge-ಮಾದರಿ ಆಯ್ಕೆ ಅಗತ್ಯ. ಮೇಲ್ವಿಚಾರಣೆಯಿಲ್ಲದ ಆಜ್ಞೆಗಳಿಗಾಗಿ, ಇವುಗಳಲ್ಲಿ ಪಟ್ಟಿ ಮಾಡಲಾದ ಇನ್‌ಪುಟ್‌ಗಳನ್ನು ಒದಗಿಸಿ `azd ai eval init --help` ಮತ್ತು `azd ai eval generate --help`; ರಚನಾ ಮಾದರಿಯೇ judge ಅಥವಾ ಸಿಮ್ಯುಲೇಟರ್ ಮಾದರಿಯೂ ಆಗಿದೆ ಎಂದು ಊಹಿಸಬೇಡಿ.

CI ಗಾಗಿ, ಸ್ಪಷ್ಟ ಗುಣಮಟ್ಟದ ನೀತಿಯನ್ನು ಸಂರಚಿಸಲು ಬಳಸಿ `azd ai eval run start --help` (`--fail-on`) ಮತ್ತು ಶೂನ್ಯವಲ್ಲದ ಹೋಸ್ಟ್ ನಿರ್ಗಮನ ಸ್ಥಿತಿಯನ್ನು ವೈಫಲ್ಯವೆಂದು ಪರಿಗಣಿಸಿ. ರನ್ ಪೂರ್ಣಗೊಂಡಿದೆ ಎಂದ ಮಾತ್ರಕ್ಕೆ ಅದು ಗುಣಮಟ್ಟದಲ್ಲಿ ಉತ್ತೀರ್ಣವಾಗಿದೆ ಎಂದಲ್ಲ. ವಿಫಲವಾದವುಗಳನ್ನು ಪರಿಶೀಲಿಸಿ/ದೋಷಗೊಂಡ ಸಾಲುಗಳು ಮತ್ತು ಡಯಾಗ್ನೋಸ್ಟಿಕ್‌ಗಳು; ಕಾಣೆಯಾದ ಅಥವಾ ಹೊಂದಿಕೆಯಾಗದ ಫಲಿತಾಂಶಗಳ ಎಣಿಕೆ ಯಶಸ್ಸಿನ ಪುರಾವೆಯಲ್ಲ. ನೋಂದಾಯಿತ ಡೇಟಾಸೆಟ್‌ಗಳು ತಮ್ಮ ಸೇವಾ ಗುರುತನ್ನು ಉಳಿಸಿಕೊಳ್ಳುತ್ತವೆ/ಆವೃತ್ತಿ; `--max-samples` ನೋಂದಾಯಿತ ಡೇಟಾಸೆಟ್‌ನ ಉಪಸಮೂಹವನ್ನು ಆಯ್ಕೆಮಾಡಲು ಸಾಧ್ಯವಿಲ್ಲ. ಉದ್ದೇಶಪೂರ್ವಕವಾಗಿ ಚಿಕ್ಕ ಡೇಟಾಸೆಟ್ ಪ್ರಕಟಿಸಿ, ಅಥವಾ ಬೆಂಬಲಿತ ಸ್ಥಳೀಯ-ಫೈಲ್ ಮೂಲವನ್ನು ಬಳಸಿ.

```bash
# Example CI policy: at least 90% of all test cases must pass
azd ai eval run start --eval quality --wait --no-prompt --fail-on "pass-rate=0.9"
```

ಉತ್ತೀರ್ಣ-ದರದ ಗೇಟ್‌ನಲ್ಲಿ, ಒಟ್ಟು ಪರೀಕ್ಷಾ ಪ್ರಕರಣಗಳಲ್ಲಿ ಉತ್ತೀರ್ಣವಾದವುಗಳ ಸಂಖ್ಯೆಯನ್ನು ಬಳಸಲಾಗುತ್ತದೆ; ವಿಫಲ, ದೋಷಗೊಂಡ, ಬಿಟ್ಟುಹೋದ ಮತ್ತು ಇತರ ರೀತಿಯಲ್ಲಿ ಉತ್ತೀರ್ಣವಾಗದ ಸಾಲುಗಳು ಅದಕ್ಕೆ ವಿರುದ್ಧವಾಗಿ ಎಣಿಸಲ್ಪಡುತ್ತವೆ. ತೀರ್ಪು ಲಭ್ಯವಾಗುವ ಮೊದಲು ಹಿಂದಿರುಗಿಸುವ `--no-wait`ಜೊತೆಗೆ ಗೇಟ್ ಅನ್ನು ಸಂಯೋಜಿಸಬೇಡಿ.

#### ಆಪ್ಟಿಮೈಸೇಶನ್ ಸಂರಚನೆ ಸ್ಥಳಾಂತರ

ಆಪ್ಟಿಮೈಸೇಶನ್ ಈಗ GA v1 API ಅನ್ನು ಬಳಸುತ್ತದೆ. ಹೊಂದಾಣಿಕೆಯಾಗುವ **ತಿರುವು-ಮಟ್ಟದ, ಡೇಟಾಸೆಟ್ ಆಧಾರಿತ** ಮೌಲ್ಯಮಾಪನವನ್ನು ಹೊಸ ಕಾರ್ಯಪ್ರವಾಹದಲ್ಲಿ ಮರುಬಳಕೆ ಮಾಡಲು:

```bash
# Replace placeholders with the evaluation name and optimizer model deployment
azd ai agent optimize --eval-config ./evals/azure.eval.yaml --eval <evaluation-name> --optimize-model <optimizer-deployment>
```

`--eval` ಮೌಲ್ಯಮಾಪನವನ್ನು ಆಯ್ಕೆಮಾಡುತ್ತದೆ; `--eval-config` ಅದರ ಸಂರಚನಾ ಫೈಲ್ ಅನ್ನು ಆಯ್ಕೆಮಾಡುತ್ತದೆ (ಫೈಲ್ ಆಧಾರಿತ ವ್ಯಾಖ್ಯಾನಗಳನ್ನೂ ಒಳಗೊಂಡಂತೆ). `--config` ಬದಲಿಗೆ ಒಂದು **ಸ್ವತಂತ್ರ ಆಪ್ಟಿಮೈಸೇಶನ್ API ವಿನಂತಿಯನ್ನು ತೆಗೆದುಕೊಳ್ಳುತ್ತದೆ** YAML ಅಥವಾ JSON ನಲ್ಲಿ. ಹಳೆಯ ಏಜೆಂಟ್ ಅನ್ನು ಒದಗಿಸಬೇಡಿ `eval.yaml` ಅಥವಾ ಹೊಸದನ್ನು `azure.eval.yaml` ಗೆ `--config`, ಮತ್ತು ಸಂಯೋಜಿಸಬೇಡಿ `--config` ಇದರೊಂದಿಗೆ `--eval`/`--eval-config`. ಸಂಭಾಷಣೆ, ಟ್ರೇಸ್ ಆಧಾರಿತ ಅಥವಾ ಸಿಮ್ಯುಲೇಶನ್ ಮೌಲ್ಯಮಾಪನಗಳು ಡೇಟಾಸೆಟ್ ಆಧಾರಿತ ಆಪ್ಟಿಮೈಸೇಶನ್ ಶಾರ್ಟ್‌ಕಟ್‌ಗೆ ಪರಸ್ಪರ ಬದಲಾಯಿಸಬಹುದಾದವುಗಳಲ್ಲ; ಆ ಸನ್ನಿವೇಶಗಳಿಗಾಗಿ ಬೆಂಬಲಿತ ಆಪ್ಟಿಮೈಸೇಶನ್ ವಿನಂತಿ ಸ್ವರೂಪವನ್ನು ಬಳಸಿ. ಅಭ್ಯರ್ಥಿಗಳನ್ನು ಅನ್ವಯಿಸುವ ಅಥವಾ ನಿಯೋಜಿಸುವ ಮೊದಲು ಪರಿಶೀಲಿಸಿ.

ನಿಖರ ಆಯ್ಕೆಗಳಿಗಾಗಿ, ಪರಿಶೀಲಿಸಿದ ಬಿಡುಗಡೆಯ [ಮೌಲ್ಯಮಾಪನಗಳ ಉಲ್ಲೇಖವನ್ನು](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-evaluations_1.0.0-beta.2/cli/azd/extensions/azure.ai.evaluations/README.md) ಮತ್ತು [ಪರಿಶೀಲಿಸಿದ ಬಿಡುಗಡೆಯ ಆಪ್ಟಿಮೈಸೇಶನ್ ಆಜ್ಞೆಯ ಮೂಲವನ್ನು](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/internal/cmd/optimize.go) ನೋಡಿ.

#### ಓದಲು-ಮಾತ್ರ ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್ ನಿಯೋಜನೆ ಪೂರ್ವವೀಕ್ಷಣೆ

ಏಕೀಕೃತ `azure.ai.agent` ಸೇವೆಯನ್ನು ಹೊಂದಿರುವ, ಈಗಾಗಲೇ Foundryಗೆ ಜೋಡಿಸಲಾದ ಪರಿಸರಕ್ಕಾಗಿ `kind: hosted`ನಿಯೋಜಿಸುವ ಮೊದಲು ಬೆಂಬಲಿತ ಸಂರಚನೆಯನ್ನು ಹೋಲಿಸಿ:

```bash
azd deploy <service-name> --preview --no-prompt
```

ಈ ಪೂರ್ವವೀಕ್ಷಣೆ ಏಜೆಂಟ್ ಅನ್ನು ನಿಯೋಜಿಸುವುದಿಲ್ಲ. ಇದು ಸಂಪೂರ್ಣ ಮೂಲಸೌಕರ್ಯ/ಭದ್ರತಾ ವ್ಯತ್ಯಾಸವಲ್ಲ: ಪ್ರಾಂಪ್ಟ್/ಧ್ವನಿ/ವರ್ಕ್‌ಫ್ಲೋ ಏಜೆಂಟ್‌ಗಳು, ಹಳೆಯ ಸಂರಚನಾ ವಿನ್ಯಾಸಗಳು ಮತ್ತು ಕೆಲವು ಹೋಸ್ಟ್ ಮಾಡಿದ ಸೆಟ್ಟಿಂಗ್‌ಗಳು ಇದರ ವ್ಯಾಪ್ತಿಯ ಹೊರಗಿವೆ. ಒಂದು `unknown` ಫಲಿತಾಂಶವು ನಿಯೋಜನೆಗೆ ಅನುಮೋದನೆಯಲ್ಲ. ಸ್ವತಂತ್ರ `azd ai agent deploy` ಅಥವಾ ಏಜೆಂಟ್ `--dry-run` ಆಜ್ಞೆ ಇಲ್ಲ; ಮುಖ್ಯ ನಿಯೋಜನೆ ಕಾರ್ಯಪ್ರವಾಹವನ್ನು ಬಳಸಿ.

### ಮಾದರಿ ಸಂದರ್ಭ ಪ್ರೋಟೋಕಾಲ್ (MCP) ಇದರೊಂದಿಗೆ `azd mcp`

AZD ಅಂತರ್ನಿರ್ಮಿತ MCP ಸರ್ವರ್ ಬೆಂಬಲವನ್ನು ಒಳಗೊಂಡಿದೆ (ಆಲ್ಫಾ)ಇದರಿಂದ AI ಏಜೆಂಟ್‌ಗಳು ಮತ್ತು ಪರಿಕರಗಳು ಪ್ರಮಾಣೀಕೃತ ಪ್ರೋಟೋಕಾಲ್ ಮೂಲಕ ನಿಮ್ಮ Azure ಸಂಪನ್ಮೂಲಗಳೊಂದಿಗೆ ಸಂವಹನ ನಡೆಸಬಹುದು:

```bash
# Start the MCP server for your project
azd mcp start

# Review current Copilot consent rules for tool execution
azd copilot consent list
```

MCP ಸರ್ವರ್ ನಿಮ್ಮ azd ಪ್ರಾಜೆಕ್ಟ್‌ನ ಸಂದರ್ಭ—ಪರಿಸರಗಳು, ಸೇವೆಗಳು ಮತ್ತು Azure ಸಂಪನ್ಮೂಲಗಳನ್ನು—AI ಆಧಾರಿತ ಅಭಿವೃದ್ಧಿ ಪರಿಕರಗಳಿಗೆ ಒದಗಿಸುತ್ತದೆ. ಇದರಿಂದ ಸಾಧ್ಯವಾಗುವುದು:

- **AI ನೆರವಿನ ನಿಯೋಜನೆ**: ಕೋಡಿಂಗ್ ಏಜೆಂಟ್‌ಗಳಿಗೆ ನಿಮ್ಮ ಪ್ರಾಜೆಕ್ಟ್ ಸ್ಥಿತಿಯನ್ನು ಕೇಳಲು ಮತ್ತು ನಿಯೋಜನೆಗಳನ್ನು ಪ್ರಾರಂಭಿಸಲು ಅವಕಾಶ ನೀಡಿ
- **ಸಂಪನ್ಮೂಲ ಅನ್ವೇಷಣೆ**: AI ಪರಿಕರಗಳು ನಿಮ್ಮ ಪ್ರಾಜೆಕ್ಟ್ ಬಳಸುವ Azure ಸಂಪನ್ಮೂಲಗಳನ್ನು ಪತ್ತೆಹಚ್ಚಬಹುದು
- **ಪರಿಸರ ನಿರ್ವಹಣೆ**: ಏಜೆಂಟ್‌ಗಳು dev ಮತ್ತು/staging/production ಪರಿಸರಗಳ ನಡುವೆ ಬದಲಾಯಿಸಬಹುದು

### ಇದರೊಂದಿಗೆ ಮೂಲಸೌಕರ್ಯ ರಚನೆ `azd infra generate`

ಉತ್ಪಾದನಾ AI ಕೆಲಸಭಾರಗಳಿಗಾಗಿ, ಸ್ವಯಂಚಾಲಿತ ಒದಗಿಸುವಿಕೆಯನ್ನು ಅವಲಂಬಿಸುವ ಬದಲು Infrastructure as Code ರಚಿಸಿ ಕಸ್ಟಮೈಸ್ ಮಾಡಬಹುದು:

```bash
# Generate supported infrastructure for this project type
azd infra generate
```

ಬೆಂಬಲವು ಪ್ರಾಜೆಕ್ಟ್,/ಹೋಸ್ಟ್ ಮತ್ತು ಸ್ಥಾಪಿತ ಪೂರೈಕೆದಾರರ ಮೇಲೆ ಅವಲಂಬಿತವಾಗಿದೆ; ಇದು ಯಾವುದೇ Azure ಸಂಪನ್ಮೂಲಗಳನ್ನು ಸಾಮಾನ್ಯ ರೀತಿಯಲ್ಲಿ ರಿವರ್ಸ್-ಎಂಜಿನಿಯರ್ ಮಾಡುವ ಆಜ್ಞೆಯಲ್ಲ, ಅಥವಾ Bicep ಮತ್ತು Terraform ಎರಡನ್ನೂ ರಚಿಸುವ ಭರವಸೆಯೂ ಅಲ್ಲ. ಚಲಾಯಿಸಿ `azd infra generate --help` ಮತ್ತು ರಚಿಸಿದ ಸ್ವರೂಪವನ್ನು ಪರಿಶೀಲಿಸಿ. ಬೆಂಬಲಿತವಾಗಿರುವಲ್ಲಿ, IaC ಅನ್ನು ಡಿಸ್ಕ್‌ಗೆ ಬರೆಯುವುದರಿಂದ ನಿಮಗೆ ಸಾಧ್ಯವಾಗುವುದು:
- ನಿಯೋಜಿಸುವ ಮೊದಲು ಮೂಲಸೌಕರ್ಯವನ್ನು ಪರಿಶೀಲಿಸಿ ಮತ್ತು ಆಡಿಟ್ ಮಾಡಿ
- ಕಸ್ಟಮ್ ಭದ್ರತಾ ನೀತಿಗಳನ್ನು ಸೇರಿಸಿ (ನೆಟ್‌ವರ್ಕ್ ನಿಯಮಗಳು, ಖಾಸಗಿ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗಳು)
- ಅಸ್ತಿತ್ವದಲ್ಲಿರುವ IaC ಪರಿಶೀಲನಾ ಪ್ರಕ್ರಿಯೆಗಳೊಂದಿಗೆ ಸಂಯೋಜಿಸಿ
- ಮೂಲಸೌಕರ್ಯ ಬದಲಾವಣೆಗಳನ್ನು ಅಪ್ಲಿಕೇಶನ್ ಕೋಡ್‌ನಿಂದ ಪ್ರತ್ಯೇಕವಾಗಿ ಆವೃತ್ತಿ ನಿಯಂತ್ರಣದಲ್ಲಿ ಇರಿಸಿ

### ಉತ್ಪಾದನಾ ಜೀವನಚಕ್ರ ಹೂಕ್‌ಗಳು

ಉತ್ಪಾದನಾ AI ಕೆಲಸಪ್ರವಾಹಗಳಿಗೆ ಅತ್ಯಗತ್ಯವಾದ, ನಿಯೋಜನಾ ಜೀವನಚಕ್ರದ ಪ್ರತಿಯೊಂದು ಹಂತದಲ್ಲೂ ಕಸ್ಟಮ್ ತರ್ಕವನ್ನು ಸೇರಿಸಲು AZD ಹೂಕ್‌ಗಳು ಅವಕಾಶ ನೀಡುತ್ತವೆ:

```yaml
# azure.yaml - Production hooks example
name: ai-production-app
hooks:
  preprovision:
    shell: sh
    run: scripts/validate-quotas.sh    # Check AI model quota before provisioning
  postprovision:
    shell: sh
    run: scripts/verify-networking.sh  # Verify IaC-provisioned private connectivity
  predeploy:
    shell: sh
    run: scripts/run-ai-safety-tests.sh  # Run prompt safety checks
  postdeploy:
    shell: sh
    run: scripts/smoke-test.sh           # Verify agent responses post-deploy
services:
  agent-api:
    project: ./src/agent
    host: containerapp
    hooks:
      predeploy:
        shell: sh
        run: scripts/validate-model-access.sh  # Per-service hook
```

```bash
# Run a specific hook manually during development
azd hooks run predeploy
```

**AI ಕೆಲಸಭಾರಗಳಿಗಾಗಿ ಶಿಫಾರಸು ಮಾಡಲಾದ ಉತ್ಪಾದನಾ ಹೂಕ್‌ಗಳು:**

| ಹೂಕ್ | ಬಳಕೆಯ ಸಂದರ್ಭ |
|------|----------|
| `preprovision` | AI ಮಾದರಿ ಸಾಮರ್ಥ್ಯಕ್ಕಾಗಿ ಚಂದಾದಾರಿಕೆ ಕೋಟಾಗಳನ್ನು ಮೌಲ್ಯೀಕರಿಸಿ |
| `postprovision` | ಖಾಸಗಿ ಸಂಪರ್ಕ ಮತ್ತು ಅಗತ್ಯವಿರುವ ಸಂಪನ್ಮೂಲ ಔಟ್‌ಪುಟ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸಿ |
| `predeploy` | AI ಸುರಕ್ಷತಾ ಪರೀಕ್ಷೆಗಳನ್ನು ನಡೆಸಿ, ಪ್ರಾಂಪ್ಟ್ ಟೆಂಪ್ಲೇಟ್‌ಗಳನ್ನು ಮೌಲ್ಯೀಕರಿಸಿ |
| `postdeploy` | ಏಜೆಂಟ್ ಪ್ರತಿಕ್ರಿಯೆಗಳನ್ನು ಸ್ಮೋಕ್-ಟೆಸ್ಟ್ ಮಾಡಿ, ಮಾದರಿ ಸಂಪರ್ಕವನ್ನು ಪರಿಶೀಲಿಸಿ |

### CI/CD ಪೈಪ್‌ಲೈನ್ ಸಂರಚನೆ

ಮೊದಲು ಪ್ರಾಜೆಕ್ಟ್ ಅನ್ನು ಸ್ಥಳೀಯವಾಗಿ ಮೌಲ್ಯೀಕರಿಸಿ ಮತ್ತು ಯಶಸ್ವಿಯಾಗಿ ಪೂರ್ಣಗೊಳಿಸಿ `azd up`. ನಂತರ ಸುರಕ್ಷಿತ Azure ದೃಢೀಕರಣದೊಂದಿಗೆ GitHub Actions ಅಥವಾ Azure Pipelines ಗೆ ಸಂಪರ್ಕಿಸಲು ಬಳಸಿ `azd pipeline config` :

```bash
# Configure CI/CD pipeline (interactive)
azd pipeline config

# Configure with a specific provider
azd pipeline config --provider github
```

ಈ ಆಜ್ಞೆಯು:
- ಪೈಪ್‌ಲೈನ್ ಗುರುತನ್ನು ರಚಿಸುತ್ತದೆ ಅಥವಾ ಸಂರಚಿಸುತ್ತದೆ; ರಚಿಸಲಾದ ಪಾತ್ರದ ವ್ಯಾಪ್ತಿಯನ್ನು ಪರಿಶೀಲಿಸಿ/ಕನಿಷ್ಠ ಸವಲತ್ತುಗಳಿವೆ ಎಂದು ಊಹಿಸದೆ ಅನುಮತಿಗಳನ್ನು ಪರಿಶೀಲಿಸಿ
- ಫೆಡರೇಟೆಡ್ ರುಜುವಾತುಗಳನ್ನು ಸಂರಚಿಸುತ್ತದೆ (ಸಂಗ್ರಹಿಸಿದ ರಹಸ್ಯಗಳಿಲ್ಲ)
- ನಿಮ್ಮ ಪೈಪ್‌ಲೈನ್ ವ್ಯಾಖ್ಯಾನ ಫೈಲ್ ಅನ್ನು ರಚಿಸುತ್ತದೆ ಅಥವಾ ನವೀಕರಿಸುತ್ತದೆ
- ನಿಮ್ಮ CI ಯಲ್ಲಿ ಅಗತ್ಯವಿರುವ ಪರಿಸರ ಚರಗಳನ್ನು ಹೊಂದಿಸುತ್ತದೆ/CD ವ್ಯವಸ್ಥೆ

#### ಹಂತ ಹಂತವಾಗಿ: ನಿಮ್ಮ ಮೊದಲ GitHub Actions ಪೈಪ್‌ಲೈನ್

ಕಾರ್ಯನಿರ್ವಹಿಸುವ azd ಪ್ರಾಜೆಕ್ಟ್‌ನಿಂದ ಪ್ರತಿ ಪುಷ್‌ನಲ್ಲೂ ಸ್ವಯಂಚಾಲಿತ ನಿಯೋಜನೆಗಳವರೆಗಿನ ಸಂಪೂರ್ಣ ಮಾರ್ಗದರ್ಶಿ ಇಲ್ಲಿದೆ.

**1. ನಿಮ್ಮ ಪ್ರಾಜೆಕ್ಟ್ GitHub ನಲ್ಲಿದೆ ಎಂದು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ**

```bash
git init
git add .
git commit -m "Initial azd project"
gh repo create my-ai-app --private --source=. --push
```

**2. ಪೈಪ್‌ಲೈನ್ ಸಂರಚನೆಯನ್ನು ಚಲಾಯಿಸಿ**

```bash
azd pipeline config --provider github
```

azd ಸಂವಾದಾತ್ಮಕವಾಗಿ:
- ಯಾವ Azure ಚಂದಾದಾರಿಕೆ ಮತ್ತು ಪರಿಸರವನ್ನು ಗುರಿಯಾಗಿಸಬೇಕು ಎಂದು ಕೇಳುತ್ತದೆ
- Entra **ಅಪ್ಲಿಕೇಶನ್ ನೋಂದಣಿ + ಸೇವಾ ಪ್ರಧಾನಿಯನ್ನು ರಚಿಸುತ್ತದೆ** ಪೈಪ್‌ಲೈನ್‌ಗಾಗಿ
- ಹೊಂದಿಸುತ್ತದೆ **ಫೆಡರೇಟೆಡ್ ರುಜುವಾತುಗಳನ್ನು (OIDC)**—ಹೀಗೆ ಹೊಂದಿಸುತ್ತದೆ; ಇದರಿಂದ GitHub ಅಲ್ಪಾವಧಿಯ ಟೋಕನ್‌ಗಳ ಮೂಲಕ Azure ಗೆ ದೃಢೀಕರಿಸುತ್ತದೆ ಮತ್ತು **ಯಾವುದೇ ರಹಸ್ಯಗಳನ್ನು ಸಂಗ್ರಹಿಸುವುದಿಲ್ಲ**
- ಅಗತ್ಯವಿರುವ **ಚರಗಳನ್ನು** ನಿಮ್ಮ GitHub ರೆಪೊಗೆ ತಳ್ಳುತ್ತದೆ (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`, `AZURE_ENV_NAME`, `AZURE_LOCATION`)

**3. ರಚಿಸಿದ ಕಾರ್ಯಪ್ರವಾಹವನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳಿ**

ಬೆಂಬಲಿತ ಟೆಂಪ್ಲೇಟ್‌ಗಾಗಿ, ಸಂರಚಿಸಿ/ಪರಿಶೀಲಿಸಿ `.github/workflows/azure-dev.yml`. ಕೆಳಗಿನ Foundry ಉದಾಹರಣೆಯು checkout, OIDC ಸೈನ್-ಇನ್ ಮತ್ತು ಗುರಿ ಪರಿಸರದ ಸೆಟ್ಟಿಂಗ್‌ಗಳನ್ನು ಉಳಿಸಿಕೊಂಡು, runner ನಲ್ಲಿ GA ಬಂಡಲ್ ಮತ್ತು evaluations ಅನ್ನು ಸ್ಥಾಪಿಸುತ್ತದೆ. ನಿಮ್ಮ ಅಪ್ಲಿಕೇಶನ್‌ನ ಟೂಲ್‌ಚೈನ್ ಮತ್ತು ಮೂಲಸೌಕರ್ಯ ಪೂರೈಕೆದಾರರ ಅಗತ್ಯಗಳನ್ನು ಸೇರಿಸಿ; Terraform ಗಾಗಿ, ರಚಿಸಲಾದ ಅದರ ಸೆಟಪ್, ರಿಮೋಟ್-ಸ್ಟೇಟ್ ಮತ್ತು ದೃಢೀಕರಣ ಹಂತಗಳನ್ನು ಉಳಿಸಿಕೊಳ್ಳಿ. 1.37.0 ಅಥವಾ ಅದಕ್ಕಿಂತ ಮೇಲಿನ ಪರಿಶೀಲಿತ AZD ಆವೃತ್ತಿಯನ್ನು ಆಯ್ಕೆಮಾಡಿ ಮತ್ತು ನಿಗದಿಪಡಿಸಿ; ಈ ಉದ್ಧರಣವು ಪ್ರಕಟಣೆಯ ಕನಿಷ್ಠ ಆವೃತ್ತಿಯನ್ನು ಬಳಸುತ್ತದೆ.

```yaml
# .github/workflows/azure-dev.yml
on:
  push:
    branches: [ main ]
  workflow_dispatch:        # lets you run it manually too

permissions:
  id-token: write           # required for OIDC federated login
  contents: read

concurrency:
  group: foundry-production-deployment
  cancel-in-progress: false

jobs:
  build:
    runs-on: ubuntu-latest
    env:
      AZURE_CLIENT_ID: ${{ vars.AZURE_CLIENT_ID }}
      AZURE_TENANT_ID: ${{ vars.AZURE_TENANT_ID }}
      AZURE_SUBSCRIPTION_ID: ${{ vars.AZURE_SUBSCRIPTION_ID }}
      AZURE_ENV_NAME: ${{ vars.AZURE_ENV_NAME }}
      AZURE_LOCATION: ${{ vars.AZURE_LOCATION }}
    steps:
      - uses: actions/checkout@v4
      - name: Install azd
        uses: Azure/setup-azd@v2
        with:
          version: 1.37.0
      - name: Install Foundry extensions
        run: azd ext install microsoft.foundry azure.ai.evaluations
      - name: Log in with OIDC
        run: azd auth login --client-id "$AZURE_CLIENT_ID" --federated-credential-provider "github" --tenant-id "$AZURE_TENANT_ID"
      - name: Provision infrastructure
        run: azd provision --no-prompt
      - name: Deploy application
        run: azd deploy --no-prompt
      - name: Evaluate deployed agent
        run: azd ai eval run start --eval quality --wait --no-prompt --fail-on "pass-rate=0.9"
```

ಮೌಲ್ಯಮಾಪನ ಹಂತಕ್ಕೆ ಕಮಿಟ್ ಮಾಡಲಾದ `evals/azure.eval.yaml`ಅಗತ್ಯವಿದೆ; ಅದರ ಸೇವಾ ಉಲ್ಲೇಖವು `azure.yaml`ನಲ್ಲಿರಬೇಕು; ಜೊತೆಗೆ ಪರಿಶೀಲಿಸಿದ, ರಹಸ್ಯವಲ್ಲದ ಪರೀಕ್ಷಾ ಸ್ವತ್ತುಗಳು ಮತ್ತು ಉಲ್ಲೇಖಿತ ಡೇಟಾಸೆಟ್‌ಗಳು, ಮೌಲ್ಯಮಾಪಕರು ಹಾಗೂ ಮಾದರಿ ನಿಯೋಜನೆಗಳಿಗೆ ಪೈಪ್‌ಲೈನ್ ಪ್ರವೇಶವೂ ಅಗತ್ಯ. ಈ ಹಂತವನ್ನು ಸಕ್ರಿಯಗೊಳಿಸುವ ಮೊದಲು `quality` ಮೌಲ್ಯಮಾಪನವನ್ನು ಸಂರಚಿಸಿ; ನಿಮ್ಮ ಪ್ರಾಜೆಕ್ಟ್ ಅದನ್ನು ಬಳಸದಿದ್ದರೆ ಈ ಹಂತ ಮತ್ತು evaluations ಸ್ಥಾಪನೆ ಎರಡನ್ನೂ ತೆಗೆದುಹಾಕಿ. ರನ್ ಪೂರ್ಣಗೊಂಡಿದೆ ಎಂದ ಮಾತ್ರಕ್ಕೆ ಅದು ಗುಣಮಟ್ಟದ ಗೇಟ್ ಆಗುವುದಿಲ್ಲ: ಈ ಉದಾಹರಣೆಯಲ್ಲಿ ಎಲ್ಲಾ ಪ್ರಕರಣಗಳಲ್ಲಿ ಕನಿಷ್ಠ 90% ಉತ್ತೀರ್ಣವಾಗಬೇಕು.

ಪ್ರತಿಯೊಂದು ಹಂತಕ್ಕೂ ಪ್ರತ್ಯೇಕ AZD ಪರಿಸರ ಮತ್ತು ಸೂಕ್ತ ಅನುಮೋದನೆಗಳನ್ನು ಬಳಸಿ. ಸಮಕಾಲೀನತೆ ಗುಂಪು ಈ ಕಾರ್ಯಪ್ರವಾಹವನ್ನಷ್ಟೇ ಸರದಿಗೊಳಿಸುತ್ತದೆ; ಅದೇ ಏಜೆಂಟ್ ಅನ್ನು ನವೀಕರಿಸುವ ಇತರ ಪರಿಕರಗಳು ಅಥವಾ ರೆಪೊಸಿಟರಿಗಳನ್ನು ಅಲ್ಲ. ಪೈಪ್‌ಲೈನ್ ಗುರುತಿಗೆ ಅಗತ್ಯವಿರುವ ಸಂಪನ್ಮೂಲ ಮತ್ತು Foundry ಅನುಮತಿಗಳನ್ನು ನೀಡಿ; ಅಗತ್ಯವಿರುವ ಯಾವುದೇ ರನ್‌ಟೈಮ್ ರುಜುವಾತುಗಳನ್ನು ಕಮಿಟ್ ಮಾಡಲಾದ ಸಂರಚನೆಯಲ್ಲಿ ಅಲ್ಲ, ರಹಸ್ಯಗಳಲ್ಲಿ ಸಂಗ್ರಹಿಸಿ. ಇದಕ್ಕಾಗಿ ನೋಡಿ [ಸಂಪೂರ್ಣ Foundry CI/CD ಮಾರ್ಗದರ್ಶಿ](https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli) ಪೂರೈಕೆದಾರ-ನಿರ್ದಿಷ್ಟ ಅಗತ್ಯಗಳಿಗಾಗಿ.

**4. ಅದು ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತಿದೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸಿ**

```bash
# Push a change to trigger the pipeline
git commit -am "Trigger pipeline" --allow-empty
git push
```

ನಿಮ್ಮ GitHub ರೆಪೊದಲ್ಲಿನ **Actions** ಟ್ಯಾಬ್ ತೆರೆಯಿರಿ ಮತ್ತು ಕಾರ್ಯಪ್ರವಾಹ ನಡೆಯುವುದನ್ನು ವೀಕ್ಷಿಸಿ `azd provision` ಮತ್ತು `azd deploy` ಸ್ವಯಂಚಾಲಿತವಾಗಿ.

> **ಫೆಡರೇಟೆಡ್ ರುಜುವಾತುಗಳು ಏಕೆ ಮುಖ್ಯ:** ಹಳೆಯ ಪೈಪ್‌ಲೈನ್‌ಗಳಲ್ಲಿ ಕ್ಲೈಂಟ್ ರಹಸ್ಯವನ್ನು GitHub ನಲ್ಲಿ ಸಂಗ್ರಹಿಸಲಾಗುತ್ತಿತ್ತು. OIDC ಫೆಡರೇಟೆಡ್ ರುಜುವಾತುಗಳು ಆ ರಹಸ್ಯವನ್ನು ಸಂಪೂರ್ಣವಾಗಿ ತೆಗೆದುಹಾಕುತ್ತವೆ—GitHub ರನ್‌ಟೈಮ್‌ನಲ್ಲಿ ಅಲ್ಪಾವಧಿಯ ಟೋಕನ್ ಕೇಳುತ್ತದೆ; ಇದು ಹೆಚ್ಚು ಸುರಕ್ಷಿತ ಮತ್ತು ತಿರುಗಿ ಬದಲಾಯಿಸಬೇಕಾಗಲಿ ಸೋರಿಕೆಯಾಗುವ ಅಪಾಯವಿರಲಿ ಇಲ್ಲ. ಇದು ಡೀಫಾಲ್ಟ್ ಆಗಿ `azd pipeline config` ಸಂರಚಿಸುತ್ತದೆ.

> **ರಹಸ್ಯಗಳು ಮತ್ತು ಚರಗಳು:** ಸೂಕ್ಷ್ಮವಲ್ಲದ ಗುರುತುಗಳು (`AZURE_CLIENT_ID`, ಇತ್ಯಾದಿ) ರೆಪೊ **ಚರಗಳಲ್ಲಿ**. ನಿಮ್ಮ ಅಪ್ಲಿಕೇಶನ್‌ಗೆ ನಿರ್ಮಾಣ ಸಮಯದಲ್ಲಿ ನಿಜವಾಗಿಯೂ ರಹಸ್ಯದ ಅಗತ್ಯವಿದ್ದರೆ, ಅದನ್ನು GitHub **ರಹಸ್ಯವಾಗಿ** ಸೇರಿಸಿ ಮತ್ತು ಅದನ್ನು ಉಲ್ಲೇಖಿಸಲು ಬಳಸಿ `${{ secrets.NAME }}`—ಆದರೆ ರನ್‌ಟೈಮ್‌ನಲ್ಲಿ Key Vault + managed identity ಗೆ ಆದ್ಯತೆ ನೀಡಿ (ನೋಡಿ [ಅಧ್ಯಾಯ 3](../chapter-03-configuration/authsecurity.md)).

**ಪೈಪ್‌ಲೈನ್ ಸಂರಚನೆಯೊಂದಿಗೆ ಉತ್ಪಾದನಾ ಕಾರ್ಯಪ್ರವಾಹ:**

```bash
# 1. Set up production environment
azd env new production
azd env set AZURE_OPENAI_CAPACITY 100

# 2. Configure the pipeline
azd pipeline config --provider github

# 3. Review the generated trigger, provisioning/deployment steps, and approvals
```

#### ಹಂತ ಹಂತವಾಗಿ: Azure DevOps Pipelines

GitHub Actions ಗಿಂತ Azure DevOps ಇಷ್ಟವೇ? azd ಇದನ್ನು ಸ್ಥಳೀಯವಾಗಿಯೇ ಬೆಂಬಲಿಸುತ್ತದೆ `azdo` ಪೂರೈಕೆದಾರ. ಕಾರ್ಯವಿಧಾನ ಬಹುತೇಕ ಒಂದೇ—azd ಪೈಪ್‌ಲೈನ್ ಫೈಲ್ ರಚಿಸುತ್ತದೆ, ಸೇವಾ ಸಂಪರ್ಕವನ್ನು ಸೃಷ್ಟಿಸುತ್ತದೆ ಮತ್ತು ದೃಢೀಕರಣವನ್ನು ಹೊಂದಿಸುತ್ತದೆ.

**1. Azure DevOps ಪ್ರಾಜೆಕ್ಟ್ ಇದೆ ಎಂದು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ**

ನಿಮಗೆ ಇಲ್ಲಿ ಒಂದು ಸಂಸ್ಥೆ ಮತ್ತು ಪ್ರಾಜೆಕ್ಟ್ ಬೇಕು `https://dev.azure.com/<your-org>`. ವೈಯಕ್ತಿಕ ಪ್ರವೇಶ ಟೋಕನ್ ರಚಿಸಿ (PAT) ಈ ಸ್ಕೋಪ್‌ಗಳೊಂದಿಗೆ **Build (Read & execute)**, **Code (Read & write)**, ಮತ್ತು **Service Connections (Read, query & manage)** —azd ಅದನ್ನು ಕೇಳುತ್ತದೆ.

**2. ಪೈಪ್‌ಲೈನ್ ಸಂರಚಿಸಿ**

```bash
azd pipeline config --provider azdo
```

azd ಹೀಗೆ ಮಾಡುತ್ತದೆ:
- ನಿಮ್ಮ Azure DevOps ಸಂಸ್ಥೆ ಮತ್ತು ಪ್ರಾಜೆಕ್ಟ್‌ಗಾಗಿ ಕೇಳುತ್ತದೆ
- ರಚಿಸುತ್ತದೆ (ಅಥವಾ ಮರುಬಳಕೆ ಮಾಡುತ್ತದೆ) ಒಂದು **ಸೇವಾ ಸಂಪರ್ಕವನ್ನು** ಸೇವಾ ಪ್ರಧಾನಿಯನ್ನು ಬಳಸಿ Azure ಗೆ
- ಸಂರಚಿಸುತ್ತದೆ **ಕೆಲಸಭಾರದ ಗುರುತು ಫೆಡರೇಶನ್ ಅನ್ನು (OIDC)** ಹೀಗೆ ಸಂರಚಿಸಿ, ಇದರಿಂದ ಕ್ಲೈಂಟ್ ರಹಸ್ಯವನ್ನು ಸಂಗ್ರಹಿಸುವುದಿಲ್ಲ
- ಪೈಪ್‌ಲೈನ್ ವ್ಯಾಖ್ಯಾನವನ್ನು ಸಂರಚಿಸುತ್ತದೆ (ಸಾಮಾನ್ಯವಾಗಿ `.azdo/pipelines/azure-dev.yml`) ಪ್ರಾಜೆಕ್ಟ್‌ನ ಪೈಪ್‌ಲೈನ್ ಟೆಂಪ್ಲೇಟ್‌ನಿಂದ

**3. ರಚಿಸಿದ ಪೈಪ್‌ಲೈನ್ ಪರಿಶೀಲಿಸಿ**

ಪ್ರಾಜೆಕ್ಟ್‌ಗಾಗಿ ರಚಿಸಿದ ಪೈಪ್‌ಲೈನ್ ಅನ್ನು ಬಳಸಿ; ಇದರಲ್ಲಿ ಅದರ **Azure ಸೇವಾ ಸಂಪರ್ಕ ಮತ್ತು AZD ದೃಢೀಕರಣ ಹಂತಗಳು ಸೇರಿವೆ**. ಅಧಿಕೃತ [Azure Pipelines ಸೆಟಪ್ ಮಾರ್ಗದರ್ಶಿ](https://learn.microsoft.com/azure/developer/azure-developer-cli/pipeline-azure-pipelines) ಕೆಳಗಿನ ಇನ್‌ಸ್ಟಾಲರ್ ತುಣುಕನ್ನು ತೋರಿಸುತ್ತದೆ; ಇದು **ಸ್ಥಾಪನೆ ಮಾತ್ರ**, ಚಲಾಯಿಸಬಹುದಾದ, ದೃಢೀಕರಿಸಿದ ನಿಯೋಜನಾ ಕಾರ್ಯಪ್ರವಾಹವಲ್ಲ:

```yaml
# .azdo/pipelines/azure-dev.yml (installer fragment only)
trigger:
  - main

pool:
  vmImage: ubuntu-latest

steps:
  - task: setup-azd@0
    displayName: Install azd
```

ನಿಮ್ಮ ಸಂಸ್ಥೆಯಲ್ಲಿ ಆ ಕಾರ್ಯ ಲಭ್ಯವಿಲ್ಲದಿದ್ದರೆ AZD Azure DevOps ವಿಸ್ತರಣೆಯನ್ನು ಸ್ಥಾಪಿಸಿ. Foundry ಕೆಲಸಗಳಿಗಾಗಿ, AZD 1.37.0+ ಇದೆ ಎಂದು ಪರಿಶೀಲಿಸಿ ಮತ್ತು runner ನಲ್ಲಿ `microsoft.foundry` ಸ್ಥಾಪಿಸಿ; ಮೌಲ್ಯಮಾಪನಗಳು ಅಗತ್ಯವಿದ್ದರೆ `azure.ai.evaluations` ಅನ್ನೂ ಸ್ಥಾಪಿಸಿ. ದೃಢೀಕರಣವಿಲ್ಲದ ಸರಳ `azd provision`/`azd deploy` shell ಹಂತಗಳನ್ನು ನಕಲಿಸಬೇಡಿ: ಸೇವಾ ಸಂಪರ್ಕವನ್ನು ಸಂರಚಿಸಿದ್ದರಿಂದ ಪ್ರತಿಯೊಂದು ಪ್ರಕ್ರಿಯೆಯೂ ಸ್ವಯಂಚಾಲಿತವಾಗಿ AZD ಗೆ ಲಾಗಿನ್ ಆಗುವುದಿಲ್ಲ. ರಚಿಸಿದ ಟೆಂಪ್ಲೇಟ್‌ನ OIDC ಲಾಗಿನ್ ಮತ್ತು ಅಧಿಕೃತ ಕಾರ್ಯಸಂದರ್ಭವನ್ನು ಅನುಸರಿಸಿ; ಆಯ್ಕೆಮಾಡಿದ ಪರಿಸರವನ್ನು ಒದಗಿಸಿ/ಚಂದಾದಾರಿಕೆ/ಸ್ಥಳ.

**4. ಚರಗಳು ಎಲ್ಲಿಂದ ಬರುತ್ತವೆ**

azd ಪರಿಸರದ ಮೌಲ್ಯಗಳನ್ನು ಹೀಗೆ ಸಂಗ್ರಹಿಸುತ್ತದೆ (`AZURE_ENV_NAME`, `AZURE_LOCATION`, `AZURE_SUBSCRIPTION_ID`) ಒಂದು **ಚರ ಗುಂಪಾಗಿ** Azure DevOps ನಲ್ಲಿ, ಇದರಿಂದ ಪೈಪ್‌ಲೈನ್ ಅವುಗಳನ್ನು ಓದಬಹುದು. ಇವುಗಳನ್ನು ಇಲ್ಲಿ ವೀಕ್ಷಿಸಿ ಮತ್ತು ಸಂಪಾದಿಸಿ **Pipelines → Library**.

> **GitHub ನಂತೆಯೇ OIDC ಯ ಪ್ರಯೋಜನ:** ಈ `azdo` ಪೂರೈಕೆದಾರವೂ ಡೀಫಾಲ್ಟ್ ಆಗಿ ಕೆಲಸಭಾರದ ಗುರುತು ಫೆಡರೇಶನ್ ಅನ್ನು ಸಂರಚಿಸುತ್ತದೆ; ಆದ್ದರಿಂದ ಸೇವಾ ಸಂಪರ್ಕದಲ್ಲಿ ಕ್ಲೈಂಟ್ ರಹಸ್ಯವನ್ನು ಸಂಗ್ರಹಿಸುವುದಿಲ್ಲ—Azure DevOps ರನ್‌ಟೈಮ್‌ನಲ್ಲಿ ಅಲ್ಪಾವಧಿಯ ಟೋಕನ್ ವಿನಿಮಯ ಮಾಡುತ್ತದೆ. ಇದನ್ನು ಒದಗಿಸಿ `--auth-type client-credentials` ನಿಮ್ಮ ಸಂಸ್ಥೆಗೆ ಇನ್ನೂ OIDC ಬಳಸಲು ಸಾಧ್ಯವಿಲ್ಲದಿದ್ದರೆ ಮಾತ್ರ.

**5. ಅದನ್ನು ಚಲಾಯಿಸಿ**

```bash
git commit -am "Add Azure DevOps pipeline" --allow-empty
git push
```

ತೆರೆಯಿರಿ **Pipelines** ಮತ್ತು ವೀಕ್ಷಿಸಲು Azure DevOps ನಲ್ಲಿ `azd provision` ಮತ್ತು `azd deploy` ಚಲಾಯಿಸಿ.

### ಇದರೊಂದಿಗೆ ಘಟಕಗಳನ್ನು ಸೇರಿಸುವುದು `azd add`

ಅಸ್ತಿತ್ವದಲ್ಲಿರುವ ಪ್ರಾಜೆಕ್ಟ್‌ಗೆ Azure ಸೇವೆಗಳನ್ನು ಹಂತ ಹಂತವಾಗಿ ಸೇರಿಸಿ:

```bash
# Add a new service component interactively
azd add
```

ಉತ್ಪಾದನಾ AI ಅಪ್ಲಿಕೇಶನ್‌ಗಳನ್ನು ವಿಸ್ತರಿಸಲು ಇದು ವಿಶೇಷವಾಗಿ ಉಪಯುಕ್ತ—ಉದಾಹರಣೆಗೆ, ಅಸ್ತಿತ್ವದಲ್ಲಿರುವ ನಿಯೋಜನೆಗೆ ವೆಕ್ಟರ್ ಹುಡುಕಾಟ ಸೇವೆ, ಹೊಸ ಏಜೆಂಟ್ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಅಥವಾ ಮೇಲ್ವಿಚಾರಣಾ ಘಟಕವನ್ನು ಸೇರಿಸುವುದು.

## ಹೆಚ್ಚುವರಿ ಸಂಪನ್ಮೂಲಗಳು

- **Azure Well-Architected Framework**: [AI ಕೆಲಸಭಾರದ ಮಾರ್ಗದರ್ಶನ](https://learn.microsoft.com/azure/well-architected/ai/)
- **Microsoft Foundry ದಸ್ತಾವೇಜುಗಳು**: [ಅಧಿಕೃತ ದಸ್ತಾವೇಜುಗಳು](https://learn.microsoft.com/azure/ai-studio/)
- **ಸಮುದಾಯ ಟೆಂಪ್ಲೇಟ್‌ಗಳು**: [Azure ಮಾದರಿಗಳು](https://github.com/Azure-Samples)
- **Discord ಸಮುದಾಯ**: [#Azure ಚಾನಲ್](https://discord.gg/microsoft-azure)
- **Azure ಗಾಗಿ ಏಜೆಂಟ್ ಕೌಶಲ್ಯಗಳು**: [microsoft/skills.sh ನಲ್ಲಿರುವ github-copilot-for-azure](https://skills.sh/microsoft/github-copilot-for-azure) - Azure AI, Foundry, ನಿಯೋಜನೆ, ವೆಚ್ಚ ಆಪ್ಟಿಮೈಸೇಶನ್ ಮತ್ತು ಡಯಾಗ್ನೋಸ್ಟಿಕ್‌ಗಳಿಗಾಗಿ ಮರುಬಳಕೆ ಮಾಡಬಹುದಾದ ಏಜೆಂಟ್ ಕೌಶಲ್ಯಗಳು. ನಿಮ್ಮ ಎಡಿಟರ್‌ನಲ್ಲಿ ಸ್ಥಾಪಿಸಿ:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

**ಅಧ್ಯಾಯ ಸಂಚರಣೆ:**
- **📚 ಕೋರ್ಸ್ ಮುಖಪುಟ**: [ಆರಂಭಿಕರಿಗಾಗಿ AZD](../../README.md)
- **📖 ಪ್ರಸ್ತುತ ಅಧ್ಯಾಯ**: ಅಧ್ಯಾಯ 8 - ಉತ್ಪಾದನೆ ಮತ್ತು ಎಂಟರ್‌ಪ್ರೈಸ್ ಮಾದರಿಗಳು
- **⬅️ ಹಿಂದಿನ ಅಧ್ಯಾಯ**: [ಅಧ್ಯಾಯ 7: ಸಮಸ್ಯೆ ನಿವಾರಣೆ](../chapter-07-troubleshooting/debugging.md)
- **⬅️ ಇದೂ ಸಂಬಂಧಿತವಾಗಿದೆ**: [AI ಕಾರ್ಯಾಗಾರ ಪ್ರಯೋಗಾಲಯ](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 ಕೋರ್ಸ್ ಪೂರ್ಣಗೊಂಡಿದೆ**: [ಆರಂಭಿಕರಿಗಾಗಿ AZD](../../README.md)

**ನೆನಪಿಡಿ**: ಉತ್ಪಾದನಾ AI ಕಾರ್ಯಭಾರಗಳಿಗೆ ಎಚ್ಚರಿಕೆಯ ಯೋಜನೆ, ಮೇಲ್ವಿಚಾರಣೆ ಮತ್ತು ನಿರಂತರ ಆಪ್ಟಿಮೈಸೇಶನ್ ಅಗತ್ಯವಿದೆ. ಈ ಮಾದರಿಗಳೊಂದಿಗೆ ಪ್ರಾರಂಭಿಸಿ ಮತ್ತು ನಿಮ್ಮ ನಿರ್ದಿಷ್ಟ ಅವಶ್ಯಕತೆಗಳಿಗೆ ಹೊಂದಿಸಿಕೊಳ್ಳಿ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->