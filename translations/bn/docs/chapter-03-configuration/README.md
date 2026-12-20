# অধ্যায় ৩: কনফিগারেশন ও প্রমাণীকরণ

**📚 কোর্স**: [নতুনদের জন্য AZD](../../README.md) | **⏱️ সময়কাল**: ইন্টিগ্রেশন অনুশীলনসহ ৯০–১৫০ মিনিট | **⭐ জটিলতা**: মধ্যবর্তী

---

## সংক্ষিপ্ত বিবরণ

এই অধ্যায়ে Azure Developer CLI ডিপ্লয়মেন্টের জন্য পরিবেশ কনফিগারেশন, প্রমাণীকরণ পদ্ধতি এবং নিরাপত্তার সর্বোত্তম অনুশীলন আলোচনা করা হয়েছে।

> **পর্যালোচনার পরিধি:** অধ্যায়ের কমান্ডগুলো পর্যালোচনা করা হয়েছে `azd 1.37.2` নভেম্বরে।
> পৃথক [ডিসেম্বরের নমুনা যাচাই](../../examples/VALIDATION.md) ব্যবহার করে
> `azd 1.40.2` এবং এতে নির্বাচিত লাইভ Azure পরীক্ষা অন্তর্ভুক্ত রয়েছে, প্রতিটি পাঠের সব অংশ নয়।

## শেখার লক্ষ্য

এই অধ্যায় সম্পন্ন করার পর আপনি:
- AZD কনফিগারেশন হায়ারার্কি আয়ত্ত করবেন
- একাধিক পরিবেশ পরিচালনা করবেন (ডেভ, স্টেজিং, প্রোড)
- ম্যানেজড আইডেন্টিটির মাধ্যমে নিরাপদ প্রমাণীকরণ বাস্তবায়ন করবেন
- পরিবেশভিত্তিক সেটিংস কনফিগার করবেন

---

## 📚 পাঠসমূহ

| # | পাঠ | বিবরণ | সময় |
|---|--------|-------------|------|
| 1 | [কনফিগারেশন নির্দেশিকা](configuration.md) | পরিবেশ সেটআপ ও পরিচালনা | ৩০ মিনিট |
| 2 | [প্রমাণীকরণ ও নিরাপত্তা](authsecurity.md) | ম্যানেজড আইডেন্টিটি ও RBAC পদ্ধতি | ৩০ মিনিট |

---

## 🚀 দ্রুত শুরু

একটি **ইতিমধ্যে প্রাথমিকভাবে সেটআপ করা azd অ্যাপ্লিকেশনের**, মূল ডিরেক্টরি থেকে চালান, কোর্স রিপোজিটরি থেকে নয়। এগুলো আগে থেকেই থাকলে অব্যবহৃত পরিবেশের নাম ব্যবহার করুন।

```bash
# Create multiple environments
azd env new dev
azd env new staging
azd env new prod

# Switch environments
azd env select prod

# Set environment variables
azd env set AZURE_LOCATION eastus
azd env set SKU_NAME P1v3

# View configuration
azd env get-values
```

`SKU_NAME` উদাহরণস্বরূপ; আপনার টেমপ্লেট স্পষ্টভাবে ব্যবহার করলেই এটি অবকাঠামোকে প্রভাবিত করে। সাধারণ `azd env set` মান স্থানীয়ভাবে সাধারণ টেক্সট হিসেবে সংরক্ষিত হয়; এগুলো নিরাপদ গোপন তথ্য সংরক্ষণের ব্যবস্থা নয়।

---

## 🔧 কনফিগারেশন হায়ারার্কি

তিনটি পৃথক কনফিগারেশন ক্ষেত্র আলাদা রাখুন: বৈশ্বিক পছন্দসমূহ (`azd config`), প্রকল্পের কাঠামো (`azure.yaml`), এবং প্রতিটি পরিবেশের মান (`azd env`). ফ্ল্যাগ কেবল সেই সেটিংসই ওভাররাইড করে, যেগুলোকে সমর্থন করার জন্য সেগুলো তৈরি করা হয়েছে; যেকোনো পরিবেশ ভেরিয়েবলকে `azure.yaml` বা Bicep-এ সর্বজনীনভাবে ওভারলে করার কোনো ব্যবস্থা নেই।

---

## 🔐 নিরাপত্তার সর্বোত্তম অনুশীলন

```bash
# Runtime managed identity must be enabled in infrastructure and granted RBAC.
# To authenticate azd itself on an Azure host with an assigned identity:
# azd auth login --managed-identity

# Check AZD authentication status
azd auth login --check-status

# Optional: verify Azure CLI context if you plan to run az commands
az account show

# Re-authenticate if needed
azd auth login

# Optional: refresh Azure CLI authentication for az commands
az login
```

---

## 🔗 নেভিগেশন

| দিকনির্দেশ | অধ্যায় |
|-----------|---------|
| **আগের** | [অধ্যায় ২: AI ডেভেলপমেন্ট](../chapter-02-ai-development/README.md) |
| **পরবর্তী** | [অধ্যায় ৪: অবকাঠামো](../chapter-04-infrastructure/README.md) |

---

## 📖 সম্পর্কিত রিসোর্স

- [ডিপ্লয়মেন্ট-পূর্ব যাচাই](../chapter-06-pre-deployment/README.md)
- [সমস্যা সমাধান](../chapter-07-troubleshooting/common-issues.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->