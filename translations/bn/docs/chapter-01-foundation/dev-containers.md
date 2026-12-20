# azd-এর জন্য ডেভ কন্টেইনার ও GitHub Codespaces

**অধ্যায় নেভিগেশন:**
- **📚 কোর্সের হোম**: [নতুনদের জন্য AZD](../../README.md)
- **📖 বর্তমান অধ্যায়**: অধ্যায় ১ - ভিত্তি ও দ্রুত শুরু
- **⬅️ পূর্ববর্তী**: [নিজের অ্যাপ নিয়ে আসুন](bring-your-own-app.md)
- **🚀 পরবর্তী অধ্যায়**: [অধ্যায় ২: AI-প্রথম উন্নয়ন](../chapter-02-ai-development/README.md)

> কমান্ড ও কনফিগারেশন পর্যালোচনার লক্ষ্য: `azd 1.37.2` (নভেম্বর ২০২৬)। এই পর্যালোচনার অংশ হিসেবে কন্টেইনার বিল্ড ও Azure ডিপ্লয়মেন্ট চালানো হয়নি।

## ভূমিকা

প্রতিটি মেশিনে azd, সঠিক ভাষার রানটাইম, Docker এবং Azure CLI ইনস্টল করা ঝামেলার—আর এটাই কোনো টিউটোরিয়াল “আমার মেশিনে কাজ করে” কিন্তু অন্য কারও ক্ষেত্রে ব্যর্থ হওয়ার এক নম্বর কারণ। একটি **ডেভ কন্টেইনার** আপনার সম্পূর্ণ টুলচেইন একটি ফাইলে বর্ণনা করে এই সমস্যার সমাধান করে। কেউ VS Code বা GitHub Codespaces-এ প্রকল্পটি খুললেই একই পরিবেশ পাবে, যেখানে azd আগে থেকেই ইনস্টল করা থাকবে। এই পাঠে দেখানো হয়েছে কীভাবে এটি যোগ করতে হয়।

## শেখার লক্ষ্য

এই পাঠ শেষে আপনি পারবেন:
- ডেভ কন্টেইনার কী এবং azd ব্যবহারে এটি কেন সহায়ক তা বুঝতে
- একটি ন্যূনতম `.devcontainer/devcontainer.json` প্রকল্পে যোগ করতে
- Dev Container *ফিচারের মাধ্যমে azd, Azure CLI এবং Docker অন্তর্ভুক্ত করতে*
- GitHub Codespaces বা VS Code-এ প্রকল্পটি খুলতে

## শেখার ফলাফল

এই পাঠ শেষ করার পর, আপনি পারবেন:
- একটি `devcontainer.json` azd প্রকল্পের জন্য তৈরি করতে
- ম্যানুয়ালি ইনস্টল না করেই azd ও Azure টুলিং যোগ করতে
- একটি `azd up` কন্টেইনার বা Codespace-এর ভেতর থেকে চালাতে

---

## ডেভ কন্টেইনার কী?

ডেভ কন্টেইনার হলো Docker-ভিত্তিক একটি উন্নয়ন পরিবেশ, যা আপনার রিপোজিটরির একটি `.devcontainer/devcontainer.json` ফাইলে নির্ধারণ করা থাকে। আপনি প্রকল্পটি খুললে:

- **VS Code** (Dev Containers এক্সটেনশনসহ) কন্টেইনারটি তৈরি করে এবং তাতে সংযুক্ত হয়।
- **GitHub Codespaces** ক্লাউডে একই কন্টেইনার তৈরি করে এবং আপনাকে ব্রাউজার-ভিত্তিক এডিটর দেয়।

যেভাবেই হোক, প্রত্যেক অবদানকারী একই টুল পায়—“আপনি কি azd ইনস্টল করেছেন?” ধরনের সমস্যা সমাধানের ঝামেলা ছাড়াই।

```mermaid
graph LR
    Repo[Your Repo<br/>+ devcontainer.json] --> VSCode[VS Code<br/>Dev Containers]
    Repo --> Codespaces[GitHub<br/>Codespaces]
    VSCode --> Env[Identical environment:<br/>azd + az + Docker]
    Codespaces --> Env
```

---

## ধাপ ১: devcontainer ফাইল তৈরি করুন

তৈরি করুন `.devcontainer/devcontainer.json` আপনার প্রকল্পের মূল ডিরেক্টরিতে:

