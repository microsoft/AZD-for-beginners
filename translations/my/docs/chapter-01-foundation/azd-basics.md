# AZD အခြေခံများ - အဓိကသဘောတရားများနှင့် အခြေခံများ

**အခန်းလမ်းညွှန်:**
- **📚 သင်တန်းပင်မစာမျက်နှာ**: [အစပြုသူများအတွက် AZD](../../README.md)
- **📖 လက်ရှိအခန်း**: အခန်း ၁ - အခြေခံနှင့် အမြန်စတင်ခြင်း
- **⬅️ ယခင်**: [သင်တန်းအကျဉ်းချုပ်](../../README.md#-chapter-1-foundation--quick-start)
- **➡️ နောက်**: [ထည့်သွင်းခြင်းနှင့် စနစ်ထည့်သွင်းခြင်း](installation.md)
- **🚀 နောက်အခန်း**: [အခန်း ၂: AI ကို ဦးစားပေးသော ဖွံ့ဖြိုးတည်ဆောက်မှု](../chapter-02-ai-development/microsoft-foundry-integration.md)

## မိတ်ဆက်

> ပြန်လည်သုံးသပ်ထားသည့်နေ့ `azd 1.37.2` (၂၀၂၆ ခုနှစ် နိုဝင်ဘာ). Bash ညွှန်ကြားချက်များတွင် သင်အစားထိုးရမည့် ကိုးကားထားသော နေရာလွတ်စာသားများကို အသုံးပြုထားသည်။ Template လုပ်ငန်းစဉ်များတွင် `.` ကို အသုံးပြု၍ လက်ရှိလမ်းညွှန်ကို စတင်ပြင်ဆင်ပါ။ လမ်းညွှန်အမည်ကို မထည့်ပါက template စတင်ပြင်ဆင်ခြင်းသည် လမ်းညွှန်ခွဲတစ်ခုကို ဖန်တီးပြီး သင့် shell ၏ လက်ရှိအလုပ်လုပ်နေသောလမ်းညွှန်ကို မပြောင်းပါ။ အဆင့်မြင့်နမူနာများသည် ရှင်းပြရန်အတွက်သာဖြစ်ပြီး ပြည့်စုံသော ပရောဂျက်များမဟုတ်ပါ။

ဤသင်ခန်းစာတွင် Azure Developer CLI (azd)ဟုခေါ်သော အစွမ်းထက်သည့် command-line ကိရိယာကို မိတ်ဆက်ပေးထားပြီး၊ ၎င်းသည် သင့်အား ဒေသတွင်းဖွံ့ဖြိုးတည်ဆောက်မှုမှ Azure တွင် ဖြန့်ချိခြင်းအထိ မြန်ဆန်စွာ ဆောင်ရွက်နိုင်စေသည်။ အခြေခံသဘောတရားများနှင့် အဓိကလုပ်ဆောင်ချက်များကို သင်ယူပြီး azd က cloud-native အက်ပ်များ ဖြန့်ချိမှုကို မည်သို့လွယ်ကူစေကြောင်း နားလည်နိုင်မည်ဖြစ်သည်။

## သင်ယူရမည့်ရည်မှန်းချက်များ

ဤသင်ခန်းစာအပြီးတွင် သင်သည် အောက်ပါတို့ကို လုပ်ဆောင်နိုင်မည်ဖြစ်သည်။
- Azure Developer CLI ဆိုသည်မှာ အဘယ်နည်း၊ ၎င်း၏ အဓိကရည်ရွယ်ချက်မှာ အဘယ်နည်းကို နားလည်ခြင်း
- template များ၊ ပတ်ဝန်းကျင်များနှင့် ဝန်ဆောင်မှုများ၏ အဓိကသဘောတရားများကို သင်ယူခြင်း
- template အခြေပြု ဖွံ့ဖြိုးတည်ဆောက်မှုနှင့် Infrastructure as Code အပါအဝင် အဓိကလုပ်ဆောင်ချက်များကို လေ့လာခြင်း
- azd ပရောဂျက်ဖွဲ့စည်းပုံနှင့် လုပ်ငန်းစဉ်ကို နားလည်ခြင်း
- သင့်ဖွံ့ဖြိုးတည်ဆောက်မှုပတ်ဝန်းကျင်အတွက် azd ကို ထည့်သွင်းပြီး စနစ်ထည့်သွင်းရန် ပြင်ဆင်ခြင်း

## သင်ယူမှုရလဒ်များ

ဤသင်ခန်းစာပြီးဆုံးပြီးနောက် သင်သည် အောက်ပါတို့ကို လုပ်ဆောင်နိုင်မည်ဖြစ်သည်။
- ခေတ်မီ cloud ဖွံ့ဖြိုးတည်ဆောက်မှုလုပ်ငန်းစဉ်များတွင် azd ၏ အခန်းကဏ္ဍကို ရှင်းပြခြင်း
- azd ပရောဂျက်ဖွဲ့စည်းပုံ၏ အစိတ်အပိုင်းများကို ခွဲခြားသိရှိခြင်း
- template များ၊ ပတ်ဝန်းကျင်များနှင့် ဝန်ဆောင်မှုများ အတူတကွ မည်သို့အလုပ်လုပ်ကြောင်း ဖော်ပြခြင်း
- azd ဖြင့် Infrastructure as Code ကို အသုံးပြုခြင်း၏ အကျိုးကျေးဇူးများကို နားလည်ခြင်း
- azd ညွှန်ကြားချက်အမျိုးမျိုးနှင့် ၎င်းတို့၏ ရည်ရွယ်ချက်များကို သိရှိခြင်း

## Azure Developer CLI ဆိုသည်မှာ အဘယ်နည်း (azd)?

Azure Developer CLI (azd) သည် ဒေသတွင်းဖွံ့ဖြိုးတည်ဆောက်မှုမှ Azure တွင် ဖြန့်ချိခြင်းအထိ သင့်ခရီးကို မြန်ဆန်စေရန် ဖန်တီးထားသည့် command-line ကိရိယာတစ်ခုဖြစ်သည်။ Azure ပေါ်တွင် cloud-native အက်ပ်များကို တည်ဆောက်ခြင်း၊ ဖြန့်ချိခြင်းနှင့် စီမံခန့်ခွဲခြင်းတို့ကို လွယ်ကူစေသည်။

### azd ဖြင့် ဘာတွေကို ဖြန့်ချိနိုင်သလဲ။

azd သည် လုပ်ငန်းအမျိုးအစားများစွာကို ပံ့ပိုးပေးပြီး ထိုစာရင်းသည်လည်း ဆက်လက်တိုးချဲ့နေသည်။ ယနေ့တွင် azd ကို အသုံးပြု၍ အောက်ပါတို့ကို ဖြန့်ချိနိုင်သည်။

| လုပ်ငန်းအမျိုးအစား | ဥပမာများ | လုပ်ငန်းစဉ်တူညီသလား။ |
|---------------|----------|----------------|
| **ရိုးရာအက်ပ်များ** | Web app များ၊ REST API များ၊ static site များ | ✅ `azd up` |
| **ဝန်ဆောင်မှုများနှင့် microservice များ** | Container Apps၊ Function Apps၊ ဝန်ဆောင်မှုမျိုးစုံပါ backend များ | ✅ `azd up` |
| **AI အသုံးပြုထားသော အက်ပ်များ** | Microsoft Foundry Models ဖြင့် chat app များ၊ AI Search ဖြင့် RAG ဖြေရှင်းချက်များ | ✅ `azd up` |
| **ဉာဏ်ရည်မြင့် agent များ** | Foundry တွင် လက်ခံထားသော agent များ၊ agent အများအပြားကို ပေါင်းစပ်စီမံခြင်း | ✅ `azd up` |

အဓိကသိထားရမည့်အချက်မှာ **သင်ဖြန့်ချိမည့်အရာ မည်သို့ပင်ဖြစ်စေ azd ၏ lifecycle သည် မပြောင်းလဲဘဲ တူညီနေသည်**. ပရောဂျက်တစ်ခုကို စတင်ပြင်ဆင်ခြင်း၊ အခြေခံအဆောက်အအုံကို provision လုပ်ခြင်း၊ သင့်ကုဒ်ကို ဖြန့်ချိခြင်း၊ အက်ပ်ကို စောင့်ကြည့်ခြင်းနှင့် မလိုအပ်တော့သည့်အခါ ရှင်းလင်းဖယ်ရှားခြင်းတို့ကို လုပ်ဆောင်သည်—ရိုးရှင်းသော ဝဘ်ဆိုက်ဖြစ်စေ၊ ရှုပ်ထွေးသော AI agent ဖြစ်စေ လုပ်ငန်းစဉ်တူညီသည်။

ဤတည်ငြိမ်မှုသည် ရည်ရွယ်ချက်ရှိရှိ ပြုလုပ်ထားခြင်းဖြစ်သည်။ azd သည် AI စွမ်းရည်များကို အခြေခံအားဖြင့် မတူညီသောအရာအဖြစ် မဟုတ်ဘဲ သင့်အက်ပ်က အသုံးပြုနိုင်သည့် အခြားဝန်ဆောင်မှုအမျိုးအစားတစ်ခုအဖြစ် သဘောထားသည်။ azd ၏အမြင်အရ Microsoft Foundry Models ကို အသုံးပြုထားသော chat endpoint သည် ပြင်ဆင်ပြီး ဖြန့်ချိရမည့် အခြားဝန်ဆောင်မှုတစ်ခုသာ ဖြစ်သည်။

### 🎯 AZD ကို ဘာကြောင့် အသုံးပြုသင့်သလဲ။ လက်တွေ့နှိုင်းယှဉ်ချက်

ဒေတာဘေ့စ်ပါသော ရိုးရှင်းသည့် ဝဘ်အက်ပ်တစ်ခုကို ဖြန့်ချိပုံအား နှိုင်းယှဉ်ကြည့်ကြစို့။

#### ❌ AZD မပါဘဲ: Azure ကို ကိုယ်တိုင်ဖြန့်ချိခြင်း (မိနစ် ၃၀ ကျော်)

**လုပ်ဆောင်နိုင်သည့် အက်ပ်စတင်ပုံစံမဟုတ်ဘဲ ရှင်းပြရန်အတွက်သာ ပြထားသော Bash နှိုင်းယှဉ်ချက်.** ဤနည်းလမ်းတွင် အက်ပ်ကုဒ် ရှိပြီးသားဖြစ်ခြင်း၊ အရင်းအမြစ်အမည်များ ထူးခြားခြင်း၊ Azure CLI တွင် အတည်ပြုပြီးဖြစ်ခြင်းနှင့် လိုအပ်သည့် CLI extension များ ရှိခြင်းတို့ကို ယူဆထားသည်။ အစမှအဆုံး ပံ့ပိုးထားသော လုပ်ငန်းစဉ်အတွက် အောက်ပါ template လေ့ကျင့်ခန်းကို အသုံးပြုပါ။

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

**ပြဿနာများ:**
- ❌ အစဉ်လိုက် မှတ်သားပြီး လုပ်ဆောင်ရမည့် ညွှန်ကြားချက် ၁၅ ခုကျော်
- ❌ ကိုယ်တိုင်လုပ်ဆောင်ရသောအချိန် မိနစ် ၃၀-၄၅
- ❌ အမှားလုပ်မိရန် လွယ်ကူသည် (စာလုံးပေါင်းမှားခြင်း၊ ပါရာမီတာမှားခြင်း)
- ❌ အထောက်အထားများကို ကိုယ်တိုင်စနစ်တကျ ကိုင်တွယ်ရမည်။ debug log များနှင့် shell tracing တို့ကြောင့် ၎င်းတို့ ပေါက်ကြားနိုင်သည်
- ❌ တစ်ခုခုအဆင်မပြေပါက အလိုအလျောက် ပြန်လည်ရုပ်သိမ်းပေးခြင်း မရှိ
- ❌ အဖွဲ့ဝင်များအတွက် ထပ်မံလုပ်ဆောင်ရန် ခက်ခဲသည်
- ❌ လုပ်ဆောင်သည့်အခါတိုင်း ကွဲပြားနေသည် (ပြန်လည်လုပ်ဆောင်နိုင်ခြင်း မရှိ)

#### ✅ AZD ဖြင့်: အလိုအလျောက် ဖြန့်ချိခြင်း (ညွှန်ကြားချက် ၅ ခု၊ ၁၀-၁၅ မိနစ်)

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

**အကျိုးကျေးဇူးများ:**
- ✅ **ညွှန်ကြားချက် ၅ ခု** ကိုယ်တိုင်လုပ်ဆောင်ရသည့် အဆင့် ၁၅ ခုကျော်နှင့် နှိုင်းယှဉ်ပါက
- ✅ **၁၀-၁၅ မိနစ်** စုစုပေါင်းကြာချိန် (အများစုမှာ Azure ကို စောင့်ဆိုင်းရချိန်)
- ✅ **ကိုယ်တိုင်လုပ်ဆောင်မှုကြောင့် ဖြစ်သည့်အမှား နည်းပါးသည်** - တသမတ်တည်းရှိသော template အခြေပြု လုပ်ငန်းစဉ်
- ✅ **လျှို့ဝှက်တန်ဖိုးများကို လုံခြုံစွာ ကိုင်တွယ်ခြင်း** - template အများစုသည် Azure စီမံခန့်ခွဲသည့် လျှို့ဝှက်တန်ဖိုးသိုလှောင်မှုကို အသုံးပြုသည်
- ✅ **ထပ်တလဲလဲ လုပ်ဆောင်နိုင်သော ဖြန့်ချိမှုများ** - အကြိမ်တိုင်း လုပ်ငန်းစဉ်တူညီသည်
- ✅ **ထပ်တလဲလဲ အသုံးပြုနိုင်သော အခြေခံအဆောက်အအုံ သတ်မှတ်ချက်များ** - quota၊ region ရရှိနိုင်မှုနှင့် template ဗားရှင်းများပေါ် မူတည်သည်
- ✅ **အဖွဲ့လိုက်အသုံးပြုရန် အသင့်ဖြစ်သည်** - မည်သူမဆို တူညီသော ညွှန်ကြားချက်များဖြင့် ဖြန့်ချိနိုင်သည်
- ✅ **Infrastructure as Code** - ဗားရှင်းထိန်းချုပ်ထားသော Bicep template များ
- ✅ **Template တွင် သတ်မှတ်ထားသော စောင့်ကြည့်မှု** - template တွင် ပါဝင်မှသာ Application Insights ကို အသုံးပြုမည်

### အချိန်နှင့် ယုံကြည်စိတ်ချရမှု

အထက်ပါအချိန်များသည် ခန့်မှန်းချက်များသာဖြစ်ပြီး စံနှုန်းတိုင်းတာချက်များ မဟုတ်ပါ။ azd သည် သင်ညှိနှိုင်းလုပ်ဆောင်ရမည့် ညွှန်ကြားချက်အရေအတွက်ကို လျှော့ချပေးသော်လည်း ဖြန့်ချိချိန်ကို အာမမခံပါ၊ အမှားများကို ဖယ်ရှားမပေးပါ၊ အက်ပ် သို့မဟုတ်/ဒေတာဘေ့စ်ကို အလိုအလျောက် ပြန်လည်ရုပ်သိမ်းပေးခြင်းလည်း မရှိပါ။ အလုပ်လုပ်နေသော ဗားရှင်းများကို source control တွင် သိမ်းဆည်းပြီး ပြန်လည်ရယူရေးလုပ်ထုံးလုပ်နည်းများကို စမ်းသပ်ပါ။

## အဓိကသဘောတရားများ

### Template များ
Template များသည် azd ၏ အခြေခံအုတ်မြစ်ဖြစ်သည်။ ၎င်းတို့တွင် အောက်ပါတို့ ပါဝင်သည်။
- **အက်ပ်ကုဒ်** - သင့် source code နှင့် dependencies များ
- **အခြေခံအဆောက်အအုံ သတ်မှတ်ချက်များ** - Bicep သို့မဟုတ် Terraform ဖြင့် သတ်မှတ်ထားသော Azure အရင်းအမြစ်များ
- **ဖွဲ့စည်းမှုပုံစံဖိုင်များ** - ဆက်တင်များနှင့် ပတ်ဝန်းကျင်ကိန်းရှင်များ
- **ဖြန့်ချိမှု script များ** - အလိုအလျောက် ဖြန့်ချိမှုလုပ်ငန်းစဉ်များ

### ပတ်ဝန်းကျင်များ
ပတ်ဝန်းကျင်များသည် မတူညီသော ဖြန့်ချိမည့်နေရာများကို ကိုယ်စားပြုသည်။
- **ဖွံ့ဖြိုးတည်ဆောက်ရေး** - စမ်းသပ်ခြင်းနှင့် ဖွံ့ဖြိုးတည်ဆောက်ခြင်းအတွက်
- **အကြိုစမ်းသပ်ရေး** - ထုတ်လုပ်ရေးမတိုင်မီ ပတ်ဝန်းကျင်
- **ထုတ်လုပ်ရေး** - အသုံးပြုနေသော ထုတ်လုပ်ရေးပတ်ဝန်းကျင်

ပတ်ဝန်းကျင်တစ်ခုစီတွင် ကိုယ်ပိုင်အချက်အလက်များ ရှိသည်။
- ပတ်ဝန်းကျင်အမည်နှင့် တန်ဖိုးများ။ အရင်းအမြစ်များကို သီးခြားခွဲထားနိုင်မှုသည် အခြေခံအဆောက်အအုံ template ပေါ် မူတည်သည်
- ဖွဲ့စည်းမှုပုံစံ ဆက်တင်များ
- ဖြန့်ချိမှုအခြေအနေ

### ဝန်ဆောင်မှုများ
ဝန်ဆောင်မှုများသည် `azure.yaml` ဖြန့်ချိနိုင်သော အက်ပ်အစိတ်အပိုင်းများကို ဖော်ပြသည်။
- **Frontend** - ဝဘ်အက်ပ်များ၊ SPA များ
- **Backend** - API များ၊ microservice များ

ဒေတာဘေ့စ်များနှင့် သိုလှောင်မှုတို့ကို ပုံမှန်အားဖြင့် အခြေခံအဆောက်အအုံအရင်းအမြစ်များအဖြစ် provision လုပ်လေ့ရှိပြီး `host: postgres`.

## အဓိကလုပ်ဆောင်ချက်များ

### ၁။ Template အခြေပြု ဖွံ့ဖြိုးတည်ဆောက်မှု
```bash
# Browse available templates
azd template list

# Initialize from a template
azd init --template "<template-name>" .
```

### ၂။ Infrastructure as Code
- **Bicep** - Azure အတွက် သီးသန့်ရည်ရွယ်ထားသော ဘာသာစကား
- **Terraform** - cloud များစွာတွင် အသုံးပြုနိုင်သော အခြေခံအဆောက်အအုံကိရိယာ
- Bicep သည် ARM template များအဖြစ် compile လုပ်သည်။ ARM JSON အစိမ်းသက်သက်သည် သီးခြားထည့်သွင်းထားသည့် လုပ်ဆောင်ချက်မဟုတ်ပါ `infra.provider`.

### ၃။ ပေါင်းစပ်ထားသော လုပ်ငန်းစဉ်များ
```bash
# Complete deployment workflow
azd up            # Provision + Deploy this is hands off for first time setup

# 🧪 NEW: Preview infrastructure changes before deployment (SAFE)
azd provision --preview    # Simulate infrastructure deployment without making changes

azd provision     # Create Azure resources if you update the infrastructure use this
azd deploy        # Deploy application code or redeploy application code once update
azd down          # Clean up resources
```

#### 🛡️ Preview ဖြင့် အခြေခံအဆောက်အအုံကို လုံခြုံစွာ စီစဉ်ခြင်း
ဤ `azd provision --preview` ညွှန်ကြားချက်သည် လုံခြုံသော ဖြန့်ချိမှုများအတွက် အလွန်အသုံးဝင်သည်။
- **လုပ်ဆောင်ခြင်းမပြုမီ ခွဲခြမ်းစိတ်ဖြာခြင်း** - ဖန်တီးမည့်၊ ပြင်ဆင်မည့် သို့မဟုတ် ဖျက်မည့်အရာများကို ပြသသည်
- **အခြေခံအဆောက်အအုံကို တိုက်ရိုက် အသုံးချခြင်း မရှိ** - provider ပြောင်းလဲမှုများကို စစ်ဆေးပေးသည်။ သို့သော် hook များက ဘေးထွက်ဆိုးကျိုးရှိသော ညွှန်ကြားချက်များကို လုပ်ဆောင်နိုင်သဖြင့် ပရောဂျက် hook များကို အရင်စစ်ဆေးပါ
- **အဖွဲ့လိုက် ပူးပေါင်းဆောင်ရွက်ခြင်း** - ဖြန့်ချိခြင်းမပြုမီ preview ရလဒ်များကို မျှဝေပါ
- **ကုန်ကျစရိတ်စီစဉ်ရန် အထောက်အကူ** - အဆိုပြုထားသော SKU များကို စစ်ဆေးပြီး Azure Pricing Calculator ဖြင့် ဈေးနှုန်းတွက်ပါ။ preview က ဈေးနှုန်းကို မတွက်ချက်ပေးပါ

```bash
# Example preview workflow
azd provision --preview           # See what will change
# Review the output, discuss with team
azd provision                     # Apply changes with confidence
```

### 📊 ရုပ်ပုံဖြင့်ပြထားသော: AZD ဖွံ့ဖြိုးတည်ဆောက်မှုလုပ်ငန်းစဉ်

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

**လုပ်ငန်းစဉ် ရှင်းလင်းချက်:**
1. **စတင်ပြင်ဆင်ခြင်း** - template သို့မဟုတ် ပရောဂျက်အသစ်ဖြင့် စတင်ပါ
2. **အတည်ပြုခြင်း** - Azure သို့ အတည်ပြုဝင်ရောက်ပါ
3. **ပတ်ဝန်းကျင်** - သီးခြားခွဲထားသော ဖြန့်ချိမှုပတ်ဝန်းကျင်ကို ဖန်တီးပါ
4. **ကြိုတင်ကြည့်ရှုခြင်း** - 🆕 အခြေခံအဆောက်အအုံပြောင်းလဲမှုများကို အမြဲတမ်း အရင်ကြည့်ရှုပါ (ဘေးကင်းသော အလေ့အကျင့်)
5. **Provision လုပ်ခြင်း** - Azure အရင်းအမြစ်များကို ဖန်တီးရန် သို့မဟုတ်/အသစ်ပြင်ဆင်ရန်
6. **ဖြန့်ချိခြင်း** - သင့်အက်ပ်ကုဒ်ကို တင်ပို့ပါ
7. **စောင့်ကြည့်ခြင်း** - အက်ပ်၏ စွမ်းဆောင်ရည်ကို ကြည့်ရှုပါ
8. **ထပ်မံလုပ်ဆောင်ခြင်း** - ပြောင်းလဲမှုများပြုလုပ်ပြီး ကုဒ်ကို ပြန်လည်ဖြန့်ချိပါ
9. **ရှင်းလင်းဖယ်ရှားခြင်း** - အသုံးပြုပြီးသောအခါ အရင်းအမြစ်များကို ဖယ်ရှားပါ

### ၄။ ပတ်ဝန်းကျင် စီမံခန့်ခွဲမှု
```bash
# Create and manage environments
azd env new "<environment-name>"
azd env select "<environment-name>"
azd env list
```

### ၅။ Extension များနှင့် AI ညွှန်ကြားချက်များ

azd သည် အဓိက CLI ထက်ပိုသော လုပ်ဆောင်ချက်များကို ထည့်သွင်းရန် extension စနစ်ကို အသုံးပြုသည်။ ၎င်းသည် AI လုပ်ငန်းများအတွက် အထူးအသုံးဝင်သည်။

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

**အစမှအဆုံး agent lifecycle.** GA `microsoft.foundry` bundle တွင် `azure.ai.agents` နှင့် အဓိက extension ခြောက်ခု ပါဝင်သည်။ `azure.ai.evaluations` ကို စမ်းသပ်အကဲဖြတ်ရန် သီးခြားထည့်သွင်းပါ။ ဤလုပ်ငန်းစဉ်အတွက် `azd >= 1.37.0` ကို အသုံးပြုပါ။ ပထမနေ့တွင် ၎င်းတို့အားလုံး မလိုအပ်ပါ။

| အဆင့် | ညွှန်ကြားချက် | လုပ်ဆောင်ပုံ |
|-------|---------|--------------|
| **ပုံစံတည်ဆောက်ခြင်း** | `azd ai agent init --template <path-to-azure.yaml>` | လက်ရှိအသုံးပြုနိုင်သော agent ပရောဂျက် template ကို ရယူပါ |
| **ဒေသတွင်းတွင် လုပ်ဆောင်ခြင်း** | `azd ai agent run`, ထို့နောက် `azd ai agent invoke --local "Test prompt"` ကို အခြား terminal တစ်ခုတွင် လုပ်ဆောင်ပါ | Agent Inspector တွင် ဒေသတွင်းလုပ်ဆောင်ချက်ကို စစ်ဆေးပါ။ model ခေါ်ဆိုမှုများသည် Azure ကို ဆက်လက်အသုံးပြုနေသည် |
| **ဖြန့်ချိခြင်း** | `azd deploy` | code-mode ဖြင့် လက်ခံထားသော agent များအတွက် အရင်းအမြစ်ကုဒ်ကို Foundry တွင် အဝေးမှ build လုပ်ရန် တင်ပို့ပါ |
| **စမ်းသပ်ခြင်း** | `azd ai agent invoke` | agent ကို ခေါ်ဆိုပြီး တုံ့ပြန်ချိန်ကို ကြည့်ပါ |
| **တိုင်းတာခြင်း** | `azd ai eval init`, `generate`, `run start` | သီးခြား extension ကို အသုံးပြု၍ အကဲဖြတ်မှုများကို စီစဉ်သတ်မှတ်၊ ဖြန့်ချိ၊ လုပ်ဆောင်ပါ |
| **တိုးတက်ကောင်းမွန်စေခြင်း** | `azd ai agent optimize --eval <evaluation-name> --optimize-model <optimizer-deployment>` | agent ကို ပိုမိုကောင်းမွန်အောင် ပြုလုပ်ရန် ကိုက်ညီသော အကဲဖြတ်မှုတစ်ခုကို ပြန်လည်အသုံးပြုပါ |
| **စစ်ဆေးကြည့်ရှုခြင်း** | `azd ai agent endpoint show` | လက်ရှိအသုံးပြုနေသော endpoint ၏ ဖွဲ့စည်းပုံကို ကြည့်ပါ |
| **ရှင်းလင်းဖယ်ရှားခြင်း** | `azd ai agent delete` | လက်ခံထားသော agent တစ်ခုနှင့် ၎င်း၏ ဗားရှင်းအားလုံးကို ဖျက်ပါ |

> ဤ [GA ဖြင့် လက်ခံထားသော agent လမ်းညွှန်](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)ဖြင့် စတင်ပါ။ ၎င်းတွင် လိုအပ်ချက်များ၊ provision လုပ်ခြင်းနှင့် ဘေးကင်းစွာ ရှင်းလင်းဖယ်ရှားခြင်းတို့ ပါဝင်သည်။ Extension များကို [AZD AI CLI ညွှန်ကြားချက်များ](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) ရည်ညွှန်းလမ်းညွှန်တွင် ပိုမိုဖော်ပြထားသည်။

## 📁 ပရောဂျက်ဖွဲ့စည်းပုံ

ပုံမှန် azd ပရောဂျက်ဖွဲ့စည်းပုံမှာ အောက်ပါအတိုင်းဖြစ်သည်။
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

## 🔧 ဖွဲ့စည်းမှုပုံစံဖိုင်များ

### azure.yaml
ပရောဂျက်၏ အဓိကဖွဲ့စည်းမှုပုံစံဖိုင်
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
မူလပတ်ဝန်းကျင်ကို သတ်မှတ်ရွေးချယ်ထားသော ပရောဂျက်တွင်းဖိုင် (ရှင်းပြရန်အတွက်သာဖြစ်ပြီး azd က စီမံခန့်ခွဲသည်):
```json
{
  "defaultEnvironment": "dev"
}
```

## 🎪 လက်တွေ့လေ့ကျင့်ခန်းများပါဝင်သော အသုံးများသည့် လုပ်ငန်းစဉ်များ

> **💡 သင်ယူရန် အကြံပြုချက်:** AZD ကျွမ်းကျင်မှုများကို တစ်ဆင့်ချင်း တိုးတက်စေရန် ဤလေ့ကျင့်ခန်းများကို အစဉ်လိုက် လုပ်ဆောင်ပါ။

### 🎯 လေ့ကျင့်ခန်း ၁: ပထမဆုံး ပရောဂျက်ကို စတင်ပြင်ဆင်ခြင်း

**ရည်မှန်းချက်:** AZD ပရောဂျက်တစ်ခု ဖန်တီးပြီး ၎င်း၏ ဖွဲ့စည်းပုံကို လေ့လာပါ

**အဆင့်များ:**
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

**✅ အောင်မြင်မှု:** သင့်တွင် azure.yaml၊ infra/နှင့် src/ လမ်းညွှန်များ ရှိရမည်

---

### 🎯 လေ့ကျင့်ခန်း ၂: Azure တွင် ဖြန့်ချိခြင်း

**ရည်မှန်းချက်:** အစမှအဆုံး ဖြန့်ချိခြင်းကို ပြီးမြောက်ပါ

**အဆင့်များ:**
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

**ခန့်မှန်းချိန်:** ၁၀-၁၅ မိနစ်  
**✅ အောင်မြင်မှု:** အက်ပ် URL ကို browser တွင် ဖွင့်နိုင်ရမည်

---

### 🎯 လေ့ကျင့်ခန်း ၃: ပတ်ဝန်းကျင်များစွာ

**ရည်မှန်းချက်:** dev နှင့် staging သို့ ဖြန့်ချိပါ

**အဆင့်များ:**
```bash
# Already have dev, create staging
azd env new staging
azd env set AZURE_LOCATION westus2
azd up

# Switch between them
azd env list
azd env select dev
```

**✅ အောင်မြင်မှု:** Azure Portal တွင် သီးခြား resource group နှစ်ခု ရှိရမည်

**ရှင်းလင်းဖယ်ရှားခြင်း:** လေ့ကျင့်ခန်း ၃ တွင် ငွေကျသင့်နိုင်သော ဖြန့်ချိမှု ဒုတိယတစ်ခုကို ဖန်တီးသည်။ ပြီးဆုံးသောအခါ နှစ်ခုလုံးကို ဖျက်ပါ။

```bash
azd down --environment dev
azd down --environment staging
```

---

### 🛡️ ဖျက်ပစ်နိုင်သော ရှင်းလင်းဖယ်ရှားမှု: `azd down --force --purge`

ရွေးချယ်ထားသော ပတ်ဝန်းကျင်၏ Azure အရင်းအမြစ်များကို ရည်ရွယ်ချက်ရှိရှိ ဖျက်လိုသည့်အခါ-

```bash
azd down --force --purge
```

**၎င်းလုပ်ဆောင်ပုံ:**
- `--force`: အတည်ပြုရန် မေးမြန်းချက်များ မပြပါ
- `--purge`: ပံ့ပိုးထားသော soft-deleted အရင်းအမြစ်များကိုလည်း အပြီးတိုင် ဖျက်သည် (ဥပမာအားဖြင့် Key Vault များ)၊ purge protection ခွင့်ပြုသည့်အခါ။ ၎င်းသည် ဒေသတွင်း `.azure/` လမ်းညွှန်ကို မဖျက်ပါ။

**အသုံးပြုရန်အချိန်:** တစ်ခါသုံးပတ်ဝန်းကျင်ကို အသုံးပြုပြီးသည့်အခါ။ အတည်ပြုဝင်ရောက်မှု၊ quota သို့မဟုတ် ဖွဲ့စည်းမှုပုံစံအမှားများအတွက် ပထမဆုံးဖြေရှင်းနည်းအဖြစ် ဖျက်ပစ်နိုင်သော ရှင်းလင်းမှုကို မသုံးပါနှင့်။

---

## 🎪 မူရင်းလုပ်ငန်းစဉ် ရည်ညွှန်းချက်

### ပရောဂျက်အသစ် စတင်ခြင်း
```bash
# Method 1: Use existing template
azd init --template todo-nodejs-mongo .

# Method 2: Start from scratch
azd init

# Method 3: Use current directory
azd init .
```

### ဖွံ့ဖြိုးတည်ဆောက်မှုစက်ဝန်း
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

## နားလည်ခြင်း `azd down --force --purge`
ဤ `azd down --force --purge` ညွှန်ကြားချက်သည် သင့် azd ပတ်ဝန်းကျင်နှင့် သက်ဆိုင်သော အရင်းအမြစ်အားလုံးကို အပြီးအပိုင် ဖယ်ရှားရန် အစွမ်းထက်သောနည်းလမ်းဖြစ်သည်။ အလံတစ်ခုစီ၏ လုပ်ဆောင်ပုံကို အောက်တွင် ဖော်ပြထားသည်။
```
--force
```
- အတည်ပြုရန် မေးမြန်းချက်များကို ကျော်သွားသည်။
- ကိုယ်တိုင်ထည့်သွင်းရန် မဖြစ်နိုင်သော အလိုအလျောက်လုပ်ငန်းစဉ်များ သို့မဟုတ် script များအတွက် အသုံးဝင်သည်။
- ခွင့်ပြုချက်များ၊ purge protection သို့မဟုတ် ဖျက်ခြင်းမအောင်မြင်မှုများကို ကျော်လွှားခြင်း မပြုပါ။

```
--purge
```
အတည်ပြုရန် ထပ်မံမမေးဘဲ ပံ့ပိုးထားသော soft-deleted Azure အရင်းအမြစ်များကို အပြီးတိုင် ဖျက်သည်။ Purge protection နှင့် ခွင့်ပြုချက်များမှာ ဆက်လက်သက်ရောက်သည်။ ၎င်းသည် **မ** ဒေသတွင်းပတ်ဝန်းကျင်များ သို့မဟုတ် `.azure/` ဖိုလ်ဒါကို ဖယ်ရှားပေးပါ။


### နှစ်ခုလုံးကို ဘာကြောင့် အသုံးပြုသလဲ။
ရွေးချယ်ထားသော ပတ်ဝန်းကျင်၏ Azure အရင်းအမြစ်များကို ဖျက်ရန်နှင့် ပြန်လည်ရယူနိုင်သော အရင်းအမြစ်များကို ရှင်းလင်းဖျက်ပစ်ရန် ရည်ရွယ်ထားသည့်အခါမှသာ နှစ်ခုလုံးကို အသုံးပြုပါ။ ၎င်းသည် ဖျက်ပစ်နိုင်သော ရှင်းလင်းမှုဖြစ်ပြီး ယေဘုယျပြုပြင်ခြင်း သို့မဟုတ် ဒေသတွင်းအခြေအနေကို ပြန်လည်စတင်ခြင်း မဟုတ်ပါ။

Azure portal တွင် အရင်းအမြစ်များကို ကိုယ်တိုင်ဖျက်ပြီးနောက်၊ သို့မဟုတ် template များ၊ ပတ်ဝန်းကျင်များ၊ resource group အမည်ပေးပုံစနစ်များအကြား ပြောင်းလဲသည့်အခါ အထူးအသုံးဝင်သည်။


### ပတ်ဝန်းကျင်များစွာကို စီမံခန့်ခွဲခြင်း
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

## 🔐 အတည်ပြုဝင်ရောက်မှုနှင့် အထောက်အထားများ

ဖြန့်ချိမှုအတွက် အတည်ပြုဝင်ရောက်မှုကို (`azd auth login`) အက်ပ် SDK အတွက် အတည်ပြုဝင်ရောက်မှုမှ (`DefaultAzureCredential`)ခွဲခြားပါ။ ၎င်းတို့သည် သီးခြားစီဖြစ်သည်။ azd သည် ပုံမှန်အားဖြင့် Azure CLI အထောက်အထားများကို အသုံးမပြုပါ။

### Azure CLI ဖြင့် အတည်ပြုဝင်ရောက်ခြင်း (`az login`)

azd အတွက် `azd auth login` ကို လုပ်ဆောင်ပါ။ အောက်ပါ Azure CLI ညွှန်ကြားချက်များသည် စိတ်ကြိုက်ရွေးချယ်နိုင်ပြီး `az` ညွှန်ကြားချက်များကို သီးခြားစီ အတည်ပြုဝင်ရောက်ပေးသည်။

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

### အတည်ပြုဝင်ရောက်မှု လုပ်ငန်းစဉ်
1. **အပြန်အလှန်လုပ်ဆောင်၍ ဝင်ရောက်ခြင်း**: အတည်ပြုဝင်ရောက်ရန် သင့်မူလ browser ကို ဖွင့်ပေးသည်
2. **စက်ပစ္စည်းကုဒ် စီးဆင်းမှု**: ဘရောက်ဆာအသုံးပြုခွင့်မရှိသော ပတ်ဝန်းကျင်များအတွက်
3. **ဝန်ဆောင်မှု Principal**: အလိုအလျောက်လုပ်ဆောင်မှုနှင့် CI/CD အခြေအနေများ
4. **စီမံခန့်ခွဲထားသော Identity**: Azure တွင် လက်ခံထားသော အက်ပ်များအတွက်

### DefaultAzureCredential ကွင်းဆက်

`DefaultAzureCredential` သည် အထောက်အထားရင်းမြစ်များစွာကို သတ်မှတ်ထားသော အစီအစဉ်အတိုင်း အလိုအလျောက် စမ်းသပ်ခြင်းဖြင့် ရိုးရှင်းသော အထောက်အထားစိစစ်မှုကို ပေးသည့် အထောက်အထားအမျိုးအစားဖြစ်သည်။

#### အက်ပ် SDK အထောက်အထား ကွင်းဆက်

အတိအကျအသုံးပြုမည့် ကွင်းဆက်သည် Azure Identity SDK ၏ ဘာသာစကား၊ ဗားရှင်း၊ ထည့်သွင်းထားသော ပလပ်အင်များနှင့် ရွေးချယ်စရာများအပေါ် မူတည်သည်။ ဤပုံသည် သဘောတရားကို ရှင်းပြရန်ဖြစ်ပြီး ပုံသေ azd အထောက်အထားစိစစ်မှု အစီအစဉ်မဟုတ်ပါ။ မကြာသေးမီက SDK များတွင် Azure Developer CLI အထောက်အထားများလည်း ပါဝင်နိုင်သည်။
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

#### 1. ပတ်ဝန်းကျင် ကိန်းရှင်များ
```bash
# Set environment variables for service principal
export AZURE_CLIENT_ID="<app-id>"
export AZURE_CLIENT_SECRET="<password>"
export AZURE_TENANT_ID="<tenant-id>"
```

#### 2. Workload Identity (Kubernetes/GitHub Actions)
အောက်ပါတို့တွင် အလိုအလျောက် အသုံးပြုသည်။
- Azure Kubernetes Service (AKS) တွင် Workload Identity အသုံးပြုခြင်း
- OIDC ဖက်ဒရေးရှင်းပါဝင်သော GitHub Actions
- အခြား ဖက်ဒရိတ်အထောက်အထား အခြေအနေများ

#### 3. စီမံခန့်ခွဲထားသော Identity
အောက်ပါကဲ့သို့သော Azure ရင်းမြစ်များအတွက်။
- Virtual Machines
- App Service
- Azure Functions
- Container Instances

```bash
# Inspect a deployed Container App's configured identity (requires az login)
az containerapp show --name "<app-name>" --resource-group "<rg-name>" --query identity
```

#### 4. Developer Tools နှင့် ပေါင်းစည်းအသုံးပြုခြင်း
- **Visual Studio**: ဝင်ရောက်ထားသော အကောင့်ကို အလိုအလျောက် အသုံးပြုသည်
- **VS Code**: ပံ့ပိုးမှုသည် SDK နှင့် ၎င်းက ပံ့ပိုးသော broker/ပလပ်အင် စနစ်ထည့်သွင်းမှု
- **Azure CLI**: ကို အသုံးပြုသည် `az login` အထောက်အထားများ (စက်တွင်းဖွံ့ဖြိုးရေးအတွက် အများဆုံးအသုံးပြုသည်)

### AZD အထောက်အထားစိစစ်မှု စနစ်ထည့်သွင်းခြင်း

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

### အထောက်အထားစိစစ်မှု အကောင်းဆုံးအလေ့အကျင့်များ

#### စက်တွင်းဖွံ့ဖြိုးရေးအတွက်
```bash
# 1. Log in to azd
azd auth login

# 2. Select the subscription for this initialized environment
azd env set AZURE_SUBSCRIPTION_ID "<subscription-id>"

# 3. Check azd sign-in details (read the status message)
azd auth login --check-status
```

#### CI အတွက်/CD Pipeline များ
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

#### ထုတ်လုပ်မှုပတ်ဝန်းကျင်များအတွက်
- အသုံးပြုပါ **စီမံခန့်ခွဲထားသော Identity ကို** Azure ရင်းမြစ်များပေါ်တွင် လုပ်ဆောင်နေချိန်
- အသုံးပြုပါ **ဝန်ဆောင်မှု Principal ကို** အလိုအလျောက်လုပ်ဆောင်မှု အခြေအနေများအတွက်
- အထောက်အထားများကို ကုဒ် သို့မဟုတ် ဖွဲ့စည်းမှုဖိုင်များတွင် သိမ်းဆည်းခြင်းကို ရှောင်ကြဉ်ပါ
- အသုံးပြုပါ **Azure Key Vault ကို** အရေးကြီးသော ဖွဲ့စည်းမှုများအတွက်

### အထောက်အထားစိစစ်မှုဆိုင်ရာ အဖြစ်များသော ပြဿနာများနှင့် ဖြေရှင်းနည်းများ

#### ပြဿနာ: "စာရင်းသွင်းမှု မတွေ့ပါ"
```bash
# Solution: Set default subscription
az account list --output table
az account set --subscription "<subscription-id>"
azd env set AZURE_SUBSCRIPTION_ID "<subscription-id>"
```

#### ပြဿနာ: "ခွင့်ပြုချက် မလုံလောက်ပါ"
```bash
# Solution: Check and assign required roles
az role assignment list --assignee $(az account show --query user.name --output tsv)

# Common required roles:
# - Contributor (for resource management)
# - User Access Administrator (for role assignments)
```

#### ပြဿနာ: "တိုကင် သက်တမ်းကုန်သွားပါပြီ"
```bash
# Solution: Re-authenticate
az logout
az login
azd auth logout
azd auth login
```

### အခြေအနေအမျိုးမျိုးတွင် အထောက်အထားစိစစ်ခြင်း

#### စက်တွင်းဖွံ့ဖြိုးရေး
```bash
# Personal development account
az login
azd auth login
```

#### အဖွဲ့လိုက်ဖွံ့ဖြိုးရေး
```bash
# Use specific tenant for organization
az login --tenant contoso.onmicrosoft.com
azd auth login --tenant-id "<tenant-id>"
```

#### Tenant အများအပြား အသုံးပြုသည့် အခြေအနေများ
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

### လုံခြုံရေးဆိုင်ရာ ထည့်သွင်းစဉ်းစားချက်များ

1. **အထောက်အထား သိမ်းဆည်းခြင်း**: အထောက်အထားများကို source code တွင် ဘယ်တော့မှ မသိမ်းဆည်းပါနှင့်
2. **Scope ကန့်သတ်ခြင်း**: Service Principal များအတွက် အနည်းဆုံးလိုအပ်ခွင့်မူကို အသုံးပြုပါ
3. **တိုကင် လဲလှယ်ခြင်း**: Service Principal လျှို့ဝှက်ချက်များကို ပုံမှန်လဲလှယ်ပါ
4. **စစ်ဆေးမှု မှတ်တမ်း**: အထောက်အထားစိစစ်မှုနှင့် ဖြန့်ကျက်မှု လုပ်ဆောင်ချက်များကို စောင့်ကြည့်ပါ
5. **ကွန်ရက် လုံခြုံရေး**: ဖြစ်နိုင်သည့်အခါ Private Endpoint များကို အသုံးပြုပါ

### အထောက်အထားစိစစ်မှု ပြဿနာဖြေရှင်းခြင်း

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

## ကွန်မန်းများ ရှာဖွေခြင်း

### ရှာဖွေခြင်း
```bash
azd template list              # Browse templates
azd template list --help       # Template discovery options
azd init --help               # Initialization options
```

### ပရောဂျက် စီမံခန့်ခွဲခြင်း
```bash
azd show                     # Project overview
azd env list                # Available environments and selected default
azd config show            # Configuration settings
```

### စောင့်ကြည့်ခြင်း
```bash
azd monitor                  # Open Azure portal monitoring
azd monitor --logs           # View application logs
azd monitor --live           # View live metrics
azd pipeline config          # Set up CI/CD
```

## အကောင်းဆုံးအလေ့အကျင့်များ

### 1. အဓိပ္ပာယ်ရှိသော အမည်များကို အသုံးပြုပါ
```bash
# Good
azd env new production-east
azd init --template todo-nodejs-mongo .

# Avoid
azd env new env1
azd init --template template1 .
```

### 2. Template များကို ထိရောက်စွာ အသုံးချပါ
- ရှိပြီးသား template များဖြင့် စတင်ပါ
- သင့်လိုအပ်ချက်များနှင့် ကိုက်ညီအောင် ပြင်ဆင်ပါ
- သင့်အဖွဲ့အစည်းအတွက် ပြန်လည်အသုံးပြုနိုင်သော template များ ဖန်တီးပါ

### 3. ပတ်ဝန်းကျင်များကို သီးခြားခွဲထားပါ
- ဖွံ့ဖြိုးရေးအတွက် သီးခြားပတ်ဝန်းကျင်များ အသုံးပြုပါ/စမ်းသပ်အဆင့်/ထုတ်လုပ်မှု
- စက်တွင်းစက်မှ ထုတ်လုပ်မှုပတ်ဝန်းကျင်သို့ တိုက်ရိုက် ဘယ်တော့မှ မဖြန့်ကျက်ပါနှင့်
- CI/ထုတ်လုပ်မှုပတ်ဝန်းကျင်သို့ ဖြန့်ကျက်ရန် CD pipeline များကို အသုံးပြုပါ

### 4. ဖွဲ့စည်းမှု စီမံခန့်ခွဲခြင်း
- လျှို့ဝှက်ချက်များအတွက် စီမံခန့်ခွဲထားသော identity နှင့် Key Vault ကို အသုံးပြုပါ။ သာမန် `azd env set` တန်ဖိုးများကို စက်တွင်းတွင် plaintext အဖြစ် သိမ်းဆည်းသည်
- ဖွဲ့စည်းမှုကို version control တွင် ထားပါ
- ပတ်ဝန်းကျင်အလိုက် ကွဲပြားသော ဆက်တင်များကို မှတ်တမ်းတင်ပါ

## သင်ယူတိုးတက်မှု အဆင့်များ

### အစပြုသူ (ပထမ 1-2 ပတ်)
1. azd ကို ထည့်သွင်းပြီး အထောက်အထားစိစစ်ပါ
2. ရိုးရှင်းသော template တစ်ခုကို ဖြန့်ကျက်ပါ
3. ပရောဂျက်ဖွဲ့စည်းပုံကို နားလည်ပါ
4. အခြေခံ ကွန်မန်းများကို လေ့လာပါ (up, down, deploy)

### အလယ်အလတ်အဆင့် (3-4 ပတ်)
1. template များကို ပြင်ဆင်ပါ
2. ပတ်ဝန်းကျင် အများအပြားကို စီမံပါ
3. အခြေခံအဆောက်အအုံ ကုဒ်ကို နားလည်ပါ
4. CI ကို စနစ်ထည့်သွင်းပါ/CD pipeline များ

### အဆင့်မြင့် (5 ပတ်နှင့်အထက်)
1. စိတ်ကြိုက် template များ ဖန်တီးပါ
2. အဆင့်မြင့် အခြေခံအဆောက်အအုံ ပုံစံများ
3. ဒေသအများအပြားသို့ ဖြန့်ကျက်ခြင်း
4. လုပ်ငန်းအဆင့် ဖွဲ့စည်းမှုများ

## နောက်တစ်ဆင့်များ

**📖 အခန်း 1 ကို ဆက်လက်လေ့လာရန်:**
- [ထည့်သွင်းခြင်းနှင့် စနစ်ထည့်သွင်းခြင်း](installation.md) - azd ကို ထည့်သွင်းပြီး စနစ်တကျ ပြင်ဆင်ပါ
- [သင့်ပထမဆုံး ပရောဂျက်](first-project.md) - လက်တွေ့သင်ခန်းစာကို ပြီးမြောက်အောင် လုပ်ဆောင်ပါ
- [ဖွဲ့စည်းမှု လမ်းညွှန်](../chapter-03-configuration/configuration.md) - အဆင့်မြင့် ဖွဲ့စည်းမှု ရွေးချယ်စရာများ

**🎯 နောက်အခန်းအတွက် အဆင်သင့်ဖြစ်ပြီလား?**
- [အခန်း 2: AI ကို ဦးစားပေးသော ဖွံ့ဖြိုးရေး](../chapter-02-ai-development/microsoft-foundry-integration.md) - AI အက်ပ်များ စတင်တည်ဆောက်ပါ

## အပိုရင်းမြစ်များ

- [Azure Developer CLI အကျဉ်းချုပ်](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Template ပြခန်း](https://azure.github.io/awesome-azd/)
- [အသိုင်းအဝိုင်း နမူနာများ](https://github.com/Azure-Samples)

---

## 🙋 မကြာခဏမေးလေ့ရှိသော မေးခွန်းများ

### အထွေထွေ မေးခွန်းများ

**မေး: AZD နှင့် Azure CLI တို့၏ ကွာခြားချက်က ဘာလဲ?**

ဖြေ: Azure CLI (`az`) ကို Azure ရင်းမြစ်တစ်ခုချင်းစီကို စီမံရန် အသုံးပြုသည်။ AZD (`azd`) ကို အက်ပ်တစ်ခုလုံးကို စီမံရန် အသုံးပြုသည်။

```bash
# Azure CLI - Low-level resource management
az webapp create --name myapp --resource-group rg
az sql server create --name myserver --resource-group rg
# ...many more commands needed

# AZD - Application-level management
azd up  # Deploys entire app with all resources
```

**ဒီလို စဉ်းစားကြည့်ပါ:**
- `az` = Lego အုတ်တစ်ခုချင်းစီကို ကိုင်တွယ်ခြင်း
- `azd` = Lego အစုံလိုက်ကို ကိုင်တွယ်ခြင်း

---

**မေး: AZD ကို အသုံးပြုရန် Bicep သို့မဟုတ် Terraform ကို သိထားဖို့ လိုသလား?**

ဖြေ: မလိုပါ! Template များဖြင့် စတင်ပါ။
```bash
# Use existing template - no IaC knowledge needed
azd init --template todo-nodejs-mongo .
azd up
```

အခြေခံအဆောက်အအုံကို စိတ်ကြိုက်ပြင်ဆင်ရန် Bicep ကို နောက်မှ လေ့လာနိုင်သည်။ Template များတွင် လေ့လာနိုင်သည့် အလုပ်လုပ်သော နမူနာများ ပါဝင်သည်။

---

**မေး: AZD template များကို လုပ်ဆောင်ရန် ကုန်ကျစရိတ် ဘယ်လောက်ရှိသလဲ?**

ဖြေ: ကုန်ကျစရိတ်သည် ဒေသ၊ SKU၊ လုပ်ဆောင်နေသည့် အချိန်၊ ဒေတာဘေ့စ်မုဒ်နှင့် မော်ဒယ်အသုံးပြုမှုတို့အပေါ် မူတည်သည်။ ဖွံ့ဖြိုးရေးပတ်ဝန်းကျင်တစ်ခုသည် မလှုပ်မရှားဖြစ်နေချိန်တွင်ပင် လစဉ် ကုန်ကျစရိတ်များစွာ ဖြစ်ပေါ်စေနိုင်သည်။ အားလုံးအတွက် တစ်ပြေးညီဖြစ်သော $50-150 အတိုင်းအတာရှိမည်ဟု မယူဆပါနှင့်။

```bash
# Preview resource changes (not prices)
azd provision --preview

# Always cleanup when not using
azd down --force --purge  # Removes all resources
```

**အသုံးဝင်သော အကြံပြုချက်:** ရရှိနိုင်သည့်နေရာများတွင် အခမဲ့အဆင့်များကို အသုံးပြုပါ။
- App Service: F1 (အခမဲ့) အဆင့်
- Azure OpenAI: ယေဘုယျအားဖြင့် အာမခံထားသော လစဉ် အခမဲ့တိုကင် ခွင့်ပြုချက်မရှိပါ။ လက်ရှိ မော်ဒယ်နှင့် ကမ်းလှမ်းချက်စျေးနှုန်းများကို စစ်ဆေးပါ
- Cosmos DB: သတ်မှတ်ချက်ပြည့်မီသော provisioned-throughput အကောင့်များသည် အခမဲ့အဆင့်ကို ရွေးချယ်နိုင်သည်။ serverless template များသည် အလိုအလျောက် အကျုံးမဝင်ပါ

---

**မေး: ရှိပြီးသား Azure ရင်းမြစ်များနှင့် AZD ကို အသုံးပြုနိုင်သလား?**

ဖြေ: ရပါတယ်၊ ဒါပေမဲ့ အစကနေ စတင်တာ ပိုလွယ်ပါတယ်။ အရာအားလုံး၏ ဘဝစက်ဝန်းကို AZD က စီမံသည့်အခါ အကောင်းဆုံး အလုပ်လုပ်သည်။ ရှိပြီးသား ရင်းမြစ်များအတွက်။

```bash
# Option 1: Import existing resources (advanced)
azd init
# Then modify infra/ to reference existing resources

# Option 2: Start fresh (recommended)
azd init --template "<verified-template-name>" .
azd up  # Creates new environment
```

---

**မေး: အဖွဲ့ဝင်များနှင့် ပရောဂျက်ကို ဘယ်လိုမျှဝေရမလဲ?**

ဖြေ: AZD ပရောဂျက်ကို Git သို့ commit လုပ်ပါ (သို့သော် .azure ဖိုဒါကို မထည့်ပါနှင့်):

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

လူတိုင်းသည် တူညီသော template များမှ တူညီသော အခြေခံအဆောက်အအုံကို ရရှိမည်။

---

### ပြဿနာဖြေရှင်းခြင်းဆိုင်ရာ မေးခွန်းများ

**မေး: "azd up" သည် လုပ်ဆောင်နေစဉ် တစ်ဝက်မှာ မအောင်မြင်ခဲ့ပါ။ ဘာလုပ်ရမလဲ?**

ဖြေ: အမှားကို စစ်ဆေးပါ၊ ပြင်ဆင်ပြီးနောက် ထပ်မံကြိုးစားပါ။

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

**အဖြစ်အများဆုံး ပြဿနာ:** Azure subscription မှားရွေးထားခြင်း
```bash
az account list --output table
az account set --subscription "<correct-subscription>"
azd env set AZURE_SUBSCRIPTION_ID "<correct-subscription-id>"
```

---

**မေး: အခြေခံအဆောက်အအုံကို ပြန်မတည်ဆောက်ဘဲ ကုဒ်ပြောင်းလဲမှုများကိုသာ ဘယ်လိုဖြန့်ကျက်ရမလဲ?**

ဖြေ: အသုံးပြုပါ `azd deploy` အစားထိုး၍ `azd up`:

```bash
azd up          # First time: provision + deploy (slow)

# Make code changes...

azd deploy      # Subsequent times: deploy only (fast)
```

အမြန်နှုန်း နှိုင်းယှဉ်ချက်။
- `azd up`: 10-15 မိနစ် (အခြေခံအဆောက်အအုံကို တည်ဆောက်ပေးသည်)
- `azd deploy`: 2-5 မိနစ် (ကုဒ်သာ)

---

**မေး: အခြေခံအဆောက်အအုံ template များကို စိတ်ကြိုက်ပြင်ဆင်နိုင်သလား?**

ဖြေ: ရပါတယ်! ရှိ `infra/`:

```bash
# After azd init
cd infra/
code main.bicep  # Edit in VS Code

# Preview changes
azd provision --preview

# Apply changes
azd provision
```

**အကြံပြုချက်:** အနည်းငယ်စီ ပြောင်းလဲပါ - SKU များကို အရင်ပြောင်းပါ။
```bicep
// infra/main.bicep
sku: {
  name: 'B1'  // Change to 'P1V2' for production
}
```

---

**မေး: AZD ဖန်တီးထားသမျှကို ဘယ်လိုဖျက်ရမလဲ?**

ဖြေ: ကွန်မန်းတစ်ခုတည်းဖြင့် ရင်းမြစ်အားလုံးကို ဖယ်ရှားနိုင်သည်။

```bash
azd down --force --purge

# This deletes:
# - Azure resources/resource groups discovered for the selected environment
# - Supported soft-deleted resources, if purge protection allows
# Local .azure files remain; shared/external resources may remain too.
```

**အောက်ပါအခြေအနေများတွင် အမြဲလုပ်ဆောင်ပါ:**
- template တစ်ခုကို စမ်းသပ်ပြီးသောအခါ
- အခြားပရောဂျက်သို့ ပြောင်းသောအခါ
- အစကနေ ပြန်စလိုသောအခါ

**ကုန်ကျစရိတ် စစ်ဆေးရန်:** Azure တွင် ဖျက်ခြင်းကို အတည်ပြုပြီး ကျန်ရှိနေသော/မျှဝေသုံးစွဲသည့် ရင်းမြစ်များကို စစ်ဆေးပါ။ ယခင်က ဖြစ်ပေါ်ပြီးသော ကုန်ကျစရိတ်များ ဆက်လက်အကျုံးဝင်သည်။

---

**မေး: Azure Portal တွင် ရင်းမြစ်များကို မတော်တဆ ဖျက်မိလျှင် ဘာဖြစ်မလဲ?**

ဖြေ: AZD အခြေအနေသည် လက်ရှိအခြေအနေနှင့် ကွဲလွဲသွားနိုင်သည်။ အစအဆုံး ပြန်စရန် နည်းလမ်း။

```bash
# 1. Delete remaining resources only if that is your intent
azd down --force --purge

# 2. Start fresh
azd up

# Alternative: Let AZD detect and fix
azd provision  # Will create missing resources
```

---

### အဆင့်မြင့် မေးခွန်းများ

**မေး: CI/CD pipeline များတွင် AZD ကို အသုံးပြုနိုင်သလား?**

ဖြေ: ရပါတယ်! GitHub Actions ဥပမာ။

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

**မေး: လျှို့ဝှက်ချက်များနှင့် အရေးကြီးသော ဒေတာများကို ဘယ်လိုကိုင်တွယ်ရမလဲ?**

ဖြေ: Key Vault ကို တိတိကျကျ အသုံးပြုပါ။ `azd env set` သည် သာမန်တန်ဖိုးများကို စက်တွင်းပတ်ဝန်းကျင်ဖိုင်သို့ ရေးသားသည်။ Vault တစ်ခုကို အလိုအလျောက် ဖန်တီးခြင်း၊ အခန်းကဏ္ဍများ သတ်မှတ်ခြင်း သို့မဟုတ် သင့်အက်ပ်ထဲသို့ လျှို့ဝှက်ချက်များ ထည့်သွင်းပေးခြင်း မလုပ်ပါ။

```bash
# Interactive: create/select a Key Vault secret and save its reference
azd env set-secret DATABASE_PASSWORD
```

သင့်တွင် သင့်လျော်သော Vault ခွင့်ပြုချက်များ ရှိရမည်။ သင့်အခြေခံအဆောက်အအုံ/အက်ပ်သည် လျှို့ဝှက်ချက်ကို အသုံးပြုမည့်အရာနှင့် ချိတ်ဆက်ပေးပြီး runtime identity ကို အသုံးပြုခွင့်ပေးရပါမည်။ ဖြေရှင်းပြီးသား လျှို့ဝှက်ချက်တန်ဖိုးများကို မှတ်တမ်းများတွင် မဖော်ပြပါနှင့်။

**ဘယ်တော့မှ commit မလုပ်ပါနှင့်:**
- `.azure/` ဖိုဒါတွင် (ပတ်ဝန်းကျင် ဒေတာ ပါဝင်သည်)
- `.env` ဖိုင်များ (စက်တွင်း လျှို့ဝှက်ချက်များ)
- ချိတ်ဆက်မှု စာကြောင်းများ

---

**မေး: ဒေသအများအပြားသို့ ဖြန့်ကျက်နိုင်သလား?**

ဖြေ: ရပါတယ်၊ ဒေသတစ်ခုစီအတွက် ပတ်ဝန်းကျင်တစ်ခု ဖန်တီးပါ။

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

ဒေသအများအပြားတွင် အမှန်တကယ် အလုပ်လုပ်သော အက်ပ်များအတွက်၊ ဒေသများစွာသို့ တစ်ပြိုင်နက် ဖြန့်ကျက်ရန် Bicep template များကို စိတ်ကြိုက်ပြင်ဆင်ပါ။

---

**မေး: အခက်အခဲကြုံရလျှင် ဘယ်နေရာမှာ အကူအညီရနိုင်သလဲ?**

1. **AZD စာရွက်စာတမ်းများ:** https://learn.microsoft.com/azure/developer/azure-developer-cli/
2. **GitHub ပြဿနာများ:** https://github.com/Azure/azure-dev/issues
3. **Discord:** [Azure Discord](https://discord.gg/microsoft-azure) - #azure-developer-cli ချန်နယ်
4. **Stack Overflow:** Tag `azure-developer-cli`
5. **ဤသင်တန်း:** [ပြဿနာဖြေရှင်းရေး လမ်းညွှန်](../chapter-07-troubleshooting/common-issues.md)

**အသုံးဝင်သော အကြံပြုချက်:** မေးခွန်းမမေးမီ အောက်ပါအတိုင်း လုပ်ဆောင်ပါ။
```bash
azd show       # Shows current state
azd version    # Shows your version
```
အကူအညီကို ပိုမြန်မြန်ရရန် သင့်မေးခွန်းတွင် ဤအချက်အလက်ကို ထည့်ပါ။

---

## 🎓 နောက်တစ်ဆင့်က ဘာလဲ။

ယခု သင်သည် AZD အခြေခံများကို နားလည်ပြီဖြစ်သည်။ သင့်လမ်းကြောင်းကို ရွေးပါ။

### 🎯 အစပြုသူများအတွက်။
1. **နောက်တစ်ဆင့်:** [ထည့်သွင်းခြင်းနှင့် စနစ်ထည့်သွင်းခြင်း](installation.md) - သင့်စက်တွင် AZD ကို ထည့်သွင်းပါ
2. **ထို့နောက်:** [သင့်ပထမဆုံး ပရောဂျက်](first-project.md) - သင့်ပထမဆုံး အက်ပ်ကို ဖြန့်ကျက်ပါ
3. **လေ့ကျင့်ပါ:** ဤသင်ခန်းစာရှိ လေ့ကျင့်ခန်း 3 ခုလုံးကို ပြီးအောင်လုပ်ပါ

### 🚀 AI Developer များအတွက်။
1. **ကျော်ပြီး သွားပါ:** [အခန်း 2: AI ကို ဦးစားပေးသော ဖွံ့ဖြိုးရေး](../chapter-02-ai-development/microsoft-foundry-integration.md)
2. **ဖြန့်ကျက်ပါ:** ဗလာဖြစ်နေသော ပရောဂျက်ဖိုဒါတွင် ဤအရာဖြင့် စတင်ပါ `azd init --template get-started-with-ai-chat .`
3. **လေ့လာပါ:** ဖြန့်ကျက်ရင်း တည်ဆောက်ပါ

### 🏗️ အတွေ့အကြုံရှိသော Developer များအတွက်။
1. **ပြန်လည်သုံးသပ်ပါ:** [ဖွဲ့စည်းမှု လမ်းညွှန်](../chapter-03-configuration/configuration.md) - အဆင့်မြင့် ဆက်တင်များ
2. **လေ့လာကြည့်ပါ:** [ကုဒ်ဖြင့် အခြေခံအဆောက်အအုံ စီမံခန့်ခွဲခြင်း](../chapter-04-infrastructure/provisioning.md) - Bicep ကို အသေးစိတ် လေ့လာပါ
3. **တည်ဆောက်ပါ:** သင့်နည်းပညာစုအတွက် စိတ်ကြိုက် template များ ဖန်တီးပါ

---

**အခန်းများအကြား သွားလာရန်:**
- **📚 သင်တန်း ပင်မစာမျက်နှာ**: [အစပြုသူများအတွက် AZD](../../README.md)
- **📖 လက်ရှိအခန်း**: အခန်း 1 - အခြေခံနှင့် အမြန်စတင်ခြင်း  
- **⬅️ ယခင်**: [သင်တန်း အကျဉ်းချုပ်](../../README.md#-chapter-1-foundation--quick-start)
- **➡️ နောက်**: [ထည့်သွင်းခြင်းနှင့် စနစ်ထည့်သွင်းခြင်း](installation.md)
- **🚀 နောက်အခန်း**: [အခန်း 2: AI ကို ဦးစားပေးသော ဖွံ့ဖြိုးရေး](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->