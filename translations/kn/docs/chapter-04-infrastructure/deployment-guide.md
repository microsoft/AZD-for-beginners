# ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್ ಮಾರ್ಗದರ್ಶಿ - AZD ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್‌ಗಳಲ್ಲಿ ಪಾರಂಗತರಾಗುವುದು

**ಅಧ್ಯಾಯ ನ್ಯಾವಿಗೇಶನ್:**
- **📚 ಕೋರ್ಸ್ ಮುಖಪುಟ**: [ಆರಂಭಿಕರಿಗಾಗಿ AZD](../../README.md)
- **📖 ಪ್ರಸ್ತುತ ಅಧ್ಯಾಯ**: ಅಧ್ಯಾಯ 4 - ಕೋಡ್‌ನಂತೆ ಮೂಲಸೌಕರ್ಯ ಮತ್ತು ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್
- **⬅️ ಹಿಂದಿನ ಅಧ್ಯಾಯ**: [ಅಧ್ಯಾಯ 3: ಸಂರಚನೆ](../chapter-03-configuration/configuration.md)
- **➡️ ಮುಂದಿನದು**: [ಸಂಪನ್ಮೂಲಗಳ ಒದಗಿಸುವಿಕೆ](provisioning.md)
- **🧩 ಈ ಅಧ್ಯಾಯದಲ್ಲಿಯೂ**: [ನಿಮ್ಮದೇ ಟೆಂಪ್ಲೇಟ್ ರಚಿಸುವುದು](custom-templates.md)
- **🚀 ಮುಂದಿನ ಅಧ್ಯಾಯ**: [ಅಧ್ಯಾಯ 5: ಬಹು-ಏಜೆಂಟ್ AI ಪರಿಹಾರಗಳು](../../examples/retail-scenario.md)

## ಪರಿಚಯ

> ಇದಕ್ಕೆ ಅನುಗುಣವಾಗಿ ಪರಿಶೀಲಿಸಲಾಗಿದೆ `azd 1.37.2` (ನವೆಂಬರ್ 2026). ಕಮಾಂಡ್‌ಗಳು Bash ಬಳಸುತ್ತವೆ; JSON ಉದಾಹರಣೆಗಳಿಗೆ `jq`. ಸ್ಪಷ್ಟವಾಗಿ ಆರಂಭಿಸಲಾದ todo ಅಭ್ಯಾಸವನ್ನು ಹೊರತುಪಡಿಸಿ, ಮುಂದುವರಿದ ಉದಾಹರಣೆಗಳು **ಏಕೀಕರಣದ ತುಣುಕುಗಳು**: ನಿಮ್ಮದೇ ಮೂಲ ಕೋಡ್, ಮೂಲಸೌಕರ್ಯ, ಪರೀಕ್ಷೆಗಳು ಮತ್ತು ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳನ್ನು ಒದಗಿಸಿ. ಈ ಪರಿಶೀಲನೆಯಲ್ಲಿ ಯಾವುದೇ Azure ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್‌ಗಳನ್ನು ನಡೆಸಲಾಗಿಲ್ಲ.

ಈ ಸಮಗ್ರ ಮಾರ್ಗದರ್ಶಿ, ಒಂದೇ ಮೂಲಭೂತ ಕಮಾಂಡ್‌ನ ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್‌ಗಳಿಂದ ಕಸ್ಟಮ್ ಹುಕ್‌ಗಳು, ಹಲವು ಪರಿಸರಗಳು ಮತ್ತು CI/CD ಏಕೀಕರಣದೊಂದಿಗೆ ನಡೆಯುವ ಮುಂದುವರಿದ ಉತ್ಪಾದನಾ ಸನ್ನಿವೇಶಗಳವರೆಗೆ, Azure Developer CLI ಬಳಸಿ ಅಪ್ಲಿಕೇಶನ್‌ಗಳನ್ನು ಡಿಪ್ಲಾಯ್ ಮಾಡುವ ಕುರಿತು ನೀವು ತಿಳಿಯಬೇಕಾದ ಎಲ್ಲವನ್ನೂ ಒಳಗೊಂಡಿದೆ. ಪ್ರಾಯೋಗಿಕ ಉದಾಹರಣೆಗಳು ಮತ್ತು ಉತ್ತಮ ಅಭ್ಯಾಸಗಳೊಂದಿಗೆ ಸಂಪೂರ್ಣ ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್ ಜೀವನಚಕ್ರದಲ್ಲಿ ಪಾರಂಗತರಾಗಿ.

## ಕಲಿಕೆಯ ಗುರಿಗಳು

ಈ ಮಾರ್ಗದರ್ಶಿಯನ್ನು ಪೂರ್ಣಗೊಳಿಸಿದ ನಂತರ, ನೀವು:
- ಎಲ್ಲ Azure Developer CLI ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್ ಕಮಾಂಡ್‌ಗಳು ಮತ್ತು ಕಾರ್ಯವಿಧಾನಗಳಲ್ಲಿ ಪಾರಂಗತರಾಗುತ್ತೀರಿ
- ಒದಗಿಸುವಿಕೆಯಿಂದ ಮೇಲ್ವಿಚಾರಣೆಯವರೆಗಿನ ಸಂಪೂರ್ಣ ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್ ಜೀವನಚಕ್ರವನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳುತ್ತೀರಿ
- ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್‌ಗೂ ಮುನ್ನ ಮತ್ತು ನಂತರದ ಸ್ವಯಂಚಾಲಿತ ಕಾರ್ಯಗಳಿಗಾಗಿ ಕಸ್ಟಮ್ ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್ ಹುಕ್‌ಗಳನ್ನು ಅಳವಡಿಸುತ್ತೀರಿ
- ಪರಿಸರ-ನಿರ್ದಿಷ್ಟ ನಿಯತಾಂಕಗಳೊಂದಿಗೆ ಹಲವು ಪರಿಸರಗಳನ್ನು ಸಂರಚಿಸುತ್ತೀರಿ
- ಬ್ಲೂ-ಗ್ರೀನ್ ಮತ್ತು ಕ್ಯಾನರಿ ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್‌ಗಳೂ ಸೇರಿದಂತೆ ಮುಂದುವರಿದ ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್ ತಂತ್ರಗಳನ್ನು ಹೊಂದಿಸುತ್ತೀರಿ
- azd ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್‌ಗಳನ್ನು CI/CD ಪೈಪ್‌ಲೈನ್‌ಗಳು ಮತ್ತು DevOps ಕಾರ್ಯವಿಧಾನಗಳೊಂದಿಗೆ ಸಂಯೋಜಿಸುತ್ತೀರಿ

## ಕಲಿಕೆಯ ಫಲಿತಾಂಶಗಳು

ಪೂರ್ಣಗೊಳಿಸಿದ ನಂತರ, ನೀವು ಈ ಕೆಳಗಿನವುಗಳನ್ನು ಮಾಡಲು ಸಾಧ್ಯವಾಗುತ್ತದೆ:
- ಎಲ್ಲ azd ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್ ಕಾರ್ಯವಿಧಾನಗಳನ್ನು ಸ್ವತಂತ್ರವಾಗಿ ನಡೆಸಿ ಸಮಸ್ಯೆ ಪರಿಹರಿಸುವುದು
- ಹುಕ್‌ಗಳನ್ನು ಬಳಸಿ ಕಸ್ಟಮ್ ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್ ಸ್ವಯಂಚಾಲಿತೀಕರಣವನ್ನು ವಿನ್ಯಾಸಗೊಳಿಸಿ ಅಳವಡಿಸುವುದು
- ಸೂಕ್ತ ಭದ್ರತೆ ಮತ್ತು ಮೇಲ್ವಿಚಾರಣೆಯೊಂದಿಗೆ ಉತ್ಪಾದನೆಗೆ ಸಿದ್ಧವಾದ ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್‌ಗಳನ್ನು ಸಂರಚಿಸುವುದು
- ಸಂಕೀರ್ಣ ಬಹು-ಪರಿಸರ ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್ ಸನ್ನಿವೇಶಗಳನ್ನು ನಿರ್ವಹಿಸುವುದು
- ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್ ಕಾರ್ಯಕ್ಷಮತೆಯನ್ನು ಉತ್ತಮಗೊಳಿಸಿ ರೋಲ್‌ಬ್ಯಾಕ್ ತಂತ್ರಗಳನ್ನು ಅಳವಡಿಸುವುದು
- azd ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್‌ಗಳನ್ನು ಉದ್ಯಮದ DevOps ಅಭ್ಯಾಸಗಳಲ್ಲಿ ಸಂಯೋಜಿಸುವುದು

## ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್ ಅವಲೋಕನ

