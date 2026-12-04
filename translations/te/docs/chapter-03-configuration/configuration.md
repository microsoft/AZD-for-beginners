# కాన్ఫిగరేషన్ గైడ్

**అధ్యాయం నావిగేషన్:**
- **📚 కోర్స్ హోమ్**: [AZD For Beginners](../../README.md)
- **📖 ప్రస్తుత అధ్యాయం**: అధ్యాయం 3 - కాన్ఫిగరేషన్ & ప్రామాణీకరణ
- **⬅️ మునుపటి**: [మీ తొలి ప్రాజెక్ట్](../chapter-01-foundation/first-project.md)
- **➡️ తరువాత**: [డిప్లాయ్‌మెంట్ గైడ్](../chapter-04-infrastructure/deployment-guide.md)
- **🚀 తదుపరి అధ్యాయం**: [అధ్యాయం 4: ఇన్‌ఫ్రాస్ట్రక్చర్ అస కోడ్](../chapter-04-infrastructure/deployment-guide.md)

## పరిచయం

> `azd 1.37.2` తో సమీక్షించబడింది (నవంబర్ 2026). బాష్ కమాండ్లు ఒక ఆజ్ ప్రారంభమైన ప్రాజెక్టును అనుమానిస్తాయి. పూర్తిస్థాయి ఫైల్‌గా స్పష్టంగా వివరించనివ్వకపోతే, YAML/Bicep ముక్కలు ప్రాజెక్టు ఫైళ్లలో విలీనం చేయడానికి ఫ్రాగ్మెంట్స్ మాత్రమే, స్వతంత్రంగా పరుగెడుతున్న ప్రాజెక్టులు కాదని భావించాలి.

ఆజ్యూర్ డెవలపర్ CLIను ఉత్తమ అభివృద్ధి మరియు డిప్లాయ్‌మెంట్ వర్క్‌ఫ్లోలకి కలిపి ఉండటానికి అన్ని అంశాలను ఈ సమగ్ర గైడ్ కవర్ చేస్తుంది. మీరు కాన్ఫిగరేషన్ హైరకీలు, పరిసర నిర్వహణ, ధృవీకరణ విధానాలు మరియు సమర్థవంతమైన, సురక్షిత ఆజ్యూర్ డిప్లాయ్మెంట్లను సులభతరం చేసే అధునాతన కాన్ఫిగరేషన్ నమూనాలను నేర్చుకుంటారు.

## నేర్చుకునే లక్ష్యాలు

ఈ పాఠం చివరిలో, మీరు:
- ఆజ్ కాన్ఫిగరేషన్ హైరకీని నైపుణ్యంగా ఆర్జించి, సెట్టింగ్స్ ప్రాధాన్యత ఎలా ఉంటుందో అర్థం చేసుకోవాలి
- గ్లోబల్ మరియు ప్రాజెక్టు-ప్రత్యేక సెట్టింగ్స్ సమర్థవంతంగా కాన్ఫిగర్ చేయాలి
- విభిన్న కాన్ఫిగరేషన్‌లతో బహుళ పరిసరాలను నిర్వహించాలి
- సురక్షిత ధృవీకరణ మరియు అనుమతి నమూనాలను అమలు చేయాలి
- సంక్లిష్ట సన్నివేశాల కోసం అధునాతన కాన్ఫిగరేషన్ నమూనాలను అర్థం చేసుకోవాలి

## నేర్చిన ఫలితాలు

ఈ పాఠం పూర్తి చేసిన తర్వాత, మీరు చేయగలరు:
- ఉత్తమ అభివృద్ధి వర్క్‌ఫ్లోల కోసం ఆజ్‌ని కాన్ఫిగర్ చేయండి
- బహుళ డిప్లాయ్‌మెంట్ పరిసరాలను సెట్ అప్ చేసి నిర్వహించండి
- సురక్షిత కాన్ఫిగరేషన్ నిర్వహణ పద్ధతులను అమలు చేయండి
- కాన్ఫిగరేషన్-సంబంధిత సమస్యలను పరిష్కరించగలరు
- ఆర్గనైజేషన్ల ప్రత్యేక అవసరాల కోసం ఆజ్ ప్రవర్తనను అనుకూలీకరించండి

ఆజ్యూర్ డెవలపర్ CLIను ఉత్తమ అభివృద్ధి మరియు డిప్లాయ్‌మెంట్ వర్క్‌ఫ్లోలకి కలిపి ఉండటానికి అన్ని అంశాలను ఈ సమగ్ర గైడ్ కవర్ చేస్తుంది.

## ఆజ్ ప్రాజెక్టులో AI ఏజెంట్లను అర్థం చేసుకోవడం

మీరు AI ఏజెంట్లకు కొత్త అయితే, ఆజ్ ప్రపంచంలో వాటిని ఎలా చూడాలో సులభంగా అందించే మార్గం ఇది.

### ఏజెంట్ అంటే ఏమిటి?

