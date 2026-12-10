# Deployment Guide - AZD Deployments ကို ကျွမ်းကျင်စွာ အသုံးပြုခြင်း

**အခန်းများ လမ်းညွှန်:**
- **📚 သင်တန်း ပင်မစာမျက်နှာ**: [စတင်သူများအတွက် AZD](../../README.md)
- **📖 လက်ရှိအခန်း**: အခန်း ၄ - Infrastructure as Code နှင့် Deployment
- **⬅ယခင်အခန်း**: [အခန်း ၃: Configuration](../chapter-03-configuration/configuration.md)
- **➡နောက်အခန်း**: [အရင်းအမြစ်များ စီမံပံ့ပိုးခြင်း](provisioning.md)
- **🧩 ဤအခန်းတွင်လည်း ပါဝင်သည်**: [ကိုယ်ပိုင် Template ရေးသားခြင်း](custom-templates.md)
- **🚀 နောက်အခန်း**: [အခန်း ၅: Multi-Agent AI Solutions](../../examples/retail-scenario.md)

## နိဒါန်း

> ပြန်လည်သုံးသပ်ထားသည့်နေ့ `azd 1.37.2` (နိုဝင်ဘာ ၂၀၂၆)။ Command များတွင် Bash ကို အသုံးပြုထားပြီး JSON ဥပမာများတွင် `jq`ကို လိုအပ်သည်။ အတိအလင်း စတင်ပြင်ဆင်ထားသည့် todo လေ့ကျင့်ခန်းမှအပ၊ အဆင့်မြင့်ဥပမာများသည် **ပေါင်းစည်းရေး အစိတ်အပိုင်းများ**: ဖြစ်သောကြောင့် သင့်ကိုယ်ပိုင် source၊ infrastructure၊ စမ်းသပ်မှုများနှင့် script များကို ထည့်ပေးရပါမည်။ ဤသုံးသပ်မှုတွင် Azure deployment များကို လုပ်ဆောင်ခဲ့ခြင်း မရှိပါ။

ဤပြည့်စုံသောလမ်းညွှန်တွင် Azure Developer CLI ကို အသုံးပြု၍ application များကို deploy လုပ်ရာတွင် သိထားရန်လိုအပ်သမျှ—အခြေခံ single-command deployment များမှ custom hook များ၊ environment အများအပြားနှင့် CI/CD ပေါင်းစည်းမှုပါဝင်သည့် အဆင့်မြင့် production အခြေအနေများအထိ—ကို ဖော်ပြထားသည်။ လက်တွေ့ဥပမာများနှင့် အကောင်းဆုံးလုပ်ထုံးလုပ်နည်းများဖြင့် deployment lifecycle တစ်ခုလုံးကို ကျွမ်းကျင်အောင် လေ့လာပါ။

## သင်ယူမှု ရည်မှန်းချက်များ

ဤလမ်းညွှန်ကို ပြီးမြောက်သည့်အခါ သင်သည်—
- Azure Developer CLI deployment command များနှင့် workflow အားလုံးကို ကျွမ်းကျင်စွာ အသုံးပြုနိုင်မည်
- အရင်းအမြစ်များ စီမံပံ့ပိုးခြင်းမှ စောင့်ကြည့်ခြင်းအထိ deployment lifecycle တစ်ခုလုံးကို နားလည်မည်
- deployment မတိုင်မီနှင့် ပြီးနောက် အလိုအလျောက်လုပ်ဆောင်ရန် custom deployment hook များကို အကောင်အထည်ဖော်မည်
- environment အလိုက် သတ်မှတ်ချက်များဖြင့် environment အများအပြားကို စီစဉ်သတ်မှတ်မည်
- blue-green နှင့် canary deployment များအပါအဝင် အဆင့်မြင့် deployment နည်းဗျူဟာများကို ပြင်ဆင်မည်
- azd deployment များကို CI/CD pipeline များနှင့် DevOps workflow များတွင် ပေါင်းစည်းမည်

## သင်ယူမှု ရလဒ်များ