Azure Developer CLI ಹಲವು ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್ ಕಮಾಂಡ್‌ಗಳನ್ನು ಒದಗಿಸುತ್ತದೆ:
- `azd up` - ಸಂಪೂರ್ಣ ಕಾರ್ಯಪ್ರವಾಹ (ಒದಗಿಸುವಿಕೆ + ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್)
- `azd provision` - ರಚಿಸಿ/Azure ಸಂಪನ್ಮೂಲಗಳನ್ನು ಮಾತ್ರ ನವೀಕರಿಸಿ
- `azd deploy` - ಅಪ್ಲಿಕೇಶನ್ ಕೋಡ್ ಮಾತ್ರ ಡಿಪ್ಲಾಯ್ ಮಾಡಿ
- `azd package` - ಅಪ್ಲಿಕೇಶನ್‌ಗಳನ್ನು ನಿರ್ಮಿಸಿ ಪ್ಯಾಕೇಜ್ ಮಾಡಿ

## ಮೂಲಭೂತ ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್ ಕಾರ್ಯಪ್ರವಾಹಗಳು

### ಸಂಪೂರ್ಣ ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್ (azd up)
ಹೊಸ ಪ್ರಾಜೆಕ್ಟ್‌ಗಳಿಗೆ ಅತ್ಯಂತ ಸಾಮಾನ್ಯವಾದ ಕಾರ್ಯಪ್ರವಾಹ:
```bash
# Deploy everything from scratch
azd up

# Deploy with specific environment
azd up --environment production

# Configure a location for the selected environment before first provisioning
azd env set AZURE_LOCATION westus2
# SKU changes must be wired into your template's parameter file/Bicep.
azd up
```

### ಮೂಲಸೌಕರ್ಯ-ಮಾತ್ರ ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್
ನೀವು Azure ಸಂಪನ್ಮೂಲಗಳನ್ನು ಮಾತ್ರ ನವೀಕರಿಸಬೇಕಾದಾಗ:
```bash
# Provision/update infrastructure
azd provision

# Provision with dry-run to preview changes
azd provision --preview

# Provisioning applies infrastructure, not an azure.yaml service selection.
# In a configured layered project, use: azd provision <layer-name>
```

### ಕೋಡ್-ಮಾತ್ರ ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್
ತ್ವರಿತ ಅಪ್ಲಿಕೇಶನ್ ನವೀಕರಣಗಳಿಗಾಗಿ:
```bash
# Deploy all services
azd deploy

# Expected output:
# Deploying services (azd deploy)
# - web: Deploying... Done
# - api: Deploying... Done
# SUCCESS: Your deployment completed in 2 minutes 15 seconds

# Deploy specific service
azd deploy web
azd deploy api

# Docker build arguments belong in azure.yaml: services.api.docker.buildArgs
# They are not an azd deploy --build-arg flag.

# Verify deployment
azd show --output json | jq '.services'
```

### ✅ ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್ ಪರಿಶೀಲನೆ

ಯಾವುದೇ ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್‌ನ ನಂತರ, ಅದು ಯಶಸ್ವಿಯಾಗಿದೆ ಎಂದು ಪರಿಶೀಲಿಸಿ:

```bash
# Inspect configured service targets and ingress URLs (not a health check)
azd show

# Test health endpoints
WEB_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
API_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')

curl -f "$WEB_URL" || { echo "❌ Web request failed"; exit 1; }
# For the todo-nodejs-mongo template, /lists exists; /health does not.
curl -f "$API_URL/lists" || { echo "❌ API request failed"; exit 1; }

# Monitor for errors (opens in browser by default)
azd monitor --logs
```

**ಯಶಸ್ಸಿನ ಮಾನದಂಡಗಳು:**
- ✅ `azd show` ನಿರೀಕ್ಷಿತ ಸೇವಾ ಗುರಿಗಳ/URL‌ಗಳನ್ನು ತಲುಪುತ್ತದೆ
- ✅ ನೈಜ ಅಪ್ಲಿಕೇಶನ್ ಮಾರ್ಗಗಳಿಗೆ ಕಳುಹಿಸಿದ ವಿನಂತಿಗಳು ನಿರೀಕ್ಷಿತ ಸ್ಥಿತಿ ಮತ್ತು ಪ್ರತಿಕ್ರಿಯೆಯ ವಿಷಯವನ್ನು ನೀಡುತ್ತವೆ
- ಕಳೆದ 5 ನಿಮಿಷಗಳಲ್ಲಿ ಯಾವುದೇ ದೋಷ ಲಾಗ್‌ಗಳಿಲ್ಲ
- ಪರೀಕ್ಷಾ ವಿನಂತಿಗಳಿಗೆ ಅಪ್ಲಿಕೇಶನ್ ಪ್ರತಿಕ್ರಿಯಿಸುತ್ತದೆ

## 🏗️ ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್ ಪ್ರಕ್ರಿಯೆಯನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳುವುದು

### ಹುಕ್‌ಗಳಿಗೆ ಹೊಸಬರೇ? ಇಲ್ಲಿಂದ ಆರಂಭಿಸಿ

ಒಂದು **ಹುಕ್** ಎಂದರೆ, ಒದಗಿಸುವಿಕೆಯ ಮೊದಲು ಅಥವಾ ನಂತರ, ಮತ್ತು ನಿಮ್ಮ ಕೋಡ್ ಡಿಪ್ಲಾಯ್ ಮಾಡುವ ಮೊದಲು ಅಥವಾ ನಂತರ, ಡಿಪ್ಲಾಯ್ ಪ್ರಕ್ರಿಯೆಯ ನಿರ್ದಿಷ್ಟ ಕ್ಷಣದಲ್ಲಿ azd ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಚಲಾಯಿಸುವ ಕಮಾಂಡ್. ಡೇಟಾಬೇಸ್‌ಗೆ ಆರಂಭಿಕ ಡೇಟಾ ಸೇರಿಸುವುದು, ಮೈಗ್ರೇಶನ್‌ಗಳನ್ನು ನಡೆಸುವುದು, ಅಸೆಟ್‌ಗಳನ್ನು ನಿರ್ಮಿಸುವುದು ಅಥವಾ ಲೈವ್ ಅಪ್ಲಿಕೇಶನ್‌ನ ಹೊಗೆ ಪರೀಕ್ಷೆ ನಡೆಸುವಂತಹ ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್ ಸುತ್ತಲಿನ ಸಣ್ಣ ಕೆಲಸಗಳನ್ನು ಸ್ವಯಂಚಾಲಿತಗೊಳಿಸಲು ಇವು ನೆರವಾಗುತ್ತವೆ.

| ಹುಕ್ | ಚಾಲನೆಯಾಗುವ ಸಮಯ… | ಸಾಮಾನ್ಯ ಬಳಕೆ |
|------|-------|------------|
| `preprovision` | ಸಂಪನ್ಮೂಲಗಳನ್ನು ರಚಿಸುವ ಮೊದಲು | ಪೂರ್ವಾಪೇಕ್ಷೆಗಳನ್ನು ಪರಿಶೀಲಿಸಿ, ರಿಜಿಸ್ಟ್ರಿಗೆ ಸೈನ್ ಇನ್ ಮಾಡಿ |
| `postprovision` | ಸಂಪನ್ಮೂಲಗಳು ಸೃಷ್ಟಿಯಾದ ನಂತರ | ಸಂಪನ್ಮೂಲಗಳನ್ನು ಸಂರಚಿಸಿ, ಡೇಟಾಬೇಸ್ ಹೊಂದಿಸಿ |
| `predeploy` | ಕೋಡ್ ಡಿಪ್ಲಾಯ್ ಮಾಡುವ ಮೊದಲು | ಫ್ರಂಟ್-ಎಂಡ್ ಅಸೆಟ್‌ಗಳನ್ನು ನಿರ್ಮಿಸಿ, ಯುನಿಟ್ ಪರೀಕ್ಷೆಗಳನ್ನು ನಡೆಸಿ |
| `postdeploy` | ಕೋಡ್ ಲೈವ್ ಆದ ನಂತರ | DB ಮೈಗ್ರೇಶನ್‌ಗಳನ್ನು ನಡೆಸಿ, ಎಂಡ್‌ಪಾಯಿಂಟ್‌ನ ಹೊಗೆ ಪರೀಕ್ಷೆ ಮಾಡಿ |

ಹುಕ್‌ಗಳು ನಿಮ್ಮ `azure.yaml`ನಲ್ಲಿ ಇರುತ್ತವೆ. ಇಲ್ಲಿ ಸಾಧ್ಯವಾದಷ್ಟು ಸರಳವಾದ ಉದಾಹರಣೆ ಇದೆ—ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್‌ನ ನಂತರ ಒಂದು ಸಂದೇಶವನ್ನು ಮುದ್ರಿಸುತ್ತದೆ:

```yaml
# azure.yaml
hooks:
  postdeploy:
    shell: sh
    run: echo "Deployment finished! 🎉"
```

ಅಷ್ಟೇ—ಮುಂದಿನ ಬಾರಿ ನೀವು `azd up`ಚಲಾಯಿಸಿದಾಗ, ಸಂದೇಶವು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಮುದ್ರಣವಾಗುತ್ತದೆ. ಸಂಪೂರ್ಣ ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್ ನಡೆಸದೆಯೇ ಹುಕ್ ಅನ್ನು ಪ್ರತ್ಯೇಕವಾಗಿ ಚಲಾಯಿಸಬಹುದು; ಪರೀಕ್ಷೆಗೆ ಇದು ತುಂಬಾ ಉಪಯುಕ್ತ:

```bash
azd hooks run postdeploy
```

ಕೆಳಗಿನ ಹಂತಗಳು ನೈಜ ಜಗತ್ತಿನ ಹುಕ್‌ಗಳನ್ನು ತೋರಿಸುತ್ತವೆ (ಮೈಗ್ರೇಶನ್‌ಗಳು, ಪರೀಕ್ಷೆಗಳು, ಪರಿಶೀಲನೆ) ಪ್ರತಿ ಹಂತಕ್ಕೂ.

### ಹಂತ 1: ಒದಗಿಸುವಿಕೆ-ಪೂರ್ವ ಹುಕ್‌ಗಳು
```yaml
# azure.yaml
hooks:
  preprovision:
    shell: sh
    run: |
      echo "Validating configuration..."
      ./scripts/validate-prereqs.sh
      
      echo "Setting up secrets..."
      ./scripts/setup-secrets.sh
```

### ಹಂತ 2: ಮೂಲಸೌಕರ್ಯ ಒದಗಿಸುವಿಕೆ
- ಮೂಲಸೌಕರ್ಯ ಟೆಂಪ್ಲೇಟ್‌ಗಳನ್ನು ಓದುತ್ತದೆ (Bicep/Terraform)
- Azure ಸಂಪನ್ಮೂಲಗಳನ್ನು ರಚಿಸುತ್ತದೆ ಅಥವಾ ನವೀಕರಿಸುತ್ತದೆ
- ನೆಟ್‌ವರ್ಕಿಂಗ್ ಮತ್ತು ಭದ್ರತೆಯನ್ನು ಸಂರಚಿಸುತ್ತದೆ
- ಮೇಲ್ವಿಚಾರಣೆ ಮತ್ತು ಲಾಗಿಂಗ್ ಹೊಂದಿಸುತ್ತದೆ

### ಹಂತ 3: ಒದಗಿಸುವಿಕೆ-ನಂತರದ ಹುಕ್‌ಗಳು
```yaml
hooks:
  postprovision:
    shell: pwsh
    run: |
      Write-Host "Infrastructure ready, setting up databases..."
      ./scripts/setup-database.ps1
      
      Write-Host "Configuring application settings..."
      ./scripts/configure-app-settings.ps1
```

### ಹಂತ 4: ಅಪ್ಲಿಕೇಶನ್ ಪ್ಯಾಕೇಜಿಂಗ್
- ಅಪ್ಲಿಕೇಶನ್ ಕೋಡ್ ನಿರ್ಮಿಸುತ್ತದೆ
- ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್ ಆರ್ಟಿಫ್ಯಾಕ್ಟ್‌ಗಳನ್ನು ರಚಿಸುತ್ತದೆ
- ಗುರಿ ಪ್ಲಾಟ್‌ಫಾರ್ಮ್‌ಗಾಗಿ ಪ್ಯಾಕೇಜ್ ಮಾಡುತ್ತದೆ (ಕಂಟೇನರ್‌ಗಳು, ZIP ಫೈಲ್‌ಗಳು ಇತ್ಯಾದಿ.)

### ಹಂತ 5: ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್-ಪೂರ್ವ ಹುಕ್‌ಗಳು
```yaml
hooks:
  predeploy:
    shell: sh
    run: |
      echo "Running pre-deployment tests..."
      npm run test:unit
      
      echo "Database migrations..."
      npm run db:migrate
```

### ಹಂತ 6: ಅಪ್ಲಿಕೇಶನ್ ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್
- ಪ್ಯಾಕೇಜ್ ಮಾಡಿದ ಅಪ್ಲಿಕೇಶನ್‌ಗಳನ್ನು Azure ಸೇವೆಗಳಿಗೆ ಡಿಪ್ಲಾಯ್ ಮಾಡುತ್ತದೆ
- ಸಂರಚನಾ ಸೆಟ್ಟಿಂಗ್‌ಗಳನ್ನು ನವೀಕರಿಸುತ್ತದೆ
- ಸೇವೆಗಳನ್ನು/ಪ್ರಾರಂಭಿಸುತ್ತದೆ/ಮರುಪ್ರಾರಂಭಿಸುತ್ತದೆ

### ಹಂತ 7: ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್-ನಂತರದ ಹುಕ್‌ಗಳು
```yaml
hooks:
  postdeploy:
    shell: sh
    run: |
      echo "Running integration tests..."
      npm run test:integration
      
      echo "Warming up applications..."
      curl --fail "$WEB_URL/health"
```

### ಹುಕ್ ದೋಷಗಳನ್ನು ನಿರ್ವಹಿಸುವುದು

ಪೂರ್ವನಿಯೋಜಿತವಾಗಿ, **ಹುಕ್ ಕಮಾಂಡ್ ಶೂನ್ಯವಲ್ಲದ ಕೋಡ್‌ನೊಂದಿಗೆ ನಿರ್ಗಮಿಸಿದರೆ, azd ಸಂಪೂರ್ಣ ಕಾರ್ಯಾಚರಣೆಯನ್ನು ನಿಲ್ಲಿಸುತ್ತದೆ.** ಸಾಮಾನ್ಯವಾಗಿ ನಿಮಗೆ ಬೇಕಾಗಿರುವುದೂ ಇದೇ—ಮೈಗ್ರೇಶನ್ ವಿಫಲವಾದರೆ, ದೋಷಯುಕ್ತ ಅಪ್ಲಿಕೇಶನ್ ಅನ್ನು ಬಿಡುಗಡೆ ಮಾಡುವ ಬದಲು ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್ ನಿಲ್ಲಬೇಕು. ಆದರೆ ಹುಕ್‌ಗಳನ್ನು ಎಚ್ಚರಿಕೆಯಿಂದ ಬರೆಯಬೇಕು ಎಂದರ್ಥ.

**1. ವೈಫಲ್ಯಗಳನ್ನು ಸ್ಪಷ್ಟವಾಗಿ ಮತ್ತು ಉದ್ದೇಶಪೂರ್ವಕವಾಗಿ ತೋರಿಸಿ.** ಹುಕ್‌ನ ಕೊನೆಯ ಕಮಾಂಡ್ ಶೂನ್ಯವಲ್ಲದ ನಿರ್ಗಮನ ಕೋಡ್ ನೀಡಿದಾಗ ಅದು ವಿಫಲವಾಗುತ್ತದೆ. ಶೆಲ್ ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳಲ್ಲಿ, `set -e` ಸೇರಿಸಿ. ಇದರಿಂದ ವಿಫಲವಾದ ಮೊದಲ ಕಮಾಂಡ್‌ನಲ್ಲೇ ಹುಕ್ ನಿಲ್ಲುತ್ತದೆ; ಮೌನವಾಗಿ ಮುಂದುವರಿಯುವುದಿಲ್ಲ:

```yaml
hooks:
  predeploy:
    shell: sh
    run: |
      set -e                      # stop on the first error
      npm run test:unit           # if tests fail, the deploy halts here
      npm run db:migrate
```

**2. azd ನಿಲ್ಲಿಸದೆ ಹುಕ್ ವಿಫಲವಾಗಲು ಅನುಮತಿಸಿ.** ನಿರ್ಣಾಯಕವಲ್ಲದ ಹಂತಗಳಿಗಾಗಿ (ಐಚ್ಛಿಕ ಕ್ಯಾಶ್ ಸಿದ್ಧಗೊಳಿಸುವಿಕೆ ಅಥವಾ ಸಾಧ್ಯವಾದಷ್ಟು ಕಳುಹಿಸುವ ಅಧಿಸೂಚನೆ), ಇದನ್ನು ಹೊಂದಿಸಿ `continueOnError: true`. azd ವೈಫಲ್ಯವನ್ನು ಲಾಗ್ ಮಾಡುತ್ತದೆ, ಆದರೆ ಕಾರ್ಯ ಮುಂದುವರಿಸುತ್ತದೆ:

```yaml
hooks:
  postdeploy:
    shell: sh
    continueOnError: true         # a failure here won't fail 'azd up'
    run: curl -f "$WEB_URL/warmup"
```

**3. ಸಂಪೂರ್ಣ ಚಾಲನೆಯ ಮೊದಲು ಹುಕ್‌ಗಳನ್ನು ಪ್ರತ್ಯೇಕವಾಗಿ ಪರೀಕ್ಷಿಸಿ.** ಹುಕ್‌ನಲ್ಲಿನ ದೋಷವನ್ನು ಸರಿಪಡಿಸಲು ನೀವು `azd up` ಚಲಾಯಿಸುವ ಅಗತ್ಯವಿಲ್ಲ—ಅದನ್ನು ಪ್ರತ್ಯೇಕವಾಗಿ ಚಲಾಯಿಸಿ, ತ್ವರಿತವಾಗಿ ಪುನರಾವರ್ತಿಸಿ:

```bash
azd hooks run predeploy          # runs the matching project/service hooks
azd hooks run postdeploy --service api
```

**4. OS-ನಿರ್ದಿಷ್ಟ ಶೆಲ್‌ಗಳ ಬಗ್ಗೆ ಎಚ್ಚರದಿಂದಿರಿ.** ಬಳಸುವ ಹುಕ್ `shell: pwsh` ಅದನ್ನು ಚಲಾಯಿಸುವ ಯಂತ್ರದಲ್ಲಿ PowerShell ಸ್ಥಾಪಿತವಾಗಿರಬೇಕು (CI ಏಜೆಂಟ್‌ಗಳನ್ನೂ ಒಳಗೊಂಡಂತೆ). ಗರಿಷ್ಠ ಹೊಂದಾಣಿಕೆಗಾಗಿ `shell: sh` ಬಳಸಿ, ಅಥವಾ ಎರಡೂ ರೂಪಾಂತರಗಳನ್ನು ಒದಗಿಸಿ `windows` ಮತ್ತು `posix` :

```yaml
hooks:
  postprovision:
    posix:
      shell: sh
      run: ./scripts/setup.sh
    windows:
      shell: pwsh
      run: ./scripts/setup.ps1
```

> **ದೋಷನಿವಾರಣೆಯ ಸಲಹೆ:** ಇದರೊಂದಿಗೆ ಯಾವುದೇ azd ಕಮಾಂಡ್ ಚಲಾಯಿಸಿ `--debug` ನಿಖರವಾದ ಹುಕ್ ಕಮಾಂಡ್ ಸಾಲು ಮತ್ತು ಅದರ ಸಂಪೂರ್ಣ ಔಟ್‌ಪುಟ್ ನೋಡಬಹುದು—ಸ್ಥಳೀಯವಾಗಿ ಕೆಲಸ ಮಾಡುವ ಹುಕ್ CI ನಲ್ಲಿ ವಿಫಲವಾದಾಗ ಇದು ಬಹಳ ಉಪಯುಕ್ತ.

## 🎛️ ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್ ಸಂರಚನೆ

### ಸೇವೆ-ನಿರ್ದಿಷ್ಟ ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್ ಸೆಟ್ಟಿಂಗ್‌ಗಳು
```yaml
# azure.yaml
services:
  web:
    project: ./src/web
    host: staticwebapp
    language: js
    dist: dist
    
  api:
    project: ./src/api
    host: containerapp
    language: js
    docker:
      context: .
      path: Dockerfile
    env:
      NODE_ENV: production
      API_VERSION: "1.0.0"
        
  worker:
    project: ./src/worker
    host: function
    language: js
```

### ಪರಿಸರ-ನಿರ್ದಿಷ್ಟ ಸಂರಚನೆಗಳು

ಇವು ಸ್ಥಳೀಯ azd ಮೌಲ್ಯಗಳು ಮಾತ್ರ. ಇವುಗಳನ್ನು ಮೂಲಸೌಕರ್ಯದ/ರನ್‌ಟೈಮ್ ಸಂರಚನೆಗೆ ಸ್ಪಷ್ಟವಾಗಿ ಮ್ಯಾಪ್ ಮಾಡಿ. `NODE_ENV` ಸಾಮಾನ್ಯವಾಗಿ `production` ಸ್ಟೇಜಿಂಗ್ ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್ ಸೇರಿದಂತೆ, ಡಿಪ್ಲಾಯ್ ಮಾಡಲಾದ Node ಅಪ್ಲಿಕೇಶನ್‌ಗಾಗಿ ಬಳಸಲಾಗುತ್ತದೆ; ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್ ಹಂತಗಳನ್ನು ಗುರುತಿಸಲು ಪ್ರತ್ಯೇಕ ಅಪ್ಲಿಕೇಶನ್-ನಿರ್ದಿಷ್ಟ ಚರವನ್ನು ಬಳಸಿ.

```bash
# Development environment
azd env set NODE_ENV development
azd env set DEBUG true
azd env set LOG_LEVEL debug

# Staging environment
azd env new staging
azd env set NODE_ENV production
azd env set DEBUG false
azd env set LOG_LEVEL info

# Production environment
azd env new production
azd env set NODE_ENV production
azd env set DEBUG false
azd env set LOG_LEVEL error
```

## 🔧 ಮುಂದುವರಿದ ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್ ಸನ್ನಿವೇಶಗಳು

### ಬಹು-ಸೇವಾ ಅಪ್ಲಿಕೇಶನ್‌ಗಳು
```yaml
# Complex application with multiple services
services:
  # Frontend applications
  web-app:
    project: ./src/web
    host: staticwebapp
  
  admin-portal:
    project: ./src/admin
    host: appservice
    
  # Backend services
  user-api:
    project: ./src/services/users
    host: containerapp
    
  order-api:
    project: ./src/services/orders
    host: containerapp
    
  payment-api:
    project: ./src/services/payments
    host: function
    
  # Background processing
  notification-worker:
    project: ./src/workers/notifications
    host: containerapp
    
  report-worker:
    project: ./src/workers/reports
    host: function
```

### ಬ್ಲೂ-ಗ್ರೀನ್ ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್‌ಗಳು

**ಕಾರ್ಯಾಚರಣೆಯ ವಿವರಣಾತ್ಮಕ ರೂಪರೇಖೆ:** ನೀವು ಎರಡೂ ಪರಿಸರಗಳು, ಹಂಚಿಕೆಯ ಟ್ರಾಫಿಕ್-ರೂಟಿಂಗ್ ಪದರ ಮತ್ತು ಕೆಳಗಿನ ಎರಡು ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳನ್ನು ಒದಗಿಸಬೇಕು. azd ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಟ್ರಾಫಿಕ್ ಬದಲಿಸುವುದಿಲ್ಲ ಅಥವಾ ರೋಲ್‌ಬ್ಯಾಕ್ ಸಿದ್ಧತೆಯನ್ನು ಪರಿಶೀಲಿಸುವುದಿಲ್ಲ. ಪರೀಕ್ಷೆಯಲ್ಲಿ green ಯಶಸ್ವಿಯಾಗುವವರೆಗೆ ಮತ್ತು ರೋಲ್‌ಬ್ಯಾಕ್ ಅಗತ್ಯವಿಲ್ಲದವರೆಗೆ blue ಅನ್ನು ಉಳಿಸಿಕೊಳ್ಳಿ.

```bash
# Create blue environment
azd env new production-blue
azd up --environment production-blue

# Test blue environment
./scripts/test-environment.sh production-blue

# Switch traffic to blue (manual DNS/load balancer update)
./scripts/switch-traffic.sh production-blue

# Clean up green environment
azd env select production-green
azd down --force
```

### ಕ್ಯಾನರಿ ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್‌ಗಳು
```bash
# Requires an existing Container App in multiple-revision mode and two
# ready revisions. Replace placeholders with actual revision names.
az containerapp ingress traffic set \
  --name "<app-name>" --resource-group "<rg-name>" \
  --revision-weight "<stable-revision>=90" "<canary-revision>=10"
```

ಟ್ರಾಫಿಕ್ ವಿಭಜನೆಯು Container Apps ಸಂರಚನೆಯ ಭಾಗವಾಗಿದೆ (Bicep ಅಥವಾ Azure CLI), `azure.yaml` `trafficSplit` ಗುಣಲಕ್ಷಣವಲ್ಲ. ಪೂರ್ವವೀಕ್ಷಣೆಯ/ಒದಗಿಸುವಿಕೆ ಮತ್ತು ನಂತರದ ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್‌ಗಳಲ್ಲಿ ನೀವು ಆಯ್ಕೆಮಾಡಿದ revision mode ಮತ್ತು ರೂಟಿಂಗ್ ನಿಯಮಗಳು ಹಾಗೆಯೇ ಉಳಿಯಬೇಕು.

