# আপনার প্রথম প্রকল্প—হাতে-কলমে টিউটোরিয়াল

**অধ্যায় নেভিগেশন:**
- **📚 কোর্সের হোম**: [নতুনদের জন্য AZD](../../README.md)
- **📖 বর্তমান অধ্যায়**: অধ্যায় ১—ভিত্তি ও দ্রুত শুরু
- **⬅️ পূর্ববর্তী**: [ইনস্টলেশন ও সেটআপ](installation.md)
- **➡️ পরবর্তী**: [আপনার নিজের অ্যাপ আনুন](bring-your-own-app.md)
- **🚀 পরবর্তী অধ্যায়**: [অধ্যায় ২: AI-প্রথম ডেভেলপমেন্ট](../chapter-02-ai-development/microsoft-foundry-integration.md)

## ভূমিকা

আপনার প্রথম Azure Developer CLI প্রকল্পে স্বাগতম! আপনি React ফ্রন্টএন্ড, Node.js API এবং Azure Cosmos DB-সহ একটি করণীয় অ্যাপ স্থাপন করবেন। টেমপ্লেটটির ঐতিহাসিক নামটি অপরিবর্তিত আছে `todo-nodejs-mongo`; এর বর্তমান অবকাঠামোতে NoSQL-এর জন্য Cosmos DB ব্যবহৃত হয়, তাই ডাউনলোড করা README পরীক্ষা করুন এবং `infra/` নাম দেখে ডেটাবেস API সম্পর্কে অনুমান করবেন না।

> পর্যালোচনা করা হয়েছে `azd 1.37.2` এবং ২০২৬ সালের নভেম্বরে প্রকাশ্য টেমপ্লেটটির সঙ্গে। নিচের উদাহরণগুলো Bash ব্যবহার করে; JSON থেকে তথ্য বের করতেও `jq`প্রয়োজন। Azure-এ স্থাপনের জন্য খরচ হতে পারে, এবং এই পর্যালোচনায় স্থাপন করা হয়নি।

> **সংরক্ষণাগারভুক্ত টেমপ্লেটের বিজ্ঞপ্তি (2026-12-10):** বহিরাগত `todo-*` রিপোজিটরিগুলো
> এই ঐতিহাসিক নির্দেশিকায় ব্যবহৃত, এখন সংরক্ষণাগারভুক্ত। এদের নির্ভরতা/রানটাইমের
> সামঞ্জস্য এই কোর্সের বর্তমান নমুনা পরীক্ষায় যাচাই করা হয়নি। রক্ষণাবেক্ষণাধীন প্রথম স্থাপনার জন্য
> অনুসরণ করুন
> [স্থানীয় Flask API নির্দেশিকা](../../examples/container-app/simple-flask-api/README.md).
> নিচের পুরোনো টেমপ্লেট কমান্ডগুলোকে বর্তমান সুপারিশকৃত পদ্ধতি হিসেবে বিবেচনা করবেন না।

## শেখার লক্ষ্য

এই টিউটোরিয়াল সম্পন্ন করার পর আপনি:
- টেমপ্লেট ব্যবহার করে azd প্রকল্প শুরু করার কর্মপ্রবাহে দক্ষ হবেন
- Azure Developer CLI প্রকল্পের কাঠামো ও কনফিগারেশন ফাইল বুঝবেন
- অবকাঠামো সরবরাহসহ Azure-এ সম্পূর্ণ অ্যাপ্লিকেশন স্থাপন করবেন
- অ্যাপ্লিকেশন হালনাগাদ ও পুনঃস্থাপনের কৌশল প্রয়োগ করবেন
- ডেভেলপমেন্ট ও স্টেজিংয়ের জন্য একাধিক এনভায়রনমেন্ট পরিচালনা করবেন
- রিসোর্স পরিষ্কার করা ও খরচ পরিচালনার অনুশীলন প্রয়োগ করবেন

## শেখার ফলাফল

