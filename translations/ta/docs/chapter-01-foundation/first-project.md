# உங்கள் முதல் திட்டம் - நடைமுறைப் பயிற்சி

**அத்தியாய வழிசெலுத்தல்:**
- **📚 பாடநெறி முகப்பு**: [தொடக்கநிலையாளர்களுக்கான AZD](../../README.md)
- **📖 தற்போதைய அத்தியாயம்**: அத்தியாயம் 1 - அடித்தளம் மற்றும் விரைவுத் தொடக்கம்
- **⬅️ முந்தையது**: [நிறுவல் மற்றும் அமைப்பு](installation.md)
- **➡️ அடுத்து**: [உங்கள் சொந்த செயலியைப் பயன்படுத்துங்கள்](bring-your-own-app.md)
- **🚀 அடுத்த அத்தியாயம்**: [அத்தியாயம் 2: AI-முதன்மை மேம்பாடு](../chapter-02-ai-development/microsoft-foundry-integration.md)

## அறிமுகம்

உங்கள் முதல் Azure Developer CLI திட்டத்திற்கு வரவேற்கிறோம்! React முன்புறம், Node.js API மற்றும் Azure Cosmos DB கொண்ட செய்யவேண்டியவை செயலியை நீங்கள் பயன்படுத்துவீர்கள். இந்த வார்ப்புரு அதன் வரலாற்றுப் பெயரான `todo-nodejs-mongo`என்பதைத் தக்கவைத்துள்ளது; தற்போதைய உள்கட்டமைப்பு NoSQL-க்கான Cosmos DB-ஐப் பயன்படுத்துகிறது. ஆகவே, பதிவிறக்கம் செய்த README-ஐ ஆய்ந்து, பெயரை வைத்து தரவுத்தள API-ஐ `infra/` ஊகிக்காமல் இருங்கள்.

> இதனுடன் ஒப்பாய்வு செய்யப்பட்டது `azd 1.37.2` மற்றும் பொது வார்ப்புரு 2026 நவம்பரில். கீழுள்ள எடுத்துக்காட்டுகள் Bash-ஐப் பயன்படுத்துகின்றன; JSON தரவைப் பிரித்தெடுக்கவும் `jq`தேவை. Azure வெளியீடுகளுக்குக் கட்டணம் ஏற்படும்; இந்த ஆய்வின்போது அவை இயக்கப்படவில்லை.

> **காப்பகப்படுத்தப்பட்ட வார்ப்புரு குறிப்பு (2026-12-10):** வெளிப்புற `todo-*` களஞ்சியங்கள்
> இந்த வரலாற்று வழிகாட்டியில் பயன்படுத்தப்பட்டவை இப்போது காப்பகப்படுத்தப்பட்டுள்ளன. அவற்றின் சார்பு/இயக்கநேர
> ஒத்திசைவு இந்தப் பாடநெறியின் தற்போதைய மாதிரிச் சோதனைகளால் சரிபார்க்கப்படவில்லை. பராமரிக்கப்படும்
> முதல் வெளியீட்டுக்கு, இதைப் பின்பற்றவும்:
> [உள்ளூர் Flask API வழிகாட்டி](../../examples/container-app/simple-flask-api/README.md).
> கீழே உள்ள பழைய வார்ப்புருக் கட்டளைகளை தற்போதைய பரிந்துரைக்கப்பட்ட வழிமுறையாகக் கருத வேண்டாம்.

## கற்றல் இலக்குகள்