ఏజెంట్ అనేది ఒక సాఫ్ట్వేర్ భాగం, ఇది ఒక అభ్యర్థనను స్వీకరించి, దానిపై తర్కం చేసుకుని చర్యలను తీసుకుంటుంది—బహుళంగా ఒక AI మోడల్‌ను పిలవడం, డేటా చూసటం లేదా ఇతర సేవలను రాబడటం. ఆజ్ ప్రాజెక్టులో, ఏజెంట్ మీ వెబ్ ఫ్రంట్‌ఎండ్ లేదా API బ్యాకెండ్ alongside ఉన్న మరో **సేవ** మాత్రమే.

### ఏజెంట్లు ఆజ్ ప్రాజెక్ట్ నిర్మాణంలో ఎలా సరిపోతాయి

azd ప్రాజెక్టు మూడు పొరలు కలిగి ఉంటుంది: **ఇన్‌ఫ్రాస్ట్రక్చర్**, **కోడ్**, మరియు **కాన్ఫిగరేషన్**. ఏజెంట్లు ఈ పొరలలో ఇతర సేవలలా కనెక్ట్ అవుతాయి:

| పొర | సంప్రదాయ యాప్ కోసం ఇది చేస్తుంది | ఏజెంట్ కోసం ఇది చేస్తుంది |
|-------|-------------------------------------|---------------------------|
| **ఇన్‌ఫ్రాస్ట్రక్చర్** (`infra/`) | వెబ్ యాప్ మరియు డేటాబేస్‌ను ప్రొవిజన్ చేస్తుంది | AI మోడల్ ఎండ్‌పాయింట్, సెర్చ్ ఇండెక్స్, లేదా ఏజెంట్ హోస్ట్‌ను ప్రొవిజన్ చేస్తుంది |
| **కోడ్** (`src/`) | మీ ఫ్రంట్‌ఎండ్ మరియు API సోర్స్ కోడ్‌ను కలిగి ఉంటుంది | మీ ఏజెంట్ లాజిక్ మరియు ప్రాంప్ట్ నిర్వచనాలను కలిగి ఉంటుంది |
| **కాన్ఫిగరేషన్** (`azure.yaml`) | మీ సేవలు మరియు వాటి హోస్టింగ్ టార్గెట్లను జాబితా చేస్తుంది | మీ ఏజెంట్‌ను ఒక సేవగా జాబితా చేస్తుంది, దాని కోడ్ మరియు హోస్ట్‌ను సూచిస్తూ |

### `azure.yaml` యొక్క పాత్ర

మీరు ఇప్పుడు సింటాక్స్‌ను ముకునే అవసరం లేదు. భావనాత్మకంగా, `azure.yaml` అనేది azdకి మీరు చెబుతున్న ఫైల్: *"ఇవి నా అప్లికేషన్‌ తయారు చేస్తున్న సేవలు, మరియు వాటి కోడ్ ఎక్కడుంది."*

మీ ప్రాజెక్టులో AI ఏజెంట్ ఉంటే, `azure.yaml` פשוט ఆ ఏజెంట్ ను ఒక సేవగా జాబితా చేస్తుంది. తరువాత azd సరైన ఇన్‌ఫ్రాస్ట్రక్చర్ (Microsoft Foundry Models ఎండ్‌పాయింట్ లేదా ఏజెంట్ హోస్ట్ చేసే కంటైనర్ యాప్ వంటి) ప్రొవిజన్ చేసి, మీ ఏజెంట్ కోడ్‌ను పంపిణీ చేస్తుంది—వెబ్ యాప్ లేదా API కోసం ఎలా చేస్తే అంతేలా.

అంటే, నేర్చుకోవడానికి కొత్తగా ఏమీ లేదు. మీరు azd వెబ్ సర్వీస్‌ను ఎలా నిర్వహిస్తుందో అర్ధం చేసుకుంటే, అది ఏజెంట్‌ను ఎలా నిర్వహిస్తుందో మీరు ఇప్పటికే అర్థం చేసుకున్నారు.

## కాన్‌ఫిగరేషన్ హైరార్కీ

azd వద్ద ఒకే సర్వత్రా ఓవర్లే కాకుండా, వేరే వేరే కాన్ఫిగరేషన్ ఉపరితళాలు ఉన్నాయి:
- **గ్లోబల్ యూజర్ ప్రిఫరెన్సెస్**: `~/.azd/config.json`, `azd config` ద్వారా నిర్వహించబడుతుంది.
- **ప్రాజెక్ట్ నిర్వచనం**: `azure.yaml` సేవలు, మౌలిక వసతులు, మరియు హూక్‌లను నిర్దేశిస్తుంది.
- **స్థానిక పర్యావరణ ఎంపిక**: `.azure/config.json`.
- **ప్రతి పర్యావరణ విలువలు**: `.azure/<name>/.env`, `azd env` ద్వారా నిర్వహించబడతాయి; అదనపు సెట్టింగులు ఆ పర్యావరణపు `config.json`లో ఉంటాయి.
- **ఫ్లాగ్లు మరియు ప్రక్రియ వేరియబుల్స్**: ఒక నిర్దిష్ట ఆదేశం/ప్రదాత ద్వారా మద్దతు ఇచ్చిన సెట్టింగులను మాత్రమే ఓవర్‌రైడ్ చేస్తాయి.

