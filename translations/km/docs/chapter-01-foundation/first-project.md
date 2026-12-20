# គម្រោងដំបូងរបស់អ្នក - មេរៀនអនុវត្តផ្ទាល់

**ការរុករកជំពូក:**
- **📚 ទំព័រដើមវគ្គសិក្សា**: [AZD សម្រាប់អ្នកចាប់ផ្តើម](../../README.md)
- **📖 ជំពូកបច្ចុប្បន្ន**: ជំពូកទី 1 - មូលដ្ឋានគ្រឹះ និងការចាប់ផ្តើមរហ័ស
- **⬅️ មុន**: [ការដំឡើង និងការរៀបចំ](installation.md)
- **➡️ បន្ទាប់**: [នាំយកកម្មវិធីផ្ទាល់ខ្លួនរបស់អ្នក](bring-your-own-app.md)
- **🚀 ជំពូកបន្ទាប់**: [ជំពូកទី 2៖ ការអភិវឌ្ឍន៍ដែលផ្តោតលើ AI](../chapter-02-ai-development/microsoft-foundry-integration.md)

## សេចក្តីណែនាំ

សូមស្វាគមន៍មកកាន់គម្រោង Azure Developer CLI ដំបូងរបស់អ្នក! អ្នកនឹងដាក់ឱ្យដំណើរការកម្មវិធីបញ្ជីការងារត្រូវធ្វើដែលមានផ្នែកខាងមុខ React, API Node.js និង Azure Cosmos DB។ គំរូនេះរក្សាឈ្មោះប្រវត្តិសាស្ត្រ `todo-nodejs-mongo`; ហេដ្ឋារចនាសម្ព័ន្ធបច្ចុប្បន្នរបស់វាប្រើ Cosmos DB for NoSQL ដូច្នេះសូមពិនិត្យ README ដែលបានទាញយក និង `infra/` ជាជាងសន្និដ្ឋានពី API មូលដ្ឋានទិន្នន័យតាមឈ្មោះរបស់វា។

> បានពិនិត្យផ្ទៀងផ្ទាត់ដោយផ្អែកលើ `azd 1.37.2` និងគំរូសាធារណៈក្នុងខែវិច្ឆិកា ឆ្នាំ 2026។ ឧទាហរណ៍ខាងក្រោមប្រើ Bash; ការទាញយកទិន្នន័យ JSON ក៏តម្រូវឱ្យមាន `jq`ផងដែរ។ ការដាក់ពង្រាយ Azure មានការគិតថ្លៃ ហើយមិនត្រូវបានអនុវត្តក្នុងអំឡុងពេលពិនិត្យឡើយ។

> **សេចក្តីជូនដំណឹងអំពីគំរូដែលបានរក្សាទុកក្នុងប័ណ្ណសារ (2026-12-10):** ឃ្លាំងខាងក្រៅ `todo-*` ទាំងឡាយ
> ដែលបានប្រើក្នុងការណែនាំប្រវត្តិសាស្ត្រនេះ ឥឡូវត្រូវបានរក្សាទុកក្នុងប័ណ្ណសារ។ ភាពឆបគ្នានៃ/រយៈពេលដំណើរការ
> នៃវត្ថុទាំងនោះ មិនត្រូវបានផ្ទៀងផ្ទាត់ដោយការធ្វើតេស្តគំរូបច្ចុប្បន្នរបស់វគ្គសិក្សានេះទេ។ សម្រាប់
> ការដាក់ពង្រាយដំបូងដែលមានការថែទាំបន្ត សូមអនុវត្តតាមការណែនាំ
> [អំពី Flask API ក្នុងម៉ាស៊ីនមូលដ្ឋាន](../../examples/container-app/simple-flask-api/README.md).
> កុំចាត់ទុកពាក្យបញ្ជាគំរូចាស់ខាងក្រោមជាវិធីដែលបានណែនាំបច្ចុប្បន្នឡើយ។

## គោលដៅសិក្សា

