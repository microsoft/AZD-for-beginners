# नवशिक्यांसाठी AZD: संरचित शिक्षणप्रवास

![नवशिक्यांसाठी AZD](../../translated_images/mr/azdbeginners.5527441dd9f74068.webp) 

[![GitHub वरील निरीक्षक](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![GitHub फॉर्क्स](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![GitHub स्टार्स](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![Azure Discord](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### स्वयंचलित भाषांतरे (नेहमी अद्ययावत)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[अरबी](../ar/README.md) | [बंगाली](../bn/README.md) | [बल्गेरियन](../bg/README.md) | [बर्मी (म्यानमार)](../my/README.md) | [चिनी (सरलीकृत)](../zh-CN/README.md) | [चिनी (पारंपरिक, हाँगकाँग)](../zh-HK/README.md) | [चिनी (पारंपरिक, मकाऊ)](../zh-MO/README.md) | [चिनी (पारंपरिक, तैवान)](../zh-TW/README.md) | [क्रोएशियन](../hr/README.md) | [चेक](../cs/README.md) | [डॅनिश](../da/README.md) | [डच](../nl/README.md) | [एस्टोनियन](../et/README.md) | [फिनिश](../fi/README.md) | [फ्रेंच](../fr/README.md) | [जर्मन](../de/README.md) | [ग्रीक](../el/README.md) | [हिब्रू](../he/README.md) | [हिंदी](../hi/README.md) | [हंगेरियन](../hu/README.md) | [इंडोनेशियन](../id/README.md) | [इटालियन](../it/README.md) | [जपानी](../ja/README.md) | [कन्नड](../kn/README.md) | [ख्मेर](../km/README.md) | [कोरियन](../ko/README.md) | [लिथुआनियन](../lt/README.md) | [मलय](../ms/README.md) | [मल्याळम](../ml/README.md) | [मराठी](./README.md) | [नेपाळी](../ne/README.md) | [नायजेरियन पिजिन](../pcm/README.md) | [नॉर्वेजियन](../no/README.md) | [पर्शियन (फारसी)](../fa/README.md) | [पोलिश](../pl/README.md) | [पोर्तुगीज (ब्राझील)](../pt-BR/README.md) | [पोर्तुगीज (पोर्तुगाल)](../pt-PT/README.md) | [पंजाबी (गुरुमुखी)](../pa/README.md) | [रोमानियन](../ro/README.md) | [रशियन](../ru/README.md) | [सर्बियन (सिरिलिक)](../sr/README.md) | [स्लोव्हाक](../sk/README.md) | [स्लोव्हेनियन](../sl/README.md) | [स्पॅनिश](../es/README.md) | [स्वाहिली](../sw/README.md) | [स्वीडिश](../sv/README.md) | [टागालॉग (फिलिपिनो)](../tl/README.md) | [तमिळ](../ta/README.md) | [तेलुगू](../te/README.md) | [थाई](../th/README.md) | [तुर्की](../tr/README.md) | [युक्रेनियन](../uk/README.md) | [उर्दू](../ur/README.md) | [व्हिएतनामी](../vi/README.md)

> **स्थानिक पातळीवर क्लोन करायचे आहे??**
>
> या रिपॉझिटरीमध्ये ५० हून अधिक भाषांतील भाषांतरे आहेत, ज्यामुळे डाउनलोडचा आकार लक्षणीयरीत्या वाढतो. भाषांतरांशिवाय क्लोन करण्यासाठी sparse checkout वापरा:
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
> यामुळे अभ्यासक्रम पूर्ण करण्यासाठी आवश्यक असलेले सर्व काही, खूप जलद डाउनलोडसह मिळते.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 आज azd मध्ये काय नवीन आहे

> **नमुना प्रमाणीकरणाची आधाररेषा (2026-12-10):** सर्वात अलीकडील स्थिर कोर आवृत्ती
> [azd 1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
> या आवृत्तीत पर्यावरणातील मूल्ये बदलताना अवतरणचिन्हे, बॅकस्लॅशेस,
> आणि Bicep मधील नवीन ओळी जतन केल्या जातात/Terraform पॅरामीटर्स. विद्यमान पाइपलाइन पुन्हा चालवून
> `azd pipeline config` तयार झालेले बदल तपासा. नवीन
> `azd infra generate` एक्स्टेंशन-प्रोव्हायडर समर्थन अद्याप **पूर्वावलोकनात आहे**.
> प्रत्यक्षात काय [तपासले गेले आहे](examples/VALIDATION.md) हे पाहण्यासाठी
> नमुना प्रमाणीकरण नोंद पहा; रिलीजचे पुनरावलोकन म्हणजे क्लाउडवर यशस्वी तैनातीचा पुरावा नव्हे.

### डिसेंबरमधील नमुन्यांच्या तपासण्यांचा तुमच्या शिक्षणासाठी काय अर्थ आहे

सुरुवात करा [चार स्थानिक अनुप्रयोग नमुन्यांपासून](examples/README.md)ज्यांच्यासाठी दिनांकित Azure-आधारित पडताळणीचे पुरावे आहेत. रिटेल इन्व्हेंटरी आणि एम्बेडिंग कॉल्स
देखील यशस्वी झाले; मात्र संपूर्ण बहु-प्रदेशीय रिटेल तैनाती अजूनही अडलेली आहे;
त्यातील कंटेनर्स केवळ जागा राखीव ठेवणारे आहेत, कार्यरत बहु-एजंट अनुप्रयोग नाहीत.
पूर्ण Bookworm

डेव्ह-कंटेनर प्रतिमा [तयार होते. प्रमाणीकरण नेटवर्कवर डीफॉल्ट पोस्ट-क्रिएट प्रक्रियेला सार्वजनिक PyPI TLS त्रुटी आल्या;](docs/chapter-01-foundation/dev-containers.md)
स्पष्टपणे निर्दिष्ट केलेल्या प्रमाणपत्र-सत्यापित मिररने सेटअप पूर्ण केले. पिन केलेल्या दहा
बाह्य रिपॉझिटरींमध्ये, घटकांच्या बिल्ड चाचण्यांपैकी २० पैकी ११
पूर्ण झाल्या आणि नऊ/अजूनही अडलेल्या आहेत. हे निकाल बाह्य Azure तैनातींचे प्रमाणीकरण करत नाहीत.
वापरा
अभ्यास मार्गदर्शिका [सरावासाठी मार्ग मिळवण्यासाठी आणि](resources/study-guide.md) प्रमाणीकरण नोंद
[अचूक पुरावे आणि मर्यादा पाहण्यासाठी.](examples/VALIDATION.md) Foundry GA अद्यतन

> 📌 **सामान्य उपलब्धता (2026-11-09):** 1.0 बंडलची सामान्य उपलब्धता जाहीर केली आहे **`microsoft.foundry` जाहीर केले**, ५ नोव्हेंबर २०२६ रोजी [. वापरा](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)आणि ते यासह स्थापित करा **`azd >= 1.37.0`** . सेटअप, स्थानिक चाचणी आणि तैनातीसाठी `azd ext install microsoft.foundry`होस्ट केलेल्या एजंटसाठीच्या मार्गदर्शिकेचे अनुसरण करा [. हे अद्यतन प्रकाशित मार्गदर्शनावर आधारित आहे, प्रत्यक्ष Azure तैनातीवर नाही; बंडल GA झाल्याने प्रत्येक ऐच्छिक सुविधा, एक्स्टेंशन किंवा SDK सामान्यपणे उपलब्ध होत नाही.](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) Azure Developer CLI समर्थित होस्ट, टेम्पलेट्स आणि एक्स्टेंशन्सद्वारे वेब अॅप्स, API आणि AI एजंट्ससह अनेक अनुप्रयोग प्रकारांना समर्थन देते.

याचा तुमच्यासाठी अर्थ असा आहे:

Foundry विकासासाठीचे GA बंडल

- **एजंट्स, प्रोजेक्ट्स आणि Agent Inspector यांसह सात मुख्य एक्स्टेंशन्स स्थापित करते. एजंटचा कोड आणि तैनातीची सेटिंग्ज एकत्र राहतात.** `microsoft.foundry` आधी स्थानिक पातळीवर चाचणी करा, मग तुमचा कोड तैनात करा `azure.yaml`.
- **वापरा.** आणि `azd ai agent init --deploy-mode code`, `azd provision`स्थानिक विनंत्या आणि प्रतिसाद तपासण्यासाठी. त्यानंतर Foundry मध्ये रिमोट बिल्डसाठी `azd ai agent run` वापरा `azd deploy` यासाठी स्थानिक कंटेनर बिल्डची गरज नाही.
- **गुणवत्तेचे स्वतंत्रपणे मोजमाप करा.** स्थापित करा **`azure.ai.evaluations`** यासाठी `azd ai eval generate`, `init`आणि `run start`; हे बंडलमध्ये समाविष्ट नाही. तपासलेले डेटासेट्स आणि रुब्रिक्स तुमच्या कोडसोबत ठेवा. जुन्या प्रोजेक्ट्ससाठी [मूल्यमापन आणि ऑप्टिमायझेशन स्थलांतर मार्गदर्शिकेचे अनुसरण करा](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **CI मध्ये कॉन्फिगरेशन पुन्हा वापरा/CD.** यशस्वी झाल्यानंतर `azd up`पाइपलाइन कॉन्फिगर करा `azd pipeline config`रनरवर बंडल स्थापित करा आणि तयार झालेले प्रमाणीकरण व पर्यावरण सेटिंग्ज जतन करा.
- **दैनंदिन वापरातील मूलभूत गोष्टी अधिक सुरळीत.** अलीकडील आवृत्त्यांमुळे `azd init` आयडेम्पोटंट (सुरक्षितपणे पुन्हा चालवता येण्याजोगे)झाले; तसेच `azd auth login` कालबाह्य टोकन्स आपोआप साफ केले आणि प्रथमच चालवताना सोपी सेटअप सूचना जोडली. `azd tool` पहिल्यांदा सेटअप करण्याची सूचना.
- **मुख्य कार्यप्रवाह बदललेला नाही.** तुम्ही todo अॅप, मायक्रोसर्व्हिस किंवा बहु-एजंट AI सोल्यूशन तैनात करत असाल, तरी कमांड्स सारख्याच आहेत.

> **Aspire वापरकर्त्यांसाठी टीप:** Microsoft आता या उत्पादनाचा उल्लेख फक्त **Aspire** (पूर्वी “.NET Aspire”)असा करते. azd चे Aspire समर्थन बदललेले नाही—फक्त नाव अद्ययावत केले आहे.

तुम्ही यापूर्वी azd वापरले असल्यास, AI समर्थन हा त्याचा नैसर्गिक विस्तार आहे—वेगळे साधन किंवा प्रगत अभ्यासक्रम नाही. तुम्ही नव्याने सुरुवात करत असाल, तर प्रत्येक गोष्टीसाठी चालणारा एकच कार्यप्रवाह शिकाल.

---

## 🚀 Azure Developer CLI म्हणजे काय (azd)?

**Azure Developer CLI (azd)** हे विकासकांसाठी सोपे असे कमांड-लाइन साधन आहे, जे Azure वर अनुप्रयोग तैनात करणे सुलभ करते. अनेक Azure संसाधने हाताने तयार करून जोडण्याऐवजी, तुम्ही एका कमांडने संपूर्ण अनुप्रयोग तैनात करू शकता.

### ची जादू `azd up`

```bash
# This single command does everything:
# ✅ Creates all Azure resources  
# ✅ Configures networking and security
# ✅ Builds your application code
# ✅ Deploys to Azure
# ✅ Gives you a working URL
azd up
```

टेम्पलेटमध्ये अनुप्रयोग आणि इन्फ्रास्ट्रक्चर कॉन्फिगरेशन दिलेले असते. यशस्वी तैनातीसाठी तरीही समर्थित सेवा/मॉडेल्स, पुरेसा कोटा आणि परवानग्या, योग्य इनपुट्स आणि तैनात केलेल्या अनुप्रयोगाची पडताळणी आवश्यक असते. `azd up` यामुळे टेम्पलेट आपोआप सुरक्षित, नियमांचे पालन करणारे किंवा उत्पादनासाठी तयार होत नाही.

---

## ❓ Azure Developer CLI आणि Azure CLI: फरक काय?

नवशिक्यांकडून सर्वाधिक विचारला जाणारा प्रश्न हा आहे. सोपे उत्तर असे:

| वैशिष्ट्य | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| **उद्देश** | स्वतंत्र Azure संसाधने व्यवस्थापित करणे | संपूर्ण अनुप्रयोग तैनात करणे |
| **दृष्टिकोन** | इन्फ्रास्ट्रक्चर-केंद्रित | अनुप्रयोग-केंद्रित |
| **उदाहरण** | `az webapp create --name myapp...` | `azd up` |
| **शिकण्याचा आलेख** | Azure सेवा माहीत असणे आवश्यक | फक्त तुमचे अॅप माहीत असणे पुरेसे |
| **सर्वोत्तम उपयोग** | DevOps, इन्फ्रास्ट्रक्चर | विकासक, प्रोटोटाइपिंग |

### सोपे उदाहरण

- **Azure CLI** घर बांधण्यासाठीची सर्व साधने—हातोडे, करवती, खिळे—असल्यासारखे आहे. तुम्ही काहीही बांधू शकता, पण बांधकामाचे ज्ञान असणे आवश्यक आहे.
- **Azure Developer CLI** कंत्राटदार नेमल्यासारखे आहे—तुम्हाला काय हवे ते सांगता आणि बांधकामाची जबाबदारी ते घेतात.

### प्रत्येकाचा वापर कधी करावा

| परिस्थिती | हे वापरा |
|----------|----------|
| “मला माझे वेब अॅप पटकन तैनात करायचे आहे” | `azd up` |
| “मला फक्त स्टोरेज खाते तयार करायचे आहे” | `az storage account create` |
| “मी संपूर्ण AI अनुप्रयोग तयार करत आहे” | `azd init --template azure-search-openai-demo` |
| “मला विशिष्ट Azure संसाधनातील त्रुटी शोधायची आहे” | `az resource show` |
| “मला माझ्या कॉन्फिगर केलेल्या उत्पादन वातावरणात तैनात करायचे आहे” | पुढे जाण्यापूर्वी कॉन्फिगरेशन, प्रवेश, खर्च आणि कार्यान्वयनविषयक अटी तपासा `azd up --environment production` |

### ते एकत्र काम करतात!

AZD आणि Azure CLI यांचे प्रमाणीकरण आणि कॉन्फिगरेशन स्वतंत्र आहेत. AZD साठी वापरा `azd auth login` आणि `az login` हुक किंवा निदान कमांडला स्पष्टपणे Azure CLI आवश्यक असल्यास ते वापरा. तुम्ही दोन्ही वापरू शकता:
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 Awesome AZD मध्ये टेम्पलेट्स शोधा

शून्यापासून सुरुवात करू नका! **Awesome AZD** ही तैनातीसाठी तयार टेम्पलेट्सची समुदायाने जमवलेली सूची आहे:

| संसाधन | वर्णन |
|----------|-------------|
| 🔗 [**Awesome AZD गॅलरी**](https://azure.github.io/awesome-azd/) | एका क्लिकमध्ये तैनात करता येणारी २०० हून अधिक टेम्पलेट्स पाहा |
| 🔗 [**टेम्पलेट सादर करा**](https://github.com/Azure/awesome-azd/issues) | तुमचे स्वतःचे टेम्पलेट समुदायासाठी योगदान द्या |
| 🔗 [**GitHub रिपॉझिटरी**](https://github.com/Azure/awesome-azd) | स्टार द्या आणि स्रोत पाहा |

### Awesome AZD मधील लोकप्रिय AI टेम्पलेट्स

प्रत्येक टेम्पलेटसाठी स्वतंत्र रिकामी डिरेक्टरी निवडा; खालील कमांड्स पर्यायी आहेत. शेवटचा `.` त्या डिरेक्टरीची सुरुवात करतो.

```bash
# RAG Chat with Microsoft Foundry Models + AI Search
azd init --template azure-search-openai-demo .

# Quick AI Chat Application
azd init --template openai-chat-app-quickstart .

# AI Agents with Foundry Agents
azd init --template get-started-with-ai-agents .
```

---

## 🎯 ३ टप्प्यांत सुरुवात करा

सुरू करण्यापूर्वी, तुम्हाला तैनात करायच्या टेम्पलेटसाठी तुमचे मशीन तयार असल्याची खात्री करा:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

आवश्यक तपासणीपैकी कोणतीही अयशस्वी झाल्यास, आधी ती दुरुस्त करा आणि मग जलद सुरुवात करा.

### टप्पा १: AZD स्थापित करा (२ मिनिटे)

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

### टप्पा २: AZD साठी प्रमाणीकरण करा

```bash
# Optional if you plan to use Azure CLI commands directly in this course
az login

# Required for AZD workflows
azd auth login
```

तुम्हाला कोणता पर्याय आवश्यक आहे हे निश्चित नसेल, तर संपूर्ण सेटअप प्रक्रियेसाठी येथे दिलेल्या सूचनांचे अनुसरण करा [इन्स्टॉलेशन आणि सेटअप](docs/chapter-01-foundation/installation.md#authentication-setup).

### पायरी 3: तुमचे पहिले अॅप तैनात करा

```bash
# From a checkout of this repository; Docker must be running
cd examples/container-app/simple-flask-api

# Review and create the sample's resources
azd up

# Verify the deployed application
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

अपेक्षित: HTTP 200 आणि `"status": "healthy"`असा संदेश. तैनाती पूर्ण झाल्याचा संदेश
एकटाच अनुप्रयोग कार्यरत असल्याचा पुरावा नाही. जुना `todo-nodejs-mongo`
टेम्पलेट संग्रहित केलेला आहे; या जलद प्रारंभासाठी देखभाल केलेला स्थानिक नमुना वापरा.

### संसाधने साफ करा (विसरू नका!)

```bash
# Review the resources before confirming their removal
azd down
```

निवडलेल्या नमुना निर्देशिकेतून साफसफाई चालवा आणि पुष्टी करण्यापूर्वी नेमके वातावरण
आणि संसाधन गट तपासा. Azure मध्ये काढून टाकल्याची खात्री करा; सादर केलेली
विनंती म्हणजे हटवण्याची प्रक्रिया पूर्ण झाली असे नाही. पुन्हा वापरलेल्या Foundry संसाधनांसाठी आणि Retail ARM
तैनातींसाठी स्वतंत्र [साफसफाईची तपासणी](examples/README.md#cleanup).
प्रमाणपत्रे, खाजगी खाते/संसाधन अभिज्ञापक आणि वातावरणाचे डंप
कमिट, इश्यू आणि पुल रिक्वेस्टमध्ये समाविष्ट करू नका.

---

## 📚 हा अभ्यासक्रम कसा वापरावा

हा अभ्यासक्रम तयार केला आहे **टप्प्याटप्प्याने शिकण्यासाठी** - तुम्हाला सोयीचे वाटेल तिथून सुरुवात करा आणि पुढे प्रगती करा:

| तुमचा अनुभव | इथून सुरुवात करा |
|-----------------|------------|
| **Azure मध्ये अगदी नवीन** | [अध्याय 1: मूलभूत माहिती](#-chapter-1-foundation--quick-start) |
| **Azure माहीत आहे, AZD नवीन आहे** | [अध्याय 1: मूलभूत माहिती](#-chapter-1-foundation--quick-start) |
| **AI अॅप्स तैनात करायचे आहेत** | [अध्याय 2: AI-केंद्रित विकास](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| **प्रत्यक्ष सराव हवा आहे** | [🎓 संवादात्मक कार्यशाळा](workshop/README.md) - मार्गदर्शित प्रयोगशाळा: 3-4 तास |
| **प्रॉडक्शन पॅटर्न्स हवे आहेत** | [अध्याय 8: प्रॉडक्शन आणि एंटरप्राइझ](#-chapter-8-production--enterprise-patterns) |

### जलद सेटअप

1. **ही रेपॉझिटरी फोर्क करा**: [![GitHub फोर्क्स](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. **क्लोन करा**: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. **मदत मिळवा**: [Azure Discord समुदाय](https://discord.com/invite/ByRwuEEgH4)

> **स्थानिक पातळीवर क्लोन करायला प्राधान्य आहे??**

> या रेपॉझिटरीमध्ये 50 पेक्षा जास्त भाषांतील भाषांतरे आहेत, त्यामुळे डाउनलोडचा आकार लक्षणीयरीत्या वाढतो. भाषांतरांशिवाय क्लोन करण्यासाठी sparse checkout वापरा:
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> यामुळे डाउनलोड खूप जलद होईल आणि अभ्यासक्रम पूर्ण करण्यासाठी आवश्यक असलेली सर्व सामग्री मिळेल.


## अभ्यासक्रमाचा आढावा

Azure Developer CLI वर प्रभुत्व मिळवा (azd) टप्प्याटप्प्याने शिकण्यासाठी तयार केलेल्या अध्यायांद्वारे. **Microsoft Foundry समाकलनासह AI अनुप्रयोगांच्या तैनातीवर विशेष भर.**

### आधुनिक विकासकांसाठी हा अभ्यासक्रम का आवश्यक आहे

AI वर्कलोड तैनात करणाऱ्या विकासकांना सामान्यतः पुढील गोष्टींसाठी मार्गदर्शनाची गरज असते:
- अनेक सेवांच्या गुंतागुंतीच्या AI रचना
- प्रॉडक्शन AI तैनातीसाठी सर्वोत्तम पद्धती  
- Azure AI सेवा समाकलन आणि कॉन्फिगरेशन
- AI वर्कलोडसाठी खर्चाचे ऑप्टिमायझेशन
- AI-विशिष्ट तैनाती समस्यांचे निराकरण

### अभ्यासाची उद्दिष्टे

हा संरचित अभ्यासक्रम पूर्ण केल्यावर तुम्ही:
- **AZD ची मूलतत्त्वे आत्मसात कराल**: मूलभूत संकल्पना, इन्स्टॉलेशन आणि कॉन्फिगरेशन
- **AI अनुप्रयोग तैनात कराल**: Microsoft Foundry सेवांसह AZD वापराल
- **Infrastructure as Code लागू कराल**: Bicep टेम्पलेट्सद्वारे Azure संसाधने व्यवस्थापित कराल
- **तैनातीतील समस्यांचे निराकरण कराल**: सामान्य समस्या सोडवाल आणि डीबग कराल
- **प्रॉडक्शनसाठी ऑप्टिमाइझ कराल**: सुरक्षा, स्केलिंग, मॉनिटरिंग आणि खर्च व्यवस्थापन
- **मल्टी-एजंट उपाय तयार कराल**: गुंतागुंतीच्या AI रचना तैनात कराल

## सुरू करण्यापूर्वी: खाती, प्रवेश आणि गृहीतके

अध्याय 1 सुरू करण्यापूर्वी, पुढील गोष्टी तयार असल्याची खात्री करा. या मार्गदर्शिकेतील इन्स्टॉलेशनच्या पुढील पायऱ्या या मूलभूत गोष्टी आधीच पूर्ण झाल्या आहेत असे गृहीत धरतात.

- **Azure सदस्यता**: तुम्ही कामासाठीची किंवा स्वतःची विद्यमान सदस्यता वापरू शकता, किंवा सुरुवात करण्यासाठी [मोफत चाचणी](https://aka.ms/azurefreetrial) तयार करू शकता.
- **Azure संसाधने तयार करण्याची परवानगी**: बहुतेक सरावांसाठी, तुमच्याकडे लक्ष्य सदस्यतेवर किंवा संसाधन गटावर किमान **Contributor** प्रवेश असावा. काही अध्यायांमध्ये तुम्ही संसाधन गट, व्यवस्थापित ओळखी आणि RBAC असाइनमेंट तयार करू शकता असेही गृहीत धरले जाऊ शकते.
- [**GitHub खाते**](https://github.com): रेपॉझिटरी फोर्क करणे, स्वतःचे बदल नोंदवणे आणि कार्यशाळेसाठी GitHub Codespaces वापरणे यासाठी हे उपयुक्त आहे.
- **टेम्पलेट चालवण्याच्या पूर्वअटी**: काही टेम्पलेट्सना Node.js, Python, Java किंवा Docker यांसारखी स्थानिक साधने लागतात. हरवलेली साधने आधीच लक्षात यावीत म्हणून सुरुवात करण्यापूर्वी सेटअप व्हॅलिडेटर चालवा.
- **टर्मिनल वापरण्याची मूलभूत ओळख**: तज्ज्ञ असण्याची गरज नाही, पण यांसारख्या कमांड चालवण्याची सवय असावी `git clone`, `azd auth login`, आणि `azd up`.

> **एंटरप्राइझ सदस्यतेमध्ये काम करत आहात?**
> तुमचे Azure वातावरण प्रशासकाद्वारे व्यवस्थापित होत असल्यास, वापरण्याची योजना असलेल्या सदस्यतेमध्ये किंवा संसाधन गटात संसाधने तैनात करू शकता याची आधीच खात्री करा. तसे शक्य नसल्यास, सुरुवात करण्यापूर्वी सँडबॉक्स सदस्यता किंवा Contributor प्रवेश मागा.

> **Azure मध्ये नवीन आहात?**
> स्वतःची Azure चाचणी किंवा पे-अॅज-यू-गो सदस्यता येथे सुरू करा https://aka.ms/azurefreetrial जेणेकरून टेनंट-स्तरीय मंजुरीची वाट न पाहता तुम्ही सर्व सराव सुरुवातीपासून शेवटपर्यंत पूर्ण करू शकाल.

## 🗺️ अभ्यासक्रमाचा नकाशा: अध्यायानुसार जलद नेव्हिगेशन

प्रत्येक अध्यायासाठी शिकण्याची उद्दिष्टे, जलद प्रारंभ आणि सराव असलेली स्वतंत्र README आहे:

| अध्याय | विषय | धडे | कालावधी | काठिण्य |
|---------|-------|---------|----------|------------|
| **[अध्याय 1: मूलभूत माहिती](docs/chapter-01-foundation/README.md)** | सुरुवात | [AZD ची मूलतत्त्वे](docs/chapter-01-foundation/azd-basics.md) &#124; [इन्स्टॉलेशन](docs/chapter-01-foundation/installation.md) &#124; [पहिला प्रकल्प](docs/chapter-01-foundation/first-project.md) | 30-45 मिनिटे | ⭐ |
| **[अध्याय 2: AI विकास](docs/chapter-02-ai-development/README.md)** | AI-केंद्रित अॅप्स | [Foundry समाकलन](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [AI एजंट्स](docs/chapter-02-ai-development/agents.md) &#124; [मॉडेल तैनाती](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [कार्यशाळा](docs/chapter-02-ai-development/ai-workshop-lab.md) | 1-2 तास | ⭐⭐ |
| **[अध्याय 3: कॉन्फिगरेशन](docs/chapter-03-configuration/README.md)** | प्रमाणीकरण आणि सुरक्षा | [कॉन्फिगरेशन](docs/chapter-03-configuration/configuration.md) &#124; [प्रमाणीकरण आणि सुरक्षा](docs/chapter-03-configuration/authsecurity.md) | 45-60 मिनिटे | ⭐⭐ |
| **[अध्याय 4: पायाभूत सुविधा](docs/chapter-04-infrastructure/README.md)** | IaC आणि तैनाती | [तैनाती मार्गदर्शक](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [प्रोव्हिजनिंग](docs/chapter-04-infrastructure/provisioning.md) | 1-1.5 तास | ⭐⭐⭐ |
| **[अध्याय 5: मल्टी-एजंट](docs/chapter-05-multi-agent/README.md)** | AI एजंट उपाय | [रिटेल परिस्थिती](examples/retail-scenario.md) &#124; [समन्वय पॅटर्न्स](docs/chapter-06-pre-deployment/coordination-patterns.md) | 2-3 तास | ⭐⭐⭐⭐ |
| **[अध्याय 6: तैनातीपूर्व तयारी](docs/chapter-06-pre-deployment/README.md)** | नियोजन आणि पडताळणी | [पूर्वतपासण्या](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [क्षमता नियोजन](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [SKU निवड](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [App Insights](docs/chapter-06-pre-deployment/application-insights.md) | 1 तास | ⭐⭐ |
| **[अध्याय 7: समस्यानिवारण](docs/chapter-07-troubleshooting/README.md)** | डीबग आणि निराकरण | [सामान्य समस्या](docs/chapter-07-troubleshooting/common-issues.md) &#124; [डीबगिंग](docs/chapter-07-troubleshooting/debugging.md) &#124; [AI समस्या](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | 1-1.5 तास | ⭐⭐ |
| **[अध्याय 8: प्रॉडक्शन](docs/chapter-08-production/README.md)** | एंटरप्राइझ पॅटर्न्स | [प्रॉडक्शन पद्धती](docs/chapter-08-production/production-ai-practices.md) | 2-3 तास | ⭐⭐⭐⭐ |
| **[🎓 कार्यशाळा](workshop/README.md)** | प्रत्यक्ष प्रयोगशाळा | [परिचय](workshop/docs/instructions/0-Introduction.md) &#124; [निवड](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [पडताळणी](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [विघटन](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [कॉन्फिगरेशन](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [सानुकूलन](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [संसाधने काढून टाकणे](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [समारोप](workshop/docs/instructions/7-Wrap-up.md) | 3-4 तास | ⭐⭐ |

**अभ्यासक्रमाचा एकूण कालावधी:** ~10-14 तास | **कौशल्यातील प्रगती:** नवशिक्या → प्रॉडक्शनसाठी सज्ज

---

## 📚 शिकण्याचे अध्याय

*अनुभवाची पातळी आणि उद्दिष्टांनुसार तुमचा शिकण्याचा मार्ग निवडा*

### 🚀 अध्याय 1: मूलभूत माहिती आणि जलद प्रारंभ
**पूर्वअटी**: Azure सदस्यता, कमांड लाइनचे मूलभूत ज्ञान  
**कालावधी**: 30-45 मिनिटे  
**काठिण्य**: ⭐

#### तुम्ही काय शिकाल
- Azure Developer CLI ची मूलभूत तत्त्वे समजून घेणे
- तुमच्या प्लॅटफॉर्मवर AZD इन्स्टॉल करणे
- तुमची पहिली यशस्वी तैनाती

#### अभ्यासासाठीची साधने
- **🎯 इथून सुरुवात करा**: [Azure Developer CLI म्हणजे काय?](#-what-is-azure-developer-cli-azd)
- **📖 सिद्धांत**: [AZD ची मूलतत्त्वे](docs/chapter-01-foundation/azd-basics.md) - मुख्य संकल्पना आणि संज्ञा
- **⚙️ सेटअप**: [इन्स्टॉलेशन आणि सेटअप](docs/chapter-01-foundation/installation.md) - प्लॅटफॉर्मनुसार मार्गदर्शक
- **🛠️ प्रत्यक्ष सराव**: [तुमचा पहिला प्रकल्प](docs/chapter-01-foundation/first-project.md) - टप्प्याटप्प्याने मार्गदर्शन
- **📋 जलद संदर्भ**: [कमांड्सची संक्षिप्त मार्गदर्शिका](resources/cheat-sheet.md)

#### व्यावहारिक सराव
```bash
# Quick installation check
azd version

# From a checkout of this repository, with Docker running
cd examples/container-app/simple-flask-api
azd up
```

**💡 अध्यायाचा निष्कर्ष**: AZD वापरून Azure वर एक साधा वेब अनुप्रयोग यशस्वीपणे तैनात करा

**✅ यशाची पडताळणी:**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd up                  # From the local Flask sample directory
azd show                # Displays deployment information
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
azd down                # Review before confirming cleanup
```

**📊 वेळेची गुंतवणूक:** 30-45 मिनिटे  
**📈 यानंतरची कौशल्य पातळी:** मूलभूत अनुप्रयोग स्वतंत्रपणे तैनात करता येतील

---

### 🤖 अध्याय 2: AI-केंद्रित विकास (AI विकासकांसाठी शिफारस केलेले)
**पूर्वअटी**: अध्याय 1 पूर्ण केलेला  
**कालावधी**: 1-2 तास  
**काठिण्य**: ⭐⭐

#### तुम्ही काय शिकाल
- AZD सह Microsoft Foundry समाकलन
- AI-चालित अनुप्रयोग तैनात करणे
- AI सेवा कॉन्फिगरेशन समजून घेणे

#### अभ्यासासाठीची साधने
- **🎯 इथून सुरुवात करा**: [Microsoft Foundry समाकलन](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 AI एजंट्स**: [AI एजंट्स मार्गदर्शक](docs/chapter-02-ai-development/agents.md) - AZD सह बुद्धिमान एजंट्स तैनात करा
- **📖 पॅटर्न्स**: [AI मॉडेल तैनाती](docs/chapter-02-ai-development/ai-model-deployment.md) - AI मॉडेल्स तैनात करा आणि व्यवस्थापित करा
- **🛠️ कार्यशाळा**: [AI कार्यशाळा प्रयोगशाळा](docs/chapter-02-ai-development/ai-workshop-lab.md) - तुमचे AI उपाय AZD-सज्ज करा
- **🎥 संवादात्मक मार्गदर्शक**: [कार्यशाळेची सामग्री](workshop/README.md) - MkDocs द्वारे ब्राउझर-आधारित शिक्षण * DevContainer वातावरण
- **📋 टेम्पलेट्स**: [Microsoft Foundry टेम्पलेट्स](#featured-microsoft-foundry-templates)
- **📝 उदाहरणे**: [AZD तैनातीची उदाहरणे](examples/README.md)

#### व्यावहारिक सराव
```bash
# Deploy your first AI application
azd init --template azure-search-openai-demo .
azd up

# Try additional AI templates
azd init --template openai-chat-app-quickstart .
azd init --template agent-openai-python-prompty .
```

**💡 अध्यायाचा निष्कर्ष**: RAG क्षमता असलेले AI-चालित चॅट अनुप्रयोग तैनात करा आणि कॉन्फिगर करा

**✅ यशाची पडताळणी:**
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

**📊 वेळेची गुंतवणूक:** 1-2 तास  
**📈 यानंतरची कौशल्य पातळी:** AI शिक्षण अनुप्रयोग तैनात करता येतील आणि प्रॉडक्शनसाठी सज्ज होण्यासाठीच्या अतिरिक्त गरजा ओळखता येतील
**💰 खर्चाची जाणीव:** समजून घ्या $80-150/महिन्याचा विकास खर्च, $300-3500/महिन्याचा प्रॉडक्शन खर्च

#### 💰 AI तैनातींसाठी खर्चविषयक विचार

**विकास वातावरण (अंदाजे $80-150/महिना):**
- Microsoft Foundry मॉडेल्स (वापरानुसार पैसे द्या): $0-50/महिना (टोकन वापरावर आधारित)
- AI Search (मूलभूत स्तर): $75/महिना
- Container Apps (वापरानुसार): $0-20/महिना
- स्टोरेज (मानक): $1-5/महिना

**प्रॉडक्शन वातावरण (अंदाजे $300-3,500+/महिना):**
- Microsoft Foundry मॉडेल्स (सातत्यपूर्ण कामगिरीसाठी PTU): $3,000+/महिना किंवा जास्त वापरासाठी वापरानुसार पैसे द्या
- AI Search (मानक स्तर): $250/महिना
- Container Apps (समर्पित): $50-100/महिना
- Application Insights: $5-50/महिना
- स्टोरेज (प्रीमियम): $10-50/महिना

**💡 खर्च ऑप्टिमाइझ करण्याच्या टिपा:**
- मॉडेल इन्फरन्सची किंमत आणि खात्यानुसार मिळणारी क्रेडिट्स तपासा; Azure OpenAI मध्ये सर्वांसाठी लागू होणारी दरमहा 50,000 टोकन्सची मोफत मर्यादा समाविष्ट नाही
- संसाधने `azd down` निवडलेले वातावरण तपासल्यानंतर, गरज उरली नसल्यास ती हटवण्यासाठी चालवा
- वापरावर आधारित बिलिंगने सुरुवात करा; फक्त प्रॉडक्शनसाठी PTU वर अपग्रेड करा
- योजित पायाभूत सुविधांची तपासणी करण्यासाठी `azd provision --preview` वापरा, त्यानंतर Azure Pricing Calculator वापरून परिणामी संसाधनांची किंमत मोजा
- ऑटो-स्केलिंग सुरू करा: प्रत्यक्ष वापरासाठीच पैसे द्या

**खर्चाचे निरीक्षण:**
```bash
# Inspect planned resources (this does not calculate prices)
azd provision --preview

# Monitor actual costs in Azure Portal
az consumption budget list --resource-group <your-rg>
```

---

### ⚙️ अध्याय 3: कॉन्फिगरेशन आणि प्रमाणीकरण
**पूर्वअटी**: अध्याय 1 पूर्ण केलेला  
**कालावधी**: 45-60 मिनिटे  
**गुंतागुंत**: ⭐⭐

#### तुम्ही काय शिकाल
- पर्यावरणाचे कॉन्फिगरेशन आणि व्यवस्थापन
- प्रमाणीकरण आणि सुरक्षा यांसाठी सर्वोत्तम पद्धती
- संसाधनांची नामकरणपद्धती आणि संघटन

#### अभ्यासासाठीची साधने
- **📖 कॉन्फिगरेशन**: [कॉन्फिगरेशन मार्गदर्शक](docs/chapter-03-configuration/configuration.md) - पर्यावरणाची मांडणी
- **🔐 सुरक्षा**: [प्रमाणीकरणाच्या पद्धती आणि व्यवस्थापित ओळख](docs/chapter-03-configuration/authsecurity.md) - प्रमाणीकरणाच्या पद्धती
- **📝 उदाहरणे**: [डेटाबेस अॅपचे उदाहरण](examples/database-app/README.md) - AZD डेटाबेसची उदाहरणे

#### प्रात्यक्षिक सराव
- अनेक पर्यावरणांचे कॉन्फिगरेशन करा (dev, staging, prod)
- व्यवस्थापित ओळख प्रमाणीकरणाची मांडणी करा
- पर्यावरणानुसार कॉन्फिगरेशन लागू करा

**💡 प्रकरणाचा निष्कर्ष**: योग्य प्रमाणीकरण आणि सुरक्षेसह अनेक पर्यावरणांचे व्यवस्थापन करा

---

### 🏗️ प्रकरण ४: कोड म्हणून पायाभूत सुविधा आणि उपयोजन
**पूर्वतयारी**: प्रकरणे १–३ पूर्ण  
**कालावधी**: १–१.५ तास  
**गुंतागुंत**: ⭐⭐⭐

#### तुम्ही काय शिकाल
- प्रगत उपयोजन पद्धती
- Bicep सह कोड म्हणून पायाभूत सुविधा
- संसाधन तरतूद धोरणे

#### अभ्यासासाठीची साधने
- **📖 उपयोजन**: [उपयोजन मार्गदर्शक](docs/chapter-04-infrastructure/deployment-guide.md) - संपूर्ण कार्यप्रवाह
- **🏗तरतूद**: [संसाधनांची तरतूद](docs/chapter-04-infrastructure/provisioning.md) - Azure संसाधन व्यवस्थापन
- **📝 उदाहरणे**: [Container App चे उदाहरण](../../examples/container-app) - कंटेनराइज्ड उपयोजने

#### प्रात्यक्षिक सराव
- सानुकूल Bicep टेम्पलेट तयार करा
- बहु-सेवा अॅप्लिकेशन्स उपयोजित करा
- ब्लू-ग्रीन उपयोजन धोरणे लागू करा

**💡 प्रकरणाचा निष्कर्ष**: सानुकूल पायाभूत सुविधा टेम्पलेट वापरून जटिल बहु-सेवा अॅप्लिकेशन्स उपयोजित करा

---

### 🎯 प्रकरण ५: बहु-एजंट AI उपाय (प्रगत)
**पूर्वतयारी**: प्रकरणे १–२ पूर्ण  
**कालावधी**: २–३ तास  
**गुंतागुंत**: ⭐⭐⭐⭐

#### तुम्ही काय शिकाल
- बहु-एजंट आर्किटेक्चरच्या पद्धती
- एजंटचे संयोजन आणि समन्वय
- उत्पादनासाठी सज्ज AI उपयोजने

#### अभ्यासासाठीची साधने
- **🤖 वैशिष्ट्यीकृत डिझाइन**: [रिटेल बहु-एजंट उपाय](examples/retail-scenario.md) - आर्किटेक्चरचा आराखडा; संपूर्ण अॅप्लिकेशन नाही
- **🛠ARM टेम्पलेट्स**: [ARM टेम्पलेट पॅकेज](../../examples/retail-multiagent-arm-template) - पायाभूत सुविधांचा सांगाडा; पूर्वतयारी आणि अनुपस्थित अॅप्लिकेशन घटक तपासा
- **📖 आर्किटेक्चर**: [बहु-एजंट समन्वयाच्या पद्धती](docs/chapter-06-pre-deployment/coordination-patterns.md) - पद्धती

#### प्रात्यक्षिक सराव
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 प्रकरणाचा निष्कर्ष**: बहु-एजंट डिझाइन समजून घ्या आणि पायाभूत सुविधांच्या सांगाड्यापलीकडे आवश्यक असलेले अंमलबजावणी, प्रमाणीकरण आणि कार्यान्वयनाचे काम ओळखा

---

### 🔍 प्रकरण ६: उपयोजनापूर्वीचे प्रमाणीकरण आणि नियोजन
**पूर्वतयारी**: प्रकरण ४ पूर्ण  
**कालावधी**: १ तास  
**गुंतागुंत**: ⭐⭐

#### तुम्ही काय शिकाल
- क्षमता नियोजन आणि संसाधन प्रमाणीकरण
- SKU निवड धोरणे
- उड्डाणपूर्व तपासण्या आणि स्वयंचलन

#### अभ्यासासाठीची साधने
- **📊 नियोजन**: [क्षमता नियोजन](docs/chapter-06-pre-deployment/capacity-planning.md) - संसाधन प्रमाणीकरण
- **💰 निवड**: [SKU निवड](docs/chapter-06-pre-deployment/sku-selection.md) - किफायतशीर पर्याय
- **✅ प्रमाणीकरण**: [उड्डाणपूर्व तपासण्या](docs/chapter-06-pre-deployment/preflight-checks.md) - स्वयंचलित स्क्रिप्ट

#### प्रात्यक्षिक सराव
- क्षमता प्रमाणीकरण स्क्रिप्ट चालवा
- खर्चासाठी SKU निवडी अनुकूलित करा
- उपयोजनापूर्वीच्या स्वयंचलित तपासण्या लागू करा

**💡 प्रकरणाचा निष्कर्ष**: अंमलबजावणीपूर्वी उपयोजनांचे प्रमाणीकरण करा आणि त्यांना अनुकूलित करा

---

### 🚨 प्रकरण ७: समस्यानिवारण आणि डीबगिंग
**पूर्वतयारी**: कोणतेही उपयोजन प्रकरण पूर्ण  
**कालावधी**: १–१.५ तास  
**गुंतागुंत**: ⭐⭐

#### तुम्ही काय शिकाल
- पद्धतशीर डीबगिंग दृष्टिकोन
- सामान्य समस्या आणि उपाय
- AI-विशिष्ट समस्यानिवारण

#### अभ्यासासाठीची साधने
- **🔧 सामान्य समस्या**: [सामान्य समस्या](docs/chapter-07-troubleshooting/common-issues.md) - वारंवार विचारले जाणारे प्रश्न आणि उपाय
- **🕵डीबगिंग**: [डीबगिंग मार्गदर्शक](docs/chapter-07-troubleshooting/debugging.md) - टप्प्याटप्प्याच्या पद्धती
- **🤖 AI समस्या**: [AI-विशिष्ट समस्यानिवारण](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - AI सेवा समस्या

#### प्रात्यक्षिक सराव
- उपयोजनातील अपयशाचे निदान करा
- प्रमाणीकरणाच्या समस्या सोडवा
- AI सेवा कनेक्टिव्हिटी डीबग करा

**💡 प्रकरणाचा निष्कर्ष**: उपयोजनातील सामान्य समस्यांचे स्वतंत्रपणे निदान करा आणि निराकरण करा

---

### 🏢 प्रकरण ८: उत्पादन आणि एंटरप्राइझ पद्धती
**पूर्वतयारी**: प्रकरणे १–४ पूर्ण  
**कालावधी**: २–३ तास  
**गुंतागुंत**: ⭐⭐⭐⭐

#### तुम्ही काय शिकाल
- उत्पादन उपयोजन धोरणे
- एंटरप्राइझ सुरक्षा पद्धती
- निगराणी आणि खर्चाचे अनुकूलन

#### अभ्यासासाठीची साधने
- **🏭 उत्पादन**: [उत्पादनासाठी AI च्या सर्वोत्तम पद्धती](docs/chapter-08-production/production-ai-practices.md) - एंटरप्राइझ पद्धती
- **📝 उदाहरणे**: [मायक्रोसर्व्हिसेसचे उदाहरण](../../examples/microservices) - जटिल आर्किटेक्चर्स
- **📊 निगराणी**: [Application Insights एकत्रीकरण](docs/chapter-06-pre-deployment/application-insights.md) - निगराणी

#### प्रात्यक्षिक सराव
- एंटरप्राइझ सुरक्षा पद्धती लागू करा
- व्यापक निगराणीची मांडणी करा
- योग्य गव्हर्नन्ससह उत्पादन वातावरणात उपयोजित करा

**💡 प्रकरणाचा निष्कर्ष**: संपूर्ण उत्पादन क्षमता असलेले एंटरप्राइझ-सज्ज अॅप्लिकेशन्स उपयोजित करा

---

## 🎓 कार्यशाळेचा आढावा: प्रत्यक्ष शिकण्याचा अनुभव

> **⚠कार्यशाळेची स्थिती: विकास सुरू आहे**  
> कार्यशाळेची सामग्री सध्या तयार आणि परिष्कृत केली जात आहे. मुख्य मॉड्यूल्स कार्यरत आहेत, परंतु काही प्रगत विभाग अपूर्ण आहेत. सर्व सामग्री पूर्ण करण्यासाठी आम्ही सक्रियपणे काम करत आहोत. [प्रगतीचा मागोवा घ्या →](workshop/README.md)

### परस्परसंवादी कार्यशाळा साहित्य
**ब्राउझर-आधारित साधने आणि मार्गदर्शित सरावासह सर्वसमावेशक प्रत्यक्ष शिक्षण**

आमचे कार्यशाळा साहित्य वरील प्रकरणाधारित अभ्यासक्रमाला पूरक असा संरचित, परस्परसंवादी शिक्षण अनुभव देते. ही कार्यशाळा स्वगतीने शिकण्यासाठी तसेच प्रशिक्षकाच्या मार्गदर्शनाखालील सत्रांसाठी तयार केली आहे.

#### कार्यशाळेची वैशिष्ट्ये
- **ब्राउझर-आधारित इंटरफेस**: शोध, कॉपी आणि थीम वैशिष्ट्यांसह MkDocs-आधारित संपूर्ण कार्यशाळा
- **GitHub Codespaces एकत्रीकरण**: एका क्लिकमध्ये विकास वातावरणाची मांडणी
- **संरचित शिक्षण मार्ग**: ८ मॉड्यूल्सचे मार्गदर्शित सराव (एकूण ३–४ तास)
- **टप्प्याटप्प्याची कार्यपद्धती**: परिचय → निवड → प्रमाणीकरण → रचना समजून घेणे → कॉन्फिगरेशन → सानुकूलन → हटवणे → समारोप
- **परस्परसंवादी DevContainer वातावरण**: पूर्वकॉन्फिगर केलेली साधने आणि अवलंबित्वे

#### कार्यशाळेच्या मॉड्यूल्सची रचना
कार्यशाळेत **८ मॉड्यूल्सची टप्प्याटप्प्याची कार्यपद्धती** वापरून तुम्हाला शोधापासून उपयोजनातील प्रभुत्वापर्यंत नेले जाते:

| मॉड्यूल | विषय | तुम्ही काय कराल | कालावधी |
|--------|-------|----------------|----------|
| **०. परिचय** | कार्यशाळेचा आढावा | शिकण्याची उद्दिष्टे, पूर्वतयारी आणि कार्यशाळेची रचना समजून घ्या | १५ मिनिटे |
| **१. निवड** | टेम्पलेट शोध | AZD टेम्पलेट्सचा शोध घ्या आणि तुमच्या परिस्थितीसाठी योग्य AI टेम्पलेट निवडा | २० मिनिटे |
| **२. प्रमाणीकरण** | उपयोजित करा आणि पडताळा | टेम्पलेट खालीलसह उपयोजित करा `azd up` आणि पायाभूत सुविधा योग्यरीत्या कार्य करतात याची पडताळणी करा | ३० मिनिटे |
| **३. रचना समजून घेणे** | रचना समजून घ्या | टेम्पलेट आर्किटेक्चर, Bicep फाइल्स आणि कोडची मांडणी जाणून घेण्यासाठी GitHub Copilot वापरा | ३० मिनिटे |
| **४. कॉन्फिगरेशन** | azure.yaml ची सखोल माहिती | प्रभुत्व मिळवा `azure.yaml` कॉन्फिगरेशन, लाइफसायकल हुक्स आणि पर्यावरण चल | ३० मिनिटे |
| **५. सानुकूलन** | तुमच्या गरजेनुसार बनवा | AI Search, ट्रेसिंग, मूल्यमापन सक्षम करा आणि तुमच्या परिस्थितीनुसार सानुकूलित करा | ४५ मिनिटे |
| **६. हटवणे** | स्वच्छता करा | यांचा वापर करून संसाधने सुरक्षितपणे तरतुदीमुक्त करा `azd down --purge` | १५ मिनिटे |
| **७. समारोप** | पुढील पावले | पूर्ण केलेल्या गोष्टी आणि मुख्य संकल्पनांचा आढावा घ्या आणि तुमचा शिक्षणप्रवास पुढे सुरू ठेवा | १५ मिनिटे |

**कार्यशाळेचा प्रवाह:**
```
Introduction → Selection → Validation → Deconstruction → Configuration → Customization → Teardown → Wrap-up
     ↓            ↓           ↓              ↓               ↓              ↓            ↓           ↓
  Overview    Find the     Deploy &      Explore        Master         Customize     Clean up    Review &
             right        verify        code &        azure.yaml      for your      resources   next steps
             template                   structure                     scenario
```

#### कार्यशाळेसह सुरुवात करा
```bash
# Option 1: GitHub Codespaces (Recommended)
# Click "Code" → "Create codespace on main" in the repository

# Option 2: Local Development
git clone https://github.com/microsoft/azd-for-beginners.git
cd azd-for-beginners/workshop
# Follow the setup instructions in workshop/README.md
```

#### कार्यशाळेतील शिकण्याचे उद्दिष्ट
कार्यशाळा पूर्ण केल्यावर सहभागी पुढील गोष्टी करू शकतील:
- **उत्पादनासाठी सज्ज AI अॅप्लिकेशन्स उपयोजित करा**: Microsoft Foundry सेवांसह AZD वापरा
- **बहु-एजंट आर्किटेक्चरमध्ये प्रभुत्व मिळवा**: समन्वित AI एजंट उपाय लागू करा
- **सुरक्षेच्या सर्वोत्तम पद्धती लागू करा**: प्रमाणीकरण आणि प्रवेश नियंत्रण कॉन्फिगर करा
- **विस्तारक्षमतेसाठी अनुकूलित करा**: किफायतशीर, उत्कृष्ट कार्यक्षमतेची उपयोजने डिझाइन करा
- **उपयोजनांचे समस्यानिवारण करा**: सामान्य समस्या स्वतंत्रपणे सोडवा

#### कार्यशाळेची साधने
- **🎥 परस्परसंवादी मार्गदर्शक**: [कार्यशाळेचे साहित्य](workshop/README.md) - ब्राउझर-आधारित शिक्षण वातावरण
- **📋 मॉड्यूलनुसार सूचना**:
  - [०. परिचय](workshop/docs/instructions/0-Introduction.md) - कार्यशाळेचा आढावा आणि उद्दिष्टे
  - [१. निवड](workshop/docs/instructions/1-Select-AI-Template.md) - AI टेम्पलेट्स शोधा आणि निवडा
  - [२. प्रमाणीकरण](workshop/docs/instructions/2-Validate-AI-Template.md) - टेम्पलेट्स उपयोजित करा आणि पडताळा
  - [३. रचना समजून घेणे](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - टेम्पलेट आर्किटेक्चरचा शोध घ्या
  - [४. कॉन्फिगरेशन](workshop/docs/instructions/4-Configure-AI-Template.md) - azure.yaml मध्ये प्रभुत्व मिळवा
  - [५. सानुकूलन](workshop/docs/instructions/5-Customize-AI-Template.md) - तुमच्या परिस्थितीनुसार सानुकूलित करा
  - [६. हटवणे](workshop/docs/instructions/6-Teardown-Infrastructure.md) - संसाधने स्वच्छ करा
  - [७. समारोप](workshop/docs/instructions/7-Wrap-up.md) - आढावा आणि पुढील पावले
- **🛠AI कार्यशाळा प्रयोगशाळा**: [AI कार्यशाळा प्रयोगशाळा](docs/chapter-02-ai-development/ai-workshop-lab.md) - AI-केंद्रित सराव
- **💡 त्वरित सुरुवात**: [कार्यशाळा मांडणी मार्गदर्शक](workshop/README.md#browser-based-guide) - पर्यावरणाचे कॉन्फिगरेशन

**यासाठी उत्तम**: कॉर्पोरेट प्रशिक्षण, विद्यापीठ अभ्यासक्रम, स्वगतीने शिक्षण आणि विकासक बूटकॅम्प.

---

## 📖 सखोल माहिती: AZD क्षमता

मूलभूत गोष्टींपलीकडे, उत्पादन उपयोजनांसाठी AZD शक्तिशाली वैशिष्ट्ये पुरवते:

- **टेम्पलेट-आधारित उपयोजने** - सामान्य अॅप्लिकेशन पद्धतींसाठी पूर्वनिर्मित टेम्पलेट्स वापरा
- **कोड म्हणून पायाभूत सुविधा** - Bicep किंवा Terraform वापरून Azure संसाधने व्यवस्थापित करा  
- **एकात्मिक कार्यप्रवाह** - अॅप्लिकेशन्सची तरतूद, उपयोजन आणि निगराणी सहजपणे करा
- **विकासकांसाठी अनुकूल** - विकासकांची उत्पादकता आणि अनुभव सुधारण्यासाठी अनुकूलित

### **AZD + Microsoft Foundry: AI उपयोजनांसाठी योग्य**

**AI उपायांसाठी AZD का?** AI विकासकांसमोरील प्रमुख आव्हानांना AZD उत्तर देते:

- **AI-सज्ज टेम्पलेट्स** - Microsoft Foundry Models, Azure AI Services आणि ML वर्कलोड्ससाठी पूर्वकॉन्फिगर केलेली टेम्पलेट्स
- **सुरक्षित AI उपयोजने** - AI सेवा, API की आणि मॉडेल एंडपॉइंट्ससाठी अंगभूत सुरक्षा पद्धती  
- **उत्पादनासाठी AI पद्धती** - विस्तारक्षम, किफायतशीर AI अॅप्लिकेशन उपयोजनांसाठी सर्वोत्तम पद्धती
- **सुरुवातीपासून शेवटपर्यंतचे AI कार्यप्रवाह** - योग्य निगराणीसह मॉडेल विकासापासून उत्पादन उपयोजनापर्यंत
- **खर्चाचे अनुकूलन** - AI वर्कलोड्ससाठी संसाधनांचे सुज्ञ वाटप आणि विस्तार धोरणे
- **Microsoft Foundry एकत्रीकरण** - Microsoft Foundry मॉडेल कॅटलॉग आणि एंडपॉइंट्सशी सहज जोडणी

---

## 🎯 टेम्पलेट्स आणि उदाहरणांचे संग्रहालय

### वैशिष्ट्यीकृत: Microsoft Foundry टेम्पलेट्स
**AI अॅप्लिकेशन्स उपयोजित करत असाल, तर इथून सुरुवात करा!**

> **टीप:** ही टेम्पलेट्स विविध AI पद्धती दाखवतात. काही बाह्य Azure Samples आहेत, तर काही स्थानिक अंमलबजावणी आहेत.

| टेम्पलेट | प्रकरण | गुंतागुंत | सेवा | प्रकार |
|----------|---------|------------|----------|------|
| [**AI चॅटसह सुरुवात करा**](https://github.com/Azure-Samples/get-started-with-ai-chat) | प्रकरण २ | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | बाह्य |
| [**AI एजंट्ससह सुरुवात करा**](https://github.com/Azure-Samples/get-started-with-ai-agents) | प्रकरण २ | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| बाह्य |
| [**Azure Search + OpenAI डेमो**](https://github.com/Azure-Samples/azure-search-openai-demo) | प्रकरण २ | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (डीफॉल्ट) + Storage | बाह्य |
| [**OpenAI चॅट अॅपची जलद सुरुवात**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | प्रकरण २ | ⭐ | AzureOpenAI + Container Apps + Application Insights | बाह्य |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | प्रकरण ५ | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | बाह्य |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | प्रकरण ८ | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | बाह्य |
| [**रिटेल बहु-एजंट उपाय**](examples/retail-scenario.md) | प्रकरण ५ | ⭐⭐⭐⭐ | प्रस्तावित आर्किटेक्चर आणि पायाभूत सुविधांचा सांगाडा; अॅप्लिकेशनची अंमलबजावणी आवश्यक | **स्थानिक आराखडा** |

### वैशिष्ट्यीकृत: संपूर्ण शिक्षण परिस्थिती
**प्रकरणांशी जोडलेली शिक्षण टेम्पलेट्स; प्रत्येक अपस्ट्रीम प्रकल्पाची स्थिती तपासा**

तपासणीच्या वेळी `todo-nodejs-mongo`, `todo-csharp-sql`, `todo-csharp-sql-swa-func`,
`todo-python-mongo-swa-func`आणि `contoso-chat` रिपॉझिटरीज **संग्रहित झाली होती**
१० डिसेंबर २०२६ रोजी तपासणी केली असता. खालील दुवे ऐतिहासिक संदर्भ आहेत,
देखभाल केलेल्या उपयोजन शिफारसी
[स्थानिक अॅप्लिकेशन्स](examples/README.md) किंवा ज्यांच्या पूर्वतयारीचा
तुम्ही आढावा घेतला आहे. येथे कोणत्याही बाह्य टेम्पलेटला उत्पादनासाठी सज्ज म्हणून प्रमाणित केलेले नाही.

| टेम्पलेट | शिकण्याचे प्रकरण | गुंतागुंत | मुख्य शिकवण |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | प्रकरण २ | ⭐ | मूलभूत AI उपयोजन पद्धती |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | प्रकरण २ | ⭐⭐ | Azure AI Search सह RAG अंमलबजावणी |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | प्रकरण २ | ⭐⭐ | एजंट-आधारित चॅट आणि नमुन्यानुसार विशिष्ट मूल्यांकन चाचण्या |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | प्रकरण ५ | ⭐⭐⭐ | एजंट फ्रेमवर्क आणि फंक्शन कॉलिंग |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | प्रकरण ८ | ⭐⭐⭐ | एंटरप्राइझ AI ऑर्केस्ट्रेशन |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | प्रकरण ५ | ⭐⭐⭐⭐ | ग्राहक आणि इन्व्हेंटरी एजंटसह बहु-एजंट आर्किटेक्चर |

### उदाहरणांचा प्रकार समजून घेणे

> **📌 स्थानिक विरुद्ध बाह्य उदाहरणे:**  
> **स्थानिक उदाहरणे** (या रेपोमध्ये) = अंमलबजावणीची स्थिती आणि पूर्वअटी तपासण्यासाठी उदाहरणाची README पहा
> **बाह्य उदाहरणे** (Azure Samples) = लिंक केलेल्या रिपॉझिटरी क्लोन करा

#### स्थानिक उदाहरणे (वापरासाठी तयार)
- [**रिटेल मल्टी-एजंट सोल्यूशन**](examples/retail-scenario.md) - ARM पायाभूत सुविधा आराखड्यासह आर्किटेक्चर ब्लूप्रिंट
  - प्रस्तावित ग्राहक आणि इन्व्हेंटरी एजंट भूमिका
  - मॉनिटरिंग, मूल्यांकन आणि अनुप्रयोग कोडची अंमलबजावणी व पडताळणी करणे आवश्यक आहे
  - केवळ संसाधनांची तरतूद केल्याने कार्यरत रिटेल अनुप्रयोग तयार होत नाही

#### स्थानिक उदाहरणे - कंटेनर अनुप्रयोग (प्रकरणे २-५)
**या रिपॉझिटरीतील सर्वसमावेशक कंटेनर उपयोजन उदाहरणे:**
- [**कंटेनर अॅप उदाहरणे**](examples/container-app/README.md) - कंटेनराइज्ड उपयोजनांसाठी संपूर्ण मार्गदर्शक
  - [साधे Flask API](../../examples/container-app/simple-flask-api) - स्केल-टू-झिरोसह मूलभूत REST API
  - [मायक्रोसर्व्हिसेस आर्किटेक्चर](../../examples/container-app/microservices) - दोन-सेवा शिकण्याचा नमुना; उत्पादनासाठी अधिक मजबुतीकरण आवश्यक
  - क्विक स्टार्ट, उत्पादन आणि प्रगत उपयोजन पद्धती
  - मॉनिटरिंग, सुरक्षा आणि खर्च अनुकूलनाविषयी मार्गदर्शन

#### बाह्य उदाहरणे - साधे अनुप्रयोग (प्रकरणे १-२)
**ऐतिहासिक संदर्भ आणि सक्रिय कंटेनर उदाहरण (वापरण्यापूर्वी स्थिती तपासा):**
- [साधे वेब अॅप - Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - मूलभूत उपयोजन पद्धती
- [स्थिर वेबसाइट - React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - स्थिर सामग्रीचे उपयोजन
- [कंटेनर अॅप - Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - REST API उपयोजन

#### बाह्य उदाहरणे - डेटाबेस एकत्रीकरण (प्रकरणे ३-४)  
- [डेटाबेस अॅप - C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - डेटाबेस कनेक्टिव्हिटी पद्धती
- [Functions + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - सर्व्हरलेस डेटा वर्कफ्लो

#### बाह्य उदाहरणे - प्रगत पद्धती (प्रकरणे ४-८)
- [Java मायक्रोसर्व्हिसेस](https://github.com/Azure-Samples/java-microservices-aca-lab) - बहु-सेवा आर्किटेक्चर
- [Container Apps Jobs](https://github.com/Azure-Samples/container-apps-jobs) - पार्श्वभूमी प्रक्रिया  
- [एंटरप्राइझ ML पाइपलाइन](https://github.com/Azure/mlops-v2) - MLOps संदर्भ पद्धती; थेट वापरता येणारा AZD टेम्पलेट नाही

### बाह्य टेम्पलेट संग्रह
- [**अधिकृत AZD टेम्पलेट गॅलरी**](https://azure.github.io/awesome-azd/) - अधिकृत आणि समुदाय टेम्पलेट्सचा निवडक संग्रह
- [**Azure Developer CLI टेम्पलेट्स**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) - Microsoft Learn टेम्पलेट दस्तऐवजीकरण
- [**उदाहरणांची निर्देशिका**](examples/README.md) - सविस्तर स्पष्टीकरणांसह स्थानिक शिकण्याची उदाहरणे

---

## 📚 शिकण्याची साधने आणि संदर्भ

### त्वरित संदर्भ
- [**कमांड चीट शीट**](resources/cheat-sheet.md) - प्रकरणानुसार मांडलेल्या आवश्यक azd कमांड्स
- [**शब्दकोश**](resources/glossary.md) - Azure आणि azd संज्ञा  
- [**वारंवार विचारले जाणारे प्रश्न**](resources/faq.md) - शिकण्याच्या प्रकरणानुसार मांडलेले सामान्य प्रश्न
- [**अभ्यास मार्गदर्शक**](resources/study-guide.md) - सर्वसमावेशक सराव उपक्रम

### प्रत्यक्ष कार्यशाळा
- [**AI कार्यशाळा प्रयोगशाळा**](docs/chapter-02-ai-development/ai-workshop-lab.md) - तुमची AI सोल्यूशन्स AZD द्वारे उपयोजित करण्यायोग्य बनवा (२-३ तास)
- [**परस्परसंवादी कार्यशाळा**](workshop/README.md) - MkDocs आणि GitHub Codespaces सह ८ मॉड्यूलचे मार्गदर्शित उपक्रम
  - क्रम: परिचय → निवड → प्रमाणीकरण → विश्लेषण → कॉन्फिगरेशन → सानुकूलन → काढून टाकणे → समारोप

### बाह्य शिकण्याची साधने
- [Azure Developer CLI दस्तऐवजीकरण](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure Pricing Calculator](https://azure.microsoft.com/pricing/calculator/)
- [Azure स्थिती](https://status.azure.com/)

### तुमच्या एडिटरसाठी AI एजंट कौशल्ये
- [**skills.sh वरील Microsoft Azure कौशल्ये**](https://skills.sh/microsoft/github-copilot-for-azure) - Azure AI, Foundry, उपयोजन, निदान, खर्च अनुकूलन आणि इतरांसाठी ३७ मुक्त एजंट कौशल्ये. GitHub Copilot, Cursor, Claude Code किंवा कोणत्याही समर्थित एजंटमध्ये ती स्थापित करा:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 झटपट समस्यानिवारण मार्गदर्शक

**नवशिक्यांना भेडसावणाऱ्या सामान्य समस्या आणि तात्काळ उपाय:**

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
<summary><strong>❌ "No subscription found" किंवा "Subscription not set"</strong></summary>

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
<summary><strong>❌ "InsufficientQuota" किंवा "Quota exceeded"</strong></summary>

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
<summary><strong>❌ "azd up" प्रक्रिया अर्ध्यावर अयशस्वी होते</strong></summary>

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
<summary><strong>❌ "Authentication failed" किंवा "Token expired"</strong></summary>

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
<summary><strong>❌ "Resource already exists" किंवा नामकरणातील संघर्ष</strong></summary>

```bash
# Inspect the conflicting resource before changing or deleting anything.
# For an isolated new deployment, create a separate environment:
azd env new dev-v2
azd up
```
</details>

<details>
<summary><strong>❌ टेम्पलेट उपयोजनाला खूप वेळ लागत आहे</strong></summary>

**प्रतीक्षा करण्याचा सामान्य कालावधी:**
- साधे वेब अॅप: ५-१० मिनिटे
- डेटाबेससह अॅप: १०-१५ मिनिटे
- AI अनुप्रयोग: १५-२५ मिनिटे (OpenAI ची तरतूद करण्याची प्रक्रिया मंद आहे)

```bash
# Check progress
azd show

# If stuck >30 minutes, check Azure Portal:
azd monitor --overview
# Look for failed deployments
```
</details>

<details>
<summary><strong>❌ "Permission denied" किंवा "Forbidden"</strong></summary>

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
<summary><strong>❌ उपयोजित अनुप्रयोगाची URL सापडत नाही</strong></summary>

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

### 📚 संपूर्ण समस्यानिवारण संसाधने

- **सामान्य समस्यांचे मार्गदर्शन:** [तपशीलवार उपाय](docs/chapter-07-troubleshooting/common-issues.md)
- **AI-विशिष्ट समस्या:** [AI समस्यानिवारण](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **डीबगिंग मार्गदर्शक:** [टप्प्याटप्प्याने डीबगिंग](docs/chapter-07-troubleshooting/debugging.md)
- **मदत मिळवा:** [Azure Discord](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 अभ्यासक्रम पूर्णता आणि प्रमाणपत्र

### प्रगतीचा मागोवा
प्रत्येक प्रकरणातील तुमच्या शिकण्याच्या प्रगतीचा मागोवा घ्या:

- [ ] **प्रकरण १**: पाया आणि क्विक स्टार्ट ✅
- [ ] **प्रकरण २**: AI-प्रथम विकास ✅  
- [ ] **प्रकरण ३**: कॉन्फिगरेशन आणि प्रमाणीकरण ✅
- [ ] **प्रकरण ४**: कोड म्हणून पायाभूत सुविधा आणि उपयोजन ✅
- [ ] **प्रकरण ५**: बहु-एजंट AI सोल्यूशन्स ✅
- [ ] **प्रकरण ६**: उपयोजनपूर्व प्रमाणीकरण आणि नियोजन ✅
- [ ] **प्रकरण ७**: समस्यानिवारण आणि डीबगिंग ✅
- [ ] **प्रकरण ८**: उत्पादन आणि एंटरप्राइझ पद्धती ✅

### शिकण्याची पडताळणी
प्रत्येक प्रकरण पूर्ण केल्यानंतर, खालीलप्रमाणे तुमचे ज्ञान पडताळा:
1. **प्रात्यक्षिक सराव**: प्रकरणातील प्रत्यक्ष उपयोजन पूर्ण करा
2. **ज्ञानाची तपासणी**: तुमच्या प्रकरणाचा वारंवार विचारले जाणारे प्रश्न विभाग पाहा
3. **समुदाय चर्चा**: Azure Discord मध्ये तुमचा अनुभव शेअर करा
4. **पुढील प्रकरण**: पुढील गुंतागुंतीच्या पातळीवर जा

### अभ्यासक्रम पूर्ण करण्याचे फायदे
सर्व प्रकरणे पूर्ण केल्यावर, तुमच्याकडे पुढील गोष्टी असतील:
- **उत्पादनाचा अनुभव**: Azure वर प्रत्यक्ष AI अनुप्रयोग उपयोजित केलेले असतील
- **व्यावसायिक कौशल्ये**: एंटरप्राइझसाठी सज्ज उपयोजन क्षमता  
- **समुदायातील ओळख**: Azure विकासक समुदायाचे सक्रिय सदस्यत्व
- **करिअरमधील प्रगती**: मागणी असलेले AZD आणि AI उपयोजन कौशल्य

---

## 🤝 समुदाय आणि समर्थन

### मदत आणि समर्थन मिळवा
- **तांत्रिक समस्या**: [दोष नोंदवा आणि वैशिष्ट्यांची विनंती करा](https://github.com/microsoft/azd-for-beginners/issues)
- **शिकण्यासंबंधी प्रश्न**: [Microsoft Azure Discord समुदाय](https://discord.gg/microsoft-azure) आणि [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **AI-विशिष्ट मदत**: सामील व्हा [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **दस्तऐवजीकरण**: [अधिकृत Azure Developer CLI दस्तऐवजीकरण](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### Microsoft Foundry Discord मधील समुदायाची माहिती

**समुदायात चर्चिले जाणारे विषय:**
- बहु-सेवा उपयोजने, क्रेडेन्शियल व्यवस्थापन आणि उत्पादन सज्जता
- AI-विशिष्ट टेम्पलेट्स, समस्यानिवारण मार्गदर्शक आणि सर्वोत्तम पद्धती

**आमच्या समुदायात सामील होऊन:**
- तुमचे AZD + AI अनुभव शेअर करा आणि मदत मिळवा
- नवीन AI टेम्पलेट्सची पूर्वावलोकने आधी मिळवा
- AI उपयोजनाच्या सर्वोत्तम पद्धतींमध्ये योगदान द्या
- भविष्यातील AI + AZD वैशिष्ट्यांच्या विकासावर प्रभाव टाका

### अभ्यासक्रमात योगदान देणे
आम्ही योगदानांचे स्वागत करतो! कृपया आमचे वाचा [योगदान मार्गदर्शक](CONTRIBUTING.md) याबाबतच्या तपशीलांसाठी:
- **मजकुरातील सुधारणा**: विद्यमान प्रकरणे आणि उदाहरणे अधिक चांगली करा
- **नवीन उदाहरणे**: वास्तविक परिस्थिती आणि टेम्पलेट्स जोडा  
- **भाषांतर**: बहुभाषिक समर्थन राखण्यात मदत करा
- **दोष अहवाल**: अचूकता आणि स्पष्टता सुधारा
- **समुदाय मानके**: समावेशक समुदाय मार्गदर्शक तत्त्वांचे पालन करा

---

## 📄 अभ्यासक्रमाची माहिती

### परवाना
हा प्रकल्प MIT परवान्याअंतर्गत परवानाकृत आहे - तपशीलांसाठी [LICENSE](../../LICENSE) फाइल पहा.

### Microsoft चे संबंधित शिकण्याचे साहित्य

आमचा संघ इतर सर्वसमावेशक शिकण्याचे अभ्यासक्रम तयार करतो:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![नवशिक्यांसाठी LangChain4j](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![नवशिक्यांसाठी LangChain.js](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![नवशिक्यांसाठी LangChain](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / एज / MCP / एजंट्स
[![नवशिक्यांसाठी AZD](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![नवशिक्यांसाठी Edge AI](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![नवशिक्यांसाठी MCP](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![नवशिक्यांसाठी AI एजंट्स](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### जनरेटिव्ह AI मालिका
[![नवशिक्यांसाठी जनरेटिव्ह AI](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![जनरेटिव्ह AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![जनरेटिव्ह AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![जनरेटिव्ह AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### मूलभूत शिक्षण
[![नवशिक्यांसाठी ML](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![नवशिक्यांसाठी डेटा सायन्स](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![नवशिक्यांसाठी AI](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![नवशिक्यांसाठी सायबरसुरक्षा](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![नवशिक्यांसाठी वेब विकास](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![नवशिक्यांसाठी IoT](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![नवशिक्यांसाठी XR विकास](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot मालिका
[![AI सहकार्यपूर्ण प्रोग्रामिंगसाठी Copilot](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![C साठी Copilot#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot Adventure](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ अभ्यासक्रम नेव्हिगेशन

**🚀 शिकायला सुरुवात करण्यास तयार आहात?**

**नवशिके**: यापासून सुरुवात करा [अध्याय १: पाया आणि जलद प्रारंभ](#-chapter-1-foundation--quick-start)  
**AI विकासक**: थेट जा [अध्याय २: AI-प्रथम विकास](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
**अनुभवी विकासक**: यापासून सुरुवात करा [अध्याय ३: कॉन्फिगरेशन आणि प्रमाणीकरण](#️-chapter-3-configuration--authentication)

**पुढील पायऱ्या**: [अध्याय १ सुरू करा - AZD ची मूलतत्त्वे](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->