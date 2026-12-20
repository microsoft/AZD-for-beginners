# آزمایشگاه کارگاه هوش مصنوعی: آماده‌سازی راهکارهای هوش مصنوعی برای استقرار با AZD

**پیمایش فصل‌ها:**
- **📚 صفحه اصلی دوره**: [AZD برای مبتدیان](../../README.md)
- **📖 فصل جاری**: فصل ۲ - توسعه با رویکرد هوش مصنوعی‌محور
- **⬅️ قبلی**: [استقرار مدل هوش مصنوعی](ai-model-deployment.md)
- **➡️ بعدی**: [بهترین شیوه‌های هوش مصنوعی در محیط تولید](../chapter-08-production/production-ai-practices.md)
- **🚀 فصل بعدی**: [فصل ۳: پیکربندی](../chapter-03-configuration/configuration.md)

## نمای کلی کارگاه

این آزمایشگاه عملی، توسعه‌دهندگان را در فرایند استفاده از یک الگوی هوش مصنوعی موجود و استقرار آن با Azure Developer CLI راهنمایی می‌کند (AZD). الگوهای ضروری برای استقرار هوش مصنوعی در محیط تولید با استفاده از سرویس‌های Microsoft Foundry را خواهید آموخت.

> **بازبینی انتشار (2026-11-04):** دستورالعمل‌های فرمان AZD و نام‌های پیکربندی نمونه با `azd` `1.37.2` نسخه و پیکربندی فعلی نمونه پیوندشده تطبیق داده شدند. این بازبینی مستندات است، نه اعتبارسنجی استقرار زنده. آزمایشگاه RAG به افزونه عامل نیاز ندارد؛ برای ارزیابی عامل‌ها، از افزونه جداگانه `azure.ai.evaluations` و [گردش‌کار ارزیابی فعلی](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks)استفاده کنید، نه از فرمان‌های قدیمی ارزیابی عامل.

**مدت‌زمان:** ۲ تا ۳ ساعت  
**سطح:** متوسط  
**پیش‌نیازها:** آشنایی مقدماتی با Azure، آشنایی با مفاهیم هوش مصنوعی/و یادگیری ماشین

## 🎓 اهداف آموزشی

در پایان این کارگاه می‌توانید:
- ✅ یک الگوی موجود AZD هوش مصنوعی را بررسی کنید و برای تبدیل برنامه خودتان برنامه‌ریزی کنید
- ✅ سرویس‌های Microsoft Foundry را با AZD پیکربندی کنید
- ✅ مدیریت امن اعتبارنامه‌ها را برای سرویس‌های هوش مصنوعی پیاده‌سازی کنید
- ✅ یک برنامه مرجع هوش مصنوعی را همراه با نظارت مستقر کنید
- ✅ مشکلات رایج استقرار هوش مصنوعی را عیب‌یابی کنید

## پیش‌نیازها

