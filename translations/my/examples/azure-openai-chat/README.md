# Azure OpenAI Chat — စက်တွင်း CLI နှင့် AZD အခြေခံအဆောက်အအုံ

**အဆင့်:** အလယ်အလတ် · **ကြာချိန်:** စတင်ပြင်ဆင်ချိန်အပါအဝင် ၃၅–၆၀ မိနစ်

ဤနမူနာသည် **Azure OpenAI resource နှင့် Key Vault**, ကို စီစဉ်ပေးပြီးနောက်
အပြန်အလှန်အသုံးပြုနိုင်သော Python chat CLI **ကို သင့်စက်တွင်**. အသုံးပြုသည်။ ဝဘ်အက်ပ်တစ်ခုကို လက်ခံဝန်ဆောင်မှုပေးခြင်း မရှိပါ
သို့မဟုတ် Container App ကိုလည်း မဖန်တီးပါ။ ပုံမှန်မော်ဒယ်မှာ `gpt-4.1`၊ ဗားရှင်း `2025-04-14`၊ နှင့်
`GlobalStandard` ဖြန့်ကျက်မှုစွမ်းရည် 20 ကို အသုံးပြုသည်။ Provisioning မလုပ်မီ
သင်ရွေးချယ်ထားသော ဒေသရှိ လက်ရှိရရှိနိုင်မှုနှင့် quota ကို စစ်ဆေးပါ။ မော်ဒယ်သက်တမ်းဆိုင်ရာ ရက်စွဲများ ပြောင်းလဲနိုင်သည်။

## သင်ယူရမည့် ရည်မှန်းချက်များ

- Bicep နှင့် azd ကို အသုံးပြုပြီး မော်ဒယ်အခြေခံအဆောက်အအုံကို provisioning လုပ်ပါ။
- API key ကို deployment outputs ထဲတွင် မထည့်ဘဲ Key Vault မှ ရယူပါ။
- Chat Completions တောင်းဆိုချက်များ ပေးပို့ပြီး စကားဝိုင်းမှတ်တမ်းကို ထိန်းသိမ်းပါ။
- တိုကင်အရေအတွက်နှင့် ကုန်ကျစရိတ်ခန့်မှန်းချက်များ၏ ကန့်သတ်ချက်များကို နားလည်ပါ။

```mermaid
flowchart LR
    Deploy[azd provision + Bicep] --> AOAI[Azure OpenAI deployment]
    Deploy --> KV[Key Vault stores endpoint + API key]
    Shell[Your authenticated Azure CLI] -->|Read secret into local environment| KV
    Chat[Local Python chat CLI] -->|HTTPS + API key| AOAI
```

ဤနမူနာတွင် managed identity runtime ပေါင်းစည်းမှု၊ ဒေသများစွာအကြား failover၊ စိတ်ကြိုက်
နှုန်းကန့်သတ်စနစ်၊ streaming mode သို့မဟုတ် လက်ခံဝန်ဆောင်မှုပေးထားသော compute မပါဝင်ပါ။ OpenAI SDK သည် ပြန်လည်ကြိုးစားနိုင်သော အမှားများအတွက်
အများဆုံး နှစ်ကြိမ်အထိ ပြန်လည်ကြိုးစားသည်။ ကျန်ရှိနေသော အမှားများကို CLI က ဖော်ပြသည်။

## လိုအပ်ချက်များ

- လက်ရှိတည်ငြိမ်သော [azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
  (ပြန်လည်သုံးသပ်ချိန်တွင် ထုတ်ဝေထားသည့် ဗားရှင်း: 1.37.2).
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli).
- Python **3.10+** (3.11 ကို အကြံပြုသည်) နှင့် virtual environment တစ်ခု။
- Cognitive Services နှင့် Key Vault
  ရင်းမြစ်များ ဖန်တီးရန်၊ မော်ဒယ်များ ဖြန့်ကျက်ရန်နှင့် vault ၏ လျှို့ဝှက်ချက်များကို ဖတ်ရန် ခွင့်ပြုချက်ရှိသော Azure subscription တစ်ခု
