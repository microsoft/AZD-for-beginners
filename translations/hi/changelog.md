# Changelog - AZD For Beginners

## परिचय

यह changelog, AZD For Beginners रिपॉज़िटरी में हुए सभी उल्लेखनीय बदलावों, अपडेट और सुधारों का दस्तावेज़ है। हम semantic versioning के सिद्धांतों का पालन करते हैं और यह लॉग बनाए रखते हैं, ताकि उपयोगकर्ता समझ सकें कि अलग-अलग संस्करणों के बीच क्या बदला है।

## सीखने के लक्ष्य

इस changelog की समीक्षा करके आप:
- नई सुविधाओं और जोड़ी गई सामग्री के बारे में जानकारी रखेंगे
- मौजूदा दस्तावेज़ों में किए गए सुधारों को समझेंगे
- सटीकता सुनिश्चित करने के लिए बग सुधारों और संशोधनों पर नज़र रखेंगे
- समय के साथ सीखने की सामग्री के विकास को देखेंगे

## सीखने के परिणाम

changelog प्रविष्टियों की समीक्षा के बाद, आप यह कर सकेंगे:
- सीखने के लिए उपलब्ध नई सामग्री और संसाधनों की पहचान करना
- समझना कि किन अनुभागों को अपडेट या बेहतर किया गया है
- सबसे अद्यतन सामग्री के आधार पर अपने सीखने के पथ की योजना बनाना
- भविष्य के सुधारों के लिए प्रतिक्रिया और सुझाव देना

## संस्करण इतिहास

### [v3.25.0] - 2026-11-09

#### Microsoft Foundry एक्सटेंशन 1.0 अब आम तौर पर उपलब्ध है

अब `microsoft.foundry` 1.0 बंडल **लाइव है और आम तौर पर उपलब्ध है**, जैसा कि इसकी घोषणा [5 नवंबर, 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)को की गई थी। अब पाठ आगामी रिलीज़ के बजाय जारी किए गए GA वर्कफ़्लो को सिखाता है। AZD से शुरुआत करें **1.37.0 या उसके बाद के संस्करण** के साथ `azd ext install microsoft.foundry`.

#### इस पाठ्यक्रम अपडेट में उपलब्ध
- अंग्रेज़ी मार्गदर्शन में GA बंडल को डिफ़ॉल्ट इंस्टॉलेशन पथ के रूप में इस्तेमाल किया गया है और इसके सात स्वतंत्र रूप से संस्करणित मुख्य एक्सटेंशन समझाए गए हैं।
- एक [होस्ट किए गए एजेंट का चरण-दर-चरण परिचय](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) में upstream Python Agent Framework Responses API का नमूना, मौजूदा uv, Python 3.13+, नया/मौजूदा प्रोजेक्ट चुनना, मॉडल का दोबारा इस्तेमाल करना और समीक्षा करना शामिल है `azure.yaml`.
- लोकल से क्लाउड तक के वर्कफ़्लो में Agent Inspector परीक्षण, Azure-समर्थित मॉडल कॉल की लागत, रिमोट कोड बिल्ड, डिप्लॉय किए गए इनवोकेशन, क्लाउड ट्रेसिंग, डिप्लॉयमेंट प्रीव्यू, लॉग और डायग्नोस्टिक्स शामिल हैं।
- अलग मूल्यांकन मार्गदर्शन में डेटासेट जनरेट करना और उनकी समीक्षा करना शामिल है/रूब्रिक, नामित मूल्यांकन कॉन्फ़िगर करना, एसेट रजिस्टर करना और परिणामों की जाँच करना। पुराने मूल्यांकन/ऑप्टिमाइज़ेशन निर्देश माइग्रेशन इतिहास का हिस्सा हैं, मौजूदा रिलीज़ का आधार नहीं।
- Foundry CI/CD मार्गदर्शन में रनर एक्सटेंशन इंस्टॉल करना, प्रमाणित डिप्लॉयमेंट, मूल्यांकन एसेट तक/पहुँच और एक स्पष्ट गुणवत्ता गेट शामिल हैं।
- क्लीनअप मार्गदर्शन नए बनाए गए और दोबारा इस्तेमाल किए गए Foundry प्रोजेक्ट में अंतर स्पष्ट करता है। वर्कशॉप का लिंक अलग GA अभ्यास पर जाता है, लेकिन उसके नमूना-विशिष्ट परीक्षणों की जगह नहीं लेता।
- पाठ्यक्रम नेविगेशन, सीखने के उद्देश्य, सेटअप की पूर्वापेक्षाएँ, चीट शीट, FAQ और अध्ययन गाइड GA वर्कफ़्लो के अनुरूप हैं। जनरेट किए गए अनुवादों को मैन्युअल रूप से संपादित नहीं किया जाता।

#### समीक्षा का दायरा
- GA घोषणा, लिंक किए गए Microsoft Learn मार्गदर्शन और upstream नमूना कॉन्फ़िगरेशन पर आधारित। Azure का लाइव प्रावधान, डिप्लॉयमेंट, मॉडल इनवोकेशन या मूल्यांकन नहीं किया गया।
- बंडल का GA होना हर वैकल्पिक सुविधा, स्वतंत्र एक्सटेंशन या SDK के GA होने का संकेत नहीं है, न ही यह उदाहरणों को प्रोडक्शन के लिए प्रमाणित करता है।

### [v3.24.0]- 2026-11-04

#### सुधार किए गए
- अंग्रेज़ी पाठ्यक्रम नेविगेशन, स्थानांतरित पृष्ठों के पथ, अनुपलब्ध एंकर और पुराने बाहरी संदर्भ ठीक किए गए, जिनमें अध्याय 2 का production AI guide से लिंक भी शामिल है।
- प्रकाशित AZD 1.37.2, agents 1.0.0-beta.23 और evaluations 1.0.0-beta.2 के अनुसार मौजूदा मार्गदर्शन की समीक्षा की गई। अलग `azd ai eval` वर्कफ़्लो और ऑप्टिमाइज़ेशन कॉन्फ़िगरेशन माइग्रेशन का दस्तावेज़ीकरण किया गया।
- असमर्थित CLI फ़्लैग, प्रमाणीकरण की सीमाएँ, प्लेनटेक्स्ट वातावरण/में सीक्रेट रखने से जुड़े मार्गदर्शन, इन्फ्रास्ट्रक्चर अपडेट, मॉडल कॉन्फ़िगरेशन और विनाशकारी रिकवरी उदाहरण ठीक किए गए।
- वर्कशॉप को मौजूदा AI Agents नमूने के अनुसार अपडेट किया गया, जिसमें वास्तविक hooks, कॉन्फ़िगरेशन इनपुट, मूल्यांकन परीक्षण, red-teaming के शुरुआती बिंदु और ऑब्ज़र्वेबिलिटी शामिल हैं।
- उदाहरणों में किए गए कार्यान्वयन संबंधी दावों को सुधारा गया और संबंधित एप्लिकेशन/इन्फ्रास्ट्रक्चर/कॉन्फ़िगरेशन की समस्याएँ ठीक की गईं। Retail आर्किटेक्चर सामग्री को पूर्णतः काम करने वाले एप्लिकेशन से स्पष्ट रूप से अलग बताया गया है।
- CodeQL भाषा मैट्रिक्स बहाल किया गया, dev container के लिए समर्थित Node.js 24 चुना गया और सेटअप वैलिडेटर अब विफल वर्शन कमांड की सूचना देते हैं।

#### जोड़ा गया
- केवल-अंग्रेज़ी वाला ऑफ़लाइन लिंक/एंकर चेकर, रिग्रेशन परीक्षण और एक दस्तावेज़ीकरण वर्कफ़्लो, जो वर्कशॉप को strict mode में भी बिल्ड करता है। जनरेट किए गए अनुवाद और अनूदित छवियाँ इसमें शामिल नहीं हैं।

#### सत्यापन का दायरा
- सोर्स, सिंटैक्स, कॉन्फ़िगरेशन, स्थानीय व्यवहार और नेटवर्क लिंक की जाँच से Azure पर लाइव डिप्लॉय करने की क्षमता, कोटा, RBAC, क्षेत्रीय मॉडल उपलब्धता, बिलिंग, सुरक्षा अनुपालन या प्रोडक्शन की तैयारी सिद्ध नहीं होती।
- नीचे दी गई पुरानी प्रविष्टियाँ ऐतिहासिक रिकॉर्ड हैं, मौजूदा कमांड या रिलीज़ निर्देश नहीं।

### [v3.23.0] - 2026-07-13

#### AZD 1.27.1 अपडेट: संस्करण की अद्यतनता
**यह संस्करण पाठ्यक्रम का फिर से सत्यापन करता है `azd` `1.27.1` (जुलाई 2026 की नवीनतम स्थिर रिलीज़) और मौजूदा प्रीव्यू AI एजेंट एक्सटेंशन के अनुसार `azure.ai.agents` `1.0.0-beta.5`ताकि 1.26.0, 1.27.0 और 1.27.1 रिलीज़ के बाद सभी “validated against” बैनर अद्यतन हो जाएँ.**

#### बदले गए
- **✅ सत्यापन का आधार अपडेट किया गया** से `azd 1.25.6` (जून 2026) तक `azd 1.27.1` (जुलाई 2026) रूट README, सभी अध्यायों के README, अध्याय 1 के dev-container पाठ (पिन किए गए संस्करणों के उदाहरणों सहित)अध्याय 4 के custom-templates पाठ, अध्याय 5 के multi-agent पाठ और वर्कशॉप दस्तावेज़ों में
- **🤖 अध्याय 2 का आधार अपडेट किया गया** से `azd 1.23.12` (मार्च 2026) तक `azd 1.27.1` में `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`और `microsoft-foundry-integration.md`सत्यापन नोट की तारीखें 2026-07-13 पर अपडेट की गईं
- **🧩 AI agent एक्सटेंशन को अपग्रेड किया गया** से `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` मौजूदा `1.0.0-beta.5` रिलीज़ तक, अध्याय 2 के README और `agents.md`
- **🧪 वर्कशॉप सत्यापन उदाहरण का** (`azd version` आउटपुट) अपडेट करके `1.27.1`

#### प्रासंगिक azd रिलीज़ के बारे में नोट्स (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** Azure Functions on Flex Consumption के लिए Go समर्थन, `azd config sub-filter` प्रति-टेनेंट सब्सक्रिप्शन फ़िल्टर, स्व-समाहित एक्सटेंशन बंडल (`azd x pack --bundle`)और `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** Azure AI Foundry प्रोजेक्ट के मॉडल/एजेंट सीधे `azure.yaml` (Bicep के बिना/Terraform के बिना init)App Service के लिए कंटेनर डिप्लॉयमेंट समर्थन (`host: appservice` + `language: docker`)सीधे `-s/--source` के लिए `azd extension` कमांड और `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` फ़्लैग `azd extension install`डिप्रिकेट किए गए मॉडल कैटलॉग से बाहर/डिफ़ॉल्ट रूप से कोटा प्रॉम्प्ट और कई बग सुधार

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

#### शुरुआती स्तर की कमियाँ पूरी करना #2: टेम्पलेट बनाना, Dev Containers, Pulumi, Azure DevOps, Service Principals और अन्य
**यह संस्करण azd-coverage विश्लेषण से सामने आई बाकी मध्यवर्ती स्तर की कमियों को पूरा करता है: अपना टेम्पलेट बनाना और प्रकाशित करना, दोहराए जा सकने वाले dev-container/Codespaces वातावरण, Pulumi इन्फ्रास्ट्रक्चर प्रोवाइडर, Azure DevOps CI/CD का चरण-दर-चरण परिचय, service-principal प्रमाणीकरण, होस्ट चुनने का मार्गदर्शन (AKS/Spring Apps), `azd restore`/`azd package` की व्याख्याएँ, hook की त्रुटि-हैंडलिंग और टीम के/साझा वातावरण से जुड़े तरीके.**

#### जोड़ा गया
- **🧱 अध्याय 4 का नया पाठ** `docs/chapter-04-infrastructure/custom-templates.md` — अपना azd टेम्पलेट बनाना: आवश्यक संरचना (`azure.yaml`, `infra/`, `src/`)और `metadata.template` फ़ील्ड, इन्फ्रास्ट्रक्चर को पैरामीटराइज़ करना `uniqueString()` resource टोकन और `azd-env-name` टैग के साथ, स्थानीय रूप से परीक्षण करना `azd init --template <local-path>`GitHub पर प्रकाशित करना और Awesome AZD गैलरी में सबमिट करना
- **📦 अध्याय 1 का नया पाठ** `docs/chapter-01-foundation/dev-containers.md` — Dev Containers और GitHub Codespaces के साथ दोहराए जा सकने वाले azd वातावरण: एक न्यूनतम `.devcontainer/devcontainer.json` आधिकारिक `ghcr.io/azure/azure-dev/azd` फ़ीचर, भाषा-विशिष्ट फ़ीचर, `docker-in-docker` कंटेनर होस्ट के लिए `azd auth login --use-device-code` रिमोट साइन-इन के लिए
- **🧩 azd के साथ Pulumi** में अनुभाग `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`में Pulumi फ़ोल्डर लेआउट, azd वातावरण से मैप किए गए स्टैक और आवश्यक आउटपुट/टैगिंग और एक समान `azd up` / `azd down` वर्कफ़्लो
- **🎯 होस्ट चुनने का मार्गदर्शन** में `docs/chapter-04-infrastructure/provisioning.md` — शुरुआती लोगों के लिए आसान तुलना `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`और `springapp`साथ ही, AKS या Azure Spring Apps कब चुनें, इस पर मार्गदर्शन
- **🛠️ Azure DevOps CI/CD का चरण-दर-चरण परिचय** में `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`workload identity federation के साथ service connection (OIDC)जनरेट किया गया `azure-dev.yml`और variable-group सेटअप
- **🔑 Service Principals (पैटर्न 4)** में जोड़ा गया `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`नॉन-इंटरैक्टिव `azd auth login` client secret बनाम federated/OIDC क्रेडेंशियल, उनका उपयोग कब करें और क्रेडेंशियल सुरक्षित रूप से कैसे रखें
- **🪝 Hook की त्रुटि-हैंडलिंग** में उप-अनुभाग `docs/chapter-04-infrastructure/deployment-guide.md` — एग्ज़िट कोड और `set -e`, `continueOnError`के साथ hooks का अलग-अलग परीक्षण करना `azd hooks run`OS-विशिष्ट शेल और `--debug`
- **👥 टीम के / साझा वातावरण** में अनुभाग `docs/chapter-03-configuration/configuration.md` में क्या रखा जाता है `.azure/`में क्या gitignore करना है, हर डेवलपर के लिए अलग वातावरण, `azd env list`/`select`और CI में वातावरण के मान देना/CD
- **🧰 `azd restore` और विस्तृत `azd package`** में व्याख्याएँ `resources/cheat-sheet.md` — डिप्लॉय किए बिना निर्भरताएँ बहाल करना और डिप्लॉय करने योग्य आर्टिफ़ैक्ट बनाना

