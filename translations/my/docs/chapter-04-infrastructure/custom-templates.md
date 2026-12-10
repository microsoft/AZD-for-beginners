# ကိုယ်ပိုင် azd Template ရေးသားခြင်း

**အခန်းအလိုက် လမ်းညွှန်:**
- **📚 သင်ခန်းစာပင်မစာမျက်နှာ**: [စတင်သူများအတွက် AZD](../../README.md)
- **📖 လက်ရှိအခန်း**: အခန်း ၄ - Infrastructure as Code နှင့် Deployment
- **⬅ယခင်**: [Deployment လမ်းညွှန်](deployment-guide.md)
- **🚀 နောက်တစ်ခု**: [အခန်း ၅: Multi-Agent Solutions](../chapter-05-multi-agent/README.md)

> ပြန်လည်စစ်ဆေးထားသည့်ရက် `azd 1.37.2` (နိုဝင်ဘာ ၂၀၂၆)။ ဤသည်မှာ **တစ်စိတ်တစ်ပိုင်းဖိုင်များပါဝင်သော ရေးသားနည်းလမ်းညွှန်ဖြစ်ပြီး**, ပြီးပြည့်စုံသော template မဟုတ်ပါ။ Deployment မလုပ်မီ application code နှင့် `modules/web.bicep` ၎င်း၏ environment၊ registry၊ Container App နှင့် outputs များကို သင်ဖြည့်စွက်ပေးရမည်။ ဤသုံးသပ်ချက်တွင် Azure provisioning ကို မလုပ်ဆောင်ခဲ့ပါ။

## မိတ်ဆက်

ယခုအချိန်အထိ သင်သည် *အသုံးပြုခဲ့ပြီး* ပါဝင်သည့် template များကို `azd init --template <name>`။ သို့သော် သင့်အဖွဲ့နှစ်သက်သည့် project ဖွဲ့စည်းပုံ—ဥပမာ Cosmos DB နှင့် သင့်တော်သော monitoring ပါဝင်သည့် Container App—ကို ရရှိလာသည့်အခါ ၎င်းကို ကိုယ်ပိုင်ပြန်လည်အသုံးပြုနိုင်သော template အဖြစ် ပြောင်းလဲလိုမည်ဖြစ်သည်။ Template ဆိုသည်မှာ azd က ဖတ်ရှုနိုင်ရန် ကြိုတင်သတ်မှတ်ထားသော ဖွဲ့စည်းပုံပါဝင်သည့် Git repository တစ်ခုသာဖြစ်သည်။ ဤသင်ခန်းစာတွင် ၎င်းကို အစမှစတင်တည်ဆောက်ခြင်း၊ စမ်းသပ်ခြင်းနှင့် (ဆန္ဒရှိပါက) community gallery တွင် ထုတ်ဝေခြင်းတို့ကို ပြသထားသည်။

## သင်ယူရမည့် ရည်မှန်းချက်များ

ဤသင်ခန်းစာအပြီးတွင် သင်သည်-
- မည်သည့်အရာများကြောင့် folder တစ်ခုကို "azd template" ဟု သတ်မှတ်နိုင်ကြောင်း နားလည်မည်
- လိုအပ်သောဖိုင်များနှင့် folder ဖွဲ့စည်းပုံကို သိရှိမည်
- ထည့်သွင်းမည် `azure.yaml` နှင့် `infra/` အခြားသူများ ပြန်လည်အသုံးပြုနိုင်မည့်အရာများ
- မျှဝေခြင်းမပြုမီ သင့် template ကို စက်တွင်းတွင် စမ်းသပ်မည်
- ထုတ်ဝေပြီး (ဆန္ဒရှိပါက) Awesome AZD သို့ တင်သွင်းမည်

## သင်ယူမှုရလဒ်များ

