# পরিবর্তনপঞ্জি - AZD For Beginners

## ভূমিকা

এই পরিবর্তনপঞ্জিতে AZD For Beginners রিপোজিটরির উল্লেখযোগ্য সব পরিবর্তন, আপডেট ও উন্নতি নথিবদ্ধ করা হয়েছে। আমরা সেমান্টিক ভার্সনিংয়ের নীতি অনুসরণ করি এবং সংস্করণগুলোর মধ্যে কী পরিবর্তন হয়েছে তা ব্যবহারকারীদের বুঝতে সাহায্য করতে এই পঞ্জি বজায় রাখি।

## শিক্ষার লক্ষ্য

এই পরিবর্তনপঞ্জি পর্যালোচনা করলে আপনি:
- নতুন ফিচার ও সংযোজিত বিষয়বস্তু সম্পর্কে অবগত থাকবেন
- বিদ্যমান ডকুমেন্টেশনে করা উন্নতিগুলো বুঝতে পারবেন
- নির্ভুলতা নিশ্চিত করতে বাগ সংশোধন ও অন্যান্য সংশোধন অনুসরণ করতে পারবেন
- সময়ের সঙ্গে শিক্ষাসামগ্রীর বিকাশ অনুসরণ করতে পারবেন

## শিখনফল

পরিবর্তনপঞ্জির এন্ট্রিগুলো পর্যালোচনার পর আপনি পারবেন:
- শেখার জন্য উপলব্ধ নতুন বিষয়বস্তু ও সংস্থান শনাক্ত করতে
- কোন বিভাগগুলো আপডেট বা উন্নত হয়েছে তা বুঝতে
- সর্বশেষ উপকরণের ভিত্তিতে আপনার শেখার পথ পরিকল্পনা করতে
- ভবিষ্যতের উন্নতির জন্য মতামত ও পরামর্শ দিতে

## সংস্করণের ইতিহাস

### [v3.25.0] - 2026-11-09

#### Microsoft Foundry extension 1.0 এখন সাধারণভাবে উপলব্ধ

এই `microsoft.foundry` 1.0 বান্ডেলটি **চালু ও সাধারণভাবে উপলব্ধ**, যেমন ঘোষণা করা হয়েছে [5 নভেম্বর, 2026](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)। কোর্সে এখন আসন্ন কোনো রিলিজের পরিবর্তে প্রকাশিত GA ওয়ার্কফ্লো শেখানো হয়। AZD দিয়ে শুরু করুন **1.37.0 বা পরবর্তী সংস্করণ** এবং `azd ext install microsoft.foundry`.

#### এই কোর্স আপডেটে যা উপলব্ধ
- ইংরেজি নির্দেশিকায় GA বান্ডেলকে ডিফল্ট ইনস্টলেশন পদ্ধতি হিসেবে ব্যবহার করা হয়েছে এবং স্বাধীনভাবে সংস্করণ নির্ধারিত সাতটি মূল এক্সটেনশন ব্যাখ্যা করা হয়েছে।
- একটি [হোস্টেড-এজেন্টের ধাপে ধাপে নির্দেশিকা](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) মূল Python Agent Framework Responses API নমুনা, বর্তমান uv, Python 3.13+, নতুন/বিদ্যমান প্রকল্প নির্বাচন, মডেল পুনর্ব্যবহার এবং পর্যালোচনা অন্তর্ভুক্ত করে `azure.yaml`.
- লোকাল-টু-ক্লাউড ওয়ার্কফ্লোতে Agent Inspector দিয়ে পরীক্ষা, Azure-সমর্থিত মডেল কলের খরচ, রিমোট কোড বিল্ড, ডিপ্লয় করা এজেন্টের ইনভোকেশন, ক্লাউড ট্রেসিং, ডিপ্লয়মেন্ট প্রিভিউ, লগ এবং ডায়াগনস্টিকস অন্তর্ভুক্ত রয়েছে।
- পৃথক মূল্যায়ন নির্দেশিকায় ডেটাসেট তৈরি ও পর্যালোচনা/রুব্রিক, নামযুক্ত মূল্যায়ন কনফিগার করা, অ্যাসেট নিবন্ধন এবং ফলাফল পরীক্ষা অন্তর্ভুক্ত রয়েছে। পুরোনো মূল্যায়ন/অপ্টিমাইজেশনের নির্দেশনা বর্তমান রিলিজের ভিত্তি নয়, বরং মাইগ্রেশনের ইতিহাস হিসেবে রয়ে গেছে।
- Foundry CI/CD নির্দেশিকায় রানার এক্সটেনশন ইনস্টলেশন, প্রমাণীকৃত ডিপ্লয়মেন্ট, মূল্যায়ন অ্যাসেট/অ্যাক্সেস এবং একটি সুস্পষ্ট মান যাচাই ধাপ অন্তর্ভুক্ত রয়েছে।
- ক্লিনআপ নির্দেশিকায় নতুন তৈরি ও পুনর্ব্যবহৃত Foundry প্রকল্পের পার্থক্য দেখানো হয়েছে। ওয়ার্কশপে নমুনা-নির্দিষ্ট পরীক্ষাগুলো প্রতিস্থাপন না করে পৃথক GA অনুশীলনের লিংক দেওয়া হয়েছে।
- কোর্স নেভিগেশন, শিক্ষার উদ্দেশ্য, সেটআপের পূর্বশর্ত, চিট শিট, FAQ এবং স্টাডি গাইডে GA ওয়ার্কফ্লো প্রতিফলিত হয়েছে। তৈরি করা অনুবাদগুলো ম্যানুয়ালি সম্পাদনা করা হয় না।

#### পর্যালোচনার পরিধি
- GA ঘোষণা, লিংক করা Microsoft Learn নির্দেশিকা এবং মূল নমুনার কনফিগারেশনের ভিত্তিতে। বাস্তবে Azure প্রভিশনিং, ডিপ্লয়মেন্ট, মডেল ইনভোকেশন বা মূল্যায়ন করা হয়নি।
- বান্ডেলের GA অবস্থার অর্থ এই নয় যে প্রতিটি ঐচ্ছিক ফিচার, স্বতন্ত্র এক্সটেনশন বা SDK-ও GA, কিংবা উদাহরণগুলো প্রোডাকশনের জন্য প্রত্যয়িত।

### [v3.24.0]- 2026-11-04

#### সংশোধিত
- ইংরেজি কোর্সের নেভিগেশন, সরানো পৃষ্ঠার পাথ, অনুপস্থিত অ্যাঙ্কর এবং পুরোনো বাহ্যিক রেফারেন্স সংশোধন করা হয়েছে, যার মধ্যে প্রোডাকশন AI গাইডে Chapter 2-এর লিংকও রয়েছে।
- প্রকাশিত AZD 1.37.2, agents 1.0.0-beta.23 এবং evaluations 1.0.0-beta.2-এর সঙ্গে বর্তমান নির্দেশিকা মিলিয়ে দেখা হয়েছে। পৃথক `azd ai eval` ওয়ার্কফ্লো এবং অপ্টিমাইজেশন কনফিগারেশন মাইগ্রেশন নথিবদ্ধ করা হয়েছে।
- অসমর্থিত CLI ফ্ল্যাগ, প্রমাণীকরণের সীমানা, প্লেইনটেক্সট পরিবেশ/সিক্রেট-সংক্রান্ত নির্দেশিকা, অবকাঠামো আপডেট, মডেল কনফিগারেশন এবং ধ্বংসাত্মক পুনরুদ্ধারের উদাহরণ সংশোধন করা হয়েছে।
- বর্তমান AI Agents নমুনার সঙ্গে মিলিয়ে ওয়ার্কশপ আপডেট করা হয়েছে, যার মধ্যে প্রকৃত হুক, কনফিগারেশন ইনপুট, মূল্যায়ন পরীক্ষা, রেড-টিমিংয়ের প্রবেশবিন্দু এবং অবজারভেবিলিটি রয়েছে।
- উদাহরণের বাস্তবায়ন-সংক্রান্ত দাবিগুলো সংশোধন করা হয়েছে এবং সংশ্লিষ্ট অ্যাপ্লিকেশন/অবকাঠামো/কনফিগারেশন সমস্যাগুলো ঠিক করা হয়েছে। রিটেইল আর্কিটেকচারের উপকরণকে একটি সম্পূর্ণ কার্যকর অ্যাপ্লিকেশন থেকে স্পষ্টভাবে আলাদা করা হয়েছে।
- CodeQL ভাষা ম্যাট্রিক্স পুনরুদ্ধার করা হয়েছে, dev container-এর জন্য সমর্থিত Node.js 24 নির্বাচন করা হয়েছে এবং সেটআপ ভ্যালিডেটরগুলোকে ব্যর্থ সংস্করণ কমান্ড রিপোর্ট করার ব্যবস্থা করা হয়েছে।

#### সংযোজিত
- শুধু ইংরেজির জন্য একটি অফলাইন লিংক/অ্যাঙ্কর পরীক্ষক, রিগ্রেশন পরীক্ষা এবং একটি ডকুমেন্টেশন ওয়ার্কফ্লো, যা ওয়ার্কশপটিকেও স্ট্রিক্ট মোডে বিল্ড করে। তৈরি করা অনুবাদ ও অনূদিত ছবিগুলো বাদ দেওয়া হয়েছে।

#### যাচাইয়ের পরিধি
- সোর্স, সিনট্যাক্স, কনফিগারেশন, স্থানীয় আচরণ এবং নেটওয়ার্ক লিংক পরীক্ষা বাস্তবে Azure-এ ডিপ্লয় করার সক্ষমতা, কোটা, RBAC, অঞ্চলে মডেলের প্রাপ্যতা, বিলিং, নিরাপত্তা সম্মতি বা প্রোডাকশন প্রস্তুতি নিশ্চিত করে না।
- নিচের পুরোনো এন্ট্রিগুলো ঐতিহাসিক নথি, বর্তমান কমান্ড বা রিলিজের নির্দেশনা নয়।

### [v3.23.0] - 2026-07-13

#### AZD 1.27.1 রিফ্রেশ: সংস্করণের সাম্প্রতিকতা আপডেট
**এই সংস্করণে কোর্সটি পুনরায় যাচাই করা হয়েছে `azd` `1.27.1` (জুলাই 2026, সর্বশেষ স্থিতিশীল রিলিজ) এবং বর্তমান প্রিভিউ AI agent এক্সটেনশনের সঙ্গে `azure.ai.agents` `1.0.0-beta.5`; এর ফলে 1.26.0, 1.27.0 এবং 1.27.1 রিলিজের পর প্রতিটি "যার বিপরীতে যাচাই করা হয়েছে" ব্যানার হালনাগাদ হয়েছে.**

#### পরিবর্তিত
- **✅ যাচাইয়ের ভিত্তি আপডেট করা হয়েছে** থেকে `azd 1.25.6` (জুন 2026) পরিবর্তন করে `azd 1.27.1` (জুলাই 2026) রুট README, সব অধ্যায়ের README, Chapter 1-এর dev-container পাঠ জুড়ে (নির্দিষ্ট সংস্করণসহ উদাহরণসহ), Chapter 4-এর কাস্টম টেমপ্লেট পাঠ, Chapter 5-এর মাল্টি-এজেন্ট পাঠ এবং ওয়ার্কশপ ডকুমেন্টেশনে
- **🤖 Chapter 2-এর ভিত্তি হালনাগাদ করা হয়েছে** থেকে `azd 1.23.12` (মার্চ 2026) পরিবর্তন করে `azd 1.27.1` জুড়ে `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`, এবং `microsoft-foundry-integration.md`; যাচাই-নোটের তারিখ 2026-07-13-এ আপডেট করা হয়েছে
- **🧩 AI agent এক্সটেনশনের সংস্করণ বাড়ানো হয়েছে** থেকে `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` বর্তমান `1.0.0-beta.5` রিলিজে, Chapter 2-এর README এবং `agents.md`
- **🧪 ওয়ার্কশপের যাচাই উদাহরণ** (`azd version` আউটপুট) আপডেট করা হয়েছে `1.27.1`

#### প্রাসঙ্গিক azd রিলিজ সম্পর্কে নোট (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** Flex Consumption-এ Azure Functions-এর জন্য Go সমর্থন, `azd config sub-filter` প্রতি টেন্যান্টের সাবস্ক্রিপশন ফিল্টার, স্বয়ংসম্পূর্ণ এক্সটেনশন বান্ডেল (`azd x pack --bundle`), এবং `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** Azure AI Foundry প্রকল্প মডেল করুন/এজেন্ট সরাসরি `azure.yaml` (Bicep-বিহীন/Terraform-বিহীন init), App Service-এর জন্য কন্টেইনার ডিপ্লয়মেন্ট সমর্থন (`host: appservice` + `language: docker`), সরাসরি `-s/--source` এর জন্য `azd extension` কমান্ড, এবং `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` ফ্ল্যাগ `azd extension install`, ক্যাটালগ থেকে অপ্রচলিত মডেল বাদ দেওয়া/ডিফল্টভাবে কোটা প্রম্পট, এবং বেশ কয়েকটি বাগ সংশোধন

#### আপডেট করা ফাইল
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md`
- `docs/chapter-01-foundation/dev-containers.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/ai-model-deployment.md`
- `docs/chapter-02-ai-development/ai-workshop-lab.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-04-infrastructure/custom-templates.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-08-production/README.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`

### [v3.22.0] - 2026-06-16

#### নতুনদের জন্য ঘাটতি পূরণ #2: টেমপ্লেট তৈরি, Dev Containers, Pulumi, Azure DevOps, Service Principals এবং আরও অনেক কিছু
**এই সংস্করণে azd-কভারেজ বিশ্লেষণে উঠে আসা অবশিষ্ট মধ্যবর্তী স্তরের ঘাটতি পূরণ করা হয়েছে: নিজের টেমপ্লেট তৈরি ও প্রকাশ করা, পুনরুৎপাদনযোগ্য dev-container/Codespaces পরিবেশ, Pulumi অবকাঠামো প্রোভাইডার, একটি Azure DevOps CI/CD ধাপে ধাপে নির্দেশিকা, সার্ভিস প্রিন্সিপাল প্রমাণীকরণ, হোস্ট নির্বাচনের নির্দেশিকা (AKS/Spring Apps), `azd restore`/`azd package` ব্যাখ্যা, হুকের ত্রুটি ব্যবস্থাপনা এবং দলীয়/শেয়ার করা পরিবেশের চর্চা.**

#### সংযোজিত
- **🧱 Chapter 4-এর নতুন পাঠ** `docs/chapter-04-infrastructure/custom-templates.md` — নিজের azd টেমপ্লেট তৈরি: প্রয়োজনীয় কাঠামো (`azure.yaml`, `infra/`, `src/`), `metadata.template` ফিল্ড, অবকাঠামোকে প্যারামিটারাইজ করতে `uniqueString()` রিসোর্স টোকেন এবং `azd-env-name` ট্যাগ ব্যবহার, স্থানীয়ভাবে পরীক্ষা `azd init --template <local-path>`, GitHub-এ প্রকাশ এবং Awesome AZD গ্যালারিতে জমা দেওয়া
- **📦 Chapter 1-এর নতুন পাঠ** `docs/chapter-01-foundation/dev-containers.md` — Dev Containers এবং GitHub Codespaces দিয়ে পুনরুৎপাদনযোগ্য azd পরিবেশ: একটি ন্যূনতম `.devcontainer/devcontainer.json` অফিসিয়াল ব্যবহার করে `ghcr.io/azure/azure-dev/azd` ফিচার, ভাষা-নির্দিষ্ট ফিচার, `docker-in-docker` কন্টেইনার হোস্টের জন্য, এবং `azd auth login --use-device-code` রিমোট সাইন-ইনের জন্য
- **🧩 azd-এর সঙ্গে Pulumi** বিভাগ `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`, Pulumi ফোল্ডার বিন্যাস, azd পরিবেশের সঙ্গে ম্যাপ করা স্ট্যাক, প্রয়োজনীয় আউটপুট/ট্যাগিং এবং একই `azd up` / `azd down` ওয়ার্কফ্লো
- **🎯 হোস্ট নির্বাচনের নির্দেশিকা** এ `docs/chapter-04-infrastructure/provisioning.md` — নতুনদের উপযোগী তুলনা `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`, এবং `springapp`, কখন AKS বা Azure Spring Apps বেছে নিতে হবে তার নির্দেশনাসহ
- **🛠Azure DevOps CI/CD ধাপে ধাপে নির্দেশিকা** এ `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`, ওয়ার্কলোড আইডেন্টিটি ফেডারেশনসহ সার্ভিস কানেকশন (OIDC), তৈরি করা `azure-dev.yml`, এবং ভেরিয়েবল গ্রুপ সেটআপ
- **🔑 সার্ভিস প্রিন্সিপাল (প্যাটার্ন 4)** যোগ করা হয়েছে `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`, নন-ইন্টারেক্টিভ `azd auth login` ক্লায়েন্ট সিক্রেট বনাম ফেডারেটেড/OIDC ক্রেডেনশিয়াল, কখন ব্যবহার করতে হবে এবং নিরাপদে ক্রেডেনশিয়াল সংরক্ষণ
- **🪝 হুকের ত্রুটি ব্যবস্থাপনা** উপবিভাগ `docs/chapter-04-infrastructure/deployment-guide.md` — এক্সিট কোড এবং `set -e`, `continueOnError`, স্বতন্ত্রভাবে হুক পরীক্ষা `azd hooks run`, OS-নির্দিষ্ট শেল এবং `--debug`
- **👥 দলীয় / শেয়ার করা পরিবেশ** বিভাগ `docs/chapter-03-configuration/configuration.md` — কী থাকে `.azure/`, কী gitignore করতে হবে, ডেভেলপারপ্রতি পরিবেশ, `azd env list`/`select`, এবং CI-তে পরিবেশের মান প্রদান/CD
- **🧰 `azd restore` এবং সম্প্রসারিত `azd package`** ব্যাখ্যা `resources/cheat-sheet.md` — ডিপেন্ডেন্সি পুনরুদ্ধার করা এবং ডিপ্লয় না করেই ডিপ্লয়যোগ্য আর্টিফ্যাক্ট বিল্ড করা

#### পরিবর্তিত
- **🧭 Chapter 4-এর পাঠের তালিকা** নতুন "নিজের টেমপ্লেট তৈরি" পাঠ অন্তর্ভুক্ত করতে আপডেট করা হয়েছে (পাঠ 3)
- **🧭 Chapter 1-এর পাঠের তালিকা** নতুন "Dev Containers ও Codespaces" পাঠ অন্তর্ভুক্ত করতে আপডেট করা হয়েছে (পাঠ 5); নেভিগেশন ফুটারগুলো সংযুক্ত করা হয়েছে `bring-your-own-app.md` এবং `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### নতুনদের জন্য ঘাটতি পূরণ: হাতে-কলমে মাল্টি-এজেন্ট পাঠ, "নিজের অ্যাপ আনুন", Terraform এবং CI/CD ধাপে ধাপে নির্দেশিকা
**এই সংস্করণে দুটি নতুন হাতে-কলমে পাঠ যোগ করে নতুনদের জন্য পূর্ণাঙ্গ গাইডের সবচেয়ে বড় ঘাটতিগুলো পূরণ করা হয়েছে (একটি ডিপ্লয়যোগ্য মাল্টি-এজেন্ট ধাপে ধাপে নির্দেশিকা এবং বিদ্যমান অ্যাপে azd যোগ করা), নতুনদের উপযোগী হুকের পরিচিতি, azd-এর সঙ্গে Terraform বিভাগ, ধাপে ধাপে GitHub Actions পাইপলাইন নির্দেশিকা, নতুন প্রিভিউ এক্সটেনশনের ব্যাখ্যা এবং একটি সুস্পষ্ট ডিপ্লয়মেন্ট যাচাই চেকলিস্ট.**

