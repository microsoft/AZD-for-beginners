# ၄။ Template တစ်ခုကို ပြင်ဆင်သတ်မှတ်ခြင်း

> [!TIP]
> **ဤမော်ဂျူးအဆုံးတွင် သင်လုပ်ဆောင်နိုင်မည့်အရာများ:**

    - [ ] Explain the purpose and structure of `azure.yaml`
    - [ ] Distinguish application services, infrastructure parameters, and lifecycle hooks
    - [ ] Configure the selected environment using inputs supported by the template
    - [ ] **Lab 4:** Review a configuration change before provisioning it

---

## ၁။ အမှန်တကယ်အသုံးပြုမည့် template မှ စတင်ပါ

ဖွင့်ပါ [`azure.yaml` Get Started with AI Agents ထဲရှိ](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/azure.yaml) သင်စတင်ပြင်ဆင်ထားသော repository ထဲတွင်။ မူရင်း template သည် ဤ workshop နှင့် သီးခြားစီ ပြောင်းလဲနိုင်သည်။ အောက်ပါ **ကောက်နုတ်ချက်** ကို ၂၀၂၆ ခုနှစ် နိုဝင်ဘာ ၄ ရက်တွင် စစ်ဆေးထားသည်။ ၎င်းသည် ဖိုင်အပြည့်အစုံကို အစားထိုးခြင်းမဟုတ်ပါ။

```yaml
# yaml-language-server: $schema=https://raw.githubusercontent.com/Azure/azure-dev/main/schemas/v1.0/azure.yaml.json
name: azd-get-started-with-ai-agents
metadata:
  template: azd-get-started-with-ai-agents@2.5.0
requiredVersions:
  azd: ">=1.14.0"
services:
  api_and_frontend:
    project: ./src
    language: py
    host: containerapp
    docker:
      image: api_and_frontend
      remoteBuild: true
```

- `name` AZD project ကို သတ်မှတ်ပေးပြီး `metadata.template` template ဗားရှင်းကို မှတ်တမ်းတင်ထားသည်။
- `requiredVersions.azd` သည် template ၏ အနည်းဆုံးလိုအပ်ချက်သာဖြစ်ပြီး CLI အဟောင်းကို ဆက်သုံးရန် အကြံပြုချက်မဟုတ်ပါ။ လက်ရှိပံ့ပိုးပေးထားသော AZD ဗားရှင်းကို အသုံးပြုပါ။
- `services` သည် application deployment target များကို သတ်မှတ်ပေးသည်။ ဤ template သည် ၎င်း၏ Python API နှင့် frontend ကို Container Apps service တစ်ခုတည်းအဖြစ် deploy လုပ်သည်။
- `project` သည် `azure.yaml`.
- `remoteBuild` သည် remote container build တစ်ခုကို တောင်းဆိုသည်။ သင့် identity တွင် လိုအပ်သော Azure ခွင့်ပြုချက်များ ရှိနေရန် လိုအပ်ဆဲဖြစ်သည်။

Template ၏ Bicep ဖိုင်များသည် `infra/`၊ `services` စာရင်းတစ်ခုတည်းမဟုတ်ဘဲ Microsoft Foundry၊ model deployment များ၊ storage နှင့် ရွေးချယ်နိုင်သော AI Search ကဲ့သို့သော အရင်းအမြစ်များကိုလည်း ကြေညာထားသည်။

## ၂။ Lifecycle hook များကို နားလည်ပါ

စစ်ဆေးပါ `hooks` အပိုင်းနှင့် ၎င်းက ရည်ညွှန်းထားသော script များကို template မလုပ်ဆောင်မီ စစ်ဆေးပါ။ စစ်ဆေးထားသော ဗားရှင်းတွင် အောက်ပါတို့ ပါဝင်သည်-

| Hook | ရည်ရွယ်ချက် | အရေးကြီးသော လုပ်ဆောင်ပုံ |
|------|---------|--------------------|
| `preup` | deployment workflow မလုပ်ဆောင်မီ template environment ထည့်သွင်းချက်များကို အတည်ပြုသည် `up` လုပ်ငန်းစဉ် | Platform အလိုက် shell script များသည် အမှားဖြစ်ပါက workflow ကို ရပ်တန့်နိုင်သည် |
| `postdeploy` | application deployment ပြီးနောက် template အတွက် သီးသန့် setup ကို လုပ်ဆောင်သည် | စစ်ဆေးပါ `continueOnError` နှင့် script ၏ output ကို ကြည့်ပါ။ deployment အောင်မြင်ခြင်းက setup လုပ်ငန်းအားလုံး အောင်မြင်ခဲ့ကြောင်း သက်သေမပြပါ |