- ဒေသအလိုက် ရရှိနိုင်မှုနှင့် `GlobalStandard` quota ကို `gpt-4.1`။ ဝင်ရောက်အသုံးပြုခွင့် လိုအပ်ချက်များ
  သည် subscription နှင့် feature ပေါ်မူတည်သည်။ အတည်ပြုချက်ရမည့် အချိန်ကာလကို အာမခံမထားပါ။

```bash
azd version
az version
python --version
azd auth login
az login
```

ဤအရာများသည် သီးခြား authentication session များဖြစ်သည်။ အောက်ပါ command များ မလုပ်ဆောင်မီ tool နှစ်ခုစလုံးတွင်
တူညီသော subscription ကို ရွေးချယ်ပါ။

## အမြန်စတင်ရန် (Bash)

repository ၏ root မှ လုပ်ဆောင်ပါ။

```bash
cd examples/azure-openai-chat
azd env new myopenai
azd provision
```

ပံ့ပိုးပေးထားသော ဒေသတစ်ခုကို ရွေးပါ။ Provisioning လုပ်သည့်အခါ resource group၊ OpenAI account၊
မော်ဒယ် deployment၊ Key Vault နှင့် `openai-endpoint`/`openai-api-key` လျှို့ဝှက်ချက်များကို ဖန်တီးမည်။
တွင် **ဖြန့်ကျက်ရန် service များ** မရှိပါ `azure.yaml`.

လျှို့ဝှက်မဟုတ်သော output များကို ဖတ်ပြီး လျှို့ဝှက်ချက်ကို လက်ရှိ shell ထဲသို့ ရယူပါ။

```bash
export AZURE_OPENAI_ENDPOINT="$(azd env get-value AZURE_OPENAI_ENDPOINT)"
export AZURE_OPENAI_MODEL="$(azd env get-value AZURE_OPENAI_MODEL)"
KV_NAME="$(azd env get-value AZURE_KEY_VAULT_NAME)"
export AZURE_OPENAI_API_KEY="$(az keyvault secret show \
  --vault-name "$KV_NAME" --name openai-api-key --query value --output tsv)"

python -m venv .venv
source .venv/bin/activate
python -m pip install -r src/requirements.txt
python src/chat.py
```

PowerShell တွင် အသက်သွင်းရန် `.\.venv\Scripts\Activate.ps1` ကို အသုံးပြုပြီး environment
variable များကို `$env:AZURE_OPENAI_ENDPOINT = azd env get-value AZURE_OPENAI_ENDPOINT`
(နှင့် အလားတူ သတ်မှတ်ပါ။ မော်ဒယ်)ကိုလည်း သတ်မှတ်ပါ။ API key ကို ရယူရန်
`$env:AZURE_OPENAI_API_KEY = az keyvault secret show --vault-name $KV_NAME --name openai-api-key --query value -o tsv`.
ကို `$KV_NAME = azd env get-value AZURE_KEY_VAULT_NAME` အရင် သတ်မှတ်ပါ။

API key ကို မျက်နှာပြင်ပေါ်တွင် မပြပါနှင့်၊ commit မလုပ်ပါနှင့်၊ issue report ထဲသို့လည်း မကူးထည့်ပါနှင့်။ CLI သည် process
environment variable များကို ဖတ်ပြီး **မ** Key Vault လျှို့ဝှက်ချက်များကို ရယူခြင်း သို့မဟုတ် `.env` ဖိုင်များကို ဖတ်ခြင်း မလုပ်ပါ။
`config.py` စတင်ချိန်တွင် endpoint၊ တိုကင်ကန့်သတ်ချက်နှင့် temperature ကို စစ်ဆေးသည်။

မျှော်မှန်းရလဒ် (အကြောင်းအရာနှင့် အသုံးပြုမှုသည် ကွဲပြားနိုင်သည်):

```text
Azure OpenAI Chat Application
Model: gpt-4.1
...
You: Say hello in one sentence.
Assistant: Hello! How can I help you today?
[Tokens: ... | Cost: $...]
```

