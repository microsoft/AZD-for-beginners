# ನಿಮ್ಮದೇ azd ಟೆಂಪ್ಲೇಟ್ ರಚಿಸುವುದು

**ಅಧ್ಯಾಯ ನ್ಯಾವಿಗೇಶನ್:**
- **📚 ಕೋರ್ಸ್ ಮುಖಪುಟ**: [ಆರಂಭಿಕರಿಗಾಗಿ AZD](../../README.md)
- **📖 ಪ್ರಸ್ತುತ ಅಧ್ಯಾಯ**: ಅಧ್ಯಾಯ 4 - ಕೋಡ್ ರೂಪದಲ್ಲಿನ ಮೂಲಸೌಕರ್ಯ ಮತ್ತು ನಿಯೋಜನೆ
- **⬅️ ಹಿಂದಿನದು**: [ನಿಯೋಜನೆ ಮಾರ್ಗದರ್ಶಿ](deployment-guide.md)
- **🚀 ಮುಂದಿನ ಅಧ್ಯಾಯ**: [ಅಧ್ಯಾಯ 5: ಬಹು-ಏಜೆಂಟ್ ಪರಿಹಾರಗಳು](../chapter-05-multi-agent/README.md)

> ಇದರ ಆಧಾರದಲ್ಲಿ ಪರಿಶೀಲಿಸಲಾಗಿದೆ `azd 1.37.2` (ನವೆಂಬರ್ 2026). ಇದು **ಭಾಗಶಃ ಫೈಲ್‌ಗಳನ್ನು ಒಳಗೊಂಡಿರುವ ರಚನಾ ಮಾರ್ಗದರ್ಶಿ**, ಸಂಪೂರ್ಣ ಟೆಂಪ್ಲೇಟ್ ಅಲ್ಲ: ನೀವು ಅಪ್ಲಿಕೇಶನ್ ಕೋಡ್ ಮತ್ತು `modules/web.bicep` ಅದರ ಪರಿಸರ, ರಿಜಿಸ್ಟ್ರಿ, Container App ಮತ್ತು ಔಟ್‌ಪುಟ್‌ಗಳನ್ನು ಒದಗಿಸಬೇಕು; ನಂತರವೇ ನಿಯೋಜನೆ ಮಾಡಬಹುದು. ಈ ಪರಿಶೀಲನೆಯಲ್ಲಿ Azure ಸಂಪನ್ಮೂಲಗಳನ್ನು ಒದಗಿಸಲಾಗಿಲ್ಲ.

## ಪರಿಚಯ

ಇಲ್ಲಿಯವರೆಗೆ ನೀವು *ಬಳಸಿದ್ದೀರಿ* ಟೆಂಪ್ಲೇಟ್‌ಗಳನ್ನು `azd init --template <name>`. ಆದರೆ ನಿಮ್ಮ ತಂಡಕ್ಕೆ ಇಷ್ಟವಾಗುವ ಪ್ರಾಜೆಕ್ಟ್ ವಿನ್ಯಾಸವೊಂದನ್ನು ಹೊಂದಿದ ನಂತರ—ಉದಾಹರಣೆಗೆ Cosmos DB ಮತ್ತು ಸೂಕ್ತ ಮೇಲ್ವಿಚಾರಣೆಯಿರುವ Container App—ಅದನ್ನು ನಿಮ್ಮದೇ ಮರುಬಳಕೆ ಮಾಡಬಹುದಾದ ಟೆಂಪ್ಲೇಟ್ ಆಗಿ ರೂಪಿಸಲು ನೀವು ಬಯಸುತ್ತೀರಿ. ಟೆಂಪ್ಲೇಟ್ ಎಂದರೆ azd ಓದಬಲ್ಲ, ಊಹಿಸಬಹುದಾದ ರಚನೆಯಿರುವ Git ರೆಪೊಸಿಟರಿ ಅಷ್ಟೇ. ಈ ಪಾಠದಲ್ಲಿ ಮೊದಲಿನಿಂದ ಟೆಂಪ್ಲೇಟ್ ನಿರ್ಮಿಸುವುದು, ಅದನ್ನು ಪರೀಕ್ಷಿಸುವುದು ಮತ್ತು (ಐಚ್ಛಿಕವಾಗಿ) ಸಮುದಾಯ ಗ್ಯಾಲರಿಗೆ ಪ್ರಕಟಿಸುವುದು ಹೇಗೆಂದು ತಿಳಿಯುವಿರಿ.