ဤသင်ခန်းစာကို ပြီးဆုံးပြီးနောက် သင်သည်-
- template repository အသစ်တစ်ခု၏ အခြေခံဖွဲ့စည်းပုံကို တည်ဆောက်နိုင်မည်
- မည်သည့် subscription တွင်မဆို အလုပ်လုပ်နိုင်စေရန် infrastructure ကို parameter သတ်မှတ်နိုင်မည်
- ဖြင့် template တစ်ခုကို အတည်ပြုနိုင်မည် `azd init` နှင့် `azd up`
- community gallery က လိုအပ်သော metadata ကို ထည့်နိုင်မည်

---

## Template ဆိုသည်မှာ အမှန်တကယ် ဘာလဲ။

azd template ဆိုသည်မှာ အနည်းဆုံးအားဖြင့် အောက်ပါအရာများပါဝင်သည့် **Git repository တစ်ခု** ဖြစ်သည်-

| ဖိုင် / သို့မဟုတ် folder | ရည်ရွယ်ချက် | မဖြစ်မနေလိုအပ်သလား။ |
|---------------|---------|-----------|
| `azure.yaml` | services၊ hosts နှင့် infra provider တို့ကို ဖော်ပြသည် | ✅ ဟုတ်သည် |
| `infra/` | Bicep သို့မဟုတ် Terraform provisioning သတ်မှတ်ချက်များ | ဤ explicit-IaC ဥပမာအတွက် လိုအပ်သည်။ generated-infrastructure project များတွင် ချန်လှပ်နိုင်သည် |
| `src/` (သို့မဟုတ် သင့် code) | azd က deploy လုပ်မည့် application code | source-based service များအတွက် လိုအပ်သည်။ template အားလုံးတွင် application code ပါဝင်သည်မဟုတ်ပါ |
| `README.md` | template ကို အသုံးပြုပုံ | ✅ အထူးအကြံပြုသည် |
| `.azdo/` သို့မဟုတ် `.github/` | CI/CD pipeline သတ်မှတ်ချက်များ | ရွေးချယ်နိုင်သည် |
| `.devcontainer/` | ပြန်လည်ဖန်တီးနိုင်သော dev environment | ရွေးချယ်နိုင်သည် |
| `azure.yaml` `metadata` | Template အထောက်အထား/telemetry အချက်အလက် | အကြံပြုသည်။ Git repository ကို ထုတ်ဝေရန် ၎င်းမလိုအပ်ပါ |

ဤနေရာတွင် ထူးဆန်းသောအရာ မရှိပါ။ သင် `azd init --template you/your-repo`ကို run လိုက်သောအခါ azd သည် repo ကို clone လုပ်ပြီး `azure.yaml`.

---

## အဆင့် ၁: Repository အခြေခံဖွဲ့စည်းပုံ တည်ဆောက်ခြင်း

Folder ဖွဲ့စည်းပုံကို ကိုယ်တိုင်ဖန်တီးပါ၊ သို့မဟုတ် အနည်းဆုံး template တစ်ခုမှ စတင်ပြီး ပြင်ဆင်ပါ-

```bash
mkdir my-azd-template && cd my-azd-template
git init

# Create the standard layout
mkdir -p src infra
```

ပုံမှန်ပြီးစီးထားသော ဖွဲ့စည်းပုံမှာ ဤကဲ့သို့ဖြစ်သည်-

```
my-azd-template/
├── azure.yaml              # ← template definition
├── README.md               # ← how to use it
├── infra/
│   ├── main.bicep          # entry point
│   ├── main.parameters.json
│   └── modules/
│       └── web.bicep
├── src/
│   └── app/                # your application code
└── .github/
    └── workflows/
        └── azure-dev.yml   # optional CI/CD
```

---

## အဆင့် ၂: ရေးသားခြင်း `azure.yaml`

ဤသည်မှာ template ၏ အဓိကအပိုင်းဖြစ်သည်။ azd ကို မည်သည့်အရာ deploy လုပ်ရမည်၊ မည်သို့လုပ်ရမည်ကို ပြောပြသည်-

```yaml
# azure.yaml
# yaml-language-server: $schema=https://raw.githubusercontent.com/Azure/azure-dev/main/schemas/v1.0/azure.yaml.json
name: my-azd-template
metadata:
  template: my-azd-template@1.0.0   # name@version — used by the gallery and telemetry
infra:
  provider: bicep                   # built-in alternative: terraform
  path: infra
services:
  web:
    project: ./src/app
    language: js                    # js | python | dotnet | java | go
    host: containerapp              # appservice | containerapp | function | aks | staticwebapp
```

