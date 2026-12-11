# নিজের azd টেমপ্লেট তৈরি

**অধ্যায় নেভিগেশন:**
- **📚 কোর্সের মূল পৃষ্ঠা**: [নতুনদের জন্য AZD](../../README.md)
- **📖 বর্তমান অধ্যায়**: অধ্যায় ৪ - কোড হিসেবে অবকাঠামো ও ডিপ্লয়মেন্ট
- **⬅️ পূর্ববর্তী**: [ডিপ্লয়মেন্ট গাইড](deployment-guide.md)
- **🚀 পরবর্তী অধ্যায়**: [অধ্যায় ৫: মাল্টি-এজেন্ট সমাধান](../chapter-05-multi-agent/README.md)

> যার বিপরীতে পর্যালোচনা করা হয়েছে: `azd 1.37.2` (নভেম্বর ২০২৬)। এটি একটি **আংশিক ফাইলসহ টেমপ্লেট তৈরির নির্দেশিকা**, সম্পূর্ণ টেমপ্লেট নয়: ডিপ্লয়মেন্টের আগে আপনাকে অ্যাপ্লিকেশন কোড এবং `modules/web.bicep` তার পরিবেশ, রেজিস্ট্রি, Container App ও আউটপুটসহ সরবরাহ করতে হবে। এই পর্যালোচনায় Azure প্রভিশনিং চালানো হয়নি।

## ভূমিকা

এ পর্যন্ত আপনি *ব্যবহার করেছেন* এমন টেমপ্লেট `azd init --template <name>`দিয়ে। কিন্তু আপনার দলের পছন্দের একটি প্রকল্প কাঠামো তৈরি হয়ে গেলে—যেমন Cosmos DB ও উপযুক্ত মনিটরিংসহ একটি Container App—সেটিকে নিজের পুনর্ব্যবহারযোগ্য টেমপ্লেটে রূপ দিতে চাইবেন। টেমপ্লেট হলো নির্দিষ্ট কাঠামোর একটি Git রিপোজিটরি, যা azd পড়তে পারে। এই পাঠে দেখানো হয়েছে কীভাবে শুরু থেকে একটি টেমপ্লেট তৈরি ও পরীক্ষা করতে হয় এবং (ঐচ্ছিকভাবে) কমিউনিটি গ্যালারিতে প্রকাশ করতে হয়।

## শেখার লক্ষ্য

এই পাঠ শেষে আপনি:
- কোন বৈশিষ্ট্যগুলো একটি ফোল্ডারকে "azd টেমপ্লেট" করে তোলে, তা বুঝবেন
- প্রয়োজনীয় ফাইল ও ফোল্ডার কাঠামো জানবেন
- একটি `azure.yaml` এবং `infra/` যোগ করবেন, যা অন্যরা পুনর্ব্যবহার করতে পারবে
- শেয়ার করার আগে স্থানীয়ভাবে টেমপ্লেট পরীক্ষা করবেন
- টেমপ্লেটটি প্রকাশ করবেন এবং (ঐচ্ছিকভাবে) Awesome AZD-তে জমা দেবেন

## শেখার ফলাফল

এই পাঠ শেষ করার পর আপনি পারবেন:
- একটি নতুন টেমপ্লেট রিপোজিটরির প্রাথমিক কাঠামো তৈরি করতে
- অবকাঠামোকে প্যারামিটারভিত্তিক করতে, যাতে যেকোনো সাবস্ক্রিপশনে কাজ করে
- একটি টেমপ্লেট যাচাই করতে `azd init` এবং `azd up`
- কমিউনিটি গ্যালারির প্রয়োজনীয় মেটাডেটা যোগ করতে

---

## আসলে টেমপ্লেট কী?

একটি azd টেমপ্লেট হলো **একটি Git রিপোজিটরি** যাতে অন্তত এগুলো থাকে:

| ফাইল / ফোল্ডার | উদ্দেশ্য | আবশ্যক? |
|---------------|---------|-----------|
| `azure.yaml` | সার্ভিস, হোস্ট ও অবকাঠামো প্রদানকারীর বিবরণ দেয় | ✅ হ্যাঁ |
| `infra/` | Bicep বা Terraform প্রভিশনিং সংজ্ঞা | এই স্পষ্ট IaC উদাহরণের জন্য আবশ্যক; জেনারেট করা অবকাঠামোভিত্তিক প্রকল্পে এটি বাদ দেওয়া যায় |
| `src/` (অথবা আপনার কোড) | azd যে অ্যাপ্লিকেশন কোড ডিপ্লয় করে | সোর্সভিত্তিক সার্ভিসের জন্য আবশ্যক; সব টেমপ্লেটে অ্যাপ্লিকেশন কোড থাকে না |
| `README.md` | টেমপ্লেট ব্যবহারের পদ্ধতি | ✅ দৃঢ়ভাবে সুপারিশ করা হয় |
| `.azdo/` অথবা `.github/` | CI/CD পাইপলাইন সংজ্ঞা | ঐচ্ছিক |
| `.devcontainer/` | পুনরুৎপাদনযোগ্য ডেভেলপমেন্ট পরিবেশ | ঐচ্ছিক |
| `azure.yaml` `metadata` | টেমপ্লেটের পরিচয়/টেলিমেট্রি তথ্য | সুপারিশ করা হয়; Git রিপোজিটরি প্রকাশ করতে এটি আবশ্যক নয় |

এখানে জাদুকরি কিছু নেই: আপনি যখন চালান `azd init --template you/your-repo`, azd রিপোজিটরি ক্লোন করে এবং পড়ে `azure.yaml`.

---

## ধাপ ১: রিপোজিটরির প্রাথমিক কাঠামো তৈরি

হাতে ফোল্ডার কাঠামো তৈরি করুন অথবা একটি ন্যূনতম টেমপ্লেট থেকে শুরু করে সেটি সম্পাদনা করুন:

```bash
mkdir my-azd-template && cd my-azd-template
git init

# Create the standard layout
mkdir -p src infra
```

সাধারণত সম্পূর্ণ কাঠামোটি এমন দেখায়:

```
my-azd-template/
├── azure.yaml              # ← template definition
├── README.md               # ← how to use it
├── infra/
│   ├── main.bicep          # entry point
│   ├── main.parameters.json
│   └── modules/
│       └── web.bicep
├── src/
│   └── app/                # your application code
└── .github/
    └── workflows/
        └── azure-dev.yml   # optional CI/CD
```

---

## ধাপ ২: লিখুন `azure.yaml`

এটিই টেমপ্লেটের মূল অংশ। এটি azd-কে জানায় কী ডিপ্লয় করতে হবে এবং কীভাবে:

```yaml
# azure.yaml
# yaml-language-server: $schema=https://raw.githubusercontent.com/Azure/azure-dev/main/schemas/v1.0/azure.yaml.json
name: my-azd-template
metadata:
  template: my-azd-template@1.0.0   # name@version — used by the gallery and telemetry
infra:
  provider: bicep                   # built-in alternative: terraform
  path: infra
services:
  web:
    project: ./src/app
    language: js                    # js | python | dotnet | java | go
    host: containerapp              # appservice | containerapp | function | aks | staticwebapp
```

> গ্যালারি টেলিমেট্রি ব্যবহারের সংখ্যা গণনা করতে `metadata.template` ফিল্ডটি ব্যবহার করে। ব্যবহার করুন `name@version` নামকরণের রীতি।

---

## ধাপ ৩: অবকাঠামো প্যারামিটারভিত্তিক করুন

একটি *পুনর্ব্যবহারযোগ্য* টেমপ্লেটের সবচেয়ে গুরুত্বপূর্ণ নিয়ম: **নাম, অঞ্চল বা সাবস্ক্রিপশন-নির্দিষ্ট মান কখনো হার্ডকোড করবেন না.** প্যারামিটার ও রিসোর্স টোকেন প্যাটার্ন ব্যবহার করুন, যাতে একই টেমপ্লেট যেকোনো ব্যক্তির সাবস্ক্রিপশনে কাজ করে।

```bicep
// infra/main.bicep
targetScope = 'subscription'

@minLength(1)
@description('Primary location for all resources')
param location string

@minLength(1)
@maxLength(64)
@description('Name of the environment (used to generate resource names)')
param environmentName string

// Generate globally-unique, stable names from the environment + subscription
var resourceToken = uniqueString(subscription().id, environmentName, location)
var tags = { 'azd-env-name': environmentName }

resource rg 'Microsoft.Resources/resourceGroups@2021-04-01' = {
  name: 'rg-${environmentName}'
  location: location
  tags: tags
}

module web 'modules/web.bicep' = {
  name: 'web'
  scope: rg
  params: {
    name: 'app-${resourceToken}'
    location: location
    tags: tags
  }
}

output SERVICE_WEB_ENDPOINT_URL string = web.outputs.uri
```

