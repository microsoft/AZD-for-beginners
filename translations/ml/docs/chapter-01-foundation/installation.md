# ഇൻസ്റ്റാളേഷനും സജ്ജീകരണത്തിനുമുള്ള ഗൈഡ്

**അധ്യായ നാവിഗേഷൻ:**
- **📚 കോഴ്‌സ് ഹോം**: [തുടക്കക്കാർക്കായുള്ള AZD](../../README.md)
- **📖 നിലവിലെ അധ്യായം**: അധ്യായം 1 - അടിസ്ഥാനവും ദ്രുതാരംഭവും
- **⬅️ മുമ്പത്തെ**: [AZD അടിസ്ഥാനങ്ങൾ](azd-basics.md)
- **➡️ അടുത്തത്**: [നിങ്ങളുടെ ആദ്യ പ്രോജക്റ്റ്](first-project.md)
- **🚀 അടുത്ത അധ്യായം**: [അധ്യായം 2: AI-ആദ്യ വികസനം](../chapter-02-ai-development/microsoft-foundry-integration.md)

## ആമുഖം

Azure Developer CLI ഇൻസ്റ്റാൾ ചെയ്യാനും കോൺഫിഗർ ചെയ്യാനും ഈ സമഗ്ര ഗൈഡ് നിങ്ങളെ സഹായിക്കും (azd) നിങ്ങളുടെ സിസ്റ്റത്തിൽ. വിവിധ ഓപ്പറേറ്റിങ് സിസ്റ്റങ്ങൾക്കായുള്ള ഒന്നിലധികം ഇൻസ്റ്റാളേഷൻ രീതികൾ, പ്രാമാണീകരണ സജ്ജീകരണം, Azure-ലേക്ക് വിന്യസിക്കാൻ നിങ്ങളുടെ വികസന പരിസരം തയ്യാറാക്കുന്നതിനുള്ള പ്രാരംഭ കോൺഫിഗറേഷൻ എന്നിവ നിങ്ങൾ പഠിക്കും.

## പഠന ലക്ഷ്യങ്ങൾ

ഈ പാഠത്തിന്റെ അവസാനത്തോടെ നിങ്ങൾക്ക് ഇവ ചെയ്യാനാകും:
- നിങ്ങളുടെ ഓപ്പറേറ്റിങ് സിസ്റ്റത്തിൽ Azure Developer CLI വിജയകരമായി ഇൻസ്റ്റാൾ ചെയ്യുക
- ഒന്നിലധികം രീതികൾ ഉപയോഗിച്ച് Azure-യുമായുള്ള പ്രാമാണീകരണം കോൺഫിഗർ ചെയ്യുക
- ആവശ്യമായ മുൻവ്യവസ്ഥകൾ ഉപയോഗിച്ച് വികസന പരിസരം സജ്ജീകരിക്കുക
- വ്യത്യസ്ത ഇൻസ്റ്റാളേഷൻ ഓപ്ഷനുകളും ഓരോന്നും എപ്പോൾ ഉപയോഗിക്കണമെന്നും മനസ്സിലാക്കുക
- സാധാരണ ഇൻസ്റ്റാളേഷൻ, സജ്ജീകരണ പ്രശ്നങ്ങൾ പരിഹരിക്കുക

## പഠന ഫലങ്ങൾ

ഈ പാഠം പൂർത്തിയാക്കിയ ശേഷം, നിങ്ങൾക്ക് ഇവ ചെയ്യാനാകും:
- നിങ്ങളുടെ പ്ലാറ്റ്‌ഫോമിന് അനുയോജ്യമായ രീതി ഉപയോഗിച്ച് azd ഇൻസ്റ്റാൾ ചെയ്യുക
- azd auth login ഉപയോഗിച്ച് Azure-യിൽ പ്രാമാണീകരിക്കുക
- ഇൻസ്റ്റാളേഷൻ ശരിയാണെന്ന് പരിശോധിച്ച് അടിസ്ഥാന azd കമാൻഡുകൾ പരീക്ഷിക്കുക
- azd മികച്ച രീതിയിൽ ഉപയോഗിക്കുന്നതിന് വികസന പരിസരം കോൺഫിഗർ ചെയ്യുക
- സാധാരണ ഇൻസ്റ്റാളേഷൻ പ്രശ്നങ്ങൾ സ്വയം പരിഹരിക്കുക

