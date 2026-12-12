# သင့်ပထမဆုံး Project - လက်တွေ့သင်ခန်းစာ

**အခန်းသို့ သွားရန်:**
- **📚 သင်တန်းပင်မစာမျက်နှာ**: [စတင်လေ့လာသူများအတွက် AZD](../../README.md)
- **📖 လက်ရှိအခန်း**: အခန်း ၁ - အခြေခံနှင့် အမြန်စတင်ခြင်း
- **⬅️ ယခင်**: [တပ်ဆင်ခြင်းနှင့် စနစ်ထည့်သွင်းခြင်း](installation.md)
- **➡️ နောက်တစ်ခု**: [သင့်ကိုယ်ပိုင် App ကို ယူလာပါ](bring-your-own-app.md)
- **🚀 နောက်အခန်း**: [အခန်း ၂: AI ကို ဦးစားပေးသော ဖွံ့ဖြိုးတည်ဆောက်မှု](../chapter-02-ai-development/microsoft-foundry-integration.md)

## မိတ်ဆက်

သင့်ရဲ့ ပထမဆုံး Azure Developer CLI project မှ ကြိုဆိုပါတယ်! React frontend၊ Node.js API နှင့် Azure Cosmos DB ပါဝင်သော todo application တစ်ခုကို deploy လုပ်ပါမည်။ Template သည် ယခင်က အသုံးပြုခဲ့သော အမည် `todo-nodejs-mongo`ကို ဆက်လက်ထိန်းသိမ်းထားသော်လည်း၊ လက်ရှိ infrastructure တွင် NoSQL အတွက် Cosmos DB ကို အသုံးပြုထားသည်။ ထို့ကြောင့် ဒေါင်းလုဒ်လုပ်ထားသော README နှင့် `infra/` ကို စစ်ဆေးပြီး အမည်ကိုကြည့်၍ database API ကို မခန့်မှန်းပါနှင့်။

> စစ်ဆေးသုံးသပ်ထားသည် `azd 1.37.2` နှင့် အများပြည်သူသုံး template ကို ၂၀၂၆ နိုဝင်ဘာလတွင် စစ်ဆေးခဲ့သည်။ အောက်ပါဥပမာများတွင် Bash ကို သုံးထားပြီး JSON အချက်အလက်ထုတ်ယူရန်လည်း `jq`လိုအပ်သည်။ Azure တွင် deploy လုပ်ပါက ကုန်ကျစရိတ်ရှိနိုင်ပြီး၊ ဤစစ်ဆေးမှုအတွင်း deploy မလုပ်ခဲ့ပါ။

> **သိမ်းဆည်းထားသော Template အကြောင်း အသိပေးချက် (2026-12-10):** ပြင်ပရှိ `todo-*` repository များ
> ကို ဤသမိုင်းဝင် လမ်းညွှန်တွင် အသုံးပြုထားသော်လည်း ယခုအခါ archive လုပ်ထားပါပြီ။ ၎င်းတို့၏ dependency/runtime
> နှင့် ကိုက်ညီမှုကို ဤသင်တန်း၏ လက်ရှိ sample စမ်းသပ်မှုများတွင် အတည်မပြုထားပါ။ ပထမဆုံး deploy လုပ်ရာတွင် ထိန်းသိမ်းမွမ်းမံနေသော နည်းလမ်းကို အသုံးပြုရန်
> ကို လိုက်နာပါ။
> [ဒေသတွင်း Flask API လမ်းညွှန်](../../examples/container-app/simple-flask-api/README.md).
> အောက်ပါ template command အဟောင်းများကို လက်ရှိအကြံပြုထားသော နည်းလမ်းဟု မယူဆပါနှင့်။

## သင်ယူမှု ရည်မှန်းချက်များ

