# نخستین پروژه‌تان - آموزش عملی

**ناوبری فصل:**
- **📚 صفحهٔ اصلی دوره**: [AZD برای مبتدیان](../../README.md)
- **📖 فصل جاری**: فصل ۱ - مبانی و شروع سریع
- **⬅️ قبلی**: [نصب و راه‌اندازی](installation.md)
- **➡️ بعدی**: [اپلیکیشن خودتان را بیاورید](bring-your-own-app.md)
- **🚀 فصل بعدی**: [فصل ۲: توسعه با رویکرد هوش مصنوعی‌محور](../chapter-02-ai-development/microsoft-foundry-integration.md)

## مقدمه

به نخستین پروژهٔ Azure Developer CLI خود خوش آمدید! شما یک اپلیکیشن فهرست کارها را با فرانت‌اند React، ‏API مبتنی بر Node.js و Azure Cosmos DB مستقر خواهید کرد. نام تاریخی قالب حفظ شده است `todo-nodejs-mongo`؛ زیرساخت فعلی آن از Cosmos DB for NoSQL استفاده می‌کند، بنابراین README دانلودشده و `infra/` را بررسی کنید و API پایگاه‌داده را از روی نام حدس نزنید.

> بررسی‌شده بر اساس `azd 1.37.2` و قالب عمومی در نوامبر ۲۰۲۶. مثال‌های زیر از Bash استفاده می‌کنند؛ استخراج JSON نیز به `jq`نیاز دارد. استقرارهای Azure هزینه‌بر هستند و در این بررسی اجرا نشدند.

> **اطلاعیهٔ قالب بایگانی‌شده (2026-12-10):** مخزن‌های خارجی `todo-*` که
> در این راهنمای تاریخی استفاده شده‌اند، اکنون بایگانی شده‌اند. سازگاری وابستگی‌ها و/محیط اجرا
> با آزمون‌های نمونهٔ فعلی این دوره تأیید نشده است. برای یک
> استقرار اولیهٔ به‌روز، از راهنمای
> [کار با API محلی Flask](../../examples/container-app/simple-flask-api/README.md).
> استفاده کنید. دستورهای قالب قدیمی زیر را مسیر پیشنهادی فعلی تلقی نکنید.

## اهداف یادگیری

با تکمیل این آموزش، شما می‌توانید:
- جریان کاری راه‌اندازی پروژهٔ azd با استفاده از قالب‌ها را به‌خوبی اجرا کنید
- ساختار پروژه و فایل‌های پیکربندی Azure Developer CLI را درک کنید
- استقرار کامل اپلیکیشن در Azure را همراه با آماده‌سازی زیرساخت اجرا کنید
- به‌روزرسانی‌های اپلیکیشن و راهبردهای استقرار مجدد را پیاده‌سازی کنید
- چندین محیط را برای توسعه و مرحلهٔ آزمایشی مدیریت کنید
- روش‌های پاک‌سازی منابع و مدیریت هزینه را به‌کار بگیرید

## نتایج یادگیری

پس از پایان، می‌توانید:
- پروژه‌های azd را به‌طور مستقل از قالب‌ها راه‌اندازی و پیکربندی کنید
- ساختار پروژه‌های azd را به‌طور مؤثر بررسی و ویرایش کنید
- اپلیکیشن‌های فول‌استک را با فرمان‌های تکی در Azure مستقر کنید
- مشکلات رایج استقرار و احراز هویت را عیب‌یابی کنید
- چندین محیط Azure را برای مراحل مختلف استقرار مدیریت کنید
- جریان‌های کاری استقرار پیوسته را برای به‌روزرسانی اپلیکیشن پیاده‌سازی کنید

## شروع به کار

### فهرست پیش‌نیازها
- ✅ ‏Azure Developer CLI نصب شده باشد ([راهنمای نصب](installation.md))
- ✅ احراز هویت AZD انجام شده باشد با `azd auth login`
- ✅ ‏Git روی سیستم شما نصب شده باشد
- ✅ ‏Node.js 22 LTS (یا نسخهٔ پشتیبانی‌شده‌ای که قالب دانلودشده نیاز دارد)
- ✅ ‏Visual Studio Code (پیشنهاد می‌شود)

