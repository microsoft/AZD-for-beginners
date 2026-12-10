# Azure Developer CLI ဖြင့် AI Agent များ

**အခန်း လမ်းညွှန်:**
- **📚 သင်တန်း ပင်မစာမျက်နှာ**: [စတင်လေ့လာသူများအတွက် AZD](../../README.md)
- **📖 လက်ရှိအခန်း**: အခန်း ၂ - AI ကို ဦးစားပေးသော ဖွံ့ဖြိုးတည်ဆောက်မှု
- **⬅️ ယခင်**: [Microsoft Foundry ပေါင်းစည်းမှု](microsoft-foundry-integration.md)
- **➡️ နောက်**: [AI မော်ဒယ် ဖြန့်ကျက်ခြင်း](ai-model-deployment.md)
- **🚀 အဆင့်မြင့်**: [Agent များစွာပါဝင်သော ဖြေရှင်းချက်များ](../../examples/retail-scenario.md)

---

## မိတ်ဆက်

AI agent များသည် ၎င်းတို့၏ပတ်ဝန်းကျင်ကို သိမြင်နိုင်၊ ဆုံးဖြတ်ချက်ချနိုင်ပြီး သတ်မှတ်ထားသော ရည်မှန်းချက်များ ပြည့်မီရန် လုပ်ဆောင်ချက်များ ဆောင်ရွက်နိုင်သည့် ကိုယ်ပိုင်လုပ်ဆောင်နိုင်သော ပရိုဂရမ်များဖြစ်သည်။ အချက်ပြချက်များကိုသာ တုံ့ပြန်သည့် ရိုးရှင်းသော chatbot များနှင့်မတူဘဲ agent များသည် အောက်ပါအရာများကို လုပ်ဆောင်နိုင်သည်-

- **ကိရိယာများ အသုံးပြုခြင်း** - API များကို ခေါ်ခြင်း၊ ဒေတာဘေ့စ်များတွင် ရှာဖွေခြင်း၊ ကုဒ်ကို လုပ်ဆောင်ခြင်း
- **အစီအစဉ်ချပြီး ကျိုးကြောင်းဆင်ခြင်ခြင်း** - ရှုပ်ထွေးသော လုပ်ငန်းများကို အဆင့်များအဖြစ် ခွဲခြားခြင်း
- **အခြေအနေအချက်အလက်မှ သင်ယူခြင်း** - မှတ်ဉာဏ်ကို ထိန်းသိမ်းပြီး အပြုအမူကို လိုက်လျောညီထွေ ပြောင်းလဲခြင်း
- **ပူးပေါင်းလုပ်ဆောင်ခြင်း** - အခြား agent များနှင့်အတူ လုပ်ဆောင်ခြင်း (agent များစွာပါဝင်သော စနစ်များ)

ဤလမ်းညွှန်တွင် Azure Developer CLI ကို အသုံးပြုပြီး AI agent များကို Azure တွင် ဖြန့်ကျက်နည်းကို ပြသထားသည် (azd).

စကားဝိုင်းအခြေအနေကို အသုံးပြုခြင်းသည် မော်ဒယ်ကို လေ့ကျင့်ပေးခြင်း မဟုတ်ပါ- အမြဲတမ်းမှတ်ဉာဏ်၊ ဝင်ရောက်ခွင့်ထိန်းချုပ်မှုနှင့် ဒေတာထိန်းသိမ်းမှုတို့ကို/အပလီကေးရှင်းက စီစဉ်သတ်မှတ်ထားရမည်။

> **Foundry GA အပ်ဒိတ် (2026-11-09):** ယေဘုယျရရှိနိုင်သော `microsoft.foundry` 1.0 bundle ကို `azd >= 1.37.0`ဖြင့် ထည့်သွင်းပါ။ အကဲဖြတ်မှုများကို သီးခြားထည့်သွင်းရသည်။ ရွေးချယ်နိုင်သော preview အင်္ဂါရပ်များနှင့် အောက်ပါ classic SDK အပိုင်းကို bundle ကြေညာချက်တွင် GA အဖြစ် သတ်မှတ်ထားခြင်း မရှိပါ။ ဤလမ်းညွှန်ချက်သည် တိုက်ရိုက် Azure ဖြန့်ကျက်မှုအပေါ်မဟုတ်ဘဲ [GA ကြေညာချက်](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/) နှင့် စာရွက်စာတမ်းများအပေါ် အခြေခံထားသည်။

## သင်ယူမှု ရည်မှန်းချက်များ

ဤလမ်းညွှန်ကို ပြီးဆုံးပါက သင်သည်-
- AI agent များအကြောင်းနှင့် chatbot များနှင့် မည်သို့ကွာခြားသည်ကို နားလည်မည်
- AZD ကို အသုံးပြုပြီး ကြိုတင်တည်ဆောက်ထားသော AI agent နမူနာများကို ဖြန့်ကျက်မည်
- စိတ်ကြိုက် agent များအတွက် Foundry Agents ကို စီစဉ်သတ်မှတ်မည်
- အခြေခံ agent ပုံစံများကို အကောင်အထည်ဖော်မည် (ကိရိယာအသုံးပြုမှု၊ RAG၊ agent များစွာပါဝင်မှု)
- ဖြန့်ကျက်ထားသော agent များကို စောင့်ကြည့်ပြီး အမှားရှာဖွေမည်

## သင်ယူမှု ရလဒ်များ

ပြီးဆုံးသည့်အခါ သင်သည် အောက်ပါတို့ကို လုပ်ဆောင်နိုင်မည်-
- တစ်ခုတည်းသော အမိန့်ဖြင့် AI agent အပလီကေးရှင်းများကို Azure တွင် ဖြန့်ကျက်ခြင်း
- agent ကိရိယာများနှင့် လုပ်ဆောင်နိုင်စွမ်းများကို စီစဉ်သတ်မှတ်ခြင်း
- ပြန်လည်ရယူမှုဖြင့် မြှင့်တင်ထားသော ထုတ်လုပ်မှု (RAG) ကို အကောင်အထည်ဖော်ခြင်း (RAG) ကို agent များနှင့် အသုံးပြုခြင်း
- ရှုပ်ထွေးသော လုပ်ငန်းစဉ်များအတွက် agent များစွာပါဝင်သော ဗိသုကာပုံစံများကို ရေးဆွဲခြင်း
- agent ဖြန့်ကျက်ရာတွင် ကြုံရလေ့ရှိသော ပြဿနာများကို ဖြေရှင်းခြင်း

