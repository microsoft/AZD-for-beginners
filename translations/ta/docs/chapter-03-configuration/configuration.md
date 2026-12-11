# உள்ளமைவு வழிகாட்டி

**அத்தியாய வழிசெலுத்தல்:**
- **📚 பாடநெறி முகப்பு**: [AZD For Beginners](../../README.md)
- **📖 தற்போதைய அத்தியாயம்**: அத்தியாயம் 3 - உள்ளமைவும் அங்கீகாரமும்
- **⬅️ முந்தையது**: [உங்கள் முதல் திட்டம்](../chapter-01-foundation/first-project.md)
- **➡️ அடுத்து**: [பயன்படுத்தல் வழிகாட்டி](../chapter-04-infrastructure/deployment-guide.md)
- **🚀 அடுத்த அத்தியாயம்**: [அத்தியாயம் 4: குறியீடாக உள்கட்டமைப்பு](../chapter-04-infrastructure/deployment-guide.md)

## அறிமுகம்

> மறுஆய்வு செய்யப்பட்ட தேதி: `azd 1.37.2` (நவம்பர் 2026). Bash கட்டளைகள், தொடக்கநிலை அமைப்பு செய்யப்பட்ட azd திட்டம் இருப்பதாகக் கருதுகின்றன. முழுமையான கோப்பாகத் தெளிவாகக் குறிப்பிடப்படாவிட்டால், YAML/மற்றும் Bicep துணுக்குகள், பொருந்தும் திட்டக் கோப்புகளில் இணைக்க வேண்டிய பகுதிகள்; தனியாக இயங்கக்கூடிய திட்டங்கள் அல்ல.

இந்த விரிவான வழிகாட்டி, சிறந்த மேம்பாட்டு மற்றும் பயன்படுத்தல் பணிச்சூழல்களுக்காக Azure Developer CLI-ஐ உள்ளமைப்பதற்கான அனைத்து அம்சங்களையும் உள்ளடக்குகிறது. உள்ளமைவு படிநிலை, சூழல் மேலாண்மை, அங்கீகார முறைகள் மற்றும் திறமையான, பாதுகாப்பான Azure பயன்படுத்தல்களுக்கு உதவும் மேம்பட்ட உள்ளமைவு வடிவங்கள் பற்றி நீங்கள் அறிந்துகொள்வீர்கள்.

## கற்றல் இலக்குகள்

இந்தப் பாடத்தின் முடிவில், நீங்கள்:
- azd உள்ளமைவு படிநிலையை நன்கு அறிந்து, அமைப்புகளுக்கு முன்னுரிமை எவ்வாறு அளிக்கப்படுகிறது என்பதைப் புரிந்துகொள்வீர்கள்
- உலகளாவிய மற்றும் திட்டத்துக்கே உரிய அமைப்புகளைத் திறம்பட உள்ளமைப்பீர்கள்
- வெவ்வேறு உள்ளமைவுகளுடன் பல சூழல்களை நிர்வகிப்பீர்கள்
- பாதுகாப்பான அங்கீகாரம் மற்றும் அனுமதிப்படுத்தல் வடிவங்களைச் செயல்படுத்துவீர்கள்
- சிக்கலான சூழல்களுக்கான மேம்பட்ட உள்ளமைவு வடிவங்களைப் புரிந்துகொள்வீர்கள்

## கற்றல் விளைவுகள்

இந்தப் பாடத்தை முடித்த பிறகு, உங்களால்:
- சிறந்த மேம்பாட்டுப் பணிச்சூழல்களுக்காக azd-ஐ உள்ளமைக்க முடியும்
- பல பயன்படுத்தல் சூழல்களை அமைத்து நிர்வகிக்க முடியும்
- பாதுகாப்பான உள்ளமைவு மேலாண்மை நடைமுறைகளைச் செயல்படுத்த முடியும்
- உள்ளமைவு தொடர்பான சிக்கல்களைக் கண்டறிந்து சரிசெய்ய முடியும்
- குறிப்பிட்ட நிறுவனத் தேவைகளுக்கு ஏற்ப azd செயல்பாட்டைத் தனிப்பயனாக்க முடியும்

