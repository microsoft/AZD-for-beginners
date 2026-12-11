# راهنمای پیکربندی

**پیمایش فصل:**
- **📚 صفحهٔ اصلی دوره**: [AZD For Beginners](../../README.md)
- **📖 فصل کنونی**: فصل ۳ - پیکربندی و احراز هویت
- **⬅️ قبلی**: [اولین پروژهٔ شما](../chapter-01-foundation/first-project.md)
- **➡️ بعدی**: [راهنمای استقرار](../chapter-04-infrastructure/deployment-guide.md)
- **🚀 فصل بعدی**: [فصل ۴: زیرساخت به‌عنوان کد](../chapter-04-infrastructure/deployment-guide.md)

## مقدمه

> بازبینی‌شده بر اساس `azd 1.37.2` (نوامبر ۲۰۲۶). دستورهای Bash فرض می‌کنند که یک پروژهٔ azd مقداردهی اولیه شده است. مگر آنکه صراحتاً گفته شده باشد فایل کامل است، قطعه‌های YAML/و Bicep را باید با فایل‌های متناظر پروژه ادغام کرد؛ این قطعه‌ها پروژه‌های مستقلی نیستند که بتوان اجرا کرد.

این راهنمای جامع همهٔ جنبه‌های پیکربندی Azure Developer CLI را برای بهینه‌سازی گردش‌کارهای توسعه و استقرار پوشش می‌دهد. با سلسله‌مراتب پیکربندی، مدیریت محیط‌ها، روش‌های احراز هویت و الگوهای پیشرفتهٔ پیکربندی آشنا می‌شوید که استقرارهای کارآمد و امن در Azure را ممکن می‌کنند.

## هدف‌های یادگیری

در پایان این درس، شما می‌توانید:
- بر سلسله‌مراتب پیکربندی azd مسلط شوید و اولویت‌بندی تنظیمات را درک کنید
- تنظیمات سراسری و مختص پروژه را به‌طور مؤثر پیکربندی کنید
- چندین محیط را با پیکربندی‌های متفاوت مدیریت کنید
- الگوهای امن احراز هویت و مجوزدهی را پیاده‌سازی کنید
- الگوهای پیشرفتهٔ پیکربندی برای سناریوهای پیچیده را درک کنید

## دستاوردهای یادگیری

پس از تکمیل این درس، می‌توانید:
- azd را برای گردش‌کارهای توسعهٔ بهینه پیکربندی کنید
- چندین محیط استقرار راه‌اندازی و مدیریت کنید
- روش‌های مدیریت امن پیکربندی را پیاده‌سازی کنید
- اشکال‌های مربوط به پیکربندی را عیب‌یابی کنید
- رفتار azd را برای نیازمندی‌های خاص سازمانی سفارشی کنید

این راهنمای جامع همهٔ جنبه‌های پیکربندی Azure Developer CLI را برای بهینه‌سازی گردش‌کارهای توسعه و استقرار پوشش می‌دهد.

## درک عامل‌های هوش مصنوعی در پروژهٔ azd

اگر با عامل‌های هوش مصنوعی آشنا نیستید، در دنیای azd می‌توانید به این شکل ساده به آن‌ها فکر کنید.

### عامل چیست؟

عامل نرم‌افزاری است که می‌تواند درخواستی دریافت کند، دربارهٔ آن استدلال کند و اقداماتی انجام دهد؛ اغلب با فراخوانی یک مدل هوش مصنوعی، جست‌وجوی داده یا فراخوانی سرویس‌های دیگر. در پروژهٔ azd، عامل صرفاً یک **سرویس** دیگر در کنار رابط وب یا بک‌اند API شماست.

### جایگاه عامل‌ها در ساختار پروژهٔ azd

پروژهٔ azd از سه لایه تشکیل شده است: **زیرساخت**, **کد**, و **پیکربندی**. عامل‌ها نیز درست مانند هر سرویس دیگری در این لایه‌ها جای می‌گیرند:

| لایه | کاربرد آن در یک برنامهٔ معمولی | کاربرد آن برای یک عامل |
|-------|-------------------------------------|---------------------------|
| **زیرساخت** (`infra/`) | یک برنامهٔ وب و پایگاه داده فراهم می‌کند | یک نقطهٔ پایانی مدل هوش مصنوعی، نمایهٔ جست‌وجو یا میزبان عامل فراهم می‌کند |
| **کد** (`src/`) | کد منبع رابط کاربری و API شما را در بر دارد | منطق عامل و تعریف‌های اعلان شما را در بر دارد |
| **پیکربندی** (`azure.yaml`) | سرویس‌ها و مقصدهای میزبانی آن‌ها را فهرست می‌کند | عامل شما را به‌عنوان یک سرویس فهرست می‌کند و به کد و میزبان آن اشاره می‌کند |

### نقش `azure.yaml`

لازم نیست همین حالا نحو آن را حفظ کنید. از نظر مفهومی، `azure.yaml` فایلی است که در آن به azd می‌گویید: *"این‌ها سرویس‌هایی هستند که برنامهٔ من را تشکیل می‌دهند و کد آن‌ها را می‌توانید در اینجا پیدا کنید."*

وقتی پروژهٔ شما شامل یک عامل هوش مصنوعی باشد، `azure.yaml` آن عامل را به‌سادگی به‌عنوان یکی از سرویس‌ها فهرست می‌کند. سپس azd می‌داند که زیرساخت مناسب را فراهم کند (مانند یک نقطهٔ پایانی Microsoft Foundry Models یا یک Container App برای میزبانی عامل) و کد عامل شما را مستقر کند؛ درست همان‌طور که برای یک برنامهٔ وب یا API انجام می‌دهد.

یعنی چیز کاملاً تازه‌ای برای یادگیری وجود ندارد. اگر می‌دانید azd چگونه یک سرویس وب را مدیریت می‌کند، پس از قبل می‌دانید چگونه یک عامل را مدیریت می‌کند.

## سلسله‌مراتب پیکربندی

azd سطوح پیکربندی متمایزی دارد، نه یک لایهٔ فراگیر واحد:
- **تنظیمات ترجیحی سراسری کاربر**: `~/.azd/config.json`، که با `azd config`.
- **تعریف پروژه**: `azure.yaml` مدیریت می‌شود و سرویس‌ها، زیرساخت و hookها را مشخص می‌کند.
- **انتخاب محیط محلی**: `.azure/config.json`.
- **مقادیر مختص هر محیط**: `.azure/<name>/.env`، که با `azd env`مدیریت می‌شود؛ تنظیمات اضافی در `config.json`.
- **متغیرهای پرچم و فرایند**: آن محیط قرار دارند. این متغیرها فقط تنظیماتی را بازنویسی می‌کنند که یک دستور خاص پشتیبانی می‌کند/.

مقدار دلخواه `azd env set` به‌طور خودکار به پارامتر زیرساخت یا تنظیم برنامهٔ مستقرشده تبدیل نمی‌شود. باید صریحاً در فایل پارامترها، پیکربندی سرویس پشتیبانی‌شده یا hook به آن ارجاع دهید.

## پیکربندی سراسری

### تنظیم پیش‌فرض‌های سراسری
```bash
# Set default subscription
azd config set defaults.subscription "12345678-1234-1234-1234-123456789abc"

# Set default location
azd config set defaults.location "eastus2"

# View all global configuration
azd config show

# Remove a configuration
azd config unset defaults.location
```

### تنظیمات سراسری رایج
```bash
# Discover supported settings instead of inventing configuration keys
azd config options
azd config list-alpha

# Explicit opt-in only: use Azure CLI credentials rather than azd's default login
azd config set auth.useAzCliAuth true
# Restore azd's default credential behavior
azd config unset auth.useAzCliAuth

# Use per-command flags for supported behavior
azd show --output json
azd deploy --timeout 1800   # seconds; stops waiting, not the Azure-side deployment
```

## 🏗️ پیکربندی پروژه

### ساختار azure.yaml
فایل `azure.yaml` قلب پروژهٔ azd شماست:

```yaml
# Minimum configuration
name: my-awesome-app
metadata:
  template: my-template@1.0.0

# Service definitions
services:
  # Frontend service
  web:
    project: ./src/web              # Source code location
    language: js                    # Programming language
    host: appservice               # Azure service type
    dist: dist                     # Build output directory
    
  # Backend API service  
  api:
    project: ./src/api
    language: python
    host: containerapp
    docker:
      context: .
      path: Dockerfile
    
# Infrastructure configuration
infra:
  provider: bicep                   # Infrastructure provider
  path: ./infra                    # Infrastructure code location

# Deployment hooks
hooks:
  preprovision:                    # Before infrastructure deployment
    shell: sh
    run: |
      echo "Preparing infrastructure..."
      ./scripts/validate-config.sh
      
  postprovision:                   # After infrastructure deployment
    shell: pwsh
    run: |
      Write-Host "Infrastructure deployed successfully"
      ./scripts/setup-database.ps1
      
  predeploy:                       # Before application deployment
    shell: sh
    run: |
      echo "Building application..."
      npm run build
      
  postdeploy:                      # After application deployment
    shell: sh
    run: |
      echo "Running post-deployment tests..."
      npm run test:integration

# Pipeline configuration
pipeline:
  provider: github                 # CI/CD provider
  variables:
    - AZURE_CLIENT_ID
    - AZURE_TENANT_ID
  secrets:
    - AZURE_CLIENT_SECRET
```

این یک نمونهٔ **تعریف پروژه**, است، نه یک الگوی آغازینِ ارائه‌شده. پیش از اجرای آن، دایرکتوری‌های منبع، اسکریپت‌های hook، اسکریپت‌های بسته و موارد متناظر `infra/main.bicep`/`main.parameters.json` را ایجاد کنید. پایگاه‌های داده باید در زیرساخت تعریف شوند؛ `postgres` میزبان سرویس داخلی نیست. پارامترهای زیرساخت را در فایل پارامترهای ارائه‌دهنده قرار دهید، نه در `infra.parameters`.

### گزینه‌های پیکربندی سرویس

#### انواع میزبان
```yaml
services:
  web-static:
    host: staticwebapp           # Azure Static Web Apps
    
  web-dynamic:
    host: appservice            # Azure App Service
    
  api-containers:
    host: containerapp          # Azure Container Apps
    
  api-functions:
    host: function              # Azure Functions
    
  api-spring:
    host: springapp             # Azure Spring Apps
```

#### hookهای ساخت مختص زبان برنامه‌نویسی

قطعه‌های سرویس زیر نمونه‌هایی از hookها هستند؛ آن‌ها را با `project` واقعی `host`. `buildCommand` و `startCommand` هر سرویس ادغام کنید. این موارد ویژگی‌های عمومی سرویس azd نیستند. راه‌اندازی را در برنامه، Dockerfile یا زیرساخت میزبان پیکربندی کنید.

```yaml
services:
  node-app:
    project: ./src/node
    host: appservice
    language: js
    hooks:
      prepackage:
        shell: sh
        run: npm run build
    
  python-app:
    project: ./src/python
    host: appservice
    language: python
    
  dotnet-app:
    project: ./src/dotnet
    host: appservice
    language: csharp
    
  java-app:
    project: ./src/java
    host: appservice
    language: java
```

## 🌟 مدیریت محیط‌ها

### ایجاد محیط‌ها
```bash
# Create a new environment
azd env new development

# Create with specific location
azd env new staging --location "westus2"

# Create from template
azd env new production --subscription "prod-sub-id" --location "eastus"
```

### پیکربندی محیط
مقادیر اصلی محیط در `.azure/<env-name>/.env`قرار دارند، از جمله `AZURE_ENV_NAME`, `AZURE_SUBSCRIPTION_ID`و `AZURE_LOCATION`. برای تنظیمات JSON اضافی محیط از `azd env config get/set` استفاده کنید. JSON زیر **وضعیت مفهومی برنامه**, است و طرح‌وارهٔ پیکربندی azd نیست؛ آن را در فایل‌های azd کپی نکنید:

```json
{
  "version": 1,
  "environmentName": "development",
  "subscriptionId": "12345678-1234-1234-1234-123456789abc",
  "location": "eastus2",
  "resourceGroupName": "rg-myapp-dev-eastus2",
  "services": {
    "web": {
      "resourceId": "/subscriptions/.../resourceGroups/.../providers/Microsoft.Web/sites/web-abc123",
      "endpoints": ["https://web-abc123.azurewebsites.net"]
    },
    "api": {
      "resourceId": "/subscriptions/.../resourceGroups/.../providers/Microsoft.App/containerApps/api-def456",
      "endpoints": ["https://api-def456.azurecontainerapps.io"]
    }
  }
}
```

### متغیرهای محیطی

