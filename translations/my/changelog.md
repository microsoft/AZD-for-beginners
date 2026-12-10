# ပြောင်းလဲမှုမှတ်တမ်း - စတင်လေ့လာသူများအတွက် AZD

## မိတ်ဆက်

ဤပြောင်းလဲမှုမှတ်တမ်းတွင် AZD For Beginners repository ၏ ထင်ရှားသော ပြောင်းလဲမှုများ၊ အပ်ဒိတ်များနှင့် တိုးတက်မှုများအားလုံးကို မှတ်တမ်းတင်ထားသည်။ ကျွန်ုပ်တို့သည် semantic versioning အခြေခံမူများကို လိုက်နာပြီး ဗားရှင်းများအကြား ပြောင်းလဲသွားသည်များကို အသုံးပြုသူများ နားလည်စေရန် ဤမှတ်တမ်းကို ထိန်းသိမ်းထားသည်။

## လေ့လာရေး ရည်မှန်းချက်များ

ဤပြောင်းလဲမှုမှတ်တမ်းကို ပြန်လည်ကြည့်ရှုခြင်းဖြင့် သင်သည် အောက်ပါတို့ကို လုပ်ဆောင်နိုင်မည်။
- လုပ်ဆောင်ချက်အသစ်များနှင့် ထပ်ထည့်ထားသော အကြောင်းအရာများကို သိရှိနေမည်
- ရှိပြီးသား စာတမ်းများတွင် ပြုလုပ်ထားသော တိုးတက်မှုများကို နားလည်မည်
- တိကျမှုရှိစေရန် ပြင်ဆင်ထားသော bug များနှင့် အမှားများကို ခြေရာခံမည်
- လေ့လာရေးပစ္စည်းများ အချိန်နှင့်အမျှ ပြောင်းလဲလာပုံကို လိုက်လံလေ့လာမည်

## လေ့လာမှုရလဒ်များ

ပြောင်းလဲမှုမှတ်တမ်းများကို ပြန်လည်ကြည့်ရှုပြီးနောက် သင်သည် အောက်ပါတို့ကို လုပ်ဆောင်နိုင်မည်။
- လေ့လာရန် ရရှိနိုင်သော အကြောင်းအရာနှင့် အရင်းအမြစ်အသစ်များကို ခွဲခြားသိရှိခြင်း
- မည်သည့်အပိုင်းများကို အပ်ဒိတ်လုပ်ထားသည် သို့မဟုတ် ပိုမိုကောင်းမွန်အောင် ပြုလုပ်ထားသည်ကို နားလည်ခြင်း
- နောက်ဆုံးပေါ် ပစ္စည်းများအပေါ် အခြေခံ၍ သင်၏ လေ့လာရေးလမ်းကြောင်းကို စီစဉ်ခြင်း
- အနာဂတ်တိုးတက်မှုများအတွက် တုံ့ပြန်ချက်နှင့် အကြံပြုချက်များ ပေးခြင်း

## ဗားရှင်းမှတ်တမ်း

### [v3.25.0] - 2026-11-09

#### Microsoft Foundry extension 1.0 ကို ယခု အများပြည်သူအတွက် တရားဝင် အသုံးပြုနိုင်ပြီ

ယခု `microsoft.foundry` 1.0 bundle ကို **ထုတ်လွှင့်ပြီး အများပြည်သူအတွက် တရားဝင် အသုံးပြုနိုင်ပြီဖြစ်သည်**, ကြေညာချက်ကို ထုတ်ပြန်ခဲ့သည့်နေ့မှာ [2026 ခုနှစ် နိုဝင်ဘာလ 5 ရက်](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)ဖြစ်သည်။ သင်တန်းတွင် ယခုအခါ မကြာမီထွက်ရှိမည့် ဗားရှင်းအစား ထုတ်ပြန်ပြီးဖြစ်သော GA လုပ်ငန်းစဉ်ကို သင်ကြားပေးသည်။ AZD ကို စတင်အသုံးပြုရန် **1.37.0 သို့မဟုတ် နောက်ပိုင်းဗားရှင်း** နှင့် `azd ext install microsoft.foundry`.

#### ဤသင်တန်းအပ်ဒိတ်တွင် ပါဝင်သည်များ
- အင်္ဂလိပ်လမ်းညွှန်တွင် GA bundle ကို မူရင်းထည့်သွင်းမှုနည်းလမ်းအဖြစ် အသုံးပြုပြီး တစ်ခုချင်းစီ သီးခြားဗားရှင်းသတ်မှတ်ထားသော core extension ခုနစ်ခုကို ရှင်းပြထားသည်။
- အသစ်ပါဝင်သော [hosted-agent အဆင့်ဆင့်လမ်းညွှန်](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) တွင် upstream Python Agent Framework Responses API နမူနာ၊ လက်ရှိ uv၊ Python 3.13+၊ ပရောဂျက်အသစ်/ရှိပြီးသား ပရောဂျက် ရွေးချယ်ခြင်း၊ မော်ဒယ်ပြန်လည်အသုံးပြုခြင်းနှင့် ပြန်လည်သုံးသပ်ခြင်းတို့ကို ဖော်ပြထားသည်။ ပြန်လည်သုံးသပ်မည့်အရာမှာ `azure.yaml`.
- စက်တွင်းမှ cloud သို့ လုပ်ငန်းစဉ်တွင် Agent Inspector ဖြင့် စမ်းသပ်ခြင်း၊ Azure ကို အခြေခံသည့် မော်ဒယ်ခေါ်ဆိုမှုကုန်ကျစရိတ်များ၊ အဝေးမှ code build လုပ်ခြင်း၊ ဖြန့်ချိထားသည့် အရာကို ခေါ်ဆိုခြင်း၊ cloud tracing၊ deployment အကြိုကြည့်ရှုခြင်း၊ log များနှင့် ရောဂါရှာဖွေမှုများ ပါဝင်သည်။
- သီးခြား evaluation လမ်းညွှန်တွင် dataset များ ဖန်တီးခြင်းနှင့် ပြန်လည်သုံးသပ်ခြင်း/rubric များ၊ အမည်သတ်မှတ်ထားသော evaluation တစ်ခုကို ပြင်ဆင်ခြင်း၊ asset များ မှတ်ပုံတင်ခြင်းနှင့် ရလဒ်များ စစ်ဆေးခြင်းတို့ ပါဝင်သည်။ evaluation/optimization ဆိုင်ရာ ညွှန်ကြားချက်အဟောင်းများသည် လက်ရှိထုတ်ပြန်မှု၏ အခြေခံစံမဟုတ်ဘဲ ရွှေ့ပြောင်းမှုမှတ်တမ်းသာ ဖြစ်သည်။
- Foundry CI/CD လမ်းညွှန်တွင် runner extension ထည့်သွင်းခြင်း၊ အထောက်အထားစစ်ဆေးပြီး deployment လုပ်ခြင်း၊ evaluation asset များ/ကို ဝင်ရောက်အသုံးပြုခြင်းနှင့် သတ်မှတ်ထားသော အရည်အသွေးစစ်ဆေးရေးအဆင့်တစ်ခု ပါဝင်သည်။
- ရှင်းလင်းဖယ်ရှားရေးလမ်းညွှန်တွင် အသစ်ဖန်တီးထားသော Foundry ပရောဂျက်များနှင့် ပြန်လည်အသုံးပြုထားသော ပရောဂျက်များကို ခွဲခြားထားသည်။ workshop တွင် ၎င်း၏ နမူနာအလိုက် သီးသန့်စမ်းသပ်မှုများကို အစားမထိုးဘဲ သီးခြား GA လေ့ကျင့်ခန်းသို့ လင့်ခ်ချိတ်ထားသည်။
- သင်တန်းလမ်းညွှန်မှု၊ သင်ယူမှုရည်ရွယ်ချက်များ၊ စတင်ပြင်ဆင်ရန် လိုအပ်ချက်များ၊ အကျဉ်းချုပ်စာရွက်၊ FAQ နှင့် လေ့လာရေးလမ်းညွှန်တို့တွင် GA လုပ်ငန်းစဉ်ကို ထင်ဟပ်ဖော်ပြထားသည်။ အလိုအလျောက်ထုတ်လုပ်ထားသော ဘာသာပြန်များကို လူကိုယ်တိုင် မပြင်ဆင်ထားပါ။

#### ပြန်လည်သုံးသပ်မှု အတိုင်းအတာ
- GA ကြေညာချက်၊ လင့်ခ်ချိတ်ထားသော Microsoft Learn လမ်းညွှန်နှင့် upstream နမူနာ၏ configuration တို့ကို အခြေခံထားသည်။ Azure အရင်းအမြစ်များကို အမှန်တကယ် ပြင်ဆင်ဖန်တီးခြင်း၊ deployment လုပ်ခြင်း၊ မော်ဒယ်ခေါ်ဆိုခြင်း သို့မဟုတ် evaluation လုပ်ခြင်းတို့ကို မဆောင်ရွက်ခဲ့ပါ။
- Bundle သည် GA ဖြစ်ခြင်းက ရွေးချယ်နိုင်သော လုပ်ဆောင်ချက်၊ သီးခြား extension သို့မဟုတ် SDK အားလုံး GA ဖြစ်သည်ဟု မဆိုလိုသကဲ့သို့ နမူနာများကို production တွင် အသုံးပြုရန် အတည်ပြုထားသည်ဟုလည်း မဆိုလိုပါ။

### [v3.24.0]- 2026-11-04

#### ပြင်ဆင်ခဲ့သည်များ
- အင်္ဂလိပ်သင်တန်း လမ်းညွှန်လင့်ခ်များ၊ ရွှေ့ထားသော စာမျက်နှာလမ်းကြောင်းများ၊ ပျောက်ဆုံးနေသော anchor များနှင့် အသုံးမဝင်တော့သည့် ပြင်ပရည်ညွှန်းချက်များကို ပြုပြင်ခဲ့ပြီး Chapter 2 မှ production AI လမ်းညွှန်သို့ လင့်ခ်လည်း ပါဝင်သည်။
- လက်ရှိလမ်းညွှန်ကို ထုတ်ပြန်ထားသော AZD 1.37.2၊ agents 1.0.0-beta.23 နှင့် evaluations 1.0.0-beta.2 တို့နှင့် တိုက်ဆိုင်စစ်ဆေးခဲ့သည်။ သီးခြားဖြစ်သော `azd ai eval` လုပ်ငန်းစဉ်နှင့် optimization configuration ရွှေ့ပြောင်းမှုကို မှတ်တမ်းတင်ထားသည်။
- ပံ့ပိုးမထားသော CLI flag များ၊ authentication နယ်နိမိတ်များ၊ plaintext environment/secret ဆိုင်ရာ လမ်းညွှန်ချက်များ၊ infrastructure အပ်ဒိတ်များ၊ model configuration နှင့် ဒေတာပျက်စီးစေနိုင်သော ပြန်လည်ရယူမှုနမူနာများကို ပြင်ဆင်ခဲ့သည်။
- အမှန်တကယ် hook များ၊ configuration ထည့်သွင်းချက်များ၊ evaluation စမ်းသပ်မှုများ၊ red-teaming စတင်ရာနေရာများနှင့် observability အပါအဝင် လက်ရှိ AI Agents နမူနာနှင့် ကိုက်ညီအောင် workshop ကို အပ်ဒိတ်လုပ်ခဲ့သည်။
- နမူနာ implementation ဆိုင်ရာ ဖော်ပြချက်များကို ပြင်ဆင်ပြီး ဆက်စပ်သော application/infrastructure/configuration ပြဿနာများကို ဖြေရှင်းခဲ့သည်။ Retail architecture အကြောင်းအရာကို အပြည့်အစုံ အလုပ်လုပ်သော application နှင့် ကွဲပြားကြောင်း ရှင်းလင်းစွာ ဖော်ပြထားသည်။
- CodeQL language matrix ကို ပြန်လည်ထည့်သွင်းခဲ့ပြီး dev container အတွက် ပံ့ပိုးထားသော Node.js 24 ကို ရွေးချယ်ကာ setup validator များက မအောင်မြင်သော ဗားရှင်းစစ် command များကို အစီရင်ခံစေခဲ့သည်။

#### ထပ်ထည့်ခဲ့သည်များ
- အင်္ဂလိပ်ဘာသာအတွက်သာ offline link/anchor စစ်ဆေးကိရိယာ၊ regression စမ်းသပ်မှုများနှင့် workshop ကို strict mode ဖြင့်လည်း build လုပ်သည့် documentation workflow တစ်ခု။ အလိုအလျောက်ထုတ်လုပ်ထားသော ဘာသာပြန်များနှင့် ဘာသာပြန်ထားသော ပုံများကို ချန်လှပ်ထားသည်။

#### အတည်ပြုစစ်ဆေးမှု အတိုင်းအတာ
- Source၊ syntax၊ configuration၊ စက်တွင်းအပြုအမူနှင့် network link စစ်ဆေးမှုများက Azure တွင် အမှန်တကယ် deploy လုပ်နိုင်ခြင်း၊ quota၊ RBAC၊ ဒေသအလိုက် မော်ဒယ်ရရှိနိုင်မှု၊ ငွေတောင်းခံမှု၊ လုံခြုံရေးစည်းမျဉ်းလိုက်နာမှု သို့မဟုတ် production အသင့်ဖြစ်မှုတို့ကို အတည်မပြုနိုင်ပါ။
- အောက်ပါ မှတ်တမ်းဟောင်းများသည် သမိုင်းမှတ်တမ်းများဖြစ်ပြီး လက်ရှိ command သို့မဟုတ် ထုတ်ပြန်မှုဆိုင်ရာ ညွှန်ကြားချက်များ မဟုတ်ပါ။

### [v3.23.0] - 2026-07-13

#### AZD 1.27.1 အပ်ဒိတ်: ဗားရှင်းနောက်ဆုံးပေါ်ဖြစ်မှု အပ်ဒိတ်
**ဤဗားရှင်းတွင် သင်တန်းကို ပြန်လည်အတည်ပြုစစ်ဆေးထားသည့် အခြေခံမှာ `azd` `1.27.1` (2026 ခုနှစ် ဇူလိုင်လ၊ နောက်ဆုံး stable ထုတ်ပြန်မှု) နှင့် လက်ရှိ preview AI agent extension ဖြစ်သည့် `azure.ai.agents` `1.0.0-beta.5`ဖြစ်ပြီး 1.26.0၊ 1.27.0 နှင့် 1.27.1 ထုတ်ပြန်မှုများနောက်တွင် "validated against" နဖူးစည်းတိုင်းကို နောက်ဆုံးပေါ်ဖြစ်အောင် ပြုလုပ်ထားသည်.**

#### ပြောင်းလဲခဲ့သည်များ
- **✅ အတည်ပြုစစ်ဆေးမှု အခြေခံစံကို အပ်ဒိတ်လုပ်ခဲ့သည်** ယခင် `azd 1.25.6` (2026 ခုနှစ် ဇွန်လ) မှ ယခု `azd 1.27.1` (2026 ခုနှစ် ဇူလိုင်လ) သို့ root README၊ chapter README အားလုံး၊ Chapter 1 dev-container သင်ခန်းစာ (သတ်မှတ်ဗားရှင်းကို ပုံသေညွှန်းထားသော နမူနာများအပါအဝင်)၊ Chapter 4 custom-templates သင်ခန်းစာ၊ Chapter 5 multi-agent သင်ခန်းစာနှင့် workshop စာတမ်းများတစ်လျှောက် အပ်ဒိတ်လုပ်ခဲ့သည်
- **🤖 Chapter 2 အခြေခံစံကို အပ်ဒိတ်လုပ်ခဲ့သည်** ယခင် `azd 1.23.12` (2026 ခုနှစ် မတ်လ) မှ ယခု `azd 1.27.1` သို့ အောက်ပါတို့တွင် `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`၊ ထို့အပြင် `microsoft-foundry-integration.md`တို့တွင် အပ်ဒိတ်လုပ်ခဲ့ပြီး အတည်ပြုမှတ်ချက်ရက်စွဲများကို 2026-07-13 သို့ ပြောင်းထားသည်
- **🧩 AI agent extension ဗားရှင်းကို မြှင့်တင်ခဲ့သည်** ယခင် `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` မှ လက်ရှိ `1.0.0-beta.5` ထုတ်ပြန်မှုသို့ Chapter 2 README နှင့် အောက်ပါဖိုင်တွင် အပ်ဒိတ်လုပ်ခဲ့သည် `agents.md`
- **🧪 Workshop အတည်ပြုစစ်ဆေးမှု နမူနာ** (`azd version` အထွက်) ကို အောက်ပါအတိုင်း အပ်ဒိတ်လုပ်ခဲ့သည် `1.27.1`

#### သက်ဆိုင်ရာ azd ထုတ်ပြန်မှုများအကြောင်း မှတ်ချက်များ (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** Flex Consumption ပေါ်ရှိ Azure Functions အတွက် Go ပံ့ပိုးမှု၊ `azd config sub-filter` tenant တစ်ခုချင်းစီအလိုက် subscription filter များ၊ သီးခြားရပ်တည်နိုင်သော extension bundle များ (`azd x pack --bundle`)နှင့် `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** Azure AI Foundry ပရောဂျက်များ/agent များကို အောက်ပါတွင် တိုက်ရိုက် မော်ဒယ်ပြုလုပ်ခြင်း `azure.yaml` (Bicep မပါသော/Terraform မပါသော init)၊ App Service အတွက် container deployment ပံ့ပိုးမှု (`host: appservice` + `language: docker`)၊ တိုက်ရိုက် `-s/--source` ကို အောက်ပါ `azd extension` command များအတွက် အသုံးပြုခြင်းနှင့် `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` အတွက် flag၊ `azd extension install`၊ အသုံးမပြုတော့မည့် မော်ဒယ်များကို catalog/quota prompt များမှ မူရင်းအနေဖြင့် ဖယ်ထုတ်ခြင်းနှင့် bug ပြင်ဆင်မှုများစွာ

#### အပ်ဒိတ်လုပ်ထားသော ဖိုင်များ
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md`
- `docs/chapter-01-foundation/dev-containers.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/ai-model-deployment.md`
- `docs/chapter-02-ai-development/ai-workshop-lab.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-04-infrastructure/custom-templates.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-08-production/README.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`

### [v3.22.0] - 2026-06-16

#### စတင်လေ့လာသူများအတွက် လိုအပ်ချက်ဖြည့်ဆည်းမှု #2: Template ဖန်တီးခြင်း၊ Dev Containers၊ Pulumi၊ Azure DevOps၊ Service Principals နှင့် အခြားအရာများ
**ဤဗားရှင်းတွင် azd-coverage ခွဲခြမ်းစိတ်ဖြာမှုမှ တွေ့ရှိခဲ့သော ကျန်ရှိသည့် အလယ်အလတ်အဆင့် လိုအပ်ချက်များကို ဖြည့်ဆည်းထားသည်။ ၎င်းတို့မှာ ကိုယ်ပိုင် template ဖန်တီးပြီး ထုတ်ဝေနည်း၊ ထပ်တူပြန်လည်ဖန်တီးနိုင်သော dev-container/Codespaces ပတ်ဝန်းကျင်များ၊ Pulumi infrastructure provider၊ Azure DevOps CI/CD အဆင့်ဆင့်လမ်းညွှန်၊ service-principal authentication၊ host ရွေးချယ်မှုလမ်းညွှန် (AKS/Spring Apps), `azd restore`/`azd package` ရှင်းလင်းချက်များ၊ hook error ကိုင်တွယ်မှုနှင့် အဖွဲ့/မျှဝေထားသော ပတ်ဝန်းကျင်ဆိုင်ရာ အလေ့အကျင့်များ ဖြစ်သည်.**

#### ထပ်ထည့်ခဲ့သည်များ
- **🧱 Chapter 4 သင်ခန်းစာအသစ်** `docs/chapter-04-infrastructure/custom-templates.md` — ကိုယ်ပိုင် azd template ဖန်တီးခြင်း: လိုအပ်သော ဖွဲ့စည်းပုံ (`azure.yaml`, `infra/`, `src/`)၊ `metadata.template` field၊ infrastructure ကို အောက်ပါ resource token ဖြင့် parameter သတ်မှတ်ခြင်း `uniqueString()` နှင့် tag `azd-env-name` ၊ စက်တွင်းတွင် အောက်ပါဖြင့် စမ်းသပ်ခြင်း `azd init --template <local-path>`၊ GitHub သို့ ထုတ်ဝေခြင်းနှင့် Awesome AZD gallery သို့ တင်သွင်းခြင်း
- **📦 Chapter 1 သင်ခန်းစာအသစ်** `docs/chapter-01-foundation/dev-containers.md` — Dev Containers နှင့် GitHub Codespaces ဖြင့် ထပ်တူပြန်လည်ဖန်တီးနိုင်သော azd ပတ်ဝန်းကျင်များ: ရိုးရှင်းသော `.devcontainer/devcontainer.json` တစ်ခုကို တရားဝင် `ghcr.io/azure/azure-dev/azd` feature အသုံးပြု၍ ဖန်တီးခြင်း၊ ဘာသာစကားအလိုက် feature များ၊ `docker-in-docker` ကို container host များအတွက် အသုံးပြုခြင်းနှင့် `azd auth login --use-device-code` ကို အဝေးမှ အကောင့်ဝင်ရန် အသုံးပြုခြင်း
- **🧩 azd နှင့် Pulumi** အပိုင်းကို အောက်ပါတွင် ထည့်သွင်းထားသည် `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`၊ Pulumi ဖိုင်တွဲဖွဲ့စည်းပုံ၊ azd ပတ်ဝန်းကျင်များနှင့် ချိတ်ဆက်ထားသော stack များ၊ လိုအပ်သော output များ/tag သတ်မှတ်ခြင်းနှင့် တူညီသော `azd up` / `azd down` လုပ်ငန်းစဉ်
- **🎯 Host ရွေးချယ်မှုလမ်းညွှန်** ကို အောက်ပါတွင် ထည့်သွင်းထားသည် `docs/chapter-04-infrastructure/provisioning.md` — စတင်လေ့လာသူများ နားလည်လွယ်အောင် နှိုင်းယှဉ်ထားသော အရာများမှာ `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`နှင့် `springapp`တို့ဖြစ်ပြီး AKS သို့မဟုတ် Azure Spring Apps ကို မည်သည့်အချိန်တွင် ရွေးချယ်သင့်ကြောင်း လမ်းညွှန်ချက်ပါဝင်သည်
- **🛠️ Azure DevOps CI/CD အဆင့်ဆင့်လမ်းညွှန်** ကို အောက်ပါတွင် ထည့်သွင်းထားသည် `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`၊ workload identity federation ဖြင့် service connection (OIDC)၊ ထုတ်လုပ်ထားသော `azure-dev.yml`နှင့် variable-group ပြင်ဆင်မှု
- **🔑 Service Principals (ပုံစံ 4)** ကို အောက်ပါတွင် ထည့်သွင်းခဲ့သည် `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`၊ အပြန်အလှန်ထည့်သွင်းမှုမလိုသော `azd auth login` တွင် client secret နှင့် federated/OIDC credential များ နှိုင်းယှဉ်ချက်၊ အသုံးပြုသင့်သည့်အချိန်နှင့် credential များကို လုံခြုံစွာ သိမ်းဆည်းခြင်း
- **🪝 Hook error ကိုင်တွယ်မှု** အပိုင်းငယ်ကို အောက်ပါတွင် ထည့်သွင်းထားသည် `docs/chapter-04-infrastructure/deployment-guide.md` — exit code များနှင့် `set -e`, `continueOnError`၊ hook များကို သီးခြားခွဲ၍ အောက်ပါဖြင့် စမ်းသပ်ခြင်း `azd hooks run`၊ OS အလိုက် shell များနှင့် `--debug`
- **👥 အဖွဲ့ / မျှဝေထားသော ပတ်ဝန်းကျင်များ** အပိုင်းကို အောက်ပါတွင် ထည့်သွင်းထားသည် `docs/chapter-03-configuration/configuration.md` — အောက်ပါတွင် ပါဝင်သည့်အရာများ `.azure/`၊ gitignore လုပ်ရမည့်အရာများ၊ developer တစ်ဦးချင်းစီ၏ ပတ်ဝန်းကျင်များ၊ `azd env list`/`select`နှင့် CI/CD တွင် environment တန်ဖိုးများ ပေးခြင်း
- **🧰 `azd restore` နှင့် တိုးချဲ့ထားသော `azd package`** ရှင်းလင်းချက်များကို အောက်ပါတွင် ထည့်သွင်းထားသည် `resources/cheat-sheet.md` — dependency များကို ပြန်လည်ရယူပြီး deploy မလုပ်ဘဲ deploy လုပ်နိုင်သော artifact တစ်ခု build လုပ်ခြင်း

#### ပြောင်းလဲခဲ့သည်များ
- **🧭 Chapter 4 သင်ခန်းစာဇယား** တွင် "ကိုယ်ပိုင် Template ဖန်တီးခြင်း" သင်ခန်းစာအသစ်ကို ထည့်သွင်းရန် အပ်ဒိတ်လုပ်ခဲ့သည် (သင်ခန်းစာ 3)
- **🧭 Chapter 1 သင်ခန်းစာဇယား** တွင် "Dev Containers နှင့် Codespaces" သင်ခန်းစာအသစ်ကို ထည့်သွင်းရန် အပ်ဒိတ်လုပ်ခဲ့သည် (သင်ခန်းစာ 5)၊ အောက်ပါတို့အကြား သွားလာနိုင်ရန် စာမျက်နှာအောက်ခြေ လင့်ခ်များ ချိတ်ဆက်ထားသည် `bring-your-own-app.md` နှင့် `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### စတင်လေ့လာသူများအတွက် လိုအပ်ချက်ဖြည့်ဆည်းမှု: လက်တွေ့ Multi-Agent သင်ခန်းစာ၊ "ကိုယ်ပိုင် App ကို အသုံးပြုခြင်း"၊ Terraform နှင့် CI/CD အဆင့်ဆင့်လမ်းညွှန်
**ဤဗားရှင်းတွင် လက်တွေ့သင်ခန်းစာအသစ်နှစ်ခု ထည့်သွင်းခြင်းဖြင့် စတင်လေ့လာသူများအတွက် ပြည့်စုံသောလမ်းညွှန်တစ်ခု၌ အကြီးမားဆုံး လိုအပ်ချက်များကို ဖြည့်ဆည်းထားသည် (deploy လုပ်နိုင်သော multi-agent အဆင့်ဆင့်လမ်းညွှန်နှင့် ရှိပြီးသား app တစ်ခုသို့ azd ထည့်သွင်းခြင်း)၊ ထို့အပြင် စတင်လေ့လာသူများအတွက် hooks မိတ်ဆက်၊ Terraform-with-azd အပိုင်း၊ GitHub Actions pipeline အဆင့်ဆင့်လမ်းညွှန်၊ preview extension အသစ်များအတွက် ရှင်းလင်းချက်နှင့် သတ်မှတ်ထားသော deployment အတည်ပြုစစ်ဆေးရေးစာရင်းတို့ကို ထည့်သွင်းထားသည်.**

