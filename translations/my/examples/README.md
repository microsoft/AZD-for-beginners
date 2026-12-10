# နမူနာများ — အင်္ဂလိပ်ရင်းမြစ်နှင့် Azure Samples

ဤအရာများသည် လေ့လာရန် နမူနာများဖြစ်ပြီး production အတွက် အသိအမှတ်ပြုထားသော application များ မဟုတ်ပါ။
Command များ မလုပ်ဆောင်မီ နမူနာတစ်ခုစီ၏ လိုအပ်ချက်များ၊ ကန့်သတ်ချက်များ၊ ကုန်ကျစရိတ်များနှင့်
ရှင်းလင်းဖယ်ရှားနည်း ညွှန်ကြားချက်များကို ဖတ်ပါ။ သင့် subscription တွင် Azure ရရှိနိုင်မှုနှင့် quota များကို စစ်ဆေးရပါမည်။

- [သင်တန်း ပင်မစာမျက်နှာ](../README.md)
- [ထည့်သွင်းခြင်း](../docs/chapter-01-foundation/installation.md)
- [ပြဿနာဖြေရှင်းခြင်း](../docs/chapter-07-troubleshooting/common-issues.md)

## စက်တွင်းတွင် အမှန်တကယ်ရှိသောအရာများ

ဤနေရာတွင် **application နမူနာ လေးခု** နှင့် **infrastructure အခြေခံဖွဲ့စည်းပုံတစ်ခု ရှိသည်**:

| နမူနာ | စက်တွင်း အကောင်အထည်ဖော်မှု | လေ့လာရန် အဓိကအကြောင်းအရာ | အဆင့် |
|---|---|---|---|
| [ရိုးရှင်းသော Flask API](../../../examples/container-app/simple-flask-api) | Flask CRUD API၊ Dockerfile၊ Bicep၊ `azure.yaml` | Container ဖြန့်ချထားခြင်း၊ probe များ၊ log များ | အစပြုသူ |
| [ဝန်ဆောင်မှုနှစ်ခုပါ microservices](../../../examples/container-app/microservices) | Node.js gateway နှင့် ဖတ်ရှုရန်သာဖြစ်သော Python product service၊ Dockerfile များ၊ Bicep၊ `azure.yaml` | အတွင်းပိုင်း HTTPS ဆက်သွယ်မှု၊ သီးခြားစီ အရွယ်ချဲ့ခြင်း | အလယ်အလတ် |
| [Database app](../../../examples/database-app) | Flask read API၊ Azure SQL၊ App Service၊ Bicep၊ `azure.yaml` | SQL ချိတ်ဆက်မှု၊ စတင်ပြင်ဆင်ခြင်း၊ log များ | အလယ်အလတ် |
| [Azure OpenAI chat](../../../examples/azure-openai-chat) | စက်တွင်း Python CLI၊ Azure OpenAI နှင့် Key Vault Bicep၊ infrastructure သာ `azure.yaml` | Model ပြင်ဆင်ဖန်တီးခြင်း၊ chat မှတ်တမ်း၊ token ခန့်မှန်းချက်များ | အလယ်အလတ် |
| [Retail infrastructure](../../../examples/retail-multiagent-arm-template) | ARM template၊ parameter များ၊ Bash deployment script၊ **hello-world container များသာ** | အနာဂတ် multi-agent application အတွက် infrastructure | အဆင့်မြင့် |

ဤ [retail scenario](retail-scenario.md) သည် **ဗိသုကာ အစီအစဉ်မူကြမ်း**, သာဖြစ်ပြီး
ပြီးပြည့်စုံသော multi-agent အကောင်အထည်ဖော်မှု မဟုတ်ပါ။ Retail agent code၊ chat frontend၊ router
API၊ search data pipeline၊ evaluation CLI၊ အလိုအလျောက် failover သို့မဟုတ် production အတွက်
လုံခြုံကြံ့ခိုင်အောင် ပြင်ဆင်မှုများ မပါဝင်ပါ။ ၎င်းတို့ကို သီးခြား ဒီဇိုင်းဆွဲ၊ တည်ဆောက်ပြီး စမ်းသပ်ရပါမည်။

