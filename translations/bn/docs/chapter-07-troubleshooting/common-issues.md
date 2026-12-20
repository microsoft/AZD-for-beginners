# সাধারণ সমস্যা ও সমাধান

**অধ্যায় নেভিগেশন:**
- **📚 কোর্সের মূল পৃষ্ঠা**: [নতুনদের জন্য AZD](../../README.md)
- **📖 বর্তমান অধ্যায়**: অধ্যায় ৭ - সমস্যা সমাধান ও ডিবাগিং
- **⬅️ পূর্ববর্তী অধ্যায়**: [অধ্যায় ৬: প্রি-ফ্লাইট পরীক্ষা](../chapter-06-pre-deployment/preflight-checks.md)
- **➡️ পরবর্তী**: [ডিবাগিং নির্দেশিকা](debugging.md)
- **🚀 পরবর্তী অধ্যায়**: [অধ্যায় ৮: প্রোডাকশন ও এন্টারপ্রাইজ প্যাটার্ন](../chapter-08-production/production-ai-practices.md)

## ভূমিকা

এই বিস্তৃত সমস্যা সমাধান নির্দেশিকায় Azure Developer CLI ব্যবহার করার সময় সবচেয়ে বেশি দেখা যায় এমন সমস্যাগুলো তুলে ধরা হয়েছে। প্রমাণীকরণ, ডিপ্লয়মেন্ট, অবকাঠামো প্রভিশনিং এবং অ্যাপ্লিকেশন কনফিগারেশনের সাধারণ সমস্যাগুলো কীভাবে শনাক্ত, নির্ণয় ও সমাধান করতে হয় তা শিখুন। প্রতিটি সমস্যার সঙ্গে রয়েছে বিস্তারিত লক্ষণ, মূল কারণ এবং ধাপে ধাপে সমাধানের পদ্ধতি।

## শেখার লক্ষ্য

এই নির্দেশিকা সম্পন্ন করলে আপনি:
- Azure Developer CLI-সংক্রান্ত সমস্যা নির্ণয়ের কৌশল আয়ত্ত করবেন
- প্রমাণীকরণ ও অনুমতি-সংক্রান্ত সাধারণ সমস্যা এবং সেগুলোর সমাধান বুঝবেন
- ডিপ্লয়মেন্ট ব্যর্থতা, অবকাঠামো প্রভিশনিংয়ের ত্রুটি এবং কনফিগারেশন সমস্যা সমাধান করবেন
- আগাম পর্যবেক্ষণ ও ডিবাগিং কৌশল বাস্তবায়ন করবেন
- জটিল সমস্যার জন্য পদ্ধতিগত সমস্যা সমাধান পদ্ধতি প্রয়োগ করবেন
- ভবিষ্যতের সমস্যা প্রতিরোধে যথাযথ লগিং ও পর্যবেক্ষণ কনফিগার করবেন

## শেখার ফলাফল

সম্পন্ন করার পর আপনি পারবেন:
- অন্তর্নির্মিত ডায়াগনস্টিক টুল ব্যবহার করে Azure Developer CLI-র সমস্যা নির্ণয় করতে
- প্রমাণীকরণ, সাবস্ক্রিপশন ও অনুমতি-সংক্রান্ত সমস্যা নিজে সমাধান করতে
- ডিপ্লয়মেন্ট ব্যর্থতা এবং অবকাঠামো প্রভিশনিংয়ের ত্রুটি কার্যকরভাবে সমাধান করতে
- অ্যাপ্লিকেশন কনফিগারেশন সমস্যা এবং পরিবেশ-নির্দিষ্ট সমস্যাগুলো ডিবাগ করতে
- সম্ভাব্য সমস্যা আগেভাগে শনাক্ত করতে পর্যবেক্ষণ ও সতর্কীকরণ ব্যবস্থা বাস্তবায়ন করতে
- লগিং, ডিবাগিং এবং সমস্যা সমাধানের কর্মপ্রবাহের সর্বোত্তম অনুশীলন প্রয়োগ করতে

