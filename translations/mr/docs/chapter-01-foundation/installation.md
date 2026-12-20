# इंस्टॉलेशन आणि सेटअप मार्गदर्शक

**प्रकरण नेव्हिगेशन:**
- **📚 अभ्यासक्रमाचे मुख्यपृष्ठ**: [नवशिक्यांसाठी AZD](../../README.md)
- **📖 सध्याचे प्रकरण**: प्रकरण 1 - पाया आणि द्रुत प्रारंभ
- **⬅️ मागील**: [AZD मूलतत्त्वे](azd-basics.md)
- **➡️ पुढील**: [तुमचा पहिला प्रकल्प](first-project.md)
- **🚀 पुढील प्रकरण**: [प्रकरण 2: AI-प्रथम विकास](../chapter-02-ai-development/microsoft-foundry-integration.md)

## परिचय

हे सर्वसमावेशक मार्गदर्शक तुम्हाला Azure Developer CLI स्थापित आणि कॉन्फिगर करण्याची प्रक्रिया समजावून सांगेल (azd) तुमच्या प्रणालीवर. Azure वर उपयोजनांसाठी विकास वातावरण तयार करताना तुम्ही विविध ऑपरेटिंग सिस्टमसाठी इंस्टॉलेशनच्या अनेक पद्धती, प्रमाणीकरण सेटअप आणि प्रारंभिक कॉन्फिगरेशन शिकाल.

## अभ्यासाची उद्दिष्टे

हा धडा पूर्ण केल्यानंतर तुम्ही:
- तुमच्या ऑपरेटिंग सिस्टमवर Azure Developer CLI यशस्वीपणे स्थापित कराल
- अनेक पद्धती वापरून Azure सह प्रमाणीकरण कॉन्फिगर कराल
- आवश्यक पूर्वतयारींसह विकास वातावरण सेट कराल
- इंस्टॉलेशनचे विविध पर्याय आणि प्रत्येकाचा वापर कधी करायचा हे समजून घ्याल
- इंस्टॉलेशन आणि सेटअपमधील सामान्य समस्यांचे निराकरण कराल

## अभ्यासाचे निष्पन्न

हा धडा पूर्ण केल्यानंतर तुम्ही पुढील गोष्टी करू शकाल:
- तुमच्या प्लॅटफॉर्मसाठी योग्य पद्धतीने azd स्थापित कराल
- azd auth login वापरून Azure सह प्रमाणीकरण कराल
- तुमचे इंस्टॉलेशन तपासाल आणि azd च्या मूलभूत कमांड्स चालवून पाहाल
- azd च्या उत्तम वापरासाठी विकास वातावरण कॉन्फिगर कराल
- इंस्टॉलेशनमधील सामान्य समस्यांचे स्वतः निराकरण कराल

तुमची ऑपरेटिंग सिस्टम किंवा विकास वातावरण कोणतेही असो, Azure Developer CLI तुमच्या प्रणालीवर स्थापित आणि कॉन्फिगर करण्यात हे मार्गदर्शक तुम्हाला मदत करेल.

## पूर्वतयारी