ဤ [microservices အကျဉ်းချုပ်](microservices/README.md) သည် လုပ်ဆောင်နိုင်သော
ဝန်ဆောင်မှုနှစ်ခုပါ နမူနာကို ညွှန်းထားခြင်းဖြစ်ပြီး သီးခြား deployment directory တစ်ခု မဟုတ်ပါ။

## အကြံပြုထားသော လေ့လာရေးလမ်းကြောင်း

1. Flask API ကို ဖြန့်ချထားပြီး `/health` နှင့် CRUD လုပ်ဆောင်ချက်များကို စစ်ဆေးပါ။
2. Database app ကို ဖြန့်ချထားပြီး ကြိုတင်ထည့်သွင်းထားသော product ငါးခုကို စစ်ဆေးပါ။
3. ဝန်ဆောင်မှုနှစ်ခုပါ နမူနာကို ဖြန့်ချထားပြီး gateway မှ product သို့ ပို့သော request များကို စစ်ဆေးပါ။
4. Chat resource များကို ပြင်ဆင်ဖန်တီးပြီး အပြန်အလှန်အသုံးပြုနိုင်သော CLI ကို **စက်တွင်းတွင် လုပ်ဆောင်ပါ**.
5. အလုပ်လုပ်နိုင်သော နမူနာများကို ပြီးဆုံးပြီးနောက် retail မူကြမ်းကို လေ့လာပါ။

Application နမူနာတစ်ခုစီအတွက် လိုအပ်ချက်များ ဖြည့်ဆည်းခြင်းနှင့် စစ်ဆေးခြင်းအပါအဝင်
မိနစ် ၃၀–၆၀ ခန့် အချိန်ပေးပါ။ Retail အကောင်အထည်ဖော်မှုသည် သီးခြား development project ဖြစ်ပြီး
မိနစ် ၃၀ ကြာ workshop မဟုတ်ပါ။ ၎င်း၏ ဗိသုကာကို ဖတ်ရှုရန် ၂–၃ နာရီခန့် ကြာပြီး အကောင်အထည်ဖော်ခြင်းနှင့်
production အတွက် အဆင်သင့်ဖြစ်စေရန် လမ်းညွှန်တွင် နမူနာအဖြစ် ဖော်ပြထားသော
development နာရီ ၈၀–၁၂၀ ထက် များစွာ ပိုကြာနိုင်သည်။

## အမြန်စတင်ရန်

ပထမ container နမူနာအတွက် repository root မှ လုပ်ဆောင်ပါ။

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

မျှော်လင့်ရလဒ် - HTTP 200 နှင့် အောက်ပါတို့ပါဝင်သော JSON `"status": "healthy"`.
စက်တွင်း container build အတွက် Docker လုပ်ဆောင်နေဖို့ လိုအပ်သည်။

Chat အတွက် [chat README](azure-openai-chat/README.md)ကို လိုက်နာပါ -
`azd provision`ကို သုံးပါ၊ Key Vault မှ API key ကို လက်ရှိ shell ထဲသို့ ထည့်ပါ၊
`src/requirements.txt`ကို ထည့်သွင်းပြီး `python src/chat.py`ကို လုပ်ဆောင်ပါ။ Hosted chat service မရှိပါ။

Retail အတွက် [ARM လမ်းညွှန်ကို အသုံးပြုပါ](retail-multiagent-arm-template/README.md).
၎င်းတွင် အောက်ပါတို့ မပါဝင်ဘဲ `azure.yaml` အောက်ပါတို့ဖြင့် ဖြန့်ချထားခြင်း သို့မဟုတ် ဖယ်ရှားခြင်းကို **မ** ပြုလုပ်ပါ - `azd up`/`azd down`.

## ကုန်ကျစရိတ်နှင့် ကန့်သတ်ချက်များ