```json
{
  "name": "azd-project",
  "image": "mcr.microsoft.com/devcontainers/base:bookworm",
  "features": {
    "ghcr.io/devcontainers/features/azure-cli:1": {},
    "ghcr.io/azure/azure-dev/azd:0": { "version": "1.40.2" },
    "ghcr.io/devcontainers/features/docker-in-docker:2": {},
    "ghcr.io/devcontainers/features/node:1": {}
  },
  "customizations": {
    "vscode": {
      "extensions": [
        "ms-azuretools.azure-dev",
        "ms-azuretools.vscode-bicep"
      ]
    }
  },
  "forwardPorts": [3000],
  "postCreateCommand": "azd version"
}
```

প্রতিটি অংশের কাজ:

| কী | উদ্দেশ্য |
|-----|---------|
| `image` | কন্টেইনারের বেস OS |
| `features` | আগে থেকে তৈরি ইনস্টলার—এখানে: Azure CLI, **azd**, Docker এবং Node.js |
| `customizations.vscode.extensions` | azd ও Bicep VS Code এক্সটেনশন স্বয়ংক্রিয়ভাবে ইনস্টল করে |
| `forwardPorts` | আপনার অ্যাপের পোর্ট ব্রাউজারে উন্মুক্ত করে |
| `postCreateCommand` | কন্টেইনার তৈরির পর একবার চলে (এখানে, একটি প্রাথমিক যাচাই) |

> ফিচারের সংস্করণ (`azd:0`) এবং ইনস্টল করা CLI সংস্করণ এক নয়। CLI নির্দিষ্ট সংস্করণে স্থির রাখতে ফিচারের `version` অপশনটি `"1.40.2"` -এ সেট করুন; CLI সংস্করণকে ফিচার ট্যাগ হিসেবে ব্যবহার করবেন না। এই পিনটি ১০ ডিসেম্বর, ২০২৬-এ হালনাগাদ করা হয়েছে; উপরের নভেম্বরের পর্যালোচনাটি ঐতিহাসিক তথ্য হিসেবেই রয়েছে।

কোর্সের রিপোজিটরিতে প্রকাশিত Python 3.15/Debian Bookworm ডেভেলপমেন্ট
ইমেজ এবং Node.js 26 LTS ব্যবহার করা হয়েছে। অ্যাপ্লিকেশনের ইমেজগুলো আলাদাভাবে পরীক্ষা করা হয়েছে;
এটি সম্পূর্ণ Codespaces বা Dev Containers ফিচার বিল্ডের নিশ্চয়তা দেয় না।

---

## ধাপ ২: ফিচারটি আপনার অ্যাপের ভাষার সঙ্গে মেলান

আপনার অ্যাপের ব্যবহৃত ভাষা অনুযায়ী `node` ফিচারটি বদলে নিন:

```jsonc
// Python project
"ghcr.io/devcontainers/features/python:1": {},

// .NET project
"ghcr.io/devcontainers/features/dotnet:2": {},

// Java project
"ghcr.io/devcontainers/features/java:1": {},

// Go project
"ghcr.io/devcontainers/features/go:1": {}
```

রাখুন `docker-in-docker` স্থানীয়ভাবে ইমেজ তৈরি করার সময়। কনফিগার করা রিমোট ACR বিল্ড (`docker.remoteBuild: true`) একটি বিকল্প; শুধু হোস্টের ধরন দেখেই সব সময় স্থানীয় Docker প্রয়োজন বলে ধরে নেওয়া যায় না।

---

## ধাপ ৩: এটি খুলুন

**VS Code-এ:**
1. ইনস্টল করুন **Dev Containers** এক্সটেনশনটি।
2. প্রকল্পের ফোল্ডার খুলুন।
3. ক্লিক করুন **কন্টেইনারে পুনরায় খুলুন** অনুরোধ এলে (অথবা চালান *Dev Containers: Reopen in Container*).

**GitHub Codespaces-এ:**
1. রিপোটি GitHub-এ পুশ করুন।
2. ক্লিক করুন **Code → Codespaces → Create codespace on main**.
3. কন্টেইনার তৈরি হওয়ার জন্য অপেক্ষা করুন—টার্মিনালে azd প্রস্তুত থাকবে।

