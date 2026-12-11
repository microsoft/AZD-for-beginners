# കോൺഫിഗറേഷൻ ഗൈഡ്

**അധ്യായ നാവിഗേഷൻ:**
- **📚 കോഴ്‌സിന്റെ ഹോം പേജ്**: [തുടക്കക്കാർക്കുള്ള AZD](../../README.md)
- **📖 നിലവിലെ അധ്യായം**: അധ്യായം 3 - കോൺഫിഗറേഷനും പ്രാമാണീകരണവും
- **⬅️ മുമ്പത്തേത്**: [നിങ്ങളുടെ ആദ്യ പ്രോജക്റ്റ്](../chapter-01-foundation/first-project.md)
- **➡️ അടുത്തത്**: [വിന്യാസ ഗൈഡ്](../chapter-04-infrastructure/deployment-guide.md)
- **🚀 അടുത്ത അധ്യായം**: [അധ്യായം 4: കോഡായി ഇൻഫ്രാസ്ട്രക്ചർ](../chapter-04-infrastructure/deployment-guide.md)

## ആമുഖം

> പരിശോധിച്ചത് `azd 1.37.2` (നവംബർ 2026). Bash കമാൻഡുകൾക്ക് പ്രാരംഭീകരിച്ച azd പ്രോജക്റ്റ് ഉണ്ടെന്ന് കരുതുന്നു. പൂർണ്ണ ഫയലായി വ്യക്തമായി വിവരിച്ചിട്ടില്ലെങ്കിൽ, YAML/Bicep സ്നിപ്പെറ്റുകൾ അനുയോജ്യമായ പ്രോജക്റ്റ് ഫയലുകളിൽ ലയിപ്പിക്കാനുള്ള ഭാഗങ്ങളാണ്; സ്വതന്ത്രമായി പ്രവർത്തിപ്പിക്കാവുന്ന പ്രോജക്റ്റുകളല്ല.

മികച്ച വികസന-വിന്യാസ പ്രവർത്തനരീതികൾക്കായി Azure Developer CLI കോൺഫിഗർ ചെയ്യുന്നതിന്റെ എല്ലാ വശങ്ങളും ഈ സമഗ്ര ഗൈഡ് ഉൾക്കൊള്ളുന്നു. കോൺഫിഗറേഷൻ ശ്രേണി, പരിസ്ഥിതി മാനേജ്മെന്റ്, പ്രാമാണീകരണ രീതികൾ, കാര്യക്ഷമവും സുരക്ഷിതവുമായ Azure വിന്യാസങ്ങൾ സാധ്യമാക്കുന്ന വിപുലമായ കോൺഫിഗറേഷൻ മാതൃകകൾ എന്നിവയെക്കുറിച്ച് നിങ്ങൾ പഠിക്കും.

## പഠന ലക്ഷ്യങ്ങൾ

ഈ പാഠത്തിന്റെ അവസാനത്തോടെ, നിങ്ങൾക്ക് ഇവ ചെയ്യാനാകും:
- azd കോൺഫിഗറേഷൻ ശ്രേണി കൈകാര്യം ചെയ്യുകയും ക്രമീകരണങ്ങൾക്ക് മുൻഗണന നൽകുന്ന രീതി മനസ്സിലാക്കുകയും ചെയ്യുക
- ഗ്ലോബൽ, പ്രോജക്റ്റ്-നിർദ്ദിഷ്ട ക്രമീകരണങ്ങൾ ഫലപ്രദമായി കോൺഫിഗർ ചെയ്യുക
- വ്യത്യസ്ത കോൺഫിഗറേഷനുകളുള്ള ഒന്നിലധികം പരിസ്ഥിതികൾ കൈകാര്യം ചെയ്യുക
- സുരക്ഷിതമായ പ്രാമാണീകരണ-അധികാരവൽക്കരണ രീതികൾ നടപ്പിലാക്കുക
- സങ്കീർണ്ണ സാഹചര്യങ്ങൾക്കായുള്ള വിപുലമായ കോൺഫിഗറേഷൻ മാതൃകകൾ മനസ്സിലാക്കുക

## പഠന ഫലങ്ങൾ

ഈ പാഠം പൂർത്തിയാക്കിയ ശേഷം, നിങ്ങൾക്ക് ഇവ ചെയ്യാനാകും:
- മികച്ച വികസന പ്രവർത്തനരീതികൾക്കായി azd കോൺഫിഗർ ചെയ്യുക
- ഒന്നിലധികം വിന്യാസ പരിസ്ഥിതികൾ സജ്ജീകരിക്കുകയും കൈകാര്യം ചെയ്യുകയും ചെയ്യുക
- സുരക്ഷിതമായ കോൺഫിഗറേഷൻ മാനേജ്മെന്റ് രീതികൾ നടപ്പിലാക്കുക
- കോൺഫിഗറേഷനുമായി ബന്ധപ്പെട്ട പ്രശ്നങ്ങൾ പരിഹരിക്കുക
- പ്രത്യേക സംഘടനാ ആവശ്യങ്ങൾക്കായി azd-ന്റെ പ്രവർത്തനം ഇഷ്ടാനുസൃതമാക്കുക