---

## 🤖 Agent သည် Chatbot နှင့် မည်သို့ကွာခြားသနည်း။

| အင်္ဂါရပ် | Chatbot | AI Agent |
|---------|---------|----------|
| **အပြုအမူ** | အချက်ပြချက်များကို တုံ့ပြန်သည် | ကိုယ်ပိုင်ဆုံးဖြတ်၍ လုပ်ဆောင်သည် |
| **ကိရိယာများ** | အချက်အလက်ပြန်လည်ရယူခြင်း သို့မဟုတ် ကိရိယာများကို အသုံးပြုနိုင်သည် | ရည်မှန်းချက်ကို ဦးတည်သည့် လုပ်ဆောင်မှုစက်ဝန်းတွင် ကိရိယာများကို ပုံမှန်အားဖြင့် အသုံးပြုသည် |
| **မှတ်ဉာဏ်** | အပလီကေးရှင်းပေါ် မူတည်သည် | အတိအလင်း အကောင်အထည်ဖော်ထားမှသာ အမြဲတမ်းမှတ်ဉာဏ်ရှိသည် |
| **အစီအစဉ်ချခြင်း** | တစ်ကြိမ်တည်း တုံ့ပြန်မှု | အဆင့်များစွာပါဝင်သော ကျိုးကြောင်းဆင်ခြင်မှု |
| **ပူးပေါင်းဆောင်ရွက်မှု** | တစ်ခုတည်းသော အဖွဲ့အစည်း | အခြား agent များနှင့်အတူ လုပ်ဆောင်နိုင်သည် |

### ရိုးရှင်းသော ဥပမာ

- **Chatbot** = သတင်းအချက်အလက်ကောင်တာမှာ မေးခွန်းများကို ဖြေကြားပေးသော ကူညီတတ်သူတစ်ဦး
- **AI Agent** = သင့်အတွက် ဖုန်းခေါ်ပေးနိုင်၊ ချိန်းဆိုမှုများ ကြိုတင်စီစဉ်ပေးနိုင်ပြီး လုပ်ငန်းများ ပြီးမြောက်အောင် ဆောင်ရွက်ပေးနိုင်သော ကိုယ်ရေးလက်ထောက်တစ်ဦး

---

## 🚀 အမြန်စတင်ရန်- သင့်ပထမဆုံး Agent ကို ဖြန့်ကျက်ပါ

ရွေးချယ်စရာတစ်ခုကို **ဗလာဖြစ်သော အလုပ်လုပ်သည့် ဖိုင်တွဲအသစ်**. နောက်ဆုံးတွင် ပါလာသော `.` သည် ထိုနေရာတွင် စတင်ပြင်ဆင်ပေးသည်။ ဦးတည်ရာကို အတိအကျ မသတ်မှတ်ပါက လက်ရှိ AZD သည် နမူနာအမည်ဖြင့် ဖိုင်တွဲခွဲတစ်ခု ဖန်တီးနိုင်ပြီး shell ၏ လက်ရှိဖိုင်တွဲကို မပြောင်းပါ။ သီးခြားနမူနာများနှင့်/ပတ်ဝန်းကျင်များကို သီးခြားဖိုင်တွဲများတွင် ထားပါ။

အချိန်နှင့်/ကုန်ကျစရိတ် အပိုင်းအခြားများသည် ဥပမာပြသရန်သာဖြစ်ပြီး အတည်ပြုထားသော ဈေးနှုန်းမဟုတ်ပါ။ ဖြန့်ကျက်ခြင်းမပြုမီ နမူနာတစ်ခုစီ၏ လက်ရှိလိုအပ်ချက်များ၊ ဈေးနှုန်း၊ မော်ဒယ်ခွဲတမ်းနှင့် ရွေးချယ်နိုင်သော ဝန်ဆောင်မှုများကို စစ်ဆေးပါ။

### ရွေးချယ်စရာ ၁- Foundry Agents နမူနာပုံစံ (အကြံပြုထားသည်)

```bash
# Initialize the AI agents template
azd init --template get-started-with-ai-agents .

# Deploy to Azure
azd up
```

**ဖြန့်ကျက်မည့်အရာများ:** နမူနာ၏ လက်ရှိအခြေခံအဆောက်အအုံနှင့် ရွေးချယ်ထားသော ရွေးချယ်စရာများက မော်ဒယ်၊ ကိရိယာများ၊ hosting နှင့် စောင့်ကြည့်ရေးရင်းမြစ်များကို ဆုံးဖြတ်ပေးသည်။ စီမံတည်ဆောက်ခြင်းမပြုမီ ၎င်း၏ README နှင့် `infra/` ကို ပြန်လည်စစ်ဆေးပါ။ agent နမူနာပုံစံတိုင်းတွင် Search သို့မဟုတ် ဝဘ်အင်တာဖေ့စ် ပါဝင်သည်ဟု မယူဆပါနှင့်။

**အချိန်:** ~၁၅-၂၀ မိနစ်
**ကုန်ကျစရိတ်:** ~$100-150/လ (ဖွံ့ဖြိုးတည်ဆောက်မှု)

### ရွေးချယ်စရာ ၂- Prompty ဖြင့် ဖန်တီးမှုဆိုင်ရာ စာရေး Agent များ

```bash
# Initialize the Prompty-based agent template
azd init --template https://github.com/Azure-Samples/contoso-creative-writer .

# Deploy to Azure
azd up
```

**ဖြန့်ကျက်မည့်အရာများ:** FastAPI/Azure OpenAI၊ Bing Grounding နှင့် Azure AI Search ကို အသုံးပြုသည့် Prompty အခြေပြု agent များစွာပါဝင်သော စာရေးနမူနာ။ ယခင် `agent-openai-python-prompty` repository သည် ယခုနေရာသို့ လမ်းညွှန်ပြောင်းထားသည်။ ၎င်းသည် Azure Functions အတွက် အနည်းဆုံးရာသီဥတု agent နမူနာပုံစံ မဟုတ်ပါ။ hosting၊ မော်ဒယ်ခွဲတမ်းနှင့် Bing Grounding လိုအပ်ချက်များအတွက် လက်ရှိ README ကို လိုက်နာပါ။

**အချိန်:** ~၁၀-၁၅ မိနစ်
**ကုန်ကျစရိတ်:** ~$50-100/လ (ဖွံ့ဖြိုးတည်ဆောက်မှု)