ဤသင်ခန်းစာကို ပြီးဆုံးပါက သင်သည်-
- Template များကို အသုံးပြု၍ azd project စတင်သတ်မှတ်သည့် လုပ်ငန်းစဉ်ကို ကျွမ်းကျင်စွာ လုပ်ဆောင်နိုင်မည်
- Azure Developer CLI project ဖွဲ့စည်းပုံနှင့် configuration ဖိုင်များကို နားလည်နိုင်မည်
- Infrastructure ကို တည်ဆောက်ပေးခြင်းအပါအဝင် application ကို Azure သို့ အပြည့်အဝ deploy လုပ်နိုင်မည်
- Application အပ်ဒိတ်နှင့် ပြန်လည် deploy လုပ်သည့် နည်းဗျူဟာများကို အကောင်အထည်ဖော်နိုင်မည်
- ဖွံ့ဖြိုးရေးနှင့် staging အတွက် ပတ်ဝန်းကျင်အမျိုးမျိုးကို စီမံနိုင်မည်
- Resource များကို ရှင်းလင်းခြင်းနှင့် ကုန်ကျစရိတ် စီမံခန့်ခွဲခြင်းဆိုင်ရာ လုပ်ထုံးလုပ်နည်းများကို အသုံးချနိုင်မည်

## သင်ယူမှု ရလဒ်များ

သင်ခန်းစာပြီးဆုံးပါက သင်သည်-
- Template များမှ azd project များကို ကိုယ်တိုင် စတင်သတ်မှတ်ပြီး configure လုပ်နိုင်မည်
- azd project ဖွဲ့စည်းပုံများကို ထိရောက်စွာ လေ့လာအသုံးပြုပြီး ပြင်ဆင်နိုင်မည်
- Command တစ်ခုတည်းဖြင့် full-stack application များကို Azure သို့ deploy လုပ်နိုင်မည်
- ဖြစ်လေ့ရှိသော deployment ပြဿနာများနှင့် authentication ပြဿနာများကို ဖြေရှင်းနိုင်မည်
- Deployment အဆင့်အမျိုးမျိုးအတွက် Azure ပတ်ဝန်းကျင်များစွာကို စီမံနိုင်မည်
- Application အပ်ဒိတ်များအတွက် continuous deployment လုပ်ငန်းစဉ်များကို အကောင်အထည်ဖော်နိုင်မည်

## စတင်ခြင်း

### လိုအပ်ချက်များ စစ်ဆေးရန်စာရင်း
- ✅ Azure Developer CLI ကို တပ်ဆင်ပြီးဖြစ်ရမည် ([တပ်ဆင်ခြင်း လမ်းညွှန်](installation.md))
- ✅ AZD authentication ကို ပြီးစီးထားရမည် `azd auth login`
- ✅ သင့်စနစ်တွင် Git တပ်ဆင်ထားရမည်
- ✅ Node.js 22 LTS (သို့မဟုတ် ဒေါင်းလုဒ်လုပ်ထားသော template က လိုအပ်သည့် ပံ့ပိုးထားသော version တစ်ခု)
- ✅ Visual Studio Code (အကြံပြုထားသည်)

ဆက်မလုပ်မီ repository ၏ root မှ setup validator ကို run လုပ်ပါ-

**Windows:** `./validate-setup.ps1`

**macOS / Linux:** `bash ./validate-setup.sh`

### သင့်စနစ်ထည့်သွင်းမှုကို အတည်ပြုပါ
```bash
# Check azd installation
azd version

# Check AZD authentication
azd auth login --check-status
```

### ရွေးချယ်နိုင်သော Azure CLI authentication ကို အတည်ပြုပါ

```bash
az account show
```

### Node.js version ကို စစ်ဆေးပါ
```bash
node --version
```

## အဆင့် ၁: Template တစ်ခုကို ရွေးချယ်ပြီး စတင်သတ်မှတ်ပါ

React frontend နှင့် Node.js API backend ပါဝင်သော လူကြိုက်များသည့် todo application template တစ်ခုဖြင့် စတင်ကြပါစို့။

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

### ယခု ဘာတွေဖြစ်သွားသလဲ။
- Template code ကို သင့်စက်တွင်း directory သို့ ဒေါင်းလုဒ်လုပ်ခဲ့သည်
- service သတ်မှတ်ချက်များပါဝင်သည့် `azure.yaml` ဖိုင်တစ်ခုကို ဖန်တီးခဲ့သည်
- Infrastructure code ကို `infra/` directory တွင် ထည့်သွင်းသတ်မှတ်ခဲ့သည်
- ပတ်ဝန်းကျင် configuration တစ်ခုကို ဖန်တီးခဲ့သည်

## အဆင့် ၂: Project ဖွဲ့စည်းပုံကို လေ့လာပါ

azd က ကျွန်ုပ်တို့အတွက် ဖန်တီးပေးထားသည်များကို စစ်ဆေးကြည့်ကြပါစို့-

