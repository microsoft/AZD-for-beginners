# azd အတွက် Dev Containers နှင့် GitHub Codespaces

**အခန်းလမ်းညွှန်:**
- **📚 သင်တန်းပင်မစာမျက်နှာ**: [စတင်သူများအတွက် AZD](../../README.md)
- **📖 လက်ရှိအခန်း**: အခန်း ၁ - အခြေခံနှင့် အမြန်စတင်ခြင်း
- **⬅ယခင်**: [ကိုယ်ပိုင်အက်ပ်ကို ယူဆောင်လာပါ](bring-your-own-app.md)
- **🚀 နောက်အခန်း**: [အခန်း ၂: AI ကို ဦးစားပေးသော ဖွံ့ဖြိုးရေး](../chapter-02-ai-development/README.md)

> command များနှင့် configuration များကို ပြန်လည်သုံးသပ်ခဲ့သည့် ရက်စွဲ - `azd 1.37.2` (နိုဝင်ဘာ ၂၀၂၆). ဤသုံးသပ်မှု၏ တစ်စိတ်တစ်ပိုင်းအဖြစ် container များတည်ဆောက်ခြင်းနှင့် Azure သို့ deploy လုပ်ခြင်းတို့ကို မလုပ်ဆောင်ခဲ့ပါ။

## မိတ်ဆက်

စက်တိုင်းတွင် azd၊ သင့်လျော်သော language runtime၊ Docker နှင့် Azure CLI တို့ကို ထည့်သွင်းခြင်းသည် အလုပ်ရှုပ်စရာဖြစ်ပြီး၊ သင်ခန်းစာတစ်ခုက “ကျွန်ုပ်စက်မှာတော့ အလုပ်လုပ်တယ်” ဟုဆိုသော်လည်း အခြားသူအတွက် အလုပ်မလုပ်ရသည့် နံပါတ်တစ်အကြောင်းရင်းဖြစ်သည်။ **dev container တစ်ခု** က သင့် toolchain တစ်ခုလုံးကို ဖိုင်တစ်ခုဖြင့် ဖော်ပြပေးခြင်းအားဖြင့် ဤပြဿနာကို ဖြေရှင်းပေးသည်။ VS Code သို့မဟုတ် GitHub Codespaces တွင် ပရောဂျက်ကို ဖွင့်သူတိုင်း azd ကို ကြိုတင်ထည့်သွင်းထားပြီး တူညီသော environment ကို ရရှိမည်ဖြစ်သည်။ ဤသင်ခန်းစာတွင် ၎င်းကို မည်သို့ထည့်ရမည်ကို ပြသထားသည်။

## သင်ယူမှုရည်မှန်းချက်များ

ဤသင်ခန်းစာအဆုံးတွင် သင်သည် အောက်ပါတို့ကို လုပ်ဆောင်နိုင်မည်ဖြစ်သည် -
- dev container ဆိုသည်မှာ ဘာလဲ၊ azd အသုံးပြုရာတွင် မည်သို့အထောက်အကူပြုသည်ကို နားလည်ခြင်း
- အနည်းဆုံး `.devcontainer/devcontainer.json` တစ်ခုကို ပရောဂျက်ထဲသို့ ထည့်ခြင်း
- Dev Container *လုပ်ဆောင်ချက်များမှတစ်ဆင့် azd၊ Azure CLI နှင့် Docker တို့ကို ထည့်သွင်းခြင်း*
- GitHub Codespaces သို့မဟုတ် VS Code တွင် ပရောဂျက်ကို ဖွင့်ခြင်း

## သင်ယူမှုရလဒ်များ

ဤသင်ခန်းစာကို ပြီးဆုံးပြီးနောက် သင်သည် အောက်ပါတို့ကို လုပ်ဆောင်နိုင်မည်ဖြစ်သည် -
- တစ်ခုကို ရေးသားဖန်တီးခြင်း `devcontainer.json` azd ပရောဂျက်အတွက်
- လက်ဖြင့် ထည့်သွင်းစရာမလိုဘဲ azd နှင့် Azure tooling များကို ထည့်ခြင်း
- ကို run ခြင်း `azd up` container သို့မဟုတ် Codespace အတွင်းမှ

