# बदल नोंद - AZD For Beginners

## परिचय

ही बदल नोंद AZD For Beginners रेपॉझिटरीमधील सर्व महत्त्वाचे बदल, अद्यतने आणि सुधारणा नोंदवते. आम्ही अर्थपूर्ण आवृत्ती क्रमांकनाची तत्त्वे पाळतो आणि आवृत्त्यांमधील बदल समजण्यासाठी ही नोंद ठेवतो.

## अभ्यासाची उद्दिष्टे

ही बदल नोंद पाहिल्यानंतर तुम्ही:
- नवीन वैशिष्ट्ये आणि जोडलेल्या सामग्रीची माहिती ठेवू शकाल
- विद्यमान दस्तऐवजीकरणातील सुधारणा समजू शकाल
- अचूकता सुनिश्चित करण्यासाठी दोष निराकरणे आणि दुरुस्त्यांचा मागोवा घेऊ शकाल
- काळानुसार अध्ययन सामग्रीचा झालेला विकास पाहू शकाल

## अध्ययन निष्पत्ती

बदल नोंदीतील नोंदी पाहिल्यानंतर तुम्ही पुढील गोष्टी करू शकाल:
- अभ्यासासाठी उपलब्ध नवीन सामग्री आणि संसाधने ओळखणे
- कोणते विभाग अद्यतनित किंवा सुधारित झाले आहेत हे समजून घेणे
- सर्वात अद्ययावत सामग्रीच्या आधारे अभ्यासाचा मार्ग ठरवणे
- भविष्यातील सुधारणांसाठी अभिप्राय आणि सूचना देणे

## आवृत्ती इतिहास

### [v3.25.0] - 2026-11-09

#### Microsoft Foundry extension 1.0 आता सर्वसाधारणपणे उपलब्ध आहे

हा `microsoft.foundry` 1.0 बंडल **सुरू झाला असून सर्वसाधारणपणे उपलब्ध आहे**, अशी घोषणा [5 नोव्हेंबर 2026 रोजी](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)करण्यात आली. हा अभ्यासक्रम आता आगामी प्रकाशनाऐवजी प्रकाशित GA कार्यप्रवाह शिकवतो. सुरुवात करण्यासाठी AZD वापरा **1.37.0 किंवा नंतरची आवृत्ती** आणि `azd ext install microsoft.foundry`.

#### या अभ्यासक्रम अद्यतनात उपलब्ध
- इंग्रजी मार्गदर्शनात GA बंडल हा डीफॉल्ट स्थापना मार्ग आहे आणि त्यातील स्वतंत्र आवृत्ती क्रमांक असलेल्या सात मुख्य extensions चे स्पष्टीकरण दिले आहे.
- एका [होस्ट केलेल्या एजंटच्या मार्गदर्शिकेत](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) मूळ Python Agent Framework Responses API नमुना, सध्याचे uv, Python 3.13+, नवीन/विद्यमान प्रकल्प निवड, मॉडेलचा पुनर्वापर आणि याचे पुनरावलोकन समाविष्ट आहे: `azure.yaml`.
- स्थानिक ते क्लाउड कार्यप्रवाहात Agent Inspector चाचणी, Azure-आधारित मॉडेल कॉलचा खर्च, रिमोट कोड बिल्ड, तैनात केलेल्या घटकाला कॉल करणे, क्लाउड ट्रेसिंग, तैनातीचे पूर्वावलोकन, लॉग आणि निदान समाविष्ट आहे.
- स्वतंत्र मूल्यमापन मार्गदर्शनात डेटासेट तयार करणे आणि त्यांचे पुनरावलोकन करणे/मूल्यमापन निकष, नामित मूल्यमापन कॉन्फिगर करणे, अॅसेटची नोंदणी करणे आणि निकाल तपासणे समाविष्ट आहे. जुने मूल्यमापन/ऑप्टिमायझेशन निर्देश हे स्थलांतराचा इतिहास आहेत, सध्याच्या प्रकाशनाचा आधार नाहीत.
- Foundry CI/CD मार्गदर्शनात रनर extension ची स्थापना, प्रमाणित तैनाती, मूल्यमापन अॅसेट/प्रवेश आणि स्पष्ट गुणवत्ता निकष समाविष्ट आहेत.
- साफसफाईचे मार्गदर्शन नव्याने तयार केलेले आणि पुनर्वापर केलेले Foundry प्रकल्प यांतील फरक स्पष्ट करते. कार्यशाळेत नमुना-विशिष्ट चाचण्या न बदलता स्वतंत्र GA सरावाची लिंक दिली आहे.
- अभ्यासक्रम नेव्हिगेशन, अध्ययन उद्दिष्टे, सेटअप पूर्वअटी, चीट शीट, FAQ आणि अभ्यास मार्गदर्शिका GA कार्यप्रवाहाशी सुसंगत आहेत. तयार केलेली भाषांतरे हाताने संपादित केलेली नाहीत.

#### पुनरावलोकनाची व्याप्ती
- GA घोषणा, लिंक केलेले Microsoft Learn मार्गदर्शन आणि मूळ नमुना कॉन्फिगरेशन यांवर आधारित. प्रत्यक्ष Azure संसाधन निर्मिती, तैनाती, मॉडेल कॉल किंवा मूल्यमापन केलेले नाही.
- बंडलचे GA असणे म्हणजे प्रत्येक पर्यायी वैशिष्ट्य, स्वतंत्र extension किंवा SDK हे GA आहे असे नाही; तसेच उदाहरणे उत्पादन वापरासाठी प्रमाणित आहेत असेही नाही.

### [v3.24.0]- 2026-11-04

#### निराकरणे
- इंग्रजी अभ्यासक्रमातील नेव्हिगेशन, हलवलेल्या पृष्ठांचे मार्ग, गहाळ अँकर आणि कालबाह्य बाह्य संदर्भ दुरुस्त केले; यात उत्पादन AI मार्गदर्शिकेची Chapter 2 मधील लिंकही समाविष्ट आहे.
- प्रकाशित AZD 1.37.2, agents 1.0.0-beta.23 आणि evaluations 1.0.0-beta.2 यांच्या आधारे सध्याच्या मार्गदर्शनाचे पुनरावलोकन केले. स्वतंत्र `azd ai eval` कार्यप्रवाह आणि ऑप्टिमायझेशन कॉन्फिगरेशन स्थलांतराचे दस्तऐवजीकरण केले.
- असमर्थित CLI फ्लॅग, प्रमाणीकरणाच्या सीमा, साध्या मजकुरातील पर्यावरण/गुप्त माहितीविषयक मार्गदर्शन, पायाभूत सुविधांची अद्यतने, मॉडेल कॉन्फिगरेशन आणि विनाशकारी पुनर्प्राप्ती उदाहरणे दुरुस्त केली.
- सध्याच्या AI Agents नमुन्यानुसार कार्यशाळा अद्यतनित केली; यात प्रत्यक्ष हुक, कॉन्फिगरेशन इनपुट, मूल्यमापन चाचण्या, रेड-टीमिंग प्रवेशबिंदू आणि निरीक्षणक्षमता समाविष्ट आहेत.
- उदाहरणातील अंमलबजावणीविषयक दावे दुरुस्त केले आणि संबंधित अॅप्लिकेशन/पायाभूत सुविधा/कॉन्फिगरेशन समस्या दूर केल्या. किरकोळ व्यापार आर्किटेक्चर सामग्री पूर्ण कार्यरत अॅप्लिकेशनपेक्षा स्पष्टपणे वेगळी दर्शवली आहे.
- CodeQL भाषा मॅट्रिक्स पूर्ववत केले, dev container साठी समर्थित Node.js 24 निवडले आणि सेटअप वैधता तपासकांमध्ये अयशस्वी आवृत्ती आदेशांची नोंद करण्याची व्यवस्था केली.

#### जोडले
- केवळ इंग्रजीसाठी ऑफलाइन लिंक/अँकर तपासक, रिग्रेशन चाचण्या आणि कठोर मोडमध्ये कार्यशाळेची बिल्डही करणारा दस्तऐवजीकरण कार्यप्रवाह. तयार केलेली भाषांतरे आणि भाषांतरित प्रतिमा वगळल्या आहेत.

#### वैधता तपासणीची व्याप्ती
- स्रोत, सिंटॅक्स, कॉन्फिगरेशन, स्थानिक वर्तन आणि नेटवर्क लिंक तपासण्यांमुळे प्रत्यक्ष Azure तैनातीची शक्यता, कोटा, RBAC, प्रादेशिक मॉडेल उपलब्धता, बिलिंग, सुरक्षा अनुपालन किंवा उत्पादन सज्जता सिद्ध होत नाही.
- खालील जुन्या नोंदी ऐतिहासिक आहेत; त्या सध्याच्या आदेश किंवा प्रकाशन सूचना नाहीत.

### [v3.23.0] - 2026-07-13

#### AZD 1.27.1 अद्यतन: आवृत्ती अद्ययावतीकरण
**ही आवृत्ती अभ्यासक्रमाची पुनर्वैधता तपासते `azd` `1.27.1` (जुलै 2026, नवीनतम स्थिर प्रकाशन) आणि सध्याचे पूर्वावलोकन AI agent extension `azure.ai.agents` `1.0.0-beta.5`यांच्या आधारे, तसेच 1.26.0, 1.27.0 आणि 1.27.1 प्रकाशनांनंतर सर्व "validated against" बॅनर अद्ययावत करते.**

#### बदलले
- **✅ वैधता तपासणीचा आधार अद्यतनित** या आवृत्तीवरून `azd 1.25.6` (जून 2026) या आवृत्तीपर्यंत `azd 1.27.1` (जुलै 2026) मूळ README, सर्व अध्यायांचे README, Chapter 1 मधील dev-container धडा (निश्चित आवृत्तीच्या उदाहरणांसह), Chapter 4 मधील custom-templates धडा, Chapter 5 मधील multi-agent धडा आणि कार्यशाळा दस्तऐवजांमध्ये
- **🤖 Chapter 2 चा आधार अद्यतनित** यावरून `azd 1.23.12` (मार्च 2026) यापर्यंत `azd 1.27.1` या सर्वांमध्ये `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`, आणि `microsoft-foundry-integration.md`; वैधता नोंदींच्या तारखा 2026-07-13 अशा अद्यतनित केल्या
- **🧩 AI agent extension ची आवृत्ती वाढवली** यावरून `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` सध्याच्या या `1.0.0-beta.5` प्रकाशनापर्यंत Chapter 2 README आणि येथे `agents.md`
- **🧪 कार्यशाळेतील वैधता तपासणीचे उदाहरण** (`azd version` आउटपुट) अद्यतनित केले `1.27.1`

#### संबंधित azd प्रकाशनांवरील नोंदी (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** Flex Consumption वरील Azure Functions साठी Go समर्थन, `azd config sub-filter` प्रत्येक टेनंटसाठी सबस्क्रिप्शन फिल्टर, स्वयंपूर्ण extension बंडल (`azd x pack --bundle`), आणि `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** Azure AI Foundry प्रकल्पांचे मॉडेलिंग/एजंटचे थेट येथे `azure.yaml` (Bicep शिवाय/Terraform शिवाय init), App Service साठी कंटेनर तैनाती समर्थन (`host: appservice` + `language: docker`), थेट `-s/--source` यासाठी `azd extension` आदेश आणि `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` यासाठी फ्लॅग `azd extension install`, कालबाह्य मॉडेल कॅटलॉगमधून वगळली/डीफॉल्टनुसार कोटा प्रॉम्प्टमधून वगळली आणि अनेक दोषांचे निराकरण केले

#### अद्यतनित फाइल्स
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

#### नवशिक्यांसाठी उणीवा भरून काढणे #2: Template Authoring, Dev Containers, Pulumi, Azure DevOps, Service Principals आणि बरेच काही
**ही आवृत्ती azd-coverage विश्लेषणातून समोर आलेल्या उर्वरित मध्यम स्तरावरील उणीवा भरून काढते: स्वतःचे टेम्पलेट कसे तयार आणि प्रकाशित करावे, पुनरुत्पादित करता येणारी dev-container/Codespaces वातावरणे, Pulumi पायाभूत सुविधा प्रदाता, Azure DevOps CI/CD मार्गदर्शिका, service-principal प्रमाणीकरण, होस्ट निवडीचे मार्गदर्शन (AKS/Spring Apps), `azd restore`/`azd package` स्पष्टीकरणे, हुकमधील त्रुटी हाताळणी आणि टीम/सामायिक वातावरणाच्या पद्धती.**

#### जोडले
- **🧱 Chapter 4 मधील नवीन धडा** `docs/chapter-04-infrastructure/custom-templates.md` — स्वतःचे azd टेम्पलेट तयार करणे: आवश्यक रचना (`azure.yaml`, `infra/`, `src/`), हे `metadata.template` फील्ड, याच्या मदतीने पायाभूत सुविधांचे पॅरामीटरकरण `uniqueString()` संसाधन टोकन आणि `azd-env-name` टॅग, याने स्थानिक चाचणी `azd init --template <local-path>`, GitHub वर प्रकाशन आणि Awesome AZD गॅलरीमध्ये सबमिशन
- **📦 Chapter 1 मधील नवीन धडा** `docs/chapter-01-foundation/dev-containers.md` — Dev Containers आणि GitHub Codespaces सह पुनरुत्पादित करता येणारी azd वातावरणे: किमान `.devcontainer/devcontainer.json` अधिकृत घटक वापरून `ghcr.io/azure/azure-dev/azd` वैशिष्ट्य, भाषा-विशिष्ट वैशिष्ट्ये, `docker-in-docker` कंटेनर होस्टसाठी आणि `azd auth login --use-device-code` रिमोट साइन-इनसाठी
- **🧩 azd सह Pulumi** यातील विभाग `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`— Pulumi फोल्डर रचना, azd वातावरणांशी जोडलेले स्टॅक, आवश्यक आउटपुट/टॅगिंग आणि तोच `azd up` / `azd down` कार्यप्रवाह
- **🎯 होस्ट निवडीचे मार्गदर्शन** यामध्ये `docs/chapter-04-infrastructure/provisioning.md` — यांची नवशिक्यांना सोपी तुलना `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`, आणि `springapp`, तसेच AKS किंवा Azure Spring Apps कधी निवडावे याचे मार्गदर्शन
- **🛠️ Azure DevOps CI/CD मार्गदर्शिका** यामध्ये `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`, workload identity federation सह सेवा कनेक्शन (OIDC), तयार केलेले `azure-dev.yml`, आणि व्हेरिएबल गटाचा सेटअप
- **🔑 Service Principals (नमुना 4)** यामध्ये जोडले `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`— परस्परसंवादाशिवाय `azd auth login` क्लायंट सीक्रेट विरुद्ध फेडरेटेड/OIDC क्रेडेन्शियल्स, वापरण्याची वेळ आणि क्रेडेन्शियल्सचा सुरक्षित साठा
- **🪝 हुकमधील त्रुटी हाताळणी** यातील उपविभाग `docs/chapter-04-infrastructure/deployment-guide.md` — एक्झिट कोड आणि `set -e`, `continueOnError`, याच्या मदतीने हुकची स्वतंत्र चाचणी `azd hooks run`, OS-विशिष्ट शेल आणि `--debug`
- **👥 टीम / सामायिक वातावरणे** यातील विभाग `docs/chapter-03-configuration/configuration.md` — यामध्ये काय असते `.azure/`, gitignore मध्ये काय टाकावे, प्रत्येक विकसकाची वातावरणे, `azd env list`/`select`, आणि CI मध्ये वातावरणाची मूल्ये देणे/CD
- **🧰 `azd restore` आणि विस्तारित `azd package`** यातील स्पष्टीकरणे `resources/cheat-sheet.md` — तैनाती न करता अवलंबित्वे पुनर्संचयित करणे आणि तैनात करता येणारा आर्टिफॅक्ट तयार करणे