#### সংযোজিত
- **🤝 Chapter 5-এর নতুন পাঠ** `docs/chapter-05-multi-agent/multi-agent-basics.md` — সম্পূর্ণ হাতে-কলমে, ডিপ্লয়যোগ্য দুই-এজেন্টের ধাপে ধাপে নির্দেশিকা (অর্কেস্ট্রেটর + বিশেষজ্ঞরা) একটি বাস্তব টেমপ্লেট ব্যবহার করে (`contoso-creative-writer`), কখন মাল্টি-এজেন্ট ব্যবহার করতে হবে, `azd up` ওয়ার্কফ্লো, ডিপ্লয় করা রিসোর্স বোঝা, এজেন্টগুলোর মধ্যে ট্রেসিং, কাস্টমাইজেশন এবং ক্লিনআপ অন্তর্ভুক্ত
- **📦 Chapter 1-এর নতুন পাঠ** `docs/chapter-01-foundation/bring-your-own-app.md` — বিদ্যমান প্রকল্পে কীভাবে azd যোগ করতে হয় `azd init` ("বর্তমান ডিরেক্টরির কোড ব্যবহার করুন"), বোঝা `azure.yaml` এবং `infra/`, `azd infra generate`, হোস্ট শনাক্তকরণ এবং ডিপ্লয়মেন্ট `azd up`
- **🌐 azd-এর সঙ্গে Terraform** বিভাগ যোগ করা হয়েছে `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` কনফিগারেশন, `.tf` ফোল্ডার বিন্যাস, প্রয়োজনীয় `AZURE_*` আউটপুট এবং `azd-env-name` ট্যাগিং, এবং একই `azd up` / `azd down` ওয়ার্কফ্লো (যেখানে Terraform সমর্থনের দাবি করা হলেও শুধু Bicep দেখানো হয়েছিল, সেই ঘাটতি পূরণ করে)
- **⚙️ GitHub Actions-এর ধাপে ধাপে নির্দেশিকা** `docs/chapter-08-production/production-ai-practices.md`-এ — GitHub রিপো থেকে স্বয়ংক্রিয় ডিপ্লয় পর্যন্ত: `azd pipeline config`, OIDC ফেডারেটেড ক্রেডেনশিয়াল (সংরক্ষিত কোনো সিক্রেট নেই), তৈরি করা `azure-dev.yml`, এবং সিক্রেট বনাম ভেরিয়েবল ব্যবহারের নির্দেশনা
- **🪝 নতুনদের জন্য "হুক সম্পর্কে নতুন?" পরিচিতি** `docs/chapter-04-infrastructure/deployment-guide.md`-এ — হুক কী, হুক-স্টেজের একটি টেবিল, একটি ন্যূনতম প্রাথমিক হুক, এবং `azd hooks run` ব্যবহার করে ম্যানুয়ালি হুক চালানো
- **✅ "আপনার ডিপ্লয় যাচাই করুন" চেকলিস্ট** `docs/chapter-01-foundation/first-project.md`-এর ধাপ ৫-এ যোগ করা হয়েছে — স্মোক টেস্ট, হেলথ-এন্ডপয়েন্ট পরীক্ষা, এবং সাফল্যের স্পষ্ট মানদণ্ড
- **🧩 নতুন প্রিভিউ এক্সটেনশনের ব্যাখ্যা** `azure.ai.skills` এবং `azure.ai.connections` (এগুলো কী এবং কখন ব্যবহার করবেন) `docs/chapter-08-production/production-ai-practices.md`-এ

#### পরিবর্তিত
- **🧭 অধ্যায় ৫-এর পাঠের টেবিল** সংশোধন করা হয়েছে: `multi-agent-basics.md` এখন পাঠ ১ (একমাত্র সম্পূর্ণ হাতে-কলমে পাঠ), এবং পাঠ ২ অধ্যায় ৬-এ রয়েছে—এটি স্পষ্টভাবে উল্লেখ করা হয়েছে; পাশাপাশি Retail পরিস্থিতিটি এক-কমান্ডের টেমপ্লেট নয়, বরং একটি আর্কিটেকচার ব্লুপ্রিন্ট—এটিও পরিষ্কার করা হয়েছে
- **🧭 অধ্যায় ১-এর পাঠের টেবিল**-এ এখন নতুন "আপনার নিজের অ্যাপ নিয়ে আসুন" পাঠ (পাঠ ৪) অন্তর্ভুক্ত
- **🔗 নেভিগেশন ফুটার** আপডেট করা হয়েছে: `first-project.md` এখন পরবর্তী `bring-your-own-app.md`-এর লিঙ্ক দেয়

#### সংশোধন
- **🧱 "উল্লেখ করা হয়েছে কিন্তু নেই" Terraform ঘাটতি পূরণ করা হয়েছে** — কোর্সে আগে Terraform সমর্থনের উল্লেখ ছিল, কিন্তু সেটি দেখানো হয়নি
- **🔀 অধ্যায় ৫-এর বিভ্রান্তিকর ক্রস-লিঙ্ক সংশোধন করা হয়েছে** — এগুলোতে পূর্ণাঙ্গ মাল্টি-এজেন্ট বাস্তবায়ন থাকার ইঙ্গিত দেওয়া হয়েছিল, যদিও সেখানে কেবল একটি আর্কিটেকচার ব্লুপ্রিন্ট ছিল

#### আপডেট করা ফাইল
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md` *(নতুন)*
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md` *(নতুন)*
- `docs/chapter-08-production/production-ai-practices.md`

---

### [v3.20.0] - 2026-06-16

#### AZD 1.25.6 রিফ্রেশ, সম্পূর্ণ এজেন্ট লাইফসাইকেল কমান্ড এবং Aspire-এর নতুন ব্র্যান্ড পরিচিতি
**এই সংস্করণে কোর্সকে `azd` `1.25.6` (জুন ২০২৬) এবং `azure.ai.agents` `0.1.40-preview` এক্সটেনশনের সঙ্গে পুনরায় যাচাই করা হয়েছে, AI নির্দেশনাকে "একটি এজেন্টের কাঠামো তৈরি করা" থেকে সম্পূর্ণ এজেন্ট লাইফসাইকেল (পরীক্ষা → মূল্যায়ন → অপ্টিমাইজ → পরিদর্শন → মুছে ফেলা) পর্যন্ত প্রসারিত করা হয়েছে, নতুন `azure.ai.skills` এবং `azure.ai.connections` প্রিভিউ এক্সটেনশন তুলে ধরা হয়েছে, এবং ".NET Aspire" → "Aspire" পণ্য-নাম পরিবর্তনের কথা উল্লেখ করা হয়েছে।**

#### যোগ করা হয়েছে
- **🔁 ডকুমেন্টেশনজুড়ে নতুনদের এবং AI ইঞ্জিনিয়ারদের জন্য সম্পূর্ণ এজেন্ট লাইফসাইকেল অন্তর্ভুক্তি:**
  - `docs/chapter-01-foundation/azd-basics.md` — এক্সটেনশন এবং AI কমান্ড বিভাগে লাইফসাইকেল টেবিল (কাঠামো তৈরি → পরীক্ষা → পরিমাপ → উন্নতি → পরিদর্শন → পরিষ্কার) যোগ করা হয়েছে
  - `docs/chapter-08-production/production-ai-practices.md` — `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, এবং `delete --force` নিয়ে "এজেন্ট লাইফসাইকেল পরিচালনা" নামে নতুন বিভাগ
  - `resources/cheat-sheet.md` — AI Agent Commands-এ `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, এবং `delete --force` যোগ করে প্রসারিত করা হয়েছে
- **🧩 নতুন প্রিভিউ এক্সটেনশন** নথিভুক্ত করা হয়েছে: `azure.ai.skills` (পুনর্ব্যবহারযোগ্য এজেন্ট দক্ষতা) এবং `azure.ai.connections` (Foundry সংযোগ) এক্সটেনশন টেবিল ও চিট শিটে যোগ করা হয়েছে
- **⏱️ প্রতিক্রিয়ার সময়-সংক্রান্ত নির্দেশনা** — `azd ai agent invoke` উদাহরণে এখন উল্লেখ করা হয়েছে যে এটি মোট ল্যাটেন্সি এবং প্রথম বাইট পেতে লাগা সময় দেখায়
- **📌 মূল README-তে সংস্করণ ব্যানার**—শিক্ষার্থীদের `azd version` এবং `azd upgrade`-এর দিকে নির্দেশ করে

#### পরিবর্তিত
- **✅ যাচাইয়ের ভিত্তিমাত্রা আপডেট করা হয়েছে**—সমস্ত অধ্যায়ের README এবং কর্মশালার ডকুমেন্টেশনে `azd 1.23.12` (মার্চ ২০২৬) থেকে `azd 1.25.6` (জুন ২০২৬)-এ
- **🤖 অধ্যায় ২-এর এক্সটেনশন নোট** `azure.ai.agents` `0.1.18-preview` থেকে `0.1.40-preview`-এ আপডেট করা হয়েছে
- **🧪 কর্মশালার যাচাইয়ের উদাহরণ** (`azd version` আউটপুট) `1.25.6`-এ আপডেট করা হয়েছে
- **🧭 README-র "আজ azd-তে নতুন কী"** অংশটি নতুন করে সাজানো হয়েছে, যাতে এন্ড-টু-এন্ড এজেন্ট লাইফসাইকেল, নতুন AI এক্সটেনশন এবং সাম্প্রতিক ব্যবহার-সুবিধার সংশোধনগুলো তুলে ধরা যায় (`azd init` idempotency, `azd auth login` পুরোনো টোকেন মুছে ফেলা, `azd tool` প্রথমবার চালানোর প্রম্পট)
- **📖 অধ্যায় ২-এর agents.md (বিকল্প ৪)** এখন শিক্ষার্থীদের `azd up`-এ থেমে না থেকে ডিপ্লয়ের পরের লাইফসাইকেল কমান্ডগুলোর দিকে নির্দেশ করে

#### সংশোধন
- **🏷️ পণ্যের নামকরণ** — Aspire-এর ব্র্যান্ড পরিবর্তনের নোট যোগ করা হয়েছে (".NET Aspire" এখন শুধু "Aspire"); azd-এর Aspire সমর্থনে কোনো পরিবর্তন নেই
- **🔎 লাইভ রিলিজ যাচাই** Azure Developer CLI রিলিজ ফিডের সঙ্গে মিলিয়ে নিশ্চিত করা হয়েছে: স্থিতিশীল CLI `1.25.6` (2026-06-12) এবং `azure.ai.agents` `0.1.40-preview` (2026-06-15)

#### আপডেট করা ফাইল
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-08-production/README.md`
- `docs/chapter-08-production/production-ai-practices.md`
- `resources/cheat-sheet.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`

---

### [v3.19.1] - 2026-03-27

#### নতুনদের অনবোর্ডিংয়ের স্পষ্টীকরণ, সেটআপ যাচাই এবং AZD কমান্ডের চূড়ান্ত পরিচ্ছন্নতা
**এই সংস্করণে AZD 1.23 যাচাই-পর্যালোচনার পর নতুনদের ওপর গুরুত্ব দিয়ে ডকুমেন্টেশন হালনাগাদ করা হয়েছে: AZD-কে অগ্রাধিকার দেওয়া প্রমাণীকরণ নির্দেশনা স্পষ্ট করা হয়েছে, স্থানীয় সেটআপ যাচাইয়ের স্ক্রিপ্ট যোগ করা হয়েছে, লাইভ AZD CLI-এর সঙ্গে গুরুত্বপূর্ণ কমান্ড যাচাই করা হয়েছে, এবং পরিবর্তন-তালিকার বাইরের পুরোনো ইংরেজি-উৎসের কমান্ড-উল্লেখগুলো শেষবারের মতো সরানো হয়েছে।**

#### যোগ করা হয়েছে
- **🧪 নতুনদের জন্য সেটআপ যাচাইয়ের স্ক্রিপ্ট**—`validate-setup.ps1` এবং `validate-setup.sh` দিয়ে, যাতে শিক্ষার্থীরা অধ্যায় ১ শুরু করার আগে প্রয়োজনীয় টুল আছে কি না নিশ্চিত করতে পারে
- **✅ শুরুতেই সেটআপ যাচাইয়ের ধাপ** মূল README এবং অধ্যায় ১-এর README-তে, যাতে `azd up`-এর আগে অনুপস্থিত পূর্বশর্তগুলো ধরা পড়ে

#### পরিবর্তিত
- **🔐 নতুনদের জন্য প্রমাণীকরণ নির্দেশনা** এখন ধারাবাহিকভাবে `azd auth login`-কে AZD ওয়ার্কফ্লোর প্রধান পথ হিসেবে বিবেচনা করে; সরাসরি Azure CLI কমান্ড ব্যবহার না করলে `az login`-কে ঐচ্ছিক হিসেবে উল্লেখ করা হয়েছে
- **📚 অধ্যায় ১-এর অনবোর্ডিং ধারা** এখন শিক্ষার্থীদের ইনস্টলেশন, প্রমাণীকরণ এবং প্রথম ডিপ্লয়ের ধাপের আগে তাদের স্থানীয় সেটআপ যাচাই করতে বলে
- **🛠️ যাচাইকারী বার্তা** এখন AZD-শুধু নতুনদের পথের জন্য বাধ্যতামূলক প্রয়োজনীয়তা এবং ঐচ্ছিক Azure CLI সতর্কবার্তার মধ্যে স্পষ্ট পার্থক্য করে
- **📖 কনফিগারেশন, সমস্যা সমাধান এবং উদাহরণের ডকুমেন্টেশন**—যেখানে আগে প্রেক্ষাপট ছাড়াই দুটিকে উপস্থাপন করা হয়েছিল, সেখানে এখন বাধ্যতামূলক AZD প্রমাণীকরণ এবং ঐচ্ছিক Azure CLI সাইন-ইন-এর মধ্যে পার্থক্য দেখায়

#### সংশোধন
- **📋 ইংরেজি-উৎসের অবশিষ্ট কমান্ড-উল্লেখগুলো** বর্তমান AZD ফরম্যাটে আপডেট করা হয়েছে; এর মধ্যে চিট শিটে `azd config show` এবং Azure Portal-এর ওভারভিউ নির্দেশনা বোঝানো হয়েছে এমন স্থানে `azd monitor --overview` অন্তর্ভুক্ত
- **🧭 অধ্যায় ১-এ নতুনদের জন্য করা দাবিগুলো** নমনীয় করা হয়েছে, যাতে সব টেমপ্লেট ও Azure রিসোর্সে ত্রুটিমুক্ত ফল বা রোলব্যাক নিশ্চিত হওয়ার অতিরিক্ত প্রতিশ্রুতি না দেওয়া হয়
- **🔎 লাইভ CLI যাচাই** `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`, এবং `azd down --force --purge`-এর বর্তমান সমর্থন নিশ্চিত করেছে

#### আপডেট করা ফাইল
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-01-foundation/installation.md`
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `examples/container-app/README.md`
- `examples/database-app/README.md`
- `resources/cheat-sheet.md`
- `validate-setup.ps1`
- `validate-setup.sh`

---

### [v3.19.0] - 2026-03-26

#### AZD 1.23.12 যাচাই, কর্মশালার পরিবেশ সম্প্রসারণ এবং AI মডেল হালনাগাদ
**এই সংস্করণে `azd` `1.23.12`-এর সঙ্গে মিলিয়ে ডকুমেন্টেশন যাচাই করা হয়েছে, পুরোনো AZD কমান্ডের উদাহরণ আপডেট করা হয়েছে, AI মডেলের নির্দেশনা বর্তমান ডিফল্ট অনুযায়ী হালনাগাদ করা হয়েছে, এবং GitHub Codespaces-এর বাইরেও dev container ও স্থানীয় ক্লোন সমর্থন করে কর্মশালার নির্দেশনা প্রসারিত করা হয়েছে।**

#### যোগ করা হয়েছে
- **✅ মূল অধ্যায় এবং কর্মশালার ডকুমেন্টেশনজুড়ে যাচাই-সংক্রান্ত নোট**—যাতে নতুন বা পুরোনো CLI বিল্ড ব্যবহারকারী শিক্ষার্থীদের জন্য পরীক্ষিত AZD ভিত্তিমাত্রা স্পষ্ট হয়
- **⏱️ ডিপ্লয়ের সময়সীমা-সংক্রান্ত নির্দেশনা** `azd deploy --timeout 1800` ব্যবহার করে দীর্ঘ সময় ধরে চলা AI অ্যাপ ডিপ্লয়ের জন্য
- **🔎 এক্সটেনশন পরিদর্শনের ধাপ**—AI ওয়ার্কফ্লো ডকুমেন্টেশনে `azd extension show azure.ai.agents` দিয়ে
- **🌐 কর্মশালার পরিবেশ নিয়ে আরও বিস্তৃত নির্দেশনা**—MkDocs-সহ GitHub Codespaces, dev container এবং স্থানীয় ক্লোনের জন্য

#### পরিবর্তিত
- **📚 অধ্যায়ের পরিচিতিমূলক README**—এখন ভিত্তি, কনফিগারেশন, অবকাঠামো, মাল্টি-এজেন্ট, ডিপ্লয়ের পূর্ববর্তী ধাপ, সমস্যা সমাধান এবং প্রোডাকশন বিভাগজুড়ে `azd 1.23.12`-এর সঙ্গে মিলিয়ে যাচাইয়ের কথা ধারাবাহিকভাবে উল্লেখ করে
- **🛠️ AZD কমান্ডের উল্লেখগুলো** ডকুমেন্টেশনজুড়ে বর্তমান ফরম্যাটে আপডেট করা হয়েছে:
  - `azd config list` → `azd config show`
  - `azd env show` → প্রেক্ষাপট অনুযায়ী `azd env list` অথবা `azd env get-value(s)`
  - `azd auth whoami` → `azd auth status`
  - Application Insights-এর ওভারভিউ বোঝানো হলে `azd monitor` → `azd monitor --overview`
- **🧪 Provision প্রিভিউয়ের উদাহরণ** `azd provision --preview` এবং `azd provision --preview -e production`-এর মতো বর্তমানে সমর্থিত ব্যবহার অনুযায়ী সরল করা হয়েছে
- **🧭 কর্মশালার ধারা** আপডেট করা হয়েছে, যাতে শিক্ষার্থীরা Codespaces-এ, dev container-এ অথবা স্থানীয় ক্লোনে ল্যাবগুলো সম্পন্ন করতে পারে; শুধু Codespaces-এ চালানোর পূর্বধারণা আর নেই
- **🔐 প্রমাণীকরণ নির্দেশনা** এখন AZD ওয়ার্কফ্লোর জন্য `azd auth login`-কে অগ্রাধিকার দেয়; সরাসরি Azure CLI কমান্ড ব্যবহারের ক্ষেত্রে `az login`-কে ঐচ্ছিক হিসেবে রাখা হয়েছে