রিপোজিটরির পোস্ট-ক্রিয়েট কমান্ড Python প্যাকেজ ডাউনলোড করতে না পারলে
TLS হ্যান্ডশেক ব্যর্থতার কারণে, প্রথমে আপনার নেটওয়ার্ক ও প্রতিষ্ঠানের নির্দেশনা যাচাই করুন।
আপনি যদি সর্বজনীন Tsinghua PyPI মিরর ব্যবহার করতে বিশ্বাস করেন এবং অনুমতিপ্রাপ্ত হন, তাহলে
কন্টেইনারের কনফিগারেশন পরিবর্তন না করে কন্টেইনার টার্মিনালে একবার কমান্ডটি
আবার চালাতে পারেন:

```bash
PIP_INDEX_URL=https://pypi.tuna.tsinghua.edu.cn/simple pip3 install --user -r requirements-dev.txt && azd version && az --version
```

এতে প্যাকেজের অনুরোধ তৃতীয় পক্ষের ওই মিররে পাঠানো হয় এবং TLS
যাচাইকরণ চালু থাকে। এটি ইচ্ছামতো ব্যবহারযোগ্য একটি বিকল্প ব্যবস্থা, বাধ্যতামূলক নয়।

---

## ধাপ ৪: কন্টেইনারের ভেতর থেকে ডিপ্লয় করুন

কন্টেইনারে azd আগে থেকেই ইনস্টল করা আছে, তাই সাধারণ কর্মপ্রবাহ সরাসরিই কাজ করে:

```bash
azd auth login --use-device-code   # device code is handy inside Codespaces
azd up
```

> **কেন `--use-device-code`?** রিমোট কন্টেইনার বা Codespace-এ পুনর্নির্দেশ করার মতো স্থানীয় ব্রাউজার থাকে না, তাই ডিভাইস-কোড দিয়ে লগইন করাই নির্ভরযোগ্য উপায়। সাইন-ইন সম্পন্ন করতে ব্রাউজার ট্যাবে একটি কোড পেস্ট করতে হবে।

---

## সাধারণ সমস্যা

| সমস্যা | সমাধান |
|---------|-----|
| `azd up` ইমেজ বিল্ড করতে পারছে না | যোগ করুন `docker-in-docker` ফিচারটি |
| Codespaces-এ ব্রাউজার লগইন আটকে যায় | ব্যবহার করুন `azd auth login --use-device-code` |
| দলীয় সদস্যদের টুল ভিন্ন | azd ফিচারের `version` অপশনের মাধ্যমে CLI পিন করুন এবং ভাষার রানটাইমগুলোও নির্দিষ্ট সংস্করণে পিন করুন |
| ব্রাউজারে অ্যাপ পৌঁছানো যাচ্ছে না | পোর্টটি যোগ করুন `forwardPorts` |

---

## সারাংশ

- ডেভ কন্টেইনার সবার জন্য আপনার azd টুলচেইনকে পুনরুৎপাদনযোগ্য করে।
- Dev Container *ফিচারের মাধ্যমে azd, Azure CLI ও Docker যোগ করুন*.
- ভাষার ফিচারটি আপনার অ্যাপের সঙ্গে মেলান এবং `docker-in-docker` কন্টেইনার হোস্টের জন্য রাখুন।
- Codespaces-এর ভেতর থেকে চালানোর সময় ডিভাইস-কোড দিয়ে লগইন করুন।

---

## 🔗 নেভিগেশন

| দিকনির্দেশ | রিসোর্স |
|-----------|----------|
| **পূর্ববর্তী** | [নিজের অ্যাপ নিয়ে আসুন](bring-your-own-app.md) |
| **অধ্যায়ের হোম** | [অধ্যায় ১: ভিত্তি ও দ্রুত শুরু](README.md) |
| **পরবর্তী অধ্যায়** | [অধ্যায় ২: AI-প্রথম উন্নয়ন](../chapter-02-ai-development/README.md) |

## 📖 সম্পর্কিত রিসোর্স

- [ইনস্টলেশন ও সেটআপ](installation.md)
- [কমান্ডের চিট শিট](../../resources/cheat-sheet.md)
- [অফিশিয়াল Dev Containers স্পেসিফিকেশন](https://containers.dev/)
- [azd Dev Container ফিচার](https://github.com/Azure/azure-dev/tree/main/ext/devcontainer)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->