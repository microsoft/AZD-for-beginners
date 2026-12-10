# परिवर्तन विवरण - शुरुआतीहरूका लागि AZD

## परिचय

यो परिवर्तन विवरणले AZD For Beginners रिपोजिटरीका सबै उल्लेखनीय परिवर्तन, अद्यावधिक र सुधारहरू दस्तावेज गर्छ। हामी सिमान्टिक संस्करण निर्धारणका सिद्धान्तहरू पालना गर्छौं र प्रयोगकर्ताहरूलाई संस्करणहरूबीच के परिवर्तन भयो भनेर बुझ्न मद्दत गर्न यो विवरण राख्छौं।

## सिकाइका लक्ष्यहरू

यो परिवर्तन विवरण समीक्षा गरेर तपाईंले:
- नयाँ सुविधाहरू र थपिएका सामग्रीबारे जानकारी पाउनुहुनेछ
- विद्यमान दस्तावेजमा गरिएका सुधारहरू बुझ्नुहुनेछ
- शुद्धता सुनिश्चित गर्न बग समाधान र सच्याइएका कुराहरूको जानकारी राख्नुहुनेछ
- समयसँगै सिकाइ सामग्रीको विकासक्रम पछ्याउनुहुनेछ

## सिकाइका उपलब्धिहरू

परिवर्तन विवरणका प्रविष्टिहरू समीक्षा गरेपछि तपाईंले:
- सिकाइका लागि उपलब्ध नयाँ सामग्री र स्रोतहरू पहिचान गर्न सक्नुहुनेछ
- कुन खण्डहरू अद्यावधिक वा सुधार गरिएका छन् भनेर बुझ्न सक्नुहुनेछ
- सबैभन्दा अद्यावधिक सामग्रीका आधारमा आफ्नो सिकाइ मार्ग योजना गर्न सक्नुहुनेछ
- भविष्यका सुधारहरूका लागि प्रतिक्रिया र सुझाव दिन सक्नुहुनेछ

## संस्करण इतिहास

### [v3.25.0] - 2026-11-09

#### Microsoft Foundry extension 1.0 अब सामान्य रूपमा उपलब्ध छ

यो `microsoft.foundry` 1.0 बन्डल **जारी भइसकेको र सामान्य रूपमा उपलब्ध छ**, भन्ने घोषणा [नोभेम्बर ५, २०२६](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)मा गरिएको थियो। पाठ्यक्रमले अब आगामी रिलीज नभई जारी भइसकेको GA कार्यप्रवाह सिकाउँछ। AZD प्रयोग गरेर सुरु गर्नुहोस् **1.37.0 वा पछिल्लो संस्करण** र `azd ext install microsoft.foundry`.

#### यस पाठ्यक्रम अद्यावधिकमा उपलब्ध
- अंग्रेजी मार्गदर्शनले GA बन्डललाई पूर्वनिर्धारित स्थापना मार्गका रूपमा प्रयोग गर्छ र स्वतन्त्र संस्करण भएका यसका सातवटा मुख्य extension को व्याख्या गर्छ।
- एउटा [hosted-agent चरणबद्ध मार्गदर्शन](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) ले upstream Python Agent Framework Responses API नमुना, हालको uv, Python 3.13+, नयाँ/विद्यमान परियोजना चयन, मोडेल पुनः प्रयोग, र यसको समीक्षा समेट्छ `azure.yaml`.
- स्थानीयदेखि क्लाउडसम्मको कार्यप्रवाहमा Agent Inspector परीक्षण, Azure-आधारित मोडेल कलको लागत, रिमोट कोड बिल्ड, डिप्लोय गरिएको invocation, क्लाउड ट्रेसिङ, डिप्लोयमेन्ट पूर्वावलोकन, लग र निदान समेटिएका छन्।
- छुट्टै मूल्याङ्कन मार्गदर्शनले डेटासेटहरू तयार गर्ने र समीक्षा गर्ने/मूल्याङ्कन मापदण्डहरू, नामसहितको मूल्याङ्कन कन्फिगर गर्ने, एसेटहरू दर्ता गर्ने र नतिजाहरू निरीक्षण गर्ने कुरा समेट्छ। पुराना मूल्याङ्कन/अप्टिमाइजेसन निर्देशनहरू हालको रिलीजको आधार नभई माइग्रेसन इतिहासका रूपमा रहेका छन्।
- Foundry CI/CD मार्गदर्शनमा रनर extension स्थापना, प्रमाणीकृत डिप्लोयमेन्ट, मूल्याङ्कन एसेटहरू/मा पहुँच, र स्पष्ट गुणस्तर जाँच चरण समावेश छन्।
- सफाइ मार्गदर्शनले नयाँ सिर्जना गरिएका र पुनः प्रयोग गरिएका Foundry परियोजनाहरूबीच भिन्नता देखाउँछ। कार्यशालाले आफ्ना नमुना-विशिष्ट परीक्षणहरू नहटाई छुट्टै GA अभ्यासमा लिङ्क दिन्छ।
- पाठ्यक्रम नेभिगेसन, सिकाइ उद्देश्यहरू, सेटअप पूर्वसर्तहरू, चीट सिट, FAQ र अध्ययन मार्गदर्शिकामा GA कार्यप्रवाह समेटिएको छ। स्वतः तयार गरिएका अनुवादहरू म्यानुअल रूपमा सम्पादन गरिँदैनन्।

#### समीक्षाको दायरा
- GA घोषणा, लिङ्क गरिएको Microsoft Learn मार्गदर्शन र upstream नमुना कन्फिगरेसनमा आधारित। प्रत्यक्ष Azure प्रावधान, डिप्लोयमेन्ट, मोडेल invocation वा मूल्याङ्कन गरिएको छैन।
- बन्डल GA हुनुको अर्थ प्रत्येक वैकल्पिक सुविधा, स्वतन्त्र extension वा SDK पनि GA भएको भन्ने होइन, न त यसले उदाहरणहरू उत्पादन प्रयोगका लागि प्रमाणित गर्छ।

### [v3.24.0]- 2026-11-04

#### सच्याइएका
- अंग्रेजी पाठ्यक्रम नेभिगेसन, सारिएका पृष्ठका पाथ, छुटेका एङ्कर र पुराना बाह्य सन्दर्भहरू मर्मत गरियो, जसमा अध्याय २ बाट उत्पादन AI मार्गदर्शिकाको लिङ्क पनि समावेश छ।
- प्रकाशित AZD 1.37.2, agents 1.0.0-beta.23 र evaluations 1.0.0-beta.2 सँग हालको मार्गदर्शनको समीक्षा गरियो। छुट्टै `azd ai eval` कार्यप्रवाह र अप्टिमाइजेसन कन्फिगरेसन माइग्रेसन दस्तावेज गरियो।
- असमर्थित CLI फ्ल्यागहरू, प्रमाणीकरण सीमाहरू, साधारण पाठमा रहेका वातावरणीय/गोप्य जानकारीसम्बन्धी मार्गदर्शन, पूर्वाधार अद्यावधिक, मोडेल कन्फिगरेसन र विनाशकारी पुनःप्राप्तिका उदाहरणहरू सच्याइयो।
- हालको AI Agents नमुना अनुसार कार्यशाला अद्यावधिक गरियो, जसमा वास्तविक hook हरू, कन्फिगरेसन इनपुटहरू, मूल्याङ्कन परीक्षणहरू, red-teaming प्रवेश बिन्दुहरू र अवलोकन क्षमता समावेश छन्।
- उदाहरण कार्यान्वयनसम्बन्धी दाबीहरू सच्याइयो र सम्बन्धित एप्लिकेसन/पूर्वाधार/कन्फिगरेसन समस्याहरू मर्मत गरियो। खुद्रा आर्किटेक्चर सामग्रीलाई पूर्ण रूपमा काम गर्ने एप्लिकेसनभन्दा स्पष्ट रूपमा अलग देखाइएको छ।
- CodeQL भाषा म्याट्रिक्स पुनर्स्थापित गरियो, dev container का लागि समर्थित Node.js 24 चयन गरियो र सेटअप भ्यालिडेटरहरूले असफल संस्करण कमान्डहरू रिपोर्ट गर्ने बनाइयो।

#### थपिएका
- अंग्रेजी मात्र जाँच्ने अफलाइन लिङ्क/एङ्कर जाँचकर्ता, रिग्रेसन परीक्षणहरू र कार्यशालालाई strict mode मा पनि बिल्ड गर्ने दस्तावेज कार्यप्रवाह। स्वतः तयार गरिएका अनुवाद र अनुवादित छविहरू समावेश गरिएका छैनन्।

#### प्रमाणीकरणको दायरा
- स्रोत, सिन्ट्याक्स, कन्फिगरेसन, स्थानीय व्यवहार र नेटवर्क लिङ्क जाँचहरूले प्रत्यक्ष Azure डिप्लोयमेन्ट सम्भव छ भन्ने, कोटा, RBAC, क्षेत्रीय मोडेल उपलब्धता, बिलिङ, सुरक्षा अनुपालन वा उत्पादन तयारी प्रमाणित गर्दैनन्।
- तलका पुराना प्रविष्टिहरू ऐतिहासिक अभिलेख हुन्, हालका कमान्ड वा रिलीज निर्देशनहरू होइनन्।

### [v3.23.0] - 2026-07-13

#### AZD 1.27.1 रिफ्रेस: संस्करण अद्यावधिक
**यस संस्करणले पाठ्यक्रमलाई पुनः प्रमाणीकरण गर्छ `azd` `1.27.1` (जुलाई २०२६, पछिल्लो स्थिर रिलीज) र हालको पूर्वावलोकन AI agent extension सँग `azure.ai.agents` `1.0.0-beta.5`; यसले 1.26.0, 1.27.0 र 1.27.1 रिलीजपछि सबै "validated against" ब्यानरहरू अद्यावधिक गर्छ.**

#### परिवर्तन गरिएका
- **✅ प्रमाणीकरण आधार अद्यावधिक** बाट `azd 1.25.6` (जुन २०२६) मा `azd 1.27.1` (जुलाई २०२६) रुट README, सबै अध्यायका README र अध्याय १ को dev-container पाठमा (निश्चित संस्करणका उदाहरणहरू सहित), अध्याय ४ को custom-templates पाठ, अध्याय ५ को multi-agent पाठ र कार्यशाला दस्तावेजहरूमा
- **🤖 अध्याय २ को आधार अद्यावधिक** बाट `azd 1.23.12` (मार्च २०२६) मा `azd 1.27.1` यी सबैमा `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`, र `microsoft-foundry-integration.md`; प्रमाणीकरण टिप्पणीका मितिहरू 2026-07-13 मा अद्यावधिक गरियो
- **🧩 AI agent extension को संस्करण बढाइयो** बाट `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` हालको `1.0.0-beta.5` रिलीजमा अध्याय २ को README र `agents.md`
- **🧪 कार्यशाला प्रमाणीकरण उदाहरण** (`azd version` आउटपुट) मा अद्यावधिक गरियो `1.27.1`

#### सम्बन्धित azd रिलीजसम्बन्धी टिप्पणीहरू (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** Flex Consumption मा Azure Functions का लागि Go समर्थन, `azd config sub-filter` प्रति-टेनेन्ट सब्स्क्रिप्सन फिल्टरहरू, स्वयंपूर्ण extension बन्डलहरू (`azd x pack --bundle`), र `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** Azure AI Foundry परियोजनाहरूको मोडेलिङ/agent हरूको मोडेलिङ सिधै यसमा `azure.yaml` (Bicep बिनाको/Terraform बिनाको init), App Service का लागि कन्टेनर डिप्लोयमेन्ट समर्थन (`host: appservice` + `language: docker`), सिधा `-s/--source` का लागि `azd extension` कमान्डहरू, र `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` का लागि फ्ल्याग `azd extension install`, पूर्वनिर्धारित रूपमा क्याटलगबाट हटाइएका अप्रचलित मोडेलहरू/कोटा प्रम्प्टहरू, र धेरै बग समाधानहरू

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

#### शुरुआतीका लागि छुटेका विषय पूर्ति #2: Template Authoring, Dev Containers, Pulumi, Azure DevOps, Service Principals र थप
**यस संस्करणले azd-coverage विश्लेषणबाट पहिचान भएका बाँकी मध्यवर्ती विषयहरू समेट्छ: आफ्नै टेम्प्लेट कसरी बनाउने र प्रकाशित गर्ने, पुनः सिर्जना गर्न मिल्ने dev-container/Codespaces वातावरणहरू, Pulumi पूर्वाधार प्रदायक, Azure DevOps CI/CD चरणबद्ध मार्गदर्शन, service-principal प्रमाणीकरण, होस्ट चयन मार्गदर्शन (AKS/Spring Apps), `azd restore`/`azd package` का व्याख्याहरू, hook त्रुटि व्यवस्थापन, र टोली/साझा वातावरणका अभ्यासहरू.**

#### थपिएका
- **🧱 अध्याय ४ को नयाँ पाठ** `docs/chapter-04-infrastructure/custom-templates.md` — आफ्नै azd टेम्प्लेट बनाउने: आवश्यक संरचना (`azure.yaml`, `infra/`, `src/`), `metadata.template` फिल्ड, पूर्वाधारलाई प्यारामिटरयुक्त बनाउने `uniqueString()` रिसोर्स टोकन र `azd-env-name` ट्याग प्रयोग गरेर, स्थानीय परीक्षण `azd init --template <local-path>`प्रयोग गरी, GitHub मा प्रकाशन गर्ने र Awesome AZD ग्यालरीमा पेस गर्ने
- **📦 अध्याय १ को नयाँ पाठ** `docs/chapter-01-foundation/dev-containers.md` — Dev Containers र GitHub Codespaces प्रयोग गरेर पुनः सिर्जना गर्न मिल्ने azd वातावरणहरू: न्यूनतम `.devcontainer/devcontainer.json` आधिकारिक प्रयोग गरी `ghcr.io/azure/azure-dev/azd` सुविधा, भाषा-विशिष्ट सुविधाहरू, `docker-in-docker` कन्टेनर होस्टहरूका लागि, र `azd auth login --use-device-code` रिमोट साइन-इनका लागि
- **🧩 azd सँग Pulumi** यसमा रहेको खण्ड `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`, Pulumi फोल्डर लेआउट, azd वातावरणसँग मिलाइएका स्ट्याकहरू, आवश्यक आउटपुटहरू/ट्यागिङ, र उही `azd up` / `azd down` कार्यप्रवाह
- **🎯 होस्ट चयन मार्गदर्शन** यसमा `docs/chapter-04-infrastructure/provisioning.md` — शुरुआतीमैत्री तुलना `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`, र `springapp`को, AKS वा Azure Spring Apps कहिले छान्ने भन्ने मार्गदर्शनसहित
- **🛠️ Azure DevOps CI/CD चरणबद्ध मार्गदर्शन** यसमा `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`, workload identity federation सहितको सेवा जडान (OIDC), सिर्जना गरिएको `azure-dev.yml`, र भेरिएबल समूह सेटअप
- **🔑 Service Principals (ढाँचा ४)** यसमा थपियो `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`, गैर-अन्तरक्रियात्मक `azd auth login` का लागि client secret र federated बीचको तुलना/OIDC क्रेडेन्सियलहरू, प्रयोग गर्ने अवस्था र सुरक्षित क्रेडेन्सियल भण्डारण
- **🪝 Hook त्रुटि व्यवस्थापन** यसको उपखण्ड `docs/chapter-04-infrastructure/deployment-guide.md` — exit code र `set -e`, `continueOnError`, hook हरू अलग्गै परीक्षण गर्ने यसबाट `azd hooks run`, OS-विशिष्ट shell हरू, र `--debug`
- **👥 टोली / साझा वातावरणहरू** यसको खण्ड `docs/chapter-03-configuration/configuration.md` — यसमा के रहन्छ `.azure/`, gitignore मा के राख्ने, प्रति-विकासकर्ता वातावरणहरू, `azd env list`/`select`, र CI मा वातावरणीय मानहरू उपलब्ध गराउने/CD
- **🧰 `azd restore` र विस्तारित `azd package`** व्याख्याहरू यसमा `resources/cheat-sheet.md` — डिप्लोय नगरी निर्भरताहरू पुनर्स्थापित गर्ने र डिप्लोय गर्न मिल्ने आर्टिफ्याक्ट बिल्ड गर्ने

