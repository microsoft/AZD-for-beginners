# നിങ്ങളുടെ ആദ്യ പ്രോജക്റ്റ് - പ്രായോഗിക ട്യൂട്ടോറിയൽ

**അധ്യായ നാവിഗേഷൻ:**
- **📚 കോഴ്‌സ് ഹോം**: [തുടക്കക്കാർക്കുള്ള AZD](../../README.md)
- **📖 നിലവിലെ അധ്യായം**: അധ്യായം 1 - അടിസ്ഥാനം & ദ്രുതാരംഭം
- **⬅️ മുമ്പത്തേത്**: [ഇൻസ്റ്റാളേഷനും സജ്ജീകരണവും](installation.md)
- **➡️ അടുത്തത്**: [നിങ്ങളുടെ സ്വന്തം ആപ്പ് കൊണ്ടുവരൂ](bring-your-own-app.md)
- **🚀 അടുത്ത അധ്യായം**: [അധ്യായം 2: AI-ആദ്യ വികസനം](../chapter-02-ai-development/microsoft-foundry-integration.md)

## ആമുഖം

നിങ്ങളുടെ ആദ്യ Azure Developer CLI പ്രോജക്റ്റിലേക്ക് സ്വാഗതം! React ഫ്രണ്ട്‌എൻഡ്, Node.js API, Azure Cosmos DB എന്നിവയുള്ള ഒരു ചെയ്യേണ്ട കാര്യങ്ങളുടെ ആപ്പ് നിങ്ങൾ വിന്യസിക്കും. ടെംപ്ലേറ്റ് പഴയ പേര് `todo-nodejs-mongo`നിലനിർത്തുന്നു; നിലവിലെ ഇൻഫ്രാസ്ട്രക്ചർ Cosmos DB for NoSQL ആണ് ഉപയോഗിക്കുന്നത്. അതിനാൽ ഡൗൺലോഡ് ചെയ്ത README പരിശോധിക്കുകയും `infra/` പേരിനെ ആശ്രയിച്ച് ഡാറ്റാബേസ് API എന്താണെന്ന് ഊഹിക്കാതിരിക്കുകയും ചെയ്യുക.

> ഇതുമായി താരതമ്യം ചെയ്ത് അവലോകനം ചെയ്തത് `azd 1.37.2` 2026 നവംബറിൽ ഇവിടെയും പൊതുവായ ടെംപ്ലേറ്റിലും. താഴെയുള്ള ഉദാഹരണങ്ങൾ Bash ഉപയോഗിക്കുന്നു; JSON എടുക്കുന്നതിനും `jq`ആവശ്യമാണ്. Azure വിന്യാസങ്ങൾക്ക് ചെലവുണ്ടാകും; ഈ അവലോകനത്തിനിടെ വിന്യാസങ്ങൾ നടത്തിയിട്ടില്ല.

> **ആർക്കൈവ് ചെയ്ത ടെംപ്ലേറ്റിനെക്കുറിച്ചുള്ള അറിയിപ്പ് (2026-12-10):** പുറം `todo-*` റിപ്പോസിറ്ററികൾ
> ഈ ചരിത്രപരമായ നടത്തിപ്പിൽ ഉപയോഗിച്ചവ ഇപ്പോൾ ആർക്കൈവ് ചെയ്തിരിക്കുന്നു. അവയുടെ ഡിപെൻഡൻസി/റൺടൈം
> അനുയോജ്യത ഈ കോഴ്‌സിന്റെ നിലവിലെ സാമ്പിൾ പരിശോധനകൾ വഴി സ്ഥിരീകരിച്ചിട്ടില്ല. ആദ്യ വിന്യാസത്തിനായി പരിപാലിക്കപ്പെടുന്ന മാർഗം വേണമെങ്കിൽ,
> ഇത് പിന്തുടരുക:
> [പ്രാദേശിക Flask API നടത്തിപ്പ്](../../examples/container-app/simple-flask-api/README.md).
> താഴെയുള്ള പഴയ ടെംപ്ലേറ്റ് കമാൻഡുകളെ ഇപ്പോൾ ശുപാർശ ചെയ്യുന്ന മാർഗമായി കണക്കാക്കരുത്.

## പഠന ലക്ഷ്യങ്ങൾ

