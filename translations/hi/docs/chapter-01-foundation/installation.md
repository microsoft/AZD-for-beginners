# इंस्टॉलेशन और सेटअप गाइड

**अध्याय नेविगेशन:**
- **📚 कोर्स होम**: [शुरुआती लोगों के लिए AZD](../../README.md)
- **📖 वर्तमान अध्याय**: अध्याय 1 - आधार और त्वरित शुरुआत
- **⬅️ पिछला**: [AZD की मूल बातें](azd-basics.md)
- **➡️ अगला**: [आपका पहला प्रोजेक्ट](first-project.md)
- **🚀 अगला अध्याय**: [अध्याय 2: AI-प्रथम विकास](../chapter-02-ai-development/microsoft-foundry-integration.md)

## परिचय

यह विस्तृत गाइड आपको Azure Developer CLI इंस्टॉल और कॉन्फ़िगर करने की प्रक्रिया बताएगी (azd) आपके सिस्टम पर। आप अलग-अलग ऑपरेटिंग सिस्टम के लिए कई इंस्टॉलेशन विधियाँ, प्रमाणीकरण सेटअप और Azure पर डिप्लॉयमेंट के लिए अपना विकास परिवेश तैयार करने हेतु शुरुआती कॉन्फ़िगरेशन सीखेंगे।

## सीखने के लक्ष्य

इस पाठ के अंत तक आप:
- अपने ऑपरेटिंग सिस्टम पर Azure Developer CLI सफलतापूर्वक इंस्टॉल कर पाएँगे
- कई विधियों से Azure के साथ प्रमाणीकरण कॉन्फ़िगर कर पाएँगे
- ज़रूरी पूर्वापेक्षाओं के साथ अपना विकास परिवेश सेट अप कर पाएँगे
- इंस्टॉलेशन के अलग-अलग विकल्प और उनका उपयोग कब करना है, यह समझ पाएँगे
- इंस्टॉलेशन और सेटअप की आम समस्याओं का निवारण कर पाएँगे

## सीखने के परिणाम

इस पाठ को पूरा करने के बाद, आप ये कर पाएँगे:
- अपने प्लेटफ़ॉर्म के लिए उपयुक्त विधि से azd इंस्टॉल करना
- azd auth login का उपयोग करके Azure में साइन इन करना
- इंस्टॉलेशन की पुष्टि करना और azd के बुनियादी कमांड जाँचना
- azd के सर्वोत्तम उपयोग के लिए अपना विकास परिवेश कॉन्फ़िगर करना
- इंस्टॉलेशन की आम समस्याओं को खुद हल करना

यह गाइड आपके ऑपरेटिंग सिस्टम या विकास परिवेश की परवाह किए बिना, आपके सिस्टम पर Azure Developer CLI इंस्टॉल और कॉन्फ़िगर करने में मदद करेगी।

## पूर्वापेक्षाएँ