മികച്ച വികസന-വിന്യാസ പ്രവർത്തനരീതികൾക്കായി Azure Developer CLI കോൺഫിഗർ ചെയ്യുന്നതിന്റെ എല്ലാ വശങ്ങളും ഈ സമഗ്ര ഗൈഡ് ഉൾക്കൊള്ളുന്നു.

## ഒരു azd പ്രോജക്റ്റിലെ AI ഏജന്റുകളെ മനസ്സിലാക്കുക

AI ഏജന്റുകൾ പുതിയതാണെങ്കിൽ, azd ലോകത്തിലെ അവയെക്കുറിച്ച് ചിന്തിക്കാനുള്ള ഒരു ലളിതമായ രീതി ഇതാ.

### ഏജന്റ് എന്നാൽ എന്താണ്?

ഒരു അഭ്യർത്ഥന സ്വീകരിക്കാനും അതിനെക്കുറിച്ച് യുക്തിപൂർവം ചിന്തിക്കാനും പ്രവർത്തനങ്ങൾ നടത്താനും കഴിയുന്ന ഒരു സോഫ്റ്റ്‌വെയറാണ് ഏജന്റ്—പലപ്പോഴും AI മോഡലിനെ വിളിച്ചോ, ഡാറ്റ തിരഞ്ഞെടുത്തോ, മറ്റ് സേവനങ്ങൾ പ്രവർത്തിപ്പിച്ചോ. ഒരു azd പ്രോജക്റ്റിൽ, ഏജന്റ് മറ്റൊരു **സേവനം** മാത്രമാണ്; നിങ്ങളുടെ വെബ് ഫ്രണ്ട്‌എൻഡിനോ API ബാക്ക്‌എൻഡിനോ ഒപ്പമുള്ളത്.

### azd പ്രോജക്റ്റ് ഘടനയിൽ ഏജന്റുകൾ എങ്ങനെ ഉൾപ്പെടുന്നു

ഒരു azd പ്രോജക്റ്റ് മൂന്ന് പാളികളാൽ നിർമ്മിതമാണ്: **ഇൻഫ്രാസ്ട്രക്ചർ**, **കോഡ്**, കൂടാതെ **കോൺഫിഗറേഷൻ**. മറ്റേതൊരു സേവനവും ചെയ്യുന്നതുപോലെ ഏജന്റുകളും ഈ പാളികളിൽ ഉൾപ്പെടുന്നു:

| പാളി | ഒരു പരമ്പരാഗത ആപ്പിനുള്ള പങ്ക് | ഒരു ഏജന്റിനുള്ള പങ്ക് |
|-------|-------------------------------------|---------------------------|
| **ഇൻഫ്രാസ്ട്രക്ചർ** (`infra/`) | ഒരു വെബ് ആപ്പും ഡാറ്റാബേസും ഒരുക്കുന്നു | ഒരു AI മോഡൽ എൻഡ്‌പോയിന്റ്, തിരയൽ ഇൻഡക്സ്, അല്ലെങ്കിൽ ഏജന്റ് ഹോസ്റ്റ് ഒരുക്കുന്നു |
| **കോഡ്** (`src/`) | നിങ്ങളുടെ ഫ്രണ്ട്‌എൻഡിന്റെയും API-യുടെയും സോഴ്‌സ് കോഡ് ഉൾക്കൊള്ളുന്നു | നിങ്ങളുടെ ഏജന്റ് ലോജിക്കും പ്രോംപ്റ്റ് നിർവചനങ്ങളും ഉൾക്കൊള്ളുന്നു |
| **കോൺഫിഗറേഷൻ** (`azure.yaml`) | നിങ്ങളുടെ സേവനങ്ങളും അവ ഹോസ്റ്റ് ചെയ്യുന്ന ലക്ഷ്യസ്ഥാനങ്ങളും പട്ടികപ്പെടുത്തുന്നു | നിങ്ങളുടെ ഏജന്റിനെ ഒരു സേവനമായി പട്ടികപ്പെടുത്തി, അതിന്റെ കോഡിലേക്കും ഹോസ്റ്റിലേക്കും ചൂണ്ടിക്കാണിക്കുന്നു |

### ഇതിന്റെ പങ്ക് `azure.yaml`

ഇപ്പോൾ സിന്റാക്സ് മനഃപാഠമാക്കേണ്ടതില്ല. ആശയപരമായി, `azure.yaml` azd-നോട് ഇങ്ങനെ പറയുന്ന ഫയലാണ്: *"എന്റെ ആപ്ലിക്കേഷൻ നിർമ്മിക്കുന്ന സേവനങ്ങൾ ഇവയാണ്; അവയുടെ കോഡ് എവിടെ കണ്ടെത്താമെന്നും ഇതാ."*

