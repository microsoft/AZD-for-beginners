# चेंजलॉग - AZD For Beginners

## परिचय

या चेंजलॉगमध्ये AZD For Beginners रिपॉझिटरीमधील सर्व उल्लेखनीय बदल, अद्यतने आणि सुधारणा नोंदवल्या आहेत. आम्ही सिमँटिक व्हर्जनिंगच्या तत्त्वांचे पालन करतो आणि आवृत्त्यांमधील बदल समजून घेण्यास वापरकर्त्यांना मदत व्हावी म्हणून हा लॉग ठेवतो.

## अध्ययनाची उद्दिष्टे

या चेंजलॉगचे पुनरावलोकन केल्यावर तुम्ही:
- नवीन वैशिष्ट्ये आणि सामग्रीतील भर यांविषयी माहिती ठेवाल
- विद्यमान दस्तऐवजीकरणामध्ये केलेल्या सुधारणा समजून घ्याल
- अचूकता सुनिश्चित करण्यासाठी बग दुरुस्त्या आणि सुधारणा पाहू शकाल
- कालांतराने अध्ययन सामग्रीची झालेली प्रगती पाहू शकाल

## अध्ययनाचे परिणाम

चेंजलॉगमधील नोंदींचे पुनरावलोकन केल्यानंतर तुम्ही:
- अध्ययनासाठी उपलब्ध असलेली नवीन सामग्री आणि संसाधने ओळखू शकाल
- कोणते विभाग अद्ययावत किंवा सुधारित केले आहेत हे समजून घ्याल
- सर्वात अद्ययावत सामग्रीनुसार तुमचा अध्ययनाचा मार्ग आखू शकाल
- भविष्यातील सुधारणांसाठी अभिप्राय आणि सूचना देऊ शकाल

## आवृत्ती इतिहास

### [Unreleased] - 2026-12-10

#### नमुना आधुनिकीकरण आणि पडताळणी
- नोंदवलेले azd **1.40.2**, सध्याच्या स्थानिक अनुप्रयोगांच्या अवलंबित्वांची तसेच सध्याच्या मुख्य प्रकाशन आवृत्ती आणि Foundry bundle च्या किमान आवृत्तीतील फरकाची नोंद केली.
- चार स्थानिक अनुप्रयोगांचे आधुनिकीकरण केले आणि त्यांचे दस्तऐवजीकरण केलेले Azure-आधारित वर्तन पडताळले: Flask CRUD, gateway/उत्पादन विनंत्या आणि परस्परसंबंधित टेलिमेट्री, योग्य managed identity सह SQL persistence, आणि संभाषण इतिहासासह passwordless chat.
- रिटेल मॉडेल/आवृत्ती/SKU डीफॉल्ट दुरुस्त केले आणि पूर्ण प्रतिसाद, अचूक उत्तर, embedding आकार, पुनर्निर्देशन आणि खाजगी त्रुटींसाठी सुरक्षितता उपायांसह कृत्रिम Entra-आधारित inference checker जोडला. दस्तऐवजीकरण CI मध्ये Azure credentials शिवाय रिटेलसंबंधित अकरा regressions चालतात.
- संपूर्ण Bookworm dev-container features image तयार केली आणि Docker feature, पर्यायी Node package installation आणि Azure CLI पॅकेजिंगमधील समस्या दुरुस्त केल्या.
- दहा बाह्य रिपॉझिटरींच्या आवृत्त्या निश्चित केल्या आणि सर्व 20 घटकांचे परिणाम दस्तऐवजीकरण केले: चार images, दोन C# API compilations आणि पाच Java module build/test तपासण्या पूर्ण; नऊ युनिट्स अडथळ्यांमुळे अपूर्ण.

#### दस्तऐवजीकरण आणि अध्ययनाचा मार्ग
- जोडले [नमुना पडताळणी नोंद](examples/VALIDATION.md) अभ्यासक्रम आणि प्रकरणाच्या प्रवेशबिंदूंमधून, ऐतिहासिक प्रकरण पुनरावलोकने नव्याने केलेल्या नमुना तपासण्यांपासून वेगळी ठेवून.
- अद्ययावत केले [अध्ययन मार्गदर्शक](resources/study-guide.md) आणि नवशिक्यांसाठीच्या द्रुत प्रारंभ मार्गदर्शकांमध्ये संग्रहित todo templates ऐवजी देखभाल सुरू असलेला Flask नमुना वापरला.
- चालवता येणारे स्थानिक अनुप्रयोग, रिटेल placeholders, बाह्य source builds, मॉडेल inference आणि production-readiness काम यांतील फरक स्पष्ट केला.
- पाच स्वतंत्र बाह्य deployment योजना, केवळ कृत्रिम इनपुट, passwordless authentication आणि स्पष्ट cleanup जबाबदारी यांचे दस्तऐवजीकरण केले.

#### मर्यादा आणि गोपनीयता
- सेवा क्षमतेमुळे आणि सेवा-स्तरीय provisioning निर्बंधामुळे संपूर्ण multi-region रिटेल provisioning अजूनही अडलेले आहे. यशस्वी inventory/embedding inference मुळे संपूर्ण रिटेल अनुप्रयोग प्रमाणित होत नाही.
- डीफॉल्ट dev-container post-create मध्ये सार्वजनिक PyPI TLS त्रुटी आल्या; स्पष्टपणे प्रमाणपत्र पडताळलेला mirror मार्ग यशस्वी झाला. Privileged Docker-in-Docker runtime आणि परस्परसंवादी Codespaces startup तपासले नाही.
- बाह्य build तपासण्यांमध्ये स्वच्छ सार्वजनिक source वापरला; पर्यायी सार्वजनिक package transports स्पष्टपणे नमूद केले. बाह्य cloud deployments, खाजगी डेटा, साठवलेल्या API keys किंवा passwords वापरले नाहीत.
- सार्वजनिक नोंदींमध्ये खाजगी खाते/संसाधन ओळखचिन्हे, endpoint मूल्ये, environment dumps, tokens, model output आणि vectors वगळले आहेत. संग्रहित संदर्भ आणि जुन्या चेंजलॉग नोंदी ऐतिहासिक आहेत; त्या सध्याच्या deployment शिफारसी नाहीत.
- स्वतंत्रपणे मंजूर केलेले रिटेल cleanup पूर्ण झाले असून resource group नसल्याची स्पष्टपणे पडताळणी केली आहे. समर्पित chat Foundry group अस्तित्वात असून तो राखून ठेवला आहे; मूळ तात्पुरते groups आणि वापरात नसलेला fallback group अस्तित्वात नाहीत. हटवण्याची विनंती पुन्हा सादर केली नाही आणि असंबंधित संसाधने हटवली नाहीत किंवा soft-delete purge केला नाही.

### [v3.25.0] - 2026-11-09

#### Microsoft Foundry extension 1.0 आता सर्वसाधारण वापरासाठी उपलब्ध आहे

हे `microsoft.foundry` 1.0 bundle **प्रकाशित झाले असून सर्वसाधारण वापरासाठी उपलब्ध आहे**, जाहीर केल्याप्रमाणे [5 नोव्हेंबर 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)रोजी. अभ्यासक्रमात आता आगामी प्रकाशनाऐवजी प्रकाशित GA workflow शिकवला जातो. AZD सह सुरुवात करा **1.37.0 किंवा त्यानंतरची आवृत्ती** आणि `azd ext install microsoft.foundry`.

#### या अभ्यासक्रम अद्यतनात उपलब्ध
- इंग्रजी मार्गदर्शनात GA bundle हा डीफॉल्ट installation मार्ग म्हणून वापरला आहे आणि स्वतंत्र आवृत्त्या असलेल्या सात core extensions चे स्पष्टीकरण दिले आहे.
- एक [hosted-agent मार्गदर्शक](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) upstream Python Agent Framework Responses API नमुना, सध्याचे uv, Python 3.13+, नवीन/आणि विद्यमान project निवड, मॉडेलचा पुनर्वापर आणि पुनरावलोकन यांचा समावेश करतो `azure.yaml`.
- स्थानिक ते cloud workflow मध्ये Agent Inspector चाचणी, Azure-आधारित model-call खर्च, remote code builds, deployed invocation, cloud tracing, deployment preview, logs आणि diagnostics यांचा समावेश आहे.
- स्वतंत्र evaluation मार्गदर्शनात datasets तयार करणे आणि त्यांचे पुनरावलोकन करणे/rubrics, नाव दिलेले evaluation कॉन्फिगर करणे, assets नोंदवणे आणि परिणाम तपासणे यांचा समावेश आहे. जुन्या evaluation/optimization सूचना migration इतिहासाचा भाग आहेत; त्या सध्याच्या प्रकाशनाचा आधार नाहीत.
- Foundry CI/CD मार्गदर्शनात runner extension installation, authenticated deployment, evaluation assets/प्रवेश आणि स्पष्ट quality gate यांचा समावेश आहे.
- Cleanup मार्गदर्शनात नव्याने तयार केलेले आणि पुन्हा वापरलेले Foundry projects यांतील फरक स्पष्ट केला आहे. कार्यशाळेतील नमुन्याशी संबंधित चाचण्या न बदलता त्यात स्वतंत्र GA व्यायामाची लिंक दिली आहे.
- अभ्यासक्रम नेव्हिगेशन, अध्ययन उद्दिष्टे, सेटअपच्या पूर्वअटी, cheat sheet, FAQ आणि अध्ययन मार्गदर्शक GA workflow शी सुसंगत आहेत. तयार केलेल्या भाषांतरांचे हाताने संपादन केलेले नाही.

#### पुनरावलोकनाची व्याप्ती
- GA घोषणा, लिंक केलेले Microsoft Learn मार्गदर्शन आणि upstream नमुना कॉन्फिगरेशन यांवर आधारित. प्रत्यक्ष Azure provisioning, deployment, model invocation किंवा evaluation केले नाही.
- Bundle GA म्हणजे प्रत्येक पर्यायी वैशिष्ट्य, स्वतंत्र extension किंवा SDK GA झाले असा अर्थ नाही; तसेच उदाहरणे production साठी योग्य असल्याचे प्रमाणित होत नाही.

### [v3.24.0]- 2026-11-04

#### दुरुस्त केले
- इंग्रजी अभ्यासक्रम नेव्हिगेशन, हलवलेल्या पृष्ठांचे मार्ग, गहाळ anchors आणि कालबाह्य बाह्य संदर्भ दुरुस्त केले; यात Chapter 2 मधील production AI guide ची लिंकही समाविष्ट आहे.
- प्रकाशित AZD 1.37.2, agents 1.0.0-beta.23 आणि evaluations 1.0.0-beta.2 यांच्याशी सध्याच्या मार्गदर्शनाची तुलना केली. स्वतंत्र `azd ai eval` workflow आणि optimization configuration migration दस्तऐवजीकृत केले.
- समर्थन नसलेले CLI flags, authentication मर्यादा, साध्या मजकुरातील environment/secret मार्गदर्शन, infrastructure updates, model configuration आणि विनाशकारी recovery उदाहरणे दुरुस्त केली.
- प्रत्यक्ष hooks, configuration inputs, evaluation tests, red-teaming प्रवेशबिंदू आणि observability यांसह सध्याच्या AI Agents नमुन्यानुसार कार्यशाळा अद्ययावत केली.
- उदाहरणांच्या अंमलबजावणीसंबंधी दावे दुरुस्त केले आणि संबंधित अनुप्रयोगातील/infrastructure/configuration समस्या सुधारल्या. रिटेल आर्किटेक्चरची सामग्री संपूर्ण कार्यरत अनुप्रयोगापासून स्पष्टपणे वेगळी दाखवली आहे.
- CodeQL language matrix पूर्ववत केली, dev container साठी समर्थित Node.js 24 निवडले आणि सेटअप validators मध्ये अयशस्वी version commands दाखवण्याची व्यवस्था केली.

#### जोडले
- फक्त इंग्रजीतील offline link/तपासक, regression tests आणि strict mode मध्ये कार्यशाळा तयार करणारा documentation workflow. तयार केलेली भाषांतरे आणि भाषांतरित images वगळली आहेत.

#### पडताळणीची व्याप्ती
- Source, syntax, configuration, स्थानिक वर्तन आणि network-link तपासण्यांमुळे प्रत्यक्ष Azure deployability, quota, RBAC, प्रादेशिक model उपलब्धता, billing, सुरक्षा अनुपालन किंवा production readiness सिद्ध होत नाही.
- खालील जुन्या नोंदी ऐतिहासिक आहेत; त्या सध्याच्या commands किंवा प्रकाशन सूचनांसाठी नाहीत.

### [v3.23.0] - 2026-07-13

#### AZD 1.27.1 अद्यतन: आवृत्ती अद्ययावतता
**या आवृत्तीत अभ्यासक्रमाची पुन्हा पडताळणी केली आहे `azd` `1.27.1` (जुलै 2026 मधील नवीनतम स्थिर प्रकाशन) आणि सध्याच्या preview AI agent extension शी `azure.ai.agents` `1.0.0-beta.5`; 1.26.0, 1.27.0 आणि 1.27.1 प्रकाशनांनंतर प्रत्येक "validated against" बॅनर अद्ययावत केले.**

#### बदल
- **✅ पडताळणीचा आधार अद्ययावत** पासून `azd 1.25.6` (जून 2026) पर्यंत `azd 1.27.1` (जुलै 2026) मूळ README, सर्व प्रकरणांचे README, Chapter 1 dev-container धडा (आवृत्ती निश्चित केलेली उदाहरणे यांसह), Chapter 4 custom-templates धडा, Chapter 5 multi-agent धडा आणि कार्यशाळेची कागदपत्रे
- **🤖 Chapter 2 चा आधार अद्ययावत** पासून `azd 1.23.12` (मार्च 2026) पर्यंत `azd 1.27.1` मध्ये `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`, आणि `microsoft-foundry-integration.md`पडताळणी-नोंदींच्या तारखा 2026-07-13 पर्यंत अद्ययावत
- **🧩 AI agent extension ची आवृत्ती वाढवली** पासून `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` सध्याच्या `1.0.0-beta.5` प्रकाशनापर्यंत Chapter 2 README आणि `agents.md`
- **🧪 कार्यशाळेतील पडताळणी उदाहरणाचे** (`azd version` आउटपुट) अद्ययावत केले `1.27.1`

#### संबंधित azd प्रकाशनांविषयी नोंदी (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** Flex Consumption वरील Azure Functions साठी Go समर्थन, `azd config sub-filter` प्रत्येक tenant नुसार subscription filters, स्वतंत्र extension bundles (`azd x pack --bundle`)आणि `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** Azure AI Foundry projects मधील मॉडेल/agents थेट `azure.yaml` (Bicep शिवाय/Terraform शिवाय init), App Service साठी container deployment समर्थन (`host: appservice` + `language: docker`), थेट `-s/--source` साठी `azd extension` commands, आणि `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` साठी flag `azd extension install`, कॅटलॉगमधून वगळलेली deprecated models/डीफॉल्टनुसार quota prompts आणि अनेक बग दुरुस्त्या

#### अद्ययावत केलेल्या फाइल्स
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

#### नवशिक्यांसाठी उणिवा भरून काढणे #2: Template Authoring, Dev Containers, Pulumi, Azure DevOps, Service Principals आणि अधिक
**या आवृत्तीत azd-coverage विश्लेषणातून समोर आलेल्या उर्वरित मध्यम-स्तरीय उणिवा भरून काढल्या आहेत: स्वतःचा template कसा तयार आणि प्रकाशित करावा, पुनरुत्पादनीय dev-container/Codespaces environments, Pulumi infrastructure provider, Azure DevOps CI/CD मार्गदर्शक, service-principal authentication, host निवड मार्गदर्शन (AKS/Spring Apps), `azd restore`/`azd package` स्पष्टीकरणे, hook त्रुटी हाताळणी आणि टीम/सामायिक-पर्यावरण पद्धती.**

