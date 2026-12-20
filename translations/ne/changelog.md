# परिवर्तन अभिलेख - AZD For Beginners

## परिचय

यस परिवर्तन अभिलेखमा AZD For Beginners रिपोजिटरीका सबै उल्लेखनीय परिवर्तन, अद्यावधिक र सुधारहरू समेटिएका छन्। हामी सेमान्टिक भर्सनिङ सिद्धान्तहरू पालना गर्छौँ र संस्करणहरूबीच के परिवर्तन भयो भन्ने कुरा प्रयोगकर्ताले बुझ्न सकून् भनेर यो अभिलेख राख्छौँ।

## सिकाइका लक्ष्यहरू

यस परिवर्तन अभिलेखको समीक्षा गरेपछि तपाईंले:
- नयाँ सुविधाहरू र थपिएका सामग्रीबारे जानकारीमा रहनुहुनेछ
- अवस्थित दस्तावेजीकरणमा गरिएका सुधारहरू बुझ्नुहुनेछ
- शुद्धता सुनिश्चित गर्न बग समाधान र सच्याइहरू पछ्याउनुहुनेछ
- समयसँगै सिकाइ सामग्रीको विकास पछ्याउनुहुनेछ

## सिकाइका नतिजाहरू

परिवर्तन अभिलेखका प्रविष्टिहरूको समीक्षा गरेपछि तपाईं सक्षम हुनुहुनेछ:
- सिकाइका लागि उपलब्ध नयाँ सामग्री र स्रोतहरू पहिचान गर्न
- कुन खण्डहरू अद्यावधिक वा सुधार गरिएका छन् भन्ने बुझ्न
- सबैभन्दा हालका सामग्रीका आधारमा आफ्नो सिकाइ मार्ग योजना बनाउन
- भविष्यका सुधारका लागि प्रतिक्रिया र सुझाव दिन

## संस्करण इतिहास

### [Unreleased] - 2026-12-10

#### नमूना आधुनिकीकरण र प्रमाणीकरण
- azd संस्करण अभिलेखित **1.40.2**, हालका स्थानीय अनुप्रयोगका निर्भरताहरू, र हालको कोर संस्करण तथा Foundry बन्डलको न्यूनतम संस्करणबीचको भिन्नता।
- चार स्थानीय अनुप्रयोगलाई आधुनिक बनाइयो र तिनको दस्तावेजीकृत Azure-समर्थित व्यवहार प्रमाणित गरियो: Flask CRUD, gateway/उत्पादन अनुरोध र सम्बन्धित टेलिमेट्री, सही managed identity सहितको SQL पर्सिस्टेन्स, र कुराकानी इतिहाससहितको पासवर्डरहित च्याट।
- retail मोडेलको/संस्करण/SKU का पूर्वनिर्धारित मानहरू सच्याइयो र पूर्ण प्रतिक्रिया, ठ्याक्कै मिल्ने उत्तर, embedding आकार, redirect र निजी त्रुटि सुरक्षासहितको synthetic Entra-आधारित inference checker थपियो। दस्तावेजीकरण CI मा Azure प्रमाणपत्रबिनै retail का एघार regression परीक्षण चल्छन्।
- पूर्ण Bookworm dev-container features image बनाइयो र Docker feature, वैकल्पिक Node प्याकेज स्थापना तथा Azure CLI प्याकेजिङका समस्याहरू सच्याइयो।
- दश बाह्य रिपोजिटरीहरू निश्चित संस्करणमा राखियो र सबै २० कम्पोनेन्टका नतिजा दस्तावेजीकरण गरियो: चार image, दुई C# API compilation र पाँच Java module build/test जाँच पूरा भए; नौ एकाइहरू अवरुद्ध छन्।

#### दस्तावेजीकरण र सिकाइ मार्ग
- लिङ्क गरियो [नमूना प्रमाणीकरण अभिलेख](examples/VALIDATION.md) पाठ्यक्रम र अध्यायका प्रवेश बिन्दुहरूबाट, ऐतिहासिक अध्याय समीक्षालाई नयाँ रूपमा गरिएका नमूना जाँचहरूबाट अलग राख्दै।
- अद्यावधिक गरियो [अध्ययन मार्गदर्शिका](resources/study-guide.md) र शुरुआतीका द्रुत सुरुवातहरूमा अभिलेखमा राखिएका todo टेम्प्लेटको सट्टा कायम राखिएको Flask नमूना प्रयोग गर्न।
- चलाउन मिल्ने स्थानीय अनुप्रयोग, retail placeholder, बाह्य स्रोत build, मोडेल inference र उत्पादन-तयारीसम्बन्धी कामलाई अलग-अलग चिनाइएको छ।
- पाँचवटा छुट्टाछुट्टै बाह्य deployment योजना, synthetic-मात्र इनपुट, पासवर्डरहित प्रमाणीकरण र स्पष्ट सफाइ जिम्मेवारी दस्तावेजीकरण गरिएको छ।

#### सीमाहरू र गोपनीयता
- सेवा क्षमता र सेवा-पक्षको provisioning प्रतिबन्धका कारण पूर्ण बहु-क्षेत्रीय retail provisioning अझै अवरुद्ध छ। सफल inventory/embedding inference ले पूर्ण retail अनुप्रयोग प्रमाणित गर्दैन।
- पूर्वनिर्धारित dev-container post-create प्रक्रियामा सार्वजनिक PyPI TLS विफलता आयो; प्रमाणपत्र प्रमाणित गर्ने स्पष्ट mirror मार्ग सफल भयो। विशेषाधिकारयुक्त Docker-in-Docker runtime र अन्तरक्रियात्मक Codespaces startup परीक्षण गरिएन।
- बाह्य build जाँचहरूमा सफा सार्वजनिक स्रोत प्रयोग गरियो र वैकल्पिक सार्वजनिक प्याकेज ट्रान्सपोर्टलाई स्पष्ट रूपमा चिनाइयो; कुनै बाह्य cloud deployment, निजी डेटा, भण्डारण गरिएका API key वा पासवर्ड प्रयोग गरिएन।
- सार्वजनिक अभिलेखहरूमा निजी खाता/स्रोत पहिचानकर्ता, endpoint मान, वातावरण dump, token, मोडेल आउटपुट र vector समावेश छैनन्। अभिलेखित सन्दर्भ र पुराना परिवर्तन अभिलेखका प्रविष्टिहरू ऐतिहासिक हुन्, हालका deployment सिफारिस होइनन्।
- अलग्गै स्वीकृत retail सफाइ पूरा भएको छ र resource group अनुपस्थित रहेको स्पष्ट रूपमा प्रमाणित गरिएको छ। समर्पित च्याट Foundry group अझै कायम छ; मूल अस्थायी group र प्रयोग नगरिएको fallback group भने छैनन्। कुनै मेटाउने काम फेरि पेश गरिएको छैन र असम्बन्धित स्रोत मेटाउने वा soft-delete purge गर्ने काम गरिएको छैन।

### [v3.25.0] - 2026-11-09

#### Microsoft Foundry extension 1.0 अब सामान्य उपलब्धतामा छ

यो `microsoft.foundry` 1.0 बन्डल **सक्रिय र सामान्य उपलब्धतामा छ**, घोषणा गरिएअनुसार [नोभेम्बर 5, 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). अब पाठ्यक्रमले आउँदै गरेको release होइन, जारी भइसकेको GA workflow सिकाउँछ। AZD बाट सुरु गर्नुहोस् **1.37.0 वा पछिल्लो संस्करण** र `azd ext install microsoft.foundry`.

#### यस पाठ्यक्रम अद्यावधिकमा उपलब्ध
- अङ्ग्रेजी मार्गदर्शनले GA बन्डललाई पूर्वनिर्धारित स्थापना मार्गका रूपमा प्रयोग गर्छ र यसका स्वतन्त्र संस्करण भएका सात कोर extension बारे व्याख्या गर्छ।
- एउटा [hosted-agent अभ्यास](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) यसले upstream Python Agent Framework Responses API नमूना, हालको uv, Python 3.13+, नयाँ/र अवस्थित project छनोट, मोडेलको पुनःप्रयोग तथा समीक्षालाई समेट्छ। `azure.yaml`.
- स्थानीयदेखि cloud सम्मको workflow मा Agent Inspector परीक्षण, Azure-समर्थित मोडेल कलको लागत, टाढाबाट code build, deployed invocation, cloud tracing, deployment preview, log र diagnostics समेटिन्छन्।
- छुट्टै evaluation मार्गदर्शनले dataset सिर्जना र समीक्षा/rubric, नाम दिइएको evaluation कन्फिगर गर्ने, asset दर्ता गर्ने र नतिजा जाँच्ने कुराहरू समेट्छ। पुराना evaluation/optimization निर्देशनहरू हालको release आधाररेखा होइनन्, बरु migration इतिहास हुन्।
- Foundry CI/CD मार्गदर्शनमा runner extension स्थापना, प्रमाणीकरणसहित deployment, evaluation asset/मा पहुँच र स्पष्ट quality gate समावेश छन्।
- सफाइसम्बन्धी मार्गदर्शनले नयाँ सिर्जना गरिएका र पुनःप्रयोग गरिएका Foundry project छुट्याउँछ। कार्यशालाले नमूनाका आफ्नै परीक्षणलाई प्रतिस्थापन नगरी छुट्टै GA अभ्यासमा लिङ्क गर्छ।
- पाठ्यक्रमको नेभिगेसन, सिकाइ उद्देश्य, सेटअपका पूर्वसर्त, चीट शीट, FAQ र अध्ययन मार्गदर्शिका GA workflow अनुरूप छन्। उत्पन्न अनुवादहरू हातैले सम्पादन गरिएका छैनन्।

#### समीक्षाको दायरा
- GA घोषणा, लिङ्क गरिएका Microsoft Learn मार्गदर्शन र upstream नमुना कन्फिगरेसनमा आधारित। Azure provisioning, deployment, मोडेल invocation वा evaluation प्रत्यक्ष रूपमा गरिएको छैन।
- बन्डल GA हुनुको अर्थ प्रत्येक वैकल्पिक सुविधा, स्वतन्त्र extension वा SDK GA भएको भन्ने होइन, न त यसले उदाहरणहरू उत्पादनका लागि उपयुक्त छन् भनी प्रमाणित गर्छ।

### [v3.24.0]- 2026-11-04

#### सच्याइयो
- अङ्ग्रेजी पाठ्यक्रम नेभिगेसन, सारिएका पृष्ठका मार्ग, हराएका anchor र पुराना बाह्य सन्दर्भहरू सच्याइयो; यसमा अध्याय 2 को production AI guide लिङ्क पनि समावेश छ।
- प्रकाशित AZD 1.37.2, agents 1.0.0-beta.23 र evaluations 1.0.0-beta.2 अनुसार हालको मार्गदर्शन समीक्षा गरियो। छुट्टै `azd ai eval` workflow र optimization configuration migration दस्तावेजीकरण गरियो।
- असमर्थित CLI flag, प्रमाणीकरणको सीमा, plaintext वातावरण/secret सम्बन्धी मार्गदर्शन, infrastructure अद्यावधिक, मोडेल कन्फिगरेसन र विनाशकारी पुनःप्राप्ति उदाहरणहरू सच्याइयो।
- वास्तविक hook, कन्फिगरेसन इनपुट, evaluation परीक्षण, red-teaming प्रवेश बिन्दु र observability सहित कार्यशालालाई हालको AI Agents नमूनाअनुसार अद्यावधिक गरियो।
- उदाहरणको कार्यान्वयनसम्बन्धी दाबी सच्याइयो र सम्बन्धित अनुप्रयोग/infrastructure/कन्फिगरेसनका समस्याहरू समाधान गरियो। Retail आर्किटेक्चर सामग्रीलाई पूर्ण रूपमा काम गर्ने अनुप्रयोगबाट स्पष्ट रूपमा अलग चिनाइएको छ।
- CodeQL language matrix पुनःस्थापित गरियो, dev container का लागि समर्थित Node.js 24 चयन गरियो र सेटअप validator लाई असफल version command देखाउने बनाइयो।

#### थपियो
- अङ्ग्रेजी-मात्रको अफलाइन लिङ्क/anchor checker, regression परीक्षण र strict mode मा कार्यशाला पनि build गर्ने दस्तावेजीकरण workflow। उत्पन्न अनुवाद र अनुवाद गरिएका image समावेश छैनन्।

#### प्रमाणीकरणको दायरा
- स्रोत, syntax, कन्फिगरेसन, स्थानीय व्यवहार र network-link जाँचले प्रत्यक्ष Azure deployability, quota, RBAC, क्षेत्रीय मोडेल उपलब्धता, billing, सुरक्षा अनुपालन वा उत्पादन-तयारी स्थापित गर्दैन।
- तलका पुराना प्रविष्टिहरू ऐतिहासिक अभिलेख हुन्, हालका command वा release निर्देशन होइनन्।

### [v3.23.0] - 2026-07-13

#### AZD 1.27.1 अद्यावधिक: संस्करणको हालसालैपन
**यो संस्करणले पाठ्यक्रमलाई यसअनुसार पुनःप्रमाणित गर्छ `azd` `1.27.1` (जुलाई 2026 को पछिल्लो स्थिर release) र हालको preview AI agent extension `azure.ai.agents` `1.0.0-beta.5`; यसरी 1.26.0, 1.27.0 र 1.27.1 release पछि सबै “validated against” ब्यानर अद्यावधिक हुन्छन्.**

#### परिवर्तनहरू
- **✅ प्रमाणीकरण आधाररेखा अद्यावधिक गरियो** बाट `azd 1.25.6` (जुन 2026) सम्म `azd 1.27.1` (जुलाई 2026) मुख्य README, सबै अध्यायका README, अध्याय 1 को dev-container पाठ (निश्चित संस्करण भएका उदाहरणसहित), अध्याय 4 को custom-templates पाठ, अध्याय 5 को multi-agent पाठ र कार्यशाला दस्तावेजहरूमा
- **🤖 अध्याय 2 को आधाररेखा अद्यावधिक गरियो** बाट `azd 1.23.12` (मार्च 2026) सम्म `azd 1.27.1` यी सबैमा `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`र `microsoft-foundry-integration.md`; प्रमाणीकरण टिप्पणीका मिति 2026-07-13 मा अद्यावधिक गरियो
- **🧩 AI agent extension को संस्करण बढाइयो** बाट `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` हालको `1.0.0-beta.5` release मा, अध्याय 2 को README र `agents.md`
- **🧪 कार्यशाला प्रमाणीकरण उदाहरणको** (`azd version` आउटपुट) अद्यावधिक गरियो `1.27.1`

#### सम्बन्धित azd release सम्बन्धी टिप्पणीहरू (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** Azure Functions on Flex Consumption का लागि Go समर्थन, `azd config sub-filter` प्रति-tenant subscription filter, self-contained extension bundle (`azd x pack --bundle`)र `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** Azure AI Foundry project र/agent-लाई सिधै `azure.yaml` (Bicep-रहित/Terraform-रहित init मा मोडेल गर्ने), App Service का लागि container deployment समर्थन (`host: appservice` + `language: docker`), command का लागि प्रत्यक्ष `-s/--source` सुविधा `azd extension` र `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` flag `azd extension install`का लागि, पुराना मोडेलहरू catalog बाट हटाइए/पूर्वनिर्धारित रूपमा quota prompt बाट, साथै धेरै बग समाधानहरू

#### अद्यावधिक गरिएका फाइलहरू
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

#### शुरुआतीका लागि खाली ठाउँ पूरा गर्ने सामग्री #2: Template लेखन, Dev Container, Pulumi, Azure DevOps, Service Principal र थप
**यो संस्करणले azd-coverage विश्लेषणले देखाएका बाँकी मध्यम-स्तरका खाली ठाउँहरू पूरा गर्छ: आफ्नै template कसरी लेख्ने र प्रकाशित गर्ने, पुनरुत्पादन गर्न मिल्ने dev-container/Codespaces वातावरण, Pulumi infrastructure provider, Azure DevOps CI/CD अभ्यास, service-principal प्रमाणीकरण, होस्ट छनोटसम्बन्धी मार्गदर्शन (AKS/Spring Apps), `azd restore`/`azd package` व्याख्या, hook त्रुटि-ह्यान्डलिङ र टोलीका/साझा वातावरणका अभ्यासहरू.**