### ಹಂತವಾರು ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್‌ಗಳು
```bash
#!/bin/bash
# deploy-staged.sh
set -e

echo "Deploying to development..."
azd env select dev
azd up --no-prompt

echo "Running dev tests..."
./scripts/test-environment.sh dev

echo "Deploying to staging..."
azd env select staging
azd up --no-prompt

echo "Running staging tests..."
./scripts/test-environment.sh staging

echo "Manual approval required for production..."
read -p "Deploy to production? (y/N): " confirm
if [[ $confirm == [yY] ]]; then
    echo "Deploying to production..."
    azd env select production
    azd up --no-prompt
    
    echo "Running production smoke tests..."
    ./scripts/test-environment.sh production
fi
```

## 🐳 ಕಂಟೇನರ್ ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್‌ಗಳು

### Container App ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್‌ಗಳು
```yaml
services:
  api:
    project: ./src/api
    host: containerapp
    language: js
    docker:
      context: .
      path: Dockerfile
      buildArgs:
        - BUILD_VERSION=${BUILD_VERSION}
        - NODE_ENV=production
    env:
      NODE_ENV: production
```

ಇದರೊಂದಿಗೆ ರನ್‌ಟೈಮ್ ರಹಸ್ಯಗಳನ್ನು ಸಂರಚಿಸಿ `configuration.secrets`/`secretRef` (ಅಥವಾ Key Vault ಉಲ್ಲೇಖಗಳು) ಮತ್ತು ಸ್ಕೇಲಿಂಗ್ ಅನ್ನು `template.scale` Container App ಮೂಲಸೌಕರ್ಯದಲ್ಲಿ ಸಂರಚಿಸಿ. ಸೇವಾ-ಮಟ್ಟದ `secrets` ಅಥವಾ `scale` ಗುಣಲಕ್ಷಣಗಳನ್ನು `azure.yaml`.

### ನಲ್ಲಿ ಕಲ್ಪಿಸಿಕೊಂಡು ಸೇರಿಸಬೇಡಿ
```dockerfile
# Dockerfile
FROM node:22-alpine AS base
WORKDIR /app
COPY package*.json ./

FROM base AS development
RUN npm ci
COPY . .
CMD ["npm", "run", "dev"]

FROM base AS build
RUN npm ci
COPY . .
RUN npm run build
RUN npm prune --omit=dev

FROM node:22-alpine AS production
WORKDIR /app
COPY --from=build /app/dist ./dist
COPY --from=build /app/node_modules ./node_modules
COPY package*.json ./
EXPOSE 3000
CMD ["npm", "start"]
```

## ⚡ ಕಾರ್ಯಕ್ಷಮತೆ ಸುಧಾರಣೆ

### ಸೇವೆ-ನಿರ್ದಿಷ್ಟ ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್‌ಗಳು
```bash
# Deploy a specific service for faster iteration
azd deploy web
azd deploy api

# Deploy all services
azd deploy
```

### ಬಿಲ್ಡ್ ಕ್ಯಾಶಿಂಗ್
```yaml
# azure.yaml fragment - assumes package.json has a build script
services:
  web:
    project: ./src/web
    language: js
    host: appservice
    dist: dist
```

ಪ್ರಮಾಣಿತ Node ಕಾರ್ಯಪ್ರವಾಹವು ಪ್ಯಾಕೇಜ್ ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳನ್ನು ಬಳಸುತ್ತದೆ; ಸೇವೆಯ `prepackage` ಹುಕ್‌ಗಳು ಅಗತ್ಯ ಹಂತಗಳನ್ನು ಸೇರಿಸಬಹುದು. Docker ಲೇಯರ್ ಕ್ಯಾಶಿಂಗ್, ಸೇವಾ ಬಿಲ್ಡ್ ಕಮಾಂಡ್ ವ್ಯಾಖ್ಯಾನಿಸುವುದರಿಂದ ಪ್ರತ್ಯೇಕವಾಗಿದೆ.

### ಸಮರ್ಥ ಕೋಡ್ ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್‌ಗಳು
```bash
# Use azd deploy (not azd up) for code-only changes
# This skips infrastructure provisioning and is much faster
azd deploy

# Deploy specific service for fastest iteration
azd deploy api
```

## 🔍 ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್ ಮೇಲ್ವಿಚಾರಣೆ

### ನೈಜ-ಸಮಯದ ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್ ಮೇಲ್ವಿಚಾರಣೆ
```bash
# Monitor application in real-time
azd monitor --live

# View application logs
azd monitor --logs

# Check deployment status
azd show
```

### ಆರೋಗ್ಯ ಪರಿಶೀಲನೆಗಳು
```bicep
// Partial Container App container definition:
// merge into properties.template.containers[] in your Bicep resource.
probes: [
  {
    type: 'Readiness'
    httpGet: {
      path: '/health'
      port: 3000
      scheme: 'HTTP'
    }
    initialDelaySeconds: 10
    periodSeconds: 30
    timeoutSeconds: 10
    failureThreshold: 3
  }
]
```

ನಿಮ್ಮ ಅಪ್ಲಿಕೇಶನ್ ಇದನ್ನು ಅಳವಡಿಸಿರಬೇಕು `/health`; ಇದನ್ನು azd ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಒದಗಿಸುವುದಿಲ್ಲ. ಸಾಮಾನ್ಯವಾದ `azure.yaml` `healthCheck` ಸೇವಾ ಗುಣಲಕ್ಷಣವಿಲ್ಲ.

### ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್-ನಂತರದ ಪರಿಶೀಲನೆ
```bash
#!/bin/bash
# scripts/validate-deployment.sh
set -e

echo "Validating deployment..."

# Check application health
WEB_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
API_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')

echo "Testing web application..."
if curl -f "$WEB_URL"; then
    echo "✅ Web application is healthy"
else
    echo "❌ Web application health check failed"
    exit 1
fi

echo "Testing API..."
if curl -f "$API_URL/lists"; then
    echo "✅ API is healthy"
else
    echo "❌ API health check failed"
    exit 1
fi

echo "Running integration tests..."
npm run test:integration

echo "✅ Deployment validation completed successfully"
```

## 🔐 ಭದ್ರತಾ ಪರಿಗಣನೆಗಳು

### ರಹಸ್ಯಗಳ ನಿರ್ವಹಣೆ
```bash
# Interactive Key Vault reference setup; requires appropriate vault permissions
azd env set-secret DATABASE_PASSWORD
azd env set-secret JWT_SECRET
azd env set-secret API_KEY
```

`azd env set ... --secret` ಅಮಾನ್ಯವಾಗಿದೆ. ಸಾಮಾನ್ಯ ಪರಿಸರ ಮೌಲ್ಯಗಳು ಸ್ಥಳೀಯವಾಗಿ ಸರಳ ಪಠ್ಯದಲ್ಲಿರುತ್ತವೆ; ಓದುವ ಕಮಾಂಡ್‌ಗಳು ಅವನ್ನು ಮರೆಮಾಡುತ್ತವೆ ಎಂದು ಭಾವಿಸಬೇಡಿ. ಮೇಲಿನ ಕಮಾಂಡ್‌ಗಳು Key Vault ಉಲ್ಲೇಖಗಳನ್ನು ಉಳಿಸುತ್ತವೆ, ಆದರೆ ನಿಮ್ಮ ಮೂಲಸೌಕರ್ಯ/ಅಪ್ಲಿಕೇಶನ್ ಇನ್ನೂ ರಹಸ್ಯಗಳನ್ನು ಬಳಸಬೇಕು ಮತ್ತು ರನ್‌ಟೈಮ್ ಗುರುತಿಗೆ ಪ್ರವೇಶ ನೀಡಬೇಕು.

### ನೆಟ್‌ವರ್ಕ್ ಭದ್ರತೆ
Bicep ನಲ್ಲಿ ನೆಟ್‌ವರ್ಕ್ ನಿಯತಾಂಕಗಳನ್ನು ಘೋಷಿಸಿ ಬಳಸಿ, ಮತ್ತು ಅವುಗಳನ್ನು `infra/main.parameters.json`ನಲ್ಲಿ ಮ್ಯಾಪ್ ಮಾಡಿ. ಸಾಮಾನ್ಯ `infra.parameters` ಓವರ್‌ಲೇ ಇಲ್ಲ `azure.yaml`. ಉದಾಹರಣೆಗಾಗಿ ನೀಡಿರುವ ಡಾಕ್ಯುಮೆಂಟೇಶನ್ ವಿಳಾಸ ಶ್ರೇಣಿಗಳು `203.0.113.0/24` ಮತ್ತು `198.51.100.0/24` ನೈಜ ಕಚೇರಿ/VPN ನೆಟ್‌ವರ್ಕ್‌ಗಳಲ್ಲ; ಅವುಗಳ ಬದಲಿಗೆ ಅನುಮೋದಿತ ನೆಟ್‌ವರ್ಕ್ ಶ್ರೇಣಿಗಳನ್ನು ಬಳಸಿ.