இந்தப் பயிற்சியை முடிப்பதன் மூலம், நீங்கள்:
- வார்ப்புருக்களைப் பயன்படுத்தி azd திட்டத் தொடக்கப் பணிச்சூழலைக் கற்றுக்கொள்வீர்கள்
- Azure Developer CLI திட்டக் கட்டமைப்பு மற்றும் உள்ளமைவுக் கோப்புகளைப் புரிந்துகொள்வீர்கள்
- உள்கட்டமைப்பு வழங்கலுடன் முழுமையான செயலி வெளியீட்டைச் செய்வீர்கள்
- செயலி புதுப்பிப்புகள் மற்றும் மறுவெளியீட்டு உத்திகளைச் செயல்படுத்துவீர்கள்
- மேம்பாடு மற்றும் நிலைப்படுத்தலுக்கான பல சூழல்களை நிர்வகிப்பீர்கள்
- வளங்களைச் சுத்தப்படுத்துதல் மற்றும் செலவு மேலாண்மை நடைமுறைகளைப் பயன்படுத்துவீர்கள்

## கற்றல் விளைவுகள்

முடிவில், உங்களால் இவற்றைச் செய்ய முடியும்:
- வார்ப்புருக்களிலிருந்து azd திட்டங்களைத் தனித்துவமாகத் தொடங்கி உள்ளமைத்தல்
- azd திட்டக் கட்டமைப்புகளைத் திறம்பட ஆராய்ந்து மாற்றியமைத்தல்
- ஒற்றைக் கட்டளைகளைப் பயன்படுத்தி முழு அடுக்கு செயலிகளை Azure-இல் வெளியிடுதல்
- பொதுவான வெளியீட்டுச் சிக்கல்கள் மற்றும் அங்கீகாரப் பிரச்சினைகளைத் தீர்த்தல்
- வெவ்வேறு வெளியீட்டுக் கட்டங்களுக்கான பல Azure சூழல்களை நிர்வகித்தல்
- செயலி புதுப்பிப்புகளுக்கான தொடர்ச்சியான வெளியீட்டுப் பணிச்சூழல்களைச் செயல்படுத்துதல்

## தொடங்குதல்

### முன்நிபந்தனைகள் சரிபார்ப்புப் பட்டியல்
- ✅ Azure Developer CLI நிறுவப்பட்டுள்ளது ([நிறுவல் வழிகாட்டி](installation.md))
- ✅ AZD அங்கீகாரம் முடிக்கப்பட்டது; இதைப் பயன்படுத்தி `azd auth login`
- ✅ உங்கள் கணினியில் Git நிறுவப்பட்டுள்ளது
- ✅ Node.js 22 LTS (அல்லது பதிவிறக்கம் செய்த வார்ப்புருவுக்குத் தேவையான ஆதரிக்கப்படும் பதிப்பு)
- ✅ Visual Studio Code (பரிந்துரைக்கப்படுகிறது)

தொடர்வதற்கு முன், களஞ்சியத்தின் மூல அடைவிலிருந்து அமைப்பு சரிபார்ப்பியை இயக்கவும்:

**Windows:** `./validate-setup.ps1`

**macOS / Linux:** `bash ./validate-setup.sh`

### உங்கள் அமைப்பைச் சரிபார்க்கவும்
```bash
# Check azd installation
azd version

# Check AZD authentication
azd auth login --check-status
```

### விருப்பத்தேர்வான Azure CLI அங்கீகாரத்தைச் சரிபார்க்கவும்

```bash
az account show
```

### Node.js பதிப்பைச் சரிபார்க்கவும்
```bash
node --version
```

## படி 1: ஒரு வார்ப்புருவைத் தேர்ந்தெடுத்து தொடங்கவும்

React முன்புறமும் Node.js API பின்புறமும் கொண்ட பிரபலமான செய்யவேண்டியவை செயலி வார்ப்புருவுடன் தொடங்குவோம்.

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

### இப்போது என்ன நடந்தது?
- வார்ப்புருக் குறியீடு உங்கள் உள்ளூர் கோப்பகத்தில் பதிவிறக்கப்பட்டது
- சேவை வரையறைகளுடன் ஒரு `azure.yaml` கோப்பு உருவாக்கப்பட்டது
- உள்கட்டமைப்புக் குறியீடு `infra/` கோப்பகத்தில் அமைக்கப்பட்டது
- சூழல் உள்ளமைவு உருவாக்கப்பட்டது

## படி 2: திட்டக் கட்டமைப்பை ஆராயுங்கள்

