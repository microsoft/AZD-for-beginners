# လက်လီရောင်းချမှု Multi-Agent အခြေခံအဆောက်အအုံ မူဘောင်

**အဆင့်မြင့်ဗိသုကာ နမူနာ — အလုပ်လုပ်သော multi-agent အက်ပ်လီကေးရှင်း မဟုတ်ပါ.**

[သင်တန်းပင်မစာမျက်နှာ](../../README.md) ·
[အခန်း ၅](../../docs/chapter-05-multi-agent/README.md) ·
[ဗိသုကာ ပုံစံကြမ်း](../retail-scenario.md)

## ဤအရာက ဘာတွေကို တပ်ဆင်ပေးသလဲ

ဤလမ်းညွှန်တွင် ARM template၊ parameters နှင့် Bash deployment script တို့ ပါဝင်သည်။
မရှိပါ၊ **မရှိပါ `azure.yaml` သို့မဟုတ် လက်လီအရောင်းအက်ပ်လီကေးရှင်း၏ source code**.

| ရင်းမြစ် | တပ်ဆင်ပြီးနောက် လက်တွေ့အခြေအနေ |
|---|---|
| ပင်မ Azure OpenAI အကောင့် | `chat` အသုံးပြု၍ တပ်ဆင်ခြင်း `gpt-6.1-sol` ဗားရှင်း `2026-09-29`, `GlobalStandard` |
| ဒုတိယ OpenAI အကောင့် (ရွေးချယ်နိုင်သည်) | `inventory` တပ်ဆင်မှု၊ မော်ဒယ် `gpt-5.4-mini` ဗားရှင်း `2026-03-17`, `GlobalStandard` |
| Embeddings အကောင့် (ရွေးချယ်နိုင်သည်) | `embedding` တပ်ဆင်မှု၊ `text-embedding-3-small` ဗားရှင်း `1`, `GlobalStandard`; indexing pipeline မရှိပါ |
| အကဲဖြတ်သူ OpenAI အကောင့် | `grader` တပ်ဆင်မှု၊ မော်ဒယ် `gpt-6.1-sol` ဗားရှင်း `2026-09-29`, `GlobalStandard`; အကဲဖြတ်စနစ် မရှိပါ |
| AI Search | ဗလာဝန်ဆောင်မှု၊ index သို့မဟုတ် စာရွက်စာတမ်းများ မရှိပါ |
| သိုလှောင်မှု | ဗလာ `documents` နှင့် `uploads` blob ကွန်တိန်နာများ |
| Cosmos DB | Serverless အကောင့်၊ `chathistory` ဒေတာဘေ့စ်၊ `conversations` ကွန်တိန်နာကို အောက်ပါအတိုင်း partition ခွဲထားသည် `/userId`၊ item များ၏ TTL ၃၀ ရက် |
| Container Apps | Router နှင့် frontend နှစ်ခုလုံးသည် `mcr.microsoft.com/azuredocs/containerapps-helloworld:latest` port 80 တွင် အလုပ်လုပ်သည် |
| Key Vault (ရွေးချယ်နိုင်သည်) | RBAC ဖွင့်ထားသော်လည်း ဗလာဖြစ်သော vault၊ **လျှို့ဝှက်အချက်အလက်များ သို့မဟုတ် role assignments မရှိပါ** |
| Application Insights / Log Analytics (ရွေးချယ်နိုင်သည်) | ရင်းမြစ်များနှင့် ပတ်ဝန်းကျင် log စုဆောင်းမှု၊ စိတ်ကြိုက် app instrumentation၊ alerts သို့မဟုတ် dashboards မရှိပါ |
| Document Intelligence | S0 အကောင့်၊ စာရွက်စာတမ်းလုပ်ဆောင်မှု လုပ်ငန်းစဉ် မရှိပါ |

