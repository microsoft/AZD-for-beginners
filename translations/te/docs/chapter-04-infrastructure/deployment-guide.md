# డిప్లాయ్‌మెంట్ గైడ్ - AZD డిప్లాయ్‌మెంట్‌లలో ప్రావీణ్యం

**అధ్యాయాల నావిగేషన్:**
- **📚 కోర్సు హోమ్**: [ప్రారంభకుల కోసం AZD](../../README.md)
- **📖 ప్రస్తుత అధ్యాయం**: అధ్యాయం 4 - కోడ్‌గా మౌలిక సదుపాయాలు మరియు డిప్లాయ్‌మెంట్
- **⬅మునుపటి అధ్యాయం**: [అధ్యాయం 3: కాన్ఫిగరేషన్](../chapter-03-configuration/configuration.md)
- **➡తదుపరి**: [వనరుల ప్రొవిజనింగ్](provisioning.md)
- **🧩 ఈ అధ్యాయంలో కూడా**: [మీ స్వంత టెంప్లేట్‌ను రూపొందించడం](custom-templates.md)
- **🚀 తదుపరి అధ్యాయం**: [అధ్యాయం 5: బహుళ-ఏజెంట్ AI పరిష్కారాలు](../../examples/retail-scenario.md)

## పరిచయం

> పరిశీలించిన తేదీ: `azd 1.37.2` (నవంబర్ 2026). ఆదేశాలు Bashను ఉపయోగిస్తాయి; JSON ఉదాహరణలకు `jq`. స్పష్టంగా ప్రారంభించిన todo వ్యాయామం మినహా, అధునాతన ఉదాహరణలు **ఇంటిగ్రేషన్ భాగాలు**: మీరు స్వయంగా సోర్స్, మౌలిక సదుపాయాలు, పరీక్షలు, స్క్రిప్ట్‌లను అందించాలి. ఈ సమీక్షలో Azure డిప్లాయ్‌మెంట్‌లు ఏవీ అమలు చేయలేదు.

ఈ సమగ్ర గైడ్‌లో Azure Developer CLIని ఉపయోగించి అప్లికేషన్‌లను డిప్లాయ్ చేయడం గురించి తెలుసుకోవాల్సిన ప్రతిదీ ఉంది—ఒకే ప్రాథమిక ఆదేశం నుంచి కస్టమ్ హుక్స్, బహుళ ఎన్విరాన్‌మెంట్‌లు, CI/CD ఇంటిగ్రేషన్‌తో కూడిన అధునాతన ప్రొడక్షన్ సందర్భాల వరకు. ఆచరణాత్మక ఉదాహరణలు, ఉత్తమ పద్ధతులతో పూర్తి డిప్లాయ్‌మెంట్ జీవితచక్రంలో ప్రావీణ్యం సంపాదించండి.

## అభ్యసన లక్ష్యాలు

ఈ గైడ్‌ను పూర్తి చేసిన తర్వాత, మీరు:
- Azure Developer CLI డిప్లాయ్‌మెంట్ ఆదేశాలు, వర్క్‌ఫ్లోలన్నింటిలో ప్రావీణ్యం సంపాదిస్తారు
- ప్రొవిజనింగ్ నుంచి మానిటరింగ్ వరకు పూర్తి డిప్లాయ్‌మెంట్ జీవితచక్రాన్ని అర్థం చేసుకుంటారు
- డిప్లాయ్‌మెంట్‌కు ముందు, తర్వాత జరిగే ఆటోమేషన్ కోసం కస్టమ్ డిప్లాయ్‌మెంట్ హుక్స్‌ను అమలు చేస్తారు
- ఎన్విరాన్‌మెంట్‌కు ప్రత్యేకమైన పారామీటర్‌లతో బహుళ ఎన్విరాన్‌మెంట్‌లను కాన్ఫిగర్ చేస్తారు
- బ్లూ-గ్రీన్, కానరీ డిప్లాయ్‌మెంట్‌లతో సహా అధునాతన డిప్లాయ్‌మెంట్ వ్యూహాలను ఏర్పాటు చేస్తారు
- azd డిప్లాయ్‌మెంట్‌లను CI/CD పైప్‌లైన్‌లు, DevOps వర్క్‌ఫ్లోలతో అనుసంధానిస్తారు

## అభ్యసన ఫలితాలు

పూర్తి చేసిన తర్వాత, మీరు:
- azd డిప్లాయ్‌మెంట్ వర్క్‌ఫ్లోలన్నింటినీ స్వతంత్రంగా అమలు చేసి, సమస్యలను పరిష్కరించగలరు
- హుక్స్‌ను ఉపయోగించి కస్టమ్ డిప్లాయ్‌మెంట్ ఆటోమేషన్‌ను రూపొందించి అమలు చేయగలరు
- తగిన భద్రత, మానిటరింగ్‌తో ప్రొడక్షన్‌కు సిద్ధమైన డిప్లాయ్‌మెంట్‌లను కాన్ఫిగర్ చేయగలరు
- సంక్లిష్టమైన బహుళ-ఎన్విరాన్‌మెంట్ డిప్లాయ్‌మెంట్ సందర్భాలను నిర్వహించగలరు
- డిప్లాయ్‌మెంట్ పనితీరును మెరుగుపరచి, రోల్‌బ్యాక్ వ్యూహాలను అమలు చేయగలరు
- azd డిప్లాయ్‌మెంట్‌లను ఎంటర్‌ప్రైజ్ DevOps పద్ధతుల్లో అనుసంధానించగలరు

## డిప్లాయ్‌మెంట్ అవలోకనం

Azure Developer CLI అనేక డిప్లాయ్‌మెంట్ ఆదేశాలను అందిస్తుంది:
- `azd up` - పూర్తి వర్క్‌ఫ్లో (ప్రొవిజన్ + డిప్లాయ్)
- `azd provision` - సృష్టించండి/Azure వనరులను మాత్రమే నవీకరించండి
- `azd deploy` - అప్లికేషన్ కోడ్‌ను మాత్రమే డిప్లాయ్ చేయండి
- `azd package` - అప్లికేషన్‌లను బిల్డ్ చేసి ప్యాకేజ్ చేయండి

## ప్రాథమిక డిప్లాయ్‌మెంట్ వర్క్‌ఫ్లోలు