#### जोडले
- **🧱 Chapter 4 मधील नवा धडा** `docs/chapter-04-infrastructure/custom-templates.md` — स्वतःचा azd template तयार करणे: आवश्यक रचना (`azure.yaml`, `infra/`, `src/`), `metadata.template` field, `uniqueString()` resource token आणि `azd-env-name` tag वापरून infrastructure चे parameterization करणे, `azd init --template <local-path>`सह स्थानिक चाचणी, GitHub वर प्रकाशित करणे आणि Awesome AZD gallery मध्ये सादर करणे
- **📦 Chapter 1 मधील नवा धडा** `docs/chapter-01-foundation/dev-containers.md` — Dev Containers आणि GitHub Codespaces सह पुनरुत्पादनीय azd environments: किमान `.devcontainer/devcontainer.json` अधिकृत `ghcr.io/azure/azure-dev/azd` feature, भाषाविशिष्ट features, `docker-in-docker` container hosts साठी आणि `azd auth login --use-device-code` remote sign-in साठी
- **🧩 azd सह Pulumi** मधील विभाग `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`, Pulumi folder layout, azd environments शी जोडलेले stacks, आवश्यक outputs/tagging आणि समान `azd up` / `azd down` workflow
- **🎯 Host निवड मार्गदर्शन** मध्ये `docs/chapter-04-infrastructure/provisioning.md` — नवशिक्यांसाठी सोपी तुलना `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`, आणि `springapp`, तसेच AKS किंवा Azure Spring Apps कधी निवडावे याबद्दल मार्गदर्शन
- **🛠️ Azure DevOps CI/CD मार्गदर्शक** मध्ये `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`, workload identity federation सह service connection (OIDC), तयार केलेले `azure-dev.yml`आणि variable-group सेटअप
- **🔑 Service Principals (पद्धत 4)** मध्ये जोडली `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`, non-interactive `azd auth login` client secret विरुद्ध federated/OIDC credentials, त्यांचा वापर केव्हा करावा आणि credentials सुरक्षितपणे कसे साठवावे
- **🪝 Hook त्रुटी हाताळणी** उपविभाग `docs/chapter-04-infrastructure/deployment-guide.md` मध्ये — exit codes आणि `set -e`, `continueOnError`, hooks स्वतंत्रपणे तपासणे `azd hooks run`सह, OS-विशिष्ट shells आणि `--debug`
- **👥 टीम / सामायिक environments** विभाग `docs/chapter-03-configuration/configuration.md` मध्ये — काय ठेवले जाते `.azure/`, काय gitignore करायचे, प्रत्येक developer साठी environments, `azd env list`/`select`आणि CI मध्ये environment values पुरवणे/CD
- **🧰 `azd restore` आणि विस्तारित `azd package`** मधील स्पष्टीकरणे `resources/cheat-sheet.md` — अवलंबने पुनर्स्थापित करून आणि तैनात न करता तैनातीयोग्य आर्टिफॅक्ट तयार करणे

#### बदल
- **🧭 अध्याय 4 मधील धड्यांचा तक्ता** नवीन "स्वतःचे टेम्पलेट तयार करणे" हा धडा समाविष्ट करण्यासाठी अद्ययावत केला (धडा 3)
- **🧭 अध्याय 1 मधील धड्यांचा तक्ता** नवीन "Dev Containers आणि Codespaces" हा धडा समाविष्ट करण्यासाठी अद्ययावत केला (धडा 5); नेव्हिगेशन फूटर्स यांच्यामध्ये जोडले `bring-your-own-app.md` आणि `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### नवशिक्यांसाठीची उणीव भरून काढणे: प्रत्यक्ष Multi-Agent धडा, "स्वतःचे अॅप आणा," Terraform आणि CI/CD मार्गदर्शक
**नवशिक्यांसाठीच्या संपूर्ण मार्गदर्शकातील मोठ्या उणिवा भरून काढण्यासाठी या आवृत्तीत दोन नवीन प्रत्यक्ष धडे जोडले आहेत (तैनातीयोग्य Multi-Agent मार्गदर्शक आणि विद्यमान अॅपमध्ये azd जोडणे), नवशिक्यांसाठी Hooks ची ओळख, Terraform-with-azd विभाग, टप्प्याटप्प्याने GitHub Actions पाइपलाइन मार्गदर्शक, नवीन Preview Extensions चे स्पष्टीकरण आणि तैनातीची पडताळणी करण्यासाठी स्पष्ट तपासणीसूची.**

#### जोडले
- **🤝 अध्याय 5 मधील नवीन धडा** `docs/chapter-05-multi-agent/multi-agent-basics.md` — प्रत्यक्ष करून पाहता येणारा, तैनातीयोग्य दोन एजंटचा मार्गदर्शक (ऑर्केस्ट्रेटर + विशेषज्ञ) वास्तविक टेम्पलेट वापरून (`contoso-creative-writer`), Multi-Agent कधी वापरावे, `azd up` वर्कफ्लो, तैनात केलेली संसाधने समजून घेणे, एजंटमधील ट्रेसिंग, सानुकूलन आणि साफसफाई यांचा समावेश
- **📦 अध्याय 1 मधील नवीन धडा** `docs/chapter-01-foundation/bring-your-own-app.md` — विद्यमान प्रकल्पात azd कसे जोडावे याबद्दल `azd init` ("सध्याच्या निर्देशिकेतील कोड वापरा")समजून घेणे `azure.yaml` आणि `infra/`, `azd infra generate`, होस्ट शोधणे आणि याच्या साहाय्याने तैनात करणे `azd up`
- **🌐 azd सह Terraform** यामध्ये विभाग जोडला `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` कॉन्फिगरेशन, `.tf` फोल्डर रचना, आवश्यक `AZURE_*` आउटपुट आणि `azd-env-name` टॅगिंग, तसेच समान `azd up` / `azd down` वर्कफ्लो (Terraform समर्थनाचा दावा केला होता, पण फक्त Bicep दाखवले होते, ही उणीव भरून काढतो)
- **⚙️ टप्प्याटप्प्याने GitHub Actions मार्गदर्शक** मधून `docs/chapter-08-production/production-ai-practices.md` — GitHub रेपोपासून स्वयंचलित तैनातीपर्यंत: `azd pipeline config`, OIDC फेडरेटेड क्रेडेन्शियल्स (साठवलेले सिक्रेट्स नाहीत), तयार केलेले `azure-dev.yml`आणि सिक्रेट्स विरुद्ध व्हेरिएबल्स याबद्दलचे मार्गदर्शन
- **🪝 नवशिक्यांसाठीची "Hooks बद्दल नवीन आहात?" ओळख** मध्ये `docs/chapter-04-infrastructure/deployment-guide.md` — Hook म्हणजे काय, Hook-टप्प्यांचा तक्ता, पहिला किमान Hook आणि Hooks हाताने चालवणे याबद्दल `azd hooks run`
- **✅ "तुमच्या तैनातीची पडताळणी करा" ही तपासणीसूची** धडा 5 च्या पायरी 5 मध्ये जोडली `docs/chapter-01-foundation/first-project.md` — स्मोक टेस्ट, हेल्थ-एंडपॉइंट तपासणी आणि यशाचे स्पष्ट निकष
- **🧩 नवीन Preview Extensions चे स्पष्टीकरण** `azure.ai.skills` आणि `azure.ai.connections` (ते काय आहेत आणि ते कधी वापरावेत) मध्ये `docs/chapter-08-production/production-ai-practices.md`

#### बदल
- **🧭 अध्याय 5 मधील धड्यांचा तक्ता** दुरुस्त केला: `multi-agent-basics.md` आता धडा 1 आहे (एकमेव पूर्णपणे प्रत्यक्ष करून पाहण्यासारखा धडा), धडा 2 अध्याय 6 मध्ये आहे आणि Retail प्रसंग हा आर्किटेक्चर आराखडा आहे, एका कमांडने वापरता येणारे टेम्पलेट नाही, हे स्पष्टपणे नमूद करून
- **🧭 अध्याय 1 मधील धड्यांचा तक्ता** आता नवीन "स्वतःचे अॅप आणा" हा धडा समाविष्ट करतो (धडा 4)
- **🔗 नेव्हिगेशन फूटर्स** अद्ययावत केले: `first-project.md` आता पुढे याकडे दुवा देतो `bring-your-own-app.md`

#### निराकरण केले
- **🧱 "दावा केला पण दाखवले नाही" ही Terraform-संबंधित उणीव भरून काढली** — अभ्यासक्रमात यापूर्वी Terraform समर्थनाचा उल्लेख होता, पण ते दाखवले नव्हते
- **🔀 अध्याय 5 मधील दिशाभूल करणारे परस्पर-दुवे दुरुस्त केले** ज्यांमुळे फक्त आर्किटेक्चर आराखडा असताना पूर्ण Multi-Agent अंमलबजावणी अस्तित्वात असल्याचा भास होत होता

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

#### AZD 1.25.6 अद्ययावत आवृत्ती, एजंटच्या संपूर्ण जीवनचक्रासाठीच्या कमांड्स आणि Aspire चे पुनर्ब्रँडिंग
**या आवृत्तीत अभ्यासक्रमाची पुन्हा पडताळणी केली आहे `azd` `1.25.6` (जून 2026) आणि `azure.ai.agents` `0.1.40-preview` Extension नुसार; तसेच AI मार्गदर्शनाचा विस्तार "एजंटचा सांगाडा तयार करा" यापासून एजंटच्या संपूर्ण जीवनचक्रापर्यंत केला आहे (चाचणी → मूल्यमापन → अनुकूलन → तपासणी → हटवणे), नवीन `azure.ai.skills` आणि `azure.ai.connections` Preview Extensions समाविष्ट केल्या आहेत आणि ".NET Aspire" → "Aspire" या उत्पादनाच्या पुनर्ब्रँडिंगची नोंद केली आहे.**

#### जोडले
- **🔁 एजंटच्या संपूर्ण जीवनचक्राचे मार्गदर्शन** दस्तऐवजांमध्ये नवशिक्यांसाठी आणि AI अभियंत्यांसाठी:
  - `docs/chapter-01-foundation/azd-basics.md` — जीवनचक्राचा तक्ता (सांगाडा तयार करा → चाचणी करा → मोजमाप करा → सुधारा → तपासा → साफ करा) Extensions आणि AI Commands विभागात जोडला
  - `docs/chapter-08-production/production-ai-practices.md` — यांचा समावेश असलेला नवीन "एजंटचे जीवनचक्र व्यवस्थापित करणे" विभाग `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, आणि `delete --force`
  - `resources/cheat-sheet.md` — AI Agent Commands चा विस्तार केला `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, आणि `delete --force`
- **🧩 नवीन Preview Extensions** दस्तऐवजीकरण केले: `azure.ai.skills` (पुन्हा वापरता येणारी एजंट कौशल्ये) आणि `azure.ai.connections` (Foundry कनेक्शन्स) Extensions तक्ता आणि चीट शीटमध्ये जोडले
- **⏱️ प्रतिसाद-वेळेबाबतचे मार्गदर्शन** — `azd ai agent invoke` उदाहरणांमध्ये आता एकूण विलंब आणि पहिल्या बाइटपर्यंतचा वेळ दाखवला जातो, अशी नोंद आहे
- **📌 आवृत्ती बॅनर** रूट README मध्ये, जे शिकणाऱ्यांना याकडे निर्देशित करते `azd version` आणि `azd upgrade`

#### बदल
- **✅ पडताळणीचा आधार अद्ययावत केला** पासून `azd 1.23.12` (मार्च 2026) पर्यंत `azd 1.25.6` (जून 2026) सर्व अध्यायांच्या README आणि कार्यशाळेच्या दस्तऐवजांमध्ये
- **🤖 अध्याय 2 मधील Extension ची नोंद** यावरून अद्ययावत केली `azure.ai.agents` `0.1.18-preview` याकडे `0.1.40-preview`
- **🧪 कार्यशाळेतील पडताळणीचे उदाहरण** (`azd version` आउटपुट) अद्ययावत करून `1.25.6`
- **🧭 README मधील "आज azd मध्ये नवीन काय आहे"** यात एजंटचे संपूर्ण जीवनचक्र, नवीन AI Extensions आणि अलीकडील वापरसुलभता सुधारणा यांना प्राधान्य देऊन अद्ययावत केले (`azd init` आयडेम्पोटन्सी, `azd auth login` जुने टोकन साफ करणे, `azd tool` पहिल्या रनचा प्रॉम्प्ट)
- **📖 अध्याय 2 मधील agents.md (पर्याय 4)** आता शिकणाऱ्यांना तैनातीनंतरच्या जीवनचक्राच्या कमांड्सकडे निर्देशित करते; येथे थांबत नाही `azd up`

#### निराकरण केले
- **🏷️ उत्पादनाचे नाव** — Aspire च्या पुनर्ब्रँडिंगची नोंद जोडली (".NET Aspire" हे नाव आता फक्त "Aspire" आहे); azd चे Aspire समर्थन बदललेले नाही
- **🔎 थेट आवृत्ती पडताळणी** Azure Developer CLI च्या रिलीज फीडवरून पुष्टी केली: स्थिर CLI आवृत्ती `1.25.6` (2026-06-12) आणि `azure.ai.agents` `0.1.40-preview` (2026-06-15)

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

#### नवशिक्यांसाठी ऑनबोर्डिंगची स्पष्टता, सेटअपची पडताळणी आणि AZD कमांड्सची अंतिम साफसफाई
**ही आवृत्ती AZD 1.23 पडताळणीच्या फेरीनंतर नवशिक्यांवर केंद्रित दस्तऐवजीकरण सुधारणा करते: AZD-प्रथम प्रमाणीकरण मार्गदर्शन स्पष्ट करते, स्थानिक सेटअप पडताळणी स्क्रिप्ट जोडते, महत्त्वाच्या कमांड्सची थेट AZD CLI शी पडताळणी करते आणि बदलनोंदीबाहेरील जुन्या इंग्रजी-स्रोत कमांड संदर्भांचे शेवटचे अवशेष काढून टाकते.**

#### जोडले
- **🧪 नवशिक्यांसाठी सेटअप पडताळणी स्क्रिप्ट्स** यांसह `validate-setup.ps1` आणि `validate-setup.sh` यामुळे शिकणारे अध्याय 1 सुरू करण्यापूर्वी आवश्यक साधनांची पुष्टी करू शकतात
- **✅ सुरुवातीच्या सेटअप पडताळणीच्या पायऱ्या** रूट README आणि अध्याय 1 README मध्ये, जेणेकरून `azd up`

#### यापूर्वीच आवश्यक गोष्टींची कमतरता लक्षात येईल
- **🔐 नवशिक्यांसाठीचे प्रमाणीकरण मार्गदर्शन** आता सातत्याने याला `azd auth login` AZD वर्कफ्लोसाठीचा मुख्य मार्ग मानते; `az login` Azure CLI कमांड्स थेट वापरल्या जात नसतील, तर पर्यायी म्हणून नमूद केले आहे
- **📚 अध्याय 1 मधील ऑनबोर्डिंगचा क्रम** आता शिकणाऱ्यांना इन्स्टॉलेशन, प्रमाणीकरण आणि पहिल्या तैनातीच्या पायऱ्यांपूर्वी स्थानिक सेटअपची पडताळणी करण्यास सांगतो
- **🛠️ पडताळकाचे संदेश** आता AZD-पुरताच मार्ग वापरणाऱ्या नवशिक्यांसाठी आवश्यक अटी आणि Azure CLI च्या पर्यायी सूचनांमधील फरक स्पष्ट करतात
- **📖 कॉन्फिगरेशन, समस्यानिवारण आणि उदाहरणांचे दस्तऐवज** यांत आता आवश्यक AZD प्रमाणीकरण आणि ऐच्छिक Azure CLI साइन-इन यांतील फरक स्पष्ट केला आहे; यापूर्वी दोन्ही संदर्भाशिवाय मांडले होते

#### निराकरण केले
- **📋 इंग्रजी-स्रोतामधील उरलेले कमांड संदर्भ** सध्याच्या AZD स्वरूपांनुसार अद्ययावत केले, यांसह `azd config show` चीट शीटमधील `azd monitor --overview` आणि Azure Portal च्या आढावा मार्गदर्शनाचा हेतू असलेल्या ठिकाणी
- **🧭 अध्याय 1 मधील नवशिक्यांसाठीचे दावे** सर्व टेम्पलेट्स आणि Azure संसाधनांमध्ये त्रुटी अजिबात येणार नाहीत किंवा रोलबॅक होईल, अशी अवास्तव खात्री देऊ नये म्हणून सौम्य केले
- **🔎 थेट CLI पडताळणी** यांसाठीचे सध्याचे समर्थन पुष्टी केले `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`, आणि `azd down --force --purge`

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

#### AZD 1.23.12 पडताळणी, कार्यशाळेच्या वातावरणाचा विस्तार आणि AI मॉडेलचे अद्ययावतीकरण
**या आवृत्तीत दस्तऐवजीकरणाची पडताळणी केली आहे `azd` `1.23.12`, कालबाह्य AZD कमांड उदाहरणे अद्ययावत केली आहेत, AI मॉडेलविषयक मार्गदर्शन सध्याच्या डीफॉल्टनुसार ताजे केले आहे आणि कार्यशाळेच्या सूचनांचा विस्तार GitHub Codespaces पलीकडे करून dev containers आणि स्थानिक क्लोन्सनाही समर्थन दिले आहे.**

#### जोडले
- **✅ मुख्य अध्याय आणि कार्यशाळेच्या दस्तऐवजांमधील पडताळणीच्या नोंदी** नवीन किंवा जुन्या CLI बिल्ड्स वापरणाऱ्या शिकणाऱ्यांसाठी चाचणी केलेला AZD आधार स्पष्ट करण्यासाठी
- **⏱️ तैनातीच्या कालमर्यादेबाबतचे मार्गदर्शन** याचा वापर करणाऱ्या दीर्घकाळ चालणाऱ्या AI अॅप तैनातींसाठी `azd deploy --timeout 1800`
- **🔎 Extension तपासण्याच्या पायऱ्या** यासह `azd extension show azure.ai.agents` AI वर्कफ्लोच्या दस्तऐवजांमध्ये
- **🌐 कार्यशाळेच्या वातावरणाबाबत अधिक व्यापक मार्गदर्शन** MkDocs सह GitHub Codespaces, dev containers आणि स्थानिक क्लोन्स यांचा समावेश

#### बदल
- **📚 अध्यायांच्या सुरुवातीच्या README फाइल्स** आता सातत्याने याच्या आधारे पडताळणी केल्याची नोंद करतात `azd 1.23.12` पाया, कॉन्फिगरेशन, पायाभूत सुविधा, Multi-Agent, तैनातीपूर्व, समस्यानिवारण आणि उत्पादन विभागांमध्ये
- **🛠️ AZD कमांड संदर्भ** संपूर्ण दस्तऐवजांमध्ये सध्याच्या स्वरूपांनुसार अद्ययावत केले:
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` किंवा `azd env get-value(s)` संदर्भानुसार
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` Application Insights च्या आढाव्याचा उल्लेख अपेक्षित असलेल्या ठिकाणी
- **🧪 Preview तरतुदींची उदाहरणे** सध्याच्या समर्थित वापरानुसार सोपी केली, उदाहरणार्थ `azd provision --preview` आणि `azd provision --preview -e production`
- **🧭 कार्यशाळेचा क्रम** अद्ययावत केला, जेणेकरून शिकणारे Codespaces, dev container किंवा स्थानिक क्लोनमध्ये प्रयोगशाळा पूर्ण करू शकतील; फक्त Codespaces मध्येच चालेल असे गृहीत धरलेले नाही
- **🔐 प्रमाणीकरणविषयक मार्गदर्शन** आता याला प्राधान्य देते `azd auth login` AZD वर्कफ्लोसाठी; `az login` Azure CLI कमांड्स थेट वापरल्या जातात तेव्हा पर्यायी म्हणून नमूद केले आहे

#### निराकरण केले
- **🪟 Windows इन्स्टॉलेशन कमांड्स** सध्याच्या `winget` इन्स्टॉलेशन मार्गदर्शिकेतील पॅकेजच्या कॅपिटलायझेशननुसार प्रमाणित केल्या
- **🐧 Linux इन्स्टॉलेशनविषयक मार्गदर्शन** असमर्थित डिस्ट्रो-विशिष्ट `azd` पॅकेज मॅनेजरच्या सूचना टाळण्यासाठी दुरुस्त केले आणि त्याऐवजी योग्य ठिकाणी रिलीज अॅसेट्सकडे निर्देशित केले
- **📦 AI मॉडेलची उदाहरणे** यांसारख्या जुन्या डीफॉल्टमधून अद्ययावत केली `gpt-35-turbo` आणि `text-embedding-ada-002` यांसारख्या सध्याच्या उदाहरणांपर्यंत `gpt-4.1-mini`, `gpt-4.1`आणि `text-embedding-3-large`
- **📋 डिप्लॉयमेंट आणि निदानाचे स्निपेट्स** लॉग, स्क्रिप्ट आणि समस्यानिवारणाच्या टप्प्यांमध्ये सध्याचे environment आणि status commands वापरण्यासाठी दुरुस्त केले
- **⚙GitHub Actions मार्गदर्शन** यावरून `Azure/setup-azd@v1.0.0` यावर अद्ययावत केले `Azure/setup-azd@v2`
- **🤖 MCP/Copilot संमती मार्गदर्शन** यावरून `azd mcp consent` यावर अद्ययावत केले `azd copilot consent list`

#### सुधारित
- **🧠 AI अध्यायातील मार्गदर्शन** आता preview-संवेदनशील बाबी अधिक चांगल्या प्रकारे स्पष्ट करते `azd ai` वर्तन, tenant-विशिष्ट लॉगिन, सध्याचा extension वापर आणि मॉडेल डिप्लॉयमेंटसाठी अद्ययावत शिफारसी
- **🧪 कार्यशाळेच्या सूचना** आता प्रत्यक्ष कार्यशाळांसाठी अधिक वास्तववादी आवृत्तीची उदाहरणे आणि environment सेटअपची अधिक स्पष्ट भाषा वापरतात
- **📈 उत्पादन आणि समस्यानिवारण दस्तऐवज** आता सध्याच्या monitoring, fallback model आणि cost-tier उदाहरणांशी अधिक चांगल्या प्रकारे जुळतात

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

#### AZD AI CLI आदेश, सामग्री प्रमाणीकरण आणि टेम्पलेट विस्तार
**या आवृत्तीत समाविष्ट आहे `azd ai`, `azd extension`तसेच `azd mcp` AI-संबंधित सर्व अध्यायांमधील आदेशांचा समावेश, agents.md मधील तुटलेल्या दुव्यांची आणि कालबाह्य कोडची दुरुस्ती, चीट शीट अद्ययावत करणे आणि प्रमाणित वर्णने व नवीन Azure AI AZD टेम्पलेट्ससह Example Templates विभागाचा संपूर्ण कायापालट.**

#### समाविष्ट केले
- **🤖 AZD AI CLI कव्हरेज** ७ फाइल्समध्ये (पूर्वी फक्त Chapter 8 मध्ये होते):
  - `docs/chapter-01-foundation/azd-basics.md` — नवीन "Extensions and AI Commands" विभाग, ज्यात परिचय आहे `azd extension`, `azd ai agent init`आणि `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` — पर्याय ४: `azd ai agent init` तुलना तक्त्यासह (टेम्पलेट विरुद्ध मॅनिफेस्ट पद्धत)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` — "AZD Extensions for Foundry" आणि "Agent-First Deployment" उपविभाग
  - `docs/chapter-05-multi-agent/README.md` — Quick Start मध्ये आता टेम्पलेट आणि मॅनिफेस्ट-आधारित डिप्लॉयमेंटचे दोन्ही मार्ग दाखवले आहेत
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — Deploy विभागात आता समाविष्ट आहे `azd ai agent init` पर्याय
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` — "AZD AI Extension Commands for Diagnostics" उपविभाग
  - `resources/cheat-sheet.md` — नवीन "AI & Extensions Commands" विभाग, ज्यात समाविष्ट आहे `azd extension`, `azd ai agent init`, `azd mcp`आणि `azd infra generate`
- **📦 नवीन AZD AI उदाहरण टेम्पलेट्स** मध्ये `microsoft-foundry-integration.md`:
  - **azure-search-openai-demo-csharp** — Blazor WebAssembly, Semantic Kernel आणि व्हॉइस चॅट सपोर्टसह .NET RAG चॅट
  - **azure-search-openai-demo-java** — ACA सह Langchain4J वापरणारे Java RAG चॅट/AKS डिप्लॉयमेंट पर्याय
  - **contoso-creative-writer** — Azure AI Agent Service, Bing Grounding आणि Prompty वापरणारे मल्टी-एजंट सर्जनशील लेखन अॅप
  - **serverless-chat-langchainjs** — Ollama स्थानिक डेव्हलपमेंट सपोर्टसह Azure Functions + LangChain.js + Cosmos DB वापरणारे सर्व्हरलेस RAG
  - **chat-with-your-data-solution-accelerator** — अॅडमिन पोर्टल, Teams एकत्रीकरण आणि PostgreSQL सह एंटरप्राइझ RAG अॅक्सेलरेटर/Cosmos DB पर्याय
  - **azure-ai-travel-agents** — .NET, Python, Java आणि TypeScript मधील सर्व्हरसह मल्टी-एजंट MCP ऑर्केस्ट्रेशन संदर्भ अॅप
  - **azd-ai-starter** — किमान Azure AI इन्फ्रास्ट्रक्चरसाठीचे Bicep स्टार्टर टेम्पलेट
  - **🔗 Awesome AZD AI Gallery दुवा** — याचा संदर्भ [awesome-azd AI गॅलरी](https://azure.github.io/awesome-azd/?tags=ai) (८०+ टेम्पलेट्स)

#### दुरुस्त केले
- **🔗 agents.md नेव्हिगेशन**: मागील/आणि पुढील दुवे आता Chapter 2 README मधील धड्यांच्या क्रमाशी जुळतात (Microsoft Foundry Integration → Agents → AI Model Deployment)
- **🔗 agents.md मधील तुटलेले दुवे**: `production-ai-practices.md` याप्रमाणे दुरुस्त केले `../chapter-08-production/production-ai-practices.md` (३ ठिकाणी)
- **📦 agents.md मधील कालबाह्य कोड**: याऐवजी वापरले `opencensus` आणि `azure-monitor-opentelemetry` + OpenTelemetry SDK
- **🐛 agents.md मधील अवैध API**: यातून हलवले `max_tokens` येथून `create_agent()` येथे `create_run()` म्हणून `max_completion_tokens`
- **🔢 agents.md मधील टोकन मोजणी**: ढोबळ अंदाजाऐवजी वापरले `len//4` अंदाजासह `tiktoken.encoding_for_model()`
- **azure-search-openai-demo**: सेवा "Cognitive Search + App Service" वरून "Azure AI Search + Azure Container Apps" अशी दुरुस्त केली (डीफॉल्ट होस्ट ऑक्टोबर २०२४ मध्ये बदलला)
- **contoso-chat**: वर्णन Azure AI Foundry + Prompty यांचा संदर्भ देण्यासाठी अद्ययावत केले; त्यामुळे ते रेपोचे प्रत्यक्ष शीर्षक आणि तंत्रज्ञान संच यांच्याशी जुळते