இந்த விரிவான வழிகாட்டி, சிறந்த மேம்பாட்டு மற்றும் பயன்படுத்தல் பணிச்சூழல்களுக்காக Azure Developer CLI-ஐ உள்ளமைப்பதற்கான அனைத்து அம்சங்களையும் உள்ளடக்குகிறது.

## azd திட்டத்தில் AI முகவரிகளைப் புரிந்துகொள்வது

AI முகவரிகளைப் பற்றி புதிதாக அறிந்துகொள்பவர்களுக்கு, azd சூழலில் அவற்றைப் புரிந்துகொள்ள ஒரு எளிய வழி இதோ.

### முகவர் என்றால் என்ன?

முகவர் என்பது கோரிக்கையைப் பெற்று, அதைப் பகுத்தறிந்து, செயல்களை மேற்கொள்ளக்கூடிய மென்பொருள் ஆகும்—பெரும்பாலும் AI மாதிரியை அழைப்பதன் மூலமோ, தரவைத் தேடுவதன் மூலமோ அல்லது பிற சேவைகளைப் பயன்படுத்துவதன் மூலமோ இது செயல்படும். azd திட்டத்தில், முகவர் என்பது மற்றொரு **சேவை** மட்டுமே; இது உங்கள் வலை முன்தளம் அல்லது API பின்தளத்துடன் இணைந்திருக்கும்.

### azd திட்டக் கட்டமைப்பில் முகவர்கள் எவ்வாறு பொருந்துகின்றனர்

azd திட்டம் மூன்று அடுக்குகளைக் கொண்டது: **உள்கட்டமைப்பு**, **குறியீடு**, மற்றும் **உள்ளமைவு**. மற்ற சேவைகளைப் போலவே முகவர்களும் இந்த அடுக்குகளுடன் இணைகின்றனர்:

| அடுக்கு | பாரம்பரிய பயன்பாட்டில் அதன் பங்கு | முகவரிக்கான அதன் பங்கு |
|-------|-------------------------------------|---------------------------|
| **உள்கட்டமைப்பு** (`infra/`) | வலைப் பயன்பாட்டையும் தரவுத்தளத்தையும் வழங்குகிறது | AI மாதிரி முனைப்புள்ளி, தேடல் குறியீடு அல்லது முகவர் ஹோஸ்டை வழங்குகிறது |
| **குறியீடு** (`src/`) | உங்கள் முன்தள மற்றும் API மூலக் குறியீட்டைக் கொண்டுள்ளது | உங்கள் முகவர் தர்க்கத்தையும் தூண்டல் வரையறைகளையும் கொண்டுள்ளது |
| **உள்ளமைவு** (`azure.yaml`) | உங்கள் சேவைகளையும் அவற்றின் ஹோஸ்டிங் இலக்குகளையும் பட்டியலிடுகிறது | உங்கள் முகவரை ஒரு சேவையாகப் பட்டியலிட்டு, அதன் குறியீடு மற்றும் ஹோஸ்டைக் குறிப்பிடுகிறது |

### இதன் பங்கு `azure.yaml`

தற்போது தொடரியல் மனப்பாடம் செய்யத் தேவையில்லை. கருத்தளவில், `azure.yaml` என்பது azd-க்கு நீங்கள் கூறும் கோப்பு: *"என் பயன்பாட்டை உருவாக்கும் சேவைகள் இவை; அவற்றின் குறியீடு எங்கே உள்ளது என்பதும் இதோ."*

