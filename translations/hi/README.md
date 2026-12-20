# शुरुआती लोगों के लिए AZD: एक व्यवस्थित शिक्षण यात्रा

![शुरुआती लोगों के लिए AZD](../../translated_images/hi/azdbeginners.5527441dd9f74068.webp) 

[![GitHub वॉचर](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![GitHub फ़ोर्क](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![GitHub स्टार](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![Azure Discord](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### स्वचालित अनुवाद (हमेशा अद्यतन)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[अरबी](../ar/README.md) | [बंगाली](../bn/README.md) | [बल्गेरियाई](../bg/README.md) | [बर्मी (म्यांमार)](../my/README.md) | [चीनी (सरलीकृत)](../zh-CN/README.md) | [चीनी (पारंपरिक, हांगकांग)](../zh-HK/README.md) | [चीनी (पारंपरिक, मकाऊ)](../zh-MO/README.md) | [चीनी (पारंपरिक, ताइवान)](../zh-TW/README.md) | [क्रोएशियाई](../hr/README.md) | [चेक](../cs/README.md) | [डेनिश](../da/README.md) | [डच](../nl/README.md) | [एस्टोनियाई](../et/README.md) | [फ़िनिश](../fi/README.md) | [फ़्रेंच](../fr/README.md) | [जर्मन](../de/README.md) | [यूनानी](../el/README.md) | [हिब्रू](../he/README.md) | [हिंदी](./README.md) | [हंगेरियाई](../hu/README.md) | [इंडोनेशियाई](../id/README.md) | [इतालवी](../it/README.md) | [जापानी](../ja/README.md) | [कन्नड़](../kn/README.md) | [खमेर](../km/README.md) | [कोरियाई](../ko/README.md) | [लिथुआनियाई](../lt/README.md) | [मलय](../ms/README.md) | [मलयालम](../ml/README.md) | [मराठी](../mr/README.md) | [नेपाली](../ne/README.md) | [नाइजीरियाई पिजिन](../pcm/README.md) | [नॉर्वेजियन](../no/README.md) | [फ़ारसी (फ़ारसी)](../fa/README.md) | [पोलिश](../pl/README.md) | [पुर्तगाली (ब्राज़ील)](../pt-BR/README.md) | [पुर्तगाली (पुर्तगाल)](../pt-PT/README.md) | [पंजाबी (गुरुमुखी)](../pa/README.md) | [रोमानियाई](../ro/README.md) | [रूसी](../ru/README.md) | [सर्बियाई (सिरिलिक)](../sr/README.md) | [स्लोवाक](../sk/README.md) | [स्लोवेनियाई](../sl/README.md) | [स्पैनिश](../es/README.md) | [स्वाहिली](../sw/README.md) | [स्वीडिश](../sv/README.md) | [टैगलॉग (फ़िलिपीनो)](../tl/README.md) | [तमिल](../ta/README.md) | [तेलुगु](../te/README.md) | [थाई](../th/README.md) | [तुर्की](../tr/README.md) | [यूक्रेनी](../uk/README.md) | [उर्दू](../ur/README.md) | [वियतनामी](../vi/README.md)

> **स्थानीय रूप से क्लोन करना पसंद है?**
>
> इस रिपॉज़िटरी में 50 से अधिक भाषाओं के अनुवाद शामिल हैं, जिससे डाउनलोड का आकार काफ़ी बढ़ जाता है। अनुवादों के बिना क्लोन करने के लिए sparse checkout का उपयोग करें:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> इससे आपको पाठ्यक्रम पूरा करने के लिए ज़रूरी सब कुछ मिलता है और डाउनलोड भी बहुत तेज़ होता है।
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 आज azd में नया क्या है

> **नमूना सत्यापन आधाररेखा (2026-12-10):** नवीनतम स्थिर कोर रिलीज़ है
> [azd 1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
> इस रिलीज़ में पर्यावरण प्रतिस्थापन को बदला गया है, ताकि उद्धरण चिह्न, बैकस्लैश,
> और Bicep में नई पंक्तियाँ/Terraform पैरामीटर सुरक्षित रहें। मौजूदा पाइपलाइनों को फिर से चलाना चाहिए
> `azd pipeline config` और जनरेट हुए बदलावों की समीक्षा करनी चाहिए। नया
> `azd infra generate` एक्सटेंशन-प्रदाता समर्थन अभी भी **पूर्वावलोकन में है**.
> देखें [नमूना सत्यापन रिकॉर्ड](examples/VALIDATION.md) यह जानने के लिए कि वास्तव में क्या
> जाँचा गया है; रिलीज़ की समीक्षा सफल क्लाउड डिप्लॉयमेंट का प्रमाण नहीं है।

### दिसंबर के नमूना जाँचों का आपके सीखने के लिए क्या अर्थ है

शुरुआत करें [चार स्थानीय एप्लिकेशन नमूनों](examples/README.md)से, जिनके पास
दिनांकित Azure-आधारित सत्यापन प्रमाण हैं। रिटेल इन्वेंटरी और एम्बेडिंग कॉल भी
सफल रहीं, लेकिन संपूर्ण बहु-क्षेत्रीय रिटेल डिप्लॉयमेंट अभी भी अवरुद्ध है;
इसके कंटेनर केवल प्लेसहोल्डर हैं, काम करने वाला मल्टी-एजेंट एप्लिकेशन नहीं।

पूरा Bookworm [डेव-कंटेनर इमेज](docs/chapter-01-foundation/dev-containers.md)
बनता है। सत्यापन नेटवर्क पर डिफ़ॉल्ट post-create प्रक्रिया में सार्वजनिक PyPI TLS विफलताएँ आईं;
प्रमाणपत्र-सत्यापित मिरर स्पष्ट रूप से बताने पर सेटअप पूरा हुआ। दस पिन किए गए
बाहरी रिपॉज़िटरी में, 20 में से 11 कंपोनेंट बिल्ड/टेस्ट जाँचें पूरी हुईं और नौ
अभी भी अवरुद्ध हैं। ये नतीजे बाहरी Azure डिप्लॉयमेंट को प्रमाणित नहीं करते।
इस्तेमाल करें [अध्ययन गाइड](resources/study-guide.md) अभ्यास के रास्ते के लिए और
[सत्यापन रिकॉर्ड](examples/VALIDATION.md) सटीक प्रमाण और सीमाओं के लिए।

> 📌 **Foundry की GA अपडेट (2026-11-09):** यह **`microsoft.foundry` 1.0 बंडल अब आम तौर पर उपलब्ध है**, की घोषणा [5 नवंबर, 2026 को](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)पर की गई। इसका उपयोग करें **`azd >= 1.37.0`** और इसे इंस्टॉल करें `azd ext install microsoft.foundry`। देखें [होस्टेड-एजेंट निर्देशिका](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) सेटअप, स्थानीय परीक्षण और डिप्लॉयमेंट के लिए। यह अपडेट प्रकाशित मार्गदर्शन पर आधारित है, लाइव Azure डिप्लॉयमेंट पर नहीं; बंडल का GA होना हर वैकल्पिक सुविधा, एक्सटेंशन या SDK को आम तौर पर उपलब्ध नहीं बनाता।

Azure Developer CLI, समर्थित होस्ट, टेम्पलेट और एक्सटेंशन के माध्यम से वेब ऐप, API और AI एजेंट समेत कई तरह के एप्लिकेशन को समर्थन देता है।

आपके लिए इसका मतलब यह है:

- **Foundry डेवलपमेंट के लिए GA बंडल.** `microsoft.foundry` एजेंट, प्रोजेक्ट और Agent Inspector समेत सात मुख्य एक्सटेंशन इंस्टॉल करता है। एजेंट कोड और डिप्लॉयमेंट सेटिंग्स एक साथ रहती हैं `azure.yaml`.
- **पहले स्थानीय रूप से परीक्षण करें, फिर अपना कोड डिप्लॉय करें.** इस्तेमाल करें `azd ai agent init --deploy-mode code`, `azd provision`, और `azd ai agent run` स्थानीय अनुरोधों और प्रतिक्रियाओं की जाँच करने के लिए। फिर इस्तेमाल करें `azd deploy` Foundry में रिमोट बिल्ड के लिए, बिना स्थानीय कंटेनर बिल्ड के।
- **गुणवत्ता को अलग से मापें.** इंस्टॉल करें **`azure.ai.evaluations`** इसके लिए `azd ai eval generate`, `init`, और `run start`; यह बंडल में शामिल नहीं है। समीक्षा किए गए डेटासेट और रूब्रिक अपने कोड के साथ रखें। पुराने प्रोजेक्ट को यह मार्गदर्शिका अपनानी चाहिए: [मूल्यांकन और अनुकूलन माइग्रेशन गाइड](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **CI में कॉन्फ़िगरेशन का फिर से उपयोग करें/CD.** सफल होने के बाद `azd up`, एक पाइपलाइन कॉन्फ़िगर करें `azd pipeline config`। रनर पर बंडल इंस्टॉल करें और जनरेट की गई प्रमाणीकरण तथा पर्यावरण सेटिंग्स को बनाए रखें।
- **रोज़मर्रा के काम और आसान.** हालिया रिलीज़ ने `azd init` आइडेम्पोटेंट (सुरक्षित रूप से फिर चलाने योग्य)बनाया, `azd auth login` पुराने टोकन अपने-आप साफ़ किए, और एक उपयोगकर्ता-अनुकूल `azd tool` पहली बार सेटअप करने का संकेत जोड़ा।
- **मुख्य वर्कफ़्लो नहीं बदला है.** चाहे आप todo ऐप, माइक्रोसर्विस या मल्टी-एजेंट AI समाधान डिप्लॉय कर रहे हों, कमांड वही हैं।

> **Aspire उपयोगकर्ताओं के लिए सूचना:** Microsoft अब इस उत्पाद को केवल **Aspire** ((पहले ".NET Aspire"))कहता है। azd का Aspire समर्थन पहले जैसा ही है—केवल नाम बदला है।

यदि आपने पहले azd का उपयोग किया है, तो AI समर्थन इसका स्वाभाविक विस्तार है—कोई अलग टूल या उन्नत ट्रैक नहीं। यदि आप नए सिरे से शुरुआत कर रहे हैं, तो आप एक ऐसा वर्कफ़्लो सीखेंगे जो हर चीज़ के लिए काम करता है।

---

## 🚀 Azure Developer CLI क्या है (azd)?

**Azure Developer CLI (azd)** डेवलपर-अनुकूल कमांड-लाइन टूल है, जो Azure पर एप्लिकेशन डिप्लॉय करना आसान बनाता है। दर्जनों Azure संसाधनों को हाथ से बनाने और जोड़ने के बजाय, आप एक ही कमांड से पूरे एप्लिकेशन डिप्लॉय कर सकते हैं।

### का जादू `azd up`

```bash
# This single command does everything:
# ✅ Creates all Azure resources  
# ✅ Configures networking and security
# ✅ Builds your application code
# ✅ Deploys to Azure
# ✅ Gives you a working URL
azd up
```

टेम्पलेट एप्लिकेशन और इन्फ्रास्ट्रक्चर कॉन्फ़िगरेशन प्रदान करता है। सफल डिप्लॉयमेंट के लिए अब भी समर्थित सेवाएँ/मॉडल, पर्याप्त कोटा और अनुमतियाँ, सही इनपुट और डिप्लॉय किए गए एप्लिकेशन का सत्यापन आवश्यक हैं। `azd up` किसी टेम्पलेट को अपने-आप सुरक्षित, अनुपालन-अनुकूल या उत्पादन के लिए तैयार नहीं बनाता।

---

## ❓ Azure Developer CLI और Azure CLI में क्या अंतर है?

शुरुआती लोग सबसे आम तौर पर यही सवाल पूछते हैं। इसका आसान जवाब यह है:

| विशेषता | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| **उद्देश्य** | अलग-अलग Azure संसाधनों का प्रबंधन करें | पूरे एप्लिकेशन डिप्लॉय करें |
| **नज़रिए** | इन्फ्रास्ट्रक्चर-केंद्रित | एप्लिकेशन-केंद्रित |
| **उदाहरण** | `az webapp create --name myapp...` | `azd up` |
| **सीखने में आसानी** | Azure सेवाओं की जानकारी ज़रूरी | बस अपने ऐप की जानकारी काफ़ी है |
| **सबसे उपयुक्त** | DevOps, इन्फ्रास्ट्रक्चर | डेवलपर, प्रोटोटाइपिंग |

### सरल उपमा

- **Azure CLI** घर बनाने के सारे औज़ार—हथौड़े, आरी, कीलें—होने जैसा है। आप कुछ भी बना सकते हैं, लेकिन आपको निर्माण का ज्ञान होना चाहिए।
- **Azure Developer CLI** ठेकेदार रखने जैसा है—आप बताते हैं कि आपको क्या चाहिए और वे निर्माण का काम संभालते हैं।

### किसका उपयोग कब करें

| परिदृश्य | इसका उपयोग करें |
|----------|----------|
| "मैं अपना वेब ऐप जल्दी डिप्लॉय करना चाहता हूँ" | `azd up` |
| "मुझे केवल एक स्टोरेज अकाउंट बनाना है" | `az storage account create` |
| "मैं एक संपूर्ण AI एप्लिकेशन बना रहा हूँ" | `azd init --template azure-search-openai-demo` |
| "मुझे किसी खास Azure संसाधन की समस्या दूर करनी है" | `az resource show` |
| "मैं अपने कॉन्फ़िगर किए गए प्रोडक्शन वातावरण में डिप्लॉय करना चाहता हूँ" | इससे पहले कॉन्फ़िगरेशन, पहुँच, लागत और संचालन संबंधी जाँचों की समीक्षा करें `azd up --environment production` |

### ये साथ मिलकर काम करते हैं!

AZD और Azure CLI का प्रमाणीकरण और कॉन्फ़िगरेशन अलग-अलग है। AZD के लिए उपयोग करें `azd auth login` और `az login` जब किसी हुक या डायग्नोस्टिक कमांड को स्पष्ट रूप से Azure CLI की ज़रूरत हो। आप दोनों का उपयोग कर सकते हैं:
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 Awesome AZD में टेम्पलेट खोजें

शुरुआत से बनाने की ज़रूरत नहीं! **Awesome AZD** तुरंत डिप्लॉय करने के लिए तैयार टेम्पलेटों का समुदाय-संग्रह है:

| संसाधन | विवरण |
|----------|-------------|
| 🔗 [**Awesome AZD गैलरी**](https://azure.github.io/awesome-azd/) | एक-क्लिक डिप्लॉयमेंट के साथ 200 से अधिक टेम्पलेट देखें |
| 🔗 [**टेम्पलेट सबमिट करें**](https://github.com/Azure/awesome-azd/issues) | समुदाय में अपना टेम्पलेट योगदान करें |
| 🔗 [**GitHub रिपॉज़िटरी**](https://github.com/Azure/awesome-azd) | स्टार करें और स्रोत देखें |

### Awesome AZD के लोकप्रिय AI टेम्पलेट

हर टेम्पलेट को उसकी अपनी खाली डायरेक्टरी में चुनें; नीचे दिए गए कमांड विकल्प हैं। अंत में दिया गया `.` उस डायरेक्टरी को इनिशियलाइज़ करता है।

```bash
# RAG Chat with Microsoft Foundry Models + AI Search
azd init --template azure-search-openai-demo .

# Quick AI Chat Application
azd init --template openai-chat-app-quickstart .

# AI Agents with Foundry Agents
azd init --template get-started-with-ai-agents .
```

---

## 🎯 3 चरणों में शुरुआत करें

शुरू करने से पहले, सुनिश्चित करें कि आपका कंप्यूटर उस टेम्पलेट के लिए तैयार है जिसे आप डिप्लॉय करना चाहते हैं:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

अगर ज़रूरी जाँच में से कोई विफल हो, तो पहले उसे ठीक करें और फिर त्वरित शुरुआत जारी रखें।

### चरण 1: AZD इंस्टॉल करें (2 मिनट)

**Windows:**
```powershell
winget install microsoft.azd
```

**macOS:**
```bash
brew tap azure/azd && brew install azd
```

**Linux:**
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

### चरण 2: AZD के लिए प्रमाणीकरण करें

```bash
# Optional if you plan to use Azure CLI commands directly in this course
az login

# Required for AZD workflows
azd auth login
```

अगर आपको यक़ीन नहीं है कि किसकी ज़रूरत है, तो पूरा सेटअप क्रम यहाँ देखें: [इंस्टॉलेशन और सेटअप](docs/chapter-01-foundation/installation.md#authentication-setup).

### चरण 3: अपना पहला ऐप डिप्लॉय करें

```bash
# From a checkout of this repository; Docker must be running
cd examples/container-app/simple-flask-api

# Review and create the sample's resources
azd up

# Verify the deployed application
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

अपेक्षित परिणाम: HTTP 200 के साथ `"status": "healthy"`। डिप्लॉयमेंट पूरा होने का संदेश
अकेले इस बात का प्रमाण नहीं है कि एप्लिकेशन काम करता है। पुराना `todo-nodejs-mongo`
टेम्पलेट संग्रहित कर दिया गया है; इस क्विक स्टार्ट के लिए अनुरक्षित स्थानीय सैंपल का उपयोग करें।

### सफ़ाई करें (भूलें नहीं!)

```bash
# Review the resources before confirming their removal
azd down
```

चुनी हुई सैंपल डायरेक्टरी से सफ़ाई चलाएँ और पुष्टि करने से पहले सटीक एनवायरनमेंट
और रिसोर्स ग्रुप की समीक्षा करें। Azure में हटाए जाने की पुष्टि करें; हटाने का अनुरोध
जमा करना, हटाने की प्रक्रिया पूरी होना नहीं है। दोबारा इस्तेमाल किए गए Foundry संसाधनों और retail ARM
डिप्लॉयमेंट की अपनी [सफ़ाई-समीक्षा आवश्यक है](examples/README.md#cleanup).
क्रेडेंशियल, निजी अकाउंट/रिसोर्स आइडेंटिफ़ायर और एनवायरनमेंट डंप को
कमिट, इश्यू और पुल रिक्वेस्ट में शामिल न करें।

---

## 📚 इस कोर्स का उपयोग कैसे करें

यह कोर्स **चरणबद्ध सीखने** के लिए बनाया गया है - जहाँ आप सहज हों वहाँ से शुरू करें और धीरे-धीरे आगे बढ़ें:

| आपका अनुभव | यहाँ से शुरू करें |
|-----------------|------------|
| **Azure में बिल्कुल नए हैं** | [अध्याय 1: आधार](#-chapter-1-foundation--quick-start) |
| **Azure जानते हैं, AZD नए हैं** | [अध्याय 1: आधार](#-chapter-1-foundation--quick-start) |
| **AI ऐप डिप्लॉय करना चाहते हैं** | [अध्याय 2: AI-प्रथम विकास](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| **हाथों से अभ्यास करना चाहते हैं** | [🎓 इंटरैक्टिव वर्कशॉप](workshop/README.md) - 3-4 घंटे की मार्गदर्शित लैब |
| **प्रोडक्शन पैटर्न चाहिए** | [अध्याय 8: प्रोडक्शन और एंटरप्राइज़](#-chapter-8-production--enterprise-patterns) |

### त्वरित सेटअप

1. **इस रिपॉज़िटरी का फ़ोर्क बनाएँ**: [![GitHub फ़ोर्क](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. **इसे क्लोन करें**: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. **सहायता पाएँ**: [Azure Discord कम्युनिटी](https://discord.com/invite/ByRwuEEgH4)

> **स्थानीय रूप से क्लोन करना पसंद है?**

> इस रिपॉज़िटरी में 50 से अधिक भाषाओं के अनुवाद शामिल हैं, जिससे डाउनलोड का आकार काफ़ी बढ़ जाता है। अनुवादों के बिना क्लोन करने के लिए sparse checkout का उपयोग करें:
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> इससे आपको कोर्स पूरा करने के लिए ज़रूरी सभी चीज़ें मिलेंगी और डाउनलोड भी बहुत तेज़ होगा।


## कोर्स का अवलोकन

Azure Developer CLI में महारत हासिल करें (azd) के ज़रिए, प्रगतिशील सीखने के लिए तैयार किए गए व्यवस्थित अध्यायों में। **Microsoft Foundry एकीकरण के साथ AI एप्लिकेशन डिप्लॉयमेंट पर विशेष ध्यान.**

### आधुनिक डेवलपरों के लिए यह कोर्स क्यों ज़रूरी है

AI वर्कलोड डिप्लॉय करने वाले डेवलपरों को अक्सर इन विषयों पर मार्गदर्शन चाहिए:
- जटिल बहु-सेवा AI आर्किटेक्चर
- प्रोडक्शन AI डिप्लॉयमेंट की सर्वोत्तम प्रक्रियाएँ  
- Azure AI सेवा का एकीकरण और कॉन्फ़िगरेशन
- AI वर्कलोड के लिए लागत अनुकूलन
- AI-विशिष्ट डिप्लॉयमेंट समस्याओं का निवारण

### सीखने के उद्देश्य

इस व्यवस्थित कोर्स को पूरा करने पर आप:
- **AZD की बुनियादी बातों में महारत हासिल करेंगे**: मुख्य अवधारणाएँ, इंस्टॉलेशन और कॉन्फ़िगरेशन
- **AI एप्लिकेशन डिप्लॉय करेंगे**: Microsoft Foundry सेवाओं के साथ AZD का उपयोग करेंगे
- **कोड के रूप में इन्फ़्रास्ट्रक्चर लागू करेंगे**: Bicep टेम्पलेट से Azure संसाधनों का प्रबंधन करेंगे
- **डिप्लॉयमेंट की समस्याओं का निवारण करेंगे**: आम समस्याएँ हल करेंगे और डीबग करेंगे
- **प्रोडक्शन के लिए अनुकूलित करेंगे**: सुरक्षा, स्केलिंग, मॉनिटरिंग और लागत प्रबंधन
- **मल्टी-एजेंट समाधान बनाएँगे**: जटिल AI आर्किटेक्चर डिप्लॉय करेंगे

## शुरू करने से पहले: अकाउंट, पहुँच और मान्यताएँ

अध्याय 1 शुरू करने से पहले सुनिश्चित करें कि निम्नलिखित तैयार है। इस गाइड में आगे दिए गए इंस्टॉलेशन चरण मानते हैं कि ये बुनियादी चीज़ें पहले से पूरी हैं।

- **Azure सब्सक्रिप्शन**: आप काम का मौजूदा सब्सक्रिप्शन या अपना अकाउंट इस्तेमाल कर सकते हैं, या शुरुआत करने के लिए [निःशुल्क ट्रायल](https://aka.ms/azurefreetrial) बना सकते हैं।
- **Azure संसाधन बनाने की अनुमति**: अधिकांश अभ्यासों के लिए, आपके पास कम से कम **Contributor** पहुँच, लक्षित सब्सक्रिप्शन या रिसोर्स ग्रुप पर होनी चाहिए। कुछ अध्यायों में यह भी माना जा सकता है कि आप रिसोर्स ग्रुप, प्रबंधित पहचान और RBAC असाइनमेंट बना सकते हैं।
- [**GitHub अकाउंट**](https://github.com): यह रिपॉज़िटरी का फ़ोर्क बनाने, अपने बदलावों पर नज़र रखने और वर्कशॉप के लिए GitHub Codespaces इस्तेमाल करने में काम आता है।
- **टेम्पलेट रनटाइम की पूर्व-आवश्यकताएँ**: कुछ टेम्पलेट के लिए Node.js, Python, Java या Docker जैसे स्थानीय टूल चाहिए। शुरू करने से पहले सेटअप वैलिडेटर चलाएँ, ताकि अनुपलब्ध टूल का पता जल्दी चल सके।
- **टर्मिनल का बुनियादी परिचय**: आपको विशेषज्ञ होने की ज़रूरत नहीं है, लेकिन आपको ऐसे कमांड चलाने में सहज होना चाहिए, जैसे `git clone`, `azd auth login`, और `azd up`.

> **एंटरप्राइज़ सब्सक्रिप्शन में काम करना?**
> यदि आपके Azure एनवायरनमेंट का प्रबंधन कोई एडमिनिस्ट्रेटर करता है, तो पहले से पुष्टि कर लें कि आप उस सब्सक्रिप्शन या रिसोर्स ग्रुप में संसाधन डिप्लॉय कर सकते हैं जिसका उपयोग करने की आपकी योजना है। यदि नहीं, तो शुरू करने से पहले सैंडबॉक्स सब्सक्रिप्शन या Contributor पहुँच माँगें।

> **Azure में नए हैं?**
> यहाँ अपने Azure ट्रायल या पे-एज़-यू-गो सब्सक्रिप्शन से शुरुआत करें https://aka.ms/azurefreetrial ताकि आप टेनेंट-स्तर की मंज़ूरी का इंतज़ार किए बिना शुरू से अंत तक अभ्यास पूरे कर सकें।

## 🗺️ कोर्स का नक्शा: अध्याय के अनुसार त्वरित नेविगेशन

हर अध्याय में सीखने के उद्देश्यों, क्विक स्टार्ट और अभ्यासों वाला एक समर्पित README है:

| अध्याय | विषय | पाठ | अवधि | जटिलता |
|---------|-------|---------|----------|------------|
| **[अध्याय 1: आधार](docs/chapter-01-foundation/README.md)** | शुरुआत करें | [AZD की बुनियादी बातें](docs/chapter-01-foundation/azd-basics.md) &#124; [इंस्टॉलेशन](docs/chapter-01-foundation/installation.md) &#124; [पहला प्रोजेक्ट](docs/chapter-01-foundation/first-project.md) | 30-45 मिनट | ⭐ |
| **[अध्याय 2: AI विकास](docs/chapter-02-ai-development/README.md)** | AI-प्रथम ऐप | [Foundry एकीकरण](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [AI एजेंट](docs/chapter-02-ai-development/agents.md) &#124; [मॉडल डिप्लॉयमेंट](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [वर्कशॉप](docs/chapter-02-ai-development/ai-workshop-lab.md) | 1-2 घंटे | ⭐⭐ |
| **[अध्याय 3: कॉन्फ़िगरेशन](docs/chapter-03-configuration/README.md)** | प्रमाणीकरण और सुरक्षा | [कॉन्फ़िगरेशन](docs/chapter-03-configuration/configuration.md) &#124; [प्रमाणीकरण और सुरक्षा](docs/chapter-03-configuration/authsecurity.md) | 45-60 मिनट | ⭐⭐ |
| **[अध्याय 4: इन्फ़्रास्ट्रक्चर](docs/chapter-04-infrastructure/README.md)** | IaC और डिप्लॉयमेंट | [डिप्लॉयमेंट गाइड](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [प्रोविज़निंग](docs/chapter-04-infrastructure/provisioning.md) | 1-1.5 घंटे | ⭐⭐⭐ |
| **[अध्याय 5: मल्टी-एजेंट](docs/chapter-05-multi-agent/README.md)** | AI एजेंट समाधान | [रिटेल परिदृश्य](examples/retail-scenario.md) &#124; [समन्वय पैटर्न](docs/chapter-06-pre-deployment/coordination-patterns.md) | 2-3 घंटे | ⭐⭐⭐⭐ |
| **[अध्याय 6: डिप्लॉयमेंट से पहले](docs/chapter-06-pre-deployment/README.md)** | योजना और वैलिडेशन | [प्रीफ़्लाइट जाँच](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [क्षमता की योजना](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [SKU का चयन](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [App Insights](docs/chapter-06-pre-deployment/application-insights.md) | 1 घंटा | ⭐⭐ |
| **[अध्याय 7: समस्या निवारण](docs/chapter-07-troubleshooting/README.md)** | डीबग करें और ठीक करें | [आम समस्याएँ](docs/chapter-07-troubleshooting/common-issues.md) &#124; [डीबगिंग](docs/chapter-07-troubleshooting/debugging.md) &#124; [AI की समस्याएँ](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | 1-1.5 घंटे | ⭐⭐ |
| **[अध्याय 8: प्रोडक्शन](docs/chapter-08-production/README.md)** | एंटरप्राइज़ पैटर्न | [प्रोडक्शन के तरीके](docs/chapter-08-production/production-ai-practices.md) | 2-3 घंटे | ⭐⭐⭐⭐ |
| **[🎓 वर्कशॉप](workshop/README.md)** | प्रायोगिक लैब | [परिचय](workshop/docs/instructions/0-Introduction.md) &#124; [चयन](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [वैलिडेशन](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [विश्लेषण](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [कॉन्फ़िगरेशन](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [अनुकूलन](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [हटाना](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [समापन](workshop/docs/instructions/7-Wrap-up.md) | 3-4 घंटे | ⭐⭐ |

**कोर्स की कुल अवधि:** ~10-14 घंटे | **कौशल में प्रगति:** शुरुआती → प्रोडक्शन के लिए तैयार

---

## 📚 सीखने के अध्याय

*अपने अनुभव स्तर और लक्ष्यों के आधार पर सीखने का मार्ग चुनें*

### 🚀 अध्याय 1: आधार और क्विक स्टार्ट
**पूर्व-आवश्यकताएँ**: Azure सब्सक्रिप्शन, कमांड लाइन का बुनियादी ज्ञान  
**अवधि**: 30-45 मिनट  
**जटिलता**: ⭐

#### आप क्या सीखेंगे
- Azure Developer CLI की बुनियादी बातें समझना
- अपने प्लेटफ़ॉर्म पर AZD इंस्टॉल करना
- अपना पहला सफल डिप्लॉयमेंट करना

#### सीखने के संसाधन
- **🎯 यहाँ से शुरू करें**: [Azure Developer CLI क्या है?](#-what-is-azure-developer-cli-azd)
- **📖 सिद्धांत**: [AZD की बुनियादी बातें](docs/chapter-01-foundation/azd-basics.md) - मुख्य अवधारणाएँ और शब्दावली
- **⚙सेटअप**: [इंस्टॉलेशन और सेटअप](docs/chapter-01-foundation/installation.md) - प्लेटफ़ॉर्म-विशिष्ट गाइड
- **🛠हाथों से अभ्यास**: [आपका पहला प्रोजेक्ट](docs/chapter-01-foundation/first-project.md) - चरण-दर-चरण ट्यूटोरियल
- **📋 त्वरित संदर्भ**: [कमांड की चीट शीट](resources/cheat-sheet.md)

#### व्यावहारिक अभ्यास
```bash
# Quick installation check
azd version

# From a checkout of this repository, with Docker running
cd examples/container-app/simple-flask-api
azd up
```

**💡 अध्याय का परिणाम**: AZD का उपयोग करके Azure पर एक सरल वेब एप्लिकेशन सफलतापूर्वक डिप्लॉय करना

**✅ सफलता का सत्यापन:**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd up                  # From the local Flask sample directory
azd show                # Displays deployment information
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
azd down                # Review before confirming cleanup
```

**📊 समय निवेश:** 30-45 मिनट  
**📈 इसके बाद कौशल स्तर:** बुनियादी एप्लिकेशन स्वतंत्र रूप से डिप्लॉय कर सकते हैं

---

### 🤖 अध्याय 2: AI-प्रथम विकास (AI डेवलपरों के लिए अनुशंसित)
**पूर्व-आवश्यकताएँ**: अध्याय 1 पूरा किया हुआ हो  
**अवधि**: 1-2 घंटे  
**जटिलता**: ⭐⭐

#### आप क्या सीखेंगे
- AZD के साथ Microsoft Foundry का एकीकरण
- AI-संचालित एप्लिकेशन डिप्लॉय करना
- AI सेवा कॉन्फ़िगरेशन को समझना

#### सीखने के संसाधन
- **🎯 यहाँ से शुरू करें**: [Microsoft Foundry का एकीकरण](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 AI एजेंट**: [AI एजेंट गाइड](docs/chapter-02-ai-development/agents.md) - AZD से बुद्धिमान एजेंट डिप्लॉय करें
- **📖 पैटर्न**: [AI मॉडल डिप्लॉयमेंट](docs/chapter-02-ai-development/ai-model-deployment.md) - AI मॉडल डिप्लॉय और प्रबंधित करें
- **🛠वर्कशॉप**: [AI वर्कशॉप लैब](docs/chapter-02-ai-development/ai-workshop-lab.md) - अपने AI समाधानों को AZD के लिए तैयार करें
- **🎥 इंटरैक्टिव गाइड**: [वर्कशॉप सामग्री](workshop/README.md) - MkDocs के साथ ब्राउज़र-आधारित सीखना * DevContainer एनवायरनमेंट
- **📋 टेम्पलेट**: [Microsoft Foundry टेम्पलेट](#featured-microsoft-foundry-templates)
- **📝 उदाहरण**: [AZD डिप्लॉयमेंट के उदाहरण](examples/README.md)

#### व्यावहारिक अभ्यास
```bash
# Deploy your first AI application
azd init --template azure-search-openai-demo .
azd up

# Try additional AI templates
azd init --template openai-chat-app-quickstart .
azd init --template agent-openai-python-prompty .
```

**💡 अध्याय का परिणाम**: RAG क्षमताओं वाला AI-संचालित चैट एप्लिकेशन डिप्लॉय और कॉन्फ़िगर करना

**✅ सफलता का सत्यापन:**
```bash
# After Chapter 2, you should be able to:
azd init --template azure-search-openai-demo .
azd up
# Test the AI chat interface
# Ask questions and get AI-powered responses with sources
# Verify search integration works
azd monitor  # Check Application Insights shows telemetry
azd down --force --purge
```

**📊 समय निवेश:** 1-2 घंटे  
**📈 इसके बाद कौशल स्तर:** AI लर्निंग एप्लिकेशन डिप्लॉय कर सकते हैं और प्रोडक्शन के लिए तैयार होने की अतिरिक्त ज़रूरतें पहचान सकते हैं
**💰 लागत की जानकारी:** समझें $80-150/महीने की डेवलपमेंट लागत, $300-3500/महीने की प्रोडक्शन लागत

#### 💰 AI डिप्लॉयमेंट की लागत पर विचार

**डेवलपमेंट एनवायरनमेंट (अनुमानित $80-150/महीना):**
- Microsoft Foundry मॉडल (जितना इस्तेमाल, उतना भुगतान): $0-50/महीना (टोकन उपयोग के आधार पर)
- AI Search (बेसिक टियर): $75/महीना
- Container Apps (कंज़म्प्शन): $0-20/महीना
- स्टोरेज (स्टैंडर्ड): $1-5/महीना

**प्रोडक्शन एनवायरनमेंट (अनुमानित $300-3,500+/महीना):**
- Microsoft Foundry मॉडल (निरंतर प्रदर्शन के लिए PTU): $3,000+/महीना या अधिक उपयोग पर पे-एज़-यू-गो
- AI Search (स्टैंडर्ड टियर): $250/महीना
- Container Apps (डेडिकेटेड): $50-100/महीना
- Application Insights: $5-50/महीना
- स्टोरेज (प्रीमियम): $10-50/महीना

**💡 लागत अनुकूलन के सुझाव:**
- मॉडल इन्फ़रेंस की कीमतें और अकाउंट-विशिष्ट क्रेडिट जाँचें; Azure OpenAI में सभी के लिए 50,000 टोकन की सार्वभौमिक मासिक निःशुल्क सीमा शामिल नहीं है
- चलाएँ `azd down` चुने हुए एनवायरनमेंट की समीक्षा करने के बाद, ज़रूरत न रहने पर संसाधन हटाने के लिए
- कंज़म्प्शन-आधारित बिलिंग से शुरुआत करें; PTU में तभी अपग्रेड करें जब प्रोडक्शन के लिए ज़रूरी हो
- इस्तेमाल करें `azd provision --preview` नियोजित इन्फ़्रास्ट्रक्चर की जाँच के लिए, फिर Azure Pricing Calculator से बने संसाधनों की कीमत का अनुमान लगाएँ
- ऑटो-स्केलिंग चालू करें: केवल वास्तविक उपयोग के लिए भुगतान करें

**लागत की मॉनिटरिंग:**
```bash
# Inspect planned resources (this does not calculate prices)
azd provision --preview

# Monitor actual costs in Azure Portal
az consumption budget list --resource-group <your-rg>
```

---

### ⚙️ अध्याय 3: कॉन्फ़िगरेशन और प्रमाणीकरण
**पूर्व-आवश्यकताएँ**: अध्याय 1 पूरा किया हुआ हो  
**अवधि**: 45-60 मिनट  
**जटिलता**: ⭐⭐

#### आप क्या सीखेंगे
- पर्यावरण कॉन्फ़िगरेशन और प्रबंधन
- प्रमाणीकरण और सुरक्षा के सर्वोत्तम तरीके
- संसाधनों के नामकरण और संगठन

#### सीखने के संसाधन
- **📖 कॉन्फ़िगरेशन**: [कॉन्फ़िगरेशन गाइड](docs/chapter-03-configuration/configuration.md) - पर्यावरण सेटअप
- **🔐 सुरक्षा**: [प्रमाणीकरण पैटर्न और प्रबंधित पहचान](docs/chapter-03-configuration/authsecurity.md) - प्रमाणीकरण पैटर्न
- **📝 उदाहरण**: [डेटाबेस ऐप का उदाहरण](examples/database-app/README.md) - AZD डेटाबेस उदाहरण

#### व्यावहारिक अभ्यास
- कई परिवेशों को कॉन्फ़िगर करें (डेव, स्टेजिंग, प्रोड)
- प्रबंधित पहचान प्रमाणीकरण सेट अप करें
- पर्यावरण-विशिष्ट कॉन्फ़िगरेशन लागू करें

**💡 अध्याय का निष्कर्ष**: उचित प्रमाणीकरण और सुरक्षा के साथ कई परिवेशों का प्रबंधन करें

---

### 🏗️ अध्याय 4: इंफ्रास्ट्रक्चर ऐज़ कोड और डिप्लॉयमेंट
**पूर्वापेक्षाएँ**: अध्याय 1-3 पूरे किए हों  
**अवधि**: 1-1.5 घंटे  
**जटिलता**: ⭐⭐⭐

#### आप क्या सीखेंगे
- उन्नत डिप्लॉयमेंट पैटर्न
- Bicep के साथ इंफ्रास्ट्रक्चर ऐज़ कोड
- संसाधन प्रावधान रणनीतियाँ

#### सीखने के संसाधन
- **📖 डिप्लॉयमेंट**: [डिप्लॉयमेंट गाइड](docs/chapter-04-infrastructure/deployment-guide.md) - संपूर्ण वर्कफ़्लो
- **🏗प्रावधान**: [संसाधनों का प्रावधान](docs/chapter-04-infrastructure/provisioning.md) - Azure संसाधन प्रबंधन
- **📝 उदाहरण**: [कंटेनर ऐप का उदाहरण](../../examples/container-app) - कंटेनरीकृत डिप्लॉयमेंट

#### व्यावहारिक अभ्यास
- कस्टम Bicep टेम्पलेट बनाएँ
- मल्टी-सर्विस एप्लिकेशन डिप्लॉय करें
- ब्लू-ग्रीन डिप्लॉयमेंट रणनीतियाँ लागू करें

**💡 अध्याय का निष्कर्ष**: कस्टम इंफ्रास्ट्रक्चर टेम्पलेट का उपयोग करके जटिल मल्टी-सर्विस एप्लिकेशन डिप्लॉय करें

---

### 🎯 अध्याय 5: मल्टी-एजेंट AI समाधान (उन्नत)
**पूर्वापेक्षाएँ**: अध्याय 1-2 पूरे किए हों  
**अवधि**: 2-3 घंटे  
**जटिलता**: ⭐⭐⭐⭐

#### आप क्या सीखेंगे
- मल्टी-एजेंट आर्किटेक्चर पैटर्न
- एजेंट ऑर्केस्ट्रेशन और समन्वय
- प्रोडक्शन के लिए तैयार AI डिप्लॉयमेंट

#### सीखने के संसाधन
- **🤖 प्रमुख डिज़ाइन**: [रिटेल मल्टी-एजेंट समाधान](examples/retail-scenario.md) - आर्किटेक्चर ब्लूप्रिंट, संपूर्ण एप्लिकेशन नहीं
- **🛠ARM टेम्पलेट**: [ARM टेम्पलेट पैकेज](../../examples/retail-multiagent-arm-template) - इंफ्रास्ट्रक्चर स्कैफ़ोल्ड; पूर्वापेक्षाओं और अनुपलब्ध एप्लिकेशन घटकों की समीक्षा करें
- **📖 आर्किटेक्चर**: [मल्टी-एजेंट समन्वय पैटर्न](docs/chapter-06-pre-deployment/coordination-patterns.md) - पैटर्न

#### व्यावहारिक अभ्यास
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 अध्याय का निष्कर्ष**: मल्टी-एजेंट डिज़ाइन समझें और इंफ्रास्ट्रक्चर स्कैफ़ोल्ड से आगे आवश्यक कार्यान्वयन, सत्यापन और परिचालन कार्यों की पहचान करें

---

### 🔍 अध्याय 6: डिप्लॉयमेंट-पूर्व सत्यापन और योजना
**पूर्वापेक्षाएँ**: अध्याय 4 पूरा किया हो  
**अवधि**: 1 घंटा  
**जटिलता**: ⭐⭐

#### आप क्या सीखेंगे
- क्षमता योजना और संसाधन सत्यापन
- SKU चयन रणनीतियाँ
- प्री-फ़्लाइट जाँच और ऑटोमेशन

#### सीखने के संसाधन
- **📊 योजना**: [क्षमता योजना](docs/chapter-06-pre-deployment/capacity-planning.md) - संसाधन सत्यापन
- **💰 चयन**: [SKU चयन](docs/chapter-06-pre-deployment/sku-selection.md) - किफ़ायती विकल्प
- **✅ सत्यापन**: [प्री-फ़्लाइट जाँच](docs/chapter-06-pre-deployment/preflight-checks.md) - स्वचालित स्क्रिप्ट

#### व्यावहारिक अभ्यास
- क्षमता सत्यापन स्क्रिप्ट चलाएँ
- लागत के लिए SKU चयन को अनुकूलित करें
- स्वचालित डिप्लॉयमेंट-पूर्व जाँच लागू करें

**💡 अध्याय का निष्कर्ष**: डिप्लॉयमेंट से पहले उसका सत्यापन और अनुकूलन करें

---

### 🚨 अध्याय 7: समस्या निवारण और डीबगिंग
**पूर्वापेक्षाएँ**: डिप्लॉयमेंट का कोई भी अध्याय पूरा किया हो  
**अवधि**: 1-1.5 घंटे  
**जटिलता**: ⭐⭐

#### आप क्या सीखेंगे
- व्यवस्थित डीबगिंग के तरीके
- आम समस्याएँ और समाधान
- AI-विशिष्ट समस्या निवारण

#### सीखने के संसाधन
- **🔧 आम समस्याएँ**: [आम समस्याएँ](docs/chapter-07-troubleshooting/common-issues.md) - FAQ और समाधान
- **🕵डीबगिंग**: [डीबगिंग गाइड](docs/chapter-07-troubleshooting/debugging.md) - चरण-दर-चरण रणनीतियाँ
- **🤖 AI समस्याएँ**: [AI-विशिष्ट समस्या निवारण](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - AI सेवा संबंधी समस्याएँ

#### व्यावहारिक अभ्यास
- डिप्लॉयमेंट विफलताओं का निदान करें
- प्रमाणीकरण संबंधी समस्याएँ हल करें
- AI सेवा कनेक्टिविटी डीबग करें

**💡 अध्याय का निष्कर्ष**: डिप्लॉयमेंट की आम समस्याओं का स्वतंत्र रूप से निदान और समाधान करें

---

### 🏢 अध्याय 8: प्रोडक्शन और एंटरप्राइज़ पैटर्न
**पूर्वापेक्षाएँ**: अध्याय 1-4 पूरे किए हों  
**अवधि**: 2-3 घंटे  
**जटिलता**: ⭐⭐⭐⭐

#### आप क्या सीखेंगे
- प्रोडक्शन डिप्लॉयमेंट रणनीतियाँ
- एंटरप्राइज़ सुरक्षा पैटर्न
- निगरानी और लागत अनुकूलन

#### सीखने के संसाधन
- **🏭 प्रोडक्शन**: [प्रोडक्शन AI के सर्वोत्तम तरीके](docs/chapter-08-production/production-ai-practices.md) - एंटरप्राइज़ पैटर्न
- **📝 उदाहरण**: [माइक्रोसर्विसेज़ का उदाहरण](../../examples/microservices) - जटिल आर्किटेक्चर
- **📊 निगरानी**: [Application Insights एकीकरण](docs/chapter-06-pre-deployment/application-insights.md) - निगरानी

#### व्यावहारिक अभ्यास
- एंटरप्राइज़ सुरक्षा पैटर्न लागू करें
- व्यापक निगरानी सेट अप करें
- उचित गवर्नेंस के साथ प्रोडक्शन में डिप्लॉय करें

**💡 अध्याय का निष्कर्ष**: पूर्ण प्रोडक्शन क्षमताओं वाले एंटरप्राइज़-तैयार एप्लिकेशन डिप्लॉय करें

---

## 🎓 वर्कशॉप का अवलोकन: व्यावहारिक सीखने का अनुभव

> **⚠वर्कशॉप की स्थिति: सक्रिय विकास**  
> वर्कशॉप की सामग्री अभी विकसित और परिष्कृत की जा रही है। मुख्य मॉड्यूल काम कर रहे हैं, लेकिन कुछ उन्नत अनुभाग अधूरे हैं। हम पूरी सामग्री तैयार करने के लिए सक्रिय रूप से काम कर रहे हैं। [प्रगति देखें →](workshop/README.md)

### इंटरैक्टिव वर्कशॉप सामग्री
**ब्राउज़र-आधारित टूल और निर्देशित अभ्यासों के साथ व्यापक व्यावहारिक सीख**

हमारी वर्कशॉप सामग्री एक संरचित, इंटरैक्टिव सीखने का अनुभव प्रदान करती है, जो ऊपर दिए गए अध्याय-आधारित पाठ्यक्रम का पूरक है। वर्कशॉप को स्व-गति से सीखने और प्रशिक्षक-नेतृत्व वाले सत्रों, दोनों के लिए डिज़ाइन किया गया है।

#### वर्कशॉप की सुविधाएँ
- **ब्राउज़र-आधारित इंटरफ़ेस**: खोज, कॉपी और थीम सुविधाओं वाली संपूर्ण MkDocs-संचालित वर्कशॉप
- **GitHub Codespaces एकीकरण**: एक क्लिक में डेवलपमेंट परिवेश सेटअप
- **संरचित शिक्षण पथ**: 8 मॉड्यूल के निर्देशित अभ्यास (कुल 3-4 घंटे)
- **क्रमिक कार्यप्रणाली**: परिचय → चयन → सत्यापन → विश्लेषण → कॉन्फ़िगरेशन → अनुकूलन → हटाना → समापन
- **इंटरैक्टिव DevContainer परिवेश**: पहले से कॉन्फ़िगर किए गए टूल और निर्भरताएँ

#### वर्कशॉप मॉड्यूल संरचना
वर्कशॉप में **8 मॉड्यूल की क्रमिक कार्यप्रणाली** का अनुसरण किया जाता है, जो आपको खोज से लेकर डिप्लॉयमेंट में महारत तक ले जाती है:

| मॉड्यूल | विषय | आप क्या करेंगे | अवधि |
|--------|-------|----------------|----------|
| **0. परिचय** | वर्कशॉप का अवलोकन | सीखने के उद्देश्यों, पूर्वापेक्षाओं और वर्कशॉप की संरचना को समझें | 15 मिनट |
| **1. चयन** | टेम्पलेट की खोज | AZD टेम्पलेट देखें और अपने परिदृश्य के लिए सही AI टेम्पलेट चुनें | 20 मिनट |
| **2. सत्यापन** | डिप्लॉय और सत्यापित करें | टेम्पलेट को डिप्लॉय करें `azd up` और सत्यापित करें कि इंफ्रास्ट्रक्चर सही ढंग से काम करता है | 30 मिनट |
| **3. विश्लेषण** | संरचना समझें | टेम्पलेट आर्किटेक्चर, Bicep फ़ाइलों और कोड संगठन को देखने के लिए GitHub Copilot का उपयोग करें | 30 मिनट |
| **4. कॉन्फ़िगरेशन** | azure.yaml का गहन अध्ययन | महारत हासिल करें `azure.yaml` कॉन्फ़िगरेशन, लाइफ़साइकल हुक और पर्यावरण चर में | 30 मिनट |
| **5. अनुकूलन** | इसे अपने अनुसार बनाएँ | AI Search, ट्रेसिंग और मूल्यांकन सक्षम करें तथा अपने परिदृश्य के अनुसार अनुकूलित करें | 45 मिनट |
| **6. हटाना** | साफ़-सफ़ाई | संसाधनों का सुरक्षित रूप से प्रावधान हटाएँ `azd down --purge` | 15 मिनट |
| **7. समापन** | अगले कदम | उपलब्धियों और मुख्य अवधारणाओं की समीक्षा करें और अपनी सीखने की यात्रा जारी रखें | 15 मिनट |

**वर्कशॉप का प्रवाह:**
```
Introduction → Selection → Validation → Deconstruction → Configuration → Customization → Teardown → Wrap-up
     ↓            ↓           ↓              ↓               ↓              ↓            ↓           ↓
  Overview    Find the     Deploy &      Explore        Master         Customize     Clean up    Review &
             right        verify        code &        azure.yaml      for your      resources   next steps
             template                   structure                     scenario
```

#### वर्कशॉप शुरू करना
```bash
# Option 1: GitHub Codespaces (Recommended)
# Click "Code" → "Create codespace on main" in the repository

# Option 2: Local Development
git clone https://github.com/microsoft/azd-for-beginners.git
cd azd-for-beginners/workshop
# Follow the setup instructions in workshop/README.md
```

#### वर्कशॉप के सीखने के परिणाम
वर्कशॉप पूरी करने पर, प्रतिभागी ये कर सकेंगे:
- **प्रोडक्शन AI एप्लिकेशन डिप्लॉय करें**: Microsoft Foundry सेवाओं के साथ AZD का उपयोग करें
- **मल्टी-एजेंट आर्किटेक्चर में महारत हासिल करें**: समन्वित AI एजेंट समाधान लागू करें
- **सुरक्षा के सर्वोत्तम तरीके लागू करें**: प्रमाणीकरण और एक्सेस कंट्रोल कॉन्फ़िगर करें
- **स्केल के लिए अनुकूलित करें**: किफ़ायती और उच्च-प्रदर्शन वाले डिप्लॉयमेंट डिज़ाइन करें
- **डिप्लॉयमेंट की समस्याओं का निवारण करें**: आम समस्याओं को स्वतंत्र रूप से हल करें

#### वर्कशॉप संसाधन
- **🎥 इंटरैक्टिव गाइड**: [वर्कशॉप सामग्री](workshop/README.md) - ब्राउज़र-आधारित सीखने का परिवेश
- **📋 मॉड्यूल-दर-मॉड्यूल निर्देश**:
  - [0. परिचय](workshop/docs/instructions/0-Introduction.md) - वर्कशॉप का अवलोकन और उद्देश्य
  - [1. चयन](workshop/docs/instructions/1-Select-AI-Template.md) - AI टेम्पलेट खोजें और चुनें
  - [2. सत्यापन](workshop/docs/instructions/2-Validate-AI-Template.md) - टेम्पलेट डिप्लॉय और सत्यापित करें
  - [3. विश्लेषण](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - टेम्पलेट आर्किटेक्चर देखें
  - [4. कॉन्फ़िगरेशन](workshop/docs/instructions/4-Configure-AI-Template.md) - azure.yaml में महारत हासिल करें
  - [5. अनुकूलन](workshop/docs/instructions/5-Customize-AI-Template.md) - अपने परिदृश्य के अनुसार अनुकूलित करें
  - [6. हटाना](workshop/docs/instructions/6-Teardown-Infrastructure.md) - संसाधनों को साफ़ करें
  - [7. समापन](workshop/docs/instructions/7-Wrap-up.md) - समीक्षा और अगले कदम
- **🛠AI वर्कशॉप लैब**: [AI वर्कशॉप लैब](docs/chapter-02-ai-development/ai-workshop-lab.md) - AI-केंद्रित अभ्यास
- **💡 त्वरित शुरुआत**: [वर्कशॉप सेटअप गाइड](workshop/README.md#browser-based-guide) - परिवेश कॉन्फ़िगरेशन

**इनके लिए उपयुक्त**: कॉर्पोरेट प्रशिक्षण, विश्वविद्यालय पाठ्यक्रम, स्व-गति से सीखने और डेवलपर बूटकैंप के लिए।

---

## गहन अध्ययन: AZD की क्षमताएँ

बुनियादी बातों के अलावा, AZD प्रोडक्शन डिप्लॉयमेंट के लिए शक्तिशाली सुविधाएँ प्रदान करता है:

- **टेम्पलेट-आधारित डिप्लॉयमेंट** - आम एप्लिकेशन पैटर्न के लिए पहले से बने टेम्पलेट का उपयोग करें
- **इंफ्रास्ट्रक्चर ऐज़ कोड** - Bicep या Terraform का उपयोग करके Azure संसाधनों का प्रबंधन करें  
- **एकीकृत वर्कफ़्लो** - एप्लिकेशन का सहजता से प्रावधान करें, डिप्लॉय करें और निगरानी करें
- **डेवलपर-अनुकूल** - डेवलपर की उत्पादकता और अनुभव को बेहतर बनाने के लिए अनुकूलित

### **AZD + Microsoft Foundry: AI डिप्लॉयमेंट के लिए बेहतरीन**

**AI समाधानों के लिए AZD क्यों?** AZD उन प्रमुख चुनौतियों का समाधान करता है जिनका AI डेवलपर सामना करते हैं:

- **AI-तैयार टेम्पलेट** - Microsoft Foundry Models, Azure AI Services और ML वर्कलोड के लिए पहले से कॉन्फ़िगर किए गए टेम्पलेट
- **सुरक्षित AI डिप्लॉयमेंट** - AI सेवाओं, API कुंजियों और मॉडल एंडपॉइंट के लिए अंतर्निहित सुरक्षा पैटर्न  
- **प्रोडक्शन AI पैटर्न** - स्केलेबल और किफ़ायती AI एप्लिकेशन डिप्लॉयमेंट के लिए सर्वोत्तम तरीके
- **एंड-टू-एंड AI वर्कफ़्लो** - मॉडल डेवलपमेंट से लेकर उचित निगरानी के साथ प्रोडक्शन डिप्लॉयमेंट तक
- **लागत अनुकूलन** - AI वर्कलोड के लिए संसाधनों का स्मार्ट आवंटन और स्केलिंग रणनीतियाँ
- **Microsoft Foundry एकीकरण** - Microsoft Foundry मॉडल कैटलॉग और एंडपॉइंट से सहज कनेक्शन

---

## टेम्पलेट और उदाहरण लाइब्रेरी

### विशेष: Microsoft Foundry टेम्पलेट
**AI एप्लिकेशन डिप्लॉय कर रहे हैं, तो यहाँ से शुरू करें!**

> **ध्यान दें:** ये टेम्पलेट विभिन्न AI पैटर्न दिखाते हैं। कुछ बाहरी Azure Samples हैं, जबकि अन्य स्थानीय कार्यान्वयन हैं।

| टेम्पलेट | अध्याय | जटिलता | सेवाएँ | प्रकार |
|----------|---------|------------|----------|------|
| [**AI चैट के साथ शुरुआत करें**](https://github.com/Azure-Samples/get-started-with-ai-chat) | अध्याय 2 | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | बाहरी |
| [**AI एजेंट के साथ शुरुआत करें**](https://github.com/Azure-Samples/get-started-with-ai-agents) | अध्याय 2 | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| बाहरी |
| [**Azure Search + OpenAI डेमो**](https://github.com/Azure-Samples/azure-search-openai-demo) | अध्याय 2 | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (डिफ़ॉल्ट) + Storage | बाहरी |
| [**OpenAI Chat App क्विकस्टार्ट**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | अध्याय 2 | ⭐ | AzureOpenAI + Container Apps + Application Insights | बाहरी |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | अध्याय 5 | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | बाहरी |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | अध्याय 8 | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | बाहरी |
| [**रिटेल मल्टी-एजेंट समाधान**](examples/retail-scenario.md) | अध्याय 5 | ⭐⭐⭐⭐ | प्रस्तावित आर्किटेक्चर और इंफ्रास्ट्रक्चर स्कैफ़ोल्ड; एप्लिकेशन कार्यान्वयन आवश्यक है | **स्थानीय ब्लूप्रिंट** |

### विशेष: संपूर्ण शिक्षण परिदृश्य
**अध्यायों से जुड़े शिक्षण टेम्पलेट; प्रत्येक अपस्ट्रीम प्रोजेक्ट की स्थिति सत्यापित करें**

निम्नलिखित `todo-nodejs-mongo`, `todo-csharp-sql`, `todo-csharp-sql-swa-func`,
`todo-python-mongo-swa-func`, और `contoso-chat` रिपॉज़िटरी **संग्रहीत कर दी गई थीं**
10 दिसंबर, 2026 को जाँच के समय। नीचे दिए गए उनके लिंक ऐतिहासिक संदर्भ हैं,
डिप्लॉयमेंट के लिए अनुरक्षित सुझाव नहीं। उपयोग करें
[स्थानीय एप्लिकेशन](examples/README.md) या ऐसा सक्रिय टेम्पलेट जिसकी पूर्वापेक्षाओं की
आपने समीक्षा की हो। यहाँ किसी भी बाहरी टेम्पलेट को प्रोडक्शन के लिए प्रमाणित नहीं किया गया है।

| टेम्पलेट | सीखने का अध्याय | जटिलता | मुख्य सीख |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | अध्याय 2 | ⭐ | AI परिनियोजन के बुनियादी पैटर्न |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | अध्याय 2 | ⭐⭐ | Azure AI Search के साथ RAG कार्यान्वयन |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | अध्याय 2 | ⭐⭐ | एजेंट-समर्थित चैट और नमूने-विशिष्ट मूल्यांकन परीक्षण |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | अध्याय 5 | ⭐⭐⭐ | एजेंट फ़्रेमवर्क और फ़ंक्शन कॉलिंग |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | अध्याय 8 | ⭐⭐⭐ | एंटरप्राइज़ AI ऑर्केस्ट्रेशन |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | अध्याय 5 | ⭐⭐⭐⭐ | ग्राहक और इन्वेंटरी एजेंट के साथ बहु-एजेंट आर्किटेक्चर |

### उदाहरण के ज़रिए सीखना

> **📌 स्थानीय बनाम बाहरी उदाहरण:**  
> **स्थानीय उदाहरण** (इस रिपॉज़िटरी में) = कार्यान्वयन की स्थिति और पूर्वापेक्षाएँ जानने के लिए उदाहरण की README देखें
> **बाहरी उदाहरण** (Azure Samples) = लिंक किए गए रिपॉज़िटरी क्लोन करें

#### स्थानीय उदाहरण (उपयोग के लिए तैयार)
- [**रिटेल मल्टी-एजेंट समाधान**](examples/retail-scenario.md) - ARM इन्फ़्रास्ट्रक्चर स्कैफ़ोल्ड वाला आर्किटेक्चर ब्लूप्रिंट
  - प्रस्तावित ग्राहक और इन्वेंटरी एजेंट भूमिकाएँ
  - मॉनिटरिंग, मूल्यांकन और एप्लिकेशन कोड को लागू और सत्यापित करना आवश्यक है
  - केवल संसाधन प्रावधान करने से काम करने वाला रिटेल एप्लिकेशन नहीं बनता

#### स्थानीय उदाहरण - कंटेनर एप्लिकेशन (अध्याय 2-5)
**इस रिपॉज़िटरी में कंटेनर परिनियोजन के व्यापक उदाहरण:**
- [**कंटेनर ऐप के उदाहरण**](examples/container-app/README.md) - कंटेनरीकृत परिनियोजनों के लिए पूरी मार्गदर्शिका
  - [सरल Flask API](../../examples/container-app/simple-flask-api) - स्केल-टू-ज़ीरो सुविधा वाला बुनियादी REST API
  - [माइक्रोसर्विस आर्किटेक्चर](../../examples/container-app/microservices) - दो सेवाओं वाला शिक्षण नमूना; प्रोडक्शन के लिए अतिरिक्त सुदृढ़ीकरण आवश्यक है
  - क्विक स्टार्ट, प्रोडक्शन और उन्नत परिनियोजन पैटर्न
  - मॉनिटरिंग, सुरक्षा और लागत अनुकूलन संबंधी मार्गदर्शन

#### बाहरी उदाहरण - सरल एप्लिकेशन (अध्याय 1-2)
**पुराने संदर्भ और एक सक्रिय कंटेनर उदाहरण (उपयोग से पहले स्थिति जाँचें):**
- [सरल वेब ऐप - Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - परिनियोजन के बुनियादी पैटर्न
- [स्थिर वेबसाइट - React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - स्थिर सामग्री परिनियोजन
- [कंटेनर ऐप - Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - REST API परिनियोजन

#### बाहरी उदाहरण - डेटाबेस एकीकरण (अध्याय 3-4)  
- [डेटाबेस ऐप - C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - डेटाबेस कनेक्टिविटी पैटर्न
- [Functions + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - सर्वरलेस डेटा वर्कफ़्लो

#### बाहरी उदाहरण - उन्नत पैटर्न (अध्याय 4-8)
- [Java माइक्रोसर्विस](https://github.com/Azure-Samples/java-microservices-aca-lab) - बहु-सेवा आर्किटेक्चर
- [Container Apps Jobs](https://github.com/Azure-Samples/container-apps-jobs) - बैकग्राउंड प्रोसेसिंग  
- [एंटरप्राइज़ ML पाइपलाइन](https://github.com/Azure/mlops-v2) - MLOps संदर्भ पैटर्न; यह सीधे उपयोग के लिए तैयार AZD टेम्पलेट नहीं है

### बाहरी टेम्पलेट संग्रह
- [**आधिकारिक AZD टेम्पलेट गैलरी**](https://azure.github.io/awesome-azd/) - आधिकारिक और समुदाय-निर्मित टेम्पलेट का चुना हुआ संग्रह
- [**Azure Developer CLI टेम्पलेट**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) - Microsoft Learn टेम्पलेट दस्तावेज़
- [**उदाहरण डायरेक्टरी**](examples/README.md) - विस्तृत व्याख्याओं वाले स्थानीय शिक्षण उदाहरण

---

## 📚 सीखने के संसाधन और संदर्भ

### त्वरित संदर्भ
- [**कमांड चीट शीट**](resources/cheat-sheet.md) - अध्याय के अनुसार व्यवस्थित आवश्यक azd कमांड
- [**शब्दावली**](resources/glossary.md) - Azure और azd की शब्दावली  
- [**अक्सर पूछे जाने वाले प्रश्न**](resources/faq.md) - सीखने के अध्याय के अनुसार व्यवस्थित सामान्य प्रश्न
- [**अध्ययन मार्गदर्शिका**](resources/study-guide.md) - व्यापक अभ्यास प्रश्न

### प्रायोगिक कार्यशालाएँ
- [**AI वर्कशॉप लैब**](docs/chapter-02-ai-development/ai-workshop-lab.md) - अपने AI समाधानों को AZD के ज़रिए परिनियोजित करने योग्य बनाएँ (2-3 घंटे)
- [**इंटरैक्टिव कार्यशाला**](workshop/README.md) - MkDocs और GitHub Codespaces के साथ 8-मॉड्यूल वाले निर्देशित अभ्यास
  - इस क्रम का पालन करता है: परिचय → चयन → सत्यापन → विश्लेषण → कॉन्फ़िगरेशन → अनुकूलन → हटाना → समापन

### बाहरी शिक्षण संसाधन
- [Azure Developer CLI दस्तावेज़](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure Pricing Calculator](https://azure.microsoft.com/pricing/calculator/)
- [Azure Status](https://status.azure.com/)

### आपके एडिटर के लिए AI एजेंट कौशल
- [**skills.sh पर Microsoft Azure कौशल**](https://skills.sh/microsoft/github-copilot-for-azure) - Azure AI, Foundry, परिनियोजन, डायग्नोस्टिक्स, लागत अनुकूलन और अन्य विषयों के लिए 37 खुले एजेंट कौशल। इन्हें GitHub Copilot, Cursor, Claude Code या किसी भी समर्थित एजेंट में इंस्टॉल करें:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 त्वरित समस्या-निवारण मार्गदर्शिका

**शुरुआती लोगों की आम समस्याएँ और उनके तुरंत समाधान:**

<details>
<summary><strong>❌ "azd: command not found"</strong></summary>

```bash
# Install AZD first
# Windows (PowerShell):
winget install microsoft.azd

# macOS:
brew tap azure/azd && brew install azd

# Linux:
curl -fsSL https://aka.ms/install-azd.sh | bash

# Verify installation
azd version
```
</details>

<details>
<summary><strong>❌ "No subscription found" या "Subscription not set"</strong></summary>

```bash
# List available subscriptions
az account list --output table

# Set default subscription
az account set --subscription "<subscription-id-or-name>"

# Set for AZD environment
azd env set AZURE_SUBSCRIPTION_ID "<subscription-id>"

# Verify
az account show
```
</details>

<details>
<summary><strong>❌ "InsufficientQuota" या "Quota exceeded"</strong></summary>

```bash
# Try different Azure region
azd env set AZURE_LOCATION "westus2"
azd up

# Or use smaller SKUs in development
# Edit infra/main.parameters.json:
{
  "sku": "B1"  // Instead of "P1V2"
}
```
</details>

<details>
<summary><strong>❌ "azd up" बीच में ही विफल हो जाता है</strong></summary>

```bash
# Option 1: Inspect the error and retry after correcting its cause
azd show
azd up --debug

# Option 2: Just fix infrastructure
azd provision

# Option 3: Check detailed status
azd show

# Option 4: Check logs in Azure Monitor
azd monitor --logs
```
</details>

<details>
<summary><strong>❌ "Authentication failed" या "Token expired"</strong></summary>

```bash
# Re-authenticate for AZD
azd auth logout
azd auth login

# Optional: refresh Azure CLI too if you are running az commands
az logout
az login

# Verify authentication
az account show
```
</details>

<details>
<summary><strong>❌ "Resource already exists" या नामकरण में टकराव</strong></summary>

```bash
# Inspect the conflicting resource before changing or deleting anything.
# For an isolated new deployment, create a separate environment:
azd env new dev-v2
azd up
```
</details>

<details>
<summary><strong>❌ टेम्पलेट परिनियोजन में बहुत समय लग रहा है</strong></summary>

**सामान्य प्रतीक्षा समय:**
- सरल वेब ऐप: 5-10 मिनट
- डेटाबेस वाला ऐप: 10-15 मिनट
- AI एप्लिकेशन: 15-25 मिनट (OpenAI का प्रावधान धीमा है)

```bash
# Check progress
azd show

# If stuck >30 minutes, check Azure Portal:
azd monitor --overview
# Look for failed deployments
```
</details>

<details>
<summary><strong>❌ "Permission denied" या "Forbidden"</strong></summary>

```bash
# Check your Azure role
az role assignment list --assignee $(az account show --query user.name -o tsv)

# You need at least "Contributor" role
# Ask your Azure admin to grant:
# - Contributor (for resources)
# - User Access Administrator (for role assignments)
```
</details>

<details>
<summary><strong>❌ परिनियोजित एप्लिकेशन का URL नहीं मिल रहा</strong></summary>

```bash
# Show all service endpoints
azd show

# Or open Azure Portal
azd monitor

# Check specific service
azd env get-values
# Look for *_URL variables
```
</details>

### 📚 समस्या-निवारण के संपूर्ण संसाधन

- **आम समस्याओं की मार्गदर्शिका:** [विस्तृत समाधान](docs/chapter-07-troubleshooting/common-issues.md)
- **AI-विशिष्ट समस्याएँ:** [AI समस्या-निवारण](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **डीबगिंग मार्गदर्शिका:** [चरण-दर-चरण डीबगिंग](docs/chapter-07-troubleshooting/debugging.md)
- **सहायता प्राप्त करें:** [Azure Discord](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 पाठ्यक्रम पूरा करना और प्रमाणन

### प्रगति ट्रैक करना
हर अध्याय में अपनी सीखने की प्रगति ट्रैक करें:

- [ ] **अध्याय 1**: बुनियाद और क्विक स्टार्ट ✅
- [ ] **अध्याय 2**: AI-प्रथम विकास ✅  
- [ ] **अध्याय 3**: कॉन्फ़िगरेशन और प्रमाणीकरण ✅
- [ ] **अध्याय 4**: कोड के रूप में इन्फ़्रास्ट्रक्चर और परिनियोजन ✅
- [ ] **अध्याय 5**: बहु-एजेंट AI समाधान ✅
- [ ] **अध्याय 6**: परिनियोजन-पूर्व सत्यापन और योजना ✅
- [ ] **अध्याय 7**: समस्या-निवारण और डीबगिंग ✅
- [ ] **अध्याय 8**: प्रोडक्शन और एंटरप्राइज़ पैटर्न ✅

### सीखने का सत्यापन
हर अध्याय पूरा करने के बाद, इन तरीकों से अपने ज्ञान की पुष्टि करें:
1. **व्यावहारिक अभ्यास**: अध्याय का व्यावहारिक परिनियोजन पूरा करें
2. **ज्ञान की जाँच**: अपने अध्याय के अक्सर पूछे जाने वाले प्रश्न अनुभाग की समीक्षा करें
3. **समुदाय में चर्चा**: Azure Discord में अपना अनुभव साझा करें
4. **अगला अध्याय**: अगले जटिलता स्तर पर जाएँ

### पाठ्यक्रम पूरा करने के लाभ
सभी अध्याय पूरे करने पर, आपने ये हासिल किए होंगे:
- **प्रोडक्शन अनुभव**: Azure पर वास्तविक AI एप्लिकेशन परिनियोजित किए होंगे
- **पेशेवर कौशल**: एंटरप्राइज़ के लिए तैयार परिनियोजन क्षमताएँ  
- **समुदाय में पहचान**: Azure डेवलपर समुदाय के सक्रिय सदस्य
- **करियर में उन्नति**: AZD और AI परिनियोजन में माँगी जाने वाली विशेषज्ञता

---

## 🤝 समुदाय और सहायता

### सहायता पाएँ
- **तकनीकी समस्याएँ**: [बग रिपोर्ट करें और सुविधाओं का अनुरोध करें](https://github.com/microsoft/azd-for-beginners/issues)
- **सीखने से जुड़े प्रश्न**: [Microsoft Azure Discord समुदाय](https://discord.gg/microsoft-azure) और [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **AI-विशिष्ट सहायता**: इससे जुड़ें [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **दस्तावेज़**: [Azure Developer CLI के आधिकारिक दस्तावेज़](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### Microsoft Foundry Discord समुदाय की चर्चाओं से मिली जानकारी

**समुदाय में चर्चा किए गए विषय:**
- बहु-सेवा परिनियोजन, क्रेडेंशियल प्रबंधन और प्रोडक्शन की तैयारी
- AI-विशिष्ट टेम्पलेट, समस्या-निवारण मार्गदर्शिकाएँ और सर्वोत्तम अभ्यास

**हमारे समुदाय से जुड़ें और:**
- अपने AZD + AI अनुभव साझा करें और सहायता पाएँ
- नए AI टेम्पलेट के शुरुआती पूर्वावलोकन पाएँ
- AI परिनियोजन के सर्वोत्तम अभ्यासों में योगदान दें
- AI + AZD सुविधाओं के भविष्य के विकास को प्रभावित करें

### पाठ्यक्रम में योगदान
हम योगदानों का स्वागत करते हैं! कृपया हमारा पढ़ें [योगदान मार्गदर्शिका](CONTRIBUTING.md) इन विषयों के विवरण के लिए:
- **सामग्री में सुधार**: मौजूदा अध्यायों और उदाहरणों को बेहतर बनाएँ
- **नए उदाहरण**: वास्तविक दुनिया के परिदृश्य और टेम्पलेट जोड़ें  
- **अनुवाद**: बहु-भाषा समर्थन बनाए रखने में मदद करें
- **बग रिपोर्ट**: सटीकता और स्पष्टता बेहतर बनाएँ
- **समुदाय मानक**: हमारे समावेशी समुदाय दिशानिर्देशों का पालन करें

---

## 📄 पाठ्यक्रम की जानकारी

### लाइसेंस
यह प्रोजेक्ट MIT License के तहत लाइसेंस प्राप्त है - विवरण के लिए देखें [LICENSE](../../LICENSE) फ़ाइल।

### Microsoft के संबंधित शिक्षण संसाधन

हमारी टीम अन्य व्यापक शिक्षण पाठ्यक्रम भी तैयार करती है:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![शुरुआती लोगों के लिए LangChain4j](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![शुरुआती लोगों के लिए LangChain.js](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![शुरुआती लोगों के लिए LangChain](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / एजेंट
[![शुरुआती लोगों के लिए AZD](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![शुरुआती लोगों के लिए Edge AI](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![शुरुआती लोगों के लिए MCP](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![शुरुआती लोगों के लिए AI एजेंट](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### जनरेटिव AI श्रृंखला
[![शुरुआती लोगों के लिए जनरेटिव AI](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![जनरेटिव AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![जनरेटिव AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![जनरेटिव AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### मुख्य शिक्षण सामग्री
[![शुरुआती लोगों के लिए ML](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![शुरुआती लोगों के लिए डेटा साइंस](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![शुरुआती लोगों के लिए AI](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![शुरुआती लोगों के लिए साइबर सुरक्षा](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![शुरुआती लोगों के लिए वेब डेवलपमेंट](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![शुरुआती लोगों के लिए IoT](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![शुरुआती लोगों के लिए XR विकास](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot श्रृंखला
[![AI सहायक प्रोग्रामिंग के लिए Copilot](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![C के लिए Copilot#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot Adventure](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ पाठ्यक्रम नेविगेशन

**🚀 सीखना शुरू करने के लिए तैयार?**

**शुरुआती**: यहाँ से शुरू करें [अध्याय 1: आधारभूत बातें और त्वरित शुरुआत](#-chapter-1-foundation--quick-start)  
**AI डेवलपर्स**: यहाँ जाएँ [अध्याय 2: AI-प्रथम विकास](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
**अनुभवी डेवलपर्स**: यहाँ से शुरू करें [अध्याय 3: कॉन्फ़िगरेशन और प्रमाणीकरण](#️-chapter-3-configuration--authentication)

**अगले चरण**: [अध्याय 1 शुरू करें - AZD की बुनियादी बातें](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->