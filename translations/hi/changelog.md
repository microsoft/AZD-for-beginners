# चेंजलॉग - AZD For Beginners

## परिचय

यह चेंजलॉग AZD For Beginners रिपॉज़िटरी में हुए सभी उल्लेखनीय बदलावों, अपडेट और सुधारों का दस्तावेज़ीकरण करता है। हम सिमैंटिक वर्ज़निंग के सिद्धांतों का पालन करते हैं और उपयोगकर्ताओं को यह समझने में मदद के लिए इस लॉग को बनाए रखते हैं कि विभिन्न संस्करणों के बीच क्या बदला है।

## सीखने के लक्ष्य

इस चेंजलॉग की समीक्षा करने पर आप:
- नई सुविधाओं और जोड़ी गई सामग्री से अवगत रहेंगे
- मौजूदा दस्तावेज़ों में किए गए सुधारों को समझेंगे
- सटीकता सुनिश्चित करने के लिए बग फ़िक्स और सुधारों पर नज़र रखेंगे
- समय के साथ सीखने की सामग्री के विकास को देखेंगे

## सीखने के परिणाम

चेंजलॉग प्रविष्टियों की समीक्षा के बाद, आप यह कर सकेंगे:
- सीखने के लिए उपलब्ध नई सामग्री और संसाधनों की पहचान करना
- समझना कि किन अनुभागों को अपडेट या बेहतर किया गया है
- सबसे मौजूदा सामग्री के आधार पर अपना सीखने का मार्ग तय करना
- भविष्य में सुधार के लिए प्रतिक्रिया और सुझाव देना

## संस्करण इतिहास

### [Unreleased] - 2026-12-10

#### नमूना आधुनिकीकरण और सत्यापन
- azd रिकॉर्ड किया **1.40.2**, वर्तमान स्थानीय एप्लिकेशन निर्भरताएँ, और मौजूदा कोर रिलीज़ तथा Foundry बंडल के न्यूनतम संस्करण के बीच का अंतर।
- चार स्थानीय एप्लिकेशन का आधुनिकीकरण किया और उनके दस्तावेज़ित Azure-समर्थित व्यवहार का सत्यापन किया: Flask CRUD, gateway/उत्पाद अनुरोध और सहसंबद्ध टेलीमेट्री, सही managed identity के साथ SQL पर्सिस्टेंस, और वार्तालाप इतिहास वाली पासवर्डरहित चैट।
- रिटेल मॉडल/संस्करण/SKU के डिफ़ॉल्ट ठीक किए और पूर्ण-प्रतिक्रिया, सटीक-उत्तर, embedding-आकार, रीडायरेक्ट और निजी-त्रुटि सुरक्षा उपायों वाला एक सिंथेटिक Entra-आधारित अनुमान चेकर जोड़ा। दस्तावेज़ीकरण CI में Azure क्रेडेंशियल के बिना रिटेल के ग्यारह रिग्रेशन चलते हैं।
- पूरा Bookworm dev-container features इमेज बनाया और Docker feature, वैकल्पिक Node पैकेज इंस्टॉलेशन तथा Azure CLI पैकेजिंग की समस्याएँ ठीक कीं।
- दस बाहरी रिपॉज़िटरी को पिन किया और सभी 20 घटकों के परिणाम दर्ज किए: चार इमेज, दो C# API संकलन और पाँच Java मॉड्यूल बिल्ड/टेस्ट जाँचें पूरी हुईं; नौ यूनिट अवरुद्ध हैं।

#### दस्तावेज़ीकरण और सीखने का मार्ग
- लिंक किया [नमूना सत्यापन रिकॉर्ड](examples/VALIDATION.md) कोर्स और अध्याय के प्रवेश-बिंदुओं से, ऐतिहासिक अध्याय समीक्षाओं को नए निष्पादित नमूना जाँचों से अलग रखते हुए।
- अपडेट किया [अध्ययन मार्गदर्शिका](resources/study-guide.md) और शुरुआती लोगों के लिए त्वरित आरंभ में संग्रहित todo टेम्पलेट के बजाय अनुरक्षित Flask नमूने का उपयोग किया गया है।
- चलाए जा सकने वाले स्थानीय एप्लिकेशन, रिटेल प्लेसहोल्डर, बाहरी स्रोत बिल्ड, मॉडल अनुमान और उत्पादन-तत्परता कार्यों के बीच अंतर स्पष्ट किया।
- पाँच अलग-अलग बाहरी परिनियोजन योजनाएँ, केवल सिंथेटिक इनपुट, पासवर्डरहित प्रमाणीकरण और स्पष्ट सफ़ाई-जिम्मेदारी दर्ज की।

#### सीमाएँ और गोपनीयता
- सेवा क्षमता और सेवा-पक्षीय प्रावधान प्रतिबंध के कारण पूर्ण बहु-क्षेत्रीय रिटेल प्रावधान अवरुद्ध है। सफल इन्वेंटरी/embedding अनुमान से पूरे रिटेल एप्लिकेशन के प्रमाणित होने की पुष्टि नहीं होती।
- डिफ़ॉल्ट dev-container post-create में सार्वजनिक PyPI TLS विफलताएँ आईं; प्रमाणपत्र-सत्यापित मिरर का स्पष्ट मार्ग सफल रहा। विशेषाधिकारयुक्त Docker-in-Docker रनटाइम और इंटरैक्टिव Codespaces स्टार्टअप का परीक्षण नहीं किया गया।
- बाहरी बिल्ड जाँचों में स्वच्छ सार्वजनिक स्रोत का उपयोग किया गया और वैकल्पिक सार्वजनिक पैकेज ट्रांसपोर्ट को स्पष्ट रूप से चिह्नित किया गया; किसी बाहरी क्लाउड परिनियोजन, निजी डेटा, संग्रहित API कुंजियों या पासवर्ड का उपयोग नहीं हुआ।
- सार्वजनिक रिकॉर्ड में निजी खाते के/संसाधन पहचानकर्ता, एंडपॉइंट मान, एनवायरनमेंट डंप, टोकन, मॉडल आउटपुट और वेक्टर शामिल नहीं हैं। संग्रहित संदर्भ और पुराने चेंजलॉग प्रविष्टियाँ ऐतिहासिक हैं, मौजूदा परिनियोजन अनुशंसाएँ नहीं।
- अलग से स्वीकृत रिटेल सफ़ाई पूरी हो गई है और संसाधन समूह की अनुपस्थिति का स्पष्ट सत्यापन किया गया है। समर्पित चैट Foundry समूह मौजूद है और रखा गया है; मूल अस्थायी समूह और अप्रयुक्त फ़ॉलबैक समूह अनुपस्थित हैं। कोई विलोपन दोबारा सबमिट नहीं किया गया और न ही किसी असंबंधित संसाधन को हटाया गया या सॉफ़्ट-डिलीट पर्ज किया गया।

### [v3.25.0] - 2026-11-09

#### Microsoft Foundry एक्सटेंशन 1.0 अब सामान्य उपलब्धता में है

यह `microsoft.foundry` 1.0 बंडल **जारी होकर सामान्य उपलब्धता में है**, जैसा कि घोषणा की गई [5 नवंबर, 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)को। अब कोर्स आगामी रिलीज़ नहीं, जारी GA वर्कफ़्लो सिखाता है। AZD से शुरुआत करें **1.37.0 या उसके बाद के संस्करण** और `azd ext install microsoft.foundry`.

#### इस कोर्स अपडेट में उपलब्ध
- अंग्रेज़ी मार्गदर्शन में GA बंडल को डिफ़ॉल्ट इंस्टॉलेशन मार्ग के रूप में उपयोग किया गया है और इसके सात स्वतंत्र रूप से संस्करणित कोर एक्सटेंशन समझाए गए हैं।
- एक [होस्टेड-एजेंट वॉकथ्रू](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) में upstream Python Agent Framework Responses API नमूना, मौजूदा uv, Python 3.13+, नया/मौजूदा प्रोजेक्ट चुनना, मॉडल का पुनः उपयोग और समीक्षा शामिल है `azure.yaml`.
- स्थानीय से क्लाउड तक का वर्कफ़्लो Agent Inspector परीक्षण, Azure-समर्थित मॉडल-कॉल लागत, रिमोट कोड बिल्ड, परिनियोजित आह्वान, क्लाउड ट्रेसिंग, परिनियोजन पूर्वावलोकन, लॉग और निदान को शामिल करता है।
- अलग मूल्यांकन मार्गदर्शन में डेटासेट बनाना और उनकी समीक्षा करना/रूब्रिक, नामित मूल्यांकन कॉन्फ़िगर करना, एसेट पंजीकृत करना और परिणामों का निरीक्षण करना शामिल है। पुराने मूल्यांकन/अनुकूलन निर्देश माइग्रेशन इतिहास हैं, मौजूदा रिलीज़ का आधार नहीं।
- Foundry CI/CD मार्गदर्शन में रनर एक्सटेंशन इंस्टॉलेशन, प्रमाणीकृत परिनियोजन, मूल्यांकन एसेट/एक्सेस और स्पष्ट गुणवत्ता गेट शामिल हैं।
- सफ़ाई मार्गदर्शन नए बनाए गए और पुनः उपयोग किए गए Foundry प्रोजेक्ट में अंतर करता है। वर्कशॉप का लिंक अलग GA अभ्यास पर जाता है और उसके नमूना-विशिष्ट परीक्षणों को प्रतिस्थापित नहीं करता।
- कोर्स नेविगेशन, सीखने के उद्देश्य, सेटअप की पूर्वापेक्षाएँ, चीट शीट, FAQ और अध्ययन मार्गदर्शिका GA वर्कफ़्लो के अनुरूप हैं। जनरेट किए गए अनुवादों को हाथ से संपादित नहीं किया जाता।

#### समीक्षा का दायरा
- GA घोषणा, लिंक किए गए Microsoft Learn मार्गदर्शन और upstream नमूना कॉन्फ़िगरेशन पर आधारित। Azure का लाइव प्रावधान, परिनियोजन, मॉडल आह्वान या मूल्यांकन नहीं किया गया।
- बंडल का GA होना हर वैकल्पिक सुविधा, स्वतंत्र एक्सटेंशन या SDK के GA होने का संकेत नहीं है, और न ही उदाहरणों को उत्पादन के लिए प्रमाणित करता है।

### [v3.24.0]- 2026-11-04

#### ठीक किया गया
- अंग्रेज़ी कोर्स नेविगेशन, स्थानांतरित पृष्ठों के पथ, अनुपलब्ध एंकर और पुराने बाहरी संदर्भ ठीक किए गए, जिनमें Chapter 2 का production AI guide लिंक भी शामिल है।
- प्रकाशित AZD 1.37.2, agents 1.0.0-beta.23 और evaluations 1.0.0-beta.2 के अनुरूप मौजूदा मार्गदर्शन की समीक्षा की। अलग `azd ai eval` वर्कफ़्लो और अनुकूलन कॉन्फ़िगरेशन माइग्रेशन दर्ज किया।
- असमर्थित CLI फ़्लैग, प्रमाणीकरण सीमाएँ, सादे-पाठ वाले एनवायरनमेंट/सीक्रेट मार्गदर्शन, इन्फ्रास्ट्रक्चर अपडेट, मॉडल कॉन्फ़िगरेशन और विनाशकारी रिकवरी उदाहरण ठीक किए।
- वर्कशॉप को मौजूदा AI Agents नमूने के अनुरूप अपडेट किया, जिसमें वास्तविक hooks, कॉन्फ़िगरेशन इनपुट, मूल्यांकन परीक्षण, रेड-टीमिंग प्रवेश-बिंदु और ऑब्ज़र्वेबिलिटी शामिल हैं।
- उदाहरणों के कार्यान्वयन संबंधी दावों को ठीक किया और संबंधित एप्लिकेशन/इन्फ्रास्ट्रक्चर/कॉन्फ़िगरेशन समस्याओं को सुधारा। रिटेल आर्किटेक्चर सामग्री को पूर्ण कार्यशील एप्लिकेशन से स्पष्ट रूप से अलग बताया गया है।
- CodeQL भाषा मैट्रिक्स बहाल किया, dev container के लिए समर्थित Node.js 24 चुना और सेटअप वैलिडेटर को विफल संस्करण कमांड की रिपोर्ट देने योग्य बनाया।

#### जोड़ा गया
- केवल-अंग्रेज़ी ऑफ़लाइन लिंक/एंकर चेकर, रिग्रेशन परीक्षण और ऐसा दस्तावेज़ीकरण वर्कफ़्लो जो strict mode में वर्कशॉप भी बिल्ड करता है। जनरेट किए गए अनुवाद और अनूदित इमेज शामिल नहीं हैं।

#### सत्यापन का दायरा
- स्रोत, सिंटैक्स, कॉन्फ़िगरेशन, स्थानीय व्यवहार और नेटवर्क-लिंक जाँच से Azure पर लाइव परिनियोजित किए जा सकने, कोटा, RBAC, क्षेत्रीय मॉडल उपलब्धता, बिलिंग, सुरक्षा अनुपालन या उत्पादन-तत्परता की पुष्टि नहीं होती।
- नीचे की पुरानी प्रविष्टियाँ ऐतिहासिक रिकॉर्ड हैं, मौजूदा कमांड या रिलीज़ निर्देश नहीं।

### [v3.23.0] - 2026-07-13

#### AZD 1.27.1 रीफ़्रेश: संस्करण की नवीनता अपडेट
**यह संस्करण कोर्स का पुनः सत्यापन करता है `azd` `1.27.1` (जुलाई 2026 की नवीनतम स्थिर रिलीज़) और मौजूदा प्रीव्यू AI agent एक्सटेंशन के अनुरूप `azure.ai.agents` `1.0.0-beta.5`और 1.26.0, 1.27.0 तथा 1.27.1 रिलीज़ के बाद हर "validated against" बैनर को अपडेट करता है.**

#### बदला गया
- **✅ सत्यापन आधार अपडेट किया गया** से `azd 1.25.6` (जून 2026) तक `azd 1.27.1` (जुलाई 2026) मुख्य README, सभी अध्याय README, Chapter 1 dev-container पाठ (पिन किए गए संस्करणों के उदाहरणों सहित)के Chapter 4 custom-templates पाठ, Chapter 5 multi-agent पाठ और वर्कशॉप दस्तावेज़ों में
- **🤖 Chapter 2 का आधार रीफ़्रेश किया** से `azd 1.23.12` (मार्च 2026) तक `azd 1.27.1` इनमें `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`और `microsoft-foundry-integration.md`; सत्यापन-नोट की तारीखें 2026-07-13 पर अपडेट की गईं
- **🧩 AI agent एक्सटेंशन को अपग्रेड किया** से `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` मौजूदा `1.0.0-beta.5` रिलीज़ पर Chapter 2 README और `agents.md`
- **🧪 वर्कशॉप सत्यापन उदाहरण** (`azd version` आउटपुट) को अपडेट किया गया `1.27.1`

#### प्रासंगिक azd रिलीज़ के बारे में नोट्स (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** Flex Consumption पर Azure Functions के लिए Go समर्थन, `azd config sub-filter` प्रति-टेनेंट सब्सक्रिप्शन फ़िल्टर, स्व-निहित एक्सटेंशन बंडल (`azd x pack --bundle`)और `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** Azure AI Foundry प्रोजेक्ट मॉडल करें/agents सीधे `azure.yaml` (Bicep-रहित/Terraform-रहित init में)App Service के लिए कंटेनर परिनियोजन समर्थन (`host: appservice` + `language: docker`)के लिए सीधे `-s/--source` कमांड `azd extension` और `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` फ़्लैग `azd extension install`कैटलॉग से बहिष्कृत मॉडल/कोटा प्रॉम्प्ट में डिफ़ॉल्ट रूप से बाहर, और कई बग फ़िक्स