ഈ ട്യൂട്ടോറിയൽ പൂർത്തിയാക്കുമ്പോൾ, നിങ്ങൾക്ക് ഇവ ചെയ്യാനാകും:
- ടെംപ്ലേറ്റുകൾ ഉപയോഗിച്ചുള്ള azd പ്രോജക്റ്റ് ആരംഭിക്കൽ നടപടിക്രമം പൂർണമായി കൈകാര്യം ചെയ്യുക
- Azure Developer CLI പ്രോജക്റ്റിന്റെ ഘടനയും കോൺഫിഗറേഷൻ ഫയലുകളും മനസ്സിലാക്കുക
- ഇൻഫ്രാസ്ട്രക്ചർ ഒരുക്കുന്നതുൾപ്പെടെ Azure-ലേക്കുള്ള പൂർണ ആപ്പ് വിന്യാസം നടത്തുക
- ആപ്പ് അപ്‌ഡേറ്റുകളും പുനർവിന്യാസ തന്ത്രങ്ങളും നടപ്പിലാക്കുക
- വികസനത്തിനും സ്റ്റേജിങ്ങിനുമായി ഒന്നിലധികം പരിതസ്ഥിതികൾ കൈകാര്യം ചെയ്യുക
- റിസോഴ്‌സ് വൃത്തിയാക്കലും ചെലവ് നിയന്ത്രണ രീതികളും പ്രയോഗിക്കുക

## പഠന ഫലങ്ങൾ

പൂർത്തിയാകുമ്പോൾ, നിങ്ങൾക്ക് ഇവ ചെയ്യാനാകും:
- ടെംപ്ലേറ്റുകളിൽ നിന്ന് azd പ്രോജക്റ്റുകൾ സ്വതന്ത്രമായി ആരംഭിക്കുകയും കോൺഫിഗർ ചെയ്യുകയും ചെയ്യുക
- azd പ്രോജക്റ്റ് ഘടനകൾ ഫലപ്രദമായി പരിശോധിക്കുകയും മാറ്റം വരുത്തുകയും ചെയ്യുക
- ഒറ്റ കമാൻഡുകൾ ഉപയോഗിച്ച് പൂർണ-സ്റ്റാക്ക് ആപ്പുകൾ Azure-ലേക്ക് വിന്യസിക്കുക
- സാധാരണ വിന്യാസ പ്രശ്നങ്ങളും പ്രാമാണീകരണ പ്രശ്നങ്ങളും പരിഹരിക്കുക
- വിന്യാസത്തിന്റെ വിവിധ ഘട്ടങ്ങൾക്കായി ഒന്നിലധികം Azure പരിതസ്ഥിതികൾ കൈകാര്യം ചെയ്യുക
- ആപ്പ് അപ്‌ഡേറ്റുകൾക്കായി തുടർച്ചയായ വിന്യാസ പ്രവാഹങ്ങൾ നടപ്പിലാക്കുക

## ആരംഭിക്കുക

### മുൻവ്യവസ്ഥകളുടെ ചെക്ക്‌ലിസ്റ്റ്
- ✅ Azure Developer CLI ഇൻസ്റ്റാൾ ചെയ്തിട്ടുണ്ട് ([ഇൻസ്റ്റാളേഷൻ മാർഗ്ഗനിർദ്ദേശം](installation.md))
- ✅ ഇതുപയോഗിച്ച് AZD പ്രാമാണീകരണം പൂർത്തിയാക്കിയിട്ടുണ്ട് `azd auth login`
- ✅ നിങ്ങളുടെ സിസ്റ്റത്തിൽ Git ഇൻസ്റ്റാൾ ചെയ്തിട്ടുണ്ട്
- ✅ Node.js 22 LTS (അല്ലെങ്കിൽ ഡൗൺലോഡ് ചെയ്ത ടെംപ്ലേറ്റ് ആവശ്യപ്പെടുന്ന പിന്തുണയുള്ള പതിപ്പ്)
- ✅ Visual Studio Code (ശുപാർശ ചെയ്യുന്നു)

തുടരുന്നതിന് മുമ്പ്, റിപ്പോസിറ്ററിയുടെ റൂട്ട് ഡയറക്ടറിയിൽ നിന്ന് സജ്ജീകരണ വാലിഡേറ്റർ പ്രവർത്തിപ്പിക്കുക:

**Windows:** `./validate-setup.ps1`

