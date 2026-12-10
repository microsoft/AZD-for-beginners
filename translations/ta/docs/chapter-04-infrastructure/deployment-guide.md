# Deployment வழிகாட்டி - AZD Deployment-களில் தேர்ச்சி பெறுதல்

**அத்தியாய வழிசெலுத்தல்:**
- **📚 பாடநெறி முகப்பு**: [தொடக்கநிலையாளர்களுக்கான AZD](../../README.md)
- **📖 தற்போதைய அத்தியாயம்**: அத்தியாயம் 4 - குறியீடாக உள்கட்டமைப்பு & Deployment
- **⬅️ முந்தைய அத்தியாயம்**: [அத்தியாயம் 3: உள்ளமைவு](../chapter-03-configuration/configuration.md)
- **➡️ அடுத்து**: [வளங்களை Provision செய்தல்](provisioning.md)
- **🧩 இந்த அத்தியாயத்திலும்**: [உங்கள் சொந்த Template-ஐ உருவாக்குதல்](custom-templates.md)
- **🚀 அடுத்த அத்தியாயம்**: [அத்தியாயம் 5: பல முகவர் AI தீர்வுகள்](../../examples/retail-scenario.md)

## அறிமுகம்

> மறுபரிசீலனை செய்யப்பட்ட தேதி: `azd 1.37.2` (நவம்பர் 2026). கட்டளைகள் Bash-ஐப் பயன்படுத்துகின்றன; JSON எடுத்துக்காட்டுகளுக்கு `jq`. வெளிப்படையாகத் தொடங்கப்பட்ட todo பயிற்சியைத் தவிர, மேம்பட்ட எடுத்துக்காட்டுகள் **ஒருங்கிணைப்புத் துணுக்குகள்**: உங்கள் சொந்த மூலக் குறியீடு, உள்கட்டமைப்பு, சோதனைகள் மற்றும் scripts-ஐ வழங்க வேண்டும். இந்த மறுபரிசீலனையில் Azure deployment-கள் எதுவும் இயக்கப்படவில்லை.

இந்த விரிவான வழிகாட்டி, Azure Developer CLI-ஐப் பயன்படுத்தி பயன்பாடுகளை deploy செய்வது பற்றி நீங்கள் தெரிந்துகொள்ள வேண்டிய அனைத்தையும் உள்ளடக்குகிறது; ஒற்றைக் கட்டளையிலான அடிப்படை deployment-கள் முதல் தனிப்பயன் hooks, பல சூழல்கள் மற்றும் CI/CD ஒருங்கிணைப்பு கொண்ட மேம்பட்ட உற்பத்திச் சூழல்கள் வரை. நடைமுறை எடுத்துக்காட்டுகள் மற்றும் சிறந்த நடைமுறைகள் மூலம் முழு deployment வாழ்க்கைச் சுழற்சியிலும் தேர்ச்சி பெறுங்கள்.

## கற்றல் இலக்குகள்

இந்த வழிகாட்டியை முடிப்பதன் மூலம், நீங்கள்:
- Azure Developer CLI-இன் அனைத்து deployment கட்டளைகளிலும் பணிப்பாய்வுகளிலும் தேர்ச்சி பெறுவீர்கள்
- வளங்களை Provision செய்வதிலிருந்து கண்காணிப்பது வரை முழு deployment வாழ்க்கைச் சுழற்சியையும் புரிந்துகொள்வீர்கள்
- Deployment-க்கு முன் மற்றும் பின் தானியக்கத்திற்கான தனிப்பயன் deployment hooks-ஐச் செயல்படுத்துவீர்கள்
- சூழலுக்கேற்ப அளவுருக்களுடன் பல சூழல்களை உள்ளமைப்பீர்கள்
- Blue-green மற்றும் canary deployment-கள் உள்ளிட்ட மேம்பட்ட deployment உத்திகளை அமைப்பீர்கள்
- azd deployment-களை CI/CD pipeline-கள் மற்றும் DevOps பணிப்பாய்வுகளுடன் ஒருங்கிணைப்பீர்கள்

## கற்றல் விளைவுகள்

