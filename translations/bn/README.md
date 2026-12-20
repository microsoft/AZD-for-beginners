# নবীনদের জন্য AZD: একটি কাঠামোবদ্ধ শেখার যাত্রা

![AZD-for-beginners](../../translated_images/bn/azdbeginners.5527441dd9f74068.webp) 

[![GitHub পর্যবেক্ষক](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![GitHub ফর্ক](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![GitHub স্টার](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![Azure Discord](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### স্বয়ংক্রিয় অনুবাদ (সর্বদা হালনাগাদ)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[আরবি](../ar/README.md) | [বাংলা](./README.md) | [বুলগেরীয়](../bg/README.md) | [বার্মিজ (মিয়ানমার)](../my/README.md) | [চীনা (সরলীকৃত)](../zh-CN/README.md) | [চীনা (প্রথাগত, হংকং)](../zh-HK/README.md) | [চীনা (প্রথাগত, ম্যাকাও)](../zh-MO/README.md) | [চীনা (প্রথাগত, তাইওয়ান)](../zh-TW/README.md) | [ক্রোয়েশীয়](../hr/README.md) | [চেক](../cs/README.md) | [ড্যানিশ](../da/README.md) | [ডাচ](../nl/README.md) | [এস্তোনীয়](../et/README.md) | [ফিনিশ](../fi/README.md) | [ফরাসি](../fr/README.md) | [জার্মান](../de/README.md) | [গ্রিক](../el/README.md) | [হিব্রু](../he/README.md) | [হিন্দি](../hi/README.md) | [হাঙ্গেরীয়](../hu/README.md) | [ইন্দোনেশীয়](../id/README.md) | [ইতালীয়](../it/README.md) | [জাপানি](../ja/README.md) | [কন্নড়](../kn/README.md) | [খমের](../km/README.md) | [কোরীয়](../ko/README.md) | [লিথুয়ানীয়](../lt/README.md) | [মালয়](../ms/README.md) | [মালয়ালম](../ml/README.md) | [মারাঠি](../mr/README.md) | [নেপালি](../ne/README.md) | [নাইজেরীয় পিজিন](../pcm/README.md) | [নরওয়েজীয়](../no/README.md) | [ফারসি (ফারসি)](../fa/README.md) | [পোলিশ](../pl/README.md) | [পর্তুগিজ (ব্রাজিল)](../pt-BR/README.md) | [পর্তুগিজ (পর্তুগাল)](../pt-PT/README.md) | [পাঞ্জাবি (গুরুমুখী)](../pa/README.md) | [রোমানীয়](../ro/README.md) | [রুশ](../ru/README.md) | [সার্বীয় (সিরিলিক)](../sr/README.md) | [স্লোভাক](../sk/README.md) | [স্লোভেনীয়](../sl/README.md) | [স্প্যানিশ](../es/README.md) | [সোয়াহিলি](../sw/README.md) | [সুইডিশ](../sv/README.md) | [তাগালগ (ফিলিপিনো)](../tl/README.md) | [তামিল](../ta/README.md) | [তেলুগু](../te/README.md) | [থাই](../th/README.md) | [তুর্কি](../tr/README.md) | [ইউক্রেনীয়](../uk/README.md) | [উর্দু](../ur/README.md) | [ভিয়েতনামি](../vi/README.md)

> **স্থানীয়ভাবে ক্লোন করতে চান??**
>
> এই রিপোজিটরিতে ৫০টিরও বেশি ভাষার অনুবাদ রয়েছে, যা ডাউনলোডের আকার উল্লেখযোগ্যভাবে বাড়ায়। অনুবাদ ছাড়া ক্লোন করতে sparse checkout ব্যবহার করুন:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> এতে অনেক দ্রুত ডাউনলোডের মাধ্যমে কোর্সটি সম্পন্ন করার জন্য প্রয়োজনীয় সবকিছু পাবেন।
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 আজ azd-তে নতুন কী

> **নমুনা যাচাইয়ের ভিত্তি (2026-12-10):** সর্বশেষ স্থিতিশীল কোর রিলিজ হলো
> [azd 1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
> এই রিলিজে পরিবেশ প্রতিস্থাপনের নিয়ম বদলানো হয়েছে, যাতে উদ্ধৃতিচিহ্ন, ব্যাকস্ল্যাশ,
> এবং Bicep-এ নতুন লাইন/Terraform প্যারামিটারে অক্ষুণ্ণ থাকে। বিদ্যমান পাইপলাইনগুলো আবার চালিয়ে
> `azd pipeline config` তৈরি হওয়া পরিবর্তনগুলো পর্যালোচনা করুন। নতুন
> `azd infra generate` এক্সটেনশন-প্রোভাইডার সমর্থন এখনো **প্রিভিউ পর্যায়ে রয়েছে**.
> কী সত্যিই [যাচাই করা হয়েছে](examples/VALIDATION.md) তা জানতে
> নমুনা যাচাইয়ের নথি দেখুন; রিলিজ পর্যালোচনা সফল ক্লাউড ডিপ্লয়মেন্টের প্রমাণ নয়।

### ডিসেম্বরের নমুনা যাচাই আপনার শেখার জন্য কী বোঝায়

শুরু করুন [চারটি স্থানীয় অ্যাপ্লিকেশন নমুনা](examples/README.md)দিয়ে, যেগুলোর
Azure-ভিত্তিক যাচাইয়ের প্রমাণ তারিখসহ নথিভুক্ত আছে। Retail inventory এবং embedding কলও
সফল হয়েছে, তবে সম্পূর্ণ বহু-অঞ্চলবিশিষ্ট retail ডিপ্লয়মেন্ট এখনো আটকে আছে;
এর কনটেইনারগুলো কেবল স্থানধারক, কার্যকর বহু-এজেন্ট অ্যাপ্লিকেশন নয়।

সম্পূর্ণ Bookworm [ডেভ-কনটেইনার ইমেজ](docs/chapter-01-foundation/dev-containers.md)
তৈরি হয়। যাচাই নেটওয়ার্কে ডিফল্ট post-create ধাপে পাবলিক PyPI TLS ত্রুটি দেখা দিয়েছিল;
সুস্পষ্টভাবে নির্দিষ্ট করা সার্টিফিকেট-যাচাইকৃত মিরর দিয়ে সেটআপ সম্পন্ন হয়েছে। দশটি পিন করা
বাহ্যিক রিপোজিটরির মধ্যে ২০টি কম্পোনেন্ট বিল্ড/পরীক্ষার ১১টি যাচাই সম্পন্ন হয়েছে এবং নয়টি
এখনো আটকে আছে। এই ফলাফলগুলো বাহ্যিক Azure ডিপ্লয়মেন্টের সত্যতা প্রত্যয়ন করে না।
ব্যবহার করুন [অধ্যয়ন নির্দেশিকা](resources/study-guide.md) অনুশীলনের পথের জন্য এবং
[যাচাইয়ের নথি](examples/VALIDATION.md) সুনির্দিষ্ট প্রমাণ ও সীমাবদ্ধতার জন্য।

> 📌 **Foundry GA আপডেট (2026-11-09):** ঘোষণা অনুযায়ী, **`microsoft.foundry` 1.0 বান্ডলটি এখন সাধারণভাবে উপলভ্য**, যা ঘোষণা করা হয়েছে [৫ নভেম্বর, ২০২৬](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)। ব্যবহার করুন **`azd >= 1.37.0`** এবং এটি ইনস্টল করুন `azd ext install microsoft.foundry`। অনুসরণ করুন [হোস্টেড-এজেন্ট নির্দেশিকা](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) সেটআপ, স্থানীয় পরীক্ষা এবং ডিপ্লয়মেন্টের জন্য। এই আপডেট প্রকাশিত নির্দেশিকার ওপর ভিত্তি করে, সরাসরি Azure ডিপ্লয়মেন্টের ওপর নয়; বান্ডল GA হওয়ার অর্থ এই নয় যে প্রতিটি ঐচ্ছিক বৈশিষ্ট্য, এক্সটেনশন বা SDK সাধারণভাবে উপলভ্য।

Azure Developer CLI সমর্থিত হোস্ট, টেমপ্লেট ও এক্সটেনশনের মাধ্যমে ওয়েব অ্যাপ, API এবং AI এজেন্টসহ বিভিন্ন ধরনের অ্যাপ্লিকেশন সমর্থন করে।

আপনার জন্য এর অর্থ হলো:

- **Foundry ডেভেলপমেন্টের জন্য GA বান্ডল.** `microsoft.foundry` এতে এজেন্ট, প্রজেক্ট এবং Agent Inspector-সহ সাতটি মূল এক্সটেনশন ইনস্টল হয়। এজেন্টের কোড ও ডিপ্লয়মেন্ট সেটিংস একসঙ্গে থাকে `azure.yaml`.
- **প্রথমে স্থানীয়ভাবে পরীক্ষা করুন, তারপর আপনার কোড ডিপ্লয় করুন.** ব্যবহার করুন `azd ai agent init --deploy-mode code`, `azd provision`এবং `azd ai agent run` স্থানীয় অনুরোধ ও প্রতিক্রিয়া পরীক্ষা করতে। এরপর ব্যবহার করুন `azd deploy` Foundry-তে দূরবর্তী বিল্ডের জন্য, স্থানীয়ভাবে কনটেইনার বিল্ড ছাড়াই।
- **গুণমান আলাদাভাবে পরিমাপ করুন.** ইনস্টল করুন **`azure.ai.evaluations`** জন্য `azd ai eval generate`, `init`এবং `run start`; এটি বান্ডলে অন্তর্ভুক্ত নয়। পর্যালোচনা করা ডেটাসেট ও রুব্রিক আপনার কোডের সঙ্গে রাখুন। পুরোনো প্রজেক্টের ক্ষেত্রে অনুসরণ করুন [মূল্যায়ন ও অপ্টিমাইজেশন মাইগ্রেশন নির্দেশিকা](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **CI/CD-তে কনফিগারেশন পুনর্ব্যবহার করুন.** সফল `azd up`এর পর `azd pipeline config`একটি পাইপলাইন কনফিগার করুন। রানারে বান্ডলটি ইনস্টল করুন এবং তৈরি হওয়া প্রমাণীকরণ ও পরিবেশ সেটিংস সংরক্ষণ করুন।
- **প্রতিদিনের কাজ আরও সহজ.** সাম্প্রতিক রিলিজে `azd init` আইডেমপোটেন্ট (আবার চালানো নিরাপদ)করা হয়েছে, `azd auth login` পুরোনো টোকেন স্বয়ংক্রিয়ভাবে পরিষ্কার করা হয়েছে এবং যোগ করা হয়েছে একটি সহজবোধ্য `azd tool` প্রথমবার চালুর সেটআপ প্রম্পট।
- **মূল কর্মপ্রবাহ বদলায়নি.** আপনি টু-ডু অ্যাপ, মাইক্রোসার্ভিস বা বহু-এজেন্ট AI সমাধান ডিপ্লয় করুন না কেন, কমান্ডগুলো একই।

> **Aspire ব্যবহারকারীদের জন্য দ্রষ্টব্য:** Microsoft এখন পণ্যটিকে শুধু **Aspire** ((আগে “.NET Aspire” নামে পরিচিত))বলে উল্লেখ করে। azd-এর Aspire সমর্থন অপরিবর্তিত—শুধু নামটি বদলেছে।

আপনি আগে azd ব্যবহার করে থাকলে, AI সমর্থন হলো স্বাভাবিক সম্প্রসারণ—আলাদা কোনো টুল বা উন্নত স্তর নয়। নতুন করে শুরু করলে, আপনি এমন একটি কর্মপ্রবাহ শিখবেন যা সবকিছুর ক্ষেত্রেই কাজ করে।

---

## 🚀 Azure Developer CLI কী (azd)?

**Azure Developer CLI (azd)** হলো ডেভেলপারদের জন্য সহজে ব্যবহারযোগ্য একটি কমান্ড-লাইন টুল, যা Azure-এ অ্যাপ্লিকেশন ডিপ্লয় করা সহজ করে। হাতে করে কয়েক ডজন Azure রিসোর্স তৈরি ও সংযুক্ত করার বদলে, একটি কমান্ডেই সম্পূর্ণ অ্যাপ্লিকেশন ডিপ্লয় করতে পারেন।

### এর জাদু `azd up`

```bash
# This single command does everything:
# ✅ Creates all Azure resources  
# ✅ Configures networking and security
# ✅ Builds your application code
# ✅ Deploys to Azure
# ✅ Gives you a working URL
azd up
```

টেমপ্লেটটি অ্যাপ্লিকেশন ও অবকাঠামোর কনফিগারেশন সরবরাহ করে। সফল ডিপ্লয়মেন্টের জন্য এখনো দরকার সমর্থিত সার্ভিস/ও মডেল, পর্যাপ্ত কোটা ও অনুমতি, সঠিক ইনপুট এবং ডিপ্লয় করা অ্যাপ্লিকেশন যাচাই। `azd up` কোনো টেমপ্লেটকে স্বয়ংক্রিয়ভাবে নিরাপদ, অনুবর্তী বা প্রোডাকশন-প্রস্তুত করে তোলে না।

---

## ❓ Azure Developer CLI ও Azure CLI: পার্থক্য কী?

নবীনরা সবচেয়ে বেশি যে প্রশ্নটি করেন, এটি সেটি। সহজ উত্তরটি হলো:

| বৈশিষ্ট্য | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| **উদ্দেশ্য** | পৃথক Azure রিসোর্স পরিচালনা | সম্পূর্ণ অ্যাপ্লিকেশন ডিপ্লয় |
| **দৃষ্টিভঙ্গি** | অবকাঠামোকেন্দ্রিক | অ্যাপ্লিকেশনকেন্দ্রিক |
| **উদাহরণ** | `az webapp create --name myapp...` | `azd up` |
| **শেখার বাধা** | Azure সার্ভিসগুলো জানতে হবে | শুধু নিজের অ্যাপ সম্পর্কে জানলেই চলবে |
| **সবচেয়ে উপযোগী** | DevOps, অবকাঠামো | ডেভেলপার, প্রোটোটাইপ তৈরি |

### সহজ উপমা

- **Azure CLI** বাড়ি বানানোর সব সরঞ্জাম—হাতুড়ি, করাত, পেরেক—থাকার মতো। যেকোনো কিছু বানাতে পারবেন, তবে নির্মাণকাজ সম্পর্কে জানতে হবে।
- **Azure Developer CLI** ঠিকাদার নিয়োগ করার মতো—আপনি কী চান তা বলবেন, আর তারা নির্মাণের কাজ সামলাবে।

### কোনটি কখন ব্যবহার করবেন

| পরিস্থিতি | এটি ব্যবহার করুন |
|----------|----------|
| “আমি দ্রুত আমার ওয়েব অ্যাপ ডিপ্লয় করতে চাই” | `azd up` |
| “আমার শুধু একটি স্টোরেজ অ্যাকাউন্ট তৈরি করা দরকার” | `az storage account create` |
| “আমি একটি সম্পূর্ণ AI অ্যাপ্লিকেশন তৈরি করছি” | `azd init --template azure-search-openai-demo` |
| “আমার একটি নির্দিষ্ট Azure রিসোর্সের ত্রুটি খুঁজে বের করতে হবে” | `az resource show` |
| “আমি আমার কনফিগার করা প্রোডাকশন পরিবেশে ডিপ্লয় করতে চাই” | এর আগে কনফিগারেশন, অ্যাক্সেস, খরচ এবং পরিচালনাগত শর্তগুলো পর্যালোচনা করুন `azd up --environment production` |

### এগুলো একসঙ্গে কাজ করে!

AZD এবং Azure CLI-এর প্রমাণীকরণ ও কনফিগারেশন আলাদা। AZD-এর জন্য ব্যবহার করুন `azd auth login` এবং `az login` যখন কোনো হুক বা ডায়াগনস্টিক কমান্ডে স্পষ্টভাবে Azure CLI প্রয়োজন হয়। আপনি দুটিই ব্যবহার করতে পারেন:
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 Awesome AZD-তে টেমপ্লেট খুঁজুন

শূন্য থেকে শুরু করবেন না! **Awesome AZD** হলো কমিউনিটির তৈরি, সঙ্গে সঙ্গে ডিপ্লয় করার উপযোগী টেমপ্লেটের সংগ্রহ:

| রিসোর্স | বিবরণ |
|----------|-------------|
| 🔗 [**Awesome AZD গ্যালারি**](https://azure.github.io/awesome-azd/) | এক ক্লিকেই ডিপ্লয় করা যায় এমন ২০০টিরও বেশি টেমপ্লেট দেখুন |
| 🔗 [**একটি টেমপ্লেট জমা দিন**](https://github.com/Azure/awesome-azd/issues) | কমিউনিটিতে আপনার নিজের টেমপ্লেট অবদান রাখুন |
| 🔗 [**GitHub রিপোজিটরি**](https://github.com/Azure/awesome-azd) | স্টার দিন এবং সোর্স দেখুন |

### Awesome AZD-এর জনপ্রিয় AI টেমপ্লেট

প্রতিটি টেমপ্লেট তার নিজস্ব ফাঁকা ডিরেক্টরিতে বেছে নিন; নিচের কমান্ডগুলো বিকল্প। শেষে থাকা `.` চিহ্নটি ওই ডিরেক্টরি ইনিশিয়ালাইজ করে।

```bash
# RAG Chat with Microsoft Foundry Models + AI Search
azd init --template azure-search-openai-demo .

# Quick AI Chat Application
azd init --template openai-chat-app-quickstart .

# AI Agents with Foundry Agents
azd init --template get-started-with-ai-agents .
```

---

## 🎯 ৩ ধাপে শুরু করুন

শুরু করার আগে, ডিপ্লয় করতে চাওয়া টেমপ্লেটের জন্য আপনার মেশিন প্রস্তুত আছে কি না নিশ্চিত করুন:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

প্রয়োজনীয় কোনো যাচাই ব্যর্থ হলে, দ্রুত শুরু করার আগে সেটি ঠিক করুন।

### ধাপ ১: AZD ইনস্টল করুন (২ মিনিট)

**Windows:**
```powershell
winget install microsoft.azd
```

**macOS:**
```bash
brew tap azure/azd && brew install azd
```

**Linux:**
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

### ধাপ ২: AZD-এর জন্য প্রমাণীকরণ করুন

```bash
# Optional if you plan to use Azure CLI commands directly in this course
az login

# Required for AZD workflows
azd auth login
```

কোনটি আপনার প্রয়োজন তা নিশ্চিত না হলে, সম্পূর্ণ সেটআপ প্রক্রিয়া অনুসরণ করুন [ইনস্টলেশন ও সেটআপ](docs/chapter-01-foundation/installation.md#authentication-setup).

### ধাপ ৩: আপনার প্রথম অ্যাপ ডিপ্লয় করুন

```bash
# From a checkout of this repository; Docker must be running
cd examples/container-app/simple-flask-api

# Review and create the sample's resources
azd up

# Verify the deployed application
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

প্রত্যাশিত ফল: HTTP 200 এবং `"status": "healthy"`. ডিপ্লয়মেন্ট সম্পন্ন হওয়ার বার্তা
একা অ্যাপ্লিকেশনটি কাজ করছে—এর প্রমাণ নয়। পুরোনো `todo-nodejs-mongo`
টেমপ্লেটটি সংরক্ষণাগারে রাখা হয়েছে; এই দ্রুত শুরু নির্দেশিকার জন্য রক্ষণাবেক্ষণ করা স্থানীয় নমুনাটি ব্যবহার করুন।

### পরিষ্কার করুন (ভুলবেন না!)

```bash
# Review the resources before confirming their removal
azd down
```

নির্বাচিত নমুনা ডিরেক্টরি থেকে পরিষ্কারের কাজ চালান এবং নিশ্চিত করার আগে সঠিক পরিবেশ
ও রিসোর্স গ্রুপ পর্যালোচনা করুন। Azure-এ অপসারণ যাচাই করুন; মুছে ফেলার অনুরোধ জমা দেওয়া মানেই
মুছে ফেলা সম্পন্ন হওয়া নয়। পুনর্ব্যবহৃত Foundry রিসোর্স এবং retail ARM
ডিপ্লয়মেন্টের জন্য আলাদাভাবে [পরিষ্কারের পর্যালোচনা](examples/README.md#cleanup).
ক্রেডেনশিয়াল, ব্যক্তিগত অ্যাকাউন্টের/রিসোর্স শনাক্তকারী এবং পরিবেশের ডাম্প
কমিট, ইস্যু এবং পুল রিকোয়েস্টে রাখবেন না।

---

## 📚 এই কোর্সটি কীভাবে ব্যবহার করবেন

এই কোর্সটি তৈরি করা হয়েছে **ধাপে ধাপে শেখার জন্য** —আপনার স্বাচ্ছন্দ্য অনুযায়ী শুরু করুন এবং ক্রমে এগিয়ে যান:

| আপনার অভিজ্ঞতা | এখান থেকে শুরু করুন |
|-----------------|------------|
| **Azure-এ একেবারেই নতুন** | [অধ্যায় ১: ভিত্তি](#-chapter-1-foundation--quick-start) |
| **Azure জানেন, AZD-তে নতুন** | [অধ্যায় ১: ভিত্তি](#-chapter-1-foundation--quick-start) |
| **AI অ্যাপ ডিপ্লয় করতে চান** | [অধ্যায় ২: AI-প্রথম ডেভেলপমেন্ট](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| **হাতে-কলমে অনুশীলন চান** | [🎓 ইন্টারেক্টিভ ওয়ার্কশপ](workshop/README.md) —৩–৪ ঘণ্টার নির্দেশিত ল্যাব |
| **প্রোডাকশনের প্যাটার্ন দরকার** | [অধ্যায় ৮: প্রোডাকশন ও এন্টারপ্রাইজ](#-chapter-8-production--enterprise-patterns) |

### দ্রুত সেটআপ

1. **এই রিপোজিটরিটি ফর্ক করুন**: [![GitHub ফর্ক](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. **ক্লোন করুন**: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. **সহায়তা নিন**: [Azure Discord কমিউনিটি](https://discord.com/invite/ByRwuEEgH4)

> **স্থানীয়ভাবে ক্লোন করতে চান??**

> এই রিপোজিটরিতে ৫০টিরও বেশি ভাষার অনুবাদ রয়েছে, যা ডাউনলোডের আকার উল্লেখযোগ্যভাবে বাড়িয়ে দেয়। অনুবাদ ছাড়া ক্লোন করতে sparse checkout ব্যবহার করুন:
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> এতে অনেক দ্রুত ডাউনলোডের মাধ্যমে কোর্সটি সম্পন্ন করার জন্য প্রয়োজনীয় সবকিছু পেয়ে যাবেন।


## কোর্সের সারসংক্ষেপ

Azure Developer CLI (azd) আয়ত্ত করুন—ধাপে ধাপে শেখার জন্য সাজানো অধ্যায়গুলোর মাধ্যমে। **Microsoft Foundry ইন্টিগ্রেশনের মাধ্যমে AI অ্যাপ্লিকেশন ডিপ্লয়মেন্টে বিশেষ গুরুত্ব দেওয়া হয়েছে.**

### আধুনিক ডেভেলপারদের জন্য এই কোর্সটি কেন অপরিহার্য

AI ওয়ার্কলোড ডিপ্লয় করা ডেভেলপারদের সাধারণত এসব বিষয়ে নির্দেশনা দরকার হয়:
- জটিল বহু-পরিষেবা AI আর্কিটেকচার
- প্রোডাকশনে AI ডিপ্লয় করার সর্বোত্তম পদ্ধতি  
- Azure AI পরিষেবার ইন্টিগ্রেশন ও কনফিগারেশন
- AI ওয়ার্কলোডের খরচ অপ্টিমাইজ করা
- AI-নির্দিষ্ট ডিপ্লয়মেন্ট সমস্যার সমাধান

### শেখার উদ্দেশ্য

এই কাঠামোবদ্ধ কোর্সটি সম্পন্ন করলে আপনি:
- **AZD-এর মৌলিক বিষয় আয়ত্ত করবেন**: মূল ধারণা, ইনস্টলেশন ও কনফিগারেশন
- **AI অ্যাপ্লিকেশন ডিপ্লয় করবেন**: Microsoft Foundry পরিষেবার সঙ্গে AZD ব্যবহার করবেন
- **Infrastructure as Code বাস্তবায়ন করবেন**: Bicep টেমপ্লেট দিয়ে Azure রিসোর্স পরিচালনা করবেন
- **ডিপ্লয়মেন্টের সমস্যা সমাধান করবেন**: সাধারণ সমস্যা সমাধান করবেন এবং ত্রুটি ডিবাগ করবেন
- **প্রোডাকশনের জন্য অপ্টিমাইজ করবেন**: নিরাপত্তা, স্কেলিং, মনিটরিং ও খরচ ব্যবস্থাপনা
- **মাল্টি-এজেন্ট সমাধান তৈরি করবেন**: জটিল AI আর্কিটেকচার ডিপ্লয় করবেন

## শুরু করার আগে: অ্যাকাউন্ট, অ্যাক্সেস ও পূর্বধারণা

অধ্যায় ১ শুরু করার আগে নিশ্চিত করুন যে নিচের বিষয়গুলো প্রস্তুত আছে। এই নির্দেশিকার পরের ইনস্টলেশন ধাপগুলো ধরে নেয় যে এই মৌলিক বিষয়গুলো আগে থেকেই সম্পন্ন হয়েছে।

- **একটি Azure সাবস্ক্রিপশন**: কর্মস্থলের বিদ্যমান সাবস্ক্রিপশন বা নিজের অ্যাকাউন্ট ব্যবহার করতে পারেন, অথবা শুরু করার জন্য [বিনামূল্যের ট্রায়াল](https://aka.ms/azurefreetrial) তৈরি করতে পারেন।
- **Azure রিসোর্স তৈরি করার অনুমতি**: বেশিরভাগ অনুশীলনের জন্য আপনার অন্তত **Contributor** অ্যাক্সেস থাকা উচিত লক্ষ্য সাবস্ক্রিপশন বা রিসোর্স গ্রুপে। কিছু অধ্যায়ে রিসোর্স গ্রুপ, ম্যানেজড আইডেন্টিটি এবং RBAC অ্যাসাইনমেন্ট তৈরি করার অনুমতিও থাকতে পারে।
- [**একটি GitHub অ্যাকাউন্ট**](https://github.com): রিপোজিটরিটি ফর্ক করা, নিজের পরিবর্তনগুলো ট্র্যাক করা এবং ওয়ার্কশপের জন্য GitHub Codespaces ব্যবহারে এটি কাজে লাগবে।
- **টেমপ্লেট চালানোর পূর্বশর্ত**: কিছু টেমপ্লেটের জন্য Node.js, Python, Java বা Docker-এর মতো স্থানীয় টুল দরকার। অনুপস্থিত টুলগুলো আগেই শনাক্ত করতে শুরু করার আগে সেটআপ ভ্যালিডেটর চালান।
- **টার্মিনাল ব্যবহারে প্রাথমিক পরিচিতি**: বিশেষজ্ঞ হওয়ার দরকার নেই, তবে এ ধরনের কমান্ড চালাতে স্বচ্ছন্দ হওয়া উচিত `git clone`, `azd auth login`এবং `azd up`.

> **এন্টারপ্রাইজ সাবস্ক্রিপশনে কাজ করছেন?**
> আপনার Azure পরিবেশ কোনো প্রশাসক পরিচালনা করলে, যে সাবস্ক্রিপশন বা রিসোর্স গ্রুপ ব্যবহার করার পরিকল্পনা করছেন সেখানে রিসোর্স ডিপ্লয় করতে পারবেন কি না আগে নিশ্চিত করুন। না পারলে, শুরু করার আগে স্যান্ডবক্স সাবস্ক্রিপশন বা Contributor অ্যাক্সেসের জন্য অনুরোধ করুন।

> **Azure-এ নতুন?**
> এখান থেকে নিজের Azure ট্রায়াল বা পে-অ্যাজ-ইউ-গো সাবস্ক্রিপশন শুরু করুন: https://aka.ms/azurefreetrial যাতে টেন্যান্ট-স্তরের অনুমোদনের অপেক্ষা না করে শুরু থেকে শেষ পর্যন্ত অনুশীলনগুলো সম্পন্ন করতে পারেন।

## 🗺️ কোর্সের মানচিত্র: অধ্যায় অনুযায়ী দ্রুত নেভিগেশন

প্রতিটি অধ্যায়ে শেখার উদ্দেশ্য, দ্রুত শুরু নির্দেশিকা এবং অনুশীলনসহ আলাদা README রয়েছে:

| অধ্যায় | বিষয় | পাঠ | সময়কাল | জটিলতা |
|---------|-------|---------|----------|------------|
| **[অধ্যায় ১: ভিত্তি](docs/chapter-01-foundation/README.md)** | শুরু করা | [AZD-এর মৌলিক বিষয়](docs/chapter-01-foundation/azd-basics.md) &#124; [ইনস্টলেশন](docs/chapter-01-foundation/installation.md) &#124; [প্রথম প্রজেক্ট](docs/chapter-01-foundation/first-project.md) | ৩০–৪৫ মিনিট | ⭐ |
| **[অধ্যায় ২: AI ডেভেলপমেন্ট](docs/chapter-02-ai-development/README.md)** | AI-প্রথম অ্যাপ | [Foundry ইন্টিগ্রেশন](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [AI এজেন্ট](docs/chapter-02-ai-development/agents.md) &#124; [মডেল ডিপ্লয়মেন্ট](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [ওয়ার্কশপ](docs/chapter-02-ai-development/ai-workshop-lab.md) | ১–২ ঘণ্টা | ⭐⭐ |
| **[অধ্যায় ৩: কনফিগারেশন](docs/chapter-03-configuration/README.md)** | প্রমাণীকরণ ও নিরাপত্তা | [কনফিগারেশন](docs/chapter-03-configuration/configuration.md) &#124; [প্রমাণীকরণ ও নিরাপত্তা](docs/chapter-03-configuration/authsecurity.md) | ৪৫–৬০ মিনিট | ⭐⭐ |
| **[অধ্যায় ৪: অবকাঠামো](docs/chapter-04-infrastructure/README.md)** | IaC ও ডিপ্লয়মেন্ট | [ডিপ্লয়মেন্ট নির্দেশিকা](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [প্রভিশনিং](docs/chapter-04-infrastructure/provisioning.md) | ১–১.৫ ঘণ্টা | ⭐⭐⭐ |
| **[অধ্যায় ৫: মাল্টি-এজেন্ট](docs/chapter-05-multi-agent/README.md)** | AI এজেন্ট সমাধান | [রিটেইল পরিস্থিতি](examples/retail-scenario.md) &#124; [সমন্বয়ের প্যাটার্ন](docs/chapter-06-pre-deployment/coordination-patterns.md) | ২–৩ ঘণ্টা | ⭐⭐⭐⭐ |
| **[অধ্যায় ৬: ডিপ্লয়মেন্ট-পূর্ব প্রস্তুতি](docs/chapter-06-pre-deployment/README.md)** | পরিকল্পনা ও যাচাই | [প্রি-ফ্লাইট পরীক্ষা](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [ক্যাপাসিটি পরিকল্পনা](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [SKU নির্বাচন](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [App Insights](docs/chapter-06-pre-deployment/application-insights.md) | ১ ঘণ্টা | ⭐⭐ |
| **[অধ্যায় ৭: সমস্যা সমাধান](docs/chapter-07-troubleshooting/README.md)** | ডিবাগ ও সংশোধন | [সাধারণ সমস্যা](docs/chapter-07-troubleshooting/common-issues.md) &#124; [ডিবাগিং](docs/chapter-07-troubleshooting/debugging.md) &#124; [AI-সংক্রান্ত সমস্যা](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | ১–১.৫ ঘণ্টা | ⭐⭐ |
| **[অধ্যায় ৮: প্রোডাকশন](docs/chapter-08-production/README.md)** | এন্টারপ্রাইজ প্যাটার্ন | [প্রোডাকশনের পদ্ধতি](docs/chapter-08-production/production-ai-practices.md) | ২–৩ ঘণ্টা | ⭐⭐⭐⭐ |
| **[🎓 ওয়ার্কশপ](workshop/README.md)** | হাতে-কলমে ল্যাব | [ভূমিকা](workshop/docs/instructions/0-Introduction.md) &#124; [নির্বাচন](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [যাচাই](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [বিশ্লেষণ](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [কনফিগারেশন](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [কাস্টমাইজেশন](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [সম্পদ অপসারণ](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [সমাপ্তি](workshop/docs/instructions/7-Wrap-up.md) | ৩–৪ ঘণ্টা | ⭐⭐ |

**কোর্সের মোট সময়কাল:** ~১০–১৪ ঘণ্টা | **দক্ষতার অগ্রগতি:** শিক্ষানবিশ → প্রোডাকশনের জন্য প্রস্তুত

---

## 📚 শেখার অধ্যায়গুলো

*অভিজ্ঞতার স্তর ও লক্ষ্য অনুযায়ী শেখার পথ বেছে নিন*

### 🚀 অধ্যায় ১: ভিত্তি ও দ্রুত শুরু
**পূর্বশর্ত**: Azure সাবস্ক্রিপশন, কমান্ড লাইনের প্রাথমিক জ্ঞান  
**সময়কাল**: ৩০–৪৫ মিনিট  
**জটিলতা**: ⭐

#### যা শিখবেন
- Azure Developer CLI-এর মৌলিক ধারণা বোঝা
- আপনার প্ল্যাটফর্মে AZD ইনস্টল করা
- আপনার প্রথম সফল ডিপ্লয়মেন্ট

#### শেখার উপকরণ
- **🎯 এখান থেকে শুরু করুন**: [Azure Developer CLI কী?](#-what-is-azure-developer-cli-azd)
- **📖 তত্ত্ব**: [AZD-এর মৌলিক বিষয়](docs/chapter-01-foundation/azd-basics.md) —মূল ধারণা ও পরিভাষা
- **⚙️ সেটআপ**: [ইনস্টলেশন ও সেটআপ](docs/chapter-01-foundation/installation.md) —প্ল্যাটফর্মভিত্তিক নির্দেশিকা
- **🛠️ হাতে-কলমে**: [আপনার প্রথম প্রজেক্ট](docs/chapter-01-foundation/first-project.md) —ধাপে ধাপে টিউটোরিয়াল
- **📋 দ্রুত রেফারেন্স**: [কমান্ডের সংক্ষিপ্ত নির্দেশিকা](resources/cheat-sheet.md)

#### ব্যবহারিক অনুশীলন
```bash
# Quick installation check
azd version

# From a checkout of this repository, with Docker running
cd examples/container-app/simple-flask-api
azd up
```

**💡 অধ্যায় শেষে অর্জন**: AZD ব্যবহার করে Azure-এ একটি সাধারণ ওয়েব অ্যাপ্লিকেশন সফলভাবে ডিপ্লয় করা

**✅ সাফল্য যাচাই:**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd up                  # From the local Flask sample directory
azd show                # Displays deployment information
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
azd down                # Review before confirming cleanup
```

**📊 সময় বিনিয়োগ:** ৩০–৪৫ মিনিট  
**📈 শেষে দক্ষতার স্তর:** স্বাধীনভাবে সাধারণ অ্যাপ্লিকেশন ডিপ্লয় করতে পারবেন

---

### 🤖 অধ্যায় ২: AI-প্রথম ডেভেলপমেন্ট (AI ডেভেলপারদের জন্য সুপারিশ করা হচ্ছে)
**পূর্বশর্ত**: অধ্যায় ১ সম্পন্ন  
**সময়কাল**: ১–২ ঘণ্টা  
**জটিলতা**: ⭐⭐

#### যা শিখবেন
- AZD-এর সঙ্গে Microsoft Foundry ইন্টিগ্রেশন
- AI-চালিত অ্যাপ্লিকেশন ডিপ্লয় করা
- AI পরিষেবার কনফিগারেশন বোঝা

#### শেখার উপকরণ
- **🎯 এখান থেকে শুরু করুন**: [Microsoft Foundry ইন্টিগ্রেশন](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 AI এজেন্ট**: [AI এজেন্ট নির্দেশিকা](docs/chapter-02-ai-development/agents.md) —AZD দিয়ে বুদ্ধিমান এজেন্ট ডিপ্লয় করুন
- **📖 প্যাটার্ন**: [AI মডেল ডিপ্লয়মেন্ট](docs/chapter-02-ai-development/ai-model-deployment.md) —AI মডেল ডিপ্লয় ও পরিচালনা করুন
- **🛠️ ওয়ার্কশপ**: [AI ওয়ার্কশপ ল্যাব](docs/chapter-02-ai-development/ai-workshop-lab.md) —আপনার AI সমাধানগুলোকে AZD-প্রস্তুত করুন
- **🎥 ইন্টারেক্টিভ নির্দেশিকা**: [ওয়ার্কশপের উপকরণ](workshop/README.md) —MkDocs-এর মাধ্যমে ব্রাউজারভিত্তিক শেখা * DevContainer পরিবেশ
- **📋 টেমপ্লেট**: [Microsoft Foundry টেমপ্লেট](#featured-microsoft-foundry-templates)
- **📝 উদাহরণ**: [AZD ডিপ্লয়মেন্টের উদাহরণ](examples/README.md)

#### ব্যবহারিক অনুশীলন
```bash
# Deploy your first AI application
azd init --template azure-search-openai-demo .
azd up

# Try additional AI templates
azd init --template openai-chat-app-quickstart .
azd init --template agent-openai-python-prompty .
```

**💡 অধ্যায় শেষে অর্জন**: RAG সক্ষমতাসহ AI-চালিত চ্যাট অ্যাপ্লিকেশন ডিপ্লয় ও কনফিগার করা

**✅ সাফল্য যাচাই:**
```bash
# After Chapter 2, you should be able to:
azd init --template azure-search-openai-demo .
azd up
# Test the AI chat interface
# Ask questions and get AI-powered responses with sources
# Verify search integration works
azd monitor  # Check Application Insights shows telemetry
azd down --force --purge
```

**📊 সময় বিনিয়োগ:** ১–২ ঘণ্টা  
**📈 শেষে দক্ষতার স্তর:** AI শেখার অ্যাপ্লিকেশন ডিপ্লয় করতে এবং প্রোডাকশনের জন্য প্রস্তুত করতে আরও কী কী দরকার তা শনাক্ত করতে পারবেন
**💰 খরচ সম্পর্কে সচেতনতা:** জানুন $80-150/মাসিক ডেভেলপমেন্ট খরচ, $300-3500/মাসিক প্রোডাকশন খরচ

#### 💰 AI ডিপ্লয়মেন্টের খরচ বিবেচনা

**ডেভেলপমেন্ট পরিবেশ (আনুমানিক $80-150/মাস):**
- Microsoft Foundry মডেল (ব্যবহার অনুযায়ী মূল্য পরিশোধ): $0-50/মাস (টোকেন ব্যবহারের ওপর ভিত্তি করে)
- AI Search (বেসিক স্তর): $75/মাস
- Container Apps (ব্যবহারভিত্তিক): $0-20/মাস
- স্টোরেজ (স্ট্যান্ডার্ড): $1-5/মাস

**প্রোডাকশন পরিবেশ (আনুমানিক $300-3,500+/মাস):**
- Microsoft Foundry মডেল (ধারাবাহিক পারফরম্যান্সের জন্য PTU): $3,000+/মাস অথবা বেশি ব্যবহারে পে-অ্যাজ-ইউ-গো
- AI Search (স্ট্যান্ডার্ড স্তর): $250/মাস
- Container Apps (ডেডিকেটেড): $50-100/মাস
- Application Insights: $5-50/মাস
- স্টোরেজ (প্রিমিয়াম): $10-50/মাস

**💡 খরচ অপ্টিমাইজ করার পরামর্শ:**
- মডেল ইনফারেন্সের মূল্য এবং অ্যাকাউন্টভিত্তিক ক্রেডিট যাচাই করুন; Azure OpenAI-তে সবার জন্য প্রযোজ্য ৫০,০০০ টোকেনের মাসিক বিনামূল্যের সুবিধা নেই
- চালান `azd down` আর প্রয়োজন না হলে রিসোর্স মুছে ফেলতে, নির্বাচিত পরিবেশ পর্যালোচনা করার পর
- ব্যবহারভিত্তিক বিলিং দিয়ে শুরু করুন; শুধু প্রোডাকশনের জন্য PTU-তে উন্নীত করুন
- ব্যবহার করুন `azd provision --preview` পরিকল্পিত অবকাঠামো পরীক্ষা করতে, তারপর Azure Pricing Calculator দিয়ে তৈরি হওয়া রিসোর্সগুলোর মূল্য হিসাব করুন
- অটো-স্কেলিং চালু করুন: কেবল প্রকৃত ব্যবহারের জন্যই অর্থ দিন

**খরচ মনিটরিং:**
```bash
# Inspect planned resources (this does not calculate prices)
azd provision --preview

# Monitor actual costs in Azure Portal
az consumption budget list --resource-group <your-rg>
```

---

### ⚙️ অধ্যায় ৩: কনফিগারেশন ও প্রমাণীকরণ
**পূর্বশর্ত**: অধ্যায় ১ সম্পন্ন  
**সময়কাল**: ৪৫–৬০ মিনিট  
**জটিলতা**: ⭐⭐

#### আপনি যা শিখবেন
- পরিবেশ কনফিগারেশন ও পরিচালনা
- প্রমাণীকরণ ও নিরাপত্তার সেরা অনুশীলন
- রিসোর্সের নামকরণ ও সংগঠন

#### শেখার উপকরণ
- **📖 কনফিগারেশন**: [কনফিগারেশন নির্দেশিকা](docs/chapter-03-configuration/configuration.md) - পরিবেশ সেটআপ
- **🔐 নিরাপত্তা**: [প্রমাণীকরণের ধরন ও পরিচালিত পরিচয়](docs/chapter-03-configuration/authsecurity.md) - প্রমাণীকরণের ধরন
- **📝 উদাহরণ**: [ডেটাবেস অ্যাপের উদাহরণ](examples/database-app/README.md) - AZD ডেটাবেসের উদাহরণ

#### ব্যবহারিক অনুশীলন
- একাধিক পরিবেশ কনফিগার করুন (dev, staging, prod)
- পরিচালিত পরিচয় ব্যবহার করে প্রমাণীকরণ সেট আপ করুন
- পরিবেশভিত্তিক কনফিগারেশন বাস্তবায়ন করুন

**💡 অধ্যায়ের ফলাফল**: যথাযথ প্রমাণীকরণ ও নিরাপত্তাসহ একাধিক পরিবেশ পরিচালনা করুন

---

### 🏗️ অধ্যায় ৪: অবকাঠামো হিসেবে কোড ও স্থাপন
**পূর্বশর্ত**: অধ্যায় ১–৩ সম্পন্ন  
**সময়কাল**: ১–১.৫ ঘণ্টা  
**জটিলতা**: ⭐⭐⭐

#### আপনি যা শিখবেন
- উন্নত স্থাপন পদ্ধতি
- Bicep দিয়ে অবকাঠামো হিসেবে কোড
- রিসোর্স সরবরাহের কৌশল

#### শেখার উপকরণ
- **📖 স্থাপন**: [স্থাপন নির্দেশিকা](docs/chapter-04-infrastructure/deployment-guide.md) - সম্পূর্ণ কার্যপ্রবাহ
- **🏗️ সরবরাহ**: [রিসোর্স সরবরাহ](docs/chapter-04-infrastructure/provisioning.md) - Azure রিসোর্স ব্যবস্থাপনা
- **📝 উদাহরণ**: [Container App-এর উদাহরণ](../../examples/container-app) - কনটেইনারভিত্তিক স্থাপন

#### ব্যবহারিক অনুশীলন
- কাস্টম Bicep টেমপ্লেট তৈরি করুন
- একাধিক পরিষেবার অ্যাপ্লিকেশন স্থাপন করুন
- ব্লু-গ্রিন স্থাপন কৌশল বাস্তবায়ন করুন

**💡 অধ্যায়ের ফলাফল**: কাস্টম অবকাঠামো টেমপ্লেট ব্যবহার করে জটিল, একাধিক পরিষেবার অ্যাপ্লিকেশন স্থাপন করুন

---

### 🎯 অধ্যায় ৫: একাধিক এজেন্টের AI সমাধান (উন্নত)
**পূর্বশর্ত**: অধ্যায় ১–২ সম্পন্ন  
**সময়কাল**: ২–৩ ঘণ্টা  
**জটিলতা**: ⭐⭐⭐⭐

#### আপনি যা শিখবেন
- একাধিক এজেন্টের আর্কিটেকচার প্যাটার্ন
- এজেন্ট অর্কেস্ট্রেশন ও সমন্বয়
- প্রোডাকশনের জন্য প্রস্তুত AI স্থাপন

#### শেখার উপকরণ
- **🤖 বিশেষ নকশা**: [রিটেইল মাল্টি-এজেন্ট সমাধান](examples/retail-scenario.md) - আর্কিটেকচারের নকশা, সম্পূর্ণ অ্যাপ্লিকেশন নয়
- **🛠️ ARM টেমপ্লেট**: [ARM টেমপ্লেট প্যাকেজ](../../examples/retail-multiagent-arm-template) - অবকাঠামোর ভিত্তি; পূর্বশর্ত ও অনুপস্থিত অ্যাপ্লিকেশন উপাদানগুলো পর্যালোচনা করুন
- **📖 আর্কিটেকচার**: [একাধিক এজেন্টের সমন্বয় প্যাটার্ন](docs/chapter-06-pre-deployment/coordination-patterns.md) - প্যাটার্ন

#### ব্যবহারিক অনুশীলন
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 অধ্যায়ের ফলাফল**: একাধিক এজেন্টের নকশা বুঝুন এবং অবকাঠামোর ভিত্তির বাইরে প্রয়োজনীয় বাস্তবায়ন, যাচাইকরণ ও পরিচালনাগত কাজগুলো শনাক্ত করুন

---

### 🔍 অধ্যায় ৬: স্থাপনের আগে যাচাইকরণ ও পরিকল্পনা
**পূর্বশর্ত**: অধ্যায় ৪ সম্পন্ন  
**সময়কাল**: ১ ঘণ্টা  
**জটিলতা**: ⭐⭐

#### আপনি যা শিখবেন
- ধারণক্ষমতা পরিকল্পনা ও রিসোর্স যাচাইকরণ
- SKU নির্বাচনের কৌশল
- প্রি-ফ্লাইট পরীক্ষা ও স্বয়ংক্রিয়করণ

#### শেখার উপকরণ
- **📊 পরিকল্পনা**: [ধারণক্ষমতা পরিকল্পনা](docs/chapter-06-pre-deployment/capacity-planning.md) - রিসোর্স যাচাইকরণ
- **💰 নির্বাচন**: [SKU নির্বাচন](docs/chapter-06-pre-deployment/sku-selection.md) - সাশ্রয়ী বিকল্প
- **✅ যাচাইকরণ**: [প্রি-ফ্লাইট পরীক্ষা](docs/chapter-06-pre-deployment/preflight-checks.md) - স্বয়ংক্রিয় স্ক্রিপ্ট

#### ব্যবহারিক অনুশীলন
- ধারণক্ষমতা যাচাইয়ের স্ক্রিপ্ট চালান
- খরচের কথা বিবেচনা করে SKU নির্বাচন অপ্টিমাইজ করুন
- স্থাপনের আগে স্বয়ংক্রিয় পরীক্ষা বাস্তবায়ন করুন

**💡 অধ্যায়ের ফলাফল**: স্থাপনের আগে তা যাচাই ও অপ্টিমাইজ করুন

---

### 🚨 অধ্যায় ৭: সমস্যা সমাধান ও ডিবাগিং
**পূর্বশর্ত**: যেকোনো স্থাপন-সংক্রান্ত অধ্যায় সম্পন্ন  
**সময়কাল**: ১–১.৫ ঘণ্টা  
**জটিলতা**: ⭐⭐

#### আপনি যা শিখবেন
- পদ্ধতিগত ডিবাগিং পদ্ধতি
- সাধারণ সমস্যা ও সমাধান
- AI-নির্দিষ্ট সমস্যা সমাধান

#### শেখার উপকরণ
- **🔧 সাধারণ সমস্যা**: [সাধারণ সমস্যা](docs/chapter-07-troubleshooting/common-issues.md) - প্রায়শই জিজ্ঞাসিত প্রশ্ন ও সমাধান
- **🕵️ ডিবাগিং**: [ডিবাগিং নির্দেশিকা](docs/chapter-07-troubleshooting/debugging.md) - ধাপে ধাপে কৌশল
- **🤖 AI সমস্যা**: [AI-নির্দিষ্ট সমস্যা সমাধান](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - AI পরিষেবার সমস্যা

#### ব্যবহারিক অনুশীলন
- স্থাপনের ব্যর্থতার কারণ নির্ণয় করুন
- প্রমাণীকরণ-সংক্রান্ত সমস্যা সমাধান করুন
- AI পরিষেবার সংযোগ ডিবাগ করুন

**💡 অধ্যায়ের ফলাফল**: সাধারণ স্থাপন-সংক্রান্ত সমস্যা নিজে নির্ণয় ও সমাধান করুন

---

### 🏢 অধ্যায় ৮: প্রোডাকশন ও এন্টারপ্রাইজ প্যাটার্ন
**পূর্বশর্ত**: অধ্যায় ১–৪ সম্পন্ন  
**সময়কাল**: ২–৩ ঘণ্টা  
**জটিলতা**: ⭐⭐⭐⭐

#### আপনি যা শিখবেন
- প্রোডাকশন স্থাপনের কৌশল
- এন্টারপ্রাইজ নিরাপত্তা প্যাটার্ন
- পর্যবেক্ষণ ও খরচ অপ্টিমাইজেশন

#### শেখার উপকরণ
- **🏭 প্রোডাকশন**: [প্রোডাকশন AI-এর সেরা অনুশীলন](docs/chapter-08-production/production-ai-practices.md) - এন্টারপ্রাইজ প্যাটার্ন
- **📝 উদাহরণ**: [মাইক্রোসার্ভিসের উদাহরণ](../../examples/microservices) - জটিল আর্কিটেকচার
- **📊 পর্যবেক্ষণ**: [Application Insights ইন্টিগ্রেশন](docs/chapter-06-pre-deployment/application-insights.md) - পর্যবেক্ষণ

#### ব্যবহারিক অনুশীলন
- এন্টারপ্রাইজ নিরাপত্তা প্যাটার্ন বাস্তবায়ন করুন
- সমন্বিত পর্যবেক্ষণ ব্যবস্থা সেট আপ করুন
- যথাযথ পরিচালনব্যবস্থাসহ প্রোডাকশনে স্থাপন করুন

**💡 অধ্যায়ের ফলাফল**: প্রোডাকশনের সম্পূর্ণ সক্ষমতাসহ এন্টারপ্রাইজ-প্রস্তুত অ্যাপ্লিকেশন স্থাপন করুন

---

## 🎓 কর্মশালার সারসংক্ষেপ: হাতে-কলমে শেখার অভিজ্ঞতা

> **⚠️ কর্মশালার অবস্থা: উন্নয়ন চলছে**  
> কর্মশালার উপকরণ বর্তমানে তৈরি ও পরিমার্জন করা হচ্ছে। মূল মডিউলগুলো কার্যকর, তবে কিছু উন্নত অংশ অসম্পূর্ণ। আমরা সব বিষয়বস্তু সম্পন্ন করার জন্য সক্রিয়ভাবে কাজ করছি। [অগ্রগতি দেখুন →](workshop/README.md)

### ইন্টারঅ্যাকটিভ কর্মশালার উপকরণ
**ব্রাউজারভিত্তিক সরঞ্জাম ও নির্দেশিত অনুশীলনের মাধ্যমে হাতে-কলমে শেখার পূর্ণাঙ্গ অভিজ্ঞতা**

আমাদের কর্মশালার উপকরণগুলো একটি সুশৃঙ্খল, ইন্টারঅ্যাকটিভ শেখার অভিজ্ঞতা দেয়, যা উপরের অধ্যায়ভিত্তিক পাঠ্যক্রমের পরিপূরক। কর্মশালাটি নিজের গতিতে শেখা এবং প্রশিক্ষকের পরিচালনায়—উভয় ধরনের সেশনের জন্য তৈরি।

#### 🛠️ কর্মশালার বৈশিষ্ট্য
- **ব্রাউজারভিত্তিক ইন্টারফেস**: অনুসন্ধান, কপি ও থিম বৈশিষ্ট্যসহ MkDocs-চালিত সম্পূর্ণ কর্মশালা
- **GitHub Codespaces ইন্টিগ্রেশন**: এক ক্লিকেই ডেভেলপমেন্ট পরিবেশ সেটআপ
- **সুশৃঙ্খল শেখার পথ**: ৮টি মডিউলভিত্তিক নির্দেশিত অনুশীলন (মোট ৩–৪ ঘণ্টা)
- **ধাপে ধাপে পদ্ধতি**: পরিচিতি → নির্বাচন → যাচাইকরণ → বিশ্লেষণ → কনফিগারেশন → কাস্টমাইজেশন → অপসারণ → সমাপ্তি
- **ইন্টারঅ্যাকটিভ DevContainer পরিবেশ**: আগে থেকেই কনফিগার করা সরঞ্জাম ও নির্ভরতা

#### 📚 কর্মশালার মডিউল বিন্যাস
কর্মশালাটি অনুসরণ করে **৮-মডিউলের ধাপে ধাপে পদ্ধতি** যা আপনাকে অনুসন্ধান থেকে স্থাপনে দক্ষতা অর্জন পর্যন্ত নিয়ে যাবে:

| মডিউল | বিষয় | আপনি যা করবেন | সময়কাল |
|--------|-------|----------------|----------|
| **০. পরিচিতি** | কর্মশালার সারসংক্ষেপ | শেখার উদ্দেশ্য, পূর্বশর্ত ও কর্মশালার কাঠামো বুঝুন | ১৫ মিনিট |
| **১. নির্বাচন** | টেমপ্লেট খোঁজা | AZD টেমপ্লেট খুঁজে দেখুন এবং আপনার পরিস্থিতির জন্য উপযুক্ত AI টেমপ্লেট বেছে নিন | ২০ মিনিট |
| **২. যাচাইকরণ** | স্থাপন ও যাচাই | টেমপ্লেটটি স্থাপন করুন `azd up` এবং অবকাঠামো ঠিকভাবে কাজ করছে কি না যাচাই করুন | ৩০ মিনিট |
| **৩. বিশ্লেষণ** | কাঠামো বুঝুন | টেমপ্লেটের আর্কিটেকচার, Bicep ফাইল ও কোডের বিন্যাস খতিয়ে দেখতে GitHub Copilot ব্যবহার করুন | ৩০ মিনিট |
| **৪. কনফিগারেশন** | azure.yaml-এর বিস্তারিত | দক্ষতা অর্জন করুন `azure.yaml` কনফিগারেশন, লাইফসাইকেল হুক ও পরিবেশ ভেরিয়েবল | ৩০ মিনিট |
| **৫. কাস্টমাইজেশন** | নিজের মতো করে নিন | AI Search, ট্রেসিং ও মূল্যায়ন সক্রিয় করুন এবং আপনার পরিস্থিতির জন্য কাস্টমাইজ করুন | ৪৫ মিনিট |
| **৬. অপসারণ** | পরিষ্কার করুন | নিরাপদে রিসোর্সের বরাদ্দ বাতিল করুন `azd down --purge` | ১৫ মিনিট |
| **৭. সমাপ্তি** | পরবর্তী পদক্ষেপ | অর্জন ও মূল ধারণাগুলো পর্যালোচনা করুন এবং শেখার যাত্রা চালিয়ে যান | ১৫ মিনিট |

**কর্মশালার ধাপসমূহ:**
```
Introduction → Selection → Validation → Deconstruction → Configuration → Customization → Teardown → Wrap-up
     ↓            ↓           ↓              ↓               ↓              ↓            ↓           ↓
  Overview    Find the     Deploy &      Explore        Master         Customize     Clean up    Review &
             right        verify        code &        azure.yaml      for your      resources   next steps
             template                   structure                     scenario
```

#### 🚀 কর্মশালা শুরু করুন
```bash
# Option 1: GitHub Codespaces (Recommended)
# Click "Code" → "Create codespace on main" in the repository

# Option 2: Local Development
git clone https://github.com/microsoft/azd-for-beginners.git
cd azd-for-beginners/workshop
# Follow the setup instructions in workshop/README.md
```

#### 🎯 কর্মশালা শেষে অর্জিত জ্ঞান
কর্মশালা সম্পন্ন করার পর অংশগ্রহণকারীরা:
- **প্রোডাকশন AI অ্যাপ্লিকেশন স্থাপন করবেন**: Microsoft Foundry পরিষেবার সঙ্গে AZD ব্যবহার করবেন
- **একাধিক এজেন্টের আর্কিটেকচারে দক্ষ হবেন**: সমন্বিত AI এজেন্ট সমাধান বাস্তবায়ন করবেন
- **নিরাপত্তার সেরা অনুশীলন বাস্তবায়ন করবেন**: প্রমাণীকরণ ও অ্যাক্সেস নিয়ন্ত্রণ কনফিগার করবেন
- **বড় পরিসরের জন্য অপ্টিমাইজ করবেন**: সাশ্রয়ী ও উচ্চ কর্মক্ষমতার স্থাপনা নকশা করবেন
- **স্থাপন-সংক্রান্ত সমস্যা সমাধান করবেন**: সাধারণ সমস্যা নিজে সমাধান করবেন

#### 📖 কর্মশালার উপকরণ
- **🎥 ইন্টারঅ্যাকটিভ নির্দেশিকা**: [কর্মশালার উপকরণ](workshop/README.md) - ব্রাউজারভিত্তিক শেখার পরিবেশ
- **📋 মডিউলভিত্তিক নির্দেশনা**:
  - [০. পরিচিতি](workshop/docs/instructions/0-Introduction.md) - কর্মশালার সারসংক্ষেপ ও উদ্দেশ্য
  - [১. নির্বাচন](workshop/docs/instructions/1-Select-AI-Template.md) - AI টেমপ্লেট খুঁজুন ও বেছে নিন
  - [২. যাচাইকরণ](workshop/docs/instructions/2-Validate-AI-Template.md) - টেমপ্লেট স্থাপন ও যাচাই করুন
  - [৩. বিশ্লেষণ](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - টেমপ্লেটের আর্কিটেকচার খতিয়ে দেখুন
  - [৪. কনফিগারেশন](workshop/docs/instructions/4-Configure-AI-Template.md) - azure.yaml-এ দক্ষতা অর্জন করুন
  - [৫. কাস্টমাইজেশন](workshop/docs/instructions/5-Customize-AI-Template.md) - আপনার পরিস্থিতির জন্য কাস্টমাইজ করুন
  - [৬. অপসারণ](workshop/docs/instructions/6-Teardown-Infrastructure.md) - রিসোর্স পরিষ্কার করুন
  - [৭. সমাপ্তি](workshop/docs/instructions/7-Wrap-up.md) - পর্যালোচনা ও পরবর্তী পদক্ষেপ
- **🛠️ AI কর্মশালা ল্যাব**: [AI কর্মশালা ল্যাব](docs/chapter-02-ai-development/ai-workshop-lab.md) - AI-কেন্দ্রিক অনুশীলন
- **💡 দ্রুত শুরু**: [কর্মশালা সেটআপ নির্দেশিকা](workshop/README.md#browser-based-guide) - পরিবেশ কনফিগারেশন

**উপযুক্ত ক্ষেত্র**: করপোরেট প্রশিক্ষণ, বিশ্ববিদ্যালয়ের কোর্স, নিজের গতিতে শেখা এবং ডেভেলপার বুটক্যাম্প।

---

## 📖 বিস্তারিত আলোচনা: AZD-এর সক্ষমতা

মৌলিক বিষয়ের বাইরেও, প্রোডাকশন স্থাপনের জন্য AZD-তে রয়েছে শক্তিশালী বৈশিষ্ট্য:

- **টেমপ্লেটভিত্তিক স্থাপন** - সাধারণ অ্যাপ্লিকেশন প্যাটার্নের জন্য আগে থেকে তৈরি টেমপ্লেট ব্যবহার করুন
- **অবকাঠামো হিসেবে কোড** - Bicep বা Terraform ব্যবহার করে Azure রিসোর্স পরিচালনা করুন  
- **সমন্বিত কার্যপ্রবাহ** - সহজেই অ্যাপ্লিকেশন সরবরাহ, স্থাপন ও পর্যবেক্ষণ করুন
- **ডেভেলপারদের জন্য উপযোগী** - ডেভেলপারদের উৎপাদনশীলতা ও অভিজ্ঞতা উন্নত করার জন্য অপ্টিমাইজ করা

### **AZD + Microsoft Foundry: AI স্থাপনের আদর্শ সমন্বয়**

**AI সমাধানের জন্য AZD কেন?** AI ডেভেলপারদের সামনে থাকা প্রধান চ্যালেঞ্জগুলো AZD সমাধান করে:

- **AI-প্রস্তুত টেমপ্লেট** - Microsoft Foundry Models, Azure AI Services ও ML ওয়ার্কলোডের জন্য আগে থেকে কনফিগার করা টেমপ্লেট
- **নিরাপদ AI স্থাপন** - AI পরিষেবা, API কী ও মডেল এন্ডপয়েন্টের জন্য অন্তর্নির্মিত নিরাপত্তা প্যাটার্ন  
- **প্রোডাকশনের AI প্যাটার্ন** - পরিমাপযোগ্য ও সাশ্রয়ী AI অ্যাপ্লিকেশন স্থাপনের সেরা অনুশীলন
- **শুরু থেকে শেষ পর্যন্ত AI কার্যপ্রবাহ** - মডেল ডেভেলপমেন্ট থেকে যথাযথ পর্যবেক্ষণসহ প্রোডাকশন স্থাপন পর্যন্ত
- **খরচ অপ্টিমাইজেশন** - AI ওয়ার্কলোডের জন্য বুদ্ধিদীপ্ত রিসোর্স বরাদ্দ ও স্কেলিং কৌশল
- **Microsoft Foundry ইন্টিগ্রেশন** - Microsoft Foundry মডেল ক্যাটালগ ও এন্ডপয়েন্টের সঙ্গে নির্বিঘ্ন সংযোগ

---

## 🎯 টেমপ্লেট ও উদাহরণসমূহের লাইব্রেরি

### বিশেষভাবে নির্বাচিত: Microsoft Foundry টেমপ্লেট
**AI অ্যাপ্লিকেশন স্থাপন করলে এখান থেকে শুরু করুন!**

> **দ্রষ্টব্য:** এই টেমপ্লেটগুলো বিভিন্ন AI প্যাটার্ন দেখায়। কিছু Azure Samples-এর বহিঃস্থ টেমপ্লেট, অন্যগুলো স্থানীয়ভাবে বাস্তবায়িত।

| টেমপ্লেট | অধ্যায় | জটিলতা | পরিষেবা | ধরন |
|----------|---------|------------|----------|------|
| [**AI চ্যাট দিয়ে শুরু করুন**](https://github.com/Azure-Samples/get-started-with-ai-chat) | অধ্যায় ২ | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | বহিঃস্থ |
| [**AI এজেন্ট দিয়ে শুরু করুন**](https://github.com/Azure-Samples/get-started-with-ai-agents) | অধ্যায় ২ | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| বহিঃস্থ |
| [**Azure Search + OpenAI ডেমো**](https://github.com/Azure-Samples/azure-search-openai-demo) | অধ্যায় ২ | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (ডিফল্ট) + Storage | বহিঃস্থ |
| [**OpenAI চ্যাট অ্যাপের দ্রুত শুরু**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | অধ্যায় ২ | ⭐ | AzureOpenAI + Container Apps + Application Insights | বহিঃস্থ |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | অধ্যায় ৫ | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | বহিঃস্থ |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | অধ্যায় ৮ | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | বহিঃস্থ |
| [**রিটেইল মাল্টি-এজেন্ট সমাধান**](examples/retail-scenario.md) | অধ্যায় ৫ | ⭐⭐⭐⭐ | প্রস্তাবিত আর্কিটেকচার ও অবকাঠামোর ভিত্তি; অ্যাপ্লিকেশন বাস্তবায়ন প্রয়োজন | **স্থানীয় নকশা** |

### বিশেষভাবে নির্বাচিত: সম্পূর্ণ শেখার পরিস্থিতি
**অধ্যায়ের সঙ্গে মানচিত্রিত শেখার টেমপ্লেট; প্রতিটি আপস্ট্রিম প্রকল্পের অবস্থা যাচাই করুন**

এই `todo-nodejs-mongo`, `todo-csharp-sql`, `todo-csharp-sql-swa-func`,
`todo-python-mongo-swa-func`, এবং `contoso-chat` রিপোজিটরিগুলো **আর্কাইভ করা হয়েছিল**
১০ ডিসেম্বর, ২০২৬-এ যাচাই করার সময়। নিচের লিংকগুলো ঐতিহাসিক রেফারেন্স,
রক্ষণাবেক্ষণ করা স্থাপন-সংক্রান্ত সুপারিশ নয়। ব্যবহার করুন
[স্থানীয় অ্যাপ্লিকেশনগুলো](examples/README.md) অথবা এমন সক্রিয় টেমপ্লেট, যার পূর্বশর্তগুলো
আপনি পর্যালোচনা করেছেন। এখানে কোনো বহিঃস্থ টেমপ্লেটকে প্রোডাকশনের জন্য প্রস্তুত বলে প্রত্যয়িত করা হয়নি।

| টেমপ্লেট | শেখার অধ্যায় | জটিলতা | মূল শিক্ষা |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | অধ্যায় ২ | ⭐ | মৌলিক AI স্থাপন পদ্ধতি |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | অধ্যায় ২ | ⭐⭐ | Azure AI Search দিয়ে RAG বাস্তবায়ন |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | অধ্যায় ২ | ⭐⭐ | এজেন্ট-চালিত চ্যাট এবং নমুনাভিত্তিক মূল্যায়ন পরীক্ষা |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | অধ্যায় ৫ | ⭐⭐⭐ | এজেন্ট ফ্রেমওয়ার্ক এবং ফাংশন কলিং |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | অধ্যায় ৮ | ⭐⭐⭐ | এন্টারপ্রাইজ AI অর্কেস্ট্রেশন |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | অধ্যায় ৫ | ⭐⭐⭐⭐ | Customer এবং Inventory এজেন্টসহ মাল্টি-এজেন্ট আর্কিটেকচার |

### উদাহরণের ধরন অনুযায়ী শেখা

> **📌 স্থানীয় বনাম বহিরাগত উদাহরণ:**  
> **স্থানীয় উদাহরণ** (এই রিপোজিটরিতে) = বাস্তবায়নের অবস্থা ও পূর্বশর্ত জানতে উদাহরণটির README দেখুন
> **বহিরাগত উদাহরণ** (Azure Samples) = লিঙ্ক করা রিপোজিটরিগুলো ক্লোন করুন

#### স্থানীয় উদাহরণ (ব্যবহারের জন্য প্রস্তুত)
- [**Retail Multi-Agent Solution**](examples/retail-scenario.md) - ARM অবকাঠামো কাঠামোসহ আর্কিটেকচার ব্লুপ্রিন্ট
  - প্রস্তাবিত Customer এবং Inventory এজেন্টের ভূমিকা
  - মনিটরিং, মূল্যায়ন এবং অ্যাপ্লিকেশন কোড বাস্তবায়ন ও যাচাই করতে হবে
  - শুধু রিসোর্স প্রভিশন করলেই কার্যকর রিটেইল অ্যাপ্লিকেশন তৈরি হয় না

#### স্থানীয় উদাহরণ - কনটেইনার অ্যাপ্লিকেশন (অধ্যায় ২-৫)
**এই রিপোজিটরিতে কনটেইনার স্থাপনের পূর্ণাঙ্গ উদাহরণ:**
- [**Container App-এর উদাহরণ**](examples/container-app/README.md) - কনটেইনারভিত্তিক স্থাপনের সম্পূর্ণ নির্দেশিকা
  - [সাধারণ Flask API](../../examples/container-app/simple-flask-api) - স্কেল-টু-জিরো সুবিধাসহ মৌলিক REST API
  - [মাইক্রোসার্ভিস আর্কিটেকচার](../../examples/container-app/microservices) - শেখার জন্য দুই-সার্ভিসের নমুনা; প্রোডাকশনের জন্য আরও শক্তিশালীকরণ দরকার
  - দ্রুত শুরু, প্রোডাকশন এবং উন্নত স্থাপন পদ্ধতি
  - মনিটরিং, নিরাপত্তা এবং খরচ অপ্টিমাইজেশনের নির্দেশিকা

#### বহিরাগত উদাহরণ - সাধারণ অ্যাপ্লিকেশন (অধ্যায় ১-২)
**ঐতিহাসিক রেফারেন্স এবং সক্রিয় কনটেইনার উদাহরণ (ব্যবহারের আগে অবস্থা যাচাই করুন):**
- [সাধারণ ওয়েব অ্যাপ - Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - মৌলিক স্থাপন পদ্ধতি
- [স্ট্যাটিক ওয়েবসাইট - React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - স্ট্যাটিক কনটেন্ট স্থাপন
- [Container App - Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - REST API স্থাপন

#### বহিরাগত উদাহরণ - ডেটাবেস ইন্টিগ্রেশন (অধ্যায় ৩-৪)  
- [ডেটাবেস অ্যাপ - C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - ডেটাবেস সংযোগের পদ্ধতি
- [Functions + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - সার্ভারবিহীন ডেটা ওয়ার্কফ্লো

#### বহিরাগত উদাহরণ - উন্নত পদ্ধতি (অধ্যায় ৪-৮)
- [Java মাইক্রোসার্ভিস](https://github.com/Azure-Samples/java-microservices-aca-lab) - মাল্টি-সার্ভিস আর্কিটেকচার
- [Container Apps Jobs](https://github.com/Azure-Samples/container-apps-jobs) - ব্যাকগ্রাউন্ড প্রসেসিং  
- [এন্টারপ্রাইজ ML পাইপলাইন](https://github.com/Azure/mlops-v2) - MLOps রেফারেন্স পদ্ধতি; সরাসরি ব্যবহারযোগ্য AZD টেমপ্লেট নয়

### বহিরাগত টেমপ্লেট সংগ্রহ
- [**অফিশিয়াল AZD টেমপ্লেট গ্যালারি**](https://azure.github.io/awesome-azd/) - অফিসিয়াল ও কমিউনিটি টেমপ্লেটের বাছাইকৃত সংগ্রহ
- [**Azure Developer CLI টেমপ্লেট**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) - Microsoft Learn টেমপ্লেট ডকুমেন্টেশন
- [**উদাহরণ ডিরেক্টরি**](examples/README.md) - বিস্তারিত ব্যাখ্যাসহ স্থানীয় শেখার উদাহরণ

---

## 📚 শেখার উপকরণ ও রেফারেন্স

### দ্রুত রেফারেন্স
- [**কমান্ড চিট শিট**](resources/cheat-sheet.md) - অধ্যায় অনুযায়ী সাজানো azd-এর প্রয়োজনীয় কমান্ড
- [**শব্দকোষ**](resources/glossary.md) - Azure এবং azd-এর পরিভাষা  
- [**প্রায়শই জিজ্ঞাসিত প্রশ্ন**](resources/faq.md) - শেখার অধ্যায় অনুযায়ী সাজানো সাধারণ প্রশ্ন
- [**অধ্যয়ন নির্দেশিকা**](resources/study-guide.md) - বিস্তৃত অনুশীলনী

### হাতে-কলমে কর্মশালা
- [**AI Workshop Lab**](docs/chapter-02-ai-development/ai-workshop-lab.md) - আপনার AI সমাধানগুলোকে AZD দিয়ে স্থাপনযোগ্য করে তুলুন (২-৩ ঘণ্টা)
- [**ইন্টারেক্টিভ কর্মশালা**](workshop/README.md) - MkDocs এবং GitHub Codespaces-সহ ৮টি মডিউলের নির্দেশিত অনুশীলন
  - ধাপগুলো: পরিচিতি → নির্বাচন → যাচাই → বিশ্লেষণ → কনফিগারেশন → কাস্টমাইজেশন → অপসারণ → সমাপ্তি

### বহিরাগত শেখার উপকরণ
- [Azure Developer CLI ডকুমেন্টেশন](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure Pricing Calculator](https://azure.microsoft.com/pricing/calculator/)
- [Azure Status](https://status.azure.com/)

### আপনার এডিটরের জন্য AI Agent Skills
- [**skills.sh-এ Microsoft Azure Skills**](https://skills.sh/microsoft/github-copilot-for-azure) - Azure AI, Foundry, স্থাপন, ডায়াগনস্টিকস, খরচ অপ্টিমাইজেশনসহ আরও অনেক কিছুর জন্য ৩৭টি উন্মুক্ত এজেন্ট স্কিল। এগুলো GitHub Copilot, Cursor, Claude Code বা সমর্থিত যেকোনো এজেন্টে ইনস্টল করুন:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 দ্রুত সমস্যা সমাধানের নির্দেশিকা

**নতুনদের সাধারণ সমস্যাগুলো এবং তাৎক্ষণিক সমাধান:**

<details>
<summary><strong>❌ "azd: command not found"</strong></summary>

```bash
# Install AZD first
# Windows (PowerShell):
winget install microsoft.azd

# macOS:
brew tap azure/azd && brew install azd

# Linux:
curl -fsSL https://aka.ms/install-azd.sh | bash

# Verify installation
azd version
```
</details>

<details>
<summary><strong>❌ "No subscription found" বা "Subscription not set"</strong></summary>

```bash
# List available subscriptions
az account list --output table

# Set default subscription
az account set --subscription "<subscription-id-or-name>"

# Set for AZD environment
azd env set AZURE_SUBSCRIPTION_ID "<subscription-id>"

# Verify
az account show
```
</details>

<details>
<summary><strong>❌ "InsufficientQuota" বা "Quota exceeded"</strong></summary>

```bash
# Try different Azure region
azd env set AZURE_LOCATION "westus2"
azd up

# Or use smaller SKUs in development
# Edit infra/main.parameters.json:
{
  "sku": "B1"  // Instead of "P1V2"
}
```
</details>

<details>
<summary><strong>❌ "azd up" মাঝপথে ব্যর্থ হয়</strong></summary>

```bash
# Option 1: Inspect the error and retry after correcting its cause
azd show
azd up --debug

# Option 2: Just fix infrastructure
azd provision

# Option 3: Check detailed status
azd show

# Option 4: Check logs in Azure Monitor
azd monitor --logs
```
</details>

<details>
<summary><strong>❌ "Authentication failed" বা "Token expired"</strong></summary>

```bash
# Re-authenticate for AZD
azd auth logout
azd auth login

# Optional: refresh Azure CLI too if you are running az commands
az logout
az login

# Verify authentication
az account show
```
</details>

<details>
<summary><strong>❌ "Resource already exists" বা নামের সংঘাত</strong></summary>

```bash
# Inspect the conflicting resource before changing or deleting anything.
# For an isolated new deployment, create a separate environment:
azd env new dev-v2
azd up
```
</details>

<details>
<summary><strong>❌ টেমপ্লেট স্থাপনে অনেক সময় লাগছে</strong></summary>

**স্বাভাবিক অপেক্ষার সময়:**
- সাধারণ ওয়েব অ্যাপ: ৫-১০ মিনিট
- ডেটাবেসসহ অ্যাপ: ১০-১৫ মিনিট
- AI অ্যাপ্লিকেশন: ১৫-২৫ মিনিট (OpenAI প্রভিশন করতে বেশি সময় লাগে)

```bash
# Check progress
azd show

# If stuck >30 minutes, check Azure Portal:
azd monitor --overview
# Look for failed deployments
```
</details>

<details>
<summary><strong>❌ "Permission denied" বা "Forbidden"</strong></summary>

```bash
# Check your Azure role
az role assignment list --assignee $(az account show --query user.name -o tsv)

# You need at least "Contributor" role
# Ask your Azure admin to grant:
# - Contributor (for resources)
# - User Access Administrator (for role assignments)
```
</details>

<details>
<summary><strong>❌ স্থাপন করা অ্যাপ্লিকেশনের URL খুঁজে পাচ্ছেন না</strong></summary>

```bash
# Show all service endpoints
azd show

# Or open Azure Portal
azd monitor

# Check specific service
azd env get-values
# Look for *_URL variables
```
</details>

### 📚 সমস্যা সমাধানের পূর্ণাঙ্গ উপকরণ

- **সাধারণ সমস্যার নির্দেশিকা:** [বিস্তারিত সমাধান](docs/chapter-07-troubleshooting/common-issues.md)
- **AI-নির্দিষ্ট সমস্যা:** [AI সমস্যা সমাধান](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **ডিবাগিং নির্দেশিকা:** [ধাপে ধাপে ডিবাগিং](docs/chapter-07-troubleshooting/debugging.md)
- **সাহায্য নিন:** [Azure Discord](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 কোর্স সমাপ্তি ও সার্টিফিকেশন

### অগ্রগতি অনুসরণ
প্রতিটি অধ্যায়ে আপনার শেখার অগ্রগতি অনুসরণ করুন:

- [ ] **অধ্যায় ১**: ভিত্তি ও দ্রুত শুরু ✅
- [ ] **অধ্যায় ২**: AI-প্রথম ডেভেলপমেন্ট ✅  
- [ ] **অধ্যায় ৩**: কনফিগারেশন ও প্রমাণীকরণ ✅
- [ ] **অধ্যায় ৪**: কোড হিসেবে অবকাঠামো ও স্থাপন ✅
- [ ] **অধ্যায় ৫**: মাল্টি-এজেন্ট AI সমাধান ✅
- [ ] **অধ্যায় ৬**: স্থাপনের পূর্বে যাচাই ও পরিকল্পনা ✅
- [ ] **অধ্যায় ৭**: সমস্যা সমাধান ও ডিবাগিং ✅
- [ ] **অধ্যায় ৮**: প্রোডাকশন ও এন্টারপ্রাইজ পদ্ধতি ✅

### শেখা যাচাই
প্রতিটি অধ্যায় শেষ করার পর আপনার জ্ঞান যাচাই করুন এভাবে:
1. **ব্যবহারিক অনুশীলন**: অধ্যায়ের হাতে-কলমে স্থাপন সম্পন্ন করুন
2. **জ্ঞান যাচাই**: আপনার অধ্যায়ের FAQ অংশ পর্যালোচনা করুন
3. **কমিউনিটি আলোচনা**: Azure Discord-এ আপনার অভিজ্ঞতা শেয়ার করুন
4. **পরবর্তী অধ্যায়**: পরবর্তী জটিলতার স্তরে এগিয়ে যান

### কোর্স সম্পন্ন করার সুবিধা
সব অধ্যায় সম্পন্ন করলে আপনি অর্জন করবেন:
- **প্রোডাকশন অভিজ্ঞতা**: Azure-এ বাস্তব AI অ্যাপ্লিকেশন স্থাপন করেছেন
- **পেশাগত দক্ষতা**: এন্টারপ্রাইজ-প্রস্তুত স্থাপন সক্ষমতা  
- **কমিউনিটিতে স্বীকৃতি**: Azure ডেভেলপার কমিউনিটির সক্রিয় সদস্য
- **ক্যারিয়ারে অগ্রগতি**: চাহিদাসম্পন্ন AZD এবং AI স্থাপন দক্ষতা

---

## 🤝 কমিউনিটি ও সহায়তা

### সাহায্য ও সহায়তা নিন
- **প্রযুক্তিগত সমস্যা**: [বাগ জানান এবং ফিচারের অনুরোধ করুন](https://github.com/microsoft/azd-for-beginners/issues)
- **শেখাসংক্রান্ত প্রশ্ন**: [Microsoft Azure Discord কমিউনিটি](https://discord.gg/microsoft-azure) এবং [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **AI-নির্দিষ্ট সহায়তা**: যোগ দিন [![Microsoft Foundry Discord-এ](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **ডকুমেন্টেশন**: [Azure Developer CLI-এর অফিসিয়াল ডকুমেন্টেশন](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### Microsoft Foundry Discord কমিউনিটির অভিজ্ঞতা

**কমিউনিটিতে আলোচিত বিষয়:**
- মাল্টি-সার্ভিস স্থাপন, শংসাপত্র ব্যবস্থাপনা এবং প্রোডাকশন প্রস্তুতি
- AI-নির্দিষ্ট টেমপ্লেট, সমস্যা সমাধানের নির্দেশিকা এবং সর্বোত্তম অনুশীলন

**আমাদের কমিউনিটিতে যোগ দিয়ে:**
- আপনার AZD + AI অভিজ্ঞতা শেয়ার করুন এবং সহায়তা নিন
- নতুন AI টেমপ্লেটের আগাম প্রিভিউ দেখুন
- AI স্থাপনের সর্বোত্তম অনুশীলনে অবদান রাখুন
- ভবিষ্যতের AI + AZD ফিচার উন্নয়নে প্রভাব রাখুন

### কোর্সে অবদান রাখা
আমরা অবদানকে স্বাগত জানাই! অনুগ্রহ করে পড়ুন [অবদান রাখার নির্দেশিকা](CONTRIBUTING.md) বিস্তারিত জানতে:
- **কনটেন্টের উন্নতি**: বিদ্যমান অধ্যায় ও উদাহরণ উন্নত করুন
- **নতুন উদাহরণ**: বাস্তব পরিস্থিতি ও টেমপ্লেট যোগ করুন  
- **অনুবাদ**: বহুভাষিক সহায়তা বজায় রাখতে সাহায্য করুন
- **বাগ রিপোর্ট**: নির্ভুলতা ও স্পষ্টতা উন্নত করুন
- **কমিউনিটির মানদণ্ড**: আমাদের অন্তর্ভুক্তিমূলক কমিউনিটি নির্দেশিকা অনুসরণ করুন

---

## 📄 কোর্সের তথ্য

### লাইসেন্স
এই প্রকল্পটি MIT License-এর অধীনে লাইসেন্সপ্রাপ্ত - বিস্তারিত জানতে দেখুন [LICENSE](../../LICENSE) ফাইলটি।

### Microsoft-এর সম্পর্কিত শেখার উপকরণ

আমাদের দল আরও বিস্তৃত শেখার কোর্স তৈরি করে:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![নতুনদের জন্য LangChain4j](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![নতুনদের জন্য LangChain.js](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![নতুনদের জন্য LangChain](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agents
[![নতুনদের জন্য AZD](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![নতুনদের জন্য Edge AI](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![নতুনদের জন্য MCP](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![নতুনদের জন্য AI Agents](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### জেনারেটিভ AI সিরিজ
[![নতুনদের জন্য জেনারেটিভ AI](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![জেনারেটিভ AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![জেনারেটিভ AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![জেনারেটিভ AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### মূল শেখার বিষয়
[![নতুনদের জন্য ML](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![নতুনদের জন্য ডেটা সায়েন্স](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![নতুনদের জন্য AI](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![নতুনদের জন্য সাইবার নিরাপত্তা](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![নতুনদের জন্য ওয়েব ডেভেলপমেন্ট](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![নতুনদের জন্য IoT](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![নতুনদের জন্য XR ডেভেলপমেন্ট](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot সিরিজ
[![AI-সহযোগিতায় প্রোগ্রামিংয়ের জন্য Copilot](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![C-এর জন্য Copilot#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot Adventure](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ কোর্স নেভিগেশন

**🚀 শেখা শুরু করতে প্রস্তুত?**

**নতুনদের জন্য**: শুরু করুন [অধ্যায় ১: ভিত্তি ও দ্রুত শুরু](#-chapter-1-foundation--quick-start)  
**এআই ডেভেলপাররা**: সরাসরি যান [অধ্যায় ২: এআই-প্রথম ডেভেলপমেন্ট](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
**অভিজ্ঞ ডেভেলপাররা**: শুরু করুন [অধ্যায় ৩: কনফিগারেশন ও প্রমাণীকরণ](#️-chapter-3-configuration--authentication)

**পরবর্তী ধাপ**: [অধ্যায় ১ শুরু করুন - AZD-এর প্রাথমিক বিষয়](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->