Legacy Bing Search v7 ကို ၂၀၂၅ ဩဂုတ် ၁၁ ရက်တွင် ရပ်ဆိုင်းခဲ့ပြီး၊ ၎င်းကို **တပ်ဆင်မပေးပါ**.
အစားထိုး ဝဘ်အခြေပြု အချက်အလက်ချိတ်ဆက်မှုကို အကောင်အထည်ဖော်ထားခြင်း မရှိပါ။

**မပါဝင်ပါ:** ဖောက်သည်/inventory agent များ၊ router `/chat` API၊ frontend chat UI၊
search schema သို့မဟုတ် ingestion script များ၊ Azure Container Registry၊ private endpoint များ၊
managed identity များ၊ RBAC assignment များ၊ အလိုအလျောက် failover၊ Front Door၊ red-team
စကင်နာ၊ အကဲဖြတ် CLI၊ အထောက်အထားစစ်ဆေးမှု၊ သို့မဟုတ် CI/CD။

ARM အောင်မြင်ကြောင်း မက်ဆေ့ချ်သည် ရင်းမြစ်များ တပ်ဆင်ပြီးကြောင်းသာ အတည်ပြုသည်။ ၎င်းသည်
အက်ပ်လီကေးရှင်း လုပ်ဆောင်နိုင်မှု၊ လုံခြုံရေး၊ ရရှိနိုင်မှု သို့မဟုတ် ထုတ်လုပ်ရေးအသုံးပြုရန် အဆင်သင့်ဖြစ်မှုကို အာမမခံပါ။

## လိုအပ်ချက်များနှင့် ကုန်ကျစရိတ်များ

- Bash (Git Bash/Windows ပေါ်ရှိ WSL) နှင့်
  [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli).
- Python **3.11+**, အဖြစ် ရရှိနိုင်သည် `python3`၊ မော်ဒယ် lifecycle ကို ဖတ်ရှုစစ်ဆေးရန်/SKU/quota
  ကြိုတင်စစ်ဆေးမှုအတွက် ဖြစ်သည်။ Python ၏ standard library များကိုသာ အသုံးပြုသည်။
