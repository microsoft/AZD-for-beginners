# ಕಾನ್ಫಿಗರೇಶನ್ ಮಾರ್ಗದರ್ಶಿ

**ಅಧ್ಯಾಯ ನ್ಯಾವಿಗೇಶನ್:**
- **📚 ಕೋರ್ಸ್ ಮುಖಪುಟ**: [ಆರಂಭಿಕರಿಗಾಗಿ AZD](../../README.md)
- **📖 ಪ್ರಸ್ತುತ ಅಧ್ಯಾಯ**: ಅಧ್ಯಾಯ 3 - ಕಾನ್ಫಿಗರೇಶನ್ ಮತ್ತು ದೃಢೀಕರಣ
- **⬅️ ಹಿಂದಿನದು**: [ನಿಮ್ಮ ಮೊದಲ ಪ್ರಾಜೆಕ್ಟ್](../chapter-01-foundation/first-project.md)
- **➡️ ಮುಂದಿನದು**: [ನಿಯೋಜನೆ ಮಾರ್ಗದರ್ಶಿ](../chapter-04-infrastructure/deployment-guide.md)
- **🚀 ಮುಂದಿನ ಅಧ್ಯಾಯ**: [ಅಧ್ಯಾಯ 4: ಕೋಡ್ ರೂಪದಲ್ಲಿನ ಮೂಲಸೌಕರ್ಯ](../chapter-04-infrastructure/deployment-guide.md)

## ಪರಿಚಯ

> ಪರಿಶೀಲಿಸಿದ ದಿನಾಂಕ: `azd 1.37.2` (ನವೆಂಬರ್ 2026). Bash ಆಜ್ಞೆಗಳು ಪ್ರಾರಂಭಿಕಗೊಳಿಸಿದ azd ಪ್ರಾಜೆಕ್ಟ್ ಅನ್ನು ಊಹಿಸುತ್ತವೆ. ಸಂಪೂರ್ಣ ಫೈಲ್ ಎಂದು ಸ್ಪಷ್ಟವಾಗಿ ಹೇಳದ ಹೊರತು, YAML/ಮತ್ತು Bicep ತುಣುಕುಗಳನ್ನು ಹೊಂದಾಣಿಕೆಯ ಪ್ರಾಜೆಕ್ಟ್ ಫೈಲ್‌ಗಳಲ್ಲಿ ಸೇರಿಸಬೇಕಾದ ಭಾಗಗಳೆಂದು ಪರಿಗಣಿಸಿ; ಅವು ಸ್ವತಂತ್ರವಾಗಿ ಚಲಾಯಿಸಬಹುದಾದ ಪ್ರಾಜೆಕ್ಟ್‌ಗಳಲ್ಲ.

ಈ ಸಮಗ್ರ ಮಾರ್ಗದರ್ಶಿ, ಅತ್ಯುತ್ತಮ ಅಭಿವೃದ್ಧಿ ಮತ್ತು ನಿಯೋಜನೆ ಕಾರ್ಯಪ್ರವಾಹಗಳಿಗಾಗಿ Azure Developer CLI ಅನ್ನು ಕಾನ್ಫಿಗರ್ ಮಾಡುವ ಎಲ್ಲಾ ಅಂಶಗಳನ್ನು ಒಳಗೊಂಡಿದೆ. ಕಾನ್ಫಿಗರೇಶನ್ ಶ್ರೇಣಿ, ಪರಿಸರ ನಿರ್ವಹಣೆ, ದೃಢೀಕರಣ ವಿಧಾನಗಳು ಮತ್ತು ಪರಿಣಾಮಕಾರಿ ಹಾಗೂ ಸುರಕ್ಷಿತ Azure ನಿಯೋಜನೆಗಳನ್ನು ಸಾಧ್ಯಗೊಳಿಸುವ ಸುಧಾರಿತ ಕಾನ್ಫಿಗರೇಶನ್ ಮಾದರಿಗಳ ಬಗ್ಗೆ ನೀವು ಕಲಿಯುವಿರಿ.

## ಕಲಿಕೆಯ ಗುರಿಗಳು

ಈ ಪಾಠದ ಅಂತ್ಯದ ವೇಳೆಗೆ, ನೀವು:
- azd ಕಾನ್ಫಿಗರೇಶನ್ ಶ್ರೇಣಿಯನ್ನು ಕರಗತ ಮಾಡಿಕೊಂಡು, ಸೆಟ್ಟಿಂಗ್‌ಗಳಿಗೆ ಆದ್ಯತೆ ನೀಡುವ ಕ್ರಮವನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳುವಿರಿ
- ಜಾಗತಿಕ ಮತ್ತು ಪ್ರಾಜೆಕ್ಟ್-ನಿರ್ದಿಷ್ಟ ಸೆಟ್ಟಿಂಗ್‌ಗಳನ್ನು ಪರಿಣಾಮಕಾರಿಯಾಗಿ ಕಾನ್ಫಿಗರ್ ಮಾಡುವಿರಿ
- ವಿಭಿನ್ನ ಕಾನ್ಫಿಗರೇಶನ್‌ಗಳಿರುವ ಹಲವು ಪರಿಸರಗಳನ್ನು ನಿರ್ವಹಿಸುವಿರಿ
- ಸುರಕ್ಷಿತ ದೃಢೀಕರಣ ಮತ್ತು ಅಧಿಕಾರ ನೀಡುವ ಮಾದರಿಗಳನ್ನು ಜಾರಿಗೆ ತರುವಿರಿ
- ಸಂಕೀರ್ಣ ಸನ್ನಿವೇಶಗಳಿಗಾಗಿ ಸುಧಾರಿತ ಕಾನ್ಫಿಗರೇಶನ್ ಮಾದರಿಗಳನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳುವಿರಿ

## ಕಲಿಕೆಯ ಫಲಿತಾಂಶಗಳು

ಈ ಪಾಠವನ್ನು ಪೂರ್ಣಗೊಳಿಸಿದ ನಂತರ, ನೀವು ಇವುಗಳನ್ನು ಮಾಡಲು ಸಾಧ್ಯವಾಗುತ್ತದೆ:
- ಅತ್ಯುತ್ತಮ ಅಭಿವೃದ್ಧಿ ಕಾರ್ಯಪ್ರವಾಹಗಳಿಗಾಗಿ azd ಅನ್ನು ಕಾನ್ಫಿಗರ್ ಮಾಡುವುದು
- ಹಲವು ನಿಯೋಜನೆ ಪರಿಸರಗಳನ್ನು ಹೊಂದಿಸುವುದು ಮತ್ತು ನಿರ್ವಹಿಸುವುದು
- ಸುರಕ್ಷಿತ ಕಾನ್ಫಿಗರೇಶನ್ ನಿರ್ವಹಣಾ ಅಭ್ಯಾಸಗಳನ್ನು ಜಾರಿಗೆ ತರುವುದು
- ಕಾನ್ಫಿಗರೇಶನ್‌ಗೆ ಸಂಬಂಧಿಸಿದ ಸಮಸ್ಯೆಗಳನ್ನು ನಿವಾರಿಸುವುದು
- ನಿರ್ದಿಷ್ಟ ಸಂಸ್ಥೆಯ ಅಗತ್ಯಗಳಿಗೆ ಅನುಗುಣವಾಗಿ azd ನ ವರ್ತನೆಯನ್ನು ಹೊಂದಿಸುವುದು