```bash
# View the project structure
tree /f   # Windows
# or
find . -type f | head -20   # macOS/Linux
```

အောက်ပါတို့ကို တွေ့ရပါမည်-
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

### နားလည်ထားရမည့် အဓိကဖိုင်များ

**azure.yaml** - သင့် azd project ၏ အဓိကအချက်-
```bash
# View the project configuration
cat azure.yaml
```

**infra/main.bicep** - Infrastructure သတ်မှတ်ချက်-
```bash
# View the infrastructure code
head -30 infra/main.bicep
```

## အဆင့် ၃: သင့် Project ကို စိတ်ကြိုက်ပြင်ဆင်ပါ (ရွေးချယ်နိုင်သည်)

Deploy မလုပ်မီ application ကို စိတ်ကြိုက်ပြင်ဆင်နိုင်သည်-

### Frontend ကို ပြင်ဆင်ပါ
```bash
# Open the React app component
code src/web/src/layout/header.tsx
```

ရိုးရှင်းသော ပြောင်းလဲမှုတစ်ခု ပြုလုပ်ပါ-
```tsx
// Replace the existing <Text variant="xLarge">ToDo</Text> element
<Text variant="xLarge">My Awesome Todo App</Text>
```

### ပတ်ဝန်းကျင် Variable များကို Configure လုပ်ပါ
```bash
# Set custom environment variables
azd env set WEBSITE_TITLE "My First AZD App"
azd env set API_VERSION "v1.18"
# View all environment variables
azd env get-values
```

ဤစိတ်ကြိုက်တန်ဖိုးနှစ်ခုသည် စက်တွင်းတွင် သိမ်းဆည်းထားခြင်းကိုသာ ပြသသည်။ မူလ template သည် `WEBSITE_TITLE` သို့မဟုတ် `API_VERSION`ကို အသုံးမပြုသောကြောင့် ၎င်းတို့က app ကို မပြောင်းလဲစေပါ။ အထက်တွင် ဖော်ပြထားသော source ကို တိတိကျကျ ပြင်ဆင်ခြင်းကသာ ပြသထားသော ခေါင်းစဉ်ကို ပြောင်းလဲစေသည်။

## အဆင့် ၄: Azure သို့ Deploy လုပ်ပါ

ယခု စိတ်လှုပ်ရှားစရာအပိုင်းဖြစ်သည့် အရာအားလုံးကို Azure သို့ deploy လုပ်ကြပါစို့!

```bash
# Deploy infrastructure and application
azd up

# This command will:
# 1. Provision Azure resources (App Service, Cosmos DB, etc.)
# 2. Build your application
# 3. Deploy to the provisioned resources
# 4. Display the application URL
```

### Deployment လုပ်နေစဉ် ဘာတွေဖြစ်သလဲ။

ဤလုပ်ငန်းစဉ်သည် infrastructure ကို တည်ဆောက်ပေးပြီး/ကို package လုပ်ကာ deploy လုပ်သည်။ အစီအစဉ်အတိအကျကို `workflows.up` ရှိ `azure.yaml`တွင် စိတ်ကြိုက်ပြင်ဆင်နိုင်သည်။ ဤ template တွင် provision ပြီးနောက် deploy လုပ်ရန် သတ်မှတ်ထားသည်။ Template အားလုံးတွင် အဆင့်အစီအစဉ်တစ်မျိုးတည်းရှိမည်ဟု မယူဆပါနှင့်။

### မျှော်မှန်းထားသော ရလဒ်
```
Packaging services (azd package)

SUCCESS: Your up workflow to provision and deploy to Azure completed in 4 minutes 32 seconds.

You can view the resources created under the resource group rg-my-first-azd-app-dev in the Azure portal:
https://portal.azure.com/#@/resource/subscriptions/{subscription-id}/resourceGroups/rg-my-first-azd-app-dev

Navigate to the Todo app at:
https://app-web-abc123def.azurewebsites.net
```

## အဆင့် ၅: သင့် Application ကို စမ်းသပ်ပါ

### သင့် Application ကို ဝင်ရောက်အသုံးပြုပါ
Deployment output တွင် ဖော်ပြထားသော URL ကို နှိပ်ပါ၊ သို့မဟုတ် အချိန်မရွေး ရယူနိုင်သည်-
```bash
# Get application endpoints
azd show

# Open the application in your browser
azd show --output json | jq -er '.services.web.ingressUrl'
```

