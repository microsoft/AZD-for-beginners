# কনফিগারেশন গাইড

**অধ্যায় নেভিগেশন:**
- **📚 কোর্সের মূল পৃষ্ঠা**: [নতুনদের জন্য AZD](../../README.md)
- **📖 বর্তমান অধ্যায়**: অধ্যায় ৩ - কনফিগারেশন ও প্রমাণীকরণ
- **⬅পূর্ববর্তী**: [আপনার প্রথম প্রজেক্ট](../chapter-01-foundation/first-project.md)
- **➡পরবর্তী**: [ডিপ্লয়মেন্ট গাইড](../chapter-04-infrastructure/deployment-guide.md)
- **🚀 পরবর্তী অধ্যায়**: [অধ্যায় ৪: কোড হিসেবে অবকাঠামো](../chapter-04-infrastructure/deployment-guide.md)

## ভূমিকা

> যার বিপরীতে পর্যালোচিত `azd 1.37.2` (নভেম্বর ২০২৬). Bash কমান্ডগুলো একটি ইনিশিয়ালাইজ করা azd প্রজেক্ট ধরে নেয়। সম্পূর্ণ ফাইল হিসেবে স্পষ্টভাবে বর্ণিত না হলে, YAML/Bicep স্নিপেটগুলো সংশ্লিষ্ট প্রজেক্ট ফাইলে মার্জ করার জন্য তৈরি খণ্ডাংশ, স্বতন্ত্রভাবে চালানো যায় এমন প্রজেক্ট নয়।

এই বিস্তৃত গাইডে সর্বোত্তম ডেভেলপমেন্ট ও ডিপ্লয়মেন্ট ওয়ার্কফ্লোর জন্য Azure Developer CLI কনফিগার করার সব দিক আলোচনা করা হয়েছে। আপনি কনফিগারেশনের স্তরক্রম, এনভায়রনমেন্ট ব্যবস্থাপনা, প্রমাণীকরণ পদ্ধতি এবং দক্ষ ও নিরাপদ Azure ডিপ্লয়মেন্টের জন্য উন্নত কনফিগারেশন প্যাটার্ন সম্পর্কে শিখবেন।

## শিক্ষার লক্ষ্য

এই পাঠ শেষে আপনি:
- azd কনফিগারেশনের স্তরক্রম আয়ত্ত করবেন এবং সেটিংসের অগ্রাধিকার কীভাবে নির্ধারিত হয় তা বুঝবেন
- গ্লোবাল ও প্রজেক্ট-নির্দিষ্ট সেটিংস কার্যকরভাবে কনফিগার করবেন
- ভিন্ন কনফিগারেশনসহ একাধিক এনভায়রনমেন্ট পরিচালনা করবেন
- নিরাপদ প্রমাণীকরণ ও অনুমোদন প্যাটার্ন বাস্তবায়ন করবেন
- জটিল পরিস্থিতির জন্য উন্নত কনফিগারেশন প্যাটার্ন বুঝবেন

## শিখনফল

এই পাঠ শেষ করার পর আপনি যা করতে পারবেন:
- সর্বোত্তম ডেভেলপমেন্ট ওয়ার্কফ্লোর জন্য azd কনফিগার করা
- একাধিক ডিপ্লয়মেন্ট এনভায়রনমেন্ট সেট আপ ও পরিচালনা করা
- নিরাপদ কনফিগারেশন ব্যবস্থাপনার চর্চা বাস্তবায়ন করা
- কনফিগারেশন-সংক্রান্ত সমস্যা সমাধান করা
- নির্দিষ্ট সাংগঠনিক প্রয়োজন অনুযায়ী azd-এর আচরণ কাস্টমাইজ করা

এই বিস্তৃত গাইডে সর্বোত্তম ডেভেলপমেন্ট ও ডিপ্লয়মেন্ট ওয়ার্কফ্লোর জন্য Azure Developer CLI কনফিগার করার সব দিক আলোচনা করা হয়েছে।

## একটি azd প্রজেক্টে AI এজেন্ট বোঝা