முடிவில், நீங்கள் பின்வருவனவற்றைச் செய்ய முடியும்:
- அனைத்து azd deployment பணிப்பாய்வுகளையும் சுயமாக இயக்கி, சிக்கல்களைத் தீர்ப்பீர்கள்
- Hooks-ஐப் பயன்படுத்தி தனிப்பயன் deployment தானியக்கத்தை வடிவமைத்து செயல்படுத்துவீர்கள்
- சரியான பாதுகாப்பு மற்றும் கண்காணிப்புடன் உற்பத்திக்குத் தயாரான deployment-களை உள்ளமைப்பீர்கள்
- சிக்கலான, பல சூழல்களைக் கொண்ட deployment நிலைகளை நிர்வகிப்பீர்கள்
- Deployment செயல்திறனை மேம்படுத்தி, rollback உத்திகளைச் செயல்படுத்துவீர்கள்
- azd deployment-களை நிறுவன DevOps நடைமுறைகளில் ஒருங்கிணைப்பீர்கள்

## Deployment கண்ணோட்டம்

Azure Developer CLI பல deployment கட்டளைகளை வழங்குகிறது:
- `azd up` - முழுப் பணிப்பாய்வு (provision + deploy)
- `azd provision` - உருவாக்குதல்/Azure வளங்களை மட்டும் புதுப்பித்தல்
- `azd deploy` - பயன்பாட்டுக் குறியீட்டை மட்டும் deploy செய்தல்
- `azd package` - பயன்பாடுகளை உருவாக்கி தொகுத்தல்

## அடிப்படை Deployment பணிப்பாய்வுகள்

### முழுமையான Deployment (azd up)
புதிய திட்டங்களுக்கான மிகவும் பொதுவான பணிப்பாய்வு:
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

### உள்கட்டமைப்பை மட்டும் Deploy செய்தல்
Azure வளங்களை மட்டும் புதுப்பிக்க வேண்டியிருக்கும் போது:
```bash
# Provision/update infrastructure
azd provision

# Provision with dry-run to preview changes
azd provision --preview

# Provisioning applies infrastructure, not an azure.yaml service selection.
# In a configured layered project, use: azd provision <layer-name>
```

### குறியீட்டை மட்டும் Deploy செய்தல்
பயன்பாட்டை விரைவாகப் புதுப்பிக்க:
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

### ✅ Deployment சரிபார்ப்பு

ஒவ்வொரு deployment-க்குப் பிறகும் வெற்றியைச் சரிபார்க்கவும்:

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

**வெற்றிக்கான அளவுகோல்கள்:**
- ✅ `azd show` எதிர்பார்க்கப்படும் சேவை இலக்குகளைத் தருகிறது/URL-கள்
- ✅ உண்மையான பயன்பாட்டுப் பாதைகளுக்கான கோரிக்கைகள் எதிர்பார்க்கப்படும் நிலை மற்றும் உள்ளடக்கத்தைத் தருகின்றன
- ✅ கடந்த 5 நிமிடங்களில் பிழைப் பதிவுகள் இல்லை
- ✅ சோதனைக் கோரிக்கைகளுக்கு பயன்பாடு பதிலளிக்கிறது

## 🏗️ Deployment செயல்முறையைப் புரிந்துகொள்வது

### Hooks பற்றி புதிதா? இங்கே தொடங்குங்கள்

ஒரு **hook** என்பது, deployment செயல்முறையின் குறிப்பிட்ட தருணத்தில்—Provision செய்வதற்கு முன் அல்லது பின், உங்கள் குறியீட்டை deploy செய்வதற்கு முன் அல்லது பின்—azd தானாக இயக்கும் கட்டளை. தரவுத்தளத்தை நிரப்புதல், migrations இயக்குதல், assets உருவாக்குதல் அல்லது நேரடி பயன்பாட்டை விரைவாகச் சோதித்தல் போன்ற deployment-ஐச் சுற்றி எப்போதும் செய்ய வேண்டிய சிறிய பணிகளைத் தானியக்கமாக்க இவை உதவுகின்றன.

