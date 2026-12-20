# మీ మొదటి ప్రాజెక్ట్ - చేతులారా చేసే ట్యుటోరియల్

**అధ్యాయాల నావిగేషన్:**
- **📚 కోర్సు హోమ్**: [ప్రారంభకుల కోసం AZD](../../README.md)
- **📖 ప్రస్తుత అధ్యాయం**: అధ్యాయం 1 - పునాదులు & త్వరిత ప్రారంభం
- **⬅️ మునుపటి**: [ఇన్‌స్టాలేషన్ & సెటప్](installation.md)
- **➡️ తదుపరి**: [మీ స్వంత యాప్‌ను తీసుకురండి](bring-your-own-app.md)
- **🚀 తదుపరి అధ్యాయం**: [అధ్యాయం 2: AI-ప్రధాన అభివృద్ధి](../chapter-02-ai-development/microsoft-foundry-integration.md)

## పరిచయం

మీ మొదటి Azure Developer CLI ప్రాజెక్ట్‌కు స్వాగతం! మీరు React ఫ్రంటెండ్, Node.js API, Azure Cosmos DBలతో కూడిన చేయాల్సిన పనుల యాప్‌ను డిప్లాయ్ చేస్తారు. ఈ టెంప్లేట్ చారిత్రక పేరును అలాగే ఉంచుకుంది `todo-nodejs-mongo`; ప్రస్తుత మౌలిక సదుపాయాలు NoSQL కోసం Cosmos DBని ఉపయోగిస్తున్నాయి, కాబట్టి డౌన్‌లోడ్ చేసిన READMEని పరిశీలించి `infra/` పేరు ఆధారంగా డేటాబేస్ APIని ఊహించకండి.

> దీనితో సమీక్షించబడింది `azd 1.37.2` మరియు నవంబర్ 2026లో అందుబాటులో ఉన్న పబ్లిక్ టెంప్లేట్. దిగువ ఉదాహరణలు Bashను ఉపయోగిస్తాయి; JSON నుంచి డేటాను సేకరించడానికి కూడా `jq`అవసరం. Azure డిప్లాయ్‌మెంట్‌లకు ఖర్చులు వస్తాయి; ఈ సమీక్ష సమయంలో వాటిని అమలు చేయలేదు.

> **ఆర్కైవ్ చేసిన టెంప్లేట్ గురించిన నోటీసు (2026-12-10):** బాహ్య `todo-*` రిపాజిటరీలు
> ఈ చారిత్రక మార్గదర్శకంలో ఉపయోగించినవి ఇప్పుడు ఆర్కైవ్ చేయబడ్డాయి. వాటి డిపెండెన్సీల/రన్‌టైమ్
> అనుకూలతను ఈ కోర్సు ప్రస్తుత నమూనా పరీక్షలు ధృవీకరించలేదు. నిర్వహణలో ఉన్న తొలి
> డిప్లాయ్‌మెంట్ కోసం, ఈ మార్గాన్ని అనుసరించండి:
> [స్థానిక Flask API మార్గదర్శకం](../../examples/container-app/simple-flask-api/README.md).
> దిగువ ఉన్న పాత టెంప్లేట్ ఆదేశాలను ప్రస్తుతం సిఫార్సు చేసిన మార్గంగా భావించవద్దు.

## నేర్చుకునే లక్ష్యాలు

ఈ ట్యుటోరియల్‌ను పూర్తి చేసిన తర్వాత, మీరు:
- టెంప్లేట్‌లను ఉపయోగించి azd ప్రాజెక్ట్ ప్రారంభించే విధానంలో ప్రావీణ్యం సాధిస్తారు
- Azure Developer CLI ప్రాజెక్ట్ నిర్మాణం, కాన్ఫిగరేషన్ ఫైళ్లను అర్థం చేసుకుంటారు
- మౌలిక సదుపాయాల ఏర్పాటు సహా పూర్తి అప్లికేషన్ డిప్లాయ్‌మెంట్‌ను అమలు చేస్తారు
- అప్లికేషన్ నవీకరణలు, మళ్లీ డిప్లాయ్ చేసే వ్యూహాలను అమలు చేస్తారు
- అభివృద్ధి, స్టేజింగ్ కోసం అనేక ఎన్విరాన్‌మెంట్‌లను నిర్వహిస్తారు
- వనరుల తొలగింపు, ఖర్చుల నిర్వహణ పద్ధతులను పాటిస్తారు