#### ထပ်ထည့်ခဲ့သည်များ
- **🤝 Chapter 5 သင်ခန်းစာအသစ်** `docs/chapter-05-multi-agent/multi-agent-basics.md` — အပြည့်အဝ လက်တွေ့လုပ်ဆောင်နိုင်ပြီး deploy လုပ်နိုင်သော agent နှစ်ခုပါ အဆင့်ဆင့်လမ်းညွှန် (orchestrator + specialist များ) ကို အမှန်တကယ် template တစ်ခုဖြင့် အသုံးပြုခြင်း (`contoso-creative-writer`)၊ multi-agent ကို မည်သည့်အချိန်တွင် အသုံးပြုရမည်၊ အောက်ပါ `azd up` လုပ်ငန်းစဉ်၊ deploy လုပ်ထားသော resource များကို နားလည်ခြင်း၊ agent အချင်းချင်း tracing၊ စိတ်ကြိုက်ပြင်ဆင်ခြင်းနှင့် ရှင်းလင်းဖယ်ရှားခြင်းတို့ ပါဝင်သည်
- **📦 Chapter 1 သင်ခန်းစာအသစ်** `docs/chapter-01-foundation/bring-your-own-app.md` — ရှိပြီးသား ပရောဂျက်တစ်ခုသို့ azd ကို အောက်ပါဖြင့် ထည့်သွင်းနည်း `azd init` ("လက်ရှိ directory ရှိ code ကို အသုံးပြုပါ")၊ အောက်ပါတို့ကို နားလည်ခြင်း `azure.yaml` နှင့် `infra/`, `azd infra generate`၊ host ရှာဖွေသတ်မှတ်ခြင်းနှင့် အောက်ပါဖြင့် deploy လုပ်ခြင်း `azd up`
- **🌐 azd နှင့် Terraform** အပိုင်းကို အောက်ပါတွင် ထည့်သွင်းခဲ့သည် `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` configuration၊ `.tf` ဖိုင်တွဲဖွဲ့စည်းပုံ၊ လိုအပ်သော `AZURE_*` output များနှင့် `azd-env-name` tag သတ်မှတ်ခြင်း၊ တူညီသော `azd up` / `azd down` လုပ်ငန်းစဉ် (Terraform ပံ့ပိုးသည်ဟု ဖော်ပြထားသော်လည်း Bicep ကိုသာ ပြသထားခဲ့သည့် လိုအပ်ချက်ကို ဖြည့်ဆည်းပေးသည်)
- **⚙GitHub Actions အဆင့်လိုက်လမ်းညွှန်** ဤနေရာတွင် `docs/chapter-08-production/production-ai-practices.md` — GitHub repo မှ အလိုအလျောက် deploy လုပ်ခြင်းအထိ- `azd pipeline config`၊ OIDC federated credentials (သိမ်းဆည်းထားသော secret မရှိ)၊ ထုတ်ပေးထားသော `azure-dev.yml`နှင့် secret များနှင့် variable များဆိုင်ရာ လမ်းညွှန်ချက်
- **🪝 စတင်လေ့လာသူများအတွက် hook မိတ်ဆက်** ဤနေရာတွင် `docs/chapter-04-infrastructure/deployment-guide.md` — hook ဆိုသည်မှာ ဘာလဲ၊ hook အဆင့်များဇယား၊ အရိုးရှင်းဆုံး ပထမ hook နှင့် hook များကို ကိုယ်တိုင် run ခြင်းအတွက် `azd hooks run`
- **✅ "Deployment ကို စစ်ဆေးရန် စာရင်း** ဤနေရာ၏ အဆင့် ၅ တွင် ထည့်သွင်းထားသည်- `docs/chapter-01-foundation/first-project.md` — smoke test၊ health endpoint စစ်ဆေးခြင်းနှင့် ရှင်းလင်းသော အောင်မြင်မှုစံနှုန်းများ
- **🧩 preview extension အသစ်များအတွက် ရှင်းလင်းချက်** `azure.ai.skills` နှင့် `azure.ai.connections` (၎င်းတို့သည် ဘာတွေလဲ၊ ဘယ်အချိန်တွင် သုံးသင့်သလဲ) ဤနေရာတွင် `docs/chapter-08-production/production-ai-practices.md`

#### ပြောင်းလဲထားသည်များ
- **🧭 အခန်း ၅ သင်ခန်းစာဇယား** ပြင်ဆင်ထားသည်- `multi-agent-basics.md` သည် ယခု သင်ခန်းစာ ၁ ဖြစ်သည် (လက်တွေ့လုပ်ဆောင်မှု အပြည့်အဝပါဝင်သည့် တစ်ခုတည်းသော သင်ခန်းစာ)၊ သင်ခန်းစာ ၂ သည် အခန်း ၆ တွင်ရှိပြီး Retail scenario သည် command တစ်ခုတည်းဖြင့် လုပ်ဆောင်နိုင်သော template မဟုတ်ဘဲ architecture blueprint ဖြစ်ကြောင်း ရှင်းလင်းစွာ ဖော်ပြထားသည်
- **🧭 အခန်း ၁ သင်ခန်းစာဇယား** တွင် ယခု "Bring Your Own App" သင်ခန်းစာအသစ် ပါဝင်သည် (သင်ခန်းစာ ၄)
- **🔗 လမ်းညွှန် footer များ** အပ်ဒိတ်လုပ်ထားသည်- `first-project.md` သည် ယခု နောက်တစ်ဆင့်အဖြစ် ဤနေရာသို့ လင့်ခ်ချိတ်ထားသည်- `bring-your-own-app.md`

#### ပြင်ဆင်ပြီး
- **🧱 ရှိသည်ဟု ဖော်ပြထားသော်လည်း မပါဝင်ခဲ့သော Terraform ကွက်လပ်ကို ဖြည့်ဆည်းထားသည်** — သင်တန်းတွင် ယခင်က Terraform ကို ပံ့ပိုးကြောင်း ရည်ညွှန်းခဲ့သော်လည်း ၎င်းကို မပြသခဲ့ပါ
- **🔀 အခန်း ၅ ရှိ လွဲမှားစေသော အပြန်အလှန်လင့်ခ်များကို ပြင်ဆင်ထားသည်** ၎င်းတို့က architecture blueprint သာ ရှိနေသော်လည်း multi-agent implementation အပြည့်အစုံ ရှိသယောင် ဖော်ပြခဲ့သည်

#### အပ်ဒိတ်လုပ်ထားသော ဖိုင်များ
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md` *(အသစ်)*
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md` *(အသစ်)*
- `docs/chapter-08-production/production-ai-practices.md`

---

### [v3.20.0] - 2026-06-16

#### AZD 1.25.6 ပြန်လည်မွမ်းမံခြင်း၊ Agent Lifecycle Command အပြည့်အစုံနှင့် Aspire အမည်ပြောင်းလဲခြင်း
**ဤဗားရှင်းတွင် သင်တန်းကို အောက်ပါတို့နှင့် ပြန်လည်စစ်ဆေးထားသည်- `azd` `1.25.6` (ဇွန် ၂၀၂၆) နှင့် `azure.ai.agents` `0.1.40-preview` extension၊ AI လမ်းညွှန်ချက်ကို "agent တစ်ခု scaffold လုပ်ခြင်း" မှ agent lifecycle အပြည့်အစုံအထိ ချဲ့ထွင်ထားသည် (စမ်းသပ် → အကဲဖြတ် → ပိုမိုကောင်းမွန်အောင်ပြုလုပ် → စစ်ဆေး → ဖျက်)၊ ထို့ပြင် အသစ်ဖြစ်သော `azure.ai.skills` နှင့် `azure.ai.connections` preview extension များကို ဖော်ပြထားပြီး ".NET Aspire" မှ "Aspire" သို့ ထုတ်ကုန်အမည်ပြောင်းလဲခြင်းကို မှတ်ချက်ပြုထားသည်.**

#### ထည့်သွင်းထားသည်များ
- **🔁 Agent lifecycle အပြည့်အစုံ လွှမ်းခြုံမှု** ကို စတင်လေ့လာသူများနှင့် AI အင်ဂျင်နီယာများအတွက် စာရွက်စာတမ်းများတစ်လျှောက် ထည့်သွင်းထားသည်-
  - `docs/chapter-01-foundation/azd-basics.md` — Lifecycle ဇယား (scaffold လုပ် → စမ်းသပ် → တိုင်းတာ → ပိုမိုကောင်းမွန်အောင်ပြုလုပ် → စစ်ဆေး → ရှင်းလင်း) ကို Extensions နှင့် AI Commands ကဏ္ဍတွင် ထည့်သွင်းထားသည်
  - `docs/chapter-08-production/production-ai-practices.md` — "Agent Lifecycle စီမံခန့်ခွဲခြင်း" ကဏ္ဍအသစ်တွင် အောက်ပါတို့ကို ဖော်ပြထားသည်- `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`၊ နှင့် `delete --force`
  - `resources/cheat-sheet.md` — AI Agent Commands ကို အောက်ပါတို့ဖြင့် ချဲ့ထွင်ထားသည်- `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`၊ နှင့် `delete --force`
- **🧩 preview extension အသစ်များ** ကို မှတ်တမ်းတင်ထားသည်- `azure.ai.skills` (ပြန်လည်အသုံးပြုနိုင်သော agent skill များ) နှင့် `azure.ai.connections` (Foundry connection များ) ကို extension ဇယားနှင့် cheat sheet တွင် ထည့်သွင်းထားသည်
- **⏱တုံ့ပြန်ချိန်ဆိုင်ရာ လမ်းညွှန်ချက်** — `azd ai agent invoke` ဥပမာများတွင် ယခု စုစုပေါင်း latency နှင့် ပထမ byte ရရှိရန် ကြာချိန်ကို ထုတ်ပြကြောင်း ဖော်ပြထားသည်
- **📌 ဗားရှင်း banner** ကို root README တွင် ထည့်သွင်းပြီး သင်ယူသူများကို ဤနေရာသို့ ညွှန်ပြထားသည်- `azd version` နှင့် `azd upgrade`

#### ပြောင်းလဲထားသည်များ
- **✅ စစ်ဆေးမှုအခြေခံဗားရှင်းကို အပ်ဒိတ်လုပ်ထားသည်** အောက်ပါအချိန်မှ `azd 1.23.12` (မတ် ၂၀၂၆) အောက်ပါအချိန်သို့ `azd 1.25.6` (ဇွန် ၂၀၂၆) အခန်းအားလုံး၏ README များနှင့် workshop စာရွက်စာတမ်းများတစ်လျှောက် အပ်ဒိတ်လုပ်ထားသည်
- **🤖 အခန်း ၂ extension မှတ်ချက်** ကို အောက်ပါတို့မှ အပ်ဒိတ်လုပ်ထားသည်- `azure.ai.agents` `0.1.18-preview` သို့ `0.1.40-preview`
- **🧪 Workshop စစ်ဆေးမှု ဥပမာ** (`azd version` အထွက်) ကို အောက်ပါအတိုင်း အပ်ဒိတ်လုပ်ထားသည်- `1.25.6`
- **🧭 README ရှိ "ယနေ့ azd တွင် အသစ်ပါဝင်သည်များ"** ကို agent lifecycle အစအဆုံး၊ AI extension အသစ်များနှင့် မကြာသေးမီက အသုံးပြုရလွယ်ကူမှုဆိုင်ရာ ပြင်ဆင်ချက်များကို အလေးပေးရန် ပြန်လည်မွမ်းမံထားသည် (`azd init` ထပ်လုပ်သော်လည်း ရလဒ်တူညီမှု၊ `azd auth login` သက်တမ်းကုန်နေသော token များကို ရှင်းလင်းခြင်း၊ `azd tool` ပထမအကြိမ် run သည့်အခါ prompt)
- **📖 အခန်း ၂ ရှိ agents.md (ရွေးချယ်စရာ ၄)** သည် ယခု အောက်ပါအဆင့်တွင် ရပ်မနေဘဲ deploy ပြီးနောက် lifecycle command များသို့ သင်ယူသူများကို ညွှန်ပြထားသည်- `azd up`

#### ပြင်ဆင်ပြီး
- **🏷ထုတ်ကုန်အမည်** — Aspire အမည်ပြောင်းလဲမှု မှတ်ချက်ကို ထည့်သွင်းထားသည် (".NET Aspire" ကို ယခု "Aspire" ဟုသာ ခေါ်သည်)။ azd ၏ Aspire ပံ့ပိုးမှုမှာ မပြောင်းလဲပါ
- **🔎 လက်ရှိ release စစ်ဆေးမှု** ကို Azure Developer CLI release feed နှင့် တိုက်ဆိုင်စစ်ဆေးအတည်ပြုထားသည်- တည်ငြိမ်သော CLI `1.25.6` (2026-06-12) နှင့် `azure.ai.agents` `0.1.40-preview` (2026-06-15)

#### အပ်ဒိတ်လုပ်ထားသော ဖိုင်များ
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-08-production/README.md`
- `docs/chapter-08-production/production-ai-practices.md`
- `resources/cheat-sheet.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`

---

### [v3.19.1] - 2026-03-27

#### စတင်လေ့လာသူများအတွက် ရှင်းလင်းချက်၊ Setup စစ်ဆေးမှုနှင့် နောက်ဆုံး AZD Command ရှင်းလင်းပြင်ဆင်မှု
**ဤဗားရှင်းတွင် AZD 1.23 စစ်ဆေးမှုနောက်ဆက်တွဲအဖြစ် စတင်လေ့လာသူများကို ဦးတည်သော စာရွက်စာတမ်းပြင်ဆင်မှုကို ပြုလုပ်ထားသည်။ AZD ကို ဦးစားပေးသော authentication လမ်းညွှန်ချက်ကို ရှင်းလင်းထားပြီး local setup စစ်ဆေးရေး script များကို ထည့်သွင်းထားသည်။ အဓိက command များကို လက်ရှိ AZD CLI နှင့် တိုက်ဆိုင်စစ်ဆေးထားပြီး changelog အပြင်ဘက်ရှိ အင်္ဂလိပ်မူရင်းတွင် ကျန်နေသော ခေတ်မမီတော့သည့် command ရည်ညွှန်းချက်များကို ဖယ်ရှားထားသည်.**

#### ထည့်သွင်းထားသည်များ
- **🧪 စတင်လေ့လာသူများအတွက် setup စစ်ဆေးရေး script များ** အောက်ပါတို့ပါဝင်သည်- `validate-setup.ps1` နှင့် `validate-setup.sh` သို့မှသာ သင်ယူသူများသည် အခန်း ၁ မစတင်မီ လိုအပ်သော tool များကို စစ်ဆေးနိုင်သည်
- **✅ အစပိုင်း setup စစ်ဆေးမှုအဆင့်များ** ကို root README နှင့် အခန်း ၁ README တွင် ထည့်သွင်းထားသဖြင့် မရှိသေးသော ကြိုတင်လိုအပ်ချက်များကို အောက်ပါအဆင့်မတိုင်မီ သိရှိနိုင်သည်- `azd up`

#### ပြောင်းလဲထားသည်များ
- **🔐 စတင်လေ့လာသူများအတွက် authentication လမ်းညွှန်ချက်** တွင် ယခု အောက်ပါတို့ကို တစ်သမတ်တည်း ဖော်ပြထားသည်- `azd auth login` ကို AZD workflow များအတွက် အဓိကနည်းလမ်းအဖြစ် သတ်မှတ်ပြီး `az login` ကို Azure CLI command များ တိုက်ရိုက်အသုံးမပြုပါက မဖြစ်မနေမလိုအပ်ကြောင်း ဖော်ပြထားသည်
- **📚 အခန်း ၁ စတင်လေ့လာမှု လုပ်ငန်းစဉ်** သည် ယခု installation၊ authentication နှင့် ပထမ deployment အဆင့်များမတိုင်မီ local setup ကို စစ်ဆေးရန် သင်ယူသူများကို ညွှန်ပြထားသည်
- **🛠စစ်ဆေးရေးကိရိယာ၏ မက်ဆေ့ချ်များ** တွင် ယခု AZD တစ်ခုတည်းသုံးသည့် စတင်လေ့လာသူများအတွက် ဆက်လက်လုပ်ဆောင်ရန် မဖြစ်မနေလိုအပ်ချက်များနှင့် မဖြစ်မနေမလိုအပ်သော Azure CLI သတိပေးချက်များကို ရှင်းလင်းစွာ ခွဲခြားထားသည်
- **📖 Configuration၊ troubleshooting နှင့် ဥပမာ စာရွက်စာတမ်းများ** တွင် ယခင်က နောက်ခံအကြောင်းအရာမပါဘဲ နှစ်မျိုးစလုံးကို ဖော်ပြခဲ့သည့်နေရာများ၌ မဖြစ်မနေလိုအပ်သော AZD authentication နှင့် မဖြစ်မနေမလိုအပ်သော Azure CLI sign-in ကို ယခု ခွဲခြားဖော်ပြထားသည်

#### ပြင်ဆင်ပြီး
- **📋 အင်္ဂလိပ်မူရင်းတွင် ကျန်ရှိသော command ရည်ညွှန်းချက်များ** ကို လက်ရှိ AZD ပုံစံများသို့ အပ်ဒိတ်လုပ်ထားပြီး အောက်ပါတို့ ပါဝင်သည်- `azd config show` ကို cheat sheet တွင်လည်းကောင်း၊ `azd monitor --overview` ကို Azure Portal အကျဉ်းချုပ် လမ်းညွှန်ချက်အဖြစ် ရည်ရွယ်ထားသည့်နေရာတွင်လည်းကောင်း အသုံးပြုထားသည်
- **🧭 အခန်း ၁ ရှိ စတင်လေ့လာသူများအတွက် ဖော်ပြချက်များ** ကို template နှင့် Azure resource အားလုံးတွင် အမှားလုံးဝမရှိကြောင်း သို့မဟုတ် rollback လုပ်နိုင်ကြောင်း အာမခံသယောင် အလွန်အကျွံ မဖော်ပြရန် လျှော့ချပြင်ဆင်ထားသည်
- **🔎 လက်ရှိ CLI စစ်ဆေးမှု** တွင် အောက်ပါတို့ကို လက်ရှိပံ့ပိုးကြောင်း အတည်ပြုထားသည်- `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`၊ နှင့် `azd down --force --purge`

#### အပ်ဒိတ်လုပ်ထားသော ဖိုင်များ
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-01-foundation/installation.md`
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `examples/container-app/README.md`
- `examples/database-app/README.md`
- `resources/cheat-sheet.md`
- `validate-setup.ps1`
- `validate-setup.sh`

---

### [v3.19.0] - 2026-03-26

#### AZD 1.23.12 စစ်ဆေးမှု၊ Workshop ပတ်ဝန်းကျင် တိုးချဲ့မှုနှင့် AI Model ပြန်လည်မွမ်းမံမှု
**ဤဗားရှင်းတွင် စာရွက်စာတမ်းများကို အောက်ပါတို့နှင့် တိုက်ဆိုင်စစ်ဆေးထားသည်- `azd` `1.23.12`၊ ခေတ်မမီတော့သော AZD command ဥပမာများကို အပ်ဒိတ်လုပ်ထားပြီး AI model လမ်းညွှန်ချက်ကို လက်ရှိ မူလသတ်မှတ်ချက်များနှင့်အညီ ပြန်လည်မွမ်းမံထားသည်။ ထို့ပြင် workshop လမ်းညွှန်ချက်များကို GitHub Codespaces အပြင် dev container များနှင့် local clone များကိုပါ ပံ့ပိုးနိုင်ရန် ချဲ့ထွင်ထားသည်.**

#### ထည့်သွင်းထားသည်များ
- **✅ အဓိကအခန်းများနှင့် workshop စာရွက်စာတမ်းများတစ်လျှောက် စစ်ဆေးမှုမှတ်ချက်များ** ကို CLI build အသစ် သို့မဟုတ် အဟောင်းများ အသုံးပြုသော သင်ယူသူများအတွက် စမ်းသပ်ထားသည့် AZD အခြေခံဗားရှင်းကို ရှင်းလင်းစေရန် ထည့်သွင်းထားသည်
- **⏱Deployment အချိန်ကုန်ဆုံးမှုဆိုင်ရာ လမ်းညွှန်ချက်** ကို အောက်ပါတို့အသုံးပြုသည့် အချိန်ကြာမြင့်သော AI app deployment များအတွက် ထည့်သွင်းထားသည်- `azd deploy --timeout 1800`
- **🔎 Extension စစ်ဆေးမှုအဆင့်များ** ကို အောက်ပါတို့ဖြင့် ဖော်ပြထားသည်- `azd extension show azure.ai.agents` AI workflow စာရွက်စာတမ်းများတွင်
- **🌐 Workshop ပတ်ဝန်းကျင်အတွက် ပိုမိုကျယ်ပြန့်သော လမ်းညွှန်ချက်** တွင် GitHub Codespaces၊ dev container များနှင့် MkDocs ပါသော local clone များကို လွှမ်းခြုံထားသည်

#### ပြောင်းလဲထားသည်များ
- **📚 အခန်းမိတ်ဆက် README များ** တွင် အောက်ပါတို့နှင့် တိုက်ဆိုင်စစ်ဆေးထားကြောင်း ယခု တစ်သမတ်တည်း ဖော်ပြထားသည်- `azd 1.23.12` foundation၊ configuration၊ infrastructure၊ multi-agent၊ pre-deployment၊ troubleshooting နှင့် production ကဏ္ဍများတစ်လျှောက်
- **🛠AZD command ရည်ညွှန်းချက်များ** ကို စာရွက်စာတမ်းများတစ်လျှောက် လက်ရှိပုံစံများသို့ အပ်ဒိတ်လုပ်ထားသည်-
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` သို့မဟုတ် `azd env get-value(s)` အခြေအနေပေါ်မူတည်၍
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` Application Insights အကျဉ်းချုပ်ကို ရည်ရွယ်ထားသည့်နေရာတွင်
- **🧪 Provision preview ဥပမာများ** ကို လက်ရှိပံ့ပိုးထားသော အောက်ပါအသုံးပြုပုံမျိုးအတိုင်း ရိုးရှင်းအောင် ပြုလုပ်ထားသည်- `azd provision --preview` နှင့် `azd provision --preview -e production`
- **🧭 Workshop လုပ်ငန်းစဉ်** ကို Codespaces တစ်ခုတည်းတွင်သာ လုပ်ဆောင်မည်ဟု ယူဆမထားဘဲ သင်ယူသူများက Codespaces၊ dev container သို့မဟုတ် local clone တွင် လက်တွေ့လေ့ကျင့်ခန်းများကို ပြီးစီးနိုင်ရန် အပ်ဒိတ်လုပ်ထားသည်
- **🔐 Authentication လမ်းညွှန်ချက်** သည် ယခု အောက်ပါတို့ကို ဦးစားပေးသည်- `azd auth login` ကို AZD workflow များအတွက် အသုံးပြုပြီး `az login` ကို Azure CLI command များ တိုက်ရိုက်အသုံးပြုသည့်အခါမှသာ ရွေးချယ်အသုံးပြုရန် ဖော်ပြထားသည်

#### ပြင်ဆင်ပြီး
- **🪟 Windows installation command များ** ကို လက်ရှိအတိုင်း စံသတ်မှတ်ထားသည်- `winget` installation လမ်းညွှန်ရှိ package အမည်၏ စာလုံးအကြီးအသေး
- **🐧 Linux installation လမ်းညွှန်ချက်** ကို မပံ့ပိုးထားသော distro အလိုက် `azd` package manager လမ်းညွှန်ချက်များကို ရှောင်ရှားပြီး သင့်လျော်သည့်နေရာတွင် release asset များသို့ ညွှန်ပြရန် ပြင်ဆင်ထားသည်
- **📦 AI model ဥပမာများ** ကို အောက်ပါ မူလသတ်မှတ်ချက်အဟောင်းများမှ ပြန်လည်မွမ်းမံထားသည်- `gpt-35-turbo` နှင့် `text-embedding-ada-002` မှ အောက်ပါ လက်ရှိဥပမာများသို့ `gpt-4.1-mini`, `gpt-4.1`၊ နှင့် `text-embedding-3-large`
- **📋 Deployment နှင့် diagnostics ကုဒ်အတိုအထွာများ** ကို log၊ script နှင့် troubleshooting အဆင့်များတွင် လက်ရှိ environment နှင့် status command များ အသုံးပြုရန် ပြင်ဆင်ထားသည်
- **⚙GitHub Actions လမ်းညွှန်ချက်** ကို အောက်ပါတို့မှ အပ်ဒိတ်လုပ်ထားသည်- `Azure/setup-azd@v1.0.0` သို့ `Azure/setup-azd@v2`
- **🤖 MCP/Copilot သဘောတူညီချက်ဆိုင်ရာ လမ်းညွှန်ချက်** ကို အောက်ပါတို့မှ အပ်ဒိတ်လုပ်ထားသည်- `azd mcp consent` သို့ `azd copilot consent list`