azd நமக்காக உருவாக்கியவற்றைப் பார்ப்போம்:

```bash
# View the project structure
tree /f   # Windows
# or
find . -type f | head -20   # macOS/Linux
```

நீங்கள் இவற்றைக் காண வேண்டும்:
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

### புரிந்துகொள்ள வேண்டிய முக்கியக் கோப்புகள்

**azure.yaml** - உங்கள் azd திட்டத்தின் மையம்:
```bash
# View the project configuration
cat azure.yaml
```

**infra/main.bicep** - உள்கட்டமைப்பு வரையறை:
```bash
# View the infrastructure code
head -30 infra/main.bicep
```

## படி 3: உங்கள் திட்டத்தைத் தனிப்பயனாக்குங்கள் (விருப்பத்தேர்வு)

வெளியிடுவதற்கு முன், செயலியைத் தனிப்பயனாக்கலாம்:

### முன்புறத்தை மாற்றியமைக்கவும்
```bash
# Open the React app component
code src/web/src/layout/header.tsx
```

ஒரு எளிய மாற்றத்தைச் செய்யுங்கள்:
```tsx
// Replace the existing <Text variant="xLarge">ToDo</Text> element
<Text variant="xLarge">My Awesome Todo App</Text>
```

### சூழல் மாறிகளை உள்ளமைக்கவும்
```bash
# Set custom environment variables
azd env set WEBSITE_TITLE "My First AZD App"
azd env set API_VERSION "v1.18"
# View all environment variables
azd env get-values
```

இந்த இரண்டு தனிப்பயன் மதிப்புகளும் உள்ளூரில் சேமிக்கப்படுவதை மட்டுமே காட்டுகின்றன. இயல்புநிலை வார்ப்புரு இவற்றைப் பயன்படுத்துவதில்லை: `WEBSITE_TITLE` அல்லது `API_VERSION`எனவே அவை செயலியை மாற்றுவதில்லை. மேலே செய்யப்பட்ட வெளிப்படையான மூலக் குறியீட்டுத் திருத்தம் காட்டப்படும் தலைப்பை மாற்றுகிறது.

## படி 4: Azure-இல் வெளியிடுங்கள்

இப்போது உற்சாகமான பகுதி - அனைத்தையும் Azure-இல் வெளியிடுவோம்!

```bash
# Deploy infrastructure and application
azd up

# This command will:
# 1. Provision Azure resources (App Service, Cosmos DB, etc.)
# 2. Build your application
# 3. Deploy to the provisioned resources
# 4. Display the application URL
```

### வெளியீட்டின்போது என்ன நடக்கிறது?

இந்தப் பணிச்சூழல் உள்கட்டமைப்பை வழங்கி, தொகுப்புகளைத் தயாரித்து,/குறியீட்டை வெளியிடுகிறது. சரியான வரிசையை இதன் மூலம் தனிப்பயனாக்கலாம்: `workflows.up` இல் `azure.yaml`; இந்த வார்ப்புரு வழங்குதல், அதைத் தொடர்ந்து வெளியிடுதல் என்ற வரிசையைக் குறிப்பிடுகிறது. எல்லா வார்ப்புருக்களுக்கும் பொதுவான கட்ட வரிசை ஒன்று உண்டு என நம்ப வேண்டாம்.

### எதிர்பார்க்கப்படும் வெளியீடு
```
Packaging services (azd package)

SUCCESS: Your up workflow to provision and deploy to Azure completed in 4 minutes 32 seconds.

You can view the resources created under the resource group rg-my-first-azd-app-dev in the Azure portal:
https://portal.azure.com/#@/resource/subscriptions/{subscription-id}/resourceGroups/rg-my-first-azd-app-dev

Navigate to the Todo app at:
https://app-web-abc123def.azurewebsites.net
```

## படி 5: உங்கள் செயலியைச் சோதிக்கவும்