সম্পন্ন করার পর আপনি পারবেন:
- স্বাধীনভাবে টেমপ্লেট থেকে azd প্রকল্প শুরু ও কনফিগার করতে
- কার্যকরভাবে azd প্রকল্পের কাঠামো ঘুরে দেখা ও পরিবর্তন করতে
- একটি কমান্ড ব্যবহার করে Azure-এ পূর্ণ-স্ট্যাক অ্যাপ্লিকেশন স্থাপন করতে
- সাধারণ স্থাপন সমস্যা ও প্রমাণীকরণজনিত সমস্যা সমাধান করতে
- স্থাপনার বিভিন্ন ধাপের জন্য একাধিক Azure এনভায়রনমেন্ট পরিচালনা করতে
- অ্যাপ্লিকেশন হালনাগাদের জন্য ধারাবাহিক স্থাপনার কর্মপ্রবাহ প্রয়োগ করতে

## শুরু করা

### পূর্বশর্তের তালিকা
- ✅ Azure Developer CLI ইনস্টল করা আছে ([ইনস্টলেশন নির্দেশিকা](installation.md))
- ✅ AZD প্রমাণীকরণ সম্পন্ন হয়েছে `azd auth login`
- ✅ আপনার সিস্টেমে Git ইনস্টল করা আছে
- ✅ Node.js 22 LTS (অথবা ডাউনলোড করা টেমপ্লেটের জন্য প্রয়োজনীয় সমর্থিত সংস্করণ)
- ✅ Visual Studio Code (সুপারিশকৃত)

এগিয়ে যাওয়ার আগে, রিপোজিটরির মূল ডিরেক্টরি থেকে সেটআপ যাচাইকারী চালান:

**Windows:** `./validate-setup.ps1`

**macOS / Linux:** `bash ./validate-setup.sh`

### আপনার সেটআপ যাচাই করুন
```bash
# Check azd installation
azd version

# Check AZD authentication
azd auth login --check-status
```

### ঐচ্ছিক Azure CLI প্রমাণীকরণ যাচাই করুন

```bash
az account show
```

### Node.js সংস্করণ পরীক্ষা করুন
```bash
node --version
```

## ধাপ ১: একটি টেমপ্লেট বেছে নিয়ে শুরু করুন

চলুন, React ফ্রন্টএন্ড ও Node.js API ব্যাকএন্ড-সহ জনপ্রিয় করণীয় অ্যাপ টেমপ্লেট দিয়ে শুরু করি।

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

### এইমাত্র কী হলো?
- টেমপ্লেটের কোড আপনার স্থানীয় ডিরেক্টরিতে ডাউনলোড হয়েছে
- একটি `azure.yaml` ফাইল তৈরি হয়েছে, যাতে সার্ভিসের সংজ্ঞা রয়েছে
- অবকাঠামো কোড সেটআপ করা হয়েছে `infra/` ডিরেক্টরিতে
- একটি এনভায়রনমেন্ট কনফিগারেশন তৈরি হয়েছে

## ধাপ ২: প্রকল্পের কাঠামো ঘুরে দেখুন

azd আমাদের জন্য কী তৈরি করেছে, তা পরীক্ষা করি:

```bash
# View the project structure
tree /f   # Windows
# or
find . -type f | head -20   # macOS/Linux
```

আপনি দেখতে পাবেন:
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

### বোঝার জন্য গুরুত্বপূর্ণ ফাইল

**azure.yaml** - আপনার azd প্রকল্পের মূল ফাইল:
```bash
# View the project configuration
cat azure.yaml
```

**infra/main.bicep** - অবকাঠামোর সংজ্ঞা:
```bash
# View the infrastructure code
head -30 infra/main.bicep
```

## ধাপ ৩: আপনার প্রকল্প কাস্টমাইজ করুন (ঐচ্ছিক)

স্থাপনের আগে আপনি অ্যাপ্লিকেশনটি কাস্টমাইজ করতে পারেন:

### ফ্রন্টএন্ড পরিবর্তন করুন
```bash
# Open the React app component
code src/web/src/layout/header.tsx
```

একটি সহজ পরিবর্তন করুন:
```tsx
// Replace the existing <Text variant="xLarge">ToDo</Text> element
<Text variant="xLarge">My Awesome Todo App</Text>
```