បន្ទាប់ពីបញ្ចប់មេរៀននេះ អ្នកនឹងអាច៖
- ស្ទាត់ជំនាញដំណើរការចាប់ផ្តើមគម្រោង azd ដោយប្រើគំរូ
- យល់ពីរចនាសម្ព័ន្ធគម្រោង និងឯកសារកំណត់រចនាសម្ព័ន្ធរបស់ Azure Developer CLI
- អនុវត្តការដាក់ពង្រាយកម្មវិធីពេញលេញទៅ Azure រួមទាំងការផ្តល់ហេដ្ឋារចនាសម្ព័ន្ធ
- អនុវត្តយុទ្ធសាស្ត្រធ្វើបច្ចុប្បន្នភាពកម្មវិធី និងដាក់ពង្រាយឡើងវិញ
- គ្រប់គ្រងបរិស្ថានច្រើនសម្រាប់ការអភិវឌ្ឍន៍ និងការសាកល្បង
- អនុវត្តការសម្អាតធនធាន និងការគ្រប់គ្រងចំណាយ

## លទ្ធផលសិក្សា

នៅពេលបញ្ចប់ អ្នកនឹងអាច៖
- ចាប់ផ្តើម និងកំណត់រចនាសម្ព័ន្ធគម្រោង azd ពីគំរូដោយឯករាជ្យ
- រុករក និងកែប្រែរចនាសម្ព័ន្ធគម្រោង azd ប្រកបដោយប្រសិទ្ធភាព
- ដាក់ពង្រាយកម្មវិធីពេញលេញទៅ Azure ដោយប្រើពាក្យបញ្ជាតែមួយ
- ដោះស្រាយបញ្ហាដាក់ពង្រាយទូទៅ និងបញ្ហាផ្ទៀងផ្ទាត់អត្តសញ្ញាណ
- គ្រប់គ្រងបរិស្ថាន Azure ច្រើនសម្រាប់ដំណាក់កាលដាក់ពង្រាយផ្សេងៗ
- អនុវត្តលំហូរការងារដាក់ពង្រាយជាបន្តសម្រាប់ការធ្វើបច្ចុប្បន្នភាពកម្មវិធី

## ចាប់ផ្តើម

### បញ្ជីត្រួតពិនិត្យតម្រូវការជាមុន
- ✅ បានដំឡើង Azure Developer CLI ([មគ្គុទ្ទេសក៍ដំឡើង](installation.md))
- ✅ បានបញ្ចប់ការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ AZD ជាមួយ `azd auth login`
- ✅ បានដំឡើង Git លើប្រព័ន្ធរបស់អ្នក
- ✅ Node.js 22 LTS (ឬកំណែដែលគំរូដែលបានទាញយកគាំទ្រ)
- ✅ Visual Studio Code (ណែនាំឱ្យប្រើ)

មុននឹងបន្ត សូមដំណើរការឧបករណ៍ផ្ទៀងផ្ទាត់ការរៀបចំពីថតឫសរបស់ឃ្លាំង៖

**Windows:** `./validate-setup.ps1`

**macOS / Linux:** `bash ./validate-setup.sh`

### ផ្ទៀងផ្ទាត់ការរៀបចំរបស់អ្នក
```bash
# Check azd installation
azd version

# Check AZD authentication
azd auth login --check-status
```

### ផ្ទៀងផ្ទាត់ការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ Azure CLI ជាជម្រើស

```bash
az account show
```

### ពិនិត្យកំណែ Node.js
```bash
node --version
```

## ជំហានទី 1៖ ជ្រើសរើស និងចាប់ផ្តើមគំរូ

តោះចាប់ផ្តើមជាមួយគំរូកម្មវិធីបញ្ជីការងារត្រូវធ្វើដ៏ពេញនិយមមួយ ដែលរួមមានផ្នែកខាងមុខ React និងផ្នែកខាងក្រោយ API Node.js។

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

### តើមានអ្វីកើតឡើង?
- បានទាញយកកូដគំរូទៅថតក្នុងម៉ាស៊ីនរបស់អ្នក
- បានបង្កើតឯកសារ `azure.yaml` ដែលមាននិយមន័យសេវាកម្ម
- បានរៀបចំកូដហេដ្ឋារចនាសម្ព័ន្ធក្នុងថត `infra/` រួចរាល់
- បានបង្កើតការកំណត់រចនាសម្ព័ន្ធបរិស្ថាន