### పూర్తి డిప్లాయ్‌మెంట్ (azd up)
కొత్త ప్రాజెక్ట్‌లకు అత్యంత సాధారణమైన వర్క్‌ఫ్లో:
```bash
# Deploy everything from scratch
azd up

# Deploy with specific environment
azd up --environment production

# Configure a location for the selected environment before first provisioning
azd env set AZURE_LOCATION westus2
# SKU changes must be wired into your template's parameter file/Bicep.
azd up
```

### మౌలిక సదుపాయాలకే పరిమితమైన డిప్లాయ్‌మెంట్
మీరు Azure వనరులను మాత్రమే నవీకరించాలనుకున్నప్పుడు:
```bash
# Provision/update infrastructure
azd provision

# Provision with dry-run to preview changes
azd provision --preview

# Provisioning applies infrastructure, not an azure.yaml service selection.
# In a configured layered project, use: azd provision <layer-name>
```

### కోడ్‌కే పరిమితమైన డిప్లాయ్‌మెంట్
అప్లికేషన్‌ను త్వరగా నవీకరించడానికి:
```bash
# Deploy all services
azd deploy

# Expected output:
# Deploying services (azd deploy)
# - web: Deploying... Done
# - api: Deploying... Done
# SUCCESS: Your deployment completed in 2 minutes 15 seconds

# Deploy specific service
azd deploy web
azd deploy api

# Docker build arguments belong in azure.yaml: services.api.docker.buildArgs
# They are not an azd deploy --build-arg flag.

# Verify deployment
azd show --output json | jq '.services'
```

### ✅ డిప్లాయ్‌మెంట్ ధృవీకరణ

ఏదైనా డిప్లాయ్‌మెంట్ తర్వాత, అది విజయవంతమైందో ధృవీకరించండి:

```bash
# Inspect configured service targets and ingress URLs (not a health check)
azd show

# Test health endpoints
WEB_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
API_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')

curl -f "$WEB_URL" || { echo "❌ Web request failed"; exit 1; }
# For the todo-nodejs-mongo template, /lists exists; /health does not.
curl -f "$API_URL/lists" || { echo "❌ API request failed"; exit 1; }

# Monitor for errors (opens in browser by default)
azd monitor --logs
```

**విజయ ప్రమాణాలు:**
- ✅ `azd show` సరైన సర్వీస్ లక్ష్యాల URLలను అందిస్తుంది/URLలు
- ✅ వాస్తవ అప్లికేషన్ రూట్‌లకు చేసిన అభ్యర్థనలు ఆశించిన స్థితి, ప్రతిస్పందన బాడీని ఇస్తాయి
- గత 5 నిమిషాల్లో ఎర్రర్ లాగ్‌లు లేవు
- పరీక్ష అభ్యర్థనలకు అప్లికేషన్ స్పందిస్తుంది

## 🏗️ డిప్లాయ్‌మెంట్ ప్రక్రియను అర్థం చేసుకోవడం

### హుక్స్ కొత్తగా నేర్చుకుంటున్నారా? ఇక్కడ ప్రారంభించండి

ఒక **హుక్** అనేది డిప్లాయ్‌మెంట్ ప్రక్రియలో నిర్దిష్ట సమయంలో azd స్వయంచాలకంగా అమలు చేసే ఆదేశం—ప్రొవిజనింగ్‌కు ముందు లేదా తర్వాత, అలాగే మీ కోడ్‌ను డిప్లాయ్ చేయడానికి ముందు లేదా తర్వాత. డేటాబేస్‌లో డేటా నింపడం, మైగ్రేషన్‌లు అమలు చేయడం, అసెట్‌లను బిల్డ్ చేయడం లేదా లైవ్ యాప్‌ను త్వరితంగా పరీక్షించడం వంటి డిప్లాయ్‌మెంట్ చుట్టూ ఎప్పుడూ ఉండే చిన్న పనులను ఆటోమేట్ చేయడానికి ఇవి ఉపయోగపడతాయి.

| హుక్ | ఎప్పుడు అమలవుతుంది… | సాధారణ ఉపయోగం |
|------|-------|------------|
| `preprovision` | వనరులు సృష్టించడానికి ముందు | ముందస్తు అవసరాలను ధృవీకరించడం, రిజిస్ట్రీలోకి సైన్ ఇన్ చేయడం |
| `postprovision` | వనరులు అందుబాటులోకి వచ్చిన తర్వాత | వనరులను కాన్ఫిగర్ చేయడం, డేటాబేస్‌ను సెటప్ చేయడం |
| `predeploy` | కోడ్‌ను డిప్లాయ్ చేయడానికి ముందు | ఫ్రంట్-ఎండ్ అసెట్‌లను బిల్డ్ చేయడం, యూనిట్ పరీక్షలు అమలు చేయడం |
| `postdeploy` | కోడ్ లైవ్‌లోకి వచ్చిన తర్వాత | DB మైగ్రేషన్‌లు అమలు చేయడం, ఎండ్‌పాయింట్‌ను త్వరితంగా పరీక్షించడం |

హుక్స్ మీ `azure.yaml`లో ఉంటాయి. సాధ్యమైనంత చిన్న ఉదాహరణ ఇక్కడ ఉంది—ఇది డిప్లాయ్‌మెంట్ తర్వాత సందేశాన్ని మాత్రమే ప్రింట్ చేస్తుంది:

```yaml
# azure.yaml
hooks:
  postdeploy:
    shell: sh
    run: echo "Deployment finished! 🎉"
```

అంతే—తదుపరిసారి మీరు `azd up`అమలు చేసినప్పుడు సందేశం స్వయంచాలకంగా ప్రింట్ అవుతుంది. పూర్తి డిప్లాయ్‌మెంట్ లేకుండానే హుక్‌ను విడిగా కూడా అమలు చేయవచ్చు; పరీక్షించడానికి ఇది చాలా ఉపయోగకరం:

```bash
azd hooks run postdeploy
```

క్రింది దశల్లో వాస్తవ ప్రపంచంలో ఉపయోగించే హుక్స్ చూపబడ్డాయి (మైగ్రేషన్‌లు, పరీక్షలు, ధృవీకరణ) ప్రతి దశకు.

