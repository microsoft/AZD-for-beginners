# AZD ਨਾਲ ਪ੍ਰੋਡਕਸ਼ਨ AI ਵਰਕਲੋਡ ਲਈ ਸਰਵੋਤਮ ਅਭਿਆਸ

**ਅਧਿਆਇ ਨੈਵੀਗੇਸ਼ਨ:**
- **📚 ਕੋਰਸ ਦਾ ਮੁੱਖ ਪੰਨਾ**: [ਸ਼ੁਰੂਆਤ ਕਰਨ ਵਾਲਿਆਂ ਲਈ AZD](../../README.md)
- **📖 ਮੌਜੂਦਾ ਅਧਿਆਇ**: ਅਧਿਆਇ 8 - ਪ੍ਰੋਡਕਸ਼ਨ ਅਤੇ ਐਂਟਰਪ੍ਰਾਈਜ਼ ਪੈਟਰਨ
- **⬅️ ਪਿਛਲਾ ਅਧਿਆਇ**: [ਅਧਿਆਇ 7: ਸਮੱਸਿਆ ਨਿਵਾਰਨ](../chapter-07-troubleshooting/debugging.md)
- **⬅️ ਸੰਬੰਧਿਤ ਵੀ**: [AI ਵਰਕਸ਼ਾਪ ਲੈਬ](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 ਕੋਰਸ ਪੂਰਾ**: [ਸ਼ੁਰੂਆਤ ਕਰਨ ਵਾਲਿਆਂ ਲਈ AZD](../../README.md)

## ਸੰਖੇਪ ਜਾਣਕਾਰੀ

ਇਹ ਗਾਈਡ Azure Developer CLI ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਪ੍ਰੋਡਕਸ਼ਨ AI ਡਿਜ਼ਾਈਨ ਪੈਟਰਨ ਸਮਝਾਉਂਦੀ ਹੈ (AZD)। ਇਹ ਇੱਕ ਡਿਜ਼ਾਈਨ ਸੰਦਰਭ ਹੈ, ਨਾ ਕਿ ਡਿਪਲੌਏ ਕਰਨ ਯੋਗ ਐਪਲੀਕੇਸ਼ਨ ਜਾਂ ਪ੍ਰੋਡਕਸ਼ਨ ਸਰਟੀਫਿਕੇਸ਼ਨ।

**ਉਦਾਹਰਨਾਂ ਦੀਆਂ ਸੀਮਾਵਾਂ:** ਜਦੋਂ ਤੱਕ ਸਪੱਸ਼ਟ ਤੌਰ 'ਤੇ ਪੂਰਾ ਨਾ ਦੱਸਿਆ ਗਿਆ ਹੋਵੇ, Bicep ਦੇ ਟੁਕੜੇ ਮੰਨਦੇ ਹਨ ਕਿ ਪੈਰਾਮੀਟਰ ਅਤੇ ਸੰਦਰਭਿਤ ਸਰੋਤ ਮੂਲ ਟੈਂਪਲੇਟ ਵਿੱਚ ਹਨ। ਇਨ੍ਹਾਂ ਵਿੱਚ ਹੋਸਟ ਇਮੇਜਾਂ/ਪਲਾਨ, ਪਛਾਣਾਂ, ਭੂਮਿਕਾ ਅਸਾਈਨਮੈਂਟਾਂ, DNS, ਆਉਟਪੁੱਟ ਅਤੇ ਹੋਰ ਲੋੜੀਂਦਾ ਏਕੀਕਰਨ ਸ਼ਾਮਲ ਨਹੀਂ ਹਨ। YAML ਸੇਵਾ ਪਾਥ ਅਤੇ ਹੁੱਕ/ਟੈਸਟ ਸਕ੍ਰਿਪਟਾਂ ਉਦਾਹਰਨ ਵਜੋਂ ਦਿੱਤੀਆਂ ਫਾਈਲਾਂ ਹਨ, ਜਿਨ੍ਹਾਂ ਨੂੰ ਤੁਸੀਂ **ਆਪਣੀ ਐਪਲੀਕੇਸ਼ਨ**; ਵਿੱਚ ਬਣਾਉਣਾ ਹੈ; ਇਹ ਕੋਰਸ ਇਨ੍ਹਾਂ ਨੂੰ ਮੁਹੱਈਆ ਨਹੀਂ ਕਰਦਾ। ਆਧਾਰ ਵਜੋਂ ਚੱਲਣ ਵਾਲੀ AZD ਉਦਾਹਰਨ ਵਰਤੋ, ਪੂਰਾ ਬੁਨਿਆਦੀ ਢਾਂਚਾ ਕੰਪਾਈਲ ਕਰੋ ਅਤੇ ਪ੍ਰੋਡਕਸ਼ਨ ਤੋਂ ਪਹਿਲਾਂ ਇਸ ਨੂੰ ਵੱਖਰੇ ਵਾਤਾਵਰਣ ਵਿੱਚ ਟੈਸਟ ਕਰੋ।

## ਹੱਲ ਕੀਤੀਆਂ ਮੁੱਖ ਚੁਣੌਤੀਆਂ

ਪ੍ਰੋਡਕਸ਼ਨ ਦੀਆਂ ਆਮ ਚਿੰਤਾਵਾਂ ਵਿੱਚ ਕਈ ਸੇਵਾਵਾਂ ਦੀ ਡਿਪਲੌਇਮੈਂਟ, ਪਛਾਣ ਅਤੇ ਸੀਕ੍ਰੇਟ ਪ੍ਰਬੰਧਨ, ਸਕੇਲਿੰਗ, ਲਾਗਤ ਨਿਯੰਤਰਣ ਅਤੇ ਨਿਗਰਾਨੀ ਸ਼ਾਮਲ ਹਨ। ਇੱਥੇ ਇਨ੍ਹਾਂ ਦੇ ਫੈਲਾਅ ਬਾਰੇ ਕੋਈ ਮਾਪਿਆ ਹੋਇਆ ਦਾਅਵਾ ਨਹੀਂ ਕੀਤਾ ਗਿਆ।

## ਪ੍ਰੋਡਕਸ਼ਨ AI ਲਈ ਆਰਕੀਟੈਕਚਰ ਪੈਟਰਨ

### ਪੈਟਰਨ 1: ਮਾਈਕ੍ਰੋਸਰਵਿਸਿਜ਼ AI ਆਰਕੀਟੈਕਚਰ

**ਕਦੋਂ ਵਰਤਣਾ ਹੈ**: ਕਈ ਸਮਰੱਥਾਵਾਂ ਵਾਲੀਆਂ ਗੁੰਝਲਦਾਰ AI ਐਪਲੀਕੇਸ਼ਨਾਂ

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

**AZD ਲਾਗੂਕਰਨ**:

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

### ਪੈਟਰਨ 2: ਇਵੈਂਟ-ਚਲਿਤ AI ਪ੍ਰੋਸੈਸਿੰਗ

**ਕਦੋਂ ਵਰਤਣਾ ਹੈ**: ਬੈਚ ਪ੍ਰੋਸੈਸਿੰਗ, ਦਸਤਾਵੇਜ਼ ਵਿਸ਼ਲੇਸ਼ਣ, ਅਸਿੰਕ ਵਰਕਫਲੋ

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

ਇਹ ਨੇਮਸਪੇਸ ਦੇ ਟੁਕੜੇ ਬਣਾਉਂਦਾ ਹੈ, ਹੱਬ, ਕਿਊ, ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਜਾਂ Function ਟ੍ਰਿਗਰ ਨਹੀਂ। ਚੱਲਣ ਯੋਗ Function ਲਈ ਹੋਸਟਿੰਗ ਪਲਾਨ, ਰਨਟਾਈਮ/ਸਟੋਰੇਜ ਕੌਂਫਿਗਰੇਸ਼ਨ, ਜੁੜੀ ਹੋਈ ਪਛਾਣ, RBAC ਅਤੇ ਨੈੱਟਵਰਕ ਪਹੁੰਚ ਵੀ ਚਾਹੀਦੀ ਹੈ। Key Vault ਸੰਦਰਭ ਨੂੰ ਸੀਕ੍ਰੇਟ ਪੜ੍ਹਨ ਦੀ ਇਜਾਜ਼ਤ ਚਾਹੀਦੀ ਹੈ; ਐਂਡਪੁਆਇੰਟ URL ਆਪਣੇ ਆਪ ਵਿੱਚ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਨਹੀਂ ਹੈ।

## AI ਏਜੰਟ ਦੀ ਸਿਹਤ ਬਾਰੇ ਸੋਚਣਾ

ਜਦੋਂ ਕੋਈ ਰਵਾਇਤੀ ਵੈੱਬ ਐਪ ਖਰਾਬ ਹੁੰਦੀ ਹੈ, ਤਾਂ ਲੱਛਣ ਜਾਣੇ-ਪਛਾਣੇ ਹੁੰਦੇ ਹਨ: ਪੰਨਾ ਲੋਡ ਨਹੀਂ ਹੁੰਦਾ, API ਗਲਤੀ ਦਿੰਦੀ ਹੈ ਜਾਂ ਡਿਪਲੌਇਮੈਂਟ ਅਸਫਲ ਹੁੰਦੀ ਹੈ। AI-ਸੰਚਾਲਿਤ ਐਪਲੀਕੇਸ਼ਨਾਂ ਵੀ ਇਨ੍ਹਾਂ ਸਾਰੇ ਤਰੀਕਿਆਂ ਨਾਲ ਖਰਾਬ ਹੋ ਸਕਦੀਆਂ ਹਨ—ਪਰ ਉਹ ਹੋਰ ਸੂਖਮ ਤਰੀਕਿਆਂ ਨਾਲ ਵੀ ਗਲਤ ਵਿਹਾਰ ਕਰ ਸਕਦੀਆਂ ਹਨ, ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਸਪੱਸ਼ਟ ਗਲਤੀ ਸੁਨੇਹੇ ਨਹੀਂ ਮਿਲਦੇ।

ਇਹ ਭਾਗ AI ਵਰਕਲੋਡ ਦੀ ਨਿਗਰਾਨੀ ਲਈ ਮਾਨਸਿਕ ਮਾਡਲ ਬਣਾਉਣ ਵਿੱਚ ਮਦਦ ਕਰਦਾ ਹੈ, ਤਾਂ ਜੋ ਕੁਝ ਠੀਕ ਨਾ ਲੱਗਣ 'ਤੇ ਤੁਹਾਨੂੰ ਪਤਾ ਹੋਵੇ ਕਿ ਕਿੱਥੇ ਦੇਖਣਾ ਹੈ।

### ਏਜੰਟ ਦੀ ਸਿਹਤ ਰਵਾਇਤੀ ਐਪ ਦੀ ਸਿਹਤ ਤੋਂ ਕਿਵੇਂ ਵੱਖਰੀ ਹੈ

ਰਵਾਇਤੀ ਐਪਾਂ ਵਿੱਚ ਵੀ ਸਹੀ ਨਤੀਜਿਆਂ ਨਾਲ ਜੁੜੀਆਂ ਸੂਖਮ ਅਸਫਲਤਾਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। AI ਏਜੰਟ ਉਪਲਬਧਤਾ ਅਤੇ ਸਹੀਪਣ ਦੀਆਂ ਆਮ ਚਿੰਤਾਵਾਂ ਨਾਲ ਅਨਿਸ਼ਚਿਤ ਜਵਾਬ ਗੁਣਵੱਤਾ ਵੀ ਜੋੜਦਾ ਹੈ। ਏਜੰਟ ਦੀ ਸਿਹਤ ਨੂੰ ਦੋ ਪਰਤਾਂ ਵਿੱਚ ਸੋਚੋ:

| ਪਰਤ | ਕੀ ਦੇਖਣਾ ਹੈ | ਕਿੱਥੇ ਦੇਖਣਾ ਹੈ |
|-------|--------------|---------------|
| **ਬੁਨਿਆਦੀ ਢਾਂਚੇ ਦੀ ਸਿਹਤ** | ਕੀ ਸੇਵਾ ਚੱਲ ਰਹੀ ਹੈ? ਕੀ ਸਰੋਤ ਪ੍ਰੋਵਿਜ਼ਨ ਹੋਏ ਹਨ? ਕੀ ਐਂਡਪੁਆਇੰਟਾਂ ਤੱਕ ਪਹੁੰਚ ਹੈ? | `azd monitor`, Azure Portal ਵਿੱਚ ਸਰੋਤਾਂ ਦੀ ਸਿਹਤ, ਕੰਟੇਨਰ/ਐਪ ਲੌਗ |
| **ਵਿਹਾਰ ਦੀ ਸਿਹਤ** | ਕੀ ਏਜੰਟ ਸਹੀ ਜਵਾਬ ਦੇ ਰਿਹਾ ਹੈ? ਕੀ ਜਵਾਬ ਸਮੇਂ ਸਿਰ ਹਨ? ਕੀ ਮਾਡਲ ਨੂੰ ਸਹੀ ਢੰਗ ਨਾਲ ਕਾਲ ਕੀਤਾ ਜਾ ਰਿਹਾ ਹੈ? | Application Insights ਟ੍ਰੇਸ, ਮਾਡਲ ਕਾਲ ਲੇਟੈਂਸੀ ਮੈਟ੍ਰਿਕਸ, ਜਵਾਬ ਗੁਣਵੱਤਾ ਲੌਗ |

ਬੁਨਿਆਦੀ ਢਾਂਚੇ ਦੀ ਸਿਹਤ ਜਾਣੀ-ਪਛਾਣੀ ਹੈ—ਇਹ ਕਿਸੇ ਵੀ azd ਐਪ ਲਈ ਇੱਕੋ ਜਿਹੀ ਹੈ। ਵਿਹਾਰ ਦੀ ਸਿਹਤ ਉਹ ਨਵੀਂ ਪਰਤ ਹੈ ਜੋ AI ਵਰਕਲੋਡ ਲਿਆਉਂਦੇ ਹਨ।

### ਜਦੋਂ AI ਐਪਾਂ ਉਮੀਦ ਅਨੁਸਾਰ ਵਿਹਾਰ ਨਾ ਕਰਨ ਤਾਂ ਕਿੱਥੇ ਦੇਖਣਾ ਹੈ

ਜੇ ਤੁਹਾਡੀ AI ਐਪਲੀਕੇਸ਼ਨ ਉਮੀਦ ਕੀਤੇ ਨਤੀਜੇ ਨਹੀਂ ਦੇ ਰਹੀ, ਤਾਂ ਇਹ ਇੱਕ ਸੰਕਲਪਕ ਜਾਂਚ-ਸੂਚੀ ਹੈ:

1. **ਮੁੱਢਲੀਆਂ ਗੱਲਾਂ ਤੋਂ ਸ਼ੁਰੂ ਕਰੋ.** ਕੀ ਐਪ ਚੱਲ ਰਹੀ ਹੈ? ਕੀ ਇਹ ਆਪਣੀਆਂ ਨਿਰਭਰਤਾਵਾਂ ਤੱਕ ਪਹੁੰਚ ਸਕਦੀ ਹੈ? ਜਾਂਚੋ `azd monitor` ਅਤੇ ਸਰੋਤਾਂ ਦੀ ਸਿਹਤ ਵੀ ਜਾਂਚੋ, ਜਿਵੇਂ ਤੁਸੀਂ ਕਿਸੇ ਵੀ ਐਪ ਲਈ ਕਰਦੇ ਹੋ।
2. **ਮਾਡਲ ਕਨੈਕਸ਼ਨ ਜਾਂਚੋ.** ਕੀ ਤੁਹਾਡੀ ਐਪਲੀਕੇਸ਼ਨ AI ਮਾਡਲ ਨੂੰ ਸਫਲਤਾਪੂਰਵਕ ਕਾਲ ਕਰ ਰਹੀ ਹੈ? ਅਸਫਲ ਜਾਂ ਸਮਾਂ-ਸੀਮਾ ਪਾਰ ਕਰ ਚੁੱਕੀਆਂ ਮਾਡਲ ਕਾਲਾਂ AI ਐਪ ਸਮੱਸਿਆਵਾਂ ਦਾ ਸਭ ਤੋਂ ਆਮ ਕਾਰਨ ਹਨ ਅਤੇ ਤੁਹਾਡੇ ਐਪਲੀਕੇਸ਼ਨ ਲੌਗ ਵਿੱਚ ਦਿਖਾਈ ਦੇਣਗੀਆਂ।
3. **ਇਨਪੁੱਟ ਅਤੇ ਗਰਾਊਂਡਿੰਗ ਦੀ ਸੁਰੱਖਿਅਤ ਜਾਂਚ ਕਰੋ.** ਗਲਤ ਜਵਾਬ ਰਿਟਰੀਵਲ, ਹਦਾਇਤਾਂ, ਮਾਡਲ ਦੀਆਂ ਸੀਮਾਵਾਂ ਜਾਂ ਟੂਲ ਐਗਜ਼ੀਕਿਊਸ਼ਨ ਕਾਰਨ ਹੋ ਸਕਦੇ ਹਨ। ਪਹੁੰਚ-ਨਿਯੰਤਰਿਤ ਅਤੇ ਸੰਵੇਦਨਸ਼ੀਲ ਜਾਣਕਾਰੀ ਹਟਾਏ ਹੋਏ ਡਾਇਗਨੌਸਟਿਕ ਡੇਟਾ ਦੀ ਵਰਤੋਂ ਕਰੋ; ਪ੍ਰੋਡਕਸ਼ਨ ਵਿੱਚ ਬਿਨਾਂ ਭੇਦਭਾਵ ਪ੍ਰੌਮਪਟ/ਜਵਾਬ ਲੌਗਿੰਗ ਚਾਲੂ ਨਾ ਕਰੋ।
4. **ਜਵਾਬ ਦੀ ਲੇਟੈਂਸੀ ਦੀ ਸਮੀਖਿਆ ਕਰੋ.** AI ਮਾਡਲ ਕਾਲਾਂ ਆਮ API ਕਾਲਾਂ ਨਾਲੋਂ ਹੌਲੀਆਂ ਹੁੰਦੀਆਂ ਹਨ। ਜੇ ਤੁਹਾਡੀ ਐਪ ਸੁਸਤ ਲੱਗਦੀ ਹੈ, ਤਾਂ ਜਾਂਚੋ ਕਿ ਮਾਡਲ ਦਾ ਜਵਾਬ ਸਮਾਂ ਵਧਿਆ ਹੈ ਜਾਂ ਨਹੀਂ—ਇਹ ਥ੍ਰੌਟਲਿੰਗ, ਸਮਰੱਥਾ ਸੀਮਾਵਾਂ ਜਾਂ ਖੇਤਰ-ਪੱਧਰੀ ਭੀੜ ਦਾ ਸੰਕੇਤ ਹੋ ਸਕਦਾ ਹੈ।
5. **ਲਾਗਤ ਦੇ ਸੰਕੇਤਾਂ 'ਤੇ ਨਜ਼ਰ ਰੱਖੋ.** ਟੋਕਨ ਵਰਤੋਂ ਜਾਂ API ਕਾਲਾਂ ਵਿੱਚ ਅਚਾਨਕ ਵਾਧਾ ਕਿਸੇ ਲੂਪ, ਗਲਤ ਕੌਂਫਿਗਰ ਕੀਤੇ ਪ੍ਰੌਮਪਟ ਜਾਂ ਬਹੁਤ ਜ਼ਿਆਦਾ ਮੁੜ-ਕੋਸ਼ਿਸ਼ਾਂ ਦਾ ਸੰਕੇਤ ਹੋ ਸਕਦਾ ਹੈ।

ਤੁਹਾਨੂੰ ਤੁਰੰਤ ਆਬਜ਼ਰਵੇਬਿਲਿਟੀ ਟੂਲਾਂ ਵਿੱਚ ਮਾਹਰ ਬਣਨ ਦੀ ਲੋੜ ਨਹੀਂ। ਮੁੱਖ ਗੱਲ ਇਹ ਹੈ ਕਿ AI ਐਪਲੀਕੇਸ਼ਨਾਂ ਵਿੱਚ ਨਿਗਰਾਨੀ ਲਈ ਵਿਹਾਰ ਦੀ ਇੱਕ ਵਾਧੂ ਪਰਤ ਹੁੰਦੀ ਹੈ, ਅਤੇ azd ਦੀ ਬਿਲਟ-ਇਨ ਨਿਗਰਾਨੀ (`azd monitor`) ਦੋਵੇਂ ਪਰਤਾਂ ਦੀ ਜਾਂਚ ਸ਼ੁਰੂ ਕਰਨ ਲਈ ਤੁਹਾਨੂੰ ਇੱਕ ਆਧਾਰ ਦਿੰਦੀ ਹੈ।

---

## ਸੁਰੱਖਿਆ ਲਈ ਸਰਵੋਤਮ ਅਭਿਆਸ

### 1. ਜ਼ੀਰੋ-ਟਰੱਸਟ ਸੁਰੱਖਿਆ ਮਾਡਲ

**ਲਾਗੂਕਰਨ ਰਣਨੀਤੀ**:
- ਪ੍ਰਮਾਣਿਕਤਾ ਤੋਂ ਬਿਨਾਂ ਸੇਵਾਵਾਂ ਵਿਚਕਾਰ ਕੋਈ ਸੰਚਾਰ ਨਹੀਂ
- ਸਾਰੀਆਂ API ਕਾਲਾਂ ਪ੍ਰਬੰਧਿਤ ਪਛਾਣਾਂ ਵਰਤਦੀਆਂ ਹਨ
- ਪ੍ਰਾਈਵੇਟ ਐਂਡਪੁਆਇੰਟਾਂ ਨਾਲ ਨੈੱਟਵਰਕ ਆਈਸੋਲੇਸ਼ਨ
- ਘੱਟੋ-ਘੱਟ ਅਧਿਕਾਰ ਵਾਲੇ ਪਹੁੰਚ ਨਿਯੰਤਰਣ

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

### 2. ਸੁਰੱਖਿਅਤ ਸੀਕ੍ਰੇਟ ਪ੍ਰਬੰਧਨ

**Key Vault ਏਕੀਕਰਨ ਪੈਟਰਨ**:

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

ਰਨਟਾਈਮ ਪਛਾਣ `Key Vault Secrets User` ਨੂੰ ਢੁਕਵੇਂ ਸਕੋਪ 'ਤੇ ਅਸਾਈਨ ਕਰੋ ਅਤੇ ਹੋਸਟ ਨਾਲ ਜੋੜੋ; `enableRbacAuthorization` ਇਕੱਲਾ ਕੋਈ ਪਹੁੰਚ ਨਹੀਂ ਦਿੰਦਾ। OpenAI ਦੀ ਪ੍ਰਬੰਧਿਤ ਪਛਾਣ ਪ੍ਰਮਾਣਿਕਤਾ ਨੂੰ ਤਰਜੀਹ ਦਿਓ, `disableLocalAuth: true`ਨਾਲ। ਵਿਕਲਪਿਕ ਕੁੰਜੀ ਸੀਕ੍ਰੇਟ ਸਿਰਫ਼ ਜਾਣਬੁੱਝ ਕੇ ਕੁੰਜੀ-ਸਮਰੱਥ ਕੀਤੇ ਖਾਤੇ ਲਈ ਹੀ ਲਾਭਦਾਇਕ ਹੈ, ਅਤੇ ਪ੍ਰੋਵਿਜ਼ਨਿੰਗ ਪ੍ਰਿੰਸੀਪਲ ਨੂੰ ਵੀ ਸੀਕ੍ਰੇਟ ਲਿਖਣ ਦੀ ਇਜਾਜ਼ਤ ਚਾਹੀਦੀ ਹੈ।

### 3. ਨੈੱਟਵਰਕ ਸੁਰੱਖਿਆ

**ਪ੍ਰਾਈਵੇਟ ਐਂਡਪੁਆਇੰਟ ਕੌਂਫਿਗਰੇਸ਼ਨ**:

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

ਪ੍ਰਾਈਵੇਟ ਐਂਡਪੁਆਇੰਟਾਂ ਲਈ ਪ੍ਰਾਈਵੇਟ DNS ਜ਼ੋਨ ਗਰੁੱਪ ਵੀ ਚਾਹੀਦੇ ਹਨ/VNet ਲਿੰਕ ਅਤੇ ਐਪਲੀਕੇਸ਼ਨ VNet ਏਕੀਕਰਨ ਵੀ। ਇਹ ਆਪਣੇ ਆਪ ਜਨਤਕ ਪਹੁੰਚ ਨੂੰ ਨਹੀਂ ਰੋਕਦੇ: ਪ੍ਰਾਈਵੇਟ ਕਨੈਕਟੀਵਿਟੀ ਅਤੇ ਡਿਪਲੌਇਮੈਂਟ ਪਹੁੰਚ ਦੀ ਪੁਸ਼ਟੀ ਕਰਨ ਤੋਂ ਬਾਅਦ AI ਖਾਤੇ ਦੀ ਜਨਤਕ ਨੈੱਟਵਰਕ ਪਹੁੰਚ ਸਪੱਸ਼ਟ ਤੌਰ 'ਤੇ ਬੰਦ ਕਰੋ।

## ਕਾਰਗੁਜ਼ਾਰੀ ਅਤੇ ਸਕੇਲਿੰਗ

### 1. ਆਟੋ-ਸਕੇਲਿੰਗ ਰਣਨੀਤੀਆਂ

**Container Apps ਆਟੋ-ਸਕੇਲਿੰਗ**:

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

### 2. ਕੈਸ਼ਿੰਗ ਰਣਨੀਤੀਆਂ

**AI ਜਵਾਬਾਂ ਲਈ Redis Cache**:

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

Azure Cache for Redis Basic/Standard/Premium ਇੱਕ [ਰਿਟਾਇਰਮੈਂਟ ਮਾਰਗ](https://learn.microsoft.com/azure/azure-cache-for-redis/retirement-faq)'ਤੇ ਹਨ। ਨਵੇਂ ਡਿਜ਼ਾਈਨਾਂ ਲਈ Azure Managed Redis ਅਤੇ ਇਸ ਦੀ ਦਸਤਾਵੇਜ਼ੀ SKU, ਪਛਾਣ ਅਤੇ TLS ਕੌਂਫਿਗਰੇਸ਼ਨ ਵਰਤੋ, ਇਸ ਪੁਰਾਣੇ ਸਰੋਤ ਨੂੰ ਨਵੀਂ ਪ੍ਰੋਡਕਸ਼ਨ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਕਾਪੀ ਨਾ ਕਰੋ। ਕਨੈਕਸ਼ਨ-ਸਟ੍ਰਿੰਗ ਲਾਈਨ ਇੱਕ ਗੈਰ-ਕਾਰਜਸ਼ੀਲ ਪਲੇਸਹੋਲਡਰ ਹੈ, ਪ੍ਰਮਾਣ-ਪੱਤਰ ਨਹੀਂ। ਕੈਸ਼ ਕੁੰਜੀਆਂ ਨੂੰ ਅਧਿਕਾਰ, ਮਾਡਲ/ਹਦਾਇਤਾਂ ਅਤੇ ਰਿਟਰੀਵਲ ਵਰਜਨ ਅਨੁਸਾਰ ਵੰਡੋ ਅਤੇ ਮਿਆਦ ਪੁੱਗਣ ਦਾ ਸਮਾਂ ਰੱਖੋ; ਸਿਰਫ਼ ਕਵੈਰੀ 'ਤੇ ਆਧਾਰਿਤ ਸਾਂਝਾ ਕੈਸ਼ ਕਿਸੇ ਹੋਰ ਵਰਤੋਂਕਾਰ ਦਾ ਡੇਟਾ ਉਘਾੜ ਸਕਦਾ ਹੈ।

### 3. ਲੋਡ ਬੈਲੈਂਸਿੰਗ ਅਤੇ ਟ੍ਰੈਫਿਕ ਪ੍ਰਬੰਧਨ

**WAF ਨਾਲ Application Gateway**:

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

ਇਹ ਇੱਕ ਅੰਸ਼ਕ ਗੇਟਵੇ ਸਰੋਤ ਹੈ: ਅਸਲ ਡਿਪਲੌਇਮੈਂਟ ਲਈ ਗੇਟਵੇ ਸਬਨੈੱਟ/IP ਕੌਂਫਿਗਰੇਸ਼ਨ, ਫਰੰਟਐਂਡ IP ਅਤੇ ਪੋਰਟ, TLS ਲਿਸਨਰ/ਸਰਟੀਫਿਕੇਟ, ਬੈਕਐਂਡ HTTP ਸੈਟਿੰਗਾਂ/ਪ੍ਰੋਬ, ਰਾਊਟਿੰਗ ਨਿਯਮ ਅਤੇ ਤਰਜੀਹਾਂ, ਅਤੇ ਸਮੀਖਿਆ ਕੀਤੀ WAF ਨੀਤੀ ਵੀ ਚਾਹੀਦੀ ਹੈ। TLS ਹੋਸਟਨਾਮ/SNI ਅਤੇ ਪ੍ਰਮਾਣਿਕਤਾ Container App ਬੈਕਐਂਡ ਨਾਲ ਮੇਲ ਖਾਣੇ ਚਾਹੀਦੇ ਹਨ।

## 💰 ਲਾਗਤ ਅਨੁਕੂਲਨ

### 1. ਸਰੋਤਾਂ ਦਾ ਸਹੀ ਆਕਾਰ ਨਿਰਧਾਰਨ

**ਵਾਤਾਵਰਣ-ਵਿਸ਼ੇਸ਼ ਕੌਂਫਿਗਰੇਸ਼ਨਾਂ**:

ਇਹ ਨਾਮ **ਉਦਾਹਰਨ ਵਜੋਂ ਕਸਟਮ-ਟੈਂਪਲੇਟ ਇਨਪੁੱਟ ਹਨ**, ਆਟੋਮੈਟਿਕ AZD ਸੈਟਿੰਗਾਂ ਨਹੀਂ। ਪਹਿਲਾਂ ਹਰੇਕ ਨੂੰ `infra/main.parameters.json`/Bicep ਅਤੇ ਹੋਸਟ ਕੌਂਫਿਗਰੇਸ਼ਨ ਵਿੱਚ ਮੈਪ ਕਰੋ। ਉਦਾਹਰਨ ਲਈ, RAG ਨਮੂਨਾ `AZURE_SEARCH_SERVICE_SKU` ਅਤੇ `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY`ਵਰਤਦਾ ਹੈ, ਹੇਠਾਂ ਦਿੱਤੇ ਆਮ ਨਾਮ ਨਹੀਂ। ਅਸਲ ਸਰੋਤ ਵਿੱਚ Container Apps ਮੈਮਰੀ ਨੂੰ ਸਮਰਥਿਤ ਇਕਾਈ ਦਿਓ, ਜਿਵੇਂ `1Gi` । ਬੁਨਿਆਦੀ ਢਾਂਚੇ ਦੀਆਂ ਤਬਦੀਲੀਆਂ ਲਾਗੂ ਕਰੋ `azd up` ਜਾਂ `azd provision`; `azd deploy` ਨਾਲ; ਇਕੱਲਾ Bicep ਤਬਦੀਲੀਆਂ ਲਾਗੂ ਨਹੀਂ ਕਰਦਾ।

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

### 2. ਲਾਗਤ ਨਿਗਰਾਨੀ ਅਤੇ ਬਜਟ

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

ਉਦਾਹਰਨ ਵਾਲੇ ਪ੍ਰਾਪਤਕਰਤਿਆਂ ਨੂੰ ਬਦਲੋ ਅਤੇ ਸਕੋਪ ਜਾਂਚੋ/ਇਜਾਜ਼ਤਾਂ ਵੀ ਜਾਂਚੋ। ਬਜਟ ਅਲਰਟ ਦੇਰੀ ਨਾਲ ਮਿਲਣ ਵਾਲਾ ਬਿਲਿੰਗ ਡੇਟਾ ਵਰਤਦੇ ਹਨ ਅਤੇ ਖਰਚ ਦੀ ਸੀਮਾ ਲਾਗੂ ਨਹੀਂ ਕਰਦੇ।

### 3. ਟੋਕਨ ਵਰਤੋਂ ਅਨੁਕੂਲਨ

**OpenAI ਲਾਗਤ ਪ੍ਰਬੰਧਨ**:

ਇਹ ਸਿਰਫ਼ UI ਪ੍ਰੀਵਿਊ ਲਈ ਅੱਖਰ-ਆਧਾਰਿਤ ਅਨੁਮਾਨ ਹੈ, **ਨਾ ਕਿ** ਮਾਡਲ ਟੋਕਨ-ਸੀਮਾ ਵੈਲੀਡੇਟਰ। ਪ੍ਰੋਡਕਸ਼ਨ ਕੋਡ ਨੂੰ ਡਿਪਲੌਏ ਕੀਤੇ ਮਾਡਲ ਲਈ ਢੁਕਵਾਂ ਟੋਕਨਾਈਜ਼ਰ ਵਰਤਣਾ ਚਾਹੀਦਾ ਹੈ ਅਤੇ ਸਿਸਟਮ ਹਦਾਇਤਾਂ, ਟੂਲ ਸਕੀਮਾ, ਇਤਿਹਾਸ ਅਤੇ ਆਉਟਪੁੱਟ ਬਜਟ ਦਾ ਹਿਸਾਬ ਰੱਖਣਾ ਚਾਹੀਦਾ ਹੈ। ਬਹੁਤ ਵੱਡੇ ਵਰਤੋਂਕਾਰ ਸੁਨੇਹੇ ਨੂੰ ਚੁੱਪਚਾਪ ਕੱਟਣ ਦੀ ਬਜਾਏ ਰੱਦ ਕਰੋ।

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

## ਨਿਗਰਾਨੀ ਅਤੇ ਆਬਜ਼ਰਵੇਬਿਲਿਟੀ

### 1. ਵਿਆਪਕ Application Insights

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

### 2. AI-ਵਿਸ਼ੇਸ਼ ਨਿਗਰਾਨੀ

**AI ਮੈਟ੍ਰਿਕਸ ਲਈ ਕਸਟਮ ਡੈਸ਼ਬੋਰਡ**:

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

ਇਹ JSON ਐਪਲੀਕੇਸ਼ਨ ਦੁਆਰਾ ਪਰਿਭਾਸ਼ਿਤ ਇੱਕ ਰੂਪਰੇਖਾ ਹੈ, ਇੰਪੋਰਟ ਕਰਨ ਯੋਗ Azure ਪੋਰਟਲ ਡੈਸ਼ਬੋਰਡ ਸਕੀਮਾ ਨਹੀਂ। ਟੋਕਨ/ਲਾਗਤ ਕਵੈਰੀਆਂ ਲਈ ਤੁਹਾਡੀ ਐਪ ਨੂੰ ਉਹੀ ਕਸਟਮ ਮੈਟ੍ਰਿਕਸ ਭੇਜਣੇ ਪੈਣਗੇ; AZD ਇਨ੍ਹਾਂ ਨੂੰ ਨਹੀਂ ਬਣਾਉਂਦਾ। ਆਪਣੇ ਅਸਲ ਮਾਡਲ ਐਂਡਪੁਆਇੰਟ ਲਈ ਨਿਰਭਰਤਾ ਫਿਲਟਰ ਢਾਲੋ/ਸਪੈਨ ਨਾਮਾਂ ਲਈ ਵੀ।

### 3. ਸਿਹਤ ਜਾਂਚਾਂ ਅਤੇ ਅਪਟਾਈਮ ਨਿਗਰਾਨੀ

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

## ਆਫ਼ਤ ਤੋਂ ਰਿਕਵਰੀ ਅਤੇ ਉੱਚ ਉਪਲਬਧਤਾ

ਪਿਛਲਾ ਟੈਸਟ ਮੌਜੂਦਾ App Service `webApp` ਅਤੇ Application Insights ਸਰੋਤ ਮੰਨਦਾ ਹੈ। ਮਿਆਰੀ ਉਪਲਬਧਤਾ ਟੈਸਟਾਂ ਦਾ ਖਰਚਾ ਲੱਗਦਾ ਹੈ ਅਤੇ ਪਹੁੰਚਯੋਗ ਐਂਡਪੁਆਇੰਟ ਚਾਹੀਦਾ ਹੈ; ਸਿਰਫ਼ ਪ੍ਰਾਈਵੇਟ ਐਪਾਂ ਲਈ ਢੁਕਵਾਂ ਪ੍ਰਾਈਵੇਟ ਨਿਗਰਾਨੀ ਡਿਜ਼ਾਈਨ ਚਾਹੀਦਾ ਹੈ। URL ਪਿੰਗ ਟੈਸਟ ਅਪ੍ਰਚਲਿਤ ਹਨ; ਵਰਤੋ [ਮਿਆਰੀ ਉਪਲਬਧਤਾ ਟੈਸਟ](https://learn.microsoft.com/azure/azure-monitor/app/availability).

### 1. ਬਹੁ-ਖੇਤਰੀ ਡਿਪਲੌਇਮੈਂਟ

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

ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਸਰੋਤਾਂ ਦੇ ਟਿਕਾਣੇ ਨਹੀਂ ਚੁਣਦੇ। IaC ਨੂੰ ਵੱਖਰੇ ਖੇਤਰੀ ਹੋਸਟ ਪ੍ਰੋਵਿਜ਼ਨ ਕਰਨੇ ਚਾਹੀਦੇ ਹਨ ਅਤੇ ਹਰੇਕ ਸੇਵਾ ਨੂੰ `resourceName` ਜਾਂ `azd-service-name` ਟੈਗਾਂ ਨਾਲ ਬੰਨ੍ਹਣਾ ਚਾਹੀਦਾ ਹੈ। Traffic Manager ਉਦਾਹਰਨ ਇੱਕ **ਵੱਖਰੀ App Service ਟੋਪੋਲੋਜੀ ਹੈ** (`primaryAppService`/`secondaryAppService`), Container Apps ਘੋਸ਼ਣਾਵਾਂ ਲਈ ਰਾਊਟਿੰਗ ਨਹੀਂ। Container Apps ਲਈ ਢੁਕਵੇਂ ਢੰਗ ਨਾਲ ਕੌਂਫਿਗਰ ਕੀਤਾ ਬਾਹਰੀ ਐਂਡਪੁਆਇੰਟ/ਫਰੰਟ ਡੋਰ, TLS/ਕਸਟਮ-ਡੋਮੇਨ ਰਾਊਟਿੰਗ ਅਤੇ ਸਿਹਤ ਪ੍ਰੋਬ ਚਾਹੀਦੇ ਹਨ।

### 2. ਡੇਟਾ ਬੈਕਅੱਪ ਅਤੇ ਰਿਕਵਰੀ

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

ਇਕੱਲਾ ਵਾਲਟ ਕਿਸੇ ਚੀਜ਼ ਦਾ ਬੈਕਅੱਪ ਨਹੀਂ ਲੈਂਦਾ। ਕੌਂਫਿਗਰ ਕਰੋ **ਵਰਕਲੋਡ-ਵਿਸ਼ੇਸ਼ ਸਮਰਥਿਤ ਨੀਤੀ ਅਤੇ ਬੈਕਅੱਪ ਇੰਸਟੈਂਸ**, ਸਰੋਤ ਇਜਾਜ਼ਤਾਂ, ਰਿਟੈਨਸ਼ਨ ਅਤੇ ਰੀਸਟੋਰ ਟੈਸਟ, ਇਸ ਦੀ ਵਰਤੋਂ ਕਰਕੇ [Azure Backup ਸਹਾਇਤਾ ਮੈਟ੍ਰਿਕਸ](https://learn.microsoft.com/azure/backup/backup-support-matrix)। ਹੋਸਟ ਕੀਤੀਆਂ Azure OpenAI ਮਾਡਲ ਡਿਪਲੌਇਮੈਂਟਾਂ ਲਈ ਕੋਈ ਆਮ Azure Backup ਨੀਤੀ ਨਹੀਂ ਹੈ। ਬੁਨਿਆਦੀ ਢਾਂਚੇ/ਮਾਡਲ ਡਿਪਲੌਇਮੈਂਟ ਪਰਿਭਾਸ਼ਾਵਾਂ ਨੂੰ ਸਰੋਤ ਨਿਯੰਤਰਣ ਵਿੱਚ ਰੱਖੋ; ਅੱਪਲੋਡ ਕੀਤੇ ਦਸਤਾਵੇਜ਼ਾਂ, ਐਪਲੀਕੇਸ਼ਨ ਡੇਟਾ ਅਤੇ ਫਾਈਨ-ਟਿਊਨਿੰਗ ਆਰਟੀਫੈਕਟਾਂ ਨੂੰ ਹਰੇਕ ਸੰਬੰਧਿਤ ਸੇਵਾ ਦੀਆਂ ਸਮਰਥਿਤ ਬੈਕਅੱਪ/ਐਕਸਪੋਰਟ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਨਾਲ ਸੁਰੱਖਿਅਤ ਕਰੋ। RPO ਪਰਿਭਾਸ਼ਿਤ ਕਰੋ ਅਤੇ ਟੈਸਟ ਕਰੋ/RTO ਨੂੰ ਵੀ ਸਪੱਸ਼ਟ ਤੌਰ 'ਤੇ।

## DevOps ਅਤੇ CI/CD ਏਕੀਕਰਨ

### 1. GitHub Actions ਵਰਕਫਲੋ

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

ਇਹ ਵਰਕਫਲੋ ਦਾ **ਸਿਰਫ਼ ਟੈਸਟ ਵਾਲਾ ਹਿੱਸਾ** ਹੈ ਅਤੇ ਮੰਨਦਾ ਹੈ ਕਿ ਤੁਸੀਂ ਬਣਾਏ ਹਨ `requirements.txt`, `tests/`ਅਤੇ ਦੋਵੇਂ ਸੁਰੱਖਿਆ ਸਕ੍ਰਿਪਟਾਂ। ਪ੍ਰਮਾਣਿਤ OIDC ਪ੍ਰੋਵਿਜ਼ਨਿੰਗ/ਡਿਪਲੌਇਮੈਂਟ ਜੌਬ ਵੀ ਇੱਥੋਂ ਜੋੜੋ [CI/CD ਪਾਈਪਲਾਈਨ ਕੌਂਫਿਗਰੇਸ਼ਨ](#cicd-pipeline-configuration), ਇਸ ਨਾਲ `needs: test`, ਇੱਕ ਭਰੋਸੇਯੋਗ ਪੁਸ਼/ਮੈਨੁਅਲ ਟ੍ਰਿਗਰ ਅਤੇ ਸੁਰੱਖਿਅਤ GitHub ਵਾਤਾਵਰਣਾਂ ਨਾਲ। ਗੈਰ-ਭਰੋਸੇਯੋਗ ਪੁੱਲ-ਰਿਕਵੈਸਟ ਕੋਡ ਨੂੰ ਕਲਾਊਡ ਪ੍ਰਮਾਣ-ਪੱਤਰਾਂ ਨਾਲ ਡਿਪਲੌਏ ਨਾ ਕਰੋ। ਨਵੇਂ ਰਨਰ ਵਿੱਚ ਕੋਈ ਲੋਕਲ AZD ਵਾਤਾਵਰਣ ਚੁਣਿਆ ਨਹੀਂ ਹੁੰਦਾ; ਵਾਤਾਵਰਣ/ਸਬਸਕ੍ਰਿਪਸ਼ਨ/ਟਿਕਾਣਾ ਇਨਪੁੱਟ ਦਿਓ ਅਤੇ ਵਰਤੋ `azd auth login`, ਸਿਰਫ਼ `azure/login`.

### 2. ਬੁਨਿਆਦੀ ਢਾਂਚੇ ਦੀ ਵੈਲੀਡੇਸ਼ਨ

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

ਉਮੀਦ: ਜ਼ੀਰੋ ਐਗਜ਼ਿਟ ਅਤੇ ਪੂਰਾ ਹੋਣ ਦਾ ਸੁਨੇਹਾ ਸਿਰਫ਼ ਉਦੋਂ ਜਦੋਂ ਸਾਰੀਆਂ ਉਮੀਦ ਕੀਤੀਆਂ ਕਿਸਮਾਂ ਮੌਜੂਦ ਹੋਣ ਅਤੇ ਨਾਮਿਤ ਮਾਡਲ ਡਿਪਲੌਇਮੈਂਟ ਪ੍ਰੋਵਿਜ਼ਨ ਹੋਵੇ। ਇਹ ਇਨਵੈਂਟਰੀ/ਪ੍ਰੋਵਿਜ਼ਨਿੰਗ ਸਥਿਤੀ ਜਾਂਚਦਾ ਹੈ, **ਨਾ ਕਿ** ਸਰੋਤਾਂ ਦੀ ਸਿਹਤ, ਸਟੀਕ ਟੋਪੋਲੋਜੀ, RBAC, ਨੈੱਟਵਰਕ ਪਹੁੰਚ ਜਾਂ ਮਾਡਲ ਵਿਹਾਰ। ਉਮੀਦ ਕੀਤੀਆਂ ਕਿਸਮਾਂ ਨੂੰ ਆਪਣੀ ਆਰਕੀਟੈਕਚਰ ਮੁਤਾਬਕ ਢਾਲੋ, ਫਿਰ ਵੱਖਰਾ ਪ੍ਰਮਾਣਿਤ ਐਪਲੀਕੇਸ਼ਨ ਤਿਆਰੀ ਟੈਸਟ ਕਰੋ।

## ਪ੍ਰੋਡਕਸ਼ਨ ਤਿਆਰੀ ਜਾਂਚ-ਸੂਚੀ

### ਸੁਰੱਖਿਆ ✅
- [ ] ਸਾਰੀਆਂ ਸੇਵਾਵਾਂ ਪ੍ਰਬੰਧਿਤ ਪਛਾਣਾਂ ਵਰਤਦੀਆਂ ਹਨ
- [ ] ਸੀਕ੍ਰੇਟ Key Vault ਵਿੱਚ ਸਟੋਰ ਕੀਤੇ ਹਨ
- [ ] ਪ੍ਰਾਈਵੇਟ ਐਂਡਪੁਆਇੰਟ ਕੌਂਫਿਗਰ ਕੀਤੇ ਹਨ
- [ ] ਨੈੱਟਵਰਕ ਸੁਰੱਖਿਆ ਗਰੁੱਪ ਲਾਗੂ ਕੀਤੇ ਹਨ
- [ ] ਘੱਟੋ-ਘੱਟ ਅਧਿਕਾਰ ਨਾਲ RBAC
- [ ] ਜਨਤਕ ਐਂਡਪੁਆਇੰਟਾਂ 'ਤੇ WAF ਸਮਰੱਥ ਹੈ

### ਕਾਰਗੁਜ਼ਾਰੀ ✅
- [ ] ਆਟੋ-ਸਕੇਲਿੰਗ ਕੌਂਫਿਗਰ ਕੀਤੀ ਹੈ
- [ ] ਕੈਸ਼ਿੰਗ ਲਾਗੂ ਕੀਤੀ ਹੈ
- [ ] ਲੋਡ ਬੈਲੈਂਸਿੰਗ ਸੈੱਟ ਕੀਤੀ ਹੈ
- [ ] ਸਥਿਰ ਸਮੱਗਰੀ ਲਈ CDN
- [ ] ਡੇਟਾਬੇਸ ਕਨੈਕਸ਼ਨ ਪੂਲਿੰਗ
- [ ] ਟੋਕਨ ਵਰਤੋਂ ਅਨੁਕੂਲਨ

### ਨਿਗਰਾਨੀ ✅
- [ ] Application Insights ਕੌਂਫਿਗਰ ਕੀਤਾ ਹੈ
- [ ] ਕਸਟਮ ਮੈਟ੍ਰਿਕਸ ਪਰਿਭਾਸ਼ਿਤ ਕੀਤੇ ਹਨ
- [ ] ਅਲਰਟ ਨਿਯਮ ਸੈੱਟ ਕੀਤੇ ਹਨ
- [ ] ਡੈਸ਼ਬੋਰਡ ਬਣਾਇਆ ਹੈ
- [ ] ਸਿਹਤ ਜਾਂਚਾਂ ਲਾਗੂ ਕੀਤੀਆਂ ਹਨ
- [ ] ਲੌਗ ਰਿਟੈਨਸ਼ਨ ਨੀਤੀਆਂ

### ਭਰੋਸੇਯੋਗਤਾ ✅
- [ ] ਬਹੁ-ਖੇਤਰੀ ਡਿਪਲੌਇਮੈਂਟ
- [ ] ਬੈਕਅੱਪ ਅਤੇ ਰਿਕਵਰੀ ਯੋਜਨਾ
- [ ] ਸਰਕਟ ਬ੍ਰੇਕਰ ਲਾਗੂ ਕੀਤੇ ਹਨ
- [ ] ਮੁੜ-ਕੋਸ਼ਿਸ਼ ਨੀਤੀਆਂ ਕੌਂਫਿਗਰ ਕੀਤੀਆਂ ਹਨ
- [ ] ਸੁਚੱਜੀ ਢੰਗ ਨਾਲ ਸੇਵਾ ਘਟਾਉਣਾ
- [ ] ਸਿਹਤ ਜਾਂਚ ਐਂਡਪੁਆਇੰਟ

### ਲਾਗਤ ਪ੍ਰਬੰਧਨ ✅
- [ ] ਬਜਟ ਅਲਰਟ ਕੌਂਫਿਗਰ ਕੀਤੇ ਹਨ
- [ ] ਸਰੋਤਾਂ ਦਾ ਸਹੀ ਆਕਾਰ ਨਿਰਧਾਰਨ
- [ ] ਵਿਕਾਸ/ਟੈਸਟ ਛੋਟਾਂ ਲਾਗੂ ਕੀਤੀਆਂ ਹਨ
- [ ] ਰਾਖਵੇਂ ਇੰਸਟੈਂਸ ਖਰੀਦੇ ਹਨ
- [ ] ਲਾਗਤ ਨਿਗਰਾਨੀ ਡੈਸ਼ਬੋਰਡ
- [ ] ਨਿਯਮਤ ਲਾਗਤ ਸਮੀਖਿਆਵਾਂ

### ਪਾਲਣਾ ✅
- [ ] ਡੇਟਾ ਰੈਜ਼ੀਡੈਂਸੀ ਲੋੜਾਂ ਪੂਰੀਆਂ ਹਨ
- [ ] ਆਡਿਟ ਲੌਗਿੰਗ ਸਮਰੱਥ ਹੈ
- [ ] ਪਾਲਣਾ ਨੀਤੀਆਂ ਲਾਗੂ ਕੀਤੀਆਂ ਹਨ
- [ ] ਸੁਰੱਖਿਆ ਬੇਸਲਾਈਨਾਂ ਲਾਗੂ ਕੀਤੀਆਂ ਹਨ
- [ ] ਨਿਯਮਤ ਸੁਰੱਖਿਆ ਮੁਲਾਂਕਣ
- [ ] ਘਟਨਾ ਪ੍ਰਤੀਕਿਰਿਆ ਯੋਜਨਾ

## ਕਾਰਗੁਜ਼ਾਰੀ ਬੈਂਚਮਾਰਕ

### ਪ੍ਰੋਡਕਸ਼ਨ ਟੀਚਿਆਂ ਦੀਆਂ ਉਦਾਹਰਨਾਂ

ਇਹ ਆਪਸੀ ਸਹਿਮਤੀ ਅਤੇ ਲੋਡ-ਟੈਸਟ ਲਈ ਉਦਾਹਰਨ SLO ਹਨ, ਮਾਪੇ ਹੋਏ ਬੈਂਚਮਾਰਕ ਜਾਂ ਗਾਰੰਟੀਆਂ ਨਹੀਂ। ਜਵਾਬ ਦੀ ਲੇਟੈਂਸੀ ਮਾਡਲ/ਆਉਟਪੁੱਟ ਦੀ ਲੰਬਾਈ 'ਤੇ ਨਿਰਭਰ ਕਰਦੀ ਹੈ; ਮਹੀਨਾਵਾਰ ਟੋਕਨ ਖਰਚ ਟ੍ਰੈਫਿਕ ਅਤੇ ਕੀਮਤਾਂ 'ਤੇ ਨਿਰਭਰ ਕਰਦਾ ਹੈ, ਸਿਰਫ਼ ਟੋਕਨ ਗਿਣਤੀ 'ਤੇ ਨਹੀਂ।

| ਮੈਟ੍ਰਿਕ | ਟੀਚਾ | ਨਿਗਰਾਨੀ |
|--------|--------|------------|
| **ਜਵਾਬ ਸਮਾਂ** | < 2 ਸਕਿੰਟ | Application Insights |
| **ਉਪਲਬਧਤਾ** | 99.9% | ਅਪਟਾਈਮ ਨਿਗਰਾਨੀ |
| **ਗਲਤੀ ਦਰ** | < 0.1% | ਐਪਲੀਕੇਸ਼ਨ ਲੌਗ |
| **ਮਾਡਲ ਖਰਚ** | < $500/ਮਹੀਨਾ (ਉਦਾਹਰਨ ਬਜਟ) | ਲਾਗਤ ਪ੍ਰਬੰਧਨ |
| **ਇੱਕੋ ਸਮੇਂ ਵਰਤੋਂਕਾਰ** | 1000+ | ਲੋਡ ਟੈਸਟਿੰਗ |
| **ਰਿਕਵਰੀ ਸਮਾਂ** | < 1 ਘੰਟਾ | ਆਫ਼ਤ-ਰਿਕਵਰੀ ਟੈਸਟ |

### ਲੋਡ ਟੈਸਟਿੰਗ

ਹੇਠਾਂ ਲੋਡ-ਟੈਸਟ ਸਕ੍ਰਿਪਟ ਲਈ ਇੱਕ ਇੰਟਰਫੇਸ ਸਕੈਚ ਦਿੱਤਾ ਗਿਆ ਹੈ **ਤੁਹਾਨੂੰ ਲਾਗੂ ਕਰਨਾ ਲਾਜ਼ਮੀ ਹੈ**; ਇਹ ਰਿਪੋਜ਼ਟਰੀ ਮੁਹੱਈਆ ਨਹੀਂ ਕਰਦੀ `scripts/load_test.py`. ਚੁਣੇ ਹੋਏ ਲੋਡ-ਟੈਸਟ ਟੂਲ ਵਿੱਚ ਇਸਨੂੰ ਚਲਾਉਣ ਤੋਂ ਪਹਿਲਾਂ ਬੇਨਤੀ ਪੇਲੋਡ, ਪ੍ਰਮਾਣੀਕਰਨ, ਪ੍ਰਤੀਨਿਧੀ ਵਰਕਲੋਡ, ਪਰਸੈਂਟਾਈਲ ਲੇਟੈਂਸੀ/ਗ਼ਲਤੀ-ਜਾਂਚਾਂ ਅਤੇ ਖਰਚ ਦੀ ਹੱਦ ਪਰਿਭਾਸ਼ਿਤ ਕਰੋ:

```bash
# Load testing script for AI applications
python scripts/load_test.py \
  --endpoint https://your-ai-app.azurewebsites.net \
  --concurrent-users 100 \
  --duration 300 \
  --ramp-up 60
```

## 🤝 ਕਮਿਊਨਿਟੀ ਦੇ ਸਰਵੋਤਮ ਤਰੀਕੇ

Microsoft Foundry Discord ਕਮਿਊਨਿਟੀ ਦੇ ਫੀਡਬੈਕ ਦੇ ਆਧਾਰ 'ਤੇ:

### ਕਮਿਊਨਿਟੀ ਦੀਆਂ ਮੁੱਖ ਸਿਫ਼ਾਰਸ਼ਾਂ:

1. **ਛੋਟੇ ਪੱਧਰ ਤੋਂ ਸ਼ੁਰੂ ਕਰੋ, ਹੌਲੀ-ਹੌਲੀ ਵਧਾਓ**: ਬੁਨਿਆਦੀ SKU ਨਾਲ ਸ਼ੁਰੂਆਤ ਕਰੋ ਅਤੇ ਅਸਲ ਵਰਤੋਂ ਦੇ ਆਧਾਰ 'ਤੇ ਪੱਧਰ ਵਧਾਓ
2. **ਹਰ ਚੀਜ਼ ਦੀ ਨਿਗਰਾਨੀ ਕਰੋ**: ਪਹਿਲੇ ਦਿਨ ਤੋਂ ਹੀ ਵਿਆਪਕ ਨਿਗਰਾਨੀ ਸੈੱਟ ਅੱਪ ਕਰੋ
3. **ਸੁਰੱਖਿਆ ਸਵੈਚਾਲਿਤ ਕਰੋ**: ਇਕਸਾਰ ਸੁਰੱਖਿਆ ਲਈ ਬੁਨਿਆਦੀ ਢਾਂਚੇ ਨੂੰ ਕੋਡ ਵਜੋਂ ਵਰਤੋ
4. **ਪੂਰੀ ਤਰ੍ਹਾਂ ਟੈਸਟ ਕਰੋ**: ਆਪਣੀ ਪਾਈਪਲਾਈਨ ਵਿੱਚ AI-ਵਿਸ਼ੇਸ਼ ਟੈਸਟਿੰਗ ਸ਼ਾਮਲ ਕਰੋ
5. **ਖਰਚਾਂ ਦੀ ਯੋਜਨਾ ਬਣਾਓ**: ਟੋਕਨ ਦੀ ਵਰਤੋਂ ਦੀ ਨਿਗਰਾਨੀ ਕਰੋ ਅਤੇ ਸ਼ੁਰੂ ਵਿੱਚ ਹੀ ਬਜਟ ਅਲਰਟ ਸੈੱਟ ਕਰੋ

### ਬਚਣ ਯੋਗ ਆਮ ਗ਼ਲਤੀਆਂ:

- ❌ ਕੋਡ ਵਿੱਚ API ਕੁੰਜੀਆਂ ਹਾਰਡਕੋਡ ਕਰਨਾ
- ❌ ਢੁਕਵੀਂ ਨਿਗਰਾਨੀ ਸੈੱਟ ਅੱਪ ਨਾ ਕਰਨਾ
- ❌ ਖਰਚ ਅਨੁਕੂਲਨ ਨੂੰ ਨਜ਼ਰਅੰਦਾਜ਼ ਕਰਨਾ
- ❌ ਅਸਫਲਤਾ ਦੇ ਹਾਲਾਤਾਂ ਦੀ ਜਾਂਚ ਨਾ ਕਰਨਾ
- ❌ ਹੈਲਥ ਚੈੱਕਾਂ ਤੋਂ ਬਿਨਾਂ ਡਿਪਲੌਇ ਕਰਨਾ

## AZD AI CLI ਕਮਾਂਡਾਂ ਅਤੇ ਐਕਸਟੈਂਸ਼ਨਾਂ

AZD ਵਿੱਚ AI-ਵਿਸ਼ੇਸ਼ ਕਮਾਂਡਾਂ ਅਤੇ ਐਕਸਟੈਂਸ਼ਨਾਂ ਦਾ ਵਧਦਾ ਸੈੱਟ ਸ਼ਾਮਲ ਹੈ, ਜੋ ਉਤਪਾਦਨ AI ਵਰਕਫ਼ਲੋ ਨੂੰ ਸੁਚਾਰੂ ਬਣਾਉਂਦਾ ਹੈ। ਇਹ ਟੂਲ AI ਵਰਕਲੋਡਾਂ ਲਈ ਸਥਾਨਕ ਵਿਕਾਸ ਅਤੇ ਉਤਪਾਦਨ ਡਿਪਲੌਇਮੈਂਟ ਵਿਚਕਾਰਲਾ ਪਾੜਾ ਪੂਰਾ ਕਰਦੇ ਹਨ।

> **Foundry GA ਅੱਪਡੇਟ (2026-11-09):** ਇਹ `microsoft.foundry` ਬੰਡਲ ਪਹੁੰਚਿਆ **1.0 / ਆਮ ਉਪਲਬਧਤਾ** ਨੂੰ [5 ਨਵੰਬਰ, 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). ਇਸ ਵਰਕਫ਼ਲੋ ਲਈ **`azd >= 1.37.0`** ਵਰਤੋ। ਪਹਿਲਾਂ ਦੀ `azd 1.37.2`, agents beta.23, ਅਤੇ evaluations beta.2 ਦੀ ਸਮੀਖਿਆ ਮਾਈਗ੍ਰੇਸ਼ਨ ਇਤਿਹਾਸ ਵਜੋਂ ਹੇਠਾਂ ਰੱਖੀ ਗਈ ਹੈ, ਮੌਜੂਦਾ ਬੰਡਲ ਵਰਜਨ ਵਜੋਂ ਨਹੀਂ। ਇਹ ਦਸਤਾਵੇਜ਼ੀ/ਸਰੋਤ ਦੀ ਸਮੀਖਿਆ ਹੈ, ਲਾਈਵ ਡਿਪਲੌਇਮੈਂਟ ਦੀ ਪੁਸ਼ਟੀ ਜਾਂ ਇਹ ਦਾਅਵਾ ਨਹੀਂ ਕਿ ਹਰ ਵਿਕਲਪੀ ਐਕਸਟੈਂਸ਼ਨ, API ਜਾਂ ਪ੍ਰੀਵਿਊ ਵਿਸ਼ੇਸ਼ਤਾ GA ਹੈ।

### AI ਲਈ AZD ਐਕਸਟੈਂਸ਼ਨਾਂ

AI-ਵਿਸ਼ੇਸ਼ ਸਮਰੱਥਾਵਾਂ ਜੋੜਨ ਲਈ AZD ਐਕਸਟੈਂਸ਼ਨ ਸਿਸਟਮ ਵਰਤਦਾ ਹੈ। ਐਕਸਟੈਂਸ਼ਨਾਂ ਇੰਸਟਾਲ ਅਤੇ ਪ੍ਰਬੰਧਿਤ ਕਰੋ:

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

**ਉਪਲਬਧ AI ਐਕਸਟੈਂਸ਼ਨਾਂ:**

| ਐਕਸਟੈਂਸ਼ਨ | ਮਕਸਦ | ਸਥਿਤੀ |
|-----------|---------|--------|
| `microsoft.foundry` | ਹੇਠਾਂ ਦਿੱਤੀਆਂ ਸੱਤ ਮੁੱਖ ਐਕਸਟੈਂਸ਼ਨਾਂ ਇੰਸਟਾਲ ਕਰਨ ਵਾਲਾ ਮੈਟਾ-ਪੈਕੇਜ; ਇਸਦਾ ਆਪਣਾ ਕੋਈ ਕਮਾਂਡ ਸਮੂਹ ਨਹੀਂ | GA ਬੰਡਲ 1.0 |
| `azure.ai.agents` | `azd ai agent`: ਏਜੰਟ ਸੈੱਟਅੱਪ, ਸਥਾਨਕ ਐਗਜ਼ਿਕਿਊਸ਼ਨ ਅਤੇ ਓਪਰੇਸ਼ਨ | ਸ਼ਾਮਲ; ਸੁਤੰਤਰ ਤੌਰ 'ਤੇ ਵਰਜਨਬੱਧ |
| `azure.ai.connections` | `azd ai connection`: ਪ੍ਰੋਜੈਕਟ ਕਨੈਕਸ਼ਨ | ਸ਼ਾਮਲ; ਸੁਤੰਤਰ ਤੌਰ 'ਤੇ ਵਰਜਨਬੱਧ |
| `azure.ai.inspector` | `azd ai inspector`: ਸਥਾਨਕ Agent Inspector UI | ਸ਼ਾਮਲ; ਸੁਤੰਤਰ ਤੌਰ 'ਤੇ ਵਰਜਨਬੱਧ |
| `azure.ai.projects` | `azd ai project`: ਪ੍ਰੋਜੈਕਟ ਸਰੋਤ ਅਤੇ ਮਾਡਲ ਡਿਪਲੌਇਮੈਂਟ | ਸ਼ਾਮਲ; ਸੁਤੰਤਰ ਤੌਰ 'ਤੇ ਵਰਜਨਬੱਧ |
| `azure.ai.routines` | `azd ai routine`: ਸਮਾਂ-ਸਾਰਣੀਆਂ ਅਤੇ ਟ੍ਰਿਗਰ | ਸ਼ਾਮਲ; ਸੁਤੰਤਰ ਤੌਰ 'ਤੇ ਵਰਜਨਬੱਧ |
| `azure.ai.skills` | `azd ai skill`: ਮੁੜ ਵਰਤਣ ਯੋਗ ਵਿਹਾਰਕ ਦਿਸ਼ਾ-ਨਿਰਦੇਸ਼ | ਸ਼ਾਮਲ; ਸੁਤੰਤਰ ਤੌਰ 'ਤੇ ਵਰਜਨਬੱਧ |
| `azure.ai.toolboxes` | `azd ai toolbox`: ਵਰਜਨਬੱਧ ਟੂਲ ਸੰਗ੍ਰਹਿ | ਸ਼ਾਮਲ; ਸੁਤੰਤਰ ਤੌਰ 'ਤੇ ਵਰਜਨਬੱਧ |
| `azure.ai.evaluations` | ਮੁਲਾਂਕਣ ਡਾਟਾਸੈੱਟ, ਮੁਲਾਂਕਣਕਰਤਾ, ਮੁਲਾਂਕਣ ਸਮੂਹ ਅਤੇ ਰਨ | ਵੱਖਰੀ ਇੰਸਟਾਲੇਸ਼ਨ/ਰੀਲੀਜ਼ |
| `azure.ai.dataset` | ਡਾਟਾਸੈੱਟ ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਅਤੇ ਵਰਜਨਿੰਗ | ਵੱਖਰੀ ਇੰਸਟਾਲੇਸ਼ਨ/ਰੀਲੀਜ਼ |
| `azure.ai.finetune` | Foundry ਮਾਡਲ ਫ਼ਾਈਨ-ਟਿਊਨਿੰਗ | ਵੱਖਰੀ ਇੰਸਟਾਲੇਸ਼ਨ/ਰੀਲੀਜ਼ |
| `azure.ai.models` | Foundry ਕਸਟਮ ਮਾਡਲ | ਵੱਖਰੀ ਇੰਸਟਾਲੇਸ਼ਨ/ਰੀਲੀਜ਼ |

ਇੰਸਟਾਲ ਕਰਨਾ `azure.ai.agents` ਵੱਖਰੇ ਤੌਰ 'ਤੇ ਹਾਲੇ ਵੀ ਸਮਰਥਿਤ ਹੈ ਅਤੇ ਇਸ ਦੀਆਂ ਨਿਰਭਰਤਾਵਾਂ ਵੀ ਇੰਸਟਾਲ ਕਰਦਾ ਹੈ; GA ਵਰਕਫ਼ਲੋ ਲਈ ਕੋਰਸ ਦਾ ਡਿਫ਼ੌਲਟ ਬੰਡਲ ਹੈ। ਬੰਡਲ ਦਾ GA ਹੋਣਾ ਇਸਦੇ ਹਿੱਸਿਆਂ ਦੀਆਂ ਵਿਕਲਪੀ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਦੀ ਰੀਲੀਜ਼ ਸਥਿਤੀ ਦੀ ਸਰਬਵਿਆਪੀ ਗਾਰੰਟੀ ਨਹੀਂ ਹੈ। ਵੇਖੋ [ਐਕਸਟੈਂਸ਼ਨ ਪੈਕੇਜਿੰਗ ਅਤੇ ਪੁਸ਼ਟੀ](https://learn.microsoft.com/azure/foundry/agents/how-to/install-cli-foundry-extensions) ਅਤੇ ਵਰਤੋਂ ਤੋਂ ਪਹਿਲਾਂ ਇੰਸਟਾਲ ਕੀਤੀਆਂ ਕਮਾਂਡਾਂ ਦੀ ਮਦਦ ਜਾਂਚੋ।

> ਪਹਿਲਾਂ ਕੋਰ CLI ਨੂੰ ਇਸ ਨਾਲ ਅੱਪਗ੍ਰੇਡ ਕਰੋ `azd update` ਜਾਂ ਉਚਿਤ [ਇੰਸਟਾਲੇਸ਼ਨ/ਅੱਪਡੇਟ ਵਿਧੀ](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd), ਫਿਰ ਚਲਾਓ `azd ext upgrade microsoft.foundry`. ਲੋੜ ਅਨੁਸਾਰ ਵੱਖਰੇ ਤੌਰ 'ਤੇ ਇੰਸਟਾਲ ਕੀਤੇ evaluations ਨੂੰ ਇਸ ਨਾਲ ਅੱਪਡੇਟ ਕਰੋ `azd ext upgrade azure.ai.evaluations`. ਕੋਈ ਕੋਰ `azd upgrade` ਕਮਾਂਡ ਨਹੀਂ ਹੈ। ਉਤਪਾਦਨ ਆਟੋਮੇਸ਼ਨ ਵਿੱਚ ਸੁਤੰਤਰ ਤੌਰ 'ਤੇ ਵਰਜਨਬੱਧ ਐਕਸਟੈਂਸ਼ਨਾਂ ਨੂੰ ਦਰਜ ਕਰੋ ਅਤੇ ਸਮੀਖਿਆ ਕਰੋ; ਅੱਪਗ੍ਰੇਡ ਆਪਣੇ ਆਪ ਪੁਰਾਣੀ ਸੰਰਚਨਾ ਨੂੰ ਮਾਈਗ੍ਰੇਟ ਨਹੀਂ ਕਰਦਾ।

### ਹਾਲੀਆ ਰੀਲੀਜ਼ ਬਦਲਾਅ ਅਤੇ ਸੁਧਾਰ

| ਰੀਲੀਜ਼ | ਇਸ ਕੋਰਸ ਲਈ ਬਦਲਾਅ |
|---------|------------------------------|
| `microsoft.foundry` 1.0 GA (2026-11-05) | ਸੱਤ-ਐਕਸਟੈਂਸ਼ਨ ਬੰਡਲ ਨੂੰ ਡਿਫ਼ੌਲਟ ਰੱਖੋ, ਏਜੰਟ ਦੀਆਂ/ਡਿਪਲੌਇਮੈਂਟ ਸੈਟਿੰਗਾਂ ਇੱਥੇ ਰੱਖੋ `azure.yaml`, Agent Inspector ਨਾਲ ਸਥਾਨਕ ਜਾਂਚ ਕਰੋ ਅਤੇ ਰਿਮੋਟ Foundry ਬਿਲਡ ਲਈ ਕੋਡ ਅੱਪਲੋਡ ਕਰੋ। Evaluations ਵੱਖਰੇ ਤੌਰ 'ਤੇ ਇੰਸਟਾਲ ਕਰੋ ਅਤੇ CI ਰਨਰਾਂ 'ਤੇ ਲੋੜੀਂਦੀਆਂ ਐਕਸਟੈਂਸ਼ਨਾਂ ਦੁਬਾਰਾ ਇੰਸਟਾਲ ਕਰੋ। |
| `azd 1.37.0` | ਸਥਿਰ deployment-preview APIs ਜੋੜਦਾ ਹੈ ਅਤੇ ਐਕਸਟੈਂਸ਼ਨ ਸੰਪਾਦਨਾਂ ਵੱਲੋਂ ਗ਼ੈਰ-ਸੰਬੰਧਿਤ `azure.yaml` ਸੈਟਿੰਗਾਂ ਮੁੜ ਲਿਖਣ ਦੀ ਸਮੱਸਿਆ ਠੀਕ ਕਰਦਾ ਹੈ। |
| `azd 1.37.1` | ਐਕਸਟੈਂਸ਼ਨਾਂ ਵਿੱਚ Ctrl+C ਦਾ ਪ੍ਰਸਾਰ ਠੀਕ ਕਰਦਾ ਹੈ ਅਤੇ ਰੱਦ ਹੋਣ ਦੇ/ਟਾਈਮਆਉਟ ਨੂੰ ਆਮ ਅਸਫਲਤਾਵਾਂ ਤੋਂ ਵੱਖ ਕਰਦਾ ਹੈ। |
| `azd 1.37.2` | ਪ੍ਰੋਵਿਜ਼ਨਿੰਗ ਵੈਲੀਡੇਸ਼ਨ ਸੁਧਾਰਦਾ ਹੈ: ਗੰਭੀਰ ਚੇਤਾਵਨੀਆਂ ਦਾ ਡਿਫ਼ੌਲਟ **ਨਹੀਂ**, ਹੁੰਦਾ ਹੈ; ਬਿਨਾਂ ਨਿਗਰਾਨੀ ਵਾਲੇ ਰਨ ਵਿੱਚ ਪੁਸ਼ਟੀ ਨਾ ਹੋਣ 'ਤੇ ਅਸਫਲ ਹੋ ਜਾਂਦਾ ਹੈ ਅਤੇ ਰੱਦ ਕਰਨ 'ਤੇ ਪ੍ਰੋਵਿਜ਼ਨ ਤੋਂ ਬਾਅਦ ਦੇ ਹੁੱਕ ਛੱਡ ਦਿੰਦਾ ਹੈ। Deployment Stacks ਦੀ deny list ਵਿੱਚ ਅਣਸੁਲਝੇ ਵਾਤਾਵਰਣ ਮੁੱਲਾਂ ਦੀ ਸਮੱਸਿਆ ਵੀ ਠੀਕ ਕਰਦਾ ਹੈ, ਜਦੋਂ ਇਹ ਅਲਫ਼ਾ ਵਿਸ਼ੇਸ਼ਤਾ ਚਾਲੂ ਹੋਵੇ। |
| Agents `beta.22` | ਮੁਲਾਂਕਣ ਨੂੰ `azd ai eval`ਵੱਲ ਮਾਈਗ੍ਰੇਟ ਕਰਦਾ ਹੈ, ਅਨੁਕੂਲਨ ਨੂੰ GA v1 API ਵਿੱਚ ਬਦਲਦਾ ਹੈ, ਬਹੁਵਚਨ `toolboxes`ਲਾਜ਼ਮੀ ਕਰਦਾ ਹੈ, ਅਤੇ managed-harness, voice ਤੇ long-running ਪ੍ਰੀਵਿਊ ਲਈ ਵੱਖਰੇ opt-in ਰੱਖਦਾ ਹੈ। ਵਾਤਾਵਰਣ-ਵਿਸ਼ੇਸ਼ ਮਾਡਲ ਚੋਣ ਅਤੇ toolbox ਪ੍ਰਮਾਣੀਕਰਨ ਠੀਕ ਕਰਦਾ ਹੈ। |
| Agents `beta.23` | ਉਪਲਬਧ ਕਰਦਾ ਹੈ `init --harness`; A2A 0.3 ਦੇ ਜਵਾਬ ਆਉਟਪੁੱਟ, ਅਵੈਧ prompt-agent ਪਾਥ/ਬੁਨਿਆਦੀ ਢਾਂਚੇ ਦੀਆਂ ਪਰਤਾਂ ਵਿੱਚ ਮੋਡੀਊਲ, ਸਰਗਰਮੀ-ਟਾਈਮਆਉਟ ਨਿਦਾਨ ਅਤੇ ਬਰਕਰਾਰ ਰਹਿੰਦੀਆਂ ਡਿਵੈਲਪਰ RBAC ਚੇਤਾਵਨੀਆਂ ਠੀਕ ਕਰਦਾ ਹੈ। |
| Evaluations `beta.2` | camelCase ਮੁਲਾਂਕਣ ਸੰਰਚਨਾ ਲਾਜ਼ਮੀ ਕਰਦਾ ਹੈ, ਸਥਿਰ/ਸਿਮੂਲੇਟ ਕੀਤੀ ਗੱਲਬਾਤ ਲਿਖਣ ਅਤੇ ਸਪਸ਼ਟ ਸਥਾਨਕ-ਫ਼ਾਈਲ ਸਰੋਤ ਜੋੜਦਾ ਹੈ, ਅਤੇ ਡਾਟਾਸੈੱਟ ਪਛਾਣ/ਵਰਜਨ ਹੈਂਡਲਿੰਗ, ਕੁਆਲਿਟੀ-ਗੇਟ ਗਿਣਤੀਆਂ ਅਤੇ ਅਸਫਲ ਰਨ ਦੇ ਨਿਦਾਨ ਠੀਕ ਕਰਦਾ ਹੈ। |

ਏਜੰਟ ਐਕਟੀਵੇਸ਼ਨ ਟਾਈਮਆਉਟ **ਨਹੀਂ** ਡਿਪਲੌਇਮੈਂਟ ਦੀ ਅਸਫਲਤਾ ਸਾਬਤ ਕਰਦਾ: ਦੁਬਾਰਾ ਕੋਸ਼ਿਸ਼ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਕੋਸ਼ਿਸ਼ ਕੀਤੇ ਵਰਜਨ ਅਤੇ ਉਸਦੀ ਸਥਿਤੀ ਦੀ ਜਾਂਚ ਕਰੋ। ਪ੍ਰੋਵਿਜ਼ਨਿੰਗ ਸਫਲ ਹੋਣ 'ਤੇ ਵੀ ਡਿਵੈਲਪਰ RBAC ਚੇਤਾਵਨੀਆਂ ਰਹਿ ਸਕਦੀਆਂ ਹਨ; ਉਸ ਡਿਵੈਲਪਰ ਵਜੋਂ ਕਾਰਵਾਈ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਗੁੰਮ ਪਹੁੰਚ ਦਾ ਹੱਲ ਕਰੋ।

ਉੱਪਰਲੀਆਂ ਬੀਟਾ ਕਤਾਰਾਂ ਪਹਿਲਾਂ ਦੇ ਸੁਧਾਰਾਂ ਅਤੇ ਮਾਈਗ੍ਰੇਸ਼ਨ ਹੱਦਾਂ ਦਾ ਵੇਰਵਾ ਦਿੰਦੀਆਂ ਹਨ, ਨਵੇਂ ਪ੍ਰੋਜੈਕਟਾਂ ਨੂੰ ਉਹਨਾਂ ਵਰਜਨਾਂ 'ਤੇ ਪਿੰਨ ਕਰਨ ਦੀ ਲੋੜ ਨਹੀਂ।

ਸਰੋਤ: [Foundry GA ਐਲਾਨ](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/), [AZD ਰੀਲੀਜ਼ਾਂ](https://github.com/Azure/azure-dev/releases), [agents beta.23 ਰੀਲੀਜ਼](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.23), [agents beta.22 ਮਾਈਗ੍ਰੇਸ਼ਨ](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-agents_1.0.0-beta.22), ਅਤੇ [evaluations beta.2 ਰੀਲੀਜ਼](https://github.com/Azure/azure-dev/releases/tag/azd-ext-azure-ai-evaluations_1.0.0-beta.2).

**ਬੰਡਲ ਵਿੱਚ ਸ਼ਾਮਲ `skills` ਅਤੇ `connections` ਐਕਸਟੈਂਸ਼ਨਾਂ ਕੀ ਹਨ?**

ਇਹ ਕੋਰ ਬੰਡਲ ਨਾਲ ਇੰਸਟਾਲ ਹੁੰਦੀਆਂ ਹਨ, ਪਰ ਵੱਖ-ਵੱਖ ਮਕਸਦਾਂ ਲਈ ਹਨ:

- **`azure.ai.skills`** — ਇੱਕ **ਸਕਿੱਲ** ਏਜੰਟਾਂ ਲਈ ਮੁੜ ਵਰਤਣ ਯੋਗ ਵਿਹਾਰਕ ਦਿਸ਼ਾ-ਨਿਰਦੇਸ਼ਾਂ ਦਾ ਪੈਕੇਜ ਹੈ। ਸਮੀਖਿਆ ਕੀਤੀਆਂ ਹਦਾਇਤਾਂ ਦੀ ਨਕਲ ਕਰਨ ਦੀ ਥਾਂ ਉਹਨਾਂ ਨੂੰ ਏਜੰਟਾਂ ਵਿੱਚ ਸਾਂਝਾ ਕਰੋ। ਸਕਿੱਲ ਆਪਣੇ ਆਪ ਕੋਈ ਟੂਲ ਲਾਗੂ ਨਹੀਂ ਕਰਦੀ ਜਾਂ ਡਾਟੇ ਤੱਕ ਪਹੁੰਚ ਨਹੀਂ ਦਿੰਦੀ; ਟੂਲ ਚਲਾਉਣ ਲਈ toolboxes ਅਤੇ ਐਪਲੀਕੇਸ਼ਨ ਕੋਡ ਵਰਤੋ।
- **`azure.ai.connections`** — ਇੱਕ **ਕਨੈਕਸ਼ਨ** ਤੁਹਾਡੇ Foundry ਪ੍ਰੋਜੈਕਟ ਤੋਂ ਕਿਸੇ ਬਾਹਰੀ ਸਰੋਤ ਤੱਕ ਪ੍ਰਬੰਧਿਤ ਲਿੰਕ ਹੁੰਦਾ ਹੈ, ਜਿਸਦੀ ਤੁਹਾਡੇ ਏਜੰਟਾਂ ਨੂੰ ਲੋੜ ਹੁੰਦੀ ਹੈ—ਜਿਵੇਂ ਡਾਟਾ ਸਰੋਤ (ਜਿਵੇਂ Azure AI Search), ਕੋਈ ਟੂਲ ਐਂਡਪੌਇੰਟ ਜਾਂ ਹੋਰ ਸੇਵਾ। ਕਨੈਕਸ਼ਨ ਕੇਂਦਰੀਕ੍ਰਿਤ ਕਰਦੇ ਹਨ *ਕਿੱਥੇ* ਅਤੇ *ਕਿਵੇਂ* ਏਜੰਟ ਡਾਟੇ ਤੱਕ ਪਹੁੰਚਦੇ ਹਨ, ਤਾਂ ਜੋ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਅਤੇ ਐਂਡਪੌਇੰਟ ਕੋਡ ਵਿੱਚ ਖਿੰਡੇ ਹੋਣ ਦੀ ਬਜਾਏ ਇੱਕ ਨਿਯੰਤਰਿਤ ਥਾਂ 'ਤੇ ਰਹਿਣ।

ਆਪਣਾ ਪਹਿਲਾ ਏਜੰਟ ਡਿਪਲੌਇ ਕਰਨ ਲਈ ਹਰ ਬੰਡਲ ਸਮਰੱਥਾ ਦੀ ਸੰਰਚਨਾ ਕਰਨੀ ਲਾਜ਼ਮੀ ਨਹੀਂ। ਜਦੋਂ ਏਜੰਟ ਵਿਹਾਰਕ ਦਿਸ਼ਾ-ਨਿਰਦੇਸ਼ ਸਾਂਝੇ ਕਰਦੇ ਹੋਣ ਤਾਂ skills ਵਰਤੋ, ਅਤੇ ਜਦੋਂ ਉਹ ਬਾਹਰੀ ਸਰੋਤ ਸਾਂਝੇ ਕਰਦੇ ਹੋਣ ਤਾਂ connections ਵਰਤੋ।

### Agent ਪ੍ਰੋਜੈਕਟਾਂ ਦੀ ਸ਼ੁਰੂਆਤ `azd ai agent init`

ਇਹ `azd ai agent init` ਕਮਾਂਡ Microsoft Foundry agent ਪ੍ਰੋਜੈਕਟ ਦਾ ਢਾਂਚਾ ਤਿਆਰ ਕਰਦੀ ਹੈ। Python 3.13+ ਅਤੇ ਮੌਜੂਦਾ uv ਨਾਲ ਚੱਲਣਯੋਗ ਕੋਡ-ਡਿਪਲੌਇਮੈਂਟ ਉਦਾਹਰਨ ਲਈ ਇਹ ਗਾਈਡ ਵੇਖੋ [GA hosted-agent ਵਾਕਥਰੂ](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga). ਹੇਠਾਂ ਦਿੱਤੀਆਂ ਕਮਾਂਡਾਂ ਇਸ ਦੀ ਬਜਾਏ ਅਪਣਾਉਣ ਦਾ ਤਰੀਕਾ ਦਿਖਾਉਂਦੀਆਂ ਹਨ **ਤੁਹਾਡਾ ਆਪਣਾ** ਮੌਜੂਦਾ `azure.yaml` ਪ੍ਰੋਜੈਕਟ ਟੈਂਪਲੇਟ; ਇਸ ਕੋਰਸ ਵਿੱਚ ਨਾਮ ਦਿੱਤਾ ਸਥਾਨਕ ਟੈਂਪਲੇਟ ਸ਼ਾਮਲ ਨਹੀਂ ਹੈ:

```bash
# Initialize a new agent project from a local project template
azd ai agent init --template ./templates/support-agent/azure.yaml

# Initialize and target a specific Foundry project
azd ai agent init --template ./templates/support-agent/azure.yaml --project-id <foundry-project-id>

# Adopt the template into a different directory
azd ai agent init --template ./templates/support-agent/azure.yaml --src ./agents/my-agent
```

**ਮੁੱਖ ਫ਼ਲੈਗ:**

| ਫ਼ਲੈਗ | ਵੇਰਵਾ |
|------|-------------|
| `-t, --template` | ਕਿਸੇ `azure.yaml` ਪ੍ਰੋਜੈਕਟ ਦਸਤਾਵੇਜ਼ ਦਾ ਪਾਥ ਜਾਂ ਸਮਰਥਿਤ GitHub URI |
| `-p, --project-id` | ਤੁਹਾਡੇ azd ਵਾਤਾਵਰਣ ਲਈ ਮੌਜੂਦਾ Microsoft Foundry Project ID |
| `-s, --src` | ਤਿਆਰ ਕੀਤੇ ਏਜੰਟਾਂ ਲਈ ਸਰੋਤ ਡਾਇਰੈਕਟਰੀ, ਜਾਂ ਪ੍ਰੋਜੈਕਟ ਅਪਣਾਉਂਦੇ ਸਮੇਂ ਟਾਰਗੇਟ ਡਾਇਰੈਕਟਰੀ |
| `--deploy-mode code` | ਸਥਾਨਕ ਕੰਟੇਨਰ ਬਣਾਉਣ ਦੀ ਬਜਾਏ ਰਿਮੋਟ Foundry ਬਿਲਡ ਲਈ ਸਰੋਤ ਅੱਪਲੋਡ ਕਰੋ |
| `--model-deployment` | ਸ਼ੁਰੂਆਤ ਦੌਰਾਨ ਮੌਜੂਦਾ ਨਾਮਜ਼ਦ ਮਾਡਲ ਡਿਪਲੌਇਮੈਂਟ ਮੁੜ ਵਰਤੋ |
| `--kind` | ਇੱਕ `hosted`, `prompt`ਜਾਂ ਪ੍ਰੀਵਿਊ `prompt-voice` ਏਜੰਟ ਸ਼ੁਰੂ ਕਰੋ |
| `--harness` | ਲਈ ਵਿਕਲਪੀ ਐਗਜ਼ਿਕਿਊਸ਼ਨ ਹਾਰਨੈੱਸ `--kind prompt`; ਇਸ ਲਈ ਪ੍ਰੀਵਿਊ opt-in ਲਾਜ਼ਮੀ ਹੈ |
| `-e, --environment` | ਵਰਤਣ ਲਈ azd ਵਾਤਾਵਰਣ |

`--manifest`/`-m` ਇੱਕ ਪੁਰਾਣਾ alias ਹੈ `--template`/`-t`; ਫ਼ਲੈਗ ਦਾ ਨਾਮ ਬਦਲਣ ਨਾਲ ਪੁਰਾਣਾ ਮੈਨੀਫੈਸਟ ਮੌਜੂਦਾ ਪ੍ਰੋਜੈਕਟ ਦਸਤਾਵੇਜ਼ ਵਿੱਚ ਤਬਦੀਲ ਨਹੀਂ ਹੁੰਦਾ। `--host containerapp` ਮੌਜੂਦਾ agent-init ਫ਼ਲੈਗ ਨਹੀਂ ਹੈ। ਆਮ Container Apps ਐਪਲੀਕੇਸ਼ਨ ਲਈ, ਇਸ ਨਾਲ `azd init --template` ਵਰਤੋ, ਜਿਸ ਟੈਂਪਲੇਟ ਵਿੱਚ `host: containerapp`.

ਮੌਜੂਦਾ ਪ੍ਰੋਜੈਕਟ ਵਿੱਚ ਬਿਲਕੁਲ ਇੱਕ `azure.ai.project` ਸੇਵਾ ਹੋਣ 'ਤੇ, `azd ai agent add support-agent --file ./agents/support-agent.yaml` ਪ੍ਰੋਵਿਜ਼ਨਿੰਗ ਜਾਂ ਡਿਪਲੌਇਮੈਂਟ ਕੀਤੇ ਬਿਨਾਂ ਸਿੱਧੀ agent ਪਰਿਭਾਸ਼ਾ ਜੋੜਦਾ ਜਾਂ ਅੱਪਡੇਟ ਕਰਦਾ ਹੈ। ਰਨਟਾਈਮ ਕਮਾਂਡਾਂ ਪੁਰਾਣੀਆਂ ਅਸਪਸ਼ਟ `agent.yaml`/AgentManifest ਅਤੇ nested service `config:` ਪਰਿਭਾਸ਼ਾਵਾਂ ਨੂੰ ਰੱਦ ਕਰਦੀਆਂ ਹਨ; ਉਹਨਾਂ ਨੂੰ ਮੌਜੂਦਾ `azure.ai.agent` ਸੇਵਾ ਵਿੱਚ ਮਾਈਗ੍ਰੇਟ ਕਰੋ। ਜਦੋਂ init ਕੋਈ `cd` ਅਗਲਾ ਕਦਮ ਦਿਖਾਏ, ਤਾਂ ਇਸਨੂੰ ਚਲਾਓ `azd up`: init ਤੁਹਾਡੀ shell ਡਾਇਰੈਕਟਰੀ ਨਹੀਂ ਬਦਲਦਾ।

**ਉਤਪਾਦਨ ਲਈ ਸੁਝਾਅ**: ਵਰਤੋ `--project-id` ਮੌਜੂਦਾ Foundry ਪ੍ਰੋਜੈਕਟ ਨਾਲ ਸਿੱਧਾ ਜੁੜਨ ਲਈ, ਤਾਂ ਜੋ ਤੁਹਾਡਾ agent ਕੋਡ ਅਤੇ ਕਲਾਉਡ ਸਰੋਤ ਸ਼ੁਰੂ ਤੋਂ ਹੀ ਜੁੜੇ ਰਹਿਣ।

#### ਵਿਕਲਪੀ ਪ੍ਰੀਵਿਊ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ

Managed harness, voice ਅਤੇ long-running invocation ਮੂਲ ਰੂਪ ਵਿੱਚ ਵੱਖ-ਵੱਖ ਬੰਦ ਹੁੰਦੇ ਹਨ। ਲੋੜੀਂਦੀ ਵਿਸ਼ੇਸ਼ਤਾ ਲਈ ਹੀ ਇਸ ਵਿੱਚ ਸੰਬੰਧਿਤ ਸਵਿੱਚ ਸੈੱਟ ਕਰੋ **shell/CI ਪ੍ਰਕਿਰਿਆ ਦੇ ਵਾਤਾਵਰਣ ਵਿੱਚ**, ਇਸ ਨਾਲ ਨਹੀਂ `azd env set`:

| ਵਿਸ਼ੇਸ਼ਤਾ | ਪ੍ਰਕਿਰਿਆ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ |
|---------|------------------------------|
| Managed harness (`init --kind prompt --harness ...`) | `AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` |
| Voice (`init --kind prompt-voice`) | `AZD_ALPHA_ENABLE_AGENTS_VOICE=true` |
| ਲੰਬੇ ਸਮੇਂ ਤੱਕ ਚੱਲਣ ਵਾਲੀ invocation | `AZD_ALPHA_ENABLE_AGENTS_LONG_RUNNING=true` |

ਉਦਾਹਰਨ ਵਜੋਂ, ਵਰਤੋ `export AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS=true` Bash ਵਿੱਚ ਜਾਂ `$env:AZD_ALPHA_ENABLE_AGENTS_MANAGED_HARNESS = "true"` ਸੰਬੰਧਿਤ ਕਮਾਂਡ ਚਲਾਉਣ ਤੋਂ ਪਹਿਲਾਂ PowerShell ਵਿੱਚ। ਇੱਕ ਸਵਿੱਚ ਹੋਰ ਸਵਿੱਚਾਂ ਨੂੰ ਚਾਲੂ ਨਹੀਂ ਕਰਦਾ। ਵੇਖੋ [ਜਾਰੀ ਕੀਤਾ agents README](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/README.md) ਸਾਰੇ ਪ੍ਰੀਵਿਊ ਸਵਿੱਚਾਂ ਅਤੇ ਸੀਮਾਵਾਂ ਲਈ।

### Agent ਜੀਵਨ-ਚੱਕਰ ਦਾ ਪ੍ਰਬੰਧਨ

ਬੰਡਲ ਦੀ `azure.ai.agents` ਐਕਸਟੈਂਸ਼ਨ ਸਥਾਨਕ ਟੈਸਟਿੰਗ ਅਤੇ ਡਿਪਲੌਇ ਕੀਤੇ ਏਜੰਟਾਂ ਦੇ ਓਪਰੇਸ਼ਨਾਂ ਨੂੰ ਸਮਰਥਨ ਦਿੰਦੀ ਹੈ। ਗੁਣਵੱਤਾ ਮਾਪਣ ਲਈ `azure.ai.evaluations` ਵੱਖਰੇ ਤੌਰ 'ਤੇ ਇੰਸਟਾਲ ਕਰੋ:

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

**ਇੱਕ ਨਜ਼ਰ ਵਿੱਚ ਜੀਵਨ-ਚੱਕਰ:**

| ਪੜਾਅ | ਕਮਾਂਡ | ਉਤਪਾਦਨ ਵਿੱਚ ਵਰਤੋਂ |
|-------|---------|----------------|
| ਸਥਾਨਕ ਟੈਸਟ | `azd ai agent run`, ਫਿਰ `azd ai agent invoke --local "Test prompt"` | ਡਿਪਲੌਇਮੈਂਟ ਤੋਂ ਪਹਿਲਾਂ ਬੇਨਤੀਆਂ ਅਤੇ ਜਵਾਬਾਂ ਦੀ ਜਾਂਚ ਕਰੋ; Azure ਮਾਡਲ ਕਾਲਾਂ ਲਈ ਹਾਲੇ ਵੀ ਖਰਚ ਲੱਗਦਾ ਹੈ |
| ਡਿਪਲੌਇ ਕਰੋ | `azd deploy` | ਕੋਡ ਮੋਡ ਵਿੱਚ, ਅੱਪਲੋਡ ਕੀਤੇ ਸਰੋਤ ਨੂੰ Foundry ਵਿੱਚ ਰਿਮੋਟ ਤੌਰ 'ਤੇ ਬਣਾਓ |
| ਟੈਸਟ ਕਰੋ | `azd ai agent invoke` | ਰੀਲੀਜ਼ ਤੋਂ ਪਹਿਲਾਂ ਜਵਾਬਾਂ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ ਅਤੇ ਲੇਟੈਂਸੀ ਮਾਪੋ |
| ਨਿਦਾਨ ਕਰੋ | `azd ai agent doctor`, `azd ai agent monitor --follow` | ਸੈੱਟਅੱਪ ਦੀ ਜਾਂਚ ਕਰੋ/ਅਨੁਮਤੀਆਂ ਅਤੇ ਏਜੰਟ ਲੌਗ ਸਟ੍ਰੀਮ ਕਰੋ |
| ਜਾਂਚੋ | `azd ai agent endpoint show` | ਐਂਡਪੌਇੰਟ ਪ੍ਰਮਾਣੀਕਰਨ/ਸੰਰਚਨਾ ਦੀ ਸਮੀਖਿਆ ਕਰੋ; ਤੋੜ-ਫੋੜ ਕਰਨ ਵਾਲੇ ਬਦਲਾਅ ਛੇਤੀ ਪਛਾਣੋ |
| ਮਾਪੋ | `azd ai eval init`, `generate`, `run start` | ਦੁਹਰਾਏ ਜਾ ਸਕਣ ਵਾਲੇ ਮੁਲਾਂਕਣ ਪਰਿਭਾਸ਼ਿਤ ਕਰੋ, ਡਿਪਲੌਇ ਕਰੋ ਅਤੇ ਚਲਾਓ |
| ਸੁਧਾਰੋ | `azd ai agent optimize --eval <evaluation-name> --optimize-model <optimizer-deployment>` | ਏਜੰਟ ਨੂੰ ਅਨੁਕੂਲ ਬਣਾਉਣ ਲਈ ਅਨੁਕੂਲ ਮੁਲਾਂਕਣ ਮੁੜ ਵਰਤੋ |
| ਮੁੜ ਪ੍ਰਾਪਤ ਕਰੋ | `azd ai agent code download` | ਆਡਿਟ ਲਈ ਬਿਲਕੁਲ ਉਹੀ ਡਿਪਲੌਇ ਕੀਤਾ ਸਰੋਤ ਮੁੜ ਪ੍ਰਾਪਤ ਕਰੋ/ਰੋਲਬੈਕ |
| ਰਿਟਾਇਰ ਕਰੋ | `azd ai agent delete --force` | ਏਜੰਟ ਅਤੇ ਇਸਦੇ ਵਰਜਨਾਂ ਨੂੰ ਸਾਫ਼-ਸੁਥਰੇ ਢੰਗ ਨਾਲ ਹਟਾਓ |

> ਚਲਾਓ `azd ai agent --help` ਆਪਣੇ ਇੰਸਟਾਲ ਕੀਤੇ ਵਰਜਨ ਵਿੱਚ ਕਮਾਂਡਾਂ ਦੀ ਜਾਂਚ ਕਰਨ ਲਈ। ਬੰਡਲ GA ਹੈ; ਸੁਤੰਤਰ ਤੌਰ 'ਤੇ ਨਿਯੰਤਰਿਤ ਪ੍ਰੀਵਿਊ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਲਈ ਹਾਲੇ ਵੀ opt-in ਲੋੜੀਂਦਾ ਹੈ। ਸਫ਼ਾਈ ਤੋਂ ਪਹਿਲਾਂ, agent ਮਿਟਾਉਣ ਅਤੇ project ਮਿਟਾਉਣ ਵਿਚਕਾਰ ਫ਼ਰਕ ਸਮਝੋ: `azd down` ਨਵੇਂ ਬਣਾਏ ਪ੍ਰੋਜੈਕਟ ਦਾ resource group ਮਿਟਾਉਂਦਾ ਹੈ, ਪਰ ਮੁੜ ਵਰਤੇ ਪ੍ਰੋਜੈਕਟ ਦੇ ਸਰੋਤ ਜਿਉਂ ਦੇ ਤਿਉਂ ਰੱਖਦਾ ਹੈ। ਵੇਖੋ [ਸਫ਼ਾਈ ਲਈ ਦਿਸ਼ਾ-ਨਿਰਦੇਸ਼](../chapter-02-ai-development/microsoft-foundry-integration.md#7-clean-up-deliberately).

`endpoint show` hosted, prompt ਅਤੇ voice ਏਜੰਟਾਂ ਨੂੰ ਸਮਰਥਨ ਦਿੰਦਾ ਹੈ, ਪਰ ਐਂਡਪੌਇੰਟ ਅੱਪਡੇਟ ਸਿਰਫ਼ hosted ਏਜੰਟਾਂ ਲਈ ਹਨ; workflow ਏਜੰਟ ਸਮਰਥਿਤ ਨਹੀਂ ਹਨ। ਕੋਡ ਡਾਊਨਲੋਡ ਅਤੇ ਉੱਪਰ ਦਿੱਤੀ hosted-agent ਰਿਟਾਇਰਮੈਂਟ ਉਦਾਹਰਨ ਹਰ ਕਿਸਮ ਦੇ ਏਜੰਟ ਲਈ ਆਮ ਕਾਰਵਾਈਆਂ ਨਹੀਂ ਹਨ।

#### ਮੁਲਾਂਕਣ ਮਾਈਗ੍ਰੇਸ਼ਨ ਅਤੇ ਗੁਣਵੱਤਾ ਜਾਂਚਾਂ

agents **1.0.0-beta.22 (2026-10-23)**, ਪੁਰਾਣੀਆਂ `azd ai agent eval` ਕਮਾਂਡਾਂ ਪਹਿਲਾਂ ਵਾਲੇ ਮੁਲਾਂਕਣ ਵਰਕਫ਼ਲੋ ਦੀ ਬਜਾਏ ਮਾਈਗ੍ਰੇਸ਼ਨ ਲਈ ਦਿਸ਼ਾ-ਨਿਰਦੇਸ਼ ਦਿੰਦੀਆਂ ਹਨ। ਪੁਰਾਣੀਆਂ `eval generate --dataset ...` ਉਦਾਹਰਨਾਂ ਦੀ ਨਕਲ ਨਾ ਕਰੋ: ਮੁਲਾਂਕਣ ਹੁਣ ਇਸਦੇ ਅਧੀਨ ਹੈ **`azd ai eval`**.

ਇੱਕ ਸ਼ੁਰੂ ਕੀਤੇ agent ਪ੍ਰੋਜੈਕਟ ਵਿੱਚ, ਇਸ ਨਾਲ ਪ੍ਰਮਾਣੀਕਰਨ ਕਰੋ `azd auth login`, ਚੁਣੇ ਵਾਤਾਵਰਨ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ/Foundry ਪ੍ਰੋਜੈਕਟ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ, ਅਤੇ ਇੰਸਟਾਲ ਕਰੋ `azure.ai.evaluations`। ਮਾਡਲ-ਆਧਾਰਿਤ ਸਕੋਰਿੰਗ ਲਈ judge ਮਾਡਲ ਦੀ ਡਿਪਲੋਇਮੈਂਟ ਲੋੜੀਂਦੀ ਹੈ; ਜਨਰੇਸ਼ਨ ਅਤੇ ਗੱਲਬਾਤ ਸਿਮੂਲੇਸ਼ਨ ਲਈ ਵੱਖਰੇ ਮਾਡਲ ਚੁਣਨੇ ਪੈ ਸਕਦੇ ਹਨ ਅਤੇ ਵਾਧੂ ਖਰਚੇ ਲੱਗ ਸਕਦੇ ਹਨ।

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

GA ਐਲਾਨ ਦੀ ਉਦਾਹਰਨ ਲਈ, ਚੁਣੋ **Dataset and evaluator** ਅਤੇ **Turn** ਜਨਰੇਸ਼ਨ ਦੌਰਾਨ, ਫਿਰ ਸ਼ੁਰੂਆਤ ਵੇਲੇ ਉਹ ਸਮੀਖਿਆ ਕੀਤੇ assets ਅਤੇ ਇੱਕ judge ਮਾਡਲ ਚੁਣੋ। ਇਹ ਮੰਨਣ ਦੀ ਬਜਾਏ ਕਿ ਤਿਆਰ ਕੀਤੇ assets ਪਹਿਲਾਂ ਹੀ ਰਜਿਸਟਰ ਹਨ, ਪ੍ਰਿੰਟ ਕੀਤੇ ਅਗਲੇ ਕਦਮਾਂ ਦੀ ਪਾਲਣਾ ਕਰੋ। ਤੁਸੀਂ ਨਵਾਂ ਡਾਟਾ ਬਣਾਏ ਬਿਨਾਂ ਮੌਜੂਦਾ ਸਮੀਖਿਆ ਕੀਤੇ dataset/rubric ਦੇ ਆਧਾਰ 'ਤੇ ਵੀ ਸ਼ੁਰੂਆਤ ਕਰ ਸਕਦੇ ਹੋ। ਮੁਲਾਂਕਣ ਦੀ ਕੌਂਫਿਗਰੇਸ਼ਨ ਆਮ ਤੌਰ 'ਤੇ ਇਸ ਵਿੱਚ ਹੁੰਦੀ ਹੈ `evals/azure.eval.yaml`, ਜਿਸ ਦਾ ਹਵਾਲਾ `azure.ai.eval` ਸਰਵਿਸ ਵਿੱਚ ਦਿੱਤਾ ਹੁੰਦਾ ਹੈ `azure.yaml`। ਕੁੰਜੀਆਂ **camelCase** (`evaluationLevel`, `maxSamples`, `initializationParameters`, `dataMapping`)ਵਿੱਚ ਹਨ; ਪੁਰਾਣੀਆਂ snake_case ਕੌਂਫਿਗਰੇਸ਼ਨ ਕੁੰਜੀਆਂ ਰੱਦ ਕੀਤੀਆਂ ਜਾਂਦੀਆਂ ਹਨ। ਹਵਾਲਾ ਦਿੱਤੀ ਕੌਂਫਿਗਰੇਸ਼ਨ ਦੇ ਅੰਦਰਲੇ ਪਾਥ ਰਿਪੋਜ਼ਟਰੀ ਰੂਟ ਦੀ ਬਜਾਏ ਉਸ ਫਾਈਲ ਦੇ ਸਾਪੇਖ ਹੱਲ ਹੁੰਦੇ ਹਨ।

ਗੱਲਬਾਤ ਦੇ ਮੁਲਾਂਕਣਾਂ ਲਈ, ਚੁਣੋ **static** ਤਾਂ ਜੋ agent ਨੂੰ ਚਲਾਏ ਬਿਨਾਂ ਪੂਰੀਆਂ ਹੋਈਆਂ ਟ੍ਰਾਂਸਕ੍ਰਿਪਟਾਂ ਨੂੰ ਸਕੋਰ ਕੀਤਾ ਜਾ ਸਕੇ, ਜਾਂ **simulation** ਤਾਂ ਜੋ scenario seeds ਤੋਂ ਗੱਲਬਾਤਾਂ ਬਣਾਈਆਂ ਜਾ ਸਕਣ। ਸਿਮੂਲੇਸ਼ਨ ਲਈ ਇੱਕ agent ਟਾਰਗੇਟ, ਇੱਕ simulator ਮਾਡਲ ਅਤੇ ਵੱਖਰੇ judge ਮਾਡਲ ਦੀ ਚੋਣ ਲੋੜੀਂਦੀ ਹੈ। ਬਿਨਾਂ ਨਿਗਰਾਨੀ ਵਾਲੀਆਂ ਕਮਾਂਡਾਂ ਲਈ, ਇਨ੍ਹਾਂ ਵੱਲੋਂ ਸੂਚੀਬੱਧ ਇਨਪੁੱਟ ਦਿਓ `azd ai eval init --help` ਅਤੇ `azd ai eval generate --help`; ਇਹ ਨਾ ਮੰਨੋ ਕਿ ਜਨਰੇਸ਼ਨ ਮਾਡਲ ਹੀ judge ਜਾਂ simulator ਵੀ ਹੈ।

CI ਲਈ, ਇਸ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਇੱਕ ਸਪਸ਼ਟ ਗੁਣਵੱਤਾ ਨੀਤੀ ਕੌਂਫਿਗਰ ਕਰੋ `azd ai eval run start --help` (`--fail-on`) ਅਤੇ ਹੋਸਟ ਦੇ ਗੈਰ-ਜ਼ੀਰੋ ਐਗਜ਼ਿਟ ਨੂੰ ਅਸਫਲਤਾ ਮੰਨੋ। ਪੂਰਾ ਹੋਇਆ ਰਨ ਆਪਣੇ ਆਪ ਗੁਣਵੱਤਾ ਜਾਂਚ ਵਿੱਚ ਪਾਸ ਨਹੀਂ ਹੁੰਦਾ। ਅਸਫਲ/ਗਲਤੀ ਵਾਲੀਆਂ ਕਤਾਰਾਂ ਅਤੇ ਡਾਇਗਨੌਸਟਿਕਸ ਦੀ ਸਮੀਖਿਆ ਕਰੋ; ਗੁੰਮ ਜਾਂ ਅਸੰਗਤ ਨਤੀਜਾ ਗਿਣਤੀਆਂ ਸਫਲਤਾ ਦਾ ਸਬੂਤ ਨਹੀਂ ਹਨ। ਰਜਿਸਟਰ ਕੀਤੇ datasets ਆਪਣੀ ਸਰਵਿਸ ਪਛਾਣ/ਵਰਜਨ ਬਰਕਰਾਰ ਰੱਖਦੇ ਹਨ; `--max-samples` ਰਜਿਸਟਰ ਕੀਤੇ dataset ਦਾ ਸਬਸੈੱਟ ਨਹੀਂ ਬਣਾ ਸਕਦਾ। ਜਾਣਬੁੱਝ ਕੇ ਛੋਟਾ dataset ਪ੍ਰਕਾਸ਼ਿਤ ਕਰੋ, ਜਾਂ ਸਮਰਥਿਤ ਲੋਕਲ-ਫਾਈਲ ਸਰੋਤ ਵਰਤੋ।

```bash
# Example CI policy: at least 90% of all test cases must pass
azd ai eval run start --eval quality --wait --no-prompt --fail-on "pass-rate=0.9"
```

ਪਾਸ-ਰੇਟ ਗੇਟ ਪਾਸ ਹੋਏ ਟੈਸਟ ਕੇਸਾਂ ਦੀ ਗਿਣਤੀ ਨੂੰ ਕੁੱਲ ਟੈਸਟ ਕੇਸਾਂ ਨਾਲ ਭਾਗ ਦਿੰਦਾ ਹੈ; ਅਸਫਲ, ਗਲਤੀ ਵਾਲੀਆਂ, ਛੱਡੀਆਂ ਗਈਆਂ ਅਤੇ ਹੋਰ ਕਿਸੇ ਵੀ ਤਰ੍ਹਾਂ ਪਾਸ ਨਾ ਹੋਈਆਂ ਕਤਾਰਾਂ ਇਸ ਦੇ ਵਿਰੁੱਧ ਗਿਣੀਆਂ ਜਾਂਦੀਆਂ ਹਨ। ਗੇਟ ਨੂੰ ਇਸ ਨਾਲ ਨਾ ਜੋੜੋ `--no-wait`, ਜੋ ਫੈਸਲਾ ਉਪਲਬਧ ਹੋਣ ਤੋਂ ਪਹਿਲਾਂ ਵਾਪਸ ਆ ਜਾਂਦਾ ਹੈ।

#### ਆਪਟੀਮਾਈਜ਼ੇਸ਼ਨ ਕੌਂਫਿਗਰੇਸ਼ਨ ਮਾਈਗ੍ਰੇਸ਼ਨ

ਆਪਟੀਮਾਈਜ਼ੇਸ਼ਨ ਹੁਣ GA v1 API ਵਰਤਦੀ ਹੈ। ਨਵੇਂ ਵਰਕਫਲੋ ਤੋਂ ਇੱਕ ਅਨੁਕੂਲ **ਟਰਨ-ਪੱਧਰੀ, dataset-ਆਧਾਰਿਤ** ਮੁਲਾਂਕਣ ਮੁੜ ਵਰਤਣ ਲਈ:

```bash
# Replace placeholders with the evaluation name and optimizer model deployment
azd ai agent optimize --eval-config ./evals/azure.eval.yaml --eval <evaluation-name> --optimize-model <optimizer-deployment>
```

`--eval` ਇੱਕ ਮੁਲਾਂਕਣ ਚੁਣਦਾ ਹੈ; `--eval-config` ਉਸ ਦੀ ਕੌਂਫਿਗਰੇਸ਼ਨ ਫਾਈਲ ਚੁਣਦਾ ਹੈ (ਫਾਈਲ-ਆਧਾਰਿਤ ਪਰਿਭਾਸ਼ਾਵਾਂ ਸਮੇਤ). `--config` ਇਸ ਦੀ ਬਜਾਏ ਲੈਂਦਾ ਹੈ ਇੱਕ **ਸੁਤੰਤਰ ਆਪਟੀਮਾਈਜ਼ੇਸ਼ਨ API ਬੇਨਤੀ** YAML ਜਾਂ JSON ਵਿੱਚ। ਪੁਰਾਣਾ agent `eval.yaml` ਜਾਂ ਨਵਾਂ `azure.eval.yaml` ਇਸ ਨੂੰ ਨਾ ਦਿਓ `--config`, ਅਤੇ ਨਾ ਜੋੜੋ `--config` ਨੂੰ ਇਸ ਨਾਲ `--eval`/`--eval-config`। ਗੱਲਬਾਤ, trace-ਆਧਾਰਿਤ ਜਾਂ ਸਿਮੂਲੇਸ਼ਨ ਮੁਲਾਂਕਣ dataset-ਆਧਾਰਿਤ ਆਪਟੀਮਾਈਜ਼ੇਸ਼ਨ ਸ਼ਾਰਟਕੱਟ ਨਾਲ ਆਪਸ ਵਿੱਚ ਬਦਲ ਕੇ ਨਹੀਂ ਵਰਤੇ ਜਾ ਸਕਦੇ; ਉਹਨਾਂ ਲਈ ਸਮਰਥਿਤ ਆਪਟੀਮਾਈਜ਼ੇਸ਼ਨ ਬੇਨਤੀ ਫਾਰਮੈਟ ਵਰਤੋ। ਉਮੀਦਵਾਰਾਂ ਨੂੰ ਲਾਗੂ ਜਾਂ ਡਿਪਲੋਇ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਸਮੀਖਿਆ ਕਰੋ।

ਵੇਖੋ [ਸਮੀਖਿਆ ਕੀਤੀ ਰਿਲੀਜ਼ ਲਈ ਮੁਲਾਂਕਣਾਂ ਦਾ ਹਵਾਲਾ](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-evaluations_1.0.0-beta.2/cli/azd/extensions/azure.ai.evaluations/README.md) ਅਤੇ [ਸਮੀਖਿਆ ਕੀਤੀ ਰਿਲੀਜ਼ ਲਈ ਆਪਟੀਮਾਈਜ਼ੇਸ਼ਨ ਕਮਾਂਡ ਦਾ ਸਰੋਤ](https://github.com/Azure/azure-dev/blob/azd-ext-azure-ai-agents_1.0.0-beta.23/cli/azd/extensions/azure.ai.agents/internal/cmd/optimize.go) ਸਹੀ ਵਿਕਲਪਾਂ ਲਈ।

#### ਸਿਰਫ਼ ਪੜ੍ਹਨ ਲਈ ਹੋਸਟ ਕੀਤੇ agent ਦੀ ਡਿਪਲੋਇਮੈਂਟ ਝਲਕ

ਇੱਕ ਇਕਸਾਰ `azure.ai.agent` ਸਰਵਿਸ ਵਾਲੇ ਮੌਜੂਦਾ Foundry-ਬੱਧ ਵਾਤਾਵਰਨ ਲਈ, ਜਿਸ ਦੀ ਕਿਸਮ ਹੈ `kind: hosted`, ਡਿਪਲੋਇ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਸਮਰਥਿਤ ਕੌਂਫਿਗਰੇਸ਼ਨ ਦੀ ਤੁਲਨਾ ਕਰੋ:

```bash
azd deploy <service-name> --preview --no-prompt
```

ਇਹ ਝਲਕ agent ਨੂੰ ਡਿਪਲੋਇ ਨਹੀਂ ਕਰਦੀ। ਇਹ ਪੂਰਾ ਇਨਫਰਾਸਟ੍ਰਕਚਰ/ਸੁਰੱਖਿਆ ਅੰਤਰ ਨਹੀਂ ਹੈ: prompt/voice/workflow agents, ਪੁਰਾਣੇ ਕੌਂਫਿਗਰੇਸ਼ਨ ਲੇਆਉਟ ਅਤੇ ਕੁਝ ਹੋਸਟ ਕੀਤੀਆਂ ਸੈਟਿੰਗਾਂ ਇਸ ਦੇ ਦਾਇਰੇ ਤੋਂ ਬਾਹਰ ਹਨ। ਇੱਕ `unknown` ਨਤੀਜਾ ਡਿਪਲੋਇ ਕਰਨ ਦੀ ਮਨਜ਼ੂਰੀ ਨਹੀਂ ਹੈ। ਕੋਈ ਸੁਤੰਤਰ `azd ai agent deploy` ਜਾਂ agent `--dry-run` ਕਮਾਂਡ ਨਹੀਂ ਹੈ; ਮੁੱਖ ਡਿਪਲੋਇਮੈਂਟ ਵਰਕਫਲੋ ਵਰਤੋ।

### Model Context Protocol (MCP) ਇਸ ਨਾਲ `azd mcp`

AZD ਵਿੱਚ ਬਿਲਟ-ਇਨ MCP ਸਰਵਰ ਸਹਾਇਤਾ ਸ਼ਾਮਲ ਹੈ (Alpha), ਜਿਸ ਨਾਲ AI agents ਅਤੇ ਟੂਲ ਇੱਕ ਮਿਆਰੀ ਪ੍ਰੋਟੋਕੋਲ ਰਾਹੀਂ ਤੁਹਾਡੇ Azure ਸਰੋਤਾਂ ਨਾਲ ਇੰਟਰੈਕਟ ਕਰ ਸਕਦੇ ਹਨ:

```bash
# Start the MCP server for your project
azd mcp start

# Review current Copilot consent rules for tool execution
azd copilot consent list
```

MCP ਸਰਵਰ ਤੁਹਾਡੇ azd ਪ੍ਰੋਜੈਕਟ ਦੇ ਸੰਦਰਭ—ਵਾਤਾਵਰਨ, ਸਰਵਿਸਾਂ ਅਤੇ Azure ਸਰੋਤਾਂ—ਨੂੰ AI-ਸੰਚਾਲਿਤ ਵਿਕਾਸ ਟੂਲਾਂ ਲਈ ਉਪਲਬਧ ਕਰਦਾ ਹੈ। ਇਸ ਨਾਲ ਸੰਭਵ ਹੁੰਦਾ ਹੈ:

- **AI-ਸਹਾਇਤਾ ਪ੍ਰਾਪਤ ਡਿਪਲੋਇਮੈਂਟ**: ਕੋਡਿੰਗ agents ਨੂੰ ਤੁਹਾਡੇ ਪ੍ਰੋਜੈਕਟ ਦੀ ਸਥਿਤੀ ਪੁੱਛਣ ਅਤੇ ਡਿਪਲੋਇਮੈਂਟ ਸ਼ੁਰੂ ਕਰਨ ਦਿਓ
- **ਸਰੋਤਾਂ ਦੀ ਖੋਜ**: AI ਟੂਲ ਪਤਾ ਲਗਾ ਸਕਦੇ ਹਨ ਕਿ ਤੁਹਾਡਾ ਪ੍ਰੋਜੈਕਟ ਕਿਹੜੇ Azure ਸਰੋਤ ਵਰਤਦਾ ਹੈ
- **ਵਾਤਾਵਰਨ ਪ੍ਰਬੰਧਨ**: Agents dev/staging/production ਵਾਤਾਵਰਨਾਂ ਵਿਚਕਾਰ ਬਦਲ ਸਕਦੇ ਹਨ

### ਇਸ ਨਾਲ ਇਨਫਰਾਸਟ੍ਰਕਚਰ ਜਨਰੇਸ਼ਨ `azd infra generate`

ਪ੍ਰੋਡਕਸ਼ਨ AI ਵਰਕਲੋਡਾਂ ਲਈ, ਤੁਸੀਂ ਆਟੋਮੈਟਿਕ ਪ੍ਰੋਵਿਜ਼ਨਿੰਗ 'ਤੇ ਨਿਰਭਰ ਰਹਿਣ ਦੀ ਬਜਾਏ Infrastructure as Code ਬਣਾ ਅਤੇ ਕਸਟਮਾਈਜ਼ ਕਰ ਸਕਦੇ ਹੋ:

```bash
# Generate supported infrastructure for this project type
azd infra generate
```

ਸਮਰਥਨ ਪ੍ਰੋਜੈਕਟ/ਹੋਸਟ ਅਤੇ ਇੰਸਟਾਲ ਕੀਤੇ providers 'ਤੇ ਨਿਰਭਰ ਕਰਦਾ ਹੈ; ਇਹ ਕਿਸੇ ਵੀ Azure ਸਰੋਤ ਦੀ ਰਿਵਰਸ ਇੰਜੀਨੀਅਰਿੰਗ ਲਈ ਆਮ ਕਮਾਂਡ ਨਹੀਂ ਹੈ ਅਤੇ ਨਾ ਹੀ Bicep ਅਤੇ Terraform ਦੋਵੇਂ ਬਣਾਉਣ ਦਾ ਵਾਅਦਾ ਹੈ। ਚਲਾਓ `azd infra generate --help` ਅਤੇ ਤਿਆਰ ਕੀਤੇ ਫਾਰਮੈਟ ਦੀ ਜਾਂਚ ਕਰੋ। ਜਿੱਥੇ ਸਮਰਥਿਤ ਹੋਵੇ, IaC ਨੂੰ ਡਿਸਕ 'ਤੇ ਲਿਖਣ ਨਾਲ ਤੁਸੀਂ:
- ਡਿਪਲੋਇ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਇਨਫਰਾਸਟ੍ਰਕਚਰ ਦੀ ਸਮੀਖਿਆ ਅਤੇ ਆਡਿਟ ਕਰ ਸਕਦੇ ਹੋ
- ਕਸਟਮ ਸੁਰੱਖਿਆ ਨੀਤੀਆਂ ਜੋੜ ਸਕਦੇ ਹੋ (ਨੈੱਟਵਰਕ ਨਿਯਮ, ਪ੍ਰਾਈਵੇਟ ਐਂਡਪੁਆਇੰਟ)
- ਮੌਜੂਦਾ IaC ਸਮੀਖਿਆ ਪ੍ਰਕਿਰਿਆਵਾਂ ਨਾਲ ਏਕੀਕਰਨ ਕਰ ਸਕਦੇ ਹੋ
- ਇਨਫਰਾਸਟ੍ਰਕਚਰ ਤਬਦੀਲੀਆਂ ਦਾ ਵਰਜਨ ਕੰਟਰੋਲ ਐਪਲੀਕੇਸ਼ਨ ਕੋਡ ਤੋਂ ਵੱਖਰਾ ਰੱਖ ਸਕਦੇ ਹੋ

### ਪ੍ਰੋਡਕਸ਼ਨ ਲਾਈਫਸਾਈਕਲ ਹੂਕਸ

AZD ਹੂਕਸ ਤੁਹਾਨੂੰ ਡਿਪਲੋਇਮੈਂਟ ਲਾਈਫਸਾਈਕਲ ਦੇ ਹਰ ਪੜਾਅ 'ਤੇ ਕਸਟਮ ਲੌਜਿਕ ਜੋੜਨ ਦਿੰਦੇ ਹਨ—ਜੋ ਪ੍ਰੋਡਕਸ਼ਨ AI ਵਰਕਫਲੋ ਲਈ ਬਹੁਤ ਮਹੱਤਵਪੂਰਨ ਹੈ:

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

**AI ਵਰਕਲੋਡਾਂ ਲਈ ਸਿਫਾਰਸ਼ ਕੀਤੇ ਪ੍ਰੋਡਕਸ਼ਨ ਹੂਕਸ:**

| ਹੂਕ | ਵਰਤੋਂ ਦਾ ਮਾਮਲਾ |
|------|----------|
| `preprovision` | AI ਮਾਡਲ ਸਮਰੱਥਾ ਲਈ ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਕੋਟਿਆਂ ਦੀ ਤਸਦੀਕ ਕਰੋ |
| `postprovision` | ਪ੍ਰਾਈਵੇਟ ਕਨੈਕਟੀਵਿਟੀ ਅਤੇ ਲੋੜੀਂਦੇ ਸਰੋਤ ਆਉਟਪੁੱਟਾਂ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ |
| `predeploy` | AI ਸੁਰੱਖਿਆ ਟੈਸਟ ਚਲਾਓ, prompt ਟੈਂਪਲੇਟਾਂ ਦੀ ਤਸਦੀਕ ਕਰੋ |
| `postdeploy` | Agent ਜਵਾਬਾਂ ਦਾ ਸਮੋਕ ਟੈਸਟ ਕਰੋ, ਮਾਡਲ ਕਨੈਕਟੀਵਿਟੀ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ |

### CI/CD ਪਾਈਪਲਾਈਨ ਕੌਂਫਿਗਰੇਸ਼ਨ

ਪਹਿਲਾਂ ਪ੍ਰੋਜੈਕਟ ਦੀ ਲੋਕਲ ਤਸਦੀਕ ਕਰੋ ਅਤੇ ਸਫਲਤਾਪੂਰਵਕ ਪੂਰਾ ਕਰੋ `azd up`। ਫਿਰ ਵਰਤੋ `azd pipeline config` ਇਸ ਨੂੰ ਸੁਰੱਖਿਅਤ Azure ਪ੍ਰਮਾਣੀਕਰਨ ਨਾਲ GitHub Actions ਜਾਂ Azure Pipelines ਨਾਲ ਜੋੜਨ ਲਈ:

```bash
# Configure CI/CD pipeline (interactive)
azd pipeline config

# Configure with a specific provider
azd pipeline config --provider github
```

ਇਹ ਕਮਾਂਡ:
- ਪਾਈਪਲਾਈਨ ਪਛਾਣ ਬਣਾਉਂਦੀ ਜਾਂ ਕੌਂਫਿਗਰ ਕਰਦੀ ਹੈ; ਘੱਟੋ-ਘੱਟ ਵਿਸ਼ੇਸ਼ ਅਧਿਕਾਰ ਮੰਨਣ ਦੀ ਬਜਾਏ ਇਸ ਦੇ ਤਿਆਰ ਕੀਤੇ ਰੋਲ ਸਕੋਪ/ਇਜਾਜ਼ਤਾਂ ਦੀ ਸਮੀਖਿਆ ਕਰੋ
- ਫੈਡਰੇਟਿਡ ਕ੍ਰੈਡੈਂਸ਼ਲ ਕੌਂਫਿਗਰ ਕਰਦੀ ਹੈ (ਕੋਈ secrets ਸਟੋਰ ਨਹੀਂ ਹੁੰਦੇ)
- ਤੁਹਾਡੀ ਪਾਈਪਲਾਈਨ ਪਰਿਭਾਸ਼ਾ ਫਾਈਲ ਬਣਾਉਂਦੀ ਜਾਂ ਅੱਪਡੇਟ ਕਰਦੀ ਹੈ
- ਤੁਹਾਡੇ CI/CD ਸਿਸਟਮ ਵਿੱਚ ਲੋੜੀਂਦੇ ਵਾਤਾਵਰਨ ਵੇਰੀਏਬਲ ਸੈੱਟ ਕਰਦੀ ਹੈ

#### ਕਦਮ-ਦਰ-ਕਦਮ: ਤੁਹਾਡੀ ਪਹਿਲੀ GitHub Actions ਪਾਈਪਲਾਈਨ

ਕਾਰਜਸ਼ੀਲ azd ਪ੍ਰੋਜੈਕਟ ਤੋਂ ਹਰ ਪੁਸ਼ 'ਤੇ ਆਟੋਮੈਟਿਕ ਡਿਪਲੋਇਮੈਂਟ ਤੱਕ ਦੀ ਪੂਰੀ ਗਾਈਡ ਇੱਥੇ ਹੈ।

**1. ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਤੁਹਾਡਾ ਪ੍ਰੋਜੈਕਟ GitHub 'ਤੇ ਹੈ**

```bash
git init
git add .
git commit -m "Initial azd project"
gh repo create my-ai-app --private --source=. --push
```

**2. ਪਾਈਪਲਾਈਨ ਕੌਂਫਿਗ ਚਲਾਓ**

```bash
azd pipeline config --provider github
```

azd ਇੰਟਰੈਕਟਿਵ ਤਰੀਕੇ ਨਾਲ:
- ਪੁੱਛੇਗਾ ਕਿ ਕਿਹੜੀ Azure ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਅਤੇ ਵਾਤਾਵਰਨ ਨੂੰ ਟਾਰਗੇਟ ਕਰਨਾ ਹੈ
- ਇੱਕ Entra ਬਣਾਏਗਾ **app ਰਜਿਸਟ੍ਰੇਸ਼ਨ + service principal** ਪਾਈਪਲਾਈਨ ਲਈ
- ਸੈੱਟ ਅੱਪ ਕਰੇਗਾ **ਫੈਡਰੇਟਿਡ ਕ੍ਰੈਡੈਂਸ਼ਲ (OIDC)**—ਤਾਂ ਜੋ GitHub ਥੋੜ੍ਹੇ ਸਮੇਂ ਲਈ ਵੈਧ ਟੋਕਨਾਂ ਨਾਲ Azure ਵਿੱਚ ਪ੍ਰਮਾਣੀਕਰਨ ਕਰੇ ਅਤੇ **ਕੋਈ secrets ਸਟੋਰ ਨਾ ਹੋਣ**
- ਲੋੜੀਂਦੇ ਪੁਸ਼ ਕਰੇਗਾ **ਵੇਰੀਏਬਲ** ਤੁਹਾਡੀ GitHub ਰਿਪੋ ਵਿੱਚ (`AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID`, `AZURE_ENV_NAME`, `AZURE_LOCATION`)

**3. ਤਿਆਰ ਕੀਤੇ ਵਰਕਫਲੋ ਨੂੰ ਸਮਝੋ**

ਸਮਰਥਿਤ ਟੈਂਪਲੇਟ ਲਈ, ਕੌਂਫਿਗਰ ਕਰੋ/ਸਮੀਖਿਆ ਕਰੋ `.github/workflows/azure-dev.yml`। ਹੇਠਾਂ ਦਿੱਤੀ Foundry ਉਦਾਹਰਨ checkout, OIDC ਸਾਈਨ-ਇਨ ਅਤੇ ਟਾਰਗੇਟ ਵਾਤਾਵਰਨ ਸੈਟਿੰਗਾਂ ਬਰਕਰਾਰ ਰੱਖਦੀ ਹੈ ਅਤੇ runner 'ਤੇ GA bundle ਨਾਲ evaluations ਇੰਸਟਾਲ ਕਰਦੀ ਹੈ। ਆਪਣੀ app ਦੇ toolchain ਅਤੇ ਇਨਫਰਾਸਟ੍ਰਕਚਰ provider ਦੀਆਂ ਲੋੜਾਂ ਜੋੜੋ; Terraform ਲਈ, ਇਸ ਦੇ ਤਿਆਰ ਕੀਤੇ ਸੈੱਟਅੱਪ, ਰਿਮੋਟ-ਸਟੇਟ ਅਤੇ ਪ੍ਰਮਾਣੀਕਰਨ ਕਦਮ ਬਰਕਰਾਰ ਰੱਖੋ। 1.37.0 ਜਾਂ ਉਸ ਤੋਂ ਨਵੇਂ ਸਮੀਖਿਆ ਕੀਤੇ AZD ਵਰਜਨ ਨੂੰ ਚੁਣੋ ਅਤੇ ਪਿੰਨ ਕਰੋ; ਇਹ ਅੰਸ਼ ਐਲਾਨ ਵਿੱਚ ਦਿੱਤਾ ਘੱਟੋ-ਘੱਟ ਵਰਜਨ ਵਰਤਦਾ ਹੈ।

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

ਮੁਲਾਂਕਣ ਕਦਮ ਲਈ ਇੱਕ ਕਮਿਟ ਕੀਤਾ ਹੋਇਆ `evals/azure.eval.yaml`, ਇਸ ਵਿੱਚ ਉਸ ਦਾ ਸਰਵਿਸ ਹਵਾਲਾ `azure.yaml`, ਸਮੀਖਿਆ ਕੀਤੇ ਗੈਰ-ਗੁਪਤ ਟੈਸਟ assets ਅਤੇ ਹਵਾਲਾ ਦਿੱਤੇ datasets, evaluators ਅਤੇ ਮਾਡਲ ਡਿਪਲੋਇਮੈਂਟਾਂ ਤੱਕ ਪਾਈਪਲਾਈਨ ਦੀ ਪਹੁੰਚ ਲੋੜੀਂਦੀ ਹੈ। ਕੌਂਫਿਗਰ ਕਰੋ `quality` ਇਸ ਕਦਮ ਨੂੰ ਚਾਲੂ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਮੁਲਾਂਕਣ; ਜੇ ਤੁਹਾਡਾ ਪ੍ਰੋਜੈਕਟ ਇਸ ਨੂੰ ਨਹੀਂ ਵਰਤਦਾ ਤਾਂ ਕਦਮ ਅਤੇ evaluations ਦੀ ਇੰਸਟਾਲੇਸ਼ਨ ਦੋਵੇਂ ਛੱਡ ਦਿਓ। ਸਿਰਫ਼ ਪੂਰਾ ਹੋਇਆ ਰਨ ਗੁਣਵੱਤਾ ਗੇਟ ਨਹੀਂ ਹੈ: ਇਸ ਉਦਾਹਰਨ ਲਈ ਸਾਰੇ ਕੇਸਾਂ ਵਿੱਚੋਂ ਘੱਟੋ-ਘੱਟ 90% ਦਾ ਪਾਸ ਹੋਣਾ ਲੋੜੀਂਦਾ ਹੈ।

ਹਰ ਪੜਾਅ ਲਈ ਵੱਖਰਾ AZD ਵਾਤਾਵਰਨ ਅਤੇ ਢੁਕਵੀਆਂ ਮਨਜ਼ੂਰੀਆਂ ਵਰਤੋ। concurrency group ਸਿਰਫ਼ ਇਸ ਵਰਕਫਲੋ ਨੂੰ ਕ੍ਰਮਵਾਰ ਚਲਾਉਂਦਾ ਹੈ, ਉਸੇ agent ਨੂੰ ਅੱਪਡੇਟ ਕਰਨ ਵਾਲੇ ਹੋਰ ਟੂਲਾਂ ਜਾਂ ਰਿਪੋਜ਼ਟਰੀਆਂ ਨੂੰ ਨਹੀਂ। ਪਾਈਪਲਾਈਨ ਪਛਾਣ ਨੂੰ ਲੋੜੀਂਦੀਆਂ ਸਰੋਤ ਅਤੇ Foundry ਇਜਾਜ਼ਤਾਂ ਦਿਓ ਅਤੇ ਲੋੜੀਂਦੇ ਰਨਟਾਈਮ ਕ੍ਰੈਡੈਂਸ਼ਲ ਕਮਿਟ ਕੀਤੀ ਕੌਂਫਿਗਰੇਸ਼ਨ ਦੀ ਬਜਾਏ secrets ਵਿੱਚ ਸਟੋਰ ਕਰੋ। ਵੇਖੋ [ਪੂਰੀ Foundry CI/CD ਗਾਈਡ](https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli) provider-ਵਿਸ਼ੇਸ਼ ਲੋੜਾਂ ਲਈ।

**4. ਪੁਸ਼ਟੀ ਕਰੋ ਕਿ ਇਹ ਕੰਮ ਕਰਦੀ ਹੈ**

```bash
# Push a change to trigger the pipeline
git commit -am "Trigger pipeline" --allow-empty
git push
```

ਖੋਲ੍ਹੋ **Actions** ਟੈਬ ਆਪਣੀ GitHub ਰਿਪੋ ਵਿੱਚ ਅਤੇ ਵਰਕਫਲੋ ਨੂੰ ਚਲਾਉਂਦੇ ਵੇਖੋ `azd provision` ਅਤੇ `azd deploy` ਆਟੋਮੈਟਿਕ ਤੌਰ 'ਤੇ।

> **ਫੈਡਰੇਟਿਡ ਕ੍ਰੈਡੈਂਸ਼ਲ ਕਿਉਂ ਮਹੱਤਵਪੂਰਨ ਹਨ:** ਪੁਰਾਣੀਆਂ ਪਾਈਪਲਾਈਨਾਂ GitHub ਵਿੱਚ client secret ਸਟੋਰ ਕਰਦੀਆਂ ਸਨ। OIDC ਫੈਡਰੇਟਿਡ ਕ੍ਰੈਡੈਂਸ਼ਲ ਉਸ secret ਨੂੰ ਪੂਰੀ ਤਰ੍ਹਾਂ ਹਟਾ ਦਿੰਦੇ ਹਨ—GitHub ਰਨਟਾਈਮ 'ਤੇ ਥੋੜ੍ਹੇ ਸਮੇਂ ਲਈ ਵੈਧ ਟੋਕਨ ਮੰਗਦਾ ਹੈ, ਜੋ ਵਧੇਰੇ ਸੁਰੱਖਿਅਤ ਹੈ ਅਤੇ ਜਿਸ ਵਿੱਚ ਰੋਟੇਟ ਕਰਨ ਜਾਂ ਲੀਕ ਹੋਣ ਲਈ ਕੁਝ ਨਹੀਂ ਹੁੰਦਾ। ਇਹ ਡਿਫਾਲਟ ਹੈ ਜੋ `azd pipeline config` ਸੈੱਟ ਅੱਪ ਕਰਦਾ ਹੈ।

> **Secrets ਬਨਾਮ ਵੇਰੀਏਬਲ:** ਗੈਰ-ਸੰਵੇਦਨਸ਼ੀਲ ਪਛਾਣਕਰਤਾ (`AZURE_CLIENT_ID`, ਆਦਿ) ਰਿਪੋ ਦੇ ਇਨ੍ਹਾਂ ਵਿੱਚ ਜਾਂਦੇ ਹਨ **ਵੇਰੀਏਬਲਾਂ**. ਜੇ ਤੁਹਾਡੀ app ਨੂੰ ਬਿਲਡ ਸਮੇਂ ਸੱਚਮੁੱਚ ਕਿਸੇ secret ਦੀ ਲੋੜ ਹੈ, ਤਾਂ ਇਸ ਨੂੰ GitHub ਦੇ **secret** ਵਜੋਂ ਜੋੜੋ ਅਤੇ ਇਸ ਨਾਲ ਹਵਾਲਾ ਦਿਓ `${{ secrets.NAME }}`—ਪਰ ਰਨਟਾਈਮ 'ਤੇ Key Vault + managed identity ਨੂੰ ਤਰਜੀਹ ਦਿਓ (ਵੇਖੋ [ਅਧਿਆਇ 3](../chapter-03-configuration/authsecurity.md)).

**ਪਾਈਪਲਾਈਨ ਕੌਂਫਿਗ ਨਾਲ ਪ੍ਰੋਡਕਸ਼ਨ ਵਰਕਫਲੋ:**

```bash
# 1. Set up production environment
azd env new production
azd env set AZURE_OPENAI_CAPACITY 100

# 2. Configure the pipeline
azd pipeline config --provider github

# 3. Review the generated trigger, provisioning/deployment steps, and approvals
```

#### ਕਦਮ-ਦਰ-ਕਦਮ: Azure DevOps Pipelines

GitHub Actions ਦੀ ਬਜਾਏ Azure DevOps ਨੂੰ ਤਰਜੀਹ ਦਿੰਦੇ ਹੋ? azd ਇਸ ਨੂੰ ਮੂਲ ਤੌਰ 'ਤੇ ਇਸ `azdo` provider ਨਾਲ ਸਮਰਥਨ ਦਿੰਦਾ ਹੈ। ਪ੍ਰਕਿਰਿਆ ਲਗਭਗ ਇੱਕੋ ਜਿਹੀ ਹੈ—azd ਪਾਈਪਲਾਈਨ ਫਾਈਲ ਬਣਾਉਂਦਾ ਹੈ, service connection ਬਣਾਉਂਦਾ ਹੈ ਅਤੇ ਪ੍ਰਮਾਣੀਕਰਨ ਜੋੜਦਾ ਹੈ।

**1. ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਤੁਹਾਡੇ ਕੋਲ Azure DevOps ਪ੍ਰੋਜੈਕਟ ਹੈ**

ਤੁਹਾਨੂੰ ਇੱਥੇ ਇੱਕ ਸੰਸਥਾ ਅਤੇ ਪ੍ਰੋਜੈਕਟ ਦੀ ਲੋੜ ਹੈ `https://dev.azure.com/<your-org>`। ਇੱਕ Personal Access Token ਬਣਾਓ (PAT) ਇਨ੍ਹਾਂ ਸਕੋਪਾਂ ਨਾਲ **Build (Read & execute)**, **Code (Read & write)**, ਅਤੇ **Service Connections (Read, query & manage)** —azd ਤੁਹਾਨੂੰ ਇਹ ਦੇਣ ਲਈ ਪੁੱਛੇਗਾ।

**2. ਪਾਈਪਲਾਈਨ ਕੌਂਫਿਗਰ ਕਰੋ**

```bash
azd pipeline config --provider azdo
```

azd:
- ਤੁਹਾਡੀ Azure DevOps ਸੰਸਥਾ ਅਤੇ ਪ੍ਰੋਜੈਕਟ ਬਾਰੇ ਪੁੱਛੇਗਾ
- ਬਣਾਏਗਾ (ਜਾਂ ਮੁੜ ਵਰਤੇਗਾ) ਇੱਕ **service connection** service principal ਦੀ ਵਰਤੋਂ ਕਰਕੇ Azure ਨਾਲ
- ਕੌਂਫਿਗਰ ਕਰੇਗਾ **workload identity federation (OIDC)** ਤਾਂ ਜੋ ਕੋਈ client secret ਸਟੋਰ ਨਾ ਹੋਵੇ
- ਪਾਈਪਲਾਈਨ ਪਰਿਭਾਸ਼ਾ ਕੌਂਫਿਗਰ ਕਰੇਗਾ (ਆਮ ਤੌਰ 'ਤੇ `.azdo/pipelines/azure-dev.yml`) ਪ੍ਰੋਜੈਕਟ ਦੇ ਪਾਈਪਲਾਈਨ ਟੈਂਪਲੇਟ ਤੋਂ

**3. ਤਿਆਰ ਕੀਤੀ ਪਾਈਪਲਾਈਨ ਦੀ ਸਮੀਖਿਆ ਕਰੋ**

ਪ੍ਰੋਜੈਕਟ ਦੀ ਤਿਆਰ ਕੀਤੀ ਪਾਈਪਲਾਈਨ ਵਰਤੋ, ਇਸ ਦੇ **Azure service connection ਅਤੇ AZD ਪ੍ਰਮਾਣੀਕਰਨ ਕਦਮਾਂ ਸਮੇਤ**. ਅਧਿਕਾਰਤ [Azure Pipelines ਸੈੱਟਅੱਪ ਗਾਈਡ](https://learn.microsoft.com/azure/developer/azure-developer-cli/pipeline-azure-pipelines) ਹੇਠਾਂ ਦਿੱਤਾ ਇੰਸਟਾਲਰ ਅੰਸ਼ ਦਿਖਾਉਂਦੀ ਹੈ; ਇਹ **ਸਿਰਫ਼ ਇੰਸਟਾਲੇਸ਼ਨ ਹੈ**, ਚਲਾਉਣਯੋਗ ਪ੍ਰਮਾਣੀਕ੍ਰਿਤ ਡਿਪਲੋਇਮੈਂਟ ਵਰਕਫਲੋ ਨਹੀਂ:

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

ਜੇ ਉਹ ਟਾਸਕ ਤੁਹਾਡੀ ਸੰਸਥਾ ਵਿੱਚ ਉਪਲਬਧ ਨਹੀਂ ਹੈ ਤਾਂ AZD Azure DevOps ਐਕਸਟੈਂਸ਼ਨ ਇੰਸਟਾਲ ਕਰੋ। Foundry ਜੌਬਾਂ ਲਈ, AZD 1.37.0+ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ ਅਤੇ ਇੰਸਟਾਲ ਕਰੋ `microsoft.foundry` runner 'ਤੇ, ਨਾਲ ਹੀ `azure.ai.evaluations` ਜਦੋਂ ਮੁਲਾਂਕਣ ਲੋੜੀਂਦੇ ਹੋਣ। ਬਿਨਾਂ ਪ੍ਰਮਾਣੀਕਰਨ ਦੇ ਸਿਰਫ਼ `azd provision`/`azd deploy` ਸ਼ੈੱਲ ਕਦਮਾਂ ਦੀ ਨਕਲ ਨਾ ਕਰੋ: service connection ਕੌਂਫਿਗਰ ਹੋਣ ਨਾਲ ਹਰ ਪ੍ਰਕਿਰਿਆ ਆਪਣੇ ਆਪ AZD ਵਿੱਚ ਲੌਗਇਨ ਨਹੀਂ ਹੁੰਦੀ। ਤਿਆਰ ਕੀਤੇ ਟੈਂਪਲੇਟ ਦੇ OIDC ਲੌਗਇਨ ਅਤੇ ਅਧਿਕਾਰਤ ਟਾਸਕ ਸੰਦਰਭ ਦੀ ਪਾਲਣਾ ਕਰੋ, ਅਤੇ ਚੁਣਿਆ ਵਾਤਾਵਰਨ/ਸਬਸਕ੍ਰਿਪਸ਼ਨ/ਟਿਕਾਣਾ ਦਿਓ।

**4. ਵੇਰੀਏਬਲ ਕਿੱਥੋਂ ਆਉਂਦੇ ਹਨ**

azd ਵਾਤਾਵਰਨ ਮੁੱਲਾਂ ਨੂੰ (`AZURE_ENV_NAME`, `AZURE_LOCATION`, `AZURE_SUBSCRIPTION_ID`) ਇੱਕ **ਵੇਰੀਏਬਲ ਗਰੁੱਪ** ਵਜੋਂ Azure DevOps ਵਿੱਚ ਸਟੋਰ ਕਰਦਾ ਹੈ ਤਾਂ ਜੋ ਪਾਈਪਲਾਈਨ ਉਹਨਾਂ ਨੂੰ ਪੜ੍ਹ ਸਕੇ। ਤੁਸੀਂ ਉਹਨਾਂ ਨੂੰ ਇੱਥੇ ਵੇਖ ਅਤੇ ਸੰਪਾਦਿਤ ਕਰ ਸਕਦੇ ਹੋ **Pipelines → Library**.

> **GitHub ਵਾਂਗ ਹੀ OIDC ਦਾ ਫਾਇਦਾ:** ਇਹ `azdo` provider ਵੀ ਮੂਲ ਰੂਪ ਵਿੱਚ workload identity federation ਕੌਂਫਿਗਰ ਕਰਦਾ ਹੈ, ਇਸ ਲਈ service connection ਵਿੱਚ ਕੋਈ client secret ਸਟੋਰ ਨਹੀਂ ਹੁੰਦਾ—Azure DevOps ਰਨਟਾਈਮ 'ਤੇ ਥੋੜ੍ਹੇ ਸਮੇਂ ਲਈ ਵੈਧ ਟੋਕਨ ਦਾ ਵਟਾਂਦਰਾ ਕਰਦਾ ਹੈ। ਦਿਓ `--auth-type client-credentials` ਸਿਰਫ਼ ਜੇ ਤੁਹਾਡੀ ਸੰਸਥਾ ਅਜੇ OIDC ਨਹੀਂ ਵਰਤ ਸਕਦੀ।

**5. ਇਸ ਨੂੰ ਚਲਾਓ**

```bash
git commit -am "Add Azure DevOps pipeline" --allow-empty
git push
```

ਖੋਲ੍ਹੋ **Pipelines** Azure DevOps ਵਿੱਚ, ਤਾਂ ਜੋ ਇਹਨਾਂ ਨੂੰ `azd provision` ਅਤੇ `azd deploy` ਚੱਲਦੇ ਵੇਖ ਸਕੋ।

### ਇਸ ਨਾਲ ਕੰਪੋਨੈਂਟ ਜੋੜਨਾ `azd add`

ਮੌਜੂਦਾ ਪ੍ਰੋਜੈਕਟ ਵਿੱਚ ਹੌਲੀ-ਹੌਲੀ Azure ਸਰਵਿਸਾਂ ਜੋੜੋ:

```bash
# Add a new service component interactively
azd add
```

ਇਹ ਪ੍ਰੋਡਕਸ਼ਨ AI ਐਪਲੀਕੇਸ਼ਨਾਂ ਦਾ ਵਿਸਥਾਰ ਕਰਨ ਲਈ ਖਾਸ ਤੌਰ 'ਤੇ ਲਾਭਦਾਇਕ ਹੈ—ਉਦਾਹਰਨ ਲਈ, ਮੌਜੂਦਾ ਡਿਪਲੋਇਮੈਂਟ ਵਿੱਚ vector search ਸਰਵਿਸ, ਨਵਾਂ agent endpoint ਜਾਂ ਮਾਨੀਟਰਿੰਗ ਕੰਪੋਨੈਂਟ ਜੋੜਨਾ।

## ਵਾਧੂ ਸਰੋਤ

- **Azure Well-Architected Framework**: [AI ਵਰਕਲੋਡ ਮਾਰਗਦਰਸ਼ਨ](https://learn.microsoft.com/azure/well-architected/ai/)
- **Microsoft Foundry ਦਸਤਾਵੇਜ਼ੀਕਰਨ**: [ਅਧਿਕਾਰਤ ਦਸਤਾਵੇਜ਼](https://learn.microsoft.com/azure/ai-studio/)
- **ਕਮਿਊਨਿਟੀ ਟੈਂਪਲੇਟ**: [Azure Samples](https://github.com/Azure-Samples)
- **Discord ਕਮਿਊਨਿਟੀ**: [#Azure ਚੈਨਲ](https://discord.gg/microsoft-azure)
- **Azure ਲਈ Agent Skills**: [microsoft/skills.sh 'ਤੇ github-copilot-for-azure](https://skills.sh/microsoft/github-copilot-for-azure) - Azure AI, Foundry, ਡਿਪਲੋਇਮੈਂਟ, ਲਾਗਤ ਆਪਟੀਮਾਈਜ਼ੇਸ਼ਨ ਅਤੇ ਡਾਇਗਨੌਸਟਿਕਸ ਲਈ ਮੁੜ ਵਰਤਣਯੋਗ agent ਹੁਨਰ। ਆਪਣੇ ਐਡੀਟਰ ਵਿੱਚ ਇੰਸਟਾਲ ਕਰੋ:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

**ਅਧਿਆਇ ਨੈਵੀਗੇਸ਼ਨ:**
- **📚 ਕੋਰਸ ਹੋਮ**: [ਸ਼ੁਰੂਆਤ ਕਰਨ ਵਾਲਿਆਂ ਲਈ AZD](../../README.md)
- **📖 ਮੌਜੂਦਾ ਅਧਿਆਇ**: ਅਧਿਆਇ 8 - ਪ੍ਰੋਡਕਸ਼ਨ ਅਤੇ ਐਂਟਰਪ੍ਰਾਈਜ਼ ਪੈਟਰਨ
- **⬅️ ਪਿਛਲਾ ਅਧਿਆਇ**: [ਅਧਿਆਇ 7: ਸਮੱਸਿਆ ਨਿਵਾਰਣ](../chapter-07-troubleshooting/debugging.md)
- **⬅️ ਇਹ ਵੀ ਸੰਬੰਧਿਤ**: [ਏਆਈ ਵਰਕਸ਼ਾਪ ਲੈਬ](../chapter-02-ai-development/ai-workshop-lab.md)
- **🎯 ਕੋਰਸ ਪੂਰਾ**: [ਸ਼ੁਰੂਆਤੀਆਂ ਲਈ AZD](../../README.md)

**ਯਾਦ ਰੱਖੋ**: ਉਤਪਾਦਨ AI ਵਰਕਲੋਡਾਂ ਲਈ ਧਿਆਨ ਨਾਲ ਯੋਜਨਾਬੰਦੀ, ਨਿਗਰਾਨੀ ਅਤੇ ਲਗਾਤਾਰ ਅਨੁਕੂਲਨ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ। ਇਨ੍ਹਾਂ ਪੈਟਰਨਾਂ ਨਾਲ ਸ਼ੁਰੂਆਤ ਕਰੋ ਅਤੇ ਉਨ੍ਹਾਂ ਨੂੰ ਆਪਣੀਆਂ ਖ਼ਾਸ ਲੋੜਾਂ ਮੁਤਾਬਕ ਢਾਲੋ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->