ఒక యాదృచ్ఛిక `azd env set` విలువ స్వయంచాలకంగా మౌలిక పారామితి లేదా అమర్చబడిన అప్లికేషన్ సెట్టింగ్ కాకపోవచ్చు. దానిని పారామితి ఫైల్, మద్దతు ఉన్న సేవ కాన్ఫిగరేషన్ లేదా హూక్‌లో స్పష్టంగా సూచించండి.

## గ్లోబల్ కాన్ఫిగరేషన్

### గ్లోబల్ డిఫాల్ట్స్ సెట్ చేయడం
```bash
# Set default subscription
azd config set defaults.subscription "12345678-1234-1234-1234-123456789abc"

# Set default location
azd config set defaults.location "eastus2"

# View all global configuration
azd config show

# Remove a configuration
azd config unset defaults.location
```

### సాధారణ గ్లోబల్ సెట్టింగులు
```bash
# Discover supported settings instead of inventing configuration keys
azd config options
azd config list-alpha

# Explicit opt-in only: use Azure CLI credentials rather than azd's default login
azd config set auth.useAzCliAuth true
# Restore azd's default credential behavior
azd config unset auth.useAzCliAuth

# Use per-command flags for supported behavior
azd show --output json
azd deploy --timeout 1800   # seconds; stops waiting, not the Azure-side deployment
```

## 🏗️ ప్రాజెక్ట్ కాన్ఫిగరేషన్

### azure.yaml నిర్మాణం
`azure.yaml` ఫైల్ మీ azd ప్రాజెక్ట్ హృదయం:

```yaml
# Minimum configuration
name: my-awesome-app
metadata:
  template: my-template@1.0.0

# Service definitions
services:
  # Frontend service
  web:
    project: ./src/web              # Source code location
    language: js                    # Programming language
    host: appservice               # Azure service type
    dist: dist                     # Build output directory
    
  # Backend API service  
  api:
    project: ./src/api
    language: python
    host: containerapp
    docker:
      context: .
      path: Dockerfile
    
# Infrastructure configuration
infra:
  provider: bicep                   # Infrastructure provider
  path: ./infra                    # Infrastructure code location

# Deployment hooks
hooks:
  preprovision:                    # Before infrastructure deployment
    shell: sh
    run: |
      echo "Preparing infrastructure..."
      ./scripts/validate-config.sh
      
  postprovision:                   # After infrastructure deployment
    shell: pwsh
    run: |
      Write-Host "Infrastructure deployed successfully"
      ./scripts/setup-database.ps1
      
  predeploy:                       # Before application deployment
    shell: sh
    run: |
      echo "Building application..."
      npm run build
      
  postdeploy:                      # After application deployment
    shell: sh
    run: |
      echo "Running post-deployment tests..."
      npm run test:integration

# Pipeline configuration
pipeline:
  provider: github                 # CI/CD provider
  variables:
    - AZURE_CLIENT_ID
    - AZURE_TENANT_ID
  secrets:
    - AZURE_CLIENT_SECRET
```

ఇది **ప్రాజెక్ట్ నిర్వచన ఉదాహరణ**, ఒక అందించిన స్టార్టర్ కాదు. దీనిని నడపడానికి ముందుగా సూచించిన సోర్స్ డైరెక్టరీలు, హుక్ స్క్రిప్టులు, ప్యాకేజీ స్క్రిప్టులు మరియు సరిపోలిన `infra/main.bicep`/`main.parameters.json` లక్షణాలను సృష్టించండి. డేటాబేసులు మౌలిక వసతులలో మాత్రమే ఉండాలి; `postgres` అంతర్గత సేవ అతిథి కాదు. మౌలిక పారామితులు ప్రొవైడర్ యొక్క పారామితి ఫైల్‌లో ఉండాలి, `infra.parameters` కాదు.

### సేవా కాన్ఫిగరేషన్ ఎంపికలు

#### హోస్ట్ రకాల
```yaml
services:
  web-static:
    host: staticwebapp           # Azure Static Web Apps
    
  web-dynamic:
    host: appservice            # Azure App Service
    
  api-containers:
    host: containerapp          # Azure Container Apps
    
  api-functions:
    host: function              # Azure Functions
    
  api-spring:
    host: springapp             # Azure Spring Apps
```

#### భాషా-ప్రత్యేక నిర్మాణ హూక్స్

కింది సర్వీస్ భాగాలు హూక్‌లను చూపుతాయి; వాటిని ప్రతీ సేవ యొక్క నిజమైన `project` మరియు `host`తో విలీనం చేయండి. `buildCommand` మరియు `startCommand` సాధారణ azd సేవ లక్షణాలు కాదు. ప్రారంభాన్ని అప్లికేషన్, Dockerfile, లేదా హోస్ట్ మౌలిక వసతుల్లో కాన్ఫిగర్ చేయండి.