#### थपिएको
- **🧱 अध्याय 4 को नयाँ पाठ** `docs/chapter-04-infrastructure/custom-templates.md` — आफ्नै azd template लेख्ने: आवश्यक संरचना (`azure.yaml`, `infra/`, `src/`), `metadata.template` field, `uniqueString()` resource token र `azd-env-name` tag प्रयोग गरी infrastructure लाई parameterize गर्ने, `azd init --template <local-path>`स्थानीय रूपमा परीक्षण गर्ने, GitHub मा प्रकाशित गर्ने र Awesome AZD gallery मा पेश गर्ने
- **📦 अध्याय 1 को नयाँ पाठ** `docs/chapter-01-foundation/dev-containers.md` — Dev Container र GitHub Codespaces मार्फत पुनरुत्पादन गर्न मिल्ने azd वातावरण: एउटा न्यूनतम `.devcontainer/devcontainer.json` आधिकारिक `ghcr.io/azure/azure-dev/azd` feature, भाषाअनुसारका feature, `docker-in-docker` container host का लागि `azd auth login --use-device-code` टाढाबाट साइन-इन गर्नका लागि
- **🧩 azd सहित Pulumi** खण्ड `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`मा, Pulumi फोल्डरको संरचना, azd वातावरणसँग नक्साङ्कन गरिएका stack र आवश्यक output/tagging र उस्तै `azd up` / `azd down` workflow
- **🎯 होस्ट छनोटसम्बन्धी मार्गदर्शन** अध्याय `docs/chapter-04-infrastructure/provisioning.md` मा — शुरुआतीका लागि सजिलो तुलना `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`र `springapp`; AKS वा Azure Spring Apps कहिले रोज्ने भन्ने मार्गदर्शनसहित
- **🛠️ Azure DevOps CI/CD अभ्यास** अध्याय `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`मा, workload identity federation सहितको service connection (OIDC), उत्पन्न गरिएको `azure-dev.yml`र variable-group सेटअप
- **🔑 Service Principal (ढाँचा 4)** थपियो `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`, non-interactive `azd auth login` client secret वा federated/OIDC credential सहित, कहिले प्रयोग गर्ने र credential सुरक्षित रूपमा कहाँ राख्ने
- **🪝 Hook त्रुटि-ह्यान्डलिङ** उपखण्ड `docs/chapter-04-infrastructure/deployment-guide.md` मा — exit code र `set -e`, `continueOnError`सहित hook लाई अलग्गै परीक्षण गर्ने `azd hooks run`, OS-विशिष्ट shell र `--debug`
- **👥 टोलीका / साझा वातावरण** खण्ड `docs/chapter-03-configuration/configuration.md` मा — के कुरा `.azure/`मा रहन्छ, केलाई gitignore गर्ने, प्रत्येक developer का वातावरण `azd env list`/`select`र CI/CD मा वातावरणका मान उपलब्ध गराउने
- **🧰 `azd restore` र विस्तारित `azd package`** व्याख्याहरू `resources/cheat-sheet.md` — निर्भरता पुनर्स्थापित गरेर र तैनाथ नगरी तैनाथ गर्न मिल्ने आर्टिफ्याक्ट निर्माण गरेर

#### परिवर्तन गरियो
- **🧭 अध्याय ४ को पाठ तालिका** नयाँ "आफ्नै टेम्प्लेट लेखन" पाठ समावेश गर्न अद्यावधिक गरियो (पाठ ३)
- **🧭 अध्याय १ को पाठ तालिका** नयाँ "Dev Containers र Codespaces" पाठ समावेश गर्न अद्यावधिक गरियो (पाठ ५); नेभिगेसन फुटरहरू आपसमा जोडिएका छन् `bring-your-own-app.md` र `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### प्रारम्भिक ज्ञानको खाली ठाउँ पुर्ने: बहु-एजेन्टको व्यावहारिक पाठ, "आफ्नो एप ल्याउनुहोस्," Terraform, र CI/CD को चरण-दर-चरण मार्गदर्शन
**यो संस्करणले शुरुआतीहरूका लागि पूर्ण मार्गदर्शिकामा रहेका ठूला खाली ठाउँहरू पुर्न दुई नयाँ व्यावहारिक पाठ थप्छ (तैनाथ गर्न मिल्ने बहु-एजेन्ट मार्गदर्शन र विद्यमान एपमा azd थप्ने तरिका), शुरुआतीमैत्री hooks परिचय, azd सँग Terraform खण्ड, चरण-दर-चरण GitHub Actions पाइपलाइन मार्गदर्शन, नयाँ preview extensions को व्याख्या, र तैनाथी प्रमाणीकरणका लागि स्पष्ट जाँचसूची.**

#### थपियो
- **🤝 अध्याय ५ को नयाँ पाठ** `docs/chapter-05-multi-agent/multi-agent-basics.md` — पूर्ण रूपमा व्यावहारिक, तैनाथ गर्न मिल्ने दुई-एजेन्ट मार्गदर्शन (समन्वयकर्ता + विशेषज्ञहरू) वास्तविक टेम्प्लेट प्रयोग गरेर (`contoso-creative-writer`), बहु-एजेन्ट कहिले प्रयोग गर्ने, `azd up` कार्यप्रवाह, तैनाथ गरिएका स्रोतहरू बुझ्ने, एजेन्टहरूबीच ट्रेसिङ, अनुकूलन, र सफाइ गर्ने विषयहरू समेट्दै
- **📦 अध्याय १ को नयाँ पाठ** `docs/chapter-01-foundation/bring-your-own-app.md` — विद्यमान परियोजनामा azd कसरी थप्ने भन्ने बारे `azd init` ("हालको डाइरेक्टरीमा भएको कोड प्रयोग गर्नुहोस्"), बुझ्ने `azure.yaml` र `infra/`, `azd infra generate`, होस्ट पहिचान, र `azd up`
- **🌐 azd सँग Terraform** मा खण्ड थपियो `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` कन्फिगरेसन, `.tf` फोल्डरको संरचना, आवश्यक `AZURE_*` आउटपुटहरू र `azd-env-name` ट्यागिङ, र उही `azd up` / `azd down` कार्यप्रवाह (Terraform समर्थनको दाबी गरिए पनि Bicep मात्र देखाइएको खाली ठाउँ पुर्छ)
- **⚙️ GitHub Actions को चरण-दर-चरण मार्गदर्शन** मा `docs/chapter-08-production/production-ai-practices.md` — GitHub रिपोजिटरीदेखि स्वचालित तैनाथीसम्म: `azd pipeline config`, OIDC फेडरेटेड प्रमाणहरू (भण्डारण गरिएका गोप्य मानहरू छैनन्), सिर्जना गरिएको `azure-dev.yml`, र गोप्य मान बनाम चलहरूबारे मार्गदर्शन
- **🪝 शुरुआतीहरूका लागि "hooks मा नयाँ हुनुहुन्छ?" परिचय** मा `docs/chapter-04-infrastructure/deployment-guide.md` — hook के हो, hook चरणहरूको तालिका, पहिलो न्यूनतम hook, र hooks लाई हातैले चलाउने तरिका `azd hooks run`
- **✅ "आफ्नो तैनाथी प्रमाणित गर्नुहोस्" जाँचसूची** चरण ५ मा थपियो `docs/chapter-01-foundation/first-project.md` — smoke test, health endpoint जाँच, र सफलताका स्पष्ट मापदण्ड
- **🧩 नयाँ preview extensions को व्याख्या** `azure.ai.skills` र `azure.ai.connections` (ती के हुन् र तिनलाई कहिले प्रयोग गर्ने) मा `docs/chapter-08-production/production-ai-practices.md`

#### परिवर्तन गरियो
- **🧭 अध्याय ५ को पाठ तालिका** सच्याइयो: `multi-agent-basics.md` अब पाठ १ हो (एक मात्र पूर्णतः व्यावहारिक पाठ), पाठ २ अध्याय ६ मा रहेको र Retail परिदृश्य एक-वाक्य आदेशमा चल्ने टेम्प्लेट नभई वास्तुकलाको खाका भएको कुरा स्पष्ट रूपमा उल्लेख गर्दै
- **🧭 अध्याय १ को पाठ तालिका** अब नयाँ "आफ्नो एप ल्याउनुहोस्" पाठ समावेश गर्छ (पाठ ४)
- **🔗 नेभिगेसन फुटरहरू** अद्यावधिक गरियो: `first-project.md` अब अगाडि रहेको यसमा जान्छ `bring-your-own-app.md`

#### सच्याइयो
- **🧱 "दाबी गरिएको तर नदेखाइएको" Terraform सम्बन्धी खाली ठाउँ पूरियो** — पाठ्यक्रमले पहिले Terraform समर्थनको उल्लेख गरेको थियो तर त्यो देखाइएको थिएन
- **🔀 अध्याय ५ का भ्रामक क्रस-लिङ्कहरू सच्याइयो** जसले वास्तुकलाको खाका मात्र हुँदा पनि पूर्ण बहु-एजेन्ट कार्यान्वयन उपलब्ध छ भन्ने अर्थ दिन्थे

#### अद्यावधिक गरिएका फाइलहरू
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md` *(नयाँ)*
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md` *(नयाँ)*
- `docs/chapter-08-production/production-ai-practices.md`

---

### [v3.20.0] - 2026-06-16

#### AZD 1.25.6 अद्यावधिक, पूर्ण एजेन्ट जीवनचक्र आदेशहरू र Aspire पुनर्ब्रान्डिङ
**यो संस्करणले पाठ्यक्रमलाई पुनः प्रमाणित गर्छ `azd` `1.25.6` (जुन २०२६) र `azure.ai.agents` `0.1.40-preview` extension का आधारमा, AI मार्गदर्शनलाई "एजेन्टको प्रारूप बनाउनुहोस्" बाट पूर्ण एजेन्ट जीवनचक्रसम्म विस्तार गर्छ (परीक्षण → मूल्याङ्कन → अनुकूलन → निरीक्षण → मेटाउने), नयाँ `azure.ai.skills` र `azure.ai.connections` preview extensions देखाउँछ, र ".NET Aspire" बाट "Aspire" मा गरिएको उत्पादन पुनर्ब्रान्डिङबारे उल्लेख गर्छ.**

#### थपियो
- **🔁 पूर्ण एजेन्ट जीवनचक्रको समेटाइ** दस्तावेजहरूभरिका शुरुआती र AI इन्जिनियरहरूका लागि:
  - `docs/chapter-01-foundation/azd-basics.md` — जीवनचक्र तालिका (प्रारूप बनाउने → परीक्षण गर्ने → मापन गर्ने → सुधार गर्ने → निरीक्षण गर्ने → सफाइ गर्ने) Extensions र AI Commands खण्डमा थपियो
  - `docs/chapter-08-production/production-ai-practices.md` — नयाँ "एजेन्ट जीवनचक्र व्यवस्थापन" खण्ड, जसमा समेटिएको छ `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, र `delete --force`
  - `resources/cheat-sheet.md` — AI Agent Commands लाई विस्तार गरी समावेश गरियो `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, र `delete --force`
- **🧩 नयाँ preview extensions** दस्तावेजीकरण गरियो: `azure.ai.skills` (पुनःप्रयोग गर्न मिल्ने एजेन्ट सीपहरू) र `azure.ai.connections` (Foundry जडानहरू) extensions तालिका र cheat sheet मा थपियो
- **⏱️ प्रतिक्रिया समयसम्बन्धी मार्गदर्शन** — `azd ai agent invoke` उदाहरणहरूले अब कुल latency र पहिलो byte आउन लाग्ने समय प्रिन्ट हुने कुरा उल्लेख गर्छन्
- **📌 संस्करण ब्यानर** मूल README मा, जसले सिक्नेहरूलाई निर्देशित गर्छ `azd version` र `azd upgrade`

#### परिवर्तन गरियो
- **✅ प्रमाणीकरणको आधाररेखा अद्यावधिक गरियो** बाट `azd 1.23.12` (मार्च २०२६) देखि `azd 1.25.6` (जुन २०२६) सबै अध्यायका README र workshop दस्तावेजहरूमा
- **🤖 अध्याय २ को extension टिप्पणी** बाट अद्यावधिक गरियो `azure.ai.agents` `0.1.18-preview` सम्म `0.1.40-preview`
- **🧪 Workshop प्रमाणीकरणको उदाहरण** (`azd version` आउटपुट) अद्यावधिक गरियो `1.25.6`
- **🧭 README को "azd मा आज के नयाँ छ"** पूर्ण एजेन्ट जीवनचक्र, नयाँ AI extensions, र हालैका उपयोगिता सुधारहरूलाई प्राथमिकता दिन पुनःतयार गरियो (`azd init` पुनःप्रयोज्यता, `azd auth login` बासी token हटाउने, `azd tool` पहिलोपटक चलाउँदाको prompt)
- **📖 अध्याय २ को agents.md (विकल्प ४)** अब सिक्नेहरूलाई तैनाथीपछिका जीवनचक्र आदेशहरूतर्फ निर्देशित गर्छ, केवल यत्तिमै सीमित हुँदैन `azd up`

#### सच्याइयो
- **🏷️ उत्पादनको नामकरण** — Aspire पुनर्ब्रान्डिङसम्बन्धी टिप्पणी थपियो (".NET Aspire" अब केवल "Aspire" हो); azd को Aspire समर्थनमा कुनै परिवर्तन छैन
- **🔎 प्रत्यक्ष release प्रमाणीकरण** Azure Developer CLI को release feed सँग जाँचेर पुष्टि गरियो: स्थिर CLI `1.25.6` (2026-06-12) र `azure.ai.agents` `0.1.40-preview` (2026-06-15)

#### अद्यावधिक गरिएका फाइलहरू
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

#### शुरुआतीहरूको परिचय स्पष्ट पार्ने, सेटअप प्रमाणीकरण र AZD आदेशहरूको अन्तिम सफाइ
**यो संस्करणले AZD 1.23 प्रमाणीकरणको विस्तृत जाँचपछि शुरुआतीहरूलाई लक्षित दस्तावेजीकरण परिमार्जन गर्छ: यसले पहिले AZD प्रयोग गर्ने प्रमाणीकरण मार्गदर्शन स्पष्ट पार्छ, स्थानीय सेटअप प्रमाणीकरण स्क्रिप्टहरू थप्छ, मुख्य आदेशहरूलाई प्रत्यक्ष AZD CLI सँग जाँच्छ, र changelog बाहिरका पुराना अंग्रेजी-स्रोत आदेश सन्दर्भहरू हटाउँछ.**

#### थपियो
- **🧪 शुरुआतीहरूका लागि सेटअप प्रमाणीकरण स्क्रिप्टहरू** सहित `validate-setup.ps1` र `validate-setup.sh` ताकि सिक्नेहरूले अध्याय १ सुरु गर्नुअघि आवश्यक उपकरणहरू पुष्टि गर्न सकून्
- **✅ सुरुमै गरिने सेटअप प्रमाणीकरणका चरणहरू** मूल README र अध्याय १ को README मा, ताकि आवश्यक पूर्वसर्तहरू नपुगेको कुरा यसअघि नै पत्ता लागोस् `azd up`

#### परिवर्तन गरियो
- **🔐 शुरुआतीहरूका लागि प्रमाणीकरण मार्गदर्शन** अब निरन्तर रूपमा यसलाई प्राथमिक मार्ग मान्छ `azd auth login` AZD कार्यप्रवाहहरूका लागि `az login` Azure CLI आदेशहरू सिधै प्रयोग गरिएमा बाहेक वैकल्पिक भनेर उल्लेख गरिएको
- **📚 अध्याय १ को परिचय प्रक्रिया** अब सिक्नेहरूलाई स्थापना, प्रमाणीकरण, र पहिलो तैनाथीका चरणहरूअघि स्थानीय सेटअप प्रमाणित गर्न निर्देशित गर्छ
- **🛠️ प्रमाणीकरणकर्ता सन्देशहरू** अब AZD मात्र प्रयोग गर्ने शुरुआती मार्गका लागि अनिवार्य आवश्यकताहरू र वैकल्पिक Azure CLI चेतावनीहरूलाई स्पष्ट रूपमा छुट्याउँछन्
- **📖 कन्फिगरेसन, समस्या निवारण, र उदाहरणसम्बन्धी दस्तावेजहरू** जहाँ पहिले दुवैलाई सन्दर्भबिना प्रस्तुत गरिएको थियो, त्यहाँ अब अनिवार्य AZD प्रमाणीकरण र वैकल्पिक Azure CLI साइन-इनबीचको भिन्नता स्पष्ट पार्छन्

#### सच्याइयो
- **📋 अंग्रेजी-स्रोतका बाँकी आदेश सन्दर्भहरू** हालका AZD रूपहरूमा अद्यावधिक गरियो, जसमा समावेश छन् `azd config show` cheat sheet मा `azd monitor --overview` जहाँ Azure Portal को अवलोकनसम्बन्धी मार्गदर्शन अभिप्रेत थियो
- **🧭 अध्याय १ का शुरुआतीहरूका लागि गरिएका दाबीहरू** सबै टेम्प्लेट र Azure स्रोतहरूमा त्रुटि नहुने वा rollback हुने ग्यारेन्टीको अतिरञ्जित दाबीबाट बच्न नरम पारियो
- **🔎 प्रत्यक्ष CLI प्रमाणीकरण** हालको समर्थन पुष्टि गरियो `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`, र `azd down --force --purge`

#### अद्यावधिक गरिएका फाइलहरू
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

#### AZD 1.23.12 प्रमाणीकरण, Workshop वातावरण विस्तार र AI मोडेल अद्यावधिक
**यो संस्करणले दस्तावेजहरूको प्रमाणीकरण जाँच गर्छ `azd` `1.23.12`, पुराना AZD आदेश उदाहरणहरू अद्यावधिक गर्छ, AI मोडेल मार्गदर्शनलाई हालका पूर्वनिर्धारित मानअनुसार ताजा बनाउँछ, र workshop निर्देशनलाई GitHub Codespaces भन्दा बाहिर विस्तार गरी dev containers तथा स्थानीय प्रतिलिपिहरूलाई पनि समर्थन गर्छ.**

#### थपियो
- **✅ मुख्य अध्यायहरू र workshop दस्तावेजहरूभरिका प्रमाणीकरण टिप्पणीहरू** ताकि नयाँ वा पुराना CLI संस्करण प्रयोग गर्ने सिक्नेहरूका लागि परीक्षण गरिएको AZD आधाररेखा स्पष्ट होस्
- **⏱️ तैनाथीको समयसीमा सम्बन्धी मार्गदर्शन** लामो समय लाग्ने AI एप तैनाथीका लागि, जसले प्रयोग गर्छ `azd deploy --timeout 1800`
- **🔎 Extension निरीक्षणका चरणहरू** सहित `azd extension show azure.ai.agents` AI कार्यप्रवाहसम्बन्धी दस्तावेजहरूमा
- **🌐 Workshop वातावरणका लागि विस्तृत मार्गदर्शन** GitHub Codespaces, dev containers, र MkDocs सहितका स्थानीय प्रतिलिपिहरू समेट्दै

#### परिवर्तन गरियो
- **📚 अध्याय परिचयका README हरू** अब प्रमाणीकरण गरिएको कुरा निरन्तर रूपमा उल्लेख गर्छन् `azd 1.23.12` आधारभूत ज्ञान, कन्फिगरेसन, पूर्वाधार, बहु-एजेन्ट, पूर्व-तैनाथी, समस्या निवारण, र उत्पादन खण्डहरूभरि
- **🛠️ AZD आदेश सन्दर्भहरू** दस्तावेजहरूभरि हालका रूपहरूमा अद्यावधिक गरियो:
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` वा `azd env get-value(s)` सन्दर्भअनुसार
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` जहाँ Application Insights को अवलोकन अभिप्रेत छ
- **🧪 Provision preview का उदाहरणहरू** हाल समर्थित प्रयोगअनुसार सरल बनाइयो, जस्तै `azd provision --preview` र `azd provision --preview -e production`
- **🧭 Workshop कार्यप्रवाह** अब सिक्नेहरूले Codespaces, dev container, वा स्थानीय प्रतिलिपिमा प्रयोगशाला पूरा गर्न सक्ने गरी अद्यावधिक गरियो; Codespaces मात्र प्रयोग हुन्छ भन्ने मान्यता हटाइयो
- **🔐 प्रमाणीकरणसम्बन्धी मार्गदर्शन** अब प्राथमिकता दिन्छ `azd auth login` AZD कार्यप्रवाहहरूका लागि, र `az login` Azure CLI आदेशहरू सिधै प्रयोग गर्दा वैकल्पिक रूपमा प्रस्तुत गरिएको

#### सच्याइयो
- **🪟 Windows स्थापना आदेशहरू** हालको `winget` स्थापना मार्गदर्शिकाको प्याकेजको नामकरणसँग मिल्ने गरी एकरूप बनाइयो
- **🐧 Linux स्थापना मार्गदर्शन** असमर्थित डिस्ट्रो-विशिष्ट `azd` प्याकेज व्यवस्थापकका निर्देशनहरूबाट बच्न सच्याइयो; उपयुक्त ठाउँमा यसको सट्टा release assets तर्फ निर्देशित गर्छ
- **📦 AI मोडेलका उदाहरणहरू** पुराना पूर्वनिर्धारित मानहरू जस्तै `gpt-35-turbo` र `text-embedding-ada-002` जस्ता हालका उदाहरणहरूमा `gpt-4.1-mini`, `gpt-4.1`र `text-embedding-3-large`
- **📋 परिनियोजन तथा निदानका स्निपेटहरू** लग, स्क्रिप्ट र समस्या समाधानका चरणहरूमा हालका वातावरण तथा स्थिति आदेशहरू प्रयोग गर्न सच्याइयो
- **⚙️ GitHub Actions सम्बन्धी मार्गदर्शन** बाट अद्यावधिक गरियो `Azure/setup-azd@v1.0.0` मा `Azure/setup-azd@v2`
- **🤖 MCP/Copilot सहमति सम्बन्धी मार्गदर्शन** बाट अद्यावधिक गरियो `azd mcp consent` मा `azd copilot consent list`

#### सुधारिएको
- **🧠 AI अध्यायसम्बन्धी मार्गदर्शन** अब पूर्वावलोकनमा निर्भर `azd ai` व्यवहार, टेनन्टअनुसारको लगइन, हालको एक्स्टेन्सन प्रयोग र अद्यावधिक गरिएको मोडेल परिनियोजन सिफारिसबारे अझ राम्रोसँग व्याख्या गर्छ
- **🧪 कार्यशालाका निर्देशनहरू** अब प्रयोगात्मक अभ्यासका लागि अझ यथार्थपरक संस्करणका उदाहरण र वातावरण सेटअपसम्बन्धी स्पष्ट भाषा प्रयोग गर्छन्
- **📈 उत्पादन र समस्या समाधानसम्बन्धी कागजातहरू** अब हालको निगरानी, वैकल्पिक मोडेल र लागत-स्तरका उदाहरणहरूसँग अझ राम्रोसँग मेल खान्छन्

#### अद्यावधिक गरिएका फाइलहरू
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

#### AZD AI CLI आदेशहरू, सामग्री प्रमाणीकरण र टेम्प्लेट विस्तार
**यस संस्करणले थप्छ `azd ai`, `azd extension`, र `azd mcp` AI सम्बन्धित सबै अध्यायहरूमा आदेशको व्याप्ति, agents.md मा टुटेका लिङ्क तथा पुरानो कोड सच्याउँछ, चिटसिट अद्यावधिक गर्छ र प्रमाणित विवरण तथा नयाँ Azure AI AZD टेम्प्लेटसहित Example Templates खण्डलाई पूर्ण रूपमा परिमार्जन गर्छ।.**

#### थपियो
- **🤖 AZD AI CLI को व्याप्ति** ७ वटा फाइलमा (पहिले अध्याय ८ मा मात्र):
  - `docs/chapter-01-foundation/azd-basics.md` — परिचय दिने नयाँ "Extensions and AI Commands" खण्ड `azd extension`, `azd ai agent init`, र `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` — विकल्प ४: `azd ai agent init` तुलना तालिकासहित (टेम्प्लेट बनाम म्यानिफेस्ट विधि)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` — "Foundry का लागि AZD Extensions" र "Agent-First Deployment" उपखण्डहरू
  - `docs/chapter-05-multi-agent/README.md` — Quick Start मा अब टेम्प्लेट र म्यानिफेस्टमा आधारित दुवै परिनियोजन विधि देखाइएको छ
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — Deploy खण्डमा अब समावेश छ `azd ai agent init` विकल्प
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` — "निदानका लागि AZD AI Extension Commands" उपखण्ड
  - `resources/cheat-sheet.md` — समावेश भएको नयाँ "AI & Extensions Commands" खण्ड `azd extension`, `azd ai agent init`, `azd mcp`, र `azd infra generate`
- **📦 नयाँ AZD AI उदाहरण टेम्प्लेटहरू** मा `microsoft-foundry-integration.md`:
  - **azure-search-openai-demo-csharp** Blazor WebAssembly, Semantic Kernel र भ्वाइस च्याट समर्थनसहितको .NET RAG च्याट
  - **azure-search-openai-demo-java** ACA प्रयोग गरेर Langchain4J मा आधारित Java RAG च्याट/AKS परिनियोजनका विकल्पहरू
  - **contoso-creative-writer** Azure AI Agent Service, Bing Grounding र Prompty प्रयोग गर्ने बहु-एजेन्ट सिर्जनात्मक लेखन एप
  - **serverless-chat-langchainjs** Azure Functions + LangChain.js + Cosmos DB प्रयोग गर्ने सर्भरलेस RAG, Ollama स्थानीय विकास समर्थनसहित
  - **chat-with-your-data-solution-accelerator** व्यवस्थापक पोर्टल, Teams एकीकरण र PostgreSQL सहितको उद्यमस्तरीय RAG एक्सेलेरेटर/Cosmos DB का विकल्पहरू
  - **azure-ai-travel-agents** .NET, Python, Java र TypeScript मा सर्भरहरू भएको बहु-एजेन्ट MCP संयोजन सन्दर्भ एप
  - **azd-ai-starter** Azure AI पूर्वाधारका लागि न्यूनतम Bicep स्टार्टर टेम्प्लेट
  - **🔗 Awesome AZD AI ग्यालरीको लिङ्क** — यसलाई सन्दर्भ गर्ने लिङ्क [awesome-azd AI ग्यालरी](https://azure.github.io/awesome-azd/?tags=ai) (८० भन्दा बढी टेम्प्लेटहरू)

#### सच्याइयो
- **🔗 agents.md नेभिगेसन**: अघिल्लो/अर्को लिङ्कहरू अब अध्याय २ README का पाठहरूको क्रमसँग मेल खान्छन् (Microsoft Foundry एकीकरण → एजेन्टहरू → AI मोडेल परिनियोजन)
- **🔗 agents.md का टुटेका लिङ्कहरू**: `production-ai-practices.md` सच्याइयो `../chapter-08-production/production-ai-practices.md` (३ वटा स्थान)
- **📦 agents.md को पुरानो कोड**: यसको सट्टा प्रयोग गरियो `opencensus` को `azure-monitor-opentelemetry` + OpenTelemetry SDK
- **🐛 agents.md को अमान्य API**: यसबाट सारियो `max_tokens` बाट `create_agent()` मा `create_run()` को रूपमा `max_completion_tokens`
- **🔢 agents.md टोकन गणना**: मोटामोटी `len//4` अनुमानलाई यसले प्रतिस्थापन गर्‍यो `tiktoken.encoding_for_model()`
- **azure-search-openai-demo**: सेवाहरू "Cognitive Search + App Service" बाट "Azure AI Search + Azure Container Apps" मा सच्याइयो (पूर्वनिर्धारित होस्ट अक्टोबर २०२४ मा परिवर्तन भयो)
- **contoso-chat**: विवरणलाई Azure AI Foundry + Prompty उल्लेख हुने गरी अद्यावधिक गरियो, जुन रिपोजिटरीको वास्तविक शीर्षक र प्रविधि स्ट्याकसँग मेल खान्छ

