# တပ်ဆင်ခြင်းနှင့် စနစ်ထည့်သွင်းခြင်း လမ်းညွှန်

**အခန်းသို့ သွားရန်:**
- **📚 သင်ခန်းစာ ပင်မစာမျက်နှာ**: [စတင်လေ့လာသူများအတွက် AZD](../../README.md)
- **📖 လက်ရှိအခန်း**: အခန်း ၁ - အခြေခံများနှင့် အမြန်စတင်ခြင်း
- **⬅️ ယခင်**: [AZD အခြေခံများ](azd-basics.md)
- **➡️ နောက်တစ်ခု**: [သင်၏ ပထမဆုံး ပရောဂျက်](first-project.md)
- **🚀 နောက်အခန်း**: [အခန်း ၂: AI ကို ဦးစားပေးသော ဖွံ့ဖြိုးတည်ဆောက်မှု](../chapter-02-ai-development/microsoft-foundry-integration.md)

## မိတ်ဆက်

ဤပြည့်စုံသောလမ်းညွှန်တွင် Azure Developer CLI ကို တပ်ဆင်ပြီး စနစ်ထည့်သွင်းနည်းကို လမ်းညွှန်ပေးပါမည် (azd) ကို သင့်စနစ်တွင် တပ်ဆင်ပုံကို လေ့လာရပါမည်။ မတူညီသော လည်ပတ်မှုစနစ်များအတွက် တပ်ဆင်နည်းအမျိုးမျိုး၊ အထောက်အထားစိစစ်မှု စနစ်ထည့်သွင်းခြင်းနှင့် Azure သို့ ဖြန့်ချိရန်အတွက် ဖွံ့ဖြိုးတည်ဆောက်မှုပတ်ဝန်းကျင်ကို ပြင်ဆင်ပေးမည့် ကနဦးစနစ်ထည့်သွင်းမှုတို့ကို သင်လေ့လာရပါမည်။

## သင်ယူမှု ရည်မှန်းချက်များ

ဤသင်ခန်းစာအဆုံးတွင် သင်သည် အောက်ပါတို့ကို လုပ်ဆောင်နိုင်ပါမည်-
- သင့်လည်ပတ်မှုစနစ်တွင် Azure Developer CLI ကို အောင်မြင်စွာ တပ်ဆင်နိုင်ခြင်း
- နည်းလမ်းအမျိုးမျိုးကို အသုံးပြုပြီး Azure နှင့် အထောက်အထားစိစစ်မှုကို စနစ်ထည့်သွင်းနိုင်ခြင်း
- လိုအပ်သော ကြိုတင်လိုအပ်ချက်များဖြင့် ဖွံ့ဖြိုးတည်ဆောက်မှုပတ်ဝန်းကျင်ကို ပြင်ဆင်နိုင်ခြင်း
- မတူညီသော တပ်ဆင်မှုရွေးချယ်စရာများနှင့် တစ်ခုချင်းစီကို အသုံးပြုရမည့်အချိန်ကို နားလည်ခြင်း
- အဖြစ်များသော တပ်ဆင်မှုနှင့် စနစ်ထည့်သွင်းမှု ပြဿနာများကို ဖြေရှင်းနိုင်ခြင်း

## သင်ယူမှု ရလဒ်များ

ဤသင်ခန်းစာပြီးဆုံးပြီးနောက် အောက်ပါတို့ကို လုပ်ဆောင်နိုင်ပါမည်-
- သင့်ပလက်ဖောင်းအတွက် သင့်လျော်သောနည်းလမ်းဖြင့် azd ကို တပ်ဆင်နိုင်ခြင်း
- azd auth login ကို အသုံးပြုပြီး Azure သို့ အထောက်အထားစိစစ်ဝင်ရောက်နိုင်ခြင်း
- တပ်ဆင်မှုကို အတည်ပြုပြီး အခြေခံ azd ညွှန်ကြားချက်များကို စမ်းသပ်နိုင်ခြင်း
- azd ကို အကောင်းဆုံးအသုံးပြုနိုင်ရန် ဖွံ့ဖြိုးတည်ဆောက်မှုပတ်ဝန်းကျင်ကို စနစ်ထည့်သွင်းနိုင်ခြင်း
- အဖြစ်များသော တပ်ဆင်မှုပြဿနာများကို ကိုယ်တိုင်ဖြေရှင်းနိုင်ခြင်း