```yaml
services:
  node-app:
    project: ./src/node
    host: appservice
    language: js
    hooks:
      prepackage:
        shell: sh
        run: npm run build
    
  python-app:
    project: ./src/python
    host: appservice
    language: python
    
  dotnet-app:
    project: ./src/dotnet
    host: appservice
    language: csharp
    
  java-app:
    project: ./src/java
    host: appservice
    language: java
```

## 🌟 పర్యావరణ నిర్వహణ

### పర్యావరణాలు సృష్టించడం
```bash
# Create a new environment
azd env new development

# Create with specific location
azd env new staging --location "westus2"

# Create from template
azd env new production --subscription "prod-sub-id" --location "eastus"
```

### పర్యావరణ కాన్ఫిగరేషన్
కోర్ పర్యావరణ విలువలు `.azure/<env-name>/.env`లో ఉంటాయి, వీటిలో `AZURE_ENV_NAME`, `AZURE_SUBSCRIPTION_ID`, మరియు `AZURE_LOCATION` ఉన్నాయి. అదనపు పర్యావరణ JSON సెట్టింగుల కోసం `azd env config get/set`ను ఉపయోగించండి. క్రింది JSON **సంకల్పనాత్మక అప్లికేషన్ స్థితి**, azd కాన్ఫిగ్ స్కీము కాదు; దాన్ని azd ఫైళ్లలో కాపీ చేయవద్దు:

```json
{
  "version": 1,
  "environmentName": "development",
  "subscriptionId": "12345678-1234-1234-1234-123456789abc",
  "location": "eastus2",
  "resourceGroupName": "rg-myapp-dev-eastus2",
  "services": {
    "web": {
      "resourceId": "/subscriptions/.../resourceGroups/.../providers/Microsoft.Web/sites/web-abc123",
      "endpoints": ["https://web-abc123.azurewebsites.net"]
    },
    "api": {
      "resourceId": "/subscriptions/.../resourceGroups/.../providers/Microsoft.App/containerApps/api-def456",
      "endpoints": ["https://api-def456.azurecontainerapps.io"]
    }
  }
}
```

### పర్యావరణ వేరియబుల్స్

**సాధారణ పాఠ్యం ప్రదర్శన మాత్రమే.** సాధారణ `azd env set` విలువలు `.azure/<name>/.env`లో వ్రాయబడతాయి మరియు చదవు ఆదేశాలతో ప్రింట్ చేయవచ్చు. ఉదాహరణ API కీని నిజమైన సరిజోడుగా ఉపయోగించవద్దు. రహస్యాల కోసం, `azd env set-secret` మరియు స్పష్టమైన రన్‌టైమ్ వైరింగ్‌ను ఉపయోగించండి.

```bash
# Set environment-specific variables
azd env set DATABASE_URL "postgresql://user:pass@host:5432/db"
azd env set API_KEY "secret-api-key"
azd env set DEBUG "true"

# View environment variables
azd env get-values

# Expected output:
# DATABASE_URL=postgresql://user:pass@host:5432/db
# API_KEY=secret-api-key
# DEBUG=true

# Remove environment variable
azd env unset DEBUG

# Verify removal
azd env get-values | grep DEBUG
# (should return nothing)
```

### పర్యావరణ టెంప్లేట్లు
స్థిరమైన సెటప్ కోసం ప్రాజెక్ట్ రూట్‌లో **రహస్య రహిత, మాన్యువల్‌గా నిర్వహించే** `.env.example`ని సృష్టించండి. azd స్వయంచాలకంగా `env.template` పేరుతో ఫైల్ లొడ్ చేయదు:
```bash
# Required variables
AZURE_SUBSCRIPTION_ID=
AZURE_LOCATION=

# Application settings
DATABASE_NAME=
API_BASE_URL=
STORAGE_ACCOUNT_NAME=

# Optional development settings
DEBUG=false
LOG_LEVEL=info
```

### ఒక జట్టులో పర్యావరణాలు పంచుకోవడం

ఒక ప్రాజెక్టుపై ఇద్దరికి పైగా పని చేసే సమయం, **ఏది రెపోతో కలిసి ప్రయాణిస్తుంది మరియు ఏది స్థానికంగా ఉంటుంది** అని ఒప్పుకోవాలి. azd ప్రతి పర్యావరణాన్ని `.azure/` ఫోల్డర్ కింద ఉంచుతుంది, మరియు అందులోని అన్నీ కమిట్ చేయకూడదు.

**`.azure/`లో ఏముంది:**

```
.azure/
├── config.json              # which env is currently selected (local)
└── <env-name>/
    ├── config.json          # additional environment settings
    └── .env                 # subscription, location, outputs; may contain secrets!
```