| Hook | இயங்கும் நேரம்… | பொதுவான பயன்பாடு |
|------|-------|------------|
| `preprovision` | வளங்கள் உருவாக்கப்படுவதற்கு முன் | முன்தேவைகளைச் சரிபார்த்தல், registry-இல் உள்நுழைதல் |
| `postprovision` | வளங்கள் உருவான பின் | வளங்களை உள்ளமைத்தல், தரவுத்தளத்தை அமைத்தல் |
| `predeploy` | குறியீடு deploy செய்யப்படுவதற்கு முன் | முன்பக்க assets உருவாக்குதல், unit சோதனைகளை இயக்குதல் |
| `postdeploy` | குறியீடு நேரலையில் வந்த பின் | DB migrations இயக்குதல், endpoint-ஐ விரைவாகச் சோதித்தல் |

Hooks இங்கே இருக்கும்: `azure.yaml`. இதோ சாத்தியமான மிகச்சிறிய எடுத்துக்காட்டு—deployment-க்குப் பிறகு ஒரு செய்தியை மட்டும் அச்சிடுகிறது:

```yaml
# azure.yaml
hooks:
  postdeploy:
    shell: sh
    run: echo "Deployment finished! 🎉"
```

அவ்வளவுதான்—அடுத்த முறை `azd up`இயக்கும்போது, செய்தி தானாக அச்சிடப்படும். முழு deployment இல்லாமலும் தனியாக ஒரு hook-ஐ இயக்கலாம்; சோதனைக்கு இது மிகவும் உதவும்:

```bash
azd hooks run postdeploy
```

கீழே உள்ள கட்டங்கள், நடைமுறை hook எடுத்துக்காட்டுகளைக் காட்டுகின்றன (migrations, சோதனைகள், சரிபார்ப்பு) ஒவ்வொரு கட்டத்திற்கும்.

### கட்டம் 1: Provision செய்வதற்கு முந்தைய Hooks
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

### கட்டம் 2: உள்கட்டமைப்பு Provision செய்தல்
- உள்கட்டமைப்பு template-களைப் படிக்கிறது (Bicep/Terraform)
- Azure வளங்களை உருவாக்குகிறது அல்லது புதுப்பிக்கிறது
- நெட்வொர்க்கிங் மற்றும் பாதுகாப்பை உள்ளமைக்கிறது
- கண்காணிப்பு மற்றும் பதிவேட்டைப் அமைக்கிறது

### கட்டம் 3: Provision செய்த பிந்தைய Hooks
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

### கட்டம் 4: பயன்பாட்டைத் தொகுத்தல்
- பயன்பாட்டுக் குறியீட்டை உருவாக்குகிறது
- Deployment கலைப்பொருட்களை உருவாக்குகிறது
- இலக்கு தளத்திற்காகத் தொகுக்கிறது (container-கள், ZIP கோப்புகள் போன்றவை.)

### கட்டம் 5: Deploy செய்வதற்கு முந்தைய Hooks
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

### கட்டம் 6: பயன்பாட்டை Deploy செய்தல்
- தொகுக்கப்பட்ட பயன்பாடுகளை Azure சேவைகளில் deploy செய்கிறது
- உள்ளமைவு அமைப்புகளைப் புதுப்பிக்கிறது
- தொடங்குகிறது//சேவைகளை மறுதொடக்கம் செய்கிறது

### கட்டம் 7: Deploy செய்த பிந்தைய Hooks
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

### Hook பிழைகளைக் கையாளுதல்

இயல்பாக, **ஒரு hook கட்டளை பூஜ்ஜியமல்லாத குறியீட்டுடன் முடிந்தால், azd முழுச் செயல்பாட்டையும் நிறுத்திவிடும்.** பொதுவாக இதுவே நீங்கள் விரும்புவது—தோல்வியடைந்த migration, செயலிழந்த பயன்பாட்டை deploy செய்வதற்குப் பதிலாக deployment-ஐ நிறுத்த வேண்டும். ஆனால் hooks-ஐ கவனமாக எழுத வேண்டும் என்பதையும் இது குறிக்கிறது.

