# நிறுவல் மற்றும் அமைப்பு வழிகாட்டி

**அத்தியாய வழிசெலுத்தல்:**
- **📚 பாடநெறி முகப்பு**: [தொடக்கநிலையாளர்களுக்கான AZD](../../README.md)
- **📖 தற்போதைய அத்தியாயம்**: அத்தியாயம் 1 - அடித்தளம் மற்றும் விரைவு தொடக்கம்
- **⬅️ முந்தையது**: [AZD அடிப்படைகள்](azd-basics.md)
- **➡️ அடுத்து**: [உங்கள் முதல் திட்டம்](first-project.md)
- **🚀 அடுத்த அத்தியாயம்**: [அத்தியாயம் 2: AI-முதன்மை மேம்பாடு](../chapter-02-ai-development/microsoft-foundry-integration.md)

## அறிமுகம்

Azure Developer CLI-ஐ நிறுவி உள்ளமைப்பது குறித்து இந்த விரிவான வழிகாட்டி உங்களுக்கு விளக்கும் (azd) உங்கள் கணினியில். வெவ்வேறு இயக்க முறைமைகளுக்கான பல நிறுவல் முறைகள், அங்கீகார அமைப்பு, Azure பயன்பாட்டு வெளியீடுகளுக்காக உங்கள் மேம்பாட்டுச் சூழலைத் தயார் செய்யும் தொடக்க உள்ளமைவு ஆகியவற்றைக் கற்றுக்கொள்வீர்கள்.

## கற்றல் இலக்குகள்

இந்தப் பாடத்தின் முடிவில், நீங்கள்:
- உங்கள் இயக்க முறைமையில் Azure Developer CLI-ஐ வெற்றிகரமாக நிறுவுவீர்கள்
- பல முறைகளைப் பயன்படுத்தி Azure உடனான அங்கீகாரத்தை உள்ளமைப்பீர்கள்
- தேவையான முன்தேவைகளுடன் உங்கள் மேம்பாட்டுச் சூழலை அமைப்பீர்கள்
- வெவ்வேறு நிறுவல் விருப்பங்களையும் ஒவ்வொன்றையும் எப்போது பயன்படுத்துவது என்பதையும் புரிந்துகொள்வீர்கள்
- பொதுவான நிறுவல் மற்றும் அமைப்புச் சிக்கல்களைத் தீர்ப்பீர்கள்

## கற்றல் விளைவுகள்

இந்தப் பாடத்தை முடித்த பிறகு, உங்களால் முடிவது:
- உங்கள் தளத்திற்குப் பொருத்தமான முறையைப் பயன்படுத்தி azd-ஐ நிறுவுதல்
- azd auth login பயன்படுத்தி Azure-இல் அங்கீகரித்தல்
- உங்கள் நிறுவலைச் சரிபார்த்து, அடிப்படை azd கட்டளைகளைச் சோதித்தல்
- சிறந்த azd பயன்பாட்டிற்காக உங்கள் மேம்பாட்டுச் சூழலை உள்ளமைத்தல்
- பொதுவான நிறுவல் சிக்கல்களைத் தனியாகத் தீர்த்தல்

உங்கள் இயக்க முறைமை அல்லது மேம்பாட்டுச் சூழல் எதுவாக இருந்தாலும், உங்கள் கணினியில் Azure Developer CLI-ஐ நிறுவவும் உள்ளமைக்கவும் இந்த வழிகாட்டி உதவும்.

## முன்தேவைகள்

