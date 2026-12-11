# ਆਪਣਾ azd ਟੈਂਪਲੇਟ ਬਣਾਉਣਾ

**ਅਧਿਆਇ ਨੈਵੀਗੇਸ਼ਨ:**
- **📚 ਕੋਰਸ ਮੁੱਖ ਪੰਨਾ**: [ਸ਼ੁਰੂਆਤੀਆਂ ਲਈ AZD](../../README.md)
- **📖 ਮੌਜੂਦਾ ਅਧਿਆਇ**: ਅਧਿਆਇ 4 - ਕੋਡ ਵਜੋਂ ਬੁਨਿਆਦੀ ਢਾਂਚਾ ਅਤੇ ਡਿਪਲੌਇਮੈਂਟ
- **⬅️ ਪਿਛਲਾ**: [ਡਿਪਲੌਇਮੈਂਟ ਗਾਈਡ](deployment-guide.md)
- **🚀 ਅਗਲਾ ਅਧਿਆਇ**: [ਅਧਿਆਇ 5: ਮਲਟੀ-ਏਜੰਟ ਹੱਲ](../chapter-05-multi-agent/README.md)

> ਇਸ ਦੇ ਆਧਾਰ 'ਤੇ ਸਮੀਖਿਆ ਕੀਤੀ ਗਈ `azd 1.37.2` (ਨਵੰਬਰ 2026)। ਇਹ ਇੱਕ **ਅੰਸ਼ਕ ਫਾਈਲਾਂ ਨਾਲ ਟੈਂਪਲੇਟ ਬਣਾਉਣ ਦਾ ਕਦਮ-ਦਰ-ਕਦਮ ਮਾਰਗਦਰਸ਼ਨ ਹੈ**, ਪੂਰਾ ਟੈਂਪਲੇਟ ਨਹੀਂ: ਡਿਪਲੌਇਮੈਂਟ ਤੋਂ ਪਹਿਲਾਂ ਤੁਹਾਨੂੰ ਐਪਲੀਕੇਸ਼ਨ ਕੋਡ ਅਤੇ `modules/web.bicep` ਇਸ ਦੇ environment, registry, Container App ਅਤੇ outputs ਸਮੇਤ ਮੁਹੱਈਆ ਕਰਨਾ ਪਵੇਗਾ। ਇਸ ਸਮੀਖਿਆ ਵਿੱਚ Azure provisioning ਨਹੀਂ ਕੀਤੀ ਗਈ।

## ਜਾਣ-ਪਛਾਣ