## ជំហានទី 2៖ ស្វែងយល់ពីរចនាសម្ព័ន្ធគម្រោង

តោះពិនិត្យមើលអ្វីដែល azd បានបង្កើតសម្រាប់យើង៖

```bash
# View the project structure
tree /f   # Windows
# or
find . -type f | head -20   # macOS/Linux
```

អ្នកគួរតែឃើញ៖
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

### ឯកសារសំខាន់ៗដែលត្រូវយល់

**azure.yaml** - ចំណុចស្នូលនៃគម្រោង azd របស់អ្នក៖
```bash
# View the project configuration
cat azure.yaml
```

**infra/main.bicep** - និយមន័យហេដ្ឋារចនាសម្ព័ន្ធ៖
```bash
# View the infrastructure code
head -30 infra/main.bicep
```

## ជំហានទី 3៖ កែសម្រួលគម្រោងរបស់អ្នក (ជាជម្រើស)

មុនពេលដាក់ពង្រាយ អ្នកអាចកែសម្រួលកម្មវិធី៖

### កែប្រែផ្នែកខាងមុខ
```bash
# Open the React app component
code src/web/src/layout/header.tsx
```

ធ្វើការផ្លាស់ប្តូរសាមញ្ញមួយ៖
```tsx
// Replace the existing <Text variant="xLarge">ToDo</Text> element
<Text variant="xLarge">My Awesome Todo App</Text>
```

### កំណត់រចនាសម្ព័ន្ធអថេរបរិស្ថាន
```bash
# Set custom environment variables
azd env set WEBSITE_TITLE "My First AZD App"
azd env set API_VERSION "v1.18"
# View all environment variables
azd env get-values
```

តម្លៃផ្ទាល់ខ្លួនទាំងពីរនេះបង្ហាញតែការរក្សាទុកក្នុងមូលដ្ឋានប៉ុណ្ណោះ។ គំរូស្តង់ដារមិនប្រើ `WEBSITE_TITLE` ឬ `API_VERSION`ទេ ដូច្នេះវាមិនផ្លាស់ប្តូរកម្មវិធីឡើយ។ ការកែសម្រួលកូដជាក់លាក់ខាងលើ គឺជាអ្វីដែលផ្លាស់ប្តូរចំណងជើងដែលបង្ហាញ។

## ជំហានទី 4៖ ដាក់ពង្រាយទៅ Azure

ឥឡូវដល់ផ្នែកដ៏រំភើបហើយ គឺដាក់ពង្រាយអ្វីៗទាំងអស់ទៅ Azure!

```bash
# Deploy infrastructure and application
azd up

# This command will:
# 1. Provision Azure resources (App Service, Cosmos DB, etc.)
# 2. Build your application
# 3. Deploy to the provisioned resources
# 4. Display the application URL
```

### តើមានអ្វីកើតឡើងក្នុងអំឡុងពេលដាក់ពង្រាយ?

លំហូរការងារនេះផ្តល់ហេដ្ឋារចនាសម្ព័ន្ធ និងរៀបចំជាកញ្ចប់/រួចដាក់ពង្រាយកូដ។ អាចកែសម្រួលលំដាប់ជាក់លាក់បានតាមរយៈ `workflows.up` ក្នុង `azure.yaml`; គំរូនេះកំណត់ឱ្យផ្តល់ហេដ្ឋារចនាសម្ព័ន្ធ រួចដាក់ពង្រាយ។ កុំសន្មតថាគ្រប់គំរូទាំងអស់មានលំដាប់ដំណាក់កាលដូចគ្នា។

### លទ្ធផលដែលរំពឹងទុក
```
Packaging services (azd package)

SUCCESS: Your up workflow to provision and deploy to Azure completed in 4 minutes 32 seconds.

You can view the resources created under the resource group rg-my-first-azd-app-dev in the Azure portal:
https://portal.azure.com/#@/resource/subscriptions/{subscription-id}/resourceGroups/rg-my-first-azd-app-dev

Navigate to the Todo app at:
https://app-web-abc123def.azurewebsites.net
```