## నేర్చుకున్న ఫలితాలు

పూర్తి చేసిన తర్వాత, మీరు చేయగలిగేవి:
- టెంప్లేట్‌ల నుంచి స్వతంత్రంగా azd ప్రాజెక్ట్‌లను ప్రారంభించి, కాన్ఫిగర్ చేయడం
- azd ప్రాజెక్ట్ నిర్మాణాలను సమర్థంగా పరిశీలించి, సవరించడం
- ఒకే ఆదేశాలతో పూర్తి-స్టాక్ అప్లికేషన్‌లను Azureకు డిప్లాయ్ చేయడం
- సాధారణ డిప్లాయ్‌మెంట్ సమస్యలు, ప్రమాణీకరణ సమస్యలను పరిష్కరించడం
- వివిధ డిప్లాయ్‌మెంట్ దశల కోసం అనేక Azure ఎన్విరాన్‌మెంట్‌లను నిర్వహించడం
- అప్లికేషన్ నవీకరణల కోసం నిరంతర డిప్లాయ్‌మెంట్ పనివిధానాలను అమలు చేయడం

## ప్రారంభించడం

### ముందస్తు అవసరాల చెక్‌లిస్ట్
- ✅ Azure Developer CLI ఇన్‌స్టాల్ చేయబడింది ([ఇన్‌స్టాలేషన్ మార్గదర్శకం](installation.md))
- ✅ AZD ప్రమాణీకరణ పూర్తయింది `azd auth login`
- ✅ మీ సిస్టమ్‌లో Git ఇన్‌స్టాల్ చేయబడింది
- ✅ Node.js 22 LTS (లేదా డౌన్‌లోడ్ చేసిన టెంప్లేట్‌కు అవసరమైన మద్దతు ఉన్న సంస్కరణ)
- ✅ Visual Studio Code (సిఫార్సు చేయబడింది)

కొనసాగించే ముందు, రిపాజిటరీ రూట్ నుంచి సెటప్ ధృవీకరణ సాధనాన్ని అమలు చేయండి:

**Windows:** `./validate-setup.ps1`

**macOS / Linux:** `bash ./validate-setup.sh`

### మీ సెటప్‌ను ధృవీకరించండి
```bash
# Check azd installation
azd version

# Check AZD authentication
azd auth login --check-status
```

### ఐచ్ఛిక Azure CLI ప్రమాణీకరణను ధృవీకరించండి

```bash
az account show
```

### Node.js సంస్కరణను తనిఖీ చేయండి
```bash
node --version
```

## దశ 1: టెంప్లేట్‌ను ఎంచుకుని ప్రారంభించండి

React ఫ్రంటెండ్, Node.js API బ్యాకెండ్ ఉన్న ప్రసిద్ధ చేయాల్సిన పనుల యాప్ టెంప్లేట్‌తో ప్రారంభిద్దాం.

```bash
# Browse available templates
azd template list

# Initialize the todo app template
mkdir my-first-azd-app
cd my-first-azd-app
azd init --template todo-nodejs-mongo .

# Follow the prompts:
# - Enter an environment name: "dev"
# - Choose a subscription (if you have multiple)
# - Choose a region: "East US 2" (or your preferred region)
```