#### परिवर्तन गरिएका
- **🧭 अध्याय ४ को पाठ तालिका** नयाँ "आफ्नै टेम्प्लेट बनाउने" पाठ समावेश गर्न अद्यावधिक गरियो (पाठ ३)
- **🧭 अध्याय १ को पाठ तालिका** नयाँ "Dev Containers र Codespaces" पाठ समावेश गर्न अद्यावधिक गरियो (पाठ ५); नेभिगेसन फुटरहरू यिनका बीच जोडियो `bring-your-own-app.md` र `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### शुरुआतीका लागि छुटेका विषय पूर्ति: व्यावहारिक Multi-Agent पाठ, "आफ्नै एप ल्याउनुहोस्," Terraform, र CI/CD चरणबद्ध मार्गदर्शन
**यस संस्करणले दुई नयाँ व्यावहारिक पाठ थपेर पूर्ण शुरुआती मार्गदर्शिकाका सबैभन्दा ठूला कमीहरू पूर्ति गर्छ (डिप्लोय गर्न मिल्ने multi-agent चरणबद्ध मार्गदर्शन र विद्यमान एपमा azd थप्ने), शुरुआतीमैत्री hook परिचय, azd सँग Terraform खण्ड, चरणबद्ध GitHub Actions पाइपलाइन मार्गदर्शन, नयाँ पूर्वावलोकन extension हरूको व्याख्या र स्पष्ट डिप्लोयमेन्ट प्रमाणीकरण जाँचसूची.**

#### थपिएका
- **🤝 अध्याय ५ को नयाँ पाठ** `docs/chapter-05-multi-agent/multi-agent-basics.md` — पूर्ण रूपमा व्यावहारिक, डिप्लोय गर्न मिल्ने दुई-agent चरणबद्ध मार्गदर्शन (orchestrator + विशेषज्ञहरू) वास्तविक टेम्प्लेट प्रयोग गरी (`contoso-creative-writer`), multi-agent कहिले प्रयोग गर्ने, `azd up` कार्यप्रवाह, डिप्लोय गरिएका रिसोर्सहरू बुझ्ने, agent हरूबीच ट्रेसिङ, अनुकूलन र सफाइ समेट्दै
- **📦 अध्याय १ को नयाँ पाठ** `docs/chapter-01-foundation/bring-your-own-app.md` — विद्यमान परियोजनामा azd कसरी थप्ने यसबाट `azd init` ("हालको डाइरेक्टरीमा रहेको कोड प्रयोग गर्नुहोस्"), बुझ्ने `azure.yaml` र `infra/`, `azd infra generate`, होस्ट पत्ता लगाउने र यसबाट डिप्लोय गर्ने `azd up`
- **🌐 azd सँग Terraform** यसमा खण्ड थपियो `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` कन्फिगरेसन, `.tf` फोल्डर लेआउट, आवश्यक `AZURE_*` आउटपुटहरू र `azd-env-name` ट्यागिङ, र उही `azd up` / `azd down` कार्यप्रवाह (Terraform समर्थनको दाबी गरिएको तर Bicep मात्र देखाइएको कमी पूर्ति गर्छ)
- **⚙️ GitHub Actions को चरण-दर-चरण निर्देशिका** मा `docs/chapter-08-production/production-ai-practices.md` — GitHub रिपोजिटरीदेखि स्वचालित डिप्लोयसम्म: `azd pipeline config`, OIDC फेडरेटेड प्रमाणपत्रहरू (भण्डारण गरिएका गोप्य मानहरू बिना), उत्पन्न गरिएको `azure-dev.yml`, र गोप्य मान बनाम भेरिएबलसम्बन्धी मार्गदर्शन
- **🪝 हुकमा नयाँ हुनुहुन्छ? भन्ने शुरुआती परिचय** मा `docs/chapter-04-infrastructure/deployment-guide.md` — हुक के हो, हुक-चरण तालिका, पहिलो न्यूनतम हुक, र हुकहरूलाई म्यानुअल रूपमा चलाउने तरिका `azd hooks run`
- **✅ "आफ्नो डिप्लोय प्रमाणित गर्नुहोस्" चेकलिस्ट** को चरण ५ मा थपियो `docs/chapter-01-foundation/first-project.md` — स्मोक परीक्षण, हेल्थ-एन्डपोइन्ट जाँच, र स्पष्ट सफलता मापदण्ड
- **🧩 नयाँ प्रिभ्यु एक्सटेन्सनहरूबारे व्याख्या** `azure.ai.skills` र `azure.ai.connections` (ती के हुन् र तिनलाई कहिले प्रयोग गर्ने) मा `docs/chapter-08-production/production-ai-practices.md`

#### परिवर्तनहरू
- **🧭 अध्याय ५ को पाठ तालिका** सच्याइयो: `multi-agent-basics.md` अब पाठ १ हो (पूर्ण रूपमा अभ्यासमा आधारित एक मात्र पाठ), पाठ २ अध्याय ६ मा रहेको कुरा स्पष्ट पार्दै, र Retail परिदृश्य एक-कमान्ड टेम्प्लेट नभई आर्किटेक्चर ब्लुप्रिन्ट हो भन्ने इमानदार लेबलसहित
- **🧭 अध्याय १ को पाठ तालिका** अब नयाँ "आफ्नै एप ल्याउनुहोस्" पाठ समावेश गर्छ (पाठ ४)
- **🔗 नेभिगेसन फुटरहरू** अपडेट गरियो: `first-project.md` अब यसतर्फको लिङ्क छ `bring-your-own-app.md`

#### सुधारहरू
- **🧱 "उल्लेख गरिएको तर नदेखाइएको" Terraform सम्बन्धी कमी पूरा गरियो** — पाठ्यक्रमले पहिले Terraform समर्थनको उल्लेख गरेको थियो, तर त्यसलाई देखाएको थिएन
- **🔀 अध्याय ५ का भ्रामक क्रस-लिङ्कहरू सच्याइयो** जसले पूर्ण बहु-एजेन्ट कार्यान्वयन रहेको भान पार्थे, जबकि त्यहाँ आर्किटेक्चर ब्लुप्रिन्ट मात्र थियो

#### अपडेट गरिएका फाइलहरू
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

#### AZD 1.25.6 अद्यावधिक, पूर्ण एजेन्ट जीवनचक्र कमान्डहरू र Aspire पुनर्ब्रान्डिङ
**यस संस्करणमा पाठ्यक्रमलाई पुनः प्रमाणित गरिएको छ `azd` `1.25.6` (जुन २०२६) र `azure.ai.agents` `0.1.40-preview` एक्सटेन्सनसँग, AI मार्गदर्शनलाई "एजेन्टको स्क्याफोल्ड बनाउनुहोस्" बाट पूर्ण एजेन्ट जीवनचक्रसम्म विस्तार गरिएको छ (परीक्षण → मूल्याङ्कन → अनुकूलन → निरीक्षण → मेटाउने), नयाँ `azure.ai.skills` र `azure.ai.connections` प्रिभ्यु एक्सटेन्सनहरू समेटिएका छन्, साथै ".NET Aspire" बाट "Aspire" मा भएको उत्पादन पुनर्ब्रान्डिङको उल्लेख गरिएको छ।.**

#### थपियो
- **🔁 पूर्ण एजेन्ट जीवनचक्रको जानकारी** डकुमेन्टेसनभरिका शुरुआती प्रयोगकर्ता र AI इन्जिनियरहरूका लागि:
  - `docs/chapter-01-foundation/azd-basics.md` — जीवनचक्र तालिका (स्क्याफोल्ड → परीक्षण → मापन → सुधार → निरीक्षण → सफाइ) एक्सटेन्सन र AI कमान्डहरू खण्डमा थपियो
  - `docs/chapter-08-production/production-ai-practices.md` — यसबारे समेट्ने नयाँ "एजेन्ट जीवनचक्र व्यवस्थापन" खण्ड `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, र `delete --force`
  - `resources/cheat-sheet.md` — AI एजेन्ट कमान्डहरू विस्तार गरी समावेश गरियो `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, र `delete --force`
- **🧩 नयाँ प्रिभ्यु एक्सटेन्सनहरू** डकुमेन्ट गरिएको: `azure.ai.skills` (पुनःप्रयोग गर्न मिल्ने एजेन्ट सीपहरू) र `azure.ai.connections` (Foundry जडानहरू) एक्सटेन्सन तालिका र चिटसिटमा थपियो
- **⏱️ प्रतिक्रिया समयसम्बन्धी मार्गदर्शन** — `azd ai agent invoke` उदाहरणहरूमा अब यसले कुल लेटेन्सी र पहिलो बाइटसम्मको समय देखाउँछ भन्ने उल्लेख छ
- **📌 संस्करण ब्यानर** रूट README मा, सिक्नेहरूलाई यी कुरातर्फ निर्देशित गर्दै `azd version` र `azd upgrade`

#### परिवर्तनहरू
- **✅ प्रमाणीकरणको आधाररेखा अद्यावधिक गरियो** देखि `azd 1.23.12` (मार्च २०२६) सम्म `azd 1.25.6` (जुन २०२६) सबै अध्याय README र कार्यशाला डकुमेन्टहरूमा
- **🤖 अध्याय २ को एक्सटेन्सनसम्बन्धी टिप्पणी** बाट अद्यावधिक गरियो `azure.ai.agents` `0.1.18-preview` मा `0.1.40-preview`
- **🧪 कार्यशालाको प्रमाणीकरण उदाहरणको** (`azd version` आउटपुट) मा अद्यावधिक गरियो `1.25.6`
- **🧭 README को "आज azd मा नयाँ के छ"** अन्त्यसम्मको एजेन्ट जीवनचक्र, नयाँ AI एक्सटेन्सनहरू र हालका उपयोगिता सुधारहरूलाई उजागर गर्न पुनः तयार गरियो (`azd init` आइडेम्पोटेन्सी, `azd auth login` पुरानो टोकन हटाउने, `azd tool` पहिलो पटक चलाउँदाको प्रम्प्ट)
- **📖 अध्याय २ को agents.md (विकल्प ४)** अब सिक्नेहरूलाई डिप्लोयपछिका जीवनचक्र कमान्डहरूतर्फ निर्देशित गर्छ, र त्यहीँ रोकिँदैन `azd up`

#### सुधारहरू
- **🏷️ उत्पादनको नामकरण** — Aspire पुनर्ब्रान्डिङबारे टिप्पणी थपियो (अब ".NET Aspire" लाई केवल "Aspire" भनिन्छ); azd को Aspire समर्थनमा कुनै परिवर्तन छैन
- **🔎 प्रत्यक्ष रिलिज प्रमाणीकरण** Azure Developer CLI को रिलिज फिडसँग पुष्टि गरियो: स्थिर CLI `1.25.6` (2026-06-12) र `azure.ai.agents` `0.1.40-preview` (2026-06-15)

#### अपडेट गरिएका फाइलहरू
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

#### शुरुआती प्रयोगकर्ताका लागि परिचय स्पष्टिकरण, सेटअप प्रमाणीकरण र AZD कमान्डको अन्तिम सफाइ
**यो संस्करणले AZD 1.23 प्रमाणीकरणको पुनरावलोकनपछि शुरुआती प्रयोगकर्तामा केन्द्रित डकुमेन्टेसन सुधार गर्छ: यसले AZD-प्रथम प्रमाणीकरणसम्बन्धी मार्गदर्शन स्पष्ट पार्छ, स्थानीय सेटअप प्रमाणीकरण स्क्रिप्टहरू थप्छ, मुख्य कमान्डहरूलाई प्रत्यक्ष AZD CLI मार्फत जाँच्छ, र परिवर्तन-सूचीबाहिरका अंग्रेजी स्रोतमा रहेका अन्तिम पुराना कमान्ड सन्दर्भहरू हटाउँछ.**

#### थपियो
- **🧪 शुरुआती सेटअप प्रमाणीकरण स्क्रिप्टहरू** सहित `validate-setup.ps1` र `validate-setup.sh` ताकि सिक्नेहरूले अध्याय १ सुरु गर्नुअघि आवश्यक उपकरणहरू पुष्टि गर्न सकून्
- **✅ सेटअप प्रमाणीकरणका प्रारम्भिक चरणहरू** रूट README र अध्याय १ README मा, ताकि आवश्यकताहरू पूरा नभएको कुरा `azd up`

#### सुरु गर्नुअघि नै थाहा होस्
- **🔐 परिवर्तनहरू** शुरुआती प्रयोगकर्ताका लागि प्रमाणीकरण मार्गदर्शन `azd auth login` अब AZD कार्यप्रवाहका लागि प्राथमिक मार्गका रूपमा निरन्तर `az login` लाई प्रस्तुत गर्छ, र Azure CLI कमान्डहरू प्रत्यक्ष प्रयोग गर्दा मात्र वैकल्पिक रूपमा उल्लेख गर्छ
- **📚 अध्याय १ को परिचयात्मक प्रवाह** अब सिक्नेहरूलाई स्थापना, प्रमाणीकरण र पहिलो डिप्लोयका चरणहरूअघि आफ्नो स्थानीय सेटअप जाँच गर्न निर्देशित गर्छ
- **🛠️ प्रमाणीकरणकर्ता सन्देशहरू** अब AZD-मात्र प्रयोग गर्ने शुरुआती मार्गमा अनिवार्य आवश्यकताहरू र वैकल्पिक Azure CLI चेतावनीहरूलाई स्पष्ट रूपमा छुट्याउँछन्
- **📖 कन्फिगरेसन, समस्या निवारण र उदाहरणसम्बन्धी डकुमेन्टहरू** पहिले सन्दर्भ नदिई सँगै प्रस्तुत गरिएका ठाउँमा अब आवश्यक AZD प्रमाणीकरण र वैकल्पिक Azure CLI साइन-इनबीच भिन्नता देखाउँछन्

#### सुधारहरू
- **📋 अंग्रेजी स्रोतमा रहेका बाँकी कमान्ड सन्दर्भहरू** चिटसिटमा रहेको `azd config show` सहित, हालका AZD स्वरूपमा अद्यावधिक गरिए `azd monitor --overview` जहाँ Azure Portal को समग्र जानकारी अभिप्रेत थियो
- **🧭 अध्याय १ का शुरुआती प्रयोगकर्तासम्बन्धी दाबीहरू** सबै टेम्प्लेट र Azure स्रोतहरूमा त्रुटिरहित चल्ने वा रोलब्याक हुने पक्का वाचा नगर्न नरम पारिए
- **🔎 प्रत्यक्ष CLI प्रमाणीकरण** हालको समर्थन पुष्टि गरियो `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`, र `azd down --force --purge`

#### अपडेट गरिएका फाइलहरू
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

#### AZD 1.23.12 प्रमाणीकरण, कार्यशाला परिवेश विस्तार र AI मोडेल अद्यावधिक
**यो संस्करणले डकुमेन्टेसनलाई `azd` `1.23.12`सँग तुलना गरेर प्रमाणीकरण गर्छ, पुराना AZD कमान्ड उदाहरणहरू अद्यावधिक गर्छ, AI मोडेलसम्बन्धी मार्गदर्शनलाई हालका पूर्वनिर्धारित मानअनुसार ताजा बनाउँछ, र कार्यशालाका निर्देशनहरूलाई GitHub Codespaces बाहेक dev container र स्थानीय क्लोनका लागि पनि विस्तार गर्छ.**

#### थपियो
- **✅ मुख्य अध्यायहरू र कार्यशाला डकुमेन्टहरूमा प्रमाणीकरणसम्बन्धी टिप्पणीहरू** ताकि नयाँ वा पुरानो CLI बिल्ड प्रयोग गर्ने सिक्नेहरूलाई परीक्षण गरिएको AZD आधाररेखा स्पष्ट होस्
- **⏱️ डिप्लोय समयसीमासम्बन्धी मार्गदर्शन** लामो समय लाग्ने AI एप डिप्लोयका लागि, जसले `azd deploy --timeout 1800`
- **🔎 एक्सटेन्सन निरीक्षणका चरणहरू** सहित `azd extension show azure.ai.agents` AI कार्यप्रवाहसम्बन्धी डकुमेन्टहरूमा
- **🌐 कार्यशाला परिवेशसम्बन्धी विस्तारित मार्गदर्शन** MkDocs सहित GitHub Codespaces, dev container र स्थानीय क्लोन समेट्दै

#### परिवर्तनहरू
- **📚 अध्याय परिचयका README हरू** अब प्रमाणीकरण गरिएको कुरा निरन्तर उल्लेख गर्छन् `azd 1.23.12` आधारभूत, कन्फिगरेसन, पूर्वाधार, बहु-एजेन्ट, डिप्लोयअघिका, समस्या निवारण र उत्पादनसम्बन्धी खण्डहरूमा
- **🛠️ AZD कमान्ड सन्दर्भहरू** डकुमेन्टेसनभरि हालका स्वरूपमा अद्यावधिक गरिए:
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` वा `azd env get-value(s)` सन्दर्भअनुसार
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` जहाँ Application Insights को समग्र जानकारी अभिप्रेत थियो
- **🧪 प्रोभिजन प्रिभ्युका उदाहरणहरू** हाल समर्थित प्रयोगका उदाहरणअनुसार सरल बनाइए, जस्तै `azd provision --preview` र `azd provision --preview -e production`
- **🧭 कार्यशालाको प्रवाह** अब सिक्नेहरूले Codespaces, dev container वा स्थानीय क्लोनमा प्रयोगशाला पूरा गर्न सक्ने गरी अद्यावधिक गरियो; Codespaces मात्र चलाउने अनुमान गरिएको छैन
- **🔐 प्रमाणीकरणसम्बन्धी मार्गदर्शन** अब AZD कार्यप्रवाहका लागि प्राथमिकताका साथ प्रयोग गर्छ `azd auth login` लाई, र `az login` Azure CLI कमान्डहरू प्रत्यक्ष प्रयोग गर्दा वैकल्पिकका रूपमा राख्छ

#### सुधारहरू
- **🪟 Windows स्थापना कमान्डहरू** हालको स्वरूपमा एकरूप बनाइए `winget` स्थापना मार्गदर्शिकामा प्याकेजको ठूला-साना अक्षरको शैली
- **🐧 Linux स्थापना मार्गदर्शन** असमर्थित डिस्ट्रो-विशिष्ट `azd` प्याकेज व्यवस्थापकका निर्देशनहरूबाट बच्न सच्याइयो र उपयुक्त ठाउँमा रिलिज एसेटतर्फ निर्देशित गरियो
- **📦 AI मोडेलका उदाहरणहरू** पुराना पूर्वनिर्धारित विकल्पहरूबाट, जस्तै `gpt-35-turbo` र `text-embedding-ada-002` हालका उदाहरणहरूतर्फ अद्यावधिक गरिए, जस्तै `gpt-4.1-mini`, `gpt-4.1`, र `text-embedding-3-large`
- **📋 डिप्लोय र निदानसम्बन्धी कोड अंशहरू** लग, स्क्रिप्ट र समस्या निवारणका चरणहरूमा हालका परिवेश तथा स्थिति कमान्ड प्रयोग हुने गरी सच्याइए
- **⚙️ GitHub Actions मार्गदर्शन** बाट अद्यावधिक गरियो `Azure/setup-azd@v1.0.0` मा `Azure/setup-azd@v2`
- **🤖 MCP/Copilot सहमतिसम्बन्धी मार्गदर्शन** बाट अद्यावधिक गरियो `azd mcp consent` मा `azd copilot consent list`

#### सुधार गरियो
- **🧠 AI अध्यायसम्बन्धी मार्गदर्शन** अब प्रिभ्युमा निर्भर हुने `azd ai` व्यवहार, टेनन्टअनुसारको लगइन, हालको एक्सटेन्सन प्रयोग र अद्यावधिक गरिएको मोडेल डिप्लोयसम्बन्धी सिफारिसहरू अझ राम्रोसँग व्याख्या गर्छ
- **🧪 कार्यशालाका निर्देशनहरू** अब अभ्यासमा आधारित प्रयोगशालाका लागि अझ यथार्थपरक संस्करण उदाहरण र परिवेश सेटअपसम्बन्धी स्पष्ट भाषा प्रयोग गर्छन्
- **📈 उत्पादन र समस्या निवारणसम्बन्धी डकुमेन्टहरू** अब हालका अनुगमन, फलब्याक मोडेल र लागत तहका उदाहरणहरूसँग अझ राम्रोसँग मेल खान्छन्

#### अपडेट गरिएका फाइलहरू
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

#### AZD AI CLI कमान्डहरू, सामग्री प्रमाणीकरण र टेम्प्लेट विस्तार
**यो संस्करणले थप्छ `azd ai`, `azd extension`र `azd mcp` सबै AI-सम्बन्धित अध्यायहरूमा कमाण्ड कभरेज, agents.md मा बिग्रिएका लिङ्क र हटाइएका कोडहरू सच्याउँछ, चिटसिट अद्यावधिक गर्छ, र प्रमाणित विवरण तथा नयाँ Azure AI AZD टेम्प्लेटहरू सहितको Example Templates खण्डलाई व्यापक रूपमा परिमार्जन गर्छ.**

#### थपियो
- **🤖 AZD AI CLI कभरेज** ७ वटा फाइलमा (पहिले अध्याय ८ मा मात्र थियो):
  - `docs/chapter-01-foundation/azd-basics.md` — "Extensions and AI Commands" खण्ड थपियो, जसमा परिचय दिइएको छ `azd extension`, `azd ai agent init`र `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` — विकल्प ४: `azd ai agent init` तुलना तालिकासहित (टेम्प्लेट र म्यानिफेस्ट दृष्टिकोण)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` — "AZD Extensions for Foundry" र "Agent-First Deployment" उपखण्डहरू
  - `docs/chapter-05-multi-agent/README.md` — Quick Start मा अब टेम्प्लेट र म्यानिफेस्टमा आधारित दुवै डिप्लोयमेन्ट मार्ग देखाइन्छ
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — Deploy खण्डमा अब समावेश छ `azd ai agent init` विकल्प
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` — "AZD AI Extension Commands for Diagnostics" उपखण्ड
  - `resources/cheat-sheet.md` — नयाँ "AI & Extensions Commands" खण्ड, जसमा समावेश छन् `azd extension`, `azd ai agent init`, `azd mcp`र `azd infra generate`
- **📦 नयाँ AZD AI उदाहरण टेम्प्लेटहरू** मा `microsoft-foundry-integration.md`:
  - **azure-search-openai-demo-csharp** — Blazor WebAssembly, Semantic Kernel र भ्वाइस च्याट समर्थनसहितको .NET RAG च्याट
  - **azure-search-openai-demo-java** — ACA प्रयोग गर्ने Langchain4J मा आधारित Java RAG च्याट/AKS डिप्लोयमेन्ट विकल्पहरू
  - **contoso-creative-writer** — Azure AI Agent Service, Bing Grounding र Prompty प्रयोग गर्ने बहु-एजेन्ट सिर्जनात्मक लेखन एप
  - **serverless-chat-langchainjs** — Azure Functions + LangChain.js + Cosmos DB प्रयोग गर्ने सर्भरलेस RAG, Ollama स्थानीय विकास समर्थनसहित
  - **chat-with-your-data-solution-accelerator** — प्रशासन पोर्टल, Teams एकीकरण र PostgreSQL सहितको उद्यमस्तरीय RAG एक्सेलेरेटर/Cosmos DB विकल्पहरू
  - **azure-ai-travel-agents** — .NET, Python, Java र TypeScript मा सर्भरहरू भएको बहु-एजेन्ट MCP अर्केस्ट्रेसन सन्दर्भ एप
  - **azd-ai-starter** — न्यूनतम Azure AI पूर्वाधार Bicep स्टार्टर टेम्प्लेट
  - **🔗 Awesome AZD AI Gallery लिङ्क** — सन्दर्भ [awesome-azd AI ग्यालरी](https://azure.github.io/awesome-azd/?tags=ai) (८०+ टेम्प्लेटहरू)

#### सच्याइयो
- **🔗 agents.md नेभिगेसन**: अघिल्लो/अर्को लिङ्कहरू अब अध्याय २ README पाठहरूको क्रमसँग मेल खान्छन् (Microsoft Foundry Integration → Agents → AI Model Deployment)
- **🔗 agents.md का बिग्रिएका लिङ्कहरू**: `production-ai-practices.md` सच्याइयो `../chapter-08-production/production-ai-practices.md` (३ ठाउँमा)
- **📦 agents.md मा हटाइएको कोड**: प्रतिस्थापन गरियो `opencensus` को सट्टा `azure-monitor-opentelemetry` + OpenTelemetry SDK
- **🐛 agents.md मा अमान्य API**: सारियो `max_tokens` बाट `create_agent()` मा `create_run()` को रूपमा `max_completion_tokens`
- **🔢 agents.md टोकन गणना**: प्रतिस्थापन गरियो: मोटामोटी `len//4` अनुमानको सट्टा `tiktoken.encoding_for_model()`
- **azure-search-openai-demo**: सेवाहरू "Cognitive Search + App Service" बाट "Azure AI Search + Azure Container Apps" मा सच्याइयो (पूर्वनिर्धारित होस्ट अक्टोबर २०२४ मा परिवर्तन भएको थियो)
- **contoso-chat**: विवरणलाई Azure AI Foundry + Prompty उल्लेख हुने गरी अद्यावधिक गरियो, जुन रिपोजिटरीको वास्तविक शीर्षक र प्रविधि स्ट्याकसँग मेल खान्छ