#### সংশোধন
- **🪟 Windows ইনস্টল কমান্ড** ইনস্টলেশন নির্দেশিকায় বর্তমান `winget` প্যাকেজের অক্ষরের বিন্যাস অনুযায়ী মানসম্মত করা হয়েছে
- **🐧 Linux ইনস্টল নির্দেশনা** অসমর্থিত ডিস্ট্রো-নির্দিষ্ট `azd` প্যাকেজ ম্যানেজারের নির্দেশ এড়াতে সংশোধন করা হয়েছে এবং প্রাসঙ্গিক ক্ষেত্রে রিলিজ অ্যাসেটের দিকে নির্দেশ করা হয়েছে
- **📦 AI মডেলের উদাহরণ** `gpt-35-turbo` এবং `text-embedding-ada-002`-এর মতো পুরোনো ডিফল্ট থেকে `gpt-4.1-mini`, `gpt-4.1`, এবং `text-embedding-3-large`-এর মতো বর্তমান উদাহরণে হালনাগাদ করা হয়েছে
- **📋 ডিপ্লয় ও ডায়াগনস্টিকসের কোডাংশ** লগ, স্ক্রিপ্ট এবং সমস্যা সমাধানের ধাপে বর্তমান এনভায়রনমেন্ট ও স্ট্যাটাস কমান্ড ব্যবহারের জন্য সংশোধন করা হয়েছে
- **⚙️ GitHub Actions নির্দেশনা** `Azure/setup-azd@v1.0.0` থেকে `Azure/setup-azd@v2`-এ আপডেট করা হয়েছে
- **🤖 MCP/Copilot সম্মতি-সংক্রান্ত নির্দেশনা** `azd mcp consent` থেকে `azd copilot consent list`-এ আপডেট করা হয়েছে

#### উন্নত করা হয়েছে
- **🧠 AI অধ্যায়ের নির্দেশনা** এখন প্রিভিউ-নির্ভর `azd ai` আচরণ, টেন্যান্ট-নির্দিষ্ট লগইন, বর্তমান এক্সটেনশন ব্যবহার এবং হালনাগাদ মডেল ডিপ্লয়ের সুপারিশগুলো আরও ভালোভাবে ব্যাখ্যা করে
- **🧪 কর্মশালার নির্দেশনা** হাতে-কলমে ল্যাবের জন্য এখন আরও বাস্তবসম্মত সংস্করণের উদাহরণ এবং পরিবেশ সেটআপের আরও স্পষ্ট ভাষা ব্যবহার করে
- **📈 প্রোডাকশন ও সমস্যা সমাধানের ডকুমেন্টেশন** এখন বর্তমান মনিটরিং, ফলব্যাক মডেল এবং খরচের স্তরের উদাহরণের সঙ্গে আরও ভালোভাবে সামঞ্জস্যপূর্ণ

#### আপডেট করা ফাইল
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-01-foundation/installation.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/ai-model-deployment.md`
- `docs/chapter-02-ai-development/ai-workshop-lab.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-03-configuration/configuration.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-06-pre-deployment/preflight-checks.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `docs/chapter-07-troubleshooting/common-issues.md`
- `docs/chapter-08-production/README.md`
- `docs/chapter-08-production/production-ai-practices.md`
- `workshop/README.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/1-Select-AI-Template.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`
- `workshop/docs/instructions/3-Deconstruct-AI-Template.md`
- `workshop/docs/instructions/5-Customize-AI-Template.md`

---

### [v3.18.0] - 2026-03-16

#### AZD AI CLI কমান্ড, বিষয়বস্তু যাচাই এবং টেমপ্লেট সম্প্রসারণ
**এই সংস্করণে AI-সম্পর্কিত সব অধ্যায়ে `azd ai`, `azd extension` এবং `azd mcp` কমান্ডের সমর্থন যোগ করা হয়েছে, agents.md-তে ভাঙা লিংক ও অবচিত কোড ঠিক করা হয়েছে, চিট শিট আপডেট করা হয়েছে এবং যাচাইকৃত বিবরণ ও নতুন Azure AI AZD টেমপ্লেট দিয়ে Example Templates বিভাগটি ঢেলে সাজানো হয়েছে।**

#### যোগ করা হয়েছে
- **🤖 AZD AI CLI-এর সমর্থন** ৭টি ফাইলে (আগে শুধু অধ্যায় ৮-এ ছিল):
  - `docs/chapter-01-foundation/azd-basics.md` — `azd extension`, `azd ai agent init` এবং `azd mcp` পরিচয় করিয়ে দেওয়ার জন্য নতুন "Extensions and AI Commands" বিভাগ
  - `docs/chapter-02-ai-development/agents.md` — বিকল্প ৪: তুলনামূলক সারণিসহ `azd ai agent init` (টেমপ্লেট বনাম ম্যানিফেস্ট পদ্ধতি)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` — "Foundry-এর জন্য AZD Extensions" এবং "Agent-First Deployment" উপবিভাগ
  - `docs/chapter-05-multi-agent/README.md` — কুইক স্টার্টে এখন টেমপ্লেট ও ম্যানিফেস্টভিত্তিক—দুই ধরনের ডিপ্লয়মেন্ট পদ্ধতিই দেখানো হয়েছে
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — ডিপ্লয় বিভাগে এখন `azd ai agent init` বিকল্পটিও রয়েছে
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` — "ডায়াগনস্টিকের জন্য AZD এক্সটেনশন কমান্ড" উপবিভাগ
  - `resources/cheat-sheet.md` — `azd extension`, `azd ai agent init`, `azd mcp` এবং `azd infra generate`-সহ নতুন "AI ও এক্সটেনশন কমান্ড" বিভাগ
