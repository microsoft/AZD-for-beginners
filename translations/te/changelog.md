# చేంజ్‌లాగ్ - AZD For Beginners

## పరిచయం

ఈ చేంజ్‌లాగ్‌లో AZD For Beginners రిపోజిటరీలోని అన్ని ముఖ్యమైన మార్పులు, నవీకరణలు, మెరుగుదలలు నమోదు చేయబడ్డాయి. మేము సెమాంటిక్ వెర్షనింగ్ సూత్రాలను అనుసరిస్తూ, సంస్కరణల మధ్య ఏమి మారిందో వినియోగదారులు అర్థం చేసుకోవడానికి ఈ లాగ్‌ను నిర్వహిస్తున్నాము.

## అభ్యసన లక్ష్యాలు

ఈ చేంజ్‌లాగ్‌ను పరిశీలించడం ద్వారా, మీరు:
- కొత్త ఫీచర్‌లు, కంటెంట్ జోడింపుల గురించి తెలుసుకుంటారు
- ఇప్పటికే ఉన్న డాక్యుమెంటేషన్‌లో చేసిన మెరుగుదలలను అర్థం చేసుకుంటారు
- ఖచ్చితత్వాన్ని నిర్ధారించడానికి బగ్ పరిష్కారాలు, దిద్దుబాట్లను గమనిస్తారు
- కాలక్రమేణా అభ్యసన సామగ్రి ఎలా అభివృద్ధి చెందిందో అనుసరిస్తారు

## అభ్యసన ఫలితాలు

చేంజ్‌లాగ్ నమోదులను పరిశీలించిన తర్వాత, మీరు చేయగలిగేవి:
- అభ్యసనానికి అందుబాటులో ఉన్న కొత్త కంటెంట్, వనరులను గుర్తించడం
- ఏ విభాగాలు నవీకరించబడ్డాయో లేదా మెరుగుపరచబడ్డాయో అర్థం చేసుకోవడం
- అత్యంత తాజా సామగ్రి ఆధారంగా మీ అభ్యసన మార్గాన్ని ప్రణాళిక చేసుకోవడం
- భవిష్యత్ మెరుగుదలల కోసం అభిప్రాయాలు, సూచనలు అందించడం

## సంస్కరణల చరిత్ర

### [v3.25.0] - 2026-11-09

#### Microsoft Foundry పొడిగింపు 1.0 ఇప్పుడు సాధారణ లభ్యతలో ఉంది

ది `microsoft.foundry` 1.0 బండిల్ **అందుబాటులోకి వచ్చి సాధారణ లభ్యతలో ఉంది**, ప్రకటించినట్లుగా [నవంబర్ 5, 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). ఈ కోర్సు ఇప్పుడు విడుదలైన GA వర్క్‌ఫ్లోను బోధిస్తుంది, రాబోయే విడుదలను కాదు. AZDతో ప్రారంభించండి **1.37.0 లేదా తదుపరి సంస్కరణ** మరియు `azd ext install microsoft.foundry`.

#### ఈ కోర్సు నవీకరణలో అందుబాటులో ఉన్నవి
- ఇంగ్లీష్ మార్గదర్శకంలో GA బండిల్‌ను డిఫాల్ట్ ఇన్‌స్టాలేషన్ మార్గంగా ఉపయోగించి, స్వతంత్రంగా సంస్కరణలు పొందే దాని ఏడు ప్రధాన పొడిగింపులను వివరిస్తుంది.
- ఒక [హోస్ట్ చేసిన ఏజెంట్ వాక్‌త్రూ](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) ఇందులో upstream Python Agent Framework Responses API నమూనా, ప్రస్తుత uv, Python 3.13+, కొత్త/ఇప్పటికే ఉన్న ప్రాజెక్ట్ ఎంపిక, మోడల్ పునర్వినియోగం, సమీక్ష ఉంటాయి `azure.yaml`.
- లోకల్-టు-క్లౌడ్ వర్క్‌ఫ్లోలో Agent Inspector పరీక్ష, Azure ఆధారిత మోడల్-కాల్ ఖర్చులు, రిమోట్ కోడ్ బిల్డ్‌లు, డిప్లాయ్ చేసిన ఇన్‌వొకేషన్, క్లౌడ్ ట్రేసింగ్, డిప్లాయ్‌మెంట్ ప్రివ్యూ, లాగ్‌లు, డయాగ్నోస్టిక్స్ ఉంటాయి.
- ప్రత్యేక మూల్యాంకన మార్గదర్శకంలో డేటాసెట్‌లను రూపొందించడం, సమీక్షించడం/రూబ్రిక్‌లు, పేరుతో కూడిన మూల్యాంకనాన్ని కాన్ఫిగర్ చేయడం, ఆస్తులను నమోదు చేయడం, ఫలితాలను పరిశీలించడం ఉంటాయి. పాత మూల్యాంకన/ఆప్టిమైజేషన్ సూచనలు మైగ్రేషన్ చరిత్రలో భాగమే; ప్రస్తుత విడుదలకు అవి ఆధార ప్రమాణం కావు.
- Foundry CI/CD మార్గదర్శకంలో రన్నర్ పొడిగింపు ఇన్‌స్టాలేషన్, ధృవీకరించిన డిప్లాయ్‌మెంట్, మూల్యాంకన ఆస్తుల/యాక్సెస్, స్పష్టమైన నాణ్యత గేట్ ఉంటాయి.
- కొత్తగా సృష్టించిన, తిరిగి ఉపయోగించిన Foundry ప్రాజెక్ట్‌లను క్లీనప్ మార్గదర్శకాలు వేర్వేరుగా వివరిస్తాయి. వర్క్‌షాప్‌లోని లింక్ ప్రత్యేక GA అభ్యాసానికి తీసుకెళ్తుంది; దాని నమూనా-నిర్దిష్ట పరీక్షలను భర్తీ చేయదు.
- కోర్సు నావిగేషన్, అభ్యసన లక్ష్యాలు, సెటప్‌కు ముందస్తు అవసరాలు, చీట్ షీట్, FAQ, స్టడీ గైడ్‌లు GA వర్క్‌ఫ్లోకు అనుగుణంగా ఉన్నాయి. రూపొందించిన అనువాదాలను మాన్యువల్‌గా సవరించలేదు.

#### సమీక్ష పరిధి
- GA ప్రకటన, లింక్ చేసిన Microsoft Learn మార్గదర్శకం, upstream నమూనా కాన్ఫిగరేషన్ ఆధారంగా రూపొందించబడింది. లైవ్ Azure ప్రొవిజనింగ్, డిప్లాయ్‌మెంట్, మోడల్ ఇన్‌వొకేషన్ లేదా మూల్యాంకనం చేయలేదు.
- బండిల్ GA అంటే ప్రతి ఐచ్ఛిక ఫీచర్, స్వతంత్ర పొడిగింపు లేదా SDK కూడా GA అని కాదు; అలాగే ఉదాహరణలు ప్రొడక్షన్‌కు అనువైనవని ధృవీకరించదు.

### [v3.24.0]- 2026-11-04

#### పరిష్కరించినవి
- ఇంగ్లీష్ కోర్సు నావిగేషన్, మారిన పేజీల మార్గాలు, లేని యాంకర్‌లు, పాత బాహ్య సూచనలను సరిచేశారు. ఇందులో Chapter 2లోని production AI guide లింక్ కూడా ఉంది.
- ప్రచురితమైన AZD 1.37.2, agents 1.0.0-beta.23, evaluations 1.0.0-beta.2తో ప్రస్తుత మార్గదర్శకాన్ని సమీక్షించారు. వేరు `azd ai eval` వర్క్‌ఫ్లో, ఆప్టిమైజేషన్ కాన్ఫిగరేషన్ మైగ్రేషన్‌ను డాక్యుమెంట్ చేశారు.
- మద్దతు లేని CLI ఫ్లాగ్‌లు, ప్రామాణీకరణ పరిమితులు, సాదా పాఠ్యంలో పర్యావరణ/రహస్యాల మార్గదర్శకం, మౌలిక సదుపాయాల నవీకరణలు, మోడల్ కాన్ఫిగరేషన్, డేటాను తొలగించే రికవరీ ఉదాహరణలను సరిచేశారు.
- నిజమైన hooks, కాన్ఫిగరేషన్ ఇన్‌పుట్‌లు, మూల్యాంకన పరీక్షలు, రెడ్-టీమింగ్ ప్రారంభ బిందువులు, పరిశీలన సామర్థ్యాలతో ప్రస్తుత AI Agents నమూనాకు అనుగుణంగా వర్క్‌షాప్‌ను నవీకరించారు.
- ఉదాహరణ అమలు గురించిన వాదనలను సరిచేసి, సంబంధిత అప్లికేషన్/మౌలిక సదుపాయాల/కాన్ఫిగరేషన్ సమస్యలను పరిష్కరించారు. రిటైల్ ఆర్కిటెక్చర్ సమాచారాన్ని పూర్తిగా పనిచేసే అప్లికేషన్‌గా కాకుండా స్పష్టంగా వేరు చేశారు.
- CodeQL భాషా మ్యాట్రిక్స్‌ను పునరుద్ధరించారు, dev container కోసం మద్దతు ఉన్న Node.js 24ను ఎంచుకున్నారు, విఫలమైన సంస్కరణ కమాండ్‌లను సెటప్ వాలిడేటర్‌లు నివేదించేలా చేశారు.

#### జోడించినవి
- ఇంగ్లీష్‌లో మాత్రమే ఉండే ఆఫ్‌లైన్ లింక్/యాంకర్ చెకర్, రిగ్రెషన్ పరీక్షలు, వర్క్‌షాప్‌ను strict modeలో కూడా బిల్డ్ చేసే డాక్యుమెంటేషన్ వర్క్‌ఫ్లో. రూపొందించిన అనువాదాలు, అనువదించిన చిత్రాలు ఇందులో చేర్చలేదు.

#### ధృవీకరణ పరిధి
- సోర్స్, సింటాక్స్, కాన్ఫిగరేషన్, లోకల్ ప్రవర్తన, నెట్‌వర్క్ లింక్‌ల తనిఖీలు లైవ్ Azure డిప్లాయ్ చేయగల సామర్థ్యం, కోటా, RBAC, ప్రాంతీయ మోడల్ లభ్యత, బిల్లింగ్, భద్రతా అనుసరణ లేదా ప్రొడక్షన్ సంసిద్ధతను నిర్ధారించవు.
- క్రింద ఉన్న పాత నమోదులు చారిత్రక రికార్డులు మాత్రమే; ప్రస్తుత కమాండ్ లేదా విడుదల సూచనలు కావు.

### [v3.23.0] - 2026-07-13

#### AZD 1.27.1 రిఫ్రెష్: సంస్కరణ తాజాదనం నవీకరణ
**ఈ సంస్కరణలో కోర్సును మళ్లీ ధృవీకరించింది `azd` `1.27.1` (జూలై 2026, తాజా స్థిర విడుదల) మరియు ప్రస్తుత ప్రివ్యూ AI ఏజెంట్ పొడిగింపుతో `azure.ai.agents` `1.0.0-beta.5`, 1.26.0, 1.27.0, 1.27.1 విడుదలల తర్వాత ప్రతి “ధృవీకరించినది” బ్యానర్‌ను తాజాగా మార్చింది.**

#### మార్చినవి
- **✅ ధృవీకరణ ఆధార ప్రమాణం నవీకరించబడింది** నుండి `azd 1.25.6` (జూన్ 2026) కు `azd 1.27.1` (జూలై 2026) రూట్ README, అన్ని అధ్యాయాల READMEలు, Chapter 1 dev-container పాఠం (స్థిర సంస్కరణ ఉదాహరణలతో సహా), Chapter 4 custom-templates పాఠం, Chapter 5 multi-agent పాఠం, వర్క్‌షాప్ డాక్యుమెంట్‌లలో
- **🤖 Chapter 2 ఆధార ప్రమాణం రిఫ్రెష్ చేయబడింది** నుండి `azd 1.23.12` (మార్చి 2026) కు `azd 1.27.1` అంతటా `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`, మరియు `microsoft-foundry-integration.md`ధృవీకరణ గమనికల తేదీలు 2026-07-13గా నవీకరించబడ్డాయి
- **🧩 AI agent పొడిగింపు సంస్కరణ పెంచబడింది** నుండి `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` ప్రస్తుత `1.0.0-beta.5` విడుదలకు, Chapter 2 README మరియు `agents.md`
- **🧪 వర్క్‌షాప్ ధృవీకరణ ఉదాహరణ** (`azd version` అవుట్‌పుట్) నవీకరించబడింది `1.27.1`

#### సంబంధిత azd విడుదలల గమనికలు (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** Flex Consumptionలో Azure Functions కోసం Go మద్దతు, `azd config sub-filter` ప్రతి టెనెంట్‌కు సబ్‌స్క్రిప్షన్ ఫిల్టర్‌లు, స్వయం-సంపూర్ణ పొడిగింపు బండిల్‌లు (`azd x pack --bundle`), మరియు `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** Azure AI Foundry ప్రాజెక్ట్‌లను/నేరుగా agentsగా మోడల్ చేయడం `azure.yaml` (Bicep లేకుండా/Terraform లేకుండా init), App Service కోసం కంటైనర్ డిప్లాయ్‌మెంట్ మద్దతు (`host: appservice` + `language: docker`), నేరుగా `-s/--source` కోసం `azd extension` కమాండ్‌లు, మరియు `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` ఫ్లాగ్ `azd extension install`కేటలాగ్‌లో పాతబడిన మోడల్‌లను మినహాయించడం/డిఫాల్ట్‌గా కోటా ప్రాంప్ట్‌ల నుంచి, అలాగే అనేక బగ్ పరిష్కారాలు

#### నవీకరించిన ఫైల్‌లు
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

#### ప్రారంభ స్థాయి లోటు పూరణ #2: టెంప్లేట్ రచన, Dev Containers, Pulumi, Azure DevOps, Service Principals తదితరాలు
**ఈ సంస్కరణ azd-coverage విశ్లేషణలో బయటపడిన మిగిలిన మధ్యస్థాయి లోటులను పూరిస్తుంది: మీ స్వంత టెంప్లేట్‌ను ఎలా రూపొందించి ప్రచురించాలి, పునరుత్పాదించగల dev-container/Codespaces వాతావరణాలు, Pulumi మౌలిక సదుపాయాల ప్రొవైడర్, Azure DevOps CI/CD వాక్‌త్రూ, service-principal ప్రామాణీకరణ, హోస్ట్ ఎంపిక మార్గదర్శకం (AKS/Spring Apps), `azd restore`/`azd package` వివరణలు, hook లోపాల నిర్వహణ, బృందం/భాగస్వామ్య వాతావరణాల పద్ధతులు.**

#### జోడించినవి
- **🧱 కొత్త Chapter 4 పాఠం** `docs/chapter-04-infrastructure/custom-templates.md` — మీ స్వంత azd టెంప్లేట్‌ను రూపొందించడం: అవసరమైన నిర్మాణం (`azure.yaml`, `infra/`, `src/`), `metadata.template` ఫీల్డ్, మౌలిక సదుపాయాలను పరామీటర్‌లతో మార్చగలిగేలా చేయడానికి `uniqueString()` రిసోర్స్ టోకెన్, `azd-env-name` ట్యాగ్, స్థానికంగా పరీక్షించడం `azd init --template <local-path>`, GitHubకు ప్రచురించడం, Awesome AZD గ్యాలరీకి సమర్పించడం
- **📦 కొత్త Chapter 1 పాఠం** `docs/chapter-01-foundation/dev-containers.md` — Dev Containers, GitHub Codespacesతో పునరుత్పాదించగల azd వాతావరణాలు: కనిష్ఠమైన `.devcontainer/devcontainer.json` అధికారిక `ghcr.io/azure/azure-dev/azd` ఫీచర్, భాషా-నిర్దిష్ట ఫీచర్‌లు, `docker-in-docker` కంటైనర్ హోస్ట్‌ల కోసం `azd auth login --use-device-code` రిమోట్ సైన్-ఇన్ కోసం
- **🧩 azdతో Pulumi** విభాగం `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`, Pulumi ఫోల్డర్ లేఅవుట్, azd వాతావరణాలకు మ్యాప్ చేసిన స్టాక్‌లు, అవసరమైన అవుట్‌పుట్‌లు/ట్యాగింగ్, ఒకే `azd up` / `azd down` వర్క్‌ఫ్లో
- **🎯 హోస్ట్ ఎంపిక మార్గదర్శకం** లో `docs/chapter-04-infrastructure/provisioning.md` — ప్రారంభ స్థాయి వారికి అనువైన పోలిక `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`, మరియు `springapp`, AKS లేదా Azure Spring Apps ఎప్పుడు ఎంచుకోవాలో మార్గదర్శకంతో
- **🛠️ Azure DevOps CI/CD వాక్‌త్రూ** లో `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`, workload identity federationతో కూడిన service connection (OIDC), రూపొందించిన `azure-dev.yml`, variable-group సెటప్
- **🔑 Service Principals (నమూనా 4)** జోడించబడింది `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`, నాన్-ఇంటరాక్టివ్ `azd auth login` క్లయింట్ రహస్యంతో లేదా federated/OIDC ఆధారాలు, వాటిని ఎప్పుడు ఉపయోగించాలి, ఆధారాలను సురక్షితంగా నిల్వ చేయడం
- **🪝 Hook లోపాల నిర్వహణ** ఉపవిభాగం `docs/chapter-04-infrastructure/deployment-guide.md` — నిష్క్రమణ కోడ్‌లు, `set -e`, `continueOnError`, hooks‌ను విడిగా పరీక్షించడం `azd hooks run`, OS-నిర్దిష్ట షెల్‌లు, మరియు `--debug`
- **👥 బృందం / భాగస్వామ్య వాతావరణాలు** విభాగం `docs/chapter-03-configuration/configuration.md` లో ఏముంటుంది `.azure/`, gitignore చేయాల్సినవి, ప్రతి డెవలపర్‌కు వేర్వేరు వాతావరణాలు, `azd env list`/`select`, CIలో వాతావరణ విలువలను అందించడం/CD
- **🧰 `azd restore` మరియు విస్తరించిన `azd package`** వివరణలు `resources/cheat-sheet.md` — డిప్లాయ్ చేయకుండా డిపెండెన్సీలను పునరుద్ధరించి, డిప్లాయ్ చేయగల ఆర్టిఫాక్ట్‌ను బిల్డ్ చేయడం

