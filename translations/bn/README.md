# নতুনদের জন্য AZD: একটি সুসংগঠিত শেখার যাত্রা

![AZD-for-beginners](../../translated_images/bn/azdbeginners.5527441dd9f74068.webp) 

[![GitHub পর্যবেক্ষক](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![GitHub ফর্ক](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![GitHub স্টার](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![Azure Discord](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### স্বয়ংক্রিয় অনুবাদ (সর্বদা হালনাগাদ)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[আরবি](../ar/README.md) | [বাংলা](./README.md) | [বুলগেরীয়](../bg/README.md) | [বার্মিজ (মিয়ানমার)](../my/README.md) | [চীনা (সরলীকৃত)](../zh-CN/README.md) | [চীনা (ঐতিহ্যবাহী, হংকং)](../zh-HK/README.md) | [চীনা (ঐতিহ্যবাহী, ম্যাকাও)](../zh-MO/README.md) | [চীনা (ঐতিহ্যবাহী, তাইওয়ান)](../zh-TW/README.md) | [ক্রোয়েশীয়](../hr/README.md) | [চেক](../cs/README.md) | [ড্যানিশ](../da/README.md) | [ডাচ](../nl/README.md) | [এস্তোনীয়](../et/README.md) | [ফিনিশ](../fi/README.md) | [ফরাসি](../fr/README.md) | [জার্মান](../de/README.md) | [গ্রিক](../el/README.md) | [হিব্রু](../he/README.md) | [হিন্দি](../hi/README.md) | [হাঙ্গেরীয়](../hu/README.md) | [ইন্দোনেশীয়](../id/README.md) | [ইতালীয়](../it/README.md) | [জাপানি](../ja/README.md) | [কন্নড়](../kn/README.md) | [খমের](../km/README.md) | [কোরীয়](../ko/README.md) | [লিথুয়ানীয়](../lt/README.md) | [মালয়](../ms/README.md) | [মালয়ালম](../ml/README.md) | [মারাঠি](../mr/README.md) | [নেপালি](../ne/README.md) | [নাইজেরীয় পিজিন](../pcm/README.md) | [নরওয়েজীয়](../no/README.md) | [পার্সিয়ান (ফারসি)](../fa/README.md) | [পোলিশ](../pl/README.md) | [পর্তুগিজ (ব্রাজিল)](../pt-BR/README.md) | [পর্তুগিজ (পর্তুগাল)](../pt-PT/README.md) | [পাঞ্জাবি (গুরুমুখী)](../pa/README.md) | [রোমানীয়](../ro/README.md) | [রুশ](../ru/README.md) | [সার্বীয় (সিরিলিক)](../sr/README.md) | [স্লোভাক](../sk/README.md) | [স্লোভেনীয়](../sl/README.md) | [স্প্যানিশ](../es/README.md) | [সোয়াহিলি](../sw/README.md) | [সুইডিশ](../sv/README.md) | [তাগালগ (ফিলিপিনো)](../tl/README.md) | [তামিল](../ta/README.md) | [তেলুগু](../te/README.md) | [থাই](../th/README.md) | [তুর্কি](../tr/README.md) | [ইউক্রেনীয়](../uk/README.md) | [উর্দু](../ur/README.md) | [ভিয়েতনামি](../vi/README.md)

> **স্থানীয়ভাবে ক্লোন করতে চান?**
>
> এই রিপোজিটরিতে ৫০টির বেশি ভাষার অনুবাদ রয়েছে, যা ডাউনলোডের আকার উল্লেখযোগ্যভাবে বাড়ায়। অনুবাদ ছাড়া ক্লোন করতে sparse checkout ব্যবহার করুন:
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
> এতে অনেক দ্রুত ডাউনলোডের মাধ্যমে কোর্স সম্পন্ন করার জন্য প্রয়োজনীয় সবকিছু পাবেন।
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 আজ azd-তে নতুন কী

> 📌 **Foundry GA আপডেট (2026-11-09):** এই **`microsoft.foundry` 1.0 বান্ডলটি সাধারণভাবে উপলব্ধ**, যার ঘোষণা দেওয়া হয় [৫ নভেম্বর, ২০২৬](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)। ব্যবহার করুন **`azd >= 1.37.0`** এবং এটি ইনস্টল করুন `azd ext install microsoft.foundry`দিয়ে। সেটআপ, স্থানীয় পরীক্ষা ও ডেপ্লয়মেন্টের জন্য অনুসরণ করুন [হোস্টেড-এজেন্ট ওয়াকথ্রু](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) । এই আপডেট প্রকাশিত নির্দেশনার ওপর ভিত্তি করে তৈরি, কোনো লাইভ Azure ডেপ্লয়মেন্টের ওপর নয়; বান্ডলের GA মানে প্রতিটি ঐচ্ছিক বৈশিষ্ট্য, এক্সটেনশন বা SDK সাধারণভাবে উপলব্ধ নয়।

Azure Developer CLI সমর্থিত হোস্ট, টেমপ্লেট ও এক্সটেনশনের মাধ্যমে ওয়েব অ্যাপ, API এবং AI এজেন্টসহ নানা ধরনের অ্যাপ্লিকেশন সমর্থন করে।

আপনার জন্য এর অর্থ হলো:

- **Foundry ডেভেলপমেন্টের জন্য একটি GA বান্ডল.** `microsoft.foundry` এজেন্ট, প্রকল্প ও Agent Inspector সহ সাতটি মূল এক্সটেনশন ইনস্টল করে। এজেন্টের কোড ও ডেপ্লয়মেন্ট সেটিংস একসঙ্গে থাকে `azure.yaml`.
- **স্থানীয়ভাবে পরীক্ষা করুন, তারপর কোড ডেপ্লয় করুন.** ব্যবহার করুন `azd ai agent init --deploy-mode code`, `azd provision`, এবং `azd ai agent run` স্থানীয় অনুরোধ ও প্রতিক্রিয়া পরীক্ষা করতে। তারপর ব্যবহার করুন `azd deploy` স্থানীয় কনটেইনার বিল্ড ছাড়াই Foundry-তে রিমোট বিল্ডের জন্য।
- **আলাদাভাবে গুণমান পরিমাপ করুন.** ইনস্টল করুন **`azure.ai.evaluations`** এর জন্য `azd ai eval generate`, `init`, এবং `run start`; এটি বান্ডলে অন্তর্ভুক্ত নয়। পর্যালোচিত ডেটাসেট ও রুব্রিক আপনার কোডের সঙ্গে রাখুন। পুরোনো প্রকল্পের জন্য অনুসরণ করুন [মূল্যায়ন ও অপ্টিমাইজেশন মাইগ্রেশন গাইড](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **CI-তে কনফিগারেশন পুনর্ব্যবহার করুন/CD.** সফলভাবে সম্পন্ন করার পর `azd up`, একটি পাইপলাইন কনফিগার করুন `azd pipeline config`দিয়ে। রানারে বান্ডল ইনস্টল করুন এবং তৈরি হওয়া প্রমাণীকরণ ও এনভায়রনমেন্ট সেটিংস সংরক্ষণ করুন।
- **দৈনন্দিন মৌলিক কাজ আরও সহজ.** সাম্প্রতিক রিলিজগুলো `azd init` আইডেম্পোটেন্ট করেছে (পুনরায় চালানো নিরাপদ), `azd auth login` দিয়ে পুরোনো টোকেন স্বয়ংক্রিয়ভাবে সরানোর ব্যবস্থা করেছে এবং একটি সহজবোধ্য `azd tool` প্রথমবার চালানোর সেটআপ প্রম্পট যোগ করেছে।
- **মূল কর্মপ্রবাহ অপরিবর্তিত.** আপনি টুডু অ্যাপ, মাইক্রোসার্ভিস বা মাল্টি-এজেন্ট AI সমাধান যা-ই ডেপ্লয় করুন না কেন, কমান্ডগুলো একই।

> **Aspire ব্যবহারকারীদের জন্য নোট:** Microsoft এখন পণ্যটিকে শুধু **Aspire** (পূর্বে ".NET Aspire")বলে। azd-এর Aspire সমর্থন অপরিবর্তিত—শুধু নামটি বদলেছে।

আপনি আগে azd ব্যবহার করে থাকলে AI সমর্থন তারই স্বাভাবিক সম্প্রসারণ—আলাদা কোনো টুল বা উন্নত স্তরের পথ নয়। আর নতুন করে শুরু করলে আপনি এমন একটি কর্মপ্রবাহ শিখবেন যা সবকিছুর জন্য কাজ করে।

---

## 🚀 Azure Developer CLI কী (azd)?

**Azure Developer CLI (azd)** একটি ডেভেলপার-বান্ধব কমান্ড-লাইন টুল, যা Azure-এ অ্যাপ্লিকেশন ডেপ্লয় করা সহজ করে। হাতে করে অসংখ্য Azure রিসোর্স তৈরি ও সংযুক্ত করার বদলে আপনি একটি কমান্ড দিয়েই সম্পূর্ণ অ্যাপ্লিকেশন ডেপ্লয় করতে পারেন।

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

টেমপ্লেটটি অ্যাপ্লিকেশন ও ইনফ্রাস্ট্রাকচারের কনফিগারেশন সরবরাহ করে। সফল ডেপ্লয়মেন্টের জন্য তবুও সমর্থিত সার্ভিস/মডেল, পর্যাপ্ত কোটা ও অনুমতি, সঠিক ইনপুট এবং ডেপ্লয় করা অ্যাপ্লিকেশনের যাচাই প্রয়োজন। `azd up` স্বয়ংক্রিয়ভাবে কোনো টেমপ্লেটকে নিরাপদ, বিধিসম্মত বা প্রোডাকশনের জন্য প্রস্তুত করে না।

---

## ❓ Azure Developer CLI বনাম Azure CLI: পার্থক্য কী?

নতুনরা সবচেয়ে বেশি এই প্রশ্নটি করেন। সহজ উত্তরটি হলো:

| বৈশিষ্ট্য | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| **উদ্দেশ্য** | পৃথক Azure রিসোর্স পরিচালনা করা | সম্পূর্ণ অ্যাপ্লিকেশন ডেপ্লয় করা |
| **দৃষ্টিভঙ্গি** | ইনফ্রাস্ট্রাকচার-কেন্দ্রিক | অ্যাপ্লিকেশন-কেন্দ্রিক |
| **উদাহরণ** | `az webapp create --name myapp...` | `azd up` |
| **শেখার জটিলতা** | Azure সার্ভিস সম্পর্কে জানতে হবে | শুধু নিজের অ্যাপ সম্পর্কে জানলেই হবে |
| **সবচেয়ে উপযোগী** | DevOps, ইনফ্রাস্ট্রাকচার | ডেভেলপার, প্রোটোটাইপ তৈরি |

### সহজ উপমা

- **Azure CLI** হলো বাড়ি বানানোর সব সরঞ্জাম—হাতুড়ি, করাত, পেরেক—থাকার মতো। আপনি যেকোনো কিছু বানাতে পারেন, তবে নির্মাণকাজ জানতে হবে।
- **Azure Developer CLI** হলো ঠিকাদার নিয়োগ করার মতো—আপনি কী চান তা বলবেন, আর তারা নির্মাণকাজ সামলাবে।

### কখন কোনটি ব্যবহার করবেন

| পরিস্থিতি | এটি ব্যবহার করুন |
|----------|----------|
| "আমি দ্রুত আমার ওয়েব অ্যাপ ডেপ্লয় করতে চাই" | `azd up` |
| "আমার শুধু একটি স্টোরেজ অ্যাকাউন্ট তৈরি করতে হবে" | `az storage account create` |
| "আমি একটি সম্পূর্ণ AI অ্যাপ্লিকেশন তৈরি করছি" | `azd init --template azure-search-openai-demo` |
| "আমার একটি নির্দিষ্ট Azure রিসোর্স ডিবাগ করতে হবে" | `az resource show` |
| "আমি আমার কনফিগার করা প্রোডাকশন এনভায়রনমেন্টে ডেপ্লয় করতে চাই" | এর আগে কনফিগারেশন, অ্যাক্সেস, খরচ ও অপারেশনাল যাচাইয়ের শর্তগুলো পর্যালোচনা করুন: `azd up --environment production` |

### এগুলো একসঙ্গে কাজ করে!

AZD এবং Azure CLI-এর প্রমাণীকরণ ও কনফিগারেশন আলাদা। ব্যবহার করুন `azd auth login` AZD-এর জন্য, এবং `az login` যখন কোনো হুক বা ডায়াগনস্টিক কমান্ডের জন্য স্পষ্টভাবে Azure CLI প্রয়োজন হয়। আপনি দুটিই ব্যবহার করতে পারেন:
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 Awesome AZD-তে টেমপ্লেট খুঁজুন

শুরু থেকে তৈরি করবেন না! **Awesome AZD** হলো কমিউনিটির ডেপ্লয় করার জন্য প্রস্তুত টেমপ্লেটের সংগ্রহ:

| রিসোর্স | বিবরণ |
|----------|-------------|
| 🔗 [**Awesome AZD গ্যালারি**](https://azure.github.io/awesome-azd/) | এক ক্লিকে ডেপ্লয়ের সুবিধাসহ ২০০টির বেশি টেমপ্লেট দেখুন |
| 🔗 [**একটি টেমপ্লেট জমা দিন**](https://github.com/Azure/awesome-azd/issues) | কমিউনিটিতে নিজের টেমপ্লেট অবদান রাখুন |
| 🔗 [**GitHub রিপোজিটরি**](https://github.com/Azure/awesome-azd) | স্টার দিন এবং সোর্স অন্বেষণ করুন |

### Awesome AZD-এর জনপ্রিয় AI টেমপ্লেট

প্রতিটি টেমপ্লেটের জন্য আলাদা খালি ডিরেক্টরি বেছে নিন; নিচের কমান্ডগুলো বিকল্প হিসেবে দেওয়া হয়েছে। শেষে থাকা `.` ওই ডিরেক্টরিটি ইনিশিয়ালাইজ করে।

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

শুরু করার আগে নিশ্চিত করুন যে আপনি যে টেমপ্লেট ডেপ্লয় করতে চান তার জন্য আপনার মেশিন প্রস্তুত:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

প্রয়োজনীয় কোনো যাচাই ব্যর্থ হলে প্রথমে তা ঠিক করুন, তারপর দ্রুত শুরু করার ধাপগুলো অনুসরণ করুন।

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

কোনটি প্রয়োজন তা নিশ্চিত না হলে সম্পূর্ণ সেটআপ প্রক্রিয়া অনুসরণ করুন [ইনস্টলেশন ও সেটআপে](docs/chapter-01-foundation/installation.md#authentication-setup).

### ধাপ ৩: আপনার প্রথম অ্যাপ ডেপ্লয় করুন

```bash
# Initialize from a template
azd init --template todo-nodejs-mongo .

# Deploy to Azure (creates everything!)
azd up
```

**🎉 ব্যস, হয়ে গেছে!** আপনার অ্যাপ এখন Azure-এ লাইভ।

### পরিষ্কার করুন (ভুলবেন না!)

```bash
# Remove all resources when done experimenting
azd down --force --purge
```

---

## 📚 এই কোর্স কীভাবে ব্যবহার করবেন

এই কোর্সটি সাজানো হয়েছে **ধাপে ধাপে শেখার জন্য** - যেখানে স্বচ্ছন্দ বোধ করেন সেখান থেকে শুরু করে ধীরে ধীরে এগিয়ে যান:

| আপনার অভিজ্ঞতা | এখান থেকে শুরু করুন |
|-----------------|------------|
| **Azure-এ একদম নতুন** | [অধ্যায় ১: ভিত্তি](#-chapter-1-foundation--quick-start) |
| **Azure জানেন, AZD-তে নতুন** | [অধ্যায় ১: ভিত্তি](#-chapter-1-foundation--quick-start) |
| **AI অ্যাপ ডেপ্লয় করতে চান** | [অধ্যায় ২: AI-প্রথম ডেভেলপমেন্ট](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| **হাতে-কলমে অনুশীলন করতে চান** | [🎓 ইন্টারঅ্যাকটিভ ওয়ার্কশপ](workshop/README.md) - ৩-৪ ঘণ্টার নির্দেশিত ল্যাব |
| **প্রোডাকশন প্যাটার্ন প্রয়োজন** | [অধ্যায় ৮: প্রোডাকশন ও এন্টারপ্রাইজ](#-chapter-8-production--enterprise-patterns) |

### দ্রুত সেটআপ

1. **এই রিপোজিটরি ফর্ক করুন**: [![GitHub ফর্ক](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. **এটি ক্লোন করুন**: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. **সাহায্য নিন**: [Azure Discord কমিউনিটি](https://discord.com/invite/ByRwuEEgH4)

> **স্থানীয়ভাবে ক্লোন করতে চান?**

> এই রিপোজিটরিতে ৫০টিরও বেশি ভাষার অনুবাদ রয়েছে, যা ডাউনলোডের আকার উল্লেখযোগ্যভাবে বাড়ায়। অনুবাদ ছাড়া ক্লোন করতে sparse checkout ব্যবহার করুন:
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> এতে অনেক দ্রুত ডাউনলোডের মাধ্যমে কোর্সটি সম্পন্ন করার জন্য আপনার প্রয়োজনীয় সবকিছু পাবেন।


## কোর্সের সংক্ষিপ্ত পরিচিতি

Azure Developer CLI-তে দক্ষতা অর্জন করুন (azd) ধাপে ধাপে শেখার জন্য সাজানো অধ্যায়গুলোর মাধ্যমে। **Microsoft Foundry ইন্টিগ্রেশনের মাধ্যমে AI অ্যাপ্লিকেশন স্থাপনের ওপর বিশেষ গুরুত্ব.**

### আধুনিক ডেভেলপারদের জন্য এই কোর্সটি কেন অপরিহার্য

AI ওয়ার্কলোড স্থাপনকারী ডেভেলপারদের সাধারণত নিচের বিষয়গুলোতে নির্দেশনা প্রয়োজন:
- জটিল বহু-সার্ভিস AI আর্কিটেকচার
- প্রোডাকশনে AI স্থাপনের সেরা অনুশীলন  
- Azure AI সার্ভিসের ইন্টিগ্রেশন ও কনফিগারেশন
- AI ওয়ার্কলোডের খরচ অপ্টিমাইজেশন
- AI-নির্দিষ্ট স্থাপনজনিত সমস্যা সমাধান

### শেখার লক্ষ্য

এই সুসংগঠিত কোর্সটি সম্পন্ন করলে আপনি:
- **AZD-এর মৌলিক বিষয়গুলোতে দক্ষতা অর্জন করবেন**: মূল ধারণা, ইনস্টলেশন এবং কনফিগারেশন
- **AI অ্যাপ্লিকেশন স্থাপন করবেন**: Microsoft Foundry সার্ভিসের সঙ্গে AZD ব্যবহার করবেন
- **Infrastructure as Code বাস্তবায়ন করবেন**: Bicep টেমপ্লেট দিয়ে Azure রিসোর্স পরিচালনা করবেন
- **স্থাপনজনিত সমস্যা সমাধান করবেন**: সাধারণ সমস্যা সমাধান ও ডিবাগ করবেন
- **প্রোডাকশনের জন্য অপ্টিমাইজ করবেন**: নিরাপত্তা, স্কেলিং, মনিটরিং এবং খরচ ব্যবস্থাপনা
- **মাল্টি-এজেন্ট সমাধান তৈরি করবেন**: জটিল AI আর্কিটেকচার স্থাপন করবেন

## শুরুর আগে: অ্যাকাউন্ট, অ্যাক্সেস ও পূর্বশর্ত

প্রথম অধ্যায় শুরু করার আগে নিশ্চিত করুন যে নিচের বিষয়গুলো প্রস্তুত আছে। এই গাইডের পরবর্তী ইনস্টলেশন ধাপগুলো ধরে নেয় যে এই প্রাথমিক বিষয়গুলো ইতিমধ্যে সম্পন্ন হয়েছে।

- **একটি Azure সাবস্ক্রিপশন**: আপনি কাজের জন্য ব্যবহৃত বিদ্যমান সাবস্ক্রিপশন বা নিজের অ্যাকাউন্ট ব্যবহার করতে পারেন, অথবা শুরু করার জন্য একটি [বিনামূল্যের ট্রায়াল](https://aka.ms/azurefreetrial) তৈরি করতে পারেন।
- **Azure রিসোর্স তৈরির অনুমতি**: অধিকাংশ অনুশীলনের জন্য আপনার অন্তত **Contributor** লক্ষ্য সাবস্ক্রিপশন বা রিসোর্স গ্রুপে অ্যাক্সেস থাকা উচিত। কিছু অধ্যায়ে রিসোর্স গ্রুপ, ম্যানেজড আইডেন্টিটি এবং RBAC অ্যাসাইনমেন্ট তৈরি করার অনুমতিও ধরে নেওয়া হতে পারে।
- [**একটি GitHub অ্যাকাউন্ট**](https://github.com): রিপোজিটরি ফর্ক করা, নিজের পরিবর্তনগুলো ট্র্যাক করা এবং কর্মশালার জন্য GitHub Codespaces ব্যবহার করতে এটি কাজে লাগবে।
- **টেমপ্লেট রানটাইমের পূর্বশর্ত**: কিছু টেমপ্লেটের জন্য Node.js, Python, Java বা Docker-এর মতো স্থানীয় টুল প্রয়োজন। শুরু করার আগে সেটআপ যাচাইকারী চালান, যাতে প্রয়োজনীয় কোনো টুল অনুপস্থিত থাকলে তা আগেই জানতে পারেন।
- **টার্মিনাল ব্যবহারের প্রাথমিক ধারণা**: বিশেষজ্ঞ হওয়ার দরকার নেই, তবে নিচের মতো কমান্ড চালাতে স্বচ্ছন্দ হওয়া উচিত `git clone`, `azd auth login`, এবং `azd up`.

> **এন্টারপ্রাইজ সাবস্ক্রিপশনে কাজ করা?**
> আপনার Azure পরিবেশ কোনো প্রশাসক পরিচালনা করলে, যে সাবস্ক্রিপশন বা রিসোর্স গ্রুপ ব্যবহার করার পরিকল্পনা করছেন সেখানে রিসোর্স স্থাপন করতে পারবেন কি না তা আগেই নিশ্চিত করুন। না পারলে, শুরু করার আগে একটি স্যান্ডবক্স সাবস্ক্রিপশন বা Contributor অ্যাক্সেসের জন্য অনুরোধ করুন।

> **Azure-এ নতুন??**
> নিজের Azure ট্রায়াল বা pay-as-you-go সাবস্ক্রিপশন দিয়ে শুরু করুন এখানে https://aka.ms/azurefreetrial যাতে টেন্যান্ট-স্তরের অনুমোদনের জন্য অপেক্ষা না করেই শুরু থেকে শেষ পর্যন্ত অনুশীলনগুলো সম্পন্ন করতে পারেন।

## 🗺️ কোর্সের মানচিত্র: অধ্যায় অনুযায়ী দ্রুত নেভিগেশন

প্রতিটি অধ্যায়ে শেখার লক্ষ্য, দ্রুত শুরু করার নির্দেশনা এবং অনুশীলনসহ একটি আলাদা README রয়েছে:

| অধ্যায় | বিষয় | পাঠ | সময়কাল | কঠিনতার মাত্রা |
|---------|-------|---------|----------|------------|
| **[অধ্যায় ১: ভিত্তি](docs/chapter-01-foundation/README.md)** | শুরু করা | [AZD-এর মৌলিক বিষয়](docs/chapter-01-foundation/azd-basics.md) &#124; [ইনস্টলেশন](docs/chapter-01-foundation/installation.md) &#124; [প্রথম প্রজেক্ট](docs/chapter-01-foundation/first-project.md) | ৩০-৪৫ মিনিট | ⭐ |
| **[অধ্যায় ২: AI ডেভেলপমেন্ট](docs/chapter-02-ai-development/README.md)** | AI-প্রথম অ্যাপ | [Foundry ইন্টিগ্রেশন](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [AI এজেন্ট](docs/chapter-02-ai-development/agents.md) &#124; [মডেল স্থাপন](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [কর্মশালা](docs/chapter-02-ai-development/ai-workshop-lab.md) | ১-২ ঘণ্টা | ⭐⭐ |
| **[অধ্যায় ৩: কনফিগারেশন](docs/chapter-03-configuration/README.md)** | প্রমাণীকরণ ও নিরাপত্তা | [কনফিগারেশন](docs/chapter-03-configuration/configuration.md) &#124; [প্রমাণীকরণ ও নিরাপত্তা](docs/chapter-03-configuration/authsecurity.md) | ৪৫-৬০ মিনিট | ⭐⭐ |
| **[অধ্যায় ৪: অবকাঠামো](docs/chapter-04-infrastructure/README.md)** | IaC ও স্থাপন | [স্থাপন নির্দেশিকা](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [প্রভিশনিং](docs/chapter-04-infrastructure/provisioning.md) | ১-১.৫ ঘণ্টা | ⭐⭐⭐ |
| **[অধ্যায় ৫: মাল্টি-এজেন্ট](docs/chapter-05-multi-agent/README.md)** | AI এজেন্ট সমাধান | [খুচরা বিক্রির পরিস্থিতি](examples/retail-scenario.md) &#124; [সমন্বয়ের ধরন](docs/chapter-06-pre-deployment/coordination-patterns.md) | ২-৩ ঘণ্টা | ⭐⭐⭐⭐ |
| **[অধ্যায় ৬: স্থাপনের পূর্বপ্রস্তুতি](docs/chapter-06-pre-deployment/README.md)** | পরিকল্পনা ও যাচাইকরণ | [প্রি-ফ্লাইট যাচাই](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [সক্ষমতা পরিকল্পনা](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [SKU নির্বাচন](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [অ্যাপ ইনসাইটস](docs/chapter-06-pre-deployment/application-insights.md) | ১ ঘণ্টা | ⭐⭐ |
| **[অধ্যায় ৭: সমস্যা সমাধান](docs/chapter-07-troubleshooting/README.md)** | ডিবাগ ও সমাধান | [সাধারণ সমস্যা](docs/chapter-07-troubleshooting/common-issues.md) &#124; [ডিবাগিং](docs/chapter-07-troubleshooting/debugging.md) &#124; [AI-সংক্রান্ত সমস্যা](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | ১-১.৫ ঘণ্টা | ⭐⭐ |
| **[অধ্যায় ৮: প্রোডাকশন](docs/chapter-08-production/README.md)** | এন্টারপ্রাইজের ধরন | [প্রোডাকশনের অনুশীলন](docs/chapter-08-production/production-ai-practices.md) | ২-৩ ঘণ্টা | ⭐⭐⭐⭐ |
| **[🎓 কর্মশালা](workshop/README.md)** | হাতে-কলমে ল্যাব | [ভূমিকা](workshop/docs/instructions/0-Introduction.md) &#124; [নির্বাচন](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [যাচাইকরণ](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [বিশ্লেষণ](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [কনফিগারেশন](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [কাস্টমাইজেশন](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [পরিষ্কার করে বন্ধ করা](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [সমাপ্তি](workshop/docs/instructions/7-Wrap-up.md) | ৩-৪ ঘণ্টা | ⭐⭐ |

**কোর্সের মোট সময়কাল:** ~১০-১৪ ঘণ্টা | **দক্ষতার অগ্রগতি:** শিক্ষানবিশ → প্রোডাকশনের জন্য প্রস্তুত

---

## 📚 শেখার অধ্যায়সমূহ

*আপনার অভিজ্ঞতার স্তর ও লক্ষ্যের ভিত্তিতে শেখার পথ বেছে নিন*

### 🚀 অধ্যায় ১: ভিত্তি ও দ্রুত শুরু
**পূর্বশর্ত**: Azure সাবস্ক্রিপশন, কমান্ড লাইনের প্রাথমিক জ্ঞান  
**সময়কাল**: ৩০-৪৫ মিনিট  
**কঠিনতার মাত্রা**: ⭐

#### যা শিখবেন
- Azure Developer CLI-এর মৌলিক বিষয়গুলো বোঝা
- আপনার প্ল্যাটফর্মে AZD ইনস্টল করা
- সফলভাবে আপনার প্রথম স্থাপন সম্পন্ন করা

#### শেখার উপকরণ
- **🎯 এখান থেকে শুরু করুন**: [Azure Developer CLI কী?](#-what-is-azure-developer-cli-azd)
- **📖 তত্ত্ব**: [AZD-এর মৌলিক বিষয়](docs/chapter-01-foundation/azd-basics.md) - মূল ধারণা ও পরিভাষা
- **⚙️ সেটআপ**: [ইনস্টলেশন ও সেটআপ](docs/chapter-01-foundation/installation.md) - প্ল্যাটফর্মভিত্তিক নির্দেশিকা
- **🛠️ হাতে-কলমে**: [আপনার প্রথম প্রজেক্ট](docs/chapter-01-foundation/first-project.md) - ধাপে ধাপে টিউটোরিয়াল
- **📋 দ্রুত রেফারেন্স**: [কমান্ডের চিটশিট](resources/cheat-sheet.md)

#### ব্যবহারিক অনুশীলন
```bash
# Quick installation check
azd version

# Deploy your first application
azd init --template todo-nodejs-mongo .
azd up
```

**💡 অধ্যায় শেষে যা অর্জন করবেন**: AZD ব্যবহার করে Azure-এ একটি সাধারণ ওয়েব অ্যাপ্লিকেশন সফলভাবে স্থাপন করা

**✅ সাফল্য যাচাই:**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd init --template todo-nodejs-mongo  # Initializes project
azd up                  # Deploys to Azure
azd show                # Displays running app URL
# Application opens in browser and works
azd down --force --purge  # Cleans up resources
```

**📊 সময় বিনিয়োগ:** ৩০-৪৫ মিনিট  
**📈 শেষে দক্ষতার স্তর:** নিজে থেকেই সাধারণ অ্যাপ্লিকেশন স্থাপন করতে পারবেন

---

### 🤖 অধ্যায় ২: AI-প্রথম ডেভেলপমেন্ট (AI ডেভেলপারদের জন্য সুপারিশকৃত)
**পূর্বশর্ত**: অধ্যায় ১ সম্পন্ন  
**সময়কাল**: ১-২ ঘণ্টা  
**কঠিনতার মাত্রা**: ⭐⭐

#### যা শিখবেন
- AZD-এর সঙ্গে Microsoft Foundry ইন্টিগ্রেশন
- AI-চালিত অ্যাপ্লিকেশন স্থাপন
- AI সার্ভিসের কনফিগারেশন বোঝা

#### শেখার উপকরণ
- **🎯 এখান থেকে শুরু করুন**: [Microsoft Foundry ইন্টিগ্রেশন](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 AI এজেন্ট**: [AI এজেন্ট নির্দেশিকা](docs/chapter-02-ai-development/agents.md) - AZD দিয়ে বুদ্ধিমান এজেন্ট স্থাপন
- **📖 ধরন**: [AI মডেল স্থাপন](docs/chapter-02-ai-development/ai-model-deployment.md) - AI মডেল স্থাপন ও পরিচালনা
- **🛠️ কর্মশালা**: [AI কর্মশালার ল্যাব](docs/chapter-02-ai-development/ai-workshop-lab.md) - আপনার AI সমাধানগুলোকে AZD-এর জন্য প্রস্তুত করুন
- **🎥 ইন্টার‌্যাক্টিভ নির্দেশিকা**: [কর্মশালার উপকরণ](workshop/README.md) - MkDocs দিয়ে ব্রাউজারভিত্তিক শেখা * DevContainer পরিবেশ
- **📋 টেমপ্লেট**: [Microsoft Foundry টেমপ্লেট](#featured-microsoft-foundry-templates)
- **📝 উদাহরণ**: [AZD স্থাপনের উদাহরণ](examples/README.md)

#### ব্যবহারিক অনুশীলন
```bash
# Deploy your first AI application
azd init --template azure-search-openai-demo .
azd up

# Try additional AI templates
azd init --template openai-chat-app-quickstart .
azd init --template agent-openai-python-prompty .
```

**💡 অধ্যায় শেষে যা অর্জন করবেন**: RAG সক্ষমতাসহ AI-চালিত চ্যাট অ্যাপ্লিকেশন স্থাপন ও কনফিগার করা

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

**📊 সময় বিনিয়োগ:** ১-২ ঘণ্টা  
**📈 শেষে দক্ষতার স্তর:** AI শেখার অ্যাপ্লিকেশন স্থাপন করতে এবং প্রোডাকশনের জন্য প্রস্তুত করতে অতিরিক্ত কী প্রয়োজন তা চিহ্নিত করতে পারবেন
**💰 খরচ সম্পর্কে সচেতনতা:** বুঝুন $80-150/মাসিক ডেভেলপমেন্ট খরচ, $300-3500/মাসিক প্রোডাকশন খরচ

#### 💰 AI স্থাপনের খরচ বিবেচনা

**ডেভেলপমেন্ট পরিবেশ (আনুমানিক $80-150/মাস):**
- Microsoft Foundry Models (ব্যবহার অনুযায়ী পরিশোধ): $0-50/মাস (টোকেন ব্যবহারের ওপর নির্ভরশীল)
- AI Search (Basic স্তর): $75/মাস
- Container Apps (ব্যবহারভিত্তিক): $0-20/মাস
- স্টোরেজ (Standard): $1-5/মাস

**প্রোডাকশন পরিবেশ (আনুমানিক $300-3,500+/মাস):**
- Microsoft Foundry Models (ধারাবাহিক পারফরম্যান্সের জন্য PTU): $3,000+/মাস অথবা বেশি ব্যবহারে Pay-as-you-go
- AI Search (Standard স্তর): $250/মাস
- Container Apps (Dedicated): $50-100/মাস
- Application Insights: $5-50/মাস
- স্টোরেজ (Premium): $10-50/মাস

**💡 খরচ অপ্টিমাইজ করার পরামর্শ:**
- মডেল ইনফারেন্সের মূল্য এবং আপনার অ্যাকাউন্টে প্রযোজ্য ক্রেডিট যাচাই করুন; Azure OpenAI-তে সবার জন্য প্রযোজ্য ৫০,০০০ টোকেনের মাসিক বিনামূল্যের সীমা নেই
- চালান `azd down` নির্বাচিত পরিবেশ পর্যালোচনা করার পর, আর প্রয়োজন না হলে রিসোর্স মুছে ফেলতে
- ব্যবহারভিত্তিক বিলিং দিয়ে শুরু করুন; শুধু প্রোডাকশনের জন্য PTU-তে উন্নীত করুন
- ব্যবহার করুন `azd provision --preview` পরিকল্পিত অবকাঠামো পরীক্ষা করতে, তারপর Azure Pricing Calculator দিয়ে তৈরি হওয়া রিসোর্সগুলোর মূল্য হিসাব করুন
- স্বয়ংক্রিয় স্কেলিং চালু করুন: শুধু প্রকৃত ব্যবহারের জন্য অর্থ দিন

**খরচ পর্যবেক্ষণ:**
```bash
# Inspect planned resources (this does not calculate prices)
azd provision --preview

# Monitor actual costs in Azure Portal
az consumption budget list --resource-group <your-rg>
```

---

### ⚙️ অধ্যায় ৩: কনফিগারেশন ও প্রমাণীকরণ
**পূর্বশর্ত**: অধ্যায় ১ সম্পন্ন  
**সময়কাল**: ৪৫-৬০ মিনিট  
**কঠিনতার মাত্রা**: ⭐⭐

#### যা শিখবেন
- পরিবেশ কনফিগারেশন ও ব্যবস্থাপনা
- প্রমাণীকরণ ও নিরাপত্তার সেরা অনুশীলন
- রিসোর্সের নামকরণ ও সংগঠন

#### শেখার উপকরণ
- **📖 কনফিগারেশন**: [কনফিগারেশন নির্দেশিকা](docs/chapter-03-configuration/configuration.md) - পরিবেশ সেটআপ
- **🔐 নিরাপত্তা**: [প্রমাণীকরণের ধরন ও ম্যানেজড আইডেন্টিটি](docs/chapter-03-configuration/authsecurity.md) - প্রমাণীকরণের ধরন
- **📝 উদাহরণ**: [ডেটাবেস অ্যাপের উদাহরণ](examples/database-app/README.md) - AZD ডেটাবেসের উদাহরণ

#### ব্যবহারিক অনুশীলন
- একাধিক পরিবেশ কনফিগার করুন (dev, staging, prod)
- ম্যানেজড আইডেন্টিটি প্রমাণীকরণ সেট আপ করুন
- পরিবেশভিত্তিক কনফিগারেশন বাস্তবায়ন করুন

**💡 অধ্যায় শেষে যা অর্জন করবেন**: যথাযথ প্রমাণীকরণ ও নিরাপত্তাসহ একাধিক পরিবেশ পরিচালনা করা

---

### 🏗️ অধ্যায় ৪: Infrastructure as Code ও স্থাপন
**পূর্বশর্ত**: অধ্যায় ১-৩ সম্পন্ন  
**সময়কাল**: ১-১.৫ ঘণ্টা  
**কঠিনতার মাত্রা**: ⭐⭐⭐

#### যা শিখবেন
- উন্নত স্থাপনের ধরন
- Bicep দিয়ে Infrastructure as Code
- রিসোর্স প্রভিশনিংয়ের কৌশল

#### শেখার উপকরণ
- **📖 স্থাপন**: [স্থাপন নির্দেশিকা](docs/chapter-04-infrastructure/deployment-guide.md) - সম্পূর্ণ কর্মপ্রবাহ
- **🏗️ প্রভিশনিং**: [রিসোর্স প্রভিশনিং](docs/chapter-04-infrastructure/provisioning.md) - Azure রিসোর্স ব্যবস্থাপনা
- **📝 উদাহরণ**: [Container App-এর উদাহরণ](../../examples/container-app) - কনটেইনারভিত্তিক স্থাপন

#### ব্যবহারিক অনুশীলন
- কাস্টম Bicep টেমপ্লেট তৈরি করুন
- বহু-সার্ভিস অ্যাপ্লিকেশন স্থাপন করুন
- ব্লু-গ্রিন স্থাপনের কৌশল বাস্তবায়ন করুন

**💡 অধ্যায় শেষে যা অর্জন করবেন**: কাস্টম অবকাঠামো টেমপ্লেট ব্যবহার করে জটিল বহু-সার্ভিস অ্যাপ্লিকেশন স্থাপন করা

---

### 🎯 অধ্যায় ৫: মাল্টি-এজেন্ট AI সমাধান (উন্নত)
**পূর্বশর্ত**: অধ্যায় ১-২ সম্পন্ন  
**সময়কাল**: ২-৩ ঘণ্টা  
**কঠিনতার মাত্রা**: ⭐⭐⭐⭐

#### যা শিখবেন
- মাল্টি-এজেন্ট আর্কিটেকচারের ধরন
- এজেন্ট অর্কেস্ট্রেশন ও সমন্বয়
- প্রোডাকশনের জন্য প্রস্তুত AI স্থাপন

#### শেখার উপকরণ
- **🤖 উল্লেখযোগ্য নকশা**: [খুচরা বিক্রির মাল্টি-এজেন্ট সমাধান](examples/retail-scenario.md) - আর্কিটেকচারের নকশা, সম্পূর্ণ অ্যাপ্লিকেশন নয়
- **🛠️ ARM টেমপ্লেট**: [ARM টেমপ্লেট প্যাকেজ](../../examples/retail-multiagent-arm-template) - অবকাঠামোর প্রাথমিক কাঠামো; পূর্বশর্ত এবং অনুপস্থিত অ্যাপ্লিকেশন উপাদানগুলো পর্যালোচনা করুন
- **📖 আর্কিটেকচার**: [মাল্টি-এজেন্ট সমন্বয়ের ধরন](docs/chapter-06-pre-deployment/coordination-patterns.md) - ধরন

#### ব্যবহারিক অনুশীলন
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 অধ্যায়ের ফলাফল**: মাল্টি-এজেন্ট নকশা বুঝুন এবং অবকাঠামোর প্রাথমিক কাঠামোর বাইরে কী কী বাস্তবায়ন, যাচাইকরণ ও পরিচালনামূলক কাজ প্রয়োজন, তা শনাক্ত করুন

---

### 🔍 অধ্যায় ৬: স্থাপনের আগে যাচাইকরণ ও পরিকল্পনা
**পূর্বশর্ত**: অধ্যায় ৪ সম্পন্ন  
**সময়কাল**: ১ ঘণ্টা  
**জটিলতা**: ⭐⭐

#### আপনি যা শিখবেন
- সক্ষমতা পরিকল্পনা এবং রিসোর্স যাচাইকরণ
- SKU নির্বাচনের কৌশল
- প্রি-ফ্লাইট পরীক্ষা এবং স্বয়ংক্রিয়করণ

#### শেখার উপকরণ
- **📊 পরিকল্পনা**: [সক্ষমতা পরিকল্পনা](docs/chapter-06-pre-deployment/capacity-planning.md) - রিসোর্স যাচাইকরণ
- **💰 নির্বাচন**: [SKU নির্বাচন](docs/chapter-06-pre-deployment/sku-selection.md) - সাশ্রয়ী পছন্দ
- **✅ যাচাইকরণ**: [প্রি-ফ্লাইট পরীক্ষা](docs/chapter-06-pre-deployment/preflight-checks.md) - স্বয়ংক্রিয় স্ক্রিপ্ট

#### ব্যবহারিক অনুশীলন
- সক্ষমতা যাচাইকরণ স্ক্রিপ্ট চালান
- খরচ কমাতে SKU নির্বাচন অপ্টিমাইজ করুন
- স্থাপনের আগে স্বয়ংক্রিয় পরীক্ষা বাস্তবায়ন করুন

**💡 অধ্যায়ের ফলাফল**: স্থাপনের আগে তা যাচাই ও অপ্টিমাইজ করুন

---

### 🚨 অধ্যায় ৭: সমস্যা সমাধান ও ডিবাগিং
**পূর্বশর্ত**: যেকোনো স্থাপন-সংক্রান্ত অধ্যায় সম্পন্ন  
**সময়কাল**: ১-১.৫ ঘণ্টা  
**জটিলতা**: ⭐⭐

#### আপনি যা শিখবেন
- পদ্ধতিগত ডিবাগিংয়ের উপায়
- সাধারণ সমস্যা ও সমাধান
- AI-নির্দিষ্ট সমস্যা সমাধান

#### শেখার উপকরণ
- **🔧 সাধারণ সমস্যা**: [সাধারণ সমস্যা](docs/chapter-07-troubleshooting/common-issues.md) - প্রায়শই জিজ্ঞাসিত প্রশ্ন ও সমাধান
- **🕵️ ডিবাগিং**: [ডিবাগিং নির্দেশিকা](docs/chapter-07-troubleshooting/debugging.md) - ধাপে ধাপে কৌশল
- **🤖 AI সমস্যা**: [AI-নির্দিষ্ট সমস্যা সমাধান](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - AI পরিষেবার সমস্যা

#### ব্যবহারিক অনুশীলন
- স্থাপন ব্যর্থতার কারণ নির্ণয় করুন
- প্রমাণীকরণ-সংক্রান্ত সমস্যা সমাধান করুন
- AI পরিষেবার সংযোগ ডিবাগ করুন

**💡 অধ্যায়ের ফলাফল**: প্রচলিত স্থাপন-সংক্রান্ত সমস্যা নিজে থেকে শনাক্ত ও সমাধান করুন

---

### 🏢 অধ্যায় ৮: প্রোডাকশন ও এন্টারপ্রাইজের ধরন
**পূর্বশর্ত**: অধ্যায় ১-৪ সম্পন্ন  
**সময়কাল**: ২-৩ ঘণ্টা  
**জটিলতা**: ⭐⭐⭐⭐

#### আপনি যা শিখবেন
- প্রোডাকশনে স্থাপনের কৌশল
- এন্টারপ্রাইজ নিরাপত্তার ধরন
- পর্যবেক্ষণ ও খরচ অপ্টিমাইজেশন

#### শেখার উপকরণ
- **🏭 প্রোডাকশন**: [প্রোডাকশন AI-এর সেরা অনুশীলন](docs/chapter-08-production/production-ai-practices.md) - এন্টারপ্রাইজের ধরন
- **📝 উদাহরণ**: [মাইক্রোসার্ভিসের উদাহরণ](../../examples/microservices) - জটিল আর্কিটেকচার
- **📊 পর্যবেক্ষণ**: [Application Insights ইন্টিগ্রেশন](docs/chapter-06-pre-deployment/application-insights.md) - পর্যবেক্ষণ

#### ব্যবহারিক অনুশীলন
- এন্টারপ্রাইজ নিরাপত্তার ধরন বাস্তবায়ন করুন
- পূর্ণাঙ্গ পর্যবেক্ষণ ব্যবস্থা স্থাপন করুন
- যথাযথ শাসনব্যবস্থাসহ প্রোডাকশনে স্থাপন করুন

**💡 অধ্যায়ের ফলাফল**: প্রোডাকশনের পূর্ণ সক্ষমতাসহ এন্টারপ্রাইজ-উপযোগী অ্যাপ্লিকেশন স্থাপন করুন

---

## 🎓 কর্মশালার পরিচিতি: হাতে-কলমে শেখার অভিজ্ঞতা

> **⚠️ কর্মশালার অবস্থা: সক্রিয় উন্নয়ন চলছে**  
> কর্মশালার উপকরণগুলো বর্তমানে তৈরি ও পরিমার্জন করা হচ্ছে। মূল মডিউলগুলো কার্যকর, তবে কিছু উন্নত অংশ অসম্পূর্ণ। সব বিষয়বস্তু সম্পূর্ণ করার জন্য আমরা সক্রিয়ভাবে কাজ করছি। [অগ্রগতি দেখুন →](workshop/README.md)

### ইন্টারেক্টিভ কর্মশালার উপকরণ
**ব্রাউজারভিত্তিক টুল ও নির্দেশিত অনুশীলনের মাধ্যমে পূর্ণাঙ্গ হাতে-কলমে শিক্ষা**

আমাদের কর্মশালার উপকরণগুলো একটি সুসংগঠিত, ইন্টারেক্টিভ শেখার অভিজ্ঞতা দেয়, যা উপরের অধ্যায়ভিত্তিক পাঠ্যক্রমের পরিপূরক। কর্মশালাটি নিজস্ব গতিতে শেখা এবং প্রশিক্ষকের পরিচালনায় সেশন—উভয়ের জন্যই তৈরি।

#### 🛠️ কর্মশালার বৈশিষ্ট্য
- **ব্রাউজারভিত্তিক ইন্টারফেস**: অনুসন্ধান, কপি এবং থিমের সুবিধাসহ MkDocs-চালিত পূর্ণাঙ্গ কর্মশালা
- **GitHub Codespaces ইন্টিগ্রেশন**: এক ক্লিকে ডেভেলপমেন্ট পরিবেশ স্থাপন
- **সুসংগঠিত শেখার ধাপ**: ৮টি মডিউলের নির্দেশিত অনুশীলন (মোট ৩-৪ ঘণ্টা)
- **ধাপে ধাপে পদ্ধতি**: পরিচিতি → নির্বাচন → যাচাইকরণ → কাঠামো বিশ্লেষণ → কনফিগারেশন → কাস্টমাইজেশন → অপসারণ → সমাপ্তি
- **ইন্টারেক্টিভ DevContainer পরিবেশ**: আগে থেকে কনফিগার করা টুল ও নির্ভরতা

#### 📚 কর্মশালার মডিউল কাঠামো
কর্মশালায় **ধাপে ধাপে সাজানো ৮টি মডিউলের পদ্ধতি** অনুসরণ করা হয়েছে, যা আপনাকে অনুসন্ধান থেকে স্থাপনে দক্ষতা অর্জন পর্যন্ত নিয়ে যাবে:

| মডিউল | বিষয় | আপনি যা করবেন | সময়কাল |
|--------|-------|----------------|----------|
| **0. পরিচিতি** | কর্মশালার পরিচিতি | শেখার উদ্দেশ্য, পূর্বশর্ত এবং কর্মশালার কাঠামো বুঝুন | ১৫ মিনিট |
| **1. নির্বাচন** | টেমপ্লেট খোঁজা | AZD টেমপ্লেটগুলো ঘুরে দেখুন এবং আপনার পরিস্থিতির জন্য উপযুক্ত AI টেমপ্লেটটি বেছে নিন | ২০ মিনিট |
| **2. যাচাইকরণ** | স্থাপন ও যাচাই | `azd up` দিয়ে টেমপ্লেটটি স্থাপন করুন এবং অবকাঠামোটি কাজ করছে কি না যাচাই করুন | ৩০ মিনিট |
| **3. কাঠামো বিশ্লেষণ** | কাঠামো বোঝা | টেমপ্লেটের আর্কিটেকচার, Bicep ফাইল এবং কোডের বিন্যাস ঘুরে দেখতে GitHub Copilot ব্যবহার করুন | ৩০ মিনিট |
| **4. কনফিগারেশন** | azure.yaml গভীরভাবে দেখা | `azure.yaml` কনফিগারেশন, লাইফসাইকেল হুক এবং পরিবেশ ভেরিয়েবল সম্পর্কে দক্ষতা অর্জন করুন | ৩০ মিনিট |
| **5. কাস্টমাইজেশন** | নিজের মতো করে নিন | AI Search, ট্রেসিং ও মূল্যায়ন সক্রিয় করুন এবং আপনার পরিস্থিতি অনুযায়ী কাস্টমাইজ করুন | ৪৫ মিনিট |
| **6. অপসারণ** | পরিষ্কার করা | `azd down --purge` দিয়ে নিরাপদে রিসোর্স অপসারণ করুন | ১৫ মিনিট |
| **7. সমাপ্তি** | পরবর্তী ধাপ | অর্জন ও মূল ধারণাগুলো পর্যালোচনা করুন এবং শেখার যাত্রা চালিয়ে যান | ১৫ মিনিট |

**কর্মশালার ধাপগুলো:**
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

#### 🎯 কর্মশালায় শেখার ফলাফল
কর্মশালাটি সম্পন্ন করে অংশগ্রহণকারীরা:
- **প্রোডাকশন AI অ্যাপ্লিকেশন স্থাপন করবেন**: Microsoft Foundry পরিষেবার সঙ্গে AZD ব্যবহার করবেন
- **মাল্টি-এজেন্ট আর্কিটেকচারে দক্ষতা অর্জন করবেন**: সমন্বিত AI এজেন্ট সমাধান বাস্তবায়ন করবেন
- **নিরাপত্তার সেরা অনুশীলন বাস্তবায়ন করবেন**: প্রমাণীকরণ ও অ্যাক্সেস নিয়ন্ত্রণ কনফিগার করবেন
- **স্কেল বৃদ্ধির জন্য অপ্টিমাইজ করবেন**: সাশ্রয়ী ও উচ্চ কর্মক্ষমতাসম্পন্ন স্থাপন নকশা করবেন
- **স্থাপন-সংক্রান্ত সমস্যা সমাধান করবেন**: প্রচলিত সমস্যাগুলো নিজে থেকে সমাধান করবেন

#### 📖 কর্মশালার উপকরণ
- **🎥 ইন্টারেক্টিভ নির্দেশিকা**: [কর্মশালার উপকরণ](workshop/README.md) - ব্রাউজারভিত্তিক শেখার পরিবেশ
- **📋 মডিউলভিত্তিক নির্দেশনা**:
  - [0. পরিচিতি](workshop/docs/instructions/0-Introduction.md) - কর্মশালার পরিচিতি ও উদ্দেশ্য
  - [1. নির্বাচন](workshop/docs/instructions/1-Select-AI-Template.md) - AI টেমপ্লেট খুঁজুন ও বেছে নিন
  - [2. যাচাইকরণ](workshop/docs/instructions/2-Validate-AI-Template.md) - টেমপ্লেট স্থাপন ও যাচাই করুন
  - [3. কাঠামো বিশ্লেষণ](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - টেমপ্লেটের আর্কিটেকচার ঘুরে দেখুন
  - [4. কনফিগারেশন](workshop/docs/instructions/4-Configure-AI-Template.md) - azure.yaml-এ দক্ষতা অর্জন করুন
  - [5. কাস্টমাইজেশন](workshop/docs/instructions/5-Customize-AI-Template.md) - আপনার পরিস্থিতি অনুযায়ী কাস্টমাইজ করুন
  - [6. অপসারণ](workshop/docs/instructions/6-Teardown-Infrastructure.md) - রিসোর্স পরিষ্কার করুন
  - [7. সমাপ্তি](workshop/docs/instructions/7-Wrap-up.md) - পর্যালোচনা ও পরবর্তী ধাপ
- **🛠️ AI কর্মশালা ল্যাব**: [AI কর্মশালা ল্যাব](docs/chapter-02-ai-development/ai-workshop-lab.md) - AI-কেন্দ্রিক অনুশীলন
- **💡 দ্রুত শুরু**: [কর্মশালা স্থাপনের নির্দেশিকা](workshop/README.md#browser-based-guide) - পরিবেশ কনফিগারেশন

**বিশেষভাবে উপযোগী**: কর্পোরেট প্রশিক্ষণ, বিশ্ববিদ্যালয়ের কোর্স, নিজস্ব গতিতে শেখা এবং ডেভেলপার বুটক্যাম্পের জন্য।

---

## 📖 গভীরভাবে জানুন: AZD-এর সক্ষমতা

প্রাথমিক বিষয়গুলোর বাইরেও, প্রোডাকশন স্থাপনের জন্য AZD শক্তিশালী বৈশিষ্ট্য সরবরাহ করে:

- **টেমপ্লেটভিত্তিক স্থাপন** - প্রচলিত অ্যাপ্লিকেশন বিন্যাসের জন্য আগে থেকে তৈরি টেমপ্লেট ব্যবহার করুন
- **কোড হিসেবে অবকাঠামো** - Bicep বা Terraform ব্যবহার করে Azure রিসোর্স পরিচালনা করুন  
- **সমন্বিত কর্মপ্রবাহ** - নির্বিঘ্নে অ্যাপ্লিকেশন সরবরাহ, স্থাপন ও পর্যবেক্ষণ করুন
- **ডেভেলপার-বান্ধব** - ডেভেলপারদের উৎপাদনশীলতা ও অভিজ্ঞতা উন্নত করার জন্য অপ্টিমাইজ করা

### **AZD + Microsoft Foundry: AI স্থাপনের জন্য আদর্শ**

**AI সমাধানের জন্য AZD কেন?** AI ডেভেলপারদের প্রধান চ্যালেঞ্জগুলো মোকাবিলা করে AZD:

- **AI-প্রস্তুত টেমপ্লেট** - Microsoft Foundry Models, Azure AI Services এবং ML ওয়ার্কলোডের জন্য আগে থেকে কনফিগার করা টেমপ্লেট
- **নিরাপদ AI স্থাপন** - AI পরিষেবা, API কী এবং মডেল এন্ডপয়েন্টের জন্য অন্তর্নির্মিত নিরাপত্তার ধরন  
- **প্রোডাকশন AI-এর ধরন** - স্কেলযোগ্য ও সাশ্রয়ী AI অ্যাপ্লিকেশন স্থাপনের সেরা অনুশীলন
- **এন্ড-টু-এন্ড AI কর্মপ্রবাহ** - মডেল ডেভেলপমেন্ট থেকে যথাযথ পর্যবেক্ষণসহ প্রোডাকশনে স্থাপন পর্যন্ত
- **খরচ অপ্টিমাইজেশন** - AI ওয়ার্কলোডের জন্য বুদ্ধিদীপ্ত রিসোর্স বরাদ্দ ও স্কেলিং কৌশল
- **Microsoft Foundry ইন্টিগ্রেশন** - Microsoft Foundry মডেল ক্যাটালগ ও এন্ডপয়েন্টের সঙ্গে নির্বিঘ্ন সংযোগ

---

## 🎯 টেমপ্লেট ও উদাহরণের সংগ্রহ

### উল্লেখযোগ্য: Microsoft Foundry টেমপ্লেট
**AI অ্যাপ্লিকেশন স্থাপন করলে এখান থেকে শুরু করুন!**

> **দ্রষ্টব্য:** এই টেমপ্লেটগুলো বিভিন্ন AI পদ্ধতির উদাহরণ দেখায়। কিছু Azure Samples-এর বাইরের, অন্যগুলো স্থানীয়ভাবে বাস্তবায়িত।

| টেমপ্লেট | অধ্যায় | জটিলতা | পরিষেবা | ধরন |
|----------|---------|------------|----------|------|
| [**AI চ্যাট শুরু করুন**](https://github.com/Azure-Samples/get-started-with-ai-chat) | অধ্যায় ২ | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | বাহ্যিক |
| [**AI এজেন্ট শুরু করুন**](https://github.com/Azure-Samples/get-started-with-ai-agents) | অধ্যায় ২ | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| বাহ্যিক |
| [**Azure Search + OpenAI ডেমো**](https://github.com/Azure-Samples/azure-search-openai-demo) | অধ্যায় ২ | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (ডিফল্ট) + Storage | বাহ্যিক |
| [**OpenAI চ্যাট অ্যাপের দ্রুত সূচনা**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | অধ্যায় ২ | ⭐ | AzureOpenAI + Container Apps + Application Insights | বাহ্যিক |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | অধ্যায় ৫ | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | বাহ্যিক |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | অধ্যায় ৮ | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | বাহ্যিক |
| [**খুচরা বিক্রির মাল্টি-এজেন্ট সমাধান**](examples/retail-scenario.md) | অধ্যায় ৫ | ⭐⭐⭐⭐ | প্রস্তাবিত আর্কিটেকচার ও অবকাঠামোর প্রাথমিক কাঠামো; অ্যাপ্লিকেশন বাস্তবায়ন প্রয়োজন | **স্থানীয় নকশা** |

### উল্লেখযোগ্য: সম্পূর্ণ শেখার পরিস্থিতি
**শেখার অধ্যায়ের সঙ্গে সংযুক্ত প্রোডাকশন-প্রস্তুত অ্যাপ্লিকেশন টেমপ্লেট**

| টেমপ্লেট | শেখার অধ্যায় | জটিলতা | শেখার মূল বিষয় |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | অধ্যায় ২ | ⭐ | AI স্থাপনের মৌলিক ধরন |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | অধ্যায় ২ | ⭐⭐ | Azure AI Search দিয়ে RAG বাস্তবায়ন |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | অধ্যায় ২ | ⭐⭐ | এজেন্টভিত্তিক চ্যাট এবং নমুনানির্দিষ্ট মূল্যায়ন পরীক্ষা |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | অধ্যায় ৫ | ⭐⭐⭐ | এজেন্ট ফ্রেমওয়ার্ক ও ফাংশন কলিং |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | অধ্যায় ৮ | ⭐⭐⭐ | এন্টারপ্রাইজ AI সমন্বয় |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | অধ্যায় ৫ | ⭐⭐⭐⭐ | Customer এবং Inventory এজেন্টসহ মাল্টি-এজেন্ট আর্কিটেকচার |

### উদাহরণের ধরন অনুযায়ী শেখা

> **📌 স্থানীয় বনাম বাহ্যিক উদাহরণ:**  
> **স্থানীয় উদাহরণ** (এই রিপোজিটরিতে) = বাস্তবায়নের অবস্থা ও পূর্বশর্ত জানতে উদাহরণটির README দেখুন
> **বাহ্যিক উদাহরণ** (Azure Samples) = লিংক করা রিপোজিটরি থেকে ক্লোন করুন

#### স্থানীয় উদাহরণ (ব্যবহারের জন্য প্রস্তুত)
- [**খুচরা বিক্রির মাল্টি-এজেন্ট সমাধান**](examples/retail-scenario.md) - ARM অবকাঠামোর প্রাথমিক কাঠামোসহ আর্কিটেকচারের নকশা
  - Customer এবং Inventory এজেন্টের প্রস্তাবিত ভূমিকা
  - পর্যবেক্ষণ, মূল্যায়ন এবং অ্যাপ্লিকেশন কোড বাস্তবায়ন ও যাচাই করতে হবে
  - শুধু রিসোর্স সরবরাহ করলেই কার্যকর খুচরা বিক্রির অ্যাপ্লিকেশন তৈরি হয় না

#### স্থানীয় উদাহরণ - কন্টেইনার অ্যাপ্লিকেশন (অধ্যায় ২-৫)
**এই রিপোজিটরিতে কন্টেইনার স্থাপনের পূর্ণাঙ্গ উদাহরণ:**
- [**কন্টেইনার অ্যাপের উদাহরণ**](examples/container-app/README.md) - কন্টেইনারভিত্তিক স্থাপনের পূর্ণাঙ্গ নির্দেশিকা
  - [সরল Flask API](../../examples/container-app/simple-flask-api) - শূন্যে স্কেল করার সুবিধাসহ মৌলিক REST API
  - [মাইক্রোসার্ভিস আর্কিটেকচার](../../examples/container-app/microservices) - দুটি পরিষেবার শেখার নমুনা; প্রোডাকশনের জন্য আরও উন্নয়ন প্রয়োজন
  - দ্রুত শুরু, প্রোডাকশন এবং উন্নত স্থাপন পদ্ধতি
  - পর্যবেক্ষণ, নিরাপত্তা ও খরচ অপ্টিমাইজেশনের নির্দেশনা

#### বাহ্যিক উদাহরণ - সরল অ্যাপ্লিকেশন (অধ্যায় ১-২)
**শুরু করতে এই Azure Samples রিপোজিটরিগুলো ক্লোন করুন:**
- [সরল ওয়েব অ্যাপ - Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - স্থাপনের মৌলিক ধরন
- [স্ট্যাটিক ওয়েবসাইট - React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - স্ট্যাটিক কনটেন্ট স্থাপন
- [কনটেইনার অ্যাপ - Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - REST API স্থাপন

#### বাহ্যিক উদাহরণ - ডেটাবেস ইন্টিগ্রেশন (অধ্যায় ৩-৪)  
- [ডেটাবেস অ্যাপ - C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - ডেটাবেস সংযোগের ধরন
- [Functions + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - সার্ভারবিহীন ডেটা ওয়ার্কফ্লো

#### বাহ্যিক উদাহরণ - উন্নত প্যাটার্ন (অধ্যায় ৪-৮)
- [Java মাইক্রোসার্ভিস](https://github.com/Azure-Samples/java-microservices-aca-lab) - মাল্টি-সার্ভিস আর্কিটেকচার
- [Container Apps Jobs](https://github.com/Azure-Samples/container-apps-jobs) - ব্যাকগ্রাউন্ড প্রসেসিং  
- [এন্টারপ্রাইজ ML পাইপলাইন](https://github.com/Azure/mlops-v2) - MLOps রেফারেন্স প্যাটার্ন; সরাসরি ব্যবহারযোগ্য AZD টেমপ্লেট নয়

### বাহ্যিক টেমপ্লেট সংগ্রহ
- [**অফিশিয়াল AZD টেমপ্লেট গ্যালারি**](https://azure.github.io/awesome-azd/) - বাছাই করা অফিশিয়াল ও কমিউনিটি টেমপ্লেটের সংগ্রহ
- [**Azure Developer CLI টেমপ্লেট**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) - Microsoft Learn-এর টেমপ্লেট ডকুমেন্টেশন
- [**উদাহরণ ডিরেক্টরি**](examples/README.md) - বিস্তারিত ব্যাখ্যাসহ স্থানীয় শেখার উদাহরণ

---

## 📚 শেখার উপকরণ ও তথ্যসূত্র

### দ্রুত তথ্যসূত্র
- [**কমান্ড চিট শিট**](resources/cheat-sheet.md) - অধ্যায় অনুযায়ী সাজানো অপরিহার্য azd কমান্ড
- [**শব্দকোষ**](resources/glossary.md) - Azure ও azd পরিভাষা  
- [**প্রায়শই জিজ্ঞাসিত প্রশ্ন**](resources/faq.md) - শেখার অধ্যায় অনুযায়ী সাজানো সাধারণ প্রশ্ন
- [**অধ্যয়ন নির্দেশিকা**](resources/study-guide.md) - অনুশীলনের বিস্তৃত অনুশীলনী

### হাতে-কলমে কর্মশালা
- [**AI কর্মশালার ল্যাব**](docs/chapter-02-ai-development/ai-workshop-lab.md) - আপনার AI সমাধানগুলোকে AZD-তে স্থাপনযোগ্য করুন (২-৩ ঘণ্টা)
- [**ইন্টারেক্টিভ কর্মশালা**](workshop/README.md) - MkDocs ও GitHub Codespaces-সহ ৮টি মডিউলের নির্দেশিত অনুশীলন
  - ধাপগুলো হলো: পরিচিতি → নির্বাচন → যাচাই → বিশ্লেষণ → কনফিগারেশন → কাস্টমাইজেশন → অপসারণ → সমাপ্তি

### বাহ্যিক শেখার উপকরণ
- [Azure Developer CLI ডকুমেন্টেশন](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure মূল্য নির্ধারণ ক্যালকুলেটর](https://azure.microsoft.com/pricing/calculator/)
- [Azure-এর অবস্থা](https://status.azure.com/)

### আপনার এডিটরের জন্য AI Agent Skills
- [**skills.sh-এ Microsoft Azure Skills**](https://skills.sh/microsoft/github-copilot-for-azure) - Azure AI, Foundry, স্থাপন, ডায়াগনস্টিকস, খরচ অপ্টিমাইজেশনসহ আরও অনেক কিছুর জন্য ৩৭টি উন্মুক্ত এজেন্ট স্কিল। এগুলো GitHub Copilot, Cursor, Claude Code বা সমর্থিত যেকোনো এজেন্টে ইনস্টল করুন:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 দ্রুত সমস্যা সমাধানের নির্দেশিকা

**নতুনদের দেখা সাধারণ সমস্যা ও তাৎক্ষণিক সমাধান:**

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
- AI অ্যাপ্লিকেশন: ১৫-২৫ মিনিট (OpenAI প্রভিশনিং ধীরগতির)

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
<summary><strong>❌ স্থাপন করা অ্যাপ্লিকেশনের URL খুঁজে পাওয়া যাচ্ছে না</strong></summary>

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
- **সহায়তা নিন:** [Azure Discord](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 কোর্স সমাপ্তি ও সার্টিফিকেশন

### অগ্রগতি ট্র্যাকিং
প্রতিটি অধ্যায়ে আপনার শেখার অগ্রগতি ট্র্যাক করুন:

- [ ] **অধ্যায় ১**: ভিত্তি ও দ্রুত শুরু ✅
- [ ] **অধ্যায় ২**: AI-প্রথম ডেভেলপমেন্ট ✅  
- [ ] **অধ্যায় ৩**: কনফিগারেশন ও প্রমাণীকরণ ✅
- [ ] **অধ্যায় ৪**: কোড হিসেবে অবকাঠামো ও স্থাপন ✅
- [ ] **অধ্যায় ৫**: মাল্টি-এজেন্ট AI সমাধান ✅
- [ ] **অধ্যায় ৬**: স্থাপনের আগের যাচাই ও পরিকল্পনা ✅
- [ ] **অধ্যায় ৭**: সমস্যা সমাধান ও ডিবাগিং ✅
- [ ] **অধ্যায় ৮**: প্রোডাকশন ও এন্টারপ্রাইজ প্যাটার্ন ✅

### শেখা যাচাই
প্রতিটি অধ্যায় শেষ করার পর, নিচের কাজগুলোর মাধ্যমে আপনার জ্ঞান যাচাই করুন:
1. **ব্যবহারিক অনুশীলন**: অধ্যায়ের হাতে-কলমে স্থাপন সম্পন্ন করুন
2. **জ্ঞান যাচাই**: আপনার অধ্যায়ের FAQ অংশটি পর্যালোচনা করুন
3. **কমিউনিটি আলোচনা**: Azure Discord-এ আপনার অভিজ্ঞতা শেয়ার করুন
4. **পরবর্তী অধ্যায়**: পরবর্তী জটিলতার স্তরে এগিয়ে যান

### কোর্স সম্পন্ন করার সুবিধা
সব অধ্যায় সম্পন্ন করলে, আপনি অর্জন করবেন:
- **প্রোডাকশনের অভিজ্ঞতা**: Azure-এ বাস্তব AI অ্যাপ্লিকেশন স্থাপন করেছেন
- **পেশাগত দক্ষতা**: এন্টারপ্রাইজের জন্য প্রস্তুত স্থাপন-সক্ষমতা  
- **কমিউনিটির স্বীকৃতি**: Azure ডেভেলপার কমিউনিটির সক্রিয় সদস্য
- **ক্যারিয়ারে অগ্রগতি**: চাহিদাসম্পন্ন AZD ও AI স্থাপন-দক্ষতা

---

## 🤝 কমিউনিটি ও সহায়তা

### সহায়তা নিন
- **প্রযুক্তিগত সমস্যা**: [বাগ জানান এবং ফিচারের অনুরোধ করুন](https://github.com/microsoft/azd-for-beginners/issues)
- **শেখা-সংক্রান্ত প্রশ্ন**: [Microsoft Azure Discord কমিউনিটি](https://discord.gg/microsoft-azure) এবং [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **AI-নির্দিষ্ট সহায়তা**: যোগ দিন [![Microsoft Foundry Discord-এ](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **ডকুমেন্টেশন**: [Azure Developer CLI-এর অফিশিয়াল ডকুমেন্টেশন](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### Microsoft Foundry Discord কমিউনিটির অন্তর্দৃষ্টি

**কমিউনিটিতে আলোচিত বিষয়:**
- মাল্টি-সার্ভিস স্থাপন, ক্রেডেনশিয়াল ব্যবস্থাপনা এবং প্রোডাকশনের প্রস্তুতি
- AI-নির্দিষ্ট টেমপ্লেট, সমস্যা সমাধানের নির্দেশিকা এবং সর্বোত্তম অনুশীলন

**আমাদের কমিউনিটিতে যোগ দিয়ে:**
- আপনার AZD + AI অভিজ্ঞতা শেয়ার করুন এবং সহায়তা নিন
- নতুন AI টেমপ্লেটের প্রাথমিক প্রিভিউ পান
- AI স্থাপনের সর্বোত্তম অনুশীলনে অবদান রাখুন
- ভবিষ্যতের AI + AZD ফিচারের উন্নয়নে প্রভাব রাখুন

### কোর্সে অবদান রাখা
আপনাদের অবদানকে আমরা স্বাগত জানাই! বিস্তারিত জানতে পড়ুন [অবদান রাখার নির্দেশিকা](CONTRIBUTING.md) এ বিষয়ে:
- **কনটেন্টের উন্নতি**: বিদ্যমান অধ্যায় ও উদাহরণ আরও উন্নত করুন
- **নতুন উদাহরণ**: বাস্তব পরিস্থিতি ও টেমপ্লেট যোগ করুন  
- **অনুবাদ**: বহুভাষিক সহায়তা বজায় রাখতে সাহায্য করুন
- **বাগ রিপোর্ট**: নির্ভুলতা ও স্পষ্টতা বাড়ান
- **কমিউনিটির মানদণ্ড**: অন্তর্ভুক্তিমূলক কমিউনিটির নির্দেশিকা মেনে চলুন

---

## 📄 কোর্সের তথ্য

### লাইসেন্স
এই প্রকল্পটি MIT লাইসেন্সের অধীনে লাইসেন্সপ্রাপ্ত—বিস্তারিত জানতে দেখুন [LICENSE](../../LICENSE) ফাইলটি।

### Microsoft-এর সংশ্লিষ্ট শেখার উপকরণ

আমাদের দল আরও বিস্তৃত শেখার কোর্স তৈরি করে:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![নতুনদের জন্য LangChain4j](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![নতুনদের জন্য LangChain.js](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![নতুনদের জন্য LangChain](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / এজেন্ট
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
[![Copilot অ্যাডভেঞ্চার](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ কোর্স নেভিগেশন

**🚀 শেখা শুরু করতে প্রস্তুত??**

**নতুন শিক্ষার্থী**: শুরু করুন [অধ্যায় ১: ভিত্তি ও দ্রুত শুরু](#-chapter-1-foundation--quick-start)  
**AI ডেভেলপার**: সরাসরি যান [অধ্যায় ২: AI-প্রথম ডেভেলপমেন্ট](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
**অভিজ্ঞ ডেভেলপার**: শুরু করুন [অধ্যায় ৩: কনফিগারেশন ও প্রমাণীকরণ](#️-chapter-3-configuration--authentication)

**পরবর্তী ধাপ**: [অধ্যায় ১ শুরু করুন - AZD-এর প্রাথমিক বিষয়](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->