## দ্রুত ডায়াগনস্টিক

> উদাহরণের নামগুলো/আপনার পরিবেশের মান দিয়ে প্রতিস্থাপন করুন। Bash, Bicep, JavaScript এবং প্যারামিটার-ফাইলের অংশগুলো নিচে আলাদাভাবে চিহ্নিত করা হয়েছে; এগুলো একসঙ্গে চালানোর মতো কোনো স্ক্রিপ্ট নয়। ডায়াগনস্টিক তথ্য শেয়ার করার আগে ধ্বংসাত্মক অপারেশনগুলো পর্যালোচনা করুন এবং গোপন তথ্য মুছে দিন। `azd monitor --logs` একটি ব্রাউজার খোলে; এটি টার্মিনাল লগ স্ট্রিম করে না।

নির্দিষ্ট সমস্যাগুলো দেখার আগে, ডায়াগনস্টিক তথ্য সংগ্রহ করতে এই কমান্ডগুলো চালান:

```bash
# Check azd version and health
azd version
azd config show

# Verify Azure authentication
az account show
az account list

# Check current environment
azd env list
azd env get-values

# Enable debug logging for the command being investigated
azd <command> --debug
```

## প্রমাণীকরণ সমস্যা

### সমস্যা: "অ্যাক্সেস টোকেন পেতে ব্যর্থ"
**লক্ষণ:**
- `azd up` প্রমাণীকরণ ত্রুটিসহ ব্যর্থ হয়
- কমান্ডে "অননুমোদিত" বা "অ্যাক্সেস অস্বীকৃত" দেখায়

**সমাধান:**
```bash
# 1. Authenticate azd separately (Azure CLI login alone may not authenticate azd)
azd auth login
azd auth login --check-status --output json

# 2. Authenticate Azure CLI when using az commands
az login
az account show

# 2. Clear cached credentials
az account clear
az login

# 3. Use device code flow (for headless systems)
az login --use-device-code

# 4. Set explicit subscription
az account set --subscription "your-subscription-id"
azd env set AZURE_SUBSCRIPTION_ID "your-subscription-id"
```

### সমস্যা: ডিপ্লয়মেন্টের সময় "পর্যাপ্ত সুবিধা নেই"
**লক্ষণ:**
- অনুমতি-সংক্রান্ত ত্রুটির কারণে ডিপ্লয়মেন্ট ব্যর্থ হয়
- কিছু Azure রিসোর্স তৈরি করা যায় না

**সমাধান:**
```bash
# 1. Check your Azure role assignments
az role assignment list --assignee $(az account show --query user.name -o tsv)

# 2. Ensure you have required roles
# - Contributor (for resource creation)
# - User Access Administrator (for role assignments)

# 3. Contact your Azure administrator for proper permissions
```

### সমস্যা: মাল্টি-টেন্যান্ট প্রমাণীকরণে সমস্যা
**সমাধান:**
```bash
# 1. Login with specific tenant
az login --tenant "your-tenant-id"

# 2. Authenticate azd with that tenant too
azd auth login --tenant-id "your-tenant-id"

# 3. Clear tenant cache if switching tenants
az account clear
```

## 🏗️ অবকাঠামো প্রভিশনিংয়ের ত্রুটি

### সমস্যা: রিসোর্সের নামের সংঘাত
**লক্ষণ:**
- "রিসোর্সের নামটি ইতিমধ্যে ব্যবহৃত হয়েছে" ত্রুটি
- রিসোর্স তৈরির সময় ডিপ্লয়মেন্ট ব্যর্থ হয়

**সমাধান:**
```bicep
// 1. Fragment inside your Bicep template
var resourceToken = toLower(uniqueString(subscription().id, environmentName, location))
// Inside a resource declaration:
name: '${applicationName}-${resourceToken}'
```

```bash
# 2. Change environment name
azd env new my-app-dev-$(whoami)-$(date +%s)

# 3. Delete ONLY a disposable environment after inspecting it and backing up data
azd down
```