**فقط نمونهٔ متن ساده.** مقادیر معمولی `azd env set` در `.azure/<name>/.env` نوشته می‌شوند و دستورهای خواندن می‌توانند آن‌ها را نمایش دهند. از کلید API نمونه به‌عنوان اعتبارنامهٔ واقعی استفاده نکنید. برای اسرار، از `azd env set-secret` و اتصال صریح در زمان اجرا استفاده کنید.

```bash
# Set environment-specific variables
azd env set DATABASE_URL "postgresql://user:pass@host:5432/db"
azd env set API_KEY "secret-api-key"
azd env set DEBUG "true"

# View environment variables
azd env get-values

# Expected output:
# DATABASE_URL=postgresql://user:pass@host:5432/db
# API_KEY=secret-api-key
# DEBUG=true

# Remove environment variable
azd env unset DEBUG

# Verify removal
azd env get-values | grep DEBUG
# (should return nothing)
```

### الگوهای محیط
یک فایل **غیرمحرمانه و نگهداری‌شده به‌صورت دستی** `.env.example` در ریشهٔ پروژه برای راه‌اندازی یکسان ایجاد کنید. azd فایلی با نام `env.template`:
```bash
# Required variables
AZURE_SUBSCRIPTION_ID=
AZURE_LOCATION=

# Application settings
DATABASE_NAME=
API_BASE_URL=
STORAGE_ACCOUNT_NAME=

# Optional development settings
DEBUG=false
LOG_LEVEL=info
```

### را به‌طور خودکار بارگیری نمی‌کند

اشتراک‌گذاری محیط‌ها در یک تیم **وقتی بیش از یک نفر روی پروژه کار می‌کند، باید توافق کنید که**. چه چیزی همراه مخزن جابه‌جا شود و چه چیزی محلی بماند. azd هر محیط را در یک پوشهٔ `.azure/` نگهداری می‌کند و نباید همهٔ محتویات آن را ثبت کرد.

**محتویات `.azure/`:**

```
.azure/
├── config.json              # which env is currently selected (local)
└── <env-name>/
    ├── config.json          # additional environment settings
    └── .env                 # subscription, location, outputs; may contain secrets!
```

**مواردی که باید در gitignore باشند.** تنظیم پیش‌فرض azd `.gitignore` از قبل `.azure/`را مستثنا می‌کند. همین‌طور نگهش دارید؛ فایل‌های `.env` می‌توانند شامل اسرار باشند و شناسه‌های منبع مختص کسی هستند که آن‌ها را فراهم کرده است. هر هم‌تیمی محیط **خودش** را به‌صورت محلی ایجاد می‌کند:

```bash
# Every developer runs this once to get their own isolated environment
azd env new dev-alice
azd up
```

**تعویض بین محیط‌ها.** توسعه‌دهنده‌ای که چندین محیط را مدیریت می‌کند، پیش از اجرای دستورها محیط فعال را انتخاب می‌کند:

```bash
azd env list                 # see all local environments and which is default
azd env select staging       # make 'staging' the active environment
azd env get-values           # confirm you're pointed at the right one
```

**ارائهٔ پیش‌فرض‌های غیرمحرمانه به تیم.** فایل `.env.example` را بیرون از دایرکتوری `.azure/` مستثناشده ثبت کنید. هم‌تیمی‌های جدید آن را در یک فایل محلیِ مستثناشده کپی می‌کنند، مقادیر را وارد می‌کنند و با `azd env set --file <local-file>`صریحاً آن را وارد می‌کنند. هرگز جای‌نگهدارهای خالی را روی یک محیط فعال وارد نکنید.

**محیط‌ها در CI/و CD.** خط لوله‌ها پوشهٔ محلی `.azure/` شما را نمی‌خوانند. در عوض، مقادیر محیط را به‌صورت متغیرهای خط لوله و/اسرار ارائه کنید تا azd آن‌ها را از محیط فرایند بخواند:

```bash
# In CI, azd reads these from the environment, not from .azure/
export AZURE_ENV_NAME=production
export AZURE_LOCATION=eastus2
export AZURE_SUBSCRIPTION_ID="<sub-id>"
azd provision --no-prompt
azd deploy --no-prompt
```

> **قاعدهٔ سرانگشتی:** کد زیرساخت (`infra/`, `azure.yaml`) در Git به‌اشتراک گذاشته می‌شود؛ وضعیت *محیط و اسرار* (`.azure/`) برای هر توسعه‌دهنده و خط لوله مختص همان‌هاست. `azd pipeline config` متغیرهای خط لوله را به‌طور خودکار برایتان تنظیم می‌کند.