### దశ 1: ప్రీ-ప్రొవిజన్ హుక్స్
```yaml
# azure.yaml
hooks:
  preprovision:
    shell: sh
    run: |
      echo "Validating configuration..."
      ./scripts/validate-prereqs.sh
      
      echo "Setting up secrets..."
      ./scripts/setup-secrets.sh
```

### దశ 2: మౌలిక సదుపాయాల ప్రొవిజనింగ్
- మౌలిక సదుపాయాల టెంప్లేట్‌లను చదువుతుంది (Bicep/Terraform)
- Azure వనరులను సృష్టిస్తుంది లేదా నవీకరిస్తుంది
- నెట్‌వర్కింగ్, భద్రతను కాన్ఫిగర్ చేస్తుంది
- మానిటరింగ్, లాగింగ్‌ను సెటప్ చేస్తుంది

### దశ 3: పోస్ట్-ప్రొవిజన్ హుక్స్
```yaml
hooks:
  postprovision:
    shell: pwsh
    run: |
      Write-Host "Infrastructure ready, setting up databases..."
      ./scripts/setup-database.ps1
      
      Write-Host "Configuring application settings..."
      ./scripts/configure-app-settings.ps1
```

### దశ 4: అప్లికేషన్ ప్యాకేజింగ్
- అప్లికేషన్ కోడ్‌ను బిల్డ్ చేస్తుంది
- డిప్లాయ్‌మెంట్ ఆర్టిఫాక్ట్‌లను సృష్టిస్తుంది
- లక్ష్య ప్లాట్‌ఫారమ్ కోసం ప్యాకేజ్ చేస్తుంది (కంటైనర్‌లు, ZIP ఫైల్‌లు మొదలైనవి.)

### దశ 5: ప్రీ-డిప్లాయ్ హుక్స్
```yaml
hooks:
  predeploy:
    shell: sh
    run: |
      echo "Running pre-deployment tests..."
      npm run test:unit
      
      echo "Database migrations..."
      npm run db:migrate
```

### దశ 6: అప్లికేషన్ డిప్లాయ్‌మెంట్
- ప్యాకేజ్ చేసిన అప్లికేషన్‌లను Azure సర్వీస్‌లకు డిప్లాయ్ చేస్తుంది
- కాన్ఫిగరేషన్ సెట్టింగ్‌లను నవీకరిస్తుంది
- సర్వీస్‌లను ప్రారంభిస్తుంది/పునఃప్రారంభిస్తుంది

### దశ 7: పోస్ట్-డిప్లాయ్ హుక్స్
```yaml
hooks:
  postdeploy:
    shell: sh
    run: |
      echo "Running integration tests..."
      npm run test:integration
      
      echo "Warming up applications..."
      curl --fail "$WEB_URL/health"
```

### హుక్ ఎర్రర్‌లను నిర్వహించడం

డిఫాల్ట్‌గా, **హుక్ ఆదేశం నాన్-జీరో కోడ్‌తో ముగిస్తే, azd మొత్తం ఆపరేషన్‌ను నిలిపివేస్తుంది.** సాధారణంగా ఇదే మీకు కావాలి—మైగ్రేషన్ విఫలమైతే, తప్పులతో కూడిన యాప్‌ను విడుదల చేయకుండా డిప్లాయ్‌మెంట్ ఆగిపోవాలి. అయితే హుక్స్‌ను జాగ్రత్తగా రాయాలి.

**1. వైఫల్యాలను స్పష్టంగా, ఉద్దేశపూర్వకంగా చూపించండి.** చివరి ఆదేశం నాన్-జీరో ఎగ్జిట్ కోడ్‌ను ఇచ్చినప్పుడు హుక్ విఫలమవుతుంది. షెల్ స్క్రిప్ట్‌లలో, `set -e` ను జోడించండి; తద్వారా మొదటి విఫలమైన ఆదేశం వద్ద హుక్ ఆగుతుంది, మౌనంగా కొనసాగదు:

```yaml
hooks:
  predeploy:
    shell: sh
    run: |
      set -e                      # stop on the first error
      npm run test:unit           # if tests fail, the deploy halts here
      npm run db:migrate
```

**2. azdను ఆపకుండా హుక్ విఫలమయ్యేలా అనుమతించండి.** ముఖ్యమైనవి కాని దశల కోసం (ఐచ్ఛిక కాష్‌ను ముందుగానే నింపడం లేదా సాధ్యమైనంతవరకు నోటిఫికేషన్ పంపడం), `continueOnError: true`గా సెట్ చేయండి. azd వైఫల్యాన్ని లాగ్ చేసి, అయినా కొనసాగుతుంది:

```yaml
hooks:
  postdeploy:
    shell: sh
    continueOnError: true         # a failure here won't fail 'azd up'
    run: curl -f "$WEB_URL/warmup"
```

**3. పూర్తి అమలుకు ముందు హుక్స్‌ను విడిగా పరీక్షించండి.** మీరు `azd up` ను అమలు చేయాల్సిన అవసరం లేదు—హుక్‌ను విడిగా అమలు చేసి, త్వరగా పునరావృతంగా పరీక్షించండి:

```bash
azd hooks run predeploy          # runs the matching project/service hooks
azd hooks run postdeploy --service api
```

**4. OS-నిర్దిష్ట షెల్‌ల విషయంలో జాగ్రత్త వహించండి.** ను ఉపయోగించే హుక్‌కు దాన్ని అమలు చేసే మెషీన్‌లో PowerShell ఇన్‌స్టాల్ అయి ఉండాలి `shell: pwsh` దాన్ని అమలు చేసే మెషీన్‌లో (CI ఏజెంట్‌లతో సహా). విస్తృతమైన పోర్టబిలిటీ కోసం `shell: sh` ను ఉపయోగించండి లేదా రెండింటికీ `windows` మరియు `posix` వేరియంట్‌లను అందించండి:

```yaml
hooks:
  postprovision:
    posix:
      shell: sh
      run: ./scripts/setup.sh
    windows:
      shell: pwsh
      run: ./scripts/setup.ps1
```