ဤလမ်းညွှန်သည် သင့်လည်ပတ်မှုစနစ် သို့မဟုတ် ဖွံ့ဖြိုးတည်ဆောက်မှုပတ်ဝန်းကျင် မည်သို့ပင်ဖြစ်စေ Azure Developer CLI ကို သင့်စနစ်တွင် တပ်ဆင်ပြီး စနစ်ထည့်သွင်းရန် ကူညီပေးပါမည်။

## ကြိုတင်လိုအပ်ချက်များ

azd ကို မတပ်ဆင်မီ အောက်ပါတို့ရှိကြောင်း သေချာပါစေ-
- **Azure စာရင်းသွင်းမှု** - [အခမဲ့အကောင့်တစ်ခု ဖန်တီးရန်](https://azure.microsoft.com/free/)
- **Azure CLI** (ရွေးချယ်နိုင်သည်) - အတိအလင်း အသုံးပြုထားသော နမူနာများအတွက် `az`; azd သည် သီးခြားစီ အထောက်အထားစိစစ်သည်
- **Git** - နမူနာပုံစံများကို ကူးယူခြင်းနှင့် ဗားရှင်းထိန်းချုပ်ခြင်းအတွက်
- **Docker** (ရွေးချယ်နိုင်သည်) - ကွန်တိန်နာအတွင်း အသုံးပြုသည့် အက်ပ်များအတွက်

**အခန်း ၂ Foundry GA လမ်းကြောင်း:** AZD ကို အသုံးပြုပါ **1.37.0 နှင့်အထက်**, အစုအဝေးကို တပ်ဆင်ပါ `azd ext install microsoft.foundry`၊ Python ကိုလည်း အသုံးပြုပါ **3.13+** နှင့် လက်ရှိ **uv** ကို hosted-agent နမူနာအတွက် အသုံးပြုပါ။ ၎င်း၏ code-deployment မုဒ်သည် အဝေးမှ တည်ဆောက်သောကြောင့် စက်တွင်း Docker build မလိုအပ်ပါ။ Foundry ခွင့်ပြုချက်များ၊ ဒေသအလိုက် မော်ဒယ်ရရှိနိုင်မှုနှင့် quota တို့ လိုအပ်နေဆဲဖြစ်သည်။ အသေးစိတ်ကို ကြည့်ရန် [hosted-agent စနစ်ထည့်သွင်းမှု](../chapter-02-ai-development/microsoft-foundry-integration.md#1-prepare-and-initialize).

## တပ်ဆင်နည်းများ

### Windows

#### ရွေးချယ်စရာ ၁: Windows Package Manager (အကြံပြုထားသည်)
```cmd
winget install microsoft.azd
```

#### ရွေးချယ်စရာ ၂: PowerShell တပ်ဆင်မှု Script
```powershell
# Useful when winget is unavailable
powershell -ex AllSigned -c "Invoke-RestMethod 'https://aka.ms/install-azd.ps1' | Invoke-Expression"
```

#### ရွေးချယ်စရာ ၃: Chocolatey
```cmd
choco install azd
```

#### ရွေးချယ်စရာ ၄: ကိုယ်တိုင်တပ်ဆင်ခြင်း
1. နောက်ဆုံးထွက်ဗားရှင်းကို ဤနေရာမှ ဒေါင်းလုဒ်လုပ်ပါ [GitHub](https://github.com/Azure/azure-dev/releases)
2. ဤနေရာသို့ ဖြည်ချပါ `C:\Program Files\azd\`
3. PATH ပတ်ဝန်းကျင်ပြောင်းလဲမှုတွင် ထည့်ပါ

### macOS

#### ရွေးချယ်စရာ ၁: Homebrew (အကြံပြုထားသည်)
```bash
brew tap azure/azd
brew install azd
```

#### ရွေးချယ်စရာ ၂: တပ်ဆင်မှု Script
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

#### ရွေးချယ်စရာ ၃: ကိုယ်တိုင်တပ်ဆင်ခြင်း
သင့် macOS တည်ဆောက်ပုံအတွက် archive ကို ဒေါင်းလုဒ်လုပ်ပါ [ထုတ်ဝေမှုဖိုင်များ](https://github.com/Azure/azure-dev/releases)၊ ၎င်းကို ဖြည်ချပြီး `azd` binary ကို သင့် `PATH`.

### Linux

#### ရွေးချယ်စရာ ၁: တပ်ဆင်မှု Script (အကြံပြုထားသည်)
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

#### ရွေးချယ်စရာ ၂: Package Manager များ

**ထုတ်ဝေမှုဖိုင်များမှ ကိုယ်တိုင်တပ်ဆင်ခြင်း:**
```bash
# Download the latest archive for your Linux architecture from:
# https://github.com/Azure/azure-dev/releases
# Then extract it and add the azd binary to your PATH.
```

### GitHub Codespaces

Codespaces နှင့် dev container ပတ်ဝန်းကျင်အချို့တွင် `azd`ပါဝင်ပြီးသားဖြစ်နိုင်သော်လည်း ထင်မြင်ယူဆမထားဘဲ စစ်ဆေးသင့်သည်-

```bash
azd version
```

မရှိပါက `azd` ပတ်ဝန်းကျင်အတွက် ပုံမှန် script ကို အသုံးပြုပြီး တပ်ဆင်ပါ။

### Docker

```bash
# Run azd in a container
docker run --rm -it -v "$(pwd):/workspace" -w /workspace mcr.microsoft.com/azure-dev-cli-tools:latest

# Create an alias for easier use
alias azd='docker run --rm -it -v "$(pwd):/workspace" -w /workspace mcr.microsoft.com/azure-dev-cli-tools:latest azd'
```

ဤယာယီကွန်တိန်နာသည် လုပ်ဆောင်မှုတစ်ကြိမ်နှင့်တစ်ကြိမ်အကြား ဝင်ရောက်ထားမှုအခြေအနေကို မထိန်းသိမ်းပါ။ ထပ်ခါတလဲလဲ ဖြန့်ချိရန် [dev container စနစ်ထည့်သွင်းမှု](dev-containers.md)ကို အသုံးပြုပါ။ ကွန်တိန်နာတည်ဆောက်မှုများအတွက်လည်း ကွန်တိန်နာအတွင်းမှ အသုံးပြုနိုင်သော Docker daemon လိုအပ်သည်။

## ✅ တပ်ဆင်မှုကို အတည်ပြုပါ

တပ်ဆင်ပြီးနောက် azd မှန်ကန်စွာ အလုပ်လုပ်ကြောင်း အတည်ပြုပါ-

```bash
# Check version
azd version

# View help
azd --help

# List available templates
azd template list
```

မျှော်မှန်းထားသော ရလဒ်-
```
azd version 1.x.x (commit xxxxxx)
```

**မှတ်ချက်**: အမှန်တကယ် ဗားရှင်းနံပါတ်မှာ ကွဲပြားနိုင်သည်။ နောက်ဆုံးထွက်ဗားရှင်းကို စစ်ဆေးရန် [Azure Developer CLI ထုတ်ဝေမှုများ](https://github.com/Azure/azure-dev/releases) ကို ကြည့်ပါ။

**✅ တပ်ဆင်မှု အောင်မြင်ကြောင်း စစ်ဆေးရန် စာရင်း:**
- [ ] `azd version` အမှားမရှိဘဲ ဗားရှင်းနံပါတ်ကို ပြသသည်
- [ ] `azd --help` ညွှန်ကြားချက်ဆိုင်ရာ စာရွက်စာတမ်းကို ပြသသည်
- [ ] `azd template list` ရရှိနိုင်သော နမူနာပုံစံများကို ပြသသည်
- [ ] စမ်းသပ်ရန် လမ်းညွှန်တစ်ခု ဖန်တီးပြီး `azd init` အောင်မြင်စွာ လုပ်ဆောင်နိုင်သည်

**စစ်ဆေးမှုအားလုံး အောင်မြင်ပါက [သင်၏ ပထမဆုံး ပရောဂျက်](first-project.md)!**

## သို့ ဆက်လက်သွားရန် အသင့်ဖြစ်ပါပြီ

### စတင်လေ့လာသူများအတွက် အကြံပြုထားသော စနစ်ထည့်သွင်းမှု

AZD ကို ဦးစားပေးသော လုပ်ငန်းစဉ်များအတွက် `azd auth login`.

```bash
# Required for AZD commands such as azd up
azd auth login

# Verify AZD authentication status
azd auth login --check-status
```

သင်တန်းအတွင်း `az` ညွှန်ကြားချက်များကို ကိုယ်တိုင်လုပ်ဆောင်မည်ဆိုမှသာ Azure CLI ဖြင့် ဝင်ရောက်ပါ။

### Azure CLI အထောက်အထားစိစစ်ခြင်း (ရွေးချယ်နိုင်သည်)
```bash
# Install Azure CLI if not already installed
# Windows: winget install Microsoft.AzureCLI
# macOS: brew install azure-cli
# Linux: see the Azure CLI install docs for your distribution

# Login to Azure
az login

# Verify authentication
az account show
```

### ဘယ်လို ဝင်ရောက်မှုနည်းလမ်းကို သုံးသင့်သလဲ။

- အသုံးပြုပါ `azd auth login` စတင်လေ့လာသူများအတွက် AZD လမ်းကြောင်းအတိုင်း လိုက်လျှောက်ပြီး အဓိကအားဖြင့် `azd` ညွှန်ကြားချက်များကို လုပ်ဆောင်မည်ဆိုပါက။
- ထို့အပြင် `az login` သို့မဟုတ် အရင်းအမြစ်များကို တိုက်ရိုက်စစ်ဆေးခြင်းကဲ့သို့သော Azure CLI ညွှန်ကြားချက်များကို လုပ်ဆောင်လိုပါကလည်း `az account show` ကို အသုံးပြုပါ။
- လေ့ကျင့်ခန်းတစ်ခုတွင် `azd` နှင့် `az` ညွှန်ကြားချက်များ နှစ်မျိုးလုံး ပါဝင်ပါက စတင်ချိန်တွင် ဝင်ရောက်မှုညွှန်ကြားချက်နှစ်ခုလုံးကို တစ်ကြိမ်စီ လုပ်ဆောင်ပါ။

### စက်ပစ္စည်းကုဒ်ဖြင့် အထောက်အထားစိစစ်ခြင်း
ဘရောက်ဇာမရှိသောစနစ်ကို အသုံးပြုနေပါက သို့မဟုတ် ဘရောက်ဇာပြဿနာများရှိပါက-
```bash
azd auth login --use-device-code
```

### Service Principal (CI/CD)
အလိုအလျောက်လုပ်ဆောင်သော ပတ်ဝန်းကျင်များအတွက်-
```bash
azd auth login \
  --client-id "<client-id>" \
  --client-secret "<client-secret>" \
  --tenant-id "<tenant-id>"
```

### စနစ်ထည့်သွင်းမှု အပြည့်အစုံကို အတည်ပြုပါ

အခန်း ၁ ကို မစတင်မီ အဆင်သင့်ဖြစ်မှုကို အမြန်စစ်ဆေးလိုပါက-

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

## ဖွဲ့စည်းမှု

### ကမ္ဘာလုံးဆိုင်ရာ ဖွဲ့စည်းမှု
```bash
# Set default subscription
azd config set defaults.subscription "<subscription-id>"

# Set default location
azd config set defaults.location eastus2

# View all configuration
azd config show
```

### ပတ်ဝန်းကျင်ပြောင်းလဲမှုများ
သင့် shell ပရိုဖိုင်တွင် ထည့်ပါ (`.bashrc`, `.zshrc`, `.profile`):
```bash
# Azure configuration
export AZURE_SUBSCRIPTION_ID="your-subscription-id"
export AZURE_LOCATION="eastus2"

# Enable diagnostics per command rather than relying on undocumented variables
azd version --debug
```

## IDE နှင့် ပေါင်းစည်းခြင်း

### Visual Studio Code
Azure Developer CLI extension ကို တပ်ဆင်ပါ-
1. VS Code ကို ဖွင့်ပါ
2. Extensions သို့ သွားပါ (Ctrl+Shift+X)
3. "Azure Developer CLI" ကို ရှာပါ
4. extension ကို တပ်ဆင်ပါ

လုပ်ဆောင်ချက်များ-
- azure.yaml အတွက် IntelliSense
- ပေါင်းစပ်ထားသော terminal ညွှန်ကြားချက်များ
- နမူနာပုံစံများကို ရှာဖွေခြင်း
- ဖြန့်ချိမှုကို စောင့်ကြည့်ခြင်း

### GitHub Codespaces
ဖန်တီးပါ `.devcontainer/devcontainer.json`:
```json
{
  "name": "Azure Developer CLI",
  "image": "mcr.microsoft.com/devcontainers/base:ubuntu",
  "features": {
    "ghcr.io/azure/azure-dev/azd:latest": {}
  },
  "postCreateCommand": "azd version"
}
```

### IntelliJ/JetBrains
1. Azure plugin ကို တပ်ဆင်ပါ
2. Azure အထောက်အထားများကို စနစ်ထည့်သွင်းပါ
3. azd ညွှန်ကြားချက်များအတွက် ပေါင်းစပ်ထားသော terminal ကို အသုံးပြုပါ

## 🐛 တပ်ဆင်မှု ပြဿနာဖြေရှင်းခြင်း

### အဖြစ်များသော ပြဿနာများ

#### ခွင့်ပြုချက်မရှိပါ (Windows)
```powershell
# Run PowerShell as Administrator
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

#### PATH ပြဿနာများ
azd ကို သင့် PATH တွင် ကိုယ်တိုင်ထည့်ပါ-

**Windows:**
```cmd
setx PATH "%PATH%;C:\Program Files\azd\"
```

**macOS/Linux:**
```bash
echo 'export PATH=$PATH:/usr/local/bin' >> ~/.bashrc
source ~/.bashrc
```

#### ကွန်ရက်/Proxy ပြဿနာများ
```bash
# Configure standard proxy environment variables for the current Bash session
export HTTP_PROXY="http://proxy:8080"
export HTTPS_PROXY="http://proxy:8080"
# Use your organization's trusted CA configuration; do not disable TLS validation.
```

#### ဗားရှင်း ကွဲလွဲမှုများ
```bash
# Remove old installations
# Windows: winget uninstall microsoft.azd
# macOS: brew uninstall azd
# Linux: remove the previous azd binary or symlink before reinstalling

# Clean configuration
rm -rf ~/.azd
```

### အကူအညီ ထပ်မံရယူရန်
```bash
# Enable debug logging
azd show --debug

# View current configuration
azd config show

# View current deployment status
azd show
```

## azd ကို အပ်ဒိတ်လုပ်ခြင်း

### အပ်ဒိတ် ရှိမရှိ စစ်ဆေးခြင်း
ဗားရှင်းအသစ်ထွက်လာသည့်အခါ azd က သတိပေးမည်ဖြစ်ပြီး လက်ရှိ build ကို အောက်ပါအတိုင်း အတည်ပြုနိုင်သည်-
```bash
azd version
```

### ကိုယ်တိုင် အပ်ဒိတ်လုပ်ခြင်း

**Windows (winget):**
```cmd
winget upgrade microsoft.azd
```

**macOS (Homebrew):**
```bash
brew upgrade azd
```

**Linux:**
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

## 💡 မကြာခဏ မေးလေ့ရှိသော မေးခွန်းများ

<details>
<summary><strong>azd နှင့် az CLI ကွာခြားချက်က ဘာလဲ။</strong></summary>

**Azure CLI (az)**: Azure အရင်းအမြစ်တစ်ခုချင်းစီကို စီမံခန့်ခွဲရန် အဆင့်နိမ့်ကိရိယာ
- `az webapp create`, `az storage account create`
- တစ်ကြိမ်လျှင် အရင်းအမြစ်တစ်ခု
- အခြေခံအဆောက်အအုံ စီမံခန့်ခွဲမှုကို အဓိကထားသည်

**Azure Developer CLI (azd)**: အက်ပ်တစ်ခုလုံးကို ဖြန့်ချိရန် အဆင့်မြင့်ကိရိယာ
- `azd up` အရင်းအမြစ်အားလုံးနှင့်တကွ အက်ပ်တစ်ခုလုံးကို ဖြန့်ချိသည်
- နမူနာပုံစံအခြေပြု လုပ်ငန်းစဉ်များ
- ဖွံ့ဖြိုးတည်ဆောက်သူ၏ စွမ်းဆောင်ရည်ကို အဓိကထားသည်

**၎င်းတို့သည် သီးခြားစီဖြစ်သည်**: azd သည် ပုံမှန်အားဖြင့် ၎င်း၏ကိုယ်ပိုင် အထောက်အထားစိစစ်မှုကို အသုံးပြုသည်။ `az` ညွှန်ကြားချက်များအတွက်သာ Azure CLI ကို တပ်ဆင်ပြီး ဝင်ရောက်ပါ၊ သို့မဟုတ် အတိအလင်း ရွေးချယ်အသုံးပြုပါ `azd config set auth.useAzCliAuth true`.
</details>

<details>
<summary><strong>ရှိပြီးသား Azure အရင်းအမြစ်များနှင့်အတူ azd ကို သုံးနိုင်သလား။</strong></summary>

ရပါတယ်! အောက်ပါတို့ကို လုပ်ဆောင်နိုင်သည်-
1. ရှိပြီးသား အရင်းအမြစ်များကို azd ပတ်ဝန်းကျင်များထဲသို့ ထည့်သွင်းခြင်း
2. သင့် Bicep နမူနာပုံစံများတွင် ရှိပြီးသား အရင်းအမြစ်များကို ရည်ညွှန်းအသုံးပြုခြင်း
3. ရှိပြီးသား အခြေခံအဆောက်အအုံနှင့်အတူ ဖြန့်ချိမှုအသစ်များအတွက် azd ကို အသုံးပြုခြင်း

အသေးစိတ်ကို ကြည့်ရန် [ဖွဲ့စည်းမှု လမ်းညွှန်](../chapter-03-configuration/configuration.md) ကို ကြည့်ပါ။
</details>

<details>
<summary><strong>Azure Government သို့မဟုတ် Azure China တွင် azd အလုပ်လုပ်သလား။</strong></summary>

အလုပ်လုပ်သည်၊ cloud ကို စနစ်ထည့်သွင်းပါ-
```bash
# Azure Government (azd)
azd config set cloud.name AzureUSGovernment
azd auth login

# Azure China (alternative)
azd config set cloud.name AzureChinaCloud
azd auth login
```

Azure CLI ကိုလည်း အသုံးပြုပါက `az cloud set --name ...` ကို သီးခြားစီ စနစ်ထည့်သွင်းပါ။ နမူနာပုံစံဝန်ဆောင်မှုများနှင့် မော်ဒယ်ရရှိနိုင်မှုသည် cloud အလိုက် ကွဲပြားသည်။
</details>

<details>
<summary><strong>CI/CD pipeline များတွင် azd ကို အသုံးပြုနိုင်သလား။</strong></summary>

အမှန်ပင် အသုံးပြုနိုင်သည်! azd ကို အလိုအလျောက်လုပ်ဆောင်မှုအတွက် ဒီဇိုင်းထုတ်ထားသည်-
- GitHub Actions နှင့် ပေါင်းစည်းနိုင်ခြင်း
- Azure DevOps ကို ပံ့ပိုးခြင်း
- Service principal ဖြင့် အထောက်အထားစိစစ်ခြင်း
- အသုံးပြုသူနှင့် အပြန်အလှန်တုံ့ပြန်မှုမလိုသော မုဒ်

ကြည့်ရန် [ဖြန့်ချိမှု လမ်းညွှန်](../chapter-04-infrastructure/deployment-guide.md) CI/CD ပုံစံများအတွက်။
</details>

<details>
<summary><strong>azd ကို အသုံးပြုရန် ကုန်ကျစရိတ် ဘယ်လောက်ရှိသလဲ။</strong></summary>

azd ကိုယ်တိုင်က **လုံးဝ အခမဲ့** ဖြစ်ပြီး open-source ဖြစ်သည်။ သင်ပေးချေရမည့်အရာများမှာ-
- သင် ဖြန့်ချိသော Azure အရင်းအမြစ်များ
- Azure အသုံးပြုမှု ကုန်ကျစရိတ်များ (ကွန်ပျူတာအသုံးပြုမှု၊ သိုလှောင်မှု စသည်တို့)

အသုံးပြုပါ `azd provision --preview` အဆိုပြုထားသော အရင်းအမြစ်များကို စစ်ဆေးရန်၊ ထို့နောက် ၎င်းတို့၏ ကုန်ကျစရိတ်ကို [Azure ဈေးနှုန်းတွက်ချက်စက်](https://azure.microsoft.com/pricing/calculator/)ဖြင့် ခန့်မှန်းပါ။ အစမ်းကြည့်ရှုမှုတွင် ဈေးနှုန်းကို မတွက်ချက်ပါ။
</details>

## နောက်တစ်ဆင့်များ

1. **အထောက်အထားစိစစ်မှုကို ပြီးမြောက်အောင်လုပ်ပါ**: သင့် Azure စာရင်းသွင်းမှုကို ဝင်ရောက်အသုံးပြုနိုင်ကြောင်း သေချာပါစေ
2. **သင်၏ ပထမဆုံး ဖြန့်ချိမှုကို စမ်းကြည့်ပါ**: ဤလမ်းညွှန်အတိုင်း လိုက်လုပ်ပါ [ပထမဆုံး ပရောဂျက် လမ်းညွှန်](first-project.md)
3. **နမူနာပုံစံများကို စူးစမ်းလေ့လာပါ**: အောက်ပါတို့ဖြင့် ရရှိနိုင်သော နမူနာပုံစံများကို ရှာဖွေပါ `azd template list`
4. **သင့် IDE ကို စနစ်ထည့်သွင်းပါ**: သင့်ဖွံ့ဖြိုးတည်ဆောက်မှုပတ်ဝန်းကျင်ကို ပြင်ဆင်ပါ

## အကူအညီ

ပြဿနာများ ကြုံတွေ့ပါက-
- [တရားဝင် စာရွက်စာတမ်းများ](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [ပြဿနာများကို တင်ပြရန်](https://github.com/Azure/azure-dev/issues)
- [အသိုင်းအဝိုင်း ဆွေးနွေးမှုများ](https://github.com/Azure/azure-dev/discussions)
- [Azure ပံ့ပိုးမှု](https://azure.microsoft.com/support/)
- [**Azure Agent Skills**](https://skills.sh/microsoft/github-copilot-for-azure) - သင့်တည်းဖြတ်ကိရိယာအတွင်း Azure ညွှန်ကြားချက်ဆိုင်ရာ လမ်းညွှန်ချက်များကို တိုက်ရိုက်ရယူပါ `npx skills add microsoft/github-copilot-for-azure`

---

**အခန်းသို့ သွားရန်:**
- **📚 သင်ခန်းစာ ပင်မစာမျက်နှာ**: [စတင်လေ့လာသူများအတွက် AZD](../../README.md)
- **📖 လက်ရှိအခန်း**: အခန်း ၁ - အခြေခံများနှင့် အမြန်စတင်ခြင်း
- **⬅️ ယခင်**: [AZD အခြေခံများ](azd-basics.md) 
- **➡️ နောက်တစ်ခု**: [သင်၏ ပထမဆုံး ပရောဂျက်](first-project.md)
- **🚀 နောက်အခန်း**: [အခန်း ၂: AI ကို ဦးစားပေးသော ဖွံ့ဖြိုးတည်ဆောက်မှု](../chapter-02-ai-development/microsoft-foundry-integration.md)

**✅ တပ်ဆင်မှု ပြီးပါပြီ!** ဆက်သွားရန် [သင်၏ ပထမဆုံး ပရောဂျက်](first-project.md) ကိုသွားပြီး azd ဖြင့် စတင်တည်ဆောက်ပါ။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->