# অধ্যায় ৪: Infrastructure as Code ও ডিপ্লয়মেন্ট

**📚 কোর্স**: [AZD For Beginners](../../README.md) | **⏱️ সময়কাল**: পড়তে ২–৩ ঘণ্টা; ডিপ্লয়মেন্ট অনুশীলনের জন্য অতিরিক্ত সময় রাখুন | **⭐ জটিলতা**: মধ্যবর্তী

---

## সংক্ষিপ্ত বিবরণ

এই অধ্যায়ে Infrastructure as Code (IaC) প্যাটার্ন, Bicep টেমপ্লেট, রিসোর্স প্রভিশনিং এবং Azure Developer CLI ব্যবহার করে ডিপ্লয়মেন্ট কৌশল নিয়ে আলোচনা করা হয়েছে।

> **পর্যালোচনার পরিধি:** এই অধ্যায়ের কমান্ডগুলো মিলিয়ে পর্যালোচনা করা হয়েছে `azd 1.37.2` নভেম্বরে।
> আলাদা [ডিসেম্বরের নমুনা যাচাইকরণ](../../examples/VALIDATION.md) ব্যবহার করে
> `azd 1.40.2` এবং এতে নির্বাচিত Azure পরিবেশে সরাসরি কিছু পরীক্ষা রয়েছে, তবে প্রতিটি পাঠের খণ্ডাংশ যাচাই করা হয়নি।

## শেখার উদ্দেশ্য

এই অধ্যায়টি সম্পন্ন করলে আপনি:
- Bicep টেমপ্লেটের কাঠামো ও সিনট্যাক্স বুঝতে পারবেন
- দিয়ে Azure রিসোর্স প্রভিশন করতে পারবেন `azd provision`
- দিয়ে অ্যাপ্লিকেশন ডিপ্লয় করতে পারবেন `azd deploy`
- ব্লু-গ্রিন এবং রোলিং ডিপ্লয়মেন্ট কৌশল বাস্তবায়ন করতে পারবেন

---

## 📚 পাঠসমূহ

| # | পাঠ | বিবরণ | সময় |
|---|--------|-------------|------|
| 1 | [রিসোর্স প্রভিশনিং](provisioning.md) | AZD দিয়ে Azure রিসোর্স ব্যবস্থাপনা | ৪৫ মিনিট |
| 2 | [ডিপ্লয়মেন্ট নির্দেশিকা](deployment-guide.md) | অ্যাপ্লিকেশন ডিপ্লয়মেন্ট কৌশল | ৪৫ মিনিট |
| 3 | [নিজস্ব টেমপ্লেট তৈরি](custom-templates.md) | পুনর্ব্যবহারযোগ্য azd টেমপ্লেট তৈরি ও প্রকাশ | ৩০ মিনিট |

---

## 🚀 দ্রুত শুরু

রিপোজিটরির রুট ডিরেক্টরি থেকে Docker চালু রেখে রক্ষণাবেক্ষণ করা Flask নমুনাটি ব্যবহার করুন।
প্রথমে প্রিভিউ করুন, তারপর শুধু আপনার নির্বাচিত শেখার পরিবেশে প্রভিশন ও ডিপ্লয় করুন।

```bash
cd examples/container-app/simple-flask-api
azd auth login
azd env new infrastructure-practice

# Preview what will be created
azd provision --preview

# Provision infrastructure only
azd provision

# Deploy code only
azd deploy

# Verify the application, not just provisioning
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

বিকল্পভাবে, `azd up` প্রভিশনিং ও ডিপ্লয়মেন্ট একত্রে করে; এটিকে চালাবেন না
অতিরিক্ত আবশ্যক ধাপ হিসেবে। যাচাইয়ের পর পর্যালোচনা করুন `azd down` এবং নিশ্চিত করুন
নির্বাচিত পরিবেশের রিসোর্সগুলো সরিয়ে ফেলা হয়েছে।

---

## 📁 AZD প্রকল্পের কাঠামো

```
my-project/
├── azure.yaml            # ← Project definition
├── infra/                # ← Infrastructure as Code
│   ├── main.bicep        # Entry point
│   ├── main.parameters.json
│   └── modules/          # Reusable components
│       ├── web.bicep
│       └── database.bicep
└── src/                  # Application code
    └── api/
```

---

## 🔧 প্রয়োজনীয় কমান্ড

| কমান্ড | বিবরণ |
|---------|-------------|
| `azd init` | প্রকল্প শুরু করুন |
| `azd provision` | Azure রিসোর্স তৈরি করুন |
| `azd deploy` | অ্যাপ্লিকেশনের কোড ডিপ্লয় করুন |
| `azd up` | প্রভিশন + ডিপ্লয় |
| `azd down` | নির্বাচিত পরিবেশের পরিচালিত রিসোর্সগুলো পর্যালোচনা ও মুছে ফেলুন |

---

## 🔗 নেভিগেশন

| দিক | অধ্যায় |
|-----------|---------|
| **পূর্ববর্তী** | [অধ্যায় ৩: কনফিগারেশন](../chapter-03-configuration/README.md) |
| **পরবর্তী** | [অধ্যায় ৫: মাল্টি-এজেন্ট সমাধান](../chapter-05-multi-agent/README.md) |

---

## 📖 সংশ্লিষ্ট রিসোর্স

- [ডিপ্লয়মেন্ট-পূর্ব যাচাই](../chapter-06-pre-deployment/README.md)
- [Container App-এর উদাহরণ](../../examples/container-app/README.md)
- [ডেটাবেস অ্যাপের উদাহরণ](../../examples/database-app/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->