**macOS / Linux:** `bash ./validate-setup.sh`

### സജ്ജീകരണം പരിശോധിക്കുക
```bash
# Check azd installation
azd version

# Check AZD authentication
azd auth login --check-status
```

### ഐച്ഛിക Azure CLI പ്രാമാണീകരണം പരിശോധിക്കുക

```bash
az account show
```

### Node.js പതിപ്പ് പരിശോധിക്കുക
```bash
node --version
```

## ഘട്ടം 1: ഒരു ടെംപ്ലേറ്റ് തിരഞ്ഞെടുത്ത് ആരംഭിക്കുക

React ഫ്രണ്ട്‌എൻഡും Node.js API ബാക്ക്‌എൻഡും ഉൾപ്പെടുന്ന ജനപ്രിയമായ ഒരു ചെയ്യേണ്ട കാര്യങ്ങളുടെ ആപ്പ് ടെംപ്ലേറ്റിൽ നിന്ന് തുടങ്ങാം.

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

### ഇപ്പോൾ എന്താണ് സംഭവിച്ചത്?
- ടെംപ്ലേറ്റ് കോഡ് നിങ്ങളുടെ പ്രാദേശിക ഡയറക്ടറിയിലേക്ക് ഡൗൺലോഡ് ചെയ്തു
- സേവന നിർവചനങ്ങളുള്ള ഒരു `azure.yaml` ഫയൽ സൃഷ്ടിച്ചു
- ഇതിൽ ഇൻഫ്രാസ്ട്രക്ചർ കോഡ് സജ്ജമാക്കി `infra/` ഡയറക്ടറി
- ഒരു പരിസ്ഥിതി കോൺഫിഗറേഷൻ സൃഷ്ടിച്ചു

## ഘട്ടം 2: പ്രോജക്റ്റ് ഘടന പരിശോധിക്കുക

azd നമുക്കായി സൃഷ്ടിച്ചത് എന്താണെന്ന് പരിശോധിക്കാം:

```bash
# View the project structure
tree /f   # Windows
# or
find . -type f | head -20   # macOS/Linux
```

നിങ്ങൾക്ക് കാണാനാകുന്നത്:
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

### മനസ്സിലാക്കേണ്ട പ്രധാന ഫയലുകൾ

**azure.yaml** - നിങ്ങളുടെ azd പ്രോജക്റ്റിന്റെ കേന്ദ്രഭാഗം:
```bash
# View the project configuration
cat azure.yaml
```

**infra/main.bicep** - ഇൻഫ്രാസ്ട്രക്ചർ നിർവചനം:
```bash
# View the infrastructure code
head -30 infra/main.bicep
```

## ഘട്ടം 3: നിങ്ങളുടെ പ്രോജക്റ്റ് ഇഷ്ടാനുസൃതമാക്കുക (ഐച്ഛികം)

വിന്യസിക്കുന്നതിന് മുമ്പ്, ആപ്പ് ഇഷ്ടാനുസൃതമാക്കാം:

### ഫ്രണ്ട്‌എൻഡ് മാറ്റുക
```bash
# Open the React app component
code src/web/src/layout/header.tsx
```

ഒരു ലളിതമായ മാറ്റം വരുത്തുക:
```tsx
// Replace the existing <Text variant="xLarge">ToDo</Text> element
<Text variant="xLarge">My Awesome Todo App</Text>
```

### പരിസ്ഥിതി വേരിയബിളുകൾ കോൺഫിഗർ ചെയ്യുക
```bash
# Set custom environment variables
azd env set WEBSITE_TITLE "My First AZD App"
azd env set API_VERSION "v1.18"
# View all environment variables
azd env get-values
```

ഈ രണ്ട് ഇഷ്ടാനുസൃത മൂല്യങ്ങളും പ്രാദേശിക സംഭരണം മാത്രമാണ് കാണിക്കുന്നത്. സ്റ്റാൻഡേർഡ് ടെംപ്ലേറ്റ് ഇവ ഉപയോഗിക്കുന്നില്ല `WEBSITE_TITLE` അല്ലെങ്കിൽ `API_VERSION`, അതിനാൽ അവ ആപ്പിൽ മാറ്റമുണ്ടാക്കില്ല. മുകളിൽ വ്യക്തമായി പറഞ്ഞ സോഴ്‌സ് എഡിറ്റ് പ്രദർശിപ്പിക്കുന്ന തലക്കെട്ട് മാറ്റുന്നു.