### এনভায়রনমেন্ট ভেরিয়েবল কনফিগার করুন
```bash
# Set custom environment variables
azd env set WEBSITE_TITLE "My First AZD App"
azd env set API_VERSION "v1.18"
# View all environment variables
azd env get-values
```

এই দুটি কাস্টম মান শুধু স্থানীয়ভাবে সংরক্ষণের উদাহরণ। মূল টেমপ্লেট এগুলো ব্যবহার করে না `WEBSITE_TITLE` অথবা `API_VERSION`, তাই এগুলো অ্যাপটি পরিবর্তন করে না। উপরে স্পষ্টভাবে সোর্স কোড সম্পাদনা করায় প্রদর্শিত শিরোনামটি পরিবর্তিত হয়।

## ধাপ ৪: Azure-এ স্থাপন করুন

এবার রোমাঞ্চকর অংশ—Azure-এ সবকিছু স্থাপন করা!

```bash
# Deploy infrastructure and application
azd up

# This command will:
# 1. Provision Azure resources (App Service, Cosmos DB, etc.)
# 2. Build your application
# 3. Deploy to the provisioned resources
# 4. Display the application URL
```

### স্থাপনের সময় কী ঘটছে?

কর্মপ্রবাহটি অবকাঠামো সরবরাহ করে এবং প্যাকেজ করে/কোড স্থাপন করে। সুনির্দিষ্ট ক্রম কাস্টমাইজ করা যায় `workflows.up` এখানে `azure.yaml`; এই টেমপ্লেটে আগে provision, পরে deploy নির্দিষ্ট করা আছে। প্রতিটি টেমপ্লেটে একই পর্যায়ক্রম থাকবে—এমন ধরে নেবেন না।

### প্রত্যাশিত আউটপুট
```
Packaging services (azd package)

SUCCESS: Your up workflow to provision and deploy to Azure completed in 4 minutes 32 seconds.

You can view the resources created under the resource group rg-my-first-azd-app-dev in the Azure portal:
https://portal.azure.com/#@/resource/subscriptions/{subscription-id}/resourceGroups/rg-my-first-azd-app-dev

Navigate to the Todo app at:
https://app-web-abc123def.azurewebsites.net
```

## ধাপ ৫: আপনার অ্যাপ্লিকেশন পরীক্ষা করুন

### আপনার অ্যাপ্লিকেশন খুলুন
স্থাপনার আউটপুটে দেওয়া URL-এ ক্লিক করুন, অথবা যেকোনো সময় এটি সংগ্রহ করুন:
```bash
# Get application endpoints
azd show

# Open the application in your browser
azd show --output json | jq -er '.services.web.ingressUrl'
```

### করণীয় অ্যাপ পরীক্ষা করুন
1. **একটি করণীয় যোগ করুন** - "Add Todo"-তে ক্লিক করে একটি কাজ লিখুন
2. **সম্পন্ন হিসেবে চিহ্নিত করুন** - সম্পন্ন কাজগুলোতে টিক দিন
3. **আইটেম মুছুন** - আর প্রয়োজন নেই এমন করণীয় মুছে ফেলুন

### আপনার অ্যাপ্লিকেশন পর্যবেক্ষণ করুন
```bash
# Open Azure portal for your resources
azd monitor

# View application logs
azd monitor --logs

# View live metrics
azd monitor --live
```

### ✅ আপনার স্থাপন যাচাই করুন

এগোনোর আগে, সবকিছু সত্যিই কাজ করছে কি না নিশ্চিত করতে এই দ্রুত তালিকাটি দেখে নিন—"স্থাপন সফল হয়েছে" মানেই "অ্যাপ কাজ করছে" ধরে নেবেন না:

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

**যখন স্থাপন যাচাই করা হয়েছে:**
- ✅ `azd show` তখন এটি ব্যবহারযোগ্য এন্ডপয়েন্ট URL দেখায়
- ✅ URL-টি ব্রাউজারে ত্রুটি ছাড়াই খোলে
- ✅ মূল বৈশিষ্ট্যগুলো কাজ করে (যোগ করা/সম্পন্ন করা/একটি করণীয় মুছে ফেলা)
- ✅ `azd monitor --logs` তখন অপ্রত্যাশিত ত্রুটি ছাড়াই অনুরোধ আসতে দেখা যায়

