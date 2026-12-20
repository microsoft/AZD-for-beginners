# مبانی AZD - مفاهیم اصلی و اصول پایه

**پیمایش فصل:**
- **📚 صفحهٔ اصلی دوره**: [AZD برای مبتدیان](../../README.md)
- **📖 فصل جاری**: فصل ۱ - مبانی و شروع سریع
- **⬅️ قبلی**: [نمای کلی دوره](../../README.md#-chapter-1-foundation--quick-start)
- **➡️ بعدی**: [نصب و راه‌اندازی](installation.md)
- **🚀 فصل بعدی**: [فصل ۲: توسعه با رویکرد هوش مصنوعی‌محور](../chapter-02-ai-development/microsoft-foundry-integration.md)

## مقدمه

> بازبینی‌شده بر اساس `azd 1.37.2` (نوامبر ۲۰۲۶). دستورهای Bash از جای‌نگهدارهایی استفاده می‌کنند که باید آن‌ها را جایگزین کنید. جریان‌های کاری قالب از `.` برای مقداردهی اولیه به پوشهٔ فعلی استفاده می‌کنند؛ اگر آرگومان پوشه ارائه نشود، مقداردهی اولیهٔ قالب یک زیردایرکتوری ایجاد می‌کند و دایرکتوری کاری پوستهٔ شما را تغییر نمی‌دهد. قطعه‌کدهای پیشرفته جنبهٔ نمایشی دارند و پروژه‌های کامل نیستند.

این درس شما را با Azure Developer CLI آشنا می‌کند (azd)، ابزاری قدرتمند برای خط فرمان که مسیر شما را از توسعهٔ محلی تا استقرار در Azure سرعت می‌بخشد. مفاهیم بنیادی و قابلیت‌های اصلی را می‌آموزید و با نحوهٔ ساده‌سازی استقرار برنامه‌های بومی ابر به‌کمک azd آشنا می‌شوید.

## اهداف یادگیری

در پایان این درس، شما می‌توانید:
- درک کنید Azure Developer CLI چیست و هدف اصلی آن کدام است
- مفاهیم اصلی قالب‌ها، محیط‌ها و سرویس‌ها را بیاموزید
- قابلیت‌های کلیدی، از جمله توسعهٔ مبتنی بر قالب و زیرساخت به‌عنوان کد را بررسی کنید
- ساختار پروژه و جریان کاری azd را درک کنید
- برای نصب و پیکربندی azd در محیط توسعهٔ خود آماده شوید

## دستاوردهای یادگیری

پس از تکمیل این درس، می‌توانید:
- نقش azd را در جریان‌های کاری مدرن توسعهٔ ابری توضیح دهید
- اجزای ساختار یک پروژهٔ azd را شناسایی کنید
- شرح دهید قالب‌ها، محیط‌ها و سرویس‌ها چگونه با یکدیگر کار می‌کنند
- مزایای زیرساخت به‌عنوان کد با azd را درک کنید
- دستورهای مختلف azd و کاربردهایشان را تشخیص دهید

## Azure Developer CLI چیست (azd)?

Azure Developer CLI (azd) ابزاری برای خط فرمان است که برای سرعت‌بخشیدن به مسیر شما از توسعهٔ محلی تا استقرار در Azure طراحی شده است. این ابزار فرایند ساخت، استقرار و مدیریت برنامه‌های بومی ابر در Azure را ساده می‌کند.

### با azd چه چیزهایی می‌توانید مستقر کنید؟

azd از طیف گسترده‌ای از بارهای کاری پشتیبانی می‌کند و این فهرست همچنان در حال گسترش است. امروزه می‌توانید از azd برای استقرار موارد زیر استفاده کنید:

| نوع بار کاری | نمونه‌ها | جریان کاری یکسان؟ |
|---------------|----------|----------------|
| **برنامه‌های سنتی** | برنامه‌های وب، APIهای REST، وب‌سایت‌های ایستا | ✅ `azd up` |
| **سرویس‌ها و ریزخدمات** | Container Apps، Function Apps، پشتیبان‌های چندسرویسی | ✅ `azd up` |
| **برنامه‌های مجهز به هوش مصنوعی** | برنامه‌های گفت‌وگو با مدل‌های Microsoft Foundry، راهکارهای RAG با AI Search | ✅ `azd up` |
| **عامل‌های هوشمند** | عامل‌های میزبانی‌شده در Foundry، هماهنگی‌های چندعاملی | ✅ `azd up` |

نکتهٔ کلیدی این است که **چرخهٔ عمر azd، صرف‌نظر از چیزی که مستقر می‌کنید، یکسان می‌ماند**. یک پروژه را مقداردهی اولیه می‌کنید، زیرساخت را فراهم می‌کنید، کد خود را مستقر می‌کنید، برنامه‌تان را پایش می‌کنید و منابع را پاک‌سازی می‌کنید؛ چه یک وب‌سایت ساده باشد و چه یک عامل هوش مصنوعی پیشرفته.

این پیوستگی عمدی است. azd قابلیت‌های هوش مصنوعی را نوع دیگری از سرویسی می‌داند که برنامهٔ شما می‌تواند از آن استفاده کند، نه چیزی اساساً متفاوت. از دیدگاه azd، نقطهٔ پایانی گفت‌وگویی که مدل‌های Microsoft Foundry پشتیبان آن هستند، فقط سرویس دیگری برای پیکربندی و استقرار است.

### 🎯 چرا از AZD استفاده کنیم؟ مقایسه‌ای واقعی

بیایید استقرار یک برنامهٔ وب ساده با پایگاه داده را مقایسه کنیم:

#### ❌ بدون AZD: استقرار دستی در Azure (بیش از ۳۰ دقیقه)

**مقایسهٔ نمایشی با Bash، نه یک پروژهٔ آغازین قابل اجرا.** این فرض می‌کند کد برنامه از قبل وجود دارد، نام منابع یکتا هستند، احراز هویت Azure CLI انجام شده و هر افزونهٔ CLI موردنیاز نصب شده است. برای مسیر سرتاسریِ پشتیبانی‌شده، از تمرین قالب در ادامه استفاده کنید.

```bash
# Step 1: Create resource group
az group create --name myapp-rg --location eastus

# Step 2: Create App Service Plan
az appservice plan create --name myapp-plan \
  --resource-group myapp-rg \
  --sku B1 --is-linux

# Step 3: Create Web App
az webapp create --name myapp-web-unique123 \
  --resource-group myapp-rg \
  --plan myapp-plan \
  --runtime "NODE:22-lts"

# Step 4: Create Cosmos DB account (10-15 minutes)
az cosmosdb create --name myapp-cosmos-unique123 \
  --resource-group myapp-rg \
  --kind MongoDB

# Step 5: Create database
az cosmosdb mongodb database create \
  --account-name myapp-cosmos-unique123 \
  --resource-group myapp-rg \
  --name tododb

# Step 6: Create collection
az cosmosdb mongodb collection create \
  --account-name myapp-cosmos-unique123 \
  --resource-group myapp-rg \
  --database-name tododb \
  --name todos

# Step 7: Get connection string
CONN_STR=$(az cosmosdb keys list \
  --name myapp-cosmos-unique123 \
  --resource-group myapp-rg \
  --type connection-strings \
  --query "connectionStrings[0].connectionString" -o tsv)

# Step 8: Configure app settings
az webapp config appsettings set \
  --name myapp-web-unique123 \
  --resource-group myapp-rg \
  --settings MONGODB_URI="$CONN_STR"

# Step 9: Enable logging
az webapp log config --name myapp-web-unique123 \
  --resource-group myapp-rg \
  --application-logging filesystem \
  --detailed-error-messages true

# Step 10: Set up Application Insights
az monitor app-insights component create \
  --app myapp-insights \
  --location eastus \
  --resource-group myapp-rg

# Step 11: Link App Insights to Web App
INSTRUMENTATION_KEY=$(az monitor app-insights component show \
  --app myapp-insights \
  --resource-group myapp-rg \
  --query "instrumentationKey" -o tsv)

az webapp config appsettings set \
  --name myapp-web-unique123 \
  --resource-group myapp-rg \
  --settings APPINSIGHTS_INSTRUMENTATIONKEY="$INSTRUMENTATION_KEY"

# Step 12: Build application locally
npm install
npm run build

# Step 13: Create deployment package
zip -r app.zip . -x "*.git*" "node_modules/*"

# Step 14: Deploy application
az webapp deployment source config-zip \
  --resource-group myapp-rg \
  --name myapp-web-unique123 \
  --src app.zip

# Step 15: Wait and pray it works 🙏
# (No automated validation, manual testing required)
```

**مشکلات:**
- ❌ بیش از ۱۵ دستور که باید به خاطر بسپارید و به‌ترتیب اجرا کنید
- ❌ ۳۰ تا ۴۵ دقیقه کار دستی
- ❌ احتمال بالای بروز خطا (غلط‌های تایپی، پارامترهای نادرست)
- ❌ اعتبارنامه‌ها نیازمند مدیریت صریح هستند؛ گزارش‌های اشکال‌زدایی و ثبت فرمان‌های پوسته می‌توانند آن‌ها را افشا کنند
- ❌ اگر مشکلی پیش بیاید، بازگردانی خودکار وجود ندارد
- ❌ تکرار فرایند برای اعضای تیم دشوار است
- ❌ هر بار متفاوت است (غیرقابل تکرار)

#### ✅ با AZD: استقرار خودکار (۵ دستور، ۱۰ تا ۱۵ دقیقه)

```bash
# Step 1: Initialize from template
azd init --template todo-nodejs-mongo .

# Step 2: Authenticate
azd auth login

# Step 3: Select the environment created during init
azd env select dev

# Step 4: Preview changes (optional but recommended)
azd provision --preview

# Step 5: Deploy everything
azd up

# ✨ Done! Everything is deployed, configured, and monitored
```

**مزایا:**
- ✅ **۵ دستور** در برابر بیش از ۱۵ گام دستی
- ✅ **۱۰ تا ۱۵ دقیقه** زمان کل (بیشتر صرف انتظار برای Azure می‌شود)
- ✅ **خطاهای دستی کمتر** - جریان کاری سازگار و مبتنی بر قالب
- ✅ **مدیریت امن اسرار** - بسیاری از قالب‌ها از ذخیره‌سازی اسرارِ مدیریت‌شده توسط Azure استفاده می‌کنند
- ✅ **استقرارهای تکرارپذیر** - جریان کاری در هر بار یکسان است
- ✅ **تعریف‌های زیرساخت تکرارپذیر** - وابسته به سهمیه‌ها، دسترس‌پذیری منطقه و نسخه‌های قالب است
- ✅ **آماده برای تیم** - هر کسی می‌تواند با همان دستورها استقرار دهد
- ✅ **زیرساخت به‌عنوان کد** - قالب‌های Bicep تحت کنترل نسخه
- ✅ **پایش تعریف‌شده در قالب** - در صورت گنجانده‌شدن در قالب، Application Insights

### زمان و قابلیت اطمینان

زمان‌های بالا برآورد هستند، نه نتایج معیارسنجی. azd تعداد دستورهایی را که باید هماهنگ کنید کاهش می‌دهد، اما مدت استقرار را تضمین نمی‌کند، خطاها را از بین نمی‌برد یا بازگردانی خودکار برنامه و/پایگاه داده را فراهم نمی‌کند. نسخه‌های کاری خود را در کنترل منبع نگه دارید و رویه‌های بازیابی را آزمایش کنید.

## مفاهیم اصلی

### قالب‌ها
قالب‌ها پایه و اساس azd هستند. آن‌ها شامل موارد زیر می‌شوند:
- **کد برنامه** - کد منبع و وابستگی‌های شما
- **تعریف‌های زیرساخت** - منابع Azure که با Bicep یا Terraform تعریف شده‌اند
- **فایل‌های پیکربندی** - تنظیمات و متغیرهای محیطی
- **اسکریپت‌های استقرار** - جریان‌های کاری خودکار استقرار

### محیط‌ها
محیط‌ها نشان‌دهندهٔ مقصدهای مختلف استقرار هستند:
- **توسعه** - برای آزمایش و توسعه
- **مرحلهٔ پیش‌تولید** - محیط پیش از تولید
- **تولید** - محیط زندهٔ تولید

هر محیط موارد زیر را به‌طور مستقل نگه می‌دارد:
- نام و مقادیر محیط؛ جداسازی منابع به قالب زیرساخت بستگی دارد
- تنظیمات پیکربندی
- وضعیت استقرار

### سرویس‌ها
سرویس‌ها در `azure.yaml` اجزای قابل‌استقرار برنامه را توصیف می‌کنند:
- **فرانت‌اند** - برنامه‌های وب، SPAها
- **بک‌اند** - APIها، ریزخدمات

پایگاه‌های داده و فضای ذخیره‌سازی معمولاً به‌عنوان منابع زیرساخت فراهم می‌شوند، نه میزبان‌های سرویسِ ساختگی مانند `host: postgres`.

## قابلیت‌های کلیدی

### ۱. توسعهٔ مبتنی بر قالب
```bash
# Browse available templates
azd template list

# Initialize from a template
azd init --template "<template-name>" .
```

### ۲. زیرساخت به‌عنوان کد
- **Bicep** - زبان اختصاصی دامنهٔ Azure
- **Terraform** - ابزار زیرساخت چندابری
- Bicep به قالب‌های ARM تبدیل می‌شود؛ JSON خام ARM یک قابلیت داخلی جداگانه نیست `infra.provider`.

### ۳. جریان‌های کاری یکپارچه
```bash
# Complete deployment workflow
azd up            # Provision + Deploy this is hands off for first time setup

# 🧪 NEW: Preview infrastructure changes before deployment (SAFE)
azd provision --preview    # Simulate infrastructure deployment without making changes

azd provision     # Create Azure resources if you update the infrastructure use this
azd deploy        # Deploy application code or redeploy application code once update
azd down          # Clean up resources
```

#### 🛡️ برنامه‌ریزی ایمن زیرساخت با پیش‌نمایش
دستور `azd provision --preview` برای استقرارهای ایمن تحولی بزرگ است:
- **تحلیل اجرای آزمایشی** - مواردی را که ایجاد، تغییر یا حذف خواهند شد نشان می‌دهد
- **بدون اعمال تغییرات زیرساخت** - تغییرات ارائه‌دهنده را بررسی می‌کند؛ ابتدا قلاب‌های پروژه را بررسی کنید، چون ممکن است قلاب‌ها دستورهایی با عوارض جانبی اجرا کنند
- **همکاری تیمی** - نتایج پیش‌نمایش را پیش از استقرار به اشتراک بگذارید
- **ورودی برای برنامه‌ریزی هزینه** - SKUهای پیشنهادی را بررسی کنید و سپس هزینهٔ آن‌ها را با Azure Pricing Calculator برآورد کنید؛ پیش‌نمایش قیمت‌ها را محاسبه نمی‌کند

```bash
# Example preview workflow
azd provision --preview           # See what will change
# Review the output, discuss with team
azd provision                     # Apply changes with confidence
```

### 📊 نمای گرافیکی: جریان کاری توسعه با AZD

```mermaid
graph LR
    %% Initialization Phase
    subgraph Setup & Init
        A[azd init] -->|Initialize project| B[azd auth login]
        B -->|Authenticate| C[azd env new]
        C -->|Create environment| D{First deployment?}
    end

    %% Deployment Phase
    D -->|Yes| E[azd up]
    D -->|No| F[azd provision --preview]
    
    F -->|Review changes| G[azd provision]
    
    %% Operational Phase
    E -->|Provisions & deploys| H((Resources running))
    G -->|Updates infrastructure| H
    
    H -->|Monitor logs/metrics| I[azd monitor]
    
    %% Daily Dev Loop
    J[azd deploy] -->|Redeploy code only| H
    H -->|Make code changes| J
    
    %% Cleanup
    H -->|Teardown resources| K[azd down]

    %% Styling
    style A fill:#e1f5fe,stroke:#01579b,stroke-width:2px
    style E fill:#c8e6c9,stroke:#2e7d32,stroke-width:2px
    style F fill:#fff9c4,stroke:#fbc02d,stroke-width:2px
    style H fill:#d1c4e9,stroke:#512da8,stroke-width:2px
    style J fill:#e1f5fe,stroke:#01579b,stroke-width:1px
    style K fill:#ffcdd2,stroke:#c62828,stroke-width:2px
```

**شرح جریان کاری:**
1. **مقداردهی اولیه** - با یک قالب یا پروژهٔ جدید شروع کنید
2. **احراز هویت** - با Azure احراز هویت کنید
3. **محیط** - محیط استقراریِ جداگانه‌ای ایجاد کنید
4. **پیش‌نمایش** - 🆕 همیشه ابتدا تغییرات زیرساخت را پیش‌نمایش کنید (رویهٔ ایمن)
5. **فراهم‌سازی** - ایجاد/به‌روزرسانی منابع Azure
6. **استقرار** - کد برنامهٔ خود را ارسال کنید
7. **پایش** - عملکرد برنامه را مشاهده کنید
8. **تکرار** - تغییرات را اعمال و کد را دوباره مستقر کنید
9. **پاک‌سازی** - پس از پایان، منابع را حذف کنید

### ۴. مدیریت محیط‌ها
```bash
# Create and manage environments
azd env new "<environment-name>"
azd env select "<environment-name>"
azd env list
```

### ۵. افزونه‌ها و دستورهای هوش مصنوعی

azd از سامانهٔ افزونه‌ها برای افزودن قابلیت‌هایی فراتر از CLI اصلی استفاده می‌کند. این قابلیت به‌ویژه برای بارهای کاری هوش مصنوعی مفید است:

```bash
# List available extensions
azd extension list

# Install the GA Foundry bundle (requires azd >= 1.37.0)
azd ext install microsoft.foundry

# Initialize an AI agent project interactively
azd ai agent init

# Test a deployed agent (shows latency and time-to-first-byte)
azd ai agent invoke

# Start the MCP server for AI-assisted development (Alpha)
azd mcp start
```

**چرخهٔ عمر عامل، از ابتدا تا انتها.** بستهٔ GA `microsoft.foundry` شامل `azure.ai.agents` و شش افزونهٔ اصلی دیگر است. برای ارزیابی، `azure.ai.evaluations` را جداگانه نصب کنید. برای این جریان کاری از `azd >= 1.37.0` استفاده کنید. لازم نیست از همان روز اول همهٔ این موارد را داشته باشید:

| مرحله | دستور | کارکرد |
|-------|---------|--------------|
| **ایجاد چارچوب اولیه** | `azd ai agent init --template <path-to-azure.yaml>` | یک قالب به‌روز برای پروژهٔ عامل انتخاب کنید |
| **اجرای محلی** | `azd ai agent run`، سپس `azd ai agent invoke --local "Test prompt"` در پایانه‌ای دیگر | فعالیت محلی را در Agent Inspector بررسی کنید؛ فراخوانی‌های مدل همچنان از Azure استفاده می‌کنند |
| **استقرار** | `azd deploy` | برای عامل‌های میزبانی‌شده در حالت کد، کد منبع را برای ساخت راه‌دور در Foundry بارگذاری کنید |
| **آزمایش** | `azd ai agent invoke` | عامل را فراخوانی کنید و زمان‌بندی پاسخ را ببینید |
| **ارزیابی** | `azd ai eval init`, `generate`, `run start` | با استفاده از افزونهٔ جداگانه، ارزیابی‌ها را پیکربندی، مستقر و اجرا کنید |
| **بهبود** | `azd ai agent optimize --eval <evaluation-name> --optimize-model <optimizer-deployment>` | برای بهینه‌سازی عامل، از یک ارزیابی سازگار دوباره استفاده کنید |
| **بازرسی** | `azd ai agent endpoint show` | پیکربندی نقطهٔ پایانی زنده را ببینید |
| **پاک‌سازی** | `azd ai agent delete` | عامل میزبانی‌شده و همهٔ نسخه‌های آن را حذف کنید |

> با [راهنمای عامل میزبانی‌شدهٔ GA](../chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga)شروع کنید؛ این راهنما پیش‌نیازها، فراهم‌سازی و پاک‌سازی ایمن را پوشش می‌دهد. افزونه‌ها با جزئیات بیشتر در مرجع [دستورهای AZD AI CLI](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) بررسی شده‌اند.

## 📁 ساختار پروژه

ساختار معمول یک پروژهٔ azd:
```
my-app/
├── .azure/                  # Local environments and selected-environment config
│   ├── config.json
│   └── dev/.env
├── .devcontainer/          # Development container config
├── .github/workflows/      # GitHub Actions
├── .vscode/               # VS Code settings
├── infra/                 # Infrastructure code
│   ├── main.bicep        # Main infrastructure template
│   ├── main.parameters.json
│   └── modules/          # Reusable modules
├── src/                  # Application source code
│   ├── api/             # Backend services
│   └── web/             # Frontend application
├── azure.yaml           # azd project configuration
└── README.md
```

## 🔧 فایل‌های پیکربندی

### azure.yaml
فایل اصلی پیکربندی پروژه:
```yaml
name: my-awesome-app
metadata:
  template: my-template@1.0.0

services:
  web:
    project: ./src/web
    language: js
    host: appservice
  api:
    project: ./src/api
    language: js
    host: appservice

hooks:
  preprovision:
    shell: pwsh
    run: echo "Preparing to provision..."
```

### .azure/config.json
انتخاب محلی پروژه برای محیط پیش‌فرض (صرفاً نمایشی؛ مدیریت‌شده توسط azd):
```json
{
  "defaultEnvironment": "dev"
}
```

## 🎪 جریان‌های کاری رایج همراه با تمرین‌های عملی

> **💡 نکتهٔ یادگیری:** این تمرین‌ها را به‌ترتیب دنبال کنید تا مهارت‌های AZD خود را به‌تدریج تقویت کنید.

### 🎯 تمرین ۱: مقداردهی اولیهٔ نخستین پروژه

**هدف:** ایجاد یک پروژهٔ AZD و بررسی ساختار آن

**مراحل:**
```bash
# Use a proven template
mkdir azd-basics-practice
cd azd-basics-practice
# Choose "dev" for the environment name when prompted
azd init --template todo-nodejs-mongo .

# Explore the generated files
ls -la  # View all files including hidden ones

# Key files created:
# - azure.yaml (main config)
# - infra/ (infrastructure code)
# - src/ (application code)
```

**✅ معیار موفقیت:** دایرکتوری‌های azure.yaml، infra/و src/ را دارید

---

### 🎯 تمرین ۲: استقرار در Azure

**هدف:** تکمیل استقرار سرتاسری

**مراحل:**
```bash
# 1. Authenticate
azd auth login

# 2. Select the dev environment created in Exercise 1
azd env select dev
azd env set AZURE_LOCATION eastus

# 3. Preview changes (RECOMMENDED)
azd provision --preview

# 4. Deploy everything
azd up

# 5. Verify deployment
azd show    # View your app URL
```

**زمان موردانتظار:** ۱۰ تا ۱۵ دقیقه  
**✅ معیار موفقیت:** نشانی برنامه در مرورگر باز می‌شود

---

### 🎯 تمرین ۳: چند محیط

**هدف:** استقرار در محیط‌های dev و staging

**مراحل:**
```bash
# Already have dev, create staging
azd env new staging
azd env set AZURE_LOCATION westus2
azd up

# Switch between them
azd env list
azd env select dev
```

**✅ معیار موفقیت:** دو گروه منابع جداگانه در Azure Portal

**پاک‌سازی:** تمرین ۳ یک استقرار قابل‌صورتحساب دوم ایجاد می‌کند. پس از پایان، هر دو را حذف کنید:

```bash
azd down --environment dev
azd down --environment staging
```

---

### 🛡️ پاک‌سازی مخرب: `azd down --force --purge`

اگر عمداً می‌خواهید منابع Azure محیط انتخاب‌شده را حذف کنید:

```bash
azd down --force --purge
```

**کارکرد آن:**
- `--force`: بدون درخواست تأیید
- `--purge`: منابعِ حذف نرم‌شدهٔ پشتیبانی‌شده را نیز برای همیشه حذف می‌کند (برای مثال، خزانه‌های کلید)، در مواردی که حفاظت در برابر پاک‌سازی اجازه می‌دهد. این کار دایرکتوری محلی `.azure/` را حذف نمی‌کند.

**زمان استفاده:** وقتی کارتان با یک محیط موقتی تمام شده است. پاک‌سازی مخرب را راهکار نخست برای خطای احراز هویت، سهمیه یا پیکربندی در نظر نگیرید.

---

## 🎪 مرجع جریان کاری اصلی

### شروع پروژهٔ جدید
```bash
# Method 1: Use existing template
azd init --template todo-nodejs-mongo .

# Method 2: Start from scratch
azd init

# Method 3: Use current directory
azd init .
```

### چرخهٔ توسعه
```bash
# Set up development environment
azd auth login
azd env new dev
azd env select dev

# Deploy everything
azd up

# Make changes and redeploy
azd deploy

# Clean up when done
azd down --force --purge # Deletes this environment's discovered Azure resources; review before forcing deletion.
```

## درک `azd down --force --purge`
دستور `azd down --force --purge` روشی قدرتمند برای حذف کامل محیط azd و همهٔ منابع مرتبط با آن است. در ادامه شرح هر پرچم آمده است:
```
--force
```
- درخواست‌های تأیید را رد می‌کند.
- برای خودکارسازی یا اسکریپت‌نویسی که در آن ورودی دستی امکان‌پذیر نیست، مفید است.
- مجوزها، حفاظت در برابر پاک‌سازی یا خطاهای حذف را دور نمی‌زند.

```
--purge
```
منابع Azureِ حذف نرم‌شدهٔ پشتیبانی‌شده را برای همیشه و بدون تأیید اضافی حذف می‌کند. حفاظت در برابر پاک‌سازی و مجوزها همچنان اعمال می‌شوند. این دستور **حذف نمی‌کند** محیط‌های محلی یا پوشهٔ `.azure/` را.


### چرا از هر دو استفاده کنیم؟
فقط زمانی از هر دو استفاده کنید که قصد دارید منابع Azure محیط انتخاب‌شده را حذف و منابع قابل‌بازیابی را پاک‌سازی کنید. این کار پاک‌سازی مخرب است، نه راهکاری عمومی برای تعمیر یا بازنشانی وضعیت محلی.

این کار به‌ویژه پس از حذف دستی منابع در پورتال Azure یا هنگام جابه‌جایی بین قالب‌ها، محیط‌ها یا قراردادهای نام‌گذاری گروه منابع مفید است.


### مدیریت چند محیط
```bash
# Create staging environment
azd env new staging
azd env select staging
azd up

# Switch back to dev
azd env select dev

# Compare environments
azd env list
```

## 🔐 احراز هویت و اعتبارنامه‌ها

احراز هویت استقرار را از (`azd auth login`) احراز هویت SDK برنامه متمایز کنید (`DefaultAzureCredential`). این‌ها جدا از هم هستند. azd به‌طور پیش‌فرض از اعتبارنامه‌های Azure CLI استفاده نمی‌کند.

### احراز هویت Azure CLI (`az login`)

اجرا کنید `azd auth login` تا azd احراز هویت شود. دستورهای زیر در Azure CLI اختیاری هستند و دستورهای `az` را جداگانه احراز هویت می‌کنند:

```bash
# Interactive login (opens browser)
az login

# Login with specific tenant
az login --tenant "<tenant-id>"

# Login with service principal
az login --service-principal -u "<app-id>" -p "<password>" --tenant "<tenant-id>"

# Check current login status
az account show

# List available subscriptions
az account list --output table

# Set default subscription
az account set --subscription "<subscription-id>"
```

### جریان احراز هویت
1. **ورود تعاملی**: مرورگر پیش‌فرض شما را برای احراز هویت باز می‌کند
2. **جریان کد دستگاه**: برای محیط‌هایی که به مرورگر دسترسی ندارند
3. **حساب کاربری سرویس**: برای خودکارسازی و سناریوهای CI/و CD
4. **هویت مدیریت‌شده**: برای برنامه‌های میزبانی‌شده در Azure

### زنجیره DefaultAzureCredential

`DefaultAzureCredential` نوعی اعتبارنامه است که با امتحان خودکار چندین منبع اعتبارنامه به ترتیب مشخص، فرایند احراز هویت را ساده می‌کند:

#### زنجیره اعتبارنامه SDK برنامه

زنجیره دقیق به زبان، نسخه، افزونه‌های نصب‌شده و گزینه‌های SDK مربوط به Azure Identity بستگی دارد. این نمودار مفهومی است و توالی ثابتی برای احراز هویت azd نیست؛ SDKهای جدیدتر ممکن است اعتبارنامه‌های Azure Developer CLI را نیز شامل شوند.
```mermaid
graph TD
    A[DefaultAzureCredential] --> B[Environment Variables]
    B --> C[Workload Identity]
    C --> D[Managed Identity]
    D --> E[Visual Studio]
    E --> F[Visual Studio Code]
    F --> G[Azure CLI]
    G --> H[Azure PowerShell]
    H --> I[Interactive Browser]
```

#### ۱. متغیرهای محیطی
```bash
# Set environment variables for service principal
export AZURE_CLIENT_ID="<app-id>"
export AZURE_CLIENT_SECRET="<password>"
export AZURE_TENANT_ID="<tenant-id>"
```

#### ۲. هویت بار کاری (Kubernetes/GitHub Actions)
به‌طور خودکار در این موارد استفاده می‌شود:
- Azure Kubernetes Service (AKS) با Workload Identity
- GitHub Actions با فدراسیون OIDC
- سایر سناریوهای هویت فدرال

#### ۳. هویت مدیریت‌شده
برای منابع Azure مانند:
- ماشین‌های مجازی
- App Service
- Azure Functions
- Container Instances

```bash
# Inspect a deployed Container App's configured identity (requires az login)
az containerapp show --name "<app-name>" --resource-group "<rg-name>" --query identity
```

#### ۴. یکپارچه‌سازی با ابزارهای توسعه‌دهنده
- **Visual Studio**: به‌طور خودکار از حساب واردشده استفاده می‌کند
- **VS Code**: پشتیبانی به SDK و کارگزار پشتیبانی‌شده آن بستگی دارد/راه‌اندازی افزونه
- **Azure CLI**: از اعتبارنامه‌های `az login` استفاده می‌کند (رایج‌ترین گزینه برای توسعه محلی)

### راه‌اندازی احراز هویت AZD

```bash
# Method 1: Direct azd authentication (recommended)
azd auth login

# Method 2: Direct azd authentication
azd auth login --use-device-code  # For headless environments

# Method 3: Check authentication status
azd auth login --check-status

# Method 4: Logout and re-authenticate
azd auth logout
azd auth login
```

### بهترین روش‌های احراز هویت

#### برای توسعه محلی
```bash
# 1. Log in to azd
azd auth login

# 2. Select the subscription for this initialized environment
azd env set AZURE_SUBSCRIPTION_ID "<subscription-id>"

# 3. Check azd sign-in details (read the status message)
azd auth login --check-status
```

#### برای خط لوله‌های CI/و CD
```yaml
# Partial GitHub Actions steps: assumes checkout, azd installation,
# required AZURE_* environment values, and pipeline secret configuration.
- name: Deploy with azd
  run: |
    azd auth login --client-id ${{ secrets.AZURE_CLIENT_ID }} \
                    --client-secret ${{ secrets.AZURE_CLIENT_SECRET }} \
                    --tenant-id ${{ secrets.AZURE_TENANT_ID }}
    azd up --no-prompt
```

#### برای محیط‌های تولید
- از **هویت مدیریت‌شده** هنگام اجرا روی منابع Azure استفاده کنید
- از **حساب کاربری سرویس** برای سناریوهای خودکارسازی استفاده کنید
- از ذخیره اعتبارنامه‌ها در کد یا فایل‌های پیکربندی خودداری کنید
- از **Azure Key Vault** برای پیکربندی‌های حساس استفاده کنید

### مشکلات رایج احراز هویت و راه‌حل‌ها

#### مشکل: «اشتراکی پیدا نشد»
```bash
# Solution: Set default subscription
az account list --output table
az account set --subscription "<subscription-id>"
azd env set AZURE_SUBSCRIPTION_ID "<subscription-id>"
```

#### مشکل: «مجوزهای ناکافی»
```bash
# Solution: Check and assign required roles
az role assignment list --assignee $(az account show --query user.name --output tsv)

# Common required roles:
# - Contributor (for resource management)
# - User Access Administrator (for role assignments)
```

#### مشکل: «توکن منقضی شده است»
```bash
# Solution: Re-authenticate
az logout
az login
azd auth logout
azd auth login
```

### احراز هویت در سناریوهای مختلف

#### توسعه محلی
```bash
# Personal development account
az login
azd auth login
```

#### توسعه تیمی
```bash
# Use specific tenant for organization
az login --tenant contoso.onmicrosoft.com
azd auth login --tenant-id "<tenant-id>"
```

#### سناریوهای چندمستاجری
```bash
# Switch between tenants
az login --tenant tenant1.onmicrosoft.com
azd auth login --tenant-id "<tenant-1-id>"
# Select an environment configured with tenant 1's subscription
azd env select tenant1-dev
# Deploy to tenant 1
azd up

az login --tenant tenant2.onmicrosoft.com  
azd auth login --tenant-id "<tenant-2-id>"
azd env select tenant2-dev
# Deploy to tenant 2
azd up
```

### ملاحظات امنیتی

1. **ذخیره‌سازی اعتبارنامه‌ها**: هرگز اعتبارنامه‌ها را در کد منبع ذخیره نکنید
2. **محدودسازی محدوده دسترسی**: برای حساب‌های کاربری سرویس از اصل حداقل امتیاز استفاده کنید
3. **چرخش توکن**: رمزهای حساب کاربری سرویس را به‌طور منظم تغییر دهید
4. **ردیابی حسابرسی**: فعالیت‌های احراز هویت و استقرار را پایش کنید
5. **امنیت شبکه**: تا حد امکان از نقاط پایانی خصوصی استفاده کنید

### عیب‌یابی احراز هویت

```bash
# Debug authentication issues
azd auth login --check-status
az account show
az account get-access-token

# Common diagnostic commands
whoami                          # Current user context
az ad signed-in-user show      # Microsoft Entra ID user details
az group list                  # Test resource access
```

## کشف فرمان‌ها

### کشف
```bash
azd template list              # Browse templates
azd template list --help       # Template discovery options
azd init --help               # Initialization options
```

### مدیریت پروژه
```bash
azd show                     # Project overview
azd env list                # Available environments and selected default
azd config show            # Configuration settings
```

### پایش
```bash
azd monitor                  # Open Azure portal monitoring
azd monitor --logs           # View application logs
azd monitor --live           # View live metrics
azd pipeline config          # Set up CI/CD
```

## بهترین روش‌ها

### ۱. از نام‌های معنادار استفاده کنید
```bash
# Good
azd env new production-east
azd init --template todo-nodejs-mongo .

# Avoid
azd env new env1
azd init --template template1 .
```

### ۲. از الگوها بهره بگیرید
- با الگوهای موجود شروع کنید
- آن‌ها را مطابق نیازهای خود سفارشی‌سازی کنید
- برای سازمان خود الگوهای قابل استفادهٔ مجدد بسازید

### ۳. جداسازی محیط‌ها
- برای توسعه از محیط‌های جداگانه استفاده کنید/آزمایشی/تولید
- هرگز از دستگاه محلی مستقیماً به محیط تولید استقرار ندهید
- برای استقرارهای تولید از خط لوله‌های CI/و CD استفاده کنید

### ۴. مدیریت پیکربندی
- برای اسرار از هویت مدیریت‌شده و Key Vault استفاده کنید؛ مقادیر معمولی `azd env set` به‌صورت متن ساده در محیط محلی ذخیره می‌شوند
- پیکربندی را در کنترل نسخه نگه دارید
- تنظیمات ویژهٔ هر محیط را مستند کنید

## مسیر یادگیری

### مبتدی (هفتهٔ ۱ تا ۲)
1. azd را نصب کنید و احراز هویت انجام دهید
2. یک الگوی ساده را مستقر کنید
3. ساختار پروژه را درک کنید
4. فرمان‌های پایه را یاد بگیرید (up، down، deploy)

### متوسط (هفتهٔ ۳ تا ۴)
1. الگوها را سفارشی‌سازی کنید
2. چندین محیط را مدیریت کنید
3. کد زیرساخت را درک کنید
4. خط لوله‌های CI/و CD راه‌اندازی کنید

### پیشرفته (هفتهٔ ۵ به بعد)
1. الگوهای سفارشی بسازید
2. الگوهای پیشرفتهٔ زیرساخت
3. استقرارهای چندمنطقه‌ای
4. پیکربندی‌های سازمانی

## گام‌های بعدی

**📖 یادگیری فصل ۱ را ادامه دهید:**
- [نصب و راه‌اندازی](installation.md) - نصب و پیکربندی azd
- [اولین پروژهٔ شما](first-project.md) - آموزش عملی را کامل کنید
- [راهنمای پیکربندی](../chapter-03-configuration/configuration.md) - گزینه‌های پیشرفتهٔ پیکربندی

**🎯 برای فصل بعد آماده‌اید؟?**
- [فصل ۲: توسعه با رویکرد هوش مصنوعی در اولویت](../chapter-02-ai-development/microsoft-foundry-integration.md) - ساخت برنامه‌های هوش مصنوعی را آغاز کنید

## منابع بیشتر

- [نمای کلی Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [گالری الگوها](https://azure.github.io/awesome-azd/)
- [نمونه‌های انجمن](https://github.com/Azure-Samples)

---

## 🙋 پرسش‌های متداول

### پرسش‌های عمومی

**پرسش: تفاوت AZD و Azure CLI چیست؟?**

پاسخ: Azure CLI (`az`) برای مدیریت منابع جداگانهٔ Azure است. AZD (`azd`) برای مدیریت کل برنامه‌هاست:

```bash
# Azure CLI - Low-level resource management
az webapp create --name myapp --resource-group rg
az sql server create --name myserver --resource-group rg
# ...many more commands needed

# AZD - Application-level management
azd up  # Deploys entire app with all resources
```

**این‌طور تصور کنید:**
- `az` = کار با آجرهای تکی لگو
- `azd` = کار با مجموعه‌های کامل لگو

---

**پرسش: برای استفاده از AZD باید Bicep یا Terraform بلد باشم؟?**

پاسخ: خیر! با الگوها شروع کنید:
```bash
# Use existing template - no IaC knowledge needed
azd init --template todo-nodejs-mongo .
azd up
```

بعداً می‌توانید برای سفارشی‌سازی زیرساخت، Bicep را یاد بگیرید. الگوها نمونه‌های کاربردی‌ای برای یادگیری در اختیارتان می‌گذارند.

---

**پرسش: اجرای الگوهای AZD چقدر هزینه دارد؟?**

پاسخ: هزینه‌ها به منطقه، SKU، مدت‌زمان فعال‌بودن، حالت پایگاه داده و میزان استفاده از مدل بستگی دارد. حتی یک محیط توسعه ممکن است در هر ماه، با وجود بیکار بودن، هزینهٔ قابل‌توجهی داشته باشد؛ فرض نکنید که یک بازهٔ ثابت و همگانی $۵۰ تا ۱۵۰

```bash
# Preview resource changes (not prices)
azd provision --preview

# Always cleanup when not using
azd down --force --purge  # Removes all resources
```

**نکتهٔ حرفه‌ای:** در صورت امکان از سطوح رایگان استفاده کنید:
- App Service: F1 (رایگان) سطح
- Azure OpenAI: هیچ سهمیهٔ رایگان ماهانهٔ تضمین‌شدهٔ عمومی برای توکن وجود ندارد؛ قیمت‌گذاری فعلی مدل و طرح را بررسی کنید
- Cosmos DB: حساب‌های واجد شرایط با توان عملیاتی تأمین‌شده می‌توانند از سطح رایگان استفاده کنند؛ الگوهای بدون سرور به‌طور خودکار واجد شرایط نمی‌شوند

---

**پرسش: آیا می‌توانم از AZD با منابع موجود Azure استفاده کنم؟?**

پاسخ: بله، اما شروع از ابتدا آسان‌تر است. AZD زمانی بهترین عملکرد را دارد که کل چرخهٔ عمر را مدیریت کند. برای منابع موجود:

```bash
# Option 1: Import existing resources (advanced)
azd init
# Then modify infra/ to reference existing resources

# Option 2: Start fresh (recommended)
azd init --template "<verified-template-name>" .
azd up  # Creates new environment
```

---

**پرسش: چگونه پروژه‌ام را با هم‌تیمی‌ها به اشتراک بگذارم؟?**

پاسخ: پروژهٔ AZD را به Git ارسال کنید (اما پوشهٔ .azure را نه):

```bash
# Already in .gitignore by default
.azure/        # Contains secrets and environment data
*.env          # Environment variables

# Team members then:
git clone "<your-repo>"
# Change into the cloned repository before running the remaining commands.
azd auth login
azd env new "<their-name>-dev"
azd up
```

همه با استفاده از الگوهای یکسان، زیرساخت یکسانی دریافت می‌کنند.

---

### پرسش‌های عیب‌یابی

**پرسش: «azd up» در میانهٔ کار ناموفق شد. چه کار کنم؟?**

پاسخ: خطا را بررسی کنید، آن را برطرف کنید و سپس دوباره تلاش کنید:

```bash
# Capture detailed diagnostics (redact sensitive values before sharing)
azd up --debug

# Common fixes:

# 1. If quota exceeded:
azd env set AZURE_LOCATION "westus2"  # Try different region

# 2. If resource name conflict:
azd down --force --purge  # Clean slate
azd up  # Retry

# 3. If auth expired:
az login
azd auth login
azd up
```

**رایج‌ترین مشکل:** انتخاب اشتباه اشتراک Azure
```bash
az account list --output table
az account set --subscription "<correct-subscription>"
azd env set AZURE_SUBSCRIPTION_ID "<correct-subscription-id>"
```

---

**پرسش: چگونه فقط تغییرات کد را بدون تأمین دوبارهٔ زیرساخت مستقر کنم؟?**

پاسخ: از `azd deploy` به‌جای `azd up`:

```bash
azd up          # First time: provision + deploy (slow)

# Make code changes...

azd deploy      # Subsequent times: deploy only (fast)
```

مقایسهٔ سرعت:
- `azd up`: ۱۰ تا ۱۵ دقیقه (زیرساخت را تأمین می‌کند)
- `azd deploy`: ۲ تا ۵ دقیقه (فقط کد)

---

**پرسش: آیا می‌توانم الگوهای زیرساخت را سفارشی‌سازی کنم؟?**

پاسخ: بله! فایل‌های Bicep را در `infra/`:

```bash
# After azd init
cd infra/
code main.bicep  # Edit in VS Code

# Preview changes
azd provision --preview

# Apply changes
azd provision
```

**نکته:** از تغییرات کوچک شروع کنید؛ ابتدا SKUها را تغییر دهید:
```bicep
// infra/main.bicep
sku: {
  name: 'B1'  // Change to 'P1V2' for production
}
```

---

**پرسش: چگونه همه‌چیزهایی را که AZD ایجاد کرده حذف کنم؟?**

پاسخ: یک فرمان همهٔ منابع را حذف می‌کند:

```bash
azd down --force --purge

# This deletes:
# - Azure resources/resource groups discovered for the selected environment
# - Supported soft-deleted resources, if purge protection allows
# Local .azure files remain; shared/external resources may remain too.
```

**همیشه این کار را انجام دهید، اگر:**
- آزمایش یک الگو را تمام کرده‌اید
- به پروژهٔ دیگری می‌روید
- می‌خواهید از ابتدا شروع کنید

**بررسی هزینه:** حذف را در Azure تأیید کنید و منابع/مشترکِ باقی‌مانده را بررسی کنید. هزینه‌های قبلی همچنان اعمال می‌شوند.

---

**پرسش: اگر تصادفاً منابع را در Azure Portal حذف کنم چه می‌شود؟?**

پاسخ: وضعیت AZD ممکن است با منابع همگام نباشد. روش شروع از صفر:

```bash
# 1. Delete remaining resources only if that is your intent
azd down --force --purge

# 2. Start fresh
azd up

# Alternative: Let AZD detect and fix
azd provision  # Will create missing resources
```

---

### پرسش‌های پیشرفته

**پرسش: آیا می‌توانم از AZD در خط لوله‌های CI/و CD استفاده کنم؟?**

پاسخ: بله! نمونهٔ GitHub Actions:

```yaml
# .github/workflows/deploy.yml
name: Deploy with AZD

on:
  push:
    branches: [main]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Install azd
        run: curl -fsSL https://aka.ms/install-azd.sh | bash
      
      - name: Azure Login
        run: |
          azd auth login \
            --client-id ${{ secrets.AZURE_CLIENT_ID }} \
            --client-secret ${{ secrets.AZURE_CLIENT_SECRET }} \
            --tenant-id ${{ secrets.AZURE_TENANT_ID }}
      
      - name: Deploy
        env:
          AZURE_ENV_NAME: dev
          AZURE_LOCATION: ${{ vars.AZURE_LOCATION }}
          AZURE_SUBSCRIPTION_ID: ${{ vars.AZURE_SUBSCRIPTION_ID }}
        run: azd up --no-prompt
```

---

**پرسش: چگونه اسرار و داده‌های حساس را مدیریت کنم؟?**

پاسخ: صراحتاً از Key Vault استفاده کنید. `azd env set` مقادیر معمولی را در فایل محیط محلی می‌نویسد؛ به‌طور خودکار مخزن کلید ایجاد نمی‌کند، نقش‌ها را اختصاص نمی‌دهد یا اسرار را به برنامهٔ شما تزریق نمی‌کند.

```bash
# Interactive: create/select a Key Vault secret and save its reference
azd env set-secret DATABASE_PASSWORD
```

به مجوزهای مناسب برای مخزن کلید نیاز دارید. زیرساخت شما/و برنامه باید همچنان راز را به مصرف‌کنندهٔ آن متصل کنند و به هویت زمان اجرا دسترسی بدهند. مقادیر رمزگشایی‌شدهٔ اسرار را در گزارش‌ها چاپ نکنید.

**هرگز ثبت نکنید:**
- `.azure/` پوشه (حاوی داده‌های محیط است)
- `.env` فایل‌ها (اسرار محلی)
- رشته‌های اتصال

---

**پرسش: آیا می‌توانم در چند منطقه مستقر کنم؟?**

پاسخ: بله، برای هر منطقه یک محیط ایجاد کنید:

```bash
# East US environment
azd env new prod-eastus
azd env set AZURE_LOCATION eastus
azd up

# West Europe environment
azd env new prod-westeurope
azd env set AZURE_LOCATION westeurope
azd up

# Each environment is independent
azd env list
```

برای برنامه‌های واقعاً چندمنطقه‌ای، الگوهای Bicep را سفارشی‌سازی کنید تا هم‌زمان در چند منطقه مستقر شوند.

---

**پرسش: اگر گیر کردم از کجا می‌توانم کمک بگیرم؟?**

1. **مستندات AZD:** https://learn.microsoft.com/azure/developer/azure-developer-cli/
2. **مسائل GitHub:** https://github.com/Azure/azure-dev/issues
3. **Discord:** [Discord مربوط به Azure](https://discord.gg/microsoft-azure) - #کانال azure-developer-cli
4. **Stack Overflow:** برچسب `azure-developer-cli`
5. **این دوره:** [راهنمای عیب‌یابی](../chapter-07-troubleshooting/common-issues.md)

**نکتهٔ حرفه‌ای:** پیش از پرسیدن، این فرمان را اجرا کنید:
```bash
azd show       # Shows current state
azd version    # Shows your version
```
برای دریافت سریع‌تر کمک، این اطلاعات را در پرسش خود بگنجانید.

---

## 🎓 گام بعدی چیست؟

اکنون با مبانی AZD آشنا هستید. مسیر خود را انتخاب کنید:

### 🎯 برای مبتدیان:
1. **بعدی:** [نصب و راه‌اندازی](installation.md) - AZD را روی دستگاه خود نصب کنید
2. **سپس:** [اولین پروژهٔ شما](first-project.md) - نخستین برنامهٔ خود را مستقر کنید
3. **تمرین:** هر ۳ تمرین این درس را کامل کنید

### 🚀 برای توسعه‌دهندگان هوش مصنوعی:
1. **به این بخش بروید::** [فصل ۲: توسعه با رویکرد هوش مصنوعی در اولویت](../chapter-02-ai-development/microsoft-foundry-integration.md)
2. **مستقر کنید:** در یک پوشهٔ پروژهٔ خالی، با این مورد شروع کنید: `azd init --template get-started-with-ai-chat .`
3. **یاد بگیرید:** هم‌زمان با استقرار، بسازید

### 🏗️ برای توسعه‌دهندگان باتجربه:
1. **مرور کنید:** [راهنمای پیکربندی](../chapter-03-configuration/configuration.md) - تنظیمات پیشرفته
2. **بررسی کنید:** [زیرساخت به‌عنوان کد](../chapter-04-infrastructure/provisioning.md) - بررسی عمیق Bicep
3. **بسازید:** برای پشتهٔ فناوری خود الگوهای سفارشی ایجاد کنید

---

**پیمایش فصل:**
- **📚 صفحهٔ اصلی دوره**: [AZD برای مبتدیان](../../README.md)
- **📖 فصل فعلی**: فصل ۱ - مبانی و شروع سریع  
- **⬅️ قبلی**: [نمای کلی دوره](../../README.md#-chapter-1-foundation--quick-start)
- **➡️ بعدی**: [نصب و راه‌اندازی](installation.md)
- **🚀 فصل بعدی**: [فصل ۲: توسعه با رویکرد هوش مصنوعی در اولویت](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->