### ఇప్పుడే ఏమి జరిగింది?
- టెంప్లేట్ కోడ్‌ను మీ స్థానిక డైరెక్టరీకి డౌన్‌లోడ్ చేసింది
- సర్వీస్ నిర్వచనాలతో కూడిన `azure.yaml` ఫైల్‌ను సృష్టించింది
- లో మౌలిక సదుపాయాల కోడ్‌ను సెటప్ చేసింది `infra/` డైరెక్టరీ
- ఎన్విరాన్‌మెంట్ కాన్ఫిగరేషన్‌ను సృష్టించింది

## దశ 2: ప్రాజెక్ట్ నిర్మాణాన్ని పరిశీలించండి

azd మన కోసం ఏమి సృష్టించిందో పరిశీలిద్దాం:

```bash
# View the project structure
tree /f   # Windows
# or
find . -type f | head -20   # macOS/Linux
```

మీకు ఇవి కనిపించాలి:
```
my-first-azd-app/
├── .azure/
│   ├── config.json              # Selected local environment
│   └── dev/                     # Environment-specific files
├── .devcontainer/               # Development container config
├── .github/workflows/           # GitHub Actions CI/CD
├── .vscode/                     # VS Code settings
├── infra/                       # Infrastructure as code (Bicep)
│   ├── main.bicep              # Main infrastructure template
│   ├── main.parameters.json     # Parameters for deployment
│   └── app/                    # Application infrastructure modules
├── src/
│   ├── api/                    # Node.js backend API
│   │   ├── src/               # API source code
│   │   └── package.json       # Node.js dependencies
│   └── web/                   # React frontend
│       ├── src/               # React source code
│       └── package.json       # React dependencies
├── azure.yaml                  # azd project configuration
└── README.md                   # Project documentation
```

### తెలుసుకోవాల్సిన ముఖ్యమైన ఫైళ్లు

**azure.yaml** - మీ azd ప్రాజెక్ట్‌లోని ప్రధాన భాగం:
```bash
# View the project configuration
cat azure.yaml
```

**infra/main.bicep** - మౌలిక సదుపాయాల నిర్వచనం:
```bash
# View the infrastructure code
head -30 infra/main.bicep
```

## దశ 3: మీ ప్రాజెక్ట్‌ను అనుకూలీకరించండి (ఐచ్ఛికం)

డిప్లాయ్ చేయడానికి ముందు, మీరు అప్లికేషన్‌ను అనుకూలీకరించవచ్చు:

### ఫ్రంటెండ్‌ను సవరించండి
```bash
# Open the React app component
code src/web/src/layout/header.tsx
```

సులభమైన మార్పు చేయండి:
```tsx
// Replace the existing <Text variant="xLarge">ToDo</Text> element
<Text variant="xLarge">My Awesome Todo App</Text>
```

### ఎన్విరాన్‌మెంట్ వేరియబుల్స్‌ను కాన్ఫిగర్ చేయండి
```bash
# Set custom environment variables
azd env set WEBSITE_TITLE "My First AZD App"
azd env set API_VERSION "v1.18"
# View all environment variables
azd env get-values
```

ఈ రెండు అనుకూల విలువలు స్థానిక నిల్వను మాత్రమే చూపిస్తాయి. ప్రామాణిక టెంప్లేట్ వీటిని ఉపయోగించదు `WEBSITE_TITLE` లేదా `API_VERSION`, కాబట్టి అవి యాప్‌ను మార్చవు. పైన స్పష్టంగా చేసిన సోర్స్ సవరణ ప్రదర్శిత శీర్షికను మారుస్తుంది.

## దశ 4: Azureకు డిప్లాయ్ చేయండి

ఇప్పుడు ఆసక్తికరమైన భాగం - ప్రతిదీ Azureకు డిప్లాయ్ చేయండి!

```bash
# Deploy infrastructure and application
azd up

# This command will:
# 1. Provision Azure resources (App Service, Cosmos DB, etc.)
# 2. Build your application
# 3. Deploy to the provisioned resources
# 4. Display the application URL
```

### డిప్లాయ్‌మెంట్ సమయంలో ఏమి జరుగుతుంది?