- ဖော်ပြထားသော ရင်းမြစ်အားလုံးကို ဖန်တီးခွင့်ရှိသော subscription တစ်ခု။
- ရရှိနိုင်မှုကို စစ်ဆေးပါ **မော်ဒယ်တစ်ခုစီ၏/ဗားရှင်း/ရွေးချယ်ထားသော ဒေသတစ်ခုစီရှိ SKU** နှင့်
  သင့် subscription အတွက် quota ကို စစ်ဆေးပါ။ မူလတန်ဖိုးများသည် နမူနာများသာဖြစ်ပြီး အာမခံချက်မရှိပါ။
  ကြည့်ရှုပါ [မော်ဒယ်ရရှိနိုင်မှု](https://learn.microsoft.com/azure/ai-services/openai/concepts/models).
- စမ်းသပ်ပြီးနောက် ဖျက်ပစ်နိုင်မည့် သီးခြား resource group တစ်ခုကို ရွေးချယ်ပါ။

```bash
az version
az login
az account show --query "{subscription:id,name:name}" -o table
az cognitiveservices usage list --location eastus2 -o table
```

မူလဒေသများ: ပင်မ `eastus2`၊ ဒုတိယ `westus3`၊ embeddings `francecentral`;
မသတ်မှတ်ထားပါက grader ကို မူလဒေသတွင်သာ တပ်ဆင်သည်။ `graderLocation` ကို သတ်မှတ်ထားသည်။
`--no-multi-region` ဒုတိယနှင့် embeddings အကောင့်များကို ကျော်သွားသည်၊ သို့သော်
grader အကောင့်ကို မကျော်ပါ။

Search ဝန်ဆောင်မှုကို ဗလာဖြစ်နေချိန်တွင်ပင် တပ်ဆင်ထားသရွေ့ ကောက်ခံသည်။ Container ၏ အနည်းဆုံး replica များ၊
storage redundancy၊ Cosmos DB request/သိုလှောင်မှု၊ မော်ဒယ် token များ၊ Document Intelligence
ခေါ်ဆိုမှုများနှင့် log ထည့်သွင်းမှု/သိုလှောင်မှုတို့ကြောင့် ကုန်ကျစရိတ် တိုးလာနိုင်သည်။ **သတ်မှတ်ထားပြီး အတည်ပြုထားသော
လစဉ်စုစုပေါင်း ကုန်ကျစရိတ် မရှိပါ။**. တိကျသော SKU များကို ခန့်မှန်းရန်
[Azure pricing calculator](https://azure.microsoft.com/pricing/calculator/) ကို အသုံးပြုပြီး
တပ်ဆင်မီ ဘတ်ဂျက်တစ်ခု သတ်မှတ်ပါ။

### တပ်ဆင်မှု မုဒ်များ

ဤဆက်တင်များသည် ရင်းမြစ်အရွယ်အစားများသာဖြစ်ပြီး၊ **ထုတ်လုပ်ရေး သို့မဟုတ် SLA အသိအမှတ်ပြုချက်များ မဟုတ်ပါ**:

| မုဒ် | Chat / mini / embedding / grader capacity unit များ | Router replica များ | Frontend replica များ | Search tier | သိုလှောင်မှု |
|---|---|---|---|---|---|
| အနည်းဆုံး | 10 / 10 / 20 / 5 | 0–3 | 1–2 | basic၊ replica ၁ ခု | Standard_LRS |
| standard | 20 / 15 / 30 / 15 | 1–3 | 1–2 | standard၊ replica ၁ ခု | Standard_ZRS |
| premium | 40 / 30 / 60 / 30 | 1–10 | 1–5 | standard2၊ replica ၂ ခု | Standard_GRS |

မော်ဒယ်၏ capacity unit များသည် မော်ဒယ်/SKU အလိုက် သတ်မှတ်ထားခြင်းဖြစ်သည်၊ ၎င်းတို့ကို စုစုပေါင်းပေါင်း၍ အားလုံးအတွက် TPM
အာမခံချက်ဟု မယူဆပါနှင့်။ Premium သည် zone-redundant Container Apps ကို မဖွင့်ပေးပါ၊ ၎င်းအတွက်
ထပ်ဆောင်း networking ဒီဇိုင်း လိုအပ်သည်။ Basic Search သည် vector search ကို
ဝန်ဆောင်မှုကန့်သတ်ချက်များနှင့်အညီ ပံ့ပိုးသည်၊ vector များနှင့် မူလအားဖြင့် မကိုက်ညီခြင်း မဟုတ်ပါ။

`GlobalStandard` လုပ်ဆောင်မှုသည် အကောင့်၏ ဒေသအတွင်းတွင်သာ ကန့်သတ်ထားခြင်း မဟုတ်ပါ။ သင့်တွင်
ဒေတာတည်နေရာဆိုင်ရာ လိုအပ်ချက်များရှိပါက ပံ့ပိုးထားသော ဒေသဆိုင်ရာ/data-zone SKU ကို ရွေးချယ်ပြီး အသုံးမပြုမီ
deployment နှင့် ၎င်းနှင့်ကိုက်ညီသော ကြိုတင်စစ်ဆေးမှုများကို နှစ်ခုလုံး ပြင်ဆင်ပါ။

## 🚀 အမြန်တပ်ဆင်ခြင်း

အရင်ဆုံး `azuredeploy.json` နှင့် `azuredeploy.parameters.json` ကို ပြန်လည်သုံးသပ်ပါ။ အောက်ပါ command များသည်
အောက်တွင် ဖော်ပြထားသည့်အတိုင်း **ငွေကောက်ခံနိုင်သော Azure ရင်းမြစ်များကို ဖန်တီးမည်ဖြစ်ပြီး၊**; ၎င်းတို့သည် offline စစ်ဆေးမှုများ မဟုတ်ပါ။

repository ၏ ပင်မလမ်းညွှန်မှ:

```bash
cd examples/retail-multiagent-arm-template
bash deploy.sh --help
bash deploy.sh -g retail-learning-rg -m minimal --no-multi-region
```

Script သည် ၎င်း၏ကိုယ်ပိုင်လမ်းညွှန်နှင့် ဆက်စပ်သော path များကို အသုံးပြုပြီး၊ login/ကိရိယာများ/နှင့် argument များကို စစ်ဆေးကာ၊
ဒေသ၏ အထွေထွေရရှိနိုင်မှုစာရင်းတွင် မပါဝင်သော မော်ဒယ်များကို ပယ်ချသည်။/SKU ကို စစ်ဆေးပြီး
ရရှိနိုင်သော quota နှင့် စုစုပေါင်းမော်ဒယ် capacity ကို နှိုင်းယှဉ်စစ်ဆေးကာ၊ မရှိလျှင် resource group ကို ဖန်တီးသည်၊
deployment ကို အတည်ပြု၊ တပ်ဆင်ပြီး
လျှို့ဝှက်မဟုတ်သော output များကို ပြသသည်။ `jq`၊ ဒေတာထည့်သွင်းခြင်း၊ လျှို့ဝှက်အချက်အလက် ရယူခြင်း၊ သို့မဟုတ်
တပ်ဆင်ပြီးနောက် အက်ပ်လီကေးရှင်း ပြင်ဆင်မှုတို့ကို မလိုအပ်သလို လုပ်ဆောင်ခြင်းလည်း မရှိပါ။

အသုံးပြုပါ `--subscription "$SUBSCRIPTION_ID"` မျှဝေသုံး Azure CLI မူလဆက်တင်များကို မပြောင်းလဲဘဲ subscription တစ်ခုကို ရွေးချယ်ရန်။
ဖတ်ရှုရန်သာ မော်ဒယ်စစ်ဆေးမှု လုပ်ဆောင်ရန်
`python3 validate_models.py --location eastus2 --mode minimal --no-multi-region`.
၎င်း၏ offline regression စစ်ဆေးမှုများကို လုပ်ဆောင်ရန်
`python3 -m unittest discover -s . -p "test_*.py"`.

Script ၏ မူလ command-line တန်ဖိုးများသည် သက်ဆိုင်ရာ တန်ဖိုးများကို အစားထိုးမည်။
parameters ဖိုင်တွင်။ ဒုတိယကဲ့သို့ ဆက်တင်များကို ပြင်ဆင်ရန်/တတိယ
ဒေသများ၊ မိမိစိတ်ကြိုက် parameter များကို အလိုအလျောက်သတ်မှတ်လိုပါက CLI ဖြင့် တိုက်ရိုက် deployment လုပ်ပါ:

```bash
az group create --name retail-learning-rg --location eastus2
az deployment group create \
  --resource-group retail-learning-rg \
  --name retail-learning \
  --template-file azuredeploy.json \
  --parameters azuredeploy.parameters.json \
  --parameters projectName=retail environmentName=dev \
    deploymentMode=minimal enableMultiRegion=false
```

တပ်ဆင်မှုသည် ၁၅–၄၅ မိနစ် သို့မဟုတ် ထို့ထက်ပိုကြာနိုင်ပြီး ဒေသဆိုင်ရာ quota သို့မဟုတ်
မော်ဒယ် lifecycle ကန့်သတ်ချက်များကြောင့် မအောင်မြင်နိုင်သည်။ မစဉ်းစားဘဲ ထပ်မကြိုးစားပါနှင့်၊ မအောင်မြင်သော operation ကို အရင်စစ်ဆေးပါ။

## ပြင်ဆင်မှု ရွေးချယ်စရာများ

| Parameter | Template ၏ မူလတန်ဖိုး | အဓိပ္ပာယ် |
|---|---|---|
| `projectName` | လိုအပ်သည် (`retail` parameters ဖိုင်တွင်) | စာလုံးအသေး ၃–၁၀ လုံး/ဂဏန်းများ |
| `location` | Resource group တည်နေရာ | ပင်မဒေသ (`eastus2` parameters ဖိုင်တွင်) |
| `secondaryLocation` | `westus3` | Mini မော်ဒယ်အကောင့် ဒေသ |
| `tertiaryLocation` | `francecentral` | Embeddings အကောင့် ဒေသ |
| `graderLocation` | ပင်မဒေသ | သီးခြား grader အကောင့် ဒေသ |
| `environmentName` | `dev` | `dev`, `staging`၊ သို့မဟုတ် `prod`; အမည်သာဖြစ်ပြီး လုံခြုံရေးတင်းကျပ်မှု ဖွင့်ပိတ်ခလုတ် မဟုတ်ပါ |
| `deploymentMode` | `standard` | SKU/capacity ရွေးချယ်မှု |
| `enableMultiRegion` | `true` | ဒုတိယနှင့် embeddings အကောင့်များ ထည့်ရန် |
| `enableMonitoring` | `true` | Insights ထည့်ရန်/workspace နှင့် ပတ်ဝန်းကျင် log စုဆောင်းမှု |
| `enableSecurity` | `true` | RBAC ဖွင့်ထားသော ဗလာ vault ကိုသာ ဖန်တီးရန် |

အဓိပ္ပာယ်လွဲစေနိုင်သော `openAiApiVersion` parameter ကို ဖယ်ရှားခဲ့သည်။ data-plane API ဗားရှင်းသည်
ARM resource ဗားရှင်းများ သို့မဟုတ် မော်ဒယ်ဗားရှင်းများကို ထိန်းချုပ်ခြင်း မရှိပါ။ မော်ဒယ်အမည်/နှင့် ဗားရှင်းအတွဲများကို
တွင် ဖော်ပြထားသည် `variables.modelDeployments`; deployment SKU နှင့်အတူ တွဲဖက်စစ်ဆေးပါ။

## တပ်ဆင်မှုကို အတည်ပြုပါ

Script ၏ output မှ deployment အမည်ကို အသုံးပြုပါ၊ သို့မဟုတ် `az deployment group list`.
အထက်တွင် တိုက်ရိုက် deployment လုပ်ပါ:

```bash
RG=retail-learning-rg
DEPLOYMENT=retail-learning
az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.provisioningState -o tsv
az deployment operation group list -g "$RG" -n "$DEPLOYMENT" -o table
az resource list -g "$RG" -o table
```

မျှော်လင့်ရမည့်အရာ: deployment အခြေအနေ `Succeeded`. မအောင်မြင်ပါက operation error
အသေးစိတ်ကို စစ်ဆေးပါ။ Resource စာရင်း output တစ်ခုတည်းဖြင့် တပ်ဆင်မှုအခြေအနေကို ယုံကြည်စိတ်ချစွာ မစစ်ဆေးနိုင်ပါ။

နေရာယူထားသော **root ကို**, မရှိသော agent endpoint အစား စမ်းသပ်ပါ:

```bash
ROUTER_URL=$(az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.outputs.routerUrl.value -o tsv)
curl --fail-with-body "$ROUTER_URL"
```

မျှော်လင့်ရမည့်အရာ: HTTP 200 hello-world စာမျက်နှာ၊ **chat တုံ့ပြန်မှု မဟုတ်ပါ**. HTTP error ဖြစ်ခြင်းသည်
အောင်မြင်သော အတည်ပြုစစ်ဆေးမှုဟု မဆိုနိုင်ပါ။

မော်ဒယ် deployment လေးခုလုံးကို စမ်းသပ်ရန် **synthetic input များသာ အသုံးပြု၍** (ငွေကောက်ခံနိုင်သော),
password မလိုသည့် smoke checker ကို အသုံးပြုပါ။ သင့် login ဝင်ထားသော identity တွင် inference
အတွက် **Cognitive Services OpenAI User**, ကဲ့သို့သော role ရှိရမည်၊ ၎င်းကို အကောင့်အသစ်များ သို့မဟုတ်
၎င်းတို့အတွက် သီးခြားသတ်မှတ်ထားသော group တွင် scope သတ်မှတ်ထားရမည်။ Management-plane ခွင့်ပြုချက်တစ်ခုတည်းဖြင့် မော်ဒယ်
inference အသုံးပြုခွင့် မရပါ။ Template သည် ထို role ကို သင့်အတွက် သတ်မှတ်ပေးမည် မဟုတ်ပါ။

```bash
python3 verify_inference.py \
  --subscription "$SUBSCRIPTION_ID" \
  --resource-group "$RG"
```

ဤနမူနာလမ်းညွှန်မှ အောက်ပါတို့ပြီးနောက် လုပ်ဆောင်ပါ **ဒေသစုံ** deployment ကို။
ဒေသတစ်ခုတည်း အမြန်စတင်မှုသည် inventory နှင့် embeddings ကို ရည်ရွယ်ချက်ရှိရှိ ကျော်သွားသဖြင့်၊
deployment လေးခုလုံး စစ်ဆေးမှုကို အောင်မြင်နိုင်မည် မဟုတ်ပါ။ သတ်မှတ်ပါ `SUBSCRIPTION_ID` နှင့် `RG` ကို သီးသန့်စီ၊
၎င်းတို့၏ တန်ဖိုးများ သို့မဟုတ် deployment output ကို commit မလုပ်ပါနှင့်။

မျှော်လင့်ရမည့်အရာ: chat/inventory/နှင့် grader စစ်ဆေးမှုများ ပြီးဆုံးပြီး token အသုံးပြုမှုသည် သုညထက်များခြင်း၊
၁,၅၃၆ dimension ရှိသော finite၊ သုညမဟုတ်သည့် embedding vector နှစ်ခု။ Inventory စစ်ဆေးမှုသည်
လုပ်ကြံဖန်တီးထားသော ထုတ်ကုန်တစ်ခုကို အသုံးပြုပြီး ၎င်း၏ SKU ကို အတည်ပြုသည်။ Checker သည် သက်တမ်းတို Entra
token များကို memory ထဲတွင် အသုံးပြုကာ API key များကို မရယူ၊ redirect များကို ငြင်းပယ်ပြီး
endpoint၊ resource identifier၊ မော်ဒယ်စာသား သို့မဟုတ် embedding တန်ဖိုးများကို မထုတ်ပြပါ။

Response request များတွင် `store: false`ကို သတ်မှတ်ထားသည်၊ သို့သော် ၎င်းက Azure ၏ သက်ဆိုင်ရာ
ဝန်ဆောင်မှု logging သို့မဟုတ် အလွဲသုံးစားမှုစောင့်ကြည့်ရေး မူဝါဒများကို မပိတ်ပါ။ Azure သည် synthetic စမ်းသပ်မှု
တောင်းဆိုချက်များကို လက်ခံရရှိပြီး `GlobalStandard` လုပ်ဆောင်မှုသည် အကောင့်ဒေသပြင်ပတွင် ဖြစ်ပေါ်နိုင်သည်။
Reasoning token များသည် output ကန့်သတ်ချက်ထဲတွင် ပါဝင်သည်။ မပြည့်စုံသော တုံ့ပြန်မှုသည်
မအောင်မြင်သော စစ်ဆေးမှုဖြစ်ပြီး HTTP သာအခြေခံသည့် အောင်မြင်သော စမ်းသပ်မှု မဟုတ်ပါ။ ဤအရာများသည် deployment smoke test များသာဖြစ်ပြီး၊
အကောင်အထည်ဖော်ထားသော agent၊ inventory ပေါင်းစည်းမှု၊ retrieval pipeline၊
သို့မဟုတ် ဒေသဖြတ်ကျော် failover ရှိကြောင်း သက်သေမပြပါ။

## 🔧 တပ်ဆင်ပြီးနောက်: နောက်တစ်ဆင့်များ

ဤသည်မှာ **ဖွံ့ဖြိုးတိုးတက်ရေး backlog**, သာဖြစ်ပြီး ပြီးပြည့်စုံသော လေ့ကျင့်ခန်း မဟုတ်ပါ:

1. အထောက်အထားစစ်ဆေးမှုပါသော ဖောက်သည်/inventory agent များနှင့် router contract ကို အကောင်အထည်ဖော်ပါ။
2. frontend ကို အကောင်အထည်ဖော်ပြီး ၎င်း၏ configuration ကို အတည်ပြုပါ။
3. သင့်/embedding မော်ဒယ်နှင့် ကိုက်ညီသည့် dimension
   profile ပါသော search index တစ်ခု ဖန်တီးပြီး ဖြည့်သွင်းကာ၊ စာရွက်စာတမ်းအမှားများနှင့် အပ်ဒိတ်များကို ကိုင်တွယ်ပါ။
4. registry တစ်ခု ဖန်တီးပြီး image-pull identity/ခွင့်ပြုချက်များကို ပြင်ဆင်ပါ။
5. အမှန်တကယ် image များကို build လုပ်ပြီး push လုပ်ပါ။ စမ်းသပ်မီ Container App ingress port များနှင့် probe များကို
   ထို image များနှင့် ကိုက်ညီအောင် ပြောင်းပါ။ ဤနေရာရှိ port 80 သည် နေရာယူထားသော အရာများအတွက် ဖြစ်သည်။
6. လျှို့ဝှက်အချက်အလက် သို့မဟုတ် managed identity နှင့် သတ်မှတ်ထားသော data-plane role များကို ပြင်ဆင်ပါ။ မရှိသော လျှို့ဝှက်အချက်အလက်အမည်များကို
   ရည်ညွှန်းမထားပါနှင့်။ ဤ template သည် အက်ပ်လီကေးရှင်းလျှို့ဝှက်အချက်အလက်များကို မဖန်တီးပါ။
7. အက်ပ်လီကေးရှင်းများကို instrumentation လုပ်ပါ၊ alert များကို ပြင်ဆင်ပါ၊ ပြန်လည်/ပြုပြင်နိုင်မှုကို စမ်းသပ်ပြီး၊
   ကိုယ်စားပြု ground truth နှင့် လူသားပြန်လည်သုံးသပ်မှုတို့ဖြင့် ရလဒ်များကို အကဲဖြတ်ပါ။

ဒီဇိုင်းဆိုင်ရာ ကန့်သတ်ချက်များအတွက် [ဗိသုကာ ပုံစံကြမ်း](../retail-scenario.md) ကို ကြည့်ပါ။

## ပြဿနာဖြေရှင်းခြင်းနှင့် လုံခြုံရေးဆိုင်ရာ ကန့်သတ်ချက်များ

- **မော်ဒယ် မရရှိနိုင်ခြင်း:** မော်ဒယ်/ဗားရှင်း/SKU နှင့် ဒေသတို့ကို အတူတကွ အပ်ဒိတ်လုပ်ပါ။ Script သည်
  lifecycle၊ SKU သို့မဟုတ် quota ကို အတည်မပြုနိုင်ပါက ရင်းမြစ်များ မဖန်တီးမီ ရပ်တန့်သည်။
  တိုက်ရိုက် `az deployment` command များသည် Script ၏ မော်ဒယ်ကြိုတင်စစ်ဆေးမှုကို ကျော်သွားသည်။
- **Search ဒေသဆိုင်ရာ capacity:** `InsufficientResourcesAvailable` ဖြစ်ပွားနိုင်သည်
  ARM အတည်ပြုမှု အောင်မြင်ပြီးနောက်တွင်ပင်။ မအောင်မြင်သော deployment operation ကို စစ်ဆေးပါ။ မော်ဒယ်
  quota စစ်ဆေးမှုများသည် Search capacity ကို ကြိုတင်ယူထားခြင်း မရှိပါ။ အတည်ပြုထားသော ပံ့ပိုးသည့် ဒေသကို အသုံးပြုပါ
  သို့မဟုတ် capacity ပြောင်းလဲပြီးမှသာ ထပ်မံကြိုးစားကာ၊ တစ်စိတ်တစ်ပိုင်း ဖန်တီးထားသော စမ်းသပ်ရင်းမြစ်များကို ဖယ်ရှားပါ။
- **စောင့်ကြည့်ခြင်း ပိတ်ထားသည်:** ပတ်ဝန်းကျင် log ပို့မည့်နေရာသည် `none`ဖြစ်ပြီး၊
  မမှန်ကန်သော ဗလာ Log Analytics configuration မဟုတ်ပါ။
- **နေရာယူထားသော အရာများသာ:** `/chat`၊ agent အကဲဖြတ်မှုနှင့် ဖိုင်ထည့်သွင်းမှုတို့ မရှိပါ။
- **ကွန်ရက်/identity:** public endpoint များနှင့် local authentication ကို ဖွင့်ထားသည်။
  Key Vault RBAC ကို ဖွင့်ထားရုံဖြင့် role assignment သို့မဟုတ် identity များကို ဖန်တီးပေးခြင်း မရှိပါ။
- **ထုတ်လုပ်ရေးအသုံးပြုမှုအတွက်:** အထောက်အထားစစ်ဆေးမှု၊ သတ်မှတ်ထားသော identity၊ လျှို့ဝှက်အချက်အလက် စီမံခန့်ခွဲမှု၊
  သင့်လျော်သည့်နေရာတွင် private networking၊ ရရှိနိုင်မှုဒီဇိုင်းနှင့် လုပ်ငန်းဆောင်ရွက်မှု စမ်းသပ်မှုများကို ထည့်သွင်းပါ။
  ဒေသစုံ မော်ဒယ်အကောင့်များရှိရုံဖြင့် failover မဖြစ်နိုင်ပါ။

## ရှင်းလင်းဖျက်သိမ်းခြင်း

ဤနေရာတွင် AZD project မရှိပါ။ `azd down` သည် ရှင်းလင်းဖျက်သိမ်းရန် command မဟုတ်ပါ။
အုပ်စုတွင် သင့်လေ့လာရေးရင်းမြစ်များသာ ပါဝင်ကြောင်း စစ်ဆေးပြီးနောက်:

```bash
az group delete --name retail-learning-rg --yes
az group exists --name retail-learning-rg
```

ဖျက်ခြင်းပြီးဆုံးသည့်အခါ မျှော်လင့်ရမည့်အရာ: `false`. Key Vault နှင့် Cognitive Services
soft-delete လုပ်ထားသော ရင်းမြစ်များတွင် အမည်များ ကျန်ရှိနိုင်သည်။ ဖျက်ရှင်းရန် သင့်လျော်သော ခွင့်ပြုချက်များ လိုအပ်သည်။
နောက်ကျမှ ပေါ်လာနိုင်သော အသုံးပြုခကောက်ခံမှုများအတွက် Cost Management ကို စစ်ဆေးပါ။

[ပြဿနာတစ်ခု တင်ပြရန်](https://github.com/microsoft/AZD-for-beginners/issues) ·
[Azure AI Search](https://learn.microsoft.com/azure/search/) ·
[Container Apps](https://learn.microsoft.com/azure/container-apps/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->