## ഘട്ടം 4: Azure-ലേക്ക് വിന്യസിക്കുക

ഇനി ആവേശകരമായ ഭാഗം - എല്ലാം Azure-ലേക്ക് വിന്യസിക്കാം!

```bash
# Deploy infrastructure and application
azd up

# This command will:
# 1. Provision Azure resources (App Service, Cosmos DB, etc.)
# 2. Build your application
# 3. Deploy to the provisioned resources
# 4. Display the application URL
```

### വിന്യാസത്തിനിടെ എന്താണ് സംഭവിക്കുന്നത്?

പ്രവാഹം ഇൻഫ്രാസ്ട്രക്ചർ ഒരുക്കുകയും കോഡ് പാക്കേജ് ചെയ്യുകയും/വിന്യസിക്കുകയും ചെയ്യുന്നു. കൃത്യമായ ക്രമം ഇതിലൂടെ ഇഷ്ടാനുസൃതമാക്കാം: `workflows.up` ൽ `azure.yaml`; ഈ ടെംപ്ലേറ്റിൽ ആദ്യം provision-ഉം തുടർന്ന് deploy-ഉം നടത്തുന്നു. എല്ലാ ടെംപ്ലേറ്റുകളിലും ഒരേ ഘട്ടക്രമമാണെന്ന് കരുതരുത്.

### പ്രതീക്ഷിക്കുന്ന ഔട്ട്പുട്ട്
```
Packaging services (azd package)

SUCCESS: Your up workflow to provision and deploy to Azure completed in 4 minutes 32 seconds.

You can view the resources created under the resource group rg-my-first-azd-app-dev in the Azure portal:
https://portal.azure.com/#@/resource/subscriptions/{subscription-id}/resourceGroups/rg-my-first-azd-app-dev

Navigate to the Todo app at:
https://app-web-abc123def.azurewebsites.net
```

## ഘട്ടം 5: നിങ്ങളുടെ ആപ്പ് പരീക്ഷിക്കുക

### നിങ്ങളുടെ ആപ്പ് തുറക്കുക
വിന്യാസ ഔട്ട്പുട്ടിൽ നൽകിയ URL ക്ലിക്ക് ചെയ്യുക, അല്ലെങ്കിൽ എപ്പോൾ വേണമെങ്കിലും ഇത് നേടുക:
```bash
# Get application endpoints
azd show

# Open the application in your browser
azd show --output json | jq -er '.services.web.ingressUrl'
```

### ചെയ്യേണ്ട കാര്യങ്ങളുടെ ആപ്പ് പരീക്ഷിക്കുക
1. **ഒരു ചെയ്യേണ്ട കാര്യം ചേർക്കുക** - "Add Todo" ക്ലിക്ക് ചെയ്ത് ഒരു ജോലി നൽകുക
2. **പൂർത്തിയായതായി അടയാളപ്പെടുത്തുക** - പൂർത്തിയായവ ചെക്ക് ചെയ്യുക
3. **ഇനങ്ങൾ ഇല്ലാതാക്കുക** - ഇനി ആവശ്യമില്ലാത്ത കാര്യങ്ങൾ നീക്കം ചെയ്യുക

### നിങ്ങളുടെ ആപ്പ് നിരീക്ഷിക്കുക
```bash
# Open Azure portal for your resources
azd monitor

# View application logs
azd monitor --logs

# View live metrics
azd monitor --live
```

### ✅ നിങ്ങളുടെ വിന്യാസം പരിശോധിക്കുക

തുടരുന്നതിന് മുമ്പ്, എല്ലാം ശരിക്കും പ്രവർത്തിക്കുന്നുണ്ടെന്ന് ഉറപ്പാക്കാൻ ഈ ദ്രുത ചെക്ക്‌ലിസ്റ്റ് പരിശോധിക്കുക—"വിന്യാസം വിജയിച്ചു" എന്നത് "ആപ്പ് പ്രവർത്തിക്കുന്നു" എന്ന് അർത്ഥമാക്കുമെന്ന് കരുതരുത്:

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