پیش از ادامه، اعتبارسنج راه‌اندازی را از ریشهٔ مخزن اجرا کنید:

**ویندوز:** `./validate-setup.ps1`

**macOS / لینوکس:** `bash ./validate-setup.sh`

### تأیید راه‌اندازی
```bash
# Check azd installation
azd version

# Check AZD authentication
azd auth login --check-status
```

### تأیید اختیاری احراز هویت Azure CLI

```bash
az account show
```

### بررسی نسخهٔ Node.js
```bash
node --version
```

## مرحلهٔ ۱: انتخاب و راه‌اندازی یک قالب

با یک قالب محبوب اپلیکیشن فهرست کارها شروع می‌کنیم که شامل فرانت‌اند React و بک‌اند API مبتنی بر Node.js است.

```bash
# Browse available templates
azd template list

# Initialize the todo app template
mkdir my-first-azd-app
cd my-first-azd-app
azd init --template todo-nodejs-mongo .

# Follow the prompts:
# - Enter an environment name: "dev"
# - Choose a subscription (if you have multiple)
# - Choose a region: "East US 2" (or your preferred region)
```

### چه اتفاقی افتاد؟
- کد قالب را در پوشهٔ محلی شما دانلود کرد
- یک فایل `azure.yaml` با تعریف سرویس‌ها ایجاد کرد
- کد زیرساخت را در پوشهٔ `infra/` راه‌اندازی کرد
- یک پیکربندی محیط ایجاد کرد

## مرحلهٔ ۲: بررسی ساختار پروژه

بیایید آنچه را azd برایمان ایجاد کرده بررسی کنیم:

```bash
# View the project structure
tree /f   # Windows
# or
find . -type f | head -20   # macOS/Linux
```

باید این موارد را ببینید:
```
my-first-azd-app/
├── .azure/
│   ├── config.json              # Selected local environment
│   └── dev/                     # Environment-specific files
├── .devcontainer/               # Development container config
├── .github/workflows/           # GitHub Actions CI/CD
├── .vscode/                     # VS Code settings
├── infra/                       # Infrastructure as code (Bicep)
│   ├── main.bicep              # Main infrastructure template
│   ├── main.parameters.json     # Parameters for deployment
│   └── app/                    # Application infrastructure modules
├── src/
│   ├── api/                    # Node.js backend API
│   │   ├── src/               # API source code
│   │   └── package.json       # Node.js dependencies
│   └── web/                   # React frontend
│       ├── src/               # React source code
│       └── package.json       # React dependencies
├── azure.yaml                  # azd project configuration
└── README.md                   # Project documentation
```

### فایل‌های کلیدی برای شناخت

**azure.yaml** - هستهٔ پروژهٔ azd شما:
```bash
# View the project configuration
cat azure.yaml
```

**infra/main.bicep** - تعریف زیرساخت:
```bash
# View the infrastructure code
head -30 infra/main.bicep
```

## مرحلهٔ ۳: سفارشی‌سازی پروژه (اختیاری)

پیش از استقرار، می‌توانید اپلیکیشن را سفارشی‌سازی کنید:

### تغییر فرانت‌اند
```bash
# Open the React app component
code src/web/src/layout/header.tsx
```

یک تغییر ساده اعمال کنید:
```tsx
// Replace the existing <Text variant="xLarge">ToDo</Text> element
<Text variant="xLarge">My Awesome Todo App</Text>
```

### پیکربندی متغیرهای محیطی
```bash
# Set custom environment variables
azd env set WEBSITE_TITLE "My First AZD App"
azd env set API_VERSION "v1.18"
# View all environment variables
azd env get-values
```