#### बदलले
- **🧭 Chapter 4 धड्यांची सारणी** नवीन "स्वतःचे टेम्पलेट तयार करणे" धडा समाविष्ट करण्यासाठी अद्यतनित (धडा 3)
- **🧭 Chapter 1 धड्यांची सारणी** नवीन "Dev Containers आणि Codespaces" धडा समाविष्ट करण्यासाठी अद्यतनित (धडा 5); नेव्हिगेशन फुटर यांच्यामध्ये जोडले `bring-your-own-app.md` आणि `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### नवशिक्यांसाठी उणीवा भरून काढणे: प्रत्यक्ष multi-agent धडा, "स्वतःचे अॅप आणा," Terraform आणि CI/CD मार्गदर्शिका
**ही आवृत्ती दोन नवीन प्रत्यक्ष सरावाचे धडे जोडून संपूर्ण नवशिक्या मार्गदर्शिकेतील सर्वात मोठ्या उणीवा भरून काढते (तैनात करता येणारी multi-agent मार्गदर्शिका आणि विद्यमान अॅपमध्ये azd जोडणे), नवशिक्यांना सोपा हुकचा परिचय, azd सह Terraform विभाग, टप्प्याटप्प्याची GitHub Actions पाइपलाइन मार्गदर्शिका, नवीन पूर्वावलोकन extensions चे स्पष्टीकरण आणि स्पष्ट तैनाती पडताळणी यादी.**

#### जोडले
- **🤝 Chapter 5 मधील नवीन धडा** `docs/chapter-05-multi-agent/multi-agent-basics.md` — पूर्णपणे प्रत्यक्ष सरावावर आधारित, तैनात करता येणारी दोन एजंटची मार्गदर्शिका (ऑर्केस्ट्रेटर + विशेषज्ञ) प्रत्यक्ष टेम्पलेट वापरून (`contoso-creative-writer`); यात multi-agent कधी वापरावे, हा `azd up` कार्यप्रवाह, तैनात संसाधने समजून घेणे, एजंटमधील ट्रेसिंग, सानुकूलन आणि साफसफाई समाविष्ट आहे
- **📦 Chapter 1 मधील नवीन धडा** `docs/chapter-01-foundation/bring-your-own-app.md` — विद्यमान प्रकल्पात याच्या मदतीने azd कसे जोडावे `azd init` ("सध्याच्या डिरेक्टरीतील कोड वापरा"), हे समजून घेणे `azure.yaml` आणि `infra/`, `azd infra generate`, होस्ट शोधणे आणि याने तैनाती करणे `azd up`
- **🌐 azd सह Terraform** विभाग यामध्ये जोडला `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` कॉन्फिगरेशन, `.tf` फोल्डर रचना, आवश्यक `AZURE_*` आउटपुट आणि `azd-env-name` टॅगिंग, तसेच तोच `azd up` / `azd down` कार्यप्रवाह (Terraform समर्थनाचा दावा केला होता पण फक्त Bicep दाखवले होते, ती उणीव भरून काढते)
- **⚙️ GitHub Actions ची टप्प्याटप्प्याने मार्गदर्शिका** `docs/chapter-08-production/production-ai-practices.md` मध्ये — GitHub रेपोपासून स्वयंचलित डिप्लॉयमेंटपर्यंत: `azd pipeline config`, OIDC फेडरेटेड क्रेडेन्शियल्स (साठवलेली सिक्रेट्स नाहीत), जनरेट केलेले `azure-dev.yml`, आणि सिक्रेट्स-विरुद्ध-व्हेरिएबल्सविषयी मार्गदर्शन
- **🪝 नवशिक्यांसाठी "हुक्सबद्दल नवीन आहात?" परिचय** `docs/chapter-04-infrastructure/deployment-guide.md` मध्ये — हुक म्हणजे काय, हुक-स्टेज टेबल, पहिला किमान हुक, आणि `azd hooks run` वापरून हुक्स मॅन्युअली चालवणे
- **✅ "तुमचे डिप्लॉयमेंट सत्यापित करा" चेकलिस्ट** `docs/chapter-01-foundation/first-project.md` च्या पायरी 5 मध्ये जोडली — स्मोक टेस्ट, हेल्थ-एंडपॉइंट तपासणी, आणि स्पष्ट यश निकष
- **🧩 नवीन प्रिव्ह्यू एक्स्टेंशन्ससाठी स्पष्टीकरण** `azure.ai.skills` आणि `azure.ai.connections` (ती काय आहेत आणि त्यांचा वापर कधी करायचा) `docs/chapter-08-production/production-ai-practices.md` मध्ये

#### बदलले
- **🧭 प्रकरण 5 मधील धड्यांचे टेबल** दुरुस्त केले: `multi-agent-basics.md` आता धडा 1 आहे (एकमेव पूर्णपणे प्रत्यक्ष कृतीवर आधारित धडा); धडा 2 प्रकरण 6 मध्ये आहे आणि Retail परिस्थिती ही आर्किटेक्चरची रूपरेषा आहे, एका कमांडने वापरता येणारा टेम्पलेट नाही, हे स्पष्टपणे नमूद केले
- **🧭 प्रकरण 1 मधील धड्यांच्या टेबलमध्ये** आता नवीन "तुमचे स्वतःचे ॲप आणा" हा धडा (धडा 4) समाविष्ट आहे
- **🔗 नेव्हिगेशन फूटर्स** अद्ययावत: `first-project.md` आता पुढे `bring-your-own-app.md` ला लिंक करते

#### दुरुस्त केले
- **🧱 "उल्लेख केला पण उपलब्ध नाही" ही Terraform मधील त्रुटी दूर केली** — अभ्यासक्रमात पूर्वी Terraform समर्थनाचा उल्लेख होता, पण ते दाखवले नव्हते
- **🔀 प्रकरण 5 मधील दिशाभूल करणाऱ्या क्रॉस-लिंक्स दुरुस्त केल्या** — प्रत्यक्षात फक्त आर्किटेक्चरची रूपरेषा असताना संपूर्ण मल्टी-एजंट अंमलबजावणी अस्तित्वात असल्याचा अर्थ निघत होता

#### अद्ययावत केलेल्या फाइल्स
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md` *(नवीन)*
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md` *(नवीन)*
- `docs/chapter-08-production/production-ai-practices.md`

---

### [v3.20.0] - 2026-06-16

#### AZD 1.25.6 रिफ्रेश, संपूर्ण एजंट लाइफसायकल कमांड्स आणि Aspire चे पुनर्ब्रँडिंग
**या आवृत्तीत `azd` `1.25.6` (जून 2026) आणि `azure.ai.agents` `0.1.40-preview` एक्स्टेंशनच्या आधारे अभ्यासक्रमाचे पुन्हा प्रमाणीकरण केले आहे; AI मार्गदर्शनाचा विस्तार "एजंटची संरचना तयार करा" यापासून संपूर्ण एजंट लाइफसायकलपर्यंत (चाचणी → मूल्यमापन → ऑप्टिमाइझ → तपासणी → हटवणे) केला आहे; नवीन `azure.ai.skills` आणि `azure.ai.connections` प्रिव्ह्यू एक्स्टेंशन्स समाविष्ट केली आहेत; तसेच ".NET Aspire" चे "Aspire" असे उत्पादन पुनर्ब्रँडिंग नमूद केले आहे.**

#### जोडले
- **🔁 नवशिक्यांसाठी आणि AI इंजिनिअर्ससाठी संपूर्ण एजंट लाइफसायकलचे मार्गदर्शन** दस्तऐवजांमध्ये:
  - `docs/chapter-01-foundation/azd-basics.md` — Extensions आणि AI Commands विभागात लाइफसायकल टेबल (संरचना तयार करणे → चाचणी → मोजमाप → सुधारणा → तपासणी → साफसफाई) जोडले
  - `docs/chapter-08-production/production-ai-practices.md` — `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download` आणि `delete --force` समाविष्ट करणारा "एजंट लाइफसायकल व्यवस्थापित करणे" हा नवीन विभाग
  - `resources/cheat-sheet.md` — AI Agent Commands चा विस्तार करून त्यात `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download` आणि `delete --force` समाविष्ट केले
- **🧩 नवीन प्रिव्ह्यू एक्स्टेंशन्सचे दस्तऐवजीकरण**: `azure.ai.skills` (पुन्हा वापरता येणारी एजंट कौशल्ये) आणि `azure.ai.connections` (Foundry कनेक्शन्स) एक्स्टेंशन्स टेबल आणि चीट शीटमध्ये जोडले
- **⏱️ प्रतिसाद-वेळेचे मार्गदर्शन** — `azd ai agent invoke` उदाहरणांमध्ये आता एकूण लेटन्सी आणि पहिल्या बाइटपर्यंतचा वेळ छापला जातो, अशी नोंद आहे
- **📌 आवृत्ती बॅनर** — रूट README मध्ये शिकणाऱ्यांना `azd version` आणि `azd upgrade` कडे निर्देशित केले

#### बदलले
- **✅ प्रमाणीकरणाचा आधार अद्ययावत केला** — सर्व प्रकरणांच्या README आणि कार्यशाळेच्या दस्तऐवजांमध्ये `azd 1.23.12` (मार्च 2026) ऐवजी `azd 1.25.6` (जून 2026) वापरले
- **🤖 प्रकरण 2 मधील एक्स्टेंशनविषयीची नोंद** `azure.ai.agents` `0.1.18-preview` ऐवजी `0.1.40-preview` अशी अद्ययावत केली
- **🧪 कार्यशाळेतील प्रमाणीकरणाचे उदाहरण** (`azd version` आउटपुट) `1.25.6` असे अद्ययावत केले
- **🧭 README मधील "आज azd मध्ये नवीन काय?"** एजंटच्या संपूर्ण लाइफसायकलवर, नवीन AI एक्स्टेंशन्सवर आणि अलीकडील वापर-सुलभता सुधारणांवर भर देण्यासाठी अद्ययावत केले (`azd init` इडेम्पोटन्सी, `azd auth login` जुन्या टोकनची साफसफाई, `azd tool` पहिल्या रनचा प्रॉम्प्ट)
- **📖 प्रकरण 2 मधील agents.md (पर्याय 4)** आता शिकणाऱ्यांना `azd up` येथे थांबण्याऐवजी डिप्लॉयमेंटनंतरच्या लाइफसायकल कमांड्सकडे निर्देशित करते

#### दुरुस्त केले
- **🏷️ उत्पादनाचे नाव** — Aspire च्या पुनर्ब्रँडिंगची नोंद जोडली (".NET Aspire" हे आता फक्त "Aspire" आहे); azd चे Aspire समर्थन बदललेले नाही
- **🔎 लाइव्ह रिलीज प्रमाणीकरण** Azure Developer CLI रिलीज फीडच्या आधारे निश्चित केले: स्थिर CLI `1.25.6` (2026-06-12) आणि `azure.ai.agents` `0.1.40-preview` (2026-06-15)

#### अद्ययावत केलेल्या फाइल्स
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

#### नवशिक्यांसाठी ऑनबोर्डिंग स्पष्टता, सेटअप प्रमाणीकरण आणि AZD कमांड्सची अंतिम साफसफाई
**ही आवृत्ती AZD 1.23 प्रमाणीकरण तपासणीनंतर नवशिक्यांवर केंद्रित दस्तऐवजीकरण सुधारणा करते: AZD-प्रथम प्रमाणीकरण मार्गदर्शन स्पष्ट करते, स्थानिक सेटअप प्रमाणीकरण स्क्रिप्ट्स जोडते, लाइव्ह AZD CLI च्या आधारे महत्त्वाच्या कमांड्सची पडताळणी करते आणि बदलांच्या नोंदीबाहेरील उरलेले जुने इंग्रजी स्रोत-कमांड संदर्भ काढून टाकते.**

#### जोडले
- **🧪 नवशिक्यांसाठी सेटअप प्रमाणीकरण स्क्रिप्ट्स** `validate-setup.ps1` आणि `validate-setup.sh` वापरून, ज्यामुळे शिकणाऱ्यांना प्रकरण 1 सुरू करण्यापूर्वी आवश्यक साधने उपलब्ध आहेत याची खात्री करता येते
- **✅ सुरुवातीलाच सेटअप प्रमाणीकरणाची पावले** रूट README आणि प्रकरण 1 README मध्ये, जेणेकरून `azd up` पूर्वी आवश्यक गोष्टींची कमतरता लक्षात येईल

#### बदलले
- **🔐 नवशिक्यांसाठी प्रमाणीकरण मार्गदर्शन** आता AZD वर्कफ्लोसाठी `azd auth login` ला सातत्याने प्राथमिक मार्ग मानते; Azure CLI कमांड्स थेट वापरल्या जात नसल्यास `az login` ऐच्छिक असल्याचे नमूद केले आहे
- **📚 प्रकरण 1 मधील ऑनबोर्डिंग प्रवाह** आता शिकणाऱ्यांना इन्स्टॉलेशन, प्रमाणीकरण आणि पहिले डिप्लॉयमेंट करण्यापूर्वी स्थानिक सेटअप प्रमाणित करण्यास सांगतो
- **🛠️ व्हॅलिडेटरचे संदेश** आता AZD-पुरत्या नवशिक्यांच्या मार्गासाठी अडथळा ठरणाऱ्या आवश्यकता आणि ऐच्छिक Azure CLI इशारे स्पष्टपणे वेगळे करतात
- **📖 कॉन्फिगरेशन, समस्या निवारण आणि उदाहरणांची कागदपत्रे** जिथे आधी संदर्भाशिवाय दोन्ही दिले होते, तिथे आवश्यक AZD प्रमाणीकरण आणि ऐच्छिक Azure CLI साइन-इन यांतील फरक आता स्पष्ट करतात

#### दुरुस्त केले
- **📋 उरलेले इंग्रजी स्रोत-कमांड संदर्भ** सध्याच्या AZD स्वरूपांनुसार अद्ययावत केले; यात चीट शीटमधील `azd config show` आणि Azure Portal चा आढावा अभिप्रेत असलेल्या ठिकाणी `azd monitor --overview` यांचा समावेश आहे
- **🧭 प्रकरण 1 मधील नवशिक्यांसाठीचे दावे** सर्व टेम्पलेट्स आणि Azure संसाधनांमध्ये शून्य त्रुटी किंवा रोलबॅकची हमी देण्याचे अवास्तव आश्वासन टाळण्यासाठी सौम्य केले
- **🔎 लाइव्ह CLI प्रमाणीकरणाने** `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs` आणि `azd down --force --purge` यांसाठीचे सध्याचे समर्थन निश्चित केले

#### अद्ययावत केलेल्या फाइल्स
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

#### AZD 1.23.12 प्रमाणीकरण, कार्यशाळेच्या वातावरणाचा विस्तार आणि AI मॉडेल रिफ्रेश
**या आवृत्तीत `azd` `1.23.12` च्या आधारे दस्तऐवजांचे प्रमाणीकरण केले आहे, कालबाह्य AZD कमांड उदाहरणे अद्ययावत केली आहेत, AI मॉडेलविषयक मार्गदर्शन सध्याच्या डीफॉल्टनुसार रिफ्रेश केले आहे, आणि GitHub Codespaces पलीकडे dev containers तसेच स्थानिक क्लोन्सनाही समर्थन देण्यासाठी कार्यशाळेच्या सूचना विस्तृत केल्या आहेत.**

#### जोडले
- **✅ मुख्य प्रकरणे आणि कार्यशाळेच्या दस्तऐवजांतील प्रमाणीकरणाच्या नोंदी** — नवीन किंवा जुन्या CLI बिल्ड्स वापरणाऱ्या शिकणाऱ्यांसाठी तपासलेला AZD आधार स्पष्ट केला
- **⏱️ डिप्लॉयमेंट टाइमआउटविषयी मार्गदर्शन** — `azd deploy --timeout 1800` वापरणाऱ्या दीर्घकाळ चालणाऱ्या AI ॲप डिप्लॉयमेंटसाठी
- **🔎 एक्स्टेंशन तपासणीची पावले** — AI वर्कफ्लो दस्तऐवजांमध्ये `azd extension show azure.ai.agents` वापरून
- **🌐 कार्यशाळेच्या वातावरणाविषयी विस्तृत मार्गदर्शन** — GitHub Codespaces, dev containers आणि MkDocs असलेल्या स्थानिक क्लोन्सचा समावेश

#### बदलले
- **📚 प्रकरणांच्या परिचयातील README** आता फाउंडेशन, कॉन्फिगरेशन, इन्फ्रास्ट्रक्चर, मल्टी-एजंट, प्री-डिप्लॉयमेंट, समस्या निवारण आणि प्रोडक्शन विभागांमध्ये `azd 1.23.12` च्या आधारे प्रमाणीकरण केल्याची सातत्याने नोंद करतात
- **🛠️ AZD कमांड संदर्भ** दस्तऐवजांमध्ये सध्याच्या स्वरूपांनुसार अद्ययावत केले:
  - `azd config list` → `azd config show`
  - `azd env show` → संदर्भानुसार `azd env list` किंवा `azd env get-value(s)`
  - `azd auth whoami` → `azd auth status`
  - Application Insights चा आढावा अभिप्रेत असलेल्या ठिकाणी `azd monitor` → `azd monitor --overview`
- **🧪 Provision preview उदाहरणे** `azd provision --preview` आणि `azd provision --preview -e production` यांसारख्या सध्या समर्थित वापरानुसार सोपी केली
- **🧭 कार्यशाळेचा प्रवाह** अद्ययावत केला, जेणेकरून Codespaces-पुरत्या वापराचा समज न धरता शिकणारे Codespaces, dev container किंवा स्थानिक क्लोनमध्ये प्रयोगशाळा पूर्ण करू शकतील
- **🔐 प्रमाणीकरण मार्गदर्शन** आता AZD वर्कफ्लोसाठी `azd auth login` ला प्राधान्य देते; Azure CLI कमांड्स थेट वापरताना `az login` ऐच्छिक म्हणून नमूद केले आहे

#### दुरुस्त केले
- **🪟 Windows इन्स्टॉलेशन कमांड्स** इन्स्टॉलेशन मार्गदर्शिकेत सध्याच्या `winget` पॅकेजच्या कॅपिटलायझेशननुसार एकसमान केल्या
- **🐧 Linux इन्स्टॉलेशन मार्गदर्शन** असमर्थित डिस्ट्रो-विशिष्ट `azd` पॅकेज मॅनेजर सूचनांचा वापर टाळण्यासाठी दुरुस्त केले आणि योग्य ठिकाणी रिलीज ॲसेट्सकडे निर्देशित केले
- **📦 AI मॉडेलची उदाहरणे** `gpt-35-turbo` आणि `text-embedding-ada-002` सारख्या जुन्या डीफॉल्टऐवजी `gpt-4.1-mini`, `gpt-4.1` आणि `text-embedding-3-large` यांसारखी सध्याची उदाहरणे दिली
- **📋 डिप्लॉयमेंट आणि निदानाचे स्निपेट्स** लॉग्स, स्क्रिप्ट्स आणि समस्या निवारणाच्या पायऱ्यांमध्ये सध्याचे वातावरण आणि स्थिती कमांड्स वापरण्यासाठी दुरुस्त केले
- **⚙️ GitHub Actions मार्गदर्शन** `Azure/setup-azd@v1.0.0` ऐवजी `Azure/setup-azd@v2` असे अद्ययावत केले
- **🤖 MCP/Copilot संमतीविषयक मार्गदर्शन** `azd mcp consent` ऐवजी `azd copilot consent list` असे अद्ययावत केले

#### सुधारित
- **🧠 AI प्रकरणातील मार्गदर्शन** आता प्रिव्ह्यू-संवेदनशील `azd ai` वर्तन, टेनंटनुसार लॉगिन, सध्याचा एक्स्टेंशन वापर आणि अद्ययावत मॉडेल डिप्लॉयमेंट शिफारसी अधिक चांगल्या प्रकारे स्पष्ट करते
- **🧪 कार्यशाळेच्या सूचना** प्रत्यक्ष सरावाच्या प्रयोगशाळांसाठी अधिक वास्तववादी आवृत्तीची उदाहरणे आणि पर्यावरण सेटअपची अधिक स्पष्ट भाषा वापरतात
- **📈 प्रोडक्शन आणि समस्या निवारणाची कागदपत्रे** आता सध्याच्या मॉनिटरिंग, फॉलबॅक मॉडेल आणि खर्च-स्तराच्या उदाहरणांशी अधिक सुसंगत आहेत

#### अद्ययावत केलेल्या फाइल्स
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

#### AZD AI CLI कमांड्स, सामग्री प्रमाणीकरण आणि टेम्पलेटचा विस्तार
**या आवृत्तीत सर्व AI-संबंधित प्रकरणांमध्ये `azd ai`, `azd extension` आणि `azd mcp` कमांडचा समावेश केला आहे, agents.md मधील तुटलेले दुवे आणि कालबाह्य कोड दुरुस्त केला आहे, चीट शीट अद्ययावत केली आहे आणि प्रमाणित वर्णने व नवीन Azure AI AZD टेम्पलेट्ससह Example Templates विभागात व्यापक सुधारणा केली आहे.**

#### जोडले
- **🤖 AZD AI CLI समावेश** 7 फाइल्समध्ये (पूर्वी फक्त Chapter 8 मध्ये):
  - `docs/chapter-01-foundation/azd-basics.md` — `azd extension`, `azd ai agent init` आणि `azd mcp` सादर करणारा नवीन "Extensions and AI Commands" विभाग
  - `docs/chapter-02-ai-development/agents.md` — पर्याय 4: तुलना तक्त्यासह `azd ai agent init` (टेम्पलेट विरुद्ध मॅनिफेस्ट पद्धत)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` — "AZD Extensions for Foundry" आणि "Agent-First Deployment" उपविभाग
  - `docs/chapter-05-multi-agent/README.md` — Quick Start मध्ये आता टेम्पलेट आणि मॅनिफेस्ट-आधारित अशा दोन्ही डिप्लॉयमेंट पद्धती दाखवल्या आहेत
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — Deploy विभागात आता `azd ai agent init` पर्यायाचा समावेश आहे
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` — "AZD Extensions for Diagnostics" उपविभाग
  - `resources/cheat-sheet.md` — `azd extension`, `azd ai agent init`, `azd mcp` आणि `azd infra generate` असलेला नवीन "AI & Extensions Commands" विभाग
- **📦 नवीन AZD AI उदाहरण टेम्पलेट्स** `microsoft-foundry-integration.md` मध्ये:
  - **azure-search-openai-demo-csharp** — Blazor WebAssembly, Semantic Kernel आणि व्हॉइस चॅटच्या समर्थनासह .NET RAG चॅट
  - **azure-search-openai-demo-java** — ACA/AKS डिप्लॉयमेंट पर्यायांसह Langchain4J वापरणारे Java RAG चॅट
  - **contoso-creative-writer** — Azure AI Agent Service, Bing Grounding आणि Prompty वापरणारे मल्टी-एजंट सर्जनशील लेखन अॅप
  - **serverless-chat-langchainjs** — Ollama स्थानिक विकासाच्या समर्थनासह Azure Functions + LangChain.js + Cosmos DB वापरणारे सर्व्हरलेस RAG
  - **chat-with-your-data-solution-accelerator** — अॅडमिन पोर्टल, Teams एकत्रीकरण आणि PostgreSQL/Cosmos DB पर्यायांसह एंटरप्राइझ RAG अॅक्सिलरेटर
  - **azure-ai-travel-agents** — .NET, Python, Java आणि TypeScript मध्ये सर्व्हर असलेले मल्टी-एजंट MCP ऑर्केस्ट्रेशन संदर्भ अॅप
  - **azd-ai-starter** — Azure AI पायाभूत सुविधांसाठी किमान Bicep स्टार्टर टेम्पलेट
  - **🔗 Awesome AZD AI Gallery दुवा** — [awesome-azd AI गॅलरीचा](https://azure.github.io/awesome-azd/?tags=ai) संदर्भ (80+ टेम्पलेट्स)

#### दुरुस्त्या
- **🔗 agents.md नेव्हिगेशन**: मागील/पुढील दुवे आता Chapter 2 README धड्यांच्या क्रमाशी जुळतात (Microsoft Foundry Integration → Agents → AI Model Deployment)
- **🔗 agents.md मधील तुटलेले दुवे**: `production-ai-practices.md` दुरुस्त करून `../chapter-08-production/production-ai-practices.md` केले (3 ठिकाणी)
- **📦 agents.md मधील कालबाह्य कोड**: `opencensus` च्या जागी `azure-monitor-opentelemetry` + OpenTelemetry SDK वापरले
- **🐛 agents.md मधील अवैध API**: `max_tokens` ला `create_agent()` मधून `create_run()` मध्ये `max_completion_tokens` म्हणून हलवले
- **🔢 agents.md मधील टोकन मोजणी**: ढोबळ `len//4` अंदाजाच्या जागी `tiktoken.encoding_for_model()` वापरले
- **azure-search-openai-demo**: सेवा "Cognitive Search + App Service" वरून "Azure AI Search + Azure Container Apps" अशा दुरुस्त केल्या (ऑक्टोबर 2024 मध्ये डीफॉल्ट होस्ट बदलला)
- **contoso-chat**: रेपोच्या प्रत्यक्ष शीर्षक आणि टेक स्टॅकशी जुळण्यासाठी वर्णन Azure AI Foundry + Prompty चा संदर्भ देईल असे अद्ययावत केले