သင်တန်းပြီးဆုံးချိန်တွင် သင်သည်—
- azd deployment workflow အားလုံးကို ကိုယ်တိုင်လုပ်ဆောင်ပြီး ပြဿနာဖြေရှင်းနိုင်မည်
- hook များကို အသုံးပြု၍ custom deployment automation ကို ဒီဇိုင်းရေးဆွဲပြီး အကောင်အထည်ဖော်နိုင်မည်
- သင့်လျော်သော security နှင့် monitoring ပါဝင်သည့် production အတွက် အသင့်ဖြစ်သော deployment များကို စီစဉ်နိုင်မည်
- ရှုပ်ထွေးသော environment အများအပြားပါဝင်သည့် deployment အခြေအနေများကို စီမံနိုင်မည်
- deployment စွမ်းဆောင်ရည်ကို အကောင်းဆုံးဖြစ်အောင် ပြုလုပ်ပြီး rollback နည်းဗျူဟာများကို အကောင်အထည်ဖော်နိုင်မည်
- azd deployment များကို လုပ်ငန်းအဆင့် DevOps လုပ်ထုံးလုပ်နည်းများတွင် ပေါင်းစည်းနိုင်မည်

## Deployment အကျဉ်းချုပ်

Azure Developer CLI တွင် deployment command အမျိုးမျိုး ပါဝင်သည်—
- `azd up` - လုပ်ငန်းစဉ်အပြည့်အစုံ (provision + deploy)
- `azd provision` - ဖန်တီးခြင်း/Azure အရင်းအမြစ်များကိုသာ အပ်ဒိတ်လုပ်ခြင်း
- `azd deploy` - Application code ကိုသာ deploy လုပ်ခြင်း
- `azd package` - Application များကို build လုပ်ပြီး package ပြုလုပ်ခြင်း

## အခြေခံ Deployment Workflow များ

### Deployment အပြည့်အစုံ (azd up)
Project အသစ်များအတွက် အသုံးအများဆုံး workflow—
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

### Infrastructure သာ Deployment လုပ်ခြင်း
Azure အရင်းအမြစ်များကိုသာ အပ်ဒိတ်လုပ်ရန် လိုအပ်သည့်အခါ—
```bash
# Provision/update infrastructure
azd provision

# Provision with dry-run to preview changes
azd provision --preview

# Provisioning applies infrastructure, not an azure.yaml service selection.
# In a configured layered project, use: azd provision <layer-name>
```

### Code သာ Deployment လုပ်ခြင်း
Application ကို လျင်မြန်စွာ အပ်ဒိတ်လုပ်ရန်—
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

### ✅ Deployment အတည်ပြုခြင်း

Deployment လုပ်ပြီးတိုင်း အောင်မြင်မှုရှိမရှိ အတည်ပြုပါ—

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

**အောင်မြင်မှု သတ်မှတ်ချက်များ:**
- ✅ `azd show` မျှော်မှန်းထားသည့် service ရည်မှန်းချက်/URL များကို မှန်ကန်စွာ ဖြေရှင်းပေးသည်
- ✅ အမှန်တကယ် application route များသို့ ပေးပို့သော request များက မျှော်မှန်းထားသည့် status နှင့် body ကို ပြန်ပေးသည်
- ✅ ပြီးခဲ့သည့် ၅ မိနစ်အတွင်း error log မရှိပါ
- ✅ Application သည် စမ်းသပ်ရန်ပေးပို့သော request များကို တုံ့ပြန်သည်

## 🏗️ Deployment လုပ်ငန်းစဉ်ကို နားလည်ခြင်း

### Hook များကို ယခုမှ စလေ့လာမည်လား။ ဤနေရာမှ စတင်ပါ

တစ်ခု **hook** ဆိုသည်မှာ deploy လုပ်ငန်းစဉ်၏ သတ်မှတ်ထားသော အချိန်—provisioning မတိုင်မီ သို့မဟုတ် ပြီးနောက်၊ သင့် code ကို deploy မလုပ်မီ သို့မဟုတ် လုပ်ပြီးနောက်—တွင် azd က အလိုအလျောက် လုပ်ဆောင်ပေးသော command တစ်ခုဖြစ်သည်။ ၎င်းတို့သည် database ထဲသို့ အချက်အလက်ထည့်ခြင်း၊ migration လုပ်ခြင်း၊ asset များ build လုပ်ခြင်း သို့မဟုတ် live app ကို smoke-test လုပ်ခြင်းကဲ့သို့ deployment တစ်ခုနှင့် အမြဲတွဲပါလာသည့် အလုပ်ငယ်များကို အလိုအလျောက်လုပ်ဆောင်နိုင်စေသည်။