#### మార్చినవి
- **🧭 Chapter 4 పాఠాల పట్టిక** కొత్త “మీ స్వంత టెంప్లేట్‌ను రూపొందించడం” పాఠాన్ని చేర్చేలా నవీకరించబడింది (పాఠం 3)
- **🧭 Chapter 1 పాఠాల పట్టిక** కొత్త “Dev Containers & Codespaces” పాఠాన్ని చేర్చేలా నవీకరించబడింది (పాఠం 5); నావిగేషన్ ఫుటర్‌లు వీటి మధ్య అనుసంధానించబడ్డాయి `bring-your-own-app.md` మరియు `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### ప్రారంభ స్థాయి లోటు పూరణ: ప్రాయోగిక Multi-Agent పాఠం, “మీ యాప్‌ను తీసుకురండి,” Terraform, CI/CD వాక్‌త్రూ
**ఈ సంస్కరణ ప్రారంభ స్థాయి వారికి సంపూర్ణ మార్గదర్శకంగా ఉండేందుకు, రెండు కొత్త ప్రాయోగిక పాఠాలను జోడించి ప్రధాన లోటులను పూరిస్తుంది (డిప్లాయ్ చేయగల multi-agent వాక్‌త్రూ, ఇప్పటికే ఉన్న యాప్‌కు azdను జోడించడం), ప్రారంభ స్థాయికి అనువైన hooks పరిచయం, Terraform-with-azd విభాగం, దశలవారీ GitHub Actions పైప్‌లైన్ వాక్‌త్రూ, కొత్త ప్రివ్యూ పొడిగింపుల వివరణ, స్పష్టమైన డిప్లాయ్‌మెంట్ ధృవీకరణ చెక్‌లిస్ట్.**

#### జోడించినవి
- **🤝 కొత్త Chapter 5 పాఠం** `docs/chapter-05-multi-agent/multi-agent-basics.md` — పూర్తిగా ప్రాయోగికంగా ఉండి డిప్లాయ్ చేయగల రెండు-ఏజెంట్ వాక్‌త్రూ (ఆర్కెస్ట్రేటర్ + స్పెషలిస్ట్‌లు) నిజమైన టెంప్లేట్‌ను ఉపయోగించి (`contoso-creative-writer`), multi-agent‌ను ఎప్పుడు ఉపయోగించాలి, `azd up` వర్క్‌ఫ్లో, డిప్లాయ్ చేసిన వనరులను అర్థం చేసుకోవడం, ఏజెంట్‌ల మధ్య ట్రేసింగ్, అనుకూలీకరణ, క్లీనప్‌ను వివరిస్తుంది
- **📦 కొత్త Chapter 1 పాఠం** `docs/chapter-01-foundation/bring-your-own-app.md` — ఇప్పటికే ఉన్న ప్రాజెక్ట్‌కు azdను ఎలా జోడించాలి `azd init` (“ప్రస్తుత డైరెక్టరీలోని కోడ్‌ను ఉపయోగించండి”), అర్థం చేసుకోవడం `azure.yaml` మరియు `infra/`, `azd infra generate`, హోస్ట్‌ను గుర్తించడం, దీనితో డిప్లాయ్ చేయడం `azd up`
- **🌐 azdతో Terraform** విభాగం జోడించబడింది `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` కాన్ఫిగరేషన్, `.tf` ఫోల్డర్ లేఅవుట్, అవసరమైన `AZURE_*` అవుట్‌పుట్‌లు, `azd-env-name` ట్యాగింగ్, ఒకే `azd up` / `azd down` వర్క్‌ఫ్లో (Terraform మద్దతు ఉందని చెప్పినా Bicep మాత్రమే చూపిన లోటును పూరిస్తుంది)
- **⚙️ GitHub Actions‌ను దశలవారీగా పరిచయం చేసే మార్గదర్శిని** లో `docs/chapter-08-production/production-ai-practices.md` — GitHub రిపోజిటరీ నుంచి ఆటోమేటెడ్ డిప్లాయ్‌మెంట్‌ల వరకు: `azd pipeline config`, OIDC ఫెడరేటెడ్ క్రెడెన్షియల్స్ (నిల్వ చేసిన సీక్రెట్‌లు లేకుండా), రూపొందించిన `azure-dev.yml`, అలాగే సీక్రెట్‌లు-వేరియబుల్స్‌పై మార్గదర్శకం
- **🪝 ప్రారంభకుల కోసం “హుక్స్‌కు కొత్తా?” పరిచయం** లో `docs/chapter-04-infrastructure/deployment-guide.md` — హుక్ అంటే ఏమిటి, హుక్ దశల పట్టిక, కనీస మొదటి హుక్, అలాగే హుక్స్‌ను మాన్యువల్‌గా అమలు చేయడం `azd hooks run`
- **✅ "మీ డిప్లాయ్‌మెంట్‌ను ధృవీకరించండి” చెక్‌లిస్ట్** లోని 5వ దశకు `docs/chapter-01-foundation/first-project.md` జోడించబడింది — స్మోక్ టెస్ట్, హెల్త్ ఎండ్‌పాయింట్ తనిఖీ, స్పష్టమైన విజయ ప్రమాణాలు
- **🧩 కొత్త ప్రివ్యూ ఎక్స్‌టెన్షన్‌ల వివరణ** `azure.ai.skills` మరియు `azure.ai.connections` (అవి ఏమిటి, ఎప్పుడు ఉపయోగించాలి) లో `docs/chapter-08-production/production-ai-practices.md`

#### మార్పులు
- **🧭 5వ అధ్యాయం పాఠాల పట్టిక** సరిచేయబడింది: `multi-agent-basics.md` ఇప్పుడు పాఠం 1 (పూర్తిగా ప్రాయోగికమైన ఏకైక పాఠం); 2వ పాఠం 6వ అధ్యాయంలో ఉందని, Retail సన్నివేశం ఒక ఆర్కిటెక్చర్ బ్లూప్రింట్ మాత్రమేనని, ఒకే కమాండ్‌తో ఉపయోగించే టెంప్లేట్ కాదని స్పష్టంగా సూచించబడింది
- **🧭 1వ అధ్యాయం పాఠాల పట్టిక** ఇప్పుడు కొత్త “మీ స్వంత యాప్‌ను తీసుకురండి” పాఠాన్ని కలిగి ఉంది (పాఠం 4)
- **🔗 నావిగేషన్ ఫుటర్‌లు** నవీకరించబడ్డాయి: `first-project.md` ఇప్పుడు తదుపరి లింక్ ఇస్తుంది `bring-your-own-app.md`

#### పరిష్కరించబడింది
- **🧱 “ఉందని చెప్పినా కనిపించని” Terraform లోటును పూడ్చాం** — కోర్సులో గతంలో Terraform మద్దతు ఉందని ప్రస్తావించినా, దాన్ని చూపించలేదు
- **🔀 5వ అధ్యాయానికి తప్పుదారి పట్టించే క్రాస్-లింక్‌లను సరిచేశాం** పూర్తిస్థాయి multi-agent అమలు ఉందని సూచించేవి; వాస్తవానికి ఉన్నది ఆర్కిటెక్చర్ బ్లూప్రింట్ మాత్రమే

#### నవీకరించిన ఫైళ్లు
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md` *(కొత్తది)*
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md` *(కొత్తది)*
- `docs/chapter-08-production/production-ai-practices.md`

---

### [v3.20.0] - 2026-06-16

#### AZD 1.25.6 రిఫ్రెష్, పూర్తి Agent Lifecycle కమాండ్‌లు, Aspire పేరు మార్పు
**ఈ సంచికలో కోర్సును మళ్లీ ధృవీకరించారు `azd` `1.25.6` (జూన్ 2026) మరియు `azure.ai.agents` `0.1.40-preview` ఎక్స్‌టెన్షన్‌కు అనుగుణంగా, AI మార్గదర్శకాన్ని “ఏజెంట్‌ను స్కాఫోల్డ్ చేయడం” నుంచి పూర్తి ఏజెంట్ లైఫ్‌సైకిల్ వరకు విస్తరించారు (పరీక్ష → మూల్యాంకనం → ఆప్టిమైజ్ → పరిశీలన → తొలగింపు), కొత్తదాన్ని ప్రస్తావించారు `azure.ai.skills` మరియు `azure.ai.connections` ప్రివ్యూ ఎక్స్‌టెన్షన్‌లను, అలాగే “.NET Aspire” ఉత్పత్తి పేరు “Aspire”గా మారిన విషయాన్ని పేర్కొన్నారు.**

#### జోడించబడింది
- **🔁 పూర్తి ఏజెంట్ లైఫ్‌సైకిల్‌కు సంబంధించిన వివరాలు** డాక్యుమెంట్లలో ప్రారంభకులు మరియు AI ఇంజినీర్ల కోసం:
  - `docs/chapter-01-foundation/azd-basics.md` — లైఫ్‌సైకిల్ పట్టిక (స్కాఫోల్డ్ → పరీక్ష → కొలత → మెరుగుదల → పరిశీలన → శుభ్రపరచడం) ఎక్స్‌టెన్షన్‌లు మరియు AI కమాండ్‌ల విభాగానికి జోడించబడింది
  - `docs/chapter-08-production/production-ai-practices.md` — “ఏజెంట్ లైఫ్‌సైకిల్ నిర్వహణ” అనే కొత్త విభాగం, ఇందులో ఉన్నాయి `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, మరియు `delete --force`
  - `resources/cheat-sheet.md` — AI Agent కమాండ్‌లు విస్తరించబడ్డాయి; వాటిలో ఉన్నాయి `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, మరియు `delete --force`
- **🧩 కొత్త ప్రివ్యూ ఎక్స్‌టెన్షన్‌లు** డాక్యుమెంట్ చేయబడ్డాయి: `azure.ai.skills` (మళ్లీ ఉపయోగించగల ఏజెంట్ నైపుణ్యాలు) మరియు `azure.ai.connections` (Foundry కనెక్షన్‌లు) ఎక్స్‌టెన్షన్‌ల పట్టిక మరియు చీట్‌షీట్‌కు జోడించబడ్డాయి
- **⏱️ ప్రతిస్పందన సమయానికి సంబంధించిన మార్గదర్శకం** — `azd ai agent invoke` ఉదాహరణల్లో మొత్తం లేటెన్సీని, మొదటి బైట్ వచ్చే సమయాన్ని ఇది ప్రింట్ చేస్తుందని ఇప్పుడు పేర్కొన్నారు
- **📌 వెర్షన్ బ్యానర్** రూట్ READMEలో, అభ్యాసకులకు సూచిస్తూ `azd version` మరియు `azd upgrade`

#### మార్పులు
- **✅ ధృవీకరణకు ఉపయోగించే ప్రాథమిక సంచిక నవీకరించబడింది** నుంచి `azd 1.23.12` (మార్చి 2026) కు `azd 1.25.6` (జూన్ 2026) అన్ని అధ్యాయాల READMEలు మరియు వర్క్‌షాప్ డాక్యుమెంట్లలో
- **🤖 2వ అధ్యాయంలోని ఎక్స్‌టెన్షన్ గమనిక** నవీకరించబడింది `azure.ai.agents` `0.1.18-preview` నుంచి `0.1.40-preview`
- **🧪 వర్క్‌షాప్ ధృవీకరణ ఉదాహరణలోని** (`azd version` అవుట్‌పుట్) నవీకరించబడింది `1.25.6`
- **🧭 READMEలోని “azd Todayలో కొత్తవి ఏమిటి”"** పూర్తి ఏజెంట్ లైఫ్‌సైకిల్, కొత్త AI ఎక్స్‌టెన్షన్‌లు, ఇటీవలి సౌలభ్య మెరుగుదలలను ప్రముఖంగా చూపేలా తాజా చేయబడింది (`azd init` ఇడెంపోటెన్సీ, `azd auth login` పాత టోకెన్‌లను క్లియర్ చేయడం, `azd tool` మొదటి రన్ ప్రాంప్ట్)
- **📖 2వ అధ్యాయంలోని agents.md (ఎంపిక 4)** ఇప్పుడు డిప్లాయ్‌మెంట్ తర్వాతి లైఫ్‌సైకిల్ కమాండ్‌లను చూపుతుంది; అక్కడితో ఆగిపోదు `azd up`

#### పరిష్కరించబడింది
- **🏷️ ఉత్పత్తి పేరు** — Aspire పేరు మార్పు గురించి గమనిక జోడించబడింది (“.NET Aspire” ఇప్పుడు “Aspire”గా మాత్రమే పిలువబడుతుంది); azd యొక్క Aspire మద్దతులో మార్పు లేదు
- **🔎 ప్రత్యక్ష విడుదల ధృవీకరణ** Azure Developer CLI విడుదల ఫీడ్‌తో ధృవీకరించబడింది: స్థిరమైన CLI `1.25.6` (2026-06-12) మరియు `azure.ai.agents` `0.1.40-preview` (2026-06-15)

#### నవీకరించిన ఫైళ్లు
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

#### ప్రారంభకుల పరిచయ స్పష్టీకరణ, సెటప్ ధృవీకరణ, AZD కమాండ్‌ల తుది శుభ్రపరచడం
**ఈ సంచిక AZD 1.23 ధృవీకరణ సమీక్షను అనుసరించి, ప్రారంభకులపై దృష్టి పెట్టిన డాక్యుమెంటేషన్ సవరణలను అందిస్తుంది: AZDకు ప్రాధాన్యమిచ్చే ప్రామాణీకరణ మార్గదర్శకాన్ని స్పష్టం చేస్తుంది, స్థానిక సెటప్ ధృవీకరణ స్క్రిప్ట్‌లను జోడిస్తుంది, కీలక కమాండ్‌లను ప్రత్యక్ష AZD CLIతో తనిఖీ చేస్తుంది, అలాగే చేంజ్‌లాగ్ వెలుపల ఆంగ్ల మూలంలో మిగిలిన పాత కమాండ్ సూచనలను తొలగిస్తుంది.**

#### జోడించబడింది
- **🧪 ప్రారంభకుల సెటప్ ధృవీకరణ స్క్రిప్ట్‌లు** తో `validate-setup.ps1` మరియు `validate-setup.sh` ద్వారా, 1వ అధ్యాయాన్ని ప్రారంభించే ముందు అవసరమైన సాధనాలు ఉన్నాయో అభ్యాసకులు నిర్ధారించుకోవచ్చు
- **✅ ప్రారంభంలోనే సెటప్ ధృవీకరణ దశలు** రూట్ README మరియు 1వ అధ్యాయం READMEలో, అవసరమైన అంశాలు లేవని ముందుగానే గుర్తించేందుకు `azd up`

#### మార్పులు
- **🔐 ప్రారంభకుల ప్రామాణీకరణ మార్గదర్శకం** ఇప్పుడు స్థిరంగా పరిగణిస్తుంది `azd auth login` AZD వర్క్‌ఫ్లోల కోసం ప్రధాన మార్గంగా, కాగా `az login` Azure CLI కమాండ్‌లను నేరుగా ఉపయోగించినప్పుడే అవసరమయ్యే ఐచ్ఛిక మార్గంగా పేర్కొనబడింది
- **📚 1వ అధ్యాయం పరిచయ క్రమం** ఇన్‌స్టాలేషన్, ప్రామాణీకరణ, మొదటి డిప్లాయ్‌మెంట్ దశలకు ముందు స్థానిక సెటప్‌ను ధృవీకరించమని ఇప్పుడు అభ్యాసకులకు సూచిస్తుంది
- **🛠️ ధృవీకరణ సాధనం చూపించే సందేశాలు** AZD మాత్రమే ఉపయోగించే ప్రారంభకుల మార్గంలో తప్పనిసరి అవసరాలు, ఐచ్ఛిక Azure CLI హెచ్చరికలు స్పష్టంగా వేరు చేస్తాయి
- **📖 కాన్ఫిగరేషన్, ట్రబుల్‌షూటింగ్, ఉదాహరణల డాక్యుమెంట్లు** గతంలో సందర్భం లేకుండా చూపిన చోట, తప్పనిసరి AZD ప్రామాణీకరణను ఐచ్ఛిక Azure CLI సైన్-ఇన్ నుంచి ఇప్పుడు వేరు చేస్తున్నాయి

#### పరిష్కరించబడింది
- **📋 ఆంగ్ల మూలంలోని మిగిలిన కమాండ్ సూచనలు** ప్రస్తుత AZD రూపాలకు నవీకరించబడ్డాయి; వీటిలో ఉన్నాయి `azd config show` చీట్‌షీట్‌లో, అలాగే `azd monitor --overview` Azure Portal అవలోకన మార్గదర్శకం ఉద్దేశించిన చోట
- **🧭 1వ అధ్యాయంలోని ప్రారంభకుల కోసం చేసిన హామీలు** అన్ని టెంప్లేట్‌లు, Azure వనరుల్లో ఎలాంటి లోపాలు రావని లేదా రోల్‌బ్యాక్ జరుగుతుందని హామీ ఇవ్వకుండా సవరించబడ్డాయి
- **🔎 ప్రత్యక్ష CLI ధృవీకరణ** ప్రస్తుత మద్దతును నిర్ధారించింది `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`, మరియు `azd down --force --purge`

#### నవీకరించిన ఫైళ్లు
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

#### AZD 1.23.12 ధృవీకరణ, వర్క్‌షాప్ వాతావరణ విస్తరణ, AI మోడల్ రిఫ్రెష్
**ఈ సంచికలో డాక్యుమెంటేషన్‌ను ధృవీకరించారు `azd` `1.23.12`, పాత AZD కమాండ్ ఉదాహరణలను నవీకరించారు, AI మోడల్ మార్గదర్శకాన్ని ప్రస్తుత డిఫాల్ట్‌లకు అనుగుణంగా తాజా చేశారు, అలాగే GitHub Codespacesతో పాటు dev containerలు మరియు స్థానిక క్లోన్‌లకు కూడా మద్దతు ఇచ్చేలా వర్క్‌షాప్ సూచనలను విస్తరించారు.**

#### జోడించబడింది
- **✅ ప్రధాన అధ్యాయాలు, వర్క్‌షాప్ డాక్యుమెంట్లలో ధృవీకరణ గమనికలు** కొత్త లేదా పాత CLI బిల్డ్‌లను ఉపయోగించే అభ్యాసకులకు పరీక్షించిన AZD ప్రాథమిక సంచికను స్పష్టంగా తెలియజేయడానికి
- **⏱️ డిప్లాయ్‌మెంట్ టైమ్‌అవుట్ మార్గదర్శకం** దీర్ఘకాలం పట్టే AI యాప్ డిప్లాయ్‌మెంట్‌ల కోసం; ఇవి ఉపయోగిస్తాయి `azd deploy --timeout 1800`
- **🔎 ఎక్స్‌టెన్షన్‌ను పరిశీలించే దశలు** తో `azd extension show azure.ai.agents` AI వర్క్‌ఫ్లో డాక్యుమెంట్లలో
- **🌐 విస్తృత వర్క్‌షాప్ వాతావరణ మార్గదర్శకం** MkDocsతో GitHub Codespaces, dev containerలు, స్థానిక క్లోన్‌లకు మద్దతు ఇస్తుంది

#### మార్పులు
- **📚 అధ్యాయ పరిచయ READMEలు** ఇప్పుడు ధృవీకరణ జరిగినట్లు స్థిరంగా పేర్కొంటున్నాయి `azd 1.23.12` ఫౌండేషన్, కాన్ఫిగరేషన్, ఇన్‌ఫ్రాస్ట్రక్చర్, multi-agent, ప్రీ-డిప్లాయ్‌మెంట్, ట్రబుల్‌షూటింగ్, ప్రొడక్షన్ విభాగాల్లో
- **🛠️ AZD కమాండ్ సూచనలు** డాక్యుమెంట్లన్నింటిలో ప్రస్తుత రూపాలకు నవీకరించబడ్డాయి:
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` లేదా `azd env get-value(s)` సందర్భాన్ని బట్టి
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` Application Insights అవలోకనం ఉద్దేశించిన చోట
- **🧪 ప్రొవిజన్ ప్రివ్యూ ఉదాహరణలు** ప్రస్తుత మద్దతు ఉన్న వినియోగానికి అనుగుణంగా సరళీకరించబడ్డాయి; ఉదాహరణకు `azd provision --preview` మరియు `azd provision --preview -e production`
- **🧭 వర్క్‌షాప్ క్రమం** Codespaces, dev container లేదా స్థానిక క్లోన్‌లో అభ్యాసకులు ల్యాబ్‌లను పూర్తి చేయగలిగేలా నవీకరించబడింది; Codespaces మాత్రమే ఉంటుందని ఇక భావించదు
- **🔐 ప్రామాణీకరణ మార్గదర్శకం** ఇప్పుడు దీనికి ప్రాధాన్యత ఇస్తుంది `azd auth login` AZD వర్క్‌ఫ్లోల కోసం, కాగా `az login` Azure CLI కమాండ్‌లను నేరుగా ఉపయోగించినప్పుడు ఐచ్ఛికంగా సూచించబడింది

#### పరిష్కరించబడింది
- **🪟 Windows ఇన్‌స్టాలేషన్ కమాండ్‌లు** ప్రస్తుత రూపానికి అనుగుణంగా ఏకరీకరించబడ్డాయి `winget` ఇన్‌స్టాలేషన్ గైడ్‌లోని ప్యాకేజీ పేరు పెద్దచిన్న అక్షరాల వినియోగం
- **🐧 Linux ఇన్‌స్టాలేషన్ మార్గదర్శకం** మద్దతు లేని డిస్ట్రో-నిర్దిష్ట `azd` ప్యాకేజీ మేనేజర్ సూచనలను నివారించేలా సరిచేయబడింది; తగినచోట విడుదల ఆర్టిఫాక్ట్‌లను సూచిస్తుంది
- **📦 AI మోడల్ ఉదాహరణలు** పాత డిఫాల్ట్‌ల నుంచి తాజా చేయబడ్డాయి; ఉదాహరణకు `gpt-35-turbo` మరియు `text-embedding-ada-002` ప్రస్తుత ఉదాహరణలకు, ఉదాహరణకు `gpt-4.1-mini`, `gpt-4.1`, మరియు `text-embedding-3-large`
- **📋 డిప్లాయ్‌మెంట్, డయాగ్నస్టిక్స్ స్నిపెట్‌లు** లాగ్‌లు, స్క్రిప్ట్‌లు, ట్రబుల్‌షూటింగ్ దశల్లో ప్రస్తుత వాతావరణం మరియు స్థితి కమాండ్‌లను ఉపయోగించేలా సరిచేయబడ్డాయి
- **⚙️ GitHub Actions మార్గదర్శకం** నవీకరించబడింది `Azure/setup-azd@v1.0.0` నుంచి `Azure/setup-azd@v2`
- **🤖 MCP/Copilot సమ్మతి మార్గదర్శకం** నవీకరించబడింది `azd mcp consent` నుంచి `azd copilot consent list`

#### మెరుగుపరచబడింది
- **🧠 AI అధ్యాయ మార్గదర్శకం** ఇప్పుడు ప్రివ్యూ-ఆధారిత `azd ai` ప్రవర్తన, టెనెంట్-నిర్దిష్ట లాగిన్, ప్రస్తుత ఎక్స్‌టెన్షన్ వినియోగం, నవీకరించిన మోడల్ డిప్లాయ్‌మెంట్ సిఫార్సులను మరింత మెరుగ్గా వివరిస్తుంది
- **🧪 వర్క్‌షాప్ సూచనలు** ఇప్పుడు మరింత వాస్తవిక వెర్షన్ ఉదాహరణలు, ప్రాయోగిక ల్యాబ్‌ల కోసం స్పష్టమైన వాతావరణ సెటప్ భాషను ఉపయోగిస్తున్నాయి
- **📈 ప్రొడక్షన్, ట్రబుల్‌షూటింగ్ డాక్యుమెంట్లు** ప్రస్తుత మానిటరింగ్, ఫాల్‌బ్యాక్ మోడల్, ఖర్చు-స్థాయి ఉదాహరణలకు ఇప్పుడు మరింత అనుగుణంగా ఉన్నాయి

#### నవీకరించిన ఫైళ్లు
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

#### AZD AI CLI కమాండ్‌లు, కంటెంట్ ధృవీకరణ, టెంప్లేట్ విస్తరణ
**ఈ సంచిక జోడిస్తుంది `azd ai`, `azd extension`మరియు `azd mcp` AIకి సంబంధించిన అన్ని అధ్యాయాల్లో కమాండ్‌ల కవరేజీని, agents.mdలో పనిచేయని లింకులు మరియు కాలం చెల్లిన కోడ్‌ను సరిచేస్తుంది, చీట్ షీట్‌ను నవీకరిస్తుంది, అలాగే ధృవీకరించిన వివరణలు మరియు కొత్త Azure AI AZD టెంప్లేట్‌లతో Example Templates విభాగాన్ని పూర్తిగా మెరుగుపరుస్తుంది.**

#### జోడించినవి
- **🤖 AZD AI CLI కవరేజీ** 7 ఫైళ్లలో (ఇంతకు ముందు Chapter 8లో మాత్రమే ఉండేది):
  - `docs/chapter-01-foundation/azd-basics.md` — `azd extension`, `azd ai agent init`మరియు `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` — ఎంపిక 4: `azd ai agent init` పోలిక పట్టికతో (టెంప్లేట్ vs మానిఫెస్ట్ విధానం)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` — “Foundry కోసం AZD Extensions” మరియు “Agent-First Deployment” ఉపవిభాగాలు
  - `docs/chapter-05-multi-agent/README.md` — Quick Start ఇప్పుడు టెంప్లేట్ మరియు మానిఫెస్ట్ ఆధారిత డిప్లాయ్‌మెంట్ మార్గాలు రెండింటినీ చూపిస్తుంది
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — Deploy విభాగంలో ఇప్పుడు `azd ai agent init` ఎంపిక ఉంది
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` — “డయాగ్నోస్టిక్స్ కోసం AZD AI Extension కమాండ్‌లు” ఉపవిభాగం
  - `resources/cheat-sheet.md` — `azd extension`, `azd ai agent init`, `azd mcp`మరియు `azd infra generate`
- **📦 కొత్త AZD AI ఉదాహరణ టెంప్లేట్‌లు** లో `microsoft-foundry-integration.md`:
  - **azure-search-openai-demo-csharp** — Blazor WebAssembly, Semantic Kernel, మరియు వాయిస్ చాట్ మద్దతుతో .NET RAG చాట్
  - **azure-search-openai-demo-java** — ACAతో Langchain4J ఉపయోగించే Java RAG చాట్/AKS డిప్లాయ్‌మెంట్ ఎంపికలు
  - **contoso-creative-writer** — Azure AI Agent Service, Bing Grounding, మరియు Prompty ఉపయోగించే బహుళ-ఏజెంట్ సృజనాత్మక రచనా యాప్
  - **serverless-chat-langchainjs** — Ollama స్థానిక డెవలప్‌మెంట్ మద్దతుతో Azure Functions + LangChain.js + Cosmos DB ఉపయోగించే సర్వర్‌లెస్ RAG
  - **chat-with-your-data-solution-accelerator** — అడ్మిన్ పోర్టల్, Teams ఇంటిగ్రేషన్, మరియు PostgreSQLతో ఎంటర్‌ప్రైజ్ RAG యాక్సిలరేటర్/Cosmos DB ఎంపికలు
  - **azure-ai-travel-agents** — .NET, Python, Java, మరియు TypeScriptలో సర్వర్‌లతో కూడిన బహుళ-ఏజెంట్ MCP ఆర్కెస్ట్రేషన్ రిఫరెన్స్ యాప్
  - **azd-ai-starter** — కనిష్ఠ Azure AI ఇన్‌ఫ్రాస్ట్రక్చర్ Bicep స్టార్టర్ టెంప్లేట్
  - **🔗 Awesome AZD AI గ్యాలరీ లింక్** — దీనికి సూచన [awesome-azd AI గ్యాలరీ](https://azure.github.io/awesome-azd/?tags=ai) (80కి పైగా టెంప్లేట్‌లు)

#### సరిచేసినవి
- **🔗 agents.md నావిగేషన్**: మునుపటి/తదుపరి లింకులు ఇప్పుడు Chapter 2 README పాఠాల క్రమానికి సరిపోతున్నాయి (Microsoft Foundry ఇంటిగ్రేషన్ → ఏజెంట్లు → AI మోడల్ డిప్లాయ్‌మెంట్)
- **🔗 agents.mdలోని పనిచేయని లింకులు**: `production-ai-practices.md` సరిచేయబడ్డాయి `../chapter-08-production/production-ai-practices.md` (3 చోట్ల)
- **📦 agents.mdలో కాలం చెల్లిన కోడ్**: భర్తీ చేయబడింది `opencensus` దీనితో `azure-monitor-opentelemetry` + OpenTelemetry SDK
- **🐛 agents.mdలో చెల్లని API**: తరలించబడింది `max_tokens` నుండి `create_agent()` కు `create_run()` గా `max_completion_tokens`
- **🔢 agents.md టోకెన్ లెక్కింపు**: సరళమైన `len//4` అంచనాకు బదులుగా `tiktoken.encoding_for_model()`
- **azure-search-openai-demo**: సర్వీసులను “Cognitive Search + App Service” నుండి “Azure AI Search + Azure Container Apps”కు సరిచేశారు (డిఫాల్ట్ హోస్ట్ అక్టోబర్ 2024లో మారింది)
- **contoso-chat**: రిపోజిటరీలోని వాస్తవ శీర్షిక మరియు సాంకేతిక స్టాక్‌కు సరిపోయేలా Azure AI Foundry + Promptyను సూచించే వివరణను నవీకరించారు