#### काढून टाकले
- **ai-document-processing**: कार्यरत नसलेला टेम्पलेट संदर्भ काढला (रेपो AZD टेम्पलेट म्हणून सार्वजनिकरीत्या उपलब्ध नाही)

#### सुधारणा
- **📝 agents.md सराव**: सराव 1 मध्ये आता अपेक्षित आउटपुट आणि `azd monitor` पायरी दाखवली आहे; सराव 2 मध्ये संपूर्ण `FunctionTool` नोंदणी कोड समाविष्ट केला आहे; सराव 3 मध्ये अस्पष्ट मार्गदर्शनाऐवजी ठोस `prepdocs.py` कमांड दिल्या आहेत
- **📚 agents.md संसाधने**: दस्तऐवजीकरणाचे दुवे सध्याच्या Azure AI Agent Service दस्तऐवज आणि क्विकस्टार्टनुसार अद्ययावत केले
- **📋 agents.md पुढील पायऱ्यांचा तक्ता**: संपूर्ण प्रकरणाचा समावेश करण्यासाठी AI Workshop Lab दुवा जोडला

#### अद्ययावत केलेल्या फाइल्स
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/coordination-patterns.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `resources/cheat-sheet.md`

---

### [v3.17.0] - 2026-02-05

#### अभ्यासक्रम नेव्हिगेशन सुधारणा
**या आवृत्तीत सुधारित तक्ता स्वरूप वापरून README.md प्रकरण नेव्हिगेशन अधिक चांगले केले आहे.**

#### बदल
- **अभ्यासक्रम नकाशा तक्ता**: थेट धड्यांचे दुवे, कालावधीचे अंदाज आणि गुंतागुंतीच्या पातळीची रेटिंग जोडून सुधारित केला
- **फोल्डर स्वच्छता**: अनावश्यक जुने फोल्डर काढले (deployment/, getting-started/, pre-deployment/, troubleshooting/)
- **दुवा प्रमाणीकरण**: अभ्यासक्रम नकाशा तक्त्यातील सर्व 21+ अंतर्गत दुवे तपासले

### [v3.16.0] - 2026-02-05

#### उत्पादन नावांमधील अद्यतने
**या आवृत्तीत उत्पादनांचे संदर्भ सध्याच्या Microsoft ब्रँडिंगनुसार अद्ययावत केले आहेत.**

#### बदल
- **Microsoft Foundry → Microsoft Foundry**: अनुवाद नसलेल्या सर्व फाइल्समधील संदर्भ अद्ययावत केले
- **Azure AI Agent Service → Foundry Agents**: सध्याचे ब्रँडिंग दर्शवण्यासाठी सेवेचे नाव अद्ययावत केले

#### अद्ययावत केलेल्या फाइल्स
- `README.md` - अभ्यासक्रमाचे मुख्य लँडिंग पृष्ठ
- `changelog.md` - आवृत्ती इतिहास
- `course-outline.md` - अभ्यासक्रमाची रचना
- `docs/chapter-02-ai-development/agents.md` - AI एजंट मार्गदर्शक
- `examples/README.md` - उदाहरणांचे दस्तऐवजीकरण
- `workshop/README.md` - कार्यशाळेचे लँडिंग पृष्ठ
- `workshop/docs/index.md` - कार्यशाळेची अनुक्रमणिका
- `workshop/docs/instructions/*.md` - कार्यशाळेच्या सर्व सूचना फाइल्स

---

### [v3.15.0] - 2026-02-05

#### रेपोची मोठी पुनर्रचना: प्रकरण-आधारित फोल्डरची नावे
**या आवृत्तीत अधिक स्पष्ट नेव्हिगेशनसाठी दस्तऐवजीकरणाची स्वतंत्र प्रकरण फोल्डरमध्ये पुनर्रचना केली आहे.**

#### फोल्डरची नावे बदलली
जुन्या फोल्डरच्या जागी प्रकरण क्रमांक असलेले फोल्डर वापरले आहेत:
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- नवीन जोडले: `docs/chapter-05-multi-agent/`

#### फाइल स्थलांतरे
| फाइल | येथून | येथे |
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
| डिप्लॉयमेंटपूर्वीच्या सर्व फाइल्स | pre-deployment/ | chapter-06-pre-deployment/ |
| समस्यानिवारणाच्या सर्व फाइल्स | troubleshooting/ | chapter-07-troubleshooting/ |

#### जोडले
- **📚 प्रकरण README फाइल्स**: प्रत्येक प्रकरण फोल्डरमध्ये README.md तयार केले, ज्यात:
  - शिकण्याची उद्दिष्टे आणि कालावधी
  - वर्णनांसह धड्यांचा तक्ता
  - क्विक स्टार्ट कमांड
  - इतर प्रकरणांचे नेव्हिगेशन

#### बदल
- **🔗 सर्व अंतर्गत दुवे अद्ययावत केले**: सर्व दस्तऐवजीकरण फाइल्समधील 78+ पथ अद्ययावत केले
- **🗺️ मुख्य README.md**: नवीन प्रकरण रचनेनुसार अभ्यासक्रम नकाशा अद्ययावत केला
- **📝 examples/README.md**: प्रकरण फोल्डरकडे निर्देश करणारे संदर्भ अद्ययावत केले

#### काढून टाकले
- जुनी फोल्डर रचना (getting-started/, microsoft-foundry/, deployment/, pre-deployment/, troubleshooting/, ai-foundry/)

---

### [v3.14.0] - 2026-02-05

#### रेपोची पुनर्रचना: प्रकरण नेव्हिगेशन
**या आवृत्तीत प्रकरण नेव्हिगेशनसाठी README फाइल्स जोडल्या (v3.15.0 मध्ये यांची जागा घेतली).**

---

### [v3.13.0] - 2026-02-05

#### नवीन AI एजंट मार्गदर्शक
**या आवृत्तीत Azure Developer CLI वापरून AI एजंट डिप्लॉय करण्यासाठी सर्वसमावेशक मार्गदर्शक जोडला आहे.**

#### जोडले
- **🤖 docs/microsoft-foundry/agents.md**: खालील बाबींचा समावेश असलेला संपूर्ण मार्गदर्शक:
  - AI एजंट म्हणजे काय आणि ते चॅटबॉटपेक्षा कसे वेगळे आहेत
  - तीन क्विक-स्टार्ट एजंट टेम्पलेट्स (Foundry Agents, Prompty, RAG)
  - एजंट आर्किटेक्चर पॅटर्न (एकल एजंट, RAG, मल्टी-एजंट)
  - टूल कॉन्फिगरेशन आणि सानुकूलन
  - मॉनिटरिंग आणि मेट्रिक्स ट्रॅकिंग
  - खर्चविषयक विचार आणि ऑप्टिमायझेशन
  - सर्वसामान्य समस्यानिवारण परिस्थिती
  - यशाचे निकष असलेले तीन प्रात्यक्षिक सराव

#### सामग्रीची रचना
- **परिचय**: नवशिक्यांसाठी एजंट संकल्पना
- **क्विक स्टार्ट**: `azd init --template get-started-with-ai-agents` वापरून एजंट डिप्लॉय करा
- **आर्किटेक्चर पॅटर्न**: एजंट पॅटर्नची दृश्य आकृतिचित्रे
- **कॉन्फिगरेशन**: टूल सेटअप आणि पर्यावरणीय व्हेरिएबल्स
- **मॉनिटरिंग**: Application Insights एकत्रीकरण
- **सराव**: टप्प्याटप्प्याने प्रात्यक्षिक शिक्षण (प्रत्येकी 20-45 मिनिटे)

---

### [v3.12.0] - 2026-02-05

#### DevContainer पर्यावरण अद्यतन
**या आवृत्तीत आधुनिक टूल्स आणि AZD शिकण्याच्या अनुभवासाठी अधिक चांगल्या डीफॉल्ट सेटिंग्जसह विकास कंटेनर कॉन्फिगरेशन अद्ययावत केले आहे.**

#### बदल
- **🐳 बेस इमेज**: `python:3.12-bullseye` वरून `python:3.12-bookworm` मध्ये अद्ययावत केली (नवीनतम Debian स्थिर आवृत्ती)
- **📛 कंटेनरचे नाव**: स्पष्टतेसाठी "Python 3" वरून "AZD for Beginners" असे बदलले

#### जोडले
- **🔧 नवीन Dev Container वैशिष्ट्ये**:
  - Bicep समर्थन सक्षम केलेले `azure-cli`
  - `node:20` (AZD टेम्पलेट्ससाठी LTS आवृत्ती)
  - टेम्पलेट व्यवस्थापनासाठी `github-cli`
  - कंटेनर अॅप डिप्लॉयमेंटसाठी `docker-in-docker`