ಈ ಸಮಗ್ರ ಮಾರ್ಗದರ್ಶಿ, ಅತ್ಯುತ್ತಮ ಅಭಿವೃದ್ಧಿ ಮತ್ತು ನಿಯೋಜನೆ ಕಾರ್ಯಪ್ರವಾಹಗಳಿಗಾಗಿ Azure Developer CLI ಅನ್ನು ಕಾನ್ಫಿಗರ್ ಮಾಡುವ ಎಲ್ಲಾ ಅಂಶಗಳನ್ನು ಒಳಗೊಂಡಿದೆ.

## azd ಪ್ರಾಜೆಕ್ಟ್‌ನಲ್ಲಿನ AI ಏಜೆಂಟ್‌ಗಳನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳುವುದು

AI ಏಜೆಂಟ್‌ಗಳಿಗೆ ನೀವು ಹೊಸಬರಾಗಿದ್ದರೆ, azd ಜಗತ್ತಿನಲ್ಲಿ ಅವುಗಳನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳಲು ಇಲ್ಲೊಂದು ಸರಳ ವಿಧಾನವಿದೆ.

### ಏಜೆಂಟ್ ಎಂದರೇನು?

ಏಜೆಂಟ್ ಎಂದರೆ ವಿನಂತಿಯನ್ನು ಸ್ವೀಕರಿಸಿ, ಅದರ ಬಗ್ಗೆ ತರ್ಕಿಸಿ, ಕಾರ್ಯಗಳನ್ನು ಕೈಗೊಳ್ಳಬಲ್ಲ ಸಾಫ್ಟ್‌ವೇರ್‌ನ ಒಂದು ಭಾಗ. ಇದು ಸಾಮಾನ್ಯವಾಗಿ AI ಮಾದರಿಗೆ ಕರೆ ಮಾಡುವುದು, ಡೇಟಾವನ್ನು ಹುಡುಕುವುದು ಅಥವಾ ಇತರ ಸೇವೆಗಳನ್ನು ಆಹ್ವಾನಿಸುವುದರ ಮೂಲಕ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ. azd ಪ್ರಾಜೆಕ್ಟ್‌ನಲ್ಲಿ, ಏಜೆಂಟ್ ಮತ್ತೊಂದು **ಸೇವೆಯಷ್ಟೇ** ನಿಮ್ಮ ವೆಬ್ ಫ್ರಂಟ್‌ಎಂಡ್ ಅಥವಾ API ಬ್ಯಾಕ್‌ಎಂಡ್‌ನ ಜೊತೆಯಲ್ಲಿರುವುದು.

### azd ಪ್ರಾಜೆಕ್ಟ್ ರಚನೆಯಲ್ಲಿ ಏಜೆಂಟ್‌ಗಳ ಸ್ಥಾನ

azd ಪ್ರಾಜೆಕ್ಟ್ ಮೂರು ಪದರಗಳಿಂದ ಕೂಡಿದೆ: **ಮೂಲಸೌಕರ್ಯ**, **ಕೋಡ್**, ಮತ್ತು **ಕಾನ್ಫಿಗರೇಶನ್**. ಇತರ ಯಾವುದೇ ಸೇವೆಯಂತೆ ಏಜೆಂಟ್‌ಗಳೂ ಈ ಪದರಗಳಲ್ಲಿ ಅಳವಡಿಸಿಕೊಳ್ಳುತ್ತವೆ:

| ಪದರ | ಸಾಂಪ್ರದಾಯಿಕ ಆ್ಯಪ್‌ನಲ್ಲಿ ಇದರ ಕೆಲಸ | ಏಜೆಂಟ್‌ಗಾಗಿ ಇದರ ಕೆಲಸ |
|-------|-------------------------------------|---------------------------|
| **ಮೂಲಸೌಕರ್ಯ** (`infra/`) | ವೆಬ್ ಆ್ಯಪ್ ಮತ್ತು ಡೇಟಾಬೇಸ್ ಅನ್ನು ಒದಗಿಸುತ್ತದೆ | AI ಮಾದರಿ ಎಂಡ್‌ಪಾಯಿಂಟ್, ಹುಡುಕಾಟ ಸೂಚಿ ಅಥವಾ ಏಜೆಂಟ್ ಹೋಸ್ಟ್ ಅನ್ನು ಒದಗಿಸುತ್ತದೆ |
| **ಕೋಡ್** (`src/`) | ನಿಮ್ಮ ಫ್ರಂಟ್‌ಎಂಡ್ ಮತ್ತು API ಮೂಲ ಕೋಡ್ ಅನ್ನು ಒಳಗೊಂಡಿದೆ | ನಿಮ್ಮ ಏಜೆಂಟ್ ಲಾಜಿಕ್ ಮತ್ತು ಪ್ರಾಂಪ್ಟ್ ವ್ಯಾಖ್ಯಾನಗಳನ್ನು ಒಳಗೊಂಡಿದೆ |
| **ಕಾನ್ಫಿಗರೇಶನ್** (`azure.yaml`) | ನಿಮ್ಮ ಸೇವೆಗಳು ಮತ್ತು ಅವುಗಳ ಹೋಸ್ಟಿಂಗ್ ಗುರಿಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡುತ್ತದೆ | ನಿಮ್ಮ ಏಜೆಂಟ್ ಅನ್ನು ಸೇವೆಯಾಗಿ ಪಟ್ಟಿ ಮಾಡಿ, ಅದರ ಕೋಡ್ ಮತ್ತು ಹೋಸ್ಟ್‌ಗೆ ಸಂಪರ್ಕಿಸುತ್ತದೆ |

### ಇದರ ಪಾತ್ರ `azure.yaml`

ಈಗಲೇ ಸಿಂಟ್ಯಾಕ್ಸ್ ಅನ್ನು ಕಂಠಪಾಠ ಮಾಡುವ ಅಗತ್ಯವಿಲ್ಲ. ಪರಿಕಲ್ಪನಾತ್ಮಕವಾಗಿ, `azure.yaml` ಎಂದರೆ azd ಗೆ ನೀವು ಹೀಗೆ ತಿಳಿಸುವ ಫೈಲ್: *"ನನ್ನ ಅಪ್ಲಿಕೇಶನ್ ಅನ್ನು ರೂಪಿಸುವ ಸೇವೆಗಳು ಇವು, ಮತ್ತು ಅವುಗಳ ಕೋಡ್ ಇಲ್ಲಿ ಇದೆ."*

ನಿಮ್ಮ ಪ್ರಾಜೆಕ್ಟ್‌ನಲ್ಲಿ AI ಏಜೆಂಟ್ ಇದ್ದರೆ, `azure.yaml` ಆ ಏಜೆಂಟ್ ಅನ್ನು ಸೇವೆಗಳಲ್ಲಿ ಒಂದಾಗಿ ಪಟ್ಟಿ ಮಾಡುತ್ತದೆ. ಆಗ azd ಸರಿಯಾದ ಮೂಲಸೌಕರ್ಯವನ್ನು ಒದಗಿಸಲು ತಿಳಿಯುತ್ತದೆ (ಏಜೆಂಟ್ ಅನ್ನು ಹೋಸ್ಟ್ ಮಾಡಲು Microsoft Foundry Models ಎಂಡ್‌ಪಾಯಿಂಟ್ ಅಥವಾ Container App ನಂತಹ) ಮತ್ತು ನಿಮ್ಮ ಏಜೆಂಟ್ ಕೋಡ್ ಅನ್ನು ನಿಯೋಜಿಸುತ್ತದೆ—ವೆಬ್ ಆ್ಯಪ್ ಅಥವಾ API ಗಾಗಿ ಮಾಡುವಂತೆಯೇ.

