# یکپارچه‌سازی Microsoft Foundry با AZD

**پیمایش فصل‌ها:**
- **📚 صفحهٔ اصلی دوره**: [AZD برای مبتدیان](../../README.md)
- **📖 فصل جاری**: فصل ۲ - توسعهٔ هوش مصنوعی‌محور
- **⬅️ فصل قبل**: [فصل ۱: نخستین پروژهٔ شما](../chapter-01-foundation/first-project.md)
- **➡️ بعدی**: [عامل‌های هوش مصنوعی](agents.md)
- **🚀 فصل بعد**: [فصل ۳: پیکربندی](../chapter-03-configuration/configuration.md)

## نمای کلی

این راهنما نحوهٔ یکپارچه‌سازی سرویس‌های Microsoft Foundry با Azure Developer CLI را برای استقرار ساده‌تر برنامه‌های هوش مصنوعی نشان می‌دهد (AZD) برای استقرار ساده‌تر برنامه‌های هوش مصنوعی. Microsoft Foundry بستری جامع برای ساخت، استقرار و مدیریت برنامه‌های هوش مصنوعی فراهم می‌کند و AZD فرایند زیرساخت و استقرار را ساده می‌سازد.

## Microsoft Foundry چیست؟

Microsoft Foundry بستر یکپارچهٔ مایکروسافت برای توسعهٔ هوش مصنوعی است که شامل موارد زیر می‌شود:

- **فهرست مدل‌ها**: دسترسی به مدل‌های هوش مصنوعی پیشرفته
- **Prompt Flow**: طراح بصری برای گردش‌کارهای هوش مصنوعی
- **درگاه Microsoft Foundry**: محیط توسعهٔ یکپارچه برای برنامه‌های هوش مصنوعی
- **گزینه‌های استقرار**: گزینه‌های متعدد میزبانی و مقیاس‌پذیری
- **ایمنی و امنیت**: قابلیت‌های داخلی هوش مصنوعی مسئولانه

## ترکیب AZD و Microsoft Foundry: همکاری بهتر

| قابلیت | Microsoft Foundry | مزیت یکپارچه‌سازی با AZD |
|---------|-----------------|------------------------|
| **استقرار مدل** | استقرار دستی از طریق درگاه | استقرار خودکار و تکرارپذیر |
| **زیرساخت** | پیکربندی پروژه و منابع | شروع از `azure.yaml`؛ در صورت نیاز، کد Bicep یا Terraform را استخراج کنید |
| **مدیریت محیط** | تمرکز بر یک محیط | چندمحیطی (توسعه/آزمایشی/تولید) |
| **یکپارچه‌سازی/یکپارچه‌سازی استقرار پیوسته** | سرویس‌های استقرار و ارزیابی | استفادهٔ مجدد از پیکربندی در GitHub Actions یا Azure DevOps |
| **مدیریت هزینه** | پایش پایه | بهینه‌سازی هزینه بر اساس محیط |

## پیش‌نیازها

- اشتراک Azure با مجوزهای مناسب
- Azure Developer CLI نسخهٔ 1.37.0 یا بالاتر برای گردش‌کار عمومی Foundry
- دسترسی به سرویس‌های Microsoft Foundry Models
- آشنایی مقدماتی با Microsoft Foundry

> **به‌روزرسانی عمومی Foundry (2026-11-09):** بستهٔ `microsoft.foundry` افزونه‌ها به نسخهٔ ۱.۰ رسید و در تاریخ [۵ نوامبر ۲۰۲۶](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)به دسترسی عمومی رسید. راهنمای زیر از آن اعلامیه و راهنمای سریع Microsoft Learn پیوندشده پیروی می‌کند. این مرور مستندات است، نه اعتبارسنجی استقرار زنده. قابلیت‌های پیش‌نمایش اختیاری و افزونه‌هایی که جداگانه منتشر می‌شوند، وضعیت انتشار خاص خود را دارند.