> အဆိုပါ `metadata.template` field ကို gallery telemetry တွင် အသုံးပြုမှုအရေအတွက်ကို တွက်ချက်ရန် အသုံးပြုသည်။ အောက်ပါ `name@version` စည်းမျဉ်းအတိုင်း အသုံးပြုပါ။

---

## အဆင့် ၃: Infrastructure အတွက် Parameter သတ်မှတ်ခြင်း

အရေးအကြီးဆုံးစည်းမျဉ်းမှာ *ပြန်လည်အသုံးပြုနိုင်သော* template တစ်ခုအတွက်- **အမည်များ၊ region များ သို့မဟုတ် subscription တစ်ခုနှင့် သက်ဆိုင်သည့် တန်ဖိုးများကို code ထဲတွင် တိုက်ရိုက်မသတ်မှတ်ပါနှင့်.** မည်သူမဆို၏ subscription တွင် template တစ်ခုတည်း အလုပ်လုပ်နိုင်စေရန် parameter များနှင့် resource token ပုံစံကို အသုံးပြုပါ။

```bicep
// infra/main.bicep
targetScope = 'subscription'

@minLength(1)
@description('Primary location for all resources')
param location string

@minLength(1)
@maxLength(64)
@description('Name of the environment (used to generate resource names)')
param environmentName string

// Generate globally-unique, stable names from the environment + subscription
var resourceToken = uniqueString(subscription().id, environmentName, location)
var tags = { 'azd-env-name': environmentName }

resource rg 'Microsoft.Resources/resourceGroups@2021-04-01' = {
  name: 'rg-${environmentName}'
  location: location
  tags: tags
}

module web 'modules/web.bicep' = {
  name: 'web'
  scope: rg
  params: {
    name: 'app-${resourceToken}'
    location: location
    tags: tags
  }
}

output SERVICE_WEB_ENDPOINT_URL string = web.outputs.uri
```

ဤ template ကို အလွယ်တကူ အသုံးပြုနိုင်စေသည့် အချက်နှစ်ချက်မှာ-

1. **`azd-env-name` tag** — azd သည် environment တစ်ခုစီအလိုက် resource များကို ခြေရာခံပြီး ရှင်းလင်းရန် ၎င်းကို အသုံးပြုသည်။
2. **`uniqueString(...)` resource token** — တိုက်ဆိုင်မှုဖြစ်နိုင်ခြေကို လျှော့ချရန် တည်ငြိမ်သော hash suffix တစ်ခု ထုတ်ပေးသည်။ သို့သော် ကမ္ဘာတစ်ဝန်းတွင် ထူးခြားမှုရှိမည်ဟု အာမခံခြင်းမရှိပါ။

မပါဝင်သေးသော `modules/web.bicep` သည် အောက်ပါတို့ကို လက်ခံနိုင်ရမည် `name`, `location`၊ နှင့် `tags`Container Apps environment ကို provision လုပ်ရမည်/registry နှင့် app ကို ဖန်တီးကာ app ကို `azd-service-name: web`ဖြင့် tag လုပ်ပြီး `uri`ကို export လုပ်ရမည်။ ရွေးချယ်ထားသော build/နှင့် deploy လုပ်ငန်းစဉ် (ဥပမာ `AZURE_CONTAINER_REGISTRY_ENDPOINT` root module မှ)။ Endpoint output တစ်ခုတည်းဖြင့် service discovery၊ application settings သို့မဟုတ် registry authentication ကို ချိတ်ဆက်ပေးနိုင်မည်မဟုတ်ပါ။

azd က environment မှ ထည့်သွင်းပေးသော တန်ဖိုးများကို ဖတ်ယူသည့် ကိုက်ညီသော parameters ဖိုင်တစ်ခုကို ပေးပါ-

အောက်ပါတို့ကို `infra/main.parameters.json`:

```json
{
  "$schema": "https://schema.management.azure.com/schemas/2019-04-01/deploymentParameters.json#",
  "contentVersion": "1.0.0.0",
  "parameters": {
    "environmentName": { "value": "${AZURE_ENV_NAME}" },
    "location": { "value": "${AZURE_LOCATION}" }
  }
}
```

အမည်ဖြင့် သိမ်းပါ `${AZURE_ENV_NAME}` azd သည် `${AZURE_LOCATION}` နှင့်

---

## တို့ကို လက်ရှိ environment မှ အလိုအလျောက် အစားထိုးထည့်သွင်းပေးမည်။

မျှဝေခြင်းမပြုမီ template သည် အလုပ်လုပ်ကြောင်း အစမှအဆုံး စမ်းသပ်အတည်ပြုပါ။

**စက်တွင်း folder မှ စမ်းသပ်ခြင်း** (Git သို့ push လုပ်ရန် မလိုပါ):

```bash
# From an empty directory, initialize using your local template path
mkdir /tmp/test-run && cd /tmp/test-run
azd init --template /path/to/my-azd-template .

# Provision + deploy end to end
azd auth login
azd up
```

**ထို့နောက် teardown ကို စမ်းသပ်ပါ**—ကောင်းမွန်သော template တစ်ခုသည် အားလုံးကို အပြီးအပိုင် ရှင်းလင်းပေးနိုင်ရမည်-

```bash
azd down --force --purge
```

အကယ်၍ `azd down` က အရင်းအမြစ်များကို ချန်ထားခဲ့ပါက environment/resource-group ရှာဖွေမှု၊ ပြင်ပ/မျှဝေထားသော resource များ၊ ခွင့်ပြုချက်များ၊ locks နှင့် purge protection တို့ကို စစ်ဆေးပါ။ `--purge` သည် စက်တွင်းရှိ `.azure/` state ကို မဖျက်ပါ။

> **အကြံပြုချက်:** ပျောက်နေသောဖိုင်အားလုံးကို ဖြည့်စွက်ပြီးနောက် အရင်ဆုံး `azd provision --preview` ကို run ပါ။ Preview မလုပ်မီ hooks များကို စစ်ဆေးပါ၊ အကြောင်းမှာ ၎င်းတို့သည် ဘေးထွက်သက်ရောက်မှုရှိသော command များကို လုပ်ဆောင်နိုင်သောကြောင့်ဖြစ်သည်။ Preview သည် ကုန်ကျစရိတ်ခန့်မှန်းချက်လည်း မဟုတ်သကဲ့သို့ provisioning အောင်မြင်မည်ဟု အာမခံချက်လည်း မဟုတ်ပါ။

---

## အဆင့် ၅: Template ကို ထုတ်ဝေခြင်း

Repository ကို GitHub သို့ push လုပ်ပါ (အခြားသူများ အသုံးပြုစေလိုပါက public လုပ်ပါ):

```bash
# Return to the SOURCE template folder, not /tmp/test-run.
# Review .gitignore and staged content; never commit .azure/ or secrets.
git add azure.yaml infra src README.md .gitignore
git commit -m "Add reusable azd template"
gh repo create my-azd-template --public --source=. --push
```

ယခု မည်သူမဆို ၎င်းကို အသုံးပြုနိုင်ပါပြီ-

```bash
azd init --template your-github-username/my-azd-template .
```

---

## အဆင့် ၆ (ရွေးချယ်နိုင်သည်): Awesome AZD သို့ တင်သွင်းခြင်း

