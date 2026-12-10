# स्थापना र सेटअप मार्गदर्शिका

**अध्याय नेभिगेसन:**
- **📚 पाठ्यक्रमको मुख्य पृष्ठ**: [सुरुआतीहरूका लागि AZD](../../README.md)
- **📖 हालको अध्याय**: अध्याय १ - आधारभूत कुरा र द्रुत सुरुवात
- **⬅️ अघिल्लो**: [AZD का आधारभूत कुरा](azd-basics.md)
- **➡️ अर्को**: [तपाईंको पहिलो परियोजना](first-project.md)
- **🚀 अर्को अध्याय**: [अध्याय २: AI-प्रथम विकास](../chapter-02-ai-development/microsoft-foundry-integration.md)

## परिचय

यो विस्तृत मार्गदर्शिकाले तपाईंलाई Azure Developer CLI स्थापना र कन्फिगर गर्न सिकाउनेछ (azd) तपाईंको प्रणालीमा। तपाईंले विभिन्न अपरेटिङ सिस्टमका लागि स्थापना गर्ने धेरै तरिका, प्रमाणीकरण सेटअप, र Azure मा डिप्लोय गर्न आफ्नो विकास वातावरण तयार पार्ने प्रारम्भिक कन्फिगरेसन सिक्नुहुनेछ।

## सिकाइका लक्ष्यहरू

यो पाठको अन्त्यसम्ममा तपाईंले:
- आफ्नो अपरेटिङ सिस्टममा Azure Developer CLI सफलतापूर्वक स्थापना गर्न
- विभिन्न विधि प्रयोग गरेर Azure प्रमाणीकरण कन्फिगर गर्न
- आवश्यक पूर्वापेक्षासहित आफ्नो विकास वातावरण सेटअप गर्न
- स्थापनाका विभिन्न विकल्प र प्रत्येक कहिले प्रयोग गर्ने भन्ने बुझ्न
- स्थापना र सेटअपका सामान्य समस्याहरू समाधान गर्न

## सिकाइका उपलब्धिहरू

यो पाठ पूरा गरेपछि तपाईं सक्षम हुनुहुनेछ:
- आफ्नो प्लेटफर्मका लागि उपयुक्त विधि प्रयोग गरी azd स्थापना गर्न
- azd auth login प्रयोग गरेर Azure मा प्रमाणीकरण गर्न
- आफ्नो स्थापना जाँच्न र आधारभूत azd आदेशहरू परीक्षण गर्न
- उत्तम azd प्रयोगका लागि आफ्नो विकास वातावरण कन्फिगर गर्न
- स्थापना सम्बन्धी सामान्य समस्या आफैँ समाधान गर्न

तपाईंको अपरेटिङ सिस्टम वा विकास वातावरण जेसुकै भए पनि, यो मार्गदर्शिकाले तपाईंलाई आफ्नो प्रणालीमा Azure Developer CLI स्थापना र कन्फिगर गर्न मद्दत गर्नेछ।

## पूर्वापेक्षाहरू