## ជំហានទី 5៖ សាកល្បងកម្មវិធីរបស់អ្នក

### ចូលប្រើកម្មវិធីរបស់អ្នក
ចុច URL ដែលបានផ្តល់ក្នុងលទ្ធផលដាក់ពង្រាយ ឬទាញយកវានៅពេលណាក៏បាន៖
```bash
# Get application endpoints
azd show

# Open the application in your browser
azd show --output json | jq -er '.services.web.ingressUrl'
```

### សាកល្បងកម្មវិធី Todo
1. **បន្ថែមធាតុ Todo** - ចុច "Add Todo" ហើយបញ្ចូលកិច្ចការមួយ
2. **សម្គាល់ថាបានបញ្ចប់** - គូសសម្គាល់កិច្ចការដែលបានបញ្ចប់
3. **លុបធាតុ** - ដក Todo ដែលអ្នកលែងត្រូវការចេញ

### តាមដានកម្មវិធីរបស់អ្នក
```bash
# Open Azure portal for your resources
azd monitor

# View application logs
azd monitor --logs

# View live metrics
azd monitor --live
```

### ✅ ផ្ទៀងផ្ទាត់ការដាក់ពង្រាយរបស់អ្នក

មុនបន្ត សូមពិនិត្យបញ្ជីខ្លីនេះ ដើម្បីបញ្ជាក់ថាអ្វីៗដំណើរការពិតប្រាកដ—កុំសន្មតថា "ការដាក់ពង្រាយបានជោគជ័យ" មានន័យថា "កម្មវិធីដំណើរការ"៖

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

**ការដាក់ពង្រាយត្រូវបានផ្ទៀងផ្ទាត់ នៅពេលដែល:**
- ✅ `azd show` បង្ហាញ URL ចំណុចបញ្ចប់ដែលអាចចូលប្រើបាន
- ✅ URL បើកក្នុងកម្មវិធីរុករករបស់អ្នកដោយគ្មានកំហុស
- ✅ មុខងារសំខាន់ៗដំណើរការ (បន្ថែម/បញ្ចប់/លុប Todo)
- ✅ `azd monitor --logs` បង្ហាញសំណើដែលចូលមកដោយគ្មានកំហុសដែលមិនបានរំពឹងទុក

ប្រសិនបើការត្រួតពិនិត្យណាមួយបរាជ័យ សូមទៅកាន់ [ជំពូកទី 7៖ ការដោះស្រាយបញ្ហា](../chapter-07-troubleshooting/README.md).

## ជំហានទី 6៖ ធ្វើការផ្លាស់ប្តូរ និងដាក់ពង្រាយឡើងវិញ

តោះធ្វើការផ្លាស់ប្តូរមួយ ហើយមើលថាតើការធ្វើបច្ចុប្បន្នភាពងាយស្រួលប៉ុណ្ណា៖

### កែប្រែ API
```bash
# Edit the API code
code src/api/src/routes/lists.ts
```

បន្ថែមបឋមកថាចម្លើយតបផ្ទាល់ខ្លួន៖
```javascript
// Find a route handler and add:
res.header('X-Powered-By', 'Azure Developer CLI');
```

### ដាក់ពង្រាយតែការផ្លាស់ប្តូរកូដប៉ុណ្ណោះ
```bash
# Deploy only the application code (skip infrastructure)
azd deploy

# This is much faster than 'azd up' since infrastructure already exists
```

## ជំហានទី 7៖ គ្រប់គ្រងបរិស្ថានច្រើន

បង្កើតបរិស្ថានសាកល្បង ដើម្បីសាកល្បងការផ្លាស់ប្តូរមុនដាក់ឱ្យប្រើប្រាស់ជាផ្លូវការ៖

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

### ការប្រៀបធៀបបរិស្ថាន
```bash
# View dev environment
azd env select dev
azd show

# View staging environment  
azd env select staging
azd show
```

## ជំហានទី 8៖ សម្អាតធនធាន

ពេលអ្នកសាកល្បងរួច សូមសម្អាតធនធាន ដើម្បីជៀសវាងការគិតថ្លៃបន្ត៖

