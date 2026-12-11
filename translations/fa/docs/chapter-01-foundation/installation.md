# راهنمای نصب و راه‌اندازی

**راهنمای فصل:**
- **📚 صفحه اصلی دوره**: [AZD برای مبتدیان](../../README.md)
- **📖 فصل فعلی**: فصل ۱ - مبانی و شروع سریع
- **⬅قبلی**: [مبانی AZD](azd-basics.md)
- **➡بعدی**: [اولین پروژه شما](first-project.md)
- **🚀 فصل بعدی**: [فصل ۲: توسعه با رویکرد هوش مصنوعی](../chapter-02-ai-development/microsoft-foundry-integration.md)

## مقدمه

این راهنمای جامع شما را در نصب و پیکربندی Azure Developer CLI (azd) روی سیستم خود همراهی می‌کند. با روش‌های مختلف نصب برای سیستم‌عامل‌های گوناگون، تنظیم احراز هویت و پیکربندی اولیه برای آماده‌سازی محیط توسعه جهت استقرار در Azure آشنا خواهید شد.

## اهداف یادگیری

تا پایان این درس، شما:
- Azure Developer CLI را با موفقیت روی سیستم‌عامل خود نصب خواهید کرد
- احراز هویت در Azure را با روش‌های مختلف پیکربندی خواهید کرد
- محیط توسعه خود را با پیش‌نیازهای لازم راه‌اندازی خواهید کرد
- گزینه‌های مختلف نصب و زمان استفاده از هر یک را خواهید شناخت
- مشکلات رایج نصب و راه‌اندازی را عیب‌یابی خواهید کرد

## دستاوردهای یادگیری

پس از تکمیل این درس، می‌توانید:
- azd را با روش مناسب پلتفرم خود نصب کنید
- با استفاده از azd auth login در Azure احراز هویت کنید
- نصب خود را تأیید و دستورات پایه azd را آزمایش کنید
- محیط توسعه خود را برای استفاده بهینه از azd پیکربندی کنید
- مشکلات رایج نصب را به‌طور مستقل برطرف کنید

این راهنما به شما کمک می‌کند، صرف‌نظر از سیستم‌عامل یا محیط توسعه، Azure Developer CLI را روی سیستم خود نصب و پیکربندی کنید.

## پیش‌نیازها