#### తొలగించినది
- **ai-document-processing**: పనిచేయని టెంప్లేట్ సూచనను తొలగించారు (AZD టెంప్లేట్‌గా రిపోజిటరీ ప్రజలకు అందుబాటులో లేదు)

#### మెరుగుపరిచినవి
- **📝 agents.md వ్యాయామాలు**: వ్యాయామం 1లో ఇప్పుడు ఆశించిన అవుట్‌పుట్ మరియు `azd monitor` దశ ఉన్నాయి; వ్యాయామం 2లో పూర్తి `FunctionTool` నమోదు కోడ్ ఉంది; వ్యాయామం 3లో అస్పష్టమైన మార్గదర్శకత్వం స్థానంలో స్పష్టమైన `prepdocs.py` కమాండ్‌లు ఉన్నాయి
- **📚 agents.md వనరులు**: డాక్యుమెంటేషన్ లింకులను ప్రస్తుత Azure AI Agent Service డాక్యుమెంటేషన్ మరియు త్వరిత ప్రారంభ మార్గదర్శకానికి నవీకరించారు
- **📋 agents.md తదుపరి దశల పట్టిక**: పూర్తి అధ్యాయ కవరేజీ కోసం AI Workshop Lab లింక్‌ను జోడించారు

#### నవీకరించిన ఫైళ్లు
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/coordination-patterns.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `resources/cheat-sheet.md`

---

### [v3.17.0] - 2026-02-05

#### కోర్సు నావిగేషన్ మెరుగుదల
**ఈ సంచిక మెరుగుపరచిన పట్టిక ఆకృతితో README.md అధ్యాయ నావిగేషన్‌ను మెరుగుపరుస్తుంది.**

#### మార్చినవి
- **కోర్సు మ్యాప్ పట్టిక**: పాఠాలకు ప్రత్యక్ష లింకులు, వ్యవధి అంచనాలు, మరియు క్లిష్టత రేటింగ్‌లతో మెరుగుపరచబడింది
- **ఫోల్డర్ శుభ్రపరచడం**: అవసరం లేని పాత ఫోల్డర్‌లను తొలగించారు (deployment/, getting-started/, pre-deployment/, troubleshooting/)
- **లింకుల ధృవీకరణ**: కోర్సు మ్యాప్ పట్టికలోని 21కి పైగా అంతర్గత లింకులన్నింటినీ ధృవీకరించారు

### [v3.16.0] - 2026-02-05

#### ఉత్పత్తి పేర్ల నవీకరణలు
**ఈ సంచిక ప్రస్తుత Microsoft బ్రాండింగ్‌కు అనుగుణంగా ఉత్పత్తి సూచనలను నవీకరిస్తుంది.**

#### మార్చినవి
- **Microsoft Foundry → Microsoft Foundry**: అనువాదం కాని ఫైళ్లలోని అన్ని సూచనలను నవీకరించారు
- **Azure AI Agent Service → Foundry Agents**: ప్రస్తుత బ్రాండింగ్‌కు అనుగుణంగా సర్వీస్ పేరును నవీకరించారు

#### నవీకరించిన ఫైళ్లు
- `README.md` - ప్రధాన కోర్సు ల్యాండింగ్ పేజీ
- `changelog.md` - సంచికల చరిత్ర
- `course-outline.md` - కోర్సు నిర్మాణం
- `docs/chapter-02-ai-development/agents.md` - AI ఏజెంట్ల మార్గదర్శి
- `examples/README.md` - ఉదాహరణల డాక్యుమెంటేషన్
- `workshop/README.md` - వర్క్‌షాప్ ల్యాండింగ్ పేజీ
- `workshop/docs/index.md` - వర్క్‌షాప్ సూచిక
- `workshop/docs/instructions/*.md` - అన్ని వర్క్‌షాప్ సూచనా ఫైళ్లు

---

### [v3.15.0] - 2026-02-05

#### ప్రధాన రిపోజిటరీ పునర్వ్యవస్థీకరణ: అధ్యాయ-ఆధారిత ఫోల్డర్ పేర్లు
**స్పష్టమైన నావిగేషన్ కోసం ఈ సంచిక డాక్యుమెంటేషన్‌ను ప్రత్యేక అధ్యాయ ఫోల్డర్‌లుగా పునర్వ్యవస్థీకరిస్తుంది.**

#### ఫోల్డర్ పేర్ల మార్పులు
పాత ఫోల్డర్‌ల స్థానంలో అధ్యాయ సంఖ్యలతో కూడిన ఫోల్డర్‌లు వచ్చాయి:
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- కొత్తగా జోడించినవి: `docs/chapter-05-multi-agent/`

#### ఫైళ్ల తరలింపులు
| ఫైల్ | నుండి | కు |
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
| అన్ని ప్రీ-డిప్లాయ్‌మెంట్ ఫైళ్లు | pre-deployment/ | chapter-06-pre-deployment/ |
| అన్ని ట్రబుల్‌షూటింగ్ ఫైళ్లు | troubleshooting/ | chapter-07-troubleshooting/ |

#### జోడించినవి
- **📚 అధ్యాయ README ఫైళ్లు**: ప్రతి అధ్యాయ ఫోల్డర్‌లో వీటితో README.md సృష్టించారు:
  - నేర్చుకునే లక్ష్యాలు మరియు వ్యవధి
  - వివరణలతో కూడిన పాఠాల పట్టిక
  - త్వరిత ప్రారంభ కమాండ్‌లు
  - ఇతర అధ్యాయాలకు నావిగేషన్

#### మార్చినవి
- **🔗 అన్ని అంతర్గత లింకులను నవీకరించారు**: అన్ని డాక్యుమెంటేషన్ ఫైళ్లలో 78కి పైగా మార్గాలు నవీకరించారు
- **🗺️ ప్రధాన README.md**: కొత్త అధ్యాయ నిర్మాణంతో కోర్సు మ్యాప్‌ను నవీకరించారు
- **📝 ఉదాహరణల/README.md**: అధ్యాయ ఫోల్డర్‌లకు సంబంధించిన క్రాస్-రిఫరెన్స్‌లను నవీకరించారు

#### తొలగించినవి
- పాత ఫోల్డర్ నిర్మాణం (getting-started/, microsoft-foundry/, deployment/, pre-deployment/, troubleshooting/, ai-foundry/)

---

### [v3.14.0] - 2026-02-05

#### రిపోజిటరీ పునర్వ్యవస్థీకరణ: అధ్యాయ నావిగేషన్
**ఈ సంచికలో అధ్యాయ నావిగేషన్ README ఫైళ్లు జోడించబడ్డాయి (v3.15.0తో భర్తీ చేయబడింది).**

---

### [v3.13.0] - 2026-02-05

#### కొత్త AI ఏజెంట్ల మార్గదర్శి
**Azure Developer CLIతో AI ఏజెంట్లను డిప్లాయ్ చేయడానికి ఈ సంచిక సమగ్ర మార్గదర్శిని జోడిస్తుంది.**

#### జోడించినవి
- **🤖 docs/microsoft-foundry/agents.md**: పూర్తి మార్గదర్శిలో ఇవి ఉన్నాయి:
  - AI ఏజెంట్లు అంటే ఏమిటి, చాట్‌బాట్‌లతో వాటి తేడాలు
  - మూడు త్వరిత-ప్రారంభ ఏజెంట్ టెంప్లేట్‌లు (Foundry Agents, Prompty, RAG)
  - ఏజెంట్ ఆర్కిటెక్చర్ నమూనాలు (ఒకే ఏజెంట్, RAG, బహుళ-ఏజెంట్)
  - సాధనాల కాన్ఫిగరేషన్ మరియు అనుకూలీకరణ
  - పర్యవేక్షణ మరియు మెట్రిక్‌ల ట్రాకింగ్
  - ఖర్చు పరిగణనలు మరియు ఆప్టిమైజేషన్
  - సాధారణ ట్రబుల్‌షూటింగ్ సందర్భాలు
  - విజయ ప్రమాణాలతో మూడు ఆచరణాత్మక వ్యాయామాలు

#### కంటెంట్ నిర్మాణం
- **పరిచయం**: ప్రారంభకుల కోసం ఏజెంట్ భావనలు
- **త్వరిత ప్రారంభం**: దీనితో ఏజెంట్‌లను డిప్లాయ్ చేయండి `azd init --template get-started-with-ai-agents`
- **ఆర్కిటెక్చర్ నమూనాలు**: ఏజెంట్ నమూనాల దృశ్య రేఖాచిత్రాలు
- **కాన్ఫిగరేషన్**: సాధనాల సెటప్ మరియు ఎన్విరాన్‌మెంట్ వేరియబుల్‌లు
- **పర్యవేక్షణ**: Application Insights ఇంటిగ్రేషన్
- **వ్యాయామాలు**: క్రమంగా ముందుకు సాగే ఆచరణాత్మక అభ్యాసం (ప్రతి ఒక్కటి 20–45 నిమిషాలు)

---

### [v3.12.0] - 2026-02-05

#### DevContainer ఎన్విరాన్‌మెంట్ నవీకరణ
**AZD అభ్యాస అనుభవం కోసం ఆధునిక సాధనాలు మరియు మెరుగైన డిఫాల్ట్‌లతో ఈ సంచిక డెవలప్‌మెంట్ కంటైనర్ కాన్ఫిగరేషన్‌ను నవీకరిస్తుంది.**

#### మార్చినవి
- **🐳 బేస్ ఇమేజ్**: దీని నుండి నవీకరించబడింది `python:3.12-bullseye` కు `python:3.12-bookworm` (తాజా Debian స్థిర సంచిక)
- **📛 కంటైనర్ పేరు**: స్పష్టత కోసం “Python 3” నుండి “AZD for Beginners”గా పేరు మార్చారు

#### జోడించినవి
- **🔧 కొత్త Dev Container ఫీచర్‌లు**:
  - `azure-cli` Bicep మద్దతుతో
  - `node:20` (AZD టెంప్లేట్‌ల కోసం LTS సంచిక)
  - `github-cli` టెంప్లేట్‌ల నిర్వహణ కోసం
  - `docker-in-docker` కంటైనర్ యాప్ డిప్లాయ్‌మెంట్‌ల కోసం

- **🔌 పోర్ట్ ఫార్వార్డింగ్**: సాధారణ డెవలప్‌మెంట్ కోసం ముందే కాన్ఫిగర్ చేసిన పోర్ట్‌లు:
  - 8000 (MkDocs ప్రివ్యూ)
  - 3000 (వెబ్ యాప్‌లు)
  - 5000 (Python Flask)
  - 8080 (APIలు)

- **🧩 కొత్త VS Code ఎక్స్‌టెన్షన్‌లు**:
  - `ms-python.vscode-pylance` - మెరుగుపరచిన Python IntelliSense
  - `ms-azuretools.vscode-azurefunctions` - Azure Functions మద్దతు
  - `ms-azuretools.vscode-docker` - Docker మద్దతు
  - `ms-azuretools.vscode-bicep` - Bicep భాష మద్దతు
  - `ms-azure-devtools.azure-resource-groups` - Azure వనరుల నిర్వహణ
  - `yzhang.markdown-all-in-one` - Markdown సవరణ
  - `DavidAnson.vscode-markdownlint` - Markdown లింటింగ్
  - `bierner.markdown-mermaid` - Mermaid రేఖాచిత్రాల మద్దతు
  - `redhat.vscode-yaml` - YAML మద్దతు (azure.yaml కోసం)
  - `eamodio.gitlens` - Git విజువలైజేషన్
  - `mhutchie.git-graph` - Git చరిత్ర