- **📦 নতুন AZD AI উদাহরণ টেমপ্লেট** `microsoft-foundry-integration.md`-এ:
  - **azure-search-openai-demo-csharp** — Blazor WebAssembly, Semantic Kernel এবং ভয়েস চ্যাট সমর্থনসহ .NET RAG চ্যাট
  - **azure-search-openai-demo-java** — ACA/AKS ডিপ্লয়মেন্ট বিকল্পসহ Langchain4J ব্যবহার করে তৈরি Java RAG চ্যাট
  - **contoso-creative-writer** — Azure AI Agent Service, Bing Grounding এবং Prompty ব্যবহার করে তৈরি মাল্টি-এজেন্ট সৃজনশীল লেখার অ্যাপ
  - **serverless-chat-langchainjs** — স্থানীয় ডেভেলপমেন্টে Ollama সমর্থনসহ Azure Functions + LangChain.js + Cosmos DB ব্যবহার করে সার্ভারলেস RAG
  - **chat-with-your-data-solution-accelerator** — অ্যাডমিন পোর্টাল, Teams ইন্টিগ্রেশন এবং PostgreSQL/Cosmos DB বিকল্পসহ এন্টারপ্রাইজ RAG অ্যাক্সেলারেটর
  - **azure-ai-travel-agents** — .NET, Python, Java এবং TypeScript-এ সার্ভারসহ মাল্টি-এজেন্ট MCP অর্কেস্ট্রেশনের রেফারেন্স অ্যাপ
  - **azd-ai-starter** — Azure AI ইনফ্রাস্ট্রাকচারের জন্য ন্যূনতম Bicep স্টার্টার টেমপ্লেট
  - **🔗 Awesome AZD AI Gallery-এর লিংক** — [awesome-azd AI gallery](https://azure.github.io/awesome-azd/?tags=ai)-এর রেফারেন্স (৮০টিরও বেশি টেমপ্লেট)

#### ঠিক করা হয়েছে
- **🔗 agents.md নেভিগেশন**: আগের/পরের লিংকগুলো এখন অধ্যায় ২-এর README পাঠের ক্রমের সঙ্গে মেলে (Microsoft Foundry Integration → Agents → AI Model Deployment)
- **🔗 agents.md-এর ভাঙা লিংক**: `production-ai-practices.md` সংশোধন করে `../chapter-08-production/production-ai-practices.md` করা হয়েছে (৩টি ক্ষেত্রে)
- **📦 agents.md-এর অবচিত কোড**: `opencensus`-এর পরিবর্তে `azure-monitor-opentelemetry` + OpenTelemetry SDK ব্যবহার করা হয়েছে
- **🐛 agents.md-এর অবৈধ API**: `max_tokens`-কে `create_agent()` থেকে `create_run()`-এ `max_completion_tokens` হিসেবে সরানো হয়েছে
- **🔢 agents.md-তে টোকেন গণনা**: আনুমানিক `len//4` হিসাবের বদলে `tiktoken.encoding_for_model()` ব্যবহার করা হয়েছে
- **azure-search-openai-demo**: সার্ভিসের বিবরণ "Cognitive Search + App Service" থেকে "Azure AI Search + Azure Container Apps"-এ সংশোধন করা হয়েছে (২০২৪ সালের অক্টোবর থেকে ডিফল্ট হোস্ট পরিবর্তিত হয়েছে)
- **contoso-chat**: রিপোজিটরির প্রকৃত শিরোনাম ও প্রযুক্তি-স্ট্যাকের সঙ্গে মিল রেখে Azure AI Foundry + Prompty উল্লেখ করে বিবরণ আপডেট করা হয়েছে

#### সরানো হয়েছে
- **ai-document-processing**: অকার্যকর টেমপ্লেট রেফারেন্স সরানো হয়েছে (রিপোজিটরিটি AZD টেমপ্লেট হিসেবে সর্বসাধারণের জন্য প্রবেশযোগ্য নয়)

#### উন্নত করা হয়েছে
- **📝 agents.md-এর অনুশীলন**: অনুশীলন ১-এ এখন প্রত্যাশিত আউটপুট ও `azd monitor` ধাপ দেখানো হয়েছে; অনুশীলন ২-এ সম্পূর্ণ `FunctionTool` রেজিস্ট্রেশন কোড রয়েছে; অনুশীলন ৩-এ অস্পষ্ট নির্দেশনার বদলে নির্দিষ্ট `prepdocs.py` কমান্ড দেওয়া হয়েছে
- **📚 agents.md-এর রিসোর্স**: ডকুমেন্টেশনের লিংকগুলো বর্তমান Azure AI Agent Service-এর ডকুমেন্টেশন ও কুইকস্টার্টে আপডেট করা হয়েছে
- **📋 agents.md-এর পরবর্তী ধাপের সারণি**: পুরো অধ্যায়টি অন্তর্ভুক্ত করতে AI Workshop Lab-এর লিংক যোগ করা হয়েছে

#### আপডেট করা ফাইল
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/coordination-patterns.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `resources/cheat-sheet.md`

---

### [v3.17.0] - 2026-02-05

#### কোর্স নেভিগেশনের উন্নতি
**এই সংস্করণে উন্নত সারণি বিন্যাসের মাধ্যমে README.md-এর অধ্যায় নেভিগেশন আরও ভালো করা হয়েছে।**

#### পরিবর্তন
- **কোর্স ম্যাপের সারণি**: সরাসরি পাঠের লিংক, সময়ের আনুমানিক হিসাব এবং জটিলতার রেটিং যোগ করে উন্নত করা হয়েছে
- **ফোল্ডার পরিচ্ছন্নতা**: অপ্রয়োজনীয় পুরোনো ফোল্ডারগুলো সরানো হয়েছে (deployment/, getting-started/, pre-deployment/, troubleshooting/)
- **লিংক যাচাই**: কোর্স ম্যাপের সারণিতে থাকা ২১টিরও বেশি অভ্যন্তরীণ লিংক যাচাই করা হয়েছে

### [v3.16.0] - 2026-02-05

#### পণ্যের নামের আপডেট
**এই সংস্করণে পণ্যের উল্লেখগুলো বর্তমান Microsoft ব্র্যান্ডিং অনুযায়ী আপডেট করা হয়েছে।**

#### পরিবর্তন
- **Microsoft Foundry → Microsoft Foundry**: অনুবাদবহির্ভূত সব ফাইলে উল্লেখগুলো আপডেট করা হয়েছে
- **Azure AI Agent Service → Foundry Agents**: বর্তমান ব্র্যান্ডিং প্রতিফলিত করতে সার্ভিসের নাম আপডেট করা হয়েছে

#### আপডেট করা ফাইল
- `README.md` - কোর্সের মূল ল্যান্ডিং পেজ
- `changelog.md` - সংস্করণের ইতিহাস
- `course-outline.md` - কোর্সের কাঠামো
- `docs/chapter-02-ai-development/agents.md` - AI এজেন্ট নির্দেশিকা
- `examples/README.md` - উদাহরণবিষয়ক ডকুমেন্টেশন
- `workshop/README.md` - ওয়ার্কশপের ল্যান্ডিং পেজ
- `workshop/docs/index.md` - ওয়ার্কশপের সূচি
- `workshop/docs/instructions/*.md` - ওয়ার্কশপের সব নির্দেশনামূলক ফাইল

---

### [v3.15.0] - 2026-02-05

#### রিপোজিটরির বড় ধরনের পুনর্গঠন: অধ্যায়ভিত্তিক ফোল্ডারের নাম
**এই সংস্করণে আরও স্পষ্ট নেভিগেশনের জন্য ডকুমেন্টেশনকে আলাদা অধ্যায়ের ফোল্ডারে পুনর্গঠন করা হয়েছে।**

#### ফোল্ডারের নাম পরিবর্তন
পুরোনো ফোল্ডারগুলোর বদলে অধ্যায়-নম্বরযুক্ত ফোল্ডার তৈরি করা হয়েছে:
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- নতুন যোগ করা হয়েছে: `docs/chapter-05-multi-agent/`

#### ফাইল স্থানান্তর
| ফাইল | কোথা থেকে | কোথায় |
|------|------|---|
| azd-basics.md | getting-started/ | chapter-01-foundation/ |
| installation.md | getting-started/ | chapter-01-foundation/ |
| first-project.md | getting-started/ | chapter-01-foundation/ |
| configuration.md | getting-started/ | chapter-03-configuration/ |
| authsecurity.md | getting-started/ | chapter-03-configuration/ |
| microsoft-foundry-integration.md | microsoft-foundry/ | chapter-02-ai-development/ |
| agents.md | microsoft-foundry/ | chapter-02-ai-development/ |
| ai-model-deployment.md | microsoft-foundry/ | chapter-02-ai-development/ |
| ai-workshop-lab.md | microsoft-foundry/ | chapter-02-ai-development/ |
| production-ai-practices.md | microsoft-foundry/ | chapter-08-production/ |
| deployment-guide.md | deployment/ | chapter-04-infrastructure/ |
| provisioning.md | deployment/ | chapter-04-infrastructure/ |
| প্রি-ডিপ্লয়মেন্টের সব ফাইল | pre-deployment/ | chapter-06-pre-deployment/ |
| ট্রাবলশুটিংয়ের সব ফাইল | troubleshooting/ | chapter-07-troubleshooting/ |

#### যোগ করা হয়েছে
- **📚 অধ্যায়ের README ফাইল**: প্রতিটি অধ্যায়ের ফোল্ডারে README.md তৈরি করা হয়েছে, যাতে রয়েছে:
  - শেখার লক্ষ্য ও সময়কাল
  - বিবরণসহ পাঠের সারণি
  - কুইক স্টার্ট কমান্ড
  - অন্যান্য অধ্যায়ে যাওয়ার নেভিগেশন

#### পরিবর্তন
- **🔗 সব অভ্যন্তরীণ লিংক আপডেট**: ডকুমেন্টেশনের সব ফাইলে ৭৮টিরও বেশি পাথ আপডেট করা হয়েছে
- **🗺️ মূল README.md**: নতুন অধ্যায় কাঠামো অনুযায়ী কোর্স ম্যাপ আপডেট করা হয়েছে
- **📝 examples/README.md**: অধ্যায়ের ফোল্ডারগুলোর ক্রস-রেফারেন্স আপডেট করা হয়েছে

#### সরানো হয়েছে
- পুরোনো ফোল্ডার কাঠামো (getting-started/, microsoft-foundry/, deployment/, pre-deployment/, troubleshooting/, ai-foundry/)

---

### [v3.14.0] - 2026-02-05

#### রিপোজিটরি পুনর্গঠন: অধ্যায় নেভিগেশন
**এই সংস্করণে অধ্যায় নেভিগেশনের README ফাইল যোগ করা হয়েছিল (v3.15.0-তে এর পরিবর্তে নতুন ব্যবস্থা এসেছে)।**

---

### [v3.13.0] - 2026-02-05

#### AI এজেন্টের নতুন নির্দেশিকা
**এই সংস্করণে Azure Developer CLI দিয়ে AI এজেন্ট ডিপ্লয় করার একটি পূর্ণাঙ্গ নির্দেশিকা যোগ করা হয়েছে।**

#### যোগ করা হয়েছে
- **🤖 docs/microsoft-foundry/agents.md**: পূর্ণাঙ্গ নির্দেশিকা, এতে রয়েছে:
  - AI এজেন্ট কী এবং কীভাবে সেগুলো চ্যাটবট থেকে আলাদা
  - দ্রুত শুরু করার জন্য তিনটি এজেন্ট টেমপ্লেট (Foundry Agents, Prompty, RAG)
  - এজেন্ট আর্কিটেকচারের ধরন (একক এজেন্ট, RAG, মাল্টি-এজেন্ট)
  - টুল কনফিগারেশন ও কাস্টমাইজেশন
  - মনিটরিং ও মেট্রিক্স ট্র্যাকিং
  - খরচের বিবেচনা ও অপ্টিমাইজেশন
  - প্রচলিত ট্রাবলশুটিং পরিস্থিতি
  - সফলতার মানদণ্ডসহ হাতে-কলমে তিনটি অনুশীলন

#### বিষয়বস্তুর কাঠামো
- **ভূমিকা**: নতুনদের জন্য এজেন্টের ধারণা
- **কুইক স্টার্ট**: `azd init --template get-started-with-ai-agents` দিয়ে এজেন্ট ডিপ্লয় করুন
- **আর্কিটেকচারের ধরন**: এজেন্টের ধরনগুলোর দৃশ্যমান চিত্র
- **কনফিগারেশন**: টুল সেটআপ ও পরিবেশ ভেরিয়েবল
- **মনিটরিং**: Application Insights ইন্টিগ্রেশন
- **অনুশীলন**: ধাপে ধাপে হাতে-কলমে শেখা (প্রতিটি ২০-৪৫ মিনিট)

---

### [v3.12.0] - 2026-02-05

#### DevContainer পরিবেশ আপডেট
**এই সংস্করণে AZD শেখার অভিজ্ঞতার জন্য আধুনিক টুল এবং আরও ভালো ডিফল্ট সেটিংস দিয়ে ডেভেলপমেন্ট কনটেইনারের কনফিগারেশন আপডেট করা হয়েছে।**

#### পরিবর্তন
- **🐳 বেস ইমেজ**: `python:3.12-bullseye` থেকে `python:3.12-bookworm`-এ আপডেট করা হয়েছে (সর্বশেষ স্থিতিশীল Debian)
- **📛 কনটেইনারের নাম**: স্পষ্টতার জন্য "Python 3" থেকে "AZD for Beginners" করা হয়েছে

#### যোগ করা হয়েছে
- **🔧 Dev Container-এর নতুন ফিচার**:
  - Bicep সমর্থন সক্রিয়সহ `azure-cli`
  - `node:20` (AZD টেমপ্লেটের জন্য LTS সংস্করণ)
  - টেমপ্লেট ব্যবস্থাপনার জন্য `github-cli`
  - কনটেইনার অ্যাপ ডিপ্লয়মেন্টের জন্য `docker-in-docker`

- **🔌 পোর্ট ফরওয়ার্ডিং**: প্রচলিত ডেভেলপমেন্ট কাজের জন্য আগে থেকেই কনফিগার করা পোর্ট:
  - 8000 (MkDocs প্রিভিউ)
  - 3000 (ওয়েব অ্যাপ)
  - 5000 (Python Flask)
  - 8080 (API)

- **🧩 VS Code-এর নতুন এক্সটেনশন**:
  - `ms-python.vscode-pylance` - উন্নত Python IntelliSense
  - `ms-azuretools.vscode-azurefunctions` - Azure Functions সমর্থন
  - `ms-azuretools.vscode-docker` - Docker সমর্থন
  - `ms-azuretools.vscode-bicep` - Bicep ভাষার সমর্থন
  - `ms-azure-devtools.azure-resource-groups` - Azure রিসোর্স ব্যবস্থাপনা
  - `yzhang.markdown-all-in-one` - Markdown সম্পাদনা
  - `DavidAnson.vscode-markdownlint` - Markdown লিন্টিং
  - `bierner.markdown-mermaid` - Mermaid ডায়াগ্রাম সমর্থন
  - `redhat.vscode-yaml` - YAML সমর্থন (azure.yaml-এর জন্য)
  - `eamodio.gitlens` - Git ভিজ্যুয়ালাইজেশন
  - `mhutchie.git-graph` - Git ইতিহাস

- **⚙️ VS Code সেটিংস**: Python ইন্টারপ্রেটার, সেভ করার সময় ফরম্যাট করা এবং অতিরিক্ত হোয়াইটস্পেস ছাঁটাইয়ের জন্য ডিফল্ট সেটিংস যোগ করা হয়েছে

- **📦 requirements-dev.txt আপডেট**:
  - MkDocs মিনিফাই প্লাগইন যোগ করা হয়েছে
  - কোডের গুণমান নিশ্চিত করতে pre-commit যোগ করা হয়েছে
  - Azure SDK প্যাকেজ যোগ করা হয়েছে (azure-identity, azure-mgmt-resource)

#### ঠিক করা হয়েছে
- **তৈরির পরের কমান্ড**: কনটেইনার চালু হলে এখন AZD ও Azure CLI ইনস্টল করা আছে কি না যাচাই করে

---

### [v3.11.0] - 2026-02-05

#### নতুনদের জন্য উপযোগী README-এর ব্যাপক উন্নতি
**এই সংস্করণে README.md নতুনদের জন্য আরও সহজবোধ্য করা হয়েছে এবং AI ডেভেলপারদের জন্য প্রয়োজনীয় রিসোর্স যোগ করা হয়েছে।**

#### যোগ করা হয়েছে
- **🆚 Azure CLI বনাম AZD তুলনা**: ব্যবহারিক উদাহরণসহ প্রতিটি টুল কখন ব্যবহার করতে হবে তার স্পষ্ট ব্যাখ্যা
- **🌟 Awesome AZD লিংক**: কমিউনিটি টেমপ্লেট গ্যালারি ও অবদান রাখার রিসোর্সের সরাসরি লিংক:
  - [Awesome AZD গ্যালারি](https://azure.github.io/awesome-azd/) - ডিপ্লয় করার জন্য প্রস্তুত ২০০টিরও বেশি টেমপ্লেট
  - [একটি টেমপ্লেট জমা দিন](https://github.com/Azure/awesome-azd/issues) - কমিউনিটিতে অবদান
- **🎯 কুইক স্টার্ট গাইড**: শুরু করার জন্য সহজ ৩-ধাপের নির্দেশনা (ইনস্টল → লগইন → ডিপ্লয়)
- **📊 অভিজ্ঞতাভিত্তিক নেভিগেশন সারণি**: ডেভেলপারের অভিজ্ঞতা অনুযায়ী কোথা থেকে শুরু করবেন তার স্পষ্ট নির্দেশনা

#### পরিবর্তন
- **README-এর কাঠামো**: ধাপে ধাপে তথ্য প্রকাশের জন্য পুনর্বিন্যাস করা হয়েছে—গুরুত্বপূর্ণ তথ্য আগে
- **ভূমিকা বিভাগ**: একেবারে নতুনদের জন্য "The Magic of `azd up`" ব্যাখ্যা করে নতুন করে লেখা হয়েছে
- **পুনরাবৃত্ত বিষয়বস্তু সরানো হয়েছে**: ট্রাবলশুটিংয়ের পুনরাবৃত্ত বিভাগ বাদ দেওয়া হয়েছে
- **সমস্যা সমাধানের কমান্ড**: বৈধ `azd logs` ব্যবহার করার জন্য `azd monitor --logs` রেফারেন্স ঠিক করা হয়েছে

#### সংশোধন করা হয়েছে
- **🔐 প্রমাণীকরণ কমান্ড**: cheat-sheet.md-তে `azd auth login` এবং `azd auth logout` যোগ করা হয়েছে
- **অবৈধ কমান্ড রেফারেন্স**: README-এর সমস্যা সমাধান বিভাগ থেকে অবশিষ্ট `azd logs` সরানো হয়েছে

#### নোট
- **পরিধি**: পরিবর্তনগুলো মূল README.md এবং resources/cheat-sheet.md-তে প্রয়োগ করা হয়েছে
- **লক্ষ্য পাঠক**: উন্নতিগুলো বিশেষভাবে AZD-তে নতুন ডেভেলপারদের জন্য করা হয়েছে

---

### [v3.10.0] - 2026-02-05

#### Azure Developer CLI কমান্ডের নির্ভুলতা হালনাগাদ
**এই সংস্করণে ডকুমেন্টেশনজুড়ে অস্তিত্বহীন AZD কমান্ডগুলো সংশোধন করা হয়েছে, যাতে কোডের সব উদাহরণে বৈধ Azure Developer CLI সিনট্যাক্স ব্যবহার করা হয়।**

#### সংশোধন করা হয়েছে
- **🔧 অস্তিত্বহীন AZD কমান্ড সরানো হয়েছে**: অবৈধ কমান্ডগুলোর ব্যাপক নিরীক্ষা ও সংশোধন:
  - `azd logs` (অস্তিত্ব নেই) → এর বদলে `azd monitor --logs` অথবা Azure CLI বিকল্প ব্যবহার করা হয়েছে
  - `azd service` সাবকমান্ড (অস্তিত্ব নেই) → এর বদলে `azd show` এবং Azure CLI ব্যবহার করা হয়েছে
  - `azd infra import/export/validate` (অস্তিত্ব নেই) → সরানো হয়েছে অথবা বৈধ বিকল্প দিয়ে প্রতিস্থাপন করা হয়েছে
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` ফ্ল্যাগ (অস্তিত্ব নেই) → সরানো হয়েছে
  - `azd provision --what-if/--rollback` ফ্ল্যাগ (অস্তিত্ব নেই) → `--preview` ব্যবহার করার জন্য হালনাগাদ করা হয়েছে
  - `azd config validate` (অস্তিত্ব নেই) → এর বদলে `azd config list` ব্যবহার করা হয়েছে
  - `azd info`, `azd history`, `azd metrics` (অস্তিত্ব নেই) → সরানো হয়েছে

- **📚 কমান্ড সংশোধনসহ হালনাগাদ করা ফাইল**:
  - `resources/cheat-sheet.md`: কমান্ড রেফারেন্সে বড় ধরনের পরিবর্তন
  - `docs/deployment/deployment-guide.md`: রোলব্যাক এবং ডিপ্লয়মেন্ট কৌশল সংশোধন করা হয়েছে
  - `docs/troubleshooting/debugging.md`: লগ বিশ্লেষণের বিভাগগুলো সংশোধন করা হয়েছে
  - `docs/troubleshooting/common-issues.md`: সমস্যা সমাধানের কমান্ড হালনাগাদ করা হয়েছে
  - `docs/troubleshooting/ai-troubleshooting.md`: AZD ডিবাগিং বিভাগ সংশোধন করা হয়েছে
  - `docs/getting-started/azd-basics.md`: মনিটরিং কমান্ড সংশোধন করা হয়েছে
  - `docs/getting-started/first-project.md`: মনিটরিং ও ডিবাগিংয়ের উদাহরণ হালনাগাদ করা হয়েছে
  - `docs/getting-started/installation.md`: সাহায্য ও সংস্করণের উদাহরণ সংশোধন করা হয়েছে
  - `docs/pre-deployment/application-insights.md`: লগ দেখার কমান্ড সংশোধন করা হয়েছে
  - `docs/pre-deployment/coordination-patterns.md`: এজেন্ট ডিবাগিং কমান্ড সংশোধন করা হয়েছে

- **📝 সংস্করণ রেফারেন্স হালনাগাদ করা হয়েছে**: 
  - `docs/getting-started/installation.md`: হার্ডকোড করা `1.5.0` সংস্করণের বদলে রিলিজের লিংকসহ সাধারণ `1.x.x` ব্যবহার করা হয়েছে

#### পরিবর্তিত
- **রোলব্যাক কৌশল**: Git-ভিত্তিক রোলব্যাক ব্যবহারের জন্য ডকুমেন্টেশন হালনাগাদ করা হয়েছে (AZD-তে বিল্ট-ইন রোলব্যাক নেই)
- **লগ দেখা**: `azd logs` রেফারেন্সের বদলে `azd monitor --logs`, `azd monitor --live` এবং Azure CLI কমান্ড ব্যবহার করা হয়েছে
- **পারফরম্যান্স বিভাগ**: অস্তিত্বহীন সমান্তরাল/ক্রমবর্ধমান ডিপ্লয়মেন্ট ফ্ল্যাগ সরানো হয়েছে এবং বৈধ বিকল্প দেওয়া হয়েছে

#### কারিগরি বিবরণ
- **বৈধ AZD কমান্ড**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- **বৈধ azd monitor ফ্ল্যাগ**: `--live`, `--logs`, `--overview`
- **সরানো বৈশিষ্ট্য**: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### নোট
- **যাচাইকরণ**: Azure Developer CLI v1.23.x-এর সঙ্গে মিলিয়ে কমান্ডগুলো যাচাই করা হয়েছে

---

### [v3.9.0] - 2026-02-05

#### ওয়ার্কশপ সমাপ্তি এবং ডকুমেন্টেশনের মান হালনাগাদ
**এই সংস্করণে ইন্টারঅ্যাকটিভ ওয়ার্কশপ মডিউলগুলো সম্পূর্ণ করা হয়েছে, সব ভাঙা ডকুমেন্টেশন লিংক ঠিক করা হয়েছে এবং Microsoft AZD ব্যবহারকারী AI ডেভেলপারদের জন্য সামগ্রিক বিষয়বস্তুর মান উন্নত করা হয়েছে।**

#### যোগ করা হয়েছে
- **📝 CONTRIBUTING.md**: অবদান রাখার নতুন নির্দেশিকা নথি, যাতে রয়েছে:
  - সমস্যা জানানো এবং পরিবর্তনের প্রস্তাব দেওয়ার স্পষ্ট নির্দেশনা
  - নতুন বিষয়বস্তুর জন্য ডকুমেন্টেশন মানদণ্ড
  - কোড উদাহরণের নির্দেশিকা এবং কমিট বার্তার রীতি
  - কমিউনিটিতে অংশগ্রহণের তথ্য

#### সম্পন্ন
- **🎯 ওয়ার্কশপ মডিউল 7 (সমাপনী)**: সম্পূর্ণ করা সমাপনী মডিউলে রয়েছে:
  - ওয়ার্কশপে অর্জিত বিষয়গুলোর বিস্তারিত সারসংক্ষেপ
  - AZD, টেমপ্লেট এবং Microsoft Foundry-সংক্রান্ত আয়ত্ত করা মূল ধারণার বিভাগ
  - শেখার যাত্রা চালিয়ে যাওয়ার সুপারিশ
  - কঠিনতার মাত্রাসহ ওয়ার্কশপের চ্যালেঞ্জ অনুশীলন
  - কমিউনিটির মতামত ও সহায়তার লিংক

- **📚 ওয়ার্কশপ মডিউল 3 (বিশ্লেষণ)**: শেখার লক্ষ্যগুলো হালনাগাদ করা হয়েছে, যাতে রয়েছে:
  - MCP সার্ভারসহ GitHub Copilot সক্রিয় করার নির্দেশনা
  - AZD টেমপ্লেট ফোল্ডারের কাঠামো বোঝা
  - ইনফ্রাস্ট্রাকচার-অ্যাজ-কোড (Bicep) সংগঠনের ধরন
  - হাতে-কলমে ল্যাবের নির্দেশনা

- **🔧 ওয়ার্কশপ মডিউল 6 (সম্পদ অপসারণ)**: সম্পন্ন করা হয়েছে, এতে রয়েছে:
  - রিসোর্স পরিষ্কার এবং খরচ ব্যবস্থাপনার লক্ষ্য
  - নিরাপদে ইনফ্রাস্ট্রাকচার সরিয়ে নিতে `azd down` ব্যবহার
  - সফট-ডিলিট করা কগনিটিভ সার্ভিস পুনরুদ্ধারের নির্দেশনা
  - GitHub Copilot এবং Azure Portal ঘুরে দেখার জন্য বোনাস প্রম্পট

#### সংশোধন করা হয়েছে
- **🔗 ভাঙা লিংক ঠিক করা হয়েছে**: ১৫টিরও বেশি ভাঙা অভ্যন্তরীণ ডকুমেন্টেশন লিংক ঠিক করা হয়েছে:
  - `docs/ai-foundry/ai-model-deployment.md`: microsoft-foundry-integration.md-এর পাথ ঠিক করা হয়েছে
  - `docs/troubleshooting/ai-troubleshooting.md`: ai-model-deployment.md এবং production-ai-practices.md-এর পাথ সংশোধন করা হয়েছে
  - `docs/getting-started/first-project.md`: অস্তিত্বহীন cicd-integration.md-এর বদলে deployment-guide.md ব্যবহার করা হয়েছে
  - `examples/retail-scenario.md`: FAQ এবং সমস্যা সমাধান নির্দেশিকার পাথ ঠিক করা হয়েছে
  - `examples/container-app/microservices/README.md`: কোর্সের হোম এবং ডিপ্লয়মেন্ট নির্দেশিকার পাথ সংশোধন করা হয়েছে
  - `resources/faq.md` এবং `resources/glossary.md`: AI অধ্যায়ের রেফারেন্স হালনাগাদ করা হয়েছে
  - `course-outline.md`: প্রশিক্ষক নির্দেশিকা এবং AI ওয়ার্কশপ ল্যাবের রেফারেন্স ঠিক করা হয়েছে

- **📅 ওয়ার্কশপের স্ট্যাটাস ব্যানার**: "নির্মাণাধীন" থেকে ২০২৬ সালের ফেব্রুয়ারির তারিখসহ সক্রিয় ওয়ার্কশপের স্ট্যাটাসে হালনাগাদ করা হয়েছে

- **🔗 ওয়ার্কশপ নেভিগেশন**: ওয়ার্কশপ README.md-তে অস্তিত্বহীন lab-1-azd-basics ফোল্ডারের দিকে নির্দেশ করা ভাঙা নেভিগেশন লিংক ঠিক করা হয়েছে

#### পরিবর্তিত
- **ওয়ার্কশপ উপস্থাপনা**: "নির্মাণাধীন" সতর্কবার্তা সরানো হয়েছে; ওয়ার্কশপটি এখন সম্পূর্ণ এবং ব্যবহারের জন্য প্রস্তুত
- **নেভিগেশনের সামঞ্জস্য**: সব ওয়ার্কশপ মডিউলে উপযুক্ত আন্তঃমডিউল নেভিগেশন নিশ্চিত করা হয়েছে
- **শেখার পথের রেফারেন্স**: সঠিক microsoft-foundry পাথ ব্যবহার করার জন্য অধ্যায়ের পারস্পরিক রেফারেন্স হালনাগাদ করা হয়েছে

#### যাচাইকৃত
- ✅ সব ইংরেজি মার্কডাউন ফাইলে বৈধ অভ্যন্তরীণ লিংক রয়েছে
- ✅ ০-৭ নম্বর ওয়ার্কশপ মডিউলে শেখার লক্ষ্যসহ সব বিষয় সম্পূর্ণ
- ✅ অধ্যায় ও মডিউলগুলোর মধ্যে নেভিগেশন সঠিকভাবে কাজ করে
- ✅ Microsoft AZD ব্যবহারকারী AI ডেভেলপারদের জন্য বিষয়বস্তু উপযোগী
- ✅ পুরো নথিতে শিক্ষানবিশদের উপযোগী ভাষা ও কাঠামো বজায় রাখা হয়েছে
- ✅ CONTRIBUTING.md কমিউনিটির অবদানকারীদের জন্য স্পষ্ট নির্দেশনা দেয়

#### কারিগরি বাস্তবায়ন
- **লিংক যাচাইকরণ**: স্বয়ংক্রিয় PowerShell স্ক্রিপ্টে সব .md অভ্যন্তরীণ লিংক যাচাই করা হয়েছে
- **বিষয়বস্তু নিরীক্ষা**: ওয়ার্কশপের সম্পূর্ণতা এবং শিক্ষানবিশদের উপযোগিতা ম্যানুয়ালি পর্যালোচনা করা হয়েছে
- **নেভিগেশন ব্যবস্থা**: অধ্যায় ও মডিউলের জন্য সামঞ্জস্যপূর্ণ নেভিগেশন প্যাটার্ন প্রয়োগ করা হয়েছে

#### নোট
- **পরিধি**: পরিবর্তনগুলো শুধু ইংরেজি ডকুমেন্টেশনে প্রয়োগ করা হয়েছে
- **অনুবাদ**: এই সংস্করণে অনুবাদ ফোল্ডারগুলো হালনাগাদ করা হয়নি (স্বয়ংক্রিয় অনুবাদ পরে সেগুলো সিঙ্ক করবে)
- **ওয়ার্কশপের সময়কাল**: সম্পূর্ণ ওয়ার্কশপে এখন ৩-৪ ঘণ্টার হাতে-কলমে শেখার সুযোগ রয়েছে

---

### [v3.8.0] - 2025-11-19

#### উন্নত ডকুমেন্টেশন: মনিটরিং, নিরাপত্তা এবং মাল্টি-এজেন্ট প্যাটার্ন
**এই সংস্করণে প্রোডাকশন ডিপ্লয়মেন্টের জন্য Application Insights ইন্টিগ্রেশন, প্রমাণীকরণ প্যাটার্ন এবং মাল্টি-এজেন্ট সমন্বয় নিয়ে A-গ্রেডের বিস্তারিত পাঠ যোগ করা হয়েছে।**

#### যোগ করা হয়েছে
- **📊 Application Insights ইন্টিগ্রেশন পাঠ**: `docs/pre-deployment/application-insights.md`-এ:
  - স্বয়ংক্রিয় প্রভিশনিংসহ AZD-কেন্দ্রিক ডিপ্লয়মেন্ট
  - Application Insights + Log Analytics-এর সম্পূর্ণ Bicep টেমপ্লেট
  - কাস্টম টেলিমেট্রিসহ কার্যকর Python অ্যাপ্লিকেশন (১,২০০টিরও বেশি লাইন)
  - AI/LLM মনিটরিং প্যাটার্ন (Microsoft Foundry Models-এর টোকেন/খরচ ট্র্যাকিং)
  - ৬টি Mermaid ডায়াগ্রাম (আর্কিটেকচার, ডিস্ট্রিবিউটেড ট্রেসিং, টেলিমেট্রি প্রবাহ)
  - ৩টি হাতে-কলমে অনুশীলন (অ্যালার্ট, ড্যাশবোর্ড, AI মনিটরিং)
  - Kusto কোয়েরির উদাহরণ এবং খরচ অপ্টিমাইজেশনের কৌশল
  - লাইভ মেট্রিক স্ট্রিমিং এবং রিয়েল-টাইম ডিবাগিং
  - প্রোডাকশন-প্রস্তুত প্যাটার্নসহ ৪০-৫০ মিনিটের শেখার সময়

- **🔐 প্রমাণীকরণ ও নিরাপত্তা প্যাটার্ন পাঠ**: `docs/getting-started/authsecurity.md`-এ:
  - ৩টি প্রমাণীকরণ প্যাটার্ন (কানেকশন স্ট্রিং, Key Vault, ম্যানেজড আইডেন্টিটি)
  - নিরাপদ ডিপ্লয়মেন্টের জন্য সম্পূর্ণ Bicep ইনফ্রাস্ট্রাকচার টেমপ্লেট
  - Azure SDK ইন্টিগ্রেশনসহ Node.js অ্যাপ্লিকেশন কোড
  - ৩টি সম্পূর্ণ অনুশীলন (ম্যানেজড আইডেন্টিটি সক্রিয় করা, ব্যবহারকারী-নির্ধারিত আইডেন্টিটি, Key Vault রোটেশন)
  - নিরাপত্তার সর্বোত্তম চর্চা এবং RBAC কনফিগারেশন
  - সমস্যা সমাধানের নির্দেশিকা এবং খরচ বিশ্লেষণ
  - প্রোডাকশন-প্রস্তুত, পাসওয়ার্ডবিহীন প্রমাণীকরণ প্যাটার্ন

- **🤖 মাল্টি-এজেন্ট সমন্বয় প্যাটার্ন পাঠ**: `docs/pre-deployment/coordination-patterns.md`-এ:
  - ৫টি সমন্বয় প্যাটার্ন (ক্রমিক, সমান্তরাল, শ্রেণিবদ্ধ, ইভেন্ট-চালিত, ঐকমত্য)
  - অর্কেস্ট্রেটর সার্ভিসের সম্পূর্ণ বাস্তবায়ন (Python/Flask, ১,৫০০টিরও বেশি লাইন)
  - ৩টি বিশেষায়িত এজেন্টের বাস্তবায়ন (গবেষক, লেখক, সম্পাদক)
  - বার্তা সারিবদ্ধ করার জন্য Service Bus ইন্টিগ্রেশন
  - ডিস্ট্রিবিউটেড সিস্টেমের জন্য Cosmos DB স্টেট ম্যানেজমেন্ট
  - এজেন্টদের পারস্পরিক ক্রিয়া দেখানো ৬টি Mermaid ডায়াগ্রাম
  - ৩টি উন্নত অনুশীলন (টাইমআউট পরিচালনা, রিট্রাই লজিক, সার্কিট ব্রেকার)
  - অপ্টিমাইজেশনের কৌশলসহ খরচের বিশ্লেষণ (মাসে $240-565)
  - মনিটরিংয়ের জন্য Application Insights ইন্টিগ্রেশন

#### উন্নত করা হয়েছে
- **ডিপ্লয়মেন্ট-পূর্ব অধ্যায়**: এখন এতে বিস্তারিত মনিটরিং ও সমন্বয় প্যাটার্ন রয়েছে
- **শুরু করার অধ্যায়**: পেশাদার প্রমাণীকরণ প্যাটার্ন দিয়ে উন্নত করা হয়েছে
- **প্রোডাকশন প্রস্তুতি**: নিরাপত্তা থেকে অবজার্ভেবিলিটি পর্যন্ত সম্পূর্ণ আলোচনা
- **কোর্সের রূপরেখা**: ৩ ও ৬ নম্বর অধ্যায়ের নতুন পাঠগুলোর রেফারেন্স দিয়ে হালনাগাদ করা হয়েছে

#### পরিবর্তিত
- **শেখার অগ্রগতি**: পুরো কোর্সে নিরাপত্তা ও মনিটরিংয়ের আরও ভালো সমন্বয়
- **ডকুমেন্টেশনের মান**: নতুন পাঠগুলোতে সামঞ্জস্যপূর্ণ A-গ্রেডের মান (৯৫-৯৭%)
- **প্রোডাকশন প্যাটার্ন**: এন্টারপ্রাইজ ডিপ্লয়মেন্টের জন্য শুরু থেকে শেষ পর্যন্ত সম্পূর্ণ আলোচনা

#### উন্নত করা হয়েছে
- **ডেভেলপার অভিজ্ঞতা**: ডেভেলপমেন্ট থেকে প্রোডাকশন মনিটরিং পর্যন্ত স্পষ্ট পথ
- **নিরাপত্তার মানদণ্ড**: প্রমাণীকরণ এবং সিক্রেট ব্যবস্থাপনার জন্য পেশাদার প্যাটার্ন
- **অবজার্ভেবিলিটি**: AZD-এর সঙ্গে Application Insights-এর সম্পূর্ণ ইন্টিগ্রেশন
- **AI ওয়ার্কলোড**: Microsoft Foundry Models এবং মাল্টি-এজেন্ট সিস্টেমের জন্য বিশেষায়িত মনিটরিং

#### যাচাইকৃত
- ✅ সব পাঠে সম্পূর্ণ কার্যকর কোড রয়েছে (শুধু স্নিপেট নয়)
- ✅ দৃশ্যভিত্তিক শেখার জন্য Mermaid ডায়াগ্রাম (৩টি পাঠে মোট ১৯টি)
- ✅ যাচাইকরণের ধাপসহ হাতে-কলমে অনুশীলন (মোট ৯টি)
- ✅ `azd up`-এর মাধ্যমে ডিপ্লয় করা যায় এমন প্রোডাকশন-প্রস্তুত Bicep টেমপ্লেট
- ✅ খরচ বিশ্লেষণ ও অপ্টিমাইজেশনের কৌশল
- ✅ সমস্যা সমাধানের নির্দেশিকা এবং সর্বোত্তম চর্চা
- ✅ যাচাইকরণ কমান্ডসহ জ্ঞান যাচাইয়ের ধাপ

#### ডকুমেন্টেশনের গ্রেডিংয়ের ফলাফল
- **docs/pre-deployment/application-insights.md**: - বিস্তারিত মনিটরিং নির্দেশিকা
- **docs/getting-started/authsecurity.md**: - পেশাদার নিরাপত্তা প্যাটার্ন
- **docs/pre-deployment/coordination-patterns.md**: - উন্নত মাল্টি-এজেন্ট আর্কিটেকচার
- **সামগ্রিক নতুন বিষয়বস্তু**: - সামঞ্জস্যপূর্ণ উচ্চমানের মানদণ্ড

#### কারিগরি বাস্তবায়ন
- **Application Insights**: Log Analytics + কাস্টম টেলিমেট্রি + ডিস্ট্রিবিউটেড ট্রেসিং
- **প্রমাণীকরণ**: ম্যানেজড আইডেন্টিটি + Key Vault + RBAC প্যাটার্ন
- **মাল্টি-এজেন্ট**: Service Bus + Cosmos DB + Container Apps + অর্কেস্ট্রেশন
- **মনিটরিং**: লাইভ মেট্রিক + Kusto কোয়েরি + অ্যালার্ট + ড্যাশবোর্ড
- **খরচ ব্যবস্থাপনা**: স্যাম্পলিং কৌশল, রিটেনশন নীতি, বাজেট নিয়ন্ত্রণ

### [v3.7.0] - 2025-11-19

#### ডকুমেন্টেশনের মান উন্নয়ন এবং Microsoft Foundry Models-এর নতুন উদাহরণ
**এই সংস্করণে রিপোজিটরিজুড়ে ডকুমেন্টেশনের মান উন্নত করা হয়েছে এবং gpt-4.1 চ্যাট ইন্টারফেসসহ Microsoft Foundry Models ডিপ্লয়মেন্টের একটি সম্পূর্ণ উদাহরণ যোগ করা হয়েছে।**

#### যোগ করা হয়েছে
- **🤖 Microsoft Foundry Models চ্যাটের উদাহরণ**: `examples/azure-openai-chat/`-এ কার্যকর বাস্তবায়নসহ gpt-4.1-এর সম্পূর্ণ ডিপ্লয়মেন্ট:
  - Microsoft Foundry Models-এর সম্পূর্ণ ইনফ্রাস্ট্রাকচার (gpt-4.1 মডেল ডিপ্লয়মেন্ট)
  - কথোপকথনের ইতিহাসসহ Python কমান্ড-লাইন চ্যাট ইন্টারফেস
  - API কী নিরাপদে সংরক্ষণের জন্য Key Vault ইন্টিগ্রেশন
  - টোকেন ব্যবহার ট্র্যাকিং এবং খরচের আনুমানিক হিসাব
  - রেট লিমিটিং এবং ত্রুটি ব্যবস্থাপনা
  - ৩৫-৪৫ মিনিটের ডিপ্লয়মেন্ট নির্দেশিকাসহ বিস্তারিত README
  - প্রোডাকশন-প্রস্তুত ১১টি ফাইল (Bicep টেমপ্লেট, Python অ্যাপ, কনফিগারেশন)
- **📚 ডকুমেন্টেশনের অনুশীলন**: কনফিগারেশন নির্দেশিকায় হাতে-কলমে অনুশীলন যোগ করা হয়েছে:
  - অনুশীলন ১: একাধিক পরিবেশের কনফিগারেশন (১৫ মিনিট)
  - অনুশীলন ২: সিক্রেট ব্যবস্থাপনার অনুশীলন (১০ মিনিট)
  - সাফল্যের স্পষ্ট মানদণ্ড এবং যাচাইকরণের ধাপ
- **✅ ডিপ্লয়মেন্ট যাচাইকরণ**: ডিপ্লয়মেন্ট নির্দেশিকায় যাচাইকরণ বিভাগ যোগ করা হয়েছে:
  - হেলথ চেকের পদ্ধতি
  - সাফল্যের মানদণ্ডের চেকলিস্ট
  - সব ডিপ্লয়মেন্ট কমান্ডের প্রত্যাশিত আউটপুট
  - সমস্যা সমাধানের দ্রুত নির্দেশিকা

#### উন্নত করা হয়েছে
- **examples/README.md**: A-গ্রেডের মানে (৯৩%) উন্নীত করা হয়েছে:
  - প্রাসঙ্গিক সব বিভাগে azure-openai-chat যোগ করা হয়েছে
  - স্থানীয় উদাহরণের সংখ্যা ৩ থেকে ৪ করা হয়েছে
  - AI অ্যাপ্লিকেশনের উদাহরণ টেবিলে যোগ করা হয়েছে
  - মধ্যবর্তী পর্যায়ের ব্যবহারকারীদের জন্য দ্রুত শুরু বিভাগে অন্তর্ভুক্ত করা হয়েছে
  - Microsoft Foundry টেমপ্লেট বিভাগে যোগ করা হয়েছে
  - তুলনা ম্যাট্রিক্স এবং প্রযুক্তি খোঁজার বিভাগ হালনাগাদ করা হয়েছে
- **ডকুমেন্টেশনের মান**: ডকস ফোল্ডারজুড়ে B+ (87%) → A- (92%) উন্নত হয়েছে:
  - গুরুত্বপূর্ণ কমান্ড উদাহরণে প্রত্যাশিত আউটপুট যোগ করা হয়েছে
  - কনফিগারেশন পরিবর্তনের জন্য যাচাইকরণ ধাপ অন্তর্ভুক্ত করা হয়েছে
  - ব্যবহারিক অনুশীলনের মাধ্যমে হাতে-কলমে শেখার অভিজ্ঞতা উন্নত করা হয়েছে

#### পরিবর্তিত
- **শেখার অগ্রগতি**: মধ্যবর্তী স্তরের শিক্ষার্থীদের জন্য AI উদাহরণগুলোর আরও ভালো সমন্বয়
- **ডকুমেন্টেশনের কাঠামো**: স্পষ্ট ফলাফলসহ আরও কার্যকর অনুশীলন
- **যাচাইকরণ প্রক্রিয়া**: গুরুত্বপূর্ণ ওয়ার্কফ্লোতে স্পষ্ট সাফল্যের মানদণ্ড যোগ করা হয়েছে

#### উন্নত
- **ডেভেলপার অভিজ্ঞতা**: Microsoft Foundry Models স্থাপনে এখন 35-45 মিনিট লাগে (জটিল বিকল্পগুলোর জন্য 60-90 মিনিটের তুলনায়)
- **ব্যয়ের স্বচ্ছতা**: Microsoft Foundry Models উদাহরণের জন্য স্পষ্ট ব্যয়ের হিসাব ($50-200/মাস)
- **শেখার পথ**: AI ডেভেলপারদের জন্য azure-openai-chat-এ স্পষ্ট সূচনাবিন্দু রয়েছে
- **ডকুমেন্টেশন মানদণ্ড**: প্রত্যাশিত আউটপুট ও যাচাইকরণ ধাপগুলোতে সামঞ্জস্য

#### যাচাইকৃত
- ✅ Microsoft Foundry Models উদাহরণটি `azd up` দিয়ে সম্পূর্ণ কার্যকর
- ✅ বাস্তবায়নের সব 11টি ফাইলের সিনট্যাক্স সঠিক
- ✅ README-এর নির্দেশাবলি প্রকৃত স্থাপনের অভিজ্ঞতার সঙ্গে মেলে
- ✅ 8টিরও বেশি স্থানে ডকুমেন্টেশনের লিংক হালনাগাদ করা হয়েছে
- ✅ উদাহরণ সূচিতে সঠিকভাবে 4টি স্থানীয় উদাহরণ দেখানো হয়েছে
- ✅ টেবিলে কোনো পুনরাবৃত্ত বাহ্যিক লিংক নেই
- ✅ নেভিগেশনের সব রেফারেন্স সঠিক

#### কারিগরি বাস্তবায়ন
- **Microsoft Foundry Models আর্কিটেকচার**: gpt-4.1 + Key Vault + Container Apps প্যাটার্ন
- **নিরাপত্তা**: Managed Identity ব্যবহারের জন্য প্রস্তুত, গোপন তথ্য Key Vault-এ
- **মনিটরিং**: Application Insights-এর সঙ্গে সমন্বয়
- **ব্যয় ব্যবস্থাপনা**: টোকেন ট্র্যাকিং ও ব্যবহার অপ্টিমাইজেশন
- **স্থাপন**: সম্পূর্ণ সেটআপের জন্য একটি `azd up` কমান্ড

### [v3.6.0] - 2025-11-19

#### বড় হালনাগাদ: কনটেইনার অ্যাপ স্থাপনের উদাহরণ
**এই সংস্করণে Azure Developer CLI (AZD) ব্যবহার করে কনটেইনার অ্যাপ্লিকেশন স্থাপনের বিস্তৃত, উৎপাদন-প্রস্তুত উদাহরণ আনা হয়েছে, যার সঙ্গে রয়েছে পূর্ণাঙ্গ ডকুমেন্টেশন এবং শেখার পথের সঙ্গে সমন্বয়।**

#### যোগ করা হয়েছে
- **🚀 কনটেইনার অ্যাপের উদাহরণ**: `examples/container-app/`-এ নতুন স্থানীয় উদাহরণ:
  - [মূল নির্দেশিকা](examples/container-app/README.md): কনটেইনারভিত্তিক স্থাপন, দ্রুত শুরু, উৎপাদন এবং উন্নত প্যাটার্নের সম্পূর্ণ পর্যালোচনা
  - [সাধারণ Flask API](../../examples/container-app/simple-flask-api): স্কেল-টু-জিরো, হেলথ প্রোব, মনিটরিং এবং সমস্যা সমাধানসহ নতুনদের উপযোগী REST API
  - [মাইক্রোসার্ভিস আর্কিটেকচার](../../examples/container-app/microservices): উৎপাদন-প্রস্তুত বহু-সার্ভিস স্থাপন (API Gateway, Product, Order, User, Notification), অ্যাসিঙ্ক মেসেজিং, Service Bus, Cosmos DB, Azure SQL, ডিস্ট্রিবিউটেড ট্রেসিং, ব্লু-গ্রিন/ক্যানারি স্থাপন
- **সর্বোত্তম অনুশীলন**: কনটেইনারভিত্তিক ওয়ার্কলোডের জন্য নিরাপত্তা, মনিটরিং, ব্যয় অপ্টিমাইজেশন এবং CI/CD নির্দেশিকা
- **কোড নমুনা**: সম্পূর্ণ `azure.yaml`, Bicep টেমপ্লেট এবং একাধিক ভাষায় সার্ভিস বাস্তবায়ন (Python, Node.js, C#, Go)
- **পরীক্ষা ও সমস্যা সমাধান**: শুরু থেকে শেষ পর্যন্ত পরীক্ষার পরিস্থিতি, মনিটরিং কমান্ড, সমস্যা সমাধানের নির্দেশিকা

#### পরিবর্তিত
- **README.md**: "স্থানীয় উদাহরণ - কনটেইনার অ্যাপ্লিকেশন" অংশে নতুন কনটেইনার অ্যাপের উদাহরণ দেখানো ও লিংক করার জন্য হালনাগাদ করা হয়েছে
- **examples/README.md**: কনটেইনার অ্যাপের উদাহরণগুলোকে গুরুত্ব দিতে, তুলনা ম্যাট্রিক্সে এন্ট্রি যোগ করতে এবং প্রযুক্তি/আর্কিটেকচারের রেফারেন্স হালনাগাদ করতে পরিবর্তন করা হয়েছে
- **কোর্সের রূপরেখা ও অধ্যয়ন নির্দেশিকা**: প্রাসঙ্গিক অধ্যায়ে নতুন কনটেইনার অ্যাপের উদাহরণ ও স্থাপনের প্যাটার্ন উল্লেখ করার জন্য হালনাগাদ করা হয়েছে

#### যাচাইকৃত
- ✅ সব নতুন উদাহরণ `azd up` দিয়ে স্থাপনযোগ্য এবং সর্বোত্তম অনুশীলন অনুসরণ করে
- ✅ ডকুমেন্টেশনের আন্তঃলিংক ও নেভিগেশন হালনাগাদ করা হয়েছে
- ✅ উদাহরণগুলোতে নতুনদের থেকে উন্নত স্তর পর্যন্ত বিভিন্ন পরিস্থিতি রয়েছে, যার মধ্যে উৎপাদন পর্যায়ের মাইক্রোসার্ভিসও অন্তর্ভুক্ত

#### নোট
- **পরিধি**: শুধু ইংরেজি ডকুমেন্টেশন ও উদাহরণ
- **পরবর্তী পদক্ষেপ**: ভবিষ্যৎ রিলিজে আরও উন্নত কনটেইনার প্যাটার্ন এবং CI/CD অটোমেশন যুক্ত করা

### [v3.5.0] - 2025-11-19

#### পণ্যের নতুন নাম: Microsoft Foundry
**এই সংস্করণে Microsoft-এর আনুষ্ঠানিক পুনঃব্র্যান্ডিং প্রতিফলিত করতে, ইংরেজি ডকুমেন্টেশনজুড়ে পণ্যের নাম "Microsoft Foundry" থেকে "Microsoft Foundry"-এ পরিবর্তন করা হয়েছে।**

#### পরিবর্তিত
- **🔄 পণ্যের নাম হালনাগাদ**: "Microsoft Foundry" থেকে "Microsoft Foundry"-এ সম্পূর্ণ পুনঃব্র্যান্ডিং
  - `docs/` ফোল্ডারের ইংরেজি ডকুমেন্টেশনজুড়ে সব উল্লেখ হালনাগাদ করা হয়েছে
  - ফোল্ডারের নাম পরিবর্তন: `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - ফাইলের নাম পরিবর্তন: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - মোট: 7টি ডকুমেন্টেশন ফাইলে 23টি বিষয়বস্তুর উল্লেখ হালনাগাদ করা হয়েছে

- **📁 ফোল্ডার কাঠামোর পরিবর্তন**:
  - `docs/ai-foundry/`-এর নাম পরিবর্তন করে `docs/microsoft-foundry/` রাখা হয়েছে
  - নতুন ফোল্ডার কাঠামোর সঙ্গে সামঞ্জস্য রেখে সব আন্তঃরেফারেন্স হালনাগাদ করা হয়েছে
  - সব ডকুমেন্টেশনের নেভিগেশন লিংক যাচাই করা হয়েছে

- **📄 ফাইলের নাম পরিবর্তন**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - নতুন ফাইলের নাম উল্লেখ করতে সব অভ্যন্তরীণ লিংক হালনাগাদ করা হয়েছে

#### হালনাগাদ করা ফাইল
- **অধ্যায়ের ডকুমেন্টেশন** (7টি ফাইল):
  - `docs/microsoft-foundry/ai-model-deployment.md` - নেভিগেশন লিংকে 3টি হালনাগাদ
  - `docs/microsoft-foundry/ai-workshop-lab.md` - পণ্যের নামের 4টি উল্লেখ হালনাগাদ
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - আগে থেকেই Microsoft Foundry ব্যবহার করছে (পূর্ববর্তী হালনাগাদ থেকে)
  - `docs/microsoft-foundry/production-ai-practices.md` - 3টি উল্লেখ হালনাগাদ (পর্যালোচনা, কমিউনিটির মতামত, ডকুমেন্টেশন)
  - `docs/getting-started/azd-basics.md` - আন্তঃরেফারেন্স লিংকে 4টি হালনাগাদ
  - `docs/getting-started/first-project.md` - অধ্যায়ের নেভিগেশন লিংকে 2টি হালনাগাদ
  - `docs/getting-started/installation.md` - পরবর্তী অধ্যায়ের লিংকে 2টি হালনাগাদ
  - `docs/troubleshooting/ai-troubleshooting.md` - 3টি উল্লেখ হালনাগাদ (নেভিগেশন, Discord কমিউনিটি)
  - `docs/troubleshooting/common-issues.md` - নেভিগেশন লিংকে 1টি হালনাগাদ
  - `docs/troubleshooting/debugging.md` - নেভিগেশন লিংকে 1টি হালনাগাদ

- **কোর্স কাঠামোর ফাইল** (2টি ফাইল):
  - `README.md` - 17টি উল্লেখ হালনাগাদ (কোর্সের পর্যালোচনা, অধ্যায়ের শিরোনাম, টেমপ্লেট বিভাগ, কমিউনিটির অন্তর্দৃষ্টি)
  - `course-outline.md` - 14টি উল্লেখ হালনাগাদ (পর্যালোচনা, শেখার লক্ষ্য, অধ্যায়ের রিসোর্স)

#### যাচাইকৃত
- ✅ ইংরেজি ডকুমেন্টে "ai-foundry" ফোল্ডার পাথের কোনো উল্লেখ অবশিষ্ট নেই
- ✅ ইংরেজি ডকুমেন্টে "Microsoft Foundry" পণ্যের নামের কোনো উল্লেখ অবশিষ্ট নেই
- ✅ নতুন ফোল্ডার কাঠামোয় নেভিগেশনের সব লিংক কার্যকর
- ✅ ফাইল ও ফোল্ডারের নাম সফলভাবে পরিবর্তন করা হয়েছে
- ✅ অধ্যায়গুলোর মধ্যকার আন্তঃরেফারেন্স যাচাই করা হয়েছে

#### নোট
- **পরিধি**: পরিবর্তন শুধু `docs/` ফোল্ডারের ইংরেজি ডকুমেন্টেশনে প্রয়োগ করা হয়েছে
- **অনুবাদ**: এই সংস্করণে অনুবাদের ফোল্ডারগুলো (`translations/`) হালনাগাদ করা হয়নি
- **কর্মশালা**: এই সংস্করণে কর্মশালার উপকরণ (`workshop/`) হালনাগাদ করা হয়নি
- **উদাহরণ**: উদাহরণ ফাইলগুলোতে এখনও পুরোনো নামকরণের উল্লেখ থাকতে পারে (ভবিষ্যৎ হালনাগাদে ঠিক করা হবে)
- **বাহ্যিক লিংক**: বাহ্যিক URL ও GitHub রিপোজিটরির রেফারেন্স অপরিবর্তিত রয়েছে

#### অবদানকারীদের জন্য স্থানান্তর নির্দেশিকা
আপনার স্থানীয় ব্রাঞ্চ বা ডকুমেন্টেশনে পুরোনো কাঠামোর উল্লেখ থাকলে:
1. ফোল্ডারের রেফারেন্স হালনাগাদ করুন: `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. ফাইলের রেফারেন্স হালনাগাদ করুন: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. পণ্যের নাম প্রতিস্থাপন করুন: "Microsoft Foundry" → "Microsoft Foundry"
4. সব অভ্যন্তরীণ ডকুমেন্টেশন লিংক এখনও কাজ করছে কি না যাচাই করুন

---

### [v3.4.0] - 2025-10-24

#### অবকাঠামো প্রিভিউ ও যাচাইকরণের উন্নতি
**এই সংস্করণে Azure Developer CLI-এর নতুন প্রিভিউ বৈশিষ্ট্যের জন্য বিস্তৃত সমর্থন আনা হয়েছে এবং কর্মশালার ব্যবহারকারীর অভিজ্ঞতা উন্নত করা হয়েছে।**

#### যোগ করা হয়েছে
- **🧪 azd provision --preview বৈশিষ্ট্যের ডকুমেন্টেশন**: নতুন অবকাঠামো প্রিভিউ সক্ষমতার বিস্তৃত বিবরণ
  - চিট শিটে কমান্ডের রেফারেন্স ও ব্যবহারের উদাহরণ
  - ব্যবহারক্ষেত্র ও সুবিধাসহ প্রভিশনিং নির্দেশিকায় বিস্তারিত সমন্বয়
  - আরও নিরাপদ স্থাপন যাচাইকরণের জন্য প্রি-ফ্লাইট চেকের সমন্বয়
  - নিরাপত্তাকে অগ্রাধিকার দেওয়া স্থাপন অনুশীলনসহ শুরু করার নির্দেশিকা হালনাগাদ
- **🚧 কর্মশালার অবস্থা ব্যানার**: কর্মশালার উন্নয়ন-অবস্থা জানানো পেশাদার HTML ব্যানার
  - স্পষ্টভাবে ব্যবহারকারীকে জানাতে নির্মাণ-সংক্রান্ত চিহ্নসহ গ্রেডিয়েন্ট নকশা
  - স্বচ্ছতার জন্য সর্বশেষ হালনাগাদের সময়
  - সব ধরনের ডিভাইসের জন্য মোবাইল-উপযোগী নকশা

#### উন্নত করা হয়েছে
- **অবকাঠামোর নিরাপত্তা**: স্থাপনের ডকুমেন্টেশনজুড়ে প্রিভিউ কার্যকারিতা সমন্বিত
- **স্থাপনের পূর্ববর্তী যাচাইকরণ**: স্বয়ংক্রিয় স্ক্রিপ্টে এখন অবকাঠামো প্রিভিউ পরীক্ষা অন্তর্ভুক্ত
- **ডেভেলপার ওয়ার্কফ্লো**: সর্বোত্তম অনুশীলন হিসেবে প্রিভিউ অন্তর্ভুক্ত করতে কমান্ডের ক্রম হালনাগাদ
- **কর্মশালার অভিজ্ঞতা**: বিষয়বস্তুর উন্নয়ন-অবস্থা সম্পর্কে ব্যবহারকারীদের জন্য স্পষ্ট প্রত্যাশা নির্ধারণ

#### পরিবর্তিত
- **স্থাপনের সর্বোত্তম অনুশীলন**: প্রিভিউ-প্রথম ওয়ার্কফ্লো এখন প্রস্তাবিত পদ্ধতি
- **ডকুমেন্টেশনের ধারা**: শেখার প্রক্রিয়ায় অবকাঠামো যাচাইকরণ আরও আগে সরিয়ে আনা হয়েছে
- **কর্মশালার উপস্থাপনা**: স্পষ্ট উন্নয়ন সময়রেখাসহ পেশাদার অবস্থা-সংক্রান্ত বার্তা

#### উন্নত
- **নিরাপত্তা-প্রথম পদ্ধতি**: স্থাপনের আগে এখন অবকাঠামোর পরিবর্তন যাচাই করা যায়
- **দলগত সহযোগিতা**: পর্যালোচনা ও অনুমোদনের জন্য প্রিভিউয়ের ফলাফল ভাগ করা যায়
- **ব্যয় সম্পর্কে সচেতনতা**: প্রভিশনিংয়ের আগে রিসোর্সের ব্যয় সম্পর্কে আরও ভালো ধারণা
- **ঝুঁকি প্রশমন**: আগাম যাচাইয়ের মাধ্যমে স্থাপনের ব্যর্থতা কমানো হয়েছে

#### কারিগরি বাস্তবায়ন
- **একাধিক নথিতে সমন্বয়**: 4টি গুরুত্বপূর্ণ ফাইলে প্রিভিউ বৈশিষ্ট্যের ডকুমেন্টেশন
- **কমান্ডের প্যাটার্ন**: পুরো ডকুমেন্টেশনে সামঞ্জস্যপূর্ণ সিনট্যাক্স ও উদাহরণ
- **সর্বোত্তম অনুশীলনের সমন্বয়**: যাচাইকরণ ওয়ার্কফ্লো এবং স্ক্রিপ্টে প্রিভিউ অন্তর্ভুক্ত
- **দৃশ্যমান নির্দেশক**: সহজে খুঁজে পাওয়ার জন্য নতুন বৈশিষ্ট্যের স্পষ্ট চিহ্ন

#### কর্মশালার অবকাঠামো
- **অবস্থা সম্পর্কে বার্তা**: গ্রেডিয়েন্ট স্টাইলসহ পেশাদার HTML ব্যানার
- **ব্যবহারকারীর অভিজ্ঞতা**: উন্নয়নের অবস্থা স্পষ্ট থাকায় বিভ্রান্তি এড়ানো যায়
- **পেশাদার উপস্থাপনা**: প্রত্যাশা নির্ধারণের পাশাপাশি রিপোজিটরির বিশ্বাসযোগ্যতা বজায় রাখে
- **সময়রেখার স্বচ্ছতা**: দায়বদ্ধতার জন্য 2025 সালের অক্টোবরের সর্বশেষ হালনাগাদের সময়

### [v3.3.0] - 2025-09-24

#### উন্নত কর্মশালার উপকরণ ও ইন্টারঅ্যাকটিভ শেখার অভিজ্ঞতা
**এই সংস্করণে ব্রাউজারভিত্তিক ইন্টারঅ্যাকটিভ নির্দেশিকা এবং সুশৃঙ্খল শেখার পথসহ বিস্তৃত কর্মশালার উপকরণ আনা হয়েছে।**

#### যোগ করা হয়েছে
- **🎥 ইন্টারঅ্যাকটিভ কর্মশালা নির্দেশিকা**: MkDocs প্রিভিউ সুবিধাসহ ব্রাউজারভিত্তিক কর্মশালার অভিজ্ঞতা
- **📝 সুশৃঙ্খল কর্মশালার নির্দেশাবলি**: খোঁজ থেকে কাস্টমাইজেশন পর্যন্ত 7 ধাপের নির্দেশিত শেখার পথ
  - 0-পরিচিতি: কর্মশালার পর্যালোচনা ও সেটআপ
  - 1-AI-টেমপ্লেট-নির্বাচন: টেমপ্লেট খোঁজা ও নির্বাচন প্রক্রিয়া
  - 2-AI-টেমপ্লেট-যাচাই: স্থাপন ও যাচাইকরণ পদ্ধতি
  - 3-AI-টেমপ্লেট-বিশ্লেষণ: টেমপ্লেটের আর্কিটেকচার বোঝা
  - 4-AI-টেমপ্লেট-কনফিগার: কনফিগারেশন ও কাস্টমাইজেশন
  - 5-AI-টেমপ্লেট-কাস্টমাইজ: উন্নত পরিবর্তন ও পুনরাবৃত্তি
  - 6-অবকাঠামো-অপসারণ: পরিষ্কার করা ও রিসোর্স ব্যবস্থাপনা
  - 7-সমাপ্তি: সারসংক্ষেপ ও পরবর্তী পদক্ষেপ
- **🛠️ কর্মশালার টুলিং**: উন্নত শেখার অভিজ্ঞতার জন্য Material থিমসহ MkDocs কনফিগারেশন
- **🎯 হাতে-কলমে শেখার পথ**: 3 ধাপের পদ্ধতি (খোঁজ → স্থাপন → কাস্টমাইজেশন)
- **📱 GitHub Codespaces-এর সঙ্গে সমন্বয়**: নির্বিঘ্ন উন্নয়ন পরিবেশ সেটআপ

#### উন্নত করা হয়েছে
- **AI কর্মশালা ল্যাব**: 2-3 ঘণ্টার বিস্তৃত, সুশৃঙ্খল শেখার অভিজ্ঞতাসহ সম্প্রসারিত
- **কর্মশালার ডকুমেন্টেশন**: নেভিগেশন ও দৃশ্য সহায়কসহ পেশাদার উপস্থাপনা
- **শেখার অগ্রগতি**: টেমপ্লেট নির্বাচন থেকে উৎপাদন পর্যায়ে স্থাপন পর্যন্ত স্পষ্ট ধাপে ধাপে নির্দেশনা
- **ডেভেলপার অভিজ্ঞতা**: উন্নয়নের ওয়ার্কফ্লো সহজ করার জন্য সমন্বিত টুলিং

#### উন্নত
- **অ্যাক্সেসিবিলিটি**: অনুসন্ধান, কপি করার সুবিধা ও থিম পরিবর্তনসহ ব্রাউজারভিত্তিক ইন্টারফেস
- **নিজের গতিতে শেখা**: বিভিন্ন শেখার গতির উপযোগী নমনীয় কর্মশালার কাঠামো
- **ব্যবহারিক প্রয়োগ**: বাস্তব জগতের AI টেমপ্লেট স্থাপনের পরিস্থিতি
- **কমিউনিটির সঙ্গে সমন্বয়**: কর্মশালার সহায়তা ও সহযোগিতার জন্য Discord-এর সঙ্গে সমন্বয়

#### কর্মশালার বৈশিষ্ট্য
- **অন্তর্নির্মিত অনুসন্ধান**: কীওয়ার্ড ও পাঠ দ্রুত খুঁজে পাওয়া
- **কোড ব্লক কপি**: সব কোড উদাহরণের জন্য হোভার করে কপি করার সুবিধা
- **থিম পরিবর্তন**: ভিন্ন পছন্দের জন্য ডার্ক/লাইট মোড সমর্থন
- **দৃশ্য উপকরণ**: আরও ভালোভাবে বোঝার জন্য স্ক্রিনশট ও ডায়াগ্রাম
- **সহায়তা সমন্বয়**: কমিউনিটির সহায়তার জন্য সরাসরি Discord-এ প্রবেশ

### [v3.2.0] - 2025-09-17

#### নেভিগেশনের বড় পুনর্গঠন ও অধ্যায়ভিত্তিক শেখার ব্যবস্থা
**এই সংস্করণে পুরো রিপোজিটরিজুড়ে উন্নত নেভিগেশনসহ একটি বিস্তৃত অধ্যায়ভিত্তিক শেখার কাঠামো আনা হয়েছে।**

#### যোগ করা হয়েছে
- **📚 অধ্যায়ভিত্তিক শেখার ব্যবস্থা**: পুরো কোর্সকে 8টি ধারাবাহিক শেখার অধ্যায়ে পুনর্গঠন করা হয়েছে
  - অধ্যায় 1: ভিত্তি ও দ্রুত শুরু (⭐ - 30-45 মিনিট)
  - অধ্যায় 2: AI-প্রথম উন্নয়ন (⭐⭐ - 1-2 ঘণ্টা)
  - অধ্যায় 3: কনফিগারেশন ও প্রমাণীকরণ (⭐⭐ - 45-60 মিনিট)
  - অধ্যায় 4: কোড হিসেবে অবকাঠামো ও স্থাপন (⭐⭐⭐ - 1-1.5 ঘণ্টা)
  - অধ্যায় 5: বহু-এজেন্ট AI সমাধান (⭐⭐⭐⭐ - 2-3 ঘণ্টা)
  - অধ্যায় 6: স্থাপনের পূর্ববর্তী যাচাইকরণ ও পরিকল্পনা (⭐⭐ - 1 ঘণ্টা)
  - অধ্যায় 7: সমস্যা সমাধান ও ডিবাগিং (⭐⭐ - 1-1.5 ঘণ্টা)
  - অধ্যায় 8: উৎপাদন ও এন্টারপ্রাইজ প্যাটার্ন (⭐⭐⭐⭐ - 2-3 ঘণ্টা)
- **📚 বিস্তৃত নেভিগেশন ব্যবস্থা**: সব ডকুমেন্টেশনে সামঞ্জস্যপূর্ণ নেভিগেশন হেডার ও ফুটার
- **🎯 অগ্রগতি ট্র্যাকিং**: কোর্স সম্পন্ন করার চেকলিস্ট ও শেখা যাচাইয়ের ব্যবস্থা
- **🗺️ শেখার পথের নির্দেশনা**: ভিন্ন অভিজ্ঞতার স্তর ও লক্ষ্যের জন্য স্পষ্ট সূচনাবিন্দু
- **🔗 আন্তঃরেফারেন্স নেভিগেশন**: সম্পর্কিত অধ্যায় ও পূর্বশর্তগুলোর স্পষ্ট লিংক

#### উন্নত করা হয়েছে
- **README কাঠামো**: অধ্যায়ভিত্তিক বিন্যাসসহ একটি সুশৃঙ্খল শেখার প্ল্যাটফর্মে রূপান্তরিত
- **ডকুমেন্টেশন নেভিগেশন**: প্রতিটি পৃষ্ঠায় এখন অধ্যায়ের প্রেক্ষাপট ও অগ্রগতির নির্দেশনা রয়েছে
- **টেমপ্লেট বিন্যাস**: উদাহরণ ও টেমপ্লেটগুলো উপযুক্ত শেখার অধ্যায়ের সঙ্গে মেলানো হয়েছে
- **রিসোর্স সমন্বয়**: চিট শিট, FAQ এবং অধ্যয়ন নির্দেশিকা প্রাসঙ্গিক অধ্যায়ের সঙ্গে যুক্ত
- **কর্মশালার সমন্বয়**: হাতে-কলমে ল্যাবগুলো একাধিক অধ্যায়ের শেখার লক্ষ্যের সঙ্গে মেলানো হয়েছে

#### পরিবর্তিত
- **শেখার অগ্রগতি**: সরলরৈখিক ডকুমেন্টেশন থেকে নমনীয় অধ্যায়ভিত্তিক শেখার পদ্ধতিতে স্থানান্তর
- **কনফিগারেশন স্থাপন**: শেখার প্রবাহ আরও ভালো করতে কনফিগারেশন নির্দেশিকাকে ৩য় অধ্যায়ে স্থানান্তর
- **AI বিষয়বস্তুর একীভবন**: শেখার পুরো যাত্রায় AI-নির্দিষ্ট বিষয়বস্তুর আরও ভালো একীভবন
- **প্রোডাকশন বিষয়বস্তু**: এন্টারপ্রাইজ শিক্ষার্থীদের জন্য ৮ম অধ্যায়ে উন্নত প্যাটার্নগুলো একত্রিত করা হয়েছে

#### উন্নত করা হয়েছে
- **ব্যবহারকারীর অভিজ্ঞতা**: স্পষ্ট নেভিগেশন ব্রেডক্রাম্ব এবং অধ্যায়ের অগ্রগতির নির্দেশক
- **অ্যাক্সেসিবিলিটি**: কোর্সে সহজে চলাচলের জন্য ধারাবাহিক নেভিগেশন প্যাটার্ন
- **পেশাদার উপস্থাপনা**: একাডেমিক ও কর্পোরেট প্রশিক্ষণের উপযোগী বিশ্ববিদ্যালয়-ধাঁচের কোর্স কাঠামো
- **শেখার দক্ষতা**: উন্নত বিন্যাসের মাধ্যমে প্রাসঙ্গিক বিষয়বস্তু খুঁজে পেতে কম সময় লাগে

#### কারিগরি বাস্তবায়ন
- **নেভিগেশন হেডার**: ৪০টিরও বেশি ডকুমেন্টেশন ফাইলে অধ্যায় নেভিগেশন মানসম্মত করা হয়েছে
- **ফুটার নেভিগেশন**: ধারাবাহিক অগ্রগতির নির্দেশনা এবং অধ্যায় সম্পন্নের নির্দেশক
- **ক্রস-লিংকিং**: সম্পর্কিত ধারণাগুলোকে যুক্ত করার জন্য বিস্তৃত অভ্যন্তরীণ লিংক ব্যবস্থা
- **অধ্যায় ম্যাপিং**: টেমপ্লেট ও উদাহরণগুলো শেখার উদ্দেশ্যের সঙ্গে স্পষ্টভাবে যুক্ত

#### স্টাডি গাইডের উন্নয়ন
- **📚 বিস্তৃত শেখার উদ্দেশ্য**: ৮-অধ্যায়ের ব্যবস্থার সঙ্গে সামঞ্জস্য রেখে স্টাডি গাইড পুনর্গঠন করা হয়েছে
- **🎯 অধ্যায়ভিত্তিক মূল্যায়ন**: প্রতিটি অধ্যায়ে নির্দিষ্ট শেখার উদ্দেশ্য ও ব্যবহারিক অনুশীলন রয়েছে
- **📋 অগ্রগতি অনুসরণ**: পরিমাপযোগ্য ফলাফল ও কাজ সম্পন্নের চেকলিস্টসহ সাপ্তাহিক শেখার সময়সূচি
- **❓ মূল্যায়ন প্রশ্ন**: প্রতিটি অধ্যায়ের জন্য পেশাদার ফলাফলসহ জ্ঞান যাচাইয়ের প্রশ্ন
- **🛠️ ব্যবহারিক অনুশীলন**: বাস্তব স্থাপনার পরিস্থিতি ও সমস্যা সমাধানসহ হাতে-কলমে কাজ
- **📊 দক্ষতার অগ্রগতি**: কর্মজীবন উন্নয়নের ওপর গুরুত্ব দিয়ে মৌলিক ধারণা থেকে এন্টারপ্রাইজ প্যাটার্ন পর্যন্ত স্পষ্ট অগ্রগতি
- **🎓 সার্টিফিকেশন কাঠামো**: পেশাগত উন্নয়নের ফলাফল ও কমিউনিটি স্বীকৃতি ব্যবস্থা
- **⏱️ সময়রেখা ব্যবস্থাপনা**: মাইলফলক যাচাইসহ কাঠামোবদ্ধ ১০-সপ্তাহের শেখার পরিকল্পনা

### [v3.1.0] - 2025-09-17

#### উন্নত মাল্টি-এজেন্ট AI সমাধান
**এই সংস্করণে আরও ভালো এজেন্ট নামকরণ এবং উন্নত ডকুমেন্টেশনের মাধ্যমে মাল্টি-এজেন্ট রিটেইল সমাধানটি উন্নত করা হয়েছে।**

#### পরিবর্তিত
- **মাল্টি-এজেন্ট পরিভাষা**: আরও স্পষ্টভাবে বোঝার জন্য রিটেইল মাল্টি-এজেন্ট সমাধানজুড়ে "Cora agent"-এর বদলে "Customer agent" ব্যবহার করা হয়েছে
- **এজেন্ট আর্কিটেকচার**: ধারাবাহিক "Customer agent" নামকরণ ব্যবহার করতে সব ডকুমেন্টেশন, ARM টেমপ্লেট এবং কোডের উদাহরণ হালনাগাদ করা হয়েছে
- **কনফিগারেশন উদাহরণ**: হালনাগাদ নামকরণ রীতি দিয়ে এজেন্ট কনফিগারেশনের প্যাটার্নগুলো আধুনিক করা হয়েছে
- **ডকুমেন্টেশনের ধারাবাহিকতা**: সব রেফারেন্সে পেশাদার ও বর্ণনামূলক এজেন্টের নাম ব্যবহার নিশ্চিত করা হয়েছে

#### উন্নত করা হয়েছে
- **ARM টেমপ্লেট প্যাকেজ**: Customer agent-এর রেফারেন্সসহ retail-multiagent-arm-template হালনাগাদ করা হয়েছে
- **আর্কিটেকচার ডায়াগ্রাম**: হালনাগাদ এজেন্ট নামকরণসহ Mermaid ডায়াগ্রামগুলো নতুন করে সাজানো হয়েছে
- **কোডের উদাহরণ**: Python ক্লাস ও বাস্তবায়নের উদাহরণগুলোতে এখন CustomerAgent নাম ব্যবহার করা হয়েছে
- **এনভায়রনমেন্ট ভেরিয়েবল**: CUSTOMER_AGENT_NAME রীতি ব্যবহার করতে সব স্থাপনা স্ক্রিপ্ট হালনাগাদ করা হয়েছে

#### উন্নত করা হয়েছে
- **ডেভেলপার অভিজ্ঞতা**: ডকুমেন্টেশনে এজেন্টের ভূমিকা ও দায়িত্ব আরও স্পষ্ট করা হয়েছে
- **প্রোডাকশনের প্রস্তুতি**: এন্টারপ্রাইজ নামকরণ রীতির সঙ্গে আরও ভালো সামঞ্জস্য
- **শেখার উপকরণ**: শিক্ষামূলক উদ্দেশ্যে আরও সহজবোধ্য এজেন্ট নামকরণ
- **টেমপ্লেটের ব্যবহারযোগ্যতা**: এজেন্টের কাজ ও স্থাপনার প্যাটার্ন সহজে বোঝার ব্যবস্থা

#### কারিগরি বিবরণ
- CustomerAgent রেফারেন্সসহ Mermaid আর্কিটেকচার ডায়াগ্রাম হালনাগাদ করা হয়েছে
- Python উদাহরণে CoraAgent ক্লাসের নামের বদলে CustomerAgent ব্যবহার করা হয়েছে
- "customer" এজেন্টের ধরন ব্যবহার করতে ARM টেমপ্লেটের JSON কনফিগারেশন পরিবর্তন করা হয়েছে
- পরিবেশ ভেরিয়েবলগুলো CORA_AGENT_* থেকে CUSTOMER_AGENT_* রীতিতে হালনাগাদ করা হয়েছে
- সব স্থাপনা কমান্ড ও কন্টেইনার কনফিগারেশন নতুন করে সাজানো হয়েছে

### [v3.0.0] - 2025-09-12

#### বড় পরিবর্তন - AI ডেভেলপারদের ওপর গুরুত্ব এবং Microsoft Foundry-এর একীভবন
**এই সংস্করণে Microsoft Foundry-এর একীভবনসহ রিপোজিটরিটিকে AI-কেন্দ্রিক একটি বিস্তৃত শেখার উপকরণে রূপান্তর করা হয়েছে।**

#### যোগ করা হয়েছে
- **🤖 AI-প্রথম শেখার পথ**: AI ডেভেলপার ও ইঞ্জিনিয়ারদের অগ্রাধিকার দিয়ে সম্পূর্ণ পুনর্গঠন
- **Microsoft Foundry একীভবন নির্দেশিকা**: Microsoft Foundry পরিষেবার সঙ্গে AZD সংযুক্ত করার জন্য বিস্তৃত ডকুমেন্টেশন
- **AI মডেল স্থাপনার প্যাটার্ন**: মডেল নির্বাচন, কনফিগারেশন এবং প্রোডাকশনে স্থাপনার কৌশল নিয়ে বিস্তারিত নির্দেশিকা
- **AI ওয়ার্কশপ ল্যাব**: AI অ্যাপ্লিকেশনকে AZD-তে স্থাপনযোগ্য সমাধানে রূপান্তরের জন্য ২-৩ ঘণ্টার হাতে-কলমে ওয়ার্কশপ
- **প্রোডাকশনে AI ব্যবহারের সেরা পদ্ধতি**: AI ওয়ার্কলোড স্কেল করা, পর্যবেক্ষণ এবং সুরক্ষিত করার জন্য এন্টারপ্রাইজ-উপযোগী প্যাটার্ন
- **AI-নির্দিষ্ট সমস্যা সমাধানের নির্দেশিকা**: Microsoft Foundry Models, Cognitive Services এবং AI স্থাপনার সমস্যার জন্য বিস্তৃত সমস্যা সমাধান
- **AI টেমপ্লেট গ্যালারি**: জটিলতার রেটিংসহ Microsoft Foundry টেমপ্লেটের নির্বাচিত সংগ্রহ
- **ওয়ার্কশপের উপকরণ**: হাতে-কলমে ল্যাব ও রেফারেন্স উপকরণসহ সম্পূর্ণ ওয়ার্কশপ কাঠামো

#### উন্নত করা হয়েছে
- **README কাঠামো**: AI ডেভেলপারদের জন্য উপযোগী; Microsoft Foundry Discord-এর কমিউনিটি আগ্রহের ৪৫% তথ্যসহ
- **শেখার পথ**: শিক্ষার্থী ও DevOps ইঞ্জিনিয়ারদের জন্য প্রচলিত পথের পাশাপাশি AI ডেভেলপারদের জন্য নির্দিষ্ট শেখার যাত্রা
- **টেমপ্লেট সুপারিশ**: azure-search-openai-demo, contoso-chat এবং openai-chat-app-quickstart-সহ নির্বাচিত AI টেমপ্লেট
- **কমিউনিটির একীভবন**: AI-নির্দিষ্ট চ্যানেল ও আলোচনাসহ Discord কমিউনিটির উন্নত সহায়তা

#### নিরাপত্তা ও প্রোডাকশনের ওপর গুরুত্ব
- **ম্যানেজড আইডেন্টিটি প্যাটার্ন**: AI-নির্দিষ্ট প্রমাণীকরণ ও নিরাপত্তা কনফিগারেশন
- **খরচ অপ্টিমাইজেশন**: AI ওয়ার্কলোডের জন্য টোকেন ব্যবহারের হিসাব রাখা এবং বাজেট নিয়ন্ত্রণ
- **মাল্টি-রিজিয়ন স্থাপনা**: বিশ্বব্যাপী AI অ্যাপ্লিকেশন স্থাপনের কৌশল
- **পারফরম্যান্স পর্যবেক্ষণ**: AI-নির্দিষ্ট মেট্রিক এবং Application Insights একীভবন

#### ডকুমেন্টেশনের গুণমান
- **সরলরৈখিক কোর্স কাঠামো**: শিক্ষানবিশ থেকে উন্নত AI স্থাপনার প্যাটার্ন পর্যন্ত যৌক্তিক অগ্রগতি
- **যাচাইকৃত URL**: সব বাহ্যিক রিপোজিটরি লিংক যাচাই করা হয়েছে এবং সেগুলো ব্যবহারযোগ্য
- **সম্পূর্ণ রেফারেন্স**: সব অভ্যন্তরীণ ডকুমেন্টেশন লিংক যাচাই করা হয়েছে এবং কার্যকর
- **প্রোডাকশনের জন্য প্রস্তুত**: বাস্তব উদাহরণসহ এন্টারপ্রাইজ স্থাপনার প্যাটার্ন

### [v2.0.0] - 2025-09-09

#### বড় পরিবর্তন - রিপোজিটরি পুনর্গঠন এবং পেশাদার মানোন্নয়ন
**এই সংস্করণে রিপোজিটরির কাঠামো এবং বিষয়বস্তুর উপস্থাপনায় উল্লেখযোগ্য পরিবর্তন আনা হয়েছে।**

#### যোগ করা হয়েছে
- **কাঠামোবদ্ধ শেখার কাঠামো**: সব ডকুমেন্টেশন পৃষ্ঠায় এখন ভূমিকা, শেখার লক্ষ্য এবং শেখার ফলাফল বিভাগ রয়েছে
- **নেভিগেশন ব্যবস্থা**: নির্দেশিত শেখার অগ্রগতির জন্য সব ডকুমেন্টেশনজুড়ে আগের/পরের পাঠের লিংক যোগ করা হয়েছে
- **স্টাডি গাইড**: শেখার উদ্দেশ্য, অনুশীলন এবং মূল্যায়নের উপকরণসহ বিস্তৃত study-guide.md
- **পেশাদার উপস্থাপনা**: অ্যাক্সেসিবিলিটি ও পেশাদার চেহারা উন্নত করতে সব ইমোজি আইকন সরানো হয়েছে
- **উন্নত বিষয়বস্তু কাঠামো**: শেখার উপকরণগুলোর বিন্যাস ও প্রবাহ উন্নত করা হয়েছে

#### পরিবর্তিত
- **ডকুমেন্টেশনের ফরম্যাট**: শেখার ওপর গুরুত্ব দিয়ে ধারাবাহিক কাঠামোয় সব ডকুমেন্টেশন মানসম্মত করা হয়েছে
- **নেভিগেশন প্রবাহ**: সব শেখার উপকরণে যৌক্তিক অগ্রগতি বাস্তবায়ন করা হয়েছে
- **বিষয়বস্তুর উপস্থাপনা**: স্পষ্ট ও পেশাদার বিন্যাসের বদলে সাজসজ্জার উপাদান সরানো হয়েছে
- **লিংকের কাঠামো**: নতুন নেভিগেশন ব্যবস্থাকে সহায়তা করতে সব অভ্যন্তরীণ লিংক হালনাগাদ করা হয়েছে

#### উন্নত করা হয়েছে
- **অ্যাক্সেসিবিলিটি**: স্ক্রিন রিডারের সঙ্গে আরও ভালো সামঞ্জস্যের জন্য ইমোজির ওপর নির্ভরতা সরানো হয়েছে
- **পেশাদার চেহারা**: এন্টারপ্রাইজ পর্যায়ের শেখার উপযোগী পরিষ্কার, একাডেমিক-ধাঁচের উপস্থাপনা
- **শেখার অভিজ্ঞতা**: প্রতিটি পাঠের জন্য স্পষ্ট উদ্দেশ্য ও ফলাফলসহ কাঠামোবদ্ধ পদ্ধতি
- **বিষয়বস্তুর বিন্যাস**: সম্পর্কিত বিষয়গুলোর মধ্যে আরও ভালো যৌক্তিক প্রবাহ ও সংযোগ

### [v1.0.0] - 2025-09-09

#### প্রাথমিক প্রকাশ - AZD শেখার বিস্তৃত রিপোজিটরি

#### যোগ করা হয়েছে
- **মূল ডকুমেন্টেশন কাঠামো**
  - শুরু করার নির্দেশিকার সম্পূর্ণ ধারাবাহিকতা
  - স্থাপনা ও প্রভিশনিংয়ের বিস্তৃত ডকুমেন্টেশন
  - বিস্তারিত সমস্যা সমাধানের উপকরণ ও ডিবাগিং নির্দেশিকা
  - স্থাপনার আগের যাচাইকরণ সরঞ্জাম ও পদ্ধতি

- **শুরু করার মডিউল**
  - AZD-এর মৌলিক বিষয়: মূল ধারণা ও পরিভাষা
  - ইনস্টলেশন নির্দেশিকা: প্ল্যাটফর্ম-নির্দিষ্ট সেটআপ নির্দেশনা
  - কনফিগারেশন নির্দেশিকা: এনভায়রনমেন্ট সেটআপ ও প্রমাণীকরণ
  - প্রথম প্রজেক্ট টিউটোরিয়াল: হাতে-কলমে শেখার ধাপে ধাপে নির্দেশনা

- **স্থাপনা ও প্রভিশনিং মডিউল**
  - স্থাপনা নির্দেশিকা: সম্পূর্ণ কর্মপ্রবাহের ডকুমেন্টেশন
  - প্রভিশনিং নির্দেশিকা: Bicep দিয়ে Infrastructure as Code
  - প্রোডাকশন স্থাপনার সেরা পদ্ধতি
  - মাল্টি-সার্ভিস আর্কিটেকচার প্যাটার্ন

- **স্থাপনার আগের যাচাইকরণ মডিউল**
  - সক্ষমতা পরিকল্পনা: Azure রিসোর্সের প্রাপ্যতা যাচাই
  - SKU নির্বাচন: সার্ভিস টিয়ারের বিস্তৃত নির্দেশনা
  - প্রি-ফ্লাইট পরীক্ষা: স্বয়ংক্রিয় যাচাইকরণ স্ক্রিপ্ট (PowerShell এবং Bash)
  - খরচের হিসাব ও বাজেট পরিকল্পনার সরঞ্জাম

- **সমস্যা সমাধান মডিউল**
  - সাধারণ সমস্যা: প্রায়ই দেখা দেওয়া সমস্যা ও সমাধান
  - ডিবাগিং নির্দেশিকা: পদ্ধতিগত সমস্যা সমাধানের কৌশল
  - উন্নত ডায়াগনস্টিক কৌশল ও সরঞ্জাম
  - পারফরম্যান্স পর্যবেক্ষণ ও অপ্টিমাইজেশন

- **উপকরণ ও রেফারেন্স**
  - কমান্ড চিট শিট: প্রয়োজনীয় কমান্ডের দ্রুত রেফারেন্স
  - শব্দকোষ: পরিভাষা ও সংক্ষিপ্ত রূপের বিস্তৃত সংজ্ঞা
  - FAQ: সাধারণ প্রশ্নের বিস্তারিত উত্তর
  - বাহ্যিক উপকরণের লিংক ও কমিউনিটির সংযোগ

- **উদাহরণ ও টেমপ্লেট**
  - সাধারণ ওয়েব অ্যাপ্লিকেশনের উদাহরণ
  - স্ট্যাটিক ওয়েবসাইট স্থাপনার টেমপ্লেট
  - কন্টেইনার অ্যাপ্লিকেশনের কনফিগারেশন
  - ডেটাবেস একীভবনের প্যাটার্ন
  - মাইক্রোসার্ভিসেস আর্কিটেকচারের উদাহরণ
  - সার্ভারলেস ফাংশনের বাস্তবায়ন

#### বৈশিষ্ট্য
- **মাল্টি-প্ল্যাটফর্ম সমর্থন**: Windows, macOS এবং Linux-এর জন্য ইনস্টলেশন ও কনফিগারেশন নির্দেশিকা
- **বিভিন্ন দক্ষতার স্তর**: শিক্ষার্থী থেকে পেশাদার ডেভেলপারদের উপযোগী করে তৈরি বিষয়বস্তু
- **ব্যবহারিক গুরুত্ব**: হাতে-কলমে উদাহরণ ও বাস্তব পরিস্থিতি
- **বিস্তৃত বিষয়বস্তু**: মৌলিক ধারণা থেকে উন্নত এন্টারপ্রাইজ প্যাটার্ন পর্যন্ত
- **নিরাপত্তাকে অগ্রাধিকার**: সর্বত্র একীভূত নিরাপত্তার সেরা পদ্ধতি
- **খরচ অপ্টিমাইজেশন**: সাশ্রয়ী স্থাপনা ও রিসোর্স ব্যবস্থাপনার নির্দেশনা

#### ডকুমেন্টেশনের গুণমান
- **বিস্তারিত কোড উদাহরণ**: ব্যবহারিক ও পরীক্ষিত কোড নমুনা
- **ধাপে ধাপে নির্দেশনা**: স্পষ্ট ও কার্যকর নির্দেশিকা
- **বিস্তৃত ত্রুটি ব্যবস্থাপনা**: সাধারণ সমস্যার জন্য সমস্যা সমাধানের নির্দেশনা
- **সেরা পদ্ধতির একীভবন**: শিল্পক্ষেত্রের মানদণ্ড ও সুপারিশ
- **সংস্করণের সামঞ্জস্য**: Azure-এর সর্বশেষ পরিষেবা ও azd বৈশিষ্ট্যের সঙ্গে হালনাগাদ

## ভবিষ্যতের পরিকল্পিত উন্নয়ন

### সংস্করণ 3.1.0 (পরিকল্পিত)
#### AI প্ল্যাটফর্ম সম্প্রসারণ
- **মাল্টি-মডেল সমর্থন**: Hugging Face, Azure Machine Learning এবং কাস্টম মডেলের জন্য একীভবন প্যাটার্ন
- **AI এজেন্ট ফ্রেমওয়ার্ক**: LangChain, Semantic Kernel এবং AutoGen স্থাপনার জন্য টেমপ্লেট
- **উন্নত RAG প্যাটার্ন**: Azure AI Search-এর বাইরের ভেক্টর ডেটাবেসের বিকল্প (Pinecone, Weaviate, ইত্যাদি)
- **AI পর্যবেক্ষণযোগ্যতা**: মডেলের পারফরম্যান্স, টোকেন ব্যবহার এবং প্রতিক্রিয়ার গুণমানের জন্য উন্নত পর্যবেক্ষণ

#### ডেভেলপার অভিজ্ঞতা
- **VS Code এক্সটেনশন**: সমন্বিত AZD + Microsoft Foundry ডেভেলপমেন্ট অভিজ্ঞতা
- **GitHub Copilot একীভবন**: AI-সহায়তায় AZD টেমপ্লেট তৈরি
- **ইন্টারঅ্যাকটিভ টিউটোরিয়াল**: AI পরিস্থিতির জন্য স্বয়ংক্রিয় যাচাইকরণসহ হাতে-কলমে কোডিং অনুশীলন
- **ভিডিও বিষয়বস্তু**: AI স্থাপনার ওপর গুরুত্ব দিয়ে দৃশ্যনির্ভর শিক্ষার্থীদের জন্য সহায়ক ভিডিও টিউটোরিয়াল

### সংস্করণ 4.0.0 (পরিকল্পিত)
#### এন্টারপ্রাইজ AI প্যাটার্ন
- **গভর্ন্যান্স কাঠামো**: AI মডেল গভর্ন্যান্স, কমপ্লায়েন্স এবং অডিট ট্রেইল
- **মাল্টি-টেন্যান্ট AI**: পৃথক AI পরিষেবার মাধ্যমে একাধিক গ্রাহককে পরিষেবা দেওয়ার প্যাটার্ন
- **এজ AI স্থাপনা**: Azure IoT Edge এবং কন্টেইনার ইনস্ট্যান্সের সঙ্গে একীভবন
- **হাইব্রিড ক্লাউড AI**: AI ওয়ার্কলোডের জন্য মাল্টি-ক্লাউড ও হাইব্রিড স্থাপনার প্যাটার্ন

#### উন্নত বৈশিষ্ট্য
- **AI পাইপলাইন স্বয়ংক্রিয়করণ**: Azure Machine Learning পাইপলাইনের সঙ্গে MLOps একীভবন
- **উন্নত নিরাপত্তা**: জিরো-ট্রাস্ট প্যাটার্ন, প্রাইভেট এন্ডপয়েন্ট এবং উন্নত হুমকি সুরক্ষা
- **পারফরম্যান্স অপ্টিমাইজেশন**: উচ্চ-থ্রুপুট AI অ্যাপ্লিকেশনের জন্য উন্নত টিউনিং ও স্কেলিং কৌশল
- **বিশ্বব্যাপী বিতরণ**: AI অ্যাপ্লিকেশনের জন্য কনটেন্ট ডেলিভারি ও এজ ক্যাশিং প্যাটার্ন

### সংস্করণ 3.0.0 (পরিকল্পিত) - বর্তমান রিলিজ দ্বারা প্রতিস্থাপিত
#### প্রস্তাবিত সংযোজন - v3.0.0-তে এখন বাস্তবায়িত
- ✅ **AI-কেন্দ্রিক বিষয়বস্তু**: Microsoft Foundry-এর বিস্তৃত একীভবন (সম্পন্ন)
- ✅ **ইন্টারঅ্যাকটিভ টিউটোরিয়াল**: হাতে-কলমে AI ওয়ার্কশপ ল্যাব (সম্পন্ন)
- ✅ **উন্নত নিরাপত্তা মডিউল**: AI-নির্দিষ্ট নিরাপত্তা প্যাটার্ন (সম্পন্ন)
- ✅ **পারফরম্যান্স অপ্টিমাইজেশন**: AI ওয়ার্কলোড টিউনিং কৌশল (সম্পন্ন)

### সংস্করণ 2.1.0 (পরিকল্পিত) - v3.0.0-তে আংশিকভাবে বাস্তবায়িত
#### ছোটখাটো উন্নয়ন - বর্তমান রিলিজে কিছু সম্পন্ন হয়েছে
- ✅ **অতিরিক্ত উদাহরণ**: AI-কেন্দ্রিক স্থাপনার পরিস্থিতি (সম্পন্ন)
- ✅ **বর্ধিত FAQ**: AI-নির্দিষ্ট প্রশ্ন ও সমস্যা সমাধান (সম্পন্ন)
- **টুল একীভবন**: উন্নত IDE ও এডিটর একীভবন নির্দেশিকা
- ✅ **পর্যবেক্ষণ সম্প্রসারণ**: AI-নির্দিষ্ট পর্যবেক্ষণ ও সতর্কতা প্যাটার্ন (সম্পন্ন)

#### ভবিষ্যতের রিলিজের জন্য এখনও পরিকল্পিত
- **মোবাইল-বান্ধব ডকুমেন্টেশন**: মোবাইলে শেখার জন্য রেসপনসিভ ডিজাইন
- **অফলাইন অ্যাক্সেস**: ডাউনলোডযোগ্য ডকুমেন্টেশন প্যাকেজ
- **উন্নত IDE একীভবন**: AZD + AI কর্মপ্রবাহের জন্য VS Code এক্সটেনশন
- **কমিউনিটি ড্যাশবোর্ড**: রিয়েল-টাইম কমিউনিটি মেট্রিক এবং অবদান অনুসরণ

## চেঞ্জলগে অবদান

### পরিবর্তনের প্রতিবেদন
এই রিপোজিটরিতে অবদান রাখার সময়, চেঞ্জলগের এন্ট্রিতে যেন থাকে:

1. **সংস্করণ নম্বর**: সেম্যান্টিক ভার্সনিং অনুসারে (major.minor.patch)
2. **তারিখ**: YYYY-MM-DD ফরম্যাটে প্রকাশ বা হালনাগাদের তারিখ
3. **বিভাগ**: যোগ করা হয়েছে, পরিবর্তিত, অবচিত, সরানো হয়েছে, সংশোধিত, নিরাপত্তা
4. **স্পষ্ট বিবরণ**: কী পরিবর্তন হয়েছে তার সংক্ষিপ্ত বিবরণ
5. **প্রভাব মূল্যায়ন**: পরিবর্তনগুলো বিদ্যমান ব্যবহারকারীদের কীভাবে প্রভাবিত করে

### পরিবর্তনের বিভাগ

#### যোগ করা হয়েছে
- নতুন বৈশিষ্ট্য, ডকুমেন্টেশনের বিভাগ বা সক্ষমতা
- নতুন উদাহরণ, টেমপ্লেট বা শেখার উপকরণ
- অতিরিক্ত সরঞ্জাম, স্ক্রিপ্ট বা ইউটিলিটি

#### পরিবর্তিত
- বিদ্যমান কার্যকারিতা বা ডকুমেন্টেশনে পরিবর্তন
- স্পষ্টতা বা নির্ভুলতা বাড়ানোর জন্য হালনাগাদ
- বিষয়বস্তু বা বিন্যাসের পুনর্গঠন

#### অবচিত
- পর্যায়ক্রমে বন্ধ করা হচ্ছে এমন বৈশিষ্ট্য বা পদ্ধতি
- সরিয়ে ফেলার জন্য নির্ধারিত ডকুমেন্টেশনের বিভাগ
- যেসব পদ্ধতির আরও ভালো বিকল্প রয়েছে

#### সরানো হয়েছে
- আর প্রাসঙ্গিক নয় এমন বৈশিষ্ট্য, ডকুমেন্টেশন বা উদাহরণ
- পুরোনো তথ্য বা অবচিত পদ্ধতি
- অপ্রয়োজনীয় বা একত্রিত করা বিষয়বস্তু

#### সংশোধিত
- ডকুমেন্টেশন বা কোডের ত্রুটি সংশোধন
- জানানো সমস্যা বা জটিলতার সমাধান
- নির্ভুলতা বা কার্যকারিতার উন্নতি

#### নিরাপত্তা
- নিরাপত্তা-সম্পর্কিত উন্নতি বা সংশোধন
- নিরাপত্তার সেরা পদ্ধতি হালনাগাদ
- নিরাপত্তা দুর্বলতার সমাধান

### সেম্যান্টিক ভার্সনিং নির্দেশিকা

#### মেজর সংস্করণ (X.0.0)
- ব্যবহারকারীর পদক্ষেপ প্রয়োজন এমন ব্রেকিং পরিবর্তন
- বিষয়বস্তু বা বিন্যাসের উল্লেখযোগ্য পুনর্গঠন
- মৌলিক পদ্ধতি বা কর্মপ্রণালীতে পরিবর্তন আনে এমন পরিবর্তন

#### মাইনর সংস্করণ (X.Y.0)
- নতুন বৈশিষ্ট্য বা বিষয়বস্তু সংযোজন
- পশ্চাৎমুখী সামঞ্জস্য বজায় রাখা উন্নয়ন
- অতিরিক্ত উদাহরণ, টুল বা রিসোর্স

#### প্যাচ সংস্করণ (X.Y.Z)
- বাগ সংশোধন ও ত্রুটি ঠিক করা
- বিদ্যমান বিষয়বস্তুতে সামান্য উন্নতি
- ব্যাখ্যা স্পষ্ট করা ও ছোটখাটো উন্নয়ন

## কমিউনিটির মতামত ও পরামর্শ

এই শেখার রিসোর্সটির উন্নতির জন্য আমরা সক্রিয়ভাবে কমিউনিটির মতামত জানাতে উৎসাহিত করি:

### কীভাবে মতামত জানাবেন
- **GitHub Issues**: সমস্যা জানান বা উন্নতির পরামর্শ দিন (AI-নির্দিষ্ট সমস্যাও স্বাগত)
- **Discord Discussions**: ধারণা শেয়ার করুন এবং Microsoft Foundry কমিউনিটির সঙ্গে যুক্ত হোন
- **Pull Requests**: বিষয়বস্তুতে সরাসরি উন্নতি আনতে অবদান রাখুন, বিশেষ করে AI টেমপ্লেট ও গাইডে
- **Microsoft Foundry Discord**: AZD + AI আলোচনা করতে #Azure চ্যানেলে অংশ নিন
- **কমিউনিটি ফোরাম**: Azure ডেভেলপারদের বৃহত্তর আলোচনায় অংশ নিন

### মতামতের বিভাগ
- **AI বিষয়বস্তুর নির্ভুলতা**: AI পরিষেবা সংযোজন ও স্থাপনসংক্রান্ত তথ্যের সংশোধন
- **শেখার অভিজ্ঞতা**: AI ডেভেলপারদের শেখার ধারা উন্নত করার পরামর্শ
- **অনুপস্থিত AI বিষয়বস্তু**: অতিরিক্ত AI টেমপ্লেট, প্যাটার্ন বা উদাহরণের অনুরোধ
- **অ্যাক্সেসিবিলিটি**: বিভিন্ন ধরনের শেখার প্রয়োজনের জন্য উন্নতি
- **AI টুল সংযোজন**: AI ডেভেলপমেন্ট কর্মপ্রবাহ আরও ভালোভাবে সংযুক্ত করার পরামর্শ
- **প্রোডাকশন AI প্যাটার্ন**: এন্টারপ্রাইজ AI স্থাপন প্যাটার্নের অনুরোধ

### সাড়া দেওয়ার অঙ্গীকার
- **সমস্যার জবাব**: জানানো সমস্যার ক্ষেত্রে ৪৮ ঘণ্টার মধ্যে
- **বৈশিষ্ট্যের অনুরোধ**: এক সপ্তাহের মধ্যে মূল্যায়ন
- **কমিউনিটির অবদান**: এক সপ্তাহের মধ্যে পর্যালোচনা
- **নিরাপত্তাজনিত সমস্যা**: দ্রুত সাড়াসহ তাৎক্ষণিক অগ্রাধিকার

## রক্ষণাবেক্ষণের সময়সূচি

### নিয়মিত আপডেট
- **মাসিক পর্যালোচনা**: বিষয়বস্তুর নির্ভুলতা ও লিংক যাচাই
- **ত্রৈমাসিক আপডেট**: বিষয়বস্তুতে বড় সংযোজন ও উন্নতি
- **অর্ধবার্ষিক পর্যালোচনা**: ব্যাপক পুনর্গঠন ও উন্নয়ন
- **বার্ষিক রিলিজ**: উল্লেখযোগ্য উন্নতিসহ বড় সংস্করণের আপডেট

### পর্যবেক্ষণ ও গুণমান নিশ্চিতকরণ
- **স্বয়ংক্রিয় পরীক্ষা**: কোডের উদাহরণ ও লিংক নিয়মিত যাচাই
- **কমিউনিটির মতামত সংযোজন**: ব্যবহারকারীর পরামর্শ নিয়মিত অন্তর্ভুক্ত করা
- **প্রযুক্তি আপডেট**: সর্বশেষ Azure পরিষেবা ও azd রিলিজের সঙ্গে সামঞ্জস্য
- **অ্যাক্সেসিবিলিটি অডিট**: অন্তর্ভুক্তিমূলক নকশার নীতিমালা নিয়মিত পর্যালোচনা

## সংস্করণ সহায়তা নীতি

### বর্তমান সংস্করণের সহায়তা
- **সর্বশেষ মেজর সংস্করণ**: নিয়মিত আপডেটসহ পূর্ণ সহায়তা
- **পূর্ববর্তী মেজর সংস্করণ**: ১২ মাস ধরে নিরাপত্তা আপডেট ও গুরুতর ত্রুটি সংশোধন
- **পুরোনো সংস্করণ**: শুধু কমিউনিটির সহায়তা, কোনো আনুষ্ঠানিক আপডেট নেই

### মাইগ্রেশন নির্দেশনা
মেজর সংস্করণ প্রকাশিত হলে, আমরা প্রদান করি:
- **মাইগ্রেশন গাইড**: ধাপে ধাপে স্থানান্তরের নির্দেশনা
- **সামঞ্জস্যের নোট**: ব্রেকিং পরিবর্তন সম্পর্কে বিস্তারিত
- **টুল সহায়তা**: মাইগ্রেশনে সহায়তার জন্য স্ক্রিপ্ট বা ইউটিলিটি
- **কমিউনিটি সহায়তা**: মাইগ্রেশনসংক্রান্ত প্রশ্নের জন্য নির্দিষ্ট ফোরাম

---

**নেভিগেশন**
- **পূর্ববর্তী পাঠ**: [অধ্যয়ন নির্দেশিকা](resources/study-guide.md)
- **পরবর্তী পাঠ**: [মূল README](README.md)-এ ফিরে যান

**আপডেট থাকুন**: নতুন রিলিজ এবং শেখার উপকরণের গুরুত্বপূর্ণ আপডেটের বিজ্ঞপ্তি পেতে এই রিপোজিটরিটি ওয়াচ করুন।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->