#### अपडेट की गई फ़ाइलें
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md`
- `docs/chapter-01-foundation/dev-containers.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/ai-model-deployment.md`
- `docs/chapter-02-ai-development/ai-workshop-lab.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-04-infrastructure/custom-templates.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-08-production/README.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`

### [v3.22.0] - 2026-06-16

#### शुरुआती पाठ्यक्रम की कमियाँ पूरी कीं #2: टेम्पलेट निर्माण, Dev Containers, Pulumi, Azure DevOps, Service Principals और अन्य
**यह संस्करण azd-coverage विश्लेषण से सामने आई शेष मध्यवर्ती स्तर की कमियाँ पूरी करता है: अपना टेम्पलेट कैसे बनाएँ और प्रकाशित करें, पुनरुत्पादित किए जा सकने वाले dev-container/Codespaces परिवेश, Pulumi इन्फ्रास्ट्रक्चर प्रदाता, Azure DevOps CI/CD वॉकथ्रू, service-principal प्रमाणीकरण, होस्ट-चयन मार्गदर्शन (AKS/Spring Apps), `azd restore`/`azd package` व्याख्याएँ, hook त्रुटि-प्रबंधन और टीम/साझा-परिवेश संबंधी व्यवहार.**

#### जोड़ा गया
- **🧱 नया Chapter 4 पाठ** `docs/chapter-04-infrastructure/custom-templates.md` — अपना azd टेम्पलेट बनाना: आवश्यक संरचना (`azure.yaml`, `infra/`, `src/`)और `metadata.template` फ़ील्ड, इन्फ्रास्ट्रक्चर को पैरामीटराइज़ करना `uniqueString()` संसाधन टोकन और `azd-env-name` टैग के साथ, स्थानीय रूप से परीक्षण करना `azd init --template <local-path>`, GitHub पर प्रकाशित करना और Awesome AZD गैलरी में सबमिट करना
- **📦 नया Chapter 1 पाठ** `docs/chapter-01-foundation/dev-containers.md` — Dev Containers और GitHub Codespaces के साथ पुनरुत्पादित किए जा सकने वाले azd परिवेश: एक न्यूनतम `.devcontainer/devcontainer.json` आधिकारिक `ghcr.io/azure/azure-dev/azd` फ़ीचर, भाषा-विशिष्ट फ़ीचर `docker-in-docker` कंटेनर होस्ट के लिए `azd auth login --use-device-code` और रिमोट साइन-इन के लिए
- **🧩 azd के साथ Pulumi** में अनुभाग `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`, Pulumi फ़ोल्डर लेआउट, azd परिवेशों से मैप किए गए स्टैक, आवश्यक आउटपुट/टैगिंग और समान `azd up` / `azd down` वर्कफ़्लो
- **🎯 होस्ट-चयन मार्गदर्शन** में `docs/chapter-04-infrastructure/provisioning.md` — एक शुरुआती-अनुकूल तुलना `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`और `springapp`साथ ही AKS या Azure Spring Apps चुनने के लिए मार्गदर्शन
- **🛠️ Azure DevOps CI/CD वॉकथ्रू** में `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`, workload identity federation के साथ service connection (OIDC), जनरेट किया गया `azure-dev.yml`और variable-group सेटअप
- **🔑 Service Principals (पैटर्न 4)** में जोड़ा गया `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`, गैर-इंटरैक्टिव `azd auth login` client secret बनाम federated के साथ/OIDC क्रेडेंशियल, इनका उपयोग कब करें और क्रेडेंशियल को सुरक्षित रूप से कैसे संग्रहित करें
- **🪝 Hook त्रुटि-प्रबंधन** उपखंड `docs/chapter-04-infrastructure/deployment-guide.md` में — exit codes और `set -e`, `continueOnError`के साथ hooks का अलग से परीक्षण करना `azd hooks run`, OS-विशिष्ट शेल और `--debug`
- **👥 टीम / साझा परिवेश** में अनुभाग `docs/chapter-03-configuration/configuration.md` — क्या इसमें रहता है `.azure/`, क्या gitignore करना है, प्रति-डेवलपर परिवेश `azd env list`/`select`और CI में परिवेश मान उपलब्ध कराना/CD
- **🧰 `azd restore` और विस्तारित `azd package`** में स्पष्टीकरण `resources/cheat-sheet.md` — निर्भरताएँ बहाल करके और बिना परिनियोजन किए परिनियोजित करने योग्य आर्टिफ़ैक्ट बनाकर

#### बदला गया
- **🧭 अध्याय 4 के पाठों की तालिका** में नया "अपना टेम्पलेट स्वयं बनाएँ" पाठ शामिल करने के लिए अपडेट किया गया (पाठ 3)
- **🧭 अध्याय 1 के पाठों की तालिका** में नया "Dev Containers और Codespaces" पाठ शामिल करने के लिए अपडेट किया गया (पाठ 5); इनके बीच नेविगेशन फ़ुटर जोड़े गए `bring-your-own-app.md` और `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### शुरुआती पाठ्यक्रम की कमियों की पूर्ति: व्यावहारिक मल्टी-एजेंट पाठ, "अपना ऐप लाएँ", Terraform, और CI/CD वॉकथ्रू
**शुरुआती लोगों के लिए एक संपूर्ण गाइड की सबसे बड़ी कमियों को दूर करने हेतु इस संस्करण में दो नए व्यावहारिक पाठ जोड़े गए (परिनियोजित करने योग्य मल्टी-एजेंट वॉकथ्रू और मौजूदा ऐप में azd जोड़ना), hooks का शुरुआती लोगों के अनुकूल परिचय, azd के साथ Terraform अनुभाग, चरण-दर-चरण GitHub Actions पाइपलाइन वॉकथ्रू, नए preview extensions का परिचय, और परिनियोजन सत्यापन की स्पष्ट चेकलिस्ट.**

#### जोड़ा गया
- **🤝 अध्याय 5 का नया पाठ** `docs/chapter-05-multi-agent/multi-agent-basics.md` — दो एजेंटों वाला पूरी तरह व्यावहारिक और परिनियोजित करने योग्य वॉकथ्रू (ऑर्केस्ट्रेटर + विशेषज्ञ एजेंट) वास्तविक टेम्पलेट का उपयोग करके (`contoso-creative-writer`), जिसमें बताया गया है कि मल्टी-एजेंट का उपयोग कब करें, `azd up` वर्कफ़्लो, परिनियोजित संसाधनों को समझना, एजेंटों के बीच ट्रेसिंग, अनुकूलन और सफ़ाई
- **📦 अध्याय 1 का नया पाठ** `docs/chapter-01-foundation/bring-your-own-app.md` — मौजूदा प्रोजेक्ट में azd जोड़ने का तरीका, जिसमें `azd init` ("मौजूदा डायरेक्टरी में कोड का उपयोग करें")को समझना `azure.yaml` और `infra/`, `azd infra generate`, होस्ट का पता लगाना, तथा इसके साथ परिनियोजन करना `azd up`
- **🌐 azd के साथ Terraform** अनुभाग जोड़ा गया `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` कॉन्फ़िगरेशन, `.tf` फ़ोल्डर संरचना, आवश्यक `AZURE_*` आउटपुट और `azd-env-name` टैगिंग, और वही `azd up` / `azd down` वर्कफ़्लो (से उस कमी को दूर किया गया जहाँ Terraform समर्थन का दावा तो था, लेकिन केवल Bicep दिखाया गया था)
- **⚙️ चरण-दर-चरण GitHub Actions वॉकथ्रू** में `docs/chapter-08-production/production-ai-practices.md` — GitHub रिपॉज़िटरी से स्वचालित परिनियोजनों तक: `azd pipeline config`, OIDC फ़ेडरेटेड क्रेडेंशियल (कोई संग्रहीत सीक्रेट नहीं), जनरेट किया गया `azure-dev.yml`, और सीक्रेट बनाम वैरिएबल के बारे में मार्गदर्शन
- **🪝 शुरुआती लोगों के लिए "hooks के बारे में नए हैं?" परिचय** में `docs/chapter-04-infrastructure/deployment-guide.md` — hook क्या है, hook-चरणों की तालिका, पहला न्यूनतम hook, और hooks को मैन्युअल रूप से चलाना `azd hooks run`
- **✅ "अपना परिनियोजन सत्यापित करें" चेकलिस्ट** चरण 5 में जोड़ी गई `docs/chapter-01-foundation/first-project.md` — स्मोक टेस्ट, हेल्थ-एंडपॉइंट जाँच और सफलता के स्पष्ट मानदंड
- **🧩 नए preview extensions का परिचय** `azure.ai.skills` और `azure.ai.connections` (वे क्या हैं और उनका उपयोग कब करना चाहिए) में `docs/chapter-08-production/production-ai-practices.md`

#### बदला गया
- **🧭 अध्याय 5 के पाठों की तालिका** सुधारी गई: `multi-agent-basics.md` अब पाठ 1 है (एकमात्र पूरी तरह व्यावहारिक पाठ), और स्पष्ट रूप से बताया गया है कि पाठ 2 अध्याय 6 में है और Retail परिदृश्य एक आर्किटेक्चर ब्लूप्रिंट है, एक-कमांड वाला टेम्पलेट नहीं
- **🧭 अध्याय 1 के पाठों की तालिका** में अब नया "अपना ऐप लाएँ" पाठ शामिल है (पाठ 4)
- **🔗 नेविगेशन फ़ुटर** अपडेट किए गए: `first-project.md` अब आगे के लिंक पर जाता है `bring-your-own-app.md`

#### ठीक किया गया
- **🧱 "दावा किया गया, लेकिन मौजूद नहीं" वाली Terraform कमी दूर की गई** — पाठ्यक्रम में पहले Terraform समर्थन का उल्लेख था, लेकिन उसे दिखाया नहीं गया था
- **🔀 अध्याय 5 के भ्रामक क्रॉस-लिंक सुधारे गए** जिनसे ऐसा लगता था कि पूरा मल्टी-एजेंट कार्यान्वयन मौजूद है, जबकि केवल आर्किटेक्चर ब्लूप्रिंट था

#### अपडेट की गई फ़ाइलें
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md` *(नया)*
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md` *(नया)*
- `docs/chapter-08-production/production-ai-practices.md`

---

### [v3.20.0] - 2026-06-16

#### AZD 1.25.6 अपडेट, एजेंट लाइफ़साइकल के सभी कमांड और Aspire का नया ब्रांड नाम
**इस संस्करण में पाठ्यक्रम को फिर से सत्यापित किया गया है `azd` `1.25.6` (जून 2026) और `azure.ai.agents` `0.1.40-preview` एक्सटेंशन के लिए, AI मार्गदर्शन को "एजेंट का स्कैफ़ोल्ड बनाएँ" से लेकर एजेंट के संपूर्ण लाइफ़साइकल तक विस्तारित किया गया है (परीक्षण → मूल्यांकन → अनुकूलन → निरीक्षण → हटाना), नए `azure.ai.skills` और `azure.ai.connections` preview extensions का परिचय दिया गया है, और ".NET Aspire" से "Aspire" हुए उत्पाद के नए नाम का उल्लेख किया गया है.**

#### जोड़ा गया
- **🔁 एजेंट लाइफ़साइकल की पूरी जानकारी** दस्तावेज़ों में शुरुआती लोगों और AI इंजीनियरों के लिए:
  - `docs/chapter-01-foundation/azd-basics.md` — लाइफ़साइकल तालिका (स्कैफ़ोल्ड → परीक्षण → मापन → सुधार → निरीक्षण → सफ़ाई) Extensions और AI Commands अनुभाग में जोड़ी गई
  - `docs/chapter-08-production/production-ai-practices.md` — "एजेंट लाइफ़साइकल प्रबंधित करना" नाम का नया अनुभाग, जिसमें शामिल हैं `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, और `delete --force`
  - `resources/cheat-sheet.md` — AI Agent Commands को विस्तारित किया गया, जिसमें शामिल हैं `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, और `delete --force`
- **🧩 नए preview extensions** दस्तावेज़ीकृत: `azure.ai.skills` (दोबारा उपयोग किए जा सकने वाले एजेंट कौशल) और `azure.ai.connections` (Foundry कनेक्शन) एक्सटेंशन तालिका और चीट शीट में जोड़े गए
- **⏱️ प्रतिक्रिया-समय संबंधी मार्गदर्शन** — `azd ai agent invoke` उदाहरणों में अब बताया गया है कि यह कुल विलंबता और पहले बाइट तक का समय प्रिंट करता है
- **📌 संस्करण बैनर** रूट README में, जो सीखने वालों को इनके बारे में बताता है `azd version` और `azd upgrade`

#### बदला गया
- **✅ सत्यापन का आधार अपडेट किया गया** से `azd 1.23.12` (मार्च 2026) से `azd 1.25.6` (जून 2026) सभी अध्यायों के README और वर्कशॉप दस्तावेज़ों में
- **🤖 अध्याय 2 का extension नोट** से अपडेट किया गया `azure.ai.agents` `0.1.18-preview` से `0.1.40-preview`
- **🧪 वर्कशॉप सत्यापन उदाहरण का** (`azd version` आउटपुट) अपडेट करके `1.25.6`
- **🧭 README का "आज azd में नया क्या है" अनुभाग"** एंड-टू-एंड एजेंट लाइफ़साइकल, नए AI extensions और हाल के उपयोगिता सुधारों को प्रमुखता देने के लिए ताज़ा किया गया (`azd init` आइडेम्पोटेंसी, `azd auth login` पुराने टोकन हटाना, `azd tool` पहली बार चलाने का प्रॉम्प्ट)
- **📖 अध्याय 2 का agents.md (विकल्प 4)** अब सीखने वालों को परिनियोजन के बाद के लाइफ़साइकल कमांड दिखाता है, न कि यहाँ रुक जाता है `azd up`

#### ठीक किया गया
- **🏷️ उत्पाद का नाम** — Aspire के नए ब्रांड नाम का नोट जोड़ा गया (".NET Aspire" अब केवल "Aspire" है); azd का Aspire समर्थन अपरिवर्तित है
- **🔎 वास्तविक रिलीज़ का सत्यापन** Azure Developer CLI की रिलीज़ फ़ीड से पुष्टि की गई: स्थिर CLI `1.25.6` (2026-06-12) और `azure.ai.agents` `0.1.40-preview` (2026-06-15)

#### अपडेट की गई फ़ाइलें
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-08-production/README.md`
- `docs/chapter-08-production/production-ai-practices.md`
- `resources/cheat-sheet.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`

---

### [v3.19.1] - 2026-03-27

#### शुरुआती लोगों के ऑनबोर्डिंग का स्पष्टीकरण, सेटअप सत्यापन और AZD कमांड की अंतिम सफ़ाई
**यह संस्करण AZD 1.23 के सत्यापन के बाद शुरुआती लोगों पर केंद्रित दस्तावेज़ीकरण समीक्षा करता है: यह पहले AZD को ध्यान में रखकर प्रमाणीकरण के मार्गदर्शन को स्पष्ट करता है, स्थानीय सेटअप सत्यापन स्क्रिप्ट जोड़ता है, लाइव AZD CLI के विरुद्ध मुख्य कमांड की पुष्टि करता है, और चेंजलॉग के बाहर अंग्रेज़ी स्रोत में बचे अंतिम अप्रचलित कमांड संदर्भ हटाता है.**

#### जोड़ा गया
- **🧪 शुरुआती लोगों के सेटअप सत्यापन स्क्रिप्ट** साथ `validate-setup.ps1` और `validate-setup.sh` ताकि सीखने वाले अध्याय 1 शुरू करने से पहले आवश्यक टूल की पुष्टि कर सकें
- **✅ सेटअप सत्यापन के शुरुआती चरण** रूट README और अध्याय 1 के README में, ताकि `azd up`

#### से पहले अनुपलब्ध आवश्यकताएँ पकड़ में आ जाएँ
- **🔐 शुरुआती लोगों के लिए प्रमाणीकरण मार्गदर्शन** अब लगातार `azd auth login` को AZD वर्कफ़्लो का मुख्य तरीका मानता है, और `az login` को वैकल्पिक बताता है—सिवाय तब, जब Azure CLI कमांड सीधे इस्तेमाल हों
- **📚 अध्याय 1 का ऑनबोर्डिंग क्रम** अब सीखने वालों को इंस्टॉलेशन, प्रमाणीकरण और पहली बार परिनियोजन के चरणों से पहले अपने स्थानीय सेटअप की पुष्टि करने के लिए कहता है
- **🛠️ सत्यापनकर्ता के संदेश** अब AZD-केवल शुरुआती मार्ग के लिए अवरोधक आवश्यकताओं और वैकल्पिक Azure CLI चेतावनियों के बीच स्पष्ट अंतर करते हैं
- **📖 कॉन्फ़िगरेशन, समस्या-निवारण और उदाहरणों के दस्तावेज़** अब आवश्यक AZD प्रमाणीकरण और वैकल्पिक Azure CLI साइन-इन के बीच अंतर बताते हैं, जहाँ पहले दोनों को बिना संदर्भ के प्रस्तुत किया जाता था

#### ठीक किया गया
- **📋 अंग्रेज़ी स्रोत में बचे कमांड संदर्भ** वर्तमान AZD प्रारूपों में अपडेट किए गए, जिनमें शामिल हैं `azd config show` चीट शीट में और `azd monitor --overview` जहाँ Azure Portal का अवलोकन संबंधी मार्गदर्शन अपेक्षित था
- **🧭 अध्याय 1 में शुरुआती लोगों से किए गए दावे** इसलिए नरम किए गए ताकि सभी टेम्पलेट और Azure संसाधनों में त्रुटिरहित संचालन या रोलबैक की गारंटी का बढ़ा-चढ़ाकर दावा न हो
- **🔎 लाइव CLI सत्यापन** इनके वर्तमान समर्थन की पुष्टि की गई `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`, और `azd down --force --purge`

#### अपडेट की गई फ़ाइलें
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-01-foundation/installation.md`
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `examples/container-app/README.md`
- `examples/database-app/README.md`
- `resources/cheat-sheet.md`
- `validate-setup.ps1`
- `validate-setup.sh`