AI এজেন্টে নতুন হলে, azd-এর জগতে সেগুলোকে বোঝার একটি সহজ উপায় এখানে দেওয়া হলো।

### এজেন্ট কী?

এজেন্ট হলো এমন এক ধরনের সফটওয়্যার যা অনুরোধ গ্রহণ করতে, সেটি নিয়ে যুক্তিবিচার করতে এবং পদক্ষেপ নিতে পারে—প্রায়ই AI মডেল কল করে, ডেটা খুঁজে অথবা অন্য সার্ভিস চালু করে। একটি azd প্রজেক্টে এজেন্ট হলো আরেকটি **সার্ভিস** যা আপনার ওয়েব ফ্রন্টএন্ড বা API ব্যাকএন্ডের পাশাপাশি থাকে।

### azd প্রজেক্টের কাঠামোতে এজেন্টের অবস্থান

একটি azd প্রজেক্ট তিনটি স্তর নিয়ে গঠিত: **অবকাঠামো**, **কোড**, এবং **কনফিগারেশন**. অন্যান্য সার্ভিসের মতোই এজেন্ট এই স্তরগুলোর সঙ্গে যুক্ত হয়:

| স্তর | প্রচলিত অ্যাপের জন্য এর কাজ | এজেন্টের জন্য এর কাজ |
|-------|-------------------------------------|---------------------------|
| **অবকাঠামো** (`infra/`) | একটি ওয়েব অ্যাপ ও ডেটাবেস প্রভিশন করে | একটি AI মডেল এন্ডপয়েন্ট, সার্চ ইনডেক্স বা এজেন্ট হোস্ট প্রভিশন করে |
| **কোড** (`src/`) | আপনার ফ্রন্টএন্ড ও API-এর সোর্স কোড ধারণ করে | আপনার এজেন্টের লজিক ও প্রম্পটের সংজ্ঞা ধারণ করে |
| **কনফিগারেশন** (`azure.yaml`) | আপনার সার্ভিস ও সেগুলোর হোস্টিং টার্গেট তালিকাভুক্ত করে | আপনার এজেন্টকে সার্ভিস হিসেবে তালিকাভুক্ত করে এবং তার কোড ও হোস্ট নির্দেশ করে |

### এর ভূমিকা `azure.yaml`

এখনই সিনট্যাক্স মুখস্থ করার দরকার নেই। ধারণাগতভাবে, `azure.yaml` হলো সেই ফাইল যেখানে আপনি azd-কে জানান: *"এই সার্ভিসগুলো নিয়ে আমার অ্যাপ্লিকেশন গঠিত, আর এখানে তাদের কোড পাওয়া যাবে."*

আপনার প্রজেক্টে AI এজেন্ট থাকলে, `azure.yaml` শুধু সেটিকে সার্ভিসগুলোর একটি হিসেবে তালিকাভুক্ত করে। এরপর azd সঠিক অবকাঠামো প্রভিশন করতে জানে (যেমন Microsoft Foundry Models এন্ডপয়েন্ট বা এজেন্ট হোস্ট করার জন্য একটি Container App) এবং আপনার এজেন্টের কোড ডিপ্লয় করে—যেমনটি ওয়েব অ্যাপ বা API-এর জন্য করে।

এর অর্থ, মৌলিকভাবে নতুন কিছু শেখার নেই। azd কীভাবে একটি ওয়েব সার্ভিস পরিচালনা করে তা বুঝলে, এটি কীভাবে এজেন্ট পরিচালনা করে তাও আপনি বুঝবেন।

## কনফিগারেশনের স্তরক্রম