| Hook | လုပ်ဆောင်သည့်အချိန်… | အများဆုံးအသုံးပြုသည့်အရာ |
|------|-------|------------|
| `preprovision` | အရင်းအမြစ်များ မဖန်တီးမီ | ကြိုတင်လိုအပ်ချက်များကို စစ်ဆေးခြင်း၊ registry သို့ login ဝင်ခြင်း |
| `postprovision` | အရင်းအမြစ်များ ရှိလာပြီးနောက် | အရင်းအမြစ်များကို စီစဉ်သတ်မှတ်ခြင်း၊ database ကို ပြင်ဆင်ခြင်း |
| `predeploy` | Code ကို deploy မလုပ်မီ | front-end asset များ build လုပ်ခြင်း၊ unit test များ လုပ်ဆောင်ခြင်း |
| `postdeploy` | Code အသုံးပြုနိုင်ပြီးနောက် | DB migration လုပ်ခြင်း၊ endpoint ကို smoke-test လုပ်ခြင်း |

Hook များကို သင့် `azure.yaml`တွင် ထည့်သွင်းထားသည်။ ဤသည်မှာ အရိုးရှင်းဆုံး ဥပမာဖြစ်ပြီး deployment ပြီးနောက် စာတိုတစ်ခုကိုသာ ပြသသည်—

```yaml
# azure.yaml
hooks:
  postdeploy:
    shell: sh
    run: echo "Deployment finished! 🎉"
```

ဒါပါပဲ—နောက်တစ်ကြိမ် `azd up`ကို run လုပ်သည့်အခါ စာတိုကို အလိုအလျောက် ပြသမည်။ စမ်းသပ်ရန်အတွက် deploy အပြည့်အစုံ မလုပ်ဘဲ hook တစ်ခုတည်းကိုလည်း run လုပ်နိုင်သည်—

```bash
azd hooks run postdeploy
```

အောက်ပါအဆင့်များတွင် လက်တွေ့အသုံးပြုသည့် hook များကို ပြထားသည် (migration၊ စမ်းသပ်မှု၊ အတည်ပြုမှု) တို့ကို အဆင့်တစ်ခုစီအတွက် ဖော်ပြထားသည်။

### အဆင့် ၁: Pre-Provision Hook များ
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

### အဆင့် ၂: Infrastructure Provisioning
- Infrastructure template များကို ဖတ်ယူသည် (Bicep/Terraform)
- Azure အရင်းအမြစ်များကို ဖန်တီးခြင်း သို့မဟုတ် အပ်ဒိတ်လုပ်ခြင်း
- networking နှင့် security ကို စီစဉ်သတ်မှတ်ခြင်း
- monitoring နှင့် logging ကို ပြင်ဆင်ခြင်း

### အဆင့် ၃: Post-Provision Hook များ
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

### အဆင့် ၄: Application Packaging
- Application code ကို build လုပ်ခြင်း
- deployment artifact များ ဖန်တီးခြင်း
- ပစ်မှတ် platform အတွက် package ပြုလုပ်ခြင်း (container၊ ZIP file စသည်တို့)

### အဆင့် ၅: Pre-Deploy Hook များ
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

### အဆင့် ၆: Application Deployment
- package ပြုလုပ်ထားသော application များကို Azure service များသို့ deploy လုပ်ခြင်း
- configuration setting များကို အပ်ဒိတ်လုပ်ခြင်း
- service များကို စတင်ခြင်း/သို့မဟုတ် ပြန်လည်စတင်ခြင်း

### အဆင့် ၇: Post-Deploy Hook များ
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

### Hook အမှားများကို ကိုင်တွယ်ခြင်း

ပုံမှန်အားဖြင့် **hook command တစ်ခုက သုညမဟုတ်သော code ဖြင့် ထွက်ပါက azd သည် လုပ်ဆောင်မှုတစ်ခုလုံးကို ရပ်တန့်သည်.** ဤသည်မှာ အများအားဖြင့် သင်လိုချင်သည့်အရာဖြစ်သည်—migration မအောင်မြင်ပါက ပျက်နေသော app ကို တင်ပို့မည့်အစား deploy ကို ရပ်တန့်သင့်သည်။ သို့သော် hook များကို သတိထားရေးသားရန် လိုအပ်သည်။

**၁။ မအောင်မြင်မှုကို ထင်ရှားစွာ၊ ရည်ရွယ်ချက်ရှိရှိ ဖော်ပြပါ.** နောက်ဆုံး command က သုညမဟုတ်သော exit code ကို ပြန်ပေးသည့်အခါ hook တစ်ခု မအောင်မြင်ပါ။ Shell script များတွင် `set -e` ကို ထည့်သုံးခြင်းဖြင့် ပထမဆုံး command မအောင်မြင်သည်နှင့် ရပ်တန့်စေပြီး တိတ်တဆိတ် ဆက်မလုပ်တော့ပါ—