## ಕಲಿಕೆಯ ಗುರಿಗಳು

ಈ ಪಾಠದ ಅಂತ್ಯದ ವೇಳೆಗೆ ನೀವು:
- ಯಾವುದರಿಂದ ಫೋಲ್ಡರ್ "azd ಟೆಂಪ್ಲೇಟ್" ಆಗುತ್ತದೆ ಎಂಬುದನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳುವಿರಿ
- ಅಗತ್ಯ ಫೈಲ್‌ಗಳು ಮತ್ತು ಫೋಲ್ಡರ್ ವಿನ್ಯಾಸವನ್ನು ತಿಳಿದುಕೊಳ್ಳುವಿರಿ
- ಒಂದು `azure.yaml` ಮತ್ತು `infra/` ಇತರರು ಮರುಬಳಕೆ ಮಾಡಬಹುದಾದುದನ್ನು ಸೇರಿಸುವಿರಿ
- ಹಂಚಿಕೊಳ್ಳುವ ಮೊದಲು ನಿಮ್ಮ ಟೆಂಪ್ಲೇಟ್ ಅನ್ನು ಸ್ಥಳೀಯವಾಗಿ ಪರೀಕ್ಷಿಸುವಿರಿ
- ಅದನ್ನು ಪ್ರಕಟಿಸಿ (ಐಚ್ಛಿಕವಾಗಿ) Awesome AZD ಗೆ ಸಲ್ಲಿಸುವಿರಿ

## ಕಲಿಕೆಯ ಫಲಿತಾಂಶಗಳು

ಈ ಪಾಠವನ್ನು ಪೂರ್ಣಗೊಳಿಸಿದ ನಂತರ, ನೀವು ಇವುಗಳನ್ನು ಮಾಡಲು ಸಾಧ್ಯವಾಗುತ್ತದೆ:
- ಹೊಸ ಟೆಂಪ್ಲೇಟ್ ರೆಪೊಸಿಟರಿಯ ಮೂಲ ವಿನ್ಯಾಸವನ್ನು ಸಿದ್ಧಪಡಿಸುವುದು
- ಯಾವುದೇ ಚಂದಾದಾರಿಕೆಯಲ್ಲಿ ಕಾರ್ಯನಿರ್ವಹಿಸುವಂತೆ ಮೂಲಸೌಕರ್ಯವನ್ನು ಪ್ಯಾರಾಮೀಟರ್‌ಗೊಳಿಸುವುದು
- ಇದರೊಂದಿಗೆ ಟೆಂಪ್ಲೇಟ್ ಅನ್ನು ಮಾನ್ಯಗೊಳಿಸುವುದು `azd init` ಮತ್ತು `azd up`
- ಸಮುದಾಯ ಗ್ಯಾಲರಿಗೆ ಅಗತ್ಯವಿರುವ ಮೆಟಾಡೇಟಾವನ್ನು ಸೇರಿಸುವುದು

---

## ನಿಜವಾಗಿ ಟೆಂಪ್ಲೇಟ್ ಎಂದರೇನು?

azd ಟೆಂಪ್ಲೇಟ್ ಎಂದರೆ ಕನಿಷ್ಠ ಇವುಗಳನ್ನು ಒಳಗೊಂಡಿರುವ **ಒಂದು Git ರೆಪೊಸಿಟರಿ** :