**1. தோல்விகளை வெளிப்படையாகவும் நோக்கத்துடனும் காட்டுங்கள்.** கடைசி கட்டளை பூஜ்ஜியமல்லாத வெளியேற்றக் குறியீட்டைத் தரும்போது hook தோல்வியடைகிறது. Shell scripts-இல், `set -e` என்பதைச் சேர்க்கவும்; அப்போது அமைதியாகத் தொடராமல், தோல்வியடையும் முதல் கட்டளையிலேயே hook நிற்கும்:

```yaml
hooks:
  predeploy:
    shell: sh
    run: |
      set -e                      # stop on the first error
      npm run test:unit           # if tests fail, the deploy halts here
      npm run db:migrate
```

**2. azd-ஐ நிறுத்தாமல் hook தோல்வியடைய அனுமதியுங்கள்.** முக்கியமற்ற படிகளுக்கு (விருப்பத்தேர்வு cache warm-up அல்லது முடிந்தவரை அனுப்பப்படும் அறிவிப்பு), இதை அமைக்கவும் `continueOnError: true`. azd தோல்வியைப் பதிவு செய்துவிட்டு தொடர்ந்து இயங்கும்:

```yaml
hooks:
  postdeploy:
    shell: sh
    continueOnError: true         # a failure here won't fail 'azd up'
    run: curl -f "$WEB_URL/warmup"
```

**3. முழு இயக்கத்திற்கு முன் hooks-ஐத் தனித்தனியாகச் சோதியுங்கள்.** Hook-ஐச் சரிசெய்ய `azd up` இயக்க வேண்டியதில்லை—அதைத் தனியாக இயக்கி விரைவாக மாற்றங்களைச் செய்யலாம்:

```bash
azd hooks run predeploy          # runs the matching project/service hooks
azd hooks run postdeploy --service api
```

**4. OS சார்ந்த shell-களைக் கவனியுங்கள்.** பயன்படுத்தும் hook-க்கு `shell: pwsh` அதை இயக்கும் கணினியில் PowerShell நிறுவப்பட்டிருக்க வேண்டும் (CI agent-கள் உட்பட). பரந்த அளவிலான இணக்கத்தன்மைக்கு `shell: sh` பயன்படுத்தவும் அல்லது இரு `windows` மற்றும் `posix` வகைகளையும் வழங்கவும்:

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

> **பிழைத்திருத்த உதவிக்குறிப்பு:** எந்த azd கட்டளையையும் இதனுடன் இயக்கவும்: `--debug` ; இதன் மூலம் துல்லியமான hook கட்டளை வரியையும் அதன் முழு வெளியீட்டையும் காணலாம்—உள்ளூரில் வேலைசெய்து CI-இல் தோல்வியடையும் hook-களைச் சரிசெய்ய இது மிகவும் பயனுள்ளது.

## 🎛️ Deployment உள்ளமைவு

### சேவைக்கே உரிய Deployment அமைப்புகள்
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

### சூழலுக்கே உரிய உள்ளமைவுகள்

இவை உள்ளூர் azd மதிப்புகள் மட்டுமே. அவற்றை உள்கட்டமைப்பு மற்றும்/இயக்கநேர உள்ளமைவுடன் வெளிப்படையாக இணைக்கவும். `NODE_ENV` பொதுவாக `production` என்பது staging deployment உட்பட deploy செய்யப்பட்ட Node பயன்பாட்டிற்கானது; deployment கட்டங்களை வேறுபடுத்த, தனியான பயன்பாடு சார்ந்த மாறியைப் பயன்படுத்தவும்.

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

## 🔧 மேம்பட்ட Deployment நிலைகள்

### பல சேவைகளைக் கொண்ட பயன்பாடுகள்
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

### Blue-Green Deployment-கள்

**செயல்பாட்டு வரைபட எடுத்துக்காட்டு:** இரு சூழல்களையும், பகிரப்பட்ட போக்குவரத்து வழிமாற்று அடுக்கையும், கீழே உள்ள இரண்டு scripts-ஐயும் நீங்கள் வழங்க வேண்டும். azd தானாக போக்குவரத்தை மாற்றவோ rollback தயார்நிலையைச் சரிபார்க்கவோ செய்யாது. சோதனையில் green தேர்ச்சி பெற்று rollback தேவைப்படாத வரை blue-ஐ வைத்திருங்கள்.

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

