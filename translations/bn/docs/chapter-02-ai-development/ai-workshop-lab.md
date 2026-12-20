# AI Workshop Lab: আপনার AI সমাধানগুলোকে AZD-এ ডেপ্লয়যোগ্য করা

**অধ্যায় নেভিগেশন:**
- **📚 কোর্সের হোম**: [নতুনদের জন্য AZD](../../README.md)
- **📖 বর্তমান অধ্যায়**: অধ্যায় ২ - AI-প্রথম উন্নয়ন
- **⬅️ পূর্ববর্তী**: [AI মডেল ডেপ্লয়মেন্ট](ai-model-deployment.md)
- **➡️ পরবর্তী**: [প্রোডাকশন AI-এর সর্বোত্তম অনুশীলন](../chapter-08-production/production-ai-practices.md)
- **🚀 পরবর্তী অধ্যায়**: [অধ্যায় ৩: কনফিগারেশন](../chapter-03-configuration/configuration.md)

## ওয়ার্কশপের সারসংক্ষেপ

এই হাতে-কলমে ল্যাবে ডেভেলপারদের একটি বিদ্যমান AI টেমপ্লেট নিয়ে Azure Developer CLI ব্যবহার করে ডেপ্লয় করার প্রক্রিয়ার দিকনির্দেশনা দেওয়া হয়েছে (AZD)। Microsoft Foundry পরিষেবা ব্যবহার করে প্রোডাকশন AI ডেপ্লয়মেন্টের অপরিহার্য প্যাটার্নগুলো শিখবেন।

> **রিলিজ পর্যালোচনা (2026-11-04):** AZD কমান্ডের নির্দেশনা এবং নমুনা কনফিগারেশনের নামগুলো যাচাই করা হয়েছে `azd` `1.37.2` রিলিজ এবং সংযুক্ত নমুনার বর্তমান কনফিগারেশনের সঙ্গে মিলিয়ে। এটি ডকুমেন্টেশন পর্যালোচনা, লাইভ ডেপ্লয়মেন্ট যাচাই নয়। RAG ল্যাবে agent extension প্রয়োজন নেই; agent মূল্যায়নের জন্য পৃথক `azure.ai.evaluations` এক্সটেনশন এবং [বর্তমান মূল্যায়ন কর্মপ্রবাহ](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks)ব্যবহার করুন, পুরোনো agent মূল্যায়ন কমান্ড নয়।

**সময়কাল:** ২-৩ ঘণ্টা  
**স্তর:** মধ্যবর্তী  
**পূর্বশর্ত:** Azure সম্পর্কে প্রাথমিক জ্ঞান, AI-এর সঙ্গে পরিচিতি/ML ধারণা

## 🎓 শেখার লক্ষ্য

এই ওয়ার্কশপ শেষে আপনি যা করতে পারবেন:
- ✅ বিদ্যমান AI AZD টেমপ্লেট ঘুরে দেখা এবং নিজের অ্যাপ্লিকেশন রূপান্তরের পরিকল্পনা করা
- ✅ AZD দিয়ে Microsoft Foundry পরিষেবা কনফিগার করা
- ✅ AI পরিষেবার জন্য নিরাপদ ক্রেডেনশিয়াল ব্যবস্থাপনা প্রয়োগ করা
- ✅ মনিটরিংসহ একটি AI রেফারেন্স অ্যাপ্লিকেশন ডেপ্লয় করা
- ✅ AI ডেপ্লয়মেন্টের সাধারণ সমস্যার সমাধান করা

## পূর্বশর্ত