உங்கள் திட்டத்தில் AI முகவர் இருந்தால், `azure.yaml` அந்த முகவரைச் சேவைகளில் ஒன்றாகப் பட்டியலிடுகிறது. இதனால், முகவரை ஹோஸ்ட் செய்ய வேண்டிய சரியான உள்கட்டமைப்பை azd வழங்கும் (எடுத்துக்காட்டாக, Microsoft Foundry Models முனைப்புள்ளி அல்லது முகவரை ஹோஸ்ட் செய்யும் Container App) மேலும், வலைப் பயன்பாடு அல்லது API-க்குச் செய்வதைப் போலவே உங்கள் முகவர் குறியீட்டையும் பயன்படுத்தும்.

இதன் பொருள், அடிப்படையில் புதிதாக எதையும் கற்கத் தேவையில்லை. azd வலைச் சேவையை எவ்வாறு நிர்வகிக்கிறது என்பதைப் புரிந்துகொண்டால், முகவரையும் அது எவ்வாறு நிர்வகிக்கிறது என்பது ஏற்கெனவே உங்களுக்குப் புரிந்துவிட்டது.

## உள்ளமைவு படிநிலை

azd-இல் தனித்தனி உள்ளமைவு நிலைகள் உள்ளன; எல்லாவற்றையும் மேலிடும் ஒரே அமைப்பு இல்லை:
- **உலகளாவிய பயனர் விருப்பத்தேர்வுகள்**: `~/.azd/config.json`இதனை நிர்வகிப்பது `azd config`.
- **திட்ட வரையறை**: `azure.yaml` சேவைகள், உள்கட்டமைப்பு மற்றும் ஹூக்குகளை வரையறுக்கிறது.
- **உள்ளூர் சூழல் தேர்வு**: `.azure/config.json`.
- **ஒவ்வொரு சூழலுக்குமான மதிப்புகள்**: `.azure/<name>/.env`இதனை நிர்வகிப்பது `azd env`; கூடுதல் அமைப்புகள் அந்தச் சூழலின் `config.json`.
- **கொடி விருப்பங்களும் செயல்முறை மாறிகளும்**: குறிப்பிட்ட கட்டளை ஆதரிக்கும் அமைப்புகளை மட்டுமே மேலெழுதும்/வழங்குநர்.

ஒரு தன்னிச்சையான `azd env set` மதிப்பு, தானாகவே உள்கட்டமைப்பு அளவுருவாகவோ பயன்படுத்தப்பட்ட பயன்பாட்டு அமைப்பாகவோ மாறாது. அதை அளவுருக் கோப்பு, ஆதரிக்கப்படும் சேவை உள்ளமைவு அல்லது ஹூக்கில் வெளிப்படையாகக் குறிப்பிடுங்கள்.

## உலகளாவிய உள்ளமைவு

### உலகளாவிய இயல்புநிலைகளை அமைத்தல்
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

### பொதுவான உலகளாவிய அமைப்புகள்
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

## 🏗️ திட்ட உள்ளமைவு

### azure.yaml கட்டமைப்பு
இந்த `azure.yaml` கோப்புதான் உங்கள் azd திட்டத்தின் மையம்:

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

இது ஒரு **திட்ட வரையறை எடுத்துக்காட்டு**, வழங்கப்பட்ட தொடக்கத் திட்டம் அல்ல. இதை இயக்குவதற்கு முன், குறிப்பிடப்பட்ட மூலக் கோப்பகங்கள், ஹூக் நிரல்கள், தொகுப்புச் செயற்குறிப்புகள் மற்றும் பொருந்தும் `infra/main.bicep`/`main.parameters.json` ஆகியவற்றை உருவாக்குங்கள். தரவுத்தளங்கள் உள்கட்டமைப்பில் இடம்பெற வேண்டும்; `postgres` என்பது உள்ளமைக்கப்பட்ட சேவை ஹோஸ்ட் அல்ல. உள்கட்டமைப்பு அளவுருக்கள் வழங்குநரின் அளவுருக் கோப்பில் இடம்பெற வேண்டும்; `infra.parameters`.