### Canary Deployment-கள்
```bash
# Requires an existing Container App in multiple-revision mode and two
# ready revisions. Replace placeholders with actual revision names.
az containerapp ingress traffic set \
  --name "<app-name>" --resource-group "<rg-name>" \
  --revision-weight "<stable-revision>=90" "<canary-revision>=10"
```

போக்குவரத்தைப் பிரிப்பது Container Apps உள்ளமைவின் (Bicep அல்லது Azure CLI)பகுதியாகும்; `azure.yaml` `trafficSplit` அது ஒரு/பண்பு அல்ல. Preview provisioning மற்றும் அதன் பிந்தைய deployment-களில், நீங்கள் தேர்ந்தெடுத்த revision முறை மற்றும் வழிமாற்று விதிகள் மாறாமல் இருப்பதை உறுதிப்படுத்துங்கள்.

### கட்டப்படியான Deployment-கள்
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

## 🐳 Container Deployment-கள்

### Container App Deployment-கள்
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

இதன் மூலம் இயக்கநேர ரகசியங்களை உள்ளமைக்கவும்: `configuration.secrets`/`secretRef` (அல்லது Key Vault குறிப்புகளைப் பயன்படுத்தவும்) மேலும் இதன் மூலம் அளவிடுதலை அமைக்கவும்: `template.scale` Container App உள்கட்டமைப்பில். சேவை மட்டத்தில் இல்லாத `secrets` அல்லது `scale` பண்புகளை உருவாக்க வேண்டாம் `azure.yaml`.

### பல-கட்ட Dockerfile மேம்படுத்தல்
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

## ⚡ செயல்திறன் மேம்படுத்தல்

### சேவைக்கே உரிய Deployment-கள்
```bash
# Deploy a specific service for faster iteration
azd deploy web
azd deploy api

# Deploy all services
azd deploy
```

### Build Cache செய்தல்
```yaml
# azure.yaml fragment - assumes package.json has a build script
services:
  web:
    project: ./src/web
    language: js
    host: appservice
    dist: dist
```

நிலையான Node பணிப்பாய்வு package scripts-ஐப் பயன்படுத்துகிறது; சேவை `prepackage` hooks தேவையான படிகளைச் சேர்க்கலாம். Docker layer caching என்பது சேவை build கட்டளையை வரையறுப்பதிலிருந்து தனியானது.

### திறமையான குறியீட்டு Deployment-கள்
```bash
# Use azd deploy (not azd up) for code-only changes
# This skips infrastructure provisioning and is much faster
azd deploy

# Deploy specific service for fastest iteration
azd deploy api
```

## 🔍 Deployment கண்காணிப்பு

### நிகழ்நேர Deployment கண்காணிப்பு
```bash
# Monitor application in real-time
azd monitor --live

# View application logs
azd monitor --logs

# Check deployment status
azd show
```

### நலச் சோதனைகள்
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

உங்கள் பயன்பாட்டில் இதைச் செயல்படுத்தியிருக்க வேண்டும்: `/health`; azd இதைத் தானாக வழங்காது. பொதுவான `azure.yaml` `healthCheck` சேவைப் பண்பு எதுவும் இல்லை.

### Deployment-க்குப் பிந்தைய சரிபார்ப்பு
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

## 🔐 பாதுகாப்புக் கருத்துகள்

### ரகசியங்களை நிர்வகித்தல்
```bash
# Interactive Key Vault reference setup; requires appropriate vault permissions
azd env set-secret DATABASE_PASSWORD
azd env set-secret JWT_SECRET
azd env set-secret API_KEY
```