این دو مقدار سفارشی فقط ذخیره‌سازی محلی را نشان می‌دهند. قالب پیش‌فرض از `WEBSITE_TITLE` یا `API_VERSION`استفاده نمی‌کند، بنابراین این مقادیر اپلیکیشن را تغییر نمی‌دهند. ویرایش صریح کد در بالا عنوان نمایش‌داده‌شده را تغییر می‌دهد.

## مرحلهٔ ۴: استقرار در Azure

حالا بخش هیجان‌انگیز ماجراست - همه‌چیز را در Azure مستقر کنید!

```bash
# Deploy infrastructure and application
azd up

# This command will:
# 1. Provision Azure resources (App Service, Cosmos DB, etc.)
# 2. Build your application
# 3. Deploy to the provisioned resources
# 4. Display the application URL
```

### هنگام استقرار چه اتفاقی می‌افتد؟

جریان کار زیرساخت را آماده و بسته‌بندی می‌کند و/کد را مستقر می‌کند. ترتیب دقیق را می‌توان از طریق `workflows.up` در `azure.yaml`سفارشی کرد؛ این قالب ابتدا آماده‌سازی و سپس استقرار را مشخص می‌کند. برای همهٔ قالب‌ها به ترتیب فاز یکسانی تکیه نکنید.

### خروجی مورد انتظار
```
Packaging services (azd package)

SUCCESS: Your up workflow to provision and deploy to Azure completed in 4 minutes 32 seconds.

You can view the resources created under the resource group rg-my-first-azd-app-dev in the Azure portal:
https://portal.azure.com/#@/resource/subscriptions/{subscription-id}/resourceGroups/rg-my-first-azd-app-dev

Navigate to the Todo app at:
https://app-web-abc123def.azurewebsites.net
```

## مرحلهٔ ۵: آزمایش اپلیکیشن

### دسترسی به اپلیکیشن
روی نشانی اینترنتیِ ارائه‌شده در خروجی استقرار کلیک کنید، یا هر زمان آن را دریافت کنید:
```bash
# Get application endpoints
azd show

# Open the application in your browser
azd show --output json | jq -er '.services.web.ingressUrl'
```

### آزمایش اپلیکیشن فهرست کارها
1. **افزودن یک مورد به فهرست** - روی «Add Todo» کلیک کنید و کاری را وارد کنید
2. **علامت‌گذاری به‌عنوان انجام‌شده** - موارد تکمیل‌شده را علامت بزنید
3. **حذف موارد** - مواردی را که دیگر لازم ندارید حذف کنید

### پایش اپلیکیشن
```bash
# Open Azure portal for your resources
azd monitor

# View application logs
azd monitor --logs

# View live metrics
azd monitor --live
```

### ✅ تأیید استقرار

پیش از ادامه، این فهرست سریع را بررسی کنید تا مطمئن شوید همه‌چیز واقعاً کار می‌کند—فرض نکنید «استقرار موفق شد» یعنی «اپلیکیشن کار می‌کند»:

```bash
# 1. Confirm the endpoint exists and is reachable
azd show

# 2. Smoke-test the endpoint (expects HTTP 200)
WEB_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
curl --fail --show-error --location "$WEB_URL"

# 3. Test the API's actual list route (the template has no /health route)
API_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')
curl --fail --show-error "$API_URL/lists"
```

**استقرار زمانی تأیید می‌شود که:**
- ✅ `azd show` یک نشانی اینترنتیِ قابل‌دسترسی را فهرست کند
- ✅ نشانی اینترنتی بدون خطا در مرورگر باز شود
- ✅ قابلیت‌های اصلی کار کنند (افزودن/تکمیل/حذف یک مورد از فهرست)
- ✅ `azd monitor --logs` ورود درخواست‌ها را بدون خطای غیرمنتظره نشان دهد

اگر هرکدام از بررسی‌ها ناموفق بود، به [فصل ۷: عیب‌یابی](../chapter-07-troubleshooting/README.md).

## مرحلهٔ ۶: ایجاد تغییر و استقرار مجدد