ఈ పనివిధానం మౌలిక సదుపాయాలను ఏర్పాటు చేసి, ప్యాకేజీగా సిద్ధం చేస్తుంది/కోడ్‌ను డిప్లాయ్ చేస్తుంది. ఖచ్చితమైన క్రమాన్ని అనుకూలీకరించవచ్చు `workflows.up` లో `azure.yaml`; ఈ టెంప్లేట్‌లో ముందుగా provision, ఆ తర్వాత deploy అని పేర్కొంది. ప్రతి టెంప్లేట్‌లోనూ దశల క్రమం ఒకేలా ఉంటుందని భావించవద్దు.

### ఆశించాల్సిన అవుట్‌పుట్
```
Packaging services (azd package)

SUCCESS: Your up workflow to provision and deploy to Azure completed in 4 minutes 32 seconds.

You can view the resources created under the resource group rg-my-first-azd-app-dev in the Azure portal:
https://portal.azure.com/#@/resource/subscriptions/{subscription-id}/resourceGroups/rg-my-first-azd-app-dev

Navigate to the Todo app at:
https://app-web-abc123def.azurewebsites.net
```

## దశ 5: మీ అప్లికేషన్‌ను పరీక్షించండి

### మీ అప్లికేషన్‌ను తెరవండి
డిప్లాయ్‌మెంట్ అవుట్‌పుట్‌లో ఇచ్చిన URLపై క్లిక్ చేయండి లేదా ఎప్పుడైనా దాన్ని పొందండి:
```bash
# Get application endpoints
azd show

# Open the application in your browser
azd show --output json | jq -er '.services.web.ingressUrl'
```

### చేయాల్సిన పనుల యాప్‌ను పరీక్షించండి
1. **చేయాల్సిన పనిని జోడించండి** - "Add Todo"పై క్లిక్ చేసి, ఒక పనిని నమోదు చేయండి
2. **పూర్తయినట్లు గుర్తించండి** - పూర్తయిన పనులకు గుర్తు పెట్టండి
3. **పనులను తొలగించండి** - ఇక అవసరం లేని పనులను తొలగించండి

### మీ అప్లికేషన్‌ను పర్యవేక్షించండి
```bash
# Open Azure portal for your resources
azd monitor

# View application logs
azd monitor --logs

# View live metrics
azd monitor --live
```

### ✅ మీ డిప్లాయ్‌మెంట్‌ను ధృవీకరించండి

కొనసాగించే ముందు, ప్రతిదీ సరిగ్గా పనిచేస్తోందని నిర్ధారించడానికి ఈ త్వరిత చెక్‌లిస్ట్‌ను అనుసరించండి—"డిప్లాయ్‌మెంట్ విజయవంతమైంది" అంటే "యాప్ పనిచేస్తోంది" అని అనుకోకండి:

```bash
# 1. Confirm the endpoint exists and is reachable
azd show

# 2. Smoke-test the endpoint (expects HTTP 200)
WEB_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
curl --fail --show-error --location "$WEB_URL"

# 3. Test the API's actual list route (the template has no /health route)
API_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')
curl --fail --show-error "$API_URL/lists"
```

**ఈ పరిస్థితుల్లో డిప్లాయ్‌మెంట్ ధృవీకరించబడుతుంది:**
- ✅ `azd show` చేరుకోగల ఎండ్‌పాయింట్ URLను చూపిస్తుంది
- ✅ URL ఎలాంటి లోపాలు లేకుండా మీ బ్రౌజర్‌లో తెరుచుకుంటుంది
- ✅ ప్రధాన ఫీచర్లు పనిచేస్తాయి (జోడించడం/పూర్తి చేయడం/చేయాల్సిన పనిని తొలగించడం)
- ✅ `azd monitor --logs` ఎలాంటి అనూహ్య లోపాలు లేకుండా అభ్యర్థనలు వచ్చినట్లు చూపిస్తుంది