### சேவை உள்ளமைவு விருப்பங்கள்

#### ஹோஸ்ட் வகைகள்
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

#### மொழி சார்ந்த கட்டமைப்பு ஹூக்குகள்

பின்வரும் சேவைத் துணுக்குகள் ஹூக்குகளுக்கான எடுத்துக்காட்டுகள்; அவற்றை ஒவ்வொரு சேவையின் உண்மையான `project` மற்றும் `host`. `buildCommand` மற்றும் `startCommand` ஆகியவற்றுடன் இணைக்கவும்; இவை பொதுவான azd சேவைப் பண்புகள் அல்ல. பயன்பாடு, Dockerfile அல்லது ஹோஸ்ட் உள்கட்டமைப்பில் தொடக்கத்தை உள்ளமைக்கவும்.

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

## 🌟 சூழல் மேலாண்மை

### சூழல்களை உருவாக்குதல்
```bash
# Create a new environment
azd env new development

# Create with specific location
azd env new staging --location "westus2"

# Create from template
azd env new production --subscription "prod-sub-id" --location "eastus"
```

### சூழல் உள்ளமைவு
முக்கிய சூழல் மதிப்புகள் `.azure/<env-name>/.env`இல் இருக்கும்; அவற்றில் `AZURE_ENV_NAME`, `AZURE_SUBSCRIPTION_ID`மற்றும் `AZURE_LOCATION`ஆகியவை அடங்கும். கூடுதல் சூழல் JSON அமைப்புகளுக்கு `azd env config get/set` பயன்படுத்துங்கள். பின்வரும் JSON என்பது **கருத்தியல் பயன்பாட்டு நிலை**, மட்டுமே; இது azd உள்ளமைவு திட்டவட்டம் அல்ல. இதை azd கோப்புகளில் நகலெடுக்க வேண்டாம்:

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

### சூழல் மாறிகள்

**எளிய உரை விளக்கம் மட்டுமே.** வழக்கமான `azd env set` மதிப்புகள் `.azure/<name>/.env` இல் எழுதப்படும்; வாசிப்பு கட்டளைகளாலும் அச்சிடப்படலாம். எடுத்துக்காட்டு API விசையை உண்மையான அங்கீகாரச் சான்றாகப் பயன்படுத்த வேண்டாம். ரகசியங்களுக்கு, `azd env set-secret` மற்றும் வெளிப்படையான இயக்கநேர இணைப்பைப் பயன்படுத்துங்கள்.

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

### சூழல் வார்ப்புருக்கள்
திட்டத்தின் மூலக் கோப்பகத்தில், ஒரேமாதிரியான அமைப்புக்காக **ரகசியமற்ற, கைமுறையாகப் பராமரிக்கப்படும்** `.env.example` கோப்பை உருவாக்குங்கள். azd தானாகவே `env.template`:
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

### என்ற பெயருடைய கோப்பை ஏற்றாது.

ஒரு குழுவில் சூழல்களைப் பகிர்தல் **களஞ்சியத்துடன் எது பகிரப்பட வேண்டும், எது உள்ளூரிலேயே இருக்க வேண்டும்**. என்பதை ஒன்றுக்கு மேற்பட்டோர் திட்டத்தில் பணிபுரியும் போது நீங்கள் முடிவு செய்ய வேண்டும். azd ஒவ்வொரு சூழலையும் `.azure/` கோப்பகத்தில் வைத்திருக்கும்; அதிலுள்ள அனைத்தையும் களஞ்சியத்தில் சேர்க்கக் கூடாது.

**இதில் என்ன உள்ளது `.azure/`:**

```
.azure/
├── config.json              # which env is currently selected (local)
└── <env-name>/
    ├── config.json          # additional environment settings
    └── .env                 # subscription, location, outputs; may contain secrets!
```