---

## Dev Container ဆိုသည်မှာ ဘာလဲ။

dev container ဆိုသည်မှာ သင့် repository ရှိ `.devcontainer/devcontainer.json` ဖိုင်တစ်ခုဖြင့် သတ်မှတ်ထားသော Docker အခြေပြု ဖွံ့ဖြိုးရေး environment ဖြစ်သည်။ ပရောဂျက်ကို ဖွင့်သောအခါ -

- **VS Code** (Dev Containers extension ဖြင့်) container ကို တည်ဆောက်ပြီး ၎င်းထဲသို့ ချိတ်ဆက်ပေးသည်။
- **GitHub Codespaces** သည် cloud ပေါ်တွင် တူညီသော container ကို တည်ဆောက်ပေးပြီး browser မှ အသုံးပြုနိုင်သော editor ကို ပေးသည်။

မည်သို့ပင်ဖြစ်စေ ပံ့ပိုးသူတိုင်းသည် တူညီသော tool များကို ရရှိမည်ဖြစ်သည်—“azd ကို ထည့်သွင်းခဲ့သလား” ဟူသော ပြဿနာရှာဖွေဖြေရှင်းမှု မလိုအပ်ပါ။

```mermaid
graph LR
    Repo[Your Repo<br/>+ devcontainer.json] --> VSCode[VS Code<br/>Dev Containers]
    Repo --> Codespaces[GitHub<br/>Codespaces]
    VSCode --> Env[Identical environment:<br/>azd + az + Docker]
    Codespaces --> Env
```

---

## အဆင့် ၁: devcontainer ဖိုင်ကို ဖန်တီးခြင်း

ဖန်တီးပါ `.devcontainer/devcontainer.json` သင့်ပရောဂျက်၏ root တွင် -

```json
{
  "name": "azd-project",
  "image": "mcr.microsoft.com/devcontainers/base:bookworm",
  "features": {
    "ghcr.io/devcontainers/features/azure-cli:1": {},
    "ghcr.io/azure/azure-dev/azd:0": { "version": "1.40.2" },
    "ghcr.io/devcontainers/features/docker-in-docker:2": {},
    "ghcr.io/devcontainers/features/node:1": {}
  },
  "customizations": {
    "vscode": {
      "extensions": [
        "ms-azuretools.azure-dev",
        "ms-azuretools.vscode-bicep"
      ]
    }
  },
  "forwardPorts": [3000],
  "postCreateCommand": "azd version"
}
```

အစိတ်အပိုင်းတစ်ခုစီ၏ လုပ်ဆောင်ချက် -

| သော့ | ရည်ရွယ်ချက် |
|-----|---------|
| `image` | container အတွက် အခြေခံ OS |
| `features` | ကြိုတင်တည်ဆောက်ထားသော installer များ—ဤနေရာတွင် Azure CLI၊ **azd**, Docker နှင့် Node.js |
| `customizations.vscode.extensions` | azd နှင့် Bicep VS Code extension များကို အလိုအလျောက် ထည့်သွင်းသည် |
| `forwardPorts` | သင့်အက်ပ်၏ port ကို browser သို့ ဖွင့်ပေးသည် |
| `postCreateCommand` | container တည်ဆောက်ပြီးနောက် တစ်ကြိမ် လုပ်ဆောင်သည် (ဤနေရာတွင် အခြေအနေမှန်မမှန် စစ်ဆေးခြင်း) |