ఏదైనా తనిఖీ విఫలమైతే, ఇక్కడికి వెళ్లండి: [అధ్యాయం 7: సమస్యల పరిష్కారం](../chapter-07-troubleshooting/README.md).

## దశ 6: మార్పులు చేసి మళ్లీ డిప్లాయ్ చేయండి

ఒక మార్పు చేసి, దాన్ని నవీకరించడం ఎంత సులభమో చూద్దాం:

### APIని సవరించండి
```bash
# Edit the API code
code src/api/src/routes/lists.ts
```

అనుకూల ప్రతిస్పందన హెడర్‌ను జోడించండి:
```javascript
// Find a route handler and add:
res.header('X-Powered-By', 'Azure Developer CLI');
```

### కోడ్ మార్పులను మాత్రమే డిప్లాయ్ చేయండి
```bash
# Deploy only the application code (skip infrastructure)
azd deploy

# This is much faster than 'azd up' since infrastructure already exists
```

## దశ 7: అనేక ఎన్విరాన్‌మెంట్‌లను నిర్వహించండి

ప్రొడక్షన్‌కు ముందు మార్పులను పరీక్షించడానికి స్టేజింగ్ ఎన్విరాన్‌మెంట్‌ను సృష్టించండి:

```bash
# Create a new staging environment
azd env new staging

# Deploy to staging
azd up

# Switch back to dev environment
azd env select dev

# List all environments
azd env list
```

### ఎన్విరాన్‌మెంట్‌ల పోలిక
```bash
# View dev environment
azd env select dev
azd show

# View staging environment  
azd env select staging
azd show
```

## దశ 8: వనరులను శుభ్రం చేయండి

ప్రయోగాలు పూర్తయ్యాక, కొనసాగుతున్న ఖర్చులను నివారించడానికి వనరులను శుభ్రం చేయండి:

```bash
# Review and delete BOTH environments created in this tutorial
azd down --environment dev
azd down --environment staging

# Automation alternative for a selected disposable environment:
# azd down --environment dev --force --purge
# --purge affects supported soft-deleted Azure resources, not local .azure files.
```

## సాంప్రదాయ యాప్ వర్సెస్ AI ఆధారిత యాప్: ఒకే పనివిధానం

మీరు ఇప్పుడే సాంప్రదాయ వెబ్ అప్లికేషన్‌ను డిప్లాయ్ చేశారు. అయితే Microsoft Foundry Models ఆధారంగా పనిచేసే చాట్ అప్లికేషన్ వంటి AI ఆధారిత యాప్‌ను డిప్లాయ్ చేయాలనుకుంటే?

శుభవార్త ఏమిటంటే: **పనివిధానం ఒకటే.**

| దశ | సాంప్రదాయ Todo యాప్ | AI చాట్ యాప్ |
|------|-----------------|-------------|
| ప్రారంభించడం (ఖాళీ డైరెక్టరీ) | `azd init --template todo-nodejs-mongo .` | `azd init --template azure-search-openai-demo .` |
| ప్రమాణీకరించడం | `azd auth login` | `azd auth login` |
| డిప్లాయ్ చేయడం | `azd up` | `azd up` |
| పర్యవేక్షించడం | `azd monitor` | `azd monitor` |
| శుభ్రం చేయడం | `azd down --force --purge` | `azd down --force --purge` |

లైఫ్‌సైకిల్ ఆదేశాలు ఒకటే, కానీ ముందస్తు అవసరాలు వేర్వేరుగా ఉంటాయి. AI టెంప్లేట్‌కు మోడల్ యాక్సెస్, ప్రాంతీయ కోటా, డేటా ఇన్‌జెషన్, అదనపు కాన్ఫిగరేషన్ అవసరమవచ్చు. డిప్లాయ్‌మెంట్‌కు ముందు దాని README చదవండి; `azd up` లేని అనుమతులు లేదా కోటాను అందించలేదు.