#### काढून टाकले
- **ai-document-processing**: कार्यरत नसलेल्या टेम्पलेटचा संदर्भ काढून टाकला (रेपो सार्वजनिकरीत्या AZD टेम्पलेट म्हणून उपलब्ध नाही)

#### सुधारित
- **📝 agents.md मधील सराव**: सराव १ मध्ये आता अपेक्षित आउटपुट आणि `azd monitor` टप्पा दाखवला आहे; सराव २ मध्ये संपूर्ण `FunctionTool` नोंदणी कोड समाविष्ट आहे; सराव ३ मध्ये अस्पष्ट मार्गदर्शनाऐवजी ठोस `prepdocs.py` आदेश दिले आहेत
- **📚 agents.md मधील संसाधने**: दस्तऐवजीकरणाचे दुवे सध्याच्या Azure AI Agent Service दस्तऐवज आणि क्विकस्टार्टकडे अद्ययावत केले
- **📋 agents.md मधील Next Steps तक्ता**: अध्यायाचे संपूर्ण कव्हरेज देण्यासाठी AI Workshop Lab दुवा जोडला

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
**या आवृत्तीत सुधारित तक्ता स्वरूप वापरून README.md मधील अध्याय नेव्हिगेशन अधिक चांगले केले आहे.**

#### बदलले
- **Course Map तक्ता**: थेट धड्यांचे दुवे, कालावधीचे अंदाज आणि गुंतागुंतीच्या श्रेणी जोडून सुधारित केला
- **फोल्डर स्वच्छता**: अनावश्यक जुने फोल्डर काढून टाकले (डिप्लॉयमेंट/getting-started/pre-deployment/troubleshooting/)
- **दुवा प्रमाणीकरण**: Course Map तक्त्यातील २१+ अंतर्गत दुवे तपासले

### [v3.16.0] - 2026-02-05

#### उत्पादनाच्या नावांमधील अद्यतने
**या आवृत्तीत उत्पादनांचे उल्लेख सध्याच्या Microsoft ब्रँडिंगनुसार अद्ययावत केले आहेत.**

#### बदलले
- **Microsoft Foundry → Microsoft Foundry**: अनुवाद नसलेल्या फाइल्समधील सर्व उल्लेख अद्ययावत केले
- **Azure AI Agent Service → Foundry Agents**: सध्याच्या ब्रँडिंगशी जुळण्यासाठी सेवेचे नाव अद्ययावत केले

#### अद्ययावत केलेल्या फाइल्स
- `README.md` - मुख्य अभ्यासक्रम लँडिंग पेज
- `changelog.md` - आवृत्ती इतिहास
- `course-outline.md` - अभ्यासक्रमाची रचना
- `docs/chapter-02-ai-development/agents.md` - AI एजंट मार्गदर्शक
- `examples/README.md` - उदाहरणांचे दस्तऐवजीकरण
- `workshop/README.md` - कार्यशाळेचे लँडिंग पेज
- `workshop/docs/index.md` - कार्यशाळा अनुक्रमणिका
- `workshop/docs/instructions/*.md` - कार्यशाळेच्या सर्व सूचनांच्या फाइल्स

---

### [v3.15.0] - 2026-02-05

#### रेपॉझिटरीची मोठी पुनर्रचना: अध्याय-आधारित फोल्डरची नावे
**नेव्हिगेशन अधिक स्पष्ट करण्यासाठी या आवृत्तीत दस्तऐवजीकरणाची स्वतंत्र अध्याय फोल्डरमध्ये पुनर्रचना केली आहे.**

#### फोल्डरची नावे बदलली
जुन्या फोल्डरऐवजी अध्याय क्रमांक असलेले फोल्डर वापरले आहेत:
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- नवीन जोडले: `docs/chapter-05-multi-agent/`

#### फाइल्सचे स्थलांतर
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
- **📚 अध्यायाच्या README फाइल्स**: प्रत्येक अध्याय फोल्डरमध्ये README.md तयार केले, ज्यात समाविष्ट आहे:
  - शिकण्याची उद्दिष्टे आणि कालावधी
  - वर्णनांसह धड्यांचा तक्ता
  - क्विक स्टार्ट आदेश
  - इतर अध्यायांकडे नेव्हिगेशन

#### बदलले
- **🔗 सर्व अंतर्गत दुवे अद्ययावत केले**: सर्व दस्तऐवजीकरण फाइल्समध्ये ७८+ पथ अद्ययावत केले
- **🗺मुख्य README.md**: नवीन अध्याय रचनेनुसार Course Map अद्ययावत केला
- **📝 उदाहरणे/README.md**: अध्याय फोल्डरकडे निर्देश करणारे संदर्भ अद्ययावत केले

#### काढून टाकले
- जुनी फोल्डर रचना (getting-started/microsoft-foundry/deployment/pre-deployment/troubleshooting/ai-foundry/)

---

### [v3.14.0] - 2026-02-05

#### रेपॉझिटरीची पुनर्रचना: अध्याय नेव्हिगेशन
**या आवृत्तीत अध्याय नेव्हिगेशनसाठी README फाइल्स जोडल्या (v3.15.0 ने मागे टाकले).**

---

### [v3.13.0] - 2026-02-05

#### नवीन AI एजंट मार्गदर्शक
**या आवृत्तीत Azure Developer CLI वापरून AI एजंट डिप्लॉय करण्यासाठी सर्वसमावेशक मार्गदर्शक जोडला आहे.**

#### जोडले
- **🤖 दस्तऐवज/microsoft-foundry/agents.md**: यामध्ये पुढील बाबींचा समावेश असलेले संपूर्ण मार्गदर्शन:
  - AI एजंट म्हणजे काय आणि ते चॅटबॉटपेक्षा कसे वेगळे आहेत
  - एजंटसाठी तीन क्विक-स्टार्ट टेम्पलेट्स (Foundry Agents, Prompty, RAG)
  - एजंट आर्किटेक्चरचे नमुने (एकल एजंट, RAG, मल्टी-एजंट)
  - टूलचे कॉन्फिगरेशन आणि सानुकूलन
  - मॉनिटरिंग आणि मेट्रिक्सचा मागोवा
  - खर्चविषयक विचार आणि ऑप्टिमायझेशन
  - समस्यानिवारणाच्या सामान्य परिस्थिती
  - यशाचे निकष असलेले प्रत्यक्ष सरावाचे तीन उपक्रम

#### सामग्रीची रचना
- **परिचय**: नवशिक्यांसाठी एजंटची संकल्पना
- **क्विक स्टार्ट**: याचा वापर करून एजंट डिप्लॉय करा `azd init --template get-started-with-ai-agents`
- **आर्किटेक्चरचे नमुने**: एजंटच्या नमुन्यांची दृश्य आकृत्ये
- **कॉन्फिगरेशन**: टूल सेटअप आणि environment व्हेरिएबल्स
- **मॉनिटरिंग**: Application Insights एकत्रीकरण
- **सराव**: टप्प्याटप्प्याने शिकण्याचा प्रत्यक्ष अनुभव (प्रत्येकी २०–४५ मिनिटे)

---

### [v3.12.0] - 2026-02-05

#### DevContainer environment अद्यतन
**AZD शिकण्याचा अनुभव सुधारण्यासाठी या आवृत्तीत आधुनिक टूल्स आणि अधिक चांगल्या डीफॉल्टसह विकास कंटेनरचे कॉन्फिगरेशन अद्ययावत केले आहे.**