ಇದರಿಂದ ಮೂಲಭೂತವಾಗಿ ಹೊಸದಾಗಿ ಕಲಿಯಬೇಕಾದದ್ದು ಏನೂ ಇಲ್ಲ. azd ವೆಬ್ ಸೇವೆಯನ್ನು ಹೇಗೆ ನಿರ್ವಹಿಸುತ್ತದೆ ಎಂಬುದು ನಿಮಗೆ ಅರ್ಥವಾಗಿದ್ದರೆ, ಅದು ಏಜೆಂಟ್ ಅನ್ನು ಹೇಗೆ ನಿರ್ವಹಿಸುತ್ತದೆ ಎಂಬುದೂ ಈಗಾಗಲೇ ನಿಮಗೆ ತಿಳಿದಿದೆ.

## ಕಾನ್ಫಿಗರೇಶನ್ ಶ್ರೇಣಿ

azd ನಲ್ಲಿ ಒಂದೇ ಸಾರ್ವತ್ರಿಕ ಓವರ್‌ಲೇ ಇಲ್ಲ; ಪ್ರತ್ಯೇಕ ಕಾನ್ಫಿಗರೇಶನ್ ಮೇಲ್ಮೈಗಳಿವೆ:
- **ಜಾಗತಿಕ ಬಳಕೆದಾರರ ಆದ್ಯತೆಗಳು**: `~/.azd/config.json`, ಇದನ್ನು ನಿರ್ವಹಿಸುವುದು `azd config`.
- **ಪ್ರಾಜೆಕ್ಟ್ ವ್ಯಾಖ್ಯಾನ**: `azure.yaml` ಸೇವೆಗಳು, ಮೂಲಸೌಕರ್ಯ ಮತ್ತು ಹೂಕ್‌ಗಳನ್ನು ನಿರ್ದಿಷ್ಟಪಡಿಸುತ್ತದೆ.
- **ಸ್ಥಳೀಯ ಪರಿಸರ ಆಯ್ಕೆ**: `.azure/config.json`.
- **ಪ್ರತಿ ಪರಿಸರದ ಮೌಲ್ಯಗಳು**: `.azure/<name>/.env`, ಇದನ್ನು ನಿರ್ವಹಿಸುವುದು `azd env`; ಹೆಚ್ಚುವರಿ ಸೆಟ್ಟಿಂಗ್‌ಗಳು ಆ ಪರಿಸರದ `config.json`.
- **ಫ್ಲ್ಯಾಗ್‌ಗಳು ಮತ್ತು ಪ್ರಕ್ರಿಯೆಯ ವೇರಿಯೇಬಲ್‌ಗಳು**: ನಿರ್ದಿಷ್ಟ ಆಜ್ಞೆಯಿಂದ ಬೆಂಬಲಿತ ಸೆಟ್ಟಿಂಗ್‌ಗಳನ್ನು ಮಾತ್ರ ಮೇಲ್ಬರಹ ಮಾಡುತ್ತವೆ/ಪ್ರೊವೈಡರ್.

ಯಾವುದೇ `azd env set` ಮೌಲ್ಯವು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಮೂಲಸೌಕರ್ಯ ಪ್ಯಾರಾಮೀಟರ್ ಅಥವಾ ನಿಯೋಜಿತ ಅಪ್ಲಿಕೇಶನ್ ಸೆಟ್ಟಿಂಗ್ ಆಗುವುದಿಲ್ಲ. ಅದನ್ನು ಪ್ಯಾರಾಮೀಟರ್ ಫೈಲ್, ಬೆಂಬಲಿತ ಸೇವಾ ಕಾನ್ಫಿಗರೇಶನ್ ಅಥವಾ ಹೂಕ್‌ನಲ್ಲಿ ಸ್ಪಷ್ಟವಾಗಿ ಉಲ್ಲೇಖಿಸಿ.

## ಜಾಗತಿಕ ಕಾನ್ಫಿಗರೇಶನ್

### ಜಾಗತಿಕ ಡೀಫಾಲ್ಟ್‌ಗಳನ್ನು ಹೊಂದಿಸುವುದು
```bash
# Set default subscription
azd config set defaults.subscription "12345678-1234-1234-1234-123456789abc"

# Set default location
azd config set defaults.location "eastus2"

# View all global configuration
azd config show

# Remove a configuration
azd config unset defaults.location
```

### ಸಾಮಾನ್ಯ ಜಾಗತಿಕ ಸೆಟ್ಟಿಂಗ್‌ಗಳು
```bash
# Discover supported settings instead of inventing configuration keys
azd config options
azd config list-alpha

# Explicit opt-in only: use Azure CLI credentials rather than azd's default login
azd config set auth.useAzCliAuth true
# Restore azd's default credential behavior
azd config unset auth.useAzCliAuth

# Use per-command flags for supported behavior
azd show --output json
azd deploy --timeout 1800   # seconds; stops waiting, not the Azure-side deployment
```

## 🏗️ ಪ್ರಾಜೆಕ್ಟ್ ಕಾನ್ಫಿಗರೇಶನ್

### azure.yaml ರಚನೆ
ಈ `azure.yaml` ಫೈಲ್ ನಿಮ್ಮ azd ಪ್ರಾಜೆಕ್ಟ್‌ನ ಹೃದಯಭಾಗವಾಗಿದೆ:

```yaml
# Minimum configuration
name: my-awesome-app
metadata:
  template: my-template@1.0.0

# Service definitions
services:
  # Frontend service
  web:
    project: ./src/web              # Source code location
    language: js                    # Programming language
    host: appservice               # Azure service type
    dist: dist                     # Build output directory
    
  # Backend API service  
  api:
    project: ./src/api
    language: python
    host: containerapp
    docker:
      context: .
      path: Dockerfile
    
# Infrastructure configuration
infra:
  provider: bicep                   # Infrastructure provider
  path: ./infra                    # Infrastructure code location

# Deployment hooks
hooks:
  preprovision:                    # Before infrastructure deployment
    shell: sh
    run: |
      echo "Preparing infrastructure..."
      ./scripts/validate-config.sh
      
  postprovision:                   # After infrastructure deployment
    shell: pwsh
    run: |
      Write-Host "Infrastructure deployed successfully"
      ./scripts/setup-database.ps1
      
  predeploy:                       # Before application deployment
    shell: sh
    run: |
      echo "Building application..."
      npm run build
      
  postdeploy:                      # After application deployment
    shell: sh
    run: |
      echo "Running post-deployment tests..."
      npm run test:integration

# Pipeline configuration
pipeline:
  provider: github                 # CI/CD provider
  variables:
    - AZURE_CLIENT_ID
    - AZURE_TENANT_ID
  secrets:
    - AZURE_CLIENT_SECRET
```

ಇದು **ಪ್ರಾಜೆಕ್ಟ್ ವ್ಯಾಖ್ಯಾನದ ಉದಾಹರಣೆ**, ಒದಗಿಸಲಾದ ಆರಂಭಿಕ ಮಾದರಿಯಲ್ಲ. ಇದನ್ನು ಚಲಾಯಿಸುವ ಮೊದಲು ಉಲ್ಲೇಖಿಸಲಾದ ಮೂಲ ಕೋಡ್ ಡೈರೆಕ್ಟರಿಗಳು, ಹೂಕ್ ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳು, ಪ್ಯಾಕೇಜ್ ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳು ಮತ್ತು ಹೊಂದಾಣಿಕೆಯ `infra/main.bicep`/`main.parameters.json` ಅನ್ನು ರಚಿಸಿ. ಡೇಟಾಬೇಸ್‌ಗಳು ಮೂಲಸೌಕರ್ಯಕ್ಕೆ ಸೇರಿವೆ; `postgres` ಅಂತರ್ನಿರ್ಮಿತ ಸೇವಾ ಹೋಸ್ಟ್ ಅಲ್ಲ. ಮೂಲಸೌಕರ್ಯ ಪ್ಯಾರಾಮೀಟರ್‌ಗಳನ್ನು ಪ್ರೊವೈಡರ್‌ನ ಪ್ಯಾರಾಮೀಟರ್ ಫೈಲ್‌ನಲ್ಲಿ ಇರಿಸಿ; `infra.parameters`.