### உங்கள் செயலியை அணுகவும்
வெளியீட்டு முடிவில் வழங்கப்பட்ட URL-ஐச் சொடுக்கவும், அல்லது எப்போது வேண்டுமானாலும் அதைப் பெறவும்:
```bash
# Get application endpoints
azd show

# Open the application in your browser
azd show --output json | jq -er '.services.web.ingressUrl'
```

### செய்யவேண்டியவை செயலியைச் சோதிக்கவும்
1. **செய்யவேண்டிய ஒன்றைச் சேர்க்கவும்** - "Add Todo" என்பதைச் சொடுக்கி ஒரு பணியை உள்ளிடவும்
2. **முடிந்ததாகக் குறிக்கவும்** - முடிக்கப்பட்ட பணிகளைத் தேர்வுசெய்யவும்
3. **உருப்படிகளை நீக்கவும்** - இனி தேவையில்லாத செய்யவேண்டியவற்றை அகற்றவும்

### உங்கள் செயலியைக் கண்காணிக்கவும்
```bash
# Open Azure portal for your resources
azd monitor

# View application logs
azd monitor --logs

# View live metrics
azd monitor --live
```

### ✅ உங்கள் வெளியீட்டைச் சரிபார்க்கவும்

தொடர்வதற்கு முன், எல்லாம் உண்மையில் செயல்படுகிறதா என்பதை உறுதிசெய்ய இந்த விரைவுப் பட்டியலைச் சரிபார்க்கவும்—"வெளியீடு வெற்றியடைந்தது" என்றால் "செயலி செயல்படுகிறது" என்று கருத வேண்டாம்:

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

**வெளியீடு சரிபார்க்கப்பட்டதாகக் கருதப்படுவது:**
- ✅ `azd show` அணுகக்கூடிய முனைப்புள்ளி URL-ஐப் பட்டியலிடும்போது
- ✅ URL பிழையின்றி உங்கள் உலாவியில் திறக்கிறது
- ✅ அடிப்படை அம்சங்கள் செயல்படுகின்றன (சேர்த்தல்/முடித்ததாகக் குறித்தல்/செய்யவேண்டிய ஒன்றை நீக்குதல்)
- ✅ `azd monitor --logs` எதிர்பாராத பிழைகள் இன்றி கோரிக்கைகள் வந்தடைவதைக் காட்டுகிறது

ஏதேனும் சரிபார்ப்பு தோல்வியடைந்தால், இதற்குச் செல்லவும்: [அத்தியாயம் 7: சிக்கல் தீர்த்தல்](../chapter-07-troubleshooting/README.md).

## படி 6: மாற்றங்களைச் செய்து மறுவெளியிடுங்கள்

ஒரு மாற்றத்தைச் செய்து, புதுப்பிப்பது எவ்வளவு எளிது என்பதைப் பார்ப்போம்:

### API-ஐ மாற்றியமைக்கவும்
```bash
# Edit the API code
code src/api/src/routes/lists.ts
```

தனிப்பயன் பதில் தலைப்பைச் சேர்க்கவும்:
```javascript
// Find a route handler and add:
res.header('X-Powered-By', 'Azure Developer CLI');
```

### குறியீட்டு மாற்றங்களை மட்டும் வெளியிடுங்கள்
```bash
# Deploy only the application code (skip infrastructure)
azd deploy

# This is much faster than 'azd up' since infrastructure already exists
```

## படி 7: பல சூழல்களை நிர்வகிக்கவும்

உற்பத்திச் சூழலுக்கு முன் மாற்றங்களைச் சோதிக்க ஒரு நிலைப்படுத்தல் சூழலை உருவாக்கவும்:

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

### சூழல்களின் ஒப்பீடு
```bash
# View dev environment
azd env select dev
azd show

# View staging environment  
azd env select staging
azd show
```

## படி 8: வளங்களைச் சுத்தப்படுத்தவும்

சோதனைகளை முடித்ததும், தொடர்ந்து ஏற்படும் கட்டணங்களைத் தவிர்க்க வளங்களைச் சுத்தப்படுத்தவும்:

```bash
# Review and delete BOTH environments created in this tutorial
azd down --environment dev
azd down --environment staging

# Automation alternative for a selected disposable environment:
# azd down --environment dev --force --purge
# --purge affects supported soft-deleted Azure resources, not local .azure files.
```

## பாரம்பரிய செயலி மற்றும் AI-இயங்கும் செயலி: ஒரே பணிச்சூழல்

நீங்கள் இப்போது ஒரு பாரம்பரிய வலைச் செயலியை வெளியிட்டீர்கள். ஆனால் Microsoft Foundry Models மூலம் இயங்கும் அரட்டைச் செயலி போன்ற AI-இயங்கும் செயலியை வெளியிட விரும்பினால் என்ன செய்வது?

நல்ல செய்தி: **பணிச்சூழல் ஒன்றே.**

| படி | பாரம்பரிய செய்யவேண்டியவை செயலி | AI அரட்டைச் செயலி |
|------|-----------------|-------------|
| தொடங்குதல் (காலியான கோப்பகம்) | `azd init --template todo-nodejs-mongo .` | `azd init --template azure-search-openai-demo .` |
| அங்கீகரித்தல் | `azd auth login` | `azd auth login` |
| வெளியிடுதல் | `azd up` | `azd up` |
| கண்காணித்தல் | `azd monitor` | `azd monitor` |
| சுத்தப்படுத்துதல் | `azd down --force --purge` | `azd down --force --purge` |

வாழ்க்கைச் சுழற்சிக் கட்டளைகள் ஒன்றே; ஆனால் முன்நிபந்தனைகள் வேறுபடுகின்றன. AI வார்ப்புருவுக்கு மாதிரி அணுகல், பிராந்திய ஒதுக்கீடு, தரவு உட்செலுத்தல் மற்றும் கூடுதல் உள்ளமைவு தேவைப்படலாம். வெளியிடுவதற்கு முன் அதன் README-ஐப் படிக்கவும்; `azd up` காணாமல் உள்ள அனுமதிகளையோ ஒதுக்கீட்டையோ வழங்க முடியாது.

இதுவே azd-இன் அடிப்படைக் கொள்கை: **ஒரே பணிச்சூழல், எந்தப் பணிச்சுமைக்கும்.** இந்தப் பயிற்சியில் நீங்கள் பழகிய திறன்கள்—தொடங்குதல், வெளியிடுதல், கண்காணித்தல், மறுவெளியிடுதல் மற்றும் சுத்தப்படுத்துதல்—AI செயலிகள் மற்றும் முகவர்களுக்கும் சமமாகப் பொருந்தும்.

---

## நீங்கள் கற்றவை

வாழ்த்துகள்! நீங்கள் வெற்றிகரமாக:
- ✅ ஒரு வார்ப்புருவிலிருந்து azd திட்டத்தைத் தொடங்கியுள்ளீர்கள்
- ✅ திட்டக் கட்டமைப்பு மற்றும் முக்கியக் கோப்புகளை ஆராய்ந்துள்ளீர்கள்
- ✅ முழு அடுக்கு செயலியை Azure-இல் வெளியிட்டுள்ளீர்கள்
- ✅ குறியீட்டு மாற்றங்களைச் செய்து மறுவெளியிட்டுள்ளீர்கள்
- ✅ பல சூழல்களை நிர்வகித்துள்ளீர்கள்
- ✅ வளங்களைச் சுத்தப்படுத்தியுள்ளீர்கள்

## 🎯 திறன் சரிபார்ப்புப் பயிற்சிகள்

### பயிற்சி 1: வேறொரு வார்ப்புருவை வெளியிடுங்கள் (15 நிமிடங்கள்)
**இலக்கு**: azd init மற்றும் வெளியீட்டுப் பணிச்சூழலில் தேர்ச்சி பெற்றதை நிரூபிக்கவும்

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