**വിന്യാസം സ്ഥിരീകരിച്ചതായി കണക്കാക്കുന്നത്:**
- ✅ `azd show` എത്തിച്ചേരാനാകുന്ന എൻഡ്‌പോയിന്റ് URL പട്ടികപ്പെടുത്തുമ്പോഴാണ്
- ✅ URL ബ്രൗസറിൽ പിശകുകളില്ലാതെ തുറക്കുന്നു
- ✅ പ്രധാന സവിശേഷതകൾ പ്രവർത്തിക്കുന്നു (ചേർക്കൽ/പൂർത്തിയാക്കൽ/ചെയ്യേണ്ട കാര്യം ഇല്ലാതാക്കൽ)
- ✅ `azd monitor --logs` അപ്രതീക്ഷിത പിശകുകളില്ലാതെ അഭ്യർത്ഥനകൾ എത്തുന്നതായി കാണിക്കുന്നു

ഏതെങ്കിലും പരിശോധന പരാജയപ്പെട്ടാൽ, ഇതിലേക്ക് പോകുക [അധ്യായം 7: പ്രശ്നപരിഹാരം](../chapter-07-troubleshooting/README.md).

## ഘട്ടം 6: മാറ്റങ്ങൾ വരുത്തി വീണ്ടും വിന്യസിക്കുക

ഒരു മാറ്റം വരുത്തി അപ്‌ഡേറ്റ് ചെയ്യുന്നത് എത്ര എളുപ്പമാണെന്ന് നോക്കാം:

### API മാറ്റുക
```bash
# Edit the API code
code src/api/src/routes/lists.ts
```

ഒരു ഇഷ്ടാനുസൃത പ്രതികരണ ഹെഡർ ചേർക്കുക:
```javascript
// Find a route handler and add:
res.header('X-Powered-By', 'Azure Developer CLI');
```

### കോഡ് മാറ്റങ്ങൾ മാത്രം വിന്യസിക്കുക
```bash
# Deploy only the application code (skip infrastructure)
azd deploy

# This is much faster than 'azd up' since infrastructure already exists
```

## ഘട്ടം 7: ഒന്നിലധികം പരിതസ്ഥിതികൾ കൈകാര്യം ചെയ്യുക

പ്രൊഡക്ഷനുമുമ്പ് മാറ്റങ്ങൾ പരീക്ഷിക്കാൻ ഒരു സ്റ്റേജിങ് പരിതസ്ഥിതി സൃഷ്ടിക്കുക:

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

### പരിതസ്ഥിതികളുടെ താരതമ്യം
```bash
# View dev environment
azd env select dev
azd show

# View staging environment  
azd env select staging
azd show
```

## ഘട്ടം 8: റിസോഴ്‌സുകൾ വൃത്തിയാക്കുക

പരീക്ഷണം കഴിഞ്ഞാൽ, തുടർച്ചയായ ചെലവുകൾ ഒഴിവാക്കാൻ വൃത്തിയാക്കുക:

```bash
# Review and delete BOTH environments created in this tutorial
azd down --environment dev
azd down --environment staging

# Automation alternative for a selected disposable environment:
# azd down --environment dev --force --purge
# --purge affects supported soft-deleted Azure resources, not local .azure files.
```

## പരമ്പരാഗത ആപ്പും AI-അധിഷ്ഠിത ആപ്പും: ഒരേ പ്രവാഹം

നിങ്ങൾ ഇപ്പോൾ ഒരു പരമ്പരാഗത വെബ് ആപ്പ് വിന്യസിച്ചു. എന്നാൽ Microsoft Foundry Models പിന്തുണയുള്ള ചാറ്റ് ആപ്പ് പോലൊരു AI-അധിഷ്ഠിത ആപ്പ് വിന്യസിക്കണമെങ്കിൽ എന്തുചെയ്യും?

നല്ല വാർത്ത: **പ്രവാഹം ഒന്നുതന്നെയാണ്.**

| ഘട്ടം | പരമ്പരാഗത ചെയ്യേണ്ട കാര്യങ്ങളുടെ ആപ്പ് | AI ചാറ്റ് ആപ്പ് |
|------|-----------------|-------------|
| ആരംഭിക്കുക (ശൂന്യ ഡയറക്ടറി) | `azd init --template todo-nodejs-mongo .` | `azd init --template azure-search-openai-demo .` |
| പ്രാമാണീകരിക്കുക | `azd auth login` | `azd auth login` |
| വിന്യസിക്കുക | `azd up` | `azd up` |
| നിരീക്ഷിക്കുക | `azd monitor` | `azd monitor` |
| വൃത്തിയാക്കുക | `azd down --force --purge` | `azd down --force --purge` |