#### हटाइयो
- **ai-document-processing**: काम नगर्ने टेम्प्लेट सन्दर्भ हटाइयो (रिपोजिटरी AZD टेम्प्लेटका रूपमा सार्वजनिक रूपमा पहुँचयोग्य छैन)

#### सुधारियो
- **📝 agents.md अभ्यासहरू**: अभ्यास १ मा अब अपेक्षित आउटपुट र देखाइन्छ `azd monitor` चरण; अभ्यास २ मा पूरा `FunctionTool` दर्ता कोड समावेश छ; अभ्यास ३ मा अस्पष्ट निर्देशनको सट्टा ठोस `prepdocs.py` कमाण्डहरू राखिएका छन्
- **📚 agents.md स्रोतहरू**: कागजातका लिङ्कहरू हालको Azure AI Agent Service कागजात र क्विकस्टार्टमा अद्यावधिक गरियो
- **📋 agents.md को Next Steps तालिका**: अध्यायको पूर्ण कभरेजका लागि AI Workshop Lab लिङ्क थपियो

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

#### पाठ्यक्रम नेभिगेसन सुधार
**यो संस्करणले सुधारिएको तालिका ढाँचासहित README.md अध्याय नेभिगेसनलाई अझ राम्रो बनाउँछ.**

#### परिवर्तन गरियो
- **पाठ्यक्रम नक्सा तालिका**: प्रत्यक्ष पाठ लिङ्क, अवधि अनुमान र जटिलता मूल्याङ्कनसहित सुधार गरियो
- **फोल्डर सफाइ**: अनावश्यक पुराना फोल्डरहरू हटाइयो (deployment/, getting-started/, pre-deployment/, troubleshooting/)
- **लिङ्क प्रमाणीकरण**: पाठ्यक्रम नक्सा तालिकाका २१+ आन्तरिक लिङ्कहरू सबै प्रमाणित गरियो

### [v3.16.0] - 2026-02-05

#### उत्पादन नाम अद्यावधिक
**यो संस्करणले उत्पादनका सन्दर्भहरूलाई Microsoft को हालको ब्रान्डिङअनुसार अद्यावधिक गर्छ.**

#### परिवर्तन गरियो
- **Microsoft Foundry → Microsoft Foundry**: अनुवाद नभएका फाइलहरूमा भएका सबै सन्दर्भहरू अद्यावधिक गरियो
- **Azure AI Agent Service → Foundry Agents**: हालको ब्रान्डिङअनुसार सेवा नाम अद्यावधिक गरियो

#### अद्यावधिक गरिएका फाइलहरू
- `README.md` - मुख्य पाठ्यक्रम ल्यान्डिङ पृष्ठ
- `changelog.md` - संस्करण इतिहास
- `course-outline.md` - पाठ्यक्रम संरचना
- `docs/chapter-02-ai-development/agents.md` - AI एजेन्ट मार्गदर्शिका
- `examples/README.md` - उदाहरणसम्बन्धी कागजात
- `workshop/README.md` - कार्यशाला ल्यान्डिङ पृष्ठ
- `workshop/docs/index.md` - कार्यशाला सूची
- `workshop/docs/instructions/*.md` - कार्यशालाका सबै निर्देशन फाइलहरू

---

### [v3.15.0] - 2026-02-05

#### रिपोजिटरीको ठूलो पुनर्संरचना: अध्यायमा आधारित फोल्डर नामहरू
**यो संस्करणले नेभिगेसनलाई अझ स्पष्ट बनाउन कागजातहरूलाई समर्पित अध्याय फोल्डरहरूमा पुनर्संरचना गर्छ.**

#### फोल्डरको नाम परिवर्तन
पुराना फोल्डरहरूलाई अध्याय नम्बर भएका फोल्डरहरूले प्रतिस्थापन गरेका छन्:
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
| डिप्लोयमेन्टअघिका सबै फाइलहरू | pre-deployment/ | chapter-06-pre-deployment/ |
| समस्या निवारणका सबै फाइलहरू | troubleshooting/ | chapter-07-troubleshooting/ |

#### थपियो
- **📚 अध्यायका README फाइलहरू**: प्रत्येक अध्याय फोल्डरमा README.md सिर्जना गरियो, जसमा समावेश छन्:
  - सिकाइका उद्देश्य र अवधि
  - विवरणसहितको पाठ तालिका
  - द्रुत सुरुआतका कमाण्डहरू
  - अन्य अध्यायहरूमा नेभिगेसन

#### परिवर्तन गरियो
- **🔗 सबै आन्तरिक लिङ्कहरू अद्यावधिक गरियो**: सबै कागजात फाइलमा ७८+ पथहरू अद्यावधिक गरिए
- **🗺मुख्य README.md**: नयाँ अध्याय संरचनासहित पाठ्यक्रम नक्सा अद्यावधिक गरियो
- **📝 examples/README.md**: अध्याय फोल्डरहरूलाई जनाउने क्रस-रेफरेन्सहरू अद्यावधिक गरिए

#### हटाइयो
- पुरानो फोल्डर संरचना (getting-started/, microsoft-foundry/, deployment/, pre-deployment/, troubleshooting/, ai-foundry/)

---

### [v3.14.0] - 2026-02-05

#### रिपोजिटरी पुनर्संरचना: अध्याय नेभिगेसन
**यो संस्करणमा अध्याय नेभिगेसनका README फाइलहरू थपिएका थिए (v3.15.0 ले प्रतिस्थापन गरेको).**

---

### [v3.13.0] - 2026-02-05

#### नयाँ AI एजेन्ट मार्गदर्शिका
**यो संस्करणले Azure Developer CLI प्रयोग गरी AI एजेन्टहरू डिप्लोय गर्ने विस्तृत मार्गदर्शिका थप्छ.**

#### थपियो
- **🤖 docs/microsoft-foundry/agents.md**: पूर्ण मार्गदर्शिकामा समावेश छन्:
  - AI एजेन्टहरू के हुन् र तिनीहरू च्याटबटभन्दा कसरी फरक छन्
  - तीनवटा द्रुत-सुरुआत एजेन्ट टेम्प्लेटहरू (Foundry Agents, Prompty, RAG)
  - एजेन्ट आर्किटेक्चरका ढाँचाहरू (एकल एजेन्ट, RAG, बहु-एजेन्ट)
  - उपकरणको कन्फिगरेसन र अनुकूलन
  - अनुगमन र मेट्रिक्स ट्र्याकिङ
  - लागतसम्बन्धी विचार र अनुकूलन
  - समस्या निवारणका सामान्य अवस्थाहरू
  - सफलताका मापदण्डसहितका तीनवटा प्रयोगात्मक अभ्यास

#### सामग्रीको संरचना
- **परिचय**: सुरुआतीहरूका लागि एजेन्टका अवधारणाहरू
- **द्रुत सुरुआत**: प्रयोग गरी एजेन्टहरू डिप्लोय गर्नुहोस् `azd init --template get-started-with-ai-agents`
- **आर्किटेक्चर ढाँचाहरू**: एजेन्ट ढाँचाका दृश्यात्मक रेखाचित्रहरू
- **कन्फिगरेसन**: उपकरण सेटअप र वातावरणीय चरहरू
- **अनुगमन**: Application Insights एकीकरण
- **अभ्यासहरू**: क्रमिक व्यावहारिक सिकाइ (प्रत्येक २०–४५ मिनेट)

---

### [v3.12.0] - 2026-02-05

#### DevContainer वातावरण अद्यावधिक
**यो संस्करणले AZD सिकाइ अनुभवका लागि आधुनिक उपकरण र अझ राम्रो पूर्वनिर्धारित सेटिङसहित विकास कन्टेनरको कन्फिगरेसन अद्यावधिक गर्छ.**

#### परिवर्तन गरियो
- **🐳 आधार छवि**: बाट अद्यावधिक गरियो `python:3.12-bullseye` मा `python:3.12-bookworm` (नवीनतम Debian स्थिर संस्करण)
- **📛 कन्टेनरको नाम**: स्पष्टताका लागि "Python 3" बाट "AZD for Beginners" मा नाम परिवर्तन गरियो

#### थपियो
- **🔧 नयाँ Dev Container सुविधाहरू**:
  - `azure-cli` Bicep समर्थन सक्षम पारिएको
  - `node:20` (AZD टेम्प्लेटका लागि LTS संस्करण)
  - `github-cli` टेम्प्लेट व्यवस्थापनका लागि
  - `docker-in-docker` कन्टेनर एप डिप्लोयमेन्टका लागि

- **🔌 पोर्ट फर्वार्डिङ**: सामान्य विकासका लागि पूर्वकन्फिगर गरिएका पोर्टहरू:
  - 8000 (MkDocs पूर्वावलोकन)
  - 3000 (वेब एपहरू)
  - 5000 (Python Flask)
  - 8080 (API हरू)

- **🧩 नयाँ VS Code एक्स्टेन्सनहरू**:
  - `ms-python.vscode-pylance` - सुधारिएको Python IntelliSense
  - `ms-azuretools.vscode-azurefunctions` - Azure Functions समर्थन
  - `ms-azuretools.vscode-docker` - Docker समर्थन
  - `ms-azuretools.vscode-bicep` - Bicep भाषा समर्थन
  - `ms-azure-devtools.azure-resource-groups` - Azure स्रोत व्यवस्थापन
  - `yzhang.markdown-all-in-one` - Markdown सम्पादन
  - `DavidAnson.vscode-markdownlint` - Markdown linting
  - `bierner.markdown-mermaid` - Mermaid रेखाचित्र समर्थन
  - `redhat.vscode-yaml` - YAML समर्थन (azure.yaml का लागि)
  - `eamodio.gitlens` - Git दृश्यावलोकन
  - `mhutchie.git-graph` - Git इतिहास

