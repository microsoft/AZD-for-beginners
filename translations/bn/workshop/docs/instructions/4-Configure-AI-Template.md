# ৪. একটি টেমপ্লেট কনফিগার করুন

> [!TIP]
> **এই মডিউল শেষে আপনি যা করতে পারবেন:**

    - [ ] Explain the purpose and structure of `azure.yaml`
    - [ ] Distinguish application services, infrastructure parameters, and lifecycle hooks
    - [ ] Configure the selected environment using inputs supported by the template
    - [ ] **Lab 4:** Review a configuration change before provisioning it

---

## ১. প্রকৃত টেমপ্লেট দিয়ে শুরু করুন

খুলুন [`azure.yaml` Get Started with AI Agents-এ থাকা](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/azure.yaml) আপনার সূচনাকৃত রিপোজিটরিতে। আপস্ট্রিম টেমপ্লেটটি এই কর্মশালা থেকে স্বাধীনভাবে পরিবর্তিত হতে পারে। নিচের **উদ্ধৃত অংশটি** ৪ নভেম্বর, ২০২৬-এ যাচাই করা হয়েছে; এটি সম্পূর্ণ ফাইলের বিকল্প নয়:

```yaml
# yaml-language-server: $schema=https://raw.githubusercontent.com/Azure/azure-dev/main/schemas/v1.0/azure.yaml.json
name: azd-get-started-with-ai-agents
metadata:
  template: azd-get-started-with-ai-agents@2.5.0
requiredVersions:
  azd: ">=1.14.0"
services:
  api_and_frontend:
    project: ./src
    language: py
    host: containerapp
    docker:
      image: api_and_frontend
      remoteBuild: true
```

- `name` AZD প্রজেক্ট শনাক্ত করে; `metadata.template` টেমপ্লেটের সংস্করণ নথিবদ্ধ করে।
- `requiredVersions.azd` টেমপ্লেটের ন্যূনতম সংস্করণ নির্ধারণ করে, পুরোনো CLI ব্যবহার চালিয়ে যাওয়ার সুপারিশ নয়। সমর্থিত AZD-এর বর্তমান সংস্করণ ব্যবহার করুন।
- `services` অ্যাপ্লিকেশন ডিপ্লয়মেন্টের লক্ষ্য নির্ধারণ করে। এই টেমপ্লেট তার Python API এবং ফ্রন্টএন্ডকে একসঙ্গে একটি Container Apps সার্ভিস হিসেবে ডিপ্লয় করে।
- `project` এর সাপেক্ষে `azure.yaml`.
- `remoteBuild` রিমোট কন্টেইনার বিল্ডের অনুরোধ করে। আপনার পরিচয়ের এখনও প্রয়োজনীয় Azure অনুমতি থাকা দরকার।

টেমপ্লেটের Bicep ফাইলগুলো `infra/`, শুধু `services` তালিকাটিই নয়, Microsoft Foundry, মডেল ডিপ্লয়মেন্ট, স্টোরেজ এবং ঐচ্ছিক AI Search-এর মতো রিসোর্স ঘোষণা করে।

## ২. লাইফসাইকেল হুকগুলো বুঝুন

পরীক্ষা করুন `hooks` বিভাগটি এবং টেমপ্লেট চালানোর আগে সেখানে উল্লেখিত স্ক্রিপ্টগুলো। পর্যালোচনা করা সংস্করণে রয়েছে:

| হুক | উদ্দেশ্য | গুরুত্বপূর্ণ আচরণ |
|------|---------|--------------------|
| `preup` | টেমপ্লেট এনভায়রনমেন্ট ইনপুটগুলো যাচাই করে `up` ওয়ার্কফ্লোর আগে | প্ল্যাটফর্ম-নির্দিষ্ট শেল স্ক্রিপ্টগুলো ব্যর্থ হলে ওয়ার্কফ্লো থামাতে পারে |
| `postdeploy` | অ্যাপ্লিকেশন ডিপ্লয়মেন্টের পর টেমপ্লেট-নির্দিষ্ট সেটআপ চালায় | পরীক্ষা করুন `continueOnError` এবং স্ক্রিপ্টের আউটপুট; সফল ডিপ্লয়মেন্ট মানেই এই নয় যে সেটআপের প্রতিটি কাজ সফল হয়েছে |