നിങ്ങളുടെ പ്രോജക്റ്റിൽ ഒരു AI ഏജന്റ് ഉൾപ്പെടുമ്പോൾ, `azure.yaml` ആ ഏജന്റിനെ സേവനങ്ങളിൽ ഒന്നായി പട്ടികപ്പെടുത്തുക മാത്രമാണ് ചെയ്യുന്നത്. തുടർന്ന്, ഏജന്റിനെ ഹോസ്റ്റ് ചെയ്യാൻ (ഒരു Microsoft Foundry Models എൻഡ്‌പോയിന്റ് അല്ലെങ്കിൽ Container App പോലുള്ള അനുയോജ്യമായ ഇൻഫ്രാസ്ട്രക്ചർ ഒരുക്കണമെന്ന് azd-ന് മനസ്സിലാകും) കൂടാതെ, ഒരു വെബ് ആപ്പിനോ API-ക്കോ ചെയ്യുന്നതുപോലെ നിങ്ങളുടെ ഏജന്റ് കോഡ് വിന്യസിക്കുകയും ചെയ്യും.

അതായത്, അടിസ്ഥാനപരമായി പുതുതായി ഒന്നും പഠിക്കേണ്ടതില്ല. ഒരു വെബ് സേവനം azd എങ്ങനെ കൈകാര്യം ചെയ്യുന്നു എന്ന് നിങ്ങൾക്കറിയാമെങ്കിൽ, ഏജന്റിനെ അത് എങ്ങനെ കൈകാര്യം ചെയ്യുന്നു എന്നും നിങ്ങൾക്കറിയാം.

## കോൺഫിഗറേഷൻ ശ്രേണി

azd-ന് വ്യത്യസ്ത കോൺഫിഗറേഷൻ ഇടങ്ങളുണ്ട്; എല്ലാത്തിനുമുള്ള ഒരൊറ്റ ഓവർലേ ഇല്ല:
- **ഗ്ലോബൽ ഉപയോക്തൃ മുൻഗണനകൾ**: `~/.azd/config.json`, കൈകാര്യം ചെയ്യുന്നത് `azd config`.
- **പ്രോജക്റ്റ് നിർവചനം**: `azure.yaml` സേവനങ്ങൾ, ഇൻഫ്രാസ്ട്രക്ചർ, ഹുക്കുകൾ എന്നിവ നിർവചിക്കുന്നു.
- **പ്രാദേശിക പരിസ്ഥിതി തിരഞ്ഞെടുപ്പ്**: `.azure/config.json`.
- **ഓരോ പരിസ്ഥിതിയിലെയും മൂല്യങ്ങൾ**: `.azure/<name>/.env`, കൈകാര്യം ചെയ്യുന്നത് `azd env`; അധിക ക്രമീകരണങ്ങൾ ആ പരിസ്ഥിതിയുടെ `config.json`.
- **ഫ്ലാഗുകളും പ്രോസസ് വേരിയബിളുകളും**: ഒരു നിർദ്ദിഷ്ട കമാൻഡ് പിന്തുണയ്ക്കുന്ന ക്രമീകരണങ്ങളെ മാത്രം മറികടക്കുന്നു/പ്രൊവൈഡർ.

ഒരു സാധാരണ `azd env set` മൂല്യം സ്വയം ഇൻഫ്രാസ്ട്രക്ചർ പാരാമീറ്ററോ വിന്യസിച്ച ആപ്ലിക്കേഷൻ ക്രമീകരണമോ ആകില്ല. പാരാമീറ്റർ ഫയലിലോ പിന്തുണയ്ക്കുന്ന സേവന കോൺഫിഗറേഷനിലോ ഹുക്കിലോ അത് വ്യക്തമായി പരാമർശിക്കുക.

## ഗ്ലോബൽ കോൺഫിഗറേഷൻ

### ഗ്ലോബൽ ഡിഫോൾട്ടുകൾ സജ്ജീകരിക്കൽ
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

### പൊതുവായ ഗ്ലോബൽ ക്രമീകരണങ്ങൾ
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

## 🏗️ പ്രോജക്റ്റ് കോൺഫിഗറേഷൻ

### azure.yaml ഘടന
നിങ്ങളുടെ azd പ്രോജക്റ്റിന്റെ കേന്ദ്രമാണ് `azure.yaml` ഫയൽ:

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

ഇത് ഒരു **പ്രോജക്റ്റ് നിർവചനത്തിന്റെ ഉദാഹരണമാണ്**, നൽകിയിരിക്കുന്ന സ്റ്റാർട്ടർ അല്ല. ഇത് പ്രവർത്തിപ്പിക്കുന്നതിന് മുമ്പ് പരാമർശിച്ച സോഴ്‌സ് ഡയറക്ടറികളും ഹുക്ക് സ്ക്രിപ്റ്റുകളും പാക്കേജ് സ്ക്രിപ്റ്റുകളും അനുയോജ്യമായ `infra/main.bicep`/`main.parameters.json` ഫയലുകളും സൃഷ്ടിക്കുക. ഡാറ്റാബേസുകൾ ഇൻഫ്രാസ്ട്രക്ചറിലാണ് ഉൾപ്പെടേണ്ടത്; `postgres` ഒരു അന്തർനിർമ്മിത സേവന ഹോസ്റ്റ് അല്ല. ഇൻഫ്രാസ്ട്രക്ചർ പാരാമീറ്ററുകൾ പ്രൊവൈഡറിന്റെ പാരാമീറ്റർ ഫയലിലാണ് നൽകേണ്ടത്, `infra.parameters`.

