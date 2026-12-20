# နမူနာ အတည်ပြုမှတ်တမ်း

သုံးသပ်သည့်ရက်စွဲ: **၂၀၂၆ ခုနှစ် ဒီဇင်ဘာ ၁၀ ရက်**. ဤမှတ်တမ်းတွင် လုပ်ဆောင်နိုင်သော ဒေသတွင်း
အက်ပ်လီကေးရှင်းများကို အခြေခံအဆောက်အအုံ အကြမ်းဖျင်းများ၊ သရုပ်ပြသင်ခန်းစာ အပိုင်းအစများနှင့်
ပြင်ပပရောဂျက်များမှ ခွဲခြားထားသည်။ Build အောင်မြင်ခြင်း သို့မဟုတ် mock စမ်းသပ်မှု အောင်မြင်ခြင်းသည် deployment ပြီးစီးကြောင်း သက်သေမပြပါ။

## အစီအစဉ်နှင့် ထုတ်လွှတ်မှု အခြေခံအချက်များ

1. အများပြည်သူကြည့်ရှုနိုင်သော ထုတ်လွှတ်မှု metadata နှင့် ပံ့ပိုးထားသည့် runtime/မော်ဒယ်သက်တမ်းစက်ဝန်းများကို စစ်ဆေးပါ။
2. လိုအပ်သည့်နေရာများတွင် ဒေသတွင်း အက်ပ်လီကေးရှင်းလေးခုနှင့် လက်လီအရောင်း အခြေခံအဆောက်အအုံကို အပ်ဒိတ်လုပ်ပါ။
3. အက်ပ်လီကေးရှင်းကို အာရုံစိုက်ထားသည့် စမ်းသပ်မှုများ၊ container build များ၊ အခြေခံအဆောက်အအုံ အတည်ပြုမှု၊
   အင်္ဂလိပ်ဘာသာ link စစ်ဆေးမှုများနှင့် တင်းကျပ်သော workshop build ကို လုပ်ဆောင်ပါ။
4. အထောက်အထားပြနိုင်ခြင်း၊ ဒေသဆိုင်ရာ quota နှင့် ကွန်ရက်
   ဝင်ရောက်အသုံးပြုခွင့် ခွင့်ပြုသည့်အခါ သီးခြားခွဲထားသော Azure စမ်းသပ်မှုများကို လုပ်ဆောင်ပြီး၊ အတားအဆီးများကို တိတိကျကျ မှတ်တမ်းတင်ပါ။
5. pull request မတင်သွင်းမီ အထောက်အထားများ ပါဝင်နေခြင်း ရှိ၊ မရှိ diff ကို စစ်ဆေးပါ။

