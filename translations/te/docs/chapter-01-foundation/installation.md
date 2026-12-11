# ఇన్‌స్టాలేషన్ & సెటప్ మార్గదర్శిని

**అధ్యాయాల నావిగేషన్:**
- **📚 కోర్సు హోమ్**: [ప్రారంభకుల కోసం AZD](../../README.md)
- **📖 ప్రస్తుత అధ్యాయం**: అధ్యాయం 1 - పునాదులు & త్వరిత ప్రారంభం
- **⬅️ మునుపటి**: [AZD ప్రాథమికాలు](azd-basics.md)
- **➡️ తదుపరి**: [మీ మొదటి ప్రాజెక్ట్](first-project.md)
- **🚀 తదుపరి అధ్యాయం**: [అధ్యాయం 2: AI-ఆధారిత అభివృద్ధి](../chapter-02-ai-development/microsoft-foundry-integration.md)

## పరిచయం

ఈ సమగ్ర మార్గదర్శిని Azure Developer CLIని ఇన్‌స్టాల్ చేసి కాన్ఫిగర్ చేయడంలో మీకు సహాయపడుతుంది (azd) మీ సిస్టమ్‌లో. వివిధ ఆపరేటింగ్ సిస్టమ్‌ల కోసం అనేక ఇన్‌స్టాలేషన్ పద్ధతులు, ప్రామాణీకరణ సెటప్, అలాగే Azure డిప్లాయ్‌మెంట్‌ల కోసం మీ అభివృద్ధి వాతావరణాన్ని సిద్ధం చేసే ప్రారంభ కాన్ఫిగరేషన్ గురించి మీరు నేర్చుకుంటారు.

## అభ్యసన లక్ష్యాలు

ఈ పాఠం ముగిసే సమయానికి, మీరు:
- మీ ఆపరేటింగ్ సిస్టమ్‌లో Azure Developer CLIని విజయవంతంగా ఇన్‌స్టాల్ చేస్తారు
- అనేక పద్ధతులను ఉపయోగించి Azureతో ప్రామాణీకరణను కాన్ఫిగర్ చేస్తారు
- అవసరమైన ముందస్తు అవసరాలతో మీ అభివృద్ధి వాతావరణాన్ని సెటప్ చేస్తారు
- వివిధ ఇన్‌స్టాలేషన్ ఎంపికలను, వాటిలో దేనిని ఎప్పుడు ఉపయోగించాలో అర్థం చేసుకుంటారు
- సాధారణ ఇన్‌స్టాలేషన్ మరియు సెటప్ సమస్యలను పరిష్కరిస్తారు

## అభ్యసన ఫలితాలు

ఈ పాఠాన్ని పూర్తి చేసిన తర్వాత, మీరు చేయగలిగేవి:
- మీ ప్లాట్‌ఫారమ్‌కు తగిన పద్ధతిలో azdని ఇన్‌స్టాల్ చేయడం
- azd auth login ఉపయోగించి Azureతో ప్రామాణీకరించుకోవడం
- మీ ఇన్‌స్టాలేషన్‌ను ధృవీకరించి, ప్రాథమిక azd ఆదేశాలను పరీక్షించడం
- azdని సమర్థంగా ఉపయోగించేందుకు మీ అభివృద్ధి వాతావరణాన్ని కాన్ఫిగర్ చేయడం
- సాధారణ ఇన్‌స్టాలేషన్ సమస్యలను స్వయంగా పరిష్కరించడం

మీ ఆపరేటింగ్ సిస్టమ్ లేదా అభివృద్ధి వాతావరణం ఏదైనా, మీ సిస్టమ్‌లో Azure Developer CLIని ఇన్‌స్టాల్ చేసి కాన్ఫిగర్ చేయడంలో ఈ మార్గదర్శిని మీకు సహాయపడుతుంది.

## ముందస్తు అవసరాలు