#### ပိုမိုကောင်းမွန်အောင် ပြုလုပ်ထားသည်များ
- **🧠 AI အခန်း လမ်းညွှန်ချက်** တွင် ယခု preview ပြောင်းလဲမှုများအပေါ် မူတည်သော `azd ai` အပြုအမူ၊ tenant အလိုက် login၊ လက်ရှိ extension အသုံးပြုပုံနှင့် အပ်ဒိတ်လုပ်ထားသော model deployment အကြံပြုချက်များကို ပိုမိုရှင်းလင်းစွာ ရှင်းပြထားသည်
- **🧪 Workshop လမ်းညွှန်ချက်များ** တွင် ယခု လက်တွေ့လေ့ကျင့်ခန်းများအတွက် ပိုမိုလက်တွေ့ကျသော ဗားရှင်းဥပမာများနှင့် ပိုမိုရှင်းလင်းသော ပတ်ဝန်းကျင် setup အသုံးအနှုန်းများကို အသုံးပြုထားသည်
- **📈 Production နှင့် troubleshooting စာရွက်စာတမ်းများ** သည် ယခု လက်ရှိ monitoring၊ fallback model နှင့် ကုန်ကျစရိတ်အဆင့် ဥပမာများနှင့် ပိုမိုကိုက်ညီနေသည်

#### အပ်ဒိတ်လုပ်ထားသော ဖိုင်များ
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-01-foundation/installation.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/ai-model-deployment.md`
- `docs/chapter-02-ai-development/ai-workshop-lab.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-03-configuration/configuration.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-06-pre-deployment/preflight-checks.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `docs/chapter-07-troubleshooting/common-issues.md`
- `docs/chapter-08-production/README.md`
- `docs/chapter-08-production/production-ai-practices.md`
- `workshop/README.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/1-Select-AI-Template.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`
- `workshop/docs/instructions/3-Deconstruct-AI-Template.md`
- `workshop/docs/instructions/5-Customize-AI-Template.md`

---

### [v3.18.0] - 2026-03-16

#### AZD AI CLI Command များ၊ အကြောင်းအရာ စစ်ဆေးမှုနှင့် Template တိုးချဲ့မှု
**ဤဗားရှင်းတွင် `azd ai`, `azd extension`နှင့် `azd mcp` AI နှင့်သက်ဆိုင်သော အခန်းများအားလုံးတွင် command များကို ပိုမိုလွှမ်းခြုံထည့်သွင်းထားပြီး agents.md ရှိ ပျက်နေသောလင့်ခ်များနှင့် အသုံးမပြုတော့သောကုဒ်များကို ပြင်ဆင်ကာ cheat sheet ကို အပ်ဒိတ်လုပ်ပြီး၊ အတည်ပြုထားသော ဖော်ပြချက်များနှင့် Azure AI AZD နမူနာပုံစံအသစ်များပါဝင်သည့် Example Templates အပိုင်းကို အကြီးအကျယ် ပြန်လည်ပြင်ဆင်ထားသည်။.**

#### ထည့်သွင်းထားသည်
- **🤖 AZD AI CLI လွှမ်းခြုံမှု** ဖိုင် ၇ ခုတွင် (ယခင်က အခန်း ၈ တွင်သာ ပါဝင်ခဲ့သည်):
  - `docs/chapter-01-foundation/azd-basics.md` — `azd extension`, `azd ai agent init`နှင့် `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` — ရွေးချယ်မှု ၄- `azd ai agent init` နှိုင်းယှဉ်ဇယားပါဝင်သော (နမူနာပုံစံနှင့် manifest နည်းလမ်း)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` — “Foundry အတွက် AZD Extensions” နှင့် “Agent-First Deployment” အပိုင်းငယ်များ
  - `docs/chapter-05-multi-agent/README.md` — Quick Start တွင် နမူနာပုံစံနှင့် manifest အခြေပြု deployment လမ်းကြောင်းနှစ်မျိုးစလုံးကို ယခုဖော်ပြထားသည်
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — Deploy အပိုင်းတွင် ယခု `azd ai agent init` ရွေးချယ်စရာ
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` — “ရောဂါရှာဖွေခြင်းအတွက် AZD AI Extension Commands” အပိုင်းငယ်
  - `resources/cheat-sheet.md` — `azd extension`, `azd ai agent init`, `azd mcp`နှင့်အတူ “AI နှင့် Extensions Commands” အပိုင်းအသစ် `azd infra generate`