### ಸೇವಾ ಕಾನ್ಫಿಗರೇಶನ್ ಆಯ್ಕೆಗಳು

#### ಹೋಸ್ಟ್ ಪ್ರಕಾರಗಳು
```yaml
services:
  web-static:
    host: staticwebapp           # Azure Static Web Apps
    
  web-dynamic:
    host: appservice            # Azure App Service
    
  api-containers:
    host: containerapp          # Azure Container Apps
    
  api-functions:
    host: function              # Azure Functions
    
  api-spring:
    host: springapp             # Azure Spring Apps
```

#### ಭಾಷೆ-ನಿರ್ದಿಷ್ಟ ಬಿಲ್ಡ್ ಹೂಕ್‌ಗಳು

ಕೆಳಗಿನ ಸೇವಾ ತುಣುಕುಗಳು ಹೂಕ್‌ಗಳನ್ನು ತೋರಿಸುತ್ತವೆ; ಅವುಗಳನ್ನು ಪ್ರತಿ ಸೇವೆಯ ನಿಜವಾದ `project` ಮತ್ತು `host`. `buildCommand` ಮತ್ತು `startCommand` ಜೊತೆಗೆ ವಿಲೀನಗೊಳಿಸಿ. ಇವು ಸಾಮಾನ್ಯ azd ಸೇವಾ ಗುಣಲಕ್ಷಣಗಳಲ್ಲ. ಅಪ್ಲಿಕೇಶನ್, Dockerfile ಅಥವಾ ಹೋಸ್ಟ್ ಮೂಲಸೌಕರ್ಯದಲ್ಲಿ ಆರಂಭಿಕ ಕಾರ್ಯವನ್ನು ಕಾನ್ಫಿಗರ್ ಮಾಡಿ.

```yaml
services:
  node-app:
    project: ./src/node
    host: appservice
    language: js
    hooks:
      prepackage:
        shell: sh
        run: npm run build
    
  python-app:
    project: ./src/python
    host: appservice
    language: python
    
  dotnet-app:
    project: ./src/dotnet
    host: appservice
    language: csharp
    
  java-app:
    project: ./src/java
    host: appservice
    language: java
```

## 🌟 ಪರಿಸರ ನಿರ್ವಹಣೆ

### ಪರಿಸರಗಳನ್ನು ರಚಿಸುವುದು
```bash
# Create a new environment
azd env new development

# Create with specific location
azd env new staging --location "westus2"

# Create from template
azd env new production --subscription "prod-sub-id" --location "eastus"
```

### ಪರಿಸರ ಕಾನ್ಫಿಗರೇಶನ್
ಪರಿಸರದ ಮೂಲ ಮೌಲ್ಯಗಳು `.azure/<env-name>/.env`ನಲ್ಲಿ ಇರುತ್ತವೆ; ಅವುಗಳಲ್ಲಿ `AZURE_ENV_NAME`, `AZURE_SUBSCRIPTION_ID`, ಮತ್ತು `AZURE_LOCATION`ಸೇರಿವೆ. ಹೆಚ್ಚುವರಿ ಪರಿಸರ JSON ಸೆಟ್ಟಿಂಗ್‌ಗಳಿಗಾಗಿ `azd env config get/set` ಬಳಸಿ. ಕೆಳಗಿನ JSON **ಅಪ್ಲಿಕೇಶನ್ ಸ್ಥಿತಿಯ ಪರಿಕಲ್ಪನಾತ್ಮಕ ಉದಾಹರಣೆ**, ಆಗಿದೆ; ಇದು azd ಕಾನ್ಫಿಗರೇಶನ್ ಸ್ಕೀಮಾ ಅಲ್ಲ. ಇದನ್ನು azd ಫೈಲ್‌ಗಳಿಗೆ ನಕಲಿಸಬೇಡಿ:

```json
{
  "version": 1,
  "environmentName": "development",
  "subscriptionId": "12345678-1234-1234-1234-123456789abc",
  "location": "eastus2",
  "resourceGroupName": "rg-myapp-dev-eastus2",
  "services": {
    "web": {
      "resourceId": "/subscriptions/.../resourceGroups/.../providers/Microsoft.Web/sites/web-abc123",
      "endpoints": ["https://web-abc123.azurewebsites.net"]
    },
    "api": {
      "resourceId": "/subscriptions/.../resourceGroups/.../providers/Microsoft.App/containerApps/api-def456",
      "endpoints": ["https://api-def456.azurecontainerapps.io"]
    }
  }
}
```

### ಪರಿಸರ ವೇರಿಯೇಬಲ್‌ಗಳು

**ಸರಳ ಪಠ್ಯದ ಪ್ರದರ್ಶನ ಮಾತ್ರ.** ಸಾಮಾನ್ಯ `azd env set` ಮೌಲ್ಯಗಳನ್ನು `.azure/<name>/.env` ಗೆ ಬರೆಯಲಾಗುತ್ತದೆ ಮತ್ತು read ಆಜ್ಞೆಗಳ ಮೂಲಕ ಮುದ್ರಿಸಬಹುದು. ಉದಾಹರಣೆಯ API ಕೀಯನ್ನು ನೈಜ ರುಜುವಾತಾಗಿ ಬಳಸಬೇಡಿ. ರಹಸ್ಯಗಳಿಗಾಗಿ, `azd env set-secret` ಮತ್ತು ಸ್ಪಷ್ಟ ರನ್‌ಟೈಮ್ ಸಂಪರ್ಕವನ್ನು ಬಳಸಿ.

```bash
# Set environment-specific variables
azd env set DATABASE_URL "postgresql://user:pass@host:5432/db"
azd env set API_KEY "secret-api-key"
azd env set DEBUG "true"

# View environment variables
azd env get-values

# Expected output:
# DATABASE_URL=postgresql://user:pass@host:5432/db
# API_KEY=secret-api-key
# DEBUG=true

# Remove environment variable
azd env unset DEBUG

# Verify removal
azd env get-values | grep DEBUG
# (should return nothing)
```

### ಪರಿಸರ ಟೆಂಪ್ಲೇಟ್‌ಗಳು
ಸ್ಥಿರವಾದ ಸೆಟಪ್‌ಗಾಗಿ ಪ್ರಾಜೆಕ್ಟ್ ರೂಟ್‌ನಲ್ಲಿ **ರಹಸ್ಯವಲ್ಲದ, ಕೈಯಾರೆ ನಿರ್ವಹಿಸುವ** `.env.example` ಅನ್ನು ರಚಿಸಿ. azd ಸ್ವಯಂಚಾಲಿತವಾಗಿ `env.template`:
```bash
# Required variables
AZURE_SUBSCRIPTION_ID=
AZURE_LOCATION=

# Application settings
DATABASE_NAME=
API_BASE_URL=
STORAGE_ACCOUNT_NAME=

# Optional development settings
DEBUG=false
LOG_LEVEL=info
```