> **డీబగ్గింగ్ చిట్కా:** తో ఏదైనా azd ఆదేశాన్ని అమలు చేయండి `--debug` అప్పుడు ఖచ్చితమైన హుక్ కమాండ్ లైన్, దాని పూర్తి అవుట్‌పుట్ కనిపిస్తాయి—స్థానికంగా పనిచేసి CIలో విఫలమయ్యే హుక్‌ను పరిశీలించడానికి ఇది ఎంతో ఉపయోగకరం.

## 🎛️ డిప్లాయ్‌మెంట్ కాన్ఫిగరేషన్

### సర్వీస్-నిర్దిష్ట డిప్లాయ్‌మెంట్ సెట్టింగ్‌లు
```yaml
# azure.yaml
services:
  web:
    project: ./src/web
    host: staticwebapp
    language: js
    dist: dist
    
  api:
    project: ./src/api
    host: containerapp
    language: js
    docker:
      context: .
      path: Dockerfile
    env:
      NODE_ENV: production
      API_VERSION: "1.0.0"
        
  worker:
    project: ./src/worker
    host: function
    language: js
```

### ఎన్విరాన్‌మెంట్-నిర్దిష్ట కాన్ఫిగరేషన్‌లు

ఇవి స్థానిక azd విలువలు మాత్రమే. వీటిని మౌలిక సదుపాయాలు,/రన్‌టైమ్ కాన్ఫిగరేషన్‌లకు స్పష్టంగా మ్యాప్ చేయండి. `NODE_ENV` సాధారణంగా `production` స్టేజింగ్ డిప్లాయ్‌మెంట్‌తో సహా డిప్లాయ్ చేసిన Node యాప్ కోసం ఉంటుంది; డిప్లాయ్‌మెంట్ దశలను గుర్తించడానికి ప్రత్యేక యాప్-నిర్దిష్ట వేరియబుల్‌ను ఉపయోగించండి.

```bash
# Development environment
azd env set NODE_ENV development
azd env set DEBUG true
azd env set LOG_LEVEL debug

# Staging environment
azd env new staging
azd env set NODE_ENV production
azd env set DEBUG false
azd env set LOG_LEVEL info

# Production environment
azd env new production
azd env set NODE_ENV production
azd env set DEBUG false
azd env set LOG_LEVEL error
```

## 🔧 అధునాతన డిప్లాయ్‌మెంట్ సందర్భాలు

### బహుళ-సర్వీస్ అప్లికేషన్‌లు
```yaml
# Complex application with multiple services
services:
  # Frontend applications
  web-app:
    project: ./src/web
    host: staticwebapp
  
  admin-portal:
    project: ./src/admin
    host: appservice
    
  # Backend services
  user-api:
    project: ./src/services/users
    host: containerapp
    
  order-api:
    project: ./src/services/orders
    host: containerapp
    
  payment-api:
    project: ./src/services/payments
    host: function
    
  # Background processing
  notification-worker:
    project: ./src/workers/notifications
    host: containerapp
    
  report-worker:
    project: ./src/workers/reports
    host: function
```

### బ్లూ-గ్రీన్ డిప్లాయ్‌మెంట్‌లు

**కార్యాచరణను వివరించే రూపురేఖ:** మీరు రెండు ఎన్విరాన్‌మెంట్‌లు, భాగస్వామ్య ట్రాఫిక్-రూటింగ్ లేయర్, క్రింది రెండు స్క్రిప్ట్‌లను అందించాలి. azd ట్రాఫిక్‌ను మార్చదు లేదా రోల్‌బ్యాక్‌కు సిద్ధంగా ఉందో స్వయంచాలకంగా ధృవీకరించదు. గ్రీన్ ఎన్విరాన్‌మెంట్‌ను అలాగే ఉంచండి; బ్లూ పరీక్షలో ఉత్తీర్ణమై, రోల్‌బ్యాక్ అవసరం లేనంతవరకు దాన్ని అలాగే ఉంచాలి.

```bash
# Create blue environment
azd env new production-blue
azd up --environment production-blue

# Test blue environment
./scripts/test-environment.sh production-blue

# Switch traffic to blue (manual DNS/load balancer update)
./scripts/switch-traffic.sh production-blue

# Clean up green environment
azd env select production-green
azd down --force
```

### కానరీ డిప్లాయ్‌మెంట్‌లు
```bash
# Requires an existing Container App in multiple-revision mode and two
# ready revisions. Replace placeholders with actual revision names.
az containerapp ingress traffic set \
  --name "<app-name>" --resource-group "<rg-name>" \
  --revision-weight "<stable-revision>=90" "<canary-revision>=10"
```

ట్రాఫిక్ విభజన Container Apps కాన్ఫిగరేషన్‌కు చెందుతుంది (Bicep లేదా Azure CLI)లో, `azure.yaml` `trafficSplit` ప్రాపర్టీగా కాదు. ప్రివ్యూ/ప్రొవిజనింగ్, ఆ తర్వాతి డిప్లాయ్‌మెంట్‌లు మీరు ఎంచుకున్న రివిజన్ మోడ్, రూటింగ్ నియమాలను అలాగే ఉంచాలి.

### దశలవారీ డిప్లాయ్‌మెంట్‌లు
```bash
#!/bin/bash
# deploy-staged.sh
set -e

echo "Deploying to development..."
azd env select dev
azd up --no-prompt

echo "Running dev tests..."
./scripts/test-environment.sh dev

echo "Deploying to staging..."
azd env select staging
azd up --no-prompt

echo "Running staging tests..."
./scripts/test-environment.sh staging

echo "Manual approval required for production..."
read -p "Deploy to production? (y/N): " confirm
if [[ $confirm == [yY] ]]; then
    echo "Deploying to production..."
    azd env select production
    azd up --no-prompt
    
    echo "Running production smoke tests..."
    ./scripts/test-environment.sh production
fi
```

## 🐳 కంటైనర్ డిప్లాయ్‌మెంట్‌లు

### Container App డిప్లాయ్‌మెంట్‌లు
```yaml
services:
  api:
    project: ./src/api
    host: containerapp
    language: js
    docker:
      context: .
      path: Dockerfile
      buildArgs:
        - BUILD_VERSION=${BUILD_VERSION}
        - NODE_ENV=production
    env:
      NODE_ENV: production
```

