# انسٹالیشن اور سیٹ اپ گائیڈ

**باب کی نیویگیشن:**
- **📚 کورس کا مرکزی صفحہ**: [ابتدائی افراد کے لیے AZD](../../README.md)
- **📖 موجودہ باب**: باب 1 - بنیاد اور فوری آغاز
- **⬅️ پچھلا**: [AZD کی بنیادی باتیں](azd-basics.md)
- **➡️ اگلا**: [آپ کا پہلا پروجیکٹ](first-project.md)
- **🚀 اگلا باب**: [باب 2: AI پر مبنی ترقی](../chapter-02-ai-development/microsoft-foundry-integration.md)

## تعارف

یہ جامع گائیڈ آپ کو Azure Developer CLI انسٹال اور ترتیب دینے کا طریقہ بتائے گی (azd) اپنے سسٹم پر۔ آپ مختلف آپریٹنگ سسٹمز کے لیے انسٹالیشن کے متعدد طریقے، تصدیق کا سیٹ اپ، اور Azure پر تعیناتیوں کے لیے اپنا ترقیاتی ماحول تیار کرنے کی ابتدائی ترتیب سیکھیں گے۔

## سیکھنے کے اہداف

اس سبق کے اختتام تک، آپ یہ کر سکیں گے:
- اپنے آپریٹنگ سسٹم پر Azure Developer CLI کامیابی سے انسٹال کرنا
- متعدد طریقوں سے Azure کے ساتھ تصدیق ترتیب دینا
- ضروری شرائط کے ساتھ اپنا ترقیاتی ماحول سیٹ اپ کرنا
- انسٹالیشن کے مختلف اختیارات اور ہر ایک کے استعمال کا وقت سمجھنا
- انسٹالیشن اور سیٹ اپ کے عام مسائل حل کرنا

## حاصل ہونے والی مہارتیں

اس سبق کو مکمل کرنے کے بعد، آپ یہ کر سکیں گے:
- اپنے پلیٹ فارم کے لیے موزوں طریقے سے azd انسٹال کرنا
- azd auth login کے ذریعے Azure میں تصدیق کرنا
- انسٹالیشن کی تصدیق کرنا اور azd کے بنیادی کمانڈز آزمانا
- بہترین azd استعمال کے لیے اپنا ترقیاتی ماحول ترتیب دینا
- انسٹالیشن کے عام مسائل خود حل کرنا

یہ گائیڈ آپ کے آپریٹنگ سسٹم یا ترقیاتی ماحول سے قطع نظر، آپ کے سسٹم پر Azure Developer CLI انسٹال اور ترتیب دینے میں مدد کرے گی۔

## پیشگی ضروریات