**வெற்றிக்கான அளவுகோல்கள்:**
- [ ] செயலி பிழைகள் இன்றி வெளியிடப்படுகிறது
- [ ] உலாவியில் செயலியின் URL-ஐ அணுக முடிகிறது
- [ ] செயலி சரியாகச் செயல்படுகிறது (சேர்த்தல்/செய்யவேண்டியவற்றை அகற்றுதல்)
- [ ] எல்லா வளங்களும் வெற்றிகரமாகச் சுத்தப்படுத்தப்பட்டன

### பயிற்சி 2: உள்ளமைவைத் தனிப்பயனாக்குங்கள் (20 நிமிடங்கள்)
**இலக்கு**: இயக்கநேர உள்ளமைவாகத் தவறாகக் கருதாமல், சூழல் மதிப்புகளை உள்ளூரில் சேமிப்பதைப் பயிற்சி செய்யுங்கள்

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

**வெற்றிக்கான அளவுகோல்கள்:**
- [ ] தனிப்பயன் சூழல் வெற்றிகரமாக உருவாக்கப்பட்டது
- [ ] சூழல் மாறிகள் அமைக்கப்பட்டு மீட்டெடுக்க முடிகிறது
- [ ] `azd env get-value APP_TITLE` வெளியிடுகிறது `My Custom Todo App`
- [ ] குறியீடு அல்லது/உள்கட்டமைப்பு அவற்றைப் பயன்படுத்தாவிட்டால், இந்த மதிப்புகள் இயல்புநிலை செயலியை ஏன் மாற்றுவதில்லை என்பதை விளக்க முடிகிறது

### பயிற்சி 3: பல்சூழல் பணிச்சூழல் (25 நிமிடங்கள்)
**இலக்கு**: சூழல் மேலாண்மை மற்றும் வெளியீட்டு உத்திகளில் தேர்ச்சி பெறுங்கள்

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

**வெற்றிக்கான அளவுகோல்கள்:**
- [ ] வெவ்வேறு உள்ளமைவுகளுடன் இரண்டு சூழல்கள் உருவாக்கப்பட்டன
- [ ] இரண்டு சூழல்களும் வெற்றிகரமாக வெளியிடப்பட்டன
- [ ] சூழல்களுக்கு இடையில் மாற முடிகிறது; இதைப் பயன்படுத்தி `azd env select`
- [ ] சூழல்களுக்கு இடையில் சூழல் மாறிகள் வேறுபடுகின்றன
- [ ] இரண்டு சூழல்களும் வெற்றிகரமாகச் சுத்தப்படுத்தப்பட்டன

## 📊 உங்கள் முன்னேற்றம்

**செலவிட்ட நேரம்**: ~60-90 நிமிடங்கள்  
**பெற்ற திறன்கள்**:
- ✅ வார்ப்புரு அடிப்படையிலான திட்டத் தொடக்கம்
- ✅ Azure வள வழங்கல்
- ✅ செயலி வெளியீட்டுப் பணிச்சூழல்கள்
- ✅ சூழல் மேலாண்மை
- ✅ உள்ளமைவு மேலாண்மை
- ✅ வளங்களைச் சுத்தப்படுத்துதல் மற்றும் செலவு மேலாண்மை

**அடுத்த நிலை**: இதற்குத் தயாராக உள்ளீர்கள்: [உள்ளமைவு வழிகாட்டி](../chapter-03-configuration/configuration.md) மேம்பட்ட உள்ளமைவு முறைகளைக் கற்றுக்கொள்ள!

## பொதுவான சிக்கல்களைத் தீர்த்தல்

### அங்கீகாரப் பிழைகள்
```bash
# Re-authenticate with azd (az login does not refresh azd's default credentials)
azd auth login

# Verify the selected environment's subscription
azd env get-value AZURE_SUBSCRIPTION_ID
```

### வெளியீட்டுத் தோல்விகள்
```bash
# Enable debug logging
azd up --debug

# View application logs in Azure
azd monitor --logs

# For Container Apps, use Azure CLI:
# az containerapp logs show --name <app-name> --resource-group <rg-name> --follow
```