```yaml
hooks:
  predeploy:
    shell: sh
    run: |
      set -e                      # stop on the first error
      npm run test:unit           # if tests fail, the deploy halts here
      npm run db:migrate
```

**၂။ azd ကို မရပ်တန့်စေဘဲ hook မအောင်မြင်နိုင်အောင် ခွင့်ပြုပါ.** အရေးမကြီးသော အဆင့်များအတွက် (ဥပမာ cache ကို ရွေးချယ်အပူပေးခြင်း၊ အတတ်နိုင်ဆုံး အသိပေးချက်ပို့ခြင်း)အတွက် `continueOnError: true`ကို သတ်မှတ်ပါ။ azd သည် မအောင်မြင်မှုကို log လုပ်သော်လည်း ဆက်လက်လုပ်ဆောင်သည်—

```yaml
hooks:
  postdeploy:
    shell: sh
    continueOnError: true         # a failure here won't fail 'azd up'
    run: curl -f "$WEB_URL/warmup"
```

**၃။ အပြည့်အစုံ မလုပ်ဆောင်မီ hook များကို သီးခြားစမ်းသပ်ပါ.** hook တစ်ခုကို ပြဿနာရှာရန် `azd up` ကို run လုပ်စရာမလိုပါ—၎င်းကို သီးခြား run လုပ်ပြီး လျင်မြန်စွာ ပြင်ဆင်စမ်းသပ်ပါ—

```bash
azd hooks run predeploy          # runs the matching project/service hooks
azd hooks run postdeploy --service api
```

**၄။ OS အလိုက် ကွဲပြားသော shell များကို သတိပြုပါ.** အသုံးပြုသော hook တစ်ခုသည် `shell: pwsh` ၎င်းကို run လုပ်မည့်စက်တွင် PowerShell ထည့်သွင်းထားရန် လိုအပ်သည် (CI agent များအပါအဝင်)။ အကျယ်ပြန့်ဆုံး တွဲဖက်အသုံးပြုနိုင်မှုအတွက် `shell: sh` ကို အသုံးပြုပါ၊ သို့မဟုတ် `windows` နှင့် `posix` ပုံစံနှစ်မျိုးလုံးကို ပံ့ပိုးပါ—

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

> **ပြဿနာရှာဖွေရေး အကြံပြုချက်:** မည်သည့် azd command ကိုမဆို `--debug` ဖြင့် run လုပ်ပါက hook command အပြည့်အစုံနှင့် ၎င်း၏ output အားလုံးကို မြင်ရမည်—local တွင် အလုပ်လုပ်သော်လည်း CI တွင် မအောင်မြင်သော hook ကို ရှာဖွေရာတွင် အလွန်အသုံးဝင်သည်။

## 🎛️ Deployment Configuration

### Service အလိုက် Deployment Setting များ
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

### Environment အလိုက် Configuration များ

ဤအရာများသည် ဒေသတွင်းရှိ azd value များသာဖြစ်သည်။ Infrastructure/နှင့် runtime configuration သို့ အတိအလင်း ချိတ်ဆက်သတ်မှတ်ပါ။ `NODE_ENV` ပုံမှန်အားဖြင့် `production` staging deployment အပါအဝင် deploy လုပ်ထားသော Node app အတွက် ဖြစ်သည်။ deployment အဆင့်များကို ခွဲခြားရန် app သီးသန့် variable တစ်ခုကို အသုံးပြုပါ။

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

## 🔧 အဆင့်မြင့် Deployment အခြေအနေများ

### Service အများအပြားပါဝင်သော Application များ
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

### Blue-Green Deployment များ

**လုပ်ငန်းဆောင်ရွက်မှုကို ရှင်းပြသည့် နမူနာ:** environment နှစ်ခုလုံး၊ မျှဝေသုံးစွဲသော traffic-routing အလွှာနှင့် အောက်ပါ script နှစ်ခုကို သင်ကိုယ်တိုင် ပံ့ပိုးရပါမည်။ azd သည် traffic ကို အလိုအလျောက် ပြောင်းလဲပေးခြင်း သို့မဟုတ် rollback လုပ်ရန် အဆင်သင့်ဖြစ်မဖြစ် အတည်ပြုပေးခြင်း မရှိပါ။ စမ်းသပ်မှုအောင်မြင်ပြီး rollback မလိုတော့သည်အထိ green ကို ထိန်းထားပါ။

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