| ಫೈಲ್ / ಫೋಲ್ಡರ್ | ಉದ್ದೇಶ | ಅಗತ್ಯವೇ? |
|---------------|---------|-----------|
| `azure.yaml` | ಸೇವೆಗಳು, ಹೋಸ್ಟ್‌ಗಳು ಮತ್ತು ಮೂಲಸೌಕರ್ಯ ಪೂರೈಕೆದಾರರನ್ನು ವಿವರಿಸುತ್ತದೆ | ✅ ಹೌದು |
| `infra/` | Bicep ಅಥವಾ Terraform ಒದಗಿಸುವಿಕೆ ವ್ಯಾಖ್ಯಾನಗಳು | ಈ ಸ್ಪಷ್ಟ-IaC ಉದಾಹರಣೆಗೆ ಅಗತ್ಯ; ರಚಿಸಲಾದ ಮೂಲಸೌಕರ್ಯ ಹೊಂದಿರುವ ಪ್ರಾಜೆಕ್ಟ್‌ಗಳು ಇದನ್ನು ಬಿಟ್ಟುಬಿಡಬಹುದು |
| `src/` (ಅಥವಾ ನಿಮ್ಮ ಕೋಡ್) | azd ನಿಯೋಜಿಸುವ ಅಪ್ಲಿಕೇಶನ್ ಕೋಡ್ | ಮೂಲ ಕೋಡ್ ಆಧಾರಿತ ಸೇವೆಗಳಿಗೆ ಅಗತ್ಯ; ಎಲ್ಲ ಟೆಂಪ್ಲೇಟ್‌ಗಳಲ್ಲೂ ಅಪ್ಲಿಕೇಶನ್ ಕೋಡ್ ಇರುವುದಿಲ್ಲ |
| `README.md` | ಟೆಂಪ್ಲೇಟ್ ಅನ್ನು ಹೇಗೆ ಬಳಸುವುದು | ✅ ಬಲವಾಗಿ ಶಿಫಾರಸು ಮಾಡಲಾಗಿದೆ |
| `.azdo/` ಅಥವಾ `.github/` | CI/CD ಪೈಪ್‌ಲೈನ್ ವ್ಯಾಖ್ಯಾನಗಳು | ಐಚ್ಛಿಕ |
| `.devcontainer/` | ಮರುಸೃಷ್ಟಿಸಬಹುದಾದ ಡೆವಲಪ್‌ಮೆಂಟ್ ಪರಿಸರ | ಐಚ್ಛಿಕ |
| `azure.yaml` `metadata` | ಟೆಂಪ್ಲೇಟ್ ಗುರುತು/ಟೆಲಿಮೆಟ್ರಿ ಮಾಹಿತಿ | ಶಿಫಾರಸು ಮಾಡಲಾಗಿದೆ; Git ರೆಪೊಸಿಟರಿಯನ್ನು ಪ್ರಕಟಿಸಲು ಇದು ಅಗತ್ಯವಿಲ್ಲ |

ಇಲ್ಲಿ ಯಾವುದೇ ವಿಶೇಷ ಮಂತ್ರವಿಲ್ಲ: ನೀವು ಇದನ್ನು ಚಲಾಯಿಸಿದಾಗ `azd init --template you/your-repo`, azd ರೆಪೊವನ್ನು ಕ್ಲೋನ್ ಮಾಡಿ ಓದುತ್ತದೆ `azure.yaml`.

---

## ಹಂತ 1: ರೆಪೊಸಿಟರಿಯ ಮೂಲ ವಿನ್ಯಾಸ ಸಿದ್ಧಪಡಿಸಿ

ಫೋಲ್ಡರ್ ವಿನ್ಯಾಸವನ್ನು ಕೈಯಾರೆ ರಚಿಸಿ ಅಥವಾ ಕನಿಷ್ಠ ಟೆಂಪ್ಲೇಟ್‌ನಿಂದ ಪ್ರಾರಂಭಿಸಿ ಅದನ್ನು ಸಂಪಾದಿಸಿ:

```bash
mkdir my-azd-template && cd my-azd-template
git init

# Create the standard layout
mkdir -p src infra
```

ಸಾಮಾನ್ಯವಾಗಿ ಪೂರ್ಣಗೊಂಡ ವಿನ್ಯಾಸ ಹೀಗಿರುತ್ತದೆ:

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

## ಹಂತ 2: ಬರೆಯಿರಿ `azure.yaml`

ಇದು ಟೆಂಪ್ಲೇಟ್‌ನ ಮುಖ್ಯ ಭಾಗ. ಏನನ್ನು ಮತ್ತು ಹೇಗೆ ನಿಯೋಜಿಸಬೇಕೆಂದು ಇದು azd ಗೆ ತಿಳಿಸುತ್ತದೆ:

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

> ಗ್ಯಾಲರಿ ಟೆಲಿಮೆಟ್ರಿ ಬಳಕೆಯನ್ನು ಎಣಿಸಲು ಬಳಸುವ ಕ್ಷೇತ್ರ `metadata.template` ಕ್ಷೇತ್ರವಾಗಿದೆ. ಈ `name@version` ಸಂಪ್ರದಾಯವನ್ನು ಅನುಸರಿಸಿ.