**ఏమైన gitignore చేయాలి.** azd యొక్క డిఫాల్ట్ `.gitignore` ఇప్పటికే `.azure/` ను తప్పిస్తుంది. ఆ విధంగా ఉంచండి—`.env` ఫైళ్లలో రహస్యాలు ఉండొచ్చు, మరియు వనరుల IDలు వాటిని ఏర్పాటు చేసిన వ్యక్తికి ప్రత్యేకమైనవే. ప్రతి సహచరుడు వారి **కొత్త** ఎన్‌విరాన్మెంట్ స్థానికంగా సృష్టిస్తారు:

```bash
# Every developer runs this once to get their own isolated environment
azd env new dev-alice
azd up
```

**ఎన్‌విరాన్మెంట్ల మధ్య మార్పిడి చేయడం.** అనేక ఎన్‌విరాన్మెంట్లను నిర్వహించే డెవలపర్ ఆపరేట్ చేసే ముందు సంబంధించిన క్రియలను ఎంచుకుంటాడు:

```bash
azd env list                 # see all local environments and which is default
azd env select staging       # make 'staging' the active environment
azd env get-values           # confirm you're pointed at the right one
```

**జట్టు వారికి గోప్యమయిన కాని డిఫాల్ట్ విలువలను అందించడం.** క‌మిట్ చేసినప్పుడు `.env.example` ని నిర్లక్ష్యం చేయబడిన `.azure/` డైరక్టరీలో కాకుండా ఉంచండి. కొత్త స‌హ‌కారిణులు దీన్ని ఒక స్థానిక నిర్లక్ష్య ఫైల్‌గా కాపీ చేసుకుని, విలువలు నింపి, స్పష్టంగా `azd env set --file <local-file>` తో దిగుమతి చేసుకుంటారు. పనిచేసే వాతావరణంపై ఖాళీ ప్లేస్‌హోల్డర్లను దిగుమతి చేయవద్దు.

**CI/CD లో వాతావరణాలు.** పైప్‌లైన్లు మీ స్థానిక `.azure/` ఫోల్డర్‌ను చదవవు. దాని బదులుగా, వాతావరణ విలువలను పైప్‌లైన్ వేరియబుల్స్/సీక్రెట్లుగా అందించండి, మరియు azd వాటిని ప్రాసెస్ వాతావరణం నుండి చదివుతుంది:

```bash
# In CI, azd reads these from the environment, not from .azure/
export AZURE_ENV_NAME=production
export AZURE_LOCATION=eastus2
export AZURE_SUBSCRIPTION_ID="<sub-id>"
azd provision --no-prompt
azd deploy --no-prompt
```

> **సాధారణ నియమం:** ఇన్‌ఫ్రాస్ట్రక్చర్ కోడ్ (`infra/`, `azure.yaml`) Git లో పంచుకుంటారు; వాతావరణ *స్థితి మరియు రహస్యాలు* (`.azure/`) అభివృద్ధిదారుడు మరియు పైప్‌లైన్ ప్ర‌త్యేకంగా ఉంటాయి. `azd pipeline config` మీకు ఆటోమేటిగ్గా పైప్‌లైన్ వేరియబుల్స్‌ను సెట్ చేస్తుంది.

## 🔐 సాక్ష్యీకరణ కాన్ఫిగరేషన్

### Azure CLI ఇంటిగ్రేషన్
```bash
# Explicit opt-in; NOT the default
azd config set auth.useAzCliAuth true

# Login with specific tenant
az login --tenant "<tenant-id>"

# Set default subscription
az account set --subscription "<subscription-id>"
```

### సర్వీస్ ప్రిన్సిపల్ సాక్ష్యీకరణ
CI/CD పైప్‌లైన్ల కోసం:
```bash
# Set environment variables
export AZURE_CLIENT_ID="your-client-id"
export AZURE_CLIENT_SECRET="your-client-secret"
export AZURE_TENANT_ID="your-tenant-id"

# Authenticate azd explicitly (prefer pipeline federation over a long-lived secret)
azd auth login --client-id "$AZURE_CLIENT_ID" \
  --client-secret "$AZURE_CLIENT_SECRET" --tenant-id "$AZURE_TENANT_ID"
```

### మేనేజ్డ్ ఐడెంటిటీ
Azure-హోస్టెడ్ వాతావరణాల కోసం:
```bash
# Enable managed identity authentication
azd auth login --managed-identity
# Alternative: choose an identity assigned to the host by client ID
azd auth login --managed-identity --client-id "<managed-identity-client-id>"
```

## 🏗️ ఇన్‌ఫ్రాస్ట్రక్చర్ కాన్ఫిగరేషన్

### బైసిప్ పారామీటర్లు
ఇన్‌ఫ్రాస్ట్రక్చర్ పారామీటర్లను `infra/main.parameters.json` లో కాన్ఫిగర్ చేయండి:
```json
{
  "$schema": "https://schema.management.azure.com/schemas/2019-04-01/deploymentParameters.json#",
  "contentVersion": "1.0.0.0",
  "parameters": {
    "environmentName": {
      "value": "${AZURE_ENV_NAME}"
    },
    "location": {
      "value": "${AZURE_LOCATION}"
    },
    "appServiceSkuName": {
      "value": "B1"
    },
    "databaseSkuName": {
      "value": "Standard_B1ms"
    }
  }
}
```

