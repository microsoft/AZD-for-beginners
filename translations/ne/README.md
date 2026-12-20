# शुरुआतीहरूका लागि AZD: व्यवस्थित सिकाइ यात्रा

![शुरुआतीहरूका लागि AZD](../../translated_images/ne/azdbeginners.5527441dd9f74068.webp) 

[![GitHub का वाचरहरू](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![GitHub का फोर्कहरू](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![GitHub का स्टारहरू](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![Azure Discord](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### स्वचालित अनुवादहरू (सधैँ अद्यावधिक)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[अरबी](../ar/README.md) | [बङ्गाली](../bn/README.md) | [बुल्गेरियाली](../bg/README.md) | [बर्मेली (म्यानमार)](../my/README.md) | [चिनियाँ (सरलीकृत)](../zh-CN/README.md) | [चिनियाँ (परम्परागत, हङकङ)](../zh-HK/README.md) | [चिनियाँ (परम्परागत, मकाउ)](../zh-MO/README.md) | [चिनियाँ (परम्परागत, ताइवान)](../zh-TW/README.md) | [क्रोएसियाली](../hr/README.md) | [चेक](../cs/README.md) | [डेनिस](../da/README.md) | [डच](../nl/README.md) | [एस्टोनियाली](../et/README.md) | [फिनिस](../fi/README.md) | [फ्रेन्च](../fr/README.md) | [जर्मन](../de/README.md) | [ग्रीक](../el/README.md) | [हिब्रु](../he/README.md) | [हिन्दी](../hi/README.md) | [हङ्गेरियन](../hu/README.md) | [इन्डोनेसियाली](../id/README.md) | [इटालियन](../it/README.md) | [जापानी](../ja/README.md) | [कन्नड](../kn/README.md) | [खमेर](../km/README.md) | [कोरियाली](../ko/README.md) | [लिथुआनियाली](../lt/README.md) | [मलाय](../ms/README.md) | [मलयालम](../ml/README.md) | [मराठी](../mr/README.md) | [नेपाली](./README.md) | [नाइजेरियन पिजिन](../pcm/README.md) | [नर्वेजियन](../no/README.md) | [फारसी (फारसी)](../fa/README.md) | [पोलिस](../pl/README.md) | [पोर्चुगिज (ब्राजिल)](../pt-BR/README.md) | [पोर्चुगिज (पोर्चुगल)](../pt-PT/README.md) | [पञ्जाबी (गुरमुखी)](../pa/README.md) | [रोमानियाली](../ro/README.md) | [रूसी](../ru/README.md) | [सर्बियाली (सिरिलिक)](../sr/README.md) | [स्लोभाक](../sk/README.md) | [स्लोभेनियाली](../sl/README.md) | [स्पेनी](../es/README.md) | [स्वाहिली](../sw/README.md) | [स्विडिस](../sv/README.md) | [टागालोग (फिलिपिनो)](../tl/README.md) | [तमिल](../ta/README.md) | [तेलुगु](../te/README.md) | [थाई](../th/README.md) | [टर्किश](../tr/README.md) | [युक्रेनी](../uk/README.md) | [उर्दू](../ur/README.md) | [भियतनामी](../vi/README.md)

> **स्थानीय रूपमा क्लोन गर्न चाहनुहुन्छ??**
>
> यो रिपोजिटरीमा ५० भन्दा बढी भाषाका अनुवादहरू छन्, जसले डाउनलोडको आकार निकै बढाउँछ। अनुवादबिना क्लोन गर्न sparse checkout प्रयोग गर्नुहोस्:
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
> यसले तपाईंलाई धेरै छिटो डाउनलोडमा पाठ्यक्रम पूरा गर्न आवश्यक सबै कुरा दिन्छ।
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 आज azd मा नयाँ के छ

> **नमूना प्रमाणीकरणको आधाररेखा (2026-12-10):** सबैभन्दा नयाँ स्थिर कोर रिलिज हो
> [azd 1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
> यस रिलिजले वातावरण प्रतिस्थापन गर्दा उद्धरण चिह्न र ब्याकस्ल्यास सुरक्षित राख्ने बनाउँछ,
> र Bicep मा नयाँ लाइनहरू/तथा Terraform प्यारामिटरहरूमा पनि। विद्यमान पाइपलाइनहरू फेरि चलाउनुहोस्
> `azd pipeline config` र सिर्जना गरिएका परिवर्तनहरू समीक्षा गर्नुहोस्। नयाँ
> `azd infra generate` एक्सटेन्सन-प्रदायक समर्थन अझै **पूर्वावलोकन अवस्थामा छ**.
> के [नमूना प्रमाणीकरण अभिलेख](examples/VALIDATION.md) मा वास्तवमा के
> जाँचिएको छ हेर्नुहोस्; रिलिज समीक्षा सफल क्लाउड डिप्लोयमेन्टको प्रमाण होइन।

### डिसेम्बरका नमुना जाँचहरूले तपाईंको सिकाइका लागि के अर्थ राख्छन्

सुरु गर्नुहोस् [चार स्थानीय एप्लिकेसन नमुनाहरू](examples/README.md)बाट, जसमा
मिति राखिएको Azure-आधारित प्रमाणीकरण प्रमाण छ। रिटेल इन्भेन्टरी र एम्बेडिङ कलहरू
पनि सफल भए, तर पूर्ण बहु-क्षेत्रीय रिटेल डिप्लोयमेन्ट अझै अवरुद्ध छ;
यसका कन्टेनरहरू प्लेसहोल्डर हुन्, काम गर्ने बहु-एजेन्ट एप्लिकेसन होइनन्।

पूर्ण Bookworm [डेभ-कन्टेनर इमेज](docs/chapter-01-foundation/dev-containers.md)
बन्छ। प्रमाणीकरण नेटवर्कमा पूर्वनिर्धारित पोस्ट-क्रिएट प्रक्रियामा सार्वजनिक PyPI TLS त्रुटि आयो;
प्रमाणपत्र प्रमाणीकरण गरिएको स्पष्ट मिररले सेटअप पूरा गर्‍यो। दसवटा पिन गरिएका
बाह्य रिपोजिटरीमध्ये, कम्पोनेन्ट निर्माणका २० मध्ये ११/परीक्षण जाँच पूरा भए र नौवटा
अझै अवरुद्ध छन्। यी नतिजाहरूले बाह्य Azure डिप्लोयमेन्ट प्रमाणित गर्दैनन्।
प्रयोग गर्नुहोस् [अध्ययन मार्गदर्शिका](resources/study-guide.md) अभ्यास मार्गका लागि र
[प्रमाणीकरण अभिलेख](examples/VALIDATION.md) ठ्याक्कै के प्रमाणित छ र के सीमित छ भन्ने जान्न।

> 📌 **Foundry GA अद्यावधिक (2026-11-09):** 1.0 बन्डल **`microsoft.foundry` सामान्य उपलब्धतामा आएको छ**, भनी घोषणा गरिएको [नोभेम्बर ५, २०२६](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)मा। प्रयोग गर्नुहोस् **`azd >= 1.37.0`** र यससँग स्थापना गर्नुहोस् `azd ext install microsoft.foundry`। सेटअप, स्थानीय परीक्षण र डिप्लोयमेन्टका लागि [होस्ट गरिएको एजेन्टको चरणबद्ध मार्गदर्शिका](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) अनुसरण गर्नुहोस्। यो अद्यावधिक प्रकाशित मार्गदर्शनमा आधारित छ, प्रत्यक्ष Azure डिप्लोयमेन्टमा होइन; बन्डल GA हुँदैमा प्रत्येक वैकल्पिक सुविधा, एक्सटेन्सन वा SDK सामान्य उपलब्धतामा आएको हुँदैन।

Azure Developer CLI ले समर्थित होस्ट, टेम्प्लेट र एक्सटेन्सनमार्फत वेब एप, API र AI एजेन्टलगायत धेरै प्रकारका एप्लिकेसनलाई समर्थन गर्छ।

तपाईंका लागि यसको अर्थ यस्तो हुन्छ:

- **Foundry विकासका लागि GA बन्डल.** `microsoft.foundry` ले एजेन्ट, परियोजना र Agent Inspector लगायत सातवटा मुख्य एक्सटेन्सन स्थापना गर्छ। एजेन्टको कोड र डिप्लोयमेन्ट सेटिङहरू सँगै रहन्छन् `azure.yaml`.
- **पहिले स्थानीय रूपमा परीक्षण गर्नुहोस्, त्यसपछि आफ्नो कोड डिप्लोय गर्नुहोस्.** प्रयोग गर्नुहोस् `azd ai agent init --deploy-mode code`, `azd provision`, र `azd ai agent run` स्थानीय अनुरोध तथा प्रतिक्रियाहरू निरीक्षण गर्न। त्यसपछि प्रयोग गर्नुहोस् `azd deploy` Foundry मा रिमोट बिल्डका लागि, स्थानीय कन्टेनर बिल्ड नगरी।
- **गुणस्तर छुट्टै मापन गर्नुहोस्.** स्थापना गर्नुहोस् **`azure.ai.evaluations`** का लागि `azd ai eval generate`, `init`, र `run start`; यो बन्डलमा समावेश छैन। समीक्षा गरिएका डेटासेट र मूल्याङ्कन मापदण्डहरू आफ्नो कोडसँगै राख्नुहोस्। पुराना परियोजनाका लागि [मूल्याङ्कन तथा अप्टिमाइजेसन माइग्रेसन मार्गदर्शिका](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **CI/CD मा कन्फिगरेसन पुनःप्रयोग गर्नुहोस्/डेलिभरी.** सफल भएपछि `azd up`, यसको प्रयोग गरी पाइपलाइन कन्फिगर गर्नुहोस् `azd pipeline config`। रनरमा बन्डल स्थापना गर्नुहोस् र सिर्जना गरिएका प्रमाणीकरण तथा वातावरण सेटिङहरू सुरक्षित राख्नुहोस्।
- **दैनिक आधारभूत कामहरू अझ सहज.** हालैका रिलिजहरूले `azd init` आइडेम्पोटेन्ट (सुरक्षित रूपमा पुनः चलाउन मिल्ने)बनाएका छन्, `azd auth login` बासी टोकनहरू स्वतः हटाउने सुविधा थपेका छन्, र मैत्रीपूर्ण `azd tool` पहिलो पटकको सेटअप प्रम्प्ट थपेका छन्।
- **मुख्य कार्यप्रवाह परिवर्तन भएको छैन.** तपाईं टु-डु एप, माइक्रोसर्भिस वा बहु-एजेन्ट AI समाधान डिप्लोय गर्दै हुनुहोस्, आदेशहरू उही हुन्।

> **Aspire प्रयोगकर्ताहरूका लागि सूचना:** Microsoft ले अहिले उत्पादनलाई सरल रूपमा **Aspire** ((पहिले ".NET Aspire"))भन्छ। azd को Aspire समर्थनमा कुनै परिवर्तन भएको छैन—नाम मात्र अद्यावधिक गरिएको हो।

तपाईंले पहिले azd प्रयोग गर्नुभएको छ भने, AI समर्थन छुट्टै उपकरण वा उन्नत पाठ्यक्रम होइन—यो स्वाभाविक विस्तार हो। नयाँ सुरु गर्दै हुनुहुन्छ भने, सबै कुरामा काम गर्ने एउटै कार्यप्रवाह सिक्नुहुनेछ।

---

## 🚀 Azure Developer CLI भनेको के हो (azd)?

**Azure Developer CLI (azd)** विकासकर्ताका लागि सहज कमान्ड-लाइन उपकरण हो, जसले Azure मा एप्लिकेसन डिप्लोय गर्न सजिलो बनाउँछ। दर्जनौँ Azure स्रोतहरू हातैले सिर्जना र जडान गर्नुको सट्टा, एउटै आदेशबाट पूरै एप्लिकेसन डिप्लोय गर्न सक्नुहुन्छ।

### को जादु `azd up`

```bash
# This single command does everything:
# ✅ Creates all Azure resources  
# ✅ Configures networking and security
# ✅ Builds your application code
# ✅ Deploys to Azure
# ✅ Gives you a working URL
azd up
```

टेम्प्लेटले एप्लिकेसन र पूर्वाधारको कन्फिगरेसन उपलब्ध गराउँछ। सफल डिप्लोयमेन्टका लागि अझै पनि समर्थित सेवाहरू/र मोडेलहरू, पर्याप्त कोटा र अनुमति, सही इनपुटहरू तथा डिप्लोय गरिएको एप्लिकेसनको प्रमाणीकरण आवश्यक हुन्छ। `azd up` ले टेम्प्लेटलाई स्वतः सुरक्षित, अनुपालनयुक्त वा उत्पादनका लागि तयार बनाउँदैन।

---

## ❓ Azure Developer CLI र Azure CLI: के फरक छ?

शुरुआतीहरूले सबैभन्दा धेरै सोध्ने प्रश्न यही हो। सरल जवाफ यस्तो छ:

| विशेषता | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| **उद्देश्य** | व्यक्तिगत Azure स्रोतहरू व्यवस्थापन गर्नुहोस् | पूर्ण एप्लिकेसन डिप्लोय गर्नुहोस् |
| **दृष्टिकोण** | पूर्वाधार-केन्द्रित | एप्लिकेसन-केन्द्रित |
| **उदाहरण** | `az webapp create --name myapp...` | `azd up` |
| **सिकाइको कठिनाइ** | Azure सेवाहरू जान्नुपर्छ | आफ्नो एप चिने पुग्छ |
| **सबैभन्दा उपयुक्त** | DevOps, पूर्वाधार | विकासकर्ताहरू, प्रोटोटाइप निर्माण |

### सरल उपमा

- **Azure CLI** घर बनाउन चाहिने सबै औजार—हतौडा, आरी, किला—भएजस्तै हो। तपाईं जे पनि बनाउन सक्नुहुन्छ, तर निर्माणबारे जान्नुपर्छ।
- **Azure Developer CLI** ठेकेदार राखेजस्तै हो—तपाईं आफूलाई चाहिएको कुरा बताउनुहुन्छ र उनीहरूले निर्माणको काम सम्हाल्छन्।

### कुन कहिले प्रयोग गर्ने

| परिस्थिति | यो प्रयोग गर्नुहोस् |
|----------|----------|
| "म आफ्नो वेब एप छिटो डिप्लोय गर्न चाहन्छु" | `azd up` |
| "म एउटा स्टोरेज खाता मात्र सिर्जना गर्न चाहन्छु" | `az storage account create` |
| "म पूर्ण AI एप्लिकेसन बनाउँदै छु" | `azd init --template azure-search-openai-demo` |
| "म कुनै विशेष Azure स्रोतको त्रुटि पत्ता लगाउन चाहन्छु" | `az resource show` |
| "म आफ्नो कन्फिगर गरिएको उत्पादन वातावरणमा डिप्लोय गर्न चाहन्छु" | अघि कन्फिगरेसन, पहुँच, लागत र सञ्चालनसम्बन्धी सर्तहरूको समीक्षा गर्नुहोस् `azd up --environment production` |

### यी सँगै काम गर्छन्!

AZD र Azure CLI का प्रमाणीकरण तथा कन्फिगरेसन अलग-अलग हुन्छन्। AZD का लागि प्रयोग गर्नुहोस् `azd auth login` र `az login` कुनै हुक वा निदान आदेशलाई स्पष्ट रूपमा Azure CLI चाहिँदा। तपाईं दुवै प्रयोग गर्न सक्नुहुन्छ:
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 Awesome AZD मा टेम्प्लेटहरू खोज्नुहोस्

शून्यबाट सुरु नगर्नुहोस्! **Awesome AZD** तैनातीका लागि तयार टेम्प्लेटहरूको समुदाय-सङ्ग्रह हो:

| स्रोत | विवरण |
|----------|-------------|
| 🔗 [**Awesome AZD ग्यालेरी**](https://azure.github.io/awesome-azd/) | एक क्लिकमा डिप्लोय गर्न मिल्ने २०० भन्दा बढी टेम्प्लेट हेर्नुहोस् |
| 🔗 [**टेम्प्लेट पेस गर्नुहोस्**](https://github.com/Azure/awesome-azd/issues) | समुदायमा आफ्नै टेम्प्लेट योगदान गर्नुहोस् |
| 🔗 [**GitHub रिपोजिटरी**](https://github.com/Azure/awesome-azd) | सोर्सलाई स्टार दिनुहोस् र हेर्नुहोस् |

### Awesome AZD का लोकप्रिय AI टेम्प्लेटहरू

हरेक टेम्प्लेट आफ्नै खाली डाइरेक्टरीमा छान्नुहोस्; तलका आदेशहरू विकल्प हुन्। अन्त्यमा आउने `.` ले त्यो डाइरेक्टरी प्रारम्भ गर्छ।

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

आवश्यक कुनै जाँच असफल भएमा, द्रुत सुरुआत जारी राख्नुअघि पहिले त्यो समस्या समाधान गर्नुहोस्।

### चरण १: AZD स्थापना गर्नुहोस् (२ मिनेट)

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

कुन चाहिन्छ भन्ने निश्चित नभएमा, पूरा सेटअप प्रक्रिया यहाँ हेर्नुहोस् [स्थापना र सेटअप](docs/chapter-01-foundation/installation.md#authentication-setup).

### चरण ३: आफ्नो पहिलो एप डिप्लोय गर्नुहोस्

```bash
# From a checkout of this repository; Docker must be running
cd examples/container-app/simple-flask-api

# Review and create the sample's resources
azd up

# Verify the deployed application
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

अपेक्षित: HTTP 200 र `"status": "healthy"`। डिप्लोयमेन्ट पूरा भएको सन्देश
मात्रले एप्लिकेसन काम गर्छ भन्ने प्रमाणित हुँदैन। पुरानो `todo-nodejs-mongo`
टेम्प्लेट अभिलेखमा राखिएको छ; यो द्रुत सुरुवातका लागि कायम राखिएको स्थानीय नमुना प्रयोग गर्नुहोस्।

### सफाइ गर्नुहोस् (नबिर्सनुहोस्!)

```bash
# Review the resources before confirming their removal
azd down
```

छानिएको नमुना डाइरेक्टरीबाट सफाइ प्रक्रिया चलाउनुहोस् र पुष्टि गर्नुअघि ठ्याक्कै कुन वातावरण
र स्रोत समूह हो भनेर जाँच गर्नुहोस्। Azure मा हटाइएको पुष्टि गर्नुहोस्; मेटाउने अनुरोध पठाउनु
मात्रले मेटाउने काम पूरा हुँदैन। पुनःप्रयोग गरिएका Foundry स्रोतहरू र खुद्रा ARM
डिप्लोयमेन्टका लागि छुट्टै [सफाइ समीक्षा](examples/README.md#cleanup).
प्रमाणीकरण विवरण, निजी खाता/स्रोत पहिचानकर्ता र वातावरणका डम्पहरू
कमिट, इश्यू र पुल अनुरोधमा नराख्नुहोस्।

---

## 📚 यो पाठ्यक्रम कसरी प्रयोग गर्ने

यो पाठ्यक्रम **क्रमिक सिकाइका लागि** तयार गरिएको हो — आफूलाई सहज लागेको ठाउँबाट सुरु गर्नुहोस् र बिस्तारै अघि बढ्नुहोस्:

| तपाईंको अनुभव | यहाँबाट सुरु गर्नुहोस् |
|-----------------|------------|
| **Azure मा बिल्कुल नयाँ** | [अध्याय १: आधारभूत कुरा](#-chapter-1-foundation--quick-start) |
| **Azure थाहा छ, AZD नयाँ हो** | [अध्याय १: आधारभूत कुरा](#-chapter-1-foundation--quick-start) |
| **AI एपहरू डिप्लोय गर्न चाहन्छु** | [अध्याय २: AI-केन्द्रित विकास](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| **व्यावहारिक अभ्यास चाहन्छु** | [🎓 अन्तरक्रियात्मक कार्यशाला](workshop/README.md) – ३–४ घण्टाको निर्देशित प्रयोगशाला |
| **उत्पादन परिवेशका ढाँचा चाहिन्छ** | [अध्याय ८: उत्पादन र इन्टरप्राइज](#-chapter-8-production--enterprise-patterns) |

### द्रुत सेटअप

1. **यो रिपोजिटरी फोर्क गर्नुहोस्**: [![GitHub फोर्कहरू](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. **क्लोन गर्नुहोस्**: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. **सहायता लिनुहोस्**: [Azure Discord समुदाय](https://discord.com/invite/ByRwuEEgH4)

> **स्थानीय रूपमा क्लोन गर्न चाहनुहुन्छ??**

> यस रिपोजिटरीमा ५० भन्दा बढी भाषाका अनुवादहरू छन्, जसले डाउनलोडको आकार उल्लेखनीय रूपमा बढाउँछ। अनुवादबिना क्लोन गर्न sparse checkout प्रयोग गर्नुहोस्:
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> यसले धेरै छिटो डाउनलोडमार्फत पाठ्यक्रम पूरा गर्न आवश्यक सबै कुरा दिन्छ।


## पाठ्यक्रमको रूपरेखा

Azure Developer CLI (azd) लाई क्रमिक सिकाइका लागि तयार गरिएका व्यवस्थित अध्यायहरूमार्फत सिक्नुहोस्। **Microsoft Foundry एकीकरणसहित AI एप्लिकेसन डिप्लोयमेन्टमा विशेष जोड.**

### आधुनिक विकासकर्ताहरूका लागि यो पाठ्यक्रम किन आवश्यक छ

AI कार्यभार डिप्लोय गर्ने विकासकर्ताहरूलाई सामान्यतया यी विषयमा मार्गदर्शन चाहिन्छ:
- जटिल बहु-सेवा AI संरचनाहरू
- उत्पादन परिवेशमा AI डिप्लोय गर्ने उत्कृष्ट अभ्यासहरू  
- Azure AI सेवा एकीकरण र कन्फिगरेसन
- AI कार्यभारका लागि लागत अनुकूलन
- AI-विशिष्ट डिप्लोयमेन्ट समस्याहरूको समाधान

### सिकाइका उद्देश्यहरू

यो व्यवस्थित पाठ्यक्रम पूरा गरेपछि तपाईं:
- **AZD का आधारभूत कुरा सिक्नुहुनेछ**: मुख्य अवधारणा, स्थापना र कन्फिगरेसन
- **AI एप्लिकेसनहरू डिप्लोय गर्नुहुनेछ**: Microsoft Foundry सेवाहरूसँग AZD प्रयोग गर्नुहुनेछ
- **Infrastructure as Code लागू गर्नुहुनेछ**: Bicep टेम्प्लेटमार्फत Azure स्रोतहरू व्यवस्थापन गर्नुहुनेछ
- **डिप्लोयमेन्टका समस्याहरू समाधान गर्नुहुनेछ**: सामान्य समस्या समाधान गर्नुहोस् र त्रुटि पत्ता लगाउनुहोस्
- **उत्पादनका लागि अनुकूलन गर्नुहुनेछ**: सुरक्षा, विस्तार, अनुगमन र लागत व्यवस्थापन
- **बहु-एजेन्ट समाधानहरू निर्माण गर्नुहुनेछ**: जटिल AI संरचनाहरू डिप्लोय गर्नुहोस्

## सुरु गर्नुअघि: खाताहरू, पहुँच र मान्यताहरू

अध्याय १ सुरु गर्नुअघि, तलका कुरा तयार छन् भनी सुनिश्चित गर्नुहोस्। यस मार्गदर्शिकाका पछिल्ला स्थापना चरणहरूले यी आधारभूत कुराहरू पहिल्यै मिलाइएको छ भन्ने मान्यता राख्छन्।

- **Azure सदस्यता**: कामको ठाउँको विद्यमान सदस्यता वा आफ्नै खाता प्रयोग गर्न सक्नुहुन्छ, अथवा सुरु गर्न [निःशुल्क परीक्षण](https://aka.ms/azurefreetrial) सिर्जना गर्न सक्नुहुन्छ।
- **Azure स्रोतहरू सिर्जना गर्ने अनुमति**: धेरैजसो अभ्यासका लागि, लक्षित सदस्यता वा स्रोत समूहमा कम्तीमा **Contributor** पहुँच हुनुपर्छ। केही अध्यायमा स्रोत समूह, व्यवस्थापित पहिचान र RBAC असाइनमेन्ट सिर्जना गर्न सक्ने क्षमता पनि आवश्यक हुन सक्छ।
- [**GitHub खाता**](https://github.com): रिपोजिटरी फोर्क गर्न, आफ्ना परिवर्तनहरू ट्र्याक गर्न र कार्यशालाका लागि GitHub Codespaces प्रयोग गर्न यो उपयोगी हुन्छ।
- **टेम्प्लेट चलाउन आवश्यक पूर्वसर्तहरू**: केही टेम्प्लेटलाई Node.js, Python, Java वा Docker जस्ता स्थानीय उपकरण आवश्यक पर्छन्। छुटेका उपकरणहरू चाँडै थाहा पाउन सुरु गर्नुअघि सेटअप जाँचकर्ता चलाउनुहोस्।
- **टर्मिनलको सामान्य ज्ञान**: विशेषज्ञ हुनु आवश्यक छैन, तर यस्ता आदेश चलाउन सहज हुनुपर्छ `git clone`, `azd auth login`, र `azd up`.

> **इन्टरप्राइज सदस्यतामा काम गर्दै?**
> तपाईंको Azure वातावरण प्रशासकद्वारा व्यवस्थापन गरिएको छ भने, प्रयोग गर्ने योजना बनाएको सदस्यता वा स्रोत समूहमा स्रोतहरू डिप्लोय गर्न सक्नुहुन्छ भनी पहिले नै पुष्टि गर्नुहोस्। नसके, सुरु गर्नुअघि स्यान्डबक्स सदस्यता वा Contributor पहुँच माग्नुहोस्।

> **Azure मा नयाँ हुनुहुन्छ??**
> आफ्नै Azure परीक्षण वा प्रयोगअनुसार भुक्तानी गर्ने सदस्यता यहाँबाट सुरु गर्नुहोस् https://aka.ms/azurefreetrial ताकि टेनेन्ट-स्तरको स्वीकृति पर्खनु नपरी सुरुदेखि अन्त्यसम्म अभ्यासहरू पूरा गर्न सक्नुहोस्।

## 🗺️ पाठ्यक्रम नक्सा: अध्यायअनुसार छिटो नेभिगेसन

हरेक अध्यायमा सिकाइका उद्देश्य, द्रुत सुरुवात र अभ्याससहितको छुट्टै README छ:

| अध्याय | विषय | पाठहरू | अवधि | जटिलता |
|---------|-------|---------|----------|------------|
| **[अध्याय १: आधारभूत कुरा](docs/chapter-01-foundation/README.md)** | सुरुवात | [AZD का आधारभूत कुरा](docs/chapter-01-foundation/azd-basics.md) &#124; [स्थापना](docs/chapter-01-foundation/installation.md) &#124; [पहिलो परियोजना](docs/chapter-01-foundation/first-project.md) | ३०–४५ मिनेट | ⭐ |
| **[अध्याय २: AI विकास](docs/chapter-02-ai-development/README.md)** | AI-केन्द्रित एपहरू | [Foundry एकीकरण](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [AI एजेन्टहरू](docs/chapter-02-ai-development/agents.md) &#124; [मोडेल डिप्लोयमेन्ट](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [कार्यशाला](docs/chapter-02-ai-development/ai-workshop-lab.md) | १–२ घण्टा | ⭐⭐ |
| **[अध्याय ३: कन्फिगरेसन](docs/chapter-03-configuration/README.md)** | प्रमाणीकरण र सुरक्षा | [कन्फिगरेसन](docs/chapter-03-configuration/configuration.md) &#124; [प्रमाणीकरण र सुरक्षा](docs/chapter-03-configuration/authsecurity.md) | ४५–६० मिनेट | ⭐⭐ |
| **[अध्याय ४: पूर्वाधार](docs/chapter-04-infrastructure/README.md)** | IaC र डिप्लोयमेन्ट | [डिप्लोयमेन्ट मार्गदर्शिका](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [प्रावधान](docs/chapter-04-infrastructure/provisioning.md) | १–१.५ घण्टा | ⭐⭐⭐ |
| **[अध्याय ५: बहु-एजेन्ट](docs/chapter-05-multi-agent/README.md)** | AI एजेन्ट समाधानहरू | [खुद्रा परिदृश्य](examples/retail-scenario.md) &#124; [समन्वयका ढाँचाहरू](docs/chapter-06-pre-deployment/coordination-patterns.md) | २–३ घण्टा | ⭐⭐⭐⭐ |
| **[अध्याय ६: डिप्लोयमेन्टअघिको तयारी](docs/chapter-06-pre-deployment/README.md)** | योजना र प्रमाणीकरण | [पूर्व-जाँचहरू](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [क्षमता योजना](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [SKU छनोट](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [App Insights](docs/chapter-06-pre-deployment/application-insights.md) | १ घण्टा | ⭐⭐ |
| **[अध्याय ७: समस्या निवारण](docs/chapter-07-troubleshooting/README.md)** | त्रुटि खोज्नुहोस् र समाधान गर्नुहोस् | [सामान्य समस्याहरू](docs/chapter-07-troubleshooting/common-issues.md) &#124; [डिबगिङ](docs/chapter-07-troubleshooting/debugging.md) &#124; [AI सम्बन्धी समस्याहरू](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | १–१.५ घण्टा | ⭐⭐ |
| **[अध्याय ८: उत्पादन](docs/chapter-08-production/README.md)** | इन्टरप्राइज ढाँचाहरू | [उत्पादनका अभ्यासहरू](docs/chapter-08-production/production-ai-practices.md) | २–३ घण्टा | ⭐⭐⭐⭐ |
| **[🎓 कार्यशाला](workshop/README.md)** | व्यावहारिक प्रयोगशाला | [परिचय](workshop/docs/instructions/0-Introduction.md) &#124; [छनोट](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [प्रमाणीकरण](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [विश्लेषण](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [कन्फिगरेसन](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [अनुकूलन](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [हटाउने प्रक्रिया](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [समापन](workshop/docs/instructions/7-Wrap-up.md) | ३–४ घण्टा | ⭐⭐ |

**पाठ्यक्रमको कुल अवधि:** ~१०–१४ घण्टा | **सीपको प्रगति:** सुरुआती → उत्पादनका लागि तयार

---

## 📚 सिकाइका अध्यायहरू

*आफ्नो अनुभवको स्तर र लक्ष्यअनुसार सिकाइ मार्ग छान्नुहोस्*

### 🚀 अध्याय १: आधारभूत कुरा र द्रुत सुरुवात
**पूर्वसर्तहरू**: Azure सदस्यता, कमान्ड लाइनको आधारभूत ज्ञान  
**अवधि**: ३०–४५ मिनेट  
**जटिलता**: ⭐

#### तपाईंले के सिक्नुहुनेछ
- Azure Developer CLI का आधारभूत कुरा बुझ्ने
- आफ्नो प्लेटफर्ममा AZD स्थापना गर्ने
- पहिलो सफल डिप्लोयमेन्ट गर्ने

#### सिकाइका स्रोतहरू
- **🎯 यहाँबाट सुरु गर्नुहोस्**: [Azure Developer CLI के हो?](#-what-is-azure-developer-cli-azd)
- **📖 सिद्धान्त**: [AZD का आधारभूत कुरा](docs/chapter-01-foundation/azd-basics.md) – मुख्य अवधारणा र शब्दावली
- **⚙️ सेटअप**: [स्थापना र सेटअप](docs/chapter-01-foundation/installation.md) – प्लेटफर्मअनुसारका मार्गदर्शिकाहरू
- **🛠️ व्यावहारिक अभ्यास**: [तपाईंको पहिलो परियोजना](docs/chapter-01-foundation/first-project.md) – चरणबद्ध ट्युटोरियल
- **📋 छिटो सन्दर्भ**: [आदेशहरूको सार-सूची](resources/cheat-sheet.md)

#### व्यावहारिक अभ्यासहरू
```bash
# Quick installation check
azd version

# From a checkout of this repository, with Docker running
cd examples/container-app/simple-flask-api
azd up
```

**💡 अध्यायको नतिजा**: AZD प्रयोग गरेर Azure मा सरल वेब एप्लिकेसन सफलतापूर्वक डिप्लोय गर्ने

**✅ सफलताको प्रमाणीकरण:**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd up                  # From the local Flask sample directory
azd show                # Displays deployment information
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
azd down                # Review before confirming cleanup
```

**📊 लगानी गर्नुपर्ने समय:** ३०–४५ मिनेट  
**📈 अन्त्यपछिको सीप स्तर:** आफैँ आधारभूत एप्लिकेसनहरू डिप्लोय गर्न सक्ने

---

### 🤖 अध्याय २: AI-केन्द्रित विकास (AI विकासकर्ताहरूका लागि सिफारिस गरिएको)
**पूर्वसर्तहरू**: अध्याय १ पूरा गरेको  
**अवधि**: १–२ घण्टा  
**जटिलता**: ⭐⭐

#### तपाईंले के सिक्नुहुनेछ
- AZD सँग Microsoft Foundry को एकीकरण
- AI-सञ्चालित एप्लिकेसनहरू डिप्लोय गर्ने
- AI सेवा कन्फिगरेसन बुझ्ने

#### सिकाइका स्रोतहरू
- **🎯 यहाँबाट सुरु गर्नुहोस्**: [Microsoft Foundry एकीकरण](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 AI एजेन्टहरू**: [AI एजेन्ट मार्गदर्शिका](docs/chapter-02-ai-development/agents.md) – AZD मार्फत बुद्धिमान एजेन्टहरू डिप्लोय गर्ने
- **📖 ढाँचाहरू**: [AI मोडेल डिप्लोयमेन्ट](docs/chapter-02-ai-development/ai-model-deployment.md) – AI मोडेलहरू डिप्लोय र व्यवस्थापन गर्ने
- **🛠️ कार्यशाला**: [AI कार्यशाला प्रयोगशाला](docs/chapter-02-ai-development/ai-workshop-lab.md) – आफ्ना AI समाधानहरू AZD-का लागि तयार बनाउने
- **🎥 अन्तरक्रियात्मक मार्गदर्शिका**: [कार्यशाला सामग्रीहरू](workshop/README.md) – MkDocs मार्फत ब्राउजरमा आधारित सिकाइ * DevContainer वातावरण
- **📋 टेम्प्लेटहरू**: [Microsoft Foundry टेम्प्लेटहरू](#featured-microsoft-foundry-templates)
- **📝 उदाहरणहरू**: [AZD डिप्लोयमेन्टका उदाहरणहरू](examples/README.md)

#### व्यावहारिक अभ्यासहरू
```bash
# Deploy your first AI application
azd init --template azure-search-openai-demo .
azd up

# Try additional AI templates
azd init --template openai-chat-app-quickstart .
azd init --template agent-openai-python-prompty .
```

**💡 अध्यायको नतिजा**: RAG क्षमता भएको AI-सञ्चालित च्याट एप्लिकेसन डिप्लोय र कन्फिगर गर्ने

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

**📊 लगानी गर्नुपर्ने समय:** १–२ घण्टा  
**📈 अन्त्यपछिको सीप स्तर:** AI सिकाइ एप्लिकेसनहरू डिप्लोय गर्न र उत्पादनका लागि तयार पार्नुपर्ने थप आवश्यकताहरू पहिचान गर्न सक्ने
**💰 लागतबारे जानकारी:** बुझ्नुहोस् $80-150/महिनाको विकास लागत, $300-3500/महिनाको उत्पादन लागत

#### 💰 AI डिप्लोयमेन्टका लागतसम्बन्धी विचारहरू

**विकास वातावरण (अनुमानित $80-150/महिना):**
- Microsoft Foundry मोडेलहरू (प्रयोगअनुसार भुक्तानी): $0-50/महिना (टोकन प्रयोगका आधारमा)
- AI Search (Basic तह): $75/महिना
- Container Apps (Consumption): $0-20/महिना
- भण्डारण (Standard): $1-5/महिना

**उत्पादन वातावरण (अनुमानित $300-3,500+/महिना):**
- Microsoft Foundry मोडेलहरू (निरन्तर कार्यसम्पादनका लागि PTU): $3,000+/महिना वा उच्च मात्रामा प्रयोगअनुसार भुक्तानी
- AI Search (Standard तह): $250/महिना
- Container Apps (Dedicated): $50-100/महिना
- Application Insights: $5-50/महिना
- भण्डारण (Premium): $10-50/महिना

**💡 लागत अनुकूलनका सुझावहरू:**
- मोडेल अनुमान मूल्य र खाताअनुसारका क्रेडिट जाँच्नुहोस्; Azure OpenAI मा सबैका लागि लागू हुने मासिक ५०,००० टोकनको निःशुल्क सुविधा समावेश छैन
- चलाउनुहोस् `azd down` छानिएको वातावरण जाँच गरेपछि, आवश्यक नपर्दा स्रोतहरू मेटाउन
- उपभोगमा आधारित बिलिङबाट सुरु गर्नुहोस्; उत्पादन परिवेशका लागि मात्र PTU मा स्तरोन्नति गर्नुहोस्
- प्रयोग गर्नुहोस् `azd provision --preview` योजनाबद्ध पूर्वाधार निरीक्षण गर्न, त्यसपछि Azure Pricing Calculator बाट बनेका स्रोतहरूको मूल्य हिसाब गर्नुहोस्
- स्वतः स्केलिङ सक्षम गर्नुहोस्: वास्तविक प्रयोगको मात्र भुक्तानी गर्नुहोस्

**लागत अनुगमन:**
```bash
# Inspect planned resources (this does not calculate prices)
azd provision --preview

# Monitor actual costs in Azure Portal
az consumption budget list --resource-group <your-rg>
```

---

### ⚙️ अध्याय ३: कन्फिगरेसन र प्रमाणीकरण
**पूर्वसर्तहरू**: अध्याय १ पूरा गरेको  
**अवधि**: ४५–६० मिनेट  
**जटिलता**: ⭐⭐

#### तपाईंले के सिक्नुहुनेछ
- वातावरणको कन्फिगरेसन र व्यवस्थापन
- प्रमाणीकरण र सुरक्षाका उत्कृष्ट अभ्यासहरू
- स्रोतहरूको नामकरण र व्यवस्थित गर्ने तरिका

#### सिकाइका स्रोतहरू
- **📖 कन्फिगरेसन**: [कन्फिगरेसन गाइड](docs/chapter-03-configuration/configuration.md) - वातावरण सेटअप
- **🔐 सुरक्षा**: [प्रमाणीकरणका ढाँचाहरू र व्यवस्थित पहिचान](docs/chapter-03-configuration/authsecurity.md) - प्रमाणीकरणका ढाँचाहरू
- **📝 उदाहरणहरू**: [Database App उदाहरण](examples/database-app/README.md) - AZD Database उदाहरणहरू

#### व्यावहारिक अभ्यासहरू
- धेरै वातावरणहरू कन्फिगर गर्नुहोस् (dev, staging, prod)
- व्यवस्थित पहिचान प्रमाणीकरण सेटअप गर्नुहोस्
- वातावरणअनुसारका कन्फिगरेसनहरू लागू गर्नुहोस्

**💡 अध्यायको नतिजा**: उचित प्रमाणीकरण र सुरक्षासहित धेरै वातावरणहरू व्यवस्थापन गर्नुहोस्

---

### 🏗️ अध्याय ४: कोडका रूपमा पूर्वाधार र डिप्लोयमेन्ट
**पूर्वापेक्षाहरू**: अध्याय १–३ पूरा गरेको  
**अवधि**: १–१.५ घण्टा  
**जटिलता**: ⭐⭐⭐

#### तपाईंले के सिक्नुहुनेछ
- उन्नत डिप्लोयमेन्ट ढाँचाहरू
- Bicep मार्फत कोडका रूपमा पूर्वाधार
- स्रोत प्रावधान गर्ने रणनीतिहरू

#### सिकाइका स्रोतहरू
- **📖 डिप्लोयमेन्ट**: [डिप्लोयमेन्ट गाइड](docs/chapter-04-infrastructure/deployment-guide.md) - सम्पूर्ण कार्यप्रवाहहरू
- **🏗प्रावधान**: [स्रोतहरू प्रावधान गर्ने](docs/chapter-04-infrastructure/provisioning.md) - Azure स्रोत व्यवस्थापन
- **📝 उदाहरणहरू**: [Container App उदाहरण](../../examples/container-app) - कन्टेनराइज गरिएका डिप्लोयमेन्टहरू

#### व्यावहारिक अभ्यासहरू
- आफ्नै Bicep टेम्प्लेटहरू सिर्जना गर्नुहोस्
- धेरै सेवाहरू भएका एप्लिकेसनहरू डिप्लोय गर्नुहोस्
- ब्लु-ग्रीन डिप्लोयमेन्ट रणनीतिहरू लागू गर्नुहोस्

**💡 अध्यायको नतिजा**: आफ्नै पूर्वाधार टेम्प्लेटहरू प्रयोग गरी धेरै सेवाहरू भएका जटिल एप्लिकेसनहरू डिप्लोय गर्नुहोस्

---

### 🎯 अध्याय ५: बहु-एजेन्ट AI समाधानहरू (उन्नत)
**पूर्वापेक्षाहरू**: अध्याय १–२ पूरा गरेको  
**अवधि**: २–३ घण्टा  
**जटिलता**: ⭐⭐⭐⭐

#### तपाईंले के सिक्नुहुनेछ
- बहु-एजेन्ट संरचनाका ढाँचाहरू
- एजेन्टहरूको सञ्चालन र समन्वय
- उत्पादनका लागि तयार AI डिप्लोयमेन्टहरू

#### सिकाइका स्रोतहरू
- **🤖 विशेष डिजाइन**: [Retail बहु-एजेन्ट समाधान](examples/retail-scenario.md) - संरचनाको खाका, पूर्ण एप्लिकेसन होइन
- **🛠ARM टेम्प्लेटहरू**: [ARM टेम्प्लेट प्याकेज](../../examples/retail-multiagent-arm-template) - पूर्वाधारको आधार ढाँचा; पूर्वापेक्षाहरू र अनुपस्थित एप्लिकेसन अवयवहरू जाँच्नुहोस्
- **📖 संरचना**: [बहु-एजेन्ट समन्वयका ढाँचाहरू](docs/chapter-06-pre-deployment/coordination-patterns.md) - ढाँचाहरू

#### व्यावहारिक अभ्यासहरू
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 अध्यायको नतिजा**: बहु-एजेन्ट डिजाइन बुझ्नुहोस् र पूर्वाधारको आधार ढाँचाभन्दा बाहिर आवश्यक पर्ने कार्यान्वयन, प्रमाणीकरण र सञ्चालनसम्बन्धी काम पहिचान गर्नुहोस्

---

### 🔍 अध्याय ६: डिप्लोयमेन्टपूर्व प्रमाणीकरण र योजना
**पूर्वापेक्षाहरू**: अध्याय ४ पूरा गरेको  
**अवधि**: १ घण्टा  
**जटिलता**: ⭐⭐

#### तपाईंले के सिक्नुहुनेछ
- क्षमता योजना र स्रोत प्रमाणीकरण
- SKU छनोटका रणनीतिहरू
- पूर्वजाँच र स्वचालन

#### सिकाइका स्रोतहरू
- **📊 योजना**: [क्षमता योजना](docs/chapter-06-pre-deployment/capacity-planning.md) - स्रोत प्रमाणीकरण
- **💰 छनोट**: [SKU छनोट](docs/chapter-06-pre-deployment/sku-selection.md) - लागत-किफायती छनोटहरू
- **✅ प्रमाणीकरण**: [पूर्वजाँचहरू](docs/chapter-06-pre-deployment/preflight-checks.md) - स्वचालित स्क्रिप्टहरू

#### व्यावहारिक अभ्यासहरू
- क्षमता प्रमाणीकरण स्क्रिप्टहरू चलाउनुहोस्
- लागतका लागि SKU छनोटहरू अनुकूलित गर्नुहोस्
- डिप्लोयमेन्टपूर्वका स्वचालित जाँचहरू लागू गर्नुहोस्

**💡 अध्यायको नतिजा**: कार्यान्वयनअघि डिप्लोयमेन्टहरू प्रमाणीकरण र अनुकूलित गर्नुहोस्

---

### 🚨 अध्याय ७: समस्या समाधान र डिबगिङ
**पूर्वापेक्षाहरू**: कुनै पनि डिप्लोयमेन्टसम्बन्धी अध्याय पूरा गरेको  
**अवधि**: १–१.५ घण्टा  
**जटिलता**: ⭐⭐

#### तपाईंले के सिक्नुहुनेछ
- व्यवस्थित डिबगिङका उपायहरू
- सामान्य समस्याहरू र समाधानहरू
- AI-विशेष समस्या समाधान

#### सिकाइका स्रोतहरू
- **🔧 सामान्य समस्याहरू**: [सामान्य समस्याहरू](docs/chapter-07-troubleshooting/common-issues.md) - प्रायः सोधिने प्रश्नहरू र समाधानहरू
- **🕵डिबगिङ**: [डिबगिङ गाइड](docs/chapter-07-troubleshooting/debugging.md) - चरणबद्ध रणनीतिहरू
- **🤖 AI समस्याहरू**: [AI-विशेष समस्या समाधान](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - AI सेवाका समस्याहरू

#### व्यावहारिक अभ्यासहरू
- डिप्लोयमेन्ट विफलताहरूको निदान गर्नुहोस्
- प्रमाणीकरणसम्बन्धी समस्याहरू समाधान गर्नुहोस्
- AI सेवाको जडान डिबग गर्नुहोस्

**💡 अध्यायको नतिजा**: सामान्य डिप्लोयमेन्ट समस्याहरूको स्वतन्त्र रूपमा निदान र समाधान गर्नुहोस्

---

### 🏢 अध्याय ८: उत्पादन र उद्यमका ढाँचाहरू
**पूर्वापेक्षाहरू**: अध्याय १–४ पूरा गरेको  
**अवधि**: २–३ घण्टा  
**जटिलता**: ⭐⭐⭐⭐

#### तपाईंले के सिक्नुहुनेछ
- उत्पादन डिप्लोयमेन्ट रणनीतिहरू
- उद्यम सुरक्षाका ढाँचाहरू
- निगरानी र लागत अनुकूलन

#### सिकाइका स्रोतहरू
- **🏭 उत्पादन**: [उत्पादन AI का उत्कृष्ट अभ्यासहरू](docs/chapter-08-production/production-ai-practices.md) - उद्यमका ढाँचाहरू
- **📝 उदाहरणहरू**: [Microservices उदाहरण](../../examples/microservices) - जटिल संरचनाहरू
- **📊 निगरानी**: [Application Insights एकीकरण](docs/chapter-06-pre-deployment/application-insights.md) - निगरानी

#### व्यावहारिक अभ्यासहरू
- उद्यम सुरक्षाका ढाँचाहरू लागू गर्नुहोस्
- व्यापक निगरानी सेटअप गर्नुहोस्
- उचित सुशासनसहित उत्पादनमा डिप्लोय गर्नुहोस्

**💡 अध्यायको नतिजा**: उत्पादनका पूर्ण क्षमतासहित उद्यमका लागि तयार एप्लिकेसनहरू डिप्लोय गर्नुहोस्

---

## 🎓 कार्यशाला परिचय: व्यावहारिक सिकाइ अनुभव

> **⚠कार्यशालाको अवस्था: विकास जारी**  
> कार्यशालाका सामग्रीहरू हाल विकास र परिष्करण भइरहेका छन्। मुख्य मोड्युलहरू काम गर्छन्, तर केही उन्नत खण्डहरू अपूर्ण छन्। सबै सामग्री पूरा गर्न हामी सक्रिय रूपमा काम गरिरहेका छौँ। [प्रगति हेर्नुहोस् →](workshop/README.md)

### अन्तरक्रियात्मक कार्यशाला सामग्रीहरू
**ब्राउजरमा चल्ने उपकरणहरू र निर्देशित अभ्यासहरूसहितको व्यापक व्यावहारिक सिकाइ**

हाम्रा कार्यशाला सामग्रीहरूले माथिको अध्यायमा आधारित पाठ्यक्रमलाई पूरक बनाउने व्यवस्थित, अन्तरक्रियात्मक सिकाइ अनुभव प्रदान गर्छन्। कार्यशाला आफ्नै गतिमा सिक्ने र प्रशिक्षकको नेतृत्वमा हुने सत्र, दुवैका लागि तयार गरिएको हो।

#### 🛠️ कार्यशालाका विशेषताहरू
- **ब्राउजरमा चल्ने इन्टरफेस**: खोज, प्रतिलिपि र थिमका सुविधासहितको MkDocs-आधारित पूर्ण कार्यशाला
- **GitHub Codespaces एकीकरण**: एक क्लिकमै विकास वातावरण सेटअप
- **व्यवस्थित सिकाइ मार्ग**: ८-मोड्युलका निर्देशित अभ्यासहरू (कुल ३–४ घण्टा)
- **क्रमिक विधि**: परिचय → छनोट → प्रमाणीकरण → संरचना विश्लेषण → कन्फिगरेसन → अनुकूलन → हटाउने → समापन
- **अन्तरक्रियात्मक DevContainer वातावरण**: पहिल्यै कन्फिगर गरिएका उपकरणहरू र निर्भरताहरू

#### 📚 कार्यशाला मोड्युलको संरचना
कार्यशालाले **८-मोड्युलको क्रमिक विधि** अनुसरण गर्छ, जसले तपाईंलाई खोजदेखि डिप्लोयमेन्टमा निपुणतासम्म पुर्‍याउँछ:

| मोड्युल | विषय | तपाईंले गर्ने काम | अवधि |
|--------|-------|----------------|----------|
| **०. परिचय** | कार्यशालाको परिचय | सिकाइका उद्देश्य, पूर्वापेक्षा र कार्यशालाको संरचना बुझ्नुहोस् | १५ मिनेट |
| **१. छनोट** | टेम्प्लेट खोज | AZD टेम्प्लेटहरू अन्वेषण गर्नुहोस् र आफ्नो अवस्थाका लागि उपयुक्त AI टेम्प्लेट छान्नुहोस् | २० मिनेट |
| **२. प्रमाणीकरण** | डिप्लोय र प्रमाणीकरण | टेम्प्लेट डिप्लोय गर्नुहोस् `azd up` र पूर्वाधारले काम गर्छ भन्ने प्रमाणीकरण गर्नुहोस् | ३० मिनेट |
| **३. संरचना विश्लेषण** | संरचना बुझ्नुहोस् | टेम्प्लेटको संरचना, Bicep फाइलहरू र कोडको संगठन अन्वेषण गर्न GitHub Copilot प्रयोग गर्नुहोस् | ३० मिनेट |
| **४. कन्फिगरेसन** | azure.yaml को विस्तृत अध्ययन | दक्षता हासिल गर्नुहोस् `azure.yaml` कन्फिगरेसन, जीवनचक्र हुकहरू र वातावरणीय चरहरूमा | ३० मिनेट |
| **५. अनुकूलन** | आफ्नो आवश्यकता अनुसार बनाउनुहोस् | AI Search, tracing र evaluation सक्षम पार्नुहोस्, अनि आफ्नो अवस्थाअनुसार अनुकूलित गर्नुहोस् | ४५ मिनेट |
| **६. हटाउने** | सफा गर्नुहोस् | स्रोतहरू सुरक्षित रूपमा हटाउनुहोस् `azd down --purge` | १५ मिनेट |
| **७. समापन** | अर्का चरणहरू | उपलब्धिहरू र मुख्य अवधारणाहरूको समीक्षा गर्नुहोस्, अनि आफ्नो सिकाइ यात्रा जारी राख्नुहोस् | १५ मिनेट |

**कार्यशालाको प्रवाह:**
```
Introduction → Selection → Validation → Deconstruction → Configuration → Customization → Teardown → Wrap-up
     ↓            ↓           ↓              ↓               ↓              ↓            ↓           ↓
  Overview    Find the     Deploy &      Explore        Master         Customize     Clean up    Review &
             right        verify        code &        azure.yaml      for your      resources   next steps
             template                   structure                     scenario
```

#### 🚀 कार्यशाला सुरु गर्नुहोस्
```bash
# Option 1: GitHub Codespaces (Recommended)
# Click "Code" → "Create codespace on main" in the repository

# Option 2: Local Development
git clone https://github.com/microsoft/azd-for-beginners.git
cd azd-for-beginners/workshop
# Follow the setup instructions in workshop/README.md
```

#### 🎯 कार्यशालाबाट प्राप्त हुने सिकाइ
कार्यशाला पूरा गरेपछि सहभागीहरूले:
- **उत्पादनका लागि तयार AI एप्लिकेसनहरू डिप्लोय गर्नेछन्**: Microsoft Foundry सेवाहरूसँग AZD प्रयोग गर्नेछन्
- **बहु-एजेन्ट संरचनामा निपुण हुनेछन्**: समन्वित AI एजेन्ट समाधानहरू लागू गर्नेछन्
- **सुरक्षाका उत्कृष्ट अभ्यासहरू लागू गर्नेछन्**: प्रमाणीकरण र पहुँच नियन्त्रण कन्फिगर गर्नेछन्
- **विस्तारका लागि अनुकूलित गर्नेछन्**: लागत-किफायती र उत्कृष्ट कार्यसम्पादन गर्ने डिप्लोयमेन्टहरू डिजाइन गर्नेछन्
- **डिप्लोयमेन्टका समस्याहरू समाधान गर्नेछन्**: सामान्य समस्याहरू स्वतन्त्र रूपमा समाधान गर्नेछन्

#### 📖 कार्यशालाका स्रोतहरू
- **🎥 अन्तरक्रियात्मक गाइड**: [कार्यशाला सामग्रीहरू](workshop/README.md) - ब्राउजरमा चल्ने सिकाइ वातावरण
- **📋 मोड्युलअनुसारका निर्देशनहरू**:
  - [०. परिचय](workshop/docs/instructions/0-Introduction.md) - कार्यशालाको परिचय र उद्देश्यहरू
  - [१. छनोट](workshop/docs/instructions/1-Select-AI-Template.md) - AI टेम्प्लेटहरू खोज्नुहोस् र छान्नुहोस्
  - [२. प्रमाणीकरण](workshop/docs/instructions/2-Validate-AI-Template.md) - टेम्प्लेटहरू डिप्लोय र प्रमाणीकरण गर्नुहोस्
  - [३. संरचना विश्लेषण](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - टेम्प्लेटको संरचना अन्वेषण गर्नुहोस्
  - [४. कन्फिगरेसन](workshop/docs/instructions/4-Configure-AI-Template.md) - azure.yaml मा निपुण हुनुहोस्
  - [५. अनुकूलन](workshop/docs/instructions/5-Customize-AI-Template.md) - आफ्नो अवस्थाअनुसार अनुकूलित गर्नुहोस्
  - [६. हटाउने](workshop/docs/instructions/6-Teardown-Infrastructure.md) - स्रोतहरू सफा गर्नुहोस्
  - [७. समापन](workshop/docs/instructions/7-Wrap-up.md) - समीक्षा र आगामी चरणहरू
- **🛠AI कार्यशाला प्रयोगशाला**: [AI कार्यशाला प्रयोगशाला](docs/chapter-02-ai-development/ai-workshop-lab.md) - AI केन्द्रित अभ्यासहरू
- **💡 छिटो सुरु गर्नुहोस्**: [कार्यशाला सेटअप गाइड](workshop/README.md#browser-based-guide) - वातावरणको कन्फिगरेसन

**यसका लागि उपयुक्त**: कर्पोरेट तालिम, विश्वविद्यालयका पाठ्यक्रम, आफ्नै गतिमा सिकाइ र विकासकर्ता बुटक्याम्पहरू।

---

## 📖 विस्तृत अध्ययन: AZD का क्षमताहरू

आधारभूत सुविधाभन्दा पर, AZD ले उत्पादन डिप्लोयमेन्टका लागि शक्तिशाली सुविधाहरू प्रदान गर्छ:

- **टेम्प्लेटमा आधारित डिप्लोयमेन्टहरू** - सामान्य एप्लिकेसन ढाँचाहरूका लागि पहिल्यै निर्मित टेम्प्लेटहरू प्रयोग गर्नुहोस्
- **कोडका रूपमा पूर्वाधार** - Bicep वा Terraform प्रयोग गरेर Azure स्रोतहरू व्यवस्थापन गर्नुहोस्  
- **एकीकृत कार्यप्रवाहहरू** - एप्लिकेसनहरू सहज रूपमा प्रावधान गर्नुहोस्, डिप्लोय गर्नुहोस् र निगरानी गर्नुहोस्
- **विकासकर्तामैत्री** - विकासकर्ताको उत्पादकत्व र अनुभवका लागि अनुकूलित

### **AZD + Microsoft Foundry: AI डिप्लोयमेन्टका लागि उत्तम**

**AI समाधानका लागि AZD किन?** AI विकासकर्ताहरूले सामना गर्ने मुख्य चुनौतीहरू AZD ले सम्बोधन गर्छ:

- **AI का लागि तयार टेम्प्लेटहरू** - Microsoft Foundry Models, Azure AI Services र ML कार्यभारका लागि पहिल्यै कन्फिगर गरिएका टेम्प्लेटहरू
- **सुरक्षित AI डिप्लोयमेन्टहरू** - AI सेवा, API कुञ्जी र मोडेल एन्डपोइन्टका लागि अन्तर्निर्मित सुरक्षा ढाँचाहरू  
- **उत्पादन AI का ढाँचाहरू** - विस्तारयोग्य र लागत-किफायती AI एप्लिकेसन डिप्लोयमेन्टका उत्कृष्ट अभ्यासहरू
- **AI का सुरुदेखि अन्त्यसम्मका कार्यप्रवाहहरू** - उचित निगरानीसहित मोडेल विकासदेखि उत्पादन डिप्लोयमेन्टसम्म
- **लागत अनुकूलन** - AI कार्यभारका लागि स्रोतको विवेकपूर्ण बाँडफाँट र विस्तार रणनीतिहरू
- **Microsoft Foundry एकीकरण** - Microsoft Foundry मोडेल क्याटलग र एन्डपोइन्टहरूसँग सहज जडान

---

## 🎯 टेम्प्लेट र उदाहरणहरूको पुस्तकालय

### विशेष: Microsoft Foundry टेम्प्लेटहरू
**AI एप्लिकेसनहरू डिप्लोय गर्दै हुनुहुन्छ भने यहाँबाट सुरु गर्नुहोस्!**

> **टिप्पणी:** यी टेम्प्लेटहरूले विभिन्न AI ढाँचाहरू देखाउँछन्। केही बाह्य Azure Samples हुन् भने केही स्थानीय कार्यान्वयनहरू हुन्।

| टेम्प्लेट | अध्याय | जटिलता | सेवाहरू | प्रकार |
|----------|---------|------------|----------|------|
| [**AI च्याट सुरु गर्नुहोस्**](https://github.com/Azure-Samples/get-started-with-ai-chat) | अध्याय २ | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | बाह्य |
| [**AI एजेन्टहरू सुरु गर्नुहोस्**](https://github.com/Azure-Samples/get-started-with-ai-agents) | अध्याय २ | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| बाह्य |
| [**Azure Search + OpenAI डेमो**](https://github.com/Azure-Samples/azure-search-openai-demo) | अध्याय २ | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (पूर्वनिर्धारित) + Storage | बाह्य |
| [**OpenAI Chat App द्रुत सुरुवात**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | अध्याय २ | ⭐ | AzureOpenAI + Container Apps + Application Insights | बाह्य |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | अध्याय ५ | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | बाह्य |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | अध्याय ८ | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | बाह्य |
| [**Retail बहु-एजेन्ट समाधान**](examples/retail-scenario.md) | अध्याय ५ | ⭐⭐⭐⭐ | प्रस्तावित संरचना र पूर्वाधारको आधार ढाँचा; एप्लिकेसन कार्यान्वयन आवश्यक | **स्थानीय खाका** |

### विशेष: सिकाइका पूर्ण परिदृश्यहरू
**अध्यायअनुसार मिलाइएका सिकाइ टेम्प्लेटहरू; प्रत्येक अपस्ट्रीम परियोजनाको अवस्था जाँच्नुहोस्**

यी `todo-nodejs-mongo`, `todo-csharp-sql`, `todo-csharp-sql-swa-func`,
`todo-python-mongo-swa-func`र `contoso-chat` भण्डारहरू **अभिलेखित गरिएका थिए**
१० डिसेम्बर २०२६ मा जाँच गर्दा। तलका लिङ्कहरू ऐतिहासिक सन्दर्भ मात्र हुन्,
र सक्रिय डिप्लोयमेन्ट सिफारिस होइनन्। प्रयोग गर्नुहोस्
[स्थानीय एप्लिकेसनहरू](examples/README.md) वा पूर्वापेक्षाहरू
तपाईंले जाँच गर्नुभएको सक्रिय टेम्प्लेट। यहाँ कुनै पनि बाह्य टेम्प्लेटलाई उत्पादनका लागि तयार प्रमाणित गरिएको छैन।

| टेम्प्लेट | सिकाइ अध्याय | जटिलता | मुख्य सिकाइ |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | अध्याय २ | ⭐ | आधारभूत AI परिनियोजन ढाँचाहरू |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | अध्याय २ | ⭐⭐ | Azure AI Search प्रयोग गरी RAG कार्यान्वयन |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | अध्याय २ | ⭐⭐ | एजेन्टमा आधारित च्याट र नमुनाविशिष्ट मूल्याङ्कन परीक्षणहरू |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | अध्याय ५ | ⭐⭐⭐ | एजेन्ट फ्रेमवर्क र फङ्सन कलिङ |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | अध्याय ८ | ⭐⭐⭐ | इन्टरप्राइज AI संयोजन |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | अध्याय ५ | ⭐⭐⭐⭐ | ग्राहक र इन्भेन्टरी एजेन्टसहितको बहु-एजेन्ट संरचना |

### उदाहरणबाट सिक्ने प्रकार

> **📌 स्थानीय बनाम बाह्य उदाहरणहरू:**  
> **स्थानीय उदाहरणहरू** (यस रिपोमा) कार्यान्वयनको अवस्था र पूर्वापेक्षाहरू जाँच्न उदाहरणको README हेर्नुहोस्
> **बाह्य उदाहरणहरू** (Azure Samples) लिङ्क गरिएका रिपोहरू क्लोन गर्नुहोस्

#### स्थानीय उदाहरणहरू (प्रयोग गर्न तयार)
- [**Retail Multi-Agent Solution**](examples/retail-scenario.md) ARM पूर्वाधार संरचनासहितको आर्किटेक्चर खाका
  - प्रस्तावित ग्राहक र इन्भेन्टरी एजेन्टका भूमिकाहरू
  - अनुगमन, मूल्याङ्कन र एप्लिकेसन कोड कार्यान्वयन र प्रमाणीकरण गर्नुपर्छ
  - स्रोतहरू मात्र प्रोभिजन गर्दा काम गर्ने खुद्रा एप्लिकेसन बन्दैन

#### स्थानीय उदाहरणहरू - कन्टेनर एप्लिकेसनहरू (अध्याय २-५)
**यस रिपोमा कन्टेनर परिनियोजनका विस्तृत उदाहरणहरू:**
- [**कन्टेनर एपका उदाहरणहरू**](examples/container-app/README.md) कन्टेनराइज्ड परिनियोजनका लागि पूर्ण मार्गदर्शिका
  - [साधारण Flask API](../../examples/container-app/simple-flask-api) स्केल-टु-जीरो सुविधासहितको आधारभूत REST API
  - [माइक्रोसर्भिस आर्किटेक्चर](../../examples/container-app/microservices) दुई सेवाको सिकाइ नमुना; उत्पादन परिवेशका लागि थप सुदृढीकरण आवश्यक छ
  - द्रुत सुरुआत, उत्पादन र उन्नत परिनियोजनका ढाँचाहरू
  - अनुगमन, सुरक्षा र लागत अनुकूलनसम्बन्धी मार्गदर्शन

#### बाह्य उदाहरणहरू - साधारण एप्लिकेसनहरू (अध्याय १-२)
**ऐतिहासिक सन्दर्भहरू र सक्रिय कन्टेनर उदाहरण (प्रयोग गर्नुअघि अवस्था जाँच्नुहोस्):**
- [साधारण वेब एप - Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) आधारभूत परिनियोजन ढाँचाहरू
- [स्थिर वेबसाइट - React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) स्थिर सामग्रीको परिनियोजन
- [Container App - Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) REST API परिनियोजन

#### बाह्य उदाहरणहरू - डेटाबेस एकीकरण (अध्याय ३-४)  
- [डेटाबेस एप - C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) डेटाबेस जडानका ढाँचाहरू
- [Functions + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) सर्भरलेस डेटा कार्यप्रवाह

#### बाह्य उदाहरणहरू - उन्नत ढाँचाहरू (अध्याय ४-८)
- [Java माइक्रोसर्भिसहरू](https://github.com/Azure-Samples/java-microservices-aca-lab) बहु-सेवा आर्किटेक्चरहरू
- [Container Apps Jobs](https://github.com/Azure-Samples/container-apps-jobs) पृष्ठभूमि प्रशोधन  
- [इन्टरप्राइज ML पाइपलाइन](https://github.com/Azure/mlops-v2) MLOps सन्दर्भ ढाँचाहरू; सीधै प्रयोग गर्न मिल्ने AZD टेम्प्लेट होइन

### बाह्य टेम्प्लेट सङ्ग्रहहरू
- [**आधिकारिक AZD टेम्प्लेट ग्यालरी**](https://azure.github.io/awesome-azd/) आधिकारिक र समुदायका टेम्प्लेटहरूको चयनित सङ्ग्रह
- [**Azure Developer CLI टेम्प्लेटहरू**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) Microsoft Learn टेम्प्लेट दस्तावेजीकरण
- [**उदाहरणहरूको डाइरेक्टरी**](examples/README.md) विस्तृत व्याख्यासहितका स्थानीय सिकाइ उदाहरणहरू

---

## 📚 सिकाइका स्रोतहरू र सन्दर्भहरू

### द्रुत सन्दर्भहरू
- [**कमाण्ड चीट शीट**](resources/cheat-sheet.md) अध्यायअनुसार व्यवस्थित आवश्यक azd कमाण्डहरू
- [**शब्दावली**](resources/glossary.md) Azure र azd सम्बन्धी शब्दावली  
- [**बारम्बार सोधिने प्रश्नहरू**](resources/faq.md) सिकाइका अध्यायअनुसार व्यवस्थित सामान्य प्रश्नहरू
- [**अध्ययन मार्गदर्शिका**](resources/study-guide.md) व्यापक अभ्यासहरू

### व्यावहारिक कार्यशालाहरू
- [**AI कार्यशाला प्रयोगशाला**](docs/chapter-02-ai-development/ai-workshop-lab.md) आफ्ना AI समाधानहरूलाई AZD बाट परिनियोजन गर्न मिल्ने बनाउनुहोस् (२-३ घण्टा)
- [**अन्तरक्रियात्मक कार्यशाला**](workshop/README.md) MkDocs र GitHub Codespaces सहितका ८ मोड्युलका निर्देशित अभ्यासहरू
  - क्रम: परिचय → छनोट → प्रमाणीकरण → विश्लेषण → कन्फिगरेसन → अनुकूलन → हटाउने → समापन

### बाह्य सिकाइ स्रोतहरू
- [Azure Developer CLI दस्तावेजीकरण](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure Pricing Calculator](https://azure.microsoft.com/pricing/calculator/)
- [Azure Status](https://status.azure.com/)

### आफ्नो सम्पादकका लागि AI एजेन्ट सीपहरू
- [**skills.sh मा Microsoft Azure सीपहरू**](https://skills.sh/microsoft/github-copilot-for-azure) Azure AI, Foundry, परिनियोजन, निदान, लागत अनुकूलन र अन्यका लागि ३७ वटा खुला एजेन्ट सीपहरू। तिनलाई GitHub Copilot, Cursor, Claude Code वा समर्थित कुनै पनि एजेन्टमा स्थापना गर्नुहोस्:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 समस्या समाधानको द्रुत मार्गदर्शिका

**सुरुआतीहरूले सामना गर्ने सामान्य समस्याहरू र तत्काल समाधानहरू:**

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
<summary><strong>❌ "No subscription found" वा "Subscription not set"</strong></summary>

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
<summary><strong>❌ "InsufficientQuota" वा "Quota exceeded"</strong></summary>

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
<summary><strong>❌ "azd up" बीचमै असफल हुन्छ</strong></summary>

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
<summary><strong>❌ "Authentication failed" वा "Token expired"</strong></summary>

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
<summary><strong>❌ "Resource already exists" वा नामकरण द्वन्द्व</strong></summary>

```bash
# Inspect the conflicting resource before changing or deleting anything.
# For an isolated new deployment, create a separate environment:
azd env new dev-v2
azd up
```
</details>

<details>
<summary><strong>❌ टेम्प्लेट परिनियोजनमा धेरै समय लाग्दैछ</strong></summary>

**प्रतीक्षा गर्नुपर्ने सामान्य समय:**
- साधारण वेब एप: ५-१० मिनेट
- डेटाबेससहितको एप: १०-१५ मिनेट
- AI एप्लिकेसनहरू: १५-२५ मिनेट (OpenAI प्रोभिजनिङ ढिलो हुन्छ)

```bash
# Check progress
azd show

# If stuck >30 minutes, check Azure Portal:
azd monitor --overview
# Look for failed deployments
```
</details>

<details>
<summary><strong>❌ "Permission denied" वा "Forbidden"</strong></summary>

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
<summary><strong>❌ परिनियोजित एप्लिकेसनको URL फेला पार्न सकिँदैन</strong></summary>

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

### 📚 समस्या समाधानका पूर्ण स्रोतहरू

- **सामान्य समस्यासम्बन्धी मार्गदर्शिका:** [विस्तृत समाधानहरू](docs/chapter-07-troubleshooting/common-issues.md)
- **AI-विशिष्ट समस्याहरू:** [AI समस्या समाधान](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **डिबगिङ मार्गदर्शिका:** [चरणबद्ध डिबगिङ](docs/chapter-07-troubleshooting/debugging.md)
- **सहायता लिनुहोस्:** [Azure Discord](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 पाठ्यक्रम पूरा गर्ने र प्रमाणपत्र प्राप्त गर्ने

### प्रगति अनुगमन
प्रत्येक अध्यायमार्फत आफ्नो सिकाइ प्रगति अनुगमन गर्नुहोस्:

- [ ] **अध्याय १**: आधारभूत ज्ञान र द्रुत सुरुआत ✅
- [ ] **अध्याय २**: AI-प्रथम विकास ✅  
- [ ] **अध्याय ३**: कन्फिगरेसन र प्रमाणीकरण ✅
- [ ] **अध्याय ४**: कोडका रूपमा पूर्वाधार र परिनियोजन ✅
- [ ] **अध्याय ५**: बहु-एजेन्ट AI समाधानहरू ✅
- [ ] **अध्याय ६**: परिनियोजनपूर्व प्रमाणीकरण र योजना ✅
- [ ] **अध्याय ७**: समस्या समाधान र डिबगिङ ✅
- [ ] **अध्याय ८**: उत्पादन र इन्टरप्राइज ढाँचाहरू ✅

### सिकाइको प्रमाणीकरण
प्रत्येक अध्याय पूरा गरेपछि यी तरिकाले आफ्नो ज्ञान प्रमाणित गर्नुहोस्:
1. **व्यावहारिक अभ्यास**: अध्यायको व्यावहारिक परिनियोजन पूरा गर्नुहोस्
2. **ज्ञान जाँच**: आफ्नो अध्यायको बारम्बार सोधिने प्रश्नहरू खण्ड हेर्नुहोस्
3. **समुदायमा छलफल**: Azure Discord मा आफ्नो अनुभव साझा गर्नुहोस्
4. **अर्को अध्याय**: अर्को जटिलता तहमा जानुहोस्

### पाठ्यक्रम पूरा गर्दा प्राप्त हुने लाभहरू
सबै अध्याय पूरा गरेपछि तपाईंसँग यी हुनेछन्:
- **उत्पादन अनुभव**: Azure मा वास्तविक AI एप्लिकेसनहरू परिनियोजन गरेको अनुभव
- **व्यावसायिक सीपहरू**: इन्टरप्राइजका लागि तयार परिनियोजन क्षमता  
- **समुदायको मान्यता**: Azure विकासकर्ता समुदायको सक्रिय सदस्यता
- **करियर उन्नति**: मागमा रहेका AZD र AI परिनियोजनसम्बन्धी विशेषज्ञता

---

## 🤝 समुदाय र सहायता

### सहायता र समर्थन प्राप्त गर्नुहोस्
- **प्राविधिक समस्याहरू**: [बग रिपोर्ट गर्नुहोस् र सुविधाहरूको अनुरोध गर्नुहोस्](https://github.com/microsoft/azd-for-beginners/issues)
- **सिकाइसम्बन्धी प्रश्नहरू**: [Microsoft Azure Discord समुदाय](https://discord.gg/microsoft-azure) र [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **AI-विशिष्ट सहायता**: यसमा सामेल हुनुहोस् [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **दस्तावेजीकरण**: [Azure Developer CLI को आधिकारिक दस्तावेजीकरण](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### Microsoft Foundry Discord समुदायका अन्तर्दृष्टिहरू

**समुदायमा छलफल गरिएका विषयहरू:**
- बहु-सेवा परिनियोजन, प्रमाणपत्र व्यवस्थापन र उत्पादन तयारी
- AI-विशिष्ट टेम्प्लेटहरू, समस्या समाधान मार्गदर्शिकाहरू र उत्कृष्ट अभ्यासहरू

**हाम्रो समुदायमा सामेल भएर:**
- आफ्ना AZD + AI अनुभव साझा गर्नुहोस् र सहायता प्राप्त गर्नुहोस्
- नयाँ AI टेम्प्लेटहरूको प्रारम्भिक पूर्वावलोकन प्राप्त गर्नुहोस्
- AI परिनियोजनका उत्कृष्ट अभ्यासमा योगदान दिनुहोस्
- भविष्यका AI + AZD सुविधाहरूको विकासमा प्रभाव पार्नुहोस्

### पाठ्यक्रममा योगदान गर्नुहोस्
हामी योगदानहरूलाई स्वागत गर्छौँ! कृपया हाम्रो [योगदान मार्गदर्शिका](CONTRIBUTING.md) हेर्नुहोस्, जसमा यी विषयहरूको विवरण छ:
- **सामग्री सुधार**: अवस्थित अध्याय र उदाहरणहरूलाई अझ राम्रो बनाउनुहोस्
- **नयाँ उदाहरणहरू**: वास्तविक परिस्थितिका उदाहरण र टेम्प्लेटहरू थप्नुहोस्  
- **अनुवाद**: बहुभाषिक समर्थन कायम राख्न सहयोग गर्नुहोस्
- **बग रिपोर्टहरू**: शुद्धता र स्पष्टता सुधार गर्नुहोस्
- **समुदायका मापदण्डहरू**: समावेशी समुदायका हाम्रा दिशानिर्देश पालना गर्नुहोस्

---

## 📄 पाठ्यक्रमसम्बन्धी जानकारी

### लाइसेन्स
यो परियोजना MIT License अन्तर्गत इजाजतपत्र प्राप्त छ - विवरणका लागि [LICENSE](../../LICENSE) फाइल हेर्नुहोस्।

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
[![सुरुआतीहरूका लागि AI एजेन्टहरू](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### जेनेरेटिभ AI शृङ्खला
[![सुरुआतीहरूका लागि जेनेरेटिभ AI](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![जेनेरेटिभ AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![जेनेरेटिभ AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![जेनेरेटिभ AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### मुख्य सिकाइ
[![सुरुआतीहरूका लागि ML](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![सुरुआतीहरूका लागि डेटा विज्ञान](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![सुरुआतीहरूका लागि AI](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![सुरुआतीहरूका लागि साइबर सुरक्षा](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![सुरुआतीहरूका लागि वेब विकास](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![सुरुआतीहरूका लागि IoT](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![सुरुआतीहरूका लागि XR विकास](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot शृङ्खला
[![AI-सहयोगी प्रोग्रामिङका लागि Copilot](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![C का लागि Copilot#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot Adventure](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ पाठ्यक्रम नेभिगेसन

**🚀 सिक्न सुरु गर्न तयार हुनुहुन्छ?**

**शुरुवातकर्ताहरू**: यहाँबाट सुरु गर्नुहोस् [अध्याय १: आधारभूत कुरा र द्रुत सुरुवात](#-chapter-1-foundation--quick-start)  
**AI विकासकर्ताहरू**: यहाँ जानुहोस् [अध्याय २: AI-प्रथम विकास](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
**अनुभवी विकासकर्ताहरू**: यहाँबाट सुरु गर्नुहोस् [अध्याय ३: कन्फिगरेसन र प्रमाणीकरण](#️-chapter-3-configuration--authentication)

**अर्का चरणहरू**: [अध्याय १ सुरु गर्नुहोस् - AZD का आधारभूत कुरा](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->