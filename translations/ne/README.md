# शुरुआतीहरूका लागि AZD: एक संरचित सिकाइ यात्रा

![AZD-for-beginners](../../translated_images/ne/azdbeginners.5527441dd9f74068.webp) 

[![GitHub वाचरहरू](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![GitHub फोर्कहरू](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![GitHub स्टारहरू](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![Azure Discord](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### स्वचालित अनुवादहरू (सधैं अद्यावधिक)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[अरबी](../ar/README.md) | [बंगाली](../bn/README.md) | [बुल्गेरियाली](../bg/README.md) | [बर्मी (म्यानमार)](../my/README.md) | [चिनियाँ (सरलीकृत)](../zh-CN/README.md) | [चिनियाँ (परम्परागत, हङकङ)](../zh-HK/README.md) | [चिनियाँ (परम्परागत, मकाउ)](../zh-MO/README.md) | [चिनियाँ (परम्परागत, ताइवान)](../zh-TW/README.md) | [क्रोएसियाली](../hr/README.md) | [चेक](../cs/README.md) | [डेनिस](../da/README.md) | [डच](../nl/README.md) | [एस्टोनियाली](../et/README.md) | [फिनिस](../fi/README.md) | [फ्रान्सेली](../fr/README.md) | [जर्मन](../de/README.md) | [ग्रीक](../el/README.md) | [हिब्रू](../he/README.md) | [हिन्दी](../hi/README.md) | [हंगेरी](../hu/README.md) | [इन्डोनेसियाली](../id/README.md) | [इटालियन](../it/README.md) | [जापानी](../ja/README.md) | [कन्नड](../kn/README.md) | [खमेर](../km/README.md) | [कोरियाली](../ko/README.md) | [लिथुआनियाली](../lt/README.md) | [मलय](../ms/README.md) | [मलयालम](../ml/README.md) | [मराठी](../mr/README.md) | [नेपाली](./README.md) | [नाइजेरियाली पिजिन](../pcm/README.md) | [नर्वेजियन](../no/README.md) | [फारसी (फारसी)](../fa/README.md) | [पोलिस](../pl/README.md) | [पोर्चुगाली (ब्राजिल)](../pt-BR/README.md) | [पोर्चुगाली (पोर्चुगल)](../pt-PT/README.md) | [पञ्जाबी (गुरुमुखी)](../pa/README.md) | [रोमानियाली](../ro/README.md) | [रुसी](../ru/README.md) | [सर्बियाली (सिरिलिक)](../sr/README.md) | [स्लोभाक](../sk/README.md) | [स्लोभेनियाली](../sl/README.md) | [स्पेनिस](../es/README.md) | [स्वाहिली](../sw/README.md) | [स्विडिस](../sv/README.md) | [टागालोग (फिलिपिनो)](../tl/README.md) | [तमिल](../ta/README.md) | [तेलुगु](../te/README.md) | [थाई](../th/README.md) | [टर्किस](../tr/README.md) | [युक्रेनी](../uk/README.md) | [उर्दू](../ur/README.md) | [भियतनामी](../vi/README.md)

> **स्थानीय रूपमा क्लोन गर्न रुचाउनुहुन्छ?**
>
> यस रिपोजिटरीमा ५० भन्दा बढी भाषाका अनुवादहरू छन्, जसले डाउनलोडको आकार उल्लेखनीय रूपमा बढाउँछ। अनुवादहरू बिना क्लोन गर्न sparse checkout प्रयोग गर्नुहोस्:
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
> यसले निकै छिटो डाउनलोडमार्फत पाठ्यक्रम पूरा गर्न आवश्यक सबै कुरा दिन्छ।
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 आज azd मा नयाँ के छ

> 📌 **Foundry GA अद्यावधिक (2026-11-09):** यो **`microsoft.foundry` 1.0 बन्डल सामान्य उपलब्धतामा छ**, जसको घोषणा [नोभेम्बर ५, २०२६ मा](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)गरिएको थियो। प्रयोग गर्नुहोस् **`azd >= 1.37.0`** र यसलाई यसबाट इन्स्टल गर्नुहोस् `azd ext install microsoft.foundry`। अनुसरण गर्नुहोस् [होस्ट गरिएको एजेन्टको मार्गदर्शिका](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) सेटअप, स्थानीय परीक्षण र डिप्लोयमेन्टका लागि। यो अद्यावधिक प्रकाशित निर्देशनमा आधारित छ, प्रत्यक्ष Azure डिप्लोयमेन्टमा होइन; बन्डल GA हुँदैमा हरेक वैकल्पिक सुविधा, एक्सटेन्सन वा SDK सामान्य उपलब्धतामा आउँदैन।

Azure Developer CLI ले समर्थित होस्ट, टेम्प्लेट र एक्सटेन्सनमार्फत वेब एप, API र AI एजेन्ट लगायत धेरै प्रकारका एप्लिकेसनहरूलाई समर्थन गर्छ।

यसको तपाईंका लागि अर्थ यस प्रकार छ:

- **Foundry विकासका लागि GA बन्डल.** `microsoft.foundry` ले agents, projects र Agent Inspector सहित सात मुख्य एक्सटेन्सनहरू इन्स्टल गर्छ। एजेन्ट कोड र डिप्लोयमेन्ट सेटिङहरू सँगै रहन्छन् `azure.yaml`.
- **पहिले स्थानीय रूपमा परीक्षण गर्नुहोस्, त्यसपछि कोड डिप्लोय गर्नुहोस्.** प्रयोग गर्नुहोस् `azd ai agent init --deploy-mode code`, `azd provision`, र `azd ai agent run` स्थानीय अनुरोध र प्रतिक्रियाहरू जाँच गर्न। त्यसपछि प्रयोग गर्नुहोस् `azd deploy` स्थानीय कन्टेनर बिल्ड नगरी Foundry मा रिमोट बिल्ड गर्न।
- **गुणस्तर छुट्टै मापन गर्नुहोस्.** इन्स्टल गर्नुहोस् **`azure.ai.evaluations`** यी प्रयोजनका लागि: `azd ai eval generate`, `init`, र `run start`; यो बन्डलमा समावेश छैन। समीक्षा गरिएका डेटासेट र मूल्याङ्कन मापदण्डहरू आफ्नो कोडसँगै राख्नुहोस्। पुराना परियोजनाहरूले अनुसरण गर्नुपर्छ [मूल्याङ्कन र अप्टिमाइजेसन माइग्रेसन मार्गदर्शिका](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **CI मा कन्फिगरेसन पुनः प्रयोग गर्नुहोस्/CD.** सफल रूपमा सम्पन्न गरेपछि `azd up`, यसबाट पाइपलाइन कन्फिगर गर्नुहोस् `azd pipeline config`। रनरमा बन्डल इन्स्टल गर्नुहोस् र उत्पन्न गरिएका प्रमाणीकरण तथा वातावरण सेटिङहरू सुरक्षित राख्नुहोस्।
- **दैनिक आधारभूत कामहरू अझ सहज.** हालका रिलीजहरूले `azd init` आइडेम्पोटेन्ट बनाएका छन् (पुनः चलाउन सुरक्षित), यसलाई `azd auth login` पुराना टोकनहरू स्वचालित रूपमा हटाउने बनाएका छन्, र थपेका छन् एउटा सहज `azd tool` पहिलो पटक चलाउँदाको सेटअप प्रम्प्ट।
- **मुख्य कार्यप्रवाह परिवर्तन भएको छैन.** तपाईं टु-डु एप, माइक्रोसर्भिस वा बहु-एजेन्ट AI समाधान डिप्लोय गर्दै हुनुहुन्छ भने पनि कमान्डहरू उही हुन्।

> **Aspire प्रयोगकर्ताहरूका लागि नोट:** Microsoft ले अब यो उत्पादनलाई केवल यस नामले बुझाउँछ **Aspire** (पहिले ".NET Aspire")। azd को Aspire समर्थन परिवर्तन भएको छैन—नाम मात्र अद्यावधिक गरिएको हो।

तपाईंले पहिले azd प्रयोग गर्नुभएको छ भने AI समर्थन एक स्वाभाविक विस्तार हो—छुट्टै उपकरण वा उन्नत सिकाइ मार्ग होइन। नयाँ सुरु गर्दै हुनुहुन्छ भने, तपाईंले सबैका लागि काम गर्ने एउटै कार्यप्रवाह सिक्नुहुनेछ।

---

## 🚀 Azure Developer CLI के हो (azd)?

**Azure Developer CLI (azd)** विकासकर्तामैत्री कमान्ड-लाइन उपकरण हो जसले Azure मा एप्लिकेसन डिप्लोय गर्न सजिलो बनाउँछ। दर्जनौं Azure स्रोतहरू म्यानुअल रूपमा सिर्जना र जडान गर्नुको सट्टा, तपाईं एउटै कमान्डले सम्पूर्ण एप्लिकेसन डिप्लोय गर्न सक्नुहुन्छ।

### यसको जादु `azd up`

```bash
# This single command does everything:
# ✅ Creates all Azure resources  
# ✅ Configures networking and security
# ✅ Builds your application code
# ✅ Deploys to Azure
# ✅ Gives you a working URL
azd up
```

टेम्प्लेटले एप्लिकेसन र पूर्वाधार कन्फिगरेसन उपलब्ध गराउँछ। सफल डिप्लोयमेन्टका लागि अझै पनि समर्थित सेवा/मोडेल, पर्याप्त कोटा र अनुमतिहरू, सही इनपुट र डिप्लोय गरिएको एप्लिकेसनको प्रमाणीकरण आवश्यक हुन्छ। `azd up` ले टेम्प्लेटलाई स्वचालित रूपमा सुरक्षित, मापदण्ड-अनुरूप वा प्रोडक्सनका लागि तयार बनाउँदैन।

---

## ❓ Azure Developer CLI र Azure CLI: के फरक छ?

शुरुआतीहरूले सबैभन्दा बढी सोध्ने प्रश्न यही हो। यसको सरल उत्तर यस्तो छ:

| विशेषता | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| **उद्देश्य** | व्यक्तिगत Azure स्रोतहरू व्यवस्थापन गर्ने | पूर्ण एप्लिकेसनहरू डिप्लोय गर्ने |
| **दृष्टिकोण** | पूर्वाधारमा केन्द्रित | एप्लिकेसनमा केन्द्रित |
| **उदाहरण** | `az webapp create --name myapp...` | `azd up` |
| **सिकाइको कठिनाइ** | Azure सेवाहरू जान्नुपर्छ | आफ्नो एप मात्र जाने पुग्छ |
| **सबैभन्दा उपयुक्त** | DevOps, पूर्वाधार | विकासकर्ता, प्रोटोटाइपिङ |

### सरल तुलना

- **Azure CLI** भनेको घर बनाउन आवश्यक सबै औजारहरू—हथौडा, आरा, काँटी—आफूसँग हुनुजस्तै हो। तपाईं जे पनि बनाउन सक्नुहुन्छ, तर निर्माण गर्न जान्नुपर्छ।
- **Azure Developer CLI** भनेको ठेकेदार नियुक्त गर्नुजस्तै हो—तपाईं आफूलाई चाहिएको कुरा बताउनुहुन्छ र निर्माणको काम उनीहरूले सम्हाल्छन्।

### कुन बेला कुन प्रयोग गर्ने

| परिस्थिति | यो प्रयोग गर्नुहोस् |
|----------|----------|
| "म आफ्नो वेब एप छिटो डिप्लोय गर्न चाहन्छु" | `azd up` |
| "मलाई एउटा स्टोरेज खाता मात्र बनाउनुपर्छ" | `az storage account create` |
| "म पूर्ण AI एप्लिकेसन बनाउँदै छु" | `azd init --template azure-search-openai-demo` |
| "मलाई कुनै निश्चित Azure स्रोत डिबग गर्नुपर्छ" | `az resource show` |
| "म आफ्नो कन्फिगर गरिएको प्रोडक्सन वातावरणमा डिप्लोय गर्न चाहन्छु" | यसअघि कन्फिगरेसन, पहुँच, लागत र सञ्चालनसम्बन्धी जाँचहरू समीक्षा गर्नुहोस्: `azd up --environment production` |

### यी सँगै काम गर्छन्!

AZD र Azure CLI का प्रमाणीकरण र कन्फिगरेसन छुट्टाछुट्टै हुन्छन्। प्रयोग गर्नुहोस् `azd auth login` AZD का लागि, र `az login` कुनै हुक वा डायग्नोस्टिक कमान्डलाई स्पष्ट रूपमा Azure CLI चाहिँदा। तपाईं दुवै प्रयोग गर्न सक्नुहुन्छ:
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 Awesome AZD मा टेम्प्लेटहरू खोज्नुहोस्

सुरुदेखि नबनाउनुहोस्! **Awesome AZD** डिप्लोय गर्न तयार टेम्प्लेटहरूको सामुदायिक संग्रह हो:

| स्रोत | विवरण |
|----------|-------------|
| 🔗 [**Awesome AZD ग्यालरी**](https://azure.github.io/awesome-azd/) | एक क्लिकमा डिप्लोय गर्न मिल्ने २०० भन्दा बढी टेम्प्लेटहरू हेर्नुहोस् |
| 🔗 [**टेम्प्लेट पेस गर्नुहोस्**](https://github.com/Azure/awesome-azd/issues) | समुदायमा आफ्नो टेम्प्लेट योगदान गर्नुहोस् |
| 🔗 [**GitHub रिपोजिटरी**](https://github.com/Azure/awesome-azd) | स्टार दिनुहोस् र स्रोत कोड हेर्नुहोस् |

### Awesome AZD का लोकप्रिय AI टेम्प्लेटहरू

प्रत्येक टेम्प्लेटका लागि छुट्टै खाली डाइरेक्टरी छान्नुहोस्; तलका कमान्डहरू एकअर्काका विकल्प हुन्। अन्त्यमा रहेको `.` ले त्यो डाइरेक्टरी प्रारम्भ गर्छ।

```bash
# RAG Chat with Microsoft Foundry Models + AI Search
azd init --template azure-search-openai-demo .

# Quick AI Chat Application
azd init --template openai-chat-app-quickstart .

# AI Agents with Foundry Agents
azd init --template get-started-with-ai-agents .
```

---

## 🎯 ३ चरणमा सुरु गर्नुहोस्

सुरु गर्नुअघि, तपाईंले डिप्लोय गर्न चाहेको टेम्प्लेटका लागि आफ्नो मेसिन तयार छ भनी सुनिश्चित गर्नुहोस्:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

कुनै आवश्यक जाँच असफल भएमा पहिले त्यसलाई सच्याउनुहोस् र त्यसपछि द्रुत सुरुवात जारी राख्नुहोस्।

### चरण १: AZD इन्स्टल गर्नुहोस् (२ मिनेट)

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

### चरण २: AZD का लागि प्रमाणीकरण गर्नुहोस्

```bash
# Optional if you plan to use Azure CLI commands directly in this course
az login

# Required for AZD workflows
azd auth login
```

तपाईंलाई कुन चाहिन्छ भन्ने निश्चित छैन भने, पूरा सेटअप प्रक्रिया यहाँ पछ्याउनुहोस् [इन्स्टलेसन र सेटअप](docs/chapter-01-foundation/installation.md#authentication-setup).

### चरण ३: आफ्नो पहिलो एप डिप्लोय गर्नुहोस्

```bash
# Initialize from a template
azd init --template todo-nodejs-mongo .

# Deploy to Azure (creates everything!)
azd up
```

**🎉 यत्ति नै हो!** तपाईंको एप अब Azure मा चलिरहेको छ।

### सफा गर्नुहोस् (नबिर्सनुहोस्!)

```bash
# Remove all resources when done experimenting
azd down --force --purge
```

---

## 📚 यो पाठ्यक्रम कसरी प्रयोग गर्ने

यो पाठ्यक्रम **क्रमिक सिकाइका लागि** बनाइएको हो—आफूलाई सहज लाग्ने ठाउँबाट सुरु गर्नुहोस् र क्रमशः अगाडि बढ्नुहोस्:

| तपाईंको अनुभव | यहाँ सुरु गर्नुहोस् |
|-----------------|------------|
| **Azure मा बिल्कुलै नयाँ** | [अध्याय १: आधार](#-chapter-1-foundation--quick-start) |
| **Azure थाहा छ, AZD मा नयाँ** | [अध्याय १: आधार](#-chapter-1-foundation--quick-start) |
| **AI एपहरू डिप्लोय गर्न चाहनुहुन्छ** | [अध्याय २: AI-प्रथम विकास](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| **व्यावहारिक अभ्यास गर्न चाहनुहुन्छ** | [🎓 अन्तरक्रियात्मक कार्यशाला](workshop/README.md) - ३–४ घण्टाको निर्देशित प्रयोगशाला |
| **प्रोडक्सन ढाँचाहरू चाहिन्छ** | [अध्याय ८: प्रोडक्सन र इन्टरप्राइज](#-chapter-8-production--enterprise-patterns) |

### द्रुत सेटअप

1. **यो रिपोजिटरी फोर्क गर्नुहोस्**: [![GitHub फोर्कहरू](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. **यसलाई क्लोन गर्नुहोस्**: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. **मद्दत लिनुहोस्**: [Azure Discord समुदाय](https://discord.com/invite/ByRwuEEgH4)

> **स्थानीय रूपमा क्लोन गर्न रुचाउनुहुन्छ?**

> यस रिपोजिटरीमा ५०+ भाषाका अनुवादहरू समावेश छन्, जसले डाउनलोडको आकार उल्लेखनीय रूपमा बढाउँछ। अनुवादहरूबिना क्लोन गर्न sparse checkout प्रयोग गर्नुहोस्:
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> यसले तपाईंलाई धेरै छिटो डाउनलोड गरेर पाठ्यक्रम पूरा गर्न आवश्यक पर्ने सबै कुरा दिन्छ।


## पाठ्यक्रमको अवलोकन

क्रमिक सिकाइका लागि तयार गरिएका संरचित अध्यायहरूमार्फत Azure Developer CLI (azd) मा निपुण बन्नुहोस्। **Microsoft Foundry एकीकरणसहित AI अनुप्रयोग परिनियोजनमा विशेष जोड।**

### आधुनिक विकासकर्ताहरूका लागि यो पाठ्यक्रम किन आवश्यक छ

AI वर्कलोडहरू परिनियोजन गर्ने विकासकर्ताहरूलाई सामान्यतया यी विषयमा मार्गदर्शन चाहिन्छ:
- जटिल बहु-सेवा AI संरचनाहरू
- उत्पादन वातावरणमा AI परिनियोजनका उत्कृष्ट अभ्यासहरू  
- Azure AI सेवा एकीकरण र कन्फिगरेसन
- AI वर्कलोडका लागि लागत अनुकूलन
- AI-विशिष्ट परिनियोजन समस्याहरूको समस्या निवारण

### सिकाइका उद्देश्यहरू

यो संरचित पाठ्यक्रम पूरा गरेपछि, तपाईं:
- **AZD का आधारभूत कुरा सिक्नुहुनेछ**: मुख्य अवधारणाहरू, स्थापना र कन्फिगरेसन
- **AI अनुप्रयोगहरू परिनियोजन गर्नुहुनेछ**: Microsoft Foundry सेवाहरूसँग AZD प्रयोग गर्नुहोस्
- **Infrastructure as Code लागू गर्नुहुनेछ**: Bicep टेम्प्लेटहरूद्वारा Azure स्रोतहरू व्यवस्थापन गर्नुहोस्
- **परिनियोजनको समस्या निवारण गर्नुहुनेछ**: सामान्य समस्याहरू समाधान गर्नुहोस् र त्रुटिहरू डिबग गर्नुहोस्
- **उत्पादनका लागि अनुकूलन गर्नुहुनेछ**: सुरक्षा, स्केलिङ, अनुगमन र लागत व्यवस्थापन
- **बहु-एजेन्ट समाधानहरू निर्माण गर्नुहुनेछ**: जटिल AI संरचनाहरू परिनियोजन गर्नुहोस्

## सुरु गर्नुअघि: खाताहरू, पहुँच र पूर्वधारणाहरू

अध्याय १ सुरु गर्नुअघि, निम्न कुराहरू तयार छन् भनी सुनिश्चित गर्नुहोस्। यस मार्गदर्शिकाका पछिल्ला स्थापना चरणहरूले यी आधारभूत कुराहरू पहिले नै पूरा भइसकेको मान्छन्।

- **Azure सदस्यता**: सुरु गर्नका लागि तपाईंले कामको वा आफ्नो खाताको विद्यमान सदस्यता प्रयोग गर्न सक्नुहुन्छ, वा [निःशुल्क परीक्षण](https://aka.ms/azurefreetrial) सिर्जना गर्न सक्नुहुन्छ।
- **Azure स्रोतहरू सिर्जना गर्ने अनुमति**: धेरैजसो अभ्यासका लागि, लक्षित सदस्यता वा स्रोत समूहमा कम्तीमा **Contributor** पहुँच हुनुपर्छ। केही अध्यायहरूमा तपाईंले स्रोत समूह, व्यवस्थित पहिचानहरू र RBAC असाइनमेन्टहरू सिर्जना गर्न सक्ने अपेक्षा पनि गरिएको हुन सक्छ।
- [**GitHub खाता**](https://github.com): यो रिपोजिटरीको फोर्क बनाउन, आफ्नै परिवर्तनहरू ट्र्याक गर्न र कार्यशालाका लागि GitHub Codespaces प्रयोग गर्न उपयोगी हुन्छ।
- **टेम्प्लेट रनटाइमका पूर्वआवश्यकताहरू**: केही टेम्प्लेटहरूलाई Node.js, Python, Java वा Docker जस्ता स्थानीय उपकरणहरू चाहिन्छ। हराइरहेका उपकरणहरू समयमै पत्ता लगाउन सुरु गर्नुअघि सेटअप भ्यालिडेटर चलाउनुहोस्।
- **टर्मिनलको आधारभूत परिचय**: तपाईं विशेषज्ञ हुनुपर्दैन, तर `git clone`, `azd auth login` र `azd up` जस्ता आदेशहरू चलाउन सहज हुनुपर्छ।

> **कुनै संस्थाको सदस्यतामा काम गर्दै हुनुहुन्छ?**
> यदि तपाईंको Azure वातावरण प्रशासकले व्यवस्थापन गर्छ भने, प्रयोग गर्ने योजना बनाएको सदस्यता वा स्रोत समूहमा स्रोतहरू परिनियोजन गर्न सक्नुहुन्छ भनी पहिले नै निश्चित गर्नुहोस्। नसक्ने भए, सुरु गर्नुअघि स्यान्डबक्स सदस्यता वा Contributor पहुँच माग्नुहोस्।

> **Azure मा नयाँ हुनुहुन्छ?**
> टेनन्ट-स्तरको स्वीकृतिका लागि पर्खनु नपरी अभ्यासहरू सुरुदेखि अन्त्यसम्म पूरा गर्न https://aka.ms/azurefreetrial मा आफ्नै Azure परीक्षण वा प्रयोगअनुसार भुक्तानी गर्ने सदस्यताबाट सुरु गर्नुहोस्।

## 🗺️ पाठ्यक्रम नक्सा: अध्यायअनुसार छिटो नेभिगेसन

प्रत्येक अध्यायमा सिकाइका उद्देश्यहरू, द्रुत सुरुवातहरू र अभ्यासहरू समेटिएको छुट्टै README छ:

| अध्याय | विषय | पाठहरू | अवधि | जटिलता |
|---------|-------|---------|----------|------------|
| **[अध्याय १: आधारभूत कुरा](docs/chapter-01-foundation/README.md)** | सुरुवात | [AZD का आधारभूत कुरा](docs/chapter-01-foundation/azd-basics.md) &#124; [स्थापना](docs/chapter-01-foundation/installation.md) &#124; [पहिलो परियोजना](docs/chapter-01-foundation/first-project.md) | 30-45 मिनेट | ⭐ |
| **[अध्याय २: AI विकास](docs/chapter-02-ai-development/README.md)** | AI-प्रथम अनुप्रयोगहरू | [Foundry एकीकरण](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [AI एजेन्टहरू](docs/chapter-02-ai-development/agents.md) &#124; [मोडेल परिनियोजन](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [कार्यशाला](docs/chapter-02-ai-development/ai-workshop-lab.md) | 1-2 घण्टा | ⭐⭐ |
| **[अध्याय ३: कन्फिगरेसन](docs/chapter-03-configuration/README.md)** | प्रमाणीकरण र सुरक्षा | [कन्फिगरेसन](docs/chapter-03-configuration/configuration.md) &#124; [प्रमाणीकरण र सुरक्षा](docs/chapter-03-configuration/authsecurity.md) | 45-60 मिनेट | ⭐⭐ |
| **[अध्याय ४: पूर्वाधार](docs/chapter-04-infrastructure/README.md)** | IaC र परिनियोजन | [परिनियोजन मार्गदर्शिका](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [प्रावधान](docs/chapter-04-infrastructure/provisioning.md) | 1-1.5 घण्टा | ⭐⭐⭐ |
| **[अध्याय ५: बहु-एजेन्ट](docs/chapter-05-multi-agent/README.md)** | AI एजेन्ट समाधानहरू | [रिटेल परिदृश्य](examples/retail-scenario.md) &#124; [समन्वयका ढाँचाहरू](docs/chapter-06-pre-deployment/coordination-patterns.md) | 2-3 घण्टा | ⭐⭐⭐⭐ |
| **[अध्याय ६: परिनियोजनपूर्व](docs/chapter-06-pre-deployment/README.md)** | योजना र प्रमाणीकरण | [पूर्व-जाँचहरू](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [क्षमता योजना](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [SKU छनोट](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [App Insights](docs/chapter-06-pre-deployment/application-insights.md) | 1 घण्टा | ⭐⭐ |
| **[अध्याय ७: समस्या निवारण](docs/chapter-07-troubleshooting/README.md)** | डिबग र समाधान | [सामान्य समस्याहरू](docs/chapter-07-troubleshooting/common-issues.md) &#124; [डिबगिङ](docs/chapter-07-troubleshooting/debugging.md) &#124; [AI समस्याहरू](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | 1-1.5 घण्टा | ⭐⭐ |
| **[अध्याय ८: उत्पादन](docs/chapter-08-production/README.md)** | उद्यम ढाँचाहरू | [उत्पादन अभ्यासहरू](docs/chapter-08-production/production-ai-practices.md) | 2-3 घण्टा | ⭐⭐⭐⭐ |
| **[🎓 कार्यशाला](workshop/README.md)** | प्रयोगात्मक अभ्यासशाला | [परिचय](workshop/docs/instructions/0-Introduction.md) &#124; [छनोट](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [प्रमाणीकरण](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [विघटन](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [कन्फिगरेसन](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [अनुकूलन](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [स्रोत हटाउने](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [समापन](workshop/docs/instructions/7-Wrap-up.md) | 3-4 घण्टा | ⭐⭐ |

**पाठ्यक्रमको कुल अवधि:** ~10-14 घण्टा | **सीपको प्रगति:** शुरुआती → उत्पादनका लागि तयार

---

## 📚 सिकाइका अध्यायहरू

*आफ्नो अनुभवको स्तर र लक्ष्यका आधारमा सिकाइको मार्ग छान्नुहोस्*

### 🚀 अध्याय १: आधारभूत कुरा र द्रुत सुरुवात
**पूर्वआवश्यकताहरू**: Azure सदस्यता, कमान्ड लाइनको आधारभूत ज्ञान  
**अवधि**: 30-45 मिनेट  
**जटिलता**: ⭐

#### तपाईंले के सिक्नुहुनेछ
- Azure Developer CLI का आधारभूत कुराहरू बुझ्ने
- आफ्नो प्लेटफर्ममा AZD स्थापना गर्ने
- पहिलो सफल परिनियोजन गर्ने

#### सिकाइका स्रोतहरू
- **🎯 यहाँबाट सुरु गर्नुहोस्**: [Azure Developer CLI के हो?](#-what-is-azure-developer-cli-azd)
- **📖 सिद्धान्त**: [AZD का आधारभूत कुरा](docs/chapter-01-foundation/azd-basics.md) - मुख्य अवधारणा र शब्दावली
- **⚙️ सेटअप**: [स्थापना र सेटअप](docs/chapter-01-foundation/installation.md) - प्लेटफर्मअनुसारका मार्गदर्शिकाहरू
- **🛠️ प्रयोगात्मक अभ्यास**: [तपाईंको पहिलो परियोजना](docs/chapter-01-foundation/first-project.md) - चरणबद्ध ट्युटोरियल
- **📋 द्रुत सन्दर्भ**: [कमान्ड सन्दर्भ-पत्र](resources/cheat-sheet.md)

#### व्यावहारिक अभ्यासहरू
```bash
# Quick installation check
azd version

# Deploy your first application
azd init --template todo-nodejs-mongo .
azd up
```

**💡 अध्यायको नतिजा**: AZD प्रयोग गरेर Azure मा सरल वेब अनुप्रयोग सफलतापूर्वक परिनियोजन गर्ने

**✅ सफलताको प्रमाणीकरण:**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd init --template todo-nodejs-mongo  # Initializes project
azd up                  # Deploys to Azure
azd show                # Displays running app URL
# Application opens in browser and works
azd down --force --purge  # Cleans up resources
```

**📊 लाग्ने समय:** 30-45 मिनेट  
**📈 त्यसपछि सीपको स्तर:** आधारभूत अनुप्रयोगहरू स्वतन्त्र रूपमा परिनियोजन गर्न सक्नुहुन्छ

---

### 🤖 अध्याय २: AI-प्रथम विकास (AI विकासकर्ताहरूका लागि सिफारिस गरिएको)
**पूर्वआवश्यकताहरू**: अध्याय १ पूरा गरेको  
**अवधि**: 1-2 घण्टा  
**जटिलता**: ⭐⭐

#### तपाईंले के सिक्नुहुनेछ
- AZD सँग Microsoft Foundry एकीकरण
- AI-सञ्चालित अनुप्रयोगहरू परिनियोजन गर्ने
- AI सेवा कन्फिगरेसनहरू बुझ्ने

#### सिकाइका स्रोतहरू
- **🎯 यहाँबाट सुरु गर्नुहोस्**: [Microsoft Foundry एकीकरण](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 AI एजेन्टहरू**: [AI एजेन्ट मार्गदर्शिका](docs/chapter-02-ai-development/agents.md) - AZD सँग बुद्धिमान एजेन्टहरू परिनियोजन गर्नुहोस्
- **📖 ढाँचाहरू**: [AI मोडेल परिनियोजन](docs/chapter-02-ai-development/ai-model-deployment.md) - AI मोडेलहरू परिनियोजन र व्यवस्थापन गर्नुहोस्
- **🛠️ कार्यशाला**: [AI कार्यशाला अभ्यासशाला](docs/chapter-02-ai-development/ai-workshop-lab.md) - आफ्ना AI समाधानहरूलाई AZD-तयार बनाउनुहोस्
- **🎥 अन्तर्क्रियात्मक मार्गदर्शिका**: [कार्यशालाका सामग्रीहरू](workshop/README.md) - MkDocs * DevContainer Environment सहित ब्राउजरमा आधारित सिकाइ
- **📋 टेम्प्लेटहरू**: [Microsoft Foundry टेम्प्लेटहरू](#featured-microsoft-foundry-templates)
- **📝 उदाहरणहरू**: [AZD परिनियोजनका उदाहरणहरू](examples/README.md)

#### व्यावहारिक अभ्यासहरू
```bash
# Deploy your first AI application
azd init --template azure-search-openai-demo .
azd up

# Try additional AI templates
azd init --template openai-chat-app-quickstart .
azd init --template agent-openai-python-prompty .
```

**💡 अध्यायको नतिजा**: RAG क्षमतासहितको AI-सञ्चालित च्याट अनुप्रयोग परिनियोजन र कन्फिगर गर्ने

**✅ सफलताको प्रमाणीकरण:**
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

**📊 लाग्ने समय:** 1-2 घण्टा  
**📈 त्यसपछि सीपको स्तर:** AI सिकाइ अनुप्रयोगहरू परिनियोजन गर्न र उत्पादनका लागि तयारी गर्दा आवश्यक पर्ने थप कुराहरू पहिचान गर्न सक्नुहुन्छ
**💰 लागतसम्बन्धी सचेतना:** विकासका लागि $80-150/महिना र उत्पादनका लागि $300-3500/महिना लागत बुझ्नुहोस्

#### 💰 AI परिनियोजनका लागतसम्बन्धी विचारहरू

**विकास वातावरण (अनुमानित $80-150/महिना):**
- Microsoft Foundry Models (प्रयोगअनुसार भुक्तानी): $0-50/महिना (टोकन प्रयोगका आधारमा)
- AI Search (Basic tier): $75/महिना
- Container Apps (Consumption): $0-20/महिना
- Storage (Standard): $1-5/महिना

**उत्पादन वातावरण (अनुमानित $300-3,500+/महिना):**
- Microsoft Foundry Models (स्थिर कार्यसम्पादनका लागि PTU): $3,000+/महिना वा उच्च मात्रामा प्रयोगअनुसार भुक्तानी
- AI Search (Standard tier): $250/महिना
- Container Apps (Dedicated): $50-100/महिना
- Application Insights: $5-50/महिना
- Storage (Premium): $10-50/महिना

**💡 लागत अनुकूलनका सुझावहरू:**
- मोडेल इन्फरेन्सिङको मूल्य र खाताअनुसारका क्रेडिट जाँच्नुहोस्; Azure OpenAI मा सबैका लागि लागू हुने ५०,००० टोकनको मासिक निःशुल्क सुविधा समावेश छैन
- चयन गरिएको वातावरण समीक्षा गरेपछि, स्रोतहरू आवश्यक नरहेमा मेटाउन `azd down` चलाउनुहोस्
- प्रयोगमा आधारित बिलिङबाट सुरु गर्नुहोस्, उत्पादनका लागि मात्र PTU मा स्तरोन्नति गर्नुहोस्
- योजनाबद्ध पूर्वाधार जाँच्न `azd provision --preview` प्रयोग गर्नुहोस्, त्यसपछि Azure Pricing Calculator बाट बनेका स्रोतहरूको मूल्य निकाल्नुहोस्
- स्वतः-स्केलिङ सक्षम गर्नुहोस्: वास्तविक प्रयोगका लागि मात्र भुक्तानी गर्नुहोस्

**लागत अनुगमन:**
```bash
# Inspect planned resources (this does not calculate prices)
azd provision --preview

# Monitor actual costs in Azure Portal
az consumption budget list --resource-group <your-rg>
```

---

### ⚙️ अध्याय ३: कन्फिगरेसन र प्रमाणीकरण
**पूर्वआवश्यकताहरू**: अध्याय १ पूरा गरेको  
**अवधि**: 45-60 मिनेट  
**जटिलता**: ⭐⭐

#### तपाईंले के सिक्नुहुनेछ
- वातावरण कन्फिगरेसन र व्यवस्थापन
- प्रमाणीकरण र सुरक्षाका उत्कृष्ट अभ्यासहरू
- स्रोतको नामकरण र संगठन

#### सिकाइका स्रोतहरू
- **📖 कन्फिगरेसन**: [कन्फिगरेसन मार्गदर्शिका](docs/chapter-03-configuration/configuration.md) - वातावरण सेटअप
- **🔐 सुरक्षा**: [प्रमाणीकरणका ढाँचाहरू र व्यवस्थित पहिचान](docs/chapter-03-configuration/authsecurity.md) - प्रमाणीकरणका ढाँचाहरू
- **📝 उदाहरणहरू**: [डेटाबेस अनुप्रयोगको उदाहरण](examples/database-app/README.md) - AZD डेटाबेसका उदाहरणहरू

#### व्यावहारिक अभ्यासहरू
- धेरै वातावरणहरू (dev, staging, prod) कन्फिगर गर्नुहोस्
- व्यवस्थित पहिचान प्रमाणीकरण सेटअप गर्नुहोस्
- वातावरणअनुसारका कन्फिगरेसनहरू लागू गर्नुहोस्

**💡 अध्यायको नतिजा**: उपयुक्त प्रमाणीकरण र सुरक्षासहित धेरै वातावरणहरू व्यवस्थापन गर्ने

---

### 🏗️ अध्याय ४: Infrastructure as Code र परिनियोजन
**पूर्वआवश्यकताहरू**: अध्याय १-३ पूरा गरेको  
**अवधि**: 1-1.5 घण्टा  
**जटिलता**: ⭐⭐⭐

#### तपाईंले के सिक्नुहुनेछ
- उन्नत परिनियोजन ढाँचाहरू
- Bicep मार्फत Infrastructure as Code
- स्रोत प्रावधान रणनीतिहरू

#### सिकाइका स्रोतहरू
- **📖 परिनियोजन**: [परिनियोजन मार्गदर्शिका](docs/chapter-04-infrastructure/deployment-guide.md) - सम्पूर्ण कार्यप्रवाहहरू
- **🏗️ प्रावधान**: [स्रोतहरूको प्रावधान](docs/chapter-04-infrastructure/provisioning.md) - Azure स्रोत व्यवस्थापन
- **📝 उदाहरणहरू**: [Container App को उदाहरण](../../examples/container-app) - कन्टेनरमा राखिएका परिनियोजनहरू

#### व्यावहारिक अभ्यासहरू
- अनुकूलित Bicep टेम्प्लेटहरू सिर्जना गर्नुहोस्
- बहु-सेवा अनुप्रयोगहरू परिनियोजन गर्नुहोस्
- नीलो-हरियो परिनियोजन रणनीतिहरू लागू गर्नुहोस्

**💡 अध्यायको नतिजा**: अनुकूलित पूर्वाधार टेम्प्लेटहरू प्रयोग गरेर जटिल बहु-सेवा अनुप्रयोगहरू परिनियोजन गर्ने

---

### 🎯 अध्याय ५: बहु-एजेन्ट AI समाधानहरू (उन्नत)
**पूर्वआवश्यकताहरू**: अध्याय १-२ पूरा गरेको  
**अवधि**: 2-3 घण्टा  
**जटिलता**: ⭐⭐⭐⭐

#### तपाईंले के सिक्नुहुनेछ
- बहु-एजेन्ट संरचनाका ढाँचाहरू
- एजेन्टहरूको संयोजन र समन्वय
- उत्पादनका लागि तयार AI परिनियोजनहरू

#### सिकाइका स्रोतहरू
- **🤖 विशेष डिजाइन**: [खुदरा बहु-एजेन्ट समाधान](examples/retail-scenario.md) - पूर्ण अनुप्रयोग होइन, आर्किटेक्चरको खाका
- **🛠️ ARM टेम्प्लेटहरू**: [ARM टेम्प्लेट प्याकेज](../../examples/retail-multiagent-arm-template) - पूर्वाधारको आधार संरचना; आवश्यक पूर्वसर्तहरू र छुटेका अनुप्रयोग घटकहरू समीक्षा गर्नुहोस्
- **📖 आर्किटेक्चर**: [बहु-एजेन्ट समन्वयका ढाँचाहरू](docs/chapter-06-pre-deployment/coordination-patterns.md) - ढाँचाहरू

#### व्यावहारिक अभ्यासहरू
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 अध्यायको उपलब्धि**: बहु-एजेन्ट डिजाइन बुझ्नुहोस् र पूर्वाधारको आधार संरचनाभन्दा बाहिर आवश्यक कार्यान्वयन, प्रमाणीकरण र सञ्चालनसम्बन्धी काम पहिचान गर्नुहोस्

---

### 🔍 अध्याय 6: डिप्लोयमेन्टपूर्व प्रमाणीकरण र योजना
**पूर्वसर्तहरू**: अध्याय 4 पूरा भएको हुनुपर्छ  
**अवधि**: 1 घण्टा  
**जटिलता**: ⭐⭐

#### तपाईंले के सिक्नुहुनेछ
- क्षमता योजना र स्रोत प्रमाणीकरण
- SKU छनोट रणनीतिहरू
- उडानपूर्व जाँचहरू र स्वचालन

#### सिकाइ स्रोतहरू
- **📊 योजना**: [क्षमता योजना](docs/chapter-06-pre-deployment/capacity-planning.md) - स्रोत प्रमाणीकरण
- **💰 छनोट**: [SKU छनोट](docs/chapter-06-pre-deployment/sku-selection.md) - लागत-प्रभावकारी विकल्पहरू
- **✅ प्रमाणीकरण**: [उडानपूर्व जाँचहरू](docs/chapter-06-pre-deployment/preflight-checks.md) - स्वचालित स्क्रिप्टहरू

#### व्यावहारिक अभ्यासहरू
- क्षमता प्रमाणीकरण स्क्रिप्टहरू चलाउनुहोस्
- लागतका लागि SKU छनोटहरू अनुकूलित गर्नुहोस्
- स्वचालित डिप्लोयमेन्टपूर्व जाँचहरू कार्यान्वयन गर्नुहोस्

**💡 अध्यायको उपलब्धि**: कार्यान्वयन गर्नुअघि डिप्लोयमेन्टहरू प्रमाणीकरण र अनुकूलित गर्नुहोस्

---

### 🚨 अध्याय 7: समस्या निवारण र डिबगिङ
**पूर्वसर्तहरू**: कुनै पनि डिप्लोयमेन्ट अध्याय पूरा भएको हुनुपर्छ  
**अवधि**: 1-1.5 घण्टा  
**जटिलता**: ⭐⭐

#### तपाईंले के सिक्नुहुनेछ
- व्यवस्थित डिबगिङ विधिहरू
- सामान्य समस्याहरू र समाधानहरू
- AI-विशिष्ट समस्या निवारण

#### सिकाइ स्रोतहरू
- **🔧 सामान्य समस्याहरू**: [सामान्य समस्याहरू](docs/chapter-07-troubleshooting/common-issues.md) - प्रायः सोधिने प्रश्नहरू र समाधानहरू
- **🕵️ डिबगिङ**: [डिबगिङ मार्गदर्शिका](docs/chapter-07-troubleshooting/debugging.md) - चरणबद्ध रणनीतिहरू
- **🤖 AI समस्याहरू**: [AI-विशिष्ट समस्या निवारण](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - AI सेवाका समस्याहरू

#### व्यावहारिक अभ्यासहरू
- डिप्लोयमेन्ट असफलताहरूको निदान गर्नुहोस्
- प्रमाणीकरणसम्बन्धी समस्याहरू समाधान गर्नुहोस्
- AI सेवा जडानको डिबगिङ गर्नुहोस्

**💡 अध्यायको उपलब्धि**: सामान्य डिप्लोयमेन्ट समस्याहरूको स्वतन्त्र रूपमा निदान र समाधान गर्नुहोस्

---

### 🏢 अध्याय 8: उत्पादन र उद्यम ढाँचाहरू
**पूर्वसर्तहरू**: अध्याय 1-4 पूरा भएका हुनुपर्छ  
**अवधि**: 2-3 घण्टा  
**जटिलता**: ⭐⭐⭐⭐

#### तपाईंले के सिक्नुहुनेछ
- उत्पादन डिप्लोयमेन्ट रणनीतिहरू
- उद्यम सुरक्षा ढाँचाहरू
- अनुगमन र लागत अनुकूलन

#### सिकाइ स्रोतहरू
- **🏭 उत्पादन**: [उत्पादन AI का उत्कृष्ट अभ्यासहरू](docs/chapter-08-production/production-ai-practices.md) - उद्यम ढाँचाहरू
- **📝 उदाहरणहरू**: [माइक्रोसर्भिसेस उदाहरण](../../examples/microservices) - जटिल आर्किटेक्चरहरू
- **📊 अनुगमन**: [Application Insights एकीकरण](docs/chapter-06-pre-deployment/application-insights.md) - अनुगमन

#### व्यावहारिक अभ्यासहरू
- उद्यम सुरक्षा ढाँचाहरू कार्यान्वयन गर्नुहोस्
- व्यापक अनुगमन सेटअप गर्नुहोस्
- उचित सुशासनसहित उत्पादन वातावरणमा डिप्लोय गर्नुहोस्

**💡 अध्यायको उपलब्धि**: पूर्ण उत्पादन क्षमतासहित उद्यमका लागि तयार अनुप्रयोगहरू डिप्लoy गर्नुहोस्

---

## 🎓 कार्यशालाको अवलोकन: व्यावहारिक सिकाइ अनुभव

> **⚠️ कार्यशालाको अवस्था: विकासको क्रममा**  
> कार्यशालाका सामग्रीहरू हाल विकास र परिष्कृत गर्ने क्रममा छन्। मुख्य मोड्युलहरू कार्यशील छन्, तर केही उन्नत खण्डहरू अपूरा छन्। हामी सबै सामग्री पूरा गर्न सक्रिय रूपमा काम गरिरहेका छौँ। [प्रगति हेर्नुहोस् →](workshop/README.md)

### अन्तरक्रियात्मक कार्यशाला सामग्रीहरू
**ब्राउजरमा आधारित उपकरण र निर्देशित अभ्यासहरूसहितको व्यापक व्यावहारिक सिकाइ**

हाम्रा कार्यशाला सामग्रीहरूले माथिको अध्यायमा आधारित पाठ्यक्रमलाई पूरक बनाउने संरचित, अन्तरक्रियात्मक सिकाइ अनुभव प्रदान गर्छन्। कार्यशाला स्व-गति सिकाइ र प्रशिक्षकद्वारा सञ्चालित सत्रहरू दुवैका लागि डिजाइन गरिएको हो।

#### 🛠️ कार्यशालाका विशेषताहरू
- **ब्राउजरमा आधारित इन्टरफेस**: खोज, प्रतिलिपि र थिम सुविधाहरूसहितको पूर्ण MkDocs-सञ्चालित कार्यशाला
- **GitHub Codespaces एकीकरण**: एक-क्लिकमा विकास वातावरण सेटअप
- **संरचित सिकाइ मार्ग**: 8-मोड्युलका निर्देशित अभ्यासहरू (कुल 3-4 घण्टा)
- **क्रमिक कार्यविधि**: परिचय → छनोट → प्रमाणीकरण → संरचना विश्लेषण → कन्फिगरेसन → अनुकूलन → हटाउने → समापन
- **अन्तरक्रियात्मक DevContainer वातावरण**: पूर्व-कन्फिगर गरिएका उपकरणहरू र निर्भरताहरू

#### 📚 कार्यशाला मोड्युल संरचना
कार्यशालाले **8-मोड्युलको क्रमिक कार्यविधि** अपनाउँछ, जसले तपाईंलाई अन्वेषणदेखि डिप्लोयमेन्टमा दक्षतासम्म पुर्‍याउँछ:

| मोड्युल | विषय | तपाईंले के गर्नुहुनेछ | अवधि |
|--------|-------|----------------|----------|
| **0. परिचय** | कार्यशालाको अवलोकन | सिकाइका उद्देश्य, पूर्वसर्तहरू र कार्यशालाको संरचना बुझ्नुहोस् | 15 मिनेट |
| **1. छनोट** | टेम्प्लेट खोज | AZD टेम्प्लेटहरू अन्वेषण गर्नुहोस् र आफ्नो अवस्थाका लागि उपयुक्त AI टेम्प्लेट छान्नुहोस् | 20 मिनेट |
| **2. प्रमाणीकरण** | डिप्लोय र जाँच गर्नुहोस् | `azd up` प्रयोग गरेर टेम्प्लेट डिप्लोय गर्नुहोस् र पूर्वाधारले काम गर्छ भनी प्रमाणीकरण गर्नुहोस् | 30 मिनेट |
| **3. संरचना विश्लेषण** | संरचना बुझ्नुहोस् | टेम्प्लेटको आर्किटेक्चर, Bicep फाइलहरू र कोडको संगठन अन्वेषण गर्न GitHub Copilot प्रयोग गर्नुहोस् | 30 मिनेट |
| **4. कन्फिगरेसन** | azure.yaml को गहन अध्ययन | `azure.yaml` कन्फिगरेसन, जीवनचक्र हुकहरू र वातावरणीय चलहरूमा दक्षता हासिल गर्नुहोस् | 30 मिनेट |
| **5. अनुकूलन** | यसलाई आफ्नै बनाउनुहोस् | AI Search, ट्रेसिङ र मूल्याङ्कन सक्षम गर्नुहोस्, र आफ्नो अवस्थाका लागि अनुकूलित गर्नुहोस् | 45 मिनेट |
| **6. हटाउने** | सफा गर्नुहोस् | `azd down --purge` प्रयोग गरेर स्रोतहरू सुरक्षित रूपमा हटाउनुहोस् | 15 मिनेट |
| **7. समापन** | आगामी चरणहरू | हासिल गरेका उपलब्धि र मुख्य अवधारणाहरूको समीक्षा गर्नुहोस्, र आफ्नो सिकाइ यात्रा जारी राख्नुहोस् | 15 मिनेट |

**कार्यशालाको प्रवाह:**
```
Introduction → Selection → Validation → Deconstruction → Configuration → Customization → Teardown → Wrap-up
     ↓            ↓           ↓              ↓               ↓              ↓            ↓           ↓
  Overview    Find the     Deploy &      Explore        Master         Customize     Clean up    Review &
             right        verify        code &        azure.yaml      for your      resources   next steps
             template                   structure                     scenario
```

#### 🚀 कार्यशालाको सुरुवात
```bash
# Option 1: GitHub Codespaces (Recommended)
# Click "Code" → "Create codespace on main" in the repository

# Option 2: Local Development
git clone https://github.com/microsoft/azd-for-beginners.git
cd azd-for-beginners/workshop
# Follow the setup instructions in workshop/README.md
```

#### 🎯 कार्यशालाबाट प्राप्त हुने सिकाइका उपलब्धिहरू
कार्यशाला पूरा गरेपछि सहभागीहरूले:
- **उत्पादनका लागि तयार AI अनुप्रयोगहरू डिप्लोय गर्नेछन्**: Microsoft Foundry सेवाहरूसँग AZD प्रयोग गर्नेछन्
- **बहु-एजेन्ट आर्किटेक्चरमा दक्षता हासिल गर्नेछन्**: समन्वित AI एजेन्ट समाधानहरू कार्यान्वयन गर्नेछन्
- **सुरक्षाका उत्कृष्ट अभ्यासहरू कार्यान्वयन गर्नेछन्**: प्रमाणीकरण र पहुँच नियन्त्रण कन्फिगर गर्नेछन्
- **विस्तारका लागि अनुकूलन गर्नेछन्**: लागत-प्रभावकारी, उच्च कार्यसम्पादनयुक्त डिप्लोयमेन्टहरू डिजाइन गर्नेछन्
- **डिप्लोयमेन्टका समस्याहरूको निवारण गर्नेछन्**: सामान्य समस्याहरू स्वतन्त्र रूपमा समाधान गर्नेछन्

#### 📖 कार्यशालाका स्रोतहरू
- **🎥 अन्तरक्रियात्मक मार्गदर्शिका**: [कार्यशाला सामग्रीहरू](workshop/README.md) - ब्राउजरमा आधारित सिकाइ वातावरण
- **📋 मोड्युलअनुसारका निर्देशनहरू**:
  - [0. परिचय](workshop/docs/instructions/0-Introduction.md) - कार्यशालाको अवलोकन र उद्देश्यहरू
  - [1. छनोट](workshop/docs/instructions/1-Select-AI-Template.md) - AI टेम्प्लेटहरू खोज्नुहोस् र छान्नुहोस्
  - [2. प्रमाणीकरण](workshop/docs/instructions/2-Validate-AI-Template.md) - टेम्प्लेटहरू डिप्लोय र प्रमाणीकरण गर्नुहोस्
  - [3. संरचना विश्लेषण](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - टेम्प्लेटको आर्किटेक्चर अन्वेषण गर्नुहोस्
  - [4. कन्फिगरेसन](workshop/docs/instructions/4-Configure-AI-Template.md) - azure.yaml मा दक्षता हासिल गर्नुहोस्
  - [5. अनुकूलन](workshop/docs/instructions/5-Customize-AI-Template.md) - आफ्नो अवस्थाका लागि अनुकूलित गर्नुहोस्
  - [6. हटाउने](workshop/docs/instructions/6-Teardown-Infrastructure.md) - स्रोतहरू सफा गर्नुहोस्
  - [7. समापन](workshop/docs/instructions/7-Wrap-up.md) - समीक्षा र आगामी चरणहरू
- **🛠️ AI कार्यशाला प्रयोगशाला**: [AI कार्यशाला प्रयोगशाला](docs/chapter-02-ai-development/ai-workshop-lab.md) - AI-केन्द्रित अभ्यासहरू
- **💡 द्रुत सुरुवात**: [कार्यशाला सेटअप मार्गदर्शिका](workshop/README.md#browser-based-guide) - वातावरण कन्फिगरेसन

**यीका लागि उपयुक्त**: कर्पोरेट तालिम, विश्वविद्यालयका पाठ्यक्रम, स्व-गति सिकाइ र विकासकर्ता बुटक्याम्पहरू।

---

## 📖 गहिरो अध्ययन: AZD का क्षमताहरू

आधारभूत कुराभन्दा पर, AZD ले उत्पादन डिप्लोयमेन्टका लागि शक्तिशाली सुविधाहरू प्रदान गर्छ:

- **टेम्प्लेटमा आधारित डिप्लोयमेन्टहरू** - सामान्य अनुप्रयोग ढाँचाहरूका लागि पूर्वनिर्मित टेम्प्लेटहरू प्रयोग गर्नुहोस्
- **कोडका रूपमा पूर्वाधार** - Bicep वा Terraform प्रयोग गरेर Azure स्रोतहरू व्यवस्थापन गर्नुहोस्  
- **एकीकृत कार्यप्रवाहहरू** - अनुप्रयोगहरू सहज रूपमा प्रावधान गर्नुहोस्, डिप्लोय गर्नुहोस् र अनुगमन गर्नुहोस्
- **विकासकर्तामैत्री** - विकासकर्ताको उत्पादकता र अनुभवका लागि अनुकूलित

### **AZD + Microsoft Foundry: AI डिप्लोयमेन्टका लागि उत्कृष्ट**

**AI समाधानहरूका लागि AZD किन?** AZD ले AI विकासकर्ताहरूले सामना गर्ने मुख्य चुनौतीहरू समाधान गर्छ:

- **AI-तयार टेम्प्लेटहरू** - Microsoft Foundry Models, Azure AI Services र ML वर्कलोडहरूका लागि पूर्व-कन्फिगर गरिएका टेम्प्लेटहरू
- **सुरक्षित AI डिप्लोयमेन्टहरू** - AI सेवाहरू, API कुञ्जीहरू र मोडेल एन्डपोइन्टहरूका लागि अन्तर्निर्मित सुरक्षा ढाँचाहरू  
- **उत्पादन AI ढाँचाहरू** - विस्तारयोग्य, लागत-प्रभावकारी AI अनुप्रयोग डिप्लोयमेन्टका लागि उत्कृष्ट अभ्यासहरू
- **सुरुदेखि अन्त्यसम्मका AI कार्यप्रवाहहरू** - उचित अनुगमनसहित मोडेल विकासदेखि उत्पादन डिप्लोयमेन्टसम्म
- **लागत अनुकूलन** - AI वर्कलोडहरूका लागि स्मार्ट स्रोत विनियोजन र विस्तार रणनीतिहरू
- **Microsoft Foundry एकीकरण** - Microsoft Foundry मोडेल क्याटलग र एन्डपोइन्टहरूसँग सहज जडान

---

## 🎯 टेम्प्लेट र उदाहरणहरूको पुस्तकालय

### विशेष: Microsoft Foundry टेम्प्लेटहरू
**AI अनुप्रयोगहरू डिप्लोय गर्दै हुनुहुन्छ भने यहाँबाट सुरु गर्नुहोस्!**

> **टिप्पणी:** यी टेम्प्लेटहरूले विभिन्न AI ढाँचाहरू देखाउँछन्। केही बाह्य Azure Samples हुन् भने अरू स्थानीय कार्यान्वयनहरू हुन्।

| टेम्प्लेट | अध्याय | जटिलता | सेवाहरू | प्रकार |
|----------|---------|------------|----------|------|
| [**AI च्याट सुरु गर्नुहोस्**](https://github.com/Azure-Samples/get-started-with-ai-chat) | अध्याय 2 | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | बाह्य |
| [**AI एजेन्टहरू सुरु गर्नुहोस्**](https://github.com/Azure-Samples/get-started-with-ai-agents) | अध्याय 2 | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| बाह्य |
| [**Azure Search + OpenAI डेमो**](https://github.com/Azure-Samples/azure-search-openai-demo) | अध्याय 2 | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (पूर्वनिर्धारित) + Storage | बाह्य |
| [**OpenAI Chat App द्रुत सुरुवात**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | अध्याय 2 | ⭐ | AzureOpenAI + Container Apps + Application Insights | बाह्य |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | अध्याय 5 | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | बाह्य |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | अध्याय 8 | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | बाह्य |
| [**खुद्रा बहु-एजेन्ट समाधान**](examples/retail-scenario.md) | अध्याय 5 | ⭐⭐⭐⭐ | प्रस्तावित आर्किटेक्चर र पूर्वाधारको आधार संरचना; अनुप्रयोग कार्यान्वयन आवश्यक | **स्थानीय खाका** |

### विशेष: पूर्ण सिकाइ परिदृश्यहरू
**सिकाइका अध्यायहरूसँग सम्बन्धित उत्पादनका लागि तयार अनुप्रयोग टेम्प्लेटहरू**

| टेम्प्लेट | सिकाइ अध्याय | जटिलता | मुख्य सिकाइ |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | अध्याय 2 | ⭐ | आधारभूत AI डिप्लोयमेन्ट ढाँचाहरू |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | अध्याय 2 | ⭐⭐ | Azure AI Search प्रयोग गरेर RAG कार्यान्वयन |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | अध्याय 2 | ⭐⭐ | एजेन्ट-आधारित च्याट र नमुनाका लागि विशिष्ट मूल्याङ्कन परीक्षणहरू |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | अध्याय 5 | ⭐⭐⭐ | एजेन्ट फ्रेमवर्क र फङ्सन कलिङ |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | अध्याय 8 | ⭐⭐⭐ | उद्यम AI संयोजन |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | अध्याय 5 | ⭐⭐⭐⭐ | Customer र Inventory एजेन्टहरू भएको बहु-एजेन्ट आर्किटेक्चर |

### उदाहरणको प्रकारअनुसार सिकाइ

> **📌 स्थानीय बनाम बाह्य उदाहरणहरू:**  
> **स्थानीय उदाहरणहरू** (यो रिपोमा) = कार्यान्वयनको अवस्था र पूर्वसर्तहरू जान्न उदाहरणको README हेर्नुहोस्
> **बाह्य उदाहरणहरू** (Azure Samples) = लिङ्क गरिएका रिपोजिटरीहरूबाट क्लोन गर्नुहोस्

#### स्थानीय उदाहरणहरू (प्रयोगका लागि तयार)
- [**खुद्रा बहु-एजेन्ट समाधान**](examples/retail-scenario.md) - ARM पूर्वाधारको आधार संरचनासहितको आर्किटेक्चर खाका
  - प्रस्तावित Customer र Inventory एजेन्टका भूमिका
  - अनुगमन, मूल्याङ्कन र अनुप्रयोगको कोड कार्यान्वयन तथा प्रमाणीकरण गर्नुपर्छ
  - स्रोतहरू प्रावधान गर्नु मात्रले कार्यशील खुद्रा अनुप्रयोग बन्दैन

#### स्थानीय उदाहरणहरू - कन्टेनर अनुप्रयोगहरू (अध्याय 2-5)
**यस रिपोजिटरीमा कन्टेनर डिप्लोयमेन्टका व्यापक उदाहरणहरू:**
- [**Container App उदाहरणहरू**](examples/container-app/README.md) - कन्टेनराइज गरिएका डिप्लोयमेन्टहरूको पूर्ण मार्गदर्शिका
  - [साधारण Flask API](../../examples/container-app/simple-flask-api) - शून्यसम्म विस्तार हुने आधारभूत REST API
  - [माइक्रोसर्भिसेस आर्किटेक्चर](../../examples/container-app/microservices) - दुई सेवाहरूको सिकाइ नमुना; उत्पादनका लागि थप सुदृढीकरण आवश्यक हुन्छ
  - द्रुत सुरुवात, उत्पादन र उन्नत डिप्लोयमेन्ट ढाँचाहरू
  - अनुगमन, सुरक्षा र लागत अनुकूलनसम्बन्धी मार्गदर्शन

#### बाह्य उदाहरणहरू - साधारण अनुप्रयोगहरू (अध्याय 1-2)
**सुरु गर्न यी Azure Samples रिपोजिटरीहरू क्लोन गर्नुहोस्:**
- [साधारण वेब अनुप्रयोग - Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - आधारभूत डिप्लोयमेन्ट ढाँचाहरू
- [स्थिर वेबसाइट - React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - स्थिर सामग्री डिप्लोयमेन्ट
- [कन्टेनर एप - Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - REST API डिप्लोयमेन्ट

#### बाह्य उदाहरणहरू - डेटाबेस एकीकरण (अध्याय 3-4)  
- [डेटाबेस एप - C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - डेटाबेस कनेक्टिभिटीका ढाँचाहरू
- [Functions + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - सर्भरलेस डेटा कार्यप्रवाह

#### बाह्य उदाहरणहरू - उन्नत ढाँचाहरू (अध्याय 4-8)
- [Java माइक्रोसर्भिसहरू](https://github.com/Azure-Samples/java-microservices-aca-lab) - बहु-सर्भिस आर्किटेक्चरहरू
- [कन्टेनर एप्सका Jobs](https://github.com/Azure-Samples/container-apps-jobs) - पृष्ठभूमि प्रशोधन  
- [इन्टरप्राइज ML पाइपलाइन](https://github.com/Azure/mlops-v2) - MLOps सन्दर्भ ढाँचाहरू; सिधै प्रयोग गर्न मिल्ने AZD टेम्प्लेट होइन

### बाह्य टेम्प्लेट सङ्ग्रहहरू
- [**आधिकारिक AZD टेम्प्लेट ग्यालरी**](https://azure.github.io/awesome-azd/) - आधिकारिक र समुदायका टेम्प्लेटहरूको छानिएको सङ्ग्रह
- [**Azure Developer CLI टेम्प्लेटहरू**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) - Microsoft Learn टेम्प्लेटसम्बन्धी दस्तावेज
- [**उदाहरणहरूको डाइरेक्टरी**](examples/README.md) - विस्तृत व्याख्यासहितका स्थानीय सिकाइ उदाहरणहरू

---

## 📚 सिकाइका स्रोतहरू र सन्दर्भहरू

### द्रुत सन्दर्भहरू
- [**कमाण्ड चीट सिट**](resources/cheat-sheet.md) - अध्यायअनुसार व्यवस्थित गरिएका आवश्यक azd कमाण्डहरू
- [**शब्दावली**](resources/glossary.md) - Azure र azd का शब्दावलीहरू  
- [**FAQ**](resources/faq.md) - सिकाइका अध्यायअनुसार व्यवस्थित गरिएका सामान्य प्रश्नहरू
- [**अध्ययन मार्गदर्शिका**](resources/study-guide.md) - व्यापक अभ्यासहरू

### व्यावहारिक कार्यशालाहरू
- [**AI Workshop Lab**](docs/chapter-02-ai-development/ai-workshop-lab.md) - आफ्ना AI समाधानहरूलाई AZD मार्फत डिप्लोय गर्न मिल्ने बनाउनुहोस् (2-3 घण्टा)
- [**अन्तरक्रियात्मक कार्यशाला**](workshop/README.md) - MkDocs र GitHub Codespaces सहितका 8-मोड्युल निर्देशित अभ्यासहरू
  - क्रम: परिचय → छनोट → प्रमाणीकरण → विखण्डन → कन्फिगरेसन → अनुकूलन → हटाउने प्रक्रिया → समापन

### बाह्य सिकाइ स्रोतहरू
- [Azure Developer CLI दस्तावेज](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure Pricing Calculator](https://azure.microsoft.com/pricing/calculator/)
- [Azure Status](https://status.azure.com/)

### तपाईंको एडिटरका लागि AI एजेन्ट सीपहरू
- [**skills.sh मा Microsoft Azure का सीपहरू**](https://skills.sh/microsoft/github-copilot-for-azure) - Azure AI, Foundry, डिप्लोयमेन्ट, निदान, लागत अनुकूलन र थपका लागि 37 वटा खुला एजेन्ट सीपहरू। तिनलाई GitHub Copilot, Cursor, Claude Code वा कुनै पनि समर्थित एजेन्टमा इन्स्टल गर्नुहोस्:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 द्रुत समस्या निवारण मार्गदर्शिका

**सुरुआतीहरूले सामना गर्ने सामान्य समस्याहरू र तत्काल समाधानहरू:**

<details>
<summary><strong>❌ "azd: कमाण्ड फेला परेन"</strong></summary>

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
<summary><strong>❌ "कुनै सदस्यता फेला परेन" वा "सदस्यता सेट गरिएको छैन"</strong></summary>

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
<summary><strong>❌ "InsufficientQuota" वा "कोटा नाघ्यो"</strong></summary>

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
<summary><strong>❌ "azd up" प्रक्रिया आधामै असफल हुन्छ</strong></summary>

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
<summary><strong>❌ "प्रमाणीकरण असफल भयो" वा "टोकनको म्याद सकियो"</strong></summary>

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
<summary><strong>❌ "स्रोत पहिल्यै अवस्थित छ" वा नामकरणसम्बन्धी द्वन्द्व</strong></summary>

```bash
# Inspect the conflicting resource before changing or deleting anything.
# For an isolated new deployment, create a separate environment:
azd env new dev-v2
azd up
```
</details>

<details>
<summary><strong>❌ टेम्प्लेट डिप्लोय हुन धेरै समय लाग्दैछ</strong></summary>

**सामान्य प्रतीक्षा समय:**
- साधारण वेब एप: 5-10 मिनेट
- डेटाबेससहितको एप: 10-15 मिनेट
- AI एप्लिकेसनहरू: 15-25 मिनेट (OpenAI को प्रावधान प्रक्रिया ढिलो हुन्छ)

```bash
# Check progress
azd show

# If stuck >30 minutes, check Azure Portal:
azd monitor --overview
# Look for failed deployments
```
</details>

<details>
<summary><strong>❌ "अनुमति अस्वीकार गरियो" वा "निषेधित"</strong></summary>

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
<summary><strong>❌ डिप्लोय गरिएको एप्लिकेसनको URL फेला पार्न सकिँदैन</strong></summary>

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

### 📚 पूर्ण समस्या निवारण स्रोतहरू

- **सामान्य समस्याहरूको मार्गदर्शिका:** [विस्तृत समाधानहरू](docs/chapter-07-troubleshooting/common-issues.md)
- **AI-विशेष समस्याहरू:** [AI समस्या निवारण](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **डिबगिङ मार्गदर्शिका:** [चरणबद्ध डिबगिङ](docs/chapter-07-troubleshooting/debugging.md)
- **मद्दत लिनुहोस्:** [Azure Discord](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 पाठ्यक्रम पूरा गर्ने र प्रमाणपत्र

### प्रगति अनुगमन
प्रत्येक अध्यायमार्फत आफ्नो सिकाइको प्रगति अनुगमन गर्नुहोस्:

- [ ] **अध्याय 1**: आधारभूत ज्ञान र द्रुत सुरुआत ✅
- [ ] **अध्याय 2**: AI-प्रथम विकास ✅  
- [ ] **अध्याय 3**: कन्फिगरेसन र प्रमाणीकरण ✅
- [ ] **अध्याय 4**: कोडका रूपमा पूर्वाधार र डिप्लोयमेन्ट ✅
- [ ] **अध्याय 5**: बहु-एजेन्ट AI समाधानहरू ✅
- [ ] **अध्याय 6**: डिप्लोयमेन्टअघिको प्रमाणीकरण र योजना ✅
- [ ] **अध्याय 7**: समस्या निवारण र डिबगिङ ✅
- [ ] **अध्याय 8**: उत्पादन र इन्टरप्राइज ढाँचाहरू ✅

### सिकाइको प्रमाणीकरण
प्रत्येक अध्याय पूरा गरेपछि, निम्न तरिकाले आफ्नो ज्ञान प्रमाणित गर्नुहोस्:
1. **व्यावहारिक अभ्यास**: अध्यायको व्यावहारिक डिप्लोयमेन्ट पूरा गर्नुहोस्
2. **ज्ञान परीक्षण**: आफ्नो अध्यायको FAQ खण्ड समीक्षा गर्नुहोस्
3. **समुदायमा छलफल**: Azure Discord मा आफ्नो अनुभव साझा गर्नुहोस्
4. **अर्को अध्याय**: अर्को जटिलताको स्तरमा जानुहोस्

### पाठ्यक्रम पूरा गर्दाका फाइदाहरू
सबै अध्यायहरू पूरा गरेपछि, तपाईंले हासिल गर्नुहुनेछ:
- **उत्पादन अनुभव**: Azure मा वास्तविक AI एप्लिकेसनहरू डिप्लोय गरेको अनुभव
- **व्यावसायिक सीपहरू**: इन्टरप्राइजका लागि तयार डिप्लोयमेन्ट क्षमता  
- **समुदायको पहिचान**: Azure विकासकर्ता समुदायको सक्रिय सदस्यता
- **करियर उन्नति**: मागमा रहेका AZD र AI डिप्लोयमेन्टसम्बन्धी विशेषज्ञता

---

## 🤝 समुदाय र सहायता

### मद्दत र सहायता लिनुहोस्
- **प्राविधिक समस्याहरू**: [बग रिपोर्ट गर्नुहोस् र सुविधाहरूको अनुरोध गर्नुहोस्](https://github.com/microsoft/azd-for-beginners/issues)
- **सिकाइसम्बन्धी प्रश्नहरू**: [Microsoft Azure Discord Community](https://discord.gg/microsoft-azure) र [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **AI-सम्बन्धी विशेष सहायता**: [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG) मा सहभागी हुनुहोस्
- **दस्तावेज**: [Azure Developer CLI को आधिकारिक दस्तावेज](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### Microsoft Foundry Discord बाट समुदायका विचारहरू

**समुदायमा छलफल गरिएका विषयहरू:**
- बहु-सर्भिस डिप्लोयमेन्टहरू, प्रमाणपत्र व्यवस्थापन र उत्पादनका लागि तयारी
- AI-विशेष टेम्प्लेटहरू, समस्या निवारण मार्गदर्शिकाहरू र उत्तम अभ्यासहरू

**हाम्रो समुदायमा सहभागी भएर:**
- आफ्ना AZD + AI अनुभवहरू साझा गर्नुहोस् र मद्दत पाउनुहोस्
- नयाँ AI टेम्प्लेटहरूको प्रारम्भिक पूर्वावलोकनमा पहुँच पाउनुहोस्
- AI डिप्लोयमेन्टका उत्तम अभ्यासहरूमा योगदान गर्नुहोस्
- भविष्यका AI + AZD सुविधाहरूको विकासमा प्रभाव पार्नुहोस्

### पाठ्यक्रममा योगदान
हामी तपाईंका योगदानहरूलाई स्वागत गर्छौँ! निम्न विषयहरूको विवरणका लागि हाम्रो [योगदान मार्गदर्शिका](CONTRIBUTING.md) पढ्नुहोस्:
- **सामग्री सुधार**: विद्यमान अध्यायहरू र उदाहरणहरूलाई अझ राम्रो बनाउनुहोस्
- **नयाँ उदाहरणहरू**: वास्तविक संसारका परिदृश्यहरू र टेम्प्लेटहरू थप्नुहोस्  
- **अनुवाद**: बहुभाषिक समर्थन कायम राख्न मद्दत गर्नुहोस्
- **बग रिपोर्टहरू**: शुद्धता र स्पष्टता सुधार गर्नुहोस्
- **समुदायका मापदण्डहरू**: हाम्रो समावेशी समुदायका निर्देशिकाहरू पालना गर्नुहोस्

---

## 📄 पाठ्यक्रमको जानकारी

### इजाजतपत्र
यो परियोजना MIT License अन्तर्गत इजाजतप्राप्त छ - विवरणका लागि [LICENSE](../../LICENSE) फाइल हेर्नुहोस्।

### Microsoft का सम्बन्धित सिकाइ स्रोतहरू

हाम्रो टोलीले अन्य व्यापक सिकाइ पाठ्यक्रमहरू पनि तयार गर्छ:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![सुरुआतीहरूका लागि LangChain4j](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![सुरुआतीहरूका लागि LangChain.js](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![सुरुआतीहरूका लागि LangChain](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agents
[![सुरुआतीहरूका लागि AZD](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![सुरुआतीहरूका लागि Edge AI](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![सुरुआतीहरूका लागि MCP](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![सुरुआतीहरूका लागि AI Agents](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Generative AI श्रृङ्खला
[![सुरुआतीहरूका लागि Generative AI](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generative AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generative AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generative AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### मूलभूत सिकाइ
[![सुरुआतीहरूका लागि ML](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![सुरुआतीहरूका लागि Data Science](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![सुरुआतीहरूका लागि AI](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![सुरुआतीहरूका लागि Cybersecurity](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![सुरुआतीहरूका लागि Web Dev](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![सुरुआतीहरूका लागि IoT](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![सुरुआतीहरूका लागि XR Development](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot श्रृङ्खला
[![AI जोडी प्रोग्रामिङका लागि Copilot](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![C#/.NET का लागि Copilot](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot Adventure](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ पाठ्यक्रम नेभिगेसन

**🚀 सिक्न सुरु गर्न तयार हुनुहुन्छ?**

**सुरुआतीहरू**: [अध्याय 1: आधारभूत ज्ञान र द्रुत सुरुआत](#-chapter-1-foundation--quick-start) बाट सुरु गर्नुहोस्  
**AI विकासकर्ताहरू**: [अध्याय 2: AI-प्रथम विकास](#-chapter-2-ai-first-development-recommended-for-ai-developers) मा जानुहोस्  
**अनुभवी विकासकर्ताहरू**: [अध्याय 3: कन्फिगरेसन र प्रमाणीकरण](#️-chapter-3-configuration--authentication) बाट सुरु गर्नुहोस्

**अर्का चरणहरू**: [अध्याय 1 सुरु गर्नुहोस् - AZD का आधारभूत कुराहरू](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->