ജീവചക്ര കമാൻഡുകൾ ഒന്നുതന്നെയാണ്, എന്നാൽ മുൻവ്യവസ്ഥകൾ വ്യത്യസ്തമാണ്. AI ടെംപ്ലേറ്റിന് മോഡൽ ആക്‌സസ്, പ്രദേശിക ക്വോട്ട, ഡാറ്റ ഉൾപ്പെടുത്തൽ, അധിക കോൺഫിഗറേഷൻ എന്നിവ ആവശ്യമായേക്കാം. വിന്യസിക്കുന്നതിന് മുമ്പ് അതിന്റെ README വായിക്കുക; `azd up` കാണാതായ അനുമതികളോ ക്വോട്ടയോ നൽകാൻ കഴിയില്ല.

ഇതാണ് azd-യുടെ അടിസ്ഥാന തത്വം: **ഒരേ പ്രവാഹം, ഏത് വർക്ക്‌ലോഡിനും.** ഈ ട്യൂട്ടോറിയലിൽ നിങ്ങൾ അഭ്യസിച്ച കഴിവുകൾ—ആരംഭിക്കൽ, വിന്യസിക്കൽ, നിരീക്ഷിക്കൽ, വീണ്ടും വിന്യസിക്കൽ, വൃത്തിയാക്കൽ—AI ആപ്പുകൾക്കും ഏജന്റുകൾക്കും ഒരുപോലെ ബാധകമാണ്.

---

## നിങ്ങൾ പഠിച്ചത്

അഭിനന്ദനങ്ങൾ! നിങ്ങൾ വിജയകരമായി:
- ✅ ഒരു ടെംപ്ലേറ്റിൽ നിന്ന് azd പ്രോജക്റ്റ് ആരംഭിച്ചു
- ✅ പ്രോജക്റ്റ് ഘടനയും പ്രധാന ഫയലുകളും പരിശോധിച്ചു
- ✅ Azure-ലേക്ക് ഒരു പൂർണ-സ്റ്റാക്ക് ആപ്പ് വിന്യസിച്ചു
- ✅ കോഡിൽ മാറ്റങ്ങൾ വരുത്തി വീണ്ടും വിന്യസിച്ചു
- ✅ ഒന്നിലധികം പരിതസ്ഥിതികൾ കൈകാര്യം ചെയ്തു
- ✅ റിസോഴ്‌സുകൾ വൃത്തിയാക്കി

## 🎯 കഴിവ് മൂല്യനിർണയ അഭ്യാസങ്ങൾ

### അഭ്യാസം 1: മറ്റൊരു ടെംപ്ലേറ്റ് വിന്യസിക്കുക (15 മിനിറ്റ്)
**ലക്ഷ്യം**: azd init-ഉം വിന്യാസ പ്രവാഹവും കൈകാര്യം ചെയ്യാനുള്ള കഴിവ് പ്രകടിപ്പിക്കുക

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

**വിജയ മാനദണ്ഡങ്ങൾ:**
- [ ] ആപ്പ് പിശകുകളില്ലാതെ വിന്യസിക്കുന്നു
- [ ] ബ്രൗസറിൽ ആപ്പിന്റെ URL തുറക്കാനാകുന്നു
- [ ] ആപ്പ് ശരിയായി പ്രവർത്തിക്കുന്നു (ചേർക്കൽ/ചെയ്യേണ്ട കാര്യങ്ങൾ നീക്കംചെയ്യൽ)
- [ ] എല്ലാ റിസോഴ്‌സുകളും വിജയകരമായി വൃത്തിയാക്കി

### അഭ്യാസം 2: കോൺഫിഗറേഷൻ ഇഷ്ടാനുസൃതമാക്കുക (20 മിനിറ്റ്)
**ലക്ഷ്യം**: റൺടൈം കോൺഫിഗറേഷനാണെന്ന് തെറ്റിദ്ധരിക്കാതെ പ്രാദേശിക പരിസ്ഥിതി മൂല്യങ്ങൾ സംഭരിക്കാൻ പരിശീലിക്കുക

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