কোনো যাচাই ব্যর্থ হলে, দেখুন [অধ্যায় ৭: সমস্যা সমাধান](../chapter-07-troubleshooting/README.md).

## ধাপ ৬: পরিবর্তন করে পুনরায় স্থাপন করুন

চলুন, একটি পরিবর্তন করে দেখি হালনাগাদ করা কত সহজ:

### API পরিবর্তন করুন
```bash
# Edit the API code
code src/api/src/routes/lists.ts
```

একটি কাস্টম রেসপন্স হেডার যোগ করুন:
```javascript
// Find a route handler and add:
res.header('X-Powered-By', 'Azure Developer CLI');
```

### শুধু কোডের পরিবর্তনগুলো স্থাপন করুন
```bash
# Deploy only the application code (skip infrastructure)
azd deploy

# This is much faster than 'azd up' since infrastructure already exists
```

## ধাপ ৭: একাধিক এনভায়রনমেন্ট পরিচালনা করুন

প্রোডাকশনের আগে পরিবর্তন পরীক্ষা করতে একটি স্টেজিং এনভায়রনমেন্ট তৈরি করুন:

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

### এনভায়রনমেন্টের তুলনা
```bash
# View dev environment
azd env select dev
azd show

# View staging environment  
azd env select staging
azd show
```

## ধাপ ৮: রিসোর্স পরিষ্কার করুন

পরীক্ষা-নিরীক্ষা শেষ হলে চলমান খরচ এড়াতে রিসোর্স পরিষ্কার করুন:

```bash
# Review and delete BOTH environments created in this tutorial
azd down --environment dev
azd down --environment staging

# Automation alternative for a selected disposable environment:
# azd down --environment dev --force --purge
# --purge affects supported soft-deleted Azure resources, not local .azure files.
```

## প্রচলিত অ্যাপ বনাম AI-চালিত অ্যাপ: একই কর্মপ্রবাহ

আপনি এইমাত্র একটি প্রচলিত ওয়েব অ্যাপ্লিকেশন স্থাপন করেছেন। কিন্তু এর বদলে Microsoft Foundry Models-সমর্থিত চ্যাট অ্যাপের মতো একটি AI-চালিত অ্যাপ স্থাপন করতে চাইলে কী হতো?

সুখবর হলো: **কর্মপ্রবাহটি একই.**

| ধাপ | প্রচলিত করণীয় অ্যাপ | AI চ্যাট অ্যাপ |
|------|-----------------|-------------|
| শুরু করা (খালি ডিরেক্টরি) | `azd init --template todo-nodejs-mongo .` | `azd init --template azure-search-openai-demo .` |
| প্রমাণীকরণ | `azd auth login` | `azd auth login` |
| স্থাপন | `azd up` | `azd up` |
| পর্যবেক্ষণ | `azd monitor` | `azd monitor` |
| পরিষ্কার করা | `azd down --force --purge` | `azd down --force --purge` |

জীবনচক্রের কমান্ডগুলো একই, তবে পূর্বশর্ত আলাদা। AI টেমপ্লেটের জন্য মডেল অ্যাক্সেস, আঞ্চলিক কোটা, ডেটা ইনজেশন এবং অতিরিক্ত কনফিগারেশন লাগতে পারে। স্থাপনের আগে এর README পড়ুন; `azd up` অনুপস্থিত অনুমতি বা কোটা সরবরাহ করতে পারে না।

এটাই azd-এর মূল নীতি: **একটি কর্মপ্রবাহ, যেকোনো ওয়ার্কলোড.** এই টিউটোরিয়ালে আপনি যে দক্ষতাগুলো অনুশীলন করেছেন—শুরু করা, স্থাপন, পর্যবেক্ষণ, পুনরায় স্থাপন ও পরিষ্কার করা—সেগুলো AI অ্যাপ্লিকেশন ও এজেন্টের ক্ষেত্রেও সমানভাবে প্রযোজ্য।

---

## আপনি যা শিখেছেন