> feature ဗားရှင်း (`azd:0`) နှင့် ထည့်သွင်းထားသော CLI ဗားရှင်းတို့သည် မတူပါ။ feature ၏ `version` ရွေးချယ်မှုကို `"1.40.2"` CLI ကို သတ်မှတ်ထားသော ဗားရှင်းအဖြစ် ကန့်သတ်ရန် သတ်မှတ်ပါ။ CLI ဗားရှင်းကို feature tag အဖြစ် မသုံးပါနှင့်။ ဤသတ်မှတ်ဗားရှင်းကို ၂၀၂၆ ဒီဇင်ဘာ ၁၀ ရက်တွင် ပြန်လည်မွမ်းမံခဲ့ပြီး၊ အထက်ပါ နိုဝင်ဘာလသုံးသပ်ချက်မှာ ယခင်ကာလအခြေအနေအဖြစ် ဆက်လက်ရှိနေသည်။

သင်တန်း repository တွင် ထုတ်ဝေထားသော Python 3.15/Debian Bookworm ဖွံ့ဖြိုးရေး
image နှင့် Node.js 26 LTS ကို အသုံးပြုထားသည်။ အက်ပ် image များကို သီးခြားစမ်းသပ်ခဲ့သော်လည်း
ဤအချက်က Codespaces သို့မဟုတ် Dev Containers feature အပြည့်အစုံကို တည်ဆောက်နိုင်ကြောင်း အာမမခံပါ။

---

## အဆင့် ၂: feature ကို သင့်အက်ပ်၏ language နှင့် ကိုက်ညီအောင် ပြုလုပ်ခြင်း

အစားထိုးပါ `node` သင့်အက်ပ်အသုံးပြုသည့်အရာဖြင့်

```jsonc
// Python project
"ghcr.io/devcontainers/features/python:1": {},

// .NET project
"ghcr.io/devcontainers/features/dotnet:2": {},

// Java project
"ghcr.io/devcontainers/features/java:1": {},

// Go project
"ghcr.io/devcontainers/features/go:1": {}
```

ထိန်းသိမ်းထားပါ `docker-in-docker` image များကို စက်တွင်းတွင် တည်ဆောက်သည့်အခါ။ သတ်မှတ်ထားသော remote ACR build (`docker.remoteBuild: true`) သည် အခြားရွေးချယ်စရာတစ်ခုဖြစ်သည်။ host အမျိုးအစားတစ်ခုတည်းကြောင့် အမြဲတမ်း စက်တွင်း Docker လိုအပ်သည်ဟု မဆိုလိုပါ။

---

## အဆင့် ၃: ဖွင့်ခြင်း

**VS Code တွင်:**
1. ထည့်သွင်းပါ **Dev Containers** extension ကို။
2. ပရောဂျက်ဖိုင်တွဲကို ဖွင့်ပါ။
3. နှိပ်ပါ **Container ထဲတွင် ပြန်ဖွင့်ရန်** အကြောင်းကြားချက်ပေါ်လာသောအခါ (သို့မဟုတ် run ပါ *Dev Containers: Container ထဲတွင် ပြန်ဖွင့်ရန်*).

**GitHub Codespaces တွင်:**
1. repo ကို GitHub သို့ push လုပ်ပါ။
2. နှိပ်ပါ **Code → Codespaces → main ပေါ်တွင် codespace ဖန်တီးရန်**.
3. container တည်ဆောက်ပြီးသည်အထိ စောင့်ပါ—terminal တွင် azd အသင့်ဖြစ်နေပါမည်။

repository ၏ post-create command က Python package များကို download မလုပ်နိုင်ပါက
TLS handshake မအောင်မြင်ခြင်းကြောင့်ဖြစ်လျှင်၊ သင့် network နှင့် အဖွဲ့အစည်း၏ လမ်းညွှန်ချက်များကို အရင်စစ်ဆေးပါ။
အများသုံး Tsinghua PyPI mirror ကို ယုံကြည်ပြီး အသုံးပြုခွင့်ရှိပါက၊
container configuration ကို မပြောင်းလဲဘဲ container terminal ထဲတွင် command ကို
တစ်ကြိမ် ပြန်လည်ကြိုးစားနိုင်သည် -

```bash
PIP_INDEX_URL=https://pypi.tuna.tsinghua.edu.cn/simple pip3 install --user -r requirements-dev.txt && azd version && az --version
```