**نتایج یادگیری:** نصب بستهٔ عمومی، مرور عامل، `azure.yaml`مقایسهٔ پاسخ‌های محلی و مستقرشده، و توضیح مرزهای ارزیابی، یکپارچه‌سازی پیوسته/استقرار پیوسته و پاک‌سازی. برای راهنمای گام‌به‌گام استقرار عامل، به [راهنمای عامل میزبانی‌شده](#hosted-agent-walkthrough-ga)مراجعه کنید. قطعه‌های منابع زیر الگوهای یکپارچه‌سازی دیگری را پوشش می‌دهند.

## الگوهای اصلی یکپارچه‌سازی

**محدودهٔ مثال‌ها:** کد Bicep زیر شامل قطعه‌های نمونه‌ای از منابع است، نه یک الگوی کامل و قابل‌استقرار. الگوی دربرگیرنده باید نام‌ها، `location`، منابع ارجاع‌شده، هویت‌ها، خروجی‌ها و میزبانی برنامه را تعریف کند. برای شروعی قابل اجرا از نمونهٔ پیوندشده استفاده کنید. مثال‌های Bash به احراز هویت جداگانه با Azure CLI نیاز دارند؛ این کار با `azd auth login`.

### الگوی ۱: یکپارچه‌سازی Microsoft Foundry Models

**مورد استفاده**: استقرار برنامه‌های گفت‌وگو با مدل‌های Azure OpenAI در Microsoft Foundry

```yaml
# azure.yaml
name: ai-chat-app
services:
  api:
    project: ./api
    host: containerapp
    env:
      AZURE_OPENAI_ENDPOINT: ${AZURE_OPENAI_ENDPOINT}
```

**زیرساخت (main.bicep):**
```bicep
// Microsoft Foundry Models Account
resource openAIAccount 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: openAIAccountName
  location: location
  kind: 'OpenAI'
  sku: {
    name: 'S0'
  }
  properties: {
    customSubDomainName: openAIAccountName
    disableLocalAuth: true
  }
}

// Deploy GPT model
resource gptDeployment 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAIAccount
  name: 'gpt-4.1-mini'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'gpt-4.1-mini'
      version: '2025-04-14'
    }
  }
  sku: {
    name: 'Standard'
    capacity: 30 // 30,000 TPM for this text-model deployment type
  }
}
```

فراخواننده به یک هویت مدیریت‌شدهٔ متصل و `Cognitive Services OpenAI User` در محدودهٔ حساب نیاز دارد؛ غیرفعال‌کردن کلیدها مجوز دسترسی ایجاد نمی‌کند. پیش از استقرار، دسترس‌پذیری منطقه‌ای/مدل/و SKU و سهمیه را بررسی کنید.

### الگوی ۲: یکپارچه‌سازی AI Search و RAG

**مورد استفاده**: استقرار تولید تقویت‌شده با بازیابی (RAG) برنامه‌ها

```bicep
// Azure AI Search
resource searchService 'Microsoft.Search/searchServices@2023-11-01' = {
  name: searchServiceName
  location: location
  sku: {
    name: 'basic'
  }
  properties: {
    replicaCount: 1
    partitionCount: 1
    hostingMode: 'default'
  }
}

```

برای این یکپارچه‌سازی، منبع `Microsoft.Search/searchServices/dataConnections` ARM وجود ندارد. یک فهرست Search، منبع داده، نمایه‌ساز، مجموعهٔ مهارت یا بردارساز را از طریق APIهای پشتیبانی‌شدهٔ صفحهٔ دادهٔ Search پیکربندی کنید. اگر Search یک مدل تعبیه‌سازی را فراخوانی می‌کند، هویت مدیریت‌شدهٔ آن را فعال کنید، نقش مدل مربوطه را اختصاص دهید و مهارت تعبیه‌سازی آن را پیکربندی کنید/بردارساز. به/مراجعه کنید [بردارسازی یکپارچه](https://learn.microsoft.com/azure/search/vector-search-integrated-vectorization).

### الگوی ۳: یکپارچه‌سازی Document Intelligence

**مورد استفاده**: گردش‌کارهای پردازش و تحلیل اسناد

```bicep
// Document Intelligence service
resource documentIntelligence 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: documentIntelligenceName
  location: location
  kind: 'FormRecognizer'
  sku: {
    name: 'S0'
  }
  properties: {
    customSubDomainName: documentIntelligenceName
  }
}

// Storage for document processing
resource storageAccount 'Microsoft.Storage/storageAccounts@2023-01-01' = {
  name: storageAccountName
  location: location
  sku: {
    name: 'Standard_LRS'
  }
  kind: 'StorageV2'
  properties: {
    accessTier: 'Hot'
    allowBlobPublicAccess: false
  }
}
```

## 🔧 الگوهای پیکربندی

### تنظیم متغیرهای محیط

به‌جز تنظیمات مستندشدهٔ AZD مانند `AZURE_LOCATION`، این‌ها **نام ورودی‌های سفارشی الگو**. هستند. این نام‌ها هیچ اثری ندارند، مگر اینکه الگو/و برنامه آن‌ها را از طریق نگاشت پارامترها و محیط میزبان مصرف کند. برای `azure-search-openai-demo`، به‌جای آن از نام‌های واقعی مانند `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY` و `AZURE_SEARCH_SERVICE_SKU` استفاده کنید. ظرفیت مدل همان SKU حساب نیست.

**پیکربندی تولید:**
```bash
# Core AI services
azd env set AZURE_OPENAI_ENDPOINT "https://your-openai.openai.azure.com/"
azd env set AZURE_SEARCH_ENDPOINT "https://your-search.search.windows.net"
azd env set AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT "https://your-formrec.cognitiveservices.azure.com/"

# Model configurations
azd env set AZURE_OPENAI_MODEL "gpt-4.1-mini"
azd env set AZURE_OPENAI_EMBEDDING_MODEL "text-embedding-3-large"

# Performance settings
azd env set AZURE_OPENAI_CAPACITY 30
azd env set AZURE_SEARCH_SKU "standard"
```

**پیکربندی توسعه:**
```bash
# Cost-optimized settings for development
azd env set AZURE_OPENAI_CAPACITY 10
azd env set AZURE_SEARCH_SKU "basic"
azd env set AZURE_DOCUMENT_INTELLIGENCE_SKU "F0"  # Free tier
```

### پیکربندی امن با Key Vault

استفاده از Entra ID را ترجیح دهید و احراز هویت محلی با کلید را غیرفعال کنید. موارد زیر فقط یک **جایگزین قدیمیِ احراز هویت با کلید** برای برنامه‌هایی است که به کلید نیاز دارند: حساب باید احراز هویت با کلید را فعال کرده باشد، هویت برنامه به میزبان آن متصل باشد و دسترسی شبکه‌ای به Key Vault برقرار باشد/باشد. بازیابی کلید را با `disableLocalAuth: true` ترکیب نکنید و انتظار نداشته باشید فراخوانی‌های مبتنی بر کلید کار کنند.

```bicep
// Key Vault for secrets
resource keyVault 'Microsoft.KeyVault/vaults@2023-02-01' = {
  name: keyVaultName
  location: location
  properties: {
    tenantId: tenant().tenantId
    enableRbacAuthorization: false // This fragment deliberately uses access policies
    sku: {
      family: 'A'
      name: 'standard'
    }
    accessPolicies: [
      {
        tenantId: tenant().tenantId
        objectId: webAppIdentity.properties.principalId
        permissions: {
          secrets: ['get']
        }
      }
    ]
  }
}

// Store OpenAI key securely
resource openAIKeySecret 'Microsoft.KeyVault/vaults/secrets@2023-02-01' = {
  parent: keyVault
  name: 'openai-api-key'
  properties: {
    value: openAIAccount.listKeys().key1
  }
}
```

## گردش‌کارهای استقرار

### افزونه‌های AZD برای Foundry

برای گردش‌کار عمومی، به‌جای نصب جداگانهٔ افزونه‌های اصلی، بستهٔ `microsoft.foundry` را نصب کنید:

```bash
# Check the core CLI, then sign in and install the GA bundle
azd version
azd auth login
azd ext install microsoft.foundry

# Verify installation and update the bundle when needed
azd ext list --installed
azd ext upgrade microsoft.foundry
```

این بسته افزونه‌های agents، connections، inspector، projects، routines، skills و toolboxes را نصب می‌کند. گروه فرمان `microsoft.foundry` را اضافه نمی‌کند. در صورت نیاز، ارزیابی‌ها، مجموعه‌داده‌ها، تنظیم دقیق و مدل‌های سفارشی جداگانه نصب می‌شوند. ببینید [مرجع بسته‌بندی افزونه‌ها](https://learn.microsoft.com/azure/foundry/agents/how-to/install-cli-foundry-extensions).

### راهنمای عامل میزبانی‌شده (عمومی)

یک **عامل میزبانی‌شده** کد عامل شما را روی محاسبات مدیریت‌شدهٔ Foundry اجرا می‌کند. این تمرین از نمونهٔ بالادستی Responses API در چارچوب Agent Framework پایتون استفاده می‌کند، نه قطعه‌های کلاسیک SDK سرویس عامل که در درس‌های دیگر آمده‌اند.

#### ۱. آماده‌سازی و راه‌اندازی

از یک پوشهٔ خالی خارج از نسخهٔ محلی دوره استفاده کنید. Python نسخهٔ ۳.۱۳ یا بالاتر و نسخهٔ جدیدی از [uv](https://docs.astral.sh/uv/getting-started/installation/)را نصب کنید. نصب‌های مستقل uv می‌توانند از `uv self update`استفاده کنند. بررسی کنید [مجوزهای عامل میزبانی‌شده](https://learn.microsoft.com/azure/foundry/agents/concepts/hosted-agent-permissions)، دسترس‌پذیری مدل و سهمیه در اشتراک و منطقهٔ شما پیش از ایجاد منابع. منابع Azure و فراخوانی‌های مدل محلی هزینه دارند.

مراحل `azd auth login` و نصب بسته را در بالا تکمیل کنید. کد نمونهٔ محلی از `DefaultAzureCredential`استفاده می‌کند؛ اگر از اعتبارنامه‌های Azure CLI استفاده می‌کنید، با `az login` و با همان حساب و مستأجری که برای AZD به کار می‌برید وارد شوید. ورود به AZD به‌تنهایی به معنی ورود به Azure CLI نیست.

این فرمان تک‌خطی را در Bash یا PowerShell اجرا کنید:

```text
azd ai agent init --template https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml --deploy-mode code --src .
```

یک پروژهٔ جدید یا موجود در Foundry و اشتراک و منطقهٔ موردنظر را انتخاب کنید. برای استفادهٔ مجدد از استقرار مدل، `--model-deployment <existing-deployment-name>` را به فرمان راه‌اندازی اضافه کنید **و سپس آن را اجرا کنید**, و پروژهٔ موجود را انتخاب کنید. برای فرمان‌های باقی‌مانده، در پوشه‌ای بمانید که فایل تولیدشدهٔ `azure.yaml` در آن قرار دارد.

#### ۲. بررسی تعریف استقرار

فایل `azure.yaml` را باز کنید و این تنظیمات را در [نمونهٔ بالادستی](https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml):

| تنظیم | موارد قابل بررسی |
|---------|---------------|
| `host: azure.ai.project` و `deployments` | پروژهٔ Foundry موردنظر و نام مدل، نسخه، SKU استقرار و ظرفیت |
| `host: azure.ai.agent` و `project` | عامل میزبانی‌شده و پوشهٔ حاوی کد منبع آن |
| `codeConfiguration` | زمان اجرای پایتون و نقطهٔ ورود؛ نمونهٔ بررسی‌شده از `python_3_13` و `main.py` |
| `uses` | وابستگی به سرویس پروژهٔ Foundry |
| `container.resources` | تخصیص CPU و حافظه، هرچند کد از راه دور ساخته می‌شود |
| `env` | نگاشت استقرار مدل و `PYTHONNOUSERSITE: "1"` برای غیرفعال‌کردن بارگیری بسته‌های سایت کاربر |
| `infra.provider` | `microsoft.foundry`بررسی کنید؛ این کار زیرساخت موردنیاز را ایجاد می‌کند |

فایل بررسی‌شدهٔ `azure.yaml` و کد عامل را با هم ثبت کنید. برای شروع نیازی به زیرساخت‌نویسی دستی نیست؛ وقتی به فایل‌های تأمین منابع قابل‌ویرایش نیاز داشتید، از [استخراج زیرساخت](https://learn.microsoft.com/azure/foundry/agents/concepts/cli-infrastructure) برای Bicep یا Terraform پیروی کنید و همچنان از `azd provision`استفاده کنید. اعتبارنامه‌ها یا `.azure/` وضعیت محیط را ثبت نکنید.

#### ۳. تأمین منابع و آزمایش محلی

```bash
azd provision
azd ai agent run
```

تأمین منابع ممکن است استقرارهای مدلِ مفقود را ایجاد کند **حتی در پروژه‌ای که دوباره استفاده می‌شود**. درخواست‌های مدل را بررسی کنید و نوع استقرار آنلاینِ در دسترس، مانند Global Standard یا Data Zone Standard، برگزینید؛ سهمیه و پشتیبانی منطقه‌ای متفاوت است.

اجرای محلی وابستگی‌ها را آماده می‌کند و **Agent Inspector**, را باز می‌کند تا بتوانید درخواست‌ها، پاسخ‌ها و فعالیت مدلِ ابزار را بررسی کنید. آن را باز نگه دارید و در همان پوشهٔ پروژه، یک ترمینال دوم باز کنید:/مدل را بررسی کنید. آن را باز نگه دارید و در همان پوشهٔ پروژه، یک ترمینال دوم باز کنید:

```bash
azd ai agent invoke --local "Explain one benefit of keeping agent deployment settings with application code."
```

**نقطهٔ بررسی:** تأیید کنید که پاسخی مرتبط دریافت می‌کنید و می‌توانید فعالیت محلی مربوط را بررسی کنید. اجرای محلی همچنان به استقرار مدل Azure شما فراخوانی می‌فرستد؛ این آزمایشی آفلاین یا رایگان نیست. از درخواست‌های ساختگی استفاده کنید و از افشای اسرار یا داده‌های حساس در خروجی Inspector بپرهیزید.

#### ۴. استقرار و مقایسه

پس از پایان کار، اجرای محلی را با Ctrl+C متوقف کنید. پیش از فراخوانی از راه دور، اتصال Application Insights پروژه و دسترسی خواندن ردگیری‌ها را [پیکربندی یا تأیید کنید](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources#connect-application-insights-for-agent-tracing).

```bash
azd deploy
azd ai agent invoke "Explain one benefit of keeping agent deployment settings with application code."
```

در حالت استقرار کد، AZD کد منبع را برای ساخت از راه دور به Foundry بارگذاری می‌کند؛ برای این مسیر نیازی به ساخت محلی کانتینر نیست. خروجی استقرار پیوندهای محیط آزمایشی و نقطهٔ پایانی را ارائه می‌کند. پاسخ عامل مستقرشده و ردگیری ابری آن را بررسی کنید؛ رویدادهای محلی Inspector به‌تنهایی کارکرد ردگیری ابری را ثابت نمی‌کنند.

برای تغییرات بعدی، پیکربندی پشتیبانی‌شدهٔ عامل میزبانی‌شده را با `azd deploy --preview`بررسی کنید. گزارش‌ها را با `azd ai agent monitor --follow`جاری‌سازی کنید یا مشکلات راه‌اندازی و دسترسی را با `azd ai agent doctor`عیب‌یابی کنید. پیش‌نمایش استقرار، بررسی کامل زیرساخت یا امنیت نیست.

#### ۵. افزودن بررسی کیفیت تکرارپذیر

افزونهٔ مستقل ارزیابی‌ها را نصب کنید و سپس دارایی‌های آزمایشی اولیه را ایجاد کنید:

```bash
azd ext install azure.ai.evaluations
azd ai eval generate
```

رفتار موردنظر عامل را شرح دهید و گزینهٔ **مجموعه‌داده و ارزیاب**, را انتخاب کنید، **را روشن کنید**. پیش از پیکربندی ارزیابی، موارد تولیدشده و معیار درجه‌بندی، از جمله موردی برای پرسش پشتیبانی‌نشده، را بررسی و ویرایش کنید:

```bash
azd ai eval init --name quality
```

مجموعه‌داده و معیار بررسی‌شده را انتخاب و استقرار مدل داور را تأیید کنید. موارد زیر را بررسی کنید `evals/azure.eval.yaml` و مرجع سرویس ارزیابی آن در `azure.yaml`، سپس دارایی‌ها را ثبت و اجرا کنید:

```bash
azd up
azd ai eval run start --eval quality
```

امتیازها و موارد ناموفق یا دارای خطا را بررسی کنید؛ تکمیل ارزیابی به‌خودی‌خود به معنی قبولی کیفیت نیست. تولید و امتیازدهی نیز هزینهٔ مدل دارند. پیکربندیِ بدون اطلاعات محرمانه، مجموعه‌داده‌ها و معیارها را ثبت کنید تا اعضای تیم بتوانند تغییرات را مقایسه کنند. `azd ai agent optimize` می‌تواند از یک ارزیابی سازگار به‌عنوان خط مبنا استفاده کند، اما پیش از استقرار صریح، گزینه‌های پیشنهادی را بررسی کنید. ببینید [دروازه‌های کیفیت و مهاجرت](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) برای پروژه‌های قدیمی‌تر و CI.

#### ۶. استفادهٔ مجدد از گردش‌کار در CI/CD

پس از اجرای موفق `azd up`، فرمان `azd pipeline config` را اجرا و گردش‌کار تولیدشدهٔ GitHub Actions یا Azure DevOps را بررسی کنید. روی اجراکننده `microsoft.foundry` را نصب کنید و در صورت اجرای ارزیابی‌ها، `azure.ai.evaluations` را نیز نصب کنید. تنظیمات تولیدشدهٔ checkout، ورود و محیط را حفظ کنید؛ نصب به‌تنهایی خط لوله را احراز هویت نمی‌کند.

برای هر مرحله از یک محیط AZD جداگانه استفاده کنید، مجوزهای لازم برای منابع و Foundry را به هویت خط لوله بدهید و اعتبارنامه‌ها را در اسرار خط لوله نگه دارید یا از هویت فدره‌شده استفاده کنید. دارایی‌های ارزیابی را ثبت کنید و مطمئن شوید هویت به مجموعه‌داده‌های ارجاع‌شده دسترسی دارد/و ارزیاب‌ها. ببینید [نمونهٔ خط لولهٔ دوره](../chapter-08-production/production-ai-practices.md#cicd-pipeline-configuration) و [راهنمای CI/و CD در Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli).

#### ۷. پاک‌سازی آگاهانه

برای **پروژهٔ جدیدی که این محیط ایجاد کرده است**, منابع فهرست‌شده توسط `azd down` را پیش از تأیید بررسی کنید: این کار گروه منابع و همه‌چیز داخل آن را حذف می‌کند.

برای **پروژهٔ استفاده‌شدهٔ مجدد**, `azd down` پروژه، عامل میزبانی‌شده و دیگر منابع را دست‌نخورده باقی می‌گذارد. فقط منابع ناخواسته‌ای را که مالک آن‌ها هستید، با استفاده از [راهنمای پاک‌سازی راهنمای سریع](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources)حذف کنید؛ برای پاک‌سازی یک تمرین، گروه منابع مشترکی را حذف نکنید.

**بررسی نهایی:** توضیح دهید کدام تنظیمات رفتار محلی و ابری را کنترل می‌کنند، پاسخ‌های محلی و مستقرشده را نشان دهید، نتیجهٔ ارزیابی را بررسی کنید و مشخص کنید پس از پاک‌سازی کدام منابع باقی می‌مانند.

### اختیاری: ایجاد چارچوب اولیه با مهارت Microsoft Foundry

مهارت [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/use-microsoft-foundry-skill) را برای میزبان عامل کدنویسی‌تان نصب کنید و سپس یک پوشهٔ خالی جداگانه باز کنید. از آن بخواهید نمونهٔ پایهٔ Responses API در چارچوب Agent Framework پایتون را در حالت استقرار کد ایجاد کند، فایل تولیدشدهٔ `azure.yaml`را توضیح دهد و اشتراک، منطقه، پروژه و استقرار مدل را پیشنهاد کند. پیش از ایجاد منابع Azure، تأیید بگیرید **و درخواست اجرای آزمایش محلی کنید؛ پیش از استقرار متوقف شوید. خروجی آن را بررسی کنید و فقط هنگامی که آماده‌اید، مراحل استقرار بالا را ادامه دهید.**, و درخواست اجرای آزمایش محلی کنید؛ پیش از استقرار متوقف شوید. خروجی آن را بررسی کنید و فقط هنگامی که آماده‌اید، مراحل استقرار بالا را ادامه دهید.

برای پروژه‌های موجود، `--template`/`-t` جایگزین `--manifest`/`-m` املای منسوخ‌شده می‌شود؛ تغییر این پرچم، مانیفست‌های قدیمی یا پیکربندی تودرتوی عامل را مهاجرت نمی‌دهد. به [مرجع AI CLI](../chapter-08-production/production-ai-practices.md#initializing-agent-projects-with-azd-ai-agent-init).

### استقرار با یک فرمان

```bash
# Deploy everything with one command
azd up

# Or deploy incrementally
azd provision  # Infrastructure only
azd deploy     # Application only

# For long-running AI app deployments in azd 1.23.11+
azd deploy --timeout 1800
```

### استقرارهای ویژهٔ محیط

```bash
# Development environment
azd env new development
azd env set AZURE_LOCATION eastus
azd env set ENVIRONMENT_TYPE dev
azd up

# Production environment
azd env new production
azd env set AZURE_LOCATION westus2
azd env set ENVIRONMENT_TYPE prod
azd env set AZURE_OPENAI_CAPACITY 100
azd up
```

## پایش و مشاهده‌پذیری

### یکپارچه‌سازی Application Insights

```bicep
// Application Insights for AI application monitoring
resource applicationInsights 'Microsoft.Insights/components@2020-02-02' = {
  name: applicationInsightsName
  location: location
  kind: 'web'
  properties: {
    Application_Type: 'web'
    WorkspaceResourceId: logAnalyticsWorkspace.id
  }
}

// Custom metrics for AI operations
```

این کار یک منبع Insights فراهم می‌کند، نه ابزارگذاری تله‌متری. پس از آن‌که برنامه‌تان بازه‌های فراخوانی مدل خروجی تولید کرد، این پرس‌وجوی نمونه را در Application Insights Logs اجرا کنید (فیلتر را با نام‌های واقعی بازه‌های خود تطبیق دهید):

```kusto
dependencies
| where target contains "openai"
| summarize RequestCount = count(), AvgDuration = avg(duration),
    SuccessRate = countif(success == true) * 100.0 / count()
  by bin(timestamp, 5m)
```

### پایش هزینه

```bicep
// Supply the first day of the current UTC month, e.g. 2026-11-01T00:00:00Z.
param budgetStartDate string

// Budget alert for AI services
resource budget 'Microsoft.Consumption/budgets@2024-08-01' = {
  name: 'ai-services-budget'
  properties: {
    timePeriod: {
      startDate: budgetStartDate
    }
    timeGrain: 'Monthly'
    amount: 500
    category: 'Cost'
    notifications: {
      notification1: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 80
        contactEmails: [
          'admin@company.com'
        ]
      }
    }
  }
}
```

از گیرندهٔ واقعی استفاده کنید و مجوزهای محدودهٔ صورتحساب را بررسی کنید. بودجه هشدار می‌فرستد؛ سقف هزینه نیست.

## 🔐 بهترین شیوه‌های امنیتی

### پیکربندی هویت مدیریت‌شده

```bicep
// Managed identity for the web application
resource webAppIdentity 'Microsoft.ManagedIdentity/userAssignedIdentities@2023-01-31' = {
  name: '${appName}-identity'
  location: location
}

// Assign OpenAI User role
resource openAIRoleAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  scope: openAIAccount
  name: guid(openAIAccount.id, webAppIdentity.id, 'Cognitive Services OpenAI User')
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '5e0bd9bd-7b93-4f28-af87-19fc36ad61bd')
    principalId: webAppIdentity.properties.principalId
    principalType: 'ServicePrincipal'
  }
}
```

### امنیت شبکه

این بخش از نقطهٔ پایانی همچنین به یک منطقهٔ DNS خصوصی نیاز دارد/، پیوندهای VNet، اتصال VNet برنامه و یک خط‌مشی صریح برای دسترسی عمومی. ایجاد صرفِ یک نقطهٔ پایانی خصوصی، دسترسی عمومی را غیرفعال نمی‌کند.

```bicep
// Private endpoints for AI services
resource openAIPrivateEndpoint 'Microsoft.Network/privateEndpoints@2023-04-01' = {
  name: '${openAIAccountName}-pe'
  location: location
  properties: {
    subnet: {
      id: virtualNetwork.properties.subnets[0].id
    }
    privateLinkServiceConnections: [
      {
        name: 'openai-connection'
        properties: {
          privateLinkServiceId: openAIAccount.id
          groupIds: ['account']
        }
      }
    ]
  }
}
```

## بهینه‌سازی عملکرد

### راهبردهای ذخیره‌سازی در حافظهٔ پنهان

```yaml
# azure.yaml - Redis cache integration
services:
  api:
    project: ./api
    host: containerapp
    env:
      REDIS_CONNECTION_STRING: ${REDIS_CONNECTION_STRING}
      CACHE_TTL: "3600"
```

```bicep
// Existing Azure Cache for Redis example; use Azure Managed Redis for new designs.
resource redisCache 'Microsoft.Cache/redis@2023-04-01' = {
  name: redisCacheName
  location: location
  properties: {
    sku: {
      name: 'Basic'
      family: 'C'
      capacity: 1
    }
    enableNonSslPort: false
    minimumTlsVersion: '1.2'
  }
}
```

Azure Cache for Redis Basic/Standard/Premium در مسیر [بازنشستگی](https://learn.microsoft.com/azure/azure-cache-for-redis/retirement-faq)قرار دارد؛ برای استقرارهای جدید از Azure Managed Redis استفاده کنید و از راهنمای احراز هویت به‌روز آن پیروی کنید/راهنما. پاسخ‌های AI ذخیره‌شده را بر اساس مجوز، مدل/، دستورالعمل‌ها و نسخهٔ داده محدوده‌بندی کنید و برایشان زمان انقضا تعیین کنید؛ هرگز پاسخ‌های خصوصی را فقط با استفاده از متن پرس‌وجو به اشتراک نگذارید.

### پیکربندی مقیاس‌گذاری خودکار

**منبع جزئی:** این تنظیمات مقیاس‌گذاری/ورودی را با یک Container App کامل، شامل محیط مدیریت‌شده، تصویر کانتینر و محدودیت‌های منابع، ادغام کنید. تعداد نسخه‌های بیشتر، سهمیهٔ مدل را افزایش نمی‌دهد.

```bicep
// Container App with auto-scaling
resource containerApp 'Microsoft.App/containerApps@2023-05-01' = {
  name: containerAppName
  location: location
  properties: {
    configuration: {
      ingress: {
        external: true
        targetPort: 8000
      }
    }
    template: {
      scale: {
        minReplicas: 1
        maxReplicas: 10
        rules: [
          {
            name: 'http-scaling'
            http: {
              metadata: {
                concurrentRequests: '30'
              }
            }
          }
        ]
      }
    }
  }
}
```

## عیب‌یابی مشکلات رایج

### مشکل ۱: سهمیهٔ OpenAI تمام شده است

**نشانه‌ها:**
- استقرار با خطاهای سهمیه ناموفق می‌شود
- خطاهای 429 در گزارش‌های برنامه

**راه‌حل‌ها:**
```bash
# Check current quota usage
az cognitiveservices usage list --location eastus

# Try a different region in a NEW disposable environment, not by moving resources
azd env new quota-region-test
azd env set AZURE_LOCATION westus2
azd up

# Alternative: select the ORIGINAL environment before reducing its capacity
# azd env select <original-environment>
azd env set AZURE_OPENAI_CAPACITY 10
azd provision
```

متغیر ظرفیت بالا فقط برای الگوی سفارشی‌ای کاربرد دارد که برای استفاده از آن پیکربندی شده باشد. برای نمونهٔ RAG، از `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY`استفاده کنید. برای انتقال منابع موجود درجا، مقدار `AZURE_LOCATION` را تغییر ندهید؛ برای منطقهٔ جدید محیط جداگانه‌ای ایجاد کنید و برای مهاجرت و/پاک‌سازی برنامه‌ریزی کنید.

### مشکل ۲: خطاهای احراز هویت

**نشانه‌ها:**
- 401/خطاهای 403 هنگام فراخوانی سرویس‌های AI
- پیام‌های «دسترسی رد شد»

**راه‌حل‌ها:**
```bash
# Verify role assignments
az role assignment list --scope /subscriptions/YOUR_SUB/resourceGroups/YOUR_RG

# Check managed identity configuration
az containerapp identity show --name YOUR_APP --resource-group YOUR_RG

# Validate Key Vault access
az keyvault secret show --vault-name YOUR_KV --name openai-api-key --query id -o tsv
```

### مشکل ۳: مشکلات استقرار مدل

**نشانه‌ها:**
- مدل‌ها در استقرار در دسترس نیستند
- نسخه‌های خاص مدل با خطا مواجه می‌شوند

**راه‌حل‌ها:**
```bash
# List available models by region
az cognitiveservices model list --location eastus

# Update model version in bicep template
# Check model capacity requirements
```

## الگوهای نمونه

این‌ها گزینه‌های جایگزین هستند، نه فرمان‌های متوالی. هرکدام را در یک پوشهٔ خالی جداگانه آغاز کنید. مقصد صریح `.` باعث می‌شود مقداردهی اولیه در پوشهٔ فعلی انجام شود؛ در غیر این صورت، AZD فعلی ممکن است پوشهٔ فرعی‌ای با نام الگو ایجاد کند، بی‌آن‌که پوشهٔ کاری پوستهٔ شما تغییر کند.

### برنامهٔ گفت‌وگوی RAG (Python)

**مخزن**: [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo)

**سرویس‌ها**: Azure OpenAI + Azure AI Search + Azure Container Apps + Azure Blob Storage

**توضیحات**: یک برنامهٔ مرجع گفت‌وگوی RAG برای پرسش دربارهٔ اسناد شما، با بازیابی از Azure AI Search. پیش از استفاده، مدل‌های پشتیبانی‌شده، ویژگی‌های اختیاری، راهنمای هزینه و سخت‌سازی برای محیط عملیاتیِ نمونهٔ فعلی را بررسی کنید؛ استقرار یک نمونه، برنامه را آمادهٔ محیط عملیاتی نمی‌کند.

**شروع سریع**:
```bash
azd init --template azure-search-openai-demo .
azd up
```

### برنامهٔ گفت‌وگوی RAG (.NET)

**مخزن**: [azure-search-openai-demo-csharp](https://github.com/Azure-Samples/azure-search-openai-demo-csharp)

**سرویس‌ها**: Azure OpenAI + Azure AI Search + Azure Container Apps + Semantic Kernel

**توضیحات**: نسخهٔ .NET/معادل# نمونهٔ گفت‌وگوی RAG با Python است. این نمونه با ASP.NET Core Minimal API و رابط کاربری Blazor WebAssembly ساخته شده است. گفت‌وگوی صوتی، پشتیبانی تصویری GPT-4o-mini و یک کلاینت دسکتاپ همراه .NET MAUI Blazor Hybrid را شامل می‌شود؛/همراه آن کلاینت موبایل نیز ارائه می‌شود.

**شروع سریع**:
```bash
azd init --template azure-search-openai-demo-csharp .
azd up
```

### برنامهٔ گفت‌وگوی RAG (Java)

**مخزن**: [azure-search-openai-demo-java](https://github.com/Azure-Samples/azure-search-openai-demo-java)

**سرویس‌ها**: Azure OpenAI + Azure AI Search + Azure Container Apps / AKS + Langchain4J + Azure Cosmos DB

**توضیحات**: نسخهٔ Java نمونهٔ گفت‌وگوی RAG که برای هماهنگ‌سازی AI از Langchain4J استفاده می‌کند. از معماری رویدادمحور ریزسرویس‌ها و چندین راهبرد جست‌وجو پشتیبانی می‌کند (متن، برداری، ترکیبی)، بارگذاری اسناد با Azure Document Intelligence و استقرار روی Azure Container Apps یا Azure Kubernetes Service.

**شروع سریع**:
```bash
azd init --template azure-search-openai-demo-java .
azd up
```

### همیار خرده‌فروشی سازمانی با Microsoft Foundry

**مخزن**: [contoso-chat](https://github.com/Azure-Samples/contoso-chat)

**سرویس‌ها**: Azure OpenAI + Microsoft Foundry + Prompty + Azure AI Search + Azure Container Apps + Azure Cosmos DB

**توضیحات**: همیار خرده‌فروشی سرتاسری مبتنی بر RAG که از Microsoft Foundry و Prompty استفاده می‌کند. چت‌بات خرده‌فروش Contoso Outdoor پاسخ‌ها را بر پایهٔ فهرست محصولات و داده‌های سفارش مشتریان ارائه می‌دهد. گردش‌کار کامل GenAIOps را نشان می‌دهد — نمونه‌سازی با Prompty، ارزیابی با ارزیاب‌های کمک‌گرفته از AI و استقرار در Container Apps با AZD.

**شروع سریع**:
```bash
azd init --template contoso-chat .
azd up
```

### برنامهٔ چندعاملی نویسندگی خلاق

**مخزن**: [contoso-creative-writer](https://github.com/Azure-Samples/contoso-creative-writer)

**سرویس‌ها**: Azure OpenAI + Azure AI Agent Service + Bing Grounding + Azure AI Search + Azure Container Apps

**توضیحات**: نمونه‌ای چندعاملی که هماهنگ‌سازی عامل‌های AI را با Prompty نشان می‌دهد. از یک عامل پژوهش استفاده می‌کند (Bing Grounding در Azure AI Agent Service)، یک عامل محصول (Azure AI Search)، یک عامل نویسنده و یک عامل ویراستار برای تولید مشارکتی مقاله‌های مستند. شامل CI/و CD همراه با ارزیابی در GitHub Actions است.

**شروع سریع**:
```bash
azd init --template contoso-creative-writer .
azd up
```

### گفت‌وگوی RAG بدون سرور (JavaScript/TypeScript)

**مخزن**: [serverless-chat-langchainjs](https://github.com/Azure-Samples/serverless-chat-langchainjs)

**سرویس‌ها**: Azure OpenAI + Azure Functions + Azure Static Web Apps + Azure Cosmos DB for NoSQL + LangChain.js

**توضیحات**: چت‌بات RAG کاملاً بدون سرور با LangChain.js که برای API از Azure Functions و برای میزبانی از Azure Static Web Apps استفاده می‌کند. از Azure Cosmos DB هم به‌عنوان مخزن برداری و هم به‌عنوان پایگاه دادهٔ تاریخچهٔ گفت‌وگو استفاده می‌کند. از توسعهٔ محلی با Ollama برای آزمایش بدون هزینه پشتیبانی می‌کند.

**شروع سریع**:
```bash
azd init --template serverless-chat-langchainjs .
azd up
```

### شتاب‌دهندهٔ راهکار گفت‌وگو با داده‌های شما

**مخزن**: [chat-with-your-data-solution-accelerator](https://github.com/Azure-Samples/chat-with-your-data-solution-accelerator)

**سرویس‌ها**: Microsoft Foundry + Azure Container Apps (وب/API/ورود داده) + Azure AI Search همراه با Cosmos DB، یا PostgreSQL همراه با pgvector

**توضیحات**: شتاب‌دهندهٔ گفت‌وگو با اتکا به اسناد و ارجاع‌دهی. نمونهٔ فعلی میزبان رابط کاربری React، بک‌اند FastAPI و کارگر ورود دادهٔ Functions را روی Container Apps اجرا می‌کند؛ گزینه‌های هماهنگ‌ساز Agent Framework و LangGraph هستند. پایگاه داده/و گزینه‌های بازیابی هنگام استقرار انتخاب می‌شوند. این نقطهٔ شروع است، نه سامانه‌ای آماده برای محیط عملیاتی؛ تصور نکنید نسخه‌های قدیمی‌تر App Service، Semantic Kernel یا Prompt Flow پیش‌فرض فعلی را توصیف می‌کنند.

**شروع سریع**:
```bash
azd init --template chat-with-your-data-solution-accelerator .
azd up
```

### عامل‌های سفر هوش مصنوعی — هماهنگ‌سازی چندعاملی MCP

**مخزن**: [azure-ai-travel-agents](https://github.com/Azure-Samples/azure-ai-travel-agents)

**سرویس‌ها**: Azure OpenAI + Microsoft Foundry + Azure Container Apps + MCP Servers (.NET، Python، Java، TypeScript)

**توضیحات**: برنامهٔ مرجع برای هماهنگ‌سازی چندعاملی AI با استفاده از سه چارچوب (LangChain.js، LlamaIndex.TS و Microsoft Agent Framework)است. این نمونه، سرورهای MCP را شامل می‌شود (Model Context Protocol) که به چهار زبان پیاده‌سازی شده‌اند و به‌صورت Azure Container Apps بدون سرور، همراه با پایش OpenTelemetry، مستقر می‌شوند.

**شروع سریع**:
```bash
azd init --template azure-ai-travel-agents .
azd up
```

> **الگوهای بیشتری را ببینید**: برای مشاهدهٔ [گالری الگوهای AI شگفت‌انگیز AZD](https://azure.github.io/awesome-azd/?tags=ai) و الگوهای موجود کنونی در زبان‌ها و سناریوهای مختلف، به آن مراجعه کنید. هر نمونهٔ پیوندشده یک مخزن خارجی است، نه نمونه‌ای محلی که این دوره ارائه کرده باشد؛ پیش از استقرار، پیش‌نیازهای فعلی و راهنمای محیط عملیاتی آن را بررسی کنید.

## گام‌های بعدی

1. **نمونه‌ها را امتحان کنید**: با یک الگوی ازپیش‌ساخته‌شده متناسب با کاربرد خود شروع کنید
2. **آن را متناسب با نیازهایتان سفارشی کنید**: زیرساخت و کد برنامه را تغییر دهید
3. **پایش را اضافه کنید**: مشاهده‌پذیری جامع را پیاده‌سازی کنید
4. **هزینه‌ها را بهینه کنید**: پیکربندی‌ها را با بودجهٔ خود تنظیم کنید
5. **استقرار خود را ایمن کنید**: الگوهای امنیتی سازمانی را پیاده‌سازی کنید
6. **به محیط عملیاتی مقیاس دهید**: ویژگی‌های چندمنطقه‌ای و دسترس‌پذیری بالا را اضافه کنید

## 🎯 تمرین‌های عملی

### تمرین ۱: استقرار برنامهٔ گفت‌وگوی مدل‌های Microsoft Foundry (۳۰ دقیقه)
**هدف**: استقرار و آزمایش یک برنامهٔ مرجع گفت‌وگوی AI

```bash
# Initialize template
mkdir ai-chat-demo && cd ai-chat-demo
azd init --template azure-search-openai-demo .

# Set environment variables
azd env set AZURE_LOCATION eastus2
azd env set AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY 30

# Deploy
azd up

# Test the application
azd show
# Open the web endpoint shown; do not assume a service name/JSON shape.

# Monitor AI operations
azd monitor

# Review the listed resources and confirm cleanup
azd down
```

**معیارهای موفقیت:**
- [ ] استقرار بدون خطای سهمیه تکمیل می‌شود
- [ ] رابط گفت‌وگو در مرورگر قابل دسترسی است
- [ ] می‌توان پرسش‌هایی مطرح کرد و پاسخ‌های مبتنی بر AI دریافت کرد
- [ ] Application Insights داده‌های تله‌متری را نشان می‌دهد
- [ ] منابع با موفقیت پاک‌سازی شده‌اند

**هزینه:** پیش از استقرار، راهنمای هزینهٔ فعلی نمونه و SKUهای انتخاب‌شده را بررسی کنید. صورتحساب تا زمان حذف منابع ادامه دارد؛ برآورد ثابت ۳۰ دقیقه‌ای برای همهٔ پیکربندی‌ها صدق نمی‌کند.

### تمرین ۲: پیکربندی استقرار چندمدلی (۴۵ دقیقه)
**هدف**: استقرار چند مدل AI با پیکربندی‌های متفاوت

**نقطهٔ شروع:** یک حساب Azure OpenAI موجود و یک ماژول گروه منبع AZD که بتواند این فایل را فراخوانی کند. با ویرایشگرتان فایلی به نام `infra/ai-models.bicep` با محتوای زیر ایجاد کنید. صرفاً به‌دلیل قرارگرفتن زیر این مسیر، به‌طور خودکار مستقر نمی‌شود `infra/`.

```bicep
param openAiAccountName string

resource openAi 'Microsoft.CognitiveServices/accounts@2023-05-01' existing = {
  name: openAiAccountName
}

// gpt-4.1-mini for general chat
resource gpt4omini 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAi
  name: 'gpt-4.1-mini'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'gpt-4.1-mini'
      version: '2025-04-14'
    }
  }
  sku: {
    name: 'Standard'
    capacity: 30
  }
}

// Text embedding for search
resource embedding 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAi
  name: 'text-embedding-3-large'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'text-embedding-3-large'
      version: '1'
    }
  }
  sku: {
    name: 'Standard'
    capacity: 50
  }
  dependsOn: [gpt4omini]
}
```

از ماژول محدوده‌بندی‌شده به گروه منبع که مالک حساب است، فراخوانی یک ماژول اضافه کنید (نام نماد را با نام واقعی حساب خود تطبیق دهید):

```bicep
module additionalModels 'ai-models.bicep' = {
  name: 'additional-models'
  params: {
    openAiAccountName: openAIAccount.name
  }
}
```

استقرارهای یکسان را در هر دو ماژول تعریف نکنید. اگر نقطهٔ ورودی AZD در محدودهٔ اشتراک است، این ماژول را از ماژول فرزندِ محدوده‌بندی‌شده به گروه منبع فراخوانی کنید و مسیر نسبی را تنظیم کنید. ماژول دربرگیرنده را با `az bicep build --file <path-to-containing-module>`بسازید، سپس:

```bash
azd provision
az cognitiveservices account deployment list \
  --name YOUR_OPENAI_ACCOUNT --resource-group YOUR_RG \
  --query "[].{deployment:name,model:properties.model.name,version:properties.model.version,capacity:sku.capacity}" -o table
```

**معیارهای موفقیت:**
- [ ] چندین مدل با موفقیت مستقر شده‌اند
- [ ] تنظیمات ظرفیت متفاوت اعمال شده‌اند
- [ ] مدل‌ها از طریق API در دسترس هستند
- [ ] می‌توان هر دو مدل را از برنامه فراخوانی کرد

### تمرین ۳: پیاده‌سازی پایش هزینه (۲۰ دقیقه)
**هدف**: راه‌اندازی هشدارهای بودجه و ردیابی هزینه

**نقطهٔ شروع:** الگوی بودجهٔ بالا و یک ماژول زیرساختِ محدوده‌بندی‌شده به گروه منبع. این منبع را با ویرایشگرتان اضافه کنید؛ مقدار `budgetStartDate` را از نگاشت پارامترهایتان ارسال کنید (اگر پارامتر از قبل تعریف شده است، آن را دوباره تعریف نکنید). گیرنده را جایگزین کنید و مطمئن شوید مجوز نوشتن بودجه را دارید.

```bicep
param budgetStartDate string
resource budget 'Microsoft.Consumption/budgets@2024-08-01' = {
  name: 'ai-monthly-budget'
  properties: {
    timePeriod: {
      startDate: budgetStartDate
    }
    timeGrain: 'Monthly'
    amount: 200
    category: 'Cost'
    notifications: {
      notification1: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 80
        contactEmails: ['your-email@example.com']
      }
      notification2: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 100
        contactEmails: ['your-email@example.com']
      }
    }
  }
}
```

```bash
# Deploy budget alert
azd provision

# Verify the budget at its resource-group scope
az rest --method get \
  --url "https://management.azure.com/subscriptions/YOUR_SUB/resourceGroups/YOUR_RG/providers/Microsoft.Consumption/budgets/ai-monthly-budget?api-version=2024-08-01"
```

انتظار می‌رود پاسخ شامل `amount: 200`، هر دو آستانه و گیرندهٔ شما باشد. بخش Cost Management را در پورتال برای مشاهدهٔ هزینه‌های واقعی بررسی کنید؛ داده‌های هزینه با تأخیر به‌روز می‌شوند و لازم نیست در یک تمرین کوتاه هشداری فعال شود.

**معیارهای موفقیت:**
- [ ] هشدار بودجه در Azure ایجاد شده است
- [ ] اعلان‌های ایمیلی پیکربندی شده‌اند
- [ ] داده‌های هزینه در Azure Portal قابل مشاهده‌اند
- [ ] آستانه‌های بودجه به‌درستی تنظیم شده‌اند

## 💡 پرسش‌های متداول

<details>
<summary><strong>چطور می‌توانم هزینه‌های مدل‌های Microsoft Foundry را هنگام توسعه کاهش دهم؟</strong></summary>

1. **قیمت‌گذاری را بررسی کنید**: برای مدل‌های Azure OpenAI هیچ سهمیهٔ رایگان ماهانهٔ همگانیِ ۵۰٬۰۰۰ توکنی وجود ندارد
2. **ظرفیت را متناسب انتخاب کنید**: ظرفیت `10` برای این مدل‌های متنی Standard معمولاً معادل ۱۰٬۰۰۰ TPM است، نه ۱۰ TPM. کاهش این محدودیت نرخ، قیمت هر توکن را کاهش نمی‌دهد
3. **از azd down استفاده کنید**: منابع موقتی را زمانی که فعالانه در حال توسعه نیستید حذف کنید (این کار به‌معنای آزادسازی تخصیص نیست)
4. **پاسخ‌ها را ذخیره کنید**: برای پرس‌وجوهای تکراری، حافظهٔ پنهان Redis را پیاده‌سازی کنید
5. **از مهندسی پرامپت استفاده کنید**: با پرامپت‌های کارآمد، مصرف توکن را کاهش دهید

```bash
# Development configuration
azd env set AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY 10
azd provision
# Caching requires application code and infrastructure; no universal AZD toggle.
```
</details>

<details>
<summary><strong>تفاوت مدل‌های Microsoft Foundry با API شرکت OpenAI چیست؟</strong></summary>

**مدل‌های Microsoft Foundry**:
- امنیت و انطباق سازمانی
- یکپارچه‌سازی با شبکهٔ خصوصی
- تضمین‌های SLA
- احراز هویت با هویت مدیریت‌شده
- سهمیه‌های بالاتر در دسترس است

**API شرکت OpenAI**: یک ارائه‌دهندهٔ جداگانه است/که API مختص خود را با دسترس‌پذیری مدل، قیمت‌گذاری، احراز هویت و گزینه‌های اتصال سازمانی ویژهٔ خود ارائه می‌دهد. پیشنهادهای فعلی را مقایسه کنید و فرض نکنید که این سرویس فقط از طریق اینترنت عمومی در دسترس است یا همیشه زودتر از بقیه مدل‌ها را عرضه می‌کند.

بر اساس نیازهای سازمانتان انتخاب کنید؛ نمونه‌های هویت مدیریت‌شده و پیوند خصوصیِ مختص Azure در این دوره برای سرویس‌های میزبانی‌شده در Azure هستند، نه برای همهٔ ارائه‌دهندگان مدل/در فهرست Foundry.
</details>

<details>
<summary><strong>چطور خطاهای تمام‌شدن سهمیهٔ مدل‌های Microsoft Foundry را مدیریت کنم؟</strong></summary>

```bash
# Check current quota
az cognitiveservices usage list --location eastus2

# Try different region
azd env new quota-region-test
azd env set AZURE_LOCATION westus2
azd up

# Alternative: select the original environment before reducing capacity
# azd env select <original-environment>
azd env set AZURE_OPENAI_CAPACITY 10
azd provision

# Request quota increase
# Go to Azure Portal > Quotas > Request increase
```
</details>

<details>
<summary><strong>آیا می‌توانم از داده‌های خودم با مدل‌های Microsoft Foundry استفاده کنم؟</strong></summary>

بله! از **Azure AI Search** برای RAG استفاده کنید (تولید افزوده‌شده با بازیابی):

```yaml
# azure.yaml
services:
  ai:
    project: ./api
    host: containerapp
    env:
      AZURE_SEARCH_ENDPOINT: ${AZURE_SEARCH_ENDPOINT}
      AZURE_SEARCH_INDEX: ${AZURE_SEARCH_INDEX}
      AZURE_OPENAI_ENDPOINT: ${AZURE_OPENAI_ENDPOINT}
```

به الگوی [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) مراجعه کنید.
</details>

<details>
<summary><strong>چگونه از نقاط پایانی مدل‌های هوش مصنوعی محافظت کنم؟</strong></summary>

**بهترین روش‌ها**:
1. از هویت مدیریت‌شده استفاده کنید (بدون کلیدهای API)
2. نقاط پایانی خصوصی را فعال کنید
3. گروه‌های امنیتی شبکه را پیکربندی کنید
4. محدودسازی نرخ درخواست را پیاده‌سازی کنید
5. برای اسرار از Azure Key Vault استفاده کنید

```bicep
// Managed Identity authentication
resource webAppIdentity 'Microsoft.ManagedIdentity/userAssignedIdentities@2023-01-31' = {
  name: 'web-identity'
  location: location
}

resource openAIRoleAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  scope: openAIAccount
  name: guid(openAIAccount.id, webAppIdentity.id)
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '5e0bd9bd-7b93-4f28-af87-19fc36ad61bd')
    principalId: webAppIdentity.properties.principalId
  }
}
```
</details>

## انجمن و پشتیبانی

- **دیسکورد Microsoft Foundry**: [#کانال Azure](https://discord.gg/microsoft-azure)
- **گیت‌هاب AZD**: [مسائل و گفتگوها](https://github.com/Azure/azure-dev)
- **Microsoft Learn**: [مستندات رسمی](https://learn.microsoft.com/azure/ai-studio/)
- **مهارت‌های عامل**: [مهارت Microsoft Foundry در skills.sh](https://skills.sh/microsoft/github-copilot-for-azure/microsoft-foundry) - مهارت‌های عامل Azure و Foundry را با استفاده از در ویرایشگرتان نصب کنید `npx skills add microsoft/github-copilot-for-azure`

---

**پیمایش فصل‌ها:**
- **📚 صفحه اصلی دوره**: [AZD برای مبتدیان](../../README.md)
- **📖 فصل فعلی**: فصل 2 - توسعه با رویکرد AI-First
- **⬅️ فصل قبل**: [فصل 1: اولین پروژه شما](../chapter-01-foundation/first-project.md)
- **➡️ بعدی**: [عامل‌های هوش مصنوعی](agents.md)
- **🚀 فصل بعدی**: [فصل 3: پیکربندی](../chapter-03-configuration/configuration.md)

**به کمک نیاز دارید؟?** به گفتگوهای انجمن ما بپیوندید یا در مخزن یک مسئله ثبت کنید. انجمن Azure AI + AZD اینجاست تا به شما در موفقیت کمک کند!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->