**വിജയ മാനദണ്ഡങ്ങൾ:**
- [ ] ഇഷ്ടാനുസൃത പരിസ്ഥിതി വിജയകരമായി സൃഷ്ടിച്ചു
- [ ] പരിസ്ഥിതി വേരിയബിളുകൾ സജ്ജീകരിക്കാനും വീണ്ടെടുക്കാനും കഴിഞ്ഞു
- [ ] `azd env get-value APP_TITLE` പ്രദർശിപ്പിക്കുന്നു `My Custom Todo App`
- [ ] കോഡോ/ഇൻഫ്രാസ്ട്രക്ചറോ അവ ഉപയോഗിക്കുന്നില്ലെങ്കിൽ ഈ മൂല്യങ്ങൾ സ്റ്റാൻഡേർഡ് ആപ്പിനെ മാറ്റാത്തതിന്റെ കാരണം വിശദീകരിക്കാനാകും

### അഭ്യാസം 3: ഒന്നിലധികം പരിതസ്ഥിതികളിലെ പ്രവാഹം (25 മിനിറ്റ്)
**ലക്ഷ്യം**: പരിസ്ഥിതി മാനേജ്മെന്റും വിന്യാസ തന്ത്രങ്ങളും കൈകാര്യം ചെയ്യുക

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

**വിജയ മാനദണ്ഡങ്ങൾ:**
- [ ] വ്യത്യസ്ത കോൺഫിഗറേഷനുകളോടെ രണ്ട് പരിതസ്ഥിതികൾ സൃഷ്ടിച്ചു
- [ ] രണ്ട് പരിതസ്ഥിതികളും വിജയകരമായി വിന്യസിച്ചു
- [ ] ഇവ ഉപയോഗിച്ച് പരിതസ്ഥിതികൾക്കിടയിൽ മാറാനാകും `azd env select`
- [ ] പരിതസ്ഥിതികൾക്കിടയിൽ പരിസ്ഥിതി വേരിയബിളുകൾ വ്യത്യസ്തമാണ്
- [ ] രണ്ട് പരിതസ്ഥിതികളും വിജയകരമായി വൃത്തിയാക്കി

## 📊 നിങ്ങളുടെ പുരോഗതി

**ചെലവഴിച്ച സമയം**: ~60-90 മിനിറ്റ്  
**നേടിയ കഴിവുകൾ**:
- ✅ ടെംപ്ലേറ്റ് അധിഷ്ഠിത പ്രോജക്റ്റ് ആരംഭിക്കൽ
- ✅ Azure റിസോഴ്‌സ് ഒരുക്കൽ
- ✅ ആപ്പ് വിന്യാസ പ്രവാഹങ്ങൾ
- ✅ പരിസ്ഥിതി മാനേജ്മെന്റ്
- ✅ കോൺഫിഗറേഷൻ മാനേജ്മെന്റ്
- ✅ റിസോഴ്‌സ് വൃത്തിയാക്കലും ചെലവ് നിയന്ത്രണവും

**അടുത്ത ഘട്ടം**: നിങ്ങൾ ഇതിന് തയ്യാറാണ്: [കോൺഫിഗറേഷൻ മാർഗ്ഗനിർദ്ദേശം](../chapter-03-configuration/configuration.md) വിപുലമായ കോൺഫിഗറേഷൻ മാതൃകകൾ പഠിക്കാൻ!

## സാധാരണ പ്രശ്നങ്ങൾ പരിഹരിക്കൽ

### പ്രാമാണീകരണ പിശകുകൾ
```bash
# Re-authenticate with azd (az login does not refresh azd's default credentials)
azd auth login

# Verify the selected environment's subscription
azd env get-value AZURE_SUBSCRIPTION_ID
```

### വിന്യാസ പരാജയങ്ങൾ
```bash
# Enable debug logging
azd up --debug

# View application logs in Azure
azd monitor --logs

# For Container Apps, use Azure CLI:
# az containerapp logs show --name <app-name> --resource-group <rg-name> --follow
```

### റിസോഴ്‌സ് പേരിലെ തർക്കങ്ങൾ
```bash
# Use a unique environment name
azd env new dev-$(whoami)-$(date +%s)
```

### പോർട്ട്/നെറ്റ്‌വർക്ക് പ്രശ്നങ്ങൾ
```bash
# Check if ports are available
netstat -an | grep :3000
netstat -an | grep :3100
```

## അടുത്ത ഘട്ടങ്ങൾ

