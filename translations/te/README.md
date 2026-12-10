# ప్రారంభకుల కోసం AZD: క్రమబద్ధమైన అభ్యాస ప్రయాణం

![AZD-for-beginners](../../translated_images/te/azdbeginners.5527441dd9f74068.webp) 

[![GitHub వీక్షకులు](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![GitHub ఫోర్క్‌లు](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![GitHub స్టార్‌లు](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![Azure Discord](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### స్వయంచాలక అనువాదాలు (ఎల్లప్పుడూ తాజా సమాచారం)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[అరబిక్](../ar/README.md) | [బెంగాలీ](../bn/README.md) | [బల్గేరియన్](../bg/README.md) | [బర్మీస్ (మయన్మార్)](../my/README.md) | [చైనీస్ (సరళీకృతం)](../zh-CN/README.md) | [చైనీస్ (సాంప్రదాయ, హాంకాంగ్)](../zh-HK/README.md) | [చైనీస్ (సాంప్రదాయ, మకావు)](../zh-MO/README.md) | [చైనీస్ (సాంప్రదాయ, తైవాన్)](../zh-TW/README.md) | [క్రొయేషియన్](../hr/README.md) | [చెక్](../cs/README.md) | [డానిష్](../da/README.md) | [డచ్](../nl/README.md) | [ఎస్టోనియన్](../et/README.md) | [ఫిన్నిష్](../fi/README.md) | [ఫ్రెంచ్](../fr/README.md) | [జర్మన్](../de/README.md) | [గ్రీకు](../el/README.md) | [హిబ్రూ](../he/README.md) | [హిందీ](../hi/README.md) | [హంగేరియన్](../hu/README.md) | [ఇండోనేషియన్](../id/README.md) | [ఇటాలియన్](../it/README.md) | [జపనీస్](../ja/README.md) | [కన్నడ](../kn/README.md) | [ఖ్మేర్](../km/README.md) | [కొరియన్](../ko/README.md) | [లిథువేనియన్](../lt/README.md) | [మలయ్](../ms/README.md) | [మలయాళం](../ml/README.md) | [మరాఠీ](../mr/README.md) | [నేపాలీ](../ne/README.md) | [నైజీరియన్ పిడ్జిన్](../pcm/README.md) | [నార్వేజియన్](../no/README.md) | [పర్షియన్ (ఫార్సీ)](../fa/README.md) | [పోలిష్](../pl/README.md) | [పోర్చుగీస్ (బ్రెజిల్)](../pt-BR/README.md) | [పోర్చుగీస్ (పోర్చుగల్)](../pt-PT/README.md) | [పంజాబీ (గుర్ముఖి)](../pa/README.md) | [రొమేనియన్](../ro/README.md) | [రష్యన్](../ru/README.md) | [సెర్బియన్ (సిరిలిక్)](../sr/README.md) | [స్లోవాక్](../sk/README.md) | [స్లోవేనియన్](../sl/README.md) | [స్పానిష్](../es/README.md) | [స్వాహిలీ](../sw/README.md) | [స్వీడిష్](../sv/README.md) | [తగలోగ్ (ఫిలిపినో)](../tl/README.md) | [తమిళం](../ta/README.md) | [తెలుగు](./README.md) | [థాయ్](../th/README.md) | [టర్కిష్](../tr/README.md) | [ఉక్రేనియన్](../uk/README.md) | [ఉర్దూ](../ur/README.md) | [వియత్నామీస్](../vi/README.md)

> **స్థానికంగా క్లోన్ చేయాలనుకుంటున్నారా?**
>
> ఈ రిపాజిటరీలో 50కి పైగా భాషల అనువాదాలు ఉన్నాయి, ఇవి డౌన్‌లోడ్ పరిమాణాన్ని గణనీయంగా పెంచుతాయి. అనువాదాలు లేకుండా క్లోన్ చేయడానికి, sparse checkout ఉపయోగించండి:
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
> దీంతో కోర్సును పూర్తి చేయడానికి అవసరమైనవన్నీ, చాలా వేగవంతమైన డౌన్‌లోడ్‌తో పొందుతారు.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 ఈరోజు azdలో కొత్తగా ఏముంది

> 📌 **Foundry GA నవీకరణ (2026-11-09):** ది **`microsoft.foundry` 1.0 బండిల్ సాధారణ లభ్యతకు వచ్చింది**, అని ప్రకటించారు [నవంబర్ 5, 2026న](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). ఉపయోగించండి **`azd >= 1.37.0`** మరియు దీన్ని ఇన్‌స్టాల్ చేయండి `azd ext install microsoft.foundry`. సెటప్, స్థానిక పరీక్ష, డిప్లాయ్‌మెంట్ కోసం [హోస్ట్ చేసిన ఏజెంట్ మార్గదర్శిని](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) అనుసరించండి. ఈ నవీకరణ ప్రత్యక్ష Azure డిప్లాయ్‌మెంట్‌పై కాకుండా ప్రచురించిన మార్గదర్శకాలపై ఆధారపడింది; బండిల్ GA కావడం వల్ల ప్రతి ఐచ్ఛిక ఫీచర్, ఎక్స్‌టెన్షన్ లేదా SDK సాధారణ లభ్యతకు వచ్చిందని అర్థం కాదు.

Azure Developer CLI, మద్దతు ఉన్న హోస్ట్‌లు, టెంప్లేట్‌లు, ఎక్స్‌టెన్షన్‌ల ద్వారా వెబ్ యాప్‌లు, APIలు, AI ఏజెంట్‌లతో సహా అనేక అప్లికేషన్ రకాలకు మద్దతు ఇస్తుంది.

దీని అర్థం మీకు ఏమిటంటే:

- **Foundry అభివృద్ధి కోసం GA బండిల్.** `microsoft.foundry` ఏజెంట్‌లు, ప్రాజెక్ట్‌లు, Agent Inspector సహా ఏడు ప్రధాన ఎక్స్‌టెన్షన్‌లను ఇన్‌స్టాల్ చేస్తుంది. ఏజెంట్ కోడ్, డిప్లాయ్‌మెంట్ సెట్టింగ్‌లు కలిసే ఉంటాయి `azure.yaml`.
- **ముందుగా స్థానికంగా పరీక్షించి, ఆపై మీ కోడ్‌ను డిప్లాయ్ చేయండి.** ఉపయోగించండి `azd ai agent init --deploy-mode code`, `azd provision`మరియు `azd ai agent run` స్థానిక అభ్యర్థనలు, ప్రతిస్పందనలను పరిశీలించడానికి. ఆ తర్వాత ఉపయోగించండి `azd deploy` స్థానిక కంటైనర్ బిల్డ్ లేకుండా Foundryలో రిమోట్ బిల్డ్ కోసం.
- **నాణ్యతను విడిగా కొలవండి.** ఇన్‌స్టాల్ చేయండి **`azure.ai.evaluations`** దీని కోసం `azd ai eval generate`, `init`మరియు `run start`; ఇది బండిల్‌లో చేర్చబడలేదు. సమీక్షించిన డేటాసెట్‌లు, రూబ్రిక్‌లను మీ కోడ్‌తో పాటు ఉంచండి. పాత ప్రాజెక్ట్‌ల కోసం [మూల్యాంకనం మరియు ఆప్టిమైజేషన్ మైగ్రేషన్ మార్గదర్శిని](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **CIలో కాన్ఫిగరేషన్‌ను మళ్లీ ఉపయోగించండి/CD.** విజయవంతమైన `azd up`తర్వాత, పైప్‌లైన్‌ను దీనితో కాన్ఫిగర్ చేయండి `azd pipeline config`. రన్నర్‌లో బండిల్‌ను ఇన్‌స్టాల్ చేసి, రూపొందించిన ఆథెంటికేషన్, ఎన్విరాన్‌మెంట్ సెట్టింగ్‌లను అలాగే ఉంచండి.
- **రోజువారీ పనులు మరింత సులభం.** ఇటీవలి విడుదలలు `azd init` ఇడెంపొటెంట్‌గా (మళ్లీ అమలు చేయడానికి సురక్షితంగా)చేశాయి; అలాగే `azd auth login` పాత టోకెన్‌లను స్వయంచాలకంగా తొలగించి, సులభమైన `azd tool` మొదటిసారి సెటప్ ప్రాంప్ట్‌ను జోడించాయి.
- **ప్రధాన వర్క్‌ఫ్లో మారలేదు.** మీరు టూడూ యాప్‌ను, మైక్రోసర్వీస్‌ను లేదా బహుళ-ఏజెంట్ AI పరిష్కారాన్ని డిప్లాయ్ చేసినా, ఆదేశాలు ఒకేలా ఉంటాయి.

> **Aspire వినియోగదారులకు గమనిక:** Microsoft ఇప్పుడు ఉత్పత్తిని కేవలం **Aspire** (గతంలో “.NET Aspire”)అని సూచిస్తోంది. azd యొక్క Aspire మద్దతులో మార్పు లేదు—పేరు మాత్రమే నవీకరించబడింది.

మీరు ఇంతకుముందు azd ఉపయోగించి ఉంటే, AI మద్దతు వేరే సాధనం లేదా అధునాతన కోర్సు కాదు—ఇది సహజమైన విస్తరణ. మీరు కొత్తగా ప్రారంభిస్తుంటే, ప్రతిదానికీ పనిచేసే ఒకే వర్క్‌ఫ్లోను నేర్చుకుంటారు.

---

## 🚀 Azure Developer CLI అంటే ఏమిటి (azd)?

**Azure Developer CLI (azd)** అనేది Azureకు అప్లికేషన్‌లను సులభంగా డిప్లాయ్ చేయడానికి ఉపయోగపడే, డెవలపర్‌లకు అనుకూలమైన కమాండ్-లైన్ సాధనం. డజన్ల కొద్దీ Azure వనరులను చేతితో సృష్టించి అనుసంధానించడానికి బదులుగా, ఒకే ఆదేశంతో పూర్తి అప్లికేషన్‌లను డిప్లాయ్ చేయవచ్చు.

### దీని అద్భుతం `azd up`

```bash
# This single command does everything:
# ✅ Creates all Azure resources  
# ✅ Configures networking and security
# ✅ Builds your application code
# ✅ Deploys to Azure
# ✅ Gives you a working URL
azd up
```

టెంప్లేట్ అప్లికేషన్, ఇన్‌ఫ్రాస్ట్రక్చర్ కాన్ఫిగరేషన్‌ను అందిస్తుంది. విజయవంతమైన డిప్లాయ్‌మెంట్‌కు ఇప్పటికీ మద్దతు ఉన్న సేవలు అవసరం/మోడల్‌లు, తగిన కోటా, అనుమతులు, సరైన ఇన్‌పుట్‌లు, డిప్లాయ్ చేసిన అప్లికేషన్ ధృవీకరణ. `azd up` ఒక టెంప్లేట్‌ను స్వయంచాలకంగా సురక్షితమైనదిగా, నియమాలకు అనుగుణమైనదిగా లేదా ప్రొడక్షన్‌కు సిద్ధమైనదిగా చేయదు.

---

## ❓ Azure Developer CLI, Azure CLIతో ఎలా భిన్నంగా ఉంటుంది?

ప్రారంభకులు ఎక్కువగా అడిగే ప్రశ్న ఇదే. సులభమైన సమాధానం:

| ఫీచర్ | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| **ఉద్దేశ్యం** | వ్యక్తిగత Azure వనరులను నిర్వహించడం | పూర్తి అప్లికేషన్‌లను డిప్లాయ్ చేయడం |
| **దృక్పథం** | ఇన్‌ఫ్రాస్ట్రక్చర్‌పై దృష్టి | అప్లికేషన్‌పై దృష్టి |
| **ఉదాహరణ** | `az webapp create --name myapp...` | `azd up` |
| **నేర్చుకునే వక్రరేఖ** | Azure సేవలను తెలుసుకోవాలి | మీ యాప్ గురించి తెలుసుకుంటే చాలు |
| **ఎవరికి అనుకూలం** | DevOps, ఇన్‌ఫ్రాస్ట్రక్చర్ | డెవలపర్‌లు, ప్రోటోటైపింగ్ |

### సులభమైన పోలిక

- **Azure CLI** ఇల్లు కట్టడానికి అవసరమైన అన్ని పనిముట్లు—సుత్తులు, రంపాలు, మేకులు—ఉన్నట్లే. ఏదైనా కట్టవచ్చు, కానీ నిర్మాణం గురించి మీకు తెలిసి ఉండాలి.
- **Azure Developer CLI** కాంట్రాక్టర్‌ను నియమించుకున్నట్లే—మీకు ఏమి కావాలో చెబితే, వారు నిర్మాణ పనిని చూసుకుంటారు.

### దేనిని ఎప్పుడు ఉపయోగించాలి

| సందర్భం | దీన్ని ఉపయోగించండి |
|----------|----------|
| “నా వెబ్ యాప్‌ను త్వరగా డిప్లాయ్ చేయాలి” | `azd up` |
| “ఒక స్టోరేజ్ ఖాతాను మాత్రమే సృష్టించాలి” | `az storage account create` |
| “పూర్తి AI అప్లికేషన్‌ను రూపొందిస్తున్నాను” | `azd init --template azure-search-openai-demo` |
| “ఒక నిర్దిష్ట Azure వనరులో సమస్యను డీబగ్ చేయాలి” | `az resource show` |
| “నా కాన్ఫిగర్ చేసిన ప్రొడక్షన్ ఎన్విరాన్‌మెంట్‌కు డిప్లాయ్ చేయాలి” | దీనికి ముందు కాన్ఫిగరేషన్, యాక్సెస్, ఖర్చు, ఆపరేషనల్ గేట్‌లను సమీక్షించండి `azd up --environment production` |

### ఇవి కలిసి పనిచేస్తాయి!

AZD, Azure CLIలకు వేర్వేరు ఆథెంటికేషన్, కాన్ఫిగరేషన్ ఉంటాయి. AZD కోసం ఉపయోగించండి `azd auth login` మరియు `az login` హుక్ లేదా డయాగ్నస్టిక్ ఆదేశానికి Azure CLI స్పష్టంగా అవసరమైనప్పుడు. రెండింటినీ ఉపయోగించవచ్చు:
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 Awesome AZDలో టెంప్లేట్‌లను కనుగొనండి

మొదటి నుంచి ప్రారంభించకండి! **Awesome AZD** డిప్లాయ్ చేయడానికి సిద్ధంగా ఉన్న టెంప్లేట్‌ల కమ్యూనిటీ సేకరణ:

| వనరు | వివరణ |
|----------|-------------|
| 🔗 [**Awesome AZD గ్యాలరీ**](https://azure.github.io/awesome-azd/) | ఒక క్లిక్‌తో డిప్లాయ్ చేయగల 200కి పైగా టెంప్లేట్‌లను చూడండి |
| 🔗 [**టెంప్లేట్ సమర్పించండి**](https://github.com/Azure/awesome-azd/issues) | మీ టెంప్లేట్‌ను కమ్యూనిటీకి అందించండి |
| 🔗 [**GitHub రిపాజిటరీ**](https://github.com/Azure/awesome-azd) | మూలాన్ని పరిశీలించి, స్టార్ ఇవ్వండి |

### Awesome AZDలోని ప్రసిద్ధ AI టెంప్లేట్‌లు

ప్రతి టెంప్లేట్‌ను దాని స్వంత ఖాళీ డైరెక్టరీలో ఎంచుకోండి; దిగువ ఆదేశాలు ప్రత్యామ్నాయాలు. చివరలోని `.` ఆ డైరెక్టరీని ప్రారంభిస్తుంది.

```bash
# RAG Chat with Microsoft Foundry Models + AI Search
azd init --template azure-search-openai-demo .

# Quick AI Chat Application
azd init --template openai-chat-app-quickstart .

# AI Agents with Foundry Agents
azd init --template get-started-with-ai-agents .
```

---

## 🎯 3 దశల్లో ప్రారంభించండి

ప్రారంభించే ముందు, మీరు డిప్లాయ్ చేయాలనుకుంటున్న టెంప్లేట్‌కు మీ మెషీన్ సిద్ధంగా ఉందో లేదో చూసుకోండి:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

అవసరమైన తనిఖీల్లో ఏదైనా విఫలమైతే, ముందుగా దాన్ని సరిచేసి, ఆపై త్వరిత ప్రారంభాన్ని కొనసాగించండి.

### దశ 1: AZDను ఇన్‌స్టాల్ చేయండి (2 నిమిషాలు)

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

### దశ 2: AZD కోసం ఆథెంటికేట్ చేయండి

```bash
# Optional if you plan to use Azure CLI commands directly in this course
az login

# Required for AZD workflows
azd auth login
```

మీకు ఏది అవసరమో తెలియకపోతే, పూర్తి సెటప్ విధానాన్ని అనుసరించండి [ఇన్‌స్టాలేషన్ మరియు సెటప్](docs/chapter-01-foundation/installation.md#authentication-setup).

### దశ 3: మీ మొదటి యాప్‌ను డిప్లాయ్ చేయండి

```bash
# Initialize from a template
azd init --template todo-nodejs-mongo .

# Deploy to Azure (creates everything!)
azd up
```

**🎉 అంతే!** ఇప్పుడు మీ యాప్ Azureలో ప్రత్యక్షంగా ఉంది.

### శుభ్రపరచండి (మర్చిపోవద్దు!)

```bash
# Remove all resources when done experimenting
azd down --force --purge
```

---

## 📚 ఈ కోర్సును ఎలా ఉపయోగించాలి

ఈ కోర్సు రూపొందించబడింది **క్రమంగా నేర్చుకోవడం కోసం** —మీకు సౌకర్యంగా ఉన్న చోట ప్రారంభించి, క్రమంగా ముందుకు సాగండి:

| మీ అనుభవం | ఇక్కడ ప్రారంభించండి |
|-----------------|------------|
| **Azureకు పూర్తిగా కొత్తవారు** | [అధ్యాయం 1: పునాది](#-chapter-1-foundation--quick-start) |
| **Azure తెలుసు, AZD కొత్త** | [అధ్యాయం 1: పునాది](#-chapter-1-foundation--quick-start) |
| **AI యాప్‌లను డిప్లాయ్ చేయాలనుకుంటున్నారు** | [అధ్యాయం 2: AI-మొదటి అభివృద్ధి](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| **ప్రాయోగికంగా నేర్చుకోవాలనుకుంటున్నారు** | [🎓 ఇంటరాక్టివ్ వర్క్‌షాప్](workshop/README.md) - 3-4 గంటల మార్గదర్శక ల్యాబ్ |
| **ప్రొడక్షన్ విధానాలు కావాలి** | [అధ్యాయం 8: ప్రొడక్షన్ మరియు ఎంటర్‌ప్రైజ్](#-chapter-8-production--enterprise-patterns) |

### త్వరిత సెటప్

1. **ఈ రిపాజిటరీని ఫోర్క్ చేయండి**: [![GitHub ఫోర్క్‌లు](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. **క్లోన్ చేయండి**: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. **సహాయం పొందండి**: [Azure Discord కమ్యూనిటీ](https://discord.com/invite/ByRwuEEgH4)

> **స్థానికంగా క్లోన్ చేయాలనుకుంటున్నారా??**

> ఈ రిపాజిటరీలో 50కిపైగా భాషా అనువాదాలు ఉన్నాయి, వీటివల్ల డౌన్‌లోడ్ పరిమాణం గణనీయంగా పెరుగుతుంది. అనువాదాలు లేకుండా క్లోన్ చేయడానికి, sparse checkout ఉపయోగించండి:
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> ఇది చాలా వేగంగా డౌన్‌లోడ్ చేసుకుని కోర్సు పూర్తి చేయడానికి అవసరమైన ప్రతిదాన్ని మీకు అందిస్తుంది.


## కోర్సు అవలోకనం

Azure Developer CLIలో ప్రావీణ్యం సాధించండి (azd) క్రమంగా నేర్చుకునేలా రూపొందించిన అధ్యాయాల ద్వారా. **Microsoft Foundry ఇంటిగ్రేషన్‌తో AI అప్లికేషన్‌ల డిప్లాయ్‌మెంట్‌పై ప్రత్యేక దృష్టి.**

### ఆధునిక డెవలపర్‌లకు ఈ కోర్సు ఎందుకు అవసరం

AI వర్క్‌లోడ్‌లను డిప్లాయ్ చేసే డెవలపర్‌లకు సాధారణంగా ఈ అంశాలపై మార్గదర్శకం అవసరం:
- సంక్లిష్టమైన బహుళ-సేవల AI ఆర్కిటెక్చర్‌లు
- ప్రొడక్షన్ AI డిప్లాయ్‌మెంట్‌లో ఉత్తమ పద్ధతులు  
- Azure AI సేవల ఇంటిగ్రేషన్ మరియు కాన్ఫిగరేషన్
- AI వర్క్‌లోడ్‌లకు ఖర్చు ఆప్టిమైజేషన్
- AI-నిర్దిష్ట డిప్లాయ్‌మెంట్ సమస్యల పరిష్కారం

### నేర్చుకునే లక్ష్యాలు

ఈ క్రమబద్ధమైన కోర్సును పూర్తి చేయడం ద్వారా, మీరు:
- **AZD ప్రాథమిక అంశాల్లో ప్రావీణ్యం సాధిస్తారు**: ముఖ్య భావనలు, ఇన్‌స్టాలేషన్ మరియు కాన్ఫిగరేషన్
- **AI అప్లికేషన్‌లను డిప్లాయ్ చేస్తారు**: Microsoft Foundry సేవలతో AZDని ఉపయోగిస్తారు
- **Infrastructure as Code అమలు చేస్తారు**: Bicep టెంప్లేట్‌లతో Azure వనరులను నిర్వహిస్తారు
- **డిప్లాయ్‌మెంట్ సమస్యలను పరిష్కరిస్తారు**: సాధారణ సమస్యలను పరిష్కరించి, లోపాలను డీబగ్ చేస్తారు
- **ప్రొడక్షన్ కోసం ఆప్టిమైజ్ చేస్తారు**: భద్రత, స్కేలింగ్, పర్యవేక్షణ మరియు ఖర్చు నిర్వహణ
- **బహుళ-ఏజెంట్ పరిష్కారాలను రూపొందిస్తారు**: సంక్లిష్టమైన AI ఆర్కిటెక్చర్‌లను డిప్లాయ్ చేస్తారు

## ప్రారంభించే ముందు: ఖాతాలు, యాక్సెస్ మరియు ముందస్తు అంచనాలు

అధ్యాయం 1 ప్రారంభించే ముందు, కింది ఏర్పాట్లు ఉన్నాయని నిర్ధారించుకోండి. ఈ గైడ్‌లోని తర్వాతి ఇన్‌స్టాలేషన్ దశలు, ఈ ప్రాథమిక ఏర్పాట్లు ఇప్పటికే పూర్తయ్యాయని భావిస్తాయి.

- **Azure సబ్‌స్క్రిప్షన్**: మీరు పని కోసం ఉపయోగించే సబ్‌స్క్రిప్షన్‌ను లేదా మీ స్వంత ఖాతాను ఉపయోగించవచ్చు, లేదా ప్రారంభించడానికి [ఉచిత ట్రయల్‌ను](https://aka.ms/azurefreetrial) సృష్టించవచ్చు.
- **Azure వనరులను సృష్టించే అనుమతి**: చాలా అభ్యాసాల కోసం, లక్ష్య సబ్‌స్క్రిప్షన్ లేదా రిసోర్స్ గ్రూప్‌పై కనీసం **Contributor** యాక్సెస్ ఉండాలి. కొన్ని అధ్యాయాలు మీరు రిసోర్స్ గ్రూప్‌లు, నిర్వహిత గుర్తింపులు మరియు RBAC అసైన్‌మెంట్‌లను సృష్టించగలరని కూడా భావిస్తాయి.
- [**GitHub ఖాతా**](https://github.com): రిపాజిటరీని ఫోర్క్ చేయడానికి, మీ మార్పులను ట్రాక్ చేయడానికి, వర్క్‌షాప్ కోసం GitHub Codespaces ఉపయోగించడానికి ఇది ఉపయోగపడుతుంది.
- **టెంప్లేట్ రన్‌టైమ్‌కు అవసరమైనవి**: కొన్ని టెంప్లేట్‌లకు Node.js, Python, Java లేదా Docker వంటి స్థానిక టూల్స్ అవసరం. ప్రారంభించే ముందు సెటప్ వాలిడేటర్‌ను అమలు చేయండి; అప్పుడు అవసరమైన టూల్స్ లేవని ముందుగానే గుర్తించవచ్చు.
- **టెర్మినల్‌ను ప్రాథమికంగా ఉపయోగించగలగడం**: మీరు నిపుణులై ఉండాల్సిన అవసరం లేదు, కానీ ఈ తరహా కమాండ్‌లను అమలు చేయడంలో మీకు సౌకర్యంగా ఉండాలి `git clone`, `azd auth login`, మరియు `azd up`.

> **ఎంటర్‌ప్రైజ్ సబ్‌స్క్రిప్షన్‌లో పని చేయడం?**
> మీ Azure వాతావరణాన్ని అడ్మినిస్ట్రేటర్ నిర్వహిస్తుంటే, మీరు ఉపయోగించాలనుకుంటున్న సబ్‌స్క్రిప్షన్ లేదా రిసోర్స్ గ్రూప్‌లో వనరులను డిప్లాయ్ చేయగలరని ముందుగానే నిర్ధారించుకోండి. వీలుకాకపోతే, ప్రారంభించే ముందు శాండ్‌బాక్స్ సబ్‌స్క్రిప్షన్ లేదా Contributor యాక్సెస్ కోరండి.

> **Azureకు కొత్తవారా??**
> మీ స్వంత Azure ట్రయల్ లేదా చెల్లించినంతకే చెల్లించే సబ్‌స్క్రిప్షన్‌తో https://aka.ms/azurefreetrial ప్రారంభించండి; అప్పుడు టెనెంట్-స్థాయి అనుమతుల కోసం వేచి ఉండకుండా అభ్యాసాలను మొదటి నుంచి చివరి వరకు పూర్తి చేయవచ్చు.

## 🗺️ కోర్సు మ్యాప్: అధ్యాయం వారీగా త్వరిత నావిగేషన్

ప్రతి అధ్యాయంలో నేర్చుకునే లక్ష్యాలు, త్వరిత ప్రారంభాలు మరియు అభ్యాసాలతో కూడిన ప్రత్యేక README ఉంటుంది:

| అధ్యాయం | విషయం | పాఠాలు | వ్యవధి | సంక్లిష్టత |
|---------|-------|---------|----------|------------|
| **[అధ్యాయం 1: పునాదులు](docs/chapter-01-foundation/README.md)** | ప్రారంభించడం | [AZD ప్రాథమికాలు](docs/chapter-01-foundation/azd-basics.md) &#124; [ఇన్‌స్టాలేషన్](docs/chapter-01-foundation/installation.md) &#124; [మొదటి ప్రాజెక్ట్](docs/chapter-01-foundation/first-project.md) | 30-45 నిమిషాలు | ⭐ |
| **[అధ్యాయం 2: AI అభివృద్ధి](docs/chapter-02-ai-development/README.md)** | AI-ప్రాధాన్య యాప్‌లు | [Foundry ఇంటిగ్రేషన్](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [AI ఏజెంట్లు](docs/chapter-02-ai-development/agents.md) &#124; [మోడల్ డిప్లాయ్‌మెంట్](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [వర్క్‌షాప్](docs/chapter-02-ai-development/ai-workshop-lab.md) | 1-2 గంటలు | ⭐⭐ |
| **[అధ్యాయం 3: కాన్ఫిగరేషన్](docs/chapter-03-configuration/README.md)** | ప్రామాణీకరణ మరియు భద్రత | [కాన్ఫిగరేషన్](docs/chapter-03-configuration/configuration.md) &#124; [ప్రామాణీకరణ మరియు భద్రత](docs/chapter-03-configuration/authsecurity.md) | 45-60 నిమిషాలు | ⭐⭐ |
| **[అధ్యాయం 4: ఇన్‌ఫ్రాస్ట్రక్చర్](docs/chapter-04-infrastructure/README.md)** | IaC మరియు డిప్లాయ్‌మెంట్ | [డిప్లాయ్‌మెంట్ గైడ్](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [ప్రొవిజనింగ్](docs/chapter-04-infrastructure/provisioning.md) | 1-1.5 గంటలు | ⭐⭐⭐ |
| **[అధ్యాయం 5: బహుళ-ఏజెంట్](docs/chapter-05-multi-agent/README.md)** | AI ఏజెంట్ పరిష్కారాలు | [రిటైల్ సందర్భం](examples/retail-scenario.md) &#124; [సమన్వయ నమూనాలు](docs/chapter-06-pre-deployment/coordination-patterns.md) | 2-3 గంటలు | ⭐⭐⭐⭐ |
| **[అధ్యాయం 6: డిప్లాయ్‌మెంట్‌కు ముందు](docs/chapter-06-pre-deployment/README.md)** | ప్రణాళిక మరియు ధ్రువీకరణ | [ప్రీ-ఫ్లైట్ తనిఖీలు](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [సామర్థ్య ప్రణాళిక](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [SKU ఎంపిక](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [App Insights](docs/chapter-06-pre-deployment/application-insights.md) | 1 గంట | ⭐⭐ |
| **[అధ్యాయం 7: సమస్యల పరిష్కారం](docs/chapter-07-troubleshooting/README.md)** | డీబగ్ చేసి పరిష్కరించండి | [సాధారణ సమస్యలు](docs/chapter-07-troubleshooting/common-issues.md) &#124; [డీబగ్గింగ్](docs/chapter-07-troubleshooting/debugging.md) &#124; [AI సమస్యలు](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | 1-1.5 గంటలు | ⭐⭐ |
| **[అధ్యాయం 8: ప్రొడక్షన్](docs/chapter-08-production/README.md)** | ఎంటర్‌ప్రైజ్ నమూనాలు | [ప్రొడక్షన్ పద్ధతులు](docs/chapter-08-production/production-ai-practices.md) | 2-3 గంటలు | ⭐⭐⭐⭐ |
| **[🎓 వర్క్‌షాప్](workshop/README.md)** | ప్రయోగాత్మక ల్యాబ్ | [పరిచయం](workshop/docs/instructions/0-Introduction.md) &#124; [ఎంపిక](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [ధ్రువీకరణ](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [విశ్లేషణ](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [కాన్ఫిగరేషన్](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [అనుకూలీకరణ](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [తొలగింపు](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [ముగింపు](workshop/docs/instructions/7-Wrap-up.md) | 3-4 గంటలు | ⭐⭐ |

**కోర్సు మొత్తం వ్యవధి:** ~10-14 గంటలు | **నైపుణ్య పురోగతి:** ప్రారంభ స్థాయి → ప్రొడక్షన్‌కు సిద్ధం

---

## 📚 అభ్యాస అధ్యాయాలు

*మీ అనుభవ స్థాయి మరియు లక్ష్యాల ఆధారంగా అభ్యాస మార్గాన్ని ఎంచుకోండి*

### 🚀 అధ్యాయం 1: పునాదులు మరియు త్వరిత ప్రారంభం
**ముందస్తు అవసరాలు**: Azure సబ్‌స్క్రిప్షన్, కమాండ్ లైన్‌పై ప్రాథమిక పరిజ్ఞానం  
**వ్యవధి**: 30-45 నిమిషాలు  
**సంక్లిష్టత**: ⭐

#### మీరు ఏమి నేర్చుకుంటారు
- Azure Developer CLI ప్రాథమికాలను అర్థం చేసుకోవడం
- మీ ప్లాట్‌ఫారమ్‌లో AZDని ఇన్‌స్టాల్ చేయడం
- మీ మొదటి విజయవంతమైన డిప్లాయ్‌మెంట్

#### అభ్యాస వనరులు
- **🎯 ఇక్కడ ప్రారంభించండి**: [Azure Developer CLI అంటే ఏమిటి?](#-what-is-azure-developer-cli-azd)
- **📖 సిద్ధాంతం**: [AZD ప్రాథమికాలు](docs/chapter-01-foundation/azd-basics.md) - ప్రధాన భావనలు మరియు పరిభాష
- **⚙️ సెటప్**: [ఇన్‌స్టాలేషన్ మరియు సెటప్](docs/chapter-01-foundation/installation.md) - ప్లాట్‌ఫారమ్-నిర్దిష్ట గైడ్‌లు
- **🛠️ చేతితో చేసే అభ్యాసం**: [మీ మొదటి ప్రాజెక్ట్](docs/chapter-01-foundation/first-project.md) - దశలవారీ ట్యుటోరియల్
- **📋 త్వరిత సూచిక**: [కమాండ్ చీట్ షీట్](resources/cheat-sheet.md)

#### ప్రయోగాత్మక అభ్యాసాలు
```bash
# Quick installation check
azd version

# Deploy your first application
azd init --template todo-nodejs-mongo .
azd up
```

**💡 అధ్యాయం ముగింపు ఫలితం**: AZD ఉపయోగించి ఒక సరళమైన వెబ్ అప్లికేషన్‌ను Azureకు విజయవంతంగా డిప్లాయ్ చేయడం

**✅ విజయ ధ్రువీకరణ:**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd init --template todo-nodejs-mongo  # Initializes project
azd up                  # Deploys to Azure
azd show                # Displays running app URL
# Application opens in browser and works
azd down --force --purge  # Cleans up resources
```

**📊 పట్టే సమయం:** 30-45 నిమిషాలు  
**📈 తర్వాతి నైపుణ్య స్థాయి:** ప్రాథమిక అప్లికేషన్‌లను స్వతంత్రంగా డిప్లాయ్ చేయగలరు

---

### 🤖 అధ్యాయం 2: AI-ప్రాధాన్య అభివృద్ధి (AI డెవలపర్‌లకు సిఫార్సు చేయబడింది)
**ముందస్తు అవసరాలు**: అధ్యాయం 1 పూర్తి చేసి ఉండాలి  
**వ్యవధి**: 1-2 గంటలు  
**సంక్లిష్టత**: ⭐⭐

#### మీరు ఏమి నేర్చుకుంటారు
- AZDతో Microsoft Foundry ఇంటిగ్రేషన్
- AI ఆధారిత అప్లికేషన్‌లను డిప్లాయ్ చేయడం
- AI సేవల కాన్ఫిగరేషన్‌లను అర్థం చేసుకోవడం

#### అభ్యాస వనరులు
- **🎯 ఇక్కడ ప్రారంభించండి**: [Microsoft Foundry ఇంటిగ్రేషన్](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 AI ఏజెంట్లు**: [AI ఏజెంట్ల గైడ్](docs/chapter-02-ai-development/agents.md) - AZDతో తెలివైన ఏజెంట్‌లను డిప్లాయ్ చేయండి
- **📖 నమూనాలు**: [AI మోడల్ డిప్లాయ్‌మెంట్](docs/chapter-02-ai-development/ai-model-deployment.md) - AI మోడళ్లను డిప్లాయ్ చేసి నిర్వహించండి
- **🛠️ వర్క్‌షాప్**: [AI వర్క్‌షాప్ ల్యాబ్](docs/chapter-02-ai-development/ai-workshop-lab.md) - మీ AI పరిష్కారాలను AZDకు సిద్ధం చేయండి
- **🎥 ఇంటరాక్టివ్ గైడ్**: [వర్క్‌షాప్ మెటీరియల్‌లు](workshop/README.md) - MkDocsతో బ్రౌజర్ ఆధారిత అభ్యాసం * DevContainer వాతావరణం
- **📋 టెంప్లేట్‌లు**: [Microsoft Foundry టెంప్లేట్‌లు](#featured-microsoft-foundry-templates)
- **📝 ఉదాహరణలు**: [AZD డిప్లాయ్‌మెంట్ ఉదాహరణలు](examples/README.md)

#### ప్రయోగాత్మక అభ్యాసాలు
```bash
# Deploy your first AI application
azd init --template azure-search-openai-demo .
azd up

# Try additional AI templates
azd init --template openai-chat-app-quickstart .
azd init --template agent-openai-python-prompty .
```

**💡 అధ్యాయం ముగింపు ఫలితం**: RAG సామర్థ్యాలతో AI ఆధారిత చాట్ అప్లికేషన్‌ను డిప్లాయ్ చేసి కాన్ఫిగర్ చేయడం

**✅ విజయ ధ్రువీకరణ:**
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

**📊 పట్టే సమయం:** 1-2 గంటలు  
**📈 తర్వాతి నైపుణ్య స్థాయి:** AI అభ్యాస అప్లికేషన్‌లను డిప్లాయ్ చేయగలరు, అలాగే ప్రొడక్షన్‌కు సిద్ధం కావడానికి కావలసిన అదనపు అవసరాలను గుర్తించగలరు
**💰 ఖర్చులపై అవగాహన:** అర్థం చేసుకోండి $80-150/నెలవారీ అభివృద్ధి ఖర్చులు, $300-3500/నెలవారీ ప్రొడక్షన్ ఖర్చులు

#### 💰 AI డిప్లాయ్‌మెంట్‌ల ఖర్చు అంశాలు

**అభివృద్ధి వాతావరణం (అంచనా $80-150/నెల):**
- Microsoft Foundry మోడళ్లు (ఉపయోగించిన మేరకు చెల్లింపు): $0-50/నెల (టోకెన్ వినియోగంపై ఆధారపడి)
- AI Search (ప్రాథమిక శ్రేణి): $75/నెల
- Container Apps (వినియోగం): $0-20/నెల
- స్టోరేజ్ (స్టాండర్డ్): $1-5/నెల

**ప్రొడక్షన్ వాతావరణం (అంచనా $300-3,500+/నెల):**
- Microsoft Foundry మోడళ్లు (స్థిరమైన పనితీరు కోసం PTU): $3,000+/నెల లేదా అధిక వినియోగానికి వినియోగించిన మేరకు చెల్లింపు
- AI Search (స్టాండర్డ్ శ్రేణి): $250/నెల
- Container Apps (డెడికేటెడ్): $50-100/నెల
- Application Insights: $5-50/నెల
- స్టోరేజ్ (ప్రీమియం): $10-50/నెల

**💡 ఖర్చు ఆప్టిమైజేషన్ చిట్కాలు:**
- మోడల్ ఇన్‌ఫరెన్స్ ధరలు, మీ ఖాతాకు వర్తించే క్రెడిట్‌లను తనిఖీ చేయండి; Azure OpenAIలో అందరికీ వర్తించే నెలకు 50,000 టోకెన్‌ల ఉచిత పరిమితి లేదు
- వనరులు ఇక అవసరం లేనప్పుడు, ఎంచుకున్న వాతావరణాన్ని పరిశీలించిన తర్వాత తొలగించడానికి `azd down` అమలు చేయండి
- వినియోగ ఆధారిత బిల్లింగ్‌తో ప్రారంభించి, ప్రొడక్షన్ కోసం మాత్రమే PTUకు అప్‌గ్రేడ్ చేయండి
- ప్రణాళికలోని ఇన్‌ఫ్రాస్ట్రక్చర్‌ను పరిశీలించడానికి `azd provision --preview` ఉపయోగించండి; ఆపై Azure Pricing Calculatorతో ఫలిత వనరుల ధరను లెక్కించండి
- ఆటో-స్కేలింగ్‌ను ప్రారంభించండి: నిజంగా వినియోగించిన దానికే చెల్లించండి

**ఖర్చుల పర్యవేక్షణ:**
```bash
# Inspect planned resources (this does not calculate prices)
azd provision --preview

# Monitor actual costs in Azure Portal
az consumption budget list --resource-group <your-rg>
```

---

### ⚙️ అధ్యాయం 3: కాన్ఫిగరేషన్ మరియు ప్రామాణీకరణ
**ముందస్తు అవసరాలు**: అధ్యాయం 1 పూర్తి చేసి ఉండాలి  
**వ్యవధి**: 45-60 నిమిషాలు  
**సంక్లిష్టత**: ⭐⭐

#### మీరు ఏమి నేర్చుకుంటారు
- వాతావరణ కాన్ఫిగరేషన్ మరియు నిర్వహణ
- ప్రామాణీకరణ మరియు భద్రతకు సంబంధించిన ఉత్తమ పద్ధతులు
- వనరుల పేర్లు మరియు వ్యవస్థీకరణ

#### అభ్యాస వనరులు
- **📖 కాన్ఫిగరేషన్**: [కాన్ఫిగరేషన్ గైడ్](docs/chapter-03-configuration/configuration.md) - వాతావరణ సెటప్
- **🔐 భద్రత**: [ప్రామాణీకరణ నమూనాలు మరియు నిర్వహిత గుర్తింపు](docs/chapter-03-configuration/authsecurity.md) - ప్రామాణీకరణ నమూనాలు
- **📝 ఉదాహరణలు**: [డేటాబేస్ యాప్ ఉదాహరణ](examples/database-app/README.md) - AZD డేటాబేస్ ఉదాహరణలు

#### ప్రయోగాత్మక అభ్యాసాలు
- బహుళ వాతావరణాలను కాన్ఫిగర్ చేయడం (dev, staging, prod)
- నిర్వహిత గుర్తింపు ప్రామాణీకరణను సెటప్ చేయడం
- వాతావరణ-నిర్దిష్ట కాన్ఫిగరేషన్‌లను అమలు చేయడం

**💡 అధ్యాయం ముగింపు ఫలితం**: సరైన ప్రామాణీకరణ మరియు భద్రతతో బహుళ వాతావరణాలను నిర్వహించడం

---

### 🏗️ అధ్యాయం 4: Infrastructure as Code మరియు డిప్లాయ్‌మెంట్
**ముందస్తు అవసరాలు**: అధ్యాయాలు 1-3 పూర్తి చేసి ఉండాలి  
**వ్యవధి**: 1-1.5 గంటలు  
**సంక్లిష్టత**: ⭐⭐⭐

#### మీరు ఏమి నేర్చుకుంటారు
- అధునాతన డిప్లాయ్‌మెంట్ నమూనాలు
- Bicepతో Infrastructure as Code
- వనరుల ప్రొవిజనింగ్ వ్యూహాలు

#### అభ్యాస వనరులు
- **📖 డిప్లాయ్‌మెంట్**: [డిప్లాయ్‌మెంట్ గైడ్](docs/chapter-04-infrastructure/deployment-guide.md) - పూర్తి వర్క్‌ఫ్లోలు
- **🏗️ ప్రొవిజనింగ్**: [వనరుల ప్రొవిజనింగ్](docs/chapter-04-infrastructure/provisioning.md) - Azure వనరుల నిర్వహణ
- **📝 ఉదాహరణలు**: [Container App ఉదాహరణ](../../examples/container-app) - కంటైనర్ ఆధారిత డిప్లాయ్‌మెంట్‌లు

#### ప్రయోగాత్మక అభ్యాసాలు
- కస్టమ్ Bicep టెంప్లేట్‌లను రూపొందించడం
- బహుళ-సేవల అప్లికేషన్‌లను డిప్లాయ్ చేయడం
- బ్లూ-గ్రీన్ డిప్లాయ్‌మెంట్ వ్యూహాలను అమలు చేయడం

**💡 అధ్యాయం ముగింపు ఫలితం**: కస్టమ్ ఇన్‌ఫ్రాస్ట్రక్చర్ టెంప్లేట్‌లను ఉపయోగించి సంక్లిష్టమైన బహుళ-సేవల అప్లికేషన్‌లను డిప్లాయ్ చేయడం

---

### 🎯 అధ్యాయం 5: బహుళ-ఏజెంట్ AI పరిష్కారాలు (అధునాతన)
**ముందస్తు అవసరాలు**: అధ్యాయాలు 1-2 పూర్తి చేసి ఉండాలి  
**వ్యవధి**: 2-3 గంటలు  
**సంక్లిష్టత**: ⭐⭐⭐⭐

#### మీరు ఏమి నేర్చుకుంటారు
- బహుళ-ఏజెంట్ ఆర్కిటెక్చర్ నమూనాలు
- ఏజెంట్‌ల ఆర్కెస్ట్రేషన్ మరియు సమన్వయం
- ప్రొడక్షన్‌కు సిద్ధమైన AI డిప్లాయ్‌మెంట్‌లు

#### అభ్యాస వనరులు
- **🤖 ప్రత్యేక డిజైన్**: [రిటైల్ మల్టీ-ఏజెంట్ సొల్యూషన్](examples/retail-scenario.md) - పూర్తి అప్లికేషన్ కాదు; ఆర్కిటెక్చర్ బ్లూప్రింట్
- **🛠ARM టెంప్లేట్లు**: [ARM టెంప్లేట్ ప్యాకేజీ](../../examples/retail-multiagent-arm-template) - ఇన్‌ఫ్రాస్ట్రక్చర్ ప్రాథమిక నిర్మాణం; ముందస్తు అవసరాలు, లేని అప్లికేషన్ భాగాలను సమీక్షించండి
- **📖 ఆర్కిటెక్చర్**: [మల్టీ-ఏజెంట్ సమన్వయ నమూనాలు](docs/chapter-06-pre-deployment/coordination-patterns.md) - నమూనాలు

#### ప్రాయోగిక వ్యాయామాలు
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 అధ్యాయం ఫలితం**: మల్టీ-ఏజెంట్ రూపకల్పనను అర్థం చేసుకుని, ఇన్‌ఫ్రాస్ట్రక్చర్ ప్రాథమిక నిర్మాణానికి మించి అవసరమైన అమలు, ధృవీకరణ, నిర్వహణ పనులను గుర్తించండి

---

### 🔍 అధ్యాయం 6: అమలుకు ముందు ధృవీకరణ మరియు ప్రణాళిక
**ముందస్తు అవసరాలు**: అధ్యాయం 4 పూర్తి చేసి ఉండాలి  
**వ్యవధి**: 1 గంట  
**క్లిష్టత**: ⭐⭐

#### మీరు నేర్చుకునేవి
- సామర్థ్య ప్రణాళిక మరియు వనరుల ధృవీకరణ
- SKU ఎంపిక వ్యూహాలు
- అమలుకు ముందస్తు తనిఖీలు మరియు ఆటోమేషన్

#### అభ్యాస వనరులు
- **📊 ప్రణాళిక**: [సామర్థ్య ప్రణాళిక](docs/chapter-06-pre-deployment/capacity-planning.md) - వనరుల ధృవీకరణ
- **💰 ఎంపిక**: [SKU ఎంపిక](docs/chapter-06-pre-deployment/sku-selection.md) - ఖర్చు-సమర్థమైన ఎంపికలు
- **✅ ధృవీకరణ**: [అమలుకు ముందస్తు తనిఖీలు](docs/chapter-06-pre-deployment/preflight-checks.md) - ఆటోమేటెడ్ స్క్రిప్ట్‌లు

#### ప్రాయోగిక వ్యాయామాలు
- సామర్థ్య ధృవీకరణ స్క్రిప్ట్‌లను అమలు చేయండి
- ఖర్చు తగ్గేలా SKU ఎంపికలను మెరుగుపరచండి
- అమలుకు ముందు ఆటోమేటెడ్ తనిఖీలను అమలు చేయండి

**💡 అధ్యాయం ఫలితం**: అమలుకు ముందు డిప్లాయ్‌మెంట్‌లను ధృవీకరించి, మెరుగుపరచండి

---

### 🚨 అధ్యాయం 7: సమస్య పరిష్కారం మరియు డీబగ్గింగ్
**ముందస్తు అవసరాలు**: ఏదైనా డిప్లాయ్‌మెంట్ అధ్యాయం పూర్తి చేసి ఉండాలి  
**వ్యవధి**: 1–1.5 గంటలు  
**క్లిష్టత**: ⭐⭐

#### మీరు నేర్చుకునేవి
- క్రమబద్ధమైన డీబగ్గింగ్ విధానాలు
- సాధారణ సమస్యలు మరియు పరిష్కారాలు
- AI-నిర్దిష్ట సమస్యల పరిష్కారం

#### అభ్యాస వనరులు
- **🔧 సాధారణ సమస్యలు**: [సాధారణ సమస్యలు](docs/chapter-07-troubleshooting/common-issues.md) - తరచుగా అడిగే ప్రశ్నలు మరియు పరిష్కారాలు
- **🕵డీబగ్గింగ్**: [డీబగ్గింగ్ మార్గదర్శిని](docs/chapter-07-troubleshooting/debugging.md) - దశలవారీ వ్యూహాలు
- **🤖 AI సమస్యలు**: [AI-నిర్దిష్ట సమస్యల పరిష్కారం](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - AI సేవల సమస్యలు

#### ప్రాయోగిక వ్యాయామాలు
- డిప్లాయ్‌మెంట్ వైఫల్యాలను నిర్ధారించండి
- ప్రామాణీకరణ సమస్యలను పరిష్కరించండి
- AI సేవల కనెక్టివిటీని డీబగ్ చేయండి

**💡 అధ్యాయం ఫలితం**: సాధారణ డిప్లాయ్‌మెంట్ సమస్యలను స్వతంత్రంగా నిర్ధారించి పరిష్కరించండి

---

### 🏢 అధ్యాయం 8: ప్రొడక్షన్ మరియు ఎంటర్‌ప్రైజ్ నమూనాలు
**ముందస్తు అవసరాలు**: అధ్యాయాలు 1–4 పూర్తి చేసి ఉండాలి  
**వ్యవధి**: 2–3 గంటలు  
**క్లిష్టత**: ⭐⭐⭐⭐

#### మీరు నేర్చుకునేవి
- ప్రొడక్షన్ డిప్లాయ్‌మెంట్ వ్యూహాలు
- ఎంటర్‌ప్రైజ్ భద్రతా నమూనాలు
- పర్యవేక్షణ మరియు ఖర్చు మెరుగుదల

#### అభ్యాస వనరులు
- **🏭 ప్రొడక్షన్**: [ప్రొడక్షన్ AI ఉత్తమ పద్ధతులు](docs/chapter-08-production/production-ai-practices.md) - ఎంటర్‌ప్రైజ్ నమూనాలు
- **📝 ఉదాహరణలు**: [మైక్రోసర్వీసెస్ ఉదాహరణ](../../examples/microservices) - సంక్లిష్ట ఆర్కిటెక్చర్‌లు
- **📊 పర్యవేక్షణ**: [Application Insights ఇంటిగ్రేషన్](docs/chapter-06-pre-deployment/application-insights.md) - పర్యవేక్షణ

#### ప్రాయోగిక వ్యాయామాలు
- ఎంటర్‌ప్రైజ్ భద్రతా నమూనాలను అమలు చేయండి
- సమగ్ర పర్యవేక్షణను ఏర్పాటు చేయండి
- సరైన పాలనతో ప్రొడక్షన్‌కు డిప్లాయ్ చేయండి

**💡 అధ్యాయం ఫలితం**: పూర్తి ప్రొడక్షన్ సామర్థ్యాలతో ఎంటర్‌ప్రైజ్‌కు సిద్ధమైన అప్లికేషన్‌లను డిప్లాయ్ చేయండి

---

## 🎓 వర్క్‌షాప్ అవలోకనం: ప్రాయోగిక అభ్యాస అనుభవం

> **⚠వర్క్‌షాప్ స్థితి: అభివృద్ధి కొనసాగుతోంది**  
> వర్క్‌షాప్ మెటీరియల్స్ ప్రస్తుతం అభివృద్ధి చేసి, మెరుగుపరుస్తున్నాము. ప్రధాన మాడ్యూల్‌లు పనిచేస్తున్నాయి, కానీ కొన్ని అధునాతన విభాగాలు ఇంకా పూర్తికాలేదు. మొత్తం కంటెంట్‌ను పూర్తి చేయడానికి మేము చురుకుగా కృషి చేస్తున్నాము. [పురోగతిని చూడండి →](workshop/README.md)

### ఇంటరాక్టివ్ వర్క్‌షాప్ మెటీరియల్స్
**బ్రౌజర్ ఆధారిత సాధనాలు, మార్గనిర్దేశిత వ్యాయామాలతో సమగ్ర ప్రాయోగిక అభ్యాసం**

పైన ఉన్న అధ్యాయాల ఆధారిత పాఠ్యాంశానికి తోడ్పడే క్రమబద్ధమైన, ఇంటరాక్టివ్ అభ్యాస అనుభవాన్ని మా వర్క్‌షాప్ మెటీరియల్స్ అందిస్తాయి. స్వీయ వేగంతో నేర్చుకోవడానికి, బోధకుడి మార్గదర్శకత్వంలోని సెషన్‌లకు ఈ వర్క్‌షాప్ రూపొందించబడింది.

#### 🛠️ వర్క్‌షాప్ ఫీచర్లు
- **బ్రౌజర్ ఆధారిత ఇంటర్‌ఫేస్**: శోధన, కాపీ, థీమ్ ఫీచర్లతో కూడిన MkDocs-ఆధారిత పూర్తి వర్క్‌షాప్
- **GitHub Codespaces ఇంటిగ్రేషన్**: ఒక క్లిక్‌తో అభివృద్ధి వాతావరణాన్ని ఏర్పాటు చేయండి
- **క్రమబద్ధమైన అభ్యాస మార్గం**: 8 మాడ్యూల్‌ల మార్గనిర్దేశిత వ్యాయామాలు (మొత్తం 3–4 గంటలు)
- **క్రమానుగత పద్ధతి**: పరిచయం → ఎంపిక → ధృవీకరణ → నిర్మాణ విశ్లేషణ → కాన్ఫిగరేషన్ → అనుకూలీకరణ → తొలగింపు → ముగింపు
- **ఇంటరాక్టివ్ DevContainer వాతావరణం**: ముందుగానే కాన్ఫిగర్ చేసిన సాధనాలు, డిపెండెన్సీలు

#### 📚 వర్క్‌షాప్ మాడ్యూల్ నిర్మాణం
వర్క్‌షాప్‌లో **8 మాడ్యూల్‌ల క్రమానుగత పద్ధతిని** అనుసరిస్తారు; ఇది అన్వేషణ నుంచి డిప్లాయ్‌మెంట్‌లో నైపుణ్యం సాధించే వరకు మీకు మార్గనిర్దేశం చేస్తుంది:

| మాడ్యూల్ | విషయం | మీరు చేసేది | వ్యవధి |
|--------|-------|----------------|----------|
| **0. పరిచయం** | వర్క్‌షాప్ అవలోకనం | అభ్యాస లక్ష్యాలు, ముందస్తు అవసరాలు, వర్క్‌షాప్ నిర్మాణాన్ని అర్థం చేసుకోండి | 15 నిమిషాలు |
| **1. ఎంపిక** | టెంప్లేట్ అన్వేషణ | AZD టెంప్లేట్‌లను అన్వేషించి, మీ సందర్భానికి సరైన AI టెంప్లేట్‌ను ఎంచుకోండి | 20 నిమిషాలు |
| **2. ధృవీకరణ** | డిప్లాయ్ చేసి ధృవీకరించండి | టెంప్లేట్‌ను `azd up` ఉపయోగించి డిప్లాయ్ చేసి, ఇన్‌ఫ్రాస్ట్రక్చర్ పనిచేస్తోందని ధృవీకరించండి | 30 నిమిషాలు |
| **3. నిర్మాణ విశ్లేషణ** | నిర్మాణాన్ని అర్థం చేసుకోండి | టెంప్లేట్ ఆర్కిటెక్చర్, Bicep ఫైల్‌లు, కోడ్ నిర్వహణను అన్వేషించడానికి GitHub Copilotను ఉపయోగించండి | 30 నిమిషాలు |
| **4. కాన్ఫిగరేషన్** | azure.yaml లోతైన పరిశీలన | కాన్ఫిగరేషన్, `azure.yaml` లైఫ్‌సైకిల్ హుక్స్, పర్యావరణ వేరియబుల్‌లలో నైపుణ్యం సాధించండి | 30 నిమిషాలు |
| **5. అనుకూలీకరణ** | మీ అవసరాలకు తగినట్లు మార్చండి | AI Search, ట్రేసింగ్, మూల్యాంకనాన్ని ప్రారంభించి, మీ సందర్భానికి అనుగుణంగా మార్చండి | 45 నిమిషాలు |
| **6. తొలగింపు** | శుభ్రపరచండి | దీనిని ఉపయోగించి వనరులను సురక్షితంగా తొలగించండి `azd down --purge` | 15 నిమిషాలు |
| **7. ముగింపు** | తదుపరి దశలు | సాధించిన విజయాలు, ముఖ్యమైన భావనలను సమీక్షించి, మీ అభ్యాస ప్రయాణాన్ని కొనసాగించండి | 15 నిమిషాలు |

**వర్క్‌షాప్ క్రమం:**
```
Introduction → Selection → Validation → Deconstruction → Configuration → Customization → Teardown → Wrap-up
     ↓            ↓           ↓              ↓               ↓              ↓            ↓           ↓
  Overview    Find the     Deploy &      Explore        Master         Customize     Clean up    Review &
             right        verify        code &        azure.yaml      for your      resources   next steps
             template                   structure                     scenario
```

#### 🚀 వర్క్‌షాప్‌తో ప్రారంభించడం
```bash
# Option 1: GitHub Codespaces (Recommended)
# Click "Code" → "Create codespace on main" in the repository

# Option 2: Local Development
git clone https://github.com/microsoft/azd-for-beginners.git
cd azd-for-beginners/workshop
# Follow the setup instructions in workshop/README.md
```

#### 🎯 వర్క్‌షాప్ అభ్యాస ఫలితాలు
వర్క్‌షాప్‌ను పూర్తి చేసిన తర్వాత, పాల్గొనేవారు:
- **ప్రొడక్షన్ AI అప్లికేషన్‌లను డిప్లాయ్ చేయండి**: Microsoft Foundry సేవలతో AZDను ఉపయోగించండి
- **మల్టీ-ఏజెంట్ ఆర్కిటెక్చర్‌లలో నైపుణ్యం సాధించండి**: సమన్వయంతో పనిచేసే AI ఏజెంట్ పరిష్కారాలను అమలు చేయండి
- **భద్రతా ఉత్తమ పద్ధతులను అమలు చేయండి**: ప్రామాణీకరణ, యాక్సెస్ నియంత్రణను కాన్ఫిగర్ చేయండి
- **స్కేల్‌కు అనుగుణంగా మెరుగుపరచండి**: ఖర్చు-సమర్థమైన, అధిక పనితీరు గల డిప్లాయ్‌మెంట్‌లను రూపొందించండి
- **డిప్లాయ్‌మెంట్ సమస్యలను పరిష్కరించండి**: సాధారణ సమస్యలను స్వతంత్రంగా పరిష్కరించండి

#### 📖 వర్క్‌షాప్ వనరులు
- **🎥 ఇంటరాక్టివ్ గైడ్**: [వర్క్‌షాప్ మెటీరియల్స్](workshop/README.md) - బ్రౌజర్ ఆధారిత అభ్యాస వాతావరణం
- **📋 మాడ్యూల్ వారీ సూచనలు**:
  - [0. పరిచయం](workshop/docs/instructions/0-Introduction.md) - వర్క్‌షాప్ అవలోకనం, లక్ష్యాలు
  - [1. ఎంపిక](workshop/docs/instructions/1-Select-AI-Template.md) - AI టెంప్లేట్‌లను కనుగొని ఎంచుకోండి
  - [2. ధృవీకరణ](workshop/docs/instructions/2-Validate-AI-Template.md) - టెంప్లేట్‌లను డిప్లాయ్ చేసి ధృవీకరించండి
  - [3. నిర్మాణ విశ్లేషణ](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - టెంప్లేట్ ఆర్కిటెక్చర్‌ను అన్వేషించండి
  - [4. కాన్ఫిగరేషన్](workshop/docs/instructions/4-Configure-AI-Template.md) - azure.yamlలో నైపుణ్యం సాధించండి
  - [5. అనుకూలీకరణ](workshop/docs/instructions/5-Customize-AI-Template.md) - మీ సందర్భానికి అనుగుణంగా మార్చండి
  - [6. తొలగింపు](workshop/docs/instructions/6-Teardown-Infrastructure.md) - వనరులను శుభ్రపరచండి
  - [7. ముగింపు](workshop/docs/instructions/7-Wrap-up.md) - సమీక్ష, తదుపరి దశలు
- **🛠AI వర్క్‌షాప్ ల్యాబ్**: [AI వర్క్‌షాప్ ల్యాబ్](docs/chapter-02-ai-development/ai-workshop-lab.md) - AI-కేంద్రీకృత వ్యాయామాలు
- **💡 త్వరిత ప్రారంభం**: [వర్క్‌షాప్ సెటప్ గైడ్](workshop/README.md#browser-based-guide) - వాతావరణ కాన్ఫిగరేషన్

**అనువైనది**: కార్పొరేట్ శిక్షణ, విశ్వవిద్యాలయ కోర్సులు, స్వీయ వేగ అభ్యాసం, డెవలపర్ బూట్‌క్యాంప్‌లకు.

---

## 📖 లోతుగా పరిశీలించండి: AZD సామర్థ్యాలు

ప్రాథమిక అంశాలకు మించి, ప్రొడక్షన్ డిప్లాయ్‌మెంట్‌ల కోసం AZD శక్తివంతమైన ఫీచర్‌లను అందిస్తుంది:

- **టెంప్లేట్ ఆధారిత డిప్లాయ్‌మెంట్‌లు** - సాధారణ అప్లికేషన్ నమూనాల కోసం ముందే రూపొందించిన టెంప్లేట్‌లను ఉపయోగించండి
- **కోడ్ రూపంలోని ఇన్‌ఫ్రాస్ట్రక్చర్** - Bicep లేదా Terraform ఉపయోగించి Azure వనరులను నిర్వహించండి  
- **సమగ్ర వర్క్‌ఫ్లోలు** - అప్లికేషన్‌లను సులభంగా ప్రొవిజన్ చేసి, డిప్లాయ్ చేసి, పర్యవేక్షించండి
- **డెవలపర్‌లకు అనుకూలం** - డెవలపర్ ఉత్పాదకత, అనుభవాన్ని మెరుగుపరచేలా రూపొందించబడింది

### **AZD + Microsoft Foundry: AI డిప్లాయ్‌మెంట్‌లకు సరైన కలయిక**

**AI పరిష్కారాల కోసం AZD ఎందుకు?** AI డెవలపర్‌లు ఎదుర్కొనే ప్రధాన సవాళ్లను AZD పరిష్కరిస్తుంది:

- **AIకి సిద్ధమైన టెంప్లేట్‌లు** - Microsoft Foundry Models, Azure AI Services, ML పనిభారాల కోసం ముందే కాన్ఫిగర్ చేసిన టెంప్లేట్‌లు
- **సురక్షిత AI డిప్లాయ్‌మెంట్‌లు** - AI సేవలు, API కీలు, మోడల్ ఎండ్‌పాయింట్‌ల కోసం అంతర్నిర్మిత భద్రతా నమూనాలు  
- **ప్రొడక్షన్ AI నమూనాలు** - స్కేల్ చేయగల, ఖర్చు-సమర్థమైన AI అప్లికేషన్ డిప్లాయ్‌మెంట్‌ల కోసం ఉత్తమ పద్ధతులు
- **ఎండ్-టు-ఎండ్ AI వర్క్‌ఫ్లోలు** - మోడల్ అభివృద్ధి నుంచి సరైన పర్యవేక్షణతో ప్రొడక్షన్ డిప్లాయ్‌మెంట్ వరకు
- **ఖర్చు మెరుగుదల** - AI పనిభారాల కోసం తెలివైన వనరుల కేటాయింపు, స్కేలింగ్ వ్యూహాలు
- **Microsoft Foundry ఇంటిగ్రేషన్** - Microsoft Foundry మోడల్ కేటలాగ్, ఎండ్‌పాయింట్‌లకు సులభమైన కనెక్షన్

---

## 🎯 టెంప్లేట్‌లు మరియు ఉదాహరణల లైబ్రరీ

### ప్రత్యేకం: Microsoft Foundry టెంప్లేట్‌లు
**AI అప్లికేషన్‌లను డిప్లాయ్ చేస్తుంటే ఇక్కడి నుంచి ప్రారంభించండి!**

> **గమనిక:** ఈ టెంప్లేట్‌లు వివిధ AI నమూనాలను చూపిస్తాయి. కొన్ని బాహ్య Azure Samples; మరికొన్ని స్థానిక అమలులు.

| టెంప్లేట్ | అధ్యాయం | క్లిష్టత | సేవలు | రకం |
|----------|---------|------------|----------|------|
| [**AI చాట్‌తో ప్రారంభించండి**](https://github.com/Azure-Samples/get-started-with-ai-chat) | అధ్యాయం 2 | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | బాహ్య |
| [**AI ఏజెంట్‌లతో ప్రారంభించండి**](https://github.com/Azure-Samples/get-started-with-ai-agents) | అధ్యాయం 2 | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| బాహ్య |
| [**Azure Search + OpenAI డెమో**](https://github.com/Azure-Samples/azure-search-openai-demo) | అధ్యాయం 2 | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (డిఫాల్ట్) + Storage | బాహ్య |
| [**OpenAI చాట్ యాప్ త్వరిత ప్రారంభం**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | అధ్యాయం 2 | ⭐ | AzureOpenAI + Container Apps + Application Insights | బాహ్య |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | అధ్యాయం 5 | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | బాహ్య |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | అధ్యాయం 8 | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | బాహ్య |
| [**రిటైల్ మల్టీ-ఏజెంట్ సొల్యూషన్**](examples/retail-scenario.md) | అధ్యాయం 5 | ⭐⭐⭐⭐ | ప్రతిపాదిత ఆర్కిటెక్చర్, ఇన్‌ఫ్రాస్ట్రక్చర్ ప్రాథమిక నిర్మాణం; అప్లికేషన్ అమలు అవసరం | **స్థానిక బ్లూప్రింట్** |

### ప్రత్యేకం: పూర్తి అభ్యాస సందర్భాలు
**అధ్యాయాల అభ్యాసానికి అనుసంధానించిన, ప్రొడక్షన్‌కు సిద్ధమైన అప్లికేషన్ టెంప్లేట్‌లు**

| టెంప్లేట్ | అభ్యాస అధ్యాయం | క్లిష్టత | ముఖ్య అభ్యాసం |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | అధ్యాయం 2 | ⭐ | ప్రాథమిక AI డిప్లాయ్‌మెంట్ నమూనాలు |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | అధ్యాయం 2 | ⭐⭐ | Azure AI Searchతో RAG అమలు |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | అధ్యాయం 2 | ⭐⭐ | ఏజెంట్ ఆధారిత చాట్, నమూనా-నిర్దిష్ట మూల్యాంకన పరీక్షలు |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | అధ్యాయం 5 | ⭐⭐⭐ | ఏజెంట్ ఫ్రేమ్‌వర్క్, ఫంక్షన్ కాలింగ్ |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | అధ్యాయం 8 | ⭐⭐⭐ | ఎంటర్‌ప్రైజ్ AI ఆర్కెస్ట్రేషన్ |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | అధ్యాయం 5 | ⭐⭐⭐⭐ | Customer, Inventory ఏజెంట్‌లతో మల్టీ-ఏజెంట్ ఆర్కిటెక్చర్ |

### ఉదాహరణల ద్వారా అభ్యాస రకం

> **📌 స్థానిక మరియు బాహ్య ఉదాహరణలు:**  
> **స్థానిక ఉదాహరణలు** (ఈ రిపోలో) = అమలు స్థితి, ముందస్తు అవసరాల కోసం ఉదాహరణ READMEను పరిశీలించండి
> **బాహ్య ఉదాహరణలు** (Azure Samples) = లింక్ చేసిన రిపోజిటరీల నుంచి క్లోన్ చేయండి

#### స్థానిక ఉదాహరణలు (ఉపయోగించడానికి సిద్ధం)
- [**రిటైల్ మల్టీ-ఏజెంట్ సొల్యూషన్**](examples/retail-scenario.md) - ARM ఇన్‌ఫ్రాస్ట్రక్చర్ ప్రాథమిక నిర్మాణంతో కూడిన ఆర్కిటెక్చర్ బ్లూప్రింట్
  - ప్రతిపాదిత Customer, Inventory ఏజెంట్ పాత్రలు
  - పర్యవేక్షణ, మూల్యాంకనం, అప్లికేషన్ కోడ్‌ను అమలు చేసి ధృవీకరించాలి
  - వనరులను ప్రొవిజన్ చేయడం మాత్రమే పనిచేసే రిటైల్ అప్లికేషన్‌ను అందించదు

#### స్థానిక ఉదాహరణలు - కంటైనర్ అప్లికేషన్‌లు (అధ్యాయాలు 2–5)
**ఈ రిపోజిటరీలో సమగ్ర కంటైనర్ డిప్లాయ్‌మెంట్ ఉదాహరణలు:**
- [**Container App ఉదాహరణలు**](examples/container-app/README.md) - కంటైనర్‌లలో అమలు చేయడానికి పూర్తి మార్గదర్శిని
  - [సరళమైన Flask API](../../examples/container-app/simple-flask-api) - సున్నాకు స్కేల్ చేసే ప్రాథమిక REST API
  - [మైక్రోసర్వీసెస్ ఆర్కిటెక్చర్](../../examples/container-app/microservices) - రెండు సేవల అభ్యాస నమూనా; ప్రొడక్షన్‌కు పటిష్ఠం చేయడం అదనపు పని
  - త్వరిత ప్రారంభం, ప్రొడక్షన్, అధునాతన డిప్లాయ్‌మెంట్ నమూనాలు
  - పర్యవేక్షణ, భద్రత, ఖర్చు మెరుగుదల మార్గదర్శకం

#### బాహ్య ఉదాహరణలు - సరళమైన అప్లికేషన్‌లు (అధ్యాయాలు 1–2)
**ప్రారంభించడానికి ఈ Azure Samples రిపోజిటరీలను క్లోన్ చేయండి:**
- [సరళమైన వెబ్ యాప్ - Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - ప్రాథమిక డిప్లాయ్‌మెంట్ నమూనాలు
- [స్టాటిక్ వెబ్‌సైట్ - React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - స్టాటిక్ కంటెంట్ డిప్లాయ్‌మెంట్
- [కంటైనర్ యాప్ - Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - REST API విస్తరణ

#### బాహ్య ఉదాహరణలు - డేటాబేస్ అనుసంధానం (అధ్యాయం 3-4)  
- [డేటాబేస్ యాప్ - C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - డేటాబేస్ కనెక్టివిటీ నమూనాలు
- [Functions + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - సర్వర్‌లెస్ డేటా వర్క్‌ఫ్లో

#### బాహ్య ఉదాహరణలు - అధునాతన నమూనాలు (అధ్యాయాలు 4-8)
- [Java మైక్రోసర్వీసులు](https://github.com/Azure-Samples/java-microservices-aca-lab) - బహుళ-సేవల నిర్మాణాలు
- [Container Apps Jobs](https://github.com/Azure-Samples/container-apps-jobs) - బ్యాక్‌గ్రౌండ్ ప్రాసెసింగ్  
- [ఎంటర్‌ప్రైజ్ ML పైప్‌లైన్](https://github.com/Azure/mlops-v2) - MLOps సూచన నమూనాలు; నేరుగా ఉపయోగించగల AZD టెంప్లేట్ కాదు

### బాహ్య టెంప్లేట్ సేకరణలు
- [**అధికారిక AZD టెంప్లేట్ గ్యాలరీ**](https://azure.github.io/awesome-azd/) - అధికారిక మరియు కమ్యూనిటీ టెంప్లేట్‌ల ఎంపిక చేసిన సేకరణ
- [**Azure Developer CLI టెంప్లేట్‌లు**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) - Microsoft Learn టెంప్లేట్ డాక్యుమెంటేషన్
- [**ఉదాహరణల డైరెక్టరీ**](examples/README.md) - వివరణాత్మక వివరణలతో స్థానిక అభ్యాస ఉదాహరణలు

---

## 📚 అభ్యాస వనరులు మరియు సూచనలు

### త్వరిత సూచనలు
- [**కమాండ్ చీట్ షీట్**](resources/cheat-sheet.md) - అధ్యాయాల వారీగా క్రమబద్ధీకరించిన ముఖ్యమైన azd కమాండ్‌లు
- [**పదకోశం**](resources/glossary.md) - Azure మరియు azd పరిభాష  
- [**తరచుగా అడిగే ప్రశ్నలు**](resources/faq.md) - అభ్యాస అధ్యాయం వారీగా క్రమబద్ధీకరించిన సాధారణ ప్రశ్నలు
- [**అధ్యయన మార్గదర్శి**](resources/study-guide.md) - సమగ్ర అభ్యాస వ్యాయామాలు

### ప్రయోగాత్మక వర్క్‌షాప్‌లు
- [**AI వర్క్‌షాప్ ల్యాబ్**](docs/chapter-02-ai-development/ai-workshop-lab.md) - మీ AI పరిష్కారాలను AZD ద్వారా విస్తరించగలిగేలా చేయండి (2-3 గంటలు)
- [**ఇంటరాక్టివ్ వర్క్‌షాప్**](workshop/README.md) - MkDocs మరియు GitHub Codespaces‌తో 8 మాడ్యూళ్ల మార్గదర్శిత వ్యాయామాలు
  - క్రమం: పరిచయం → ఎంపిక → ధృవీకరణ → విశ్లేషణ → కాన్ఫిగరేషన్ → అనుకూలీకరణ → తొలగింపు → ముగింపు

### బాహ్య అభ్యాస వనరులు
- [Azure Developer CLI డాక్యుమెంటేషన్](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure ధరల కాలిక్యులేటర్](https://azure.microsoft.com/pricing/calculator/)
- [Azure స్థితి](https://status.azure.com/)

### మీ ఎడిటర్ కోసం AI ఏజెంట్ నైపుణ్యాలు
- [**skills.shలో Microsoft Azure నైపుణ్యాలు**](https://skills.sh/microsoft/github-copilot-for-azure) - Azure AI, Foundry, విస్తరణ, విశ్లేషణ, ఖర్చు ఆప్టిమైజేషన్ మరియు మరిన్నింటి కోసం 37 ఓపెన్ ఏజెంట్ నైపుణ్యాలు. వాటిని GitHub Copilot, Cursor, Claude Code లేదా మద్దతు ఉన్న ఏజెంట్‌లోనైనా ఇన్‌స్టాల్ చేయండి:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 త్వరిత ట్రబుల్‌షూటింగ్ మార్గదర్శి

**ప్రారంభకులు ఎదుర్కొనే సాధారణ సమస్యలు మరియు తక్షణ పరిష్కారాలు:**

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
<summary><strong>❌ "No subscription found" లేదా "Subscription not set"</strong></summary>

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
<summary><strong>❌ "InsufficientQuota" లేదా "Quota exceeded"</strong></summary>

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
<summary><strong>❌ "azd up" మధ్యలో విఫలమవుతుంది</strong></summary>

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
<summary><strong>❌ "Authentication failed" లేదా "Token expired"</strong></summary>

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
<summary><strong>❌ "Resource already exists" లేదా పేరు పెట్టడంలో విభేదాలు</strong></summary>

```bash
# Inspect the conflicting resource before changing or deleting anything.
# For an isolated new deployment, create a separate environment:
azd env new dev-v2
azd up
```
</details>

<details>
<summary><strong>❌ టెంప్లేట్ విస్తరణకు చాలా సమయం పడుతోంది</strong></summary>

**సాధారణంగా పట్టే సమయాలు:**
- సరళమైన వెబ్ యాప్: 5-10 నిమిషాలు
- డేటాబేస్‌తో కూడిన యాప్: 10-15 నిమిషాలు
- AI అప్లికేషన్‌లు: 15-25 నిమిషాలు (OpenAI కేటాయింపుకు ఎక్కువ సమయం పడుతుంది)

```bash
# Check progress
azd show

# If stuck >30 minutes, check Azure Portal:
azd monitor --overview
# Look for failed deployments
```
</details>

<details>
<summary><strong>❌ "Permission denied" లేదా "Forbidden"</strong></summary>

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
<summary><strong>❌ విస్తరించిన అప్లికేషన్ URL కనుగొనలేకపోతున్నాను</strong></summary>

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

### 📚 పూర్తి ట్రబుల్‌షూటింగ్ వనరులు

- **సాధారణ సమస్యల మార్గదర్శి:** [వివరణాత్మక పరిష్కారాలు](docs/chapter-07-troubleshooting/common-issues.md)
- **AI-నిర్దిష్ట సమస్యలు:** [AI ట్రబుల్‌షూటింగ్](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **డీబగ్గింగ్ మార్గదర్శి:** [దశలవారీ డీబగ్గింగ్](docs/chapter-07-troubleshooting/debugging.md)
- **సహాయం పొందండి:** [Azure Discord](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 కోర్సు పూర్తి మరియు ధృవీకరణ

### ప్రగతి పర్యవేక్షణ
ప్రతి అధ్యాయంలో మీ అభ్యాస ప్రగతిని పర్యవేక్షించండి:

- [ ] **అధ్యాయం 1**: ప్రాథమికాలు మరియు త్వరిత ప్రారంభం ✅
- [ ] **అధ్యాయం 2**: AI-ముందస్తు అభివృద్ధి ✅  
- [ ] **అధ్యాయం 3**: కాన్ఫిగరేషన్ మరియు ప్రామాణీకరణ ✅
- [ ] **అధ్యాయం 4**: కోడ్‌గా మౌలిక సదుపాయాలు మరియు విస్తరణ ✅
- [ ] **అధ్యాయం 5**: బహుళ-ఏజెంట్ AI పరిష్కారాలు ✅
- [ ] **అధ్యాయం 6**: విస్తరణకు ముందు ధృవీకరణ మరియు ప్రణాళిక ✅
- [ ] **అధ్యాయం 7**: ట్రబుల్‌షూటింగ్ మరియు డీబగ్గింగ్ ✅
- [ ] **అధ్యాయం 8**: ప్రొడక్షన్ మరియు ఎంటర్‌ప్రైజ్ నమూనాలు ✅

### అభ్యాస ధృవీకరణ
ప్రతి అధ్యాయాన్ని పూర్తి చేసిన తర్వాత, ఈ విధంగా మీ జ్ఞానాన్ని ధృవీకరించండి:
1. **ప్రాయోగిక వ్యాయామం**: అధ్యాయంలోని ప్రయోగాత్మక విస్తరణను పూర్తి చేయండి
2. **జ్ఞాన పరీక్ష**: మీ అధ్యాయానికి సంబంధించిన FAQ విభాగాన్ని పరిశీలించండి
3. **కమ్యూనిటీ చర్చ**: Azure Discordలో మీ అనుభవాన్ని పంచుకోండి
4. **తదుపరి అధ్యాయం**: తదుపరి సంక్లిష్టత స్థాయికి వెళ్లండి

### కోర్సు పూర్తి చేయడం వల్ల కలిగే ప్రయోజనాలు
అన్ని అధ్యాయాలను పూర్తి చేసిన తర్వాత, మీకు ఇవి లభిస్తాయి:
- **ప్రొడక్షన్ అనుభవం**: వాస్తవ AI అప్లికేషన్‌లను Azureలో విస్తరించారు
- **వృత్తిపరమైన నైపుణ్యాలు**: ఎంటర్‌ప్రైజ్‌కు సిద్ధమైన విస్తరణ సామర్థ్యాలు  
- **కమ్యూనిటీ గుర్తింపు**: Azure డెవలపర్ కమ్యూనిటీలో చురుకైన సభ్యత్వం
- **కెరీర్ పురోగతి**: డిమాండ్‌లో ఉన్న AZD మరియు AI విస్తరణ నైపుణ్యం

---

## 🤝 కమ్యూనిటీ మరియు మద్దతు

### సహాయం మరియు మద్దతు పొందండి
- **సాంకేతిక సమస్యలు**: [లోపాలను నివేదించండి మరియు ఫీచర్‌లను అభ్యర్థించండి](https://github.com/microsoft/azd-for-beginners/issues)
- **అభ్యాస ప్రశ్నలు**: [Microsoft Azure Discord కమ్యూనిటీ](https://discord.gg/microsoft-azure) మరియు [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **AI-నిర్దిష్ట సహాయం**: చేరండి: [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **డాక్యుమెంటేషన్**: [అధికారిక Azure Developer CLI డాక్యుమెంటేషన్](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### Microsoft Foundry Discord కమ్యూనిటీ అంతర్దృష్టులు

**కమ్యూనిటీ చర్చించే అంశాలు:**
- బహుళ-సేవల విస్తరణలు, ఆధారాల నిర్వహణ మరియు ప్రొడక్షన్ సంసిద్ధత
- AI-నిర్దిష్ట టెంప్లేట్‌లు, ట్రబుల్‌షూటింగ్ మార్గదర్శకాలు మరియు ఉత్తమ పద్ధతులు

**మా కమ్యూనిటీలో చేరి ఇలా చేయండి::**
- మీ AZD + AI అనుభవాలను పంచుకోండి మరియు సహాయం పొందండి
- కొత్త AI టెంప్లేట్‌ల ముందస్తు ప్రివ్యూలను పొందండి
- AI విస్తరణ ఉత్తమ పద్ధతులకు తోడ్పడండి
- భవిష్యత్ AI + AZD ఫీచర్‌ల అభివృద్ధిని ప్రభావితం చేయండి

### కోర్సుకు సహకరించడం
మీ సహకారాలను మేము స్వాగతిస్తున్నాము! దయచేసి చదవండి: [సహకార మార్గదర్శి](CONTRIBUTING.md) వివరాల కోసం:
- **కంటెంట్ మెరుగుదలలు**: ఇప్పటికే ఉన్న అధ్యాయాలు మరియు ఉదాహరణలను మెరుగుపరచండి
- **కొత్త ఉదాహరణలు**: వాస్తవ ప్రపంచ సందర్భాలు మరియు టెంప్లేట్‌లను జోడించండి  
- **అనువాదం**: బహుభాషా మద్దతును నిర్వహించడంలో సహాయం చేయండి
- **లోప నివేదికలు**: ఖచ్చితత్వం మరియు స్పష్టతను మెరుగుపరచండి
- **కమ్యూనిటీ ప్రమాణాలు**: అందరినీ కలుపుకొనే మా కమ్యూనిటీ మార్గదర్శకాలను అనుసరించండి

---

## 📄 కోర్సు సమాచారం

### లైసెన్స్
ఈ ప్రాజెక్ట్ MIT License కింద లైసెన్స్ చేయబడింది - వివరాల కోసం [LICENSE](../../LICENSE) ఫైల్‌ను చూడండి.

### సంబంధిత Microsoft అభ్యాస వనరులు

మా బృందం ఇతర సమగ్ర అభ్యాస కోర్సులను కూడా రూపొందిస్తుంది:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![ప్రారంభకుల కోసం LangChain4j](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![ప్రారంభకుల కోసం LangChain.js](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![ప్రారంభకుల కోసం LangChain](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / ఏజెంట్‌లు
[![ప్రారంభకుల కోసం AZD](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![ప్రారంభకుల కోసం Edge AI](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![ప్రారంభకుల కోసం MCP](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![ప్రారంభకుల కోసం AI ఏజెంట్‌లు](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### జనరేటివ్ AI సిరీస్
[![ప్రారంభకుల కోసం జనరేటివ్ AI](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![జనరేటివ్ AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![జనరేటివ్ AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![జనరేటివ్ AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### ప్రధాన అభ్యాస కోర్సులు
[![ప్రారంభకుల కోసం ML](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![ప్రారంభకుల కోసం డేటా సైన్స్](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![ప్రారంభకుల కోసం AI](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![ప్రారంభకుల కోసం సైబర్‌భద్రత](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![ప్రారంభకుల కోసం వెబ్ అభివృద్ధి](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![ప్రారంభకుల కోసం IoT](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![ప్రారంభకుల కోసం XR అభివృద్ధి](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot సిరీస్
[![AI జంట ప్రోగ్రామింగ్ కోసం Copilot](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![C కోసం Copilot#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot అడ్వెంచర్](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ కోర్సు మార్గదర్శకం

**🚀 నేర్చుకోవడం ప్రారంభించడానికి సిద్ధంగా ఉన్నారా?**

**ప్రారంభకులు**: దీనితో ప్రారంభించండి [అధ్యాయం 1: ప్రాథమికాలు మరియు త్వరిత ప్రారంభం](#-chapter-1-foundation--quick-start)  
**AI డెవలపర్‌లు**: నేరుగా వెళ్లండి: [అధ్యాయం 2: AI-ముందస్తు అభివృద్ధి](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
**అనుభవజ్ఞులైన డెవలపర్‌లు**: దీనితో ప్రారంభించండి [అధ్యాయం 3: కాన్ఫిగరేషన్ మరియు ప్రామాణీకరణ](#️-chapter-3-configuration--authentication)

**తదుపరి దశలు**: [అధ్యాయం 1 ప్రారంభించండి - AZD ప్రాథమికాలు](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->