### ಗುರುತು ಮತ್ತು ಪ್ರವೇಶ ನಿರ್ವಹಣೆ
Container App‌ನ `identity` ಅನ್ನು Bicep ನಲ್ಲಿ ಸಕ್ರಿಯಗೊಳಿಸಿ, ವಾಲ್ಟ್ ವ್ಯಾಪ್ತಿಯಲ್ಲಿ ಅಗತ್ಯವಿರುವ Key Vault ಡೇಟಾ-ಪ್ಲೇನ್ ಪಾತ್ರವನ್ನು ನಿಯೋಜಿಸಿ. ಆ ಸಂಪನ್ಮೂಲದಲ್ಲಿ ಹೆಸರಿಸಲಾದ Key Vault-ಆಧಾರಿತ ರಹಸ್ಯಗಳು ಮತ್ತು ರನ್‌ಟೈಮ್ ಉಲ್ಲೇಖಗಳನ್ನು ಸಂರಚಿಸಿ; `identity` ಮತ್ತು `keyVault` ಸಾಮಾನ್ಯ azd ಸೇವಾ ಗುಣಲಕ್ಷಣಗಳಲ್ಲ. ನೋಡಿ [ದೃಢೀಕರಣ ಮತ್ತು ನಿರ್ವಹಿತ ಗುರುತು](../chapter-03-configuration/authsecurity.md).

## 🚨 ರೋಲ್‌ಬ್ಯಾಕ್ ತಂತ್ರಗಳು

### ತ್ವರಿತ ರೋಲ್‌ಬ್ಯಾಕ್
```bash
# AZD doesn't have built-in rollback. Recommended approaches:

# Option 1: Redeploy from Git (recommended)
git revert HEAD  # Revert the problematic commit
git push
azd deploy

# Option 2: Redeploy specific commit
git checkout "<previous-commit-hash>"
azd deploy
git checkout main
```

### ಮೂಲಸೌಕರ್ಯ ರೋಲ್‌ಬ್ಯಾಕ್
```bash
# Preview infrastructure changes before applying
azd provision --preview

# For infrastructure rollback, use version control:
git revert HEAD  # Revert infrastructure changes
azd provision    # Apply previous infrastructure state
```

### ಡೇಟಾಬೇಸ್ ಮೈಗ್ರೇಶನ್ ರೋಲ್‌ಬ್ಯಾಕ್
```bash
#!/bin/bash
# scripts/rollback-database.sh

echo "Rolling back database migrations..."
npm run db:rollback

echo "Validating database state..."
npm run db:validate

echo "Database rollback completed"
```

## 📊 ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್ ಮೆಟ್ರಿಕ್‌ಗಳು

### ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್ ಕಾರ್ಯಕ್ಷಮತೆಯನ್ನು ದಾಖಲಿಸಿ
```bash
# View current deployment status
azd show

# Monitor application with Application Insights
azd monitor --overview

# View live metrics
azd monitor --live
```

### ಕಸ್ಟಮ್ ಮೆಟ್ರಿಕ್‌ಗಳ ಸಂಗ್ರಹ
```yaml
# azure.yaml - Configure custom metrics
hooks:
  postdeploy:
    shell: sh
    run: |
      # Record deployment metrics
      DEPLOY_TIME=$(date +%s)
      SERVICE_COUNT=$(azd show --output json | jq '.services | length')
      
      # Send to monitoring system
      curl -X POST "https://metrics.company.com/deployments" \
        -H "Content-Type: application/json" \
        -d "{\"timestamp\": $DEPLOY_TIME, \"service_count\": $SERVICE_COUNT}"
```

## 🎯 ಉತ್ತಮ ಅಭ್ಯಾಸಗಳು

### 1. ಪರಿಸರಗಳ ಏಕರೂಪತೆ
```bash
# Use consistent naming
azd env new dev-$(whoami)
azd env new staging-$(git rev-parse --short HEAD)
azd env new production-v1

# Maintain environment parity
./scripts/sync-environments.sh
```

### 2. ಮೂಲಸೌಕರ್ಯ ಪರಿಶೀಲನೆ
```bash
# Preview infrastructure changes before deployment
azd provision --preview

# Use ARM/Bicep linting
az bicep lint --file infra/main.bicep

# Validate Bicep syntax
az bicep build --file infra/main.bicep
```

### 3. ಪರೀಕ್ಷೆಗಳ ಏಕೀಕರಣ
```yaml
hooks:
  predeploy:
    shell: sh
    run: |
      # Unit tests
      npm run test:unit
      
      # Security scanning
      npm audit
      
      # Code quality checks
      npm run lint
      npm run type-check
      
  postdeploy:
    shell: sh
    run: |
      # Integration tests
      npm run test:integration
      
      # Performance tests
      npm run test:performance
      
      # Smoke tests
      npm run test:smoke
```

### 4. ದಾಖಲೀಕರಣ ಮತ್ತು ಲಾಗಿಂಗ್
```bash
# Document deployment procedures
echo "# Deployment Log - $(date)" >> DEPLOYMENT.md
echo "Environment: $(azd env get-value AZURE_ENV_NAME)" >> DEPLOYMENT.md
echo "Services deployed: $(azd show --output json | jq -r '.services | keys | join(", ")')" >> DEPLOYMENT.md
```

## ಮುಂದಿನ ಹಂತಗಳು

- [ಸಂಪನ್ಮೂಲಗಳ ಒದಗಿಸುವಿಕೆ](provisioning.md) - ಮೂಲಸೌಕರ್ಯ ನಿರ್ವಹಣೆಯ ಆಳವಾದ ಅಧ್ಯಯನ
- [ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್-ಪೂರ್ವ ಯೋಜನೆ](../chapter-06-pre-deployment/capacity-planning.md) - ನಿಮ್ಮ ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್ ತಂತ್ರವನ್ನು ಯೋಜಿಸಿ
- [ಸಾಮಾನ್ಯ ಸಮಸ್ಯೆಗಳು](../chapter-07-troubleshooting/common-issues.md) - ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್ ಸಮಸ್ಯೆಗಳನ್ನು ಪರಿಹರಿಸಿ
- [ಉತ್ತಮ ಅಭ್ಯಾಸಗಳು](../chapter-07-troubleshooting/debugging.md) - ಉತ್ಪಾದನೆಗೆ ಸಿದ್ಧವಾದ ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್ ತಂತ್ರಗಳು

## 🎯 ಪ್ರಾಯೋಗಿಕ ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್ ಅಭ್ಯಾಸಗಳು

### ಅಭ್ಯಾಸ 1: ಹಂತ ಹಂತದ ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್ ಕಾರ್ಯಪ್ರವಾಹ (20 ನಿಮಿಷಗಳು)
**ಗುರಿ**: ಸಂಪೂರ್ಣ ಮತ್ತು ಹಂತ ಹಂತದ ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್‌ಗಳ ನಡುವಿನ ವ್ಯತ್ಯಾಸವನ್ನು ತಿಳಿಯಿರಿ

**ಆರಂಭಿಕ ಸ್ಥಿತಿ:** Bash, Node.js 22, Git, azd ಸೈನ್-ಇನ್ ಮತ್ತು ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್ ಅನುಮತಿಗಳಿರುವ Azure ಚಂದಾದಾರಿಕೆ. ಹೊಸ ಡೈರೆಕ್ಟರಿಯಲ್ಲಿ ಚಾಲನೆ ಮಾಡಿ; ಶುಲ್ಕ ವಿಧಿಸಬಹುದಾದ App Service/ಮತ್ತು Cosmos DB ಸಂಪನ್ಮೂಲಗಳನ್ನು ನಿರೀಕ್ಷಿಸಿ. ಸಮಯವು ಪ್ರದೇಶ ಮತ್ತು ಟೆಂಪ್ಲೇಟ್ ಮೇಲೆ ಅವಲಂಬಿತವಾಗಿದೆ.

```bash
# Initial deployment
mkdir deployment-practice && cd deployment-practice
azd init --template todo-nodejs-mongo .
time azd up

# Record initial deployment time
echo "Full deployment: $(date)" > deployment-log.txt

# Make a code change
echo "// Updated $(date)" >> src/api/src/index.ts

# Deploy only code (fast)
time azd deploy
echo "Code-only deployment: $(date)" >> deployment-log.txt

# Compare times
cat deployment-log.txt

# Clean up
azd down --force --purge
```