azd स्थापित करण्यापूर्वी, तुमच्याकडे पुढील गोष्टी असल्याची खात्री करा:
- **Azure सदस्यता** - [मोफत खाते तयार करा](https://azure.microsoft.com/free/)
- **Azure CLI** (पर्यायी) - स्पष्टपणे चालवणाऱ्या उदाहरणांसाठी `az`; azd स्वतंत्रपणे प्रमाणीकरण करते
- **Git** - टेम्पलेट क्लोन करण्यासाठी आणि आवृत्ती नियंत्रणासाठी
- **Docker** (पर्यायी) - कंटेनरमधील अनुप्रयोगांसाठी

**प्रकरण 2 मधील Foundry GA मार्ग:** AZD **1.37.0 किंवा त्यानंतरची आवृत्ती**, बंडल स्थापित करण्यासाठी वापरा `azd ext install microsoft.foundry`, आणि Python वापरा **3.13+** आणि सध्याचे **uv** होस्ट केलेल्या एजंटच्या नमुन्यासाठी. त्याचा कोड-उपयोजन मोड रिमोटवर बिल्ड करतो, त्यामुळे स्थानिक Docker बिल्डची आवश्यकता नाही. तरीही Foundry परवानग्या, प्रदेशातील मॉडेल उपलब्धता आणि कोटा आवश्यक आहेत; पहा [होस्ट केलेल्या एजंटचा सेटअप](../chapter-02-ai-development/microsoft-foundry-integration.md#1-prepare-and-initialize).

## इंस्टॉलेशनच्या पद्धती

### Windows

#### पर्याय 1: Windows Package Manager (शिफारस केलेले)
```cmd
winget install microsoft.azd
```

#### पर्याय 2: PowerShell इंस्टॉल स्क्रिप्ट
```powershell
# Useful when winget is unavailable
powershell -ex AllSigned -c "Invoke-RestMethod 'https://aka.ms/install-azd.ps1' | Invoke-Expression"
```

#### पर्याय 3: Chocolatey
```cmd
choco install azd
```

#### पर्याय 4: मॅन्युअल इंस्टॉलेशन
1. नवीनतम रिलीज येथून डाउनलोड करा [GitHub](https://github.com/Azure/azure-dev/releases)
2. येथे एक्स्ट्रॅक्ट करा `C:\Program Files\azd\`
3. PATH पर्यावरण चलात जोडा

### macOS

#### पर्याय 1: Homebrew (शिफारस केलेले)
```bash
brew tap azure/azd
brew install azd
```

#### पर्याय 2: इंस्टॉल स्क्रिप्ट
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

#### पर्याय 3: मॅन्युअल इंस्टॉलेशन
तुमच्या macOS आर्किटेक्चरसाठीचे संग्रहण येथून डाउनलोड करा [रिलीजमधील फाइल्स](https://github.com/Azure/azure-dev/releases), ते एक्स्ट्रॅक्ट करा आणि जोडा `azd` बायनरी तुमच्या `PATH`.

### Linux

#### पर्याय 1: इंस्टॉल स्क्रिप्ट (शिफारस केलेले)
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

#### पर्याय 2: पॅकेज व्यवस्थापक

**रिलीजमधील फाइल्समधून मॅन्युअल इंस्टॉलेशन:**
```bash
# Download the latest archive for your Linux architecture from:
# https://github.com/Azure/azure-dev/releases
# Then extract it and add the azd binary to your PATH.
```

### GitHub Codespaces

काही Codespaces आणि dev container वातावरणांमध्ये आधीपासून `azd`समाविष्ट असते, परंतु गृहीत न धरता ते तपासावे:

```bash
azd version
```

जर `azd` उपलब्ध नसेल, तर त्या वातावरणासाठीची मानक स्क्रिप्ट वापरून ते स्थापित करा.

### Docker

```bash
# Run azd in a container
docker run --rm -it -v "$(pwd):/workspace" -w /workspace mcr.microsoft.com/azure-dev-cli-tools:latest

# Create an alias for easier use
alias azd='docker run --rm -it -v "$(pwd):/workspace" -w /workspace mcr.microsoft.com/azure-dev-cli-tools:latest azd'
```

या तात्पुरत्या कंटेनरमध्ये प्रत्येक रनदरम्यान लॉगिन स्थिती जतन होत नाही. वारंवार उपयोजनांसाठी, वापरा [dev container सेटअप](dev-containers.md); कंटेनरमधील बिल्डसाठी कंटेनरच्या आतून उपलब्ध असलेला Docker डेमनदेखील आवश्यक आहे.

## ✅ इंस्टॉलेशनची पडताळणी करा

इंस्टॉलेशननंतर, azd योग्यरीत्या काम करत असल्याची पडताळणी करा:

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

**टीप**: प्रत्यक्ष आवृत्ती क्रमांक वेगळा असू शकतो. नवीनतम आवृत्तीसाठी तपासा [Azure Developer CLI रिलीज](https://github.com/Azure/azure-dev/releases) .

**✅ इंस्टॉलेशन यशस्वी झाल्याची तपासणीसूची:**
- [ ] `azd version` त्रुटींशिवाय आवृत्ती क्रमांक दाखवते
- [ ] `azd --help` कमांडचे दस्तऐवजीकरण दाखवते
- [ ] `azd template list` उपलब्ध टेम्पलेट दाखवते
- [ ] तुम्ही चाचणी निर्देशिका तयार करून हे चालवू शकता `azd init` यशस्वीपणे

**सर्व तपासण्या यशस्वी झाल्यास, पुढे जाण्यास तुम्ही तयार आहात [तुमचा पहिला प्रकल्प](first-project.md)!**

## प्रमाणीकरण सेटअप

### नवशिक्यांसाठी शिफारस केलेला सेटअप

AZD-प्रथम कार्यप्रवाहांसाठी, यासह साइन इन करा `azd auth login`.

```bash
# Required for AZD commands such as azd up
azd auth login

# Verify AZD authentication status
azd auth login --check-status
```

कोर्सदरम्यान तुम्ही स्वतः `az` कमांड्स चालवण्याची योजना असेल, तेव्हाच Azure CLI साइन-इन वापरा.

### Azure CLI प्रमाणीकरण (पर्यायी)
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

### कोणती साइन-इन पद्धत वापरावी?

- वापरा `azd auth login` जर तुम्ही नवशिक्यांसाठीचा AZD मार्ग अनुसरत असाल आणि मुख्यतः `azd` कमांड्स चालवत असाल.
- हेदेखील वापरा `az login` जर तुम्हाला Azure CLI कमांड्स चालवायच्या असतील, जसे की `az account show` किंवा संसाधनांची थेट तपासणी करायची असेल.
- एखाद्या सरावात दोन्ही `azd` आणि `az` कमांड्स समाविष्ट असतील, तर सुरुवातीला दोन्ही साइन-इन कमांड्स एकदा चालवा.

### डिव्हाइस कोड प्रमाणीकरण
तुम्ही हेडलेस प्रणालीवर असल्यास किंवा ब्राउझरमध्ये समस्या येत असल्यास:
```bash
azd auth login --use-device-code
```

### सर्व्हिस प्रिन्सिपल (CI/CD)
स्वयंचलित वातावरणांसाठी:
```bash
azd auth login \
  --client-id "<client-id>" \
  --client-secret "<client-secret>" \
  --tenant-id "<tenant-id>"
```

### तुमचा संपूर्ण सेटअप तपासा

प्रकरण 1 सुरू करण्यापूर्वी तयारीची झटपट तपासणी करायची असल्यास:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

## कॉन्फिगरेशन

### जागतिक कॉन्फिगरेशन
```bash
# Set default subscription
azd config set defaults.subscription "<subscription-id>"

# Set default location
azd config set defaults.location eastus2

# View all configuration
azd config show
```

### पर्यावरण चल
तुमच्या शेल प्रोफाइलमध्ये जोडा (`.bashrc`, `.zshrc`, `.profile`):
```bash
# Azure configuration
export AZURE_SUBSCRIPTION_ID="your-subscription-id"
export AZURE_LOCATION="eastus2"

# Enable diagnostics per command rather than relying on undocumented variables
azd version --debug
```

## IDE एकत्रीकरण

### Visual Studio Code
Azure Developer CLI विस्तार स्थापित करा:
1. VS Code उघडा
2. Extensions वर जा (Ctrl+Shift+X)
3. "Azure Developer CLI" शोधा
4. विस्तार स्थापित करा

वैशिष्ट्ये:
- azure.yaml साठी IntelliSense
- एकत्रित टर्मिनल कमांड्स
- टेम्पलेट ब्राउझिंग
- उपयोजन निरीक्षण

### GitHub Codespaces
तयार करा `.devcontainer/devcontainer.json`:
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
1. Azure प्लगइन स्थापित करा
2. Azure क्रेडेन्शियल्स कॉन्फिगर करा
3. azd कमांड्ससाठी एकत्रित टर्मिनल वापरा

## 🐛 इंस्टॉलेशनमधील समस्यांचे निराकरण

### सामान्य समस्या

#### परवानगी नाकारली (Windows)
```powershell
# Run PowerShell as Administrator
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

#### PATH संबंधित समस्या
azd तुमच्या PATH मध्ये स्वतः जोडा:

**Windows:**
```cmd
setx PATH "%PATH%;C:\Program Files\azd\"
```

**macOS/Linux:**
```bash
echo 'export PATH=$PATH:/usr/local/bin' >> ~/.bashrc
source ~/.bashrc
```

#### नेटवर्क/प्रॉक्सी संबंधित समस्या
```bash
# Configure standard proxy environment variables for the current Bash session
export HTTP_PROXY="http://proxy:8080"
export HTTPS_PROXY="http://proxy:8080"
# Use your organization's trusted CA configuration; do not disable TLS validation.
```

#### आवृत्ती संघर्ष
```bash
# Remove old installations
# Windows: winget uninstall microsoft.azd
# macOS: brew uninstall azd
# Linux: remove the previous azd binary or symlink before reinstalling

# Clean configuration
rm -rf ~/.azd
```

### अधिक मदत मिळवा
```bash
# Enable debug logging
azd show --debug

# View current configuration
azd config show

# View current deployment status
azd show
```

## azd अद्ययावत करणे

### अद्ययावत तपासणी
नवीन रिलीज उपलब्ध असल्यास azd सूचना देते; तसेच तुम्ही सध्याची बिल्ड पुढीलप्रमाणे तपासू शकता:
```bash
azd version
```

### मॅन्युअल अद्यतने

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

## 💡 वारंवार विचारले जाणारे प्रश्न

<details>
<summary><strong>azd आणि az CLI यांमध्ये काय फरक आहे?</strong></summary>

**Azure CLI (az)**: स्वतंत्र Azure संसाधनांचे व्यवस्थापन करण्यासाठीचे निम्न-स्तरीय साधन
- `az webapp create`, `az storage account create`
- एका वेळी एक संसाधन
- पायाभूत सुविधांच्या व्यवस्थापनावर लक्ष केंद्रित

**Azure Developer CLI (azd)**: संपूर्ण अनुप्रयोग उपयोजनांसाठीचे उच्च-स्तरीय साधन
- `azd up` सर्व संसाधनांसह संपूर्ण अनुप्रयोग उपयोजित करते
- टेम्पलेट-आधारित कार्यप्रवाह
- विकसकांच्या उत्पादकतेवर लक्ष केंद्रित

**ही दोन्ही स्वतंत्र साधने आहेत**: azd डीफॉल्टनुसार स्वतःचे प्रमाणीकरण वापरते. Azure CLI फक्त पुढीलसाठी स्थापित करून साइन इन करा `az` कमांड्स, किंवा स्पष्टपणे निवडा `azd config set auth.useAzCliAuth true`.
</details>

<details>
<summary><strong>मी विद्यमान Azure संसाधनांसह azd वापरू शकतो का?</strong></summary>

होय! तुम्ही पुढील गोष्टी करू शकता:
1. विद्यमान संसाधने azd वातावरणात आयात करा
2. तुमच्या Bicep टेम्पलेटमध्ये विद्यमान संसाधनांचा संदर्भ द्या
3. विद्यमान पायाभूत सुविधांसोबत नवीन उपयोजनांसाठी azd वापरा

तपशीलांसाठी पहा [कॉन्फिगरेशन मार्गदर्शक](../chapter-03-configuration/configuration.md) .
</details>

<details>
<summary><strong>azd Azure Government किंवा Azure China सह काम करते का?</strong></summary>

होय, क्लाउड कॉन्फिगर करा:
```bash
# Azure Government (azd)
azd config set cloud.name AzureUSGovernment
azd auth login

# Azure China (alternative)
azd config set cloud.name AzureChinaCloud
azd auth login
```

तुम्ही Azure CLI देखील वापरत असल्यास, ते स्वतंत्रपणे `az cloud set --name ...` कॉन्फिगर करा. टेम्पलेट सेवा आणि मॉडेलची उपलब्धता क्लाउडनुसार बदलते.
</details>

<details>
<summary><strong>मी azd CI/CD पाइपलाइनमध्ये वापरू शकतो का?</strong></summary>

नक्कीच! azd स्वयंचलनासाठी तयार केले आहे:
- GitHub Actions एकत्रीकरण
- Azure DevOps समर्थन
- सर्व्हिस प्रिन्सिपल प्रमाणीकरण
- परस्परसंवादाशिवाय मोड

पहा [उपयोजन मार्गदर्शक](../chapter-04-infrastructure/deployment-guide.md) CI/CD पद्धतींसाठी.
</details>

<details>
<summary><strong>azd वापरण्याचा खर्च किती आहे?</strong></summary>

azd स्वतः **पूर्णपणे मोफत** आणि मुक्त-स्रोत आहे. तुम्हाला फक्त यांसाठी पैसे द्यावे लागतात:
- तुम्ही उपयोजित केलेली Azure संसाधने
- Azure वापराचा खर्च (कंप्यूट, स्टोरेज इत्यादी)

वापरा `azd provision --preview` प्रस्तावित संसाधनांची तपासणी करण्यासाठी; त्यानंतर त्यांचा खर्च याच्या मदतीने अंदाजित करा [Azure किंमत कॅल्क्युलेटर](https://azure.microsoft.com/pricing/calculator/). पूर्वावलोकनातून किंमतींची गणना होत नाही.
</details>

## पुढील पायऱ्या

1. **प्रमाणीकरण पूर्ण करा**: तुम्ही तुमच्या Azure सदस्यतेत प्रवेश करू शकता याची खात्री करा
2. **तुमचे पहिले उपयोजन करून पाहा**: अनुसरण करा [पहिल्या प्रकल्पाचे मार्गदर्शक](first-project.md)
3. **टेम्पलेट एक्सप्लोर करा**: उपलब्ध टेम्पलेट येथे ब्राउझ करा `azd template list`
4. **तुमचा IDE कॉन्फिगर करा**: तुमचे विकास वातावरण सेट करा

## समर्थन

तुम्हाला समस्या आल्यास:
- [अधिकृत दस्तऐवजीकरण](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [समस्या नोंदवा](https://github.com/Azure/azure-dev/issues)
- [समुदाय चर्चा](https://github.com/Azure/azure-dev/discussions)
- [Azure समर्थन](https://azure.microsoft.com/support/)
- [**Azure Agent Skills**](https://skills.sh/microsoft/github-copilot-for-azure) - तुमच्या एडिटरमध्ये थेट Azure कमांड मार्गदर्शन मिळवा `npx skills add microsoft/github-copilot-for-azure`

---

**प्रकरण नेव्हिगेशन:**
- **📚 अभ्यासक्रमाचे मुख्यपृष्ठ**: [नवशिक्यांसाठी AZD](../../README.md)
- **📖 सध्याचे प्रकरण**: प्रकरण 1 - पाया आणि द्रुत प्रारंभ
- **⬅️ मागील**: [AZD मूलतत्त्वे](azd-basics.md) 
- **➡️ पुढील**: [तुमचा पहिला प्रकल्प](first-project.md)
- **🚀 पुढील प्रकरण**: [प्रकरण 2: AI-प्रथम विकास](../chapter-02-ai-development/microsoft-foundry-integration.md)

**✅ इंस्टॉलेशन पूर्ण!** पुढे सुरू ठेवा [तुमचा पहिला प्रकल्प](first-project.md) azd वापरून निर्मिती सुरू करण्यासाठी.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->