### Todo App ကို စမ်းသပ်ပါ
1. **Todo item တစ်ခု ထည့်ပါ** - "Add Todo" ကို နှိပ်ပြီး လုပ်ဆောင်စရာတစ်ခု ရိုက်ထည့်ပါ
2. **ပြီးစီးကြောင်း မှတ်သားပါ** - ပြီးစီးသွားသော item များကို အမှန်ခြစ်ပါ
3. **Item များကို ဖျက်ပါ** - မလိုအပ်တော့သော todo များကို ဖယ်ရှားပါ

### သင့် Application ကို စောင့်ကြည့်ပါ
```bash
# Open Azure portal for your resources
azd monitor

# View application logs
azd monitor --logs

# View live metrics
azd monitor --live
```

### ✅ သင့် Deployment ကို အတည်ပြုပါ

ဆက်မလုပ်မီ အရာအားလုံး အမှန်တကယ် အလုပ်လုပ်ကြောင်း အတည်ပြုရန် ဤတိုတောင်းသော စစ်ဆေးစာရင်းကို လုပ်ဆောင်ပါ—"deploy အောင်မြင်သည်" ဆိုသည်မှာ "app အလုပ်လုပ်သည်" ဟု မယူဆပါနှင့်-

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

**Deployment ကို အတည်ပြုနိုင်ရန်:**
- ✅ `azd show` အသုံးပြုနိုင်သော endpoint URL ကို စာရင်းပြုစုထားရမည်
- ✅ URL ကို browser တွင် ဖွင့်ရာ၌ အမှားမရှိရ
- ✅ အဓိကလုပ်ဆောင်ချက်များ အလုပ်လုပ်ရမည် (ထည့်ခြင်း/ပြီးစီးခြင်း/todo တစ်ခု ဖျက်ခြင်း)
- ✅ `azd monitor --logs` မမျှော်လင့်ထားသော အမှားများမရှိဘဲ request များ ဝင်လာကြောင်း ပြသရမည်

စစ်ဆေးမှုတစ်ခုခု မအောင်မြင်ပါက [အခန်း ၇: ပြဿနာဖြေရှင်းခြင်း](../chapter-07-troubleshooting/README.md).

## အဆင့် ၆: ပြောင်းလဲမှုများ ပြုလုပ်ပြီး ပြန်လည် Deploy လုပ်ပါ

ပြောင်းလဲမှုတစ်ခု ပြုလုပ်ပြီး အပ်ဒိတ်လုပ်ရန် မည်မျှလွယ်ကူသည်ကို ကြည့်ကြပါစို့-

### API ကို ပြင်ဆင်ပါ
```bash
# Edit the API code
code src/api/src/routes/lists.ts
```

စိတ်ကြိုက် response header တစ်ခု ထည့်ပါ-
```javascript
// Find a route handler and add:
res.header('X-Powered-By', 'Azure Developer CLI');
```

### Code ပြောင်းလဲမှုများကိုသာ Deploy လုပ်ပါ
```bash
# Deploy only the application code (skip infrastructure)
azd deploy

# This is much faster than 'azd up' since infrastructure already exists
```

## အဆင့် ၇: ပတ်ဝန်းကျင်အမျိုးမျိုးကို စီမံပါ

Production မတိုင်မီ ပြောင်းလဲမှုများကို စမ်းသပ်ရန် staging ပတ်ဝန်းကျင်တစ်ခု ဖန်တီးပါ-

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

### ပတ်ဝန်းကျင်များကို နှိုင်းယှဉ်ခြင်း
```bash
# View dev environment
azd env select dev
azd show

# View staging environment  
azd env select staging
azd show
```

## အဆင့် ၈: Resource များကို ရှင်းလင်းပါ

စမ်းသပ်လုပ်ဆောင်ခြင်း ပြီးဆုံးပါက ဆက်လက်ဖြစ်ပေါ်နေမည့် ကုန်ကျစရိတ်များကို ရှောင်ရှားရန် ရှင်းလင်းပါ-

```bash
# Review and delete BOTH environments created in this tutorial
azd down --environment dev
azd down --environment staging

# Automation alternative for a selected disposable environment:
# azd down --environment dev --force --purge
# --purge affects supported soft-deleted Azure resources, not local .azure files.
```