**ಯಶಸ್ಸಿನ ಮಾನದಂಡಗಳು:**
- [ ] ಎರಡೂ ಕಮಾಂಡ್‌ಗಳಿಗೆ ತೆಗೆದುಕೊಂಡ ಸಮಯವನ್ನು ದಾಖಲಿಸಿ (ಖಚಿತವಾದ ಅವಧಿ ಇಲ್ಲ)
- [ ] ಎರಡೂ ಕಮಾಂಡ್‌ಗಳು ಯಶಸ್ವಿಯಾಗಿ ಪೂರ್ಣಗೊಳ್ಳುತ್ತವೆ
- [ ] API ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತಿರುತ್ತದೆ; ಕಾಮೆಂಟ್ ಮಾತ್ರ ಬದಲಾಯಿಸುವುದರಿಂದ UI ಯಲ್ಲಿ ಕಾಣುವ ಬದಲಾವಣೆ ಆಗುವುದಿಲ್ಲ
- [ ] ಇದರ ನಂತರ ಮೂಲಸೌಕರ್ಯ ಬದಲಾಗಿಲ್ಲ `azd deploy`

**ಕಲಿಕೆಯ ಫಲಿತಾಂಶ**: `azd deploy` ಮೂಲಸೌಕರ್ಯ ಒದಗಿಸುವಿಕೆಯನ್ನು ಬಿಟ್ಟುಬಿಡುತ್ತದೆ. ನಿಗದಿತ ವೇಗವರ್ಧನೆ ಎಂದು ಊಹಿಸುವ ಬದಲು, ಅಳೆಯಲಾದ ಸಮಯಗಳನ್ನು ಹೋಲಿಸಿ.

### ಅಭ್ಯಾಸ 2: ಕಸ್ಟಮ್ ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್ ಹುಕ್‌ಗಳು (30 ನಿಮಿಷಗಳು)
**ಗುರಿ**: ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್‌ಗೆ ಮುನ್ನ ಮತ್ತು ನಂತರದ ಸ್ವಯಂಚಾಲಿತ ಕಾರ್ಯಗಳನ್ನು ಅಳವಡಿಸಿ

**ಆರಂಭಿಕ ಸ್ಥಿತಿ:** ಆರಂಭಿಸಲಾದ `deployment-practice` ಮೇಲಿನ ಪ್ರಾಜೆಕ್ಟ್. ಅದನ್ನು ಸ್ವಚ್ಛಗೊಳಿಸಿದ್ದರೆ, ಕೋಡ್-ಮಾತ್ರ ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್ ಪರೀಕ್ಷಿಸುವ ಮೊದಲು ಮತ್ತೆ `azd up` ಚಲಾಯಿಸಿ. ಕೆಳಗಿನ ಪರಿಶೀಲನೆಯು ಇಲ್ಲದಿರುವ root `test:unit` ಸ್ಕ್ರಿಪ್ಟ್ ಬದಲಿಗೆ API ಯ ನೈಜ build ಸ್ಕ್ರಿಪ್ಟ್ ಬಳಸುತ್ತದೆ. ಟೆಂಪ್ಲೇಟ್‌ನ API ಪರೀಕ್ಷೆಗಳಿಗೆ ಸಂರಚಿಸಿದ ಡೇಟಾಬೇಸ್ ಪ್ರವೇಶ ಬೇಕು; ಅವು ಪ್ರತ್ಯೇಕ ಯುನಿಟ್ ಪರೀಕ್ಷೆಗಳಲ್ಲ.

```bash
# Create pre-deploy validation script
mkdir -p scripts
cat > scripts/pre-deploy-check.sh << 'EOF'
#!/bin/bash
set -e
echo "⚠️ Running pre-deployment checks..."

# Install API dependencies and check its actual lint/TypeScript build
npm --prefix src/api ci
if ! npm --prefix src/api run build; then
    echo "❌ Build validation failed! Aborting deployment."
    exit 1
fi

# Check for uncommitted changes
if [[ -n $(git status -s) ]]; then
    echo "⚠️ Warning: Uncommitted changes detected"
fi

echo "✅ Pre-deployment checks passed!"
EOF

chmod +x scripts/pre-deploy-check.sh

# Create post-deploy smoke test
cat > scripts/post-deploy-test.sh << 'EOF'
#!/bin/bash
set -e
echo "💨 Running smoke tests..."

WEB_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')

if curl -f "$WEB_URL"; then
    echo "✅ Health check passed!"
else
    echo "❌ Health check failed!"
    exit 1
fi

echo "✅ Smoke tests completed!"
EOF

chmod +x scripts/post-deploy-test.sh

# Merge the following into the EXISTING azure.yaml using your editor.
# If hooks already exists, merge its children; never append a duplicate YAML key.
```

```yaml

hooks:
  predeploy:
    shell: sh
    run: ./scripts/pre-deploy-check.sh
    
  postdeploy:
    shell: sh
    run: ./scripts/post-deploy-test.sh
```

```bash
# Test deployment with hooks
azd deploy
```

**ಯಶಸ್ಸಿನ ಮಾನದಂಡಗಳು:**
- [ ] ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್‌ಗೆ ಮುನ್ನದ ಸ್ಕ್ರಿಪ್ಟ್ ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್ ಆರಂಭಕ್ಕೂ ಮೊದಲು ಚಲಿಸುತ್ತದೆ
- [ ] ಬಿಲ್ಡ್ ಪರಿಶೀಲನೆ ವಿಫಲವಾದರೆ ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್ ಸ್ಥಗಿತಗೊಳ್ಳುತ್ತದೆ
- [ ] ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್ ನಂತರದ ಹೊಗೆ ಪರೀಕ್ಷೆಯು ಆರೋಗ್ಯವನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ
- [ ] ಹುಕ್‌ಗಳು ಸರಿಯಾದ ಕ್ರಮದಲ್ಲಿ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತವೆ

### ಅಭ್ಯಾಸ 3: ಬಹು-ಪರಿಸರ ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್ ತಂತ್ರ (45 ನಿಮಿಷಗಳು)
**ಗುರಿ**: ಹಂತವಾರು ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್ ಕಾರ್ಯಪ್ರವಾಹವನ್ನು ಅಳವಡಿಸಿ (dev → staging → production)

**ಆರಂಭಿಕ ಸ್ಥಿತಿ:** ಇದೀಗಲೇ ಪ್ರಾರಂಭಿಕವಾಗಿ ಸಿದ್ಧಪಡಿಸಿರುವ ಅದೇ todo ಯೋಜನೆಯನ್ನು `jq`. ನಿಜವಾದ ಚಂದಾದಾರಿಕೆ/ಸ್ಥಳದ ಮೌಲ್ಯಗಳೊಂದಿಗೆ ಕೆಳಗಿನ ಪರಿಸರಗಳನ್ನು ರಚಿಸಿ (ಅಥವಾ ಹೊಂದಿಸಿ `AZURE_SUBSCRIPTION_ID`/`AZURE_LOCATION` ಪ್ರತಿಯೊಂದರಲ್ಲೂ) **ಮೊದಲು** ಪ್ರಾಂಪ್ಟ್ ಇಲ್ಲದ ವರ್ಕ್‌ಫ್ಲೋ ಅನ್ನು ಚಲಾಯಿಸಿ. ಕಾಣೆಯಾದ ಮೌಲ್ಯಗಳನ್ನು ಕಲ್ಪಿಸುವ ಬದಲು ಇದು ಉದ್ದೇಶಪೂರ್ವಕವಾಗಿ ವಿಫಲವಾಗುತ್ತದೆ. ನೈಜ ಉತ್ಪಾದನಾ ಚಂದಾದಾರಿಕೆಯನ್ನು ಬಳಸದೆ, ತಾತ್ಕಾಲಿಕ ತರಬೇತಿ ಪರಿಸರಗಳನ್ನು ಮಾತ್ರ ಬಳಸಿ.

```bash
# Create deployment script
cat > deploy-staged.sh << 'EOF'
#!/bin/bash
set -e

echo "🚀 Staged Deployment Workflow"
echo "=============================="

# Step 1: Deploy to dev
echo "
🛠️ Step 1: Deploying to development..."
azd env select dev
azd up --no-prompt

echo "Running dev tests..."
curl -f "$(azd show --output json | jq -er '.services.web.ingressUrl')"

# Step 2: Deploy to staging
echo "
🔍 Step 2: Deploying to staging..."
azd env select staging
azd up --no-prompt

echo "Running staging tests..."
curl -f "$(azd show --output json | jq -er '.services.web.ingressUrl')"

# Step 3: Manual approval for production
echo "
✅ Dev and staging deployments successful!"
read -p "Deploy to production? (yes/no): " confirm

if [[ $confirm == "yes" ]]; then
    echo "
🎉 Step 3: Deploying to production..."
    azd env select production
    azd up --no-prompt
    
    echo "Running production smoke tests..."
    curl -f "$(azd show --output json | jq -er '.services.web.ingressUrl')"
    
    echo "
✅ Production deployment completed!"
else
    echo "❌ Production deployment cancelled"
fi
EOF

chmod +x deploy-staged.sh

# Create environments
# Reuse existing dev if you completed Exercise 1; create unused environments
azd env select dev
azd env new staging --subscription "<subscription-id>" --location eastus2
azd env new production --subscription "<subscription-id>" --location eastus2

# Run staged deployment
./deploy-staged.sh

# After verification, delete each disposable deployment (review prompts)
azd down --environment dev
azd down --environment staging
azd down --environment production
```