---

## ಹಂತ 3: ಮೂಲಸೌಕರ್ಯವನ್ನು ಪ್ಯಾರಾಮೀಟರ್‌ಗೊಳಿಸಿ

ಒಂದು *ಮರುಬಳಕೆ ಮಾಡಬಹುದಾದ* ಟೆಂಪ್ಲೇಟ್‌ಗೆ ಅತ್ಯಂತ ಮುಖ್ಯವಾದ ನಿಯಮ: **ಹೆಸರುಗಳು, ಪ್ರದೇಶಗಳು ಅಥವಾ ಚಂದಾದಾರಿಕೆ-ನಿರ್ದಿಷ್ಟ ಮೌಲ್ಯಗಳನ್ನು ಎಂದಿಗೂ ಹಾರ್ಡ್‌ಕೋಡ್ ಮಾಡಬೇಡಿ.** ಪ್ಯಾರಾಮೀಟರ್‌ಗಳು ಮತ್ತು ಸಂಪನ್ಮೂಲ ಟೋಕನ್ ವಿನ್ಯಾಸವನ್ನು ಬಳಸಿ; ಆಗ ಅದೇ ಟೆಂಪ್ಲೇಟ್ ಯಾರ ಚಂದಾದಾರಿಕೆಯಲ್ಲಾದರೂ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ.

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

ಈ ಟೆಂಪ್ಲೇಟ್ ಅನ್ನು ಸ್ನೇಹಪರವಾಗಿಸುವ ಎರಡು ಅಂಶಗಳು:

1. **`azd-env-name` ಟ್ಯಾಗ್** — ಪ್ರತಿ ಪರಿಸರದ ಸಂಪನ್ಮೂಲಗಳನ್ನು ಪತ್ತೆಹಚ್ಚಲು ಮತ್ತು ಸ್ವಚ್ಛಗೊಳಿಸಲು azd ಇದನ್ನು ಬಳಸುತ್ತದೆ.
2. **`uniqueString(...)` ಸಂಪನ್ಮೂಲ ಟೋಕನ್** — ಘರ್ಷಣೆಗಳನ್ನು ಕಡಿಮೆ ಮಾಡಲು ಸ್ಥಿರವಾದ ಹ್ಯಾಶ್ ಪ್ರತ್ಯಯವನ್ನು ಸೃಷ್ಟಿಸುತ್ತದೆ; ಇದು ಜಾಗತಿಕ ವಿಶಿಷ್ಟತೆಯ ಖಾತರಿ ಅಲ್ಲ.

ಕಾಣೆಯಾದ `modules/web.bicep` ಇವುಗಳನ್ನು ಸ್ವೀಕರಿಸಬೇಕು `name`, `location`, ಮತ್ತು `tags`, Container Apps ಪರಿಸರವನ್ನು ಒದಗಿಸಬೇಕು/ರಿಜಿಸ್ಟ್ರಿ ಮತ್ತು ಅಪ್ಲಿಕೇಶನ್, ಅಪ್ಲಿಕೇಶನ್‌ಗೆ `azd-service-name: web`ಟ್ಯಾಗ್ ಹಾಕಬೇಕು ಮತ್ತು `uri`ಅನ್ನು ರಫ್ತು ಮಾಡಬೇಕು. ಆಯ್ಕೆ ಮಾಡಿದ ಬಿಲ್ಡ್‌ಗೆ ಅಗತ್ಯವಿರುವ ರಿಜಿಸ್ಟ್ರಿ ಮೌಲ್ಯಗಳನ್ನೂ ಇದು ಒದಗಿಸಬೇಕು/ನಿಯೋಜನೆ ಪ್ರಕ್ರಿಯೆಗೆ (ಉದಾಹರಣೆಗೆ `AZURE_CONTAINER_REGISTRY_ENDPOINT` ರೂಟ್ ಮಾಡ್ಯೂಲ್‌ನಿಂದ). ಎಂಡ್‌ಪಾಯಿಂಟ್ ಔಟ್‌ಪುಟ್ ಮಾತ್ರ ಇದ್ದರೆ ಸೇವಾ ಅನ್ವೇಷಣೆ, ಅಪ್ಲಿಕೇಶನ್ ಸೆಟ್ಟಿಂಗ್‌ಗಳು ಅಥವಾ ರಿಜಿಸ್ಟ್ರಿ ದೃಢೀಕರಣ ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಹೊಂದಿಕೆಯಾಗುವುದಿಲ್ಲ.