దీనితో రన్‌టైమ్ సీక్రెట్‌లను కాన్ఫిగర్ చేయండి `configuration.secrets`/`secretRef` (లేదా Key Vault రిఫరెన్స్‌లతో) స్కేలింగ్‌ను `template.scale` ను Container App మౌలిక సదుపాయాల్లో కాన్ఫిగర్ చేయండి. సర్వీస్-స్థాయిలో లేని `secrets` లేదా `scale` ప్రాపర్టీలను కల్పించి ఉపయోగించవద్దు `azure.yaml`.

### బహుళ-దశల Dockerfile ఆప్టిమైజేషన్
```dockerfile
# Dockerfile
FROM node:22-alpine AS base
WORKDIR /app
COPY package*.json ./

FROM base AS development
RUN npm ci
COPY . .
CMD ["npm", "run", "dev"]

FROM base AS build
RUN npm ci
COPY . .
RUN npm run build
RUN npm prune --omit=dev

FROM node:22-alpine AS production
WORKDIR /app
COPY --from=build /app/dist ./dist
COPY --from=build /app/node_modules ./node_modules
COPY package*.json ./
EXPOSE 3000
CMD ["npm", "start"]
```

## ⚡ పనితీరు ఆప్టిమైజేషన్

### సర్వీస్-నిర్దిష్ట డిప్లాయ్‌మెంట్‌లు
```bash
# Deploy a specific service for faster iteration
azd deploy web
azd deploy api

# Deploy all services
azd deploy
```

### బిల్డ్ కాషింగ్
```yaml
# azure.yaml fragment - assumes package.json has a build script
services:
  web:
    project: ./src/web
    language: js
    host: appservice
    dist: dist
```

ప్రామాణిక Node వర్క్‌ఫ్లో ప్యాకేజ్ స్క్రిప్ట్‌లను ఉపయోగిస్తుంది; సర్వీస్ `prepackage` హుక్స్ అవసరమైన దశలను జోడించగలవు. Docker లేయర్ కాషింగ్ అనేది సర్వీస్ బిల్డ్ ఆదేశాన్ని నిర్వచించడానికి వేరైనది.

### సమర్థవంతమైన కోడ్ డిప్లాయ్‌మెంట్‌లు
```bash
# Use azd deploy (not azd up) for code-only changes
# This skips infrastructure provisioning and is much faster
azd deploy

# Deploy specific service for fastest iteration
azd deploy api
```

## 🔍 డిప్లాయ్‌మెంట్ మానిటరింగ్

### రియల్-టైమ్ డిప్లాయ్‌మెంట్ మానిటరింగ్
```bash
# Monitor application in real-time
azd monitor --live

# View application logs
azd monitor --logs

# Check deployment status
azd show
```

### హెల్త్ చెక్‌లు
```bicep
// Partial Container App container definition:
// merge into properties.template.containers[] in your Bicep resource.
probes: [
  {
    type: 'Readiness'
    httpGet: {
      path: '/health'
      port: 3000
      scheme: 'HTTP'
    }
    initialDelaySeconds: 10
    periodSeconds: 30
    timeoutSeconds: 10
    failureThreshold: 3
  }
]
```

మీ యాప్ తప్పనిసరిగా `/health`ను అమలు చేయాలి; azd దీన్ని స్వయంగా అందించదు. సాధారణమైన `azure.yaml` `healthCheck` సర్వీస్ ప్రాపర్టీ ఏదీ లేదు.

### డిప్లాయ్‌మెంట్ తర్వాతి ధృవీకరణ
```bash
#!/bin/bash
# scripts/validate-deployment.sh
set -e

echo "Validating deployment..."

# Check application health
WEB_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
API_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')

echo "Testing web application..."
if curl -f "$WEB_URL"; then
    echo "✅ Web application is healthy"
else
    echo "❌ Web application health check failed"
    exit 1
fi

echo "Testing API..."
if curl -f "$API_URL/lists"; then
    echo "✅ API is healthy"
else
    echo "❌ API health check failed"
    exit 1
fi

echo "Running integration tests..."
npm run test:integration

echo "✅ Deployment validation completed successfully"
```

## 🔐 భద్రతా అంశాలు

### సీక్రెట్‌ల నిర్వహణ
```bash
# Interactive Key Vault reference setup; requires appropriate vault permissions
azd env set-secret DATABASE_PASSWORD
azd env set-secret JWT_SECRET
azd env set-secret API_KEY
```

`azd env set ... --secret` చెల్లదు. సాధారణ ఎన్విరాన్‌మెంట్ విలువలు స్థానికంగా సాదా టెక్స్ట్‌గా ఉంటాయి; రీడ్ ఆదేశాలు వాటిని దాచిపెడతాయని భావించవద్దు. పై ఆదేశాలు Key Vault రిఫరెన్స్‌లను సేవ్ చేస్తాయి, కానీ మీ మౌలిక సదుపాయాలు,/అప్లికేషన్ సీక్రెట్‌లను వినియోగించాలి, రన్‌టైమ్ ఐడెంటిటీకి యాక్సెస్ ఇవ్వాలి.

### నెట్‌వర్క్ భద్రత
Bicepలో నెట్‌వర్క్ పారామీటర్‌లను ప్రకటించి వినియోగించండి; వాటిని `infra/main.parameters.json`లో మ్యాప్ చేయండి. సాధారణమైన `infra.parameters` ఓవర్‌లే ఏదీ లేదు `azure.yaml`లో. ఉదాహరణ డాక్యుమెంటేషన్‌లోని చిరునామా పరిధులు `203.0.113.0/24` మరియు `198.51.100.0/24` నిజమైన కార్యాలయ/VPN నెట్‌వర్క్‌లు కావు; వాటి స్థానంలో అనుమతి పొందిన నెట్‌వర్క్ పరిధులను ఉపయోగించండి.

### ఐడెంటిటీ, యాక్సెస్ నిర్వహణ
Container App యొక్క `identity` ను Bicepలో ఎనేబుల్ చేసి, వాల్ట్ పరిధిలో అవసరమైన Key Vault డేటా-ప్లేన్ పాత్రను కేటాయించండి. ఆ వనరులో పేరున్న Key Vault-ఆధారిత సీక్రెట్‌లు, రన్‌టైమ్ రిఫరెన్స్‌లను కాన్ఫిగర్ చేయండి; `identity` మరియు `keyVault` సాధారణ azd సర్వీస్ ప్రాపర్టీలు కావు. చూడండి: [ఆథెంటికేషన్ మరియు మేనేజ్డ్ ఐడెంటిటీ](../chapter-03-configuration/authsecurity.md).