### ရွေးချယ်စရာ ၃- RAG Chat Agent

```bash
# Initialize RAG chat template
azd init --template azure-search-openai-demo .

# Deploy to Azure
azd up
```

**ဖြန့်ကျက်မည့်အရာများ:**
- ✅ Microsoft Foundry Models
- ✅ နမူနာဒေတာပါ Azure AI Search
- ✅ စာရွက်စာတမ်း စီမံဆောင်ရွက်ရေး ပိုက်လိုင်း
- ✅ ကိုးကားချက်များပါသော Chat အင်တာဖေ့စ်

**အချိန်:** ~၁၅-၂၅ မိနစ်
**ကုန်ကျစရိတ်:** ~$80-150/လ (ဖွံ့ဖြိုးတည်ဆောက်မှု)

### ရွေးချယ်စရာ ၄- GA Foundry Bundle ဖြင့် Hosting လုပ်ထားသော Agent

အခြေခံ Python Agent Framework Responses API နမူနာအတွက် [အပြည့်အစုံ လမ်းညွှန်ချက်](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) ကို အသုံးပြုပါ။ ဤကုဒ်ဖြင့် ဖြန့်ကျက်သည့်နည်းလမ်းအတွက် Python 3.13+၊ လက်ရှိ uv၊ Foundry ခွင့်ပြုချက်များနှင့် ဒေသဆိုင်ရာ မော်ဒယ်ခွဲတမ်း လိုအပ်သည်။ Azure CLI အထောက်အထားများကို အသုံးပြုသည့်အခါ ဒေသတွင်း SDK ခေါ်ဆိုမှုများအတွက် သီးခြားအထောက်အထားဖြင့် အတည်ပြုပါ။

```bash
azd auth login
azd ext install microsoft.foundry
```

ဗလာဖိုင်တွဲတွင် နမူနာကို စတင်ပြင်ဆင်ပါ-

```text
azd ai agent init --template https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml --deploy-mode code --src .
```

ပရောဂျက်အသစ် သို့မဟုတ် ရှိပြီးသားပရောဂျက်ကို ရွေးချယ်ပြီး `azure.yaml`ကို ပြန်လည်စစ်ဆေးကာ `azd provision`ကို လုပ်ဆောင်ပါ။ `azd ai agent run` ကို အသုံးပြု၍ Agent Inspector ကို ဖွင့်ပြီး ထိုဖိုင်တွဲရှိ အခြား terminal တစ်ခုမှ `azd ai agent invoke --local "Explain how this agent is hosted."`ကို လုပ်ဆောင်ပါ။ ဒေသတွင်းတွင် စစ်ဆေးပြီးနောက် `azd deploy` နှင့် `azd ai agent invoke "Explain how this agent is hosted."` ကို အသုံးပြုပြီး ဖြန့်ကျက်ထားသော တုံ့ပြန်မှုကို နှိုင်းယှဉ်ပါ။ Foundry သည် တင်ထားသော source ကို အဝေးမှ တည်ဆောက်ပေးသောကြောင့် ဒေသတွင်း container တည်ဆောက်ရန် မလိုအပ်ပါ။

**အသုံးပြုရမည့်အချိန် `azd ai agent init` နှင့် `azd init --template`:**

| နည်းလမ်း | အသင့်တော်ဆုံး အသုံးပြုမှု | လုပ်ဆောင်ပုံ |
|----------|----------|------|
| `azd init --template` | အလုပ်လုပ်နေသော နမူနာအပလီကေးရှင်းမှ စတင်ခြင်း | ကုဒ်နှင့် အခြေခံအဆောက်အအုံပါသော နမူနာ repo အပြည့်အစုံကို clone လုပ်သည် |
| `azd ai agent init --template` | လက်ရှိ Foundry agent ပရောဂျက်ကို အသုံးပြုခြင်း | တစ်ခုကို အသုံးပြုပြီး `azure.yaml` ပရောဂျက်စာရွက်စာတမ်းနှင့် ၎င်း၏ သတ်မှတ်ချက်များကို အသုံးချသည် |

