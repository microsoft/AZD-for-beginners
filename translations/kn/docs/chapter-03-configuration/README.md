# ಅಧ್ಯಾಯ 3: ಸಂರಚನೆ ಮತ್ತು ದೃಢೀಕರಣ

**📚 ಕೋರ್ಸ್**: [ಆರಂಭಿಕರಿಗಾಗಿ AZD](../../README.md) | **⏱️ ಅವಧಿ**: ಏಕೀಕರಣ ಅಭ್ಯಾಸ ಸೇರಿದಂತೆ 90-150 ನಿಮಿಷಗಳು | **⭐ ಕಠಿಣತೆ**: ಮಧ್ಯಂತರ

---

## ಅವಲೋಕನ

ಈ ಅಧ್ಯಾಯವು Azure Developer CLI ನಿಯೋಜನೆಗಳಿಗಾಗಿ ಪರಿಸರ ಸಂರಚನೆ, ದೃಢೀಕರಣ ಮಾದರಿಗಳು ಮತ್ತು ಭದ್ರತಾ ಉತ್ತಮ ಅಭ್ಯಾಸಗಳನ್ನು ಒಳಗೊಂಡಿದೆ.

> **ಪರಿಶೀಲನೆಯ ವ್ಯಾಪ್ತಿ:** ಅಧ್ಯಾಯದ ಆಜ್ಞೆಗಳನ್ನು ಇದರೊಂದಿಗೆ ಹೋಲಿಸಿ ಪರಿಶೀಲಿಸಲಾಗಿದೆ `azd 1.37.2` ನವೆಂಬರ್‌ನಲ್ಲಿ.
> ಪ್ರತ್ಯೇಕವಾದ [ಡಿಸೆಂಬರ್‌ನ ಮಾದರಿ ಮೌಲ್ಯಮಾಪನ](../../examples/VALIDATION.md) ಬಳಸುತ್ತದೆ
> `azd 1.40.2` ಮತ್ತು ಆಯ್ದ ನೇರ Azure ಪರಿಶೀಲನೆಗಳನ್ನು ಒಳಗೊಂಡಿದೆ; ಪ್ರತಿಯೊಂದು ಪಾಠದ ಭಾಗವನ್ನೂ ಅಲ್ಲ.

## ಕಲಿಕೆಯ ಉದ್ದೇಶಗಳು

ಈ ಅಧ್ಯಾಯವನ್ನು ಪೂರ್ಣಗೊಳಿಸಿದ ನಂತರ, ನೀವು:
- AZD ಸಂರಚನಾ ಶ್ರೇಣಿಯನ್ನು ಕರಗತ ಮಾಡಿಕೊಳ್ಳುವಿರಿ
- ಬಹು ಪರಿಸರಗಳನ್ನು ನಿರ್ವಹಿಸುವಿರಿ (dev, staging, prod)
- ನಿರ್ವಹಿತ ಗುರುತುಗಳೊಂದಿಗೆ ಸುರಕ್ಷಿತ ದೃಢೀಕರಣವನ್ನು ಜಾರಿಗೊಳಿಸುವಿರಿ
- ಪರಿಸರ-ನಿರ್ದಿಷ್ಟ ಸೆಟ್ಟಿಂಗ್‌ಗಳನ್ನು ಸಂರಚಿಸುವಿರಿ

---

## 📚 ಪಾಠಗಳು

| # | ಪಾಠ | ವಿವರಣೆ | ಸಮಯ |
|---|--------|-------------|------|
| 1 | [ಸಂರಚನಾ ಮಾರ್ಗದರ್ಶಿ](configuration.md) | ಪರಿಸರದ ಸಿದ್ಧತೆ ಮತ್ತು ನಿರ್ವಹಣೆ | 30 ನಿಮಿಷ |
| 2 | [ದೃಢೀಕರಣ ಮತ್ತು ಭದ್ರತೆ](authsecurity.md) | ನಿರ್ವಹಿತ ಗುರುತು ಮತ್ತು RBAC ಮಾದರಿಗಳು | 30 ನಿಮಿಷ |

---

## 🚀 ತ್ವರಿತ ಪ್ರಾರಂಭ