#### हटाइयो
- **ai-document-processing**: काम नगर्ने टेम्प्लेट सन्दर्भ हटाइयो (रिपोजिटरी AZD टेम्प्लेटका रूपमा सार्वजनिक रूपमा पहुँचयोग्य छैन)

#### सुधार गरियो
- **📝 agents.md का अभ्यासहरू**: अभ्यास १ मा अब अपेक्षित नतिजा र `azd monitor` चरण देखाइएको छ; अभ्यास २ मा पूरा `FunctionTool` दर्ता कोड समावेश छ; अभ्यास ३ मा अस्पष्ट मार्गदर्शनको सट्टा ठोस `prepdocs.py` आदेशहरू राखिएका छन्
- **📚 agents.md का स्रोतहरू**: कागजातका लिङ्कहरू हालका Azure AI Agent Service कागजात तथा क्विकस्टार्टमा अद्यावधिक गरिए
- **📋 agents.md को Next Steps तालिका**: अध्यायको पूर्ण व्याप्तिका लागि AI Workshop Lab लिङ्क थपियो

#### अद्यावधिक गरिएका फाइलहरू
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/coordination-patterns.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `resources/cheat-sheet.md`

---

### [v3.17.0] - 2026-02-05

#### पाठ्यक्रम नेभिगेसनमा सुधार
**यस संस्करणले सुधारिएको तालिका ढाँचामार्फत README.md अध्याय नेभिगेसन सुधार गर्छ.**

#### परिवर्तन गरियो
- **पाठ्यक्रम नक्सा तालिका**: प्रत्यक्ष पाठ लिङ्क, अवधि अनुमान र जटिलता मूल्याङ्कनसहित सुधार गरियो
- **फोल्डर सफाइ**: अनावश्यक पुराना फोल्डरहरू हटाइए (परिनियोजन/, सुरु गर्ने/, परिनियोजनपूर्व/, समस्या समाधान/)
- **लिङ्क प्रमाणीकरण**: पाठ्यक्रम नक्सा तालिकाका २१ भन्दा बढी आन्तरिक लिङ्कहरू प्रमाणित गरिए

### [v3.16.0] - 2026-02-05

#### उत्पादनको नाम अद्यावधिक
**यस संस्करणले उत्पादनका उल्लेखहरूलाई Microsoft को हालको ब्रान्डिङअनुसार अद्यावधिक गर्छ.**

#### परिवर्तन गरियो
- **Microsoft Foundry → Microsoft Foundry**: अनुवादबाहेकका फाइलहरूमा सबै उल्लेख अद्यावधिक गरिए
- **Azure AI Agent Service → Foundry Agents**: हालको ब्रान्डिङ प्रतिबिम्बित गर्न सेवाको नाम अद्यावधिक गरियो

#### अद्यावधिक गरिएका फाइलहरू
- `README.md` - मुख्य पाठ्यक्रम प्रवेश पृष्ठ
- `changelog.md` - संस्करण इतिहास
- `course-outline.md` - पाठ्यक्रम संरचना
- `docs/chapter-02-ai-development/agents.md` - AI एजेन्ट मार्गदर्शिका
- `examples/README.md` - उदाहरणसम्बन्धी कागजात
- `workshop/README.md` - कार्यशाला प्रवेश पृष्ठ
- `workshop/docs/index.md` - कार्यशाला अनुक्रमणिका
- `workshop/docs/instructions/*.md` - कार्यशालाका सबै निर्देशन फाइलहरू

---

### [v3.15.0] - 2026-02-05

#### रिपोजिटरीको ठूलो पुनर्संरचना: अध्यायमा आधारित फोल्डरका नामहरू
**यस संस्करणले स्पष्ट नेभिगेसनका लागि कागजातलाई छुट्टाछुट्टै अध्याय फोल्डरमा पुनर्संरचना गर्छ.**

#### फोल्डरका नाम परिवर्तन
पुराना फोल्डरहरूको सट्टा अध्याय नम्बर भएका फोल्डरहरू राखिएका छन्:
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- नयाँ थपियो: `docs/chapter-05-multi-agent/`

#### फाइल स्थानान्तरण
| फाइल | बाट | मा |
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
| परिनियोजनपूर्वका सबै फाइलहरू | pre-deployment/ | chapter-06-pre-deployment/ |
| समस्या समाधानसम्बन्धी सबै फाइलहरू | troubleshooting/ | chapter-07-troubleshooting/ |

#### थपियो
- **📚 अध्यायका README फाइलहरू**: प्रत्येक अध्याय फोल्डरमा README.md सिर्जना गरियो, जसमा समावेश छन्:
  - सिकाइका उद्देश्य र अवधि
  - विवरणसहितको पाठ तालिका
  - द्रुत सुरुआतका आदेशहरू
  - अन्य अध्यायहरूमा नेभिगेसन

#### परिवर्तन गरियो
- **🔗 सबै आन्तरिक लिङ्कहरू अद्यावधिक गरिए**: सबै कागजात फाइलमा ७८ भन्दा बढी पथहरू अद्यावधिक गरिए
- **🗺️ मुख्य README.md**: नयाँ अध्याय संरचनासहित पाठ्यक्रम नक्सा अद्यावधिक गरियो
- **📝 उदाहरणहरू/README.md**: अध्याय फोल्डरहरूमा जाने क्रस-सन्दर्भहरू अद्यावधिक गरिए

#### हटाइयो
- पुरानो फोल्डर संरचना (getting-started/, microsoft-foundry/, deployment/, pre-deployment/, troubleshooting/, ai-foundry/)

---

### [v3.14.0] - 2026-02-05

#### रिपोजिटरी पुनर्संरचना: अध्याय नेभिगेसन
**यस संस्करणमा अध्याय नेभिगेसनका README फाइलहरू थपिएका छन् (v3.15.0 ले प्रतिस्थापन गरेको).**

---

### [v3.13.0] - 2026-02-05

#### नयाँ AI एजेन्ट मार्गदर्शिका
**यस संस्करणले Azure Developer CLI मार्फत AI एजेन्टहरू परिनियोजन गर्ने विस्तृत मार्गदर्शिका थप्छ.**

#### थपियो
- **🤖 कागजातहरू/microsoft-foundry/agents.md**: समेटिएको विस्तृत मार्गदर्शिका:
  - AI एजेन्टहरू के हुन् र तिनीहरू च्याटबटभन्दा कसरी फरक छन्
  - सुरुआतका लागि तीनवटा एजेन्ट टेम्प्लेट (Foundry Agents, Prompty, RAG)
  - एजेन्ट आर्किटेक्चरका ढाँचाहरू (एकल एजेन्ट, RAG, बहु-एजेन्ट)
  - उपकरणको कन्फिगरेसन र अनुकूलन
  - निगरानी तथा मेट्रिक ट्र्याकिङ
  - लागतसम्बन्धी विचार तथा अनुकूलन
  - सामान्य समस्या समाधानका अवस्थाहरू
  - सफलताका मापदण्डसहितका तीनवटा प्रयोगात्मक अभ्यास