### ابزارهای موردنیاز
- [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd) نصب‌شده
- [Azure CLI](https://docs.microsoft.com/cli/azure/install-azure-cli) نصب‌شده
- [Git](https://git-scm.com/) نصب‌شده
- ویرایشگر کد (استفاده از VS Code پیشنهاد می‌شود)

این بلوک‌های فرمان از دستور زبان Bash استفاده می‌کنند (از جمله ادامه‌دادن فرمان در خط بعد و `grep`). در Windows از Git Bash/یا WSL استفاده کنید، یا فرمان‌ها را به PowerShell تبدیل کنید. همچنین ابزارهای زبان، مدیر بسته و کانتینرِ فهرست‌شده در [راهنمای راه‌اندازی محیط محلی نمونه](https://github.com/Azure-Samples/azure-search-openai-demo#local-environment).

### منابع Azure
- اشتراک Azure با مجوزهای تأمین منابع و تخصیص نقش (نقش Contributor به‌تنهایی نمی‌تواند تخصیص‌های RBAC ایجاد کند؛ از یک مدیر نقش مجاز یا معادل مستندشده در نمونه استفاده کنید)
- دسترسی به سرویس‌های Microsoft Foundry Models (یا امکان درخواست دسترسی)
- مجوزهای ایجاد گروه منابع

### پیش‌نیازهای دانشی
- درک مقدماتی سرویس‌های Azure
- آشنایی با رابط‌های خط فرمان
- مفاهیم مقدماتی هوش مصنوعی/و یادگیری ماشین (APIها، مدل‌ها، اعلان‌ها)

## راه‌اندازی آزمایشگاه

### مرحله ۱: آماده‌سازی محیط

1. **نصب ابزارها را تأیید کنید:**
```bash
# Check AZD installation
azd version

# Check Azure CLI
az --version

# Login to Azure for AZD workflows
azd auth login

# Login to Azure CLI only if you plan to run az commands during diagnostics
az login
```

اگر با چند مستأجر کار می‌کنید یا اشتراکتان به‌طور خودکار شناسایی نمی‌شود، دوباره تلاش کنید با `azd auth login --tenant-id <tenant-id>`.

2. **مخزن کارگاه را شبیه‌سازی کنید:**
```bash
git clone https://github.com/Azure-Samples/azure-search-openai-demo
cd azure-search-openai-demo
```

## ماژول ۱: درک ساختار AZD برای برنامه‌های هوش مصنوعی

### ساختار یک الگوی AZD آماده برای هوش مصنوعی

فایل‌های کلیدی یک الگوی AZD آماده برای هوش مصنوعی را بررسی کنید:

```
azure-search-openai-demo/
├── azure.yaml              # AZD configuration
├── infra/                   # Infrastructure as Code
│   ├── main.bicep          # Main infrastructure template
│   ├── main.parameters.json # Environment parameters
│   ├── core/               # Shared infrastructure modules
│   └── app/                # Application-specific infrastructure
├── app/                    # Backend, frontend, and optional ingestion functions
├── scripts/               # Deployment scripts
└── .azure/               # AZD environment files
```

نمونه بررسی‌شده ممکن است تغییر کند؛ `.azure/` پس از مقداردهی اولیه محیط ایجاد می‌شود و لزوماً در شبیه‌سازی تازه وجود ندارد. محتوای واقعی مخزن دریافت‌شده را بررسی کنید و برای انطباق با این طرح‌واره، پوشه‌های گمشده نسازید.

### **تمرین آزمایشگاهی ۱.۱: بررسی پیکربندی**

1. **فایل azure.yaml را بررسی کنید:**
```bash
cat azure.yaml
```

**مواردی که باید بررسی کنید:**
- تعریف سرویس‌ها برای مؤلفه‌های هوش مصنوعی
- نگاشت متغیرهای محیطی
- پیکربندی‌های میزبان

2. **زیرساخت main.bicep را بررسی کنید:**
```bash
cat infra/main.bicep
```

**الگوهای کلیدی هوش مصنوعی که باید شناسایی شوند:**
- تأمین سرویس Microsoft Foundry Models
- یکپارچه‌سازی Azure AI Search
- مدیریت امن کلیدها
- پیکربندی‌های امنیت شبکه

### **موضوع بحث:** اهمیت این الگوها برای هوش مصنوعی

- **وابستگی‌های سرویس**: برنامه‌های هوش مصنوعی اغلب به چند سرویس هماهنگ نیاز دارند
- **امنیت**: کلیدهای API و نقاط پایانی باید به‌شکلی امن مدیریت شوند
- **مقیاس‌پذیری**: بارهای کاری هوش مصنوعی نیازمندی‌های مقیاس‌پذیری ویژه‌ای دارند
- **مدیریت هزینه**: اگر سرویس‌های هوش مصنوعی به‌درستی پیکربندی نشوند، ممکن است پرهزینه باشند

## ماژول ۲: نخستین برنامه هوش مصنوعی خود را مستقر کنید

### مرحله ۲.۱: مقداردهی اولیه محیط

1. **یک محیط AZD جدید ایجاد کنید:**
```bash
azd env new myai-workshop
```

2. **پارامترهای موردنیاز را تنظیم کنید:**
```bash
# Set your preferred Azure region
azd env set AZURE_LOCATION eastus

# Optional: select a chat model supported by your region and quota
azd env set AZURE_OPENAI_CHATGPT_MODEL gpt-4.1-mini
```

### مرحله ۲.۲: زیرساخت و برنامه را مستقر کنید

1. **با AZD مستقر کنید:**
```bash
azd up
```

**در طول `azd up`:**
- ✅ سرویس Microsoft Foundry Models را تأمین می‌کند
- ✅ سرویس Azure AI Search را ایجاد می‌کند
- ✅ برای پشتیبان و رابط کاربری همراه آن، Azure Container Apps را راه‌اندازی می‌کند (پیش‌فرض نمونه فعلی)
- ✅ شبکه و امنیت را پیکربندی می‌کند
- ✅ کد برنامه را مستقر می‌کند
- ✅ نظارت و ثبت وقایع را راه‌اندازی می‌کند

2. **پیشرفت استقرار را زیر نظر بگیرید** و منابعی را که در حال ایجاد هستند یادداشت کنید.

### مرحله ۲.۳: استقرار خود را تأیید کنید

1. **منابع مستقرشده را بررسی کنید:**
```bash
azd show
```

2. **برنامه مستقرشده را باز کنید:**
```bash
azd show
```

نقطه پایانی وب نمایش‌داده‌شده در `azd show` خروجی را باز کنید.

3. **قابلیت هوش مصنوعی را آزمایش کنید:**
   - به برنامه وب بروید
   - پرس‌وجوهای نمونه را امتحان کنید
   - عملکرد پاسخ‌های هوش مصنوعی را تأیید کنید

### **تمرین آزمایشگاهی ۲.۱: تمرین عیب‌یابی**

**سناریو**: استقرار شما موفق بود، اما هوش مصنوعی پاسخ نمی‌دهد.

**موارد رایجی که باید بررسی شوند:**
1. **احراز هویت**: هویت مدیریت‌شده و تخصیص نقش‌ها را بررسی کنید؛ کلیدهای API را فقط در صورتی بررسی کنید که عمداً احراز هویت مبتنی بر کلید را فعال کرده‌اید
2. **دردسترس‌بودن مدل**: بررسی کنید منطقه شما از مدل پشتیبانی می‌کند یا نه
3. **اتصال شبکه**: مطمئن شوید سرویس‌ها می‌توانند با یکدیگر ارتباط برقرار کنند
4. **مجوزهای RBAC**: تأیید کنید برنامه می‌تواند به OpenAI دسترسی داشته باشد

**فرمان‌های اشکال‌زدایی:**
```bash
# Check environment variables
azd env get-values

# Open the selected environment's logging view
azd monitor --logs

# Check OpenAI deployment status
az cognitiveservices account deployment list --name YOUR_OPENAI_NAME --resource-group YOUR_RG
```

## ماژول ۳: سفارشی‌سازی برنامه‌های هوش مصنوعی برای نیازهای شما

### مرحله ۳.۱: پیکربندی هوش مصنوعی را تغییر دهید

1. **مدل OpenAI را به‌روزرسانی کنید:**
```bash
# Change to a different model (if available in your region)
azd env set AZURE_OPENAI_CHATGPT_MODEL gpt-4.1

# Apply the model infrastructure change, then deploy the application
azd up
```

2. **سرویس‌های هوش مصنوعی بیشتری اضافه کنید:**

ویرایش کنید `infra/main.bicep` تا Document Intelligence را اضافه کنید:

مورد زیر قطعه‌ای صرفاً نمایشی است، نه یک الگوی کامل. ممکن است نمونه از قبل سرویس‌های پردازش اسناد را تأمین کند: پیش از افزودن منابع تکراری، زیرساخت فعلی آن را بررسی کنید. برای افزودن سفارشی باید خروجی‌ها، هویت‌ها و پیکربندی برنامه را به هم متصل کنید.

```bicep
// Add to main.bicep
resource documentIntelligence 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: 'doc-intel-${uniqueString(resourceGroup().id)}'
  location: location
  kind: 'FormRecognizer'
  sku: {
    name: 'F0'  // Free tier for workshop
  }
  properties: {
    customSubDomainName: 'doc-intel-${uniqueString(resourceGroup().id)}'
  }
}
```

### مرحله ۳.۲: پیکربندی‌های ویژه هر محیط

**بهترین روش**: پیکربندی‌های متفاوت برای توسعه و محیط تولید.

1. **یک محیط تولید ایجاد کنید:**
```bash
azd env new myai-production
```

2. **پارامترهای ویژه محیط تولید را تنظیم کنید:**
```bash
# Use the sample's actual Search SKU parameter
azd env set AZURE_SEARCH_SERVICE_SKU standard

# Enable private endpoints using the sample's parameter
azd env set AZURE_USE_PRIVATE_ENDPOINT true
```

این نام‌ها از [main.parameters.json](https://github.com/Azure-Samples/azure-search-openai-demo/blob/main/infra/main.parameters.json). `azd env set` یک مقدار را ذخیره می‌کند، اما متغیری دلخواه را مؤثر نمی‌کند: الگو باید از آن استفاده کند. نمونه را بررسی کنید [راهنمای جداسازی شبکه](https://github.com/Azure-Samples/azure-search-openai-demo/blob/main/docs/deploy_private.md) را پیش از غیرفعال‌کردن دسترسی عمومی، و برای اعمال تغییرات زیرساخت از `azd up` استفاده کنید. SKU مربوط به OpenAI `S0` به‌تنهایی توان عملیاتی مدل را تعیین نمی‌کند؛ نوع و ظرفیت استقرار مدل نیز مؤثرند.

### **تمرین آزمایشگاهی ۳.۱: بهینه‌سازی هزینه**

**چالش**: الگو را برای توسعه‌ای مقرون‌به‌صرفه پیکربندی کنید.

**وظایف:**
1. محیط آزمایشگاهی دورریختنی را انتخاب کنید: `azd env select myai-workshop`.
2. SKU فعلی Search و ظرفیت مدل را از `infra/main.parameters.json` و محیط انتخاب‌شده ثبت کنید.
3. پس از تأیید سهمیه منطقه‌ای مدل، از ورودی‌های پشتیبانی‌شده زیر استفاده کنید/:
   ```bash
   azd env set AZURE_SEARCH_SERVICE_SKU basic
   azd env set AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY 10
   azd up
   ```
۴. SKU مربوط به Search و ظرفیت استقرار را در پورتال تأیید کنید و تفاوت را با ماشین‌حساب قیمت‌گذاری برآورد کنید. انتظار نداشته باشید داده‌های صورت‌حساب فوراً به‌روزرسانی شوند.

**معیارهای موفقیت:** Search از Basic استفاده می‌کند، استقرار گفت‌وگو ظرفیت پشتیبانی‌شده درخواستی را دارد و برنامه همچنان به یک پرسش نمونه پاسخ می‌دهد. ظرفیت `10` یک تخصیص محدودیت نرخ است، نه تخفیف قیمت توکن. تغییر رده Search ممکن است محدود باشد یا به ایجاد دوباره منابع نیاز داشته باشد؛ روی منابع محیط تولید آزمایش نکنید. F0 مختص سرویس است و SKU مدل Azure OpenAI نیست.

## ماژول ۴: امنیت و بهترین روش‌های محیط تولید

### مرحله ۴.۱: مدیریت امن اعتبارنامه‌ها

**چالش فعلی**: بسیاری از برنامه‌های هوش مصنوعی کلیدهای API را در کد ثابت می‌کنند یا از فضای ذخیره‌سازی ناامن استفاده می‌کنند.

**راهکار AZD**: یکپارچه‌سازی هویت مدیریت‌شده و Key Vault.

1. **پیکربندی امنیتی الگوی خود را بررسی کنید:**
```bash
# Look for Key Vault and Managed Identity configuration
grep -r "keyVault\|managedIdentity" infra/
```

2. **عملکرد هویت مدیریت‌شده را تأیید کنید:**
```bash
# For the sample's default Container Apps host
az containerapp identity show --name YOUR_CONTAINER_APP_NAME --resource-group YOUR_RG
```

### مرحله ۴.۲: امنیت شبکه

1. **نقاط پایانی خصوصی را فعال کنید** با استفاده از پیکربندی شبکه پشتیبانی‌شده نمونه (اگر قبلاً پیکربندی نشده است).

برای الگوی خودتان، این قطعه نمایشی اتصال نقطه پایانی OpenAI را نشان می‌دهد. همچنین به VNet، پیکربندی DNS خصوصی و اتصال برنامه نیاز دارد؛ آن را بدون تغییر در نمونه‌ای که از قبل ماژول‌های نقطه پایانی خصوصی دارد جای‌گذاری نکنید:
```bicep
// Private endpoint for OpenAI
resource openAIPrivateEndpoint 'Microsoft.Network/privateEndpoints@2023-04-01' = {
  name: 'pe-openai-${uniqueString(resourceGroup().id)}'
  location: location
  properties: {
    subnet: {
      id: vnet.properties.subnets[0].id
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

### مرحله ۴.۳: نظارت و مشاهده‌پذیری

1. **Application Insights را پیکربندی کنید:**
```bash
# Application Insights should be automatically configured
# Check the configuration:
az monitor app-insights component show --app YOUR_APP_INSIGHTS_NAME --resource-group YOUR_RG
```

2. **یکپارچه‌سازی Application Insights نمونه را فعال کنید:**
```bash
azd env set AZURE_USE_APPLICATION_INSIGHTS true
azd up
azd monitor --overview
```

ابزارگذاری نمونه تله‌متری تولید می‌کند؛ یک تنظیم دلخواه `OPENAI_MONITOR_ENABLED` معیارهای هوش مصنوعی را فعال نمی‌کند. ردگیری‌ها را برای فراخوانی‌های مدل، تأخیر، خطاها و میزان استفاده از توکن بررسی کنید و از ثبت اعلان‌ها یا پاسخ‌های حساس بپرهیزید.

### **تمرین آزمایشگاهی ۴.۱: ممیزی امنیتی**

**وظیفه**: استقرار خود را از نظر بهترین روش‌های امنیتی بررسی کنید.

**فهرست بررسی:**
- [ ] هیچ راز ثابتی در کد یا پیکربندی وجود ندارد
- [ ] برای احراز هویت سرویس‌به‌سرویس از هویت مدیریت‌شده استفاده شده است
- [ ] Key Vault پیکربندی حساس را ذخیره می‌کند
- [ ] دسترسی شبکه به‌درستی محدود شده است
- [ ] نظارت و ثبت وقایع فعال هستند

## ماژول ۵: تبدیل برنامه هوش مصنوعی خودتان

### مرحله ۵.۱: برگه ارزیابی

**پیش از تبدیل برنامه‌تان،**, به این پرسش‌ها پاسخ دهید:

1. **معماری برنامه:**
   - برنامه شما از چه سرویس‌های هوش مصنوعی استفاده می‌کند؟
   - به چه منابع محاسباتی نیاز دارد؟
   - آیا به پایگاه داده نیاز دارد؟
   - وابستگی میان سرویس‌ها چیست؟

2. **نیازمندی‌های امنیتی:**
   - برنامه شما با چه داده‌های حساسی سروکار دارد؟
   - چه الزاماتی برای انطباق دارید؟
   - آیا به شبکه خصوصی نیاز دارید؟

3. **نیازمندی‌های مقیاس‌پذیری:**
   - بار موردانتظار شما چقدر است؟
   - آیا به مقیاس‌پذیری خودکار نیاز دارید؟
   - آیا نیازمندی منطقه‌ای دارید؟

### مرحله ۵.۲: الگوی AZD خود را ایجاد کنید

**برای تبدیل برنامه‌تان از این الگو پیروی کنید:**

**فقط اسکلت اولیه:** این بخش کد منبع برنامه وب،/زیرساخت میزبان، استقرار مدل، هویت،/RBAC یا یک برنامه کامل ارائه نمی‌کند `main.parameters.json`. نمونه Bicep با دامنه گروه منابع، ترکیب ماژول‌ها را نشان می‌دهد؛ نقطه ورودی معمول AZD با دامنه اشتراک باید یک گروه منابع ایجاد کند و ماژول را در آن دامنه فراخوانی کند. انتظار نداشته باشید `azd up` که پس از کپی‌کردن این قطعه‌ها، یک برنامه کامل مستقر کند. برای یک نمونه پایه قابل‌اجرا، همچنان از الگوی RAG در ماژول ۱ استفاده کنید.

1. **ساختار پایه را ایجاد کنید:**
```bash
mkdir my-ai-app-azd
cd my-ai-app-azd

# Initialize AZD template
azd init --template minimal .
```

2. **azure.yaml را ایجاد کنید:**
```yaml
# Metadata
name: my-ai-app
metadata:
  template: my-ai-app-template@0.0.1-beta

# Services definition
services:
  api:
    project: ./api
    host: containerapp
  web:
    project: ./web
    host: staticwebapp
    
# Hooks for custom deployment logic  
hooks:
  predeploy:
    shell: sh
    run: echo "Preparing AI models..."
```

3. **الگوهای زیرساخت را ایجاد کنید:**

**infra/main.bicep** - الگوی اصلی:
```bicep
@description('Primary location for all resources')
param location string = resourceGroup().location

@description('Name of the OpenAI service')
param openAIServiceName string = 'openai-${uniqueString(resourceGroup().id)}'

// Your AI services here
module openAI 'modules/openai.bicep' = {
  name: 'openai'
  params: {
    name: openAIServiceName
    location: location
  }
}
```

**infra/modules/openai.bicep** - ماژول OpenAI:
```bicep
@description('Name of the OpenAI service')
param name string

@description('Location for the OpenAI service')
param location string

resource openAIAccount 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: name
  location: location
  kind: 'OpenAI'
  sku: {
    name: 'S0'
  }
  properties: {
    customSubDomainName: name
    disableLocalAuth: true
  }
}

output endpoint string = openAIAccount.properties.endpoint
output name string = openAIAccount.name
```

### **تمرین آزمایشگاهی ۵.۱: چالش ایجاد الگو**

**چالش**: یک الگوی AZD برای برنامه هوش مصنوعی پردازش اسناد ایجاد کنید.

**نیازمندی‌ها:**
- Microsoft Foundry Models برای تحلیل محتوا
- Document Intelligence برای OCR
- Storage Account برای بارگذاری اسناد
- Function App برای منطق پردازش
- برنامه وب برای رابط کاربری

**امتیازهای اضافه:**
- مدیریت مناسب خطا را اضافه کنید
- برآورد هزینه را در نظر بگیرید
- داشبوردهای نظارتی راه‌اندازی کنید

## ماژول ۶: عیب‌یابی مشکلات رایج

### مشکلات رایج استقرار

#### مشکل ۱: سهمیه سرویس OpenAI تمام شده است
**نشانه‌ها:** استقرار با خطای سهمیه ناموفق می‌شود
**راهکارها:**
```bash
# Check current quotas
az cognitiveservices usage list --location eastus

# Request quota increase, OR try a new disposable environment in another region.
# Azure resources cannot be relocated merely by changing AZURE_LOCATION.
azd env new myai-quota-test
azd env set AZURE_LOCATION westus2
azd up
```

#### مشکل ۲: مدل در منطقه دردسترس نیست
**نشانه‌ها:** پاسخ‌های هوش مصنوعی ناموفق هستند یا استقرار مدل خطا می‌دهد
**راهکارها:**
```bash
# Check model availability by region
az cognitiveservices model list --location eastus

# Update to available model
azd env set AZURE_OPENAI_CHATGPT_MODEL gpt-4.1-mini
azd up
```

#### مشکل ۳: مشکلات مجوز
**نشانه‌ها:** خطاهای 403 Forbidden هنگام فراخوانی سرویس‌های هوش مصنوعی
**راهکارها:**
```bash
# Check role assignments
az role assignment list --scope /subscriptions/YOUR_SUB/resourceGroups/YOUR_RG

# Add missing roles
az role assignment create \
  --assignee YOUR_PRINCIPAL_ID \
  --role "Cognitive Services OpenAI User" \
  --scope /subscriptions/YOUR_SUB/resourceGroups/YOUR_RG
```

### مشکلات کارایی

#### مشکل ۴: پاسخ‌های کند هوش مصنوعی
**مراحل بررسی:**
1. معیارهای کارایی را در Application Insights بررسی کنید
2. معیارهای سرویس OpenAI را در پورتال Azure بررسی کنید
3. اتصال و تأخیر شبکه را تأیید کنید

**راهکارها:**
- برای پرس‌وجوهای رایج از حافظه نهان استفاده کنید
- مدل OpenAI متناسب با مورد استفاده خود را به‌کار ببرید
- فقط پس از بررسی محدودیت RPM مدل، نمونه‌های برنامه را افزایش دهید/محدودیت‌های TPM؛ استقرارهای Azure OpenAI تنظیم عمومی «همتای خواندنی» به سبک پایگاه داده ارائه نمی‌کنند

### **تمرین آزمایشگاهی ۶.۱: چالش اشکال‌زدایی**

**سناریو**: استقرار شما موفق بود، اما برنامه خطاهای 500 برمی‌گرداند.

**وظایف اشکال‌زدایی:**
1. گزارش‌های برنامه را بررسی کنید
2. اتصال سرویس را تأیید کنید
3. آزمایش احراز هویت
4. بازبینی پیکربندی

**ابزارهای مورد استفاده:**
- `azd show` برای نمای کلی استقرار
- پرتال Azure برای مشاهده گزارش‌های تفصیلی سرویس
- Application Insights برای تله‌متری برنامه

## ماژول ۷: پایش و بهینه‌سازی

### مرحله ۷.۱: راه‌اندازی پایش جامع

1. **ایجاد داشبوردهای سفارشی:**

به پرتال Azure بروید و داشبوردی با موارد زیر ایجاد کنید:
- تعداد درخواست‌ها و تأخیر OpenAI
- نرخ خطاهای برنامه
- میزان استفاده از منابع
- ردیابی هزینه

2. **راه‌اندازی هشدارها:**
```bash
# Failed-request count on the Application Insights component (not a percentage)
az monitor metrics alert create \
  --name "AI-App-Failed-Requests" \
  --resource-group YOUR_RG \
  --scopes YOUR_APPLICATION_INSIGHTS_RESOURCE_ID \
  --condition "count requests/failed > 10" \
  --window-size 5m \
  --evaluation-frequency 1m \
  --description "More than 10 failed requests in five minutes"
```

بررسی کنید که مؤلفه تله‌متری درخواست‌ها را منتشر می‌کند و اگر به اعلان نیاز دارید، یک گروه اقدام اضافه کنید. این معیار یک شمارش است، نه درصد شکست؛ برای هشدار مبتنی بر نرخ، به یک پرس‌وجو و مخرج مناسب نیاز است.

### مرحله ۷.۲: بهینه‌سازی هزینه

1. **تحلیل هزینه‌های فعلی:**
```bash
# Set a recent reporting window supported by your billing account.
az consumption usage list --start-date YYYY-MM-DD --end-date YYYY-MM-DD
```

جای‌نگهدارهای تاریخ را جایگزین کنید. پشتیبانی از API مصرف بسته به توافق‌نامه صورت‌حساب متفاوت است؛ اگر جزئیات مصرف در دسترس نیست، از Cost Management در پرتال استفاده کنید. هزینه‌ها با تأخیر به‌روزرسانی می‌شوند و معیار آزمون بلادرنگ نیستند.

2. **اعمال کنترل‌های هزینه:**
- راه‌اندازی هشدارهای بودجه
- استفاده از سیاست‌های مقیاس‌پذیری خودکار
- پیاده‌سازی کش درخواست‌ها
- پایش مصرف توکن برای OpenAI

### **تمرین آزمایشگاهی ۷.۱: بهینه‌سازی عملکرد**

**وظیفه**: برنامه هوش مصنوعی خود را از نظر عملکرد و هزینه بهینه کنید.

**معیارهای قابل بهبود:**
- کاهش میانگین زمان پاسخ‌گویی به میزان ۲۰٪
- کاهش هزینه‌های ماهانه به میزان ۱۵٪
- یک SLO دسترس‌پذیری ۹۹٫۹٪ و یک بازه اندازه‌گیری تعریف کنید (یک آزمایشگاه کوتاه نمی‌تواند زمان کارکرد ماهانه را نشان دهد)

**راهبردهایی برای آزمودن:**
- پیاده‌سازی کش پاسخ‌ها
- بهینه‌سازی پرامپت‌ها برای بهره‌وری توکن
- استفاده از SKUهای محاسباتی مناسب
- راه‌اندازی مقیاس‌پذیری خودکار مناسب

## چالش نهایی: پیاده‌سازی سرتاسری

### سناریوی چالش

این یک چالش **اختیاریِ طراحی/معماری**, است، نه یک تمرین قابل‌اجرا که ارائه شده باشد و نه گواهی تولید. یک چت‌بات خدمات مشتری مبتنی بر هوش مصنوعی پیشنهاد دهید و مشخص کنید کدام الزامات به پیاده‌سازی و شواهد بیشتری نیاز دارند:

**الزامات کارکردی:**
- رابط وب برای تعامل با مشتریان
- یکپارچه‌سازی با Microsoft Foundry Models برای تولید پاسخ‌ها
- قابلیت جست‌وجوی اسناد با استفاده از Azure AI Search
- یکپارچه‌سازی با پایگاه داده مشتریان موجود
- پشتیبانی از چند زبان

**الزامات غیرکارکردی:**
- پشتیبانی از ۱۰۰۰ کاربر هم‌زمان
- SLA با زمان کارکرد ۹۹٫۹٪
- انطباق با SOC 2
- هزینه کمتر از $500/ماهانه
- استقرار در چند محیط (توسعه، مرحله‌ای، عملیاتی)

این‌ها محدودیت‌های فرضی ذی‌نفعان هستند و تضمین نمی‌شود که هم‌زمان برآورده شوند. نرخ درخواست و اندازه پرامپت را تعریف کنید/و اندازه خروجی و مدت جلسه را پیش از برآورد هزینه‌ها مشخص کنید؛ ۱۰۰۰ کاربر هم‌زمان به‌تنهایی حجم کاری را تعیین نمی‌کند یا امکان‌پذیر بودن بودجه $۵۰۰ دلاری را ثابت نمی‌کند. SOC 2 نتیجه یک ممیزی سازمانی است، نه قابلیتی که با یک قالب AZD فعال شود. بده‌بستان‌ها را مشخص کنید و با شواهد، محدودیت‌های غیرقابل‌اجرا را رد کنید.

### مراحل پیاده‌سازی

1. **طراحی معماری**
2. **ایجاد قالب AZD**
3. **پیاده‌سازی تدابیر امنیتی**
4. **راه‌اندازی پایش و هشداردهی**
5. **ایجاد خط لوله‌های استقرار**
6. **مستندسازی راهکار**

### معیارهای ارزیابی

- ✅ **کارکرد**: آیا قابلیت‌های پیاده‌سازی‌شده نمایش داده شده‌اند و شکاف‌های باقی‌مانده به‌روشنی مشخص‌اند؟
- ✅ **امنیت**: آیا بهترین رویه‌ها پیاده‌سازی شده‌اند؟
- ✅ **مقیاس‌پذیری**: آیا می‌تواند این بار را مدیریت کند؟
- ✅ **نگهداشت‌پذیری**: آیا کد و زیرساخت به‌خوبی سازمان‌دهی شده‌اند؟
- ✅ **هزینه**: آیا هزینه در محدوده بودجه باقی می‌ماند؟

## منابع تکمیلی

### مستندات Microsoft
- [مستندات Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [مستندات سرویس Microsoft Foundry Models](https://learn.microsoft.com/azure/cognitive-services/openai/)
- [مستندات Microsoft Foundry](https://learn.microsoft.com/azure/ai-studio/)

### قالب‌های نمونه
- [برنامه گفت‌وگوی Microsoft Foundry Models](https://github.com/Azure-Samples/azure-search-openai-demo)
- [راهنمای شروع سریع برنامه گفت‌وگوی OpenAI](https://github.com/Azure-Samples/openai-chat-app-quickstart)
- [Contoso Chat](https://github.com/Azure-Samples/contoso-chat)

### منابع جامعه کاربران
- [Discord مربوط به Microsoft Foundry](https://discord.gg/microsoft-azure)
- [GitHub مربوط به Azure Developer CLI](https://github.com/Azure/azure-dev)
- [قالب‌های شگفت‌انگیز AZD](https://azure.github.io/awesome-azd/)

## 🎓 نقطه بررسی تکمیل دوره

تبریک! آزمایشگاه کارگاهی هوش مصنوعی را به پایان رساندید. اکنون باید بتوانید:

- ✅ توضیح دهید چگونه یک برنامه هوش مصنوعی موجود را با قالب AZD سازگار کنید
- ✅ یک برنامه مرجع هوش مصنوعی را مستقر و آزمایش کنید
- ✅ بهترین رویه‌های امنیتی را برای بارهای کاری هوش مصنوعی پیاده‌سازی کنید
- ✅ عملکرد برنامه هوش مصنوعی را پایش و بهینه‌سازی کنید
- ✅ مشکلات رایج استقرار را عیب‌یابی کنید

**پاک‌سازی:** اجرا کنید `azd env list`، هر محیط موقتی را که در این آزمایشگاه ایجاد کرده‌اید انتخاب کنید (`myai-workshop`، و اگر مستقر شده است `myai-production`/`myai-quota-test`)، و اجرا کنید `azd down` در هرکدام. برنامه حذف را بررسی کنید؛ حذف پیکربندی محلی یک محیط به‌تنهایی منابع Azure را حذف نمی‌کند. از این کار پرهیز کنید `--purge` مگر اینکه پیامدهای حذف غیرقابل‌بازگشت منابعی را که به‌صورت نرم‌حذف‌شده‌اند درک کرده باشید.

### مراحل بعدی
1. این الگوها را در پروژه‌های هوش مصنوعی خود به‌کار ببرید
2. قالب‌ها را به جامعه کاربران ارائه دهید
3. برای دریافت پشتیبانی مستمر به Discord مربوط به Microsoft Foundry بپیوندید
4. موضوعات پیشرفته‌ای مانند استقرارهای چندمنطقه‌ای را بررسی کنید

---

**بازخورد درباره کارگاه**: با به‌اشتراک‌گذاشتن تجربه خود در [Discord مربوط به Microsoft Foundry #کانال Azure](https://discord.gg/microsoft-azure).

---

**پیمایش فصل‌ها:**
- **📚 صفحه اصلی دوره**: [AZD برای مبتدیان](../../README.md)
- **📖 فصل کنونی**: فصل ۲ - توسعه با رویکرد هوش مصنوعی در اولویت
- **⬅️ قبلی**: [استقرار مدل هوش مصنوعی](ai-model-deployment.md)
- **➡️ بعدی**: [بهترین رویه‌های هوش مصنوعی در محیط عملیاتی](../chapter-08-production/production-ai-practices.md)
- **🚀 فصل بعدی**: [فصل ۳: پیکربندی](../chapter-03-configuration/configuration.md)

**به کمک نیاز دارید؟?** برای دریافت پشتیبانی و گفت‌وگو درباره استقرارهای AZD و هوش مصنوعی، به جامعه ما بپیوندید.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->