## ရိုးရိုး App နှင့် AI သုံး App: လုပ်ငန်းစဉ်တူညီသည်

သင်သည် ရိုးရာ web application တစ်ခုကို deploy လုပ်ပြီးပါပြီ။ သို့သော် Microsoft Foundry Models ကို နောက်ခံအဖြစ် အသုံးပြုသော chat application ကဲ့သို့ AI သုံး app တစ်ခုကို deploy လုပ်လိုပါက မည်သို့နည်း။

သတင်းကောင်းမှာ- **လုပ်ငန်းစဉ်သည် တူညီသည်.**

| အဆင့် | ရိုးရိုး Todo App | AI Chat App |
|------|-----------------|-------------|
| စတင်သတ်မှတ်ခြင်း (ဗလာ directory) | `azd init --template todo-nodejs-mongo .` | `azd init --template azure-search-openai-demo .` |
| Authentication ပြုလုပ်ခြင်း | `azd auth login` | `azd auth login` |
| Deploy လုပ်ခြင်း | `azd up` | `azd up` |
| စောင့်ကြည့်ခြင်း | `azd monitor` | `azd monitor` |
| ရှင်းလင်းခြင်း | `azd down --force --purge` | `azd down --force --purge` |

Lifecycle command များသည် တူညီသော်လည်း လိုအပ်ချက်များမှာ မတူပါ။ AI template တစ်ခုတွင် model အသုံးပြုခွင့်၊ ဒေသဆိုင်ရာ quota၊ ဒေတာသွင်းယူမှုနှင့် အပို configuration များ လိုအပ်နိုင်သည်။ Deploy မလုပ်မီ ၎င်း၏ README ကို ဖတ်ပါ။ `azd up` သည် လိုအပ်နေသော ခွင့်ပြုချက်များ သို့မဟုတ် quota ကို ဖြည့်ဆည်းပေးနိုင်မည် မဟုတ်ပါ။

ဤသည်မှာ azd ၏ အဓိကမူဖြစ်သည်- **လုပ်ငန်းစဉ်တစ်ခု၊ မည်သည့် workload မဆို.** ဤသင်ခန်းစာတွင် လေ့ကျင့်ခဲ့သော ကျွမ်းကျင်မှုများဖြစ်သည့် စတင်သတ်မှတ်ခြင်း၊ deploy လုပ်ခြင်း၊ စောင့်ကြည့်ခြင်း၊ ပြန်လည် deploy လုပ်ခြင်းနှင့် ရှင်းလင်းခြင်းတို့ကို AI application များနှင့် agent များတွင်လည်း တူညီစွာ အသုံးချနိုင်သည်။

---

## သင်ယူခဲ့သည့်အရာများ

ဂုဏ်ယူပါတယ်! သင်သည် အောက်ပါတို့ကို အောင်မြင်စွာ လုပ်ဆောင်ပြီးပါပြီ-
- ✅ Template တစ်ခုမှ azd project ကို စတင်သတ်မှတ်ခဲ့သည်
- ✅ Project ဖွဲ့စည်းပုံနှင့် အဓိကဖိုင်များကို လေ့လာခဲ့သည်
- ✅ Full-stack application တစ်ခုကို Azure သို့ deploy လုပ်ခဲ့သည်
- ✅ Code ပြောင်းလဲမှုများ ပြုလုပ်ပြီး ပြန်လည် deploy လုပ်ခဲ့သည်
- ✅ ပတ်ဝန်းကျင်အမျိုးမျိုးကို စီမံခဲ့သည်
- ✅ Resource များကို ရှင်းလင်းခဲ့သည်

## 🎯 ကျွမ်းကျင်မှု အတည်ပြု လေ့ကျင့်ခန်းများ

### လေ့ကျင့်ခန်း ၁: အခြား Template တစ်ခုကို Deploy လုပ်ပါ (၁၅ မိနစ်)
**ရည်မှန်းချက်**: azd init နှင့် deployment လုပ်ငန်းစဉ်ကို ကျွမ်းကျင်ကြောင်း ပြသပါ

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

**အောင်မြင်မှု စံနှုန်းများ:**
- [ ] Application ကို အမှားမရှိဘဲ deploy လုပ်နိုင်သည်
- [ ] Browser မှတစ်ဆင့် application URL ကို ဝင်ရောက်နိုင်သည်
- [ ] Application သည် မှန်ကန်စွာ အလုပ်လုပ်သည် (ထည့်ခြင်း/todo များကို ဖယ်ရှားခြင်း)
- [ ] Resource အားလုံးကို အောင်မြင်စွာ ရှင်းလင်းပြီးဖြစ်သည်