Command များ: `stats` စုစုပေါင်းကို ပြသသည်၊ `clear` စကားဝိုင်းမှတ်တမ်းကို ရှင်းလင်းပြီး
`quit`/`exit` session ကို အဆုံးသတ်သည်။ `--stream`, `--show-tokens`, `tokens`,
သို့မဟုတ် `cost` command များ မရှိပါ။

## Deployment ကို စစ်ဆေးပါ

အထက်တွင် ဖော်ပြထားသည့် shell variable များကို တင်သွင်းပြီးနောက်-

```bash
curl --fail-with-body \
  "${AZURE_OPENAI_ENDPOINT%/}/openai/deployments/${AZURE_OPENAI_MODEL}/chat/completions?api-version=2024-10-21" \
  -H "Content-Type: application/json" \
  -H "api-key: $AZURE_OPENAI_API_KEY" \
  -d '{"messages":[{"role":"user","content":"Say hello!"}],"max_tokens":50}'

az keyvault secret list --vault-name "$KV_NAME" --query "[].name" -o table
```

အောင်မြင်ပါက API သည် HTTP 200 ဖြင့် `choices[0].message.content` နှင့် `usage`;
vault တွင် `openai-api-key` နှင့် `openai-endpoint`တို့ကို ဖော်ပြရမည်။ ARM deployment အောင်မြင်ရုံဖြင့်
inference အလုပ်လုပ်ကြောင်း အတည်ပြုနိုင်ခြင်း မရှိပါ။

## ဖိုင်များနှင့် ဖွဲ့စည်းပုံ

```text
azure.yaml                         # Infrastructure-only AZD project
infra/main.bicep                   # Subscription deployment
infra/main.parameters.json         # Environment, location, principal ID
infra/resources/openai.bicep       # Account + model
infra/resources/keyvault.bicep     # Vault + deploying user's secret access policy
infra/resources/secrets.bicep      # Writes secrets, no key output
src/chat.py                        # Interactive CLI
src/config.py                      # Environment validation
src/requirements.txt               # Python packages
```

Provision လုပ်ထားသော မော်ဒယ်/ဗားရှင်းနှင့်/စွမ်းရည်ကို ပြောင်းလဲရန်၊ ပုံမှန်တန်ဖိုးများကို
`infra/main.bicep` တွင် ပြင်ဆင်ပြီး `azd provision`ကို လုပ်ဆောင်ပါ။ `AZURE_OPENAI_MODEL` သင့်
shell တွင် သတ်မှတ်ခြင်းသည် **ရှိပြီးသား deployment အမည်ကိုသာ**; ရွေးချယ်ပေးသည်။ အခြားမော်ဒယ်တစ်ခုကို ဖြန့်ကျက်ပေးခြင်း မဟုတ်ပါ။

| Runtime variable | ပုံမှန်တန်ဖိုး / ရင်းမြစ် |
|---|---|
| `AZURE_OPENAI_ENDPOINT` | လိုအပ်သည်။ azd ၏ လျှို့ဝှက်မဟုတ်သော output |
| `AZURE_OPENAI_API_KEY` | လိုအပ်သည်။ Key Vault မှ ရယူပါ |
| `AZURE_OPENAI_MODEL` | `gpt-4.1`; Azure deployment အမည် |
| `AZURE_OPENAI_MAX_TOKENS` | 800 (စစ်ဆေးမှုအပိုင်းအခြား 1–4096) |
| `AZURE_OPENAI_TEMPERATURE` | 0.7 (အပိုင်းအခြား 0–2) |
| `AZURE_OPENAI_INPUT_PRICE_PER_1K` | 0.002 USD; ဥပမာအနေဖြင့် မသိမ်းဆည်းထားသော input နှုန်း |
| `AZURE_OPENAI_OUTPUT_PRICE_PER_1K` | 0.008 USD; ဥပမာအနေဖြင့် output နှုန်း |

## ကုန်ကျစရိတ်နှင့် လုံခြုံရေးဆိုင်ရာ ကန့်သတ်ချက်များ