بیایید تغییری اعمال کنیم و ببینیم به‌روزرسانی چقدر آسان است:

### تغییر API
```bash
# Edit the API code
code src/api/src/routes/lists.ts
```

یک سرآیند پاسخ سفارشی اضافه کنید:
```javascript
// Find a route handler and add:
res.header('X-Powered-By', 'Azure Developer CLI');
```

### فقط تغییرات کد را مستقر کنید
```bash
# Deploy only the application code (skip infrastructure)
azd deploy

# This is much faster than 'azd up' since infrastructure already exists
```

## مرحلهٔ ۷: مدیریت چندین محیط

یک محیط مرحلهٔ آزمایشی ایجاد کنید تا تغییرات را پیش از محیط عملیاتی آزمایش کنید:

```bash
# Create a new staging environment
azd env new staging

# Deploy to staging
azd up

# Switch back to dev environment
azd env select dev

# List all environments
azd env list
```

### مقایسهٔ محیط‌ها
```bash
# View dev environment
azd env select dev
azd show

# View staging environment  
azd env select staging
azd show
```

## مرحلهٔ ۸: پاک‌سازی منابع

پس از پایان آزمایش، منابع را پاک‌سازی کنید تا از هزینه‌های جاری جلوگیری شود:

```bash
# Review and delete BOTH environments created in this tutorial
azd down --environment dev
azd down --environment staging

# Automation alternative for a selected disposable environment:
# azd down --environment dev --force --purge
# --purge affects supported soft-deleted Azure resources, not local .azure files.
```

## اپلیکیشن کلاسیک در برابر اپلیکیشن هوش مصنوعی‌محور: جریان کار یکسان

همین حالا یک اپلیکیشن وب سنتی مستقر کردید. اما اگر بخواهید به‌جای آن یک اپلیکیشن هوش مصنوعی‌محور مستقر کنید—مثلاً یک اپلیکیشن گفت‌وگو با پشتوانهٔ Microsoft Foundry Models—چه؟

خبر خوب این است: **جریان کار یکسان است.**

| مرحله | اپلیکیشن کلاسیک فهرست کارها | اپلیکیشن گفت‌وگوی هوش مصنوعی |
|------|-----------------|-------------|
| راه‌اندازی (پوشهٔ خالی) | `azd init --template todo-nodejs-mongo .` | `azd init --template azure-search-openai-demo .` |
| احراز هویت | `azd auth login` | `azd auth login` |
| استقرار | `azd up` | `azd up` |
| پایش | `azd monitor` | `azd monitor` |
| پاک‌سازی | `azd down --force --purge` | `azd down --force --purge` |

فرمان‌های چرخهٔ عمر یکسان هستند، اما پیش‌نیازها تفاوت دارند. یک قالب هوش مصنوعی ممکن است به دسترسی مدل، سهمیهٔ منطقه‌ای، ورود داده و پیکربندی‌های بیشتری نیاز داشته باشد. پیش از استقرار، README آن را بخوانید؛ `azd up` نمی‌تواند مجوزها یا سهمیهٔ ازدست‌رفته را فراهم کند.

این اصل بنیادین azd است: **یک جریان کار، هر نوع بار کاری.** مهارت‌هایی که در این آموزش تمرین کردید—راه‌اندازی، استقرار، پایش، استقرار مجدد و پاک‌سازی—به همان اندازه برای اپلیکیشن‌ها و عامل‌های هوش مصنوعی کاربرد دارند.

---

## آنچه آموختید

تبریک! شما با موفقیت:
- ✅ یک پروژهٔ azd را از قالب راه‌اندازی کردید
- ✅ ساختار پروژه و فایل‌های کلیدی را بررسی کردید
- ✅ یک اپلیکیشن فول‌استک را در Azure مستقر کردید
- ✅ تغییرات کد را اعمال و دوباره مستقر کردید
- ✅ چندین محیط را مدیریت کردید
- ✅ منابع را پاک‌سازی کردید

## 🎯 تمرین‌های ارزیابی مهارت