### လေ့ကျင့်ခန်း ၂: Configuration ကို စိတ်ကြိုက်ပြင်ဆင်ပါ (မိနစ် ၂၀)
**ရည်မှန်းချက်**: စက်တွင်းပတ်ဝန်းကျင်တန်ဖိုးများကို runtime configuration ဟု မှားယွင်းမယူဆဘဲ သိမ်းဆည်းခြင်းကို လေ့ကျင့်ပါ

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

**အောင်မြင်မှု စံနှုန်းများ:**
- [ ] စိတ်ကြိုက်ပတ်ဝန်းကျင်ကို အောင်မြင်စွာ ဖန်တီးပြီးဖြစ်သည်
- [ ] ပတ်ဝန်းကျင် variable များကို သတ်မှတ်ပြီး ပြန်လည်ရယူနိုင်သည်
- [ ] `azd env get-value APP_TITLE` ကို ထုတ်ပြသည် `My Custom Todo App`
- [ ] Code က/သို့မဟုတ် infrastructure က ၎င်းတို့ကို အသုံးမပြုပါက ဤတန်ဖိုးများက မူလ app ကို အဘယ်ကြောင့် မပြောင်းလဲစေကြောင်း ရှင်းပြနိုင်သည်

### လေ့ကျင့်ခန်း ၃: ပတ်ဝန်းကျင်အမျိုးမျိုး အသုံးပြုသည့် လုပ်ငန်းစဉ် (၂၅ မိနစ်)
**ရည်မှန်းချက်**: ပတ်ဝန်းကျင်စီမံခန့်ခွဲမှုနှင့် deployment နည်းဗျူဟာများကို ကျွမ်းကျင်ပါ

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

**အောင်မြင်မှု စံနှုန်းများ:**
- [ ] မတူညီသော configuration များဖြင့် ပတ်ဝန်းကျင်နှစ်ခုကို ဖန်တီးထားသည်
- [ ] ပတ်ဝန်းကျင်နှစ်ခုလုံးကို အောင်မြင်စွာ deploy လုပ်ထားသည်
- [ ] အသုံးပြု၍ ပတ်ဝန်းကျင်များအကြား ပြောင်းနိုင်သည် `azd env select`
- [ ] ပတ်ဝန်းကျင်တစ်ခုနှင့်တစ်ခု environment variable များ ကွဲပြားသည်
- [ ] ပတ်ဝန်းကျင်နှစ်ခုလုံးကို အောင်မြင်စွာ ရှင်းလင်းပြီးဖြစ်သည်

## 📊 သင့်တိုးတက်မှု

**အသုံးပြုခဲ့သော အချိန်**: ~မိနစ် ၆၀-၉၀ ခန့်  
**ရရှိခဲ့သော ကျွမ်းကျင်မှုများ**:
- ✅ Template အခြေပြု project စတင်သတ်မှတ်ခြင်း
- ✅ Azure resource များ တည်ဆောက်ခြင်း
- ✅ Application deployment လုပ်ငန်းစဉ်များ
- ✅ ပတ်ဝန်းကျင်စီမံခန့်ခွဲခြင်း
- ✅ Configuration စီမံခန့်ခွဲခြင်း
- ✅ Resource ရှင်းလင်းခြင်းနှင့် ကုန်ကျစရိတ် စီမံခန့်ခွဲခြင်း

**နောက်တစ်ဆင့်**: ယခု သင်သည် အောက်ပါတို့ကို လေ့လာရန် အသင့်ဖြစ်ပါပြီ [Configuration လမ်းညွှန်](../chapter-03-configuration/configuration.md) အဆင့်မြင့် configuration ပုံစံများကို လေ့လာရန်!

## ဖြစ်လေ့ရှိသော ပြဿနာများကို ဖြေရှင်းခြင်း

### Authentication အမှားများ
```bash
# Re-authenticate with azd (az login does not refresh azd's default credentials)
azd auth login

# Verify the selected environment's subscription
azd env get-value AZURE_SUBSCRIPTION_ID
```