#### बदले गए
- **🧭 अध्याय 4 के पाठों की तालिका** नए “अपना टेम्पलेट बनाना” पाठ को शामिल करने के लिए अपडेट की गई (पाठ 3)
- **🧭 अध्याय 1 के पाठों की तालिका** नया “Dev Containers और Codespaces” पाठ शामिल करने के लिए अपडेट की गई (पाठ 5); इनके बीच नेविगेशन फ़ुटर जोड़े गए `bring-your-own-app.md` और `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### शुरुआती स्तर की कमियाँ पूरी करना: व्यावहारिक Multi-Agent पाठ, “अपना ऐप लाएँ,” Terraform और CI/CD का चरण-दर-चरण परिचय
**शुरुआती लोगों के लिए एक संपूर्ण गाइड की सबसे बड़ी कमियाँ दूर करने हेतु, इस संस्करण में दो नए व्यावहारिक पाठ जोड़े गए (डिप्लॉय करने योग्य multi-agent का चरण-दर-चरण परिचय और मौजूदा ऐप में azd जोड़ना)साथ ही, hooks का शुरुआती लोगों के अनुकूल परिचय, azd के साथ Terraform का अनुभाग, GitHub Actions पाइपलाइन का चरण-दर-चरण परिचय, नए प्रीव्यू एक्सटेंशन की व्याख्या और डिप्लॉयमेंट सत्यापन की स्पष्ट चेकलिस्ट.**

#### जोड़ा गया
- **🤝 अध्याय 5 का नया पाठ** `docs/chapter-05-multi-agent/multi-agent-basics.md` — दो एजेंटों के डिप्लॉय करने योग्य वर्कफ़्लो का पूरी तरह व्यावहारिक परिचय (ऑर्केस्ट्रेटर + विशेषज्ञ) वास्तविक टेम्पलेट का उपयोग करके (`contoso-creative-writer`)यह बताते हुए कि multi-agent का उपयोग कब करें, `azd up` वर्कफ़्लो, डिप्लॉय किए गए संसाधनों को समझना, एजेंटों के बीच ट्रेसिंग, कस्टमाइज़ेशन और क्लीनअप
- **📦 अध्याय 1 का नया पाठ** `docs/chapter-01-foundation/bring-your-own-app.md` — किसी मौजूदा प्रोजेक्ट में azd जोड़ना, इसके लिए `azd init` (“मौजूदा डायरेक्टरी में मौजूद कोड का उपयोग करें”)को समझना `azure.yaml` और `infra/`, `azd infra generate`होस्ट का पता लगाना तथा इसके साथ डिप्लॉय करना `azd up`
- **🌐 azd के साथ Terraform** में जोड़ा गया अनुभाग `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` कॉन्फ़िगरेशन, `.tf` फ़ोल्डर लेआउट, आवश्यक `AZURE_*` आउटपुट और `azd-env-name` टैगिंग तथा एक समान `azd up` / `azd down` वर्कफ़्लो (उस कमी को पूरा करता है जहाँ Terraform समर्थन का दावा किया गया था, लेकिन केवल Bicep दिखाया गया था)
- **⚙GitHub Actions की चरण-दर-चरण मार्गदर्शिका** में `docs/chapter-08-production/production-ai-practices.md` — GitHub रिपॉज़िटरी से स्वचालित डिप्लॉयमेंट तक: `azd pipeline config`, OIDC फ़ेडरेटेड क्रेडेंशियल (संग्रहीत सीक्रेट के बिना), जनरेट किया गया `azure-dev.yml`, और सीक्रेट बनाम वेरिएबल संबंधी मार्गदर्शन
- **🪝 शुरुआती लोगों के लिए “हुक में नए हैं?” परिचय** में `docs/chapter-04-infrastructure/deployment-guide.md` — हुक क्या है, हुक-स्टेज तालिका, पहला न्यूनतम हुक, और हुक को मैन्युअल रूप से चलाने का तरीका `azd hooks run`
- **✅ "अपना डिप्लॉयमेंट सत्यापित करें” चेकलिस्ट** के चरण 5 में जोड़ी गई `docs/chapter-01-foundation/first-project.md` — स्मोक टेस्ट, हेल्थ-एंडपॉइंट जाँच, और सफलता के स्पष्ट मानदंड
- **🧩 नए प्रीव्यू एक्सटेंशन का परिचय** `azure.ai.skills` और `azure.ai.connections` (वे क्या हैं और उनका उपयोग कब करना चाहिए) में `docs/chapter-08-production/production-ai-practices.md`

#### बदला गया
- **🧭 अध्याय 5 के पाठों की तालिका** सुधारी गई: `multi-agent-basics.md` अब पाठ 1 है (एकमात्र पूरी तरह व्यावहारिक पाठ), और स्पष्ट रूप से बताया गया है कि पाठ 2 अध्याय 6 में है और Retail परिदृश्य एक आर्किटेक्चर ब्लूप्रिंट है, एक-कमांड वाला टेम्पलेट नहीं
- **🧭 अध्याय 1 के पाठों की तालिका** में अब नया “अपना ऐप लाएँ” पाठ शामिल है (पाठ 4)
- **🔗 नेविगेशन फ़ुटर** अपडेट किए गए: `first-project.md` अब आगे के लिंक देता है `bring-your-own-app.md`

#### ठीक किया गया
- **🧱 “दावा किया गया, पर मौजूद नहीं” Terraform अंतर को दूर किया गया** — पाठ्यक्रम में पहले Terraform समर्थन का उल्लेख था, लेकिन उसे दिखाया नहीं गया था
- **🔀 अध्याय 5 के भ्रामक क्रॉस-लिंक सुधारे गए** जिनसे ऐसा लगता था कि पूरा मल्टी-एजेंट कार्यान्वयन मौजूद है, जबकि वास्तव में केवल आर्किटेक्चर ब्लूप्रिंट था

#### अपडेट की गई फ़ाइलें
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md` *(नई)*
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md` *(नई)*
- `docs/chapter-08-production/production-ai-practices.md`

---

### [v3.20.0] - 2026-06-16

#### AZD 1.25.6 रिफ़्रेश, एजेंट के पूरे जीवनचक्र के कमांड और Aspire रीब्रांड
**इस संस्करण में पाठ्यक्रम को फिर से इनके अनुसार सत्यापित किया गया है `azd` `1.25.6` (जून 2026) और `azure.ai.agents` `0.1.40-preview` एक एजेंट का “स्कैफ़ोल्ड” बनाने से आगे बढ़कर पूरे एजेंट जीवनचक्र तक AI मार्गदर्शन का विस्तार किया गया है (टेस्ट → मूल्यांकन → अनुकूलन → निरीक्षण → हटाना), नए `azure.ai.skills` और `azure.ai.connections` प्रीव्यू एक्सटेंशन शामिल किए गए हैं, और “.NET Aspire” से “Aspire” हुए उत्पाद रीब्रांड का उल्लेख किया गया है।.**

#### जोड़ा गया
- **🔁 एजेंट के पूरे जीवनचक्र का कवरेज** दस्तावेज़ों में शुरुआती लोगों और AI इंजीनियरों के लिए:
  - `docs/chapter-01-foundation/azd-basics.md` — जीवनचक्र तालिका (स्कैफ़ोल्ड → टेस्ट → मापन → सुधार → निरीक्षण → साफ़ करना) एक्सटेंशन और AI कमांड अनुभाग में जोड़ी गई
  - `docs/chapter-08-production/production-ai-practices.md` — “एजेंट जीवनचक्र का प्रबंधन” नाम का नया अनुभाग, जिसमें शामिल हैं `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, और `delete --force`
  - `resources/cheat-sheet.md` — AI एजेंट कमांड का विस्तार, जिसमें शामिल हैं `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, और `delete --force`
- **🧩 नए प्रीव्यू एक्सटेंशन** दस्तावेज़ीकृत: `azure.ai.skills` (पुनः उपयोग किए जा सकने वाले एजेंट कौशल) और `azure.ai.connections` (Foundry कनेक्शन) एक्सटेंशन तालिका और चीट शीट में जोड़े गए
- **⏱️ प्रतिक्रिया-समय संबंधी मार्गदर्शन** — `azd ai agent invoke` उदाहरणों में अब बताया गया है कि यह कुल विलंबता और पहले बाइट तक का समय प्रिंट करता है
- **📌 संस्करण बैनर** रूट README में, जो सीखने वालों को यहाँ भेजता है `azd version` और `azd upgrade`

#### बदला गया
- **✅ सत्यापन का आधार अपडेट किया गया** से `azd 1.23.12` (मार्च 2026) से `azd 1.25.6` (जून 2026) सभी अध्यायों के README और वर्कशॉप दस्तावेज़ों में
- **🤖 अध्याय 2 का एक्सटेंशन नोट** से अपडेट किया गया `azure.ai.agents` `0.1.18-preview` तक `0.1.40-preview`
- **🧪 वर्कशॉप सत्यापन उदाहरण का** (`azd version` आउटपुट) अपडेट करके यह किया गया `1.25.6`
- **🧭 README का “azd में आज क्या नया है” अनुभाग"** एजेंट के शुरू से अंत तक के जीवनचक्र, नए AI एक्सटेंशन और हाल के गुणवत्ता-सुधारों को प्रमुखता देने के लिए अपडेट किया गया (`azd init` आइडेम्पोटेंसी, `azd auth login` पुराने टोकन साफ़ करना, `azd tool` पहली बार चलाने का प्रॉम्प्ट)
- **📖 अध्याय 2 का agents.md (विकल्प 4)** अब सीखने वालों को डिप्लॉयमेंट के बाद के जीवनचक्र कमांड की ओर भेजता है, न कि यहीं रुक जाता है `azd up`

#### ठीक किया गया
- **🏷️ उत्पाद का नाम** — Aspire रीब्रांड का नोट जोड़ा गया (“.NET Aspire” अब केवल “Aspire” है); azd का Aspire समर्थन अपरिवर्तित है
- **🔎 लाइव रिलीज़ सत्यापन** Azure Developer CLI के रिलीज़ फ़ीड से पुष्टि की गई: स्थिर CLI `1.25.6` (2026-06-12) और `azure.ai.agents` `0.1.40-preview` (2026-06-15)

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

#### शुरुआती लोगों के लिए ऑनबोर्डिंग स्पष्टीकरण, सेटअप सत्यापन और AZD कमांड की अंतिम सफ़ाई
**यह संस्करण AZD 1.23 सत्यापन के बाद शुरुआती लोगों पर केंद्रित दस्तावेज़ीकरण समीक्षा करता है: AZD-प्रथम प्रमाणीकरण मार्गदर्शन स्पष्ट करता है, स्थानीय सेटअप सत्यापन स्क्रिप्ट जोड़ता है, लाइव AZD CLI के विरुद्ध प्रमुख कमांड की पुष्टि करता है, और चेंजलॉग के बाहर अंग्रेज़ी स्रोत में बचे पुराने कमांड संदर्भ हटाता है.**

#### जोड़ा गया
- **🧪 शुरुआती लोगों के सेटअप सत्यापन स्क्रिप्ट** सहित `validate-setup.ps1` और `validate-setup.sh` ताकि सीखने वाले अध्याय 1 शुरू करने से पहले ज़रूरी टूल की पुष्टि कर सकें
- **✅ सेटअप सत्यापन के शुरुआती चरण** रूट README और अध्याय 1 README में, ताकि आगे बढ़ने से पहले अनुपलब्ध आवश्यकताएँ पकड़ में आ जाएँ `azd up`

#### बदला गया
- **🔐 शुरुआती लोगों के लिए प्रमाणीकरण मार्गदर्शन** अब लगातार यह बताता है कि `azd auth login` AZD वर्कफ़्लो के लिए प्राथमिक तरीका है, और `az login` को वैकल्पिक बताया गया है, जब तक कि Azure CLI कमांड सीधे इस्तेमाल न हों
- **📚 अध्याय 1 की ऑनबोर्डिंग प्रक्रिया** अब सीखने वालों को इंस्टॉलेशन, प्रमाणीकरण और पहले डिप्लॉयमेंट चरणों से पहले अपना स्थानीय सेटअप सत्यापित करने के लिए कहती है
- **🛠️ सत्यापनकर्ता के संदेश** अब AZD-केवल शुरुआती मार्ग के लिए अनिवार्य आवश्यकताओं और वैकल्पिक Azure CLI चेतावनियों को स्पष्ट रूप से अलग करते हैं
- **📖 कॉन्फ़िगरेशन, समस्या-निवारण और उदाहरण दस्तावेज़** अब आवश्यक AZD प्रमाणीकरण और वैकल्पिक Azure CLI साइन-इन के बीच अंतर स्पष्ट करते हैं, जहाँ पहले दोनों को बिना संदर्भ के दिखाया गया था

#### ठीक किया गया
- **📋 अंग्रेज़ी स्रोत में बचे कमांड संदर्भ** वर्तमान AZD रूपों के अनुसार अपडेट किए गए, जिनमें शामिल हैं `azd config show` चीट शीट में और `azd monitor --overview` जहाँ Azure Portal के ओवरव्यू संबंधी मार्गदर्शन का आशय था
- **🧭 अध्याय 1 में शुरुआती लोगों के लिए किए गए दावे** इसलिए नरम किए गए ताकि सभी टेम्पलेट और Azure संसाधनों में त्रुटि-मुक्त होने या रोलबैक की गारंटी का बढ़ा-चढ़ाकर दावा न हो
- **🔎 लाइव CLI सत्यापन** वर्तमान समर्थन की पुष्टि की गई `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`, और `azd down --force --purge`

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

#### AZD 1.23.12 सत्यापन, वर्कशॉप परिवेश का विस्तार और AI मॉडल रिफ़्रेश
**इस संस्करण में दस्तावेज़ों को इनके विरुद्ध सत्यापित किया गया है `azd` `1.23.12`, पुराने AZD कमांड उदाहरण अपडेट किए गए हैं, AI मॉडल मार्गदर्शन को मौजूदा डिफ़ॉल्ट के अनुसार ताज़ा किया गया है, और वर्कशॉप निर्देशों का विस्तार करके GitHub Codespaces के साथ dev containers और स्थानीय क्लोन का समर्थन भी जोड़ा गया है.**

#### जोड़ा गया
- **✅ मुख्य अध्यायों और वर्कशॉप दस्तावेज़ों में सत्यापन नोट** ताकि नए या पुराने CLI बिल्ड इस्तेमाल करने वाले सीखने वालों के लिए परीक्षण किया गया AZD आधार स्पष्ट हो
- **⏱️ डिप्लॉयमेंट टाइमआउट संबंधी मार्गदर्शन** का उपयोग करने वाले लंबे समय तक चलने वाले AI ऐप डिप्लॉयमेंट के लिए `azd deploy --timeout 1800`
- **🔎 एक्सटेंशन निरीक्षण के चरण** के साथ `azd extension show azure.ai.agents` AI वर्कफ़्लो दस्तावेज़ों में
- **🌐 वर्कशॉप परिवेश के लिए विस्तृत मार्गदर्शन** जिसमें GitHub Codespaces, dev containers और MkDocs वाले स्थानीय क्लोन शामिल हैं

#### बदला गया
- **📚 अध्याय परिचय README** अब लगातार सत्यापन का उल्लेख करते हैं `azd 1.23.12` फ़ाउंडेशन, कॉन्फ़िगरेशन, इन्फ़्रास्ट्रक्चर, मल्टी-एजेंट, प्री-डिप्लॉयमेंट, समस्या-निवारण और प्रोडक्शन अनुभागों में
- **🛠️ AZD कमांड संदर्भ** दस्तावेज़ों में मौजूदा रूपों के अनुसार अपडेट किए गए:
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` या `azd env get-value(s)` संदर्भ के अनुसार
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` जहाँ Application Insights के ओवरव्यू का आशय है
- **🧪 प्रोविज़न प्रीव्यू उदाहरण** वर्तमान में समर्थित उपयोग के अनुसार सरल किए गए, जैसे `azd provision --preview` और `azd provision --preview -e production`
- **🧭 वर्कशॉप प्रक्रिया** अपडेट की गई ताकि सीखने वाले Codespaces, dev container या स्थानीय क्लोन में लैब पूरी कर सकें; अब केवल Codespaces में चलाने की धारणा नहीं है
- **🔐 प्रमाणीकरण मार्गदर्शन** अब प्राथमिकता देता है `azd auth login` AZD वर्कफ़्लो के लिए, और `az login` को वैकल्पिक बताता है, जब Azure CLI कमांड सीधे इस्तेमाल किए जाते हैं

#### ठीक किया गया
- **🪟 Windows इंस्टॉल कमांड** मौजूदा के अनुसार एकरूप किए गए `winget` इंस्टॉलेशन गाइड में पैकेज के बड़े-छोटे अक्षरों के रूप
- **🐧 Linux इंस्टॉलेशन मार्गदर्शन** असमर्थित डिस्ट्रो-विशिष्ट से बचने के लिए सुधारा गया `azd` पैकेज मैनेजर के निर्देश; जहाँ उपयुक्त हो, वहाँ इसके बजाय रिलीज़ एसेट का लिंक दिया गया
- **📦 AI मॉडल के उदाहरण** पुराने डिफ़ॉल्ट, जैसे `gpt-35-turbo` और `text-embedding-ada-002` से अपडेट करके मौजूदा उदाहरण शामिल किए गए, जैसे `gpt-4.1-mini`, `gpt-4.1`, और `text-embedding-3-large`
- **📋 डिप्लॉयमेंट और डायग्नोस्टिक्स स्निपेट** लॉग, स्क्रिप्ट और समस्या-निवारण चरणों में वर्तमान परिवेश और स्थिति कमांड इस्तेमाल करने के लिए सुधारे गए
- **⚙️ GitHub Actions मार्गदर्शन** से अपडेट किया गया `Azure/setup-azd@v1.0.0` तक `Azure/setup-azd@v2`
- **🤖 MCP/Copilot सहमति संबंधी मार्गदर्शन** से अपडेट किया गया `azd mcp consent` तक `azd copilot consent list`

#### सुधार किया गया
- **🧠 AI अध्याय का मार्गदर्शन** अब प्रीव्यू-संवेदनशील व्यवहार को बेहतर ढंग से समझाता है `azd ai` साथ ही टेनेंट-विशिष्ट लॉगिन, मौजूदा एक्सटेंशन उपयोग और अपडेट की गई मॉडल डिप्लॉयमेंट अनुशंसाएँ
- **🧪 वर्कशॉप निर्देश** अब व्यावहारिक लैब के लिए अधिक यथार्थवादी संस्करण उदाहरण और परिवेश सेटअप की अधिक स्पष्ट भाषा इस्तेमाल करते हैं
- **📈 प्रोडक्शन और समस्या-निवारण दस्तावेज़** अब मौजूदा मॉनिटरिंग, फ़ॉलबैक मॉडल और लागत-स्तर के उदाहरणों के साथ बेहतर तालमेल रखते हैं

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
**इस संस्करण में सभी AI-संबंधित अध्यायों में `azd ai`, `azd extension`, और `azd mcp` कमांड कवरेज जोड़ा गया है, agents.md में टूटे हुए लिंक और पुराने कोड ठीक किए गए हैं, चीट शीट अपडेट की गई है, और Example Templates अनुभाग को सत्यापित विवरणों तथा नए Azure AI AZD टेम्पलेट्स के साथ पूरी तरह नया रूप दिया गया है।**

#### जोड़ा गया
- **🤖 AZD AI CLI कवरेज** 7 फ़ाइलों में (पहले केवल Chapter 8 में था):
  - `docs/chapter-01-foundation/azd-basics.md` — `azd extension`, `azd ai agent init`, और `azd mcp` का परिचय देने वाला नया "Extensions and AI Commands" अनुभाग
  - `docs/chapter-02-ai-development/agents.md` — विकल्प 4: `azd ai agent init`, तुलना तालिका के साथ (टेम्पलेट बनाम मेनिफ़ेस्ट दृष्टिकोण)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` — "Foundry के लिए AZD Extensions" और "Agent-First Deployment" उप-अनुभाग
  - `docs/chapter-05-multi-agent/README.md` — Quick Start में अब टेम्पलेट और मेनिफ़ेस्ट-आधारित, दोनों परिनियोजन पथ दिखाए गए हैं
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — Deploy अनुभाग में अब `azd ai agent init` विकल्प शामिल है
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` — "निदान के लिए AZD AI Extension Commands" उप-अनुभाग
  - `resources/cheat-sheet.md` — `azd extension`, `azd ai agent init`, `azd mcp`, और `azd infra generate` के साथ नया "AI & Extensions Commands" अनुभाग
- **📦 नए AZD AI उदाहरण टेम्पलेट** `microsoft-foundry-integration.md` में:
  - **azure-search-openai-demo-csharp** — Blazor WebAssembly, Semantic Kernel, और वॉइस चैट समर्थन के साथ .NET RAG चैट
  - **azure-search-openai-demo-java** — ACA/AKS परिनियोजन विकल्पों के साथ Langchain4J का उपयोग करने वाली Java RAG चैट
  - **contoso-creative-writer** — Azure AI Agent Service, Bing Grounding, और Prompty का उपयोग करने वाला बहु-एजेंट रचनात्मक लेखन ऐप
  - **serverless-chat-langchainjs** — Ollama स्थानीय विकास समर्थन के साथ Azure Functions + LangChain.js + Cosmos DB का उपयोग करने वाला सर्वरलेस RAG
  - **chat-with-your-data-solution-accelerator** — एडमिन पोर्टल, Teams एकीकरण, और PostgreSQL/Cosmos DB विकल्पों वाला एंटरप्राइज़ RAG एक्सेलरेटर
  - **azure-ai-travel-agents** — .NET, Python, Java, और TypeScript में सर्वरों वाला बहु-एजेंट MCP ऑर्केस्ट्रेशन संदर्भ ऐप
  - **azd-ai-starter** — न्यूनतम Azure AI इंफ़्रास्ट्रक्चर Bicep स्टार्टर टेम्पलेट
  - **🔗 Awesome AZD AI Gallery लिंक** — [awesome-azd AI गैलरी](https://azure.github.io/awesome-azd/?tags=ai) का संदर्भ (80+ टेम्पलेट)

#### ठीक किया गया
- **🔗 agents.md नेविगेशन**: पिछले/अगले लिंक अब Chapter 2 README पाठों के क्रम से मेल खाते हैं (Microsoft Foundry Integration → Agents → AI Model Deployment)
- **🔗 agents.md टूटे हुए लिंक**: `production-ai-practices.md` को `../chapter-08-production/production-ai-practices.md` में सुधारा गया (3 बार)
- **📦 agents.md पुराना कोड**: `opencensus` को `azure-monitor-opentelemetry` + OpenTelemetry SDK से बदला गया
- **🐛 agents.md अमान्य API**: `max_tokens` को `create_agent()` से `create_run()` में `max_completion_tokens` के रूप में स्थानांतरित किया गया
- **🔢 agents.md टोकन गणना**: मोटे `len//4` अनुमान को `tiktoken.encoding_for_model()` से बदला गया
- **azure-search-openai-demo**: सेवाओं को "Cognitive Search + App Service" से बदलकर "Azure AI Search + Azure Container Apps" किया गया (अक्टूबर 2024 में डिफ़ॉल्ट होस्ट बदला)
- **contoso-chat**: विवरण को Azure AI Foundry + Prompty के संदर्भ में अपडेट किया गया, ताकि यह रिपॉज़िटरी के वास्तविक शीर्षक और तकनीकी स्टैक से मेल खाए