azdని ఇన్‌స్టాల్ చేయడానికి ముందు, ఇవి ఉన్నాయని నిర్ధారించుకోండి:
- **Azure సబ్‌స్క్రిప్షన్** - [ఉచిత ఖాతాను సృష్టించండి](https://azure.microsoft.com/free/)
- **Azure CLI** (ఐచ్ఛికం) - స్పష్టంగా అమలు చేసే ఉదాహరణల కోసం `az`; azd స్వతంత్రంగా ప్రామాణీకరణ చేస్తుంది
- **Git** - టెంప్లేట్‌లను క్లోన్ చేయడానికి, వెర్షన్ నియంత్రణ కోసం
- **Docker** (ఐచ్ఛికం) - కంటైనర్‌లో నడిచే అప్లికేషన్‌ల కోసం

**అధ్యాయం 2 Foundry GA మార్గం:** AZDని ఉపయోగించండి **1.37.0 లేదా తదుపరి వెర్షన్**, బండిల్‌ను ఇన్‌స్టాల్ చేయండి `azd ext install microsoft.foundry`, మరియు Pythonను ఉపయోగించండి **3.13+** మరియు ప్రస్తుత **uv** హోస్ట్ చేసిన ఏజెంట్ నమూనా కోసం. దీని కోడ్-డిప్లాయ్‌మెంట్ మోడ్ రిమోట్‌గా బిల్డ్ చేస్తుంది, కాబట్టి స్థానిక Docker బిల్డ్ అవసరం లేదు. Foundry అనుమతులు, ప్రాంతీయ మోడల్ లభ్యత, కోటా ఇంకా అవసరం; చూడండి [హోస్ట్ చేసిన ఏజెంట్ సెటప్](../chapter-02-ai-development/microsoft-foundry-integration.md#1-prepare-and-initialize).

## ఇన్‌స్టాలేషన్ పద్ధతులు

### Windows

#### ఎంపిక 1: Windows Package Manager (సిఫార్సు చేయబడింది)
```cmd
winget install microsoft.azd
```

#### ఎంపిక 2: PowerShell ఇన్‌స్టాల్ స్క్రిప్ట్
```powershell
# Useful when winget is unavailable
powershell -ex AllSigned -c "Invoke-RestMethod 'https://aka.ms/install-azd.ps1' | Invoke-Expression"
```

#### ఎంపిక 3: Chocolatey
```cmd
choco install azd
```

#### ఎంపిక 4: మాన్యువల్ ఇన్‌స్టాలేషన్
1. తాజా విడుదలను డౌన్‌లోడ్ చేయండి [GitHub నుండి](https://github.com/Azure/azure-dev/releases)
2. దీనికి ఎక్స్‌ట్రాక్ట్ చేయండి `C:\Program Files\azd\`
3. PATH ఎన్విరాన్‌మెంట్ వేరియబుల్‌కు జోడించండి

### macOS

#### ఎంపిక 1: Homebrew (సిఫార్సు చేయబడింది)
```bash
brew tap azure/azd
brew install azd
```

#### ఎంపిక 2: ఇన్‌స్టాల్ స్క్రిప్ట్
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

#### ఎంపిక 3: మాన్యువల్ ఇన్‌స్టాలేషన్
మీ macOS ఆర్కిటెక్చర్‌కు తగిన ఆర్కైవ్‌ను ఇక్కడి నుంచి డౌన్‌లోడ్ చేయండి [విడుదల ఆస్తులు](https://github.com/Azure/azure-dev/releases), దాన్ని ఎక్స్‌ట్రాక్ట్ చేసి, జోడించండి `azd` బైనరీని మీ `PATH`.

### Linux

#### ఎంపిక 1: ఇన్‌స్టాల్ స్క్రిప్ట్ (సిఫార్సు చేయబడింది)
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

#### ఎంపిక 2: ప్యాకేజీ మేనేజర్‌లు

**విడుదల ఆస్తుల నుంచి మాన్యువల్ ఇన్‌స్టాలేషన్:**
```bash
# Download the latest archive for your Linux architecture from:
# https://github.com/Azure/azure-dev/releases
# Then extract it and add the azd binary to your PATH.
```

### GitHub Codespaces

కొన్ని Codespaces మరియు dev container వాతావరణాల్లో ఇప్పటికే `azd`ఉంటుంది; అయితే ఊహించకుండా, అది ఉందో లేదో ధృవీకరించండి:

```bash
azd version
```

అది `azd` లేకపోతే, ఆ వాతావరణానికి ప్రామాణిక స్క్రిప్ట్‌తో ఇన్‌స్టాల్ చేయండి.

### Docker

```bash
# Run azd in a container
docker run --rm -it -v "$(pwd):/workspace" -w /workspace mcr.microsoft.com/azure-dev-cli-tools:latest

# Create an alias for easier use
alias azd='docker run --rm -it -v "$(pwd):/workspace" -w /workspace mcr.microsoft.com/azure-dev-cli-tools:latest azd'
```

ఈ తాత్కాలిక కంటైనర్ రన్‌ల మధ్య లాగిన్ స్థితిని నిల్వ చేయదు. పదేపదే డిప్లాయ్‌మెంట్‌ల కోసం, ఉపయోగించండి [dev container సెటప్](dev-containers.md); కంటైనర్ బిల్డ్‌లకు కంటైనర్ లోపలి నుంచి అందుబాటులో ఉండే Docker డీమన్ కూడా అవసరం.

## ✅ ఇన్‌స్టాలేషన్‌ను ధృవీకరించండి

ఇన్‌స్టాలేషన్ తర్వాత, azd సరిగ్గా పనిచేస్తోందో ధృవీకరించండి:

```bash
# Check version
azd version

# View help
azd --help

# List available templates
azd template list
```

ఆశించిన అవుట్‌పుట్:
```
azd version 1.x.x (commit xxxxxx)
```

**గమనిక**: నిజమైన వెర్షన్ సంఖ్య మారుతూ ఉంటుంది. తాజా వెర్షన్ కోసం చూడండి [Azure Developer CLI విడుదలలు](https://github.com/Azure/azure-dev/releases) .

**✅ ఇన్‌స్టాలేషన్ విజయవంతమైన తనిఖీ జాబితా:**
- [ ] `azd version` లోపాలు లేకుండా వెర్షన్ సంఖ్యను చూపుతుంది
- [ ] `azd --help` ఆదేశాల డాక్యుమెంటేషన్‌ను చూపిస్తుంది
- [ ] `azd template list` అందుబాటులో ఉన్న టెంప్లేట్‌లను చూపిస్తుంది
- [ ] మీరు పరీక్ష డైరెక్టరీని సృష్టించి, ఈ ఆదేశాన్ని అమలు చేయవచ్చు `azd init` విజయవంతంగా

**అన్ని తనిఖీలు విజయవంతమైతే, మీరు ముందుకు సాగడానికి సిద్ధంగా ఉన్నారు [మీ మొదటి ప్రాజెక్ట్](first-project.md)!**

## ప్రామాణీకరణ సెటప్

### ప్రారంభకులకు సిఫార్సు చేయబడిన సెటప్

AZD-కేంద్రిత వర్క్‌ఫ్లోల కోసం, దీనితో సైన్ ఇన్ చేయండి `azd auth login`.

```bash
# Required for AZD commands such as azd up
azd auth login

# Verify AZD authentication status
azd auth login --check-status
```

కోర్సులో Azure CLI ఆదేశాలను మీరే అమలు చేయాలనుకున్నప్పుడు మాత్రమే Azure CLI సైన్-ఇన్‌ను ఉపయోగించండి. `az` ఆదేశాలను

### Azure CLI ప్రామాణీకరణ (ఐచ్ఛికం)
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

### ఏ సైన్-ఇన్ విధానాన్ని ఉపయోగించాలి?

- దీన్ని ఉపయోగించండి `azd auth login` మీరు ప్రారంభకుల AZD మార్గాన్ని అనుసరిస్తూ, ప్రధానంగా `azd` ఆదేశాలను అమలు చేస్తుంటే.
- దీనిని కూడా ఉపయోగించండి `az login` లేదా వంటి Azure CLI ఆదేశాలను అమలు చేయాలనుకున్నప్పుడు `az account show` లేదా వనరులను నేరుగా పరిశీలించాలనుకున్నప్పుడు.
- ఒక వ్యాయామంలో రెండూ ఉంటే `azd` మరియు `az` ఆదేశాలు, ప్రారంభంలోనే రెండు సైన్-ఇన్ ఆదేశాలను ఒక్కసారి అమలు చేయండి.

### పరికర కోడ్ ప్రామాణీకరణ
మీరు హెడ్‌లెస్ సిస్టమ్‌లో ఉంటే లేదా బ్రౌజర్ సమస్యలు ఎదురైతే:
```bash
azd auth login --use-device-code
```

### సర్వీస్ ప్రిన్సిపల్ (CI/CD)
ఆటోమేటెడ్ వాతావరణాల కోసం:
```bash
azd auth login \
  --client-id "<client-id>" \
  --client-secret "<client-secret>" \
  --tenant-id "<tenant-id>"
```

### మీ పూర్తి సెటప్‌ను ధృవీకరించండి

అధ్యాయం 1 ప్రారంభించే ముందు త్వరిత సంసిద్ధత తనిఖీ చేయాలనుకుంటే:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

## కాన్ఫిగరేషన్

### గ్లోబల్ కాన్ఫిగరేషన్
```bash
# Set default subscription
azd config set defaults.subscription "<subscription-id>"

# Set default location
azd config set defaults.location eastus2

# View all configuration
azd config show
```

### ఎన్విరాన్‌మెంట్ వేరియబుల్స్
మీ షెల్ ప్రొఫైల్‌కు జోడించండి (`.bashrc`, `.zshrc`, `.profile`):
```bash
# Azure configuration
export AZURE_SUBSCRIPTION_ID="your-subscription-id"
export AZURE_LOCATION="eastus2"

# Enable diagnostics per command rather than relying on undocumented variables
azd version --debug
```

## IDE ఇంటిగ్రేషన్

### Visual Studio Code
Azure Developer CLI ఎక్స్‌టెన్షన్‌ను ఇన్‌స్టాల్ చేయండి:
1. VS Codeను తెరవండి
2. ఎక్స్‌టెన్షన్‌లకు వెళ్లండి (Ctrl+Shift+X)
3. "Azure Developer CLI" కోసం వెతకండి
4. ఎక్స్‌టెన్షన్‌ను ఇన్‌స్టాల్ చేయండి

ఫీచర్‌లు:
- azure.yaml కోసం IntelliSense
- ఇంటిగ్రేటెడ్ టెర్మినల్ ఆదేశాలు
- టెంప్లేట్‌లను బ్రౌజ్ చేయడం
- డిప్లాయ్‌మెంట్ పర్యవేక్షణ

### GitHub Codespaces
ఒక `.devcontainer/devcontainer.json`:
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
1. Azure ప్లగిన్‌ను ఇన్‌స్టాల్ చేయండి
2. Azure ఆధారాలను కాన్ఫిగర్ చేయండి
3. azd ఆదేశాల కోసం ఇంటిగ్రేటెడ్ టెర్మినల్‌ను ఉపయోగించండి

## 🐛 ఇన్‌స్టాలేషన్ సమస్యల పరిష్కారం

### సాధారణ సమస్యలు

#### అనుమతి నిరాకరించబడింది (Windows)
```powershell
# Run PowerShell as Administrator
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

#### PATH సమస్యలు
azdని మీ PATHకు మాన్యువల్‌గా జోడించండి:

**Windows:**
```cmd
setx PATH "%PATH%;C:\Program Files\azd\"
```

**macOS/Linux:**
```bash
echo 'export PATH=$PATH:/usr/local/bin' >> ~/.bashrc
source ~/.bashrc
```

#### నెట్‌వర్క్/ప్రాక్సీ సమస్యలు
```bash
# Configure standard proxy environment variables for the current Bash session
export HTTP_PROXY="http://proxy:8080"
export HTTPS_PROXY="http://proxy:8080"
# Use your organization's trusted CA configuration; do not disable TLS validation.
```

#### వెర్షన్ వైరుధ్యాలు
```bash
# Remove old installations
# Windows: winget uninstall microsoft.azd
# macOS: brew uninstall azd
# Linux: remove the previous azd binary or symlink before reinstalling

# Clean configuration
rm -rf ~/.azd
```

### మరింత సహాయం పొందండి
```bash
# Enable debug logging
azd show --debug

# View current configuration
azd config show

# View current deployment status
azd show
```

## azdని నవీకరించడం

### నవీకరణ తనిఖీ
కొత్త విడుదల అందుబాటులో ఉన్నప్పుడు azd హెచ్చరిస్తుంది; మీ ప్రస్తుత బిల్డ్‌ను దీనితో నిర్ధారించుకోవచ్చు:
```bash
azd version
```

### మాన్యువల్ నవీకరణలు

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

## 💡 తరచుగా అడిగే ప్రశ్నలు

<details>
<summary><strong>azdకు, az CLIకి మధ్య తేడా ఏమిటి?</strong></summary>

**Azure CLI (az)**: వ్యక్తిగత Azure వనరులను నిర్వహించడానికి తక్కువ-స్థాయి సాధనం
- `az webapp create`, `az storage account create`
- ఒకసారి ఒక వనరు
- మౌలిక సదుపాయాల నిర్వహణపై దృష్టి

**Azure Developer CLI (azd)**: పూర్తి అప్లికేషన్ డిప్లాయ్‌మెంట్‌ల కోసం ఉన్నత-స్థాయి సాధనం
- `azd up` అన్ని వనరులతో సహా మొత్తం అప్లికేషన్‌ను డిప్లాయ్ చేస్తుంది
- టెంప్లేట్-ఆధారిత వర్క్‌ఫ్లోలు
- డెవలపర్ ఉత్పాదకతపై దృష్టి

**అవి స్వతంత్రంగా పనిచేస్తాయి**: azd డిఫాల్ట్‌గా తన స్వంత ప్రామాణీకరణను ఉపయోగిస్తుంది. వీటి కోసం మాత్రమే Azure CLIని ఇన్‌స్టాల్ చేసి సైన్ ఇన్ చేయండి `az` ఆదేశాలు, లేదా స్పష్టంగా ఎంపిక చేసుకోండి `azd config set auth.useAzCliAuth true`.
</details>

<details>
<summary><strong>ఇప్పటికే ఉన్న Azure వనరులతో azdని ఉపయోగించవచ్చా?</strong></summary>

అవును! మీరు చేయగలిగేవి:
1. ఇప్పటికే ఉన్న వనరులను azd వాతావరణాల్లోకి దిగుమతి చేసుకోవడం
2. మీ Bicep టెంప్లేట్‌లలో ఇప్పటికే ఉన్న వనరులను సూచించడం
3. ఇప్పటికే ఉన్న మౌలిక సదుపాయాలతో పాటు కొత్త డిప్లాయ్‌మెంట్‌ల కోసం azdని ఉపయోగించడం

మరిన్ని వివరాలకు చూడండి [కాన్ఫిగరేషన్ మార్గదర్శిని](../chapter-03-configuration/configuration.md) .
</details>

<details>
<summary><strong>Azure Government లేదా Azure Chinaతో azd పనిచేస్తుందా?</strong></summary>

అవును, క్లౌడ్‌ను కాన్ఫిగర్ చేయండి:
```bash
# Azure Government (azd)
azd config set cloud.name AzureUSGovernment
azd auth login

# Azure China (alternative)
azd config set cloud.name AzureChinaCloud
azd auth login
```

మీరు Azure CLIని కూడా ఉపయోగిస్తే, దాన్ని `az cloud set --name ...` ప్రత్యేకంగా కాన్ఫిగర్ చేయండి. టెంప్లేట్ సేవలు మరియు మోడల్ లభ్యత క్లౌడ్‌ను బట్టి మారతాయి.
</details>

<details>
<summary><strong>CI/CD పైప్‌లైన్‌లలో azdని ఉపయోగించవచ్చా?</strong></summary>

ఖచ్చితంగా! ఆటోమేషన్ కోసం azd రూపొందించబడింది:
- GitHub Actions ఇంటిగ్రేషన్
- Azure DevOps మద్దతు
- సర్వీస్ ప్రిన్సిపల్ ప్రామాణీకరణ
- ఇంటరాక్టివ్ కాని మోడ్

చూడండి [డిప్లాయ్‌మెంట్ మార్గదర్శిని](../chapter-04-infrastructure/deployment-guide.md) CI/CD నమూనాల కోసం.
</details>

<details>
<summary><strong>azdని ఉపయోగించడానికి ఎంత ఖర్చవుతుంది?</strong></summary>

azdకు **పూర్తిగా ఉచితం** మరియు అది ఓపెన్ సోర్స్. మీరు చెల్లించాల్సింది:
- మీరు డిప్లాయ్ చేసే Azure వనరులకు
- Azure వినియోగ ఖర్చులకు (కంప్యూట్, స్టోరేజ్ మొదలైనవి)

ఉపయోగించండి `azd provision --preview` ప్రతిపాదిత వనరులను పరిశీలించడానికి; ఆపై వాటి ఖర్చులను దీనితో అంచనా వేయండి [Azure ధరల కాలిక్యులేటర్](https://azure.microsoft.com/pricing/calculator/). ప్రివ్యూ ధరలను లెక్కించదు.
</details>

## తదుపరి దశలు

1. **ప్రామాణీకరణను పూర్తి చేయండి**: మీ Azure సబ్‌స్క్రిప్షన్‌ను యాక్సెస్ చేయగలరని నిర్ధారించుకోండి
2. **మీ మొదటి డిప్లాయ్‌మెంట్‌ను ప్రయత్నించండి**: అనుసరించండి [మొదటి ప్రాజెక్ట్ మార్గదర్శిని](first-project.md)
3. **టెంప్లేట్‌లను అన్వేషించండి**: దీనితో అందుబాటులో ఉన్న టెంప్లేట్‌లను బ్రౌజ్ చేయండి `azd template list`
4. **మీ IDEని కాన్ఫిగర్ చేయండి**: మీ అభివృద్ధి వాతావరణాన్ని సెటప్ చేయండి

## మద్దతు

మీకు సమస్యలు ఎదురైతే:
- [అధికారిక డాక్యుమెంటేషన్](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [సమస్యలను నివేదించండి](https://github.com/Azure/azure-dev/issues)
- [కమ్యూనిటీ చర్చలు](https://github.com/Azure/azure-dev/discussions)
- [Azure మద్దతు](https://azure.microsoft.com/support/)
- [**Azure Agent Skills**](https://skills.sh/microsoft/github-copilot-for-azure) - మీ ఎడిటర్‌లోనే నేరుగా Azure ఆదేశాలపై మార్గదర్శకత్వం పొందండి `npx skills add microsoft/github-copilot-for-azure`

---

**అధ్యాయాల నావిగేషన్:**
- **📚 కోర్సు హోమ్**: [ప్రారంభకుల కోసం AZD](../../README.md)
- **📖 ప్రస్తుత అధ్యాయం**: అధ్యాయం 1 - పునాదులు & త్వరిత ప్రారంభం
- **⬅️ మునుపటి**: [AZD ప్రాథమికాలు](azd-basics.md) 
- **➡️ తదుపరి**: [మీ మొదటి ప్రాజెక్ట్](first-project.md)
- **🚀 తదుపరి అధ్యాయం**: [అధ్యాయం 2: AI-ఆధారిత అభివృద్ధి](../chapter-02-ai-development/microsoft-foundry-integration.md)

**✅ ఇన్‌స్టాలేషన్ పూర్తయింది!** కొనసాగండి: [మీ మొదటి ప్రాజెక్ట్](first-project.md) azdతో నిర్మాణం ప్రారంభించడానికి.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->