`azd env set ... --secret` என்பது செல்லாதது. வழக்கமான சூழல் மதிப்புகள் உள்ளூரில் சாதாரண உரையாகச் சேமிக்கப்படும்; அவற்றைப் படிக்கும் கட்டளைகள் அவற்றை மறைக்கும் என்று கருத வேண்டாம். மேலுள்ள கட்டளைகள் Key Vault குறிப்புகளைச் சேமிக்கின்றன; இருப்பினும் உங்கள் உள்கட்டமைப்பு/பயன்பாடு அந்த ரகசியங்களைப் பயன்படுத்தவும், இயக்கநேர அடையாளத்திற்கு அணுகல் வழங்கவும் வேண்டும்.

### நெட்வொர்க் பாதுகாப்பு
Bicep-இல் நெட்வொர்க் அளவுருக்களை அறிவித்து பயன்படுத்தவும்; அவற்றை `infra/main.parameters.json`இல் இணைக்கவும். பொதுவான `infra.parameters` overlay எதுவும் இல்லை `azure.yaml`இல். எடுத்துக்காட்டு ஆவண வரம்புகளான `203.0.113.0/24` மற்றும் `198.51.100.0/24` ஆகியவை உண்மையான அலுவலக/VPN நெட்வொர்க்குகள் அல்ல; அங்கீகரிக்கப்பட்ட நெட்வொர்க் வரம்புகளால் அவற்றை மாற்றவும்.

### அடையாளம் மற்றும் அணுகல் மேலாண்மை
Container App-இன் `identity` ஐ Bicep-இல் இயக்கி, vault வரம்பில் தேவையான Key Vault தரவு-தளப் பங்கை ஒதுக்கவும். அந்த வளத்தில் பெயரிடப்பட்ட Key Vault-ஆதரவு ரகசியங்களையும் இயக்கநேர குறிப்புகளையும் உள்ளமைக்கவும்; `identity` மற்றும் `keyVault` ஆகியவை பொதுவான azd சேவைப் பண்புகள் அல்ல. இதைப் பார்க்கவும்: [அங்கீகாரம் & நிர்வகிக்கப்படும் அடையாளம்](../chapter-03-configuration/authsecurity.md).

## 🚨 Rollback உத்திகள்

### விரைவு Rollback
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

### உள்கட்டமைப்பு Rollback
```bash
# Preview infrastructure changes before applying
azd provision --preview

# For infrastructure rollback, use version control:
git revert HEAD  # Revert infrastructure changes
azd provision    # Apply previous infrastructure state
```

### தரவுத்தள Migration Rollback
```bash
#!/bin/bash
# scripts/rollback-database.sh

echo "Rolling back database migrations..."
npm run db:rollback

echo "Validating database state..."
npm run db:validate

echo "Database rollback completed"
```

## 📊 Deployment அளவீடுகள்

### Deployment செயல்திறனைக் கண்காணித்தல்
```bash
# View current deployment status
azd show

# Monitor application with Application Insights
azd monitor --overview

# View live metrics
azd monitor --live
```

### தனிப்பயன் அளவீடுகள் சேகரிப்பு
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

## 🎯 சிறந்த நடைமுறைகள்

### 1. சூழல் சீர்மை
```bash
# Use consistent naming
azd env new dev-$(whoami)
azd env new staging-$(git rev-parse --short HEAD)
azd env new production-v1

# Maintain environment parity
./scripts/sync-environments.sh
```

### 2. உள்கட்டமைப்பு சரிபார்ப்பு
```bash
# Preview infrastructure changes before deployment
azd provision --preview

# Use ARM/Bicep linting
az bicep lint --file infra/main.bicep

# Validate Bicep syntax
az bicep build --file infra/main.bicep
```

### 3. சோதனை ஒருங்கிணைப்பு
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

### 4. ஆவணப்படுத்தலும் பதிவேடுகளும்
```bash
# Document deployment procedures
echo "# Deployment Log - $(date)" >> DEPLOYMENT.md
echo "Environment: $(azd env get-value AZURE_ENV_NAME)" >> DEPLOYMENT.md
echo "Services deployed: $(azd show --output json | jq -r '.services | keys | join(", ")')" >> DEPLOYMENT.md
```

## அடுத்த படிகள்