অভিনন্দন! আপনি সফলভাবে:
- ✅ একটি টেমপ্লেট থেকে azd প্রকল্প শুরু করেছেন
- ✅ প্রকল্পের কাঠামো ও গুরুত্বপূর্ণ ফাইলগুলো ঘুরে দেখেছেন
- ✅ Azure-এ একটি পূর্ণ-স্ট্যাক অ্যাপ্লিকেশন স্থাপন করেছেন
- ✅ কোড পরিবর্তন করে পুনরায় স্থাপন করেছেন
- ✅ একাধিক এনভায়রনমেন্ট পরিচালনা করেছেন
- ✅ রিসোর্স পরিষ্কার করেছেন

## 🎯 দক্ষতা যাচাইয়ের অনুশীলন

### অনুশীলন ১: অন্য একটি টেমপ্লেট স্থাপন করুন (১৫ মিনিট)
**লক্ষ্য**: azd init ও স্থাপন কর্মপ্রবাহে দক্ষতা দেখান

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

**সাফল্যের মানদণ্ড:**
- [ ] অ্যাপ্লিকেশন ত্রুটি ছাড়াই স্থাপিত হয়
- [ ] ব্রাউজারে অ্যাপ্লিকেশনের URL-এ প্রবেশ করা যায়
- [ ] অ্যাপ্লিকেশনটি সঠিকভাবে কাজ করে (যোগ করা/করণীয় মুছে ফেলা)
- [ ] সব রিসোর্স সফলভাবে পরিষ্কার করা হয়েছে

### অনুশীলন ২: কনফিগারেশন কাস্টমাইজ করুন (২০ মিনিট)
**লক্ষ্য**: এনভায়রনমেন্টের মান স্থানীয়ভাবে সংরক্ষণ করার অনুশীলন করুন, তবে একে রানটাইম কনফিগারেশন ভেবে ভুল করবেন না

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

**সাফল্যের মানদণ্ড:**
- [ ] কাস্টম এনভায়রনমেন্ট সফলভাবে তৈরি হয়েছে
- [ ] এনভায়রনমেন্ট ভেরিয়েবল সেট করা যায় এবং পুনরুদ্ধার করা যায়
- [ ] `azd env get-value APP_TITLE` দেখায় `My Custom Todo App`
- [ ] কোড/বা অবকাঠামো এগুলো ব্যবহার না করলে কেন এই মানগুলো মূল অ্যাপ পরিবর্তন করে না, তা ব্যাখ্যা করতে পারেন

### অনুশীলন ৩: বহু-এনভায়রনমেন্ট কর্মপ্রবাহ (২৫ মিনিট)
**লক্ষ্য**: এনভায়রনমেন্ট ব্যবস্থাপনা ও স্থাপনার কৌশলে দক্ষতা অর্জন করুন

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

**সাফল্যের মানদণ্ড:**
- [ ] ভিন্ন কনফিগারেশনসহ দুটি এনভায়রনমেন্ট তৈরি হয়েছে
- [ ] দুটি এনভায়রনমেন্টই সফলভাবে স্থাপিত হয়েছে
- [ ] এনভায়রনমেন্টগুলোর মধ্যে বদল করতে পারেন `azd env select`
- [ ] এনভায়রনমেন্টগুলোর ভেরিয়েবল আলাদা
- [ ] দুটি এনভায়রনমেন্টই সফলভাবে পরিষ্কার করা হয়েছে

## 📊 আপনার অগ্রগতি

**ব্যয়িত সময়**: ~৬০–৯০ মিনিট  
**অর্জিত দক্ষতা**:
- ✅ টেমপ্লেটভিত্তিক প্রকল্প শুরু করা
- ✅ Azure রিসোর্স সরবরাহ করা
- ✅ অ্যাপ্লিকেশন স্থাপনার কর্মপ্রবাহ
- ✅ এনভায়রনমেন্ট ব্যবস্থাপনা
- ✅ কনফিগারেশন ব্যবস্থাপনা
- ✅ রিসোর্স পরিষ্কার করা ও খরচ ব্যবস্থাপনা

**পরবর্তী ধাপ**: আপনি প্রস্তুত [কনফিগারেশন নির্দেশিকা](../chapter-03-configuration/configuration.md) উন্নত কনফিগারেশন পদ্ধতি শিখতে!

## সাধারণ সমস্যার সমাধান