നിങ്ങളുടെ ആദ്യ പ്രോജക്റ്റ് പൂർത്തിയാക്കിയതിനാൽ, ഈ വിപുലമായ വിഷയങ്ങൾ പരിശോധിക്കുക:

### ഇൻഫ്രാസ്ട്രക്ചർ ഇഷ്ടാനുസൃതമാക്കുക
- [കോഡായി ഇൻഫ്രാസ്ട്രക്ചർ](../chapter-04-infrastructure/provisioning.md)
- [ഡാറ്റാബേസ് ഇൻഫ്രാസ്ട്രക്ചർ ചേർക്കുക](../chapter-04-infrastructure/provisioning.md#%EF%B8%8F-database-provisioning)

### CI സജ്ജമാക്കുക/CD
- [വിന്യാസ മാർഗ്ഗനിർദ്ദേശം](../chapter-04-infrastructure/deployment-guide.md) - പൂർണമായ CI/CD പ്രവാഹങ്ങൾ
- [Azure Developer CLI ഡോക്യുമെന്റേഷൻ](https://learn.microsoft.com/azure/developer/azure-developer-cli/configure-devops-pipeline) - പൈപ്പ്‌ലൈൻ കോൺഫിഗറേഷൻ

### 3. പ്രൊഡക്ഷനുള്ള മികച്ച രീതികൾ
- [വിന്യാസ മാർഗ്ഗനിർദ്ദേശം](../chapter-04-infrastructure/deployment-guide.md) - സുരക്ഷ, പ്രകടനം, നിരീക്ഷണം

### 4. കൂടുതൽ ടെംപ്ലേറ്റുകൾ പരിശോധിക്കുക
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

## കൂടുതൽ വിഭവങ്ങൾ

### പഠന സാമഗ്രികൾ
- [Azure Developer CLI ഡോക്യുമെന്റേഷൻ](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure ആർക്കിടെക്ചർ സെന്റർ](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure Well-Architected Framework](https://learn.microsoft.com/en-us/azure/well-architected/)

### കമ്മ്യൂണിറ്റിയും പിന്തുണയും
- [Azure Developer CLI GitHub](https://github.com/Azure/azure-dev)
- [Azure Developer കമ്മ്യൂണിറ്റി](https://techcommunity.microsoft.com/t5/azure-developer-community/ct-p/AzureDevCommunity)
- [Stack Overflow - azure-developer-cli](https://stackoverflow.com/questions/tagged/azure-developer-cli)

### ടെംപ്ലേറ്റുകളും ഉദാഹരണങ്ങളും
- [ഔദ്യോഗിക ടെംപ്ലേറ്റ് ഗാലറി](https://azure.github.io/awesome-azd/)
- [കമ്മ്യൂണിറ്റി ടെംപ്ലേറ്റ് സംഭാവനകൾ](https://github.com/Azure/awesome-azd)
- [Todo ടെംപ്ലേറ്റ് സോഴ്‌സ്](https://github.com/Azure-Samples/todo-nodejs-mongo)

---

**നിങ്ങളുടെ ആദ്യ azd പ്രോജക്റ്റ് പൂർത്തിയാക്കിയതിന് അഭിനന്ദനങ്ങൾ!** ഇപ്പോൾ Azure-ൽ അതിശയകരമായ ആപ്പുകൾ ആത്മവിശ്വാസത്തോടെ നിർമ്മിക്കാനും വിന്യസിക്കാനും നിങ്ങൾ തയ്യാറാണ്.

---

**അധ്യായ നാവിഗേഷൻ:**
- **📚 കോഴ്‌സ് ഹോം**: [തുടക്കക്കാർക്കുള്ള AZD](../../README.md)
- **📖 നിലവിലെ അധ്യായം**: അധ്യായം 1 - അടിസ്ഥാനം & ദ്രുതാരംഭം
- **⬅️ മുമ്പത്തേത്**: [ഇൻസ്റ്റാളേഷനും സജ്ജീകരണവും](installation.md)
- **➡️ അടുത്തത്**: [നിങ്ങളുടെ സ്വന്തം ആപ്പ് കൊണ്ടുവരൂ](bring-your-own-app.md)
- **🚀 അടുത്ത അധ്യായം**: [അധ്യായം 2: AI-ആദ്യ വികസനം](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->