### അല്ല.

#### ഹോസ്റ്റ് തരങ്ങൾ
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

#### ഭാഷാ-നിർദ്ദിഷ്ട ബിൽഡ് ഹുക്കുകൾ

താഴെക്കൊടുത്തിരിക്കുന്ന സേവന ഭാഗങ്ങൾ ഹുക്കുകൾ ഉദാഹരിക്കുന്നു; ഓരോ സേവനത്തിന്റെയും യഥാർത്ഥ `project` യും `host`. `buildCommand` യും ചേർത്ത് അവ ലയിപ്പിക്കുക; `startCommand` പൊതുവായ azd സേവന പ്രോപ്പർട്ടികളല്ല. ആപ്ലിക്കേഷനിലോ Dockerfile-ലോ ഹോസ്റ്റ് ഇൻഫ്രാസ്ട്രക്ചറിലോ സ്റ്റാർട്ടപ്പ് കോൺഫിഗർ ചെയ്യുക.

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

## 🌟 പരിസ്ഥിതി മാനേജ്മെന്റ്

### പരിസ്ഥിതികൾ സൃഷ്ടിക്കൽ
```bash
# Create a new environment
azd env new development

# Create with specific location
azd env new staging --location "westus2"

# Create from template
azd env new production --subscription "prod-sub-id" --location "eastus"
```

### പരിസ്ഥിതി കോൺഫിഗറേഷൻ
പ്രധാന പരിസ്ഥിതി മൂല്യങ്ങൾ ഇവിടെ സൂക്ഷിക്കുന്നു `.azure/<env-name>/.env`, ഇതിൽ ഉൾപ്പെടുന്നവ `AZURE_ENV_NAME`, `AZURE_SUBSCRIPTION_ID`, കൂടാതെ `AZURE_LOCATION`. അധിക പരിസ്ഥിതി JSON ക്രമീകരണങ്ങൾക്ക് `azd env config get/set` ഉപയോഗിക്കുക. താഴെക്കൊടുത്തിരിക്കുന്ന JSON ഒരു **ആപ്ലിക്കേഷന്റെ ആശയപരമായ അവസ്ഥയാണ്**, azd കോൺഫിഗറേഷൻ സ്കീമയല്ല; ഇത് azd-യുടെ ഫയലുകളിലേക്ക് പകർത്തരുത്:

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

### പരിസ്ഥിതി വേരിയബിളുകൾ

**പ്ലെയിൻടെക്സ്റ്റ് പ്രദർശനത്തിനായി മാത്രം.** സാധാരണ `azd env set` മൂല്യങ്ങൾ `.azure/<name>/.env` ലേക്ക് എഴുതപ്പെടുകയും റീഡ് കമാൻഡുകൾ വഴി പ്രിന്റ് ചെയ്യപ്പെടുകയും ചെയ്യാം. ഉദാഹരണത്തിലെ API കീ യഥാർത്ഥ ക്രെഡൻഷ്യലായി ഉപയോഗിക്കരുത്. രഹസ്യങ്ങൾക്കായി `azd env set-secret` ഉം വ്യക്തമായ റൺടൈം വയറിംഗും ഉപയോഗിക്കുക.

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

### പരിസ്ഥിതി ടെംപ്ലേറ്റുകൾ
സ്ഥിരമായ സജ്ജീകരണത്തിനായി പ്രോജക്റ്റ് റൂട്ടിൽ **രഹസ്യമല്ലാത്തതും കൈകൊണ്ട് പരിപാലിക്കുന്നതുമായ** `.env.example` ഫയൽ സൃഷ്ടിക്കുക. azd സ്വയമേവ `env.template`:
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

### എന്ന പേരിലുള്ള ഫയൽ ലോഡ് ചെയ്യില്ല.

ഒരു ടീമിലുടനീളം പരിസ്ഥിതികൾ പങ്കിടൽ **ഒന്നിലധികം പേർ ഒരു പ്രോജക്റ്റിൽ പ്രവർത്തിക്കുമ്പോൾ,**. റെപ്പോയിൽ പങ്കിടേണ്ടതും പ്രാദേശികമായി സൂക്ഷിക്കേണ്ടതും സംബന്ധിച്ച് നിങ്ങൾ ധാരണയിലെത്തണം. ഓരോ പരിസ്ഥിതിയും azd ഒരു `.azure/` ഫോൾഡറിലാണ് സൂക്ഷിക്കുന്നത്; അതിലെ എല്ലാം കമ്മിറ്റ് ചെയ്യാൻ പാടില്ല.