### প্রমাণীকরণে ত্রুটি
```bash
# Re-authenticate with azd (az login does not refresh azd's default credentials)
azd auth login

# Verify the selected environment's subscription
azd env get-value AZURE_SUBSCRIPTION_ID
```

### স্থাপনে ব্যর্থতা
```bash
# Enable debug logging
azd up --debug

# View application logs in Azure
azd monitor --logs

# For Container Apps, use Azure CLI:
# az containerapp logs show --name <app-name> --resource-group <rg-name> --follow
```

### রিসোর্সের নাম নিয়ে দ্বন্দ্ব
```bash
# Use a unique environment name
azd env new dev-$(whoami)-$(date +%s)
```

### পোর্ট/নেটওয়ার্ক সমস্যা
```bash
# Check if ports are available
netstat -an | grep :3000
netstat -an | grep :3100
```

## পরবর্তী পদক্ষেপ

আপনার প্রথম প্রকল্প সম্পন্ন করার পর, এই উন্নত বিষয়গুলো ঘুরে দেখুন:

### ১. অবকাঠামো কাস্টমাইজ করুন
- [কোড হিসেবে অবকাঠামো](../chapter-04-infrastructure/provisioning.md)
- [ডেটাবেস অবকাঠামো যোগ করুন](../chapter-04-infrastructure/provisioning.md#%EF%B8%8F-database-provisioning)

### ২. CI সেটআপ করুন/CD
- [স্থাপন নির্দেশিকা](../chapter-04-infrastructure/deployment-guide.md) - সম্পূর্ণ CI/CD কর্মপ্রবাহ
- [Azure Developer CLI ডকুমেন্টেশন](https://learn.microsoft.com/azure/developer/azure-developer-cli/configure-devops-pipeline) - পাইপলাইন কনফিগারেশন

### ৩. প্রোডাকশনের সেরা অনুশীলন
- [স্থাপন নির্দেশিকা](../chapter-04-infrastructure/deployment-guide.md) - নিরাপত্তা, কর্মক্ষমতা ও পর্যবেক্ষণ

### ৪. আরও টেমপ্লেট ঘুরে দেখুন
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

## অতিরিক্ত রিসোর্স

### শেখার উপকরণ
- [Azure Developer CLI ডকুমেন্টেশন](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure আর্কিটেকচার সেন্টার](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure Well-Architected Framework](https://learn.microsoft.com/en-us/azure/well-architected/)

### কমিউনিটি ও সহায়তা
- [Azure Developer CLI GitHub](https://github.com/Azure/azure-dev)
- [Azure Developer কমিউনিটি](https://techcommunity.microsoft.com/t5/azure-developer-community/ct-p/AzureDevCommunity)
- [Stack Overflow - azure-developer-cli](https://stackoverflow.com/questions/tagged/azure-developer-cli)

### টেমপ্লেট ও উদাহরণ
- [অফিশিয়াল টেমপ্লেট গ্যালারি](https://azure.github.io/awesome-azd/)
- [কমিউনিটির টেমপ্লেট অবদান](https://github.com/Azure/awesome-azd)
- [Todo Template-এর সোর্স](https://github.com/Azure-Samples/todo-nodejs-mongo)

---

**আপনার প্রথম azd প্রকল্প সম্পন্ন করার জন্য অভিনন্দন!** এখন আপনি আত্মবিশ্বাসের সঙ্গে Azure-এ চমৎকার অ্যাপ্লিকেশন তৈরি ও স্থাপন করতে প্রস্তুত।

---

**অধ্যায় নেভিগেশন:**
- **📚 কোর্সের হোম**: [নতুনদের জন্য AZD](../../README.md)
- **📖 বর্তমান অধ্যায়**: অধ্যায় ১—ভিত্তি ও দ্রুত শুরু
- **⬅️ পূর্ববর্তী**: [ইনস্টলেশন ও সেটআপ](installation.md)
- **➡️ পরবর্তী**: [আপনার নিজের অ্যাপ আনুন](bring-your-own-app.md)
- **🚀 পরবর্তী অধ্যায়**: [অধ্যায় ২: AI-প্রথম ডেভেলপমেন্ট](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->