ဤဗားရှင်းတွင် **မ** ပါဝင်သော ယခင်ကရှိခဲ့သည့် `postprovision` / `write_env` hook ကို အစောပိုင်း workshop အကြောင်းအရာတွင် ပြထားသည်။ မရှိတော့သော script များကို ရည်ညွှန်းသည့် hook reference များကို မကူးယူပါနှင့်။

Hook key များသည် lifecycle event များကို ရွေးချယ်ပြီး `posix` နှင့် `windows` တို့သည် platform အလိုက် implementation များကို ရွေးချယ်သည်။ `shell`, `run`, `interactive`၊ နှင့် `continueOnError` တို့က လုပ်ဆောင်မှုကို ထိန်းချုပ်သည်။ ၎င်းတို့သည် သင့်ခွင့်ပြုချက်များဖြင့် လုပ်ဆောင်နိုင်သော script များဖြစ်သောကြောင့် application code ကို စစ်ဆေးသကဲ့သို့ စစ်ဆေးပါ။

Lifecycle အပြည့်အစုံအတွက် [AZD hooks စာရွက်စာတမ်း](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility) ကို ကြည့်ပါ။

## ၃။ Environment ထည့်သွင်းချက်များကို infrastructure အထိ လိုက်လံစစ်ဆေးပါ

စတင်ပြင်ဆင်ထားသော sample repository မှ အောက်ပါ command များကို လုပ်ဆောင်ပါ-

```bash
azd env list
azd env get-value AZURE_ENV_NAME
azd env get-value AZURE_LOCATION
```

စစ်ဆေးပါ `infra/main.parameters.json` template က အမှန်တကယ် အသုံးပြုသည့် environment variable များကို သိရှိရန်။ `azd env set` ကို သတ်မှတ်ခြင်းသည် Azure resource တစ်ခုကို အလိုအလျောက် ပြောင်းလဲစေမည်မဟုတ်ပါ။

စစ်ဆေးထားသော မူလတန်ဖိုးများတွင် အောက်ပါတို့ ပါဝင်သည်-

| ထည့်သွင်းချက် | မူလတန်ဖိုး / ရည်ရွယ်ချက် |
|-------|-------------------|
| `AZURE_AI_AGENT_MODEL_NAME` | `gpt-5-mini` |
| `AZURE_AI_AGENT_MODEL_VERSION` | `2025-08-07` |
| `AZURE_AI_AGENT_DEPLOYMENT_SKU` | `GlobalStandard` |
| `AZURE_AI_AGENT_DEPLOYMENT_CAPACITY` | `80`; quota ယူနစ်များသည် model နှင့် deployment အမျိုးအစားအပေါ် မူတည်သည် |
| `AZURE_AI_EMBED_MODEL_NAME` | `text-embedding-3-small` |
| `AZURE_AI_EMBED_DIMENSIONS` | `1536` |
| `USE_APPLICATION_INSIGHTS` | `true` |
| `USE_AZURE_AI_SEARCH_SERVICE` | `false` |
| `ENABLE_AZURE_MONITOR_TRACING` | `false` |
| `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` | `false`; data ကိုင်တွယ်ပုံကို မစစ်ဆေးရသေးပါက ပိတ်ထားပါ |