- **🔌 पोर्ट फॉरवर्डिंग**: सामान्य विकासासाठी पूर्व-कॉन्फिगर केलेले पोर्ट:
  - 8000 (MkDocs पूर्वावलोकन)
  - 3000 (वेब अॅप्स)
  - 5000 (Python Flask)
  - 8080 (API)

- **🧩 नवीन VS Code विस्तार**:
  - `ms-python.vscode-pylance` - सुधारित Python IntelliSense
  - `ms-azuretools.vscode-azurefunctions` - Azure Functions समर्थन
  - `ms-azuretools.vscode-docker` - Docker समर्थन
  - `ms-azuretools.vscode-bicep` - Bicep भाषा समर्थन
  - `ms-azure-devtools.azure-resource-groups` - Azure संसाधन व्यवस्थापन
  - `yzhang.markdown-all-in-one` - Markdown संपादन
  - `DavidAnson.vscode-markdownlint` - Markdown लिंटिंग
  - `bierner.markdown-mermaid` - Mermaid आकृतिचित्र समर्थन
  - `redhat.vscode-yaml` - YAML समर्थन (azure.yaml साठी)
  - `eamodio.gitlens` - Git दृश्यीकरण
  - `mhutchie.git-graph` - Git इतिहास

- **⚙️ VS Code सेटिंग्ज**: Python इंटरप्रिटर, सेव्ह करताना फॉरमॅटिंग आणि व्हाइटस्पेस ट्रिमिंगसाठी डीफॉल्ट सेटिंग्ज जोडल्या

- **📦 requirements-dev.txt अद्ययावत केले**:
  - MkDocs minify प्लगइन जोडले
  - कोड गुणवत्तेसाठी pre-commit जोडले
  - Azure SDK पॅकेजेस जोडली (azure-identity, azure-mgmt-resource)

#### दुरुस्त्या
- **निर्मितीनंतरची कमांड**: कंटेनर सुरू होताना AZD आणि Azure CLI इंस्टॉलेशनची आता पडताळणी करते

---

### [v3.11.0] - 2026-02-05

#### नवशिक्यांसाठी सुलभ README मध्ये व्यापक सुधारणा
**या आवृत्तीत नवशिक्यांसाठी README.md अधिक सुलभ करण्यासाठी मोठ्या सुधारणा केल्या आहेत आणि AI विकासकांसाठी आवश्यक संसाधने जोडली आहेत.**