**ഇതിലുള്ളത് `.azure/`:**

```
.azure/
├── config.json              # which env is currently selected (local)
└── <env-name>/
    ├── config.json          # additional environment settings
    └── .env                 # subscription, location, outputs; may contain secrets!
```

**Git-ൽ നിന്ന് ഒഴിവാക്കേണ്ടത്.** azd-യുടെ ഡിഫോൾട്ട് `.gitignore` ഇതിനകം ഒഴിവാക്കുന്നു `.azure/`. അതേപടി നിലനിർത്തുക— `.env` ഫയലുകളിൽ രഹസ്യങ്ങൾ ഉണ്ടാകാം; റിസോഴ്‌സ് ID-കൾ അവ ഒരുക്കിയ വ്യക്തിക്കു മാത്രമുള്ളവയാണ്. ഓരോ ടീം അംഗവും സ്വന്തം **തനത്** പരിസ്ഥിതി പ്രാദേശികമായി സൃഷ്ടിക്കുന്നു:

```bash
# Every developer runs this once to get their own isolated environment
azd env new dev-alice
azd up
```

**പരിസ്ഥിതികൾക്കിടയിൽ മാറൽ.** ഒന്നിലധികം പരിസ്ഥിതികൾ കൈകാര്യം ചെയ്യുന്ന ഡെവലപ്പർ കമാൻഡുകൾ പ്രവർത്തിപ്പിക്കുന്നതിന് മുമ്പ് സജീവമായത് തിരഞ്ഞെടുക്കുന്നു:

```bash
azd env list                 # see all local environments and which is default
azd env select staging       # make 'staging' the active environment
azd env get-values           # confirm you're pointed at the right one
```

**ടീമിന് രഹസ്യമല്ലാത്ത ഡിഫോൾട്ടുകൾ നൽകൽ.** കമ്മിറ്റ് ചെയ്യുക `.env.example` ഒഴിവാക്കിയ `.azure/` ഡയറക്ടറിക്ക് പുറത്തുള്ളത്. പുതിയ ടീം അംഗങ്ങൾ അത് അവഗണിക്കപ്പെടുന്ന പ്രാദേശിക ഫയലിലേക്ക് പകർത്തി, മൂല്യങ്ങൾ പൂരിപ്പിച്ച്, `azd env set --file <local-file>`ഉപയോഗിച്ച് വ്യക്തമായി ഇംപോർട്ട് ചെയ്യുക. പ്രവർത്തിക്കുന്ന പരിസ്ഥിതിക്കു മുകളിൽ ശൂന്യ പ്ലേസ്‌ഹോൾഡറുകൾ ഒരിക്കലും ഇംപോർട്ട് ചെയ്യരുത്.

**CI-യിലെ പരിസ്ഥിതികൾ/CD.** പൈപ്പ്‌ലൈനുകൾ നിങ്ങളുടെ പ്രാദേശിക `.azure/` ഫോൾഡർ വായിക്കില്ല. പകരം, പരിസ്ഥിതി മൂല്യങ്ങൾ പൈപ്പ്‌ലൈൻ വേരിയബിളുകളായും/രഹസ്യങ്ങളായും നൽകുക; തുടർന്ന് azd അവ പ്രോസസ് പരിസ്ഥിതിയിൽ നിന്ന് വായിക്കും:

```bash
# In CI, azd reads these from the environment, not from .azure/
export AZURE_ENV_NAME=production
export AZURE_LOCATION=eastus2
export AZURE_SUBSCRIPTION_ID="<sub-id>"
azd provision --no-prompt
azd deploy --no-prompt
```

> **പൊതുവായ മാർഗ്ഗനിർദ്ദേശം:** ഇൻഫ്രാസ്ട്രക്ചർ കോഡ് (`infra/`, `azure.yaml`) Git-ൽ പങ്കിടുന്നു; പരിസ്ഥിതി *അവസ്ഥയും രഹസ്യങ്ങളും* (`.azure/`) ഓരോ ഡെവലപ്പർക്കും പൈപ്പ്‌ലൈനിനും പ്രത്യേകം ആയിരിക്കും. `azd pipeline config` നിങ്ങൾക്കായി പൈപ്പ്‌ലൈൻ വേരിയബിളുകൾ സ്വയമേവ സജ്ജീകരിക്കുന്നു.

## 🔐 പ്രാമാണീകരണ കോൺഫിഗറേഷൻ

### Azure CLI സംയോജനം
```bash
# Explicit opt-in; NOT the default
azd config set auth.useAzCliAuth true

# Login with specific tenant
az login --tenant "<tenant-id>"

# Set default subscription
az account set --subscription "<subscription-id>"
```