အဆိုပါ [Awesome AZD gallery](https://azure.github.io/awesome-azd/) တွင် community template များကို စာရင်းပြုစုထားသည်။ စာရင်းဝင်ရန် သင့် repo တွင် အောက်ပါတို့ ပါဝင်သင့်သည်-

- ✅ ရှင်းလင်းပြည့်စုံသော `README.md` လိုအပ်ချက်များ၊ architecture ပုံကြမ်းနှင့် ကုန်ကျစရိတ်ဆိုင်ရာ မှတ်စုများပါဝင်သည့်
- ✅ အလုပ်လုပ်သော `azure.yaml` နှင့် `metadata.template`
- ✅ Subscription အသစ်တစ်ခုတွင် ပြဿနာမရှိဘဲ provision လုပ်နိုင်သော infrastructure
- ✅ `LICENSE` ဖိုင်
- ✅ (အကြံပြုထားသည်) တစ်ခု `.devcontainer/` တစ်ချက်နှိပ်ရုံဖြင့် Codespaces အသုံးပြုနိုင်ရန်

ပံ့ပိုးကူညီမှုလမ်းညွှန်အတိုင်း gallery ၏ data ဖိုင်တွင် သင့် template ကို ထည့်သွင်းပေးသည့် pull request တစ်ခု ဖွင့်ခြင်းဖြင့် တင်သွင်းပါ။ [Awesome AZD repository](https://github.com/Azure/awesome-azd).

---

## မကြာခဏကြုံတွေ့ရသော ပြဿနာများ

| ပြဿနာ | ဖြေရှင်းနည်း |
|---------|-----|
| Resource အမည်များကို code ထဲတွင် တိုက်ရိုက်သတ်မှတ်ထားခြင်း | အဆိုပါ `uniqueString()` resource token ကို အသုံးပြုပါ |
| `azd down` သည် resource များကို ချန်ထားခဲ့သည် | resource တိုင်းကို tag လုပ်ပါ (သို့မဟုတ် resource group ကို) ဖြင့် `azd-env-name` |
| သင့်အတွက် အလုပ်လုပ်သော်လည်း အခြားသူများအတွက် မလုပ်နိုင်သော template | subscription ID၊ tenant ID နှင့် region ဆိုင်ရာ ယူဆချက်များကို ဖယ်ရှားပါ |
| Output များကို app နှင့် မချိတ်ဆက်ထားခြင်း | ကိုက်ညီအောင်လုပ်ပါ `azd-service-name`/`resourceName` deployment အတွက်၊ ထို့နောက် output များကို app settings သို့ တိတိကျကျ ချိတ်ဆက်ပါ |
| Gallery သို့ တင်သွင်းမှု ပယ်ချခံရခြင်း | ထည့်ပါ `README.md`, `LICENSE`၊ နှင့် `metadata.template` |

---

## အနှစ်ချုပ်

- Template ဆိုသည်မှာ အောက်ပါတို့ပါဝင်သော Git repo တစ်ခုသာဖြစ်သည် `azure.yaml`, `infra/`နှင့် သင့် code တို့ဖြစ်သည်။
- မည်သည့်နေရာတွင်မဆို အလုပ်လုပ်နိုင်စေရန် အမည်များ၊ region များနှင့် ID များအားလုံးအတွက် parameter သတ်မှတ်ပါ။
- Resource များကို အမြဲတမ်း `azd-env-name` ဖြင့် tag လုပ်ပါ၊ သို့မှသာ `azd down` အလုပ်လုပ်မည်။
- မထုတ်ဝေမီ `azd init --template <local-path>` ဖြင့် စက်တွင်းတွင် စမ်းသပ်ပါ။
- Awesome AZD သို့ တင်သွင်းရန် metadata နှင့် README ကို ထည့်ပါ။

---

## 🔗 လမ်းညွှန်

| ဦးတည်ရာ | အရင်းအမြစ် |
|-----------|----------|
| **ယခင်** | [Deployment လမ်းညွှန်](deployment-guide.md) |
| **အခန်းပင်မစာမျက်နှာ** | [အခန်း ၄: Infrastructure as Code](README.md) |
| **နောက်အခန်း** | [အခန်း ၅: Multi-Agent Solutions](../chapter-05-multi-agent/README.md) |

## 📖 ဆက်စပ်အရင်းအမြစ်များ

- [Resource များ Provision လုပ်ခြင်း](provisioning.md)
- [Awesome AZD Gallery](https://azure.github.io/awesome-azd/)
- [တရားဝင် azd template စာရွက်စာတမ်း](https://learn.microsoft.com/azure/developer/azure-developer-cli/make-azd-compatible)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->