#### बदलले
- **🐳 बेस इमेज**: यावरून अद्ययावत केले `python:3.12-bullseye` यावर `python:3.12-bookworm` (नवीनतम Debian स्थिर आवृत्ती)
- **📛 कंटेनरचे नाव**: स्पष्टतेसाठी "Python 3" हे नाव बदलून "AZD for Beginners" केले

#### जोडले
- **🔧 नवीन Dev Container वैशिष्ट्ये**:
  - `azure-cli` Bicep सपोर्ट सक्षम असलेले
  - `node:20` (AZD टेम्पलेट्ससाठीची LTS आवृत्ती)
  - `github-cli` टेम्पलेट व्यवस्थापनासाठी
  - `docker-in-docker` कंटेनर अॅप डिप्लॉयमेंटसाठी

- **🔌 पोर्ट फॉरवर्डिंग**: सामान्य विकासासाठी पूर्व-कॉन्फिगर केलेले पोर्ट:
  - 8000 (MkDocs पूर्वावलोकन)
  - 3000 (वेब अॅप्स)
  - 5000 (Python Flask)
  - 8080 (API)

- **🧩 नवीन VS Code एक्स्टेन्शन्स**:
  - `ms-python.vscode-pylance` - सुधारित Python IntelliSense
  - `ms-azuretools.vscode-azurefunctions` - Azure Functions सपोर्ट
  - `ms-azuretools.vscode-docker` - Docker समर्थन
  - `ms-azuretools.vscode-bicep` - Bicep भाषा समर्थन
  - `ms-azure-devtools.azure-resource-groups` - Azure संसाधन व्यवस्थापन
  - `yzhang.markdown-all-in-one` - Markdown संपादन
  - `DavidAnson.vscode-markdownlint` - Markdown लिंटिंग
  - `bierner.markdown-mermaid` - Mermaid आकृती समर्थन
  - `redhat.vscode-yaml` - YAML समर्थन (azure.yaml साठी)
  - `eamodio.gitlens` - Git दृश्यीकरण
  - `mhutchie.git-graph` - Git इतिहास

- **⚙️ VS Code सेटिंग्ज**: Python इंटरप्रिटर, सेव्ह करताना स्वरूपन आणि व्हाइटस्पेस काढून टाकण्यासाठी डीफॉल्ट सेटिंग्ज जोडली

- **📦 requirements-dev.txt अद्ययावत केले**:
  - MkDocs minify प्लगइन जोडले
  - कोड गुणवत्तेसाठी pre-commit जोडले
  - Azure SDK पॅकेजेस जोडली (azure-identity, azure-mgmt-resource)

#### दुरुस्त केले
- **पोस्ट-क्रिएट कमांड**: कंटेनर सुरू झाल्यावर AZD आणि Azure CLI ची स्थापना पडताळते

---

### [v3.11.0] - 2026-02-05

#### नवशिक्यांसाठी सुलभ README ची सर्वांगीण सुधारणा
**या आवृत्तीत README.md नवशिक्यांसाठी अधिक सुलभ केला आहे आणि AI विकासकांसाठी आवश्यक संसाधने जोडली आहेत.**