### ಎಂಬ ಹೆಸರಿನ ಫೈಲ್ ಅನ್ನು ಲೋಡ್ ಮಾಡುವುದಿಲ್ಲ.

ತಂಡದಾದ್ಯಂತ ಪರಿಸರಗಳನ್ನು ಹಂಚಿಕೊಳ್ಳುವುದು **ಒಂದಕ್ಕಿಂತ ಹೆಚ್ಚು ಜನರು ಪ್ರಾಜೆಕ್ಟ್‌ನಲ್ಲಿ ಕೆಲಸ ಮಾಡುವಾಗ,**. ರೆಪೊ ಜೊತೆಗೆ ಯಾವುದು ಸಾಗಬೇಕು ಮತ್ತು ಸ್ಥಳೀಯವಾಗಿಯೇ ಯಾವುದು ಉಳಿಯಬೇಕು ಎಂಬುದನ್ನು ಒಪ್ಪಿಕೊಳ್ಳಬೇಕು. azd ಪ್ರತಿ ಪರಿಸರವನ್ನು `.azure/` ಫೋಲ್ಡರ್‌ನೊಳಗೆ ಇಡುತ್ತದೆ; ಅದರ ಎಲ್ಲ ವಿಷಯಗಳನ್ನೂ ಕಮಿಟ್ ಮಾಡಬಾರದು.

**ಇದರಲ್ಲಿರುವುದು `.azure/`:**

```
.azure/
├── config.json              # which env is currently selected (local)
└── <env-name>/
    ├── config.json          # additional environment settings
    └── .env                 # subscription, location, outputs; may contain secrets!
```

**gitignore ಮಾಡಬೇಕಾದವು.** azd ನ ಡೀಫಾಲ್ಟ್ `.gitignore` ಈಗಾಗಲೇ ಹೊರಗಿಡುತ್ತದೆ `.azure/`. ಹಾಗೆಯೇ ಇರಲಿ— `.env` ಫೈಲ್‌ಗಳಲ್ಲಿ ರಹಸ್ಯಗಳಿರಬಹುದು; ಸಂಪನ್ಮೂಲ IDಗಳು ಅವುಗಳನ್ನು ಒದಗಿಸಿದ ವ್ಯಕ್ತಿಗೆ ನಿರ್ದಿಷ್ಟವಾಗಿರುತ್ತವೆ. ಪ್ರತಿಯೊಬ್ಬ ತಂಡದ ಸದಸ್ಯರು ತಮ್ಮ **ಸ್ವಂತ** ಪರಿಸರವನ್ನು ಸ್ಥಳೀಯವಾಗಿ ರಚಿಸಿಕೊಳ್ಳುತ್ತಾರೆ:

```bash
# Every developer runs this once to get their own isolated environment
azd env new dev-alice
azd up
```

**ಪರಿಸರಗಳ ನಡುವೆ ಬದಲಾಯಿಸುವುದು.** ಹಲವು ಪರಿಸರಗಳನ್ನು ನಿರ್ವಹಿಸುವ ಡೆವಲಪರ್, ಆಜ್ಞೆಗಳನ್ನು ಚಲಾಯಿಸುವ ಮೊದಲು ಸಕ್ರಿಯ ಪರಿಸರವನ್ನು ಆಯ್ಕೆ ಮಾಡುತ್ತಾರೆ:

```bash
azd env list                 # see all local environments and which is default
azd env select staging       # make 'staging' the active environment
azd env get-values           # confirm you're pointed at the right one
```

**ತಂಡಕ್ಕೆ ರಹಸ್ಯವಲ್ಲದ ಡೀಫಾಲ್ಟ್‌ಗಳನ್ನು ಒದಗಿಸುವುದು.** ಇದನ್ನು `.env.example` ನಿರ್ಲಕ್ಷಿಸಲಾದ `.azure/` ಡೈರೆಕ್ಟರಿಯ ಹೊರಗೆ ಕಮಿಟ್ ಮಾಡಿ. ಹೊಸ ತಂಡದ ಸದಸ್ಯರು ಅದನ್ನು ನಿರ್ಲಕ್ಷಿಸಲಾದ ಸ್ಥಳೀಯ ಫೈಲ್‌ಗೆ ನಕಲಿಸಿ, ಮೌಲ್ಯಗಳನ್ನು ತುಂಬಿ, ನಂತರ `azd env set --file <local-file>`ಬಳಸಿ ಸ್ಪಷ್ಟವಾಗಿ ಆಮದು ಮಾಡಿಕೊಳ್ಳುತ್ತಾರೆ. ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತಿರುವ ಪರಿಸರದ ಮೇಲೆ ಖಾಲಿ ಪ್ಲೇಸ್‌ಹೋಲ್ಡರ್‌ಗಳನ್ನು ಎಂದಿಗೂ ಆಮದು ಮಾಡಬೇಡಿ.

**CI ನಲ್ಲಿನ ಪರಿಸರಗಳು/CD.** ಪೈಪ್‌ಲೈನ್‌ಗಳು ನಿಮ್ಮ ಸ್ಥಳೀಯ `.azure/` ಫೋಲ್ಡರ್‌ನಿಂದ ಓದುವುದಿಲ್ಲ. ಬದಲಿಗೆ, ಪರಿಸರದ ಮೌಲ್ಯಗಳನ್ನು ಪೈಪ್‌ಲೈನ್ ವೇರಿಯೇಬಲ್‌ಗಳಾಗಿ ನೀಡಿ/ಮತ್ತು azd ಅವನ್ನು ಪ್ರಕ್ರಿಯೆಯ ಪರಿಸರದಿಂದ ಓದುತ್ತದೆ:

```bash
# In CI, azd reads these from the environment, not from .azure/
export AZURE_ENV_NAME=production
export AZURE_LOCATION=eastus2
export AZURE_SUBSCRIPTION_ID="<sub-id>"
azd provision --no-prompt
azd deploy --no-prompt
```

> **ಹೆಬ್ಬೆರಳಿನ ನಿಯಮ:** ಮೂಲಸೌಕರ್ಯ ಕೋಡ್ (`infra/`, `azure.yaml`) Git ನಲ್ಲಿ ಹಂಚಿಕೊಳ್ಳಲಾಗುತ್ತದೆ; ಪರಿಸರದ *ಸ್ಥಿತಿ ಮತ್ತು ರಹಸ್ಯಗಳು* (`.azure/`) ಪ್ರತಿ ಡೆವಲಪರ್ ಮತ್ತು ಪೈಪ್‌ಲೈನ್‌ಗೆ ಪ್ರತ್ಯೇಕವಾಗಿರುತ್ತವೆ. `azd pipeline config` ಪೈಪ್‌ಲೈನ್ ವೇರಿಯೇಬಲ್‌ಗಳನ್ನು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಹೊಂದಿಸುತ್ತದೆ.

## 🔐 ದೃಢೀಕರಣ ಕಾನ್ಫಿಗರೇಶನ್

### Azure CLI ಸಂಯೋಜನೆ
```bash
# Explicit opt-in; NOT the default
azd config set auth.useAzCliAuth true

# Login with specific tenant
az login --tenant "<tenant-id>"

# Set default subscription
az account set --subscription "<subscription-id>"
```

