# शुरुआती लोगों के लिए AZD: एक संरचित शिक्षण यात्रा

![AZD-for-beginners](../../translated_images/hi/azdbeginners.5527441dd9f74068.webp) 

[![GitHub पर नज़र रखने वाले](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![GitHub फोर्क](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![GitHub स्टार](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![Azure Discord](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### स्वचालित अनुवाद (हमेशा अद्यतित)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[अरबी](../ar/README.md) | [बंगाली](../bn/README.md) | [बल्गेरियाई](../bg/README.md) | [बर्मी (म्यांमार)](../my/README.md) | [चीनी (सरलीकृत)](../zh-CN/README.md) | [चीनी (पारंपरिक, हांगकांग)](../zh-HK/README.md) | [चीनी (पारंपरिक, मकाऊ)](../zh-MO/README.md) | [चीनी (पारंपरिक, ताइवान)](../zh-TW/README.md) | [क्रोएशियाई](../hr/README.md) | [चेक](../cs/README.md) | [डेनिश](../da/README.md) | [डच](../nl/README.md) | [एस्टोनियाई](../et/README.md) | [फिनिश](../fi/README.md) | [फ़्रेंच](../fr/README.md) | [जर्मन](../de/README.md) | [ग्रीक](../el/README.md) | [हिब्रू](../he/README.md) | [हिंदी](./README.md) | [हंगेरियाई](../hu/README.md) | [इंडोनेशियाई](../id/README.md) | [इतालवी](../it/README.md) | [जापानी](../ja/README.md) | [कन्नड़](../kn/README.md) | [खमेर](../km/README.md) | [कोरियाई](../ko/README.md) | [लिथुआनियाई](../lt/README.md) | [मलय](../ms/README.md) | [मलयालम](../ml/README.md) | [मराठी](../mr/README.md) | [नेपाली](../ne/README.md) | [नाइजीरियाई पिजिन](../pcm/README.md) | [नॉर्वेजियाई](../no/README.md) | [फ़ारसी (फ़ारसी)](../fa/README.md) | [पोलिश](../pl/README.md) | [पुर्तगाली (ब्राज़ील)](../pt-BR/README.md) | [पुर्तगाली (पुर्तगाल)](../pt-PT/README.md) | [पंजाबी (गुरुमुखी)](../pa/README.md) | [रोमानियाई](../ro/README.md) | [रूसी](../ru/README.md) | [सर्बियाई (सिरिलिक)](../sr/README.md) | [स्लोवाक](../sk/README.md) | [स्लोवेनियाई](../sl/README.md) | [स्पैनिश](../es/README.md) | [स्वाहिली](../sw/README.md) | [स्वीडिश](../sv/README.md) | [तागालोग (फ़िलिपिनो)](../tl/README.md) | [तमिल](../ta/README.md) | [तेलुगु](../te/README.md) | [थाई](../th/README.md) | [तुर्की](../tr/README.md) | [यूक्रेनी](../uk/README.md) | [उर्दू](../ur/README.md) | [वियतनामी](../vi/README.md)

> **स्थानीय रूप से क्लोन करना पसंद करते हैं?**
>
> इस रिपॉजिटरी में 50 से अधिक भाषाओं के अनुवाद शामिल हैं, जिससे डाउनलोड का आकार काफ़ी बढ़ जाता है। अनुवादों के बिना क्लोन करने के लिए sparse checkout का उपयोग करें:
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
> इससे आपको पाठ्यक्रम पूरा करने के लिए आवश्यक सभी सामग्री बहुत तेज़ी से डाउनलोड हो जाएगी।
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 आज azd में नया क्या है

> 📌 **Foundry की सामान्य उपलब्धता का अपडेट (2026-11-09):** यह **`microsoft.foundry` 1.0 बंडल सामान्य रूप से उपलब्ध है**, इसकी घोषणा [5 नवंबर 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)को हुई थी। उपयोग करें **`azd >= 1.37.0`** और इसे इससे इंस्टॉल करें `azd ext install microsoft.foundry`। सेटअप, स्थानीय परीक्षण और डिप्लॉयमेंट के लिए [होस्टेड एजेंट वॉकथ्रू](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) का पालन करें। यह अपडेट प्रकाशित मार्गदर्शन पर आधारित है, किसी लाइव Azure डिप्लॉयमेंट पर नहीं; बंडल की सामान्य उपलब्धता का मतलब यह नहीं है कि हर वैकल्पिक सुविधा, एक्सटेंशन या SDK भी सामान्य रूप से उपलब्ध है।

Azure Developer CLI समर्थित होस्ट, टेम्पलेट और एक्सटेंशन के माध्यम से वेब ऐप, API और AI एजेंट सहित कई प्रकार के अनुप्रयोगों का समर्थन करता है।

आपके लिए इसका मतलब यह है:

- **Foundry विकास के लिए सामान्य रूप से उपलब्ध बंडल.** `microsoft.foundry` एजेंट, प्रोजेक्ट और Agent Inspector सहित सात मुख्य एक्सटेंशन इंस्टॉल करता है। एजेंट कोड और डिप्लॉयमेंट सेटिंग साथ रहती हैं `azure.yaml`.
- **स्थानीय रूप से परीक्षण करें, फिर अपना कोड डिप्लॉय करें.** उपयोग करें `azd ai agent init --deploy-mode code`, `azd provision`, और `azd ai agent run` का, ताकि स्थानीय अनुरोधों और प्रतिक्रियाओं की जाँच कर सकें। फिर उपयोग करें `azd deploy` का, ताकि स्थानीय कंटेनर बिल्ड के बिना Foundry में रिमोट बिल्ड कर सकें।
- **गुणवत्ता अलग से मापें.** इंस्टॉल करें **`azure.ai.evaluations`** का उपयोग करने के लिए `azd ai eval generate`, `init`, और `run start`; यह बंडल में शामिल नहीं है। समीक्षा किए गए डेटासेट और मूल्यांकन मानदंड अपने कोड के साथ रखें। पुराने प्रोजेक्ट के लिए पालन करें [मूल्यांकन और अनुकूलन माइग्रेशन गाइड](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **CI में कॉन्फ़िगरेशन का पुनः उपयोग/CD.** सफलतापूर्वक पूरा होने के बाद `azd up`, पाइपलाइन कॉन्फ़िगर करें `azd pipeline config`से। रनर पर बंडल इंस्टॉल करें और जनरेट की गई प्रमाणीकरण तथा वातावरण सेटिंग सुरक्षित रखें।
- **रोज़मर्रा के बुनियादी काम आसान.** हालिया रिलीज़ ने `azd init` को इडेम्पोटेंट बनाया (दोबारा चलाना सुरक्षित), `azd auth login` को पुराने टोकन अपने आप साफ़ करने योग्य बनाया, और एक सहज `azd tool` पहली बार सेटअप प्रॉम्प्ट जोड़ा।
- **मुख्य कार्यप्रवाह नहीं बदला है.** चाहे आप कोई टू-डू ऐप, माइक्रोसर्विस या मल्टी-एजेंट AI समाधान डिप्लॉय कर रहे हों, कमांड वही हैं।

> **Aspire उपयोगकर्ताओं के लिए नोट:** Microsoft अब इस उत्पाद को केवल **Aspire** (पहले ".NET Aspire")कहता है। azd में Aspire का समर्थन अपरिवर्तित है—केवल नाम बदला गया है।

यदि आपने पहले azd का उपयोग किया है, तो AI समर्थन उसका स्वाभाविक विस्तार है—कोई अलग टूल या उन्नत शिक्षण मार्ग नहीं। यदि आप शुरुआत से सीख रहे हैं, तो आप एक ऐसा कार्यप्रवाह सीखेंगे जो हर चीज़ के लिए काम करता है।

---

## 🚀 Azure Developer CLI क्या है (azd)?

**Azure Developer CLI (azd)** एक डेवलपर-अनुकूल कमांड-लाइन टूल है जो Azure पर अनुप्रयोगों को डिप्लॉय करना आसान बनाता है। दर्जनों Azure संसाधनों को मैन्युअल रूप से बनाने और जोड़ने के बजाय, आप एक ही कमांड से पूरे अनुप्रयोग डिप्लॉय कर सकते हैं।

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

टेम्पलेट अनुप्रयोग और इंफ्रास्ट्रक्चर का कॉन्फ़िगरेशन प्रदान करता है। सफल डिप्लॉयमेंट के लिए अब भी समर्थित सेवाओं/मॉडल, पर्याप्त कोटा और अनुमतियों, सही इनपुट और डिप्लॉय किए गए अनुप्रयोग के सत्यापन की आवश्यकता होती है। `azd up` किसी टेम्पलेट को अपने आप सुरक्षित, अनुपालन-संगत या उत्पादन के लिए तैयार नहीं बनाता।

---

## ❓ Azure Developer CLI बनाम Azure CLI: क्या अंतर है?

शुरुआती लोग सबसे अधिक यही सवाल पूछते हैं। इसका सरल उत्तर यहाँ है:

| विशेषता | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| **उद्देश्य** | अलग-अलग Azure संसाधनों का प्रबंधन | पूरे अनुप्रयोगों का डिप्लॉयमेंट |
| **दृष्टिकोण** | इंफ्रास्ट्रक्चर-केंद्रित | अनुप्रयोग-केंद्रित |
| **उदाहरण** | `az webapp create --name myapp...` | `azd up` |
| **सीखने की कठिनाई** | Azure सेवाओं की जानकारी ज़रूरी | केवल अपने ऐप की जानकारी पर्याप्त |
| **किसके लिए सर्वोत्तम** | DevOps, इंफ्रास्ट्रक्चर | डेवलपर, प्रोटोटाइप बनाना |

### सरल उदाहरण

- **Azure CLI** घर बनाने के सभी औज़ार होने जैसा है - हथौड़े, आरी, कीलें। आप कुछ भी बना सकते हैं, लेकिन आपको निर्माण की जानकारी होनी चाहिए।
- **Azure Developer CLI** किसी ठेकेदार को काम पर रखने जैसा है - आप बताते हैं कि आपको क्या चाहिए और वह निर्माण संभालता है।

### किसका उपयोग कब करें

| परिदृश्य | इसका उपयोग करें |
|----------|----------|
| "मैं अपना वेब ऐप जल्दी डिप्लॉय करना चाहता हूँ" | `azd up` |
| "मुझे सिर्फ़ एक स्टोरेज अकाउंट बनाना है" | `az storage account create` |
| "मैं एक पूरा AI अनुप्रयोग बना रहा हूँ" | `azd init --template azure-search-openai-demo` |
| "मुझे किसी विशिष्ट Azure संसाधन को डीबग करना है" | `az resource show` |
| "मैं अपने कॉन्फ़िगर किए गए उत्पादन वातावरण में डिप्लॉय करना चाहता हूँ" | इससे पहले कॉन्फ़िगरेशन, पहुँच, लागत और परिचालन जाँचों की समीक्षा करें: `azd up --environment production` |

### ये साथ काम करते हैं!

AZD और Azure CLI के प्रमाणीकरण और कॉन्फ़िगरेशन अलग-अलग हैं। उपयोग करें `azd auth login` का AZD के लिए, और `az login` का जब किसी हुक या डायग्नोस्टिक कमांड को स्पष्ट रूप से Azure CLI की आवश्यकता हो। आप दोनों का उपयोग कर सकते हैं:
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 Awesome AZD में टेम्पलेट खोजें

शुरुआत बिल्कुल शून्य से न करें! **Awesome AZD** डिप्लॉयमेंट के लिए तैयार टेम्पलेट का सामुदायिक संग्रह है:

| संसाधन | विवरण |
|----------|-------------|
| 🔗 [**Awesome AZD गैलरी**](https://azure.github.io/awesome-azd/) | एक-क्लिक डिप्लॉयमेंट वाले 200 से अधिक टेम्पलेट देखें |
| 🔗 [**टेम्पलेट जमा करें**](https://github.com/Azure/awesome-azd/issues) | समुदाय में अपना टेम्पलेट योगदान करें |
| 🔗 [**GitHub रिपॉजिटरी**](https://github.com/Azure/awesome-azd) | स्टार दें और सोर्स कोड देखें |

### Awesome AZD के लोकप्रिय AI टेम्पलेट

किसी खाली डायरेक्टरी में एक टेम्पलेट चुनें; नीचे दिए गए कमांड एक-दूसरे के विकल्प हैं। अंत में दिया गया `.` उस डायरेक्टरी को इनिशियलाइज़ करता है।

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

शुरू करने से पहले सुनिश्चित करें कि आपका कंप्यूटर उस टेम्पलेट के लिए तैयार है जिसे आप डिप्लॉय करना चाहते हैं:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

यदि कोई आवश्यक जाँच विफल हो, तो पहले उसे ठीक करें और फिर त्वरित शुरुआत जारी रखें।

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

यदि आपको यकीन नहीं है कि आपको किसकी आवश्यकता है, तो पूरा सेटअप क्रम देखें [इंस्टॉलेशन और सेटअप](docs/chapter-01-foundation/installation.md#authentication-setup).

### चरण 3: अपना पहला ऐप डिप्लॉय करें

```bash
# Initialize from a template
azd init --template todo-nodejs-mongo .

# Deploy to Azure (creates everything!)
azd up
```

**🎉 बस हो गया!** आपका ऐप अब Azure पर लाइव है।

### संसाधन हटाएँ (भूलें नहीं!)

```bash
# Remove all resources when done experimenting
azd down --force --purge
```

---

## 📚 इस पाठ्यक्रम का उपयोग कैसे करें

यह पाठ्यक्रम **क्रमिक रूप से सीखने** के लिए बनाया गया है - जहाँ आप सहज हों वहाँ से शुरू करें और धीरे-धीरे आगे बढ़ें:

| आपका अनुभव | यहाँ से शुरू करें |
|-----------------|------------|
| **Azure में बिल्कुल नए हैं** | [अध्याय 1: बुनियाद](#-chapter-1-foundation--quick-start) |
| **Azure जानते हैं, AZD में नए हैं** | [अध्याय 1: बुनियाद](#-chapter-1-foundation--quick-start) |
| **AI ऐप डिप्लॉय करना चाहते हैं** | [अध्याय 2: AI-प्रथम विकास](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| **व्यावहारिक अभ्यास चाहते हैं** | [🎓 इंटरैक्टिव कार्यशाला](workshop/README.md) - 3-4 घंटे की मार्गदर्शित लैब |
| **उत्पादन पैटर्न की आवश्यकता है** | [अध्याय 8: उत्पादन और एंटरप्राइज़](#-chapter-8-production--enterprise-patterns) |

### त्वरित सेटअप

1. **इस रिपॉजिटरी को फोर्क करें**: [![GitHub फोर्क](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. **इसे क्लोन करें**: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. **सहायता प्राप्त करें**: [Azure Discord समुदाय](https://discord.com/invite/ByRwuEEgH4)

> **स्थानीय रूप से क्लोन करना पसंद करते हैं?**

> इस रिपॉज़िटरी में 50+ भाषा अनुवाद शामिल हैं, जिससे डाउनलोड का आकार काफ़ी बढ़ जाता है। अनुवादों के बिना क्लोन करने के लिए sparse checkout का उपयोग करें:
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> इससे आपको पाठ्यक्रम पूरा करने के लिए ज़रूरी सब कुछ मिलेगा और डाउनलोड भी बहुत तेज़ होगा।


## पाठ्यक्रम का अवलोकन

Azure Developer CLI में महारत हासिल करें (azd) क्रमिक रूप से सीखने के लिए बनाए गए सुव्यवस्थित अध्यायों के माध्यम से। **Microsoft Foundry एकीकरण के साथ AI एप्लिकेशन परिनियोजन पर विशेष ध्यान.**

### आधुनिक डेवलपरों के लिए यह पाठ्यक्रम क्यों ज़रूरी है

AI वर्कलोड परिनियोजित करने वाले डेवलपरों को अक्सर इन विषयों पर मार्गदर्शन की ज़रूरत होती है:
- जटिल मल्टी-सर्विस AI आर्किटेक्चर
- प्रोडक्शन में AI परिनियोजन के सर्वोत्तम तरीके  
- Azure AI सेवाओं का एकीकरण और कॉन्फ़िगरेशन
- AI वर्कलोड के लिए लागत अनुकूलन
- AI परिनियोजन से जुड़ी समस्याओं का निवारण

### सीखने के उद्देश्य

इस सुव्यवस्थित पाठ्यक्रम को पूरा करने के बाद, आप:
- **AZD की बुनियादी बातों में महारत हासिल करेंगे**: मुख्य अवधारणाएँ, इंस्टॉलेशन और कॉन्फ़िगरेशन
- **AI एप्लिकेशन परिनियोजित करेंगे**: Microsoft Foundry सेवाओं के साथ AZD का उपयोग करेंगे
- **Infrastructure as Code लागू करेंगे**: Bicep टेम्पलेट से Azure संसाधनों का प्रबंधन करेंगे
- **परिनियोजन की समस्याओं का निवारण करेंगे**: आम समस्याएँ सुलझाएँगे और त्रुटियों को डीबग करेंगे
- **प्रोडक्शन के लिए अनुकूलित करेंगे**: सुरक्षा, स्केलिंग, निगरानी और लागत प्रबंधन
- **मल्टी-एजेंट समाधान बनाएँगे**: जटिल AI आर्किटेक्चर परिनियोजित करेंगे

## शुरू करने से पहले: खाते, पहुँच और आवश्यकताएँ

अध्याय 1 शुरू करने से पहले, सुनिश्चित करें कि नीचे दी गई चीज़ें तैयार हैं। इस गाइड में आगे दिए गए इंस्टॉलेशन चरण मानते हैं कि ये बुनियादी तैयारियाँ पहले ही पूरी हो चुकी हैं।

- **Azure सदस्यता**: आप काम से मिली मौजूदा सदस्यता या अपने खाते का उपयोग कर सकते हैं, या शुरुआत करने के लिए [निःशुल्क परीक्षण](https://aka.ms/azurefreetrial) बना सकते हैं।
- **Azure संसाधन बनाने की अनुमति**: अधिकांश अभ्यासों के लिए, आपके पास लक्षित सदस्यता या संसाधन समूह पर कम-से-कम **Contributor** पहुँच होनी चाहिए। कुछ अध्यायों में यह भी माना जा सकता है कि आप संसाधन समूह, प्रबंधित पहचान और RBAC असाइनमेंट बना सकते हैं।
- [**GitHub खाता**](https://github.com): यह रिपॉज़िटरी को फ़ोर्क करने, अपने बदलावों पर नज़र रखने और वर्कशॉप के लिए GitHub Codespaces इस्तेमाल करने में उपयोगी है।
- **टेम्पलेट रनटाइम की पूर्वापेक्षाएँ**: कुछ टेम्पलेट के लिए Node.js, Python, Java या Docker जैसे स्थानीय टूल चाहिए। शुरू करने से पहले सेटअप वैलिडेटर चलाएँ, ताकि अनुपलब्ध टूल का पता पहले ही चल जाए।
- **टर्मिनल का बुनियादी ज्ञान**: आपको विशेषज्ञ होने की ज़रूरत नहीं है, लेकिन आपको ऐसे कमांड चलाने में सहज होना चाहिए, जैसे `git clone`, `azd auth login`और `azd up`.

> **एंटरप्राइज़ सदस्यता पर काम करना?**
> यदि आपके Azure परिवेश का प्रबंधन कोई एडमिनिस्ट्रेटर करता है, तो पहले से पुष्टि कर लें कि आप उस सदस्यता या संसाधन समूह में संसाधन परिनियोजित कर सकते हैं जिसका उपयोग करने की आपकी योजना है। यदि ऐसा संभव न हो, तो शुरू करने से पहले सैंडबॉक्स सदस्यता या Contributor पहुँच माँगें।

> **Azure में नए हैं??**
> यहाँ अपनी Azure ट्रायल या pay-as-you-go सदस्यता से शुरुआत करें https://aka.ms/azurefreetrial ताकि टेनेंट-स्तर की मंज़ूरी का इंतज़ार किए बिना आप शुरू से अंत तक अभ्यास पूरे कर सकें।

## 🗺️ पाठ्यक्रम का नक्शा: अध्याय के अनुसार त्वरित नेविगेशन

हर अध्याय में सीखने के उद्देश्य, त्वरित शुरुआत और अभ्यासों वाला एक समर्पित README है:

| अध्याय | विषय | पाठ | अवधि | कठिनाई |
|---------|-------|---------|----------|------------|
| **[अध्याय 1: आधारभूत ज्ञान](docs/chapter-01-foundation/README.md)** | शुरुआत करें | [AZD की बुनियादी बातें](docs/chapter-01-foundation/azd-basics.md) &#124; [इंस्टॉलेशन](docs/chapter-01-foundation/installation.md) &#124; [पहला प्रोजेक्ट](docs/chapter-01-foundation/first-project.md) | 30-45 मिनट | ⭐ |
| **[अध्याय 2: AI डेवलपमेंट](docs/chapter-02-ai-development/README.md)** | AI-प्रथम ऐप्स | [Foundry एकीकरण](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [AI एजेंट](docs/chapter-02-ai-development/agents.md) &#124; [मॉडल परिनियोजन](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [वर्कशॉप](docs/chapter-02-ai-development/ai-workshop-lab.md) | 1-2 घंटे | ⭐⭐ |
| **[अध्याय 3: कॉन्फ़िगरेशन](docs/chapter-03-configuration/README.md)** | प्रमाणीकरण और सुरक्षा | [कॉन्फ़िगरेशन](docs/chapter-03-configuration/configuration.md) &#124; [प्रमाणीकरण और सुरक्षा](docs/chapter-03-configuration/authsecurity.md) | 45-60 मिनट | ⭐⭐ |
| **[अध्याय 4: इन्फ्रास्ट्रक्चर](docs/chapter-04-infrastructure/README.md)** | IaC और परिनियोजन | [परिनियोजन गाइड](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [प्रोविज़निंग](docs/chapter-04-infrastructure/provisioning.md) | 1-1.5 घंटे | ⭐⭐⭐ |
| **[अध्याय 5: मल्टी-एजेंट](docs/chapter-05-multi-agent/README.md)** | AI एजेंट समाधान | [रिटेल परिदृश्य](examples/retail-scenario.md) &#124; [समन्वय पैटर्न](docs/chapter-06-pre-deployment/coordination-patterns.md) | 2-3 घंटे | ⭐⭐⭐⭐ |
| **[अध्याय 6: परिनियोजन-पूर्व](docs/chapter-06-pre-deployment/README.md)** | योजना और वैलिडेशन | [प्रीफ़्लाइट जाँच](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [क्षमता नियोजन](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [SKU चयन](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [App Insights](docs/chapter-06-pre-deployment/application-insights.md) | 1 घंटा | ⭐⭐ |
| **[अध्याय 7: समस्या निवारण](docs/chapter-07-troubleshooting/README.md)** | डीबग करें और ठीक करें | [आम समस्याएँ](docs/chapter-07-troubleshooting/common-issues.md) &#124; [डीबगिंग](docs/chapter-07-troubleshooting/debugging.md) &#124; [AI संबंधी समस्याएँ](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | 1-1.5 घंटे | ⭐⭐ |
| **[अध्याय 8: प्रोडक्शन](docs/chapter-08-production/README.md)** | एंटरप्राइज़ पैटर्न | [प्रोडक्शन के तरीके](docs/chapter-08-production/production-ai-practices.md) | 2-3 घंटे | ⭐⭐⭐⭐ |
| **[🎓 वर्कशॉप](workshop/README.md)** | व्यावहारिक लैब | [परिचय](workshop/docs/instructions/0-Introduction.md) &#124; [चयन](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [वैलिडेशन](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [विघटन](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [कॉन्फ़िगरेशन](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [अनुकूलन](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [हटाना](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [समापन](workshop/docs/instructions/7-Wrap-up.md) | 3-4 घंटे | ⭐⭐ |

**पाठ्यक्रम की कुल अवधि:** ~10-14 घंटे | **कौशल में प्रगति:** शुरुआती → प्रोडक्शन के लिए तैयार

---

## 📚 सीखने के अध्याय

*अपने अनुभव के स्तर और लक्ष्यों के आधार पर सीखने का मार्ग चुनें*

### 🚀 अध्याय 1: आधारभूत ज्ञान और त्वरित शुरुआत
**पूर्वापेक्षाएँ**: Azure सदस्यता, कमांड लाइन का बुनियादी ज्ञान  
**अवधि**: 30-45 मिनट  
**कठिनाई**: ⭐

#### आप क्या सीखेंगे
- Azure Developer CLI की बुनियादी बातें समझना
- अपने प्लेटफ़ॉर्म पर AZD इंस्टॉल करना
- अपना पहला सफल परिनियोजन

#### सीखने के संसाधन
- **🎯 यहाँ से शुरू करें**: [Azure Developer CLI क्या है?](#-what-is-azure-developer-cli-azd)
- **📖 सिद्धांत**: [AZD की बुनियादी बातें](docs/chapter-01-foundation/azd-basics.md) - मुख्य अवधारणाएँ और शब्दावली
- **⚙️ सेटअप**: [इंस्टॉलेशन और सेटअप](docs/chapter-01-foundation/installation.md) - प्लेटफ़ॉर्म-विशिष्ट गाइड
- **🛠️ व्यावहारिक अभ्यास**: [आपका पहला प्रोजेक्ट](docs/chapter-01-foundation/first-project.md) - चरण-दर-चरण ट्यूटोरियल
- **📋 त्वरित संदर्भ**: [कमांड चीट शीट](resources/cheat-sheet.md)

#### व्यावहारिक अभ्यास
```bash
# Quick installation check
azd version

# Deploy your first application
azd init --template todo-nodejs-mongo .
azd up
```

**💡 अध्याय का परिणाम**: AZD का उपयोग करके Azure पर एक साधारण वेब एप्लिकेशन सफलतापूर्वक परिनियोजित करें

**✅ सफलता का सत्यापन:**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd init --template todo-nodejs-mongo  # Initializes project
azd up                  # Deploys to Azure
azd show                # Displays running app URL
# Application opens in browser and works
azd down --force --purge  # Cleans up resources
```

**📊 समय निवेश:** 30-45 मिनट  
**📈 इसके बाद कौशल स्तर:** बुनियादी एप्लिकेशन स्वतंत्र रूप से परिनियोजित कर सकते हैं

---

### 🤖 अध्याय 2: AI-प्रथम डेवलपमेंट (AI डेवलपरों के लिए अनुशंसित)
**पूर्वापेक्षाएँ**: अध्याय 1 पूरा किया हुआ हो  
**अवधि**: 1-2 घंटे  
**कठिनाई**: ⭐⭐

#### आप क्या सीखेंगे
- AZD के साथ Microsoft Foundry का एकीकरण
- AI-संचालित एप्लिकेशन परिनियोजित करना
- AI सेवा कॉन्फ़िगरेशन को समझना

#### सीखने के संसाधन
- **🎯 यहाँ से शुरू करें**: [Microsoft Foundry एकीकरण](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 AI एजेंट**: [AI एजेंट गाइड](docs/chapter-02-ai-development/agents.md) - AZD के साथ बुद्धिमान एजेंट परिनियोजित करें
- **📖 पैटर्न**: [AI मॉडल परिनियोजन](docs/chapter-02-ai-development/ai-model-deployment.md) - AI मॉडल परिनियोजित और प्रबंधित करें
- **🛠️ वर्कशॉप**: [AI वर्कशॉप लैब](docs/chapter-02-ai-development/ai-workshop-lab.md) - अपने AI समाधानों को AZD के लिए तैयार करें
- **🎥 इंटरैक्टिव गाइड**: [वर्कशॉप सामग्री](workshop/README.md) - MkDocs के साथ ब्राउज़र-आधारित सीखना * DevContainer परिवेश
- **📋 टेम्पलेट**: [Microsoft Foundry टेम्पलेट](#featured-microsoft-foundry-templates)
- **📝 उदाहरण**: [AZD परिनियोजन के उदाहरण](examples/README.md)

#### व्यावहारिक अभ्यास
```bash
# Deploy your first AI application
azd init --template azure-search-openai-demo .
azd up

# Try additional AI templates
azd init --template openai-chat-app-quickstart .
azd init --template agent-openai-python-prompty .
```

**💡 अध्याय का परिणाम**: RAG क्षमताओं वाला AI-संचालित चैट एप्लिकेशन परिनियोजित और कॉन्फ़िगर करें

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
**📈 इसके बाद कौशल स्तर:** AI लर्निंग एप्लिकेशन परिनियोजित कर सकते हैं और प्रोडक्शन के लिए तैयार करने की अतिरिक्त ज़रूरतें पहचान सकते हैं
**💰 लागत की जानकारी:** समझें $80-150/महीने की डेवलपमेंट लागत, $300-3500/महीने की प्रोडक्शन लागत

#### 💰 AI परिनियोजन के लिए लागत संबंधी विचार

**डेवलपमेंट परिवेश (अनुमानित $80-150/महीना):**
- Microsoft Foundry मॉडल (उपयोग के अनुसार भुगतान): $0-50/महीना (टोकन के उपयोग के आधार पर)
- AI Search (Basic टियर): $75/महीना
- Container Apps (उपयोग-आधारित): $0-20/महीना
- स्टोरेज (Standard): $1-5/महीना

**प्रोडक्शन परिवेश (अनुमानित $300-3,500+/महीना):**
- Microsoft Foundry मॉडल (एकसमान प्रदर्शन के लिए PTU): $3,000+/महीना या अधिक उपयोग पर Pay-as-you-go
- AI Search (Standard टियर): $250/महीना
- Container Apps (Dedicated): $50-100/महीना
- Application Insights: $5-50/महीना
- स्टोरेज (Premium): $10-50/महीना

**💡 लागत अनुकूलन के सुझाव:**
- मॉडल इन्फ़रेंस की कीमतें और खाते से जुड़े क्रेडिट जाँचें; Azure OpenAI में सभी के लिए हर महीने 50,000 टोकन की निःशुल्क सुविधा शामिल नहीं है
- चलाएँ `azd down` ज़रूरत न रहने पर संसाधन हटाने के लिए, चुने गए परिवेश की समीक्षा करने के बाद
- उपयोग-आधारित बिलिंग से शुरुआत करें; PTU पर तभी जाएँ जब प्रोडक्शन के लिए ज़रूरी हो
- इस्तेमाल करें `azd provision --preview` नियोजित इन्फ्रास्ट्रक्चर की जाँच करने के लिए, फिर Azure Pricing Calculator से परिणामी संसाधनों की कीमत पता करें
- ऑटो-स्केलिंग सक्षम करें: केवल वास्तविक उपयोग के लिए भुगतान करें

**लागत की निगरानी:**
```bash
# Inspect planned resources (this does not calculate prices)
azd provision --preview

# Monitor actual costs in Azure Portal
az consumption budget list --resource-group <your-rg>
```

---

### ⚙️ अध्याय 3: कॉन्फ़िगरेशन और प्रमाणीकरण
**पूर्वापेक्षाएँ**: अध्याय 1 पूरा किया हुआ हो  
**अवधि**: 45-60 मिनट  
**कठिनाई**: ⭐⭐

#### आप क्या सीखेंगे
- परिवेश का कॉन्फ़िगरेशन और प्रबंधन
- प्रमाणीकरण और सुरक्षा के सर्वोत्तम तरीके
- संसाधनों के नामकरण और संगठन

#### सीखने के संसाधन
- **📖 कॉन्फ़िगरेशन**: [कॉन्फ़िगरेशन गाइड](docs/chapter-03-configuration/configuration.md) - परिवेश सेटअप
- **🔐 सुरक्षा**: [प्रमाणीकरण पैटर्न और प्रबंधित पहचान](docs/chapter-03-configuration/authsecurity.md) - प्रमाणीकरण पैटर्न
- **📝 उदाहरण**: [डेटाबेस ऐप का उदाहरण](examples/database-app/README.md) - AZD डेटाबेस के उदाहरण

#### व्यावहारिक अभ्यास
- कई परिवेश कॉन्फ़िगर करें (dev, staging, prod)
- प्रबंधित पहचान वाला प्रमाणीकरण सेट अप करें
- परिवेश-विशिष्ट कॉन्फ़िगरेशन लागू करें

**💡 अध्याय का परिणाम**: उचित प्रमाणीकरण और सुरक्षा के साथ कई परिवेश प्रबंधित करें

---

### 🏗️ अध्याय 4: Infrastructure as Code और परिनियोजन
**पूर्वापेक्षाएँ**: अध्याय 1-3 पूरे किए हुए हों  
**अवधि**: 1-1.5 घंटे  
**कठिनाई**: ⭐⭐⭐

#### आप क्या सीखेंगे
- उन्नत परिनियोजन पैटर्न
- Bicep के साथ Infrastructure as Code
- संसाधन प्रोविज़निंग की रणनीतियाँ

#### सीखने के संसाधन
- **📖 परिनियोजन**: [परिनियोजन गाइड](docs/chapter-04-infrastructure/deployment-guide.md) - संपूर्ण वर्कफ़्लो
- **🏗️ प्रोविज़निंग**: [संसाधनों की प्रोविज़निंग](docs/chapter-04-infrastructure/provisioning.md) - Azure संसाधन प्रबंधन
- **📝 उदाहरण**: [Container App का उदाहरण](../../examples/container-app) - कंटेनराइज़्ड परिनियोजन

#### व्यावहारिक अभ्यास
- कस्टम Bicep टेम्पलेट बनाएँ
- मल्टी-सर्विस एप्लिकेशन परिनियोजित करें
- ब्लू-ग्रीन परिनियोजन रणनीतियाँ लागू करें

**💡 अध्याय का परिणाम**: कस्टम इन्फ्रास्ट्रक्चर टेम्पलेट का उपयोग करके जटिल मल्टी-सर्विस एप्लिकेशन परिनियोजित करें

---

### 🎯 अध्याय 5: मल्टी-एजेंट AI समाधान (उन्नत)
**पूर्वापेक्षाएँ**: अध्याय 1-2 पूरे किए हुए हों  
**अवधि**: 2-3 घंटे  
**कठिनाई**: ⭐⭐⭐⭐

#### आप क्या सीखेंगे
- मल्टी-एजेंट आर्किटेक्चर पैटर्न
- एजेंट ऑर्केस्ट्रेशन और समन्वय
- प्रोडक्शन के लिए तैयार AI परिनियोजन

#### सीखने के संसाधन
- **🤖 विशेष डिज़ाइन**: [रिटेल मल्टी-एजेंट समाधान](examples/retail-scenario.md) - आर्किटेक्चर ब्लूप्रिंट, पूर्ण एप्लिकेशन नहीं
- **🛠️ ARM टेम्पलेट**: [ARM टेम्पलेट पैकेज](../../examples/retail-multiagent-arm-template) - इन्फ्रास्ट्रक्चर स्कैफ़ोल्ड; पूर्वापेक्षाओं और अनुपलब्ध एप्लिकेशन घटकों की समीक्षा करें
- **📖 आर्किटेक्चर**: [मल्टी-एजेंट समन्वय पैटर्न](docs/chapter-06-pre-deployment/coordination-patterns.md) - पैटर्न

#### व्यावहारिक अभ्यास
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 अध्याय का परिणाम**: मल्टी-एजेंट डिज़ाइन को समझें और इन्फ्रास्ट्रक्चर स्कैफ़ोल्ड से आगे आवश्यक कार्यान्वयन, सत्यापन और संचालन संबंधी काम की पहचान करें

---

### 🔍 अध्याय 6: परिनियोजन-पूर्व सत्यापन और योजना
**पूर्वापेक्षाएँ**: अध्याय 4 पूरा किया हो  
**अवधि**: 1 घंटा  
**जटिलता**: ⭐⭐

#### आप क्या सीखेंगे
- क्षमता नियोजन और संसाधन सत्यापन
- SKU चयन रणनीतियाँ
- प्री-फ़्लाइट जाँच और स्वचालन

#### सीखने के संसाधन
- **📊 योजना**: [क्षमता नियोजन](docs/chapter-06-pre-deployment/capacity-planning.md) - संसाधन सत्यापन
- **💰 चयन**: [SKU चयन](docs/chapter-06-pre-deployment/sku-selection.md) - किफ़ायती विकल्प
- **✅ सत्यापन**: [प्री-फ़्लाइट जाँच](docs/chapter-06-pre-deployment/preflight-checks.md) - स्वचालित स्क्रिप्ट

#### व्यावहारिक अभ्यास
- क्षमता सत्यापन स्क्रिप्ट चलाएँ
- लागत के लिए SKU चयन को अनुकूलित करें
- स्वचालित परिनियोजन-पूर्व जाँच लागू करें

**💡 अध्याय का परिणाम**: निष्पादन से पहले परिनियोजनों का सत्यापन और अनुकूलन करें

---

### 🚨 अध्याय 7: समस्या निवारण और डिबगिंग
**पूर्वापेक्षाएँ**: कोई भी परिनियोजन अध्याय पूरा किया हो  
**अवधि**: 1-1.5 घंटे  
**जटिलता**: ⭐⭐

#### आप क्या सीखेंगे
- व्यवस्थित डिबगिंग दृष्टिकोण
- सामान्य समस्याएँ और समाधान
- AI-विशिष्ट समस्या निवारण

#### सीखने के संसाधन
- **🔧 सामान्य समस्याएँ**: [सामान्य समस्याएँ](docs/chapter-07-troubleshooting/common-issues.md) - अक्सर पूछे जाने वाले प्रश्न और समाधान
- **🕵️ डिबगिंग**: [डिबगिंग गाइड](docs/chapter-07-troubleshooting/debugging.md) - चरण-दर-चरण रणनीतियाँ
- **🤖 AI समस्याएँ**: [AI-विशिष्ट समस्या निवारण](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - AI सेवा संबंधी समस्याएँ

#### व्यावहारिक अभ्यास
- परिनियोजन विफलताओं का निदान करें
- प्रमाणीकरण संबंधी समस्याएँ हल करें
- AI सेवा कनेक्टिविटी डीबग करें

**💡 अध्याय का परिणाम**: परिनियोजन की सामान्य समस्याओं का स्वतंत्र रूप से निदान और समाधान करें

---

### 🏢 अध्याय 8: प्रोडक्शन और एंटरप्राइज़ पैटर्न
**पूर्वापेक्षाएँ**: अध्याय 1-4 पूरे किए हों  
**अवधि**: 2-3 घंटे  
**जटिलता**: ⭐⭐⭐⭐

#### आप क्या सीखेंगे
- प्रोडक्शन परिनियोजन रणनीतियाँ
- एंटरप्राइज़ सुरक्षा पैटर्न
- निगरानी और लागत अनुकूलन

#### सीखने के संसाधन
- **🏭 प्रोडक्शन**: [प्रोडक्शन AI की सर्वोत्तम कार्यप्रणालियाँ](docs/chapter-08-production/production-ai-practices.md) - एंटरप्राइज़ पैटर्न
- **📝 उदाहरण**: [माइक्रोसर्विसेज़ उदाहरण](../../examples/microservices) - जटिल आर्किटेक्चर
- **📊 निगरानी**: [Application Insights एकीकरण](docs/chapter-06-pre-deployment/application-insights.md) - निगरानी

#### व्यावहारिक अभ्यास
- एंटरप्राइज़ सुरक्षा पैटर्न लागू करें
- व्यापक निगरानी सेट अप करें
- उचित गवर्नेंस के साथ प्रोडक्शन में परिनियोजित करें

**💡 अध्याय का परिणाम**: पूर्ण प्रोडक्शन क्षमताओं के साथ एंटरप्राइज़ के लिए तैयार एप्लिकेशन परिनियोजित करें

---

## 🎓 कार्यशाला का अवलोकन: व्यावहारिक सीखने का अनुभव

> **⚠️ कार्यशाला की स्थिति: सक्रिय विकास**  
> कार्यशाला की सामग्री फ़िलहाल विकसित और परिष्कृत की जा रही है। मुख्य मॉड्यूल काम कर रहे हैं, लेकिन कुछ उन्नत अनुभाग अधूरे हैं। हम सारी सामग्री पूरी करने के लिए सक्रिय रूप से काम कर रहे हैं। [प्रगति देखें →](workshop/README.md)

### इंटरैक्टिव कार्यशाला सामग्री
**ब्राउज़र-आधारित टूल और निर्देशित अभ्यासों के साथ व्यापक व्यावहारिक शिक्षण**

हमारी कार्यशाला सामग्री एक संरचित, इंटरैक्टिव सीखने का अनुभव प्रदान करती है, जो ऊपर दिए गए अध्याय-आधारित पाठ्यक्रम का पूरक है। कार्यशाला को स्व-गति से सीखने और प्रशिक्षक-नेतृत्व वाले सत्रों, दोनों के लिए डिज़ाइन किया गया है।

#### 🛠️ कार्यशाला की विशेषताएँ
- **ब्राउज़र-आधारित इंटरफ़ेस**: खोज, कॉपी और थीम सुविधाओं वाली MkDocs-संचालित संपूर्ण कार्यशाला
- **GitHub Codespaces एकीकरण**: एक-क्लिक में विकास परिवेश सेटअप
- **संरचित शिक्षण पथ**: 8-मॉड्यूल के निर्देशित अभ्यास (कुल 3-4 घंटे)
- **क्रमिक कार्यप्रणाली**: परिचय → चयन → सत्यापन → संरचना को समझना → कॉन्फ़िगरेशन → अनुकूलन → हटाना → समापन
- **इंटरैक्टिव DevContainer परिवेश**: पहले से कॉन्फ़िगर किए गए टूल और निर्भरताएँ

#### 📚 कार्यशाला मॉड्यूल संरचना
कार्यशाला **8-मॉड्यूल की क्रमिक कार्यप्रणाली** का पालन करती है, जो आपको खोज से लेकर परिनियोजन में महारत तक ले जाती है:

| मॉड्यूल | विषय | आप क्या करेंगे | अवधि |
|--------|-------|----------------|----------|
| **0. परिचय** | कार्यशाला का अवलोकन | सीखने के उद्देश्यों, पूर्वापेक्षाओं और कार्यशाला संरचना को समझें | 15 मिनट |
| **1. चयन** | टेम्पलेट की खोज | AZD टेम्पलेट देखें और अपने परिदृश्य के लिए सही AI टेम्पलेट चुनें | 20 मिनट |
| **2. सत्यापन** | परिनियोजित करें और सत्यापित करें | `azd up` के साथ टेम्पलेट परिनियोजित करें और सत्यापित करें कि इन्फ्रास्ट्रक्चर काम करता है | 30 मिनट |
| **3. संरचना को समझना** | संरचना समझें | टेम्पलेट आर्किटेक्चर, Bicep फ़ाइलों और कोड संगठन को जानने के लिए GitHub Copilot का उपयोग करें | 30 मिनट |
| **4. कॉन्फ़िगरेशन** | azure.yaml की गहराई से जानकारी | `azure.yaml` कॉन्फ़िगरेशन, लाइफ़साइकल हुक और परिवेश चर में महारत हासिल करें | 30 मिनट |
| **5. अनुकूलन** | इसे अपने अनुसार बनाएँ | AI Search, ट्रेसिंग और मूल्यांकन सक्षम करें, और अपने परिदृश्य के लिए अनुकूलित करें | 45 मिनट |
| **6. हटाना** | साफ़-सफ़ाई | `azd down --purge` के साथ संसाधनों को सुरक्षित रूप से हटाएँ | 15 मिनट |
| **7. समापन** | अगले चरण | उपलब्धियों और मुख्य अवधारणाओं की समीक्षा करें, और अपनी सीखने की यात्रा जारी रखें | 15 मिनट |

**कार्यशाला का क्रम:**
```
Introduction → Selection → Validation → Deconstruction → Configuration → Customization → Teardown → Wrap-up
     ↓            ↓           ↓              ↓               ↓              ↓            ↓           ↓
  Overview    Find the     Deploy &      Explore        Master         Customize     Clean up    Review &
             right        verify        code &        azure.yaml      for your      resources   next steps
             template                   structure                     scenario
```

#### 🚀 कार्यशाला की शुरुआत करें
```bash
# Option 1: GitHub Codespaces (Recommended)
# Click "Code" → "Create codespace on main" in the repository

# Option 2: Local Development
git clone https://github.com/microsoft/azd-for-beginners.git
cd azd-for-beginners/workshop
# Follow the setup instructions in workshop/README.md
```

#### 🎯 कार्यशाला से सीखने के परिणाम
कार्यशाला पूरी करने पर, प्रतिभागी:
- **प्रोडक्शन AI एप्लिकेशन परिनियोजित करेंगे**: Microsoft Foundry सेवाओं के साथ AZD का उपयोग करें
- **मल्टी-एजेंट आर्किटेक्चर में महारत हासिल करेंगे**: समन्वित AI एजेंट समाधान लागू करें
- **सुरक्षा की सर्वोत्तम कार्यप्रणालियाँ लागू करेंगे**: प्रमाणीकरण और एक्सेस नियंत्रण कॉन्फ़िगर करें
- **स्केल के लिए अनुकूलित करेंगे**: लागत-कुशल, उच्च-प्रदर्शन वाले परिनियोजन डिज़ाइन करें
- **परिनियोजन की समस्याओं का निवारण करेंगे**: सामान्य समस्याएँ स्वतंत्र रूप से हल करें

#### 📖 कार्यशाला के संसाधन
- **🎥 इंटरैक्टिव गाइड**: [कार्यशाला सामग्री](workshop/README.md) - ब्राउज़र-आधारित शिक्षण परिवेश
- **📋 मॉड्यूल-दर-मॉड्यूल निर्देश**:
  - [0. परिचय](workshop/docs/instructions/0-Introduction.md) - कार्यशाला का अवलोकन और उद्देश्य
  - [1. चयन](workshop/docs/instructions/1-Select-AI-Template.md) - AI टेम्पलेट खोजें और चुनें
  - [2. सत्यापन](workshop/docs/instructions/2-Validate-AI-Template.md) - टेम्पलेट परिनियोजित और सत्यापित करें
  - [3. संरचना को समझना](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - टेम्पलेट आर्किटेक्चर जानें
  - [4. कॉन्फ़िगरेशन](workshop/docs/instructions/4-Configure-AI-Template.md) - azure.yaml में महारत हासिल करें
  - [5. अनुकूलन](workshop/docs/instructions/5-Customize-AI-Template.md) - अपने परिदृश्य के लिए अनुकूलित करें
  - [6. हटाना](workshop/docs/instructions/6-Teardown-Infrastructure.md) - संसाधनों की सफ़ाई करें
  - [7. समापन](workshop/docs/instructions/7-Wrap-up.md) - समीक्षा और अगले चरण
- **🛠️ AI कार्यशाला लैब**: [AI कार्यशाला लैब](docs/chapter-02-ai-development/ai-workshop-lab.md) - AI-केंद्रित अभ्यास
- **💡 तुरंत शुरुआत**: [कार्यशाला सेटअप गाइड](workshop/README.md#browser-based-guide) - परिवेश कॉन्फ़िगरेशन

**इनके लिए उपयुक्त**: कॉर्पोरेट प्रशिक्षण, विश्वविद्यालय के पाठ्यक्रम, स्व-गति से सीखना और डेवलपर बूटकैंप।

---

## 📖 गहराई से जानें: AZD की क्षमताएँ

बुनियादी बातों के अलावा, AZD प्रोडक्शन परिनियोजनों के लिए शक्तिशाली सुविधाएँ प्रदान करता है:

- **टेम्पलेट-आधारित परिनियोजन** - एप्लिकेशन के सामान्य पैटर्न के लिए पहले से बने टेम्पलेट का उपयोग करें
- **कोड के रूप में इन्फ्रास्ट्रक्चर** - Bicep या Terraform का उपयोग करके Azure संसाधनों का प्रबंधन करें  
- **एकीकृत वर्कफ़्लो** - एप्लिकेशन का प्रावधान, परिनियोजन और निगरानी निर्बाध रूप से करें
- **डेवलपर-अनुकूल** - डेवलपर की उत्पादकता और अनुभव के लिए अनुकूलित

### **AZD + Microsoft Foundry: AI परिनियोजन के लिए बेहतरीन**

**AI समाधानों के लिए AZD क्यों?** AZD उन प्रमुख चुनौतियों का समाधान करता है, जिनका AI डेवलपर सामना करते हैं:

- **AI-तैयार टेम्पलेट** - Microsoft Foundry Models, Azure AI Services और ML वर्कलोड के लिए पहले से कॉन्फ़िगर किए गए टेम्पलेट
- **सुरक्षित AI परिनियोजन** - AI सेवाओं, API कुंजियों और मॉडल एंडपॉइंट के लिए अंतर्निहित सुरक्षा पैटर्न  
- **प्रोडक्शन AI पैटर्न** - स्केलेबल, किफ़ायती AI एप्लिकेशन परिनियोजनों के लिए सर्वोत्तम कार्यप्रणालियाँ
- **एंड-टू-एंड AI वर्कफ़्लो** - मॉडल विकास से लेकर उचित निगरानी के साथ प्रोडक्शन परिनियोजन तक
- **लागत अनुकूलन** - AI वर्कलोड के लिए स्मार्ट संसाधन आवंटन और स्केलिंग रणनीतियाँ
- **Microsoft Foundry एकीकरण** - Microsoft Foundry मॉडल कैटलॉग और एंडपॉइंट से निर्बाध कनेक्शन

---

## 🎯 टेम्पलेट और उदाहरण लाइब्रेरी

### विशेष: Microsoft Foundry टेम्पलेट
**अगर आप AI एप्लिकेशन परिनियोजित कर रहे हैं, तो यहाँ से शुरुआत करें!**

> **ध्यान दें:** ये टेम्पलेट विभिन्न AI पैटर्न दिखाते हैं। कुछ बाहरी Azure Samples हैं, जबकि अन्य स्थानीय कार्यान्वयन हैं।

| टेम्पलेट | अध्याय | जटिलता | सेवाएँ | प्रकार |
|----------|---------|------------|----------|------|
| [**AI चैट के साथ शुरुआत करें**](https://github.com/Azure-Samples/get-started-with-ai-chat) | अध्याय 2 | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | बाहरी |
| [**AI एजेंट के साथ शुरुआत करें**](https://github.com/Azure-Samples/get-started-with-ai-agents) | अध्याय 2 | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| बाहरी |
| [**Azure Search + OpenAI डेमो**](https://github.com/Azure-Samples/azure-search-openai-demo) | अध्याय 2 | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (डिफ़ॉल्ट) + Storage | बाहरी |
| [**OpenAI चैट ऐप क्विकस्टार्ट**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | अध्याय 2 | ⭐ | AzureOpenAI + Container Apps + Application Insights | बाहरी |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | अध्याय 5 | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | बाहरी |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | अध्याय 8 | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | बाहरी |
| [**रिटेल मल्टी-एजेंट समाधान**](examples/retail-scenario.md) | अध्याय 5 | ⭐⭐⭐⭐ | प्रस्तावित आर्किटेक्चर और इन्फ्रास्ट्रक्चर स्कैफ़ोल्ड; एप्लिकेशन कार्यान्वयन आवश्यक | **स्थानीय ब्लूप्रिंट** |

### विशेष: संपूर्ण शिक्षण परिदृश्य
**सीखने के अध्यायों से जुड़े प्रोडक्शन-तैयार एप्लिकेशन टेम्पलेट**

| टेम्पलेट | शिक्षण अध्याय | जटिलता | मुख्य सीख |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | अध्याय 2 | ⭐ | बुनियादी AI परिनियोजन पैटर्न |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | अध्याय 2 | ⭐⭐ | Azure AI Search के साथ RAG कार्यान्वयन |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | अध्याय 2 | ⭐⭐ | एजेंट-समर्थित चैट और नमूना-विशिष्ट मूल्यांकन परीक्षण |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | अध्याय 5 | ⭐⭐⭐ | एजेंट फ़्रेमवर्क और फ़ंक्शन कॉलिंग |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | अध्याय 8 | ⭐⭐⭐ | एंटरप्राइज़ AI ऑर्केस्ट्रेशन |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | अध्याय 5 | ⭐⭐⭐⭐ | Customer और Inventory एजेंटों वाला मल्टी-एजेंट आर्किटेक्चर |

### उदाहरण के प्रकार के अनुसार सीखना

> **📌 स्थानीय बनाम बाहरी उदाहरण:**  
> **स्थानीय उदाहरण** (इस रिपॉज़िटरी में) = कार्यान्वयन की स्थिति और पूर्वापेक्षाएँ जानने के लिए उदाहरण का README देखें
> **बाहरी उदाहरण** (Azure Samples) = लिंक किए गए रिपॉज़िटरी से क्लोन करें

#### स्थानीय उदाहरण (उपयोग के लिए तैयार)
- [**रिटेल मल्टी-एजेंट समाधान**](examples/retail-scenario.md) - ARM इन्फ्रास्ट्रक्चर स्कैफ़ोल्ड वाला आर्किटेक्चर ब्लूप्रिंट
  - प्रस्तावित Customer और Inventory एजेंट भूमिकाएँ
  - निगरानी, मूल्यांकन और एप्लिकेशन कोड को लागू और सत्यापित करना आवश्यक है
  - केवल संसाधनों का प्रावधान करने से काम करने वाला रिटेल एप्लिकेशन नहीं बनता

#### स्थानीय उदाहरण - कंटेनर एप्लिकेशन (अध्याय 2-5)
**इस रिपॉज़िटरी में कंटेनर परिनियोजन के व्यापक उदाहरण:**
- [**Container App के उदाहरण**](examples/container-app/README.md) - कंटेनरीकृत परिनियोजनों की संपूर्ण मार्गदर्शिका
  - [सरल Flask API](../../examples/container-app/simple-flask-api) - स्केल-टू-ज़ीरो सुविधा वाला बुनियादी REST API
  - [माइक्रोसर्विसेज़ आर्किटेक्चर](../../examples/container-app/microservices) - दो-सेवा वाला शिक्षण नमूना; प्रोडक्शन के लिए सुदृढ़ीकरण अतिरिक्त काम है
  - क्विक स्टार्ट, प्रोडक्शन और उन्नत परिनियोजन पैटर्न
  - निगरानी, सुरक्षा और लागत अनुकूलन संबंधी मार्गदर्शन

#### बाहरी उदाहरण - सरल एप्लिकेशन (अध्याय 1-2)
**शुरुआत करने के लिए इन Azure Samples रिपॉज़िटरी को क्लोन करें:**
- [सरल वेब ऐप - Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - बुनियादी परिनियोजन पैटर्न
- [स्टैटिक वेबसाइट - React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - स्थिर सामग्री का परिनियोजन
- [कंटेनर ऐप - Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - REST API परिनियोजन

#### बाहरी उदाहरण - डेटाबेस एकीकरण (अध्याय 3-4)  
- [डेटाबेस ऐप - C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - डेटाबेस कनेक्टिविटी के पैटर्न
- [Functions + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - सर्वरलेस डेटा वर्कफ़्लो

#### बाहरी उदाहरण - उन्नत पैटर्न (अध्याय 4-8)
- [Java माइक्रोसर्विसेज़](https://github.com/Azure-Samples/java-microservices-aca-lab) - मल्टी-सर्विस आर्किटेक्चर
- [Container Apps Jobs](https://github.com/Azure-Samples/container-apps-jobs) - बैकग्राउंड प्रोसेसिंग  
- [एंटरप्राइज़ ML पाइपलाइन](https://github.com/Azure/mlops-v2) - MLOps संदर्भ पैटर्न; सीधे इस्तेमाल के लिए तैयार AZD टेम्पलेट नहीं

### बाहरी टेम्पलेट संग्रह
- [**आधिकारिक AZD टेम्पलेट गैलरी**](https://azure.github.io/awesome-azd/) - आधिकारिक और समुदाय के टेम्पलेट का संकलित संग्रह
- [**Azure Developer CLI टेम्पलेट**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) - Microsoft Learn टेम्पलेट दस्तावेज़
- [**उदाहरण निर्देशिका**](examples/README.md) - विस्तृत स्पष्टीकरण वाले स्थानीय सीखने के उदाहरण

---

## 📚 सीखने के संसाधन और संदर्भ

### त्वरित संदर्भ
- [**कमांड चीट शीट**](resources/cheat-sheet.md) - अध्याय के अनुसार व्यवस्थित आवश्यक azd कमांड
- [**शब्दावली**](resources/glossary.md) - Azure और azd की शब्दावली  
- [**अक्सर पूछे जाने वाले प्रश्न**](resources/faq.md) - सीखने के अध्याय के अनुसार व्यवस्थित आम प्रश्न
- [**अध्ययन मार्गदर्शिका**](resources/study-guide.md) - व्यापक अभ्यास प्रश्न

### व्यावहारिक कार्यशालाएँ
- [**AI कार्यशाला लैब**](docs/chapter-02-ai-development/ai-workshop-lab.md) - अपने AI समाधानों को AZD से परिनियोजित करने योग्य बनाएँ (2-3 घंटे)
- [**इंटरैक्टिव कार्यशाला**](workshop/README.md) - MkDocs और GitHub Codespaces के साथ 8 मॉड्यूल के मार्गदर्शित अभ्यास
  - इन चरणों का पालन करती है: परिचय → चयन → सत्यापन → विश्लेषण → कॉन्फ़िगरेशन → अनुकूलन → हटाना → समापन

### बाहरी शिक्षण संसाधन
- [Azure Developer CLI दस्तावेज़](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure आर्किटेक्चर केंद्र](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure मूल्य कैलकुलेटर](https://azure.microsoft.com/pricing/calculator/)
- [Azure स्थिति](https://status.azure.com/)

### आपके एडिटर के लिए AI एजेंट कौशल
- [**skills.sh पर Microsoft Azure कौशल**](https://skills.sh/microsoft/github-copilot-for-azure) - Azure AI, Foundry, परिनियोजन, निदान, लागत अनुकूलन और अन्य विषयों के लिए 37 मुक्त एजेंट कौशल। इन्हें GitHub Copilot, Cursor, Claude Code या किसी भी समर्थित एजेंट में इंस्टॉल करें:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 त्वरित समस्या-निवारण मार्गदर्शिका

**शुरुआती लोगों के सामने आने वाली आम समस्याएँ और उनके तुरंत समाधान:**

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
<summary><strong>❌ "Resource already exists" या नाम से जुड़ा टकराव</strong></summary>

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
- साधारण वेब ऐप: 5-10 मिनट
- डेटाबेस वाला ऐप: 10-15 मिनट
- AI ऐप्लिकेशन: 15-25 मिनट (OpenAI का प्रावधान धीमा है)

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
<summary><strong>❌ परिनियोजित ऐप्लिकेशन का URL नहीं मिल रहा</strong></summary>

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
- **AI से जुड़ी विशिष्ट समस्याएँ:** [AI समस्या-निवारण](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **डिबगिंग मार्गदर्शिका:** [चरण-दर-चरण डिबगिंग](docs/chapter-07-troubleshooting/debugging.md)
- **मदद पाएँ:** [Azure Discord](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 पाठ्यक्रम पूरा करना और प्रमाणन

### प्रगति पर नज़र रखें
हर अध्याय में अपनी सीखने की प्रगति पर नज़र रखें:

- [ ] **अध्याय 1**: बुनियादी बातें और त्वरित शुरुआत ✅
- [ ] **अध्याय 2**: AI-प्रथम विकास ✅  
- [ ] **अध्याय 3**: कॉन्फ़िगरेशन और प्रमाणीकरण ✅
- [ ] **अध्याय 4**: कोड के रूप में इन्फ्रास्ट्रक्चर और परिनियोजन ✅
- [ ] **अध्याय 5**: मल्टी-एजेंट AI समाधान ✅
- [ ] **अध्याय 6**: परिनियोजन-पूर्व सत्यापन और योजना ✅
- [ ] **अध्याय 7**: समस्या-निवारण और डिबगिंग ✅
- [ ] **अध्याय 8**: प्रोडक्शन और एंटरप्राइज़ पैटर्न ✅

### सीखने का सत्यापन
हर अध्याय पूरा करने के बाद, इन तरीकों से अपने ज्ञान की पुष्टि करें:
1. **व्यावहारिक अभ्यास**: अध्याय का व्यावहारिक परिनियोजन पूरा करें
2. **ज्ञान जाँच**: अपने अध्याय का FAQ अनुभाग देखें
3. **समुदाय में चर्चा**: Azure Discord में अपना अनुभव साझा करें
4. **अगला अध्याय**: जटिलता के अगले स्तर पर जाएँ

### पाठ्यक्रम पूरा करने के लाभ
सभी अध्याय पूरे करने पर, आपके पास ये अनुभव और कौशल होंगे:
- **प्रोडक्शन का अनुभव**: Azure पर वास्तविक AI ऐप्लिकेशन परिनियोजित किए होंगे
- **पेशेवर कौशल**: एंटरप्राइज़ के लिए तैयार परिनियोजन क्षमताएँ  
- **समुदाय में पहचान**: Azure डेवलपर समुदाय के सक्रिय सदस्य होंगे
- **करियर में उन्नति**: AZD और AI परिनियोजन की माँग वाले कौशल

---

## 🤝 समुदाय और सहायता

### मदद और सहायता पाएँ
- **तकनीकी समस्याएँ**: [बग की रिपोर्ट करें और सुविधाओं के लिए अनुरोध करें](https://github.com/microsoft/azd-for-beginners/issues)
- **सीखने से जुड़े सवाल**: [Microsoft Azure Discord समुदाय](https://discord.gg/microsoft-azure) और [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **AI से जुड़ी विशिष्ट मदद**: जुड़ें [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **दस्तावेज़**: [Azure Developer CLI के आधिकारिक दस्तावेज़](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### Microsoft Foundry Discord समुदाय से मिली जानकारियाँ

**समुदाय में चर्चा किए गए विषय:**
- मल्टी-सर्विस परिनियोजन, क्रेडेंशियल प्रबंधन और प्रोडक्शन की तैयारी
- AI के लिए विशेष टेम्पलेट, समस्या-निवारण मार्गदर्शिकाएँ और सर्वोत्तम तरीके

**हमारे समुदाय से जुड़ें और:**
- AZD + AI के अपने अनुभव साझा करें और मदद पाएँ
- नए AI टेम्पलेट के शुरुआती प्रीव्यू पाएँ
- AI परिनियोजन के सर्वोत्तम तरीकों में योगदान दें
- AI + AZD सुविधाओं के भविष्य के विकास को प्रभावित करें

### पाठ्यक्रम में योगदान देना
हम आपके योगदान का स्वागत करते हैं! कृपया पढ़ें [योगदान मार्गदर्शिका](CONTRIBUTING.md) इन विषयों के बारे में जानने के लिए:
- **सामग्री में सुधार**: मौजूदा अध्यायों और उदाहरणों को बेहतर बनाएँ
- **नए उदाहरण**: वास्तविक दुनिया के परिदृश्य और टेम्पलेट जोड़ें  
- **अनुवाद**: बहुभाषी सहायता बनाए रखने में मदद करें
- **बग रिपोर्ट**: सटीकता और स्पष्टता बेहतर बनाएँ
- **समुदाय के मानक**: समावेशी समुदाय के हमारे दिशानिर्देशों का पालन करें

---

## 📄 पाठ्यक्रम की जानकारी

### लाइसेंस
यह प्रोजेक्ट MIT लाइसेंस के अंतर्गत लाइसेंस प्राप्त है - विवरण के लिए [LICENSE](../../LICENSE) फ़ाइल देखें।

### Microsoft के सीखने से जुड़े अन्य संसाधन

हमारी टीम सीखने के लिए अन्य व्यापक पाठ्यक्रम भी बनाती है:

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
 
### मुख्य शिक्षण पाठ्यक्रम
[![शुरुआती लोगों के लिए ML](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![शुरुआती लोगों के लिए डेटा साइंस](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![शुरुआती लोगों के लिए AI](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![शुरुआती लोगों के लिए साइबर सुरक्षा](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![शुरुआती लोगों के लिए वेब डेवलपमेंट](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![शुरुआती लोगों के लिए IoT](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![शुरुआती लोगों के लिए XR डेवलपमेंट](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot श्रृंखला
[![AI युग्मित प्रोग्रामिंग के लिए Copilot](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![C के लिए Copilot#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot एडवेंचर](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ पाठ्यक्रम नेविगेशन

**🚀 सीखना शुरू करने के लिए तैयार हैं?**

**शुरुआती लोग**: यहाँ से शुरू करें [अध्याय 1: बुनियादी बातें और त्वरित शुरुआत](#-chapter-1-foundation--quick-start)  
**AI डेवलपर**: यहाँ जाएँ [अध्याय 2: AI-प्रथम विकास](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
**अनुभवी डेवलपर**: यहाँ से शुरुआत करें [अध्याय 3: कॉन्फ़िगरेशन और प्रमाणीकरण](#️-chapter-3-configuration--authentication)

**अगले चरण**: [अध्याय 1 शुरू करें - AZD की बुनियादी बातें](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->