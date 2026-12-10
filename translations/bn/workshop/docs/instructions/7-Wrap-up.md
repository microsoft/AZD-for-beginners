# ৭. সমাপ্তি ও পরবর্তী পদক্ষেপ

> [!TIP]
> **মূল বার্তাগুলো হলো**

    - [ ] AZD templates accelerate AI application development from days to hours
    - [ ] The Discovery → Deployment → Customization methodology provides a structured learning path
    - [ ] GitHub Copilot with MCP servers enables natural language exploration of complex codebases
    - [ ] Microsoft Foundry provides built-in observability, evaluation, and security testing

---

## ১. আপনি যা অর্জন করেছেন

অভিনন্দন! এই কর্মশালায় আপনি সফলভাবে:

| মডিউল | অর্জন |
|:---|:---|
| **মডিউল ১** | Azure Developer CLI সম্পর্কে জেনেছেন এবং একটি AI টেমপ্লেট বেছে নিয়েছেন |
| **মডিউল ২** | সম্পূর্ণ AI এজেন্ট সমাধান ডেপ্লয় ও যাচাই করেছেন |
| **মডিউল ৩** | এর আর্কিটেকচার বোঝার জন্য টেমপ্লেটটি বিশ্লেষণ করেছেন |
| **মডিউল ৪** | অন্বেষণ করেছেন `azure.yaml` কনফিগারেশন ও লাইফসাইকেল হুক |
| **মডিউল ৫** | নিজস্ব পরিস্থিতির জন্য টেমপ্লেটটি কাস্টমাইজ করেছেন |
| **মডিউল ৬** | পরিকাঠামো নিরাপদে সরিয়ে ফেলেছেন এবং রিসোর্স পরিচালনা করেছেন |

---

## ২. যেসব মূল ধারণা আয়ত্ত করেছেন

### Azure Developer CLI (azd)
- `azd init` টেমপ্লেট থেকে প্রজেক্ট শুরু করা
- `azd up` একটি কমান্ডে প্রভিশন ও ডেপ্লয় করা
- `azd env` এনভায়রনমেন্ট ভেরিয়েবল পরিচালনা করা
- `azd down` নিরাপদে রিসোর্স পরিষ্কার করা

### AZD টেমপ্লেটের কাঠামো
- `azure.yaml` কনফিগারেশন ও ডেপ্লয়মেন্ট হুক
- `infra/` Bicep ইনফ্রাস্ট্রাকচার অ্যাজ কোড
- `src/` অ্যাপ্লিকেশনের সোর্স কোড
- `scripts/` অটোমেশন ও সেটআপ স্ক্রিপ্ট

### Microsoft Foundry-এর সক্ষমতা
- বুদ্ধিমান সহকারীর জন্য AI Agent Service
- জ্ঞান পুনরুদ্ধারের জন্য File Search ও Azure AI Search
- অন্তর্নির্মিত ট্রেসিং, মনিটরিং ও মূল্যায়ন
- AI নিরাপত্তা যাচাইয়ের জন্য রেড টিমিং

---

## ৩. শেখার যাত্রা চালিয়ে যান

### পরবর্তী পদক্ষেপের সুপারিশ

| পথ | রিসোর্স | সময় |
|:---|:---|:---|
| **সম্পূর্ণ কোর্স** | [নতুনদের জন্য AZD পাঠ্যক্রম](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) | নিজের গতিতে |
| **অন্য টেমপ্লেট ব্যবহার করে দেখুন** | [Microsoft Foundry টেমপ্লেট](https://ai.azure.com/templates) | ১–২ ঘণ্টা |
| **বিস্তারিত জানুন** | [Azure Developer CLI ডকুমেন্টেশন](https://learn.microsoft.com/azure/developer/azure-developer-cli/) | চলমান |
| **কমিউনিটি** | [Azure Discord](https://aka.ms/foundry/discord) | আজই যোগ দিন! |

### এরপর ব্যবহার করে দেখার জন্য প্রস্তাবিত টেমপ্লেট

1. **[AI Chat দিয়ে শুরু করুন](https://github.com/Azure-Samples/get-started-with-ai-chat)** আপনার ডেটা নিয়ে সাধারণ চ্যাট
2. **[Azure Search OpenAI ডেমো](https://github.com/Azure-Samples/azure-search-openai-demo)** উন্নত RAG প্যাটার্ন
3. **[Contoso Chat](https://github.com/Azure-Samples/contoso-chat)** এন্টারপ্রাইজ রিটেইল পরিস্থিতি

---

## ৪. কর্মশালার চ্যালেঞ্জ

দক্ষতা যাচাই করতে প্রস্তুত? এই চ্যালেঞ্জগুলো চেষ্টা করে দেখুন:

| চ্যালেঞ্জ | বিবরণ | কঠিনতার মাত্রা |
|:---|:---|:---|
| **১. মাল্টি-এজেন্ট পরিস্থিতি** | অন্য কোনো শিল্পখাতের জন্য ডেপ্লয় ও কাস্টমাইজ করুন (যেমন, স্বাস্থ্যসেবা, অর্থায়ন) | ⭐⭐ |
| **২. কাস্টম জ্ঞানভান্ডার** | নিজের ডেটা ফাইল যোগ করুন এবং একটি কাস্টম সার্চ ইনডেক্স তৈরি করুন | ⭐⭐⭐ |
| **৩. প্রোডাকশন ডেপ্লয়মেন্ট** | CI/CD GitHub Actions ব্যবহার করে সেট আপ করুন `azd pipeline config` | ⭐⭐⭐⭐ |

---

## ৫. আপনার মতামত জানান

আপনার মতামত এই কর্মশালাকে উন্নত করতে আমাদের সাহায্য করে!

- **GitHub Issues**: [মতামত পোস্ট করুন](https://github.com/microsoft/azd-for-beginners/issues) ট্যাগ করুন `Workshop`
- **Discord**: যোগ দিন [Microsoft Foundry Discord](https://aka.ms/foundry/discord) পোস্ট করুন `#get-help`
- **অবদান**: পুল রিকোয়েস্ট জমা দিয়ে কর্মশালাটি উন্নত করতে সাহায্য করুন!

---

## ধন্যবাদ! 🎉

AZD for AI Developers কর্মশালা সম্পন্ন করার জন্য ধন্যবাদ। আমরা আশা করি, এই অভিজ্ঞতা Azure-এ AI অ্যাপ্লিকেশন তৈরি ও ডেপ্লয় করার দক্ষতা এবং আত্মবিশ্বাস জুগিয়েছে।

**তৈরি করে যান, শিখে যান, আর Azure AI ডেভেলপার কমিউনিটিতে আপনাকে স্বাগত!**

---

| | |
|:---|:---|
| **📚 কোর্সের মূল পৃষ্ঠা** | [নতুনদের জন্য AZD](https://github.com/microsoft/AZD-for-beginners/blob/main/README.md) |
| **📖 ডকুমেন্টেশন** | [Azure Developer CLI ডকস](https://learn.microsoft.com/azure/developer/azure-developer-cli/) |
| **🛠️ AI টেমপ্লেট** | [Microsoft Foundry টেমপ্লেট](https://ai.azure.com/templates) |
| **💬 কমিউনিটি** | [Azure Discord](https://aka.ms/foundry/discord) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->