## 🚨 రోల్‌బ్యాక్ వ్యూహాలు

### త్వరిత రోల్‌బ్యాక్
```bash
# AZD doesn't have built-in rollback. Recommended approaches:

# Option 1: Redeploy from Git (recommended)
git revert HEAD  # Revert the problematic commit
git push
azd deploy

# Option 2: Redeploy specific commit
git checkout "<previous-commit-hash>"
azd deploy
git checkout main
```

### మౌలిక సదుపాయాల రోల్‌బ్యాక్
```bash
# Preview infrastructure changes before applying
azd provision --preview

# For infrastructure rollback, use version control:
git revert HEAD  # Revert infrastructure changes
azd provision    # Apply previous infrastructure state
```

### డేటాబేస్ మైగ్రేషన్ రోల్‌బ్యాక్
```bash
#!/bin/bash
# scripts/rollback-database.sh

echo "Rolling back database migrations..."
npm run db:rollback

echo "Validating database state..."
npm run db:validate

echo "Database rollback completed"
```

## 📊 డిప్లాయ్‌మెంట్ మెట్రిక్‌లు

### డిప్లాయ్‌మెంట్ పనితీరును ట్రాక్ చేయండి
```bash
# View current deployment status
azd show

# Monitor application with Application Insights
azd monitor --overview

# View live metrics
azd monitor --live
```

### కస్టమ్ మెట్రిక్‌ల సేకరణ
```yaml
# azure.yaml - Configure custom metrics
hooks:
  postdeploy:
    shell: sh
    run: |
      # Record deployment metrics
      DEPLOY_TIME=$(date +%s)
      SERVICE_COUNT=$(azd show --output json | jq '.services | length')
      
      # Send to monitoring system
      curl -X POST "https://metrics.company.com/deployments" \
        -H "Content-Type: application/json" \
        -d "{\"timestamp\": $DEPLOY_TIME, \"service_count\": $SERVICE_COUNT}"
```

## 🎯 ఉత్తమ పద్ధతులు

### 1. ఎన్విరాన్‌మెంట్‌లలో ఏకరూపత
```bash
# Use consistent naming
azd env new dev-$(whoami)
azd env new staging-$(git rev-parse --short HEAD)
azd env new production-v1

# Maintain environment parity
./scripts/sync-environments.sh
```

### 2. మౌలిక సదుపాయాల ధృవీకరణ
```bash
# Preview infrastructure changes before deployment
azd provision --preview

# Use ARM/Bicep linting
az bicep lint --file infra/main.bicep

# Validate Bicep syntax
az bicep build --file infra/main.bicep
```

### 3. పరీక్షల సమన్వయం
```yaml
hooks:
  predeploy:
    shell: sh
    run: |
      # Unit tests
      npm run test:unit
      
      # Security scanning
      npm audit
      
      # Code quality checks
      npm run lint
      npm run type-check
      
  postdeploy:
    shell: sh
    run: |
      # Integration tests
      npm run test:integration
      
      # Performance tests
      npm run test:performance
      
      # Smoke tests
      npm run test:smoke
```

### 4. డాక్యుమెంటేషన్, లాగింగ్
```bash
# Document deployment procedures
echo "# Deployment Log - $(date)" >> DEPLOYMENT.md
echo "Environment: $(azd env get-value AZURE_ENV_NAME)" >> DEPLOYMENT.md
echo "Services deployed: $(azd show --output json | jq -r '.services | keys | join(", ")')" >> DEPLOYMENT.md
```

## తదుపరి దశలు

- [వనరుల ప్రొవిజనింగ్](provisioning.md) - మౌలిక సదుపాయాల నిర్వహణను లోతుగా తెలుసుకోండి
- [డిప్లాయ్‌మెంట్‌కు ముందు ప్రణాళిక](../chapter-06-pre-deployment/capacity-planning.md) - మీ డిప్లాయ్‌మెంట్ వ్యూహాన్ని రూపొందించండి
- [సాధారణ సమస్యలు](../chapter-07-troubleshooting/common-issues.md) - డిప్లాయ్‌మెంట్ సమస్యలను పరిష్కరించండి
- [ఉత్తమ పద్ధతులు](../chapter-07-troubleshooting/debugging.md) - ప్రొడక్షన్‌కు సిద్ధమైన డిప్లాయ్‌మెంట్ వ్యూహాలు

## 🎯 ప్రయోగాత్మక డిప్లాయ్‌మెంట్ వ్యాయామాలు

### వ్యాయామం 1: పెరుగుతున్న డిప్లాయ్‌మెంట్ వర్క్‌ఫ్లో (20 నిమిషాలు)
**లక్ష్యం**: పూర్తి, పెరుగుతున్న డిప్లాయ్‌మెంట్‌ల మధ్య తేడాలో ప్రావీణ్యం సంపాదించండి

**ప్రారంభ స్థితి:** Bash, Node.js 22, Git, azdలో సైన్-ఇన్, డిప్లాయ్‌మెంట్ అనుమతులు ఉన్న Azure సబ్‌స్క్రిప్షన్. కొత్త డైరెక్టరీలో అమలు చేయండి; బిల్లు వర్తించే App Service/Cosmos DB వనరులను ఆశించండి. సమయం ప్రాంతం, టెంప్లేట్‌పై ఆధారపడి ఉంటుంది.

```bash
# Initial deployment
mkdir deployment-practice && cd deployment-practice
azd init --template todo-nodejs-mongo .
time azd up

# Record initial deployment time
echo "Full deployment: $(date)" > deployment-log.txt

# Make a code change
echo "// Updated $(date)" >> src/api/src/index.ts

# Deploy only code (fast)
time azd deploy
echo "Code-only deployment: $(date)" >> deployment-log.txt

# Compare times
cat deployment-log.txt

# Clean up
azd down --force --purge
```