#### जोडले
- **🆚 Azure CLI आणि AZD ची तुलना**: व्यावहारिक उदाहरणांसह प्रत्येक साधन कधी वापरायचे याचे स्पष्ट स्पष्टीकरण
- **🌟 Awesome AZD दुवे**: समुदाय टेम्पलेट गॅलरी आणि योगदान संसाधनांचे थेट दुवे:
  - [Awesome AZD गॅलरी](https://azure.github.io/awesome-azd/) - उपयोजनासाठी तयार असलेली 200 हून अधिक टेम्पलेट्स
  - [टेम्पलेट सबमिट करा](https://github.com/Azure/awesome-azd/issues) - समुदायाचे योगदान
- **🎯 जलद प्रारंभ मार्गदर्शक**: सुरुवात करण्यासाठी सोपा केलेला 3 टप्प्यांचा विभाग (स्थापित करा → लॉग इन करा → उपयोजित करा)
- **📊 अनुभवावर आधारित नेव्हिगेशन तक्ता**: विकासकाच्या अनुभवानुसार कुठून सुरुवात करावी याबाबत स्पष्ट मार्गदर्शन

#### बदलले
- **README ची रचना**: महत्त्वाची माहिती आधी येईल अशा क्रमाने पुनर्रचना केली
- **प्रस्तावना विभाग**: पूर्ण नवशिक्यांना समजावून सांगण्यासाठी पुन्हा लिहिले: “याची जादू `azd up`”
- **दुबार मजकूर काढला**: दुबार समस्यानिवारण विभाग काढून टाकला
- **समस्यानिवारण कमांड्स**: दुरुस्त केले `azd logs` वैध वापरण्यासाठी संदर्भ `azd monitor --logs`

#### दुरुस्त केले
- **🔐 प्रमाणीकरण कमांड्स**: जोडले `azd auth login` आणि `azd auth logout` cheat-sheet.md मध्ये
- **अवैध कमांड संदर्भ**: उर्वरित काढून टाकले `azd logs` README मधील समस्यानिवारण विभागातून

#### नोंदी
- **व्याप्ती**: मुख्य README.md आणि संसाधनांमध्ये बदल लागू केले/cheat-sheet.md
- **लक्ष्यित वाचकवर्ग**: AZD शी नव्याने परिचित होणाऱ्या विकासकांसाठी विशेषतः सुधारणा केल्या

---

### [v3.10.0] - 2026-02-05

#### Azure Developer CLI कमांड अचूकता अद्ययावत
**या आवृत्तीत दस्तऐवजीकरणातील अस्तित्वात नसलेल्या AZD कमांड्स दुरुस्त केल्या आहेत, त्यामुळे सर्व कोड उदाहरणांमध्ये वैध Azure Developer CLI सिंटॅक्स वापरले आहे.**

#### दुरुस्त केले
- **🔧 अस्तित्वात नसलेल्या AZD कमांड्स काढल्या**: अवैध कमांड्सचे सर्वसमावेशक परीक्षण आणि दुरुस्ती:
  - `azd logs` (अस्तित्वात नाही) → याऐवजी वापरले `azd monitor --logs` किंवा Azure CLI पर्याय
  - `azd service` सबकमांड्स (अस्तित्वात नाहीत) → याऐवजी वापरले `azd show` आणि Azure CLI
  - `azd infra import/export/validate` (अस्तित्वात नाहीत) → वैध पर्यायांनी काढले किंवा बदलले
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` फ्लॅग्ज (अस्तित्वात नाहीत) → काढले
  - `azd provision --what-if/--rollback` फ्लॅग्ज (अस्तित्वात नाहीत) → वापरण्यासाठी अद्ययावत केले `--preview`
  - `azd config validate` (अस्तित्वात नाही) → याऐवजी वापरले `azd config list`
  - `azd info`, `azd history`, `azd metrics` (अस्तित्वात नाहीत) → काढले

- **📚 कमांड दुरुस्त्यांसह अद्ययावत केलेल्या फाइल्स**:
  - `resources/cheat-sheet.md`: कमांड संदर्भात मोठी सुधारणा
  - `docs/deployment/deployment-guide.md`: रोलबॅक आणि उपयोजन धोरणे दुरुस्त केली
  - `docs/troubleshooting/debugging.md`: लॉग विश्लेषण विभाग दुरुस्त केले
  - `docs/troubleshooting/common-issues.md`: समस्यानिवारण कमांड्स अद्ययावत केल्या
  - `docs/troubleshooting/ai-troubleshooting.md`: AZD डीबगिंग विभाग दुरुस्त केला
  - `docs/getting-started/azd-basics.md`: मॉनिटरिंग कमांड्स दुरुस्त केल्या
  - `docs/getting-started/first-project.md`: मॉनिटरिंग आणि डीबगिंग उदाहरणे अद्ययावत केली
  - `docs/getting-started/installation.md`: मदत आणि आवृत्तीची उदाहरणे दुरुस्त केली
  - `docs/pre-deployment/application-insights.md`: लॉग पाहण्याच्या कमांड्स दुरुस्त केल्या
  - `docs/pre-deployment/coordination-patterns.md`: एजंट डीबगिंग कमांड्स दुरुस्त केल्या

- **📝 आवृत्ती संदर्भ अद्ययावत**: 
  - `docs/getting-started/installation.md`: हार्डकोड केलेली `1.5.0` आवृत्ती बदलून सर्वसाधारण केली `1.x.x` आवृत्त्यांच्या दुव्यासह

#### बदलले
- **रोलबॅक धोरणे**: Git-आधारित रोलबॅक वापरण्यासाठी दस्तऐवजीकरण अद्ययावत केले (AZD मध्ये अंगभूत रोलबॅक नाही)
- **लॉग पाहणे**: संदर्भ बदलले `azd logs` यांच्या संदर्भांनी `azd monitor --logs`, `azd monitor --live`, आणि Azure CLI कमांड्स
- **कार्यक्षमता विभाग**: अस्तित्वात नसलेले समांतर/वाढीव उपयोजन फ्लॅग्ज काढले; वैध पर्याय दिले

#### तांत्रिक तपशील
- **वैध AZD कमांड्स**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- **वैध azd monitor फ्लॅग्ज**: `--live`, `--logs`, `--overview`
- **काढलेली वैशिष्ट्ये**: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### नोंदी
- **पडताळणी**: Azure Developer CLI v1.23.x विरुद्ध कमांड्सची पडताळणी केली

---

### [v3.9.0] - 2026-02-05

#### कार्यशाळा पूर्णता आणि दस्तऐवजीकरण गुणवत्ता अद्ययावत
**या आवृत्तीत संवादात्मक कार्यशाळा मॉड्यूल्स पूर्ण केली आहेत, दस्तऐवजीकरणातील सर्व तुटलेले दुवे दुरुस्त केले आहेत आणि Microsoft AZD वापरणाऱ्या AI विकासकांसाठी एकूण मजकूर गुणवत्ता सुधारली आहे.**

#### जोडले
- **📝 CONTRIBUTING.md**: खालील बाबींसह योगदानासाठी नवीन मार्गदर्शक दस्तऐवज:
  - समस्या नोंदवण्यासाठी आणि बदल सुचवण्यासाठी स्पष्ट सूचना
  - नवीन मजकुरासाठी दस्तऐवजीकरण मानके
  - कोड उदाहरणांसाठी मार्गदर्शक तत्त्वे आणि कमिट संदेशांच्या पद्धती
  - समुदाय सहभागाची माहिती

#### पूर्ण केले
- **🎯 कार्यशाळा मॉड्यूल 7 (समारोप)**: खालील बाबींसह समारोप मॉड्यूल पूर्ण केले:
  - कार्यशाळेतील साध्यांचा सर्वसमावेशक सारांश
  - AZD, टेम्पलेट्स आणि Microsoft Foundry यांचा समावेश असलेला आत्मसात केलेल्या महत्त्वाच्या संकल्पनांचा विभाग
  - पुढील शिक्षण प्रवासासाठी शिफारसी
  - अवघडपणाच्या पातळ्यांसह कार्यशाळेतील आव्हानात्मक सराव
  - समुदायाचा अभिप्राय आणि मदतीचे दुवे

- **📚 कार्यशाळा मॉड्यूल 3 (घटकांचे विश्लेषण)**: खालील बाबींसह शिकण्याची उद्दिष्टे अद्ययावत केली:
  - MCP सर्व्हर्ससह GitHub Copilot सक्रिय करण्याविषयी मार्गदर्शन
  - AZD टेम्पलेट फोल्डर रचना समजून घेणे
  - इन्फ्रास्ट्रक्चर-अॅज-कोड (Bicep) रचना पद्धती
  - प्रत्यक्ष प्रयोगशाळेच्या सूचना

- **🔧 कार्यशाळा मॉड्यूल 6 (संसाधने हटवणे)**: खालील बाबींसह पूर्ण केले:
  - संसाधनांची साफसफाई आणि खर्च व्यवस्थापनाची उद्दिष्टे
  - `azd down` सुरक्षित इन्फ्रास्ट्रक्चर तरतूद रद्द करण्यासाठी वापर
  - सॉफ्ट-डिलीट केलेल्या कॉग्निटिव्ह सर्व्हिसेस पुनर्प्राप्त करण्याविषयी मार्गदर्शन
  - GitHub Copilot आणि Azure Portal साठी बोनस अन्वेषण सूचना

#### दुरुस्त केले
- **🔗 तुटलेल्या दुव्यांची दुरुस्ती**: 15 हून अधिक तुटलेले अंतर्गत दस्तऐवजीकरण दुवे दुरुस्त केले:
  - `docs/ai-foundry/ai-model-deployment.md`: microsoft-foundry-integration.md चे पथ दुरुस्त केले
  - `docs/troubleshooting/ai-troubleshooting.md`: ai-model-deployment.md आणि production-ai-practices.md चे पथ दुरुस्त केले
  - `docs/getting-started/first-project.md`: अस्तित्वात नसलेले cicd-integration.md बदलून deployment-guide.md वापरले
  - `examples/retail-scenario.md`: FAQ आणि समस्यानिवारण मार्गदर्शकाचे पथ दुरुस्त केले
  - `examples/container-app/microservices/README.md`: अभ्यासक्रमाचे मुख्यपृष्ठ आणि उपयोजन मार्गदर्शकाचे पथ दुरुस्त केले
  - `resources/faq.md` आणि `resources/glossary.md`: AI प्रकरणाचे संदर्भ अद्ययावत केले
  - `course-outline.md`: प्रशिक्षक मार्गदर्शक आणि AI कार्यशाळा प्रयोगशाळेचे संदर्भ दुरुस्त केले

- **📅 कार्यशाळा स्थिती बॅनर**: “निर्माणाधीन” ऐवजी फेब्रुवारी 2026 दिनांकासह सक्रिय कार्यशाळा स्थिती दाखवण्यासाठी अद्ययावत केले

- **🔗 कार्यशाळा नेव्हिगेशन**: कार्यशाळेच्या README.md मधील अस्तित्वात नसलेल्या lab-1-azd-basics फोल्डरकडे निर्देश करणारे तुटलेले नेव्हिगेशन दुवे दुरुस्त केले

#### बदलले
- **कार्यशाळा सादरीकरण**: “निर्माणाधीन” सूचना काढली; कार्यशाळा आता पूर्ण असून वापरासाठी तयार आहे
- **नेव्हिगेशन सुसंगतता**: सर्व कार्यशाळा मॉड्यूल्समध्ये मॉड्यूलदरम्यान योग्य नेव्हिगेशन असल्याची खात्री केली
- **शिकण्याच्या मार्गाचे संदर्भ**: योग्य microsoft-foundry पथ वापरण्यासाठी प्रकरणांमधील संदर्भ अद्ययावत केले

#### पडताळले
- ✅ सर्व इंग्रजी Markdown फाइल्समधील अंतर्गत दुवे वैध आहेत
- ✅ कार्यशाळेची 0-7 मॉड्यूल्स शिकण्याच्या उद्दिष्टांसह पूर्ण आहेत
- ✅ प्रकरणे आणि मॉड्यूल्समधील नेव्हिगेशन योग्यरीत्या कार्य करते
- ✅ Microsoft AZD वापरणाऱ्या AI विकासकांसाठी मजकूर योग्य आहे
- ✅ संपूर्ण मजकुरात नवशिक्यांसाठी सुलभ भाषा आणि रचना कायम ठेवली आहे
- ✅ CONTRIBUTING.md समुदायातील योगदानकर्त्यांसाठी स्पष्ट मार्गदर्शन देते

#### तांत्रिक अंमलबजावणी
- **दुवा पडताळणी**: स्वयंचलित PowerShell स्क्रिप्टने सर्व .md अंतर्गत दुवे तपासले
- **मजकूर परीक्षण**: कार्यशाळेची पूर्णता आणि नवशिक्यांसाठी उपयुक्ततेचा हस्तचालित आढावा
- **नेव्हिगेशन प्रणाली**: प्रकरण आणि मॉड्यूल नेव्हिगेशनच्या सुसंगत पद्धती लागू केल्या

#### नोंदी
- **व्याप्ती**: बदल केवळ इंग्रजी दस्तऐवजीकरणात लागू केले
- **भाषांतरे**: या आवृत्तीत भाषांतर फोल्डर्स अद्ययावत केले नाहीत (स्वयंचलित भाषांतर नंतर समक्रमित होईल)
- **कार्यशाळेचा कालावधी**: पूर्ण कार्यशाळेत आता 3-4 तासांचे प्रत्यक्ष शिक्षण मिळते

---

### [v3.8.0] - 2025-11-19

#### प्रगत दस्तऐवजीकरण: मॉनिटरिंग, सुरक्षा आणि मल्टी-एजंट पद्धती
**या आवृत्तीत Application Insights एकत्रीकरण, प्रमाणीकरण पद्धती आणि उत्पादन उपयोजनांसाठी मल्टी-एजंट समन्वय यांवरील सर्वसमावेशक A-ग्रेड धडे जोडले आहेत.**

#### जोडले
- **📊 Application Insights एकत्रीकरणाचा धडा**: यामध्ये `docs/pre-deployment/application-insights.md`:
  - स्वयंचलित तरतुदीसह AZD-केंद्रित उपयोजन
  - Application Insights + Log Analytics साठी संपूर्ण Bicep टेम्पलेट्स
  - सानुकूल टेलिमेट्रीसह कार्यरत Python अनुप्रयोग (1,200 हून अधिक ओळी)
  - AI/LLM मॉनिटरिंग पद्धती (Microsoft Foundry Models टोकन/खर्चाचा मागोवा)
  - 6 Mermaid आकृत्या (आर्किटेक्चर, वितरित ट्रेसिंग, टेलिमेट्री प्रवाह)
  - 3 प्रत्यक्ष सराव (अलर्ट, डॅशबोर्ड, AI मॉनिटरिंग)
  - Kusto क्वेरींची उदाहरणे आणि खर्च अनुकूलित करण्याच्या रणनीती
  - लाइव्ह मेट्रिक्स स्ट्रीमिंग आणि रिअल-टाइम डीबगिंग
  - उत्पादनासाठी तयार पद्धतींसह 40-50 मिनिटांचा शिकण्याचा कालावधी

- **🔐 प्रमाणीकरण आणि सुरक्षा पद्धतींचा धडा**: यामध्ये `docs/getting-started/authsecurity.md`:
  - 3 प्रमाणीकरण पद्धती (कनेक्शन स्ट्रिंग्ज, Key Vault, व्यवस्थापित ओळख)
  - सुरक्षित उपयोजनांसाठी संपूर्ण Bicep इन्फ्रास्ट्रक्चर टेम्पलेट्स
  - Azure SDK एकत्रीकरणासह Node.js अनुप्रयोग कोड
  - 3 संपूर्ण सराव (व्यवस्थापित ओळख, वापरकर्ता-नियुक्त ओळख आणि Key Vault रोटेशन सक्षम करणे)
  - सुरक्षा सर्वोत्तम पद्धती आणि RBAC संरचना
  - समस्यानिवारण मार्गदर्शक आणि खर्च विश्लेषण
  - उत्पादनासाठी तयार पासवर्डविरहित प्रमाणीकरण पद्धती

- **🤖 मल्टी-एजंट समन्वय पद्धतींचा धडा**: यामध्ये `docs/pre-deployment/coordination-patterns.md`:
  - 5 समन्वय पद्धती (अनुक्रमिक, समांतर, श्रेणीबद्ध, इव्हेंट-चालित, एकमताधारित)
  - ऑर्केस्ट्रेटर सेवेची संपूर्ण अंमलबजावणी (Python/Flask, 1,500 हून अधिक ओळी)
  - 3 विशेषीकृत एजंट अंमलबजावण्या (संशोधक, लेखक, संपादक)
  - संदेश रांगेत ठेवण्यासाठी Service Bus एकत्रीकरण
  - वितरित प्रणालींसाठी Cosmos DB स्थिती व्यवस्थापन
  - एजंटमधील परस्परसंवाद दाखवणाऱ्या 6 Mermaid आकृत्या
  - 3 प्रगत सराव (टाइमआउट हाताळणी, पुन्हा प्रयत्न तर्क, सर्किट ब्रेकर)
  - खर्चाचा तपशील ($240-565/महिना) अनुकूलन रणनीतींसह
  - मॉनिटरिंगसाठी Application Insights एकत्रीकरण

#### वर्धित
- **पूर्व-उपयोजन प्रकरण**: आता सर्वसमावेशक मॉनिटरिंग आणि समन्वय पद्धती समाविष्ट आहेत
- **सुरुवात प्रकरण**: व्यावसायिक प्रमाणीकरण पद्धतींसह वर्धित
- **उत्पादन तयारी**: सुरक्षेपासून निरीक्षणक्षमतेपर्यंतचे संपूर्ण कव्हरेज
- **अभ्यासक्रमाची रूपरेषा**: प्रकरण 3 आणि 6 मधील नवीन धड्यांचे संदर्भ देण्यासाठी अद्ययावत केले

#### बदलले
- **शिकण्याची प्रगती**: संपूर्ण अभ्यासक्रमात सुरक्षा आणि मॉनिटरिंगचे अधिक चांगले एकत्रीकरण
- **दस्तऐवजीकरण गुणवत्ता**: सुसंगत A-ग्रेड मानके (95-97%) नवीन धड्यांमध्ये
- **उत्पादन पद्धती**: एंटरप्राइझ उपयोजनांसाठी सुरुवातीपासून शेवटपर्यंतचे संपूर्ण कव्हरेज

#### सुधारले
- **विकासक अनुभव**: विकासापासून उत्पादन मॉनिटरिंगपर्यंतचा स्पष्ट मार्ग
- **सुरक्षा मानके**: प्रमाणीकरण आणि गुपिते व्यवस्थापनासाठी व्यावसायिक पद्धती
- **निरीक्षणक्षमता**: AZD सह संपूर्ण Application Insights एकत्रीकरण
- **AI वर्कलोड्स**: Microsoft Foundry Models आणि मल्टी-एजंट प्रणालींसाठी विशेष मॉनिटरिंग

#### पडताळले
- ✅ सर्व धड्यांमध्ये कार्यरत कोड पूर्ण स्वरूपात समाविष्ट आहे (तुकडे नाहीत)
- ✅ दृश्यात्मक शिक्षणासाठी Mermaid आकृत्या (3 धड्यांमध्ये एकूण 19)
- ✅ पडताळणीच्या टप्प्यांसह प्रत्यक्ष सराव (एकूण 9)
- ✅ उत्पादनासाठी तयार Bicep टेम्पलेट्सद्वारे उपयोजित करता येतात `azd up`
- ✅ खर्च विश्लेषण आणि अनुकूलन रणनीती
- ✅ समस्यानिवारण मार्गदर्शक आणि सर्वोत्तम पद्धती
- ✅ पडताळणी कमांड्ससह ज्ञान तपासणी

#### दस्तऐवजीकरण श्रेणीकरणाचे निकाल
- **docs/pre-deployment/application-insights.md**: - सर्वसमावेशक मॉनिटरिंग मार्गदर्शक
- **docs/getting-started/authsecurity.md**: - व्यावसायिक सुरक्षा पद्धती
- **docs/pre-deployment/coordination-patterns.md**: - प्रगत मल्टी-एजंट आर्किटेक्चर
- **एकूण नवीन सामग्री**: - सातत्यपूर्ण उच्च-गुणवत्तेची मानके

#### तांत्रिक अंमलबजावणी
- **Application Insights**: Log Analytics + सानुकूल टेलीमेट्री + वितरित ट्रेसिंग
- **प्रमाणीकरण**: Managed Identity + Key Vault + RBAC पद्धती
- **मल्टी-एजंट**: Service Bus + Cosmos DB + Container Apps + ऑर्केस्ट्रेशन
- **देखरेख**: थेट मेट्रिक्स + Kusto क्वेरीज + सूचना + डॅशबोर्ड
- **खर्च व्यवस्थापन**: सॅम्पलिंग धोरणे, रिटेन्शन धोरणे, बजेट नियंत्रण

### [v3.7.0] - 2025-11-19

#### दस्तऐवजीकरणाच्या गुणवत्तेत सुधारणा आणि नवीन Microsoft Foundry Models उदाहरण
**या आवृत्तीत संपूर्ण रिपॉझिटरीमधील दस्तऐवजीकरणाची गुणवत्ता सुधारली आहे आणि gpt-4.1 चॅट इंटरफेससह Microsoft Foundry Models तैनातीचे संपूर्ण उदाहरण जोडले आहे.**

#### जोडले
- **🤖 Microsoft Foundry Models चॅट उदाहरण**: येथे कार्यरत अंमलबजावणीसह gpt-4.1 ची संपूर्ण तैनाती `examples/azure-openai-chat/`:
  - Microsoft Foundry Models चे संपूर्ण इन्फ्रास्ट्रक्चर (gpt-4.1 मॉडेल तैनाती)
  - संभाषणाचा इतिहास असलेला Python कमांड-लाइन चॅट इंटरफेस
  - API की सुरक्षितपणे साठवण्यासाठी Key Vault एकत्रीकरण
  - टोकन वापराचा मागोवा आणि खर्चाचा अंदाज
  - दर मर्यादा आणि त्रुटी हाताळणी
  - 35-45 मिनिटांच्या तैनाती मार्गदर्शकासह सर्वसमावेशक README
  - उत्पादनासाठी तयार 11 फाइल्स (Bicep टेम्पलेट्स, Python अॅप, कॉन्फिगरेशन)
- **📚 दस्तऐवजीकरणातील सराव**: कॉन्फिगरेशन मार्गदर्शकात प्रत्यक्ष सराव जोडले:
  - सराव 1: बहु-पर्यावरण कॉन्फिगरेशन (15 मिनिटे)
  - सराव 2: सिक्रेट व्यवस्थापनाचा सराव (10 मिनिटे)
  - स्पष्ट यश निकष आणि पडताळणीच्या पायऱ्या
- **✅ तैनाती पडताळणी**: तैनाती मार्गदर्शकात पडताळणी विभाग जोडला:
  - हेल्थ चेक प्रक्रिया
  - यश निकषांची तपासणीसूची
  - सर्व तैनाती कमांडसाठी अपेक्षित आउटपुट
  - समस्यानिवारणासाठी झटपट संदर्भ

#### सुधारित
- **उदाहरणे/README.md**: A-ग्रेड गुणवत्तेसाठी अद्ययावत (93%):
  - संबंधित सर्व विभागांमध्ये azure-openai-chat जोडले
  - स्थानिक उदाहरणांची संख्या 3 वरून 4 केली
  - AI Application Examples तक्त्यात जोडले
  - मध्यम स्तरावरील वापरकर्त्यांसाठी Quick Start मध्ये समाविष्ट केले
  - Microsoft Foundry Templates विभागात जोडले
  - Comparison Matrix आणि तंत्रज्ञान शोध विभाग अद्ययावत केले
- **दस्तऐवजीकरणाची गुणवत्ता**: B+ सुधारून (87%) → A- (92%) docs फोल्डरमधील:
  - महत्त्वाच्या कमांड उदाहरणांसाठी अपेक्षित आउटपुट जोडले
  - कॉन्फिगरेशनमधील बदलांसाठी पडताळणीच्या पायऱ्या समाविष्ट केल्या
  - व्यावहारिक सरावांद्वारे प्रत्यक्ष शिकण्याचा अनुभव अधिक समृद्ध केला

#### बदलले
- **शिकण्याची प्रगती**: मध्यम स्तरावरील शिकणाऱ्यांसाठी AI उदाहरणांचे अधिक चांगले एकत्रीकरण
- **दस्तऐवजीकरणाची रचना**: स्पष्ट परिणामांसह अधिक कृतीयोग्य सराव
- **पडताळणी प्रक्रिया**: महत्त्वाच्या कार्यप्रवाहांमध्ये स्पष्ट यश निकष जोडले

#### सुधारित
- **डेव्हलपर अनुभव**: Microsoft Foundry Models तैनात करण्यासाठी आता 35-45 मिनिटे लागतात (गुंतागुंतीच्या पर्यायांसाठी लागणाऱ्या 60-90 मिनिटांच्या तुलनेत)
- **खर्चातील पारदर्शकता**: स्पष्ट खर्च अंदाज ($50-200/महिना) Microsoft Foundry Models उदाहरणासाठी
- **शिकण्याचा मार्ग**: AI डेव्हलपर्सना azure-openai-chat सह स्पष्ट सुरुवातीचा पर्याय
- **दस्तऐवजीकरण मानके**: अपेक्षित आउटपुट आणि पडताळणीच्या पायऱ्यांमध्ये सातत्य

#### पडताळले
- ✅ Microsoft Foundry Models उदाहरण पूर्णपणे कार्यरत आहे; त्यात `azd up`
- ✅ अंमलबजावणीच्या सर्व 11 फाइल्स सिंटॅक्सदृष्ट्या योग्य आहेत
- ✅ README मधील सूचना प्रत्यक्ष तैनातीच्या अनुभवाशी जुळतात
- ✅ 8+ ठिकाणी दस्तऐवजीकरणाच्या लिंक्स अद्ययावत केल्या
- ✅ उदाहरणांची अनुक्रमणिका 4 स्थानिक उदाहरणे अचूकपणे दर्शवते
- ✅ तक्त्यांमध्ये बाह्य लिंकची पुनरावृत्ती नाही
- ✅ सर्व नेव्हिगेशन संदर्भ योग्य आहेत

#### तांत्रिक अंमलबजावणी
- **Microsoft Foundry Models आर्किटेक्चर**: gpt-4.1 + Key Vault + Container Apps पद्धत
- **सुरक्षा**: Managed Identity साठी सज्ज; सिक्रेट्स Key Vault मध्ये
- **देखरेख**: Application Insights एकत्रीकरण
- **खर्च व्यवस्थापन**: टोकनचा मागोवा आणि वापराचे ऑप्टिमायझेशन
- **तैनाती**: एकच `azd up` संपूर्ण सेटअपसाठी कमांड

### [v3.6.0] - 2025-11-19

#### मोठे अद्यतन: Container App तैनातीची उदाहरणे
**या आवृत्तीत Azure Developer CLI वापरून कंटेनर अॅप्स तैनात करण्याची सर्वसमावेशक, उत्पादनासाठी तयार उदाहरणे सादर केली आहेत (AZD)संपूर्ण दस्तऐवजीकरण आणि शिकण्याच्या मार्गातील एकत्रीकरणासह.**

#### जोडले
- **🚀 Container App उदाहरणे**: मधील नवीन स्थानिक उदाहरणे `examples/container-app/`:
  - [मास्टर मार्गदर्शक](examples/container-app/README.md): कंटेनराइज्ड तैनाती, झटपट सुरुवात, उत्पादन आणि प्रगत पद्धतींचा संपूर्ण आढावा
  - [साधा Flask API](../../examples/container-app/simple-flask-api): स्केल-टू-झिरो, हेल्थ प्रोब्स, देखरेख आणि समस्यानिवारणासह नवशिक्यांसाठी अनुकूल REST API
  - [मायक्रोसर्व्हिसेस आर्किटेक्चर](../../examples/container-app/microservices): उत्पादनासाठी तयार मल्टी-सर्व्हिस तैनाती (API Gateway, Product, Order, User, Notification), असिंक्रोनस मेसेजिंग, Service Bus, Cosmos DB, Azure SQL, वितरित ट्रेसिंग, ब्लू-ग्रीन/कॅनरी तैनाती
- **सर्वोत्तम पद्धती**: कंटेनराइज्ड वर्कलोडसाठी सुरक्षा, देखरेख, खर्च ऑप्टिमायझेशन आणि CI/CD मार्गदर्शन
- **कोड नमुने**: संपूर्ण `azure.yaml`, Bicep टेम्पलेट्स आणि बहुभाषिक सेवा अंमलबजावणी (Python, Node.js, C#, Go)
- **चाचणी आणि समस्यानिवारण**: एंड-टू-एंड चाचणी परिस्थिती, देखरेख कमांड्स, समस्यानिवारण मार्गदर्शन

#### बदलले
- **README.md**: नवीन container app उदाहरणे "Local Examples - Container Applications" अंतर्गत दाखवण्यासाठी आणि त्यांना लिंक करण्यासाठी अद्ययावत केले
- **उदाहरणे/README.md**: container app उदाहरणे ठळकपणे दाखवण्यासाठी, तुलना मॅट्रिक्समधील नोंदी जोडण्यासाठी आणि तंत्रज्ञान/आर्किटेक्चर संदर्भ अद्ययावत करण्यासाठी सुधारित केले
- **अभ्यासक्रमाची रूपरेषा आणि अभ्यास मार्गदर्शक**: संबंधित प्रकरणांमध्ये नवीन container app उदाहरणे आणि तैनाती पद्धतींचे संदर्भ देण्यासाठी अद्ययावत केले

#### पडताळले
- ✅ सर्व नवीन उदाहरणे तैनात करता येतात आणि `azd up` सर्वोत्तम पद्धतींचे पालन करतात
- ✅ दस्तऐवजीकरणातील परस्पर-लिंक्स आणि नेव्हिगेशन अद्ययावत केले
- ✅ उदाहरणांमध्ये नवशिक्यांपासून प्रगत परिस्थितींपर्यंत, उत्पादनासाठी तयार मायक्रोसर्व्हिसेससह, सर्व बाबी समाविष्ट आहेत

#### टिपा
- **व्याप्ती**: फक्त इंग्रजी दस्तऐवजीकरण आणि उदाहरणे
- **पुढील पायऱ्या**: अधिक प्रगत कंटेनर पद्धती आणि CI सह विस्तार/भविष्यातील आवृत्त्यांमध्ये CD स्वयंचलन

### [v3.5.0] - 2025-11-19

#### उत्पादनाचे पुनर्ब्रँडिंग: Microsoft Foundry
**या आवृत्तीत Microsoft च्या अधिकृत पुनर्ब्रँडिंगनुसार, सर्व इंग्रजी दस्तऐवजीकरणामध्ये "Microsoft Foundry" हे उत्पादननाव बदलून "Microsoft Foundry" केले आहे.**

#### बदलले
- **🔄 उत्पादननाम अद्यतन**: "Microsoft Foundry" वरून "Microsoft Foundry" असे संपूर्ण पुनर्ब्रँडिंग
  - इंग्रजी दस्तऐवजीकरणातील सर्व संदर्भ अद्ययावत केले `docs/` फोल्डर
  - फोल्डरचे नाव बदलले: `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - फाइलचे नाव बदलले: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - 7 दस्तऐवजीकरण फाइल्समधील एकूण 23 सामग्री संदर्भ अद्ययावत केले

- **📁 फोल्डर संरचनेतील बदल**:
  - `docs/ai-foundry/` याचे नाव बदलून `docs/microsoft-foundry/`
  - नवीन फोल्डर संरचनेनुसार सर्व परस्पर-संदर्भ अद्ययावत केले
  - सर्व दस्तऐवजीकरणातील नेव्हिगेशन लिंक्स पडताळल्या

- **📄 फाइलची नावे बदलली**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - नवीन फाइलनावाचा संदर्भ देण्यासाठी सर्व अंतर्गत लिंक्स अद्ययावत केल्या

#### अद्ययावत केलेल्या फाइल्स
- **प्रकरणांचे दस्तऐवजीकरण** (7 फाइल्स):
  - `docs/microsoft-foundry/ai-model-deployment.md` - नेव्हिगेशन लिंक्समधील 3 अद्यतने
  - `docs/microsoft-foundry/ai-workshop-lab.md` - उत्पादननामाचे 4 संदर्भ अद्ययावत केले
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - आधीपासून Microsoft Foundry वापरत आहे (मागील अद्यतनांपासून)
  - `docs/microsoft-foundry/production-ai-practices.md` - 3 संदर्भ अद्ययावत केले (आढावा, समुदायाचा अभिप्राय, दस्तऐवजीकरण)
  - `docs/getting-started/azd-basics.md` - परस्पर-संदर्भांच्या 4 लिंक्स अद्ययावत केल्या
  - `docs/getting-started/first-project.md` - प्रकरणाच्या नेव्हिगेशन लिंक्सपैकी 2 अद्ययावत केल्या
  - `docs/getting-started/installation.md` - पुढील प्रकरणाच्या 2 लिंक्स अद्ययावत केल्या
  - `docs/troubleshooting/ai-troubleshooting.md` - 3 संदर्भ अद्ययावत केले (नेव्हिगेशन, Discord समुदाय)
  - `docs/troubleshooting/common-issues.md` - 1 नेव्हिगेशन लिंक अद्ययावत केली
  - `docs/troubleshooting/debugging.md` - 1 नेव्हिगेशन लिंक अद्ययावत केली

- **अभ्यासक्रमाच्या संरचनेतील फाइल्स** (2 फाइल्स):
  - `README.md` - 17 संदर्भ अद्ययावत केले (अभ्यासक्रमाचा आढावा, प्रकरणांची शीर्षके, टेम्पलेट्स विभाग, समुदायविषयक निरीक्षणे)
  - `course-outline.md` - 14 संदर्भ अद्ययावत केले (आढावा, शिकण्याची उद्दिष्टे, प्रकरणाची साधने)

#### पडताळले
- ✅ इंग्रजी दस्तऐवजांमध्ये "ai-foundry" फोल्डर पाथचे कोणतेही संदर्भ शिल्लक नाहीत
- ✅ इंग्रजी दस्तऐवजांमध्ये "Microsoft Foundry" उत्पादननामाचे कोणतेही संदर्भ शिल्लक नाहीत
- ✅ नवीन फोल्डर संरचनेसह सर्व नेव्हिगेशन लिंक्स कार्यरत आहेत
- ✅ फाइल आणि फोल्डरची नावे यशस्वीरित्या बदलली
- ✅ प्रकरणांमधील परस्पर-संदर्भ पडताळले

#### टिपा
- **व्याप्ती**: इंग्रजी दस्तऐवजीकरणातील बदल फक्त `docs/` फोल्डरवर लागू केले
- **भाषांतरे**: भाषांतर फोल्डर्स (`translations/`) या आवृत्तीत अद्ययावत केले नाहीत
- **कार्यशाळा**: कार्यशाळेची सामग्री (`workshop/`) या आवृत्तीत अद्ययावत केली नाही
- **उदाहरणे**: उदाहरणांच्या फाइल्समध्ये अजूनही जुनी नामपद्धती असू शकते (भविष्यातील अद्यतनात हाताळले जाईल)
- **बाह्य लिंक्स**: बाह्य URL आणि GitHub रिपॉझिटरीचे संदर्भ तसेच ठेवले आहेत

#### योगदानकर्त्यांसाठी स्थलांतर मार्गदर्शक
तुमच्या स्थानिक ब्रँचेसमध्ये किंवा दस्तऐवजीकरणात जुन्या संरचनेचे संदर्भ असल्यास:
1. फोल्डरचे संदर्भ अद्ययावत करा: `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. फाइलचे संदर्भ अद्ययावत करा: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. उत्पादनाचे नाव बदला: "Microsoft Foundry" → "Microsoft Foundry"
4. सर्व अंतर्गत दस्तऐवजीकरण लिंक्स अजूनही कार्यरत आहेत याची पडताळणी करा

---

### [v3.4.0] - 2025-10-24

#### इन्फ्रास्ट्रक्चर प्रिव्ह्यू आणि पडताळणीतील सुधारणा
**या आवृत्तीत Azure Developer CLI च्या नवीन प्रिव्ह्यू वैशिष्ट्यासाठी सर्वसमावेशक समर्थन दिले आहे आणि कार्यशाळेतील वापरकर्ता अनुभव सुधारला आहे.**

#### जोडले
- **🧪 azd provision --preview वैशिष्ट्याचे दस्तऐवजीकरण**: नवीन इन्फ्रास्ट्रक्चर प्रिव्ह्यू क्षमतेचे सर्वसमावेशक कव्हरेज
  - चीट शीटमध्ये कमांड संदर्भ आणि वापराची उदाहरणे
  - वापराची उदाहरणे आणि फायदे यांसह प्रोव्हिजनिंग मार्गदर्शकात तपशीलवार एकत्रीकरण
  - अधिक सुरक्षित तैनाती पडताळणीसाठी प्री-फ्लाइट तपासणीचे एकत्रीकरण
  - सुरक्षेला प्राधान्य देणाऱ्या तैनाती पद्धतींसह सुरुवात मार्गदर्शक अद्ययावत केले
- **🚧 कार्यशाळेची स्थिती दर्शवणारा बॅनर**: कार्यशाळेच्या विकासस्थितीची माहिती देणारा व्यावसायिक HTML बॅनर
  - वापरकर्त्यांशी स्पष्ट संवाद साधण्यासाठी बांधकामाचे संकेत असलेली ग्रेडियंट रचना
  - पारदर्शकतेसाठी शेवटच्या अद्यतनाची वेळ
  - सर्व प्रकारच्या उपकरणांसाठी मोबाइल-अनुकूल रचना

#### सुधारित
- **इन्फ्रास्ट्रक्चरची सुरक्षा**: तैनातीच्या संपूर्ण दस्तऐवजीकरणात प्रिव्ह्यू कार्यक्षमता समाविष्ट केली
- **तैनातीपूर्व पडताळणी**: स्वयंचलित स्क्रिप्टमध्ये आता इन्फ्रास्ट्रक्चर प्रिव्ह्यू चाचणी समाविष्ट आहे
- **डेव्हलपर कार्यप्रवाह**: सर्वोत्तम पद्धत म्हणून प्रिव्ह्यू समाविष्ट करण्यासाठी कमांड क्रम अद्ययावत केले
- **कार्यशाळेचा अनुभव**: सामग्रीच्या विकासस्थितीबद्दल वापरकर्त्यांसाठी स्पष्ट अपेक्षा निश्चित केल्या

#### बदलले
- **तैनातीच्या सर्वोत्तम पद्धती**: प्रिव्ह्यू-प्रथम कार्यप्रवाह आता शिफारस केलेला दृष्टिकोन आहे
- **दस्तऐवजीकरणाचा क्रम**: शिकण्याच्या प्रक्रियेत इन्फ्रास्ट्रक्चरची पडताळणी आधीच्या टप्प्यावर आणली
- **कार्यशाळेचे सादरीकरण**: विकासाच्या स्पष्ट वेळापत्रकासह व्यावसायिक स्थितीविषयक संवाद

#### सुधारित
- **सुरक्षेला प्राधान्य देणारा दृष्टिकोन**: तैनातीपूर्वी इन्फ्रास्ट्रक्चरमधील बदलांची पडताळणी करता येते
- **टीममधील सहयोग**: पुनरावलोकन आणि मंजुरीसाठी प्रिव्ह्यूचे परिणाम शेअर करता येतात
- **खर्चाची जाणीव**: प्रोव्हिजनिंगपूर्वी संसाधनांच्या खर्चाची अधिक चांगली समज
- **जोखीम कमी करणे**: आगाऊ पडताळणीमुळे तैनातीतील अपयश कमी

#### तांत्रिक अंमलबजावणी
- **अनेक दस्तऐवजांमधील एकत्रीकरण**: प्रिव्ह्यू वैशिष्ट्याचे 4 महत्त्वाच्या फाइल्समध्ये दस्तऐवजीकरण
- **कमांड पद्धती**: संपूर्ण दस्तऐवजीकरणात सुसंगत सिंटॅक्स आणि उदाहरणे
- **सर्वोत्तम पद्धतींचे एकत्रीकरण**: पडताळणी कार्यप्रवाह आणि स्क्रिप्टमध्ये प्रिव्ह्यू समाविष्ट
- **दृश्य संकेत**: शोधता यावे यासाठी नवीन वैशिष्ट्यांची स्पष्ट खूण

#### कार्यशाळेचे इन्फ्रास्ट्रक्चर
- **स्थितीविषयक संवाद**: ग्रेडियंट शैली असलेला व्यावसायिक HTML बॅनर
- **वापरकर्ता अनुभव**: विकासस्थिती स्पष्ट असल्याने संभ्रम टळतो
- **व्यावसायिक सादरीकरण**: अपेक्षा स्पष्ट करताना रिपॉझिटरीची विश्वासार्हता कायम ठेवते
- **वेळापत्रकातील पारदर्शकता**: जबाबदारीसाठी ऑक्टोबर 2025 चे शेवटच्या अद्यतनाचे टाइमस्टॅम्प

### [v3.3.0] - 2025-09-24

#### सुधारित कार्यशाळा सामग्री आणि परस्परसंवादी शिक्षण अनुभव
**या आवृत्तीत ब्राउझर-आधारित परस्परसंवादी मार्गदर्शक आणि संरचित शिकण्याचे मार्ग असलेली सर्वसमावेशक कार्यशाळा सामग्री सादर केली आहे.**

#### जोडले
- **🎥 परस्परसंवादी कार्यशाळा मार्गदर्शक**: MkDocs प्रिव्ह्यू क्षमतेसह ब्राउझर-आधारित कार्यशाळेचा अनुभव
- **📝 संरचित कार्यशाळा सूचना**: शोधापासून सानुकूलनापर्यंतचा 7 टप्प्यांचा मार्गदर्शित शिकण्याचा मार्ग
  - 0-Introduction: कार्यशाळेचा आढावा आणि सेटअप
  - 1-Select-AI-Template: टेम्पलेट शोधण्याची आणि निवडण्याची प्रक्रिया
  - 2-Validate-AI-Template: तैनाती आणि पडताळणी प्रक्रिया
  - 3-Deconstruct-AI-Template: टेम्पलेट आर्किटेक्चर समजून घेणे
  - 4-Configure-AI-Template: कॉन्फिगरेशन आणि सानुकूलन
  - 5-Customize-AI-Template: प्रगत बदल आणि पुनरावृत्ती
  - 6-Teardown-Infrastructure: क्लीनअप आणि संसाधन व्यवस्थापन
  - 7-Wrap-up: सारांश आणि पुढील पायऱ्या
- **🛠️ कार्यशाळेची साधने**: शिकण्याचा अनुभव अधिक समृद्ध करण्यासाठी Material थीमसह MkDocs कॉन्फिगरेशन
- **🎯 प्रत्यक्ष कृतीवर आधारित शिकण्याचा मार्ग**: 3-टप्प्यांची पद्धत (शोध → तैनाती → सानुकूलन)
- **📱 GitHub Codespaces एकत्रीकरण**: विकास वातावरणाची सुलभ सेटअप प्रक्रिया

#### सुधारित
- **AI कार्यशाळा प्रयोगशाळा**: 2-3 तासांचा सर्वसमावेशक, संरचित शिकण्याचा अनुभव जोडला
- **कार्यशाळेचे दस्तऐवजीकरण**: नेव्हिगेशन आणि दृश्य सहाय्यांसह व्यावसायिक सादरीकरण
- **शिकण्याची प्रगती**: टेम्पलेट निवडीपासून उत्पादन तैनातीपर्यंत स्पष्ट टप्प्याटप्प्याचे मार्गदर्शन
- **डेव्हलपर अनुभव**: विकास कार्यप्रवाह अधिक सुलभ करणारी एकात्मिक साधने

#### सुधारित
- **सुलभता**: शोध, कॉपीची सुविधा आणि थीम बदलण्याचा पर्याय असलेला ब्राउझर-आधारित इंटरफेस
- **स्वतःच्या गतीने शिकणे**: वेगवेगळ्या शिकण्याच्या गतीनुसार जुळवून घेता येणारी लवचिक कार्यशाळा रचना
- **व्यावहारिक उपयोग**: वास्तविक जगातील AI टेम्पलेट तैनातीच्या परिस्थिती
- **समुदाय एकत्रीकरण**: कार्यशाळेसाठी मदत आणि सहकार्यासाठी Discord एकत्रीकरण

#### कार्यशाळेची वैशिष्ट्ये
- **अंतर्गत शोध**: कीवर्ड आणि धडे झटपट शोधा
- **कोड ब्लॉक्स कॉपी करा**: सर्व कोड उदाहरणांसाठी होव्हर करून कॉपी करण्याची सुविधा
- **थीम टॉगल**: गडद/विविध पसंतींसाठी लाइट मोड समर्थन
- **दृश्य सामग्री**: समज अधिक सुलभ करण्यासाठी स्क्रीनशॉट आणि आकृत्या
- **मदत एकत्रीकरण**: समुदायाच्या मदतीसाठी थेट Discord प्रवेश

### [v3.2.0] - 2025-09-17

#### मुख्य नेव्हिगेशनची पुनर्रचना आणि प्रकरण-आधारित शिक्षण प्रणाली
**या आवृत्तीत संपूर्ण रिपॉझिटरीमध्ये सुधारित नेव्हिगेशनसह सर्वसमावेशक प्रकरण-आधारित शिक्षण रचना समाविष्ट केली आहे.**

#### जोडले
- **📚 प्रकरण-आधारित शिक्षण प्रणाली**: संपूर्ण अभ्यासक्रमाची ८ टप्प्यांत प्रगतीशील शिक्षण प्रकरणांमध्ये पुनर्रचना केली
  - प्रकरण १: पाया आणि द्रुत प्रारंभ (⭐ - ३०–४५ मिनिटे)
  - प्रकरण २: AI-प्रथम विकास (⭐⭐ - १–२ तास)
  - प्रकरण ३: कॉन्फिगरेशन आणि प्रमाणीकरण (⭐⭐ - ४५–६० मिनिटे)
  - प्रकरण ४: कोड म्हणून पायाभूत सुविधा आणि उपयोजन (⭐⭐⭐ - १–१.५ तास)
  - प्रकरण ५: बहु-एजंट AI उपाय (⭐⭐⭐⭐ - २–३ तास)
  - प्रकरण ६: उपयोजनपूर्व प्रमाणीकरण आणि नियोजन (⭐⭐ - १ तास)
  - प्रकरण ७: समस्यानिवारण आणि डीबगिंग (⭐⭐ - १–१.५ तास)
  - प्रकरण ८: उत्पादन आणि एंटरप्राइझ पद्धती (⭐⭐⭐⭐ - २–३ तास)
- **📚 सर्वसमावेशक नेव्हिगेशन प्रणाली**: सर्व दस्तऐवजांमध्ये सुसंगत नेव्हिगेशन शीर्षके आणि तळटीपा
- **🎯 प्रगतीचा मागोवा**: अभ्यासक्रम पूर्णत्व तपासणीसूची आणि शिक्षण पडताळणी प्रणाली
- **🗺शिक्षण मार्गदर्शन**: अनुभवाची पातळी आणि उद्दिष्टांनुसार स्पष्ट प्रवेशबिंदू
- **🔗 परस्पर-संदर्भ नेव्हिगेशन**: संबंधित प्रकरणे आणि पूर्वतयारीचे दुवे स्पष्टपणे दिले आहेत

#### सुधारित
- **README रचना**: प्रकरण-आधारित व्यवस्थापनासह संरचित शिक्षण मंचात रूपांतरित
- **दस्तऐवज नेव्हिगेशन**: आता प्रत्येक पृष्ठावर प्रकरणाचा संदर्भ आणि प्रगतीचे मार्गदर्शन आहे
- **टेम्पलेट व्यवस्था**: उदाहरणे आणि टेम्पलेट्स योग्य शिक्षण प्रकरणांशी जोडली
- **संसाधन एकत्रीकरण**: चीट शीट्स, वारंवार विचारले जाणारे प्रश्न आणि अभ्यास मार्गदर्शिका संबंधित प्रकरणांशी जोडल्या
- **कार्यशाळा एकत्रीकरण**: प्रत्यक्ष प्रयोगशाळा अनेक प्रकरणांच्या शिक्षण उद्दिष्टांशी जोडल्या

#### बदलले
- **शिक्षणातील प्रगती**: रेषीय दस्तऐवजीकरणाऐवजी लवचिक प्रकरण-आधारित शिक्षण
- **कॉन्फिगरेशनचे स्थान**: शिक्षणाचा प्रवाह अधिक चांगला होण्यासाठी कॉन्फिगरेशन मार्गदर्शिका प्रकरण ३ म्हणून ठेवली
- **AI सामग्रीचे एकत्रीकरण**: संपूर्ण शिक्षणप्रवासात AI-विशिष्ट सामग्रीचे अधिक चांगले एकत्रीकरण
- **उत्पादनविषयक सामग्री**: एंटरप्राइझ शिकणाऱ्यांसाठी प्रगत पद्धती प्रकरण ८ मध्ये एकत्रित केल्या

#### सुधारित
- **वापरकर्ता अनुभव**: स्पष्ट नेव्हिगेशन ब्रेडक्रंब आणि प्रकरण-प्रगती दर्शक
- **सुलभता**: अभ्यासक्रमात सहजपणे पुढे जाण्यासाठी सुसंगत नेव्हिगेशन पद्धती
- **व्यावसायिक सादरीकरण**: शैक्षणिक आणि कॉर्पोरेट प्रशिक्षणासाठी योग्य विद्यापीठ-शैलीतील अभ्यासक्रम रचना
- **शिक्षण कार्यक्षमता**: सुधारित व्यवस्थेमुळे संबंधित सामग्री शोधण्याचा वेळ कमी झाला

#### तांत्रिक अंमलबजावणी
- **नेव्हिगेशन शीर्षके**: ४० हून अधिक दस्तऐवज फाइल्समध्ये प्रमाणित प्रकरण नेव्हिगेशन
- **तळटीप नेव्हिगेशन**: सुसंगत प्रगती मार्गदर्शन आणि प्रकरण पूर्णत्व दर्शक
- **परस्पर दुवे**: संबंधित संकल्पना जोडणारी सर्वसमावेशक अंतर्गत दुवा प्रणाली
- **प्रकरण मॅपिंग**: टेम्पलेट्स आणि उदाहरणे शिक्षण उद्दिष्टांशी स्पष्टपणे जोडली

#### अभ्यास मार्गदर्शिकेतील सुधारणा
- **📚 सर्वसमावेशक शिक्षण उद्दिष्टे**: ८-प्रकरणांच्या प्रणालीशी जुळवून अभ्यास मार्गदर्शिकेची पुनर्रचना केली
- **🎯 प्रकरण-आधारित मूल्यमापन**: प्रत्येक प्रकरणात विशिष्ट शिक्षण उद्दिष्टे आणि व्यावहारिक सराव आहेत
- **📋 प्रगतीचा मागोवा**: मोजता येण्याजोगे परिणाम आणि पूर्णत्व तपासणीसूची असलेले साप्ताहिक शिक्षण वेळापत्रक
- **❓ मूल्यमापन प्रश्न**: व्यावसायिक परिणामांसह प्रत्येक प्रकरणासाठी ज्ञान-पडताळणी प्रश्न
- **🛠व्यावहारिक सराव**: प्रत्यक्ष उपयोजन परिस्थिती आणि समस्यानिवारणासह कृतीशील उपक्रम
- **📊 कौशल्यातील प्रगती**: कारकीर्द विकासावर लक्ष केंद्रित करून मूलभूत संकल्पनांपासून एंटरप्राइझ पद्धतींपर्यंतची स्पष्ट प्रगती
- **🎓 प्रमाणन आराखडा**: व्यावसायिक विकासाचे परिणाम आणि समुदाय मान्यता प्रणाली
- **⏱कालरेषा व्यवस्थापन**: महत्त्वाच्या टप्प्यांच्या पडताळणीसह संरचित १० आठवड्यांची शिक्षण योजना

### [v3.1.0] - 2025-09-17

#### सुधारित बहु-एजंट AI उपाय
**या आवृत्तीत एजंटची नावे अधिक सुस्पष्ट करून आणि दस्तऐवजीकरण सुधारून बहु-एजंट किरकोळ विक्री उपाय अधिक चांगला केला आहे.**

#### बदलले
- **बहु-एजंट संज्ञावली**: अधिक स्पष्ट समजासाठी किरकोळ विक्रीच्या बहु-एजंट उपायात सर्वत्र "Cora agent" ऐवजी "Customer agent" वापरले
- **एजंट आर्किटेक्चर**: सुसंगत "Customer agent" नामकरणासाठी सर्व दस्तऐवज, ARM टेम्पलेट्स आणि कोड उदाहरणे अद्ययावत केली
- **कॉन्फिगरेशन उदाहरणे**: अद्ययावत नामकरण पद्धतींसह एजंट कॉन्फिगरेशन पद्धती आधुनिक केल्या
- **दस्तऐवजीकरणातील सुसंगतता**: सर्व संदर्भांमध्ये व्यावसायिक आणि वर्णनात्मक एजंट नावे वापरली असल्याची खात्री केली

#### सुधारित
- **ARM टेम्पलेट पॅकेज**: Customer agent संदर्भांसह retail-multiagent-arm-template अद्ययावत केले
- **आर्किटेक्चर आकृत्या**: अद्ययावत एजंट नामकरणासह Mermaid आकृत्या ताज्या केल्या
- **कोड उदाहरणे**: Python वर्ग आणि अंमलबजावणी उदाहरणांमध्ये आता CustomerAgent हे नाव वापरले आहे
- **पर्यावरण चल**: सर्व उपयोजन स्क्रिप्ट अद्ययावत केल्या, जेणेकरून त्यांमध्ये CUSTOMER_AGENT_NAME नामकरण पद्धती वापरल्या जातील

#### सुधारित
- **विकसक अनुभव**: दस्तऐवजीकरणात एजंटच्या भूमिका आणि जबाबदाऱ्यांचे अधिक स्पष्ट वर्णन
- **उत्पादन-सज्जता**: एंटरप्राइझ नामकरण पद्धतींशी अधिक चांगले संरेखन
- **शिक्षण साहित्य**: शैक्षणिक हेतूंसाठी अधिक सहज समजणारी एजंट नावे
- **टेम्पलेट वापरण्याची सुलभता**: एजंटची कार्ये आणि उपयोजन पद्धती समजणे सोपे केले

#### तांत्रिक तपशील
- CustomerAgent संदर्भांसह Mermaid आर्किटेक्चर आकृत्या अद्ययावत केल्या
- Python उदाहरणांमध्ये CoraAgent वर्गांची नावे बदलून CustomerAgent केली
- "customer" एजंट प्रकार वापरण्यासाठी ARM टेम्पलेट JSON कॉन्फिगरेशनमध्ये बदल केले
- पर्यावरण चल CORA ऐवजी_AGENT_* चे बदलून CUSTOMER_AGENT_* पद्धती वापरल्या
- सर्व उपयोजन आदेश आणि कंटेनर कॉन्फिगरेशन ताजे केले

### [v3.0.0] - 2025-09-12

#### मुख्य बदल - AI विकसक-केंद्रित दृष्टिकोन आणि Microsoft Foundry एकत्रीकरण
**या आवृत्तीत Microsoft Foundry एकत्रीकरणासह रिपॉझिटरीचे सर्वसमावेशक AI-केंद्रित शिक्षण संसाधनात रूपांतर केले आहे.**

#### जोडले
- **🤖 AI-प्रथम शिक्षण मार्ग**: AI विकसक आणि अभियंत्यांना प्राधान्य देण्यासाठी संपूर्ण पुनर्रचना
- **Microsoft Foundry एकत्रीकरण मार्गदर्शिका**: AZD ला Microsoft Foundry सेवांशी जोडण्यासाठी सर्वसमावेशक दस्तऐवजीकरण
- **AI मॉडेल उपयोजन पद्धती**: मॉडेल निवड, कॉन्फिगरेशन आणि उत्पादन उपयोजन धोरणे यांसाठी तपशीलवार मार्गदर्शिका
- **AI कार्यशाळा प्रयोगशाळा**: AI अनुप्रयोगांचे AZD-उपयोजनयोग्य उपायांमध्ये रूपांतर करण्यासाठी २–३ तासांची प्रत्यक्ष कार्यशाळा
- **उत्पादनासाठी AI सर्वोत्तम पद्धती**: AI वर्कलोड्सचा विस्तार, निरीक्षण आणि सुरक्षिततेसाठी एंटरप्राइझ-सज्ज पद्धती
- **AI-विशिष्ट समस्यानिवारण मार्गदर्शिका**: Microsoft Foundry Models, Cognitive Services आणि AI उपयोजन समस्यांसाठी सर्वसमावेशक समस्यानिवारण
- **AI टेम्पलेट संग्रह**: गुंतागुंतीच्या पातळीच्या गुणांकनासह Microsoft Foundry टेम्पलेट्सचा निवडक संग्रह
- **कार्यशाळा साहित्य**: प्रत्यक्ष प्रयोगशाळा आणि संदर्भ साहित्यासह संपूर्ण कार्यशाळा रचना

#### सुधारित
- **README रचना**: Microsoft Foundry Discord वरील समुदायाच्या ४५% रुचीच्या आकडेवारीवर आधारित AI-विकसक-केंद्रित
- **शिक्षण मार्ग**: विद्यार्थी आणि DevOps अभियंत्यांसाठीच्या पारंपरिक मार्गांसोबत AI विकसकांसाठी स्वतंत्र प्रवास
- **टेम्पलेट शिफारसी**: azure-search-openai-demo, contoso-chat आणि openai-chat-app-quickstart यांसह निवडक AI टेम्पलेट्स
- **समुदाय एकत्रीकरण**: AI-विशिष्ट चॅनेल आणि चर्चांसह Discord समुदाय सहाय्य अधिक सक्षम केले

#### सुरक्षा आणि उत्पादनावर लक्ष
- **व्यवस्थापित ओळख पद्धती**: AI-विशिष्ट प्रमाणीकरण आणि सुरक्षा कॉन्फिगरेशन
- **खर्चाचे अनुकूलन**: AI वर्कलोड्ससाठी टोकन वापराचा मागोवा आणि बजेट नियंत्रण
- **बहु-प्रदेशीय उपयोजन**: जागतिक स्तरावर AI अनुप्रयोग उपयोजित करण्याची धोरणे
- **कार्यक्षमता निरीक्षण**: AI-विशिष्ट मेट्रिक्स आणि Application Insights एकत्रीकरण

#### दस्तऐवजीकरण गुणवत्ता
- **रेषीय अभ्यासक्रम रचना**: नवशिक्यांपासून प्रगत AI उपयोजन पद्धतींपर्यंत तार्किक प्रगती
- **पडताळलेले URL**: सर्व बाह्य रिपॉझिटरी दुवे पडताळले असून ते प्रवेशयोग्य आहेत
- **संपूर्ण संदर्भ**: सर्व अंतर्गत दस्तऐवजीकरण दुवे पडताळले असून कार्यरत आहेत
- **उत्पादनासाठी सज्ज**: वास्तविक उदाहरणांसह एंटरप्राइझ उपयोजन पद्धती

### [v2.0.0] - 2025-09-09

#### मुख्य बदल - रिपॉझिटरीची पुनर्रचना आणि व्यावसायिक सुधारणा
**ही आवृत्ती रिपॉझिटरीची रचना आणि सामग्री सादरीकरणामध्ये महत्त्वपूर्ण फेरबदल दर्शवते.**

#### जोडले
- **संरचित शिक्षण आराखडा**: आता सर्व दस्तऐवज पृष्ठांमध्ये परिचय, शिक्षण उद्दिष्टे आणि शिक्षण निष्पत्ती विभाग आहेत
- **नेव्हिगेशन प्रणाली**: जोडले: मागील/मार्गदर्शित शिक्षण प्रगतीसाठी सर्व दस्तऐवजांमध्ये पुढील धड्याचे दुवे
- **अभ्यास मार्गदर्शिका**: शिक्षण उद्दिष्टे, सराव आणि मूल्यमापन साहित्यांसह सर्वसमावेशक study-guide.md
- **व्यावसायिक सादरीकरण**: सुलभता आणि व्यावसायिक स्वरूप सुधारण्यासाठी सर्व इमोजी चिन्हे काढली
- **सुधारित सामग्री रचना**: शिक्षण साहित्याची व्यवस्था आणि प्रवाह सुधारला

#### बदलले
- **दस्तऐवजीकरण स्वरूप**: शिक्षण-केंद्रित सुसंगत रचनेसह सर्व दस्तऐवज प्रमाणित केले
- **नेव्हिगेशन प्रवाह**: सर्व शिक्षण साहित्यात तार्किक प्रगती लागू केली
- **सामग्री सादरीकरण**: स्पष्ट, व्यावसायिक मांडणीसाठी सजावटीचे घटक काढले
- **दुवा रचना**: नवीन नेव्हिगेशन प्रणालीला समर्थन देण्यासाठी सर्व अंतर्गत दुवे अद्ययावत केले

#### सुधारित
- **सुलभता**: स्क्रीन रीडरशी अधिक चांगली सुसंगतता मिळवण्यासाठी इमोजींवरील अवलंबित्व काढले
- **व्यावसायिक स्वरूप**: एंटरप्राइझ शिक्षणासाठी योग्य स्वच्छ, शैक्षणिक शैलीतील सादरीकरण
- **शिक्षण अनुभव**: प्रत्येक धड्यासाठी स्पष्ट उद्दिष्टे आणि निष्पत्तींवर आधारित संरचित दृष्टिकोन
- **सामग्री व्यवस्था**: संबंधित विषयांमधील अधिक चांगला तार्किक प्रवाह आणि संबंध

### [v1.0.0] - 2025-09-09

#### प्रारंभिक आवृत्ती - सर्वसमावेशक AZD शिक्षण रिपॉझिटरी

#### जोडले
- **मुख्य दस्तऐवजीकरण रचना**
  - प्रारंभ करण्यासाठी संपूर्ण मार्गदर्शिका मालिका
  - उपयोजन आणि तरतूद प्रक्रियेचे सर्वसमावेशक दस्तऐवजीकरण
  - तपशीलवार समस्यानिवारण संसाधने आणि डीबगिंग मार्गदर्शिका
  - उपयोजनपूर्व पडताळणी साधने आणि कार्यपद्धती

- **प्रारंभ मॉड्यूल**
  - AZD मूलतत्त्वे: मुख्य संकल्पना आणि संज्ञावली
  - स्थापना मार्गदर्शिका: प्लॅटफॉर्मनुसार सेटअप सूचना
  - कॉन्फिगरेशन मार्गदर्शिका: पर्यावरण सेटअप आणि प्रमाणीकरण
  - पहिला प्रकल्प शिकवणी: टप्प्याटप्प्याने प्रत्यक्ष शिक्षण

- **उपयोजन आणि तरतूद मॉड्यूल**
  - उपयोजन मार्गदर्शिका: संपूर्ण कार्यप्रवाहाचे दस्तऐवजीकरण
  - तरतूद मार्गदर्शिका: Bicep सह कोड म्हणून पायाभूत सुविधा
  - उत्पादन उपयोजनांसाठी सर्वोत्तम पद्धती
  - बहु-सेवा आर्किटेक्चर पद्धती

- **उपयोजनपूर्व पडताळणी मॉड्यूल**
  - क्षमता नियोजन: Azure संसाधन उपलब्धतेची पडताळणी
  - SKU निवड: सेवा स्तरांसाठी सर्वसमावेशक मार्गदर्शन
  - पूर्वतपासण्या: स्वयंचलित पडताळणी स्क्रिप्ट्स (PowerShell आणि Bash)
  - खर्च अंदाज आणि बजेट नियोजन साधने

- **समस्यानिवारण मॉड्यूल**
  - सामान्य समस्या: वारंवार उद्भवणाऱ्या समस्या आणि उपाय
  - डीबगिंग मार्गदर्शिका: पद्धतशीर समस्यानिवारण पद्धती
  - प्रगत निदान तंत्रे आणि साधने
  - कार्यक्षमता निरीक्षण आणि अनुकूलन

- **संसाधने आणि संदर्भ**
  - आदेश चीट शीट: आवश्यक आदेशांचा झटपट संदर्भ
  - शब्दकोश: संज्ञा आणि संक्षिप्त रूपांच्या सर्वसमावेशक व्याख्या
  - वारंवार विचारले जाणारे प्रश्न: सामान्य प्रश्नांची तपशीलवार उत्तरे
  - बाह्य संसाधनांचे दुवे आणि समुदाय संपर्क

- **उदाहरणे आणि टेम्पलेट्स**
  - साध्या वेब अनुप्रयोगाचे उदाहरण
  - स्थिर वेबसाइट उपयोजन टेम्पलेट
  - कंटेनर अनुप्रयोग कॉन्फिगरेशन
  - डेटाबेस एकत्रीकरण पद्धती
  - मायक्रोसर्व्हिसेस आर्किटेक्चरची उदाहरणे
  - सर्व्हरलेस फंक्शन अंमलबजावण्या

#### वैशिष्ट्ये
- **बहु-प्लॅटफॉर्म समर्थन**: Windows, macOS आणि Linux साठी स्थापना आणि कॉन्फिगरेशन मार्गदर्शिका
- **कौशल्याच्या विविध पातळ्या**: विद्यार्थ्यांपासून व्यावसायिक विकसकांपर्यंत सर्वांसाठी तयार केलेली सामग्री
- **व्यावहारिक दृष्टिकोन**: प्रत्यक्ष उदाहरणे आणि वास्तविक परिस्थिती
- **सर्वसमावेशक व्याप्ती**: मूलभूत संकल्पनांपासून प्रगत एंटरप्राइझ पद्धतींपर्यंत
- **सुरक्षा-प्रथम दृष्टिकोन**: संपूर्ण सामग्रीत समाविष्ट केलेल्या सर्वोत्तम सुरक्षा पद्धती
- **खर्चाचे अनुकूलन**: किफायतशीर उपयोजन आणि संसाधन व्यवस्थापनासाठी मार्गदर्शन

#### दस्तऐवजीकरण गुणवत्ता
- **तपशीलवार कोड उदाहरणे**: व्यावहारिक, तपासलेले कोड नमुने
- **टप्प्याटप्प्याने सूचना**: स्पष्ट, कृतीयोग्य मार्गदर्शन
- **सर्वसमावेशक त्रुटी हाताळणी**: सामान्य समस्यांसाठी समस्यानिवारण
- **सर्वोत्तम पद्धतींचे एकत्रीकरण**: उद्योग मानके आणि शिफारसी
- **आवृत्ती सुसंगतता**: नवीनतम Azure सेवा आणि azd वैशिष्ट्यांसह अद्ययावत

## भविष्यातील नियोजित सुधारणा

### आवृत्ती 3.1.0 (नियोजित)
#### AI प्लॅटफॉर्म विस्तार
- **बहु-मॉडेल समर्थन**: Hugging Face, Azure Machine Learning आणि सानुकूल मॉडेल्ससाठी एकत्रीकरण पद्धती
- **AI एजंट फ्रेमवर्क्स**: LangChain, Semantic Kernel आणि AutoGen उपयोजनांसाठी टेम्पलेट्स
- **प्रगत RAG पद्धती**: Azure AI Search व्यतिरिक्त व्हेक्टर डेटाबेस पर्याय (Pinecone, Weaviate इत्यादी)
- **AI निरीक्षणक्षमता**: मॉडेल कार्यक्षमता, टोकन वापर आणि प्रतिसाद गुणवत्तेसाठी सुधारित निरीक्षण

#### विकसक अनुभव
- **VS Code विस्तार**: एकत्रित AZD + Microsoft Foundry विकास अनुभव
- **GitHub Copilot एकत्रीकरण**: AI-सहाय्यित AZD टेम्पलेट निर्मिती
- **परस्परसंवादी शिकवण्या**: AI परिस्थितींसाठी स्वयंचलित पडताळणीसह प्रत्यक्ष कोडिंग सराव
- **व्हिडिओ सामग्री**: AI उपयोजनांवर लक्ष केंद्रित करणाऱ्या दृश्य स्वरूपात शिकणाऱ्यांसाठी पूरक व्हिडिओ शिकवण्या

### आवृत्ती 4.0.0 (नियोजित)
#### एंटरप्राइझ AI पद्धती
- **शासन आराखडा**: AI मॉडेल शासन, अनुपालन आणि ऑडिट नोंदी
- **बहु-भाडेकरू AI**: वेगळ्या AI सेवांसह अनेक ग्राहकांना सेवा देण्याच्या पद्धती
- **एज AI उपयोजन**: Azure IoT Edge आणि कंटेनर इन्स्टन्सेससह एकत्रीकरण
- **हायब्रिड क्लाउड AI**: AI वर्कलोड्ससाठी बहु-क्लाउड आणि हायब्रिड उपयोजन पद्धती

#### प्रगत वैशिष्ट्ये
- **AI पाइपलाइन स्वयंचलन**: Azure Machine Learning पाइपलाइनसह MLOps एकत्रीकरण
- **प्रगत सुरक्षा**: झिरो-ट्रस्ट पद्धती, खाजगी एंडपॉइंट्स आणि प्रगत धोका संरक्षण
- **कार्यक्षमता अनुकूलन**: उच्च थ्रूपुट असलेल्या AI अनुप्रयोगांसाठी प्रगत ट्यूनिंग आणि स्केलिंग धोरणे
- **जागतिक वितरण**: AI अनुप्रयोगांसाठी सामग्री वितरण आणि एज कॅशिंग पद्धती

### आवृत्ती 3.0.0 (नियोजित) - वर्तमान आवृत्तीने याची जागा घेतली
#### प्रस्तावित भर - आता v3.0.0 मध्ये अंमलात आणले
- ✅ **AI-केंद्रित सामग्री**: सर्वसमावेशक Microsoft Foundry एकत्रीकरण (पूर्ण)
- ✅ **परस्परसंवादी शिकवण्या**: प्रत्यक्ष AI कार्यशाळा प्रयोगशाळा (पूर्ण)
- ✅ **प्रगत सुरक्षा मॉड्यूल**: AI-विशिष्ट सुरक्षा पद्धती (पूर्ण)
- ✅ **कार्यक्षमता ऑप्टिमायझेशन**: AI वर्कलोड ट्यूनिंग धोरणे (पूर्ण)

### आवृत्ती 2.1.0 (नियोजित) - v3.0.0 मध्ये अंशतः कार्यान्वित
#### किरकोळ सुधारणा - काही सध्याच्या प्रकाशनात पूर्ण
- ✅ **अतिरिक्त उदाहरणे**: AI-केंद्रित उपयोजन परिस्थिती (पूर्ण)
- ✅ **विस्तारित वारंवार विचारले जाणारे प्रश्न**: AI-विशिष्ट प्रश्न आणि समस्यानिवारण (पूर्ण)
- **साधन एकत्रीकरण**: IDE आणि संपादक एकत्रीकरणासाठी सुधारित मार्गदर्शिका
- ✅ **देखरेखीचा विस्तार**: AI-विशिष्ट देखरेख आणि सूचना पद्धती (पूर्ण)

#### भविष्यातील प्रकाशनासाठी अद्याप नियोजित
- **मोबाइल-अनुकूल दस्तऐवजीकरण**: मोबाइलवर शिकण्यासाठी प्रतिसादक्षम रचना
- **ऑफलाइन प्रवेश**: डाउनलोड करता येण्याजोगी दस्तऐवजीकरण पॅकेजेस
- **सुधारित IDE एकत्रीकरण**: AZD + AI वर्कफ्लोसाठी VS Code विस्तार
- **समुदाय डॅशबोर्ड**: समुदायाचे रिअल-टाइम मेट्रिक्स आणि योगदानाचा मागोवा

## बदलनोंदीत योगदान देणे

### बदलांची नोंद करणे
या रिपॉझिटरीमध्ये योगदान देताना, बदलनोंदीतील नोंदींमध्ये पुढील गोष्टींचा समावेश असल्याची खात्री करा:

1. **आवृत्ती क्रमांक**: सेमॅंटिक व्हर्जनिंगनुसार (major.minor.patch)
2. **दिनांक**: YYYY-MM-DD स्वरूपातील प्रकाशन किंवा अद्ययावत करण्याची तारीख
3. **वर्ग**: जोडले, बदलले, अवमूल्यित, काढून टाकले, दुरुस्त केले, सुरक्षा
4. **स्पष्ट वर्णन**: काय बदलले याचे संक्षिप्त वर्णन
5. **परिणामाचे मूल्यांकन**: बदलांचा विद्यमान वापरकर्त्यांवर कसा परिणाम होतो

### बदलांचे वर्ग

#### जोडले
- नवीन वैशिष्ट्ये, दस्तऐवजीकरण विभाग किंवा क्षमता
- नवीन उदाहरणे, टेम्पलेट्स किंवा शिकण्याची संसाधने
- अतिरिक्त साधने, स्क्रिप्ट किंवा उपयुक्तता

#### बदलले
- विद्यमान कार्यक्षमता किंवा दस्तऐवजीकरणातील बदल
- स्पष्टता किंवा अचूकता सुधारण्यासाठी अद्यतने
- मजकूर किंवा मांडणीची पुनर्रचना

#### अवमूल्यित
- टप्प्याटप्प्याने बंद केली जात असलेली वैशिष्ट्ये किंवा पद्धती
- काढून टाकण्यासाठी नियोजित दस्तऐवजीकरण विभाग
- अधिक चांगले पर्याय उपलब्ध असलेल्या पद्धती

#### काढून टाकले
- आता उपयुक्त नसलेली वैशिष्ट्ये, दस्तऐवजीकरण किंवा उदाहरणे
- कालबाह्य माहिती किंवा अवमूल्यित पद्धती
- अनावश्यक किंवा एकत्रित केलेला मजकूर

#### दुरुस्त केले
- दस्तऐवजीकरणातील किंवा कोडमधील चुका दुरुस्त करणे
- नोंदवलेल्या समस्या किंवा अडचणींचे निराकरण
- अचूकता किंवा कार्यक्षमतेत सुधारणा

#### सुरक्षा
- सुरक्षेशी संबंधित सुधारणा किंवा दुरुस्त्या
- सुरक्षेच्या सर्वोत्तम पद्धतींविषयी अद्यतने
- सुरक्षा असुरक्षिततांचे निराकरण

### सेमॅंटिक व्हर्जनिंग मार्गदर्शक तत्त्वे

#### मेजर आवृत्ती (X.0.0)
- वापरकर्त्याने कृती करणे आवश्यक असलेले विसंगत बदल
- मजकूर किंवा मांडणीची महत्त्वपूर्ण पुनर्रचना
- मूलभूत दृष्टिकोन किंवा कार्यपद्धती बदलणारे बदल

#### मायनर आवृत्ती (X.Y.0)
- नवीन वैशिष्ट्ये किंवा मजकुराची भर
- मागील आवृत्त्यांशी सुसंगतता राखणाऱ्या सुधारणा
- अतिरिक्त उदाहरणे, साधने किंवा संसाधने

#### पॅच आवृत्ती (X.Y.Z)
- बग दुरुस्त्या आणि सुधारणा
- विद्यमान मजकुरातील किरकोळ सुधारणा
- स्पष्टीकरणे आणि लहान सुधारणा

## समुदायाचा अभिप्राय आणि सूचना

या शिकण्याच्या संसाधनात सुधारणा करण्यासाठी आम्ही समुदायाच्या अभिप्रायाला सक्रियपणे प्रोत्साहन देतो:

### अभिप्राय कसा द्यावा
- **GitHub Issues**: समस्या नोंदवा किंवा सुधारणांच्या सूचना द्या (AI-विशिष्ट समस्यांचे स्वागत आहे)
- **Discord चर्चा**: कल्पना मांडा आणि Microsoft Foundry समुदायाशी संवाद साधा
- **पुल रिक्वेस्ट्स**: मजकुरात थेट सुधारणा करण्यासाठी योगदान द्या, विशेषतः AI टेम्पलेट्स आणि मार्गदर्शिकांमध्ये
- **Microsoft Foundry Discord**: यामध्ये सहभागी व्हा #AZD + AI चर्चांसाठी Azure चॅनेल
- **समुदाय मंच**: Azure विकसकांच्या व्यापक चर्चांमध्ये सहभागी व्हा

### अभिप्रायाचे वर्ग
- **AI मजकुराची अचूकता**: AI सेवा एकत्रीकरण आणि उपयोजनविषयक माहितीतील दुरुस्त्या
- **शिकण्याचा अनुभव**: AI विकसकांसाठी शिकण्याचा प्रवाह सुधारण्याच्या सूचना
- **गहाळ AI मजकूर**: अतिरिक्त AI टेम्पलेट्स, पद्धती किंवा उदाहरणांसाठी विनंत्या
- **प्रवेशयोग्यता**: विविध शिकण्याच्या गरजांसाठी सुधारणा
- **AI साधन एकत्रीकरण**: AI विकास वर्कफ्लोचे अधिक चांगले एकत्रीकरण करण्यासाठी सूचना
- **उत्पादनासाठी AI पद्धती**: एंटरप्राइझ AI उपयोजन पद्धतींसाठी विनंत्या

### प्रतिसाद देण्याची बांधिलकी
- **समस्यांना प्रतिसाद**: नोंदवलेल्या समस्यांसाठी 48 तासांच्या आत
- **वैशिष्ट्यांसाठीच्या विनंत्या**: एका आठवड्याच्या आत मूल्यांकन
- **समुदायाचे योगदान**: एका आठवड्याच्या आत पुनरावलोकन
- **सुरक्षा समस्या**: त्वरित प्रतिसादासह सर्वोच्च प्राधान्य

## देखभाल वेळापत्रक

### नियमित अद्यतने
- **मासिक पुनरावलोकने**: मजकुराची अचूकता आणि लिंकची पडताळणी
- **त्रैमासिक अद्यतने**: मजकुराची मोठ्या प्रमाणावरील भर आणि सुधारणा
- **सहामाही पुनरावलोकने**: सर्वसमावेशक पुनर्रचना आणि सुधारणा
- **वार्षिक प्रकाशने**: महत्त्वपूर्ण सुधारणांसह मेजर आवृत्ती अद्यतने

### देखरेख आणि गुणवत्ता हमी
- **स्वयंचलित चाचणी**: कोड उदाहरणे आणि लिंक्सची नियमित पडताळणी
- **समुदायाचा अभिप्राय समाविष्ट करणे**: वापरकर्त्यांच्या सूचनांचा नियमितपणे समावेश
- **तंत्रज्ञान अद्यतने**: नवीनतम Azure सेवा आणि azd प्रकाशनांशी सुसंगती
- **प्रवेशयोग्यता परीक्षणे**: समावेशक रचनेच्या तत्त्वांचे नियमित पुनरावलोकन

## आवृत्ती समर्थन धोरण

### सध्याच्या आवृत्तीसाठी समर्थन
- **नवीनतम मेजर आवृत्ती**: नियमित अद्यतनांसह संपूर्ण समर्थन
- **मागील मेजर आवृत्ती**: 12 महिन्यांसाठी सुरक्षा अद्यतने आणि महत्त्वाच्या दुरुस्त्या
- **लेगसी आवृत्त्या**: फक्त समुदायाचे समर्थन; अधिकृत अद्यतने नाहीत

### स्थलांतर मार्गदर्शन
मेजर आवृत्त्या प्रकाशित झाल्यावर, आम्ही पुढील गोष्टी देतो:
- **स्थलांतर मार्गदर्शिका**: टप्प्याटप्प्याने संक्रमण करण्याच्या सूचना
- **सुसंगततेविषयी नोंदी**: विसंगत बदलांविषयी तपशील
- **साधन समर्थन**: स्थलांतरास मदत करणाऱ्या स्क्रिप्ट किंवा उपयुक्तता
- **समुदाय समर्थन**: स्थलांतरविषयक प्रश्नांसाठी समर्पित मंच

---

**नेव्हिगेशन**
- **मागील धडा**: [अभ्यास मार्गदर्शिका](resources/study-guide.md)
- **पुढील धडा**: येथे परत जा [मुख्य README](README.md)

**अद्ययावत राहा**: शिकण्याच्या साहित्यातील नवीन प्रकाशने आणि महत्त्वाच्या अद्यतनांबद्दल सूचना मिळवण्यासाठी ही रिपॉझिटरी वॉच करा.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->