ကုန်ကျစရိတ်ပြသချက်သည် **ခန့်မှန်းချက်**, သာဖြစ်ပြီး Azure billing မဟုတ်ပါ။ API တိုကင်
အသုံးပြုမှုကို သတ်မှတ်ထားသော နှုန်းများဖြင့် မြှောက်တွက်ပြီး cached input လျှော့စျေးများ၊
ဒေသအလိုက်/SKU ကွာခြားမှုများ၊ အခွန်များ၊ ဈေးနှုန်းပြောင်းလဲမှုများ သို့မဟုတ် မအောင်မြင်ဘဲ/ပြန်လည်ကြိုးစားခဲ့သော ခေါ်ဆိုမှုများကို ထည့်သွင်းတွက်ချက်ခြင်း မရှိပါ။
အခြားမော်ဒယ် သို့မဟုတ် SKU ကို အသုံးပြုသည့်အခါ **နှုန်းနှစ်ခုစလုံးကို** အစားထိုးသတ်မှတ်ပြီး လက်ရှိ
[Azure OpenAI ဈေးနှုန်းများ](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/).

ကို စစ်ဆေးပါ။ ဥပမာအနေဖြင့် တောင်းဆိုချက် ၁၀၀ ခုစီတွင် cache မထားသော input တိုကင် ၅၀၀ နှင့် output တိုကင် ၂၀၀ ကို အသုံးပြုလျှင်
ပုံမှန်နှုန်းများအရ ကုန်ကျစရိတ်မှာ `100 × (500/1000 × .002 + 200/1000 × .008) = $0.26`.
Key Vault လုပ်ဆောင်ချက်များနှင့်/သိုလှောင်မှုအတွက် သီးခြားကျသင့်ငွေများရှိသည်။ ပုံသေ $50/လစဉ်
ကြေးမရှိသလို၊ ဤ template တွင် လက်ခံဝန်ဆောင်မှုပေးထားသော compute လည်း မရှိပါ။

Vault သည် deployment ပြုလုပ်သူ principal အတွက် access policy ကို အသုံးပြုသည်။ ၎င်းသည် RBAC သို့မဟုတ်
managed identity အက်ပ်လီကေးရှင်း ဥပမာ မဟုတ်ပါ။ သင်ကြားရေးအတွက် public endpoint များနှင့် API key authentication ကို
အသုံးပြုထားသည်။ ခွင့်ပြုချက်များကို ကန့်သတ်ပြီး ထုတ်လုပ်ရေးအတွက် ပြင်ဆင်အသုံးပြုမီ သင့်လျော်သော identity/နှင့် ကွန်ရက်
ထိန်းချုပ်မှုများကို ထည့်သွင်းပါ။

## လက်တွေ့လေ့ကျင့်ခန်းများ

### ၁။ Context ကို စစ်ဆေးပြီး ပြန်စပါ

**CLI ကို:** စတင်အသုံးပြုပါ။ **ရည်မှန်းချက်:** မှတ်တမ်းကို လေ့လာပါ။
“cedar ဆိုတဲ့ စကားလုံးကို မှတ်ထားပါ” ဟု ပြောပြီးနောက် “ဘယ်စကားလုံးကို မှတ်ခိုင်းခဲ့တာလဲ” ဟု မေးပါ။
ကို လုပ်ဆောင်ပါ `stats`; အောင်မြင်သော အလှည့်နှစ်ခုတွင် အပြန်အလှန်ပေးပို့ထားသော မက်ဆေ့ချ်နှစ်ခုအဖြစ် ရေတွက်သင့်သည်။
ကို လုပ်ဆောင်ပြီး `clear` နှင့် `stats`ကိုလည်း လုပ်ဆောင်ပါ။ အပြန်အလှန်ပေးပို့ထားသော မက်ဆေ့ချ်အရေအတွက်သည် သုညဖြစ်သင့်ပြီး (တိုကင်စုစုပေါင်းမှာ).
မော်ဒယ်၏ တိကျသော စကားအသုံးအနှုန်းသည် အမြဲတူညီမည် မဟုတ်ပါ။

### ၂။ တုံ့ပြန်မှုကန့်သတ်ချက်ကို ပြောင်းပါ