- **📦 AZD AI နမူနာပုံစံအသစ်များ** ရှိ `microsoft-foundry-integration.md`:
  - **azure-search-openai-demo-csharp** — Blazor WebAssembly၊ Semantic Kernel နှင့် အသံဖြင့်စကားပြောနိုင်မှု ပါဝင်သော .NET RAG chat
  - **azure-search-openai-demo-java** — ACA ပါဝင်သော Langchain4J အသုံးပြု Java RAG chat/AKS deployment ရွေးချယ်စရာများ
  - **contoso-creative-writer** — Azure AI Agent Service၊ Bing Grounding နှင့် Prompty အသုံးပြုသည့် multi-agent ဖန်တီးရေးအက်ပ်
  - **serverless-chat-langchainjs** — Ollama local dev ပံ့ပိုးမှုပါဝင်သည့် Azure Functions + LangChain.js + Cosmos DB အသုံးပြု serverless RAG
  - **chat-with-your-data-solution-accelerator** — စီမံခန့်ခွဲသူပေါ်တယ်၊ Teams ပေါင်းစည်းမှုနှင့် PostgreSQL ပါဝင်သော လုပ်ငန်းသုံး RAG accelerator/Cosmos DB ရွေးချယ်စရာများ
  - **azure-ai-travel-agents** — .NET၊ Python၊ Java နှင့် TypeScript ဖြင့် ဆာဗာများပါဝင်သော multi-agent MCP orchestration ရည်ညွှန်းအက်ပ်
  - **azd-ai-starter** — အနည်းဆုံးပါဝင်သည့် Azure AI infrastructure Bicep starter နမူနာပုံစံ
  - **🔗 Awesome AZD AI Gallery လင့်ခ်** — ရည်ညွှန်းထားသည့် [awesome-azd AI ပြခန်း](https://azure.github.io/awesome-azd/?tags=ai) (နမူနာပုံစံ ၈၀ ကျော်)

#### ပြင်ဆင်ထားသည်
- **🔗 agents.md လမ်းညွှန်မှု**: ယခင်/နောက်ဆက်တွဲလင့်ခ်များသည် အခန်း ၂ README သင်ခန်းစာအစီအစဉ်နှင့် ယခုကိုက်ညီသည် (Microsoft Foundry ပေါင်းစည်းမှု → Agents → AI Model Deployment)
- **🔗 agents.md ပျက်နေသောလင့်ခ်များ**: `production-ai-practices.md` ပြင်ဆင်ထားသည် `../chapter-08-production/production-ai-practices.md` (နေရာ ၃ ခု)
- **📦 agents.md အသုံးမပြုတော့သောကုဒ်**: အစားထိုးထားသည် `opencensus` ဖြင့် `azure-monitor-opentelemetry` + OpenTelemetry SDK
- **🐛 agents.md မမှန်ကန်သော API**: ရွှေ့ထားသည် `max_tokens` မှ `create_agent()` သို့ `create_run()` အဖြစ် `max_completion_tokens`
- **🔢 agents.md တိုကင်ရေတွက်ခြင်း**: အကြမ်းဖျင်း `len//4` ခန့်မှန်းချက်ကို အစားထိုးထားသည် `tiktoken.encoding_for_model()`
- **azure-search-openai-demo**: ဝန်ဆောင်မှုများကို “Cognitive Search + App Service” မှ “Azure AI Search + Azure Container Apps” သို့ ပြင်ဆင်ထားသည် (မူလ host ကို ၂၀၂၄ အောက်တိုဘာတွင် ပြောင်းလဲခဲ့သည်)
- **contoso-chat**: ဖော်ပြချက်ကို repository ၏ အမှန်တကယ်ခေါင်းစဉ်နှင့် နည်းပညာအစုအဝေးနှင့် ကိုက်ညီစေရန် Azure AI Foundry + Prompty ကို ရည်ညွှန်းသည့်အဖြစ် အပ်ဒိတ်လုပ်ထားသည်

#### ဖယ်ရှားထားသည်
- **ai-document-processing**: အလုပ်မလုပ်သော နမူနာပုံစံရည်ညွှန်းချက်ကို ဖယ်ရှားထားသည် (AZD နမူနာပုံစံအဖြစ် အများပြည်သူကြည့်ရှုနိုင်သော repository မဟုတ်ပါ)

#### တိုးတက်ကောင်းမွန်အောင် ပြုလုပ်ထားသည်
- **📝 agents.md လေ့ကျင့်ခန်းများ**: လေ့ကျင့်ခန်း ၁ တွင် မျှော်မှန်းရလဒ်နှင့် `azd monitor` အဆင့်ကို ယခုဖော်ပြထားသည်။ လေ့ကျင့်ခန်း ၂ တွင် အပြည့်အစုံ `FunctionTool` မှတ်ပုံတင်ကုဒ် ပါဝင်ပြီး၊ လေ့ကျင့်ခန်း ၃ တွင် မရှင်းလင်းသော လမ်းညွှန်ချက်ကို တိကျသည့် `prepdocs.py` command များဖြင့် အစားထိုးထားသည်
- **📚 agents.md အရင်းအမြစ်များ**: စာရွက်စာတမ်းလင့်ခ်များကို လက်ရှိ Azure AI Agent Service စာရွက်စာတမ်းများနှင့် အမြန်စတင်လမ်းညွှန်သို့ အပ်ဒိတ်လုပ်ထားသည်
- **📋 agents.md နောက်တစ်ဆင့်ဇယား**: အခန်းတစ်ခုလုံးကို လွှမ်းခြုံနိုင်ရန် AI Workshop Lab လင့်ခ် ထည့်သွင်းထားသည်

#### အပ်ဒိတ်လုပ်ထားသောဖိုင်များ
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/coordination-patterns.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `resources/cheat-sheet.md`

---

### [v3.17.0] - 2026-02-05

#### သင်တန်းလမ်းညွှန်မှု တိုးတက်ကောင်းမွန်ခြင်း
**ဤဗားရှင်းတွင် ပိုမိုကောင်းမွန်သော ဇယားပုံစံဖြင့် README.md အခန်းလမ်းညွှန်မှုကို တိုးတက်ကောင်းမွန်စေသည်.**

#### ပြောင်းလဲထားသည်
- **သင်တန်းမြေပုံဇယား**: သင်ခန်းစာတိုက်ရိုက်လင့်ခ်များ၊ ကြာချိန်ခန့်မှန်းချက်များနှင့် ရှုပ်ထွေးမှုအဆင့်သတ်မှတ်ချက်များဖြင့် တိုးမြှင့်ထားသည်
- **ဖိုင်တွဲရှင်းလင်းခြင်း**: မလိုအပ်တော့သော ဖိုင်တွဲဟောင်းများကို ဖယ်ရှားထားသည် (deployment/, getting-started/, pre-deployment/, troubleshooting/)
- **လင့်ခ်အတည်ပြုခြင်း**: သင်တန်းမြေပုံဇယားရှိ အတွင်းလင့်ခ် ၂၁ ခုကျော်ကို အတည်ပြုပြီးဖြစ်သည်

### [v3.16.0] - 2026-02-05

#### ထုတ်ကုန်အမည်များ အပ်ဒိတ်လုပ်ခြင်း
**ဤဗားရှင်းတွင် ထုတ်ကုန်ရည်ညွှန်းချက်များကို Microsoft ၏ လက်ရှိအမှတ်တံဆိပ်အသုံးအနှုန်းများနှင့် ကိုက်ညီအောင် အပ်ဒိတ်လုပ်ထားသည်.**

#### ပြောင်းလဲထားသည်
- **Microsoft Foundry → Microsoft Foundry**: ဘာသာပြန်မဟုတ်သောဖိုင်များအတွင်းရှိ ရည်ညွှန်းချက်အားလုံးကို အပ်ဒိတ်လုပ်ထားသည်
- **Azure AI Agent Service → Foundry Agents**: လက်ရှိအမှတ်တံဆိပ်အသုံးအနှုန်းနှင့် ကိုက်ညီစေရန် ဝန်ဆောင်မှုအမည်ကို အပ်ဒိတ်လုပ်ထားသည်

#### အပ်ဒိတ်လုပ်ထားသောဖိုင်များ
- `README.md` - သင်တန်း၏ ပင်မဆင်းသက်စာမျက်နှာ
- `changelog.md` - ဗားရှင်းမှတ်တမ်း
- `course-outline.md` - သင်တန်းဖွဲ့စည်းပုံ
- `docs/chapter-02-ai-development/agents.md` - AI agents လမ်းညွှန်
- `examples/README.md` - နမူနာများဆိုင်ရာ စာရွက်စာတမ်း
- `workshop/README.md` - အလုပ်ရုံဆွေးနွေးပွဲ ဆင်းသက်စာမျက်နှာ
- `workshop/docs/index.md` - အလုပ်ရုံဆွေးနွေးပွဲ အညွှန်း
- `workshop/docs/instructions/*.md` - အလုပ်ရုံဆွေးနွေးပွဲ လမ်းညွှန်ဖိုင်အားလုံး

---

### [v3.15.0] - 2026-02-05

#### အဓိက repository ပြန်လည်ဖွဲ့စည်းခြင်း- အခန်းအခြေပြု ဖိုင်တွဲအမည်များ
**ဤဗားရှင်းတွင် လမ်းညွှန်ရပိုမိုရှင်းလင်းစေရန် စာရွက်စာတမ်းများကို သီးသန့်အခန်းဖိုင်တွဲများအဖြစ် ပြန်လည်ဖွဲ့စည်းထားသည်.**

#### ဖိုင်တွဲအမည် ပြောင်းလဲခြင်း
ဖိုင်တွဲဟောင်းများကို အခန်းနံပါတ်ပါသော ဖိုင်တွဲများဖြင့် အစားထိုးထားသည်-
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- အသစ်ထည့်ထားသည်- `docs/chapter-05-multi-agent/`

#### ဖိုင်များ ရွှေ့ပြောင်းခြင်း
| ဖိုင် | မှ | သို့ |
|------|------|---|
| azd-basics.md | getting-started/ | chapter-01-foundation/ |
| installation.md | getting-started/ | chapter-01-foundation/ |
| first-project.md | getting-started/ | chapter-01-foundation/ |
| configuration.md | getting-started/ | chapter-03-configuration/ |
| authsecurity.md | getting-started/ | chapter-03-configuration/ |
| microsoft-foundry-integration.md | microsoft-foundry/ | chapter-02-ai-development/ |
| agents.md | microsoft-foundry/ | chapter-02-ai-development/ |
| ai-model-deployment.md | microsoft-foundry/ | chapter-02-ai-development/ |
| ai-workshop-lab.md | microsoft-foundry/ | chapter-02-ai-development/ |
| production-ai-practices.md | microsoft-foundry/ | chapter-08-production/ |
| deployment-guide.md | deployment/ | chapter-04-infrastructure/ |
| provisioning.md | deployment/ | chapter-04-infrastructure/ |
| ဖြန့်ချိမှုမတိုင်မီ ဖိုင်အားလုံး | pre-deployment/ | chapter-06-pre-deployment/ |
| ပြဿနာဖြေရှင်းရေးဖိုင်အားလုံး | troubleshooting/ | chapter-07-troubleshooting/ |

#### ထည့်သွင်းထားသည်
- **📚 အခန်း README ဖိုင်များ**: အခန်းဖိုင်တွဲတစ်ခုစီတွင် အောက်ပါတို့ပါဝင်သော README.md ဖန်တီးထားသည်-
  - သင်ယူမှုရည်မှန်းချက်များနှင့် ကြာချိန်
  - ဖော်ပြချက်များပါဝင်သော သင်ခန်းစာဇယား
  - အမြန်စတင်အသုံးပြုရန် command များ
  - အခြားအခန်းများသို့ လမ်းညွှန်မှု

#### ပြောင်းလဲထားသည်
- **🔗 အတွင်းလင့်ခ်အားလုံးကို အပ်ဒိတ်လုပ်ထားသည်**: စာရွက်စာတမ်းဖိုင်အားလုံးတွင် လမ်းကြောင်း ၇၈ ခုကျော်ကို အပ်ဒိတ်လုပ်ထားသည်
- **🗺️ ပင်မ README.md**: သင်တန်းမြေပုံကို အခန်းဖွဲ့စည်းပုံအသစ်ဖြင့် အပ်ဒိတ်လုပ်ထားသည်
- **📝 examples/README.md**: အခန်းဖိုင်တွဲများသို့ အပြန်အလှန်ရည်ညွှန်းချက်များကို အပ်ဒိတ်လုပ်ထားသည်

#### ဖယ်ရှားထားသည်
- ဖိုင်တွဲဖွဲ့စည်းပုံဟောင်း (getting-started/, microsoft-foundry/, deployment/, pre-deployment/, troubleshooting/, ai-foundry/)

---

### [v3.14.0] - 2026-02-05

#### Repository ပြန်လည်ဖွဲ့စည်းခြင်း- အခန်းလမ်းညွှန်မှု
**ဤဗားရှင်းတွင် အခန်းလမ်းညွှန် README ဖိုင်များကို ထည့်သွင်းထားသည် (v3.15.0 ဖြင့် အစားထိုးပြီးဖြစ်သည်).**

---

### [v3.13.0] - 2026-02-05

#### AI Agents လမ်းညွှန်အသစ်
**ဤဗားရှင်းတွင် Azure Developer CLI ဖြင့် AI agents များကို ဖြန့်ချိရန် ပြည့်စုံသောလမ်းညွှန်ကို ထည့်သွင်းထားသည်.**

#### ထည့်သွင်းထားသည်
- **🤖 docs/microsoft-foundry/agents.md**: အောက်ပါတို့ကို လွှမ်းခြုံထားသော ပြည့်စုံသည့်လမ်းညွှန်-
  - AI agents များဆိုသည်မှာ ဘာလဲ၊ chatbot များနှင့် မည်သို့ကွာခြားသနည်း
  - အမြန်စတင်အသုံးပြုနိုင်သော agent နမူနာပုံစံ သုံးခု (Foundry Agents၊ Prompty၊ RAG)
  - Agent ဗိသုကာပုံစံများ (တစ်ခုတည်းသော agent၊ RAG၊ multi-agent)
  - ကိရိယာများကို ပြင်ဆင်သတ်မှတ်ခြင်းနှင့် စိတ်ကြိုက်ပြုပြင်ခြင်း
  - စောင့်ကြည့်ခြင်းနှင့် မက်ထရစ်များကို ခြေရာခံခြင်း
  - ကုန်ကျစရိတ်ဆိုင်ရာ စဉ်းစားချက်များနှင့် အကောင်းဆုံးဖြစ်အောင် ပြုလုပ်ခြင်း
  - အဖြစ်များသော ပြဿနာဖြေရှင်းရေးအခြေအနေများ
  - အောင်မြင်မှုစံနှုန်းများပါဝင်သော လက်တွေ့လေ့ကျင့်ခန်း သုံးခု

#### အကြောင်းအရာဖွဲ့စည်းပုံ
- **မိတ်ဆက်**: အစပြုသူများအတွက် agent အယူအဆများ
- **အမြန်စတင်ခြင်း**: ဖြင့် agents များကို ဖြန့်ချိရန် `azd init --template get-started-with-ai-agents`
- **ဗိသုကာပုံစံများ**: agent ပုံစံများ၏ မြင်သာသောပုံကြမ်းများ
- **ပြင်ဆင်သတ်မှတ်ခြင်း**: ကိရိယာတပ်ဆင်ခြင်းနှင့် ပတ်ဝန်းကျင်ပြောင်းလဲကိန်းများ
- **စောင့်ကြည့်ခြင်း**: Application Insights ပေါင်းစည်းမှု
- **လေ့ကျင့်ခန်းများ**: အဆင့်ဆင့် တိုးတက်သင်ယူနိုင်သော လက်တွေ့လေ့ကျင့်မှု (တစ်ခုလျှင် ၂၀–၄၅ မိနစ်)

---

### [v3.12.0] - 2026-02-05

#### DevContainer ပတ်ဝန်းကျင် အပ်ဒိတ်
**ဤဗားရှင်းတွင် AZD သင်ယူမှုအတွေ့အကြုံအတွက် ခေတ်မီကိရိယာများနှင့် ပိုမိုကောင်းမွန်သော မူလဆက်တင်များပါဝင်စေရန် development container ဖွဲ့စည်းပုံကို အပ်ဒိတ်လုပ်ထားသည်.**

#### ပြောင်းလဲထားသည်
- **🐳 အခြေခံပုံရိပ်**: မှ အပ်ဒိတ်လုပ်ထားသည် `python:3.12-bullseye` သို့ `python:3.12-bookworm` (Debian ၏ နောက်ဆုံးတည်ငြိမ်ဗားရှင်း)
- **📛 Container အမည်**: ရှင်းလင်းစေရန် “Python 3” မှ “AZD for Beginners” သို့ အမည်ပြောင်းထားသည်

#### ထည့်သွင်းထားသည်
- **🔧 Dev Container အင်္ဂါရပ်အသစ်များ**:
  - `azure-cli` Bicep ပံ့ပိုးမှုကို ဖွင့်ထားသည့်
  - `node:20` (AZD နမူနာပုံစံများအတွက် LTS ဗားရှင်း)
  - `github-cli` နမူနာပုံစံများကို စီမံရန်
  - `docker-in-docker` container app များ ဖြန့်ချိရန်

- **🔌 Port Forwarding**: ပုံမှန် development အတွက် ကြိုတင်ပြင်ဆင်ထားသော port များ-
  - 8000 (MkDocs အစမ်းကြည့်ရှုမှု)
  - 3000 (ဝဘ်အက်ပ်များ)
  - 5000 (Python Flask)
  - 8080 (API များ)

- **🧩 VS Code extension အသစ်များ**:
  - `ms-python.vscode-pylance` - Python IntelliSense ပိုမိုကောင်းမွန်စေခြင်း
  - `ms-azuretools.vscode-azurefunctions` - Azure Functions ပံ့ပိုးမှု
  - `ms-azuretools.vscode-docker` - Docker ပံ့ပိုးမှု
  - `ms-azuretools.vscode-bicep` - Bicep ဘာသာစကား ပံ့ပိုးမှု
  - `ms-azure-devtools.azure-resource-groups` - Azure အရင်းအမြစ်များ စီမံခန့်ခွဲမှု
  - `yzhang.markdown-all-in-one` - Markdown တည်းဖြတ်ခြင်း
  - `DavidAnson.vscode-markdownlint` - Markdown lint စစ်ဆေးခြင်း
  - `bierner.markdown-mermaid` - Mermaid ပုံကြမ်း ပံ့ပိုးမှု
  - `redhat.vscode-yaml` - YAML ပံ့ပိုးမှု (azure.yaml အတွက်)
  - `eamodio.gitlens` - Git ကို မြင်သာစွာကြည့်ရှုခြင်း
  - `mhutchie.git-graph` - Git မှတ်တမ်း

- **⚙️ VS Code ဆက်တင်များ**: Python interpreter၊ သိမ်းဆည်းသည့်အခါ format ပြုလုပ်ခြင်းနှင့် whitespace ဖြတ်တောက်ခြင်းအတွက် မူလဆက်တင်များ ထည့်သွင်းထားသည်

- **📦 requirements-dev.txt ကို အပ်ဒိတ်လုပ်ထားသည်**:
  - MkDocs minify plugin ကို ထည့်သွင်းထားသည်
  - ကုဒ်အရည်အသွေးအတွက် pre-commit ကို ထည့်သွင်းထားသည်
  - Azure SDK package များ ထည့်သွင်းထားသည် (azure-identity, azure-mgmt-resource)

#### ပြင်ဆင်ထားသည်
- **ဖန်တီးပြီးနောက် လုပ်ဆောင်ချက်**: ယခု container စတင်ချိန်တွင် AZD နှင့် Azure CLI တပ်ဆင်ထားမှုကို စစ်ဆေးသည်

---

### [v3.11.0] - 2026-02-05

#### အစပြုသူများအတွက် လွယ်ကူစေရန် README ကို အကြီးအကျယ် ပြင်ဆင်ခြင်း
**ဤဗားရှင်းတွင် README.md ကို အစပြုသူများ ပိုမိုနားလည်လွယ်စေရန် သိသိသာသာ တိုးတက်ကောင်းမွန်စေပြီး AI developer များအတွက် မရှိမဖြစ်အရင်းအမြစ်များကို ထည့်သွင်းထားသည်.**

#### ထည့်သွင်းထားသည်
- **🆚 Azure CLI နှင့် AZD နှိုင်းယှဉ်ချက်**: လက်တွေ့ဥပမာများဖြင့် ကိရိယာတစ်ခုစီကို မည်သည့်အခါ အသုံးပြုရမည်ကို ရှင်းလင်းစွာ ဖော်ပြထားသည်
- **🌟 Awesome AZD လင့်ခ်များ**: အသိုင်းအဝိုင်း နမူနာပုံစံပြခန်းနှင့် ပံ့ပိုးကူညီမှုဆိုင်ရာ အရင်းအမြစ်များသို့ တိုက်ရိုက်လင့်ခ်များ-
  - [Awesome AZD ပြခန်း](https://azure.github.io/awesome-azd/) - ချက်ချင်းဖြန့်ချိနိုင်သော နမူနာပုံစံ ၂၀၀ ကျော်
  - [နမူနာပုံစံ တင်သွင်းရန်](https://github.com/Azure/awesome-azd/issues) - အသိုင်းအဝိုင်း၏ ပံ့ပိုးကူညီမှု
- **🎯 အမြန်စတင်လမ်းညွှန်**: စတင်အသုံးပြုရန် အဆင့် ၃ ဆင့်ပါ အပိုင်းကို ရိုးရှင်းအောင် ပြုလုပ်ထားသည် (တပ်ဆင်ရန် → လော့ဂ်အင်ဝင်ရန် → ဖြန့်ချိရန်)
- **📊 အတွေ့အကြုံအလိုက် လမ်းညွှန်ဇယား**: developer ၏ အတွေ့အကြုံအပေါ် မူတည်၍ မည်သည့်နေရာမှ စတင်ရမည်ကို ရှင်းလင်းစွာ လမ်းညွှန်ထားသည်

#### ပြောင်းလဲထားသည်
- **README ဖွဲ့စည်းပုံ**: အချက်အလက်များကို အဆင့်ဆင့်ဖော်ပြနိုင်ရန် ပြန်လည်စီစဉ်ထားပြီး အဓိကအချက်အလက်များကို ဦးစွာဖော်ပြထားသည်
- **မိတ်ဆက်အပိုင်း**: “The Magic of `azd up`” ကို အစပြုသူများအတွက် ရှင်းပြရန် ပြန်လည်ရေးသားထားသည်
- **ထပ်နေသောအကြောင်းအရာများကို ဖယ်ရှားထားသည်**: ထပ်နေသော ပြဿနာဖြေရှင်းရေးအပိုင်းကို ဖယ်ရှားထားသည်
- **ပြဿနာဖြေရှင်းရေး ကွန်မန်းများ**: ပြင်ဆင်ခဲ့သည် `azd logs` မှန်ကန်သော ကွန်မန်းကို အသုံးပြုရန် ကိုးကားချက်ကို `azd monitor --logs`

#### ပြင်ဆင်ချက်များ
- **🔐 အထောက်အထားစိစစ်ရေး ကွန်မန်းများ**: ထည့်သွင်းခဲ့သည် `azd auth login` နှင့် `azd auth logout` ကို cheat-sheet.md တွင်
- **မမှန်ကန်သော ကွန်မန်းကိုးကားချက်များ**: ကျန်ရှိနေသော `azd logs` ကို README ပြဿနာဖြေရှင်းရေးအပိုင်းမှ ဖယ်ရှားခဲ့သည်

#### မှတ်ချက်များ
- **အကျုံးဝင်သည့် နယ်ပယ်**: ပင်မ README.md နှင့် resources တွင် အပြောင်းအလဲများ ပြုလုပ်ခဲ့သည်/cheat-sheet.md
- **ရည်ရွယ်ထားသော အသုံးပြုသူများ**: AZD ကို စတင်အသုံးပြုသည့် developer များအတွက် အထူးရည်ရွယ်ထားသော တိုးတက်မှုများ

---

### [v3.10.0] - 2026-02-05

#### Azure Developer CLI ကွန်မန်းတိကျမှု အပ်ဒိတ်
**ဤဗားရှင်းတွင် စာတမ်းများတစ်လျှောက် မရှိသော AZD ကွန်မန်းများကို ပြင်ဆင်ပြီး ကုဒ်ဥပမာအားလုံးတွင် မှန်ကန်သော Azure Developer CLI syntax ကို အသုံးပြုထားကြောင်း သေချာစေသည်.**

#### ပြင်ဆင်ချက်များ
- **🔧 မရှိသော AZD ကွန်မန်းများကို ဖယ်ရှားခြင်း**: မမှန်ကန်သော ကွန်မန်းများကို ပြည့်စုံစွာ စစ်ဆေးပြီး ပြင်ဆင်ခြင်း:
  - `azd logs` (မရှိပါ) → အစားထိုးခဲ့သည် `azd monitor --logs` သို့မဟုတ် Azure CLI အစားထိုးနည်းလမ်းများဖြင့်
  - `azd service` ကွန်မန်းခွဲများ (မရှိပါ) → အစားထိုးခဲ့သည် `azd show` နှင့် Azure CLI ဖြင့်
  - `azd infra import/export/validate` (မရှိပါ) → ဖယ်ရှားခဲ့သည် သို့မဟုတ် မှန်ကန်သော အစားထိုးနည်းလမ်းများဖြင့် အစားထိုးခဲ့သည်
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` flag များ (မရှိပါ) → ဖယ်ရှားခဲ့သည်
  - `azd provision --what-if/--rollback` flag များ (မရှိပါ) → အသုံးပြုရန် အပ်ဒိတ်လုပ်ခဲ့သည် `--preview`
  - `azd config validate` (မရှိပါ) → အစားထိုးခဲ့သည် `azd config list`
  - `azd info`, `azd history`, `azd metrics` (မရှိပါ) → ဖယ်ရှားခဲ့သည်

- **📚 ကွန်မန်းများကို ပြင်ဆင်ပြီး အပ်ဒိတ်လုပ်ထားသော ဖိုင်များ**:
  - `resources/cheat-sheet.md`: ကွန်မန်းကိုးကားချက်ကို အကြီးအကျယ် ပြန်လည်ပြင်ဆင်ခဲ့သည်
  - `docs/deployment/deployment-guide.md`: rollback နှင့် deployment နည်းဗျူဟာများကို ပြင်ဆင်ခဲ့သည်
  - `docs/troubleshooting/debugging.md`: log ခွဲခြမ်းစိတ်ဖြာမှု အပိုင်းများကို ပြင်ဆင်ခဲ့သည်
  - `docs/troubleshooting/common-issues.md`: ပြဿနာဖြေရှင်းရေး ကွန်မန်းများကို အပ်ဒိတ်လုပ်ခဲ့သည်
  - `docs/troubleshooting/ai-troubleshooting.md`: AZD debugging အပိုင်းကို ပြင်ဆင်ခဲ့သည်
  - `docs/getting-started/azd-basics.md`: စောင့်ကြည့်ရေး ကွန်မန်းများကို ပြင်ဆင်ခဲ့သည်
  - `docs/getting-started/first-project.md`: စောင့်ကြည့်ခြင်းနှင့် debugging ဥပမာများကို အပ်ဒိတ်လုပ်ခဲ့သည်
  - `docs/getting-started/installation.md`: အကူအညီနှင့် ဗားရှင်းဥပမာများကို ပြင်ဆင်ခဲ့သည်
  - `docs/pre-deployment/application-insights.md`: log ကြည့်ရှုရေး ကွန်မန်းများကို ပြင်ဆင်ခဲ့သည်
  - `docs/pre-deployment/coordination-patterns.md`: agent debugging ကွန်မန်းများကို ပြင်ဆင်ခဲ့သည်

- **📝 ဗားရှင်းကိုးကားချက်ကို အပ်ဒိတ်လုပ်ခြင်း**: 
  - `docs/getting-started/installation.md`: ပုံသေသတ်မှတ်ထားသော `1.5.0` ဗားရှင်းကို ယေဘုယျ `1.x.x` အဖြစ် ပြောင်းလဲပြီး ထုတ်ပြန်ချက်များသို့ လင့်ခ်ထည့်သွင်းခဲ့သည်

#### ပြောင်းလဲချက်များ
- **Rollback နည်းဗျူဟာများ**: Git အခြေပြု rollback ကို အသုံးပြုရန် စာတမ်းများကို အပ်ဒိတ်လုပ်ခဲ့သည် (AZD တွင် မူလပါ rollback လုပ်ဆောင်ချက် မရှိပါ)
- **Log ကြည့်ရှုခြင်း**: အစားထိုးခဲ့သည် `azd logs` ကိုးကားချက်များကို `azd monitor --logs`, `azd monitor --live`နှင့် Azure CLI ကွန်မန်းများဖြင့်
- **စွမ်းဆောင်ရည်အပိုင်း**: မရှိသော parallel/incremental deployment flag များကို ဖယ်ရှားပြီး မှန်ကန်သော အစားထိုးနည်းလမ်းများကို ပေးထားသည်

#### နည်းပညာဆိုင်ရာ အသေးစိတ်အချက်အလက်များ
- **မှန်ကန်သော AZD ကွန်မန်းများ**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- **မှန်ကန်သော azd monitor flag များ**: `--live`, `--logs`, `--overview`
- **ဖယ်ရှားထားသော လုပ်ဆောင်ချက်များ**: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### မှတ်ချက်များ
- **အတည်ပြုစစ်ဆေးခြင်း**: ကွန်မန်းများကို Azure Developer CLI v1.23.x နှင့် တိုက်ဆိုင်စစ်ဆေးထားသည်

---

### [v3.9.0] - 2026-02-05

#### အလုပ်ရုံဆွေးနွေးပွဲ ပြီးစီးမှုနှင့် စာတမ်းအရည်အသွေး အပ်ဒိတ်
**ဤဗားရှင်းတွင် အပြန်အလှန်လေ့ကျင့်နိုင်သော အလုပ်ရုံဆွေးနွေးပွဲ မော်ဂျူးများကို ပြီးစီးအောင် လုပ်ဆောင်ထားပြီး ပျက်နေသော စာတမ်းလင့်ခ်အားလုံးကို ပြင်ဆင်ကာ Microsoft AZD အသုံးပြုသည့် AI developer များအတွက် အကြောင်းအရာ အရည်အသွေးတစ်ခုလုံးကို မြှင့်တင်ထားသည်.**

#### ထည့်သွင်းချက်များ
- **📝 CONTRIBUTING.md**: အောက်ပါတို့ ပါဝင်သော ပံ့ပိုးကူညီမှု လမ်းညွှန်စာတမ်းအသစ်:
  - ပြဿနာများကို တင်ပြရန်နှင့် အပြောင်းအလဲများ အဆိုပြုရန် ရှင်းလင်းသော ညွှန်ကြားချက်များ
  - အကြောင်းအရာအသစ်များအတွက် စာတမ်းရေးသားမှု စံနှုန်းများ
  - ကုဒ်ဥပမာ လမ်းညွှန်ချက်များနှင့် commit message စည်းမျဉ်းများ
  - အသိုင်းအဝိုင်းတွင် ပါဝင်ဆောင်ရွက်မှုဆိုင်ရာ အချက်အလက်များ

#### ပြီးစီးမှုများ
- **🎯 အလုပ်ရုံဆွေးနွေးပွဲ မော်ဂျူး 7 (နိဂုံးချုပ်)**: အောက်ပါတို့ပါဝင်သော နိဂုံးချုပ်မော်ဂျူးကို အပြည့်အဝ ပြီးစီးအောင် လုပ်ဆောင်ခဲ့သည်:
  - အလုပ်ရုံဆွေးနွေးပွဲတွင် အောင်မြင်ခဲ့မှုများ၏ ပြည့်စုံသော အကျဉ်းချုပ်
  - AZD၊ template များနှင့် Microsoft Foundry ကို လွှမ်းခြုံထားသော ကျွမ်းကျင်လာသည့် အဓိကသဘောတရားများ အပိုင်း
  - ဆက်လက်လေ့လာရန် အကြံပြုချက်များ
  - အခက်အခဲအဆင့် သတ်မှတ်ချက်များပါဝင်သော အလုပ်ရုံဆွေးနွေးပွဲ စိန်ခေါ်လေ့ကျင့်ခန်းများ
  - အသိုင်းအဝိုင်းမှ အကြံပြုချက်နှင့် ပံ့ပိုးကူညီမှု လင့်ခ်များ

- **📚 အလုပ်ရုံဆွေးနွေးပွဲ မော်ဂျူး 3 (အစိတ်အပိုင်းခွဲခြမ်းခြင်း)**: သင်ယူမှု ရည်မှန်းချက်များကို အောက်ပါတို့ဖြင့် အပ်ဒိတ်လုပ်ခဲ့သည်:
  - MCP server များနှင့် GitHub Copilot ကို အသက်သွင်းရန် လမ်းညွှန်ချက်
  - AZD template ဖိုင်တွဲ ဖွဲ့စည်းပုံကို နားလည်ခြင်း
  - Infrastructure-as-code (Bicep) ဖွဲ့စည်းမှု ပုံစံများ
  - လက်တွေ့လေ့ကျင့်ခန်း ညွှန်ကြားချက်များ

- **🔧 အလုပ်ရုံဆွေးနွေးပွဲ မော်ဂျူး 6 (ဖျက်သိမ်းခြင်း)**: အောက်ပါတို့ဖြင့် ပြီးစီးအောင် လုပ်ဆောင်ခဲ့သည်:
  - ရင်းမြစ်များ ရှင်းလင်းခြင်းနှင့် ကုန်ကျစရိတ် စီမံခန့်ခွဲမှု ရည်မှန်းချက်များ
  - `azd down` ကို အခြေခံအဆောက်အအုံများ လုံခြုံစွာ ဖယ်ရှားရန် အသုံးပြုခြင်း
  - ယာယီဖျက်ထားသော cognitive service များကို ပြန်လည်ရယူရန် လမ်းညွှန်ချက်
  - GitHub Copilot နှင့် Azure Portal အတွက် အပိုလေ့လာရေး မေးခွန်းများ

#### ပြင်ဆင်ချက်များ
- **🔗 ပျက်နေသော လင့်ခ်များကို ပြင်ဆင်ခြင်း**: ပျက်နေသော အတွင်းပိုင်းစာတမ်းလင့်ခ် 15 ခုကျော်ကို ပြင်ဆင်ခဲ့သည်:
  - `docs/ai-foundry/ai-model-deployment.md`: microsoft-foundry-integration.md သို့ သွားသည့် လမ်းကြောင်းများကို ပြင်ဆင်ခဲ့သည်
  - `docs/troubleshooting/ai-troubleshooting.md`: ai-model-deployment.md နှင့် production-ai-practices.md လမ်းကြောင်းများကို ပြင်ဆင်ခဲ့သည်
  - `docs/getting-started/first-project.md`: မရှိသော cicd-integration.md ကို deployment-guide.md ဖြင့် အစားထိုးခဲ့သည်
  - `examples/retail-scenario.md`: FAQ နှင့် ပြဿနာဖြေရှင်းရေးလမ်းညွှန် လမ်းကြောင်းများကို ပြင်ဆင်ခဲ့သည်
  - `examples/container-app/microservices/README.md`: သင်တန်းပင်မစာမျက်နှာနှင့် deployment လမ်းညွှန် လမ်းကြောင်းများကို ပြင်ဆင်ခဲ့သည်
  - `resources/faq.md` နှင့် `resources/glossary.md`: AI အခန်း ကိုးကားချက်များကို အပ်ဒိတ်လုပ်ခဲ့သည်
  - `course-outline.md`: သင်ကြားသူလမ်းညွှန်နှင့် AI အလုပ်ရုံဆွေးနွေးပွဲ လက်တွေ့လေ့ကျင့်ခန်း ကိုးကားချက်များကို ပြင်ဆင်ခဲ့သည်

- **📅 အလုပ်ရုံဆွေးနွေးပွဲ အခြေအနေပြ စာတန်း**: "Under Construction" မှ ဖေဖော်ဝါရီ 2026 ရက်စွဲပါ လုပ်ဆောင်ဆဲ အလုပ်ရုံဆွေးနွေးပွဲ အခြေအနေသို့ အပ်ဒိတ်လုပ်ခဲ့သည်

- **🔗 အလုပ်ရုံဆွေးနွေးပွဲ လမ်းညွှန်လင့်ခ်များ**: အလုပ်ရုံဆွေးနွေးပွဲ README.md တွင် မရှိသော lab-1-azd-basics ဖိုင်တွဲသို့ ညွှန်နေသည့် ပျက်နေသော လမ်းညွှန်လင့်ခ်များကို ပြင်ဆင်ခဲ့သည်

#### ပြောင်းလဲချက်များ
- **အလုပ်ရုံဆွေးနွေးပွဲ တင်ပြပုံ**: "တည်ဆောက်ဆဲ" သတိပေးချက်ကို ဖယ်ရှားခဲ့ပြီး အလုပ်ရုံဆွေးနွေးပွဲသည် ယခု ပြီးစီးကာ အသုံးပြုရန် အသင့်ဖြစ်နေပြီ
- **လမ်းညွှန်လင့်ခ်များ တစ်သမတ်တည်းရှိမှု**: အလုပ်ရုံဆွေးနွေးပွဲ မော်ဂျူးအားလုံးတွင် မော်ဂျူးအချင်းချင်း သင့်လျော်စွာ သွားလာနိုင်ကြောင်း သေချာစေခဲ့သည်
- **သင်ယူမှုလမ်းကြောင်း ကိုးကားချက်များ**: မှန်ကန်သော microsoft-foundry လမ်းကြောင်းများကို အသုံးပြုရန် အခန်းအချင်းချင်း ကိုးကားချက်များကို အပ်ဒိတ်လုပ်ခဲ့သည်

#### အတည်ပြုစစ်ဆေးချက်များ
- ✅ အင်္ဂလိပ် markdown ဖိုင်အားလုံးတွင် မှန်ကန်သော အတွင်းပိုင်းလင့်ခ်များ ပါရှိသည်
- ✅ အလုပ်ရုံဆွေးနွေးပွဲ မော်ဂျူး 0-7 သည် သင်ယူမှုရည်မှန်းချက်များနှင့်အတူ ပြီးစီးပြီ
- ✅ အခန်းများနှင့် မော်ဂျူးများအကြား သွားလာမှု မှန်ကန်စွာ အလုပ်လုပ်သည်
- ✅ အကြောင်းအရာသည် Microsoft AZD အသုံးပြုသည့် AI developer များအတွက် သင့်လျော်သည်
- ✅ စတင်လေ့လာသူများ နားလည်လွယ်သော ဘာသာစကားနှင့် ဖွဲ့စည်းပုံကို တစ်လျှောက်လုံး ထိန်းသိမ်းထားသည်
- ✅ CONTRIBUTING.md တွင် အသိုင်းအဝိုင်းမှ ပံ့ပိုးကူညီသူများအတွက် ရှင်းလင်းသော လမ်းညွှန်ချက်များ ပါရှိသည်

#### နည်းပညာဆိုင်ရာ အကောင်အထည်ဖော်မှု
- **လင့်ခ် အတည်ပြုစစ်ဆေးခြင်း**: အလိုအလျောက် PowerShell script ဖြင့် .md အတွင်းပိုင်းလင့်ခ်အားလုံးကို စစ်ဆေးခဲ့သည်
- **အကြောင်းအရာ စစ်ဆေးမှု**: အလုပ်ရုံဆွေးနွေးပွဲ ပြီးစီးမှုနှင့် စတင်လေ့လာသူများအတွက် သင့်လျော်မှုကို လူကိုယ်တိုင် ပြန်လည်စစ်ဆေးခဲ့သည်
- **လမ်းညွှန်စနစ်**: တစ်သမတ်တည်းရှိသော အခန်းနှင့် မော်ဂျူး လမ်းညွှန်ပုံစံများကို အသုံးပြုခဲ့သည်

#### မှတ်ချက်များ
- **အကျုံးဝင်သည့် နယ်ပယ်**: အင်္ဂလိပ်စာတမ်းများတွင်သာ အပြောင်းအလဲများ ပြုလုပ်ခဲ့သည်
- **ဘာသာပြန်ချက်များ**: ဤဗားရှင်းတွင် ဘာသာပြန်ဖိုင်တွဲများကို အပ်ဒိတ်မလုပ်ထားပါ (အလိုအလျောက် ဘာသာပြန်စနစ်ဖြင့် နောက်မှ တစ်ပြေးညီ ပြင်ဆင်မည်)
- **အလုပ်ရုံဆွေးနွေးပွဲ ကြာချိန်**: ပြီးစီးထားသော အလုပ်ရုံဆွေးနွေးပွဲတွင် ယခု လက်တွေ့သင်ယူချိန် 3-4 နာရီ ပါဝင်သည်

---

### [v3.8.0] - 2025-11-19

#### အဆင့်မြင့် စာတမ်းများ: စောင့်ကြည့်ခြင်း၊ လုံခြုံရေးနှင့် agent မျိုးစုံ ပုံစံများ
**ဤဗားရှင်းတွင် production deployment များအတွက် Application Insights ပေါင်းစည်းခြင်း၊ အထောက်အထားစိစစ်ရေး ပုံစံများနှင့် agent မျိုးစုံ ပူးပေါင်းဆောင်ရွက်မှုဆိုင်ရာ ပြည့်စုံသော A-grade သင်ခန်းစာများကို ထည့်သွင်းထားသည်.**

#### ထည့်သွင်းချက်များ
- **📊 Application Insights ပေါင်းစည်းခြင်း သင်ခန်းစာ**: တွင် `docs/pre-deployment/application-insights.md`:
  - အလိုအလျောက် ရင်းမြစ်များ ပြင်ဆင်ပေးသည့် AZD ကို အဓိကထားသော deployment
  - Application Insights + Log Analytics အတွက် ပြည့်စုံသော Bicep template များ
  - စိတ်ကြိုက် telemetry ပါဝင်သည့် အလုပ်လုပ်နိုင်သော Python application များ (လိုင်း 1,200 ကျော်)
  - AI/LLM စောင့်ကြည့်ရေး ပုံစံများ (Microsoft Foundry Models token/ကုန်ကျစရိတ် ခြေရာခံခြင်း)
  - Mermaid diagram 6 ခု (ဗိသုကာပုံစံ၊ ဖြန့်ဝေထားသော ခြေရာခံခြင်း၊ telemetry စီးဆင်းမှု)
  - လက်တွေ့လေ့ကျင့်ခန်း 3 ခု (သတိပေးချက်များ၊ dashboard များ၊ AI စောင့်ကြည့်ခြင်း)
  - Kusto query ဥပမာများနှင့် ကုန်ကျစရိတ် အကောင်းဆုံးဖြစ်စေရေး နည်းဗျူဟာများ
  - တိုက်ရိုက် မက်ထရစ်စီးဆင်းမှုနှင့် အချိန်နှင့်တစ်ပြေးညီ debugging
  - production တွင် အသုံးပြုရန် အသင့်ဖြစ်သော ပုံစံများဖြင့် သင်ယူချိန် 40-50 မိနစ်

- **🔐 အထောက်အထားစိစစ်ရေးနှင့် လုံခြုံရေးပုံစံများ သင်ခန်းစာ**: တွင် `docs/getting-started/authsecurity.md`:
  - အထောက်အထားစိစစ်ရေး ပုံစံ 3 မျိုး (connection string များ၊ Key Vault၊ managed identity)
  - လုံခြုံသော deployment များအတွက် ပြည့်စုံသော Bicep အခြေခံအဆောက်အအုံ template များ
  - Azure SDK ပေါင်းစည်းမှုပါဝင်သော Node.js application ကုဒ်
  - ပြည့်စုံသော လေ့ကျင့်ခန်း 3 ခု (managed identity ဖွင့်ခြင်း၊ user-assigned identity၊ Key Vault rotation)
  - လုံခြုံရေး အကောင်းဆုံးလုပ်ထုံးလုပ်နည်းများနှင့် RBAC ဖွဲ့စည်းပုံများ
  - ပြဿနာဖြေရှင်းရေး လမ်းညွှန်နှင့် ကုန်ကျစရိတ် ခွဲခြမ်းစိတ်ဖြာမှု
  - production တွင် အသုံးပြုရန် အသင့်ဖြစ်သော စကားဝှက်မလိုသည့် အထောက်အထားစိစစ်ရေး ပုံစံများ

- **🤖 Agent မျိုးစုံ ပူးပေါင်းဆောင်ရွက်မှု ပုံစံများ သင်ခန်းစာ**: တွင် `docs/pre-deployment/coordination-patterns.md`:
  - ပူးပေါင်းဆောင်ရွက်မှု ပုံစံ 5 မျိုး (အစဉ်လိုက်၊ အပြိုင်၊ အဆင့်ဆင့်၊ ဖြစ်ရပ်အခြေပြု၊ သဘောတူညီမှုအခြေပြု)
  - ပြည့်စုံသော orchestrator service အကောင်အထည်ဖော်မှု (Python/Flask၊ လိုင်း 1,500 ကျော်)
  - အထူးပြု agent အကောင်အထည်ဖော်မှု 3 ခု (သုတေသီ၊ စာရေးသူ၊ တည်းဖြတ်သူ)
  - မက်ဆေ့ချ်များကို တန်းစီရန် Service Bus ပေါင်းစည်းမှု
  - ဖြန့်ဝေထားသော စနစ်များအတွက် Cosmos DB အခြေအနေ စီမံခန့်ခွဲမှု
  - agent များ၏ အပြန်အလှန်ဆက်သွယ်မှုကို ပြသသော Mermaid diagram 6 ခု
  - အဆင့်မြင့် လေ့ကျင့်ခန်း 3 ခု (အချိန်ကုန်ဆုံးမှု ကိုင်တွယ်ခြင်း၊ ပြန်လည်ကြိုးစားမှု logic၊ circuit breaker)
  - ကုန်ကျစရိတ် အသေးစိတ် ($240-565/လ) နှင့် အကောင်းဆုံးဖြစ်စေရေး နည်းဗျူဟာများ
  - စောင့်ကြည့်ရန် Application Insights ပေါင်းစည်းမှု

#### မြှင့်တင်ချက်များ
- **Deployment မပြုမီ အခန်း**: ယခု ပြည့်စုံသော စောင့်ကြည့်ရေးနှင့် ပူးပေါင်းဆောင်ရွက်မှု ပုံစံများ ပါဝင်သည်
- **စတင်အသုံးပြုခြင်း အခန်း**: ကျွမ်းကျင်အဆင့် အထောက်အထားစိစစ်ရေး ပုံစံများဖြင့် မြှင့်တင်ထားသည်
- **Production အဆင်သင့်ဖြစ်မှု**: လုံခြုံရေးမှ observability အထိ ပြည့်စုံစွာ လွှမ်းခြုံထားသည်
- **သင်တန်း အကြမ်းဖျဉ်း**: အခန်း 3 နှင့် 6 ရှိ သင်ခန်းစာအသစ်များကို ကိုးကားရန် အပ်ဒိတ်လုပ်ထားသည်

#### ပြောင်းလဲချက်များ
- **သင်ယူမှု တိုးတက်စဉ်**: သင်တန်းတစ်လျှောက် လုံခြုံရေးနှင့် စောင့်ကြည့်ခြင်းကို ပိုမိုကောင်းမွန်စွာ ပေါင်းစည်းထားသည်
- **စာတမ်း အရည်အသွေး**: တစ်သမတ်တည်းရှိသော A-grade စံနှုန်းများ (95-97%) ကို သင်ခန်းစာအသစ်များတစ်လျှောက် အသုံးပြုထားသည်
- **Production ပုံစံများ**: လုပ်ငန်းသုံး deployment များအတွက် အစမှအဆုံး ပြည့်စုံစွာ လွှမ်းခြုံထားသည်

#### တိုးတက်မှုများ
- **Developer အတွေ့အကြုံ**: ဖွံ့ဖြိုးရေးမှ production စောင့်ကြည့်ခြင်းအထိ ရှင်းလင်းသော လမ်းကြောင်း
- **လုံခြုံရေး စံနှုန်းများ**: အထောက်အထားစိစစ်ခြင်းနှင့် လျှို့ဝှက်အချက်အလက် စီမံခန့်ခွဲခြင်းအတွက် ကျွမ်းကျင်အဆင့် ပုံစံများ
- **Observability**: Application Insights ကို AZD နှင့် ပြည့်စုံစွာ ပေါင်းစည်းခြင်း
- **AI workload များ**: Microsoft Foundry Models နှင့် agent မျိုးစုံပါဝင်သော စနစ်များအတွက် အထူးပြု စောင့်ကြည့်ခြင်း

#### အတည်ပြုစစ်ဆေးချက်များ
- ✅ သင်ခန်းစာအားလုံးတွင် ပြည့်စုံစွာ အလုပ်လုပ်နိုင်သော ကုဒ် ပါဝင်သည် (ကုဒ်အစိတ်အပိုင်းများသာ မဟုတ်ပါ)
- ✅ ရုပ်ပုံဖြင့် သင်ယူရန် Mermaid diagram များ (သင်ခန်းစာ 3 ခုတွင် စုစုပေါင်း 19 ခု)
- ✅ အတည်ပြုစစ်ဆေးရန် အဆင့်များပါဝင်သော လက်တွေ့လေ့ကျင့်ခန်းများ (စုစုပေါင်း 9 ခု)
- ✅ production တွင် အသုံးပြုရန် အသင့်ဖြစ်ပြီး အောက်ပါတို့မှတစ်ဆင့် deploy လုပ်နိုင်သော Bicep template များ `azd up`
- ✅ ကုန်ကျစရိတ် ခွဲခြမ်းစိတ်ဖြာမှုနှင့် အကောင်းဆုံးဖြစ်စေရေး နည်းဗျူဟာများ
- ✅ ပြဿနာဖြေရှင်းရေး လမ်းညွှန်များနှင့် အကောင်းဆုံးလုပ်ထုံးလုပ်နည်းများ
- ✅ အတည်ပြုစစ်ဆေးရေး ကွန်မန်းများပါဝင်သော အသိပညာ စစ်ဆေးချက်များ

#### စာတမ်းအဆင့်သတ်မှတ်မှု ရလဒ်များ
- **docs/pre-deployment/application-insights.md**: - ပြည့်စုံသော စောင့်ကြည့်ရေး လမ်းညွှန်
- **docs/getting-started/authsecurity.md**: - ကျွမ်းကျင်အဆင့် လုံခြုံရေးပုံစံများ
- **docs/pre-deployment/coordination-patterns.md**: - အဆင့်မြင့် agent မျိုးစုံ ဗိသုကာပုံစံများ
- **အကြောင်းအရာအသစ် အားလုံး**: - တစ်သမတ်တည်းရှိသော အရည်အသွေးမြင့် စံနှုန်းများ

#### နည်းပညာဆိုင်ရာ အကောင်အထည်ဖော်မှု
- **Application Insights**: Log Analytics + စိတ်ကြိုက် telemetry + ဖြန့်ဝေထားသော ခြေရာခံခြင်း
- **အထောက်အထားစိစစ်ခြင်း**: Managed Identity + Key Vault + RBAC ပုံစံများ
- **Agent မျိုးစုံ**: Service Bus + Cosmos DB + Container Apps + orchestration
- **စောင့်ကြည့်ခြင်း**: တိုက်ရိုက် မက်ထရစ်များ + Kusto query များ + သတိပေးချက်များ + dashboard များ
- **ကုန်ကျစရိတ် စီမံခန့်ခွဲမှု**: နမူနာကောက်ယူမှု နည်းဗျူဟာများ၊ ထိန်းသိမ်းထားရှိမှု မူဝါဒများ၊ ဘတ်ဂျက် ထိန်းချုပ်မှုများ

### [v3.7.0] - 2025-11-19

#### စာတမ်းအရည်အသွေး တိုးတက်မှုများနှင့် Microsoft Foundry Models ဥပမာအသစ်
**ဤဗားရှင်းတွင် repository တစ်ခုလုံးရှိ စာတမ်းအရည်အသွေးကို မြှင့်တင်ထားပြီး gpt-4.1 chat interface ပါဝင်သော ပြည့်စုံသည့် Microsoft Foundry Models deployment ဥပမာကို ထည့်သွင်းထားသည်.**

#### ထည့်သွင်းချက်များ
- **🤖 Microsoft Foundry Models Chat ဥပမာ**: အောက်ပါတွင် အလုပ်လုပ်နိုင်သော အကောင်အထည်ဖော်မှုပါဝင်သည့် ပြည့်စုံသော gpt-4.1 deployment `examples/azure-openai-chat/`:
  - ပြည့်စုံသော Microsoft Foundry Models အခြေခံအဆောက်အအုံ (gpt-4.1 model deployment)
  - စကားပြောမှတ်တမ်းပါဝင်သော Python command-line chat interface
  - API key ကို လုံခြုံစွာ သိမ်းဆည်းရန် Key Vault ပေါင်းစည်းမှု
  - Token အသုံးပြုမှု ခြေရာခံခြင်းနှင့် ကုန်ကျစရိတ် ခန့်မှန်းခြင်း
  - အသုံးပြုမှုနှုန်း ကန့်သတ်ခြင်းနှင့် အမှားများ ကိုင်တွယ်ခြင်း
  - 35-45 မိနစ်ကြာ deployment လမ်းညွှန်ပါဝင်သော ပြည့်စုံသည့် README
  - production တွင် အသုံးပြုရန် အသင့်ဖြစ်သော ဖိုင် 11 ခု (Bicep template များ၊ Python app၊ ဖွဲ့စည်းပုံ)
- **📚 စာတမ်း လေ့ကျင့်ခန်းများ**: ဖွဲ့စည်းပုံ လမ်းညွှန်တွင် လက်တွေ့လေ့ကျင့်ခန်းများ ထည့်သွင်းခဲ့သည်:
  - လေ့ကျင့်ခန်း 1: environment မျိုးစုံ ဖွဲ့စည်းခြင်း (15 မိနစ်)
  - လေ့ကျင့်ခန်း 2: လျှို့ဝှက်အချက်အလက် စီမံခန့်ခွဲမှု လေ့ကျင့်ခြင်း (10 မိနစ်)
  - ရှင်းလင်းသော အောင်မြင်မှု သတ်မှတ်ချက်များနှင့် အတည်ပြုစစ်ဆေးရေး အဆင့်များ
- **✅ Deployment အတည်ပြုစစ်ဆေးခြင်း**: deployment လမ်းညွှန်တွင် အတည်ပြုစစ်ဆေးရေး အပိုင်းကို ထည့်သွင်းခဲ့သည်:
  - လုပ်ဆောင်မှုအခြေအနေ စစ်ဆေးရေး လုပ်ထုံးလုပ်နည်းများ
  - အောင်မြင်မှု သတ်မှတ်ချက် စစ်ဆေးရန်စာရင်း
  - deployment ကွန်မန်းအားလုံးအတွက် မျှော်မှန်းထားသော ရလဒ်များ
  - ပြဿနာဖြေရှင်းရေး အမြန်ကိုးကားချက်

#### မြှင့်တင်ချက်များ
- **examples/README.md**: A-grade အရည်အသွေးသို့ အပ်ဒိတ်လုပ်ခဲ့သည် (93%):
  - သက်ဆိုင်ရာ အပိုင်းအားလုံးတွင် azure-openai-chat ကို ထည့်သွင်းခဲ့သည်
  - စက်တွင်းဥပမာ အရေအတွက်ကို 3 မှ 4 သို့ အပ်ဒိတ်လုပ်ခဲ့သည်
  - AI Application Examples ဇယားတွင် ထည့်သွင်းခဲ့သည်
  - အလယ်အလတ်အဆင့် အသုံးပြုသူများအတွက် အမြန်စတင်ရန် လမ်းညွှန်တွင် ပေါင်းစည်းခဲ့သည်
  - Microsoft Foundry Templates အပိုင်းတွင် ထည့်သွင်းခဲ့သည်
  - နှိုင်းယှဉ်ဇယားနှင့် နည်းပညာရှာဖွေရေး အပိုင်းများကို အပ်ဒိတ်လုပ်ခဲ့သည်
- **စာရွက်စာတမ်းအရည်အသွေး**: B+ မှ ပိုမိုကောင်းမွန်လာပြီး (87%) → A- သို့ (92%) စာရွက်စာတမ်းဖိုင်တွဲတစ်ခုလုံးတွင် -
  - အရေးကြီးသော command ဥပမာများတွင် မျှော်မှန်းရလဒ်များ ထည့်သွင်းထားသည်
  - ဖွဲ့စည်းမှု ပြောင်းလဲမှုများအတွက် အတည်ပြုခြင်းအဆင့်များ ထည့်သွင်းထားသည်
  - လက်တွေ့လေ့ကျင့်ခန်းများဖြင့် လက်တွေ့သင်ယူမှုကို ပိုမိုကောင်းမွန်စေထားသည်

#### ပြောင်းလဲထားသည်
- **သင်ယူမှု အဆင့်ဆင့်တိုးတက်မှု**: အလယ်အလတ်အဆင့် သင်ယူသူများအတွက် AI ဥပမာများကို ပိုမိုကောင်းမွန်စွာ ပေါင်းစပ်ထားသည်
- **စာရွက်စာတမ်း ဖွဲ့စည်းပုံ**: ရလဒ်များ ရှင်းလင်းသော လက်တွေ့လုပ်ဆောင်နိုင်သည့် လေ့ကျင့်ခန်းများ ပိုမိုပါဝင်သည်
- **အတည်ပြုခြင်း လုပ်ငန်းစဉ်**: အဓိကလုပ်ငန်းစဉ်များတွင် အောင်မြင်မှုစံနှုန်းများကို ရှင်းလင်းစွာ ထည့်သွင်းထားသည်

#### ပိုမိုကောင်းမွန်လာသည်
- **ဆော့ဖ်ဝဲရေးသားသူ အတွေ့အကြုံ**: Microsoft Foundry Models ကို ဖြန့်ချိရန် ယခု ၃၅-၄၅ မိနစ် ကြာသည် (ရှုပ်ထွေးသော အခြားနည်းလမ်းများတွင် ၆၀-၉၀ မိနစ် ကြာသည်နှင့် နှိုင်းယှဉ်လျှင်)
- **ကုန်ကျစရိတ် ပွင့်လင်းမြင်သာမှု**: ကုန်ကျစရိတ် ခန့်မှန်းချက်များ ရှင်းလင်းသည် ($50-200/လ) Microsoft Foundry Models ဥပမာအတွက်
- **သင်ယူမှု လမ်းကြောင်း**: AI ဆော့ဖ်ဝဲရေးသားသူများအတွက် azure-openai-chat ဖြင့် စတင်နိုင်သည့်နေရာ ရှင်းလင်းသည်
- **စာရွက်စာတမ်း စံနှုန်းများ**: မျှော်မှန်းရလဒ်များနှင့် အတည်ပြုခြင်းအဆင့်များ တစ်သမတ်တည်းဖြစ်သည်

#### အတည်ပြုပြီး
- ✅ Microsoft Foundry Models ဥပမာသည် အပြည့်အဝ လုပ်ဆောင်နိုင်သည် - `azd up`
- ✅ အကောင်အထည်ဖော်မှုဖိုင် ၁၁ ဖိုင်လုံး၏ syntax မှန်ကန်သည်
- ✅ README ညွှန်ကြားချက်များသည် အမှန်တကယ် ဖြန့်ချိမှုအတွေ့အကြုံနှင့် ကိုက်ညီသည်
- ✅ စာရွက်စာတမ်းလင့်ခ်များကို နေရာ ၈ ခုထက်မနည်းတွင် အပ်ဒိတ်လုပ်ထားသည်
- ✅ ဥပမာများစာရင်းတွင် ဒေသတွင်း ဥပမာ ၄ ခုကို မှန်ကန်စွာ ဖော်ပြထားသည်
- ✅ ဇယားများအတွင်း ထပ်နေသော ပြင်ပလင့်ခ်များ မရှိပါ
- ✅ လမ်းညွှန်ချက်ကိုးကားချက်များ အားလုံး မှန်ကန်သည်

#### နည်းပညာဆိုင်ရာ အကောင်အထည်ဖော်မှု
- **Microsoft Foundry Models ဗိသုကာ**: gpt-4.1 + Key Vault + Container Apps ပုံစံ
- **လုံခြုံရေး**: Managed Identity အတွက် အသင့်ဖြစ်ပြီး လျှို့ဝှက်ချက်များကို Key Vault တွင် သိမ်းဆည်းသည်
- **စောင့်ကြည့်ခြင်း**: Application Insights ပေါင်းစည်းမှု
- **ကုန်ကျစရိတ် စီမံခန့်ခွဲမှု**: တိုကင်အသုံးပြုမှုကို ခြေရာခံခြင်းနှင့် အသုံးပြုမှုကို အကောင်းဆုံးဖြစ်အောင် ပြုလုပ်ခြင်း
- **ဖြန့်ချိခြင်း**: တစ်ခုတည်းသော `azd up` တပ်ဆင်မှု အပြည့်အစုံအတွက် command

### [v3.6.0] - 2025-11-19

#### အဓိကအပ်ဒိတ် - Container App ဖြန့်ချိမှု ဥပမာများ
**ဤဗားရှင်းတွင် Azure Developer CLI ကို အသုံးပြု၍ ထုတ်လုပ်ရေးအတွက် အသင့်ဖြစ်သော container application ဖြန့်ချိမှု ဥပမာများကို အပြည့်အစုံ မိတ်ဆက်ထားသည် (AZD)ဖြင့်၊ စာရွက်စာတမ်းအပြည့်အစုံနှင့် သင်ယူမှုလမ်းကြောင်းအတွင်း ပေါင်းစည်းမှုတို့ ပါဝင်သည်.**

#### ထည့်သွင်းထားသည်
- **🚀 Container App ဥပမာများ**: ဒေသတွင်း ဥပမာအသစ်များ - `examples/container-app/`:
  - [အဓိကလမ်းညွှန်](examples/container-app/README.md)- container ဖြင့် ဖြန့်ချိမှုများ၊ အမြန်စတင်ခြင်း၊ ထုတ်လုပ်ရေးနှင့် အဆင့်မြင့်ပုံစံများအတွက် အပြည့်အစုံ ခြုံငုံသုံးသပ်ချက်
  - [ရိုးရှင်းသော Flask API](../../examples/container-app/simple-flask-api)scale-to-zero၊ health probe များ၊ စောင့်ကြည့်ခြင်းနှင့် ပြဿနာဖြေရှင်းခြင်း ပါဝင်သည့် စတင်လေ့လာသူများအတွက် REST API
  - [Microservices ဗိသုကာ](../../examples/container-app/microservices)ဝန်ဆောင်မှုများစွာ ပါဝင်သော ထုတ်လုပ်ရေးအတွက် အသင့်ဖြစ်သည့် ဖြန့်ချိမှု (API Gateway၊ Product၊ Order၊ User၊ Notification)အပြိုင်မဟုတ်သော စာတိုပေးပို့မှု၊ Service Bus၊ Cosmos DB၊ Azure SQL၊ ဖြန့်ဝေထားသော ခြေရာခံမှု၊ blue-green/canary ဖြန့်ချိမှု
- **အကောင်းဆုံး လုပ်ထုံးလုပ်နည်းများ**: လုံခြုံရေး၊ စောင့်ကြည့်ခြင်း၊ ကုန်ကျစရိတ် အကောင်းဆုံးဖြစ်အောင် ပြုလုပ်ခြင်းနှင့် CI/container workload များအတွက် CD လမ်းညွှန်ချက်
- **ကုဒ်နမူနာများ**: အပြည့်အစုံ `azure.yaml`၊ Bicep template များနှင့် ဘာသာစကားမျိုးစုံဖြင့် အကောင်အထည်ဖော်ထားသော ဝန်ဆောင်မှုများ (Python၊ Node.js၊ C#၊ Go)
- **စမ်းသပ်ခြင်းနှင့် ပြဿနာဖြေရှင်းခြင်း**: အစမှအဆုံး စမ်းသပ်မှုအခြေအနေများ၊ စောင့်ကြည့်မှု command များနှင့် ပြဿနာဖြေရှင်းရန် လမ်းညွှန်ချက်

#### ပြောင်းလဲထားသည်
- **README.md**: "Local Examples - Container Applications" အောက်တွင် container app ဥပမာအသစ်များကို ဖော်ပြပြီး လင့်ခ်ချိတ်ထားသည်
- **ဥပမာများ/README.md**: container app ဥပမာများကို ထင်ရှားစေရန်၊ နှိုင်းယှဉ်ဇယားတွင် အချက်များထည့်ရန်နှင့် နည်းပညာဆိုင်ရာ/ဗိသုကာကိုးကားချက်များကို အပ်ဒိတ်လုပ်ရန် ပြင်ဆင်ထားသည်
- **သင်ရိုးညွှန်းတမ်းနှင့် လေ့လာမှုလမ်းညွှန်**: သက်ဆိုင်ရာ အခန်းများတွင် container app ဥပမာအသစ်များနှင့် ဖြန့်ချိမှုပုံစံများကို ကိုးကားထားသည်

#### အတည်ပြုပြီး
- ✅ ဥပမာအသစ်အားလုံးကို ဖြန့်ချိနိုင်ပြီး `azd up` အကောင်းဆုံး လုပ်ထုံးလုပ်နည်းများကို လိုက်နာထားသည်
- ✅ စာရွက်စာတမ်းအချင်းချင်း ချိတ်ဆက်ထားသော လင့်ခ်များနှင့် လမ်းညွှန်မှုများကို အပ်ဒိတ်လုပ်ထားသည်
- ✅ ဥပမာများတွင် စတင်လေ့လာသူမှ အဆင့်မြင့်အထိ၊ ထုတ်လုပ်ရေးသုံး microservices များအပါအဝင် အခြေအနေများ ပါဝင်သည်

#### မှတ်စုများ
- **အကျုံးဝင်မှု**: အင်္ဂလိပ်စာရွက်စာတမ်းများနှင့် ဥပမာများသာ
- **နောက်တစ်ဆင့်များ**: အနာဂတ်ဗားရှင်းများတွင် အဆင့်မြင့် container ပုံစံများနှင့် CI/CD အလိုအလျောက်လုပ်ဆောင်မှုကို ထပ်မံထည့်သွင်းမည်

### [v3.5.0] - 2025-11-19

#### ထုတ်ကုန်အမည် ပြန်လည်သတ်မှတ်ခြင်း - Microsoft Foundry
**ဤဗားရှင်းတွင် Microsoft ၏ တရားဝင်အမည်ပြောင်းလဲမှုကို ထင်ဟပ်စေရန် အင်္ဂလိပ်စာရွက်စာတမ်းအားလုံးတွင် ထုတ်ကုန်အမည်ကို "Microsoft Foundry" မှ "Microsoft Foundry" သို့ အပြည့်အစုံ ပြောင်းလဲထားသည်.**

#### ပြောင်းလဲထားသည်
- **🔄 ထုတ်ကုန်အမည် အပ်ဒိတ်**: "Microsoft Foundry" မှ "Microsoft Foundry" သို့ အမည်ပြောင်းလဲမှု အပြည့်အစုံ
  - အင်္ဂလိပ်စာရွက်စာတမ်းတစ်ခုလုံးရှိ ကိုးကားချက်အားလုံးကို အပ်ဒိတ်လုပ်ထားသည် - `docs/` ဖိုင်တွဲ
  - ဖိုင်တွဲအမည် ပြောင်းထားသည် - `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - ဖိုင်အမည် ပြောင်းထားသည် - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - စာရွက်စာတမ်းဖိုင် ၇ ဖိုင်တွင် အကြောင်းအရာကိုးကားချက် စုစုပေါင်း ၂၃ ခုကို အပ်ဒိတ်လုပ်ထားသည်

- **📁 ဖိုင်တွဲ ဖွဲ့စည်းပုံ ပြောင်းလဲမှုများ**:
  - `docs/ai-foundry/` သို့ အမည်ပြောင်းထားသည် `docs/microsoft-foundry/`
  - ဖိုင်တွဲဖွဲ့စည်းပုံအသစ်နှင့် ကိုက်ညီစေရန် အပြန်အလှန်ကိုးကားချက်များအားလုံးကို အပ်ဒိတ်လုပ်ထားသည်
  - စာရွက်စာတမ်းအားလုံးရှိ လမ်းညွှန်လင့်ခ်များကို အတည်ပြုပြီးဖြစ်သည်

- **📄 ဖိုင်အမည် ပြောင်းလဲမှုများ**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - ဖိုင်အမည်အသစ်ကို ရည်ညွှန်းစေရန် အတွင်းလင့်ခ်များအားလုံးကို အပ်ဒိတ်လုပ်ထားသည်

#### အပ်ဒိတ်လုပ်ထားသော ဖိုင်များ
- **အခန်းဆိုင်ရာ စာရွက်စာတမ်းများ** (ဖိုင် ၇ ဖိုင်):
  - `docs/microsoft-foundry/ai-model-deployment.md` - လမ်းညွှန်လင့်ခ် ၃ ခုကို အပ်ဒိတ်လုပ်ထားသည်
  - `docs/microsoft-foundry/ai-workshop-lab.md` - ထုတ်ကုန်အမည်ကိုးကားချက် ၄ ခုကို အပ်ဒိတ်လုပ်ထားသည်
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - ယခင်ကတည်းက Microsoft Foundry ဟု သုံးထားသည် (ယခင်အပ်ဒိတ်များမှ)
  - `docs/microsoft-foundry/production-ai-practices.md` - ကိုးကားချက် ၃ ခုကို အပ်ဒိတ်လုပ်ထားသည် (ခြုံငုံသုံးသပ်ချက်၊ အသိုင်းအဝိုင်း၏ တုံ့ပြန်ချက်၊ စာရွက်စာတမ်းများ)
  - `docs/getting-started/azd-basics.md` - အပြန်အလှန်ကိုးကားသည့် လင့်ခ် ၄ ခုကို အပ်ဒိတ်လုပ်ထားသည်
  - `docs/getting-started/first-project.md` - အခန်းလမ်းညွှန်လင့်ခ် ၂ ခုကို အပ်ဒိတ်လုပ်ထားသည်
  - `docs/getting-started/installation.md` - နောက်အခန်းသို့သွားသော လင့်ခ် ၂ ခုကို အပ်ဒိတ်လုပ်ထားသည်
  - `docs/troubleshooting/ai-troubleshooting.md` - ကိုးကားချက် ၃ ခုကို အပ်ဒိတ်လုပ်ထားသည် (လမ်းညွှန်မှု၊ Discord အသိုင်းအဝိုင်း)
  - `docs/troubleshooting/common-issues.md` - လမ်းညွှန်လင့်ခ် ၁ ခုကို အပ်ဒိတ်လုပ်ထားသည်
  - `docs/troubleshooting/debugging.md` - လမ်းညွှန်လင့်ခ် ၁ ခုကို အပ်ဒိတ်လုပ်ထားသည်

- **သင်တန်း ဖွဲ့စည်းပုံဖိုင်များ** (ဖိုင် ၂ ဖိုင်):
  - `README.md` - ကိုးကားချက် ၁၇ ခုကို အပ်ဒိတ်လုပ်ထားသည် (သင်တန်းခြုံငုံသုံးသပ်ချက်၊ အခန်းခေါင်းစဉ်များ၊ နမူနာပုံစံအပိုင်း၊ အသိုင်းအဝိုင်းဆိုင်ရာ အမြင်များ)
  - `course-outline.md` - ကိုးကားချက် ၁၄ ခုကို အပ်ဒိတ်လုပ်ထားသည် (ခြုံငုံသုံးသပ်ချက်၊ သင်ယူမှုရည်မှန်းချက်များ၊ သင်ခန်းစာအရင်းအမြစ်များ)

#### အတည်ပြုပြီး
- ✅ အင်္ဂလိပ်စာရွက်စာတမ်းများတွင် "ai-foundry" ဖိုင်တွဲလမ်းကြောင်းကို ကိုးကားထားမှု မကျန်တော့ပါ
- ✅ အင်္ဂလိပ်စာရွက်စာတမ်းများတွင် "Microsoft Foundry" ထုတ်ကုန်အမည်ကို ကိုးကားထားမှု မကျန်တော့ပါ
- ✅ ဖိုင်တွဲဖွဲ့စည်းပုံအသစ်ဖြင့် လမ်းညွှန်လင့်ခ်အားလုံး အလုပ်လုပ်သည်
- ✅ ဖိုင်နှင့် ဖိုင်တွဲအမည်များကို အောင်မြင်စွာ ပြောင်းလဲပြီးဖြစ်သည်
- ✅ အခန်းများအကြား အပြန်အလှန်ကိုးကားချက်များကို အတည်ပြုပြီးဖြစ်သည်

#### မှတ်စုများ
- **အကျုံးဝင်မှု**: အင်္ဂလိပ်စာရွက်စာတမ်းများတွင်သာ ပြောင်းလဲမှုများ ပြုလုပ်ထားသည် - `docs/` ဖိုင်တွဲ
- **ဘာသာပြန်များ**: ဘာသာပြန်ဖိုင်တွဲများ (`translations/`) ဤဗားရှင်းတွင် အပ်ဒိတ်မလုပ်ထားပါ
- **အလုပ်ရုံ**: အလုပ်ရုံသင်ထောက်ကူပစ္စည်းများ (`workshop/`) ဤဗားရှင်းတွင် အပ်ဒိတ်မလုပ်ထားပါ
- **ဥပမာများ**: ဥပမာဖိုင်များတွင် အမည်ဟောင်းကို ကိုးကားနေဆဲ ဖြစ်နိုင်သည် (အနာဂတ်အပ်ဒိတ်တွင် ဖြေရှင်းမည်)
- **ပြင်ပလင့်ခ်များ**: ပြင်ပ URL များနှင့် GitHub repository ကိုးကားချက်များကို မပြောင်းလဲထားပါ

#### ပံ့ပိုးသူများအတွက် ပြောင်းရွှေ့မှုလမ်းညွှန်
သင့်တွင် အဟောင်းဖွဲ့စည်းပုံကို ကိုးကားထားသော ဒေသတွင်း branch များ သို့မဟုတ် စာရွက်စာတမ်းများရှိပါက -
1. ဖိုင်တွဲကိုးကားချက်များကို အပ်ဒိတ်လုပ်ပါ - `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. ဖိုင်ကိုးကားချက်များကို အပ်ဒိတ်လုပ်ပါ - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. ထုတ်ကုန်အမည်ကို အစားထိုးပါ - "Microsoft Foundry" → "Microsoft Foundry"
4. အတွင်းစာရွက်စာတမ်းလင့်ခ်များ အားလုံး ဆက်လက်အလုပ်လုပ်ကြောင်း အတည်ပြုပါ

---

### [v3.4.0] - 2025-10-24

#### အခြေခံအဆောက်အအုံ အကြိုကြည့်ရှုမှုနှင့် အတည်ပြုခြင်းဆိုင်ရာ တိုးတက်မှုများ
**ဤဗားရှင်းတွင် Azure Developer CLI ၏ အကြိုကြည့်ရှုမှုအင်္ဂါရပ်အသစ်အတွက် အပြည့်အစုံ ပံ့ပိုးမှုကို မိတ်ဆက်ထားပြီး အလုပ်ရုံအသုံးပြုသူအတွေ့အကြုံကို ပိုမိုကောင်းမွန်စေသည်.**

#### ထည့်သွင်းထားသည်
- **🧪 azd provision --preview အင်္ဂါရပ်ဆိုင်ရာ စာရွက်စာတမ်း**: အခြေခံအဆောက်အအုံကို အကြိုကြည့်ရှုနိုင်သည့် စွမ်းရည်အသစ်အကြောင်း အပြည့်အစုံ ဖော်ပြချက်
  - အမြန်ကိုးကားစာရွက်တွင် command ကိုးကားချက်နှင့် အသုံးပြုပုံဥပမာများ
  - အသုံးပြုမှုအခြေအနေများနှင့် အကျိုးကျေးဇူးများပါဝင်သော provisioning လမ်းညွှန်တွင် အသေးစိတ်ပေါင်းစည်းမှု
  - ပိုမိုလုံခြုံသော ဖြန့်ချိမှုအတည်ပြုခြင်းအတွက် မစတင်မီစစ်ဆေးမှုနှင့် ပေါင်းစည်းထားသည်
  - ဘေးကင်းရေးကို ဦးစားပေးသည့် ဖြန့်ချိမှုလုပ်ထုံးလုပ်နည်းများဖြင့် စတင်လမ်းညွှန်ကို အပ်ဒိတ်လုပ်ထားသည်
- **🚧 အလုပ်ရုံအခြေအနေပြ ဘန်နာ**: အလုပ်ရုံ ဖွံ့ဖြိုးတိုးတက်နေဆဲဖြစ်ကြောင်း ဖော်ပြသည့် ပရော်ဖက်ရှင်နယ် HTML ဘန်နာ
  - အသုံးပြုသူများထံ ရှင်းလင်းစွာ အသိပေးနိုင်ရန် ဆောက်လုပ်ရေးအညွှန်းများပါသော gradient ဒီဇိုင်း
  - ပွင့်လင်းမြင်သာမှုအတွက် နောက်ဆုံးအပ်ဒိတ်လုပ်သည့် အချိန်တံဆိပ်
  - စက်အမျိုးအစားအားလုံးနှင့် ကိုက်ညီသည့် မိုဘိုင်းတုံ့ပြန်မှုဒီဇိုင်း

#### ပိုမိုကောင်းမွန်လာသည်
- **အခြေခံအဆောက်အအုံ လုံခြုံရေး**: ဖြန့်ချိမှုစာရွက်စာတမ်းတစ်လျှောက် အကြိုကြည့်ရှုမှုလုပ်ဆောင်ချက်ကို ပေါင်းစည်းထားသည်
- **ဖြန့်ချိမှုမတိုင်မီ အတည်ပြုခြင်း**: အလိုအလျောက် script များတွင် အခြေခံအဆောက်အအုံ အကြိုကြည့်ရှုစမ်းသပ်မှု ပါဝင်လာပြီ
- **ဆော့ဖ်ဝဲရေးသားသူ လုပ်ငန်းစဉ်**: အကောင်းဆုံးလုပ်ထုံးလုပ်နည်းအဖြစ် အကြိုကြည့်ရှုမှုပါဝင်စေရန် command အစီအစဉ်များကို အပ်ဒိတ်လုပ်ထားသည်
- **အလုပ်ရုံ အတွေ့အကြုံ**: အကြောင်းအရာ ဖွံ့ဖြိုးတိုးတက်မှုအခြေအနေနှင့်ပတ်သက်၍ အသုံးပြုသူများ မျှော်လင့်နိုင်သည့်အချက်များကို ရှင်းလင်းထားသည်

#### ပြောင်းလဲထားသည်
- **ဖြန့်ချိမှု အကောင်းဆုံးလုပ်ထုံးလုပ်နည်းများ**: အကြိုကြည့်ရှုမှုကို ဦးစားပေးသည့် လုပ်ငန်းစဉ်ကို ယခု အကြံပြုထားသည်
- **စာရွက်စာတမ်း လုပ်ငန်းစဉ်**: သင်ယူမှုလုပ်ငန်းစဉ်တွင် အခြေခံအဆောက်အအုံ အတည်ပြုခြင်းကို ပိုစောစီးစွာ ထည့်သွင်းထားသည်
- **အလုပ်ရုံ တင်ဆက်မှု**: ဖွံ့ဖြိုးတိုးတက်မှု အချိန်ဇယားကို ရှင်းလင်းစွာဖော်ပြသည့် ပရော်ဖက်ရှင်နယ် အခြေအနေအသိပေးမှု

#### ပိုမိုကောင်းမွန်လာသည်
- **ဘေးကင်းရေးကို ဦးစားပေးသည့် ချဉ်းကပ်မှု**: ဖြန့်ချိမှုမလုပ်မီ အခြေခံအဆောက်အအုံ ပြောင်းလဲမှုများကို ယခု အတည်ပြုနိုင်ပြီ
- **အဖွဲ့ ပူးပေါင်းဆောင်ရွက်မှု**: အကြိုကြည့်ရှုမှုရလဒ်များကို ပြန်လည်သုံးသပ်ခြင်းနှင့် အတည်ပြုခြင်းအတွက် မျှဝေနိုင်သည်
- **ကုန်ကျစရိတ် သတိပြုမှု**: အရင်းအမြစ်များ provision မလုပ်မီ ၎င်းတို့၏ ကုန်ကျစရိတ်ကို ပိုမိုနားလည်နိုင်သည်
- **အန္တရာယ် လျှော့ချခြင်း**: ကြိုတင်အတည်ပြုခြင်းဖြင့် ဖြန့်ချိမှု မအောင်မြင်မှုများကို လျှော့ချနိုင်သည်

#### နည်းပညာဆိုင်ရာ အကောင်အထည်ဖော်မှု
- **စာရွက်စာတမ်းများစွာတွင် ပေါင်းစည်းမှု**: အရေးကြီးသော ဖိုင် ၄ ဖိုင်တွင် အကြိုကြည့်ရှုမှုအင်္ဂါရပ်ကို မှတ်တမ်းတင်ထားသည်
- **Command ပုံစံများ**: စာရွက်စာတမ်းတစ်လျှောက် syntax နှင့် ဥပမာများ တစ်သမတ်တည်းဖြစ်သည်
- **အကောင်းဆုံးလုပ်ထုံးလုပ်နည်းများ ပေါင်းစည်းမှု**: အတည်ပြုခြင်းလုပ်ငန်းစဉ်များနှင့် script များတွင် အကြိုကြည့်ရှုမှု ပါဝင်သည်
- **အမြင်ဆိုင်ရာ အညွှန်းများ**: အလွယ်တကူ သိရှိနိုင်ရန် အင်္ဂါရပ်အသစ်များကို ရှင်းလင်းစွာ မှတ်သားထားသည်

#### အလုပ်ရုံ အခြေခံအဆောက်အအုံ
- **အခြေအနေ အသိပေးမှု**: gradient ပုံစံဒီဇိုင်းပါသော ပရော်ဖက်ရှင်နယ် HTML ဘန်နာ
- **အသုံးပြုသူ အတွေ့အကြုံ**: ဖွံ့ဖြိုးတိုးတက်မှုအခြေအနေကို ရှင်းလင်းစွာ ဖော်ပြခြင်းဖြင့် ရှုပ်ထွေးမှုကို ကာကွယ်သည်
- **ပရော်ဖက်ရှင်နယ် တင်ဆက်မှု**: မျှော်လင့်ချက်များကို ရှင်းလင်းစေပြီး repository ၏ ယုံကြည်စိတ်ချရမှုကို ထိန်းသိမ်းသည်
- **အချိန်ဇယား ပွင့်လင်းမြင်သာမှု**: တာဝန်ခံမှုအတွက် ၂၀၂၅ အောက်တိုဘာ နောက်ဆုံးအပ်ဒိတ်လုပ်သည့် အချိန်တံဆိပ်

### [v3.3.0] - 2025-09-24

#### အလုပ်ရုံသင်ထောက်ကူပစ္စည်းများနှင့် အပြန်အလှန်တုံ့ပြန် သင်ယူမှုအတွေ့အကြုံ ပိုမိုကောင်းမွန်လာခြင်း
**ဤဗားရှင်းတွင် browser အခြေပြု အပြန်အလှန်လမ်းညွှန်များနှင့် စနစ်တကျဖွဲ့စည်းထားသော သင်ယူမှုလမ်းကြောင်းများပါဝင်သည့် အလုပ်ရုံသင်ထောက်ကူပစ္စည်းများကို အပြည့်အစုံ မိတ်ဆက်ထားသည်.**

#### ထည့်သွင်းထားသည်
- **🎥 အပြန်အလှန်တုံ့ပြန်နိုင်သော အလုပ်ရုံလမ်းညွှန်**: MkDocs အကြိုကြည့်ရှုနိုင်သည့် browser အခြေပြု အလုပ်ရုံအတွေ့အကြုံ
- **📝 စနစ်တကျဖွဲ့စည်းထားသော အလုပ်ရုံညွှန်ကြားချက်များ**: ရှာဖွေတွေ့ရှိခြင်းမှ စိတ်ကြိုက်ပြင်ဆင်ခြင်းအထိ အဆင့် ၇ ဆင့်ပါ လမ်းညွှန်သင်ယူမှုလမ်းကြောင်း
  - 0-မိတ်ဆက်: အလုပ်ရုံခြုံငုံသုံးသပ်ချက်နှင့် စနစ်တပ်ဆင်ခြင်း
  - 1-AI-Template-ရွေးချယ်ခြင်း: Template ရှာဖွေခြင်းနှင့် ရွေးချယ်ခြင်းလုပ်ငန်းစဉ်
  - 2-AI-Template-အတည်ပြုခြင်း: ဖြန့်ချိခြင်းနှင့် အတည်ပြုခြင်းလုပ်ထုံးလုပ်နည်းများ
  - 3-AI-Template-ခွဲခြမ်းလေ့လာခြင်း: Template ဗိသုကာကို နားလည်ခြင်း
  - 4-AI-Template-ဖွဲ့စည်းခြင်း: ဖွဲ့စည်းမှုနှင့် စိတ်ကြိုက်ပြင်ဆင်ခြင်း
  - 5-AI-Template-စိတ်ကြိုက်ပြင်ဆင်ခြင်း: အဆင့်မြင့်ပြင်ဆင်မှုများနှင့် ထပ်မံလုပ်ဆောင်မှုများ
  - 6-အခြေခံအဆောက်အအုံ-ဖယ်ရှားခြင်း: ရှင်းလင်းခြင်းနှင့် အရင်းအမြစ်စီမံခန့်ခွဲမှု
  - 7-နိဂုံးချုပ်: အနှစ်ချုပ်နှင့် နောက်တစ်ဆင့်များ
- **🛠️ အလုပ်ရုံ ကိရိယာများ**: သင်ယူမှုအတွေ့အကြုံ ပိုမိုကောင်းမွန်စေရန် Material theme ဖြင့် MkDocs ဖွဲ့စည်းမှု
- **🎯 လက်တွေ့လုပ်ဆောင်ရင်း သင်ယူမှုလမ်းကြောင်း**: အဆင့် ၃ ဆင့်ပါ နည်းလမ်း (ရှာဖွေခြင်း → ဖြန့်ချိခြင်း → စိတ်ကြိုက်ပြင်ဆင်ခြင်း)
- **📱 GitHub Codespaces ပေါင်းစည်းမှု**: ဖွံ့ဖြိုးရေးပတ်ဝန်းကျင်ကို အလွယ်တကူ စနစ်တကျတပ်ဆင်နိုင်သည်

#### ပိုမိုကောင်းမွန်လာသည်
- **AI အလုပ်ရုံ စမ်းသပ်ခန်း**: ၂-၃ နာရီကြာ စနစ်တကျသင်ယူမှုအတွေ့အကြုံ အပြည့်အစုံဖြင့် တိုးချဲ့ထားသည်
- **အလုပ်ရုံ စာရွက်စာတမ်းများ**: လမ်းညွှန်မှုနှင့် အမြင်အာရုံအထောက်အကူများပါဝင်သည့် ပရော်ဖက်ရှင်နယ် တင်ဆက်မှု
- **သင်ယူမှု အဆင့်ဆင့်တိုးတက်မှု**: Template ရွေးချယ်ခြင်းမှ ထုတ်လုပ်ရေးသို့ ဖြန့်ချိခြင်းအထိ အဆင့်ဆင့်ရှင်းလင်းသော လမ်းညွှန်မှု
- **ဆော့ဖ်ဝဲရေးသားသူ အတွေ့အကြုံ**: ဖွံ့ဖြိုးရေးလုပ်ငန်းစဉ်များကို ချောမွေ့စေရန် ပေါင်းစည်းထားသော ကိရိယာများ

#### ပိုမိုကောင်းမွန်လာသည်
- **အသုံးပြုရလွယ်ကူမှု**: ရှာဖွေခြင်း၊ ကူးယူခြင်းနှင့် အပြင်အဆင်ပြောင်းခြင်း လုပ်ဆောင်ချက်ပါသော browser အခြေပြု မျက်နှာပြင်
- **ကိုယ်ပိုင်အရှိန်ဖြင့် သင်ယူခြင်း**: မတူညီသော သင်ယူမှုအမြန်နှုန်းများကို လိုက်လျောညီထွေဖြစ်စေသော အလုပ်ရုံဖွဲ့စည်းပုံ
- **လက်တွေ့အသုံးချမှု**: လက်တွေ့ကမ္ဘာရှိ AI template ဖြန့်ချိမှုအခြေအနေများ
- **အသိုင်းအဝိုင်းနှင့် ပေါင်းစည်းမှု**: အလုပ်ရုံပံ့ပိုးမှုနှင့် ပူးပေါင်းဆောင်ရွက်မှုအတွက် Discord ပေါင်းစည်းမှု

#### အလုပ်ရုံ အင်္ဂါရပ်များ
- **ထည့်သွင်းထားသော ရှာဖွေမှု**: သော့ချက်စာလုံးနှင့် သင်ခန်းစာများကို လျင်မြန်စွာ ရှာဖွေခြင်း
- **ကုဒ်အပိုင်းများကို ကူးယူခြင်း**: ကုဒ်ဥပမာအားလုံးအတွက် မောက်စ်တင်၍ ကူးယူနိုင်သည့် လုပ်ဆောင်ချက်
- **အပြင်အဆင် ပြောင်းရန်**: အမှောင်/မတူညီသော နှစ်သက်မှုများအတွက် အလင်းရောင်အပြင်အဆင် ပံ့ပိုးမှု
- **အမြင်ဆိုင်ရာ ပစ္စည်းများ**: နားလည်မှု ပိုမိုကောင်းမွန်စေရန် ဖန်သားပြင်ဓာတ်ပုံများနှင့် ပုံကြမ်းများ
- **အကူအညီ ပေါင်းစည်းမှု**: အသိုင်းအဝိုင်းအကူအညီအတွက် Discord သို့ တိုက်ရိုက်ဝင်ရောက်နိုင်သည်

### [v3.2.0] - 2025-09-17

#### လမ်းညွှန်မှုကို အကြီးစားပြန်လည်ဖွဲ့စည်းခြင်းနှင့် အခန်းအခြေပြု သင်ယူမှုစနစ်
**ဤဗားရှင်းတွင် repository တစ်ခုလုံးတစ်လျှောက် ပိုမိုကောင်းမွန်သော လမ်းညွှန်မှုနှင့်အတူ အခန်းအခြေပြု သင်ယူမှုဖွဲ့စည်းပုံ အပြည့်အစုံကို မိတ်ဆက်ထားသည်.**

#### ထည့်သွင်းထားသည်
- **📚 အခန်းအခြေပြု သင်ယူမှုစနစ်**: သင်တန်းတစ်ခုလုံးကို အဆင့်ဆင့်တိုးတက်သည့် သင်ယူမှုအခန်း ၈ ခန်းအဖြစ် ပြန်လည်ဖွဲ့စည်းထားသည်
  - အခန်း ၁: အခြေခံနှင့် အမြန်စတင်ခြင်း (⭐ - ၃၀-၄၅ မိနစ်)
  - အခန်း ၂: AI ကို ဦးစားပေးသည့် ဖွံ့ဖြိုးရေး (⭐⭐ - ၁-၂ နာရီ)
  - အခန်း ၃: ဖွဲ့စည်းမှုနှင့် အထောက်အထားစိစစ်ခြင်း (⭐⭐ - ၄၅-၆၀ မိနစ်)
  - အခန်း ၄: ကုဒ်ဖြင့် အခြေခံအဆောက်အအုံ တည်ဆောက်ခြင်းနှင့် ဖြန့်ချိခြင်း (⭐⭐⭐ - ၁-၁.၅ နာရီ)
  - အခန်း ၅: Agent များစွာပါဝင်သော AI ဖြေရှင်းချက်များ (⭐⭐⭐⭐ - ၂-၃ နာရီ)
  - အခန်း ၆: ဖြန့်ချိမှုမတိုင်မီ အတည်ပြုခြင်းနှင့် စီမံကိန်းရေးဆွဲခြင်း (⭐⭐ - ၁ နာရီ)
  - အခန်း ၇: ပြဿနာဖြေရှင်းခြင်းနှင့် အမှားရှာခြင်း (⭐⭐ - ၁-၁.၅ နာရီ)
  - အခန်း ၈: ထုတ်လုပ်ရေးနှင့် လုပ်ငန်းသုံးပုံစံများ (⭐⭐⭐⭐ - ၂-၃ နာရီ)
- **📚 ပြည့်စုံသော လမ်းညွှန်မှုစနစ်**: စာရွက်စာတမ်းအားလုံးတွင် တစ်သမတ်တည်းရှိသော လမ်းညွှန်ခေါင်းစီးနှင့် အောက်ခြေစာသားများ
- **🎯 တိုးတက်မှု ခြေရာခံခြင်း**: သင်တန်းပြီးဆုံးမှု စစ်ဆေးစာရင်းနှင့် သင်ယူမှုအတည်ပြုစနစ်
- **🗺️ သင်ယူမှုလမ်းကြောင်း လမ်းညွှန်မှု**: အတွေ့အကြုံအဆင့်နှင့် ရည်မှန်းချက်အမျိုးမျိုးအတွက် ရှင်းလင်းသော စတင်ရာနေရာများ
- **🔗 အပြန်အလှန်ကိုးကား လမ်းညွှန်မှု**: သက်ဆိုင်ရာအခန်းများနှင့် ကြိုတင်လိုအပ်ချက်များကို ရှင်းလင်းစွာ ချိတ်ဆက်ထားသည်

#### ပိုမိုကောင်းမွန်လာသည်
- **README ဖွဲ့စည်းပုံ**: အခန်းအခြေပြု စီစဉ်မှုပါဝင်သည့် စနစ်တကျသင်ယူရေးပလက်ဖောင်းအဖြစ် ပြောင်းလဲထားသည်
- **စာရွက်စာတမ်း လမ်းညွှန်မှု**: စာမျက်နှာတိုင်းတွင် အခန်းအခြေအနေနှင့် တိုးတက်သင်ယူရန် လမ်းညွှန်ချက် ပါဝင်သည်
- **Template များ စီစဉ်ခြင်း**: ဥပမာများနှင့် template များကို သင့်လျော်သော သင်ယူမှုအခန်းများနှင့် ချိတ်ဆက်ထားသည်
- **အရင်းအမြစ်များ ပေါင်းစည်းမှု**: အမြန်ကိုးကားစာရွက်များ၊ FAQ များနှင့် လေ့လာမှုလမ်းညွှန်များကို သက်ဆိုင်ရာအခန်းများနှင့် ချိတ်ဆက်ထားသည်
- **အလုပ်ရုံ ပေါင်းစည်းမှု**: လက်တွေ့စမ်းသပ်ခန်းများကို အခန်းအလိုက် သင်ယူမှုရည်မှန်းချက်များစွာနှင့် ချိတ်ဆက်ထားသည်

#### ပြောင်းလဲထားသည်
- **သင်ယူမှုတိုးတက်မှု**: တစ်ဆက်တည်းအစီအစဉ်ဖြင့်ရေးသားထားသောစာရွက်စာတမ်းများမှ လိုက်လျောညီထွေရှိသော အခန်းအခြေပြုသင်ယူမှုသို့ ပြောင်းလဲခဲ့သည်
- **ဖွဲ့စည်းမှုပုံစံနေရာချထားမှု**: ပိုမိုကောင်းမွန်သော သင်ယူမှုစီးဆင်းမှုအတွက် ဖွဲ့စည်းမှုပုံစံလမ်းညွှန်ကို အခန်း 3 အဖြစ် ပြောင်းရွှေ့ထားသည်
- **AI အကြောင်းအရာပေါင်းစပ်မှု**: သင်ယူမှုခရီးစဉ်တစ်လျှောက် AI ဆိုင်ရာအကြောင်းအရာများကို ပိုမိုကောင်းမွန်စွာ ပေါင်းစပ်ထားသည်
- **ထုတ်လုပ်ရေးဆိုင်ရာအကြောင်းအရာ**: လုပ်ငန်းသုံးသင်ယူသူများအတွက် အဆင့်မြင့်ပုံစံများကို အခန်း 8 တွင် စုစည်းထားသည်

#### ပိုမိုကောင်းမွန်လာသည်
- **အသုံးပြုသူအတွေ့အကြုံ**: ရှင်းလင်းသော လမ်းညွှန် breadcrumb များနှင့် အခန်းတိုးတက်မှုညွှန်ပြချက်များ
- **အသုံးပြုနိုင်မှု**: သင်ခန်းစာများကို ပိုမိုလွယ်ကူစွာ လေ့လာနိုင်ရန် တစ်သမတ်တည်းရှိသော လမ်းညွှန်ပုံစံများ
- **ပရော်ဖက်ရှင်နယ်တင်ပြမှု**: ပညာရေးနှင့် ကော်ပိုရိတ်သင်တန်းများအတွက် သင့်လျော်သော တက္ကသိုလ်ပုံစံသင်ရိုးဖွဲ့စည်းပုံ
- **သင်ယူမှုထိရောက်မှု**: ပိုမိုကောင်းမွန်သော စီစဉ်ဖွဲ့စည်းမှုကြောင့် သက်ဆိုင်ရာအကြောင်းအရာများကို ရှာဖွေရန်ကြာချိန် လျှော့ချနိုင်သည်

#### နည်းပညာဆိုင်ရာ အကောင်အထည်ဖော်မှု
- **လမ်းညွှန်ခေါင်းစီးများ**: စာရွက်စာတမ်းဖိုင် 40 ကျော်တစ်လျှောက် အခန်းလမ်းညွှန်မှုကို စံသတ်မှတ်ထားသည်
- **အောက်ခြေလမ်းညွှန်မှု**: တစ်သမတ်တည်းရှိသော တိုးတက်မှုလမ်းညွှန်ချက်နှင့် အခန်းပြီးမြောက်မှုညွှန်ပြချက်များ
- **အပြန်အလှန်လင့်ခ်ချိတ်ဆက်မှု**: ဆက်စပ်သဘောတရားများကို ချိတ်ဆက်ပေးသည့် ပြည့်စုံသော အတွင်းပိုင်းလင့်ခ်စနစ်
- **အခန်းမြေပုံချခြင်း**: နမူနာပုံစံများနှင့် ဥပမာများကို သင်ယူမှုရည်မှန်းချက်များနှင့် ရှင်းလင်းစွာ ချိတ်ဆက်ထားသည်

#### လေ့လာမှုလမ်းညွှန် အဆင့်မြှင့်တင်မှု
- **📚 ပြည့်စုံသောသင်ယူမှုရည်မှန်းချက်များ**: အခန်း 8 ခန်းစနစ်နှင့် ကိုက်ညီစေရန် လေ့လာမှုလမ်းညွှန်ကို ပြန်လည်ဖွဲ့စည်းထားသည်
- **🎯 အခန်းအခြေပြုအကဲဖြတ်မှု**: အခန်းတိုင်းတွင် သီးခြားသင်ယူမှုရည်မှန်းချက်များနှင့် လက်တွေ့လေ့ကျင့်ခန်းများ ပါဝင်သည်
- **📋 တိုးတက်မှုခြေရာခံခြင်း**: တိုင်းတာနိုင်သောရလဒ်များနှင့် ပြီးမြောက်မှုစစ်ဆေးစာရင်းများပါဝင်သည့် အပတ်စဉ်သင်ယူမှုအချိန်ဇယား
- **❓ အကဲဖြတ်မေးခွန်းများ**: ပရော်ဖက်ရှင်နယ်ရလဒ်များနှင့်အတူ အခန်းတစ်ခုစီအတွက် အသိပညာအတည်ပြုမေးခွန်းများ
- **🛠️ လက်တွေ့လေ့ကျင့်ခန်းများ**: လက်တွေ့အသုံးချလှုပ်ရှားမှုများ၊ အမှန်တကယ်အသုံးချတင်ပို့မှုအခြေအနေများနှင့် ပြဿနာဖြေရှင်းခြင်းတို့ပါဝင်သည်
- **📊 ကျွမ်းကျင်မှုတိုးတက်မှု**: အခြေခံသဘောတရားများမှ လုပ်ငန်းသုံးပုံစံများအထိ အသက်မွေးဝမ်းကျောင်းဖွံ့ဖြိုးမှုကို ဦးစားပေး၍ ရှင်းလင်းစွာ တိုးတက်လေ့လာနိုင်သည်
- **🎓 အသိအမှတ်ပြုလက်မှတ်မူဘောင်**: ပရော်ဖက်ရှင်နယ်ဖွံ့ဖြိုးမှုရလဒ်များနှင့် အသိုင်းအဝိုင်းအသိအမှတ်ပြုမှုစနစ်
- **⏱️ အချိန်ဇယားစီမံခန့်ခွဲမှု**: မှတ်တိုင်များကို အတည်ပြုနိုင်သည့် ဖွဲ့စည်းထားသော 10 ပတ်ကြာ သင်ယူမှုအစီအစဉ်

### [v3.1.0] - 2025-09-17

#### အဆင့်မြှင့်ထားသော Multi-Agent AI ဖြေရှင်းချက်များ
**ဤဗားရှင်းသည် agent အမည်ပေးခြင်းကို ပိုမိုကောင်းမွန်စေပြီး စာရွက်စာတမ်းများကို မြှင့်တင်ခြင်းဖြင့် multi-agent လက်လီရောင်းချမှုဖြေရှင်းချက်ကို ပိုမိုတိုးတက်စေသည်။**

#### ပြောင်းလဲထားသည်
- **Multi-Agent ဝေါဟာရအသုံးအနှုန်း**: ပိုမိုရှင်းလင်းစွာ နားလည်နိုင်ရန် လက်လီရောင်းချမှု multi-agent ဖြေရှင်းချက်တစ်လျှောက် "Cora agent" ကို "Customer agent" ဖြင့် အစားထိုးထားသည်
- **Agent ဗိသုကာ**: တစ်သမတ်တည်းရှိသော "Customer agent" အမည်ကို အသုံးပြုရန် စာရွက်စာတမ်းများ၊ ARM နမူနာပုံစံများနှင့် ကုဒ်ဥပမာအားလုံးကို အပ်ဒိတ်လုပ်ထားသည်
- **ဖွဲ့စည်းမှုပုံစံဥပမာများ**: အပ်ဒိတ်လုပ်ထားသော အမည်ပေးစည်းမျဉ်းများဖြင့် agent ဖွဲ့စည်းမှုပုံစံများကို ခေတ်မီအောင် ပြင်ဆင်ထားသည်
- **စာရွက်စာတမ်းတစ်သမတ်တည်းဖြစ်မှု**: ရည်ညွှန်းချက်အားလုံးတွင် ပရော်ဖက်ရှင်နယ်ဆန်ပြီး ဖော်ပြချက်ရှင်းလင်းသော agent အမည်များကို အသုံးပြုကြောင်း သေချာစေထားသည်

#### အဆင့်မြှင့်ထားသည်
- **ARM နမူနာပုံစံပက်ကေ့ချ်**: Customer agent ရည်ညွှန်းချက်များဖြင့် retail-multiagent-arm-template ကို အပ်ဒိတ်လုပ်ထားသည်
- **ဗိသုကာပုံကြမ်းများ**: အပ်ဒိတ်လုပ်ထားသော agent အမည်များဖြင့် Mermaid ပုံကြမ်းများကို ပြန်လည်ပြင်ဆင်ထားသည်
- **ကုဒ်ဥပမာများ**: Python class များနှင့် အကောင်အထည်ဖော်မှုဥပမာများတွင် ယခု CustomerAgent အမည်ကို အသုံးပြုထားသည်
- **ပတ်ဝန်းကျင်ကိန်းရှင်များ**: CUSTOMER_AGENT_NAME စည်းမျဉ်းများကို အသုံးပြုရန် တင်ပို့အသုံးချမှု script အားလုံးကို အပ်ဒိတ်လုပ်ထားသည်

#### ပိုမိုကောင်းမွန်လာသည်
- **Developer အတွေ့အကြုံ**: စာရွက်စာတမ်းများတွင် agent တာဝန်နှင့် အခန်းကဏ္ဍများ ပိုမိုရှင်းလင်းလာသည်
- **ထုတ်လုပ်ရေးအဆင်သင့်ဖြစ်မှု**: လုပ်ငန်းသုံးအမည်ပေးစည်းမျဉ်းများနှင့် ပိုမိုကိုက်ညီလာသည်
- **သင်ယူရေးပစ္စည်းများ**: ပညာရေးရည်ရွယ်ချက်များအတွက် ပိုမိုနားလည်လွယ်သော agent အမည်များ
- **နမူနာပုံစံအသုံးပြုနိုင်မှု**: agent လုပ်ဆောင်ချက်များနှင့် တင်ပို့အသုံးချမှုပုံစံများကို ပိုမိုလွယ်ကူစွာ နားလည်နိုင်အောင် ရိုးရှင်းစေထားသည်

#### နည်းပညာဆိုင်ရာအသေးစိတ်
- CustomerAgent ရည်ညွှန်းချက်များဖြင့် Mermaid ဗိသုကာပုံကြမ်းများကို အပ်ဒိတ်လုပ်ထားသည်
- Python ဥပမာများတွင် CoraAgent class အမည်များကို CustomerAgent ဖြင့် အစားထိုးထားသည်
- "customer" agent အမျိုးအစားကို အသုံးပြုရန် ARM နမူနာပုံစံ JSON ဖွဲ့စည်းမှုပုံစံများကို ပြင်ဆင်ထားသည်
- ပတ်ဝန်းကျင်ကိန်းရှင်များကို CORA_AGENT_* မှ CUSTOMER_AGENT_* ပုံစံများသို့ အပ်ဒိတ်လုပ်ထားသည်
- တင်ပို့အသုံးချမှုညွှန်ကြားချက်များနှင့် container ဖွဲ့စည်းမှုပုံစံအားလုံးကို ပြန်လည်ပြင်ဆင်ထားသည်

### [v3.0.0] - 2025-09-12

#### အဓိကပြောင်းလဲမှုများ - AI Developer ကို ဦးစားပေးခြင်းနှင့် Microsoft Foundry ပေါင်းစည်းခြင်း
**ဤဗားရှင်းသည် Microsoft Foundry ပေါင်းစည်းမှုပါဝင်သော AI ကို အဓိကထားသည့် ပြည့်စုံသောသင်ယူရေးရင်းမြစ်အဖြစ် repository ကို ပြောင်းလဲပေးသည်။**

#### ထည့်သွင်းထားသည်
- **🤖 AI ကိုဦးစားပေးသော သင်ယူမှုလမ်းကြောင်း**: AI developer များနှင့် အင်ဂျင်နီယာများကို ဦးစားပေးသည့် ပြည့်စုံသော ပြန်လည်ဖွဲ့စည်းမှု
- **Microsoft Foundry ပေါင်းစည်းမှုလမ်းညွှန်**: AZD ကို Microsoft Foundry ဝန်ဆောင်မှုများနှင့် ချိတ်ဆက်ရန် ပြည့်စုံသောစာရွက်စာတမ်းများ
- **AI မော်ဒယ်တင်ပို့အသုံးချမှုပုံစံများ**: မော်ဒယ်ရွေးချယ်ခြင်း၊ ဖွဲ့စည်းမှုပုံစံသတ်မှတ်ခြင်းနှင့် ထုတ်လုပ်ရေးတွင် တင်ပို့အသုံးချမှုမဟာဗျူဟာများကို ဖော်ပြသည့် အသေးစိတ်လမ်းညွှန်
- **AI အလုပ်ရုံသင်ခန်းစာ**: AI အက်ပ်လီကေးရှင်းများကို AZD ဖြင့် တင်ပို့အသုံးချနိုင်သော ဖြေရှင်းချက်များအဖြစ် ပြောင်းလဲရန် 2-3 နာရီကြာ လက်တွေ့လုပ်ဆောင်ရသော အလုပ်ရုံသင်ခန်းစာ
- **ထုတ်လုပ်ရေး AI အကောင်းဆုံးလုပ်ထုံးလုပ်နည်းများ**: AI workload များကို ချဲ့ထွင်ခြင်း၊ စောင့်ကြည့်ခြင်းနှင့် လုံခြုံစေခြင်းအတွက် လုပ်ငန်းသုံးအဆင်သင့်ပုံစံများ
- **AI သီးသန့်ပြဿနာဖြေရှင်းလမ်းညွှန်**: Microsoft Foundry Models၊ Cognitive Services နှင့် AI တင်ပို့အသုံးချမှုဆိုင်ရာ ပြဿနာများအတွက် ပြည့်စုံသော ပြဿနာဖြေရှင်းလမ်းညွှန်
- **AI နမူနာပုံစံပြခန်း**: ရှုပ်ထွေးမှုအဆင့်သတ်မှတ်ချက်များပါဝင်သော Microsoft Foundry နမူနာပုံစံများကို အထူးရွေးချယ်ထားသည့် စုစည်းမှု
- **အလုပ်ရုံသင်ခန်းစာပစ္စည်းများ**: လက်တွေ့လုပ်ဆောင်ရသော သင်ခန်းစာများနှင့် ကိုးကားပစ္စည်းများပါဝင်သည့် ပြည့်စုံသော အလုပ်ရုံသင်ခန်းစာဖွဲ့စည်းပုံ

#### အဆင့်မြှင့်ထားသည်
- **README ဖွဲ့စည်းပုံ**: Microsoft Foundry Discord မှ ရရှိသော အသိုင်းအဝိုင်းစိတ်ဝင်စားမှုဒေတာ 45% ကို ထည့်သွင်းထားပြီး AI developer များကို ဦးတည်ထားသည်
- **သင်ယူမှုလမ်းကြောင်းများ**: ကျောင်းသားများနှင့် DevOps အင်ဂျင်နီယာများအတွက် ရိုးရာလမ်းကြောင်းများနှင့်အတူ AI developer များအတွက် သီးသန့်သင်ယူမှုခရီးစဉ်
- **နမူနာပုံစံအကြံပြုချက်များ**: azure-search-openai-demo၊ contoso-chat နှင့် openai-chat-app-quickstart အပါအဝင် အထူးရွေးချယ်ထားသော AI နမူနာပုံစံများ
- **အသိုင်းအဝိုင်းပေါင်းစည်းမှု**: AI သီးသန့် channel များနှင့် ဆွေးနွေးမှုများပါဝင်သည့် Discord အသိုင်းအဝိုင်းပံ့ပိုးမှုကို မြှင့်တင်ထားသည်

#### လုံခြုံရေးနှင့် ထုတ်လုပ်ရေးကို ဦးစားပေးခြင်း
- **စီမံခန့်ခွဲထားသော အထောက်အထားပုံစံများ**: AI သီးသန့် အထောက်အထားစိစစ်ခြင်းနှင့် လုံခြုံရေးဖွဲ့စည်းမှုပုံစံများ
- **ကုန်ကျစရိတ်ပိုမိုကောင်းမွန်အောင်ပြုလုပ်ခြင်း**: AI workload များအတွက် token အသုံးပြုမှုခြေရာခံခြင်းနှင့် ဘတ်ဂျက်ထိန်းချုပ်မှုများ
- **ဒေသစုံတင်ပို့အသုံးချမှု**: AI အက်ပ်လီကေးရှင်းများကို ကမ္ဘာတစ်ဝန်း တင်ပို့အသုံးချရန် မဟာဗျူဟာများ
- **စွမ်းဆောင်ရည်စောင့်ကြည့်ခြင်း**: AI သီးသန့်မက်ထရစ်များနှင့် Application Insights ပေါင်းစည်းမှု

#### စာရွက်စာတမ်းအရည်အသွေး
- **တစ်ဆက်တည်းသင်တန်းဖွဲ့စည်းပုံ**: အစပြုသူအဆင့်မှ အဆင့်မြင့် AI တင်ပို့အသုံးချမှုပုံစံများအထိ ယုတ္တိရှိစွာ တိုးတက်သင်ယူနိုင်သည်
- **အတည်ပြုထားသော URL များ**: ပြင်ပ repository လင့်ခ်အားလုံးကို အတည်ပြုထားပြီး ဝင်ရောက်ကြည့်ရှုနိုင်သည်
- **ပြည့်စုံသောကိုးကားချက်**: အတွင်းပိုင်းစာရွက်စာတမ်းလင့်ခ်အားလုံးကို အတည်ပြုထားပြီး လုပ်ဆောင်နိုင်သည်
- **ထုတ်လုပ်ရေးအဆင်သင့်**: လက်တွေ့ကမ္ဘာဥပမာများပါဝင်သော လုပ်ငန်းသုံးတင်ပို့အသုံးချမှုပုံစံများ

### [v2.0.0] - 2025-09-09

#### အဓိကပြောင်းလဲမှုများ - Repository ပြန်လည်ဖွဲ့စည်းခြင်းနှင့် ပရော်ဖက်ရှင်နယ်အဆင့်မြှင့်တင်မှု
**ဤဗားရှင်းသည် repository ဖွဲ့စည်းပုံနှင့် အကြောင်းအရာတင်ပြပုံကို သိသာထင်ရှားစွာ ပြန်လည်ပြင်ဆင်ထားခြင်းဖြစ်သည်။**

#### ထည့်သွင်းထားသည်
- **ဖွဲ့စည်းထားသော သင်ယူမှုမူဘောင်**: စာရွက်စာတမ်းစာမျက်နှာအားလုံးတွင် ယခုအခါ နိဒါန်း၊ သင်ယူမှုရည်မှန်းချက်များနှင့် သင်ယူမှုရလဒ်များ ကဏ္ဍများ ပါဝင်သည်
- **လမ်းညွှန်စနစ်**: လမ်းညွှန်မှုဖြင့် သင်ယူမှုတိုးတက်စေရန် စာရွက်စာတမ်းအားလုံးတစ်လျှောက် ယခင်/နောက်သင်ခန်းစာလင့်ခ်များ ထည့်သွင်းထားသည်
- **လေ့လာမှုလမ်းညွှန်**: သင်ယူမှုရည်မှန်းချက်များ၊ လက်တွေ့လေ့ကျင့်ခန်းများနှင့် အကဲဖြတ်ပစ္စည်းများပါဝင်သည့် ပြည့်စုံသော study-guide.md
- **ပရော်ဖက်ရှင်နယ်တင်ပြမှု**: အသုံးပြုနိုင်မှုနှင့် ပရော်ဖက်ရှင်နယ်အသွင်အပြင် ပိုမိုကောင်းမွန်စေရန် emoji အိုင်ကွန်အားလုံးကို ဖယ်ရှားထားသည်
- **မြှင့်တင်ထားသော အကြောင်းအရာဖွဲ့စည်းပုံ**: သင်ယူရေးပစ္စည်းများ၏ စီစဉ်ဖွဲ့စည်းမှုနှင့် စီးဆင်းမှုကို ပိုမိုကောင်းမွန်စေထားသည်

#### ပြောင်းလဲထားသည်
- **စာရွက်စာတမ်းပုံစံ**: သင်ယူမှုကို ဦးတည်သည့် တစ်သမတ်တည်းဖွဲ့စည်းပုံဖြင့် စာရွက်စာတမ်းအားလုံးကို စံသတ်မှတ်ထားသည်
- **လမ်းညွှန်စီးဆင်းမှု**: သင်ယူရေးပစ္စည်းအားလုံးတစ်လျှောက် ယုတ္တိရှိသော တိုးတက်မှုအစီအစဉ်ကို အကောင်အထည်ဖော်ထားသည်
- **အကြောင်းအရာတင်ပြပုံ**: ရှင်းလင်းပြီး ပရော်ဖက်ရှင်နယ်ဆန်သော ပုံစံကို ဦးစားပေးရန် အလှဆင်ပစ္စည်းများကို ဖယ်ရှားထားသည်
- **လင့်ခ်ဖွဲ့စည်းပုံ**: လမ်းညွှန်စနစ်အသစ်ကို ပံ့ပိုးရန် အတွင်းပိုင်းလင့်ခ်အားလုံးကို အပ်ဒိတ်လုပ်ထားသည်

#### ပိုမိုကောင်းမွန်လာသည်
- **အသုံးပြုနိုင်မှု**: screen reader များနှင့် ပိုမိုကိုက်ညီစေရန် emoji အပေါ်မှီခိုမှုများကို ဖယ်ရှားထားသည်
- **ပရော်ဖက်ရှင်နယ်အသွင်အပြင်**: လုပ်ငန်းသုံးသင်ယူမှုအတွက် သင့်လျော်သော သန့်ရှင်းပြီး ပညာရေးဆန်သည့် တင်ပြမှုပုံစံ
- **သင်ယူမှုအတွေ့အကြုံ**: သင်ခန်းစာတစ်ခုစီအတွက် ရှင်းလင်းသော ရည်မှန်းချက်များနှင့် ရလဒ်များပါဝင်သည့် ဖွဲ့စည်းထားသောနည်းလမ်း
- **အကြောင်းအရာစီစဉ်ဖွဲ့စည်းမှု**: ဆက်စပ်အကြောင်းအရာများအကြား ပိုမိုကောင်းမွန်သော ယုတ္တိရှိသည့် စီးဆင်းမှုနှင့် ချိတ်ဆက်မှု

### [v1.0.0] - 2025-09-09

#### ကနဦးထုတ်ဝေမှု - ပြည့်စုံသော AZD သင်ယူမှု Repository

#### ထည့်သွင်းထားသည်
- **အဓိကစာရွက်စာတမ်းဖွဲ့စည်းပုံ**
  - စတင်အသုံးပြုခြင်းဆိုင်ရာ လမ်းညွှန်အစုံအလင်
  - တင်ပို့အသုံးချခြင်းနှင့် ပံ့ပိုးတည်ဆောက်ခြင်းဆိုင်ရာ ပြည့်စုံသောစာရွက်စာတမ်းများ
  - အသေးစိတ်ပြဿနာဖြေရှင်းရင်းမြစ်များနှင့် အမှားရှာဖွေလမ်းညွှန်များ
  - တင်ပို့အသုံးချမှုမတိုင်မီ အတည်ပြုစစ်ဆေးရေးကိရိယာများနှင့် လုပ်ထုံးလုပ်နည်းများ

- **စတင်အသုံးပြုခြင်း မော်ဂျူး**
  - AZD အခြေခံများ: အဓိကသဘောတရားများနှင့် ဝေါဟာရအသုံးအနှုန်းများ
  - တပ်ဆင်ခြင်းလမ်းညွှန်: ပလက်ဖောင်းအလိုက် စနစ်ထည့်သွင်းရန် ညွှန်ကြားချက်များ
  - ဖွဲ့စည်းမှုပုံစံလမ်းညွှန်: ပတ်ဝန်းကျင်စနစ်ထည့်သွင်းခြင်းနှင့် အထောက်အထားစိစစ်ခြင်း
  - ပထမဆုံးပရောဂျက်သင်ခန်းစာ: အဆင့်ဆင့် လက်တွေ့သင်ယူခြင်း

- **တင်ပို့အသုံးချခြင်းနှင့် ပံ့ပိုးတည်ဆောက်ခြင်း မော်ဂျူး**
  - တင်ပို့အသုံးချမှုလမ်းညွှန်: လုပ်ငန်းစဉ်အပြည့်အစုံ၏ စာရွက်စာတမ်းများ
  - ပံ့ပိုးတည်ဆောက်ခြင်းလမ်းညွှန်: Bicep ဖြင့် Infrastructure as Code
  - ထုတ်လုပ်ရေးတင်ပို့အသုံးချမှုများအတွက် အကောင်းဆုံးလုပ်ထုံးလုပ်နည်းများ
  - ဝန်ဆောင်မှုစုံ ဗိသုကာပုံစံများ

- **တင်ပို့အသုံးချမှုမတိုင်မီ အတည်ပြုစစ်ဆေးခြင်း မော်ဂျူး**
  - စွမ်းဆောင်ရည်စီမံကိန်းချခြင်း: Azure ရင်းမြစ်ရရှိနိုင်မှုကို အတည်ပြုခြင်း
  - SKU ရွေးချယ်ခြင်း: ဝန်ဆောင်မှုအဆင့်ဆိုင်ရာ ပြည့်စုံသောလမ်းညွှန်ချက်
  - ကြိုတင်စစ်ဆေးမှုများ: အလိုအလျောက်အတည်ပြုစစ်ဆေးရေး script များ (PowerShell နှင့် Bash)
  - ကုန်ကျစရိတ်ခန့်မှန်းခြင်းနှင့် ဘတ်ဂျက်စီမံကိန်းရေးဆွဲရေးကိရိယာများ

- **ပြဿနာဖြေရှင်းခြင်း မော်ဂျူး**
  - အဖြစ်များသောပြဿနာများ: မကြာခဏကြုံတွေ့ရသော ပြဿနာများနှင့် ဖြေရှင်းနည်းများ
  - အမှားရှာဖွေလမ်းညွှန်: စနစ်တကျပြဿနာဖြေရှင်းနည်းလမ်းများ
  - အဆင့်မြင့် ရောဂါရှာဖွေနည်းစနစ်များနှင့် ကိရိယာများ
  - စွမ်းဆောင်ရည်စောင့်ကြည့်ခြင်းနှင့် ပိုမိုကောင်းမွန်အောင်ပြုလုပ်ခြင်း

- **ရင်းမြစ်များနှင့် ကိုးကားချက်များ**
  - ညွှန်ကြားချက်အကျဉ်းချုပ်စာရွက်: မရှိမဖြစ်ညွှန်ကြားချက်များအတွက် အမြန်ကိုးကားချက်
  - ဝေါဟာရရှင်းလင်းချက်: ဝေါဟာရများနှင့် အတိုကောက်များ၏ ပြည့်စုံသောအဓိပ္ပာယ်ဖွင့်ဆိုချက်များ
  - မေးလေ့ရှိသောမေးခွန်းများ: အများဆုံးမေးလေ့ရှိသောမေးခွန်းများအတွက် အသေးစိတ်အဖြေများ
  - ပြင်ပရင်းမြစ်လင့်ခ်များနှင့် အသိုင်းအဝိုင်းချိတ်ဆက်မှုများ

- **ဥပမာများနှင့် နမူနာပုံစံများ**
  - ရိုးရှင်းသော Web အက်ပ်လီကေးရှင်း ဥပမာ
  - Static Website တင်ပို့အသုံးချမှု နမူနာပုံစံ
  - Container အက်ပ်လီကေးရှင်း ဖွဲ့စည်းမှုပုံစံ
  - ဒေတာဘေ့စ်ပေါင်းစည်းမှုပုံစံများ
  - Microservices ဗိသုကာဥပမာများ
  - Serverless function အကောင်အထည်ဖော်မှုများ

#### အင်္ဂါရပ်များ
- **ပလက်ဖောင်းစုံ ပံ့ပိုးမှု**: Windows၊ macOS နှင့် Linux အတွက် တပ်ဆင်ခြင်းနှင့် ဖွဲ့စည်းမှုပုံစံလမ်းညွှန်များ
- **ကျွမ်းကျင်မှုအဆင့်မျိုးစုံ**: ကျောင်းသားများမှ ပရော်ဖက်ရှင်နယ် developer များအထိ ရည်ရွယ်ရေးသားထားသော အကြောင်းအရာများ
- **လက်တွေ့ကို ဦးစားပေးခြင်း**: လက်တွေ့အသုံးချဥပမာများနှင့် လက်တွေ့ကမ္ဘာအခြေအနေများ
- **ပြည့်စုံသော လွှမ်းခြုံမှု**: အခြေခံသဘောတရားများမှ အဆင့်မြင့်လုပ်ငန်းသုံးပုံစံများအထိ
- **လုံခြုံရေးကို ဦးစားပေးသည့်နည်းလမ်း**: တစ်လျှောက်လုံးတွင် လုံခြုံရေးအကောင်းဆုံးလုပ်ထုံးလုပ်နည်းများကို ပေါင်းစပ်ထားသည်
- **ကုန်ကျစရိတ်ပိုမိုကောင်းမွန်အောင်ပြုလုပ်ခြင်း**: ကုန်ကျစရိတ်သက်သာသော တင်ပို့အသုံးချမှုများနှင့် ရင်းမြစ်စီမံခန့်ခွဲမှုအတွက် လမ်းညွှန်ချက်

#### စာရွက်စာတမ်းအရည်အသွေး
- **အသေးစိတ်ကုဒ်ဥပမာများ**: လက်တွေ့အသုံးချနိုင်ပြီး စမ်းသပ်အတည်ပြုထားသော ကုဒ်နမူနာများ
- **အဆင့်ဆင့်ညွှန်ကြားချက်များ**: ရှင်းလင်းပြီး လက်တွေ့လုပ်ဆောင်နိုင်သော လမ်းညွှန်ချက်
- **ပြည့်စုံသော အမှားကိုင်တွယ်မှု**: အဖြစ်များသောပြဿနာများအတွက် ပြဿနာဖြေရှင်းခြင်း
- **အကောင်းဆုံးလုပ်ထုံးလုပ်နည်းများ ပေါင်းစပ်ခြင်း**: လုပ်ငန်းကဏ္ဍစံနှုန်းများနှင့် အကြံပြုချက်များ
- **ဗားရှင်းကိုက်ညီမှု**: နောက်ဆုံးပေါ် Azure ဝန်ဆောင်မှုများနှင့် azd အင်္ဂါရပ်များနှင့် ကိုက်ညီအောင် အပ်ဒိတ်လုပ်ထားသည်

## အနာဂတ်တွင် စီစဉ်ထားသော အဆင့်မြှင့်တင်မှုများ

### ဗားရှင်း 3.1.0 (စီစဉ်ထားသည်)
#### AI ပလက်ဖောင်း တိုးချဲ့ခြင်း
- **မော်ဒယ်စုံပံ့ပိုးမှု**: Hugging Face၊ Azure Machine Learning နှင့် စိတ်ကြိုက်မော်ဒယ်များအတွက် ပေါင်းစည်းမှုပုံစံများ
- **AI Agent Framework များ**: LangChain၊ Semantic Kernel နှင့် AutoGen တင်ပို့အသုံးချမှုများအတွက် နမူနာပုံစံများ
- **အဆင့်မြင့် RAG ပုံစံများ**: Azure AI Search အပြင် အခြား vector ဒေတာဘေ့စ်ရွေးချယ်စရာများ (Pinecone၊ Weaviate စသည်)
- **AI မြင်သာစောင့်ကြည့်နိုင်မှု**: မော်ဒယ်စွမ်းဆောင်ရည်၊ token အသုံးပြုမှုနှင့် တုံ့ပြန်မှုအရည်အသွေးအတွက် ပိုမိုမြှင့်တင်ထားသော စောင့်ကြည့်မှု

#### Developer အတွေ့အကြုံ
- **VS Code Extension**: AZD + Microsoft Foundry ဖွံ့ဖြိုးရေးအတွေ့အကြုံကို ပေါင်းစပ်ထားသည်
- **GitHub Copilot ပေါင်းစည်းမှု**: AI အကူအညီဖြင့် AZD နမူနာပုံစံများ ဖန်တီးခြင်း
- **အပြန်အလှန်တုံ့ပြန်နိုင်သော သင်ခန်းစာများ**: AI အခြေအနေများအတွက် အလိုအလျောက်အတည်ပြုစစ်ဆေးမှုပါဝင်သည့် လက်တွေ့ကုဒ်ရေးလေ့ကျင့်ခန်းများ
- **ဗီဒီယိုအကြောင်းအရာများ**: AI တင်ပို့အသုံးချမှုများကို အာရုံစိုက်ထားသည့် ရုပ်မြင်သင်ယူသူများအတွက် အထောက်အကူပြုဗီဒီယိုသင်ခန်းစာများ

### ဗားရှင်း 4.0.0 (စီစဉ်ထားသည်)
#### လုပ်ငန်းသုံး AI ပုံစံများ
- **စီမံအုပ်ချုပ်မှုမူဘောင်**: AI မော်ဒယ်စီမံအုပ်ချုပ်မှု၊ စည်းမျဉ်းလိုက်နာမှုနှင့် စစ်ဆေးမှုမှတ်တမ်းများ
- **အသုံးပြုသူအများအပြားအတွက် AI**: သီးခြားခွဲထားသော AI ဝန်ဆောင်မှုများဖြင့် ဖောက်သည်အများအပြားကို ဝန်ဆောင်မှုပေးရန် ပုံစံများ
- **Edge AI တင်ပို့အသုံးချမှု**: Azure IoT Edge နှင့် container instance များနှင့် ပေါင်းစည်းခြင်း
- **Hybrid Cloud AI**: AI workload များအတွက် cloud အများအပြားနှင့် hybrid တင်ပို့အသုံးချမှုပုံစံများ

#### အဆင့်မြင့်အင်္ဂါရပ်များ
- **AI Pipeline အလိုအလျောက်လုပ်ဆောင်ခြင်း**: Azure Machine Learning pipeline များနှင့် MLOps ပေါင်းစည်းမှု
- **အဆင့်မြင့်လုံခြုံရေး**: Zero-trust ပုံစံများ၊ သီးသန့် endpoint များနှင့် အဆင့်မြင့်ခြိမ်းခြောက်မှုကာကွယ်ရေး
- **စွမ်းဆောင်ရည်ပိုမိုကောင်းမွန်အောင်ပြုလုပ်ခြင်း**: AI အက်ပ်လီကေးရှင်းများအတွက် အဆင့်မြင့်ချိန်ညှိမှုနှင့် အမြင့်နှုန်းဖြင့် လုပ်ဆောင်နိုင်ရန် ချဲ့ထွင်မှုမဟာဗျူဟာများ
- **ကမ္ဘာတစ်ဝန်း ဖြန့်ဝေခြင်း**: AI အက်ပ်လီကေးရှင်းများအတွက် အကြောင်းအရာပို့ဆောင်ခြင်းနှင့် edge caching ပုံစံများ

### ဗားရှင်း 3.0.0 (စီစဉ်ထားသည်) - လက်ရှိထုတ်ဝေမှုဖြင့် အစားထိုးပြီး
#### အဆိုပြုထားသော ထပ်တိုးမှုများ - ယခု v3.0.0 တွင် အကောင်အထည်ဖော်ပြီး
- ✅ **AI ကိုအာရုံစိုက်သော အကြောင်းအရာ**: ပြည့်စုံသော Microsoft Foundry ပေါင်းစည်းမှု (ပြီးစီး)
- ✅ **အပြန်အလှန်တုံ့ပြန်နိုင်သော သင်ခန်းစာများ**: လက်တွေ့လုပ်ဆောင်ရသော AI အလုပ်ရုံသင်ခန်းစာ (ပြီးစီး)
- ✅ **အဆင့်မြင့်လုံခြုံရေး မော်ဂျူး**: AI သီးသန့်လုံခြုံရေးပုံစံများ (ပြီးစီး)
- ✅ **စွမ်းဆောင်ရည်ပိုမိုကောင်းမွန်အောင်ပြုလုပ်ခြင်း**: AI workload ချိန်ညှိမှုမဟာဗျူဟာများ (ပြီးစီး)

### ဗားရှင်း 2.1.0 (စီစဉ်ထားသည်) - v3.0.0 တွင် တစ်စိတ်တစ်ပိုင်းအကောင်အထည်ဖော်ပြီး
#### အသေးစားအဆင့်မြှင့်တင်မှုများ - အချို့ကို လက်ရှိထုတ်ဝေမှုတွင် ပြီးစီးထားသည်
- ✅ **အပိုဥပမာများ**: AI ကိုအာရုံစိုက်သော တင်ပို့အသုံးချမှုအခြေအနေများ (ပြီးစီး)
- ✅ **တိုးချဲ့ထားသော မေးလေ့ရှိသောမေးခွန်းများ**: AI သီးသန့်မေးခွန်းများနှင့် ပြဿနာဖြေရှင်းခြင်း (ပြီးစီး)
- **ကိရိယာပေါင်းစည်းမှု**: IDE နှင့် စာသားတည်းဖြတ်ကိရိယာ ပေါင်းစည်းမှုလမ်းညွှန်များကို မြှင့်တင်ထားသည်
- ✅ **စောင့်ကြည့်မှုတိုးချဲ့ခြင်း**: AI သီးသန့်စောင့်ကြည့်မှုနှင့် သတိပေးမှုပုံစံများ (ပြီးစီး)

#### အနာဂတ်ထုတ်ဝေမှုများအတွက် ဆက်လက်စီစဉ်ထားသည်
- **မိုဘိုင်းနှင့်လိုက်လျောညီထွေသော စာရွက်စာတမ်းများ**: မိုဘိုင်းဖြင့်သင်ယူရန် အရွယ်အစားနှင့်ကိုက်ညီစွာ ပြသနိုင်သော ဒီဇိုင်း
- **အော့ဖ်လိုင်းအသုံးပြုခွင့်**: ဒေါင်းလုဒ်လုပ်နိုင်သော စာရွက်စာတမ်းပက်ကေ့ချ်များ
- **မြှင့်တင်ထားသော IDE ပေါင်းစည်းမှု**: AZD + AI လုပ်ငန်းစဉ်များအတွက် VS Code extension
- **အသိုင်းအဝိုင်း Dashboard**: အချိန်နှင့်တပြေးညီ အသိုင်းအဝိုင်းမက်ထရစ်များနှင့် ပံ့ပိုးမှုခြေရာခံခြင်း

## Changelog တွင် ပါဝင်ကူညီခြင်း

### ပြောင်းလဲမှုများကို အစီရင်ခံခြင်း
ဤ repository တွင် ပါဝင်ကူညီသည့်အခါ changelog ထည့်သွင်းချက်များတွင် အောက်ပါတို့ ပါဝင်ကြောင်း သေချာစေပါ:

1. **ဗားရှင်းနံပါတ်**: semantic versioning (major.minor.patch) ကို လိုက်နာရန်
2. **ရက်စွဲ**: YYYY-MM-DD ပုံစံဖြင့် ထုတ်ဝေသည့်ရက်စွဲ သို့မဟုတ် အပ်ဒိတ်ရက်စွဲ
3. **အမျိုးအစား**: ထည့်သွင်းထားသည်၊ ပြောင်းလဲထားသည်၊ အသုံးပြုမှုရပ်ဆိုင်းရန်သတ်မှတ်ထားသည်၊ ဖယ်ရှားထားသည်၊ ပြင်ဆင်ထားသည်၊ လုံခြုံရေး
4. **ရှင်းလင်းသောဖော်ပြချက်**: ပြောင်းလဲခဲ့သည့်အရာကို အကျဉ်းချုပ်ဖော်ပြခြင်း
5. **သက်ရောက်မှုအကဲဖြတ်ချက်**: ပြောင်းလဲမှုများက လက်ရှိအသုံးပြုသူများအပေါ် မည်သို့သက်ရောက်သည်

### ပြောင်းလဲမှုအမျိုးအစားများ

#### ထည့်သွင်းထားသည်
- အင်္ဂါရပ်အသစ်များ၊ စာရွက်စာတမ်းကဏ္ဍအသစ်များ သို့မဟုတ် စွမ်းဆောင်ရည်အသစ်များ
- ဥပမာအသစ်များ၊ နမူနာပုံစံများ သို့မဟုတ် သင်ယူရေးရင်းမြစ်များ
- အပိုကိရိယာများ၊ script များ သို့မဟုတ် အသုံးဝင်ကိရိယာများ

#### ပြောင်းလဲထားသည်
- ရှိပြီးသားလုပ်ဆောင်ချက်များ သို့မဟုတ် စာရွက်စာတမ်းများကို ပြုပြင်မွမ်းမံခြင်း
- ရှင်းလင်းမှု သို့မဟုတ် တိကျမှုကို မြှင့်တင်ရန် အပ်ဒိတ်များ
- အကြောင်းအရာ သို့မဟုတ် စီစဉ်ဖွဲ့စည်းပုံကို ပြန်လည်ဖွဲ့စည်းခြင်း

#### အသုံးပြုမှုရပ်ဆိုင်းရန် သတ်မှတ်ထားသည်
- တဖြည်းဖြည်းရပ်ဆိုင်းသွားမည့် အင်္ဂါရပ်များ သို့မဟုတ် နည်းလမ်းများ
- ဖယ်ရှားရန်စီစဉ်ထားသော စာရွက်စာတမ်းကဏ္ဍများ
- ပိုမိုကောင်းမွန်သော အခြားရွေးချယ်စရာများရှိနေသည့် နည်းလမ်းများ

#### ဖယ်ရှားထားသည်
- သက်ဆိုင်မှုမရှိတော့သော အင်္ဂါရပ်များ၊ စာရွက်စာတမ်းများ သို့မဟုတ် ဥပမာများ
- ခေတ်မမီတော့သော အချက်အလက်များ သို့မဟုတ် အသုံးပြုမှုရပ်ဆိုင်းထားသော နည်းလမ်းများ
- ထပ်နေသော သို့မဟုတ် ပေါင်းစည်းပြီးသော အကြောင်းအရာများ

#### ပြင်ဆင်ထားသည်
- စာရွက်စာတမ်း သို့မဟုတ် ကုဒ်တွင်ရှိသော အမှားများကို ပြင်ဆင်ခြင်း
- တင်ပြထားသော ပြဿနာများကို ဖြေရှင်းခြင်း
- တိကျမှု သို့မဟုတ် လုပ်ဆောင်ချက်များကို မြှင့်တင်ခြင်း

#### လုံခြုံရေး
- လုံခြုံရေးနှင့်သက်ဆိုင်သော အဆင့်မြှင့်တင်မှုများ သို့မဟုတ် ပြင်ဆင်မှုများ
- လုံခြုံရေးအကောင်းဆုံးလုပ်ထုံးလုပ်နည်းများအတွက် အပ်ဒိတ်များ
- လုံခြုံရေးအားနည်းချက်များကို ဖြေရှင်းခြင်း

### Semantic Versioning လမ်းညွှန်ချက်များ

#### အဓိကဗားရှင်း (X.0.0)
- အသုံးပြုသူ၏ လုပ်ဆောင်ချက်လိုအပ်သော အပြောင်းအလဲကြီးများ
- အကြောင်းအရာ သို့မဟုတ် ဖွဲ့စည်းပုံကို သိသာစွာ ပြန်လည်စီစဉ်ခြင်း
- အခြေခံချဉ်းကပ်ပုံ သို့မဟုတ် နည်းလမ်းကို ပြောင်းလဲစေသော အပြောင်းအလဲများ

#### အသေးစားဗားရှင်း (X.Y.0)
- လုပ်ဆောင်ချက်အသစ်များ သို့မဟုတ် အကြောင်းအရာအသစ်များ ထပ်ဖြည့်ခြင်း
- နောက်ပြန်လိုက်ဖက်ညီမှုကို ထိန်းသိမ်းထားသော မြှင့်တင်မှုများ
- ထပ်မံဖြည့်စွက်ထားသော ဥပမာများ၊ ကိရိယာများ သို့မဟုတ် အရင်းအမြစ်များ

#### ပြင်ဆင်မှုဗားရှင်း (X.Y.Z)
- ချို့ယွင်းချက်များကို ပြင်ဆင်ခြင်းနှင့် အမှားများကို ပြုပြင်ခြင်း
- ရှိပြီးသားအကြောင်းအရာအတွက် အသေးစားတိုးတက်မှုများ
- ရှင်းလင်းချက်များနှင့် အသေးစားမြှင့်တင်မှုများ

## အသိုင်းအဝိုင်း၏ တုံ့ပြန်အကြံပြုချက်များနှင့် အကြံဉာဏ်များ

ဤသင်ယူမှုအရင်းအမြစ်ကို ပိုမိုကောင်းမွန်လာစေရန် အသိုင်းအဝိုင်းထံမှ တုံ့ပြန်အကြံပြုချက်များကို ကျွန်ုပ်တို့ တက်ကြွစွာ ကြိုဆိုပါသည်-

### တုံ့ပြန်အကြံပြုချက် ပေးပို့နည်း
- **GitHub Issues**: ပြဿနာများကို တင်ပြပါ သို့မဟုတ် တိုးတက်ကောင်းမွန်စေရန် အကြံပြုပါ (AI နှင့်သက်ဆိုင်သော ပြဿနာများကိုလည်း ကြိုဆိုပါသည်)
- **Discord Discussions**: အကြံဉာဏ်များကို မျှဝေပြီး Microsoft Foundry အသိုင်းအဝိုင်းနှင့် ထိတွေ့ဆွေးနွေးပါ
- **Pull Requests**: အကြောင်းအရာကို တိုက်ရိုက်တိုးတက်ကောင်းမွန်စေရန် ပံ့ပိုးပါ၊ အထူးသဖြင့် AI နမူနာပုံစံများနှင့် လမ်းညွှန်များ
- **Microsoft Foundry Discord**: AZD + AI ဆွေးနွေးမှုများအတွက် #Azure ချန်နယ်တွင် ပါဝင်ဆွေးနွေးပါ
- **Community Forums**: ပိုမိုကျယ်ပြန့်သော Azure developer ဆွေးနွေးမှုများတွင် ပါဝင်ပါ

### တုံ့ပြန်အကြံပြုချက် အမျိုးအစားများ
- **AI အကြောင်းအရာ တိကျမှု**: AI ဝန်ဆောင်မှု ပေါင်းစည်းမှုနှင့် အသုံးချဖြန့်ချိမှုဆိုင်ရာ အချက်အလက်များကို ပြင်ဆင်ခြင်း
- **သင်ယူမှုအတွေ့အကြုံ**: AI developer များအတွက် သင်ယူမှုအစီအစဉ်ကို ပိုမိုကောင်းမွန်စေရန် အကြံပြုချက်များ
- **ပျောက်ဆုံးနေသော AI အကြောင်းအရာများ**: AI နမူနာပုံစံများ၊ ပုံစံများ သို့မဟုတ် ဥပမာများ ထပ်မံထည့်သွင်းရန် တောင်းဆိုချက်များ
- **အသုံးပြုနိုင်စွမ်း**: မတူညီသော သင်ယူမှုလိုအပ်ချက်များအတွက် တိုးတက်ကောင်းမွန်စေရန်
- **AI ကိရိယာ ပေါင်းစည်းမှု**: AI ဖွံ့ဖြိုးတည်ဆောက်မှု လုပ်ငန်းစဉ်ကို ပိုမိုကောင်းမွန်စွာ ပေါင်းစည်းရန် အကြံပြုချက်များ
- **ထုတ်လုပ်ရေးသုံး AI ပုံစံများ**: လုပ်ငန်းအဆင့် AI အသုံးချဖြန့်ချိမှုပုံစံများအတွက် တောင်းဆိုချက်များ

### တုံ့ပြန်ဆောင်ရွက်ရန် ကတိကဝတ်
- **ပြဿနာတင်ပြချက်များအပေါ် တုံ့ပြန်မှု**: တင်ပြထားသော ပြဿနာများအတွက် ၄၈ နာရီအတွင်း
- **လုပ်ဆောင်ချက်တောင်းဆိုချက်များ**: တစ်ပတ်အတွင်း အကဲဖြတ်မည်
- **အသိုင်းအဝိုင်း၏ ပံ့ပိုးမှုများ**: တစ်ပတ်အတွင်း ပြန်လည်သုံးသပ်မည်
- **လုံခြုံရေးပြဿနာများ**: အမြန်တုံ့ပြန်မှုဖြင့် ချက်ချင်းဦးစားပေး ဆောင်ရွက်မည်

## ထိန်းသိမ်းပြုပြင်မှု အချိန်ဇယား

### ပုံမှန်အပ်ဒိတ်များ
- **လစဉ်ပြန်လည်သုံးသပ်မှုများ**: အကြောင်းအရာတိကျမှုနှင့် လင့်ခ်များကို စစ်ဆေးအတည်ပြုခြင်း
- **သုံးလတစ်ကြိမ် အပ်ဒိတ်များ**: အကြောင်းအရာအသစ်များကို အဓိကထည့်သွင်းခြင်းနှင့် တိုးတက်ကောင်းမွန်စေခြင်း
- **ခြောက်လတစ်ကြိမ် ပြန်လည်သုံးသပ်မှုများ**: ပြည့်စုံစွာ ပြန်လည်ဖွဲ့စည်းခြင်းနှင့် မြှင့်တင်ခြင်း
- **နှစ်စဉ်ထုတ်ဝေမှုများ**: သိသာသောတိုးတက်မှုများပါဝင်သည့် အဓိကဗားရှင်း အပ်ဒိတ်များ

### စောင့်ကြည့်ခြင်းနှင့် အရည်အသွေးအာမခံခြင်း
- **အလိုအလျောက်စမ်းသပ်ခြင်း**: ကုဒ်ဥပမာများနှင့် လင့်ခ်များကို ပုံမှန်စစ်ဆေးအတည်ပြုခြင်း
- **အသိုင်းအဝိုင်း၏ တုံ့ပြန်အကြံပြုချက်များကို ပေါင်းစည်းခြင်း**: အသုံးပြုသူအကြံပြုချက်များကို ပုံမှန်ထည့်သွင်းအသုံးချခြင်း
- **နည်းပညာအပ်ဒိတ်များ**: နောက်ဆုံးထွက် Azure ဝန်ဆောင်မှုများနှင့် azd ထုတ်ဝေမှုများနှင့် ကိုက်ညီစေခြင်း
- **အသုံးပြုနိုင်စွမ်း စစ်ဆေးမှုများ**: အားလုံးပါဝင်နိုင်သော ဒီဇိုင်းမူများနှင့် ကိုက်ညီမှုရှိမရှိ ပုံမှန်ပြန်လည်သုံးသပ်ခြင်း

## ဗားရှင်းပံ့ပိုးမှု မူဝါဒ

### လက်ရှိဗားရှင်း ပံ့ပိုးမှု
- **နောက်ဆုံးထွက် အဓိကဗားရှင်း**: ပုံမှန်အပ်ဒိတ်များနှင့်အတူ အပြည့်အဝပံ့ပိုးမှု
- **ယခင် အဓိကဗားရှင်း**: ၁၂ လကြာ လုံခြုံရေးအပ်ဒိတ်များနှင့် အရေးကြီးသောပြင်ဆင်မှုများ
- **ယခင်ဗားရှင်းများ**: အသိုင်းအဝိုင်း၏ ပံ့ပိုးမှုသာရရှိပြီး တရားဝင်အပ်ဒိတ်များ မရှိပါ

### ပြောင်းရွှေ့အသုံးပြုမှု လမ်းညွှန်
အဓိကဗားရှင်းအသစ်များ ထုတ်ဝေသည့်အခါ ကျွန်ုပ်တို့ ပံ့ပိုးပေးသည်များမှာ-
- **ပြောင်းရွှေ့အသုံးပြုမှု လမ်းညွှန်များ**: အဆင့်ဆင့် ပြောင်းရွှေ့ရန် ညွှန်ကြားချက်များ
- **လိုက်ဖက်ညီမှု မှတ်စုများ**: အဆင်မပြေမှုဖြစ်စေသော အပြောင်းအလဲများအကြောင်း အသေးစိတ်
- **ကိရိယာပံ့ပိုးမှု**: ပြောင်းရွှေ့အသုံးပြုမှုကို အထောက်အကူပြုရန် script များ သို့မဟုတ် အသုံးအဆောင်များ
- **အသိုင်းအဝိုင်း ပံ့ပိုးမှု**: ပြောင်းရွှေ့အသုံးပြုမှုဆိုင်ရာ မေးခွန်းများအတွက် သီးသန့်ဖိုရမ်များ

---

**လမ်းညွှန်မှု**
- **ယခင်သင်ခန်းစာ**: [လေ့လာမှုလမ်းညွှန်](resources/study-guide.md)
- **နောက်သင်ခန်းစာ**: [ပင်မ README](README.md) သို့ ပြန်သွားပါ

**နောက်ဆုံးရသတင်းများကို ရယူရန်**: ထုတ်ဝေမှုအသစ်များနှင့် သင်ယူရေးအကြောင်းအရာများအတွက် အရေးကြီးအပ်ဒိတ်များကို အသိပေးချက်ရရှိရန် ဤ repository ကို စောင့်ကြည့်ပါ။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->