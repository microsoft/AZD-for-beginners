# ಸ್ಥಾಪನೆ ಮತ್ತು ಸೆಟಪ್ ಮಾರ್ಗದರ್ಶಿ

**ಅಧ್ಯಾಯ ನ್ಯಾವಿಗೇಶನ್:**
- **📚 ಕೋರ್ಸ್ ಮುಖಪುಟ**: [ಆರಂಭಿಕರಿಗಾಗಿ AZD](../../README.md)
- **📖 ಪ್ರಸ್ತುತ ಅಧ್ಯಾಯ**: ಅಧ್ಯಾಯ 1 - ಮೂಲಭೂತಗಳು ಮತ್ತು ತ್ವರಿತ ಆರಂಭ
- **⬅️ ಹಿಂದಿನದು**: [AZD ಮೂಲಭೂತಗಳು](azd-basics.md)
- **➡️ ಮುಂದಿನದು**: [ನಿಮ್ಮ ಮೊದಲ ಪ್ರಾಜೆಕ್ಟ್](first-project.md)
- **🚀 ಮುಂದಿನ ಅಧ್ಯಾಯ**: [ಅಧ್ಯಾಯ 2: AI-ಆದ್ಯತೆಯ ಅಭಿವೃದ್ಧಿ](../chapter-02-ai-development/microsoft-foundry-integration.md)

## ಪರಿಚಯ

ಈ ಸಮಗ್ರ ಮಾರ್ಗದರ್ಶಿಯು Azure Developer CLI ಅನ್ನು ಸ್ಥಾಪಿಸುವ ಮತ್ತು ಸಂರಚಿಸುವ ಪ್ರಕ್ರಿಯೆಯಲ್ಲಿ ನಿಮಗೆ ಹಂತ ಹಂತವಾಗಿ ನೆರವಾಗುತ್ತದೆ (azd) ನಿಮ್ಮ ಸಿಸ್ಟಮ್‌ನಲ್ಲಿ. ವಿವಿಧ ಆಪರೇಟಿಂಗ್ ಸಿಸ್ಟಮ್‌ಗಳಿಗೆ ಹಲವು ಸ್ಥಾಪನಾ ವಿಧಾನಗಳು, ದೃಢೀಕರಣ ಸೆಟಪ್ ಮತ್ತು Azure ನಿಯೋಜನೆಗಳಿಗಾಗಿ ನಿಮ್ಮ ಅಭಿವೃದ್ಧಿ ಪರಿಸರವನ್ನು ಸಿದ್ಧಪಡಿಸುವ ಆರಂಭಿಕ ಸಂರಚನೆಯನ್ನು ನೀವು ಕಲಿಯುವಿರಿ.

## ಕಲಿಕೆಯ ಗುರಿಗಳು

ಈ ಪಾಠದ ಅಂತ್ಯದ ವೇಳೆಗೆ, ನೀವು ಇವುಗಳನ್ನು ಮಾಡಲು ಸಾಧ್ಯವಾಗುತ್ತದೆ:
- ನಿಮ್ಮ ಆಪರೇಟಿಂಗ್ ಸಿಸ್ಟಮ್‌ನಲ್ಲಿ Azure Developer CLI ಅನ್ನು ಯಶಸ್ವಿಯಾಗಿ ಸ್ಥಾಪಿಸುವುದು
- ಹಲವು ವಿಧಾನಗಳನ್ನು ಬಳಸಿ Azure ಜೊತೆಗಿನ ದೃಢೀಕರಣವನ್ನು ಸಂರಚಿಸುವುದು
- ಅಗತ್ಯ ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳೊಂದಿಗೆ ನಿಮ್ಮ ಅಭಿವೃದ್ಧಿ ಪರಿಸರವನ್ನು ಸಿದ್ಧಪಡಿಸುವುದು
- ವಿಭಿನ್ನ ಸ್ಥಾಪನಾ ಆಯ್ಕೆಗಳನ್ನು ಮತ್ತು ಪ್ರತಿಯೊಂದನ್ನು ಯಾವಾಗ ಬಳಸಬೇಕೆಂದು ಅರ್ಥಮಾಡಿಕೊಳ್ಳುವುದು
- ಸಾಮಾನ್ಯ ಸ್ಥಾಪನೆ ಮತ್ತು ಸೆಟಪ್ ಸಮಸ್ಯೆಗಳನ್ನು ಪರಿಹರಿಸುವುದು

## ಕಲಿಕೆಯ ಫಲಿತಾಂಶಗಳು