ಪರಿಸರದಿಂದ azd ಸೇರಿಸುವ ಮೌಲ್ಯಗಳನ್ನು ಓದುವ ಹೊಂದಾಣಿಕೆಯ ಪ್ಯಾರಾಮೀಟರ್‌ಗಳ ಫೈಲ್ ಒದಗಿಸಿ:

ಕೆಳಗಿನದನ್ನು ಹೀಗೆ ಉಳಿಸಿ `infra/main.parameters.json`:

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

ಪ್ರಸ್ತುತ ಪರಿಸರದಿಂದ azd ಸ್ವಯಂಚಾಲಿತವಾಗಿ `${AZURE_ENV_NAME}` ಮತ್ತು `${AZURE_LOCATION}` ಅನ್ನು ಬದಲಿಸುತ್ತದೆ.

---

## ಹಂತ 4: ನಿಮ್ಮ ಟೆಂಪ್ಲೇಟ್ ಅನ್ನು ಸ್ಥಳೀಯವಾಗಿ ಪರೀಕ್ಷಿಸಿ

ಹಂಚಿಕೊಳ್ಳುವ ಮೊದಲು, ಹೊಸ ಸ್ಥಿತಿಯಿಂದ ಟೆಂಪ್ಲೇಟ್ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ ಎಂಬುದನ್ನು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ.

**ಸ್ಥಳೀಯ ಫೋಲ್ಡರ್‌ನಿಂದ ಪರೀಕ್ಷಿಸಿ** (Git push ಅಗತ್ಯವಿಲ್ಲ):

```bash
# From an empty directory, initialize using your local template path
mkdir /tmp/test-run && cd /tmp/test-run
azd init --template /path/to/my-azd-template .

# Provision + deploy end to end
azd auth login
azd up
```

**ನಂತರ ಸಂಪನ್ಮೂಲಗಳನ್ನು ತೆಗೆದುಹಾಕುವುದನ್ನೂ ಪರೀಕ್ಷಿಸಿ**—ಉತ್ತಮ ಟೆಂಪ್ಲೇಟ್ ಎಲ್ಲವನ್ನೂ ಸಂಪೂರ್ಣವಾಗಿ ಸ್ವಚ್ಛಗೊಳಿಸುತ್ತದೆ:

```bash
azd down --force --purge
```

ಇದಾದರೂ `azd down` ಕೆಲವು ಸಂಪನ್ಮೂಲಗಳನ್ನು ಉಳಿಸಿದರೆ, ಪರಿಸರದ/ಸಂಪನ್ಮೂಲ ಗುಂಪಿನ ಪತ್ತೆ, ಬಾಹ್ಯ/ಹಂಚಿಕೊಂಡ ಸಂಪನ್ಮೂಲಗಳು, ಅನುಮತಿಗಳು, ಲಾಕ್‌ಗಳು ಮತ್ತು ಪರ್ಜ್ ರಕ್ಷಣೆಯನ್ನು ಪರಿಶೀಲಿಸಿ. `--purge` ಸ್ಥಳೀಯ `.azure/` ಸ್ಥಿತಿಯನ್ನು ಅಳಿಸುವುದಿಲ್ಲ.

> **ಸಲಹೆ:** ಕಾಣೆಯಾದ ಎಲ್ಲಾ ಫೈಲ್‌ಗಳನ್ನು ಒದಗಿಸಿದ ನಂತರ, ಮೊದಲು `azd provision --preview` ಚಲಾಯಿಸಿ. ಪೂರ್ವವೀಕ್ಷಣೆಗೆ ಮೊದಲು ಹುಕ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸಿ; ಅವು ಅಡ್ಡಪರಿಣಾಮ ಉಂಟುಮಾಡುವ ಆಜ್ಞೆಗಳನ್ನು ಕಾರ್ಯಗತಗೊಳಿಸಬಹುದು. ಪೂರ್ವವೀಕ್ಷಣೆ ಬೆಲೆಯ ಅಂದಾಜೂ ಅಲ್ಲ, ಒದಗಿಸುವಿಕೆ ಯಶಸ್ವಿಯಾಗುತ್ತದೆ ಎಂಬ ಖಾತರಿಯೂ ಅಲ್ಲ.