### প্রয়োজনীয় টুল
- [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd) ইনস্টল করা
- [Azure CLI](https://docs.microsoft.com/cli/azure/install-azure-cli) ইনস্টল করা
- [Git](https://git-scm.com/) ইনস্টল করা
- কোড এডিটর (VS Code সুপারিশ করা হয়)

এই কমান্ড ব্লকগুলোতে Bash সিনট্যাক্স ব্যবহার করা হয়েছে (যার মধ্যে রয়েছে লাইনের ধারাবাহিকতা চিহ্ন এবং `grep`)। Windows-এ Git Bash/WSL ব্যবহার করুন অথবা PowerShell-এ রূপান্তর করুন। এছাড়াও [নমুনার স্থানীয় পরিবেশ সেটআপ](https://github.com/Azure-Samples/azure-search-openai-demo#local-environment).

### Azure রিসোর্স
- রিসোর্স তৈরি এবং ভূমিকা নির্ধারণের অনুমতিসহ Azure সাবস্ক্রিপশন (শুধু Contributor ভূমিকা দিয়ে RBAC অ্যাসাইনমেন্ট তৈরি করা যায় না; অনুমোদিত ভূমিকা-প্রশাসক ব্যবহার করুন অথবা নমুনায় নথিভুক্ত সমতুল্য পদ্ধতি অনুসরণ করুন)
- Microsoft Foundry Models পরিষেবায় অ্যাক্সেস (অথবা অ্যাক্সেসের জন্য অনুরোধ করার সক্ষমতা)
- রিসোর্স গ্রুপ তৈরির অনুমতি

### পূর্বশর্ত জ্ঞান
- Azure পরিষেবা সম্পর্কে প্রাথমিক ধারণা
- কমান্ড-লাইন ইন্টারফেসের সঙ্গে পরিচিতি
- AI-এর প্রাথমিক/ML ধারণা (API, মডেল, প্রম্পট)

## ল্যাব সেটআপ

### ধাপ ১: পরিবেশ প্রস্তুত করা

1. **টুল ইনস্টলেশন যাচাই করুন:**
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

একাধিক টেন্যান্টে কাজ করলে বা আপনার সাবস্ক্রিপশন স্বয়ংক্রিয়ভাবে শনাক্ত না হলে, আবার চেষ্টা করুন `azd auth login --tenant-id <tenant-id>`.

2. **ওয়ার্কশপ রিপোজিটরি ক্লোন করুন:**
```bash
git clone https://github.com/Azure-Samples/azure-search-openai-demo
cd azure-search-openai-demo
```

## মডিউল ১: AI অ্যাপ্লিকেশনের জন্য AZD কাঠামো বোঝা

### AI AZD টেমপ্লেটের গঠন

AI-প্রস্তুত AZD টেমপ্লেটের মূল ফাইলগুলো দেখুন:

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

চেক-আউট করা নমুনা পরিবর্তিত হতে পারে; `.azure/` পরিবেশ ইনিশিয়ালাইজ করার পরে এটি দেখা যায়, নতুন ক্লোনে যে থাকবেই তা নয়। এই পরিকল্পিত বিন্যাসের সঙ্গে মেলাতে অনুপস্থিত ডিরেক্টরি তৈরি না করে, চেক-আউট করা প্রকৃত ফাইলগুলো পরিদর্শন করুন।

### **ল্যাব অনুশীলন ১.১: কনফিগারেশন ঘুরে দেখা**

1. **azure.yaml ফাইলটি পরীক্ষা করুন:**
```bash
cat azure.yaml
```

**যা খুঁজে দেখবেন:**
- AI উপাদানগুলোর জন্য পরিষেবা সংজ্ঞা
- পরিবেশ ভেরিয়েবল ম্যাপিং
- হোস্ট কনফিগারেশন

2. **মূল main.bicep ইনফ্রাস্ট্রাকচার পর্যালোচনা করুন:**
```bash
cat infra/main.bicep
```

**যে প্রধান AI প্যাটার্নগুলো শনাক্ত করবেন:**
- Microsoft Foundry Models পরিষেবা প্রভিশনিং
- Azure AI Search ইন্টিগ্রেশন
- নিরাপদ কী ব্যবস্থাপনা
- নেটওয়ার্ক নিরাপত্তা কনফিগারেশন

### **আলোচনার বিষয়:** এই প্যাটার্নগুলো কেন AI-এর জন্য গুরুত্বপূর্ণ

- **পরিষেবা নির্ভরতা**: AI অ্যাপের জন্য প্রায়ই একাধিক সমন্বিত পরিষেবা প্রয়োজন হয়
- **নিরাপত্তা**: API কী এবং এন্ডপয়েন্ট নিরাপদে ব্যবস্থাপনা করতে হয়
- **স্কেলযোগ্যতা**: AI ওয়ার্কলোডের স্কেলিংয়ের বিশেষ প্রয়োজন রয়েছে
- **খরচ ব্যবস্থাপনা**: সঠিকভাবে কনফিগার না করলে AI পরিষেবার খরচ বেশি হতে পারে

## মডিউল ২: আপনার প্রথম AI অ্যাপ্লিকেশন ডেপ্লয় করুন

### ধাপ ২.১: পরিবেশ ইনিশিয়ালাইজ করুন

1. **একটি নতুন AZD পরিবেশ তৈরি করুন:**
```bash
azd env new myai-workshop
```

2. **প্রয়োজনীয় প্যারামিটার সেট করুন:**
```bash
# Set your preferred Azure region
azd env set AZURE_LOCATION eastus

# Optional: select a chat model supported by your region and quota
azd env set AZURE_OPENAI_CHATGPT_MODEL gpt-4.1-mini
```

### ধাপ ২.২: ইনফ্রাস্ট্রাকচার এবং অ্যাপ্লিকেশন ডেপ্লয় করুন

1. **AZD দিয়ে ডেপ্লয় করুন:**
```bash
azd up
```

**চলাকালে কী ঘটে `azd up`:**
- ✅ Microsoft Foundry Models পরিষেবা প্রভিশন করে
- ✅ Azure AI Search পরিষেবা তৈরি করে
- ✅ ব্যাকএন্ড এবং সঙ্গে থাকা ফ্রন্টএন্ডের জন্য Azure Container Apps সেট আপ করে (বর্তমান নমুনার ডিফল্ট)
- ✅ নেটওয়ার্কিং এবং নিরাপত্তা কনফিগার করে
- ✅ অ্যাপ্লিকেশন কোড ডেপ্লয় করে
- ✅ মনিটরিং এবং লগিং সেট আপ করে

2. **ডেপ্লয়মেন্টের অগ্রগতি পর্যবেক্ষণ করুন** এবং তৈরি হওয়া রিসোর্সগুলো নোট করুন।

### ধাপ ২.৩: আপনার ডেপ্লয়মেন্ট যাচাই করুন

1. **ডেপ্লয় করা রিসোর্সগুলো পরীক্ষা করুন:**
```bash
azd show
```

2. **ডেপ্লয় করা অ্যাপ্লিকেশন খুলুন:**
```bash
azd show
```

দেখানো ওয়েব এন্ডপয়েন্টটি খুলুন `azd show` আউটপুটে।

3. **AI কার্যকারিতা পরীক্ষা করুন:**
   - ওয়েব অ্যাপ্লিকেশনে যান
   - নমুনা প্রশ্ন চেষ্টা করুন
   - AI উত্তরগুলো কাজ করছে কিনা যাচাই করুন

### **ল্যাব অনুশীলন ২.১: সমস্যা সমাধানের অনুশীলন**

**পরিস্থিতি**: আপনার ডেপ্লয়মেন্ট সফল হয়েছে, কিন্তু AI সাড়া দিচ্ছে না।

**যে সাধারণ সমস্যাগুলো পরীক্ষা করবেন:**
1. **প্রমাণীকরণ**: ম্যানেজড আইডেন্টিটি এবং ভূমিকা নির্ধারণ যাচাই করুন; আপনি ইচ্ছাকৃতভাবে কী-ভিত্তিক প্রমাণীকরণ চালু করলেই শুধু API কী পরীক্ষা করুন
2. **মডেলের উপলভ্যতা**: আপনার অঞ্চলে মডেলটি সমর্থিত কিনা দেখুন
3. **নেটওয়ার্ক সংযোগ**: পরিষেবাগুলো একে অপরের সঙ্গে যোগাযোগ করতে পারে কিনা নিশ্চিত করুন
4. **RBAC অনুমতি**: অ্যাপটি OpenAI অ্যাক্সেস করতে পারে কিনা যাচাই করুন

**ডিবাগিং কমান্ড:**
```bash
# Check environment variables
azd env get-values

# Open the selected environment's logging view
azd monitor --logs

# Check OpenAI deployment status
az cognitiveservices account deployment list --name YOUR_OPENAI_NAME --resource-group YOUR_RG
```

## মডিউল ৩: আপনার প্রয়োজন অনুযায়ী AI অ্যাপ্লিকেশন কাস্টমাইজ করা

### ধাপ ৩.১: AI কনফিগারেশন পরিবর্তন করুন

1. **OpenAI মডেল আপডেট করুন:**
```bash
# Change to a different model (if available in your region)
azd env set AZURE_OPENAI_CHATGPT_MODEL gpt-4.1

# Apply the model infrastructure change, then deploy the application
azd up
```

2. **অতিরিক্ত AI পরিষেবা যোগ করুন:**

সম্পাদনা করুন `infra/main.bicep` Document Intelligence যোগ করতে:

নিচের অংশটি উদাহরণস্বরূপ দেওয়া হয়েছে, এটি সম্পূর্ণ টেমপ্লেট নয়। নমুনাটিতে ইতিমধ্যেই ডকুমেন্ট-প্রসেসিং পরিষেবা প্রভিশন করা থাকতে পারে: পুনরাবৃত্ত রিসোর্স যোগ করার আগে এর বর্তমান ইনফ্রাস্ট্রাকচার পরীক্ষা করুন। নিজস্ব সংযোজনের জন্য আউটপুট, আইডেন্টিটি এবং অ্যাপ্লিকেশন কনফিগারেশন সংযুক্ত করতে হবে।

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

### ধাপ ৩.২: পরিবেশভিত্তিক কনফিগারেশন

**সর্বোত্তম অনুশীলন**: ডেভেলপমেন্ট এবং প্রোডাকশনের জন্য আলাদা কনফিগারেশন।

1. **একটি প্রোডাকশন পরিবেশ তৈরি করুন:**
```bash
azd env new myai-production
```

2. **প্রোডাকশন-নির্দিষ্ট প্যারামিটার সেট করুন:**
```bash
# Use the sample's actual Search SKU parameter
azd env set AZURE_SEARCH_SERVICE_SKU standard

# Enable private endpoints using the sample's parameter
azd env set AZURE_USE_PRIVATE_ENDPOINT true
```

এই নামগুলো নেওয়া হয়েছে নমুনার [main.parameters.json](https://github.com/Azure-Samples/azure-search-openai-demo/blob/main/infra/main.parameters.json). `azd env set` কোনো মান সংরক্ষণ করলেই একটি নির্বিচার ভেরিয়েবল কার্যকর হয় না: টেমপ্লেটকে সেটি ব্যবহার করতে হবে। নমুনাটির পর্যালোচনা করুন [নেটওয়ার্ক বিচ্ছিন্নকরণ নির্দেশিকা](https://github.com/Azure-Samples/azure-search-openai-demo/blob/main/docs/deploy_private.md) সর্বজনীন অ্যাক্সেস নিষ্ক্রিয় করার আগে, এবং অবকাঠামোগত পরিবর্তন প্রয়োগ করতে ব্যবহার করুন `azd up` OpenAI SKU `S0` একা মডেলের থ্রুপুট নির্ধারণ করে না; মডেল ডেপ্লয়মেন্টের ধরন এবং সক্ষমতাও গুরুত্বপূর্ণ।

### **ল্যাব অনুশীলন ৩.১: খরচ অপ্টিমাইজেশন**

**চ্যালেঞ্জ**: সাশ্রয়ী ডেভেলপমেন্টের জন্য টেমপ্লেট কনফিগার করুন।

**কাজ:**
1. অস্থায়ী ওয়ার্কশপ পরিবেশটি নির্বাচন করুন: `azd env select myai-workshop`.
2. বর্তমান Search SKU এবং মডেল সক্ষমতার তথ্য নথিভুক্ত করুন `infra/main.parameters.json` এবং নির্বাচিত পরিবেশ থেকে।
3. মডেলের বিষয়টি নিশ্চিত করার পর নিচের সমর্থিত ইনপুটগুলো ব্যবহার করুন/অঞ্চলের কোটা:
   ```bash
   azd env set AZURE_SEARCH_SERVICE_SKU basic
   azd env set AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY 10
   azd up
   ```
৪. পোর্টালে Search SKU এবং ডেপ্লয়মেন্ট সক্ষমতা যাচাই করুন, তারপর মূল্য নির্ধারণ ক্যালকুলেটর দিয়ে পার্থক্য অনুমান করুন। বিলিংয়ের তথ্য তাৎক্ষণিকভাবে আপডেট হবে বলে আশা করবেন না।

**সাফল্যের মানদণ্ড:** Search-এ Basic ব্যবহৃত হচ্ছে, chat ডেপ্লয়মেন্টে অনুরোধ করা সমর্থিত সক্ষমতা রয়েছে এবং অ্যাপটি এখনও একটি নমুনা প্রশ্নের উত্তর দেয়। সক্ষমতা `10` হল রেট-লিমিট বরাদ্দ, টোকেনের মূল্যে ছাড় নয়। Search স্তর পরিবর্তন সীমাবদ্ধ হতে পারে বা রিসোর্স পুনরায় তৈরি করার প্রয়োজন হতে পারে; প্রোডাকশন রিসোর্সে পরীক্ষা-নিরীক্ষা করবেন না। F0 নির্দিষ্ট পরিষেবার জন্য এবং এটি Azure OpenAI মডেল SKU নয়।

## মডিউল ৪: নিরাপত্তা এবং প্রোডাকশনের সর্বোত্তম অনুশীলন

### ধাপ ৪.১: নিরাপদ ক্রেডেনশিয়াল ব্যবস্থাপনা

**বর্তমান চ্যালেঞ্জ**: অনেক AI অ্যাপে API কী কোডে হার্ডকোড করা থাকে বা অনিরাপদ স্টোরেজ ব্যবহার করা হয়।

**AZD সমাধান**: Managed Identity + Key Vault ইন্টিগ্রেশন।

1. **আপনার টেমপ্লেটের নিরাপত্তা কনফিগারেশন পর্যালোচনা করুন:**
```bash
# Look for Key Vault and Managed Identity configuration
grep -r "keyVault\|managedIdentity" infra/
```

2. **Managed Identity কাজ করছে কিনা যাচাই করুন:**
```bash
# For the sample's default Container Apps host
az containerapp identity show --name YOUR_CONTAINER_APP_NAME --resource-group YOUR_RG
```

### ধাপ ৪.২: নেটওয়ার্ক নিরাপত্তা

1. **প্রাইভেট এন্ডপয়েন্ট চালু করুন** নমুনার সমর্থিত নেটওয়ার্ক কনফিগারেশন ব্যবহার করে (আগে থেকে কনফিগার করা না থাকলে).

আপনার নিজের টেমপ্লেটের জন্য, এই উদাহরণ অংশে OpenAI এন্ডপয়েন্ট সংযোগ দেখানো হয়েছে। এর জন্য VNet, প্রাইভেট DNS কনফিগারেশন এবং অ্যাপ্লিকেশন সংযোগও প্রয়োজন; নমুনায় ইতিমধ্যেই প্রাইভেট-এন্ডপয়েন্ট মডিউল রয়েছে, তাই এটি অপরিবর্তিত অবস্থায় সেখানে পেস্ট করবেন না:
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

### ধাপ ৪.৩: মনিটরিং এবং পর্যবেক্ষণযোগ্যতা

1. **Application Insights কনফিগার করুন:**
```bash
# Application Insights should be automatically configured
# Check the configuration:
az monitor app-insights component show --app YOUR_APP_INSIGHTS_NAME --resource-group YOUR_RG
```

2. **নমুনার Application Insights ইন্টিগ্রেশন চালু করুন:**
```bash
azd env set AZURE_USE_APPLICATION_INSIGHTS true
azd up
azd monitor --overview
```

নমুনার ইন্সট্রুমেন্টেশন টেলিমেট্রি পাঠায়; একটি নির্বিচার `OPENAI_MONITOR_ENABLED` সেটিং AI মেট্রিক চালু করে না। মডেল কল, লেটেন্সি, ব্যর্থতা এবং টোকেন ব্যবহারের জন্য ট্রেস পর্যালোচনা করুন এবং সংবেদনশীল প্রম্পট বা উত্তর রেকর্ড করা এড়িয়ে চলুন।

### **ল্যাব অনুশীলন ৪.১: নিরাপত্তা নিরীক্ষা**

**কাজ**: নিরাপত্তার সর্বোত্তম অনুশীলনের জন্য আপনার ডেপ্লয়মেন্ট পর্যালোচনা করুন।

**যাচাইতালিকা:**
- [ ] কোড বা কনফিগারেশনে হার্ডকোড করা কোনো গোপন তথ্য নেই
- [ ] পরিষেবা-থেকে-পরিষেবা প্রমাণীকরণে Managed Identity ব্যবহৃত হয়েছে
- [ ] Key Vault-এ সংবেদনশীল কনফিগারেশন সংরক্ষিত
- [ ] নেটওয়ার্ক অ্যাক্সেস যথাযথভাবে সীমাবদ্ধ
- [ ] মনিটরিং এবং লগিং চালু

## মডিউল ৫: নিজের AI অ্যাপ্লিকেশন রূপান্তর করা

### ধাপ ৫.১: মূল্যায়ন ওয়ার্কশিট

**আপনার অ্যাপ রূপান্তর করার আগে**, এই প্রশ্নগুলোর উত্তর দিন:

1. **অ্যাপ্লিকেশনের আর্কিটেকচার:**
   - আপনার অ্যাপ কোন AI পরিষেবা ব্যবহার করে?
   - এর কী কী কম্পিউট রিসোর্স দরকার?
   - এর কি ডেটাবেস প্রয়োজন?
   - পরিষেবাগুলোর মধ্যে কী কী নির্ভরতা আছে?

2. **নিরাপত্তার প্রয়োজনীয়তা:**
   - আপনার অ্যাপ কী সংবেদনশীল ডেটা ব্যবহার করে?
   - আপনার কী কী কমপ্লায়েন্সের প্রয়োজনীয়তা আছে?
   - আপনার কি প্রাইভেট নেটওয়ার্কিং দরকার?

3. **স্কেলিংয়ের প্রয়োজনীয়তা:**
   - আপনার প্রত্যাশিত লোড কত?
   - আপনার কি অটো-স্কেলিং দরকার?
   - অঞ্চল-সংক্রান্ত কোনো প্রয়োজনীয়তা আছে?

### ধাপ ৫.২: আপনার AZD টেমপ্লেট তৈরি করুন

**আপনার অ্যাপ রূপান্তর করতে এই প্যাটার্ন অনুসরণ করুন:**

**শুধু কাঠামো:** এই অংশে API/ওয়েব অ্যাপ্লিকেশনের সোর্স, হোস্ট ইনফ্রাস্ট্রাকচার, মডেল ডেপ্লয়মেন্ট, আইডেন্টিটি/RBAC বা সম্পূর্ণ `main.parameters.json`নেই। resource-group-স্কোপের Bicep-এ মডিউল কম্পোজিশন দেখানো হয়েছে; সাধারণ AZD subscription-স্কোপের এন্ট্রি পয়েন্টে রিসোর্স গ্রুপ তৈরি করে সেই স্কোপে এটি কল করতে হয়। শুধু এই অংশগুলো কপি করলেই `azd up` একটি সম্পূর্ণ অ্যাপ ডেপ্লয় হবে—এমনটি আশা করবেন না। চালানোর উপযোগী প্রাথমিক সংস্করণের জন্য মডিউল ১-এর RAG টেমপ্লেট ব্যবহার করতে থাকুন।

1. **মৌলিক কাঠামো তৈরি করুন:**
```bash
mkdir my-ai-app-azd
cd my-ai-app-azd

# Initialize AZD template
azd init --template minimal .
```

2. **azure.yaml তৈরি করুন:**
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

3. **ইনফ্রাস্ট্রাকচার টেমপ্লেট তৈরি করুন:**

**infra/main.bicep** - মূল টেমপ্লেট:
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

**infra/modules/openai.bicep** - OpenAI মডিউল:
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

### **ল্যাব অনুশীলন ৫.১: টেমপ্লেট তৈরির চ্যালেঞ্জ**

**চ্যালেঞ্জ**: ডকুমেন্ট প্রসেসিং AI অ্যাপের জন্য একটি AZD টেমপ্লেট তৈরি করুন।

**প্রয়োজনীয়তা:**
- কনটেন্ট বিশ্লেষণের জন্য Microsoft Foundry Models
- OCR-এর জন্য Document Intelligence
- ডকুমেন্ট আপলোডের জন্য Storage Account
- প্রসেসিং লজিকের জন্য Function App
- ইউজার ইন্টারফেসের জন্য ওয়েব অ্যাপ

**অতিরিক্ত নম্বর:**
- যথাযথ ত্রুটি সামলানোর ব্যবস্থা যোগ করুন
- খরচের অনুমান অন্তর্ভুক্ত করুন
- মনিটরিং ড্যাশবোর্ড সেট আপ করুন

## মডিউল ৬: সাধারণ সমস্যার সমাধান

### সাধারণ ডেপ্লয়মেন্ট সমস্যা

#### সমস্যা ১: OpenAI পরিষেবার কোটা অতিক্রম করেছে
**লক্ষণ:** কোটা ত্রুটির কারণে ডেপ্লয়মেন্ট ব্যর্থ হয়
**সমাধান:**
```bash
# Check current quotas
az cognitiveservices usage list --location eastus

# Request quota increase, OR try a new disposable environment in another region.
# Azure resources cannot be relocated merely by changing AZURE_LOCATION.
azd env new myai-quota-test
azd env set AZURE_LOCATION westus2
azd up
```

#### সমস্যা ২: অঞ্চলে মডেল উপলভ্য নয়
**লক্ষণ:** AI উত্তর ব্যর্থ হয় অথবা মডেল ডেপ্লয়মেন্টে ত্রুটি দেখা দেয়
**সমাধান:**
```bash
# Check model availability by region
az cognitiveservices model list --location eastus

# Update to available model
azd env set AZURE_OPENAI_CHATGPT_MODEL gpt-4.1-mini
azd up
```

#### সমস্যা ৩: অনুমতি-সংক্রান্ত সমস্যা
**লক্ষণ:** AI পরিষেবায় কল করার সময় 403 Forbidden ত্রুটি
**সমাধান:**
```bash
# Check role assignments
az role assignment list --scope /subscriptions/YOUR_SUB/resourceGroups/YOUR_RG

# Add missing roles
az role assignment create \
  --assignee YOUR_PRINCIPAL_ID \
  --role "Cognitive Services OpenAI User" \
  --scope /subscriptions/YOUR_SUB/resourceGroups/YOUR_RG
```

### পারফরম্যান্স সমস্যা

#### সমস্যা ৪: AI-এর উত্তর ধীর
**অনুসন্ধানের ধাপ:**
1. পারফরম্যান্স মেট্রিকের জন্য Application Insights পরীক্ষা করুন
2. Azure পোর্টালে OpenAI পরিষেবার মেট্রিক পর্যালোচনা করুন
3. নেটওয়ার্ক সংযোগ এবং লেটেন্সি যাচাই করুন

**সমাধান:**
- সাধারণ প্রশ্নের জন্য ক্যাশিং প্রয়োগ করুন
- আপনার ব্যবহারের ক্ষেত্রে উপযুক্ত OpenAI মডেল ব্যবহার করুন
- মডেল RPM যাচাই করার পরই অ্যাপ্লিকেশন রিপ্লিকা স্কেল করুন/TPM সীমা; Azure OpenAI ডেপ্লয়মেন্টে সাধারণ ডেটাবেসের মতো "read replica" সেটিং নেই

### **ল্যাব অনুশীলন ৬.১: ডিবাগিং চ্যালেঞ্জ**

**পরিস্থিতি**: আপনার ডেপ্লয়মেন্ট সফল হয়েছে, কিন্তু অ্যাপ্লিকেশন 500 ত্রুটি ফেরত দিচ্ছে।

**ডিবাগিংয়ের কাজ:**
1. অ্যাপ্লিকেশন লগ পরীক্ষা করুন
2. পরিষেবা সংযোগ যাচাই করুন
3. প্রমাণীকরণ পরীক্ষা করুন
4. কনফিগারেশন পর্যালোচনা করুন

**ব্যবহারের জন্য টুল:**
- `azd show` ডিপ্লয়মেন্টের সারসংক্ষেপের জন্য
- বিস্তারিত পরিষেবা লগের জন্য Azure পোর্টাল
- অ্যাপ্লিকেশন টেলিমেট্রির জন্য Application Insights

## মডিউল ৭: পর্যবেক্ষণ ও অপ্টিমাইজেশন

### ধাপ ৭.১: ব্যাপক পর্যবেক্ষণ সেট আপ করুন

1. **কাস্টম ড্যাশবোর্ড তৈরি করুন:**

Azure পোর্টালে যান এবং নিচের বিষয়গুলো নিয়ে একটি ড্যাশবোর্ড তৈরি করুন:
- OpenAI অনুরোধের সংখ্যা ও বিলম্ব
- অ্যাপ্লিকেশনের ত্রুটির হার
- রিসোর্সের ব্যবহার
- খরচের হিসাব রাখা

2. **সতর্কতা সেট আপ করুন:**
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

যাচাই করুন যে কম্পোনেন্টটি অনুরোধের টেলিমেট্রি পাঠাচ্ছে, এবং বিজ্ঞপ্তির প্রয়োজন হলে একটি অ্যাকশন গ্রুপ যোগ করুন। মেট্রিকটি গণনা নির্দেশ করে, ব্যর্থতার শতকরা হার নয়; হারের ওপর সতর্কতার জন্য উপযুক্ত কোয়েরি ও হর প্রয়োজন।

### ধাপ ৭.২: খরচ অপ্টিমাইজেশন

1. **বর্তমান খরচ বিশ্লেষণ করুন:**
```bash
# Set a recent reporting window supported by your billing account.
az consumption usage list --start-date YYYY-MM-DD --end-date YYYY-MM-DD
```

তারিখের স্থানধারকগুলো বদলে দিন। কনজাম্পশন API-এর সমর্থন বিলিং চুক্তি অনুযায়ী ভিন্ন হতে পারে; ব্যবহারের বিবরণ না পাওয়া গেলে পোর্টালের Cost Management ব্যবহার করুন। খরচের তথ্য দেরিতে আসে, এটি রিয়েল-টাইম পরীক্ষার নির্ভরযোগ্য মানদণ্ড নয়।

2. **খরচ নিয়ন্ত্রণ প্রয়োগ করুন:**
- বাজেট সতর্কতা সেট আপ করুন
- অটোস্কেলিং নীতি ব্যবহার করুন
- অনুরোধ ক্যাশিং প্রয়োগ করুন
- OpenAI-এর টোকেন ব্যবহার পর্যবেক্ষণ করুন

### **ল্যাব অনুশীলন ৭.১: পারফরম্যান্স অপ্টিমাইজেশন**

**কাজ**: পারফরম্যান্স ও খরচ—উভয় দিক থেকেই আপনার AI অ্যাপ্লিকেশন অপ্টিমাইজ করুন।

**যেসব মেট্রিক উন্নত করতে হবে:**
- গড় প্রতিক্রিয়ার সময় ২০% কমান
- মাসিক খরচ ১৫% কমান
- ৯৯.৯% প্রাপ্যতার SLO এবং পরিমাপের সময়সীমা নির্ধারণ করুন (একটি সংক্ষিপ্ত ল্যাবে মাসিক আপটাইম প্রমাণ করা যায় না)

**চেষ্টা করে দেখার কৌশল:**
- প্রতিক্রিয়া ক্যাশিং প্রয়োগ করুন
- টোকেন দক্ষতার জন্য প্রম্পট অপ্টিমাইজ করুন
- উপযুক্ত কম্পিউট SKU ব্যবহার করুন
- যথাযথ অটোস্কেলিং সেট আপ করুন

## চূড়ান্ত চ্যালেঞ্জ: শুরু থেকে শেষ পর্যন্ত বাস্তবায়ন

### চ্যালেঞ্জের পরিস্থিতি

এটি একটি **ঐচ্ছিক আর্কিটেকচার/নকশার চ্যালেঞ্জ**, এটি দেওয়া কোনো চালানোর উপযোগী অনুশীলন বা প্রোডাকশন সার্টিফিকেশন নয়। AI-চালিত একটি গ্রাহকসেবা চ্যাটবটের প্রস্তাব দিন এবং কোন প্রয়োজনীয়তাগুলোর জন্য আরও বাস্তবায়ন ও প্রমাণ দরকার, তা নথিভুক্ত করুন:

**কার্যকরী প্রয়োজনীয়তা:**
- গ্রাহকদের সঙ্গে যোগাযোগের জন্য ওয়েব ইন্টারফেস
- উত্তর দেওয়ার জন্য Microsoft Foundry Models-এর সঙ্গে সংযোগ
- Azure AI Search ব্যবহার করে নথি অনুসন্ধানের সুবিধা
- বিদ্যমান গ্রাহক ডেটাবেসের সঙ্গে সংযোগ
- বহু-ভাষা সমর্থন

**অকার্যকরী প্রয়োজনীয়তা:**
- একসঙ্গে ১০০০ জন ব্যবহারকারীকে সামলানো
- ৯৯.৯% আপটাইম SLA
- SOC 2 সম্মতি
- এর কম খরচ $500/মাস
- একাধিক পরিবেশে ডিপ্লয় করুন (ডেভ, স্টেজিং, প্রোড)

এগুলো কাল্পনিক স্টেকহোল্ডার-নির্ধারিত সীমাবদ্ধতা; এগুলো একসঙ্গে পূরণ হবে, এমন নিশ্চয়তা নেই। খরচের প্রাক্কলনের আগে অনুরোধের হার, প্রম্পট/ও আউটপুটের আকার এবং সেশনের সময়কাল নির্ধারণ করুন; একসঙ্গে ১,০০০ জন ব্যবহারকারী থাকা থেকে কাজের চাপের ধরন বোঝা যায় না, বা প্রমাণ হয় না যে $৫০০-এর বাজেটটি বাস্তবসম্মত। SOC 2 হলো প্রতিষ্ঠানের নিরীক্ষার ফল, AZD টেমপ্লেট দিয়ে চালু করা যায় এমন কোনো সুইচ নয়। প্রমাণের ভিত্তিতে আপসগুলো শনাক্ত করুন এবং অসম্ভব সীমাবদ্ধতা প্রত্যাখ্যান করুন।

### বাস্তবায়নের ধাপ

1. **আর্কিটেকচার নকশা করুন**
2. **AZD টেমপ্লেট তৈরি করুন**
3. **নিরাপত্তাব্যবস্থা প্রয়োগ করুন**
4. **পর্যবেক্ষণ ও সতর্কতা সেট আপ করুন**
5. **ডিপ্লয়মেন্ট পাইপলাইন তৈরি করুন**
6. **সমাধানটি নথিভুক্ত করুন**

### মূল্যায়নের মানদণ্ড

- ✅ **কার্যকারিতা**: বাস্তবায়িত সক্ষমতাগুলো কি প্রদর্শিত হয়েছে এবং বাকি ঘাটতিগুলো কি স্পষ্টভাবে উল্লেখ করা হয়েছে?
- ✅ **নিরাপত্তা**: সেরা অনুশীলনগুলো কি বাস্তবায়িত হয়েছে?
- ✅ **স্কেলযোগ্যতা**: এটি কি কাজের চাপ সামলাতে পারে?
- ✅ **রক্ষণাবেক্ষণযোগ্যতা**: কোড ও পরিকাঠামো কি সুসংগঠিত?
- ✅ **খরচ**: এটি কি বাজেটের মধ্যে থাকে?

## অতিরিক্ত রিসোর্স

### Microsoft-এর ডকুমেন্টেশন
- [Azure Developer CLI ডকুমেন্টেশন](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Microsoft Foundry Models পরিষেবার ডকুমেন্টেশন](https://learn.microsoft.com/azure/cognitive-services/openai/)
- [Microsoft Foundry ডকুমেন্টেশন](https://learn.microsoft.com/azure/ai-studio/)

### নমুনা টেমপ্লেট
- [Microsoft Foundry Models চ্যাট অ্যাপ](https://github.com/Azure-Samples/azure-search-openai-demo)
- [OpenAI চ্যাট অ্যাপের দ্রুত সূচনা](https://github.com/Azure-Samples/openai-chat-app-quickstart)
- [Contoso Chat](https://github.com/Azure-Samples/contoso-chat)

### কমিউনিটির রিসোর্স
- [Microsoft Foundry Discord](https://discord.gg/microsoft-azure)
- [Azure Developer CLI GitHub](https://github.com/Azure/azure-dev)
- [চমৎকার AZD টেমপ্লেট](https://azure.github.io/awesome-azd/)

## 🎓 সমাপ্তির যাচাই

অভিনন্দন! আপনি AI Workshop Lab সম্পন্ন করেছেন। এখন আপনার যা করতে পারার কথা:

- ✅ বিদ্যমান AI অ্যাপ্লিকেশনকে AZD টেমপ্লেটে কীভাবে মানিয়ে নিতে হয় তা ব্যাখ্যা করা
- ✅ একটি AI রেফারেন্স অ্যাপ্লিকেশন ডিপ্লয় ও পরীক্ষা করা
- ✅ AI ওয়ার্কলোডের জন্য নিরাপত্তার সেরা অনুশীলনগুলো বাস্তবায়ন করা
- ✅ AI অ্যাপ্লিকেশনের পারফরম্যান্স পর্যবেক্ষণ ও অপ্টিমাইজ করা
- ✅ ডিপ্লয়মেন্টের সাধারণ সমস্যাগুলোর সমাধান করা

**পরিষ্কার করুন:** চালান `azd env list`এবং এই ল্যাবে তৈরি করা প্রতিটি অস্থায়ী পরিবেশ নির্বাচন করুন (`myai-workshop`এবং ডিপ্লয় করা থাকলে `myai-production`/`myai-quota-test`)চালান `azd down` প্রতিটিতে। মুছে ফেলার পরিকল্পনা পর্যালোচনা করুন; শুধু কোনো পরিবেশের স্থানীয় কনফিগারেশন মুছে ফেললে Azure রিসোর্স মুছে যায় না। এড়িয়ে চলুন `--purge` যদি না আপনি বোঝেন যে সফট-ডিলিট করা রিসোর্স স্থায়ীভাবে সরিয়ে ফেলা অপরিবর্তনীয়।

### পরবর্তী পদক্ষেপ
1. আপনার নিজস্ব AI প্রকল্পে এই পদ্ধতিগুলো প্রয়োগ করুন
2. কমিউনিটিতে টেমপ্লেট যোগ করে অবদান রাখুন
3. চলমান সহায়তার জন্য Microsoft Foundry Discord-এ যোগ দিন
4. মাল্টি-রিজিয়ন ডিপ্লয়মেন্টের মতো উন্নত বিষয় ঘেঁটে দেখুন

---

**কর্মশালা সম্পর্কে মতামত**: আপনার অভিজ্ঞতা জানিয়ে এই কর্মশালাটি উন্নত করতে আমাদের সাহায্য করুন [Microsoft Foundry Discord #Azure চ্যানেলে](https://discord.gg/microsoft-azure).

---

**অধ্যায় নেভিগেশন:**
- **📚 কোর্সের হোম**: [নতুনদের জন্য AZD](../../README.md)
- **📖 বর্তমান অধ্যায়**: অধ্যায় ২ - AI-প্রথম উন্নয়ন
- **⬅️ আগের**: [AI মডেল ডিপ্লয়মেন্ট](ai-model-deployment.md)
- **➡️ পরের**: [প্রোডাকশন AI-এর সেরা অনুশীলন](../chapter-08-production/production-ai-practices.md)
- **🚀 পরবর্তী অধ্যায়**: [অধ্যায় ৩: কনফিগারেশন](../chapter-03-configuration/configuration.md)

**সাহায্য দরকার??** AZD ও AI ডিপ্লয়মেন্ট সম্পর্কে সহায়তা ও আলোচনার জন্য আমাদের কমিউনিটিতে যোগ দিন।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->