## 🔐 پیکربندی احراز هویت

### یکپارچه‌سازی با Azure CLI
```bash
# Explicit opt-in; NOT the default
azd config set auth.useAzCliAuth true

# Login with specific tenant
az login --tenant "<tenant-id>"

# Set default subscription
az account set --subscription "<subscription-id>"
```

### احراز هویت با Service Principal
برای خط لوله‌های CI/و CD:
```bash
# Set environment variables
export AZURE_CLIENT_ID="your-client-id"
export AZURE_CLIENT_SECRET="your-client-secret"
export AZURE_TENANT_ID="your-tenant-id"

# Authenticate azd explicitly (prefer pipeline federation over a long-lived secret)
azd auth login --client-id "$AZURE_CLIENT_ID" \
  --client-secret "$AZURE_CLIENT_SECRET" --tenant-id "$AZURE_TENANT_ID"
```

### هویت مدیریت‌شده
برای محیط‌های میزبانی‌شده در Azure:
```bash
# Enable managed identity authentication
azd auth login --managed-identity
# Alternative: choose an identity assigned to the host by client ID
azd auth login --managed-identity --client-id "<managed-identity-client-id>"
```

## 🏗️ پیکربندی زیرساخت

### پارامترهای Bicep
پارامترهای زیرساخت را در `infra/main.parameters.json`:
```json
{
  "$schema": "https://schema.management.azure.com/schemas/2019-04-01/deploymentParameters.json#",
  "contentVersion": "1.0.0.0",
  "parameters": {
    "environmentName": {
      "value": "${AZURE_ENV_NAME}"
    },
    "location": {
      "value": "${AZURE_LOCATION}"
    },
    "appServiceSkuName": {
      "value": "B1"
    },
    "databaseSkuName": {
      "value": "Standard_B1ms"
    }
  }
}
```

### پیکربندی Terraform
برای پروژه‌های Terraform، azd جای‌نگهدارهای `infra/main.tfvars.json`را جایگزین می‌کند. این نام‌ها باید با متغیرهای ورودی تعریف‌شده در Terraform مطابقت داشته باشند:
```json
{
  "environment_name": "${AZURE_ENV_NAME}",
  "location": "${AZURE_LOCATION}",
  "app_service_sku": "B1"
}
```

## 🚀 پیکربندی استقرار

### پیکربندی ساخت
```yaml
# In azure.yaml
services:
  web:
    project: ./src/web
    host: appservice
    language: js
    dist: build
    hooks:
      prepackage:
        shell: sh
        run: |
          set -e
          NODE_ENV=production REACT_APP_API_URL="$API_URL" npm run build:prod
    
  api:
    project: ./src/api
    host: appservice
    language: python
    hooks:
      prepackage:
        shell: sh
        run: |
          set -e
          python -m pip install -r requirements.txt
          PYTHONPATH=src python -m pytest tests/
```

### پیکربندی Docker
```yaml
services:
  api:
    project: ./src/api
    host: containerapp
    docker:
      context: .
      path: Dockerfile
      buildArgs:
        - NODE_ENV=production
        - API_VERSION=v1.0.0
```
مسیرها نسبت به پروژهٔ سرویس هستند. Dockerfile باید هر مقدار `ARG` مورد استفادهٔ خود را تعریف کند. برای ساخت چندمرحله‌ای، مرحلهٔ قابل استقرار را در آخر قرار دهید یا از گردش‌کار بسته‌بندی سفارشی استفاده کنید؛ `docker.target` ویژگی پشتیبانی‌شده‌ای در طرح‌وارهٔ بررسی‌شده نیست.

## 🔧 پیکربندی پیشرفته

### نام‌گذاری سفارشی منابع
```yaml
# azure.yaml fragment: override resource-group discovery where appropriate
resourceGroup: rg-${AZURE_ENV_NAME}
```

نام واقعی منابع را در Bicep/و Terraform تعریف کنید و ایجاد گروه منابع را با این تنظیم هماهنگ نگه دارید. کلیدهای عمومی `naming.storageAccount` یا `naming.keyVault` برای پیکربندی وجود ندارند.

### پیکربندی شبکه
```json
{
  "vnetAddressPrefix": { "value": "10.0.0.0/16" },
  "subnetAddressPrefix": { "value": "10.0.1.0/24" },
  "enablePrivateEndpoints": { "value": true }
}
```