### Canary Deployment များ
```bash
# Requires an existing Container App in multiple-revision mode and two
# ready revisions. Replace placeholders with actual revision names.
az containerapp ingress traffic set \
  --name "<app-name>" --resource-group "<rg-name>" \
  --revision-weight "<stable-revision>=90" "<canary-revision>=10"
```

Traffic ခွဲဝေသတ်မှတ်ခြင်းသည် Container Apps configuration (Bicep သို့မဟုတ် Azure CLI)တွင် ပါဝင်ပြီး `azure.yaml` `trafficSplit` property မဟုတ်ပါ။ Preview/provisioning နှင့် နောက်ပိုင်း deploy များတွင် သင်ရွေးချယ်ထားသော revision mode နှင့် routing rule များကို ထိန်းသိမ်းထားရမည်။

### အဆင့်လိုက် Deployment များ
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

## 🐳 Container Deployment များ

### Container App Deployment များ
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

runtime secret များကို `configuration.secrets`/`secretRef` (သို့မဟုတ် Key Vault reference များဖြင့်) ပြင်ဆင်သတ်မှတ်ပြီး Container App infrastructure တွင် `template.scale` ကို အသုံးပြုကာ scaling ကို စီစဉ်ပါ။ Service-level `secrets` သို့မဟုတ် `scale` property များကို `azure.yaml`.

### တွင် မိမိစိတ်ကြိုက် ထည့်မသတ်မှတ်ပါနှင့်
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

## ⚡ စွမ်းဆောင်ရည် အကောင်းဆုံးဖြစ်အောင် ပြုလုပ်ခြင်း

### Service အလိုက် Deployment များ
```bash
# Deploy a specific service for faster iteration
azd deploy web
azd deploy api

# Deploy all services
azd deploy
```

### Build Cache အသုံးပြုခြင်း
```yaml
# azure.yaml fragment - assumes package.json has a build script
services:
  web:
    project: ./src/web
    language: js
    host: appservice
    dist: dist
```

ပုံမှန် Node workflow သည် package script များကို အသုံးပြုပြီး service `prepackage` hook များက လိုအပ်သော အဆင့်များကို ထပ်ထည့်နိုင်သည်။ Docker layer caching သည် service build command သတ်မှတ်ခြင်းနှင့် သီးခြားဖြစ်သည်။

### Code Deployment များကို ထိရောက်စေခြင်း
```bash
# Use azd deploy (not azd up) for code-only changes
# This skips infrastructure provisioning and is much faster
azd deploy

# Deploy specific service for fastest iteration
azd deploy api
```

## 🔍 Deployment ကို စောင့်ကြည့်ခြင်း

### Deployment ကို အချိန်နှင့်တစ်ပြေးညီ စောင့်ကြည့်ခြင်း
```bash
# Monitor application in real-time
azd monitor --live

# View application logs
azd monitor --logs

# Check deployment status
azd show
```

### Health Check များ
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

သင့် app တွင် `/health`ကို အကောင်အထည်ဖော်ထားရမည်။ azd က ၎င်းကို အလိုအလျောက် ပံ့ပိုးပေးခြင်း မရှိပါ။ ယေဘုယျသုံးနိုင်သော `azure.yaml` `healthCheck` service property မရှိပါ။

### Deployment ပြီးနောက် အတည်ပြုခြင်း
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

## 🔐 Security ဆိုင်ရာ ထည့်သွင်းစဉ်းစားချက်များ

### Secret များကို စီမံခန့်ခွဲခြင်း
```bash
# Interactive Key Vault reference setup; requires appropriate vault permissions
azd env set-secret DATABASE_PASSWORD
azd env set-secret JWT_SECRET
azd env set-secret API_KEY
```

`azd env set ... --secret` သည် မမှန်ကန်ပါ။ ပုံမှန် environment value များကို local တွင် plaintext အဖြစ် သိမ်းဆည်းသည်။ read command များက ၎င်းတို့ကို ဖုံးကွယ်ပေးမည်ဟု မယူဆပါနှင့်။ အထက်ပါ command များသည် Key Vault reference များကို သိမ်းဆည်းပေးသော်လည်း သင့် infrastructure/application က secret များကို ဆက်လက်အသုံးပြုရပြီး runtime identity ကိုလည်း ဝင်ရောက်ခွင့်ပေးရမည်။