দুটি বিষয় একে টেমপ্লেটের উপযোগী করে:

1. **`azd-env-name` ট্যাগ** — azd এটি দিয়ে প্রতিটি পরিবেশের রিসোর্স ট্র্যাক ও পরিষ্কার করে।
2. **`uniqueString(...)` রিসোর্স টোকেন** — সংঘর্ষ কমাতে একটি স্থিতিশীল হ্যাশ সাফিক্স তৈরি করে; এটি বিশ্বব্যাপী স্বতন্ত্রতার নিশ্চয়তা নয়।

অনুপস্থিত `modules/web.bicep` এগুলো গ্রহণ করতে হবে: `name`, `location`, এবং `tags`, Container Apps পরিবেশ প্রভিশন করতে হবে/রেজিস্ট্রি ও অ্যাপ, অ্যাপে এই ট্যাগ যোগ করতে হবে: `azd-service-name: web`, এবং রপ্তানি করতে হবে `uri`। নির্বাচিত বিল্ডের জন্য প্রয়োজনীয় রেজিস্ট্রি মানও এক্সপোজ করতে হবে/ডিপ্লয় প্রবাহ (উদাহরণস্বরূপ `AZURE_CONTAINER_REGISTRY_ENDPOINT` রুট মডিউল থেকে)। শুধু এন্ডপয়েন্ট আউটপুট থাকলেই সার্ভিস ডিসকভারি, অ্যাপ্লিকেশন সেটিংস বা রেজিস্ট্রি অথেনটিকেশন সংযুক্ত হয় না।

পরিবেশ থেকে azd যে মানগুলো সরবরাহ করে, সেগুলো পড়ার জন্য একটি সামঞ্জস্যপূর্ণ প্যারামিটার ফাইল দিন:

নিচেরটি এই নামে সংরক্ষণ করুন `infra/main.parameters.json`:

```json
{
  "$schema": "https://schema.management.azure.com/schemas/2019-04-01/deploymentParameters.json#",
  "contentVersion": "1.0.0.0",
  "parameters": {
    "environmentName": { "value": "${AZURE_ENV_NAME}" },
    "location": { "value": "${AZURE_LOCATION}" }
  }
}
```

azd স্বয়ংক্রিয়ভাবে `${AZURE_ENV_NAME}` এবং `${AZURE_LOCATION}` বর্তমান পরিবেশের মান দিয়ে প্রতিস্থাপন করে।

---

## ধাপ ৪: স্থানীয়ভাবে টেমপ্লেট পরীক্ষা করুন

শেয়ার করার আগে নিশ্চিত করুন যে টেমপ্লেটটি পরিচ্ছন্ন অবস্থা থেকে কাজ করে।

**স্থানীয় ফোল্ডার থেকে পরীক্ষা করুন** (Git push প্রয়োজন নেই):

```bash
# From an empty directory, initialize using your local template path
mkdir /tmp/test-run && cd /tmp/test-run
azd init --template /path/to/my-azd-template .

# Provision + deploy end to end
azd auth login
azd up
```

**তারপর অপসারণ পরীক্ষা করুন**—একটি ভালো টেমপ্লেট সম্পূর্ণভাবে পরিষ্কার করে:

```bash
azd down --force --purge
```

যদি `azd down` রিসোর্স রেখে যায়, পরিবেশের/রিসোর্স-গ্রুপ শনাক্তকরণ, বাহ্যিক/শেয়ার করা রিসোর্স, অনুমতি, লক ও পার্জ সুরক্ষা পরীক্ষা করুন। `--purge` স্থানীয় `.azure/` অবস্থা মুছে দেয় না।

> **পরামর্শ:** সব অনুপস্থিত ফাইল সরবরাহ করার পর প্রথমে চালান `azd provision --preview` । প্রিভিউয়ের আগে হুকগুলো পরীক্ষা করুন, কারণ সেগুলো পার্শ্বপ্রতিক্রিয়াযুক্ত কমান্ড চালাতে পারে। প্রিভিউ খরচের হিসাব নয় বা প্রভিশনিং সফল হওয়ার নিশ্চয়তাও নয়।

---

## ধাপ ৫: টেমপ্লেট প্রকাশ করুন

রিপোজিটরি GitHub-এ পুশ করুন (অন্যদের ব্যবহার করতে দিতে চাইলে পাবলিক করুন):

```bash
# Return to the SOURCE template folder, not /tmp/test-run.
# Review .gitignore and staged content; never commit .azure/ or secrets.
git add azure.yaml infra src README.md .gitignore
git commit -m "Add reusable azd template"
gh repo create my-azd-template --public --source=. --push
```