azd-তে একটি সর্বজনীন ওভারলে নয়, বরং আলাদা কনফিগারেশন ক্ষেত্র রয়েছে:
- **গ্লোবাল ব্যবহারকারী পছন্দ**: `~/.azd/config.json`, যা পরিচালিত হয় `azd config`.
- **প্রজেক্টের সংজ্ঞা**: `azure.yaml` সার্ভিস, অবকাঠামো ও হুক নির্দিষ্ট করে।
- **স্থানীয় এনভায়রনমেন্ট নির্বাচন**: `.azure/config.json`.
- **প্রতিটি এনভায়রনমেন্টের মান**: `.azure/<name>/.env`, যা পরিচালিত হয় `azd env`দিয়ে; অতিরিক্ত সেটিংস থাকে ওই এনভায়রনমেন্টের `config.json`.
- **ফ্ল্যাগ ও প্রসেস ভেরিয়েবল**: শুধু নির্দিষ্ট কমান্ড/প্রোভাইডার দ্বারা সমর্থিত সেটিংস ওভাররাইড করে।

ইচ্ছামতো একটি `azd env set` মান স্বয়ংক্রিয়ভাবে অবকাঠামোর প্যারামিটার বা ডিপ্লয় করা অ্যাপ্লিকেশনের সেটিং হয় না। প্যারামিটার ফাইল, সমর্থিত সার্ভিস কনফিগারেশন বা হুকে সেটিকে স্পষ্টভাবে রেফারেন্স করুন।

## গ্লোবাল কনফিগারেশন

### গ্লোবাল ডিফল্ট সেট করা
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

### সাধারণ গ্লোবাল সেটিংস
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

## 🏗️ প্রজেক্ট কনফিগারেশন

### azure.yaml-এর কাঠামো
এই `azure.yaml` ফাইলটি আপনার azd প্রজেক্টের কেন্দ্রবিন্দু:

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

এটি একটি **প্রজেক্ট-সংজ্ঞার উদাহরণ**, সরবরাহ করা স্টার্টার নয়। এটি চালানোর আগে উল্লেখিত সোর্স ডিরেক্টরি, হুক স্ক্রিপ্ট, প্যাকেজ স্ক্রিপ্ট এবং সংশ্লিষ্ট `infra/main.bicep`/`main.parameters.json` তৈরি করুন। ডেটাবেস অবকাঠামোর অংশ; `postgres` কোনো বিল্ট-ইন সার্ভিস হোস্ট নয়। অবকাঠামোর প্যারামিটার প্রোভাইডারের প্যারামিটার ফাইলে থাকে, এখানে নয়: `infra.parameters`.

### সার্ভিস কনফিগারেশন বিকল্প

#### হোস্টের ধরন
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

#### ভাষা-নির্দিষ্ট বিল্ড হুক

নিচের সার্ভিস খণ্ডাংশগুলো হুকের উদাহরণ দেখায়; প্রতিটি সার্ভিসের প্রকৃত `project` এবং `host`. `buildCommand` এবং `startCommand` সাধারণ azd সার্ভিস প্রপার্টি নয়। অ্যাপ্লিকেশন, Dockerfile বা হোস্ট অবকাঠামোতে স্টার্টআপ কনফিগার করুন।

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

## 🌟 এনভায়রনমেন্ট ব্যবস্থাপনা

### এনভায়রনমেন্ট তৈরি করা
```bash
# Create a new environment
azd env new development

# Create with specific location
azd env new staging --location "westus2"

# Create from template
azd env new production --subscription "prod-sub-id" --location "eastus"
```

### এনভায়রনমেন্ট কনফিগারেশন
মূল এনভায়রনমেন্ট মানগুলো থাকে `.azure/<env-name>/.env`এ, যার মধ্যে রয়েছে `AZURE_ENV_NAME`, `AZURE_SUBSCRIPTION_ID`এবং `AZURE_LOCATION`। ব্যবহার করুন `azd env config get/set` অতিরিক্ত এনভায়রনমেন্ট JSON সেটিংসের জন্য। নিচের JSON হলো **ধারণাগত অ্যাপ্লিকেশন অবস্থা**, azd কনফিগারেশন স্কিমা নয়; এটি azd-এর ফাইলে কপি করবেন না:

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

### এনভায়রনমেন্ট ভেরিয়েবল