#### जोडले
- **🆚 Azure CLI विरुद्ध AZD तुलना**: व्यावहारिक उदाहरणांसह प्रत्येक टूल कधी वापरावे याचे स्पष्ट स्पष्टीकरण
- **🌟 Awesome AZD दुवे**: कम्युनिटी टेम्पलेट गॅलरी आणि योगदान संसाधनांचे थेट दुवे:
  - [Awesome AZD गॅलरी](https://azure.github.io/awesome-azd/) - डिप्लॉय करण्यासाठी तयार 200+ टेम्पलेट्स
  - [टेम्पलेट सबमिट करा](https://github.com/Azure/awesome-azd/issues) - कम्युनिटी योगदान
- **🎯 क्विक स्टार्ट मार्गदर्शक**: सुरुवातीसाठी सोपा केलेला 3-टप्प्यांचा विभाग (इंस्टॉल करा → लॉग इन करा → डिप्लॉय करा)
- **📊 अनुभवाधारित नेव्हिगेशन तक्ता**: विकासकाच्या अनुभवाच्या आधारे कुठून सुरुवात करावी याचे स्पष्ट मार्गदर्शन

#### बदल
- **README रचना**: महत्त्वाची माहिती प्रथम देणाऱ्या टप्प्याटप्प्याने उलगडणाऱ्या मांडणीसाठी पुनर्रचना केली
- **परिचय विभाग**: पूर्ण नवशिक्यांसाठी "The Magic of `azd up`" समजावून सांगण्यासाठी पुन्हा लिहिला
- **दुबार सामग्री काढली**: समस्यानिवारणाचा दुबार विभाग काढून टाकला
- **समस्यानिवारण आदेश**: वैध `azd logs` वापरण्यासाठी `azd monitor --logs` संदर्भ दुरुस्त केला

#### दुरुस्त केले
- **🔐 प्रमाणीकरण आदेश**: cheat-sheet.md मध्ये `azd auth login` आणि `azd auth logout` जोडले
- **अवैध आदेश संदर्भ**: README समस्यानिवारण विभागातून उर्वरित `azd logs` काढले

#### नोंदी
- **व्याप्ती**: बदल मुख्य README.md आणि resources/cheat-sheet.md वर लागू केले
- **लक्ष्यित प्रेक्षक**: सुधारणा विशेषतः AZD मध्ये नव्याने सुरुवात करणाऱ्या विकासकांसाठी

---

### [v3.10.0] - 2026-02-05

#### Azure Developer CLI आदेश अचूकता अद्यतन
**ही आवृत्ती दस्तऐवजीकरणातील अस्तित्वात नसलेले AZD आदेश दुरुस्त करते, ज्यामुळे सर्व कोड उदाहरणांमध्ये वैध Azure Developer CLI सिंटॅक्स वापरला जातो.**

#### दुरुस्त केले
- **🔧 अस्तित्वात नसलेले AZD आदेश काढले**: अवैध आदेशांचे सर्वसमावेशक परीक्षण आणि दुरुस्ती:
  - `azd logs` (अस्तित्वात नाही) → त्याऐवजी `azd monitor --logs` किंवा Azure CLI पर्याय वापरले
  - `azd service` उपआदेश (अस्तित्वात नाहीत) → त्याऐवजी `azd show` आणि Azure CLI वापरले
  - `azd infra import/export/validate` (अस्तित्वात नाहीत) → काढले किंवा वैध पर्यायांनी बदलले
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` फ्लॅग (अस्तित्वात नाहीत) → काढले
  - `azd provision --what-if/--rollback` फ्लॅग (अस्तित्वात नाहीत) → `--preview` वापरण्यासाठी अद्ययावत केले
  - `azd config validate` (अस्तित्वात नाही) → त्याऐवजी `azd config list` वापरले
  - `azd info`, `azd history`, `azd metrics` (अस्तित्वात नाहीत) → काढले

- **📚 आदेश दुरुस्त्यांसह अद्ययावत केलेल्या फाइल्स**:
  - `resources/cheat-sheet.md`: आदेश संदर्भाची मोठ्या प्रमाणावर पुनर्रचना केली
  - `docs/deployment/deployment-guide.md`: रोलबॅक आणि डिप्लॉयमेंट धोरणे दुरुस्त केली
  - `docs/troubleshooting/debugging.md`: लॉग विश्लेषण विभाग दुरुस्त केले
  - `docs/troubleshooting/common-issues.md`: समस्यानिवारण आदेश अद्ययावत केले
  - `docs/troubleshooting/ai-troubleshooting.md`: AZD डीबगिंग विभाग दुरुस्त केला
  - `docs/getting-started/azd-basics.md`: मॉनिटरिंग आदेश दुरुस्त केले
  - `docs/getting-started/first-project.md`: मॉनिटरिंग आणि डीबगिंग उदाहरणे अद्ययावत केली
  - `docs/getting-started/installation.md`: मदत आणि आवृत्तीची उदाहरणे दुरुस्त केली
  - `docs/pre-deployment/application-insights.md`: लॉग पाहण्याचे आदेश दुरुस्त केले
  - `docs/pre-deployment/coordination-patterns.md`: एजंट डीबगिंग आदेश दुरुस्त केले

- **📝 आवृत्ती संदर्भ अद्ययावत केला**: 
  - `docs/getting-started/installation.md`: हार्डकोड केलेली `1.5.0` आवृत्ती बदलून रिलीजच्या दुव्यासह सर्वसाधारण `1.x.x` वापरले

#### बदलले
- **रोलबॅक धोरणे**: Git-आधारित रोलबॅक वापरण्यासाठी दस्तऐवजीकरण अद्ययावत केले (AZD मध्ये अंगभूत रोलबॅक नाही)
- **लॉग पाहणे**: `azd logs` संदर्भ बदलून `azd monitor --logs`, `azd monitor --live` आणि Azure CLI आदेश वापरले
- **कार्यक्षमता विभाग**: अस्तित्वात नसलेले समांतर/वाढीव डिप्लॉयमेंट फ्लॅग काढले आणि वैध पर्याय दिले

#### तांत्रिक तपशील
- **वैध AZD आदेश**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- **वैध azd monitor फ्लॅग**: `--live`, `--logs`, `--overview`
- **काढलेली वैशिष्ट्ये**: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### नोंदी
- **पडताळणी**: Azure Developer CLI v1.23.x शी आदेशांची पडताळणी केली

---

### [v3.9.0] - 2026-02-05

#### कार्यशाळा पूर्णता आणि दस्तऐवजीकरण गुणवत्ता अद्यतन
**ही आवृत्ती परस्परसंवादी कार्यशाळा मॉड्यूल्स पूर्ण करते, तुटलेले सर्व दस्तऐवजीकरण दुवे दुरुस्त करते आणि Microsoft AZD वापरणाऱ्या AI विकासकांसाठी एकूण आशय गुणवत्ता सुधारते.**

#### जोडले
- **📝 CONTRIBUTING.md**: योगदानासाठी नवीन मार्गदर्शक दस्तऐवज, ज्यामध्ये:
  - समस्या नोंदवण्यासाठी आणि बदल सुचवण्यासाठी स्पष्ट सूचना
  - नवीन आशयासाठी दस्तऐवजीकरण मानके
  - कोड उदाहरणांसाठी मार्गदर्शक तत्त्वे आणि कमिट संदेश पद्धती
  - समुदाय सहभागाची माहिती

#### पूर्ण केले
- **🎯 कार्यशाळा मॉड्यूल 7 (समारोप)**: पूर्णपणे तयार केलेले समारोप मॉड्यूल, ज्यामध्ये:
  - कार्यशाळेतील उपलब्धींचा सर्वसमावेशक सारांश
  - AZD, टेम्पलेट्स आणि Microsoft Foundry यांवरील प्रभुत्वाचा समावेश असलेला प्रमुख संकल्पना विभाग
  - पुढील शिक्षण प्रवासासाठी शिफारसी
  - कठीणतेच्या श्रेणींसह कार्यशाळेतील आव्हानात्मक सराव
  - समुदाय अभिप्राय आणि मदतीचे दुवे

- **📚 कार्यशाळा मॉड्यूल 3 (विघटन)**: शिकण्याची उद्दिष्टे अद्ययावत केली, ज्यामध्ये:
  - MCP सर्व्हर्ससह GitHub Copilot सक्रिय करण्याबाबत मार्गदर्शन
  - AZD टेम्पलेट फोल्डर संरचनेची समज
  - इन्फ्रास्ट्रक्चर-ॲज-कोड (Bicep) संघटन पद्धती
  - प्रत्यक्ष प्रयोगशाळेच्या सूचना

- **🔧 कार्यशाळा मॉड्यूल 6 (विघटन)**: पूर्ण केले, ज्यामध्ये:
  - संसाधन स्वच्छता आणि खर्च व्यवस्थापनाची उद्दिष्टे
  - सुरक्षित इन्फ्रास्ट्रक्चर डिप्रोव्हिजनिंगसाठी `azd down` चा वापर
  - सॉफ्ट-डिलीट केलेल्या कॉग्निटिव्ह सेवांच्या पुनर्प्राप्तीबाबत मार्गदर्शन
  - GitHub Copilot आणि Azure Portal साठी बोनस शोध-सूचना

#### दुरुस्त केले
- **🔗 तुटलेल्या दुव्यांची दुरुस्ती**: अंतर्गत दस्तऐवजीकरणातील 15 पेक्षा अधिक तुटलेले दुवे दुरुस्त केले:
  - `docs/ai-foundry/ai-model-deployment.md`: microsoft-foundry-integration.md चे पथ दुरुस्त केले
  - `docs/troubleshooting/ai-troubleshooting.md`: ai-model-deployment.md आणि production-ai-practices.md चे पथ दुरुस्त केले
  - `docs/getting-started/first-project.md`: अस्तित्वात नसलेली cicd-integration.md बदलून deployment-guide.md वापरली
  - `examples/retail-scenario.md`: FAQ आणि समस्यानिवारण मार्गदर्शकाचे पथ दुरुस्त केले
  - `examples/container-app/microservices/README.md`: अभ्यासक्रमाचे मुख्यपृष्ठ आणि डिप्लॉयमेंट मार्गदर्शकाचे पथ दुरुस्त केले
  - `resources/faq.md` आणि `resources/glossary.md`: AI प्रकरणांचे संदर्भ अद्ययावत केले
  - `course-outline.md`: प्रशिक्षक मार्गदर्शक आणि AI कार्यशाळा प्रयोगशाळेचे संदर्भ दुरुस्त केले

- **📅 कार्यशाळा स्थिती बॅनर**: "बांधकाम सुरू आहे" ऐवजी फेब्रुवारी 2026 च्या तारखेसह सक्रिय कार्यशाळेची स्थिती दर्शवली

- **🔗 कार्यशाळा नेव्हिगेशन**: अस्तित्वात नसलेल्या lab-1-azd-basics फोल्डरकडे निर्देश करणारे कार्यशाळेच्या README.md मधील तुटलेले नेव्हिगेशन दुवे दुरुस्त केले

#### बदलले
- **कार्यशाळेचे सादरीकरण**: "बांधकाम सुरू आहे" ही चेतावणी काढली; कार्यशाळा आता पूर्ण झाली असून वापरासाठी तयार आहे
- **नेव्हिगेशन सुसंगतता**: सर्व कार्यशाळा मॉड्यूल्समध्ये योग्य आंतर-मॉड्यूल नेव्हिगेशन असल्याची खात्री केली
- **शिकण्याच्या मार्गाचे संदर्भ**: योग्य microsoft-foundry पथ वापरण्यासाठी प्रकरणांचे परस्पर-संदर्भ अद्ययावत केले

#### पडताळले
- ✅ सर्व इंग्रजी मार्कडाउन फाइल्समधील अंतर्गत दुवे वैध आहेत
- ✅ कार्यशाळेचे 0-7 मॉड्यूल्स शिकण्याच्या उद्दिष्टांसह पूर्ण आहेत
- ✅ प्रकरणे आणि मॉड्यूल्समधील नेव्हिगेशन योग्यरीत्या कार्य करते
- ✅ Microsoft AZD वापरणाऱ्या AI विकासकांसाठी आशय योग्य आहे
- ✅ संपूर्ण दस्तऐवजात नवशिक्यांसाठी अनुकूल भाषा आणि संरचना कायम ठेवली आहे
- ✅ CONTRIBUTING.md समुदायातील योगदानकर्त्यांसाठी स्पष्ट मार्गदर्शन देते

#### तांत्रिक अंमलबजावणी
- **दुवा पडताळणी**: स्वयंचलित PowerShell स्क्रिप्टने सर्व .md अंतर्गत दुवे तपासले
- **आशय परीक्षण**: कार्यशाळेची पूर्णता आणि नवशिक्यांसाठी उपयुक्ततेचे मॅन्युअल पुनरावलोकन
- **नेव्हिगेशन प्रणाली**: प्रकरणे आणि मॉड्यूल्ससाठी सुसंगत नेव्हिगेशन पद्धती लागू केल्या

#### नोंदी
- **व्याप्ती**: बदल केवळ इंग्रजी दस्तऐवजीकरणावर लागू केले
- **भाषांतरे**: या आवृत्तीत भाषांतर फोल्डर्स अद्ययावत केले नाहीत (स्वयंचलित भाषांतर नंतर समक्रमित होईल)
- **कार्यशाळेचा कालावधी**: पूर्ण कार्यशाळा आता 3-4 तासांचे प्रत्यक्ष शिक्षण देते

---

### [v3.8.0] - 2025-11-19

#### प्रगत दस्तऐवजीकरण: मॉनिटरिंग, सुरक्षा आणि बहु-एजंट पद्धती
**ही आवृत्ती उत्पादन डिप्लॉयमेंटसाठी Application Insights एकत्रीकरण, प्रमाणीकरण पद्धती आणि बहु-एजंट समन्वय यांवरील सर्वसमावेशक A-श्रेणीचे धडे जोडते.**

#### जोडले
- **📊 Application Insights एकत्रीकरणाचा धडा**: `docs/pre-deployment/application-insights.md` मध्ये:
  - स्वयंचलित तरतुदीसह AZD-केंद्रित डिप्लॉयमेंट
  - Application Insights + Log Analytics साठी संपूर्ण Bicep टेम्पलेट्स
  - सानुकूल टेलिमेट्रीसह कार्यरत Python ॲप्लिकेशन्स (1,200 पेक्षा अधिक ओळी)
  - AI/LLM मॉनिटरिंग पद्धती (Microsoft Foundry Models टोकन/खर्च ट्रॅकिंग)
  - 6 Mermaid आकृत्या (आर्किटेक्चर, वितरित ट्रेसिंग, टेलिमेट्री प्रवाह)
  - 3 प्रत्यक्ष सराव (अलर्ट्स, डॅशबोर्ड्स, AI मॉनिटरिंग)
  - Kusto क्वेरी उदाहरणे आणि खर्च अनुकूलन धोरणे
  - लाइव्ह मेट्रिक्स स्ट्रीमिंग आणि रिअल-टाइम डीबगिंग
  - उत्पादनासाठी सज्ज पद्धतींसह 40-50 मिनिटांचा शिकण्याचा कालावधी

- **🔐 प्रमाणीकरण आणि सुरक्षा पद्धतींचा धडा**: `docs/getting-started/authsecurity.md` मध्ये:
  - 3 प्रमाणीकरण पद्धती (कनेक्शन स्ट्रिंग्स, Key Vault, व्यवस्थापित ओळख)
  - सुरक्षित डिप्लॉयमेंटसाठी संपूर्ण Bicep इन्फ्रास्ट्रक्चर टेम्पलेट्स
  - Azure SDK एकत्रीकरणासह Node.js ॲप्लिकेशन कोड
  - 3 संपूर्ण सराव (व्यवस्थापित ओळख सक्षम करणे, वापरकर्ता-नियुक्त ओळख, Key Vault रोटेशन)
  - सुरक्षा सर्वोत्तम पद्धती आणि RBAC कॉन्फिगरेशन्स
  - समस्यानिवारण मार्गदर्शक आणि खर्च विश्लेषण
  - उत्पादनासाठी सज्ज, पासवर्डविरहित प्रमाणीकरण पद्धती

- **🤖 बहु-एजंट समन्वय पद्धतींचा धडा**: `docs/pre-deployment/coordination-patterns.md` मध्ये:
  - 5 समन्वय पद्धती (क्रमवार, समांतर, श्रेणीबद्ध, इव्हेंट-आधारित, सहमती-आधारित)
  - पूर्ण ऑर्केस्ट्रेटर सेवा अंमलबजावणी (Python/Flask, 1,500 पेक्षा अधिक ओळी)
  - 3 विशेषीकृत एजंट अंमलबजावण्या (संशोधक, लेखक, संपादक)
  - संदेश रांगेत ठेवण्यासाठी Service Bus एकत्रीकरण
  - वितरित प्रणालींसाठी Cosmos DB स्थिती व्यवस्थापन
  - एजंट परस्परसंवाद दर्शवणाऱ्या 6 Mermaid आकृत्या
  - 3 प्रगत सराव (टाइमआउट हाताळणी, पुनर्प्रयत्न तर्क, सर्किट ब्रेकर)
  - अनुकूलन धोरणांसह खर्चाचा तपशील ($240-565/महिना)
  - मॉनिटरिंगसाठी Application Insights एकत्रीकरण

#### वर्धित केले
- **डिप्लॉयमेंटपूर्व प्रकरण**: आता सर्वसमावेशक मॉनिटरिंग आणि समन्वय पद्धतींचा समावेश आहे
- **सुरुवात कशी करावी प्रकरण**: व्यावसायिक प्रमाणीकरण पद्धतींसह वर्धित केले
- **उत्पादन सज्जता**: सुरक्षेपासून निरीक्षणक्षमतेपर्यंतचे संपूर्ण मार्गदर्शन
- **अभ्यासक्रमाची रूपरेषा**: प्रकरणे 3 आणि 6 मधील नवीन धड्यांचे संदर्भ देण्यासाठी अद्ययावत केली

#### बदलले
- **शिकण्याची प्रगती**: संपूर्ण अभ्यासक्रमात सुरक्षा आणि मॉनिटरिंगचे अधिक चांगले एकत्रीकरण
- **दस्तऐवजीकरण गुणवत्ता**: नवीन धड्यांमध्ये सुसंगत A-श्रेणी मानके (95-97%)
- **उत्पादन पद्धती**: एंटरप्राइझ डिप्लॉयमेंटसाठी सुरुवातीपासून शेवटपर्यंतचे संपूर्ण मार्गदर्शन

#### सुधारले
- **विकसक अनुभव**: विकासापासून उत्पादन मॉनिटरिंगपर्यंतचा स्पष्ट मार्ग
- **सुरक्षा मानके**: प्रमाणीकरण आणि गुपित व्यवस्थापनासाठी व्यावसायिक पद्धती
- **निरीक्षणक्षमता**: AZD सह Application Insights चे संपूर्ण एकत्रीकरण
- **AI वर्कलोड्स**: Microsoft Foundry Models आणि बहु-एजंट प्रणालींसाठी विशेष मॉनिटरिंग

#### पडताळले
- ✅ सर्व धड्यांमध्ये कार्यरत कोडचा पूर्ण समावेश आहे (फक्त तुकडे नाहीत)
- ✅ दृश्यात्मक शिक्षणासाठी Mermaid आकृत्या (3 धड्यांमध्ये एकूण 19)
- ✅ पडताळणीच्या टप्प्यांसह प्रत्यक्ष सराव (एकूण 9)
- ✅ `azd up` द्वारे डिप्लॉय करता येणारे उत्पादनासाठी सज्ज Bicep टेम्पलेट्स
- ✅ खर्च विश्लेषण आणि अनुकूलन धोरणे
- ✅ समस्यानिवारण मार्गदर्शक आणि सर्वोत्तम पद्धती
- ✅ पडताळणी आदेशांसह ज्ञान तपासणी टप्पे

#### दस्तऐवजीकरण श्रेणीकरणाचे निकाल
- **docs/pre-deployment/application-insights.md**: - सर्वसमावेशक मॉनिटरिंग मार्गदर्शक
- **docs/getting-started/authsecurity.md**: - व्यावसायिक सुरक्षा पद्धती
- **docs/pre-deployment/coordination-patterns.md**: - प्रगत बहु-एजंट आर्किटेक्चर्स
- **एकूण नवीन आशय**: - सुसंगत उच्च-गुणवत्तेची मानके

#### तांत्रिक अंमलबजावणी
- **Application Insights**: Log Analytics + सानुकूल टेलिमेट्री + वितरित ट्रेसिंग
- **प्रमाणीकरण**: Managed Identity + Key Vault + RBAC पद्धती
- **बहु-एजंट**: Service Bus + Cosmos DB + Container Apps + ऑर्केस्ट्रेशन
- **मॉनिटरिंग**: लाइव्ह मेट्रिक्स + Kusto क्वेरी + अलर्ट्स + डॅशबोर्ड्स
- **खर्च व्यवस्थापन**: सॅम्पलिंग धोरणे, रिटेन्शन धोरणे, बजेट नियंत्रण

### [v3.7.0] - 2025-11-19

#### दस्तऐवजीकरण गुणवत्ता सुधारणा आणि Microsoft Foundry Models चे नवीन उदाहरण
**ही आवृत्ती संपूर्ण रिपॉझिटरीतील दस्तऐवजीकरण गुणवत्ता वाढवते आणि gpt-4.1 चॅट इंटरफेससह Microsoft Foundry Models डिप्लॉयमेंटचे संपूर्ण उदाहरण जोडते.**

#### जोडले
- **🤖 Microsoft Foundry Models चॅट उदाहरण**: `examples/azure-openai-chat/` मध्ये कार्यरत अंमलबजावणीसह संपूर्ण gpt-4.1 डिप्लॉयमेंट:
  - Microsoft Foundry Models चे संपूर्ण इन्फ्रास्ट्रक्चर (gpt-4.1 मॉडेल डिप्लॉयमेंट)
  - संभाषण इतिहासासह Python कमांड-लाइन चॅट इंटरफेस
  - API की सुरक्षितपणे साठवण्यासाठी Key Vault एकत्रीकरण
  - टोकन वापर ट्रॅकिंग आणि खर्चाचा अंदाज
  - दर मर्यादा आणि त्रुटी हाताळणी
  - 35-45 मिनिटांच्या डिप्लॉयमेंट मार्गदर्शकासह सर्वसमावेशक README
  - उत्पादनासाठी सज्ज 11 फाइल्स (Bicep टेम्पलेट्स, Python ॲप, कॉन्फिगरेशन)
- **📚 दस्तऐवजीकरण सराव**: कॉन्फिगरेशन मार्गदर्शकात प्रत्यक्ष सराव जोडले:
  - सराव 1: बहु-पर्यावरण कॉन्फिगरेशन (15 मिनिटे)
  - सराव 2: गुपित व्यवस्थापनाचा सराव (10 मिनिटे)
  - यशाचे स्पष्ट निकष आणि पडताळणीचे टप्पे
- **✅ डिप्लॉयमेंट पडताळणी**: डिप्लॉयमेंट मार्गदर्शकात पडताळणी विभाग जोडला:
  - आरोग्य तपासणी प्रक्रिया
  - यशाच्या निकषांची तपासणीसूची
  - सर्व डिप्लॉयमेंट आदेशांसाठी अपेक्षित आउटपुट
  - समस्यानिवारणासाठी झटपट संदर्भ

#### वर्धित केले
- **examples/README.md**: A-श्रेणीच्या गुणवत्तेपर्यंत (93%) अद्ययावत केले:
  - सर्व संबंधित विभागांमध्ये azure-openai-chat जोडले
  - स्थानिक उदाहरणांची संख्या 3 वरून 4 केली
  - AI ॲप्लिकेशन उदाहरणांच्या तक्त्यात जोडले
  - मध्यम स्तरावरील वापरकर्त्यांसाठीच्या क्विक स्टार्टमध्ये समाविष्ट केले
  - Microsoft Foundry Templates विभागात जोडले
  - तुलना मॅट्रिक्स आणि तंत्रज्ञान शोध विभाग अद्ययावत केले
- **दस्तऐवज गुणवत्ता**: docs फोल्डरमध्ये B+ (87%) → A- (92%) अशी सुधारणा:
  - महत्त्वाच्या कमांड उदाहरणांमध्ये अपेक्षित आउटपुट जोडले
  - कॉन्फिगरेशनमधील बदलांसाठी पडताळणीच्या पायऱ्या समाविष्ट केल्या
  - व्यावहारिक सरावांद्वारे प्रत्यक्ष कृतीतून शिकण्याचा अनुभव अधिक समृद्ध केला

#### बदल
- **शिकण्याची प्रगती**: मध्यम स्तरावरील शिकणाऱ्यांसाठी AI उदाहरणांचे अधिक चांगले एकत्रीकरण
- **दस्तऐवजीकरण रचना**: स्पष्ट परिणामांसह अधिक कृतीयोग्य सराव
- **पडताळणी प्रक्रिया**: महत्त्वाच्या कार्यप्रवाहांमध्ये स्पष्ट यश निकष जोडले

#### सुधारणा
- **डेव्हलपर अनुभव**: Microsoft Foundry Models चे डिप्लॉयमेंट आता 35-45 मिनिटांत पूर्ण होते (गुंतागुंतीच्या पर्यायांसाठी लागणाऱ्या 60-90 मिनिटांच्या तुलनेत)
- **खर्च पारदर्शकता**: Microsoft Foundry Models उदाहरणासाठी स्पष्ट खर्च अंदाज ($50-200/month)
- **शिकण्याचा मार्ग**: AI डेव्हलपरसाठी azure-openai-chat हा स्पष्ट प्रारंभबिंदू
- **दस्तऐवजीकरण मानके**: अपेक्षित आउटपुट आणि पडताळणीच्या पायऱ्यांमध्ये सुसंगतता

#### पडताळणी
- ✅ Microsoft Foundry Models उदाहरण `azd up` सह पूर्णपणे कार्यरत
- ✅ अंमलबजावणीच्या सर्व 11 फाइल्स वाक्यरचनात्मकदृष्ट्या योग्य
- ✅ README मधील सूचना प्रत्यक्ष डिप्लॉयमेंट अनुभवाशी जुळतात
- ✅ 8+ ठिकाणांवरील दस्तऐवजीकरण दुवे अद्ययावत केले
- ✅ उदाहरणांची अनुक्रमणिका 4 स्थानिक उदाहरणे अचूकपणे दर्शवते
- ✅ तक्त्यांमध्ये कोणतेही दुबार बाह्य दुवे नाहीत
- ✅ सर्व नेव्हिगेशन संदर्भ योग्य

#### तांत्रिक अंमलबजावणी
- **Microsoft Foundry Models आर्किटेक्चर**: gpt-4.1 + Key Vault + Container Apps पॅटर्न
- **सुरक्षा**: Managed Identity साठी सज्ज, Key Vault मध्ये सिक्रेट्स
- **मॉनिटरिंग**: Application Insights एकत्रीकरण
- **खर्च व्यवस्थापन**: टोकन ट्रॅकिंग आणि वापराचे ऑप्टिमायझेशन
- **डिप्लॉयमेंट**: संपूर्ण सेटअपसाठी एकच `azd up` कमांड

### [v3.6.0] - 2025-11-19

#### प्रमुख अपडेट: Container App डिप्लॉयमेंटची उदाहरणे
**या आवृत्तीत Azure Developer CLI (AZD) वापरून कंटेनर ॲप्लिकेशन्स डिप्लॉय करण्याची सर्वसमावेशक, उत्पादनासाठी सज्ज उदाहरणे, संपूर्ण दस्तऐवजीकरण आणि शिकण्याच्या मार्गातील एकत्रीकरण समाविष्ट आहे.**

#### जोडले
- **🚀 Container App उदाहरणे**: `examples/container-app/` मध्ये नवीन स्थानिक उदाहरणे:
  - [मास्टर मार्गदर्शक](examples/container-app/README.md): कंटेनराइज्ड डिप्लॉयमेंट्स, द्रुत प्रारंभ, उत्पादन आणि प्रगत पॅटर्न्सचा संपूर्ण आढावा
  - [सुलभ Flask API](../../examples/container-app/simple-flask-api): scale-to-zero, health probes, मॉनिटरिंग आणि समस्यानिवारणासह नवशिक्यांसाठी अनुकूल REST API
  - [मायक्रोसर्व्हिसेस आर्किटेक्चर](../../examples/container-app/microservices): उत्पादनासाठी सज्ज बहु-सेवा डिप्लॉयमेंट (API Gateway, Product, Order, User, Notification), असिंक्रोनस मेसेजिंग, Service Bus, Cosmos DB, Azure SQL, वितरित ट्रेसिंग, blue-green/canary डिप्लॉयमेंट
- **सर्वोत्तम पद्धती**: कंटेनराइज्ड वर्कलोड्ससाठी सुरक्षा, मॉनिटरिंग, खर्च ऑप्टिमायझेशन आणि CI/CD मार्गदर्शन
- **कोड नमुने**: संपूर्ण `azure.yaml`, Bicep टेम्पलेट्स आणि बहुभाषिक सेवा अंमलबजावण्या (Python, Node.js, C#, Go)
- **चाचणी आणि समस्यानिवारण**: एंड-टू-एंड चाचणी परिस्थिती, मॉनिटरिंग कमांड्स, समस्यानिवारण मार्गदर्शन

#### बदल
- **README.md**: "Local Examples - Container Applications" अंतर्गत नवीन Container App उदाहरणे दाखवण्यासाठी आणि त्यांचे दुवे जोडण्यासाठी अद्ययावत केले
- **examples/README.md**: Container App उदाहरणे ठळकपणे दाखवण्यासाठी, तुलना मॅट्रिक्समध्ये नोंदी जोडण्यासाठी आणि तंत्रज्ञान/आर्किटेक्चर संदर्भ अद्ययावत करण्यासाठी अद्ययावत केले
- **अभ्यासक्रमाची रूपरेषा आणि अभ्यास मार्गदर्शक**: संबंधित प्रकरणांमध्ये नवीन Container App उदाहरणे आणि डिप्लॉयमेंट पॅटर्न्सचे संदर्भ देण्यासाठी अद्ययावत केले

#### पडताळणी
- ✅ सर्व नवीन उदाहरणे `azd up` सह डिप्लॉय करता येतात आणि सर्वोत्तम पद्धतींचे पालन करतात
- ✅ दस्तऐवजीकरणातील परस्पर दुवे आणि नेव्हिगेशन अद्ययावत केले
- ✅ उदाहरणांमध्ये नवशिक्यांपासून प्रगत स्तरापर्यंतच्या परिस्थितींचा, उत्पादनासाठी सज्ज मायक्रोसर्व्हिसेससह, समावेश आहे

#### नोंदी
- **व्याप्ती**: केवळ इंग्रजी दस्तऐवजीकरण आणि उदाहरणे
- **पुढील पावले**: भविष्यातील आवृत्त्यांमध्ये अतिरिक्त प्रगत कंटेनर पॅटर्न्स आणि CI/CD ऑटोमेशनसह विस्तार

### [v3.5.0] - 2025-11-19

#### उत्पादनाचे पुनर्ब्रँडिंग: Microsoft Foundry
**या आवृत्तीत Microsoft च्या अधिकृत पुनर्ब्रँडिंगनुसार, सर्व इंग्रजी दस्तऐवजीकरणामध्ये "Microsoft Foundry" हे उत्पादनाचे नाव बदलून "Microsoft Foundry" करण्याची सर्वसमावेशक प्रक्रिया राबवली आहे.**

#### बदल
- **🔄 उत्पादनाच्या नावाचे अद्यतन**: "Microsoft Foundry" वरून "Microsoft Foundry" असे संपूर्ण पुनर्ब्रँडिंग
  - `docs/` फोल्डरमधील इंग्रजी दस्तऐवजीकरणातील सर्व संदर्भ अद्ययावत केले
  - फोल्डरचे नाव बदलले: `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - फाइलचे नाव बदलले: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - एकूण: 7 दस्तऐवजीकरण फाइल्समधील 23 मजकूर संदर्भ अद्ययावत केले

- **📁 फोल्डर रचनेतील बदल**:
  - `docs/ai-foundry/` चे नाव बदलून `docs/microsoft-foundry/` केले
  - नवीन फोल्डर रचनेनुसार सर्व परस्पर संदर्भ अद्ययावत केले
  - सर्व दस्तऐवजीकरणातील नेव्हिगेशन दुव्यांची पडताळणी केली

- **📄 फाइलची नावे बदलली**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - नवीन फाइलनावाचा संदर्भ देण्यासाठी सर्व अंतर्गत दुवे अद्ययावत केले

#### अद्ययावत केलेल्या फाइल्स
- **प्रकरणांचे दस्तऐवजीकरण** (7 फाइल्स):
  - `docs/microsoft-foundry/ai-model-deployment.md` - 3 नेव्हिगेशन दुवे अद्ययावत केले
  - `docs/microsoft-foundry/ai-workshop-lab.md` - उत्पादनाच्या नावाचे 4 संदर्भ अद्ययावत केले
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - Microsoft Foundry आधीपासून वापरत होते (मागील अद्यतनांपासून)
  - `docs/microsoft-foundry/production-ai-practices.md` - 3 संदर्भ अद्ययावत केले (आढावा, समुदाय अभिप्राय, दस्तऐवजीकरण)
  - `docs/getting-started/azd-basics.md` - 4 परस्पर संदर्भ दुवे अद्ययावत केले
  - `docs/getting-started/first-project.md` - प्रकरण नेव्हिगेशनचे 2 दुवे अद्ययावत केले
  - `docs/getting-started/installation.md` - पुढील प्रकरणाचे 2 दुवे अद्ययावत केले
  - `docs/troubleshooting/ai-troubleshooting.md` - 3 संदर्भ अद्ययावत केले (नेव्हिगेशन, Discord समुदाय)
  - `docs/troubleshooting/common-issues.md` - 1 नेव्हिगेशन दुवा अद्ययावत केला
  - `docs/troubleshooting/debugging.md` - 1 नेव्हिगेशन दुवा अद्ययावत केला

- **अभ्यासक्रम रचना फाइल्स** (2 फाइल्स):
  - `README.md` - 17 संदर्भ अद्ययावत केले (अभ्यासक्रमाचा आढावा, प्रकरणांची शीर्षके, टेम्पलेट्स विभाग, समुदायातील माहिती)
  - `course-outline.md` - 14 संदर्भ अद्ययावत केले (आढावा, शिकण्याची उद्दिष्टे, प्रकरणांची साधने)

#### पडताळणी
- ✅ इंग्रजी दस्तऐवजांमध्ये "ai-foundry" फोल्डर पथाचे कोणतेही शिल्लक संदर्भ नाहीत
- ✅ इंग्रजी दस्तऐवजांमध्ये "Microsoft Foundry" उत्पादन नावाचे कोणतेही शिल्लक संदर्भ नाहीत
- ✅ नवीन फोल्डर रचनेनुसार सर्व नेव्हिगेशन दुवे कार्यरत
- ✅ फाइल आणि फोल्डरची नावे यशस्वीरीत्या बदलली
- ✅ प्रकरणांमधील परस्पर संदर्भांची पडताळणी केली

#### नोंदी
- **व्याप्ती**: बदल केवळ `docs/` फोल्डरमधील इंग्रजी दस्तऐवजीकरणावर लागू केले
- **भाषांतरे**: या आवृत्तीत भाषांतर फोल्डर्स (`translations/`) अद्ययावत केले नाहीत
- **कार्यशाळा**: या आवृत्तीत कार्यशाळेची सामग्री (`workshop/`) अद्ययावत केली नाही
- **उदाहरणे**: उदाहरणांच्या फाइल्समध्ये अद्याप जुनी नामकरण पद्धत असू शकते (भविष्यातील अद्यतनात यावर काम केले जाईल)
- **बाह्य दुवे**: बाह्य URL आणि GitHub रेपॉझिटरी संदर्भ अपरिवर्तित आहेत

#### योगदानकर्त्यांसाठी स्थलांतर मार्गदर्शक
तुमच्या स्थानिक ब्रँचेसमध्ये किंवा दस्तऐवजीकरणात जुन्या रचनेचे संदर्भ असल्यास:
1. फोल्डरचे संदर्भ अद्ययावत करा: `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. फाइलचे संदर्भ अद्ययावत करा: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. उत्पादनाचे नाव बदला: "Microsoft Foundry" → "Microsoft Foundry"
4. सर्व अंतर्गत दस्तऐवजीकरण दुवे अजूनही कार्यरत आहेत याची पडताळणी करा

---

### [v3.4.0] - 2025-10-24

#### पायाभूत सुविधांचे पूर्वावलोकन आणि पडताळणीतील सुधारणा
**या आवृत्तीत Azure Developer CLI च्या नवीन पूर्वावलोकन वैशिष्ट्यासाठी सर्वसमावेशक समर्थन दिले आहे आणि कार्यशाळेतील वापरकर्त्यांचा अनुभव अधिक चांगला केला आहे.**

#### जोडले
- **🧪 azd provision --preview वैशिष्ट्याचे दस्तऐवजीकरण**: पायाभूत सुविधांच्या पूर्वावलोकनाच्या नवीन क्षमतेचे सर्वसमावेशक विवेचन
  - चीट शीटमध्ये कमांड संदर्भ आणि वापराची उदाहरणे
  - वापराची प्रकरणे आणि फायदे यांसह तरतूद मार्गदर्शकामध्ये तपशीलवार एकत्रीकरण
  - अधिक सुरक्षित डिप्लॉयमेंट पडताळणीसाठी प्रारंभपूर्व तपासणीचे एकत्रीकरण
  - सुरक्षिततेला प्राधान्य देणाऱ्या डिप्लॉयमेंट पद्धतींसह प्रारंभ मार्गदर्शक अद्ययावत केले
- **🚧 कार्यशाळेची स्थिती दर्शवणारा बॅनर**: कार्यशाळेच्या विकासाची स्थिती दर्शवणारा व्यावसायिक HTML बॅनर
  - स्पष्ट वापरकर्ता संवादासाठी बांधकाम दर्शकांसह ग्रेडियंट डिझाइन
  - पारदर्शकतेसाठी शेवटचे अद्यतन केल्याची वेळ
  - सर्व प्रकारच्या उपकरणांसाठी मोबाइल-प्रतिसादक्षम डिझाइन

#### अधिक समृद्ध केले
- **पायाभूत सुविधांची सुरक्षा**: डिप्लॉयमेंटच्या संपूर्ण दस्तऐवजीकरणात पूर्वावलोकन कार्यक्षमता एकत्रित केली
- **डिप्लॉयमेंटपूर्व पडताळणी**: स्वयंचलित स्क्रिप्टमध्ये आता पायाभूत सुविधांच्या पूर्वावलोकनाची चाचणी समाविष्ट आहे
- **डेव्हलपर कार्यप्रवाह**: सर्वोत्तम पद्धत म्हणून पूर्वावलोकनाचा समावेश करण्यासाठी कमांड क्रम अद्ययावत केले
- **कार्यशाळेचा अनुभव**: सामग्रीच्या विकासस्थितीबद्दल वापरकर्त्यांना स्पष्ट अपेक्षा दिल्या

#### बदल
- **डिप्लॉयमेंटच्या सर्वोत्तम पद्धती**: पूर्वावलोकन-प्रथम कार्यप्रवाह आता शिफारस केलेला दृष्टिकोन
- **दस्तऐवजीकरणाचा क्रम**: शिकण्याच्या प्रक्रियेत पायाभूत सुविधांची पडताळणी आधीच्या टप्प्यावर आणली
- **कार्यशाळेचे सादरीकरण**: स्पष्ट विकास कालमर्यादेसह व्यावसायिक स्थिती-संवाद

#### सुधारणा
- **सुरक्षिततेला प्राधान्य देणारा दृष्टिकोन**: डिप्लॉयमेंटपूर्वी पायाभूत सुविधांमधील बदलांची पडताळणी करता येते
- **संघ सहकार्य**: पूर्वावलोकनाचे परिणाम पुनरावलोकन आणि मंजुरीसाठी शेअर करता येतात
- **खर्चाची जाणीव**: तरतूद करण्यापूर्वी संसाधनांच्या खर्चाची अधिक चांगली समज
- **जोखीम कमी करणे**: आगाऊ पडताळणीमुळे डिप्लॉयमेंटमधील अपयश कमी झाले

#### तांत्रिक अंमलबजावणी
- **बहु-दस्तऐवज एकत्रीकरण**: पूर्वावलोकन वैशिष्ट्याचे 4 महत्त्वाच्या फाइल्समध्ये दस्तऐवजीकरण
- **कमांड पॅटर्न्स**: संपूर्ण दस्तऐवजीकरणात सुसंगत वाक्यरचना आणि उदाहरणे
- **सर्वोत्तम पद्धतींचे एकत्रीकरण**: पडताळणीच्या कार्यप्रवाहांमध्ये आणि स्क्रिप्ट्समध्ये पूर्वावलोकन समाविष्ट
- **दृश्य संकेत**: सहज शोधता यावे यासाठी स्पष्ट नवीन वैशिष्ट्य खुणा

#### कार्यशाळेची पायाभूत सुविधा
- **स्थिती-संवाद**: ग्रेडियंट शैलीसह व्यावसायिक HTML बॅनर
- **वापरकर्ता अनुभव**: विकासस्थिती स्पष्ट केल्याने गोंधळ टळतो
- **व्यावसायिक सादरीकरण**: अपेक्षा स्पष्ट करताना रेपॉझिटरीची विश्वासार्हता कायम राखते
- **कालमर्यादेतील पारदर्शकता**: जबाबदारी निश्चित करण्यासाठी ऑक्टोबर 2025 मध्ये शेवटचे अद्यतन केल्याची वेळ

### [v3.3.0] - 2025-09-24

#### अधिक समृद्ध कार्यशाळा सामग्री आणि परस्परसंवादी शिक्षण अनुभव
**या आवृत्तीत ब्राउझर-आधारित परस्परसंवादी मार्गदर्शक आणि संरचित शिकण्याच्या मार्गांसह सर्वसमावेशक कार्यशाळा सामग्री सादर केली आहे.**

#### जोडले
- **🎥 परस्परसंवादी कार्यशाळा मार्गदर्शक**: MkDocs पूर्वावलोकन क्षमतेसह ब्राउझर-आधारित कार्यशाळेचा अनुभव
- **📝 संरचित कार्यशाळा सूचना**: शोधापासून सानुकूलित करण्यापर्यंतचा 7-टप्प्यांचा मार्गदर्शित शिक्षणप्रवास
  - 0-Introduction: कार्यशाळेचा आढावा आणि सेटअप
  - 1-Select-AI-Template: टेम्पलेट शोध आणि निवड प्रक्रिया
  - 2-Validate-AI-Template: डिप्लॉयमेंट आणि पडताळणी प्रक्रिया
  - 3-Deconstruct-AI-Template: टेम्पलेट आर्किटेक्चर समजून घेणे
  - 4-Configure-AI-Template: कॉन्फिगरेशन आणि सानुकूलन
  - 5-Customize-AI-Template: प्रगत बदल आणि पुनरावृत्ती
  - 6-Teardown-Infrastructure: स्वच्छता आणि संसाधन व्यवस्थापन
  - 7-Wrap-up: सारांश आणि पुढील पावले
- **🛠️ कार्यशाळेची साधने**: अधिक समृद्ध शिक्षण अनुभवासाठी Material थीमसह MkDocs कॉन्फिगरेशन
- **🎯 प्रत्यक्ष कृतीतून शिकण्याचा मार्ग**: 3-टप्प्यांची पद्धत (शोध → डिप्लॉयमेंट → सानुकूलन)
- **📱 GitHub Codespaces एकत्रीकरण**: विकास वातावरणाचा सहज सेटअप

#### अधिक समृद्ध केले
- **AI Workshop Lab**: सर्वसमावेशक 2-3 तासांच्या संरचित शिक्षण अनुभवासह विस्तारित
- **कार्यशाळेचे दस्तऐवजीकरण**: नेव्हिगेशन आणि दृश्य साधनांसह व्यावसायिक सादरीकरण
- **शिकण्याची प्रगती**: टेम्पलेट निवडीपासून उत्पादन डिप्लॉयमेंटपर्यंत स्पष्ट टप्प्याटप्प्याने मार्गदर्शन
- **डेव्हलपर अनुभव**: विकास कार्यप्रवाह सुलभ करण्यासाठी एकत्रित साधने

#### सुधारणा
- **सुलभता**: शोध, कॉपी कार्यक्षमता आणि थीम टॉगलसह ब्राउझर-आधारित इंटरफेस
- **स्वतःच्या गतीने शिकणे**: वेगवेगळ्या शिकण्याच्या गतींशी जुळवून घेणारी लवचिक कार्यशाळा रचना
- **व्यावहारिक उपयोग**: प्रत्यक्ष जगातील AI टेम्पलेट डिप्लॉयमेंट परिस्थिती
- **समुदाय एकत्रीकरण**: कार्यशाळेतील समर्थन आणि सहकार्यासाठी Discord एकत्रीकरण

#### कार्यशाळेची वैशिष्ट्ये
- **अंतर्भूत शोध**: कीवर्ड आणि धडे पटकन शोधणे
- **कोड ब्लॉक्स कॉपी करा**: सर्व कोड उदाहरणांसाठी होव्हर करून कॉपी करण्याची कार्यक्षमता
- **थीम टॉगल**: वेगवेगळ्या आवडीनिवडींसाठी डार्क/लाइट मोड समर्थन
- **दृश्य सामग्री**: अधिक चांगल्या आकलनासाठी स्क्रीनशॉट्स आणि आकृत्या
- **मदत एकत्रीकरण**: समुदाय समर्थनासाठी थेट Discord प्रवेश

### [v3.2.0] - 2025-09-17

#### प्रमुख नेव्हिगेशन पुनर्रचना आणि प्रकरणांवर आधारित शिक्षण प्रणाली
**या आवृत्तीत संपूर्ण रेपॉझिटरीमध्ये अधिक समृद्ध नेव्हिगेशनसह प्रकरणांवर आधारित सर्वसमावेशक शिक्षण रचना सादर केली आहे.**

#### जोडले
- **📚 प्रकरणांवर आधारित शिक्षण प्रणाली**: संपूर्ण अभ्यासक्रमाची पुनर्रचना करून 8 प्रगतिशील शिक्षण प्रकरणे तयार केली
  - प्रकरण 1: पाया आणि द्रुत प्रारंभ (⭐ - 30-45 मिनिटे)
  - प्रकरण 2: AI-प्रथम विकास (⭐⭐ - 1-2 तास)
  - प्रकरण 3: कॉन्फिगरेशन आणि प्रमाणीकरण (⭐⭐ - 45-60 मिनिटे)
  - प्रकरण 4: कोड म्हणून पायाभूत सुविधा आणि डिप्लॉयमेंट (⭐⭐⭐ - 1-1.5 तास)
  - प्रकरण 5: बहु-एजंट AI उपाय (⭐⭐⭐⭐ - 2-3 तास)
  - प्रकरण 6: डिप्लॉयमेंटपूर्व पडताळणी आणि नियोजन (⭐⭐ - 1 तास)
  - प्रकरण 7: समस्यानिवारण आणि डीबगिंग (⭐⭐ - 1-1.5 तास)
  - प्रकरण 8: उत्पादन आणि एंटरप्राइझ पॅटर्न्स (⭐⭐⭐⭐ - 2-3 तास)
- **📚 सर्वसमावेशक नेव्हिगेशन प्रणाली**: सर्व दस्तऐवजीकरणात सुसंगत नेव्हिगेशन शीर्षलेख आणि तळटीपा
- **🎯 प्रगतीचा मागोवा**: अभ्यासक्रम पूर्णत्व तपासणीसूची आणि शिकण्याची पडताळणी प्रणाली
- **🗺️ शिकण्याच्या मार्गाचे मार्गदर्शन**: अनुभवाच्या विविध पातळ्यांसाठी आणि उद्दिष्टांसाठी स्पष्ट प्रारंभबिंदू
- **🔗 परस्पर संदर्भ नेव्हिगेशन**: संबंधित प्रकरणे आणि पूर्वअटींचे स्पष्ट दुवे

#### अधिक समृद्ध केले
- **README रचना**: प्रकरणांवर आधारित संघटनेसह संरचित शिक्षण मंचामध्ये रूपांतरित केले
- **दस्तऐवजीकरण नेव्हिगेशन**: प्रत्येक पृष्ठात आता प्रकरणाचा संदर्भ आणि प्रगतीचे मार्गदर्शन समाविष्ट आहे
- **टेम्पलेट संघटन**: उदाहरणे आणि टेम्पलेट्स योग्य शिक्षण प्रकरणांशी जोडली
- **संसाधनांचे एकत्रीकरण**: चीट शीट्स, वारंवार विचारले जाणारे प्रश्न आणि अभ्यास मार्गदर्शक संबंधित प्रकरणांशी जोडले
- **कार्यशाळेचे एकत्रीकरण**: प्रत्यक्ष सरावाच्या प्रयोगशाळा अनेक प्रकरणांच्या शिक्षण उद्दिष्टांशी जोडल्या

#### बदल
- **शिकण्याची प्रगती**: रेषीय दस्तऐवजीकरणापासून लवचिक, प्रकरणांवर आधारित शिक्षणाकडे वाटचाल
- **कॉन्फिगरेशनचे स्थान**: अधिक चांगल्या शिक्षण प्रवाहासाठी कॉन्फिगरेशन मार्गदर्शकाचे प्रकरण 3 म्हणून पुनर्स्थानन
- **AI सामग्रीचे एकत्रीकरण**: संपूर्ण शिक्षण प्रवासात AI-विशिष्ट सामग्रीचे अधिक चांगले एकत्रीकरण
- **उत्पादन सामग्री**: एंटरप्राइझ शिकणाऱ्यांसाठी प्रगत नमुने प्रकरण 8 मध्ये एकत्रित केले

#### सुधारणा
- **वापरकर्ता अनुभव**: स्पष्ट नेव्हिगेशन ब्रेडक्रम्ब्स आणि प्रकरण-प्रगती निर्देशक
- **सुलभता**: अभ्यासक्रमातून सहज मार्गक्रमण करण्यासाठी सुसंगत नेव्हिगेशन नमुने
- **व्यावसायिक सादरीकरण**: शैक्षणिक आणि कॉर्पोरेट प्रशिक्षणासाठी योग्य विद्यापीठ-शैलीची अभ्यासक्रम रचना
- **शिकण्याची कार्यक्षमता**: सुधारित मांडणीमुळे संबंधित सामग्री शोधण्यासाठी लागणारा वेळ कमी

#### तांत्रिक अंमलबजावणी
- **नेव्हिगेशन शीर्षलेख**: 40+ दस्तऐवजीकरण फाइल्समध्ये प्रकरण नेव्हिगेशनचे प्रमाणीकरण
- **तळटीप नेव्हिगेशन**: सुसंगत प्रगती मार्गदर्शन आणि प्रकरण पूर्णत्व निर्देशक
- **आंतर-दुवे**: संबंधित संकल्पना जोडणारी सर्वसमावेशक अंतर्गत लिंक प्रणाली
- **प्रकरण नकाशीकरण**: शिकण्याच्या उद्दिष्टांशी स्पष्टपणे जोडलेले टेम्पलेट्स आणि उदाहरणे

#### अभ्यास मार्गदर्शकातील सुधारणा
- **📚 सर्वसमावेशक शिक्षण उद्दिष्टे**: 8-प्रकरणांच्या प्रणालीशी सुसंगत होण्यासाठी अभ्यास मार्गदर्शकाची पुनर्रचना
- **🎯 प्रकरण-आधारित मूल्यांकन**: प्रत्येक प्रकरणात विशिष्ट शिक्षण उद्दिष्टे आणि व्यावहारिक सराव समाविष्ट
- **📋 प्रगतीचा मागोवा**: मोजता येण्याजोग्या परिणामांसह आणि पूर्णत्व तपासणीसूचीसह साप्ताहिक शिक्षण वेळापत्रक
- **❓ मूल्यांकन प्रश्न**: व्यावसायिक परिणामांसह प्रत्येक प्रकरणासाठी ज्ञान पडताळणीचे प्रश्न
- **🛠️ व्यावहारिक सराव**: प्रत्यक्ष तैनाती परिस्थिती आणि समस्यानिवारणासह कृतीशील उपक्रम
- **📊 कौशल्य प्रगती**: करिअर विकासावर लक्ष केंद्रित करून मूलभूत संकल्पनांपासून एंटरप्राइझ नमुन्यांपर्यंत स्पष्ट प्रगती
- **🎓 प्रमाणन आराखडा**: व्यावसायिक विकासाचे परिणाम आणि समुदाय मान्यता प्रणाली
- **⏱️ कालमर्यादा व्यवस्थापन**: टप्प्यांची पडताळणी असलेली संरचित 10-आठवड्यांची शिक्षण योजना

### [v3.1.0] - 2025-09-17

#### सुधारित मल्टी-एजंट AI उपाय
**या आवृत्तीत अधिक चांगली एजंट नावे आणि सुधारित दस्तऐवजीकरणासह मल्टी-एजंट रिटेल उपाय सुधारला आहे.**

#### बदल
- **मल्टी-एजंट संज्ञावली**: अधिक स्पष्ट समजण्यासाठी रिटेल मल्टी-एजंट उपायामध्ये सर्वत्र "Cora agent" ऐवजी "Customer agent" वापरले
- **एजंट आर्किटेक्चर**: सुसंगत "Customer agent" नामकरण वापरण्यासाठी सर्व दस्तऐवजीकरण, ARM टेम्पलेट्स आणि कोड उदाहरणे अद्ययावत केली
- **कॉन्फिगरेशन उदाहरणे**: अद्ययावत नामकरण पद्धतींसह एजंट कॉन्फिगरेशन नमुने आधुनिक केले
- **दस्तऐवजीकरणातील सुसंगतता**: सर्व संदर्भांमध्ये व्यावसायिक आणि वर्णनात्मक एजंट नावे वापरली जातात याची खात्री केली

#### सुधारित
- **ARM टेम्पलेट पॅकेज**: Customer agent संदर्भांसह retail-multiagent-arm-template अद्ययावत केले
- **आर्किटेक्चर आकृत्या**: अद्ययावत एजंट नामकरणासह Mermaid आकृत्या ताज्या केल्या
- **कोड उदाहरणे**: Python वर्ग आणि अंमलबजावणी उदाहरणे आता CustomerAgent नामकरण वापरतात
- **पर्यावरणीय चल**: CUSTOMER_AGENT_NAME पद्धती वापरण्यासाठी सर्व तैनाती स्क्रिप्ट अद्ययावत केल्या

#### सुधारणा
- **विकसक अनुभव**: दस्तऐवजीकरणातील एजंटच्या भूमिका आणि जबाबदाऱ्या अधिक स्पष्ट
- **उत्पादन सज्जता**: एंटरप्राइझ नामकरण पद्धतींशी अधिक चांगली सुसंगती
- **शिक्षण साहित्य**: शैक्षणिक उद्देशांसाठी अधिक सहज समजणारी एजंट नावे
- **टेम्पलेट वापरण्यायोग्यता**: एजंटची कार्ये आणि तैनाती नमुने समजणे अधिक सोपे

#### तांत्रिक तपशील
- CustomerAgent संदर्भांसह Mermaid आर्किटेक्चर आकृत्या अद्ययावत केल्या
- Python उदाहरणांमध्ये CoraAgent वर्गांची नावे CustomerAgent ने बदलली
- "customer" एजंट प्रकार वापरण्यासाठी ARM टेम्पलेट JSON कॉन्फिगरेशनमध्ये बदल केले
- पर्यावरणीय चल CORA_AGENT_* वरून CUSTOMER_AGENT_* पद्धतींमध्ये अद्ययावत केले
- सर्व तैनाती आदेश आणि कंटेनर कॉन्फिगरेशन ताजे केले

### [v3.0.0] - 2025-09-12

#### प्रमुख बदल - AI विकसकांवर लक्ष आणि Microsoft Foundry एकत्रीकरण
**या आवृत्तीत Microsoft Foundry एकत्रीकरणासह या संग्रहाचे सर्वसमावेशक AI-केंद्रित शिक्षण स्रोतामध्ये रूपांतर केले आहे.**

#### समाविष्ट
- **🤖 AI-प्रथम शिक्षण मार्ग**: AI विकसक आणि अभियंत्यांना प्राधान्य देण्यासाठी संपूर्ण पुनर्रचना
- **Microsoft Foundry एकत्रीकरण मार्गदर्शक**: AZD ला Microsoft Foundry सेवांशी जोडण्यासाठी सर्वसमावेशक दस्तऐवजीकरण
- **AI मॉडेल तैनाती नमुने**: मॉडेल निवड, कॉन्फिगरेशन आणि उत्पादन तैनाती धोरणांचा तपशीलवार मार्गदर्शक
- **AI कार्यशाळा प्रयोगशाळा**: AI अनुप्रयोगांचे AZD-तैनात करण्यायोग्य उपायांमध्ये रूपांतर करण्यासाठी 2-3 तासांची कृतीशील कार्यशाळा
- **उत्पादनासाठी AI सर्वोत्तम पद्धती**: AI वर्कलोडचे प्रमाण वाढवणे, निरीक्षण करणे आणि सुरक्षित करणे यासाठी एंटरप्राइझ-सज्ज नमुने
- **AI-विशिष्ट समस्यानिवारण मार्गदर्शक**: Microsoft Foundry Models, Cognitive Services आणि AI तैनाती समस्यांसाठी सर्वसमावेशक समस्यानिवारण
- **AI टेम्पलेट गॅलरी**: गुंतागुंतीच्या श्रेणींसह Microsoft Foundry टेम्पलेट्सचा वैशिष्ट्यपूर्ण संग्रह
- **कार्यशाळा साहित्य**: कृतीशील प्रयोगशाळा आणि संदर्भ साहित्यांसह संपूर्ण कार्यशाळा रचना

#### सुधारित
- **README रचना**: Microsoft Foundry Discord मधील समुदायाच्या आवडीच्या 45% आकडेवारीवर आधारित AI-विकसक-केंद्रित रचना
- **शिक्षण मार्ग**: विद्यार्थी आणि DevOps अभियंत्यांसाठीच्या पारंपरिक मार्गांसोबत AI विकसकांसाठी समर्पित प्रवास
- **टेम्पलेट शिफारसी**: azure-search-openai-demo, contoso-chat आणि openai-chat-app-quickstart यांसह वैशिष्ट्यपूर्ण AI टेम्पलेट्स
- **समुदाय एकत्रीकरण**: AI-विशिष्ट चॅनेल आणि चर्चांसह सुधारित Discord समुदाय समर्थन

#### सुरक्षा आणि उत्पादनावर लक्ष
- **व्यवस्थापित ओळख नमुने**: AI-विशिष्ट प्रमाणीकरण आणि सुरक्षा कॉन्फिगरेशन
- **खर्च अनुकूलन**: AI वर्कलोडसाठी टोकन वापराचा मागोवा आणि बजेट नियंत्रण
- **बहु-प्रदेशीय तैनाती**: जागतिक AI अनुप्रयोग तैनातीसाठी धोरणे
- **कार्यक्षमता निरीक्षण**: AI-विशिष्ट मेट्रिक्स आणि Application Insights एकत्रीकरण

#### दस्तऐवजीकरण गुणवत्ता
- **रेषीय अभ्यासक्रम रचना**: नवशिक्यांपासून प्रगत AI तैनाती नमुन्यांपर्यंत तार्किक प्रगती
- **पडताळलेले URLs**: सर्व बाह्य संग्रह दुवे तपासले आणि सुलभ असल्याची खात्री केली
- **संपूर्ण संदर्भ**: सर्व अंतर्गत दस्तऐवजीकरण दुवे पडताळले आणि कार्यरत असल्याची खात्री केली
- **उत्पादनासाठी सज्ज**: वास्तविक उदाहरणांसह एंटरप्राइझ तैनाती नमुने

### [v2.0.0] - 2025-09-09

#### प्रमुख बदल - संग्रहाची पुनर्रचना आणि व्यावसायिक सुधारणा
**ही आवृत्ती संग्रहाची रचना आणि सामग्री सादरीकरणात लक्षणीय फेरबदल दर्शवते.**

#### समाविष्ट
- **संरचित शिक्षण आराखडा**: सर्व दस्तऐवजीकरण पृष्ठांमध्ये आता परिचय, शिक्षण उद्दिष्टे आणि शिक्षण परिणाम विभाग समाविष्ट
- **नेव्हिगेशन प्रणाली**: मार्गदर्शित शिक्षण प्रगतीसाठी सर्व दस्तऐवजीकरणात मागील/पुढील धड्यांचे दुवे जोडले
- **अभ्यास मार्गदर्शक**: शिक्षण उद्दिष्टे, सराव आणि मूल्यांकन साहित्य असलेली सर्वसमावेशक study-guide.md
- **व्यावसायिक सादरीकरण**: सुलभता आणि व्यावसायिक रूप सुधारण्यासाठी सर्व इमोजी चिन्हे काढली
- **सुधारित सामग्री रचना**: शिक्षण साहित्याची मांडणी आणि प्रवाह सुधारला

#### बदल
- **दस्तऐवजीकरण स्वरूप**: शिक्षण-केंद्रित सुसंगत रचनेसह सर्व दस्तऐवजीकरणाचे प्रमाणीकरण
- **नेव्हिगेशन प्रवाह**: सर्व शिक्षण साहित्यात तार्किक प्रगती लागू केली
- **सामग्री सादरीकरण**: स्पष्ट, व्यावसायिक स्वरूपाला प्राधान्य देऊन सजावटीचे घटक काढले
- **दुवा रचना**: नवीन नेव्हिगेशन प्रणालीला समर्थन देण्यासाठी सर्व अंतर्गत दुवे अद्ययावत केले

#### सुधारणा
- **सुलभता**: स्क्रीन रीडरशी अधिक चांगली सुसंगतता मिळवण्यासाठी इमोजींवरील अवलंबित्व काढले
- **व्यावसायिक रूप**: एंटरप्राइझ शिक्षणासाठी योग्य स्वच्छ, शैक्षणिक-शैलीचे सादरीकरण
- **शिकण्याचा अनुभव**: प्रत्येक धड्यासाठी स्पष्ट उद्दिष्टे आणि परिणामांसह संरचित दृष्टिकोन
- **सामग्री संघटन**: संबंधित विषयांमधील अधिक चांगला तार्किक प्रवाह आणि संबंध

### [v1.0.0] - 2025-09-09

#### प्रारंभिक प्रकाशन - सर्वसमावेशक AZD शिक्षण संग्रह

#### समाविष्ट
- **मुख्य दस्तऐवजीकरण रचना**
  - सुरुवात करण्यासाठीच्या मार्गदर्शकांची संपूर्ण मालिका
  - सर्वसमावेशक तैनाती आणि तरतूद दस्तऐवजीकरण
  - तपशीलवार समस्यानिवारण संसाधने आणि डीबगिंग मार्गदर्शक
  - तैनातीपूर्व पडताळणी साधने आणि प्रक्रिया

- **सुरुवात करण्याचे मॉड्यूल**
  - AZD मूलतत्त्वे: मुख्य संकल्पना आणि संज्ञावली
  - स्थापना मार्गदर्शक: प्लॅटफॉर्मनुसार सेटअप सूचना
  - कॉन्फिगरेशन मार्गदर्शक: पर्यावरण सेटअप आणि प्रमाणीकरण
  - पहिला प्रकल्प मार्गदर्शक: टप्प्याटप्प्याने कृतीशील शिक्षण

- **तैनाती आणि तरतूद मॉड्यूल**
  - तैनाती मार्गदर्शक: संपूर्ण कार्यप्रवाहाचे दस्तऐवजीकरण
  - तरतूद मार्गदर्शक: Bicep सह कोड म्हणून पायाभूत सुविधा
  - उत्पादन तैनातींसाठी सर्वोत्तम पद्धती
  - बहु-सेवा आर्किटेक्चर नमुने

- **तैनातीपूर्व पडताळणी मॉड्यूल**
  - क्षमता नियोजन: Azure संसाधन उपलब्धतेची पडताळणी
  - SKU निवड: सेवा स्तरांसाठी सर्वसमावेशक मार्गदर्शन
  - पूर्वतयारी तपासण्या: स्वयंचलित पडताळणी स्क्रिप्ट (PowerShell आणि Bash)
  - खर्च अंदाज आणि बजेट नियोजन साधने

- **समस्यानिवारण मॉड्यूल**
  - सामान्य समस्या: वारंवार आढळणाऱ्या समस्या आणि उपाय
  - डीबगिंग मार्गदर्शक: पद्धतशीर समस्यानिवारण कार्यपद्धती
  - प्रगत निदान तंत्रे आणि साधने
  - कार्यक्षमता निरीक्षण आणि अनुकूलन

- **संसाधने आणि संदर्भ**
  - आदेश संदर्भपत्र: आवश्यक आदेशांसाठी झटपट संदर्भ
  - शब्दकोश: संज्ञा आणि संक्षिप्त रूपांच्या सर्वसमावेशक व्याख्या
  - FAQ: सामान्य प्रश्नांची तपशीलवार उत्तरे
  - बाह्य संसाधन दुवे आणि समुदाय संपर्क

- **उदाहरणे आणि टेम्पलेट्स**
  - साधे वेब अनुप्रयोग उदाहरण
  - स्थिर वेबसाइट तैनाती टेम्पलेट
  - कंटेनर अनुप्रयोग कॉन्फिगरेशन
  - डेटाबेस एकत्रीकरण नमुने
  - मायक्रोसर्व्हिसेस आर्किटेक्चर उदाहरणे
  - सर्व्हरलेस फंक्शन अंमलबजावणी

#### वैशिष्ट्ये
- **बहु-प्लॅटफॉर्म समर्थन**: Windows, macOS आणि Linux साठी स्थापना आणि कॉन्फिगरेशन मार्गदर्शक
- **विविध कौशल्य स्तर**: विद्यार्थी ते व्यावसायिक विकसकांपर्यंत सर्वांसाठी तयार केलेली सामग्री
- **व्यावहारिक दृष्टिकोन**: कृतीशील उदाहरणे आणि वास्तविक परिस्थिती
- **सर्वसमावेशक व्याप्ती**: मूलभूत संकल्पनांपासून प्रगत एंटरप्राइझ नमुन्यांपर्यंत
- **सुरक्षा-प्रथम दृष्टिकोन**: संपूर्ण सामग्रीत समाविष्ट केलेल्या सुरक्षा सर्वोत्तम पद्धती
- **खर्च अनुकूलन**: किफायतशीर तैनाती आणि संसाधन व्यवस्थापनासाठी मार्गदर्शन

#### दस्तऐवजीकरण गुणवत्ता
- **तपशीलवार कोड उदाहरणे**: व्यावहारिक, तपासलेले कोड नमुने
- **टप्प्याटप्प्याने सूचना**: स्पष्ट, कृतीयोग्य मार्गदर्शन
- **सर्वसमावेशक त्रुटी हाताळणी**: सामान्य समस्यांसाठी समस्यानिवारण
- **सर्वोत्तम पद्धतींचे एकत्रीकरण**: उद्योग मानके आणि शिफारसी
- **आवृत्ती सुसंगतता**: नवीनतम Azure सेवा आणि azd वैशिष्ट्यांनुसार अद्ययावत

## नियोजित भविष्यातील सुधारणा

### आवृत्ती 3.1.0 (नियोजित)
#### AI प्लॅटफॉर्म विस्तार
- **बहु-मॉडेल समर्थन**: Hugging Face, Azure Machine Learning आणि सानुकूल मॉडेल्ससाठी एकत्रीकरण नमुने
- **AI एजंट फ्रेमवर्क्स**: LangChain, Semantic Kernel आणि AutoGen तैनातींसाठी टेम्पलेट्स
- **प्रगत RAG नमुने**: Azure AI Search च्या पलीकडील वेक्टर डेटाबेस पर्याय (Pinecone, Weaviate, इ.)
- **AI निरीक्षणक्षमता**: मॉडेल कार्यक्षमता, टोकन वापर आणि प्रतिसाद गुणवत्ता यांसाठी सुधारित निरीक्षण

#### विकसक अनुभव
- **VS Code विस्तार**: एकात्मिक AZD + Microsoft Foundry विकास अनुभव
- **GitHub Copilot एकत्रीकरण**: AI-सहाय्यित AZD टेम्पलेट निर्मिती
- **परस्परसंवादी मार्गदर्शिका**: AI परिस्थितींसाठी स्वयंचलित पडताळणीसह कृतीशील कोडिंग सराव
- **व्हिडिओ सामग्री**: AI तैनातींवर लक्ष केंद्रित करणाऱ्या दृश्याधारित शिकणाऱ्यांसाठी पूरक व्हिडिओ मार्गदर्शिका

### आवृत्ती 4.0.0 (नियोजित)
#### एंटरप्राइझ AI नमुने
- **शासन आराखडा**: AI मॉडेल शासन, अनुपालन आणि लेखापरीक्षण नोंदी
- **बहु-भाडेकरू AI**: पृथक् AI सेवांसह अनेक ग्राहकांना सेवा देण्यासाठीचे नमुने
- **एज AI तैनाती**: Azure IoT Edge आणि कंटेनर इन्स्टन्सेससह एकत्रीकरण
- **हायब्रिड क्लाउड AI**: AI वर्कलोडसाठी बहु-क्लाउड आणि हायब्रिड तैनाती नमुने

#### प्रगत वैशिष्ट्ये
- **AI पाइपलाइन स्वयंचलन**: Azure Machine Learning पाइपलाइनसह MLOps एकत्रीकरण
- **प्रगत सुरक्षा**: झिरो-ट्रस्ट नमुने, खाजगी एंडपॉइंट्स आणि प्रगत धोका संरक्षण
- **कार्यक्षमता अनुकूलन**: उच्च-थ्रूपुट AI अनुप्रयोगांसाठी प्रगत ट्यूनिंग आणि स्केलिंग धोरणे
- **जागतिक वितरण**: AI अनुप्रयोगांसाठी सामग्री वितरण आणि एज कॅशिंग नमुने

### आवृत्ती 3.0.0 (नियोजित) - वर्तमान प्रकाशनाने मागे टाकले
#### प्रस्तावित भर - आता v3.0.0 मध्ये अंमलात आणली
- ✅ **AI-केंद्रित सामग्री**: सर्वसमावेशक Microsoft Foundry एकत्रीकरण (पूर्ण)
- ✅ **परस्परसंवादी मार्गदर्शिका**: कृतीशील AI कार्यशाळा प्रयोगशाळा (पूर्ण)
- ✅ **प्रगत सुरक्षा मॉड्यूल**: AI-विशिष्ट सुरक्षा नमुने (पूर्ण)
- ✅ **कार्यक्षमता अनुकूलन**: AI वर्कलोड ट्यूनिंग धोरणे (पूर्ण)

### आवृत्ती 2.1.0 (नियोजित) - v3.0.0 मध्ये अंशतः अंमलात आणली
#### किरकोळ सुधारणा - काही वर्तमान प्रकाशनात पूर्ण
- ✅ **अतिरिक्त उदाहरणे**: AI-केंद्रित तैनाती परिस्थिती (पूर्ण)
- ✅ **विस्तारित FAQ**: AI-विशिष्ट प्रश्न आणि समस्यानिवारण (पूर्ण)
- **साधन एकत्रीकरण**: सुधारित IDE आणि संपादक एकत्रीकरण मार्गदर्शिका
- ✅ **निरीक्षण विस्तार**: AI-विशिष्ट निरीक्षण आणि सूचना नमुने (पूर्ण)

#### भविष्यातील प्रकाशनासाठी अद्याप नियोजित
- **मोबाइल-अनुकूल दस्तऐवजीकरण**: मोबाइल शिक्षणासाठी प्रतिसादक्षम रचना
- **ऑफलाइन प्रवेश**: डाउनलोड करता येण्याजोगी दस्तऐवजीकरण पॅकेजेस
- **सुधारित IDE एकत्रीकरण**: AZD + AI कार्यप्रवाहांसाठी VS Code विस्तार
- **समुदाय डॅशबोर्ड**: समुदायाची रिअल-टाइम आकडेवारी आणि योगदानाचा मागोवा

## बदलनोंदीमध्ये योगदान

### बदल नोंदवणे
या संग्रहात योगदान देताना, बदलनोंदीतील नोंदींमध्ये पुढील गोष्टी समाविष्ट असल्याची खात्री करा:

1. **आवृत्ती क्रमांक**: सिमॅंटिक व्हर्जनिंगनुसार (major.minor.patch)
2. **तारीख**: YYYY-MM-DD स्वरूपातील प्रकाशन किंवा अद्ययावत तारीख
3. **श्रेणी**: समाविष्ट, बदलले, कालबाह्य, काढले, दुरुस्त, सुरक्षा
4. **स्पष्ट वर्णन**: काय बदलले याचे संक्षिप्त वर्णन
5. **परिणाम मूल्यांकन**: बदलांचा विद्यमान वापरकर्त्यांवर होणारा परिणाम

### बदलांच्या श्रेणी

#### समाविष्ट
- नवीन वैशिष्ट्ये, दस्तऐवजीकरण विभाग किंवा क्षमता
- नवीन उदाहरणे, टेम्पलेट्स किंवा शिक्षण संसाधने
- अतिरिक्त साधने, स्क्रिप्ट किंवा उपयुक्तता

#### बदलले
- विद्यमान कार्यक्षमतेत किंवा दस्तऐवजीकरणात केलेले बदल
- स्पष्टता किंवा अचूकता सुधारण्यासाठी केलेली अद्यतने
- सामग्री किंवा संघटनेची पुनर्रचना

#### कालबाह्य
- टप्प्याटप्प्याने बंद केल्या जात असलेल्या वैशिष्ट्यां किंवा दृष्टिकोन
- काढून टाकण्यासाठी नियोजित दस्तऐवजीकरण विभाग
- ज्यांना अधिक चांगले पर्याय उपलब्ध आहेत अशा पद्धती

#### काढले
- यापुढे उपयुक्त नसलेली वैशिष्ट्ये, दस्तऐवजीकरण किंवा उदाहरणे
- कालबाह्य माहिती किंवा न वापरण्याची शिफारस केलेले दृष्टिकोन
- अनावश्यक किंवा एकत्रित केलेली सामग्री

#### दुरुस्त
- दस्तऐवजीकरण किंवा कोडमधील त्रुटींच्या दुरुस्त्या
- नोंदवलेल्या समस्या किंवा अडचणींचे निराकरण
- अचूकता किंवा कार्यक्षमतेतील सुधारणा

#### सुरक्षा
- सुरक्षेशी संबंधित सुधारणा किंवा दुरुस्त्या
- सुरक्षा सर्वोत्तम पद्धतींची अद्यतने
- सुरक्षा असुरक्षिततांचे निराकरण

### सिमॅंटिक व्हर्जनिंग मार्गदर्शक तत्त्वे

#### प्रमुख आवृत्ती (X.0.0)
- वापरकर्त्याने कृती करणे आवश्यक असलेले महत्त्वाचे बदल
- आशयाची किंवा संघटनेची लक्षणीय पुनर्रचना
- मूलभूत दृष्टिकोन किंवा कार्यपद्धतीत बदल करणारे बदल

#### किरकोळ आवृत्ती (X.Y.0)
- नवीन वैशिष्ट्ये किंवा आशयाची भर
- मागील आवृत्त्यांशी सुसंगतता राखणाऱ्या सुधारणा
- अतिरिक्त उदाहरणे, साधने किंवा संसाधने

#### पॅच आवृत्ती (X.Y.Z)
- दोषनिवारण आणि दुरुस्त्या
- विद्यमान आशयातील किरकोळ सुधारणा
- स्पष्टीकरणे आणि लहान सुधारणा

## समुदाय अभिप्राय आणि सूचना

हे शिकण्याचे संसाधन सुधारण्यासाठी आम्ही समुदायाच्या अभिप्रायाला सक्रियपणे प्रोत्साहन देतो:

### अभिप्राय कसा द्यावा
- **GitHub Issues**: समस्या कळवा किंवा सुधारणा सुचवा (AI-संबंधित समस्यांचे स्वागत आहे)
- **Discord Discussions**: कल्पना मांडा आणि Microsoft Foundry समुदायाशी संवाद साधा
- **Pull Requests**: आशयात थेट सुधारणा करण्यासाठी योगदान द्या, विशेषतः AI टेम्पलेट्स आणि मार्गदर्शकांमध्ये
- **Microsoft Foundry Discord**: AZD + AI चर्चांसाठी #Azure चॅनेलमध्ये सहभागी व्हा
- **Community Forums**: Azure विकसकांच्या व्यापक चर्चांमध्ये सहभागी व्हा

### अभिप्रायाच्या श्रेणी
- **AI Content Accuracy**: AI सेवा एकत्रीकरण आणि उपयोजनाच्या माहितीतील दुरुस्त्या
- **Learning Experience**: AI विकसकांच्या शिकण्याचा प्रवाह अधिक चांगला करण्यासाठीच्या सूचना
- **Missing AI Content**: अतिरिक्त AI टेम्पलेट्स, पॅटर्न किंवा उदाहरणांसाठीच्या विनंत्या
- **Accessibility**: विविध प्रकारच्या शिकण्याच्या गरजांसाठी सुधारणा
- **AI Tool Integration**: AI विकास कार्यप्रवाहाचे अधिक चांगले एकत्रीकरण करण्यासाठीच्या सूचना
- **Production AI Patterns**: एंटरप्राइझ AI उपयोजन पॅटर्नसाठीच्या विनंत्या

### प्रतिसादाची बांधिलकी
- **Issue Response**: नोंदवलेल्या समस्यांना 48 तासांच्या आत प्रतिसाद
- **Feature Requests**: एका आठवड्याच्या आत मूल्यमापन
- **Community Contributions**: एका आठवड्याच्या आत पुनरावलोकन
- **Security Issues**: त्वरित प्रतिसादासह सर्वोच्च प्राधान्य

## देखभाल वेळापत्रक

### नियमित अद्यतने
- **Monthly Reviews**: आशयाची अचूकता आणि दुव्यांची पडताळणी
- **Quarterly Updates**: आशयाची मोठ्या प्रमाणावर भर आणि सुधारणा
- **Semi-Annual Reviews**: सर्वंकष पुनर्रचना आणि सुधारणा
- **Annual Releases**: लक्षणीय सुधारणांसह मोठ्या आवृत्तीची अद्यतने

### देखरेख आणि गुणवत्ता हमी
- **Automated Testing**: कोडची उदाहरणे आणि दुव्यांची नियमित पडताळणी
- **Community Feedback Integration**: वापरकर्त्यांच्या सूचनांचा नियमित समावेश
- **Technology Updates**: नवीनतम Azure सेवा आणि azd प्रकाशनांशी सुसंगती
- **Accessibility Audits**: सर्वसमावेशक डिझाइन तत्त्वांसाठी नियमित पुनरावलोकन

## आवृत्ती समर्थन धोरण

### सध्याच्या आवृत्तीसाठी समर्थन
- **Latest Major Version**: नियमित अद्यतनांसह संपूर्ण समर्थन
- **Previous Major Version**: 12 महिन्यांसाठी सुरक्षा अद्यतने आणि गंभीर दुरुस्त्या
- **Legacy Versions**: केवळ समुदाय समर्थन; अधिकृत अद्यतने नाहीत

### स्थलांतर मार्गदर्शन
मोठ्या आवृत्त्या प्रकाशित झाल्यावर, आम्ही पुढील गोष्टी उपलब्ध करून देतो:
- **Migration Guides**: संक्रमणासाठी टप्प्याटप्प्याने सूचना
- **Compatibility Notes**: महत्त्वाच्या बदलांविषयी तपशील
- **Tool Support**: स्थलांतरास मदत करण्यासाठी स्क्रिप्ट किंवा उपयुक्तता
- **Community Support**: स्थलांतरासंबंधी प्रश्नांसाठी समर्पित मंच

---

**नेव्हिगेशन**
- **मागील धडा**: [अभ्यास मार्गदर्शक](resources/study-guide.md)
- **पुढील धडा**: [मुख्य README](README.md) वर परत जा

**अद्ययावत राहा**: नवीन प्रकाशने आणि शिकण्याच्या सामग्रीतील महत्त्वाच्या अद्यतनांच्या सूचनांसाठी या रिपॉझिटरीला वॉच करा.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->