**Git-இல் புறக்கணிக்க வேண்டியது.** azd-இன் இயல்புநிலை `.gitignore` ஏற்கெனவே விலக்குகிறது `.azure/`. அதை அப்படியே வைத்திருங்கள்— `.env` கோப்புகளில் ரகசியங்களும், அவற்றை வழங்கிய பயனருக்கே உரிய வள அடையாளங்களும் இருக்கலாம். ஒவ்வொரு குழு உறுப்பினரும் தங்கள் **சொந்த** சூழலை உள்ளூரில் உருவாக்க வேண்டும்:

```bash
# Every developer runs this once to get their own isolated environment
azd env new dev-alice
azd up
```

**சூழல்களுக்கு இடையில் மாறுதல்.** பல சூழல்களை நிர்வகிக்கும் உருவாக்குநர், கட்டளைகளை இயக்குவதற்கு முன் செயலில் உள்ள சூழலைத் தேர்ந்தெடுக்கிறார்:

```bash
azd env list                 # see all local environments and which is default
azd env select staging       # make 'staging' the active environment
azd env get-values           # confirm you're pointed at the right one
```

**குழுவுக்கு ரகசியமற்ற இயல்புநிலை மதிப்புகளை வழங்குதல்.** புறக்கணிக்கப்பட்ட `.env.example` கோப்பகத்திற்கு வெளியே `.azure/` கோப்பைச் சமர்ப்பிக்கவும். புதிய குழு உறுப்பினர்கள் அதை உள்ளூரிலுள்ள புறக்கணிக்கப்படும் கோப்பில் நகலெடுத்து, மதிப்புகளை நிரப்பி, `azd env set --file <local-file>`ஐப் பயன்படுத்தி வெளிப்படையாக இறக்குமதி செய்ய வேண்டும். செயல்படும் சூழலின் மேல் காலியான இடநிரப்பிகளை ஒருபோதும் இறக்குமதி செய்ய வேண்டாம்.

**CI/மற்றும் CD-இல் உள்ள சூழல்கள்.** பைப்லைன்கள் உங்கள் உள்ளூர் `.azure/` கோப்பகத்தைப் படிப்பதில்லை. அதற்குப் பதிலாக, சூழல் மதிப்புகளை பைப்லைன் மாறிகள் மற்றும்/ரகசியங்களாக வழங்குங்கள்; azd அவற்றை செயல்முறைச் சூழலிலிருந்து படிக்கும்:

```bash
# In CI, azd reads these from the environment, not from .azure/
export AZURE_ENV_NAME=production
export AZURE_LOCATION=eastus2
export AZURE_SUBSCRIPTION_ID="<sub-id>"
azd provision --no-prompt
azd deploy --no-prompt
```

> **பொதுவான வழிகாட்டுதல்:** உள்கட்டமைப்புக் குறியீடு (`infra/`, `azure.yaml`) Git-இல் பகிரப்படுகிறது; சூழல் *நிலையும் ரகசியங்களும்* (`.azure/`) ஒவ்வொரு உருவாக்குநருக்கும் பைப்லைனுக்கும் உரியவை. `azd pipeline config` உங்களுக்காக பைப்லைன் மாறிகளைத் தானாக அமைக்கிறது.

## 🔐 அங்கீகார உள்ளமைவு

### Azure CLI ஒருங்கிணைப்பு
```bash
# Explicit opt-in; NOT the default
azd config set auth.useAzCliAuth true

# Login with specific tenant
az login --tenant "<tenant-id>"

# Set default subscription
az account set --subscription "<subscription-id>"
```

### சேவை முதன்மை அங்கீகாரம்
CI/CD பைப்லைன்களுக்கு:
```bash
# Set environment variables
export AZURE_CLIENT_ID="your-client-id"
export AZURE_CLIENT_SECRET="your-client-secret"
export AZURE_TENANT_ID="your-tenant-id"

# Authenticate azd explicitly (prefer pipeline federation over a long-lived secret)
azd auth login --client-id "$AZURE_CLIENT_ID" \
  --client-secret "$AZURE_CLIENT_SECRET" --tenant-id "$AZURE_TENANT_ID"
```