এই সংস্করণে **নেই** আগের `postprovision` / `write_env` হুকটি, যা আগের কর্মশালার উপকরণে দেখানো হয়েছে। আর নেই এমন স্ক্রিপ্টের হুক-রেফারেন্স কপি করবেন না।

হুক কী-গুলো লাইফসাইকেল ইভেন্ট নির্বাচন করে; `posix` এবং `windows` প্ল্যাটফর্মভিত্তিক ইমপ্লিমেন্টেশন নির্বাচন করে। `shell`, `run`, `interactive`, এবং `continueOnError` নির্বাহ নিয়ন্ত্রণ করে। এগুলো আপনার অনুমতিতে চালানো এক্সিকিউটেবল স্ক্রিপ্ট, তাই অ্যাপ্লিকেশন কোডের মতোই এগুলো পর্যালোচনা করুন।

সম্পূর্ণ লাইফসাইকেলের জন্য দেখুন [AZD hooks-এর ডকুমেন্টেশন](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility) .

## ৩. এনভায়রনমেন্ট ইনপুটগুলো পরিকাঠামো পর্যন্ত অনুসরণ করুন

সূচনা করা নমুনা রিপোজিটরি থেকে এই কমান্ডগুলো চালান:

```bash
azd env list
azd env get-value AZURE_ENV_NAME
azd env get-value AZURE_LOCATION
```

পরীক্ষা করুন `infra/main.parameters.json` টেমপ্লেটটি আসলে কোন এনভায়রনমেন্ট ভেরিয়েবল ব্যবহার করে তা দেখতে। `azd env set` দিয়ে কোনো ইচ্ছামতো নাম সেট করলেই Azure রিসোর্স স্বয়ংক্রিয়ভাবে পরিবর্তিত হয় না।

পর্যালোচনা করা ডিফল্টগুলোর মধ্যে রয়েছে:

| ইনপুট | ডিফল্ট / উদ্দেশ্য |
|-------|-------------------|
| `AZURE_AI_AGENT_MODEL_NAME` | `gpt-5-mini` |
| `AZURE_AI_AGENT_MODEL_VERSION` | `2025-08-07` |
| `AZURE_AI_AGENT_DEPLOYMENT_SKU` | `GlobalStandard` |
| `AZURE_AI_AGENT_DEPLOYMENT_CAPACITY` | `80`; কোটা ইউনিট মডেল এবং ডিপ্লয়মেন্টের ধরনের ওপর নির্ভর করে |
| `AZURE_AI_EMBED_MODEL_NAME` | `text-embedding-3-small` |
| `AZURE_AI_EMBED_DIMENSIONS` | `1536` |
| `USE_APPLICATION_INSIGHTS` | `true` |
| `USE_AZURE_AI_SEARCH_SERVICE` | `false` |
| `ENABLE_AZURE_MONITOR_TRACING` | `false` |
| `OTEL_INSTRUMENTATION_GENAI_CAPTURE_MESSAGE_CONTENT` | `false`; ডেটা ব্যবস্থাপনা পর্যালোচনা না করা পর্যন্ত নিষ্ক্রিয় রাখুন |