- **⚙️ VS Code సెట్టింగ్‌లు**: Python ఇంటర్‌ప్రెటర్, సేవ్ చేసినప్పుడు ఫార్మాట్ చేయడం, మరియు ఖాళీ అక్షరాలను తొలగించడం కోసం డిఫాల్ట్ సెట్టింగ్‌లు జోడించారు

- **📦 నవీకరించిన requirements-dev.txt**:
  - MkDocs minify ప్లగిన్‌ను జోడించారు
  - కోడ్ నాణ్యత కోసం pre-commit జోడించారు
  - Azure SDK ప్యాకేజీలను జోడించారు (azure-identity, azure-mgmt-resource)

#### సరిచేసినది
- **సృష్టి అనంతర కమాండ్**: ఇప్పుడు కంటైనర్ ప్రారంభమైనప్పుడు AZD మరియు Azure CLI ఇన్‌స్టాలేషన్‌ను ధృవీకరిస్తుంది

---

### [v3.11.0] - 2026-02-05

#### ప్రారంభకులకు అనుకూలంగా READMEని సమగ్రంగా మెరుగుపరచడం
**ఈ సంచిక README.mdను ప్రారంభకులకు మరింత అందుబాటులో ఉండేలా గణనీయంగా మెరుగుపరుస్తుంది మరియు AI డెవలపర్‌లకు అవసరమైన వనరులను జోడిస్తుంది.**