### நிர்வகிக்கப்பட்ட அடையாளம்
Azure-இல் ஹோஸ்ட் செய்யப்பட்ட சூழல்களுக்கு:
```bash
# Enable managed identity authentication
azd auth login --managed-identity
# Alternative: choose an identity assigned to the host by client ID
azd auth login --managed-identity --client-id "<managed-identity-client-id>"
```

## 🏗️ உள்கட்டமைப்பு உள்ளமைவு

### Bicep அளவுருக்கள்
உள்கட்டமைப்பு அளவுருக்களை இதில் உள்ளமைக்கவும் `infra/main.parameters.json`:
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

### Terraform உள்ளமைவு
Terraform திட்டங்களுக்கு, azd ஒதுக்கிடங்களை `infra/main.tfvars.json`இல் மாற்றும். இந்தப் பெயர்கள் வரையறுக்கப்பட்ட Terraform உள்ளீட்டு மாறிகளுடன் பொருந்த வேண்டும்:
```json
{
  "environment_name": "${AZURE_ENV_NAME}",
  "location": "${AZURE_LOCATION}",
  "app_service_sku": "B1"
}
```

## 🚀 பயன்படுத்தல் உள்ளமைவு

### கட்டமைப்பு உள்ளமைவு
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

### Docker உள்ளமைவு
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
பாதைகள் சேவைத் திட்டத்துடன் தொடர்புடையவை. Dockerfile, அது பயன்படுத்தும் எந்த `ARG` மதிப்புகளையும் அறிவிக்க வேண்டும். பல-நிலை கட்டமைப்புக்கு, பயன்படுத்தக்கூடிய நிலையை இறுதியில் வைக்கவும் அல்லது தனிப்பயன் தொகுப்புப் பணிச்சூழலைப் பயன்படுத்தவும்; `docker.target` என்பது ஆய்வு செய்யப்பட்ட திட்டவட்டத்தில் ஆதரிக்கப்படும் பண்பு அல்ல.

## 🔧 மேம்பட்ட உள்ளமைவு

### தனிப்பயன் வளப் பெயரிடல்
```yaml
# azure.yaml fragment: override resource-group discovery where appropriate
resourceGroup: rg-${AZURE_ENV_NAME}
```

உண்மையான வளப் பெயர்களை Bicep-இல் வரையறுக்கவும்/மற்றும் வளக் குழு உருவாக்கத்தை இந்த அமைப்புடன் ஒத்திசைக்கவும். பொதுவான `naming.storageAccount` அல்லது `naming.keyVault` உள்ளமைவு விசைகள் எதுவும் இல்லை.

### பிணைய உள்ளமைவு
```json
{
  "vnetAddressPrefix": { "value": "10.0.0.0/16" },
  "subnetAddressPrefix": { "value": "10.0.1.0/24" },
  "enablePrivateEndpoints": { "value": true }
}
```

இந்த **விளக்கத்திற்கான அளவுருப் பதிவுகளை** கோப்பில் `infra/main.parameters.json` என்பதன் கீழ் `parameters`இணைத்து, பொருந்தும் அளவுருக்களை Bicep-இல் அறிவித்து பயன்படுத்தவும். இவை தனியாக எந்தச் செயலையும் செய்யாது.