```bash
# Review and delete BOTH environments created in this tutorial
azd down --environment dev
azd down --environment staging

# Automation alternative for a selected disposable environment:
# azd down --environment dev --force --purge
# --purge affects supported soft-deleted Azure resources, not local .azure files.
```

## កម្មវិធីស្តង់ដារ ទល់នឹង កម្មវិធីប្រើ AI៖ លំហូរការងារដូចគ្នា

អ្នកទើបដាក់ពង្រាយកម្មវិធីគេហទំព័របែបប្រពៃណីមួយ។ ប៉ុន្តែចុះបើអ្នកចង់ដាក់ពង្រាយកម្មវិធីដែលប្រើ AI វិញ—ឧទាហរណ៍ កម្មវិធីជជែកដែលដំណើរការដោយ Microsoft Foundry Models?

ដំណឹងល្អគឺ៖ **លំហូរការងារដូចគ្នាបេះបិទ.**

| ជំហាន | កម្មវិធី Todo ស្តង់ដារ | កម្មវិធីជជែក AI |
|------|-----------------|-------------|
| ចាប់ផ្តើម (ថតទទេ) | `azd init --template todo-nodejs-mongo .` | `azd init --template azure-search-openai-demo .` |
| ផ្ទៀងផ្ទាត់អត្តសញ្ញាណ | `azd auth login` | `azd auth login` |
| ដាក់ពង្រាយ | `azd up` | `azd up` |
| តាមដាន | `azd monitor` | `azd monitor` |
| សម្អាត | `azd down --force --purge` | `azd down --force --purge` |

ពាក្យបញ្ជាវដ្តជីវិតគឺដូចគ្នា ប៉ុន្តែតម្រូវការជាមុនខុសគ្នា។ គំរូ AI អាចត្រូវការសិទ្ធិចូលប្រើម៉ូដែល កូតាតាមតំបន់ ការបញ្ចូលទិន្នន័យ និងការកំណត់រចនាសម្ព័ន្ធបន្ថែម។ សូមអាន README របស់វាមុនដាក់ពង្រាយ; `azd up` មិនអាចផ្តល់សិទ្ធិ ឬកូតាដែលខ្វះបានទេ។

នេះគឺជាគោលការណ៍ស្នូលរបស់ azd៖ **លំហូរការងារតែមួយ សម្រាប់បន្ទុកការងារគ្រប់ប្រភេទ.** ជំនាញដែលអ្នកបានអនុវត្តក្នុងមេរៀននេះ—ការចាប់ផ្តើម ការដាក់ពង្រាយ ការតាមដាន ការដាក់ពង្រាយឡើងវិញ និងការសម្អាត—អនុវត្តបានដូចគ្នាចំពោះកម្មវិធី និងភ្នាក់ងារ AI។

---

## អ្វីដែលអ្នកបានរៀន

អបអរសាទរ! អ្នកបានសម្រេចដោយជោគជ័យនូវ៖
- ✅ ចាប់ផ្តើមគម្រោង azd ពីគំរូ
- ✅ ស្វែងយល់ពីរចនាសម្ព័ន្ធគម្រោង និងឯកសារសំខាន់ៗ
- ✅ ដាក់ពង្រាយកម្មវិធីពេញលេញទៅ Azure
- ✅ កែប្រែកូដ និងដាក់ពង្រាយឡើងវិញ
- ✅ គ្រប់គ្រងបរិស្ថានច្រើន
- ✅ សម្អាតធនធាន

## 🎯 លំហាត់ផ្ទៀងផ្ទាត់ជំនាញ

### លំហាត់ទី 1៖ ដាក់ពង្រាយគំរូផ្សេង (15 នាទី)
**គោលដៅ**: បង្ហាញជំនាញលើ azd init និងលំហូរការងារដាក់ពង្រាយ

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

**លក្ខខណ្ឌជោគជ័យ:**
- [ ] កម្មវិធីដាក់ពង្រាយដោយគ្មានកំហុស
- [ ] អាចចូលប្រើ URL កម្មវិធីក្នុងកម្មវិធីរុករក
- [ ] កម្មវិធីដំណើរការបានត្រឹមត្រូវ (បន្ថែម/លុប Todo)
- [ ] បានសម្អាតធនធានទាំងអស់ដោយជោគជ័យ