এখন যেকেউ এটি ব্যবহার করতে পারে:

```bash
azd init --template your-github-username/my-azd-template .
```

---

## ধাপ ৬ (ঐচ্ছিক): Awesome AZD-তে জমা দিন

এই [Awesome AZD গ্যালারি](https://azure.github.io/awesome-azd/) কমিউনিটির টেমপ্লেট তালিকাভুক্ত করে। তালিকায় স্থান পেতে আপনার রিপোজিটরিতে থাকা উচিত:

- ✅ একটি স্পষ্ট `README.md` যাতে পূর্বশর্ত, একটি আর্কিটেকচার ডায়াগ্রাম ও খরচসংক্রান্ত তথ্য রয়েছে
- ✅ একটি কার্যকর `azure.yaml` যার সঙ্গে আছে `metadata.template`
- ✅ এমন অবকাঠামো যা একটি নতুন সাবস্ক্রিপশনে নির্বিঘ্নে প্রভিশন হয়
- ✅ একটি `LICENSE` ফাইল
- ✅ (সুপারিশকৃত) একটি `.devcontainer/` এক ক্লিকে Codespaces চালু করার জন্য

গ্যালারির ডেটা ফাইলে আপনার টেমপ্লেট যোগ করে একটি পুল রিকোয়েস্ট খুলে জমা দিন; অবদান রাখার নির্দেশিকা অনুসরণ করুন এখানে: [Awesome AZD রিপোজিটরি](https://github.com/Azure/awesome-azd).

---

## সাধারণ সমস্যা

| সমস্যা | সমাধান |
|---------|-----|
| হার্ডকোড করা রিসোর্সের নাম | ব্যবহার করুন `uniqueString()` রিসোর্স টোকেন |
| `azd down` রিসোর্স রেখে যায় | প্রতিটি রিসোর্সে (অথবা রিসোর্স গ্রুপে) এই ট্যাগ যোগ করুন: `azd-env-name` |
| টেমপ্লেট আপনার জন্য কাজ করে, অন্যদের জন্য ব্যর্থ হয় | সাবস্ক্রিপশন ID, টেন্যান্ট ID ও অঞ্চলসংক্রান্ত অনুমান সরিয়ে দিন |
| আউটপুট অ্যাপের সঙ্গে সংযুক্ত নয় | মিলিয়ে নিন `azd-service-name`/`resourceName` ডিপ্লয়মেন্টের জন্য এবং অ্যাপ সেটিংসে আউটপুট স্পষ্টভাবে ম্যাপ করুন |
| গ্যালারিতে জমা দেওয়া টেমপ্লেট প্রত্যাখ্যাত | যোগ করুন `README.md`, `LICENSE`, এবং `metadata.template` |

---

## সারসংক্ষেপ

- একটি টেমপ্লেট হলো একটি Git রিপোজিটরি, যাতে থাকে `azure.yaml`, `infra/`, এবং আপনার কোড।
- নাম, অঞ্চল ও ID—সবকিছু প্যারামিটারভিত্তিক করুন, যাতে যেকোনো স্থানে চলে।
- রিসোর্সে সবসময় এই ট্যাগ যোগ করুন: `azd-env-name` যাতে `azd down` কাজ করে।
- স্থানীয়ভাবে পরীক্ষা করুন `azd init --template <local-path>` প্রকাশের আগে।
- Awesome AZD-তে জমা দিতে মেটাডেটা ও একটি README যোগ করুন।

---

## 🔗 নেভিগেশন

| দিক | রিসোর্স |
|-----------|----------|
| **পূর্ববর্তী** | [ডিপ্লয়মেন্ট গাইড](deployment-guide.md) |
| **অধ্যায়ের মূল পৃষ্ঠা** | [অধ্যায় ৪: কোড হিসেবে অবকাঠামো](README.md) |
| **পরবর্তী অধ্যায়** | [অধ্যায় ৫: মাল্টি-এজেন্ট সমাধান](../chapter-05-multi-agent/README.md) |

## 📖 সম্পর্কিত রিসোর্স

- [রিসোর্স প্রভিশনিং](provisioning.md)
- [Awesome AZD গ্যালারি](https://azure.github.io/awesome-azd/)
- [অফিসিয়াল azd টেমপ্লেট ডকুমেন্টেশন](https://learn.microsoft.com/azure/developer/azure-developer-cli/make-azd-compatible)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->