### সমস্যা: অবস্থান/অঞ্চল উপলভ্য নয়
**লক্ষণ:**
- "রিসোর্সের ধরনের জন্য 'xyz' অবস্থানটি উপলভ্য নয়"
- নির্বাচিত অঞ্চলে কিছু SKU উপলভ্য নয়

**সমাধান:**
```bash
# 1. Check available locations for resource types
az provider show --namespace Microsoft.Web --query "resourceTypes[?resourceType=='sites'].locations" -o table

# 2. For a NEW environment choose a region supported by all required services
azd env set AZURE_LOCATION eastus2

# 3. Check service availability by region
# Visit: https://azure.microsoft.com/global-infrastructure/services/
```

অবস্থানের ভেরিয়েবল পরিবর্তন করলে বিদ্যমান রিসোর্স স্থানান্তরিত হয় না। বিদ্যমান রিসোর্স গ্রুপ বা রিসোর্সে অবস্থান পরিবর্তন প্রত্যাখ্যাত হতে পারে; অন্য অঞ্চলে পুনরায় ডিপ্লয় করার জন্য আলাদা পরিবেশ ব্যবহার করুন।

### সমস্যা: কোটা অতিক্রমের ত্রুটি
**লক্ষণ:**
- "রিসোর্সের ধরনের জন্য কোটা অতিক্রম করা হয়েছে"
- "রিসোর্সের সর্বোচ্চ সংখ্যা পূর্ণ হয়েছে"

**সমাধান:**
```bash
# 1. Check current quota usage
az vm list-usage --location eastus2 -o table

# 2. Request quota increase through Azure portal
# Go to: Subscriptions > Usage + quotas

```

ডেভেলপমেন্টের জন্য, সমর্থিত ছোট SKU বেছে নিন `infra/main.parameters.json`:

```json
{
  "appServiceSku": {
    "value": "B1"
  }
}
```

```bash
# 4. Clean up unused resources
az resource list --query "[?contains(name, 'unused')]" -o table
```

### সমস্যা: Bicep টেমপ্লেটের ত্রুটি
**লক্ষণ:**
- টেমপ্লেট যাচাই ব্যর্থ হয়
- Bicep ফাইলে সিনট্যাক্স ত্রুটি

**সমাধান:**
```bash
# 1. Validate Bicep syntax
az bicep build --file infra/main.bicep

# 2. Use Bicep linter
az bicep lint --file infra/main.bicep

# 3. Check parameter file syntax
cat infra/main.parameters.json | jq '.'

# 4. Preview deployment changes
azd provision --preview
```

## 🚀 ডিপ্লয়মেন্ট ব্যর্থতা

### সমস্যা: বিল্ড ব্যর্থতা
**লক্ষণ:**
- ডিপ্লয়মেন্টের সময় অ্যাপ্লিকেশন বিল্ড হতে ব্যর্থ হয়
- প্যাকেজ ইনস্টলেশনে ত্রুটি

**সমাধান:**
```bash
# 1. Check build output with debug flag
azd deploy web --debug

# 2. View deployed service status
azd show

# 3. Test build locally
cd src/web
npm install
npm run build

# 3. Check Node.js/Python version compatibility
node --version  # Should match azure.yaml settings
python --version

# 4. Clear build cache
# Preserve the committed dependency lock for reproducibility
npm ci

# 5. Check Dockerfile if using containers
docker build -t test-image .
docker run --rm test-image
```

### সমস্যা: কনটেইনার ডিপ্লয়মেন্ট ব্যর্থতা
**লক্ষণ:**
- কনটেইনার অ্যাপ চালু হতে ব্যর্থ হয়
- ইমেজ পুল করতে ত্রুটি

**সমাধান:**
```bash
# 1. Test Docker build locally
docker build -t my-app:latest .
docker run --rm -p 3000:3000 my-app:latest

# 2. Check container logs using Azure CLI
az containerapp logs show --name my-app --resource-group my-rg --follow

# 3. Monitor application through azd
azd monitor --logs

# 3. Verify container registry access
az acr login --name myregistry

# 4. Check container app configuration
az containerapp show --name my-app --resource-group my-rg
```