### கண்காணிப்பு உள்ளமைவு
Application Insights மற்றும் Log Analytics-ஐ Bicep-இல் வழங்கவும்/Terraform-இல் வழங்கி, உங்கள் SDK-இல் பயன்பாட்டு தொலைஅளவீட்டை உள்ளமைக்கவும். இந்த வளங்களை உருவாக்கும் பொதுவான உயர்நிலை `monitoring` தொகுதி `azure.yaml` இல் இல்லை. பார்க்கவும்: [கண்காணிப்பு உள்கட்டமைப்பு](../chapter-04-infrastructure/provisioning.md#-monitoring-and-observability).

## 🎯 சூழலுக்கேற்ற உள்ளமைவுகள்

### மேம்பாட்டு சூழல்
```bash
# .azure/development/.env
DEBUG=true
LOG_LEVEL=debug
ENABLE_HOT_RELOAD=true
MOCK_EXTERNAL_APIS=true
```

### சோதனைச் சூழல்
```bash
# .azure/staging/.env
DEBUG=false
LOG_LEVEL=info
ENABLE_MONITORING=true
USE_PRODUCTION_APIS=true
```

### உற்பத்திச் சூழல்
```bash
# .azure/production/.env
DEBUG=false
LOG_LEVEL=error
ENABLE_MONITORING=true
ENABLE_SECURITY_HEADERS=true
```

## 🔍 உள்ளமைவு சரிபார்ப்பு

### உள்ளமைவைச் சரிபார்த்தல்
```bash
# Inspect supported global settings and current project
azd config options
azd show

# Test environment variables
azd env get-values

# Validate infrastructure
azd provision --preview
```

### உள்ளமைவு நிரல்கள்
சரிபார்ப்பு நிரல்களை இதில் உருவாக்கவும் `scripts/`:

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

## 🎓 சிறந்த நடைமுறைகள்

### 1. சூழல் மாறிகளைப் பயன்படுத்துங்கள்
```yaml
# Good: Use environment variables
database:
  connectionString: ${DATABASE_CONNECTION_STRING}

```

முக்கியமான மதிப்புகளை நிரலில் நேரடியாக எழுதுவதைத் தவிர்க்கவும் (தனியாகப் பிரிக்கப்பட்ட விளக்க உள்ளமைவு; அதே கோப்பில் இரண்டாவது `database` விசை அல்ல):

```yaml
# Avoid: Hardcode sensitive values
database:
  connectionString: "Server=myserver;Database=mydb;User=myuser;Password=mypassword"
```

### 2. உள்ளமைவுக் கோப்புகளை ஒழுங்கமைக்கவும்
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

### 3. பதிப்புக் கட்டுப்பாட்டைக் கருத்தில் கொள்ளவும்
```bash
# .gitignore
.azure/*/config.json         # Environment configs (contain resource IDs)
.azure/*/.env               # Environment variables (may contain secrets)
.env                        # Local environment file
```

### 4. உள்ளமைவை ஆவணப்படுத்தவும்
உங்கள் உள்ளமைவை இதில் ஆவணப்படுத்தவும் `CONFIG.md`:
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

## 🎯 நேரடிப் பயிற்சிகள்

### பயிற்சி 1: பல-சூழல் உள்ளமைவு (15 நிமிடங்கள்)

**நோக்கம்**: வெவ்வேறு மதிப்புகளுடன் மூன்று உள்ளூர் சூழல்களை உருவாக்கி உள்ளமைக்கவும். தொடக்கநிலை அமைப்பு செய்யப்பட்ட திட்டத்தில் தொடங்குங்கள்; இவை ஏற்கெனவே இருந்தால் பயன்படுத்தப்படாத பெயர்களைத் தேர்ந்தெடுக்கவும். உங்கள் வார்ப்புரு அவற்றைப் பயன்படுத்தும் வரை, இந்தப் பயன்பாட்டுக்கே உரிய மதிப்புகள் தொலைஅளவீட்டு/இயக்கநேர அமைப்புகளை மாற்றாது.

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

**வெற்றிக்கான அளவுகோல்கள்:**
- [ ] மூன்று சூழல்களும் வெற்றிகரமாக உருவாக்கப்பட்டுள்ளன
- [ ] ஒவ்வொரு சூழலுக்கும் தனித்துவமான உள்ளமைவு உள்ளது
- [ ] பிழையின்றி சூழல்களுக்கு இடையில் மாற முடிகிறது
- [ ] `azd env list` மூன்று சூழல்களையும் காட்டுகிறது

### பயிற்சி 2: Key Vault ரகசியக் குறிப்புகள் (10-20 நிமிடங்கள்)

**நோக்கம்**: எளிய உரைக்குப் பதிலாக Key Vault குறிப்பைச் சேமிக்கவும். **தொடக்க நிலை:** தொடக்கநிலை அமைப்பு செய்யப்பட்ட சூழல், Azure உள்நுழைவு, மேலும் உருவாக்குவதற்கான அனுமதிகளுடன் கூடிய Key Vault அணுகல்/மற்றும் போலி ரகசியத்தைப் படிக்கும் அணுகல். Vault செயல்பாடுகளுக்கு கட்டணம் விதிக்கப்படலாம்.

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

**வெற்றிக்கான அளவுகோல்கள்:**
- [ ] ஊடாடும் கட்டளை, தேர்ந்தெடுக்கப்பட்ட vault மற்றும் ரகசியக் குறிப்பைக் காட்டுகிறது
- [ ] உள்ளூர் `.env` கோப்பில் போலி ரகசியத்திற்குப் பதிலாக குறிப்பு உள்ளது
- [ ] இயக்கநேர அடையாளம்/RBAC மற்றும் பயன்பாடு ஆகியவற்றையும் உள்ளமைக்க வேண்டும் என்பதை விளக்க முடிகிறது

**பொதுவான சிக்கல்கள்:** 403 பிழைக்கு, சரியான vault தரவு-தளப் பங்கும் அனுமதி பரவுவதற்கான நேரமும் தேவை; `azd env set ... --secret` என்பது சரியான கட்டளை அல்ல. வழக்கமான `get-values`/`get-value` வெளியீடு மறைக்கப்பட்டிருக்கும் என்று கருத வேண்டாம். பயிற்சிக் குறிப்பை `azd env unset TRAINING_API_KEY`பயன்படுத்தி நீக்கலாம்; இதனால் vault ரகசியம் நீங்காது. அதை நீங்கள் உருவாக்கியிருந்தால் தனியாகச் சுத்தம் செய்ய வேண்டும்.

## அடுத்த படிகள்

- [உங்கள் முதல் திட்டம்](../chapter-01-foundation/first-project.md) - உள்ளமைவை நடைமுறையில் பயன்படுத்துங்கள்
- [பயன்படுத்தல் வழிகாட்டி](../chapter-04-infrastructure/deployment-guide.md) - பயன்படுத்தலுக்கு உள்ளமைவைப் பயன்படுத்துங்கள்
- [வளங்களை வழங்குதல்](../chapter-04-infrastructure/provisioning.md) - உற்பத்திக்குத் தயாரான உள்ளமைவுகள்

## குறிப்புகள்

- [azd உள்ளமைவு குறிப்பு](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/reference)
- [azure.yaml திட்டவட்டம்](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-schema)
- [சூழல் மாறிகள்](https://learn.microsoft.com/azure/developer/azure-developer-cli/manage-environment-variables)

---

**அத்தியாய வழிசெலுத்தல்:**
- **📚 பாடநெறி முகப்பு**: [தொடக்கநிலையாளர்களுக்கான AZD](../../README.md)
- **📖 தற்போதைய அத்தியாயம்**: அத்தியாயம் 3 - கட்டமைப்பு மற்றும் அங்கீகாரம்
- **⬅️ முந்தையது**: [உங்கள் முதல் திட்டம்](../chapter-01-foundation/first-project.md)
- **➡️ அடுத்த அத்தியாயம்**: [அத்தியாயம் 4: குறியீடாக உள்கட்டமைப்பு](../chapter-04-infrastructure/deployment-guide.md)
- **அடுத்த பாடம்**: [அங்கீகாரம் மற்றும் பாதுகாப்பு](authsecurity.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->