### ಸೇವಾ ಪ್ರಿನ್ಸಿಪಲ್ ದೃಢೀಕರಣ
CI/CD ಪೈಪ್‌ಲೈನ್‌ಗಳಿಗಾಗಿ:
```bash
# Set environment variables
export AZURE_CLIENT_ID="your-client-id"
export AZURE_CLIENT_SECRET="your-client-secret"
export AZURE_TENANT_ID="your-tenant-id"

# Authenticate azd explicitly (prefer pipeline federation over a long-lived secret)
azd auth login --client-id "$AZURE_CLIENT_ID" \
  --client-secret "$AZURE_CLIENT_SECRET" --tenant-id "$AZURE_TENANT_ID"
```

### ನಿರ್ವಹಿತ ಐಡೆಂಟಿಟಿ
Azure-ಹೋಸ್ಟ್ ಮಾಡಿದ ಪರಿಸರಗಳಿಗಾಗಿ:
```bash
# Enable managed identity authentication
azd auth login --managed-identity
# Alternative: choose an identity assigned to the host by client ID
azd auth login --managed-identity --client-id "<managed-identity-client-id>"
```

## 🏗️ ಮೂಲಸೌಕರ್ಯ ಕಾನ್ಫಿಗರೇಶನ್

### Bicep ಪ್ಯಾರಾಮೀಟರ್‌ಗಳು
ಮೂಲಸೌಕರ್ಯ ಪ್ಯಾರಾಮೀಟರ್‌ಗಳನ್ನು ಇಲ್ಲಿ ಕಾನ್ಫಿಗರ್ ಮಾಡಿ `infra/main.parameters.json`:
```json
{
  "$schema": "https://schema.management.azure.com/schemas/2019-04-01/deploymentParameters.json#",
  "contentVersion": "1.0.0.0",
  "parameters": {
    "environmentName": {
      "value": "${AZURE_ENV_NAME}"
    },
    "location": {
      "value": "${AZURE_LOCATION}"
    },
    "appServiceSkuName": {
      "value": "B1"
    },
    "databaseSkuName": {
      "value": "Standard_B1ms"
    }
  }
}
```

### Terraform ಕಾನ್ಫಿಗರೇಶನ್
Terraform ಪ್ರಾಜೆಕ್ಟ್‌ಗಳಿಗಾಗಿ, azd ಪ್ಲೇಸ್‌ಹೋಲ್ಡರ್‌ಗಳನ್ನು `infra/main.tfvars.json`ನಲ್ಲಿ ಬದಲಾಯಿಸುತ್ತದೆ. ಈ ಹೆಸರುಗಳು ಘೋಷಿಸಲಾದ Terraform ಇನ್‌ಪುಟ್ ವೇರಿಯೇಬಲ್‌ಗಳಿಗೆ ಹೊಂದಿಕೆಯಾಗಬೇಕು:
```json
{
  "environment_name": "${AZURE_ENV_NAME}",
  "location": "${AZURE_LOCATION}",
  "app_service_sku": "B1"
}
```

## 🚀 ನಿಯೋಜನೆ ಕಾನ್ಫಿಗರೇಶನ್

### ಬಿಲ್ಡ್ ಕಾನ್ಫಿಗರೇಶನ್
```yaml
# In azure.yaml
services:
  web:
    project: ./src/web
    host: appservice
    language: js
    dist: build
    hooks:
      prepackage:
        shell: sh
        run: |
          set -e
          NODE_ENV=production REACT_APP_API_URL="$API_URL" npm run build:prod
    
  api:
    project: ./src/api
    host: appservice
    language: python
    hooks:
      prepackage:
        shell: sh
        run: |
          set -e
          python -m pip install -r requirements.txt
          PYTHONPATH=src python -m pytest tests/
```

### Docker ಕಾನ್ಫಿಗರೇಶನ್
```yaml
services:
  api:
    project: ./src/api
    host: containerapp
    docker:
      context: .
      path: Dockerfile
      buildArgs:
        - NODE_ENV=production
        - API_VERSION=v1.0.0
```
ಪಥಗಳು ಸೇವಾ ಪ್ರಾಜೆಕ್ಟ್‌ಗೆ ಸಂಬಂಧಿತವಾಗಿವೆ. Dockerfile ಅದು ಬಳಸುವ ಯಾವುದೇ `ARG` ಮೌಲ್ಯಗಳನ್ನು ಘೋಷಿಸಬೇಕು. ಬಹು-ಹಂತದ ಬಿಲ್ಡ್‌ಗಾಗಿ, ನಿಯೋಜಿಸಬಹುದಾದ ಹಂತವನ್ನು ಕೊನೆಯದಾಗಿ ಇರಿಸಿ ಅಥವಾ ಕಸ್ಟಮ್ ಪ್ಯಾಕೇಜಿಂಗ್ ಕಾರ್ಯಪ್ರವಾಹ ಬಳಸಿ; `docker.target` ಪರಿಶೀಲಿಸಿದ ಸ್ಕೀಮಾದಲ್ಲಿ ಬೆಂಬಲಿತ ಗುಣಲಕ್ಷಣವಲ್ಲ.

## 🔧 ಸುಧಾರಿತ ಕಾನ್ಫಿಗರೇಶನ್

### ಕಸ್ಟಮ್ ಸಂಪನ್ಮೂಲ ಹೆಸರಿಸುವಿಕೆ
```yaml
# azure.yaml fragment: override resource-group discovery where appropriate
resourceGroup: rg-${AZURE_ENV_NAME}
```

Bicep ನಲ್ಲಿ ನಿಜವಾದ ಸಂಪನ್ಮೂಲ ಹೆಸರುಗಳನ್ನು ವ್ಯಾಖ್ಯಾನಿಸಿ/Terraform; ಮತ್ತು ಸಂಪನ್ಮೂಲ-ಗುಂಪಿನ ರಚನೆಯನ್ನು ಈ ಸೆಟ್ಟಿಂಗ್‌ಗೆ ಹೊಂದಿಕೆಯಾಗುವಂತೆ ಇರಿಸಿ. ಸಾಮಾನ್ಯ `naming.storageAccount` ಅಥವಾ `naming.keyVault` ಕಾನ್ಫಿಗರೇಶನ್ ಕೀಗಳಿಲ್ಲ.

### ನೆಟ್‌ವರ್ಕ್ ಕಾನ್ಫಿಗರೇಶನ್
```json
{
  "vnetAddressPrefix": { "value": "10.0.0.0/16" },
  "subnetAddressPrefix": { "value": "10.0.1.0/24" },
  "enablePrivateEndpoints": { "value": true }
}
```

ಈ **ಉದಾಹರಣಾತ್ಮಕ ಪ್ಯಾರಾಮೀಟರ್ ನಮೂದುಗಳನ್ನು** ಅಡಿಯಲ್ಲಿ `infra/main.parameters.json` ಗೆ ವಿಲೀನಗೊಳಿಸಿ `parameters`, ಮತ್ತು Bicep ನಲ್ಲಿ ಹೊಂದಾಣಿಕೆಯ ಪ್ಯಾರಾಮೀಟರ್‌ಗಳನ್ನು ಘೋಷಿಸಿ ಬಳಸಿಕೊಳ್ಳಿ. ಅವು ಸ್ವತಃ ಏನನ್ನೂ ಮಾಡುವುದಿಲ್ಲ.