**CLI ကို ပိတ်ပါ၊ တူညီသော shell ကို ဆက်လက်အသုံးပြုပါ။:** CLI မှ ထွက်ပါ။
ကို လုပ်ဆောင်ပြီး `export AZURE_OPENAI_MAX_TOKENS=100`ကို ပြန်စကာ `python src/chat.py`ကို တောင်းဆိုပါ။
azd အကြောင်း အတိုချုံး ရှင်းပြချက်တစ်ခု မေးပါ။ Banner တွင် 100 ဟု ပြထားကြောင်း စစ်ဆေးပါ။
ဖြစ်အောင် ပြန်ထားပါ။ `unset AZURE_OPENAI_MAX_TOKENS`တုံ့ပြန်မှုကန့်သတ်ချက်ကို လျှော့ခြင်းသည်
ပေးပို့ပြီးသား မှတ်တမ်းတိုကင်များကို လျှော့ချပေးမည် မဟုတ်ပါ။

### အဖြစ်များသော ပြဿနာများ

- **Environment variable များ မရှိခြင်း:** provisioning လုပ်ခြင်းသည် shell တန်ဖိုးများကို export မလုပ်ပေးပါ။
  export အဆင့်များကို ထပ်လုပ်ပါ။ Terminal အသစ်တစ်ခုတွင်လည်း ထပ်မံသတ်မှတ်ရမည်။
- **Key Vault ကို ဖတ်ရာတွင် 403 အမှား:** Azure CLI ၏ subscription ကို စစ်ဆေးပါ၊/login ဝင်ထားကြောင်းနှင့် principal ကိုလည်း
  vault access policy ထဲတွင် ထည့်ထားကြောင်း စစ်ဆေးပါ။ Policy ပြောင်းလဲမှုများ အသက်ဝင်ရန် အချိန်ယူနိုင်သည်။
- **Inference တွင် 404 အမှား:** deployment အမည်၊ endpoint နှင့် deployment အခြေအနေကို စစ်ဆေးပါ။
- **Inference တွင် 429 အမှား:** နှုန်းကန့်သတ်ချက် ပြန်လည်သတ်မှတ်သည်အထိ စောင့်ပါ။ ဒေသဆိုင်ရာ မော်ဒယ် quota ကို စစ်ဆေးပါ။
  CLI သည် မအောင်မြင်သော အလှည့်များကို မှတ်တမ်းမှ ဖယ်ရှားပေးသဖြင့် ပြန်ကြိုးစားရာတွင် ၎င်းတို့ကို ထပ်မပွားစေပါ။
- **Context အရှည်:** ဤနမူနာသည် ရှည်လျားသော စကားဝိုင်းများကို အတိုချုံ့မပေးပါ။ အသုံးပြုရန် `clear`.
- **မော်ဒယ် မရရှိနိုင်ခြင်း/သက်တမ်းကုန်သွားခြင်း:** လက်ရှိမော်ဒယ်ရရှိနိုင်မှုကို စစ်ဆေးပြီး
  မော်ဒယ်/ဗားရှင်းနှင့်/SKU ကို အတူတကွ ပြင်ဆင်ပါ။ API ဗားရှင်းနှင့် မော်ဒယ်ဗားရှင်းသည် မတူညီသော သတ်မှတ်ချက်များဖြစ်သည်။

## ရှင်းလင်းခြင်းနှင့် နောက်တစ်ဆင့်များ

```bash
azd down
unset AZURE_OPENAI_API_KEY
```

Key Vault ၏ soft-delete ထိန်းသိမ်းကာလမှာ ခုနစ်ရက်ဖြစ်သည်။ Purge လုပ်ရန် သီးခြားခွင့်ပြုချက် လိုအပ်သည်။
Commit လုပ်ထားသော စမ်းသပ်မှုအစုံ မရှိပါ။ မရှိသော `pytest tests/` command ကို မလုပ်ဆောင်ပါနှင့်။
ကုဒ်ကို တိုးချဲ့ခြင်းမပြုမီ mocked API စမ်းသပ်မှုများ ထည့်ပါ။

[Container နမူနာများ](../../../../examples/container-app) · [Retail architecture blueprint](../retail-scenario.md) ·
[သင်တန်း ပင်မစာမျက်နှာ](../../README.md) · [ပြဿနာတစ်ခု တင်ပြရန်](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->