azd انسٹال کرنے سے پہلے، یقینی بنائیں کہ آپ کے پاس یہ موجود ہیں:
- **Azure سبسکرپشن** - [مفت اکاؤنٹ بنائیں](https://azure.microsoft.com/free/)
- **Azure CLI** (اختیاری) - ان مثالوں کے لیے جو واضح طور پر چلاتی ہیں `az`؛ azd الگ سے تصدیق کرتا ہے
- **Git** - ٹیمپلیٹس کلون کرنے اور ورژن کنٹرول کے لیے
- **Docker** (اختیاری) - کنٹینرائزڈ ایپلی کیشنز کے لیے

**باب 2 کا Foundry GA راستہ:** AZD استعمال کریں **1.37.0 یا اس کے بعد کا ورژن**, بنڈل انسٹال کریں `azd ext install microsoft.foundry`کے ساتھ، اور Python استعمال کریں **3.13+** اور موجودہ **uv** میزبانی شدہ ایجنٹ کے نمونے کے لیے۔ اس کا کوڈ تعیناتی موڈ دور سے بلڈ کرتا ہے، اس لیے مقامی Docker بلڈ کی ضرورت نہیں ہوتی۔ Foundry کی اجازتیں، خطے میں ماڈل کی دستیابی، اور کوٹہ پھر بھی درکار ہیں؛ دیکھیں [میزبانی شدہ ایجنٹ کا سیٹ اپ](../chapter-02-ai-development/microsoft-foundry-integration.md#1-prepare-and-initialize).

## انسٹالیشن کے طریقے

### Windows

#### طریقہ 1: Windows Package Manager (تجویز کردہ)
```cmd
winget install microsoft.azd
```

#### طریقہ 2: PowerShell انسٹال اسکرپٹ
```powershell
# Useful when winget is unavailable
powershell -ex AllSigned -c "Invoke-RestMethod 'https://aka.ms/install-azd.ps1' | Invoke-Expression"
```

#### طریقہ 3: Chocolatey
```cmd
choco install azd
```

#### طریقہ 4: دستی انسٹالیشن
1. تازہ ترین ریلیز یہاں سے ڈاؤن لوڈ کریں [GitHub](https://github.com/Azure/azure-dev/releases)
2. یہاں نکالیں `C:\Program Files\azd\`
3. PATH ماحولیاتی متغیر میں شامل کریں

### macOS

#### طریقہ 1: Homebrew (تجویز کردہ)
```bash
brew tap azure/azd
brew install azd
```

#### طریقہ 2: انسٹال اسکرپٹ
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

#### طریقہ 3: دستی انسٹالیشن
اپنے macOS آرکیٹیکچر کے لیے آرکائیو یہاں سے ڈاؤن لوڈ کریں [ریلیز کے اثاثے](https://github.com/Azure/azure-dev/releases)، اسے نکالیں، اور `azd` بائنری کو اپنے `PATH`.

### Linux

#### طریقہ 1: انسٹال اسکرپٹ (تجویز کردہ)
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

#### طریقہ 2: پیکیج مینیجرز

**ریلیز کے اثاثوں سے دستی انسٹالیشن:**
```bash
# Download the latest archive for your Linux architecture from:
# https://github.com/Azure/azure-dev/releases
# Then extract it and add the azd binary to your PATH.
```

### GitHub Codespaces

کچھ Codespaces اور dev container ماحول میں پہلے سے `azd`شامل ہوتا ہے، لیکن اندازہ لگانے کے بجائے اس کی تصدیق کر لیں:

```bash
azd version
```

اگر `azd` موجود نہ ہو، تو ماحول کے معیاری اسکرپٹ سے اسے انسٹال کریں۔

### Docker

```bash
# Run azd in a container
docker run --rm -it -v "$(pwd):/workspace" -w /workspace mcr.microsoft.com/azure-dev-cli-tools:latest

# Create an alias for easier use
alias azd='docker run --rm -it -v "$(pwd):/workspace" -w /workspace mcr.microsoft.com/azure-dev-cli-tools:latest azd'
```

یہ عارضی کنٹینر مختلف رنز کے درمیان لاگ ان کی حالت محفوظ نہیں رکھتا۔ بار بار تعیناتیوں کے لیے، استعمال کریں [dev container سیٹ اپ](dev-containers.md)؛ کنٹینر بلڈز کے لیے کنٹینر کے اندر سے قابل رسائی Docker ڈیمَن بھی درکار ہے۔

## ✅ انسٹالیشن کی تصدیق کریں

انسٹالیشن کے بعد، تصدیق کریں کہ azd درست طور پر کام کر رہا ہے:

```bash
# Check version
azd version

# View help
azd --help

# List available templates
azd template list
```

متوقع آؤٹ پٹ:
```
azd version 1.x.x (commit xxxxxx)
```

**نوٹ**: اصل ورژن نمبر مختلف ہو سکتا ہے۔ تازہ ترین ورژن کے لیے دیکھیں [Azure Developer CLI کی ریلیزز](https://github.com/Azure/azure-dev/releases) .

**✅ انسٹالیشن کی کامیابی کی فہرست:**
- [ ] `azd version` بغیر کسی خرابی کے ورژن نمبر دکھاتا ہے
- [ ] `azd --help` کمانڈ کی دستاویزات دکھاتا ہے
- [ ] `azd template list` دستیاب ٹیمپلیٹس دکھاتا ہے
- [ ] آپ ایک آزمائشی ڈائریکٹری بنا کر یہ چلا سکتے ہیں `azd init` کامیابی سے

**اگر تمام جانچیں کامیاب ہوں، تو آپ آگے بڑھنے کے لیے تیار ہیں [آپ کا پہلا پروجیکٹ](first-project.md)!**

## تصدیق کا سیٹ اپ

### ابتدائی افراد کے لیے تجویز کردہ سیٹ اپ

AZD پر مبنی ورک فلو کے لیے، اس سے سائن ان کریں `azd auth login`.

```bash
# Required for AZD commands such as azd up
azd auth login

# Verify AZD authentication status
azd auth login --check-status
```

Azure CLI سائن اِن صرف اس وقت استعمال کریں جب آپ کورس کے دوران خود `az` کمانڈز چلانے کا ارادہ رکھتے ہوں۔

### Azure CLI کی تصدیق (اختیاری)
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

### آپ کو کون سا سائن اِن طریقہ استعمال کرنا چاہیے؟

- استعمال کریں `azd auth login` اگر آپ ابتدائی AZD راستے پر چل رہے ہیں اور زیادہ تر `azd` کمانڈز چلا رہے ہیں۔
- یہ بھی استعمال کریں `az login` جب آپ Azure CLI کمانڈز چلانا چاہتے ہوں، مثلاً `az account show` یا وسائل کا براہ راست معائنہ کرنا چاہتے ہوں۔
- اگر کسی مشق میں دونوں `azd` اور `az` کمانڈز شامل ہوں، تو شروع میں دونوں سائن اِن کمانڈز ایک بار چلائیں۔

### ڈیوائس کوڈ کے ذریعے تصدیق
اگر آپ ہیڈ لیس سسٹم پر ہیں یا براؤزر میں مسائل پیش آ رہے ہیں:
```bash
azd auth login --use-device-code
```

### سروس پرنسپل (CI/CD)
خودکار ماحول کے لیے:
```bash
azd auth login \
  --client-id "<client-id>" \
  --client-secret "<client-secret>" \
  --tenant-id "<tenant-id>"
```

### اپنے مکمل سیٹ اپ کی توثیق کریں

اگر آپ باب 1 شروع کرنے سے پہلے فوری طور پر تیاری جانچنا چاہتے ہیں:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

## ترتیب

### عالمی ترتیب
```bash
# Set default subscription
azd config set defaults.subscription "<subscription-id>"

# Set default location
azd config set defaults.location eastus2

# View all configuration
azd config show
```

### ماحولیاتی متغیرات
اپنے شیل پروفائل میں شامل کریں (`.bashrc`, `.zshrc`, `.profile`):
```bash
# Azure configuration
export AZURE_SUBSCRIPTION_ID="your-subscription-id"
export AZURE_LOCATION="eastus2"

# Enable diagnostics per command rather than relying on undocumented variables
azd version --debug
```

## IDE کے ساتھ انضمام

### Visual Studio Code
Azure Developer CLI ایکسٹینشن انسٹال کریں:
1. VS Code کھولیں
2. Extensions پر جائیں (Ctrl+Shift+X)
3. "Azure Developer CLI" تلاش کریں
4. ایکسٹینشن انسٹال کریں

خصوصیات:
- azure.yaml کے لیے IntelliSense
- انٹیگریٹڈ ٹرمینل کمانڈز
- ٹیمپلیٹس براؤز کرنا
- تعیناتی کی نگرانی

### GitHub Codespaces
بنائیں `.devcontainer/devcontainer.json`:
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
1. Azure پلگ اِن انسٹال کریں
2. Azure اسناد ترتیب دیں
3. azd کمانڈز کے لیے انٹیگریٹڈ ٹرمینل استعمال کریں

## 🐛 انسٹالیشن کے مسائل کا ازالہ

### عام مسائل

#### اجازت مسترد (Windows)
```powershell
# Run PowerShell as Administrator
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

#### PATH کے مسائل
azd کو دستی طور پر اپنے PATH میں شامل کریں:

**Windows:**
```cmd
setx PATH "%PATH%;C:\Program Files\azd\"
```

**macOS/Linux:**
```bash
echo 'export PATH=$PATH:/usr/local/bin' >> ~/.bashrc
source ~/.bashrc
```

#### نیٹ ورک/پراکسی کے مسائل
```bash
# Configure standard proxy environment variables for the current Bash session
export HTTP_PROXY="http://proxy:8080"
export HTTPS_PROXY="http://proxy:8080"
# Use your organization's trusted CA configuration; do not disable TLS validation.
```

#### ورژن کے تضادات
```bash
# Remove old installations
# Windows: winget uninstall microsoft.azd
# macOS: brew uninstall azd
# Linux: remove the previous azd binary or symlink before reinstalling

# Clean configuration
rm -rf ~/.azd
```

### مزید مدد حاصل کریں
```bash
# Enable debug logging
azd show --debug

# View current configuration
azd config show

# View current deployment status
azd show
```

## azd کو اپ ڈیٹ کرنا

### اپ ڈیٹ کی جانچ
azd نئے ورژن کی دستیابی پر خبردار کرتا ہے، اور آپ اپنے موجودہ بلڈ کی تصدیق اس طرح کر سکتے ہیں:
```bash
azd version
```

### دستی اپ ڈیٹس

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

## 💡 اکثر پوچھے جانے والے سوالات

<details>
<summary><strong>azd اور az CLI میں کیا فرق ہے؟</strong></summary>

**Azure CLI (az)**: Azure کے انفرادی وسائل کے انتظام کا کم سطحی ٹول
- `az webapp create`, `az storage account create`
- ایک وقت میں ایک وسیلہ
- انفراسٹرکچر کے انتظام پر توجہ

**Azure Developer CLI (azd)**: مکمل ایپلی کیشنز کی تعیناتی کے لیے اعلیٰ سطحی ٹول
- `azd up` تمام وسائل کے ساتھ پوری ایپ تعینات کرتا ہے
- ٹیمپلیٹ پر مبنی ورک فلو
- ڈیولپر کی پیداواری صلاحیت پر توجہ

**یہ دونوں الگ الگ ہیں**: azd بطور ڈیفالٹ اپنی تصدیق استعمال کرتا ہے۔ Azure CLI صرف ان کے لیے انسٹال کریں اور سائن اِن کریں `az` کمانڈز، یا واضح طور پر اختیار کریں `azd config set auth.useAzCliAuth true`.
</details>

<details>
<summary><strong>کیا میں موجودہ Azure وسائل کے ساتھ azd استعمال کر سکتا ہوں؟</strong></summary>

جی ہاں! آپ یہ کر سکتے ہیں:
1. موجودہ وسائل کو azd ماحول میں درآمد کرنا
2. اپنے Bicep ٹیمپلیٹس میں موجودہ وسائل کا حوالہ دینا
3. موجودہ انفراسٹرکچر کے ساتھ نئی تعیناتیوں کے لیے azd استعمال کرنا

تفصیلات کے لیے دیکھیں [ترتیب کی گائیڈ](../chapter-03-configuration/configuration.md) .
</details>

<details>
<summary><strong>کیا azd، Azure Government یا Azure China کے ساتھ کام کرتا ہے؟</strong></summary>

جی ہاں، کلاؤڈ ترتیب دیں:
```bash
# Azure Government (azd)
azd config set cloud.name AzureUSGovernment
azd auth login

# Azure China (alternative)
azd config set cloud.name AzureChinaCloud
azd auth login
```

اگر آپ Azure CLI بھی استعمال کرتے ہیں، تو `az cloud set --name ...` کو الگ سے ترتیب دیں۔ ٹیمپلیٹ سروسز اور ماڈلز کی دستیابی کلاؤڈ کے لحاظ سے مختلف ہوتی ہے۔
</details>

<details>
<summary><strong>کیا میں azd کو CI/CD پائپ لائنز میں استعمال کر سکتا ہوں؟</strong></summary>

بالکل! azd خودکاری کے لیے بنایا گیا ہے:
- GitHub Actions انضمام
- Azure DevOps کی معاونت
- سروس پرنسپل کے ذریعے تصدیق
- غیر تعاملی موڈ

CI [تعیناتی گائیڈ](../chapter-04-infrastructure/deployment-guide.md) کے لیے دیکھیں/CD کے طریقے۔
</details>

<details>
<summary><strong>azd استعمال کرنے کی لاگت کیا ہے؟</strong></summary>

azd بذاتِ خود **مکمل طور پر مفت** اور اوپن سورس ہے۔ آپ صرف ان چیزوں کی ادائیگی کرتے ہیں:
- آپ کے تعینات کردہ Azure وسائل
- Azure کے استعمال کے اخراجات (کمپیوٹنگ، اسٹوریج وغیرہ)

استعمال کریں `azd provision --preview` تجویز کردہ وسائل کا معائنہ کرنے کے لیے، پھر ان کے اخراجات کا تخمینہ لگائیں [Azure Pricing Calculator](https://azure.microsoft.com/pricing/calculator/)۔ پیش نظارہ قیمتوں کا حساب نہیں لگاتا۔
</details>

## اگلے مراحل

1. **تصدیق مکمل کریں**: یقینی بنائیں کہ آپ اپنی Azure سبسکرپشن تک رسائی حاصل کر سکتے ہیں
2. **اپنی پہلی تعیناتی آزمائیں**: اس پر عمل کریں [پہلے پروجیکٹ کی گائیڈ](first-project.md)
3. **ٹیمپلیٹس دیکھیں**: دستیاب ٹیمپلیٹس یہاں براؤز کریں `azd template list`
4. **اپنا IDE ترتیب دیں**: اپنا ترقیاتی ماحول سیٹ اپ کریں

## معاونت

اگر آپ کو مسائل پیش آئیں:
- [سرکاری دستاویزات](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [مسائل کی اطلاع دیں](https://github.com/Azure/azure-dev/issues)
- [کمیونٹی مباحثے](https://github.com/Azure/azure-dev/discussions)
- [Azure معاونت](https://azure.microsoft.com/support/)
- [**Azure Agent Skills**](https://skills.sh/microsoft/github-copilot-for-azure) - اپنے ایڈیٹر میں براہ راست Azure کمانڈز سے متعلق رہنمائی حاصل کریں `npx skills add microsoft/github-copilot-for-azure`

---

**باب کی نیویگیشن:**
- **📚 کورس کا مرکزی صفحہ**: [ابتدائی افراد کے لیے AZD](../../README.md)
- **📖 موجودہ باب**: باب 1 - بنیاد اور فوری آغاز
- **⬅️ پچھلا**: [AZD کی بنیادی باتیں](azd-basics.md) 
- **➡️ اگلا**: [آپ کا پہلا پروجیکٹ](first-project.md)
- **🚀 اگلا باب**: [باب 2: AI پر مبنی ترقی](../chapter-02-ai-development/microsoft-foundry-integration.md)

**✅ انسٹالیشن مکمل!** جاری رکھیں [آپ کا پہلا پروجیکٹ](first-project.md) azd کے ساتھ تعمیر شروع کرنے کے لیے۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->