azd-ஐ நிறுவுவதற்கு முன், உங்களிடம் பின்வருவன இருப்பதை உறுதிசெய்யவும்:
- **Azure சந்தா** - [இலவசக் கணக்கை உருவாக்கவும்](https://azure.microsoft.com/free/)
- **Azure CLI** (விருப்பத்தேர்வு) - வெளிப்படையாக இயக்கும் எடுத்துக்காட்டுகளுக்கு `az`; azd தனித்துவமாக அங்கீகரிக்கிறது
- **Git** - வார்ப்புருக்களை நகலெடுக்கவும் பதிப்புக் கட்டுப்பாட்டிற்கும்
- **Docker** (விருப்பத்தேர்வு) - கொள்கலனாக்கப்பட்ட பயன்பாடுகளுக்கு

**அத்தியாயம் 2 Foundry GA பாதை:** AZD **1.37.0 அல்லது அதற்குப் பிந்தைய பதிப்பைப்**, பயன்படுத்தி தொகுப்பை நிறுவவும் `azd ext install microsoft.foundry`, மேலும் Python **3.13+** மற்றும் தற்போதைய **uv** ஐ ஹோஸ்ட் செய்யப்பட்ட agent எடுத்துக்காட்டுக்குப் பயன்படுத்தவும். இதன் குறியீடு-வெளியீட்டு முறை தொலைவிலேயே உருவாக்குவதால், உள்ளூரில் Docker உருவாக்கம் தேவையில்லை. Foundry அனுமதிகள், பிராந்திய மாதிரி கிடைப்புத்தன்மை மற்றும் ஒதுக்கீடு ஆகியவை இன்னும் தேவை; பார்க்கவும் [ஹோஸ்ட் செய்யப்பட்ட agent அமைப்பு](../chapter-02-ai-development/microsoft-foundry-integration.md#1-prepare-and-initialize).

## நிறுவல் முறைகள்

### Windows

#### விருப்பம் 1: Windows Package Manager (பரிந்துரைக்கப்படுகிறது)
```cmd
winget install microsoft.azd
```

#### விருப்பம் 2: PowerShell நிறுவல் ஸ்கிரிப்ட்
```powershell
# Useful when winget is unavailable
powershell -ex AllSigned -c "Invoke-RestMethod 'https://aka.ms/install-azd.ps1' | Invoke-Expression"
```

#### விருப்பம் 3: Chocolatey
```cmd
choco install azd
```

#### விருப்பம் 4: கைமுறை நிறுவல்
1. சமீபத்திய வெளியீட்டை இதிலிருந்து பதிவிறக்கவும் [GitHub](https://github.com/Azure/azure-dev/releases)
2. இதில் பிரித்தெடுக்கவும் `C:\Program Files\azd\`
3. PATH சூழல் மாறியில் சேர்க்கவும்

### macOS

#### விருப்பம் 1: Homebrew (பரிந்துரைக்கப்படுகிறது)
```bash
brew tap azure/azd
brew install azd
```

#### விருப்பம் 2: நிறுவல் ஸ்கிரிப்ட்
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

#### விருப்பம் 3: கைமுறை நிறுவல்
உங்கள் macOS கட்டமைப்புக்கான காப்பகத்தை இதிலிருந்து பதிவிறக்கவும் [வெளியீட்டுச் சொத்துகள்](https://github.com/Azure/azure-dev/releases), அதைப் பிரித்தெடுத்து, சேர்க்கவும் `azd` இருமக் கோப்பை உங்கள் `PATH`.

### Linux

#### விருப்பம் 1: நிறுவல் ஸ்கிரிப்ட் (பரிந்துரைக்கப்படுகிறது)
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

#### விருப்பம் 2: தொகுப்பு மேலாளர்கள்

**வெளியீட்டுச் சொத்துகளிலிருந்து கைமுறை நிறுவல்:**
```bash
# Download the latest archive for your Linux architecture from:
# https://github.com/Azure/azure-dev/releases
# Then extract it and add the azd binary to your PATH.
```

### GitHub Codespaces

சில Codespaces மற்றும் dev container சூழல்களில் ஏற்கெனவே `azd`இருக்கும்; இருப்பினும், அதை உறுதிசெய்யவும், ஊகிக்க வேண்டாம்:

```bash
azd version
```

என்றால் `azd` கிடைக்கவில்லை எனில், அந்தச் சூழலுக்கான நிலையான ஸ்கிரிப்டைப் பயன்படுத்தி நிறுவவும்.

### Docker

```bash
# Run azd in a container
docker run --rm -it -v "$(pwd):/workspace" -w /workspace mcr.microsoft.com/azure-dev-cli-tools:latest

# Create an alias for easier use
alias azd='docker run --rm -it -v "$(pwd):/workspace" -w /workspace mcr.microsoft.com/azure-dev-cli-tools:latest azd'
```

இந்தத் தற்காலிகக் கொள்கலன் இயக்கங்களுக்கு இடையில் உள்நுழைவு நிலையைப் பாதுகாக்காது. மீண்டும் மீண்டும் வெளியீடு செய்வதற்கு, இதைப் பயன்படுத்தவும் [dev container அமைப்பு](dev-containers.md); கொள்கலன் உருவாக்கங்களுக்கு, கொள்கலனுக்குள் அணுகக்கூடிய Docker daemon-மும் தேவை.

## ✅ நிறுவலைச் சரிபார்க்கவும்

நிறுவிய பிறகு, azd சரியாகச் செயல்படுகிறதா என்பதைச் சரிபார்க்கவும்:

```bash
# Check version
azd version

# View help
azd --help

# List available templates
azd template list
```

எதிர்பார்க்கப்படும் வெளியீடு:
```
azd version 1.x.x (commit xxxxxx)
```

**குறிப்பு**: உண்மையான பதிப்பு எண் மாறுபடலாம். சமீபத்திய பதிப்புக்கு இதைப் பார்க்கவும் [Azure Developer CLI வெளியீடுகள்](https://github.com/Azure/azure-dev/releases) .

**✅ நிறுவல் வெற்றிச் சரிபார்ப்புப் பட்டியல்:**
- [ ] `azd version` பிழையின்றி பதிப்பு எண்ணைக் காட்டுகிறது
- [ ] `azd --help` கட்டளை ஆவணங்களைக் காட்டுகிறது
- [ ] `azd template list` கிடைக்கும் வார்ப்புருக்களைக் காட்டுகிறது
- [ ] நீங்கள் ஒரு சோதனை கோப்பகத்தை உருவாக்கி, இதை இயக்கலாம் `azd init` வெற்றிகரமாக

**அனைத்துச் சரிபார்ப்புகளும் வெற்றியடைந்தால், இதற்குச் செல்ல நீங்கள் தயாராக உள்ளீர்கள் [உங்கள் முதல் திட்டம்](first-project.md)!**

## அங்கீகார அமைப்பு

### தொடக்கநிலையாளர்களுக்குப் பரிந்துரைக்கப்படும் அமைப்பு

AZD-முதன்மை பணிப்பாய்வுகளுக்கு, இதைப் பயன்படுத்தி உள்நுழையவும் `azd auth login`.

```bash
# Required for AZD commands such as azd up
azd auth login

# Verify AZD authentication status
azd auth login --check-status
```

பாடநெறியின் போது Azure CLI கட்டளைகளை நீங்களே இயக்கத் திட்டமிட்டால் மட்டுமே Azure CLI உள்நுழைவைப் பயன்படுத்தவும். `az` கட்டளைகளை நீங்களே இயக்குங்கள்.

### Azure CLI அங்கீகாரம் (விருப்பத்தேர்வு)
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

### எந்த உள்நுழைவு முறையைப் பயன்படுத்த வேண்டும்?

- பயன்படுத்தவும் `azd auth login` நீங்கள் தொடக்கநிலையாளர்களுக்கான AZD பாதையைப் பின்பற்றி, பெரும்பாலும் `azd` கட்டளைகளை இயக்குகிறீர்கள் என்றால்.
- இதையும் பயன்படுத்தவும் `az login` போன்ற Azure CLI கட்டளைகளை இயக்க விரும்பினால் `az account show` அல்லது வளங்களை நேரடியாக ஆய்வு செய்ய விரும்பினால்.
- ஒரு பயிற்சியில் இரண்டும் அடங்கியிருந்தால் `azd` மற்றும் `az` கட்டளைகள், தொடக்கத்தில் இரண்டு உள்நுழைவுக் கட்டளைகளையும் ஒருமுறை இயக்கவும்.

### சாதனக் குறியீட்டு அங்கீகாரம்
உங்கள் கணினியில் திரையற்ற அணுகல் இருந்தால் அல்லது உலாவிச் சிக்கல்கள் ஏற்பட்டால்:
```bash
azd auth login --use-device-code
```

### சேவை முதன்மை (CI/CD)
தானியக்கச் சூழல்களுக்கு:
```bash
azd auth login \
  --client-id "<client-id>" \
  --client-secret "<client-secret>" \
  --tenant-id "<tenant-id>"
```

### உங்கள் முழு அமைப்பையும் சரிபார்க்கவும்

அத்தியாயம் 1-ஐத் தொடங்குவதற்கு முன் விரைவான தயார் நிலைச் சரிபார்ப்பு வேண்டுமெனில்:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

## உள்ளமைவு

### உலகளாவிய உள்ளமைவு
```bash
# Set default subscription
azd config set defaults.subscription "<subscription-id>"

# Set default location
azd config set defaults.location eastus2

# View all configuration
azd config show
```

### சூழல் மாறிகள்
உங்கள் shell சுயவிவரத்தில் சேர்க்கவும் (`.bashrc`, `.zshrc`, `.profile`):
```bash
# Azure configuration
export AZURE_SUBSCRIPTION_ID="your-subscription-id"
export AZURE_LOCATION="eastus2"

# Enable diagnostics per command rather than relying on undocumented variables
azd version --debug
```

## IDE ஒருங்கிணைப்பு

### Visual Studio Code
Azure Developer CLI நீட்டிப்பை நிறுவவும்:
1. VS Code-ஐத் திறக்கவும்
2. நீட்டிப்புகளுக்குச் செல்லவும் (Ctrl+Shift+X)
3. "Azure Developer CLI" என்று தேடவும்
4. நீட்டிப்பை நிறுவவும்

அம்சங்கள்:
- azure.yaml-க்கான IntelliSense
- ஒருங்கிணைந்த முனையக் கட்டளைகள்
- வார்ப்புரு உலாவல்
- வெளியீட்டைக் கண்காணித்தல்

### GitHub Codespaces
ஒன்றை உருவாக்கவும் `.devcontainer/devcontainer.json`:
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
1. Azure செருகுநிரலை நிறுவவும்
2. Azure நற்சான்றிதழ்களை உள்ளமைக்கவும்
3. azd கட்டளைகளுக்கு ஒருங்கிணைந்த முனையத்தைப் பயன்படுத்தவும்

## 🐛 நிறுவல் சிக்கல் தீர்த்தல்

### பொதுவான சிக்கல்கள்

#### அனுமதி மறுக்கப்பட்டது (Windows)
```powershell
# Run PowerShell as Administrator
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

#### PATH சிக்கல்கள்
azd-ஐ உங்கள் PATH-இல் கைமுறையாகச் சேர்க்கவும்:

**Windows:**
```cmd
setx PATH "%PATH%;C:\Program Files\azd\"
```

**macOS/Linux:**
```bash
echo 'export PATH=$PATH:/usr/local/bin' >> ~/.bashrc
source ~/.bashrc
```

#### நெட்வொர்க்/ப்ராக்ஸி சிக்கல்கள்
```bash
# Configure standard proxy environment variables for the current Bash session
export HTTP_PROXY="http://proxy:8080"
export HTTPS_PROXY="http://proxy:8080"
# Use your organization's trusted CA configuration; do not disable TLS validation.
```

#### பதிப்பு முரண்பாடுகள்
```bash
# Remove old installations
# Windows: winget uninstall microsoft.azd
# macOS: brew uninstall azd
# Linux: remove the previous azd binary or symlink before reinstalling

# Clean configuration
rm -rf ~/.azd
```

### மேலும் உதவி பெறுதல்
```bash
# Enable debug logging
azd show --debug

# View current configuration
azd config show

# View current deployment status
azd show
```

## azd-ஐப் புதுப்பித்தல்

### புதுப்பிப்பைச் சரிபார்த்தல்
புதிய வெளியீடு கிடைக்கும்போது azd எச்சரிக்கும்; உங்கள் தற்போதைய உருவாக்கத்தை இதன் மூலம் உறுதிசெய்யலாம்:
```bash
azd version
```

### கைமுறை புதுப்பிப்புகள்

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

## 💡 அடிக்கடி கேட்கப்படும் கேள்விகள்

<details>
<summary><strong>azd-க்கும் az CLI-க்கும் என்ன வேறுபாடு?</strong></summary>

**Azure CLI (az)**: தனிப்பட்ட Azure வளங்களை நிர்வகிப்பதற்கான கீழ்நிலை கருவி
- `az webapp create`, `az storage account create`
- ஒரு நேரத்தில் ஒரு வளம்
- உள்கட்டமைப்பு நிர்வாகத்தில் கவனம்

**Azure Developer CLI (azd)**: முழுமையான பயன்பாட்டு வெளியீடுகளுக்கான உயர்நிலை கருவி
- `azd up` அனைத்து வளங்களுடனும் முழுப் பயன்பாட்டையும் வெளியிடுகிறது
- வார்ப்புரு அடிப்படையிலான பணிப்பாய்வுகள்
- மேம்பாட்டாளர் உற்பத்தித்திறனில் கவனம்

**இவை தனித்தனியாகச் செயல்படுகின்றன**: இயல்பாக azd அதன் சொந்த அங்கீகாரத்தைப் பயன்படுத்துகிறது. இதற்காக மட்டுமே Azure CLI-ஐ நிறுவி உள்நுழையவும் `az` கட்டளைகள், அல்லது இதை வெளிப்படையாகத் தேர்ந்தெடுக்கவும் `azd config set auth.useAzCliAuth true`.
</details>

<details>
<summary><strong>ஏற்கெனவே உள்ள Azure வளங்களுடன் azd-ஐப் பயன்படுத்த முடியுமா?</strong></summary>

ஆம்! உங்களால் முடிவது:
1. ஏற்கெனவே உள்ள வளங்களை azd சூழல்களில் இறக்குமதி செய்தல்
2. உங்கள் Bicep வார்ப்புருக்களில் ஏற்கெனவே உள்ள வளங்களைக் குறிப்பிடுதல்
3. ஏற்கெனவே உள்ள உள்கட்டமைப்புடன் சேர்த்து, புதிய வெளியீடுகளுக்கு azd-ஐப் பயன்படுத்துதல்

விவரங்களுக்கு, இதைப் பார்க்கவும் [உள்ளமைவு வழிகாட்டி](../chapter-03-configuration/configuration.md) .
</details>

<details>
<summary><strong>Azure Government அல்லது Azure China-இல் azd செயல்படுமா?</strong></summary>

ஆம், மேகச் சூழலை உள்ளமைக்கவும்:
```bash
# Azure Government (azd)
azd config set cloud.name AzureUSGovernment
azd auth login

# Azure China (alternative)
azd config set cloud.name AzureChinaCloud
azd auth login
```

Azure CLI-யையும் பயன்படுத்தினால், இதை உள்ளமைக்கவும் `az cloud set --name ...` தனியாக. வார்ப்புருச் சேவைகளும் மாதிரிக் கிடைப்புத்தன்மையும் மேகச் சூழலுக்கு ஏற்ப மாறுபடும்.
</details>

<details>
<summary><strong>CI-இல் azd-ஐப் பயன்படுத்த முடியுமா/CD பைப்லைன்கள்?</strong></summary>

நிச்சயமாக! தானியக்கத்திற்காக azd வடிவமைக்கப்பட்டுள்ளது:
- GitHub Actions ஒருங்கிணைப்பு
- Azure DevOps ஆதரவு
- சேவை முதன்மை அங்கீகாரம்
- ஊடாடாத பயன்முறை

பார்க்கவும் [வெளியீட்டு வழிகாட்டி](../chapter-04-infrastructure/deployment-guide.md) CI/CD வடிவங்களுக்கு.
</details>

<details>
<summary><strong>azd-ஐப் பயன்படுத்துவதற்கான செலவு என்ன?</strong></summary>

azd தானாகவே **முற்றிலும் இலவசமானது** மேலும் திறந்த மூலமானது. நீங்கள் பணம் செலுத்துவது இவற்றுக்காக மட்டுமே:
- நீங்கள் வெளியிடும் Azure வளங்கள்
- Azure பயன்பாட்டுச் செலவுகள் (கணிப்பொறி, சேமிப்பகம் போன்றவை.)

பயன்படுத்தவும் `azd provision --preview` முன்மொழியப்பட்ட வளங்களை ஆய்வு செய்ய; பின்னர் அவற்றின் செலவைக் கணக்கிட இதைப் பயன்படுத்தவும் [Azure விலை கணிப்பான்](https://azure.microsoft.com/pricing/calculator/). முன்னோட்டம் விலைகளைக் கணக்கிடாது.
</details>

## அடுத்த படிகள்

1. **அங்கீகாரத்தை நிறைவு செய்யவும்**: உங்கள் Azure சந்தாவை அணுக முடிவதை உறுதிசெய்யவும்
2. **உங்கள் முதல் வெளியீட்டை முயற்சிக்கவும்**: இதைப் பின்பற்றவும் [முதல் திட்ட வழிகாட்டி](first-project.md)
3. **வார்ப்புருக்களை ஆராயவும்**: இதன் மூலம் கிடைக்கும் வார்ப்புருக்களை உலாவவும் `azd template list`
4. **உங்கள் IDE-ஐ உள்ளமைக்கவும்**: உங்கள் மேம்பாட்டுச் சூழலை அமைக்கவும்

## ஆதரவு

சிக்கல்களை எதிர்கொண்டால்:
- [அதிகாரப்பூர்வ ஆவணங்கள்](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [சிக்கல்களைப் புகாரளிக்கவும்](https://github.com/Azure/azure-dev/issues)
- [சமூக விவாதங்கள்](https://github.com/Azure/azure-dev/discussions)
- [Azure ஆதரவு](https://azure.microsoft.com/support/)
- [**Azure Agent Skills**](https://skills.sh/microsoft/github-copilot-for-azure) - உங்கள் திருத்தியில் நேரடியாக Azure கட்டளை வழிகாட்டுதலைப் பெறுங்கள்; இதைப் பயன்படுத்தி `npx skills add microsoft/github-copilot-for-azure`

---

**அத்தியாய வழிசெலுத்தல்:**
- **📚 பாடநெறி முகப்பு**: [தொடக்கநிலையாளர்களுக்கான AZD](../../README.md)
- **📖 தற்போதைய அத்தியாயம்**: அத்தியாயம் 1 - அடித்தளம் மற்றும் விரைவு தொடக்கம்
- **⬅️ முந்தையது**: [AZD அடிப்படைகள்](azd-basics.md) 
- **➡️ அடுத்து**: [உங்கள் முதல் திட்டம்](first-project.md)
- **🚀 அடுத்த அத்தியாயம்**: [அத்தியாயம் 2: AI-முதன்மை மேம்பாடு](../chapter-02-ai-development/microsoft-foundry-integration.md)

**✅ நிறுவல் நிறைவடைந்தது!** தொடரவும் [உங்கள் முதல் திட்டம்](first-project.md) azd மூலம் உருவாக்கத் தொடங்க

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->