### সমস্যা: ডেটাবেস সংযোগ ব্যর্থতা
**লক্ষণ:**
- অ্যাপ্লিকেশন ডেটাবেসে সংযোগ করতে পারে না
- সংযোগের সময়সীমা অতিক্রমের ত্রুটি

**সমাধান:**
```bash
# 1. Check database firewall rules
az postgres flexible-server firewall-rule list --name mydb --resource-group myrg

# 2. Test connectivity from application
# Add to your app temporarily:
curl -v telnet://mydb.postgres.database.azure.com:5432

# 3. Verify connection string format
azd env get-values | grep DATABASE

# 4. Check database server status
az postgres flexible-server show --name mydb --resource-group myrg --query state
```

## 🔧 কনফিগারেশন সমস্যা

### সমস্যা: পরিবেশ ভেরিয়েবল কাজ করছে না
**লক্ষণ:**
- অ্যাপ কনফিগারেশনের মান পড়তে পারে না
- পরিবেশ ভেরিয়েবল ফাঁকা দেখায়

**সমাধান:**
```bash
# 1. Verify environment variables are set
azd env get-values
azd env get-value DATABASE_URL

# 2. Check how your Bicep/template maps values into the deployed app.
# azd env set updates local environment values; it does not directly update runtime settings.

# 3. Restart the application
azd deploy web

# 4. Check app service configuration
az webapp config appsettings list --name myapp --resource-group myrg
```

### সমস্যা: SSL/TLS সার্টিফিকেটের সমস্যা
**লক্ষণ:**
- HTTPS কাজ করছে না
- সার্টিফিকেট যাচাইয়ের ত্রুটি

**সমাধান:**
```bash
# 1. Check SSL certificate status
az webapp config ssl list --resource-group myrg

# 2. Enable HTTPS only
az webapp update --name myapp --resource-group myrg --https-only true

# 3. Add custom domain (if needed)
az webapp config hostname add --webapp-name myapp --resource-group myrg --hostname mydomain.com
```

### সমস্যা: CORS কনফিগারেশনের সমস্যা
**লক্ষণ:**
- ফ্রন্টএন্ড API-তে কল করতে পারে না
- ক্রস-অরিজিন অনুরোধ অবরুদ্ধ হয়েছে

**সমাধান:**
```bash
# 1. Configure CORS for App Service
az webapp cors add --name myapi --resource-group myrg --allowed-origins https://myapp.azurewebsites.net

```

2. আপনার বিদ্যমান Express অ্যাপ্লিকেশন আপডেট করুন (দিয়ে `cors` ইমপোর্ট করা):

```javascript
app.use(cors({
  origin: process.env.FRONTEND_URL,
  credentials: true
}));
```

```bash
# 3. Check if running on correct URLs
azd show
```

## 🌍 পরিবেশ ব্যবস্থাপনার সমস্যা

### সমস্যা: পরিবেশ পরিবর্তনে সমস্যা
**লক্ষণ:**
- ভুল পরিবেশ ব্যবহৃত হচ্ছে
- কনফিগারেশন সঠিকভাবে পরিবর্তিত হচ্ছে না

**সমাধান:**
```bash
# 1. List all environments
azd env list

# 2. Explicitly select environment
azd env select production

# 3. Verify current environment
azd env list

# 4. Create new environment if corrupted
azd env new production-new
azd env select production-new
```

### সমস্যা: পরিবেশ নষ্ট হয়ে যাওয়া
**লক্ষণ:**
- পরিবেশের অবস্থা অবৈধ দেখায়
- রিসোর্সের সঙ্গে কনফিগারেশন মেলে না

