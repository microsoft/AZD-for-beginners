# လက်လီအရောင်း Multi-Agent အခြေခံအဆောက်အအုံ Scaffold

**အဆင့်မြင့်ဗိသုကာပုံစံ ဥပမာ — အလုပ်လုပ်နိုင်သော multi-agent application မဟုတ်ပါ.**

[သင်တန်း ပင်မစာမျက်နှာ](../../README.md) ·
[အခန်း ၅](../../docs/chapter-05-multi-agent/README.md) ·
[ဗိသုကာပုံစံ အသေးစိတ်](../retail-scenario.md)

## ဤအရာက ဘာတွေကို deploy လုပ်သလဲ

ဤ directory တွင် ARM template၊ parameters နှင့် Bash deployment script တို့ ပါဝင်သည်။
၎င်းတွင် **မပါဝင်သည့် `azure.yaml` သို့မဟုတ် လက်လီအရောင်းအက်ပ်၏ source code**.

| ရင်းမြစ် | Provisioning ပြီးနောက် အမှန်တကယ်ရှိနေသည့် အခြေအနေ |
|---|---|
| အဓိက Azure OpenAI အကောင့် | `gpt-4.1-chat` ကို အသုံးပြု၍ deployment လုပ်ထားပြီး `gpt-4.1` ဗားရှင်း `2025-04-14`, `GlobalStandard` |
| ဒုတိယ OpenAI အကောင့် (ရွေးချယ်နိုင်သည်) | `gpt-4.1-mini-inventory`၊ မော်ဒယ် `gpt-4.1-mini` ဗားရှင်း `2025-04-14`, `GlobalStandard` |
| Embeddings အကောင့် (ရွေးချယ်နိုင်သည်) | `text-embedding-ada-002` ဗားရှင်း `2`, `Standard`; indexing pipeline မရှိပါ |
| Grader OpenAI အကောင့် | `gpt-4.1-grader`၊ မော်ဒယ် `gpt-4.1` ဗားရှင်း `2025-04-14`, `GlobalStandard`; evaluator မရှိပါ |
| AI Search | ဝန်ဆောင်မှုသာရှိပြီး index သို့မဟုတ် စာရွက်စာတမ်းများ မရှိပါ |
| သိုလှောင်မှု | ဗလာ `documents` နှင့် `uploads` blob container များ |
| Cosmos DB | Serverless အကောင့်၊ `chathistory` database၊ `conversations` ဖြင့် partition လုပ်ထားသော container `/userId`၊ item TTL ၃၀ ရက် |
| Container Apps | Router နှင့် frontend နှစ်ခုလုံးသည် `mcr.microsoft.com/azuredocs/containerapps-helloworld:latest` port 80 တွင် လည်ပတ်သည် |
| Key Vault (ရွေးချယ်နိုင်သည်) | RBAC ဖွင့်ထားသော ဗလာ vault; **secret များ သို့မဟုတ် role assignment များ မရှိပါ** |
| Application Insights / Log Analytics (ရွေးချယ်နိုင်သည်) | ရင်းမြစ်များနှင့် environment log များကို စုဆောင်းခြင်း၊ custom app instrumentation၊ alert သို့မဟုတ် dashboard မရှိပါ |
| Document Intelligence | S0 အကောင့်၊ စာရွက်စာတမ်းများကို လုပ်ဆောင်သည့် workflow မရှိပါ |

Legacy Bing Search v7 ကို ၂၀၂၅ ခုနှစ် ဩဂုတ်လ ၁၁ ရက်တွင် အနားပေးခဲ့ပြီး၊ ၎င်းကို **provision မလုပ်ထားပါ**.
အစားထိုး web-grounding ပေါင်းစည်းမှုကို အကောင်အထည်မဖော်ထားပါ။