### تمرین ۱: استقرار قالبی دیگر (۱۵ دقیقه)
**هدف**: تسلط بر جریان کاری azd init و استقرار را نشان دهید

```bash
# Try Python + MongoDB stack
mkdir todo-python && cd todo-python
azd init --template todo-python-mongo .
azd up

# Verify deployment
azd show
curl --fail "$(azd show --output json | jq -er '.services.web.ingressUrl')"

# Clean up
azd down --force --purge
```

**معیارهای موفقیت:**
- [ ] اپلیکیشن بدون خطا مستقر شود
- [ ] بتوان به نشانی اینترنتی اپلیکیشن در مرورگر دسترسی داشت
- [ ] اپلیکیشن درست کار کند (افزودن/حذف موارد از فهرست)
- [ ] همهٔ منابع با موفقیت پاک‌سازی شوند

### تمرین ۲: سفارشی‌سازی پیکربندی (۲۰ دقیقه)
**هدف**: تمرین ذخیره‌سازی محلی مقدارهای محیط، بدون اشتباه گرفتن آن با پیکربندی زمان اجرا

```bash
# Return to your original my-first-azd-app directory first

# Create custom environment
azd env new custom-config

# Set custom variables
azd env set APP_TITLE "My Custom Todo App"
azd env set API_VERSION "2.0.0"
azd env set ENABLE_DEBUG "true"

# Verify variables
azd env get-values | grep APP_TITLE

# Check one value exactly; expected: My Custom Todo App
azd env get-value APP_TITLE
```

**معیارهای موفقیت:**
- [ ] محیط سفارشی با موفقیت ایجاد شود
- [ ] متغیرهای محیطی تنظیم و قابل‌بازیابی باشند
- [ ] `azd env get-value APP_TITLE` چاپ کند `My Custom Todo App`
- [ ] بتوان توضیح داد چرا این مقادیر اپلیکیشن پیش‌فرض را تغییر نمی‌دهند، مگر اینکه کد/یا زیرساخت از آن‌ها استفاده کند

### تمرین ۳: جریان کاری چندمحیطی (۲۵ دقیقه)
**هدف**: تسلط بر مدیریت محیط و راهبردهای استقرار

```bash
# Create dev environment
azd env new dev-$(whoami)
azd env set ENVIRONMENT_TYPE dev
azd env set LOG_LEVEL debug
azd up

# Note dev URL
DEV_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
echo "Dev: $DEV_URL"

# Create staging environment
azd env new staging-$(whoami)
azd env set ENVIRONMENT_TYPE staging
azd env set LOG_LEVEL info
azd up

# Note staging URL
STAGING_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
echo "Staging: $STAGING_URL"

# Compare environments
azd env list

# Test both environments
curl --fail "$DEV_URL"
curl --fail "$STAGING_URL"

# Clean up both
azd env select dev-$(whoami) && azd down --force --purge
azd env select staging-$(whoami) && azd down --force --purge
```

**معیارهای موفقیت:**
- [ ] دو محیط با پیکربندی‌های متفاوت ایجاد شوند
- [ ] هر دو محیط با موفقیت مستقر شوند
- [ ] بتوان با استفاده از `azd env select`
- [ ] متغیرهای محیطی بین محیط‌ها متفاوت باشند
- [ ] هر دو محیط با موفقیت پاک‌سازی شوند

## 📊 پیشرفت شما

**زمان صرف‌شده**: ~۶۰ تا ۹۰ دقیقه  
**مهارت‌های کسب‌شده**:
- ✅ راه‌اندازی پروژه بر پایهٔ قالب
- ✅ آماده‌سازی منابع Azure
- ✅ جریان‌های کاری استقرار اپلیکیشن
- ✅ مدیریت محیط
- ✅ مدیریت پیکربندی
- ✅ پاک‌سازی منابع و مدیریت هزینه

**گام بعدی**: آماده‌اید برای [راهنمای پیکربندی](../chapter-03-configuration/configuration.md) تا الگوهای پیشرفتهٔ پیکربندی را بیاموزید!