- [வளங்களை Provision செய்தல்](provisioning.md) - உள்கட்டமைப்பு மேலாண்மையை ஆழமாக அறிதல்
- [Deployment-க்கு முந்தைய திட்டமிடல்](../chapter-06-pre-deployment/capacity-planning.md) - உங்கள் deployment உத்தியைத் திட்டமிடுங்கள்
- [பொதுவான சிக்கல்கள்](../chapter-07-troubleshooting/common-issues.md) - Deployment சிக்கல்களைத் தீர்த்தல்
- [சிறந்த நடைமுறைகள்](../chapter-07-troubleshooting/debugging.md) - உற்பத்திக்குத் தயாரான deployment உத்திகள்

## 🎯 நேரடி Deployment பயிற்சிகள்

### பயிற்சி 1: படிப்படியான Deployment பணிப்பாய்வு (20 நிமிடங்கள்)
**நோக்கம்**: முழுமையான மற்றும் படிப்படியான deployment-களின் வேறுபாட்டில் தேர்ச்சி பெறுதல்

**தொடக்கநிலை:** Bash, Node.js 22, Git, azd உள்நுழைவு மற்றும் deployment அனுமதிகளுடன் கூடிய Azure சந்தா. புதிய கோப்பகத்தில் இயக்கவும்; கட்டணம் விதிக்கப்படும் App Service/மற்றும் Cosmos DB வளங்களை எதிர்பார்க்கவும். நேரம் பகுதி மற்றும் template-ஐப் பொறுத்தது.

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

**வெற்றிக்கான அளவுகோல்கள்:**
- [ ] இரு கட்டளைகளுக்கும் எடுத்த நேரத்தைப் பதிவு செய்யுங்கள் (உறுதியான கால அளவு எதுவும் இல்லை)
- [ ] இரு கட்டளைகளும் வெற்றிகரமாக நிறைவடைகின்றன
- [ ] API செயல்படுகிறது; கருத்துரை மட்டும் சேர்த்த திருத்தம் UI-இல் தெரியக்கூடிய மாற்றமல்ல
- [ ] இதற்குப் பிறகு உள்கட்டமைப்பு மாறாமல் உள்ளது: `azd deploy`

**கற்றல் விளைவு**: `azd deploy` உள்கட்டமைப்பு provisioning-ஐத் தவிர்க்கிறது. நிலையான வேக அதிகரிப்பு சதவீதம் என்று கருதாமல், அளந்த நேரங்களை ஒப்பிடுங்கள்.

### பயிற்சி 2: தனிப்பயன் Deployment Hooks (30 நிமிடங்கள்)
**நோக்கம்**: Deployment-க்கு முந்தைய மற்றும் பிந்தைய தானியக்கத்தைச் செயல்படுத்துதல்

**தொடக்கநிலை:** மேலே தொடங்கப்பட்ட `deployment-practice` திட்டம். அதை நீக்கியிருந்தால், குறியீடு மட்டும் deploy செய்வதைச் சோதிப்பதற்கு முன் மீண்டும் `azd up` இயக்கவும். கீழே உள்ள சரிபார்ப்பு, இல்லாத root `test:unit` script-ஐ அல்ல; API-யின் உண்மையான build script-ஐப் பயன்படுத்துகிறது. Template-இன் API சோதனைகளுக்கு உள்ளமைக்கப்பட்ட தரவுத்தள அணுகல் தேவை; அவை தனிமைப்படுத்தப்பட்ட unit சோதனைகள் அல்ல.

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

**வெற்றிக்கான அளவுகோல்கள்:**
- [ ] Deploy-க்கு முந்தைய script, deployment-க்கு முன் இயங்குகிறது
- [ ] Build சரிபார்ப்பு தோல்வியடைந்தால் deployment நிறுத்தப்படுகிறது
- [ ] Deploy-க்குப் பிந்தைய smoke test, நலநிலையைச் சரிபார்க்கிறது
- [ ] Hooks சரியான வரிசையில் இயங்குகின்றன

### பயிற்சி 3: பல சூழல் Deployment உத்தி (45 நிமிடங்கள்)
**நோக்கம்**: கட்டப்படியான deployment பணிப்பாய்வைச் செயல்படுத்துதல் (dev → staging → production)