ఇదే azd యొక్క ప్రధాన సూత్రం: **ఏ పనిభారానికైనా ఒకే పనివిధానం.** ఈ ట్యుటోరియల్‌లో మీరు అభ్యసించిన ప్రారంభించడం, డిప్లాయ్ చేయడం, పర్యవేక్షించడం, మళ్లీ డిప్లాయ్ చేయడం, శుభ్రం చేయడం వంటి నైపుణ్యాలు AI అప్లికేషన్‌లు, ఏజెంట్‌లకూ సమానంగా వర్తిస్తాయి.

---

## మీరు నేర్చుకున్నది

అభినందనలు! మీరు విజయవంతంగా:
- ✅ టెంప్లేట్ నుంచి azd ప్రాజెక్ట్‌ను ప్రారంభించారు
- ✅ ప్రాజెక్ట్ నిర్మాణం, ముఖ్యమైన ఫైళ్లను పరిశీలించారు
- ✅ పూర్తి-స్టాక్ అప్లికేషన్‌ను Azureకు డిప్లాయ్ చేశారు
- ✅ కోడ్ మార్పులు చేసి, మళ్లీ డిప్లాయ్ చేశారు
- ✅ అనేక ఎన్విరాన్‌మెంట్‌లను నిర్వహించారు
- ✅ వనరులను శుభ్రం చేశారు

## 🎯 నైపుణ్య ధృవీకరణ వ్యాయామాలు

### వ్యాయామం 1: వేరొక టెంప్లేట్‌ను డిప్లాయ్ చేయండి (15 నిమిషాలు)
**లక్ష్యం**: azd init, డిప్లాయ్‌మెంట్ పనివిధానంలో మీ ప్రావీణ్యాన్ని చూపండి

```bash
# Try Python + MongoDB stack
mkdir todo-python && cd todo-python
azd init --template todo-python-mongo .
azd up

# Verify deployment
azd show
curl --fail "$(azd show --output json | jq -er '.services.web.ingressUrl')"

# Clean up
azd down --force --purge
```

**విజయ ప్రమాణాలు:**
- [ ] అప్లికేషన్ ఎలాంటి లోపాలు లేకుండా డిప్లాయ్ అవుతుంది
- [ ] బ్రౌజర్‌లో అప్లికేషన్ URLను తెరవగలరు
- [ ] అప్లికేషన్ సరిగ్గా పనిచేస్తుంది (జోడించడం/చేయాల్సిన పనులను తొలగించడం)
- [ ] అన్ని వనరులను విజయవంతంగా శుభ్రం చేశారు

### వ్యాయామం 2: కాన్ఫిగరేషన్‌ను అనుకూలీకరించండి (20 నిమిషాలు)
**లక్ష్యం**: రన్‌టైమ్ కాన్ఫిగరేషన్‌గా పొరబడకుండా, ఎన్విరాన్‌మెంట్ విలువలను స్థానికంగా నిల్వ చేయడం అభ్యసించండి

```bash
# Return to your original my-first-azd-app directory first

# Create custom environment
azd env new custom-config

# Set custom variables
azd env set APP_TITLE "My Custom Todo App"
azd env set API_VERSION "2.0.0"
azd env set ENABLE_DEBUG "true"

# Verify variables
azd env get-values | grep APP_TITLE

# Check one value exactly; expected: My Custom Todo App
azd env get-value APP_TITLE
```

**విజయ ప్రమాణాలు:**
- [ ] అనుకూల ఎన్విరాన్‌మెంట్ విజయవంతంగా సృష్టించబడింది
- [ ] ఎన్విరాన్‌మెంట్ వేరియబుల్స్ సెట్ చేసి, తిరిగి పొందగలుగుతారు
- [ ] `azd env get-value APP_TITLE` ప్రింట్ చేస్తుంది `My Custom Todo App`
- [ ] కోడ్/లేదా మౌలిక సదుపాయాలు వాటిని ఉపయోగించకపోతే, ఈ విలువలు ప్రామాణిక యాప్‌ను ఎందుకు మార్చవో వివరించగలరు