### టెర్రాఫార్మ్ కాన్ఫిగరేషన్
టెర్రాఫార్మ్ ప్రాజెక్టుల కోసం, azd `infra/main.tfvars.json`లో ప్లేస్‌హోల్డర్లను మార్చుతుంది. ఈ పేర్లు ప్రకటించిన టెర్రాఫార్మ్ ఇన్‌పుట్ వేరియబుల్స్‌కి సరిపోయేందుకు తప్పనిసరి:
```json
{
  "environment_name": "${AZURE_ENV_NAME}",
  "location": "${AZURE_LOCATION}",
  "app_service_sku": "B1"
}
```

## 🚀 డిప్లాయ్‌మెంట్ కాన్ఫిగరేషన్

### బిల్డ్ కాన్ఫిగరేషన్
```yaml
# In azure.yaml
services:
  web:
    project: ./src/web
    host: appservice
    language: js
    dist: build
    hooks:
      prepackage:
        shell: sh
        run: |
          set -e
          NODE_ENV=production REACT_APP_API_URL="$API_URL" npm run build:prod
    
  api:
    project: ./src/api
    host: appservice
    language: python
    hooks:
      prepackage:
        shell: sh
        run: |
          set -e
          python -m pip install -r requirements.txt
          PYTHONPATH=src python -m pytest tests/
```

### డాకర్ కాన్ఫిగరేషన్
```yaml
services:
  api:
    project: ./src/api
    host: containerapp
    docker:
      context: .
      path: Dockerfile
      buildArgs:
        - NODE_ENV=production
        - API_VERSION=v1.0.0
```
పాథ్లు సర్వీస్ ప్రాజెక్టుకు మీరు సంబంధితంగా ఉంటాయి. డాకర్‌ఫైల్ ఉపయోగించే ఏమైనా `ARG` విలువలను ప్రకటించాలి. బహుబంధ దశ బిల్డ్ కోసం, డిప్లాయ్ చేయదగిన దశను చివరిగా ఉంచండి లేదా కస్టమ్ ప్యాకేజింగ్ వర్క్‌ఫ్లో ఉపయోగించండి; సమీక్షించిన స్కీమాలో `docker.target` ఒక మద్దతు పొందిన గుణం కాదిది.

## 🔧 అభివృద్ధి కాన్ఫిగరేషన్

### కస్టమ్ రిసోర్స్ నేమింగ్
```yaml
# azure.yaml fragment: override resource-group discovery where appropriate
resourceGroup: rg-${AZURE_ENV_NAME}
```

బైసిప్/టెర్రాఫార్మ్ లో నిజమైన వనరు పేర్లను నిర్వచించండి మరియు వనరు-గ్రూప్ సృష్టి ఈ సెట్టింగ్‌తో స్థిరంగా ఉంచండి. సాధారణ `naming.storageAccount` లేదా `naming.keyVault` కాన్ఫిగరేషన్ కీలు లేవు.

### నెట్‌వర్క్ కాన్ఫిగరేషన్
```json
{
  "vnetAddressPrefix": { "value": "10.0.0.0/16" },
  "subnetAddressPrefix": { "value": "10.0.1.0/24" },
  "enablePrivateEndpoints": { "value": true }
}
```

ఈ **ఉదాహరణ పారామీటర్ ఎంట్రీలను** `infra/main.parameters.json` లో `parameters` కింద విలీనం చేసి, బైసిప్ లో సరిపోయే పారామీటర్లను ప్రకటించి మరియు వినియోగించండి. అవి స్వయంగా ఏమీ చేయవు.