---

## ಹಂತ 5: ಟೆಂಪ್ಲೇಟ್ ಪ್ರಕಟಿಸಿ

ರೆಪೊಸಿಟರಿಯನ್ನು GitHub ಗೆ ಪುಶ್ ಮಾಡಿ (ಇತರರು ಬಳಸಬೇಕೆಂದಿದ್ದರೆ ಸಾರ್ವಜನಿಕವಾಗಿರಲಿ):

```bash
# Return to the SOURCE template folder, not /tmp/test-run.
# Review .gitignore and staged content; never commit .azure/ or secrets.
git add azure.yaml infra src README.md .gitignore
git commit -m "Add reusable azd template"
gh repo create my-azd-template --public --source=. --push
```

ಈಗ ಯಾರಾದರೂ ಇದನ್ನು ಬಳಸಬಹುದು:

```bash
azd init --template your-github-username/my-azd-template .
```

---

## ಹಂತ 6 (ಐಚ್ಛಿಕ): Awesome AZD ಗೆ ಸಲ್ಲಿಸಿ

ಈ [Awesome AZD ಗ್ಯಾಲರಿ](https://azure.github.io/awesome-azd/) ಸಮುದಾಯ ಟೆಂಪ್ಲೇಟ್‌ಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡುತ್ತದೆ. ಪಟ್ಟಿಗೆ ಸೇರಲು ನಿಮ್ಮ ರೆಪೊದಲ್ಲಿ ಇವು ಇರಬೇಕು:

- ✅ ಸ್ಪಷ್ಟವಾದ `README.md` ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು, ಆರ್ಕಿಟೆಕ್ಚರ್ ರೇಖಾಚಿತ್ರ ಮತ್ತು ವೆಚ್ಚದ ಟಿಪ್ಪಣಿಗಳೊಂದಿಗೆ
- ✅ ಕಾರ್ಯನಿರ್ವಹಿಸುವ `azure.yaml` ಜೊತೆಗೆ `metadata.template`
- ✅ ಹೊಸ ಚಂದಾದಾರಿಕೆಯಲ್ಲಿ ಸರಾಗವಾಗಿ ಸಂಪನ್ಮೂಲ ಒದಗಿಸುವ ಮೂಲಸೌಕರ್ಯ
- ✅ ಒಂದು `LICENSE` ಫೈಲ್
- ✅ (ಶಿಫಾರಸು ಮಾಡಲಾಗಿದೆ) ಒಂದು `.devcontainer/` ಒಂದು-ಕ್ಲಿಕ್ Codespaces ಗಾಗಿ

ಕೊಡುಗೆ ಮಾರ್ಗದರ್ಶಿಯನ್ನು ಅನುಸರಿಸಿ, ಗ್ಯಾಲರಿಯ ಡೇಟಾ ಫೈಲ್‌ಗೆ ನಿಮ್ಮ ಟೆಂಪ್ಲೇಟ್ ಸೇರಿಸುವ ಪುಲ್ ರಿಕ್ವೆಸ್ಟ್ ತೆರೆಯುವ ಮೂಲಕ ಸಲ್ಲಿಸಿ: [Awesome AZD ರೆಪೊಸಿಟರಿ](https://github.com/Azure/awesome-azd).

---

## ಸಾಮಾನ್ಯ ಸಮಸ್ಯೆಗಳು

| ಸಮಸ್ಯೆ | ಪರಿಹಾರ |
|---------|-----|
| ಹಾರ್ಡ್‌ಕೋಡ್ ಮಾಡಿದ ಸಂಪನ್ಮೂಲ ಹೆಸರುಗಳು | ಇದನ್ನು ಬಳಸಿ `uniqueString()` ಸಂಪನ್ಮೂಲ ಟೋಕನ್ |
| `azd down` ಸಂಪನ್ಮೂಲಗಳು ಉಳಿದುಕೊಳ್ಳುತ್ತವೆ | ಪ್ರತಿಯೊಂದು ಸಂಪನ್ಮೂಲಕ್ಕೂ ಟ್ಯಾಗ್ ಹಾಕಿ (ಅಥವಾ ಸಂಪನ್ಮೂಲ ಗುಂಪಿಗೆ) ಇದರೊಂದಿಗೆ `azd-env-name` |
| ನಿಮಗಾಗಿ ಕಾರ್ಯನಿರ್ವಹಿಸುವ ಟೆಂಪ್ಲೇಟ್ ಇತರರಿಗೆ ವಿಫಲವಾಗುತ್ತದೆ | ಚಂದಾದಾರಿಕೆ IDಗಳು, ಟೆನಂಟ್ IDಗಳು ಮತ್ತು ಪ್ರದೇಶದ ಊಹೆಗಳನ್ನು ತೆಗೆದುಹಾಕಿ |
| ಔಟ್‌ಪುಟ್‌ಗಳು ಅಪ್ಲಿಕೇಶನ್‌ಗೆ ಜೋಡಿಸಿಲ್ಲ | ಹೊಂದಿಸಿ `azd-service-name`/`resourceName` ನಿಯೋಜನೆಗಾಗಿ, ಔಟ್‌ಪುಟ್‌ಗಳನ್ನು ಅಪ್ಲಿಕೇಶನ್ ಸೆಟ್ಟಿಂಗ್‌ಗಳಿಗೆ ಸ್ಪಷ್ಟವಾಗಿ ಮ್ಯಾಪ್ ಮಾಡಿ |
| ಗ್ಯಾಲರಿ ಸಲ್ಲಿಕೆ ತಿರಸ್ಕೃತವಾಗಿದೆ | ಸೇರಿಸಿ `README.md`, `LICENSE`, ಮತ್ತು `metadata.template` |

---

## ಸಾರಾಂಶ

- ಟೆಂಪ್ಲೇಟ್ ಎಂದರೆ `azure.yaml`, `infra/`ಮತ್ತು ನಿಮ್ಮ ಕೋಡ್ ಹೊಂದಿರುವ Git ರೆಪೊ ಅಷ್ಟೇ.
- ಹೆಸರುಗಳು, ಪ್ರದೇಶಗಳು ಮತ್ತು IDಗಳು ಸೇರಿದಂತೆ ಎಲ್ಲವನ್ನೂ ಪ್ಯಾರಾಮೀಟರ್‌ಗೊಳಿಸಿ—ಹೀಗಾಗಿ ಅದು ಎಲ್ಲಿಯೂ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ.
- ಸಂಪನ್ಮೂಲಗಳಿಗೆ ಯಾವಾಗಲೂ `azd-env-name` ಇದರೊಂದಿಗೆ ಟ್ಯಾಗ್ ಹಾಕಿ; ಆಗ `azd down` ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ.
- ಪ್ರಕಟಿಸುವ ಮೊದಲು ಸ್ಥಳೀಯವಾಗಿ `azd init --template <local-path>` ಬಳಸಿ ಪರೀಕ್ಷಿಸಿ.
- Awesome AZD ಗೆ ಸಲ್ಲಿಸಲು ಮೆಟಾಡೇಟಾ ಮತ್ತು README ಸೇರಿಸಿ.

---

## 🔗 ನ್ಯಾವಿಗೇಶನ್

| ದಿಕ್ಕು | ಸಂಪನ್ಮೂಲ |
|-----------|----------|
| **ಹಿಂದಿನದು** | [ನಿಯೋಜನೆ ಮಾರ್ಗದರ್ಶಿ](deployment-guide.md) |
| **ಅಧ್ಯಾಯ ಮುಖಪುಟ** | [ಅಧ್ಯಾಯ 4: ಕೋಡ್ ರೂಪದಲ್ಲಿನ ಮೂಲಸೌಕರ್ಯ](README.md) |
| **ಮುಂದಿನ ಅಧ್ಯಾಯ** | [ಅಧ್ಯಾಯ 5: ಬಹು-ಏಜೆಂಟ್ ಪರಿಹಾರಗಳು](../chapter-05-multi-agent/README.md) |

## 📖 ಸಂಬಂಧಿತ ಸಂಪನ್ಮೂಲಗಳು

- [ಸಂಪನ್ಮೂಲಗಳನ್ನು ಒದಗಿಸುವುದು](provisioning.md)
- [Awesome AZD ಗ್ಯಾಲರಿ](https://azure.github.io/awesome-azd/)
- [ಅಧಿಕೃತ azd ಟೆಂಪ್ಲೇಟ್ ದಸ್ತಾವೇಜೀಕರಣ](https://learn.microsoft.com/azure/developer/azure-developer-cli/make-azd-compatible)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->