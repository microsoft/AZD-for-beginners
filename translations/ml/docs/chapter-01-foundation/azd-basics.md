# AZD അടിസ്ഥാനങ്ങൾ - മുഖ്യ ആശയങ്ങളും അടിസ്ഥാനതത്വങ്ങളും

**അധ്യായ നാവിഗേഷൻ:**
- **📚 കോഴ്‌സ് ഹോം**: [തുടക്കക്കാർക്കുള്ള AZD](../../README.md)
- **📖 നിലവിലെ അധ്യായം**: അധ്യായം 1 - അടിത്തറയും ദ്രുതാരംഭവും
- **⬅️ മുമ്പത്തേത്**: [കോഴ്‌സ് അവലോകനം](../../README.md#-chapter-1-foundation--quick-start)
- **➡️ അടുത്തത്**: [ഇൻസ്റ്റാളേഷനും സജ്ജീകരണവും](installation.md)
- **🚀 അടുത്ത അധ്യായം**: [അധ്യായം 2: AI-ആദ്യ വികസനം](../chapter-02-ai-development/microsoft-foundry-integration.md)

## ആമുഖം

> പരിശോധിച്ചത് `azd 1.37.2` (നവംബർ 2026). Bash കമാൻഡുകളിൽ മാറ്റിസ്ഥാപിക്കേണ്ട പ്ലേസ്‌ഹോൾഡറുകൾ ഉദ്ധരണികളിൽ ഉൾപ്പെടുത്തിയിട്ടുണ്ട്. ടെംപ്ലേറ്റ് വർക്ക്ഫ്ലോകൾ ആരംഭിക്കാൻ `.` ഉപയോഗിക്കുന്നു; ഡയറക്ടറി ആർഗ്യുമെന്റ് ഇല്ലെങ്കിൽ, ടെംപ്ലേറ്റ് ആരംഭിക്കുന്നത് ഒരു ഉപഡയറക്ടറി സൃഷ്ടിക്കും; നിങ്ങളുടെ ഷെല്ലിന്റെ പ്രവർത്തന ഡയറക്ടറി മാറില്ല. വിപുലമായ സ്നിപ്പെറ്റുകൾ ഉദാഹരണങ്ങൾ മാത്രമാണ്, പൂർണ്ണമായ പ്രോജക്റ്റുകളല്ല.

ഈ പാഠം Azure Developer CLI (azd)എന്ന ശക്തമായ കമാൻഡ്-ലൈൻ ടൂളിനെ പരിചയപ്പെടുത്തുന്നു. പ്രാദേശിക വികസനത്തിൽ നിന്ന് Azure വിന്യാസത്തിലേക്കുള്ള നിങ്ങളുടെ യാത്ര വേഗത്തിലാക്കാൻ ഇത് സഹായിക്കുന്നു. അടിസ്ഥാന ആശയങ്ങളും പ്രധാന സവിശേഷതകളും, ക്ലൗഡ്-നേറ്റീവ് ആപ്ലിക്കേഷനുകളുടെ വിന്യാസം azd എങ്ങനെ ലളിതമാക്കുന്നു എന്നും നിങ്ങൾ പഠിക്കും.

## പഠന ലക്ഷ്യങ്ങൾ

ഈ പാഠത്തിന്റെ അവസാനം നിങ്ങൾക്ക് ഇവ ചെയ്യാനാകും:
- Azure Developer CLI എന്താണെന്നും അതിന്റെ പ്രധാന ലക്ഷ്യം എന്താണെന്നും മനസ്സിലാക്കുക
- ടെംപ്ലേറ്റുകൾ, പരിതസ്ഥിതികൾ, സേവനങ്ങൾ എന്നിവയുടെ അടിസ്ഥാന ആശയങ്ങൾ പഠിക്കുക
- ടെംപ്ലേറ്റ്-അധിഷ്ഠിത വികസനവും Infrastructure as Code-ഉം ഉൾപ്പെടെയുള്ള പ്രധാന സവിശേഷതകൾ പരിശോധിക്കുക
- azd പ്രോജക്റ്റിന്റെ ഘടനയും വർക്ക്ഫ്ലോയും മനസ്സിലാക്കുക
- നിങ്ങളുടെ വികസന പരിതസ്ഥിതിക്കായി azd ഇൻസ്റ്റാൾ ചെയ്യാനും ക്രമീകരിക്കാനും തയ്യാറാകുക

## പഠന ഫലങ്ങൾ

ഈ പാഠം പൂർത്തിയാക്കിയ ശേഷം നിങ്ങൾക്ക് ഇവ ചെയ്യാനാകും:
- ആധുനിക ക്ലൗഡ് വികസന വർക്ക്ഫ്ലോകളിൽ azd-ന്റെ പങ്ക് വിശദീകരിക്കുക
- azd പ്രോജക്റ്റ് ഘടനയിലെ ഘടകങ്ങൾ തിരിച്ചറിയുക
- ടെംപ്ലേറ്റുകൾ, പരിതസ്ഥിതികൾ, സേവനങ്ങൾ എന്നിവ എങ്ങനെ ഒരുമിച്ച് പ്രവർത്തിക്കുന്നു എന്ന് വിവരിക്കുക
- azd ഉപയോഗിച്ചുള്ള Infrastructure as Code-ന്റെ നേട്ടങ്ങൾ മനസ്സിലാക്കുക
- വ്യത്യസ്ത azd കമാൻഡുകളും അവയുടെ ആവശ്യങ്ങളും തിരിച്ചറിയുക

## Azure Developer CLI എന്താണ് (azd)?

Azure Developer CLI (azd) പ്രാദേശിക വികസനത്തിൽ നിന്ന് Azure വിന്യാസത്തിലേക്കുള്ള നിങ്ങളുടെ യാത്ര വേഗത്തിലാക്കാൻ രൂപകൽപ്പന ചെയ്ത കമാൻഡ്-ലൈൻ ടൂളാണ്. Azure-ൽ ക്ലൗഡ്-നേറ്റീവ് ആപ്ലിക്കേഷനുകൾ നിർമ്മിക്കുന്നതും വിന്യസിക്കുന്നതും കൈകാര്യം ചെയ്യുന്നതും ഇത് ലളിതമാക്കുന്നു.

### azd ഉപയോഗിച്ച് എന്തെല്ലാം വിന്യസിക്കാം?

azd വൈവിധ്യമാർന്ന വർക്ക്ലോഡുകളെ പിന്തുണയ്ക്കുന്നു—ഈ പട്ടിക തുടർന്നും വളരുന്നു. ഇന്ന് azd ഉപയോഗിച്ച് ഇവ വിന്യസിക്കാം:

| വർക്ക്ലോഡ് തരം | ഉദാഹരണങ്ങൾ | ഒരേ വർക്ക്ഫ്ലോയാണോ? |
|---------------|----------|----------------|
| **പരമ്പരാഗത ആപ്ലിക്കേഷനുകൾ** | വെബ് ആപ്പുകൾ, REST API-കൾ, സ്റ്റാറ്റിക് സൈറ്റുകൾ | ✅ `azd up` |
| **സേവനങ്ങളും മൈക്രോസേവനങ്ങളും** | Container Apps, Function Apps, ഒന്നിലധികം സേവനങ്ങളുള്ള ബാക്ക്‌എൻഡുകൾ | ✅ `azd up` |
| **AI-അധിഷ്ഠിത ആപ്ലിക്കേഷനുകൾ** | Microsoft Foundry Models ഉപയോഗിച്ചുള്ള ചാറ്റ് ആപ്പുകൾ, AI Search ഉപയോഗിച്ചുള്ള RAG പരിഹാരങ്ങൾ | ✅ `azd up` |
| **ബുദ്ധിശക്തിയുള്ള ഏജന്റുകൾ** | Foundry-യിൽ ഹോസ്റ്റ് ചെയ്ത ഏജന്റുകൾ, മൾട്ടി-ഏജന്റ് ഓർക്കസ്‌ട്രേഷനുകൾ | ✅ `azd up` |

പ്രധാനമായി മനസ്സിലാക്കേണ്ടത് **നിങ്ങൾ എന്ത് വിന്യസിച്ചാലും azd-യുടെ ലൈഫ്‌സൈക്കിൾ മാറ്റമില്ലാതെ തുടരുന്നു**. നിങ്ങൾ ഒരു പ്രോജക്റ്റ് ആരംഭിക്കുകയും ഇൻഫ്രാസ്ട്രക്ചർ ഒരുക്കുകയും കോഡ് വിന്യസിക്കുകയും ആപ്പ് നിരീക്ഷിക്കുകയും അവസാനം വിഭവങ്ങൾ വൃത്തിയാക്കുകയും ചെയ്യുന്നു—അത് ലളിതമായ വെബ്‌സൈറ്റായാലും സങ്കീർണ്ണമായ AI ഏജന്റായാലും.

ഈ തുടർച്ച രൂപകൽപ്പന ചെയ്തതുതന്നെയാണ്. AI ശേഷികളെ അടിസ്ഥാനപരമായി വ്യത്യസ്തമായ ഒന്നായി കാണാതെ, നിങ്ങളുടെ ആപ്ലിക്കേഷന് ഉപയോഗിക്കാവുന്ന മറ്റൊരു തരം സേവനമായാണ് azd കാണുന്നത്. Microsoft Foundry Models പിന്തുണയ്ക്കുന്ന ഒരു ചാറ്റ് എൻഡ്‌പോയിന്റ്, azd-ന്റെ കാഴ്ചപ്പാടിൽ ക്രമീകരിച്ച് വിന്യസിക്കേണ്ട മറ്റൊരു സേവനം മാത്രമാണ്.

### 🎯 AZD എന്തിന് ഉപയോഗിക്കണം? യഥാർത്ഥ ലോക താരതമ്യം

ഡാറ്റാബേസുള്ള ഒരു ലളിതമായ വെബ് ആപ്പ് വിന്യസിക്കുന്നത് താരതമ്യം ചെയ്യാം:

#### ❌ AZD ഇല്ലാതെ: Azure-ലേക്കുള്ള മാനുവൽ വിന്യാസം (30 മിനിറ്റിലധികം)

**പ്രവർത്തിപ്പിക്കാവുന്ന ആപ്ലിക്കേഷൻ സ്റ്റാർട്ടറല്ല; താരതമ്യത്തിനുള്ള Bash ഉദാഹരണം.** ഇതിന് നിലവിലുള്ള ആപ്ലിക്കേഷൻ കോഡ്, തനതായ റിസോഴ്‌സ് പേരുകൾ, Azure CLI പ്രാമാണീകരണം, ആവശ്യമായ CLI എക്സ്റ്റൻഷനുകൾ എന്നിവ ഉണ്ടെന്ന് കരുതുന്നു. പിന്തുണയ്ക്കുന്ന സമ്പൂർണ്ണ പ്രക്രിയയ്ക്കായി താഴെയുള്ള ടെംപ്ലേറ്റ് അഭ്യാസം ഉപയോഗിക്കുക.

```bash
# Step 1: Create resource group
az group create --name myapp-rg --location eastus

# Step 2: Create App Service Plan
az appservice plan create --name myapp-plan \
  --resource-group myapp-rg \
  --sku B1 --is-linux

# Step 3: Create Web App
az webapp create --name myapp-web-unique123 \
  --resource-group myapp-rg \
  --plan myapp-plan \
  --runtime "NODE:22-lts"

# Step 4: Create Cosmos DB account (10-15 minutes)
az cosmosdb create --name myapp-cosmos-unique123 \
  --resource-group myapp-rg \
  --kind MongoDB

# Step 5: Create database
az cosmosdb mongodb database create \
  --account-name myapp-cosmos-unique123 \
  --resource-group myapp-rg \
  --name tododb

# Step 6: Create collection
az cosmosdb mongodb collection create \
  --account-name myapp-cosmos-unique123 \
  --resource-group myapp-rg \
  --database-name tododb \
  --name todos

# Step 7: Get connection string
CONN_STR=$(az cosmosdb keys list \
  --name myapp-cosmos-unique123 \
  --resource-group myapp-rg \
  --type connection-strings \
  --query "connectionStrings[0].connectionString" -o tsv)

# Step 8: Configure app settings
az webapp config appsettings set \
  --name myapp-web-unique123 \
  --resource-group myapp-rg \
  --settings MONGODB_URI="$CONN_STR"

# Step 9: Enable logging
az webapp log config --name myapp-web-unique123 \
  --resource-group myapp-rg \
  --application-logging filesystem \
  --detailed-error-messages true

# Step 10: Set up Application Insights
az monitor app-insights component create \
  --app myapp-insights \
  --location eastus \
  --resource-group myapp-rg

# Step 11: Link App Insights to Web App
INSTRUMENTATION_KEY=$(az monitor app-insights component show \
  --app myapp-insights \
  --resource-group myapp-rg \
  --query "instrumentationKey" -o tsv)

az webapp config appsettings set \
  --name myapp-web-unique123 \
  --resource-group myapp-rg \
  --settings APPINSIGHTS_INSTRUMENTATIONKEY="$INSTRUMENTATION_KEY"

# Step 12: Build application locally
npm install
npm run build

# Step 13: Create deployment package
zip -r app.zip . -x "*.git*" "node_modules/*"

# Step 14: Deploy application
az webapp deployment source config-zip \
  --resource-group myapp-rg \
  --name myapp-web-unique123 \
  --src app.zip

# Step 15: Wait and pray it works 🙏
# (No automated validation, manual testing required)
```

**പ്രശ്നങ്ങൾ:**
- ❌ ഓർത്തുവെച്ച് ക്രമത്തിൽ പ്രവർത്തിപ്പിക്കേണ്ട 15-ലധികം കമാൻഡുകൾ
- ❌ 30–45 മിനിറ്റ് മാനുവൽ ജോലി
- ❌ പിഴവുകൾ വരുത്താൻ എളുപ്പമാണ് (അക്ഷരത്തെറ്റുകൾ, തെറ്റായ പാരാമീറ്ററുകൾ)
- ❌ ക്രെഡൻഷ്യലുകൾ വ്യക്തമായി കൈകാര്യം ചെയ്യണം; ഡീബഗ് ലോഗുകളും ഷെൽ ട്രേസിങ്ങും അവ പുറത്തുകാട്ടാം
- ❌ എന്തെങ്കിലും പരാജയപ്പെട്ടാൽ സ്വയമേവ റോൾബാക്ക് ഇല്ല
- ❌ ടീം അംഗങ്ങൾക്കായി ആവർത്തിച്ച് ചെയ്യാൻ പ്രയാസം
- ❌ ഓരോ തവണയും വ്യത്യസ്തം (ആവർത്തിച്ച് ഒരേപോലെ നടത്താനാവില്ല)

#### ✅ AZD ഉപയോഗിച്ച്: സ്വയമേവയുള്ള വിന്യാസം (5 കമാൻഡുകൾ, 10–15 മിനിറ്റ്)

```bash
# Step 1: Initialize from template
azd init --template todo-nodejs-mongo .

# Step 2: Authenticate
azd auth login

# Step 3: Select the environment created during init
azd env select dev

# Step 4: Preview changes (optional but recommended)
azd provision --preview

# Step 5: Deploy everything
azd up

# ✨ Done! Everything is deployed, configured, and monitored
```

**നേട്ടങ്ങൾ:**
- ✅ **5 കമാൻഡുകൾ** 15-ലധികം മാനുവൽ ഘട്ടങ്ങൾക്ക് പകരം
- ✅ **10–15 മിനിറ്റ്** ആകെ സമയം (കൂടുതലും Azure-നായി കാത്തിരിക്കൽ)
- ✅ **മാനുവൽ പിഴവുകൾ കുറവ്** - സ്ഥിരതയുള്ള, ടെംപ്ലേറ്റ്-അധിഷ്ഠിത വർക്ക്ഫ്ലോ
- ✅ **രഹസ്യങ്ങളുടെ സുരക്ഷിത കൈകാര്യം** - പല ടെംപ്ലേറ്റുകളും Azure-നിയന്ത്രിത രഹസ്യ സംഭരണം ഉപയോഗിക്കുന്നു
- ✅ **ആവർത്തിക്കാവുന്ന വിന്യാസങ്ങൾ** - ഓരോ തവണയും ഒരേ വർക്ക്ഫ്ലോ
- ✅ **ആവർത്തിക്കാവുന്ന ഇൻഫ്രാസ്ട്രക്ചർ നിർവചനങ്ങൾ** - ക്വാട്ടകൾ, മേഖലയിലെ ലഭ്യത, ടെംപ്ലേറ്റ് പതിപ്പുകൾ എന്നിവയ്ക്ക് വിധേയം
- ✅ **ടീമിന് അനുയോജ്യം** - ഒരേ കമാൻഡുകൾ ഉപയോഗിച്ച് ആർക്കും വിന്യസിക്കാം
- ✅ **Infrastructure as Code** - പതിപ്പ് നിയന്ത്രണത്തിലുള്ള Bicep ടെംപ്ലേറ്റുകൾ
- ✅ **ടെംപ്ലേറ്റ് നിർവചിക്കുന്ന നിരീക്ഷണം** - ടെംപ്ലേറ്റിൽ ഉൾപ്പെടുത്തിയിട്ടുണ്ടെങ്കിൽ Application Insights

### സമയവും വിശ്വാസ്യതയും

മുകളിലെ സമയങ്ങൾ ഏകദേശ കണക്കുകളാണ്, ബെഞ്ച്മാർക്കുകളല്ല. നിങ്ങൾ ഏകോപിപ്പിക്കേണ്ട കമാൻഡുകളുടെ എണ്ണം azd കുറയ്ക്കുന്നു; എന്നാൽ വിന്യാസസമയം ഉറപ്പുനൽകുകയോ പിഴവുകൾ ഇല്ലാതാക്കുകയോ ആപ്ലിക്കേഷൻ/ഡാറ്റാബേസ് റോൾബാക്ക് സ്വയമേവ നൽകുകയോ ചെയ്യുന്നില്ല. പ്രവർത്തിക്കുന്ന പതിപ്പുകൾ സോഴ്‌സ് കൺട്രോളിൽ സൂക്ഷിക്കുകയും വീണ്ടെടുക്കൽ നടപടികൾ പരീക്ഷിക്കുകയും ചെയ്യുക.

## അടിസ്ഥാന ആശയങ്ങൾ

### ടെംപ്ലേറ്റുകൾ
ടെംപ്ലേറ്റുകളാണ് azd-യുടെ അടിസ്ഥാനം. അവയിൽ ഇവ ഉൾപ്പെടുന്നു:
- **ആപ്ലിക്കേഷൻ കോഡ്** - നിങ്ങളുടെ സോഴ്‌സ് കോഡും ആശ്രിത ഘടകങ്ങളും
- **ഇൻഫ്രാസ്ട്രക്ചർ നിർവചനങ്ങൾ** - Bicep അല്ലെങ്കിൽ Terraform-ൽ നിർവചിച്ച Azure വിഭവങ്ങൾ
- **ക്രമീകരണ ഫയലുകൾ** - ക്രമീകരണങ്ങളും പരിതസ്ഥിതി വേരിയബിളുകളും
- **വിന്യാസ സ്ക്രിപ്റ്റുകൾ** - സ്വയമേവയുള്ള വിന്യാസ വർക്ക്ഫ്ലോകൾ

### പരിതസ്ഥിതികൾ
പരിതസ്ഥിതികൾ വ്യത്യസ്ത വിന്യാസ ലക്ഷ്യങ്ങളെ പ്രതിനിധീകരിക്കുന്നു:
- **വികസനം** - പരിശോധനയ്ക്കും വികസനത്തിനും
- **സ്റ്റേജിങ്** - പ്രീ-പ്രൊഡക്ഷൻ പരിതസ്ഥിതി
- **പ്രൊഡക്ഷൻ** - തത്സമയ പ്രൊഡക്ഷൻ പരിതസ്ഥിതി

ഓരോ പരിതസ്ഥിതിയും സ്വന്തമായി ഇവ നിലനിർത്തുന്നു:
- പരിതസ്ഥിതിയുടെ പേരും മൂല്യങ്ങളും; റിസോഴ്‌സ് വേർതിരിവ് ഇൻഫ്രാസ്ട്രക്ചർ ടെംപ്ലേറ്റിനെ ആശ്രയിച്ചിരിക്കുന്നു
- ക്രമീകരണങ്ങൾ
- വിന്യാസ നില

### സേവനങ്ങൾ
ഇതിലെ സേവനങ്ങൾ `azure.yaml` വിന്യസിക്കാവുന്ന ആപ്ലിക്കേഷൻ ഘടകങ്ങളെ വിവരിക്കുന്നു:
- **ഫ്രണ്ട്‌എൻഡ്** - വെബ് ആപ്ലിക്കേഷനുകൾ, SPA-കൾ
- **ബാക്ക്‌എൻഡ്** - API-കൾ, മൈക്രോസേവനങ്ങൾ

ഡാറ്റാബേസുകളും സംഭരണവും സാധാരണയായി ഇൻഫ്രാസ്ട്രക്ചർ വിഭവങ്ങളായാണ് ഒരുക്കുന്നത്; `host: postgres`.

## പ്രധാന സവിശേഷതകൾ

### 1. ടെംപ്ലേറ്റ്-അധിഷ്ഠിത വികസനം
```bash
# Browse available templates
azd template list

# Initialize from a template
azd init --template "<template-name>" .
```

### 2. Infrastructure as Code
- **Bicep** - Azure-നുള്ള പ്രത്യേക ഡൊമെയ്ൻ ഭാഷ
- **Terraform** - മൾട്ടി-ക്ലൗഡ് ഇൻഫ്രാസ്ട്രക്ചർ ടൂൾ
- Bicep ARM ടെംപ്ലേറ്റുകളായി കംപൈൽ ചെയ്യപ്പെടുന്നു; അസംസ്കൃത ARM JSON പ്രത്യേകം ഉൾനിർമ്മിത സവിശേഷതയല്ല `infra.provider`.

### 3. സംയോജിത വർക്ക്ഫ്ലോകൾ
```bash
# Complete deployment workflow
azd up            # Provision + Deploy this is hands off for first time setup

# 🧪 NEW: Preview infrastructure changes before deployment (SAFE)
azd provision --preview    # Simulate infrastructure deployment without making changes

azd provision     # Create Azure resources if you update the infrastructure use this
azd deploy        # Deploy application code or redeploy application code once update
azd down          # Clean up resources
```

#### 🛡️ പ്രിവ്യൂ ഉപയോഗിച്ച് സുരക്ഷിതമായി ഇൻഫ്രാസ്ട്രക്ചർ ആസൂത്രണം ചെയ്യുക
ഈ `azd provision --preview` കമാൻഡ് സുരക്ഷിത വിന്യാസങ്ങൾക്ക് വലിയ മാറ്റമുണ്ടാക്കുന്നു:
- **ഡ്രൈ-റൺ വിശകലനം** - എന്താണ് സൃഷ്ടിക്കുക, പരിഷ്കരിക്കുക, ഇല്ലാതാക്കുക എന്ന് കാണിക്കുന്നു
- **ഇൻഫ്രാസ്ട്രക്ചർ പ്രയോഗിക്കില്ല** - പ്രൊവൈഡർ മാറ്റങ്ങൾ അവലോകനം ചെയ്യുന്നു; ഹുക്കുകൾ പാർശ്വഫലങ്ങളുള്ള കമാൻഡുകൾ പ്രവർത്തിപ്പിക്കാം എന്നതിനാൽ ആദ്യം പ്രോജക്റ്റ് ഹുക്കുകൾ പരിശോധിക്കുക
- **ടീം സഹകരണം** - വിന്യാസത്തിന് മുമ്പ് പ്രിവ്യൂ ഫലങ്ങൾ പങ്കിടുക
- **ചെലവ് ആസൂത്രണത്തിനുള്ള ഇൻപുട്ട്** - നിർദേശിച്ച SKU-കൾ പരിശോധിച്ച് Azure Pricing Calculator ഉപയോഗിച്ച് വില കണക്കാക്കുക; പ്രിവ്യൂ വില കണക്കാക്കുന്നില്ല

```bash
# Example preview workflow
azd provision --preview           # See what will change
# Review the output, discuss with team
azd provision                     # Apply changes with confidence
```

### 📊 ദൃശ്യരൂപം: AZD വികസന വർക്ക്ഫ്ലോ

```mermaid
graph LR
    %% Initialization Phase
    subgraph Setup & Init
        A[azd init] -->|Initialize project| B[azd auth login]
        B -->|Authenticate| C[azd env new]
        C -->|Create environment| D{First deployment?}
    end

    %% Deployment Phase
    D -->|Yes| E[azd up]
    D -->|No| F[azd provision --preview]
    
    F -->|Review changes| G[azd provision]
    
    %% Operational Phase
    E -->|Provisions & deploys| H((Resources running))
    G -->|Updates infrastructure| H
    
    H -->|Monitor logs/metrics| I[azd monitor]
    
    %% Daily Dev Loop
    J[azd deploy] -->|Redeploy code only| H
    H -->|Make code changes| J
    
    %% Cleanup
    H -->|Teardown resources| K[azd down]

    %% Styling
    style A fill:#e1f5fe,stroke:#01579b,stroke-width:2px
    style E fill:#c8e6c9,stroke:#2e7d32,stroke-width:2px
    style F fill:#fff9c4,stroke:#fbc02d,stroke-width:2px
    style H fill:#d1c4e9,stroke:#512da8,stroke-width:2px
    style J fill:#e1f5fe,stroke:#01579b,stroke-width:1px
    style K fill:#ffcdd2,stroke:#c62828,stroke-width:2px
```

**വർക്ക്ഫ്ലോയുടെ വിശദീകരണം:**
1. **Init** - ടെംപ്ലേറ്റിൽ നിന്നോ പുതിയ പ്രോജക്റ്റിൽ നിന്നോ ആരംഭിക്കുക
2. **Auth** - Azure-ൽ പ്രാമാണീകരിക്കുക
3. **പരിതസ്ഥിതി** - വേർതിരിച്ച വിന്യാസ പരിതസ്ഥിതി സൃഷ്ടിക്കുക
4. **പ്രിവ്യൂ** - 🆕 ഇൻഫ്രാസ്ട്രക്ചർ മാറ്റങ്ങൾ ആദ്യം എപ്പോഴും പ്രിവ്യൂ ചെയ്യുക (സുരക്ഷിതമായ ശീലം)
5. **Provision** - Azure വിഭവങ്ങൾ സൃഷ്ടിക്കുക/അപ്ഡേറ്റ് ചെയ്യുക
6. **Deploy** - നിങ്ങളുടെ ആപ്ലിക്കേഷൻ കോഡ് പുഷ് ചെയ്യുക
7. **നിരീക്ഷിക്കുക** - ആപ്ലിക്കേഷന്റെ പ്രകടനം നിരീക്ഷിക്കുക
8. **ആവർത്തിക്കുക** - മാറ്റങ്ങൾ വരുത്തി കോഡ് വീണ്ടും വിന്യസിക്കുക
9. **Cleanup** - പൂർത്തിയാകുമ്പോൾ വിഭവങ്ങൾ നീക്കംചെയ്യുക

### 4. പരിതസ്ഥിതി മാനേജ്മെന്റ്
```bash
# Create and manage environments
azd env new "<environment-name>"
azd env select "<environment-name>"
azd env list
```

### 5. എക്സ്റ്റൻഷനുകളും AI കമാൻഡുകളും

കോർ CLI-ക്കപ്പുറം ശേഷികൾ ചേർക്കാൻ azd ഒരു എക്സ്റ്റൻഷൻ സംവിധാനം ഉപയോഗിക്കുന്നു. AI വർക്ക്ലോഡുകൾക്ക് ഇത് പ്രത്യേകിച്ചും പ്രയോജനകരമാണ്:

```bash
# List available extensions
azd extension list

# Install the GA Foundry bundle (requires azd >= 1.37.0)
azd ext install microsoft.foundry

# Initialize an AI agent project interactively
azd ai agent init

# Test a deployed agent (shows latency and time-to-first-byte)
azd ai agent invoke

# Start the MCP server for AI-assisted development (Alpha)
azd mcp start
```

**ഏജന്റ് ലൈഫ്‌സൈക്കിൾ, ആരംഭം മുതൽ അവസാനം വരെ.** GA `microsoft.foundry` ബണ്ടിലിൽ ഉൾപ്പെടുന്നു `azure.ai.agents` കൂടാതെ മറ്റ് ആറ് പ്രധാന എക്സ്റ്റൻഷനുകളും. മൂല്യനിർണയത്തിനായി പ്രത്യേകം ഇൻസ്റ്റാൾ ചെയ്യുക `azure.ai.evaluations` ഈ വർക്ക്ഫ്ലോയ്ക്ക് ഉപയോഗിക്കുക `azd >= 1.37.0` ആദ്യ ദിവസം തന്നെ ഇതെല്ലാം നിങ്ങൾക്ക് ആവശ്യമില്ല:

| ഘട്ടം | കമാൻഡ് | ഇത് ചെയ്യുന്നത് |
|-------|---------|--------------|
| **രൂപരേഖ സൃഷ്ടിക്കുക** | `azd ai agent init --template <path-to-azure.yaml>` | നിലവിലെ ഏജന്റ് പ്രോജക്റ്റ് ടെംപ്ലേറ്റ് സ്വീകരിക്കുക |
| **പ്രാദേശികമായി പ്രവർത്തിപ്പിക്കുക** | `azd ai agent run`, തുടർന്ന് `azd ai agent invoke --local "Test prompt"` മറ്റൊരു ടെർമിനലിൽ | Agent Inspector-ൽ പ്രാദേശിക പ്രവർത്തനം പരിശോധിക്കുക; മോഡൽ കോളുകൾ ഇപ്പോഴും Azure ഉപയോഗിക്കുന്നു |
| **വിന്യസിക്കുക** | `azd deploy` | കോഡ്-മോഡ് ഹോസ്റ്റ് ചെയ്ത ഏജന്റുകൾക്കായി, ദൂരസ്ഥ Foundry ബിൽഡിനായി സോഴ്‌സ് അപ്‌ലോഡ് ചെയ്യുക |
| **പരിശോധിക്കുക** | `azd ai agent invoke` | ഏജന്റിനെ വിളിച്ച് പ്രതികരണ സമയം കാണുക |
| **അളക്കുക** | `azd ai eval init`, `generate`, `run start` | പ്രത്യേക എക്സ്റ്റൻഷൻ ഉപയോഗിച്ച് മൂല്യനിർണയങ്ങൾ ക്രമീകരിക്കുകയും വിന്യസിക്കുകയും പ്രവർത്തിപ്പിക്കുകയും ചെയ്യുക |
| **മെച്ചപ്പെടുത്തുക** | `azd ai agent optimize --eval <evaluation-name> --optimize-model <optimizer-deployment>` | ഏജന്റിനെ ഒപ്റ്റിമൈസ് ചെയ്യാൻ അനുയോജ്യമായ ഒരു മൂല്യനിർണയം വീണ്ടും ഉപയോഗിക്കുക |
| **പരിശോധിക്കുക** | `azd ai agent endpoint show` | തത്സമയ എൻഡ്‌പോയിന്റ് ക്രമീകരണം കാണുക |
| **വൃത്തിയാക്കുക** | `azd ai agent delete` | ഹോസ്റ്റ് ചെയ്ത ഏജന്റും അതിന്റെ എല്ലാ പതിപ്പുകളും ഇല്ലാതാക്കുക |

> ആരംഭിക്കുക: [GA ഹോസ്റ്റ് ചെയ്ത-ഏജന്റ് മാർഗ്ഗനിർദ്ദേശം](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga), ഇതിൽ മുൻവ്യവസ്ഥകൾ, റിസോഴ്‌സുകൾ ഒരുക്കൽ, സുരക്ഷിതമായ ക്ലീൻഅപ്പ് എന്നിവ ഉൾപ്പെടുന്നു. എക്സ്റ്റൻഷനുകൾ കൂടുതൽ വിശദമായി പ്രതിപാദിക്കുന്നത് [AZD AI CLI കമാൻഡുകൾ](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) റഫറൻസിലാണ്.

## 📁 പ്രോജക്റ്റ് ഘടന

ഒരു സാധാരണ azd പ്രോജക്റ്റ് ഘടന:
```
my-app/
├── .azure/                  # Local environments and selected-environment config
│   ├── config.json
│   └── dev/.env
├── .devcontainer/          # Development container config
├── .github/workflows/      # GitHub Actions
├── .vscode/               # VS Code settings
├── infra/                 # Infrastructure code
│   ├── main.bicep        # Main infrastructure template
│   ├── main.parameters.json
│   └── modules/          # Reusable modules
├── src/                  # Application source code
│   ├── api/             # Backend services
│   └── web/             # Frontend application
├── azure.yaml           # azd project configuration
└── README.md
```

## 🔧 ക്രമീകരണ ഫയലുകൾ

### azure.yaml
പ്രധാന പ്രോജക്റ്റ് ക്രമീകരണ ഫയൽ:
```yaml
name: my-awesome-app
metadata:
  template: my-template@1.0.0

services:
  web:
    project: ./src/web
    language: js
    host: appservice
  api:
    project: ./src/api
    language: js
    host: appservice

hooks:
  preprovision:
    shell: pwsh
    run: echo "Preparing to provision..."
```

### .azure/config.json
ഡിഫോൾട്ട് പരിതസ്ഥിതിയുടെ പ്രോജക്റ്റ്-പ്രാദേശിക തിരഞ്ഞെടുപ്പ് (ഉദാഹരണത്തിന്; azd കൈകാര്യം ചെയ്യുന്നത്):
```json
{
  "defaultEnvironment": "dev"
}
```

## 🎪 പ്രായോഗിക അഭ്യാസങ്ങളോടുകൂടിയ സാധാരണ വർക്ക്ഫ്ലോകൾ

> **💡 പഠന സൂചന:** നിങ്ങളുടെ AZD കഴിവുകൾ ക്രമാനുഗതമായി വികസിപ്പിക്കാൻ ഈ അഭ്യാസങ്ങൾ ക്രമത്തിൽ ചെയ്യുക.

### 🎯 അഭ്യാസം 1: നിങ്ങളുടെ ആദ്യ പ്രോജക്റ്റ് ആരംഭിക്കുക

**ലക്ഷ്യം:** ഒരു AZD പ്രോജക്റ്റ് സൃഷ്ടിച്ച് അതിന്റെ ഘടന പരിശോധിക്കുക

**ഘട്ടങ്ങൾ:**
```bash
# Use a proven template
mkdir azd-basics-practice
cd azd-basics-practice
# Choose "dev" for the environment name when prompted
azd init --template todo-nodejs-mongo .

# Explore the generated files
ls -la  # View all files including hidden ones

# Key files created:
# - azure.yaml (main config)
# - infra/ (infrastructure code)
# - src/ (application code)
```

**✅ വിജയ മാനദണ്ഡം:** നിങ്ങൾക്ക് azure.yaml, infra/, src/ ഡയറക്ടറികൾ എന്നിവ ലഭിച്ചു

---

### 🎯 അഭ്യാസം 2: Azure-ലേക്ക് വിന്യസിക്കുക

**ലക്ഷ്യം:** ആരംഭം മുതൽ അവസാനം വരെയുള്ള വിന്യാസം പൂർത്തിയാക്കുക

**ഘട്ടങ്ങൾ:**
```bash
# 1. Authenticate
azd auth login

# 2. Select the dev environment created in Exercise 1
azd env select dev
azd env set AZURE_LOCATION eastus

# 3. Preview changes (RECOMMENDED)
azd provision --preview

# 4. Deploy everything
azd up

# 5. Verify deployment
azd show    # View your app URL
```

**പ്രതീക്ഷിക്കുന്ന സമയം:** 10–15 മിനിറ്റ്  
**✅ വിജയ മാനദണ്ഡം:** ആപ്ലിക്കേഷൻ URL ബ്രൗസറിൽ തുറക്കുന്നു

---

### 🎯 അഭ്യാസം 3: ഒന്നിലധികം പരിതസ്ഥിതികൾ

**ലക്ഷ്യം:** dev, staging എന്നിവയിലേക്ക് വിന്യസിക്കുക

**ഘട്ടങ്ങൾ:**
```bash
# Already have dev, create staging
azd env new staging
azd env set AZURE_LOCATION westus2
azd up

# Switch between them
azd env list
azd env select dev
```

**✅ വിജയ മാനദണ്ഡം:** Azure Portal-ൽ രണ്ട് വ്യത്യസ്ത റിസോഴ്‌സ് ഗ്രൂപ്പുകൾ

**ക്ലീൻഅപ്പ്:** അഭ്യാസം 3 ഒരു അധിക ബില്ല് ഈടാക്കുന്ന വിന്യാസം സൃഷ്ടിക്കുന്നു. പൂർത്തിയാകുമ്പോൾ രണ്ടും ഇല്ലാതാക്കുക:

```bash
azd down --environment dev
azd down --environment staging
```

---

### 🛡️ നശിപ്പിക്കുന്ന ക്ലീൻഅപ്പ്: `azd down --force --purge`

തിരഞ്ഞെടുത്ത പരിതസ്ഥിതിയിലെ Azure വിഭവങ്ങൾ മനഃപൂർവം ഇല്ലാതാക്കാൻ നിങ്ങൾ ആഗ്രഹിക്കുമ്പോൾ:

```bash
azd down --force --purge
```

**ഇത് ചെയ്യുന്നത്:**
- `--force`: സ്ഥിരീകരണ സന്ദേശങ്ങളില്ല
- `--purge`: പിന്തുണയ്ക്കുന്ന സോഫ്റ്റ്-ഡിലീറ്റ് ചെയ്ത വിഭവങ്ങളും സ്ഥിരമായി ഇല്ലാതാക്കുന്നു (ഉദാഹരണത്തിന് Key Vault-ുകൾ), purge protection അനുവദിക്കുന്നിടത്ത്. ഇത് പ്രാദേശിക `.azure/` ഡയറക്ടറി

**ഉപയോഗിക്കുന്നില്ല.:** ഉപയോഗിക്കേണ്ടത്

---

## താൽക്കാലിക പരിതസ്ഥിതി ഉപയോഗം കഴിഞ്ഞപ്പോൾ. പ്രാമാണീകരണം, ക്വാട്ട, അല്ലെങ്കിൽ ക്രമീകരണ പിശകിനുള്ള ആദ്യ പരിഹാരമായി നശിപ്പിക്കുന്ന ക്ലീൻഅപ്പിനെ കാണരുത്.

### 🎪 യഥാർത്ഥ വർക്ക്ഫ്ലോ റഫറൻസ്
```bash
# Method 1: Use existing template
azd init --template todo-nodejs-mongo .

# Method 2: Start from scratch
azd init

# Method 3: Use current directory
azd init .
```

### പുതിയ പ്രോജക്റ്റ് ആരംഭിക്കൽ
```bash
# Set up development environment
azd auth login
azd env new dev
azd env select dev

# Deploy everything
azd up

# Make changes and redeploy
azd deploy

# Clean up when done
azd down --force --purge # Deletes this environment's discovered Azure resources; review before forcing deletion.
```

## വികസന ചക്രം `azd down --force --purge`
മനസ്സിലാക്കൽ `azd down --force --purge` നിങ്ങളുടെ azd പരിതസ്ഥിതിയും അതുമായി ബന്ധപ്പെട്ട എല്ലാ വിഭവങ്ങളും പൂർണമായി നീക്കംചെയ്യാനുള്ള ശക്തമായ മാർഗമാണ് കമാൻഡ്. ഓരോ ഫ്ലാഗും എന്താണ് ചെയ്യുന്നതെന്ന് ഇതാ:
```
--force
```
- സ്ഥിരീകരണ സന്ദേശങ്ങൾ ഒഴിവാക്കുന്നു.
- മാനുവൽ ഇൻപുട്ട് സാധ്യമല്ലാത്ത ഓട്ടോമേഷൻ അല്ലെങ്കിൽ സ്ക്രിപ്റ്റിങ്ങിന് പ്രയോജനകരം.
- അനുമതികൾ, purge protection, അല്ലെങ്കിൽ ഇല്ലാതാക്കൽ പരാജയങ്ങൾ എന്നിവ മറികടക്കില്ല.

```
--purge
```
അധിക സ്ഥിരീകരണമില്ലാതെ പിന്തുണയ്ക്കുന്ന സോഫ്റ്റ്-ഡിലീറ്റ് ചെയ്ത Azure വിഭവങ്ങൾ സ്ഥിരമായി ഇല്ലാതാക്കുന്നു. Purge protection-ഉം അനുമതികളും ബാധകമാണ്. ഇത് **ഇല്ല** പ്രാദേശിക പരിതസ്ഥിതികളെയോ `.azure/` ഫോൾഡറെയോ നീക്കംചെയ്യുന്നത്.


### രണ്ടും എന്തിന് ഉപയോഗിക്കണം?
തിരഞ്ഞെടുത്ത പരിതസ്ഥിതിയിലെ Azure വിഭവങ്ങൾ ഇല്ലാതാക്കാനും വീണ്ടെടുക്കാവുന്ന വിഭവങ്ങൾ പൂർണമായി നീക്കാനും ഉദ്ദേശിക്കുമ്പോൾ മാത്രം രണ്ടും ഉപയോഗിക്കുക. ഇത് നശിപ്പിക്കുന്ന ക്ലീൻഅപ്പാണ്; പൊതുവായ അറ്റകുറ്റപ്പണിക്കോ പ്രാദേശിക നില പുനഃസജ്ജമാക്കാനോ ഉള്ളതല്ല.

Azure portal-ൽ വിഭവങ്ങൾ മാനുവലായി ഇല്ലാതാക്കിയ ശേഷമോ, ടെംപ്ലേറ്റുകൾ, പരിതസ്ഥിതികൾ, അല്ലെങ്കിൽ റിസോഴ്‌സ് ഗ്രൂപ്പ് പേരിടൽ രീതികൾ മാറ്റുമ്പോഴോ ഇത് പ്രത്യേകിച്ച് സഹായകരമാണ്.


### ഒന്നിലധികം പരിതസ്ഥിതികൾ കൈകാര്യം ചെയ്യൽ
```bash
# Create staging environment
azd env new staging
azd env select staging
azd up

# Switch back to dev
azd env select dev

# Compare environments
azd env list
```

## 🔐 പ്രാമാണീകരണവും ക്രെഡൻഷ്യലുകളും

വിന്യാസ പ്രാമാണീകരണത്തെ വേർതിരിച്ചറിയുക (`azd auth login`) ആപ്ലിക്കേഷൻ SDK പ്രാമാണീകരണത്തിൽ നിന്ന് (`DefaultAzureCredential`). അവ രണ്ടും വേറിട്ടതാണ്. ഡിഫോൾട്ടായി azd Azure CLI ക്രെഡൻഷ്യലുകൾ ഉപയോഗിക്കുന്നില്ല.

### Azure CLI പ്രാമാണീകരണം (`az login`)

പ്രവർത്തിപ്പിക്കുക `azd auth login` azd-ക്കായി. താഴെപ്പറയുന്ന Azure CLI കമാൻഡുകൾ ഐച്ഛികമാണ്; അവ പ്രാമാണീകരിക്കുന്നത് `az` കമാൻഡുകളെയാണ്, അവ പ്രത്യേകം:

```bash
# Interactive login (opens browser)
az login

# Login with specific tenant
az login --tenant "<tenant-id>"

# Login with service principal
az login --service-principal -u "<app-id>" -p "<password>" --tenant "<tenant-id>"

# Check current login status
az account show

# List available subscriptions
az account list --output table

# Set default subscription
az account set --subscription "<subscription-id>"
```

### പ്രാമാണീകരണ പ്രവാഹം
1. **ഇന്ററാക്ടീവ് ലോഗിൻ**: പ്രാമാണീകരണത്തിനായി നിങ്ങളുടെ ഡിഫോൾട്ട് ബ്രൗസർ തുറക്കുന്നു.
2. **ഉപകരണ കോഡ് ഫ്ലോ**: ബ്രൗസർ ആക്‌സസ് ഇല്ലാത്ത പരിതസ്ഥിതികൾക്ക്
3. **സർവീസ് പ്രിൻസിപ്പൽ**: ഓട്ടോമേഷനും CI/CD സാഹചര്യങ്ങൾക്കും
4. **മാനേജ്‌ഡ് ഐഡന്റിറ്റി**: Azure-ൽ ഹോസ്റ്റ് ചെയ്ത ആപ്ലിക്കേഷനുകൾക്ക്

### DefaultAzureCredential ശൃംഖല

`DefaultAzureCredential` നിശ്ചിത ക്രമത്തിൽ ഒന്നിലധികം ക്രെഡൻഷ്യൽ ഉറവിടങ്ങൾ സ്വയം പരീക്ഷിച്ച് ലളിതമായ പ്രാമാണീകരണ അനുഭവം നൽകുന്ന ഒരു ക്രെഡൻഷ്യൽ തരമാണ് ഇത്:

#### ആപ്ലിക്കേഷൻ SDK ക്രെഡൻഷ്യൽ ശൃംഖല

കൃത്യമായ ശൃംഖല Azure Identity SDK-യുടെ ഭാഷ, പതിപ്പ്, ഇൻസ്റ്റാൾ ചെയ്ത പ്ലഗിനുകൾ, ഓപ്ഷനുകൾ എന്നിവയെ ആശ്രയിച്ചിരിക്കുന്നു. ഈ ചിത്രം ആശയപരമായതാണ്; ഇത് സ്ഥിരമായ azd പ്രാമാണീകരണ ക്രമമല്ല. പുതിയ SDK-കളിൽ Azure Developer CLI ക്രെഡൻഷ്യലുകളും ഉൾപ്പെട്ടേക്കാം.
```mermaid
graph TD
    A[DefaultAzureCredential] --> B[Environment Variables]
    B --> C[Workload Identity]
    C --> D[Managed Identity]
    D --> E[Visual Studio]
    E --> F[Visual Studio Code]
    F --> G[Azure CLI]
    G --> H[Azure PowerShell]
    H --> I[Interactive Browser]
```

#### 1. പരിസ്ഥിതി വേരിയബിളുകൾ
```bash
# Set environment variables for service principal
export AZURE_CLIENT_ID="<app-id>"
export AZURE_CLIENT_SECRET="<password>"
export AZURE_TENANT_ID="<tenant-id>"
```

#### 2. വർക്ക്‌ലോഡ് ഐഡന്റിറ്റി (Kubernetes/GitHub Actions)
ഇവയിൽ സ്വയമേവ ഉപയോഗിക്കുന്നു:
- Azure Kubernetes Service (AKS) വർക്ക്‌ലോഡ് ഐഡന്റിറ്റിയോടെ
- OIDC ഫെഡറേഷൻ ഉപയോഗിക്കുന്ന GitHub Actions
- മറ്റ് ഫെഡറേറ്റഡ് ഐഡന്റിറ്റി സാഹചര്യങ്ങൾ

#### 3. മാനേജ്‌ഡ് ഐഡന്റിറ്റി
ഇതുപോലുള്ള Azure ഉറവിടങ്ങൾക്ക്:
- വിർച്വൽ മെഷീനുകൾ
- App Service
- Azure Functions
- Container Instances

```bash
# Inspect a deployed Container App's configured identity (requires az login)
az containerapp show --name "<app-name>" --resource-group "<rg-name>" --query identity
```

#### 4. ഡെവലപ്പർ ടൂളുകളുമായുള്ള സംയോജനം
- **Visual Studio**: സൈൻ ഇൻ ചെയ്ത അക്കൗണ്ട് സ്വയമേവ ഉപയോഗിക്കുന്നു
- **VS Code**: പിന്തുണ SDK-യെയും അതിന്റെ പിന്തുണയുള്ള ബ്രോക്കറിനെയും ആശ്രയിച്ചിരിക്കുന്നു/പ്ലഗിൻ സജ്ജീകരണം
- **Azure CLI**: ഇത് ഉപയോഗിക്കുന്നത് `az login` ക്രെഡൻഷ്യലുകളാണ് (പ്രാദേശിക വികസനത്തിൽ ഏറ്റവും സാധാരണമായി ഉപയോഗിക്കുന്നത്)

### AZD പ്രാമാണീകരണ സജ്ജീകരണം

```bash
# Method 1: Direct azd authentication (recommended)
azd auth login

# Method 2: Direct azd authentication
azd auth login --use-device-code  # For headless environments

# Method 3: Check authentication status
azd auth login --check-status

# Method 4: Logout and re-authenticate
azd auth logout
azd auth login
```

### പ്രാമാണീകരണത്തിലെ മികച്ച രീതികൾ

#### പ്രാദേശിക വികസനത്തിന്
```bash
# 1. Log in to azd
azd auth login

# 2. Select the subscription for this initialized environment
azd env set AZURE_SUBSCRIPTION_ID "<subscription-id>"

# 3. Check azd sign-in details (read the status message)
azd auth login --check-status
```

#### CI/CD പൈപ്പ്‌ലൈനുകൾക്ക്
```yaml
# Partial GitHub Actions steps: assumes checkout, azd installation,
# required AZURE_* environment values, and pipeline secret configuration.
- name: Deploy with azd
  run: |
    azd auth login --client-id ${{ secrets.AZURE_CLIENT_ID }} \
                    --client-secret ${{ secrets.AZURE_CLIENT_SECRET }} \
                    --tenant-id ${{ secrets.AZURE_TENANT_ID }}
    azd up --no-prompt
```

#### പ്രൊഡക്ഷൻ പരിതസ്ഥിതികൾക്ക്
- ഉപയോഗിക്കുക **മാനേജ്‌ഡ് ഐഡന്റിറ്റി** Azure ഉറവിടങ്ങളിൽ പ്രവർത്തിപ്പിക്കുമ്പോൾ
- ഉപയോഗിക്കുക **സർവീസ് പ്രിൻസിപ്പൽ** ഓട്ടോമേഷൻ സാഹചര്യങ്ങൾക്ക്
- കോഡിലോ കോൺഫിഗറേഷൻ ഫയലുകളിലോ ക്രെഡൻഷ്യലുകൾ സൂക്ഷിക്കുന്നത് ഒഴിവാക്കുക
- ഉപയോഗിക്കുക **Azure Key Vault** സെൻസിറ്റീവ് കോൺഫിഗറേഷനായി

### സാധാരണ പ്രാമാണീകരണ പ്രശ്നങ്ങളും പരിഹാരങ്ങളും

#### പ്രശ്നം: "സബ്സ്ക്രിപ്ഷൻ കണ്ടെത്തിയില്ല"
```bash
# Solution: Set default subscription
az account list --output table
az account set --subscription "<subscription-id>"
azd env set AZURE_SUBSCRIPTION_ID "<subscription-id>"
```

#### പ്രശ്നം: "അപര്യാപ്തമായ അനുമതികൾ"
```bash
# Solution: Check and assign required roles
az role assignment list --assignee $(az account show --query user.name --output tsv)

# Common required roles:
# - Contributor (for resource management)
# - User Access Administrator (for role assignments)
```

#### പ്രശ്നം: "ടോക്കൺ കാലഹരണപ്പെട്ടു"
```bash
# Solution: Re-authenticate
az logout
az login
azd auth logout
azd auth login
```

### വിവിധ സാഹചര്യങ്ങളിലെ പ്രാമാണീകരണം

#### പ്രാദേശിക വികസനം
```bash
# Personal development account
az login
azd auth login
```

#### ടീം വികസനം
```bash
# Use specific tenant for organization
az login --tenant contoso.onmicrosoft.com
azd auth login --tenant-id "<tenant-id>"
```

#### മൾട്ടി-ടെനന്റ് സാഹചര്യങ്ങൾ
```bash
# Switch between tenants
az login --tenant tenant1.onmicrosoft.com
azd auth login --tenant-id "<tenant-1-id>"
# Select an environment configured with tenant 1's subscription
azd env select tenant1-dev
# Deploy to tenant 1
azd up

az login --tenant tenant2.onmicrosoft.com  
azd auth login --tenant-id "<tenant-2-id>"
azd env select tenant2-dev
# Deploy to tenant 2
azd up
```

### സുരക്ഷാ പരിഗണനകൾ

1. **ക്രെഡൻഷ്യൽ സംഭരണം**: സോഴ്‌സ് കോഡിൽ ഒരിക്കലും ക്രെഡൻഷ്യലുകൾ സൂക്ഷിക്കരുത്
2. **പരിധി നിയന്ത്രണം**: സർവീസ് പ്രിൻസിപ്പലുകൾക്ക് ഏറ്റവും കുറഞ്ഞ അനുമതി എന്ന തത്വം പ്രയോഗിക്കുക
3. **ടോക്കൺ റൊട്ടേഷൻ**: സർവീസ് പ്രിൻസിപ്പൽ രഹസ്യങ്ങൾ പതിവായി മാറ്റുക
4. **ഓഡിറ്റ് ട്രെയിൽ**: പ്രാമാണീകരണവും വിന്യാസ പ്രവർത്തനങ്ങളും നിരീക്ഷിക്കുക
5. **നെറ്റ്‌വർക്ക് സുരക്ഷ**: സാധ്യമാകുമ്പോൾ സ്വകാര്യ എൻഡ്‌പോയിന്റുകൾ ഉപയോഗിക്കുക

### പ്രാമാണീകരണ പ്രശ്നപരിഹാരം

```bash
# Debug authentication issues
azd auth login --check-status
az account show
az account get-access-token

# Common diagnostic commands
whoami                          # Current user context
az ad signed-in-user show      # Microsoft Entra ID user details
az group list                  # Test resource access
```

## കമാൻഡ് കണ്ടെത്തൽ

### കണ്ടെത്തൽ
```bash
azd template list              # Browse templates
azd template list --help       # Template discovery options
azd init --help               # Initialization options
```

### പ്രോജക്റ്റ് മാനേജ്‌മെന്റ്
```bash
azd show                     # Project overview
azd env list                # Available environments and selected default
azd config show            # Configuration settings
```

### നിരീക്ഷണം
```bash
azd monitor                  # Open Azure portal monitoring
azd monitor --logs           # View application logs
azd monitor --live           # View live metrics
azd pipeline config          # Set up CI/CD
```

## മികച്ച രീതികൾ

### 1. അർത്ഥവത്തായ പേരുകൾ ഉപയോഗിക്കുക
```bash
# Good
azd env new production-east
azd init --template todo-nodejs-mongo .

# Avoid
azd env new env1
azd init --template template1 .
```

### 2. ടെംപ്ലേറ്റുകൾ പ്രയോജനപ്പെടുത്തുക
- നിലവിലുള്ള ടെംപ്ലേറ്റുകളിൽ നിന്ന് തുടങ്ങുക
- നിങ്ങളുടെ ആവശ്യങ്ങൾക്ക് അനുസരിച്ച് ഇഷ്ടാനുസൃതമാക്കുക
- നിങ്ങളുടെ സ്ഥാപനത്തിനായി വീണ്ടും ഉപയോഗിക്കാവുന്ന ടെംപ്ലേറ്റുകൾ സൃഷ്ടിക്കുക

### 3. പരിതസ്ഥിതികൾ വേർതിരിക്കുക
- വികസനത്തിന് വ്യത്യസ്ത പരിതസ്ഥിതികൾ ഉപയോഗിക്കുക/സ്റ്റേജിംഗ്/പ്രൊഡക്ഷൻ
- പ്രാദേശിക മെഷീനിൽ നിന്ന് നേരിട്ട് പ്രൊഡക്ഷനിലേക്ക് ഒരിക്കലും വിന്യസിക്കരുത്
- CI/പ്രൊഡക്ഷൻ വിന്യാസങ്ങൾക്ക് CD പൈപ്പ്‌ലൈനുകൾ ഉപയോഗിക്കുക

### 4. കോൺഫിഗറേഷൻ മാനേജ്‌മെന്റ്
- രഹസ്യങ്ങൾക്ക് മാനേജ്‌ഡ് ഐഡന്റിറ്റിയും Key Vault-ഉം ഉപയോഗിക്കുക; സാധാരണ `azd env set` മൂല്യങ്ങൾ പ്രാദേശികമായി പ്ലെയിൻ ടെക്സ്റ്റായാണ് സൂക്ഷിക്കുന്നത്
- കോൺഫിഗറേഷൻ പതിപ്പ് നിയന്ത്രണത്തിൽ സൂക്ഷിക്കുക
- പരിതസ്ഥിതിക്ക് അനുസരിച്ചുള്ള ക്രമീകരണങ്ങൾ രേഖപ്പെടുത്തുക

## പഠന പുരോഗതി

### തുടക്കക്കാർ (ആഴ്ച 1-2)
1. azd ഇൻസ്റ്റാൾ ചെയ്ത് പ്രാമാണീകരിക്കുക
2. ലളിതമായ ഒരു ടെംപ്ലേറ്റ് വിന്യസിക്കുക
3. പ്രോജക്റ്റിന്റെ ഘടന മനസ്സിലാക്കുക
4. അടിസ്ഥാന കമാൻഡുകൾ പഠിക്കുക (up, down, deploy)

### ഇടത്തരം (ആഴ്ച 3-4)
1. ടെംപ്ലേറ്റുകൾ ഇഷ്ടാനുസൃതമാക്കുക
2. ഒന്നിലധികം പരിതസ്ഥിതികൾ കൈകാര്യം ചെയ്യുക
3. ഇൻഫ്രാസ്ട്രക്ചർ കോഡ് മനസ്സിലാക്കുക
4. CI സജ്ജമാക്കുക/CD പൈപ്പ്‌ലൈനുകൾ

### ഉന്നതം (ആഴ്ച 5+)
1. ഇഷ്ടാനുസൃത ടെംപ്ലേറ്റുകൾ സൃഷ്ടിക്കുക
2. ഉന്നത ഇൻഫ്രാസ്ട്രക്ചർ മാതൃകകൾ
3. മൾട്ടി-റീജിയൻ വിന്യാസങ്ങൾ
4. എന്റർപ്രൈസ്-നിലവാരത്തിലുള്ള കോൺഫിഗറേഷനുകൾ

## അടുത്ത ഘട്ടങ്ങൾ

**📖 അധ്യായം 1-ലെ പഠനം തുടരുക:**
- [ഇൻസ്റ്റാളേഷനും സജ്ജീകരണവും](installation.md) - azd ഇൻസ്റ്റാൾ ചെയ്ത് കോൺഫിഗർ ചെയ്യുക
- [നിങ്ങളുടെ ആദ്യ പ്രോജക്റ്റ്](first-project.md) - പ്രായോഗിക ട്യൂട്ടോറിയൽ പൂർത്തിയാക്കുക
- [കോൺഫിഗറേഷൻ ഗൈഡ്](../chapter-03-configuration/configuration.md) - ഉന്നത കോൺഫിഗറേഷൻ ഓപ്ഷനുകൾ

**🎯 അടുത്ത അധ്യായത്തിന് തയ്യാറാണോ?**
- [അധ്യായം 2: AI-ആദ്യ വികസനം](../chapter-02-ai-development/microsoft-foundry-integration.md) - AI ആപ്ലിക്കേഷനുകൾ നിർമ്മിക്കാൻ തുടങ്ങുക

## കൂടുതൽ വിഭവങ്ങൾ

- [Azure Developer CLI അവലോകനം](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [ടെംപ്ലേറ്റ് ഗാലറി](https://azure.github.io/awesome-azd/)
- [കമ്മ്യൂണിറ്റി ഉദാഹരണങ്ങൾ](https://github.com/Azure-Samples)

---

## 🙋 പതിവായി ചോദിക്കുന്ന ചോദ്യങ്ങൾ

### പൊതുവായ ചോദ്യങ്ങൾ

**ചോ: AZD-യും Azure CLI-യും തമ്മിലുള്ള വ്യത്യാസം എന്താണ്?**

ഉ: Azure CLI (`az`) ഓരോ Azure ഉറവിടവും കൈകാര്യം ചെയ്യുന്നതിനുള്ളതാണ്. AZD (`azd`) മുഴുവൻ ആപ്ലിക്കേഷനുകളും കൈകാര്യം ചെയ്യുന്നതിനുള്ളതാണ്:

```bash
# Azure CLI - Low-level resource management
az webapp create --name myapp --resource-group rg
az sql server create --name myserver --resource-group rg
# ...many more commands needed

# AZD - Application-level management
azd up  # Deploys entire app with all resources
```

**ഇങ്ങനെ കരുതാം:**
- `az` = ഓരോ ലെഗോ കട്ടയും കൈകാര്യം ചെയ്യുന്നത്
- `azd` = പൂർണ്ണമായ ലെഗോ സെറ്റുകളുമായി പ്രവർത്തിക്കുന്നത്

---

**ചോ: AZD ഉപയോഗിക്കാൻ Bicep അല്ലെങ്കിൽ Terraform അറിയേണ്ടതുണ്ടോ?**

ഉ: ഇല്ല! ടെംപ്ലേറ്റുകളിൽ നിന്ന് തുടങ്ങുക:
```bash
# Use existing template - no IaC knowledge needed
azd init --template todo-nodejs-mongo .
azd up
```

ഇൻഫ്രാസ്ട്രക്ചർ ഇഷ്ടാനുസൃതമാക്കാൻ Bicep പിന്നീട് പഠിക്കാം. പഠിക്കാൻ ടെംപ്ലേറ്റുകൾ പ്രവർത്തിക്കുന്ന ഉദാഹരണങ്ങൾ നൽകുന്നു.

---

**ചോ: AZD ടെംപ്ലേറ്റുകൾ പ്രവർത്തിപ്പിക്കാൻ എത്ര ചെലവാകും?**

ഉ: ചെലവ് മേഖല, SKU, പ്രവർത്തനസമയം, ഡാറ്റാബേസ് മോഡ്, മോഡൽ ഉപയോഗം എന്നിവയെ ആശ്രയിച്ച് മാറും. വികസന പരിതസ്ഥിതി നിഷ്ക്രിയമായിരിക്കുമ്പോഴും ഗണ്യമായ പ്രതിമാസ ചെലവുകൾ ഉണ്ടാക്കാം; എല്ലായിടത്തും ഒരേപോലെയുള്ള $50-150 പരിധി ഉണ്ടെന്ന് കരുതരുത്:

```bash
# Preview resource changes (not prices)
azd provision --preview

# Always cleanup when not using
azd down --force --purge  # Removes all resources
```

**ഉപയോഗപ്രദമായ നിർദേശം:** ലഭ്യമായിടത്ത് സൗജന്യ ടയറുകൾ ഉപയോഗിക്കുക:
- App Service: F1 (സൗജന്യ) ടയർ
- Azure OpenAI: എല്ലാവർക്കും ഉറപ്പുനൽകുന്ന പൊതുവായ പ്രതിമാസ സൗജന്യ ടോക്കൺ അലവൻസ് ഇല്ല; നിലവിലെ മോഡലിന്റെയും ഓഫറിന്റെയും വില പരിശോധിക്കുക
- Cosmos DB: യോഗ്യതയുള്ള, പ്രൊവിഷൻ ചെയ്ത ത്രൂപുട്ട് അക്കൗണ്ടുകൾക്ക് സൗജന്യ ടയർ തിരഞ്ഞെടുക്കാം; സെർവർലെസ് ടെംപ്ലേറ്റുകൾക്ക് ഇത് സ്വയമേവ ബാധകമാകില്ല

---

**ചോ: നിലവിലുള്ള Azure ഉറവിടങ്ങൾക്കൊപ്പം AZD ഉപയോഗിക്കാമോ?**

ഉ: കഴിയും, പക്ഷേ പുതുതായി തുടങ്ങുന്നതാണ് എളുപ്പം. മുഴുവൻ ലൈഫ്‌സൈക്കിളും കൈകാര്യം ചെയ്യുമ്പോഴാണ് AZD ഏറ്റവും നന്നായി പ്രവർത്തിക്കുന്നത്. നിലവിലുള്ള ഉറവിടങ്ങൾക്ക്:

```bash
# Option 1: Import existing resources (advanced)
azd init
# Then modify infra/ to reference existing resources

# Option 2: Start fresh (recommended)
azd init --template "<verified-template-name>" .
azd up  # Creates new environment
```

---

**ചോ: എന്റെ പ്രോജക്റ്റ് സഹപ്രവർത്തകരുമായി എങ്ങനെ പങ്കിടാം?**

ഉ: AZD പ്രോജക്റ്റ് Git-ലേക്ക് കമ്മിറ്റ് ചെയ്യുക (എന്നാൽ .azure ഫോൾഡർ കമ്മിറ്റ് ചെയ്യരുത്):

```bash
# Already in .gitignore by default
.azure/        # Contains secrets and environment data
*.env          # Environment variables

# Team members then:
git clone "<your-repo>"
# Change into the cloned repository before running the remaining commands.
azd auth login
azd env new "<their-name>-dev"
azd up
```

ഒരേ ടെംപ്ലേറ്റുകൾ ഉപയോഗിച്ച് എല്ലാവർക്കും ഒരേ ഇൻഫ്രാസ്ട്രക്ചർ ലഭിക്കും.

---

### പ്രശ്നപരിഹാര ചോദ്യങ്ങൾ

**ചോ: "azd up" പകുതിവഴിയിൽ പരാജയപ്പെട്ടു. എന്ത് ചെയ്യണം?**

ഉ: പിശക് പരിശോധിച്ച് പരിഹരിച്ച ശേഷം വീണ്ടും ശ്രമിക്കുക:

```bash
# Capture detailed diagnostics (redact sensitive values before sharing)
azd up --debug

# Common fixes:

# 1. If quota exceeded:
azd env set AZURE_LOCATION "westus2"  # Try different region

# 2. If resource name conflict:
azd down --force --purge  # Clean slate
azd up  # Retry

# 3. If auth expired:
az login
azd auth login
azd up
```

**ഏറ്റവും സാധാരണമായ പ്രശ്നം:** തെറ്റായ Azure സബ്സ്ക്രിപ്ഷൻ തിരഞ്ഞെടുത്തു
```bash
az account list --output table
az account set --subscription "<correct-subscription>"
azd env set AZURE_SUBSCRIPTION_ID "<correct-subscription-id>"
```

---

**ചോ: വീണ്ടും പ്രൊവിഷൻ ചെയ്യാതെ കോഡ് മാറ്റങ്ങൾ മാത്രം എങ്ങനെ വിന്യസിക്കാം?**

ഉ: ഉപയോഗിക്കുക `azd deploy` ഇതിനുപകരം `azd up`:

```bash
azd up          # First time: provision + deploy (slow)

# Make code changes...

azd deploy      # Subsequent times: deploy only (fast)
```

വേഗതയുടെ താരതമ്യം:
- `azd up`: 10-15 മിനിറ്റ് (ഇൻഫ്രാസ്ട്രക്ചർ പ്രൊവിഷൻ ചെയ്യുന്നു)
- `azd deploy`: 2-5 മിനിറ്റ് (കോഡ് മാത്രം)

---

**ചോ: ഇൻഫ്രാസ്ട്രക്ചർ ടെംപ്ലേറ്റുകൾ ഇഷ്ടാനുസൃതമാക്കാമോ?**

ഉ: കഴിയും! Bicep ഫയലുകൾ എഡിറ്റ് ചെയ്യുക `infra/`:

```bash
# After azd init
cd infra/
code main.bicep  # Edit in VS Code

# Preview changes
azd provision --preview

# Apply changes
azd provision
```

**സൂചന:** ചെറിയ മാറ്റങ്ങളിൽ നിന്ന് തുടങ്ങുക - ആദ്യം SKU-കൾ മാറ്റുക:
```bicep
// infra/main.bicep
sku: {
  name: 'B1'  // Change to 'P1V2' for production
}
```

---

**ചോ: AZD സൃഷ്ടിച്ചതെല്ലാം എങ്ങനെ ഇല്ലാതാക്കാം?**

ഉ: ഒരു കമാൻഡ് എല്ലാ ഉറവിടങ്ങളും നീക്കംചെയ്യും:

```bash
azd down --force --purge

# This deletes:
# - Azure resources/resource groups discovered for the selected environment
# - Supported soft-deleted resources, if purge protection allows
# Local .azure files remain; shared/external resources may remain too.
```

**ഇത്തരം സാഹചര്യങ്ങളിൽ എല്ലായ്പ്പോഴും ഇത് പ്രവർത്തിപ്പിക്കുക:**
- ഒരു ടെംപ്ലേറ്റ് പരീക്ഷിച്ചു കഴിഞ്ഞാൽ
- മറ്റൊരു പ്രോജക്റ്റിലേക്ക് മാറുമ്പോൾ
- പുതുതായി തുടങ്ങണമെങ്കിൽ

**ചെലവ് പരിശോധിക്കുക:** Azure-ൽ ഇല്ലാതാക്കൽ സ്ഥിരീകരിക്കുകയും നിലനിർത്തിയിരിക്കുന്ന/പങ്കിട്ട ഉറവിടങ്ങൾ പരിശോധിക്കുകയും ചെയ്യുക. മുമ്പ് ഉണ്ടായ ചെലവുകൾ തുടർന്നും ബാധകമാണ്.

---

**ചോ: Azure Portal-ൽ അബദ്ധത്തിൽ ഉറവിടങ്ങൾ ഇല്ലാതാക്കിയാൽ എന്തുചെയ്യണം?**

ഉ: AZD-യുടെ നില സമന്വയരഹിതമാകാം. എല്ലാം വൃത്തിയാക്കി പുതുതായി തുടങ്ങാനുള്ള രീതി:

```bash
# 1. Delete remaining resources only if that is your intent
azd down --force --purge

# 2. Start fresh
azd up

# Alternative: Let AZD detect and fix
azd provision  # Will create missing resources
```

---

### ഉന്നത ചോദ്യങ്ങൾ

**ചോ: CI/CD പൈപ്പ്‌ലൈനുകളിൽ AZD ഉപയോഗിക്കാമോ?**

ഉ: കഴിയും! GitHub Actions ഉദാഹരണം:

```yaml
# .github/workflows/deploy.yml
name: Deploy with AZD

on:
  push:
    branches: [main]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Install azd
        run: curl -fsSL https://aka.ms/install-azd.sh | bash
      
      - name: Azure Login
        run: |
          azd auth login \
            --client-id ${{ secrets.AZURE_CLIENT_ID }} \
            --client-secret ${{ secrets.AZURE_CLIENT_SECRET }} \
            --tenant-id ${{ secrets.AZURE_TENANT_ID }}
      
      - name: Deploy
        env:
          AZURE_ENV_NAME: dev
          AZURE_LOCATION: ${{ vars.AZURE_LOCATION }}
          AZURE_SUBSCRIPTION_ID: ${{ vars.AZURE_SUBSCRIPTION_ID }}
        run: azd up --no-prompt
```

---

**ചോ: രഹസ്യങ്ങളും സെൻസിറ്റീവ് ഡാറ്റയും എങ്ങനെ കൈകാര്യം ചെയ്യാം?**

ഉ: Key Vault വ്യക്തമായി ഉപയോഗിക്കുക. `azd env set` സാധാരണ മൂല്യങ്ങൾ പ്രാദേശിക പരിസ്ഥിതി ഫയലിലേക്ക് എഴുതുന്നു; ഇത് സ്വയമേവ വോൾട്ട് സൃഷ്ടിക്കുകയോ റോളുകൾ നൽകുകയോ നിങ്ങളുടെ ആപ്ലിക്കേഷനിലേക്ക് രഹസ്യങ്ങൾ ചേർക്കുകയോ ചെയ്യുന്നില്ല.

```bash
# Interactive: create/select a Key Vault secret and save its reference
azd env set-secret DATABASE_PASSWORD
```

നിങ്ങൾക്ക് ഉചിതമായ വോൾട്ട് അനുമതികൾ വേണം. നിങ്ങളുടെ ഇൻഫ്രാസ്ട്രക്ചർ/ആപ്ലിക്കേഷൻ ഇപ്പോഴും രഹസ്യം അതിന്റെ ഉപഭോക്താവുമായി ബന്ധിപ്പിക്കുകയും റൺടൈം ഐഡന്റിറ്റിക്ക് ആക്‌സസ് നൽകുകയും വേണം. പരിഹരിച്ച രഹസ്യ മൂല്യങ്ങൾ ലോഗുകളിൽ പ്രിന്റ് ചെയ്യരുത്.

**ഒരിക്കലും കമ്മിറ്റ് ചെയ്യരുത്:**
- `.azure/` ഫോൾഡർ (പരിസ്ഥിതി ഡാറ്റ അടങ്ങിയിരിക്കുന്നു)
- `.env` ഫയലുകൾ (പ്രാദേശിക രഹസ്യങ്ങൾ)
- കണക്ഷൻ സ്ട്രിങ്ങുകൾ

---

**ചോ: ഒന്നിലധികം മേഖലകളിലേക്ക് വിന്യസിക്കാമോ?**

ഉ: കഴിയും; ഓരോ മേഖലയ്ക്കും പ്രത്യേകം പരിതസ്ഥിതി സൃഷ്ടിക്കുക:

```bash
# East US environment
azd env new prod-eastus
azd env set AZURE_LOCATION eastus
azd up

# West Europe environment
azd env new prod-westeurope
azd env set AZURE_LOCATION westeurope
azd up

# Each environment is independent
azd env list
```

യഥാർത്ഥ മൾട്ടി-റീജിയൻ ആപ്പുകൾക്കായി, ഒരേസമയം ഒന്നിലധികം മേഖലകളിലേക്ക് വിന്യസിക്കാൻ Bicep ടെംപ്ലേറ്റുകൾ ഇഷ്ടാനുസൃതമാക്കുക.

---

**ചോ: കുടുങ്ങിയാൽ എവിടെ നിന്ന് സഹായം ലഭിക്കും?**

1. **AZD ഡോക്യുമെന്റേഷൻ:** https://learn.microsoft.com/azure/developer/azure-developer-cli/
2. **GitHub പ്രശ്നങ്ങൾ:** https://github.com/Azure/azure-dev/issues
3. **Discord:** [Azure Discord](https://discord.gg/microsoft-azure) - #azure-developer-cli ചാനൽ
4. **Stack Overflow:** ടാഗ് `azure-developer-cli`
5. **ഈ കോഴ്‌സ്:** [പ്രശ്നപരിഹാര ഗൈഡ്](../chapter-07-troubleshooting/common-issues.md)

**ഉപയോഗപ്രദമായ നിർദേശം:** ചോദിക്കുന്നതിന് മുമ്പ് ഇത് പ്രവർത്തിപ്പിക്കുക:
```bash
azd show       # Shows current state
azd version    # Shows your version
```
വേഗത്തിൽ സഹായം ലഭിക്കാൻ നിങ്ങളുടെ ചോദ്യത്തിൽ ഈ വിവരങ്ങൾ ഉൾപ്പെടുത്തുക.

---

## 🎓 അടുത്തത് എന്ത്?

ഇപ്പോൾ AZD-യുടെ അടിസ്ഥാനകാര്യങ്ങൾ നിങ്ങൾക്ക് മനസ്സിലായി. നിങ്ങളുടെ വഴി തിരഞ്ഞെടുക്കുക:

### 🎯 തുടക്കക്കാർക്ക്:
1. **അടുത്തത്:** [ഇൻസ്റ്റാളേഷനും സജ്ജീകരണവും](installation.md) - നിങ്ങളുടെ മെഷീനിൽ AZD ഇൻസ്റ്റാൾ ചെയ്യുക
2. **തുടർന്ന്:** [നിങ്ങളുടെ ആദ്യ പ്രോജക്റ്റ്](first-project.md) - നിങ്ങളുടെ ആദ്യ ആപ്പ് വിന്യസിക്കുക
3. **പരിശീലിക്കുക:** ഈ പാഠത്തിലെ 3 അഭ്യാസങ്ങളും പൂർത്തിയാക്കുക

### 🚀 AI ഡെവലപ്പർമാർക്ക്:
1. **നേരിട്ട് പോകുക:** [അധ്യായം 2: AI-ആദ്യ വികസനം](../chapter-02-ai-development/microsoft-foundry-integration.md)
2. **വിന്യസിക്കുക:** ശൂന്യമായ പ്രോജക്റ്റ് ഡയറക്ടറിയിൽ ഇത് ഉപയോഗിച്ച് തുടങ്ങുക `azd init --template get-started-with-ai-chat .`
3. **പഠിക്കുക:** വിന്യസിക്കുമ്പോൾ തന്നെ നിർമ്മിക്കുക

### 🏗️ പരിചയസമ്പന്നരായ ഡെവലപ്പർമാർക്ക്:
1. **അവലോകനം ചെയ്യുക:** [കോൺഫിഗറേഷൻ ഗൈഡ്](../chapter-03-configuration/configuration.md) - ഉന്നത ക്രമീകരണങ്ങൾ
2. **പര്യവേക്ഷണം ചെയ്യുക:** [കോഡായി ഇൻഫ്രാസ്ട്രക്ചർ](../chapter-04-infrastructure/provisioning.md) - Bicep-ന്റെ വിശദമായ പഠനം
3. **നിർമ്മിക്കുക:** നിങ്ങളുടെ സാങ്കേതിക സ്റ്റാക്കിനായി ഇഷ്ടാനുസൃത ടെംപ്ലേറ്റുകൾ സൃഷ്ടിക്കുക

---

**അധ്യായ നാവിഗേഷൻ:**
- **📚 കോഴ്‌സ് ഹോം**: [തുടക്കക്കാർക്കുള്ള AZD](../../README.md)
- **📖 നിലവിലെ അധ്യായം**: അധ്യായം 1 - അടിത്തറയും ദ്രുതാരംഭവും  
- **⬅️ മുമ്പത്തേത്**: [കോഴ്‌സ് അവലോകനം](../../README.md#-chapter-1-foundation--quick-start)
- **➡️ അടുത്തത്**: [ഇൻസ്റ്റാളേഷനും സജ്ജീകരണവും](installation.md)
- **🚀 അടുത്ത അധ്യായം**: [അധ്യായം 2: AI-ആദ്യ വികസനം](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->