---

### [v3.19.0] - 2026-03-26

#### AZD 1.23.12 सत्यापन, वर्कशॉप परिवेश का विस्तार और AI मॉडल अपडेट
**इस संस्करण में दस्तावेज़ों का सत्यापन किया गया है `azd` `1.23.12`, पुराने AZD कमांड उदाहरण अपडेट किए गए हैं, AI मॉडल का मार्गदर्शन मौजूदा डिफ़ॉल्ट के अनुरूप ताज़ा किया गया है, और वर्कशॉप निर्देशों को GitHub Codespaces से आगे बढ़ाकर dev containers और स्थानीय क्लोन के लिए भी उपयुक्त बनाया गया है.**

#### जोड़ा गया
- **✅ मुख्य अध्यायों और वर्कशॉप दस्तावेज़ों में सत्यापन नोट** ताकि नए या पुराने CLI बिल्ड इस्तेमाल करने वाले सीखने वालों को परीक्षण किए गए AZD आधार का स्पष्ट पता हो
- **⏱️ परिनियोजन टाइमआउट का मार्गदर्शन** का उपयोग करके लंबे समय तक चलने वाले AI ऐप परिनियोजनों के लिए `azd deploy --timeout 1800`
- **🔎 एक्सटेंशन निरीक्षण के चरण** के साथ `azd extension show azure.ai.agents` AI वर्कफ़्लो दस्तावेज़ों में
- **🌐 वर्कशॉप परिवेश के लिए व्यापक मार्गदर्शन** जिसमें GitHub Codespaces, dev containers और MkDocs वाले स्थानीय क्लोन शामिल हैं

#### बदला गया
- **📚 अध्यायों के परिचय वाले README** अब लगातार बताते हैं कि सत्यापन इनके विरुद्ध किया गया है `azd 1.23.12` बुनियादी जानकारी, कॉन्फ़िगरेशन, इन्फ़्रास्ट्रक्चर, मल्टी-एजेंट, परिनियोजन-पूर्व, समस्या-निवारण और उत्पादन अनुभागों में
- **🛠️ AZD कमांड संदर्भ** दस्तावेज़ों में मौजूदा प्रारूपों के अनुसार अपडेट किए गए:
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` या `azd env get-value(s)` संदर्भ के अनुसार
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` जहाँ Application Insights का अवलोकन अपेक्षित है
- **🧪 Provision preview के उदाहरण** मौजूदा समर्थित उपयोग के अनुसार सरल किए गए, जैसे `azd provision --preview` और `azd provision --preview -e production`
- **🧭 वर्कशॉप का क्रम** इस तरह अपडेट किया गया कि सीखने वाले केवल Codespaces में चलाने की धारणा के बजाय Codespaces, dev container या स्थानीय क्लोन में लैब पूरी कर सकें
- **🔐 प्रमाणीकरण संबंधी मार्गदर्शन** अब इसके उपयोग को प्राथमिकता देता है `azd auth login` AZD वर्कफ़्लो के लिए, और `az login` को वैकल्पिक बताता है, जब Azure CLI कमांड सीधे इस्तेमाल किए जाते हैं

#### ठीक किया गया
- **🪟 Windows इंस्टॉलेशन कमांड** मौजूदा के अनुसार मानकीकृत किए गए `winget` इंस्टॉलेशन गाइड में पैकेज के बड़े-छोटे अक्षरों के प्रयोग
- **🐧 Linux इंस्टॉलेशन का मार्गदर्शन** असमर्थित डिस्ट्रो-विशिष्ट `azd` पैकेज मैनेजर के निर्देशों से बचने के लिए सुधारा गया; इसके बजाय जहाँ उपयुक्त हो, रिलीज़ एसेट की ओर निर्देशित किया गया
- **📦 AI मॉडल के उदाहरण** पुराने डिफ़ॉल्ट जैसे `gpt-35-turbo` और `text-embedding-ada-002` मौजूदा उदाहरणों जैसे `gpt-4.1-mini`, `gpt-4.1`, और `text-embedding-3-large`
- **📋 डिप्लॉयमेंट और डायग्नोस्टिक्स के स्निपेट** लॉग, स्क्रिप्ट और समस्या-निवारण चरणों में मौजूदा एनवायरनमेंट और स्टेटस कमांड का उपयोग करने के लिए ठीक किए गए
- **⚙GitHub Actions के निर्देश** से अपडेट किए गए `Azure/setup-azd@v1.0.0` तक `Azure/setup-azd@v2`
- **🤖 MCP/Copilot की सहमति संबंधी निर्देश** से अपडेट किए गए `azd mcp consent` तक `azd copilot consent list`

#### सुधार
- **🧠 AI अध्याय के निर्देश** अब पूर्वावलोकन-संवेदनशील `azd ai` व्यवहार, टेनेंट-विशिष्ट लॉगिन, एक्सटेंशन का मौजूदा उपयोग और मॉडल डिप्लॉयमेंट संबंधी अपडेट की गई सिफ़ारिशों को बेहतर ढंग से समझाते हैं
- **🧪 वर्कशॉप के निर्देश** अब व्यावहारिक लैब के लिए अधिक यथार्थवादी संस्करण उदाहरण और एनवायरनमेंट सेटअप की स्पष्ट भाषा का उपयोग करते हैं
- **📈 प्रोडक्शन और समस्या-निवारण दस्तावेज़** अब मौजूदा मॉनिटरिंग, फ़ॉलबैक मॉडल और लागत-स्तर के उदाहरणों के साथ बेहतर ढंग से मेल खाते हैं

#### अपडेट की गई फ़ाइलें
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-01-foundation/installation.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/ai-model-deployment.md`
- `docs/chapter-02-ai-development/ai-workshop-lab.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-03-configuration/configuration.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-06-pre-deployment/preflight-checks.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `docs/chapter-07-troubleshooting/common-issues.md`
- `docs/chapter-08-production/README.md`
- `docs/chapter-08-production/production-ai-practices.md`
- `workshop/README.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/1-Select-AI-Template.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`
- `workshop/docs/instructions/3-Deconstruct-AI-Template.md`
- `workshop/docs/instructions/5-Customize-AI-Template.md`

---

### [v3.18.0] - 2026-03-16

#### AZD AI CLI कमांड, सामग्री सत्यापन और टेम्पलेट विस्तार
**इस संस्करण में शामिल हैं `azd ai`, `azd extension`, और `azd mcp` AI से संबंधित सभी अध्यायों में कमांड कवरेज; agents.md में टूटे हुए लिंक और पुराने कोड को ठीक किया गया है, चीट शीट अपडेट की गई है, और मान्य विवरणों तथा नए Azure AI AZD टेम्पलेट के साथ Example Templates अनुभाग का व्यापक सुधार किया गया है.**

#### जोड़ा गया
- **🤖 AZD AI CLI कवरेज** 7 फ़ाइलों में (पहले केवल अध्याय 8 में):
  - `docs/chapter-01-foundation/azd-basics.md` — "Extensions and AI Commands" नाम का नया अनुभाग, जिसमें परिचय दिया गया है `azd extension`, `azd ai agent init`, और `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` — विकल्प 4: `azd ai agent init` तुलना तालिका के साथ (टेम्पलेट बनाम मैनिफ़ेस्ट का तरीका)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` — "Foundry के लिए AZD एक्सटेंशन" और "एजेंट-प्रथम डिप्लॉयमेंट" उप-अनुभाग
  - `docs/chapter-05-multi-agent/README.md` — Quick Start में अब टेम्पलेट और मैनिफ़ेस्ट-आधारित, दोनों डिप्लॉयमेंट तरीके दिखाए गए हैं
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — Deploy अनुभाग में अब शामिल है `azd ai agent init` विकल्प
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` — "डायग्नोस्टिक्स के लिए AZD AI एक्सटेंशन कमांड" उप-अनुभाग
  - `resources/cheat-sheet.md` — नया "AI और एक्सटेंशन कमांड" अनुभाग, जिसमें शामिल हैं `azd extension`, `azd ai agent init`, `azd mcp`, और `azd infra generate`