> **အကြံပြုချက်:** ရွေးချယ်စရာ ၁-၃ သည် အပလီကေးရှင်းပုံစံအပြည့်အစုံမှ စတင်ပြီး ရွေးချယ်စရာ ၄ သည် GA hosted-agent လုပ်ငန်းစဉ်ကို သင်ကြားပေးသည်။ စတင်ပြင်ဆင်သည့် အမိန့်နှစ်ခုစလုံးသည် ယခင် agent manifest များကို အလိုအလျောက် ပြောင်းရွှေ့ပေးခြင်း မရှိပါ။ ရှိပြီးသားပရောဂျက်တွင် agent သတ်မှတ်ချက်ကို တိုက်ရိုက်ထည့်ရန် [စတင်ပြင်ဆင်ခြင်းနှင့် ရွှေ့ပြောင်းခြင်း လမ်းညွှန်ချက်](../chapter-08-production/production-ai-practices.md#initializing-agent-projects-with-azd-ai-agent-init).

ထည့်သွင်းပါ `azure.ai.evaluations` စမ်းသပ်ဒေတာကို ထုတ်လုပ်ပြီး ပြန်လည်စစ်ဆေးရန် သီးခြား/အကဲဖြတ်မှု rubrics များကို စီစဉ်သတ်မှတ်ပြီး ၎င်းကို အသုံးပြု၍ လုပ်ဆောင်ပါ `azd ai eval`။ Optimization သည် ကိုက်ညီသော အကဲဖြတ်မှုကို ပြန်လည်အသုံးပြုနိုင်သည်။ တစ်ခုကို အတိအလင်း ဖြန့်ကျက်မလုပ်မီ ရွေးချယ်စရာများကို ပြန်လည်စစ်ဆေးပါ။ [အကဲဖြတ်မှု လုပ်ငန်းစဉ်](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) နှင့် [optimization ရွှေ့ပြောင်းမှု](../chapter-08-production/production-ai-practices.md#optimization-configuration-migration) ကို လိုက်နာပြီးမှသာ ယခင်နမူနာများကို ပြန်လည်အသုံးပြုပါ။ သန့်ရှင်းရေးလုပ်ရာတွင် ပြန်လည်အသုံးပြုထားသော Foundry ပရောဂျက်၏ ရင်းမြစ်များသည် `azd down`ပြီးနောက်တွင်လည်း ကျန်ရှိနေမည်။ အသစ်ဖန်တီးထားသော ပရောဂျက်၏ ရင်းမြစ်အုပ်စုကိုမူ ဖျက်ပစ်မည်။ [ရှင်းလင်းဖျက်သိမ်းခြင်း လမ်းညွှန်ချက်](microsoft-foundry-integration.md#7-clean-up-deliberately).

---

## 🏗️ Agent ဗိသုကာပုံစံများ

### ပုံစံ ၁- ကိရိယာများပါသော Agent တစ်ခု

အရိုးရှင်းဆုံး agent ပုံစံမှာ ကိရိယာများစွာ အသုံးပြုနိုင်သော agent တစ်ခုဖြစ်သည်။

```mermaid
graph TD
    UI[User Interface] --> Agent[AI Agent<br/>gpt-4.1]
    Agent --> Search[Search Tool]
    Agent --> Database[Database Tool]
    Agent --> API[API Tool]
```

**အသင့်တော်ဆုံး:**
- ဖောက်သည်ပံ့ပိုးရေး bot များ
- သုတေသန လက်ထောက်များ
- ဒေတာခွဲခြမ်းစိတ်ဖြာရေး agent များ

**ဆက်စပ်အပလီကေးရှင်း နမူနာ:** `azure-search-openai-demo` သည် ယေဘုယျသုံးနိုင်သော ကိရိယာအမျိုးမျိုးဖြင့် လုပ်ဆောင်သည့် agent မဟုတ်ဘဲ RAG ကို ပြသထားသည်။

### ပုံစံ ၂- RAG Agent (ပြန်လည်ရယူမှုဖြင့် မြှင့်တင်ထားသော ထုတ်လုပ်မှု)

တုံ့ပြန်မှုများ မထုတ်လုပ်မီ သက်ဆိုင်ရာစာရွက်စာတမ်းများကို ပြန်လည်ရယူသော agent။

```mermaid
graph TD
    Query[User Query] --> RAG[RAG Agent]
    RAG --> Vector[Vector Search]
    RAG --> LLM[LLM<br/>gpt-4.1]
    Vector -- Documents --> LLM
    LLM --> Response[Response with Citations]
```

**အသင့်တော်ဆုံး:**
- လုပ်ငန်းသုံး အသိပညာအခြေခံများ
- စာရွက်စာတမ်း မေးဖြေစနစ်များ
- လိုက်နာမှုနှင့် ဥပဒေဆိုင်ရာ သုတေသန

**AZD နမူနာပုံစံ:** `azure-search-openai-demo`

### ပုံစံ ၃- Agent များစွာပါဝင်သော စနစ်

ရှုပ်ထွေးသော လုပ်ငန်းများအတွက် အထူးပြု agent များစွာ အတူတကွ လုပ်ဆောင်ခြင်း။

```mermaid
graph TD
    Orchestrator[Orchestrator Agent] --> Research[Research Agent<br/>gpt-4.1]
    Orchestrator --> Writer[Writer Agent<br/>gpt-4.1-mini]
    Orchestrator --> Reviewer[Reviewer Agent<br/>gpt-4.1]
```

**အသင့်တော်ဆုံး:**
- ရှုပ်ထွေးသော အကြောင်းအရာ ဖန်တီးခြင်း
- အဆင့်များစွာပါသော လုပ်ငန်းစဉ်များ
- မတူညီသော ကျွမ်းကျင်မှုများ လိုအပ်သော လုပ်ငန်းများ

**ပိုမိုလေ့လာရန်:** [Agent များစွာ ပူးပေါင်းဆောင်ရွက်မှုပုံစံများ](../chapter-06-pre-deployment/coordination-patterns.md)

---

## ⚙️ Agent ကိရိယာများကို စီစဉ်သတ်မှတ်ခြင်း

ကိရိယာများ အသုံးပြုနိုင်သောအခါ agent များသည် ပိုမိုစွမ်းအားရှိလာသည်။ အသုံးများသော ကိရိယာများကို စီစဉ်သတ်မှတ်နည်းမှာ အောက်ပါအတိုင်းဖြစ်သည်-

### Foundry Agents တွင် ကိရိယာများကို စီစဉ်သတ်မှတ်ခြင်း

ဤ **classic Agent Service SDK အပိုင်းသည်** ကို ရည်ရွယ်ထားပြီး `azure-ai-projects==1.0.0` နှင့် `azure-ai-agents==1.1.0` ကို အသုံးပြုသည် `azure-identity`။ ၎င်းသည် ပိုမိုသစ်လွင်သော versioned-agent/Responses API မဟုတ်သလို လက်ရှိ Foundry နမူနာအချို့တွင် အသုံးပြုသော `azure.ai.agents` AZD extension (သည်လည်း မတူညီသော package ဖြစ်သည်)။ API မျိုးဆက်များကို ရောနှောမသုံးပါနှင့်။ `PROJECT_ENDPOINT` ကို classic Foundry ပရောဂျက် endpoint အဖြစ် သတ်မှတ်ပြီး `MODEL_DEPLOYMENT_NAME` ကို ပံ့ပိုးထားသော ရှိပြီးသား မော်ဒယ်ဖြန့်ကျက်မှုတစ်ခုအဖြစ် သတ်မှတ်ပါ။ `az login` ဖြင့် ဒေသတွင်းတွင် အထောက်အထားစစ်ဆေးပြီး လိုအပ်သော ပရောဂျက်ခွင့်ပြုချက်များကို ပေးပါ။

```python
# agent_config.py
import os
from azure.ai.projects import AIProjectClient
from azure.ai.agents.models import FunctionTool
from azure.identity import DefaultAzureCredential

def search_knowledge_base(query: str) -> str:
    """Search the demonstration knowledge base.

    :param query: Search text.
    :return: Matching demonstration information.
    """
    # Local fixture only, not a production search implementation.
    return "Demo policy: returns are accepted within 30 days."

project_client = AIProjectClient(
    endpoint=os.environ["PROJECT_ENDPOINT"],
    credential=DefaultAzureCredential(),
)
search_tool = FunctionTool(functions={search_knowledge_base})
project_client.agents.enable_auto_function_calls(search_tool)
agent = project_client.agents.create_agent(
    model=os.environ["MODEL_DEPLOYMENT_NAME"],
    name="Support Agent",
    instructions="Use search_knowledge_base for policy questions. Label results as demo data.",
    tools=search_tool.definitions,
)
```

လုပ်ဆောင်ချက် schema ကို မှတ်ပုံတင်ခြင်းသည် Python ကို ဝန်ဆောင်မှုပေါ်တွင် လုပ်ဆောင်ပေးခြင်း မဟုတ်ပါ။ ဤ SDK တွင် `enable_auto_function_calls` နှင့် `agents.runs.create_and_process(...)` သည် သင့် client process ထဲရှိ မှတ်ပုံတင်ထားသော callback များကို လုပ်ဆောင်ပေးသည်။ [ထုတ်ဝေထားသော SDK နမူနာ](https://github.com/Azure/azure-sdk-for-python/blob/azure-ai-agents_1.1.0/sdk/ai/azure-ai-agents/samples/agents_tools/sample_agents_auto_function_call.py)ကို ကြည့်ပါ။ ပြီးသွားသည့်အခါ client ကို ပိတ်ပြီး နမူနာ agent များနှင့်/thread များကို ဖျက်ပါ။

### ပတ်ဝန်းကျင်ကို စီစဉ်သတ်မှတ်ခြင်း

အောက်ပါအမည်များသည် **ဥပမာပြထားသော စိတ်ကြိုက်နမူနာပုံစံ input များသာဖြစ်ပြီး**, AZD တွင် ပါဝင်ပြီးသား switch များ မဟုတ်ပါ။ တန်ဖိုးတစ်ခုစီကို `infra/main.parameters.json`၊ အခြေခံအဆောက်အအုံနှင့် အပလီကေးရှင်းကုဒ်တို့မှတစ်ဆင့် ဦးစွာ ချိတ်ဆက်သတ်မှတ်ပါ။ `azd env set` တစ်ခုတည်းဖြင့် agent ၏ ကိရိယာများ သို့မဟုတ် ညွှန်ကြားချက်များကို မပြောင်းလဲနိုင်ပါ။

```bash
# Set up agent-specific environment variables
azd env set AZURE_OPENAI_MODEL "gpt-4.1"
azd env set AGENT_INSTRUCTIONS "You are a helpful assistant..."
azd env set ENABLE_CODE_INTERPRETER "true"
azd env set ENABLE_FILE_SEARCH "true"

# Apply wired infrastructure and application changes
azd up
```

---

## 📊 Agent များကို စောင့်ကြည့်ခြင်း

### Application Insights ပေါင်းစည်းမှု

သင်ရွေးချယ်ထားသော နမူနာပုံစံက Application Insights ကို ဖြည့်ဆည်းပေးပြီး instrumentation ကို စီစဉ်သတ်မှတ်ထားပါက-

```bash
# Open monitoring dashboard
azd monitor --overview

# Open the Application Insights logs view (not a streaming log tail)
azd monitor --logs

# View live metrics
azd monitor --live
```

### ခြေရာခံရမည့် အဓိကတိုင်းတာချက်များ

| တိုင်းတာချက် | ဖော်ပြချက် | ရည်မှန်းချက် |
|--------|-------------|--------|
| တုံ့ပြန်ချိန် ကြာမြင့်မှု | တုံ့ပြန်မှု ထုတ်လုပ်ရန် ကြာချိန် | < ၅ စက္ကန့် |
| Token အသုံးပြုမှု | တောင်းဆိုမှုတစ်ခုလျှင် token အရေအတွက် | ကုန်ကျစရိတ်အတွက် စောင့်ကြည့်ပါ |
| ကိရိယာခေါ်ဆိုမှု အောင်မြင်နှုန်း | အောင်မြင်သော ကိရိယာလုပ်ဆောင်မှု ရာခိုင်နှုန်း | > 95% |
| အမှားနှုန်း | မအောင်မြင်သော agent တောင်းဆိုမှုများ | < 1% |
| အသုံးပြုသူ ကျေနပ်မှု | တုံ့ပြန်အကဲဖြတ်ချက် ရမှတ်များ | > 4.0/5.0 |

### Agent များအတွက် စိတ်ကြိုက် မှတ်တမ်းတင်ခြင်း

```python
import os
from azure.monitor.opentelemetry import configure_azure_monitor
from opentelemetry import trace

# Configure Azure Monitor with OpenTelemetry
configure_azure_monitor(
    connection_string=os.environ["APPLICATIONINSIGHTS_CONNECTION_STRING"]
)

tracer = trace.get_tracer(__name__)

def log_agent_interaction(user_query, agent_response, tools_used, latency_ms):
    with tracer.start_as_current_span("agent_interaction") as span:
        span.set_attributes({
            "query_length": len(user_query),  # Do not log raw prompts or personal data
            "response_length": len(agent_response),
            "tools_used": tools_used,
            "latency_ms": latency_ms
        })
```

> **မှတ်ချက်:** လိုအပ်သော package ကို ထည့်သွင်းပါ- `pip install azure-monitor-opentelemetry`။ ၎င်းတွင် OpenTelemetry မှီခိုမှုများ ပါဝင်သည်။ import namespace ဖြစ်သောကြောင့် အမည်တူ package တစ်ခုကို ထည့်သွင်းရန် လိုအပ်သည်ဟု မဆိုလိုပါ `opentelemetry`.

---

## 💰 ကုန်ကျစရိတ်ဆိုင်ရာ ထည့်သွင်းစဉ်းစားချက်များ

### ပုံစံအလိုက် ခန့်မှန်း လစဉ်ကုန်ကျစရိတ်များ

ဤကိန်းဂဏန်းများသည် စီမံကိန်းရေးဆွဲရန်အတွက် ဥပမာပြထားသော အပိုင်းအခြားများသာဖြစ်ပြီး ဈေးနှုန်းကမ်းလှမ်းချက် သို့မဟုတ် အသုံးစရိတ်ကန့်သတ်ချက် မဟုတ်ပါ။ ဒေသ၊ မော်ဒယ် token များ၊ Search/တွက်ချက်မှု SKU များ၊ ကိရိယာ session များ၊ သိုလှောင်မှုနှင့် အသွားအလာတို့ကြောင့် ကုန်ကျစရိတ် ပိုများနိုင်သည်။ ဖြန့်ကျက်မီ နမူနာ၏ ကုန်ကျစရိတ်လမ်းညွှန်ချက်နှင့် Azure ဈေးနှုန်းကို စစ်ဆေးပါ `azd up`.

| ပုံစံ | ဖွံ့ဖြိုးရေး ပတ်ဝန်းကျင် | ထုတ်လုပ်ရေး |
|---------|-----------------|------------|
| Agent တစ်ခု | $50-100 | $200-500 |
| RAG Agent | $80-150 | $300-800 |
| Agent များစွာ (Agent ၂-၃ ခု) | $150-300 | $500-1,500 |
| လုပ်ငန်းသုံး Agent များစွာ | $300-500 | $1,500-5,000+ |

### ကုန်ကျစရိတ် လျှော့ချရန် အကြံပြုချက်များ

1. **ရိုးရှင်းသော လုပ်ငန်းများအတွက် gpt-4.1-mini ကို အသုံးပြုပါ** (သင့်နမူနာပုံစံက ဤ input ကို အသုံးပြုမှသာ)
   ```bash
   azd env set AZURE_OPENAI_MODEL "gpt-4.1-mini"
   ```

2. **ဘေးကင်းပြီး ထပ်ခါတလဲလဲ မေးမြန်းမှုများအတွက် အကန့်အသတ်ရှိသော caching ကို အကောင်အထည်ဖော်ပါ.** cache key တွင် tenant/အသုံးပြုသူခွင့်ပြုချက်၊ မော်ဒယ်ဖြန့်ကျက်မှု၊ ညွှန်ကြားချက်များနှင့် ပြန်လည်ရယူမှုဗားရှင်းတို့ကို ထည့်သွင်းပြီး သက်တမ်းကုန်ချိန် သတ်မှတ်ပါ။ query တစ်ခုတည်းကိုသာ အခြေခံသော process တစ်ခုလုံးသုံး cache မှတစ်ဆင့် သီးသန့်စကားဝိုင်း တုံ့ပြန်မှုများကို မမျှဝေပါနှင့်။ SDK agent object တွင် ယေဘုယျသုံးနိုင်သော `agent.run()` method မရှိပါ။

3. **လုပ်ဆောင်မှုတစ်ခုစီအတွက် token ကန့်သတ်ချက် သတ်မှတ်ပါ**
   ```python
   # Set max_completion_tokens when running the agent, not during creation
   run = project_client.agents.runs.create_and_process(
       thread_id=thread.id,
       agent_id=agent.id,
       max_completion_tokens=1000  # Budget across the run; may finish as incomplete
   )
   ```

4. **အသုံးမပြုချိန်တွင် သတ်မှတ်ချက်နှင့်ကိုက်ညီသော Container Apps များကို သုညအထိ ချဲ့လျှော့ပါ**
   ```bash
   # Custom-template input: must map to template.scale.minReplicas
   azd env set MIN_REPLICAS "0"
   ```
   အခြေခံအဆောက်အအုံ ပြောင်းလဲမှုကို `azd provision` သို့မဟုတ် `azd up`ဖြင့် အသုံးချပါ။ သုညအထိ ချဲ့လျှော့ရန် သင့်လျော်သော trigger လိုအပ်ပြီး Search၊ သိုလှောင်မှု သို့မဟုတ် မော်ဒယ်/ကိရိယာ ကုန်ကျစရိတ်များကို ရပ်တန့်ပေးမည် မဟုတ်ပါ။

---

## 🔧 Agent ပြဿနာများကို ဖြေရှင်းခြင်း

### အဖြစ်များသော ပြဿနာများနှင့် ဖြေရှင်းနည်းများ

<details>
<summary><strong>❌ ကိရိယာခေါ်ဆိုမှုများကို Agent က မတုံ့ပြန်ပါ</strong></summary>

```bash
# Inspect the application deployment (not the agent's registered tools)
azd show

# Verify OpenAI deployment
az cognitiveservices account deployment list \
  --name $AZURE_OPENAI_NAME \
  --resource-group $RG_NAME

# Check agent logs
azd monitor --logs
```

**အဖြစ်များသော အကြောင်းရင်းများ:**
- ကိရိယာလုပ်ဆောင်ချက်၏ signature မကိုက်ညီခြင်း
- လိုအပ်သော ခွင့်ပြုချက်များ မရှိခြင်း
- API endpoint ကို ဝင်ရောက်မရခြင်း
</details>

<details>
<summary><strong>❌ Agent တုံ့ပြန်မှု ကြာချိန် မြင့်မားခြင်း</strong></summary>

```bash
# Check Application Insights for bottlenecks
azd monitor --live

# Consider using a faster model
azd env set AZURE_OPENAI_MODEL "gpt-4.1-mini"
azd up
```

**ပိုမိုကောင်းမွန်အောင် ပြုလုပ်ရန် အကြံပြုချက်များ:**
- streaming တုံ့ပြန်မှုများကို အသုံးပြုပါ
- တုံ့ပြန်မှု caching ကို အကောင်အထည်ဖော်ပါ
- အခြေအနေအချက်အလက် ဝင်းဒိုးအရွယ်အစားကို လျှော့ချပါ
</details>

<details>
<summary><strong>❌ Agent က မှားယွင်းသော သို့မဟုတ် စိတ်ကူးယဉ်ထားသော အချက်အလက်များကို ပြန်ပေးခြင်း</strong></summary>

```python
# Improve with better system prompts
instructions = """
You are a helpful assistant. IMPORTANT:
- Only answer based on provided context
- If you don't know, say "I don't know"
- Always cite your sources
- Never make up information
"""

# Use these instructions in the agent definition.
# For classic file search, first upload/index documents in a vector store,
# then use FileSearchTool(vector_store_ids=[...]) and pass both its
# .definitions and .resources when creating the agent.
```
ညွှန်ကြားချက်များနှင့် ပြန်လည်ရယူမှုက အန္တရာယ်ကို လျှော့ချနိုင်သော်လည်း အချက်အလက်မှန်ကန်သော အဖြေများကို အာမမခံပါ။ အခြေခံအချက်အလက်ပါသော မေးခွန်းများနှင့် သက်ဆိုင်ရာနယ်ပယ်ပြင်ပ မေးခွန်းများကို သိရှိပြီးသား အဖြေများနှင့် နှိုင်းယှဉ်အကဲဖြတ်ပါ။
</details>

<details>
<summary><strong>❌ Token ကန့်သတ်ချက် ကျော်လွန်ကြောင်း အမှားများ</strong></summary>

```python
# Implement context window management
def truncate_context(messages, max_tokens=8000, model="gpt-4.1"):
    """Approximate content-only budget for objects with .content strings."""
    import tiktoken
    encoding = tiktoken.encoding_for_model(model)
    total_tokens = 0
    truncated = []
    
    for msg in reversed(messages):
        msg_tokens = len(encoding.encode(msg.content))
        if total_tokens + msg_tokens > max_tokens:
            break
        truncated.insert(0, msg)
        total_tokens += msg_tokens
    
    return truncated
```
ဤ helper သည် အခန်းကဏ္ဍ/ကိရိယာ schema များ၊ စနစ်ညွှန်ကြားချက်များ၊ ပုံ token များနှင့် protocol အပိုဝန်ကို ထည့်မတွက်ပါ။ ၎င်းတို့နှင့် completion အတွက် နေရာချန်ထားပါ။ ကိရိယာခေါ်ဆိုမှု/ရလဒ်အတွဲများကို မခွဲပါနှင့်၊ လိုအပ်သော စနစ်ညွှန်ကြားချက်များကိုလည်း မပယ်ဖျက်ပါနှင့်။ `tiktoken` ကို သီးခြားထည့်သွင်းပါ။ ၎င်းသည် ယေဘုယျသုံးနိုင်သော context window စစ်ဆေးကိရိယာ မဟုတ်ပါ။
</details>

---

## 🎓 လက်တွေ့လေ့ကျင့်ခန်းများ

### လေ့ကျင့်ခန်း ၁- အခြေခံ Agent တစ်ခုကို ဖြန့်ကျက်ပါ (မိနစ် ၂၀)

**ရည်မှန်းချက်:** AZD ကို အသုံးပြုပြီး သင့်ပထမဆုံး AI agent ကို ဖြန့်ကျက်ပါ

```bash
# Step 1: Initialize template
azd init --template get-started-with-ai-agents .

# Step 2: Login to Azure
azd auth login
# If you work across tenants, add --tenant-id <tenant-id>

# Step 3: Deploy
azd up

# Step 4: Test the agent
# Expected output after deployment:
#   Deployment Complete!
#   Endpoint: https://<app-name>.<region>.azurecontainerapps.io
# Open the URL shown in the output and try asking a question

# Step 5: View monitoring
azd monitor --overview

# Step 6: Review the listed resources and confirm cleanup
azd down
```

**အောင်မြင်မှု စံနှုန်းများ:**
- [ ] Agent သည် မေးခွန်းများကို ဖြေကြားနိုင်သည်
- [ ] `azd monitor` မှတစ်ဆင့် စောင့်ကြည့်ရေး dashboard ကို ဝင်ရောက်ကြည့်ရှုနိုင်သည်
- [ ] အရင်းအမြစ်များကို အောင်မြင်စွာ ရှင်းလင်းဖယ်ရှားပြီးဖြစ်သည်

### လေ့ကျင့်ခန်း 2: စိတ်ကြိုက် Tool တစ်ခု ထည့်သွင်းခြင်း (မိနစ် 30)

**ရည်မှန်းချက်:** စိတ်ကြိုက် tool တစ်ခုဖြင့် agent ကို တိုးချဲ့ရန်

**စတင်ရန်:** မတူညီသော SDK မျိုးဆက်ကို အသုံးပြုထားသည့် မည်သည့် template ကိုမဆို အသုံးမပြုဘဲ [Tool Configuration](#tool-configuration-in-foundry-agents) မှ classic SDK client ကို အသုံးပြုပါ။

1. ဤ deterministic fixture ကို `agent_config.py` တွင် ထည့်ပါ:
   ```python
   def get_weather(location: str) -> str:
       """Return demonstration weather, not live conditions.

       :param location: City name.
       :return: A clearly labelled fixture.
       """
       print(f"TOOL_CALLED: {location}")
       return f"Demo weather in {location}: Sunny, 72°F (fixture, not live)"
   ```
2. Search-tool မှတ်ပုံတင်ခြင်းနှင့် ဖန်တီးခြင်း block ကို အောက်ပါအတိုင်း အစားထိုးပါ:
   ```python
   weather_tool = FunctionTool(functions={get_weather})
   project_client.agents.enable_auto_function_calls(weather_tool)
   agent = project_client.agents.create_agent(
       model=os.environ["MODEL_DEPLOYMENT_NAME"],
       name="Weather Agent",
       instructions="Call get_weather for weather questions; explain that it returns demo data.",
       tools=weather_tool.definitions,
   )
   thread = project_client.agents.threads.create()
   try:
       project_client.agents.messages.create(
           thread_id=thread.id, role="user", content="Use get_weather for Seattle."
       )
       run = project_client.agents.runs.create_and_process(
           thread_id=thread.id, agent_id=agent.id
       )
       if run.status != "completed":
           raise RuntimeError(f"Run status: {run.status}; error: {run.last_error}")
       for message in project_client.agents.messages.list(thread_id=thread.id):
           for text in message.text_messages:
               print(text.text.value)
   finally:
       project_client.agents.threads.delete(thread.id)
       project_client.agents.delete_agent(agent.id)
       project_client.close()
   ```
3. စက်တွင်းတွင် လုပ်ဆောင်ပါ (၎င်းသည် ရှိပြီးသား Azure project ကို ခေါ်ယူပြီး မော်ဒယ်အသုံးပြုခ ကုန်ကျစေသည်):
   ```bash
   python agent_config.py
   # Expected: TOOL_CALLED: Seattle, then a completed answer labelled demo data.
   ```

**အောင်မြင်မှု စံနှုန်းများ:**
- [ ] Agent သည် ရာသီဥတုနှင့် သက်ဆိုင်သော မေးမြန်းချက်များကို မှတ်မိသည်
- [ ] Tool ကို မှန်ကန်စွာ ခေါ်ယူသည်
- [ ] အဖြေတွင် ရာသီဥတု အချက်အလက်များ ပါဝင်သည်

### လေ့ကျင့်ခန်း 3: RAG Agent တစ်ခု တည်ဆောက်ခြင်း (မိနစ် 45)

**ရည်မှန်းချက်:** သင့်စာရွက်စာတမ်းများမှ မေးခွန်းများကို ဖြေကြားသည့် agent တစ်ခု ဖန်တီးရန်

```bash
# Step 1: Deploy RAG template
azd init --template azure-search-openai-demo .
azd up

# Step 2: Upload your documents
# For the sample's local ingestion path, place supported files in data/.
# Run from the sample root after following its Python environment setup:
./scripts/prepdocs.sh
# Windows PowerShell equivalent: .\\scripts\\prepdocs.ps1

# Step 3: Test with domain-specific questions
# Open the web app URL from the azd up output
# Ask questions about your uploaded documents
# Responses should include citation references like [doc.pdf]
```

**အောင်မြင်မှု စံနှုန်းများ:**
- [ ] Agent သည် တင်ထားသော စာရွက်စာတမ်းများမှ အဖြေများကို ပေးသည်
- [ ] အဖြေများတွင် ကိုးကားချက်များ ပါဝင်သည်
- [ ] သတ်မှတ်ထားသည့် နယ်ပယ်ပြင်ပ စမ်းသပ်မေးခွန်းများကို အထောက်အထားမရှိသော အဆိုများ မပါဝင်ဘဲ ကိုင်တွယ်ဖြေရှင်းသည် (အနာဂတ်မေးခွန်းတိုင်းအတွက် အာမခံချက်မဟုတ်ပါ)

`USE_CLOUD_INGESTION=true` ဖြစ်ပါက နမူနာ၏ cloud ingestion/upload လုပ်ငန်းစဉ်ကို အသုံးပြုပါ။ local wrapper သည် ingestion ကို ရည်ရွယ်ချက်ရှိရှိ ကျော်သွားပါသည်။ စမ်းသပ်ပြီးနောက် RAG ပတ်ဝန်းကျင်တွင် `azd down` ကို လုပ်ဆောင်ပြီး ဖျက်ပစ်မည့် အရင်းအမြစ်များကို ပြန်လည်စစ်ဆေးပါ။

---

## 📚 နောက်တစ်ဆင့်များ

AI agent များအကြောင်း နားလည်ပြီးသည့်အခါ အောက်ပါအဆင့်မြင့်ခေါင်းစဉ်များကို လေ့လာပါ:

| ခေါင်းစဉ် | ဖော်ပြချက် | လင့်ခ် |
|-------|-------------|------|
| **Multi-Agent စနစ်များ** | အတူပူးပေါင်းလုပ်ဆောင်သည့် agent များစွာပါဝင်သော စနစ်များ တည်ဆောက်ရန် | [လက်လီ Multi-Agent ဥပမာ](../../examples/retail-scenario.md) |
| **ညှိနှိုင်းမှုပုံစံများ** | စီမံညွှန်ကြားမှုနှင့် ဆက်သွယ်ရေးပုံစံများကို လေ့လာရန် | [ညှိနှိုင်းမှုပုံစံများ](../chapter-06-pre-deployment/coordination-patterns.md) |
| **ထုတ်လုပ်မှုပတ်ဝန်းကျင်တွင် ဖြန့်ချိခြင်း** | လုပ်ငန်းသုံးအတွက် အသင့်ဖြစ်သော agent ဖြန့်ချိမှု | [ထုတ်လုပ်မှုပတ်ဝန်းကျင် AI လုပ်ထုံးလုပ်နည်းများ](../chapter-08-production/production-ai-practices.md) |
| **Agent အကဲဖြတ်ခြင်း** | agent ၏ စွမ်းဆောင်ရည်ကို စမ်းသပ်ပြီး အကဲဖြတ်ရန် | [AI ပြဿနာဖြေရှင်းခြင်း](../chapter-07-troubleshooting/ai-troubleshooting.md) |
| **AI Workshop Lab** | လက်တွေ့လုပ်ဆောင်ရန်: သင့် AI ဖြေရှင်းချက်ကို AZD အသင့်ဖြစ်အောင် ပြုလုပ်ပါ | [AI Workshop Lab](ai-workshop-lab.md) |

---

## 📖 ထပ်ဆောင်းရင်းမြစ်များ

### တရားဝင်စာရွက်စာတမ်းများ
- [Microsoft Foundry Agent Service](https://learn.microsoft.com/azure/ai-services/agents/)
- [Microsoft Foundry Agent Service အမြန်စတင်လမ်းညွှန်](https://learn.microsoft.com/azure/ai-services/agents/quickstart)
- [Semantic Kernel Agent Framework](https://learn.microsoft.com/semantic-kernel/)

### Agent များအတွက် AZD Template များ
- [AI Agent များကို စတင်အသုံးပြုခြင်း](https://github.com/Azure-Samples/get-started-with-ai-agents)
- [Prompty ဖြင့် ဖန်တီးမှုဆိုင်ရာ စာရေးသားခြင်း Agent များ](https://github.com/Azure-Samples/contoso-creative-writer)
- [Azure Search OpenAI သရုပ်ပြမှု](https://github.com/Azure-Samples/azure-search-openai-demo)

### အသိုင်းအဝိုင်းရင်းမြစ်များ
- [Awesome AZD - Agent Template များ](https://azure.github.io/awesome-azd/?tags=ai-agents)
- [Azure AI Discord](https://discord.gg/microsoft-azure)
- [Microsoft Foundry Discord](https://discord.gg/nTYy5BXMWG)

### သင့် Editor အတွက် Agent ကျွမ်းကျင်မှုများ
- [**Microsoft Azure Agent Skills**](https://skills.sh/microsoft/github-copilot-for-azure) - GitHub Copilot၊ Cursor သို့မဟုတ် ပံ့ပိုးထားသော မည်သည့် agent တွင်မဆို Azure ဖွံ့ဖြိုးတိုးတက်ရေးအတွက် ပြန်လည်အသုံးပြုနိုင်သော AI agent ကျွမ်းကျင်မှုများကို ထည့်သွင်းပါ။ [Azure AI](https://skills.sh/microsoft/github-copilot-for-azure/azure-ai)၊ [Microsoft Foundry](https://skills.sh/microsoft/github-copilot-for-azure/microsoft-foundry)၊ [ဖြန့်ချိခြင်း](https://skills.sh/microsoft/github-copilot-for-azure/azure-deploy) နှင့် [ရောဂါရှာဖွေခြင်း](https://skills.sh/microsoft/github-copilot-for-azure/azure-diagnostics) အတွက် ကျွမ်းကျင်မှုများ ပါဝင်သည်:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

**လမ်းညွှန်**
- **ယခင်သင်ခန်းစာ**: [Microsoft Foundry ပေါင်းစည်းခြင်း](microsoft-foundry-integration.md)
- **နောက်သင်ခန်းစာ**: [AI မော်ဒယ် ဖြန့်ချိခြင်း](ai-model-deployment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->