## عیب‌یابی مشکلات رایج

### خطاهای احراز هویت
```bash
# Re-authenticate with azd (az login does not refresh azd's default credentials)
azd auth login

# Verify the selected environment's subscription
azd env get-value AZURE_SUBSCRIPTION_ID
```

### شکست در استقرار
```bash
# Enable debug logging
azd up --debug

# View application logs in Azure
azd monitor --logs

# For Container Apps, use Azure CLI:
# az containerapp logs show --name <app-name> --resource-group <rg-name> --follow
```

### تداخل نام منابع
```bash
# Use a unique environment name
azd env new dev-$(whoami)-$(date +%s)
```

### درگاه/مشکلات شبکه
```bash
# Check if ports are available
netstat -an | grep :3000
netstat -an | grep :3100
```

## مراحل بعدی

اکنون که نخستین پروژهٔ خود را تکمیل کرده‌اید، این موضوعات پیشرفته را بررسی کنید:

### ۱. سفارشی‌سازی زیرساخت
- [زیرساخت به‌عنوان کد](../chapter-04-infrastructure/provisioning.md)
- [افزودن زیرساخت پایگاه‌داده](../chapter-04-infrastructure/provisioning.md#%EF%B8%8F-database-provisioning)

### ۲. راه‌اندازی CI/CD
- [راهنمای استقرار](../chapter-04-infrastructure/deployment-guide.md) - جریان‌های کاری کامل CI/CD
- [مستندات Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/configure-devops-pipeline) - پیکربندی خط لوله

### ۳. بهترین روش‌های محیط عملیاتی
- [راهنمای استقرار](../chapter-04-infrastructure/deployment-guide.md) - امنیت، کارایی و پایش

### ۴. بررسی قالب‌های بیشتر
```bash
# Browse templates by category
azd template list --filter web
azd template list --filter api
azd template list --filter database

# Try different technology stacks
# Choose ONE in a new empty directory, not all three in the same project
azd init --template todo-python-mongo .
# azd init --template todo-csharp-sql .
# azd init --template todo-java-mongo .
```

## منابع بیشتر

### مطالب آموزشی
- [مستندات Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [مرکز معماری Azure](https://learn.microsoft.com/en-us/azure/architecture/)
- [چارچوب معماری خوش‌ساخت Azure](https://learn.microsoft.com/en-us/azure/well-architected/)

### جامعه و پشتیبانی
- [مخزن GitHub مربوط به Azure Developer CLI](https://github.com/Azure/azure-dev)
- [جامعهٔ توسعه‌دهندگان Azure](https://techcommunity.microsoft.com/t5/azure-developer-community/ct-p/AzureDevCommunity)
- [Stack Overflow - azure-developer-cli](https://stackoverflow.com/questions/tagged/azure-developer-cli)

### قالب‌ها و مثال‌ها
- [گالری رسمی قالب‌ها](https://azure.github.io/awesome-azd/)
- [مشارکت‌های جامعه در قالب‌ها](https://github.com/Azure/awesome-azd)
- [منبع قالب فهرست کارها](https://github.com/Azure-Samples/todo-nodejs-mongo)

---

**برای تکمیل نخستین پروژهٔ azd خود تبریک می‌گوییم!** اکنون آماده‌اید تا با اطمینان اپلیکیشن‌های شگفت‌انگیزی را در Azure بسازید و مستقر کنید.

---

**ناوبری فصل:**
- **📚 صفحهٔ اصلی دوره**: [AZD برای مبتدیان](../../README.md)
- **📖 فصل جاری**: فصل ۱ - مبانی و شروع سریع
- **⬅️ قبلی**: [نصب و راه‌اندازی](installation.md)
- **➡️ بعدی**: [اپلیکیشن خودتان را بیاورید](bring-your-own-app.md)
- **🚀 فصل بعدی**: [فصل ۲: توسعه با رویکرد هوش مصنوعی‌محور](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->