- **⚙VS Code सेटिङहरू**: Python इन्टरप्रिटर, सेभ गर्दा ढाँचा मिलाउने, र खाली ठाउँ हटाउने कार्यका लागि पूर्वनिर्धारित सेटिङहरू थपियो

- **📦 अद्यावधिक गरिएको requirements-dev.txt**:
  - MkDocs minify प्लगइन थपियो
  - कोड गुणस्तरका लागि pre-commit थपियो
  - Azure SDK प्याकेजहरू थपिए (azure-identity, azure-mgmt-resource)

#### सच्याइयो
- **सिर्जनापछिको कमाण्ड**: अब कन्टेनर सुरु हुँदा AZD र Azure CLI स्थापना भएको छ कि छैन जाँच गर्छ

---

### [v3.11.0] - 2026-02-05

#### सुरुआतीमैत्री README को व्यापक सुधार
**यो संस्करणले README.md लाई सुरुआतीहरूका लागि अझ पहुँचयोग्य बनाउँछ र AI विकासकर्ताहरूका लागि आवश्यक स्रोतहरू थप्छ.**

#### थपियो
- **🆚 Azure CLI र AZD बीचको तुलना**: व्यावहारिक उदाहरणसहित प्रत्येक उपकरण कहिले प्रयोग गर्ने भन्ने स्पष्ट व्याख्या
- **🌟 Awesome AZD लिङ्कहरू**: समुदायको टेम्प्लेट ग्यालरी र योगदान स्रोतहरूमा प्रत्यक्ष लिङ्कहरू:
  - [Awesome AZD ग्यालरी](https://azure.github.io/awesome-azd/) - डिप्लोय गर्न तयार २००+ टेम्प्लेटहरू
  - [टेम्प्लेट पेस गर्नुहोस्](https://github.com/Azure/awesome-azd/issues) - समुदायमा योगदान
- **🎯 द्रुत सुरुआत मार्गदर्शिका**: सुरुआतका लागि सरलीकृत ३-चरण खण्ड (स्थापना → लगइन → डिप्लोय)
- **📊 अनुभवमा आधारित नेभिगेसन तालिका**: विकासकर्ताको अनुभवअनुसार कहाँबाट सुरु गर्ने भन्ने स्पष्ट मार्गदर्शन

#### परिवर्तन गरियो
- **README संरचना**: क्रमिक रूपमा जानकारी प्रस्तुत गर्न पुनःव्यवस्थित गरियो—मुख्य जानकारी पहिले
- **परिचय खण्ड**: पूर्ण सुरुआतीहरूलाई "The Magic of `azd up`" को व्याख्या गर्न पुनर्लेखन गरियो
- **दोहोरिएको सामग्री हटाइयो**: दोहोरो समस्या निवारण खण्ड हटाइयो
- **समस्या समाधानका आदेशहरू**: मान्य `azd logs` प्रयोग गर्न `azd monitor --logs` सन्दर्भ सच्याइयो

#### सच्याइयो
- **🔐 प्रमाणीकरण आदेशहरू**: cheat-sheet.md मा `azd auth login` र `azd auth logout` थपियो
- **अमान्य आदेश सन्दर्भहरू**: README को समस्या समाधान खण्डबाट बाँकी `azd logs` हटाइयो

#### टिप्पणीहरू
- **दायरा**: परिवर्तनहरू मुख्य README.md र resources/cheat-sheet.md मा लागू गरियो
- **लक्षित पाठकवर्ग**: विशेष गरी AZD मा नयाँ विकासकर्ताहरूलाई लक्षित गरी सुधारहरू गरियो

---

### [v3.10.0] - 2026-02-05

#### Azure Developer CLI आदेश शुद्धता अद्यावधिक
**यस संस्करणले दस्तावेजभरि नभएका AZD आदेशहरू सच्याउँछ, जसले गर्दा सबै कोड उदाहरणहरूले मान्य Azure Developer CLI सिन्ट्याक्स प्रयोग गर्छन्।**

#### सच्याइयो
- **🔧 नभएका AZD आदेशहरू हटाइयो**: अमान्य आदेशहरूको विस्तृत लेखाजोखा र सुधार:
  - `azd logs` (अस्तित्वमा छैन) → `azd monitor --logs` वा Azure CLI विकल्पहरूले प्रतिस्थापन गरियो
  - `azd service` उपआदेशहरू (अस्तित्वमा छैनन्) → `azd show` र Azure CLI ले प्रतिस्थापन गरियो
  - `azd infra import/export/validate` (अस्तित्वमा छैनन्) → हटाइयो वा मान्य विकल्पहरूले प्रतिस्थापन गरियो
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` फ्ल्यागहरू (अस्तित्वमा छैनन्) → हटाइयो
  - `azd provision --what-if/--rollback` फ्ल्यागहरू (अस्तित्वमा छैनन्) → `--preview` प्रयोग गर्न अद्यावधिक गरियो
  - `azd config validate` (अस्तित्वमा छैन) → `azd config list` ले प्रतिस्थापन गरियो
  - `azd info`, `azd history`, `azd metrics` (अस्तित्वमा छैनन्) → हटाइयो

- **📚 आदेश सुधारसहित अद्यावधिक गरिएका फाइलहरू**:
  - `resources/cheat-sheet.md`: आदेश सन्दर्भमा ठूलो परिमार्जन
  - `docs/deployment/deployment-guide.md`: रोलब्याक र डिप्लोयमेन्ट रणनीतिहरू सच्याइयो
  - `docs/troubleshooting/debugging.md`: लग विश्लेषण खण्डहरू सच्याइयो
  - `docs/troubleshooting/common-issues.md`: समस्या समाधानका आदेशहरू अद्यावधिक गरियो
  - `docs/troubleshooting/ai-troubleshooting.md`: AZD डिबगिङ खण्ड सच्याइयो
  - `docs/getting-started/azd-basics.md`: अनुगमन आदेशहरू सच्याइयो
  - `docs/getting-started/first-project.md`: अनुगमन र डिबगिङका उदाहरणहरू अद्यावधिक गरियो
  - `docs/getting-started/installation.md`: मद्दत र संस्करणका उदाहरणहरू सच्याइयो
  - `docs/pre-deployment/application-insights.md`: लग हेर्ने आदेशहरू सच्याइयो
  - `docs/pre-deployment/coordination-patterns.md`: एजेन्ट डिबगिङ आदेशहरू सच्याइयो

- **📝 संस्करण सन्दर्भ अद्यावधिक गरियो**: 
  - `docs/getting-started/installation.md`: स्थिर `1.5.0` संस्करणलाई विमोचन पृष्ठको लिङ्कसहित सामान्य `1.x.x` ले प्रतिस्थापन गरियो

#### परिवर्तन गरियो
- **रोलब्याक रणनीतिहरू**: Git-आधारित रोलब्याक प्रयोग हुने गरी दस्तावेज अद्यावधिक गरियो (AZD मा आन्तरिक रोलब्याक सुविधा छैन)
- **लग हेर्ने कार्य**: `azd logs` सन्दर्भहरूलाई `azd monitor --logs`, `azd monitor --live` र Azure CLI आदेशहरूले प्रतिस्थापन गरियो
- **कार्यसम्पादन खण्ड**: नभएका समानान्तर/वृद्धिशील डिप्लोयमेन्ट फ्ल्यागहरू हटाइयो र मान्य विकल्पहरू दिइयो

#### प्राविधिक विवरणहरू
- **मान्य AZD आदेशहरू**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- **मान्य azd monitor फ्ल्यागहरू**: `--live`, `--logs`, `--overview`
- **हटाइएका सुविधाहरू**: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### टिप्पणीहरू
- **पुष्टिकरण**: Azure Developer CLI v1.23.x विरुद्ध आदेशहरू मान्य ठहरिए

---

### [v3.9.0] - 2026-02-05

#### कार्यशाला सम्पन्नता र दस्तावेज गुणस्तर अद्यावधिक
**यस संस्करणले अन्तरक्रियात्मक कार्यशाला मोड्युलहरू पूरा गर्छ, दस्तावेजका सबै बिग्रिएका लिङ्कहरू सच्याउँछ, र Microsoft AZD प्रयोग गर्ने AI विकासकर्ताहरूका लागि समग्र सामग्रीको गुणस्तर सुधार्छ।**

#### थपियो
- **📝 CONTRIBUTING.md**: नयाँ योगदान दिशानिर्देश दस्तावेज, जसमा समावेश छन्:
  - समस्याहरू रिपोर्ट गर्ने र परिवर्तन प्रस्ताव गर्ने स्पष्ट निर्देशनहरू
  - नयाँ सामग्रीका लागि दस्तावेज मापदण्डहरू
  - कोड उदाहरणका दिशानिर्देशहरू र कमिट सन्देशका परम्पराहरू
  - समुदायमा सहभागितासम्बन्धी जानकारी

#### पूरा गरियो
- **🎯 कार्यशाला मोड्युल 7 (समापन)**: पूर्ण रूपमा पूरा गरिएको समापन मोड्युल, जसमा समावेश छन्:
  - कार्यशालाका उपलब्धिहरूको विस्तृत सारांश
  - AZD, टेम्प्लेटहरू र Microsoft Foundry समेट्ने मुख्य अवधारणाहरूमा दक्षता हासिल गरेको खण्ड
  - सिकाइ यात्रालाई निरन्तरता दिनका लागि सिफारिसहरू
  - कठिनाइको स्तरसहितका कार्यशाला चुनौती अभ्यासहरू
  - समुदायका प्रतिक्रिया र सहयोगका लिङ्कहरू

- **📚 कार्यशाला मोड्युल 3 (विश्लेषण)**: सिकाइका उद्देश्यहरू अद्यावधिक गरियो, जसमा समावेश छन्:
  - MCP सर्भरहरूसहित GitHub Copilot सक्रिय गर्ने मार्गदर्शन
  - AZD टेम्प्लेट फोल्डर संरचनाको बुझाइ
  - पूर्वाधार-कोडका रूपमा (Bicep) सङ्गठनका ढाँचाहरू
  - प्रयोगात्मक प्रयोगशालाका निर्देशनहरू

- **🔧 कार्यशाला मोड्युल 6 (स्रोत हटाउने)**: पूरा गरियो, जसमा समावेश छन्:
  - स्रोत सफाइ र लागत व्यवस्थापनका उद्देश्यहरू
  - पूर्वाधार सुरक्षित रूपमा हटाउन `azd down` को प्रयोग
  - सफ्ट-डिलिट गरिएका संज्ञानात्मक सेवाहरू पुनःप्राप्त गर्ने मार्गदर्शन
  - GitHub Copilot र Azure Portal अन्वेषणका लागि बोनस प्रोत्साहनहरू

#### सच्याइयो
- **🔗 बिग्रिएका लिङ्कहरू सच्याइयो**: 15+ बिग्रिएका आन्तरिक दस्तावेज लिङ्कहरू समाधान गरियो:
  - `docs/ai-foundry/ai-model-deployment.md`: microsoft-foundry-integration.md का पथहरू सच्याइयो
  - `docs/troubleshooting/ai-troubleshooting.md`: ai-model-deployment.md र production-ai-practices.md का पथहरू सच्याइयो
  - `docs/getting-started/first-project.md`: अस्तित्वमा नभएको cicd-integration.md लाई deployment-guide.md ले प्रतिस्थापन गरियो
  - `examples/retail-scenario.md`: FAQ र समस्या समाधान मार्गदर्शिकाका पथहरू सच्याइयो
  - `examples/container-app/microservices/README.md`: पाठ्यक्रम गृहपृष्ठ र डिप्लोयमेन्ट मार्गदर्शिकाका पथहरू सच्याइयो
  - `resources/faq.md` र `resources/glossary.md`: AI अध्यायका सन्दर्भहरू अद्यावधिक गरियो
  - `course-outline.md`: प्रशिक्षक मार्गदर्शिका र AI कार्यशाला प्रयोगशालाका सन्दर्भहरू सच्याइयो

- **📅 कार्यशाला स्थिति ब्यानर**: "निर्माणाधीन" बाट फेब्रुअरी 2026 मितिसहित सक्रिय कार्यशाला स्थितिमा अद्यावधिक गरियो

- **🔗 कार्यशाला नेभिगेसन**: अस्तित्वमा नभएको lab-1-azd-basics फोल्डरतर्फ सङ्केत गर्ने कार्यशाला README.md का बिग्रिएका नेभिगेसन लिङ्कहरू सच्याइयो

#### परिवर्तन गरियो
- **कार्यशाला प्रस्तुति**: "निर्माणाधीन" चेतावनी हटाइयो; कार्यशाला अब पूरा भएको र प्रयोगका लागि तयार छ
- **नेभिगेसन एकरूपता**: सबै कार्यशाला मोड्युलहरूमा उपयुक्त अन्तर-मोड्युल नेभिगेसन सुनिश्चित गरियो
- **सिकाइ मार्गका सन्दर्भहरू**: सही microsoft-foundry पथहरू प्रयोग गर्ने गरी अध्यायका परस्पर-सन्दर्भहरू अद्यावधिक गरियो

#### प्रमाणीकरण गरियो
- ✅ सबै अंग्रेजी markdown फाइलहरूमा मान्य आन्तरिक लिङ्कहरू छन्
- ✅ कार्यशाला मोड्युल 0-7 सिकाइ उद्देश्यहरूसहित पूरा छन्
- ✅ अध्याय र मोड्युलहरूबीचको नेभिगेसन सही रूपमा काम गर्छ
- ✅ Microsoft AZD प्रयोग गर्ने AI विकासकर्ताहरूका लागि सामग्री उपयुक्त छ
- ✅ सुरुआती प्रयोगकर्तामैत्री भाषा र संरचना निरन्तर कायम राखिएको छ
- ✅ CONTRIBUTING.md ले समुदायका योगदानकर्ताहरूलाई स्पष्ट मार्गदर्शन दिन्छ

#### प्राविधिक कार्यान्वयन
- **लिङ्क प्रमाणीकरण**: स्वचालित PowerShell स्क्रिप्टले सबै .md आन्तरिक लिङ्कहरू जाँच गर्‍यो
- **सामग्री लेखाजोखा**: कार्यशाला पूर्णता र सुरुआती प्रयोगकर्ताका लागि उपयुक्तताको म्यानुअल समीक्षा
- **नेभिगेसन प्रणाली**: अध्याय र मोड्युलका एकरूप नेभिगेसन ढाँचाहरू लागू गरियो

#### टिप्पणीहरू
- **दायरा**: परिवर्तनहरू अंग्रेजी दस्तावेजमा मात्र लागू गरियो
- **अनुवादहरू**: यस संस्करणमा अनुवाद फोल्डरहरू अद्यावधिक गरिएनन् (स्वचालित अनुवाद पछि मिलाइनेछ)
- **कार्यशालाको अवधि**: पूरा कार्यशालाले अब 3-4 घण्टाको प्रयोगात्मक सिकाइ प्रदान गर्छ

---

### [v3.8.0] - 2025-11-19

#### उन्नत दस्तावेज: अनुगमन, सुरक्षा र बहु-एजेन्ट ढाँचाहरू
**यस संस्करणले उत्पादन डिप्लोयमेन्टका लागि Application Insights एकीकरण, प्रमाणीकरणका ढाँचाहरू र बहु-एजेन्ट समन्वयसम्बन्धी विस्तृत A-ग्रेड पाठहरू थप्छ।**

#### थपियो
- **📊 Application Insights एकीकरण पाठ**: `docs/pre-deployment/application-insights.md` मा:
  - स्वचालित प्रावधानसहित AZD-केन्द्रित डिप्लोयमेन्ट
  - Application Insights + Log Analytics का लागि पूर्ण Bicep टेम्प्लेटहरू
  - अनुकूलित टेलिमेट्रीसहित कार्यशील Python एप्लिकेसनहरू (1,200+ लाइन)
  - AI/LLM अनुगमन ढाँचाहरू (Microsoft Foundry Models टोकन/लागत अनुगमन)
  - 6 वटा Mermaid रेखाचित्र (आर्किटेक्चर, वितरित ट्रेसिङ, टेलिमेट्री प्रवाह)
  - 3 वटा प्रयोगात्मक अभ्यास (अलर्टहरू, ड्यासबोर्डहरू, AI अनुगमन)
  - Kusto क्वेरीका उदाहरणहरू र लागत अनुकूलन रणनीतिहरू
  - प्रत्यक्ष मेट्रिक्स स्ट्रिमिङ र वास्तविक-समय डिबगिङ
  - उत्पादन-तयार ढाँचाहरूसहित 40-50 मिनेटको सिकाइ समय

- **🔐 प्रमाणीकरण र सुरक्षा ढाँचासम्बन्धी पाठ**: `docs/getting-started/authsecurity.md` मा:
  - 3 वटा प्रमाणीकरण ढाँचाहरू (कनेक्सन स्ट्रिङहरू, Key Vault, व्यवस्थित पहिचान)
  - सुरक्षित डिप्लोयमेन्टका लागि पूर्ण Bicep पूर्वाधार टेम्प्लेटहरू
  - Azure SDK एकीकरणसहितको Node.js एप्लिकेसन कोड
  - 3 वटा पूर्ण अभ्यासहरू (व्यवस्थित पहिचान सक्षम गर्ने, प्रयोगकर्ता-नियुक्त पहिचान, Key Vault रोटेसन)
  - सुरक्षा सर्वोत्तम अभ्यासहरू र RBAC कन्फिगरेसनहरू
  - समस्या समाधान मार्गदर्शिका र लागत विश्लेषण
  - उत्पादन-तयार पासवर्डरहित प्रमाणीकरण ढाँचाहरू

- **🤖 बहु-एजेन्ट समन्वय ढाँचासम्बन्धी पाठ**: `docs/pre-deployment/coordination-patterns.md` मा:
  - 5 वटा समन्वय ढाँचाहरू (क्रमिक, समानान्तर, पदानुक्रमिक, घटना-सञ्चालित, सहमति)
  - पूर्ण संयोजक सेवा कार्यान्वयन (Python/Flask, 1,500+ लाइन)
  - 3 वटा विशेषीकृत एजेन्ट कार्यान्वयन (अनुसन्धानकर्ता, लेखक, सम्पादक)
  - सन्देश कतार व्यवस्थापनका लागि Service Bus एकीकरण
  - वितरित प्रणालीका लागि Cosmos DB अवस्था व्यवस्थापन
  - एजेन्ट अन्तरक्रियाहरू देखाउने 6 वटा Mermaid रेखाचित्र
  - 3 वटा उन्नत अभ्यासहरू (टाइमआउट व्यवस्थापन, पुनःप्रयास तर्क, सर्किट ब्रेकर)
  - अनुकूलन रणनीतिसहित लागत विवरण ($240-565/महिना)
  - अनुगमनका लागि Application Insights एकीकरण

#### विस्तार गरियो
- **डिप्लोयमेन्टपूर्व अध्याय**: अब यसमा विस्तृत अनुगमन र समन्वय ढाँचाहरू समावेश छन्
- **सुरुआत अध्याय**: व्यावसायिक प्रमाणीकरण ढाँचाहरूसहित विस्तार गरियो
- **उत्पादन तयारी**: सुरक्षादेखि अवलोकनीयतासम्मको पूर्ण समेटाइ
- **पाठ्यक्रम रूपरेखा**: अध्याय 3 र 6 मा नयाँ पाठहरू उल्लेख गर्न अद्यावधिक गरियो

#### परिवर्तन गरियो
- **सिकाइको क्रमिकता**: पाठ्यक्रमभरि सुरक्षा र अनुगमनको अझ राम्रो एकीकरण
- **दस्तावेज गुणस्तर**: नयाँ पाठहरूमा एकरूप A-ग्रेड मापदण्डहरू (95-97%)
- **उत्पादन ढाँचाहरू**: उद्यमस्तरीय डिप्लोयमेन्टका लागि सुरुदेखि अन्त्यसम्मको पूर्ण समेटाइ

#### सुधार गरियो
- **विकासकर्ता अनुभव**: विकासदेखि उत्पादन अनुगमनसम्मको स्पष्ट मार्ग
- **सुरक्षा मापदण्डहरू**: प्रमाणीकरण र गोप्य जानकारी व्यवस्थापनका व्यावसायिक ढाँचाहरू
- **अवलोकनीयता**: AZD सँग Application Insights को पूर्ण एकीकरण
- **AI कार्यभारहरू**: Microsoft Foundry Models र बहु-एजेन्ट प्रणालीका लागि विशेषीकृत अनुगमन

#### प्रमाणीकरण गरियो
- ✅ सबै पाठहरूमा पूर्ण कार्यशील कोड समावेश छ (कोडका टुक्रा मात्र होइन)
- ✅ दृश्यात्मक सिकाइका लागि Mermaid रेखाचित्रहरू (3 पाठमा जम्मा 19)
- ✅ प्रमाणीकरण चरणहरू भएका प्रयोगात्मक अभ्यासहरू (जम्मा 9)
- ✅ `azd up` मार्फत डिप्लोय गर्न सकिने उत्पादन-तयार Bicep टेम्प्लेटहरू
- ✅ लागत विश्लेषण र अनुकूलन रणनीतिहरू
- ✅ समस्या समाधान मार्गदर्शिकाहरू र सर्वोत्तम अभ्यासहरू
- ✅ प्रमाणीकरण आदेशहरूसहित ज्ञान जाँच बिन्दुहरू

#### दस्तावेज ग्रेडिङका नतिजाहरू
- **docs/pre-deployment/application-insights.md**: - विस्तृत अनुगमन मार्गदर्शिका
- **docs/getting-started/authsecurity.md**: - व्यावसायिक सुरक्षा ढाँचाहरू
- **docs/pre-deployment/coordination-patterns.md**: - उन्नत बहु-एजेन्ट आर्किटेक्चरहरू
- **समग्र नयाँ सामग्री**: - एकरूप उच्च-गुणस्तरका मापदण्डहरू

#### प्राविधिक कार्यान्वयन
- **Application Insights**: Log Analytics + अनुकूलित टेलिमेट्री + वितरित ट्रेसिङ
- **प्रमाणीकरण**: व्यवस्थित पहिचान + Key Vault + RBAC ढाँचाहरू
- **बहु-एजेन्ट**: Service Bus + Cosmos DB + Container Apps + संयोजन
- **अनुगमन**: प्रत्यक्ष मेट्रिक्स + Kusto क्वेरीहरू + अलर्टहरू + ड्यासबोर्डहरू
- **लागत व्यवस्थापन**: नमुना छनोट रणनीतिहरू, अवधारण नीतिहरू, बजेट नियन्त्रणहरू

### [v3.7.0] - 2025-11-19

#### दस्तावेज गुणस्तर सुधार र नयाँ Microsoft Foundry Models उदाहरण
**यस संस्करणले भण्डारभरि दस्तावेजको गुणस्तर बढाउँछ र gpt-4.1 च्याट इन्टरफेससहितको पूर्ण Microsoft Foundry Models डिप्लोयमेन्ट उदाहरण थप्छ।**

#### थपियो
- **🤖 Microsoft Foundry Models च्याट उदाहरण**: `examples/azure-openai-chat/` मा कार्यशील कार्यान्वयनसहितको पूर्ण gpt-4.1 डिप्लोयमेन्ट:
  - पूर्ण Microsoft Foundry Models पूर्वाधार (gpt-4.1 मोडेल डिप्लोयमेन्ट)
  - संवाद इतिहाससहितको Python कमान्ड-लाइन च्याट इन्टरफेस
  - सुरक्षित API कुञ्जी भण्डारणका लागि Key Vault एकीकरण
  - टोकन प्रयोग अनुगमन र लागत अनुमान
  - दर सीमित गर्ने र त्रुटि व्यवस्थापन
  - 35-45 मिनेटको डिप्लोयमेन्ट मार्गदर्शिकासहितको विस्तृत README
  - 11 वटा उत्पादन-तयार फाइलहरू (Bicep टेम्प्लेटहरू, Python एप, कन्फिगरेसन)
- **📚 दस्तावेज अभ्यासहरू**: कन्फिगरेसन मार्गदर्शिकामा प्रयोगात्मक अभ्यासहरू थपियो:
  - अभ्यास 1: बहु-वातावरण कन्फिगरेसन (15 मिनेट)
  - अभ्यास 2: गोप्य जानकारी व्यवस्थापनको अभ्यास (10 मिनेट)
  - स्पष्ट सफलता मापदण्ड र प्रमाणीकरण चरणहरू
- **✅ डिप्लोयमेन्ट प्रमाणीकरण**: डिप्लोयमेन्ट मार्गदर्शिकामा प्रमाणीकरण खण्ड थपियो:
  - स्वास्थ्य जाँच प्रक्रियाहरू
  - सफलता मापदण्ड जाँचसूची
  - सबै डिप्लोयमेन्ट आदेशहरूका अपेक्षित नतिजाहरू
  - समस्या समाधानका लागि द्रुत सन्दर्भ

#### विस्तार गरियो
- **examples/README.md**: A-ग्रेड गुणस्तरमा अद्यावधिक गरियो (93%):
  - सबै सान्दर्भिक खण्डहरूमा azure-openai-chat थपियो
  - स्थानीय उदाहरणहरूको सङ्ख्या 3 बाट 4 मा अद्यावधिक गरियो
  - AI एप्लिकेसन उदाहरण तालिकामा थपियो
  - मध्यम स्तरका प्रयोगकर्ताहरूका लागि द्रुत सुरुआतमा समावेश गरियो
  - Microsoft Foundry टेम्प्लेट खण्डमा थपियो
  - तुलना म्याट्रिक्स र प्रविधि पहिचान खण्डहरू अद्यावधिक गरियो
- **दस्तावेजीकरणको गुणस्तर**: कागजात फोल्डरभरि B+ (87%) → A- (92%) मा सुधार:
  - महत्त्वपूर्ण कमान्डका उदाहरणहरूमा अपेक्षित आउटपुटहरू थपियो
  - कन्फिगरेसन परिवर्तनहरूका लागि प्रमाणीकरणका चरणहरू समावेश गरियो
  - व्यावहारिक अभ्यासहरूमार्फत प्रयोगात्मक सिकाइलाई समृद्ध बनाइयो

#### परिवर्तनहरू
- **सिकाइको प्रगति**: मध्यवर्ती तहका सिक्नेहरूका लागि AI उदाहरणहरूको अझ राम्रो एकीकरण
- **दस्तावेजीकरणको संरचना**: स्पष्ट नतिजासहितका थप कार्यमुखी अभ्यासहरू
- **प्रमाणीकरण प्रक्रिया**: मुख्य कार्यप्रवाहहरूमा स्पष्ट सफलताका मापदण्डहरू थपियो

#### सुधारहरू
- **विकासकर्ताको अनुभव**: Microsoft Foundry Models को डिप्लोयमेन्टमा अब 35-45 मिनेट लाग्छ (जटिल विकल्पहरूका लागि 60-90 मिनेटको तुलनामा)
- **लागतको पारदर्शिता**: Microsoft Foundry Models उदाहरणका लागि स्पष्ट लागत अनुमान ($50-200/month)
- **सिकाइको मार्ग**: AI विकासकर्ताहरूका लागि azure-openai-chat मार्फत स्पष्ट सुरुवाती बिन्दु
- **दस्तावेजीकरणका मापदण्डहरू**: अपेक्षित आउटपुटहरू र प्रमाणीकरणका चरणहरूमा एकरूपता

#### प्रमाणीकरण गरियो
- ✅ Microsoft Foundry Models उदाहरण `azd up` सहित पूर्ण रूपमा कार्यशील
- ✅ कार्यान्वयनका सबै 11 फाइलहरू सिन्ट्याक्सका हिसाबले सही
- ✅ README का निर्देशनहरू वास्तविक डिप्लोयमेन्ट अनुभवसँग मेल खान्छन्
- ✅ 8+ स्थानहरूमा दस्तावेजीकरणका लिङ्कहरू अद्यावधिक गरियो
- ✅ उदाहरणहरूको अनुक्रमणिकामा 4 स्थानीय उदाहरणहरू सही रूपमा उल्लेख छन्
- ✅ तालिकाहरूमा दोहोरिएका बाह्य लिङ्कहरू छैनन्
- ✅ नेभिगेसनका सबै सन्दर्भहरू सही छन्

#### प्राविधिक कार्यान्वयन
- **Microsoft Foundry Models को संरचना**: gpt-4.1 + Key Vault + Container Apps ढाँचा
- **सुरक्षा**: Managed Identity का लागि तयार, Key Vault मा गोप्य विवरणहरू
- **अनुगमन**: Application Insights एकीकरण
- **लागत व्यवस्थापन**: टोकन ट्र्याकिङ र प्रयोगको अनुकूलन
- **डिप्लोयमेन्ट**: पूर्ण सेटअपका लागि एउटै `azd up` कमान्ड

### [v3.6.0] - 2025-11-19

#### प्रमुख अद्यावधिक: Container App डिप्लोयमेन्टका उदाहरणहरू
**यस संस्करणमा Azure Developer CLI (AZD) प्रयोग गरेर कन्टेनर अनुप्रयोगहरू डिप्लोय गर्ने व्यापक, उत्पादनका लागि तयार उदाहरणहरू प्रस्तुत गरिएका छन्, जसमा पूर्ण दस्तावेजीकरण र सिकाइको मार्गसँगको एकीकरण समावेश छ।**

#### थपियो
- **🚀 Container App का उदाहरणहरू**: `examples/container-app/` मा नयाँ स्थानीय उदाहरणहरू:
  - [मुख्य मार्गदर्शिका](examples/container-app/README.md): कन्टेनरीकृत डिप्लोयमेन्ट, द्रुत सुरुवात, उत्पादन र उन्नत ढाँचाहरूको पूर्ण अवलोकन
  - [साधारण Flask API](../../examples/container-app/simple-flask-api): स्केल-टु-जीरो, हेल्थ प्रोब, अनुगमन र समस्या निवारणसहितको शुरुआतीहरूका लागि सहज REST API
  - [माइक्रोसर्भिसेस संरचना](../../examples/container-app/microservices): उत्पादनका लागि तयार बहु-सेवा डिप्लोयमेन्ट (API Gateway, Product, Order, User, Notification), एसिन्क्रोनस सन्देश प्रवाह, Service Bus, Cosmos DB, Azure SQL, वितरित ट्रेसिङ, ब्लू-ग्रीन/क्यानरी डिप्लोयमेन्ट
- **उत्तम अभ्यासहरू**: कन्टेनरीकृत कार्यभारका लागि सुरक्षा, अनुगमन, लागत अनुकूलन र CI/CD मार्गदर्शन
- **कोडका नमुनाहरू**: पूर्ण `azure.yaml`, Bicep टेम्प्लेटहरू र बहुभाषिक सेवा कार्यान्वयनहरू (Python, Node.js, C#, Go)
- **परीक्षण र समस्या निवारण**: सुरुदेखि अन्त्यसम्मका परीक्षण परिदृश्यहरू, अनुगमन कमान्डहरू, समस्या निवारण मार्गदर्शन

#### परिवर्तनहरू
- **README.md**: "स्थानीय उदाहरणहरू - कन्टेनर अनुप्रयोगहरू" अन्तर्गत नयाँ Container App उदाहरणहरू देखाउन र तिनमा लिङ्क गर्न अद्यावधिक गरियो
- **examples/README.md**: Container App उदाहरणहरूलाई प्रमुखताका साथ देखाउन, तुलना म्याट्रिक्समा प्रविष्टिहरू थप्न र प्रविधि/संरचनाका सन्दर्भहरू अद्यावधिक गर्न अद्यावधिक गरियो
- **पाठ्यक्रमको रूपरेखा र अध्ययन मार्गदर्शिका**: सम्बन्धित अध्यायहरूमा नयाँ Container App उदाहरणहरू र डिप्लोयमेन्टका ढाँचाहरू उल्लेख गर्न अद्यावधिक गरियो

#### प्रमाणीकरण गरियो
- ✅ सबै नयाँ उदाहरणहरू `azd up` प्रयोग गरेर डिप्लोय गर्न सकिन्छ र उत्तम अभ्यासहरू पालना गर्छन्
- ✅ दस्तावेजीकरणका आन्तरिक लिङ्कहरू र नेभिगेसन अद्यावधिक गरियो
- ✅ उदाहरणहरूले उत्पादनका माइक्रोसर्भिसेससहित शुरुआतीदेखि उन्नत अवस्थासम्मका परिदृश्यहरू समेट्छन्

#### टिप्पणीहरू
- **दायरा**: अंग्रेजी दस्तावेजीकरण र उदाहरणहरू मात्र
- **आगामी चरणहरू**: भविष्यका संस्करणहरूमा थप उन्नत कन्टेनर ढाँचाहरू र CI/CD स्वचालन समावेश गर्दै विस्तार गर्ने

### [v3.5.0] - 2025-11-19

#### उत्पादनको पुनःब्रान्डिङ: Microsoft Foundry
**यस संस्करणमा Microsoft को आधिकारिक पुनःब्रान्डिङ झल्काउँदै, सबै अंग्रेजी दस्तावेजीकरणमा "Microsoft Foundry" बाट "Microsoft Foundry" मा उत्पादनको नाम परिवर्तन गर्ने व्यापक कार्य गरिएको छ।**

#### परिवर्तनहरू
- **🔄 उत्पादनको नाम अद्यावधिक**: "Microsoft Foundry" बाट "Microsoft Foundry" मा पूर्ण पुनःब्रान्डिङ
  - `docs/` फोल्डरभित्रको अंग्रेजी दस्तावेजीकरणभरिका सबै सन्दर्भहरू अद्यावधिक गरियो
  - फोल्डरको नाम परिवर्तन: `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - फाइलको नाम परिवर्तन: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - जम्मा: 7 दस्तावेजीकरण फाइलहरूमा सामग्रीका 23 सन्दर्भहरू अद्यावधिक गरियो

- **📁 फोल्डर संरचनामा परिवर्तनहरू**:
  - `docs/ai-foundry/` को नाम परिवर्तन गरी `docs/microsoft-foundry/` राखियो
  - नयाँ फोल्डर संरचना झल्काउन सबै आन्तरिक सन्दर्भहरू अद्यावधिक गरियो
  - सबै दस्तावेजीकरणमा नेभिगेसन लिङ्कहरू प्रमाणित गरियो

- **📄 फाइलका नाम परिवर्तनहरू**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - नयाँ फाइलनाम देखाउन सबै आन्तरिक लिङ्कहरू अद्यावधिक गरियो

#### अद्यावधिक गरिएका फाइलहरू
- **अध्यायसम्बन्धी दस्तावेजीकरण** (7 फाइलहरू):
  - `docs/microsoft-foundry/ai-model-deployment.md` - नेभिगेसन लिङ्कहरूमा 3 अद्यावधिकहरू
  - `docs/microsoft-foundry/ai-workshop-lab.md` - उत्पादनको नामका 4 सन्दर्भहरू अद्यावधिक गरियो
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - Microsoft Foundry नै प्रयोग भइसकेको (अघिल्ला अद्यावधिकहरूदेखि)
  - `docs/microsoft-foundry/production-ai-practices.md` - 3 सन्दर्भहरू अद्यावधिक गरियो (अवलोकन, समुदायको प्रतिक्रिया, दस्तावेजीकरण)
  - `docs/getting-started/azd-basics.md` - आन्तरिक सन्दर्भका 4 लिङ्कहरू अद्यावधिक गरियो
  - `docs/getting-started/first-project.md` - अध्याय नेभिगेसनका 2 लिङ्कहरू अद्यावधिक गरियो
  - `docs/getting-started/installation.md` - अर्को अध्यायका 2 लिङ्कहरू अद्यावधिक गरियो
  - `docs/troubleshooting/ai-troubleshooting.md` - 3 सन्दर्भहरू अद्यावधिक गरियो (नेभिगेसन, Discord समुदाय)
  - `docs/troubleshooting/common-issues.md` - नेभिगेसनको 1 लिङ्क अद्यावधिक गरियो
  - `docs/troubleshooting/debugging.md` - नेभिगेसनको 1 लिङ्क अद्यावधिक गरियो

- **पाठ्यक्रम संरचनाका फाइलहरू** (2 फाइलहरू):
  - `README.md` - 17 सन्दर्भहरू अद्यावधिक गरियो (पाठ्यक्रमको अवलोकन, अध्यायका शीर्षकहरू, टेम्प्लेट खण्ड, समुदायका अन्तर्दृष्टिहरू)
  - `course-outline.md` - 14 सन्दर्भहरू अद्यावधिक गरियो (अवलोकन, सिकाइका उद्देश्यहरू, अध्यायका स्रोतहरू)

#### प्रमाणीकरण गरियो
- ✅ अंग्रेजी कागजातहरूमा "ai-foundry" फोल्डर पथका बाँकी सन्दर्भहरू शून्य छन्
- ✅ अंग्रेजी कागजातहरूमा "Microsoft Foundry" उत्पादन नामका बाँकी सन्दर्भहरू शून्य छन्
- ✅ नयाँ फोल्डर संरचनामा सबै नेभिगेसन लिङ्कहरू कार्यशील छन्
- ✅ फाइल र फोल्डरका नाम सफलतापूर्वक परिवर्तन गरियो
- ✅ अध्यायहरूबीचका आन्तरिक सन्दर्भहरू प्रमाणित गरियो

#### टिप्पणीहरू
- **दायरा**: परिवर्तनहरू `docs/` फोल्डरभित्रको अंग्रेजी दस्तावेजीकरणमा मात्र लागू गरियो
- **अनुवादहरू**: अनुवाद फोल्डरहरू (`translations/`) यस संस्करणमा अद्यावधिक गरिएनन्
- **कार्यशाला**: कार्यशालाका सामग्रीहरू (`workshop/`) यस संस्करणमा अद्यावधिक गरिएनन्
- **उदाहरणहरू**: उदाहरणका फाइलहरूमा अझै पनि पुरानो नामकरण हुन सक्छ (भविष्यको अद्यावधिकमा सम्बोधन गरिने)
- **बाह्य लिङ्कहरू**: बाह्य URL र GitHub रिपोजिटरीका सन्दर्भहरू यथावत् छन्

#### योगदानकर्ताहरूका लागि स्थानान्तरण मार्गदर्शिका
यदि तपाईंसँग पुरानो संरचनालाई सन्दर्भ गर्ने स्थानीय शाखाहरू वा दस्तावेजीकरण छन् भने:
1. फोल्डरका सन्दर्भहरू अद्यावधिक गर्नुहोस्: `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. फाइलका सन्दर्भहरू अद्यावधिक गर्नुहोस्: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. उत्पादनको नाम बदल्नुहोस्: "Microsoft Foundry" → "Microsoft Foundry"
4. दस्तावेजीकरणका सबै आन्तरिक लिङ्कहरू अझै काम गर्छन् भनी जाँच गर्नुहोस्

---

### [v3.4.0] - 2025-10-24

#### पूर्वावलोकन पूर्वाधार र प्रमाणीकरणमा सुधारहरू
**यस संस्करणमा Azure Developer CLI को नयाँ पूर्वावलोकन सुविधाका लागि व्यापक समर्थन प्रस्तुत गरिएको छ र कार्यशालाका प्रयोगकर्ताहरूको अनुभव सुधार गरिएको छ।**

#### थपियो
- **🧪 azd provision --preview सुविधाको दस्तावेजीकरण**: नयाँ पूर्वाधार पूर्वावलोकन क्षमताको व्यापक विवरण
  - चिटसिटमा कमान्ड सन्दर्भ र प्रयोगका उदाहरणहरू
  - प्रयोगका अवस्थाहरू र फाइदाहरूसहित प्रोभिजनिङ मार्गदर्शिकामा विस्तृत एकीकरण
  - थप सुरक्षित डिप्लोयमेन्ट प्रमाणीकरणका लागि पूर्व-जाँच एकीकरण
  - सुरक्षा-प्रथम डिप्लोयमेन्ट अभ्यासहरू समावेश गरी सुरुवात मार्गदर्शिका अद्यावधिक गरियो
- **🚧 कार्यशालाको स्थिति ब्यानर**: कार्यशालाको विकास स्थिति देखाउने व्यावसायिक HTML ब्यानर
  - प्रयोगकर्तालाई स्पष्ट जानकारी दिन निर्माणका सूचकहरूसहितको ग्रेडियन्ट डिजाइन
  - पारदर्शिताका लागि अन्तिम अद्यावधिकको समय
  - सबै प्रकारका उपकरणमा अनुकूल हुने मोबाइल-रेस्पोन्सिभ डिजाइन

#### सुधारियो
- **पूर्वाधार सुरक्षा**: डिप्लोयमेन्टसम्बन्धी दस्तावेजीकरणभरि पूर्वावलोकन सुविधा एकीकृत गरियो
- **डिप्लोयमेन्टअघिको प्रमाणीकरण**: स्वचालित स्क्रिप्टहरूमा अब पूर्वाधार पूर्वावलोकन परीक्षण समावेश छन्
- **विकासकर्ताको कार्यप्रवाह**: उत्तम अभ्यासका रूपमा पूर्वावलोकन समावेश हुने गरी कमान्ड क्रमहरू अद्यावधिक गरियो
- **कार्यशालाको अनुभव**: सामग्रीको विकास स्थितिबारे प्रयोगकर्ताहरूका लागि स्पष्ट अपेक्षाहरू तोकियो

#### परिवर्तनहरू
- **डिप्लोयमेन्टका उत्तम अभ्यासहरू**: पहिले पूर्वावलोकन गर्ने कार्यप्रवाह अब सिफारिस गरिएको तरिका हो
- **दस्तावेजीकरणको क्रम**: सिकाइ प्रक्रियाको सुरुको चरणमै पूर्वाधार प्रमाणीकरण सारियो
- **कार्यशालाको प्रस्तुति**: विकासको स्पष्ट समयरेखासहित व्यावसायिक स्थिति सञ्चार

#### सुधारहरू
- **सुरक्षा-प्रथम दृष्टिकोण**: अब डिप्लोयमेन्टअघि पूर्वाधार परिवर्तनहरू प्रमाणीकरण गर्न सकिन्छ
- **टोली सहकार्य**: पूर्वावलोकनका नतिजाहरू समीक्षा र स्वीकृतिका लागि साझा गर्न सकिन्छ
- **लागतको सचेतना**: प्रोभिजनिङ गर्नुअघि स्रोतहरूको लागतबारे अझ राम्रो बुझाइ
- **जोखिम न्यूनीकरण**: अग्रिम प्रमाणीकरणमार्फत डिप्लोयमेन्ट असफलताहरू घटाइयो

#### प्राविधिक कार्यान्वयन
- **बहु-दस्तावेजीकरण एकीकरण**: पूर्वावलोकन सुविधालाई 4 प्रमुख फाइलहरूमा दस्तावेजीकरण गरियो
- **कमान्डका ढाँचाहरू**: दस्तावेजीकरणभरि एकरूप सिन्ट्याक्स र उदाहरणहरू
- **उत्तम अभ्यासको एकीकरण**: प्रमाणीकरणका कार्यप्रवाह र स्क्रिप्टहरूमा पूर्वावलोकन समावेश गरियो
- **दृश्य सूचकहरू**: नयाँ सुविधा सजिलै भेट्टाउन स्पष्ट NEW चिह्नहरू

#### कार्यशालाको पूर्वाधार
- **स्थिति सञ्चार**: ग्रेडियन्ट शैलीसहितको व्यावसायिक HTML ब्यानर
- **प्रयोगकर्ताको अनुभव**: विकासको स्पष्ट स्थितिले अन्योल हुन दिँदैन
- **व्यावसायिक प्रस्तुति**: अपेक्षाहरू स्पष्ट पार्दै रिपोजिटरीको विश्वसनीयता कायम राख्छ
- **समयरेखाको पारदर्शिता**: जवाफदेहिताका लागि अक्टोबर 2025 को अन्तिम अद्यावधिक समय

### [v3.3.0] - 2025-09-24

#### उन्नत कार्यशाला सामग्री र अन्तरक्रियात्मक सिकाइ अनुभव
**यस संस्करणमा ब्राउजरमा आधारित अन्तरक्रियात्मक मार्गदर्शिका र संरचित सिकाइ मार्गहरूसहितका व्यापक कार्यशाला सामग्री प्रस्तुत गरिएको छ।**

#### थपियो
- **🎥 अन्तरक्रियात्मक कार्यशाला मार्गदर्शिका**: MkDocs पूर्वावलोकन क्षमतासहितको ब्राउजरमा आधारित कार्यशाला अनुभव
- **📝 संरचित कार्यशाला निर्देशनहरू**: खोजदेखि अनुकूलनसम्मको 7-चरणीय निर्देशित सिकाइ मार्ग
  - 0-परिचय: कार्यशालाको अवलोकन र सेटअप
  - 1-AI-टेम्प्लेट-छनोट: टेम्प्लेट खोज्ने र छनोट गर्ने प्रक्रिया
  - 2-AI-टेम्प्लेट-प्रमाणीकरण: डिप्लोयमेन्ट र प्रमाणीकरणका कार्यविधिहरू
  - 3-AI-टेम्प्लेट-विश्लेषण: टेम्प्लेटको संरचना बुझ्ने
  - 4-AI-टेम्प्लेट-कन्फिगरेसन: कन्फिगरेसन र अनुकूलन
  - 5-AI-टेम्प्लेट-अनुकूलन: उन्नत परिमार्जन र पुनरावृत्तिहरू
  - 6-पूर्वाधार-हटाउने: सफाइ र स्रोत व्यवस्थापन
  - 7-समापन: सारांश र आगामी चरणहरू
- **🛠️ कार्यशालाका उपकरणहरू**: सिकाइ अनुभव समृद्ध बनाउन Material थिमसहितको MkDocs कन्फिगरेसन
- **🎯 प्रयोगात्मक सिकाइ मार्ग**: 3-चरणीय विधि (खोज → डिप्लोयमेन्ट → अनुकूलन)
- **📱 GitHub Codespaces एकीकरण**: विकास वातावरणको सहज सेटअप

#### सुधारियो
- **AI कार्यशाला प्रयोगशाला**: संरचित सिकाइको व्यापक 2-3 घण्टे अनुभवसहित विस्तार गरियो
- **कार्यशाला दस्तावेजीकरण**: नेभिगेसन र दृश्य सहायतासहित व्यावसायिक प्रस्तुति
- **सिकाइको प्रगति**: टेम्प्लेट छनोटदेखि उत्पादन डिप्लोयमेन्टसम्मका स्पष्ट चरणबद्ध निर्देशनहरू
- **विकासकर्ताको अनुभव**: विकासका कार्यप्रवाह सहज बनाउन एकीकृत उपकरणहरू

#### सुधारहरू
- **पहुँचयोग्यता**: खोज, प्रतिलिपि गर्ने सुविधा र थिम बदल्ने विकल्पसहितको ब्राउजरमा आधारित इन्टरफेस
- **आफ्नै गतिमा सिकाइ**: विभिन्न सिकाइ गतिलाई मिल्ने लचिलो कार्यशाला संरचना
- **व्यावहारिक प्रयोग**: वास्तविक संसारका AI टेम्प्लेट डिप्लोयमेन्ट परिदृश्यहरू
- **समुदायसँगको एकीकरण**: कार्यशालाको सहयोग र सहकार्यका लागि Discord एकीकरण

#### कार्यशालाका सुविधाहरू
- **अन्तर्निर्मित खोज**: मुख्य शब्द र पाठहरू छिटो खोज्ने
- **कोड खण्डहरू प्रतिलिपि गर्ने**: सबै कोड उदाहरणहरूमा होभर गर्दा प्रतिलिपि हुने सुविधा
- **थिम बदल्ने सुविधा**: विभिन्न रुचिका लागि डार्क/लाइट मोड समर्थन
- **दृश्य सामग्रीहरू**: बुझाइलाई थप सघाउन स्क्रिनसट र रेखाचित्रहरू
- **सहायता एकीकरण**: समुदायको सहयोगका लागि Discord मा सिधै पहुँच

### [v3.2.0] - 2025-09-17

#### प्रमुख नेभिगेसन पुनर्संरचना र अध्यायमा आधारित सिकाइ प्रणाली
**यस संस्करणमा सम्पूर्ण रिपोजिटरीभरि उन्नत नेभिगेसनसहितको अध्यायमा आधारित व्यापक सिकाइ संरचना प्रस्तुत गरिएको छ।**

#### थपियो
- **📚 अध्यायमा आधारित सिकाइ प्रणाली**: सम्पूर्ण पाठ्यक्रमलाई क्रमिक सिकाइका 8 अध्यायमा पुनर्संरचना गरियो
  - अध्याय 1: आधारभूत ज्ञान र द्रुत सुरुवात (⭐ - 30-45 मिनेट)
  - अध्याय 2: AI-प्रथम विकास (⭐⭐ - 1-2 घण्टा)
  - अध्याय 3: कन्फिगरेसन र प्रमाणीकरण (⭐⭐ - 45-60 मिनेट)
  - अध्याय 4: कोडका रूपमा पूर्वाधार र डिप्लोयमेन्ट (⭐⭐⭐ - 1-1.5 घण्टा)
  - अध्याय 5: बहु-एजेन्ट AI समाधानहरू (⭐⭐⭐⭐ - 2-3 घण्टा)
  - अध्याय 6: डिप्लोयमेन्टअघिको प्रमाणीकरण र योजना (⭐⭐ - 1 घण्टा)
  - अध्याय 7: समस्या निवारण र डिबगिङ (⭐⭐ - 1-1.5 घण्टा)
  - अध्याय 8: उत्पादन र उद्यमका ढाँचाहरू (⭐⭐⭐⭐ - 2-3 घण्टा)
- **📚 व्यापक नेभिगेसन प्रणाली**: सबै दस्तावेजीकरणमा एकरूप नेभिगेसन हेडर र फुटरहरू
- **🎯 प्रगति ट्र्याकिङ**: पाठ्यक्रम पूरा गर्ने जाँचसूची र सिकाइ प्रमाणीकरण प्रणाली
- **🗺️ सिकाइ मार्ग निर्देशन**: अनुभवका फरक स्तर र लक्ष्यहरूका लागि स्पष्ट सुरुवाती बिन्दुहरू
- **🔗 आन्तरिक सन्दर्भमार्फत नेभिगेसन**: सम्बन्धित अध्यायहरू र पूर्वापेक्षाहरूका स्पष्ट लिङ्कहरू

#### सुधारियो
- **README संरचना**: अध्यायमा आधारित व्यवस्थासहित संरचित सिकाइ मञ्चमा रूपान्तरण गरियो
- **दस्तावेजीकरण नेभिगेसन**: अब प्रत्येक पृष्ठमा अध्यायको सन्दर्भ र प्रगति मार्गदर्शन समावेश छ
- **टेम्प्लेट व्यवस्था**: उदाहरणहरू र टेम्प्लेटहरू उपयुक्त सिकाइ अध्यायहरूसँग नक्साङ्कन गरियो
- **स्रोत एकीकरण**: चिटसिट, FAQ र अध्ययन मार्गदर्शिकाहरू सम्बन्धित अध्यायहरूसँग जोडियो
- **कार्यशाला एकीकरण**: प्रयोगात्मक प्रयोगशालाहरूलाई धेरै अध्यायका सिकाइ उद्देश्यहरूसँग नक्साङ्कन गरियो

#### परिवर्तनहरू
- **सिकाइको प्रगति**: रैखिक दस्तावेजीकरणबाट लचिलो अध्यायमा आधारित सिकाइमा रूपान्तरण
- **कन्फिगरेसनको स्थान**: सिकाइको प्रवाह अझ राम्रो बनाउन कन्फिगरेसन मार्गदर्शिकालाई अध्याय ३ मा सारियो
- **AI सामग्रीको एकीकरण**: सिकाइ यात्राभरि AI-विशिष्ट सामग्रीको अझ राम्रो एकीकरण
- **उत्पादन सामग्री**: उद्यमका सिक्नेहरूका लागि उन्नत ढाँचाहरूलाई अध्याय ८ मा एकीकृत गरियो

#### सुधारिएको
- **प्रयोगकर्ता अनुभव**: स्पष्ट नेभिगेसन ब्रेडक्रम्ब र अध्यायको प्रगति सूचकहरू
- **पहुँचयोग्यता**: पाठ्यक्रममा सजिलै अघि बढ्नका लागि एकरूप नेभिगेसन ढाँचाहरू
- **व्यावसायिक प्रस्तुति**: शैक्षिक र कर्पोरेट प्रशिक्षणका लागि उपयुक्त विश्वविद्यालय-शैलीको पाठ्यक्रम संरचना
- **सिकाइको दक्षता**: सुधारिएको संगठनमार्फत सान्दर्भिक सामग्री खोज्न लाग्ने समय घटाइयो

#### प्राविधिक कार्यान्वयन
- **नेभिगेसन हेडरहरू**: ४० भन्दा बढी दस्तावेजीकरण फाइलहरूमा अध्याय नेभिगेसनलाई मानकीकृत गरियो
- **फुटर नेभिगेसन**: प्रगतिको एकरूप मार्गदर्शन र अध्याय पूरा भएको सूचकहरू
- **क्रस-लिङ्किङ**: सम्बन्धित अवधारणाहरू जोड्ने व्यापक आन्तरिक लिङ्किङ प्रणाली
- **अध्याय म्यापिङ**: टेम्प्लेटहरू र उदाहरणहरूलाई सिकाइका उद्देश्यहरूसँग स्पष्ट रूपमा जोडियो

#### अध्ययन मार्गदर्शिकाको सुधार
- **📚 व्यापक सिकाइ उद्देश्यहरू**: ८-अध्याय प्रणालीसँग मेल खाने गरी अध्ययन मार्गदर्शिका पुनर्संरचना गरियो
- **🎯 अध्यायमा आधारित मूल्याङ्कन**: प्रत्येक अध्यायमा विशिष्ट सिकाइ उद्देश्यहरू र व्यावहारिक अभ्यासहरू समावेश छन्
- **📋 प्रगति अनुगमन**: मापनयोग्य नतिजा र पूरा गर्नुपर्ने सूचीसहितको साप्ताहिक सिकाइ तालिका
- **❓ मूल्याङ्कन प्रश्नहरू**: व्यावसायिक नतिजासहित प्रत्येक अध्यायका लागि ज्ञान प्रमाणीकरण प्रश्नहरू
- **🛠️ व्यावहारिक अभ्यासहरू**: वास्तविक परिनियोजन परिदृश्यहरू र समस्या निवारणसहितका हातैले गर्ने गतिविधिहरू
- **📊 सीपको प्रगति**: करियर विकासमा केन्द्रित हुँदै आधारभूत अवधारणादेखि उद्यम ढाँचाहरूसम्मको स्पष्ट उन्नति
- **🎓 प्रमाणीकरण रूपरेखा**: व्यावसायिक विकासका नतिजाहरू र सामुदायिक पहिचान प्रणाली
- **⏱️ समयरेखा व्यवस्थापन**: माइलस्टोन प्रमाणीकरणसहितको संरचित १०-हप्ते सिकाइ योजना

### [v3.1.0] - 2025-09-17

#### सुधारिएको बहु-एजेन्ट AI समाधानहरू
**यो संस्करणले राम्रो एजेन्ट नामकरण र सुधारिएको दस्तावेजीकरणसहित बहु-एजेन्ट रिटेल समाधानलाई सुधार गर्छ।**

#### परिवर्तन गरिएका
- **बहु-एजेन्ट शब्दावली**: स्पष्ट बुझाइका लागि रिटेल बहु-एजेन्ट समाधानभरि "Cora agent" लाई "Customer agent" ले प्रतिस्थापन गरियो
- **एजेन्ट संरचना**: एकरूप "Customer agent" नामकरण प्रयोग गर्न सबै दस्तावेजीकरण, ARM टेम्प्लेटहरू र कोड उदाहरणहरू अद्यावधिक गरियो
- **कन्फिगरेसनका उदाहरणहरू**: अद्यावधिक नामकरण परिपाटीसहित एजेन्ट कन्फिगरेसन ढाँचाहरू आधुनिकीकरण गरियो
- **दस्तावेजीकरणको एकरूपता**: सबै सन्दर्भहरूमा व्यावसायिक, वर्णनात्मक एजेन्ट नामहरू प्रयोग भएको सुनिश्चित गरियो

#### सुधार गरिएका
- **ARM टेम्प्लेट प्याकेज**: Customer agent सन्दर्भहरूसहित retail-multiagent-arm-template अद्यावधिक गरियो
- **संरचना रेखाचित्रहरू**: अद्यावधिक एजेन्ट नामकरणसहित Mermaid रेखाचित्रहरू ताजा गरियो
- **कोडका उदाहरणहरू**: Python क्लासहरू र कार्यान्वयनका उदाहरणहरूमा अब CustomerAgent नामकरण प्रयोग हुन्छ
- **वातावरण चरहरू**: CUSTOMER_AGENT_NAME परिपाटी प्रयोग गर्न सबै परिनियोजन स्क्रिप्टहरू अद्यावधिक गरियो

#### सुधारिएको
- **विकासकर्ताको अनुभव**: दस्तावेजीकरणमा एजेन्टका भूमिका र जिम्मेवारीहरू अझ स्पष्ट
- **उत्पादन तयारी**: उद्यम नामकरण परिपाटीसँग अझ राम्रो मेल
- **सिकाइ सामग्री**: शैक्षिक प्रयोजनका लागि अझ सहज एजेन्ट नामकरण
- **टेम्प्लेटको उपयोगिता**: एजेन्टका कार्यहरू र परिनियोजन ढाँचाहरू बुझ्न अझ सरल

#### प्राविधिक विवरणहरू
- CustomerAgent सन्दर्भहरूसहित Mermaid संरचना रेखाचित्रहरू अद्यावधिक गरियो
- Python उदाहरणहरूमा CoraAgent क्लास नामहरूलाई CustomerAgent ले प्रतिस्थापन गरियो
- "customer" एजेन्ट प्रकार प्रयोग गर्न ARM टेम्प्लेट JSON कन्फिगरेसनहरू परिमार्जन गरियो
- वातावरण चरहरू CORA_AGENT_* बाट CUSTOMER_AGENT_* परिपाटीमा अद्यावधिक गरियो
- सबै परिनियोजन आदेशहरू र कन्टेनर कन्फिगरेसनहरू ताजा गरियो

### [v3.0.0] - 2025-09-12

#### प्रमुख परिवर्तनहरू - AI विकासकर्ता केन्द्रित र Microsoft Foundry एकीकरण
**यो संस्करणले Microsoft Foundry एकीकरणसहित भण्डारलाई AI-केन्द्रित व्यापक सिकाइ स्रोतमा रूपान्तरण गर्छ।**

#### थपिएका
- **🤖 AI-प्रथम सिकाइ मार्ग**: AI विकासकर्ता र इन्जिनियरहरूलाई प्राथमिकता दिँदै पूर्ण पुनर्संरचना
- **Microsoft Foundry एकीकरण मार्गदर्शिका**: AZD लाई Microsoft Foundry सेवाहरूसँग जोड्नका लागि व्यापक दस्तावेजीकरण
- **AI मोडेल परिनियोजन ढाँचाहरू**: मोडेल चयन, कन्फिगरेसन र उत्पादनमा परिनियोजन रणनीतिहरू समेट्ने विस्तृत मार्गदर्शिका
- **AI कार्यशाला प्रयोगशाला**: AI अनुप्रयोगहरूलाई AZD-परिनियोजनयोग्य समाधानहरूमा रूपान्तरण गर्न २-३ घण्टे हातैले गर्ने कार्यशाला
- **उत्पादन AI का उत्कृष्ट अभ्यासहरू**: AI वर्कलोडहरूको विस्तार, अनुगमन र सुरक्षा गर्न तयार उद्यम-स्तरीय ढाँचाहरू
- **AI-विशिष्ट समस्या निवारण मार्गदर्शिका**: Microsoft Foundry Models, Cognitive Services र AI परिनियोजनसम्बन्धी समस्याहरूका लागि व्यापक समस्या निवारण
- **AI टेम्प्लेट ग्यालरी**: जटिलता मूल्याङ्कनसहित Microsoft Foundry टेम्प्लेटहरूको विशेष सङ्कलन
- **कार्यशाला सामग्रीहरू**: हातैले गर्ने प्रयोगशालाहरू र सन्दर्भ सामग्रीसहितको पूर्ण कार्यशाला संरचना

#### सुधार गरिएका
- **README संरचना**: Microsoft Foundry Discord बाट प्राप्त समुदायको रुचिसम्बन्धी ४५% तथ्याङ्कसहित AI विकासकर्तामा केन्द्रित
- **सिकाइ मार्गहरू**: विद्यार्थी र DevOps इन्जिनियरहरूका परम्परागत मार्गसँगै AI विकासकर्ताका लागि समर्पित सिकाइ यात्रा
- **टेम्प्लेट सिफारिसहरू**: azure-search-openai-demo, contoso-chat र openai-chat-app-quickstart लगायतका विशेष AI टेम्प्लेटहरू
- **समुदाय एकीकरण**: AI-विशिष्ट च्यानलहरू र छलफलहरूसहित Discord समुदाय समर्थन सुधारियो

#### सुरक्षा र उत्पादनमा केन्द्रित
- **व्यवस्थित पहिचानका ढाँचाहरू**: AI-विशिष्ट प्रमाणीकरण र सुरक्षा कन्फिगरेसनहरू
- **लागत अनुकूलन**: AI वर्कलोडहरूका लागि टोकन प्रयोग अनुगमन र बजेट नियन्त्रणहरू
- **बहु-क्षेत्रीय परिनियोजन**: विश्वव्यापी AI अनुप्रयोग परिनियोजनका रणनीतिहरू
- **कार्यसम्पादन अनुगमन**: AI-विशिष्ट मेट्रिक्स र Application Insights एकीकरण

#### दस्तावेजीकरणको गुणस्तर
- **रैखिक पाठ्यक्रम संरचना**: शुरुआतीदेखि उन्नत AI परिनियोजन ढाँचाहरूसम्मको तार्किक प्रगति
- **प्रमाणीकरण गरिएका URL हरू**: सबै बाह्य भण्डार लिङ्कहरू जाँच गरी पहुँचयोग्य भएको पुष्टि गरियो
- **पूर्ण सन्दर्भ**: सबै आन्तरिक दस्तावेजीकरण लिङ्कहरू जाँच गरी काम गर्ने अवस्थामा रहेको पुष्टि गरियो
- **उत्पादनका लागि तयार**: वास्तविक संसारका उदाहरणहरूसहित उद्यम परिनियोजन ढाँचाहरू

### [v2.0.0] - 2025-09-09

#### प्रमुख परिवर्तनहरू - भण्डारको पुनर्संरचना र व्यावसायिक सुधार
**यो संस्करणले भण्डारको संरचना र सामग्री प्रस्तुतिमा उल्लेखनीय परिमार्जन गरेको छ।**

#### थपिएका
- **संरचित सिकाइ रूपरेखा**: सबै दस्तावेजीकरण पृष्ठहरूमा अब परिचय, सिकाइ लक्ष्य र सिकाइ नतिजाका खण्डहरू समावेश छन्
- **नेभिगेसन प्रणाली**: निर्देशित सिकाइ प्रगतिका लागि सबै दस्तावेजीकरणमा अघिल्लो/अर्को पाठका लिङ्कहरू थपियो
- **अध्ययन मार्गदर्शिका**: सिकाइ उद्देश्यहरू, अभ्यास र मूल्याङ्कन सामग्रीहरू भएको व्यापक study-guide.md
- **व्यावसायिक प्रस्तुति**: पहुँचयोग्यता र व्यावसायिक रूप सुधार्न सबै इमोजी आइकनहरू हटाइयो
- **सुधारिएको सामग्री संरचना**: सिकाइ सामग्रीको संगठन र प्रवाह सुधारियो

#### परिवर्तन गरिएका
- **दस्तावेजीकरणको ढाँचा**: सिकाइमा केन्द्रित एकरूप संरचनासहित सबै दस्तावेजीकरण मानकीकृत गरियो
- **नेभिगेसन प्रवाह**: सबै सिकाइ सामग्रीमार्फत तार्किक प्रगति लागू गरियो
- **सामग्री प्रस्तुति**: स्पष्ट, व्यावसायिक स्वरूपको सट्टा सजावटी तत्वहरू हटाइयो
- **लिङ्क संरचना**: नयाँ नेभिगेसन प्रणालीलाई समर्थन गर्न सबै आन्तरिक लिङ्कहरू अद्यावधिक गरियो

#### सुधार गरिएका
- **पहुँचयोग्यता**: स्क्रिन रिडरसँग राम्रो अनुकूलताका लागि इमोजीमा निर्भरता हटाइयो
- **व्यावसायिक रूप**: उद्यमस्तरीय सिकाइका लागि उपयुक्त स्वच्छ, शैक्षिक-शैलीको प्रस्तुति
- **सिकाइ अनुभव**: प्रत्येक पाठका लागि स्पष्ट उद्देश्य र नतिजासहितको संरचित पद्धति
- **सामग्री संगठन**: सम्बन्धित विषयहरूबीच अझ राम्रो तार्किक प्रवाह र सम्बन्ध

### [v1.0.0] - 2025-09-09

#### प्रारम्भिक विमोचन - व्यापक AZD सिकाइ भण्डार

#### थपिएका
- **मूल दस्तावेजीकरण संरचना**
  - सुरु गर्नेसम्बन्धी मार्गदर्शिकाहरूको पूर्ण शृङ्खला
  - परिनियोजन र प्रावधानसम्बन्धी व्यापक दस्तावेजीकरण
  - विस्तृत समस्या निवारण स्रोतहरू र डिबगिङ मार्गदर्शिकाहरू
  - परिनियोजनपूर्व प्रमाणीकरण उपकरणहरू र प्रक्रियाहरू

- **सुरु गर्ने मोड्युल**
  - AZD का आधारभूत कुरा: मूल अवधारणा र शब्दावली
  - स्थापना मार्गदर्शिका: प्लेटफर्मअनुसारका सेटअप निर्देशनहरू
  - कन्फिगरेसन मार्गदर्शिका: वातावरण सेटअप र प्रमाणीकरण
  - पहिलो परियोजना ट्युटोरियल: चरणबद्ध रूपमा हातैले गर्ने सिकाइ

- **परिनियोजन र प्रावधान मोड्युल**
  - परिनियोजन मार्गदर्शिका: कार्यप्रवाहको पूर्ण दस्तावेजीकरण
  - प्रावधान मार्गदर्शिका: Bicep मार्फत कोडका रूपमा पूर्वाधार
  - उत्पादन परिनियोजनका उत्कृष्ट अभ्यासहरू
  - बहु-सेवा संरचना ढाँचाहरू

- **परिनियोजनपूर्व प्रमाणीकरण मोड्युल**
  - क्षमता योजना: Azure स्रोत उपलब्धताको प्रमाणीकरण
  - SKU चयन: सेवा तहसम्बन्धी व्यापक मार्गदर्शन
  - उडानपूर्व जाँचहरू: स्वचालित प्रमाणीकरण स्क्रिप्टहरू (PowerShell र Bash)
  - लागत अनुमान र बजेट योजनाका उपकरणहरू

- **समस्या निवारण मोड्युल**
  - सामान्य समस्याहरू: बारम्बार सामना गरिने समस्या र समाधानहरू
  - डिबगिङ मार्गदर्शिका: व्यवस्थित समस्या निवारण विधिहरू
  - उन्नत निदान प्रविधि र उपकरणहरू
  - कार्यसम्पादन अनुगमन र अनुकूलन

- **स्रोत र सन्दर्भहरू**
  - आदेश चिटसिट: आवश्यक आदेशहरूको द्रुत सन्दर्भ
  - शब्दावली: व्यापक शब्दावली र संक्षिप्त रूपहरूको परिभाषा
  - FAQ: सामान्य प्रश्नहरूको विस्तृत उत्तर
  - बाह्य स्रोतका लिङ्कहरू र समुदायसँगको सम्पर्क

- **उदाहरण र टेम्प्लेटहरू**
  - साधारण वेब अनुप्रयोगको उदाहरण
  - स्थिर वेबसाइट परिनियोजन टेम्प्लेट
  - कन्टेनर अनुप्रयोग कन्फिगरेसन
  - डाटाबेस एकीकरण ढाँचाहरू
  - माइक्रोसर्भिसेस संरचनाका उदाहरणहरू
  - सर्भरलेस फङ्सन कार्यान्वयनहरू

#### सुविधाहरू
- **बहु-प्लेटफर्म समर्थन**: Windows, macOS र Linux का लागि स्थापना र कन्फिगरेसन मार्गदर्शिकाहरू
- **विभिन्न सीप स्तरहरू**: विद्यार्थीदेखि व्यावसायिक विकासकर्तासम्मका लागि तयार गरिएको सामग्री
- **व्यावहारिक केन्द्रितता**: हातैले गर्ने उदाहरणहरू र वास्तविक संसारका परिदृश्यहरू
- **व्यापक समेटाइ**: आधारभूत अवधारणादेखि उन्नत उद्यम ढाँचाहरूसम्म
- **सुरक्षा-प्रथम दृष्टिकोण**: सुरक्षा उत्कृष्ट अभ्यासहरूलाई समग्र सामग्रीमा एकीकृत गरिएको
- **लागत अनुकूलन**: लागत-किफायती परिनियोजन र स्रोत व्यवस्थापनका लागि मार्गदर्शन

#### दस्तावेजीकरणको गुणस्तर
- **विस्तृत कोड उदाहरणहरू**: व्यावहारिक, परीक्षण गरिएका कोड नमुनाहरू
- **चरणबद्ध निर्देशनहरू**: स्पष्ट, कार्यान्वयनयोग्य मार्गदर्शन
- **व्यापक त्रुटि व्यवस्थापन**: सामान्य समस्याहरूका लागि समस्या निवारण
- **उत्कृष्ट अभ्यासहरूको एकीकरण**: उद्योगका मापदण्ड र सिफारिसहरू
- **संस्करण अनुकूलता**: नवीनतम Azure सेवा र azd सुविधाहरूसँग अद्यावधिक

## भविष्यका लागि योजनाबद्ध सुधारहरू

### संस्करण 3.1.0 (योजनाबद्ध)
#### AI प्लेटफर्म विस्तार
- **बहु-मोडेल समर्थन**: Hugging Face, Azure Machine Learning र अनुकूलित मोडेलहरूका लागि एकीकरण ढाँचाहरू
- **AI एजेन्ट फ्रेमवर्कहरू**: LangChain, Semantic Kernel र AutoGen परिनियोजनका लागि टेम्प्लेटहरू
- **उन्नत RAG ढाँचाहरू**: Azure AI Search भन्दा बाहिरका भेक्टर डाटाबेस विकल्पहरू (Pinecone, Weaviate आदि)
- **AI अवलोकनीयता**: मोडेल कार्यसम्पादन, टोकन प्रयोग र प्रतिक्रियाको गुणस्तरका लागि सुधारिएको अनुगमन

#### विकासकर्ता अनुभव
- **VS Code एक्सटेन्सन**: एकीकृत AZD + Microsoft Foundry विकास अनुभव
- **GitHub Copilot एकीकरण**: AI-सहायता प्राप्त AZD टेम्प्लेट सिर्जना
- **अन्तरक्रियात्मक ट्युटोरियलहरू**: AI परिदृश्यका लागि स्वचालित प्रमाणीकरणसहित हातैले गर्ने कोडिङ अभ्यासहरू
- **भिडियो सामग्री**: AI परिनियोजनमा केन्द्रित दृश्य माध्यमबाट सिक्नेहरूका लागि पूरक भिडियो ट्युटोरियलहरू

### संस्करण 4.0.0 (योजनाबद्ध)
#### उद्यम AI ढाँचाहरू
- **शासन रूपरेखा**: AI मोडेल शासन, अनुपालन र अडिट ट्रेलहरू
- **बहु-किरायेदार AI**: पृथक AI सेवाहरूसहित धेरै ग्राहकहरूलाई सेवा दिने ढाँचाहरू
- **एज AI परिनियोजन**: Azure IoT Edge र कन्टेनर इन्स्ट्यान्ससँगको एकीकरण
- **हाइब्रिड क्लाउड AI**: AI वर्कलोडका लागि बहु-क्लाउड र हाइब्रिड परिनियोजन ढाँचाहरू

#### उन्नत सुविधाहरू
- **AI पाइपलाइन स्वचालन**: Azure Machine Learning पाइपलाइनहरूसँग MLOps एकीकरण
- **उन्नत सुरक्षा**: शून्य-विश्वास ढाँचाहरू, निजी एन्डपोइन्टहरू र उन्नत खतरा सुरक्षा
- **कार्यसम्पादन अनुकूलन**: उच्च-थ्रुपुट AI अनुप्रयोगका लागि उन्नत ट्युनिङ र स्केलिङ रणनीतिहरू
- **विश्वव्यापी वितरण**: AI अनुप्रयोगका लागि सामग्री वितरण र एज क्यासिङ ढाँचाहरू

### संस्करण 3.0.0 (योजनाबद्ध) - हालको विमोचनले प्रतिस्थापन गरेको
#### प्रस्तावित थपहरू - v3.0.0 मा कार्यान्वयन भइसकेका
- ✅ **AI-केन्द्रित सामग्री**: व्यापक Microsoft Foundry एकीकरण (पूरा भयो)
- ✅ **अन्तरक्रियात्मक ट्युटोरियलहरू**: हातैले गर्ने AI कार्यशाला प्रयोगशाला (पूरा भयो)
- ✅ **उन्नत सुरक्षा मोड्युल**: AI-विशिष्ट सुरक्षा ढाँचाहरू (पूरा भयो)
- ✅ **कार्यसम्पादन अनुकूलन**: AI वर्कलोड ट्युनिङ रणनीतिहरू (पूरा भयो)

### संस्करण 2.1.0 (योजनाबद्ध) - v3.0.0 मा आंशिक रूपमा कार्यान्वयन गरिएको
#### सामान्य सुधारहरू - केही हालको विमोचनमा पूरा भएका
- ✅ **थप उदाहरणहरू**: AI-केन्द्रित परिनियोजन परिदृश्यहरू (पूरा भयो)
- ✅ **विस्तारित FAQ**: AI-विशिष्ट प्रश्न र समस्या निवारण (पूरा भयो)
- **उपकरण एकीकरण**: सुधारिएका IDE र सम्पादक एकीकरण मार्गदर्शिकाहरू
- ✅ **अनुगमन विस्तार**: AI-विशिष्ट अनुगमन र सतर्कता ढाँचाहरू (पूरा भयो)

#### भविष्यका विमोचनका लागि अझै योजनाबद्ध
- **मोबाइलमैत्री दस्तावेजीकरण**: मोबाइल सिकाइका लागि अनुकूलनशील डिजाइन
- **अफलाइन पहुँच**: डाउनलोड गर्न मिल्ने दस्तावेजीकरण प्याकेजहरू
- **सुधारिएको IDE एकीकरण**: AZD + AI कार्यप्रवाहका लागि VS Code एक्सटेन्सन
- **समुदाय ड्यासबोर्ड**: वास्तविक-समय समुदाय मेट्रिक्स र योगदान अनुगमन

## परिवर्तन सूचीमा योगदान

### परिवर्तनहरू रिपोर्ट गर्ने
यस भण्डारमा योगदान गर्दा, परिवर्तन सूचीका प्रविष्टिहरूमा निम्न कुरा समावेश भएको सुनिश्चित गर्नुहोस्:

1. **संस्करण नम्बर**: सिमान्टिक संस्करणकरण (major.minor.patch) पालना गर्दै
2. **मिति**: YYYY-MM-DD ढाँचामा विमोचन वा अद्यावधिक मिति
3. **श्रेणी**: थपिएको, परिवर्तन गरिएको, बहिष्कृत, हटाइएको, सुधारिएको, सुरक्षा
4. **स्पष्ट विवरण**: के परिवर्तन भयो भन्ने संक्षिप्त विवरण
5. **प्रभाव मूल्याङ्कन**: परिवर्तनहरूले विद्यमान प्रयोगकर्तालाई कसरी असर गर्छन्

### परिवर्तनका श्रेणीहरू

#### थपिएका
- नयाँ सुविधाहरू, दस्तावेजीकरण खण्डहरू वा क्षमताहरू
- नयाँ उदाहरणहरू, टेम्प्लेटहरू वा सिकाइ स्रोतहरू
- थप उपकरणहरू, स्क्रिप्टहरू वा उपयोगिताहरू

#### परिवर्तन गरिएका
- विद्यमान कार्यक्षमता वा दस्तावेजीकरणमा गरिएका परिमार्जनहरू
- स्पष्टता वा शुद्धता सुधार्न गरिएका अद्यावधिकहरू
- सामग्री वा संगठनको पुनर्संरचना

#### बहिष्कृत
- चरणबद्ध रूपमा हटाइँदै गरेका सुविधाहरू वा दृष्टिकोणहरू
- हटाउने तालिका तय गरिएका दस्तावेजीकरण खण्डहरू
- अझ राम्रा विकल्प भएका विधिहरू

#### हटाइएका
- अब सान्दर्भिक नरहेका सुविधाहरू, दस्तावेजीकरण वा उदाहरणहरू
- पुरानो जानकारी वा बहिष्कृत दृष्टिकोणहरू
- दोहोरिएका वा एकीकृत गरिएका सामग्री

#### सुधारिएका
- दस्तावेजीकरण वा कोडका त्रुटिहरूमा गरिएका सुधारहरू
- रिपोर्ट गरिएका समस्या वा कठिनाइहरूको समाधान
- शुद्धता वा कार्यक्षमतामा सुधारहरू

#### सुरक्षा
- सुरक्षासम्बन्धी सुधार वा समाधानहरू
- सुरक्षा उत्कृष्ट अभ्यासहरूका अद्यावधिकहरू
- सुरक्षा कमजोरीहरूको समाधान

### सिमान्टिक संस्करणकरणसम्बन्धी मार्गनिर्देशनहरू

#### प्रमुख संस्करण (X.0.0)
- प्रयोगकर्ताको कार्य आवश्यक पर्ने परिवर्तनकारी बदलावहरू
- सामग्री वा संगठनको उल्लेखनीय पुनर्संरचना
- आधारभूत दृष्टिकोण वा कार्यविधि परिवर्तन गर्ने बदलावहरू

#### माइनर संस्करण (X.Y.0)
- नयाँ सुविधाहरू वा सामग्री थप
- पछिल्लो संस्करणसँग अनुकूलता कायम राख्ने सुधारहरू
- थप उदाहरणहरू, उपकरणहरू वा स्रोतहरू

#### प्याच संस्करण (X.Y.Z)
- बग समाधान र सुधारहरू
- विद्यमान सामग्रीमा साना सुधारहरू
- स्पष्टीकरण र साना सुधारहरू

## समुदायका प्रतिक्रिया र सुझावहरू

यो सिकाइ स्रोतलाई सुधार्न हामी समुदायका प्रतिक्रियालाई सक्रिय रूपमा प्रोत्साहन गर्छौँ:

### प्रतिक्रिया कसरी दिने
- **GitHub समस्याहरू**: समस्याहरू रिपोर्ट गर्नुहोस् वा सुधारका सुझाव दिनुहोस् (AI-विशेष समस्याहरूलाई स्वागत छ)
- **Discord छलफलहरू**: Microsoft Foundry समुदायसँग विचारहरू साझा गर्नुहोस् र छलफलमा सहभागी हुनुहोस्
- **पुल अनुरोधहरू**: सामग्रीमा प्रत्यक्ष सुधारहरू योगदान गर्नुहोस्, विशेषगरी AI टेम्प्लेट र मार्गदर्शिकाहरूमा
- **Microsoft Foundry Discord**: AZD + AI छलफलका लागि #Azure च्यानलमा सहभागी हुनुहोस्
- **समुदाय फोरमहरू**: Azure विकासकर्ताहरूका व्यापक छलफलमा सहभागी हुनुहोस्

### प्रतिक्रिया वर्गहरू
- **AI सामग्रीको शुद्धता**: AI सेवा एकीकरण र डिप्लोयमेन्टसम्बन्धी जानकारीमा सुधारहरू
- **सिकाइ अनुभव**: AI विकासकर्ताहरूको सिकाइ प्रवाह सुधार्ने सुझावहरू
- **छुटेका AI सामग्रीहरू**: थप AI टेम्प्लेट, ढाँचा वा उदाहरणका लागि अनुरोधहरू
- **पहुँचयोग्यता**: विविध सिकाइ आवश्यकताका लागि सुधारहरू
- **AI उपकरण एकीकरण**: AI विकास कार्यप्रवाहको अझ राम्रो एकीकरणका लागि सुझावहरू
- **उत्पादन AI ढाँचाहरू**: उद्यमस्तरीय AI डिप्लोयमेन्ट ढाँचाका अनुरोधहरू

### प्रतिक्रिया दिने प्रतिबद्धता
- **समस्यामा प्रतिक्रिया**: रिपोर्ट गरिएका समस्याहरूका लागि ४८ घण्टाभित्र
- **सुविधा अनुरोधहरू**: एक हप्ताभित्र मूल्याङ्कन
- **समुदायका योगदानहरू**: एक हप्ताभित्र समीक्षा
- **सुरक्षा समस्याहरू**: शीघ्र प्रतिक्रियासहित तत्काल प्राथमिकता

## मर्मत तालिका

### नियमित अद्यावधिकहरू
- **मासिक समीक्षाहरू**: सामग्रीको शुद्धता र लिङ्कहरूको प्रमाणीकरण
- **त्रैमासिक अद्यावधिकहरू**: प्रमुख सामग्री थप र सुधारहरू
- **अर्धवार्षिक समीक्षाहरू**: व्यापक पुनर्संरचना र सुधार
- **वार्षिक संस्करणहरू**: उल्लेखनीय सुधारसहित प्रमुख संस्करण अद्यावधिकहरू

### अनुगमन र गुणस्तर सुनिश्चितता
- **स्वचालित परीक्षण**: कोड उदाहरण र लिङ्कहरूको नियमित प्रमाणीकरण
- **समुदायका प्रतिक्रियाको समावेश**: प्रयोगकर्ताका सुझावहरू नियमित रूपमा समावेश गर्ने
- **प्रविधि अद्यावधिकहरू**: नवीनतम Azure सेवाहरू र azd संस्करणहरूसँग तालमेल
- **पहुँचयोग्यता अडिटहरू**: समावेशी डिजाइनका सिद्धान्तअनुसार नियमित समीक्षा

## संस्करण समर्थन नीति

### हालको संस्करण समर्थन
- **नवीनतम प्रमुख संस्करण**: नियमित अद्यावधिकसहित पूर्ण समर्थन
- **अघिल्लो प्रमुख संस्करण**: १२ महिनासम्म सुरक्षा अद्यावधिक र महत्त्वपूर्ण सुधारहरू
- **पुराना संस्करणहरू**: समुदायको समर्थन मात्र, आधिकारिक अद्यावधिकहरू छैनन्

### स्थानान्तरणसम्बन्धी मार्गदर्शन
प्रमुख संस्करणहरू जारी हुँदा हामी यी सामग्री उपलब्ध गराउँछौँ:
- **स्थानान्तरण मार्गदर्शिकाहरू**: चरणबद्ध रूपान्तरण निर्देशनहरू
- **अनुकूलता टिप्पणीहरू**: परिवर्तनकारी बदलावसम्बन्धी विवरणहरू
- **उपकरण समर्थन**: स्थानान्तरणमा सहयोग गर्ने स्क्रिप्ट वा उपयोगिताहरू
- **समुदाय समर्थन**: स्थानान्तरणसम्बन्धी प्रश्नहरूका लागि समर्पित फोरमहरू

---

**नेभिगेसन**
- **अघिल्लो पाठ**: [अध्ययन मार्गदर्शिका](resources/study-guide.md)
- **अर्को पाठ**: [मुख्य README](README.md) मा फर्कनुहोस्

**अद्यावधिक रहनुहोस्**: सिकाइ सामग्रीका नयाँ संस्करण र महत्त्वपूर्ण अद्यावधिकसम्बन्धी सूचनाहरू पाउन यो रिपोजिटरीलाई वाच गर्नुहोस्।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->