#### सामग्रीको संरचना
- **परिचय**: शुरुआतीहरूका लागि एजेन्टसम्बन्धी अवधारणाहरू
- **द्रुत सुरुआत**: यसको प्रयोग गरेर एजेन्टहरू परिनियोजन गर्नुहोस् `azd init --template get-started-with-ai-agents`
- **आर्किटेक्चरका ढाँचाहरू**: एजेन्टका ढाँचाहरूको दृश्य चित्र
- **कन्फिगरेसन**: उपकरण सेटअप र वातावरणका भेरिएबलहरू
- **निगरानी**: Application Insights एकीकरण
- **अभ्यासहरू**: चरणबद्ध प्रयोगात्मक सिकाइ (प्रत्येक २०–४५ मिनेट)

---

### [v3.12.0] - 2026-02-05

#### DevContainer वातावरण अद्यावधिक
**यस संस्करणले AZD सिकाइ अनुभवका लागि आधुनिक उपकरण र राम्रो पूर्वनिर्धारित सेटिङसहित विकास कन्टेनरको कन्फिगरेसन अद्यावधिक गर्छ.**

#### परिवर्तन गरियो
- **🐳 आधार छवि**: यसबाट अद्यावधिक गरियो `python:3.12-bullseye` मा `python:3.12-bookworm` (नवीनतम स्थिर Debian)
- **📛 कन्टेनरको नाम**: स्पष्टताका लागि "Python 3" बाट "AZD for Beginners" मा नाम परिवर्तन गरियो

#### थपियो
- **🔧 नयाँ Dev Container सुविधाहरू**:
  - `azure-cli` Bicep समर्थन सक्षम पारेर
  - `node:20` (AZD टेम्प्लेटका लागि LTS संस्करण)
  - `github-cli` टेम्प्लेट व्यवस्थापनका लागि
  - `docker-in-docker` कन्टेनर एप परिनियोजनका लागि

- **🔌 पोर्ट फर्वार्डिङ**: सामान्य विकासका लागि पहिल्यै कन्फिगर गरिएका पोर्टहरू:
  - 8000 (MkDocs पूर्वावलोकन)
  - 3000 (वेब एपहरू)
  - 5000 (Python Flask)
  - 8080 (API हरू)

- **🧩 नयाँ VS Code एक्स्टेन्सनहरू**:
  - `ms-python.vscode-pylance` - उन्नत Python IntelliSense
  - `ms-azuretools.vscode-azurefunctions` - Azure Functions समर्थन
  - `ms-azuretools.vscode-docker` - Docker समर्थन
  - `ms-azuretools.vscode-bicep` - Bicep भाषा समर्थन
  - `ms-azure-devtools.azure-resource-groups` - Azure स्रोत व्यवस्थापन
  - `yzhang.markdown-all-in-one` - Markdown सम्पादन
  - `DavidAnson.vscode-markdownlint` - Markdown लिन्टिङ
  - `bierner.markdown-mermaid` - Mermaid आरेख समर्थन
  - `redhat.vscode-yaml` - YAML समर्थन (azure.yaml का लागि)
  - `eamodio.gitlens` - Git दृश्यीकरण
  - `mhutchie.git-graph` - Git इतिहास

- **⚙️ VS Code सेटिङहरू**: Python इन्टरप्रिटर, सेभ गर्दा फर्म्याट गर्ने र खाली ठाउँ हटाउनेका लागि पूर्वनिर्धारित सेटिङहरू थपियो

- **📦 requirements-dev.txt अद्यावधिक गरियो**:
  - MkDocs minify प्लगइन थपियो
  - कोड गुणस्तरका लागि pre-commit थपियो
  - Azure SDK प्याकेजहरू थपियो (azure-identity, azure-mgmt-resource)

#### समाधान गरियो
- **पोस्ट-क्रिएट आदेश**: अब कन्टेनर सुरु हुँदा AZD र Azure CLI स्थापना भएको छ कि छैन जाँच गर्छ

---

### [v3.11.0] - 2026-02-05

#### नयाँ प्रयोगकर्तामैत्री README सुधार
**यस संस्करणले README.md लाई नयाँ प्रयोगकर्ताका लागि अझ सहज बनाउँछ र AI विकासकर्ताका लागि आवश्यक स्रोतहरू थप्छ.**