**విజయ ప్రమాణాలు:**
- [ ] రెండు ఆదేశాలకான గతித்த நேரాన్ని ದಾಖಲించండి (உறுதியான கால அளவு உத்தரவாதம் இல்லை)
- [ ] இரண்டு ஆணைகளும் வெற்றிகரமாக நிறைவடைகின்றன
- [ ] API செயல்பாட்டில் உள்ளது; கருத்து மட்டும் உள்ள திருத்தம் UIలో కనిపించే మార్పు కాదు
- [ ] దీని తర్వాత మౌలిక సదుపాయాలు మారలేదు `azd deploy`

**అభ్యసన ఫలితం**: `azd deploy` మౌలిక సదుపాయాల ప్రొవిజనింగ్‌ను దాటవేస్తుంది. స్థిరమైన శాతం వేగవృద్ధి ఉంటుందని ఊహించకుండా, కొలిచిన సమయాలను పోల్చండి.

### వ్యాయామం 2: కస్టమ్ డిప్లాయ్‌మెంట్ హుక్స్ (30 నిమిషాలు)
**లక్ష్యం**: డిప్లాయ్‌మెంట్‌కు ముందు, తర్వాత జరిగే ఆటోమేషన్‌ను అమలు చేయండి

**ప్రారంభ స్థితి:** ప్రారంభించి సిద్ధం చేసిన `deployment-practice` పై ప్రాజెక్ట్. దాన్ని శుభ్రపరిచి ఉంటే, కోడ్-మాత్రమే డిప్లాయ్‌మెంట్‌ను పరీక్షించే ముందు మళ్లీ `azd up` అమలు చేయండి. క్రింది ధృవీకరణలో లేని రూట్ `test:unit` స్క్రిప్ట్‌ను కాకుండా API యొక్క వాస్తవ బిల్డ్ స్క్రిప్ట్‌ను ఉపయోగిస్తారు. టెంప్లేట్‌లోని API పరీక్షలకు కాన్ఫిగర్ చేసిన డేటాబేస్ యాక్సెస్ అవసరం; అవి వేరుచేసిన యూనిట్ పరీక్షలు కావు.

```bash
# Create pre-deploy validation script
mkdir -p scripts
cat > scripts/pre-deploy-check.sh << 'EOF'
#!/bin/bash
set -e
echo "⚠️ Running pre-deployment checks..."

# Install API dependencies and check its actual lint/TypeScript build
npm --prefix src/api ci
if ! npm --prefix src/api run build; then
    echo "❌ Build validation failed! Aborting deployment."
    exit 1
fi

# Check for uncommitted changes
if [[ -n $(git status -s) ]]; then
    echo "⚠️ Warning: Uncommitted changes detected"
fi

echo "✅ Pre-deployment checks passed!"
EOF

chmod +x scripts/pre-deploy-check.sh

# Create post-deploy smoke test
cat > scripts/post-deploy-test.sh << 'EOF'
#!/bin/bash
set -e
echo "💨 Running smoke tests..."

WEB_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')

if curl -f "$WEB_URL"; then
    echo "✅ Health check passed!"
else
    echo "❌ Health check failed!"
    exit 1
fi

echo "✅ Smoke tests completed!"
EOF

chmod +x scripts/post-deploy-test.sh

# Merge the following into the EXISTING azure.yaml using your editor.
# If hooks already exists, merge its children; never append a duplicate YAML key.
```

```yaml

hooks:
  predeploy:
    shell: sh
    run: ./scripts/pre-deploy-check.sh
    
  postdeploy:
    shell: sh
    run: ./scripts/post-deploy-test.sh
```

```bash
# Test deployment with hooks
azd deploy
```

**విజయ ప్రమాణాలు:**
- [ ] డిప్లాయ్‌మెంట్‌కు ముందు ప్రీ-డిప్లాయ్ స్క్రిప్ట్ అమలవుతుంది
- [ ] బిల్డ్ ధృవీకరణ విఫలమైతే డిప్లాయ్‌మెంట్ ఆగిపోతుంది
- [ ] పోస్ట్-డిప్లాయ్ స్మోక్ టెస్ట్ ఆరోగ్య స్థితిని ధృవీకరిస్తుంది
- [ ] హుక్స్ సరైన క్రమంలో అమలవుతాయి

### వ్యాయామం 3: బహుళ-ఎన్విరాన్‌మెంట్ డిప్లాయ్‌మెంట్ వ్యూహం (45 నిమిషాలు)
**లక్ష్యం**: దశలవారీ డిప్లాయ్‌మెంట్ వర్క్‌ఫ్లోను అమలు చేయండి (డెవలప్‌మెంట్ → స్టేజింగ్ → ప్రొడక్షన్)

**ప్రారంభ స్థానం:** ఇప్పటికే ప్రారంభించిన అదే todo ప్రాజెక్ట్‌ను `jq`. దిగువ పరిసరాలను నిజమైన subscription/ప్రాంత విలువలతో సృష్టించండి (లేదా ప్రతి దానిలో `AZURE_SUBSCRIPTION_ID`/`AZURE_LOCATION` ను సెట్ చేయండి) **ముందు** ప్రాంప్ట్‌ లేని వర్క్‌ఫ్లోను ప్రారంభించండి. లేని విలువలను కల్పించడానికి బదులుగా ఇది ఉద్దేశపూర్వకంగా విఫలమవుతుంది. నిజమైన ప్రొడక్షన్ subscriptionను కాకుండా, పారవేయదగిన శిక్షణా పరిసరాలను మాత్రమే ఉపయోగించండి.

```bash
# Create deployment script
cat > deploy-staged.sh << 'EOF'
#!/bin/bash
set -e

echo "🚀 Staged Deployment Workflow"
echo "=============================="

# Step 1: Deploy to dev
echo "
🛠️ Step 1: Deploying to development..."
azd env select dev
azd up --no-prompt

echo "Running dev tests..."
curl -f "$(azd show --output json | jq -er '.services.web.ingressUrl')"

# Step 2: Deploy to staging
echo "
🔍 Step 2: Deploying to staging..."
azd env select staging
azd up --no-prompt

echo "Running staging tests..."
curl -f "$(azd show --output json | jq -er '.services.web.ingressUrl')"

# Step 3: Manual approval for production
echo "
✅ Dev and staging deployments successful!"
read -p "Deploy to production? (yes/no): " confirm

if [[ $confirm == "yes" ]]; then
    echo "
🎉 Step 3: Deploying to production..."
    azd env select production
    azd up --no-prompt
    
    echo "Running production smoke tests..."
    curl -f "$(azd show --output json | jq -er '.services.web.ingressUrl')"
    
    echo "
✅ Production deployment completed!"
else
    echo "❌ Production deployment cancelled"
fi
EOF

chmod +x deploy-staged.sh

# Create environments
# Reuse existing dev if you completed Exercise 1; create unused environments
azd env select dev
azd env new staging --subscription "<subscription-id>" --location eastus2
azd env new production --subscription "<subscription-id>" --location eastus2

# Run staged deployment
./deploy-staged.sh

# After verification, delete each disposable deployment (review prompts)
azd down --environment dev
azd down --environment staging
azd down --environment production
```