**শুধু প্লেইনটেক্সট প্রদর্শনের জন্য.** সাধারণ `azd env set` মান লেখা হয় `.azure/<name>/.env` এ এবং রিড কমান্ডে প্রিন্ট হতে পারে। উদাহরণের API কী প্রকৃত ক্রেডেনশিয়াল হিসেবে ব্যবহার করবেন না। সিক্রেটের জন্য ব্যবহার করুন `azd env set-secret` এবং স্পষ্ট রানটাইম সংযোগ।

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

### এনভায়রনমেন্ট টেমপ্লেট
একটি **সিক্রেটবিহীন, ম্যানুয়ালি রক্ষণাবেক্ষণ করা** `.env.example` ধারাবাহিক সেটআপের জন্য প্রজেক্টের রুটে তৈরি করুন। azd স্বয়ংক্রিয়ভাবে এই নামের ফাইল লোড করে না: `env.template`:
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

### টিমের মধ্যে এনভায়রনমেন্ট শেয়ার করা

একাধিক ব্যক্তি একটি প্রজেক্টে কাজ করলে, আপনাদের একমত হতে হবে **কী রিপোজিটরির সঙ্গে যাবে এবং কী স্থানীয়ভাবে থাকবে**. azd প্রতিটি এনভায়রনমেন্ট একটি `.azure/` ফোল্ডারে রাখে, আর এর সবকিছু কমিট করা উচিত নয়।

**কী আছে এখানে `.azure/`:**

```
.azure/
├── config.json              # which env is currently selected (local)
└── <env-name>/
    ├── config.json          # additional environment settings
    └── .env                 # subscription, location, outputs; may contain secrets!
```

**gitignore-এ কী রাখবেন.** azd-এর ডিফল্ট `.gitignore` ইতোমধ্যে বাদ দেয় `.azure/`। সেটি এভাবেই রাখুন— `.env` ফাইলগুলোতে সিক্রেট থাকতে পারে এবং রিসোর্স ID যিনি প্রভিশন করেছেন তাঁর জন্য নির্দিষ্ট। প্রত্যেক সতীর্থ স্থানীয়ভাবে **নিজের** এনভায়রনমেন্ট তৈরি করেন:

```bash
# Every developer runs this once to get their own isolated environment
azd env new dev-alice
azd up
```

**এনভায়রনমেন্টের মধ্যে পরিবর্তন করা.** একাধিক এনভায়রনমেন্ট পরিচালনাকারী ডেভেলপার কমান্ড চালানোর আগে সক্রিয়টি নির্বাচন করেন:

```bash
azd env list                 # see all local environments and which is default
azd env select staging       # make 'staging' the active environment
azd env get-values           # confirm you're pointed at the right one
```

**টিমকে সিক্রেটবিহীন ডিফল্ট সরবরাহ করা.** কমিট করুন `.env.example` উপেক্ষিত `.azure/` ডিরেক্টরির বাইরে। নতুন সতীর্থরা এটিকে একটি স্থানীয় উপেক্ষিত ফাইলে কপি করেন, মান পূরণ করেন এবং স্পষ্টভাবে ইমপোর্ট করেন `azd env set --file <local-file>`দিয়ে। কার্যকর এনভায়রনমেন্টের ওপর কখনো ফাঁকা প্লেসহোল্ডার ইমপোর্ট করবেন না।

**CI-এ এনভায়রনমেন্ট/CD.** পাইপলাইন আপনার স্থানীয় `.azure/` ফোল্ডার পড়ে না। পরিবর্তে এনভায়রনমেন্টের মান পাইপলাইন ভেরিয়েবল/সিক্রেট হিসেবে দিন, আর azd প্রসেস এনভায়রনমেন্ট থেকে সেগুলো পড়বে:

```bash
# In CI, azd reads these from the environment, not from .azure/
export AZURE_ENV_NAME=production
export AZURE_LOCATION=eastus2
export AZURE_SUBSCRIPTION_ID="<sub-id>"
azd provision --no-prompt
azd deploy --no-prompt
```