### ಮೇಲ್ವಿಚಾರಣಾ ಕಾನ್ಫಿಗರೇಶನ್
Bicep ನಲ್ಲಿ Application Insights ಮತ್ತು Log Analytics ಅನ್ನು ಒದಗಿಸಿ/Terraform; ಮತ್ತು ನಿಮ್ಮ SDK ನಲ್ಲಿ ಅಪ್ಲಿಕೇಶನ್ ಟೆಲಿಮೆಟ್ರಿಯನ್ನು ಕಾನ್ಫಿಗರ್ ಮಾಡಿ. ಈ ಸಂಪನ್ಮೂಲಗಳನ್ನು ರಚಿಸುವ ಸಾಮಾನ್ಯ ಮೇಲ್ಮಟ್ಟದ `monitoring` ಬ್ಲಾಕ್ `azure.yaml` ನಲ್ಲಿ ಇಲ್ಲ. ನೋಡಿ [ಮೇಲ್ವಿಚಾರಣಾ ಮೂಲಸೌಕರ್ಯ](../chapter-04-infrastructure/provisioning.md#-monitoring-and-observability).

## 🎯 ಪರಿಸರ-ನಿರ್ದಿಷ್ಟ ಕಾನ್ಫಿಗರೇಶನ್‌ಗಳು

### ಅಭಿವೃದ್ಧಿ ಪರಿಸರ
```bash
# .azure/development/.env
DEBUG=true
LOG_LEVEL=debug
ENABLE_HOT_RELOAD=true
MOCK_EXTERNAL_APIS=true
```

### ಸ್ಟೇಜಿಂಗ್ ಪರಿಸರ
```bash
# .azure/staging/.env
DEBUG=false
LOG_LEVEL=info
ENABLE_MONITORING=true
USE_PRODUCTION_APIS=true
```

### ಉತ್ಪಾದನಾ ಪರಿಸರ
```bash
# .azure/production/.env
DEBUG=false
LOG_LEVEL=error
ENABLE_MONITORING=true
ENABLE_SECURITY_HEADERS=true
```

## 🔍 ಕಾನ್ಫಿಗರೇಶನ್ ಮೌಲ್ಯೀಕರಣ

### ಕಾನ್ಫಿಗರೇಶನ್ ಮೌಲ್ಯೀಕರಿಸಿ
```bash
# Inspect supported global settings and current project
azd config options
azd show

# Test environment variables
azd env get-values

# Validate infrastructure
azd provision --preview
```

### ಕಾನ್ಫಿಗರೇಶನ್ ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳು
ಇಲ್ಲಿ ಮೌಲ್ಯೀಕರಣ ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳನ್ನು ರಚಿಸಿ `scripts/`:

```bash
#!/bin/bash
# scripts/validate-config.sh

echo "Validating configuration..."

# Check required environment variables
if [ -z "$AZURE_SUBSCRIPTION_ID" ]; then
  echo "Error: AZURE_SUBSCRIPTION_ID not set"
  exit 1
fi

# Ask azd to load the project (not full schema or infrastructure validation)
if ! azd show --output json; then
  echo "Error: Could not load the azd project"
  exit 1
fi

echo "Configuration validation passed!"
```

## 🎓 ಉತ್ತಮ ಅಭ್ಯಾಸಗಳು

### 1. ಪರಿಸರ ವೇರಿಯೇಬಲ್‌ಗಳನ್ನು ಬಳಸಿ
```yaml
# Good: Use environment variables
database:
  connectionString: ${DATABASE_CONNECTION_STRING}

```

ಸೂಕ್ಷ್ಮ ಮೌಲ್ಯಗಳನ್ನು ಕೋಡ್‌ನಲ್ಲಿ ನೇರವಾಗಿ ಸೇರಿಸುವುದನ್ನು ತಪ್ಪಿಸಿ (ಪ್ರತ್ಯೇಕವಾದ ಉದಾಹರಣಾತ್ಮಕ ಕಾನ್ಫಿಗರೇಶನ್; ಅದೇ ಫೈಲ್‌ನಲ್ಲಿರುವ ಎರಡನೇ `database` ಕೀ ಅಲ್ಲ):

```yaml
# Avoid: Hardcode sensitive values
database:
  connectionString: "Server=myserver;Database=mydb;User=myuser;Password=mypassword"
```

### 2. ಕಾನ್ಫಿಗರೇಶನ್ ಫೈಲ್‌ಗಳನ್ನು ವ್ಯವಸ್ಥಿತಗೊಳಿಸಿ
```
.azure/
├── config.json              # Global project config
├── development/
│   ├── config.json         # Dev environment config
│   └── .env                # Dev environment variables
├── staging/
│   ├── config.json         # Staging environment config
│   └── .env                # Staging environment variables
└── production/
    ├── config.json         # Production environment config
    └── .env                # Production environment variables
```

### 3. ಆವೃತ್ತಿ ನಿಯಂತ್ರಣದ ಪರಿಗಣನೆಗಳು
```bash
# .gitignore
.azure/*/config.json         # Environment configs (contain resource IDs)
.azure/*/.env               # Environment variables (may contain secrets)
.env                        # Local environment file
```

### 4. ಕಾನ್ಫಿಗರೇಶನ್ ದಾಖಲಾತಿ
ನಿಮ್ಮ ಕಾನ್ಫಿಗರೇಶನ್ ಅನ್ನು ಇಲ್ಲಿ ದಾಖಲಿಸಿ `CONFIG.md`:
```markdown
# Configuration Guide

## Required Environment Variables
- `DATABASE_CONNECTION_STRING`: Connection string for the database
- `API_KEY`: API key for external service
- `STORAGE_ACCOUNT_KEY`: Azure Storage account key

## Environment-Specific Settings
- Development: Uses local database, debug logging enabled
- Staging: Uses staging database, info logging
- Production: Uses production database, error logging only
```

## 🎯 ಪ್ರಾಯೋಗಿಕ ಅಭ್ಯಾಸಗಳು

### ಅಭ್ಯಾಸ 1: ಬಹು-ಪರಿಸರ ಕಾನ್ಫಿಗರೇಶನ್ (15 ನಿಮಿಷಗಳು)

**ಗುರಿ**: ವಿಭಿನ್ನ ಮೌಲ್ಯಗಳಿರುವ ಮೂರು ಸ್ಥಳೀಯ ಪರಿಸರಗಳನ್ನು ರಚಿಸಿ ಮತ್ತು ಕಾನ್ಫಿಗರ್ ಮಾಡಿ. ಪ್ರಾರಂಭಿಕಗೊಳಿಸಿದ ಪ್ರಾಜೆಕ್ಟ್‌ನಿಂದ ಆರಂಭಿಸಿ; ಇವು ಈಗಾಗಲೇ ಇದ್ದರೆ ಬಳಕೆಯಾಗದ ಹೆಸರುಗಳನ್ನು ಬಳಸಿ. ನಿಮ್ಮ ಟೆಂಪ್ಲೇಟ್ ಅವನ್ನು ಬಳಸಿಕೊಳ್ಳುವವರೆಗೆ, ಈ ಅಪ್ಲಿಕೇಶನ್-ನಿರ್ದಿಷ್ಟ ಮೌಲ್ಯಗಳು ಟೆಲಿಮೆಟ್ರಿ/ರನ್‌ಟೈಮ್ ಸೆಟ್ಟಿಂಗ್‌ಗಳನ್ನು ಬದಲಾಯಿಸುವುದಿಲ್ಲ.

```bash
# Create development environment
azd env new dev
azd env set LOG_LEVEL debug
azd env set ENABLE_TELEMETRY false
azd env set APP_INSIGHTS_SAMPLING 100

# Create staging environment
azd env new staging
azd env set LOG_LEVEL info
azd env set ENABLE_TELEMETRY true
azd env set APP_INSIGHTS_SAMPLING 50

# Create production environment
azd env new production
azd env set LOG_LEVEL error
azd env set ENABLE_TELEMETRY true
azd env set APP_INSIGHTS_SAMPLING 10

# Verify each environment
azd env select dev && azd env get-values
azd env select staging && azd env get-values
azd env select production && azd env get-values
```

**ಯಶಸ್ಸಿನ ಮಾನದಂಡಗಳು:**
- [ ] ಮೂರು ಪರಿಸರಗಳು ಯಶಸ್ವಿಯಾಗಿ ರಚನೆಯಾಗಿವೆ
- [ ] ಪ್ರತಿ ಪರಿಸರಕ್ಕೂ ವಿಶಿಷ್ಟ ಕಾನ್ಫಿಗರೇಶನ್ ಇದೆ
- [ ] ದೋಷಗಳಿಲ್ಲದೆ ಪರಿಸರಗಳ ನಡುವೆ ಬದಲಾಯಿಸಬಹುದು
- [ ] `azd env list` ಮೂರು ಪರಿಸರಗಳನ್ನೂ ತೋರಿಸುತ್ತದೆ

### ಅಭ್ಯಾಸ 2: Key Vault ರಹಸ್ಯ ಉಲ್ಲೇಖಗಳು (10-20 ನಿಮಿಷಗಳು)

**ಗುರಿ**: ಸರಳ ಪಠ್ಯದ ಬದಲು Key Vault ಉಲ್ಲೇಖವನ್ನು ಸಂಗ್ರಹಿಸಿ. **ಆರಂಭಿಕ ಸ್ಥಿತಿ:** ಪ್ರಾರಂಭಿಕಗೊಳಿಸಿದ ಪರಿಸರ, Azure ಗೆ ಸೈನ್ ಇನ್ ಆಗಿರುವ ಸ್ಥಿತಿ, ಮತ್ತು ರಚಿಸಲು ಅನುಮತಿಗಳಿರುವ Key Vault ಗೆ ಪ್ರವೇಶ/ಮತ್ತು ನಕಲಿ ರಹಸ್ಯವನ್ನು ಓದುವ ಅನುಮತಿ. Vault ಕಾರ್ಯಾಚರಣೆಗಳಿಗೆ ಶುಲ್ಕ ವಿಧಿಸಬಹುದು.

```bash
# Follow the interactive prompts; use a dummy training value, not a production key
azd env set-secret TRAINING_API_KEY

# Set non-secret config
azd env set DB_HOST "mydb.postgres.database.azure.com"
azd env set DB_NAME "production_db"

# Inspect .azure/<environment>/.env locally: TRAINING_API_KEY should
# contain an azd Key Vault reference, not the dummy secret text.
# Do not print resolved values in CI or shared terminal logs.
```

**ಯಶಸ್ಸಿನ ಮಾನದಂಡಗಳು:**
- [ ] ಸಂವಾದಾತ್ಮಕ ಆಜ್ಞೆಯು ಆಯ್ಕೆಮಾಡಿದ vault ಮತ್ತು ರಹಸ್ಯ ಉಲ್ಲೇಖವನ್ನು ವರದಿ ಮಾಡುತ್ತದೆ
- [ ] ಸ್ಥಳೀಯ `.env` ಫೈಲ್‌ನಲ್ಲಿ ನಕಲಿ ರಹಸ್ಯದ ಬದಲು ಉಲ್ಲೇಖವಿದೆ
- [ ] ರನ್‌ಟೈಮ್ ಐಡೆಂಟಿಟಿ/RBAC ಮತ್ತು ಬಳಕೆಯನ್ನು ಇನ್ನೂ ಕಾನ್ಫಿಗರ್ ಮಾಡಬೇಕೆಂದು ವಿವರಿಸಬಹುದು

**ಸಾಮಾನ್ಯ ಸಮಸ್ಯೆಗಳು:** 403 ದೋಷಕ್ಕೆ ಸರಿಯಾದ vault ಡೇಟಾ-ಪ್ಲೇನ್ ಪಾತ್ರ ಮತ್ತು ಅದು ಅನ್ವಯವಾಗಲು ಬೇಕಾದ ಸಮಯ ಅಗತ್ಯ; `azd env set ... --secret` ಮಾನ್ಯ ಆಜ್ಞೆಯಲ್ಲ. ಸಾಮಾನ್ಯ `get-values`/`get-value` ಔಟ್‌ಪುಟ್ ಅನ್ನು ರಹಸ್ಯ ಮರೆಮಾಡಲಾಗಿದೆ ಎಂದು ಭಾವಿಸಬಾರದು. ತರಬೇತಿ ಉಲ್ಲೇಖವನ್ನು `azd env unset TRAINING_API_KEY`ಬಳಸಿ ತೆಗೆದುಹಾಕಿ; ಇದರಿಂದ vault ರಹಸ್ಯ ಅಳಿಯುವುದಿಲ್ಲ. ನೀವು ಅದನ್ನು ರಚಿಸಿದ್ದರೆ ಪ್ರತ್ಯೇಕವಾಗಿ ಸ್ವಚ್ಛಗೊಳಿಸಬೇಕು.

## ಮುಂದಿನ ಹಂತಗಳು

- [ನಿಮ್ಮ ಮೊದಲ ಪ್ರಾಜೆಕ್ಟ್](../chapter-01-foundation/first-project.md) - ಕಾನ್ಫಿಗರೇಶನ್ ಅನ್ನು ಪ್ರಾಯೋಗಿಕವಾಗಿ ಬಳಸಿ
- [ನಿಯೋಜನೆ ಮಾರ್ಗದರ್ಶಿ](../chapter-04-infrastructure/deployment-guide.md) - ನಿಯೋಜನೆಗಾಗಿ ಕಾನ್ಫಿಗರೇಶನ್ ಬಳಸಿ
- [ಸಂಪನ್ಮೂಲಗಳನ್ನು ಒದಗಿಸುವುದು](../chapter-04-infrastructure/provisioning.md) - ಉತ್ಪಾದನೆಗೆ ಸಿದ್ಧವಾದ ಕಾನ್ಫಿಗರೇಶನ್‌ಗಳು

## ಉಲ್ಲೇಖಗಳು

- [azd ಕಾನ್ಫಿಗರೇಶನ್ ಉಲ್ಲೇಖ](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/reference)
- [azure.yaml ಸ್ಕೀಮಾ](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-schema)
- [ಪರಿಸರ ವೇರಿಯೇಬಲ್‌ಗಳು](https://learn.microsoft.com/azure/developer/azure-developer-cli/manage-environment-variables)

---

**ಅಧ್ಯಾಯ ನ್ಯಾವಿಗೇಶನ್:**
- **📚 ಕೋರ್ಸ್ ಮುಖಪುಟ**: [AZD ಆರಂಭಿಕರಿಗಾಗಿ](../../README.md)
- **📖 ಪ್ರಸ್ತುತ ಅಧ್ಯಾಯ**: ಅಧ್ಯಾಯ 3 - ಸಂರಚನೆ ಮತ್ತು ದೃಢೀಕರಣ
- **⬅️ ಹಿಂದಿನದು**: [ನಿಮ್ಮ ಮೊದಲ ಪ್ರಾಜೆಕ್ಟ್](../chapter-01-foundation/first-project.md)
- **➡️ ಮುಂದಿನ ಅಧ್ಯಾಯ**: [ಅಧ್ಯಾಯ 4: ಕೋಡ್ ರೂಪದ ಮೂಲಸೌಕರ್ಯ](../chapter-04-infrastructure/deployment-guide.md)
- **ಮುಂದಿನ ಪಾಠ**: [ದೃಢೀಕರಣ ಮತ್ತು ಭದ್ರತೆ](authsecurity.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->