**విజయ ప్రమాణాలు:**
- [ ] Dev పరిసరాన్ని విజయవంతంగా డిప్లాయ్ చేయాలి
- [ ] Staging పరిసరాన్ని విజయవంతంగా డిప్లాయ్ చేయాలి
- [ ] ప్రొడక్షన్ కోసం మాన్యువల్ ఆమోదం అవసరం
- [ ] అన్ని పరిసరాల్లో పనిచేసే ఆరోగ్య తనిఖీలు ఉండాలి
- [ ] అవసరమైతే వెనక్కి మళ్లించగలగాలి

### అభ్యాసం 4: రోల్‌బ్యాక్ వ్యూహం (25 నిమిషాలు)
**లక్ష్యం**: Git ఉపయోగించి డిప్లాయ్‌మెంట్ రోల్‌బ్యాక్‌ను అమలు చేసి పరీక్షించండి

**ప్రారంభ స్థానం:** టోడో టెంప్లేట్‌కు చెందిన, అన్ని ప్రాథమిక సోర్స్ ఫైల్‌లు కమిట్ చేయబడిన, Git వర్కింగ్ ట్రీ శుభ్రంగా ఉన్న, మరియు పారవేయదగిన పరిసరాన్ని కాన్ఫిగర్ చేసిన వేరుచేయబడిన శిక్షణా చెక్అవుట్. నిజమైన ప్రొడక్షన్ ప్రాజెక్ట్‌లో ఉద్దేశపూర్వకంగా వైఫల్యాలు సృష్టించవద్దు. `APP_VERSION` దిగువన ఉన్నది, మీరు దాన్ని యాప్‌లో స్పష్టంగా అనుసంధానించకపోతే, కేవలం రికార్డు నిర్వహణ మాత్రమే.

```bash
# Deploy v1
azd env set APP_VERSION "1.0.0"
azd up

# Save v1 commit hash
V1_COMMIT=$(git rev-parse HEAD)
echo "v1 commit: $V1_COMMIT"

# Deploy v2 with breaking change
echo "throw new Error('Intentional break');" >> src/api/src/index.ts
git add src/api/src/index.ts
git commit -m "v2 with intentional break"
azd env set APP_VERSION "2.0.0"
DEPLOY_FAILED=false
azd deploy api || DEPLOY_FAILED=true

# Detect failure and rollback
API_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')
if [ "$DEPLOY_FAILED" = true ] || ! curl -f "$API_URL/lists"; then
    echo "❌ v2 deployment failed! Rolling back..."
    
    # Rollback using git
    git revert HEAD --no-edit
    
    # Rollback environment
    azd env set APP_VERSION "1.0.0"
    
    # Redeploy v1
    azd deploy api
    curl --fail "$API_URL/lists"
    
    echo "✅ Rolled back to v1.0.0"
fi

# Clean up the disposable deployment when finished
azd down
```

**విజయ ప్రమాణాలు:**
- [ ] డిప్లాయ్‌మెంట్ వైఫల్యాలను గుర్తించగలగాలి
- [ ] రోల్‌బ్యాక్ స్క్రిప్ట్ స్వయంచాలకంగా అమలవాలి
- [ ] అప్లికేషన్ పనిచేసే స్థితికి తిరిగి రావాలి
- [ ] రోల్‌బ్యాక్ తర్వాత ఆరోగ్య తనిఖీలు విజయవంతం కావాలి

## 📊 డిప్లాయ్‌మెంట్ మెట్రిక్‌ల ట్రాకింగ్

### మీ డిప్లాయ్‌మెంట్ పనితీరును ట్రాక్ చేయండి

```bash
# Create deployment metrics script
cat > track-deployment.sh << 'EOF'
#!/bin/bash
START_TIME=$(date +%s)

azd deploy "$@"
DEPLOY_STATUS=$?

END_TIME=$(date +%s)
DURATION=$((END_TIME - START_TIME))

echo "
📊 Deployment Metrics:"
echo "Duration: ${DURATION}s"
echo "Timestamp: $(date)"
echo "Environment: $(azd env get-value AZURE_ENV_NAME)"
echo "Services: $(azd show --output json | jq -r '.services | keys | join(", ")')"

# Log to file
echo "$(date +%Y-%m-%dT%H:%M:%S),$DURATION,$(azd env get-value AZURE_ENV_NAME)" >> deployment-metrics.csv
exit "$DEPLOY_STATUS"
EOF

chmod +x track-deployment.sh

# Use it
./track-deployment.sh
```

**మీ మెట్రిక్‌లను విశ్లేషించండి:**
```bash
# View deployment history
cat deployment-metrics.csv

# Calculate average deployment time
awk -F',' '{sum+=$2; count++} END {print "Average: " sum/count "s"}' deployment-metrics.csv
```

## అదనపు వనరులు

- [Azure Developer CLI డిప్లాయ్‌మెంట్ సూచన](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/reference)
- [Azure App Service డిప్లాయ్‌మెంట్](https://learn.microsoft.com/en-us/azure/app-service/deploy-local-git)
- [Azure Container Apps డిప్లాయ్‌మెంట్](https://learn.microsoft.com/en-us/azure/container-apps/deploy-artifact)
- [Azure Functions డిప్లాయ్‌మెంట్](https://learn.microsoft.com/en-us/azure/azure-functions/functions-deployment-slots)

---

**నావిగేషన్**
- **మునుపటి పాఠం**: [మీ మొదటి ప్రాజెక్ట్](../chapter-01-foundation/first-project.md)
- **తదుపరి పాఠం**: [వనరుల ప్రొవిజనింగ్](provisioning.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->