#### జోడించినవి
- **🆚 Azure CLI మరియు AZD పోలిక**: ప్రతి సాధనాన్ని ఎప్పుడు ఉపయోగించాలో ఆచరణాత్మక ఉదాహరణలతో స్పష్టమైన వివరణ
- **🌟 Awesome AZD లింకులు**: కమ్యూనిటీ టెంప్లేట్ గ్యాలరీ మరియు సహకార వనరులకు ప్రత్యక్ష లింకులు:
  - [Awesome AZD గ్యాలరీ](https://azure.github.io/awesome-azd/) - డిప్లాయ్ చేయడానికి సిద్ధంగా ఉన్న 200కి పైగా టెంప్లేట్‌లు
  - [టెంప్లేట్ సమర్పించండి](https://github.com/Azure/awesome-azd/issues) - కమ్యూనిటీ సహకారం
- **🎯 త్వరిత ప్రారంభ మార్గదర్శి**: ప్రారంభించడానికి సరళమైన 3-దశల విభాగం (ఇన్‌స్టాల్ → లాగిన్ → డిప్లాయ్)
- **📊 అనుభవ-ఆధారిత నావిగేషన్ పట్టిక**: డెవలపర్ అనుభవం ఆధారంగా ఎక్కడ ప్రారంభించాలో స్పష్టమైన మార్గదర్శకం

#### మార్చినవి
- **README నిర్మాణం**: దశలవారీగా సమాచారాన్ని అందించేలా పునర్వ్యవస్థీకరించారు — ముఖ్య సమాచారం ముందుగా
- **పరిచయ విభాగం**: పూర్తి ప్రారంభకులకు “The Magic of `azd up`”ను వివరించేలా తిరిగి రాశారు
- **పునరావృత కంటెంట్ తొలగింపు**: పునరావృతమైన ట్రబుల్‌షూటింగ్ విభాగాన్ని తొలగించారు
- **సమస్య పరిష్కార ఆదేశాలు**: సరిచేయబడింది `azd logs` చెల్లుబాటు అయ్యే వాటిని ఉపయోగించడానికి సూచన `azd monitor --logs`

#### సరిచేయబడింది
- **🔐 ప్రామాణీకరణ ఆదేశాలు**: జోడించబడింది `azd auth login` మరియు `azd auth logout` cheat-sheet.md కు
- **చెల్లని ఆదేశ సూచనలు**: మిగిలిన వాటిని తొలగించారు `azd logs` README సమస్య పరిష్కార విభాగం నుండి

#### గమనికలు
- **పరిధి**: ప్రధాన README.md మరియు వనరులలో మార్పులు వర్తింపజేశారు/cheat-sheet.md
- **లక్ష్య పాఠకులు**: AZDకు కొత్తగా పరిచయమవుతున్న డెవలపర్‌లను దృష్టిలో ఉంచుకుని చేసిన మెరుగుదలలు

---

### [v3.10.0] - 2026-02-05

#### Azure Developer CLI ఆదేశాల ఖచ్చితత్వ నవీకరణ
**ఈ సంచికలో డాక్యుమెంటేషన్ అంతటా లేని AZD ఆదేశాలు సరిచేయబడ్డాయి. దీంతో అన్ని కోడ్ ఉదాహరణల్లో చెల్లుబాటు అయ్యే Azure Developer CLI సింటాక్స్ ఉపయోగించబడుతుంది.**

#### సరిచేయబడింది
- **🔧 లేని AZD ఆదేశాలు తొలగించబడ్డాయి**: చెల్లని ఆదేశాలపై సమగ్ర పరిశీలన చేసి సరిచేశారు:
  - `azd logs` (ఉనికిలో లేదు) → దీనితో భర్తీ చేశారు `azd monitor --logs` లేదా Azure CLI ప్రత్యామ్నాయాలు
  - `azd service` ఉపఆదేశాలు (ఉనికిలో లేవు) → వీటితో భర్తీ చేశారు `azd show` మరియు Azure CLI
  - `azd infra import/export/validate` (ఉనికిలో లేవు) → తొలగించారు లేదా చెల్లుబాటు అయ్యే ప్రత్యామ్నాయాలతో భర్తీ చేశారు
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` ఫ్లాగ్‌లు (ఉనికిలో లేవు) → తొలగించారు
  - `azd provision --what-if/--rollback` ఫ్లాగ్‌లు (ఉనికిలో లేవు) → ఉపయోగించేలా నవీకరించారు `--preview`
  - `azd config validate` (ఉనికిలో లేదు) → దీనితో భర్తీ చేశారు `azd config list`
  - `azd info`, `azd history`, `azd metrics` (ఉనికిలో లేవు) → తొలగించారు

- **📚 ఆదేశ సవరణలతో నవీకరించిన ఫైళ్లు**:
  - `resources/cheat-sheet.md`: ఆదేశాల సూచనను సమగ్రంగా మెరుగుపరిచారు
  - `docs/deployment/deployment-guide.md`: రోల్‌బ్యాక్ మరియు డిప్లాయ్‌మెంట్ వ్యూహాలను సరిచేశారు
  - `docs/troubleshooting/debugging.md`: లాగ్ విశ్లేషణ విభాగాలను సరిచేశారు
  - `docs/troubleshooting/common-issues.md`: సమస్య పరిష్కార ఆదేశాలను నవీకరించారు
  - `docs/troubleshooting/ai-troubleshooting.md`: AZD డీబగ్గింగ్ విభాగాన్ని సరిచేశారు
  - `docs/getting-started/azd-basics.md`: పర్యవేక్షణ ఆదేశాలను సరిచేశారు
  - `docs/getting-started/first-project.md`: పర్యవేక్షణ మరియు డీబగ్గింగ్ ఉదాహరణలను నవీకరించారు
  - `docs/getting-started/installation.md`: సహాయం మరియు వెర్షన్ ఉదాహరణలను సరిచేశారు
  - `docs/pre-deployment/application-insights.md`: లాగ్ వీక్షణ ఆదేశాలను సరిచేశారు
  - `docs/pre-deployment/coordination-patterns.md`: ఏజెంట్ డీబగ్గింగ్ ఆదేశాలను సరిచేశారు

- **📝 వెర్షన్ సూచన నవీకరించబడింది**: 
  - `docs/getting-started/installation.md`: ముందే నిర్ణయించిన `1.5.0` వెర్షన్‌ను సాధారణ `1.x.x` తో మార్చి, విడుదలల లింక్‌ను జోడించారు

#### మార్చబడింది
- **రోల్‌బ్యాక్ వ్యూహాలు**: Git ఆధారిత రోల్‌బ్యాక్‌ను ఉపయోగించేలా డాక్యుమెంటేషన్ నవీకరించబడింది (AZDలో అంతర్నిర్మిత రోల్‌బ్యాక్ లేదు)
- **లాగ్ వీక్షణ**: సూచనలను భర్తీ చేశారు `azd logs` సూచనలతో `azd monitor --logs`, `azd monitor --live`, అలాగే Azure CLI ఆదేశాలతో
- **పనితీరు విభాగం**: లేని సమాంతర/ఇంక్రిమెంటల్ డిప్లాయ్‌మెంట్ ఫ్లాగ్‌లను తొలగించి, చెల్లుబాటు అయ్యే ప్రత్యామ్నాయాలను అందించారు

#### సాంకేతిక వివరాలు
- **చెల్లుబాటు అయ్యే AZD ఆదేశాలు**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- **చెల్లుబాటు అయ్యే azd monitor ఫ్లాగ్‌లు**: `--live`, `--logs`, `--overview`
- **తొలగించిన ఫీచర్‌లు**: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### గమనికలు
- **ధృవీకరణ**: Azure Developer CLI v1.23.xతో ఆదేశాలను ధృవీకరించారు

---

### [v3.9.0] - 2026-02-05

#### వర్క్‌షాప్ పూర్తి మరియు డాక్యుమెంటేషన్ నాణ్యత నవీకరణ
**ఈ సంచికలో ఇంటరాక్టివ్ వర్క్‌షాప్ మాడ్యూల్‌లు పూర్తయ్యాయి, డాక్యుమెంటేషన్‌లోని విరిగిన లింక్‌లన్నీ సరిచేయబడ్డాయి, అలాగే Microsoft AZD ఉపయోగించే AI డెవలపర్‌ల కోసం మొత్తం కంటెంట్ నాణ్యత మెరుగుపరచబడింది.**

#### జోడించబడింది
- **📝 CONTRIBUTING.md**: కింది అంశాలతో కొత్త సహకార మార్గదర్శకాల పత్రం:
  - సమస్యలను నివేదించడం, మార్పులను ప్రతిపాదించడం గురించి స్పష్టమైన సూచనలు
  - కొత్త కంటెంట్ కోసం డాక్యుమెంటేషన్ ప్రమాణాలు
  - కోడ్ ఉదాహరణల మార్గదర్శకాలు మరియు కమిట్ సందేశాల సంప్రదాయాలు
  - కమ్యూనిటీ భాగస్వామ్య సమాచారం

#### పూర్తి చేయబడింది
- **🎯 వర్క్‌షాప్ మాడ్యూల్ 7 (ముగింపు)**: కింది అంశాలతో ముగింపు మాడ్యూల్ పూర్తిగా సిద్ధమైంది:
  - వర్క్‌షాప్‌లో సాధించిన విజయాల సమగ్ర సారాంశం
  - AZD, టెంప్లేట్‌లు, Microsoft Foundry గురించి నేర్చుకున్న కీలక భావనల విభాగం
  - నేర్చుకునే ప్రయాణాన్ని కొనసాగించడానికి సిఫార్సులు
  - కష్టత స్థాయిలతో వర్క్‌షాప్ సవాలు వ్యాయామాలు
  - కమ్యూనిటీ అభిప్రాయం మరియు మద్దతు లింక్‌లు

- **📚 వర్క్‌షాప్ మాడ్యూల్ 3 (విశ్లేషణ)**: నవీకరించిన అభ్యసన లక్ష్యాలు:
  - MCP సర్వర్‌లతో GitHub Copilotను సక్రియం చేయడానికి మార్గదర్శకం
  - AZD టెంప్లేట్ ఫోల్డర్ నిర్మాణంపై అవగాహన
  - కోడ్‌గా మౌలిక సదుపాయాలు (Bicep) వ్యవస్థీకరణ నమూనాలు
  - ప్రయోగాత్మక ల్యాబ్ సూచనలు

- **🔧 వర్క్‌షాప్ మాడ్యూల్ 6 (వనరుల తొలగింపు)**: కింది అంశాలతో పూర్తయింది:
  - వనరుల శుభ్రపరచడం మరియు ఖర్చు నిర్వహణ లక్ష్యాలు
  - `azd down` మౌలిక సదుపాయాలను సురక్షితంగా తొలగించడానికి వినియోగం
  - సాఫ్ట్-డిలీట్ చేసిన కాగ్నిటివ్ సేవలను తిరిగి పొందే మార్గదర్శకం
  - GitHub Copilot మరియు Azure Portal కోసం అదనపు అన్వేషణ సూచనలు

#### సరిచేయబడింది
- **🔗 విరిగిన లింక్‌ల సవరణలు**: 15కి పైగా విరిగిన అంతర్గత డాక్యుమెంటేషన్ లింక్‌లను పరిష్కరించారు:
  - `docs/ai-foundry/ai-model-deployment.md`: microsoft-foundry-integration.mdకు మార్గాలను సరిచేశారు
  - `docs/troubleshooting/ai-troubleshooting.md`: ai-model-deployment.md మరియు production-ai-practices.md మార్గాలను సరిచేశారు
  - `docs/getting-started/first-project.md`: లేని cicd-integration.md స్థానంలో deployment-guide.mdను ఉపయోగించారు
  - `examples/retail-scenario.md`: FAQ మరియు సమస్య పరిష్కార మార్గదర్శకాల మార్గాలను సరిచేశారు
  - `examples/container-app/microservices/README.md`: కోర్సు హోమ్ మరియు డిప్లాయ్‌మెంట్ గైడ్ మార్గాలను సరిచేశారు
  - `resources/faq.md` మరియు `resources/glossary.md`: AI అధ్యాయ సూచనలను నవీకరించారు
  - `course-outline.md`: బోధకుల గైడ్ మరియు AI వర్క్‌షాప్ ల్యాబ్ సూచనలను సరిచేశారు

- **📅 వర్క్‌షాప్ స్థితి బ్యానర్**: "నిర్మాణంలో ఉంది" నుంచి ఫిబ్రవరి 2026 తేదీతో క్రియాశీల వర్క్‌షాప్ స్థితికి నవీకరించారు

- **🔗 వర్క్‌షాప్ నావిగేషన్**: లేని lab-1-azd-basics ఫోల్డర్‌కు సూచించే వర్క్‌షాప్ README.mdలోని విరిగిన నావిగేషన్ లింక్‌లను సరిచేశారు

#### మార్చబడింది
- **వర్క్‌షాప్ ప్రదర్శన**: "నిర్మాణంలో ఉంది" అనే హెచ్చరికను తొలగించారు; వర్క్‌షాప్ ఇప్పుడు పూర్తయి, ఉపయోగించడానికి సిద్ధంగా ఉంది
- **నావిగేషన్ స్థిరత్వం**: అన్ని వర్క్‌షాప్ మాడ్యూల్‌లలో సరైన పరస్పర మాడ్యూల్ నావిగేషన్ ఉండేలా చేశారు
- **అభ్యసన మార్గ సూచనలు**: సరైన microsoft-foundry మార్గాలను ఉపయోగించేలా అధ్యాయాల మధ్య సూచనలను నవీకరించారు

#### ధృవీకరించబడింది
- ✅ అన్ని ఇంగ్లీష్ markdown ఫైళ్లలో అంతర్గత లింక్‌లు చెల్లుబాటు అవుతున్నాయి
- ✅ వర్క్‌షాప్ మాడ్యూల్‌లు 0-7 అభ్యసన లక్ష్యాలతో పూర్తయ్యాయి
- ✅ అధ్యాయాలు మరియు మాడ్యూల్‌ల మధ్య నావిగేషన్ సరిగ్గా పనిచేస్తోంది
- ✅ Microsoft AZD ఉపయోగించే AI డెవలపర్‌లకు కంటెంట్ అనుకూలంగా ఉంది
- ✅ అంతటా ప్రారంభకులకు అనుకూలమైన భాష, నిర్మాణం కొనసాగించబడ్డాయి
- ✅ కమ్యూనిటీకి సహకరించేవారికి CONTRIBUTING.md స్పష్టమైన మార్గదర్శకత్వం అందిస్తుంది

#### సాంకేతిక అమలు
- **లింక్ ధృవీకరణ**: ఆటోమేటెడ్ PowerShell స్క్రిప్ట్ అన్ని .md అంతర్గత లింక్‌లను ధృవీకరించింది
- **కంటెంట్ పరిశీలన**: వర్క్‌షాప్ పూర్తిస్థాయి మరియు ప్రారంభకులకు అనుకూలతపై మానవీయ సమీక్ష
- **నావిగేషన్ వ్యవస్థ**: స్థిరమైన అధ్యాయ, మాడ్యూల్ నావిగేషన్ నమూనాలను అమలు చేశారు

#### గమనికలు
- **పరిధి**: ఇంగ్లీష్ డాక్యుమెంటేషన్‌కే మార్పులు వర్తింపజేశారు
- **అనువాదాలు**: ఈ సంచికలో అనువాద ఫోల్డర్‌లు నవీకరించబడలేదు (ఆటోమేటెడ్ అనువాదం తర్వాత సమకాలీకరించబడుతుంది)
- **వర్క్‌షాప్ వ్యవధి**: పూర్తి వర్క్‌షాప్ ఇప్పుడు 3-4 గంటల ప్రయోగాత్మక అభ్యసనాన్ని అందిస్తుంది

---

### [v3.8.0] - 2025-11-19

#### అధునాతన డాక్యుమెంటేషన్: పర్యవేక్షణ, భద్రత మరియు బహుళ-ఏజెంట్ నమూనాలు
**ఈ సంచికలో Application Insights అనుసంధానం, ప్రామాణీకరణ నమూనాలు, ఉత్పత్తి డిప్లాయ్‌మెంట్‌ల కోసం బహుళ-ఏజెంట్ సమన్వయంపై సమగ్ర A-గ్రేడ్ పాఠాలు జోడించబడ్డాయి.**

#### జోడించబడింది
- **📊 Application Insights అనుసంధాన పాఠం**: లో `docs/pre-deployment/application-insights.md`:
  - స్వయంచాలక ప్రొవిజనింగ్‌తో AZD-కేంద్రీకృత డిప్లాయ్‌మెంట్
  - Application Insights + Log Analytics కోసం పూర్తి Bicep టెంప్లేట్‌లు
  - కస్టమ్ టెలిమెట్రీతో పనిచేసే Python అప్లికేషన్‌లు (1,200కి పైగా లైన్లు)
  - AI/LLM పర్యవేక్షణ నమూనాలు (Microsoft Foundry Models టోకెన్/ఖర్చు ట్రాకింగ్)
  - 6 Mermaid డయాగ్రామ్‌లు (ఆర్కిటెక్చర్, డిస్ట్రిబ్యూటెడ్ ట్రేసింగ్, టెలిమెట్రీ ప్రవాహం)
  - 3 ప్రయోగాత్మక వ్యాయామాలు (అలర్ట్‌లు, డ్యాష్‌బోర్డ్‌లు, AI పర్యవేక్షణ)
  - Kusto క్వెరీ ఉదాహరణలు మరియు ఖర్చు ఆప్టిమైజేషన్ వ్యూహాలు
  - లైవ్ మెట్రిక్‌ల స్ట్రీమింగ్ మరియు రియల్-టైమ్ డీబగ్గింగ్
  - ఉత్పత్తికి సిద్ధమైన నమూనాలతో 40-50 నిమిషాల అభ్యసన సమయం

- **🔐 ప్రామాణీకరణ మరియు భద్రతా నమూనాల పాఠం**: లో `docs/getting-started/authsecurity.md`:
  - 3 ప్రామాణీకరణ నమూనాలు (కనెక్షన్ స్ట్రింగ్‌లు, Key Vault, మేనేజ్‌డ్ ఐడెంటిటీ)
  - సురక్షిత డిప్లాయ్‌మెంట్‌ల కోసం పూర్తి Bicep మౌలిక సదుపాయాల టెంప్లేట్‌లు
  - Azure SDK అనుసంధానంతో Node.js అప్లికేషన్ కోడ్
  - 3 పూర్తి వ్యాయామాలు (మేనేజ్‌డ్ ఐడెంటిటీని ప్రారంభించడం, వినియోగదారు కేటాయించిన ఐడెంటిటీ, Key Vault రొటేషన్)
  - భద్రతా ఉత్తమ పద్ధతులు మరియు RBAC కాన్ఫిగరేషన్‌లు
  - సమస్య పరిష్కార మార్గదర్శకం మరియు ఖర్చు విశ్లేషణ
  - ఉత్పత్తికి సిద్ధమైన పాస్‌వర్డ్-రహిత ప్రామాణీకరణ నమూనాలు

- **🤖 బహుళ-ఏజెంట్ సమన్వయ నమూనాల పాఠం**: లో `docs/pre-deployment/coordination-patterns.md`:
  - 5 సమన్వయ నమూనాలు (క్రమానుగత, సమాంతర, శ్రేణీకృత, ఈవెంట్-ఆధారిత, ఏకాభిప్రాయ)
  - పూర్తి ఆర్కెస్ట్రేటర్ సేవ అమలు (Python/Flask, 1,500కి పైగా లైన్లు)
  - 3 ప్రత్యేక ఏజెంట్ అమలులు (పరిశోధకుడు, రచయిత, సంపాదకుడు)
  - సందేశాల క్యూయింగ్ కోసం Service Bus అనుసంధానం
  - పంపిణీ వ్యవస్థల కోసం Cosmos DB స్థితి నిర్వహణ
  - ఏజెంట్ పరస్పర చర్యలను చూపే 6 Mermaid డయాగ్రామ్‌లు
  - 3 అధునాతన వ్యాయామాలు (టైమ్‌అవుట్ నిర్వహణ, రీట్రై లాజిక్, సర్క్యూట్ బ్రేకర్)
  - ఖర్చు వివరాలు ($240-565/నెల) ఆప్టిమైజేషన్ వ్యూహాలతో
  - పర్యవేక్షణ కోసం Application Insights అనుసంధానం

#### మెరుగుపరచబడింది
- **ప్రీ-డిప్లాయ్‌మెంట్ అధ్యాయం**: ఇప్పుడు సమగ్ర పర్యవేక్షణ మరియు సమన్వయ నమూనాలను కలిగి ఉంది
- **ప్రారంభ మార్గదర్శక అధ్యాయం**: వృత్తిపరమైన ప్రామాణీకరణ నమూనాలతో మెరుగుపరచబడింది
- **ఉత్పత్తి సిద్ధత**: భద్రత నుంచి పరిశీలన సామర్థ్యం వరకు పూర్తి వివరణ
- **కోర్సు రూపరేఖ**: 3, 6 అధ్యాయాల్లోని కొత్త పాఠాలను సూచించేలా నవీకరించారు

#### మార్చబడింది
- **అభ్యసన పురోగతి**: కోర్సు అంతటా భద్రత మరియు పర్యవేక్షణను మరింత మెరుగ్గా అనుసంధానించారు
- **డాక్యుమెంటేషన్ నాణ్యత**: స్థిరమైన A-గ్రేడ్ ప్రమాణాలు (95-97%) కొత్త పాఠాలన్నింటిలో
- **ఉత్పత్తి నమూనాలు**: ఎంటర్‌ప్రైజ్ డిప్లాయ్‌మెంట్‌ల కోసం ప్రారంభం నుంచి ముగింపు వరకు పూర్తి వివరణ

#### మెరుగుపరచబడింది
- **డెవలపర్ అనుభవం**: అభివృద్ధి నుంచి ఉత్పత్తి పర్యవేక్షణ వరకు స్పష్టమైన మార్గం
- **భద్రతా ప్రమాణాలు**: ప్రామాణీకరణ మరియు సీక్రెట్‌ల నిర్వహణ కోసం వృత్తిపరమైన నమూనాలు
- **పరిశీలన సామర్థ్యం**: AZDతో పూర్తి Application Insights అనుసంధానం
- **AI పనిభారాలు**: Microsoft Foundry Models మరియు బహుళ-ఏజెంట్ వ్యవస్థల కోసం ప్రత్యేక పర్యవేక్షణ

#### ధృవీకరించబడింది
- ✅ అన్ని పాఠాల్లో పూర్తి స్థాయిలో పనిచేసే కోడ్ ఉంది (కోడ్ ముక్కలు కాదు)
- ✅ దృశ్య అభ్యసనం కోసం Mermaid డయాగ్రామ్‌లు (3 పాఠాల్లో మొత్తం 19)
- ✅ ధృవీకరణ దశలతో ప్రయోగాత్మక వ్యాయామాలు (మొత్తం 9)
- ✅ ద్వారా డిప్లాయ్ చేయగల ఉత్పత్తికి సిద్ధమైన Bicep టెంప్లేట్‌లు `azd up`
- ✅ ఖర్చు విశ్లేషణ మరియు ఆప్టిమైజేషన్ వ్యూహాలు
- ✅ సమస్య పరిష్కార మార్గదర్శకాలు మరియు ఉత్తమ పద్ధతులు
- ✅ ధృవీకరణ ఆదేశాలతో నాలెడ్జ్ చెక్‌పాయింట్‌లు

#### డాక్యుమెంటేషన్ గ్రేడింగ్ ఫలితాలు
- **డాక్స్/ప్రీ-డిప్లాయ్‌మెంట్/application-insights.md**: - సమగ్ర పర్యవేక్షణ మార్గదర్శకం
- **డాక్స్/ప్రారంభం/authsecurity.md**: - వృత్తిపరమైన భద్రతా నమూనాలు
- **డాక్స్/ప్రీ-డిప్లాయ్‌మెంట్/coordination-patterns.md**: - అధునాతన బహుళ-ఏజెంట్ ఆర్కిటెక్చర్‌లు
- **మొత్తం కొత్త కంటెంట్**: - స్థిరమైన ఉన్నత నాణ్యతా ప్రమాణాలు

#### సాంకేతిక అమలు
- **Application Insights**: Log Analytics + కస్టమ్ టెలిమెట్రీ + డిస్ట్రిబ్యూటెడ్ ట్రేసింగ్
- **ప్రామాణీకరణ**: మేనేజ్‌డ్ ఐడెంటిటీ + Key Vault + RBAC నమూనాలు
- **బహుళ-ఏజెంట్**: Service Bus + Cosmos DB + Container Apps + ఆర్కెస్ట్రేషన్
- **పర్యవేక్షణ**: లైవ్ మెట్రిక్‌లు + Kusto క్వెరీలు + అలర్ట్‌లు + డ్యాష్‌బోర్డ్‌లు
- **ఖర్చు నిర్వహణ**: శాంప్లింగ్ వ్యూహాలు, నిల్వ వ్యవధి విధానాలు, బడ్జెట్ నియంత్రణలు

### [v3.7.0] - 2025-11-19

#### డాక్యుమెంటేషన్ నాణ్యత మెరుగుదలలు మరియు కొత్త Microsoft Foundry Models ఉదాహరణ
**ఈ సంచికలో రిపాజిటరీ అంతటా డాక్యుమెంటేషన్ నాణ్యత మెరుగుపరచబడింది. gpt-4.1 చాట్ ఇంటర్‌ఫేస్‌తో పూర్తి Microsoft Foundry Models డిప్లాయ్‌మెంట్ ఉదాహరణ కూడా జోడించబడింది.**

#### జోడించబడింది
- **🤖 Microsoft Foundry Models చాట్ ఉదాహరణ**: లో పనిచేసే అమలుతో పూర్తి gpt-4.1 డిప్లాయ్‌మెంట్ `examples/azure-openai-chat/`:
  - పూర్తి Microsoft Foundry Models మౌలిక సదుపాయాలు (gpt-4.1 మోడల్ డిప్లాయ్‌మెంట్)
  - సంభాషణ చరిత్రతో Python కమాండ్-లైన్ చాట్ ఇంటర్‌ఫేస్
  - API కీని సురక్షితంగా నిల్వ చేయడానికి Key Vault అనుసంధానం
  - టోకెన్ వినియోగ ట్రాకింగ్ మరియు ఖర్చు అంచనా
  - రేట్ పరిమితి మరియు లోపాల నిర్వహణ
  - 35-45 నిమిషాల డిప్లాయ్‌మెంట్ మార్గదర్శకంతో సమగ్ర README
  - ఉత్పత్తికి సిద్ధమైన 11 ఫైళ్లు (Bicep టెంప్లేట్‌లు, Python యాప్, కాన్ఫిగరేషన్)
- **📚 డాక్యుమెంటేషన్ వ్యాయామాలు**: కాన్ఫిగరేషన్ గైడ్‌కు ప్రయోగాత్మక అభ్యాస వ్యాయామాలు జోడించారు:
  - వ్యాయామం 1: బహుళ-పరిసరాల కాన్ఫిగరేషన్ (15 నిమిషాలు)
  - వ్యాయామం 2: సీక్రెట్‌ల నిర్వహణ అభ్యాసం (10 నిమిషాలు)
  - స్పష్టమైన విజయ ప్రమాణాలు మరియు ధృవీకరణ దశలు
- **✅ డిప్లాయ్‌మెంట్ ధృవీకరణ**: డిప్లాయ్‌మెంట్ గైడ్‌కు ధృవీకరణ విభాగం జోడించారు:
  - ఆరోగ్య తనిఖీ విధానాలు
  - విజయ ప్రమాణాల చెక్‌లిస్ట్
  - అన్ని డిప్లాయ్‌మెంట్ ఆదేశాల కోసం ఆశించిన అవుట్‌పుట్‌లు
  - సమస్య పరిష్కార త్వరిత సూచిక

#### మెరుగుపరచబడింది
- **ఉదాహరణలు/README.md**: A-గ్రేడ్ నాణ్యతకు నవీకరించారు (93%):
  - సంబంధిత అన్ని విభాగాలకు azure-openai-chat జోడించారు
  - స్థానిక ఉదాహరణల సంఖ్యను 3 నుంచి 4కు నవీకరించారు
  - AI అప్లికేషన్ ఉదాహరణల పట్టికకు జోడించారు
  - ఇంటర్మీడియట్ వినియోగదారుల కోసం త్వరిత ప్రారంభ విభాగంలో చేర్చారు
  - Microsoft Foundry టెంప్లేట్‌ల విభాగానికి జోడించారు
  - పోలిక పట్టిక మరియు సాంకేతికతను కనుగొనే విభాగాలను నవీకరించారు
- **డాక్యుమెంటేషన్ నాణ్యత**: మెరుగైన B+ (87%) → A- (92%) డాక్స్ ఫోల్డర్ అంతటా:
  - ముఖ్యమైన కమాండ్ ఉదాహరణలకు ఆశించిన అవుట్‌పుట్‌లను జోడించాం
  - కాన్ఫిగరేషన్ మార్పుల కోసం ధృవీకరణ దశలను చేర్చాం
  - ఆచరణాత్మక వ్యాయామాలతో చేతితో నేర్చుకునే విధానాన్ని మెరుగుపరిచాం

#### మార్చినవి
- **నేర్చుకునే క్రమం**: మధ్యస్థ స్థాయి అభ్యాసకుల కోసం AI ఉదాహరణలను మరింత మెరుగ్గా అనుసంధానించాం
- **డాక్యుమెంటేషన్ నిర్మాణం**: స్పష్టమైన ఫలితాలతో మరింత కార్యాచరణాత్మక వ్యాయామాలు
- **ధృవీకరణ ప్రక్రియ**: ముఖ్యమైన వర్క్‌ఫ్లోలకు స్పష్టమైన విజయ ప్రమాణాలు జోడించాం

#### మెరుగుపరిచినవి
- **డెవలపర్ అనుభవం**: Microsoft Foundry Models డిప్లాయ్‌మెంట్‌కు ఇప్పుడు 35-45 నిమిషాలు పడుతుంది (సంక్లిష్ట ప్రత్యామ్నాయాలకు పట్టే 60-90 నిమిషాలతో పోలిస్తే)
- **ఖర్చుల పారదర్శకత**: స్పష్టమైన ఖర్చు అంచనాలు ($50-200/నెలకు) Microsoft Foundry Models ఉదాహరణ కోసం
- **నేర్చుకునే మార్గం**: AI డెవలపర్‌లకు azure-openai-chatతో స్పష్టమైన ప్రారంభ స్థానం ఉంది
- **డాక్యుమెంటేషన్ ప్రమాణాలు**: ఆశించిన అవుట్‌పుట్‌లు, ధృవీకరణ దశలు అన్నింటిలోనూ ఒకే విధంగా ఉన్నాయి

#### ధృవీకరించినవి
- ✅ Microsoft Foundry Models ఉదాహరణ పూర్తిగా పనిచేస్తోంది; దీనిని ఉపయోగించి `azd up`
- ✅ మొత్తం 11 అమలు ఫైల్‌ల వాక్యనిర్మాణం సరిగ్గా ఉంది
- ✅ README సూచనలు వాస్తవ డిప్లాయ్‌మెంట్ అనుభవానికి సరిపోతున్నాయి
- ✅ 8కి పైగా ప్రదేశాల్లో డాక్యుమెంటేషన్ లింక్‌లు నవీకరించబడ్డాయి
- ✅ ఉదాహరణల సూచికలో స్థానికంగా ఉన్న 4 ఉదాహరణలు సరిగ్గా చూపబడ్డాయి
- ✅ పట్టికల్లో నకిలీ బాహ్య లింక్‌లు లేవు
- ✅ అన్ని నావిగేషన్ సూచనలు సరిగ్గా ఉన్నాయి

#### సాంకేతిక అమలు
- **Microsoft Foundry Models నిర్మాణం**: gpt-4.1 + Key Vault + Container Apps నమూనా
- **భద్రత**: Managed Identityకు సిద్ధం; రహస్యాలు Key Vaultలో
- **పర్యవేక్షణ**: Application Insights అనుసంధానం
- **ఖర్చుల నిర్వహణ**: టోకెన్‌ల ట్రాకింగ్, వినియోగ ఆప్టిమైజేషన్
- **డిప్లాయ్‌మెంట్**: ఒకే `azd up` పూర్తి సెటప్ కోసం కమాండ్

### [v3.6.0] - 2025-11-19

#### ప్రధాన నవీకరణ: Container App డిప్లాయ్‌మెంట్ ఉదాహరణలు
**ఈ వెర్షన్ Azure Developer CLIని ఉపయోగించి కంటైనర్ అప్లికేషన్‌లను డిప్లాయ్ చేయడానికి సమగ్ర, ప్రొడక్షన్‌కు సిద్ధమైన ఉదాహరణలను పరిచయం చేస్తుంది (AZD)తో పాటు, పూర్తి డాక్యుమెంటేషన్ మరియు నేర్చుకునే మార్గంలో అనుసంధానం కూడా అందిస్తుంది.**

#### జోడించినవి
- **🚀 Container App ఉదాహరణలు**: ఇందులో కొత్త స్థానిక ఉదాహరణలు `examples/container-app/`:
  - [ప్రధాన మార్గదర్శి](examples/container-app/README.md): కంటైనరైజ్డ్ డిప్లాయ్‌మెంట్‌ల సమగ్ర అవలోకనం, త్వరిత ప్రారంభం, ప్రొడక్షన్ మరియు అధునాతన నమూనాలు
  - [సరళమైన Flask API](../../examples/container-app/simple-flask-api): స్కేల్-టు-జీరో, హెల్త్ ప్రోబ్‌లు, పర్యవేక్షణ, ట్రబుల్‌షూటింగ్‌తో ప్రారంభకులకు అనుకూలమైన REST API
  - [మైక్రోసర్వీసెస్ నిర్మాణం](../../examples/container-app/microservices): ప్రొడక్షన్‌కు సిద్ధమైన బహుళ-సేవల డిప్లాయ్‌మెంట్ (API Gateway, Product, Order, User, Notification), అసింక్ మెసేజింగ్, Service Bus, Cosmos DB, Azure SQL, డిస్ట్రిబ్యూటెడ్ ట్రేసింగ్, బ్లూ-గ్రీన్/కానరీ డిప్లాయ్‌మెంట్
- **ఉత్తమ పద్ధతులు**: భద్రత, పర్యవేక్షణ, ఖర్చుల ఆప్టిమైజేషన్ మరియు CI/కంటైనరైజ్డ్ వర్క్‌లోడ్‌ల కోసం CD మార్గదర్శకం
- **కోడ్ నమూనాలు**: పూర్తి `azure.yaml`, Bicep టెంప్లేట్‌లు మరియు బహుభాషా సేవా అమలులు (Python, Node.js, C#, Go)
- **పరీక్షలు మరియు ట్రబుల్‌షూటింగ్**: ఎండ్-టు-ఎండ్ పరీక్షా సందర్భాలు, పర్యవేక్షణ కమాండ్‌లు, ట్రబుల్‌షూటింగ్ మార్గదర్శకం

#### మార్చినవి
- **README.md**: "Local Examples - Container Applications" కింద కొత్త container app ఉదాహరణలను చూపిస్తూ, వాటికి లింక్‌లను జోడించేలా నవీకరించబడింది
- **ఉదాహరణల/README.md**: container app ఉదాహరణలను ప్రాధాన్యంగా చూపించేలా, పోలిక పట్టికలో అంశాలను జోడించేలా, సాంకేతికతను నవీకరించేలా మార్చబడింది/నిర్మాణ సూచనలు
- **కోర్సు రూపురేఖలు మరియు అధ్యయన మార్గదర్శి**: సంబంధిత అధ్యాయాల్లో కొత్త container app ఉదాహరణలు, డిప్లాయ్‌మెంట్ నమూనాలను సూచించేలా నవీకరించబడింది

#### ధృవీకరించినవి
- ✅ అన్ని కొత్త ఉదాహరణలను దీనితో డిప్లాయ్ చేయవచ్చు `azd up` మరియు అవి ఉత్తమ పద్ధతులను అనుసరిస్తాయి
- ✅ డాక్యుమెంటేషన్‌లోని పరస్పర లింక్‌లు, నావిగేషన్ నవీకరించబడ్డాయి
- ✅ ఉదాహరణల్లో ప్రారంభ స్థాయి నుంచి అధునాతన స్థాయి వరకు, ప్రొడక్షన్ మైక్రోసర్వీసెస్ సహా, అన్ని సందర్భాలు ఉన్నాయి

#### గమనికలు
- **పరిధి**: ఆంగ్ల డాక్యుమెంటేషన్, ఉదాహరణలు మాత్రమే
- **తదుపరి దశలు**: భవిష్యత్ విడుదలల్లో మరిన్ని అధునాతన కంటైనర్ నమూనాలు, CI/CD ఆటోమేషన్‌తో విస్తరించడం

### [v3.5.0] - 2025-11-19

#### ఉత్పత్తి బ్రాండ్ మార్పు: Microsoft Foundry
**Microsoft అధికారికంగా చేసిన బ్రాండ్ మార్పును ప్రతిబింబిస్తూ, ఈ వెర్షన్ ఆంగ్ల డాక్యుమెంటేషన్ అంతటా ఉత్పత్తి పేరును "Microsoft Foundry" నుంచి "Microsoft Foundry"గా సమగ్రంగా మారుస్తుంది.**

#### మార్చినవి
- **🔄 ఉత్పత్తి పేరు నవీకరణ**: "Microsoft Foundry" నుంచి "Microsoft Foundry"కు పూర్తి బ్రాండ్ మార్పు
  - ఆంగ్ల డాక్యుమెంటేషన్ అంతటా అన్ని సూచనలు నవీకరించబడ్డాయి; `docs/` ఫోల్డర్‌లో
  - ఫోల్డర్ పేరు మార్చబడింది: `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - ఫైల్ పేరు మార్చబడింది: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - మొత్తం: 7 డాక్యుమెంటేషన్ ఫైళ్లలో 23 కంటెంట్ సూచనలు నవీకరించబడ్డాయి

- **📁 ఫోల్డర్ నిర్మాణ మార్పులు**:
  - `docs/ai-foundry/` దీనికి పేరు మార్చబడింది `docs/microsoft-foundry/`
  - కొత్త ఫోల్డర్ నిర్మాణాన్ని ప్రతిబింబించేలా అన్ని పరస్పర సూచనలు నవీకరించబడ్డాయి
  - అన్ని డాక్యుమెంటేషన్‌లో నావిగేషన్ లింక్‌లు ధృవీకరించబడ్డాయి

- **📄 ఫైల్ పేర్ల మార్పులు**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - కొత్త ఫైల్ పేరును సూచించేలా అన్ని అంతర్గత లింక్‌లు నవీకరించబడ్డాయి

#### నవీకరించిన ఫైళ్లు
- **అధ్యాయ డాక్యుమెంటేషన్** (7 ఫైళ్లు):
  - `docs/microsoft-foundry/ai-model-deployment.md` - 3 నావిగేషన్ లింక్‌లు నవీకరించబడ్డాయి
  - `docs/microsoft-foundry/ai-workshop-lab.md` - ఉత్పత్తి పేరుకు సంబంధించిన 4 సూచనలు నవీకరించబడ్డాయి
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - ఇప్పటికే Microsoft Foundryగా ఉన్నవి (మునుపటి నవీకరణల నుంచి)
  - `docs/microsoft-foundry/production-ai-practices.md` - 3 సూచనలు నవీకరించబడ్డాయి (అవలోకనం, కమ్యూనిటీ అభిప్రాయం, డాక్యుమెంటేషన్)
  - `docs/getting-started/azd-basics.md` - 4 పరస్పర సూచన లింక్‌లు నవీకరించబడ్డాయి
  - `docs/getting-started/first-project.md` - 2 అధ్యాయ నావిగేషన్ లింక్‌లు నవీకరించబడ్డాయి
  - `docs/getting-started/installation.md` - తదుపరి అధ్యాయానికి వెళ్లే 2 లింక్‌లు నవీకరించబడ్డాయి
  - `docs/troubleshooting/ai-troubleshooting.md` - 3 సూచనలు నవీకరించబడ్డాయి (నావిగేషన్, Discord కమ్యూనిటీ)
  - `docs/troubleshooting/common-issues.md` - 1 నావిగేషన్ లింక్ నవీకరించబడింది
  - `docs/troubleshooting/debugging.md` - 1 నావిగేషన్ లింక్ నవీకరించబడింది

- **కోర్సు నిర్మాణ ఫైళ్లు** (2 ఫైళ్లు):
  - `README.md` - 17 సూచనలు నవీకరించబడ్డాయి (కోర్సు అవలోకనం, అధ్యాయ శీర్షికలు, టెంప్లేట్‌ల విభాగం, కమ్యూనిటీ అంతర్దృష్టులు)
  - `course-outline.md` - 14 సూచనలు నవీకరించబడ్డాయి (అవలోకనం, అభ్యాస లక్ష్యాలు, అధ్యాయ వనరులు)

#### ధృవీకరించినవి
- ✅ ఆంగ్ల డాక్స్‌లో "ai-foundry" ఫోల్డర్ మార్గానికి సంబంధించిన సూచనలు ఏవీ మిగల్లేదు
- ✅ ఆంగ్ల డాక్స్‌లో "Microsoft Foundry" ఉత్పత్తి పేరు సూచనలు ఏవీ మిగల్లేదు
- ✅ కొత్త ఫోల్డర్ నిర్మాణంతో అన్ని నావిగేషన్ లింక్‌లు పనిచేస్తున్నాయి
- ✅ ఫైల్, ఫోల్డర్ పేర్ల మార్పులు విజయవంతంగా పూర్తయ్యాయి
- ✅ అధ్యాయాల మధ్య పరస్పర సూచనలు ధృవీకరించబడ్డాయి

#### గమనికలు
- **పరిధి**: మార్పులు ఆంగ్ల డాక్యుమెంటేషన్‌లోని `docs/` ఫోల్డర్‌కు మాత్రమే వర్తింపజేయబడ్డాయి
- **అనువాదాలు**: అనువాద ఫోల్డర్‌లు (`translations/`) ఈ వెర్షన్‌లో నవీకరించబడలేదు
- **వర్క్‌షాప్**: వర్క్‌షాప్ సామగ్రి (`workshop/`) ఈ వెర్షన్‌లో నవీకరించబడలేదు
- **ఉదాహరణలు**: ఉదాహరణ ఫైళ్లలో పాత పేర్లు ఇంకా ఉండవచ్చు (భవిష్యత్ నవీకరణలో సరిచేయబడతాయి)
- **బాహ్య లింక్‌లు**: బాహ్య URLలు, GitHub రిపాజిటరీ సూచనలు మారలేదు

#### సహకారుల కోసం మార్పిడి మార్గదర్శి
మీ స్థానిక బ్రాంచ్‌లు లేదా డాక్యుమెంటేషన్‌లో పాత నిర్మాణానికి సూచనలు ఉంటే:
1. ఫోల్డర్ సూచనలను నవీకరించండి: `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. ఫైల్ సూచనలను నవీకరించండి: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. ఉత్పత్తి పేరును మార్చండి: "Microsoft Foundry" → "Microsoft Foundry"
4. అన్ని అంతర్గత డాక్యుమెంటేషన్ లింక్‌లు ఇంకా పనిచేస్తున్నాయో ధృవీకరించండి

---

### [v3.4.0] - 2025-10-24

#### మౌలిక సదుపాయాల ప్రివ్యూ, ధృవీకరణ మెరుగుదలలు
**ఈ వెర్షన్ కొత్త Azure Developer CLI ప్రివ్యూ ఫీచర్‌కు సమగ్ర మద్దతును పరిచయం చేస్తుంది; వర్క్‌షాప్ వినియోగదారుల అనుభవాన్ని కూడా మెరుగుపరుస్తుంది.**

#### జోడించినవి
- **🧪 azd provision --preview ఫీచర్ డాక్యుమెంటేషన్**: కొత్త మౌలిక సదుపాయాల ప్రివ్యూ సామర్థ్యంపై సమగ్ర వివరణ
  - చీట్ షీట్‌లో కమాండ్ సూచన, వినియోగ ఉదాహరణలు
  - వినియోగ సందర్భాలు, ప్రయోజనాలతో ప్రొవిజనింగ్ గైడ్‌లో వివరణాత్మక అనుసంధానం
  - మరింత సురక్షితమైన డిప్లాయ్‌మెంట్ ధృవీకరణ కోసం ప్రీ-ఫ్లైట్ తనిఖీ అనుసంధానం
  - భద్రతకు ప్రాధాన్యమిచ్చే డిప్లాయ్‌మెంట్ పద్ధతులతో ప్రారంభ మార్గదర్శిని నవీకరించడం
- **🚧 వర్క్‌షాప్ స్థితి బ్యానర్**: వర్క్‌షాప్ అభివృద్ధి స్థితిని తెలియజేసే ప్రొఫెషనల్ HTML బ్యానర్
  - వినియోగదారులకు స్పష్టంగా తెలియజేసే నిర్మాణ సూచకాలతో గ్రేడియెంట్ డిజైన్
  - పారదర్శకత కోసం చివరిగా నవీకరించిన సమయముద్ర
  - అన్ని రకాల పరికరాలకు అనుకూలించే మొబైల్ రెస్పాన్సివ్ డిజైన్

#### మెరుగుపరిచినవి
- **మౌలిక సదుపాయాల భద్రత**: డిప్లాయ్‌మెంట్ డాక్యుమెంటేషన్ అంతటా ప్రివ్యూ సామర్థ్యం అనుసంధానించబడింది
- **డిప్లాయ్‌మెంట్‌కు ముందు ధృవీకరణ**: ఆటోమేటెడ్ స్క్రిప్ట్‌లలో ఇప్పుడు మౌలిక సదుపాయాల ప్రివ్యూ పరీక్షలు ఉన్నాయి
- **డెవలపర్ వర్క్‌ఫ్లో**: ఉత్తమ పద్ధతిగా ప్రివ్యూను చేర్చేలా కమాండ్ క్రమాలు నవీకరించబడ్డాయి
- **వర్క్‌షాప్ అనుభవం**: కంటెంట్ అభివృద్ధి స్థితి గురించి వినియోగదారులకు స్పష్టమైన అంచనాలు అందించబడ్డాయి

#### మార్చినవి
- **డిప్లాయ్‌మెంట్ ఉత్తమ పద్ధతులు**: ప్రివ్యూకు ప్రాధాన్యమిచ్చే వర్క్‌ఫ్లో ఇప్పుడు సిఫార్సు చేయబడిన విధానం
- **డాక్యుమెంటేషన్ క్రమం**: మౌలిక సదుపాయాల ధృవీకరణను అభ్యాస ప్రక్రియలో ముందుకు తీసుకొచ్చాం
- **వర్క్‌షాప్ ప్రదర్శన**: స్పష్టమైన అభివృద్ధి కాలక్రమంతో ప్రొఫెషనల్ స్థితి సమాచారం

#### మెరుగుపరిచినవి
- **భద్రతకు ప్రాధాన్యమిచ్చే విధానం**: డిప్లాయ్‌మెంట్‌కు ముందే మౌలిక సదుపాయాల మార్పులను ఇప్పుడు ధృవీకరించవచ్చు
- **జట్టు సహకారం**: ప్రివ్యూ ఫలితాలను సమీక్ష, ఆమోదం కోసం పంచుకోవచ్చు
- **ఖర్చుల అవగాహన**: ప్రొవిజనింగ్‌కు ముందే వనరుల ఖర్చులను మరింత బాగా అర్థం చేసుకోవచ్చు
- **ప్రమాదాల నివారణ**: ముందస్తు ధృవీకరణతో డిప్లాయ్‌మెంట్ వైఫల్యాలు తగ్గాయి

#### సాంకేతిక అమలు
- **బహుళ డాక్యుమెంట్‌ల అనుసంధానం**: 4 ముఖ్యమైన ఫైళ్లలో ప్రివ్యూ ఫీచర్ వివరించబడింది
- **కమాండ్ నమూనాలు**: డాక్యుమెంటేషన్ అంతటా స్థిరమైన వాక్యనిర్మాణం, ఉదాహరణలు
- **ఉత్తమ పద్ధతుల అనుసంధానం**: ధృవీకరణ వర్క్‌ఫ్లోలు, స్క్రిప్ట్‌లలో ప్రివ్యూ చేర్చబడింది
- **దృశ్య సూచికలు**: సులభంగా గుర్తించేందుకు కొత్త ఫీచర్‌కు స్పష్టమైన గుర్తులు

#### వర్క్‌షాప్ మౌలిక సదుపాయాలు
- **స్థితి సమాచారం**: గ్రేడియెంట్ శైలితో ప్రొఫెషనల్ HTML బ్యానర్
- **వినియోగదారు అనుభవం**: స్పష్టమైన అభివృద్ధి స్థితి గందరగోళాన్ని నివారిస్తుంది
- **ప్రొఫెషనల్ ప్రదర్శన**: అంచనాలను స్పష్టంగా తెలియజేస్తూనే రిపాజిటరీ విశ్వసనీయతను కాపాడుతుంది
- **కాలక్రమ పారదర్శకత**: బాధ్యతను స్పష్టం చేయడానికి చివరిగా నవీకరించిన తేదీ అక్టోబర్ 2025గా చూపబడింది

### [v3.3.0] - 2025-09-24

#### మెరుగుపరిచిన వర్క్‌షాప్ సామగ్రి, ఇంటరాక్టివ్ అభ్యాస అనుభవం
**ఈ వెర్షన్ బ్రౌజర్ ఆధారిత ఇంటరాక్టివ్ గైడ్‌లు, క్రమబద్ధమైన అభ్యాస మార్గాలతో సమగ్ర వర్క్‌షాప్ సామగ్రిని పరిచయం చేస్తుంది.**

#### జోడించినవి
- **🎥 ఇంటరాక్టివ్ వర్క్‌షాప్ గైడ్**: MkDocs ప్రివ్యూ సామర్థ్యంతో కూడిన బ్రౌజర్ ఆధారిత వర్క్‌షాప్ అనుభవం
- **📝 క్రమబద్ధమైన వర్క్‌షాప్ సూచనలు**: అవగాహన నుంచి అనుకూలీకరణ వరకు మార్గనిర్దేశం చేసే 7-దశల అభ్యాస మార్గం
  - 0-Introduction: వర్క్‌షాప్ అవలోకనం, సెటప్
  - 1-Select-AI-Template: టెంప్లేట్‌ను కనుగొని ఎంచుకునే ప్రక్రియ
  - 2-Validate-AI-Template: డిప్లాయ్‌మెంట్, ధృవీకరణ విధానాలు
  - 3-Deconstruct-AI-Template: టెంప్లేట్ నిర్మాణాన్ని అర్థం చేసుకోవడం
  - 4-Configure-AI-Template: కాన్ఫిగరేషన్, అనుకూలీకరణ
  - 5-Customize-AI-Template: అధునాతన మార్పులు, పునరావృత మెరుగుదలలు
  - 6-Teardown-Infrastructure: శుభ్రపరచడం, వనరుల నిర్వహణ
  - 7-Wrap-up: సారాంశం, తదుపరి దశలు
- **🛠వర్క్‌షాప్ సాధనాలు**: మెరుగైన అభ్యాస అనుభవం కోసం Material థీమ్‌తో MkDocs కాన్ఫిగరేషన్
- **🎯 చేతితో నేర్చుకునే మార్గం**: 3-దశల విధానం (అన్వేషణ → డిప్లాయ్‌మెంట్ → అనుకూలీకరణ)
- **📱 GitHub Codespaces అనుసంధానం**: అంతరాయం లేని అభివృద్ధి వాతావరణ సెటప్

#### మెరుగుపరిచినవి
- **AI వర్క్‌షాప్ ల్యాబ్**: సమగ్రంగా క్రమబద్ధీకరించిన 2-3 గంటల అభ్యాస అనుభవంతో విస్తరించబడింది
- **వర్క్‌షాప్ డాక్యుమెంటేషన్**: నావిగేషన్, దృశ్య సహాయకాలతో ప్రొఫెషనల్ ప్రదర్శన
- **అభ్యాస క్రమం**: టెంప్లేట్ ఎంపిక నుంచి ప్రొడక్షన్ డిప్లాయ్‌మెంట్ వరకు స్పష్టమైన దశలవారీ మార్గదర్శకం
- **డెవలపర్ అనుభవం**: అభివృద్ధి వర్క్‌ఫ్లోలను సరళీకరించే సమగ్ర సాధనాలు

#### మెరుగుపరిచినవి
- **అందుబాటు సౌలభ్యం**: శోధన, కాపీ ఫంక్షన్, థీమ్ మార్పుతో కూడిన బ్రౌజర్ ఆధారిత ఇంటర్‌ఫేస్
- **సొంత వేగంతో నేర్చుకోవడం**: వేర్వేరు అభ్యాస వేగాలకు అనుగుణంగా ఉండే అనువైన వర్క్‌షాప్ నిర్మాణం
- **ఆచరణాత్మక అనువర్తనం**: వాస్తవ ప్రపంచ AI టెంప్లేట్ డిప్లాయ్‌మెంట్ సందర్భాలు
- **కమ్యూనిటీ అనుసంధానం**: వర్క్‌షాప్ మద్దతు, సహకారం కోసం Discord అనుసంధానం

#### వర్క్‌షాప్ ఫీచర్‌లు
- **అంతర్నిర్మిత శోధన**: కీలకపదాలు, పాఠాలను త్వరగా కనుగొనడం
- **కోడ్ బ్లాక్‌లను కాపీ చేయడం**: అన్ని కోడ్ ఉదాహరణలకు హోవర్-టు-కాపీ సౌలభ్యం
- **థీమ్ మార్పు**: డార్క్/వేర్వేరు అభిరుచులకు అనుగుణంగా లైట్ మోడ్ మద్దతు
- **దృశ్య వనరులు**: మెరుగైన అవగాహన కోసం స్క్రీన్‌షాట్‌లు, రేఖాచిత్రాలు
- **సహాయ అనుసంధానం**: కమ్యూనిటీ మద్దతు కోసం నేరుగా Discordను యాక్సెస్ చేయడం

### [v3.2.0] - 2025-09-17

#### ప్రధాన నావిగేషన్ పునర్వ్యవస్థీకరణ, అధ్యాయాల ఆధారిత అభ్యాస వ్యవస్థ
**ఈ వెర్షన్ మొత్తం రిపాజిటరీ అంతటా మెరుగైన నావిగేషన్‌తో సమగ్ర అధ్యాయాల ఆధారిత అభ్యాస నిర్మాణాన్ని పరిచయం చేస్తుంది.**

#### జోడించినవి
- **📚 అధ్యాయాల ఆధారిత అభ్యాస వ్యవస్థ**: మొత్తం కోర్సును క్రమంగా సాగిపోయే 8 అభ్యాస అధ్యాయాలుగా పునర్వ్యవస్థీకరించాం
  - అధ్యాయం 1: పునాది, త్వరిత ప్రారంభం (⭐ - 30-45 నిమిషాలు)
  - అధ్యాయం 2: AI-ప్రథమ అభివృద్ధి (⭐⭐ - 1-2 గంటలు)
  - అధ్యాయం 3: కాన్ఫిగరేషన్, ప్రామాణీకరణ (⭐⭐ - 45-60 నిమిషాలు)
  - అధ్యాయం 4: కోడ్ రూపంలో మౌలిక సదుపాయాలు, డిప్లాయ్‌మెంట్ (⭐⭐⭐ - 1-1.5 గంటలు)
  - అధ్యాయం 5: బహుళ-ఏజెంట్ AI పరిష్కారాలు (⭐⭐⭐⭐ - 2-3 గంటలు)
  - అధ్యాయం 6: డిప్లాయ్‌మెంట్‌కు ముందు ధృవీకరణ, ప్రణాళిక (⭐⭐ - 1 గంట)
  - అధ్యాయం 7: ట్రబుల్‌షూటింగ్, డీబగ్గింగ్ (⭐⭐ - 1-1.5 గంటలు)
  - అధ్యాయం 8: ప్రొడక్షన్, ఎంటర్‌ప్రైజ్ నమూనాలు (⭐⭐⭐⭐ - 2-3 గంటలు)
- **📚 సమగ్ర నావిగేషన్ వ్యవస్థ**: అన్ని డాక్యుమెంటేషన్‌లో ఒకే తరహా నావిగేషన్ హెడర్‌లు, ఫుటర్‌లు
- **🎯 పురోగతి ట్రాకింగ్**: కోర్సు పూర్తి చెక్‌లిస్ట్, అభ్యాస ధృవీకరణ వ్యవస్థ
- **🗺అభ్యాస మార్గదర్శకం**: విభిన్న అనుభవ స్థాయులు, లక్ష్యాల కోసం స్పష్టమైన ప్రారంభ స్థానాలు
- **🔗 పరస్పర సూచనల నావిగేషన్**: సంబంధిత అధ్యాయాలు, ముందస్తు అవసరాలకు స్పష్టమైన లింక్‌లు

#### మెరుగుపరిచినవి
- **README నిర్మాణం**: అధ్యాయాల ఆధారిత క్రమబద్ధీకరణతో నిర్మిత అభ్యాస వేదికగా మార్చబడింది
- **డాక్యుమెంటేషన్ నావిగేషన్**: ప్రతి పేజీలో ఇప్పుడు అధ్యాయ సందర్భం, తదుపరి అభ్యాస దశల మార్గదర్శకం ఉన్నాయి
- **టెంప్లేట్‌ల క్రమబద్ధీకరణ**: ఉదాహరణలు, టెంప్లేట్‌లు తగిన అభ్యాస అధ్యాయాలకు అనుసంధానించబడ్డాయి
- **వనరుల అనుసంధానం**: చీట్ షీట్‌లు, తరచుగా అడిగే ప్రశ్నలు, అధ్యయన మార్గదర్శకాలు సంబంధిత అధ్యాయాలకు అనుసంధానించబడ్డాయి
- **వర్క్‌షాప్ అనుసంధానం**: చేతితో చేసే ల్యాబ్‌లు బహుళ అధ్యాయాల అభ్యాస లక్ష్యాలకు అనుసంధానించబడ్డాయి

#### మార్చినవి
- **అభ్యసన పురోగతి**: సరళమైన డాక్యుమెంటేషన్ నుంచి సౌకర్యవంతమైన అధ్యాయాల ఆధారిత అభ్యసనానికి మార్పు
- **కాన్ఫిగరేషన్ స్థానం**: మెరుగైన అభ్యసన క్రమం కోసం కాన్ఫిగరేషన్ గైడ్‌ను అధ్యాయం 3గా మార్చాం
- **AI కంటెంట్ సమీకరణ**: అభ్యసన ప్రయాణమంతటా AI-నిర్దిష్ట కంటెంట్‌ను మెరుగ్గా సమీకరించాం
- **ప్రొడక్షన్ కంటెంట్**: ఎంటర్‌ప్రైజ్ అభ్యాసకుల కోసం అధునాతన నమూనాలను అధ్యాయం 8లో ఏకీకృతం చేశాం

#### మెరుగుపరచబడింది
- **వినియోగదారు అనుభవం**: స్పష్టమైన నావిగేషన్ బ్రెడ్‌క్రంబ్‌లు, అధ్యాయాల పురోగతి సూచికలు
- **ప్రాప్యత**: కోర్సులో సులభంగా ముందుకు సాగేందుకు ఒకే తరహా నావిగేషన్ నమూనాలు
- **వృత్తిపరమైన ప్రదర్శన**: విద్యా మరియు కార్పొరేట్ శిక్షణకు అనువైన విశ్వవిద్యాలయ తరహా కోర్సు నిర్మాణం
- **అభ్యసన సామర్థ్యం**: మెరుగైన వ్యవస్థీకరణతో సంబంధిత కంటెంట్‌ను కనుగొనే సమయం తగ్గింది

#### సాంకేతిక అమలు
- **నావిగేషన్ హెడర్‌లు**: 40కి పైగా డాక్యుమెంటేషన్ ఫైళ్లలో అధ్యాయ నావిగేషన్‌ను ప్రామాణీకరించాం
- **ఫుటర్ నావిగేషన్**: స్థిరమైన పురోగతి మార్గదర్శకత్వం, అధ్యాయం పూర్తయిన సూచికలు
- **అంతర్గత లింకులు**: సంబంధిత భావనలను అనుసంధానించే సమగ్రమైన అంతర్గత లింకింగ్ వ్యవస్థ
- **అధ్యాయాల మ్యాపింగ్**: టెంప్లేట్‌లు, ఉదాహరణలను అభ్యసన లక్ష్యాలతో స్పష్టంగా అనుసంధానించాం

#### అధ్యయన మార్గదర్శి మెరుగుదల
- **📚 సమగ్ర అభ్యసన లక్ష్యాలు**: 8-అధ్యాయాల వ్యవస్థకు అనుగుణంగా అధ్యయన మార్గదర్శిని పునర్వ్యవస్థీకరించాం
- **🎯 అధ్యాయాల ఆధారిత మూల్యాంకనం**: ప్రతి అధ్యాయంలో నిర్దిష్ట అభ్యసన లక్ష్యాలు, ఆచరణాత్మక వ్యాయామాలు ఉంటాయి
- **📋 పురోగతి ట్రాకింగ్**: కొలవగల ఫలితాలు, పూర్తి తనిఖీ జాబితాలతో వారపు అభ్యసన షెడ్యూల్
- **❓ మూల్యాంకన ప్రశ్నలు**: వృత్తిపరమైన ఫలితాలతో ప్రతి అధ్యాయానికి జ్ఞాన నిర్ధారణ ప్రశ్నలు
- **🛠️ ఆచరణాత్మక వ్యాయామాలు**: నిజ జీవిత డిప్లాయ్‌మెంట్ సందర్భాలు, సమస్య పరిష్కారంతో కూడిన ప్రయోగాత్మక కార్యకలాపాలు
- **📊 నైపుణ్య పురోగతి**: వృత్తి అభివృద్ధిపై దృష్టితో ప్రాథమిక భావనల నుంచి ఎంటర్‌ప్రైజ్ నమూనాల వరకు స్పష్టమైన పురోగతి
- **🎓 ధృవీకరణ రూపకల్పన**: వృత్తిపరమైన అభివృద్ధి ఫలితాలు, కమ్యూనిటీ గుర్తింపు వ్యవస్థ
- **⏱️ కాలక్రమ నిర్వహణ**: మైలురాళ్ల ధృవీకరణతో నిర్మాణాత్మకమైన 10 వారాల అభ్యసన ప్రణాళిక

### [v3.1.0] - 2025-09-17

#### మెరుగుపరచిన బహుళ-ఏజెంట్ AI పరిష్కారాలు
**ఈ వెర్షన్‌లో మెరుగైన ఏజెంట్ పేర్లు, విస్తరించిన డాక్యుమెంటేషన్‌తో రిటైల్ బహుళ-ఏజెంట్ పరిష్కారాన్ని మెరుగుపరిచాం.**

#### మార్చబడింది
- **బహుళ-ఏజెంట్ పరిభాష**: స్పష్టత కోసం రిటైల్ బహుళ-ఏజెంట్ పరిష్కారమంతటా “Cora agent” స్థానంలో “Customer agent” ఉపయోగించాం
- **ఏజెంట్ నిర్మాణం**: స్థిరమైన “Customer agent” పేర్లను ఉపయోగించేలా అన్ని డాక్యుమెంటేషన్, ARM టెంప్లేట్‌లు, కోడ్ ఉదాహరణలను నవీకరించాం
- **కాన్ఫిగరేషన్ ఉదాహరణలు**: నవీకరించిన నామకరణ నియమాలతో ఏజెంట్ కాన్ఫిగరేషన్ నమూనాలను ఆధునీకరించాం
- **డాక్యుమెంటేషన్‌లో స్థిరత్వం**: అన్ని సూచనల్లో వృత్తిపరమైన, వివరణాత్మక ఏజెంట్ పేర్లను ఉపయోగిస్తున్నట్లు నిర్ధారించాం

#### మెరుగుపరచబడింది
- **ARM టెంప్లేట్ ప్యాకేజీ**: Customer agent సూచనలతో retail-multiagent-arm-templateను నవీకరించాం
- **ఆర్కిటెక్చర్ రేఖాచిత్రాలు**: నవీకరించిన ఏజెంట్ పేర్లతో Mermaid రేఖాచిత్రాలను పునరుద్ధరించాం
- **కోడ్ ఉదాహరణలు**: Python క్లాస్‌లు, అమలు ఉదాహరణల్లో ఇప్పుడు CustomerAgent పేరును ఉపయోగిస్తున్నారు
- **పర్యావరణ వేరియబుల్‌లు**: ఉపయోగించేలా అన్ని డిప్లాయ్‌మెంట్ స్క్రిప్ట్‌లను నవీకరించాం CUSTOMER_AGENT_NAME నియమాలు

#### మెరుగుపరచబడింది
- **డెవలపర్ అనుభవం**: డాక్యుమెంటేషన్‌లో ఏజెంట్ పాత్రలు, బాధ్యతలు మరింత స్పష్టంగా ఉన్నాయి
- **ప్రొడక్షన్ సంసిద్ధత**: ఎంటర్‌ప్రైజ్ నామకరణ నియమాలతో మెరుగైన అనుసంధానం
- **అభ్యసన సామగ్రి**: విద్యా ప్రయోజనాల కోసం మరింత సహజమైన ఏజెంట్ పేర్లు
- **టెంప్లేట్ వినియోగ సౌలభ్యం**: ఏజెంట్ ఫంక్షన్‌లు, డిప్లాయ్‌మెంట్ నమూనాలను సులభంగా అర్థం చేసుకునేలా చేశాం

#### సాంకేతిక వివరాలు
- CustomerAgent సూచనలతో Mermaid ఆర్కిటెక్చర్ రేఖాచిత్రాలను నవీకరించాం
- Python ఉదాహరణల్లో CoraAgent క్లాస్ పేర్ల స్థానంలో CustomerAgentను ఉపయోగించాం
- “customer” ఏజెంట్ రకాన్ని ఉపయోగించేలా ARM టెంప్లేట్ JSON కాన్ఫిగరేషన్‌లను మార్చాం
- పర్యావరణ వేరియబుల్‌లను CORA నుంచి_AGENT_* కు CUSTOMER_AGENT_* నమూనాలుగా నవీకరించాం
- అన్ని డిప్లాయ్‌మెంట్ ఆదేశాలు, కంటైనర్ కాన్ఫిగరేషన్‌లను పునరుద్ధరించాం

### [v3.0.0] - 2025-09-12

#### ప్రధాన మార్పులు - AI డెవలపర్‌లపై దృష్టి, Microsoft Foundry సమీకరణ
**ఈ వెర్షన్ రిపాజిటరీని Microsoft Foundry సమీకరణతో కూడిన సమగ్ర AI-కేంద్రీకృత అభ్యసన వనరుగా మారుస్తుంది.**

#### జోడించబడింది
- **🤖 AI-ప్రథమ అభ్యసన మార్గం**: AI డెవలపర్‌లు, ఇంజినీర్‌లకు ప్రాధాన్యమిచ్చేలా పూర్తిగా పునర్వ్యవస్థీకరించాం
- **Microsoft Foundry సమీకరణ మార్గదర్శి**: Microsoft Foundry సేవలతో AZDను అనుసంధానించే సమగ్ర డాక్యుమెంటేషన్
- **AI మోడల్ డిప్లాయ్‌మెంట్ నమూనాలు**: మోడల్ ఎంపిక, కాన్ఫిగరేషన్, ప్రొడక్షన్ డిప్లాయ్‌మెంట్ వ్యూహాలపై వివరణాత్మక మార్గదర్శి
- **AI వర్క్‌షాప్ ప్రయోగశాల**: AI అప్లికేషన్‌లను AZDతో డిప్లాయ్ చేయగల పరిష్కారాలుగా మార్చేందుకు 2–3 గంటల ప్రయోగాత్మక వర్క్‌షాప్
- **ప్రొడక్షన్ AI ఉత్తమ పద్ధతులు**: AI పనిభారాలను విస్తరించడం, పర్యవేక్షించడం, భద్రపరచడం కోసం ఎంటర్‌ప్రైజ్-సిద్ధమైన నమూనాలు
- **AI-నిర్దిష్ట సమస్య పరిష్కార మార్గదర్శి**: Microsoft Foundry Models, Cognitive Services, AI డిప్లాయ్‌మెంట్ సమస్యల కోసం సమగ్ర సమస్య పరిష్కార మార్గదర్శి
- **AI టెంప్లేట్ గ్యాలరీ**: సంక్లిష్టత రేటింగ్‌లతో Microsoft Foundry టెంప్లేట్‌ల ప్రత్యేక సేకరణ
- **వర్క్‌షాప్ సామగ్రి**: ప్రయోగాత్మక ల్యాబ్‌లు, సూచన సామగ్రితో కూడిన పూర్తి వర్క్‌షాప్ నిర్మాణం

#### మెరుగుపరచబడింది
- **README నిర్మాణం**: Microsoft Foundry Discordలో కమ్యూనిటీ ఆసక్తి డేటాలో 45% ఆధారంగా AI డెవలపర్‌లను దృష్టిలో ఉంచుకున్న నిర్మాణం
- **అభ్యసన మార్గాలు**: విద్యార్థులు, DevOps ఇంజినీర్‌ల కోసం సాంప్రదాయ మార్గాలతో పాటు ప్రత్యేక AI డెవలపర్ ప్రయాణం
- **టెంప్లేట్ సిఫార్సులు**: azure-search-openai-demo, contoso-chat, openai-chat-app-quickstart సహా ప్రత్యేక AI టెంప్లేట్‌లు
- **కమ్యూనిటీ సమీకరణ**: AI-నిర్దిష్ట ఛానెల్‌లు, చర్చలతో మెరుగైన Discord కమ్యూనిటీ మద్దతు

#### భద్రత, ప్రొడక్షన్‌పై దృష్టి
- **మేనేజ్‌డ్ ఐడెంటిటీ నమూనాలు**: AI-నిర్దిష్ట ప్రామాణీకరణ, భద్రతా కాన్ఫిగరేషన్‌లు
- **ఖర్చు ఆప్టిమైజేషన్**: AI పనిభారాల కోసం టోకెన్ వినియోగ ట్రాకింగ్, బడ్జెట్ నియంత్రణలు
- **బహుళ-ప్రాంత డిప్లాయ్‌మెంట్**: ప్రపంచవ్యాప్తంగా AI అప్లికేషన్‌లను డిప్లాయ్ చేసే వ్యూహాలు
- **పనితీరు పర్యవేక్షణ**: AI-నిర్దిష్ట మెట్రిక్‌లు, Application Insights సమీకరణ

#### డాక్యుమెంటేషన్ నాణ్యత
- **సరళమైన కోర్సు నిర్మాణం**: ప్రారంభ స్థాయి నుంచి అధునాతన AI డిప్లాయ్‌మెంట్ నమూనాల వరకు తార్కిక పురోగతి
- **ధృవీకరించిన URLలు**: అన్ని బాహ్య రిపాజిటరీ లింక్‌లు ధృవీకరించబడి, అందుబాటులో ఉన్నాయి
- **పూర్తి సూచన సమాచారం**: అన్ని అంతర్గత డాక్యుమెంటేషన్ లింక్‌లు ధృవీకరించబడి, సరిగ్గా పనిచేస్తున్నాయి
- **ప్రొడక్షన్‌కు సిద్ధం**: నిజ జీవిత ఉదాహరణలతో ఎంటర్‌ప్రైజ్ డిప్లాయ్‌మెంట్ నమూనాలు

### [v2.0.0] - 2025-09-09

#### ప్రధాన మార్పులు - రిపాజిటరీ పునర్వ్యవస్థీకరణ, వృత్తిపరమైన మెరుగుదల
**ఈ వెర్షన్ రిపాజిటరీ నిర్మాణం, కంటెంట్ ప్రదర్శనలో గణనీయమైన సమగ్ర మార్పును సూచిస్తుంది.**

#### జోడించబడింది
- **నిర్మాణాత్మక అభ్యసన వ్యవస్థ**: ఇప్పుడు అన్ని డాక్యుమెంటేషన్ పేజీల్లో పరిచయం, అభ్యసన లక్ష్యాలు, అభ్యసన ఫలితాల విభాగాలు ఉన్నాయి
- **నావిగేషన్ వ్యవస్థ**: మునుపటి/మార్గదర్శక అభ్యసన పురోగతి కోసం అన్ని డాక్యుమెంటేషన్‌లో తదుపరి పాఠం లింకులను జోడించాం
- **అధ్యయన మార్గదర్శి**: అభ్యసన లక్ష్యాలు, అభ్యాస వ్యాయామాలు, మూల్యాంకన సామగ్రితో కూడిన సమగ్ర study-guide.md
- **వృత్తిపరమైన ప్రదర్శన**: ప్రాప్యత, వృత్తిపరమైన రూపాన్ని మెరుగుపరిచేందుకు అన్ని ఎమోజీ చిహ్నాలను తొలగించాం
- **మెరుగుపరచిన కంటెంట్ నిర్మాణం**: అభ్యసన సామగ్రి వ్యవస్థీకరణ, క్రమాన్ని మెరుగుపరిచాం

#### మార్చబడింది
- **డాక్యుమెంటేషన్ ఫార్మాట్**: అభ్యసనంపై దృష్టి సారించిన స్థిరమైన నిర్మాణంతో అన్ని డాక్యుమెంటేషన్‌ను ప్రామాణీకరించాం
- **నావిగేషన్ క్రమం**: అన్ని అభ్యసన సామగ్రిలో తార్కిక పురోగతిని అమలు చేశాం
- **కంటెంట్ ప్రదర్శన**: స్పష్టమైన, వృత్తిపరమైన ఫార్మాటింగ్ కోసం అలంకార అంశాలను తొలగించాం
- **లింక్ నిర్మాణం**: కొత్త నావిగేషన్ వ్యవస్థకు మద్దతుగా అన్ని అంతర్గత లింక్‌లను నవీకరించాం

#### మెరుగుపరచబడింది
- **ప్రాప్యత**: స్క్రీన్ రీడర్‌లతో మెరుగైన అనుకూలత కోసం ఎమోజీలపై ఆధారపడటాన్ని తొలగించాం
- **వృత్తిపరమైన రూపం**: ఎంటర్‌ప్రైజ్ అభ్యసనానికి అనువైన శుభ్రమైన, విద్యా శైలి ప్రదర్శన
- **అభ్యసన అనుభవం**: ప్రతి పాఠానికి స్పష్టమైన లక్ష్యాలు, ఫలితాలతో కూడిన నిర్మాణాత్మక విధానం
- **కంటెంట్ వ్యవస్థీకరణ**: సంబంధిత అంశాల మధ్య మెరుగైన తార్కిక క్రమం, అనుసంధానం

### [v1.0.0] - 2025-09-09

#### ప్రారంభ విడుదల - సమగ్ర AZD అభ్యసన రిపాజిటరీ

#### జోడించబడింది
- **ప్రధాన డాక్యుమెంటేషన్ నిర్మాణం**
  - ప్రారంభించడానికి పూర్తి గైడ్‌ల శ్రేణి
  - సమగ్ర డిప్లాయ్‌మెంట్, ప్రొవిజనింగ్ డాక్యుమెంటేషన్
  - వివరణాత్మక సమస్య పరిష్కార వనరులు, డీబగ్గింగ్ గైడ్‌లు
  - డిప్లాయ్‌మెంట్‌కు ముందు ధృవీకరణ సాధనాలు, విధానాలు

- **ప్రారంభ మాడ్యూల్**
  - AZD ప్రాథమికాలు: ప్రధాన భావనలు, పరిభాష
  - ఇన్‌స్టాలేషన్ గైడ్: ప్లాట్‌ఫారమ్-నిర్దిష్ట సెటప్ సూచనలు
  - కాన్ఫిగరేషన్ గైడ్: పర్యావరణ సెటప్, ప్రామాణీకరణ
  - మొదటి ప్రాజెక్ట్ ట్యుటోరియల్: దశలవారీ ప్రయోగాత్మక అభ్యసనం

- **డిప్లాయ్‌మెంట్, ప్రొవిజనింగ్ మాడ్యూల్**
  - డిప్లాయ్‌మెంట్ గైడ్: పూర్తి వర్క్‌ఫ్లో డాక్యుమెంటేషన్
  - ప్రొవిజనింగ్ గైడ్: Bicepతో Infrastructure as Code
  - ప్రొడక్షన్ డిప్లాయ్‌మెంట్‌లకు ఉత్తమ పద్ధతులు
  - బహుళ-సేవల ఆర్కిటెక్చర్ నమూనాలు

- **డిప్లాయ్‌మెంట్‌కు ముందు ధృవీకరణ మాడ్యూల్**
  - సామర్థ్య ప్రణాళిక: Azure వనరుల లభ్యత ధృవీకరణ
  - SKU ఎంపిక: సేవా శ్రేణులపై సమగ్ర మార్గదర్శకత్వం
  - ప్రీఫ్లైట్ తనిఖీలు: స్వయంచాలక ధృవీకరణ స్క్రిప్ట్‌లు (PowerShell, Bash)
  - ఖర్చు అంచనా, బడ్జెట్ ప్రణాళిక సాధనాలు

- **సమస్య పరిష్కార మాడ్యూల్**
  - సాధారణ సమస్యలు: తరచుగా ఎదురయ్యే సమస్యలు, పరిష్కారాలు
  - డీబగ్గింగ్ గైడ్: క్రమబద్ధమైన సమస్య పరిష్కార పద్ధతులు
  - అధునాతన విశ్లేషణ పద్ధతులు, సాధనాలు
  - పనితీరు పర్యవేక్షణ, ఆప్టిమైజేషన్

- **వనరులు, సూచనలు**
  - ఆదేశాల సంక్షిప్త సూచిక: ముఖ్యమైన ఆదేశాల త్వరిత సూచన
  - పదకోశం: పరిభాష, సంక్షిప్త రూపాల సమగ్ర నిర్వచనాలు
  - తరచుగా అడిగే ప్రశ్నలు: సాధారణ ప్రశ్నలకు వివరణాత్మక సమాధానాలు
  - బాహ్య వనరుల లింక్‌లు, కమ్యూనిటీ అనుసంధానాలు

- **ఉదాహరణలు, టెంప్లేట్‌లు**
  - సరళమైన వెబ్ అప్లికేషన్ ఉదాహరణ
  - స్టాటిక్ వెబ్‌సైట్ డిప్లాయ్‌మెంట్ టెంప్లేట్
  - కంటైనర్ అప్లికేషన్ కాన్ఫిగరేషన్
  - డేటాబేస్ సమీకరణ నమూనాలు
  - మైక్రోసర్వీసెస్ ఆర్కిటెక్చర్ ఉదాహరణలు
  - సర్వర్‌లెస్ ఫంక్షన్ అమలులు

#### ఫీచర్‌లు
- **బహుళ ప్లాట్‌ఫారమ్ మద్దతు**: Windows, macOS, Linux కోసం ఇన్‌స్టాలేషన్, కాన్ఫిగరేషన్ గైడ్‌లు
- **వివిధ నైపుణ్య స్థాయిలు**: విద్యార్థుల నుంచి వృత్తిపరమైన డెవలపర్‌ల వరకు రూపొందించిన కంటెంట్
- **ఆచరణాత్మక దృష్టి**: ప్రయోగాత్మక ఉదాహరణలు, నిజ జీవిత సందర్భాలు
- **సమగ్ర పరిధి**: ప్రాథమిక భావనల నుంచి అధునాతన ఎంటర్‌ప్రైజ్ నమూనాల వరకు
- **భద్రతకు ప్రాధాన్యం**: అంతటా సమీకరించిన భద్రతా ఉత్తమ పద్ధతులు
- **ఖర్చు ఆప్టిమైజేషన్**: ఖర్చు-సమర్థవంతమైన డిప్లాయ్‌మెంట్‌లు, వనరుల నిర్వహణకు మార్గదర్శకత్వం

#### డాక్యుమెంటేషన్ నాణ్యత
- **వివరణాత్మక కోడ్ ఉదాహరణలు**: ఆచరణాత్మకంగా పరీక్షించిన కోడ్ నమూనాలు
- **దశలవారీ సూచనలు**: స్పష్టమైన, చర్య తీసుకోదగిన మార్గదర్శకత్వం
- **సమగ్ర లోపాల నిర్వహణ**: సాధారణ సమస్యల పరిష్కారం
- **ఉత్తమ పద్ధతుల సమీకరణ**: పరిశ్రమ ప్రమాణాలు, సిఫార్సులు
- **వెర్షన్ అనుకూలత**: తాజా Azure సేవలు, azd ఫీచర్‌లతో నవీకరించబడింది

## భవిష్యత్తు మెరుగుదలల ప్రణాళిక

### వెర్షన్ 3.1.0 (ప్రణాళికలో ఉంది)
#### AI ప్లాట్‌ఫారమ్ విస్తరణ
- **బహుళ-మోడల్ మద్దతు**: Hugging Face, Azure Machine Learning, అనుకూల మోడల్‌ల కోసం సమీకరణ నమూనాలు
- **AI ఏజెంట్ ఫ్రేమ్‌వర్క్‌లు**: LangChain, Semantic Kernel, AutoGen డిప్లాయ్‌మెంట్‌ల కోసం టెంప్లేట్‌లు
- **అధునాతన RAG నమూనాలు**: Azure AI Searchకు మించిన వెక్టర్ డేటాబేస్ ఎంపికలు (Pinecone, Weaviate మొదలైనవి)
- **AI పరిశీలన సామర్థ్యం**: మోడల్ పనితీరు, టోకెన్ వినియోగం, ప్రతిస్పందన నాణ్యత కోసం మెరుగైన పర్యవేక్షణ

#### డెవలపర్ అనుభవం
- **VS Code ఎక్స్‌టెన్షన్**: సమీకృత AZD + Microsoft Foundry డెవలప్‌మెంట్ అనుభవం
- **GitHub Copilot సమీకరణ**: AI సహాయంతో AZD టెంప్లేట్‌ల రూపొందింపు
- **ఇంటరాక్టివ్ ట్యుటోరియల్‌లు**: AI సందర్భాల కోసం స్వయంచాలక ధృవీకరణతో కూడిన ప్రయోగాత్మక కోడింగ్ వ్యాయామాలు
- **వీడియో కంటెంట్**: AI డిప్లాయ్‌మెంట్‌లపై దృష్టి సారించిన, దృశ్య అభ్యాసకుల కోసం అదనపు వీడియో ట్యుటోరియల్‌లు

### వెర్షన్ 4.0.0 (ప్రణాళికలో ఉంది)
#### ఎంటర్‌ప్రైజ్ AI నమూనాలు
- **పాలన వ్యవస్థ**: AI మోడల్ పాలన, అనుసరణ, ఆడిట్ ట్రయిల్‌లు
- **బహుళ-టెనెంట్ AI**: వేర్వేరు AI సేవలతో పలువురు కస్టమర్‌లకు సేవలందించే నమూనాలు
- **ఎడ్జ్ AI డిప్లాయ్‌మెంట్**: Azure IoT Edge, కంటైనర్ ఇన్‌స్టాన్స్‌లతో సమీకరణ
- **హైబ్రిడ్ క్లౌడ్ AI**: AI పనిభారాల కోసం బహుళ-క్లౌడ్, హైబ్రిడ్ డిప్లాయ్‌మెంట్ నమూనాలు

#### అధునాతన ఫీచర్‌లు
- **AI పైప్‌లైన్ ఆటోమేషన్**: Azure Machine Learning పైప్‌లైన్‌లతో MLOps సమీకరణ
- **అధునాతన భద్రత**: జీరో-ట్రస్ట్ నమూనాలు, ప్రైవేట్ ఎండ్‌పాయింట్‌లు, అధునాతన ముప్పు రక్షణ
- **పనితీరు ఆప్టిమైజేషన్**: అధిక నిర్గమ సామర్థ్యం గల AI అప్లికేషన్‌ల కోసం అధునాతన ట్యూనింగ్, స్కేలింగ్ వ్యూహాలు
- **ప్రపంచవ్యాప్త పంపిణీ**: AI అప్లికేషన్‌ల కోసం కంటెంట్ డెలివరీ, ఎడ్జ్ క్యాషింగ్ నమూనాలు

### వెర్షన్ 3.0.0 (ప్రణాళికలో ఉంది) - ప్రస్తుత విడుదలతో భర్తీ చేయబడింది
#### ప్రతిపాదిత చేర్పులు - ఇప్పుడు v3.0.0లో అమలు చేయబడ్డాయి
- ✅ **AI-కేంద్రీకృత కంటెంట్**: సమగ్ర Microsoft Foundry సమీకరణ (పూర్తయింది)
- ✅ **ఇంటరాక్టివ్ ట్యుటోరియల్‌లు**: ప్రయోగాత్మక AI వర్క్‌షాప్ ల్యాబ్ (పూర్తయింది)
- ✅ **అధునాతన భద్రతా మాడ్యూల్**: AI-నిర్దిష్ట భద్రతా నమూనాలు (పూర్తయింది)
- ✅ **పనితీరు ఆప్టిమైజేషన్**: AI పనిభారాల ట్యూనింగ్ వ్యూహాలు (పూర్తయింది)

### వెర్షన్ 2.1.0 (ప్రణాళికలో ఉంది) - v3.0.0లో పాక్షికంగా అమలు చేయబడింది
#### చిన్న మెరుగుదలలు - ప్రస్తుత విడుదలలో కొన్ని పూర్తయ్యాయి
- ✅ **అదనపు ఉదాహరణలు**: AI-కేంద్రీకృత డిప్లాయ్‌మెంట్ సందర్భాలు (పూర్తయింది)
- ✅ **విస్తరించిన తరచుగా అడిగే ప్రశ్నలు**: AI-నిర్దిష్ట ప్రశ్నలు, సమస్య పరిష్కారం (పూర్తయింది)
- **సాధనాల సమీకరణ**: మెరుగైన IDE, ఎడిటర్ సమీకరణ గైడ్‌లు
- ✅ **పర్యవేక్షణ విస్తరణ**: AI-నిర్దిష్ట పర్యవేక్షణ, హెచ్చరిక నమూనాలు (పూర్తయింది)

#### భవిష్యత్తు విడుదల కోసం ఇంకా ప్రణాళికలో ఉంది
- **మొబైల్‌కు అనుకూలమైన డాక్యుమెంటేషన్**: మొబైల్ అభ్యసనానికి అనువైన ప్రతిస్పందనాత్మక డిజైన్
- **ఆఫ్‌లైన్ ప్రాప్యత**: డౌన్‌లోడ్ చేసుకోగల డాక్యుమెంటేషన్ ప్యాకేజీలు
- **మెరుగైన IDE సమీకరణ**: AZD + AI వర్క్‌ఫ్లోల కోసం VS Code ఎక్స్‌టెన్షన్
- **కమ్యూనిటీ డ్యాష్‌బోర్డ్**: నిజ-సమయ కమ్యూనిటీ మెట్రిక్‌లు, సహకార ట్రాకింగ్

## మార్పుల చేంజ్‌లాగ్‌కు సహకరించడం

### మార్పులను నివేదించడం
ఈ రిపాజిటరీకి సహకరించేటప్పుడు, చేంజ్‌లాగ్ నమోదుల్లో ఇవి ఉన్నాయని నిర్ధారించండి:

1. **వెర్షన్ సంఖ్య**: సెమాంటిక్ వెర్షనింగ్‌ను అనుసరించాలి (major.minor.patch)
2. **తేదీ**: YYYY-MM-DD ఆకృతిలో విడుదల లేదా నవీకరణ తేదీ
3. **వర్గం**: జోడించబడింది, మార్చబడింది, నిలిపివేతకు గుర్తించబడింది, తొలగించబడింది, సరిచేయబడింది, భద్రత
4. **స్పష్టమైన వివరణ**: ఏమి మారిందో సంక్షిప్త వివరణ
5. **ప్రభావ అంచనా**: మార్పులు ప్రస్తుత వినియోగదారులను ఎలా ప్రభావితం చేస్తాయి

### మార్పుల వర్గాలు

#### జోడించబడింది
- కొత్త ఫీచర్‌లు, డాక్యుమెంటేషన్ విభాగాలు లేదా సామర్థ్యాలు
- కొత్త ఉదాహరణలు, టెంప్లేట్‌లు లేదా అభ్యసన వనరులు
- అదనపు సాధనాలు, స్క్రిప్ట్‌లు లేదా యుటిలిటీలు

#### మార్చబడింది
- ఇప్పటికే ఉన్న కార్యాచరణ లేదా డాక్యుమెంటేషన్‌లో మార్పులు
- స్పష్టత లేదా ఖచ్చితత్వాన్ని మెరుగుపరిచే నవీకరణలు
- కంటెంట్ లేదా వ్యవస్థీకరణ పునర్వ్యవస్థీకరణ

#### నిలిపివేతకు గుర్తించబడింది
- దశలవారీగా నిలిపివేస్తున్న ఫీచర్‌లు లేదా విధానాలు
- తొలగించడానికి షెడ్యూల్ చేసిన డాక్యుమెంటేషన్ విభాగాలు
- మెరుగైన ప్రత్యామ్నాయాలు ఉన్న పద్ధతులు

#### తొలగించబడింది
- ఇకపై సంబంధితంగా లేని ఫీచర్‌లు, డాక్యుమెంటేషన్ లేదా ఉదాహరణలు
- కాలం చెల్లిన సమాచారం లేదా నిలిపివేతకు గుర్తించిన విధానాలు
- పునరావృతమైన లేదా ఏకీకృతం చేసిన కంటెంట్

#### సరిచేయబడింది
- డాక్యుమెంటేషన్ లేదా కోడ్‌లోని లోపాల దిద్దుబాట్లు
- నివేదించిన సమస్యలు లేదా ఇబ్బందుల పరిష్కారం
- ఖచ్చితత్వం లేదా కార్యాచరణలో మెరుగుదలలు

#### భద్రత
- భద్రతకు సంబంధించిన మెరుగుదలలు లేదా పరిష్కారాలు
- భద్రతా ఉత్తమ పద్ధతుల నవీకరణలు
- భద్రతా లోపాల పరిష్కారం

### సెమాంటిక్ వెర్షనింగ్ మార్గదర్శకాలు

#### ప్రధాన వెర్షన్ (X.0.0)
- వినియోగదారు చర్య అవసరమైన అనుకూలతను విచ్ఛిన్నం చేసే మార్పులు
- కంటెంట్ లేదా వ్యవస్థీకరణలో గణనీయమైన పునర్వ్యవస్థీకరణ
- ప్రాథమిక విధానం లేదా పద్ధతిని మార్చే మార్పులు

#### మైనర్ వెర్షన్ (X.Y.0)
- కొత్త ఫీచర్లు లేదా కంటెంట్ చేర్పులు
- వెనుకటి సంస్కరణలతో అనుకూలతను కొనసాగించే మెరుగుదలలు
- అదనపు ఉదాహరణలు, సాధనాలు లేదా వనరులు

#### ప్యాచ్ వెర్షన్ (X.Y.Z)
- బగ్ పరిష్కారాలు మరియు సవరణలు
- ఇప్పటికే ఉన్న కంటెంట్‌కు చిన్న మెరుగుదలలు
- వివరణలు మరియు చిన్నపాటి మెరుగుదలలు

## కమ్యూనిటీ అభిప్రాయాలు మరియు సూచనలు

ఈ అభ్యాస వనరును మెరుగుపరచడానికి కమ్యూనిటీ అభిప్రాయాలను మేము చురుకుగా ఆహ్వానిస్తున్నాము:

### అభిప్రాయాన్ని ఎలా తెలియజేయాలి
- **GitHub Issues**: సమస్యలను నివేదించండి లేదా మెరుగుదలలను సూచించండి (AI-నిర్దిష్ట సమస్యలను కూడా స్వాగతిస్తాము)
- **Discord చర్చలు**: Microsoft Foundry కమ్యూనిటీతో ఆలోచనలు పంచుకోండి, చర్చల్లో పాల్గొనండి
- **Pull Requests**: ముఖ్యంగా AI టెంప్లేట్‌లు, మార్గదర్శకాలలోని కంటెంట్‌కు నేరుగా మెరుగుదలలు అందించండి
- **Microsoft Foundry Discord**: పాల్గొనండి #AZD + AI చర్చల కోసం Azure ఛానెల్
- **కమ్యూనిటీ ఫోరమ్‌లు**: విస్తృత Azure డెవలపర్ చర్చల్లో పాల్గొనండి

### అభిప్రాయ వర్గాలు
- **AI కంటెంట్ ఖచ్చితత్వం**: AI సేవల అనుసంధానం, విస్తరణ సమాచారానికి సంబంధించిన దిద్దుబాట్లు
- **అభ్యాస అనుభవం**: AI డెవలపర్ అభ్యాస క్రమాన్ని మెరుగుపరచడానికి సూచనలు
- **లేని AI కంటెంట్**: అదనపు AI టెంప్లేట్‌లు, నమూనాలు లేదా ఉదాహరణల కోసం అభ్యర్థనలు
- **ప్రాప్యత**: విభిన్న అభ్యాస అవసరాల కోసం మెరుగుదలలు
- **AI సాధనాల అనుసంధానం**: AI అభివృద్ధి వర్క్‌ఫ్లోను మెరుగ్గా అనుసంధానించడానికి సూచనలు
- **ప్రొడక్షన్ AI నమూనాలు**: ఎంటర్‌ప్రైజ్ AI విస్తరణ నమూనాల కోసం అభ్యర్థనలు

### ప్రతిస్పందన హామీ
- **సమస్యలపై స్పందన**: నివేదించిన సమస్యలకు 48 గంటల్లో స్పందన
- **ఫీచర్ అభ్యర్థనలు**: ఒక వారంలో మూల్యాంకనం
- **కమ్యూనిటీ సహకారాలు**: ఒక వారంలో సమీక్ష
- **భద్రతా సమస్యలు**: త్వరిత ప్రతిస్పందనతో తక్షణ ప్రాధాన్యత

## నిర్వహణ షెడ్యూల్

### క్రమబద్ధమైన నవీకరణలు
- **నెలవారీ సమీక్షలు**: కంటెంట్ ఖచ్చితత్వం మరియు లింకుల ధృవీకరణ
- **త్రైమాసిక నవీకరణలు**: కంటెంట్‌కు ప్రధాన చేర్పులు మరియు మెరుగుదలలు
- **అర్ధవార్షిక సమీక్షలు**: సమగ్ర పునర్వ్యవస్థీకరణ మరియు మెరుగుదల
- **వార్షిక విడుదలలు**: గణనీయమైన మెరుగుదలలతో ప్రధాన వెర్షన్ నవీకరణలు

### పర్యవేక్షణ మరియు నాణ్యత హామీ
- **స్వయంచాలక పరీక్షలు**: కోడ్ ఉదాహరణలు, లింకుల క్రమబద్ధమైన ధృవీకరణ
- **కమ్యూనిటీ అభిప్రాయాల సమీకరణ**: వినియోగదారుల సూచనలను క్రమం తప్పకుండా చేర్చడం
- **సాంకేతికత నవీకరణలు**: తాజా Azure సేవలు మరియు azd విడుదలలకు అనుగుణంగా ఉండడం
- **ప్రాప్యత తనిఖీలు**: సమగ్ర రూపకల్పన సూత్రాల కోసం క్రమం తప్పకుండా సమీక్షించడం

## వెర్షన్ మద్దతు విధానం

### ప్రస్తుత వెర్షన్ మద్దతు
- **తాజా ప్రధాన వెర్షన్**: క్రమబద్ధమైన నవీకరణలతో పూర్తి మద్దతు
- **మునుపటి ప్రధాన వెర్షన్**: 12 నెలల పాటు భద్రతా నవీకరణలు, కీలక పరిష్కారాలు
- **పాత వెర్షన్‌లు**: కమ్యూనిటీ మద్దతు మాత్రమే; అధికారిక నవీకరణలు ఉండవు

### మార్పుకు మార్గదర్శకం
ప్రధాన వెర్షన్‌లు విడుదలైనప్పుడు, మేము వీటిని అందిస్తాము:
- **మార్పు మార్గదర్శకాలు**: మార్పు కోసం దశలవారీ సూచనలు
- **అనుకూలత గమనికలు**: అనుకూలతను విచ్ఛిన్నం చేసే మార్పుల వివరాలు
- **సాధనాల మద్దతు**: మార్పుకు తోడ్పడే స్క్రిప్ట్‌లు లేదా యుటిలిటీలు
- **కమ్యూనిటీ మద్దతు**: మార్పుకు సంబంధించిన ప్రశ్నల కోసం ప్రత్యేక ఫోరమ్‌లు

---

**నావిగేషన్**
- **మునుపటి పాఠం**: [అధ్యయన మార్గదర్శి](resources/study-guide.md)
- **తదుపరి పాఠం**: తిరిగి వెళ్లండి: [ప్రధాన README](README.md)

**నవీకరణల గురించి తెలుసుకోండి**: అభ్యాస సామగ్రికి సంబంధించిన కొత్త విడుదలలు, ముఖ్యమైన నవీకరణల నోటిఫికేషన్‌ల కోసం ఈ రిపాజిటరీని Watch చేయండి.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->