**ಯಶಸ್ಸಿನ ಮಾನದಂಡಗಳು:**
- [ ] Dev ಪರಿಸರವನ್ನು ಯಶಸ್ವಿಯಾಗಿ ನಿಯೋಜಿಸಲಾಗಿದೆ
- [ ] Staging ಪರಿಸರವನ್ನು ಯಶಸ್ವಿಯಾಗಿ ನಿಯೋಜಿಸಲಾಗಿದೆ
- [ ] ಉತ್ಪಾದನೆಗೆ ಹಸ್ತಚಾಲಿತ ಅನುಮೋದನೆ ಅಗತ್ಯ
- [ ] ಎಲ್ಲಾ ಪರಿಸರಗಳಲ್ಲೂ ಕಾರ್ಯನಿರ್ವಹಿಸುವ ಆರೋಗ್ಯ ಪರಿಶೀಲನೆಗಳಿವೆ
- [ ] ಅಗತ್ಯವಿದ್ದರೆ ಹಿಂದಿನ ಸ್ಥಿತಿಗೆ ಮರಳಿಸಬಹುದು

### ಅಭ್ಯಾಸ 4: ಹಿಂದಿನ ಸ್ಥಿತಿಗೆ ಮರಳಿಸುವ ತಂತ್ರ (25 ನಿಮಿಷಗಳು)
**ಗುರಿ**: Git ಬಳಸಿ ನಿಯೋಜನೆಯನ್ನು ಹಿಂದಿನ ಸ್ಥಿತಿಗೆ ಮರಳಿಸುವುದನ್ನು ಕಾರ್ಯಗತಗೊಳಿಸಿ ಮತ್ತು ಪರೀಕ್ಷಿಸಿ

**ಆರಂಭಿಕ ಸ್ಥಿತಿ:** ಎಲ್ಲಾ ಮೂಲಭೂತ ಮೂಲ ಕೋಡ್‌ಗಳನ್ನು ಕಮಿಟ್ ಮಾಡಿರುವ, ಸ್ವಚ್ಛ Git ಕಾರ್ಯನಿರ್ವಹಣಾ ಮರವನ್ನು ಹೊಂದಿರುವ todo ಟೆಂಪ್ಲೇಟ್‌ನ ಪ್ರತ್ಯೇಕ ತರಬೇತಿ ಚೆಕ್‌ಔಟ್ ಮತ್ತು ತಾತ್ಕಾಲಿಕವಾಗಿ ಕಾನ್ಫಿಗರ್ ಮಾಡಲಾದ ಪರಿಸರ. ನೈಜ ಉತ್ಪಾದನಾ ಯೋಜನೆಯಲ್ಲಿ ಉದ್ದೇಶಪೂರ್ವಕವಾಗಿ ದೋಷಗಳನ್ನು ಎಂದಿಗೂ ಪರಿಚಯಿಸಬೇಡಿ. `APP_VERSION` ಕೆಳಗಿನದು ಕೇವಲ ದಾಖಲೆ ನಿರ್ವಹಣೆಗಾಗಿ; ಅದನ್ನು ಸ್ಪಷ್ಟವಾಗಿ ಆ್ಯಪ್‌ಗೆ ಜೋಡಿಸದ ಹೊರತು.

```bash
# Deploy v1
azd env set APP_VERSION "1.0.0"
azd up

# Save v1 commit hash
V1_COMMIT=$(git rev-parse HEAD)
echo "v1 commit: $V1_COMMIT"

# Deploy v2 with breaking change
echo "throw new Error('Intentional break');" >> src/api/src/index.ts
git add src/api/src/index.ts
git commit -m "v2 with intentional break"
azd env set APP_VERSION "2.0.0"
DEPLOY_FAILED=false
azd deploy api || DEPLOY_FAILED=true

# Detect failure and rollback
API_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')
if [ "$DEPLOY_FAILED" = true ] || ! curl -f "$API_URL/lists"; then
    echo "❌ v2 deployment failed! Rolling back..."
    
    # Rollback using git
    git revert HEAD --no-edit
    
    # Rollback environment
    azd env set APP_VERSION "1.0.0"
    
    # Redeploy v1
    azd deploy api
    curl --fail "$API_URL/lists"
    
    echo "✅ Rolled back to v1.0.0"
fi

# Clean up the disposable deployment when finished
azd down
```

**ಯಶಸ್ಸಿನ ಮಾನದಂಡಗಳು:**
- [ ] ನಿಯೋಜನೆಯ ವೈಫಲ್ಯಗಳನ್ನು ಪತ್ತೆಹಚ್ಚಬಹುದು
- [ ] ಹಿಂದಿನ ಸ್ಥಿತಿಗೆ ಮರಳಿಸುವ ಸ್ಕ್ರಿಪ್ಟ್ ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಕಾರ್ಯಗತಗೊಳ್ಳುತ್ತದೆ
- [ ] ಅಪ್ಲಿಕೇಶನ್ ಕಾರ್ಯನಿರ್ವಹಿಸುವ ಸ್ಥಿತಿಗೆ ಮರಳುತ್ತದೆ
- [ ] ಹಿಂದಿನ ಸ್ಥಿತಿಗೆ ಮರಳಿಸಿದ ನಂತರ ಆರೋಗ್ಯ ಪರಿಶೀಲನೆಗಳು ಯಶಸ್ವಿಯಾಗುತ್ತವೆ

## 📊 ನಿಯೋಜನೆ ಮಾಪನಾಂಶಗಳ ನಿಗಾವಹಣೆ

### ನಿಮ್ಮ ನಿಯೋಜನೆಯ ಕಾರ್ಯಕ್ಷಮತೆಯನ್ನು ಟ್ರ್ಯಾಕ್ ಮಾಡಿ

```bash
# Create deployment metrics script
cat > track-deployment.sh << 'EOF'
#!/bin/bash
START_TIME=$(date +%s)

azd deploy "$@"
DEPLOY_STATUS=$?

END_TIME=$(date +%s)
DURATION=$((END_TIME - START_TIME))

echo "
📊 Deployment Metrics:"
echo "Duration: ${DURATION}s"
echo "Timestamp: $(date)"
echo "Environment: $(azd env get-value AZURE_ENV_NAME)"
echo "Services: $(azd show --output json | jq -r '.services | keys | join(", ")')"

# Log to file
echo "$(date +%Y-%m-%dT%H:%M:%S),$DURATION,$(azd env get-value AZURE_ENV_NAME)" >> deployment-metrics.csv
exit "$DEPLOY_STATUS"
EOF

chmod +x track-deployment.sh

# Use it
./track-deployment.sh
```

**ನಿಮ್ಮ ಮಾಪನಾಂಶಗಳನ್ನು ವಿಶ್ಲೇಷಿಸಿ:**
```bash
# View deployment history
cat deployment-metrics.csv

# Calculate average deployment time
awk -F',' '{sum+=$2; count++} END {print "Average: " sum/count "s"}' deployment-metrics.csv
```

## ಹೆಚ್ಚುವರಿ ಸಂಪನ್ಮೂಲಗಳು

- [Azure Developer CLI ನಿಯೋಜನೆ ಉಲ್ಲೇಖ](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/reference)
- [Azure App Service ನಿಯೋಜನೆ](https://learn.microsoft.com/en-us/azure/app-service/deploy-local-git)
- [Azure Container Apps ನಿಯೋಜನೆ](https://learn.microsoft.com/en-us/azure/container-apps/deploy-artifact)
- [Azure Functions ನಿಯೋಜನೆ](https://learn.microsoft.com/en-us/azure/azure-functions/functions-deployment-slots)

---

**ನ್ಯಾವಿಗೇಶನ್**
- **ಹಿಂದಿನ ಪಾಠ**: [ನಿಮ್ಮ ಮೊದಲ ಯೋಜನೆ](../chapter-01-foundation/first-project.md)
- **ಮುಂದಿನ ಪಾಠ**: [ಸಂಪನ್ಮೂಲಗಳನ್ನು ಒದಗಿಸುವುದು](provisioning.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->