**সমাধান:**
```bash
# 1. Refresh environment state
azd env refresh

# 2. Reset environment configuration
azd env new production-reset
# Copy over required environment variables
azd env set DATABASE_URL "your-value"

# 3. azd env refresh reads outputs of a previous deployment; it does not
# import arbitrary existing resources or reconcile template drift.
# To adopt resources, use the template's documented existing-resource parameters.
```

## 🔍 পারফরম্যান্স সমস্যা

### সমস্যা: ডিপ্লয়মেন্টে বেশি সময় লাগছে
**লক্ষণ:**
- ডিপ্লয়মেন্টে অতিরিক্ত সময় লাগছে
- ডিপ্লয়মেন্টের সময় সময়সীমা অতিক্রম হচ্ছে

**সমাধান:**
```bash
# 1. Deploy specific services for faster iteration
azd deploy web
azd deploy api

# 2. Use code-only deployment when infrastructure unchanged
azd deploy  # Faster than azd up

# 3. Optimize the project's actual build script and image layers.

# 4. Check resource locations (use same region)
# Do not change AZURE_LOCATION to fix the latency of an existing deployment.
```

### সমস্যা: অ্যাপ্লিকেশনের পারফরম্যান্স সমস্যা
**লক্ষণ:**
- প্রতিক্রিয়ার সময় ধীর
- রিসোর্সের ব্যবহার বেশি

**সমাধান:**
```bash
# 1. Scale up resources
# Update the SKU parameter in infra/main.parameters.json, then review and
# provision infrastructure changes. azd deploy alone does not apply SKU changes.
azd provision --preview

# 2. Enable Application Insights monitoring
azd monitor --overview

# 3. Check application logs in Azure
az webapp log tail --name myapp --resource-group myrg
# or for Container Apps:
az containerapp logs show --name myapp --resource-group myrg --follow

# 4. Implement caching
# Add Redis cache to your infrastructure
```

## 🛠️ সমস্যা সমাধানের টুল ও কমান্ড

### ডিবাগ কমান্ড
```bash
# Comprehensive debugging
# Only rerun a mutating command when retrying is appropriate.
azd show --debug

# Check azd version
azd version

# View current configuration
azd config show

# Test connectivity
curl -v https://myapp.azurewebsites.net/health
```

### লগ বিশ্লেষণ
```bash
# Application logs via Azure CLI
az webapp log tail --name myapp --resource-group myrg

# Monitor application with azd
azd monitor --logs
azd monitor --live

# Azure resource logs
az monitor activity-log list --resource-group myrg --offset 1h --max-events 50

# Container logs (for Container Apps)
az containerapp logs show --name myapp --resource-group myrg --follow
```

### রিসোর্স অনুসন্ধান
```bash
# List all resources
az resource list --resource-group myrg -o table

# Check resource status
az webapp show --name myapp --resource-group myrg --query state

# Network diagnostics
az network watcher test-connectivity --source-resource myvm --dest-address myapp.azurewebsites.net --dest-port 443
```

## 🆘 আরও সহায়তা পাওয়া

### কখন বিষয়টি ঊর্ধ্বতন পর্যায়ে জানাবেন
- সব সমাধান চেষ্টা করার পরও প্রমাণীকরণ সমস্যা থেকে যায়
- Azure পরিষেবাগুলোর সঙ্গে অবকাঠামোগত সমস্যা
- বিলিং বা সাবস্ক্রিপশন-সংক্রান্ত সমস্যা
- নিরাপত্তা-সংক্রান্ত উদ্বেগ বা ঘটনা

### সহায়তার মাধ্যম
```bash
# 1. Check Azure Service Health
az rest --method get --uri "https://management.azure.com/subscriptions/{subscription-id}/providers/Microsoft.ResourceHealth/availabilityStatuses?api-version=2020-05-01"

# 2. Create Azure support ticket
# Go to: https://portal.azure.com -> Help + support

# 3. Community resources
# - Stack Overflow: azure-developer-cli tag
# - GitHub Issues: https://github.com/Azure/azure-dev/issues
# - Microsoft Q&A: https://learn.microsoft.com/en-us/answers/
```