### Deployment မအောင်မြင်ခြင်း
```bash
# Enable debug logging
azd up --debug

# View application logs in Azure
azd monitor --logs

# For Container Apps, use Azure CLI:
# az containerapp logs show --name <app-name> --resource-group <rg-name> --follow
```

### Resource အမည် ထပ်နေခြင်း
```bash
# Use a unique environment name
azd env new dev-$(whoami)-$(date +%s)
```

### Port/ကွန်ရက် ပြဿနာများ
```bash
# Check if ports are available
netstat -an | grep :3000
netstat -an | grep :3100
```

## နောက်တစ်ဆင့်များ

သင့်ပထမဆုံး project ကို ပြီးဆုံးပြီဖြစ်၍ ယခု အဆင့်မြင့်အကြောင်းအရာများကို လေ့လာပါ-

### Infrastructure ကို စိတ်ကြိုက်ပြင်ဆင်ပါ
- [Code အဖြစ် Infrastructure](../chapter-04-infrastructure/provisioning.md)
- [Database infrastructure ထည့်ပါ](../chapter-04-infrastructure/provisioning.md#%EF%B8%8F-database-provisioning)

### CI ကို စတင်တပ်ဆင်ပါ/CD
- [Deployment လမ်းညွှန်](../chapter-04-infrastructure/deployment-guide.md) - CI ပြည့်စုံသော/CD လုပ်ငန်းစဉ်များ
- [Azure Developer CLI စာရွက်စာတမ်း](https://learn.microsoft.com/azure/developer/azure-developer-cli/configure-devops-pipeline) - Pipeline configuration

### ၃။ Production အတွက် အကောင်းဆုံး လုပ်ထုံးလုပ်နည်းများ
- [Deployment လမ်းညွှန်](../chapter-04-infrastructure/deployment-guide.md) - လုံခြုံရေး၊ စွမ်းဆောင်ရည်နှင့် စောင့်ကြည့်ခြင်း

### ၄။ နောက်ထပ် Template များကို လေ့လာပါ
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

## အပိုဆောင်း ရင်းမြစ်များ

### သင်ယူမှုဆိုင်ရာ အထောက်အကူများ
- [Azure Developer CLI စာရွက်စာတမ်း](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure Well-Architected Framework](https://learn.microsoft.com/en-us/azure/well-architected/)

### အသိုင်းအဝိုင်းနှင့် အကူအညီ
- [Azure Developer CLI GitHub](https://github.com/Azure/azure-dev)
- [Azure Developer အသိုင်းအဝိုင်း](https://techcommunity.microsoft.com/t5/azure-developer-community/ct-p/AzureDevCommunity)
- [Stack Overflow - azure-developer-cli](https://stackoverflow.com/questions/tagged/azure-developer-cli)

### Template များနှင့် ဥပမာများ
- [တရားဝင် Template Gallery](https://azure.github.io/awesome-azd/)
- [အသိုင်းအဝိုင်းမှ Template ပံ့ပိုးမှုများ](https://github.com/Azure/awesome-azd)
- [Todo Template Source](https://github.com/Azure-Samples/todo-nodejs-mongo)

---

**သင့်ပထမဆုံး azd project ကို ပြီးမြောက်အောင် လုပ်ဆောင်နိုင်သည့်အတွက် ဂုဏ်ယူပါတယ်!** ယခုအခါ Azure တွင် အံ့ဩဖွယ်ကောင်းသော application များကို ယုံကြည်မှုရှိရှိ တည်ဆောက်ပြီး deploy လုပ်ရန် အသင့်ဖြစ်ပါပြီ။

---

**အခန်းသို့ သွားရန်:**
- **📚 သင်တန်းပင်မစာမျက်နှာ**: [စတင်လေ့လာသူများအတွက် AZD](../../README.md)
- **📖 လက်ရှိအခန်း**: အခန်း ၁ - အခြေခံနှင့် အမြန်စတင်ခြင်း
- **⬅️ ယခင်**: [တပ်ဆင်ခြင်းနှင့် စနစ်ထည့်သွင်းခြင်း](installation.md)
- **➡️ နောက်တစ်ခု**: [သင့်ကိုယ်ပိုင် App ကို ယူလာပါ](bring-your-own-app.md)
- **🚀 နောက်အခန်း**: [အခန်း ၂: AI ကို ဦးစားပေးသော ဖွံ့ဖြိုးတည်ဆောက်မှု](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->