azd इंस्टॉल करने से पहले, सुनिश्चित करें कि आपके पास ये हैं:
- **Azure सदस्यता** - [निःशुल्क खाता बनाएँ](https://azure.microsoft.com/free/)
- **Azure CLI** (वैकल्पिक) - ऐसे उदाहरणों के लिए जो स्पष्ट रूप से चलाते हैं `az`; azd स्वतंत्र रूप से प्रमाणीकरण करता है
- **Git** - टेम्पलेट क्लोन करने और संस्करण नियंत्रण के लिए
- **Docker** (वैकल्पिक) - कंटेनर में चलने वाले एप्लिकेशन के लिए

**अध्याय 2 के Foundry GA पथ के लिए:** AZD **1.37.0 या बाद का संस्करण**, बंडल इंस्टॉल करें `azd ext install microsoft.foundry`, और Python का उपयोग करें **3.13+** और मौजूदा **uv** होस्टेड-एजेंट नमूने के लिए। इसका कोड-डिप्लॉयमेंट मोड रिमोटली बिल्ड करता है, इसलिए स्थानीय Docker बिल्ड की ज़रूरत नहीं होती। फिर भी Foundry की अनुमतियाँ, क्षेत्र में मॉडल की उपलब्धता और कोटा आवश्यक हैं; देखें [होस्टेड-एजेंट सेटअप](../chapter-02-ai-development/microsoft-foundry-integration.md#1-prepare-and-initialize).

## इंस्टॉलेशन विधियाँ

### Windows

#### विकल्प 1: Windows Package Manager (अनुशंसित)
```cmd
winget install microsoft.azd
```

#### विकल्प 2: PowerShell इंस्टॉल स्क्रिप्ट
```powershell
# Useful when winget is unavailable
powershell -ex AllSigned -c "Invoke-RestMethod 'https://aka.ms/install-azd.ps1' | Invoke-Expression"
```

#### विकल्प 3: Chocolatey
```cmd
choco install azd
```

#### विकल्प 4: मैन्युअल इंस्टॉलेशन
1. नवीनतम रिलीज़ यहाँ से डाउनलोड करें [GitHub](https://github.com/Azure/azure-dev/releases)
2. यहाँ एक्सट्रैक्ट करें `C:\Program Files\azd\`
3. PATH परिवेश चर में जोड़ें

### macOS

#### विकल्प 1: Homebrew (अनुशंसित)
```bash
brew tap azure/azd
brew install azd
```

#### विकल्प 2: इंस्टॉल स्क्रिप्ट
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

#### विकल्प 3: मैन्युअल इंस्टॉलेशन
अपने macOS आर्किटेक्चर के लिए आर्काइव यहाँ से डाउनलोड करें [रिलीज़ एसेट्स](https://github.com/Azure/azure-dev/releases); इसे एक्सट्रैक्ट करें और `azd` बाइनरी को अपने `PATH`.

### Linux

#### विकल्प 1: इंस्टॉल स्क्रिप्ट (अनुशंसित)
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

#### विकल्प 2: पैकेज मैनेजर

**रिलीज़ एसेट्स से मैन्युअल इंस्टॉलेशन:**
```bash
# Download the latest archive for your Linux architecture from:
# https://github.com/Azure/azure-dev/releases
# Then extract it and add the azd binary to your PATH.
```

### GitHub Codespaces

कुछ Codespaces और डेवलपमेंट कंटेनर परिवेशों में पहले से `azd`शामिल होता है, लेकिन यह मान लेने के बजाय इसकी पुष्टि करें:

```bash
azd version
```

यदि `azd` मौजूद नहीं है, तो परिवेश की मानक स्क्रिप्ट से इसे इंस्टॉल करें।

### Docker

```bash
# Run azd in a container
docker run --rm -it -v "$(pwd):/workspace" -w /workspace mcr.microsoft.com/azure-dev-cli-tools:latest

# Create an alias for easier use
alias azd='docker run --rm -it -v "$(pwd):/workspace" -w /workspace mcr.microsoft.com/azure-dev-cli-tools:latest azd'
```

यह अस्थायी कंटेनर अलग-अलग रन के बीच लॉगिन स्थिति सुरक्षित नहीं रखता। बार-बार डिप्लॉयमेंट के लिए, इसका उपयोग करें [डेव कंटेनर सेटअप](dev-containers.md); कंटेनर बिल्ड के लिए कंटेनर के भीतर से उपलब्ध Docker daemon भी आवश्यक है।

## ✅ इंस्टॉलेशन की पुष्टि करें

इंस्टॉलेशन के बाद, पुष्टि करें कि azd सही ढंग से काम कर रहा है:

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

**ध्यान दें**: वास्तविक संस्करण संख्या अलग हो सकती है। नवीनतम संस्करण के लिए देखें [Azure Developer CLI रिलीज़](https://github.com/Azure/azure-dev/releases) .

**✅ इंस्टॉलेशन की सफलता की जाँच-सूची:**
- [ ] `azd version` बिना किसी त्रुटि के संस्करण संख्या दिखाता है
- [ ] `azd --help` कमांड का दस्तावेज़ दिखाता है
- [ ] `azd template list` उपलब्ध टेम्पलेट दिखाता है
- [ ] आप एक परीक्षण डायरेक्टरी बना सकते हैं और यह कमांड चला सकते हैं `azd init` सफलतापूर्वक

**यदि सभी जाँचें सफल हों, तो आप आगे बढ़ने के लिए तैयार हैं: [आपका पहला प्रोजेक्ट](first-project.md)!**

## प्रमाणीकरण सेटअप

### शुरुआती लोगों के लिए अनुशंसित सेटअप

AZD-प्रथम वर्कफ़्लो के लिए, साइन इन करें `azd auth login`.

```bash
# Required for AZD commands such as azd up
azd auth login

# Verify AZD authentication status
azd auth login --check-status
```

Azure CLI से साइन-इन तभी करें, जब आप पाठ्यक्रम के दौरान खुद `az` कमांड चलाने की योजना बना रहे हों।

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

### आपको कौन-सा साइन-इन तरीका चुनना चाहिए?

- इसका उपयोग करें `azd auth login` यदि आप शुरुआती AZD पथ अपना रहे हैं और मुख्य रूप से `azd` कमांड चला रहे हैं।
- इसका भी उपयोग करें `az login` यदि आप Azure CLI कमांड चलाना चाहते हैं, जैसे `az account show` या सीधे संसाधनों की जाँच करना चाहते हैं।
- यदि किसी अभ्यास में दोनों `azd` और `az` कमांड शामिल हों, तो शुरुआत में दोनों साइन-इन कमांड एक बार चलाएँ।

### डिवाइस कोड से प्रमाणीकरण
यदि आप बिना स्क्रीन वाले सिस्टम पर हैं या ब्राउज़र में समस्या आ रही है:
```bash
azd auth login --use-device-code
```

### सर्विस प्रिंसिपल (CI/CD)
स्वचालित परिवेशों के लिए:
```bash
azd auth login \
  --client-id "<client-id>" \
  --client-secret "<client-secret>" \
  --tenant-id "<tenant-id>"
```

### अपना पूरा सेटअप मान्य करें

यदि आप अध्याय 1 शुरू करने से पहले तुरंत तैयारी की जाँच करना चाहते हैं:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

## कॉन्फ़िगरेशन

### वैश्विक कॉन्फ़िगरेशन
```bash
# Set default subscription
azd config set defaults.subscription "<subscription-id>"

# Set default location
azd config set defaults.location eastus2

# View all configuration
azd config show
```

### परिवेश चर
इसे अपनी शेल प्रोफ़ाइल में जोड़ें (`.bashrc`, `.zshrc`, `.profile`):
```bash
# Azure configuration
export AZURE_SUBSCRIPTION_ID="your-subscription-id"
export AZURE_LOCATION="eastus2"

# Enable diagnostics per command rather than relying on undocumented variables
azd version --debug
```

## IDE इंटीग्रेशन

### Visual Studio Code
Azure Developer CLI एक्सटेंशन इंस्टॉल करें:
1. VS Code खोलें
2. Extensions पर जाएँ (Ctrl+Shift+X)
3. "Azure Developer CLI" खोजें
4. एक्सटेंशन इंस्टॉल करें

सुविधाएँ:
- azure.yaml के लिए IntelliSense
- एकीकृत टर्मिनल कमांड
- टेम्पलेट ब्राउज़ करना
- डिप्लॉयमेंट की निगरानी

### GitHub Codespaces
एक बनाएँ `.devcontainer/devcontainer.json`:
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
1. Azure प्लगइन इंस्टॉल करें
2. Azure क्रेडेंशियल कॉन्फ़िगर करें
3. azd कमांड के लिए एकीकृत टर्मिनल का उपयोग करें

## 🐛 इंस्टॉलेशन की समस्या का निवारण

### आम समस्याएँ

#### अनुमति अस्वीकृत (Windows)
```powershell
# Run PowerShell as Administrator
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

#### PATH संबंधी समस्याएँ
azd को अपने PATH में मैन्युअल रूप से जोड़ें:

**Windows:**
```cmd
setx PATH "%PATH%;C:\Program Files\azd\"
```

**macOS/Linux:**
```bash
echo 'export PATH=$PATH:/usr/local/bin' >> ~/.bashrc
source ~/.bashrc
```

#### नेटवर्क/प्रॉक्सी संबंधी समस्याएँ
```bash
# Configure standard proxy environment variables for the current Bash session
export HTTP_PROXY="http://proxy:8080"
export HTTPS_PROXY="http://proxy:8080"
# Use your organization's trusted CA configuration; do not disable TLS validation.
```

#### संस्करण टकराव
```bash
# Remove old installations
# Windows: winget uninstall microsoft.azd
# macOS: brew uninstall azd
# Linux: remove the previous azd binary or symlink before reinstalling

# Clean configuration
rm -rf ~/.azd
```

### और सहायता पाएँ
```bash
# Enable debug logging
azd show --debug

# View current configuration
azd config show

# View current deployment status
azd show
```

## azd अपडेट करना

### अपडेट की जाँच
जब नया रिलीज़ उपलब्ध होता है, azd आपको सूचित करता है। आप मौजूदा बिल्ड की पुष्टि इस कमांड से कर सकते हैं:
```bash
azd version
```

### मैन्युअल अपडेट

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

## 💡 अक्सर पूछे जाने वाले प्रश्न

<details>
<summary><strong>azd और az CLI में क्या अंतर है?</strong></summary>

**Azure CLI (az)**: अलग-अलग Azure संसाधनों को प्रबंधित करने का निम्न-स्तरीय टूल
- `az webapp create`, `az storage account create`
- एक समय में एक संसाधन
- इन्फ्रास्ट्रक्चर प्रबंधन पर केंद्रित

**Azure Developer CLI (azd)**: पूरे एप्लिकेशन को डिप्लॉय करने का उच्च-स्तरीय टूल
- `azd up` सभी संसाधनों सहित पूरा ऐप डिप्लॉय करता है
- टेम्पलेट-आधारित वर्कफ़्लो
- डेवलपर की उत्पादकता पर केंद्रित

**ये स्वतंत्र हैं**: डिफ़ॉल्ट रूप से azd अपना प्रमाणीकरण इस्तेमाल करता है। Azure CLI केवल इनके लिए इंस्टॉल करें और साइन इन करें `az` कमांड, या स्पष्ट रूप से इसका उपयोग चुनें `azd config set auth.useAzCliAuth true`.
</details>

<details>
<summary><strong>क्या मैं मौजूदा Azure संसाधनों के साथ azd का उपयोग कर सकता हूँ?</strong></summary>

हाँ! आप ये कर सकते हैं:
1. मौजूदा संसाधनों को azd परिवेशों में इंपोर्ट करें
2. अपने Bicep टेम्पलेट में मौजूदा संसाधनों का संदर्भ दें
3. मौजूदा इन्फ्रास्ट्रक्चर के साथ-साथ नए डिप्लॉयमेंट के लिए azd का उपयोग करें

विवरण के लिए देखें [कॉन्फ़िगरेशन गाइड](../chapter-03-configuration/configuration.md) .
</details>

<details>
<summary><strong>क्या azd Azure Government या Azure China के साथ काम करता है?</strong></summary>

हाँ, क्लाउड कॉन्फ़िगर करें:
```bash
# Azure Government (azd)
azd config set cloud.name AzureUSGovernment
azd auth login

# Azure China (alternative)
azd config set cloud.name AzureChinaCloud
azd auth login
```

यदि आप Azure CLI का भी उपयोग करते हैं, तो उसे `az cloud set --name ...` अलग से कॉन्फ़िगर करें। टेम्पलेट सेवाएँ और मॉडल की उपलब्धता क्लाउड के अनुसार अलग-अलग होती हैं।
</details>

<details>
<summary><strong>क्या मैं CI/CD पाइपलाइन में azd का उपयोग कर सकता हूँ?</strong></summary>

बिल्कुल! azd को स्वचालन के लिए बनाया गया है:
- GitHub Actions इंटीग्रेशन
- Azure DevOps का समर्थन
- सर्विस प्रिंसिपल प्रमाणीकरण
- बिना इंटरैक्शन वाला मोड

CI [डिप्लॉयमेंट गाइड](../chapter-04-infrastructure/deployment-guide.md) के लिए देखें/CD पैटर्न।
</details>

<details>
<summary><strong>azd का उपयोग करने में कितना खर्च आता है?</strong></summary>

azd स्वयं **पूरी तरह निःशुल्क** और ओपन-सोर्स है। आपको केवल इन चीज़ों के लिए भुगतान करना होगा:
- आपके द्वारा डिप्लॉय किए गए Azure संसाधन
- Azure उपयोग की लागत (कंप्यूट, स्टोरेज आदि)

उपयोग करें `azd provision --preview` प्रस्तावित संसाधनों की जाँच करने के लिए, फिर उनकी लागत का अनुमान लगाएँ [Azure Pricing Calculator](https://azure.microsoft.com/pricing/calculator/)से। प्रीव्यू कीमतों की गणना नहीं करता।
</details>

## अगले चरण

1. **प्रमाणीकरण पूरा करें**: पक्का करें कि आप अपनी Azure सदस्यता ऐक्सेस कर सकते हैं
2. **अपना पहला डिप्लॉयमेंट आज़माएँ**: इस गाइड का पालन करें [पहला प्रोजेक्ट गाइड](first-project.md)
3. **टेम्पलेट देखें**: उपलब्ध टेम्पलेट ब्राउज़ करें `azd template list`
4. **अपना IDE कॉन्फ़िगर करें**: अपना विकास परिवेश सेट अप करें

## सहायता

यदि आपको कोई समस्या आती है:
- [आधिकारिक दस्तावेज़](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [समस्याएँ रिपोर्ट करें](https://github.com/Azure/azure-dev/issues)
- [कम्युनिटी चर्चाएँ](https://github.com/Azure/azure-dev/discussions)
- [Azure सहायता](https://azure.microsoft.com/support/)
- [**Azure Agent Skills**](https://skills.sh/microsoft/github-copilot-for-azure) - अपने एडिटर में सीधे Azure कमांड संबंधी मार्गदर्शन पाएँ `npx skills add microsoft/github-copilot-for-azure`

---

**अध्याय नेविगेशन:**
- **📚 कोर्स होम**: [शुरुआती लोगों के लिए AZD](../../README.md)
- **📖 वर्तमान अध्याय**: अध्याय 1 - आधार और त्वरित शुरुआत
- **⬅️ पिछला**: [AZD की मूल बातें](azd-basics.md) 
- **➡️ अगला**: [आपका पहला प्रोजेक्ट](first-project.md)
- **🚀 अगला अध्याय**: [अध्याय 2: AI-प्रथम विकास](../chapter-02-ai-development/microsoft-foundry-integration.md)

**✅ इंस्टॉलेशन पूरा हुआ!** आगे बढ़ें: [आपका पहला प्रोजेक्ट](first-project.md) azd के साथ बनाना शुरू करने के लिए।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->