پیش از نصب azd، مطمئن شوید که موارد زیر را دارید:
- **اشتراک Azure** - [ایجاد حساب رایگان](https://azure.microsoft.com/free/)
- **Azure CLI** (اختیاری) - برای مثال‌هایی که صراحتاً اجرا می‌کنند: `az`؛ azd به‌طور مستقل احراز هویت می‌کند
- **Git** - برای شبیه‌سازی قالب‌ها و کنترل نسخه
- **Docker** (اختیاری) - برای برنامه‌های کانتینری

**مسیر نسخه GA در Foundry برای فصل ۲:** از AZD نسخه **1.37.0 یا جدیدتر**, استفاده کنید، بسته را با دستور زیر نصب کنید: `azd ext install microsoft.foundry`، و از Python نسخه **3.13+** و نسخه فعلی **uv** برای نمونه عامل میزبانی‌شده استفاده کنید. حالت استقرار کد آن از راه دور ساخت را انجام می‌دهد، بنابراین به ساخت محلی Docker نیاز ندارد. مجوزهای Foundry، دسترسی منطقه‌ای به مدل و سهمیه همچنان لازم‌اند؛ رجوع کنید به [راهنمای راه‌اندازی عامل میزبانی‌شده](../chapter-02-ai-development/microsoft-foundry-integration.md#1-prepare-and-initialize).

## روش‌های نصب

### macOS

#### گزینه ۱: Windows Package Manager (توصیه‌شده)
```cmd
winget install microsoft.azd
```

#### گزینه ۲: اسکریپت نصب PowerShell
```powershell
# Useful when winget is unavailable
powershell -ex AllSigned -c "Invoke-RestMethod 'https://aka.ms/install-azd.ps1' | Invoke-Expression"
```

#### گزینه ۳: Chocolatey
```cmd
choco install azd
```

#### گزینه ۴: نصب دستی
1. آخرین نسخه را دانلود کنید از [GitHub](https://github.com/Azure/azure-dev/releases)
2. استخراج کنید در `C:\Program Files\azd\`
3. آن را به متغیر محیطی PATH اضافه کنید

### macOS

#### گزینه ۱: Homebrew (توصیه‌شده)
```bash
brew tap azure/azd
brew install azd
```

#### گزینه ۲: اسکریپت نصب
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

#### گزینه ۳: نصب دستی
فایل فشرده مناسب معماری macOS خود را دانلود کنید از [فایل‌های انتشار](https://github.com/Azure/azure-dev/releases)، آن را استخراج کنید و فایل اجرایی `azd` را اضافه کنید به `PATH`.

### Linux

#### گزینه ۱: اسکریپت نصب (توصیه‌شده)
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

#### گزینه ۲: مدیرهای بسته

**نصب دستی از فایل‌های انتشار:**
```bash
# Download the latest archive for your Linux architecture from:
# https://github.com/Azure/azure-dev/releases
# Then extract it and add the azd binary to your PATH.
```

### GitHub Codespaces

برخی از محیط‌های Codespaces و کانتینر توسعه از قبل شامل این ابزار هستند: `azd`، اما بهتر است به جای فرض کردن، آن را بررسی کنید:

```bash
azd version
```

اگر `azd` موجود نیست، آن را با اسکریپت استاندارد محیط نصب کنید.

### Docker

```bash
# Run azd in a container
docker run --rm -it -v "$(pwd):/workspace" -w /workspace mcr.microsoft.com/azure-dev-cli-tools:latest

# Create an alias for easier use
alias azd='docker run --rm -it -v "$(pwd):/workspace" -w /workspace mcr.microsoft.com/azure-dev-cli-tools:latest azd'
```

این کانتینر موقت وضعیت ورود را بین اجراها حفظ نمی‌کند. برای استقرارهای مکرر، از [راه‌اندازی کانتینر توسعه](dev-containers.md)استفاده کنید؛ ساخت کانتینر نیز به یک Docker daemon نیاز دارد که از داخل کانتینر قابل دسترسی باشد.

## ✅ تأیید نصب

پس از نصب، بررسی کنید که azd به‌درستی کار می‌کند:

```bash
# Check version
azd version

# View help
azd --help

# List available templates
azd template list
```

خروجی مورد انتظار:
```
azd version 1.x.x (commit xxxxxx)
```

**نکته**: شماره نسخه واقعی متفاوت خواهد بود. برای اطلاع از آخرین نسخه، [نسخه‌های Azure Developer CLI](https://github.com/Azure/azure-dev/releases) را بررسی کنید.

**✅ چک‌لیست موفقیت نصب:**
- [ ] `azd version` شماره نسخه را بدون خطا نشان می‌دهد
- [ ] `azd --help` مستندات دستور را نمایش می‌دهد
- [ ] `azd template list` قالب‌های موجود را نشان می‌دهد
- [ ] می‌توانید یک پوشه آزمایشی بسازید و اجرا کنید: `azd init` با موفقیت

**اگر همه بررسی‌ها موفق باشند، آماده رفتن به این بخش هستید: [اولین پروژه شما](first-project.md)!**

## تنظیم احراز هویت

### راه‌اندازی توصیه‌شده برای مبتدیان

برای گردش‌کارهای مبتنی بر AZD، وارد شوید با `azd auth login`.

```bash
# Required for AZD commands such as azd up
azd auth login

# Verify AZD authentication status
azd auth login --check-status
```

تنها زمانی از ورود Azure CLI استفاده کنید که قصد دارید `az` دستورات را خودتان در طول دوره اجرا کنید.

### احراز هویت Azure CLI (اختیاری)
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

### از کدام روش ورود باید استفاده کنید؟

- استفاده کنید از `azd auth login` اگر مسیر مبتدی AZD را دنبال می‌کنید و عمدتاً اجرا می‌کنید `azd` دستورات را.
- همچنین استفاده کنید از `az login` وقتی می‌خواهید دستورات Azure CLI را اجرا کنید، مانند `az account show` یا منابع را مستقیماً بررسی کنید.
- اگر تمرینی شامل هر دو نوع دستور `azd` و `az` است، هر دو دستور ورود را یک بار در ابتدا اجرا کنید.

### احراز هویت با کد دستگاه
اگر روی سیستمی بدون رابط گرافیکی هستید یا با مرورگر مشکل دارید:
```bash
azd auth login --use-device-code
```

### هویت سرویس (CI/CD)
برای محیط‌های خودکار:
```bash
azd auth login \
  --client-id "<client-id>" \
  --client-secret "<client-secret>" \
  --tenant-id "<tenant-id>"
```

### اعتبارسنجی کل راه‌اندازی

اگر پیش از شروع فصل ۱ می‌خواهید آمادگی خود را به‌سرعت بررسی کنید:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

## پیکربندی

### پیکربندی سراسری
```bash
# Set default subscription
azd config set defaults.subscription "<subscription-id>"

# Set default location
azd config set defaults.location eastus2

# View all configuration
azd config show
```

### متغیرهای محیطی
به پروفایل پوسته خود اضافه کنید (`.bashrc`, `.zshrc`, `.profile`):
```bash
# Azure configuration
export AZURE_SUBSCRIPTION_ID="your-subscription-id"
export AZURE_LOCATION="eastus2"

# Enable diagnostics per command rather than relying on undocumented variables
azd version --debug
```

## یکپارچه‌سازی IDE

### Visual Studio Code
افزونه Azure Developer CLI را نصب کنید:
1. VS Code را باز کنید
2. به بخش Extensions بروید (Ctrl+Shift+X)
3. «Azure Developer CLI» را جست‌وجو کنید
4. افزونه را نصب کنید

امکانات:
- IntelliSense برای azure.yaml
- دستورات ترمینال یکپارچه
- مرور قالب‌ها
- نظارت بر استقرار

### GitHub Codespaces
ایجاد کنید یک `.devcontainer/devcontainer.json`:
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
1. افزونه Azure را نصب کنید
2. اطلاعات احراز هویت Azure را پیکربندی کنید
3. برای دستورات azd از ترمینال یکپارچه استفاده کنید

## 🐛 عیب‌یابی نصب

### مشکلات رایج

#### دسترسی رد شد (Windows)
```powershell
# Run PowerShell as Administrator
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

#### مشکلات PATH
azd را به‌صورت دستی به PATH خود اضافه کنید:

**Windows:**
```cmd
setx PATH "%PATH%;C:\Program Files\azd\"
```

**macOS/Linux:**
```bash
echo 'export PATH=$PATH:/usr/local/bin' >> ~/.bashrc
source ~/.bashrc
```

#### مشکلات شبکه/پروکسی
```bash
# Configure standard proxy environment variables for the current Bash session
export HTTP_PROXY="http://proxy:8080"
export HTTPS_PROXY="http://proxy:8080"
# Use your organization's trusted CA configuration; do not disable TLS validation.
```

#### تداخل نسخه‌ها
```bash
# Remove old installations
# Windows: winget uninstall microsoft.azd
# macOS: brew uninstall azd
# Linux: remove the previous azd binary or symlink before reinstalling

# Clean configuration
rm -rf ~/.azd
```

### دریافت راهنمایی بیشتر
```bash
# Enable debug logging
azd show --debug

# View current configuration
azd config show

# View current deployment status
azd show
```

## به‌روزرسانی azd

### بررسی به‌روزرسانی
azd هنگام انتشار نسخه جدیدتر هشدار می‌دهد و می‌توانید نسخه فعلی خود را با دستور زیر تأیید کنید:
```bash
azd version
```

### به‌روزرسانی دستی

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

## 💡 پرسش‌های متداول

<details>
<summary><strong>تفاوت azd و az CLI چیست؟</strong></summary>

**Azure CLI (az)**: ابزاری سطح پایین برای مدیریت منابع جداگانه Azure
- `az webapp create`, `az storage account create`
- مدیریت یک منبع در هر نوبت
- تمرکز بر مدیریت زیرساخت

**Azure Developer CLI (azd)**: ابزاری سطح بالا برای استقرار کامل برنامه‌ها
- `azd up` کل برنامه را همراه با همه منابع مستقر می‌کند
- گردش‌کارهای مبتنی بر قالب
- تمرکز بر بهره‌وری توسعه‌دهندگان

**این دو مستقل هستند**: azd به‌طور پیش‌فرض از احراز هویت خود استفاده می‌کند. Azure CLI را فقط برای اجرای `az` دستورات نصب کنید و وارد آن شوید، یا صراحتاً انتخاب کنید `azd config set auth.useAzCliAuth true`.
</details>

<details>
<summary><strong>آیا می‌توانم از azd با منابع موجود Azure استفاده کنم؟</strong></summary>

بله! می‌توانید:
1. منابع موجود را به محیط‌های azd وارد کنید
2. در قالب‌های Bicep خود به منابع موجود ارجاع دهید
3. از azd برای استقرارهای جدید در کنار زیرساخت موجود استفاده کنید

برای جزئیات به [راهنمای پیکربندی](../chapter-03-configuration/configuration.md) مراجعه کنید.
</details>

<details>
<summary><strong>آیا azd با Azure Government یا Azure China کار می‌کند؟</strong></summary>

بله، ابر را پیکربندی کنید:
```bash
# Azure Government (azd)
azd config set cloud.name AzureUSGovernment
azd auth login

# Azure China (alternative)
azd config set cloud.name AzureChinaCloud
azd auth login
```

اگر از Azure CLI نیز استفاده می‌کنید، پیکربندی کنید `az cloud set --name ...` را به‌صورت جداگانه. سرویس‌های قالب و دسترسی به مدل‌ها در ابرهای مختلف متفاوت‌اند.
</details>

<details>
<summary><strong>آیا می‌توانم از azd در خط لوله CI/CD استفاده کنم؟</strong></summary>

قطعاً! azd برای خودکارسازی طراحی شده است:
- یکپارچه‌سازی با GitHub Actions
- پشتیبانی از Azure DevOps
- احراز هویت هویت سرویس
- حالت غیرتعاملی

برای آشنایی با الگوهای CI به [راهنمای استقرار](../chapter-04-infrastructure/deployment-guide.md) مراجعه کنید/CD.
</details>

<details>
<summary><strong>هزینه استفاده از azd چقدر است؟</strong></summary>

خود azd **کاملاً رایگان** و متن‌باز است. شما فقط برای موارد زیر هزینه می‌پردازید:
- منابع Azure که مستقر می‌کنید
- هزینه‌های مصرف Azure (پردازش، ذخیره‌سازی و غیره)

استفاده کنید از `azd provision --preview` برای بررسی منابع پیشنهادی، سپس هزینه آن‌ها را با [ماشین‌حساب قیمت Azure](https://azure.microsoft.com/pricing/calculator/)برآورد کنید. پیش‌نمایش قیمت‌ها را محاسبه نمی‌کند.
</details>

## گام‌های بعدی

1. **تکمیل احراز هویت**: مطمئن شوید می‌توانید به اشتراک Azure خود دسترسی داشته باشید
2. **اولین استقرار خود را امتحان کنید**: دنبال کنید [راهنمای اولین پروژه](first-project.md)
3. **قالب‌ها را بررسی کنید**: قالب‌های موجود را مرور کنید با `azd template list`
4. **IDE خود را پیکربندی کنید**: محیط توسعه خود را راه‌اندازی کنید

## پشتیبانی

اگر با مشکلی مواجه شدید:
- [مستندات رسمی](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [گزارش مشکلات](https://github.com/Azure/azure-dev/issues)
- [گفت‌وگوهای انجمن](https://github.com/Azure/azure-dev/discussions)
- [پشتیبانی Azure](https://azure.microsoft.com/support/)
- [**Azure Agent Skills**](https://skills.sh/microsoft/github-copilot-for-azure) - راهنمای دستورات Azure را مستقیماً در ویرایشگر خود دریافت کنید با `npx skills add microsoft/github-copilot-for-azure`

---

**راهنمای فصل:**
- **📚 صفحه اصلی دوره**: [AZD برای مبتدیان](../../README.md)
- **📖 فصل فعلی**: فصل ۱ - مبانی و شروع سریع
- **⬅قبلی**: [مبانی AZD](azd-basics.md) 
- **➡بعدی**: [اولین پروژه شما](first-project.md)
- **🚀 فصل بعدی**: [فصل ۲: توسعه با رویکرد هوش مصنوعی](../chapter-02-ai-development/microsoft-foundry-integration.md)

**✅ نصب کامل شد!** ادامه دهید به [اولین پروژه شما](first-project.md) تا ساخت با azd را آغاز کنید.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->