### வளப் பெயர் முரண்பாடுகள்
```bash
# Use a unique environment name
azd env new dev-$(whoami)-$(date +%s)
```

### துறைமுகம்/பிணையச் சிக்கல்கள்
```bash
# Check if ports are available
netstat -an | grep :3000
netstat -an | grep :3100
```

## அடுத்த படிகள்

உங்கள் முதல் திட்டத்தை முடித்துள்ளதால், இந்த மேம்பட்ட தலைப்புகளை ஆராயுங்கள்:

### உள்கட்டமைப்பைத் தனிப்பயனாக்குங்கள்
- [குறியீடாக உள்கட்டமைப்பு](../chapter-04-infrastructure/provisioning.md)
- [தரவுத்தள உள்கட்டமைப்பைச் சேர்க்கவும்](../chapter-04-infrastructure/provisioning.md#%EF%B8%8F-database-provisioning)

### CI அமைக்கவும்/CD
- [வெளியீட்டு வழிகாட்டி](../chapter-04-infrastructure/deployment-guide.md) - முழுமையான CI/CD பணிச்சூழல்கள்
- [Azure Developer CLI ஆவணங்கள்](https://learn.microsoft.com/azure/developer/azure-developer-cli/configure-devops-pipeline) - பைப்லைன் உள்ளமைவு

### 3. உற்பத்திச் சூழலுக்கான சிறந்த நடைமுறைகள்
- [வெளியீட்டு வழிகாட்டி](../chapter-04-infrastructure/deployment-guide.md) - பாதுகாப்பு, செயல்திறன் மற்றும் கண்காணிப்பு

### 4. மேலும் பல வார்ப்புருக்களை ஆராயுங்கள்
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

## கூடுதல் வளங்கள்

### கற்றல் பொருட்கள்
- [Azure Developer CLI ஆவணங்கள்](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure கட்டமைப்பு மையம்](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure நன்கு வடிவமைக்கப்பட்ட கட்டமைப்புச் சட்டகம்](https://learn.microsoft.com/en-us/azure/well-architected/)

### சமூகம் மற்றும் ஆதரவு
- [Azure Developer CLI GitHub](https://github.com/Azure/azure-dev)
- [Azure Developer சமூகம்](https://techcommunity.microsoft.com/t5/azure-developer-community/ct-p/AzureDevCommunity)
- [Stack Overflow - azure-developer-cli](https://stackoverflow.com/questions/tagged/azure-developer-cli)

### வார்ப்புருக்கள் மற்றும் எடுத்துக்காட்டுகள்
- [அதிகாரப்பூர்வ வார்ப்புருக் காட்சியகம்](https://azure.github.io/awesome-azd/)
- [சமூக வார்ப்புருப் பங்களிப்புகள்](https://github.com/Azure/awesome-azd)
- [செய்யவேண்டியவை வார்ப்புரு மூலக் குறியீடு](https://github.com/Azure-Samples/todo-nodejs-mongo)

---

**உங்கள் முதல் azd திட்டத்தை முடித்ததற்கு வாழ்த்துகள்!** நம்பிக்கையுடன் Azure-இல் அற்புதமான செயலிகளை உருவாக்கி வெளியிட இப்போது நீங்கள் தயாராக உள்ளீர்கள்.

---

**அத்தியாய வழிசெலுத்தல்:**
- **📚 பாடநெறி முகப்பு**: [தொடக்கநிலையாளர்களுக்கான AZD](../../README.md)
- **📖 தற்போதைய அத்தியாயம்**: அத்தியாயம் 1 - அடித்தளம் மற்றும் விரைவுத் தொடக்கம்
- **⬅️ முந்தையது**: [நிறுவல் மற்றும் அமைப்பு](installation.md)
- **➡️ அடுத்து**: [உங்கள் சொந்த செயலியைப் பயன்படுத்துங்கள்](bring-your-own-app.md)
- **🚀 அடுத்த அத்தியாயம்**: [அத்தியாயம் 2: AI-முதன்மை மேம்பாடு](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->