- **📦 नए AZD AI उदाहरण टेम्पलेट** में `microsoft-foundry-integration.md`:
  - **azure-search-openai-demo-csharp** — Blazor WebAssembly, Semantic Kernel और वॉइस चैट समर्थन वाला .NET RAG चैट
  - **azure-search-openai-demo-java** — ACA के साथ Langchain4J का उपयोग करने वाला Java RAG चैट/AKS डिप्लॉयमेंट विकल्प
  - **contoso-creative-writer** — Azure AI Agent Service, Bing Grounding और Prompty का उपयोग करने वाला मल्टी-एजेंट रचनात्मक लेखन ऐप
  - **serverless-chat-langchainjs** — स्थानीय डेवलपमेंट के लिए Ollama समर्थन के साथ Azure Functions + LangChain.js + Cosmos DB का उपयोग करने वाला सर्वरलेस RAG
  - **chat-with-your-data-solution-accelerator** — व्यवस्थापक पोर्टल, Teams एकीकरण और PostgreSQL वाला एंटरप्राइज़ RAG एक्सेलरेटर/Cosmos DB विकल्प
  - **azure-ai-travel-agents** — .NET, Python, Java और TypeScript में सर्वर वाला मल्टी-एजेंट MCP ऑर्केस्ट्रेशन संदर्भ ऐप
  - **azd-ai-starter** — न्यूनतम Azure AI इंफ़्रास्ट्रक्चर Bicep स्टार्टर टेम्पलेट
  - **🔗 Awesome AZD AI Gallery लिंक** — इसका संदर्भ [awesome-azd AI गैलरी](https://azure.github.io/awesome-azd/?tags=ai) (80 से अधिक टेम्पलेट)

#### ठीक किया गया
- **🔗 agents.md नेविगेशन**: पिछले/और अगले लिंक अब अध्याय 2 की README पाठ-क्रम सूची से मेल खाते हैं (Microsoft Foundry एकीकरण → एजेंट → AI मॉडल डिप्लॉयमेंट)
- **🔗 agents.md के टूटे हुए लिंक**: `production-ai-practices.md` ठीक करके बदले गए `../chapter-08-production/production-ai-practices.md` (3 स्थान)
- **📦 agents.md का पुराना कोड**: बदला गया `opencensus` से `azure-monitor-opentelemetry` + OpenTelemetry SDK
- **🐛 agents.md का अमान्य API**: स्थानांतरित किया गया `max_tokens` से `create_agent()` तक `create_run()` के रूप में `max_completion_tokens`
- **🔢 agents.md में टोकन गणना**: अनुमानित `len//4` अनुमान को इससे बदला गया `tiktoken.encoding_for_model()`
- **azure-search-openai-demo**: सेवाओं को "Cognitive Search + App Service" से बदलकर "Azure AI Search + Azure Container Apps" किया गया (डिफ़ॉल्ट होस्ट अक्टूबर 2024 में बदला गया)
- **contoso-chat**: विवरण को Azure AI Foundry + Prompty का संदर्भ देने के लिए अपडेट किया गया, जो रिपॉज़िटरी के वास्तविक शीर्षक और तकनीकी स्टैक से मेल खाता है

#### हटाया गया
- **ai-document-processing**: ग़ैर-कार्यशील टेम्पलेट संदर्भ हटाया गया (रिपॉज़िटरी सार्वजनिक रूप से AZD टेम्पलेट के रूप में उपलब्ध नहीं है)

#### सुधार
- **📝 agents.md अभ्यास**: अभ्यास 1 में अब अपेक्षित आउटपुट और `azd monitor` चरण दिखाया गया है; अभ्यास 2 में पूरा `FunctionTool` रजिस्ट्रेशन कोड शामिल है; अभ्यास 3 में अस्पष्ट निर्देशों की जगह ठोस `prepdocs.py` कमांड दिए गए हैं
- **📚 agents.md संसाधन**: दस्तावेज़ीकरण के लिंक को मौजूदा Azure AI Agent Service दस्तावेज़ और क्विकस्टार्ट पर अपडेट किया गया
- **📋 agents.md के अगले चरणों की तालिका**: अध्याय की पूरी कवरेज के लिए AI Workshop Lab लिंक जोड़ा गया

#### अपडेट की गई फ़ाइलें
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/coordination-patterns.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `resources/cheat-sheet.md`

---

### [v3.17.0] - 2026-02-05

#### पाठ्यक्रम नेविगेशन में सुधार
**इस संस्करण में बेहतर तालिका प्रारूप के साथ README.md अध्याय नेविगेशन को सुधारा गया है.**

#### बदला गया
- **पाठ्यक्रम मानचित्र तालिका**: सीधे पाठ लिंक, अवधि के अनुमान और जटिलता रेटिंग के साथ बेहतर बनाई गई
- **फ़ोल्डर की सफ़ाई**: पुराने अनावश्यक फ़ोल्डर हटाए गए (डिप्लॉयमेंट/, शुरुआत करना/, प्री-डिप्लॉयमेंट/, समस्या-निवारण/)
- **लिंक सत्यापन**: पाठ्यक्रम मानचित्र तालिका के सभी 21 से अधिक आंतरिक लिंक सत्यापित किए गए

### [v3.16.0] - 2026-02-05

#### उत्पाद नाम अपडेट
**इस संस्करण में उत्पाद संदर्भों को Microsoft की मौजूदा ब्रांडिंग के अनुसार अपडेट किया गया है.**

#### बदला गया
- **Microsoft Foundry → Microsoft Foundry**: अनुवाद फ़ाइलों के अलावा अन्य सभी फ़ाइलों में संदर्भ अपडेट किए गए
- **Azure AI Agent Service → Foundry Agents**: मौजूदा ब्रांडिंग के अनुसार सेवा का नाम अपडेट किया गया

#### अपडेट की गई फ़ाइलें
- `README.md` - मुख्य पाठ्यक्रम लैंडिंग पेज
- `changelog.md` - संस्करण इतिहास
- `course-outline.md` - पाठ्यक्रम संरचना
- `docs/chapter-02-ai-development/agents.md` - AI एजेंट गाइड
- `examples/README.md` - उदाहरण दस्तावेज़
- `workshop/README.md` - वर्कशॉप लैंडिंग पेज
- `workshop/docs/index.md` - वर्कशॉप अनुक्रमणिका
- `workshop/docs/instructions/*.md` - वर्कशॉप के सभी निर्देश फ़ाइलें

---

### [v3.15.0] - 2026-02-05

#### रिपॉज़िटरी का बड़ा पुनर्गठन: अध्याय-आधारित फ़ोल्डर नाम
**इस संस्करण में स्पष्ट नेविगेशन के लिए दस्तावेज़ों को समर्पित अध्याय फ़ोल्डरों में पुनर्गठित किया गया है.**

#### फ़ोल्डर के नाम बदले गए
पुराने फ़ोल्डरों की जगह अध्याय संख्या वाले फ़ोल्डर बनाए गए हैं:
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- नया जोड़ा गया: `docs/chapter-05-multi-agent/`

#### फ़ाइलों का स्थानांतरण
| फ़ाइल | से | तक |
|------|------|---|
| azd-basics.md | getting-started/ | chapter-01-foundation/ |
| installation.md | getting-started/ | chapter-01-foundation/ |
| first-project.md | getting-started/ | chapter-01-foundation/ |
| configuration.md | getting-started/ | chapter-03-configuration/ |
| authsecurity.md | getting-started/ | chapter-03-configuration/ |
| microsoft-foundry-integration.md | microsoft-foundry/ | chapter-02-ai-development/ |
| agents.md | microsoft-foundry/ | chapter-02-ai-development/ |
| ai-model-deployment.md | microsoft-foundry/ | chapter-02-ai-development/ |
| ai-workshop-lab.md | microsoft-foundry/ | chapter-02-ai-development/ |
| production-ai-practices.md | microsoft-foundry/ | chapter-08-production/ |
| deployment-guide.md | deployment/ | chapter-04-infrastructure/ |
| provisioning.md | deployment/ | chapter-04-infrastructure/ |
| प्री-डिप्लॉयमेंट की सभी फ़ाइलें | pre-deployment/ | chapter-06-pre-deployment/ |
| समस्या-निवारण की सभी फ़ाइलें | troubleshooting/ | chapter-07-troubleshooting/ |

#### जोड़ा गया
- **📚 अध्याय README फ़ाइलें**: हर अध्याय फ़ोल्डर में README.md बनाया गया, जिसमें शामिल हैं:
  - सीखने के उद्देश्य और अवधि
  - विवरणों वाली पाठ तालिका
  - क्विकस्टार्ट कमांड
  - अन्य अध्यायों के नेविगेशन लिंक

#### बदला गया
- **🔗 सभी आंतरिक लिंक अपडेट किए गए**: सभी दस्तावेज़ फ़ाइलों में 78 से अधिक पाथ अपडेट किए गए
- **🗺मुख्य README.md**: नए अध्याय ढाँचे के साथ पाठ्यक्रम मानचित्र अपडेट किया गया
- **📝 उदाहरण/README.md**: अध्याय फ़ोल्डरों के क्रॉस-रेफ़रेंस अपडेट किए गए

#### हटाया गया
- पुराना फ़ोल्डर ढाँचा (getting-started/, microsoft-foundry/, deployment/, pre-deployment/, troubleshooting/, ai-foundry/)

---

### [v3.14.0] - 2026-02-05

#### रिपॉज़िटरी का पुनर्गठन: अध्याय नेविगेशन
**इस संस्करण में अध्याय नेविगेशन README फ़ाइलें जोड़ी गईं (v3.15.0 ने इसका स्थान लिया).**

---

### [v3.13.0] - 2026-02-05

#### नई AI एजेंट गाइड
**इस संस्करण में Azure Developer CLI के साथ AI एजेंट डिप्लॉय करने की व्यापक गाइड जोड़ी गई है.**

#### जोड़ा गया
- **🤖 दस्तावेज़/microsoft-foundry/agents.md**: इसमें शामिल संपूर्ण गाइड:
  - AI एजेंट क्या हैं और वे चैटबॉट से कैसे अलग हैं
  - एजेंट के तीन क्विकस्टार्ट टेम्पलेट (Foundry Agents, Prompty, RAG)
  - एजेंट आर्किटेक्चर पैटर्न (एकल एजेंट, RAG, मल्टी-एजेंट)
  - टूल कॉन्फ़िगरेशन और अनुकूलन
  - मॉनिटरिंग और मेट्रिक्स ट्रैकिंग
  - लागत संबंधी विचार और अनुकूलन
  - समस्या-निवारण के आम परिदृश्य
  - सफलता मानदंडों वाले तीन व्यावहारिक अभ्यास

#### सामग्री संरचना
- **परिचय**: शुरुआती लोगों के लिए एजेंट की अवधारणाएँ
- **क्विकस्टार्ट**: एजेंट डिप्लॉय करें `azd init --template get-started-with-ai-agents`
- **आर्किटेक्चर पैटर्न**: एजेंट पैटर्न के दृश्य आरेख
- **कॉन्फ़िगरेशन**: टूल सेटअप और एनवायरनमेंट वेरिएबल
- **मॉनिटरिंग**: Application Insights एकीकरण
- **अभ्यास**: क्रमिक व्यावहारिक सीख (प्रत्येक 20–45 मिनट)

---

### [v3.12.0] - 2026-02-05

#### DevContainer एनवायरनमेंट अपडेट
**इस संस्करण में AZD सीखने के अनुभव के लिए डेवलपमेंट कंटेनर कॉन्फ़िगरेशन को आधुनिक टूल और बेहतर डिफ़ॉल्ट के साथ अपडेट किया गया है.**

#### बदला गया
- **🐳 बेस इमेज**: से अपडेट करके `python:3.12-bullseye` किया गया `python:3.12-bookworm` (नवीनतम स्थिर Debian)
- **📛 कंटेनर का नाम**: स्पष्टता के लिए नाम "Python 3" से बदलकर "AZD for Beginners" किया गया

#### जोड़ा गया
- **🔧 नई Dev Container सुविधाएँ**:
  - `azure-cli` Bicep समर्थन सक्षम किया गया
  - `node:20` (AZD टेम्पलेट के लिए LTS संस्करण)
  - `github-cli` टेम्पलेट प्रबंधन के लिए
  - `docker-in-docker` कंटेनर ऐप डिप्लॉयमेंट के लिए

- **🔌 पोर्ट फ़ॉरवर्डिंग**: आम डेवलपमेंट कार्यों के लिए पहले से कॉन्फ़िगर किए गए पोर्ट:
  - 8000 (MkDocs पूर्वावलोकन)
  - 3000 (वेब ऐप)
  - 5000 (Python Flask)
  - 8080 (API)

- **🧩 नए VS Code एक्सटेंशन**:
  - `ms-python.vscode-pylance` - बेहतर Python IntelliSense
  - `ms-azuretools.vscode-azurefunctions` - Azure Functions समर्थन
  - `ms-azuretools.vscode-docker` - Docker समर्थन
  - `ms-azuretools.vscode-bicep` - Bicep भाषा समर्थन
  - `ms-azure-devtools.azure-resource-groups` - Azure संसाधन प्रबंधन
  - `yzhang.markdown-all-in-one` - Markdown संपादन
  - `DavidAnson.vscode-markdownlint` - Markdown लिंटिंग
  - `bierner.markdown-mermaid` - Mermaid आरेख समर्थन
  - `redhat.vscode-yaml` - YAML समर्थन (azure.yaml के लिए)
  - `eamodio.gitlens` - Git विज़ुअलाइज़ेशन
  - `mhutchie.git-graph` - Git इतिहास

- **⚙️ VS Code सेटिंग्स**: Python इंटरप्रेटर, सेव करते समय फ़ॉर्मैटिंग और अतिरिक्त खाली जगह हटाने के लिए डिफ़ॉल्ट सेटिंग्स जोड़ी गईं

- **📦 requirements-dev.txt अपडेट किया गया**:
  - MkDocs minify प्लगइन जोड़ा गया
  - कोड गुणवत्ता के लिए pre-commit जोड़ा गया
  - Azure SDK पैकेज जोड़े गए (azure-identity, azure-mgmt-resource)

#### ठीक किया गया
- **निर्माण के बाद का कमांड**: अब कंटेनर शुरू होने पर AZD और Azure CLI इंस्टॉलेशन की पुष्टि करता है

---

### [v3.11.0] - 2026-02-05

#### शुरुआती उपयोगकर्ताओं के अनुकूल README का व्यापक सुधार
**यह संस्करण README.md को शुरुआती उपयोगकर्ताओं के लिए अधिक सुलभ बनाता है और AI डेवलपरों के लिए आवश्यक संसाधन जोड़ता है.**

#### जोड़ा गया
- **🆚 Azure CLI और AZD की तुलना**: व्यावहारिक उदाहरणों के साथ स्पष्ट व्याख्या कि किस टूल का उपयोग कब करें
- **🌟 उपयोगी AZD लिंक**: कम्युनिटी टेम्पलेट गैलरी और योगदान संसाधनों के सीधे लिंक:
  - [उपयोगी AZD गैलरी](https://azure.github.io/awesome-azd/) - परिनियोजन के लिए तैयार 200+ टेम्पलेट
  - [टेम्पलेट सबमिट करें](https://github.com/Azure/awesome-azd/issues) - कम्युनिटी में योगदान
- **🎯 त्वरित शुरुआत मार्गदर्शिका**: शुरुआत करने के लिए सरल बनाया गया 3-चरणीय अनुभाग (इंस्टॉल करें → लॉगिन करें → परिनियोजित करें)
- **📊 अनुभव-आधारित नेविगेशन तालिका**: डेवलपर के अनुभव के आधार पर शुरुआत कहाँ से करें, इस बारे में स्पष्ट मार्गदर्शन

#### बदला गया
- **README की संरचना**: क्रमिक जानकारी-प्रस्तुति के लिए पुनर्गठित—मुख्य जानकारी पहले
- **परिचय अनुभाग**: शुरुआती उपयोगकर्ताओं को समझाने के लिए फिर से लिखा गया: “इसका जादू `azd up`”
- **दोहराई गई सामग्री हटाई गई**: समस्या-निवारण का दोहराया गया अनुभाग हटाया गया
- **समस्या-निवारण कमांड**: ठीक किया गया `azd logs` मान्य उपयोग के लिए संदर्भ `azd monitor --logs`

#### ठीक किया गया
- **🔐 प्रमाणीकरण कमांड**: जोड़ा गया `azd auth login` और `azd auth logout` cheat-sheet.md में
- **अमान्य कमांड संदर्भ**: शेष `azd logs` README के समस्या-निवारण अनुभाग से हटाया गया

#### टिप्पणियाँ
- **दायरा**: बदलाव मुख्य README.md और संसाधनों पर लागू किए गए/cheat-sheet.md
- **लक्षित पाठक**: विशेष रूप से AZD में नए डेवलपरों के लिए किए गए सुधार

---

### [v3.10.0] - 2026-02-05

#### Azure Developer CLI कमांड की सटीकता अपडेट
**यह संस्करण दस्तावेज़ों में मौजूद गैर-मौजूद AZD कमांड को ठीक करता है, जिससे यह सुनिश्चित होता है कि सभी कोड उदाहरण Azure Developer CLI के मान्य सिंटैक्स का उपयोग करें.**

#### ठीक किया गया
- **🔧 गैर-मौजूद AZD कमांड हटाए गए**: अमान्य कमांड का व्यापक ऑडिट और सुधार:
  - `azd logs` (मौजूद नहीं है) → इसकी जगह उपयोग किया गया `azd monitor --logs` या Azure CLI के विकल्प
  - `azd service` सबकमांड (मौजूद नहीं हैं) → इनकी जगह उपयोग किए गए `azd show` और Azure CLI
  - `azd infra import/export/validate` (मौजूद नहीं हैं) → हटाए गए या मान्य विकल्पों से बदले गए
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` फ़्लैग (मौजूद नहीं हैं) → हटाए गए
  - `azd provision --what-if/--rollback` फ़्लैग (मौजूद नहीं हैं) → उपयोग करने के लिए अपडेट किए गए `--preview`
  - `azd config validate` (मौजूद नहीं है) → इसकी जगह उपयोग किया गया `azd config list`
  - `azd info`, `azd history`, `azd metrics` (मौजूद नहीं हैं) → हटाए गए

- **📚 कमांड सुधारों के साथ अपडेट की गई फ़ाइलें**:
  - `resources/cheat-sheet.md`: कमांड संदर्भ का व्यापक सुधार
  - `docs/deployment/deployment-guide.md`: रोलबैक और परिनियोजन रणनीतियाँ ठीक की गईं
  - `docs/troubleshooting/debugging.md`: लॉग विश्लेषण अनुभाग सुधारे गए
  - `docs/troubleshooting/common-issues.md`: समस्या-निवारण कमांड अपडेट किए गए
  - `docs/troubleshooting/ai-troubleshooting.md`: AZD डिबगिंग अनुभाग ठीक किया गया
  - `docs/getting-started/azd-basics.md`: मॉनिटरिंग कमांड सुधारे गए
  - `docs/getting-started/first-project.md`: मॉनिटरिंग और डिबगिंग के उदाहरण अपडेट किए गए
  - `docs/getting-started/installation.md`: सहायता और संस्करण के उदाहरण ठीक किए गए
  - `docs/pre-deployment/application-insights.md`: लॉग देखने के कमांड सुधारे गए
  - `docs/pre-deployment/coordination-patterns.md`: एजेंट डिबगिंग कमांड ठीक किए गए

- **📝 संस्करण संदर्भ अपडेट किया गया**: 
  - `docs/getting-started/installation.md`: हार्डकोड किया गया `1.5.0` संस्करण बदलकर सामान्य किया गया `1.x.x` रिलीज़ के लिंक के साथ

#### बदला गया
- **रोलबैक रणनीतियाँ**: Git-आधारित रोलबैक का उपयोग करने के लिए दस्तावेज़ अपडेट किए गए (AZD में मूल रोलबैक सुविधा नहीं है)
- **लॉग देखना**: संदर्भों को इससे बदला गया `azd logs` के संदर्भों से `azd monitor --logs`, `azd monitor --live`, और Azure CLI कमांड
- **प्रदर्शन अनुभाग**: गैर-मौजूद समानांतर/और वृद्धिशील परिनियोजन फ़्लैग हटाए गए; मान्य विकल्प दिए गए

#### तकनीकी विवरण
- **मान्य AZD कमांड**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- **मान्य azd monitor फ़्लैग**: `--live`, `--logs`, `--overview`
- **हटाई गई सुविधाएँ**: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### टिप्पणियाँ
- **सत्यापन**: कमांड को Azure Developer CLI v1.23.x के आधार पर मान्य किया गया

---

### [v3.9.0] - 2026-02-05

#### वर्कशॉप की पूर्णता और दस्तावेज़ गुणवत्ता अपडेट
**यह संस्करण इंटरैक्टिव वर्कशॉप मॉड्यूल पूरे करता है, दस्तावेज़ों के सभी टूटे हुए लिंक ठीक करता है और Microsoft AZD का उपयोग करने वाले AI डेवलपरों के लिए सामग्री की समग्र गुणवत्ता सुधारता है.**

#### जोड़ा गया
- **📝 CONTRIBUTING.md**: योगदान देने के नए दिशानिर्देश दस्तावेज़ में शामिल हैं:
  - समस्याएँ दर्ज करने और बदलाव प्रस्तावित करने के स्पष्ट निर्देश
  - नई सामग्री के लिए दस्तावेज़ीकरण मानक
  - कोड उदाहरणों के दिशानिर्देश और कमिट संदेश के मानक
  - कम्युनिटी सहभागिता की जानकारी

#### पूरा किया गया
- **🎯 वर्कशॉप मॉड्यूल 7 (समापन)**: समापन मॉड्यूल पूरी तरह तैयार है, जिसमें शामिल हैं:
  - वर्कशॉप की उपलब्धियों का व्यापक सारांश
  - AZD, टेम्पलेट और Microsoft Foundry पर आधारित मुख्य अवधारणाओं में महारत वाला अनुभाग
  - आगे सीखने की यात्रा जारी रखने के सुझाव
  - कठिनाई स्तरों सहित वर्कशॉप की चुनौतीपूर्ण गतिविधियाँ
  - कम्युनिटी फ़ीडबैक और सहायता लिंक

- **📚 वर्कशॉप मॉड्यूल 3 (विस्तार से समझें)**: सीखने के उद्देश्य अपडेट किए गए, जिनमें शामिल हैं:
  - MCP सर्वर के साथ GitHub Copilot सक्रिय करने के मार्गदर्शन
  - AZD टेम्पलेट फ़ोल्डर संरचना की समझ
  - कोड के रूप में अवसंरचना (Bicep) संगठन के पैटर्न
  - व्यावहारिक लैब के निर्देश

- **🔧 वर्कशॉप मॉड्यूल 6 (संसाधन हटाना)**: पूरा किया गया, जिसमें शामिल हैं:
  - संसाधनों की सफ़ाई और लागत प्रबंधन के उद्देश्य
  - `azd down` सुरक्षित अवसंरचना हटाने के लिए उपयोग
  - सॉफ़्ट-डिलीट की गई कॉग्निटिव सर्विसेज़ को पुनर्प्राप्त करने का मार्गदर्शन
  - GitHub Copilot और Azure Portal के लिए अतिरिक्त खोजपरक गतिविधियों के सुझाव

#### ठीक किया गया
- **🔗 टूटे हुए लिंक ठीक किए गए**: दस्तावेज़ों के 15+ टूटे हुए आंतरिक लिंक ठीक किए गए:
  - `docs/ai-foundry/ai-model-deployment.md`: microsoft-foundry-integration.md के पथ ठीक किए गए
  - `docs/troubleshooting/ai-troubleshooting.md`: ai-model-deployment.md और production-ai-practices.md के पथ सुधारे गए
  - `docs/getting-started/first-project.md`: गैर-मौजूद cicd-integration.md को deployment-guide.md से बदला गया
  - `examples/retail-scenario.md`: FAQ और समस्या-निवारण गाइड के पथ ठीक किए गए
  - `examples/container-app/microservices/README.md`: कोर्स होम और परिनियोजन गाइड के पथ सुधारे गए
  - `resources/faq.md` और `resources/glossary.md`: AI अध्याय संदर्भ अपडेट किए गए
  - `course-outline.md`: प्रशिक्षक गाइड और AI वर्कशॉप लैब संदर्भ ठीक किए गए

- **📅 वर्कशॉप स्थिति बैनर**: “निर्माणाधीन” से बदलकर फ़रवरी 2026 की तारीख़ के साथ सक्रिय वर्कशॉप स्थिति दिखाई गई

- **🔗 वर्कशॉप नेविगेशन**: वर्कशॉप README.md में ऐसे गैर-मौजूद lab-1-azd-basics फ़ोल्डर की ओर जाने वाले टूटे नेविगेशन लिंक ठीक किए गए

#### बदला गया
- **वर्कशॉप प्रस्तुति**: “निर्माणाधीन” चेतावनी हटाई गई; वर्कशॉप अब पूरी है और उपयोग के लिए तैयार है
- **नेविगेशन की संगति**: सुनिश्चित किया गया कि सभी वर्कशॉप मॉड्यूल में मॉड्यूलों के बीच उचित नेविगेशन हो
- **सीखने के पथ के संदर्भ**: अध्यायों के परस्पर संदर्भ सही microsoft-foundry पथों के उपयोग के लिए अपडेट किए गए

#### सत्यापित
- ✅ सभी अंग्रेज़ी Markdown फ़ाइलों में मान्य आंतरिक लिंक हैं
- ✅ वर्कशॉप मॉड्यूल 0-7 सीखने के उद्देश्यों सहित पूरे हैं
- ✅ अध्यायों और मॉड्यूल के बीच नेविगेशन सही ढंग से काम करता है
- ✅ सामग्री Microsoft AZD का उपयोग करने वाले AI डेवलपरों के लिए उपयुक्त है
- ✅ पूरी सामग्री में शुरुआती उपयोगकर्ताओं के अनुकूल भाषा और संरचना बरकरार रखी गई है
- ✅ CONTRIBUTING.md कम्युनिटी योगदानकर्ताओं के लिए स्पष्ट मार्गदर्शन देता है

#### तकनीकी कार्यान्वयन
- **लिंक सत्यापन**: स्वचालित PowerShell स्क्रिप्ट ने सभी .md आंतरिक लिंक सत्यापित किए
- **सामग्री ऑडिट**: वर्कशॉप की पूर्णता और शुरुआती उपयोगकर्ताओं के लिए उपयुक्तता की मैन्युअल समीक्षा
- **नेविगेशन प्रणाली**: अध्यायों और मॉड्यूल के लिए एकसमान नेविगेशन पैटर्न लागू किए गए

#### टिप्पणियाँ
- **दायरा**: बदलाव केवल अंग्रेज़ी दस्तावेज़ों पर लागू किए गए
- **अनुवाद**: इस संस्करण में अनुवाद फ़ोल्डर अपडेट नहीं किए गए (स्वचालित अनुवाद बाद में सिंक होगा)
- **वर्कशॉप की अवधि**: पूरी वर्कशॉप अब 3-4 घंटे का व्यावहारिक शिक्षण प्रदान करती है

---

### [v3.8.0] - 2025-11-19

#### उन्नत दस्तावेज़ीकरण: मॉनिटरिंग, सुरक्षा और मल्टी-एजेंट पैटर्न
**यह संस्करण प्रोडक्शन परिनियोजनों के लिए Application Insights एकीकरण, प्रमाणीकरण पैटर्न और मल्टी-एजेंट समन्वय पर व्यापक A-ग्रेड पाठ जोड़ता है.**

#### जोड़ा गया
- **📊 Application Insights एकीकरण पाठ**: में `docs/pre-deployment/application-insights.md`:
  - स्वचालित प्रावधान के साथ AZD-केंद्रित परिनियोजन
  - Application Insights + Log Analytics के लिए संपूर्ण Bicep टेम्पलेट
  - कस्टम टेलीमेट्री वाले कार्यशील Python एप्लिकेशन (1,200+ पंक्तियाँ)
  - AI/LLM मॉनिटरिंग पैटर्न (Microsoft Foundry Models टोकन/लागत ट्रैकिंग)
  - 6 Mermaid आरेख (आर्किटेक्चर, वितरित ट्रेसिंग, टेलीमेट्री प्रवाह)
  - 3 व्यावहारिक अभ्यास (अलर्ट, डैशबोर्ड, AI मॉनिटरिंग)
  - Kusto क्वेरी के उदाहरण और लागत अनुकूलन रणनीतियाँ
  - लाइव मेट्रिक्स स्ट्रीमिंग और रीयल-टाइम डिबगिंग
  - प्रोडक्शन-तैयार पैटर्न के साथ 40-50 मिनट का सीखने का समय

- **🔐 प्रमाणीकरण और सुरक्षा पैटर्न का पाठ**: में `docs/getting-started/authsecurity.md`:
  - 3 प्रमाणीकरण पैटर्न (कनेक्शन स्ट्रिंग, Key Vault, प्रबंधित पहचान)
  - सुरक्षित परिनियोजन के लिए संपूर्ण Bicep अवसंरचना टेम्पलेट
  - Azure SDK एकीकरण वाला Node.js एप्लिकेशन कोड
  - 3 संपूर्ण अभ्यास (प्रबंधित पहचान सक्षम करना, उपयोगकर्ता-असाइन की गई पहचान, Key Vault रोटेशन)
  - सुरक्षा की सर्वोत्तम प्रक्रियाएँ और RBAC कॉन्फ़िगरेशन
  - समस्या-निवारण गाइड और लागत विश्लेषण
  - प्रोडक्शन-तैयार पासवर्डरहित प्रमाणीकरण पैटर्न

- **🤖 मल्टी-एजेंट समन्वय पैटर्न का पाठ**: में `docs/pre-deployment/coordination-patterns.md`:
  - 5 समन्वय पैटर्न (क्रमिक, समानांतर, पदानुक्रमित, इवेंट-आधारित, सर्वसम्मति)
  - ऑर्केस्ट्रेटर सेवा का संपूर्ण कार्यान्वयन (Python/Flask, 1,500+ पंक्तियाँ)
  - 3 विशिष्ट एजेंट कार्यान्वयन (रिसर्च, राइटर, एडिटर)
  - संदेश कतार के लिए Service Bus एकीकरण
  - वितरित प्रणालियों के लिए Cosmos DB स्थिति प्रबंधन
  - एजेंटों की परस्पर क्रिया दर्शाने वाले 6 Mermaid आरेख
  - 3 उन्नत अभ्यास (टाइमआउट प्रबंधन, पुनः प्रयास लॉजिक, सर्किट ब्रेकर)
  - लागत का विवरण ($240-565/महीना) अनुकूलन रणनीतियों के साथ
  - मॉनिटरिंग के लिए Application Insights एकीकरण

#### बेहतर बनाया गया
- **परिनियोजन-पूर्व अध्याय**: अब इसमें व्यापक मॉनिटरिंग और समन्वय पैटर्न शामिल हैं
- **शुरुआत अध्याय**: पेशेवर प्रमाणीकरण पैटर्न के साथ बेहतर बनाया गया
- **प्रोडक्शन की तैयारी**: सुरक्षा से लेकर अवलोकनीयता तक का संपूर्ण कवरेज
- **कोर्स की रूपरेखा**: अध्याय 3 और 6 में नए पाठों के संदर्भ शामिल करने के लिए अपडेट किया गया

#### बदला गया
- **सीखने की प्रगति**: पूरे कोर्स में सुरक्षा और मॉनिटरिंग का बेहतर एकीकरण
- **दस्तावेज़ गुणवत्ता**: एकसमान A-ग्रेड मानक (95-97%) नए पाठों में
- **प्रोडक्शन पैटर्न**: एंटरप्राइज़ परिनियोजनों के लिए आरंभ से अंत तक संपूर्ण कवरेज

#### बेहतर बनाया गया
- **डेवलपर अनुभव**: विकास से प्रोडक्शन मॉनिटरिंग तक का स्पष्ट मार्ग
- **सुरक्षा मानक**: प्रमाणीकरण और सीक्रेट प्रबंधन के पेशेवर पैटर्न
- **अवलोकनीयता**: AZD के साथ Application Insights का संपूर्ण एकीकरण
- **AI वर्कलोड**: Microsoft Foundry Models और मल्टी-एजेंट प्रणालियों के लिए विशिष्ट मॉनिटरिंग

#### सत्यापित
- ✅ सभी पाठों में पूरा और कार्यशील कोड शामिल है (सिर्फ़ अंश नहीं)
- ✅ दृश्य रूप से सीखने के लिए Mermaid आरेख (3 पाठों में कुल 19)
- ✅ सत्यापन चरणों वाले व्यावहारिक अभ्यास (कुल 9)
- ✅ प्रोडक्शन-तैयार Bicep टेम्पलेट, जिन्हें इनके ज़रिए परिनियोजित किया जा सकता है `azd up`
- ✅ लागत विश्लेषण और अनुकूलन रणनीतियाँ
- ✅ समस्या-निवारण गाइड और सर्वोत्तम प्रक्रियाएँ
- ✅ सत्यापन कमांड वाले ज्ञान-जाँच बिंदु

#### दस्तावेज़ ग्रेडिंग परिणाम
- **docs/pre-deployment/application-insights.md**: - व्यापक मॉनिटरिंग गाइड
- **docs/getting-started/authsecurity.md**: - पेशेवर सुरक्षा पैटर्न
- **docs/pre-deployment/coordination-patterns.md**: - उन्नत मल्टी-एजेंट आर्किटेक्चर
- **कुल नई सामग्री**: - लगातार उच्च-गुणवत्ता के मानक

#### तकनीकी कार्यान्वयन
- **Application Insights**: Log Analytics + कस्टम टेलीमेट्री + वितरित ट्रेसिंग
- **प्रमाणीकरण**: Managed Identity + Key Vault + RBAC पैटर्न
- **मल्टी-एजेंट**: Service Bus + Cosmos DB + Container Apps + ऑर्केस्ट्रेशन
- **निगरानी**: लाइव मेट्रिक्स + Kusto क्वेरी + अलर्ट + डैशबोर्ड
- **लागत प्रबंधन**: सैंपलिंग रणनीतियाँ, रिटेंशन नीतियाँ, बजट नियंत्रण

### [v3.7.0] - 2025-11-19

#### दस्तावेज़ीकरण गुणवत्ता में सुधार और Microsoft Foundry Models का नया उदाहरण
**यह संस्करण रिपॉज़िटरी में दस्तावेज़ीकरण की गुणवत्ता बेहतर करता है और gpt-4.1 चैट इंटरफ़ेस के साथ Microsoft Foundry Models परिनियोजन का एक संपूर्ण उदाहरण जोड़ता है.**

#### जोड़ा गया
- **🤖 Microsoft Foundry Models चैट उदाहरण**: में कार्यशील कार्यान्वयन के साथ gpt-4.1 का संपूर्ण परिनियोजन `examples/azure-openai-chat/`:
  - Microsoft Foundry Models का संपूर्ण इन्फ्रास्ट्रक्चर (gpt-4.1 मॉडल परिनियोजन)
  - वार्तालाप इतिहास वाला Python कमांड-लाइन चैट इंटरफ़ेस
  - API कुंजी को सुरक्षित रूप से संग्रहीत करने के लिए Key Vault एकीकरण
  - टोकन उपयोग ट्रैकिंग और लागत का अनुमान
  - दर सीमित करना और त्रुटि प्रबंधन
  - 35-45 मिनट की परिनियोजन मार्गदर्शिका वाली विस्तृत README
  - प्रोडक्शन के लिए तैयार 11 फ़ाइलें (Bicep टेम्पलेट, Python ऐप, कॉन्फ़िगरेशन)
- **📚 दस्तावेज़ीकरण अभ्यास**: कॉन्फ़िगरेशन मार्गदर्शिका में व्यावहारिक अभ्यास जोड़े गए:
  - अभ्यास 1: मल्टी-एनवायरनमेंट कॉन्फ़िगरेशन (15 मिनट)
  - अभ्यास 2: सीक्रेट प्रबंधन का अभ्यास (10 मिनट)
  - स्पष्ट सफलता मानदंड और सत्यापन चरण
- **✅ परिनियोजन सत्यापन**: परिनियोजन मार्गदर्शिका में सत्यापन अनुभाग जोड़ा गया:
  - हेल्थ चेक प्रक्रियाएँ
  - सफलता मानदंड की चेकलिस्ट
  - सभी परिनियोजन कमांड के अपेक्षित आउटपुट
  - समस्या निवारण के लिए त्वरित संदर्भ

#### बेहतर बनाए गए
- **उदाहरण/README.md**: A-ग्रेड गुणवत्ता तक बेहतर किया गया (93%):
  - सभी प्रासंगिक अनुभागों में azure-openai-chat जोड़ा गया
  - स्थानीय उदाहरणों की संख्या 3 से बदलकर 4 की गई
  - AI एप्लिकेशन उदाहरण तालिका में जोड़ा गया
  - मध्यवर्ती उपयोगकर्ताओं के लिए त्वरित शुरुआत में शामिल किया गया
  - Microsoft Foundry टेम्पलेट अनुभाग में जोड़ा गया
  - तुलना मैट्रिक्स और प्रौद्योगिकी खोज अनुभाग अपडेट किए गए
- **दस्तावेज़ीकरण की गुणवत्ता**: B+ में सुधार (87%) → A- (92%) docs फ़ोल्डर में:
  - महत्वपूर्ण कमांड उदाहरणों में अपेक्षित आउटपुट जोड़े गए
  - कॉन्फ़िगरेशन बदलावों के लिए सत्यापन चरण शामिल किए गए
  - व्यावहारिक अभ्यासों से सीखने के अनुभव को बेहतर बनाया गया

#### बदला गया
- **सीखने की प्रगति**: मध्यवर्ती शिक्षार्थियों के लिए AI उदाहरणों का बेहतर एकीकरण
- **दस्तावेज़ीकरण संरचना**: स्पष्ट परिणामों वाले अधिक क्रियान्वित किए जा सकने वाले अभ्यास
- **सत्यापन प्रक्रिया**: प्रमुख वर्कफ़्लो में स्पष्ट सफलता मानदंड जोड़े गए

#### बेहतर बनाया गया
- **डेवलपर अनुभव**: Microsoft Foundry Models का परिनियोजन अब 35-45 मिनट में पूरा होता है (जटिल विकल्पों के लिए 60-90 मिनट की तुलना में)
- **लागत की पारदर्शिता**: लागत के स्पष्ट अनुमान ($50-200/महीने) Microsoft Foundry Models उदाहरण के लिए
- **सीखने का मार्ग**: AI डेवलपर के लिए azure-openai-chat के साथ एक स्पष्ट शुरुआती बिंदु
- **दस्तावेज़ीकरण मानक**: अपेक्षित आउटपुट और सत्यापन चरणों में एकरूपता

#### सत्यापित
- ✅ Microsoft Foundry Models का उदाहरण पूरी तरह कार्यशील है, इसमें `azd up`
- ✅ कार्यान्वयन की सभी 11 फ़ाइलों का सिंटैक्स सही है
- ✅ README के निर्देश वास्तविक परिनियोजन अनुभव से मेल खाते हैं
- ✅ 8 से अधिक स्थानों पर दस्तावेज़ीकरण लिंक अपडेट किए गए
- ✅ उदाहरणों की अनुक्रमणिका में 4 स्थानीय उदाहरण सही ढंग से दिखाए गए हैं
- ✅ तालिकाओं में कोई डुप्लिकेट बाहरी लिंक नहीं हैं
- ✅ नेविगेशन के सभी संदर्भ सही हैं

#### तकनीकी कार्यान्वयन
- **Microsoft Foundry Models आर्किटेक्चर**: gpt-4.1 + Key Vault + Container Apps पैटर्न
- **सुरक्षा**: Managed Identity के लिए तैयार, Key Vault में सीक्रेट
- **निगरानी**: Application Insights एकीकरण
- **लागत प्रबंधन**: टोकन ट्रैकिंग और उपयोग अनुकूलन
- **परिनियोजन**: एकल `azd up` पूरा सेटअप करने के लिए कमांड

### [v3.6.0] - 2025-11-19

#### प्रमुख अपडेट: Container App परिनियोजन उदाहरण
**यह संस्करण Azure Developer CLI का उपयोग करते हुए, प्रोडक्शन के लिए तैयार कंटेनर एप्लिकेशन परिनियोजन के विस्तृत उदाहरण प्रस्तुत करता है (AZD)के साथ, जिसमें पूरा दस्तावेज़ीकरण और सीखने के मार्ग में एकीकरण शामिल है.**

#### जोड़ा गया
- **🚀 Container App उदाहरण**: नए स्थानीय उदाहरण `examples/container-app/`:
  - [मास्टर गाइड](examples/container-app/README.md): कंटेनरीकृत परिनियोजन, त्वरित शुरुआत, प्रोडक्शन और उन्नत पैटर्न का संपूर्ण अवलोकन
  - [सरल Flask API](../../examples/container-app/simple-flask-api): स्केल-टू-ज़ीरो, हेल्थ प्रोब, निगरानी और समस्या निवारण वाला शुरुआती लोगों के अनुकूल REST API
  - [माइक्रोसर्विसेज़ आर्किटेक्चर](../../examples/container-app/microservices): प्रोडक्शन के लिए तैयार मल्टी-सर्विस परिनियोजन (API Gateway, Product, Order, User, Notification), एसिंक मैसेजिंग, Service Bus, Cosmos DB, Azure SQL, वितरित ट्रेसिंग, ब्लू-ग्रीन/कैनरी परिनियोजन
- **सर्वोत्तम अभ्यास**: सुरक्षा, निगरानी, लागत अनुकूलन और CI/कंटेनरीकृत वर्कलोड के लिए CD मार्गदर्शन
- **कोड नमूने**: संपूर्ण `azure.yaml`, Bicep टेम्पलेट और बहु-भाषा सेवा कार्यान्वयन (Python, Node.js, C#, Go)
- **परीक्षण और समस्या निवारण**: एंड-टू-एंड परीक्षण परिदृश्य, निगरानी कमांड, समस्या निवारण मार्गदर्शन

#### बदला गया
- **README.md**: "स्थानीय उदाहरण - कंटेनर एप्लिकेशन" के अंतर्गत नए Container App उदाहरणों को दर्शाने और उनके लिंक देने के लिए अपडेट किया गया
- **उदाहरण/README.md**: Container App उदाहरणों को प्रमुखता देने, तुलना मैट्रिक्स में प्रविष्टियाँ जोड़ने और प्रौद्योगिकी/आर्किटेक्चर संदर्भ अपडेट करने के लिए अपडेट किया गया
- **पाठ्यक्रम रूपरेखा और अध्ययन मार्गदर्शिका**: संबंधित अध्यायों में नए Container App उदाहरणों और परिनियोजन पैटर्न का संदर्भ देने के लिए अपडेट किया गया

#### सत्यापित
- ✅ सभी नए उदाहरण `azd up` से परिनियोजित किए जा सकते हैं और सर्वोत्तम अभ्यासों का पालन करते हैं
- ✅ दस्तावेज़ीकरण के क्रॉस-लिंक और नेविगेशन अपडेट किए गए
- ✅ उदाहरण शुरुआती से उन्नत परिदृश्यों को कवर करते हैं, जिनमें प्रोडक्शन माइक्रोसर्विसेज़ भी शामिल हैं

#### टिप्पणियाँ
- **दायरा**: केवल अंग्रेज़ी दस्तावेज़ीकरण और उदाहरण
- **अगले चरण**: भविष्य के संस्करणों में अतिरिक्त उन्नत कंटेनर पैटर्न और CI/CD ऑटोमेशन के साथ विस्तार

### [v3.5.0] - 2025-11-19

#### उत्पाद का पुनर्ब्रांडिंग: Microsoft Foundry
**यह संस्करण Microsoft की आधिकारिक रीब्रांडिंग के अनुरूप, सभी अंग्रेज़ी दस्तावेज़ों में "Microsoft Foundry" से "Microsoft Foundry" तक व्यापक उत्पाद नाम परिवर्तन लागू करता है.**

#### बदला गया
- **🔄 उत्पाद नाम अपडेट**: "Microsoft Foundry" से "Microsoft Foundry" तक संपूर्ण रीब्रांडिंग
  - अंग्रेज़ी दस्तावेज़ों में सभी संदर्भ अपडेट किए गए `docs/` फ़ोल्डर
  - फ़ोल्डर का नाम बदला गया: `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - फ़ाइल का नाम बदला गया: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - 7 दस्तावेज़ीकरण फ़ाइलों में कुल 23 सामग्री संदर्भ अपडेट किए गए

- **📁 फ़ोल्डर संरचना में बदलाव**:
  - `docs/ai-foundry/` का नाम बदलकर `docs/microsoft-foundry/`
  - नई फ़ोल्डर संरचना के अनुसार सभी क्रॉस-रेफ़रेंस अपडेट किए गए
  - सभी दस्तावेज़ों में नेविगेशन लिंक सत्यापित किए गए

- **📄 फ़ाइलों के नाम में बदलाव**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - नई फ़ाइल के नाम का संदर्भ देने के लिए सभी आंतरिक लिंक अपडेट किए गए

#### अपडेट की गई फ़ाइलें
- **अध्याय का दस्तावेज़ीकरण** (7 फ़ाइलें):
  - `docs/microsoft-foundry/ai-model-deployment.md` - 3 नेविगेशन लिंक अपडेट किए गए
  - `docs/microsoft-foundry/ai-workshop-lab.md` - उत्पाद नाम के 4 संदर्भ अपडेट किए गए
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - पहले से Microsoft Foundry का उपयोग कर रहा है (पिछले अपडेट से)
  - `docs/microsoft-foundry/production-ai-practices.md` - 3 संदर्भ अपडेट किए गए (अवलोकन, समुदाय की प्रतिक्रिया, दस्तावेज़ीकरण)
  - `docs/getting-started/azd-basics.md` - 4 क्रॉस-रेफ़रेंस लिंक अपडेट किए गए
  - `docs/getting-started/first-project.md` - अध्याय नेविगेशन के 2 लिंक अपडेट किए गए
  - `docs/getting-started/installation.md` - अगले अध्याय के 2 लिंक अपडेट किए गए
  - `docs/troubleshooting/ai-troubleshooting.md` - 3 संदर्भ अपडेट किए गए (नेविगेशन, Discord समुदाय)
  - `docs/troubleshooting/common-issues.md` - 1 नेविगेशन लिंक अपडेट किया गया
  - `docs/troubleshooting/debugging.md` - 1 नेविगेशन लिंक अपडेट किया गया

- **पाठ्यक्रम संरचना फ़ाइलें** (2 फ़ाइलें):
  - `README.md` - 17 संदर्भ अपडेट किए गए (पाठ्यक्रम अवलोकन, अध्याय शीर्षक, टेम्पलेट अनुभाग, समुदाय के अनुभव)
  - `course-outline.md` - 14 संदर्भ अपडेट किए गए (अवलोकन, सीखने के उद्देश्य, अध्याय संसाधन)

#### सत्यापित
- ✅ अंग्रेज़ी दस्तावेज़ों में "ai-foundry" फ़ोल्डर पथ का कोई शेष संदर्भ नहीं
- ✅ अंग्रेज़ी दस्तावेज़ों में "Microsoft Foundry" उत्पाद नाम का कोई शेष संदर्भ नहीं
- ✅ नई फ़ोल्डर संरचना के साथ सभी नेविगेशन लिंक कार्यशील हैं
- ✅ फ़ाइलों और फ़ोल्डरों के नाम सफलतापूर्वक बदले गए
- ✅ अध्यायों के बीच क्रॉस-रेफ़रेंस सत्यापित किए गए

#### टिप्पणियाँ
- **दायरा**: अंग्रेज़ी दस्तावेज़ों में बदलाव केवल `docs/` फ़ोल्डर पर लागू किए गए
- **अनुवाद**: अनुवाद फ़ोल्डर (`translations/`) इस संस्करण में अपडेट नहीं किए गए
- **वर्कशॉप**: वर्कशॉप सामग्री (`workshop/`) इस संस्करण में अपडेट नहीं की गई
- **उदाहरण**: उदाहरण फ़ाइलों में अब भी पुराने नामों का संदर्भ हो सकता है (भविष्य के अपडेट में इसे ठीक किया जाएगा)
- **बाहरी लिंक**: बाहरी URL और GitHub रिपॉज़िटरी संदर्भ अपरिवर्तित हैं

#### योगदानकर्ताओं के लिए माइग्रेशन गाइड
यदि आपकी स्थानीय शाखाओं या दस्तावेज़ों में पुरानी संरचना का संदर्भ है:
1. फ़ोल्डर संदर्भ अपडेट करें: `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. फ़ाइल संदर्भ अपडेट करें: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. उत्पाद नाम बदलें: "Microsoft Foundry" → "Microsoft Foundry"
4. सत्यापित करें कि सभी आंतरिक दस्तावेज़ीकरण लिंक अब भी काम करते हैं

---

### [v3.4.0] - 2025-10-24

#### इन्फ्रास्ट्रक्चर पूर्वावलोकन और सत्यापन में सुधार
**यह संस्करण Azure Developer CLI की नई पूर्वावलोकन सुविधा के लिए व्यापक समर्थन देता है और वर्कशॉप के उपयोगकर्ता अनुभव को बेहतर बनाता है.**

#### जोड़ा गया
- **🧪 azd provision --preview सुविधा का दस्तावेज़ीकरण**: नई इन्फ्रास्ट्रक्चर पूर्वावलोकन क्षमता का व्यापक विवरण
  - चीट शीट में कमांड संदर्भ और उपयोग के उदाहरण
  - उपयोग के मामलों और लाभों सहित प्रोविज़निंग गाइड में विस्तृत एकीकरण
  - अधिक सुरक्षित परिनियोजन सत्यापन के लिए प्री-फ्लाइट जाँच का एकीकरण
  - सुरक्षा-प्रथम परिनियोजन प्रथाओं के साथ आरंभ करने की मार्गदर्शिका अपडेट की गई
- **🚧 वर्कशॉप स्थिति बैनर**: वर्कशॉप की विकास स्थिति बताने वाला पेशेवर HTML बैनर
  - स्पष्ट उपयोगकर्ता संचार के लिए निर्माण संकेतकों वाला ग्रेडिएंट डिज़ाइन
  - पारदर्शिता के लिए पिछली बार अपडेट किए जाने का टाइमस्टैम्प
  - सभी प्रकार के उपकरणों के लिए मोबाइल-अनुकूल डिज़ाइन

#### बेहतर बनाया गया
- **इन्फ्रास्ट्रक्चर सुरक्षा**: परिनियोजन दस्तावेज़ीकरण में पूर्वावलोकन कार्यक्षमता एकीकृत की गई
- **परिनियोजन-पूर्व सत्यापन**: स्वचालित स्क्रिप्ट में अब इन्फ्रास्ट्रक्चर पूर्वावलोकन परीक्षण शामिल हैं
- **डेवलपर वर्कफ़्लो**: सर्वोत्तम अभ्यास के तौर पर पूर्वावलोकन शामिल करने के लिए कमांड क्रम अपडेट किए गए
- **वर्कशॉप अनुभव**: सामग्री की विकास स्थिति के बारे में उपयोगकर्ताओं के लिए स्पष्ट अपेक्षाएँ निर्धारित की गईं

#### बदला गया
- **परिनियोजन के सर्वोत्तम अभ्यास**: अब पूर्वावलोकन-प्रथम वर्कफ़्लो की अनुशंसा की जाती है
- **दस्तावेज़ीकरण प्रवाह**: सीखने की प्रक्रिया में इन्फ्रास्ट्रक्चर सत्यापन को पहले शामिल किया गया
- **वर्कशॉप प्रस्तुति**: विकास की स्पष्ट समयरेखा के साथ पेशेवर स्थिति-संचार

#### बेहतर बनाया गया
- **सुरक्षा-प्रथम दृष्टिकोण**: अब परिनियोजन से पहले इन्फ्रास्ट्रक्चर बदलावों का सत्यापन किया जा सकता है
- **टीम सहयोग**: समीक्षा और अनुमोदन के लिए पूर्वावलोकन परिणाम साझा किए जा सकते हैं
- **लागत की जानकारी**: प्रोविज़निंग से पहले संसाधनों की लागत की बेहतर समझ
- **जोखिम न्यूनीकरण**: पहले से सत्यापन के ज़रिए परिनियोजन विफलताओं में कमी

#### तकनीकी कार्यान्वयन
- **बहु-दस्तावेज़ एकीकरण**: 4 प्रमुख फ़ाइलों में पूर्वावलोकन सुविधा का दस्तावेज़ीकरण
- **कमांड पैटर्न**: पूरे दस्तावेज़ीकरण में एकसमान सिंटैक्स और उदाहरण
- **सर्वोत्तम अभ्यास एकीकरण**: सत्यापन वर्कफ़्लो और स्क्रिप्ट में पूर्वावलोकन शामिल
- **दृश्य संकेतक**: आसानी से खोजने के लिए स्पष्ट NEW सुविधा चिह्न

#### वर्कशॉप इन्फ्रास्ट्रक्चर
- **स्थिति संचार**: ग्रेडिएंट शैली वाला पेशेवर HTML बैनर
- **उपयोगकर्ता अनुभव**: विकास की स्पष्ट स्थिति से भ्रम नहीं होता
- **पेशेवर प्रस्तुति**: अपेक्षाएँ स्पष्ट करते हुए रिपॉज़िटरी की विश्वसनीयता बनाए रखता है
- **समयरेखा की पारदर्शिता**: जवाबदेही के लिए अक्टूबर 2025 का पिछली बार अपडेट किया गया टाइमस्टैम्प

### [v3.3.0] - 2025-09-24

#### बेहतर वर्कशॉप सामग्री और संवादात्मक सीखने का अनुभव
**यह संस्करण ब्राउज़र-आधारित संवादात्मक मार्गदर्शिकाओं और व्यवस्थित सीखने के मार्गों के साथ व्यापक वर्कशॉप सामग्री प्रस्तुत करता है.**

#### जोड़ा गया
- **🎥 संवादात्मक वर्कशॉप गाइड**: MkDocs पूर्वावलोकन क्षमता वाला ब्राउज़र-आधारित वर्कशॉप अनुभव
- **📝 व्यवस्थित वर्कशॉप निर्देश**: खोज से अनुकूलन तक 7 चरणों वाला निर्देशित सीखने का मार्ग
  - 0-परिचय: वर्कशॉप का अवलोकन और सेटअप
  - 1-AI-टेम्पलेट-चुनें: टेम्पलेट खोजने और चुनने की प्रक्रिया
  - 2-AI-टेम्पलेट-सत्यापित-करें: परिनियोजन और सत्यापन प्रक्रियाएँ
  - 3-AI-टेम्पलेट-को-समझें: टेम्पलेट आर्किटेक्चर को समझना
  - 4-AI-टेम्पलेट-कॉन्फ़िगर-करें: कॉन्फ़िगरेशन और अनुकूलन
  - 5-AI-टेम्पलेट-अनुकूलित-करें: उन्नत संशोधन और पुनरावृत्तियाँ
  - 6-इन्फ्रास्ट्रक्चर-हटाएँ: सफ़ाई और संसाधन प्रबंधन
  - 7-समापन: सारांश और अगले चरण
- **🛠️ वर्कशॉप टूलिंग**: सीखने के बेहतर अनुभव के लिए Material थीम वाला MkDocs कॉन्फ़िगरेशन
- **🎯 व्यावहारिक सीखने का मार्ग**: 3-चरणीय पद्धति (खोज → परिनियोजन → अनुकूलन)
- **📱 GitHub Codespaces एकीकरण**: डेवलपमेंट एनवायरनमेंट का सहज सेटअप

#### बेहतर बनाया गया
- **AI वर्कशॉप लैब**: 2-3 घंटे के व्यापक, व्यवस्थित सीखने के अनुभव के साथ विस्तारित
- **वर्कशॉप दस्तावेज़ीकरण**: नेविगेशन और दृश्य सहायक सामग्री के साथ पेशेवर प्रस्तुति
- **सीखने की प्रगति**: टेम्पलेट चयन से प्रोडक्शन परिनियोजन तक स्पष्ट चरण-दर-चरण मार्गदर्शन
- **डेवलपर अनुभव**: डेवलपमेंट वर्कफ़्लो को सुव्यवस्थित करने के लिए एकीकृत टूलिंग

#### बेहतर बनाया गया
- **सुगम्यता**: खोज, कॉपी सुविधा और थीम टॉगल वाला ब्राउज़र-आधारित इंटरफ़ेस
- **स्व-गति से सीखना**: विभिन्न सीखने की गति के अनुकूल लचीली वर्कशॉप संरचना
- **व्यावहारिक अनुप्रयोग**: वास्तविक दुनिया के AI टेम्पलेट परिनियोजन परिदृश्य
- **समुदाय एकीकरण**: वर्कशॉप समर्थन और सहयोग के लिए Discord एकीकरण

#### वर्कशॉप सुविधाएँ
- **अंतर्निहित खोज**: कीवर्ड और पाठ का त्वरित पता लगाएँ
- **कोड ब्लॉक कॉपी करें**: सभी कोड उदाहरणों को माउस ले जाकर कॉपी करने की सुविधा
- **थीम टॉगल**: डार्क/विभिन्न प्राथमिकताओं के लिए लाइट मोड समर्थन
- **दृश्य सामग्री**: बेहतर समझ के लिए स्क्रीनशॉट और आरेख
- **सहायता एकीकरण**: समुदाय की सहायता के लिए सीधे Discord तक पहुँच

### [v3.2.0] - 2025-09-17

#### बड़ा नेविगेशन पुनर्गठन और अध्याय-आधारित शिक्षण प्रणाली
**इस संस्करण में पूरे रिपॉज़िटरी में बेहतर नेविगेशन के साथ एक व्यापक अध्याय-आधारित शिक्षण संरचना प्रस्तुत की गई है.**

#### जोड़ा गया
- **📚 अध्याय-आधारित शिक्षण प्रणाली**: पूरे पाठ्यक्रम को 8 क्रमिक शिक्षण अध्यायों में पुनर्गठित किया गया
  - अध्याय 1: आधार और त्वरित शुरुआत (⭐ - 30-45 मिनट)
  - अध्याय 2: AI-प्रथम विकास (⭐⭐ - 1-2 घंटे)
  - अध्याय 3: कॉन्फ़िगरेशन और प्रमाणीकरण (⭐⭐ - 45-60 मिनट)
  - अध्याय 4: कोड के रूप में इन्फ्रास्ट्रक्चर और परिनियोजन (⭐⭐⭐ - 1-1.5 घंटे)
  - अध्याय 5: मल्टी-एजेंट AI समाधान (⭐⭐⭐⭐ - 2-3 घंटे)
  - अध्याय 6: परिनियोजन-पूर्व सत्यापन और योजना (⭐⭐ - 1 घंटा)
  - अध्याय 7: समस्या निवारण और डीबगिंग (⭐⭐ - 1-1.5 घंटे)
  - अध्याय 8: प्रोडक्शन और एंटरप्राइज़ पैटर्न (⭐⭐⭐⭐ - 2-3 घंटे)
- **📚 व्यापक नेविगेशन प्रणाली**: सभी दस्तावेज़ों में एकसमान नेविगेशन हेडर और फ़ुटर
- **🎯 प्रगति ट्रैकिंग**: पाठ्यक्रम पूरा करने की चेकलिस्ट और शिक्षण सत्यापन प्रणाली
- **🗺शिक्षण पथ मार्गदर्शन**: विभिन्न अनुभव स्तरों और लक्ष्यों के लिए स्पष्ट प्रवेश बिंदु
- **🔗 क्रॉस-रेफ़रेंस नेविगेशन**: संबंधित अध्याय और पूर्वापेक्षाएँ स्पष्ट रूप से लिंक की गईं

#### बेहतर बनाया गया
- **README संरचना**: अध्याय-आधारित संगठन के साथ एक सुव्यवस्थित शिक्षण मंच में रूपांतरित
- **दस्तावेज़ नेविगेशन**: अब प्रत्येक पृष्ठ में अध्याय का संदर्भ और प्रगति मार्गदर्शन शामिल है
- **टेम्पलेट संगठन**: उदाहरणों और टेम्पलेटों को उपयुक्त शिक्षण अध्यायों से जोड़ा गया
- **संसाधन एकीकरण**: चीट शीट, FAQ और अध्ययन मार्गदर्शिकाएँ संबंधित अध्यायों से जोड़ी गईं
- **कार्यशाला एकीकरण**: व्यावहारिक लैब को कई अध्यायों के शिक्षण उद्देश्यों से जोड़ा गया

#### बदला गया
- **शिक्षण प्रगति**: रेखीय दस्तावेज़ों से लचीले अध्याय-आधारित शिक्षण की ओर बढ़े
- **कॉन्फ़िगरेशन का स्थान**: बेहतर शिक्षण प्रवाह के लिए कॉन्फ़िगरेशन गाइड को अध्याय 3 के रूप में रखा गया
- **AI सामग्री एकीकरण**: पूरी शिक्षण यात्रा में AI-विशिष्ट सामग्री का बेहतर एकीकरण
- **प्रोडक्शन सामग्री**: एंटरप्राइज़ शिक्षार्थियों के लिए उन्नत पैटर्न को अध्याय 8 में समेकित किया गया

#### बेहतर बनाया गया
- **उपयोगकर्ता अनुभव**: स्पष्ट नेविगेशन ब्रेडक्रंब और अध्याय प्रगति संकेतक
- **सुगम्यता**: पाठ्यक्रम में आसानी से आगे बढ़ने के लिए एकसमान नेविगेशन पैटर्न
- **पेशेवर प्रस्तुति**: शैक्षणिक और कॉर्पोरेट प्रशिक्षण के लिए उपयुक्त विश्वविद्यालय-शैली की पाठ्यक्रम संरचना
- **शिक्षण दक्षता**: बेहतर संगठन से प्रासंगिक सामग्री खोजने में लगने वाला समय कम हुआ

#### तकनीकी कार्यान्वयन
- **नेविगेशन हेडर**: 40+ दस्तावेज़ फ़ाइलों में मानकीकृत अध्याय नेविगेशन
- **फ़ुटर नेविगेशन**: एकसमान प्रगति मार्गदर्शन और अध्याय पूर्णता संकेतक
- **क्रॉस-लिंकिंग**: संबंधित अवधारणाओं को जोड़ने वाली व्यापक आंतरिक लिंक प्रणाली
- **अध्याय मैपिंग**: टेम्पलेट और उदाहरण स्पष्ट रूप से शिक्षण उद्देश्यों से जुड़े

#### अध्ययन मार्गदर्शिका में सुधार
- **📚 व्यापक शिक्षण उद्देश्य**: 8-अध्याय प्रणाली के अनुरूप अध्ययन मार्गदर्शिका का पुनर्गठन
- **🎯 अध्याय-आधारित मूल्यांकन**: प्रत्येक अध्याय में विशिष्ट शिक्षण उद्देश्य और व्यावहारिक अभ्यास शामिल हैं
- **📋 प्रगति ट्रैकिंग**: मापने योग्य परिणामों और पूर्णता चेकलिस्ट के साथ साप्ताहिक शिक्षण कार्यक्रम
- **❓ मूल्यांकन प्रश्न**: पेशेवर परिणामों के साथ प्रत्येक अध्याय के लिए ज्ञान सत्यापन प्रश्न
- **🛠व्यावहारिक अभ्यास**: वास्तविक परिनियोजन परिदृश्यों और समस्या निवारण वाली व्यावहारिक गतिविधियाँ
- **📊 कौशल प्रगति**: करियर विकास पर ध्यान देते हुए बुनियादी अवधारणाओं से एंटरप्राइज़ पैटर्न तक स्पष्ट प्रगति
- **🎓 प्रमाणन ढाँचा**: पेशेवर विकास के परिणाम और समुदाय में पहचान की प्रणाली
- **⏱समय-सीमा प्रबंधन**: मील के पत्थर के सत्यापन सहित सुव्यवस्थित 10-सप्ताह की शिक्षण योजना

### [v3.1.0] - 2025-09-17

#### बेहतर मल्टी-एजेंट AI समाधान
**यह संस्करण बेहतर एजेंट नामकरण और उन्नत दस्तावेज़ीकरण के साथ मल्टी-एजेंट रिटेल समाधान में सुधार करता है.**

#### बदला गया
- **मल्टी-एजेंट शब्दावली**: बेहतर स्पष्टता के लिए पूरे रिटेल मल्टी-एजेंट समाधान में "Cora agent" को "Customer agent" से बदला गया
- **एजेंट आर्किटेक्चर**: एकसमान "Customer agent" नामकरण के लिए सभी दस्तावेज़ों, ARM टेम्पलेटों और कोड उदाहरणों को अपडेट किया गया
- **कॉन्फ़िगरेशन उदाहरण**: अपडेट किए गए नामकरण नियमों के साथ एजेंट कॉन्फ़िगरेशन पैटर्न को आधुनिक बनाया गया
- **दस्तावेज़ीकरण में एकरूपता**: सुनिश्चित किया गया कि सभी संदर्भों में पेशेवर और वर्णनात्मक एजेंट नाम हों

#### बेहतर बनाया गया
- **ARM टेम्पलेट पैकेज**: Customer agent संदर्भों के साथ retail-multiagent-arm-template अपडेट किया गया
- **आर्किटेक्चर आरेख**: अपडेट किए गए एजेंट नामकरण के साथ Mermaid आरेखों को नया रूप दिया गया
- **कोड उदाहरण**: Python क्लास और कार्यान्वयन उदाहरण अब CustomerAgent नामकरण का उपयोग करते हैं
- **पर्यावरण चर**: सभी परिनियोजन स्क्रिप्ट को उपयोग करने के लिए अपडेट किया गया CUSTOMER_AGENT_NAME नियम

#### बेहतर बनाया गया
- **डेवलपर अनुभव**: दस्तावेज़ों में एजेंट की भूमिकाएँ और ज़िम्मेदारियाँ अधिक स्पष्ट
- **प्रोडक्शन तत्परता**: एंटरप्राइज़ नामकरण नियमों के साथ बेहतर तालमेल
- **शिक्षण सामग्री**: शैक्षिक उद्देश्यों के लिए अधिक सहज एजेंट नामकरण
- **टेम्पलेट उपयोगिता**: एजेंट के कार्यों और परिनियोजन पैटर्न को समझना सरल बनाया गया

#### तकनीकी विवरण
- CustomerAgent संदर्भों के साथ Mermaid आर्किटेक्चर आरेख अपडेट किए गए
- Python उदाहरणों में CoraAgent क्लास नामों को CustomerAgent से बदला गया
- "customer" एजेंट प्रकार का उपयोग करने के लिए ARM टेम्पलेट JSON कॉन्फ़िगरेशन संशोधित किए गए
- पर्यावरण चर को CORA से अपडेट किया गया_AGENT_* से CUSTOMER_AGENT_* पैटर्न
- सभी परिनियोजन कमांड और कंटेनर कॉन्फ़िगरेशन को नया रूप दिया गया

### [v3.0.0] - 2025-09-12

#### बड़े बदलाव - AI डेवलपर पर ध्यान और Microsoft Foundry एकीकरण
**यह संस्करण Microsoft Foundry एकीकरण के साथ रिपॉज़िटरी को AI-केंद्रित व्यापक शिक्षण संसाधन में बदलता है.**

#### जोड़ा गया
- **🤖 AI-प्रथम शिक्षण पथ**: AI डेवलपरों और इंजीनियरों को प्राथमिकता देते हुए पूर्ण पुनर्गठन
- **Microsoft Foundry एकीकरण गाइड**: AZD को Microsoft Foundry सेवाओं से जोड़ने के लिए व्यापक दस्तावेज़ीकरण
- **AI मॉडल परिनियोजन पैटर्न**: मॉडल चयन, कॉन्फ़िगरेशन और प्रोडक्शन परिनियोजन रणनीतियों की विस्तृत मार्गदर्शिका
- **AI कार्यशाला लैब**: AI एप्लिकेशन को AZD-परिनियोजन योग्य समाधान में बदलने के लिए 2-3 घंटे की व्यावहारिक कार्यशाला
- **प्रोडक्शन AI के सर्वोत्तम तरीके**: AI वर्कलोड को स्केल करने, मॉनिटर करने और सुरक्षित करने के लिए एंटरप्राइज़-तैयार पैटर्न
- **AI-विशिष्ट समस्या निवारण गाइड**: Microsoft Foundry Models, Cognitive Services और AI परिनियोजन समस्याओं के लिए व्यापक समस्या निवारण
- **AI टेम्पलेट गैलरी**: जटिलता रेटिंग के साथ Microsoft Foundry टेम्पलेटों का चुनिंदा संग्रह
- **कार्यशाला सामग्री**: व्यावहारिक लैब और संदर्भ सामग्री सहित संपूर्ण कार्यशाला संरचना

#### बेहतर बनाया गया
- **README संरचना**: Microsoft Foundry Discord से मिले 45% सामुदायिक रुचि डेटा के आधार पर AI डेवलपरों पर केंद्रित
- **शिक्षण पथ**: विद्यार्थियों और DevOps इंजीनियरों के पारंपरिक पथों के साथ AI डेवलपरों के लिए समर्पित यात्रा
- **टेम्पलेट सुझाव**: azure-search-openai-demo, contoso-chat और openai-chat-app-quickstart सहित चुनिंदा AI टेम्पलेट
- **समुदाय एकीकरण**: AI-विशिष्ट चैनलों और चर्चाओं के साथ बेहतर Discord समुदाय सहायता

#### सुरक्षा और प्रोडक्शन पर ध्यान
- **मैनेज्ड आइडेंटिटी पैटर्न**: AI-विशिष्ट प्रमाणीकरण और सुरक्षा कॉन्फ़िगरेशन
- **लागत अनुकूलन**: AI वर्कलोड के लिए टोकन उपयोग ट्रैकिंग और बजट नियंत्रण
- **मल्टी-रीजन परिनियोजन**: वैश्विक AI एप्लिकेशन परिनियोजन की रणनीतियाँ
- **प्रदर्शन मॉनिटरिंग**: AI-विशिष्ट मेट्रिक्स और Application Insights एकीकरण

#### दस्तावेज़ीकरण गुणवत्ता
- **रेखीय पाठ्यक्रम संरचना**: शुरुआती से उन्नत AI परिनियोजन पैटर्न तक तार्किक प्रगति
- **सत्यापित URL**: सभी बाहरी रिपॉज़िटरी लिंक सत्यापित और सुलभ
- **संपूर्ण संदर्भ**: सभी आंतरिक दस्तावेज़ लिंक सत्यापित और कार्यशील
- **प्रोडक्शन के लिए तैयार**: वास्तविक उदाहरणों के साथ एंटरप्राइज़ परिनियोजन पैटर्न

### [v2.0.0] - 2025-09-09

#### बड़े बदलाव - रिपॉज़िटरी का पुनर्गठन और पेशेवर सुधार
**यह संस्करण रिपॉज़िटरी संरचना और सामग्री प्रस्तुति के महत्वपूर्ण बदलाव को दर्शाता है.**

#### जोड़ा गया
- **सुव्यवस्थित शिक्षण ढाँचा**: अब सभी दस्तावेज़ पृष्ठों में परिचय, शिक्षण लक्ष्य और शिक्षण परिणाम अनुभाग शामिल हैं
- **नेविगेशन प्रणाली**: पिछले/निर्देशित शिक्षण प्रगति के लिए सभी दस्तावेज़ों में अगले पाठ के लिंक जोड़े गए
- **अध्ययन मार्गदर्शिका**: शिक्षण उद्देश्यों, अभ्यासों और मूल्यांकन सामग्री सहित व्यापक study-guide.md
- **पेशेवर प्रस्तुति**: बेहतर सुगम्यता और पेशेवर रूप के लिए सभी इमोजी आइकन हटाए गए
- **बेहतर सामग्री संरचना**: शिक्षण सामग्री के संगठन और प्रवाह में सुधार

#### बदला गया
- **दस्तावेज़ प्रारूप**: शिक्षण-केंद्रित एकसमान संरचना के साथ सभी दस्तावेज़ मानकीकृत किए गए
- **नेविगेशन प्रवाह**: सभी शिक्षण सामग्रियों में तार्किक प्रगति लागू की गई
- **सामग्री प्रस्तुति**: सजावटी तत्वों की जगह स्पष्ट और पेशेवर फ़ॉर्मैटिंग अपनाई गई
- **लिंक संरचना**: नई नेविगेशन प्रणाली को समर्थन देने के लिए सभी आंतरिक लिंक अपडेट किए गए

#### बेहतर बनाया गया
- **सुगम्यता**: स्क्रीन रीडर के साथ बेहतर संगतता के लिए इमोजी पर निर्भरता हटाई गई
- **पेशेवर रूप**: एंटरप्राइज़ शिक्षण के लिए उपयुक्त स्वच्छ, अकादमिक-शैली की प्रस्तुति
- **शिक्षण अनुभव**: प्रत्येक पाठ के स्पष्ट उद्देश्यों और परिणामों वाला सुव्यवस्थित तरीका
- **सामग्री संगठन**: संबंधित विषयों के बीच बेहतर तार्किक प्रवाह और जुड़ाव

### [v1.0.0] - 2025-09-09

#### प्रारंभिक रिलीज़ - व्यापक AZD शिक्षण रिपॉज़िटरी

#### जोड़ा गया
- **मुख्य दस्तावेज़ संरचना**
  - शुरुआत करने की संपूर्ण गाइड शृंखला
  - व्यापक परिनियोजन और प्रोविज़निंग दस्तावेज़ीकरण
  - विस्तृत समस्या निवारण संसाधन और डीबगिंग गाइड
  - परिनियोजन-पूर्व सत्यापन टूल और प्रक्रियाएँ

- **शुरुआत मॉड्यूल**
  - AZD की बुनियाद: मुख्य अवधारणाएँ और शब्दावली
  - इंस्टॉलेशन गाइड: प्लेटफ़ॉर्म-विशिष्ट सेटअप निर्देश
  - कॉन्फ़िगरेशन गाइड: वातावरण सेटअप और प्रमाणीकरण
  - पहले प्रोजेक्ट का ट्यूटोरियल: चरण-दर-चरण व्यावहारिक शिक्षण

- **परिनियोजन और प्रोविज़निंग मॉड्यूल**
  - परिनियोजन गाइड: संपूर्ण वर्कफ़्लो दस्तावेज़ीकरण
  - प्रोविज़निंग गाइड: Bicep के साथ कोड के रूप में इन्फ्रास्ट्रक्चर
  - प्रोडक्शन परिनियोजन के सर्वोत्तम तरीके
  - मल्टी-सर्विस आर्किटेक्चर पैटर्न

- **परिनियोजन-पूर्व सत्यापन मॉड्यूल**
  - क्षमता योजना: Azure संसाधनों की उपलब्धता का सत्यापन
  - SKU चयन: सेवा स्तरों के लिए व्यापक मार्गदर्शन
  - प्री-फ़्लाइट जाँच: स्वचालित सत्यापन स्क्रिप्ट (PowerShell और Bash)
  - लागत अनुमान और बजट योजना टूल

- **समस्या निवारण मॉड्यूल**
  - सामान्य समस्याएँ: अक्सर आने वाली समस्याएँ और उनके समाधान
  - डीबगिंग गाइड: व्यवस्थित समस्या निवारण विधियाँ
  - उन्नत निदान तकनीकें और टूल
  - प्रदर्शन मॉनिटरिंग और अनुकूलन

- **संसाधन और संदर्भ**
  - कमांड चीट शीट: आवश्यक कमांड के लिए त्वरित संदर्भ
  - शब्दावली: व्यापक तकनीकी शब्द और संक्षिप्त नामों की परिभाषाएँ
  - FAQ: सामान्य प्रश्नों के विस्तृत उत्तर
  - बाहरी संसाधनों के लिंक और समुदाय से जुड़ाव

- **उदाहरण और टेम्पलेट**
  - साधारण वेब एप्लिकेशन उदाहरण
  - स्टैटिक वेबसाइट परिनियोजन टेम्पलेट
  - कंटेनर एप्लिकेशन कॉन्फ़िगरेशन
  - डेटाबेस एकीकरण पैटर्न
  - माइक्रोसर्विसेज आर्किटेक्चर उदाहरण
  - सर्वरलेस फ़ंक्शन कार्यान्वयन

#### विशेषताएँ
- **मल्टी-प्लेटफ़ॉर्म समर्थन**: Windows, macOS और Linux के लिए इंस्टॉलेशन और कॉन्फ़िगरेशन गाइड
- **कौशल के कई स्तर**: विद्यार्थियों से लेकर पेशेवर डेवलपरों तक के लिए तैयार सामग्री
- **व्यावहारिकता पर ध्यान**: व्यावहारिक उदाहरण और वास्तविक परिस्थितियाँ
- **व्यापक कवरेज**: बुनियादी अवधारणाओं से उन्नत एंटरप्राइज़ पैटर्न तक
- **सुरक्षा-प्रथम दृष्टिकोण**: पूरी सामग्री में सुरक्षा के सर्वोत्तम तरीके शामिल
- **लागत अनुकूलन**: किफ़ायती परिनियोजन और संसाधन प्रबंधन के लिए मार्गदर्शन

#### दस्तावेज़ीकरण गुणवत्ता
- **विस्तृत कोड उदाहरण**: व्यावहारिक, परीक्षित कोड नमूने
- **चरण-दर-चरण निर्देश**: स्पष्ट और कार्रवाई योग्य मार्गदर्शन
- **व्यापक त्रुटि प्रबंधन**: सामान्य समस्याओं के लिए समस्या निवारण
- **सर्वोत्तम तरीकों का एकीकरण**: उद्योग मानक और अनुशंसाएँ
- **संस्करण संगतता**: नवीनतम Azure सेवाओं और azd सुविधाओं के साथ अद्यतन

## भविष्य के लिए नियोजित सुधार

### संस्करण 3.1.0 (नियोजित)
#### AI प्लेटफ़ॉर्म विस्तार
- **मल्टी-मॉडल समर्थन**: Hugging Face, Azure Machine Learning और कस्टम मॉडल के लिए एकीकरण पैटर्न
- **AI एजेंट फ़्रेमवर्क**: LangChain, Semantic Kernel और AutoGen परिनियोजन के लिए टेम्पलेट
- **उन्नत RAG पैटर्न**: Azure AI Search के अलावा वेक्टर डेटाबेस विकल्प (Pinecone, Weaviate आदि)
- **AI प्रेक्षणीयता**: मॉडल प्रदर्शन, टोकन उपयोग और प्रतिक्रिया गुणवत्ता के लिए बेहतर मॉनिटरिंग

#### डेवलपर अनुभव
- **VS Code एक्सटेंशन**: एकीकृत AZD + Microsoft Foundry विकास अनुभव
- **GitHub Copilot एकीकरण**: AI-सहायता प्राप्त AZD टेम्पलेट निर्माण
- **इंटरैक्टिव ट्यूटोरियल**: AI परिदृश्यों के लिए स्वचालित सत्यापन वाले व्यावहारिक कोडिंग अभ्यास
- **वीडियो सामग्री**: AI परिनियोजन पर केंद्रित, दृश्य माध्यम से सीखने वालों के लिए पूरक वीडियो ट्यूटोरियल

### संस्करण 4.0.0 (नियोजित)
#### एंटरप्राइज़ AI पैटर्न
- **गवर्नेंस ढाँचा**: AI मॉडल गवर्नेंस, अनुपालन और ऑडिट ट्रेल
- **मल्टी-टेनेंट AI**: पृथक AI सेवाओं के साथ कई ग्राहकों को सेवा देने के पैटर्न
- **एज AI परिनियोजन**: Azure IoT Edge और कंटेनर इंस्टेंस के साथ एकीकरण
- **हाइब्रिड क्लाउड AI**: AI वर्कलोड के लिए मल्टी-क्लाउड और हाइब्रिड परिनियोजन पैटर्न

#### उन्नत सुविधाएँ
- **AI पाइपलाइन स्वचालन**: Azure Machine Learning पाइपलाइनों के साथ MLOps एकीकरण
- **उन्नत सुरक्षा**: ज़ीरो-ट्रस्ट पैटर्न, निजी एंडपॉइंट और उन्नत खतरा सुरक्षा
- **प्रदर्शन अनुकूलन**: उच्च थ्रूपुट वाले AI एप्लिकेशन के लिए उन्नत ट्यूनिंग और स्केलिंग रणनीतियाँ
- **वैश्विक वितरण**: AI एप्लिकेशन के लिए कंटेंट डिलीवरी और एज कैशिंग पैटर्न

### संस्करण 3.0.0 (नियोजित) - वर्तमान रिलीज़ ने इसका स्थान ले लिया
#### प्रस्तावित जोड़ - अब v3.0.0 में लागू
- ✅ **AI-केंद्रित सामग्री**: व्यापक Microsoft Foundry एकीकरण (पूरा हुआ)
- ✅ **इंटरैक्टिव ट्यूटोरियल**: व्यावहारिक AI कार्यशाला लैब (पूरा हुआ)
- ✅ **उन्नत सुरक्षा मॉड्यूल**: AI-विशिष्ट सुरक्षा पैटर्न (पूरा हुआ)
- ✅ **प्रदर्शन अनुकूलन**: AI वर्कलोड ट्यूनिंग रणनीतियाँ (पूर्ण)

### संस्करण 2.1.0 (नियोजित) - v3.0.0 में आंशिक रूप से लागू
#### छोटे सुधार - कुछ वर्तमान रिलीज़ में पूर्ण
- ✅ **अतिरिक्त उदाहरण**: AI-केंद्रित परिनियोजन परिदृश्य (पूर्ण)
- ✅ **विस्तारित अक्सर पूछे जाने वाले प्रश्न**: AI-विशिष्ट प्रश्न और समस्या निवारण (पूर्ण)
- **टूल एकीकरण**: IDE और संपादक के बेहतर एकीकरण के लिए मार्गदर्शिकाएँ
- ✅ **निगरानी का विस्तार**: AI-विशिष्ट निगरानी और अलर्ट पैटर्न (पूर्ण)

#### भविष्य की रिलीज़ के लिए अभी नियोजित
- **मोबाइल-अनुकूल दस्तावेज़ीकरण**: मोबाइल पर सीखने के लिए अनुकूलित डिज़ाइन
- **ऑफ़लाइन पहुँच**: डाउनलोड करने योग्य दस्तावेज़ीकरण पैकेज
- **बेहतर IDE एकीकरण**: AZD + AI वर्कफ़्लो के लिए VS Code एक्सटेंशन
- **कम्युनिटी डैशबोर्ड**: रीयल-टाइम कम्युनिटी मेट्रिक्स और योगदान ट्रैकिंग

## चेंजलॉग में योगदान देना

### बदलावों की रिपोर्ट करना
इस रिपॉज़िटरी में योगदान करते समय, कृपया सुनिश्चित करें कि चेंजलॉग प्रविष्टियों में ये शामिल हों:

1. **संस्करण संख्या**: सेमांटिक वर्ज़निंग के अनुसार (major.minor.patch)
2. **तारीख**: YYYY-MM-DD प्रारूप में रिलीज़ या अपडेट की तारीख
3. **श्रेणी**: जोड़ा गया, बदला गया, बहिष्कृत, हटाया गया, ठीक किया गया, सुरक्षा
4. **स्पष्ट विवरण**: बदले गए हिस्से का संक्षिप्त विवरण
5. **प्रभाव का आकलन**: बदलाव मौजूदा उपयोगकर्ताओं को कैसे प्रभावित करते हैं

### बदलावों की श्रेणियाँ

#### जोड़ा गया
- नई सुविधाएँ, दस्तावेज़ीकरण अनुभाग या क्षमताएँ
- नए उदाहरण, टेम्पलेट या सीखने के संसाधन
- अतिरिक्त टूल, स्क्रिप्ट या उपयोगिताएँ

#### बदला गया
- मौजूदा कार्यक्षमता या दस्तावेज़ीकरण में संशोधन
- स्पष्टता या सटीकता बेहतर करने के लिए अपडेट
- सामग्री या संगठन का पुनर्गठन

#### बहिष्कृत
- ऐसी सुविधाएँ या तरीके जिन्हें चरणबद्ध रूप से हटाया जा रहा है
- हटाए जाने के लिए निर्धारित दस्तावेज़ीकरण अनुभाग
- ऐसे तरीके जिनके बेहतर विकल्प उपलब्ध हैं

#### हटाया गया
- ऐसी सुविधाएँ, दस्तावेज़ीकरण या उदाहरण जो अब प्रासंगिक नहीं हैं
- पुरानी जानकारी या बहिष्कृत तरीके
- अनावश्यक या समेकित सामग्री

#### ठीक किया गया
- दस्तावेज़ीकरण या कोड की त्रुटियों में सुधार
- रिपोर्ट की गई समस्याओं का समाधान
- सटीकता या कार्यक्षमता में सुधार

#### सुरक्षा
- सुरक्षा-संबंधी सुधार या समाधान
- सुरक्षा के सर्वोत्तम तरीकों के अपडेट
- सुरक्षा कमज़ोरियों का समाधान

### सेमांटिक वर्ज़निंग दिशानिर्देश

#### मेजर संस्करण (X.0.0)
- ऐसे ब्रेकिंग बदलाव जिनके लिए उपयोगकर्ता को कार्रवाई करनी होगी
- सामग्री या संगठन का महत्वपूर्ण पुनर्गठन
- ऐसे बदलाव जो मूल दृष्टिकोण या कार्यप्रणाली को बदलते हैं

#### माइनर संस्करण (X.Y.0)
- नई सुविधाएँ या सामग्री में बढ़ोतरी
- ऐसे सुधार जो पिछली संगतता बनाए रखते हैं
- अतिरिक्त उदाहरण, टूल या संसाधन

#### पैच संस्करण (X.Y.Z)
- बग सुधार और त्रुटि संशोधन
- मौजूदा सामग्री में छोटे सुधार
- स्पष्टीकरण और छोटे सुधार

## कम्युनिटी की प्रतिक्रिया और सुझाव

इस शिक्षण संसाधन को बेहतर बनाने के लिए हम कम्युनिटी की प्रतिक्रिया का सक्रिय रूप से स्वागत करते हैं:

### प्रतिक्रिया कैसे दें
- **GitHub Issues**: समस्याओं की रिपोर्ट करें या सुधारों के सुझाव दें (AI-विशिष्ट समस्याओं का स्वागत है)
- **Discord चर्चाएँ**: Microsoft Foundry कम्युनिटी के साथ विचार साझा करें और जुड़ें
- **पुल रिक्वेस्ट**: सामग्री में सीधे सुधारों का योगदान दें, विशेष रूप से AI टेम्पलेट और मार्गदर्शिकाएँ
- **Microsoft Foundry Discord**: इसमें भाग लें #AZD + AI चर्चाओं के लिए Azure चैनल
- **कम्युनिटी फ़ोरम**: Azure डेवलपर चर्चाओं में व्यापक रूप से भाग लें

### प्रतिक्रिया की श्रेणियाँ
- **AI सामग्री की सटीकता**: AI सेवा एकीकरण और परिनियोजन संबंधी जानकारी में सुधार
- **सीखने का अनुभव**: AI डेवलपर सीखने की प्रक्रिया को बेहतर बनाने के सुझाव
- **AI सामग्री की कमी**: अतिरिक्त AI टेम्पलेट, पैटर्न या उदाहरणों के अनुरोध
- **सुगम्यता**: विविध सीखने की ज़रूरतों के लिए सुधार
- **AI टूल एकीकरण**: AI विकास वर्कफ़्लो के बेहतर एकीकरण के सुझाव
- **प्रोडक्शन AI पैटर्न**: एंटरप्राइज़ AI परिनियोजन पैटर्न के अनुरोध

### प्रतिक्रिया देने की प्रतिबद्धता
- **समस्या पर प्रतिक्रिया**: रिपोर्ट की गई समस्याओं पर 48 घंटों के भीतर
- **फ़ीचर अनुरोध**: एक सप्ताह के भीतर मूल्यांकन
- **कम्युनिटी के योगदान**: एक सप्ताह के भीतर समीक्षा
- **सुरक्षा समस्याएँ**: शीघ्र प्रतिक्रिया के साथ तत्काल प्राथमिकता

## रखरखाव का शेड्यूल

### नियमित अपडेट
- **मासिक समीक्षाएँ**: सामग्री की सटीकता और लिंक का सत्यापन
- **तिमाही अपडेट**: सामग्री में बड़े इज़ाफ़े और सुधार
- **छमाही समीक्षाएँ**: व्यापक पुनर्गठन और सुधार
- **वार्षिक रिलीज़**: महत्वपूर्ण सुधारों के साथ मेजर संस्करण अपडेट

### निगरानी और गुणवत्ता आश्वासन
- **स्वचालित परीक्षण**: कोड उदाहरणों और लिंक का नियमित सत्यापन
- **कम्युनिटी की प्रतिक्रिया का एकीकरण**: उपयोगकर्ताओं के सुझावों को नियमित रूप से शामिल करना
- **प्रौद्योगिकी अपडेट**: नवीनतम Azure सेवाओं और azd रिलीज़ के अनुरूपता
- **सुगम्यता ऑडिट**: समावेशी डिज़ाइन सिद्धांतों की नियमित समीक्षा

## संस्करण समर्थन नीति

### वर्तमान संस्करण के लिए समर्थन
- **नवीनतम मेजर संस्करण**: नियमित अपडेट के साथ पूर्ण समर्थन
- **पिछला मेजर संस्करण**: 12 महीनों तक सुरक्षा अपडेट और महत्वपूर्ण सुधार
- **पुराने संस्करण**: केवल कम्युनिटी समर्थन, कोई आधिकारिक अपडेट नहीं

### माइग्रेशन मार्गदर्शन
मेजर संस्करण जारी होने पर, हम ये उपलब्ध कराते हैं:
- **माइग्रेशन मार्गदर्शिकाएँ**: चरण-दर-चरण बदलाव के निर्देश
- **संगतता संबंधी टिप्पणियाँ**: ब्रेकिंग बदलावों का विवरण
- **टूल समर्थन**: माइग्रेशन में सहायता के लिए स्क्रिप्ट या उपयोगिताएँ
- **कम्युनिटी समर्थन**: माइग्रेशन से जुड़े प्रश्नों के लिए समर्पित फ़ोरम

---

**नेविगेशन**
- **पिछला पाठ**: [अध्ययन मार्गदर्शिका](resources/study-guide.md)
- **अगला पाठ**: यहाँ लौटें [Main README](README.md)

**अपडेट रहें**: सीखने की सामग्री की नई रिलीज़ और महत्वपूर्ण अपडेट की सूचनाएँ पाने के लिए इस रिपॉज़िटरी को वॉच करें।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->