ဤနည်းဖြင့် package တောင်းဆိုမှုများကို ပြင်ပအဖွဲ့အစည်း၏ mirror သို့ ပို့ပြီး TLS
အတည်ပြုခြင်းကို ဖွင့်ထားဆဲဖြစ်သည်။ ၎င်းသည် ရွေးချယ်သုံးနိုင်သော ဖြေရှင်းနည်းသာဖြစ်ပြီး မဖြစ်မနေလိုအပ်သည်မဟုတ်ပါ။

---

## အဆင့် ၄: Container အတွင်းမှ Deploy လုပ်ခြင်း

container တွင် azd ကို ကြိုတင်ထည့်သွင်းထားသောကြောင့် ပုံမှန် workflow သည် အဆင်ပြေစွာ အလုပ်လုပ်သည် -

```bash
azd auth login --use-device-code   # device code is handy inside Codespaces
azd up
```

> **ဘာကြောင့် `--use-device-code`?** remote container သို့မဟုတ် Codespace တွင် ပြန်ညွှန်းပေးရန် စက်တွင်း browser မရှိသောကြောင့် device-code login သည် ယုံကြည်စိတ်ချရသောနည်းလမ်းဖြစ်သည်။ ဝင်ရောက်အတည်ပြုရန် code ကို browser tab ထဲတွင် ကူးထည့်ရမည်။

---

## အဖြစ်များသော ပြဿနာများ

| ပြဿနာ | ဖြေရှင်းနည်း |
|---------|-----|
| `azd up` image တည်ဆောက်၍မရခြင်း | ထည့်ပါ `docker-in-docker` feature ကို |
| Codespaces တွင် browser login ရပ်တန့်နေခြင်း | အသုံးပြုပါ `azd auth login --use-device-code` |
| အသင်းဖော်များကြား tool များ ကွဲပြားနေခြင်း | azd feature ၏ `version` ရွေးချယ်မှုမှတစ်ဆင့် CLI ဗားရှင်းကို သတ်မှတ်ပြီး language runtime ဗားရှင်းများကိုလည်း သတ်မှတ်ပါ |
| အက်ပ်ကို browser တွင် မရောက်ရှိနိုင်ခြင်း | port ကို ထည့်ပါ `forwardPorts` |

---

## အနှစ်ချုပ်

- dev container တစ်ခုသည် လူတိုင်းအတွက် သင့် azd toolchain ကို ပြန်လည်ဖန်တီးအသုံးပြုနိုင်စေသည်။
- Dev Container *လုပ်ဆောင်ချက်များမှတစ်ဆင့် azd၊ Azure CLI နှင့် Docker တို့ကို ထည့်ပါ*.
- language feature ကို သင့်အက်ပ်နှင့် ကိုက်ညီစေပြီး `docker-in-docker` container host များအတွက် ထိန်းသိမ်းထားပါ။
- Codespaces အတွင်း လုပ်ဆောင်သည့်အခါ device-code login ကို အသုံးပြုပါ။

---

## 🔗 လမ်းညွှန်

| ဦးတည်ရာ | အရင်းအမြစ် |
|-----------|----------|
| **ယခင်** | [ကိုယ်ပိုင်အက်ပ်ကို ယူဆောင်လာပါ](bring-your-own-app.md) |
| **အခန်းပင်မစာမျက်နှာ** | [အခန်း ၁: အခြေခံနှင့် အမြန်စတင်ခြင်း](README.md) |
| **နောက်အခန်း** | [အခန်း ၂: AI ကို ဦးစားပေးသော ဖွံ့ဖြိုးရေး](../chapter-02-ai-development/README.md) |

## 📖 ဆက်စပ်အရင်းအမြစ်များ

- [တပ်ဆင်ခြင်းနှင့် စတင်သတ်မှတ်ခြင်း](installation.md)
- [Command အမြန်ကိုးကားစာရွက်](../../resources/cheat-sheet.md)
- [Dev Containers ၏ တရားဝင် သတ်မှတ်ချက်](https://containers.dev/)
- [azd Dev Container feature](https://github.com/Azure/azure-dev/tree/main/ext/devcontainer)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->