این مدخل‌های پارامترِ **نمونه‌ای** را در `infra/main.parameters.json` زیر `parameters`ادغام کنید و پارامترهای متناظر را در Bicep تعریف و به کار ببرید. این مدخل‌ها به‌تنهایی کاری انجام نمی‌دهند.

### پیکربندی پایش
Application Insights و Log Analytics را در Bicep/و Terraform فراهم کنید و تله‌متری برنامه را در SDK خود پیکربندی کنید. بلوک عمومی سطح بالایی در `monitoring` وجود ندارد `azure.yaml` که این منابع را ایجاد کند. به [زیرساخت پایش](../chapter-04-infrastructure/provisioning.md#-monitoring-and-observability).

## 🎯 پیکربندی‌های مختص محیط

### محیط توسعه
```bash
# .azure/development/.env
DEBUG=true
LOG_LEVEL=debug
ENABLE_HOT_RELOAD=true
MOCK_EXTERNAL_APIS=true
```

### محیط آزمایشی
```bash
# .azure/staging/.env
DEBUG=false
LOG_LEVEL=info
ENABLE_MONITORING=true
USE_PRODUCTION_APIS=true
```

### محیط تولید
```bash
# .azure/production/.env
DEBUG=false
LOG_LEVEL=error
ENABLE_MONITORING=true
ENABLE_SECURITY_HEADERS=true
```

## 🔍 اعتبارسنجی پیکربندی

### اعتبارسنجی پیکربندی
```bash
# Inspect supported global settings and current project
azd config options
azd show

# Test environment variables
azd env get-values

# Validate infrastructure
azd provision --preview
```

### اسکریپت‌های پیکربندی
اسکریپت‌های اعتبارسنجی را در `scripts/`:

```bash
#!/bin/bash
# scripts/validate-config.sh

echo "Validating configuration..."

# Check required environment variables
if [ -z "$AZURE_SUBSCRIPTION_ID" ]; then
  echo "Error: AZURE_SUBSCRIPTION_ID not set"
  exit 1
fi

# Ask azd to load the project (not full schema or infrastructure validation)
if ! azd show --output json; then
  echo "Error: Could not load the azd project"
  exit 1
fi

echo "Configuration validation passed!"
```

## 🎓 بهترین روش‌ها

### ۱. استفاده از متغیرهای محیطی
```yaml
# Good: Use environment variables
database:
  connectionString: ${DATABASE_CONNECTION_STRING}

```

از قراردادن مقادیر حساس به‌صورت ثابت در کد پرهیز کنید (پیکربندی نمونهٔ جداگانه است، نه یک کلید `database` دوم در همان فایل):

```yaml
# Avoid: Hardcode sensitive values
database:
  connectionString: "Server=myserver;Database=mydb;User=myuser;Password=mypassword"
```

### ۲. سازمان‌دهی فایل‌های پیکربندی
```
.azure/
├── config.json              # Global project config
├── development/
│   ├── config.json         # Dev environment config
│   └── .env                # Dev environment variables
├── staging/
│   ├── config.json         # Staging environment config
│   └── .env                # Staging environment variables
└── production/
    ├── config.json         # Production environment config
    └── .env                # Production environment variables
```

### ۳. ملاحظات کنترل نسخه
```bash
# .gitignore
.azure/*/config.json         # Environment configs (contain resource IDs)
.azure/*/.env               # Environment variables (may contain secrets)
.env                        # Local environment file
```

### ۴. مستندسازی پیکربندی
پیکربندی خود را در `CONFIG.md`:
```markdown
# Configuration Guide

## Required Environment Variables
- `DATABASE_CONNECTION_STRING`: Connection string for the database
- `API_KEY`: API key for external service
- `STORAGE_ACCOUNT_KEY`: Azure Storage account key

## Environment-Specific Settings
- Development: Uses local database, debug logging enabled
- Staging: Uses staging database, info logging
- Production: Uses production database, error logging only
```

## 🎯 تمرین‌های عملی

### تمرین ۱: پیکربندی چندمحیطی (۱۵ دقیقه)

**هدف**: سه محیط محلی با مقادیر متفاوت ایجاد و پیکربندی کنید. کار را در پروژه‌ای آغاز کنید که مقداردهی اولیه شده است؛ اگر این نام‌ها از قبل وجود دارند، از نام‌های استفاده‌نشده بهره ببرید. این مقادیر مختص برنامه، تنظیمات زمان اجرای تله‌متری را تغییر نمی‌دهند/مگر آنکه الگوی شما از آن‌ها استفاده کند.

```bash
# Create development environment
azd env new dev
azd env set LOG_LEVEL debug
azd env set ENABLE_TELEMETRY false
azd env set APP_INSIGHTS_SAMPLING 100

# Create staging environment
azd env new staging
azd env set LOG_LEVEL info
azd env set ENABLE_TELEMETRY true
azd env set APP_INSIGHTS_SAMPLING 50

# Create production environment
azd env new production
azd env set LOG_LEVEL error
azd env set ENABLE_TELEMETRY true
azd env set APP_INSIGHTS_SAMPLING 10

# Verify each environment
azd env select dev && azd env get-values
azd env select staging && azd env get-values
azd env select production && azd env get-values
```

**معیارهای موفقیت:**
- [ ] سه محیط با موفقیت ایجاد شده باشند
- [ ] هر محیط پیکربندی منحصربه‌فردی داشته باشد
- [ ] بتوان بین محیط‌ها بدون خطا جابه‌جا شد
- [ ] `azd env list` هر سه محیط را نمایش می‌دهد

### تمرین ۲: ارجاع به اسرار در Key Vault (۱۰ تا ۲۰ دقیقه)

**هدف**: به‌جای متن ساده، ارجاعی به Key Vault ذخیره کنید. **پیش‌نیازها:** یک محیط مقداردهی اولیه‌شده، ورود به Azure و دسترسی به Key Vault با مجوز ایجاد و/خواندن یک راز آزمایشی. کار با مخزن ممکن است هزینه داشته باشد.

```bash
# Follow the interactive prompts; use a dummy training value, not a production key
azd env set-secret TRAINING_API_KEY

# Set non-secret config
azd env set DB_HOST "mydb.postgres.database.azure.com"
azd env set DB_NAME "production_db"

# Inspect .azure/<environment>/.env locally: TRAINING_API_KEY should
# contain an azd Key Vault reference, not the dummy secret text.
# Do not print resolved values in CI or shared terminal logs.
```

**معیارهای موفقیت:**
- [ ] دستور تعاملی، مخزن و ارجاع به راز انتخاب‌شده را گزارش می‌کند
- [ ] فایل محلی `.env` به‌جای راز آزمایشی، حاوی یک ارجاع است
- [ ] بتوان توضیح داد که هویت زمان اجرا،/RBAC و مصرف راز همچنان باید پیکربندی شوند

**مشکلات رایج:** خطای 403 به نقش صحیح در سطح دادهٔ مخزن و زمان لازم برای اعمال آن نیاز دارد؛ `azd env set ... --secret` دستور معتبری نیست. نباید فرض کرد خروجی معمولی `get-values`/`get-value` پنهان‌سازی شده است. ارجاع آموزشی را با `azd env unset TRAINING_API_KEY`حذف کنید؛ این کار راز مخزن را حذف نمی‌کند و اگر آن را ایجاد کرده‌اید باید جداگانه پاک‌سازی‌اش کنید.

## گام‌های بعدی

- [اولین پروژهٔ شما](../chapter-01-foundation/first-project.md) - پیکربندی را در عمل به‌کار ببرید
- [راهنمای استقرار](../chapter-04-infrastructure/deployment-guide.md) - از پیکربندی برای استقرار استفاده کنید
- [فراهم‌سازی منابع](../chapter-04-infrastructure/provisioning.md) - پیکربندی‌های آمادهٔ تولید

## مراجع

- [مرجع پیکربندی azd](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/reference)
- [طرح‌وارهٔ azure.yaml](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-schema)
- [متغیرهای محیطی](https://learn.microsoft.com/azure/developer/azure-developer-cli/manage-environment-variables)

---

**پیمایش فصل:**
- **📚 صفحهٔ اصلی دوره**: [AZD برای مبتدیان](../../README.md)
- **📖 فصل فعلی**: فصل ۳ - پیکربندی و احراز هویت
- **⬅️ قبلی**: [اولین پروژهٔ شما](../chapter-01-foundation/first-project.md)
- **➡️ فصل بعدی**: [فصل ۴: زیرساخت به‌عنوان کد](../chapter-04-infrastructure/deployment-guide.md)
- **درس بعدی**: [احراز هویت و امنیت](authsecurity.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->