ਹੁਣ ਤੱਕ ਤੁਸੀਂ *ਵਰਤੋਂ ਕੀਤੀ ਹੈ* ਇਸ ਨਾਲ ਟੈਂਪਲੇਟਾਂ ਦੀ `azd init --template <name>`। ਪਰ ਜਦੋਂ ਤੁਹਾਡੇ ਕੋਲ ਅਜਿਹਾ ਪ੍ਰੋਜੈਕਟ ਲੇਆਉਟ ਹੋਵੇ ਜੋ ਤੁਹਾਡੀ ਟੀਮ ਨੂੰ ਪਸੰਦ ਹੈ—ਮੰਨ ਲਓ Cosmos DB ਅਤੇ ਢੁਕਵੀਂ ਨਿਗਰਾਨੀ ਵਾਲੀ ਇੱਕ Container App—ਤਾਂ ਤੁਸੀਂ ਇਸਨੂੰ ਆਪਣੇ ਮੁੜ ਵਰਤੋਂਯੋਗ ਟੈਂਪਲੇਟ ਵਿੱਚ ਬਦਲਣਾ ਚਾਹੋਗੇ। ਟੈਂਪਲੇਟ ਅਸਲ ਵਿੱਚ ਇੱਕ ਅਨੁਮਾਨਯੋਗ ਬਣਤਰ ਵਾਲੀ Git repository ਹੈ ਜਿਸਨੂੰ azd ਪੜ੍ਹ ਸਕਦਾ ਹੈ। ਇਹ ਪਾਠ ਤੁਹਾਨੂੰ ਦਿਖਾਉਂਦਾ ਹੈ ਕਿ ਇਸਨੂੰ ਸ਼ੁਰੂ ਤੋਂ ਕਿਵੇਂ ਬਣਾਉਣਾ, ਟੈਸਟ ਕਰਨਾ ਅਤੇ (ਵਿਕਲਪਿਕ ਤੌਰ 'ਤੇ) ਕਮਿਊਨਿਟੀ ਗੈਲਰੀ ਵਿੱਚ ਪ੍ਰਕਾਸ਼ਿਤ ਕਰਨਾ ਹੈ।

## ਸਿੱਖਣ ਦੇ ਟੀਚੇ

ਇਸ ਪਾਠ ਦੇ ਅੰਤ ਤੱਕ, ਤੁਸੀਂ:
- ਸਮਝੋਗੇ ਕਿ ਕਿਸੇ ਫੋਲਡਰ ਨੂੰ "azd ਟੈਂਪਲੇਟ" ਕੀ ਬਣਾਉਂਦਾ ਹੈ
- ਲੋੜੀਂਦੀਆਂ ਫਾਈਲਾਂ ਅਤੇ ਫੋਲਡਰ ਲੇਆਉਟ ਬਾਰੇ ਜਾਣੋਗੇ
- ਇੱਕ ਜੋੜੋਗੇ `azure.yaml` ਅਤੇ `infra/` ਜਿਨ੍ਹਾਂ ਨੂੰ ਹੋਰ ਲੋਕ ਮੁੜ ਵਰਤ ਸਕਣ
- ਸਾਂਝਾ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਆਪਣੇ ਟੈਂਪਲੇਟ ਨੂੰ ਲੋਕਲ ਤੌਰ 'ਤੇ ਟੈਸਟ ਕਰੋਗੇ
- ਇਸਨੂੰ ਪ੍ਰਕਾਸ਼ਿਤ ਕਰੋਗੇ ਅਤੇ (ਵਿਕਲਪਿਕ ਤੌਰ 'ਤੇ) Awesome AZD ਨੂੰ ਸਬਮਿਟ ਕਰੋਗੇ

## ਸਿੱਖਣ ਦੇ ਨਤੀਜੇ

ਇਹ ਪਾਠ ਪੂਰਾ ਕਰਨ ਤੋਂ ਬਾਅਦ, ਤੁਸੀਂ ਇਹ ਕਰ ਸਕੋਗੇ:
- ਇੱਕ ਨਵੀਂ ਟੈਂਪਲੇਟ repository ਦਾ ਸ਼ੁਰੂਆਤੀ ਢਾਂਚਾ ਬਣਾਉਣਾ
- ਬੁਨਿਆਦੀ ਢਾਂਚੇ ਨੂੰ ਪੈਰਾਮੀਟਰਾਂ ਰਾਹੀਂ ਸੰਰਚਿਤ ਕਰਨਾ ਤਾਂ ਜੋ ਇਹ ਕਿਸੇ ਵੀ subscription ਵਿੱਚ ਕੰਮ ਕਰੇ
- ਟੈਂਪਲੇਟ ਦੀ ਇਨ੍ਹਾਂ ਨਾਲ ਪ੍ਰਮਾਣਿਕਤਾ ਜਾਂਚਣਾ `azd init` ਅਤੇ `azd up`
- ਕਮਿਊਨਿਟੀ ਗੈਲਰੀ ਲਈ ਲੋੜੀਂਦਾ ਮੈਟਾਡਾਟਾ ਜੋੜਨਾ

---

## ਟੈਂਪਲੇਟ ਅਸਲ ਵਿੱਚ ਕੀ ਹੈ?

ਇੱਕ azd ਟੈਂਪਲੇਟ ਹੈ **ਇੱਕ Git repository** ਜਿਸ ਵਿੱਚ ਘੱਟੋ-ਘੱਟ ਇਹ ਹੁੰਦਾ ਹੈ:

| ਫਾਈਲ / ਫੋਲਡਰ | ਮਕਸਦ | ਲੋੜੀਂਦਾ? |
|---------------|---------|-----------|
| `azure.yaml` | ਸੇਵਾਵਾਂ, ਹੋਸਟਾਂ ਅਤੇ ਬੁਨਿਆਦੀ ਢਾਂਚਾ ਪ੍ਰਦਾਤਾ ਦਾ ਵਰਣਨ ਕਰਦਾ ਹੈ | ✅ ਹਾਂ |
| `infra/` | Bicep ਜਾਂ Terraform provisioning ਪਰਿਭਾਸ਼ਾਵਾਂ | ਇਸ ਸਪਸ਼ਟ IaC ਉਦਾਹਰਨ ਲਈ ਲੋੜੀਂਦਾ; ਆਪਣੇ ਆਪ ਬੁਨਿਆਦੀ ਢਾਂਚਾ ਤਿਆਰ ਕਰਨ ਵਾਲੇ ਪ੍ਰੋਜੈਕਟ ਇਸਨੂੰ ਛੱਡ ਸਕਦੇ ਹਨ |
| `src/` (ਜਾਂ ਤੁਹਾਡਾ ਕੋਡ) | ਉਹ ਐਪਲੀਕੇਸ਼ਨ ਕੋਡ ਜਿਸਨੂੰ azd ਡਿਪਲੌਇ ਕਰਦਾ ਹੈ | ਸਰੋਤ-ਆਧਾਰਿਤ ਸੇਵਾਵਾਂ ਲਈ ਲੋੜੀਂਦਾ; ਸਾਰੇ ਟੈਂਪਲੇਟਾਂ ਵਿੱਚ ਐਪਲੀਕੇਸ਼ਨ ਕੋਡ ਨਹੀਂ ਹੁੰਦਾ |
| `README.md` | ਟੈਂਪਲੇਟ ਦੀ ਵਰਤੋਂ ਕਿਵੇਂ ਕਰਨੀ ਹੈ | ✅ ਜ਼ੋਰਦਾਰ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ |
| `.azdo/` ਜਾਂ `.github/` | CI/CD ਪਾਈਪਲਾਈਨ ਪਰਿਭਾਸ਼ਾਵਾਂ | ਵਿਕਲਪਿਕ |
| `.devcontainer/` | ਮੁੜ ਬਣਾਇਆ ਜਾ ਸਕਣ ਵਾਲਾ ਵਿਕਾਸ ਵਾਤਾਵਰਣ | ਵਿਕਲਪਿਕ |
| `azure.yaml` `metadata` | ਟੈਂਪਲੇਟ ਪਛਾਣ/ਟੈਲੀਮੈਟਰੀ ਜਾਣਕਾਰੀ | ਸਿਫ਼ਾਰਸ਼ੀ; Git repository ਪ੍ਰਕਾਸ਼ਿਤ ਕਰਨ ਲਈ ਇਹ ਲੋੜੀਂਦਾ ਨਹੀਂ ਹੈ |

ਇੱਥੇ ਕੋਈ ਜਾਦੂ ਨਹੀਂ: ਜਦੋਂ ਤੁਸੀਂ ਚਲਾਉਂਦੇ ਹੋ `azd init --template you/your-repo`, azd repository ਨੂੰ ਕਲੋਨ ਕਰਦਾ ਹੈ ਅਤੇ ਪੜ੍ਹਦਾ ਹੈ `azure.yaml`.

---

## ਕਦਮ 1: Repository ਦਾ ਸ਼ੁਰੂਆਤੀ ਢਾਂਚਾ ਬਣਾਓ

ਫੋਲਡਰ ਬਣਤਰ ਹੱਥੀਂ ਬਣਾਓ ਜਾਂ ਕਿਸੇ ਘੱਟੋ-ਘੱਟ ਟੈਂਪਲੇਟ ਤੋਂ ਸ਼ੁਰੂ ਕਰਕੇ ਇਸਨੂੰ ਸੋਧੋ:

```bash
mkdir my-azd-template && cd my-azd-template
git init

# Create the standard layout
mkdir -p src infra
```

ਇੱਕ ਆਮ ਮੁਕੰਮਲ ਲੇਆਉਟ ਇਸ ਤਰ੍ਹਾਂ ਦਿਖਾਈ ਦਿੰਦਾ ਹੈ:

```
my-azd-template/
├── azure.yaml              # ← template definition
├── README.md               # ← how to use it
├── infra/
│   ├── main.bicep          # entry point
│   ├── main.parameters.json
│   └── modules/
│       └── web.bicep
├── src/
│   └── app/                # your application code
└── .github/
    └── workflows/
        └── azure-dev.yml   # optional CI/CD
```

---

## ਕਦਮ 2: ਲਿਖੋ `azure.yaml`

ਇਹ ਟੈਂਪਲੇਟ ਦਾ ਮੁੱਖ ਹਿੱਸਾ ਹੈ। ਇਹ azd ਨੂੰ ਦੱਸਦਾ ਹੈ ਕਿ ਕੀ ਅਤੇ ਕਿਵੇਂ ਡਿਪਲੌਇ ਕਰਨਾ ਹੈ:

```yaml
# azure.yaml
# yaml-language-server: $schema=https://raw.githubusercontent.com/Azure/azure-dev/main/schemas/v1.0/azure.yaml.json
name: my-azd-template
metadata:
  template: my-azd-template@1.0.0   # name@version — used by the gallery and telemetry
infra:
  provider: bicep                   # built-in alternative: terraform
  path: infra
services:
  web:
    project: ./src/app
    language: js                    # js | python | dotnet | java | go
    host: containerapp              # appservice | containerapp | function | aks | staticwebapp
```

> ਇਹ `metadata.template` ਫੀਲਡ ਗੈਲਰੀ ਟੈਲੀਮੈਟਰੀ ਵੱਲੋਂ ਵਰਤੋਂ ਦੀ ਗਿਣਤੀ ਲਈ ਵਰਤੀ ਜਾਂਦੀ ਹੈ। ਇਹ ਵਰਤੋ `name@version` ਪਰੰਪਰਾ।

---

## ਕਦਮ 3: ਬੁਨਿਆਦੀ ਢਾਂਚੇ ਨੂੰ ਪੈਰਾਮੀਟਰਾਂ ਰਾਹੀਂ ਸੰਰਚਿਤ ਕਰੋ

ਇੱਕ ਲਈ ਸਭ ਤੋਂ ਮਹੱਤਵਪੂਰਨ ਨਿਯਮ *ਮੁੜ ਵਰਤੋਂਯੋਗ* ਟੈਂਪਲੇਟ: **ਨਾਂ, ਰੀਜਨ ਜਾਂ subscription-ਵਿਸ਼ੇਸ਼ ਮੁੱਲ ਕਦੇ ਵੀ ਹਾਰਡਕੋਡ ਨਾ ਕਰੋ.** ਪੈਰਾਮੀਟਰਾਂ ਅਤੇ resource token ਪੈਟਰਨ ਦੀ ਵਰਤੋਂ ਕਰੋ ਤਾਂ ਜੋ ਇੱਕੋ ਟੈਂਪਲੇਟ ਕਿਸੇ ਵੀ ਵਿਅਕਤੀ ਦੀ subscription ਵਿੱਚ ਕੰਮ ਕਰੇ।

```bicep
// infra/main.bicep
targetScope = 'subscription'

@minLength(1)
@description('Primary location for all resources')
param location string

@minLength(1)
@maxLength(64)
@description('Name of the environment (used to generate resource names)')
param environmentName string

// Generate globally-unique, stable names from the environment + subscription
var resourceToken = uniqueString(subscription().id, environmentName, location)
var tags = { 'azd-env-name': environmentName }

resource rg 'Microsoft.Resources/resourceGroups@2021-04-01' = {
  name: 'rg-${environmentName}'
  location: location
  tags: tags
}

module web 'modules/web.bicep' = {
  name: 'web'
  scope: rg
  params: {
    name: 'app-${resourceToken}'
    location: location
    tags: tags
  }
}

output SERVICE_WEB_ENDPOINT_URL string = web.outputs.uri
```

ਦੋ ਗੱਲਾਂ ਇਸਨੂੰ ਟੈਂਪਲੇਟ ਲਈ ਢੁਕਵਾਂ ਬਣਾਉਂਦੀਆਂ ਹਨ:

1. **`azd-env-name` ਟੈਗ** — azd ਇਸਦੀ ਵਰਤੋਂ ਹਰੇਕ ਵਾਤਾਵਰਣ ਲਈ ਸਰੋਤਾਂ ਨੂੰ ਟਰੈਕ ਕਰਨ ਅਤੇ ਸਾਫ਼ ਕਰਨ ਵਾਸਤੇ ਕਰਦਾ ਹੈ।
2. **`uniqueString(...)` resource token** — ਟਕਰਾਅ ਘਟਾਉਣ ਲਈ ਇੱਕ ਸਥਿਰ ਹੈਸ਼ ਪਿਛੇਤਰ ਬਣਾਉਂਦਾ ਹੈ; ਇਹ ਵਿਸ਼ਵ ਪੱਧਰ 'ਤੇ ਵਿਲੱਖਣਤਾ ਦੀ ਗਾਰੰਟੀ ਨਹੀਂ ਹੈ।

ਗੈਰਮੌਜੂਦ `modules/web.bicep` ਨੂੰ ਇਹ ਸਵੀਕਾਰ ਕਰਨੇ ਚਾਹੀਦੇ ਹਨ `name`, `location`, ਅਤੇ `tags`, Container Apps environment ਦੀ provisioning ਕਰਨੀ ਚਾਹੀਦੀ ਹੈ/registry ਅਤੇ app ਦੀ ਵੀ, app ਨੂੰ ਇਸ ਨਾਲ ਟੈਗ ਕਰਨਾ ਚਾਹੀਦਾ ਹੈ `azd-service-name: web`, ਅਤੇ ਇਹ ਨਿਰਯਾਤ ਕਰਨਾ ਚਾਹੀਦਾ ਹੈ `uri`। ਇਸਨੂੰ ਚੁਣੇ ਹੋਏ ਬਿਲਡ ਲਈ ਲੋੜੀਂਦੇ registry ਮੁੱਲ ਵੀ ਉਪਲਬਧ ਕਰਾਉਣੇ ਚਾਹੀਦੇ ਹਨ/ਡਿਪਲੌਇ ਪ੍ਰਵਾਹ (ਉਦਾਹਰਨ ਲਈ `AZURE_CONTAINER_REGISTRY_ENDPOINT` ਰੂਟ ਮੋਡੀਊਲ ਤੋਂ)। ਸਿਰਫ਼ endpoint output ਸਰਵਿਸ ਡਿਸਕਵਰੀ, ਐਪਲੀਕੇਸ਼ਨ ਸੈਟਿੰਗਾਂ ਜਾਂ registry ਪ੍ਰਮਾਣਿਕਤਾ ਨੂੰ ਆਪਸ ਵਿੱਚ ਨਹੀਂ ਜੋੜਦਾ।

ਇੱਕ ਮੇਲ ਖਾਂਦੀ ਪੈਰਾਮੀਟਰ ਫਾਈਲ ਦਿਓ ਜੋ ਉਹ ਮੁੱਲ ਪੜ੍ਹੇ ਜੋ azd ਵਾਤਾਵਰਣ ਤੋਂ ਇੰਜੈਕਟ ਕਰਦਾ ਹੈ:

ਹੇਠ ਲਿਖੇ ਨੂੰ ਇਸ ਨਾਂ ਨਾਲ ਸੇਵ ਕਰੋ `infra/main.parameters.json`:

```json
{
  "$schema": "https://schema.management.azure.com/schemas/2019-04-01/deploymentParameters.json#",
  "contentVersion": "1.0.0.0",
  "parameters": {
    "environmentName": { "value": "${AZURE_ENV_NAME}" },
    "location": { "value": "${AZURE_LOCATION}" }
  }
}
```

azd ਇਸ ਦੀ ਥਾਂ ਮੁੱਲ ਰੱਖਦਾ ਹੈ `${AZURE_ENV_NAME}` ਅਤੇ `${AZURE_LOCATION}` ਮੌਜੂਦਾ ਵਾਤਾਵਰਣ ਤੋਂ ਆਪਣੇ ਆਪ।

---

## ਕਦਮ 4: ਆਪਣੇ ਟੈਂਪਲੇਟ ਨੂੰ ਲੋਕਲ ਤੌਰ 'ਤੇ ਟੈਸਟ ਕਰੋ

ਸਾਂਝਾ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਟੈਂਪਲੇਟ ਇੱਕ ਸਾਫ਼ ਸ਼ੁਰੂਆਤੀ ਹਾਲਤ ਤੋਂ ਕੰਮ ਕਰਦਾ ਹੈ।

**ਲੋਕਲ ਫੋਲਡਰ ਤੋਂ ਟੈਸਟ ਕਰੋ** (Git push ਦੀ ਲੋੜ ਨਹੀਂ):

```bash
# From an empty directory, initialize using your local template path
mkdir /tmp/test-run && cd /tmp/test-run
azd init --template /path/to/my-azd-template .

# Provision + deploy end to end
azd auth login
azd up
```

**ਫਿਰ teardown ਨੂੰ ਟੈਸਟ ਕਰੋ**—ਇੱਕ ਚੰਗਾ ਟੈਂਪਲੇਟ ਪੂਰੀ ਤਰ੍ਹਾਂ ਸਾਫ਼ ਕਰਦਾ ਹੈ:

```bash
azd down --force --purge
```

ਜੇ `azd down` ਸਰੋਤ ਪਿੱਛੇ ਛੱਡ ਦਿੰਦਾ ਹੈ, ਤਾਂ environment/resource-group discovery, ਬਾਹਰੀ/ਸਾਂਝੇ ਸਰੋਤ, ਇਜਾਜ਼ਤਾਂ, ਲੌਕ ਅਤੇ purge protection ਦੀ ਜਾਂਚ ਕਰੋ। `--purge` ਲੋਕਲ ਨੂੰ ਨਹੀਂ ਮਿਟਾਉਂਦਾ `.azure/` ਸਥਿਤੀ।

> **ਸੁਝਾਅ:** ਸਾਰੀਆਂ ਗੈਰਮੌਜੂਦ ਫਾਈਲਾਂ ਮੁਹੱਈਆ ਕਰਨ ਤੋਂ ਬਾਅਦ, ਚਲਾਓ `azd provision --preview` ਸਭ ਤੋਂ ਪਹਿਲਾਂ। ਪ੍ਰੀਵਿਊ ਤੋਂ ਪਹਿਲਾਂ hooks ਦੀ ਜਾਂਚ ਕਰੋ ਕਿਉਂਕਿ ਉਹ ਅਜਿਹੀਆਂ ਕਮਾਂਡਾਂ ਚਲਾ ਸਕਦੇ ਹਨ ਜਿਨ੍ਹਾਂ ਦੇ ਹੋਰ ਪ੍ਰਭਾਵ ਹੋਣ। ਪ੍ਰੀਵਿਊ ਨਾ ਤਾਂ ਕੀਮਤ ਦਾ ਅਨੁਮਾਨ ਹੈ ਅਤੇ ਨਾ ਹੀ ਇਸ ਗੱਲ ਦੀ ਗਾਰੰਟੀ ਕਿ provisioning ਸਫਲ ਹੋਵੇਗੀ।

---

## ਕਦਮ 5: ਟੈਂਪਲੇਟ ਪ੍ਰਕਾਸ਼ਿਤ ਕਰੋ

Repository ਨੂੰ GitHub 'ਤੇ push ਕਰੋ (ਜੇ ਤੁਸੀਂ ਚਾਹੁੰਦੇ ਹੋ ਕਿ ਹੋਰ ਲੋਕ ਇਸਨੂੰ ਵਰਤਣ ਤਾਂ ਇਸਨੂੰ ਜਨਤਕ ਰੱਖੋ):

```bash
# Return to the SOURCE template folder, not /tmp/test-run.
# Review .gitignore and staged content; never commit .azure/ or secrets.
git add azure.yaml infra src README.md .gitignore
git commit -m "Add reusable azd template"
gh repo create my-azd-template --public --source=. --push
```

ਹੁਣ ਕੋਈ ਵੀ ਇਸਨੂੰ ਵਰਤ ਸਕਦਾ ਹੈ:

```bash
azd init --template your-github-username/my-azd-template .
```

---

## ਕਦਮ 6 (ਵਿਕਲਪਿਕ): Awesome AZD ਨੂੰ ਸਬਮਿਟ ਕਰੋ

ਇਹ [Awesome AZD ਗੈਲਰੀ](https://azure.github.io/awesome-azd/) ਕਮਿਊਨਿਟੀ ਟੈਂਪਲੇਟਾਂ ਦੀ ਸੂਚੀ ਦਿੰਦੀ ਹੈ। ਸੂਚੀ ਵਿੱਚ ਸ਼ਾਮਲ ਹੋਣ ਲਈ ਤੁਹਾਡੀ repository ਵਿੱਚ ਇਹ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ:

- ✅ ਇੱਕ ਸਪਸ਼ਟ `README.md` ਜਿਸ ਵਿੱਚ ਪੂਰਵ-ਲੋੜਾਂ, ਆਰਕੀਟੈਕਚਰ ਡਾਇਗ੍ਰਾਮ ਅਤੇ ਲਾਗਤ ਸੰਬੰਧੀ ਨੋਟ ਹੋਣ
- ✅ ਇੱਕ ਕੰਮ ਕਰਨ ਵਾਲਾ `azure.yaml` ਇਸ ਨਾਲ `metadata.template`
- ✅ ਅਜਿਹਾ ਬੁਨਿਆਦੀ ਢਾਂਚਾ ਜਿਸਦੀ provisioning ਨਵੀਂ subscription ਵਿੱਚ ਬਿਨਾਂ ਸਮੱਸਿਆ ਹੋਵੇ
- ✅ ਇੱਕ `LICENSE` ਫਾਈਲ
- ✅ (ਸਿਫ਼ਾਰਸ਼ੀ) ਇੱਕ `.devcontainer/` ਇੱਕ-ਕਲਿੱਕ Codespaces ਲਈ

ਗੈਲਰੀ ਦੀ ਡਾਟਾ ਫਾਈਲ ਵਿੱਚ ਆਪਣਾ ਟੈਂਪਲੇਟ ਜੋੜਨ ਵਾਲੀ pull request ਖੋਲ੍ਹ ਕੇ ਸਬਮਿਟ ਕਰੋ ਅਤੇ ਯੋਗਦਾਨ ਗਾਈਡ ਦੀ ਪਾਲਣਾ ਕਰੋ, ਜੋ ਇੱਥੇ ਹੈ [Awesome AZD repository](https://github.com/Azure/awesome-azd).

---

## ਆਮ ਗਲਤੀਆਂ

| ਸਮੱਸਿਆ | ਹੱਲ |
|---------|-----|
| ਹਾਰਡਕੋਡ ਕੀਤੇ ਸਰੋਤ ਨਾਂ | ਇਸ ਦੀ ਵਰਤੋਂ ਕਰੋ `uniqueString()` resource token |
| `azd down` ਸਰੋਤ ਪਿੱਛੇ ਛੱਡਦਾ ਹੈ | ਹਰੇਕ ਸਰੋਤ ਨੂੰ ਟੈਗ ਕਰੋ (ਜਾਂ resource group ਨੂੰ) ਇਸ ਨਾਲ `azd-env-name` |
| ਟੈਂਪਲੇਟ ਤੁਹਾਡੇ ਲਈ ਕੰਮ ਕਰਦਾ ਹੈ, ਹੋਰਾਂ ਲਈ ਅਸਫਲ ਹੁੰਦਾ ਹੈ | subscription IDs, tenant IDs ਅਤੇ ਰੀਜਨ ਬਾਰੇ ਧਾਰਨਾਵਾਂ ਹਟਾਓ |
| Outputs ਨੂੰ app ਨਾਲ ਨਹੀਂ ਜੋੜਿਆ ਗਿਆ | ਮੇਲ ਕਰਵਾਓ `azd-service-name`/`resourceName` ਡਿਪਲੌਇਮੈਂਟ ਲਈ ਅਤੇ outputs ਨੂੰ app ਸੈਟਿੰਗਾਂ ਨਾਲ ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ ਮੈਪ ਕਰੋ |
| ਗੈਲਰੀ ਸਬਮਿਸ਼ਨ ਰੱਦ ਹੋ ਗਈ | ਜੋੜੋ `README.md`, `LICENSE`, ਅਤੇ `metadata.template` |

---

## ਸਾਰ

- ਟੈਂਪਲੇਟ ਸਿਰਫ਼ ਇੱਕ Git repository ਹੈ ਜਿਸ ਵਿੱਚ ਹਨ `azure.yaml`, `infra/`, ਅਤੇ ਤੁਹਾਡਾ ਕੋਡ।
- ਹਰ ਚੀਜ਼—ਨਾਂ, ਰੀਜਨ ਅਤੇ IDs—ਨੂੰ ਪੈਰਾਮੀਟਰਾਂ ਰਾਹੀਂ ਸੰਰਚਿਤ ਕਰੋ ਤਾਂ ਜੋ ਇਹ ਕਿਤੇ ਵੀ ਚੱਲੇ।
- ਸਰੋਤਾਂ ਨੂੰ ਹਮੇਸ਼ਾ ਇਸ ਨਾਲ ਟੈਗ ਕਰੋ `azd-env-name` ਤਾਂ ਜੋ `azd down` ਕੰਮ ਕਰੇ।
- ਲੋਕਲ ਤੌਰ 'ਤੇ ਇਸ ਨਾਲ ਟੈਸਟ ਕਰੋ `azd init --template <local-path>` ਪ੍ਰਕਾਸ਼ਿਤ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ।
- Awesome AZD ਨੂੰ ਸਬਮਿਟ ਕਰਨ ਲਈ ਮੈਟਾਡਾਟਾ ਅਤੇ ਇੱਕ README ਜੋੜੋ।

---

## 🔗 ਨੈਵੀਗੇਸ਼ਨ

| ਦਿਸ਼ਾ | ਸਰੋਤ |
|-----------|----------|
| **ਪਿਛਲਾ** | [ਡਿਪਲੌਇਮੈਂਟ ਗਾਈਡ](deployment-guide.md) |
| **ਅਧਿਆਇ ਦਾ ਮੁੱਖ ਪੰਨਾ** | [ਅਧਿਆਇ 4: ਕੋਡ ਵਜੋਂ ਬੁਨਿਆਦੀ ਢਾਂਚਾ](README.md) |
| **ਅਗਲਾ ਅਧਿਆਇ** | [ਅਧਿਆਇ 5: ਮਲਟੀ-ਏਜੰਟ ਹੱਲ](../chapter-05-multi-agent/README.md) |

## 📖 ਸੰਬੰਧਿਤ ਸਰੋਤ

- [ਸਰੋਤਾਂ ਦੀ provisioning](provisioning.md)
- [Awesome AZD ਗੈਲਰੀ](https://azure.github.io/awesome-azd/)
- [ਅਧਿਕਾਰਤ azd ਟੈਂਪਲੇਟ ਦਸਤਾਵੇਜ਼](https://learn.microsoft.com/azure/developer/azure-developer-cli/make-azd-compatible)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->