azd स्थापना गर्नुअघि, तपाईंसँग यी कुरा भएको सुनिश्चित गर्नुहोस्:
- **Azure सदस्यता** - [निःशुल्क खाता सिर्जना गर्नुहोस्](https://azure.microsoft.com/free/)
- **Azure CLI** (वैकल्पिक) - स्पष्ट रूपमा चलाइने उदाहरणहरूका लागि `az`; azd ले छुट्टै प्रमाणीकरण गर्छ
- **Git** - टेम्प्लेट क्लोन गर्न र संस्करण नियन्त्रणका लागि
- **Docker** (वैकल्पिक) - कन्टेनरमा राखिएका अनुप्रयोगहरूका लागि

**अध्याय २ को Foundry GA मार्ग:** AZD **1.37.0 वा पछिल्लो संस्करण**, बन्डल स्थापना गर्न `azd ext install microsoft.foundry`प्रयोग गर्नुहोस्, र Python **3.13+** तथा हालको **uv** होस्ट गरिएको एजेन्ट नमुनाका लागि प्रयोग गर्नुहोस्। यसको कोड-डिप्लोयमेन्ट मोडले टाढाबाट बिल्ड गर्ने भएकाले स्थानीय Docker बिल्ड आवश्यक पर्दैन। Foundry अनुमतिहरू, क्षेत्रमा मोडेल उपलब्धता, र कोटा भने आवश्यक छन्; हेर्नुहोस् [होस्ट गरिएको एजेन्ट सेटअप](../chapter-02-ai-development/microsoft-foundry-integration.md#1-prepare-and-initialize).

## स्थापना विधिहरू

### Windows

#### विकल्प १: Windows Package Manager (सिफारिस गरिएको)
```cmd
winget install microsoft.azd
```

#### विकल्प २: PowerShell स्थापना स्क्रिप्ट
```powershell
# Useful when winget is unavailable
powershell -ex AllSigned -c "Invoke-RestMethod 'https://aka.ms/install-azd.ps1' | Invoke-Expression"
```

#### विकल्प ३: Chocolatey
```cmd
choco install azd
```

#### विकल्प ४: म्यानुअल स्थापना
1. नवीनतम रिलिज यहाँबाट डाउनलोड गर्नुहोस् [GitHub](https://github.com/Azure/azure-dev/releases)
2. यहाँ निकाल्नुहोस् `C:\Program Files\azd\`
3. PATH वातावरण चरमा थप्नुहोस्

### macOS

#### विकल्प १: Homebrew (सिफारिस गरिएको)
```bash
brew tap azure/azd
brew install azd
```

#### विकल्प २: स्थापना स्क्रिप्ट
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

#### विकल्प ३: म्यानुअल स्थापना
आफ्नो macOS आर्किटेक्चरका लागि अभिलेख यहाँबाट डाउनलोड गर्नुहोस् [रिलिजका सम्पत्तिहरू](https://github.com/Azure/azure-dev/releases)बाट निकाल्नुहोस्, र `azd` बाइनरीलाई आफ्नो `PATH`.

### Linux

#### विकल्प १: स्थापना स्क्रिप्ट (सिफारिस गरिएको)
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

#### विकल्प २: प्याकेज प्रबन्धकहरू

**रिलिजका सम्पत्तिहरूबाट म्यानुअल स्थापना:**
```bash
# Download the latest archive for your Linux architecture from:
# https://github.com/Azure/azure-dev/releases
# Then extract it and add the azd binary to your PATH.
```

### GitHub Codespaces

केही Codespaces र dev container वातावरणमा पहिले नै `azd`समावेश हुन सक्छ, तर त्यसै छ भनेर मान्नुको सट्टा जाँच गर्नुहोस्:

```bash
azd version
```

यदि `azd` उपलब्ध छैन भने, वातावरणका लागि मानक स्क्रिप्ट प्रयोग गरेर स्थापना गर्नुहोस्।

### Docker

```bash
# Run azd in a container
docker run --rm -it -v "$(pwd):/workspace" -w /workspace mcr.microsoft.com/azure-dev-cli-tools:latest

# Create an alias for easier use
alias azd='docker run --rm -it -v "$(pwd):/workspace" -w /workspace mcr.microsoft.com/azure-dev-cli-tools:latest azd'
```

यो अस्थायी कन्टेनरले पटक-पटक चलाउँदा लगइन अवस्था सुरक्षित राख्दैन। बारम्बार डिप्लोय गर्ने हो भने, [dev container सेटअप](dev-containers.md)प्रयोग गर्नुहोस्; कन्टेनर बिल्ड गर्न कन्टेनरभित्रबाट पहुँच गर्न सकिने Docker डेमन पनि आवश्यक हुन्छ।

## ✅ स्थापना जाँच गर्नुहोस्

स्थापना गरेपछि, azd ठीकसँग काम गरिरहेको छ कि छैन जाँच गर्नुहोस्:

```bash
# Check version
azd version

# View help
azd --help

# List available templates
azd template list
```

अपेक्षित आउटपुट:
```
azd version 1.x.x (commit xxxxxx)
```

**ध्यान दिनुहोस्**: वास्तविक संस्करण नम्बर फरक हुन सक्छ। नवीनतम संस्करणका लागि हेर्नुहोस् [Azure Developer CLI रिलिजहरू](https://github.com/Azure/azure-dev/releases) .

**✅ स्थापना सफलताको जाँचसूची:**
- [ ] `azd version` त्रुटिबिना संस्करण नम्बर देखाउँछ
- [ ] `azd --help` आदेशसम्बन्धी दस्तावेज देखाउँछ
- [ ] `azd template list` उपलब्ध टेम्प्लेटहरू देखाउँछ
- [ ] तपाईं परीक्षण डाइरेक्टरी सिर्जना गरेर यो आदेश चलाउन सक्नुहुन्छ `azd init` सफलतापूर्वक

**सबै जाँच सफल भएमा, अब अघि बढ्न तयार हुनुहुन्छ [तपाईंको पहिलो परियोजना](first-project.md)!**

## प्रमाणीकरण सेटअप

### सुरुआतीहरूका लागि सिफारिस गरिएको सेटअप

AZD-केन्द्रित कार्यप्रवाहका लागि, यसबाट साइन इन गर्नुहोस् `azd auth login`.

```bash
# Required for AZD commands such as azd up
azd auth login

# Verify AZD authentication status
azd auth login --check-status
```

पाठ्यक्रमका क्रममा आफैँ `az` आदेशहरू चलाउने योजना भएमा मात्र Azure CLI साइन-इन प्रयोग गर्नुहोस्।

### Azure CLI प्रमाणीकरण (वैकल्पिक)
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

### कुन साइन-इन प्रवाह प्रयोग गर्ने?

- प्रयोग गर्नुहोस् `azd auth login` यदि तपाईं सुरुआती AZD मार्ग पछ्याउँदै हुनुहुन्छ र मुख्यतः `azd` आदेशहरू चलाउँदै हुनुहुन्छ भने।
- त्यसैगरी `az login` पनि प्रयोग गर्नुहोस्, यदि तपाईं Azure CLI का आदेशहरू जस्तै `az account show` चलाउन वा स्रोतहरू प्रत्यक्ष निरीक्षण गर्न चाहनुहुन्छ भने।
- यदि कुनै अभ्यासमा दुवै `azd` र `az` आदेश समावेश छन् भने, सुरुमा दुवै साइन-इन आदेश एकपटक चलाउनुहोस्।

### उपकरण कोड प्रमाणीकरण
यदि तपाईं हेडलेस प्रणालीमा हुनुहुन्छ वा ब्राउजरमा समस्या आइरहेको छ भने:
```bash
azd auth login --use-device-code
```

### सेवा प्रिन्सिपल (CI/CD)
स्वचालित वातावरणका लागि:
```bash
azd auth login \
  --client-id "<client-id>" \
  --client-secret "<client-secret>" \
  --tenant-id "<tenant-id>"
```

### आफ्नो पूर्ण सेटअप प्रमाणित गर्नुहोस्

अध्याय १ सुरु गर्नुअघि छिटो तयारी जाँच गर्न चाहनुहुन्छ भने:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

## कन्फिगरेसन

### विश्वव्यापी कन्फिगरेसन
```bash
# Set default subscription
azd config set defaults.subscription "<subscription-id>"

# Set default location
azd config set defaults.location eastus2

# View all configuration
azd config show
```

### वातावरण चरहरू
आफ्नो शेल प्रोफाइलमा थप्नुहोस् (`.bashrc`, `.zshrc`, `.profile`):
```bash
# Azure configuration
export AZURE_SUBSCRIPTION_ID="your-subscription-id"
export AZURE_LOCATION="eastus2"

# Enable diagnostics per command rather than relying on undocumented variables
azd version --debug
```

## IDE एकीकरण

### Visual Studio Code
Azure Developer CLI एक्सटेन्सन स्थापना गर्नुहोस्:
1. VS Code खोल्नुहोस्
2. Extensions मा जानुहोस् (Ctrl+Shift+X)
3. "Azure Developer CLI" खोज्नुहोस्
4. एक्सटेन्सन स्थापना गर्नुहोस्

सुविधाहरू:
- azure.yaml का लागि IntelliSense
- एकीकृत टर्मिनल आदेशहरू
- टेम्प्लेट ब्राउज गर्ने सुविधा
- डिप्लोयमेन्ट अनुगमन

### GitHub Codespaces
एउटा सिर्जना गर्नुहोस् `.devcontainer/devcontainer.json`:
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
1. Azure प्लगइन स्थापना गर्नुहोस्
2. Azure प्रमाणपत्रहरू कन्फिगर गर्नुहोस्
3. azd आदेशहरूका लागि एकीकृत टर्मिनल प्रयोग गर्नुहोस्

## 🐛 स्थापना समस्या समाधान

### सामान्य समस्याहरू

#### अनुमति अस्वीकृत (Windows)
```powershell
# Run PowerShell as Administrator
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

#### PATH सम्बन्धी समस्या
azd लाई आफ्नो PATH मा म्यानुअल रूपमा थप्नुहोस्:

**Windows:**
```cmd
setx PATH "%PATH%;C:\Program Files\azd\"
```

**macOS/Linux:**
```bash
echo 'export PATH=$PATH:/usr/local/bin' >> ~/.bashrc
source ~/.bashrc
```

#### नेटवर्क/प्रोक्सी सम्बन्धी समस्या
```bash
# Configure standard proxy environment variables for the current Bash session
export HTTP_PROXY="http://proxy:8080"
export HTTPS_PROXY="http://proxy:8080"
# Use your organization's trusted CA configuration; do not disable TLS validation.
```

#### संस्करण द्वन्द्व
```bash
# Remove old installations
# Windows: winget uninstall microsoft.azd
# macOS: brew uninstall azd
# Linux: remove the previous azd binary or symlink before reinstalling

# Clean configuration
rm -rf ~/.azd
```

### थप सहयोग प्राप्त गर्नुहोस्
```bash
# Enable debug logging
azd show --debug

# View current configuration
azd config show

# View current deployment status
azd show
```

## azd अद्यावधिक गर्दै

### अद्यावधिक जाँच
नयाँ रिलिज उपलब्ध हुँदा azd ले चेतावनी दिन्छ, र तपाईं आफ्नो हालको बिल्ड यसरी पुष्टि गर्न सक्नुहुन्छ:
```bash
azd version
```

### म्यानुअल अद्यावधिकहरू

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

## 💡 बारम्बार सोधिने प्रश्नहरू

<details>
<summary><strong>azd र az CLI बीच के भिन्नता छ?</strong></summary>

**Azure CLI (az)**: व्यक्तिगत Azure स्रोतहरू व्यवस्थापन गर्ने निम्न-स्तरीय उपकरण
- `az webapp create`, `az storage account create`
- एकपटकमा एउटा स्रोत
- पूर्वाधार व्यवस्थापनमा केन्द्रित

**Azure Developer CLI (azd)**: सम्पूर्ण अनुप्रयोग डिप्लोयमेन्टका लागि उच्च-स्तरीय उपकरण
- `azd up` सबै स्रोतसहित पूरै अनुप्रयोग डिप्लोय गर्छ
- टेम्प्लेटमा आधारित कार्यप्रवाहहरू
- विकासकर्ताको उत्पादकत्वमा केन्द्रित

**यी स्वतन्त्र रूपमा काम गर्छन्**: azd ले पूर्वनिर्धारित रूपमा आफ्नै प्रमाणीकरण प्रयोग गर्छ। Azure CLI स्थापना गरेर साइन इन गर्नुहोस्, केवल `az` आदेशहरूका लागि, वा स्पष्ट रूपमा `azd config set auth.useAzCliAuth true`.
</details>

<details>
<summary><strong>अवस्थित Azure स्रोतहरूसँग azd प्रयोग गर्न सक्छु?</strong></summary>

सक्नुहुन्छ! तपाईंले:
1. अवस्थित स्रोतहरू azd वातावरणमा आयात गर्न
2. आफ्ना Bicep टेम्प्लेटमा अवस्थित स्रोतहरू सन्दर्भ गर्न
3. अवस्थित पूर्वाधारसँगै नयाँ डिप्लोयमेन्टका लागि azd प्रयोग गर्न

विवरणका लागि हेर्नुहोस् [कन्फिगरेसन मार्गदर्शिका](../chapter-03-configuration/configuration.md) .
</details>

<details>
<summary><strong>Azure Government वा Azure China सँग azd काम गर्छ?</strong></summary>

गर्छ, क्लाउड यसरी कन्फिगर गर्नुहोस्:
```bash
# Azure Government (azd)
azd config set cloud.name AzureUSGovernment
azd auth login

# Azure China (alternative)
azd config set cloud.name AzureChinaCloud
azd auth login
```

यदि तपाईं Azure CLI पनि प्रयोग गर्नुहुन्छ भने, `az cloud set --name ...` छुट्टै कन्फिगर गर्नुहोस्। टेम्प्लेट सेवाहरू र मोडेलको उपलब्धता क्लाउडअनुसार फरक हुन्छ।
</details>

<details>
<summary><strong>CI/CD पाइपलाइनमा azd प्रयोग गर्न सक्छु?</strong></summary>

अवश्य! azd स्वचालनका लागि बनाइएको हो:
- GitHub Actions एकीकरण
- Azure DevOps समर्थन
- सेवा प्रिन्सिपल प्रमाणीकरण
- अन्तरक्रियारहित मोड

हेर्नुहोस् [डिप्लोयमेन्ट मार्गदर्शिका](../chapter-04-infrastructure/deployment-guide.md) CI/CD का ढाँचाहरूका लागि।
</details>

<details>
<summary><strong>azd प्रयोग गर्दा कति खर्च लाग्छ?</strong></summary>

azd आफैँ **पूर्ण रूपमा निःशुल्क** र खुला स्रोत हो। तपाईंले तिर्नुपर्ने भनेको:
- डिप्लोय गर्ने Azure स्रोतहरू
- Azure प्रयोग शुल्कहरू (कम्प्युट, भण्डारण आदि)

प्रस्तावित स्रोतहरू निरीक्षण गर्न `azd provision --preview` प्रयोग गर्नुहोस्, त्यसपछि तिनको लागत अनुमान गर्नुहोस् [Azure मूल्य निर्धारण क्याल्कुलेटर](https://azure.microsoft.com/pricing/calculator/)। पूर्वावलोकनले मूल्य गणना गर्दैन।
</details>

## अर्का कदमहरू

1. **प्रमाणीकरण पूरा गर्नुहोस्**: आफ्नो Azure सदस्यतामा पहुँच गर्न सक्ने सुनिश्चित गर्नुहोस्
2. **आफ्नो पहिलो डिप्लोयमेन्ट प्रयास गर्नुहोस्**: पछ्याउनुहोस् [पहिलो परियोजना मार्गदर्शिका](first-project.md)
3. **टेम्प्लेटहरू अन्वेषण गर्नुहोस्**: यसबाट उपलब्ध टेम्प्लेटहरू ब्राउज गर्नुहोस् `azd template list`
4. **आफ्नो IDE कन्फिगर गर्नुहोस्**: आफ्नो विकास वातावरण सेटअप गर्नुहोस्

## सहयोग

समस्या आएमा:
- [आधिकारिक दस्तावेज](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [समस्या रिपोर्ट गर्नुहोस्](https://github.com/Azure/azure-dev/issues)
- [समुदायका छलफलहरू](https://github.com/Azure/azure-dev/discussions)
- [Azure सहयोग](https://azure.microsoft.com/support/)
- [**Azure Agent Skills**](https://skills.sh/microsoft/github-copilot-for-azure) - आफ्नो सम्पादकमा सिधै Azure आदेशसम्बन्धी मार्गदर्शन पाउनुहोस् `npx skills add microsoft/github-copilot-for-azure`

---

**अध्याय नेभिगेसन:**
- **📚 पाठ्यक्रमको मुख्य पृष्ठ**: [सुरुआतीहरूका लागि AZD](../../README.md)
- **📖 हालको अध्याय**: अध्याय १ - आधारभूत कुरा र द्रुत सुरुवात
- **⬅️ अघिल्लो**: [AZD का आधारभूत कुरा](azd-basics.md) 
- **➡️ अर्को**: [तपाईंको पहिलो परियोजना](first-project.md)
- **🚀 अर्को अध्याय**: [अध्याय २: AI-प्रथम विकास](../chapter-02-ai-development/microsoft-foundry-integration.md)

**✅ स्थापना पूरा भयो!** अगाडि बढ्नुहोस् [तपाईंको पहिलो परियोजना](first-project.md) azd प्रयोग गरेर निर्माण सुरु गर्नका लागि।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->