### លំហាត់ទី 2៖ កែសម្រួលការកំណត់រចនាសម្ព័ន្ធ (20 នាទី)
**គោលដៅ**: អនុវត្តការរក្សាទុកតម្លៃបរិស្ថានក្នុងមូលដ្ឋាន ដោយមិនច្រឡំថាជាការកំណត់រចនាសម្ព័ន្ធពេលដំណើរការ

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

**លក្ខខណ្ឌជោគជ័យ:**
- [ ] បានបង្កើតបរិស្ថានផ្ទាល់ខ្លួនដោយជោគជ័យ
- [ ] បានកំណត់ និងអាចទាញយកអថេរបរិស្ថាន
- [ ] `azd env get-value APP_TITLE` បង្ហាញ `My Custom Todo App`
- [ ] អាចពន្យល់ថាហេតុអ្វីតម្លៃទាំងនេះមិនផ្លាស់ប្តូរកម្មវិធីស្តង់ដារ លុះត្រាតែកូដ/ឬហេដ្ឋារចនាសម្ព័ន្ធប្រើប្រាស់វា

### លំហាត់ទី 3៖ លំហូរការងារបរិស្ថានច្រើន (25 នាទី)
**គោលដៅ**: ស្ទាត់ជំនាញការគ្រប់គ្រងបរិស្ថាន និងយុទ្ធសាស្ត្រដាក់ពង្រាយ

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

**លក្ខខណ្ឌជោគជ័យ:**
- [ ] បានបង្កើតបរិស្ថានពីរដែលមានការកំណត់រចនាសម្ព័ន្ធខុសគ្នា
- [ ] បានដាក់ពង្រាយបរិស្ថានទាំងពីរដោយជោគជ័យ
- [ ] អាចប្តូររវាងបរិស្ថានដោយប្រើ `azd env select`
- [ ] អថេរបរិស្ថានខុសគ្នារវាងបរិស្ថាននីមួយៗ
- [ ] បានសម្អាតបរិស្ថានទាំងពីរដោយជោគជ័យ

## 📊 វឌ្ឍនភាពរបស់អ្នក

**ពេលវេលាដែលបានវិនិយោគ**: ~60-90 នាទី  
**ជំនាញដែលទទួលបាន**:
- ✅ ការចាប់ផ្តើមគម្រោងដោយផ្អែកលើគំរូ
- ✅ ការផ្តល់ធនធាន Azure
- ✅ លំហូរការងារដាក់ពង្រាយកម្មវិធី
- ✅ ការគ្រប់គ្រងបរិស្ថាន
- ✅ ការគ្រប់គ្រងការកំណត់រចនាសម្ព័ន្ធ
- ✅ ការសម្អាតធនធាន និងការគ្រប់គ្រងចំណាយ

**កម្រិតបន្ទាប់**: អ្នករួចរាល់សម្រាប់ [មគ្គុទ្ទេសក៍ការកំណត់រចនាសម្ព័ន្ធ](../chapter-03-configuration/configuration.md) ដើម្បីស្វែងយល់អំពីលំនាំកំណត់រចនាសម្ព័ន្ធកម្រិតខ្ពស់!

## ការដោះស្រាយបញ្ហាទូទៅ

### កំហុសផ្ទៀងផ្ទាត់អត្តសញ្ញាណ
```bash
# Re-authenticate with azd (az login does not refresh azd's default credentials)
azd auth login

# Verify the selected environment's subscription
azd env get-value AZURE_SUBSCRIPTION_ID
```

### ការដាក់ពង្រាយបរាជ័យ
```bash
# Enable debug logging
azd up --debug

# View application logs in Azure
azd monitor --logs

# For Container Apps, use Azure CLI:
# az containerapp logs show --name <app-name> --resource-group <rg-name> --follow
```

### ឈ្មោះធនធានមានជម្លោះ
```bash
# Use a unique environment name
azd env new dev-$(whoami)-$(date +%s)
```

