# ပြောင်းလဲမှုမှတ်တမ်း - AZD For Beginners

## မိတ်ဆက်

ဤပြောင်းလဲမှုမှတ်တမ်းတွင် AZD For Beginners repository အတွက် အရေးပါသော ပြောင်းလဲမှုများ၊ အပ်ဒိတ်များနှင့် တိုးတက်မှုများအားလုံးကို မှတ်တမ်းတင်ထားသည်။ ကျွန်ုပ်တို့သည် semantic versioning စည်းမျဉ်းများကို လိုက်နာပြီး ဗားရှင်းတစ်ခုနှင့်တစ်ခုအကြား ပြောင်းလဲခဲ့သည်များကို အသုံးပြုသူများ နားလည်နိုင်ရန် ဤမှတ်တမ်းကို ထိန်းသိမ်းထားသည်။

## သင်ယူမှုရည်မှန်းချက်များ

ဤပြောင်းလဲမှုမှတ်တမ်းကို ပြန်လည်သုံးသပ်ခြင်းဖြင့် သင်သည်—
- လုပ်ဆောင်ချက်အသစ်များနှင့် ထပ်ဖြည့်ထားသော အကြောင်းအရာများကို သိရှိနေမည်
- ရှိပြီးသားစာရွက်စာတမ်းများတွင် ပြုလုပ်ထားသော တိုးတက်မှုများကို နားလည်မည်
- တိကျမှုရှိစေရန် ချို့ယွင်းချက်ပြင်ဆင်မှုများနှင့် အမှားပြင်ဆင်မှုများကို ခြေရာခံနိုင်မည်
- သင်ယူရေးပစ္စည်းများ အချိန်နှင့်အမျှ ပြောင်းလဲတိုးတက်လာပုံကို လိုက်လံသိရှိနိုင်မည်

## သင်ယူမှုရလဒ်များ

ပြောင်းလဲမှုမှတ်တမ်းပါ အချက်အလက်များကို ပြန်လည်သုံးသပ်ပြီးနောက် သင်သည်—
- သင်ယူရန်ရရှိနိုင်သော အကြောင်းအရာအသစ်များနှင့် အရင်းအမြစ်များကို သတ်မှတ်နိုင်မည်
- မည်သည့်ကဏ္ဍများကို အပ်ဒိတ်လုပ်ထားသည် သို့မဟုတ် တိုးတက်အောင်ပြုလုပ်ထားသည်ကို နားလည်မည်
- လက်ရှိအကျဆုံး သင်ထောက်ကူပစ္စည်းများကို အခြေခံ၍ သင်ယူမှုလမ်းကြောင်းကို စီစဉ်နိုင်မည်
- နောင်တိုးတက်မှုများအတွက် အကြံပြုချက်များနှင့် သုံးသပ်ချက်များ ပံ့ပိုးနိုင်မည်

## ဗားရှင်းမှတ်တမ်း

### [Unreleased] - 2026-12-10

#### နမူနာများ ခေတ်မီပြုပြင်ခြင်းနှင့် အတည်ပြုခြင်း
- azd ကို မှတ်တမ်းတင်ခဲ့သည် **1.40.2**, လက်ရှိစက်တွင်းအက်ပ်လီကေးရှင်း၏ မှီခိုမှုများနှင့် လက်ရှိ core ထုတ်ဝေမှု၊ Foundry bundle ၏ အနည်းဆုံးဗားရှင်းတို့အကြား ကွာခြားချက်။
- စက်တွင်းအက်ပ်လီကေးရှင်းလေးခုကို ခေတ်မီအောင်ပြုပြင်ပြီး Azure ကို အသုံးပြုကြောင်း စာရွက်စာတမ်းများတွင် ဖော်ပြထားသည့် လုပ်ဆောင်ပုံကို အတည်ပြုခဲ့သည်- Flask CRUD၊ gateway မှတစ်ဆင့်/product တောင်းဆိုမှုများနှင့် ဆက်စပ် telemetry၊ မှန်ကန်သော managed identity ဖြင့် SQL တွင် ဆက်လက်သိမ်းဆည်းခြင်း၊ စကားဝိုင်းမှတ်တမ်းပါ passwordless chat။
- retail model ၏/ဗားရှင်း၊/SKU မူရင်းတန်ဖိုးများကို ပြင်ဆင်ပြီး တုံ့ပြန်မှုအပြည့်အစုံ၊ တိကျသောအဖြေ၊ embedding ပုံသဏ္ဌာန်၊ redirect နှင့် သီးသန့်အမှားများအတွက် ကာကွယ်မှုများပါဝင်သည့် Entra အခြေပြု အတု inference စစ်ဆေးကိရိယာကို ထည့်သွင်းခဲ့သည်။ Azure အကောင့်ဝင်အချက်အလက်မလိုဘဲ documentation CI တွင် retail regression စမ်းသပ်မှု ၁၁ ခု အောင်မြင်သည်။
- Bookworm dev-container features image အပြည့်အစုံကို တည်ဆောက်ပြီး Docker feature၊ ရွေးချယ်နိုင်သော Node package တပ်ဆင်မှုနှင့် Azure CLI ထုပ်ပိုးမှုပြဿနာများကို ပြင်ဆင်ခဲ့သည်။
- ပြင်ပ repository ဆယ်ခုကို သတ်မှတ်ထားသော ဗားရှင်းဖြင့် ချိတ်ဆက်ပြီး component ရလဒ် ၂၀ ခုလုံးကို မှတ်တမ်းတင်ခဲ့သည်- image လေးခု၊ C# API compile လုပ်မှုနှစ်ခုနှင့် Java module build/test စစ်ဆေးမှုငါးခု ပြီးစီးခဲ့ပြီး unit ကိုးခုမှာ ဆက်လက်ပိတ်ဆို့နေသည်။

#### စာရွက်စာတမ်းနှင့် သင်ယူမှုလမ်းကြောင်း
- သင်တန်းနှင့် အခန်း၏ ဝင်ပေါက်နေရာများမှ [နမူနာအတည်ပြုမှတ်တမ်း](examples/VALIDATION.md) သို့ ချိတ်ဆက်ထားပြီး၊ ယခင်အခန်းသုံးသပ်ချက်များကို ယခုလုပ်ဆောင်ခဲ့သော နမူနာစစ်ဆေးမှုအသစ်များနှင့် သီးခြားထားသည်။
- အပ်ဒိတ်လုပ်ထားသော [လေ့လာမှုလမ်းညွှန်](resources/study-guide.md) နှင့် စတင်သူများအတွက် အမြန်စတင်လမ်းညွှန်များတွင် မော်ကွန်းတင်ထားသော todo template များအစား ထိန်းသိမ်းပြုပြင်နေသည့် Flask နမူနာကို အသုံးပြုထားသည်။
- စက်တွင်းတွင် လုပ်ဆောင်နိုင်သော အက်ပ်လီကေးရှင်းများ၊ retail placeholder များ၊ ပြင်ပ source build များ၊ model inference နှင့် ထုတ်လုပ်ရေးအဆင်သင့်ဖြစ်မှုဆိုင်ရာ လုပ်ငန်းများကို ခွဲခြားဖော်ပြခဲ့သည်။
- သီးခြားပြင်ပ deployment အစီအစဉ်ငါးခု၊ အတုထည့်သွင်းဒေတာသာ အသုံးပြုမှု၊ passwordless authentication နှင့် သတ်မှတ်ထားသော ရှင်းလင်းဖယ်ရှားမှုတာဝန်ကို မှတ်တမ်းတင်ခဲ့သည်။

#### ကန့်သတ်ချက်များနှင့် ကိုယ်ရေးလုံခြုံမှု
- ဝန်ဆောင်မှုစွမ်းရည်နှင့် ဝန်ဆောင်မှုဘက်မှ provision လုပ်ခြင်းကို ကန့်သတ်ထားမှုကြောင့် ဒေသအများအပြားပါဝင်သည့် retail provisioning အပြည့်အစုံကို လုပ်ဆောင်၍မရသေးပါ။ အောင်မြင်သော inventory/embedding inference ဖြစ်ခြင်းသည် retail အက်ပ်လီကေးရှင်းအပြည့်အစုံကို အတည်ပြုခြင်းမဟုတ်ပါ။
- မူရင်း dev-container post-create လုပ်ငန်းစဉ်တွင် အများသုံး PyPI TLS ချို့ယွင်းမှုများ ကြုံတွေ့ခဲ့သည်။ လက်မှတ်ကို အတည်ပြုသော mirror လမ်းကြောင်းကို သတ်မှတ်အသုံးပြုရာတွင် အောင်မြင်ခဲ့သည်။ အခွင့်ထူးမြင့် Docker-in-Docker runtime နှင့် အပြန်အလှန်လုပ်ဆောင်နိုင်သော Codespaces စတင်မှုတို့ကို မစမ်းသပ်ခဲ့ပါ။
- ပြင်ပ build စစ်ဆေးမှုများတွင် သန့်ရှင်းသော အများသုံး source ကို အသုံးပြုခဲ့ပြီး၊ အခြားအများသုံး package ပို့ဆောင်မှုနည်းလမ်းများကို သီးခြားအဖြစ် အတိအလင်းဖော်ပြထားသည်။ ပြင်ပ cloud deployment၊ သီးသန့်ဒေတာ၊ သိမ်းဆည်းထားသော API key သို့မဟုတ် စကားဝှက်များကို အသုံးမပြုခဲ့ပါ။
- အများသုံးမှတ်တမ်းများတွင် သီးသန့်အကောင့်နှင့်/resource identifier များ၊ endpoint တန်ဖိုးများ၊ environment dump များ၊ token များ၊ model output နှင့် vector များကို ချန်လှပ်ထားသည်။ မော်ကွန်းတင်ထားသော ကိုးကားချက်များနှင့် ပြောင်းလဲမှုမှတ်တမ်းဟောင်းများသည် သမိုင်းမှတ်တမ်းများသာဖြစ်ပြီး လက်ရှိ deployment အကြံပြုချက်များ မဟုတ်ပါ။
- သီးခြားအတည်ပြုထားသော retail ရှင်းလင်းဖယ်ရှားမှု ပြီးစီးခဲ့ပြီး resource group မရှိတော့ကြောင်း အတိအလင်း အတည်ပြုထားသည်။ သီးသန့် chat Foundry group ကို ဆက်လက်ထားရှိထားသည်။ မူလယာယီ group များနှင့် အသုံးမပြုသော အစားထိုး group တို့ မရှိတော့ပါ။ ဖျက်မှုကို ထပ်မံတင်ပြခြင်း၊ မသက်ဆိုင်သော resource များကို ဖျက်ခြင်း သို့မဟုတ် soft-delete purge လုပ်ခြင်းတို့ မပြုလုပ်ခဲ့ပါ။

### [v3.25.0] - 2026-11-09

#### Microsoft Foundry extension 1.0 ကို ယခုအခါ ယေဘုယျအသုံးပြုနိုင်ပြီ

ဤ `microsoft.foundry` 1.0 bundle ကို **စတင်အသုံးပြုနိုင်ပြီး ယေဘုယျရရှိနိုင်ပြီ**, ကြောင်းကို [2026 ခုနှစ် နိုဝင်ဘာ 5 ရက်](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)တွင် ကြေညာခဲ့သည်။ ယခုသင်တန်းတွင် မကြာမီထွက်ရှိမည့် release မဟုတ်ဘဲ GA workflow ကို သင်ကြားပေးသည်။ AZD နှင့် စတင်လိုက်ပါ **1.37.0 နှင့်အထက်** ကို အသုံးပြုပြီး `azd ext install microsoft.foundry`.

#### ဤသင်တန်းအပ်ဒိတ်တွင် ရရှိနိုင်သည်
- အင်္ဂလိပ်ဘာသာလမ်းညွှန်တွင် GA bundle ကို မူရင်းတပ်ဆင်မှုလမ်းကြောင်းအဖြစ် အသုံးပြုပြီး ၎င်း၏ သီးခြားဗားရှင်းဖြင့် ထုတ်ဝေထားသော core extension ခုနစ်ခုကို ရှင်းပြထားသည်။
- တစ်ခုဖြစ်သော [hosted-agent လမ်းညွှန်](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) တွင် upstream Python Agent Framework Responses API နမူနာ၊ လက်ရှိ uv၊ Python 3.13 နှင့်အထက်၊ အသစ်နှင့်/ရှိပြီးသား project ရွေးချယ်မှု၊ model ပြန်လည်အသုံးပြုမှုနှင့် ပြန်လည်သုံးသပ်မှုတို့ကို ဖော်ပြထားသည်။ `azure.yaml`.
- စက်တွင်းမှ cloud သို့ workflow တွင် Agent Inspector ဖြင့် စမ်းသပ်ခြင်း၊ Azure-backed model call ကုန်ကျစရိတ်များ၊ remote code build များ၊ deployed invocation၊ cloud tracing၊ deployment preview၊ log များနှင့် diagnostic များ ပါဝင်သည်။
- သီးခြား evaluation လမ်းညွှန်တွင် dataset များ ဖန်တီး၍ ပြန်လည်သုံးသပ်ခြင်း၊/rubric များ၊ အမည်ပေးထားသော evaluation တစ်ခုကို ပြင်ဆင်သတ်မှတ်ခြင်း၊ asset များ မှတ်ပုံတင်ခြင်းနှင့် ရလဒ်များ စစ်ဆေးခြင်းတို့ ပါဝင်သည်။ ယခင် evaluation/optimization ညွှန်ကြားချက်များသည် migration မှတ်တမ်းများသာဖြစ်ပြီး လက်ရှိ release အခြေခံအချက်များ မဟုတ်ပါ။
- Foundry CI/CD လမ်းညွှန်တွင် runner extension တပ်ဆင်ခြင်း၊ authentication ဖြင့် deployment လုပ်ခြင်း၊ evaluation asset/အသုံးပြုခွင့်နှင့် အရည်အသွေးအတွက် သတ်မှတ်ထားသော စစ်ဆေးမှုတစ်ခု ပါဝင်သည်။
- ရှင်းလင်းဖယ်ရှားမှုလမ်းညွှန်တွင် အသစ်ဖန်တီးထားသော Foundry project များနှင့် ပြန်လည်အသုံးပြုထားသော project များကို ခွဲခြားဖော်ပြထားသည်။ အလုပ်ရုံဆွေးနွေးပွဲတွင် နမူနာသီးသန့်စမ်းသပ်မှုများကို အစားမထိုးဘဲ သီးခြား GA လေ့ကျင့်ခန်းသို့ ချိတ်ဆက်ထားသည်။
- သင်တန်းလမ်းညွှန်၊ သင်ယူမှုရည်မှန်းချက်များ၊ စတင်သတ်မှတ်ရန် ကြိုတင်လိုအပ်ချက်များ၊ အကျဉ်းချုပ်လမ်းညွှန်၊ FAQ နှင့် လေ့လာမှုလမ်းညွှန်တို့ကို GA workflow နှင့် ကိုက်ညီအောင် ပြင်ဆင်ထားသည်။ အလိုအလျောက်ထုတ်လုပ်ထားသော ဘာသာပြန်များကို ကိုယ်တိုင်မပြင်ဆင်ထားပါ။

#### သုံးသပ်မှုအကျယ်အဝန်း
- GA ကြေညာချက်၊ ချိတ်ဆက်ထားသော Microsoft Learn လမ်းညွှန်နှင့် upstream နမူနာဖွဲ့စည်းပုံတို့ကို အခြေခံထားသည်။ Azure ပေါ်တွင် တကယ်တမ်း provisioning၊ deployment၊ model invocation သို့မဟုတ် evaluation မလုပ်ခဲ့ပါ။
- Bundle ကို GA အဖြစ်ရရှိနိုင်ခြင်းသည် ရွေးချယ်နိုင်သော လုပ်ဆောင်ချက်၊ သီးခြား extension သို့မဟုတ် SDK အားလုံး GA ဖြစ်ကြောင်း မဆိုလိုသကဲ့သို့ ဥပမာများကို ထုတ်လုပ်ရေးတွင် အသုံးပြုရန် သင့်လျော်ကြောင်းလည်း အတည်မပြုပါ။

### [v3.24.0]- 2026-11-04

#### ပြင်ဆင်ပြီး
- အင်္ဂလိပ်သင်တန်းလမ်းညွှန်၊ ရွှေ့ထားသော စာမျက်နှာလမ်းကြောင်းများ၊ ပျောက်နေသော anchor များနှင့် အသုံးမပြုတော့သော ပြင်ပကိုးကားချက်များကို ပြုပြင်ခဲ့သည်။ ၎င်းတွင် Chapter 2 ရှိ production AI လမ်းညွှန်သို့ ချိတ်ဆက်ထားသော link လည်း ပါဝင်သည်။
- လက်ရှိလမ်းညွှန်ချက်များကို ထုတ်ဝေထားသော AZD 1.37.2၊ agents 1.0.0-beta.23 နှင့် evaluations 1.0.0-beta.2 တို့နှင့် နှိုင်းယှဉ်သုံးသပ်ခဲ့သည်။ သီးခြား `azd ai eval` workflow နှင့် optimization ဖွဲ့စည်းပုံ migration ကို မှတ်တမ်းတင်ခဲ့သည်။
- မပံ့ပိုးသော CLI flag များ၊ authentication ကန့်သတ်ချက်များ၊ စာသားအဖြစ်သိမ်းဆည်းထားသော environment/secret လမ်းညွှန်ချက်များ၊ infrastructure အပ်ဒိတ်များ၊ model ဖွဲ့စည်းသတ်မှတ်မှုနှင့် ဖျက်ဆီးနိုင်သော recovery ဥပမာများကို ပြင်ဆင်ခဲ့သည်။
- လက်ရှိ AI Agents နမူနာနှင့် ကိုက်ညီအောင် အလုပ်ရုံဆွေးနွေးပွဲကို အပ်ဒိတ်လုပ်ခဲ့ပြီး အမှန်တကယ်အသုံးပြုသော hook များ၊ ဖွဲ့စည်းသတ်မှတ်မှုအတွက် ထည့်သွင်းတန်ဖိုးများ၊ evaluation စမ်းသပ်မှုများ၊ red-teaming စတင်ရာနေရာများနှင့် observability တို့ ပါဝင်သည်။
- နမူနာအကောင်အထည်ဖော်မှုဆိုင်ရာ အဆိုများကို ပြင်ဆင်ပြီး ဆက်စပ်အက်ပ်လီကေးရှင်း/infrastructure/ဖွဲ့စည်းသတ်မှတ်မှု ပြဿနာများကို ပြင်ဆင်ခဲ့သည်။ Retail ဗိသုကာဆိုင်ရာ အကြောင်းအရာကို အပြည့်အဝအလုပ်လုပ်သော အက်ပ်လီကေးရှင်းတစ်ခုနှင့် တိတိကျကျ ခွဲခြားဖော်ပြထားသည်။
- CodeQL language matrix ကို ပြန်လည်ထည့်သွင်းပြီး dev container အတွက် ပံ့ပိုးထားသော Node.js 24 ကို ရွေးချယ်ကာ ဗားရှင်းစစ်ဆေးသည့် command များ မအောင်မြင်ပါက setup validator များက ထိုအကြောင်းကို ပြသစေခဲ့သည်။

#### ထည့်သွင်းခဲ့သည်
- အင်္ဂလိပ်ဘာသာသာပါဝင်သော အော့ဖ်လိုင်း link/anchor စစ်ဆေးကိရိယာ၊ regression စမ်းသပ်မှုများနှင့် strict mode ဖြင့် အလုပ်ရုံဆွေးနွေးပွဲကိုလည်း တည်ဆောက်ပေးသော documentation workflow တစ်ခု။ အလိုအလျောက်ထုတ်လုပ်ထားသော ဘာသာပြန်များနှင့် ဘာသာပြန်ထားသော ပုံများကို ဖယ်ထုတ်ထားသည်။

#### အတည်ပြုမှုအကျယ်အဝန်း
- Source၊ syntax၊ ဖွဲ့စည်းပုံ၊ စက်တွင်းလုပ်ဆောင်ပုံနှင့် network link စစ်ဆေးမှုများက Azure တွင် တကယ် deploy လုပ်နိုင်မှု၊ quota၊ RBAC၊ ဒေသအလိုက် model ရရှိနိုင်မှု၊ ငွေတောင်းခံမှု၊ လုံခြုံရေးစည်းမျဉ်းလိုက်နာမှု သို့မဟုတ် ထုတ်လုပ်ရေးအဆင်သင့်ဖြစ်မှုတို့ကို အတည်မပြုပါ။
- အောက်ပါမှတ်တမ်းဟောင်းများသည် သမိုင်းမှတ်တမ်းများသာဖြစ်ပြီး လက်ရှိ command သို့မဟုတ် release ညွှန်ကြားချက်များ မဟုတ်ပါ။

### [v3.23.0] - 2026-07-13

#### AZD 1.27.1 အပ်ဒိတ်- ဗားရှင်းများ၏ လက်ရှိအခြေအနေကို အပ်ဒိတ်လုပ်ခြင်း
**ဤဗားရှင်းတွင် သင်တန်းကို အောက်ပါတို့နှင့် ပြန်လည်အတည်ပြုထားသည်- `azd` `1.27.1` (2026 ခုနှစ် ဇူလိုင်လ၏ နောက်ဆုံးတည်ငြိမ်သော release) နှင့် လက်ရှိ preview AI agent extension `azure.ai.agents` `1.0.0-beta.5`တို့နှင့် ကိုက်ညီကြောင်း ပြန်လည်စစ်ဆေးပြီး 1.26.0၊ 1.27.0 နှင့် 1.27.1 release များပြီးနောက် “validated against” banner အားလုံးကို အပ်ဒိတ်လုပ်ထားသည်.**

#### ပြောင်းလဲမှုများ
- **✅ အတည်ပြုမှုအခြေခံကို အပ်ဒိတ်လုပ်ခဲ့သည်** မှ `azd 1.25.6` (2026 ခုနှစ် ဇွန်လ) သို့ `azd 1.27.1` (2026 ခုနှစ် ဇူလိုင်လ) ပင်မ README၊ အခန်းအားလုံး၏ README၊ Chapter 1 dev-container သင်ခန်းစာတို့တွင် (သတ်မှတ်ထားသော ဗားရှင်းအသုံးပြုသည့် ဥပမာများအပါအဝင်)Chapter 4 custom-template သင်ခန်းစာ၊ Chapter 5 multi-agent သင်ခန်းစာနှင့် အလုပ်ရုံဆွေးနွေးပွဲစာရွက်စာတမ်းများတွင်
- **🤖 Chapter 2 ၏ အခြေခံအချက်များကို အပ်ဒိတ်လုပ်ခဲ့သည်** မှ `azd 1.23.12` (2026 ခုနှစ် မတ်လ) သို့ `azd 1.27.1` တွင် `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`နှင့် `microsoft-foundry-integration.md`အတည်ပြုမှုမှတ်စု၏ ရက်စွဲများကို 2026-07-13 သို့ အပ်ဒိတ်လုပ်ခဲ့သည်
- **🧩 AI agent extension ကို ဗားရှင်းမြှင့်တင်ခဲ့သည်** မှ `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` လက်ရှိ `1.0.0-beta.5` release သို့ Chapter 2 README နှင့် `agents.md`
- **🧪 အလုပ်ရုံဆွေးနွေးပွဲ အတည်ပြုမှုနမူနာ** (`azd version` အထွက်) ကို အပ်ဒိတ်လုပ်ခဲ့သည် `1.27.1`

#### သက်ဆိုင်ရာ azd release များအကြောင်း မှတ်စုများ (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** Flex Consumption ပေါ်ရှိ Azure Functions အတွက် Go ပံ့ပိုးမှု၊ `azd config sub-filter` tenant တစ်ခုချင်းစီအလိုက် subscription စစ်ထုတ်မှုများ၊ ကိုယ်တိုင်ပါဝင်သော extension bundle များ (`azd x pack --bundle`)နှင့် `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** Azure AI Foundry project များကို model လုပ်နိုင်ခြင်း/agents များကို တိုက်ရိုက် `azure.yaml` (Bicep မလိုသော/Terraform မလိုသော init)App Service အတွက် container deployment ပံ့ပိုးမှု (`host: appservice` + `language: docker`)တိုက်ရိုက် `-s/--source` အတွက် `azd extension` command များနှင့် `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` flag `azd extension install`အတွက် မူရင်းအတိုင်း catalog မှ ဖယ်ထုတ်ထားသော အသုံးမပြုတော့သည့် model များ/quota prompt များ၊ ချို့ယွင်းချက်ပြင်ဆင်မှုများစွာ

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

#### အစပြုသူများအတွက် လိုအပ်ချက်ဖြည့်စွက်ခြင်း #2: Template ရေးသားခြင်း၊ Dev Container၊ Pulumi၊ Azure DevOps၊ Service Principal များနှင့် အခြားအကြောင်းအရာများ
**ဤဗားရှင်းတွင် azd-coverage ဆန်းစစ်မှုမှ တွေ့ရှိခဲ့သော ကျန်ရှိသည့် အလယ်အလတ်အဆင့် လိုအပ်ချက်များကို ဖြည့်ဆည်းထားသည်- ကိုယ်ပိုင် template ရေးသား၍ ထုတ်ဝေခြင်း၊ ပြန်လည်တည်ဆောက်နိုင်သော dev-container/Codespaces ပတ်ဝန်းကျင်များ၊ Pulumi infrastructure provider၊ Azure DevOps CI/CD လမ်းညွှန်၊ service-principal authentication နှင့် host ရွေးချယ်မှုဆိုင်ရာ လမ်းညွှန်ချက် (AKS/Spring Apps), `azd restore`/`azd package` ရှင်းလင်းချက်များ၊ hook အမှားကိုင်တွယ်မှုနှင့် အဖွဲ့လိုက်/မျှဝေသုံးစွဲသော ပတ်ဝန်းကျင်ဆိုင်ရာ လုပ်ထုံးလုပ်နည်းများ.**