> **সাধারণ নিয়ম:** অবকাঠামোর কোড (`infra/`, `azure.yaml`) Git-এ শেয়ার করা হয়; এনভায়রনমেন্টের *অবস্থা ও সিক্রেট* (`.azure/`) প্রতিটি ডেভেলপার ও পাইপলাইনের জন্য আলাদা। `azd pipeline config` আপনার জন্য পাইপলাইন ভেরিয়েবল স্বয়ংক্রিয়ভাবে সেট করে।

## 🔐 প্রমাণীকরণ কনফিগারেশন

### Azure CLI ইন্টিগ্রেশন
```bash
# Explicit opt-in; NOT the default
azd config set auth.useAzCliAuth true

# Login with specific tenant
az login --tenant "<tenant-id>"

# Set default subscription
az account set --subscription "<subscription-id>"
```

### সার্ভিস প্রিন্সিপাল প্রমাণীকরণ
CI/CD পাইপলাইনের জন্য:
```bash
# Set environment variables
export AZURE_CLIENT_ID="your-client-id"
export AZURE_CLIENT_SECRET="your-client-secret"
export AZURE_TENANT_ID="your-tenant-id"

# Authenticate azd explicitly (prefer pipeline federation over a long-lived secret)
azd auth login --client-id "$AZURE_CLIENT_ID" \
  --client-secret "$AZURE_CLIENT_SECRET" --tenant-id "$AZURE_TENANT_ID"
```

### ম্যানেজড আইডেন্টিটি
Azure-এ হোস্ট করা এনভায়রনমেন্টের জন্য:
```bash
# Enable managed identity authentication
azd auth login --managed-identity
# Alternative: choose an identity assigned to the host by client ID
azd auth login --managed-identity --client-id "<managed-identity-client-id>"
```

## 🏗️ অবকাঠামো কনফিগারেশন

### Bicep প্যারামিটার
অবকাঠামোর প্যারামিটার কনফিগার করুন `infra/main.parameters.json`:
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

### Terraform কনফিগারেশন
Terraform প্রজেক্টের জন্য, azd প্লেসহোল্ডার প্রতিস্থাপন করে `infra/main.tfvars.json`এ। এই নামগুলো ঘোষিত Terraform ইনপুট ভেরিয়েবলের সঙ্গে মিলতে হবে:
```json
{
  "environment_name": "${AZURE_ENV_NAME}",
  "location": "${AZURE_LOCATION}",
  "app_service_sku": "B1"
}
```

## 🚀 ডিপ্লয়মেন্ট কনফিগারেশন

### বিল্ড কনফিগারেশন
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

### Docker কনফিগারেশন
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
পাথগুলো সার্ভিস প্রজেক্টের সাপেক্ষে নির্ধারিত। Dockerfile-এ ব্যবহৃত সব `ARG` মান ঘোষণা করতে হবে। মাল্টি-স্টেজ বিল্ডের জন্য ডিপ্লয়যোগ্য স্টেজটি শেষে রাখুন অথবা কাস্টম প্যাকেজিং ওয়ার্কফ্লো ব্যবহার করুন; `docker.target` পর্যালোচিত স্কিমায় সমর্থিত প্রপার্টি নয়।

## 🔧 উন্নত কনফিগারেশন

### কাস্টম রিসোর্স নামকরণ
```yaml
# azure.yaml fragment: override resource-group discovery where appropriate
resourceGroup: rg-${AZURE_ENV_NAME}
```

Bicep-এ প্রকৃত রিসোর্সের নাম নির্ধারণ করুন/Terraform-এ এবং রিসোর্স গ্রুপ তৈরি এই সেটিংয়ের সঙ্গে সামঞ্জস্যপূর্ণ রাখুন। কোনো সাধারণ `naming.storageAccount` বা `naming.keyVault` কনফিগারেশন কী নেই।

### নেটওয়ার্ক কনফিগারেশন
```json
{
  "vnetAddressPrefix": { "value": "10.0.0.0/16" },
  "subnetAddressPrefix": { "value": "10.0.1.0/24" },
  "enablePrivateEndpoints": { "value": true }
}
```