### സർവീസ് പ്രിൻസിപ്പൽ പ്രാമാണീകരണം
CI/CD പൈപ്പ്‌ലൈനുകൾക്കായി:
```bash
# Set environment variables
export AZURE_CLIENT_ID="your-client-id"
export AZURE_CLIENT_SECRET="your-client-secret"
export AZURE_TENANT_ID="your-tenant-id"

# Authenticate azd explicitly (prefer pipeline federation over a long-lived secret)
azd auth login --client-id "$AZURE_CLIENT_ID" \
  --client-secret "$AZURE_CLIENT_SECRET" --tenant-id "$AZURE_TENANT_ID"
```

### മാനേജ്ഡ് ഐഡന്റിറ്റി
Azure-ൽ ഹോസ്റ്റ് ചെയ്യുന്ന പരിസ്ഥിതികൾക്കായി:
```bash
# Enable managed identity authentication
azd auth login --managed-identity
# Alternative: choose an identity assigned to the host by client ID
azd auth login --managed-identity --client-id "<managed-identity-client-id>"
```

## 🏗️ ഇൻഫ്രാസ്ട്രക്ചർ കോൺഫിഗറേഷൻ

### Bicep പാരാമീറ്ററുകൾ
ഇൻഫ്രാസ്ട്രക്ചർ പാരാമീറ്ററുകൾ കോൺഫിഗർ ചെയ്യുക `infra/main.parameters.json`:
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

### Terraform കോൺഫിഗറേഷൻ
Terraform പ്രോജക്റ്റുകൾക്കായി, azd പ്ലേസ്‌ഹോൾഡറുകൾ പകരം ചേർക്കുന്നത് `infra/main.tfvars.json`ലാണ്. ഈ പേരുകൾ പ്രഖ്യാപിച്ച Terraform ഇൻപുട്ട് വേരിയബിളുകളുമായി പൊരുത്തപ്പെടണം:
```json
{
  "environment_name": "${AZURE_ENV_NAME}",
  "location": "${AZURE_LOCATION}",
  "app_service_sku": "B1"
}
```

## 🚀 വിന്യാസ കോൺഫിഗറേഷൻ

### ബിൽഡ് കോൺഫിഗറേഷൻ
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

### Docker കോൺഫിഗറേഷൻ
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
പാതകൾ സേവന പ്രോജക്റ്റിനെ അടിസ്ഥാനമാക്കിയുള്ളതാണ്. Dockerfile അത് ഉപയോഗിക്കുന്ന ഏതെങ്കിലും `ARG` മൂല്യങ്ങൾ നിർവചിച്ചിരിക്കണം. ഒന്നിലധികം ഘട്ടങ്ങളുള്ള ബിൽഡിന്, വിന്യസിക്കാവുന്ന ഘട്ടം അവസാനം നൽകുക അല്ലെങ്കിൽ ഇഷ്ടാനുസൃത പാക്കേജിംഗ് പ്രവർത്തനക്രമം ഉപയോഗിക്കുക; `docker.target` പരിശോധിച്ച സ്കീമയിൽ പിന്തുണയ്ക്കുന്ന പ്രോപ്പർട്ടിയല്ല.

## 🔧 വിപുലമായ കോൺഫിഗറേഷൻ

### ഇഷ്ടാനുസൃത റിസോഴ്‌സ് നാമകരണം
```yaml
# azure.yaml fragment: override resource-group discovery where appropriate
resourceGroup: rg-${AZURE_ENV_NAME}
```

യഥാർത്ഥ റിസോഴ്‌സ് പേരുകൾ Bicep-ൽ നിർവചിക്കുക/Terraform-ലും റിസോഴ്‌സ് ഗ്രൂപ്പ് സൃഷ്ടിക്കൽ ഈ ക്രമീകരണവുമായി പൊരുത്തപ്പെടുന്നുവെന്ന് ഉറപ്പാക്കുക. പൊതുവായ `naming.storageAccount` അല്ലെങ്കിൽ `naming.keyVault` കോൺഫിഗറേഷൻ കീകളില്ല.

### നെറ്റ്‌വർക്ക് കോൺഫിഗറേഷൻ
```json
{
  "vnetAddressPrefix": { "value": "10.0.0.0/16" },
  "subnetAddressPrefix": { "value": "10.0.1.0/24" },
  "enablePrivateEndpoints": { "value": true }
}
```

ഈ **ഉദാഹരണ പാരാമീറ്റർ എൻട്രികൾ** ലേക്ക് ലയിപ്പിക്കുക `infra/main.parameters.json` എന്നതിന് കീഴിൽ `parameters`, കൂടാതെ Bicep-ൽ അനുയോജ്യമായ പാരാമീറ്ററുകൾ നിർവചിച്ച് ഉപയോഗിക്കുക. ഇവ സ്വയം ഒന്നും ചെയ്യുന്നില്ല.