এগুলো নমুনা-নির্দিষ্ট ইনপুট, বৈশ্বিক AZD সেটিংস নয়। মডেল বেছে নেওয়ার আগে দেখুন [মডেল ও অঞ্চলের সমর্থনসংক্রান্ত ডকুমেন্টেশন](https://learn.microsoft.com/azure/ai-services/agents/concepts/model-region-support) এবং আপনার সাবস্ক্রিপশনের কোটা। প্রতিটি ক্যাপাসিটি ইউনিটকে প্রতি মিনিটে ১,০০০ টোকেন হিসেবে ধরে নেবেন না।

অন্য একটি চ্যাট মডেল বেছে নিতে, এর সামঞ্জস্যপূর্ণ **নাম, সংস্করণ, ফরম্যাট, SKU এবং ক্যাপাসিটি একসঙ্গে হালনাগাদ করুন**, অনুসরণ করে [নমুনার কাস্টমাইজেশন নির্দেশিকা](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deploy_customization.md). শুধু নাম পরিবর্তন করলে অসামঞ্জস্যপূর্ণ সংস্করণ বা ডিপ্লয়মেন্টের ধরন থেকে যেতে পারে।

## ৪. ল্যাব: ঐচ্ছিক সার্চ ও ট্রেসিং চালু করুন

> [!WARNING]
> **এই সেটিংগুলোতে বিলযোগ্য রিসোর্স যুক্ত হতে পারে**

    Check the planned resources and current Azure prices first. Provisioning preview is not a cost estimator. Enabling search does not create your custom document index or ingest a product catalog automatically.

```bash
azd env set USE_AZURE_AI_SEARCH_SERVICE true
azd env set USE_APPLICATION_INSIGHTS true
azd env set ENABLE_AZURE_MONITOR_TRACING true

# Inspect the infrastructure changes and any configured preview hooks
azd provision --preview

# Apply the resource changes and deploy the application
azd up
```

পরিকাঠামোর পরিবর্তনের জন্য প্রভিশনিং দরকার; `azd deploy` শুধু অ্যাপ্লিকেশন সার্ভিস ডিপ্লয় করে। সার্চ ইনডেক্সিং এবং সমর্থিত রিট্রিভাল বিকল্পের জন্য অনুসরণ করুন [AI Search নির্দেশিকা](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/ai_search.md). মনিটরিংয়ের জন্য অনুসরণ করুন [অবজারভেবিলিটি নির্দেশিকা](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/observability.md).

প্রম্পট//প্রতিক্রিয়ার বিষয়বস্তু ধারণ বাস্তব গ্রাহক-তথ্যের ক্ষেত্রে প্রয়োজনীয় সম্মতি, অ্যাক্সেস নিয়ন্ত্রণ, সংরক্ষণ নীতি এবং সংবেদনশীল তথ্য অপসারণের ব্যবস্থা ছাড়া চালু করবেন না।

## ৫. বিদ্যমান রিসোর্স এবং CI/CD

বিদ্যমান Foundry প্রজেক্ট পুনর্ব্যবহার করতে, নমুনার [বিদ্যমান রিসোর্স ব্যবহারের নির্দেশাবলি](https://github.com/Azure-Samples/get-started-with-ai-agents/blob/main/docs/deploy_customization.md#use-existing-resources)অনুসরণ করুন। সেটিং `AZURE_EXISTING_AIPROJECT_RESOURCE_ID` ডিপ্লয়মেন্টের পথ পরিবর্তন করে; সেই পরিস্থিতিতে টেমপ্লেট আপনার জন্য Application Insights বা AI Search তৈরি করে না। নির্ভরতাগুলো, রোল অ্যাসাইনমেন্ট এবং মডেল ডিপ্লয়মেন্ট স্পষ্টভাবে যাচাই করুন।

বিভাগটি `pipeline.variables` জেনারেট করা পাইপলাইনে পাঠানো মানগুলো নিয়ন্ত্রণ করে; এটি কোনো সিক্রেট স্টোর নয় এবং Azure রিসোর্স তৈরি করে না। অ্যাপে managed identity এবং CI/CD-এর জন্য OIDC ব্যবহার করাই ভালো। AZD এনভায়রনমেন্ট ফাইলগুলো প্লেইন টেক্সট, তাই সেগুলো কমিট করা উচিত নয়।

AZD বিশ্বস্ত, স্থানীয়ভাবে প্রস্তুত dotenv ফাইল ইমপোর্ট করতে সমর্থন করে:

```bash
azd env set --file .env
```

ইমপোর্ট করার আগে ফাইলটি পর্যালোচনা করুন, এবং শেয়ার করা টার্মিনাল বা CI লগে সিক্রেট থাকা এনভায়রনমেন্ট ফাইল প্রিন্ট করবেন না।

## ৬. আপনার বোঝাপড়া যাচাই করুন

- কোন `azure.yaml` সার্ভিসটি অ্যাপ্লিকেশন ডিপ্লয় করে?
- আপনার পরিবর্তন করা প্রতিটি মান কোন পরিকাঠামো প্যারামিটারে ব্যবহৃত হয়?
- কোন পরিবর্তনের জন্য শুধু ডিপ্লয়মেন্ট নয়, প্রভিশনিংও দরকার?
- নির্বাচিত অঞ্চল ও সাবস্ক্রিপশনে কি মডেলটি সমর্থিত এবং পর্যাপ্ত কোটা আছে?
- সব সেটআপ হুক কি সফলভাবে চলেছে, এবং ডিপ্লয় করা অ্যাপ্লিকেশনের আচরণ কি আপনি যাচাই করতে পারেন?

এগিয়ে যান [একটি টেমপ্লেট কাস্টমাইজ করুন](5-Customize-AI-Template.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->