#### हटाया गया
- **ai-document-processing**: गैर-कार्यशील टेम्पलेट संदर्भ हटाया गया (रिपॉज़िटरी AZD टेम्पलेट के रूप में सार्वजनिक रूप से उपलब्ध नहीं है)

#### बेहतर बनाया गया
- **📝 agents.md अभ्यास**: अभ्यास 1 में अब अपेक्षित आउटपुट और `azd monitor` चरण दिखाया गया है; अभ्यास 2 में पूरा `FunctionTool` पंजीकरण कोड शामिल है; अभ्यास 3 में अस्पष्ट मार्गदर्शन की जगह ठोस `prepdocs.py` कमांड दिए गए हैं
- **📚 agents.md संसाधन**: दस्तावेज़ीकरण लिंक मौजूदा Azure AI Agent Service दस्तावेज़ों और क्विकस्टार्ट के अनुसार अपडेट किए गए
- **📋 agents.md अगले चरणों की तालिका**: पूरे अध्याय के कवरेज के लिए AI Workshop Lab लिंक जोड़ा गया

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
**यह संस्करण बेहतर तालिका प्रारूप के साथ README.md अध्याय नेविगेशन को सुधारता है।**

#### बदला गया
- **पाठ्यक्रम मानचित्र तालिका**: सीधे पाठ लिंक, अवधि के अनुमान, और जटिलता रेटिंग के साथ बेहतर बनाई गई
- **फ़ोल्डर सफ़ाई**: अनावश्यक पुराने फ़ोल्डर हटाए गए (deployment/, getting-started/, pre-deployment/, troubleshooting/)
- **लिंक सत्यापन**: पाठ्यक्रम मानचित्र तालिका के सभी 21+ आंतरिक लिंक सत्यापित किए गए

### [v3.16.0] - 2026-02-05

#### उत्पाद नाम अपडेट
**यह संस्करण उत्पाद संदर्भों को Microsoft की मौजूदा ब्रांडिंग के अनुसार अपडेट करता है।**

#### बदला गया
- **Microsoft Foundry → Microsoft Foundry**: अनुवादित न होने वाली फ़ाइलों में सभी संदर्भ अपडेट किए गए
- **Azure AI Agent Service → Foundry Agents**: मौजूदा ब्रांडिंग को दर्शाने के लिए सेवा का नाम अपडेट किया गया

#### अपडेट की गई फ़ाइलें
- `README.md` - पाठ्यक्रम का मुख्य लैंडिंग पेज
- `changelog.md` - संस्करण इतिहास
- `course-outline.md` - पाठ्यक्रम संरचना
- `docs/chapter-02-ai-development/agents.md` - AI एजेंट गाइड
- `examples/README.md` - उदाहरण दस्तावेज़ीकरण
- `workshop/README.md` - वर्कशॉप लैंडिंग पेज
- `workshop/docs/index.md` - वर्कशॉप अनुक्रमणिका
- `workshop/docs/instructions/*.md` - वर्कशॉप की सभी निर्देश फ़ाइलें

---

### [v3.15.0] - 2026-02-05

#### प्रमुख रिपॉज़िटरी पुनर्गठन: अध्याय-आधारित फ़ोल्डर नाम
**यह संस्करण स्पष्ट नेविगेशन के लिए दस्तावेज़ीकरण को अलग-अलग अध्याय फ़ोल्डरों में पुनर्गठित करता है।**

#### फ़ोल्डरों के नाम बदले गए
पुराने फ़ोल्डरों की जगह अध्याय-संख्या वाले फ़ोल्डर बनाए गए हैं:
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- नया जोड़ा गया: `docs/chapter-05-multi-agent/`

#### फ़ाइल माइग्रेशन
| फ़ाइल | से | में |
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
| परिनियोजन-पूर्व की सभी फ़ाइलें | pre-deployment/ | chapter-06-pre-deployment/ |
| समस्या निवारण की सभी फ़ाइलें | troubleshooting/ | chapter-07-troubleshooting/ |

#### जोड़ा गया
- **📚 अध्याय README फ़ाइलें**: हर अध्याय फ़ोल्डर में README.md बनाया गया, जिसमें शामिल हैं:
  - सीखने के उद्देश्य और अवधि
  - विवरणों वाली पाठ तालिका
  - त्वरित शुरुआत के कमांड
  - अन्य अध्यायों के लिए नेविगेशन

#### बदला गया
- **🔗 सभी आंतरिक लिंक अपडेट किए गए**: सभी दस्तावेज़ीकरण फ़ाइलों में 78+ पथ अपडेट किए गए
- **🗺️ मुख्य README.md**: नए अध्याय ढाँचे के साथ पाठ्यक्रम मानचित्र अपडेट किया गया
- **📝 examples/README.md**: अध्याय फ़ोल्डरों के क्रॉस-रेफ़रेंस अपडेट किए गए

#### हटाया गया
- पुराना फ़ोल्डर ढाँचा (getting-started/, microsoft-foundry/, deployment/, pre-deployment/, troubleshooting/, ai-foundry/)

---

### [v3.14.0] - 2026-02-05

#### रिपॉज़िटरी पुनर्गठन: अध्याय नेविगेशन
**इस संस्करण में अध्याय नेविगेशन README फ़ाइलें जोड़ी गईं (v3.15.0 में इनकी जगह नई फ़ाइलें आईं)।**

---

### [v3.13.0] - 2026-02-05

#### नई AI एजेंट गाइड
**इस संस्करण में Azure Developer CLI के साथ AI एजेंट परिनियोजित करने की एक व्यापक गाइड जोड़ी गई है।**

#### जोड़ा गया
- **🤖 docs/microsoft-foundry/agents.md**: पूरी गाइड, जिसमें शामिल हैं:
  - AI एजेंट क्या हैं और वे चैटबॉट से कैसे अलग हैं
  - एजेंट के तीन त्वरित-शुरुआत टेम्पलेट (Foundry Agents, Prompty, RAG)
  - एजेंट आर्किटेक्चर पैटर्न (एकल एजेंट, RAG, बहु-एजेंट)
  - टूल कॉन्फ़िगरेशन और अनुकूलन
  - निगरानी और मेट्रिक ट्रैकिंग
  - लागत संबंधी विचार और अनुकूलन
  - सामान्य समस्या निवारण परिदृश्य
  - सफलता के मानदंडों सहित तीन व्यावहारिक अभ्यास

#### सामग्री संरचना
- **परिचय**: शुरुआती लोगों के लिए एजेंट की अवधारणाएँ
- **त्वरित शुरुआत**: `azd init --template get-started-with-ai-agents` के साथ एजेंट परिनियोजित करें
- **आर्किटेक्चर पैटर्न**: एजेंट पैटर्न के दृश्य आरेख
- **कॉन्फ़िगरेशन**: टूल सेटअप और पर्यावरण चर
- **निगरानी**: Application Insights एकीकरण
- **अभ्यास**: चरणबद्ध व्यावहारिक सीख (प्रत्येक में 20-45 मिनट)

---

### [v3.12.0] - 2026-02-05

#### DevContainer परिवेश अपडेट
**यह संस्करण विकास कंटेनर कॉन्फ़िगरेशन को आधुनिक टूल और AZD सीखने के अनुभव के लिए बेहतर डिफ़ॉल्ट सेटिंग्स के साथ अपडेट करता है।**

#### बदला गया
- **🐳 बेस इमेज**: `python:3.12-bullseye` से `python:3.12-bookworm` में अपडेट किया गया (नवीनतम Debian स्थिर संस्करण)
- **📛 कंटेनर का नाम**: स्पष्टता के लिए "Python 3" से बदलकर "AZD for Beginners" किया गया

#### जोड़ा गया
- **🔧 नई Dev Container सुविधाएँ**:
  - Bicep समर्थन सक्षम करने वाला `azure-cli`
  - `node:20` (AZD टेम्पलेट के लिए LTS संस्करण)
  - टेम्पलेट प्रबंधन के लिए `github-cli`
  - कंटेनर ऐप परिनियोजन के लिए `docker-in-docker`

- **🔌 पोर्ट फ़ॉरवर्डिंग**: सामान्य विकास के लिए पहले से कॉन्फ़िगर किए गए पोर्ट:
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

- **⚙️ VS Code सेटिंग्स**: Python इंटरप्रेटर, सेव करते समय फ़ॉर्मैटिंग, और अतिरिक्त रिक्त स्थान हटाने के लिए डिफ़ॉल्ट सेटिंग्स जोड़ी गईं