#### ထည့်သွင်းခဲ့သည်
- **🧱 Chapter 4 သင်ခန်းစာအသစ်** `docs/chapter-04-infrastructure/custom-templates.md` — ကိုယ်ပိုင် azd template ရေးသားခြင်း- လိုအပ်သော ဖွဲ့စည်းပုံ (`azure.yaml`, `infra/`, `src/`)၊ `metadata.template` field၊ infrastructure ကို သတ်မှတ်ချက်အလိုက် ပြောင်းလဲသတ်မှတ်ခြင်းနှင့် `uniqueString()` resource token နှင့် `azd-env-name` tag ကို အသုံးပြုခြင်း၊ စက်တွင်းတွင် စမ်းသပ်ခြင်း `azd init --template <local-path>`၊ GitHub တွင် ထုတ်ဝေခြင်းနှင့် Awesome AZD gallery သို့ တင်သွင်းခြင်း
- **📦 Chapter 1 သင်ခန်းစာအသစ်** `docs/chapter-01-foundation/dev-containers.md` — Dev Container နှင့် GitHub Codespaces ဖြင့် ပြန်လည်တည်ဆောက်နိုင်သော azd ပတ်ဝန်းကျင်များ- အနည်းဆုံး `.devcontainer/devcontainer.json` တရားဝင် `ghcr.io/azure/azure-dev/azd` feature၊ ဘာသာစကားအလိုက် feature များ၊ `docker-in-docker` container host များအတွက် `azd auth login --use-device-code` နှင့် အဝေးမှ sign-in ဝင်ရန်အတွက်
- **🧩 azd နှင့် Pulumi** ကဏ္ဍကို `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`တွင် ထည့်သွင်းခဲ့သည်၊ Pulumi folder ဖွဲ့စည်းပုံ၊ azd ပတ်ဝန်းကျင်များနှင့် ချိတ်ဆက်ထားသော stack များ၊ လိုအပ်သော output များ/tagging နှင့် တူညီသော `azd up` / `azd down` workflow
- **🎯 Host ရွေးချယ်မှုဆိုင်ရာ လမ်းညွှန်ချက်** ကို `docs/chapter-04-infrastructure/provisioning.md` တွင် ထည့်သွင်းခဲ့သည်— စတင်သူများအတွက် နားလည်လွယ်သော `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`နှင့် `springapp`နှိုင်းယှဉ်ချက်၊ AKS သို့မဟုတ် Azure Spring Apps ကို မည်သည့်အခါ ရွေးချယ်သင့်ကြောင်း လမ်းညွှန်ချက်များနှင့်အတူ
- **🛠️ Azure DevOps CI/CD လမ်းညွှန်** ကို `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`တွင် ထည့်သွင်းခဲ့သည်၊ workload identity federation ပါဝင်သော service connection (OIDC)၊ အလိုအလျောက်ထုတ်ပေးသော `azure-dev.yml`နှင့် variable group သတ်မှတ်ခြင်း
- **🔑 Service Principal များ (ပုံစံ 4)** တွင် ထည့်သွင်းခဲ့သည် `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`၊ အပြန်အလှန်လုပ်ဆောင်မှုမလိုသော `azd auth login` client secret နှင့် federated/OIDC အထောက်အထားများ၊ မည်သည့်အခါ အသုံးပြုရန်နှင့် အထောက်အထားများကို လုံခြုံစွာသိမ်းဆည်းခြင်း
- **🪝 Hook အမှားကိုင်တွယ်မှု** အပိုင်းကို `docs/chapter-04-infrastructure/deployment-guide.md` တွင် ထည့်သွင်းခဲ့သည်— exit code များနှင့် `set -e`, `continueOnError`၊ သီးခြားစီ hook စမ်းသပ်ခြင်း `azd hooks run`၊ OS အလိုက် shell များနှင့် `--debug`
- **👥 အဖွဲ့လိုက် / မျှဝေသုံးစွဲသော ပတ်ဝန်းကျင်များ** ကဏ္ဍကို `docs/chapter-03-configuration/configuration.md` တွင် ထည့်သွင်းခဲ့သည်— မည်သည့်အရာများကို `.azure/`တွင် ထားရှိရမည်၊ gitignore လုပ်ရမည့်အရာများ၊ developer တစ်ဦးချင်းစီ၏ ပတ်ဝန်းကျင်များ၊ `azd env list`/`select`နှင့် CI တွင် ပတ်ဝန်းကျင်တန်ဖိုးများ ပေးသွင်းခြင်း/CD
- **🧰 `azd restore` ထပ်မံဖြည့်စွက်ထားပြီး `azd package`** ရှင်းလင်းချက်များကို `resources/cheat-sheet.md` — deployment မလုပ်ဘဲ dependency များကို ပြန်လည်ရယူပြီး deploy လုပ်နိုင်သော artifact တစ်ခု တည်ဆောက်ခြင်း

#### ပြင်ဆင်ထားသည်
- **🧭 အခန်း ၄ သင်ခန်းစာဇယား** “ကိုယ်ပိုင် Template ဖန်တီးခြင်း” သင်ခန်းစာအသစ် ထည့်သွင်းရန် အပ်ဒိတ်လုပ်ထားသည် (သင်ခန်းစာ ၃)
- **🧭 အခန်း ၁ သင်ခန်းစာဇယား** “Dev Containers နှင့် Codespaces” သင်ခန်းစာအသစ် ထည့်သွင်းရန် အပ်ဒိတ်လုပ်ထားသည် (သင်ခန်းစာ ၅)၊ လမ်းညွှန်မှု footer များကို ချိတ်ဆက်ထားသည် `bring-your-own-app.md` နှင့် `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### Beginner များအတွက် လက်တွေ့ Multi-Agent သင်ခန်းစာ၊ “ကိုယ်ပိုင် App ယူလာပါ”၊ Terraform နှင့် CI/CD လမ်းညွှန်
**လက်တွေ့သင်ခန်းစာအသစ် နှစ်ခု ထည့်သွင်းခြင်းဖြင့် Beginner များအတွက် ပြည့်စုံသော လမ်းညွှန်တွင် အကြီးမားဆုံး လိုအပ်ချက်များကို ဖြည့်ဆည်းထားသည် (deploy လုပ်နိုင်သော multi-agent လမ်းညွှန်တစ်ခုနှင့် ရှိပြီးသား app တစ်ခုထဲသို့ azd ထည့်သွင်းခြင်း)အပြင် beginner များအတွက် အဆင်ပြေသော hooks မိတ်ဆက်၊ azd နှင့် Terraform အပိုင်း၊ GitHub Actions pipeline ကို အဆင့်ဆင့်လမ်းညွှန်ချက်၊ preview extension အသစ်များအကြောင်း ရှင်းလင်းချက်နှင့် deployment အောင်မြင်ကြောင်း အတည်ပြုရန် စစ်ဆေးစာရင်းတို့ ပါဝင်သည်.**

#### ထည့်သွင်းထားသည်
- **🤝 အခန်း ၅ သင်ခန်းစာအသစ်** `docs/chapter-05-multi-agent/multi-agent-basics.md` — လက်တွေ့လုပ်ဆောင်ရပြီး deploy လုပ်နိုင်သော agent နှစ်ခုပါ လမ်းညွှန် (orchestrator + specialist များ) တကယ့် template တစ်ခုကို အသုံးပြု၍ (`contoso-creative-writer`)၊ multi-agent ကို မည်သည့်အခါ အသုံးပြုရမည်၊ `azd up` လုပ်ငန်းစဉ်၊ deploy လုပ်ထားသော resource များကို နားလည်ခြင်း၊ agent အချင်းချင်း tracing လုပ်ခြင်း၊ စိတ်ကြိုက်ပြင်ဆင်ခြင်းနှင့် ရှင်းလင်းဖယ်ရှားခြင်းတို့ကို အကျုံးဝင်စေသည်
- **📦 အခန်း ၁ သင်ခန်းစာအသစ်** `docs/chapter-01-foundation/bring-your-own-app.md` — ရှိပြီးသား project တစ်ခုထဲသို့ azd ထည့်သွင်းပုံ၊ `azd init` (“လက်ရှိ directory ထဲက code ကို အသုံးပြုပါ”)ကို နားလည်ခြင်း `azure.yaml` နှင့် `infra/`, `azd infra generate`၊ host ကို ရှာဖွေသတ်မှတ်ခြင်းနှင့် `azd up`
- **🌐 azd နှင့် Terraform** အပိုင်းကို `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` config၊ `.tf` folder ဖွဲ့စည်းပုံ၊ လိုအပ်သော `AZURE_*` output များနှင့် `azd-env-name` tagging အပြင် တူညီသော `azd up` / `azd down` လုပ်ငန်းစဉ် (Terraform ကို ပံ့ပိုးသည်ဟု ဆိုထားသော်လည်း Bicep ကိုသာ ပြသထားခဲ့သည့် လိုအပ်ချက်ကို ဖြည့်ဆည်းပေးသည်)
- **⚙️ GitHub Actions ကို အဆင့်ဆင့် လမ်းညွှန်ခြင်း** တွင် `docs/chapter-08-production/production-ai-practices.md` — GitHub repo မှ အလိုအလျောက် deploy လုပ်ခြင်းအထိ៖ `azd pipeline config`၊ OIDC federated credential များ (သိမ်းဆည်းထားသော secret များမလိုအပ်ခြင်း)၊ ထုတ်ပေးထားသော `azure-dev.yml`နှင့် secret နှင့် variable ဆိုင်ရာ လမ်းညွှန်ချက်များ
- **🪝 Beginner များအတွက် “hooks ကို အသစ်စတင်လေ့လာသူလား” မိတ်ဆက်** တွင် `docs/chapter-04-infrastructure/deployment-guide.md` — hook ဆိုတာဘာလဲ၊ hook အဆင့်များဇယား၊ ပထမဆုံး အခြေခံ hook တစ်ခုနှင့် hook များကို ကိုယ်တိုင် run လုပ်ပုံ၊ `azd hooks run`
- **✅ "Deployment ကို အတည်ပြုပါ” စစ်ဆေးစာရင်း** ၏ အဆင့် ၅ တွင် `docs/chapter-01-foundation/first-project.md` — smoke test၊ health endpoint စစ်ဆေးခြင်းနှင့် အောင်မြင်မှုသတ်မှတ်ချက်များကို တိတိကျကျ ဖော်ပြခြင်း
- **🧩 preview extension အသစ်များအကြောင်း ရှင်းလင်းချက်** `azure.ai.skills` နှင့် `azure.ai.connections` (၎င်းတို့သည် ဘာတွေလဲ၊ မည်သည့်အခါ အသုံးပြုသင့်သလဲ) တွင် `docs/chapter-08-production/production-ai-practices.md`

#### ပြင်ဆင်ထားသည်
- **🧭 အခန်း ၅ သင်ခန်းစာဇယား** ပြင်ဆင်ထားသည်- `multi-agent-basics.md` ယခု သင်ခန်းစာ ၁ ဖြစ်သည် (လက်တွေ့လုပ်ဆောင်ရသည့် တစ်ခုတည်းသော သင်ခန်းစာ)၊ သင်ခန်းစာ ၂ သည် အခန်း ၆ တွင်ပါဝင်ပြီး Retail scenario သည် command တစ်ခုတည်းဖြင့် အသုံးပြုနိုင်သော template မဟုတ်ဘဲ architecture blueprint ဖြစ်ကြောင်း တိတိကျကျ ဖော်ပြထားသည်
- **🧭 အခန်း ၁ သင်ခန်းစာဇယား** “ကိုယ်ပိုင် App ယူလာပါ” သင်ခန်းစာအသစ်ကို ယခု ထည့်သွင်းထားသည် (သင်ခန်းစာ ၄)
- **🔗 လမ်းညွှန်မှု footer များ** အပ်ဒိတ်လုပ်ထားသည်- `first-project.md` ရှေ့ဆက်သို့ လင့်ခ်ချိတ်ထားပြီး `bring-your-own-app.md`

#### ပြင်ဆင်ထားသည်
- **🧱 Terraform ကို ပံ့ပိုးသည်ဟုဆိုထားသော်လည်း ပြသမထားခဲ့သည့် လိုအပ်ချက်ကို ဖြည့်ဆည်းထားသည်** — သင်တန်းတွင် ယခင်က Terraform ပံ့ပိုးမှုကို ဖော်ပြခဲ့သော်လည်း ၎င်းကို မပြသခဲ့ပါ
- **🔀 အခန်း ၅ အတွင်းရှိ မှားယွင်းစေသော အပြန်အလှန်လင့်ခ်များကို ပြင်ဆင်ထားသည်** အမှန်တကယ်တွင် architecture blueprint သာရှိသော်လည်း multi-agent အကောင်အထည်ဖော်မှု အပြည့်အစုံရှိသကဲ့သို့ အဓိပ္ပာယ်ရစေခဲ့သည်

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

#### AZD 1.25.6 အပ်ဒိတ်၊ Agent Lifecycle Command များ အပြည့်အစုံနှင့် Aspire အမည်ပြောင်းလဲမှု
**ဤဗားရှင်းတွင် သင်တန်းကို ပြန်လည်စစ်ဆေးအတည်ပြုထားသည် `azd` `1.25.6` (၂၀၂၆ ဇွန်လ) နှင့် `azure.ai.agents` `0.1.40-preview` extension တို့နှင့် ကိုက်ညီကြောင်း၊ AI လမ်းညွှန်ချက်များကို “agent တစ်ခု scaffold လုပ်ခြင်း” မှ agent lifecycle တစ်ခုလုံးအထိ တိုးချဲ့ထားသည် (test → evaluate → optimize → inspect → delete)၊ အသစ်ဖြစ်သော `azure.ai.skills` နှင့် `azure.ai.connections` preview extension များကို ဖော်ပြထားပြီး “.NET Aspire” → “Aspire” ထုတ်ကုန်အမည် ပြောင်းလဲမှုကို မှတ်သားထားသည်.**

#### ထည့်သွင်းထားသည်
- **🔁 Agent lifecycle ကို အပြည့်အဝ လွှမ်းခြုံထားခြင်း** စာရွက်စာတမ်းများတစ်လျှောက် Beginner များနှင့် AI engineer များအတွက်-
  - `docs/chapter-01-foundation/azd-basics.md` — Lifecycle ဇယား (scaffold → test → measure → improve → inspect → clean up) Extensions နှင့် AI Commands အပိုင်းတွင် ထည့်သွင်းထားသည်
  - `docs/chapter-08-production/production-ai-practices.md` — အောက်ပါတို့ကို အကျုံးဝင်သည့် “Agent Lifecycle ကို စီမံခန့်ခွဲခြင်း” အပိုင်းအသစ် `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`နှင့် `delete --force`
  - `resources/cheat-sheet.md` — AI Agent Commands ကို အောက်ပါတို့ဖြင့် တိုးချဲ့ထားသည် `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`နှင့် `delete --force`
- **🧩 Preview extension အသစ်များ** မှတ်တမ်းတင်ထားသည်- `azure.ai.skills` (ပြန်လည်အသုံးပြုနိုင်သော agent skill များ) နှင့် `azure.ai.connections` (Foundry ချိတ်ဆက်မှုများ) extension ဇယားနှင့် cheat sheet တွင် ထည့်သွင်းထားသည်
- **⏱️ တုံ့ပြန်ချိန်ဆိုင်ရာ လမ်းညွှန်ချက်** — `azd ai agent invoke` ဥပမာများတွင် စုစုပေါင်း latency နှင့် ပထမ byte ရောက်ရှိချိန်ကို ဖော်ပြကြောင်း ယခု မှတ်သားထားသည်
- **📌 ဗားရှင်း banner** root README တွင် သင်ယူသူများကို ညွှန်ပြထားသည် `azd version` နှင့် `azd upgrade`

#### ပြင်ဆင်ထားသည်
- **✅ အတည်ပြုစစ်ဆေးမှု အခြေခံအချက်အလက်ကို အပ်ဒိတ်လုပ်ထားသည်** မှ `azd 1.23.12` (၂၀၂၆ မတ်လ) သို့ `azd 1.25.6` (၂၀၂၆ ဇွန်လ) အခန်းအားလုံး၏ README ဖိုင်များနှင့် workshop စာရွက်စာတမ်းများတစ်လျှောက်
- **🤖 အခန်း ၂ extension မှတ်စု** မှ အပ်ဒိတ်လုပ်ထားသည် `azure.ai.agents` `0.1.18-preview` သို့ `0.1.40-preview`
- **🧪 Workshop အတည်ပြုစစ်ဆေးမှု ဥပမာ** (`azd version` output) သို့ အပ်ဒိတ်လုပ်ထားသည် `1.25.6`
- **🧭 README “ယနေ့ azd တွင် ဘာအသစ်ရှိသလဲ”"** agent lifecycle အစအဆုံး၊ AI extension အသစ်များနှင့် မကြာသေးမီက အသုံးပြုရလွယ်ကူမှုဆိုင်ရာ ပြင်ဆင်ချက်များကို အဓိကဖော်ပြရန် ပြန်လည်ပြင်ဆင်ထားသည် (`azd init` idempotency၊ `azd auth login` သက်တမ်းကုန်နေသော token များကို ရှင်းလင်းခြင်း၊ `azd tool` ပထမအကြိမ်အသုံးပြုမှု prompt)
- **📖 အခန်း ၂ agents.md (ရွေးချယ်စရာ ၄)** ယခု သင်ယူသူများကို deploy ပြီးနောက် lifecycle command များဆီသို့ ညွှန်ပြထားပြီး `azd up`

#### ပြင်ဆင်ထားသည်
- **🏷️ ထုတ်ကုန်အမည်** — Aspire အမည်ပြောင်းလဲမှု မှတ်စု ထည့်သွင်းထားသည် (“.NET Aspire” ကို ယခု “Aspire” ဟုသာ ခေါ်ဆိုသည်); azd ၏ Aspire ပံ့ပိုးမှုမှာ မပြောင်းလဲပါ
- **🔎 Live release အတည်ပြုစစ်ဆေးမှု** Azure Developer CLI release feed နှင့် တိုက်ဆိုင်စစ်ဆေးအတည်ပြုထားသည်- တည်ငြိမ်သော CLI `1.25.6` (2026-06-12) နှင့် `azure.ai.agents` `0.1.40-preview` (2026-06-15)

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

#### Beginner မိတ်ဆက်ရှင်းလင်းချက်၊ Setup အတည်ပြုစစ်ဆေးမှုနှင့် AZD Command များ နောက်ဆုံးပြင်ဆင်မှု
**ဤဗားရှင်းသည် AZD 1.23 အတည်ပြုစစ်ဆေးမှုအပြီး Beginner များကို အဓိကထားသော စာရွက်စာတမ်းပြင်ဆင်မှုကို ဆက်လက်လုပ်ဆောင်ထားသည်- AZD ကို ဦးစားပေးသော authentication လမ်းညွှန်ချက်ကို ရှင်းလင်းစေခြင်း၊ စက်တွင်း setup ကို အတည်ပြုစစ်ဆေးရန် script များ ထည့်သွင်းခြင်း၊ အဓိက command များကို AZD CLI တိုက်ရိုက်အသုံးပြု၍ စစ်ဆေးခြင်းနှင့် changelog အပြင်ဘက်ရှိ ခေတ်မမီတော့သော အင်္ဂလိပ်ရင်းမြစ် command ကိုးကားချက်များကို နောက်ဆုံးဖယ်ရှားခြင်းတို့ ပါဝင်သည်.**

#### ထည့်သွင်းထားသည်
- **🧪 Beginner setup အတည်ပြုစစ်ဆေးရေး script များ** အောက်ပါတို့နှင့်အတူ `validate-setup.ps1` နှင့် `validate-setup.sh` သင်ခန်းစာ ၁ ကို မစတင်မီ လိုအပ်သော tool များရှိကြောင်း သင်ယူသူများ အတည်ပြုနိုင်ရန်
- **✅ အစပိုင်း setup အတည်ပြုစစ်ဆေးမှု အဆင့်များ** root README နှင့် အခန်း ၁ README တွင်၊ မဖြည့်ဆည်းရသေးသော လိုအပ်ချက်များကို ကြိုတင်သိရှိနိုင်ရန် `azd up`

#### ပြင်ဆင်ထားသည်
- **🔐 Beginner များအတွက် authentication လမ်းညွှန်ချက်** ယခု အမြဲတမ်း သတ်မှတ်ထားသည် `azd auth login` ကို AZD workflow များအတွက် အဓိကနည်းလမ်းအဖြစ်၊ `az login` Azure CLI command များကို တိုက်ရိုက်အသုံးပြုသည့်အခါမှသာ ရွေးချယ်နိုင်သောနည်းလမ်းအဖြစ် ဖော်ပြထားသည်
- **📚 အခန်း ၁ မိတ်ဆက်အစီအစဉ်** ယခု installation၊ authentication နှင့် ပထမဆုံး deployment အဆင့်များမတိုင်မီ စက်တွင်း setup ကို အတည်ပြုရန် သင်ယူသူများကို ညွှန်ပြထားသည်
- **🛠️ Validator မက်ဆေ့ချ်များ** AZD တစ်ခုတည်းသုံးသော Beginner လမ်းကြောင်းအတွက် တားဆီးနိုင်သော လိုအပ်ချက်များနှင့် ရွေးချယ်နိုင်သည့် Azure CLI သတိပေးချက်များကို ယခု ရှင်းလင်းစွာ ခွဲခြားထားသည်
- **📖 Configuration၊ troubleshooting နှင့် ဥပမာစာရွက်စာတမ်းများ** ယခင်က အကြောင်းအရာမရှင်းဘဲ ဖော်ပြခဲ့သည့်နေရာများတွင် မဖြစ်မနေလိုအပ်သော AZD authentication နှင့် ရွေးချယ်နိုင်သော Azure CLI sign-in ကို ယခု ခွဲခြားဖော်ပြထားသည်

#### ပြင်ဆင်ထားသည်
- **📋 ကျန်ရှိနေသေးသော အင်္ဂလိပ်ရင်းမြစ် command ကိုးကားချက်များ** cheat sheet ရှိ `azd config show` နှင့် `azd monitor --overview` Azure Portal ခြုံငုံသုံးသပ်ချက် လမ်းညွှန်ချက်ကို ရည်ညွှန်းသည့်နေရာရှိ command များအပါအဝင် လက်ရှိ AZD ပုံစံများသို့ အပ်ဒိတ်လုပ်ထားသည်
- **🧭 အခန်း ၁ ရှိ Beginner များအတွက် ဖော်ပြချက်များ** template နှင့် Azure resource အားလုံးတွင် အမှားလုံးဝမရှိခြင်း သို့မဟုတ် rollback လုပ်နိုင်ခြင်းကို အာမခံသည်ဟု မထင်မှတ်စေရန် ပိုမိုသင့်လျော်စွာ ပြင်ဆင်ထားသည်
- **🔎 Live CLI အတည်ပြုစစ်ဆေးမှု** အောက်ပါတို့ကို လက်ရှိ ပံ့ပိုးထားကြောင်း အတည်ပြုထားသည် `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`နှင့် `azd down --force --purge`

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

#### AZD 1.23.12 အတည်ပြုစစ်ဆေးမှု၊ Workshop ပတ်ဝန်းကျင် တိုးချဲ့မှုနှင့် AI Model အပ်ဒိတ်
**ဤဗားရှင်းတွင် စာရွက်စာတမ်းများကို အတည်ပြုစစ်ဆေးထားသည် `azd` `1.23.12`၊ ခေတ်မမီတော့သော AZD command ဥပမာများကို အပ်ဒိတ်လုပ်ထားသည်၊ AI model လမ်းညွှန်ချက်ကို လက်ရှိ default များနှင့် ကိုက်ညီအောင် ပြင်ဆင်ထားသည်၊ workshop ညွှန်ကြားချက်များကို GitHub Codespaces အပြင် dev container နှင့် local clone များကိုပါ ပံ့ပိုးနိုင်ရန် တိုးချဲ့ထားသည်.**

#### ထည့်သွင်းထားသည်
- **✅ အဓိကအခန်းများနှင့် workshop စာရွက်စာတမ်းများတစ်လျှောက် အတည်ပြုစစ်ဆေးမှု မှတ်စုများ** အသစ်သော သို့မဟုတ် အဟောင်း CLI build များကို အသုံးပြုသော သင်ယူသူများအတွက် စမ်းသပ်ထားသည့် AZD အခြေခံဗားရှင်းကို ရှင်းလင်းစွာ ဖော်ပြရန်
- **⏱️ Deployment အချိန်ကုန်ဆုံးမှုဆိုင်ရာ လမ်းညွှန်ချက်** အသုံးပြုသည့် AI app များကို အချိန်ကြာမြင့်စွာ deploy လုပ်ရာတွင် `azd deploy --timeout 1800`
- **🔎 Extension များကို စစ်ဆေးကြည့်ရှုရန် အဆင့်များ** နှင့် `azd extension show azure.ai.agents` AI workflow စာရွက်စာတမ်းများတွင်
- **🌐 Workshop ပတ်ဝန်းကျင်ဆိုင်ရာ လမ်းညွှန်ချက် ပိုမိုကျယ်ပြန့်စွာ ဖော်ပြထားခြင်း** MkDocs ဖြင့် GitHub Codespaces၊ dev container နှင့် local clone များကို အသုံးပြုနိုင်ကြောင်း အကျုံးဝင်သည်

#### ပြင်ဆင်ထားသည်
- **📚 အခန်းမိတ်ဆက် README များ** ယခု အတည်ပြုစစ်ဆေးထားကြောင်း တစ်သမတ်တည်း ဖော်ပြထားသည် `azd 1.23.12` အခြေခံ၊ configuration၊ infrastructure၊ multi-agent၊ pre-deployment၊ troubleshooting နှင့် production အပိုင်းများတစ်လျှောက်
- **🛠️ AZD command ကိုးကားချက်များ** စာရွက်စာတမ်းများတစ်လျှောက် လက်ရှိပုံစံများသို့ အပ်ဒိတ်လုပ်ထားသည်-
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` သို့မဟုတ် `azd env get-value(s)` အခြေအနေအလိုက်
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` Application Insights ခြုံငုံသုံးသပ်ချက်ကို ရည်ညွှန်းသည့်နေရာတွင်
- **🧪 Provision preview ဥပမာများ** ကဲ့သို့ လက်ရှိပံ့ပိုးထားသော အသုံးပြုပုံများသို့ ရိုးရှင်းအောင် ပြင်ဆင်ထားသည် `azd provision --preview` နှင့် `azd provision --preview -e production`
- **🧭 Workshop လုပ်ငန်းစဉ်** ယခု သင်ယူသူများသည် Codespaces၊ dev container သို့မဟုတ် local clone တွင် လက်တွေ့ခန်းများကို ပြီးမြောက်နိုင်ရန် အပ်ဒိတ်လုပ်ထားပြီး Codespaces တစ်ခုတည်းဖြင့်သာ လုပ်ဆောင်နိုင်သည်ဟု မယူဆတော့ပါ
- **🔐 Authentication လမ်းညွှန်ချက်** ယခု ဦးစားပေးအသုံးပြုရန် ဖော်ပြထားသည် `azd auth login` AZD workflow များအတွက်၊ `az login` Azure CLI command များကို တိုက်ရိုက်အသုံးပြုသည့်အခါ ရွေးချယ်နိုင်သောနည်းလမ်းအဖြစ် သတ်မှတ်ထားသည်

#### ပြင်ဆင်ထားသည်
- **🪟 Windows ထည့်သွင်းမှု command များ** လက်ရှိနှင့် ကိုက်ညီအောင် စံပြုထားသည် `winget` တပ်ဆင်မှုလမ်းညွှန်ရှိ package အမည်စာလုံးအကြီးအသေးပုံစံ
- **🐧 Linux ထည့်သွင်းမှု လမ်းညွှန်ချက်** မပံ့ပိုးသော distro သီးသန့် `azd` package manager ညွှန်ကြားချက်များကို ရှောင်ရှားပြီး သင့်လျော်သည့်နေရာတွင် release asset များကို ညွှန်ပြရန် ပြင်ဆင်ထားသည်
- **📦 AI မော်ဒယ် ဥပမာများ** ယခင် ပုံသေသတ်မှတ်ချက်များဖြစ်သော `gpt-35-turbo` နှင့် `text-embedding-ada-002` မှ လက်ရှိဥပမာများဖြစ်သည့် `gpt-4.1-mini`, `gpt-4.1`နှင့် `text-embedding-3-large`
- **📋 ဖြန့်ချိခြင်းနှင့် စစ်ဆေးရှာဖွေခြင်းဆိုင်ရာ အတိုအထွာများ** မှတ်တမ်းများ၊ scripts များနှင့် ပြဿနာဖြေရှင်းခြင်းအဆင့်များတွင် လက်ရှိပတ်ဝန်းကျင်နှင့် အခြေအနေစစ်ဆေးသည့် command များကို အသုံးပြုရန် ပြင်ဆင်ထားသည်
- **⚙GitHub Actions လမ်းညွှန်ချက်** မှ `Azure/setup-azd@v1.0.0` သို့ ပြောင်းလဲမွမ်းမံထားသည် `Azure/setup-azd@v2`
- **🤖 MCP/Copilot သဘောတူခွင့်ပြုချက်ဆိုင်ရာ လမ်းညွှန်ချက်** မှ `azd mcp consent` သို့ ပြောင်းလဲမွမ်းမံထားသည် `azd copilot consent list`

#### တိုးတက်ကောင်းမွန်လာသော
- **🧠 AI အခန်း လမ်းညွှန်ချက်** ယခု preview အပေါ်မူတည်သည့် `azd ai` အပြုအမူ၊ tenant အလိုက် login ဝင်ခြင်း၊ လက်ရှိ extension အသုံးပြုပုံနှင့် မော်ဒယ်ဖြန့်ချိမှုဆိုင်ရာ အကြံပြုချက်အသစ်များကို ပိုမိုရှင်းလင်းစွာ ဖော်ပြထားသည်
- **🧪 အလုပ်ရုံဆွေးနွေးပွဲ လမ်းညွှန်ချက်များ** ယခု လက်တွေ့လေ့ကျင့်ခန်းများအတွက် ပိုမိုလက်တွေ့ကျသော ဗားရှင်းဥပမာများနှင့် ပိုမိုရှင်းလင်းသော ပတ်ဝန်းကျင်တပ်ဆင်မှု အသုံးအနှုန်းများကို အသုံးပြုထားသည်
- **📈 ထုတ်လုပ်မှုနှင့် ပြဿနာဖြေရှင်းခြင်းဆိုင်ရာ စာရွက်စာတမ်းများ** ယခု လက်ရှိစောင့်ကြည့်မှု၊ အစားထိုးမော်ဒယ်နှင့် ကုန်ကျစရိတ်အဆင့် ဥပမာများနှင့် ပိုမိုကိုက်ညီလာသည်

#### ပြင်ဆင်ထားသော ဖိုင်များ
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

#### AZD AI CLI command များ၊ အကြောင်းအရာစစ်ဆေးခြင်းနှင့် Template တိုးချဲ့ခြင်း
**ဤဗားရှင်းတွင် ထည့်သွင်းထားသည်မှာ `azd ai`, `azd extension`နှင့် `azd mcp` AI ဆိုင်ရာ အခန်းအားလုံးတွင် command များကို ထည့်သွင်းဖြည့်စွက်ထားပြီး agents.md ရှိ ပျက်နေသောလင့်ခ်များနှင့် အသုံးမပြုတော့သော ကုဒ်များကို ပြင်ဆင်ထားသည်။ cheat sheet ကို အပ်ဒိတ်လုပ်ထားပြီး အတည်ပြုထားသော ဖော်ပြချက်များနှင့် Azure AI AZD template အသစ်များဖြင့် Example Templates အပိုင်းကို ပြန်လည်ပြင်ဆင်ထားသည်.**

#### ထည့်သွင်းထားသည်
- **🤖 AZD AI CLI အကြောင်းအရာ** ဖိုင် ၇ ဖိုင်တွင် (ယခင်က အခန်း ၈ တွင်သာ ပါဝင်ခဲ့သည်):
  - `docs/chapter-01-foundation/azd-basics.md` — `azd extension`, `azd ai agent init`နှင့် `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` — ရွေးချယ်မှု ၄ - `azd ai agent init` နှိုင်းယှဉ်ဇယားဖြင့် (template နှင့် manifest ချဉ်းကပ်ပုံ)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` — “Foundry အတွက် AZD Extensions” နှင့် “Agent ကို ဦးစားပေးသော ဖြန့်ချိမှု” အပိုင်းခွဲများ
  - `docs/chapter-05-multi-agent/README.md` — Quick Start တွင် template နှင့် manifest အခြေပြု ဖြန့်ချိမှုနည်းလမ်း နှစ်မျိုးလုံးကို ပြသထားသည်
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — Deploy အပိုင်းတွင် ယခု ပါဝင်လာသည်မှာ `azd ai agent init` ရွေးချယ်မှု
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` — “စစ်ဆေးရှာဖွေရန် AZD AI Extension command များ” အပိုင်းခွဲ
  - `resources/cheat-sheet.md` — “AI နှင့် Extension command များ” အပိုင်းအသစ်တွင် ပါဝင်သည်မှာ `azd extension`, `azd ai agent init`, `azd mcp`နှင့် `azd infra generate`
- **📦 AZD AI ဥပမာ template အသစ်များ** အတွင်းရှိ `microsoft-foundry-integration.md`:
  - **azure-search-openai-demo-csharp** Blazor WebAssembly၊ Semantic Kernel နှင့် အသံစကားပြော ပံ့ပိုးမှုပါဝင်သည့် .NET RAG chat
  - **azure-search-openai-demo-java** ACA နှင့် Langchain4J ကို အသုံးပြုသည့် Java RAG chat/AKS ဖြန့်ချိမှု ရွေးချယ်စရာများ
  - **contoso-creative-writer** Azure AI Agent Service၊ Bing Grounding နှင့် Prompty ကို အသုံးပြုသည့် agent အများအပြားပါ ဖန်တီးမှုစာရေးအက်ပ်
  - **serverless-chat-langchainjs** Azure Functions + LangChain.js + Cosmos DB ကို အသုံးပြုသည့် serverless RAG၊ Ollama local development ပံ့ပိုးမှုပါဝင်သည်
  - **chat-with-your-data-solution-accelerator** စီမံခန့်ခွဲသူ portal၊ Teams ပေါင်းစည်းမှုနှင့် PostgreSQL ပါဝင်သည့် လုပ်ငန်းသုံး RAG accelerator/Cosmos DB ရွေးချယ်စရာများ
  - **azure-ai-travel-agents** .NET၊ Python၊ Java နှင့် TypeScript ဖြင့်ရေးသားထားသော server များပါဝင်သည့် agent အများအပြားအတွက် MCP orchestration ရည်ညွှန်းအက်ပ်
  - **azd-ai-starter** အနည်းဆုံးလိုအပ်ချက်ရှိသော Azure AI အခြေခံအဆောက်အအုံ Bicep starter template
  - **🔗 Awesome AZD AI Gallery လင့်ခ်** — ရည်ညွှန်းထားသည်မှာ [awesome-azd AI gallery](https://azure.github.io/awesome-azd/?tags=ai) (template ၈၀ ကျော်)

#### ပြင်ဆင်ထားသည်
- **🔗 agents.md လမ်းညွှန်မှု**: ယခင်/နောက်သို့ လင့်ခ်များသည် အခန်း ၂ README သင်ခန်းစာအစီအစဉ်နှင့် ကိုက်ညီနေပြီ (Microsoft Foundry ပေါင်းစည်းမှု → Agents → AI မော်ဒယ်ဖြန့်ချိမှု)
- **🔗 agents.md ပျက်နေသောလင့်ခ်များ**: `production-ai-practices.md` ပြင်ဆင်ပြီး `../chapter-08-production/production-ai-practices.md` (ဖြစ်ရပ် ၃ ခု)
- **📦 agents.md အသုံးမပြုတော့သော ကုဒ်**: အစားထိုးထားသည် `opencensus` ဖြင့် `azure-monitor-opentelemetry` + OpenTelemetry SDK
- **🐛 agents.md မမှန်ကန်သော API**: ရွှေ့ပြောင်းထားသည် `max_tokens` မှ `create_agent()` သို့ `create_run()` အဖြစ် `max_completion_tokens`
- **🔢 agents.md token ရေတွက်မှု**: အကြမ်းဖျင်း `len//4` ခန့်မှန်းချက်ကို အစားထိုးထားသည် `tiktoken.encoding_for_model()`
- **azure-search-openai-demo**: ဝန်ဆောင်မှုများကို “Cognitive Search + App Service” မှ “Azure AI Search + Azure Container Apps” သို့ ပြင်ဆင်ထားသည် (မူလ host ကို ၂၀၂၄ အောက်တိုဘာတွင် ပြောင်းလဲခဲ့သည်)
- **contoso-chat**: ဖော်ပြချက်ကို Azure AI Foundry + Prompty ကို ရည်ညွှန်းရန် အပ်ဒိတ်လုပ်ထားပြီး၊ repository ၏ အမှန်တကယ်ခေါင်းစဉ်နှင့် နည်းပညာအစုအဝေးနှင့် ကိုက်ညီလာသည်