### যে তথ্য সংগ্রহ করবেন
সহায়তার জন্য যোগাযোগ করার আগে, সংগ্রহ করুন:
- `azd version` আউটপুট
- `azd config show` আউটপুট
- `azd show` আউটপুট (বর্তমান ডিপ্লয়মেন্টের অবস্থা)
- ত্রুটির বার্তা (সম্পূর্ণ পাঠ্য)
- সমস্যাটি আবার ঘটানোর ধাপগুলো
- গোপন তথ্য সরানো পরিবেশের বিবরণ (কাঁচা `azd env get-values`কখনো শেয়ার করবেন না, কারণ এতে গোপন তথ্য থাকতে পারে)
- সমস্যাটি কখন শুরু হয়েছে তার সময়রেখা

### লগ সংগ্রহের স্ক্রিপ্ট
```bash
#!/bin/bash
# collect-debug-info.sh

echo "Collecting azd debug information..."
mkdir -p debug-logs

echo "System Information:" > debug-logs/system-info.txt
azd version >> debug-logs/system-info.txt
az --version >> debug-logs/system-info.txt

echo "Configuration:" > debug-logs/config.txt
azd config show >> debug-logs/config.txt
azd env list >> debug-logs/config.txt
# Do not collect environment values automatically: they can contain credentials.

echo "Current deployment status:" > debug-logs/status.txt
azd show >> debug-logs/status.txt

echo "Debug information collected in debug-logs/"
```

## 📊 সমস্যা প্রতিরোধ

### ডিপ্লয়মেন্টের আগের যাচাইতালিকা
```bash
# 1. Validate authentication
az account show

# 2. Check quotas and limits
az vm list-usage --location eastus2

# 3. Validate templates
az bicep build --file infra/main.bicep

# 4. Test locally first
npm run build
npm run test

# 5. Use dry-run deployments
azd provision --preview
```

### পর্যবেক্ষণ সেটআপ
```bicep
// Illustrative fragment, not a complete resource definition:
resource appInsights 'Microsoft.Insights/components@2020-02-02' = {
  // ... configuration
}
```

```bash
# Example App Service PLAN CPU alert (not a site metric)
az monitor metrics alert create \
  --name "High CPU Usage" \
  --resource-group myrg \
  --scopes /subscriptions/{id}/resourceGroups/myrg/providers/Microsoft.Web/serverfarms/myplan \
  --condition "avg CpuPercentage > 80"
```

### নিয়মিত রক্ষণাবেক্ষণ
```bash
# Weekly health checks (project-specific script you must implement)
./scripts/health-check.sh

# Monthly cost review
# Review current Cost Management data in the portal; Consumption API support
# depends on your billing agreement.

# Quarterly security review
az security assessment list
```

## সম্পর্কিত রিসোর্স

- [ডিবাগিং নির্দেশিকা](debugging.md) - উন্নত ডিবাগিং কৌশল
- [রিসোর্স প্রভিশনিং](../chapter-04-infrastructure/provisioning.md) - অবকাঠামো সমস্যা সমাধান
- [সক্ষমতা পরিকল্পনা](../chapter-06-pre-deployment/capacity-planning.md) - রিসোর্স পরিকল্পনার নির্দেশিকা
- [SKU নির্বাচন](../chapter-06-pre-deployment/sku-selection.md) - পরিষেবা স্তরের সুপারিশ

---

**পরামর্শ**: এই নির্দেশিকাটি বুকমার্ক করে রাখুন এবং কোনো সমস্যায় পড়লেই দেখে নিন। বেশিরভাগ সমস্যাই আগেও দেখা গেছে এবং সেগুলোর প্রতিষ্ঠিত সমাধান রয়েছে!

---

**নেভিগেশন**
- **পূর্ববর্তী পাঠ**: [রিসোর্স প্রভিশনিং](../chapter-04-infrastructure/provisioning.md)
- **পরবর্তী পাঠ**: [ডিবাগিং নির্দেশিকা](debugging.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->