- **📦 requirements-dev.txt अपडेट किया गया**:
  - MkDocs minify प्लगइन जोड़ा गया
  - कोड गुणवत्ता के लिए pre-commit जोड़ा गया
  - Azure SDK पैकेज जोड़े गए (azure-identity, azure-mgmt-resource)

#### ठीक किया गया
- **निर्माण के बाद चलने वाला कमांड**: अब कंटेनर शुरू होने पर AZD और Azure CLI इंस्टॉलेशन की पुष्टि करता है

---

### [v3.11.0] - 2026-02-05

#### शुरुआती लोगों के अनुकूल README का पूर्ण सुधार
**यह संस्करण README.md को शुरुआती लोगों के लिए अधिक सुलभ बनाने हेतु काफ़ी सुधारता है और AI डेवलपरों के लिए आवश्यक संसाधन जोड़ता है।**

#### जोड़ा गया
- **🆚 Azure CLI बनाम AZD तुलना**: व्यावहारिक उदाहरणों के साथ प्रत्येक टूल का उपयोग कब करना चाहिए, इसकी स्पष्ट व्याख्या
- **🌟 Awesome AZD लिंक**: समुदाय टेम्पलेट गैलरी और योगदान संसाधनों के सीधे लिंक:
  - [Awesome AZD गैलरी](https://azure.github.io/awesome-azd/) - परिनियोजन के लिए तैयार 200+ टेम्पलेट
  - [टेम्पलेट सबमिट करें](https://github.com/Azure/awesome-azd/issues) - समुदाय में योगदान
- **🎯 त्वरित शुरुआत गाइड**: शुरुआत करने के लिए सरल 3-चरणीय अनुभाग (इंस्टॉल करें → लॉग इन करें → परिनियोजित करें)
- **📊 अनुभव-आधारित नेविगेशन तालिका**: डेवलपर के अनुभव के आधार पर कहाँ से शुरुआत करें, इसका स्पष्ट मार्गदर्शन

#### बदला गया
- **README संरचना**: क्रमिक जानकारी देने के लिए पुनर्गठित - पहले महत्वपूर्ण जानकारी
- **परिचय अनुभाग**: बिल्कुल शुरुआती लोगों के लिए "The Magic of `azd up`" समझाने हेतु फिर से लिखा गया
- **दोहराई गई सामग्री हटाई गई**: समस्या निवारण का दोहराया गया अनुभाग हटाया गया
- **समस्या निवारण कमांड**: ठीक किया गया `azd logs` वैध कमांड का उपयोग करने के संदर्भ `azd monitor --logs`

#### ठीक किया गया
- **🔐 प्रमाणीकरण कमांड**: जोड़े गए `azd auth login` और `azd auth logout` cheat-sheet.md में
- **अमान्य कमांड संदर्भ**: शेष `azd logs` README के समस्या निवारण अनुभाग से हटाए गए

#### टिप्पणियाँ
- **दायरा**: मुख्य README.md और resources/cheat-sheet.md में लागू किए गए परिवर्तन
- **लक्षित दर्शक**: विशेष रूप से AZD में नए डेवलपरों के लिए किए गए सुधार

---

### [v3.10.0] - 2026-02-05

#### Azure Developer CLI कमांड की सटीकता का अपडेट
**यह संस्करण पूरे दस्तावेज़ में ऐसे AZD कमांड ठीक करता है जो मौजूद नहीं हैं, ताकि सभी कोड उदाहरणों में Azure Developer CLI का मान्य सिंटैक्स इस्तेमाल हो.**

#### ठीक किया गया
- **🔧 गैर-मौजूद AZD कमांड हटाए गए**: अमान्य कमांड की व्यापक जाँच और सुधार:
  - `azd logs` (मौजूद नहीं है) → इसकी जगह यह किया गया `azd monitor --logs` या Azure CLI विकल्प
  - `azd service` सबकमांड (मौजूद नहीं हैं) → इनकी जगह यह किया गया `azd show` और Azure CLI
  - `azd infra import/export/validate` (मौजूद नहीं हैं) → हटाए गए या मान्य विकल्पों से बदले गए
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` फ़्लैग (मौजूद नहीं हैं) → हटाए गए
  - `azd provision --what-if/--rollback` फ़्लैग (मौजूद नहीं हैं) → उपयोग के लिए अपडेट किए गए `--preview`
  - `azd config validate` (मौजूद नहीं है) → इसकी जगह यह किया गया `azd config list`
  - `azd info`, `azd history`, `azd metrics` (मौजूद नहीं हैं) → हटाए गए

- **📚 कमांड सुधारों के साथ अपडेट की गई फ़ाइलें**:
  - `resources/cheat-sheet.md`: कमांड संदर्भ का व्यापक सुधार
  - `docs/deployment/deployment-guide.md`: रोलबैक और डिप्लॉयमेंट रणनीतियाँ ठीक की गईं
  - `docs/troubleshooting/debugging.md`: लॉग विश्लेषण अनुभाग ठीक किए गए
  - `docs/troubleshooting/common-issues.md`: समस्या निवारण कमांड अपडेट किए गए
  - `docs/troubleshooting/ai-troubleshooting.md`: AZD डीबगिंग अनुभाग ठीक किया गया
  - `docs/getting-started/azd-basics.md`: मॉनिटरिंग कमांड ठीक किए गए
  - `docs/getting-started/first-project.md`: मॉनिटरिंग और डीबगिंग उदाहरण अपडेट किए गए
  - `docs/getting-started/installation.md`: सहायता और संस्करण के उदाहरण ठीक किए गए
  - `docs/pre-deployment/application-insights.md`: लॉग देखने वाले कमांड ठीक किए गए
  - `docs/pre-deployment/coordination-patterns.md`: एजेंट डीबगिंग कमांड ठीक किए गए

- **📝 संस्करण संदर्भ अपडेट किया गया**: 
  - `docs/getting-started/installation.md`: हार्डकोड किए गए `1.5.0` संस्करण को सामान्य `1.x.x` से बदला गया, जिसमें रिलीज़ के लिंक का उपयोग किया गया

#### बदला गया
- **रोलबैक रणनीतियाँ**: दस्तावेज़ को Git-आधारित रोलबैक का उपयोग करने के लिए अपडेट किया गया (AZD में मूल रूप से रोलबैक की सुविधा नहीं है)
- **लॉग देखना**: संदर्भों को `azd logs` से बदला गया `azd monitor --logs`, `azd monitor --live`, और Azure CLI कमांड
- **प्रदर्शन अनुभाग**: गैर-मौजूद समानांतर/और इन्क्रिमेंटल डिप्लॉयमेंट फ़्लैग हटाए गए; मान्य विकल्प दिए गए

#### तकनीकी विवरण
- **मान्य AZD कमांड**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- **मान्य azd monitor फ़्लैग**: `--live`, `--logs`, `--overview`
- **हटाई गई सुविधाएँ**: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### टिप्पणियाँ
- **सत्यापन**: कमांड को Azure Developer CLI v1.23.x के अनुसार सत्यापित किया गया

---

### [v3.9.0] - 2026-02-05

#### वर्कशॉप पूर्णता और दस्तावेज़ की गुणवत्ता का अपडेट
**यह संस्करण इंटरैक्टिव वर्कशॉप मॉड्यूल पूरे करता है, दस्तावेज़ के सभी टूटे हुए लिंक ठीक करता है, और Microsoft AZD का उपयोग करने वाले AI डेवलपरों के लिए सामग्री की समग्र गुणवत्ता बेहतर बनाता है.**

#### जोड़ा गया
- **📝 CONTRIBUTING.md**: योगदान देने के नए दिशानिर्देश दस्तावेज़ में शामिल हैं:
  - समस्याएँ रिपोर्ट करने और बदलाव प्रस्तावित करने के स्पष्ट निर्देश
  - नई सामग्री के लिए दस्तावेज़ीकरण मानक
  - कोड उदाहरणों के दिशानिर्देश और कमिट संदेश के मानक
  - कम्युनिटी से जुड़ने की जानकारी

#### पूरा किया गया
- **🎯 वर्कशॉप मॉड्यूल 7 (समापन)**: समापन मॉड्यूल पूरी तरह तैयार किया गया, जिसमें शामिल हैं:
  - वर्कशॉप की उपलब्धियों का विस्तृत सारांश
  - AZD, टेम्पलेट और Microsoft Foundry पर सीखी गई प्रमुख अवधारणाओं का अनुभाग
  - आगे सीखने की यात्रा जारी रखने के सुझाव
  - कठिनाई स्तरों के साथ वर्कशॉप चुनौती अभ्यास
  - कम्युनिटी प्रतिक्रिया और सहायता के लिंक

- **📚 वर्कशॉप मॉड्यूल 3 (विश्लेषण)**: सीखने के उद्देश्यों को अपडेट किया गया, जिसमें शामिल हैं:
  - MCP सर्वर के साथ GitHub Copilot सक्रिय करने के निर्देश
  - AZD टेम्पलेट फ़ोल्डर संरचना की समझ
  - कोड के रूप में इन्फ्रास्ट्रक्चर (Bicep) संगठन पैटर्न
  - व्यावहारिक लैब के निर्देश

- **🔧 वर्कशॉप मॉड्यूल 6 (हटाना)**: पूरा किया गया, जिसमें शामिल हैं:
  - संसाधन साफ़ करने और लागत प्रबंधन के उद्देश्य
  - `azd down` सुरक्षित इन्फ्रास्ट्रक्चर हटाने के लिए उपयोग
  - सॉफ़्ट-डिलीट की गई कॉग्निटिव सेवाओं को पुनर्प्राप्त करने के निर्देश
  - GitHub Copilot और Azure Portal के लिए अतिरिक्त खोजपरक संकेत

#### ठीक किया गया
- **🔗 टूटे हुए लिंक ठीक किए गए**: दस्तावेज़ के 15 से अधिक टूटे हुए आंतरिक लिंक ठीक किए गए:
  - `docs/ai-foundry/ai-model-deployment.md`: microsoft-foundry-integration.md के पाथ ठीक किए गए
  - `docs/troubleshooting/ai-troubleshooting.md`: ai-model-deployment.md और production-ai-practices.md के पाथ ठीक किए गए
  - `docs/getting-started/first-project.md`: गैर-मौजूद cicd-integration.md को deployment-guide.md से बदला गया
  - `examples/retail-scenario.md`: FAQ और समस्या निवारण गाइड के पाथ ठीक किए गए
  - `examples/container-app/microservices/README.md`: कोर्स के होम और डिप्लॉयमेंट गाइड के पाथ ठीक किए गए
  - `resources/faq.md` और `resources/glossary.md`: AI अध्याय के संदर्भ अपडेट किए गए
  - `course-outline.md`: प्रशिक्षक गाइड और AI वर्कशॉप लैब के संदर्भ ठीक किए गए

- **📅 वर्कशॉप स्थिति बैनर**: "निर्माणाधीन" से बदलकर फ़रवरी 2026 की तारीख के साथ सक्रिय वर्कशॉप स्थिति दिखाई गई

- **🔗 वर्कशॉप नेविगेशन**: वर्कशॉप README.md में ऐसे गैर-मौजूद lab-1-azd-basics फ़ोल्डर की ओर जाने वाले टूटे हुए नेविगेशन लिंक ठीक किए गए

#### बदला गया
- **वर्कशॉप प्रस्तुति**: "निर्माणाधीन" चेतावनी हटाई गई; वर्कशॉप अब पूरी है और उपयोग के लिए तैयार है
- **नेविगेशन की एकरूपता**: सुनिश्चित किया गया कि सभी वर्कशॉप मॉड्यूल में मॉड्यूलों के बीच उचित नेविगेशन हो
- **सीखने के पथ के संदर्भ**: अध्यायों के क्रॉस-रेफ़रेंस को सही microsoft-foundry पाथ इस्तेमाल करने के लिए अपडेट किया गया

#### सत्यापित
- ✅ सभी अंग्रेज़ी markdown फ़ाइलों में मान्य आंतरिक लिंक हैं
- ✅ वर्कशॉप के मॉड्यूल 0-7 सीखने के उद्देश्यों सहित पूरे हैं
- ✅ अध्यायों और मॉड्यूलों के बीच नेविगेशन सही ढंग से काम करता है
- ✅ सामग्री Microsoft AZD का उपयोग करने वाले AI डेवलपरों के लिए उपयुक्त है
- ✅ पूरी सामग्री में शुरुआती लोगों के अनुकूल भाषा और संरचना कायम रखी गई
- ✅ CONTRIBUTING.md में कम्युनिटी योगदानकर्ताओं के लिए स्पष्ट मार्गदर्शन है

#### तकनीकी कार्यान्वयन
- **लिंक सत्यापन**: स्वचालित PowerShell स्क्रिप्ट ने सभी .md आंतरिक लिंक सत्यापित किए
- **सामग्री की समीक्षा**: वर्कशॉप की पूर्णता और शुरुआती लोगों के लिए उपयुक्तता की मैन्युअल समीक्षा
- **नेविगेशन प्रणाली**: अध्याय और मॉड्यूल के लिए एकसमान नेविगेशन पैटर्न लागू किए गए

#### टिप्पणियाँ
- **दायरा**: बदलाव केवल अंग्रेज़ी दस्तावेज़ों में लागू किए गए
- **अनुवाद**: इस संस्करण में अनुवाद फ़ोल्डर अपडेट नहीं किए गए (स्वचालित अनुवाद बाद में सिंक होगा)
- **वर्कशॉप की अवधि**: पूरी वर्कशॉप अब 3-4 घंटे का व्यावहारिक शिक्षण देती है

---

### [v3.8.0] - 2025-11-19

#### उन्नत दस्तावेज़ीकरण: मॉनिटरिंग, सुरक्षा और मल्टी-एजेंट पैटर्न
**इस संस्करण में Application Insights एकीकरण, प्रमाणीकरण पैटर्न और प्रोडक्शन डिप्लॉयमेंट के लिए मल्टी-एजेंट समन्वय पर व्यापक A-ग्रेड पाठ जोड़े गए हैं.**

#### जोड़ा गया
- **📊 Application Insights एकीकरण का पाठ**: में `docs/pre-deployment/application-insights.md`:
  - स्वचालित प्रावधान के साथ AZD-केंद्रित डिप्लॉयमेंट
  - Application Insights + Log Analytics के लिए पूरी Bicep टेम्पलेट
  - कस्टम टेलीमेट्री वाले काम करने योग्य Python एप्लिकेशन (1,200+ पंक्तियाँ)
  - AI/LLM मॉनिटरिंग पैटर्न (Microsoft Foundry Models टोकन/लागत ट्रैकिंग)
  - 6 Mermaid आरेख (आर्किटेक्चर, वितरित ट्रेसिंग, टेलीमेट्री प्रवाह)
  - 3 व्यावहारिक अभ्यास (अलर्ट, डैशबोर्ड, AI मॉनिटरिंग)
  - Kusto क्वेरी के उदाहरण और लागत अनुकूलन रणनीतियाँ
  - लाइव मेट्रिक्स स्ट्रीमिंग और रीयल-टाइम डीबगिंग
  - प्रोडक्शन के लिए तैयार पैटर्न के साथ सीखने में 40-50 मिनट

- **🔐 प्रमाणीकरण और सुरक्षा पैटर्न का पाठ**: में `docs/getting-started/authsecurity.md`:
  - प्रमाणीकरण के 3 पैटर्न (कनेक्शन स्ट्रिंग, Key Vault, प्रबंधित पहचान)
  - सुरक्षित डिप्लॉयमेंट के लिए पूरी Bicep इन्फ्रास्ट्रक्चर टेम्पलेट
  - Azure SDK एकीकरण वाला Node.js एप्लिकेशन कोड
  - 3 पूरे अभ्यास (प्रबंधित पहचान सक्षम करना, उपयोगकर्ता-असाइन की गई पहचान, Key Vault रोटेशन)
  - सुरक्षा की सर्वोत्तम प्रथाएँ और RBAC कॉन्फ़िगरेशन
  - समस्या निवारण गाइड और लागत विश्लेषण
  - प्रोडक्शन के लिए तैयार पासवर्डरहित प्रमाणीकरण पैटर्न

- **🤖 मल्टी-एजेंट समन्वय पैटर्न का पाठ**: में `docs/pre-deployment/coordination-patterns.md`:
  - समन्वय के 5 पैटर्न (क्रमिक, समानांतर, पदानुक्रमित, इवेंट-आधारित, सर्वसम्मति)
  - ऑर्केस्ट्रेटर सेवा का पूरा कार्यान्वयन (Python/Flask, 1,500+ पंक्तियाँ)
  - 3 विशिष्ट एजेंट कार्यान्वयन (अनुसंधान, लेखक, संपादक)
  - संदेश कतार के लिए Service Bus एकीकरण
  - वितरित प्रणालियों के लिए Cosmos DB स्थिति प्रबंधन
  - एजेंट के परस्पर संवाद दर्शाने वाले 6 Mermaid आरेख
  - 3 उन्नत अभ्यास (टाइमआउट प्रबंधन, पुनः प्रयास तर्क, सर्किट ब्रेकर)
  - लागत का विवरण ($240-565/महीना) अनुकूलन रणनीतियों सहित
  - मॉनिटरिंग के लिए Application Insights एकीकरण

#### बेहतर बनाया गया
- **डिप्लॉयमेंट-पूर्व अध्याय**: अब इसमें व्यापक मॉनिटरिंग और समन्वय पैटर्न शामिल हैं
- **शुरुआत करें अध्याय**: पेशेवर प्रमाणीकरण पैटर्न के साथ बेहतर बनाया गया
- **प्रोडक्शन की तैयारी**: सुरक्षा से लेकर ऑब्ज़र्वेबिलिटी तक का संपूर्ण विवरण
- **कोर्स की रूपरेखा**: अध्याय 3 और 6 के नए पाठों के संदर्भ शामिल करने के लिए अपडेट किया गया

#### बदला गया
- **सीखने की प्रगति**: पूरे कोर्स में सुरक्षा और मॉनिटरिंग का बेहतर एकीकरण
- **दस्तावेज़ की गुणवत्ता**: एकसमान A-ग्रेड मानक (95-97%) नए पाठों में
- **प्रोडक्शन पैटर्न**: एंटरप्राइज़ डिप्लॉयमेंट के लिए शुरू से अंत तक का पूरा विवरण

#### बेहतर बनाया गया
- **डेवलपर अनुभव**: डेवलपमेंट से प्रोडक्शन मॉनिटरिंग तक का स्पष्ट रास्ता
- **सुरक्षा मानक**: प्रमाणीकरण और सीक्रेट प्रबंधन के पेशेवर पैटर्न
- **ऑब्ज़र्वेबिलिटी**: AZD के साथ Application Insights का पूरा एकीकरण
- **AI वर्कलोड**: Microsoft Foundry Models और मल्टी-एजेंट सिस्टम के लिए विशिष्ट मॉनिटरिंग

#### सत्यापित
- ✅ सभी पाठों में पूरा काम करने वाला कोड शामिल है (कोड के छोटे अंश नहीं)
- ✅ दृश्य रूप से सीखने के लिए Mermaid आरेख (3 पाठों में कुल 19)
- ✅ सत्यापन चरणों वाले व्यावहारिक अभ्यास (कुल 9)
- ✅ प्रोडक्शन के लिए तैयार Bicep टेम्पलेट, जिन्हें इसके ज़रिए डिप्लॉय किया जा सकता है `azd up`
- ✅ लागत विश्लेषण और अनुकूलन रणनीतियाँ
- ✅ समस्या निवारण गाइड और सर्वोत्तम प्रथाएँ
- ✅ सत्यापन कमांड के साथ ज्ञान-जाँच बिंदु

#### दस्तावेज़ीकरण ग्रेडिंग के परिणाम
- **docs/pre-deployment/application-insights.md**: - व्यापक मॉनिटरिंग गाइड
- **docs/getting-started/authsecurity.md**: - पेशेवर सुरक्षा पैटर्न
- **docs/pre-deployment/coordination-patterns.md**: - उन्नत मल्टी-एजेंट आर्किटेक्चर
- **कुल नई सामग्री**: - लगातार उच्च-गुणवत्ता के मानक

#### तकनीकी कार्यान्वयन
- **Application Insights**: Log Analytics + कस्टम टेलीमेट्री + वितरित ट्रेसिंग
- **प्रमाणीकरण**: प्रबंधित पहचान + Key Vault + RBAC पैटर्न
- **मल्टी-एजेंट**: Service Bus + Cosmos DB + Container Apps + ऑर्केस्ट्रेशन
- **मॉनिटरिंग**: लाइव मेट्रिक्स + Kusto क्वेरी + अलर्ट + डैशबोर्ड
- **लागत प्रबंधन**: सैंपलिंग रणनीतियाँ, डेटा-प्रतिधारण नीतियाँ, बजट नियंत्रण

### [v3.7.0] - 2025-11-19

#### दस्तावेज़ की गुणवत्ता में सुधार और Microsoft Foundry Models का नया उदाहरण
**यह संस्करण रिपॉज़िटरी में दस्तावेज़ की गुणवत्ता बेहतर बनाता है और gpt-4.1 चैट इंटरफ़ेस के साथ Microsoft Foundry Models का पूरा डिप्लॉयमेंट उदाहरण जोड़ता है.**

#### जोड़ा गया
- **🤖 Microsoft Foundry Models चैट उदाहरण**: में काम करने योग्य कार्यान्वयन के साथ पूरा gpt-4.1 डिप्लॉयमेंट `examples/azure-openai-chat/`:
  - Microsoft Foundry Models का पूरा इन्फ्रास्ट्रक्चर (gpt-4.1 मॉडल डिप्लॉयमेंट)
  - वार्तालाप इतिहास वाला Python कमांड-लाइन चैट इंटरफ़ेस
  - API कुंजी को सुरक्षित रूप से संग्रहीत करने के लिए Key Vault एकीकरण
  - टोकन उपयोग ट्रैकिंग और लागत का अनुमान
  - दर सीमित करना और त्रुटि प्रबंधन
  - 35-45 मिनट की डिप्लॉयमेंट गाइड वाला व्यापक README
  - प्रोडक्शन के लिए तैयार 11 फ़ाइलें (Bicep टेम्पलेट, Python ऐप, कॉन्फ़िगरेशन)
- **📚 दस्तावेज़ीकरण अभ्यास**: कॉन्फ़िगरेशन गाइड में व्यावहारिक अभ्यास जोड़े गए:
  - अभ्यास 1: बहु-पर्यावरण कॉन्फ़िगरेशन (15 मिनट)
  - अभ्यास 2: सीक्रेट प्रबंधन का अभ्यास (10 मिनट)
  - स्पष्ट सफलता मानदंड और सत्यापन चरण
- **✅ डिप्लॉयमेंट सत्यापन**: डिप्लॉयमेंट गाइड में सत्यापन अनुभाग जोड़ा गया:
  - हेल्थ चेक की प्रक्रियाएँ
  - सफलता मानदंड की चेकलिस्ट
  - सभी डिप्लॉयमेंट कमांड के अपेक्षित आउटपुट
  - समस्या निवारण का त्वरित संदर्भ

#### बेहतर बनाए गए
- **उदाहरण/README.md**: A-ग्रेड गुणवत्ता के लिए अपडेट किया गया (93%):
  - सभी संबंधित अनुभागों में azure-openai-chat जोड़ा गया
  - स्थानीय उदाहरणों की संख्या 3 से बढ़ाकर 4 की गई
  - AI एप्लिकेशन उदाहरण तालिका में जोड़ा गया
  - मध्यवर्ती उपयोगकर्ताओं के लिए त्वरित शुरुआत में शामिल किया गया
  - Microsoft Foundry टेम्पलेट अनुभाग में जोड़ा गया
  - तुलना मैट्रिक्स और तकनीक खोजने वाले अनुभाग अपडेट किए गए
- **दस्तावेज़ीकरण की गुणवत्ता**: दस्तावेज़ फ़ोल्डर में B+ (87%) → A- (92%) तक सुधार:
  - महत्वपूर्ण कमांड उदाहरणों में अपेक्षित आउटपुट जोड़े गए
  - कॉन्फ़िगरेशन परिवर्तनों के लिए सत्यापन चरण शामिल किए गए
  - व्यावहारिक अभ्यासों के साथ करके सीखने की प्रक्रिया को बेहतर बनाया गया

#### बदला गया
- **सीखने की प्रगति**: मध्यवर्ती शिक्षार्थियों के लिए AI उदाहरणों का बेहतर एकीकरण
- **दस्तावेज़ीकरण संरचना**: स्पष्ट परिणामों वाले अधिक कार्रवाई योग्य अभ्यास
- **सत्यापन प्रक्रिया**: प्रमुख वर्कफ़्लो में स्पष्ट सफलता मानदंड जोड़े गए

#### बेहतर बनाया गया
- **डेवलपर अनुभव**: Microsoft Foundry Models की तैनाती में अब 35-45 मिनट लगते हैं (जटिल विकल्पों के लिए 60-90 मिनट की तुलना में)
- **लागत पारदर्शिता**: Microsoft Foundry Models उदाहरण के लिए लागत का स्पष्ट अनुमान ($50-200/month)
- **सीखने का मार्ग**: AI डेवलपर के लिए azure-openai-chat के साथ शुरुआत का स्पष्ट बिंदु
- **दस्तावेज़ीकरण मानक**: अपेक्षित आउटपुट और सत्यापन चरणों में एकरूपता

#### सत्यापित
- ✅ Microsoft Foundry Models उदाहरण `azd up` के साथ पूरी तरह कार्यात्मक
- ✅ सभी 11 कार्यान्वयन फ़ाइलें सिंटैक्टिक रूप से सही
- ✅ README के निर्देश वास्तविक तैनाती अनुभव से मेल खाते हैं
- ✅ 8+ स्थानों पर दस्तावेज़ीकरण लिंक अपडेट किए गए
- ✅ उदाहरणों की सूची में 4 स्थानीय उदाहरणों का सटीक विवरण है
- ✅ तालिकाओं में कोई डुप्लिकेट बाहरी लिंक नहीं
- ✅ सभी नेविगेशन संदर्भ सही हैं

#### तकनीकी कार्यान्वयन
- **Microsoft Foundry Models आर्किटेक्चर**: gpt-4.1 + Key Vault + Container Apps पैटर्न
- **सुरक्षा**: Managed Identity के लिए तैयार, Key Vault में सीक्रेट
- **निगरानी**: Application Insights एकीकरण
- **लागत प्रबंधन**: टोकन ट्रैकिंग और उपयोग का अनुकूलन
- **तैनाती**: संपूर्ण सेटअप के लिए एकल `azd up` कमांड

### [v3.6.0] - 2025-11-19

#### प्रमुख अपडेट: Container App तैनाती के उदाहरण
**यह संस्करण Azure Developer CLI (AZD) का उपयोग करके कंटेनर एप्लिकेशन तैनाती के व्यापक, प्रोडक्शन-तैयार उदाहरण प्रस्तुत करता है, जिनमें पूर्ण दस्तावेज़ीकरण और सीखने के मार्ग के साथ एकीकरण शामिल है।**

#### जोड़ा गया
- **🚀 Container App के उदाहरण**: `examples/container-app/` में नए स्थानीय उदाहरण:
  - [मुख्य मार्गदर्शिका](examples/container-app/README.md): कंटेनरीकृत तैनाती, त्वरित शुरुआत, प्रोडक्शन और उन्नत पैटर्न का संपूर्ण अवलोकन
  - [सरल Flask API](../../examples/container-app/simple-flask-api): स्केल-टू-ज़ीरो, हेल्थ प्रोब, निगरानी और समस्या निवारण के साथ शुरुआती लोगों के लिए अनुकूल REST API
  - [माइक्रोसर्विसेज़ आर्किटेक्चर](../../examples/container-app/microservices): प्रोडक्शन-तैयार बहु-सेवा तैनाती (API Gateway, Product, Order, User, Notification), एसिंक्रोनस मैसेजिंग, Service Bus, Cosmos DB, Azure SQL, वितरित ट्रेसिंग, ब्लू-ग्रीन/कैनरी तैनाती
- **सर्वोत्तम अभ्यास**: कंटेनरीकृत वर्कलोड के लिए सुरक्षा, निगरानी, लागत अनुकूलन और CI/CD मार्गदर्शन
- **कोड नमूने**: संपूर्ण `azure.yaml`, Bicep टेम्पलेट और बहु-भाषा सेवा कार्यान्वयन (Python, Node.js, C#, Go)
- **परीक्षण और समस्या निवारण**: एंड-टू-एंड परीक्षण परिदृश्य, निगरानी कमांड, समस्या निवारण मार्गदर्शन

#### बदला गया
- **README.md**: "Local Examples - Container Applications" के अंतर्गत नए Container App उदाहरणों को प्रमुखता देने और उनसे लिंक करने के लिए अपडेट किया गया
- **examples/README.md**: Container App उदाहरणों को प्रमुखता देने, तुलना मैट्रिक्स प्रविष्टियाँ जोड़ने और तकनीक/आर्किटेक्चर संदर्भ अपडेट करने के लिए अपडेट किया गया
- **पाठ्यक्रम की रूपरेखा और अध्ययन मार्गदर्शिका**: संबंधित अध्यायों में नए Container App उदाहरणों और तैनाती पैटर्न का संदर्भ देने के लिए अपडेट की गई

#### सत्यापित
- ✅ सभी नए उदाहरण `azd up` के साथ तैनात किए जा सकते हैं और सर्वोत्तम अभ्यासों का पालन करते हैं
- ✅ दस्तावेज़ीकरण के क्रॉस-लिंक और नेविगेशन अपडेट किए गए
- ✅ उदाहरणों में शुरुआती से उन्नत परिदृश्य शामिल हैं, जिनमें प्रोडक्शन माइक्रोसर्विसेज़ भी हैं

#### टिप्पणियाँ
- **दायरा**: केवल अंग्रेज़ी दस्तावेज़ीकरण और उदाहरण
- **अगले चरण**: भविष्य के संस्करणों में अतिरिक्त उन्नत कंटेनर पैटर्न और CI/CD स्वचालन के साथ विस्तार

### [v3.5.0] - 2025-11-19

#### उत्पाद का पुनर्ब्रांडिंग: Microsoft Foundry
**यह संस्करण Microsoft के आधिकारिक पुनर्ब्रांडिंग को दर्शाते हुए, सभी अंग्रेज़ी दस्तावेज़ीकरण में उत्पाद का नाम "Microsoft Foundry" से बदलकर "Microsoft Foundry" करने का व्यापक बदलाव लागू करता है।**

#### बदला गया
- **🔄 उत्पाद के नाम का अपडेट**: "Microsoft Foundry" से "Microsoft Foundry" में पूर्ण पुनर्ब्रांडिंग
  - `docs/` फ़ोल्डर में अंग्रेज़ी दस्तावेज़ीकरण के सभी संदर्भ अपडेट किए गए
  - फ़ोल्डर का नाम बदला गया: `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - फ़ाइल का नाम बदला गया: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - कुल: 7 दस्तावेज़ीकरण फ़ाइलों में सामग्री के 23 संदर्भ अपडेट किए गए

- **📁 फ़ोल्डर संरचना में बदलाव**:
  - `docs/ai-foundry/` का नाम बदलकर `docs/microsoft-foundry/` किया गया
  - नई फ़ोल्डर संरचना दर्शाने के लिए सभी क्रॉस-रेफ़रेंस अपडेट किए गए
  - सभी दस्तावेज़ीकरण में नेविगेशन लिंक सत्यापित किए गए

- **📄 फ़ाइलों के नाम बदले गए**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - नए फ़ाइल नाम का संदर्भ देने के लिए सभी आंतरिक लिंक अपडेट किए गए

#### अपडेट की गई फ़ाइलें
- **अध्याय का दस्तावेज़ीकरण** (7 फ़ाइलें):
  - `docs/microsoft-foundry/ai-model-deployment.md` - नेविगेशन लिंक के 3 अपडेट
  - `docs/microsoft-foundry/ai-workshop-lab.md` - उत्पाद के नाम के 4 संदर्भ अपडेट किए गए
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - पहले से ही Microsoft Foundry का उपयोग कर रहा है (पिछले अपडेट से)
  - `docs/microsoft-foundry/production-ai-practices.md` - 3 संदर्भ अपडेट किए गए (अवलोकन, समुदाय की प्रतिक्रिया, दस्तावेज़ीकरण)
  - `docs/getting-started/azd-basics.md` - क्रॉस-रेफ़रेंस लिंक के 4 अपडेट
  - `docs/getting-started/first-project.md` - अध्याय नेविगेशन लिंक के 2 अपडेट
  - `docs/getting-started/installation.md` - अगले अध्याय के लिंक के 2 अपडेट
  - `docs/troubleshooting/ai-troubleshooting.md` - 3 संदर्भ अपडेट किए गए (नेविगेशन, Discord समुदाय)
  - `docs/troubleshooting/common-issues.md` - नेविगेशन लिंक का 1 अपडेट
  - `docs/troubleshooting/debugging.md` - नेविगेशन लिंक का 1 अपडेट

- **पाठ्यक्रम संरचना की फ़ाइलें** (2 फ़ाइलें):
  - `README.md` - 17 संदर्भ अपडेट किए गए (पाठ्यक्रम का अवलोकन, अध्याय के शीर्षक, टेम्पलेट अनुभाग, समुदाय की जानकारी)
  - `course-outline.md` - 14 संदर्भ अपडेट किए गए (अवलोकन, सीखने के उद्देश्य, अध्याय संसाधन)

#### सत्यापित
- ✅ अंग्रेज़ी दस्तावेज़ों में "ai-foundry" फ़ोल्डर पथ का कोई शेष संदर्भ नहीं
- ✅ अंग्रेज़ी दस्तावेज़ों में "Microsoft Foundry" उत्पाद नाम का कोई शेष संदर्भ नहीं
- ✅ नई फ़ोल्डर संरचना के साथ सभी नेविगेशन लिंक काम करते हैं
- ✅ फ़ाइलों और फ़ोल्डरों के नाम सफलतापूर्वक बदले गए
- ✅ अध्यायों के बीच क्रॉस-रेफ़रेंस सत्यापित किए गए

#### टिप्पणियाँ
- **दायरा**: बदलाव केवल `docs/` फ़ोल्डर के अंग्रेज़ी दस्तावेज़ीकरण में लागू किए गए
- **अनुवाद**: इस संस्करण में अनुवाद फ़ोल्डर (`translations/`) अपडेट नहीं किए गए
- **कार्यशाला**: इस संस्करण में कार्यशाला सामग्री (`workshop/`) अपडेट नहीं की गई
- **उदाहरण**: उदाहरण फ़ाइलों में अभी भी पुराने नामकरण का संदर्भ हो सकता है (भविष्य के अपडेट में संबोधित किया जाएगा)
- **बाहरी लिंक**: बाहरी URL और GitHub रिपॉज़िटरी संदर्भ अपरिवर्तित हैं

#### योगदानकर्ताओं के लिए माइग्रेशन मार्गदर्शिका
यदि आपकी स्थानीय शाखाओं या दस्तावेज़ीकरण में पुरानी संरचना का संदर्भ है:
1. फ़ोल्डर संदर्भ अपडेट करें: `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. फ़ाइल संदर्भ अपडेट करें: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. उत्पाद का नाम बदलें: "Microsoft Foundry" → "Microsoft Foundry"
4. सत्यापित करें कि सभी आंतरिक दस्तावेज़ीकरण लिंक अभी भी काम करते हैं

---

### [v3.4.0] - 2025-10-24

#### इन्फ्रास्ट्रक्चर प्रीव्यू और सत्यापन में सुधार
**यह संस्करण Azure Developer CLI की नई प्रीव्यू सुविधा के लिए व्यापक समर्थन प्रस्तुत करता है और कार्यशाला में उपयोगकर्ता अनुभव को बेहतर बनाता है।**

#### जोड़ा गया
- **🧪 azd provision --preview सुविधा का दस्तावेज़ीकरण**: नई इन्फ्रास्ट्रक्चर प्रीव्यू क्षमता का व्यापक विवरण
  - चीट शीट में कमांड संदर्भ और उपयोग के उदाहरण
  - उपयोग के मामलों और लाभों के साथ प्राविज़निंग मार्गदर्शिका में विस्तृत एकीकरण
  - अधिक सुरक्षित तैनाती सत्यापन के लिए प्री-फ़्लाइट जाँच का एकीकरण
  - सुरक्षा-प्रथम तैनाती अभ्यासों के साथ शुरुआत करने की मार्गदर्शिका के अपडेट
- **🚧 कार्यशाला स्थिति बैनर**: कार्यशाला की विकास स्थिति दर्शाने वाला पेशेवर HTML बैनर
  - स्पष्ट उपयोगकर्ता संचार के लिए निर्माण-संकेतकों वाला ग्रेडिएंट डिज़ाइन
  - पारदर्शिता के लिए अंतिम अपडेट का टाइमस्टैम्प
  - सभी प्रकार के उपकरणों के लिए मोबाइल-अनुकूल डिज़ाइन

#### बेहतर बनाया गया
- **इन्फ्रास्ट्रक्चर सुरक्षा**: तैनाती दस्तावेज़ीकरण में प्रीव्यू कार्यक्षमता का एकीकरण
- **तैनाती-पूर्व सत्यापन**: स्वचालित स्क्रिप्ट में अब इन्फ्रास्ट्रक्चर प्रीव्यू परीक्षण शामिल हैं
- **डेवलपर वर्कफ़्लो**: सर्वोत्तम अभ्यास के रूप में प्रीव्यू शामिल करने के लिए कमांड क्रम अपडेट किए गए
- **कार्यशाला अनुभव**: सामग्री की विकास स्थिति के बारे में उपयोगकर्ताओं के लिए स्पष्ट अपेक्षाएँ तय की गईं

#### बदला गया
- **तैनाती के सर्वोत्तम अभ्यास**: प्रीव्यू-प्रथम वर्कफ़्लो अब अनुशंसित तरीका है
- **दस्तावेज़ीकरण प्रवाह**: सीखने की प्रक्रिया में इन्फ्रास्ट्रक्चर सत्यापन को पहले रखा गया
- **कार्यशाला प्रस्तुति**: स्पष्ट विकास समयरेखा के साथ पेशेवर स्थिति संचार

#### बेहतर बनाया गया
- **सुरक्षा-प्रथम दृष्टिकोण**: अब तैनाती से पहले इन्फ्रास्ट्रक्चर परिवर्तनों को सत्यापित किया जा सकता है
- **टीम सहयोग**: समीक्षा और अनुमोदन के लिए प्रीव्यू परिणाम साझा किए जा सकते हैं
- **लागत जागरूकता**: प्राविज़निंग से पहले संसाधन लागत की बेहतर समझ
- **जोखिम न्यूनीकरण**: अग्रिम सत्यापन के ज़रिए तैनाती विफलताओं में कमी

#### तकनीकी कार्यान्वयन
- **बहु-दस्तावेज़ एकीकरण**: प्रीव्यू सुविधा का दस्तावेज़ीकरण 4 प्रमुख फ़ाइलों में किया गया
- **कमांड पैटर्न**: पूरे दस्तावेज़ीकरण में एकसमान सिंटैक्स और उदाहरण
- **सर्वोत्तम अभ्यास का एकीकरण**: सत्यापन वर्कफ़्लो और स्क्रिप्ट में प्रीव्यू शामिल
- **दृश्य संकेतक**: आसानी से पहचानने के लिए स्पष्ट NEW सुविधा चिह्न

#### कार्यशाला इन्फ्रास्ट्रक्चर
- **स्थिति संचार**: ग्रेडिएंट स्टाइलिंग वाला पेशेवर HTML बैनर
- **उपयोगकर्ता अनुभव**: स्पष्ट विकास स्थिति से भ्रम की संभावना कम होती है
- **पेशेवर प्रस्तुति**: अपेक्षाएँ तय करते हुए रिपॉज़िटरी की विश्वसनीयता बनाए रखता है
- **समयरेखा पारदर्शिता**: जवाबदेही के लिए अक्टूबर 2025 का अंतिम अपडेट टाइमस्टैम्प

### [v3.3.0] - 2025-09-24

#### बेहतर कार्यशाला सामग्री और इंटरैक्टिव शिक्षण अनुभव
**यह संस्करण ब्राउज़र-आधारित इंटरैक्टिव मार्गदर्शिकाओं और संरचित सीखने के मार्गों के साथ व्यापक कार्यशाला सामग्री प्रस्तुत करता है।**

#### जोड़ा गया
- **🎥 इंटरैक्टिव कार्यशाला मार्गदर्शिका**: MkDocs प्रीव्यू क्षमता के साथ ब्राउज़र-आधारित कार्यशाला अनुभव
- **📝 संरचित कार्यशाला निर्देश**: खोज से अनुकूलन तक 7-चरणीय निर्देशित सीखने का मार्ग
  - 0-Introduction: कार्यशाला का अवलोकन और सेटअप
  - 1-Select-AI-Template: टेम्पलेट खोजने और चुनने की प्रक्रिया
  - 2-Validate-AI-Template: तैनाती और सत्यापन प्रक्रियाएँ
  - 3-Deconstruct-AI-Template: टेम्पलेट आर्किटेक्चर को समझना
  - 4-Configure-AI-Template: कॉन्फ़िगरेशन और अनुकूलन
  - 5-Customize-AI-Template: उन्नत संशोधन और पुनरावृत्तियाँ
  - 6-Teardown-Infrastructure: सफ़ाई और संसाधन प्रबंधन
  - 7-Wrap-up: सारांश और अगले चरण
- **🛠️ कार्यशाला टूलिंग**: बेहतर सीखने के अनुभव के लिए Material थीम वाला MkDocs कॉन्फ़िगरेशन
- **🎯 करके सीखने का मार्ग**: 3-चरणीय कार्यप्रणाली (खोज → तैनाती → अनुकूलन)
- **📱 GitHub Codespaces एकीकरण**: सहज विकास परिवेश सेटअप

#### बेहतर बनाया गया
- **AI कार्यशाला लैब**: 2-3 घंटे के व्यापक संरचित सीखने के अनुभव के साथ विस्तारित
- **कार्यशाला दस्तावेज़ीकरण**: नेविगेशन और दृश्य सहायक सामग्री के साथ पेशेवर प्रस्तुति
- **सीखने की प्रगति**: टेम्पलेट चयन से प्रोडक्शन तैनाती तक स्पष्ट चरण-दर-चरण मार्गदर्शन
- **डेवलपर अनुभव**: सुव्यवस्थित विकास वर्कफ़्लो के लिए एकीकृत टूलिंग

#### बेहतर बनाया गया
- **सुलभता**: खोज, कॉपी कार्यक्षमता और थीम टॉगल वाला ब्राउज़र-आधारित इंटरफ़ेस
- **अपनी गति से सीखना**: अलग-अलग सीखने की गति के अनुरूप लचीली कार्यशाला संरचना
- **व्यावहारिक उपयोग**: वास्तविक दुनिया के AI टेम्पलेट तैनाती परिदृश्य
- **समुदाय एकीकरण**: कार्यशाला सहायता और सहयोग के लिए Discord एकीकरण

#### कार्यशाला की सुविधाएँ
- **अंतर्निहित खोज**: कीवर्ड और पाठों को तुरंत खोजना
- **कोड ब्लॉक कॉपी करें**: सभी कोड उदाहरणों के लिए होवर-करके-कॉपी करने की कार्यक्षमता
- **थीम टॉगल**: अलग-अलग पसंद के लिए डार्क/लाइट मोड समर्थन
- **दृश्य सामग्री**: बेहतर समझ के लिए स्क्रीनशॉट और आरेख
- **सहायता एकीकरण**: समुदाय से सहायता के लिए सीधे Discord पर पहुँच

### [v3.2.0] - 2025-09-17

#### प्रमुख नेविगेशन पुनर्गठन और अध्याय-आधारित सीखने की प्रणाली
**यह संस्करण पूरे रिपॉज़िटरी में बेहतर नेविगेशन के साथ अध्याय-आधारित सीखने की एक व्यापक संरचना प्रस्तुत करता है।**

#### जोड़ा गया
- **📚 अध्याय-आधारित सीखने की प्रणाली**: पूरे पाठ्यक्रम को 8 क्रमिक शिक्षण अध्यायों में पुनर्गठित किया गया
  - अध्याय 1: आधारभूत जानकारी और त्वरित शुरुआत (⭐ - 30-45 मिनट)
  - अध्याय 2: AI-प्रथम विकास (⭐⭐ - 1-2 घंटे)
  - अध्याय 3: कॉन्फ़िगरेशन और प्रमाणीकरण (⭐⭐ - 45-60 मिनट)
  - अध्याय 4: कोड के रूप में इन्फ्रास्ट्रक्चर और तैनाती (⭐⭐⭐ - 1-1.5 घंटे)
  - अध्याय 5: बहु-एजेंट AI समाधान (⭐⭐⭐⭐ - 2-3 घंटे)
  - अध्याय 6: तैनाती-पूर्व सत्यापन और योजना (⭐⭐ - 1 घंटा)
  - अध्याय 7: समस्या निवारण और डीबगिंग (⭐⭐ - 1-1.5 घंटे)
  - अध्याय 8: प्रोडक्शन और एंटरप्राइज़ पैटर्न (⭐⭐⭐⭐ - 2-3 घंटे)
- **📚 व्यापक नेविगेशन प्रणाली**: सभी दस्तावेज़ीकरण में एकसमान नेविगेशन हेडर और फ़ूटर
- **🎯 प्रगति ट्रैकिंग**: पाठ्यक्रम पूरा करने की चेकलिस्ट और सीखने के सत्यापन की प्रणाली
- **🗺️ सीखने के मार्ग का मार्गदर्शन**: अनुभव के विभिन्न स्तरों और लक्ष्यों के लिए स्पष्ट शुरुआत बिंदु
- **🔗 क्रॉस-रेफ़रेंस नेविगेशन**: संबंधित अध्याय और पूर्वापेक्षाएँ स्पष्ट रूप से लिंक की गईं

#### बेहतर बनाया गया
- **README संरचना**: अध्याय-आधारित संगठन वाले संरचित शिक्षण मंच में रूपांतरित
- **दस्तावेज़ीकरण नेविगेशन**: अब हर पृष्ठ में अध्याय का संदर्भ और प्रगति संबंधी मार्गदर्शन शामिल है
- **टेम्पलेट संगठन**: उदाहरणों और टेम्पलेट को उपयुक्त शिक्षण अध्यायों से जोड़ा गया
- **संसाधन एकीकरण**: चीट शीट, अक्सर पूछे जाने वाले प्रश्न और अध्ययन मार्गदर्शिकाएँ संबंधित अध्यायों से जोड़ी गईं
- **कार्यशाला एकीकरण**: करके सीखने वाली लैब को कई अध्यायों के सीखने के उद्देश्यों से जोड़ा गया

#### बदला गया
- **अधिगम प्रगति**: रैखिक दस्तावेज़ीकरण से लचीले अध्याय-आधारित अधिगम की ओर बढ़ना
- **कॉन्फ़िगरेशन का स्थान**: बेहतर अधिगम प्रवाह के लिए कॉन्फ़िगरेशन गाइड को अध्याय 3 में स्थानांतरित किया गया
- **AI सामग्री एकीकरण**: अधिगम यात्रा के दौरान AI-विशिष्ट सामग्री का बेहतर एकीकरण
- **प्रोडक्शन सामग्री**: एंटरप्राइज़ शिक्षार्थियों के लिए उन्नत पैटर्न को अध्याय 8 में समेकित किया गया

#### सुधार
- **उपयोगकर्ता अनुभव**: स्पष्ट नेविगेशन ब्रेडक्रंब और अध्याय प्रगति संकेतक
- **सुलभता**: पाठ्यक्रम में आसानी से आगे बढ़ने के लिए सुसंगत नेविगेशन पैटर्न
- **पेशेवर प्रस्तुति**: अकादमिक और कॉर्पोरेट प्रशिक्षण के लिए उपयुक्त विश्वविद्यालय-शैली की पाठ्यक्रम संरचना
- **अधिगम दक्षता**: बेहतर संगठन के माध्यम से प्रासंगिक सामग्री खोजने में लगने वाला समय कम किया गया

#### तकनीकी कार्यान्वयन
- **नेविगेशन हेडर**: 40+ दस्तावेज़ीकरण फ़ाइलों में अध्याय नेविगेशन को मानकीकृत किया गया
- **फ़ुटर नेविगेशन**: प्रगति के लिए सुसंगत मार्गदर्शन और अध्याय पूर्णता संकेतक
- **क्रॉस-लिंकिंग**: संबंधित अवधारणाओं को जोड़ने वाली व्यापक आंतरिक लिंकिंग प्रणाली
- **अध्याय मैपिंग**: टेम्पलेट और उदाहरण अधिगम उद्देश्यों के साथ स्पष्ट रूप से संबद्ध

#### अध्ययन मार्गदर्शिका संवर्द्धन
- **📚 व्यापक अधिगम उद्देश्य**: 8-अध्याय प्रणाली के अनुरूप अध्ययन मार्गदर्शिका को पुनर्गठित किया गया
- **🎯 अध्याय-आधारित मूल्यांकन**: प्रत्येक अध्याय में विशिष्ट अधिगम उद्देश्य और व्यावहारिक अभ्यास शामिल हैं
- **📋 प्रगति ट्रैकिंग**: मापने योग्य परिणामों और पूर्णता चेकलिस्ट के साथ साप्ताहिक अधिगम अनुसूची
- **❓ मूल्यांकन प्रश्न**: पेशेवर परिणामों के साथ प्रत्येक अध्याय के लिए ज्ञान सत्यापन प्रश्न
- **🛠️ व्यावहारिक अभ्यास**: वास्तविक डिप्लॉयमेंट परिदृश्यों और समस्या निवारण के साथ व्यावहारिक गतिविधियाँ
- **📊 कौशल प्रगति**: करियर विकास पर ध्यान देते हुए बुनियादी अवधारणाओं से एंटरप्राइज़ पैटर्न तक स्पष्ट उन्नति
- **🎓 प्रमाणन ढाँचा**: पेशेवर विकास के परिणाम और सामुदायिक मान्यता प्रणाली
- **⏱️ समय-सीमा प्रबंधन**: माइलस्टोन सत्यापन के साथ संरचित 10-सप्ताह की अधिगम योजना

### [v3.1.0] - 2025-09-17

#### उन्नत मल्टी-एजेंट AI समाधान
**यह संस्करण बेहतर एजेंट नामकरण और उन्नत दस्तावेज़ीकरण के साथ मल्टी-एजेंट रिटेल समाधान में सुधार करता है।**

#### बदला गया
- **मल्टी-एजेंट शब्दावली**: स्पष्ट समझ के लिए रिटेल मल्टी-एजेंट समाधान में "Cora agent" को "Customer agent" से बदला गया
- **एजेंट आर्किटेक्चर**: सुसंगत "Customer agent" नामकरण का उपयोग करने के लिए सभी दस्तावेज़ीकरण, ARM टेम्पलेट और कोड उदाहरण अपडेट किए गए
- **कॉन्फ़िगरेशन उदाहरण**: अपडेट किए गए नामकरण नियमों के साथ एजेंट कॉन्फ़िगरेशन पैटर्न को आधुनिक बनाया गया
- **दस्तावेज़ीकरण में एकरूपता**: सुनिश्चित किया गया कि सभी संदर्भों में पेशेवर, वर्णनात्मक एजेंट नामों का उपयोग हो

#### संवर्द्धित
- **ARM टेम्पलेट पैकेज**: Customer agent संदर्भों के साथ retail-multiagent-arm-template अपडेट किया गया
- **आर्किटेक्चर आरेख**: अपडेट किए गए एजेंट नामकरण के साथ Mermaid आरेखों को ताज़ा किया गया
- **कोड उदाहरण**: Python क्लास और कार्यान्वयन उदाहरण अब CustomerAgent नामकरण का उपयोग करते हैं
- **एनवायरनमेंट वेरिएबल**: सभी डिप्लॉयमेंट स्क्रिप्ट को CUSTOMER_AGENT_NAME नियमों का उपयोग करने के लिए अपडेट किया गया

#### सुधार
- **डेवलपर अनुभव**: दस्तावेज़ीकरण में अधिक स्पष्ट एजेंट भूमिकाएँ और ज़िम्मेदारियाँ
- **प्रोडक्शन तत्परता**: एंटरप्राइज़ नामकरण नियमों के साथ बेहतर तालमेल
- **अधिगम सामग्री**: शैक्षिक उद्देश्यों के लिए अधिक सहज एजेंट नामकरण
- **टेम्पलेट उपयोगिता**: एजेंट के कार्यों और डिप्लॉयमेंट पैटर्न को समझना सरल बनाया गया

#### तकनीकी विवरण
- CustomerAgent संदर्भों के साथ Mermaid आर्किटेक्चर आरेख अपडेट किए गए
- Python उदाहरणों में CoraAgent क्लास नामों को CustomerAgent से बदला गया
- "customer" एजेंट प्रकार का उपयोग करने के लिए ARM टेम्पलेट JSON कॉन्फ़िगरेशन संशोधित किए गए
- एनवायरनमेंट वेरिएबल को CORA_AGENT_* से CUSTOMER_AGENT_* पैटर्न में अपडेट किया गया
- सभी डिप्लॉयमेंट कमांड और कंटेनर कॉन्फ़िगरेशन ताज़ा किए गए

### [v3.0.0] - 2025-09-12

#### प्रमुख बदलाव - AI डेवलपर पर केंद्रित और Microsoft Foundry एकीकरण
**यह संस्करण Microsoft Foundry एकीकरण के साथ रिपॉज़िटरी को एक व्यापक AI-केंद्रित अधिगम संसाधन में बदलता है।**

#### जोड़ा गया
- **🤖 AI-प्रथम अधिगम पथ**: AI डेवलपर और इंजीनियर को प्राथमिकता देने के लिए पूर्ण पुनर्गठन
- **Microsoft Foundry एकीकरण गाइड**: AZD को Microsoft Foundry सेवाओं से जोड़ने के लिए व्यापक दस्तावेज़ीकरण
- **AI मॉडल डिप्लॉयमेंट पैटर्न**: मॉडल चयन, कॉन्फ़िगरेशन और प्रोडक्शन डिप्लॉयमेंट रणनीतियों को शामिल करने वाली विस्तृत गाइड
- **AI वर्कशॉप लैब**: AI एप्लिकेशन को AZD-डिप्लॉय करने योग्य समाधानों में बदलने के लिए 2-3 घंटे की व्यावहारिक वर्कशॉप
- **प्रोडक्शन AI की सर्वोत्तम प्रथाएँ**: AI वर्कलोड को स्केल करने, मॉनिटर करने और सुरक्षित करने के लिए एंटरप्राइज़-तैयार पैटर्न
- **AI-विशिष्ट समस्या निवारण गाइड**: Microsoft Foundry Models, Cognitive Services और AI डिप्लॉयमेंट समस्याओं के लिए व्यापक समस्या निवारण
- **AI टेम्पलेट गैलरी**: जटिलता रेटिंग के साथ Microsoft Foundry टेम्पलेट का विशेष संग्रह
- **वर्कशॉप सामग्री**: व्यावहारिक लैब और संदर्भ सामग्री के साथ संपूर्ण वर्कशॉप संरचना

#### संवर्द्धित
- **README संरचना**: Microsoft Foundry Discord के 45% सामुदायिक रुचि डेटा के साथ AI डेवलपर पर केंद्रित
- **अधिगम पथ**: छात्रों और DevOps इंजीनियरों के पारंपरिक पथों के साथ AI डेवलपर के लिए समर्पित यात्रा
- **टेम्पलेट सुझाव**: azure-search-openai-demo, contoso-chat, और openai-chat-app-quickstart सहित विशेष AI टेम्पलेट
- **सामुदायिक एकीकरण**: AI-विशिष्ट चैनल और चर्चाओं के साथ बेहतर Discord सामुदायिक सहायता

#### सुरक्षा और प्रोडक्शन पर ध्यान
- **मैनेज्ड आइडेंटिटी पैटर्न**: AI-विशिष्ट प्रमाणीकरण और सुरक्षा कॉन्फ़िगरेशन
- **लागत अनुकूलन**: AI वर्कलोड के लिए टोकन उपयोग ट्रैकिंग और बजट नियंत्रण
- **मल्टी-रीजन डिप्लॉयमेंट**: वैश्विक AI एप्लिकेशन डिप्लॉयमेंट की रणनीतियाँ
- **प्रदर्शन मॉनिटरिंग**: AI-विशिष्ट मेट्रिक्स और Application Insights एकीकरण

#### दस्तावेज़ीकरण की गुणवत्ता
- **रैखिक पाठ्यक्रम संरचना**: शुरुआती से उन्नत AI डिप्लॉयमेंट पैटर्न तक तार्किक प्रगति
- **सत्यापित URL**: सभी बाहरी रिपॉज़िटरी लिंक सत्यापित और सुलभ
- **संपूर्ण संदर्भ**: सभी आंतरिक दस्तावेज़ीकरण लिंक सत्यापित और कार्यशील
- **प्रोडक्शन-तैयार**: वास्तविक दुनिया के उदाहरणों के साथ एंटरप्राइज़ डिप्लॉयमेंट पैटर्न

### [v2.0.0] - 2025-09-09

#### प्रमुख बदलाव - रिपॉज़िटरी पुनर्गठन और पेशेवर संवर्द्धन
**यह संस्करण रिपॉज़िटरी संरचना और सामग्री प्रस्तुति में महत्वपूर्ण बदलाव दर्शाता है।**

#### जोड़ा गया
- **संरचित अधिगम ढाँचा**: अब सभी दस्तावेज़ीकरण पृष्ठों में परिचय, अधिगम लक्ष्य और अधिगम परिणाम अनुभाग शामिल हैं
- **नेविगेशन प्रणाली**: निर्देशित अधिगम प्रगति के लिए सभी दस्तावेज़ीकरण में पिछले/अगले पाठ के लिंक जोड़े गए
- **अध्ययन मार्गदर्शिका**: अधिगम उद्देश्यों, अभ्यासों और मूल्यांकन सामग्री सहित व्यापक study-guide.md
- **पेशेवर प्रस्तुति**: बेहतर सुलभता और पेशेवर रूप के लिए सभी इमोजी आइकन हटाए गए
- **उन्नत सामग्री संरचना**: अधिगम सामग्री के संगठन और प्रवाह में सुधार किया गया

#### बदला गया
- **दस्तावेज़ीकरण प्रारूप**: अधिगम-केंद्रित सुसंगत संरचना के साथ सभी दस्तावेज़ीकरण को मानकीकृत किया गया
- **नेविगेशन प्रवाह**: सभी अधिगम सामग्री में तार्किक प्रगति लागू की गई
- **सामग्री प्रस्तुति**: स्पष्ट, पेशेवर फ़ॉर्मेटिंग के लिए सजावटी तत्व हटाए गए
- **लिंक संरचना**: नई नेविगेशन प्रणाली का समर्थन करने के लिए सभी आंतरिक लिंक अपडेट किए गए

#### सुधार
- **सुलभता**: स्क्रीन रीडर के साथ बेहतर संगतता के लिए इमोजी पर निर्भरता हटाई गई
- **पेशेवर रूप**: एंटरप्राइज़ अधिगम के लिए उपयुक्त स्वच्छ, अकादमिक-शैली की प्रस्तुति
- **अधिगम अनुभव**: प्रत्येक पाठ के स्पष्ट उद्देश्यों और परिणामों के साथ संरचित दृष्टिकोण
- **सामग्री संगठन**: संबंधित विषयों के बीच बेहतर तार्किक प्रवाह और जुड़ाव

### [v1.0.0] - 2025-09-09

#### प्रारंभिक रिलीज़ - व्यापक AZD अधिगम रिपॉज़िटरी

#### जोड़ा गया
- **मुख्य दस्तावेज़ीकरण संरचना**
  - शुरुआत करने के लिए गाइड की संपूर्ण शृंखला
  - डिप्लॉयमेंट और प्रोविज़निंग का व्यापक दस्तावेज़ीकरण
  - विस्तृत समस्या निवारण संसाधन और डीबगिंग गाइड
  - डिप्लॉयमेंट-पूर्व सत्यापन टूल और प्रक्रियाएँ

- **शुरुआत करें मॉड्यूल**
  - AZD की मूल बातें: मुख्य अवधारणाएँ और शब्दावली
  - इंस्टॉलेशन गाइड: प्लेटफ़ॉर्म-विशिष्ट सेटअप निर्देश
  - कॉन्फ़िगरेशन गाइड: एनवायरनमेंट सेटअप और प्रमाणीकरण
  - पहला प्रोजेक्ट ट्यूटोरियल: चरण-दर-चरण व्यावहारिक अधिगम

- **डिप्लॉयमेंट और प्रोविज़निंग मॉड्यूल**
  - डिप्लॉयमेंट गाइड: संपूर्ण वर्कफ़्लो दस्तावेज़ीकरण
  - प्रोविज़निंग गाइड: Bicep के साथ कोड के रूप में इन्फ्रास्ट्रक्चर
  - प्रोडक्शन डिप्लॉयमेंट के लिए सर्वोत्तम प्रथाएँ
  - मल्टी-सर्विस आर्किटेक्चर पैटर्न

- **डिप्लॉयमेंट-पूर्व सत्यापन मॉड्यूल**
  - क्षमता नियोजन: Azure संसाधनों की उपलब्धता का सत्यापन
  - SKU चयन: सर्विस टियर के लिए व्यापक मार्गदर्शन
  - प्री-फ़्लाइट जाँच: स्वचालित सत्यापन स्क्रिप्ट (PowerShell और Bash)
  - लागत अनुमान और बजट नियोजन टूल

- **समस्या निवारण मॉड्यूल**
  - सामान्य समस्याएँ: अक्सर आने वाली समस्याएँ और समाधान
  - डीबगिंग गाइड: व्यवस्थित समस्या निवारण कार्यप्रणालियाँ
  - उन्नत निदान तकनीकें और टूल
  - प्रदर्शन मॉनिटरिंग और अनुकूलन

- **संसाधन और संदर्भ**
  - कमांड चीट शीट: आवश्यक कमांड के लिए त्वरित संदर्भ
  - शब्दावली: व्यापक शब्दावली और संक्षिप्त रूपों की परिभाषाएँ
  - FAQ: सामान्य प्रश्नों के विस्तृत उत्तर
  - बाहरी संसाधनों के लिंक और सामुदायिक संपर्क

- **उदाहरण और टेम्पलेट**
  - सरल वेब एप्लिकेशन उदाहरण
  - स्थिर वेबसाइट डिप्लॉयमेंट टेम्पलेट
  - कंटेनर एप्लिकेशन कॉन्फ़िगरेशन
  - डेटाबेस एकीकरण पैटर्न
  - माइक्रोसर्विसेज़ आर्किटेक्चर उदाहरण
  - सर्वरलेस फ़ंक्शन कार्यान्वयन

#### सुविधाएँ
- **मल्टी-प्लेटफ़ॉर्म सहायता**: Windows, macOS और Linux के लिए इंस्टॉलेशन और कॉन्फ़िगरेशन गाइड
- **विभिन्न कौशल स्तर**: छात्रों से लेकर पेशेवर डेवलपर तक के लिए तैयार की गई सामग्री
- **व्यावहारिक ध्यान**: व्यावहारिक उदाहरण और वास्तविक दुनिया के परिदृश्य
- **व्यापक कवरेज**: बुनियादी अवधारणाओं से उन्नत एंटरप्राइज़ पैटर्न तक
- **सुरक्षा-प्रथम दृष्टिकोण**: पूरी सामग्री में एकीकृत सुरक्षा की सर्वोत्तम प्रथाएँ
- **लागत अनुकूलन**: लागत-प्रभावी डिप्लॉयमेंट और संसाधन प्रबंधन के लिए मार्गदर्शन

#### दस्तावेज़ीकरण की गुणवत्ता
- **विस्तृत कोड उदाहरण**: व्यावहारिक, परीक्षित कोड नमूने
- **चरण-दर-चरण निर्देश**: स्पष्ट, कार्रवाई योग्य मार्गदर्शन
- **व्यापक त्रुटि प्रबंधन**: सामान्य समस्याओं के लिए समस्या निवारण
- **सर्वोत्तम प्रथाओं का एकीकरण**: उद्योग मानक और सुझाव
- **संस्करण संगतता**: नवीनतम Azure सेवाओं और azd सुविधाओं के साथ अद्यतन

## भविष्य के लिए नियोजित संवर्द्धन

### संस्करण 3.1.0 (नियोजित)
#### AI प्लेटफ़ॉर्म विस्तार
- **मल्टी-मॉडल सहायता**: Hugging Face, Azure Machine Learning और कस्टम मॉडल के लिए एकीकरण पैटर्न
- **AI एजेंट फ़्रेमवर्क**: LangChain, Semantic Kernel और AutoGen डिप्लॉयमेंट के लिए टेम्पलेट
- **उन्नत RAG पैटर्न**: Azure AI Search के अलावा वेक्टर डेटाबेस विकल्प (Pinecone, Weaviate, आदि)
- **AI ऑब्ज़र्वेबिलिटी**: मॉडल प्रदर्शन, टोकन उपयोग और प्रतिक्रिया गुणवत्ता के लिए उन्नत मॉनिटरिंग

#### डेवलपर अनुभव
- **VS Code एक्सटेंशन**: एकीकृत AZD + Microsoft Foundry डेवलपमेंट अनुभव
- **GitHub Copilot एकीकरण**: AI-सहायता प्राप्त AZD टेम्पलेट जनरेशन
- **इंटरैक्टिव ट्यूटोरियल**: AI परिदृश्यों के लिए स्वचालित सत्यापन वाले व्यावहारिक कोडिंग अभ्यास
- **वीडियो सामग्री**: AI डिप्लॉयमेंट पर केंद्रित दृश्य शिक्षार्थियों के लिए पूरक वीडियो ट्यूटोरियल

### संस्करण 4.0.0 (नियोजित)
#### एंटरप्राइज़ AI पैटर्न
- **शासन ढाँचा**: AI मॉडल शासन, अनुपालन और ऑडिट ट्रेल
- **मल्टी-टेनेंट AI**: पृथक AI सेवाओं के साथ अनेक ग्राहकों को सेवा देने के पैटर्न
- **एज AI डिप्लॉयमेंट**: Azure IoT Edge और कंटेनर इंस्टेंस के साथ एकीकरण
- **हाइब्रिड क्लाउड AI**: AI वर्कलोड के लिए मल्टी-क्लाउड और हाइब्रिड डिप्लॉयमेंट पैटर्न

#### उन्नत सुविधाएँ
- **AI पाइपलाइन स्वचालन**: Azure Machine Learning पाइपलाइन के साथ MLOps एकीकरण
- **उन्नत सुरक्षा**: ज़ीरो-ट्रस्ट पैटर्न, प्राइवेट एंडपॉइंट और उन्नत ख़तरा सुरक्षा
- **प्रदर्शन अनुकूलन**: उच्च-थ्रूपुट AI एप्लिकेशन के लिए उन्नत ट्यूनिंग और स्केलिंग रणनीतियाँ
- **वैश्विक वितरण**: AI एप्लिकेशन के लिए कंटेंट डिलीवरी और एज कैशिंग पैटर्न

### संस्करण 3.0.0 (नियोजित) - वर्तमान रिलीज़ से अप्रचलित
#### प्रस्तावित परिवर्धन - अब v3.0.0 में लागू
- ✅ **AI-केंद्रित सामग्री**: व्यापक Microsoft Foundry एकीकरण (पूर्ण)
- ✅ **इंटरैक्टिव ट्यूटोरियल**: व्यावहारिक AI वर्कशॉप लैब (पूर्ण)
- ✅ **उन्नत सुरक्षा मॉड्यूल**: AI-विशिष्ट सुरक्षा पैटर्न (पूर्ण)
- ✅ **प्रदर्शन अनुकूलन**: AI वर्कलोड ट्यूनिंग रणनीतियाँ (पूर्ण)

### संस्करण 2.1.0 (नियोजित) - v3.0.0 में आंशिक रूप से लागू
#### छोटे संवर्द्धन - कुछ वर्तमान रिलीज़ में पूर्ण
- ✅ **अतिरिक्त उदाहरण**: AI-केंद्रित डिप्लॉयमेंट परिदृश्य (पूर्ण)
- ✅ **विस्तारित FAQ**: AI-विशिष्ट प्रश्न और समस्या निवारण (पूर्ण)
- **टूल एकीकरण**: उन्नत IDE और एडिटर एकीकरण गाइड
- ✅ **मॉनिटरिंग विस्तार**: AI-विशिष्ट मॉनिटरिंग और अलर्टिंग पैटर्न (पूर्ण)

#### भविष्य की रिलीज़ के लिए अभी भी नियोजित
- **मोबाइल-अनुकूल दस्तावेज़ीकरण**: मोबाइल अधिगम के लिए रिस्पॉन्सिव डिज़ाइन
- **ऑफ़लाइन पहुँच**: डाउनलोड करने योग्य दस्तावेज़ीकरण पैकेज
- **उन्नत IDE एकीकरण**: AZD + AI वर्कफ़्लो के लिए VS Code एक्सटेंशन
- **सामुदायिक डैशबोर्ड**: रीयल-टाइम सामुदायिक मेट्रिक्स और योगदान ट्रैकिंग

## चेंजलॉग में योगदान

### बदलावों की रिपोर्ट करना
इस रिपॉज़िटरी में योगदान करते समय, कृपया सुनिश्चित करें कि चेंजलॉग प्रविष्टियों में ये शामिल हों:

1. **संस्करण संख्या**: सेमांटिक वर्ज़निंग (major.minor.patch) का पालन करते हुए
2. **तारीख**: YYYY-MM-DD प्रारूप में रिलीज़ या अपडेट की तारीख
3. **श्रेणी**: जोड़ा गया, बदला गया, अप्रचलित, हटाया गया, ठीक किया गया, सुरक्षा
4. **स्पष्ट विवरण**: क्या बदला, इसका संक्षिप्त विवरण
5. **प्रभाव आकलन**: बदलाव मौजूदा उपयोगकर्ताओं को कैसे प्रभावित करते हैं

### बदलाव की श्रेणियाँ

#### जोड़ा गया
- नई सुविधाएँ, दस्तावेज़ीकरण अनुभाग या क्षमताएँ
- नए उदाहरण, टेम्पलेट या अधिगम संसाधन
- अतिरिक्त टूल, स्क्रिप्ट या उपयोगिताएँ

#### बदला गया
- मौजूदा कार्यक्षमता या दस्तावेज़ीकरण में संशोधन
- स्पष्टता या सटीकता बेहतर करने के लिए अपडेट
- सामग्री या संगठन का पुनर्गठन

#### अप्रचलित
- ऐसी सुविधाएँ या दृष्टिकोण जिन्हें धीरे-धीरे हटाया जा रहा है
- हटाने के लिए निर्धारित दस्तावेज़ीकरण अनुभाग
- ऐसे तरीके जिनके बेहतर विकल्प उपलब्ध हैं

#### हटाया गया
- ऐसी सुविधाएँ, दस्तावेज़ीकरण या उदाहरण जो अब प्रासंगिक नहीं हैं
- पुरानी जानकारी या अप्रचलित दृष्टिकोण
- अनावश्यक या समेकित सामग्री

#### ठीक किया गया
- दस्तावेज़ीकरण या कोड की त्रुटियों में सुधार
- रिपोर्ट की गई समस्याओं का समाधान
- सटीकता या कार्यक्षमता में सुधार

#### सुरक्षा
- सुरक्षा-संबंधी सुधार या समाधान
- सुरक्षा की सर्वोत्तम प्रथाओं के अपडेट
- सुरक्षा कमज़ोरियों का समाधान

### सेमांटिक वर्ज़निंग दिशानिर्देश

#### प्रमुख संस्करण (X.0.0)
- ऐसे महत्वपूर्ण बदलाव जिनके लिए उपयोगकर्ता की कार्रवाई आवश्यक है
- सामग्री या संगठन का महत्वपूर्ण पुनर्गठन
- ऐसे बदलाव जो मूल दृष्टिकोण या कार्यप्रणाली को बदलते हैं

#### माइनर संस्करण (X.Y.0)
- नई सुविधाएँ या सामग्री में नए जोड़
- ऐसे सुधार जो पिछली संस्करणों के साथ संगतता बनाए रखते हैं
- अतिरिक्त उदाहरण, टूल या संसाधन

#### पैच संस्करण (X.Y.Z)
- बग ठीक करना और सुधार
- मौजूदा सामग्री में मामूली सुधार
- स्पष्टीकरण और छोटे सुधार

## समुदाय की प्रतिक्रिया और सुझाव

हम इस शिक्षण संसाधन को बेहतर बनाने के लिए समुदाय की प्रतिक्रिया को सक्रिय रूप से प्रोत्साहित करते हैं:

### प्रतिक्रिया कैसे दें
- **GitHub Issues**: समस्याओं की रिपोर्ट करें या सुधार सुझाएँ (AI-विशिष्ट समस्याओं का स्वागत है)
- **Discord चर्चाएँ**: Microsoft Foundry समुदाय के साथ विचार साझा करें और संवाद करें
- **Pull Requests**: सामग्री में सीधे सुधारों का योगदान दें, विशेष रूप से AI टेम्पलेट और गाइड
- **Microsoft Foundry Discord**: AZD + AI चर्चाओं के लिए #Azure चैनल में भाग लें
- **समुदाय फ़ोरम**: Azure डेवलपर चर्चाओं में व्यापक रूप से भाग लें

### प्रतिक्रिया की श्रेणियाँ
- **AI सामग्री की सटीकता**: AI सेवा एकीकरण और परिनियोजन की जानकारी में सुधार
- **शिक्षण अनुभव**: AI डेवलपर के सीखने की प्रक्रिया को बेहतर बनाने के लिए सुझाव
- **गुम AI सामग्री**: अतिरिक्त AI टेम्पलेट, पैटर्न या उदाहरणों के अनुरोध
- **सुलभता**: विविध शिक्षण आवश्यकताओं के लिए सुधार
- **AI टूल एकीकरण**: AI विकास कार्यप्रवाह के बेहतर एकीकरण के लिए सुझाव
- **प्रोडक्शन AI पैटर्न**: एंटरप्राइज़ AI परिनियोजन पैटर्न के अनुरोध

### प्रतिक्रिया देने की प्रतिबद्धता
- **समस्या पर प्रतिक्रिया**: रिपोर्ट की गई समस्याओं पर 48 घंटों के भीतर
- **सुविधा अनुरोध**: एक सप्ताह के भीतर मूल्यांकन
- **समुदाय का योगदान**: एक सप्ताह के भीतर समीक्षा
- **सुरक्षा समस्याएँ**: शीघ्र प्रतिक्रिया के साथ तत्काल प्राथमिकता

## रखरखाव का कार्यक्रम

### नियमित अपडेट
- **मासिक समीक्षाएँ**: सामग्री की सटीकता और लिंक का सत्यापन
- **त्रैमासिक अपडेट**: सामग्री में बड़े जोड़ और सुधार
- **छमाही समीक्षाएँ**: व्यापक पुनर्गठन और सुधार
- **वार्षिक रिलीज़**: महत्वपूर्ण सुधारों के साथ प्रमुख संस्करण अपडेट

### निगरानी और गुणवत्ता आश्वासन
- **स्वचालित परीक्षण**: कोड उदाहरणों और लिंक का नियमित सत्यापन
- **समुदाय की प्रतिक्रिया का एकीकरण**: उपयोगकर्ता के सुझावों को नियमित रूप से शामिल करना
- **प्रौद्योगिकी अपडेट**: नवीनतम Azure सेवाओं और azd रिलीज़ के अनुरूप रखना
- **सुलभता ऑडिट**: समावेशी डिज़ाइन सिद्धांतों के लिए नियमित समीक्षा

## संस्करण सहायता नीति

### वर्तमान संस्करण के लिए सहायता
- **नवीनतम प्रमुख संस्करण**: नियमित अपडेट के साथ पूर्ण सहायता
- **पिछला प्रमुख संस्करण**: 12 महीनों तक सुरक्षा अपडेट और महत्वपूर्ण सुधार
- **पुराने संस्करण**: केवल समुदाय की सहायता, कोई आधिकारिक अपडेट नहीं

### माइग्रेशन मार्गदर्शन
प्रमुख संस्करण जारी होने पर, हम प्रदान करते हैं:
- **माइग्रेशन गाइड**: चरण-दर-चरण बदलाव के निर्देश
- **संगतता संबंधी नोट**: महत्वपूर्ण बदलावों का विवरण
- **टूल सहायता**: माइग्रेशन में मदद के लिए स्क्रिप्ट या उपयोगिताएँ
- **समुदाय की सहायता**: माइग्रेशन संबंधी प्रश्नों के लिए समर्पित फ़ोरम

---

**नेविगेशन**
- **पिछला पाठ**: [अध्ययन मार्गदर्शिका](resources/study-guide.md)
- **अगला पाठ**: [मुख्य README](README.md) पर लौटें

**अपडेट रहें**: शिक्षण सामग्री की नई रिलीज़ और महत्वपूर्ण अपडेट की सूचनाएँ पाने के लिए इस रिपॉज़िटरी को वॉच करें।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->