നിങ്ങളുടെ ഓപ്പറേറ്റിങ് സിസ്റ്റമോ വികസന പരിസരമോ ഏതായാലും, Azure Developer CLI നിങ്ങളുടെ സിസ്റ്റത്തിൽ ഇൻസ്റ്റാൾ ചെയ്യാനും കോൺഫിഗർ ചെയ്യാനും ഈ ഗൈഡ് സഹായിക്കും.

## മുൻവ്യവസ്ഥകൾ

azd ഇൻസ്റ്റാൾ ചെയ്യുന്നതിന് മുമ്പ്, ഇവ ഉറപ്പാക്കുക:
- **Azure സബ്‌സ്‌ക്രിപ്ഷൻ** - [സൗജന്യ അക്കൗണ്ട് സൃഷ്ടിക്കുക](https://azure.microsoft.com/free/)
- **Azure CLI** (ഐച്ഛികം) വ്യക്തമായി പ്രവർത്തിപ്പിക്കുന്ന ഉദാഹരണങ്ങൾക്കായി `az`; azd സ്വതന്ത്രമായി പ്രാമാണീകരണം നടത്തുന്നു
- **Git** ടെംപ്ലേറ്റുകൾ ക്ലോൺ ചെയ്യുന്നതിനും പതിപ്പ് നിയന്ത്രണത്തിനും
- **Docker** (ഐച്ഛികം) കണ്ടെയ്‌നർവൽക്കരിച്ച ആപ്ലിക്കേഷനുകൾക്കായി

**അധ്യായം 2-ലെ Foundry GA പാത:** AZD ഉപയോഗിക്കുക **1.37.0 അല്ലെങ്കിൽ അതിനുശേഷമുള്ള പതിപ്പ്**, ബണ്ടിൽ ഇൻസ്റ്റാൾ ചെയ്യാൻ `azd ext install microsoft.foundry`, കൂടാതെ Python ഉപയോഗിക്കുക **3.13+** ഒപ്പം നിലവിലെ **uv** ഹോസ്റ്റുചെയ്ത ഏജന്റ് ഉദാഹരണത്തിനായി. ഇതിന്റെ കോഡ് വിന്യാസ മോഡ് റിമോട്ടായി ബിൽഡ് ചെയ്യുന്നതിനാൽ, പ്രാദേശിക Docker ബിൽഡ് ആവശ്യമില്ല. Foundry അനുമതികൾ, മേഖലയിൽ മോഡലുകളുടെ ലഭ്യത, ക്വാട്ട എന്നിവ ഇപ്പോഴും ആവശ്യമാണ്; കാണുക [ഹോസ്റ്റുചെയ്ത ഏജന്റിന്റെ സജ്ജീകരണം](../chapter-02-ai-development/microsoft-foundry-integration.md#1-prepare-and-initialize).

## ഇൻസ്റ്റാളേഷൻ രീതികൾ

### Windows

#### ഓപ്ഷൻ 1: Windows Package Manager (ശുപാർശ ചെയ്യുന്നത്)
```cmd
winget install microsoft.azd
```

#### ഓപ്ഷൻ 2: PowerShell ഇൻസ്റ്റാൾ സ്ക്രിപ്റ്റ്
```powershell
# Useful when winget is unavailable
powershell -ex AllSigned -c "Invoke-RestMethod 'https://aka.ms/install-azd.ps1' | Invoke-Expression"
```

#### ഓപ്ഷൻ 3: Chocolatey
```cmd
choco install azd
```

#### ഓപ്ഷൻ 4: സ്വമേധയാലുള്ള ഇൻസ്റ്റാളേഷൻ
1. ഏറ്റവും പുതിയ റിലീസ് ഇതിൽ നിന്ന് ഡൗൺലോഡ് ചെയ്യുക [GitHub](https://github.com/Azure/azure-dev/releases)
2. ഇതിലേക്ക് എക്‌സ്‌ട്രാക്റ്റ് ചെയ്യുക `C:\Program Files\azd\`
3. PATH പരിസ്ഥിതി വേരിയബിളിലേക്ക് ചേർക്കുക

### macOS

#### ഓപ്ഷൻ 1: Homebrew (ശുപാർശ ചെയ്യുന്നത്)
```bash
brew tap azure/azd
brew install azd
```

#### ഓപ്ഷൻ 2: ഇൻസ്റ്റാൾ സ്ക്രിപ്റ്റ്
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

#### ഓപ്ഷൻ 3: സ്വമേധയാലുള്ള ഇൻസ്റ്റാളേഷൻ
നിങ്ങളുടെ macOS ആർക്കിടെക്ചറിനായുള്ള ആർക്കൈവ് ഇവിടെ നിന്ന് ഡൗൺലോഡ് ചെയ്യുക [റിലീസ് അസറ്റുകൾ](https://github.com/Azure/azure-dev/releases), അത് എക്‌സ്‌ട്രാക്റ്റ് ചെയ്ത് `azd` ബൈനറി ഇതിലേക്ക് ചേർക്കുക `PATH`.

### Linux

#### ഓപ്ഷൻ 1: ഇൻസ്റ്റാൾ സ്ക്രിപ്റ്റ് (ശുപാർശ ചെയ്യുന്നത്)
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

#### ഓപ്ഷൻ 2: പാക്കേജ് മാനേജറുകൾ

**റിലീസ് അസറ്റുകളിൽ നിന്ന് സ്വമേധയാലുള്ള ഇൻസ്റ്റാളേഷൻ:**
```bash
# Download the latest archive for your Linux architecture from:
# https://github.com/Azure/azure-dev/releases
# Then extract it and add the azd binary to your PATH.
```

### GitHub Codespaces

ചില Codespaces-ലും dev container പരിസരങ്ങളിലും ഇതിനകം `azd`ഉൾപ്പെട്ടിട്ടുണ്ട്; എന്നാൽ അങ്ങനെ തന്നെയെന്ന് കരുതാതെ പരിശോധിക്കുക:

```bash
azd version
```

ഇല്ലെങ്കിൽ `azd` പരിസരത്തിനായുള്ള സാധാരണ സ്ക്രിപ്റ്റ് ഉപയോഗിച്ച് അത് ഇൻസ്റ്റാൾ ചെയ്യുക.

### Docker

```bash
# Run azd in a container
docker run --rm -it -v "$(pwd):/workspace" -w /workspace mcr.microsoft.com/azure-dev-cli-tools:latest

# Create an alias for easier use
alias azd='docker run --rm -it -v "$(pwd):/workspace" -w /workspace mcr.microsoft.com/azure-dev-cli-tools:latest azd'
```

ഈ താൽക്കാലിക കണ്ടെയ്‌നർ റൺകൾക്കിടയിൽ ലോഗിൻ നില നിലനിർത്തുന്നില്ല. ആവർത്തിച്ചുള്ള വിന്യാസങ്ങൾക്കായി, ഇത് ഉപയോഗിക്കുക [dev container സജ്ജീകരണം](dev-containers.md); കണ്ടെയ്‌നർ ബിൽഡുകൾക്ക് കണ്ടെയ്‌നറിനുള്ളിൽ നിന്ന് ആക്‌സസ് ചെയ്യാവുന്ന Docker daemon-ഉം ആവശ്യമാണ്.

## ✅ ഇൻസ്റ്റാളേഷൻ പരിശോധിക്കുക

ഇൻസ്റ്റാൾ ചെയ്ത ശേഷം, azd ശരിയായി പ്രവർത്തിക്കുന്നുണ്ടെന്ന് പരിശോധിക്കുക:

```bash
# Check version
azd version

# View help
azd --help

# List available templates
azd template list
```

പ്രതീക്ഷിക്കുന്ന ഔട്ട്‌പുട്ട്:
```
azd version 1.x.x (commit xxxxxx)
```

**കുറിപ്പ്**: യഥാർത്ഥ പതിപ്പ് നമ്പർ വ്യത്യാസപ്പെട്ടിരിക്കും. ഏറ്റവും പുതിയ പതിപ്പിനായി പരിശോധിക്കുക [Azure Developer CLI റിലീസുകൾ](https://github.com/Azure/azure-dev/releases) .

**✅ ഇൻസ്റ്റാളേഷൻ വിജയിച്ചതിന്റെ ചെക്ക്‌ലിസ്റ്റ്:**
- [ ] `azd version` പിശകുകളില്ലാതെ പതിപ്പ് നമ്പർ കാണിക്കുന്നു
- [ ] `azd --help` കമാൻഡ് ഡോക്യുമെന്റേഷൻ പ്രദർശിപ്പിക്കുന്നു
- [ ] `azd template list` ലഭ്യമായ ടെംപ്ലേറ്റുകൾ കാണിക്കുന്നു
- [ ] നിങ്ങൾക്ക് ഒരു പരീക്ഷണ ഡയറക്ടറി സൃഷ്ടിച്ച് ഇത് പ്രവർത്തിപ്പിക്കാം `azd init` വിജയകരമായി

**എല്ലാ പരിശോധനകളും വിജയിച്ചാൽ, ഇനി മുന്നോട്ട് പോകാൻ നിങ്ങൾ തയ്യാറാണ് [നിങ്ങളുടെ ആദ്യ പ്രോജക്റ്റ്](first-project.md)!**

## പ്രാമാണീകരണ സജ്ജീകരണം

### തുടക്കക്കാർക്കായി ശുപാർശ ചെയ്യുന്ന സജ്ജീകരണം

AZD-ആദ്യ പ്രവൃത്തി രീതികൾക്കായി, ഇതുപയോഗിച്ച് സൈൻ ഇൻ ചെയ്യുക `azd auth login`.

```bash
# Required for AZD commands such as azd up
azd auth login

# Verify AZD authentication status
azd auth login --check-status
```

കോഴ്‌സിനിടെ നിങ്ങൾ സ്വയം പ്രവർത്തിപ്പിക്കാൻ ഉദ്ദേശിക്കുന്ന `az` കമാൻഡുകൾക്കായി മാത്രം Azure CLI സൈൻ-ഇൻ ഉപയോഗിക്കുക.

### Azure CLI പ്രാമാണീകരണം (ഐച്ഛികം)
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

### ഏത് സൈൻ-ഇൻ രീതി ഉപയോഗിക്കണം?

- ഉപയോഗിക്കുക `azd auth login` നിങ്ങൾ തുടക്കക്കാർക്കായുള്ള AZD പാത പിന്തുടരുകയും പ്രധാനമായും `azd` കമാൻഡുകൾ പ്രവർത്തിപ്പിക്കുകയും ചെയ്യുന്നുവെങ്കിൽ.
- ഇതും ഉപയോഗിക്കുക `az login` പോലുള്ള Azure CLI കമാൻഡുകൾ പ്രവർത്തിപ്പിക്കാനോ `az account show` റിസോഴ്‌സുകൾ നേരിട്ട് പരിശോധിക്കാനോ നിങ്ങൾ ആഗ്രഹിക്കുന്നുവെങ്കിൽ.
- ഒരു അഭ്യാസത്തിൽ `azd` ഉം `az` കമാൻഡുകളും ഉൾപ്പെട്ടിട്ടുണ്ടെങ്കിൽ, തുടക്കത്തിൽ രണ്ട് സൈൻ-ഇൻ കമാൻഡുകളും ഒരിക്കൽ പ്രവർത്തിപ്പിക്കുക.

### ഉപകരണ കോഡ് പ്രാമാണീകരണം
നിങ്ങൾ ഹെഡ്‌ലെസ് സിസ്റ്റത്തിലാണെങ്കിൽ അല്ലെങ്കിൽ ബ്രൗസറിൽ പ്രശ്നങ്ങളുണ്ടെങ്കിൽ:
```bash
azd auth login --use-device-code
```

### സർവീസ് പ്രിൻസിപ്പൽ (CI/CD)
ഓട്ടോമേറ്റഡ് പരിസരങ്ങൾക്കായി:
```bash
azd auth login \
  --client-id "<client-id>" \
  --client-secret "<client-secret>" \
  --tenant-id "<tenant-id>"
```

### മുഴുവൻ സജ്ജീകരണവും സാധൂകരിക്കുക

അധ്യായം 1 ആരംഭിക്കുന്നതിന് മുമ്പ് സജ്ജമാണോയെന്ന് പെട്ടെന്ന് പരിശോധിക്കണമെങ്കിൽ:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

## കോൺഫിഗറേഷൻ

### ആഗോള കോൺഫിഗറേഷൻ
```bash
# Set default subscription
azd config set defaults.subscription "<subscription-id>"

# Set default location
azd config set defaults.location eastus2

# View all configuration
azd config show
```

### പരിസ്ഥിതി വേരിയബിളുകൾ
നിങ്ങളുടെ ഷെൽ പ്രൊഫൈലിലേക്ക് ചേർക്കുക (`.bashrc`, `.zshrc`, `.profile`):
```bash
# Azure configuration
export AZURE_SUBSCRIPTION_ID="your-subscription-id"
export AZURE_LOCATION="eastus2"

# Enable diagnostics per command rather than relying on undocumented variables
azd version --debug
```

## IDE സംയോജനം

### Visual Studio Code
Azure Developer CLI എക്സ്റ്റൻഷൻ ഇൻസ്റ്റാൾ ചെയ്യുക:
1. VS Code തുറക്കുക
2. എക്സ്റ്റൻഷനുകളിലേക്ക് പോകുക (Ctrl+Shift+X)
3. "Azure Developer CLI" എന്ന് തിരയുക
4. എക്സ്റ്റൻഷൻ ഇൻസ്റ്റാൾ ചെയ്യുക

സവിശേഷതകൾ:
- azure.yaml-നുള്ള IntelliSense
- സംയോജിത ടെർമിനൽ കമാൻഡുകൾ
- ടെംപ്ലേറ്റുകൾ ബ്രൗസ് ചെയ്യൽ
- വിന്യാസ നിരീക്ഷണം

### GitHub Codespaces
ഒരു `.devcontainer/devcontainer.json`:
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
1. Azure പ്ലഗിൻ ഇൻസ്റ്റാൾ ചെയ്യുക
2. Azure ക്രെഡൻഷ്യലുകൾ കോൺഫിഗർ ചെയ്യുക
3. azd കമാൻഡുകൾക്കായി സംയോജിത ടെർമിനൽ ഉപയോഗിക്കുക

## 🐛 ഇൻസ്റ്റാളേഷൻ പ്രശ്നപരിഹാരം

### സാധാരണ പ്രശ്നങ്ങൾ

#### അനുമതി നിഷേധിച്ചു (Windows)
```powershell
# Run PowerShell as Administrator
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

#### PATH പ്രശ്നങ്ങൾ
azd നിങ്ങളുടെ PATH-ലേക്ക് സ്വമേധയാ ചേർക്കുക:

**Windows:**
```cmd
setx PATH "%PATH%;C:\Program Files\azd\"
```

**macOS/Linux:**
```bash
echo 'export PATH=$PATH:/usr/local/bin' >> ~/.bashrc
source ~/.bashrc
```

#### നെറ്റ്‌വർക്ക്/പ്രോക്സി പ്രശ്നങ്ങൾ
```bash
# Configure standard proxy environment variables for the current Bash session
export HTTP_PROXY="http://proxy:8080"
export HTTPS_PROXY="http://proxy:8080"
# Use your organization's trusted CA configuration; do not disable TLS validation.
```

#### പതിപ്പ് പൊരുത്തക്കേടുകൾ
```bash
# Remove old installations
# Windows: winget uninstall microsoft.azd
# macOS: brew uninstall azd
# Linux: remove the previous azd binary or symlink before reinstalling

# Clean configuration
rm -rf ~/.azd
```

### കൂടുതൽ സഹായം നേടുക
```bash
# Enable debug logging
azd show --debug

# View current configuration
azd config show

# View current deployment status
azd show
```

## azd അപ്‌ഡേറ്റ് ചെയ്യൽ

### അപ്‌ഡേറ്റുകൾ പരിശോധിക്കുക
പുതിയ റിലീസ് ലഭ്യമാകുമ്പോൾ azd മുന്നറിയിപ്പ് നൽകും; നിങ്ങളുടെ നിലവിലെ ബിൽഡ് ഇതുപയോഗിച്ച് സ്ഥിരീകരിക്കാം:
```bash
azd version
```

### സ്വമേധയാലുള്ള അപ്‌ഡേറ്റുകൾ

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

## 💡 പതിവായി ചോദിക്കുന്ന ചോദ്യങ്ങൾ

<details>
<summary><strong>azd-യും az CLI-യും തമ്മിലുള്ള വ്യത്യാസം എന്താണ്?</strong></summary>

**Azure CLI (az)**: വ്യക്തിഗത Azure റിസോഴ്‌സുകൾ കൈകാര്യം ചെയ്യുന്നതിനുള്ള താഴ്ന്ന-തല ഉപകരണം
- `az webapp create`, `az storage account create`
- ഒരു സമയം ഒരു റിസോഴ്‌സ്
- ഇൻഫ്രാസ്ട്രക്ചർ മാനേജ്മെന്റിൽ ശ്രദ്ധ കേന്ദ്രീകരിക്കുന്നു

**Azure Developer CLI (azd)**: മുഴുവൻ ആപ്ലിക്കേഷനുകളും വിന്യസിക്കുന്നതിനുള്ള ഉയർന്ന-തല ഉപകരണം
- `azd up` എല്ലാ റിസോഴ്‌സുകളോടും കൂടി ആപ്പിന്റെ മുഴുവൻ ഭാഗവും വിന്യസിക്കുന്നു
- ടെംപ്ലേറ്റ് അധിഷ്ഠിത പ്രവൃത്തി രീതികൾ
- വികസകരുടെ ഉൽപ്പാദനക്ഷമതയിൽ ശ്രദ്ധ കേന്ദ്രീകരിക്കുന്നു

**ഇവ സ്വതന്ത്രമായി പ്രവർത്തിക്കുന്നു**: azd സ്ഥിരസ്ഥിതിയായി സ്വന്തം പ്രാമാണീകരണം ഉപയോഗിക്കുന്നു. Azure CLI ഇൻസ്റ്റാൾ ചെയ്ത് സൈൻ ഇൻ ചെയ്യേണ്ടത് `az` കമാൻഡുകൾക്കായി മാത്രമാണ്; അല്ലെങ്കിൽ അത് വ്യക്തമായി തിരഞ്ഞെടുക്കുക `azd config set auth.useAzCliAuth true`.
</details>

<details>
<summary><strong>നിലവിലുള്ള Azure റിസോഴ്‌സുകൾക്കൊപ്പം azd ഉപയോഗിക്കാമോ?</strong></summary>

അതെ! നിങ്ങൾക്ക് ഇവ ചെയ്യാം:
1. നിലവിലുള്ള റിസോഴ്‌സുകൾ azd പരിസരങ്ങളിലേക്ക് ഇറക്കുമതി ചെയ്യുക
2. നിങ്ങളുടെ Bicep ടെംപ്ലേറ്റുകളിൽ നിലവിലുള്ള റിസോഴ്‌സുകൾ പരാമർശിക്കുക
3. നിലവിലുള്ള ഇൻഫ്രാസ്ട്രക്ചറിനൊപ്പം പുതിയ വിന്യാസങ്ങൾക്കായി azd ഉപയോഗിക്കുക

കൂടുതൽ വിവരങ്ങൾക്ക് കാണുക [കോൺഫിഗറേഷൻ ഗൈഡ്](../chapter-03-configuration/configuration.md) .
</details>

<details>
<summary><strong>Azure Government-ലോ Azure China-യിലോ azd പ്രവർത്തിക്കുമോ?</strong></summary>

അതെ, ക്ലൗഡ് കോൺഫിഗർ ചെയ്യുക:
```bash
# Azure Government (azd)
azd config set cloud.name AzureUSGovernment
azd auth login

# Azure China (alternative)
azd config set cloud.name AzureChinaCloud
azd auth login
```

നിങ്ങൾ Azure CLI-യും ഉപയോഗിക്കുന്നുണ്ടെങ്കിൽ, അതും `az cloud set --name ...` പ്രത്യേകമായി കോൺഫിഗർ ചെയ്യുക. ടെംപ്ലേറ്റ് സേവനങ്ങളും മോഡൽ ലഭ്യതയും ക്ലൗഡിനെ ആശ്രയിച്ച് വ്യത്യാസപ്പെടും.
</details>

<details>
<summary><strong>CI/CD പൈപ്പ്‌ലൈനുകളിൽ azd ഉപയോഗിക്കാമോ?</strong></summary>

തീർച്ചയായും! ഓട്ടോമേഷനായി രൂപകൽപ്പന ചെയ്തതാണ് azd:
- GitHub Actions സംയോജനം
- Azure DevOps പിന്തുണ
- സർവീസ് പ്രിൻസിപ്പൽ പ്രാമാണീകരണം
- സംവേദനാത്മകമല്ലാത്ത മോഡ്

കാണുക [വിന്യാസ ഗൈഡ്](../chapter-04-infrastructure/deployment-guide.md) CI/CD പ്രവൃത്തി രീതികൾക്കായി.
</details>

<details>
<summary><strong>azd ഉപയോഗിക്കുന്നതിനുള്ള ചെലവ് എത്രയാണ്?</strong></summary>

azd സ്വയം **പൂർണ്ണമായും സൗജന്യമാണ്** ഓപ്പൺ സോഴ്‌സുമാണ്. നിങ്ങൾ പണം നൽകേണ്ടത് ഇവയ്ക്കു മാത്രമാണ്:
- നിങ്ങൾ വിന്യസിക്കുന്ന Azure റിസോഴ്‌സുകൾ
- Azure ഉപയോഗച്ചെലവുകൾ (കമ്പ്യൂട്ട്, സ്റ്റോറേജ് മുതലായവ)

ഉപയോഗിക്കുക `azd provision --preview` നിർദ്ദേശിച്ചിരിക്കുന്ന റിസോഴ്‌സുകൾ പരിശോധിക്കാൻ; തുടർന്ന് ഇവ ഉപയോഗിച്ച് അവയുടെ ചെലവ് കണക്കാക്കുക [Azure വില കാൽക്കുലേറ്റർ](https://azure.microsoft.com/pricing/calculator/). പ്രിവ്യൂ വില കണക്കാക്കില്ല.
</details>

## അടുത്ത ഘട്ടങ്ങൾ

1. **പ്രാമാണീകരണം പൂർത്തിയാക്കുക**: നിങ്ങളുടെ Azure സബ്‌സ്‌ക്രിപ്ഷൻ ആക്‌സസ് ചെയ്യാൻ കഴിയുന്നുവെന്ന് ഉറപ്പാക്കുക
2. **നിങ്ങളുടെ ആദ്യ വിന്യാസം പരീക്ഷിക്കുക**: പിന്തുടരുക [ആദ്യ പ്രോജക്റ്റ് ഗൈഡ്](first-project.md)
3. **ടെംപ്ലേറ്റുകൾ പരിശോധിക്കുക**: ഇതുപയോഗിച്ച് ലഭ്യമായ ടെംപ്ലേറ്റുകൾ ബ്രൗസ് ചെയ്യുക `azd template list`
4. **നിങ്ങളുടെ IDE കോൺഫിഗർ ചെയ്യുക**: നിങ്ങളുടെ വികസന പരിസരം സജ്ജീകരിക്കുക

## പിന്തുണ

പ്രശ്നങ്ങൾ നേരിടുകയാണെങ്കിൽ:
- [ഔദ്യോഗിക ഡോക്യുമെന്റേഷൻ](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [പ്രശ്നങ്ങൾ റിപ്പോർട്ട് ചെയ്യുക](https://github.com/Azure/azure-dev/issues)
- [കമ്മ്യൂണിറ്റി ചർച്ചകൾ](https://github.com/Azure/azure-dev/discussions)
- [Azure പിന്തുണ](https://azure.microsoft.com/support/)
- [**Azure Agent Skills**](https://skills.sh/microsoft/github-copilot-for-azure) - നിങ്ങളുടെ എഡിറ്ററിൽത്തന്നെ Azure കമാൻഡുകളെക്കുറിച്ചുള്ള മാർഗനിർദേശം നേടുക `npx skills add microsoft/github-copilot-for-azure`

---

**അധ്യായ നാവിഗേഷൻ:**
- **📚 കോഴ്‌സ് ഹോം**: [തുടക്കക്കാർക്കായുള്ള AZD](../../README.md)
- **📖 നിലവിലെ അധ്യായം**: അധ്യായം 1 - അടിസ്ഥാനവും ദ്രുതാരംഭവും
- **⬅️ മുമ്പത്തെ**: [AZD അടിസ്ഥാനങ്ങൾ](azd-basics.md) 
- **➡️ അടുത്തത്**: [നിങ്ങളുടെ ആദ്യ പ്രോജക്റ്റ്](first-project.md)
- **🚀 അടുത്ത അധ്യായം**: [അധ്യായം 2: AI-ആദ്യ വികസനം](../chapter-02-ai-development/microsoft-foundry-integration.md)

**✅ ഇൻസ്റ്റാളേഷൻ പൂർത്തിയായി!** തുടരുക [നിങ്ങളുടെ ആദ്യ പ്രോജക്റ്റ്](first-project.md) azd ഉപയോഗിച്ച് നിർമ്മാണം ആരംഭിക്കാൻ

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->