ಇದರ ಮೂಲ ಡೈರೆಕ್ಟರಿಯಿಂದ ಚಲಾಯಿಸಿ: **ಈಗಾಗಲೇ ಆರಂಭೀಕರಿಸಲಾದ azd ಅಪ್ಲಿಕೇಶನ್**, ಇವು ಈಗಾಗಲೇ ಅಸ್ತಿತ್ವದಲ್ಲಿದ್ದರೆ, ಬಳಕೆಯಾಗದ ಪರಿಸರದ ಹೆಸರುಗಳನ್ನು ಬಳಸಿ.

```bash
# Create multiple environments
azd env new dev
azd env new staging
azd env new prod

# Switch environments
azd env select prod

# Set environment variables
azd env set AZURE_LOCATION eastus
azd env set SKU_NAME P1v3

# View configuration
azd env get-values
```

`SKU_NAME` ಉದಾಹರಣೆಗೆ ಮಾತ್ರ: ನಿಮ್ಮ ಟೆಂಪ್ಲೇಟ್ ಇದನ್ನು ಸ್ಪಷ್ಟವಾಗಿ ಬಳಸಿಕೊಂಡರೆ ಮಾತ್ರ ಇದು ಮೂಲಸೌಕರ್ಯದ ಮೇಲೆ ಪರಿಣಾಮ ಬೀರುತ್ತದೆ. ಸಾಮಾನ್ಯ `azd env set` ಮೌಲ್ಯಗಳನ್ನು ಸ್ಥಳೀಯವಾಗಿ ಸರಳ ಪಠ್ಯ ರೂಪದಲ್ಲಿ ಉಳಿಸಲಾಗುತ್ತದೆ; ಅವು ಸುರಕ್ಷಿತ ರಹಸ್ಯ ಸಂಗ್ರಹಣೆಯಲ್ಲ.

---

## 🔧 ಸಂರಚನಾ ಶ್ರೇಣಿ

ಮೂರು ವಿಭಿನ್ನ ಸಂರಚನಾ ಅಂಶಗಳನ್ನು ಪ್ರತ್ಯೇಕವಾಗಿರಿಸಿ: ಜಾಗತಿಕ ಆದ್ಯತೆಗಳು (`azd config`), ಪ್ರಾಜೆಕ್ಟ್ ರಚನೆ (`azure.yaml`), ಮತ್ತು ಪ್ರತಿ ಪರಿಸರದ ಮೌಲ್ಯಗಳು (`azd env`). ಫ್ಲ್ಯಾಗ್‌ಗಳು ಅವು ಬೆಂಬಲಿಸುವ ಸೆಟ್ಟಿಂಗ್‌ಗಳನ್ನಷ್ಟೇ ಮೀರಿಸುತ್ತವೆ; ಯಾವುದೇ ಪರಿಸರ ಚರಗಳನ್ನು `azure.yaml` ಅಥವಾ Bicep‌ಗೆ ಸಾರ್ವತ್ರಿಕವಾಗಿ ಅನ್ವಯಿಸುವ ವ್ಯವಸ್ಥೆ ಇಲ್ಲ.

---

## 🔐 ಭದ್ರತಾ ಉತ್ತಮ ಅಭ್ಯಾಸಗಳು

```bash
# Runtime managed identity must be enabled in infrastructure and granted RBAC.
# To authenticate azd itself on an Azure host with an assigned identity:
# azd auth login --managed-identity

# Check AZD authentication status
azd auth login --check-status

# Optional: verify Azure CLI context if you plan to run az commands
az account show

# Re-authenticate if needed
azd auth login

# Optional: refresh Azure CLI authentication for az commands
az login
```

---

## 🔗 ನ್ಯಾವಿಗೇಶನ್

| ದಿಕ್ಕು | ಅಧ್ಯಾಯ |
|-----------|---------|
| **ಹಿಂದಿನದು** | [ಅಧ್ಯಾಯ 2: AI ಅಭಿವೃದ್ಧಿ](../chapter-02-ai-development/README.md) |
| **ಮುಂದಿನದು** | [ಅಧ್ಯಾಯ 4: ಮೂಲಸೌಕರ್ಯ](../chapter-04-infrastructure/README.md) |

---

## 📖 ಸಂಬಂಧಿತ ಸಂಪನ್ಮೂಲಗಳು

- [ನಿಯೋಜನೆಗೆ ಮುನ್ನದ ಪರಿಶೀಲನೆಗಳು](../chapter-06-pre-deployment/README.md)
- [ದೋಷನಿವಾರಣೆ](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->