- Deployment အားလုံးသည် ကုန်ကျစရိတ်ကျသင့်သော Azure resource များကို ဖန်တီးသည်။ Scale-to-zero သည်
  app compute နှင့်သာ သက်ဆိုင်ပြီး registry၊ database၊ storage၊ search သို့မဟုတ် log ကုန်ကျစရိတ်များကို မဖယ်ရှားပါ။
- စျေးနှုန်းအတိအကျသည် region၊ ငွေကြေး၊ traffic၊ model/SKU နှင့် ထိန်းသိမ်းသည့်ကာလတို့အပေါ် မူတည်သည်။
  ဖြန့်ချမထားမီ [Azure pricing calculator ကို အသုံးပြုပြီး](https://azure.microsoft.com/pricing/calculator/)
  Azure Cost Management တွင် ဘတ်ဂျက် သတ်မှတ်ပါ။
- Flask CRUD ဒေတာသည် memory ထဲတွင်ရှိပြီး မူလအနေဖြင့် worker တစ်ခုနှင့် replica
  အများဆုံးတစ်ခုသာ ကန့်သတ်ထားသည်။ ပြန်စတင်သည့်အခါ သို့မဟုတ် scale-to-zero ဖြစ်သည့်အခါ ဒေတာ ပျောက်သွားသည်။ ၎င်းသည် အမြဲတမ်းသိုလှောင်မှု မဟုတ်ပါ။
- Product microservice သည် GET endpoint များကိုသာ ဖော်ပေးသည်။ Order service၊ user
  service၊ database၊ Service Bus၊ C#သို့မဟုတ် Go အကောင်အထည်ဖော်မှု မပါဝင်ပါ။
- Application Insights resource များသည် application အားလုံးကို အလိုအလျောက် instrument မလုပ်ပေးပါ။
  အမှန်တကယ် ထုတ်ပေးသော telemetry အတွက် နမူနာတစ်ခုစီကို ကြည့်ပါ။
- နမူနာများတွင် application authentication ကို အကောင်အထည်မဖော်ထားပါ။ Production မတိုင်မီ identity၊ authorization၊
  အမြဲတမ်းသိုလှောင်မှု၊ network ထိန်းချုပ်မှုများ၊ စမ်းသပ်မှုများနှင့် လုပ်ငန်းလည်ပတ်ရေး လုပ်ထုံးလုပ်နည်းများကို ထည့်ပါ။

## ပြင်ပ Azure Samples — သီးခြား clone လုပ်ပါ

ဤလင့်ခ်များသည် သီးခြား repository များကို ညွှန်းထားခြင်းဖြစ်ပြီး **စက်တွင်း နမူနာများ မဟုတ်ပါ**.
ပြင်ဆင်သတ်မှတ်နည်း၊ အကောင်အထည်ဖော်မှု၊ dependency များနှင့် ကုန်ကျစရိတ်များအတွက် ၎င်းတို့၏ ထိန်းသိမ်းသူများတွင် တာဝန်ရှိသည်။

| နမူနာ | အဓိကအကြောင်းအရာ |
|---|---|
| [Node.js + MongoDB todo](https://github.com/Azure-Samples/todo-nodejs-mongo) | Database ပါသော Node.js application |
| [C# + SQL todo](https://github.com/Azure-Samples/todo-csharp-sql) | C# နှင့် Azure SQL |
| [Static Web Apps + Functions](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) | C ပါသော static frontend# Functions နှင့် SQL |
| [Python Functions + MongoDB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) | Python serverless application |
| [Container Apps store API](https://github.com/Azure-Samples/container-apps-store-api-microservice) | Container ဖြင့်ထုပ်ပိုးထားသော store backend |
| [AI chat အမြန်စတင်ရန်](https://github.com/Azure-Samples/get-started-with-ai-chat) | AI chat application |
| [AI agents အမြန်စတင်ရန်](https://github.com/Azure-Samples/get-started-with-ai-agents) | Agent application |
| [Search + OpenAI သရုပ်ပြ](https://github.com/Azure-Samples/azure-search-openai-demo) | Search နှင့် ကိုးကားချက်များပါသော RAG |
| [Contoso Chat](https://github.com/Azure-Samples/contoso-chat) | စကားပြောဆိုနိုင်သော AI နမူနာ |
| [Container Apps ပေါ်ရှိ Java](https://github.com/Azure-Samples/java-on-aca) | Java microservices |

အခြား project များကို [AZD template gallery တွင် ရှာဖွေပါ](https://azure.github.io/awesome-azd/).
ပြင်ပ project တစ်ခု၏ လက်ရှိ README ကို မစစ်ဆေးဘဲ `azd` ကို ပံ့ပိုးသည်ဟု မယူဆပါနှင့်။

## Repository ဖွဲ့စည်းပုံ

```text
examples/
├── azure-openai-chat/               # Local CLI + model infrastructure
├── container-app/
│   ├── simple-flask-api/            # Single Flask API
│   └── microservices/               # Gateway + read-only product service
├── database-app/                    # Flask + Azure SQL on App Service
├── microservices/README.md          # Navigation to the canonical example
├── retail-multiagent-arm-template/  # Infrastructure scaffold only
└── retail-scenario.md               # Architecture blueprint
```

ဤအညွှန်းတွင် မျှဝေအသုံးပြုသော `configurations/`, `scripts/`သို့မဟုတ် test directory ရှိမည်ဟု
ကတိမပေးထားပါ။ အမှန်တကယ်ရှိသော ဖိုင်များနှင့် ရွေးချယ်နိုင်သော တိုးချဲ့မှု အကြံပြုချက်များကို လမ်းညွှန်တစ်ခုစီတွင် ဖော်ပြထားသည်။

## ရှင်းလင်းဖယ်ရှားခြင်း

AZD နမူနာ လေးခုအတွက် ဤအရာကို **ရွေးချယ်ထားသော နမူနာ directory မှ လုပ်ဆောင်ပါ**:

```bash
azd down
```

ဖျက်ပစ်ရန် အတည်ပြုချက်ကို သေချာစစ်ဆေးပါ။ Retail အတွက် ၎င်း၏ ARM လမ်းညွှန်ပါ ညွှန်ကြားချက်များကို အသုံးပြုပြီး
သင်ဖန်တီးထားသော သီးသန့် resource group ကိုသာ ဖျက်ပါ။ ရှင်းလင်းဖယ်ရှားပြီးနောက် Azure Cost Management ကို
စစ်ဆေးပါ။ ငွေတောင်းခံမှုဒေတာသည် နောက်မှ ရောက်လာနိုင်သည်။

## ပါဝင်ကူညီခြင်း

Application နမူနာတစ်ခုစီတွင် source၊ infrastructure၊ deployment configuration၊ လက်တွေ့လုပ်ဆောင်နိုင်သော ပြင်ဆင်နည်းနှင့်
စစ်ဆေးနည်း အဆင့်များ၊ ကန့်သတ်ချက်များနှင့် ရှင်းလင်းဖယ်ရှားနည်း ညွှန်ကြားချက်များကို ထည့်သွင်းပါ။
ဗိသုကာသာပါသော အကြောင်းအရာနှင့် မပြည့်စုံသော snippet များကို ရှင်းလင်းစွာ အမှတ်အသားပြုပါ။
Deployment၊ လုပ်ဆောင်ချက်နှင့် လုပ်ငန်းလည်ပတ်မှုဆိုင်ရာ စမ်းသပ်ချက်များမရှိဘဲ production အတွက် အဆင်သင့်ဖြစ်သည်ဟု မဆိုပါနှင့်။

[မကြာခဏမေးသောမေးခွန်းများ](../resources/faq.md) · [လေ့လာရေးလမ်းညွှန်](../resources/study-guide.md) ·
[ပြဿနာတစ်ခု တိုင်ကြားရန်](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->