#### ဖယ်ရှားထားသည်
- **ai-document-processing**: အလုပ်မလုပ်သော template ရည်ညွှန်းချက်ကို ဖယ်ရှားထားသည် (AZD template အဖြစ် repository ကို အများပြည်သူ ဝင်ရောက်ကြည့်ရှု၍ မရပါ)

#### တိုးတက်ကောင်းမွန်လာသော
- **📝 agents.md လေ့ကျင့်ခန်းများ**: လေ့ကျင့်ခန်း ၁ တွင် မျှော်မှန်းရလဒ်နှင့် `azd monitor` အဆင့်ကို ယခုဖော်ပြထားသည်။ လေ့ကျင့်ခန်း ၂ တွင် `FunctionTool` မှတ်ပုံတင်ကုဒ် အပြည့်အစုံပါဝင်ပြီး၊ လေ့ကျင့်ခန်း ၃ တွင် မရှင်းလင်းသော လမ်းညွှန်ချက်များကို တိကျသည့် `prepdocs.py` command များဖြင့် အစားထိုးထားသည်
- **📚 agents.md အရင်းအမြစ်များ**: စာရွက်စာတမ်းလင့်ခ်များကို လက်ရှိ Azure AI Agent Service စာရွက်စာတမ်းများနှင့် အမြန်စတင်လမ်းညွှန်သို့ အပ်ဒိတ်လုပ်ထားသည်
- **📋 agents.md နောက်တစ်ဆင့် ဇယား**: အခန်းတစ်ခုလုံးကို လွှမ်းခြုံနိုင်ရန် AI Workshop Lab လင့်ခ် ထည့်သွင်းထားသည်

#### ပြင်ဆင်ထားသော ဖိုင်များ
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/coordination-patterns.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `resources/cheat-sheet.md`

---

### [v3.17.0] - 2026-02-05

#### သင်တန်းလမ်းညွှန်မှု မြှင့်တင်ခြင်း
**ဤဗားရှင်းတွင် README.md အခန်းလမ်းညွှန်မှုကို ပိုမိုကောင်းမွန်သော ဇယားပုံစံဖြင့် တိုးတက်စေထားသည်.**

#### ပြောင်းလဲထားသည်
- **သင်တန်းမြေပုံဇယား**: သင်ခန်းစာလင့်ခ်များ၊ ကြာချိန်ခန့်မှန်းချက်များနှင့် ရှုပ်ထွေးမှုအဆင့်သတ်မှတ်ချက်များ တိုက်ရိုက်ထည့်သွင်း၍ ပိုမိုကောင်းမွန်စေထားသည်
- **ဖိုင်တွဲများ ရှင်းလင်းခြင်း**: မလိုအပ်တော့သော ဖိုင်တွဲအဟောင်းများကို ဖယ်ရှားထားသည် (ဖြန့်ချိမှု/၊ စတင်အသုံးပြုခြင်း/၊ ဖြန့်ချိမှုမတိုင်မီ/၊ ပြဿနာဖြေရှင်းခြင်း/)
- **လင့်ခ်စစ်ဆေးခြင်း**: သင်တန်းမြေပုံဇယားရှိ အတွင်းပိုင်းလင့်ခ် ၂၁ ခုကျော်ကို အတည်ပြုပြီးဖြစ်သည်

### [v3.16.0] - 2026-02-05

#### ထုတ်ကုန်အမည်များ အပ်ဒိတ်လုပ်ခြင်း
**ဤဗားရှင်းတွင် ထုတ်ကုန်ရည်ညွှန်းချက်များကို Microsoft ၏ လက်ရှိအမှတ်တံဆိပ်အသုံးအနှုန်းများအတိုင်း အပ်ဒိတ်လုပ်ထားသည်.**

#### ပြောင်းလဲထားသည်
- **Microsoft Foundry → Microsoft Foundry**: ဘာသာပြန်မဟုတ်သော ဖိုင်များအားလုံးတွင် ရည်ညွှန်းချက်များကို အပ်ဒိတ်လုပ်ထားသည်
- **Azure AI Agent Service → Foundry Agents**: ဝန်ဆောင်မှုအမည်ကို လက်ရှိအမှတ်တံဆိပ်အသုံးအနှုန်းနှင့် ကိုက်ညီစေရန် အပ်ဒိတ်လုပ်ထားသည်

#### ပြင်ဆင်ထားသော ဖိုင်များ
- `README.md` - သင်တန်း၏ ပင်မဆင်းသက်စာမျက်နှာ
- `changelog.md` - ဗားရှင်းမှတ်တမ်း
- `course-outline.md` - သင်တန်းဖွဲ့စည်းပုံ
- `docs/chapter-02-ai-development/agents.md` - AI agents လမ်းညွှန်
- `examples/README.md` - ဥပမာများဆိုင်ရာ စာရွက်စာတမ်း
- `workshop/README.md` - အလုပ်ရုံဆွေးနွေးပွဲ ဆင်းသက်စာမျက်နှာ
- `workshop/docs/index.md` - အလုပ်ရုံဆွေးနွေးပွဲ အညွှန်း
- `workshop/docs/instructions/*.md` - အလုပ်ရုံဆွေးနွေးပွဲ ညွှန်ကြားချက်ဖိုင်များအားလုံး

---

### [v3.15.0] - 2026-02-05

#### Repository အကြီးစားပြန်လည်ဖွဲ့စည်းခြင်း - အခန်းအခြေပြု ဖိုင်တွဲအမည်များ
**လမ်းညွှန်မှု ပိုမိုရှင်းလင်းစေရန် ဤဗားရှင်းတွင် စာရွက်စာတမ်းများကို သီးခြားအခန်းဖိုင်တွဲများအဖြစ် ပြန်လည်ဖွဲ့စည်းထားသည်.**

#### ဖိုင်တွဲအမည် ပြောင်းလဲခြင်း
ဖိုင်တွဲဟောင်းများကို အခန်းနံပါတ်ပါ ဖိုင်တွဲများဖြင့် အစားထိုးထားသည်-
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- အသစ်ထည့်သွင်းထားသည်- `docs/chapter-05-multi-agent/`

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
| ဖြန့်ချိမှုမတိုင်မီ ဖိုင်များအားလုံး | pre-deployment/ | chapter-06-pre-deployment/ |
| ပြဿနာဖြေရှင်းခြင်း ဖိုင်များအားလုံး | troubleshooting/ | chapter-07-troubleshooting/ |

#### ထည့်သွင်းထားသည်
- **📚 အခန်း README ဖိုင်များ**: အခန်းဖိုင်တွဲတစ်ခုစီတွင် အောက်ပါတို့ပါဝင်သော README.md ကို ဖန်တီးထားသည်-
  - သင်ယူရမည့် ရည်မှန်းချက်များနှင့် ကြာချိန်
  - ဖော်ပြချက်များပါဝင်သော သင်ခန်းစာဇယား
  - အမြန်စတင်ရန် command များ
  - အခြားအခန်းများသို့ လမ်းညွှန်မှု

#### ပြောင်းလဲထားသည်
- **🔗 အတွင်းပိုင်းလင့်ခ်အားလုံးကို အပ်ဒိတ်လုပ်ထားသည်**: စာရွက်စာတမ်းဖိုင်အားလုံးတွင် လမ်းကြောင်း ၇၈ ခုကျော်ကို အပ်ဒိတ်လုပ်ထားသည်
- **🗺ပင်မ README.md**: အခန်းဖွဲ့စည်းပုံအသစ်ဖြင့် သင်တန်းမြေပုံကို အပ်ဒိတ်လုပ်ထားသည်
- **📝 ဥပမာများ/README.md**: အခန်းဖိုင်တွဲများသို့ အပြန်အလှန်ရည်ညွှန်းချက်များကို အပ်ဒိတ်လုပ်ထားသည်

#### ဖယ်ရှားထားသည်
- ဖိုင်တွဲဖွဲ့စည်းပုံဟောင်း (getting-started/၊ microsoft-foundry/၊ deployment/၊ pre-deployment/၊ troubleshooting/၊ ai-foundry/)

---

### [v3.14.0] - 2026-02-05

#### Repository ပြန်လည်ဖွဲ့စည်းခြင်း - အခန်းလမ်းညွှန်မှု
**ဤဗားရှင်းတွင် အခန်းလမ်းညွှန်မှု README ဖိုင်များကို ထည့်သွင်းထားသည် (v3.15.0 ဖြင့် အစားထိုးပြီးဖြစ်သည်).**

---

### [v3.13.0] - 2026-02-05

#### AI Agents လမ်းညွှန်အသစ်
**ဤဗားရှင်းတွင် Azure Developer CLI ဖြင့် AI agents များကို ဖြန့်ချိခြင်းအတွက် ပြည့်စုံသောလမ်းညွှန်ကို ထည့်သွင်းထားသည်.**

#### ထည့်သွင်းထားသည်
- **🤖 docs/microsoft-foundry/agents.md**: အောက်ပါတို့ကို လွှမ်းခြုံထားသော ပြည့်စုံသည့်လမ်းညွှန်-
  - AI agent များအကြောင်းနှင့် chatbot များနှင့် ကွာခြားပုံ
  - အမြန်စတင်နိုင်သော agent template သုံးခု (Foundry Agents၊ Prompty၊ RAG)
  - Agent တည်ဆောက်ပုံပုံစံများ (agent တစ်ခုတည်း၊ RAG၊ agent အများအပြား)
  - ကိရိယာများကို ပြင်ဆင်သတ်မှတ်ခြင်းနှင့် စိတ်ကြိုက်ပြင်ဆင်ခြင်း
  - စောင့်ကြည့်ခြင်းနှင့် တိုင်းတာချက်များကို ခြေရာခံခြင်း
  - ကုန်ကျစရိတ်ဆိုင်ရာ ထည့်သွင်းစဉ်းစားချက်များနှင့် အကောင်းဆုံးဖြစ်အောင် ပြုလုပ်ခြင်း
  - အများဆုံးကြုံတွေ့ရသော ပြဿနာဖြေရှင်းမှု အခြေအနေများ
  - အောင်မြင်မှုစံနှုန်းများပါသော လက်တွေ့လေ့ကျင့်ခန်း သုံးခု

#### အကြောင်းအရာ ဖွဲ့စည်းပုံ
- **မိတ်ဆက်**: စတင်လေ့လာသူများအတွက် agent အယူအဆများ
- **အမြန်စတင်ခြင်း**: အောက်ပါတို့ကို အသုံးပြု၍ agent များကို ဖြန့်ချိပါ `azd init --template get-started-with-ai-agents`
- **တည်ဆောက်ပုံပုံစံများ**: agent ပုံစံများ၏ မြင်သာသော ပုံကြမ်းများ
- **ပြင်ဆင်သတ်မှတ်ခြင်း**: ကိရိယာများ တပ်ဆင်ခြင်းနှင့် ပတ်ဝန်းကျင်ကိန်းရှင်များ
- **စောင့်ကြည့်ခြင်း**: Application Insights ပေါင်းစည်းမှု
- **လေ့ကျင့်ခန်းများ**: အဆင့်ဆင့်တိုးတက်သည့် လက်တွေ့သင်ယူမှု (တစ်ခုလျှင် မိနစ် ၂၀-၄၅)

---

### [v3.12.0] - 2026-02-05

#### DevContainer ပတ်ဝန်းကျင် အပ်ဒိတ်
**ဤဗားရှင်းတွင် AZD သင်ယူမှုအတွေ့အကြုံအတွက် ဖွံ့ဖြိုးတိုးတက်ရေး container ဖွဲ့စည်းပုံကို ခေတ်မီကိရိယာများနှင့် ပိုမိုကောင်းမွန်သော ပုံသေသတ်မှတ်ချက်များဖြင့် အပ်ဒိတ်လုပ်ထားသည်.**

#### ပြောင်းလဲထားသည်
- **🐳 အခြေခံပုံရိပ်**: မှ အပ်ဒိတ်လုပ်ထားသည် `python:3.12-bullseye` သို့ `python:3.12-bookworm` (Debian ၏ နောက်ဆုံးတည်ငြိမ်သောဗားရှင်း)
- **📛 Container အမည်**: ပိုမိုရှင်းလင်းစေရန် “Python 3” မှ “AZD for Beginners” သို့ အမည်ပြောင်းထားသည်

#### ထည့်သွင်းထားသည်
- **🔧 Dev Container လုပ်ဆောင်ချက်အသစ်များ**:
  - `azure-cli` Bicep ပံ့ပိုးမှု ဖွင့်ထားပြီး
  - `node:20` (AZD template များအတွက် LTS ဗားရှင်း)
  - `github-cli` template စီမံခန့်ခွဲမှုအတွက်
  - `docker-in-docker` container app ဖြန့်ချိမှုများအတွက်

- **🔌 Port forwarding**: ပုံမှန်ဖွံ့ဖြိုးရေးလုပ်ငန်းများအတွက် ကြိုတင်သတ်မှတ်ထားသော port များ-
  - 8000 (MkDocs အစမ်းကြည့်ရှုမှု)
  - 3000 (ဝဘ်အက်ပ်များ)
  - 5000 (Python Flask)
  - 8080 (API များ)

- **🧩 VS Code extension အသစ်များ**:
  - `ms-python.vscode-pylance` - ပိုမိုကောင်းမွန်သော Python IntelliSense
  - `ms-azuretools.vscode-azurefunctions` - Azure Functions ပံ့ပိုးမှု
  - `ms-azuretools.vscode-docker` - Docker ပံ့ပိုးမှု
  - `ms-azuretools.vscode-bicep` - Bicep ဘာသာစကား ပံ့ပိုးမှု
  - `ms-azure-devtools.azure-resource-groups` - Azure ရင်းမြစ်များ စီမံခန့်ခွဲမှု
  - `yzhang.markdown-all-in-one` - Markdown တည်းဖြတ်ခြင်း
  - `DavidAnson.vscode-markdownlint` - Markdown အမှားစစ်ဆေးခြင်း
  - `bierner.markdown-mermaid` - Mermaid ပုံကြမ်း ပံ့ပိုးမှု
  - `redhat.vscode-yaml` - YAML ပံ့ပိုးမှု (azure.yaml အတွက်)
  - `eamodio.gitlens` - Git မြင်ကွင်းပြသမှု
  - `mhutchie.git-graph` - Git မှတ်တမ်း

- **⚙️ VS Code ဆက်တင်များ**: Python interpreter၊ သိမ်းဆည်းစဉ် format ပြုလုပ်ခြင်းနှင့် အပိုနေရာလွတ်များ ဖယ်ရှားခြင်းအတွက် မူလဆက်တင်များ ထည့်သွင်းခဲ့သည်

- **📦 requirements-dev.txt ကို အပ်ဒိတ်လုပ်ခဲ့သည်**:
  - MkDocs minify ပလပ်အင် ထည့်သွင်းခဲ့သည်
  - ကုဒ်အရည်အသွေးအတွက် pre-commit ထည့်သွင်းခဲ့သည်
  - Azure SDK ပက်ကေ့ဂျ်များ ထည့်သွင်းခဲ့သည် (azure-identity, azure-mgmt-resource)

#### ပြင်ဆင်ပြီး
- **ဖန်တီးပြီးနောက် လုပ်ဆောင်ချက်**: ကွန်တိန်နာ စတင်ချိန်တွင် AZD နှင့် Azure CLI တို့ ထည့်သွင်းထားမှုကို ယခု စစ်ဆေးသည်

---

### [v3.11.0] - 2026-02-05

#### အစပြုသူများအတွက် README ကို အကြီးစားပြင်ဆင်ခြင်း
**ဤဗားရှင်းတွင် README.md ကို အစပြုသူများ ပိုမိုနားလည်လွယ်စေရန် သိသိသာသာ မြှင့်တင်ထားပြီး AI developer များအတွက် မရှိမဖြစ်ရင်းမြစ်များကို ထည့်သွင်းထားသည်.**

