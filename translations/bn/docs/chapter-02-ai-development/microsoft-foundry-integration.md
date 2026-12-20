# Microsoft Foundry-এর AZD ইন্টিগ্রেশন

**অধ্যায় নেভিগেশন:**
- **📚 কোর্সের হোম**: [নতুনদের জন্য AZD](../../README.md)
- **📖 বর্তমান অধ্যায়**: অধ্যায় ২ - AI-প্রথম উন্নয়ন
- **⬅️ আগের অধ্যায়**: [অধ্যায় ১: আপনার প্রথম প্রকল্প](../chapter-01-foundation/first-project.md)
- **➡️ পরবর্তী**: [AI এজেন্ট](agents.md)
- **🚀 পরবর্তী অধ্যায়**: [অধ্যায় ৩: কনফিগারেশন](../chapter-03-configuration/configuration.md)

## সংক্ষিপ্ত বিবরণ

এই নির্দেশিকায় Azure Developer CLI-এর সঙ্গে Microsoft Foundry পরিষেবাগুলো কীভাবে ইন্টিগ্রেট করতে হয় তা দেখানো হয়েছে (AZD) AI অ্যাপ্লিকেশন দ্রুত স্থাপন করার জন্য। Microsoft Foundry AI অ্যাপ্লিকেশন তৈরি, স্থাপন এবং পরিচালনার একটি পূর্ণাঙ্গ প্ল্যাটফর্ম দেয়, আর AZD অবকাঠামো ও স্থাপনার প্রক্রিয়া সহজ করে।

## Microsoft Foundry কী?

Microsoft Foundry হলো AI উন্নয়নের জন্য Microsoft-এর সমন্বিত প্ল্যাটফর্ম, যাতে রয়েছে:

- **মডেল ক্যাটালগ**: সর্বাধুনিক AI মডেল ব্যবহারের সুযোগ
- **Prompt Flow**: AI কর্মপ্রবাহের জন্য ভিজ্যুয়াল ডিজাইনার
- **Microsoft Foundry পোর্টাল**: AI অ্যাপ্লিকেশনের জন্য সমন্বিত উন্নয়ন পরিবেশ
- **স্থাপনার বিকল্প**: একাধিক হোস্টিং ও স্কেলিংয়ের বিকল্প
- **সুরক্ষা ও নিরাপত্তা**: অন্তর্নির্মিত দায়িত্বশীল AI বৈশিষ্ট্য

## AZD + Microsoft Foundry: একসঙ্গে আরও কার্যকর

| বৈশিষ্ট্য | Microsoft Foundry | AZD ইন্টিগ্রেশনের সুবিধা |
|---------|-----------------|------------------------|
| **মডেল স্থাপন** | পোর্টালে ম্যানুয়াল স্থাপন | স্বয়ংক্রিয়, পুনরাবৃত্তিযোগ্য স্থাপন |
| **অবকাঠামো** | প্রকল্প ও রিসোর্স কনফিগারেশন | শুরু করুন `azure.yaml`; প্রয়োজন হলে Bicep বা Terraform-এ বের করে নিন |
| **পরিবেশ ব্যবস্থাপনা** | একটি পরিবেশকে কেন্দ্র করে | একাধিক পরিবেশ (উন্নয়ন/স্টেজিং/প্রোড) |
| **CI/CD ইন্টিগ্রেশন** | স্থাপন ও মূল্যায়ন পরিষেবা | GitHub Actions বা Azure DevOps-এ কনফিগারেশন পুনর্ব্যবহার করুন |
| **খরচ ব্যবস্থাপনা** | মৌলিক পর্যবেক্ষণ | পরিবেশভিত্তিক খরচ অপ্টিমাইজেশন |

## পূর্বশর্ত

- যথাযথ অনুমতিসহ Azure সাবস্ক্রিপশন
- GA Foundry কর্মপ্রবাহের জন্য Azure Developer CLI 1.37.0 বা পরবর্তী সংস্করণ
- Microsoft Foundry Models পরিষেবাগুলো ব্যবহারের সুযোগ
- Microsoft Foundry সম্পর্কে প্রাথমিক ধারণা

> **Foundry GA আপডেট (2026-11-09):** টি `microsoft.foundry` এক্সটেনশন বান্ডেলের সংস্করণ 1.0-এ পৌঁছেছে এবং সাধারণভাবে উপলভ্য হয়েছে [৫ নভেম্বর, ২০২৬](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)। নিচের নির্দেশনাটি ওই ঘোষণা এবং সংযুক্ত Microsoft Learn কুইকস্টার্ট অনুসরণ করে। এটি নথিপত্রের পর্যালোচনা, সরাসরি স্থাপনার যাচাই নয়। ঐচ্ছিক প্রিভিউ বৈশিষ্ট্য এবং স্বতন্ত্রভাবে প্রকাশিত এক্সটেনশনগুলোর নিজস্ব প্রকাশনার অবস্থা অপরিবর্তিত থাকে।