### మానిటరింగ్ కాన్ఫిగరేషన్
అప్లికేషన్ ఇన్సైట్స్ మరియు లాగ్ అనాలిటిక్స్ ను బైసిప్/టెర్రాఫార్మ్ లో ఏర్పాటు చేసి, మీ SDK లో అప్లికేషన్ టెలిమెట్రీని కాన్ఫిగర్ చేయండి. ఈ వనరులను సృష్టించే సామాన్యమైన టాప్-లెవల్ `monitoring` బ్లాక్ `azure.yaml` లో లేదు. [మానిటరింగ్ ఇన్‌ఫ్రాస్ట్రక్చర్](../chapter-04-infrastructure/provisioning.md#-monitoring-and-observability) చూడండి.

## 🎯 వాతావరణ-ప్రత్యేక కాన్ఫిగరేషన్లు

### అభివృద్ధి వాతావరణం
```bash
# .azure/development/.env
DEBUG=true
LOG_LEVEL=debug
ENABLE_HOT_RELOAD=true
MOCK_EXTERNAL_APIS=true
```

### స్టేజింగ్ వాతావరణం
```bash
# .azure/staging/.env
DEBUG=false
LOG_LEVEL=info
ENABLE_MONITORING=true
USE_PRODUCTION_APIS=true
```

### ఉత్పత్తి వాతావరణం
```bash
# .azure/production/.env
DEBUG=false
LOG_LEVEL=error
ENABLE_MONITORING=true
ENABLE_SECURITY_HEADERS=true
```

## 🔍 కాన్ఫిగరేషన్ ధృవీకరణ

### కాన్ఫిగరేషన్‌ను ధృవీకరించండి
```bash
# Inspect supported global settings and current project
azd config options
azd show

# Test environment variables
azd env get-values

# Validate infrastructure
azd provision --preview
```

### కాన్ఫిగరేషన్ స్క్రిప్టులు
`scripts/`లో ధృవీకరణ స్క్రిప్టులను సృష్టించండి:

```bash
#!/bin/bash
# scripts/validate-config.sh

echo "Validating configuration..."

# Check required environment variables
if [ -z "$AZURE_SUBSCRIPTION_ID" ]; then
  echo "Error: AZURE_SUBSCRIPTION_ID not set"
  exit 1
fi

# Ask azd to load the project (not full schema or infrastructure validation)
if ! azd show --output json; then
  echo "Error: Could not load the azd project"
  exit 1
fi

echo "Configuration validation passed!"
```

## 🎓 ఉత్తమ ఆచారాలు

### 1. ఎన్విరాన్‌మెంట్ వేరియబుల్స్‌ను ఉపయోగించండి
```yaml
# Good: Use environment variables
database:
  connectionString: ${DATABASE_CONNECTION_STRING}

```

సున్నితమైన విలువలను హార్డ్‌కోడ్ చేయడం మానుకోండి (వివరణాత్మక కాన్ఫిగరేషన్ వేరువేరు, అదే ఫైల్లో రెండవ `database` కీ కాదు):

```yaml
# Avoid: Hardcode sensitive values
database:
  connectionString: "Server=myserver;Database=mydb;User=myuser;Password=mypassword"
```

### 2. కాన్ఫిగరేషన్ ఫైళ్లను సవ్యంగా ఏర్పాటు చేయండి
```
.azure/
├── config.json              # Global project config
├── development/
│   ├── config.json         # Dev environment config
│   └── .env                # Dev environment variables
├── staging/
│   ├── config.json         # Staging environment config
│   └── .env                # Staging environment variables
└── production/
    ├── config.json         # Production environment config
    └── .env                # Production environment variables
```

### 3. వెర్షన్ కంట్రోల్ పరామర్శలు
```bash
# .gitignore
.azure/*/config.json         # Environment configs (contain resource IDs)
.azure/*/.env               # Environment variables (may contain secrets)
.env                        # Local environment file
```

### 4. కాన్ఫిగరేషన్ డాక్యుమెంటేషన్
మీ కాన్ఫిగరేషన్‌ను `CONFIG.md`లో డాక్యుమెంట్ చేయండి:
```markdown
# Configuration Guide

## Required Environment Variables
- `DATABASE_CONNECTION_STRING`: Connection string for the database
- `API_KEY`: API key for external service
- `STORAGE_ACCOUNT_KEY`: Azure Storage account key

## Environment-Specific Settings
- Development: Uses local database, debug logging enabled
- Staging: Uses staging database, info logging
- Production: Uses production database, error logging only
```

## 🎯 పాఠ్యచర్యల ప్రాక్టీస్ వ్యాయామాలు

### వ్యాయామం 1: బహుఎన్విరాన్‌మెంట్ కాన్ఫిగరేషన్ (15 నిమిషాలు)

**గోల్**: మూడు స్థానిక ఎన్విరాన్‌మెంట్‌లను భిన్నమైన విలువలతో సృష్టించి కాన్ఫిగర్ చేయండి. ఒక ప్రారంభించిన ప్రాజెక్టులో ప్రారంభించండి; ఇవి ఇప్పటికే ఉన్నట్లయితే ఉపయోగించని పేరులను వాడండి. ఈ అప్లికేషన్-ప్రత్యేక విలువలు టెలిమేట్రీ/రన్‌టైమ్ సెట్టింగ్స్‌ను మార్చవు మీరు మీ టెంప్లేట్ వాటిని ఉపయోగించే వరకు.

```bash
# Create development environment
azd env new dev
azd env set LOG_LEVEL debug
azd env set ENABLE_TELEMETRY false
azd env set APP_INSIGHTS_SAMPLING 100

# Create staging environment
azd env new staging
azd env set LOG_LEVEL info
azd env set ENABLE_TELEMETRY true
azd env set APP_INSIGHTS_SAMPLING 50

# Create production environment
azd env new production
azd env set LOG_LEVEL error
azd env set ENABLE_TELEMETRY true
azd env set APP_INSIGHTS_SAMPLING 10

# Verify each environment
azd env select dev && azd env get-values
azd env select staging && azd env get-values
azd env select production && azd env get-values
```

**విజయ ప్రమాణాలు:**
- [ ] మూడు ఎన్విరాన్‌మెంట్లు విజయవంతంగా సృష్టించబడ్డాయి
- [ ] ప్రతి ఎన్విరాన్‌మెంట్‌కు ప్రత్యేక కాన్ఫిగరేషన్ ఉంది
- [ ] లోపాలేమీ లేకుండా ఎన్విరాన్‌మెంట్ల మధ్య మార్పు చేయగలగాలి
- [ ] `azd env list` మూడు ఎన్విరాన్‌మెంట్లన్నింటినీ చూపిస్తుంది

### వ్యాయామం 2: కీ వాల్ట్ సీక్రెట్ సూచనలు (10-20 నిమిషాలు)

**గోల్**: సాదాసీదా పాఠంతో కాకుండా కీ వాల్ట్ సూచనని నిల్వ చేయండి. **ప్రారంభం:** ఒక ప్రారంభించిన ఎన్విరాన్‌మెంట్, Azure సైన్-ఇన్, మరియు ఒక కీ వాల్ట్‌పై డమ్మీ సీక్రెట్ సృష్టించడం/చదవడం చేసే అనుమతులతో ప్రాప్యత. వాల్ట్ ఆపరేషన్లు ఛార్జిలు తీసుకోవచ్చు.

```bash
# Follow the interactive prompts; use a dummy training value, not a production key
azd env set-secret TRAINING_API_KEY

# Set non-secret config
azd env set DB_HOST "mydb.postgres.database.azure.com"
azd env set DB_NAME "production_db"

# Inspect .azure/<environment>/.env locally: TRAINING_API_KEY should
# contain an azd Key Vault reference, not the dummy secret text.
# Do not print resolved values in CI or shared terminal logs.
```

**విజయ ప్రమాణాలు:**
- [ ] ఇంటరాక్టివ్ కమాండ్ సెలెక్ట్ చేసిన వాల్ట్ మరియు సీక్రెట్ సూచనని చూపిస్తుంది
- [ ] స్థానిక `.env` డమ్మీ సీక్రెట్ కాకుండా సూచనను కలిగి ఉంటుంది
- [ ] రన్‌టైమ్ ఐడెంటిటీ/RBAC మరియు వినియోగాన్ని ఇప్పటికీ కాన్ఫిగర్ చేయవలసినది అని వివరణ ఇవ్వగలగాలి

**సాధారణ సమస్యలు:** 403 తప్పకుండా సరైన వాల్ట్ డేటా-ప్లేన్ పాత్ర మరియు ప్రచారం సమయాన్ని అవసరం; `azd env set ... --secret` సరైన కమాండ్ కాదు. సాధారణ `get-values`/`get-value` అవుట్పుట్‌ను సవరించినట్లుగా పరిగణించకూడదు. ట్రైనింగ్ సూచనను `azd env unset TRAINING_API_KEY` తో తీసివేయండి; ఇది వాల్ట్ సీక్రెట్‌ను తొలగించదు, మీరు సృష్టించిందేనంటే వేరుగా శుభ్రపరచాలి.

## తరువాతి దశలు

- [మీ మొదటి ప్రాజెక్టు](../chapter-01-foundation/first-project.md) - ప్రాక్టీస్‌లో కాన్ఫిగరేషన్ వర్తించండి
- [డిప్లాయ్‌మెంట్ గైడ్](../chapter-04-infrastructure/deployment-guide.md) - డిప్లాయ్‌మెంట్ కోసం కాన్ఫిగరేషన్ ఉపయోగించండి
- [ప్రొవిషనింగ్ రీసోర్సులు](../chapter-04-infrastructure/provisioning.md) - ఉత్పత్తికి సిద్ధమైన కాన్ఫిగరేషన్‌లు

## సూచనలు

- [azd కాన్ఫిగరేషన్ రిఫరెన్స్](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/reference)
- [azure.yaml స్కీమా](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-schema)
- [ఎన్విరాన్‌మెంట్ వేరియబుల్స్](https://learn.microsoft.com/azure/developer/azure-developer-cli/manage-environment-variables)

---

**అధ్యాయం నావిగేషన్:**
- **📚 కోర్సు హోమ్**: [AZD For Beginners](../../README.md)
- **📖 ప్రస్తుత అధ్యాయం**: అధ్యాయం 3 - కాన్ఫిగరేషన్ & ప్రామాణీకరణ
- **⬅️ ముందు**: [మీ మొదటి ప్రాజెక్ట్](../chapter-01-foundation/first-project.md)
- **➡️ తదుపరి అధ్యాయం**: [అధ్యాయం 4: ఇన్‌ఫ్రాస్ట్రక్చర్ యాజమాన్యం](../chapter-04-infrastructure/deployment-guide.md)
- **తదుపరి పాఠం**: [ప్రామాణీకరణ & భద్రత](authsecurity.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->