### వ్యాయామం 3: బహుళ-ఎన్విరాన్‌మెంట్ పనివిధానం (25 నిమిషాలు)
**లక్ష్యం**: ఎన్విరాన్‌మెంట్ నిర్వహణ, డిప్లాయ్‌మెంట్ వ్యూహాల్లో ప్రావీణ్యం సాధించండి

```bash
# Create dev environment
azd env new dev-$(whoami)
azd env set ENVIRONMENT_TYPE dev
azd env set LOG_LEVEL debug
azd up

# Note dev URL
DEV_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
echo "Dev: $DEV_URL"

# Create staging environment
azd env new staging-$(whoami)
azd env set ENVIRONMENT_TYPE staging
azd env set LOG_LEVEL info
azd up

# Note staging URL
STAGING_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
echo "Staging: $STAGING_URL"

# Compare environments
azd env list

# Test both environments
curl --fail "$DEV_URL"
curl --fail "$STAGING_URL"

# Clean up both
azd env select dev-$(whoami) && azd down --force --purge
azd env select staging-$(whoami) && azd down --force --purge
```

**విజయ ప్రమాణాలు:**
- [ ] వేర్వేరు కాన్ఫిగరేషన్‌లతో రెండు ఎన్విరాన్‌మెంట్‌లు సృష్టించబడ్డాయి
- [ ] రెండు ఎన్విరాన్‌మెంట్‌లూ విజయవంతంగా డిప్లాయ్ చేయబడ్డాయి
- [ ] ఎన్విరాన్‌మెంట్‌ల మధ్య మారగలరు `azd env select`
- [ ] ఎన్విరాన్‌మెంట్‌ల మధ్య వేరియబుల్స్ భిన్నంగా ఉంటాయి
- [ ] రెండు ఎన్విరాన్‌మెంట్‌లనూ విజయవంతంగా శుభ్రం చేశారు

## 📊 మీ పురోగతి

**పెట్టిన సమయం**: ~60-90 నిమిషాలు  
**సంపాదించిన నైపుణ్యాలు**:
- ✅ టెంప్లేట్ ఆధారిత ప్రాజెక్ట్ ప్రారంభించడం
- ✅ Azure వనరుల ఏర్పాటు
- ✅ అప్లికేషన్ డిప్లాయ్‌మెంట్ పనివిధానాలు
- ✅ ఎన్విరాన్‌మెంట్ నిర్వహణ
- ✅ కాన్ఫిగరేషన్ నిర్వహణ
- ✅ వనరుల తొలగింపు, ఖర్చుల నిర్వహణ

**తదుపరి స్థాయి**: మీరు సిద్ధంగా ఉన్నారు: [కాన్ఫిగరేషన్ మార్గదర్శకం](../chapter-03-configuration/configuration.md) అధునాతన కాన్ఫిగరేషన్ నమూనాలను నేర్చుకోవడానికి!

## సాధారణ సమస్యల పరిష్కారం

### ప్రమాణీకరణ లోపాలు
```bash
# Re-authenticate with azd (az login does not refresh azd's default credentials)
azd auth login

# Verify the selected environment's subscription
azd env get-value AZURE_SUBSCRIPTION_ID
```

### డిప్లాయ్‌మెంట్ వైఫల్యాలు
```bash
# Enable debug logging
azd up --debug

# View application logs in Azure
azd monitor --logs

# For Container Apps, use Azure CLI:
# az containerapp logs show --name <app-name> --resource-group <rg-name> --follow
```

### వనరు పేర్ల ఘర్షణలు
```bash
# Use a unique environment name
azd env new dev-$(whoami)-$(date +%s)
```

### పోర్ట్/నెట్‌వర్క్ సమస్యలు
```bash
# Check if ports are available
netstat -an | grep :3000
netstat -an | grep :3100
```

## తదుపరి దశలు