ಈ ಪಾಠವನ್ನು ಪೂರ್ಣಗೊಳಿಸಿದ ನಂತರ, ನಿಮಗೆ ಇವುಗಳನ್ನು ಮಾಡಲು ಸಾಧ್ಯವಾಗುತ್ತದೆ:
- ನಿಮ್ಮ ಪ್ಲಾಟ್‌ಫಾರ್ಮ್‌ಗೆ ಸೂಕ್ತವಾದ ವಿಧಾನವನ್ನು ಬಳಸಿ azd ಅನ್ನು ಸ್ಥಾಪಿಸುವುದು
- azd auth login ಬಳಸಿ Azure ಜೊತೆ ದೃಢೀಕರಿಸುವುದು
- ನಿಮ್ಮ ಸ್ಥಾಪನೆಯನ್ನು ಪರಿಶೀಲಿಸಿ ಮೂಲಭೂತ azd ಆಜ್ಞೆಗಳನ್ನು ಪರೀಕ್ಷಿಸುವುದು
- ಉತ್ತಮ azd ಬಳಕೆಗಾಗಿ ನಿಮ್ಮ ಅಭಿವೃದ್ಧಿ ಪರಿಸರವನ್ನು ಸಂರಚಿಸುವುದು
- ಸಾಮಾನ್ಯ ಸ್ಥಾಪನಾ ಸಮಸ್ಯೆಗಳನ್ನು ಸ್ವತಂತ್ರವಾಗಿ ಪರಿಹರಿಸುವುದು

ನಿಮ್ಮ ಆಪರೇಟಿಂಗ್ ಸಿಸ್ಟಮ್ ಅಥವಾ ಅಭಿವೃದ್ಧಿ ಪರಿಸರ ಯಾವುದಾದರೂ ಆಗಿರಲಿ, ನಿಮ್ಮ ಸಿಸ್ಟಮ್‌ನಲ್ಲಿ Azure Developer CLI ಅನ್ನು ಸ್ಥಾಪಿಸಿ ಸಂರಚಿಸಲು ಈ ಮಾರ್ಗದರ್ಶಿ ನಿಮಗೆ ನೆರವಾಗುತ್ತದೆ.

## ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು

azd ಅನ್ನು ಸ್ಥಾಪಿಸುವ ಮೊದಲು, ಇವುಗಳು ಸಿದ್ಧವಿದೆಯೇ ಎಂದು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ:
- **Azure ಚಂದಾದಾರಿಕೆ** - [ಉಚಿತ ಖಾತೆಯನ್ನು ರಚಿಸಿ](https://azure.microsoft.com/free/)
- **Azure CLI** (ಐಚ್ಛಿಕ) ಸ್ಪಷ್ಟವಾಗಿ ಚಲಾಯಿಸುವ ಉದಾಹರಣೆಗಳಿಗಾಗಿ `az`; azd ಸ್ವತಂತ್ರವಾಗಿ ದೃಢೀಕರಿಸುತ್ತದೆ
- **Git** ಟೆಂಪ್ಲೇಟ್‌ಗಳನ್ನು ಕ್ಲೋನ್ ಮಾಡಲು ಮತ್ತು ಆವೃತ್ತಿ ನಿಯಂತ್ರಣಕ್ಕಾಗಿ
- **Docker** (ಐಚ್ಛಿಕ) ಕಂಟೇನರ್‌ಗೊಳಿಸಿದ ಅಪ್ಲಿಕೇಶನ್‌ಗಳಿಗಾಗಿ

**ಅಧ್ಯಾಯ 2ರ Foundry GA ಮಾರ್ಗ:** AZD ಬಳಸಿ **1.37.0 ಅಥವಾ ನಂತರದ ಆವೃತ್ತಿಯನ್ನು**, ಬಂಡಲ್ ಅನ್ನು ಸ್ಥಾಪಿಸಿ `azd ext install microsoft.foundry`, ಮತ್ತು Python **3.13+** ಮತ್ತು ಪ್ರಸ್ತುತ **uv** ಅನ್ನು ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್ ಮಾದರಿಗಾಗಿ ಬಳಸಿ. ಇದರ ಕೋಡ್ ನಿಯೋಜನಾ ಮೋಡ್ ರಿಮೋಟ್‌ನಲ್ಲಿ ಬಿಲ್ಡ್ ಮಾಡುವುದರಿಂದ, ಸ್ಥಳೀಯ Docker ಬಿಲ್ಡ್ ಅಗತ್ಯವಿಲ್ಲ. ಆದರೂ Foundry ಅನುಮತಿಗಳು, ಪ್ರಾದೇಶಿಕ ಮಾದರಿಗಳ ಲಭ್ಯತೆ ಮತ್ತು ಕೋಟಾ ಅಗತ್ಯವಿದೆ; [ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್ ಸೆಟಪ್](../chapter-02-ai-development/microsoft-foundry-integration.md#1-prepare-and-initialize).

## ಸ್ಥಾಪನಾ ವಿಧಾನಗಳು

### Windows

#### ಆಯ್ಕೆ 1: Windows Package Manager (ಶಿಫಾರಸು ಮಾಡಲಾಗಿದೆ)
```cmd
winget install microsoft.azd
```

#### ಆಯ್ಕೆ 2: PowerShell ಸ್ಥಾಪನಾ ಸ್ಕ್ರಿಪ್ಟ್
```powershell
# Useful when winget is unavailable
powershell -ex AllSigned -c "Invoke-RestMethod 'https://aka.ms/install-azd.ps1' | Invoke-Expression"
```

#### ಆಯ್ಕೆ 3: Chocolatey
```cmd
choco install azd
```

#### ಆಯ್ಕೆ 4: ಕೈಯಾರೆ ಸ್ಥಾಪನೆ
1. ಇತ್ತೀಚಿನ ಬಿಡುಗಡೆಯನ್ನು ಡೌನ್‌ಲೋಡ್ ಮಾಡಿ: [GitHub](https://github.com/Azure/azure-dev/releases)
2. ಇದಕ್ಕೆ ಹೊರತೆಗೆಯಿರಿ `C:\Program Files\azd\`
3. PATH ಪರಿಸರ ಚರಕ್ಕೆ ಸೇರಿಸಿ

### macOS

#### ಆಯ್ಕೆ 1: Homebrew (ಶಿಫಾರಸು ಮಾಡಲಾಗಿದೆ)
```bash
brew tap azure/azd
brew install azd
```

#### ಆಯ್ಕೆ 2: ಸ್ಥಾಪನಾ ಸ್ಕ್ರಿಪ್ಟ್
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

#### ಆಯ್ಕೆ 3: ಕೈಯಾರೆ ಸ್ಥಾಪನೆ
ನಿಮ್ಮ macOS ಆರ್ಕಿಟೆಕ್ಚರ್‌ಗೆ ಹೊಂದುವ ಆರ್ಕೈವ್ ಅನ್ನು ಡೌನ್‌ಲೋಡ್ ಮಾಡಿ: [ಬಿಡುಗಡೆಯ ಸ್ವತ್ತುಗಳು](https://github.com/Azure/azure-dev/releases), ಅದನ್ನು ಹೊರತೆಗೆದು `azd` ಬೈನರಿಯನ್ನು ನಿಮ್ಮ `PATH`.

### Linux

#### ಆಯ್ಕೆ 1: ಸ್ಥಾಪನಾ ಸ್ಕ್ರಿಪ್ಟ್ (ಶಿಫಾರಸು ಮಾಡಲಾಗಿದೆ)
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

#### ಆಯ್ಕೆ 2: ಪ್ಯಾಕೇಜ್ ಮ್ಯಾನೇಜರ್‌ಗಳು

**ಬಿಡುಗಡೆಯ ಸ್ವತ್ತುಗಳಿಂದ ಕೈಯಾರೆ ಸ್ಥಾಪನೆ:**
```bash
# Download the latest archive for your Linux architecture from:
# https://github.com/Azure/azure-dev/releases
# Then extract it and add the azd binary to your PATH.
```

### GitHub Codespaces

ಕೆಲವು Codespaces ಮತ್ತು dev container ಪರಿಸರಗಳಲ್ಲಿ ಈಗಾಗಲೇ `azd`ಇರುತ್ತದೆ; ಆದರೆ ಹಾಗೆಂದು ಊಹಿಸುವ ಬದಲು ಅದನ್ನು ಪರಿಶೀಲಿಸಬೇಕು:

```bash
azd version
```

ಇಲ್ಲದಿದ್ದರೆ `azd` ಪರಿಸರಕ್ಕೆ ಸೂಕ್ತವಾದ ಸಾಮಾನ್ಯ ಸ್ಕ್ರಿಪ್ಟ್ ಬಳಸಿ ಅದನ್ನು ಸ್ಥಾಪಿಸಿ.

### Docker

```bash
# Run azd in a container
docker run --rm -it -v "$(pwd):/workspace" -w /workspace mcr.microsoft.com/azure-dev-cli-tools:latest

# Create an alias for easier use
alias azd='docker run --rm -it -v "$(pwd):/workspace" -w /workspace mcr.microsoft.com/azure-dev-cli-tools:latest azd'
```

ಈ ತಾತ್ಕಾಲಿಕ ಕಂಟೇನರ್ ರನ್‌ಗಳ ನಡುವೆ ಲಾಗಿನ್ ಸ್ಥಿತಿಯನ್ನು ಉಳಿಸುವುದಿಲ್ಲ. ಪುನರಾವರ್ತಿತ ನಿಯೋಜನೆಗಳಿಗಾಗಿ [dev container ಸೆಟಪ್](dev-containers.md)ಬಳಸಿ; ಕಂಟೇನರ್ ಬಿಲ್ಡ್‌ಗಳಿಗೂ ಕಂಟೇನರ್‌ನ ಒಳಗಿನಿಂದ ಲಭ್ಯವಿರುವ Docker ಡೀಮನ್ ಅಗತ್ಯವಿದೆ.

## ✅ ಸ್ಥಾಪನೆಯನ್ನು ಪರಿಶೀಲಿಸಿ

ಸ್ಥಾಪನೆಯ ನಂತರ, azd ಸರಿಯಾಗಿ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತಿದೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸಿ:

```bash
# Check version
azd version

# View help
azd --help

# List available templates
azd template list
```

ನಿರೀಕ್ಷಿತ ಔಟ್‌ಪುಟ್:
```
azd version 1.x.x (commit xxxxxx)
```

**ಸೂಚನೆ**: ನಿಜವಾದ ಆವೃತ್ತಿ ಸಂಖ್ಯೆ ಬದಲಾಗಬಹುದು. ಇತ್ತೀಚಿನ ಆವೃತ್ತಿಗಾಗಿ [Azure Developer CLI ಬಿಡುಗಡೆಗಳು](https://github.com/Azure/azure-dev/releases) ಅನ್ನು ಪರಿಶೀಲಿಸಿ.

**✅ ಸ್ಥಾಪನೆ ಯಶಸ್ವಿಯಾಗಿದೆ ಎಂಬ ಪರಿಶೀಲನಾ ಪಟ್ಟಿ:**
- [ ] `azd version` ದೋಷಗಳಿಲ್ಲದೆ ಆವೃತ್ತಿ ಸಂಖ್ಯೆಯನ್ನು ತೋರಿಸುತ್ತದೆ
- [ ] `azd --help` ಆಜ್ಞೆಗಳ ದಸ್ತಾವೇಜನ್ನು ತೋರಿಸುತ್ತದೆ
- [ ] `azd template list` ಲಭ್ಯವಿರುವ ಟೆಂಪ್ಲೇಟ್‌ಗಳನ್ನು ತೋರಿಸುತ್ತದೆ
- [ ] ನೀವು ಪರೀಕ್ಷಾ ಡೈರೆಕ್ಟರಿಯನ್ನು ರಚಿಸಿ ಇದನ್ನು ಚಲಾಯಿಸಬಹುದು: `azd init` ಯಶಸ್ವಿಯಾಗಿ

**ಎಲ್ಲಾ ಪರಿಶೀಲನೆಗಳು ಯಶಸ್ವಿಯಾದರೆ, ನೀವು ಮುಂದುವರಿಯಲು ಸಿದ್ಧರಾಗಿದ್ದೀರಿ: [ನಿಮ್ಮ ಮೊದಲ ಪ್ರಾಜೆಕ್ಟ್](first-project.md)!**

## ದೃಢೀಕರಣ ಸೆಟಪ್

### ಆರಂಭಿಕರಿಗೆ ಶಿಫಾರಸು ಮಾಡಲಾದ ಸೆಟಪ್

AZD-ಆದ್ಯತೆಯ ಕೆಲಸದ ಹರಿವುಗಳಿಗಾಗಿ, ಇದರೊಂದಿಗೆ ಸೈನ್ ಇನ್ ಮಾಡಿ `azd auth login`.

```bash
# Required for AZD commands such as azd up
azd auth login

# Verify AZD authentication status
azd auth login --check-status
```

ಕೋರ್ಸ್‌ನಲ್ಲಿ Azure CLI ಆಜ್ಞೆಗಳನ್ನು ನೀವೇ ಚಲಾಯಿಸಲು ಯೋಜಿಸಿದ್ದರೆ ಮಾತ್ರ Azure CLI ಸೈನ್-ಇನ್ ಬಳಸಿ `az` ಆಜ್ಞೆಗಳನ್ನು ನೀವೇ ಚಲಾಯಿಸಿ.

### Azure CLI ದೃಢೀಕರಣ (ಐಚ್ಛಿಕ)
```bash
# Install Azure CLI if not already installed
# Windows: winget install Microsoft.AzureCLI
# macOS: brew install azure-cli
# Linux: see the Azure CLI install docs for your distribution

# Login to Azure
az login

# Verify authentication
az account show
```

### ನೀವು ಯಾವ ಸೈನ್-ಇನ್ ವಿಧಾನವನ್ನು ಬಳಸಬೇಕು?

- ಬಳಸಿ `azd auth login` ನೀವು ಆರಂಭಿಕರಿಗಾಗಿ ಇರುವ AZD ಮಾರ್ಗವನ್ನು ಅನುಸರಿಸುತ್ತಿದ್ದರೆ ಮತ್ತು ಮುಖ್ಯವಾಗಿ `azd` ಆಜ್ಞೆಗಳನ್ನು ಚಲಾಯಿಸುತ್ತಿದ್ದರೆ.
- ಇದನ್ನೂ ಬಳಸಿ `az login` ಅಥವಾ ಸಂಪನ್ಮೂಲಗಳನ್ನು ನೇರವಾಗಿ ಪರಿಶೀಲಿಸುವಂತಹ Azure CLI ಆಜ್ಞೆಗಳನ್ನು ಚಲಾಯಿಸಲು ಬಯಸಿದಾಗ `az account show` ಆಜ್ಞೆಗಳನ್ನು ಬಳಸಿ.
- ಒಂದು ಅಭ್ಯಾಸದಲ್ಲಿ ಎರಡೂ `azd` ಮತ್ತು `az` ಆಜ್ಞೆಗಳಿದ್ದರೆ, ಆರಂಭದಲ್ಲೇ ಎರಡೂ ಸೈನ್-ಇನ್ ಆಜ್ಞೆಗಳನ್ನು ಒಮ್ಮೆ ಚಲಾಯಿಸಿ.

### ಸಾಧನ ಕೋಡ್ ದೃಢೀಕರಣ
ನೀವು ಹೆಡ್‌ಲೆಸ್ ಸಿಸ್ಟಮ್‌ನಲ್ಲಿ ಇದ್ದರೆ ಅಥವಾ ಬ್ರೌಸರ್ ಸಮಸ್ಯೆಗಳನ್ನು ಎದುರಿಸುತ್ತಿದ್ದರೆ:
```bash
azd auth login --use-device-code
```

### ಸೇವಾ ಪ್ರಿನ್ಸಿಪಲ್ (CI/CD)
ಸ್ವಯಂಚಾಲಿತ ಪರಿಸರಗಳಿಗಾಗಿ:
```bash
azd auth login \
  --client-id "<client-id>" \
  --client-secret "<client-secret>" \
  --tenant-id "<tenant-id>"
```

### ನಿಮ್ಮ ಸಂಪೂರ್ಣ ಸೆಟಪ್ ಅನ್ನು ಪರಿಶೀಲಿಸಿ

ಅಧ್ಯಾಯ 1 ಪ್ರಾರಂಭಿಸುವ ಮೊದಲು ತ್ವರಿತ ಸಿದ್ಧತಾ ಪರಿಶೀಲನೆ ಬೇಕಿದ್ದರೆ:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

## ಸಂರಚನೆ

### ಜಾಗತಿಕ ಸಂರಚನೆ
```bash
# Set default subscription
azd config set defaults.subscription "<subscription-id>"

# Set default location
azd config set defaults.location eastus2

# View all configuration
azd config show
```

### ಪರಿಸರ ಚರಗಳು
ನಿಮ್ಮ ಶೆಲ್ ಪ್ರೊಫೈಲ್‌ಗೆ ಸೇರಿಸಿ (`.bashrc`, `.zshrc`, `.profile`):
```bash
# Azure configuration
export AZURE_SUBSCRIPTION_ID="your-subscription-id"
export AZURE_LOCATION="eastus2"

# Enable diagnostics per command rather than relying on undocumented variables
azd version --debug
```

## IDE ಏಕೀಕರಣ

### Visual Studio Code
Azure Developer CLI ವಿಸ್ತರಣೆಯನ್ನು ಸ್ಥಾಪಿಸಿ:
1. VS Code ತೆರೆಯಿರಿ
2. ವಿಸ್ತರಣೆಗಳಿಗೆ ಹೋಗಿ (Ctrl+Shift+X)
3. "Azure Developer CLI" ಎಂದು ಹುಡುಕಿ
4. ವಿಸ್ತರಣೆಯನ್ನು ಸ್ಥಾಪಿಸಿ

ವೈಶಿಷ್ಟ್ಯಗಳು:
- azure.yaml ಗಾಗಿ IntelliSense
- ಏಕೀಕೃತ ಟರ್ಮಿನಲ್ ಆಜ್ಞೆಗಳು
- ಟೆಂಪ್ಲೇಟ್‌ಗಳನ್ನು ವೀಕ್ಷಿಸುವುದು
- ನಿಯೋಜನೆ ಮೇಲ್ವಿಚಾರಣೆ

### GitHub Codespaces
ಇದನ್ನು ರಚಿಸಿ `.devcontainer/devcontainer.json`:
```json
{
  "name": "Azure Developer CLI",
  "image": "mcr.microsoft.com/devcontainers/base:ubuntu",
  "features": {
    "ghcr.io/azure/azure-dev/azd:latest": {}
  },
  "postCreateCommand": "azd version"
}
```

### IntelliJ/JetBrains
1. Azure ಪ್ಲಗಿನ್ ಅನ್ನು ಸ್ಥಾಪಿಸಿ
2. Azure ರುಜುವಾತುಗಳನ್ನು ಸಂರಚಿಸಿ
3. azd ಆಜ್ಞೆಗಳಿಗಾಗಿ ಏಕೀಕೃತ ಟರ್ಮಿನಲ್ ಬಳಸಿ

## 🐛 ಸ್ಥಾಪನಾ ಸಮಸ್ಯೆ ಪರಿಹಾರ

### ಸಾಮಾನ್ಯ ಸಮಸ್ಯೆಗಳು

#### ಅನುಮತಿ ನಿರಾಕರಿಸಲಾಗಿದೆ (Windows)
```powershell
# Run PowerShell as Administrator
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

#### PATH ಸಮಸ್ಯೆಗಳು
azd ಅನ್ನು ನಿಮ್ಮ PATH ಗೆ ಕೈಯಾರೆ ಸೇರಿಸಿ:

**Windows:**
```cmd
setx PATH "%PATH%;C:\Program Files\azd\"
```

**macOS/Linux:**
```bash
echo 'export PATH=$PATH:/usr/local/bin' >> ~/.bashrc
source ~/.bashrc
```

#### ನೆಟ್‌ವರ್ಕ್/ಪ್ರಾಕ್ಸಿ ಸಮಸ್ಯೆಗಳು
```bash
# Configure standard proxy environment variables for the current Bash session
export HTTP_PROXY="http://proxy:8080"
export HTTPS_PROXY="http://proxy:8080"
# Use your organization's trusted CA configuration; do not disable TLS validation.
```

#### ಆವೃತ್ತಿ ಸಂಘರ್ಷಗಳು
```bash
# Remove old installations
# Windows: winget uninstall microsoft.azd
# macOS: brew uninstall azd
# Linux: remove the previous azd binary or symlink before reinstalling

# Clean configuration
rm -rf ~/.azd
```

### ಹೆಚ್ಚಿನ ಸಹಾಯ ಪಡೆಯುವುದು
```bash
# Enable debug logging
azd show --debug

# View current configuration
azd config show

# View current deployment status
azd show
```

## azd ಅನ್ನು ನವೀಕರಿಸುವುದು

### ನವೀಕರಣ ಪರಿಶೀಲನೆ
ಹೊಸ ಬಿಡುಗಡೆ ಲಭ್ಯವಿದ್ದಾಗ azd ನಿಮಗೆ ಎಚ್ಚರಿಕೆ ನೀಡುತ್ತದೆ; ನಿಮ್ಮ ಪ್ರಸ್ತುತ ಬಿಲ್ಡ್ ಅನ್ನು ಹೀಗೆ ಖಚಿತಪಡಿಸಬಹುದು:
```bash
azd version
```

### ಕೈಯಾರೆ ನವೀಕರಣಗಳು

**Windows (winget):**
```cmd
winget upgrade microsoft.azd
```

**macOS (Homebrew):**
```bash
brew upgrade azd
```

**Linux:**
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

## 💡 ಪದೇಪದೇ ಕೇಳಲಾಗುವ ಪ್ರಶ್ನೆಗಳು

<details>
<summary><strong>azd ಮತ್ತು az CLI ನಡುವಿನ ವ್ಯತ್ಯಾಸವೇನು?</strong></summary>

**Azure CLI (az)**: ವೈಯಕ್ತಿಕ Azure ಸಂಪನ್ಮೂಲಗಳನ್ನು ನಿರ್ವಹಿಸುವ ಕೆಳಮಟ್ಟದ ಸಾಧನ
- `az webapp create`, `az storage account create`
- ಒಂದು ಸಮಯದಲ್ಲಿ ಒಂದು ಸಂಪನ್ಮೂಲ
- ಮೂಲಸೌಕರ್ಯ ನಿರ್ವಹಣೆಗೆ ಆದ್ಯತೆ

**Azure Developer CLI (azd)**: ಸಂಪೂರ್ಣ ಅಪ್ಲಿಕೇಶನ್ ನಿಯೋಜನೆಗಳಿಗಾಗಿ ಉನ್ನತಮಟ್ಟದ ಸಾಧನ
- `azd up` ಎಲ್ಲಾ ಸಂಪನ್ಮೂಲಗಳೊಂದಿಗೆ ಸಂಪೂರ್ಣ ಅಪ್ಲಿಕೇಶನ್ ಅನ್ನು ನಿಯೋಜಿಸುತ್ತದೆ
- ಟೆಂಪ್ಲೇಟ್ ಆಧಾರಿತ ಕೆಲಸದ ಹರಿವುಗಳು
- ಡೆವಲಪರ್‌ಗಳ ಉತ್ಪಾದಕತೆಗೆ ಆದ್ಯತೆ

**ಇವೆರಡೂ ಸ್ವತಂತ್ರವಾಗಿವೆ**: azd ಪೂರ್ವನಿಯೋಜಿತವಾಗಿ ತನ್ನದೇ ಆದ ದೃಢೀಕರಣವನ್ನು ಬಳಸುತ್ತದೆ. ಇವುಗಳಿಗಾಗಿ ಮಾತ್ರ Azure CLI ಅನ್ನು ಸ್ಥಾಪಿಸಿ ಸೈನ್ ಇನ್ ಮಾಡಿ `az` ಆಜ್ಞೆಗಳು, ಅಥವಾ ಸ್ಪಷ್ಟವಾಗಿ ಆಯ್ಕೆಮಾಡಿ `azd config set auth.useAzCliAuth true`.
</details>

<details>
<summary><strong>ಈಗಾಗಲೇ ಇರುವ Azure ಸಂಪನ್ಮೂಲಗಳೊಂದಿಗೆ azd ಬಳಸಬಹುದೇ?</strong></summary>

ಹೌದು! ನೀವು ಹೀಗೆ ಮಾಡಬಹುದು:
1. ಈಗಾಗಲೇ ಇರುವ ಸಂಪನ್ಮೂಲಗಳನ್ನು azd ಪರಿಸರಗಳಿಗೆ ಆಮದು ಮಾಡಿಕೊಳ್ಳಿ
2. ನಿಮ್ಮ Bicep ಟೆಂಪ್ಲೇಟ್‌ಗಳಲ್ಲಿ ಈಗಿರುವ ಸಂಪನ್ಮೂಲಗಳನ್ನು ಉಲ್ಲೇಖಿಸಿ
3. ಈಗಿರುವ ಮೂಲಸೌಕರ್ಯದ ಜೊತೆಗೆ ಹೊಸ ನಿಯೋಜನೆಗಳಿಗೂ azd ಬಳಸಿ

ವಿವರಗಳಿಗಾಗಿ [ಸಂರಚನಾ ಮಾರ್ಗದರ್ಶಿ](../chapter-03-configuration/configuration.md) ನೋಡಿ.
</details>

<details>
<summary><strong>Azure Government ಅಥವಾ Azure China ಜೊತೆಗೆ azd ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆಯೇ?</strong></summary>

ಹೌದು, ಕ್ಲೌಡ್ ಅನ್ನು ಸಂರಚಿಸಿ:
```bash
# Azure Government (azd)
azd config set cloud.name AzureUSGovernment
azd auth login

# Azure China (alternative)
azd config set cloud.name AzureChinaCloud
azd auth login
```

ನೀವು Azure CLI ಕೂಡ ಬಳಸುತ್ತಿದ್ದರೆ, ಅದನ್ನು ಪ್ರತ್ಯೇಕವಾಗಿ `az cloud set --name ...` ಸಂರಚಿಸಿ. ಟೆಂಪ್ಲೇಟ್ ಸೇವೆಗಳು ಮತ್ತು ಮಾದರಿಗಳ ಲಭ್ಯತೆ ಕ್ಲೌಡ್‌ಗೆ ಅನುಗುಣವಾಗಿ ಬದಲಾಗುತ್ತದೆ.
</details>

<details>
<summary><strong>CI/CD ಪೈಪ್‌ಲೈನ್‌ಗಳಲ್ಲಿ azd ಬಳಸಬಹುದೇ?</strong></summary>

ಖಂಡಿತವಾಗಿ! azd ಅನ್ನು ಸ್ವಯಂಚಾಲನೆಗಾಗಿ ವಿನ್ಯಾಸಗೊಳಿಸಲಾಗಿದೆ:
- GitHub Actions ಏಕೀಕರಣ
- Azure DevOps ಬೆಂಬಲ
- ಸೇವಾ ಪ್ರಿನ್ಸಿಪಲ್ ದೃಢೀಕರಣ
- ಸಂವಾದವಿಲ್ಲದ ಮೋಡ್

CI [ನಿಯೋಜನೆ ಮಾರ್ಗದರ್ಶಿ](../chapter-04-infrastructure/deployment-guide.md) CD ಮಾದರಿಗಳಿಗಾಗಿ/ನೋಡಿ.
</details>

<details>
<summary><strong>azd ಬಳಸಲು ಎಷ್ಟು ವೆಚ್ಚವಾಗುತ್ತದೆ?</strong></summary>

azd ಸ್ವತಃ **ಸಂಪೂರ್ಣವಾಗಿ ಉಚಿತ** ಮತ್ತು ಮುಕ್ತಮೂಲವಾಗಿದೆ. ನೀವು ಪಾವತಿಸುವುದು ಇವುಗಳಿಗೆ ಮಾತ್ರ:
- ನೀವು ನಿಯೋಜಿಸುವ Azure ಸಂಪನ್ಮೂಲಗಳು
- Azure ಬಳಕೆಯ ವೆಚ್ಚಗಳು (ಕಂಪ್ಯೂಟ್, ಸಂಗ್ರಹಣೆ ಇತ್ಯಾದಿ)

ಬಳಸಿ `azd provision --preview` ಪ್ರಸ್ತಾವಿತ ಸಂಪನ್ಮೂಲಗಳನ್ನು ಪರಿಶೀಲಿಸಿ, ನಂತರ ಇವುಗಳ ವೆಚ್ಚವನ್ನು ಅಂದಾಜು ಮಾಡಿ [Azure ಬೆಲೆ ಕ್ಯಾಲ್ಕುಲೇಟರ್](https://azure.microsoft.com/pricing/calculator/)ನಲ್ಲಿ. ಪೂರ್ವವೀಕ್ಷಣೆ ಬೆಲೆಗಳನ್ನು ಲೆಕ್ಕಿಸುವುದಿಲ್ಲ.
</details>

## ಮುಂದಿನ ಹಂತಗಳು

1. **ದೃಢೀಕರಣವನ್ನು ಪೂರ್ಣಗೊಳಿಸಿ**: ನಿಮ್ಮ Azure ಚಂದಾದಾರಿಕೆಯನ್ನು ಪ್ರವೇಶಿಸಬಹುದೆಂದು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ
2. **ನಿಮ್ಮ ಮೊದಲ ನಿಯೋಜನೆಯನ್ನು ಪ್ರಯತ್ನಿಸಿ**: ಇದನ್ನು ಅನುಸರಿಸಿ [ಮೊದಲ ಪ್ರಾಜೆಕ್ಟ್ ಮಾರ್ಗದರ್ಶಿ](first-project.md)
3. **ಟೆಂಪ್ಲೇಟ್‌ಗಳನ್ನು ಅನ್ವೇಷಿಸಿ**: ಇದನ್ನು ಬಳಸಿ ಲಭ್ಯವಿರುವ ಟೆಂಪ್ಲೇಟ್‌ಗಳನ್ನು ವೀಕ್ಷಿಸಿ `azd template list`
4. **ನಿಮ್ಮ IDE ಅನ್ನು ಸಂರಚಿಸಿ**: ನಿಮ್ಮ ಅಭಿವೃದ್ಧಿ ಪರಿಸರವನ್ನು ಸಿದ್ಧಪಡಿಸಿ

## ಬೆಂಬಲ

ನಿಮಗೆ ಸಮಸ್ಯೆಗಳು ಎದುರಾದರೆ:
- [ಅಧಿಕೃತ ದಸ್ತಾವೇಜು](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [ಸಮಸ್ಯೆಗಳನ್ನು ವರದಿ ಮಾಡಿ](https://github.com/Azure/azure-dev/issues)
- [ಸಮುದಾಯ ಚರ್ಚೆಗಳು](https://github.com/Azure/azure-dev/discussions)
- [Azure ಬೆಂಬಲ](https://azure.microsoft.com/support/)
- [**Azure ಏಜೆಂಟ್ ಕೌಶಲ್ಯಗಳು**](https://skills.sh/microsoft/github-copilot-for-azure) - ನಿಮ್ಮ ಎಡಿಟರ್‌ನಲ್ಲೇ ನೇರವಾಗಿ Azure ಆಜ್ಞೆಗಳ ಮಾರ್ಗದರ್ಶನ ಪಡೆಯಿರಿ `npx skills add microsoft/github-copilot-for-azure`

---

**ಅಧ್ಯಾಯ ನ್ಯಾವಿಗೇಶನ್:**
- **📚 ಕೋರ್ಸ್ ಮುಖಪುಟ**: [ಆರಂಭಿಕರಿಗಾಗಿ AZD](../../README.md)
- **📖 ಪ್ರಸ್ತುತ ಅಧ್ಯಾಯ**: ಅಧ್ಯಾಯ 1 - ಮೂಲಭೂತಗಳು ಮತ್ತು ತ್ವರಿತ ಆರಂಭ
- **⬅️ ಹಿಂದಿನದು**: [AZD ಮೂಲಭೂತಗಳು](azd-basics.md) 
- **➡️ ಮುಂದಿನದು**: [ನಿಮ್ಮ ಮೊದಲ ಪ್ರಾಜೆಕ್ಟ್](first-project.md)
- **🚀 ಮುಂದಿನ ಅಧ್ಯಾಯ**: [ಅಧ್ಯಾಯ 2: AI-ಆದ್ಯತೆಯ ಅಭಿವೃದ್ಧಿ](../chapter-02-ai-development/microsoft-foundry-integration.md)

**✅ ಸ್ಥಾಪನೆ ಪೂರ್ಣಗೊಂಡಿದೆ!** ಮುಂದುವರಿಯಿರಿ: [ನಿಮ್ಮ ಮೊದಲ ಪ್ರಾಜೆಕ್ಟ್](first-project.md) azd ಬಳಸಿ ನಿರ್ಮಾಣ ಪ್ರಾರಂಭಿಸಲು.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->