လက်ရှိ တည်ငြိမ်သော azd ထုတ်လွှတ်မှုမှာ
[1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
dev container တွင် ဤ core CLI ဗားရှင်းကို သတ်မှတ်ထားပြီး၊ `azd:0` feature tag မှာ
သီးခြားဗားရှင်းဖြစ်သည်။ Foundry bundle ၏ အနည်းဆုံး core ဗားရှင်းမှာ **1.37.0**, ဖြစ်ပြီး
အနည်းဆုံးလိုအပ်ချက်သာဖြစ်ကာ နောက်ဆုံးထွက်ဗားရှင်းဖြစ်သည်ဟု ဆိုလိုခြင်းမဟုတ်ပါ။

ထုတ်လွှတ်မှု 1.40.2 သည် Bicep/Terraform
ပတ်ဝန်းကျင်အစားထိုးမှုအတွင်း ကိုးကားသင်္ကေတများ၊ backslash များနှင့် စာကြောင်းအသစ်များကို ထိန်းသိမ်းထားသည်။ ရှိပြီးသား pipeline များအတွက် `azd pipeline config` ကို ပြန်လည်လုပ်ဆောင်ပါ
ပြီး ပြန်ထုတ်ထားသော variable ကိုင်တွယ်ပုံကို ပြန်လည်စစ်ဆေးပါ။ Extension-provider ပံ့ပိုးမှုကို
`azd infra generate` တွင် **အစမ်းသဘော**, ရရှိနိုင်သော်လည်း ဤနမူနာများအတွက် မဖြစ်မနေလိုအပ်ချက်မဟုတ်ပါ။

| မူတည်ချက် | စစ်ဆေးထားသော လက်ရှိထုတ်လွှတ်မှု | မူရင်းရင်းမြစ် |
|---|---|---|
| Python | စမ်းသပ်ထားသော အက်ပ်လီကေးရှင်း image များတွင် 3.15.3 | [Python downloads](https://www.python.org/downloads/) |
| Node.js | 26 LTS | [Node.js releases](https://nodejs.org/en/about/previous-releases) |
| Flask | 3.1.3 | [PyPI](https://pypi.org/project/Flask/) |
| Werkzeug | 3.1.9 | [PyPI](https://pypi.org/project/Werkzeug/) |
| Gunicorn | 27.0.1 | [PyPI](https://pypi.org/project/gunicorn/) |
| pyodbc | 5.5.0 | [PyPI](https://pypi.org/project/pyodbc/) |
| OpenAI Python | 3.66.0 | [PyPI](https://pypi.org/project/openai/) |
| Azure Identity | 1.27.1 | [PyPI](https://pypi.org/project/azure-identity/) |
| Microsoft OpenTelemetry distro | 1.6.0 | [PyPI](https://pypi.org/project/microsoft-opentelemetry/) |
| Express | 5.3.0 | [npm](https://www.npmjs.com/package/express) |
| Axios | 1.22.0 | [npm](https://www.npmjs.com/package/axios) |
| Application Insights Node | 3.17.1 | [npm](https://www.npmjs.com/package/applicationinsights) |

Registry metadata ရှိခြင်းသည် ထည့်သွင်းပြီးကြောင်း သက်သေမဟုတ်ပါ။ ပထမဆုံး dependency ထည့်သွင်းမှုတွင်
မကြာသေးမီက OpenAI ဗားရှင်းများ မပါဝင်သည့် index ကို အသုံးပြုခဲ့သည်။ အများပြည်သူကြည့်ရှုနိုင်သော PyPI တွင် 3.66.0 ကို ဖော်ပြထားသော်လည်း ၎င်း၏ wheel
metadata/download endpoint သည် အတည်ပြုရေး host မှ TLS handshake မအောင်မြင်ခဲ့ပါ။
တူညီသော **တရားဝင် GitHub ထုတ်လွှတ်မှု tag 3.66.0 ကို** အောင်မြင်စွာ ထည့်သွင်းနိုင်ခဲ့ပြီး အောင်မြင်စွာ ဖြတ်သန်းခဲ့သည်
`pip check`, mock ဖြင့် စမ်းသပ်ထားသော regression ခြောက်ခုနှင့် တိုက်ရိုက် inference တို့ကိုပါ အောင်မြင်ခဲ့သည်။ Certificate စစ်ဆေးမှုများကို
ပိတ်ထားခြင်းမရှိပါ။ ပုံမှန် PyPI ထည့်သွင်းမှုလမ်းကြောင်းသည် သင့်
ကွန်ရက်က package CDN သို့ ဝင်ရောက်နိုင်မှုအပေါ် မူတည်နေဆဲဖြစ်သည်။

## အက်ပ်လီကေးရှင်းနှင့် အခြေခံအဆောက်အအုံ အကျဉ်းချုပ်ဇယား

| နမူနာ | အကျယ်အဝန်း | အတည်ပြုမှု အခြေအနေ |
|---|---|---|
| [Flask API](../../../examples/container-app/simple-flask-api) | မှတ်ဉာဏ်အတွင်း CRUD အက်ပ်လီကေးရှင်း | Python 3.15 AMD64 image၊ CRUD ကို အာရုံစိုက်ထားသော regression များ၊ ဒေသတွင်းနှင့် deploy လုပ်ထားသည့် CRUD HTTP အစစ်၊ dependency ကိုက်ညီမှု၊ Bicep၊ azd preview နှင့် Azure deployment အပြည့်အစုံ အောင်မြင် |
| [Microservices](../../../examples/container-app/microservices) | Gateway နှင့် ဖတ်ရှုရန်သာရှိသော product API | Node 26/Python 3.15 image များ၊ regression ကို အာရုံစိုက်စမ်းသပ်မှုများ၊ တကယ့် HTTP/ပြန်လည်ထူထောင်နိုင်မှု၊ Bicep၊ Azure preview များ/deployment များ၊ server request အစစ်အမှန်ကို လက်ခံရယူခြင်းနှင့် service များအကြား ဆက်စပ်ထားသော လုပ်ဆောင်မှု သုံးခု အောင်မြင် |
| [ဒေတာဘေ့စ်](../../../examples/database-app) | Flask၊ ODBC၊ Azure SQL၊ App Service | container regression ၂၆ ခု၊ native ODBC 18၊ root မဟုတ်သော Gunicorn၊ Bicep/schema၊ Azure preview နှင့် West US 3 deployment အောင်မြင်။ Bootstrap ကို နှစ်ကြိမ်လုပ်ဆောင်ခြင်း၊ သိမ်းဆည်းထားသော product ငါးခုနှင့် မှန်ကန်သော SQL identity ကို connection အသစ်ဖြင့် အတည်ပြုခြင်း၊ managed identity ဖြင့် HTTP ဖတ်ရှုမှု အစစ်အမှန်တို့ အောင်မြင် |
| [Chat](../../../examples/azure-openai-chat) | ဒေသတွင်း CLI၊ စကားဝှက်မလိုသော Foundry project/မော်ဒယ် | regression ခြောက်ခု၊ dependency ကိုက်ညီမှု၊ Bicep၊ Azure template အတည်ပြုမှု၊ azd 1.40.2 preview/package/စီမံပံ့ပိုးမှု၊ တိုက်ရိုက် inference နှင့် စကားဝိုင်းမှတ်တမ်း အောင်မြင် |
| [Retail](../../../examples/retail-multiagent-arm-template) | အခြေခံအဆောက်အအုံနှင့် hello-world နေရာယူအကြမ်းဖျင်းများ | စံ/ဒေသတစ်ခုတည်းအတွက် West US 3 deployment နှင့် နေရာယူအကြမ်းဖျင်း HTTP စစ်ဆေးမှုနှစ်ခုစလုံး အောင်မြင်။ နောက်ဆက်တွဲ: မော်ဒယ်/တုံ့ပြန်မှု/လုံခြုံရေးဆိုင်ရာ regression ၁၁ ခုနှင့် inventory အစစ်အမှန်/embedding inference အောင်မြင်သည်။ သို့သော် အောက်တွင် အသေးစိတ်ဖော်ပြထားသည့်အတိုင်း ဒေသအများအပြားအတွက် provisioning အပြည့်အစုံကို လုပ်ဆောင်ရန် ပိတ်ဆို့မှုရှိနေဆဲဖြစ်သည် |

chat ၏ မူလသတ်မှတ်ချက် `gpt-6.1-sol` (`2026-09-29`) နှင့် retail inventory ၏ မူလသတ်မှတ်ချက်
`gpt-5.4-mini` (`2026-03-17`) ကို ဖော်ပြထားသည် `GenerallyAvailable` East US 2 ၏
catalog တွင်။ Retail embeddings သည် `text-embedding-3-small` ဗားရှင်း `1`ကို အသုံးပြုပြီး၊ အမွေအနှစ်
Ada embedding မော်ဒယ်ကို မသုံးပါ။ ဤသည်မှာ သတ်မှတ်ထားသောအချိန်က တွေ့ရှိချက်ဖြစ်ပြီး ဒေသ သို့မဟုတ် subscription တိုင်းတွင် ရရှိနိုင်မည်ဟု ကတိပေးခြင်းမဟုတ်ပါ။
ဒေသတစ်ခုချင်းစီကို သီးခြားစစ်ဆေးပြီး provisioning မလုပ်မီ
ရပ်ဆိုင်းထားသော/ဗားရှင်းများကို ဖယ်ထုတ်ပါ။

အသစ်သတ်မှတ်ထားသော Foundry account/project/မော်ဒယ်ကို အောင်မြင်စွာ provision လုပ်နိုင်ခဲ့သည်။ တကယ့်
စကားဝှက်မလိုသော v1 inference က ဖော်ပြထားသော token ၃၁ ခုဖြင့် တောင်းဆိုထားသည့် စကားလုံးကို ပြန်ပေးခဲ့သည်။ ဒုတိယတောင်းဆိုမှုတွင်လည်း ယခင်စကားဝိုင်းအကြောင်းအရာကို မှန်ကန်စွာ အသုံးပြုခဲ့သည်။ Account က
ကို ဖော်ပြထားသည်။ API key ကို ရယူခြင်း သို့မဟုတ် သိမ်းဆည်းခြင်း မရှိပါ။
`disableLocalAuth: true`မည်သည့် API key ကိုမျှ ရယူခြင်း သို့မဟုတ် သိမ်းဆည်းခြင်း မရှိပါ။

လက်လီစမ်းသပ်မှုက အောင်မြင်သော ARM အတည်ပြုမှုနှင့် မော်ဒယ် quota ရှိခြင်းသည်
စွမ်းဆောင်ရည်ကို ကြိုတင်အာမခံထားခြင်း မဟုတ်ကြောင်း ပြသသည်။ East US 2 Search က `InsufficientResourcesAvailable`.
ပြန်ပေးခဲ့သည်။ မအောင်မြင်သောလုပ်ဆောင်မှုကို စစ်ဆေးခဲ့သည်။ အသုံးပြုသူ၏ တိကျသောခွင့်ပြုချက်ဖြင့် သီးခြား
West US 3 စံ/ဒေသတစ်ခုတည်း စမ်းသပ်မှုကို ဆက်လက်လုပ်ဆောင်ပြီး အောင်မြင်စွာ provision လုပ်နိုင်ခဲ့သည်။ စမ်းသပ်မှုနှစ်ခုစလုံး၏
နေရာယူအကြမ်းဖျင်း endpoint များကို စစ်ဆေးခဲ့ပြီး ပြန်လည်ကြိုးစားမှု အပြည့်အစုံတွင် Search resource
က စံ tier provisioning အောင်မြင်ကြောင်း ဖော်ပြခဲ့သည်။ အစပိုင်းစမ်းသပ်မှုများသည်
ဒေသအများအပြား provisioning၊ inventory/embedding inference သို့မဟုတ် အလုပ်လုပ်သော
agent အက်ပ်လီကေးရှင်းကို အတည်မပြုခဲ့ပါ။ အောက်ပါနောက်ဆက်တွဲတွင် inventory နှင့် embedding တကယ့်ခေါ်ဆိုမှုများကို ထည့်သွင်းထားသော်လည်း
အလုပ်လုပ်သော agent အက်ပ်လီကေးရှင်းဖြစ်ကြောင်း မဆိုထားပါ။

ပုံမှန်မော်ဒယ်များအားလုံး၏ စစ်ဆေးမှုက တကယ့် configuration ချို့ယွင်းချက်များကိုလည်း တွေ့ရှိခဲ့သည်။ လက်ရှိ
inventory မော်ဒယ်ကို West US 2 တွင် မတွေ့ရသကဲ့သို့ ရွေးချယ်ထားသော ဒေသဆိုင်ရာ embedding SKU ကို
France Central တွင် မတွေ့ရပါ။ ယခု မူလသတ်မှတ်ချက်များတွင် inventory အတွက် West US 3 နှင့် embeddings အတွက်
`GlobalStandard` ကို အသုံးပြုထားသည်။ မူလသတ်မှတ်ထားသော မော်ဒယ်လေးခုစလုံး၏/ဗားရှင်း/SKU နှင့် စုစုပေါင်း
quota စစ်ဆေးမှုများသည် သတ်မှတ်ထားသော ဒေသသုံးခုစလုံးတွင် အောင်မြင်သည်။ ကမ္ဘာလုံးဆိုင်ရာ processing ရှိခြင်းသည်
account ၏ ဒေသအတွင်းတွင် ဒေတာနေထိုင်သည်ဟု မဆိုလိုပါ။

telemetry အပ်ဒိတ်သည် dependency မြှင့်တင်မှုသက်သက်မဟုတ်ဘဲ လုပ်ဆောင်ပုံဆိုင်ရာ အပြောင်းအလဲဖြစ်သည်။ SDK များသည် ၎င်းတို့၏ web framework များကို import မလုပ်မီ စတင်ရမည်။
Node ၏ OpenTelemetry transitive dependency graph တွင်လည်း စာရွက်စာတမ်းတွင် ဖော်ပြထားသော ကိုက်ညီသည့် API
exporter override များ လိုအပ်ခဲ့သည်။/provider မျိုးဆက်များကို စည်းမဲ့ကမ်းမဲ့ ရောနှောအသုံးပြုခြင်းက
tracing အလုပ်မလုပ်စေခဲ့ပါ။ ယခုအခါ အမှန်တကယ် SDK span regression များက ဤအချက်ကို စမ်းသပ်စစ်ဆေးပြီး Azure image အသစ်များက service နှစ်ခုစလုံး၏ server span များကို မျှဝေထားသော
operation ID များဖြင့် ထုတ်ပေးခဲ့သည်။ ရိုးရှင်းသော Flask နမူနာသည် stdout ကိုသာ အသုံးပြုသည်။ Insights resource တစ်ခုရှိရုံဖြင့်
ထိုအက်ပ်လီကေးရှင်းကို အလိုအလျောက် instrument လုပ်မည်မဟုတ်ပါ။
SQL cloud စမ်းသပ်မှုတွင် mock ဖြင့် ဖတ်ရှုစဉ် မပေါ်လွင်ခဲ့သော ချို့ယွင်းချက်နှစ်ခုကို တွေ့ရှိခဲ့သည်။

ဒေတာဘေ့စ်အသုံးပြုသူကို managed identity ၏
client ID **နှင့် ချိတ်ဆက်ပေးရမည်ဖြစ်ပြီး ODBC**, ချိတ်ဆက်မှုသည် သီးခြား transaction တစ်ခုကို ပိုင်ဆိုင်ကာ တိကျသော commit ပါဝင်ရမည်။
အရင်က nested လုပ်ထားသည့် လုပ်ဆောင်မှုက
`BEGIN TRANSACTION` schema၊ seed row များ သို့မဟုတ် အသုံးပြုသူကို မသိမ်းဆည်းဘဲ အောင်မြင်ကြောင်း မှတ်တမ်းတင်ခဲ့သည်။
ယခုအခါ stateful regression များတွင် commit နှင့် rollback ကို စစ်ဆေးထားသည်။
ပြန်လည်တည်ဆောက်ထားသော image သည် bootstrap ကို နှစ်ကြိမ် အောင်မြင်စွာ လုပ်ဆောင်ခဲ့သည်။ ထို့နောက် administrator connection အသစ်ဖြင့်
သိမ်းဆည်းထားသော row ငါးခုတိတိနှင့် client-ID SQL အသုံးပြုသူကို အတည်ပြုခဲ့သည်။
deploy လုပ်ထားသော app ၏ managed identity က မျှော်မှန်းထားသည့် health တုံ့ပြန်မှု၊ သတ်မှတ်ထားသော JSON field နှင့် ဈေးနှုန်းများပါရှိသည့် product ငါးခု၊
ကိုက်ညီသော product အသေးစိတ်အချက်အလက်နှင့် product မတွေ့သောအခါ မှန်ကန်သည့် 404 တို့ကို ပြန်ပေးခဲ့သည်။
SQL Entra သီးသန့် အထောက်အထားပြမှုကို ဖွင့်ထားပြီး
registry administrator အထောက်အထားပြမှုကို ပိတ်ထားသည်။

ပထမ SQL ဒေသတွင် `ProvisioningDisabled`ကို ပြန်ပေးခဲ့သည်။ တိကျစွာ ခွင့်ပြုထားသော
West US 3 ပြန်လည်ကြိုးစားမှု အောင်မြင်ခဲ့သည်။ အတည်ပြုရေး host ၏ HTTPS proxy လိပ်စာသည် SQL ချိတ်ဆက်မှုလိပ်စာနှင့်လည်း ကွဲပြားခဲ့သည်။ Bootstrap အတွက် SQL မှ အတိအကျတွေ့ရှိထားသော client
လိပ်စာကိုသာ ခွင့်ပြုခဲ့သည်။ Token၊ လိပ်စာ သို့မဟုတ် ချိတ်ဆက်မှု အမှားအယွင်းအပြည့်အစုံကို
ထုတ်ပြန်ခဲ့ခြင်း မရှိပါ။
အသုံးပြုသူ၏ တောင်းဆိုချက်အရ သီးခြားသတ်မှတ်ထားသော Foundry ရင်းမြစ်များကို ဆက်လက်ထားရှိထားပြီး ၎င်းတို့ကြောင့် ကုန်ကျစရိတ် ဆက်လက်ဖြစ်ပေါ်နိုင်သည်။

အခြားစမ်းသပ် resource group ခြောက်ခုလုံးကို ရှင်းလင်းရန် ခွင့်ပြုချက်ရရှိပြီး ဆောင်ရွက်ခဲ့သည်။
ယာယီ group မူလခြောက်ခုလုံး မရှိတော့ကြောင်း အတည်ပြုထားပြီး ယခင်က ဆိုင်းငံ့ထားသော microservices group လည်း ပါဝင်သည်။
နောက်ဆက်တွဲ retail resource များကို အစပိုင်းတွင် ပြန်လည်သုံးသပ်ရန် ထားရှိခဲ့ပြီး၊ ၎င်းတို့ကို သီးခြားခွင့်ပြုချက်ဖြင့် ဖျက်သိမ်းမှု ယခု ပြီးစီးသွားကာ
group မရှိတော့ကြောင်း အတည်ပြုခဲ့သည်။ အသုံးမပြုသော
အရန် group လည်း မရှိတော့ကြောင်း အတည်ပြုထားသည်။ သီးခြားသတ်မှတ်ထားသော chat Foundry resource များကို ဆက်လက်ထားရှိသည်။
မသက်ဆိုင်သော resource group များကို ပစ်မှတ်ထားခြင်း မရှိပါ။
မူရင်းယာယီ group ခြောက်ခုနှင့် အသုံးမပြုသော fallback group ကိုလည်း စစ်ဆေးခဲ့ပြီး မရှိတော့ပါ။
အပြီးသတ်လိုက်နာစစ်ဆေးမှုနှင့် ဘေးကင်းသော deployment အစီအစဉ်များ

## နောက်ဆက်တွဲတွင် ကိုယ်ရေးကိုယ်တာ အက်ပ်လီကေးရှင်းဒေတာမဟုတ်ဘဲ စမ်းသပ်ရန် ဖန်တီးထားသော စာသားနှင့် အများပြည်သူကြည့်ရှုနိုင်သော သန့်ရှင်းသည့် source ကို အသုံးပြုသည်။

အများပြည်သူရရှိနိုင်သော အထောက်အထားများတွင် package ဗားရှင်းများ၊ အများပြည်သူကြည့်ရှုနိုင်သော commit ID များ၊
စစ်ဆေးချက်များနှင့် ရလဒ်များ ပါဝင်သည်။ အထောက်အထား၊ သီးသန့် endpoint များ၊ account နှင့် resource identifier များ၊
ပတ်ဝန်းကျင်အချက်အလက် အပြည့်အစုံ၊ မော်ဒယ်စာသားနှင့် vector တန်ဖိုးများကို မပါဝင်စေပါ။
Build နှင့် ဒေသတွင်းစမ်းသပ်မှုများကို cloud deployment နှင့် သီးခြားစီ လုပ်ဆောင်သည်။ အောက်ပါ ပြင်ပ deployment အစီအစဉ်ငါးခုကို

လုပ်ဆောင်ခြင်း
သို့မဟုတ် provisioning အတွက် အတည်ပြုခြင်း **မရှိပါ**; အစီအစဉ်တစ်ခုစီအတွက်
ဝန်ဆောင်မှုရရှိနိုင်မှု၊ quota၊ ခွင့်ပြုချက်များနှင့် လုံခြုံရေးဆိုင်ရာ စစ်ဆေးမှုအသစ်များ လိုအပ်သည်။

### လက်လီ inventory နှင့် embedding ကို အမှန်တကယ်ခေါ်ဆိုခြင်း

ဒေသအများအပြားကို သီးခြားကြိုးစားစဉ် inventory deployment တစ်ခုကို West US 3 တွင် ဖန်တီးခဲ့ပြီး
embedding deployment တစ်ခုကို France Central တွင် ဖန်တီးခဲ့သည်။ Inventory မော်ဒယ်သည် မှန်ကန်စွာ
ထုတ်ကုန်အတုတစ်ခု၏/SKU ဆိုင်ရာ မေးခွန်းကို ပြီးပြည့်စုံသော တုံ့ပြန်မှုနှင့် အပြုသဘောဆောင်သော
token အသုံးပြုမှုဖြင့် ဖြေဆိုခဲ့သည်။ Embedding မော်ဒယ်က သီးခြား index သတ်မှတ်ထားပြီး ကန့်သတ်တန်ဖိုးရှိသော သုညမဟုတ်သည့် vector နှစ်ခုကို
ပြန်ပေးခဲ့သည်။ ၎င်းတို့တွင် **dimension ၁,၅၃၆ ခု**, ရှိပြီး အသုံးပြုမှုပမာဏလည်း အပြုသဘောဆောင်သည်။ ခေါ်ဆိုမှုနှစ်ခုစလုံးတွင် သက်တမ်းတိုသော
Entra token များကို process memory အတွင်း အသုံးပြုခဲ့ပြီး API key ကို ရယူခြင်း မရှိပါ။

ပုံမှန် East US 2 scaffold တွင် ARM အတည်ပြုမှုနှင့် create-only preview အောင်မြင်ခဲ့သော်လည်း Search စွမ်းဆောင်ရည် မလုံလောက်မှုကို ဆက်လက်တွေ့ကြုံခဲ့သည်။
တိကျစွာ ခွင့်ပြုထားသော
West US 3 အရန်အစီအစဉ်ကို service ဘက်မှ provisioning ကန့်သတ်ချက်ကြောင့် ပိတ်ဆို့ခဲ့ပြီး၊ အရန် group တစ်ခုမျှ ဖန်တီးမရခဲ့ပါ။
နောက်ထပ် provisioning ကြိုးစားမှုများကို ရပ်တန့်ခဲ့သည်။ Azure
support က ထိုကန့်သတ်ချက်ကို ဖြေရှင်းပေးရမည်ဖြစ်ပြီး identity၊ ဒေသ သို့မဟုတ် API များကို ပြောင်းလဲခြင်းသည်
ဖြေရှင်းနည်းမဟုတ်ပါ။

အသုံးပြုသူ၏ တောင်းဆိုချက်အရ မူလ ARM orchestration နှစ်ခုစလုံးကို ပယ်ဖျက်ခဲ့ပြီး ပယ်ဖျက်ပြီးကြောင်း အတည်ပြုခဲ့သည်
။ `Canceled`ပြီးစီးခဲ့သော နောက်ဆက်တွဲ resource များကို အစပိုင်းတွင် ပြန်လည်သုံးသပ်ရန် ထားရှိခဲ့သည်။
ထို့နောက် အသုံးပြုသူက ကျန်ရှိသော retail validation group ကိုသာ ဖျက်ရန် ခွင့်ပြုခဲ့ပြီး
သီးခြားသတ်မှတ်ထားသော chat Foundry group ကို ဆက်လက်ထားရှိရန် တိတိကျကျ ပြောကြားခဲ့သည်။
retail ကို ဖျက်သိမ်းမှု ပြီးစီးခဲ့ပြီး ထို့နောက် သီးခြားစစ်ဆေးမှုဖြင့် group မရှိတော့ကြောင်း အတည်ပြုခဲ့သည်။
ဆက်လက်ထားရှိသော Foundry group ရှိနေဆဲဖြစ်ပြီး မူလယာယီ group ခြောက်ခုလုံးနှင့်
အသုံးမပြုသော fallback group ကိုလည်း စစ်ဆေးခဲ့ရာ မရှိတော့ပါ။
နောက်ဆုံးစစ်ဆေးမှုသည် ဖတ်ရှုရန်သာဖြစ်သည်။ ဖျက်သိမ်းမှုကို ထပ်မံတင်သွင်းခြင်း၊ soft-deleted item များကို
အပြီးတိုင်ရှင်းလင်းခြင်း သို့မဟုတ် ထပ်မံ provisioning လုပ်ခြင်း မရှိပါ။ ဆက်လက်ထားရှိသော Foundry
resource များကြောင့် ကုန်ကျစရိတ် ဆက်လက်ဖြစ်ပေါ်နိုင်ပြီး ဖျက်ထားသော resource များအတွက် ငွေတောင်းခံမှုမှတ်တမ်းများ နောက်ကျနိုင်သည်။

မူလ grader/account အသစ်ဖန်တီးခြင်းနှင့် ဒေသအများအပြားအတွက် scaffold အပြည့်အစုံ
**ကို အတည်ပြုထားခြင်းမရှိပါ**. ဆက်လက်ထားရှိသော chat Foundry deployment ကို ပစ်မှတ်ထားခြင်း မရှိပါ။

ပြန်လည်အသုံးပြုနိုင်သော [synthetic smoke checker](../../../examples/retail-multiagent-arm-template/verify_inference.py)
သည် deployment လေးခုစလုံး လိုအပ်ပြီး တစ်ခုခုပျောက်နေပါက မအောင်မြင်ကြောင်း ပြသည်။ ၎င်း၏ တုံ့ပြန်မှု၊
embedding ပုံသဏ္ဌာန်၊ HTTPS destination၊ redirect ကို ငြင်းပယ်မှုနှင့် အမှားအယွင်းအချက်အလက် ဖယ်ရှားမှု စစ်ဆေးချက်များကို retail test suite တွင် အကျုံးဝင်စေထားသည်။ မျှော်မှန်းထားသော စာသားကို ပြီးပြည့်စုံစွာ မရရှိဘဲ HTTP အောင်မြင်မှုရခြင်း၊
အသုံးပြုမှုပမာဏ အပြုသဘောမရှိခြင်း သို့မဟုတ် လိုအပ်သော vector ပုံသဏ္ဌာန် မရရှိခြင်းတို့သည်
အောင်မြင်မှု မဟုတ်ပါ။

### dev-container image ကို အပြည့်အစုံ build လုပ်ခြင်း

features image အပြည့်အစုံကို အောင်မြင်စွာ build လုပ်နိုင်သည် **Python 3.15 Bookworm**. ပေါ်တွင်။
Trixie ကို ကြိုးစားစဉ် setup ချို့ယွင်းချက်နှစ်ခု ပေါ်လာခဲ့သည်။ Docker feature တွင်
Docker CE ရွေးချယ်မှုကို လိုအပ်ခဲ့ပြီး (`moby: false`)ဖြန့်ချိမှု၏ Azure CLI package တွင်
ပျက်နေသော `monitor` နှင့် `rdbms` import များ ရှိခဲ့သည်။ Bookworm တွင် Microsoft ၏ Azure CLI package ကို ၎င်း၏ကိုယ်ပိုင် Python ပတ်ဝန်းကျင်ဖြင့် ထည့်သွင်းထားသည်။ CLI နှင့် အက်ပ်လီကေးရှင်းအတွက်
တူညီသော interpreter ဗားရှင်း မလိုအပ်ပါ။ မလိုအပ်ဘဲ အမှားဖြစ်စေသော npm registry လမ်းကြောင်းကို ရှောင်ရှားရန် optional Node package ထည့်သွင်းမှုကိုလည်း
ပြင်ဆင်ထားသည်။
ပြီးစီးခဲ့သော image ကို

အောင်မြင်စွာ build လုပ်ခဲ့သည်။ ၎င်းတွင် အက်ပ်လီကေးရှင်း၏ Python
`sha256:903a6ae5a5f692894b1ff01ba1e3997f7fb2632aea9f5402eee15a22ef290a8b`.
ဗားရှင်းမှာ **3.15.2**, ဖြစ်ပြီး Azure CLI **2.94.1**, မှာ
ဖြစ်ကာ CLI ၏ package ထဲတွင် ပါဝင်သော Python **3.14.10**. မှာ
ဖြစ်သည်။ dev-container image ၏ Python patch ဗားရှင်းသည်
သီးခြားစမ်းသပ်ထားသော 3.15.3 အက်ပ်လီကေးရှင်း image များနှင့် ကွဲပြားသည်။ တူညီသော minor-version tag ရှိခြင်းသည် patch ထုတ်လွှတ်မှုလည်း တူညီကြောင်း မဆိုလိုပါ။

ပုံမှန် **post-create command သည် ဤအတည်ပြုရေးကွန်ရက်၏
အများပြည်သူကြည့်ရှုနိုင်သော PyPI ဖိုင် host နှင့် TLS handshake မအောင်မြင်သေးပါ။**. တိတိကျကျ ရွေးချယ်ထားသော၊
certificate ကို အတည်ပြုစစ်ဆေးထားသည့် အများပြည်သူသုံး mirror ဖြင့် post-create နှင့် တင်းကျပ်သော workshop compilation အောင်မြင်သည်။
ထိုလုပ်ဆောင်မှုတွင် `az monitor --help`၊ MySQL help နှင့် Bicep ကို အမှန်တကယ် compile လုပ်ခြင်းတို့လည်း အောင်မြင်သည်။
Mirror ကို ရွေးချယ်အသုံးပြုနိုင်သော်လည်း မူလ configuration တွင် ကြိုတင်ထည့်သွင်းမထားပါ။
အသေးစိတ်ကို [dev-container လမ်းညွှန်တွင်](../docs/chapter-01-foundation/dev-containers.md).
ကြည့်ပါ။ Certificate အတည်ပြုစစ်ဆေးမှုကို ပိတ်ထားခြင်း မရှိပါ။

Git/cloud အခြေအနေ၊ အသုံးပြုသူ profile များ၊
SSH agent များ၊ registry authentication၊ သီးသန့် environment ဖိုင်များ သို့မဟုတ် ချိတ်ဆက်ထားသော
host Docker socket မပါဝင်သည့် အများပြည်သူကြည့်ရှုနိုင်သော checkout ကို export လုပ်ပြီး build များ လုပ်ဆောင်ခဲ့သည်။ privileged container ကို မ run ခဲ့ပါ။ Docker feature ထည့်သွင်းမှု
နှင့် client tooling တို့ကို အကျုံးဝင်စေထားသော်လည်း privileged Docker-in-Docker daemon ၏ လုပ်ဆောင်ပုံနှင့်
VS Code/Codespaces အပြန်အလှန်အသုံးပြုနိုင်သော startup ကို **ဤစစ်ဆေးမှုများဖြင့်** အတည်ပြုထားခြင်း မရှိပါ။

### ပြင်ပ source pin များနှင့် အတည်ပြုမှု အကျယ်အဝန်း

ပြင်ပနောက်ဆက်တွဲတွင် ပြောင်းလဲနေသော branch မဟုတ်ဘဲ ဤအတိအကျသတ်မှတ်ထားသော အများပြည်သူ commit များကို အသုံးပြုထားသည်။
ပိုင်းခြေမှာ **အသုံးပြုနိုင်သော application ယူနစ် ၂၀**: သီးခြားကြေညာထားသော
ဝန်ဆောင်မှုများကို သီးခြားရေတွက်ပြီး၊ ပေါင်းစပ်ထားသော API/နှင့် frontend image ကို တစ်ခုအဖြစ် ရေတွက်သည်။
Source compilation၊ container-image ဖန်တီးခြင်း၊ local HTTP smoke စမ်းသပ်ခြင်းနှင့် Azure
deployment တို့သည် သက်သေအထောက်အထားအဆင့် မတူညီကြပြီး၊ တစ်ဆင့်မျှ နောက်တစ်ဆင့်ကို အစားမထိုးနိုင်ပါ။

| ပြင်ပ repository | သိမ်းဆည်းထားသလား | ယူနစ် | သတ်မှတ်ထားသော အများပြည်သူ commit |
|---|---|---:|---|
| todo-nodejs-mongo | ဟုတ်သည် | 2 | [16695b06631a](https://github.com/Azure-Samples/todo-nodejs-mongo/tree/16695b06631a166eb5dc90ea2f0d52b917578013) |
| todo-csharp-sql | ဟုတ်သည် | 2 | [e75277cfae02](https://github.com/Azure-Samples/todo-csharp-sql/tree/e75277cfae02bcae40b6d92d7c3e409163aeef4e) |
| todo-csharp-sql-swa-func | ဟုတ်သည် | 2 | [1819829b1ca8](https://github.com/Azure-Samples/todo-csharp-sql-swa-func/tree/1819829b1ca8ee89c3e531d51b2f25d130fbd592) |
| todo-python-mongo-swa-func | ဟုတ်သည် | 2 | [693242134bb8](https://github.com/Azure-Samples/todo-python-mongo-swa-func/tree/693242134bb817a92fceacfd9866400f62843142) |
| container-apps-store-api-microservice | မဟုတ်ပါ | 3 | [ac6a0a4f8ba9](https://github.com/Azure-Samples/container-apps-store-api-microservice/tree/ac6a0a4f8ba9da0a089babf116ecbf41554c1ae7) |
| get-started-with-ai-chat | မဟုတ်ပါ | 1 | [c7db5d671c90](https://github.com/Azure-Samples/get-started-with-ai-chat/tree/c7db5d671c90e6a8ba8b6441697a48dc15023e99) |
| get-started-with-ai-agents | မဟုတ်ပါ | 1 | [abf8f3dabb2c](https://github.com/Azure-Samples/get-started-with-ai-agents/tree/abf8f3dabb2c30c004e9851dde0dc10f98aee6b3) |
| azure-search-openai-demo | မဟုတ်ပါ | 1 | [6ea003962ea1](https://github.com/Azure-Samples/azure-search-openai-demo/tree/6ea003962ea1bd3569eaf0c7d78bc5a111da9219) |
| contoso-chat | ဟုတ်သည် | 1 | [028921fe3209](https://github.com/Azure-Samples/contoso-chat/tree/028921fe3209db3216075d34ced6c109de132533) |
| java-on-aca | မဟုတ်ပါ | 5 | [1d28e490dab3](https://github.com/Azure-Samples/java-on-aca/tree/1d28e490dab382de297c1e676a5142ca5bafb159) |

မော်ကွန်းတင်ထားသော source များ၏ build
အောင်မြင်သည်ဖြစ်စေ မအောင်မြင်သည်ဖြစ်စေ ၎င်းတို့သည် သမိုင်းဆိုင်ရာ ကိုးကားချက်များအဖြစ်သာ ရှိနေသည်။ အောက်ပါအစီအစဉ်ငါးခုသည် ထိန်းသိမ်းထားသော ကိုးကားချက်များအတွက်သာဖြစ်ပြီး၊ ၎င်းတို့၏ upstream code ကို cloud ပေါ်တွင် လုပ်ဆောင်ရန် သို့မဟုတ် ပြောင်းလဲရန်
ခွင့်ပြုချက်မဟုတ်ပါ။

**ယူနစ်အဆင့် စစ်ဆေးမှု ၂၀ ခုအနက် ၁၁ ခု ပြီးစီးခဲ့သည်:** container image လေးခု၊ C# API
Release compilation နှစ်ခုနှင့် Java module build ငါးခု/စမ်းသပ်မှုများ (စမ်းသပ်မှု ခုနစ်ခု အောင်မြင်ခဲ့သည်).
Go image တစ်ခုသာ ပုံမှန် package လမ်းကြောင်းကို သုံးခဲ့ပြီး၊ အောင်မြင်သော အခြား image သုံးခုမှာ
အများပြည်သူသုံး Python mirror ကို တိတိကျကျ သတ်မှတ်အသုံးပြုခဲ့သည်။ C# API နှစ်ခုစလုံးတွင်
အခြားတရားဝင် NuGet v2 endpoint ကို အသုံးပြုရန် လိုအပ်ခဲ့သည်။ ဤရလဒ်များသည် application အဆုံးမှအဆုံးအထိ စမ်းသပ်မှု ၁၁ ခု
သို့မဟုတ် Azure deployment အောင်မြင်မှုများ မဟုတ်ပါ။ Search ရလဒ်တွင် backend image သာ ပါဝင်ပြီး၊
frontend packaging သို့မဟုတ် deployment hook များ မပါဝင်ပါ။

ကျန်ရှိသော **ယူနစ် ကိုးခုမှာ မပြီးစီးခဲ့ပါ**. မူလ Python download များသည်
အများပြည်သူသုံး ဖိုင်များအတွက် TLS ဆက်သွယ်မှု မအောင်မြင်ခဲ့သည်။ npm တွင်လည်း certificate verification ဖွင့်ထားပြီး TLS 1.2 ရွေးချယ်ထားသည့်အခါ internal install error များ သို့မဟုတ် TLS အမှားများ ဆက်လက်ဖြစ်ပေါ်ခဲ့သည်။ npm ၏ exit code
သုညဖြစ်သော်လည်း လိုအပ်သော build tool များ မရှိသည့်အခါ
အောင်မြင်သည်ဟု လက်မခံခဲ့ပါ။
မော်ကွန်းတင်ထားသော Python todo API တွင် သီးခြား test-dependency ချို့ယွင်းချက်လည်း ရှိသည်။ ၎င်း၏ ကြေညာထားသော requirements များတွင်
ပါဝင်ခြင်းမရှိသောကြောင့် `httpx`test များကို စုစည်းစဉ်ကတည်းက မအောင်မြင်ခဲ့ဘဲ
test တစ်ခုမျှ လုပ်ဆောင်ခြင်း သို့မဟုတ် database ကို ထိတွေ့ခြင်း မရှိခဲ့ပါ။

### ပြင်ပ ယူနစ်အဆင့် build အထောက်အထား

အောက်တွင်ဖော်ပြထားသော source လမ်းကြောင်းများသည် သတ်မှတ်ထားသော public repository များအပေါ် အခြေခံသည်။ ဘာသာစကားအလိုက်
command များကို ဖော်ပြထားသော directory များအတွင်းရှိ ယာယီ Linux container များတွင် လုပ်ဆောင်ခဲ့ပြီး၊
Java command များကို repository ၏ root မှ လုပ်ဆောင်ခဲ့သည်။ Image အတန်းများတွင်
`docker build -f Dockerfile .` ဖော်ပြထားသော public context မှ၊
container အတွင်းသို့ socket မတပ်ဆင်ဘဲ auth အလွတ် Docker client configuration ကို အသုံးပြုခဲ့သည်။ Upstream application code ကို မပြောင်းလဲခဲ့ပါ။ Python Dockerfile ကူးယူမှုများတွင်
package သယ်ယူပို့ဆောင်ရေးကိုသာ ပြင်ဆင်ခဲ့သည်။
ထိုပြင်ဆင်မှုသည် package သယ်ယူပို့ဆောင်ရေးအတွက်သာ ဖြစ်သည်။
ပြင်ပ source များက ကြေညာထားသော SDK/အခြေခံ/runtime ဗားရှင်းများကို စမ်းသပ်ခဲ့ပြီး၊
ခေတ်မီအောင် ပြင်ဆင်ခြင်း သို့မဟုတ် ဤသင်တန်း၏ လက်ရှိ local release baseline နှင့် ကိုက်ညီကြောင်း အတည်ပြုခြင်း မပြုခဲ့ပါ။

| ယူနစ် | Source လမ်းကြောင်း | Command နှင့် ရလဒ် |
|---|---|---|
| Node todo web | `src/web` | `npm ci --include=dev`: npm ၏ internal exit-handler အမှားနှင့်အတူ exit 0၊ `npm run build`: exit 127၊ လိုအပ်သော `tsc` |
| Node todo API | `src/api` | တပ်ဆင်မှုရလဒ် အတူတူ၊ `npm run build`: exit 127၊ လိုအပ်သော prebuild မရှိ `eslint` |
| C# SQL API | `src/api` | `dotnet restore Todo.Api.csproj --configfile /workspace/NuGet.Config` နှင့် `dotnet build Todo.Api.csproj -c Release --no-restore`: နှစ်ခုစလုံး exit 0၊ nullable warning နှစ်ခု |
| C# SQL web | `src/web` | `npm ci --include=dev`: internal error နှင့်အတူ exit 0၊ `npm run build`: exit 127၊ လိုအပ်သော `tsc` |
| C# Function API | `src/api` | သတ်မှတ်ထားသော config ဖြင့် restore လုပ်ရာတွင်လည်း exit 0၊ `dotnet build Todo.Api.csproj -c Release -p:RestoreSources=https://www.nuget.org/api/v2/`: exit 0၊ ထုတ်လုပ်ထားသော WorkerExtensions restore အပါအဝင် |
| C# Function web | `src/web` | `npm ci --include=dev`: internal error နှင့်အတူ exit 0၊ `npm run build`: exit 127၊ လိုအပ်သော `tsc` |
| Python todo API | `src/api` | ပုံမှန် Docker build: PyPI TLS မအောင်မြင်။ Mirror အသုံးပြုထားသော `pip install -r requirements.txt -r requirements-test.txt`: exit 0၊ `pytest -s -q tests`: import လုပ်စဉ် exit 4၊ လိုအပ်သော `httpx`မရှိ။ Mirror အသုံးပြုထားသော image build အောင်မြင်မှု မရှိ |
| Python todo web | `src/web` | `npm ci --include=dev`: internal error နှင့်အတူ exit 0၊ `npm run build`: exit 127၊ လိုအပ်သော `tsc` |
| Store Node | `node-service` | Dockerfile build: တွင် exit 1 `npm install`၊ image မရှိ |
| Store Python | `python-service` | Mirror အသုံးပြု၍ Dockerfile copy build လုပ်ရာတွင် exit 0 |
| Store Go | `go-service` | ပုံမှန် Dockerfile build: exit 0၊ ကွန်ရက်မှ ခွဲထားသော local `GET /inventory?id=smoke` တွင် မျှော်မှန်းထားသော ပုံမှန်တုံ့ပြန်ချက်ကို ပြန်ပေးခဲ့သည် |
| AI Chat ပေါင်းစပ် image | `src` | Mirror အသုံးပြု၍ Dockerfile copy လုပ်ရာတွင် Python dependency များပြီးနောက် NodeSource/APT စနစ်တပ်ဆင်မှုအဆင့်တွင် exit 1။ သီးခြား pnpm bootstrap သည် တင်းကျပ်သော TLS စစ်ဆေးမှုကြောင့် မအောင်မြင်ခဲ့ပြီး frontend build သို့ မရောက်ခဲ့ပါ |
| AI Agents ပေါင်းစပ် image | `src` | တူညီသော image-build အဆင့်နှင့် pnpm-bootstrap မအောင်မြင်မှုများ၊ frontend build သို့ မရောက်ခဲ့ပါ |
| Search backend image | `app/backend` | Mirror အသုံးပြု၍ Dockerfile copy build လုပ်ရာတွင် exit 0၊ frontend၊ test၊ hook နှင့် cloud smoke မလုပ်ဆောင်ခဲ့ပါ |
| Contoso Chat API image | `src/api` | Mirror အသုံးပြု၍ Dockerfile copy build လုပ်ရာတွင် exit 0၊ inference မရှိ/အကဲဖြတ်ခြင်း |
| Java API gateway | `src/spring-petclinic-api-gateway` | `mvn -B -f src/pom.xml -pl spring-petclinic-api-gateway -am test`: exit 0၊ စမ်းသပ်မှု လေးခု |
| Java customers | `src/spring-petclinic-customers-service` | တူညီသော Maven command ကို `-pl spring-petclinic-customers-service`ဖြင့် လုပ်ဆောင်ရာတွင် exit 0၊ စမ်းသပ်မှု တစ်ခု |
| Java vets | `src/spring-petclinic-vets-service` | တူညီသော Maven command ကို `-pl spring-petclinic-vets-service`ဖြင့် လုပ်ဆောင်ရာတွင် exit 0၊ စမ်းသပ်မှု တစ်ခု |
| Java visits | `src/spring-petclinic-visits-service` | တူညီသော Maven command ကို `-pl spring-petclinic-visits-service`ဖြင့် လုပ်ဆောင်ရာတွင် exit 0၊ စမ်းသပ်မှု တစ်ခု |
| Java chat-agent | `src/spring-petclinic-chat-agent` | တူညီသော Maven command ကို `-pl spring-petclinic-chat-agent`ဖြင့် လုပ်ဆောင်ရာတွင် exit 0၊ စမ်းသပ်မှု မဖော်ပြခဲ့သလို model ကိုလည်း မခေါ်ခဲ့ပါ |

todo frontend ငါးခု၏/npm compilation မအောင်မြင်ခဲ့သော API များတွင် အသုံးပြုခဲ့သည်
`npm ci --include=dev` နှင့် `NODE_OPTIONS=--tls-max-v1.2` တင်းကျပ်သော SSL ကိုလည်း ဖွင့်ထားခဲ့သည်။ မျှဝေသုံးသော
နှစ်ခုကို `npm install -g pnpm@10.6.0` AI quickstart များအတွက် ကြိုးပမ်းမှုမှာ
TLS handshake သတိပေးချက်ကြောင့် exit 1 ဖြင့် ရပ်သွားခဲ့သည်။ Syntax စစ်ဆေးမှုများနှင့် ပြီးစီးသော dependency install များကို application build အောင်မြင်မှုအဖြစ် မရေတွက်ပါ။
Application build အောင်မြင်မှုအဖြစ် မရေတွက်ပါ။

အစားထိုး Python source ကို
`https://pypi.tuna.tsinghua.edu.cn/simple`ဖြင့် တိတိကျကျ ရွေးချယ်အသုံးပြုခဲ့သည်။
`--index-url` သန့်ရှင်းသော build workspace များတွင်သာ အသုံးပြုခဲ့ပြီး host setting အဖြစ် အမြဲတမ်းမထားခဲ့ပါ။
Certificate verification ကို ဆက်လက်ဖွင့်ထားခဲ့သည်။ အများပြည်သူသုံး mirror တစ်ခုသည် သီးခြား package-supply ယုံကြည်မှုဆိုင်ရာ ဆုံးဖြတ်ချက်ဖြစ်ပြီး၊
private dependency သို့မဟုတ် application data များကို ပို့ရန် အသုံးပြုရမည့် နည်းလမ်းမဟုတ်ပါ။ ကိုယ်ပိုင်လုပ်ငန်းအတွက် အဖွဲ့အစည်းက အတည်ပြုထားသော source ကို အသုံးပြုပါ။
ကိုယ်ပိုင်လုပ်ငန်းအတွက် အဖွဲ့အစည်းက အတည်ပြုထားသော source ကို အသုံးပြုပါ။

C# build နှစ်ခုစလုံးတွင် .NET 8 SDK container များနှင့် ယာယီ `/workspace/NuGet.Config`
package source စာရင်းတွင် `https://www.nuget.org/api/v2/`.
တစ်ခုတည်းသာ ပါဝင်သည့်
ကို အသုံးပြုခဲ့သည်။ Function build တွင် ထုတ်လုပ်ထားသော WorkerExtensions restore အတွက်လည်း ထို source ကို တိတိကျကျ ပေးခဲ့သည်။ ဤယာယီ setting များကို upstream သို့ commit မလုပ်ခဲ့ပါ။
မော်ကွန်းတင်ထားသော source များကို အောင်မြင်စွာ compile လုပ်နိုင်ခြင်းသည် runtime support ရှိကြောင်း ထောက်ခံအတည်ပြုခြင်း မဟုတ်ပါ။

ပြင်ပ AZD hook များ၊ cloud deployment များ၊ model ခေါ်ဆိုမှုများ၊ မျှဝေသုံး database ပြင်ဆင်မှုများ
သို့မဟုတ် အခွင့်ထူးမြင့် runtime စမ်းသပ်မှုများကို မလုပ်ဆောင်ခဲ့ပါ။ Java compilation/စမ်းသပ်မှုများက ၎င်း၏
container image သို့မဟုတ် service များကို အတည်ပြုမပေးပါ။ Go HTTP smoke စမ်းသပ်မှုသည် ဤနေရာတွင် ပြင်ပ service ၏ တစ်ခုတည်းသော
runtime smoke စမ်းသပ်မှုဖြစ်ပြီး၊ အောင်မြင်ခဲ့သော အခြားစစ်ဆေးမှုများမှာ build/နှင့် test သာ ဖြစ်သည်။

### ပြင်ပ deployment အစီအစဉ်- Container Apps Store API

သီးခြားအတည်ပြုထားသော region တွင် အဖွဲ့အတွက် အသစ်သီးသန့် group တစ်ခုကို အသုံးပြုပါ။ အခြေခံဖွဲ့စည်းမှုတွင်
private registry တစ်ခု၊ Container Apps environment တစ်ခု၊ service သုံးခု၊ Log Analytics၊
Application Insights၊ Cosmos DB၊ orders database/container တစ်ခုနှင့် Dapr state ပါဝင်သည်။
Cosmos container ၏ autoscale အများဆုံးပမာဏမှာ 4,000 RU/s ဖြစ်သည်။ ပထမစမ်းသပ်မှုအတွက် ရွေးချယ်စရာ API
Management ကို ပိတ်ထားပါ၊ ၎င်း၏ Bicep မူလတန်ဖိုးကို လက်ခံမည့်အစား။

Provision မလုပ်မီ upstream registry ၏ username/နှင့် password parameter များကို ဖြေရှင်းပါ။
ထို့အပြင် Cosmos key အခြေပြု state component ကိုလည်း ဖြေရှင်းပါ။ ကန့်သတ်အခွင့်အရေးရှိသော managed-identity registry
pull နှင့် ပံ့ပိုးထားသော Entra အခြေပြု Dapr state access ကို ဦးစားပေးပါ။ Credential များကို
parameter file ထဲတွင် မရေးပါနှင့်၊ ပြင်ပ template ကို တိတ်တဆိတ်ပြင်ဆင်ပြီး အတည်ပြုပြီးပြီဟု မဆိုပါနှင့်။
ဤအစီအစဉ်ကို အတည်ပြုရန်အတွက် သီးခြားပြန်လည်သုံးသပ်ထားသော passwordless configuration လိုအပ်သည်။
ထို့နောက်/image သုံးခုကို build
push လုပ်ပြီး၊ ပြန်လည်သုံးသပ်ထားသော template နှင့် preview ကို အတည်ပြုကာ `/`, `/inventory?id=smoke`deploy လုပ်ပြီး စမ်းသပ်ပါ
နှင့် အတိအလင်းအတည်ပြုထားသော စမ်းသပ်ရန်ဖန်တီးထားသည့်/order များကို ဖတ်ရှုပါ။ အသုံးပြုသူ ပြန်လည်သုံးသပ်သည်အထိ resource အားလုံးကို ထားရှိပါ။ သီးခြား cleanup အတည်ပြုချက်ရပြီးမှသာ
သတ်မှတ်ထားသော သီးသန့် group ကို ဖျက်ပါ။

### ပြင်ပ deployment အစီအစဉ်- AI Chat quickstart

သင်တန်းတွင် ဆက်လက်ထားရှိသော project ကို မသုံးဘဲ group အသစ်နှင့် AI project အသစ်ကို အသုံးပြုပါ။ Upstream
အခြေခံဖွဲ့စည်းမှုတွင် AI account/နှင့် project၊ chat deployment၊ Storage၊ registry၊
monitoring၊ Container Apps environment/နှင့် app၊ workload identity၊ role grant များ ပါဝင်သည်။
Search သည် ရွေးချယ်စရာဖြစ်ပြီး မူလအတိုင်း ပိတ်ထားသည်။ Upstream model ၏/ဗားရှင်း/နှင့် capacity ကို
လက်ရှိ ဒေသတွင်း catalog နှင့် တိုက်စစ်ပါ။ မူလတန်ဖိုးများသည် သင့်တော်နေဆဲဟု မယူဆပါနှင့်။
သင့်တော်နေဆဲဟု မယူဆပါနှင့်။

လုပ်ဆောင်မီ `preup` environment validation နှင့် `postdeploy` script များကို ပြန်လည်သုံးသပ်ပါ။
`azd up`။ Region၊ model quota၊ role assignment ခွင့်ပြုချက်များနှင့်
keyless workload access ကို အတည်ပြုပါ။ GenAI content recording ကို ပိတ်ထားပါ။ Template
ကို အတည်ပြုပြီးနောက်/preview ပြုလုပ်ကာ deployment အတွက် အတိအလင်းခွင့်ပြုချက်ရယူပြီး UI root နှင့်
စမ်းသပ်ရန်ဖန်တီးထားသော `/chat` ပြီးစီးသော output ပါဝင်သည့် request ကို စမ်းသပ်ပါ။ ပြန်လည်သုံးသပ်သည်အထိ resource အသစ်များကို ထားရှိပါ။
Cleanup လုပ်ရန် soft-delete အပြုအမူအပါအဝင် သတ်မှတ်ထားသော group ကို အတိအကျခွင့်ပြုချက် လိုအပ်သည်။

### ပြင်ပ deployment အစီအစဉ်- AI Agents quickstart

နောက်ထပ် group အသစ်တစ်ခုကို/သတ်မှတ်ထားသော Bicep က ခွင့်ပြုထားသည့် region ရှိ project နှင့်အတူ အသုံးပြုပါ။
(`eastus`, `eastus2`, `swedencentral`, `westus`သို့မဟုတ် `westus3`)ကို လက်ရှိ
agent/model ရရှိနိုင်မှုအပေါ် မူတည်၍ ရွေးချယ်ပါ။ အခြေခံဖွဲ့စည်းမှုတွင် AI account/နှင့် project၊ model၊
Storage၊ registry၊ monitoring၊ Container Apps environment တစ်ခုနှင့်/app၊ workload
identity နှင့် role grant များ ပါဝင်သည်။ ရွေးချယ်စရာ Search နှင့် embeddings များကို မူလအတိုင်း ပိတ်ထားသည်။
Parameter file နှင့် Bicep တွင် fallback model setting မတူညီသဖြင့် တိတိကျကျ ဖြေရှင်းပါ။

AZD hook အားလုံးကို ပြန်လည်သုံးသပ်ပြီး message content tracing ကို ပိတ်ကာ ရွေးချယ်ထားသော
model/ဗားရှင်း/SKU/နှင့် capacity ကို အတည်ပြုပါ။ အတည်ပြုမီ create-only preview ကို ပြင်ဆင်ပါ။
ထို့နောက် provision လုပ်ပြီး/ပြန်လည်သုံးသပ်ထားသော `azd up` flow ဖြင့် deploy လုပ်ကာ စမ်းသပ်ပါ `/`ပြီးလျှင်
နမူနာ၏ `/agent` endpoint ကို စမ်းသပ်ရန်ဖန်တီးထားသော input များဖြင့် စမ်းသပ်ပါ။ Agent evaluation သို့မဟုတ်
red-team workflow များသည် အလိုအလျောက်လုပ်ဆောင်သည့် smoke
စစ်ဆေးမှုများမဟုတ်ဘဲ သီးခြားငွေကုန်ကျသော လုပ်ဆောင်မှုများဖြစ်သည်။ ပြန်လည်သုံးသပ်သည်အထိ resource များနှင့် စမ်းသပ်မှုအတွက်ဖန်တီးထားသော state ကို ထားရှိပါ။ Cleanup
လုပ်ရန် သီးခြား group အတိအကျအတွက် သီးခြားခွင့်ပြုချက်လိုအပ်သည်။

### ပြင်ပ deployment အစီအစဉ်- Search + OpenAI demo

ပထမဦးစွာ hosting target ကို ရွေးပါ။ သတ်မှတ်ထားသော Bicep သည် README တွင် Container Apps ဟု ရေးထားသော်လည်း App Service နှင့်
B1 plan ကို မူလအတိုင်း သတ်မှတ်ထားသည်။ ကနဦးအစီအစဉ်တွင်
B1 plan အသစ်တစ်ခု၊/Web App၊ Basic Search၊ OpenAI chat/နှင့် embedding deployment များ၊ Storage နှင့်
monitoring ပါဝင်သည်။ ရွေးချယ်စရာ Speech၊ Cosmos history၊ evaluation နှင့် cloud ingestion များကို ပိတ်ထားပါ။
လက်ရှိ model အမည်များ၊ ဗားရှင်းများ၊ deployment အမည်များ၊ SKU များနှင့်
capacity များကို တိတိကျကျ ရွေးချယ်ပါ။ ၎င်း၏ environment substitution များသည် deployment အတွက် အတည်ပြုထားသော မူလတန်ဖိုးများ မဟုတ်ပါ။

AZD hook များနှင့် indexing အပြုအမူကို ပြန်လည်သုံးသပ်ပါ။ ဖန်တီးထားသော document များကိုသာ အသုံးပြုပြီး app ၏ Search
၊/OpenAI၊/Storage ဝင်ရောက်ခွင့်အတွက် Entra role များကို အတည်ပြုပါ။ ဒေသဆိုင်ရာ စစ်ဆေးမှုများပြီးနောက်
validation၊/preview နှင့် deployment အတည်ပြုချက်ရယူပြီး ပြန်လည်သုံးသပ်ထားသော `azd up`ကို လုပ်ဆောင်ပါ၊
`/`ထို့နောက် စမ်းသပ်ရန်ဖန်တီးထားသော `/chat` တုံ့ပြန်ချက်တွင် မျှော်မှန်းထားသော ကိုးကားချက်များ ပါဝင်ကြောင်း စစ်ဆေးပါ။
private document များကို seed-data directory ထဲသို့ ဘယ်တော့မျှ မထည့်ပါနှင့်။
Search ကို deployment ရပ်တန့်သွားပြီးနောက်တွင်ပင် ကုန်ကျစရိတ် ဖြစ်ပေါ်စေနိုင်သည်။ ပြန်လည်သုံးသပ်ရန် သီးသန့် group ကို ထားရှိပြီး
နောက်ပိုင်းတွင် သတ်မှတ်ထားသော scope အတိအကျအတွက် cleanup အတည်ပြုချက် တောင်းခံပါ။

### ပြင်ပ deployment အစီအစဉ်- Container Apps ပေါ်ရှိ Java

upstream က ခွင့်ပြုထားသော region တွင် အဖွဲ့အတွက် သီးသန့် group အသစ်တစ်ခုကို အသုံးပြုပါ။ အခြေခံဖွဲ့စည်းမှုတွင်
registry၊ identity များ၊ VNet/subnet၊ Container Apps environment၊ Java
component သုံးခု၊ app service ငါးခု၊ MySQL Flexible Server/database၊ monitoring နှင့်
OpenAI ပါဝင်သည်။ Database မူလတန်ဖိုးများမှာ Burstable B1ms၊ 20 GB၊ ခုနစ်ရက် backup နှင့် HA မရှိခြင်းတို့ဖြစ်သည်။
အသုံးမပြုတော့သော embedding မူလတန်ဖိုးနှင့် ရက်စွဲဟောင်းပါ image များကို လက်ရှိ lifecycle
နှင့် image support တို့နှင့် တိုက်စစ်ပြီးမှ deployment configuration ကို ရွေးချယ်ပါ။

နောက်ထပ် မကိုက်ညီမှုတစ်ခုကိုလည်း ဦးစွာဖြေရှင်းပါ။ Parameter များက ရက်စွဲဟောင်းပါ prebuilt MCR
image များကို ရွေးထားသော်လည်း `azure.yaml` သည် source build များကို ဖော်ပြထားပြီး ၎င်း၏ ကိုယ်ပိုင် `up` workflow
မှာ provision လုပ်ခြင်းသာဖြစ်သည်။ Prebuilt နှင့် source-built image များထဲမှ တစ်ခုကို တိတိကျကျ ရွေးပါ။ Maven build ဖြင့် မည်သည့်လမ်းကြောင်းကိုမျှ အတည်ပြုထားခြင်း မရှိပါ။ ထို့အပြင် administrator password
စတင်သတ်မှတ်မှုနှင့် Azure services အားလုံးကို ခွင့်ပြုထားသော ကျယ်ပြန့်သည့် database firewall စည်းမျဉ်းတို့ကိုလည်း
အတည်ပြုမီ ဖြေရှင်းပါ။
စကားဝှက်မလိုသော ဒေတာဘေ့စ်/စတင်တည်ဆောက်ရေး ဝင်ရောက်ခွင့်ကို ပံ့ပိုးထားသည့်နေရာများတွင် ဦးစားပေးပါ။ စကားဝှက်
ဖိုင် သို့မဟုတ် လျှို့ဝှက်ချက်ပါဝင်သော ကွန်မန်းလိုင်းကို ဤအစီအစဉ်က ခွင့်ပြုမထားပါ။ ထို
ဆုံးဖြတ်ချက်များချပြီးနောက် hooks များကို ပြန်လည်သုံးသပ်ပါ၊/ကြိုတင်စစ်ဆေးပါ၊ ရွေးချယ်ထားသော image လမ်းကြောင်းကို ဖြန့်ချိပြီး
gateway နှင့် ဖတ်ရှုရန်သာခွင့်ပြုထားသော Petclinic လမ်းကြောင်းများကို စမ်းသပ်ပါ။ စမ်းသပ်ဖန်တီးထားသော chat-agent ခေါ်ဆိုမှုသည်
သီးခြား model စစ်ဆေးမှုဖြစ်သည်။ ပြန်လည်သုံးသပ်ရန် အရာအားလုံးကို သိမ်းဆည်းထားပါ။ နောက်ပိုင်းရှင်းလင်းမှုကို
အထူးခွင့်ပြုထားသော group တွင်သာ ကန့်သတ်ပါ၊ ပြင်ပအရင်းအမြစ်များကို ပြန်လည်အသုံးမပြုပါနှင့်။

## စာရွက်စာတမ်းနှင့် စမ်းသပ်လွှမ်းခြုံမှု၏ နယ်နိမိတ်များ

ရှိပြီးသား link-checker unit suite သည် အောင်မြင်ပြီး၊ တင်းကျပ်သော MkDocs workshop build သည်လည်း
ပြန်လည်ထည့်သွင်းပြီးနောက် အောင်မြင်သည် `requirements-dev.txt` သီးခြားပတ်ဝန်းကျင်တစ်ခုတွင်။
နောက်ဆုံး offline English စစ်ဆေးမှုတွင် **ဖိုင် 67 ခု၊ ဒေသတွင်းလင့်ခ် 725 ခု၊ အမှား သုညခု ရှိကြောင်း ဖော်ပြသည်**;
ပြင်ပ URL 272 ခုကို စာရင်းပြုစုထားခြင်းသာဖြစ်ပြီး ဝင်ရောက်မယူထားပါ။

English အခန်းများတွင် Bicep/YAML/Python ပေါင်းစည်းမှုအပိုင်းအစများ၊ လက်စွဲ
ကွန်မန်းများနှင့် သီးခြားစီ ထိန်းသိမ်းထားသော ပြင်ပ template များ ပါဝင်သည်။ ၎င်းတို့သည် **အားလုံး
သီးခြားစီ လုပ်ဆောင်နိုင်သော အက်ပလီကေးရှင်းများ မဟုတ်ပါ**. ကုဒ်အကွက်တိုင်းကို script အဖြစ် မလုပ်ဆောင်ပါနှင့်
သို့မဟုတ် ပြင်ပပရောဂျက်များကို ဤဒေသတွင်းစမ်းသပ်မှုများက အတည်ပြုပြီးကြောင်း မဖော်ပြပါနှင့်။ နိုဝင်ဘာလ
ရက်စွဲပါ ရှိပြီးသား သုံးသပ်ချက်များသည် သမိုင်းမှတ်တမ်းအထောက်အထားများသာဖြစ်ပြီး ဒီဇင်ဘာလတွင် အသစ်လုပ်ဆောင်ထားသော စမ်းသပ်မှုများ မဟုတ်ပါ။

ကနဦးစစ်ဆေးမှုတွင် root README၊ English အခန်းများ၊ အရင်းအမြစ်များနှင့် workshop တို့မှ ကုဒ်အကွက်များကို စာရင်းပြုစုရာတွင်
တွေ့ရှိခဲ့သည်မှာ **Python block 42 ခု**, အားလုံးကို Python 3.13 ၏
`ast.parse`ဖြင့် parse လုပ်နိုင်သည်။ ဤစစ်ဆေးမှုသည်
syntax ကိုသာ စစ်ဆေးပြီး imports၊ ဝန်ဆောင်မှုလိုက်ဖက်မှု၊ ပတ်ဝန်းကျင်ရှိ အက်ပလီကေးရှင်းကုဒ် ပျောက်ဆုံးမှု၊
အထောက်အထားများ သို့မဟုတ် လုပ်ဆောင်ချိန်အပြုအမူကို မစစ်ဆေးပါ။ အလားတူ စာရင်းတွင် Bicep
အပိုင်းအစ 105 ခု၊ YAML block 59 ခုနှင့် ရိုးရိုး Bash block 474 ခု ပါဝင်ပြီး ၎င်းတို့ကို အစုလိုက် မလုပ်ဆောင်ခဲ့ပါ။
Bash setup/နှင့် PowerShell setup script တို့သည် syntax စစ်ဆေးမှုများကို အောင်မြင်သည်။
ကနဦးစစ်ဆေးမှုတွင် dev-container image/၏ features များကို အစမှအဆုံး build မလုပ်ခဲ့ပါ။
နောက်ဆက်တွဲရလဒ်များတွင် image build ပြီးခြင်း၊ tools များ အလုပ်လုပ်ခြင်းနှင့် post-create
လုပ်ဆောင်မှုတို့ကို ခွဲခြားဖော်ပြထားသည်။

ထုတ်လုပ်ထားသော `translations/` နှင့် `translated_images/` တို့ကို တည်းဖြတ်မထားပါ။
တိုက်ရိုက်အသုံးပြုနိုင်သော အထောက်အထားများ၊ ပတ်ဝန်းကျင်မှ ဒေတာအပြည့်အစုံ၊ အကောင့်သတ်မှတ်ချက်များ သို့မဟုတ် ချိတ်ဆက်မှု
စာကြောင်းများကို ဤအတည်ပြုမှတ်တမ်းတွင် မထည့်သွင်းရပါ။

ဥပမာများအညွှန်းတွင် ချိတ်ဆက်ထားသော ပြင်ပ repository ဆယ်ခုစလုံးကို ဝင်ရောက်ကြည့်ရှုနိုင်သည်။ ငါးခုမှာ
သိမ်းဆည်းထားပြီးဖြစ်သည်။ ၎င်းတို့မှာ `todo-*` လင့်ခ်လေးခုနှင့် `contoso-chat`တို့ဖြစ်သည်။ ယခုအခါ ၎င်းတို့ကို အတိအလင်း
သမိုင်းဆိုင်ရာ ကိုးကားချက်များအဖြစ် သတ်မှတ်ထားပြီး root quick start တွင် ထိန်းသိမ်းထားသော ဒေသတွင်း Flask API ကို အသုံးပြုသည်။
အထက်ပါ သတ်မှတ်ထားသော build အထောက်အထားများက ထိန်းသိမ်းထားဆဲဖြစ်သော ပြင်ပအက်ပလီကေးရှင်းငါးခုသည်
အစမှအဆုံးအထိ ဖြန့်ချိနိုင်ခြင်း သို့မဟုတ် လုပ်ဆောင်နိုင်ခြင်းကို သက်သေမပြပါ။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->