### മോണിറ്ററിംഗ് കോൺഫിഗറേഷൻ
Bicep-ൽ Application Insights-ഉം Log Analytics-ഉം ഒരുക്കുക/Terraform-ലും നിങ്ങളുടെ SDK-യിൽ ആപ്ലിക്കേഷൻ ടെലിമെട്രി കോൺഫിഗർ ചെയ്യുക. ഈ റിസോഴ്‌സുകൾ സൃഷ്ടിക്കുന്ന പൊതുവായ ടോപ്പ്-ലെവൽ `monitoring` ബ്ലോക്ക് `azure.yaml` ൽ ഇല്ല. കാണുക [മോണിറ്ററിംഗ് ഇൻഫ്രാസ്ട്രക്ചർ](../chapter-04-infrastructure/provisioning.md#-monitoring-and-observability).

## 🎯 പരിസ്ഥിതി-നിർദ്ദിഷ്ട കോൺഫിഗറേഷനുകൾ

### വികസന പരിസ്ഥിതി
```bash
# .azure/development/.env
DEBUG=true
LOG_LEVEL=debug
ENABLE_HOT_RELOAD=true
MOCK_EXTERNAL_APIS=true
```

### സ്റ്റേജിംഗ് പരിസ്ഥിതി
```bash
# .azure/staging/.env
DEBUG=false
LOG_LEVEL=info
ENABLE_MONITORING=true
USE_PRODUCTION_APIS=true
```

### പ്രൊഡക്ഷൻ പരിസ്ഥിതി
```bash
# .azure/production/.env
DEBUG=false
LOG_LEVEL=error
ENABLE_MONITORING=true
ENABLE_SECURITY_HEADERS=true
```

## 🔍 കോൺഫിഗറേഷൻ സാധൂകരണം

### കോൺഫിഗറേഷൻ സാധൂകരിക്കുക
```bash
# Inspect supported global settings and current project
azd config options
azd show

# Test environment variables
azd env get-values

# Validate infrastructure
azd provision --preview
```

### കോൺഫിഗറേഷൻ സ്ക്രിപ്റ്റുകൾ
ഇതിൽ സാധൂകരണ സ്ക്രിപ്റ്റുകൾ സൃഷ്ടിക്കുക `scripts/`:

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

## 🎓 മികച്ച പ്രവർത്തനരീതികൾ

### 1. പരിസ്ഥിതി വേരിയബിളുകൾ ഉപയോഗിക്കുക
```yaml
# Good: Use environment variables
database:
  connectionString: ${DATABASE_CONNECTION_STRING}

```

സെൻസിറ്റീവ് മൂല്യങ്ങൾ കോഡിൽ നേരിട്ട് എഴുതുന്നത് ഒഴിവാക്കുക (അതേ ഫയലിലെ രണ്ടാമത്തെ `database` കീ അല്ല; വെവ്വേറെയുള്ള ഉദാഹരണ കോൺഫിഗറേഷനാണ്):

```yaml
# Avoid: Hardcode sensitive values
database:
  connectionString: "Server=myserver;Database=mydb;User=myuser;Password=mypassword"
```

### 2. കോൺഫിഗറേഷൻ ഫയലുകൾ ക്രമീകരിക്കുക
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

### 3. പതിപ്പ് നിയന്ത്രണവുമായി ബന്ധപ്പെട്ട പരിഗണനകൾ
```bash
# .gitignore
.azure/*/config.json         # Environment configs (contain resource IDs)
.azure/*/.env               # Environment variables (may contain secrets)
.env                        # Local environment file
```

### 4. കോൺഫിഗറേഷൻ രേഖപ്പെടുത്തുക
നിങ്ങളുടെ കോൺഫിഗറേഷൻ ഇതിൽ രേഖപ്പെടുത്തുക `CONFIG.md`:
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

## 🎯 പ്രായോഗിക പരിശീലന വ്യായാമങ്ങൾ

### വ്യായാമം 1: ഒന്നിലധികം പരിസ്ഥിതികളുള്ള കോൺഫിഗറേഷൻ (15 മിനിറ്റ്)

**ലക്ഷ്യം**: വ്യത്യസ്ത മൂല്യങ്ങളോടെ മൂന്ന് പ്രാദേശിക പരിസ്ഥിതികൾ സൃഷ്ടിക്കുകയും കോൺഫിഗർ ചെയ്യുകയും ചെയ്യുക. പ്രാരംഭീകരിച്ച പ്രോജക്റ്റിൽ തുടങ്ങുക; ഇവ ഇതിനകം നിലവിലുണ്ടെങ്കിൽ ഉപയോഗിക്കാത്ത പേരുകൾ തിരഞ്ഞെടുക്കുക. നിങ്ങളുടെ ടെംപ്ലേറ്റ് അവ ഉപയോഗിക്കുന്നതുവരെ, ഈ ആപ്ലിക്കേഷൻ-നിർദ്ദിഷ്ട മൂല്യങ്ങൾ ടെലിമെട്രി/റൺടൈം ക്രമീകരണങ്ങൾ മാറ്റില്ല.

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

**വിജയ മാനദണ്ഡങ്ങൾ:**
- [ ] മൂന്ന് പരിസ്ഥിതികളും വിജയകരമായി സൃഷ്ടിച്ചു
- [ ] ഓരോ പരിസ്ഥിതിക്കും തനതായ കോൺഫിഗറേഷൻ ഉണ്ട്
- [ ] പിശകുകളില്ലാതെ പരിസ്ഥിതികൾക്കിടയിൽ മാറാനാകും
- [ ] `azd env list` മൂന്ന് പരിസ്ഥിതികളും കാണിക്കുന്നു

### വ്യായാമം 2: Key Vault രഹസ്യ റഫറൻസുകൾ (10–20 മിനിറ്റ്)

**ലക്ഷ്യം**: പ്ലെയിൻടെക്സ്റ്റിന് പകരം Key Vault റഫറൻസ് സംഭരിക്കുക. **ആരംഭിക്കാനുള്ള സാഹചര്യം:** പ്രാരംഭീകരിച്ച പരിസ്ഥിതി, Azure-ലേക്ക് സൈൻ ഇൻ ചെയ്ത അവസ്ഥ, കൂടാതെ സൃഷ്ടിക്കാനുള്ള അനുമതികളുള്ള Key Vault-ിലേക്കുള്ള ആക്സസ്/ഒരു ഡമ്മി രഹസ്യം വായിക്കുക. Vault പ്രവർത്തനങ്ങൾക്ക് ചാർജ് ഈടാക്കാം.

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

**വിജയ മാനദണ്ഡങ്ങൾ:**
- [ ] ഇന്ററാക്ടീവ് കമാൻഡ് തിരഞ്ഞെടുത്ത vault-ഉം രഹസ്യ റഫറൻസും റിപ്പോർട്ട് ചെയ്യുന്നു
- [ ] പ്രാദേശിക `.env` ഫയലിൽ ഡമ്മി രഹസ്യത്തിന് പകരം ഒരു റഫറൻസ് അടങ്ങിയിരിക്കുന്നു
- [ ] റൺടൈം ഐഡന്റിറ്റി/RBAC-യും ഉപയോഗവും ഇപ്പോഴും കോൺഫിഗർ ചെയ്യേണ്ടതുണ്ടെന്ന് വിശദീകരിക്കാനാകും

**സാധാരണ പ്രശ്നങ്ങൾ:** 403 ലഭിച്ചാൽ ശരിയായ vault ഡാറ്റാ-പ്ലെയിൻ റോളും പ്രചരിക്കാൻ ആവശ്യമായ സമയവും വേണം; `azd env set ... --secret` സാധുവായ കമാൻഡ് അല്ല. സാധാരണ `get-values`/`get-value` ഔട്ട്‌പുട്ട് മറച്ചുവെച്ചതാണെന്ന് കരുതരുത്. പരിശീലന റഫറൻസ് നീക്കം ചെയ്യാൻ `azd env unset TRAINING_API_KEY`ഉപയോഗിക്കുക; ഇത് vault രഹസ്യം ഇല്ലാതാക്കില്ല—നിങ്ങൾ സൃഷ്ടിച്ചതാണെങ്കിൽ അത് വേറെയായി വൃത്തിയാക്കണം.

## അടുത്ത ഘട്ടങ്ങൾ

- [നിങ്ങളുടെ ആദ്യ പ്രോജക്റ്റ്](../chapter-01-foundation/first-project.md) - കോൺഫിഗറേഷൻ പ്രായോഗികമായി പ്രയോഗിക്കുക
- [വിന്യാസ ഗൈഡ്](../chapter-04-infrastructure/deployment-guide.md) - വിന്യാസത്തിനായി കോൺഫിഗറേഷൻ ഉപയോഗിക്കുക
- [റിസോഴ്‌സുകൾ ഒരുക്കൽ](../chapter-04-infrastructure/provisioning.md) - പ്രൊഡക്ഷന് തയ്യാറായ കോൺഫിഗറേഷനുകൾ

## റഫറൻസുകൾ

- [azd കോൺഫിഗറേഷൻ റഫറൻസ്](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/reference)
- [azure.yaml സ്കീമ](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-schema)
- [പരിസ്ഥിതി വേരിയബിളുകൾ](https://learn.microsoft.com/azure/developer/azure-developer-cli/manage-environment-variables)

---

**അധ്യായ നാവിഗേഷൻ:**
- **📚 കോഴ്‌സ് ഹോം**: [തുടക്കക്കാർക്കായുള്ള AZD](../../README.md)
- **📖 നിലവിലെ അധ്യായം**: അധ്യായം 3 - ക്രമീകരണവും പ്രാമാണീകരണവും
- **⬅മുമ്പത്തേത്**: [നിങ്ങളുടെ ആദ്യ പ്രോജക്റ്റ്](../chapter-01-foundation/first-project.md)
- **➡അടുത്ത അധ്യായം**: [അധ്യായം 4: കോഡായി അടിസ്ഥാനസൗകര്യം](../chapter-04-infrastructure/deployment-guide.md)
- **അടുത്ത പാഠം**: [പ്രാമാണീകരണവും സുരക്ഷയും](authsecurity.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->