**শেখার ফলাফল:** GA বান্ডেল ইনস্টল করা, কোনো এজেন্টের `azure.yaml`পর্যালোচনা করা, স্থানীয় ও স্থাপিত প্রতিক্রিয়ার তুলনা করা এবং মূল্যায়ন, CI/CD ও পরিষ্কার করার সীমাবদ্ধতাগুলো ব্যাখ্যা করা। ধাপে ধাপে এজেন্ট স্থাপনের জন্য দেখুন [হোস্টেড-এজেন্টের নির্দেশিকা](#hosted-agent-walkthrough-ga)নিচের রিসোর্সের অংশগুলোতে অন্যান্য ইন্টিগ্রেশন পদ্ধতি আলোচনা করা হয়েছে।

## মূল ইন্টিগ্রেশন পদ্ধতি

**উদাহরণগুলোর পরিধি:** নিচের Bicep-এ কেবল উদাহরণস্বরূপ রিসোর্সের অংশ রয়েছে, সম্পূর্ণ স্থাপনযোগ্য টেমপ্লেট নয়। মূল টেমপ্লেটে নাম, `location`উল্লেখ করা রিসোর্স, পরিচয়, আউটপুট এবং অ্যাপ্লিকেশন হোস্টিং সংজ্ঞায়িত থাকতে হবে। চালানোর উপযোগী সূচনা নমুনার জন্য সংযুক্ত নমুনাটি ব্যবহার করুন। Bash উদাহরণগুলোর জন্য আলাদাভাবে Azure CLI-তে প্রমাণীকরণ করতে হবে `azd auth login`.

### পদ্ধতি ১: Microsoft Foundry Models ইন্টিগ্রেশন

**ব্যবহারের ক্ষেত্র**: Microsoft Foundry-এ Azure OpenAI মডেল ব্যবহার করে চ্যাট অ্যাপ্লিকেশন স্থাপন করুন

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

**অবকাঠামো (main.bicep):**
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

কলারকে সংযুক্ত ম্যানেজড আইডেন্টিটি এবং `Cognitive Services OpenAI User` অ্যাকাউন্ট-পর্যায়ে অনুমতি দিতে হবে; কী নিষ্ক্রিয় করলেই অনুমতি দেওয়া হয় না। অঞ্চল/মডেল/SKU-এর প্রাপ্যতা ও কোটা স্থাপনের আগে যাচাই করুন।

### পদ্ধতি ২: AI Search + RAG ইন্টিগ্রেশন

**ব্যবহারের ক্ষেত্র**: পুনরুদ্ধার-সংযোজিত প্রজন্ম (RAG) অ্যাপ্লিকেশন স্থাপন করুন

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

এই ইন্টিগ্রেশনের জন্য কোনো `Microsoft.Search/searchServices/dataConnections` ARM রিসোর্স নেই। সমর্থিত Search ডেটা-প্লেন API-এর মাধ্যমে Search ইনডেক্স, ডেটা সোর্স, ইনডেক্সার/স্কিলসেট বা ভেক্টরাইজার কনফিগার করুন। Search যদি এমবেডিং মডেল কল করে, তবে সেটির ম্যানেজড আইডেন্টিটি সক্রিয় করুন, প্রাসঙ্গিক মডেল ভূমিকা দিন এবং এর এমবেডিং স্কিল/ভেক্টরাইজার কনফিগার করুন। দেখুন [সমন্বিত ভেক্টরাইজেশন](https://learn.microsoft.com/azure/search/vector-search-integrated-vectorization).

### পদ্ধতি ৩: Document Intelligence ইন্টিগ্রেশন

**ব্যবহারের ক্ষেত্র**: নথি প্রক্রিয়াকরণ ও বিশ্লেষণ কর্মপ্রবাহ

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

## 🔧 কনফিগারেশন পদ্ধতি

### পরিবেশ ভেরিয়েবল সেটআপ

নথিভুক্ত AZD সেটিংস, যেমন `AZURE_LOCATION`ছাড়া, এগুলো **কাস্টম টেমপ্লেটের ইনপুটের নাম**. টেমপ্লেট/প্যারামিটার ও হোস্ট-পরিবেশ ম্যাপিংয়ের মাধ্যমে সেগুলো ব্যবহার না করলে এগুলোর কোনো প্রভাব নেই। `azure-search-openai-demo`এর ক্ষেত্রে, এর প্রকৃত নাম ব্যবহার করুন, যেমন `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY` এবং `AZURE_SEARCH_SERVICE_SKU` এর পরিবর্তে। মডেল ক্যাপাসিটি অ্যাকাউন্ট SKU নয়।

**প্রোডাকশন কনফিগারেশন:**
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

**উন্নয়ন কনফিগারেশন:**
```bash
# Cost-optimized settings for development
azd env set AZURE_OPENAI_CAPACITY 10
azd env set AZURE_SEARCH_SKU "basic"
azd env set AZURE_DOCUMENT_INTELLIGENCE_SKU "F0"  # Free tier
```

### Key Vault দিয়ে নিরাপদ কনফিগারেশন

স্থানীয় কী প্রমাণীকরণ নিষ্ক্রিয় রেখে Entra ID ব্যবহার করাই ভালো। নিচের পদ্ধতিটি কেবল **পুরোনো কী-প্রমাণীকরণ বিকল্প** যেসব অ্যাপ্লিকেশনে কী প্রয়োজন তাদের জন্য: এর জন্য কী-প্রমাণীকরণ সক্রিয় থাকা অ্যাকাউন্ট, অ্যাপ্লিকেশন হোস্টে সংযুক্ত পরিচয় এবং কার্যকর Key Vault অ্যাক্সেস দরকার/নেটওয়ার্কিং। কী পুনরুদ্ধারকে `disableLocalAuth: true` এর সঙ্গে ব্যবহার করে কী-ভিত্তিক কল কাজ করবে বলে আশা করবেন না।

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

## স্থাপন কর্মপ্রবাহ

### Foundry-এর জন্য AZD এক্সটেনশন

GA কর্মপ্রবাহের জন্য, মূল এক্সটেনশনগুলো একটি একটি করে জোড়ার বদলে `microsoft.foundry` বান্ডেলটি ইনস্টল করুন:

```bash
# Check the core CLI, then sign in and install the GA bundle
azd version
azd auth login
azd ext install microsoft.foundry

# Verify installation and update the bundle when needed
azd ext list --installed
azd ext upgrade microsoft.foundry
```

বান্ডেলটি agents, connections, inspector, projects, routines, skills এবং toolboxes ইনস্টল করে। এটি কোনো `microsoft.foundry` কমান্ড গ্রুপ যোগ করে না। প্রয়োজন হলে Evaluations, datasets, fine-tuning এবং custom models আলাদাভাবে ইনস্টল করতে হয়। দেখুন [এক্সটেনশন প্যাকেজিংয়ের রেফারেন্স](https://learn.microsoft.com/azure/foundry/agents/how-to/install-cli-foundry-extensions).

### হোস্টেড-এজেন্টের নির্দেশিকা (GA)

একটি **হোস্টেড এজেন্ট** আপনার এজেন্টের কোড Foundry-পরিচালিত কম্পিউটে চালায়। এই অনুশীলনে upstream-এর মৌলিক Python Agent Framework Responses API নমুনা ব্যবহার করা হয়েছে, অন্য পাঠে থাকা ক্লাসিক Agent Service SDK-এর অংশগুলো নয়।

#### ১. প্রস্তুতি ও ইনিশিয়ালাইজ

এই কোর্সের চেকআউটের বাইরের একটি খালি ডিরেক্টরি ব্যবহার করুন। Python 3.13 বা পরবর্তী সংস্করণ এবং হালনাগাদ [uv সংস্করণ](https://docs.astral.sh/uv/getting-started/installation/)ইনস্টল করুন। স্বতন্ত্র uv ইনস্টলেশনে ব্যবহার করা যেতে পারে `uv self update`। যাচাই করুন [হোস্টেড এজেন্টের অনুমতি](https://learn.microsoft.com/azure/foundry/agents/concepts/hosted-agent-permissions)এবং প্রভিশন করার আগে আপনার সাবস্ক্রিপশন ও অঞ্চলে মডেলের প্রাপ্যতা ও কোটা। Azure রিসোর্স এবং স্থানীয় মডেল কলের জন্য খরচ হবে।

সম্পন্ন করুন `azd auth login` এবং উপরের বান্ডেল ইনস্টলেশন। স্থানীয় নমুনা কোডে ব্যবহার করা হয় `DefaultAzureCredential`; Azure CLI-এর পরিচয়পত্র ব্যবহার করলে, সাইন ইন করুন `az login` AZD-এর মতো একই অ্যাকাউন্ট ও টেন্যান্ট ব্যবহার করে। শুধু AZD-তে সাইন ইন করলে Azure CLI-তে সাইন ইন হয় না।

Bash বা PowerShell-এ এই এক-লাইনের কমান্ডটি চালান:

```text
azd ai agent init --template https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml --deploy-mode code --src .
```

একটি নতুন বা বিদ্যমান Foundry প্রকল্প এবং কাঙ্ক্ষিত সাবস্ক্রিপশন ও অঞ্চল বেছে নিন। বিদ্যমান মডেল স্থাপনা পুনর্ব্যবহার করতে, ইনিশিয়ালাইজ কমান্ডে যোগ করুন `--model-deployment <existing-deployment-name>` এবং **চালানোর আগে**, বিদ্যমান প্রকল্পটি নির্বাচন করুন। তৈরি হওয়া `azure.yaml` ফাইলটি যে ডিরেক্টরিতে আছে, বাকি কমান্ডগুলো সেখানেই চালান।

#### ২. স্থাপনার সংজ্ঞা পর্যালোচনা করুন

খুলুন `azure.yaml` এবং [upstream নমুনায়](https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml):

| এই সেটিংগুলো খুঁজুন: | সেটিং |
|---------|---------------|
| `host: azure.ai.project` যা যাচাই করবেন `deployments` | উদ্দিষ্ট Foundry প্রকল্প ও মডেলের নাম, সংস্করণ, স্থাপনার SKU এবং ক্যাপাসিটি |
| `host: azure.ai.agent` এবং `project` | হোস্টেড এজেন্ট এবং এর সোর্স থাকা ডিরেক্টরি |
| `codeConfiguration` | Python রানটাইম ও এন্ট্রি পয়েন্ট; পর্যালোচনা করা নমুনায় ব্যবহৃত হয় `python_3_13` এবং `main.py` |
| `uses` | Foundry প্রকল্প পরিষেবার ওপর নির্ভরতা |
| `container.resources` | CPU ও মেমরি বরাদ্দ, যদিও কোড দূরবর্তীভাবে তৈরি হয় |
| `env` | মডেল স্থাপনার ম্যাপিং এবং `PYTHONNOUSERSITE: "1"` ব্যবহারকারী-সাইট প্যাকেজ লোডিং নিষ্ক্রিয় করতে |
| `infra.provider` | `microsoft.foundry`যা প্রয়োজনীয় অবকাঠামো তৈরি করে |

পর্যালোচনা করা `azure.yaml` এবং এজেন্ট কোড একসঙ্গে কমিট করুন। শুরু করার জন্য হাতে অবকাঠামো লিখতে হয় না; সম্পাদনাযোগ্য প্রভিশনিং ফাইলের প্রয়োজন হলে অনুসরণ করুন [অবকাঠামো বের করে নেওয়ার নির্দেশনা](https://learn.microsoft.com/azure/foundry/agents/concepts/cli-infrastructure) Bicep বা Terraform-এর জন্য এবং ব্যবহার চালিয়ে যান `azd provision`। পরিচয়পত্র বা `.azure/` পরিবেশের অবস্থা কমিট করবেন না।

#### ৩. প্রভিশন ও স্থানীয়ভাবে পরীক্ষা করুন

```bash
azd provision
azd ai agent run
```

প্রভিশনিংয়ের সময় অনুপস্থিত মডেল স্থাপনাগুলো তৈরি হতে পারে **এমনকি পুনর্ব্যবহৃত প্রকল্পেও**. মডেলের প্রম্পট পর্যালোচনা করুন এবং Global Standard বা Data Zone Standard-এর মতো উপলভ্য অনলাইন স্থাপনার ধরন নির্বাচন করুন; কোটা ও আঞ্চলিক সমর্থন ভিন্ন হতে পারে।

স্থানীয় রান নির্ভরশীলতাগুলো প্রস্তুত করে এবং খোলে **Agent Inspector**, যেখানে আপনি অনুরোধ, প্রতিক্রিয়া এবং টুল/মডেলের কার্যকলাপ পরীক্ষা করতে পারবেন। এটি চালু রাখুন এবং একই প্রকল্প ডিরেক্টরিতে দ্বিতীয় টার্মিনাল খুলুন:

```bash
azd ai agent invoke --local "Explain one benefit of keeping agent deployment settings with application code."
```

**যাচাই:** নিশ্চিত করুন যে আপনি প্রাসঙ্গিক প্রতিক্রিয়া পাচ্ছেন এবং সংশ্লিষ্ট স্থানীয় কার্যকলাপ পরীক্ষা করতে পারছেন। স্থানীয়ভাবে চালালেও Azure মডেল স্থাপনায় কল করা হয়; এটি অফলাইন বা বিনা খরচের পরীক্ষা নয়। কৃত্রিম প্রম্পট ব্যবহার করুন এবং Inspector-এর আউটপুটে গোপন তথ্য বা সংবেদনশীল ডেটা প্রকাশ এড়িয়ে চলুন।

#### ৪. স্থাপন করুন ও তুলনা করুন

শেষ হলে Ctrl+C চেপে স্থানীয় রান বন্ধ করুন। দূরবর্তীভাবে চালানোর আগে, প্রকল্পের [Application Insights সংযোগ এবং ট্রেস পড়ার অ্যাক্সেস কনফিগার বা যাচাই করুন](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources#connect-application-insights-for-agent-tracing).

```bash
azd deploy
azd ai agent invoke "Explain one benefit of keeping agent deployment settings with application code."
```

কোড স্থাপন মোডে AZD সোর্স আপলোড করে দূরবর্তী Foundry বিল্ড চালায়; এই পথে স্থানীয় কন্টেইনার বিল্ডের প্রয়োজন নেই। স্থাপনার আউটপুটে প্লেগ্রাউন্ড ও এন্ডপয়েন্টের লিংক থাকে। স্থাপিত এজেন্টের প্রতিক্রিয়া এবং ক্লাউড ট্রেস যাচাই করুন; শুধু স্থানীয় Inspector ইভেন্ট থেকে ক্লাউড ট্রেসিং কাজ করছে বলে প্রমাণ হয় না।

পরবর্তী পরিবর্তনের জন্য সমর্থিত হোস্টেড-এজেন্ট কনফিগারেশন পর্যালোচনা করুন `azd deploy --preview`দিয়ে। লগ স্ট্রিম করুন `azd ai agent monitor --follow`দিয়ে, অথবা সেটআপ ও অ্যাক্সেসের সমস্যা নির্ণয় করুন `azd ai agent doctor`দিয়ে। স্থাপনার প্রিভিউ সম্পূর্ণ অবকাঠামো বা নিরাপত্তা পর্যালোচনা নয়।

#### ৫. পুনরাবৃত্তিযোগ্য গুণমান যাচাই যোগ করুন

স্বতন্ত্রভাবে প্রকাশিত evaluations এক্সটেনশন ইনস্টল করুন, তারপর পরীক্ষার খসড়া সম্পদ তৈরি করুন:

```bash
azd ext install azure.ai.evaluations
azd ai eval generate
```

এজেন্টের কাঙ্ক্ষিত আচরণ বর্ণনা করুন এবং নির্বাচন করুন **Dataset এবং evaluator**, তারপর **চালু করুন**. মূল্যায়ন কনফিগার করার আগে, অসমর্থিত প্রশ্নের একটি কেসসহ তৈরি করা কেস ও গ্রেডিংয়ের রুব্রিক পর্যালোচনা ও সম্পাদনা করুন:

```bash
azd ai eval init --name quality
```

পর্যালোচনা করা ডেটাসেট ও রুব্রিক নির্বাচন করুন এবং বিচারক মডেল স্থাপনা নিশ্চিত করুন। পরীক্ষা করুন `evals/azure.eval.yaml` এবং এর মূল্যায়ন-পরিষেবা রেফারেন্স `azure.yaml`এ, তারপর সম্পদগুলো নিবন্ধন করে চালান:

```bash
azd up
azd ai eval run start --eval quality
```

স্কোর এবং ব্যর্থ বা ত্রুটিযুক্ত কেস পরীক্ষা করুন; মূল্যায়ন সম্পন্ন হলেই স্বয়ংক্রিয়ভাবে গুণমান যাচাই পাস হয় না। তৈরি ও স্কোর করার জন্যও মডেল খরচ হয়। পরিবর্তন তুলনা করতে, গোপন তথ্যবিহীন কনফিগারেশন, ডেটাসেট এবং রুব্রিক কমিট করুন। `azd ai agent optimize` সামঞ্জস্যপূর্ণ মূল্যায়নকে বেসলাইন হিসেবে পুনর্ব্যবহার করতে পারে, তবে কোনো প্রার্থীকে স্পষ্টভাবে স্থাপনের আগে পর্যালোচনা করুন। দেখুন [গুণমানের গেট এবং মাইগ্রেশন](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) পুরোনো প্রকল্প ও CI-এর জন্য।

#### ৬. CI-তে কর্মপ্রবাহ পুনর্ব্যবহার করুন/CD

সফল `azd up`এর পর, চালান `azd pipeline config` এবং তৈরি হওয়া GitHub Actions বা Azure DevOps কর্মপ্রবাহ পর্যালোচনা করুন। ইনস্টল করুন `microsoft.foundry` রানারে, এবং `azure.ai.evaluations` মূল্যায়ন চালালে। তৈরি হওয়া checkout, sign-in এবং পরিবেশ সেটিংগুলো অক্ষুণ্ণ রাখুন; শুধু ইনস্টল করলেই পাইপলাইন প্রমাণীকৃত হয় না।

প্রতিটি পর্যায়ের জন্য আলাদা AZD পরিবেশ ব্যবহার করুন, পাইপলাইন পরিচয়কে প্রয়োজনীয় রিসোর্স ও Foundry অনুমতি দিন এবং পাইপলাইনের সিক্রেটসে পরিচয়পত্র রাখুন বা ফেডারেটেড আইডেন্টিটি ব্যবহার করুন। মূল্যায়নের সম্পদ কমিট করুন এবং পরিচয়টি উল্লেখ করা ডেটাসেটগুলো/evaluator-এ প্রবেশ করতে পারে কি না যাচাই করুন। দেখুন [কোর্সের পাইপলাইন উদাহরণ](../chapter-08-production/production-ai-practices.md#cicd-pipeline-configuration) এবং [Foundry CI/CD নির্দেশিকা](https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli).

#### ৭. ভেবেচিন্তে পরিষ্কার করুন

যদি এটি হয় **এই পরিবেশে তৈরি করা নতুন প্রকল্প**, তাহলে তালিকাভুক্ত রিসোর্সগুলো পর্যালোচনা করুন `azd down` নিশ্চিত করার আগে: এটি রিসোর্স গ্রুপ এবং এর ভেতরের সবকিছু মুছে দেয়।

যদি এটি হয় **পুনর্ব্যবহৃত প্রকল্প**, `azd down` তাহলে প্রকল্প, হোস্টেড এজেন্ট ও অন্যান্য রিসোর্স অক্ষত থাকে। শুধু আপনার মালিকানাধীন অবাঞ্ছিত রিসোর্সগুলো সরান, ব্যবহার করে [কুইকস্টার্টের পরিষ্কার করার নির্দেশনা](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources); একটি অনুশীলন পরিষ্কার করতে শেয়ার করা রিসোর্স গ্রুপ মুছবেন না।

**সম্পন্নতার যাচাই:** স্থানীয় ও ক্লাউড আচরণ কোন সেটিংগুলো নিয়ন্ত্রণ করে তা ব্যাখ্যা করুন, স্থানীয় ও স্থাপিত প্রতিক্রিয়া দেখান, মূল্যায়নের ফল পর্যালোচনা করুন এবং পরিষ্কার করার পরে কোন রিসোর্সগুলো থেকে যায় তা শনাক্ত করুন।

### ঐচ্ছিক: Microsoft Foundry Skill দিয়ে কাঠামো তৈরি

ইনস্টল করুন [Microsoft Foundry Skill](https://learn.microsoft.com/azure/foundry/how-to/develop/use-microsoft-foundry-skill) আপনার কোডিং এজেন্ট হোস্টের জন্য, তারপর আলাদা একটি খালি ফোল্ডার খুলুন। একে কোড স্থাপন মোডে মৌলিক Python Agent Framework Responses API নমুনার কাঠামো তৈরি করতে বলুন, তৈরি হওয়া `azure.yaml`ব্যাখ্যা করতে বলুন এবং সাবস্ক্রিপশন, অঞ্চল, প্রকল্প ও মডেল স্থাপনার প্রস্তাব দিতে বলুন। অনুমোদন আবশ্যক করুন **Azure রিসোর্স তৈরি করার আগে**, স্থানীয় পরীক্ষা করতে বলুন এবং স্থাপন শুরুর আগে থামতে বলুন। এর আউটপুট পর্যালোচনা করুন এবং প্রস্তুত হলেই উপরের স্থাপনার ধাপগুলো চালিয়ে যান।

বিদ্যমান প্রকল্পের ক্ষেত্রে, `--template`/`-t` অবচিত `--manifest`/`-m` বানানটির পরিবর্তে ব্যবহার করা হয়; ফ্ল্যাগ পরিবর্তন করলে পুরোনো ম্যানিফেস্ট বা নেস্টেড এজেন্ট কনফিগারেশন স্থানান্তরিত হয় না। দেখুন [AI CLI রেফারেন্স](../chapter-08-production/production-ai-practices.md#initializing-agent-projects-with-azd-ai-agent-init).

### একক কমান্ডে ডিপ্লয়মেন্ট

```bash
# Deploy everything with one command
azd up

# Or deploy incrementally
azd provision  # Infrastructure only
azd deploy     # Application only

# For long-running AI app deployments in azd 1.23.11+
azd deploy --timeout 1800
```

### পরিবেশভিত্তিক ডিপ্লয়মেন্ট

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

## মনিটরিং ও পর্যবেক্ষণযোগ্যতা

### Application Insights ইন্টিগ্রেশন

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

এটি একটি Insights রিসোর্স তৈরি করে, টেলিমেট্রি ইন্সট্রুমেন্টেশন নয়। আপনার অ্যাপ আউটবাউন্ড মডেল-কল স্প্যান তৈরি করলে, Application Insights Logs-এ এই উদাহরণমূলক কোয়েরিটি চালান (ফিল্টারটি আপনার প্রকৃত স্প্যানের নাম অনুযায়ী সমন্বয় করুন):

```kusto
dependencies
| where target contains "openai"
| summarize RequestCount = count(), AvgDuration = avg(duration),
    SuccessRate = countif(success == true) * 100.0 / count()
  by bin(timestamp, 5m)
```

### খরচ পর্যবেক্ষণ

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

প্রকৃত প্রাপক ব্যবহার করুন এবং বিলিং-স্কোপের অনুমতি যাচাই করুন। বাজেট সতর্কবার্তা পাঠায়; এটি খরচের সীমা নয়।

## 🔐 নিরাপত্তার সর্বোত্তম অনুশীলন

### Managed Identity কনফিগারেশন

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

### নেটওয়ার্ক নিরাপত্তা

এই এন্ডপয়েন্টের জন্য একটি প্রাইভেট DNS জোনও প্রয়োজন/গ্রুপ, VNet লিংক, অ্যাপ্লিকেশনের VNet সংযোগ এবং একটি সুস্পষ্ট পাবলিক-অ্যাক্সেস নীতি। শুধু একটি প্রাইভেট এন্ডপয়েন্ট তৈরি করলে পাবলিক অ্যাক্সেস বন্ধ হয় না।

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

## কর্মক্ষমতা অপ্টিমাইজেশন

### ক্যাশিং কৌশল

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

Azure Cache for Redis Basic/Standard/Premium অবসরের পথে রয়েছে [অবসরের পথে](https://learn.microsoft.com/azure/azure-cache-for-redis/retirement-faq); নতুন ডিপ্লয়মেন্টের জন্য Azure Managed Redis ব্যবহার করুন এবং এর বর্তমান টেমপ্লেটের/প্রমাণীকরণ নির্দেশিকা অনুসরণ করুন। ক্যাশ করা AI প্রতিক্রিয়াগুলো অনুমোদন, মডেল/নির্দেশনা এবং ডেটা সংস্করণ অনুযায়ী পৃথক রাখুন, মেয়াদ নির্ধারণ করুন; শুধু কোয়েরির টেক্সটের ভিত্তিতে ব্যক্তিগত প্রতিক্রিয়া কখনো শেয়ার করবেন না।

### অটো-স্কেলিং কনফিগারেশন

**আংশিক রিসোর্স:** এই স্কেলিং/ইনগ্রেস সেটিংগুলো একটি সম্পূর্ণ Container App-এ মার্জ করুন, যাতে একটি পরিচালিত পরিবেশ, কনটেইনার ইমেজ এবং রিসোর্স সীমা থাকে। রেপ্লিকার সংখ্যা বাড়ালে মডেল কোটা বাড়ে না।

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

## সাধারণ সমস্যার সমাধান

### সমস্যা ১: OpenAI কোটা অতিক্রম

**লক্ষণ:**
- কোটা-সংক্রান্ত ত্রুটির কারণে ডিপ্লয়মেন্ট ব্যর্থ হয়
- অ্যাপ্লিকেশন লগে 429 ত্রুটি

**সমাধান:**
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

উপরের capacity ভেরিয়েবলটি কেবল এমন কাস্টম টেমপ্লেটে প্রযোজ্য, যেটি এটি ব্যবহার করার জন্য কনফিগার করা হয়েছে। RAG নমুনার জন্য ব্যবহার করুন `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY`. বিদ্যমান `AZURE_LOCATION` রিসোর্সগুলোকে সরাসরি স্থানান্তর করতে এটি পরিবর্তন করবেন না; নতুন অঞ্চলের জন্য একটি পৃথক পরিবেশ তৈরি করুন এবং স্থানান্তর/ও পরিষ্কারের পরিকল্পনা করুন।

### সমস্যা ২: প্রমাণীকরণ ব্যর্থতা

**লক্ষণ:**
- 401/AI পরিষেবায় কল করার সময় 403 ত্রুটি
- "অ্যাক্সেস অস্বীকৃত" বার্তা

**সমাধান:**
```bash
# Verify role assignments
az role assignment list --scope /subscriptions/YOUR_SUB/resourceGroups/YOUR_RG

# Check managed identity configuration
az containerapp identity show --name YOUR_APP --resource-group YOUR_RG

# Validate Key Vault access
az keyvault secret show --vault-name YOUR_KV --name openai-api-key --query id -o tsv
```

### সমস্যা ৩: মডেল ডিপ্লয়মেন্ট সমস্যা

**লক্ষণ:**
- ডিপ্লয়মেন্টে মডেল উপলভ্য নয়
- নির্দিষ্ট মডেল সংস্করণে ব্যর্থতা

**সমাধান:**
```bash
# List available models by region
az cognitiveservices model list --location eastus

# Update model version in bicep template
# Check model capacity requirements
```

## উদাহরণ টেমপ্লেট

এগুলো বিকল্প, ধারাবাহিক কমান্ড নয়। প্রতিটি আলাদা খালি ডিরেক্টরিতে শুরু করুন। সুস্পষ্ট `.` গন্তব্যটি বর্তমান ডিরেক্টরিতে ইনিশিয়ালাইজেশন নিশ্চিত করে; অন্যথায়, বর্তমান AZD আপনার শেলের কার্যকরী ডিরেক্টরি না বদলেই টেমপ্লেটের নামে একটি চাইল্ড ডিরেক্টরি তৈরি করতে পারে।

### RAG চ্যাট অ্যাপ্লিকেশন (Python)

**রিপোজিটরি**: [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo)

**পরিষেবা**: Azure OpenAI + Azure AI Search + Azure Container Apps + Azure Blob Storage

**বিবরণ**: Azure AI Search পুনরুদ্ধার ব্যবহার করে আপনার নথি সম্পর্কে প্রশ্নের জন্য একটি RAG চ্যাট রেফারেন্স অ্যাপ্লিকেশন। ব্যবহারের আগে বর্তমান নমুনার সমর্থিত মডেল, ঐচ্ছিক বৈশিষ্ট্য, খরচের নির্দেশিকা এবং প্রোডাকশন-উপযোগী করার ব্যবস্থা পর্যালোচনা করুন; একটি নমুনা ডিপ্লয় করলেই অ্যাপ্লিকেশন প্রোডাকশন-প্রস্তুত হয় না।

**দ্রুত শুরু**:
```bash
azd init --template azure-search-openai-demo .
azd up
```

### RAG চ্যাট অ্যাপ্লিকেশন (.NET)

**রিপোজিটরি**: [azure-search-openai-demo-csharp](https://github.com/Azure-Samples/azure-search-openai-demo-csharp)

**পরিষেবা**: Azure OpenAI + Azure AI Search + Azure Container Apps + Semantic Kernel

**বিবরণ**: .NET/C## Python RAG চ্যাট নমুনার সমতুল্য। ASP.NET Core Minimal API এবং Blazor WebAssembly ফ্রন্টএন্ড দিয়ে তৈরি। এতে ভয়েস চ্যাট, GPT-4o-mini ভিশন সমর্থন এবং সহায়ক .NET MAUI Blazor Hybrid ডেস্কটপ/মোবাইল ক্লায়েন্ট রয়েছে।

**দ্রুত শুরু**:
```bash
azd init --template azure-search-openai-demo-csharp .
azd up
```

### RAG চ্যাট অ্যাপ্লিকেশন (Java)

**রিপোজিটরি**: [azure-search-openai-demo-java](https://github.com/Azure-Samples/azure-search-openai-demo-java)

**পরিষেবা**: Azure OpenAI + Azure AI Search + Azure Container Apps / AKS + Langchain4J + Azure Cosmos DB

**বিবরণ**: AI অর্কেস্ট্রেশনের জন্য Langchain4J ব্যবহার করে তৈরি RAG চ্যাট নমুনার Java সংস্করণ। মাইক্রোসার্ভিস ইভেন্ট-চালিত আর্কিটেকচার এবং একাধিক সার্চ কৌশল সমর্থন করে (টেক্সট, ভেক্টর, হাইব্রিড); Azure Document Intelligence দিয়ে নথি আপলোড এবং Azure Container Apps অথবা Azure Kubernetes Service-এ ডিপ্লয়মেন্টও সমর্থন করে।

**দ্রুত শুরু**:
```bash
azd init --template azure-search-openai-demo-java .
azd up
```

### Microsoft Foundry-সহ এন্টারপ্রাইজ রিটেইল কোপাইলট

**রিপোজিটরি**: [contoso-chat](https://github.com/Azure-Samples/contoso-chat)

**পরিষেবা**: Azure OpenAI + Microsoft Foundry + Prompty + Azure AI Search + Azure Container Apps + Azure Cosmos DB

**বিবরণ**: Microsoft Foundry এবং Prompty ব্যবহার করে তৈরি এন্ড-টু-এন্ড রিটেইল RAG কোপাইলট। Contoso Outdoor রিটেইলারের একটি চ্যাটবট, যা পণ্যের ক্যাটালগ এবং গ্রাহকের অর্ডার ডেটার ভিত্তিতে উত্তর দেয়। সম্পূর্ণ GenAIOps কর্মপ্রবাহ প্রদর্শন করে — Prompty দিয়ে প্রোটোটাইপ তৈরি, AI-সহায়তাপ্রাপ্ত মূল্যায়কের সাহায্যে মূল্যায়ন এবং AZD-এর মাধ্যমে Container Apps-এ ডিপ্লয়।

**দ্রুত শুরু**:
```bash
azd init --template contoso-chat .
azd up
```

### সৃজনশীল লেখার মাল্টি-এজেন্ট অ্যাপ্লিকেশন

**রিপোজিটরি**: [contoso-creative-writer](https://github.com/Azure-Samples/contoso-creative-writer)

**পরিষেবা**: Azure OpenAI + Azure AI Agent Service + Bing Grounding + Azure AI Search + Azure Container Apps

**বিবরণ**: Prompty দিয়ে AI এজেন্ট অর্কেস্ট্রেশন প্রদর্শনকারী মাল্টি-এজেন্ট নমুনা। এতে রয়েছে একটি গবেষণা এজেন্ট (Azure AI Agent Service-এ Bing Grounding)একটি পণ্য এজেন্ট (Azure AI Search)একটি লেখক এজেন্ট এবং একটি সম্পাদক এজেন্ট—যারা মিলে সুগবেষিত নিবন্ধ তৈরি করে। এতে CI/এবং GitHub Actions-এ মূল্যায়নসহ CD রয়েছে।

**দ্রুত শুরু**:
```bash
azd init --template contoso-creative-writer .
azd up
```

### সার্ভারলেস RAG চ্যাট (JavaScript/TypeScript)

**রিপোজিটরি**: [serverless-chat-langchainjs](https://github.com/Azure-Samples/serverless-chat-langchainjs)

**পরিষেবা**: Azure OpenAI + Azure Functions + Azure Static Web Apps + Azure Cosmos DB for NoSQL + LangChain.js

**বিবরণ**: API-এর জন্য Azure Functions এবং হোস্টিংয়ের জন্য Azure Static Web Apps ব্যবহার করে LangChain.js-নির্ভর সম্পূর্ণ সার্ভারলেস RAG চ্যাটবট। Azure Cosmos DB-কে ভেক্টর স্টোর এবং চ্যাট ইতিহাসের ডেটাবেস—উভয় হিসেবেই ব্যবহার করে। বিনা খরচে পরীক্ষার জন্য Ollama দিয়ে স্থানীয় ডেভেলপমেন্ট সমর্থন করে।

**দ্রুত শুরু**:
```bash
azd init --template serverless-chat-langchainjs .
azd up
```

### আপনার ডেটার সঙ্গে চ্যাট সমাধান অ্যাক্সিলারেটর

**রিপোজিটরি**: [chat-with-your-data-solution-accelerator](https://github.com/Azure-Samples/chat-with-your-data-solution-accelerator)

**পরিষেবা**: Microsoft Foundry + Azure Container Apps (ওয়েব/API/ইনজেশন) + Cosmos DB-সহ Azure AI Search, অথবা pgvector-সহ PostgreSQL

**বিবরণ**: উৎস-উল্লেখসহ নথিভিত্তিক চ্যাট অ্যাক্সিলারেটর। বর্তমান নমুনায় React ফ্রন্টএন্ড, FastAPI ব্যাকএন্ড এবং Functions ইনজেশন ওয়ার্কার Container Apps-এ হোস্ট করা হয়; অর্কেস্ট্রেটর হিসেবে Agent Framework এবং LangGraph-এর বিকল্প রয়েছে। ডেটাবেস/পুনরুদ্ধারের বিকল্পগুলো ডিপ্লয়মেন্টের সময় নির্বাচন করা হয়। এটি একটি সূচনাবিন্দু, সম্পূর্ণ প্রস্তুত প্রোডাকশন সিস্টেম নয়; পুরোনো App Service, Semantic Kernel বা Prompt Flow সংস্করণগুলো বর্তমান ডিফল্টকে বর্ণনা করে—এমনটা ধরে নেবেন না।

**দ্রুত শুরু**:
```bash
azd init --template chat-with-your-data-solution-accelerator .
azd up
```

### AI ট্রাভেল এজেন্ট — মাল্টি-এজেন্ট MCP অর্কেস্ট্রেশন

**রিপোজিটরি**: [azure-ai-travel-agents](https://github.com/Azure-Samples/azure-ai-travel-agents)

**পরিষেবা**: Azure OpenAI + Microsoft Foundry + Azure Container Apps + MCP Servers (.NET, Python, Java, TypeScript)

**বিবরণ**: তিনটি ফ্রেমওয়ার্ক ব্যবহার করে মাল্টি-এজেন্ট AI অর্কেস্ট্রেশনের রেফারেন্স অ্যাপ্লিকেশন (LangChain.js, LlamaIndex.TS এবং Microsoft Agent Framework)। এতে MCP রয়েছে (Model Context Protocol) চারটি ভাষায় সার্ভার, যা OpenTelemetry মনিটরিংসহ সার্ভারলেস Azure Container Apps হিসেবে ডিপ্লয় করা হয়।

**দ্রুত শুরু**:
```bash
azd init --template azure-ai-travel-agents .
azd up
```

> **আরও টেমপ্লেট দেখুন**: দেখুন [Awesome AZD AI Template Gallery](https://azure.github.io/awesome-azd/?tags=ai) ভাষা ও পরিস্থিতি অনুযায়ী বর্তমানে উপলভ্য টেমপ্লেট দেখতে। লিংক করা প্রতিটি উদাহরণ একটি বাহ্যিক রিপোজিটরি, এই কোর্সের সরবরাহ করা স্থানীয় উদাহরণ নয়; ডিপ্লয় করার আগে এর বর্তমান পূর্বশর্ত এবং প্রোডাকশন নির্দেশিকা পরীক্ষা করুন।

## পরবর্তী পদক্ষেপ

1. **উদাহরণগুলো চেষ্টা করুন**: আপনার ব্যবহারের উপযোগী আগে থেকে তৈরি টেমপ্লেট দিয়ে শুরু করুন
2. **নিজের প্রয়োজন অনুযায়ী কাস্টমাইজ করুন**: অবকাঠামো এবং অ্যাপ্লিকেশন কোড পরিবর্তন করুন
3. **মনিটরিং যোগ করুন**: ব্যাপক পর্যবেক্ষণযোগ্যতা বাস্তবায়ন করুন
4. **খরচ অপ্টিমাইজ করুন**: আপনার বাজেট অনুযায়ী কনফিগারেশন সূক্ষ্মভাবে সমন্বয় করুন
5. **ডিপ্লয়মেন্ট সুরক্ষিত করুন**: এন্টারপ্রাইজ নিরাপত্তার ধরনগুলো বাস্তবায়ন করুন
6. **প্রোডাকশনের জন্য স্কেল করুন**: একাধিক অঞ্চল এবং উচ্চ উপলভ্যতার বৈশিষ্ট্য যোগ করুন

## 🎯 হাতে-কলমে অনুশীলন

### অনুশীলন ১: Microsoft Foundry Models চ্যাট অ্যাপ ডিপ্লয় করুন (৩০ মিনিট)
**লক্ষ্য**: একটি AI চ্যাট রেফারেন্স অ্যাপ্লিকেশন ডিপ্লয় ও পরীক্ষা করুন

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

**সাফল্যের মানদণ্ড:**
- [ ] কোটা-সংক্রান্ত ত্রুটি ছাড়াই ডিপ্লয়মেন্ট সম্পন্ন হয়
- [ ] ব্রাউজারে চ্যাট ইন্টারফেস ব্যবহার করা যায়
- [ ] প্রশ্ন করে AI-চালিত উত্তর পাওয়া যায়
- [ ] Application Insights-এ টেলিমেট্রি ডেটা দেখা যায়
- [ ] রিসোর্স সফলভাবে পরিষ্কার করা হয়েছে

**খরচ:** ডিপ্লয় করার আগে নমুনার বর্তমান খরচের নির্দেশিকা এবং নির্বাচিত SKU পর্যালোচনা করুন। রিসোর্স মুছে ফেলা না পর্যন্ত বিলিং চলতে থাকে; সব কনফিগারেশনের জন্য নির্দিষ্ট ৩০ মিনিটের খরচের হিসাব প্রযোজ্য নয়।

### অনুশীলন ২: মাল্টি-মডেল ডিপ্লয়মেন্ট কনফিগার করুন (৪৫ মিনিট)
**লক্ষ্য**: ভিন্ন কনফিগারেশনে একাধিক AI মডেল ডিপ্লয় করুন

**শুরুর অবস্থা:** একটি বিদ্যমান Azure OpenAI অ্যাকাউন্ট এবং AZD রিসোর্স-গ্রুপ মডিউল, যা এই ফাইলটি কল করতে পারে। আপনার এডিটর ব্যবহার করে নিচের বিষয়বস্তুসহ তৈরি করুন `infra/ai-models.bicep` । শুধু এই ফাইলের অধীনে রাখলেই এটি স্বয়ংক্রিয়ভাবে ডিপ্লয় হয় না `infra/`.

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

অ্যাকাউন্টটির মালিকানাধীন রিসোর্স-গ্রুপ-স্কোপের মডিউল থেকে, একটি মডিউল ইনভোকেশন যোগ করুন (চিহ্নের নামটি আপনার প্রকৃত অ্যাকাউন্ট অনুযায়ী সমন্বয় করুন):

```bicep
module additionalModels 'ai-models.bicep' = {
  name: 'additional-models'
  params: {
    openAiAccountName: openAIAccount.name
  }
}
```

দুই মডিউলেই একই ডিপ্লয়মেন্ট ঘোষণা করবেন না। AZD এন্ট্রি পয়েন্টটি যদি সাবস্ক্রিপশন-স্কোপের হয়, তবে এর রিসোর্স-গ্রুপ-স্কোপের চাইল্ড মডিউল থেকে এটি ইনভোক করুন এবং আপেক্ষিক পাথ সমন্বয় করুন। ওই কন্টেইনিং মডিউলটি বিল্ড করুন `az bicep build --file <path-to-containing-module>`, তারপর:

```bash
azd provision
az cognitiveservices account deployment list \
  --name YOUR_OPENAI_ACCOUNT --resource-group YOUR_RG \
  --query "[].{deployment:name,model:properties.model.name,version:properties.model.version,capacity:sku.capacity}" -o table
```

**সাফল্যের মানদণ্ড:**
- [ ] একাধিক মডেল সফলভাবে ডিপ্লয় হয়েছে
- [ ] ভিন্ন ক্যাপাসিটি সেটিং প্রয়োগ করা হয়েছে
- [ ] API-এর মাধ্যমে মডেলগুলোতে অ্যাক্সেস করা যায়
- [ ] অ্যাপ্লিকেশন থেকে উভয় মডেলেই কল করা যায়

### অনুশীলন ৩: খরচ পর্যবেক্ষণ বাস্তবায়ন করুন (২০ মিনিট)
**লক্ষ্য**: বাজেট সতর্কবার্তা এবং খরচ ট্র্যাকিং সেট আপ করুন

**শুরুর অবস্থা:** উপরের বাজেট প্যাটার্ন এবং একটি রিসোর্স-গ্রুপ-স্কোপের অবকাঠামো মডিউল। আপনার এডিটর ব্যবহার করে এই রিসোর্সটি যোগ করুন; পাস করুন `budgetStartDate` আপনার প্যারামিটার ম্যাপিং থেকে (প্যারামিটারটি আগে থেকেই ঘোষণা করা থাকলে আবার যোগ করবেন না)। প্রাপক পরিবর্তন করুন এবং বাজেট লেখার অনুমতি আছে কি না নিশ্চিত করুন।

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

প্রত্যাশিত ফল: প্রতিক্রিয়ায় থাকবে `amount: 200`, উভয় থ্রেশহোল্ড এবং আপনার প্রাপক। প্রকৃত চার্জ দেখতে পোর্টালে Cost Management পরীক্ষা করুন; খরচের ডেটা আসতে দেরি হয় এবং স্বল্প সময়ের অনুশীলনের মধ্যে সতর্কবার্তা নাও আসতে পারে।

**সাফল্যের মানদণ্ড:**
- [ ] Azure-এ বাজেট সতর্কবার্তা তৈরি হয়েছে
- [ ] ইমেল বিজ্ঞপ্তি কনফিগার করা হয়েছে
- [ ] Azure Portal-এ খরচের ডেটা দেখা যায়
- [ ] বাজেট থ্রেশহোল্ড যথাযথভাবে সেট করা হয়েছে

## 💡 প্রায়শই জিজ্ঞাসিত প্রশ্ন

<details>
<summary><strong>ডেভেলপমেন্টের সময় Microsoft Foundry Models-এর খরচ কীভাবে কমাব?</strong></summary>

1. **মূল্য যাচাই করুন**: Azure OpenAI মডেলের জন্য সবার ক্ষেত্রে প্রযোজ্য প্রতি মাসে ৫০,০০০ টোকেনের বিনামূল্যের বরাদ্দ নেই
2. **উপযুক্ত ক্যাপাসিটি বেছে নিন**: ক্যাপাসিটি `10` সাধারণত এই Standard টেক্সট মডেলগুলোর ক্ষেত্রে ১০,০০০ TPM বোঝায়, ১০ TPM নয়। এই রেট লিমিট কমালে প্রতি-টোকেনের দাম কমে না
3. **azd down ব্যবহার করুন**: সক্রিয়ভাবে ডেভেলপ না করলে অস্থায়ী রিসোর্স মুছে ফেলুন (এটি ডিঅ্যালোকেশন নয়)
4. **প্রতিক্রিয়া ক্যাশ করুন**: বারবার করা কোয়েরির জন্য Redis ক্যাশ বাস্তবায়ন করুন
5. **প্রম্পট ইঞ্জিনিয়ারিং ব্যবহার করুন**: কার্যকর প্রম্পট দিয়ে টোকেনের ব্যবহার কমান

```bash
# Development configuration
azd env set AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY 10
azd provision
# Caching requires application code and infrastructure; no universal AZD toggle.
```
</details>

<details>
<summary><strong>Microsoft Foundry Models এবং OpenAI API-এর মধ্যে পার্থক্য কী?</strong></summary>

**Microsoft Foundry Models**:
- এন্টারপ্রাইজ নিরাপত্তা ও কমপ্লায়েন্স
- প্রাইভেট নেটওয়ার্ক ইন্টিগ্রেশন
- SLA গ্যারান্টি
- পরিচালিত পরিচয় প্রমাণীকরণ
- উচ্চতর কোটা পাওয়া যায়

**OpenAI API**: একটি পৃথক প্রদানকারীর/API অফার, যার নিজস্ব মডেলের উপলভ্যতা, মূল্য, প্রমাণীকরণ এবং এন্টারপ্রাইজ সংযোগের বিকল্প রয়েছে। এটি শুধু পাবলিক ইন্টারনেটের জন্য অথবা সব সময় প্রথমে মডেল সরবরাহ করে—এমনটা ধরে না নিয়ে বর্তমান অফারগুলোর তুলনা করুন।

আপনার প্রতিষ্ঠানের প্রয়োজন অনুযায়ী বেছে নিন; এই কোর্সের Azure-নির্দিষ্ট পরিচালিত পরিচয় এবং প্রাইভেট লিংকের উদাহরণগুলো Azure-এ হোস্ট করা পরিষেবার ক্ষেত্রে প্রযোজ্য, প্রতিটি মডেল/প্রদানকারীর ক্ষেত্রে নয়, যা Foundry ক্যাটালগে রয়েছে।
</details>

<details>
<summary><strong>Microsoft Foundry Models-এর কোটা অতিক্রমের ত্রুটি কীভাবে সামলাব?</strong></summary>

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
<summary><strong>Microsoft Foundry Models-এর সঙ্গে কি আমার নিজের ডেটা ব্যবহার করতে পারি?</strong></summary>

হ্যাঁ! ব্যবহার করুন **Azure AI Search** RAG-এর জন্য (Retrieval Augmented Generation):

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

দেখুন [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo) টেমপ্লেট।
</details>

<details>
<summary><strong>আমি কীভাবে AI মডেলের এন্ডপয়েন্ট সুরক্ষিত করব?</strong></summary>

**সেরা অনুশীলন**:
1. পরিচালিত পরিচয় ব্যবহার করুন (কোনো API কী নয়)
2. প্রাইভেট এন্ডপয়েন্ট সক্রিয় করুন
3. নেটওয়ার্ক সিকিউরিটি গ্রুপ কনফিগার করুন
4. অনুরোধের হার সীমিত করুন
5. গোপন তথ্যের জন্য Azure Key Vault ব্যবহার করুন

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

## কমিউনিটি ও সহায়তা

- **Microsoft Foundry Discord**: [#Azure চ্যানেল](https://discord.gg/microsoft-azure)
- **AZD GitHub**: [সমস্যা ও আলোচনা](https://github.com/Azure/azure-dev)
- **Microsoft Learn**: [আনুষ্ঠানিক ডকুমেন্টেশন](https://learn.microsoft.com/azure/ai-studio/)
- **এজেন্ট স্কিল**: [skills.sh-এ Microsoft Foundry স্কিল](https://skills.sh/microsoft/github-copilot-for-azure/microsoft-foundry) - আপনার এডিটরে Azure + Foundry এজেন্ট স্কিল ইনস্টল করুন `npx skills add microsoft/github-copilot-for-azure`

---

**অধ্যায় নেভিগেশন:**
- **📚 কোর্সের হোম**: [নতুনদের জন্য AZD](../../README.md)
- **📖 বর্তমান অধ্যায়**: অধ্যায় ২ - AI-প্রথম উন্নয়ন
- **⬅️ আগের অধ্যায়**: [অধ্যায় ১: আপনার প্রথম প্রজেক্ট](../chapter-01-foundation/first-project.md)
- **➡️ পরবর্তী**: [AI এজেন্ট](agents.md)
- **🚀 পরবর্তী অধ্যায়**: [অধ্যায় ৩: কনফিগারেশন](../chapter-03-configuration/configuration.md)

**সাহায্য দরকার??** আমাদের কমিউনিটি আলোচনায় যোগ দিন অথবা রিপোজিটরিতে একটি সমস্যা জানান। Azure AI + AZD কমিউনিটি আপনাকে সফল হতে সাহায্য করতে এখানে আছে।!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->