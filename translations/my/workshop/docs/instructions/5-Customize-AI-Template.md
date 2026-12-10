# 5. Template ကို စိတ်ကြိုက်ပြင်ဆင်ခြင်း

[!TIP]
> **ဤမော်ဂျူးအဆုံးတွင် သင်လုပ်ဆောင်နိုင်မည့်အရာများ-**

    - [ ] Distinguish configuration changes from application implementation
    - [ ] Plan a grounded retrieval customization
    - [ ] Enable and inspect tracing without unnecessarily capturing sensitive content
    - [ ] Locate and run the sample's current evaluation and red-teaming tests
    - [ ] **Lab 5:** Build a customization and validation plan

---

## 5.1 အခြေခံအခြေအနေတစ်ခု သတ်မှတ်ပါ

ယခင်မော်ဂျူးများမှ စတင်ပြင်ဆင်ထားသော [AI Agents ကို စတင်အသုံးပြုခြင်း](https://github.com/Azure-Samples/get-started-with-ai-agents) repository ကို အသုံးပြုပါ။ မည်သည့်အရာကိုမျှ မပြောင်းလဲမီ template revision၊ AZD ဗားရှင်း၊ ရွေးချယ်ထားသော environment၊ model deployment နှင့် အလုပ်လုပ်နေသော နမူနာမေးခွန်းများကို မှတ်တမ်းတင်ပါ။

ဤနမူနာသည် agent ဖြင့် လုပ်ဆောင်သော chat application တစ်ခုကို အကောင်အထည်ဖော်ထားသည်။ Environment variable များ သတ်မှတ်ခြင်း သို့မဟုတ် နောက်ထပ် instruction ဖိုင်များ သိမ်းဆည်းခြင်းဖြင့်သာ ၎င်းသည် agent နှစ်ခုပါ retail စနစ်တစ်ခုအဖြစ် **ပြောင်းလဲမသွားပါ**။ အပို agent များ၊ tool handler များ၊ routing၊ authorization နှင့် data access တို့အတွက် application code လိုအပ်သည်။

လက်ရှိ deploy လုပ်ထားသော agent ၏ instruction များနှင့် tool များကို Foundry တွင် စစ်ဆေးပါ။ အချက်အလက်အခြေပြုမေးခွန်းတစ်ခု၊ ရှာဖွေထုတ်ယူမှုဆိုင်ရာမေးခွန်းတစ်ခုနှင့် နမူနာဒေတာဖြင့် ဖြေမရနိုင်သောမေးခွန်းတစ်ခုကို စမ်းသပ်ပါ။ ချောမွေ့စွာဖြေဆိုထားသည့်အဖြေ မှန်ကန်သည်ဟု မယူဆဘဲ ကိုးကားချက်များကို အမှန်တကယ်ရင်းမြစ်စာရွက်စာတမ်းများနှင့် တိုက်ဆိုင်စစ်ဆေးပါ။

## 5.2 အသိပညာရှာဖွေထုတ်ယူမှုကို စိတ်ကြိုက်ပြင်ဆင်ပါ

Template သည် ဖိုင်အခြေပြု ရှာဖွေထုတ်ယူမှုနှင့် ရွေးချယ်နိုင်သော Azure AI Search ပေါင်းစည်းမှုကို ပံ့ပိုးပေးသည်။ အညွှန်းတည်ဆောက်ခြင်းနှင့် tool ပြင်ဆင်သတ်မှတ်ခြင်းအတွက် [လက်ရှိ AI Search လမ်းညွှန်](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/ai_search.md) ကို လိုက်နာပါ။

```bash
# Infrastructure settings; these can add charges
azd env set USE_AZURE_AI_SEARCH_SERVICE true
azd provision --preview
azd up
```

ဝန်ဆောင်မှုကို ဖွင့်ခြင်းသည် ရှာဖွေထုတ်ယူမှုလုပ်ငန်းစဉ်၏ အစိတ်အပိုင်းတစ်ခုသာ ဖြစ်သည်။ သင့်ကိုယ်ပိုင်ဒေတာကို မတင်မီ-

1. စာရွက်စာတမ်းများကို အသုံးပြုခွင့်ရှိကြောင်း အတည်ပြုပြီး အရေးကြီးသောအချက်အလက်များကို ဖယ်ရှားပါ။
2. သင့်ဒေသတွင် ပံ့ပိုးပေးထားသော embedding model တစ်ခုကို ရွေးချယ်ပြီး ၎င်းနှင့် ကိုက်ညီသော ဗားရှင်း၊ deployment အမျိုးအစားနှင့် vector dimension များကို သတ်မှတ်ပါ။
3. နမူနာတွင် မှတ်တမ်းတင်ထားသော လုပ်ငန်းစဉ်ကို အသုံးပြု၍ index ကို ဖန်တီး/ဖြည့်သွင်းပါ။
4. ထို index ကို အသုံးပြုရန် agent ၏ retrieval tool ကို ပြင်ဆင်သတ်မှတ်ပါ။
5. သက်ဆိုင်ရာစာရွက်စာတမ်း မရှိသည့်အခါ ရှာဖွေထုတ်ယူမှု၊ ကိုးကားချက်များ၊ authorization နှင့် လုပ်ဆောင်ပုံတို့ကို စမ်းသပ်ပါ။

Dimension များကို စစ်ဆေးပြီး လိုအပ်သလို vector များကို ပြန်လည်တည်ဆောက်/ပြန်လည်အညွှန်းတင်ခြင်းမပြုဘဲ `text-embedding-3-small` မှ အခြား embedding model သို့ မပြောင်းပါနှင့်။ `retail-products` ကဲ့သို့သော အမည်တစ်ခုသည် အကောင်အထည်ဖော်ပြီးသော catalog သို့မဟုတ် access-control မူဝါဒ မဟုတ်ပါ။

## 5.3 Tracing နှင့် စောင့်ကြည့်ခြင်း

[နမူနာ၏ observability လမ်းညွှန်](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#tracing-and-monitoring) ကို လိုက်နာပါ။ လိုအပ်သော Application Insights resource နှင့် connection ရှိပြီးဖြစ်ကြောင်း သေချာစေပါ။ အခြေခံအဆောက်အအုံဆိုင်ရာ setting များကို ပြောင်းလဲပါက `azd up` ကို အသုံးပြုပါ။

```bash
azd env set ENABLE_AZURE_MONITOR_TRACING true
azd up
```

စမ်းသပ်တောင်းဆိုမှုတစ်ခု ပေးပို့ပြီးနောက် Container App ၏ application log များနှင့် Foundry ရှိ agent ၏ tracing view ကို စစ်ဆေးပါ။ တောင်းဆိုမှုနှင့် trace တို့အကြား latency၊ tool ခေါ်ယူမှုများ၊ အမှားများနှင့် ဆက်စပ်မှုကို စစ်ဆေးပါ။ Deployment အောင်မြင်ရုံဖြင့် telemetry ချိတ်ဆက်ပြီးဖြစ်သည်ဟု မယူဆပါနှင့်။

သဘောတူညီမှု၊ အချက်အလက်ဖုံးကွယ်မှု၊ ထိန်းသိမ်းထားသည့်ကာလနှင့် access control များကို အတိအလင်း ပြန်လည်သုံးသပ်ထားခြင်း မရှိပါက `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` ကို ပိတ်ထားပါ။ သာမန် application log များတွင် အန္တရာယ်မရှိသလို ထင်ရသော်လည်း trace များတွင် အရေးကြီးသော tool argument များ သို့မဟုတ် စာရွက်စာတမ်းအကြောင်းအရာများ ပါဝင်နိုင်သည်။

## 5.4 Agent အကဲဖြတ်ခြင်း

နမူနာ၏ အကဲဖြတ်မှု စတင်ရာနေရာသည် ယခု [`tests/test_evaluation.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_evaluation.py) ဖြစ်ပြီး `evals/` directory မဟုတ်ပါ။ နမူနာ၏ root မှ မှတ်တမ်းတင်ထားသော လိုအပ်ချက်များနှင့် ကိုက်ညီသော Python environment ကို အသုံးပြုပါ-

```bash
python -m pip install -r src/requirements.txt
pytest tests/test_evaluation.py -s
```

မလုပ်ဆောင်မီ [အကဲဖြတ်မှုအတွက် ကြိုတင်လိုအပ်ချက်များ](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md) ကို ပြည့်စုံအောင်လုပ်ပါ။ စမ်းသပ်မှုများသည် ရွေးချယ်ထားသော `.azure/<environment>/.env` မှ configuration ကို ဖတ်ယူသည်။ ရည်ရွယ်ထားသော environment ကို ရွေးချယ်ထားကြောင်း အတည်ပြုပါ။ အရေးကြီးသော ထည့်သွင်းချက်များမှာ-

- `AZURE_EXISTING_AIPROJECT_ENDPOINT`
- `AZURE_EXISTING_AGENT_ID`၊ လက်ရှိနမူနာက သတ်မှတ်ထားသော format ကို အသုံးပြုပါ (ပြန်လည်သုံးသပ်ထားသော ဗားရှင်းတွင် `agent_name:agent_version` ကို အသုံးပြုသည်)
- `AZURE_AI_AGENT_DEPLOYMENT_NAME`၊ judge-model deployment အဖြစ် အသုံးပြုသည်

Evaluator ရွေးချယ်မှု၊ threshold များ၊ လိုအပ်သော role များနှင့် model ကုန်ကျစရိတ်များကို နားလည်ရန် စမ်းသပ်မှုများကို စစ်ဆေးပါ။ လုပ်ဆောင်မှု ပြီးဆုံးသွားခြင်းသည် အရည်အသွေးစံနှုန်းကို အလိုအလျောက် အောင်မြင်သည်ဟု မဆိုလိုပါ။ ရမှတ်များ၊ မအောင်မြင်/အမှားဖြစ်သော စမ်းသပ်မှုများနှင့် ချိတ်ဆက်ထားသော Foundry ရလဒ်များကို စစ်ဆေးပါ။

### သီးခြား AZD အကဲဖြတ်မှု extension

အထက်ပါ Python စမ်းသပ်မှုသည် **နမူနာအတွက် သီးသန့်လုပ်ငန်းစဉ်** ဖြစ်သည်။ ရွေးချယ်နိုင်သော `azure.ai.evaluations` extension သည် ၎င်း၏ကိုယ်ပိုင် `evals/azure.eval.yaml` configuration ပါဝင်သည့် အခြားလုပ်ငန်းစဉ်တစ်ခု ဖြစ်သည်။ ၎င်းကို သီးခြားစီ ထည့်သွင်းရပြီး ယေဘုယျအသုံးပြုနိုင်သော `microsoft.foundry` 1.0 bundle တွင် မပါဝင်ပါ-

```bash
azd extension install azure.ai.evaluations
azd ai eval --help
```

Extension ကို အပြည့်အစုံပြင်ဆင်သတ်မှတ်ရန် [အကဲဖြတ်မှုလုပ်ငန်းစဉ်များနှင့် ပြောင်းရွှေ့ခြင်း](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-08-production/production-ai-practices.md) ကို ကြည့်ပါ။ agents extension beta.22 မှစ၍ ဖယ်ရှားထားသော `azd ai agent eval` command များကို မသုံးပါနှင့်။ အကဲဖြတ်မှု extension ကို ထည့်သွင်းခြင်းဖြင့် နမူနာ၏ Python စမ်းသပ်မှုများကို ပြောင်းလဲပေးခြင်း သို့မဟုတ် အကဲဖြတ်မှု configuration တစ်ခုကို အလိုအလျောက် ဖန်တီးပေးခြင်း မရှိပါ။

သီးခြား **GA hosted-agent လေ့ကျင့်ခန်း** အတွက် ဤအလုပ်ရုံ၏နမူနာမှ အပြင်ရှိ အလွတ်ဖိုလ်ဒါတစ်ခုကို အသုံးပြုပြီး [Foundry local-to-cloud လမ်းညွှန်](https://github.com/microsoft/AZD-for-beginners/blob/main/docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) ကို လိုက်နာပါ။ ၎င်းတွင် AZD 1.37.0 နှင့်အထက်၊ `microsoft.foundry` bundle၊ Python 3.13 နှင့်အထက်၊ လက်ရှိ uv တို့ကို အသုံးပြုသည်။ `azure.yaml` ကို စစ်ဆေးခြင်း၊ Agent Inspector ဖြင့် ဒေသတွင်းစမ်းသပ်ခြင်း၊ Foundry တွင် အဝေးမှ build လုပ်ရန် source ကို deploy လုပ်ခြင်း၊ ထို့နောက် `azd ai eval init --name quality` ကို ပြင်ဆင်သတ်မှတ်မီ dataset နှင့် rubric တစ်ခုကို ဖန်တီး/ပြန်လည်သုံးသပ်ခြင်းတို့ကို လုပ်ဆောင်ရမည်။ ဤနမူနာ၏ စမ်းသပ်မှုများကို အစားမထိုးပါနှင့်၊ bundle ကို ထည့်သွင်းခြင်းဖြင့် ၎င်း၏ hosting model ပြောင်းလဲသွားသည်ဟုလည်း မယူဆပါနှင့်။

## 5.5 AI red teaming နှင့် စဉ်ဆက်မပြတ် အကဲဖြတ်ခြင်း

လက်ရှိနမူနာတွင် [`tests/test_red_teaming.py`](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/tests/test_red_teaming.py) ကို ပံ့ပိုးထားသည်။ လုပ်ဆောင်မီ ၎င်း၏ ကြိုတင်လိုအပ်ချက်များကို ပြည့်စုံအောင်လုပ်ပြီး ရည်ရွယ်ထားသော target နှင့် ကုန်ကျစရိတ်များကို ပြန်လည်သုံးသပ်ပါ-

```bash
pytest tests/test_red_teaming.py -s
```

ခွင့်ပြုချက်ရထားသော စမ်းသပ် deployment နှင့် ဖန်တီးထားသော စမ်းသပ်ဒေတာကို အသုံးပြုပါ။ ဖန်တီးထားသော တိုက်ခိုက်မှုများနှင့် ရလဒ်များကို ပြန်လည်သုံးသပ်ပါ။ ဤစကင်ဖတ်မှုတစ်ခုတည်းဖြင့် application တစ်ခုသည် လုံခြုံသည် သို့မဟုတ် စည်းမျဉ်းနှင့်ကိုက်ညီသည်ဟု အတည်မပြုနိုင်ပါ။

[Observability လမ်းညွှန်](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md#continuous-evaluation) တွင် container စတင်ချိန်၌ ပြင်ဆင်သတ်မှတ်သော စဉ်ဆက်မပြတ်အကဲဖြတ်မှုအကြောင်းလည်း ဖော်ပြထားသည်။ ၎င်းသည် ဖန်တီးထားသော စမ်းသပ်အသွားအလာမဟုတ်ဘဲ အမှန်တကယ်အသုံးပြုသူ အပြန်အလှန်လုပ်ဆောင်မှုများကို အကဲဖြတ်ပြီး evaluator ပံ့ပိုးမှုသည် ဒေသအလိုက် ကွဲပြားသည်။ အပြန်အလှန်လုပ်ဆောင်မှုမရှိပါက အကဲဖြတ်မှုမှတ်တမ်းများလည်း မရှိပါ။ Deployment တိုင်းတွင် တူညီသော default များရှိသည်ဟု မယူဆဘဲ ထည့်သွင်းထားသော နမူနာဗားရှင်းနှင့် evaluator configuration ကို အတည်ပြုပါ။

Authentication သည် အကဲဖြတ်မှုနှင့် သီးခြားစီဖြစ်သည်။ နမူနာတွင် မှတ်တမ်းတင်ထားသော identity/access ပြင်ဆင်သတ်မှတ်မှုကို လိုက်နာပါ။ Public endpoint ကို ကာကွယ်ရန် အားကိုးနိုင်သည့် မှတ်တမ်းတင်ထားသော “basic auth fallback” မရှိပါ။

## 5.6 ဒီဇိုင်းလေ့ကျင့်ခန်း- လက်လီရောင်းချမှုကို စိတ်ကြိုက်ပြင်ဆင်ခြင်း

> [!WARNING]
> **ဒီဇိုင်းလေ့ကျင့်ခန်းသာဖြစ်ပြီး deployment ပြီးစီးထားခြင်း မဟုတ်ပါ**

    The workshop does not provide a complete Shopper/Loyalty multi-agent implementation. Do not claim that additional agents, models, catalogs, or policies exist until you have implemented and verified them.

အောက်ပါတို့ကို ဖြေရှင်းထားသော အစီအစဉ်တိုတစ်ခု ရေးပါ-

| ကဏ္ဍ | ဆုံးဖြတ်ချက်နှင့် စုဆောင်းရမည့် အထောက်အထား |
|------|----------------------------------|
| Agent တာဝန်များ | Agent တစ်ခုဖြင့် စတင်ပါ၊ သို့မဟုတ် Shopper နှင့် Loyalty agent များကို သီးခြားထားရန်နှင့် routing logic သုံးရန် အကြောင်းပြချက်ပေးပါ |
| ဒေတာ | ဖန်တီးထားသော catalog/rewards dataset နှင့် အပ်ဒိတ်များကို မည်သူပိုင်ဆိုင်ကြောင်း သတ်မှတ်ပါ |
| Tool များ | ပထမဦးစွာ ဖတ်ရှုရန်သာ handler များကို အကောင်အထည်ဖော်ပါ။ မည်သည့်ရေးသားမှုအတွက်မဆို authorization နှင့် validation ကို သတ်မှတ်ပါ |
| Model များ | ရရှိနိုင်သော model/ဗားရှင်း/SKU ပေါင်းစပ်မှုများကို ရွေးချယ်ပြီး quota ကို အတည်ပြုပါ။ အသုံးမပြုသော model များကို provision လုပ်ခြင်းမှ ရှောင်ကြဉ်ပါ |
| ရှာဖွေထုတ်ယူမှု | အညွှန်းတင်ခြင်း၊ embedding dimension များ၊ ကိုးကားချက်များနှင့် စာရွက်စာတမ်းအဆင့် access control များကို သတ်မှတ်ပါ |
| အကဲဖြတ်မှု | မျှော်မှန်းထားသောအဖြေ၊ ပံ့ပိုးချက်မရှိသောမေးခွန်း၊ tool အသုံးပြုမှုနှင့် ဘေးကင်းရေးဆိုင်ရာ ကိစ္စရပ်များကို တိကျသော threshold များဖြင့် ထည့်သွင်းပါ |
| လုပ်ငန်းဆောင်ရွက်မှု | Telemetry၊ latency/error ဘတ်ဂျက်၊ ကုန်ကျစရိတ်ကန့်သတ်ချက်များနှင့် ဖယ်ရှားရှင်းလင်းမှု တာဝန်ရှိသူကို သတ်မှတ်ပါ |

`custom-agents/shopper-agent-instructions.md` ကို သိမ်းဆည်းခြင်းဖြင့် နမူနာက ၎င်းကို ဖတ်ယူအသုံးပြုမည် မဟုတ်ပါ။ Agent ကို ဖန်တီး/အပ်ဒိတ်လုပ်သည့် application code ကို ရှာဖွေပြီး သင်ပြန်လည်သုံးသပ်ထားသော instruction များကို ထိုနေရာတွင် ချိတ်ဆက်ပါ။ ထို့နောက် စမ်းသပ်မီ ရရှိလာသော agent ဗားရှင်းကို အတည်ပြုပါ။ သင်အကောင်အထည်မဖော်ထားသော ဒေတာ သို့မဟုတ် tool များသို့ ဝင်ရောက်ခွင့်ကို instruction များက ခွင့်ပြုမပေးနိုင်ပါ။

တစ်ကြိမ်လျှင် ပြောင်းလဲမှုတစ်ခုစီကို အသုံးချပါ၊ သက်ရောက်မှုရှိသော အစိတ်အပိုင်းများကို ပြန်လည် deploy လုပ်ပါ၊ ထို့နောက် အခြေခံမေးခွန်းများနှင့် အကဲဖြတ်မှုများကို ပြန်လည်လုပ်ဆောင်ပါ။ နှိုင်းယှဉ်နိုင်ရန် အလုပ်လုပ်နေသော revision တစ်ခုကို ထိန်းသိမ်းထားပါ။ ဗိသုကာပုံစံအတွက် [လက်လီရောင်းချမှု blueprint](https://github.com/microsoft/AZD-for-beginners/blob/main/examples/retail-scenario.md) ကို ကြည့်ပါ။ ၎င်းသည်လည်း ပြီးပြည့်စုံသော လက်လီ application မဟုတ်ပါ။

> [!NOTE]
> **ဤလက်တွေ့ခန်းအဆုံးတွင် သင့်တွင် ရှိသင့်သည့်အရာများ**

    - [ ] A documented customization scope and cost/region checks
    - [ ] Evidence that retrieval and tracing work for your selected environment
    - [ ] Reviewed evaluation/red-teaming results, or a clear explanation of unmet prerequisites
    - [ ] A list of missing implementation work rather than a claim of automatic production readiness

[အခြေခံအဆောက်အအုံကို ဖျက်သိမ်းခြင်း](6-Teardown-Infrastructure.md) သို့ ဆက်လက်သွားပါ။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->