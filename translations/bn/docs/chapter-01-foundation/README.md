# অধ্যায় ১: ভিত্তি ও দ্রুত শুরু

**📚 কোর্স**: [AZD For Beginners](../../README.md) | **⏱️ সময়কাল**: প্রথমবার স্থাপনসহ ৭৫–১২০ মিনিট; অতিরিক্ত অনুশীলনে আরও সময় লাগবে | **⭐ জটিলতা**: নবীন

---

## সংক্ষিপ্ত বিবরণ

এই অধ্যায়ে Azure Developer CLI (azd) এর মৌলিক বিষয়গুলোর পরিচয় দেওয়া হয়েছে। আপনি মূল ধারণাগুলো শিখবেন, সরঞ্জামগুলো ইনস্টল করবেন এবং Azure-এ আপনার প্রথম অ্যাপ্লিকেশন স্থাপন করবেন।

> **পর্যালোচনার পরিধি:** অধ্যায়ের কমান্ডগুলো এর সঙ্গে মিলিয়ে পর্যালোচনা করা হয়েছে `azd 1.37.2` নভেম্বরে।
> আলাদা [ডিসেম্বরের নমুনা যাচাই](../../examples/VALIDATION.md) ব্যবহার করে
> `azd 1.40.2` এবং এতে নির্বাচিত লাইভ Azure যাচাই অন্তর্ভুক্ত রয়েছে, প্রতিটি পাঠের খণ্ড নয়।

## শেখার লক্ষ্য

এই অধ্যায়টি সম্পন্ন করলে আপনি পারবেন:
- Azure Developer CLI কী এবং এটি Azure CLI থেকে কীভাবে আলাদা, তা বুঝতে
- আপনার প্ল্যাটফর্মে AZD ইনস্টল ও কনফিগার করতে
- এর সাহায্যে Azure-এ আপনার প্রথম অ্যাপ্লিকেশন স্থাপন করতে `azd up`
- এর সাহায্যে রিসোর্স পরিষ্কার করতে `azd down`

---

## 📚 পাঠসমূহ

| # | পাঠ | বিবরণ | সময় |
|---|--------|-------------|------|
| 1 | [AZD-এর প্রাথমিক ধারণা](azd-basics.md) | মূল ধারণা, পরিভাষা এবং প্রকল্পের কাঠামো | ১৫ মিনিট |
| 2 | [ইনস্টলেশন ও সেটআপ](installation.md) | প্ল্যাটফর্মভিত্তিক ইনস্টলেশন নির্দেশিকা | ১০ মিনিট |
| 3 | [আপনার প্রথম প্রকল্প](first-project.md) | হাতে-কলমে: Azure-এ একটি ওয়েব অ্যাপ স্থাপন | ২০ মিনিট |
| 4 | [আপনার নিজের অ্যাপ আনুন](bring-your-own-app.md) | আপনার আগে থেকে থাকা প্রকল্পে azd যোগ করুন | ১৫ মিনিট |
| 5 | [Dev Containers ও Codespaces](dev-containers.md) | Dev Containers দিয়ে পুনরুৎপাদনযোগ্য azd পরিবেশ | ১৫ মিনিট |

---

## ✅ এখান থেকে শুরু করুন: আপনার সেটআপ যাচাই করুন

শুরু করার আগে নিশ্চিত করুন যে আপনার স্থানীয় মেশিনটি অধ্যায় ১-এর টেমপ্লেট ব্যবহারের জন্য প্রস্তুত:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

স্ক্রিপ্টে কোনো সরঞ্জাম অনুপস্থিত দেখালে, আগে সেগুলো ঠিক করুন, তারপর অধ্যায়টি চালিয়ে যান।

---

## 🚀 দ্রুত শুরু

Docker চালু থাকা অবস্থায় রিপোজিটরির রুট থেকে এই Bash কমান্ডগুলো চালান। ব্যবহার করুন
রক্ষণাবেক্ষণ করা স্থানীয় Flask নমুনাটি; পুরোনো todo টেমপ্লেটগুলো আর্কাইভ করা হয়েছে।

```bash
# Check installation
azd version

# Authenticate for AZD
# Optional: az login if you plan to run Azure CLI commands directly
azd auth login

# Review and deploy the local sample
cd examples/container-app/simple-flask-api
azd up

# Verify before cleanup
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"

# Review the selected environment before confirming removal
azd down
```

প্রত্যাশিত হেলথ রেসপন্স: HTTP 200 এবং `"status": "healthy"`. CRUD যাচাইয়ের জন্য
[নমুনা নির্দেশিকা](../../../../examples/container-app/simple-flask-api) অনুসরণ করুন।
Azure-এ রিসোর্স অপসারণ নিশ্চিত করুন; ডিফল্ট হিসেবে force বা purge ব্যবহার করবেন না।

---

## ✅ সাফল্যের মানদণ্ড

এই অধ্যায়টি সম্পন্ন করার পর, আপনি পারবেন:

```bash
azd version              # Shows installed version
azd env list             # Lists the initialized environment
azd up                   # Deploys to Azure
azd show                 # Displays running app URL
azd down                 # Review and remove the selected environment
```

---

## 🔗 নেভিগেশন

| দিক | অধ্যায় |
|-----------|---------|
| **পরবর্তী** | [অধ্যায় ২: AI-প্রথম উন্নয়ন](../chapter-02-ai-development/README.md) |
| **এড়িয়ে যান** | [অধ্যায় ৩: কনফিগারেশন](../chapter-03-configuration/README.md) |

---

## 📖 সংশ্লিষ্ট রিসোর্স

- [কমান্ড চিট শিট](../../resources/cheat-sheet.md)
- [প্রায়শই জিজ্ঞাসিত প্রশ্ন](../../resources/faq.md)
- [শব্দকোষ](../../resources/glossary.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->