### Network Security
Bicep တွင် network parameter များကို သတ်မှတ်အသုံးပြုပြီး `infra/main.parameters.json`တွင် ချိတ်ဆက်သတ်မှတ်ပါ။ ယေဘုယျသုံးနိုင်သော `infra.parameters` overlay သည် `azure.yaml`တွင် မရှိပါ။ ဥပမာစာရွက်စာတမ်းတွင် သုံးထားသော range `203.0.113.0/24` နှင့် `198.51.100.0/24` တို့သည် အမှန်တကယ် office/VPN network များ မဟုတ်ပါ။ ခွင့်ပြုထားသော network range များဖြင့် အစားထိုးပါ။

### Identity နှင့် Access Management
Container App ၏ `identity` ကို Bicep တွင် ဖွင့်ပြီး vault scope တွင် လိုအပ်သော Key Vault data-plane role ကို သတ်မှတ်ပါ။ ထို resource တွင် အမည်သတ်မှတ်ထားသော Key Vault-backed secret များနှင့် runtime reference များကို ပြင်ဆင်ပါ။ `identity` နှင့် `keyVault` တို့သည် ယေဘုယျ azd service property များ မဟုတ်ပါ။ ကြည့်ရန် [Authentication နှင့် Managed Identity](../chapter-03-configuration/authsecurity.md).

## 🚨 Rollback နည်းဗျူဟာများ

### လျင်မြန်စွာ Rollback လုပ်ခြင်း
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

### Infrastructure ကို Rollback လုပ်ခြင်း
```bash
# Preview infrastructure changes before applying
azd provision --preview

# For infrastructure rollback, use version control:
git revert HEAD  # Revert infrastructure changes
azd provision    # Apply previous infrastructure state
```

### Database Migration ကို Rollback လုပ်ခြင်း
```bash
#!/bin/bash
# scripts/rollback-database.sh

echo "Rolling back database migrations..."
npm run db:rollback

echo "Validating database state..."
npm run db:validate

echo "Database rollback completed"
```

## 📊 Deployment အချက်အလက်များ

### Deployment စွမ်းဆောင်ရည်ကို မှတ်တမ်းတင်ခြင်း
```bash
# View current deployment status
azd show

# Monitor application with Application Insights
azd monitor --overview

# View live metrics
azd monitor --live
```

### စိတ်ကြိုက် Metric များ စုဆောင်းခြင်း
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

## 🎯 အကောင်းဆုံးလုပ်ထုံးလုပ်နည်းများ

### ၁။ Environment များ တစ်သမတ်တည်းဖြစ်စေခြင်း
```bash
# Use consistent naming
azd env new dev-$(whoami)
azd env new staging-$(git rev-parse --short HEAD)
azd env new production-v1

# Maintain environment parity
./scripts/sync-environments.sh
```

### ၂။ Infrastructure ကို အတည်ပြုခြင်း
```bash
# Preview infrastructure changes before deployment
azd provision --preview

# Use ARM/Bicep linting
az bicep lint --file infra/main.bicep

# Validate Bicep syntax
az bicep build --file infra/main.bicep
```

### ၃။ စမ်းသပ်မှု ပေါင်းစည်းခြင်း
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

### ၄။ စာရွက်စာတမ်းနှင့် Logging
```bash
# Document deployment procedures
echo "# Deployment Log - $(date)" >> DEPLOYMENT.md
echo "Environment: $(azd env get-value AZURE_ENV_NAME)" >> DEPLOYMENT.md
echo "Services deployed: $(azd show --output json | jq -r '.services | keys | join(", ")')" >> DEPLOYMENT.md
```

## နောက်တစ်ဆင့်များ

- [အရင်းအမြစ်များ စီမံပံ့ပိုးခြင်း](provisioning.md) - Infrastructure စီမံခန့်ခွဲမှုကို အသေးစိတ်လေ့လာပါ
- [Deployment မတိုင်မီ စီစဉ်ခြင်း](../chapter-06-pre-deployment/capacity-planning.md) - သင့် deployment နည်းဗျူဟာကို စီစဉ်ပါ
- [အဖြစ်များသော ပြဿနာများ](../chapter-07-troubleshooting/common-issues.md) - Deployment ပြဿနာများကို ဖြေရှင်းပါ
- [အကောင်းဆုံးလုပ်ထုံးလုပ်နည်းများ](../chapter-07-troubleshooting/debugging.md) - Production အတွက် အသင့်ဖြစ်သော deployment နည်းဗျူဟာများ