మీ మొదటి ప్రాజెక్ట్‌ను పూర్తి చేసిన తర్వాత, ఈ అధునాతన అంశాలను తెలుసుకోండి:

### 1. మౌలిక సదుపాయాలను అనుకూలీకరించండి
- [కోడ్‌గా మౌలిక సదుపాయాలు](../chapter-04-infrastructure/provisioning.md)
- [డేటాబేస్ మౌలిక సదుపాయాలను జోడించండి](../chapter-04-infrastructure/provisioning.md#%EF%B8%8F-database-provisioning)

### 2. CIని సెటప్ చేయండి/CD
- [డిప్లాయ్‌మెంట్ మార్గదర్శకం](../chapter-04-infrastructure/deployment-guide.md) - పూర్తి CI/CD పనివిధానాలు
- [Azure Developer CLI డాక్యుమెంటేషన్](https://learn.microsoft.com/azure/developer/azure-developer-cli/configure-devops-pipeline) - పైప్‌లైన్ కాన్ఫిగరేషన్

### 3. ప్రొడక్షన్‌లో అనుసరించాల్సిన ఉత్తమ పద్ధతులు
- [డిప్లాయ్‌మెంట్ మార్గదర్శకం](../chapter-04-infrastructure/deployment-guide.md) - భద్రత, పనితీరు, పర్యవేక్షణ

### 4. మరిన్ని టెంప్లేట్‌లను అన్వేషించండి
```bash
# Browse templates by category
azd template list --filter web
azd template list --filter api
azd template list --filter database

# Try different technology stacks
# Choose ONE in a new empty directory, not all three in the same project
azd init --template todo-python-mongo .
# azd init --template todo-csharp-sql .
# azd init --template todo-java-mongo .
```

## అదనపు వనరులు

### అభ్యసన సామగ్రి
- [Azure Developer CLI డాక్యుమెంటేషన్](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure ఆర్కిటెక్చర్ సెంటర్](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure Well-Architected Framework](https://learn.microsoft.com/en-us/azure/well-architected/)

### కమ్యూనిటీ & మద్దతు
- [Azure Developer CLI GitHub](https://github.com/Azure/azure-dev)
- [Azure డెవలపర్ కమ్యూనిటీ](https://techcommunity.microsoft.com/t5/azure-developer-community/ct-p/AzureDevCommunity)
- [Stack Overflow - azure-developer-cli](https://stackoverflow.com/questions/tagged/azure-developer-cli)

### టెంప్లేట్‌లు & ఉదాహరణలు
- [అధికారిక టెంప్లేట్ గ్యాలరీ](https://azure.github.io/awesome-azd/)
- [కమ్యూనిటీ టెంప్లేట్ సహకారాలు](https://github.com/Azure/awesome-azd)
- [Todo టెంప్లేట్ సోర్స్](https://github.com/Azure-Samples/todo-nodejs-mongo)

---

**మీ మొదటి azd ప్రాజెక్ట్‌ను పూర్తి చేసినందుకు అభినందనలు!** ఇప్పుడు మీరు Azureలో అద్భుతమైన అప్లికేషన్‌లను నమ్మకంగా నిర్మించి, డిప్లాయ్ చేయడానికి సిద్ధంగా ఉన్నారు.

---

**అధ్యాయాల నావిగేషన్:**
- **📚 కోర్సు హోమ్**: [ప్రారంభకుల కోసం AZD](../../README.md)
- **📖 ప్రస్తుత అధ్యాయం**: అధ్యాయం 1 - పునాదులు & త్వరిత ప్రారంభం
- **⬅️ మునుపటి**: [ఇన్‌స్టాలేషన్ & సెటప్](installation.md)
- **➡️ తదుపరి**: [మీ స్వంత యాప్‌ను తీసుకురండి](bring-your-own-app.md)
- **🚀 తదుపరి అధ్యాయం**: [అధ్యాయం 2: AI-ప్రధాన అభివృద్ధి](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->