ဤတန်ဖိုးများသည် sample အတွက် သီးသန့်ဖြစ်ပြီး AZD ၏ ကမ္ဘာလုံးဆိုင်ရာ setting များမဟုတ်ပါ။ [model နှင့် region ပံ့ပိုးမှုဆိုင်ရာ စာရွက်စာတမ်း](https://learn.microsoft.com/azure/ai-services/agents/concepts/model-region-support) နှင့် model၊ SKU၊ capacity သို့မဟုတ် location မရွေးချယ်မီ သင့် subscription ၏ quota ကို စစ်ဆေးပါ။ capacity ယူနစ်တိုင်းကို တစ်မိနစ်လျှင် token ၁,၀၀၀ ဟု မယူဆပါနှင့်။

အခြား chat model တစ်ခုကို ရွေးရန် ၎င်းနှင့် ကိုက်ညီသော **name၊ version၊ format၊ SKU နှင့် capacity တို့ကို အတူတကွ**, လိုက်နာ၍ [sample ၏ စိတ်ကြိုက်ပြင်ဆင်မှုလမ်းညွှန်](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deploy_customization.md)အတိုင်း ပြောင်းလဲပါ။ name တစ်ခုတည်းကို ပြောင်းခြင်းဖြင့် ကိုက်ညီမှုမရှိသော version သို့မဟုတ် deployment အမျိုးအစား ကျန်ရှိနေနိုင်သည်။

## ၄။ လက်တွေ့လုပ်ဆောင်ရန်- ရွေးချယ်နိုင်သော search နှင့် tracing ကို ဖွင့်ပါ

> [!WARNING]
> **ဤ setting များကြောင့် အခကြေးငွေကောက်ခံသည့် အရင်းအမြစ်များ ထပ်တိုးလာနိုင်သည်**

    Check the planned resources and current Azure prices first. Provisioning preview is not a cost estimator. Enabling search does not create your custom document index or ingest a product catalog automatically.

```bash
azd env set USE_AZURE_AI_SEARCH_SERVICE true
azd env set USE_APPLICATION_INSIGHTS true
azd env set ENABLE_AZURE_MONITOR_TRACING true

# Inspect the infrastructure changes and any configured preview hooks
azd provision --preview

# Apply the resource changes and deploy the application
azd up
```

Infrastructure ပြောင်းလဲမှုများအတွက် provisioning လုပ်ရန် လိုအပ်သည်။ `azd deploy` တစ်ခုတည်းဖြင့် application service များကိုသာ deploy လုပ်နိုင်သည်။ Search indexing နှင့် ပံ့ပိုးထားသော retrieval ရွေးချယ်စရာများအတွက် [AI Search လမ်းညွှန်](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/ai_search.md)ကို လိုက်နာပါ။ စောင့်ကြည့်လေ့လာမှုအတွက် [observability လမ်းညွှန်](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md).

prompt/နှင့် response အကြောင်းအရာများကို မှတ်တမ်းတင်ခြင်းကို လိုအပ်သော သဘောတူညီချက်၊ ဝင်ရောက်ခွင့်ထိန်းချုပ်မှုများ၊ သိမ်းဆည်းမှုမူဝါဒနှင့် အချက်အလက်ဖုံးကွယ်မှုတို့ မရှိဘဲ တကယ့်ဖောက်သည်ဒေတာအတွက် မဖွင့်ပါနှင့်။

## ၅။ ရှိပြီးသားအရင်းအမြစ်များနှင့်/CD

ရှိပြီးသား Foundry project တစ်ခုကို ပြန်လည်အသုံးပြုရန် sample ၏ [ရှိပြီးသားအရင်းအမြစ်များအတွက် ညွှန်ကြားချက်များ](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deploy_customization.md#use-existing-resources)ကို လိုက်နာပါ။ `AZURE_EXISTING_AIPROJECT_RESOURCE_ID` သည် deployment လုပ်ဆောင်ပုံကို ပြောင်းလဲပေးသည်။ ထိုအခြေအနေတွင် template သည် သင့်အတွက် Application Insights သို့မဟုတ် AI Search ကို ဖန်တီးပေးမည်မဟုတ်ပါ။ မှီခိုမှုများ၊ role assignment များနှင့် model deployment များကို သီးခြားစီ အတည်ပြုပါ။

ဤ `pipeline.variables` အပိုင်းသည် ထုတ်လုပ်ထားသော pipeline သို့ ပေးပို့မည့် တန်ဖိုးများကို ထိန်းချုပ်သည်။ ၎င်းသည် secret များသိမ်းဆည်းရာနေရာမဟုတ်သလို Azure အရင်းအမြစ်များကိုလည်း ဖန်တီးပေးခြင်းမရှိပါ။ App တွင် managed identity နှင့် CI အတွက် OIDC ကို ဦးစားပေးအသုံးပြုပါ/CD။ AZD environment ဖိုင်များသည် plaintext ဖြစ်ပြီး commit မလုပ်သင့်ပါ။

AZD သည် ယုံကြည်စိတ်ချရပြီး စက်တွင်းတွင် ပြင်ဆင်ထားသော dotenv ဖိုင်ကို တင်သွင်းနိုင်သည်-

```bash
azd env set --file .env
```

တင်သွင်းမီ ထိုဖိုင်ကို စစ်ဆေးပါ။ လျှို့ဝှက်ချက်များပါဝင်သည့် environment ဖိုင်များကို မျှဝေသုံးစွဲသော terminal များ သို့မဟုတ် CI log များတွင် မဖော်ပြပါနှင့်။

## ၆။ နားလည်မှုကို စစ်ဆေးပါ

- မည်သည့် `azure.yaml` service က application ကို deploy လုပ်သနည်း။
- သင်ပြောင်းလဲခဲ့သော တန်ဖိုးတစ်ခုစီကို မည်သည့် infrastructure parameter က အသုံးပြုသနည်း။
- မည်သည့်ပြောင်းလဲမှုများအတွက် deployment သာမက provisioning ပါ လိုအပ်သနည်း။
- ရွေးချယ်ထားသော region နှင့် subscription က model နှင့် quota ကို ပံ့ပိုးပေးသလား။
- setup hook အားလုံး အောင်မြင်ခဲ့သလား၊ deploy လုပ်ထားသော application ၏ လုပ်ဆောင်ပုံကို သင်အတည်ပြုနိုင်သလား။

ဆက်လက်၍ [Template တစ်ခုကို စိတ်ကြိုက်ပြင်ဆင်ရန်](5-Customize-AI-Template.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->