## 🎯 လက်တွေ့ Deployment လေ့ကျင့်ခန်းများ

### လေ့ကျင့်ခန်း ၁: အဆင့်လိုက် Deployment Workflow (မိနစ် ၂၀)
**ရည်မှန်းချက်**: အပြည့်အစုံနှင့် အဆင့်လိုက် deployment များ၏ ကွာခြားချက်ကို ကျွမ်းကျင်စွာ နားလည်ရန်

**စတင်ရန် လိုအပ်ချက်များ:** Bash၊ Node.js 22၊ Git၊ azd sign-in နှင့် deployment ခွင့်ပြုချက်ရှိသော Azure subscription တစ်ခု။ Directory အသစ်တစ်ခုတွင် လုပ်ဆောင်ပါ။ ငွေကောက်ခံနိုင်သော App Service/နှင့် Cosmos DB အရင်းအမြစ်များကို မျှော်မှန်းထားပါ။ ကြာချိန်သည် region နှင့် template ပေါ်မူတည်သည်။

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

**အောင်မြင်မှု သတ်မှတ်ချက်များ:**
- [ ] command နှစ်ခုစလုံးအတွက် ကြာချိန်ကို မှတ်တမ်းတင်ပါ (ကြာချိန်ကို အာမခံ၍ မရပါ)
- [ ] command နှစ်ခုစလုံး အောင်မြင်စွာ ပြီးဆုံးသည်
- [ ] API သည် ပုံမှန်အလုပ်လုပ်နေဆဲဖြစ်သည်။ comment သာပြောင်းလဲခြင်းသည် UI တွင် မြင်သာသော ပြောင်းလဲမှု မဟုတ်ပါ
- [ ] ပြီးနောက် infrastructure မပြောင်းလဲပါ `azd deploy`

**သင်ယူမှု ရလဒ်**: `azd deploy` သည် infrastructure provisioning ကို ကျော်သွားသည်။ သတ်မှတ်ထားသော ရာခိုင်နှုန်းအတိုင်း ပိုမိုမြန်မည်ဟု မယူဆဘဲ တိုင်းတာထားသော ကြာချိန်များကို နှိုင်းယှဉ်ပါ။

### လေ့ကျင့်ခန်း ၂: Custom Deployment Hook များ (မိနစ် ၃၀)
**ရည်မှန်းချက်**: deployment မတိုင်မီနှင့် ပြီးနောက် အလိုအလျောက်လုပ်ဆောင်မှုကို အကောင်အထည်ဖော်ရန်

**စတင်ရန် လိုအပ်ချက်များ:** စတင်ပြင်ဆင်ပြီးသော `deployment-practice` အထက်ပါ project။ ၎င်းကို ရှင်းလင်းဖယ်ရှားပြီးပါက code-only deployment ကို မစမ်းသပ်မီ `azd up` ကို ထပ်မံလုပ်ဆောင်ပါ။ အောက်ပါ validation တွင် မရှိသော root `test:unit` script ကို မသုံးဘဲ API ၏ အမှန်တကယ် build script ကို အသုံးပြုသည်။ Template ၏ API test များအတွက် database အသုံးပြုခွင့်ကို ပြင်ဆင်ထားရန် လိုအပ်ပြီး ၎င်းတို့သည် သီးခြား unit test များ မဟုတ်ပါ။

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

**အောင်မြင်မှု သတ်မှတ်ချက်များ:**
- [ ] Pre-deploy script သည် deployment မတိုင်မီ အလုပ်လုပ်သည်
- [ ] Build validation မအောင်မြင်ပါက deployment ရပ်တန့်သည်
- [ ] Post-deploy smoke test သည် health ကို အတည်ပြုသည်
- [ ] Hook များသည် မှန်ကန်သော အစီအစဉ်အတိုင်း အလုပ်လုပ်သည်

### လေ့ကျင့်ခန်း ၃: Environment အများအပြားအတွက် Deployment နည်းဗျူဟာ (မိနစ် ၄၅)
**ရည်မှန်းချက်**: အဆင့်လိုက် deployment workflow ကို အကောင်အထည်ဖော်ရန် (dev → staging → production)