### ច្រក/បញ្ហាបណ្តាញ
```bash
# Check if ports are available
netstat -an | grep :3000
netstat -an | grep :3100
```

## ជំហានបន្ទាប់

ឥឡូវអ្នកបានបញ្ចប់គម្រោងដំបូងរបស់អ្នកហើយ សូមស្វែងយល់អំពីប្រធានបទកម្រិតខ្ពស់ទាំងនេះ៖

### 1. កែសម្រួលហេដ្ឋារចនាសម្ព័ន្ធ
- [ហេដ្ឋារចនាសម្ព័ន្ធជាកូដ](../chapter-04-infrastructure/provisioning.md)
- [បន្ថែមហេដ្ឋារចនាសម្ព័ន្ធមូលដ្ឋានទិន្នន័យ](../chapter-04-infrastructure/provisioning.md#%EF%B8%8F-database-provisioning)

### 2. រៀបចំ CI/CD
- [មគ្គុទ្ទេសក៍ការដាក់ពង្រាយ](../chapter-04-infrastructure/deployment-guide.md) - លំហូរការងារ CI/CD ពេញលេញ
- [ឯកសារ Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/configure-devops-pipeline) - ការកំណត់រចនាសម្ព័ន្ធ Pipeline

### 3. វិធីសាស្ត្រល្អបំផុតសម្រាប់ផលិតកម្ម
- [មគ្គុទ្ទេសក៍ការដាក់ពង្រាយ](../chapter-04-infrastructure/deployment-guide.md) - សុវត្ថិភាព ដំណើរការ និងការតាមដាន

### 4. ស្វែងយល់ពីគំរូបន្ថែម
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

## ធនធានបន្ថែម

### សម្ភារៈសិក្សា
- [ឯកសារ Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [មជ្ឈមណ្ឌលស្ថាបត្យកម្ម Azure](https://learn.microsoft.com/en-us/azure/architecture/)
- [ក្របខ័ណ្ឌ Azure Well-Architected](https://learn.microsoft.com/en-us/azure/well-architected/)

### សហគមន៍ និងការគាំទ្រ
- [GitHub របស់ Azure Developer CLI](https://github.com/Azure/azure-dev)
- [សហគមន៍អ្នកអភិវឌ្ឍន៍ Azure](https://techcommunity.microsoft.com/t5/azure-developer-community/ct-p/AzureDevCommunity)
- [Stack Overflow - azure-developer-cli](https://stackoverflow.com/questions/tagged/azure-developer-cli)

### គំរូ និងឧទាហរណ៍
- [វិចិត្រសាលគំរូផ្លូវការ](https://azure.github.io/awesome-azd/)
- [ការរួមចំណែកគំរូពីសហគមន៍](https://github.com/Azure/awesome-azd)
- [ប្រភពគំរូ Todo](https://github.com/Azure-Samples/todo-nodejs-mongo)

---

**អបអរសាទរចំពោះការបញ្ចប់គម្រោង azd ដំបូងរបស់អ្នក!** ឥឡូវអ្នកត្រៀមខ្លួនរួចរាល់ដើម្បីបង្កើត និងដាក់ពង្រាយកម្មវិធីដ៏អស្ចារ្យនៅលើ Azure ដោយមានទំនុកចិត្តហើយ។

---

**ការរុករកជំពូក:**
- **📚 ទំព័រដើមវគ្គសិក្សា**: [AZD សម្រាប់អ្នកចាប់ផ្តើម](../../README.md)
- **📖 ជំពូកបច្ចុប្បន្ន**: ជំពូកទី 1 - មូលដ្ឋានគ្រឹះ និងការចាប់ផ្តើមរហ័ស
- **⬅️ មុន**: [ការដំឡើង និងការរៀបចំ](installation.md)
- **➡️ បន្ទាប់**: [នាំយកកម្មវិធីផ្ទាល់ខ្លួនរបស់អ្នក](bring-your-own-app.md)
- **🚀 ជំពូកបន្ទាប់**: [ជំពូកទី 2៖ ការអភិវឌ្ឍន៍ដែលផ្តោតលើ AI](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->