**தொடக்க நிலை:** அதே தொடக்கநிலையிலேயே உள்ள todo திட்டத்துடன் `jq`. கீழே உள்ள சூழல்களை உண்மையான subscription/இருப்பிட மதிப்புகளுடன் உருவாக்கவும் (அமைக்கவும் `AZURE_SUBSCRIPTION_ID`/`AZURE_LOCATION` ஒவ்வொன்றிலும்) **முன்** no-prompt பணிச்சூழலைத் தொடங்குவதற்கு. விடுபட்ட மதிப்புகளைத் தானாக உருவாக்குவதற்குப் பதிலாக, இது வேண்டுமென்றே தோல்வியடைகிறது. உண்மையான production subscription-ஐப் பயன்படுத்தாமல், தற்காலிகப் பயிற்சி சூழல்களை மட்டுமே பயன்படுத்தவும்.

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

**வெற்றிக்கான அளவுகோல்கள்:**
- [ ] Dev சூழல் வெற்றிகரமாகப் பயன்படுத்தப்படுகிறது
- [ ] Staging சூழல் வெற்றிகரமாகப் பயன்படுத்தப்படுகிறது
- [ ] Production-க்கு கைமுறை ஒப்புதல் தேவை
- [ ] அனைத்து சூழல்களிலும் செயல்படும் health checks உள்ளன
- [ ] தேவைப்பட்டால் முந்தைய நிலைக்குத் திரும்ப முடியும்

### பயிற்சி 4: Rollback உத்தி (25 நிமிடங்கள்)
**குறிக்கோள்**: Git-ஐப் பயன்படுத்தி deployment rollback-ஐச் செயல்படுத்திச் சோதிக்கவும்

**தொடக்க நிலை:** அடிப்படை மூலக் குறியீடு அனைத்தும் commit செய்யப்பட்டு, Git பணிக் கோப்பு நிலை சுத்தமாகவும், தற்காலிகமாக உள்ளமைக்கப்பட்ட சூழலும் கொண்ட todo template-இன் தனிமைப்படுத்தப்பட்ட பயிற்சி checkout. உண்மையான production திட்டத்தில் வேண்டுமென்றே தோல்விகளை ஏற்படுத்தாதீர்கள். `APP_VERSION` கீழே உள்ளவை, அவற்றை நீங்கள் வெளிப்படையாக app-இல் இணைக்காவிட்டால், பதிவேட்டுப் பராமரிப்புக்காக மட்டுமே.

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

**வெற்றிக்கான அளவுகோல்கள்:**
- [ ] deployment தோல்விகளைக் கண்டறிய முடியும்
- [ ] rollback script தானாக இயங்குகிறது
- [ ] பயன்பாடு செயல்படும் நிலைக்குத் திரும்புகிறது
- [ ] rollback-க்குப் பிறகு health checks வெற்றிகரமாகின்றன

## 📊 Deployment அளவீடுகளைக் கண்காணித்தல்

### உங்கள் Deployment செயல்திறனைக் கண்காணிக்கவும்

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

**உங்கள் அளவீடுகளைப் பகுப்பாய்வு செய்யவும்:**
```bash
# View deployment history
cat deployment-metrics.csv

# Calculate average deployment time
awk -F',' '{sum+=$2; count++} END {print "Average: " sum/count "s"}' deployment-metrics.csv
```

## கூடுதல் ஆதாரங்கள்

- [Azure Developer CLI Deployment வழிகாட்டி](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/reference)
- [Azure App Service Deployment](https://learn.microsoft.com/en-us/azure/app-service/deploy-local-git)
- [Azure Container Apps Deployment](https://learn.microsoft.com/en-us/azure/container-apps/deploy-artifact)
- [Azure Functions Deployment](https://learn.microsoft.com/en-us/azure/azure-functions/functions-deployment-slots)

---

**வழிசெலுத்தல்**
- **முந்தைய பாடம்**: [உங்கள் முதல் திட்டம்](../chapter-01-foundation/first-project.md)
- **அடுத்த பாடம்**: [வளங்களை வழங்குதல்](provisioning.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->