#### थपियो
- **🆚 Azure CLI र AZD तुलना**: व्यावहारिक उदाहरणसहित कुन उपकरण कहिले प्रयोग गर्ने भन्ने स्पष्ट व्याख्या
- **🌟 उपयोगी AZD लिङ्कहरू**: समुदायको टेम्प्लेट ग्यालेरी र योगदान स्रोतहरूका प्रत्यक्ष लिङ्कहरू:
  - [उपयोगी AZD ग्यालेरी](https://azure.github.io/awesome-azd/) - परिनियोजन गर्न तयार 200 भन्दा बढी टेम्प्लेटहरू
  - [टेम्प्लेट पेस गर्नुहोस्](https://github.com/Azure/awesome-azd/issues) - समुदायको योगदान
- **🎯 छिटो सुरु गर्ने मार्गदर्शिका**: सुरु गर्नका लागि सरलीकृत 3-चरणको खण्ड (स्थापना गर्नुहोस् → लगइन गर्नुहोस् → परिनियोजन गर्नुहोस्)
- **📊 अनुभवअनुसारको नेभिगेसन तालिका**: विकासकर्ताको अनुभवअनुसार कहाँबाट सुरु गर्ने भन्ने स्पष्ट मार्गदर्शन

#### परिवर्तन गरियो
- **README संरचना**: क्रमिक रूपमा जानकारी प्रस्तुत गर्न पुनःव्यवस्थित गरियो - मुख्य जानकारी सुरुमा
- **परिचय खण्ड**: पूर्ण नयाँ प्रयोगकर्तालाई बुझाउन पुनर्लेखन गरियो: "The Magic of `azd up`"
- **दोहोरो सामग्री हटाइयो**: समस्या निवारणको दोहोरिएको खण्ड हटाइयो
- **समस्या निवारण आदेशहरू**: सच्याइयो `azd logs` मान्य प्रयोग गर्न सन्दर्भ `azd monitor --logs`

#### सच्याइयो
- **🔐 प्रमाणीकरण आदेशहरू**: थपियो `azd auth login` र `azd auth logout` cheat-sheet.md मा
- **अमान्य आदेशका सन्दर्भहरू**: बाँकी रहेको `azd logs` README को समस्या निवारण खण्डबाट हटाइयो

#### टिप्पणीहरू
- **दायरा**: मुख्य README.md र स्रोतहरूमा परिवर्तन लागू गरियो/cheat-sheet.md
- **लक्षित पाठकवर्ग**: AZD मा नयाँ रहेका विकासकर्ताहरूलाई लक्षित गरी सुधारहरू गरिएको

---

### [v3.10.0] - 2026-02-05

#### Azure Developer CLI आदेश शुद्धता अद्यावधिक
**यस संस्करणले कागजातभरिका अस्तित्वमा नभएका AZD आदेशहरू सच्याउँछ र सबै कोड उदाहरणमा मान्य Azure Developer CLI सिन्ट्याक्स प्रयोग भएको सुनिश्चित गर्छ.**

#### सच्याइयो
- **🔧 अस्तित्वमा नभएका AZD आदेशहरू हटाइयो**: अमान्य आदेशहरूको विस्तृत परीक्षण र सुधार:
  - `azd logs` (अस्तित्वमा छैन) → यसको सट्टा प्रयोग गरियो `azd monitor --logs` वा Azure CLI विकल्पहरू
  - `azd service` उप-आदेशहरू (अस्तित्वमा छैनन्) → यसको सट्टा प्रयोग गरियो `azd show` र Azure CLI
  - `azd infra import/export/validate` (अस्तित्वमा छैनन्) → हटाइयो वा मान्य विकल्पले प्रतिस्थापन गरियो
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` फ्ल्यागहरू (अस्तित्वमा छैनन्) → हटाइयो
  - `azd provision --what-if/--rollback` फ्ल्यागहरू (अस्तित्वमा छैनन्) → प्रयोग गर्न अद्यावधिक गरियो `--preview`
  - `azd config validate` (अस्तित्वमा छैन) → यसको सट्टा प्रयोग गरियो `azd config list`
  - `azd info`, `azd history`, `azd metrics` (अस्तित्वमा छैनन्) → हटाइयो

- **📚 आदेश सुधारसहित अद्यावधिक गरिएका फाइलहरू**:
  - `resources/cheat-sheet.md`: आदेश सन्दर्भको ठूलो सुधार
  - `docs/deployment/deployment-guide.md`: रोलब्याक र परिनियोजन रणनीतिहरू सच्याइयो
  - `docs/troubleshooting/debugging.md`: लग विश्लेषण खण्डहरू सच्याइयो
  - `docs/troubleshooting/common-issues.md`: समस्या निवारण आदेशहरू अद्यावधिक गरियो
  - `docs/troubleshooting/ai-troubleshooting.md`: AZD डिबगिङ खण्ड सच्याइयो
  - `docs/getting-started/azd-basics.md`: अनुगमन आदेशहरू सच्याइयो
  - `docs/getting-started/first-project.md`: अनुगमन र डिबगिङका उदाहरणहरू अद्यावधिक गरियो
  - `docs/getting-started/installation.md`: मद्दत र संस्करणका उदाहरणहरू सच्याइयो
  - `docs/pre-deployment/application-insights.md`: लग हेर्ने आदेशहरू सच्याइयो
  - `docs/pre-deployment/coordination-patterns.md`: एजेन्ट डिबगिङ आदेशहरू सच्याइयो

- **📝 संस्करण सन्दर्भ अद्यावधिक**: 
  - `docs/getting-started/installation.md`: हार्डकोड गरिएको `1.5.0` संस्करणलाई सामान्य संस्करणले बदलियो `1.x.x` रिलिजहरूमा जाने लिङ्कसहित

#### परिवर्तन गरियो
- **रोलब्याक रणनीतिहरू**: Git-आधारित रोलब्याक प्रयोग गर्न कागजात अद्यावधिक गरियो (AZD मा अन्तर्निर्मित रोलब्याक सुविधा छैन)
- **लग हेर्ने**: सन्दर्भहरूलाई `azd logs` ले प्रतिस्थापन गरियो `azd monitor --logs`, `azd monitor --live`, र Azure CLI आदेशहरू
- **कार्यसम्पादन खण्ड**: अस्तित्वमा नभएका समानान्तर/र क्रमिक परिनियोजन फ्ल्यागहरू हटाइयो र मान्य विकल्पहरू दिइयो

#### प्राविधिक विवरणहरू
- **मान्य AZD आदेशहरू**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- **मान्य azd monitor फ्ल्यागहरू**: `--live`, `--logs`, `--overview`
- **हटाइएका सुविधाहरू**: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### टिप्पणीहरू
- **प्रमाणीकरण**: आदेशहरू Azure Developer CLI v1.23.x का आधारमा मान्य गरिए

---

### [v3.9.0] - 2026-02-05

#### कार्यशाला पूरा र कागजात गुणस्तर अद्यावधिक
**यस संस्करणले अन्तर्क्रियात्मक कार्यशाला मोड्युलहरू पूरा गर्छ, बिग्रिएका सबै कागजात लिङ्कहरू सच्याउँछ र Microsoft AZD प्रयोग गर्ने AI विकासकर्ताका लागि समग्र सामग्रीको गुणस्तर सुधार गर्छ.**

#### थपियो
- **📝 CONTRIBUTING.md**: नयाँ योगदान दिशानिर्देश कागजातमा समावेश छन्:
  - समस्या रिपोर्ट गर्ने र परिवर्तन प्रस्ताव गर्ने स्पष्ट निर्देशनहरू
  - नयाँ सामग्रीका लागि कागजात मापदण्डहरू
  - कोड उदाहरणका दिशानिर्देश र कमिट सन्देशका परिपाटीहरू
  - समुदायमा सहभागितासम्बन्धी जानकारी

#### पूरा गरियो
- **🎯 कार्यशाला मोड्युल 7 (समापन)**: समापन मोड्युल पूर्ण रूपमा पूरा गरियो, जसमा समावेश छन्:
  - कार्यशालामा हासिल उपलब्धिहरूको विस्तृत सारांश
  - AZD, टेम्प्लेटहरू र Microsoft Foundry समेट्ने मुख्य सिकाइएका अवधारणाहरूको खण्ड
  - सिकाइ यात्रा जारी राख्नका लागि सिफारिसहरू
  - कठिनाइ स्तरसहितका कार्यशाला चुनौती अभ्यासहरू
  - समुदायका प्रतिक्रिया र सहायता लिङ्कहरू

- **📚 कार्यशाला मोड्युल 3 (विश्लेषण)**: सिकाइका उद्देश्यहरू अद्यावधिक गरियो, जसमा समावेश छन्:
  - MCP सर्भरसहित GitHub Copilot सक्रिय गर्ने मार्गदर्शन
  - AZD टेम्प्लेट फोल्डर संरचनाको बुझाइ
  - पूर्वाधार-कोडका रूपमा (Bicep) व्यवस्था ढाँचाहरू
  - प्रयोगात्मक अभ्यासका निर्देशनहरू

- **🔧 कार्यशाला मोड्युल 6 (हटाउने)**: पूरा गरियो, जसमा समावेश छन्:
  - स्रोत सफाइ र लागत व्यवस्थापनका उद्देश्यहरू
  - `azd down` पूर्वाधार सुरक्षित रूपमा हटाउन usage को प्रयोग
  - सफ्ट-डिलिट गरिएका Cognitive Services पुनःप्राप्त गर्ने मार्गदर्शन
  - GitHub Copilot र Azure Portal का लागि अतिरिक्त अन्वेषण सुझावहरू

#### सच्याइयो
- **🔗 बिग्रिएका लिङ्कहरू सच्याइयो**: आन्तरिक कागजातका 15 भन्दा बढी बिग्रिएका लिङ्कहरू समाधान गरियो:
  - `docs/ai-foundry/ai-model-deployment.md`: microsoft-foundry-integration.md का पथहरू सच्याइयो
  - `docs/troubleshooting/ai-troubleshooting.md`: ai-model-deployment.md र production-ai-practices.md का पथहरू सच्याइयो
  - `docs/getting-started/first-project.md`: अस्तित्वमा नभएको cicd-integration.md लाई deployment-guide.md ले प्रतिस्थापन गरियो
  - `examples/retail-scenario.md`: FAQ र समस्या निवारण मार्गदर्शिकाका पथहरू सच्याइयो
  - `examples/container-app/microservices/README.md`: पाठ्यक्रमको मुख्य पृष्ठ र परिनियोजन मार्गदर्शिकाका पथहरू सच्याइयो
  - `resources/faq.md` र `resources/glossary.md`: AI अध्यायका सन्दर्भहरू अद्यावधिक गरियो
  - `course-outline.md`: प्रशिक्षक मार्गदर्शिका र AI कार्यशाला प्रयोगशालाका सन्दर्भहरू सच्याइयो

- **📅 कार्यशालाको स्थिति ब्यानर**: "निर्माणाधीन" बाट सक्रिय कार्यशालाको स्थितिमा अद्यावधिक गरियो, मिति फेब्रुअरी 2026 सहित

- **🔗 कार्यशाला नेभिगेसन**: अस्तित्वमा नभएको lab-1-azd-basics फोल्डरमा जाने कार्यशाला README.md का बिग्रिएका नेभिगेसन लिङ्कहरू सच्याइयो

#### परिवर्तन गरियो
- **कार्यशाला प्रस्तुति**: "निर्माणाधीन" चेतावनी हटाइयो; कार्यशाला अब पूरा भएको र प्रयोगका लागि तयार छ
- **नेभिगेसनको एकरूपता**: सबै कार्यशाला मोड्युलमा मोड्युलहरूबीचको उचित नेभिगेसन सुनिश्चित गरियो
- **सिकाइ मार्गका सन्दर्भहरू**: सही microsoft-foundry पथहरू प्रयोग गर्न अध्यायका पारस्परिक सन्दर्भहरू अद्यावधिक गरियो

#### मान्य गरियो
- ✅ सबै अंग्रेजी Markdown फाइलका आन्तरिक लिङ्कहरू मान्य छन्
- ✅ सिकाइ उद्देश्यसहितका कार्यशाला मोड्युल 0-7 पूरा भएका छन्
- ✅ अध्याय र मोड्युलहरूबीचको नेभिगेसन सही रूपमा काम गर्छ
- ✅ Microsoft AZD प्रयोग गर्ने AI विकासकर्ताका लागि सामग्री उपयुक्त छ
- ✅ सुरुदेखि अन्त्यसम्म नयाँ प्रयोगकर्तामैत्री भाषा र संरचना कायम राखिएको छ
- ✅ CONTRIBUTING.md ले समुदायका योगदानकर्ताहरूलाई स्पष्ट मार्गदर्शन दिन्छ

#### प्राविधिक कार्यान्वयन
- **लिङ्क प्रमाणीकरण**: स्वचालित PowerShell स्क्रिप्टले सबै .md आन्तरिक लिङ्कहरू प्रमाणित गर्‍यो
- **सामग्री परीक्षण**: कार्यशाला पूरा भएको र नयाँ प्रयोगकर्ताका लागि उपयुक्तताको म्यानुअल समीक्षा
- **नेभिगेसन प्रणाली**: अध्याय र मोड्युलका एकरूप नेभिगेसन ढाँचाहरू लागू गरियो

#### टिप्पणीहरू
- **दायरा**: परिवर्तनहरू अंग्रेजी कागजातमा मात्र लागू गरियो
- **अनुवादहरू**: यस संस्करणमा अनुवाद फोल्डरहरू अद्यावधिक गरिएनन् (स्वचालित अनुवाद पछि समक्रमण हुनेछ)
- **कार्यशालाको अवधि**: पूरा कार्यशालाले अब 3-4 घण्टाको प्रयोगात्मक सिकाइ प्रदान गर्छ

---

### [v3.8.0] - 2025-11-19

#### उन्नत कागजात: अनुगमन, सुरक्षा र बहु-एजेन्ट ढाँचाहरू
**यस संस्करणले उत्पादन परिनियोजनका लागि Application Insights एकीकरण, प्रमाणीकरण ढाँचा र बहु-एजेन्ट समन्वयसम्बन्धी व्यापक A-ग्रेड पाठहरू थप्छ.**

#### थपियो
- **📊 Application Insights एकीकरण पाठ**: मा `docs/pre-deployment/application-insights.md`:
  - स्वचालित प्रावधानसहित AZD-केन्द्रित परिनियोजन
  - Application Insights + Log Analytics का लागि पूर्ण Bicep टेम्प्लेटहरू
  - अनुकूल टेलिमेट्रीसहित कार्यरत Python अनुप्रयोगहरू (1,200 भन्दा बढी लाइनहरू)
  - AI/LLM अनुगमनका ढाँचाहरू (Microsoft Foundry Models टोकन/लागत ट्र्याकिङ)
  - 6 वटा Mermaid आरेख (संरचना, वितरित ट्रेसिङ, टेलिमेट्री प्रवाह)
  - 3 वटा प्रयोगात्मक अभ्यास (अलर्ट, ड्यासबोर्ड, AI अनुगमन)
  - Kusto क्वेरीका उदाहरण र लागत अनुकूलन रणनीतिहरू
  - प्रत्यक्ष मेट्रिक्स स्ट्रिमिङ र वास्तविक-समय डिबगिङ
  - उत्पादनका लागि तयार ढाँचासहित 40-50 मिनेटको सिकाइ समय

- **🔐 प्रमाणीकरण र सुरक्षा ढाँचा पाठ**: मा `docs/getting-started/authsecurity.md`:
  - 3 वटा प्रमाणीकरण ढाँचाहरू (जडान स्ट्रिङ, Key Vault, व्यवस्थापित पहिचान)
  - सुरक्षित परिनियोजनका लागि पूर्ण Bicep पूर्वाधार टेम्प्लेटहरू
  - Azure SDK एकीकरणसहित Node.js अनुप्रयोग कोड
  - 3 वटा पूर्ण अभ्यासहरू (व्यवस्थापित पहिचान, प्रयोगकर्ता-नियुक्त पहिचान र Key Vault रोटेसन सक्षम गर्ने)
  - सुरक्षा उत्कृष्ट अभ्यास र RBAC कन्फिगरेसनहरू
  - समस्या निवारण मार्गदर्शिका र लागत विश्लेषण
  - उत्पादनका लागि तयार पासवर्डरहित प्रमाणीकरण ढाँचाहरू

- **🤖 बहु-एजेन्ट समन्वय ढाँचा पाठ**: मा `docs/pre-deployment/coordination-patterns.md`:
  - 5 वटा समन्वय ढाँचाहरू (क्रमिक, समानान्तर, पदानुक्रमित, घटना-सञ्चालित, सहमति)
  - पूर्ण अर्केस्ट्रेटर सेवा कार्यान्वयन (Python/Flask, 1,500 भन्दा बढी लाइनहरू)
  - 3 वटा विशेषीकृत एजेन्ट कार्यान्वयनहरू (अनुसन्धानकर्ता, लेखक, सम्पादक)
  - सन्देश लामबद्ध गर्न Service Bus एकीकरण
  - वितरित प्रणालीका लागि Cosmos DB अवस्था व्यवस्थापन
  - एजेन्ट अन्तरक्रिया देखाउने 6 वटा Mermaid आरेख
  - 3 वटा उन्नत अभ्यासहरू (समयसीमा व्यवस्थापन, पुनःप्रयास तर्क, सर्किट ब्रेकर)
  - लागत विवरण ($240-565/महिना) अनुकूलन रणनीतिसहित
  - अनुगमनका लागि Application Insights एकीकरण

#### सुधारिएको
- **पूर्व-परिनियोजन अध्याय**: अब व्यापक अनुगमन र समन्वय ढाँचाहरू समावेश छन्
- **सुरु गर्ने अध्याय**: व्यावसायिक प्रमाणीकरण ढाँचाहरूसहित सुधारिएको
- **उत्पादन तयारी**: सुरक्षादेखि अवलोकनीयतासम्मको पूर्ण समेटाइ
- **पाठ्यक्रमको रूपरेखा**: अध्याय 3 र 6 का नयाँ पाठहरू उल्लेख गर्न अद्यावधिक गरियो

#### परिवर्तन गरियो
- **सिकाइको क्रम**: पाठ्यक्रमभरि सुरक्षा र अनुगमनको अझ राम्रो एकीकरण
- **कागजातको गुणस्तर**: एकरूप A-ग्रेड मापदण्डहरू (95-97%) नयाँ पाठहरूमा
- **उत्पादन ढाँचाहरू**: व्यावसायिक परिनियोजनका लागि सुरुदेखि अन्त्यसम्मको पूर्ण समेटाइ

#### सुधार गरियो
- **विकासकर्ता अनुभव**: विकासदेखि उत्पादन अनुगमनसम्मको स्पष्ट मार्ग
- **सुरक्षा मापदण्डहरू**: प्रमाणीकरण र गोप्य जानकारी व्यवस्थापनका व्यावसायिक ढाँचाहरू
- **अवलोकनीयता**: AZD सहितको पूर्ण Application Insights एकीकरण
- **AI कार्यभारहरू**: Microsoft Foundry Models र बहु-एजेन्ट प्रणालीका लागि विशेष अनुगमन

#### मान्य गरियो
- ✅ सबै पाठमा पूर्ण रूपमा कार्यरत कोड समावेश छ (कोडका टुक्राहरू मात्र होइन)
- ✅ दृश्यात्मक सिकाइका लागि Mermaid आरेखहरू (3 पाठमा जम्मा 19 वटा)
- ✅ प्रमाणीकरण चरणसहितका प्रयोगात्मक अभ्यासहरू (जम्मा 9 वटा)
- ✅ उत्पादनका लागि तयार Bicep टेम्प्लेटहरू मार्फत परिनियोजन गर्न सकिन्छ `azd up`
- ✅ लागत विश्लेषण र अनुकूलन रणनीतिहरू
- ✅ समस्या निवारण मार्गदर्शिका र उत्कृष्ट अभ्यासहरू
- ✅ प्रमाणीकरण आदेशसहितका ज्ञान जाँच बिन्दुहरू

#### कागजात ग्रेडिङका नतिजाहरू
- **docs/pre-deployment/application-insights.md**: - व्यापक अनुगमन मार्गदर्शिका
- **docs/getting-started/authsecurity.md**: - व्यावसायिक सुरक्षा ढाँचाहरू
- **docs/pre-deployment/coordination-patterns.md**: - उन्नत बहु-एजेन्ट संरचनाहरू
- **समग्र नयाँ सामग्री**: - एकरूप उच्च-गुणस्तरका मापदण्डहरू

#### प्राविधिक कार्यान्वयन
- **Application Insights**: Log Analytics + अनुकूल टेलिमेट्री + वितरित ट्रेसिङ
- **प्रमाणीकरण**: Managed Identity + Key Vault + RBAC ढाँचाहरू
- **बहु-एजेन्ट**: Service Bus + Cosmos DB + Container Apps + अर्डेस्ट्रेसन
- **अनुगमन**: प्रत्यक्ष मेट्रिक्स + Kusto क्वेरीहरू + अलर्टहरू + ड्यासबोर्डहरू
- **लागत व्यवस्थापन**: नमुना छनोट रणनीतिहरू, अवधारण नीतिहरू, बजेट नियन्त्रणहरू

### [v3.7.0] - 2025-11-19

#### कागजातको गुणस्तर सुधार र नयाँ Microsoft Foundry Models उदाहरण
**यस संस्करणले भण्डारभरिका कागजातको गुणस्तर सुधार गर्छ र gpt-4.1 च्याट इन्टरफेससहित Microsoft Foundry Models परिनियोजनको पूर्ण उदाहरण थप्छ.**

#### थपियो
- **🤖 Microsoft Foundry Models च्याट उदाहरण**: यहाँ कार्यान्वयनसहितको पूर्ण gpt-4.1 परिनियोजन `examples/azure-openai-chat/`:
  - Microsoft Foundry Models को पूर्ण पूर्वाधार (gpt-4.1 मोडेल परिनियोजन)
  - कुराकानीको इतिहाससहितको Python कमान्ड-लाइन च्याट इन्टरफेस
  - API कुञ्जी सुरक्षित रूपमा भण्डारण गर्न Key Vault एकीकरण
  - टोकन प्रयोग अनुगमन र लागत अनुमान
  - दर सीमा र त्रुटि व्यवस्थापन
  - ३५–४५ मिनेटको परिनियोजन मार्गदर्शिकासहितको विस्तृत README
  - उत्पादनका लागि तयार ११ फाइलहरू (Bicep टेम्प्लेटहरू, Python एप, कन्फिगरेसन)
- **📚 कागजातसम्बन्धी अभ्यासहरू**: कन्फिगरेसन मार्गदर्शिकामा हातैले गर्ने अभ्यासहरू थपिए:
  - अभ्यास १: बहु-वातावरण कन्फिगरेसन (१५ मिनेट)
  - अभ्यास २: गोप्य जानकारी व्यवस्थापन अभ्यास (१० मिनेट)
  - स्पष्ट सफलताका मापदण्ड र प्रमाणीकरणका चरणहरू
- **✅ परिनियोजन प्रमाणीकरण**: परिनियोजन मार्गदर्शिकामा प्रमाणीकरण खण्ड थपियो:
  - स्वास्थ्य जाँचका प्रक्रिया
  - सफलताका मापदण्डहरूको जाँचसूची
  - सबै परिनियोजन कमान्डका अपेक्षित नतिजाहरू
  - समस्या निवारणको द्रुत सन्दर्भ

#### सुधारियो
- **उदाहरणहरू/README.md**: A-ग्रेड गुणस्तरमा अद्यावधिक गरियो (93%):
  - azure-openai-chat सबै सान्दर्भिक खण्डहरूमा थपियो
  - स्थानीय उदाहरणहरूको सङ्ख्या ३ बाट ४ मा अद्यावधिक गरियो
  - AI एप्लिकेसन उदाहरणहरू तालिकामा थपियो
  - मध्यम तहका प्रयोगकर्ताका लागि द्रुत सुरुवातमा समावेश गरियो
  - Microsoft Foundry Templates खण्डमा थपियो
  - तुलना म्याट्रिक्स र प्रविधि खोज खण्डहरू अद्यावधिक गरियो
- **कागजातको गुणस्तर**: B+ सुधार गरी (87%) → A- बनाइयो (92%) docs फोल्डरभरि:
  - महत्त्वपूर्ण कमान्ड उदाहरणहरूमा अपेक्षित नतिजाहरू थपिए
  - कन्फिगरेसन परिवर्तनका प्रमाणीकरण चरणहरू समावेश गरिए
  - व्यावहारिक अभ्यासहरूसहित हातैले सिक्ने अनुभव सुधारियो

#### परिवर्तन गरियो
- **सिकाइको क्रम**: मध्यम तहका सिक्नेहरूका लागि AI उदाहरणहरूको राम्रो एकीकरण
- **कागजातको संरचना**: स्पष्ट नतिजासहित अझ बढी उपयोगी अभ्यासहरू
- **प्रमाणीकरण प्रक्रिया**: मुख्य कार्यप्रवाहहरूमा स्पष्ट सफलताका मापदण्डहरू थपिए

#### सुधारियो
- **विकासकर्ताको अनुभव**: Microsoft Foundry Models परिनियोजन अब ३५–४५ मिनेटमा पूरा हुन्छ (जटिल विकल्पहरूका लागि लाग्ने ६०–९० मिनेटको तुलनामा)
- **लागत पारदर्शिता**: स्पष्ट लागत अनुमानहरू ($50-200/महिना) Microsoft Foundry Models उदाहरणका लागि
- **सिकाइ मार्ग**: AI विकासकर्ताहरूका लागि azure-openai-chat बाट सुरु गर्ने स्पष्ट अवसर
- **कागजातका मापदण्डहरू**: एकरूप अपेक्षित नतिजा र प्रमाणीकरणका चरणहरू

#### प्रमाणीकरण गरियो
- ✅ Microsoft Foundry Models उदाहरण पूर्ण रूपमा कार्यशील छ, यसका साथ `azd up`
- ✅ कार्यान्वयनका सबै ११ फाइलहरूको सिन्ट्याक्स सही छ
- ✅ README का निर्देशनहरू वास्तविक परिनियोजन अनुभवसँग मेल खान्छन्
- ✅ कागजातका लिङ्कहरू ८ भन्दा बढी स्थानमा अद्यावधिक गरिए
- ✅ उदाहरणहरूको सूचीमा ४ स्थानीय उदाहरण सही रूपमा देखाइएका छन्
- ✅ तालिकाहरूमा दोहोरिएका बाह्य लिङ्कहरू छैनन्
- ✅ सबै नेभिगेसन सन्दर्भहरू सही छन्

#### प्राविधिक कार्यान्वयन
- **Microsoft Foundry Models संरचना**: gpt-4.1 + Key Vault + Container Apps ढाँचा
- **सुरक्षा**: Managed Identity का लागि तयार, गोप्य जानकारी Key Vault मा
- **अनुगमन**: Application Insights एकीकरण
- **लागत व्यवस्थापन**: टोकन अनुगमन र प्रयोगको अनुकूलन
- **परिनियोजन**: एकल `azd up` पूर्ण सेटअपका लागि कमान्ड

### [v3.6.0] - 2025-11-19

#### मुख्य अद्यावधिक: Container App परिनियोजनका उदाहरणहरू
**यस संस्करणले Azure Developer CLI प्रयोग गरी कन्टेनर एप्लिकेसन परिनियोजनका विस्तृत, उत्पादनका लागि तयार उदाहरणहरू प्रस्तुत गर्छ (AZD)सहित, पूर्ण कागजात र सिकाइ मार्गमा एकीकरणसहित.**

#### थपियो
- **🚀 Container App उदाहरणहरू**: नयाँ स्थानीय उदाहरणहरू यहाँ छन् `examples/container-app/`:
  - [मुख्य मार्गदर्शिका](examples/container-app/README.md): कन्टेनरमा आधारित परिनियोजन, द्रुत सुरुवात, उत्पादन र उन्नत ढाँचाहरूको पूर्ण अवलोकन
  - [सरल Flask API](../../examples/container-app/simple-flask-api): शून्यमा स्केल हुने, स्वास्थ्य जाँच, अनुगमन र समस्या निवारणसहितको सुरुआती प्रयोगकर्तामैत्री REST API
  - [माइक्रोसर्भिस संरचना](../../examples/container-app/microservices): उत्पादनका लागि तयार बहु-सेवा परिनियोजन (API Gateway, Product, Order, User, Notification), असङ्क्रोनस सन्देश आदानप्रदान, Service Bus, Cosmos DB, Azure SQL, वितरित ट्रेसिङ, ब्लु-ग्रीन/क्यानरी परिनियोजन
- **उत्तम अभ्यासहरू**: कन्टेनरमा आधारित कार्यभारका लागि सुरक्षा, अनुगमन, लागत अनुकूलन र CI/CD मार्गदर्शन
- **कोडका नमुनाहरू**: पूर्ण `azure.yaml`, Bicep टेम्प्लेटहरू र बहुभाषिक सेवा कार्यान्वयनहरू (Python, Node.js, C#, Go)
- **परीक्षण र समस्या निवारण**: सुरुदेखि अन्त्यसम्मका परीक्षण परिदृश्यहरू, अनुगमन कमान्डहरू, समस्या निवारण मार्गदर्शन

#### परिवर्तन गरियो
- **README.md**: नयाँ कन्टेनर एप उदाहरणहरूलाई “स्थानीय उदाहरणहरू - कन्टेनर एप्लिकेसनहरू” अन्तर्गत देखाउन र तिनमा लिङ्क गर्न अद्यावधिक गरियो
- **उदाहरणहरू/README.md**: कन्टेनर एप उदाहरणहरू देखाउन, तुलना म्याट्रिक्सका प्रविष्टिहरू थप्न र प्रविधि/संरचनासम्बन्धी सन्दर्भहरू अद्यावधिक गर्न परिमार्जन गरियो
- **पाठ्यक्रम रूपरेखा र अध्ययन मार्गदर्शिका**: सान्दर्भिक अध्यायहरूमा नयाँ कन्टेनर एप उदाहरणहरू र परिनियोजन ढाँचाहरू उल्लेख गर्न अद्यावधिक गरियो

#### प्रमाणीकरण गरियो
- ✅ सबै नयाँ उदाहरणहरू परिनियोजन गर्न सकिन्छ र तिनले `azd up` उत्तम अभ्यासहरू पालना गर्छन्
- ✅ कागजातका परस्पर लिङ्क र नेभिगेसन अद्यावधिक गरिए
- ✅ उदाहरणहरूले सुरुआतीदेखि उन्नत अवस्थासम्मका परिदृश्य समेट्छन्, उत्पादनका लागि तयार माइक्रोसर्भिससमेत

#### टिप्पणीहरू
- **दायरा**: अङ्ग्रेजी कागजात र उदाहरणहरू मात्र
- **अर्का चरणहरू**: भविष्यका संस्करणहरूमा थप उन्नत कन्टेनर ढाँचा र CI/CD स्वचालन समावेश गर्ने

### [v3.5.0] - 2025-11-19

#### उत्पादनको पुनर्ब्रान्डिङ: Microsoft Foundry
**यस संस्करणमा Microsoft को आधिकारिक पुनर्ब्रान्डिङअनुसार सबै अङ्ग्रेजी कागजातमा “Microsoft Foundry” बाट “Microsoft Foundry” मा उत्पादनको नाम व्यापक रूपमा परिवर्तन गरिएको छ.**

#### परिवर्तन गरियो
- **🔄 उत्पादनको नाम अद्यावधिक**: “Microsoft Foundry” बाट “Microsoft Foundry” मा पूर्ण पुनर्ब्रान्डिङ
  - अङ्ग्रेजी कागजातभरिका सबै उल्लेखहरू अद्यावधिक गरिए, यस `docs/` फोल्डरमा
  - फोल्डरको नाम परिवर्तन गरियो: `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - फाइलको नाम परिवर्तन गरियो: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - कुल: ७ कागजात फाइलमा सामग्रीका २३ सन्दर्भहरू अद्यावधिक गरिए

- **📁 फोल्डर संरचनामा परिवर्तन**:
  - `docs/ai-foundry/` को नाम परिवर्तन गरी `docs/microsoft-foundry/`
  - नयाँ फोल्डर संरचनाअनुसार सबै परस्पर सन्दर्भहरू अद्यावधिक गरिए
  - सबै कागजातमा नेभिगेसन लिङ्कहरू जाँच गरिए

- **📄 फाइलको नाम परिवर्तन**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - नयाँ फाइल नामअनुसार सबै आन्तरिक लिङ्कहरू अद्यावधिक गरिए

#### अद्यावधिक गरिएका फाइलहरू
- **अध्यायसम्बन्धी कागजात** (७ फाइलहरू):
  - `docs/microsoft-foundry/ai-model-deployment.md` - नेभिगेसन लिङ्कका ३ अद्यावधिकहरू
  - `docs/microsoft-foundry/ai-workshop-lab.md` - उत्पादनको नामका ४ उल्लेखहरू अद्यावधिक गरिए
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - पहिलेका अद्यावधिकहरूदेखि नै Microsoft Foundry प्रयोग भइरहेको (भएको)
  - `docs/microsoft-foundry/production-ai-practices.md` - ३ उल्लेखहरू अद्यावधिक गरिए (अवलोकन, समुदायको प्रतिक्रिया, कागजात)
  - `docs/getting-started/azd-basics.md` - परस्पर सन्दर्भका ४ लिङ्कहरू अद्यावधिक गरिए
  - `docs/getting-started/first-project.md` - अध्यायका २ नेभिगेसन लिङ्कहरू अद्यावधिक गरिए
  - `docs/getting-started/installation.md` - अर्को अध्यायका २ लिङ्कहरू अद्यावधिक गरिए
  - `docs/troubleshooting/ai-troubleshooting.md` - ३ उल्लेखहरू अद्यावधिक गरिए (नेभिगेसन, Discord समुदाय)
  - `docs/troubleshooting/common-issues.md` - १ नेभिगेसन लिङ्क अद्यावधिक गरियो
  - `docs/troubleshooting/debugging.md` - १ नेभिगेसन लिङ्क अद्यावधिक गरियो

- **पाठ्यक्रम संरचनाका फाइलहरू** (२ फाइलहरू):
  - `README.md` - १७ उल्लेखहरू अद्यावधिक गरिए (पाठ्यक्रमको अवलोकन, अध्यायका शीर्षकहरू, टेम्प्लेट खण्ड, समुदायका अन्तर्दृष्टिहरू)
  - `course-outline.md` - १४ उल्लेखहरू अद्यावधिक गरिए (अवलोकन, सिकाइका उद्देश्यहरू, अध्यायका स्रोतहरू)

#### प्रमाणीकरण गरियो
- ✅ अङ्ग्रेजी कागजातमा “ai-foundry” फोल्डर-पथको कुनै बाँकी उल्लेख छैन
- ✅ अङ्ग्रेजी कागजातमा “Microsoft Foundry” उत्पादन नामको कुनै बाँकी उल्लेख छैन
- ✅ नयाँ फोल्डर संरचनासहित सबै नेभिगेसन लिङ्कहरू कार्यशील छन्
- ✅ फाइल र फोल्डरका नाम सफलतापूर्वक परिवर्तन गरिए
- ✅ अध्यायहरूबीचका परस्पर सन्दर्भहरू जाँच गरिए

#### टिप्पणीहरू
- **दायरा**: परिवर्तनहरू यस फोल्डरको अङ्ग्रेजी कागजातमा मात्र लागू गरिए `docs/` फोल्डरमा मात्र
- **अनुवादहरू**: अनुवादका फोल्डरहरू (`translations/`) यस संस्करणमा अद्यावधिक गरिएनन्
- **कार्यशाला**: कार्यशालाका सामग्रीहरू (`workshop/`) यस संस्करणमा अद्यावधिक गरिएनन्
- **उदाहरणहरू**: उदाहरणका फाइलहरूमा अझै पुरानो नामकरण हुन सक्छ (भविष्यको अद्यावधिकमा सम्बोधन गरिनेछ)
- **बाह्य लिङ्कहरू**: बाह्य URL र GitHub भण्डारका सन्दर्भहरू परिवर्तन गरिएका छैनन्

#### योगदानकर्ताहरूका लागि स्थानान्तरण मार्गदर्शिका
यदि तपाईंसँग पुरानो संरचनालाई सन्दर्भ गर्ने स्थानीय शाखा वा कागजात छन् भने:
1. फोल्डरका सन्दर्भहरू अद्यावधिक गर्नुहोस्: `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. फाइलका सन्दर्भहरू अद्यावधिक गर्नुहोस्: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. उत्पादनको नाम बदल्नुहोस्: “Microsoft Foundry” → “Microsoft Foundry”
4. सबै आन्तरिक कागजात लिङ्कहरू अझै काम गर्छन् भनी जाँच गर्नुहोस्

---

### [v3.4.0] - 2025-10-24

#### पूर्वाधार पूर्वावलोकन र प्रमाणीकरणमा सुधारहरू
**यस संस्करणले Azure Developer CLI को नयाँ पूर्वावलोकन सुविधाका लागि व्यापक समर्थन थप्छ र कार्यशालाको प्रयोगकर्ता अनुभव सुधार्छ.**

#### थपियो
- **🧪 azd provision --preview सुविधाको कागजात**: नयाँ पूर्वाधार पूर्वावलोकन क्षमताको विस्तृत विवरण
  - चीटसिटमा कमान्ड सन्दर्भ र प्रयोगका उदाहरणहरू
  - प्रावधान मार्गदर्शिकामा प्रयोगका अवस्था र फाइदासहित विस्तृत एकीकरण
  - सुरक्षित परिनियोजन प्रमाणीकरणका लागि पूर्व-जाँच एकीकरण
  - सुरक्षालाई प्राथमिकता दिने परिनियोजन अभ्याससहित सुरु गर्ने मार्गदर्शिका अद्यावधिक गरियो
- **🚧 कार्यशालाको स्थिति ब्यानर**: कार्यशालाको विकास स्थिति जनाउने व्यावसायिक HTML ब्यानर
  - प्रयोगकर्तालाई स्पष्ट जानकारी दिन निर्माणसम्बन्धी सङ्केतसहितको ग्रेडियन्ट डिजाइन
  - पारदर्शिताका लागि पछिल्लो अद्यावधिकको समय-मुद्रा
  - सबै प्रकारका उपकरणका लागि मोबाइलमैत्री डिजाइन

#### सुधारियो
- **पूर्वाधार सुरक्षा**: परिनियोजनसम्बन्धी कागजातभरि पूर्वावलोकन सुविधा एकीकृत गरियो
- **परिनियोजनपूर्व प्रमाणीकरण**: स्वचालित स्क्रिप्टहरूमा अब पूर्वाधार पूर्वावलोकन परीक्षण समावेश छन्
- **विकासकर्ताको कार्यप्रवाह**: उत्तम अभ्यासका रूपमा पूर्वावलोकन समावेश गर्न कमान्ड क्रमहरू अद्यावधिक गरिए
- **कार्यशालाको अनुभव**: सामग्रीको विकास स्थितिबारे प्रयोगकर्ताका अपेक्षाहरू स्पष्ट पारिए

#### परिवर्तन गरियो
- **परिनियोजनका उत्तम अभ्यासहरू**: पहिले पूर्वावलोकन गर्ने कार्यप्रवाह अब सिफारिस गरिएको तरिका हो
- **कागजातको प्रवाह**: सिकाइ प्रक्रियामा पूर्वाधार प्रमाणीकरणलाई अगाडि सारियो
- **कार्यशालाको प्रस्तुति**: विकासको स्पष्ट समयरेखासहित व्यावसायिक स्थिति जानकारी

#### सुधारियो
- **सुरक्षालाई प्राथमिकता दिने दृष्टिकोण**: अब परिनियोजनअघि पूर्वाधार परिवर्तनहरू प्रमाणीकरण गर्न सकिन्छ
- **टोली सहकार्य**: समीक्षा र स्वीकृतिका लागि पूर्वावलोकनका नतिजा साझा गर्न सकिन्छ
- **लागतबारे सचेतना**: प्रावधान गर्नुअघि स्रोतहरूको लागतबारे अझ राम्रो बुझाइ
- **जोखिम न्यूनीकरण**: अग्रिम प्रमाणीकरणमार्फत परिनियोजन विफलता घटाइयो

#### प्राविधिक कार्यान्वयन
- **बहु-कागजात एकीकरण**: ४ मुख्य फाइलमा पूर्वावलोकन सुविधाको कागजात राखियो
- **कमान्ड ढाँचाहरू**: कागजातभरि एकरूप सिन्ट्याक्स र उदाहरणहरू
- **उत्तम अभ्यासको एकीकरण**: प्रमाणीकरण कार्यप्रवाह र स्क्रिप्टहरूमा पूर्वावलोकन समावेश
- **दृश्य सङ्केतहरू**: सजिलै फेला पार्न स्पष्ट रूपमा NEW सुविधा चिन्हित

#### कार्यशालाको पूर्वाधार
- **स्थिति जानकारी**: ग्रेडियन्ट शैलीसहितको व्यावसायिक HTML ब्यानर
- **प्रयोगकर्ता अनुभव**: विकासको स्पष्ट स्थितिले अन्योल रोक्छ
- **व्यावसायिक प्रस्तुति**: अपेक्षाहरू स्पष्ट पार्दै भण्डारको विश्वसनीयता कायम राख्छ
- **समयरेखाको पारदर्शिता**: जवाफदेहिताका लागि पछिल्लो अद्यावधिक: अक्टोबर २०२५

### [v3.3.0] - 2025-09-24

#### सुधारिएका कार्यशाला सामग्री र अन्तरक्रियात्मक सिकाइ अनुभव
**यस संस्करणले ब्राउजरमा चल्ने अन्तरक्रियात्मक मार्गदर्शिका र व्यवस्थित सिकाइ मार्गसहित विस्तृत कार्यशाला सामग्री प्रस्तुत गर्छ.**

#### थपियो
- **🎥 अन्तरक्रियात्मक कार्यशाला मार्गदर्शिका**: MkDocs पूर्वावलोकन क्षमतासहितको ब्राउजरमा आधारित कार्यशाला अनुभव
- **📝 व्यवस्थित कार्यशाला निर्देशनहरू**: खोजदेखि अनुकूलनसम्मका ७ चरणको निर्देशित सिकाइ मार्ग
  - 0-परिचय: कार्यशालाको अवलोकन र सेटअप
  - 1-AI-टेम्प्लेट-छान्नुहोस्: टेम्प्लेट खोज्ने र छनोट गर्ने प्रक्रिया
  - 2-AI-टेम्प्लेट-प्रमाणीकरण-गर्नुहोस्: परिनियोजन र प्रमाणीकरणका प्रक्रिया
  - 3-AI-टेम्प्लेट-विश्लेषण-गर्नुहोस्: टेम्प्लेटको संरचना बुझ्ने
  - 4-AI-टेम्प्लेट-कन्फिगर-गर्नुहोस्: कन्फिगरेसन र अनुकूलन
  - 5-AI-टेम्प्लेट-अनुकूलन-गर्नुहोस्: उन्नत परिमार्जन र पुनरावृत्ति
  - 6-पूर्वाधार-हटाउनुहोस्: सफाइ र स्रोत व्यवस्थापन
  - 7-समापन: सारांश र आगामी चरणहरू
- **🛠️ कार्यशाला उपकरणहरू**: सिकाइ अनुभव सुधार्न Material थिमसहितको MkDocs कन्फिगरेसन
- **🎯 हातैले सिक्ने मार्ग**: ३ चरणको पद्धति (खोज → परिनियोजन → अनुकूलन)
- **📱 GitHub Codespaces एकीकरण**: विकास वातावरणको सहज सेटअप

#### सुधारियो
- **AI कार्यशाला प्रयोगशाला**: विस्तृत २–३ घण्टाको व्यवस्थित सिकाइ अनुभवसहित विस्तार गरियो
- **कार्यशालाका कागजातहरू**: नेभिगेसन र दृश्य सहायक सामग्रीसहितको व्यावसायिक प्रस्तुति
- **सिकाइको क्रम**: टेम्प्लेट छनोटदेखि उत्पादन परिनियोजनसम्मका स्पष्ट चरणबद्ध निर्देशनहरू
- **विकासकर्ताको अनुभव**: विकास कार्यप्रवाहलाई सरल बनाउने एकीकृत उपकरणहरू

#### सुधारियो
- **पहुँचयोग्यता**: खोज, प्रतिलिपि गर्ने सुविधा र थिम परिवर्तन विकल्पसहितको ब्राउजरमा आधारित इन्टरफेस
- **आफ्नै गतिमा सिकाइ**: फरक सिकाइ गतिलाई मिल्ने लचिलो कार्यशाला संरचना
- **व्यावहारिक प्रयोग**: वास्तविक संसारका AI टेम्प्लेट परिनियोजन परिदृश्यहरू
- **समुदाय एकीकरण**: कार्यशालाको सहयोग र सहकार्यासाठी Discord एकीकरण

#### कार्यशालाका सुविधाहरू
- **अन्तर्निर्मित खोज**: कुञ्जीशब्द र पाठ छिटो फेला पार्ने सुविधा
- **कोड ब्लकहरू प्रतिलिपि गर्नुहोस्**: सबै कोड उदाहरणहरूमा होभर गर्दा प्रतिलिपि गर्ने सुविधा
- **थिम टगल**: गाढा/विभिन्न प्राथमिकताका लागि हल्का मोडको समर्थन
- **दृश्य सामग्रीहरू**: अझ राम्रो बुझाइका लागि स्क्रिनसट र रेखाचित्रहरू
- **सहायता एकीकरण**: समुदायको सहयोगका लागि Discord मा सिधा पहुँच

### [v3.2.0] - 2025-09-17

#### मुख्य नेभिगेसन पुनर्संरचना र अध्यायमा आधारित सिकाइ प्रणाली
**यस संस्करणले सम्पूर्ण रिपोजिटरीमा सुधारिएको नेभिगेसनसहित अध्यायमा आधारित विस्तृत सिकाइ संरचना प्रस्तुत गर्छ.**

#### थपियो
- **📚 अध्यायमा आधारित सिकाइ प्रणाली**: सम्पूर्ण पाठ्यक्रमलाई क्रमिक रूपमा अघि बढ्ने ८ वटा सिकाइ अध्यायमा पुनर्संरचना गरियो
  - अध्याय १: आधार र द्रुत सुरुवात (⭐ - ३०–४५ मिनेट)
  - अध्याय २: AI-प्रथम विकास (⭐⭐ - १–२ घण्टा)
  - अध्याय ३: कन्फिगरेसन र प्रमाणीकरण (⭐⭐ - ४५–६० मिनेट)
  - अध्याय ४: कोडका रूपमा पूर्वाधार र परिनियोजन (⭐⭐⭐ - १–१.५ घण्टा)
  - अध्याय ५: बहु-एजेन्ट AI समाधानहरू (⭐⭐⭐⭐ - २–३ घण्टा)
  - अध्याय ६: परिनियोजनपूर्व प्रमाणीकरण र योजना (⭐⭐ - १ घण्टा)
  - अध्याय ७: समस्या निवारण र डिबगिङ (⭐⭐ - १–१.५ घण्टा)
  - अध्याय ८: उत्पादन र उद्यम प्रतिरूपहरू (⭐⭐⭐⭐ - २–३ घण्टा)
- **📚 व्यापक नेभिगेसन प्रणाली**: सबै दस्तावेजमा एकरूप नेभिगेसन हेडर र फुटरहरू
- **🎯 प्रगति अनुगमन**: पाठ्यक्रम पूरा गर्ने जाँचसूची र सिकाइ प्रमाणीकरण प्रणाली
- **🗺सिकाइ मार्गदर्शन**: विभिन्न अनुभव स्तर र लक्ष्यका लागि स्पष्ट प्रवेश बिन्दुहरू
- **🔗 परस्पर सन्दर्भ नेभिगेसन**: सम्बन्धित अध्याय र पूर्वापेक्षाहरू स्पष्ट रूपमा जोडिएका छन्

#### सुधार गरियो
- **README संरचना**: अध्यायमा आधारित व्यवस्थित सिकाइ प्लेटफर्मका रूपमा रूपान्तरण गरियो
- **दस्तावेज नेभिगेसन**: अब प्रत्येक पृष्ठमा अध्यायको सन्दर्भ र प्रगति मार्गदर्शन समावेश छ
- **टेम्प्लेट संगठन**: उदाहरण र टेम्प्लेटहरू उपयुक्त सिकाइ अध्यायहरूसँग नक्साङ्कन गरियो
- **स्रोत एकीकरण**: छिटो सन्दर्भ सामग्री, FAQ र अध्ययन मार्गदर्शिकाहरू सान्दर्भिक अध्यायहरूसँग जोडिए
- **कार्यशाला एकीकरण**: व्यावहारिक प्रयोगशालाहरूलाई विभिन्न अध्यायका सिकाइ उद्देश्यहरूसँग नक्साङ्कन गरियो

#### परिवर्तन गरियो
- **सिकाइ प्रगति**: रेखीय दस्तावेजबाट लचिलो, अध्यायमा आधारित सिकाइमा रूपान्तरण गरियो
- **कन्फिगरेसनको स्थान**: सिकाइको क्रम अझ राम्रो बनाउन कन्फिगरेसन मार्गदर्शिकालाई अध्याय ३ मा सारियो
- **AI सामग्री एकीकरण**: सिकाइ यात्राभर AI-विशिष्ट सामग्रीलाई अझ राम्रोसँग एकीकृत गरियो
- **उत्पादनसम्बन्धी सामग्री**: उन्नत प्रतिरूपहरूलाई उद्यमस्तरका सिक्नेहरूका लागि अध्याय ८ मा एकत्रित गरियो

#### सुधार गरियो
- **प्रयोगकर्ता अनुभव**: स्पष्ट नेभिगेसन ब्रेडक्रम्ब र अध्याय प्रगति सूचकहरू
- **पहुँचयोग्यता**: पाठ्यक्रममा सजिलै अघि बढ्न एकरूप नेभिगेसन प्रतिरूपहरू
- **व्यावसायिक प्रस्तुति**: शैक्षिक र कर्पोरेट तालिमका लागि उपयुक्त विश्वविद्यालय-शैलीको पाठ्यक्रम संरचना
- **सिकाइ दक्षता**: सुधारिएको संगठनमार्फत सान्दर्भिक सामग्री खोज्ने समय घटाइयो

#### प्राविधिक कार्यान्वयन
- **नेभिगेसन हेडरहरू**: ४० भन्दा बढी दस्तावेज फाइलहरूमा मानकीकृत अध्याय नेभिगेसन
- **फुटर नेभिगेसन**: एकरूप प्रगति मार्गदर्शन र अध्याय पूरा भएको सूचकहरू
- **परस्पर लिङ्कहरू**: सम्बन्धित अवधारणाहरू जोड्ने व्यापक आन्तरिक लिङ्क प्रणाली
- **अध्याय नक्साङ्कन**: टेम्प्लेट र उदाहरणहरू सिकाइ उद्देश्यहरूसँग स्पष्ट रूपमा जोडिएका छन्

#### अध्ययन मार्गदर्शिका सुधार
- **📚 व्यापक सिकाइ उद्देश्यहरू**: ८-अध्याय प्रणालीसँग मेल खाने गरी अध्ययन मार्गदर्शिका पुनर्संरचना गरियो
- **🎯 अध्यायमा आधारित मूल्याङ्कन**: प्रत्येक अध्यायमा विशिष्ट सिकाइ उद्देश्य र व्यावहारिक अभ्यासहरू समावेश छन्
- **📋 प्रगति अनुगमन**: मापनयोग्य नतिजा र पूरा गर्ने जाँचसूचीसहितको साप्ताहिक सिकाइ तालिका
- **❓ मूल्याङ्कनका प्रश्नहरू**: व्यावसायिक नतिजासहित प्रत्येक अध्यायका लागि ज्ञान प्रमाणीकरण प्रश्नहरू
- **🛠व्यावहारिक अभ्यासहरू**: वास्तविक परिनियोजन परिदृश्य र समस्या निवारणसहितका व्यावहारिक गतिविधिहरू
- **📊 सीप प्रगति**: करियर विकासमा केन्द्रित, आधारभूत अवधारणादेखि उद्यम प्रतिरूपसम्मको स्पष्ट प्रगति
- **🎓 प्रमाणीकरण संरचना**: व्यावसायिक विकासका नतिजा र समुदायबाट पहिचान पाउने प्रणाली
- **⏱समयरेखा व्यवस्थापन**: महत्त्वपूर्ण चरण प्रमाणीकरणसहितको संरचित १०-हप्ते सिकाइ योजना

### [v3.1.0] - 2025-09-17

#### उन्नत बहु-एजेन्ट AI समाधानहरू
**यस संस्करणले एजेन्टको नामकरण र दस्तावेजलाई अझ राम्रो बनाएर बहु-एजेन्ट खुद्रा समाधान सुधार गर्छ.**

#### परिवर्तन गरियो
- **बहु-एजेन्टसम्बन्धी शब्दावली**: स्पष्ट बुझाइका लागि खुद्रा बहु-एजेन्ट समाधानभरि “Cora agent” लाई “Customer agent” ले प्रतिस्थापन गरियो
- **एजेन्ट संरचना**: एकरूप “Customer agent” नाम प्रयोग गर्न सबै दस्तावेज, ARM टेम्प्लेट र कोड उदाहरणहरू अद्यावधिक गरियो
- **कन्फिगरेसन उदाहरणहरू**: अद्यावधिक नामकरण परम्परासहित एजेन्ट कन्फिगरेसनका प्रतिरूपहरू आधुनिक बनाइयो
- **दस्तावेजको एकरूपता**: सबै सन्दर्भमा व्यावसायिक र वर्णनात्मक एजेन्ट नाम प्रयोग भएको सुनिश्चित गरियो

#### सुधार गरियो
- **ARM टेम्प्लेट प्याकेज**: Customer agent सन्दर्भहरू समावेश गर्न retail-multiagent-arm-template अद्यावधिक गरियो
- **संरचना रेखाचित्रहरू**: अद्यावधिक एजेन्ट नामकरणसहित Mermaid रेखाचित्रहरू नयाँ बनाइयो
- **कोड उदाहरणहरू**: Python क्लास र कार्यान्वयन उदाहरणहरूमा अब CustomerAgent नाम प्रयोग हुन्छ
- **वातावरणीय चरहरू**: सबै परिनियोजन स्क्रिप्टहरू अद्यावधिक गरी प्रयोग गरियो CUSTOMER_AGENT_NAME परम्पराहरू

#### सुधार गरियो
- **विकासकर्ता अनुभव**: दस्तावेजमा एजेन्टका भूमिका र जिम्मेवारीहरू अझ स्पष्ट पारियो
- **उत्पादन तयारी**: उद्यमस्तरीय नामकरण परम्परासँग अझ राम्रो मेल
- **सिकाइ सामग्रीहरू**: शैक्षिक प्रयोजनका लागि अझ सहज एजेन्ट नामकरण
- **टेम्प्लेटको प्रयोगयोग्यता**: एजेन्टका कार्य र परिनियोजन प्रतिरूप बुझ्न सजिलो बनाइयो

#### प्राविधिक विवरणहरू
- CustomerAgent सन्दर्भसहित Mermaid संरचना रेखाचित्रहरू अद्यावधिक गरियो
- Python उदाहरणहरूमा CoraAgent क्लास नामलाई CustomerAgent ले प्रतिस्थापन गरियो
- “customer” एजेन्ट प्रकार प्रयोग गर्न ARM टेम्प्लेटका JSON कन्फिगरेसनहरू परिमार्जन गरियो
- वातावरणीय चरहरू CORA बाट_AGENT_* लाई CUSTOMER_AGENT_* प्रतिरूपहरूमा अद्यावधिक गरियो
- सबै परिनियोजन आदेश र कन्टेनर कन्फिगरेसनहरू नयाँ बनाइयो

### [v3.0.0] - 2025-09-12

#### मुख्य परिवर्तनहरू - AI विकासकर्तामा केन्द्रित र Microsoft Foundry एकीकरण
**यस संस्करणले Microsoft Foundry एकीकरणसहित रिपोजिटरीलाई AI-केन्द्रित व्यापक सिकाइ स्रोतका रूपमा रूपान्तरण गर्छ.**

#### थपियो
- **🤖 AI-प्रथम सिकाइ मार्ग**: AI विकासकर्ता र इन्जिनियरलाई प्राथमिकता दिँदै पूर्ण पुनर्संरचना
- **Microsoft Foundry एकीकरण मार्गदर्शिका**: AZD लाई Microsoft Foundry सेवाहरूसँग जोड्ने विस्तृत दस्तावेज
- **AI मोडेल परिनियोजन प्रतिरूपहरू**: मोडेल छनोट, कन्फिगरेसन र उत्पादन परिनियोजन रणनीतिहरू समेट्ने विस्तृत मार्गदर्शिका
- **AI कार्यशाला प्रयोगशाला**: AI अनुप्रयोगहरूलाई AZD बाट परिनियोजन गर्न मिल्ने समाधानमा रूपान्तरण गर्ने २–३ घण्टे व्यावहारिक कार्यशाला
- **उत्पादन AI का उत्कृष्ट अभ्यासहरू**: AI कार्यभार विस्तार, अनुगमन र सुरक्षा गर्न उद्यमका लागि तयार प्रतिरूपहरू
- **AI-विशिष्ट समस्या निवारण मार्गदर्शिका**: Microsoft Foundry Models, Cognitive Services र AI परिनियोजनसम्बन्धी समस्याको व्यापक समस्या निवारण
- **AI टेम्प्लेट ग्यालरी**: जटिलता मूल्याङ्कनसहित Microsoft Foundry टेम्प्लेटहरूको विशेष संग्रह
- **कार्यशाला सामग्रीहरू**: व्यावहारिक प्रयोगशाला र सन्दर्भ सामग्रीसहितको पूर्ण कार्यशाला संरचना

#### सुधार गरियो
- **README संरचना**: Microsoft Foundry Discord समुदायको ४५% रुचि तथ्याङ्कमा आधारित, AI विकासकर्तामा केन्द्रित
- **सिकाइ मार्गहरू**: विद्यार्थी र DevOps इन्जिनियरका परम्परागत मार्गसँगै AI विकासकर्ताका लागि समर्पित सिकाइ यात्रा
- **टेम्प्लेट सिफारिसहरू**: azure-search-openai-demo, contoso-chat र openai-chat-app-quickstart सहितका विशेष AI टेम्प्लेटहरू
- **समुदाय एकीकरण**: AI-विशिष्ट च्यानल र छलफलसहित Discord समुदायको सहयोग सुधार गरियो

#### सुरक्षा र उत्पादनमा केन्द्रित
- **व्यवस्थित पहिचानका प्रतिरूपहरू**: AI-विशिष्ट प्रमाणीकरण र सुरक्षा कन्फिगरेसनहरू
- **लागत अनुकूलन**: AI कार्यभारका लागि टोकन प्रयोग अनुगमन र बजेट नियन्त्रणहरू
- **बहु-क्षेत्रीय परिनियोजन**: विश्वव्यापी AI अनुप्रयोग परिनियोजनका रणनीतिहरू
- **कार्यसम्पादन अनुगमन**: AI-विशिष्ट मेट्रिक्स र Application Insights एकीकरण

#### दस्तावेजको गुणस्तर
- **रेखीय पाठ्यक्रम संरचना**: शुरुआतीदेखि उन्नत AI परिनियोजन प्रतिरूपसम्मको तार्किक प्रगति
- **प्रमाणित URL हरू**: सबै बाह्य रिपोजिटरी लिङ्कहरू प्रमाणित र पहुँचयोग्य छन्
- **पूर्ण सन्दर्भ**: सबै आन्तरिक दस्तावेज लिङ्कहरू प्रमाणित र कार्यरत छन्
- **उत्पादनका लागि तयार**: वास्तविक उदाहरणसहितका उद्यम परिनियोजन प्रतिरूपहरू

### [v2.0.0] - 2025-09-09

#### मुख्य परिवर्तनहरू - रिपोजिटरी पुनर्संरचना र व्यावसायिक सुधार
**यस संस्करणले रिपोजिटरीको संरचना र सामग्री प्रस्तुतिमा उल्लेखनीय परिमार्जन गरेको छ.**

#### थपियो
- **संरचित सिकाइ ढाँचा**: अब सबै दस्तावेज पृष्ठमा परिचय, सिकाइ लक्ष्य र सिकाइका नतिजा खण्डहरू समावेश छन्
- **नेभिगेसन प्रणाली**: थपियो: अघिल्लो/निर्देशित सिकाइ प्रगतिका लागि सबै दस्तावेजमा अर्को पाठका लिङ्कहरू
- **अध्ययन मार्गदर्शिका**: सिकाइ उद्देश्य, अभ्यास र मूल्याङ्कन सामग्रीसहितको व्यापक study-guide.md
- **व्यावसायिक प्रस्तुति**: पहुँचयोग्यता र व्यावसायिक रूप सुधार गर्न सबै इमोजी आइकन हटाइयो
- **उन्नत सामग्री संरचना**: सिकाइ सामग्रीको संगठन र प्रवाह सुधार गरियो

#### परिवर्तन गरियो
- **दस्तावेजको ढाँचा**: सिकाइमा केन्द्रित एकरूप संरचनासहित सबै दस्तावेज मानकीकृत गरियो
- **नेभिगेसन प्रवाह**: सबै सिकाइ सामग्रीमा तार्किक प्रगति लागू गरियो
- **सामग्री प्रस्तुति**: स्पष्ट र व्यावसायिक ढाँचाका लागि सजावटी तत्वहरू हटाइयो
- **लिङ्क संरचना**: नयाँ नेभिगेसन प्रणालीलाई समर्थन गर्न सबै आन्तरिक लिङ्कहरू अद्यावधिक गरियो

#### सुधार गरियो
- **पहुँचयोग्यता**: स्क्रिन रिडरसँग राम्रो अनुकूलताका लागि इमोजीमा निर्भरता हटाइयो
- **व्यावसायिक रूप**: उद्यमस्तरीय सिकाइका लागि उपयुक्त स्वच्छ, शैक्षिक शैलीको प्रस्तुति
- **सिकाइ अनुभव**: प्रत्येक पाठका स्पष्ट उद्देश्य र नतिजासहितको संरचित तरिका
- **सामग्री संगठन**: सम्बन्धित विषयहरूबीच अझ राम्रो तार्किक प्रवाह र सम्बन्ध

### [v1.0.0] - 2025-09-09

#### प्रारम्भिक विमोचन - AZD सिकाइको व्यापक रिपोजिटरी

#### थपियो
- **मुख्य दस्तावेज संरचना**
  - सुरुवात गर्ने मार्गदर्शिकाहरूको पूर्ण शृङ्खला
  - परिनियोजन र प्रावधानसम्बन्धी व्यापक दस्तावेज
  - विस्तृत समस्या निवारण स्रोत र डिबगिङ मार्गदर्शिकाहरू
  - परिनियोजनपूर्व प्रमाणीकरणका उपकरण र प्रक्रियाहरू

- **सुरुवात मोड्युल**
  - AZD का आधारभूत कुरा: मुख्य अवधारणा र शब्दावली
  - स्थापना मार्गदर्शिका: प्लेटफर्मअनुसार सेटअप निर्देशनहरू
  - कन्फिगरेसन मार्गदर्शिका: वातावरण सेटअप र प्रमाणीकरण
  - पहिलो परियोजना ट्युटोरियल: चरणबद्ध व्यावहारिक सिकाइ

- **परिनियोजन र प्रावधान मोड्युल**
  - परिनियोजन मार्गदर्शिका: पूर्ण कार्यप्रवाह दस्तावेज
  - प्रावधान मार्गदर्शिका: Bicep मार्फत कोडका रूपमा पूर्वाधार
  - उत्पादन परिनियोजनका उत्कृष्ट अभ्यासहरू
  - बहु-सेवा संरचनाका प्रतिरूपहरू

- **परिनियोजनपूर्व प्रमाणीकरण मोड्युल**
  - क्षमता योजना: Azure स्रोत उपलब्धताको प्रमाणीकरण
  - SKU छनोट: सेवा तहसम्बन्धी व्यापक मार्गदर्शन
  - उडानपूर्व जाँचहरू: स्वचालित प्रमाणीकरण स्क्रिप्टहरू (PowerShell र Bash)
  - लागत अनुमान र बजेट योजना उपकरणहरू

- **समस्या निवारण मोड्युल**
  - सामान्य समस्याहरू: बारम्बार देखिने समस्या र समाधानहरू
  - डिबगिङ मार्गदर्शिका: व्यवस्थित समस्या निवारण विधिहरू
  - उन्नत निदान प्रविधि र उपकरणहरू
  - कार्यसम्पादन अनुगमन र अनुकूलन

- **स्रोत र सन्दर्भहरू**
  - आदेश छिटो सन्दर्भपत्र: आवश्यक आदेशहरूको द्रुत सन्दर्भ
  - शब्दावली: विस्तृत शब्द र संक्षिप्त रूपको परिभाषा
  - FAQ: सामान्य प्रश्नहरूको विस्तृत उत्तर
  - बाह्य स्रोतका लिङ्क र सामुदायिक सम्पर्कहरू

- **उदाहरण र टेम्प्लेटहरू**
  - साधारण वेब अनुप्रयोगको उदाहरण
  - स्थिर वेबसाइट परिनियोजन टेम्प्लेट
  - कन्टेनर अनुप्रयोग कन्फिगरेसन
  - डेटाबेस एकीकरणका प्रतिरूपहरू
  - माइक्रोसर्भिस संरचनाका उदाहरणहरू
  - सर्भरलेस फङ्सन कार्यान्वयनहरू

#### सुविधाहरू
- **बहु-प्लेटफर्म समर्थन**: Windows, macOS र Linux का लागि स्थापना तथा कन्फिगरेसन मार्गदर्शिकाहरू
- **विभिन्न सीप स्तर**: विद्यार्थीदेखि व्यावसायिक विकासकर्तासम्मका लागि तयार गरिएको सामग्री
- **व्यावहारिकतामा केन्द्रित**: व्यावहारिक उदाहरण र वास्तविक परिदृश्यहरू
- **व्यापक समेटाइ**: आधारभूत अवधारणादेखि उन्नत उद्यम प्रतिरूपसम्म
- **सुरक्षालाई प्राथमिकता दिने दृष्टिकोण**: सबै सामग्रीमा समावेश गरिएका सुरक्षा उत्कृष्ट अभ्यासहरू
- **लागत अनुकूलन**: लागत-प्रभावकारी परिनियोजन र स्रोत व्यवस्थापनका लागि मार्गदर्शन

#### दस्तावेजको गुणस्तर
- **विस्तृत कोड उदाहरणहरू**: व्यावहारिक र परीक्षण गरिएका कोड नमुनाहरू
- **चरणबद्ध निर्देशनहरू**: स्पष्ट र कार्यान्वयनयोग्य मार्गदर्शन
- **व्यापक त्रुटि व्यवस्थापन**: सामान्य समस्याको समस्या निवारण
- **उत्कृष्ट अभ्यासहरूको एकीकरण**: उद्योगका मापदण्ड र सिफारिसहरू
- **संस्करण अनुकूलता**: नवीनतम Azure सेवा र azd सुविधासँग अद्यावधिक

## भविष्यका लागि योजनाबद्ध सुधारहरू

### संस्करण 3.1.0 (योजनाबद्ध)
#### AI प्लेटफर्म विस्तार
- **बहु-मोडेल समर्थन**: Hugging Face, Azure Machine Learning र अनुकूलित मोडेलका लागि एकीकरण प्रतिरूपहरू
- **AI एजेन्ट फ्रेमवर्कहरू**: LangChain, Semantic Kernel र AutoGen परिनियोजनका लागि टेम्प्लेटहरू
- **उन्नत RAG प्रतिरूपहरू**: Azure AI Search बाहेकका भेक्टर डेटाबेस विकल्पहरू (Pinecone, Weaviate आदि)
- **AI अवलोकनीयता**: मोडेल कार्यसम्पादन, टोकन प्रयोग र प्रतिक्रियाको गुणस्तरका लागि उन्नत अनुगमन

#### विकासकर्ता अनुभव
- **VS Code विस्तार**: एकीकृत AZD + Microsoft Foundry विकास अनुभव
- **GitHub Copilot एकीकरण**: AI-सहायता प्राप्त AZD टेम्प्लेट निर्माण
- **अन्तरक्रियात्मक ट्युटोरियलहरू**: AI परिदृश्यका लागि स्वचालित प्रमाणीकरणसहितका व्यावहारिक कोडिङ अभ्यासहरू
- **भिडियो सामग्री**: दृश्य माध्यमबाट सिक्नेहरूका लागि AI परिनियोजनमा केन्द्रित पूरक भिडियो ट्युटोरियलहरू

### संस्करण 4.0.0 (योजनाबद्ध)
#### उद्यम AI प्रतिरूपहरू
- **शासन ढाँचा**: AI मोडेल शासन, अनुपालन र लेखापरीक्षण अभिलेखहरू
- **बहु-भाडेदार AI**: पृथक AI सेवामार्फत धेरै ग्राहकलाई सेवा दिने प्रतिरूपहरू
- **एज AI परिनियोजन**: Azure IoT Edge र कन्टेनर इन्स्ट्यान्ससँग एकीकरण
- **हाइब्रिड क्लाउड AI**: AI कार्यभारका लागि बहु-क्लाउड र हाइब्रिड परिनियोजन प्रतिरूपहरू

#### उन्नत सुविधाहरू
- **AI पाइपलाइन स्वचालन**: Azure Machine Learning पाइपलाइनसँग MLOps एकीकरण
- **उन्नत सुरक्षा**: शून्य-विश्वास प्रतिरूप, निजी एन्डपोइन्ट र उन्नत खतरा सुरक्षा
- **कार्यसम्पादन अनुकूलन**: उच्च थ्रुपुट भएका AI अनुप्रयोगका लागि उन्नत ट्युनिङ र विस्तार रणनीतिहरू
- **विश्वव्यापी वितरण**: AI अनुप्रयोगका लागि सामग्री वितरण र एज क्यासिङ प्रतिरूपहरू

### संस्करण 3.0.0 (योजनाबद्ध) - हालको विमोचनले प्रतिस्थापन गरेको
#### प्रस्तावित थपहरू - अब v3.0.0 मा कार्यान्वयन गरियो
- ✅ **AI-केन्द्रित सामग्री**: व्यापक Microsoft Foundry एकीकरण (पूरा भयो)
- ✅ **अन्तरक्रियात्मक ट्युटोरियलहरू**: व्यावहारिक AI कार्यशाला प्रयोगशाला (पूरा भयो)
- ✅ **उन्नत सुरक्षा मोड्युल**: AI-विशिष्ट सुरक्षा प्रतिरूपहरू (पूरा भयो)
- ✅ **कार्यसम्पादन अनुकूलन**: AI कार्यभार ट्युनिङ रणनीतिहरू (पूरा भयो)

### संस्करण 2.1.0 (योजनाबद्ध) - v3.0.0 मा आंशिक रूपमा कार्यान्वयन गरिएको
#### साना सुधारहरू - केही हालको संस्करणमा पूरा
- ✅ **थप उदाहरणहरू**: AI-केन्द्रित परिनियोजन परिदृश्यहरू (पूरा भयो)
- ✅ **विस्तारित FAQ**: AI-विशेष प्रश्नहरू र समस्या निवारण (पूरा भयो)
- **उपकरण एकीकरण**: IDE र सम्पादक एकीकरणसम्बन्धी विस्तारित मार्गदर्शिकाहरू
- ✅ **अनुगमन विस्तार**: AI-विशेष अनुगमन तथा अलर्ट ढाँचाहरू (पूरा भयो)

#### भविष्यका संस्करणका लागि अझै योजनाबद्ध
- **मोबाइलमैत्री दस्तावेजीकरण**: मोबाइल सिकाइका लागि अनुकूलनशील डिजाइन
- **अफलाइन पहुँच**: डाउनलोड गर्न मिल्ने दस्तावेजीकरण प्याकेजहरू
- **विस्तारित IDE एकीकरण**: AZD + AI कार्यप्रवाहका लागि VS Code विस्तार
- **समुदाय ड्यासबोर्ड**: वास्तविक-समयका सामुदायिक मेट्रिक्स र योगदानको अनुगमन

## परिवर्तन सूचीमा योगदान गर्नुहोस्

### परिवर्तनहरू रिपोर्ट गर्ने
यस भण्डारमा योगदान गर्दा, परिवर्तन सूचीका प्रविष्टिहरूमा निम्न कुरा समावेश भएको सुनिश्चित गर्नुहोस्:

1. **संस्करण नम्बर**: सेमान्टिक भर्सनिङअनुसार (major.minor.patch)
2. **मिति**: YYYY-MM-DD ढाँचामा संस्करण वा अद्यावधिक मिति
3. **श्रेणी**: थपियो, परिवर्तन गरियो, हटाइने घोषणा गरियो, हटाइयो, सुधारियो, सुरक्षा
4. **स्पष्ट विवरण**: के परिवर्तन भयो भन्ने संक्षिप्त विवरण
5. **प्रभाव मूल्याङ्कन**: परिवर्तनहरूले हालका प्रयोगकर्तालाई कसरी असर गर्छन्

### परिवर्तनका श्रेणीहरू

#### थपियो
- नयाँ सुविधा, दस्तावेजीकरण खण्ड वा क्षमता
- नयाँ उदाहरण, टेम्प्लेट वा सिकाइ स्रोतहरू
- थप उपकरण, स्क्रिप्ट वा युटिलिटीहरू

#### परिवर्तन गरियो
- विद्यमान कार्यक्षमता वा दस्तावेजीकरणमा गरिएका परिमार्जनहरू
- स्पष्टता वा शुद्धता सुधार्न गरिएका अद्यावधिकहरू
- सामग्री वा संरचनाको पुनर्गठन

#### हटाइने घोषणा गरियो
- चरणबद्ध रूपमा हटाइँदै गरेका सुविधा वा विधिहरू
- हटाउने तालिका भएका दस्तावेजीकरण खण्डहरू
- यसका अझ राम्रा विकल्प भएका विधिहरू

#### हटाइयो
- अब सान्दर्भिक नरहेका सुविधा, दस्तावेजीकरण वा उदाहरणहरू
- पुरानो जानकारी वा हटाइएका विधिहरू
- दोहोरिएको वा एकीकृत गरिएको सामग्री

#### सुधारियो
- दस्तावेजीकरण वा कोडमा भएका त्रुटिहरूको सुधार
- रिपोर्ट गरिएका समस्या वा गुनासाहरूको समाधान
- शुद्धता वा कार्यक्षमतामा सुधार

#### सुरक्षा
- सुरक्षासम्बन्धी सुधार वा समाधानहरू
- सुरक्षाका उत्कृष्ट अभ्याससम्बन्धी अद्यावधिकहरू
- सुरक्षा कमजोरीहरूको समाधान

### सेमान्टिक भर्सनिङका दिशानिर्देशहरू

#### प्रमुख संस्करण (X.0.0)
- प्रयोगकर्ताले कुनै कदम चाल्नुपर्ने गरी अनुकूलता तोड्ने परिवर्तनहरू
- सामग्री वा संरचनाको उल्लेखनीय पुनर्गठन
- आधारभूत दृष्टिकोण वा विधि परिवर्तन गर्ने परिवर्तनहरू

#### गौण संस्करण (X.Y.0)
- नयाँ सुविधा वा सामग्री थप
- पछाडि अनुकूलता कायम राख्ने सुधारहरू
- थप उदाहरण, उपकरण वा स्रोतहरू

#### प्याच संस्करण (X.Y.Z)
- त्रुटि समाधान र सुधारहरू
- विद्यमान सामग्रीमा साना सुधारहरू
- स्पष्टीकरण र साना सुधारहरू

## सामुदायिक प्रतिक्रिया र सुझावहरू

यो सिकाइ स्रोतलाई सुधार्न हामी सामुदायिक प्रतिक्रियालाई सक्रिय रूपमा प्रोत्साहन गर्छौँ:

### प्रतिक्रिया दिने तरिका
- **GitHub Issues**: समस्या रिपोर्ट गर्नुहोस् वा सुधारका सुझाव दिनुहोस् (AI-सम्बन्धी समस्याहरू स्वागतयोग्य छन्)
- **Discord छलफलहरू**: विचार साझा गर्नुहोस् र Microsoft Foundry समुदायसँग संलग्न हुनुहोस्
- **पुल अनुरोधहरू**: सामग्रीमा प्रत्यक्ष सुधारहरू योगदान गर्नुहोस्, विशेषगरी AI टेम्प्लेट र मार्गदर्शिकाहरू
- **Microsoft Foundry Discord**: सहभागी हुनुहोस् #AZD + AI छलफलका लागि Azure च्यानल
- **सामुदायिक फोरमहरू**: Azure विकासकर्ताहरूका व्यापक छलफलमा सहभागी हुनुहोस्

### प्रतिक्रियाका श्रेणीहरू
- **AI सामग्रीको शुद्धता**: AI सेवा एकीकरण र परिनियोजनसम्बन्धी जानकारीका सुधारहरू
- **सिकाइ अनुभव**: AI विकासकर्ताहरूको सिकाइ प्रवाह सुधार्ने सुझावहरू
- **छुटेको AI सामग्री**: थप AI टेम्प्लेट, ढाँचा वा उदाहरणका लागि अनुरोधहरू
- **पहुँचयोग्यता**: विविध सिकाइ आवश्यकताका लागि सुधारहरू
- **AI उपकरण एकीकरण**: AI विकास कार्यप्रवाह एकीकरण अझ राम्रो बनाउने सुझावहरू
- **उत्पादन वातावरणका AI ढाँचाहरू**: इन्टरप्राइज AI परिनियोजन ढाँचासम्बन्धी अनुरोधहरू

### प्रतिक्रिया दिने प्रतिबद्धता
- **समस्या प्रतिक्रिया**: रिपोर्ट गरिएका समस्याका लागि 48 घण्टाभित्र
- **सुविधासम्बन्धी अनुरोधहरू**: एक हप्ताभित्र मूल्याङ्कन
- **सामुदायिक योगदानहरू**: एक हप्ताभित्र समीक्षा
- **सुरक्षा समस्याहरू**: शीघ्र प्रतिक्रियासहित तत्काल प्राथमिकता

## मर्मतसम्भार तालिका

### नियमित अद्यावधिकहरू
- **मासिक समीक्षा**: सामग्रीको शुद्धता र लिङ्क प्रमाणीकरण
- **त्रैमासिक अद्यावधिकहरू**: प्रमुख सामग्री थप र सुधारहरू
- **अर्धवार्षिक समीक्षा**: व्यापक पुनर्गठन र सुधार
- **वार्षिक संस्करणहरू**: उल्लेखनीय सुधारसहितका प्रमुख संस्करण अद्यावधिकहरू

### अनुगमन र गुणस्तर आश्वासन
- **स्वचालित परीक्षण**: कोडका उदाहरण र लिङ्कहरूको नियमित प्रमाणीकरण
- **सामुदायिक प्रतिक्रिया एकीकरण**: प्रयोगकर्ताका सुझावहरूको नियमित समावेश
- **प्रविधि अद्यावधिकहरू**: नवीनतम Azure सेवा र azd संस्करणहरूसँग मेल
- **पहुँचयोग्यता लेखापरीक्षण**: समावेशी डिजाइन सिद्धान्तहरूको नियमित समीक्षा

## संस्करण समर्थन नीति

### हालको संस्करणको समर्थन
- **नवीनतम प्रमुख संस्करण**: नियमित अद्यावधिकसहित पूर्ण समर्थन
- **अघिल्लो प्रमुख संस्करण**: 12 महिनासम्म सुरक्षा अद्यावधिक र महत्त्वपूर्ण सुधारहरू
- **पुराना संस्करणहरू**: सामुदायिक समर्थन मात्र, आधिकारिक अद्यावधिकहरू छैनन्

### स्थानान्तरण मार्गदर्शन
प्रमुख संस्करणहरू जारी हुँदा, हामी निम्न उपलब्ध गराउँछौँ:
- **स्थानान्तरण मार्गदर्शिकाहरू**: चरणबद्ध रूपान्तरण निर्देशनहरू
- **अनुकूलता टिप्पणीहरू**: अनुकूलता तोड्ने परिवर्तनहरूको विवरण
- **उपकरण समर्थन**: स्थानान्तरणमा सघाउने स्क्रिप्ट वा युटिलिटीहरू
- **सामुदायिक समर्थन**: स्थानान्तरणसम्बन्धी प्रश्नका लागि समर्पित फोरमहरू

---

**नेभिगेसन**
- **अघिल्लो पाठ**: [अध्ययन मार्गदर्शिका](resources/study-guide.md)
- **अर्को पाठ**: फिर्ता जानुहोस् [मुख्य README](README.md)

**अद्यावधिक रहनुहोस्**: सिकाइ सामग्रीका नयाँ संस्करण र महत्त्वपूर्ण अद्यावधिकसम्बन्धी सूचनाहरू पाउन यो भण्डारलाई निगरानी गर्नुहोस्।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->