#### ထည့်သွင်းခဲ့သည်
- **🆚 Azure CLI နှင့် AZD နှိုင်းယှဉ်ချက်**: လက်တွေ့ဥပမာများနှင့်အတူ မည်သည့်ကိရိယာကို မည်သည့်အချိန်တွင် သုံးရမည်ကို ရှင်းလင်းစွာဖော်ပြချက်
- **🌟 အသုံးဝင်သော AZD လင့်ခ်များ**: အသိုင်းအဝိုင်း နမူနာပုံစံပြခန်းနှင့် ပံ့ပိုးကူညီမှုရင်းမြစ်များသို့ တိုက်ရိုက်လင့်ခ်များ-
  - [အသုံးဝင်သော AZD ပြခန်း](https://azure.github.io/awesome-azd/) - ချက်ချင်းအသုံးပြုနိုင်သည့် နမူနာပုံစံ 200 ကျော်
  - [နမူနာပုံစံ တင်သွင်းရန်](https://github.com/Azure/awesome-azd/issues) - အသိုင်းအဝိုင်း၏ ပံ့ပိုးကူညီမှု
- **🎯 အမြန်စတင်လမ်းညွှန်**: စတင်အသုံးပြုရန် အဆင့် ၃ ဆင့်ပါ အပိုင်းကို ရိုးရှင်းအောင် ပြုလုပ်ထားသည် (ထည့်သွင်းရန် → အကောင့်ဝင်ရန် → အသုံးချရန်)
- **📊 အတွေ့အကြုံအလိုက် လမ်းညွှန်ဇယား**: Developer အတွေ့အကြုံအပေါ်မူတည်ပြီး မည်သည့်နေရာမှ စတင်ရမည်ကို ရှင်းလင်းစွာ လမ်းညွှန်ပေးသည်

#### ပြောင်းလဲခဲ့သည်
- **README ဖွဲ့စည်းပုံ**: အချက်အလက်များကို အဆင့်လိုက်ဖော်ပြနိုင်ရန် ပြန်လည်စီစဉ်ထားပြီး အဓိကအချက်များကို ဦးစွာဖော်ပြသည်
- **မိတ်ဆက်အပိုင်း**: အစပြုသူများ နားလည်လွယ်စေရန် “The Magic of `azd up`” ကို ရှင်းပြသည့်အပိုင်းအား ပြန်လည်ရေးသားခဲ့သည်
- **ထပ်နေသောအကြောင်းအရာများ ဖယ်ရှားခြင်း**: ထပ်နေသော ပြဿနာဖြေရှင်းရေးအပိုင်းကို ဖယ်ရှားခဲ့သည်
- **ပြဿနာဖြေရှင်းရေး ညွှန်ကြားချက်များ**: ပြင်ဆင်ပြီး `azd logs` မှန်ကန်သော `azd monitor --logs`

#### ပြင်ဆင်ပြီး
- **🔐 အထောက်အထားစိစစ်ခြင်း ညွှန်ကြားချက်များ**: ထည့်သွင်းခဲ့သည် `azd auth login` နှင့် `azd auth logout` ကို cheat-sheet.md တွင် ထည့်သွင်းခဲ့သည်
- **မမှန်ကန်သော ညွှန်ကြားချက်များကို ကိုးကားထားမှု**: ကျန်ရှိနေသော `azd logs` ကို README ၏ ပြဿနာဖြေရှင်းရေးအပိုင်းမှ ဖယ်ရှားခဲ့သည်

#### မှတ်စုများ
- **အကျုံးဝင်သည့် နယ်ပယ်**: ပြောင်းလဲမှုများကို အဓိက README.md နှင့် ရင်းမြစ်ဖိုင်များတွင် ပြုလုပ်ခဲ့သည်/cheat-sheet.md
- **ရည်ရွယ်ထားသော ပရိသတ်**: AZD ကို စတင်လေ့လာနေသော developer များအတွက် အထူးရည်ရွယ်သည့် တိုးတက်မှုများ

---

### [v3.10.0] - 2026-02-05

#### Azure Developer CLI ညွှန်ကြားချက်များ တိကျမှန်ကန်ရေး အပ်ဒိတ်
**ဤဗားရှင်းတွင် စာရွက်စာတမ်းတစ်လျှောက် မရှိသော AZD ညွှန်ကြားချက်များကို ပြင်ဆင်ထားပြီး ကုဒ်နမူနာအားလုံးတွင် မှန်ကန်သော Azure Developer CLI syntax ကို အသုံးပြုထားကြောင်း သေချာစေသည်.**

#### ပြင်ဆင်ပြီး
- **🔧 မရှိသော AZD ညွှန်ကြားချက်များကို ဖယ်ရှားခဲ့သည်**: မမှန်ကန်သော ညွှန်ကြားချက်များကို ပြည့်စုံစွာ စစ်ဆေးပြီး ပြင်ဆင်ထားသည်-
  - `azd logs` (မရှိပါ) → အစားထိုးအသုံးပြုခဲ့သည် `azd monitor --logs` သို့မဟုတ် Azure CLI အစားထိုးနည်းလမ်းများဖြင့်
  - `azd service` အောက်ခံညွှန်ကြားချက်များ (မရှိပါ) → အစားထိုးအသုံးပြုခဲ့သည် `azd show` နှင့် Azure CLI ဖြင့်
  - `azd infra import/export/validate` (မရှိပါ) → ဖယ်ရှားခဲ့သည် သို့မဟုတ် မှန်ကန်သော အစားထိုးနည်းလမ်းများဖြင့် အစားထိုးခဲ့သည်
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` အလံများ (မရှိပါ) → ဖယ်ရှားခဲ့သည်
  - `azd provision --what-if/--rollback` အလံများ (မရှိပါ) → အသုံးပြုရန် အပ်ဒိတ်လုပ်ခဲ့သည် `--preview`
  - `azd config validate` (မရှိပါ) → အစားထိုးအသုံးပြုခဲ့သည် `azd config list`
  - `azd info`, `azd history`, `azd metrics` (မရှိပါ) → ဖယ်ရှားခဲ့သည်

- **📚 ညွှန်ကြားချက် ပြင်ဆင်ချက်များပါဝင်အောင် အပ်ဒိတ်လုပ်ခဲ့သော ဖိုင်များ**:
  - `resources/cheat-sheet.md`: ညွှန်ကြားချက်ကိုးကားချက်များကို အကြီးစားပြင်ဆင်ခဲ့သည်
  - `docs/deployment/deployment-guide.md`: ပြန်လည်ရုပ်သိမ်းခြင်းနှင့် အသုံးချနည်းဗျူဟာများကို ပြင်ဆင်ခဲ့သည်
  - `docs/troubleshooting/debugging.md`: မှတ်တမ်းခွဲခြမ်းစိတ်ဖြာမှုအပိုင်းများကို ပြင်ဆင်ခဲ့သည်
  - `docs/troubleshooting/common-issues.md`: ပြဿနာဖြေရှင်းရေး ညွှန်ကြားချက်များကို အပ်ဒိတ်လုပ်ခဲ့သည်
  - `docs/troubleshooting/ai-troubleshooting.md`: AZD အမှားရှာဖွေပြင်ဆင်မှုအပိုင်းကို ပြင်ဆင်ခဲ့သည်
  - `docs/getting-started/azd-basics.md`: စောင့်ကြည့်ရေး ညွှန်ကြားချက်များကို ပြင်ဆင်ခဲ့သည်
  - `docs/getting-started/first-project.md`: စောင့်ကြည့်ရေးနှင့် အမှားရှာဖွေပြင်ဆင်ရေး ဥပမာများကို အပ်ဒိတ်လုပ်ခဲ့သည်
  - `docs/getting-started/installation.md`: အကူအညီနှင့် ဗားရှင်း ဥပမာများကို ပြင်ဆင်ခဲ့သည်
  - `docs/pre-deployment/application-insights.md`: မှတ်တမ်းကြည့်ရှုသည့် ညွှန်ကြားချက်များကို ပြင်ဆင်ခဲ့သည်
  - `docs/pre-deployment/coordination-patterns.md`: agent အမှားရှာဖွေပြင်ဆင်ရေး ညွှန်ကြားချက်များကို ပြင်ဆင်ခဲ့သည်

- **📝 ဗားရှင်းကိုးကားချက်ကို အပ်ဒိတ်လုပ်ခဲ့သည်**: 
  - `docs/getting-started/installation.md`: ကုဒ်တွင် တိုက်ရိုက်သတ်မှတ်ထားသော `1.5.0` ဗားရှင်းကို ယေဘုယျ `1.x.x` အဖြစ် ပြောင်းလဲပြီး ထုတ်ဝေမှုများသို့ လင့်ခ်ထည့်ခဲ့သည်

#### ပြောင်းလဲခဲ့သည်
- **ပြန်လည်ရုပ်သိမ်းနည်းဗျူဟာများ**: Git ကိုအခြေခံသော ပြန်လည်ရုပ်သိမ်းမှုကို အသုံးပြုရန် စာရွက်စာတမ်းများကို အပ်ဒိတ်လုပ်ခဲ့သည် (AZD တွင် မူလပါဝင်သည့် ပြန်လည်ရုပ်သိမ်းမှု မရှိပါ)
- **မှတ်တမ်းကြည့်ရှုခြင်း**: ကိုးကားချက်များကို `azd logs` ဖြင့် အစားထိုးခဲ့ပြီး `azd monitor --logs`, `azd monitor --live`နှင့် Azure CLI ညွှန်ကြားချက်များကို အသုံးပြုခဲ့သည်
- **စွမ်းဆောင်ရည်အပိုင်း**: မရှိသော parallel/နှင့် incremental အသုံးချမှုအလံများကို ဖယ်ရှားပြီး မှန်ကန်သော အစားထိုးနည်းလမ်းများ ပေးထားသည်

#### နည်းပညာဆိုင်ရာ အသေးစိတ်များ
- **မှန်ကန်သော AZD ညွှန်ကြားချက်များ**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- **မှန်ကန်သော azd monitor အလံများ**: `--live`, `--logs`, `--overview`
- **ဖယ်ရှားထားသော လုပ်ဆောင်ချက်များ**: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### မှတ်စုများ
- **အတည်ပြုစစ်ဆေးခြင်း**: ညွှန်ကြားချက်များကို Azure Developer CLI v1.23.x နှင့် တိုက်ဆိုင်စစ်ဆေးထားသည်

---

### [v3.9.0] - 2026-02-05

#### အလုပ်ရုံဆွေးနွေးပွဲ ပြီးစီးမှုနှင့် စာရွက်စာတမ်းအရည်အသွေး အပ်ဒိတ်
**ဤဗားရှင်းတွင် အပြန်အလှန်လုပ်ဆောင်နိုင်သော အလုပ်ရုံဆွေးနွေးပွဲ မော်ဂျူးများကို ပြီးစီးစေပြီး ပျက်နေသော စာရွက်စာတမ်းလင့်ခ်အားလုံးကို ပြင်ဆင်ကာ Microsoft AZD အသုံးပြုသော AI developer များအတွက် အကြောင်းအရာအရည်အသွေးကို အလုံးစုံ မြှင့်တင်ထားသည်.**

#### ထည့်သွင်းခဲ့သည်
- **📝 CONTRIBUTING.md**: ပံ့ပိုးကူညီမှုဆိုင်ရာ လမ်းညွှန်ချက်အသစ်တွင် အောက်ပါတို့ ပါဝင်သည်-
  - ပြဿနာများ တင်ပြခြင်းနှင့် ပြောင်းလဲမှုများ အဆိုပြုခြင်းအတွက် ရှင်းလင်းသော ညွှန်ကြားချက်များ
  - အကြောင်းအရာအသစ်အတွက် စာရွက်စာတမ်းစံနှုန်းများ
  - ကုဒ်နမူနာဆိုင်ရာ လမ်းညွှန်ချက်များနှင့် commit message စည်းမျဉ်းများ
  - အသိုင်းအဝိုင်းနှင့် ထိတွေ့ပူးပေါင်းရေး အချက်အလက်များ

#### ပြီးစီးခဲ့သည်
- **🎯 အလုပ်ရုံဆွေးနွေးပွဲ မော်ဂျူး 7 (နိဂုံးချုပ်)**: အောက်ပါတို့ပါဝင်သည့် နိဂုံးချုပ်မော်ဂျူးကို အပြည့်အဝ ပြီးစီးစေခဲ့သည်-
  - အလုပ်ရုံဆွေးနွေးပွဲတွင် ရရှိခဲ့သည့် အောင်မြင်မှုများ၏ ပြည့်စုံသော အနှစ်ချုပ်
  - AZD၊ နမူနာပုံစံများနှင့် Microsoft Foundry တို့အပေါ် ကျွမ်းကျင်လာသည့် အဓိကအယူအဆများအပိုင်း
  - ဆက်လက်လေ့လာရန် အကြံပြုချက်များ
  - အခက်အခဲအဆင့်သတ်မှတ်ချက်များပါဝင်သည့် အလုပ်ရုံဆွေးနွေးပွဲ စိန်ခေါ်မှုလေ့ကျင့်ခန်းများ
  - အသိုင်းအဝိုင်း၏ အကြံပြုချက်နှင့် ပံ့ပိုးမှုလင့်ခ်များ

- **📚 အလုပ်ရုံဆွေးနွေးပွဲ မော်ဂျူး 3 (ဖွဲ့စည်းပုံကို ခွဲခြမ်းလေ့လာခြင်း)**: အောက်ပါတို့ပါဝင်အောင် သင်ယူမှုရည်မှန်းချက်များကို အပ်ဒိတ်လုပ်ခဲ့သည်-
  - MCP ဆာဗာများနှင့်အတူ GitHub Copilot ကို စတင်အသုံးပြုရန် လမ်းညွှန်ချက်
  - AZD နမူနာပုံစံ ဖိုင်တွဲဖွဲ့စည်းပုံကို နားလည်ခြင်း
  - ကုဒ်ဖြင့် သတ်မှတ်သော အခြေခံအဆောက်အအုံ (Bicep) ဖွဲ့စည်းပုံပုံစံများ
  - လက်တွေ့ဓာတ်ခွဲခန်း ညွှန်ကြားချက်များ

- **🔧 အလုပ်ရုံဆွေးနွေးပွဲ မော်ဂျူး 6 (ဖျက်သိမ်းခြင်း)**: အောက်ပါတို့ဖြင့် ပြီးစီးခဲ့သည်-
  - ရင်းမြစ်များ ရှင်းလင်းဖယ်ရှားခြင်းနှင့် ကုန်ကျစရိတ် စီမံခန့်ခွဲမှု ရည်မှန်းချက်များ
  - `azd down` အခြေခံအဆောက်အအုံကို ဘေးကင်းစွာ ဖယ်ရှားရန် အသုံးပြုခြင်း
  - ယာယီဖျက်ထားသော cognitive services များကို ပြန်လည်ရယူရန် လမ်းညွှန်ချက်
  - GitHub Copilot နှင့် Azure Portal ကို ထပ်မံလေ့လာရန် အပိုဆု အကြံပြုချက်များ

#### ပြင်ဆင်ပြီး
- **🔗 ပျက်နေသောလင့်ခ်များကို ပြင်ဆင်ခြင်း**: အလုပ်မလုပ်သော အတွင်းပိုင်းစာရွက်စာတမ်းလင့်ခ် 15 ခုကျော်ကို ပြင်ဆင်ခဲ့သည်-
  - `docs/ai-foundry/ai-model-deployment.md`: microsoft-foundry-integration.md သို့ လမ်းကြောင်းများကို ပြင်ဆင်ခဲ့သည်
  - `docs/troubleshooting/ai-troubleshooting.md`: ai-model-deployment.md နှင့် production-ai-practices.md လမ်းကြောင်းများကို ပြင်ဆင်ခဲ့သည်
  - `docs/getting-started/first-project.md`: မရှိသော cicd-integration.md ကို deployment-guide.md ဖြင့် အစားထိုးခဲ့သည်
  - `examples/retail-scenario.md`: FAQ နှင့် ပြဿနာဖြေရှင်းရေးလမ်းညွှန် လမ်းကြောင်းများကို ပြင်ဆင်ခဲ့သည်
  - `examples/container-app/microservices/README.md`: သင်တန်းပင်မစာမျက်နှာနှင့် အသုံးချရေးလမ်းညွှန် လမ်းကြောင်းများကို ပြင်ဆင်ခဲ့သည်
  - `resources/faq.md` နှင့် `resources/glossary.md`: AI အခန်းကိုးကားချက်များကို အပ်ဒိတ်လုပ်ခဲ့သည်
  - `course-outline.md`: သင်ကြားသူလမ်းညွှန်နှင့် AI အလုပ်ရုံဆွေးနွေးပွဲ ဓာတ်ခွဲခန်း ကိုးကားချက်များကို ပြင်ဆင်ခဲ့သည်

- **📅 အလုပ်ရုံဆွေးနွေးပွဲ အခြေအနေဘန်နာ**: “တည်ဆောက်ဆဲ” မှ 2026 ခုနှစ် ဖေဖော်ဝါရီလ ရက်စွဲပါ လက်ရှိအလုပ်ရုံဆွေးနွေးပွဲ အခြေအနေသို့ အပ်ဒိတ်လုပ်ခဲ့သည်

- **🔗 အလုပ်ရုံဆွေးနွေးပွဲ လမ်းညွှန်မှု**: မရှိသော lab-1-azd-basics ဖိုင်တွဲကို ညွှန်းထားသည့် အလုပ်ရုံဆွေးနွေးပွဲ README.md ရှိ ပျက်နေသော လမ်းညွှန်လင့်ခ်များကို ပြင်ဆင်ခဲ့သည်

#### ပြောင်းလဲခဲ့သည်
- **အလုပ်ရုံဆွေးနွေးပွဲ တင်ပြမှု**: “တည်ဆောက်ဆဲ” သတိပေးချက်ကို ဖယ်ရှားခဲ့ပြီး အလုပ်ရုံဆွေးနွေးပွဲသည် ယခု ပြီးစီးကာ အသုံးပြုရန် အသင့်ဖြစ်နေပြီ
- **လမ်းညွှန်မှု ညီညွတ်မှု**: အလုပ်ရုံဆွေးနွေးပွဲ မော်ဂျူးအားလုံးတွင် မော်ဂျူးအချင်းချင်း သင့်လျော်သော လမ်းညွှန်မှု ရှိစေရန် သေချာစေခဲ့သည်
- **သင်ယူမှုလမ်းကြောင်း ကိုးကားချက်များ**: အခန်းအချင်းချင်း ကိုးကားချက်များကို မှန်ကန်သော microsoft-foundry လမ်းကြောင်းများ အသုံးပြုရန် အပ်ဒိတ်လုပ်ခဲ့သည်

#### အတည်ပြုပြီး
- ✅ အင်္ဂလိပ် Markdown ဖိုင်အားလုံးတွင် မှန်ကန်သော အတွင်းပိုင်းလင့်ခ်များ ရှိသည်
- ✅ အလုပ်ရုံဆွေးနွေးပွဲ မော်ဂျူး 0-7 အားလုံးတွင် သင်ယူမှုရည်မှန်းချက်များပါဝင်ပြီး ပြီးစီးထားသည်
- ✅ အခန်းများနှင့် မော်ဂျူးများအကြား လမ်းညွှန်မှု မှန်ကန်စွာ လုပ်ဆောင်သည်
- ✅ Microsoft AZD အသုံးပြုသော AI developer များအတွက် အကြောင်းအရာ သင့်လျော်သည်
- ✅ အစပြုသူများအတွက် နားလည်လွယ်သော ဘာသာစကားနှင့် ဖွဲ့စည်းပုံကို တစ်လျှောက်လုံး ထိန်းသိမ်းထားသည်
- ✅ CONTRIBUTING.md တွင် အသိုင်းအဝိုင်း ပံ့ပိုးကူညီသူများအတွက် ရှင်းလင်းသော လမ်းညွှန်ချက်များ ပါဝင်သည်

#### နည်းပညာဆိုင်ရာ အကောင်အထည်ဖော်မှု
- **လင့်ခ် အတည်ပြုစစ်ဆေးခြင်း**: အလိုအလျောက်လုပ်ဆောင်သော PowerShell script ဖြင့် .md အတွင်းပိုင်းလင့်ခ်အားလုံးကို စစ်ဆေးခဲ့သည်
- **အကြောင်းအရာ စစ်ဆေးသုံးသပ်မှု**: အလုပ်ရုံဆွေးနွေးပွဲ ပြည့်စုံမှုနှင့် အစပြုသူများအတွက် သင့်လျော်မှုကို ကိုယ်တိုင်သုံးသပ်ခဲ့သည်
- **လမ်းညွှန်စနစ်**: အခန်းနှင့် မော်ဂျူးများအတွက် တစ်သမတ်တည်းသော လမ်းညွှန်မှုပုံစံများကို အသုံးပြုခဲ့သည်

#### မှတ်စုများ
- **အကျုံးဝင်သည့် နယ်ပယ်**: ပြောင်းလဲမှုများကို အင်္ဂလိပ်စာရွက်စာတမ်းများတွင်သာ ပြုလုပ်ခဲ့သည်
- **ဘာသာပြန်များ**: ဤဗားရှင်းတွင် ဘာသာပြန်ဖိုင်တွဲများကို အပ်ဒိတ်မလုပ်ခဲ့ပါ (အလိုအလျောက်ဘာသာပြန်မှုကို နောက်ပိုင်းတွင် ထပ်တူပြုလုပ်မည်)
- **အလုပ်ရုံဆွေးနွေးပွဲ ကြာချိန်**: ယခု ပြီးပြည့်စုံသော အလုပ်ရုံဆွေးနွေးပွဲတွင် လက်တွေ့သင်ယူချိန် 3-4 နာရီ ပါဝင်သည်

---

### [v3.8.0] - 2025-11-19

#### အဆင့်မြင့်စာရွက်စာတမ်းများ- စောင့်ကြည့်ခြင်း၊ လုံခြုံရေးနှင့် Multi-Agent ပုံစံများ
**ဤဗားရှင်းတွင် Application Insights ပေါင်းစည်းမှု၊ အထောက်အထားစိစစ်မှုပုံစံများနှင့် ထုတ်လုပ်မှုပတ်ဝန်းကျင် အသုံးချမှုများအတွက် multi-agent ညှိနှိုင်းဆောင်ရွက်မှုဆိုင်ရာ A အဆင့် ပြည့်စုံသော သင်ခန်းစာများကို ထည့်သွင်းထားသည်.**

#### ထည့်သွင်းခဲ့သည်
- **📊 Application Insights ပေါင်းစည်းမှု သင်ခန်းစာ**: တွင် `docs/pre-deployment/application-insights.md`:
  - အလိုအလျောက် ရင်းမြစ်များ စီမံဆောင်ရွက်ပေးသည့် AZD ကို ဦးစားပေးသော အသုံးချမှု
  - Application Insights နှင့် Log Analytics အတွက် ပြည့်စုံသော Bicep နမူနာပုံစံများ
  - စိတ်ကြိုက် telemetry ပါဝင်သည့် အလုပ်လုပ်သော Python အက်ပ်များ (စာကြောင်း 1,200 ကျော်)
  - AI/LLM စောင့်ကြည့်ရေးပုံစံများ (Microsoft Foundry Models token/ကုန်ကျစရိတ် ခြေရာခံခြင်း)
  - Mermaid ပုံကြမ်း 6 ခု (ဗိသုကာပုံစံ၊ ဖြန့်ဝေထားသော tracing၊ telemetry စီးဆင်းမှု)
  - လက်တွေ့လေ့ကျင့်ခန်း 3 ခု (သတိပေးချက်များ၊ ဒက်ရှ်ဘုတ်များ၊ AI စောင့်ကြည့်ခြင်း)
  - Kusto query နမူနာများနှင့် ကုန်ကျစရိတ် အကောင်းဆုံးဖြစ်အောင် ပြုလုပ်သည့် နည်းဗျူဟာများ
  - တိုက်ရိုက် metrics စီးဆင်းမှုနှင့် အချိန်နှင့်တပြေးညီ အမှားရှာဖွေပြင်ဆင်ခြင်း
  - ထုတ်လုပ်မှုပတ်ဝန်းကျင်တွင် အသုံးပြုရန် အသင့်ဖြစ်သော ပုံစံများဖြင့် သင်ယူချိန် 40-50 မိနစ်

- **🔐 အထောက်အထားစိစစ်ခြင်းနှင့် လုံခြုံရေးပုံစံများ သင်ခန်းစာ**: တွင် `docs/getting-started/authsecurity.md`:
  - အထောက်အထားစိစစ်မှုပုံစံ 3 မျိုး (connection strings၊ Key Vault၊ managed identity)
  - လုံခြုံသော အသုံးချမှုများအတွက် ပြည့်စုံသော Bicep အခြေခံအဆောက်အအုံ နမူနာပုံစံများ
  - Azure SDK ပေါင်းစည်းထားသော Node.js အက်ပ်ကုဒ်
  - ပြီးပြည့်စုံသော လေ့ကျင့်ခန်း 3 ခု (managed identity ဖွင့်ခြင်း၊ user-assigned identity၊ Key Vault လှည့်လည်အစားထိုးခြင်း)
  - လုံခြုံရေးအတွက် အကောင်းဆုံးကျင့်ထုံးများနှင့် RBAC ဖွဲ့စည်းပုံများ
  - ပြဿနာဖြေရှင်းရေးလမ်းညွှန်နှင့် ကုန်ကျစရိတ် ခွဲခြမ်းစိတ်ဖြာမှု
  - ထုတ်လုပ်မှုပတ်ဝန်းကျင်တွင် အသုံးပြုရန် အသင့်ဖြစ်သော စကားဝှက်မလိုသည့် အထောက်အထားစိစစ်မှုပုံစံများ

- **🤖 Multi-Agent ညှိနှိုင်းဆောင်ရွက်မှုပုံစံများ သင်ခန်းစာ**: တွင် `docs/pre-deployment/coordination-patterns.md`:
  - ညှိနှိုင်းဆောင်ရွက်မှုပုံစံ 5 မျိုး (အစဉ်လိုက်၊ အပြိုင်၊ အဆင့်ဆင့်၊ ဖြစ်ရပ်အခြေပြု၊ သဘောတူညီမှု)
  - ပြည့်စုံသော orchestrator ဝန်ဆောင်မှု အကောင်အထည်ဖော်မှု (Python/Flask၊ စာကြောင်း 1,500 ကျော်)
  - အထူးပြု agent အကောင်အထည်ဖော်မှု 3 ခု (သုတေသန၊ စာရေးသားခြင်း၊ တည်းဖြတ်ခြင်း)
  - မက်ဆေ့ချ်များကို တန်းစီရန် Service Bus ပေါင်းစည်းမှု
  - ဖြန့်ဝေစနစ်များအတွက် Cosmos DB အခြေအနေ စီမံခန့်ခွဲမှု
  - agent များ အပြန်အလှန်လုပ်ဆောင်ပုံကို ပြသသည့် Mermaid ပုံကြမ်း 6 ခု
  - အဆင့်မြင့်လေ့ကျင့်ခန်း 3 ခု (အချိန်ကုန်ဆုံးမှုကို ကိုင်တွယ်ခြင်း၊ ထပ်မံကြိုးစားသည့် logic၊ circuit breaker)
  - ကုန်ကျစရိတ် အသေးစိတ် ($240-565/လ) အကောင်းဆုံးဖြစ်အောင် ပြုလုပ်သည့် နည်းဗျူဟာများဖြင့်
  - စောင့်ကြည့်ရန် Application Insights ပေါင်းစည်းမှု

#### မြှင့်တင်ထားသည်
- **အသုံးမပြုမီ အခန်း**: ယခု ပြည့်စုံသော စောင့်ကြည့်ရေးနှင့် ညှိနှိုင်းဆောင်ရွက်မှုပုံစံများ ပါဝင်သည်
- **စတင်ရန် အခန်း**: ကျွမ်းကျင်အဆင့် အထောက်အထားစိစစ်မှုပုံစံများဖြင့် မြှင့်တင်ထားသည်
- **ထုတ်လုပ်မှုပတ်ဝန်းကျင် အသင့်ဖြစ်မှု**: လုံခြုံရေးမှ observability အထိ အပြည့်အစုံ လွှမ်းခြုံထားသည်
- **သင်ရိုးအကြမ်းဖျဉ်း**: အခန်း 3 နှင့် 6 ရှိ သင်ခန်းစာအသစ်များကို ရည်ညွှန်းရန် အပ်ဒိတ်လုပ်ခဲ့သည်

#### ပြောင်းလဲခဲ့သည်
- **သင်ယူမှု တိုးတက်မှုအစီအစဉ်**: သင်တန်းတစ်လျှောက် လုံခြုံရေးနှင့် စောင့်ကြည့်ရေးကို ပိုမိုကောင်းမွန်စွာ ပေါင်းစည်းထားသည်
- **စာရွက်စာတမ်းအရည်အသွေး**: တစ်သမတ်တည်းသော A အဆင့် စံနှုန်းများ (95-97%) သင်ခန်းစာအသစ်များတစ်လျှောက်
- **ထုတ်လုပ်မှုပတ်ဝန်းကျင် ပုံစံများ**: လုပ်ငန်းသုံး အသုံးချမှုများအတွက် အစမှအဆုံးအထိ အပြည့်အစုံ လွှမ်းခြုံထားသည်

#### တိုးတက်ကောင်းမွန်စေခဲ့သည်
- **Developer အသုံးပြုမှုအတွေ့အကြုံ**: ဖွံ့ဖြိုးတိုးတက်ရေးမှ ထုတ်လုပ်မှုပတ်ဝန်းကျင် စောင့်ကြည့်ခြင်းအထိ ရှင်းလင်းသော လမ်းကြောင်း
- **လုံခြုံရေးစံနှုန်းများ**: အထောက်အထားစိစစ်ခြင်းနှင့် လျှို့ဝှက်အချက်အလက် စီမံခန့်ခွဲခြင်းအတွက် ကျွမ်းကျင်အဆင့် ပုံစံများ
- **Observability**: AZD နှင့်အတူ Application Insights ကို အပြည့်အဝ ပေါင်းစည်းထားသည်
- **AI workload များ**: Microsoft Foundry Models နှင့် multi-agent စနစ်များအတွက် အထူးပြု စောင့်ကြည့်ခြင်း

#### အတည်ပြုပြီး
- ✅ သင်ခန်းစာအားလုံးတွင် အလုပ်လုပ်သော ကုဒ်အပြည့်အစုံ ပါဝင်သည် (ကုဒ်အပိုင်းအစများ မဟုတ်ပါ)
- ✅ မြင်သာစွာ သင်ယူနိုင်ရန် Mermaid ပုံကြမ်းများ (သင်ခန်းစာ 3 ခုတွင် စုစုပေါင်း 19 ခု)
- ✅ အတည်ပြုစစ်ဆေးရမည့် အဆင့်များပါသော လက်တွေ့လေ့ကျင့်ခန်းများ (စုစုပေါင်း 9 ခု)
- ✅ မှတစ်ဆင့် အသုံးချနိုင်သော ထုတ်လုပ်မှုပတ်ဝန်းကျင် အသင့် Bicep နမူနာပုံစံများ `azd up`
- ✅ ကုန်ကျစရိတ် ခွဲခြမ်းစိတ်ဖြာမှုနှင့် အကောင်းဆုံးဖြစ်အောင် ပြုလုပ်သည့် နည်းဗျူဟာများ
- ✅ ပြဿနာဖြေရှင်းရေးလမ်းညွှန်များနှင့် အကောင်းဆုံးကျင့်ထုံးများ
- ✅ အတည်ပြုစစ်ဆေးသည့် ညွှန်ကြားချက်များပါသော အသိပညာ စစ်ဆေးရေးအချက်များ

#### စာရွက်စာတမ်း အဆင့်သတ်မှတ်ချက် ရလဒ်များ
- **docs/pre-deployment/application-insights.md**: - ပြည့်စုံသော စောင့်ကြည့်ရေးလမ်းညွှန်
- **docs/getting-started/authsecurity.md**: - ကျွမ်းကျင်အဆင့် လုံခြုံရေးပုံစံများ
- **docs/pre-deployment/coordination-patterns.md**: - အဆင့်မြင့် multi-agent ဗိသုကာပုံစံများ
- **အကြောင်းအရာအသစ်များ စုစုပေါင်း**: - တစ်သမတ်တည်းရှိသော အရည်အသွေးမြင့် စံနှုန်းများ

#### နည်းပညာပိုင်းဆိုင်ရာ အကောင်အထည်ဖော်မှု
- **အက်ပ်လီကေးရှင်းဆိုင်ရာ အချက်အလက်များ**: Log Analytics + စိတ်ကြိုက် telemetry + ဖြန့်ဝေခြေရာခံမှု
- **အထောက်အထားစိစစ်ခြင်း**: Managed Identity + Key Vault + RBAC ပုံစံများ
- **အေးဂျင့်များစွာ**: Service Bus + Cosmos DB + Container Apps + စီမံညှိနှိုင်းမှု
- **စောင့်ကြည့်ခြင်း**: တိုက်ရိုက်မက်ထရစ်များ + Kusto queries + သတိပေးချက်များ + ဒက်ရှ်ဘုတ်များ
- **ကုန်ကျစရိတ် စီမံခန့်ခွဲမှု**: နမူနာယူမှု မဟာဗျူဟာများ၊ ထိန်းသိမ်းမှုမူဝါဒများ၊ ဘတ်ဂျက်ထိန်းချုပ်မှုများ

### [v3.7.0] - 2025-11-19

#### စာရွက်စာတမ်းအရည်အသွေး မြှင့်တင်မှုများနှင့် Microsoft Foundry Models နမူနာအသစ်
**ဤဗားရှင်းတွင် repository တစ်လျှောက် စာရွက်စာတမ်းအရည်အသွေးကို မြှင့်တင်ထားပြီး gpt-4.1 ချတ်အင်တာဖေ့စ်ပါဝင်သည့် Microsoft Foundry Models တပ်ဆင်မှုနမူနာ အပြည့်အစုံကို ထည့်သွင်းထားသည်.**

#### ထည့်သွင်းထားသည်
- **🤖 Microsoft Foundry Models ချတ်နမူနာ**: အလုပ်လုပ်နိုင်သော အကောင်အထည်ဖော်မှုပါရှိသည့် gpt-4.1 တပ်ဆင်မှုအပြည့်အစုံကို `examples/azure-openai-chat/`:
  - Microsoft Foundry Models အခြေခံအဆောက်အအုံ အပြည့်အစုံ (gpt-4.1 မော်ဒယ်တပ်ဆင်မှု)
  - စကားဝိုင်းမှတ်တမ်းပါ Python command-line ချတ်အင်တာဖေ့စ်
  - API key များကို လုံခြုံစွာသိမ်းဆည်းရန် Key Vault ပေါင်းစည်းမှု
  - တိုကင်အသုံးပြုမှု ခြေရာခံခြင်းနှင့် ကုန်ကျစရိတ် ခန့်မှန်းခြင်း
  - နှုန်းကန့်သတ်ခြင်းနှင့် အမှားကိုင်တွယ်ခြင်း
  - တပ်ဆင်ရန် ၃၅-၄၅ မိနစ်ကြာ လမ်းညွှန်ပါဝင်သည့် README အပြည့်အစုံ
  - ထုတ်လုပ်မှုအသုံးပြုရန် အသင့်ဖြစ်သော ဖိုင် ၁၁ ဖိုင် (Bicep templates၊ Python အက်ပ်၊ ဖွဲ့စည်းပုံသတ်မှတ်ချက်)
- **📚 စာရွက်စာတမ်း လက်တွေ့လေ့ကျင့်ခန်းများ**: ဖွဲ့စည်းပုံသတ်မှတ်မှု လမ်းညွှန်တွင် လက်တွေ့လေ့ကျင့်ခန်းများ ထည့်သွင်းထားသည်-
  - လေ့ကျင့်ခန်း ၁- ပတ်ဝန်းကျင်မျိုးစုံအတွက် ဖွဲ့စည်းပုံသတ်မှတ်ခြင်း (၁၅ မိနစ်)
  - လေ့ကျင့်ခန်း ၂- လျှို့ဝှက်ချက် စီမံခန့်ခွဲမှု လေ့ကျင့်ခြင်း (၁၀ မိနစ်)
  - ရှင်းလင်းသော အောင်မြင်မှုစံနှုန်းများနှင့် အတည်ပြုရန် အဆင့်များ
- **✅ တပ်ဆင်မှု အတည်ပြုခြင်း**: တပ်ဆင်မှုလမ်းညွှန်တွင် အတည်ပြုခြင်းအပိုင်း ထည့်သွင်းထားသည်-
  - ကျန်းမာရေးစစ်ဆေးမှု လုပ်ထုံးလုပ်နည်းများ
  - အောင်မြင်မှုစံနှုန်း စစ်ဆေးရန်စာရင်း
  - တပ်ဆင်မှု command အားလုံးအတွက် မျှော်မှန်းထားသော ရလဒ်များ
  - ပြဿနာဖြေရှင်းရန် အမြန်ကိုးကားချက်

#### မြှင့်တင်ထားသည်
- **နမူနာများ/README.md**: A အဆင့် အရည်အသွေးဖြစ်အောင် အပ်ဒိတ်လုပ်ထားသည် (93%):
  - သက်ဆိုင်ရာအပိုင်းအားလုံးတွင် azure-openai-chat ကို ထည့်သွင်းထားသည်
  - ပြည်တွင်းနမူနာအရေအတွက်ကို ၃ မှ ၄ သို့ အပ်ဒိတ်လုပ်ထားသည်
  - AI Application Examples ဇယားတွင် ထည့်သွင်းထားသည်
  - အလယ်အလတ်အသုံးပြုသူများအတွက် အမြန်စတင်ခြင်းတွင် ပေါင်းစည်းထားသည်
  - Microsoft Foundry Templates အပိုင်းတွင် ထည့်သွင်းထားသည်
  - နှိုင်းယှဉ်မှုဇယားနှင့် နည်းပညာရှာဖွေတွေ့ရှိမှု အပိုင်းများကို အပ်ဒိတ်လုပ်ထားသည်
- **စာရွက်စာတမ်း အရည်အသွေး**: B+ မှ (87%) → A- သို့ (92%) docs ဖိုင်တွဲတစ်လျှောက် မြှင့်တင်ထားသည်-
  - အရေးကြီးသော command နမူနာများတွင် မျှော်မှန်းထားသော ရလဒ်များ ထည့်သွင်းထားသည်
  - ဖွဲ့စည်းပုံပြောင်းလဲမှုများအတွက် အတည်ပြုအဆင့်များ ပါဝင်သည်
  - လက်တွေ့လေ့ကျင့်ခန်းများဖြင့် ကိုယ်တိုင်ပါဝင်သင်ယူမှုကို မြှင့်တင်ထားသည်

#### ပြောင်းလဲထားသည်
- **သင်ယူမှု အဆင့်ဆင့်တိုးတက်မှု**: အလယ်အလတ်အဆင့် သင်ယူသူများအတွက် AI နမူနာများကို ပိုမိုကောင်းမွန်စွာ ပေါင်းစည်းထားသည်
- **စာရွက်စာတမ်း ဖွဲ့စည်းပုံ**: ရလဒ်များ ရှင်းလင်းသော၊ လက်တွေ့လုပ်ဆောင်နိုင်သည့် လေ့ကျင့်ခန်းများ
- **အတည်ပြုခြင်း လုပ်ငန်းစဉ်**: အဓိကလုပ်ငန်းစဉ်များတွင် ရှင်းလင်းသော အောင်မြင်မှုစံနှုန်းများ ထည့်သွင်းထားသည်

#### မြှင့်တင်ထားသည်
- **Developer အတွေ့အကြုံ**: Microsoft Foundry Models တပ်ဆင်မှုသည် ယခု ၃၅-၄၅ မိနစ်သာ ကြာသည် (ရှုပ်ထွေးသော အခြားရွေးချယ်စရာများတွင် ၆၀-၉၀ မိနစ်ကြာသည်နှင့် နှိုင်းယှဉ်ပါက)
- **ကုန်ကျစရိတ် ပွင့်လင်းမြင်သာမှု**: ရှင်းလင်းသော ကုန်ကျစရိတ် ခန့်မှန်းချက်များ ($50-200/လ) Microsoft Foundry Models နမူနာအတွက်
- **သင်ယူမှု လမ်းကြောင်း**: AI developer များအတွက် azure-openai-chat ဖြင့် ရှင်းလင်းသော စတင်ဝင်ရောက်ရာနေရာ ရှိသည်
- **စာရွက်စာတမ်း စံနှုန်းများ**: မျှော်မှန်းရလဒ်များနှင့် အတည်ပြုအဆင့်များ တစ်သမတ်တည်းရှိသည်

#### အတည်ပြုပြီး
- ✅ Microsoft Foundry Models နမူနာသည် အပြည့်အဝ အလုပ်လုပ်နိုင်ကြောင်း `azd up`
- ✅ အကောင်အထည်ဖော်မှုဖိုင် ၁၁ ဖိုင်စလုံး၏ syntax မှန်ကန်ကြောင်း
- ✅ README ညွှန်ကြားချက်များသည် အမှန်တကယ်တပ်ဆင်မှု အတွေ့အကြုံနှင့် ကိုက်ညီကြောင်း
- ✅ စာရွက်စာတမ်းလင့်ခ်များကို နေရာ ၈ ခုကျော်တွင် အပ်ဒိတ်လုပ်ထားကြောင်း
- ✅ နမူနာအညွှန်းတွင် ပြည်တွင်းနမူနာ ၄ ခုကို မှန်ကန်စွာ ဖော်ပြထားကြောင်း
- ✅ ဇယားများတွင် ထပ်နေသော ပြင်ပလင့်ခ်များ မရှိကြောင်း
- ✅ လမ်းညွှန်ချက်အားလုံး မှန်ကန်ကြောင်း

#### နည်းပညာပိုင်းဆိုင်ရာ အကောင်အထည်ဖော်မှု
- **Microsoft Foundry Models ဗိသုကာ**: gpt-4.1 + Key Vault + Container Apps ပုံစံ
- **လုံခြုံရေး**: Managed Identity အသုံးပြုရန် အသင့်ဖြစ်ပြီး လျှို့ဝှက်ချက်များကို Key Vault တွင် သိမ်းဆည်းထားသည်
- **စောင့်ကြည့်ခြင်း**: Application Insights ပေါင်းစည်းမှု
- **ကုန်ကျစရိတ် စီမံခန့်ခွဲမှု**: တိုကင်ခြေရာခံခြင်းနှင့် အသုံးပြုမှု အကောင်းဆုံးဖြစ်အောင် ပြုလုပ်ခြင်း
- **တပ်ဆင်ခြင်း**: တစ်ခုတည်းသော `azd up` အပြည့်အစုံ ပြင်ဆင်တပ်ဆင်ရန် command

### [v3.6.0] - 2025-11-19

#### အဓိက အပ်ဒိတ်- Container App တပ်ဆင်မှု နမူနာများ
**ဤဗားရှင်းတွင် Azure Developer CLI ကို အသုံးပြုသည့်၊ ထုတ်လုပ်မှုအသုံးပြုရန် အသင့်ဖြစ်သော container အက်ပ်တပ်ဆင်မှု နမူနာများကို ပြည့်စုံစွာ ထည့်သွင်းထားသည် (AZD)ဖြင့် သင်ယူမှုလမ်းကြောင်းတွင် စာရွက်စာတမ်းအပြည့်အစုံနှင့် ပေါင်းစည်းမှုပါဝင်သည်.**

#### ထည့်သွင်းထားသည်
- **🚀 Container App နမူနာများ**: ပြည်တွင်းနမူနာအသစ်များကို `examples/container-app/`:
  - [အဓိကလမ်းညွှန်](examples/container-app/README.md)တွင် ထည့်သွင်းထားသည်- container ဖြင့်တပ်ဆင်မှုများ၊ အမြန်စတင်ခြင်း၊ ထုတ်လုပ်မှုနှင့် အဆင့်မြင့်ပုံစံများအကြောင်း အပြည့်အစုံခြုံငုံသုံးသပ်ချက်
  - [ရိုးရှင်းသော Flask API](../../examples/container-app/simple-flask-api)သုညသို့ ချဲ့လျှော့နိုင်ခြင်း၊ ကျန်းမာရေးစစ်ဆေးမှု၊ စောင့်ကြည့်ခြင်းနှင့် ပြဿနာဖြေရှင်းခြင်း ပါဝင်သည့် စတင်သူများအတွက် လွယ်ကူသော REST API
  - [Microservices ဗိသုကာ](../../examples/container-app/microservices)ထုတ်လုပ်မှုအသုံးပြုရန် အသင့်ဖြစ်သော ဝန်ဆောင်မှုမျိုးစုံ တပ်ဆင်မှု (API Gateway၊ Product၊ Order၊ User၊ Notification)အပြိုင်မလုပ်ဆောင်သော စာတိုပေးပို့မှု၊ Service Bus၊ Cosmos DB၊ Azure SQL၊ ဖြန့်ဝေခြေရာခံမှု၊ blue-green/canary တပ်ဆင်မှု
- **အကောင်းဆုံး လုပ်ထုံးလုပ်နည်းများ**: လုံခြုံရေး၊ စောင့်ကြည့်ခြင်း၊ ကုန်ကျစရိတ် အကောင်းဆုံးဖြစ်အောင် ပြုလုပ်ခြင်းနှင့် CI/container ဖြင့်လုပ်ဆောင်သော workload များအတွက် CD လမ်းညွှန်ချက်
- **ကုဒ်နမူနာများ**: အပြည့်အစုံ `azure.yaml`၊ Bicep templates နှင့် ဘာသာစကားမျိုးစုံသုံး ဝန်ဆောင်မှု အကောင်အထည်ဖော်မှုများ (Python၊ Node.js၊ C#၊ Go)
- **စမ်းသပ်ခြင်းနှင့် ပြဿနာဖြေရှင်းခြင်း**: အစမှအဆုံး စမ်းသပ်မှုအခြေအနေများ၊ စောင့်ကြည့်ရန် command များ၊ ပြဿနာဖြေရှင်းရန် လမ်းညွှန်ချက်

#### ပြောင်းလဲထားသည်
- **README.md**: "Local Examples - Container Applications" အောက်တွင် container app နမူနာအသစ်များကို ဖော်ပြပြီး လင့်ခ်ချိတ်ရန် အပ်ဒိတ်လုပ်ထားသည်
- **နမူနာများ/README.md**: container app နမူနာများကို ထင်ရှားစေရန်၊ နှိုင်းယှဉ်မှုဇယားတွင် ထည့်သွင်းရန်နှင့် နည်းပညာ/ဗိသုကာဆိုင်ရာ ကိုးကားချက်များကို အပ်ဒိတ်လုပ်ရန် ပြင်ဆင်ထားသည်
- **သင်ရိုးညွှန်းတမ်းနှင့် လေ့လာမှုလမ်းညွှန်**: သက်ဆိုင်ရာအခန်းများတွင် container app နမူနာအသစ်များနှင့် တပ်ဆင်မှုပုံစံများကို ကိုးကားရန် အပ်ဒိတ်လုပ်ထားသည်

#### အတည်ပြုပြီး
- ✅ နမူနာအသစ်အားလုံးကို `azd up` ဖြင့် တပ်ဆင်နိုင်ပြီး အကောင်းဆုံးလုပ်ထုံးလုပ်နည်းများကို လိုက်နာကြောင်း
- ✅ စာရွက်စာတမ်းအချင်းချင်း လင့်ခ်များနှင့် လမ်းညွှန်မှုကို အပ်ဒိတ်လုပ်ထားကြောင်း
- ✅ နမူနာများတွင် စတင်သူမှ အဆင့်မြင့်အထိ အခြေအနေများ၊ ထုတ်လုပ်မှုသုံး microservices များပါဝင်ကြောင်း

#### မှတ်စုများ
- **အကျယ်အဝန်း**: အင်္ဂလိပ်စာဖြင့် ရေးသားထားသော စာရွက်စာတမ်းများနှင့် နမူနာများသာ
- **နောက်အဆင့်များ**: အနာဂတ်ထုတ်ဝေမှုများတွင် အဆင့်မြင့် container ပုံစံများနှင့် CI/CD အလိုအလျောက်လုပ်ဆောင်မှုကို ထပ်မံထည့်သွင်းရန်

### [v3.5.0] - 2025-11-19

#### ထုတ်ကုန်အမည် ပြန်လည်တံဆိပ်တပ်ခြင်း- Microsoft Foundry
**ဤဗားရှင်းတွင် Microsoft ၏ တရားဝင်အမည်ပြောင်းလဲမှုကို ထင်ဟပ်စေရန် အင်္ဂလိပ်စာဖြင့် ရေးသားထားသော စာရွက်စာတမ်းအားလုံးတွင် "Microsoft Foundry" မှ "Microsoft Foundry" သို့ ထုတ်ကုန်အမည်ကို ပြည့်စုံစွာ ပြောင်းလဲထားသည်.**

#### ပြောင်းလဲထားသည်
- **🔄 ထုတ်ကုန်အမည် အပ်ဒိတ်**: "Microsoft Foundry" မှ "Microsoft Foundry" သို့ အမည်ပြောင်းလဲမှု အပြည့်အစုံ
  - အင်္ဂလိပ်စာဖြင့် ရေးသားထားသော စာရွက်စာတမ်းများတစ်လျှောက် ကိုးကားချက်အားလုံးကို `docs/` ဖိုင်တွဲတွင် အပ်ဒိတ်လုပ်ထားသည်
  - ဖိုင်တွဲအမည် ပြောင်းထားသည်- `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - ဖိုင်အမည် ပြောင်းထားသည်- `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - စာရွက်စာတမ်းဖိုင် ၇ ဖိုင်တွင် အကြောင်းအရာကိုးကားချက် စုစုပေါင်း ၂၃ ခု အပ်ဒိတ်လုပ်ထားသည်

- **📁 ဖိုင်တွဲဖွဲ့စည်းပုံ ပြောင်းလဲမှုများ**:
  - `docs/ai-foundry/` အမည်ပြောင်းထားပြီး `docs/microsoft-foundry/`
  - ဖိုင်တွဲဖွဲ့စည်းပုံအသစ်နှင့် ကိုက်ညီစေရန် အပြန်အလှန်ကိုးကားချက်အားလုံးကို အပ်ဒိတ်လုပ်ထားသည်
  - စာရွက်စာတမ်းအားလုံးတွင် လမ်းညွှန်လင့်ခ်များကို အတည်ပြုထားသည်

- **📄 ဖိုင်အမည် ပြောင်းလဲမှုများ**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - ဖိုင်အမည်အသစ်ကို ညွှန်းရန် အတွင်းပိုင်းလင့်ခ်အားလုံးကို အပ်ဒိတ်လုပ်ထားသည်

#### အပ်ဒိတ်လုပ်ထားသော ဖိုင်များ
- **အခန်းဆိုင်ရာ စာရွက်စာတမ်းများ** (ဖိုင် ၇ ဖိုင်):
  - `docs/microsoft-foundry/ai-model-deployment.md` - လမ်းညွှန်လင့်ခ် ၃ ခု အပ်ဒိတ်လုပ်ထားသည်
  - `docs/microsoft-foundry/ai-workshop-lab.md` - ထုတ်ကုန်အမည်ကိုးကားချက် ၄ ခု အပ်ဒိတ်လုပ်ထားသည်
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - Microsoft Foundry ကို အသုံးပြုထားပြီးဖြစ်သည် (ယခင်အပ်ဒိတ်များမှ)
  - `docs/microsoft-foundry/production-ai-practices.md` - ကိုးကားချက် ၃ ခု အပ်ဒိတ်လုပ်ထားသည် (ခြုံငုံသုံးသပ်ချက်၊ အသိုင်းအဝိုင်းမှ အကြံပြုချက်၊ စာရွက်စာတမ်းများ)
  - `docs/getting-started/azd-basics.md` - အပြန်အလှန်ကိုးကားသည့် လင့်ခ် ၄ ခု အပ်ဒိတ်လုပ်ထားသည်
  - `docs/getting-started/first-project.md` - အခန်းလမ်းညွှန်လင့်ခ် ၂ ခု အပ်ဒိတ်လုပ်ထားသည်
  - `docs/getting-started/installation.md` - နောက်အခန်းသို့သွားရန် လင့်ခ် ၂ ခု အပ်ဒိတ်လုပ်ထားသည်
  - `docs/troubleshooting/ai-troubleshooting.md` - ကိုးကားချက် ၃ ခု အပ်ဒိတ်လုပ်ထားသည် (လမ်းညွှန်မှု၊ Discord အသိုင်းအဝိုင်း)
  - `docs/troubleshooting/common-issues.md` - လမ်းညွှန်လင့်ခ် ၁ ခု အပ်ဒိတ်လုပ်ထားသည်
  - `docs/troubleshooting/debugging.md` - လမ်းညွှန်လင့်ခ် ၁ ခု အပ်ဒိတ်လုပ်ထားသည်

- **သင်ရိုးဖွဲ့စည်းပုံ ဖိုင်များ** (ဖိုင် ၂ ဖိုင်):
  - `README.md` - ကိုးကားချက် ၁၇ ခု အပ်ဒိတ်လုပ်ထားသည် (သင်ရိုးခြုံငုံသုံးသပ်ချက်၊ အခန်းခေါင်းစဉ်များ၊ templates အပိုင်း၊ အသိုင်းအဝိုင်းဆိုင်ရာ အမြင်များ)
  - `course-outline.md` - ကိုးကားချက် ၁၄ ခု အပ်ဒိတ်လုပ်ထားသည် (ခြုံငုံသုံးသပ်ချက်၊ သင်ယူမှုရည်မှန်းချက်များ၊ အခန်းအရင်းအမြစ်များ)

#### အတည်ပြုပြီး
- ✅ အင်္ဂလိပ်စာစာရွက်စာတမ်းများတွင် "ai-foundry" ဖိုင်တွဲလမ်းကြောင်း ကိုးကားချက် လုံးဝမကျန်ကြောင်း
- ✅ အင်္ဂလိပ်စာစာရွက်စာတမ်းများတွင် "Microsoft Foundry" ထုတ်ကုန်အမည် ကိုးကားချက် လုံးဝမကျန်ကြောင်း
- ✅ ဖိုင်တွဲဖွဲ့စည်းပုံအသစ်ဖြင့် လမ်းညွှန်လင့်ခ်အားလုံး အလုပ်လုပ်ကြောင်း
- ✅ ဖိုင်နှင့် ဖိုင်တွဲအမည်ပြောင်းလဲမှုများ အောင်မြင်စွာ ပြီးစီးကြောင်း
- ✅ အခန်းများအကြား အပြန်အလှန်ကိုးကားချက်များကို အတည်ပြုပြီးကြောင်း

#### မှတ်စုများ
- **အကျယ်အဝန်း**: ပြောင်းလဲမှုများကို အင်္ဂလိပ်စာဖြင့် ရေးသားထားသော စာရွက်စာတမ်းများ၏ `docs/` ဖိုင်တွဲတွင်သာ ပြုလုပ်ထားသည်
- **ဘာသာပြန်များ**: ဘာသာပြန်ဖိုင်တွဲများကို (`translations/`) ဤဗားရှင်းတွင် အပ်ဒိတ်မလုပ်ထားပါ
- **အလုပ်ရုံ**: အလုပ်ရုံဆိုင်ရာ အကြောင်းအရာများကို (`workshop/`) ဤဗားရှင်းတွင် အပ်ဒိတ်မလုပ်ထားပါ
- **နမူနာများ**: နမူနာဖိုင်များတွင် ယခင်အမည်ကို ကိုးကားထားဆဲ ဖြစ်နိုင်ပြီး (အနာဂတ်အပ်ဒိတ်တွင် ပြင်ဆင်သွားမည်)
- **ပြင်ပလင့်ခ်များ**: ပြင်ပ URL များနှင့် GitHub repository ကိုးကားချက်များကို မပြောင်းလဲထားပါ

#### ပံ့ပိုးသူများအတွက် ပြောင်းရွှေ့ခြင်း လမ်းညွှန်
သင့်တွင် ဖွဲ့စည်းပုံဟောင်းကို ကိုးကားထားသော ဒေသတွင်း branch များ သို့မဟုတ် စာရွက်စာတမ်းများ ရှိပါက-
1. ဖိုင်တွဲကိုးကားချက်များကို အပ်ဒိတ်လုပ်ရန်- `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. ဖိုင်ကိုးကားချက်များကို အပ်ဒိတ်လုပ်ရန်- `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. ထုတ်ကုန်အမည်ကို အစားထိုးရန်- "Microsoft Foundry" → "Microsoft Foundry"
4. အတွင်းပိုင်း စာရွက်စာတမ်းလင့်ခ်များ အလုပ်လုပ်နေဆဲဖြစ်ကြောင်း အတည်ပြုပါ

---

### [v3.4.0] - 2025-10-24

#### အခြေခံအဆောက်အအုံ ကြိုတင်ကြည့်ရှုမှုနှင့် အတည်ပြုမှု မြှင့်တင်ချက်များ
**ဤဗားရှင်းတွင် Azure Developer CLI ၏ ကြိုတင်ကြည့်ရှုနိုင်သည့် လုပ်ဆောင်ချက်အသစ်အတွက် အပြည့်အစုံ ပံ့ပိုးမှုကို ထည့်သွင်းထားပြီး အလုပ်ရုံအသုံးပြုသူများ၏ အတွေ့အကြုံကို မြှင့်တင်ထားသည်.**

#### ထည့်သွင်းထားသည်
- **🧪 azd provision --preview လုပ်ဆောင်ချက်ဆိုင်ရာ စာရွက်စာတမ်း**: အခြေခံအဆောက်အအုံ ကြိုတင်ကြည့်ရှုနိုင်မှုအသစ်ကို ပြည့်စုံစွာ ဖော်ပြထားသည်
  - အကျဉ်းချုပ်စာရွက်တွင် command ကိုးကားချက်နှင့် အသုံးပြုပုံနမူနာများ
  - အသုံးပြုမှုအခြေအနေများနှင့် အကျိုးကျေးဇူးများပါဝင်သည့် တပ်ဆင်ရေးလမ်းညွှန်တွင် အသေးစိတ်ပေါင်းစည်းမှု
  - ပိုမိုလုံခြုံသော တပ်ဆင်မှုအတည်ပြုခြင်းအတွက် ကြိုတင်စစ်ဆေးမှုနှင့် ပေါင်းစည်းထားသည်
  - လုံခြုံရေးကို ဦးစားပေးသည့် တပ်ဆင်မှုလုပ်ထုံးလုပ်နည်းများနှင့်အတူ စတင်လမ်းညွှန်ကို အပ်ဒိတ်လုပ်ထားသည်
- **🚧 အလုပ်ရုံအခြေအနေ ပြဘန်နာ**: အလုပ်ရုံ ဖွံ့ဖြိုးတိုးတက်မှုအခြေအနေကို ဖော်ပြသည့် ပရော်ဖက်ရှင်နယ် HTML ဘန်နာ
  - သုံးစွဲသူများကို ရှင်းလင်းစွာ အသိပေးနိုင်ရန် ဆောက်လုပ်ရေးညွှန်ပြချက်များပါသည့် gradient ဒီဇိုင်း
  - ပွင့်လင်းမြင်သာမှုအတွက် နောက်ဆုံးအပ်ဒိတ်လုပ်သည့် အချိန်တံဆိပ်
  - စက်အမျိုးအစားအားလုံးအတွက် အဆင်ပြေစေသော မိုဘိုင်းတုံ့ပြန်မှုပုံစံ

#### မြှင့်တင်ထားသည်
- **အခြေခံအဆောက်အအုံ လုံခြုံရေး**: တပ်ဆင်မှုဆိုင်ရာ စာရွက်စာတမ်းတစ်လျှောက် ကြိုတင်ကြည့်ရှုမှုလုပ်ဆောင်ချက်ကို ပေါင်းစည်းထားသည်
- **တပ်ဆင်မှုမတိုင်မီ အတည်ပြုခြင်း**: အလိုအလျောက်လုပ်ဆောင်သော script များတွင် အခြေခံအဆောက်အအုံ ကြိုတင်ကြည့်ရှုမှု စမ်းသပ်ခြင်း ပါဝင်လာသည်
- **Developer လုပ်ငန်းစဉ်**: အကောင်းဆုံးလုပ်ထုံးလုပ်နည်းအဖြစ် ကြိုတင်ကြည့်ရှုမှုပါဝင်ရန် command အစီအစဉ်များကို အပ်ဒိတ်လုပ်ထားသည်
- **အလုပ်ရုံ အတွေ့အကြုံ**: အကြောင်းအရာ ဖွံ့ဖြိုးတိုးတက်မှုအခြေအနေနှင့်ပတ်သက်၍ အသုံးပြုသူများ၏ မျှော်လင့်ချက်များကို ရှင်းလင်းစွာ သတ်မှတ်ထားသည်

#### ပြောင်းလဲထားသည်
- **တပ်ဆင်မှု အကောင်းဆုံးလုပ်ထုံးလုပ်နည်းများ**: ကြိုတင်ကြည့်ရှုခြင်းကို ဦးစားပေးသည့် လုပ်ငန်းစဉ်ကို ယခု အကြံပြုထားသော နည်းလမ်းအဖြစ် သတ်မှတ်ထားသည်
- **စာရွက်စာတမ်း အစီအစဉ်**: သင်ယူမှုလုပ်ငန်းစဉ်တွင် အခြေခံအဆောက်အအုံ အတည်ပြုခြင်းကို ပိုမိုစောစီးစွာ ရွှေ့ထားသည်
- **အလုပ်ရုံ တင်ပြပုံ**: ဖွံ့ဖြိုးတိုးတက်မှု အချိန်ဇယားကို ရှင်းလင်းဖော်ပြသည့် ပရော်ဖက်ရှင်နယ် အခြေအနေဆိုင်ရာ အသိပေးချက်

#### တိုးတက်ကောင်းမွန်လာသည်
- **လုံခြုံရေးကို ဦးစားပေးသည့် နည်းလမ်း**: အခြေခံအဆောက်အအုံ ပြောင်းလဲမှုများကို တပ်ဆင်ခြင်းမပြုမီ အတည်ပြုနိုင်ပြီ
- **အဖွဲ့လိုက် ပူးပေါင်းဆောင်ရွက်မှု**: ကြိုတင်ကြည့်ရှုမှုရလဒ်များကို ပြန်လည်သုံးသပ်ခြင်းနှင့် အတည်ပြုခြင်းအတွက် မျှဝေနိုင်သည်
- **ကုန်ကျစရိတ် သတိပြုမှု**: အရင်းအမြစ်များကို ပြင်ဆင်မတင်မီ ၎င်းတို့၏ကုန်ကျစရိတ်ကို ပိုမိုနားလည်နိုင်သည်
- **အန္တရာယ် လျှော့ချခြင်း**: ကြိုတင်အတည်ပြုခြင်းဖြင့် တပ်ဆင်မှုမအောင်မြင်မှုများ လျော့နည်းလာသည်

#### နည်းပညာပိုင်းဆိုင်ရာ အကောင်အထည်ဖော်မှု
- **စာရွက်စာတမ်းများစွာတွင် ပေါင်းစည်းခြင်း**: အဓိကဖိုင် ၄ ဖိုင်တွင် ကြိုတင်ကြည့်ရှုမှုလုပ်ဆောင်ချက်ကို မှတ်တမ်းတင်ထားသည်
- **Command ပုံစံများ**: စာရွက်စာတမ်းတစ်လျှောက် syntax နှင့် နမူနာများ တစ်သမတ်တည်းရှိသည်
- **အကောင်းဆုံးလုပ်ထုံးလုပ်နည်းများ ပေါင်းစည်းခြင်း**: အတည်ပြုလုပ်ငန်းစဉ်များနှင့် script များတွင် ကြိုတင်ကြည့်ရှုမှု ပါဝင်သည်
- **မြင်သာသော ညွှန်ပြချက်များ**: လွယ်ကူစွာ ရှာဖွေတွေ့ရှိနိုင်ရန် NEW လုပ်ဆောင်ချက်ဟု ရှင်းလင်းစွာ မှတ်သားထားသည်

#### အလုပ်ရုံ အခြေခံအဆောက်အအုံ
- **အခြေအနေ အသိပေးခြင်း**: gradient ပုံစံဒီဇိုင်းပါ ပရော်ဖက်ရှင်နယ် HTML ဘန်နာ
- **အသုံးပြုသူ အတွေ့အကြုံ**: ဖွံ့ဖြိုးတိုးတက်မှုအခြေအနေကို ရှင်းလင်းဖော်ပြခြင်းဖြင့် ရှုပ်ထွေးမှုကို ကာကွယ်ပေးသည်
- **ပရော်ဖက်ရှင်နယ် တင်ပြမှု**: မျှော်လင့်ချက်များကို ရှင်းလင်းသတ်မှတ်ပေးရင်း repository ၏ ယုံကြည်စိတ်ချရမှုကို ထိန်းသိမ်းထားသည်
- **အချိန်ဇယား ပွင့်လင်းမြင်သာမှု**: တာဝန်ခံမှုအတွက် ၂၀၂၅ ခုနှစ် အောက်တိုဘာလတွင် နောက်ဆုံးအပ်ဒိတ်လုပ်ထားကြောင်း အချိန်တံဆိပ်ဖော်ပြသည်

### [v3.3.0] - 2025-09-24

#### အလုပ်ရုံပစ္စည်းများနှင့် အပြန်အလှန်တုံ့ပြန် သင်ယူမှုအတွေ့အကြုံကို မြှင့်တင်ခြင်း
**ဤဗားရှင်းတွင် browser အခြေပြု အပြန်အလှန်တုံ့ပြန်လမ်းညွှန်များနှင့် စနစ်တကျဖွဲ့စည်းထားသော သင်ယူမှုလမ်းကြောင်းများပါဝင်သည့် အလုပ်ရုံပစ္စည်းများကို ပြည့်စုံစွာ ထည့်သွင်းထားသည်.**

#### ထည့်သွင်းထားသည်
- **🎥 အပြန်အလှန်တုံ့ပြန်နိုင်သော အလုပ်ရုံလမ်းညွှန်**: MkDocs ကြိုတင်ကြည့်ရှုနိုင်စွမ်းပါဝင်သည့် browser အခြေပြု အလုပ်ရုံအတွေ့အကြုံ
- **📝 စနစ်တကျဖွဲ့စည်းထားသော အလုပ်ရုံညွှန်ကြားချက်များ**: ရှာဖွေတွေ့ရှိခြင်းမှ စိတ်ကြိုက်ပြင်ဆင်ခြင်းအထိ အဆင့် ၇ ဆင့်ပါ လမ်းညွှန်သင်ယူမှုလမ်းကြောင်း
  - 0-မိတ်ဆက်- အလုပ်ရုံအကြောင်း ခြုံငုံသုံးသပ်ချက်နှင့် စတင်ပြင်ဆင်ခြင်း
  - 1-AI-Template-ရွေးချယ်ခြင်း- Template ရှာဖွေခြင်းနှင့် ရွေးချယ်ခြင်းလုပ်ငန်းစဉ်
  - 2-AI-Template-အတည်ပြုခြင်း- တပ်ဆင်ခြင်းနှင့် အတည်ပြုခြင်းလုပ်ထုံးလုပ်နည်းများ
  - 3-AI-Template-ခွဲခြမ်းလေ့လာခြင်း- Template ဗိသုကာကို နားလည်ခြင်း
  - 4-AI-Template-ဖွဲ့စည်းသတ်မှတ်ခြင်း- ဖွဲ့စည်းသတ်မှတ်မှုနှင့် စိတ်ကြိုက်ပြင်ဆင်ခြင်း
  - 5-AI-Template-စိတ်ကြိုက်ပြင်ဆင်ခြင်း- အဆင့်မြင့်ပြုပြင်မွမ်းမံမှုများနှင့် ထပ်မံပြင်ဆင်ခြင်းများ
  - 6-အခြေခံအဆောက်အအုံ ဖျက်သိမ်းခြင်း- ရှင်းလင်းခြင်းနှင့် အရင်းအမြစ် စီမံခန့်ခွဲခြင်း
  - 7-အနှစ်ချုပ်- အနှစ်ချုပ်နှင့် နောက်အဆင့်များ
- **🛠️ အလုပ်ရုံ ကိရိယာများ**: သင်ယူမှုအတွေ့အကြုံကို မြှင့်တင်ရန် Material theme ပါဝင်သည့် MkDocs ဖွဲ့စည်းပုံ
- **🎯 လက်တွေ့လုပ်ဆောင်ရင်း သင်ယူမှုလမ်းကြောင်း**: အဆင့် ၃ ဆင့်ပါ နည်းစနစ် (ရှာဖွေတွေ့ရှိခြင်း → တပ်ဆင်ခြင်း → စိတ်ကြိုက်ပြင်ဆင်ခြင်း)
- **📱 GitHub Codespaces ပေါင်းစည်းမှု**: ဖွံ့ဖြိုးရေးပတ်ဝန်းကျင်ကို အလွယ်တကူ ပြင်ဆင်အသုံးပြုနိုင်ခြင်း

#### မြှင့်တင်ထားသည်
- **AI အလုပ်ရုံ လေ့ကျင့်ခန်း**: ၂-၃ နာရီကြာ စနစ်တကျသင်ယူမှုအတွေ့အကြုံ အပြည့်အစုံဖြင့် တိုးချဲ့ထားသည်
- **အလုပ်ရုံ စာရွက်စာတမ်းများ**: လမ်းညွှန်မှုနှင့် ရုပ်ပုံအထောက်အကူများပါဝင်သည့် ပရော်ဖက်ရှင်နယ် တင်ပြပုံ
- **သင်ယူမှု အဆင့်ဆင့်တိုးတက်မှု**: Template ရွေးချယ်ခြင်းမှ ထုတ်လုပ်မှုတပ်ဆင်ခြင်းအထိ အဆင့်လိုက် လမ်းညွှန်ချက် ရှင်းလင်းသည်
- **Developer အတွေ့အကြုံ**: ဖွံ့ဖြိုးရေးလုပ်ငန်းစဉ်များကို ချောမွေ့စေရန် ပေါင်းစည်းထားသော ကိရိယာများ

#### တိုးတက်ကောင်းမွန်လာသည်
- **အသုံးပြုရ လွယ်ကူမှု**: ရှာဖွေခြင်း၊ ကူးယူခြင်းနှင့် အပြင်အဆင်ပြောင်းခြင်း လုပ်ဆောင်ချက်ပါ browser အခြေပြု အင်တာဖေ့စ်
- **မိမိအရှိန်အတိုင်း သင်ယူခြင်း**: မတူညီသော သင်ယူမှုအမြန်နှုန်းများကို လိုက်လျောညီထွေဖြစ်စေသော ပြောင်းလွယ်ပြင်လွယ် အလုပ်ရုံဖွဲ့စည်းပုံ
- **လက်တွေ့အသုံးချခြင်း**: လက်တွေ့ဘဝနှင့် နီးစပ်သော AI template တပ်ဆင်မှု အခြေအနေများ
- **အသိုင်းအဝိုင်း ပေါင်းစည်းမှု**: အလုပ်ရုံပံ့ပိုးမှုနှင့် ပူးပေါင်းဆောင်ရွက်မှုအတွက် Discord ပေါင်းစည်းမှု

#### အလုပ်ရုံ လုပ်ဆောင်ချက်များ
- **ထည့်သွင်းတည်ဆောက်ထားသော ရှာဖွေမှု**: သော့ချက်စာလုံးများနှင့် သင်ခန်းစာများကို အမြန်ရှာဖွေခြင်း
- **ကုဒ်ဘလောက်များကို ကူးယူရန်**: ကုဒ်နမူနာအားလုံးတွင် မောက်စ်တင်ပြီး ကူးယူနိုင်သည့် လုပ်ဆောင်ချက်
- **အပြင်အဆင် ပြောင်းရန်**: အမှောင်/နှစ်သက်မှုအမျိုးမျိုးအတွက် အလင်းမုဒ်ကို ပံ့ပိုးပေးသည်
- **ရုပ်ပုံဆိုင်ရာ ပစ္စည်းများ**: နားလည်မှု ပိုမိုကောင်းမွန်စေရန် ဖန်သားပြင်ဓာတ်ပုံများနှင့် ပုံကြမ်းများ
- **အကူအညီ ပေါင်းစည်းမှု**: အသိုင်းအဝိုင်းထံမှ အကူအညီရယူရန် Discord သို့ တိုက်ရိုက်ဝင်ရောက်နိုင်သည်

### [v3.2.0] - 2025-09-17

#### အဓိကလမ်းညွှန်မှုကို ပြန်လည်ဖွဲ့စည်းခြင်းနှင့် အခန်းအခြေပြု သင်ယူမှုစနစ်
**ဤဗားရှင်းတွင် repository တစ်ခုလုံးအနှံ့ လမ်းညွှန်မှုကို ပိုမိုကောင်းမွန်စေပြီး အခန်းအခြေပြု သင်ယူမှုပုံစံကို ကျယ်ကျယ်ပြန့်ပြန့် မိတ်ဆက်ထားသည်.**

#### ထည့်သွင်းထားသည်
- **📚 အခန်းအခြေပြု သင်ယူမှုစနစ်**: သင်တန်းတစ်ခုလုံးကို အဆင့်လိုက်သင်ယူနိုင်သော အခန်း ၈ ခန်းအဖြစ် ပြန်လည်ဖွဲ့စည်းထားသည်
  - အခန်း ၁: အခြေခံနှင့် အမြန်စတင်ခြင်း (⭐ - ၃၀-၄၅ မိနစ်)
  - အခန်း ၂: AI ကို ဦးစားပေးသော ဖွံ့ဖြိုးတည်ဆောက်မှု (⭐⭐ - ၁-၂ နာရီ)
  - အခန်း ၃: ဖွဲ့စည်းမှုနှင့် အထောက်အထားစိစစ်ခြင်း (⭐⭐ - ၄၅-၆၀ မိနစ်)
  - အခန်း ၄: ကုဒ်အဖြစ် အခြေခံအဆောက်အအုံနှင့် ဖြန့်ချိတင်သွင်းခြင်း (⭐⭐⭐ - ၁-၁.၅ နာရီ)
  - အခန်း ၅: အေးဂျင့်များစွာပါဝင်သော AI ဖြေရှင်းချက်များ (⭐⭐⭐⭐ - ၂-၃ နာရီ)
  - အခန်း ၆: ဖြန့်ချိတင်သွင်းမှုမတိုင်မီ အတည်ပြုခြင်းနှင့် စီမံကိန်းရေးဆွဲခြင်း (⭐⭐ - ၁ နာရီ)
  - အခန်း ၇: ပြဿနာဖြေရှင်းခြင်းနှင့် အမှားရှာဖွေပြင်ဆင်ခြင်း (⭐⭐ - ၁-၁.၅ နာရီ)
  - အခန်း ၈: ထုတ်လုပ်မှုပတ်ဝန်းကျင်နှင့် လုပ်ငန်းကြီးဆိုင်ရာ ပုံစံများ (⭐⭐⭐⭐ - ၂-၃ နာရီ)
- **📚 ပြည့်စုံသော လမ်းညွှန်မှုစနစ်**: စာရွက်စာတမ်းအားလုံးတွင် တစ်သမတ်တည်းရှိသော လမ်းညွှန်ခေါင်းစီးများနှင့် အောက်ခြေစာများ
- **🎯 တိုးတက်မှုကို ခြေရာခံခြင်း**: သင်တန်းပြီးဆုံးမှု စစ်ဆေးရန်စာရင်းနှင့် သင်ယူမှုအတည်ပြုစနစ်
- **🗺သင်ယူမှုလမ်းကြောင်း လမ်းညွှန်ချက်**: အတွေ့အကြုံအဆင့်နှင့် ရည်မှန်းချက်အမျိုးမျိုးအတွက် ရှင်းလင်းသော စတင်ရန်နေရာများ
- **🔗 အပြန်အလှန်ကိုးကား လမ်းညွှန်မှု**: ဆက်စပ်အခန်းများနှင့် ကြိုတင်လိုအပ်ချက်များကို ရှင်းလင်းစွာ ချိတ်ဆက်ထားသည်

#### ပိုမိုကောင်းမွန်အောင် ပြုလုပ်ထားသည်
- **README ဖွဲ့စည်းပုံ**: အခန်းအလိုက် ဖွဲ့စည်းထားသော သင်ယူရေးပလက်ဖောင်းအဖြစ် ပြောင်းလဲထားသည်
- **စာရွက်စာတမ်း လမ်းညွှန်မှု**: ယခုအခါ စာမျက်နှာတိုင်းတွင် အခန်းအကြောင်းအရာနှင့် တိုးတက်လေ့လာရန် လမ်းညွှန်ချက် ပါဝင်သည်
- **နမူနာပုံစံများကို ဖွဲ့စည်းခြင်း**: နမူနာများနှင့် နမူနာပုံစံများကို သင့်လျော်သော သင်ယူမှုအခန်းများနှင့် ချိတ်ဆက်ထားသည်
- **အရင်းအမြစ်များ ပေါင်းစည်းခြင်း**: အကျဉ်းချုပ်လမ်းညွှန်များ၊ FAQ များနှင့် လေ့လာမှုလမ်းညွှန်များကို သက်ဆိုင်ရာအခန်းများနှင့် ချိတ်ဆက်ထားသည်
- **အလုပ်ရုံဆွေးနွေးပွဲ ပေါင်းစည်းခြင်း**: လက်တွေ့ဓာတ်ခွဲခန်းများကို အခန်းများစွာ၏ သင်ယူမှုရည်မှန်းချက်များနှင့် ချိတ်ဆက်ထားသည်

#### ပြောင်းလဲထားသည်
- **သင်ယူမှု အစဉ်အဆက်**: အစဉ်လိုက် စာရွက်စာတမ်းများမှ လိုက်လျောညီထွေရှိသော အခန်းအခြေပြု သင်ယူမှုပုံစံသို့ ပြောင်းလဲထားသည်
- **ဖွဲ့စည်းမှုလမ်းညွှန် နေရာချထားမှု**: သင်ယူမှုအစဉ်အဆက် ပိုမိုကောင်းမွန်စေရန် ဖွဲ့စည်းမှုလမ်းညွှန်ကို အခန်း ၃ သို့ ရွှေ့ထားသည်
- **AI အကြောင်းအရာ ပေါင်းစည်းမှု**: သင်ယူမှုခရီးစဉ်တစ်လျှောက် AI သီးသန့်အကြောင်းအရာများကို ပိုမိုကောင်းမွန်စွာ ပေါင်းစည်းထားသည်
- **ထုတ်လုပ်မှုပတ်ဝန်းကျင် အကြောင်းအရာ**: လုပ်ငန်းကြီးများအတွက် အဆင့်မြင့်ပုံစံများကို အခန်း ၈ တွင် စုစည်းထားသည်

#### ပိုမိုကောင်းမွန်အောင် ပြုလုပ်ထားသည်
- **အသုံးပြုသူ အတွေ့အကြုံ**: ရှင်းလင်းသော လမ်းညွှန် breadcrumbs များနှင့် အခန်းအလိုက် တိုးတက်မှုညွှန်းကိန်းများ
- **အသုံးပြုနိုင်မှု**: သင်တန်းတစ်လျှောက် ပိုမိုလွယ်ကူစွာ သွားလာနိုင်ရန် တစ်သမတ်တည်းရှိသော လမ်းညွှန်ပုံစံများ
- **ပရော်ဖက်ရှင်နယ် တင်ပြမှုပုံစံ**: ပညာရေးနှင့် လုပ်ငန်းခွင်သင်တန်းများအတွက် သင့်လျော်သော တက္ကသိုလ်ပုံစံ သင်တန်းဖွဲ့စည်းပုံ
- **သင်ယူမှု ထိရောက်မှု**: ဖွဲ့စည်းပုံကို ပိုမိုကောင်းမွန်စေခြင်းဖြင့် သက်ဆိုင်ရာအကြောင်းအရာကို ရှာဖွေရန် အချိန်လျှော့ချနိုင်သည်

#### နည်းပညာပိုင်း အကောင်အထည်ဖော်မှု
- **လမ်းညွှန်ခေါင်းစီးများ**: စာရွက်စာတမ်းဖိုင် ၄၀ ကျော်တွင် အခန်းလမ်းညွှန်မှုကို စံသတ်မှတ်ထားသည်
- **အောက်ခြေ လမ်းညွှန်မှု**: တစ်သမတ်တည်းရှိသော တိုးတက်လေ့လာရန် လမ်းညွှန်ချက်များနှင့် အခန်းပြီးဆုံးမှု ညွှန်းကိန်းများ
- **အပြန်အလှန်လင့်ခ် ချိတ်ဆက်မှု**: ဆက်စပ်အယူအဆများကို ချိတ်ဆက်ပေးသည့် ပြည့်စုံသော အတွင်းပိုင်းလင့်ခ်စနစ်
- **အခန်းများနှင့် ချိတ်ဆက်သတ်မှတ်ခြင်း**: နမူနာပုံစံများနှင့် နမူနာများကို သင်ယူမှုရည်မှန်းချက်များနှင့် ရှင်းလင်းစွာ ချိတ်ဆက်ထားသည်

#### လေ့လာမှုလမ်းညွှန်ကို ပိုမိုကောင်းမွန်အောင် ပြုလုပ်ခြင်း
- **📚 ပြည့်စုံသော သင်ယူမှုရည်မှန်းချက်များ**: အခန်း ၈ ခန်းပါစနစ်နှင့် ကိုက်ညီစေရန် လေ့လာမှုလမ်းညွှန်ကို ပြန်လည်ဖွဲ့စည်းထားသည်
- **🎯 အခန်းအခြေပြု အကဲဖြတ်မှု**: အခန်းတစ်ခုစီတွင် သီးခြားသင်ယူမှုရည်မှန်းချက်များနှင့် လက်တွေ့လေ့ကျင့်ခန်းများ ပါဝင်သည်
- **📋 တိုးတက်မှုကို ခြေရာခံခြင်း**: တိုင်းတာနိုင်သော ရလဒ်များနှင့် ပြီးဆုံးမှုစစ်ဆေးရန်စာရင်းပါဝင်သည့် အပတ်စဉ်သင်ယူမှုအချိန်ဇယား
- **❓ အကဲဖြတ်မေးခွန်းများ**: အခန်းတစ်ခုစီအတွက် ပရော်ဖက်ရှင်နယ်ရလဒ်များပါဝင်သော အသိပညာစစ်ဆေးမေးခွန်းများ
- **🛠လက်တွေ့လေ့ကျင့်ခန်းများ**: တကယ့်ဖြန့်ချိတင်သွင်းမှု အခြေအနေများနှင့် ပြဿနာဖြေရှင်းခြင်းပါဝင်သည့် လက်တွေ့လုပ်ဆောင်မှုများ
- **📊 ကျွမ်းကျင်မှု တိုးတက်မှု**: အခြေခံအယူအဆများမှ လုပ်ငန်းကြီးဆိုင်ရာ ပုံစံများအထိ ရှင်းလင်းစွာ တိုးတက်သင်ယူနိုင်ပြီး အသက်မွေးဝမ်းကျောင်း ဖွံ့ဖြိုးမှုကို အလေးထားသည်
- **🎓 အသိအမှတ်ပြုလက်မှတ် မူဘောင်**: ပရော်ဖက်ရှင်နယ် ဖွံ့ဖြိုးတိုးတက်မှုရလဒ်များနှင့် အသိုင်းအဝိုင်း၏ အသိအမှတ်ပြုမှုစနစ်
- **⏱အချိန်ဇယား စီမံခန့်ခွဲမှု**: မှတ်တိုင်အဆင့်များကို အတည်ပြုနိုင်သော ဖွဲ့စည်းထားသည့် ၁၀ ပတ်ကြာ သင်ယူမှုအစီအစဉ်

### [v3.1.0] - 2025-09-17

#### အေးဂျင့်များစွာပါဝင်သော AI ဖြေရှင်းချက်များကို ပိုမိုကောင်းမွန်အောင် ပြုလုပ်ထားသည်
**ဤဗားရှင်းတွင် အေးဂျင့်အမည်ပေးပုံကို ပိုမိုကောင်းမွန်စေပြီး စာရွက်စာတမ်းများကို တိုးတက်ပြင်ဆင်ထားသည်.**

#### ပြောင်းလဲထားသည်
- **အေးဂျင့်ဆိုင်ရာ ဝေါဟာရအသုံးအနှုန်း**: နားလည်ရလွယ်ကူစေရန် retail အေးဂျင့်များစွာပါဝင်သော ဖြေရှင်းချက်တစ်ခုလုံးတွင် "Cora agent" ကို "Customer agent" ဖြင့် အစားထိုးထားသည်
- **အေးဂျင့် ဗိသုကာပုံစံ**: စာရွက်စာတမ်းများ၊ ARM နမူနာပုံစံများနှင့် ကုဒ်နမူနာများအားလုံးကို တစ်သမတ်တည်းရှိသော "Customer agent" အမည်သုံးစွဲရန် အပ်ဒိတ်လုပ်ထားသည်
- **ဖွဲ့စည်းမှု နမူနာများ**: အမည်ပေးစည်းမျဉ်းအသစ်များဖြင့် အေးဂျင့်ဖွဲ့စည်းမှုပုံစံများကို ခေတ်မီအောင် ပြုပြင်ထားသည်
- **စာရွက်စာတမ်းများ၏ တစ်သမတ်တည်းဖြစ်မှု**: ကိုးကားချက်အားလုံးတွင် ပရော်ဖက်ရှင်နယ်ဆန်ပြီး အဓိပ္ပာယ်ဖော်ပြနိုင်သော အေးဂျင့်အမည်များကို သုံးထားကြောင်း သေချာစေသည်

#### ပိုမိုကောင်းမွန်အောင် ပြုလုပ်ထားသည်
- **ARM နမူနာပုံစံ ပက်ကေ့ချ်**: Customer agent ကို ရည်ညွှန်းချက်များ ပါဝင်စေရန် retail-multiagent-arm-template ကို အပ်ဒိတ်လုပ်ထားသည်
- **ဗိသုကာပုံကြမ်းများ**: အေးဂျင့်အမည်အသစ်များဖြင့် Mermaid ပုံကြမ်းများကို ပြန်လည်ပြင်ဆင်ထားသည်
- **ကုဒ်နမူနာများ**: Python class များနှင့် အကောင်အထည်ဖော်မှုနမူနာများတွင် ယခု CustomerAgent အမည်ကို သုံးထားသည်
- **ပတ်ဝန်းကျင် ပြောင်းလဲကိန်းများ**: ဖြန့်ချိတင်သွင်းမှု script အားလုံးကို အသုံးပြုရန် အပ်ဒိတ်လုပ်ထားသည် CUSTOMER_AGENT_NAME စည်းမျဉ်းများ

#### ပိုမိုကောင်းမွန်အောင် ပြုလုပ်ထားသည်
- **ဖွံ့ဖြိုးသူ အတွေ့အကြုံ**: စာရွက်စာတမ်းများတွင် အေးဂျင့်၏ အခန်းကဏ္ဍများနှင့် တာဝန်များကို ပိုမိုရှင်းလင်းစွာ ဖော်ပြထားသည်
- **ထုတ်လုပ်ရေးအသင့်ဖြစ်မှု**: လုပ်ငန်းကြီးများ၏ အမည်ပေးစည်းမျဉ်းများနှင့် ပိုမိုကိုက်ညီစေသည်
- **သင်ယူရေးပစ္စည်းများ**: ပညာရေးရည်ရွယ်ချက်များအတွက် ပိုမိုနားလည်လွယ်သော အေးဂျင့်အမည်များ
- **နမူနာပုံစံ အသုံးပြုရလွယ်ကူမှု**: အေးဂျင့်လုပ်ဆောင်ချက်များနှင့် ဖြန့်ချိတင်သွင်းမှုပုံစံများကို ပိုမိုလွယ်ကူစွာ နားလည်နိုင်သည်

#### နည်းပညာအသေးစိတ်များ
- CustomerAgent ကို ရည်ညွှန်းထားသော Mermaid ဗိသုကာပုံကြမ်းများကို အပ်ဒိတ်လုပ်ထားသည်
- Python နမူနာများတွင် CoraAgent class အမည်များကို CustomerAgent ဖြင့် အစားထိုးထားသည်
- "customer" အေးဂျင့်အမျိုးအစားကို အသုံးပြုရန် ARM နမူနာပုံစံ JSON ဖွဲ့စည်းမှုများကို ပြင်ဆင်ထားသည်
- ပတ်ဝန်းကျင် ပြောင်းလဲကိန်းများကို CORA မှ_AGENT_* သို့ CUSTOMER_AGENT_* ပုံစံများသို့ အပ်ဒိတ်လုပ်ထားသည်
- ဖြန့်ချိတင်သွင်းမှု အမိန့်များနှင့် container ဖွဲ့စည်းမှုများအားလုံးကို ပြန်လည်ပြင်ဆင်ထားသည်

### [v3.0.0] - 2025-09-12

#### အဓိကပြောင်းလဲမှုများ - AI ဖွံ့ဖြိုးသူများကို ဦးစားပေးခြင်းနှင့် Microsoft Foundry ပေါင်းစည်းမှု
**ဤဗားရှင်းတွင် Microsoft Foundry ပေါင်းစည်းမှုပါဝင်သော AI ကို အဓိကထားသည့် ပြည့်စုံသော သင်ယူရေးအရင်းအမြစ်အဖြစ် repository ကို ပြောင်းလဲထားသည်.**

#### ထည့်သွင်းထားသည်
- **🤖 AI ကို ဦးစားပေးသော သင်ယူမှုလမ်းကြောင်း**: AI ဖွံ့ဖြိုးသူများနှင့် အင်ဂျင်နီယာများကို ဦးစားပေး၍ အပြည့်အဝ ပြန်လည်ဖွဲ့စည်းထားသည်
- **Microsoft Foundry ပေါင်းစည်းမှုလမ်းညွှန်**: AZD ကို Microsoft Foundry ဝန်ဆောင်မှုများနှင့် ချိတ်ဆက်ရန် ပြည့်စုံသော စာရွက်စာတမ်းများ
- **AI မော်ဒယ် ဖြန့်ချိတင်သွင်းမှုပုံစံများ**: မော်ဒယ်ရွေးချယ်မှု၊ ဖွဲ့စည်းမှုနှင့် ထုတ်လုပ်ရေးဖြန့်ချိတင်သွင်းမှု မဟာဗျူဟာများကို အသေးစိတ်ဖော်ပြသည့် လမ်းညွှန်
- **AI အလုပ်ရုံ ဓာတ်ခွဲခန်း**: AI အက်ပ်လီကေးရှင်းများကို AZD ဖြင့် ဖြန့်ချိနိုင်သော ဖြေရှင်းချက်များအဖြစ် ပြောင်းလဲရန် ၂-၃ နာရီကြာ လက်တွေ့အလုပ်ရုံ
- **ထုတ်လုပ်ရေး AI အတွက် အကောင်းဆုံးကျင့်စဉ်များ**: AI workload များကို ချဲ့ထွင်ခြင်း၊ စောင့်ကြည့်ခြင်းနှင့် လုံခြုံစေခြင်းအတွက် လုပ်ငန်းကြီးများအသင့်ဖြစ်သော ပုံစံများ
- **AI သီးသန့် ပြဿနာဖြေရှင်းလမ်းညွှန်**: Microsoft Foundry Models၊ Cognitive Services နှင့် AI ဖြန့်ချိတင်သွင်းမှုဆိုင်ရာ ပြဿနာများအတွက် ပြည့်စုံသော ပြဿနာဖြေရှင်းမှု
- **AI နမူနာပုံစံ ပြခန်း**: ရှုပ်ထွေးမှုအဆင့် သတ်မှတ်ချက်များပါဝင်သော ထင်ရှားသည့် Microsoft Foundry နမူနာပုံစံများ စုစည်းမှု
- **အလုပ်ရုံ ပစ္စည်းများ**: လက်တွေ့ဓာတ်ခွဲခန်းများနှင့် ကိုးကားပစ္စည်းများပါဝင်သော အလုပ်ရုံဖွဲ့စည်းပုံ အပြည့်အစုံ

#### ပိုမိုကောင်းမွန်အောင် ပြုလုပ်ထားသည်
- **README ဖွဲ့စည်းပုံ**: Microsoft Foundry Discord မှ အသိုင်းအဝိုင်းစိတ်ဝင်စားမှုဒေတာ ၄၅% ကို အခြေခံ၍ AI ဖွံ့ဖြိုးသူများကို ဦးစားပေးထားသည်
- **သင်ယူမှုလမ်းကြောင်းများ**: ကျောင်းသားများနှင့် DevOps အင်ဂျင်နီယာများအတွက် ရိုးရာလမ်းကြောင်းများနှင့်အတူ AI ဖွံ့ဖြိုးသူများအတွက် သီးသန့်လမ်းကြောင်း
- **နမူနာပုံစံ အကြံပြုချက်များ**: azure-search-openai-demo၊ contoso-chat နှင့် openai-chat-app-quickstart အပါအဝင် ထင်ရှားသည့် AI နမူနာပုံစံများ
- **အသိုင်းအဝိုင်း ပေါင်းစည်းမှု**: AI သီးသန့်ချန်နယ်များနှင့် ဆွေးနွေးမှုများဖြင့် Discord အသိုင်းအဝိုင်း အကူအညီကို တိုးမြှင့်ထားသည်

#### လုံခြုံရေးနှင့် ထုတ်လုပ်ရေးကို အာရုံစိုက်ခြင်း
- **Managed Identity ပုံစံများ**: AI သီးသန့် အထောက်အထားစိစစ်မှုနှင့် လုံခြုံရေးဖွဲ့စည်းမှုများ
- **ကုန်ကျစရိတ် အကောင်းဆုံးဖြစ်အောင် ပြုလုပ်ခြင်း**: AI workload များအတွက် token အသုံးပြုမှု ခြေရာခံခြင်းနှင့် ဘတ်ဂျက်ထိန်းချုပ်မှုများ
- **ဒေသအများအပြားတွင် ဖြန့်ချိတင်သွင်းခြင်း**: ကမ္ဘာတစ်ဝန်း AI အက်ပ်လီကေးရှင်း ဖြန့်ချိတင်သွင်းမှု မဟာဗျူဟာများ
- **စွမ်းဆောင်ရည် စောင့်ကြည့်ခြင်း**: AI သီးသန့် မက်ထရစ်များနှင့် Application Insights ပေါင်းစည်းမှု

#### စာရွက်စာတမ်း အရည်အသွေး
- **အစဉ်လိုက် သင်တန်းဖွဲ့စည်းပုံ**: အစပြုသူမှ အဆင့်မြင့် AI ဖြန့်ချိတင်သွင်းမှုပုံစံများအထိ ယုတ္တိရှိသော တိုးတက်မှု
- **အတည်ပြုပြီးသော URL များ**: ပြင်ပ repository လင့်ခ်အားလုံးကို စစ်ဆေးပြီး ဝင်ရောက်အသုံးပြုနိုင်ကြောင်း အတည်ပြုထားသည်
- **ကိုးကားချက် အပြည့်အစုံ**: အတွင်းပိုင်းစာရွက်စာတမ်း လင့်ခ်အားလုံးကို အတည်ပြုပြီး အလုပ်လုပ်ကြောင်း စစ်ဆေးထားသည်
- **ထုတ်လုပ်ရေးအသင့်ဖြစ်သည်**: လက်တွေ့ကမ္ဘာနမူနာများပါဝင်သော လုပ်ငန်းကြီးဆိုင်ရာ ဖြန့်ချိတင်သွင်းမှုပုံစံများ

### [v2.0.0] - 2025-09-09

#### အဓိကပြောင်းလဲမှုများ - Repository ကို ပြန်လည်ဖွဲ့စည်းခြင်းနှင့် ပရော်ဖက်ရှင်နယ်အဆင့် မြှင့်တင်ခြင်း
**ဤဗားရှင်းတွင် repository ဖွဲ့စည်းပုံနှင့် အကြောင်းအရာတင်ပြပုံကို သိသာစွာ ပြန်လည်ပြင်ဆင်ထားသည်.**

#### ထည့်သွင်းထားသည်
- **ဖွဲ့စည်းထားသော သင်ယူမှုမူဘောင်**: ယခုအခါ စာရွက်စာတမ်းစာမျက်နှာအားလုံးတွင် နိဒါန်း၊ သင်ယူမှုရည်မှန်းချက်များနှင့် သင်ယူမှုရလဒ်များ အပိုင်းများ ပါဝင်သည်
- **လမ်းညွှန်စနစ်**: ထည့်သွင်းထားသည် - ယခင်သင်ခန်းစာ/သင်ယူမှုကို လမ်းညွှန်ပေးသည့် တိုးတက်မှုအစဉ်အဆက်အတွက် စာရွက်စာတမ်းအားလုံးတွင် နောက်သင်ခန်းစာလင့်ခ်များ
- **လေ့လာမှုလမ်းညွှန်**: သင်ယူမှုရည်မှန်းချက်များ၊ လေ့ကျင့်ခန်းများနှင့် အကဲဖြတ်ပစ္စည်းများပါဝင်သည့် ပြည့်စုံသော study-guide.md
- **ပရော်ဖက်ရှင်နယ် တင်ပြမှုပုံစံ**: အသုံးပြုနိုင်မှုနှင့် ပရော်ဖက်ရှင်နယ်အသွင်အပြင် ပိုမိုကောင်းမွန်စေရန် emoji အိုင်ကွန်အားလုံးကို ဖယ်ရှားထားသည်
- **အကြောင်းအရာ ဖွဲ့စည်းပုံကို ပိုမိုကောင်းမွန်စေခြင်း**: သင်ယူရေးပစ္စည်းများ၏ စုစည်းပုံနှင့် အစဉ်အဆက်ကို ပိုမိုကောင်းမွန်စေထားသည်

#### ပြောင်းလဲထားသည်
- **စာရွက်စာတမ်း ပုံစံ**: သင်ယူမှုကို အာရုံစိုက်သော တစ်သမတ်တည်းရှိသည့် ဖွဲ့စည်းပုံဖြင့် စာရွက်စာတမ်းအားလုံးကို စံသတ်မှတ်ထားသည်
- **လမ်းညွှန်မှု အစဉ်အဆက်**: သင်ယူရေးပစ္စည်းအားလုံးကို ယုတ္တိရှိသော အစဉ်အဆက်ဖြင့် လေ့လာနိုင်စေရန် အကောင်အထည်ဖော်ထားသည်
- **အကြောင်းအရာ တင်ပြပုံ**: ရှင်းလင်းပြီး ပရော်ဖက်ရှင်နယ်ဆန်သော ပုံစံကို ဦးစားပေးကာ အလှဆင်ပစ္စည်းများကို ဖယ်ရှားထားသည်
- **လင့်ခ်ဖွဲ့စည်းပုံ**: လမ်းညွှန်စနစ်အသစ်ကို ပံ့ပိုးရန် အတွင်းပိုင်းလင့်ခ်အားလုံးကို အပ်ဒိတ်လုပ်ထားသည်

#### ပိုမိုကောင်းမွန်အောင် ပြုလုပ်ထားသည်
- **အသုံးပြုနိုင်မှု**: screen reader များနှင့် ပိုမိုကိုက်ညီစေရန် emoji အပေါ် မှီခိုမှုများကို ဖယ်ရှားထားသည်
- **ပရော်ဖက်ရှင်နယ် အသွင်အပြင်**: လုပ်ငန်းကြီးများတွင် သင်ယူရန် သင့်လျော်သော သန့်ရှင်းပြီး ပညာရပ်ဆန်သည့် တင်ပြမှုပုံစံ
- **သင်ယူမှု အတွေ့အကြုံ**: သင်ခန်းစာတစ်ခုစီအတွက် ရှင်းလင်းသော ရည်မှန်းချက်များနှင့် ရလဒ်များပါဝင်သည့် စနစ်တကျချဉ်းကပ်မှု
- **အကြောင်းအရာ စုစည်းပုံ**: သက်ဆိုင်သည့်အကြောင်းအရာများအကြား ပိုမိုကောင်းမွန်သော ယုတ္တိဆက်စပ်မှုနှင့် အစဉ်အဆက်

### [v1.0.0] - 2025-09-09

#### ကနဦးထုတ်ဝေမှု - AZD သင်ယူရေး repository အပြည့်အစုံ

#### ထည့်သွင်းထားသည်
- **အဓိက စာရွက်စာတမ်းဖွဲ့စည်းပုံ**
  - စတင်အသုံးပြုရန် လမ်းညွှန်အတွဲ အပြည့်အစုံ
  - ဖြန့်ချိတင်သွင်းခြင်းနှင့် အရင်းအမြစ်တည်ဆောက်ပေးခြင်းဆိုင်ရာ ပြည့်စုံသော စာရွက်စာတမ်းများ
  - အသေးစိတ် ပြဿနာဖြေရှင်းရေး အရင်းအမြစ်များနှင့် အမှားရှာဖွေပြင်ဆင်ရေး လမ်းညွှန်များ
  - ဖြန့်ချိတင်သွင်းမှုမတိုင်မီ အတည်ပြုရေးကိရိယာများနှင့် လုပ်ထုံးလုပ်နည်းများ

- **စတင်အသုံးပြုခြင်း မော်ဂျူး**
  - AZD အခြေခံများ: အဓိကအယူအဆများနှင့် ဝေါဟာရများ
  - တပ်ဆင်မှုလမ်းညွှန်: ပလက်ဖောင်းအလိုက် စနစ်ထည့်သွင်းရန် လမ်းညွှန်ချက်များ
  - ဖွဲ့စည်းမှုလမ်းညွှန်: ပတ်ဝန်းကျင်သတ်မှတ်ခြင်းနှင့် အထောက်အထားစိစစ်ခြင်း
  - ပထမဆုံး ပရောဂျက်သင်ခန်းစာ: အဆင့်ဆင့် လက်တွေ့သင်ယူခြင်း

- **ဖြန့်ချိတင်သွင်းခြင်းနှင့် အရင်းအမြစ်တည်ဆောက်ပေးခြင်း မော်ဂျူး**
  - ဖြန့်ချိတင်သွင်းမှုလမ်းညွှန်: လုပ်ငန်းစဉ်အပြည့်အစုံ စာရွက်စာတမ်း
  - အရင်းအမြစ်တည်ဆောက်ပေးမှုလမ်းညွှန်: Bicep ဖြင့် ကုဒ်အဖြစ် အခြေခံအဆောက်အအုံ
  - ထုတ်လုပ်ရေးဖြန့်ချိတင်သွင်းမှုအတွက် အကောင်းဆုံးကျင့်စဉ်များ
  - ဝန်ဆောင်မှုများစွာပါဝင်သော ဗိသုကာပုံစံများ

- **ဖြန့်ချိတင်သွင်းမှုမတိုင်မီ အတည်ပြုခြင်း မော်ဂျူး**
  - စွမ်းရည်စီမံကိန်း: Azure အရင်းအမြစ်များ ရရှိနိုင်မှုကို အတည်ပြုခြင်း
  - SKU ရွေးချယ်ခြင်း: ဝန်ဆောင်မှုအဆင့်များအတွက် ပြည့်စုံသော လမ်းညွှန်ချက်
  - မပျံသန်းမီ စစ်ဆေးချက်များ: အလိုအလျောက် အတည်ပြုရေး script များ (PowerShell နှင့် Bash)
  - ကုန်ကျစရိတ် ခန့်မှန်းခြင်းနှင့် ဘတ်ဂျက်စီမံကိန်းရေးဆွဲခြင်း ကိရိယာများ

- **ပြဿနာဖြေရှင်းရေး မော်ဂျူး**
  - အဖြစ်များသော ပြဿနာများ: မကြာခဏ ကြုံတွေ့ရသော ပြဿနာများနှင့် ဖြေရှင်းနည်းများ
  - အမှားရှာဖွေပြင်ဆင်ရေးလမ်းညွှန်: စနစ်တကျ ပြဿနာဖြေရှင်းနည်းများ
  - အဆင့်မြင့် ရောဂါရှာဖွေရေး နည်းစနစ်များနှင့် ကိရိယာများ
  - စွမ်းဆောင်ရည် စောင့်ကြည့်ခြင်းနှင့် အကောင်းဆုံးဖြစ်အောင် ပြုလုပ်ခြင်း

- **အရင်းအမြစ်များနှင့် ကိုးကားချက်များ**
  - အမိန့်များ အကျဉ်းချုပ်လမ်းညွှန်: မရှိမဖြစ် အမိန့်များအတွက် အမြန်ကိုးကားချက်
  - ဝေါဟာရစာရင်း: ဝေါဟာရများနှင့် အတိုကောက်များ၏ ပြည့်စုံသော အဓိပ္ပာယ်ဖွင့်ဆိုချက်များ
  - FAQ: မေးလေ့ရှိသော မေးခွန်းများအတွက် အသေးစိတ်အဖြေများ
  - ပြင်ပအရင်းအမြစ် လင့်ခ်များနှင့် အသိုင်းအဝိုင်း ချိတ်ဆက်မှုများ

- **နမူနာများနှင့် နမူနာပုံစံများ**
  - ရိုးရှင်းသော ဝဘ်အက်ပ်လီကေးရှင်း နမူနာ
  - Static Website ဖြန့်ချိတင်သွင်းမှု နမူနာပုံစံ
  - Container အက်ပ်လီကေးရှင်း ဖွဲ့စည်းမှု
  - ဒေတာဘေ့စ် ပေါင်းစည်းမှုပုံစံများ
  - Microservices ဗိသုကာ နမူနာများ
  - Serverless function အကောင်အထည်ဖော်မှုများ

#### လုပ်ဆောင်ချက်များ
- **ပလက်ဖောင်းမျိုးစုံ ပံ့ပိုးမှု**: Windows၊ macOS နှင့် Linux အတွက် တပ်ဆင်မှုနှင့် ဖွဲ့စည်းမှုလမ်းညွှန်များ
- **ကျွမ်းကျင်မှုအဆင့် အမျိုးမျိုး**: ကျောင်းသားများမှ ပရော်ဖက်ရှင်နယ် ဖွံ့ဖြိုးသူများအထိ ရည်ရွယ်ဖန်တီးထားသော အကြောင်းအရာ
- **လက်တွေ့ကို အာရုံစိုက်မှု**: လက်တွေ့နမူနာများနှင့် လက်တွေ့ကမ္ဘာ အခြေအနေများ
- **ပြည့်စုံသော လွှမ်းခြုံမှု**: အခြေခံအယူအဆများမှ အဆင့်မြင့် လုပ်ငန်းကြီးဆိုင်ရာ ပုံစံများအထိ
- **လုံခြုံရေးကို ဦးစားပေးသော ချဉ်းကပ်မှု**: တစ်လျှောက်လုံးတွင် လုံခြုံရေးအတွက် အကောင်းဆုံးကျင့်စဉ်များကို ပေါင်းစည်းထားသည်
- **ကုန်ကျစရိတ် အကောင်းဆုံးဖြစ်အောင် ပြုလုပ်ခြင်း**: ကုန်ကျစရိတ်သက်သာသော ဖြန့်ချိတင်သွင်းမှုနှင့် အရင်းအမြစ်စီမံခန့်ခွဲမှုအတွက် လမ်းညွှန်ချက်

#### စာရွက်စာတမ်း အရည်အသွေး
- **အသေးစိတ် ကုဒ်နမူနာများ**: လက်တွေ့အသုံးချနိုင်ပြီး စမ်းသပ်အတည်ပြုပြီးသော ကုဒ်နမူနာများ
- **အဆင့်ဆင့် လုပ်ဆောင်ရန် ညွှန်ကြားချက်များ**: ရှင်းလင်းပြီး လက်တွေ့လုပ်ဆောင်နိုင်သော လမ်းညွှန်ချက်
- **ပြည့်စုံသော အမှားကိုင်တွယ်မှု**: အဖြစ်များသော ပြဿနာများအတွက် ပြဿနာဖြေရှင်းနည်းများ
- **အကောင်းဆုံးကျင့်စဉ်များ ပေါင်းစည်းခြင်း**: လုပ်ငန်းနယ်ပယ်စံနှုန်းများနှင့် အကြံပြုချက်များ
- **ဗားရှင်း ကိုက်ညီမှု**: နောက်ဆုံးပေါ် Azure ဝန်ဆောင်မှုများနှင့် azd လုပ်ဆောင်ချက်များနှင့် ကိုက်ညီသည်

## အနာဂတ်တွင် စီစဉ်ထားသော တိုးတက်မှုများ

### ဗားရှင်း 3.1.0 (စီစဉ်ထားသည်)
#### AI ပလက်ဖောင်း တိုးချဲ့ခြင်း
- **မော်ဒယ်အမျိုးမျိုး ပံ့ပိုးမှု**: Hugging Face၊ Azure Machine Learning နှင့် စိတ်ကြိုက်မော်ဒယ်များအတွက် ပေါင်းစည်းမှုပုံစံများ
- **AI အေးဂျင့် မူဘောင်များ**: LangChain၊ Semantic Kernel နှင့် AutoGen ဖြန့်ချိတင်သွင်းမှုများအတွက် နမူနာပုံစံများ
- **အဆင့်မြင့် RAG ပုံစံများ**: Azure AI Search အပြင် အခြား vector database ရွေးချယ်စရာများ (Pinecone၊ Weaviate စသည်တို့)
- **AI စောင့်ကြည့်လေ့လာနိုင်မှု**: မော်ဒယ်စွမ်းဆောင်ရည်၊ token အသုံးပြုမှုနှင့် တုံ့ပြန်မှုအရည်အသွေးအတွက် ပိုမိုကောင်းမွန်သော စောင့်ကြည့်မှု

#### ဖွံ့ဖြိုးသူ အတွေ့အကြုံ
- **VS Code တိုးချဲ့ပရိုဂရမ်**: AZD နှင့် Microsoft Foundry ကို ပေါင်းစည်းထားသော ဖွံ့ဖြိုးတည်ဆောက်မှု အတွေ့အကြုံ
- **GitHub Copilot ပေါင်းစည်းမှု**: AI အကူအညီဖြင့် AZD နမူနာပုံစံများ ဖန်တီးခြင်း
- **အပြန်အလှန်လုပ်ဆောင်နိုင်သော သင်ခန်းစာများ**: AI အခြေအနေများအတွက် အလိုအလျောက် အတည်ပြုမှုပါဝင်သည့် လက်တွေ့ကုဒ်ရေးလေ့ကျင့်ခန်းများ
- **ဗီဒီယို အကြောင်းအရာ**: AI ဖြန့်ချိတင်သွင်းမှုများကို အာရုံစိုက်သည့်၊ မြင်သာသောနည်းဖြင့် သင်ယူလိုသူများအတွက် အထောက်အကူပြု ဗီဒီယိုသင်ခန်းစာများ

### ဗားရှင်း 4.0.0 (စီစဉ်ထားသည်)
#### လုပ်ငန်းကြီးဆိုင်ရာ AI ပုံစံများ
- **စီမံအုပ်ချုပ်မှု မူဘောင်**: AI မော်ဒယ် စီမံအုပ်ချုပ်မှု၊ စည်းမျဉ်းလိုက်နာမှုနှင့် စာရင်းစစ်မှတ်တမ်းများ
- **ဖောက်သည်အများအပြားသုံး AI**: AI ဝန်ဆောင်မှုများကို သီးခြားခွဲထုတ်၍ ဖောက်သည်များစွာထံ ဝန်ဆောင်မှုပေးသည့် ပုံစံများ
- **Edge AI ဖြန့်ချိတင်သွင်းခြင်း**: Azure IoT Edge နှင့် container instance များနှင့် ပေါင်းစည်းခြင်း
- **Hybrid Cloud AI**: AI workload များအတွက် cloud များစွာနှင့် hybrid ဖြန့်ချိတင်သွင်းမှုပုံစံများ

#### အဆင့်မြင့် လုပ်ဆောင်ချက်များ
- **AI လုပ်ငန်းစဉ် အလိုအလျောက်ပြုလုပ်ခြင်း**: Azure Machine Learning pipeline များနှင့် MLOps ပေါင်းစည်းခြင်း
- **အဆင့်မြင့် လုံခြုံရေး**: zero-trust ပုံစံများ၊ private endpoint များနှင့် အဆင့်မြင့် ခြိမ်းခြောက်မှုကာကွယ်ရေး
- **စွမ်းဆောင်ရည် အကောင်းဆုံးဖြစ်အောင် ပြုလုပ်ခြင်း**: AI အက်ပ်လီကေးရှင်းများ၏ throughput မြင့်မားစေရန် အဆင့်မြင့် ချိန်ညှိခြင်းနှင့် ချဲ့ထွင်ခြင်း မဟာဗျူဟာများ
- **ကမ္ဘာတစ်ဝန်း ဖြန့်ဝေခြင်း**: AI အက်ပ်လီကေးရှင်းများအတွက် အကြောင်းအရာပေးပို့ခြင်းနှင့် edge caching ပုံစံများ

### ဗားရှင်း 3.0.0 (စီစဉ်ထားသည်) - လက်ရှိထုတ်ဝေမှုဖြင့် အစားထိုးပြီး
#### အဆိုပြုထားသော ထပ်တိုးချက်များ - ယခု v3.0.0 တွင် အကောင်အထည်ဖော်ပြီး
- ✅ **AI ကို အာရုံစိုက်သော အကြောင်းအရာ**: Microsoft Foundry နှင့် ပြည့်စုံစွာ ပေါင်းစည်းခြင်း (ပြီးစီးသည်)
- ✅ **အပြန်အလှန်လုပ်ဆောင်နိုင်သော သင်ခန်းစာများ**: AI အလုပ်ရုံ ဓာတ်ခွဲခန်း လက်တွေ့လုပ်ဆောင်ခြင်း (ပြီးစီးသည်)
- ✅ **အဆင့်မြင့် လုံခြုံရေး မော်ဂျူး**: AI သီးသန့် လုံခြုံရေးပုံစံများ (ပြီးစီးသည်)
- ✅ **စွမ်းဆောင်ရည် အကောင်းဆုံးဖြစ်အောင် ပြုလုပ်ခြင်း**: AI လုပ်ငန်းဝန်များကို ချိန်ညှိရန် မဟာဗျူဟာများ (ပြီးစီး)

### ဗားရှင်း 2.1.0 (စီစဉ်ထားသည်) - v3.0.0 တွင် တစ်စိတ်တစ်ပိုင်း အကောင်အထည်ဖော်ထားသည်
#### အသေးစား တိုးတက်မှုများ - အချို့ကို လက်ရှိထုတ်ဝေမှုတွင် ပြီးစီးထားသည်
- ✅ **အပိုဥပမာများ**: AI ကို အာရုံစိုက်သော ဖြန့်ချိအသုံးပြုမှု အခြေအနေများ (ပြီးစီး)
- ✅ **တိုးချဲ့ထားသော မကြာခဏမေးလေ့ရှိသော မေးခွန်းများ**: AI ဆိုင်ရာ မေးခွန်းများနှင့် ပြဿနာဖြေရှင်းနည်းများ (ပြီးစီး)
- **ကိရိယာ ပေါင်းစည်းအသုံးပြုမှု**: IDE နှင့် တည်းဖြတ်ကိရိယာများနှင့် ပေါင်းစည်းအသုံးပြုမှု လမ်းညွှန်များကို မြှင့်တင်ထားသည်
- ✅ **စောင့်ကြည့်မှု တိုးချဲ့ခြင်း**: AI ဆိုင်ရာ စောင့်ကြည့်မှုနှင့် သတိပေးချက်ပုံစံများ (ပြီးစီး)

#### အနာဂတ်ထုတ်ဝေမှုများအတွက် ဆက်လက်စီစဉ်ထားသည်
- **မိုဘိုင်းစက်များနှင့် အဆင်ပြေသော စာရွက်စာတမ်းများ**: မိုဘိုင်းဖြင့် လေ့လာရာတွင် အဆင်ပြေစေရန် လိုက်လျောညီထွေ ပြသနိုင်သော ဒီဇိုင်း
- **အင်တာနက်မရှိဘဲ အသုံးပြုနိုင်ခြင်း**: ဒေါင်းလုဒ်လုပ်နိုင်သော စာရွက်စာတမ်းအစုံများ
- **IDE နှင့် ပေါင်းစည်းအသုံးပြုမှုကို မြှင့်တင်ခြင်း**: AZD + AI လုပ်ငန်းစဉ်များအတွက် VS Code extension
- **အသိုင်းအဝိုင်း ဒက်ရှ်ဘုတ်**: အသိုင်းအဝိုင်းဆိုင်ရာ တိုင်းတာချက်များနှင့် ပံ့ပိုးကူညီမှုများကို အချိန်နှင့်တစ်ပြေးညီ ခြေရာခံခြင်း

## ပြောင်းလဲမှုမှတ်တမ်းတွင် ပါဝင်ကူညီခြင်း

### ပြောင်းလဲမှုများကို အစီရင်ခံခြင်း
ဤ repository တွင် ပါဝင်ကူညီသည့်အခါ ပြောင်းလဲမှုမှတ်တမ်းထဲတွင် အောက်ပါတို့ ပါဝင်ကြောင်း သေချာပါစေ-

1. **ဗားရှင်းနံပါတ်**: semantic versioning ကို လိုက်နာထားခြင်း (major.minor.patch)
2. **ရက်စွဲ**: YYYY-MM-DD ပုံစံဖြင့် ထုတ်ဝေသည့် သို့မဟုတ် အပ်ဒိတ်လုပ်သည့် ရက်စွဲ
3. **အမျိုးအစား**: ထည့်သွင်းထားသည်၊ ပြောင်းလဲထားသည်၊ အသုံးပြုမှု ရပ်ဆိုင်းရန် သတ်မှတ်ထားသည်၊ ဖယ်ရှားထားသည်၊ ပြင်ဆင်ထားသည်၊ လုံခြုံရေး
4. **ရှင်းလင်းသော ဖော်ပြချက်**: ပြောင်းလဲမှုအကြောင်း အတိုချုံးဖော်ပြချက်
5. **သက်ရောက်မှု အကဲဖြတ်ချက်**: ပြောင်းလဲမှုများက လက်ရှိအသုံးပြုသူများအပေါ် မည်သို့သက်ရောက်မည်ကို ဖော်ပြခြင်း

### ပြောင်းလဲမှု အမျိုးအစားများ

#### ထည့်သွင်းထားသည်
- လုပ်ဆောင်ချက်အသစ်များ၊ စာရွက်စာတမ်းကဏ္ဍအသစ်များ သို့မဟုတ် စွမ်းဆောင်ရည်အသစ်များ
- ဥပမာအသစ်များ၊ ပုံစံနမူနာများ သို့မဟုတ် သင်ယူရေးရင်းမြစ်များ
- အပိုကိရိယာများ၊ script များ သို့မဟုတ် အသုံးဝင်ကိရိယာများ

#### ပြောင်းလဲထားသည်
- ရှိပြီးသား လုပ်ဆောင်ချက်များ သို့မဟုတ် စာရွက်စာတမ်းများကို ပြင်ဆင်ခြင်း
- ရှင်းလင်းမှု သို့မဟုတ် တိကျမှု တိုးတက်စေရန် အပ်ဒိတ်များ
- အကြောင်းအရာ သို့မဟုတ် ဖွဲ့စည်းပုံကို ပြန်လည်စီစဉ်ခြင်း

#### အသုံးပြုမှု ရပ်ဆိုင်းရန် သတ်မှတ်ထားသည်
- တဖြည်းဖြည်း ရပ်ဆိုင်းသွားမည့် လုပ်ဆောင်ချက်များ သို့မဟုတ် နည်းလမ်းများ
- ဖယ်ရှားရန် စီစဉ်ထားသော စာရွက်စာတမ်းကဏ္ဍများ
- ပိုမိုကောင်းမွန်သော အစားထိုးနည်းလမ်းများ ရှိနေသည့် နည်းလမ်းများ

#### ဖယ်ရှားထားသည်
- မသက်ဆိုင်တော့သော လုပ်ဆောင်ချက်များ၊ စာရွက်စာတမ်းများ သို့မဟုတ် ဥပမာများ
- ခေတ်မမီတော့သော အချက်အလက်များ သို့မဟုတ် အသုံးပြုမှုရပ်ဆိုင်းမည့် နည်းလမ်းများ
- ထပ်နေသော သို့မဟုတ် ပေါင်းစည်းထားသော အကြောင်းအရာများ

#### ပြင်ဆင်ထားသည်
- စာရွက်စာတမ်း သို့မဟုတ် ကုဒ်ရှိ အမှားများကို ပြင်ဆင်ခြင်း
- အစီရင်ခံထားသော ပြဿနာများကို ဖြေရှင်းခြင်း
- တိကျမှု သို့မဟုတ် လုပ်ဆောင်နိုင်စွမ်းကို မြှင့်တင်ခြင်း

#### လုံခြုံရေး
- လုံခြုံရေးဆိုင်ရာ တိုးတက်မှုများ သို့မဟုတ် ပြင်ဆင်ချက်များ
- လုံခြုံရေးဆိုင်ရာ အကောင်းဆုံး လုပ်ထုံးလုပ်နည်းများကို အပ်ဒိတ်လုပ်ခြင်း
- လုံခြုံရေး အားနည်းချက်များကို ဖြေရှင်းခြင်း

### Semantic Versioning လမ်းညွှန်ချက်များ

#### Major ဗားရှင်း (X.0.0)
- အသုံးပြုသူက လုပ်ဆောင်ချက်တစ်ခုခု ပြုလုပ်ရန်လိုအပ်သည့် နောက်ပြန်မကိုက်ညီသော ပြောင်းလဲမှုများ
- အကြောင်းအရာ သို့မဟုတ် ဖွဲ့စည်းပုံကို သိသာစွာ ပြန်လည်စီစဉ်ခြင်း
- အခြေခံချဉ်းကပ်ပုံ သို့မဟုတ် နည်းလမ်းကို ပြောင်းလဲစေသော အပြောင်းအလဲများ

#### Minor ဗားရှင်း (X.Y.0)
- လုပ်ဆောင်ချက်အသစ်များ သို့မဟုတ် အကြောင်းအရာအသစ်များ ထည့်သွင်းခြင်း
- နောက်ပြန်လိုက်ဖက်ညီမှုကို ထိန်းသိမ်းထားသော တိုးတက်မှုများ
- အပိုဥပမာများ၊ ကိရိယာများ သို့မဟုတ် ရင်းမြစ်များ

#### Patch ဗားရှင်း (X.Y.Z)
- ချို့ယွင်းချက်များနှင့် အမှားများကို ပြင်ဆင်ခြင်း
- ရှိပြီးသား အကြောင်းအရာများကို အသေးစား တိုးတက်အောင် ပြုလုပ်ခြင်း
- ရှင်းလင်းချက်များနှင့် အသေးစား တိုးတက်မှုများ

## အသိုင်းအဝိုင်း၏ အကြံပြုချက်များနှင့် အဆိုပြုချက်များ

ဤသင်ယူရေးရင်းမြစ်ကို ပိုမိုကောင်းမွန်စေရန် အသိုင်းအဝိုင်း၏ အကြံပြုချက်များကို ကျွန်ုပ်တို့ တက်ကြွစွာ ကြိုဆိုပါသည်-

### အကြံပြုချက် ပေးပို့နည်း
- **GitHub Issues**: ပြဿနာများကို အစီရင်ခံပါ သို့မဟုတ် တိုးတက်စေရန် အကြံပြုပါ (AI ဆိုင်ရာ ပြဿနာများကိုလည်း ကြိုဆိုပါသည်)
- **Discord ဆွေးနွေးမှုများ**: အကြံဉာဏ်များ မျှဝေပြီး Microsoft Foundry အသိုင်းအဝိုင်းတွင် ပါဝင်ဆွေးနွေးပါ
- **Pull Request များ**: အထူးသဖြင့် AI ပုံစံနမူနာများနှင့် လမ်းညွှန်များအတွက် အကြောင်းအရာကို တိုက်ရိုက်တိုးတက်အောင် ကူညီပါ
- **Microsoft Foundry Discord**: ပါဝင်ရန် #AZD + AI ဆွေးနွေးမှုများအတွက် Azure ချန်နယ်
- **အသိုင်းအဝိုင်း ဖိုရမ်များ**: Azure developer များ၏ ပိုမိုကျယ်ပြန့်သော ဆွေးနွေးမှုများတွင် ပါဝင်ပါ

### အကြံပြုချက် အမျိုးအစားများ
- **AI အကြောင်းအရာ တိကျမှု**: AI ဝန်ဆောင်မှု ပေါင်းစည်းအသုံးပြုမှုနှင့် ဖြန့်ချိအသုံးပြုမှုဆိုင်ရာ အချက်အလက်များကို ပြင်ဆင်ခြင်း
- **သင်ယူမှု အတွေ့အကြုံ**: AI developer များအတွက် ပိုမိုကောင်းမွန်သော သင်ယူမှုအစီအစဉ်ဆိုင်ရာ အကြံပြုချက်များ
- **မရှိသေးသော AI အကြောင်းအရာ**: AI ပုံစံနမူနာများ၊ ပုံစံများ သို့မဟုတ် ဥပမာများ ထပ်မံထည့်သွင်းရန် တောင်းဆိုချက်များ
- **အသုံးပြုနိုင်မှု လက်လှမ်းမီရေး**: မတူညီသော သင်ယူမှုလိုအပ်ချက်များအတွက် တိုးတက်မှုများ
- **AI ကိရိယာ ပေါင်းစည်းအသုံးပြုမှု**: AI ဖွံ့ဖြိုးရေး လုပ်ငန်းစဉ်များကို ပိုမိုကောင်းမွန်စွာ ပေါင်းစည်းအသုံးပြုရန် အကြံပြုချက်များ
- **ထုတ်လုပ်မှုပတ်ဝန်းကျင်ရှိ AI ပုံစံများ**: လုပ်ငန်းသုံး AI ဖြန့်ချိအသုံးပြုမှုပုံစံများအတွက် တောင်းဆိုချက်များ

### တုံ့ပြန်မှု ကတိကဝတ်
- **ပြဿနာအစီရင်ခံချက်များအပေါ် တုံ့ပြန်မှု**: အစီရင်ခံထားသော ပြဿနာများအတွက် ၄၈ နာရီအတွင်း
- **လုပ်ဆောင်ချက် တောင်းဆိုချက်များ**: တစ်ပတ်အတွင်း အကဲဖြတ်မည်
- **အသိုင်းအဝိုင်း၏ ပံ့ပိုးကူညီမှုများ**: တစ်ပတ်အတွင်း ပြန်လည်သုံးသပ်မည်
- **လုံခြုံရေးဆိုင်ရာ ပြဿနာများ**: ဦးစားပေးချက် အမြင့်ဆုံးဖြင့် ချက်ချင်းတုံ့ပြန်မည်

## ထိန်းသိမ်းပြုပြင်မှု အချိန်ဇယား

### ပုံမှန် အပ်ဒိတ်များ
- **လစဉ် သုံးသပ်ခြင်း**: အကြောင်းအရာ တိကျမှုနှင့် လင့်ခ်များကို အတည်ပြုခြင်း
- **သုံးလတစ်ကြိမ် အပ်ဒိတ်များ**: အကြောင်းအရာအသစ်များနှင့် တိုးတက်မှုများကို အဓိကထည့်သွင်းခြင်း
- **ခြောက်လတစ်ကြိမ် သုံးသပ်ခြင်း**: ပြည့်စုံစွာ ပြန်လည်ဖွဲ့စည်းခြင်းနှင့် မြှင့်တင်ခြင်း
- **နှစ်စဉ် ထုတ်ဝေမှုများ**: သိသာထင်ရှားသော တိုးတက်မှုများပါဝင်သည့် major ဗားရှင်းအပ်ဒိတ်များ

### စောင့်ကြည့်ခြင်းနှင့် အရည်အသွေး အာမခံခြင်း
- **အလိုအလျောက် စမ်းသပ်ခြင်း**: ကုဒ်ဥပမာများနှင့် လင့်ခ်များကို ပုံမှန်စစ်ဆေးအတည်ပြုခြင်း
- **အသိုင်းအဝိုင်း၏ အကြံပြုချက်များ ပေါင်းစည်းခြင်း**: အသုံးပြုသူများ၏ အကြံပြုချက်များကို ပုံမှန်ထည့်သွင်းခြင်း
- **နည်းပညာ အပ်ဒိတ်များ**: နောက်ဆုံးပေါ် Azure ဝန်ဆောင်မှုများနှင့် azd ထုတ်ဝေမှုများနှင့် ကိုက်ညီစေခြင်း
- **အသုံးပြုနိုင်မှု လက်လှမ်းမီရေး စစ်ဆေးခြင်း**: အားလုံးပါဝင်နိုင်သော ဒီဇိုင်းမူများနှင့် ကိုက်ညီမှုရှိမရှိ ပုံမှန်သုံးသပ်ခြင်း

## ဗားရှင်း ပံ့ပိုးမှု မူဝါဒ

### လက်ရှိဗားရှင်း ပံ့ပိုးမှု
- **နောက်ဆုံးထွက် Major ဗားရှင်း**: ပုံမှန်အပ်ဒိတ်များဖြင့် အပြည့်အဝ ပံ့ပိုးပေးမည်
- **ယခင် Major ဗားရှင်း**: ၁၂ လအတွင်း လုံခြုံရေးအပ်ဒိတ်များနှင့် အရေးကြီးပြင်ဆင်ချက်များ ပေးမည်
- **အဟောင်းဗားရှင်းများ**: အသိုင်းအဝိုင်း၏ ပံ့ပိုးမှုသာ ရရှိမည်ဖြစ်ပြီး တရားဝင်အပ်ဒိတ်များ မရရှိပါ

### ပြောင်းရွှေ့အသုံးပြုမှု လမ်းညွှန်
Major ဗားရှင်းများ ထုတ်ဝေသည့်အခါ အောက်ပါတို့ကို ပေးဆောင်ပါမည်-
- **ပြောင်းရွှေ့အသုံးပြုမှု လမ်းညွှန်များ**: အဆင့်ဆင့် ကူးပြောင်းအသုံးပြုရန် ညွှန်ကြားချက်များ
- **လိုက်ဖက်ညီမှုဆိုင်ရာ မှတ်စုများ**: နောက်ပြန်မကိုက်ညီသော ပြောင်းလဲမှုများအကြောင်း အသေးစိတ်
- **ကိရိယာ ပံ့ပိုးမှု**: ပြောင်းရွှေ့အသုံးပြုမှုကို ကူညီပေးမည့် script များ သို့မဟုတ် အသုံးဝင်ကိရိယာများ
- **အသိုင်းအဝိုင်း ပံ့ပိုးမှု**: ပြောင်းရွှေ့အသုံးပြုမှုဆိုင်ရာ မေးခွန်းများအတွက် သီးသန့်ဖိုရမ်များ

---

**လမ်းညွှန်**
- **ယခင်သင်ခန်းစာ**: [လေ့လာရေးလမ်းညွှန်](resources/study-guide.md)
- **နောက်သင်ခန်းစာ**: ပြန်သွားရန် [ပင်မ README](README.md)

**နောက်ဆုံးရသတင်းများကို ရယူပါ**: သင်ယူရေးပစ္စည်းများအတွက် ထုတ်ဝေမှုအသစ်များနှင့် အရေးကြီးအပ်ဒိတ်များဆိုင်ရာ အသိပေးချက်များရရှိရန် ဤ repository ကို စောင့်ကြည့်ပါ။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->