**စတင်ရန်အခြေအနေ:** အစပြုသတ်မှတ်ပြီးသား todo ပရောဂျက်တစ်ခုတည်းကို `jq`. အောက်ပါ environment များကို အမှန်တကယ် subscription/တည်နေရာတန်ဖိုးများ (သို့မဟုတ် သတ်မှတ်ပါ `AZURE_SUBSCRIPTION_ID`/`AZURE_LOCATION` တစ်ခုစီတွင်) **မတိုင်မီ** no-prompt workflow ကို လုပ်ဆောင်ပါ။ ပျောက်ဆုံးနေသောတန်ဖိုးများကို ကိုယ်တိုင်ဖြည့်သွင်းမည့်အစား ၎င်းသည် ရည်ရွယ်ချက်ရှိရှိ မအောင်မြင်စေပါသည်။ အမှန်တကယ် production subscription မဟုတ်ဘဲ စွန့်ပစ်အသုံးပြုနိုင်သော လေ့ကျင့်ရေး environment များကိုသာ အသုံးပြုပါ။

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

**အောင်မြင်မှု စံသတ်မှတ်ချက်များ:**
- [ ] Dev environment ကို အောင်မြင်စွာ deploy လုပ်နိုင်သည်
- [ ] Staging environment ကို အောင်မြင်စွာ deploy လုပ်နိုင်သည်
- [ ] Production အတွက် ကိုယ်တိုင်အတည်ပြုချက် လိုအပ်သည်
- [ ] Environment အားလုံးတွင် အလုပ်လုပ်သော health check များ ရှိသည်
- [ ] လိုအပ်ပါက ယခင်အခြေအနေသို့ ပြန်လှည့်နိုင်သည်

### လေ့ကျင့်ခန်း ၄: Rollback မဟာဗျူဟာ (၂၅ မိနစ်)
**ရည်မှန်းချက်**: Git ကို အသုံးပြု၍ deployment rollback ကို အကောင်အထည်ဖော်ပြီး စမ်းသပ်ရန်

**စတင်ရန်အခြေအနေ:** အခြေခံ source code အားလုံးကို commit လုပ်ထားပြီး၊ Git working tree သန့်ရှင်းကာ၊ စွန့်ပစ်အသုံးပြုနိုင်သော သတ်မှတ်ပြင်ဆင်ပြီးသား environment တစ်ခုရှိသည့် todo template ၏ သီးခြားလေ့ကျင့်ရေး checkout တစ်ခု။ အမှန်တကယ် production ပရောဂျက်တွင် ရည်ရွယ်ချက်ရှိရှိ ချို့ယွင်းမှုများကို မည်သည့်အခါမျှ မဖန်တီးပါနှင့်။ `APP_VERSION` အောက်ပါအရာသည် app ထဲသို့ ကိုယ်တိုင်ချိတ်ဆက်မထားပါက မှတ်တမ်းတင်ခြင်းသက်သက်သာ ဖြစ်သည်။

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

**အောင်မြင်မှု စံသတ်မှတ်ချက်များ:**
- [ ] deployment မအောင်မြင်မှုများကို သိရှိနိုင်သည်
- [ ] Rollback script သည် အလိုအလျောက် လုပ်ဆောင်သည်
- [ ] အက်ပလီကေးရှင်းသည် အလုပ်လုပ်နေသောအခြေအနေသို့ ပြန်ရောက်သည်
- [ ] Rollback ပြီးနောက် health check များ အောင်မြင်သည်

## 📊 Deployment မက်ထရစ်များကို ခြေရာခံခြင်း

### သင်၏ Deployment စွမ်းဆောင်ရည်ကို ခြေရာခံပါ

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

**သင်၏ မက်ထရစ်များကို ဆန်းစစ်ပါ:**
```bash
# View deployment history
cat deployment-metrics.csv

# Calculate average deployment time
awk -F',' '{sum+=$2; count++} END {print "Average: " sum/count "s"}' deployment-metrics.csv
```

## ထပ်ဆောင်းရင်းမြစ်များ

- [Azure Developer CLI Deployment ကိုးကားချက်](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/reference)
- [Azure App Service Deployment](https://learn.microsoft.com/en-us/azure/app-service/deploy-local-git)
- [Azure Container Apps Deployment](https://learn.microsoft.com/en-us/azure/container-apps/deploy-artifact)
- [Azure Functions Deployment](https://learn.microsoft.com/en-us/azure/azure-functions/functions-deployment-slots)

---

**လမ်းညွှန်မှု**
- **ယခင်သင်ခန်းစာ**: [သင်၏ ပထမဆုံးပရောဂျက်](../chapter-01-foundation/first-project.md)
- **နောက်သင်ခန်းစာ**: [ရင်းမြစ်များ စီမံပေးခြင်း](provisioning.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->