এই **ব্যাখ্যামূলক প্যারামিটার এন্ট্রিগুলো** মার্জ করুন `infra/main.parameters.json` এ, এই অংশের অধীনে: `parameters`এবং Bicep-এ সংশ্লিষ্ট প্যারামিটার ঘোষণা ও ব্যবহার করুন। এগুলো নিজে থেকে কিছু করে না।

### মনিটরিং কনফিগারেশন
Bicep-এ Application Insights ও Log Analytics প্রভিশন করুন/Terraform-এ এবং আপনার SDK-তে অ্যাপ্লিকেশন টেলিমেট্রি কনফিগার করুন। কোনো সাধারণ শীর্ষ-স্তরের `monitoring` ব্লক নেই `azure.yaml` এ যা এই রিসোর্সগুলো তৈরি করে। দেখুন [মনিটরিং অবকাঠামো](../chapter-04-infrastructure/provisioning.md#-monitoring-and-observability).

## 🎯 এনভায়রনমেন্ট-নির্দিষ্ট কনফিগারেশন

### ডেভেলপমেন্ট এনভায়রনমেন্ট
```bash
# .azure/development/.env
DEBUG=true
LOG_LEVEL=debug
ENABLE_HOT_RELOAD=true
MOCK_EXTERNAL_APIS=true
```

### স্টেজিং এনভায়রনমেন্ট
```bash
# .azure/staging/.env
DEBUG=false
LOG_LEVEL=info
ENABLE_MONITORING=true
USE_PRODUCTION_APIS=true
```

### প্রোডাকশন এনভায়রনমেন্ট
```bash
# .azure/production/.env
DEBUG=false
LOG_LEVEL=error
ENABLE_MONITORING=true
ENABLE_SECURITY_HEADERS=true
```

## 🔍 কনফিগারেশন যাচাই

### কনফিগারেশন যাচাই করুন
```bash
# Inspect supported global settings and current project
azd config options
azd show

# Test environment variables
azd env get-values

# Validate infrastructure
azd provision --preview
```

### কনফিগারেশন স্ক্রিপ্ট
যাচাইয়ের স্ক্রিপ্ট তৈরি করুন `scripts/`:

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

## 🎓 সর্বোত্তম চর্চা

### ১. এনভায়রনমেন্ট ভেরিয়েবল ব্যবহার করুন
```yaml
# Good: Use environment variables
database:
  connectionString: ${DATABASE_CONNECTION_STRING}

```

সংবেদনশীল মান হার্ডকোড করা এড়িয়ে চলুন (আলাদা ব্যাখ্যামূলক কনফিগারেশন, একই ফাইলে দ্বিতীয় `database` কী নয়):

```yaml
# Avoid: Hardcode sensitive values
database:
  connectionString: "Server=myserver;Database=mydb;User=myuser;Password=mypassword"
```

### ২. কনফিগারেশন ফাইল সংগঠিত করুন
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

### ৩. ভার্সন কন্ট্রোল বিবেচনা
```bash
# .gitignore
.azure/*/config.json         # Environment configs (contain resource IDs)
.azure/*/.env               # Environment variables (may contain secrets)
.env                        # Local environment file
```

### ৪. কনফিগারেশন ডকুমেন্টেশন
আপনার কনফিগারেশন নথিভুক্ত করুন `CONFIG.md`:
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

## 🎯 হাতে-কলমে অনুশীলন

### অনুশীলন ১: একাধিক এনভায়রনমেন্ট কনফিগারেশন (১৫ মিনিট)

**লক্ষ্য**: ভিন্ন মানসহ তিনটি স্থানীয় এনভায়রনমেন্ট তৈরি ও কনফিগার করুন। একটি ইনিশিয়ালাইজ করা প্রজেক্টে শুরু করুন; এগুলো আগে থেকেই থাকলে অব্যবহৃত নাম ব্যবহার করুন। এই অ্যাপ্লিকেশন-নির্দিষ্ট মানগুলো টেলিমেট্রি/রানটাইম সেটিংস পরিবর্তন করে না, যতক্ষণ না আপনার টেমপ্লেট সেগুলো ব্যবহার করে।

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

**সাফল্যের মানদণ্ড:**
- [ ] তিনটি এনভায়রনমেন্ট সফলভাবে তৈরি হয়েছে
- [ ] প্রতিটি এনভায়রনমেন্টের স্বতন্ত্র কনফিগারেশন রয়েছে
- [ ] ত্রুটি ছাড়া এনভায়রনমেন্টের মধ্যে পরিবর্তন করা যায়
- [ ] `azd env list` তিনটি এনভায়রনমেন্টই দেখায়

### অনুশীলন ২: Key Vault সিক্রেট রেফারেন্স (১০-২০ মিনিট)

**লক্ষ্য**: প্লেইনটেক্সটের বদলে একটি Key Vault রেফারেন্স সংরক্ষণ করুন। **শুরুর শর্ত:** একটি ইনিশিয়ালাইজ করা এনভায়রনমেন্ট, Azure-এ সাইন-ইন এবং একটি ডামি সিক্রেট তৈরি/পড়ার অনুমতিসহ একটি Key Vault-এ অ্যাক্সেস। Vault অপারেশনে খরচ হতে পারে।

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

**সাফল্যের মানদণ্ড:**
- [ ] ইন্টারঅ্যাকটিভ কমান্ড নির্বাচিত vault ও সিক্রেট রেফারেন্স জানায়
- [ ] স্থানীয় `.env` ডামি সিক্রেটের পরিবর্তে একটি রেফারেন্স ধারণ করে
- [ ] ব্যাখ্যা করতে পারেন যে রানটাইম আইডেন্টিটি/RBAC ও ব্যবহার এখনও কনফিগার করতে হবে

**সাধারণ সমস্যা:** একটি 403-এর ক্ষেত্রে সঠিক vault ডেটা-প্লেন রোল ও তা কার্যকর হওয়ার জন্য সময় প্রয়োজন; `azd env set ... --secret` বৈধ কমান্ড নয়। সাধারণ `get-values`/`get-value` আউটপুটের সংবেদনশীল তথ্য আড়াল করা আছে বলে ধরে নেওয়া যাবে না। প্রশিক্ষণের রেফারেন্স সরান `azd env unset TRAINING_API_KEY`দিয়ে; এতে vault সিক্রেট মুছে যায় না, সেটি তৈরি করে থাকলে আলাদাভাবে পরিষ্কার করতে হবে।

## পরবর্তী পদক্ষেপ

- [আপনার প্রথম প্রজেক্ট](../chapter-01-foundation/first-project.md) - বাস্তবে কনফিগারেশন প্রয়োগ করুন
- [ডিপ্লয়মেন্ট গাইড](../chapter-04-infrastructure/deployment-guide.md) - ডিপ্লয়মেন্টের জন্য কনফিগারেশন ব্যবহার করুন
- [রিসোর্স প্রভিশন করা](../chapter-04-infrastructure/provisioning.md) - প্রোডাকশনের জন্য প্রস্তুত কনফিগারেশন

## তথ্যসূত্র

- [azd কনফিগারেশন রেফারেন্স](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/reference)
- [azure.yaml স্কিমা](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-schema)
- [এনভায়রনমেন্ট ভেরিয়েবল](https://learn.microsoft.com/azure/developer/azure-developer-cli/manage-environment-variables)

---

**অধ্যায় নেভিগেশন:**
- **📚 কোর্সের হোম**: [নতুনদের জন্য AZD](../../README.md)
- **📖 বর্তমান অধ্যায়**: অধ্যায় ৩ - কনফিগারেশন ও প্রমাণীকরণ
- **⬅️ পূর্ববর্তী**: [আপনার প্রথম প্রজেক্ট](../chapter-01-foundation/first-project.md)
- **➡️ পরবর্তী অধ্যায়**: [অধ্যায় ৪: কোড হিসেবে অবকাঠামো](../chapter-04-infrastructure/deployment-guide.md)
- **পরবর্তী পাঠ**: [প্রমাণীকরণ ও নিরাপত্তা](authsecurity.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->