**မပါဝင်သောအရာများ:** ဖောက်သည်/စာရင်းအင်း agent များ၊ router `/chat` API၊ frontend chat UI၊
search schema သို့မဟုတ် ingestion script များ၊ Azure Container Registry၊ private endpoint များ၊
managed identity များ၊ RBAC assignment များ၊ အလိုအလျောက် failover၊ Front Door၊ red-team
scanner၊ evaluation CLI၊ authentication သို့မဟုတ် CI/CD။

ARM အောင်မြင်ကြောင်း မက်ဆေ့ချ်သည် ရင်းမြစ်များ provision လုပ်ပြီးကြောင်းသာ အတည်ပြုသည်။ ၎င်းက
application လုပ်ဆောင်နိုင်မှု၊ လုံခြုံရေး၊ ရရှိနိုင်မှု သို့မဟုတ် production အသင့်ဖြစ်မှုကို အတည်ပြုမပေးပါ။

## လိုအပ်ချက်များနှင့် ကုန်ကျစရိတ်များ

- Bash (Git Bash/Windows ပေါ်ရှိ WSL) နှင့်
  [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli).
- စာရင်းတွင် ဖော်ပြထားသော ရင်းမြစ်အားလုံးကို ဖန်တီးနိုင်သည့် ခွင့်ပြုချက်ရှိသော subscription တစ်ခု။
- ရရှိနိုင်မှုကို စစ်ဆေးပါ **မော်ဒယ်တစ်ခုစီ၏/ဗားရှင်း/ရွေးချယ်ထားသော region တစ်ခုစီရှိ SKU** နှင့်
  သင့် subscription အတွက် quota ကို စစ်ဆေးပါ။ မူလတန်ဖိုးများသည် ဥပမာများသာဖြစ်ပြီး အာမခံချက်မဟုတ်ပါ။
  တိုင်ပင်ပါ [မော်ဒယ်ရရှိနိုင်မှု](https://learn.microsoft.com/azure/ai-services/openai/concepts/models).
- စမ်းသပ်ပြီးနောက် ဖျက်နိုင်မည့် သီးသန့် resource group တစ်ခုကို ရွေးချယ်ပါ။

```bash
az version
az login
az account show --query "{subscription:id,name:name}" -o table
az cognitiveservices usage list --location eastus2 -o table
```

မူလတည်နေရာများ: အဓိက `eastus2`၊ ဒုတိယ `westus2`၊ embeddings `francecentral`;
မပေးထားပါက grader သည် အဓိက region ကို မူလအဖြစ် အသုံးပြုသည် `graderLocation` ။
`--no-multi-region` ဒုတိယနှင့် embeddings အကောင့်များကို မဖန်တီးဘဲ ကျော်သွားသည်၊ သို့သော်
grader အကောင့်ကိုတော့ မကျော်ပါ။

Search ကို provision လုပ်ထားသည့်အချိန်တစ်လျှောက် ဗလာဖြစ်နေသော်လည်း ကောက်ခံမှုရှိသည်။ Container ၏ အနည်းဆုံး replica အရေအတွက်၊
သိုလှောင်မှု redundancy၊ Cosmos DB request/သိုလှောင်မှု၊ မော်ဒယ် token၊ Document Intelligence
ခေါ်ဆိုမှုများနှင့် log ထည့်သွင်းခြင်း/သိုလှောင်မှုတို့ကြောင့် အပိုကုန်ကျစရိတ်များ ဖြစ်ပေါ်နိုင်သည်။ **သတ်မှတ်ထားသော သို့မဟုတ် အတည်ပြုထားသော
လစဉ်စုစုပေါင်း ကုန်ကျစရိတ် မရှိပါ**. တိကျသော SKU များကို ခန့်မှန်းရန်
[Azure စျေးနှုန်းတွက်ချက်စက်](https://azure.microsoft.com/pricing/calculator/) ကို အသုံးပြုပြီး
deploy မလုပ်မီ budget တစ်ခု သတ်မှတ်ပါ။

### Deployment ပုံစံများ

ဤဆက်တင်များသည် resource အရွယ်အစားများသာဖြစ်ပြီး၊ **production သို့မဟုတ် SLA အသိအမှတ်ပြုချက်များ မဟုတ်ပါ**:

| ပုံစံ | Chat / mini / embedding / grader capacity unit များ | Router replica များ | Frontend replica များ | Search tier | သိုလှောင်မှု |
|---|---|---|---|---|---|
| အနည်းဆုံး | 10 / 10 / 20 / 5 | 0–3 | 1–2 | basic၊ replica ၁ ခု | Standard_LRS |
| စံ | 20 / 15 / 30 / 15 | 1–3 | 1–2 | standard၊ replica ၁ ခု | Standard_ZRS |
| အဆင့်မြင့် | 40 / 30 / 60 / 30 | 1–10 | 1–5 | standard2၊ replica ၂ ခု | Standard_GRS |

မော်ဒယ် capacity unit များသည် မော်ဒယ်၏/SKU အလိုက် သတ်မှတ်ထားခြင်းဖြစ်သည်; ၎င်းတို့ကို စုစုပေါင်း၍ အားလုံးအတွက် တစ်ပြေးညီ TPM
အာမခံချက်အဖြစ် မယူဆပါနှင့်။ Premium သည် zone-redundant Container Apps ကို ဖွင့်မပေးပါ၊ ၎င်းအတွက်
အပို network ဒီဇိုင်းလိုအပ်သည်။ Basic Search တွင် vector search ကို ဝန်ဆောင်မှုကန့်သတ်ချက်များအတွင်း အသုံးပြုနိုင်ပြီး၊
၎င်းသည် vector များနှင့် ပင်ကိုယ်အားဖြင့် မကိုက်ညီခြင်း မဟုတ်ပါ။

## 🚀 အမြန် Deployment

အရင်ဆုံး `azuredeploy.json` နှင့် `azuredeploy.parameters.json` ကို ပြန်လည်သုံးသပ်ပါ။ အောက်ပါ command များသည်
အောက်တွင် ဖော်ပြထားသော **ငွေကောက်ခံမည့် Azure ရင်းမြစ်များကို ဖန်တီးသည်**; ၎င်းတို့သည် offline စစ်ဆေးမှုများ မဟုတ်ပါ။

repository ၏ root မှ:

```bash
cd examples/retail-multiagent-arm-template
bash deploy.sh --help
bash deploy.sh -g retail-learning-rg -m minimal --no-multi-region
```

ဤ script သည် ၎င်း၏ကိုယ်ပိုင် directory နှင့် သက်ဆိုင်သော path များကို အသုံးပြုပြီး၊ login/tool/argument များကို စစ်ဆေးကာ၊
မရှိပါက resource group ကို ဖန်တီးပြီး deployment ကို အတည်ပြုစစ်ဆေးကာ provision လုပ်ပြီး၊
လျှို့ဝှက်မဟုတ်သော output များကို ပြသသည်။ `jq`၊ ဒေတာဖြည့်သွင်းခြင်း၊ secret ထုတ်ယူခြင်း သို့မဟုတ်
deployment ပြီးနောက် application setup လုပ်ရန် မလိုအပ်သလို လုပ်ဆောင်ပေးခြင်းလည်း မရှိပါ။

script ၏ မူလ command-line တန်ဖိုးများသည်
parameters ဖိုင်ရှိ သက်ဆိုင်ရာ တန်ဖိုးများကို အစားထိုးသည်။ ဒုတိယ/တတိယ
region ကဲ့သို့သော ဆက်တင်များကို ပြောင်းလဲရန် parameters ဖိုင်ကို တည်းဖြတ်ပါ။ မိမိစိတ်ကြိုက် parameter များကို အစားထိုးလိုပါက CLI deployment ကို တိုက်ရိုက်အသုံးပြုပါ:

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

Provisioning သည် ၁၅–၄၅ မိနစ် သို့မဟုတ် ထို့ထက်ပိုကြာနိုင်ပြီး၊ ဒေသဆိုင်ရာ quota သို့မဟုတ်
မော်ဒယ်၏ lifecycle ကန့်သတ်ချက်များကြောင့် မအောင်မြင်နိုင်သည်။ မစဉ်းစားဘဲ ထပ်မံကြိုးစားခြင်း မလုပ်ပါနှင့်၊ မအောင်မြင်သော operation ကို အရင်စစ်ဆေးပါ။

## ဖွဲ့စည်းမှု ရွေးချယ်စရာများ

| Parameter | template ရှိ မူလတန်ဖိုး | အဓိပ္ပာယ် |
|---|---|---|
| `projectName` | လိုအပ်သည် (`retail` parameters ဖိုင်တွင်) | အင်္ဂလိပ်စာလုံးအသေး ၃–၁၀ လုံး/ဂဏန်းများ |
| `location` | Resource group တည်နေရာ | အဓိက region (`eastus2` parameters ဖိုင်တွင်) |
| `secondaryLocation` | `westus2` | Mini မော်ဒယ်အကောင့်၏ region |
| `tertiaryLocation` | `francecentral` | Embeddings အကောင့်၏ region |
| `graderLocation` | အဓိက region | သီးခြား grader အကောင့်၏ region |
| `environmentName` | `dev` | `dev`, `staging`၊ သို့မဟုတ် `prod`; အမည်သာဖြစ်ပြီး လုံခြုံရေးတိုးမြှင့်မှုကို ဖွင့်ပေးသည့် toggle မဟုတ်ပါ |
| `deploymentMode` | `standard` | SKU/capacity ရွေးချယ်မှု |
| `enableMultiRegion` | `true` | ဒုတိယနှင့် embeddings အကောင့်များ ထည့်ရန် |
| `enableMonitoring` | `true` | Insights ထည့်ရန်/workspace နှင့် environment log စုဆောင်းမှု |
| `enableSecurity` | `true` | RBAC ဖွင့်ထားသော ဗလာ vault တစ်ခုသာ ဖန်တီးရန် |

အဓိပ္ပာယ်လွဲမှားစေသော `openAiApiVersion` parameter ကို ဖယ်ရှားထားသည်: data-plane API version တစ်ခုသည်
ARM resource version သို့မဟုတ် မော်ဒယ်ဗားရှင်းများကို မထိန်းချုပ်ပါ။ မော်ဒယ်အမည်/နှင့် ဗားရှင်းအတွဲများ
ကို `variables.modelDeployments`တွင် ဖော်ပြထားသည်; ၎င်းတို့ကို deployment SKU နှင့်အတူ စစ်ဆေးပါ။

## Provisioning ကို အတည်ပြုစစ်ဆေးရန်

script ၏ output မှ deployment အမည်ကို အသုံးပြုပါ သို့မဟုတ် `az deployment group list`.
အထက်ပါ direct deployment အတွက်:

```bash
RG=retail-learning-rg
DEPLOYMENT=retail-learning
az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.provisioningState -o tsv
az deployment operation group list -g "$RG" -n "$DEPLOYMENT" -o table
az resource list -g "$RG" -o table
```

မျှော်လင့်ရမည့်အရာ: deployment အခြေအနေ `Succeeded`။ မအောင်မြင်ပါက operation error
အသေးစိတ်ကို စစ်ဆေးပါ။ Resource စာရင်း output တစ်ခုတည်းသည် provisioning အခြေအနေကို ယုံကြည်စိတ်ချစွာ စစ်ဆေးရန် မလုံလောက်ပါ။

Placeholder **root ကို**, မရှိသော agent endpoint ကို မဟုတ်ဘဲ စမ်းသပ်ရန်:

```bash
ROUTER_URL=$(az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.outputs.routerUrl.value -o tsv)
curl --fail-with-body "$ROUTER_URL"
```

မျှော်လင့်ရမည့်အရာ: HTTP 200 hello-world စာမျက်နှာ၊ **chat တုံ့ပြန်မှု မဟုတ်ပါ**. HTTP error တစ်ခုသည်
အောင်မြင်သော အတည်ပြုစစ်ဆေးမှုဟု မယူဆနိုင်ပါ။

အဓိက မော်ဒယ်၏ အမှန်တကယ် inference ကို စမ်းသပ်ရန် (ငွေကောက်ခံမည်):

```bash
OPENAI_ENDPOINT=$(az deployment group show -g "$RG" -n "$DEPLOYMENT" \
  --query properties.outputs.openAiEndpointPrimary.value -o tsv)
OPENAI_NAME=$(az cognitiveservices account list -g "$RG" \
  --query "[?kind=='OpenAI' && contains(name, '-openai-primary-')].name | [0]" -o tsv)
OPENAI_KEY=$(az cognitiveservices account keys list -g "$RG" -n "$OPENAI_NAME" \
  --query key1 -o tsv)
curl --fail-with-body \
  "${OPENAI_ENDPOINT%/}/openai/deployments/gpt-4.1-chat/chat/completions?api-version=2024-10-21" \
  -H "Content-Type: application/json" -H "api-key: $OPENAI_KEY" \
  -d '{"messages":[{"role":"user","content":"Say hello"}],"max_tokens":20}'
unset OPENAI_KEY
```

မျှော်လင့်ရမည့်အရာ: အောက်ပါတို့ ပါဝင်သော JSON `choices` နှင့် `usage`။ Deployment အမည်မှာ
`gpt-4.1-chat`ဖြစ်ပြီး၊ အောက်ခံမော်ဒယ်အမည် မဟုတ်ပါ `gpt-4.1`.

## 🔧 Deployment ပြီးနောက်: နောက်တစ်ဆင့်များ

ဤသည်မှာ **ဖွံ့ဖြိုးတိုးတက်ရေး backlog**, ဖြစ်ပြီး ပြီးစီးထားသော လေ့ကျင့်ခန်း မဟုတ်ပါ:

1. authentication ပါသော ဖောက်သည်/စာရင်းအင်း agent များနှင့် router contract ကို အကောင်အထည်ဖော်ပါ။
2. frontend ကို အကောင်အထည်ဖော်ပြီး ၎င်း၏ configuration ကို အတည်ပြုစစ်ဆေးပါ။
3. dimension/ပါသော search index တစ်ခုကို ဖန်တီးပြီး ဖြည့်သွင်းပါ၊ ၎င်း၏
   embedding မော်ဒယ်နှင့် ကိုက်ညီသော profile ကို အသုံးပြုကာ စာရွက်စာတမ်းအမှားများနှင့် အပ်ဒိတ်များကို ကိုင်တွယ်ပါ။
4. registry တစ်ခုဖန်တီးပြီး image-pull identity/ခွင့်ပြုချက်များကို သတ်မှတ်ပါ။
5. အမှန်တကယ်အသုံးပြုမည့် image များကို build လုပ်ပြီး push လုပ်ပါ။ စမ်းသပ်မလုပ်မီ Container App ingress port နှင့် probe များကို
   ထို image များနှင့် ကိုက်ညီအောင် ပြောင်းလဲပါ။ ဤနေရာရှိ port 80 သည် placeholder များအတွက် ဖြစ်သည်။
6. secret သို့မဟုတ် managed identity များနှင့် သတ်မှတ်အကန့်အသတ်ရှိသော data-plane role များကို စီစဉ်ပါ။
   စိတ်ကူးဖြင့်သာရှိသော secret အမည်များကို ကိုးကားမသုံးပါနှင့်: ဤ template သည် application secret များကို မဖန်တီးပါ။
7. application များကို instrumentation လုပ်ပါ၊ alert များ စီစဉ်ပါ၊ မအောင်မြင်မှုမှ/ပြန်လည်ရယူမှုကို စမ်းသပ်ပြီး
   ကိုယ်စားပြု ground truth နှင့် လူသားပြန်လည်သုံးသပ်မှုကို အသုံးပြု၍ ရလဒ်များကို အကဲဖြတ်ပါ။

ဒီဇိုင်းနယ်နိမိတ်များအတွက် [ဗိသုကာပုံစံ အသေးစိတ်](../retail-scenario.md) ကို ကြည့်ပါ

## ပြဿနာဖြေရှင်းခြင်းနှင့် လုံခြုံရေးနယ်နိမိတ်များ

- **မော်ဒယ်ကို အသုံးမပြုနိုင်ပါ:** မော်ဒယ်ကို စစ်ဆေးပါ/ဗားရှင်း/SKU၊ region နှင့် subscription quota ကို စစ်ဆေးပါ၊
  script သည် မော်ဒယ် catalog များကို ကြိုတင်စစ်ဆေးခြင်း မလုပ်ပါ။
- **Monitoring ပိတ်ထားသည်:** environment log ပို့မည့်နေရာမှာ `none`ဖြစ်ပြီး
  မမှန်သော ဗလာ Log Analytics configuration မဟုတ်ပါ။
- **Placeholder များသာရှိသည်:** `/chat`၊ agent အကဲဖြတ်မှုနှင့် ဖိုင် ingestion တို့ မရှိပါ။
- **ကွန်ရက်/အထောက်အထား:** public endpoint များနှင့် local authentication ကို ဖွင့်ထားသည်။
  Key Vault RBAC ကို ဖွင့်ထားရုံဖြင့် role assignment သို့မဟုတ် identity များကို ဖန်တီးပေးခြင်း မရှိပါ။
- **Production အတွက်:** authentication၊ ကန့်သတ်အကန့်အသတ်ရှိသော identity များ၊ secret စီမံခန့်ခွဲမှု၊
  သင့်လျော်ပါက private networking၊ ရရှိနိုင်မှု ဒီဇိုင်းနှင့် လုပ်ငန်းဆောင်ရွက်မှု စမ်းသပ်မှုများကို ထည့်သွင်းပါ။
  ဒေသစုံ မော်ဒယ်အကောင့်များရှိရုံဖြင့် failover မရရှိနိုင်ပါ။

## ရှင်းလင်းဖျက်သိမ်းခြင်း

ဤနေရာတွင် AZD project မရှိပါ၊ `azd down` သည် ရှင်းလင်းဖျက်သိမ်းရန် command မဟုတ်ပါ။
group ထဲတွင် သင်၏ သင်ယူရေးရင်းမြစ်များသာ ပါဝင်ကြောင်း စစ်ဆေးပြီးနောက်:

```bash
az group delete --name retail-learning-rg --yes
az group exists --name retail-learning-rg
```

ဖျက်ခြင်းပြီးဆုံးပါက မျှော်လင့်ရမည့်အရာ: `false`။ Key Vault နှင့် Cognitive Services
soft-delete လုပ်ထားသော ရင်းမြစ်များတွင် အမည်များ ဆက်လက်သိမ်းထားနိုင်သည်; purge လုပ်ရန် သင့်လျော်သော ခွင့်ပြုချက်များ လိုအပ်သည်။
နောက်ကျမှ ပေါ်လာသော အသုံးပြုမှု ကောက်ခံမှုများအတွက် Cost Management ကို စစ်ဆေးပါ။

[ပြဿနာတစ်ခု တင်ပြရန်](https://github.com/microsoft/AZD-for-beginners/issues) ·
[Azure AI Search](https://learn.microsoft.com/azure/search/) ·
[Container Apps](https://learn.microsoft.com/azure/container-apps/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->