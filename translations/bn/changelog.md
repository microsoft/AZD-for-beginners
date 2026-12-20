# পরিবর্তন-তালিকা - AZD For Beginners

## ভূমিকা

এই পরিবর্তন-তালিকায় AZD For Beginners রিপোজিটরির উল্লেখযোগ্য সব পরিবর্তন, আপডেট এবং উন্নতি নথিভুক্ত করা হয়েছে। আমরা সেম্যান্টিক ভার্সনিং নীতি অনুসরণ করি এবং সংস্করণগুলোর মধ্যে কী পরিবর্তন হয়েছে তা ব্যবহারকারীদের বুঝতে সাহায্য করার জন্য এই তালিকা সংরক্ষণ করি।

## শেখার লক্ষ্য

এই পরিবর্তন-তালিকা পর্যালোচনা করলে আপনি:
- নতুন বৈশিষ্ট্য ও যোগ করা বিষয়বস্তু সম্পর্কে অবগত থাকবেন
- বিদ্যমান নথিপত্রে করা উন্নতিগুলো বুঝতে পারবেন
- নির্ভুলতা নিশ্চিত করতে বাগ সংশোধন ও ত্রুটিগুলো অনুসরণ করতে পারবেন
- সময়ের সঙ্গে শেখার উপকরণগুলোর বিবর্তন অনুসরণ করতে পারবেন

## শেখার ফলাফল

পরিবর্তন-তালিকার এন্ট্রিগুলো পর্যালোচনা করার পর আপনি পারবেন:
- শেখার জন্য উপলব্ধ নতুন বিষয়বস্তু ও রিসোর্স শনাক্ত করতে
- কোন বিভাগগুলো আপডেট বা উন্নত হয়েছে তা বুঝতে
- সবচেয়ে হালনাগাদ উপকরণের ভিত্তিতে আপনার শেখার পথ পরিকল্পনা করতে
- ভবিষ্যৎ উন্নতির জন্য মতামত ও পরামর্শ দিতে

## সংস্করণের ইতিহাস

### [Unreleased] - 2026-12-10

#### নমুনার আধুনিকীকরণ ও যাচাইকরণ
- রেকর্ড করা azd **1.40.2**, বর্তমান স্থানীয় অ্যাপ্লিকেশন নির্ভরতা এবং বর্তমান মূল রিলিজ ও Foundry বান্ডলের ন্যূনতম সংস্করণের পার্থক্য।
- চারটি স্থানীয় অ্যাপ্লিকেশন আধুনিকীকরণ করা হয়েছে এবং নথিভুক্ত Azure-সমর্থিত আচরণ যাচাই করা হয়েছে: Flask CRUD, গেটওয়ে/পণ্যের অনুরোধ ও সংশ্লিষ্ট টেলিমেট্রি, সঠিক managed identity-সহ SQL persistence, এবং কথোপকথনের ইতিহাসসহ পাসওয়ার্ডবিহীন চ্যাট।
- রিটেইল মডেলের/সংস্করণ/SKU-এর ডিফল্ট মান সংশোধন করা হয়েছে এবং সম্পূর্ণ প্রতিক্রিয়া, সঠিক উত্তর, embedding-এর আকৃতি, redirect ও ব্যক্তিগত ত্রুটির সুরক্ষাসহ একটি synthetic Entra-ভিত্তিক inference checker যোগ করা হয়েছে। ডকুমেন্টেশন CI-তে Azure credentials ছাড়াই এগারোটি রিটেইল regression চলে।
- সম্পূর্ণ Bookworm dev-container features image তৈরি করা হয়েছে এবং Docker feature, ঐচ্ছিক Node package ইনস্টলেশন ও Azure CLI প্যাকেজিংয়ের সমস্যা সংশোধন করা হয়েছে।
- দশটি বাহ্যিক রিপোজিটরি নির্দিষ্ট সংস্করণে স্থির করা হয়েছে এবং ২০টি উপাদানের সব ফলাফল নথিভুক্ত করা হয়েছে: চারটি image, দুটি C# API সংকলন এবং পাঁচটি Java module-এর build/পরীক্ষা সম্পন্ন হয়েছে; নয়টি ইউনিট এখনও বাধাগ্রস্ত।

#### ডকুমেন্টেশন ও শেখার পথ
- কোর্স ও অধ্যায়ের প্রবেশবিন্দু থেকে [নমুনা যাচাইকরণ রেকর্ড](examples/VALIDATION.md) লিঙ্ক করা হয়েছে; ঐতিহাসিক অধ্যায় পর্যালোচনাগুলোকে সদ্য সম্পাদিত নমুনা যাচাই থেকে আলাদা রাখা হয়েছে।
- আপডেট করা হয়েছে [স্টাডি গাইড](resources/study-guide.md) এবং নতুনদের দ্রুত শুরুর নির্দেশিকাগুলোতে সংরক্ষণাগারভুক্ত todo টেমপ্লেটের পরিবর্তে রক্ষণাবেক্ষণাধীন Flask নমুনা ব্যবহার করা হয়েছে।
- চালানো যায় এমন স্থানীয় অ্যাপ্লিকেশন, রিটেইল placeholder, বাহ্যিক সোর্স build, মডেল inference এবং production-readiness-এর কাজ আলাদা করে দেখানো হয়েছে।
- পাঁচটি পৃথক বাহ্যিক deployment পরিকল্পনা, শুধু synthetic ইনপুট, পাসওয়ার্ডবিহীন authentication এবং স্পষ্ট cleanup দায়িত্ব নথিভুক্ত করা হয়েছে।

#### সীমাবদ্ধতা ও গোপনীয়তা
- পরিষেবা সক্ষমতা এবং পরিষেবা-সংশ্লিষ্ট provisioning সীমাবদ্ধতার কারণে সম্পূর্ণ বহু-অঞ্চলভিত্তিক রিটেইল provisioning এখনও বাধাগ্রস্ত। সফল inventory/embedding inference সম্পূর্ণ রিটেইল অ্যাপ্লিকেশনকে প্রত্যয়িত করে না।
- ডিফল্ট dev-container post-create-এ সর্বজনীন PyPI TLS ব্যর্থতা দেখা গেছে; স্পষ্টভাবে নির্দিষ্ট করা certificate-যাচাইকৃত mirror পথটি সফল হয়েছে। Privileged Docker-in-Docker runtime এবং ইন্টারঅ্যাক্টিভ Codespaces startup পরীক্ষা করা হয়নি।
- বাহ্যিক build যাচাইয়ে পরিষ্কার সর্বজনীন source ব্যবহার করা হয়েছে এবং বিকল্প সর্বজনীন package পরিবহনকে স্পষ্টভাবে চিহ্নিত করা হয়েছে; কোনো বাহ্যিক cloud deployment, ব্যক্তিগত ডেটা, সংরক্ষিত API key বা password ব্যবহার করা হয়নি।
- সর্বজনীন রেকর্ডে ব্যক্তিগত account/resource identifier, endpoint-এর মান, environment dump, token, model output এবং vector বাদ রাখা হয়েছে। সংরক্ষণাগারভুক্ত রেফারেন্স ও পুরোনো পরিবর্তন-তালিকার এন্ট্রি ঐতিহাসিক তথ্য, বর্তমান deployment-এর সুপারিশ নয়।
- আলাদাভাবে অনুমোদিত রিটেইল cleanup সম্পন্ন হয়েছে এবং resource group অনুপস্থিত—এটি স্পষ্টভাবে যাচাই করা হয়েছে। নির্দিষ্ট চ্যাট Foundry group-টি এখনও রয়েছে এবং সংরক্ষিত; মূল অস্থায়ী group ও অব্যবহৃত fallback group অনুপস্থিত। কোনো deletion পুনরায় জমা দেওয়া হয়নি এবং সম্পর্কহীন কোনো resource deletion বা soft-delete purge করা হয়নি।

### [v3.25.0] - 2026-11-09

#### Microsoft Foundry extension 1.0 এখন সাধারণভাবে উপলভ্য

এই `microsoft.foundry` 1.0 বান্ডলটি **চালু হয়েছে এবং সাধারণভাবে উপলভ্য**, ঘোষণা অনুযায়ী [৫ নভেম্বর, ২০২৬](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)তারিখে। কোর্সে এখন আসন্ন রিলিজ নয়, প্রকাশিত GA workflow শেখানো হয়। AZD দিয়ে শুরু করুন **1.37.0 বা পরবর্তী সংস্করণ** এবং `azd ext install microsoft.foundry`.

#### এই কোর্স আপডেটে উপলভ্য
- ইংরেজি নির্দেশিকায় GA বান্ডলকে ডিফল্ট ইনস্টলেশন-পথ হিসেবে ব্যবহার করা হয়েছে এবং এর স্বাধীনভাবে সংস্করণায়িত সাতটি মূল extension ব্যাখ্যা করা হয়েছে।
- একটি [হোস্টেড-এজেন্ট নির্দেশিকা](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) upstream Python Agent Framework Responses API নমুনা, বর্তমান uv, Python 3.13+, নতুন/এবং বিদ্যমান project নির্বাচন, মডেল পুনর্ব্যবহার এবং পর্যালোচনা অন্তর্ভুক্ত করে `azure.yaml`.
- স্থানীয় থেকে cloud-এ যাওয়ার workflow-তে Agent Inspector দিয়ে পরীক্ষা, Azure-সমর্থিত model-call-এর খরচ, দূরবর্তী code build, deployed invocation, cloud tracing, deployment preview, log এবং diagnostics অন্তর্ভুক্ত রয়েছে।
- পৃথক evaluation নির্দেশিকায় dataset তৈরি ও পর্যালোচনা/rubric, নামযুক্ত evaluation কনফিগার, asset নিবন্ধন এবং ফলাফল পরিদর্শন অন্তর্ভুক্ত। পুরোনো evaluation/optimization নির্দেশনা বর্তমান রিলিজের ভিত্তি নয়, বরং migration-এর ইতিহাস।
- Foundry CI/CD নির্দেশিকায় runner extension ইনস্টলেশন, authenticated deployment, evaluation asset/অ্যাক্সেস এবং স্পষ্ট quality gate অন্তর্ভুক্ত রয়েছে।
- Cleanup নির্দেশিকায় নতুন তৈরি ও পুনর্ব্যবহৃত Foundry project-এর পার্থক্য দেখানো হয়েছে। কর্মশালার লিঙ্কটি নমুনা-নির্দিষ্ট পরীক্ষাগুলো না বদলে পৃথক GA অনুশীলনের দিকে নির্দেশ করে।
- কোর্স নেভিগেশন, শেখার উদ্দেশ্য, সেটআপের পূর্বশর্ত, cheat sheet, FAQ এবং study guide-এ GA workflow প্রতিফলিত হয়েছে। তৈরি করা অনুবাদগুলো হাতে সম্পাদনা করা হয়নি।

#### পর্যালোচনার পরিধি
- GA ঘোষণা, লিঙ্ক করা Microsoft Learn নির্দেশিকা এবং upstream নমুনা কনফিগারেশনের ভিত্তিতে। Azure provisioning, deployment, model invocation বা evaluation সরাসরি করা হয়নি।
- বান্ডলের GA হওয়ার অর্থ এই নয় যে প্রতিটি ঐচ্ছিক বৈশিষ্ট্য, স্বতন্ত্র extension বা SDK-ও GA; কিংবা উদাহরণগুলো production ব্যবহারের জন্য প্রত্যয়িত।

### [v3.24.0]- 2026-11-04

#### সংশোধন করা হয়েছে
- ইংরেজি কোর্স নেভিগেশন, স্থানান্তরিত পৃষ্ঠার path, অনুপস্থিত anchor এবং পুরোনো বাহ্যিক রেফারেন্স মেরামত করা হয়েছে; এর মধ্যে Chapter 2-এর production AI guide-এর লিঙ্কও রয়েছে।
- প্রকাশিত AZD 1.37.2, agents 1.0.0-beta.23 এবং evaluations 1.0.0-beta.2-এর সঙ্গে বর্তমান নির্দেশিকা পর্যালোচনা করা হয়েছে। পৃথক `azd ai eval` workflow ও optimization configuration migration নথিভুক্ত করা হয়েছে।
- অসমর্থিত CLI flag, authentication-এর সীমা, plaintext environment/secret নির্দেশিকা, infrastructure update, model configuration এবং ধ্বংসাত্মক recovery উদাহরণ সংশোধন করা হয়েছে।
- বর্তমান AI Agents নমুনা অনুযায়ী কর্মশালা হালনাগাদ করা হয়েছে; এতে প্রকৃত hook, configuration input, evaluation test, red-teaming-এর প্রবেশপথ এবং observability অন্তর্ভুক্ত।
- উদাহরণ বাস্তবায়নসংক্রান্ত দাবি সংশোধন করা হয়েছে এবং সংশ্লিষ্ট অ্যাপ্লিকেশন/infrastructure/configuration-এর সমস্যাগুলো মেরামত করা হয়েছে। রিটেইল আর্কিটেকচার উপকরণকে সম্পূর্ণ কার্যকর অ্যাপ্লিকেশন থেকে স্পষ্টভাবে আলাদা করা হয়েছে।
- CodeQL language matrix পুনঃস্থাপন করা হয়েছে, dev container-এর জন্য সমর্থিত Node.js 24 নির্বাচন করা হয়েছে এবং সেটআপ validator-গুলোকে ব্যর্থ version command জানাতে ব্যবস্থা করা হয়েছে।

#### যোগ করা হয়েছে
- শুধু ইংরেজি অফলাইন লিঙ্ক/anchor checker, regression test এবং এমন একটি documentation workflow যা strict mode-এ কর্মশালাও build করে। তৈরি করা অনুবাদ ও অনূদিত image বাদ রাখা হয়েছে।

#### যাচাইয়ের পরিধি
- Source, syntax, configuration, স্থানীয় আচরণ এবং network-link যাচাই থেকে সরাসরি Azure-এ deploy করার সক্ষমতা, quota, RBAC, আঞ্চলিক model-এর প্রাপ্যতা, billing, security compliance বা production-readiness প্রমাণিত হয় না।
- নিচের পুরোনো এন্ট্রিগুলো ঐতিহাসিক রেকর্ড, বর্তমান command বা release নির্দেশনা নয়।

### [v3.23.0] - 2026-07-13

#### AZD 1.27.1 রিফ্রেশ: সংস্করণের হালনাগাদ
**এই সংস্করণে কোর্সটি পুনরায় যাচাই করা হয়েছে `azd` `1.27.1` (জুলাই ২০২৬-এর সর্বশেষ স্থিতিশীল রিলিজ) এবং বর্তমান preview AI agent extension-এর সঙ্গে `azure.ai.agents` `1.0.0-beta.5`; 1.26.0, 1.27.0 এবং 1.27.1 রিলিজের পর প্রতিটি "validated against" ব্যানার হালনাগাদ করা হয়েছে.**

#### পরিবর্তন
- **✅ যাচাইয়ের ভিত্তি হালনাগাদ** থেকে `azd 1.25.6` (জুন ২০২৬) থেকে `azd 1.27.1` (জুলাই ২০২৬) মূল README, সব অধ্যায়ের README, Chapter 1-এর dev-container পাঠে (নির্দিষ্ট সংস্করণযুক্ত উদাহরণসহ)Chapter 4-এর custom-template পাঠ, Chapter 5-এর multi-agent পাঠ এবং কর্মশালার ডকুমেন্টেশন জুড়ে
- **🤖 Chapter 2-এর ভিত্তি হালনাগাদ** থেকে `azd 1.23.12` (মার্চ ২০২৬) থেকে `azd 1.27.1` জুড়ে `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`এবং `microsoft-foundry-integration.md`; যাচাইকরণ-নোটের তারিখ 2026-07-13-এ হালনাগাদ করা হয়েছে
- **🧩 AI agent extension-এর সংস্করণ বাড়ানো হয়েছে** থেকে `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` বর্তমান সংস্করণে `1.0.0-beta.5` Chapter 2 README-তে এবং `agents.md`
- **🧪 কর্মশালার যাচাইকরণ উদাহরণের** (`azd version` আউটপুট) হালনাগাদ করা হয়েছে `1.27.1`

#### প্রাসঙ্গিক azd রিলিজের নোট (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** Flex Consumption-এ Azure Functions-এর জন্য Go সমর্থন, `azd config sub-filter` প্রতি-tenant subscription filter, স্বয়ংসম্পূর্ণ extension bundle (`azd x pack --bundle`)এবং `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** Model Azure AI Foundry project/সরাসরি agents-কে `azure.yaml` (Bicep-বিহীন/Terraform-বিহীন init)App Service-এর জন্য container deployment সমর্থন (`host: appservice` + `language: docker`)সরাসরি `-s/--source` জন্য `azd extension` command, এবং `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` flag, যার মাধ্যমে `azd extension install`অবচয়িত model-গুলো catalog থেকে বাদ/quota prompt-এ ডিফল্টভাবে, এবং বেশ কিছু bug fix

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

#### নতুনদের জন্য ঘাটতি পূরণ #2: Template Authoring, Dev Containers, Pulumi, Azure DevOps, Service Principals এবং আরও অনেক কিছু
**এই সংস্করণে azd-coverage বিশ্লেষণে উঠে আসা বাকি মধ্যবর্তী স্তরের ঘাটতিগুলো পূরণ করা হয়েছে: নিজের template তৈরি ও প্রকাশ, পুনরুৎপাদনযোগ্য dev-container/Codespaces environment, Pulumi infrastructure provider, Azure DevOps CI/CD নির্দেশিকা, service-principal authentication, host নির্বাচন নির্দেশিকা (AKS/Spring Apps), `azd restore`/`azd package` ব্যাখ্যা, hook-এর error handling এবং দলীয়/ভাগ করা environment ব্যবহারের অনুশীলন.**

#### যোগ করা হয়েছে
- **🧱 Chapter 4-এর নতুন পাঠ** `docs/chapter-04-infrastructure/custom-templates.md` — নিজের azd template তৈরি: প্রয়োজনীয় কাঠামো (`azure.yaml`, `infra/`, `src/`); `metadata.template` field, `uniqueString()` resource token এবং `azd-env-name` tag দিয়ে infrastructure-এর parameter নির্ধারণ, `azd init --template <local-path>`স্থানীয়ভাবে পরীক্ষা, GitHub-এ প্রকাশ এবং Awesome AZD gallery-তে জমা দেওয়া
- **📦 Chapter 1-এর নতুন পাঠ** `docs/chapter-01-foundation/dev-containers.md` — Dev Containers ও GitHub Codespaces দিয়ে পুনরুৎপাদনযোগ্য azd environment: একটি ন্যূনতম `.devcontainer/devcontainer.json` সরকারি `ghcr.io/azure/azure-dev/azd` feature ব্যবহার করে, ভাষাভিত্তিক feature, `docker-in-docker` container host-এর জন্য `azd auth login --use-device-code` দূরবর্তী sign-in-এর জন্য
- **🧩 azd-এর সঙ্গে Pulumi** বিভাগটি `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`-তে, Pulumi folder বিন্যাস, azd environment-এর সঙ্গে map করা stack, প্রয়োজনীয় output/tagging এবং একই `azd up` / `azd down` workflow
- **🎯 host নির্বাচন নির্দেশিকা** এ `docs/chapter-04-infrastructure/provisioning.md` — এর সহজবোধ্য তুলনা `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`এবং `springapp`কখন AKS বা Azure Spring Apps বেছে নিতে হবে তার নির্দেশনা
- **🛠️ Azure DevOps CI/CD নির্দেশিকা** এ `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`, workload identity federation-সহ service connection (OIDC), তৈরি করা `azure-dev.yml`এবং variable group সেটআপ
- **🔑 Service Principal (প্যাটার্ন 4)** যোগ করা হয়েছে `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`-তে, অননুমোদিত `azd auth login` client secret বনাম federated/OIDC credential, কখন ব্যবহার করবেন এবং নিরাপদ credential সংরক্ষণ
- **🪝 Hook-এর error handling** উপবিভাগটি `docs/chapter-04-infrastructure/deployment-guide.md` -তে—exit code এবং `set -e`, `continueOnError`; আলাদাভাবে `azd hooks run`দিয়ে hook পরীক্ষা, OS-নির্দিষ্ট shell এবং `--debug`
- **👥 দলীয় / ভাগ করা environment** বিভাগটি `docs/chapter-03-configuration/configuration.md` -তে—কী থাকে `.azure/`-এ, কোন বিষয় gitignore করতে হবে, প্রতি-ডেভেলপারের environment, `azd env list`/`select`এবং CI-তে environment-এর মান সরবরাহ করা/CD
- **🧰 `azd restore` এবং বিস্তারিত `azd package`** ব্যাখ্যা `resources/cheat-sheet.md` — নির্ভরতা পুনরুদ্ধার করে এবং স্থাপন না করেই স্থাপনযোগ্য আর্টিফ্যাক্ট তৈরি করা

#### পরিবর্তিত
- **🧭 অধ্যায় ৪-এর পাঠের সারণি** নতুন “নিজস্ব টেমপ্লেট তৈরি” পাঠটি অন্তর্ভুক্ত করতে হালনাগাদ করা হয়েছে (পাঠ ৩)
- **🧭 অধ্যায় ১-এর পাঠের সারণি** নতুন “Dev Containers ও Codespaces” পাঠটি অন্তর্ভুক্ত করতে হালনাগাদ করা হয়েছে (পাঠ ৫); এর মধ্যে নেভিগেশন ফুটার সংযুক্ত করা হয়েছে `bring-your-own-app.md` এবং `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### শুরুকারীদের জন্য ঘাটতি পূরণ: হাতে-কলমে মাল্টি-এজেন্ট পাঠ, “নিজের অ্যাপ আনুন,” Terraform এবং CI/CD ধাপে ধাপে নির্দেশিকা
**শুরুকারীদের জন্য একটি সম্পূর্ণ নির্দেশিকার সবচেয়ে বড় ঘাটতিগুলো পূরণ করতে এই সংস্করণে দুটি নতুন হাতে-কলমে পাঠ যোগ করা হয়েছে (স্থাপনযোগ্য মাল্টি-এজেন্ট নির্দেশিকা এবং বিদ্যমান অ্যাপে azd যোগ করা), হুক পরিচিতি যা নতুনদের জন্য সহজবোধ্য, azd-সহ Terraform বিভাগ, ধাপে ধাপে GitHub Actions পাইপলাইন নির্দেশিকা, নতুন প্রিভিউ এক্সটেনশনগুলোর ব্যাখ্যা এবং স্থাপন যাচাইয়ের সুস্পষ্ট চেকলিস্ট.**

#### যোগ করা হয়েছে
- **🤝 নতুন অধ্যায় ৫-এর পাঠ** `docs/chapter-05-multi-agent/multi-agent-basics.md` — সম্পূর্ণ হাতে-কলমে, স্থাপনযোগ্য দুই-এজেন্ট নির্দেশিকা (অর্কেস্ট্রেটর + বিশেষজ্ঞ এজেন্ট) একটি বাস্তব টেমপ্লেট ব্যবহার করে (`contoso-creative-writer`), মাল্টি-এজেন্ট কখন ব্যবহার করতে হবে, `azd up` কর্মপ্রবাহ, স্থাপন করা রিসোর্স বোঝা, এজেন্টগুলোর মধ্যে ট্রেসিং, কাস্টমাইজেশন এবং পরিষ্কার করা নিয়ে
- **📦 নতুন অধ্যায় ১-এর পাঠ** `docs/chapter-01-foundation/bring-your-own-app.md` — কীভাবে বিদ্যমান প্রকল্পে azd যোগ করবেন, যেখানে ব্যবহার করা হয়েছে `azd init` (“বর্তমান ডিরেক্টরির কোড ব্যবহার করুন”), বোঝা `azure.yaml` এবং `infra/`, `azd infra generate`, হোস্ট শনাক্তকরণ এবং এর মাধ্যমে স্থাপন `azd up`
- **🌐 azd-সহ Terraform** বিভাগ যোগ করা হয়েছে `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` কনফিগারেশন, `.tf` ফোল্ডার বিন্যাস, প্রয়োজনীয় `AZURE_*` আউটপুট এবং `azd-env-name` ট্যাগিং, পাশাপাশি অভিন্ন `azd up` / `azd down` কর্মপ্রবাহ (যে ঘাটতিতে Terraform সমর্থনের দাবি করা হলেও শুধু Bicep দেখানো হয়েছিল, তা পূরণ করে)
- **⚙️ ধাপে ধাপে GitHub Actions নির্দেশিকা** -এ `docs/chapter-08-production/production-ai-practices.md` — GitHub রিপোজিটরি থেকে স্বয়ংক্রিয় স্থাপন পর্যন্ত: `azd pipeline config`, OIDC ফেডারেটেড ক্রেডেনশিয়াল (সংরক্ষিত কোনো সিক্রেট ছাড়াই), তৈরি করা `azure-dev.yml`, এবং সিক্রেট বনাম ভ্যারিয়েবলবিষয়ক নির্দেশনা
- **🪝 “হুক সম্পর্কে নতুন?” পরিচিতি** -এ `docs/chapter-04-infrastructure/deployment-guide.md` — হুক কী, হুক-পর্যায়ের সারণি, প্রথম একটি ন্যূনতম হুক এবং হাতে হুক চালানো সম্পর্কে `azd hooks run`
- **✅ "আপনার স্থাপন যাচাই করুন” চেকলিস্ট** ধাপ ৫-এ যোগ করা হয়েছে `docs/chapter-01-foundation/first-project.md` — স্মোক টেস্ট, হেলথ-এন্ডপয়েন্ট পরীক্ষা এবং সাফল্যের সুস্পষ্ট মানদণ্ড
- **🧩 নতুন প্রিভিউ এক্সটেনশনগুলোর ব্যাখ্যা** `azure.ai.skills` এবং `azure.ai.connections` (এগুলো কী এবং কখন ব্যবহার করবেন) -এ `docs/chapter-08-production/production-ai-practices.md`

#### পরিবর্তিত
- **🧭 অধ্যায় ৫-এর পাঠের সারণি** সংশোধন করা হয়েছে: `multi-agent-basics.md` এখন পাঠ ১ (একমাত্র সম্পূর্ণ হাতে-কলমে পাঠ)— পাঠ ২ যে অধ্যায় ৬-এ রয়েছে এবং Retail পরিস্থিতিটি এক-কমান্ডের টেমপ্লেট নয়, বরং একটি আর্কিটেকচার ব্লুপ্রিন্ট—তা স্পষ্টভাবে উল্লেখ করা হয়েছে
- **🧭 অধ্যায় ১-এর পাঠের সারণি** এখন নতুন “নিজের অ্যাপ আনুন” পাঠটি অন্তর্ভুক্ত করেছে (পাঠ ৪)
- **🔗 নেভিগেশন ফুটার** হালনাগাদ করা হয়েছে: `first-project.md` এখন পরবর্তী লিংক করে `bring-your-own-app.md`

#### সংশোধন করা হয়েছে
- **🧱 “দাবি করা হলেও অনুপস্থিত” Terraform ঘাটতি পূরণ করা হয়েছে** — কোর্সে আগে Terraform সমর্থনের উল্লেখ ছিল, কিন্তু তা দেখানো হয়নি
- **🔀 অধ্যায় ৫-এর বিভ্রান্তিকর ক্রস-লিংক সংশোধন করা হয়েছে** যেগুলোতে মনে হতো পূর্ণাঙ্গ মাল্টি-এজেন্ট বাস্তবায়ন আছে, অথচ ছিল শুধু একটি আর্কিটেকচার ব্লুপ্রিন্ট

#### হালনাগাদ করা ফাইল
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

#### AZD 1.25.6 হালনাগাদ, সম্পূর্ণ এজেন্ট লাইফসাইকেল কমান্ড এবং Aspire-এর নতুন নামকরণ
**এই সংস্করণে কোর্সটি পুনরায় যাচাই করা হয়েছে `azd` `1.25.6` (জুন ২০২৬) এবং `azure.ai.agents` `0.1.40-preview` এক্সটেনশনের বিপরীতে; AI নির্দেশনাকে “একটি এজেন্টের কাঠামো তৈরি” থেকে সম্পূর্ণ এজেন্ট লাইফসাইকেলে বিস্তৃত করা হয়েছে (পরীক্ষা → মূল্যায়ন → অপ্টিমাইজ → পরিদর্শন → মুছে ফেলা), নতুন `azure.ai.skills` এবং `azure.ai.connections` প্রিভিউ এক্সটেনশনগুলোর কথা তুলে ধরা হয়েছে এবং “.NET Aspire” → “Aspire” পণ্য-নাম পরিবর্তনের উল্লেখ করা হয়েছে.**

#### যোগ করা হয়েছে
- **🔁 সম্পূর্ণ এজেন্ট লাইফসাইকেল অন্তর্ভুক্তি** ডকুমেন্টেশনজুড়ে নতুনদের ও AI ইঞ্জিনিয়ারদের জন্য:
  - `docs/chapter-01-foundation/azd-basics.md` — লাইফসাইকেল সারণি (কাঠামো তৈরি → পরীক্ষা → পরিমাপ → উন্নতি → পরিদর্শন → পরিষ্কার করা) এক্সটেনশন ও AI কমান্ড বিভাগে যোগ করা হয়েছে
  - `docs/chapter-08-production/production-ai-practices.md` — “এজেন্ট লাইফসাইকেল পরিচালনা” নামে নতুন বিভাগ, যেখানে রয়েছে `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, এবং `delete --force`
  - `resources/cheat-sheet.md` — AI এজেন্ট কমান্ডের বিস্তৃত তালিকা, যেখানে রয়েছে `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`, এবং `delete --force`
- **🧩 নতুন প্রিভিউ এক্সটেনশন** নথিভুক্ত করা হয়েছে: `azure.ai.skills` (পুনর্ব্যবহারযোগ্য এজেন্ট দক্ষতা) এবং `azure.ai.connections` (Foundry সংযোগ) এক্সটেনশন সারণি ও চিটশিটে যোগ করা হয়েছে
- **⏱️ প্রতিক্রিয়ার সময়বিষয়ক নির্দেশনা** — `azd ai agent invoke` উদাহরণে এখন উল্লেখ করা হয়েছে যে এটি মোট ল্যাটেন্সি এবং প্রথম বাইট আসতে লাগা সময় দেখায়
- **📌 সংস্করণ ব্যানার** মূল README-তে, যা শিক্ষার্থীদের নির্দেশ করে `azd version` এবং `azd upgrade`

#### পরিবর্তিত
- **✅ যাচাইয়ের ভিত্তিমাত্রা হালনাগাদ করা হয়েছে** থেকে `azd 1.23.12` (মার্চ ২০২৬) থেকে `azd 1.25.6` (জুন ২০২৬) সব অধ্যায়ের README এবং কর্মশালার নথিতে
- **🤖 অধ্যায় ২-এর এক্সটেনশন-সংক্রান্ত নোট** থেকে হালনাগাদ করা হয়েছে `azure.ai.agents` `0.1.18-preview` পর্যন্ত `0.1.40-preview`
- **🧪 কর্মশালার যাচাইকরণ উদাহরণের** (`azd version` আউটপুট) হালনাগাদ করে করা হয়েছে `1.25.6`
- **🧭 README-এর “আজ azd-তে নতুন কী” অংশ"** সম্পূর্ণ এজেন্ট লাইফসাইকেল, নতুন AI এক্সটেনশন এবং সাম্প্রতিক ব্যবহার-সহজতাকারী সংশোধনগুলো তুলে ধরতে হালনাগাদ করা হয়েছে (`azd init` আইডেমপোটেন্সি, `azd auth login` পুরোনো টোকেন মুছে ফেলা, `azd tool` প্রথমবারের প্রম্পট)
- **📖 অধ্যায় ২-এর agents.md (বিকল্প ৪)** এখন শিক্ষার্থীদের স্থাপনের পরের লাইফসাইকেল কমান্ডগুলোর দিকে নির্দেশ করে, শুধু `azd up`

#### সংশোধন করা হয়েছে
- **🏷️ পণ্যের নামকরণ** — Aspire-এর নাম পরিবর্তন সম্পর্কে একটি নোট যোগ করা হয়েছে (“.NET Aspire” এখন শুধু “Aspire”); azd-এর Aspire সমর্থনে কোনো পরিবর্তন নেই
- **🔎 লাইভ রিলিজ যাচাই** Azure Developer CLI-এর রিলিজ ফিডের সঙ্গে মিলিয়ে নিশ্চিত করা হয়েছে: স্থিতিশীল CLI `1.25.6` (2026-06-12) এবং `azure.ai.agents` `0.1.40-preview` (2026-06-15)

#### হালনাগাদ করা ফাইল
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

#### শুরুকারীদের অনবোর্ডিং স্পষ্টীকরণ, সেটআপ যাচাই এবং AZD কমান্ডের চূড়ান্ত পরিচ্ছন্নতা
**এই সংস্করণে AZD 1.23 যাচাইয়ের পর নতুনদের জন্য ডকুমেন্টেশন পর্যালোচনা করা হয়েছে: AZD-কে অগ্রাধিকার দিয়ে প্রমাণীকরণ নির্দেশনা স্পষ্ট করা হয়েছে, স্থানীয় সেটআপ যাচাইয়ের স্ক্রিপ্ট যোগ করা হয়েছে, লাইভ AZD CLI-এর বিপরীতে গুরুত্বপূর্ণ কমান্ড যাচাই করা হয়েছে এবং চেঞ্জলগের বাইরে ইংরেজি উৎসে থাকা শেষ পুরোনো কমান্ড-উল্লেখগুলো সরানো হয়েছে.**

#### যোগ করা হয়েছে
- **🧪 শুরুকারীদের সেটআপ যাচাইয়ের স্ক্রিপ্ট** সহ `validate-setup.ps1` এবং `validate-setup.sh` যাতে শিক্ষার্থীরা অধ্যায় ১ শুরু করার আগে প্রয়োজনীয় টুল আছে কি না নিশ্চিত করতে পারেন
- **✅ শুরুতেই সেটআপ যাচাইয়ের ধাপ** মূল README এবং অধ্যায় ১-এর README-তে, যাতে `azd up`

#### শুরু করার আগেই অনুপস্থিত পূর্বশর্তগুলো ধরা পড়ে
- **🔐 পরিবর্তিত** শুরুকারীদের জন্য প্রমাণীকরণ নির্দেশনা `azd auth login` এখন ধারাবাহিকভাবে `az login` -কে AZD কর্মপ্রবাহের প্রধান পদ্ধতি হিসেবে বিবেচনা করে, আর
- **📚 ঐচ্ছিক হিসেবে উল্লেখ করে—যদি না সরাসরি Azure CLI কমান্ড ব্যবহার করা হয়** অধ্যায় ১-এর অনবোর্ডিং প্রবাহ
- **🛠এখন ইনস্টলেশন, প্রমাণীকরণ এবং প্রথম স্থাপনের ধাপগুলোর আগে শিক্ষার্থীদের স্থানীয় সেটআপ যাচাই করতে বলে** ️ যাচাইকারীর বার্তা
- **📖 এখন AZD-শুধু শুরুকারী পথের জন্য বাধ্যতামূলক প্রয়োজনীয়তা ও ঐচ্ছিক Azure CLI সতর্কবার্তাগুলো স্পষ্টভাবে আলাদা করে** কনফিগারেশন, সমস্যা সমাধান এবং উদাহরণবিষয়ক নথি

#### এখন যেখানে আগে কোনো প্রসঙ্গ ছাড়াই উভয়টি উপস্থাপন করা হয়েছিল, সেখানে প্রয়োজনীয় AZD প্রমাণীকরণ ও ঐচ্ছিক Azure CLI সাইন-ইন-এর মধ্যে পার্থক্য স্পষ্ট করে
- **📋 সংশোধন করা হয়েছে** ইংরেজি উৎসে থাকা অবশিষ্ট কমান্ড-উল্লেখ `azd config show` বর্তমান AZD রূপে হালনাগাদ করা হয়েছে, যার মধ্যে রয়েছে `azd monitor --overview` চিটশিটে এবং
- **🧭 যেখানে Azure Portal-এর সারসংক্ষেপ নির্দেশনা উদ্দেশ্য ছিল** অধ্যায় ১-এ নতুনদের জন্য করা দাবিগুলো
- **🔎 সব টেমপ্লেট ও Azure রিসোর্সে ত্রুটিমুক্ত কাজ বা রোলব্যাকের নিশ্চয়তা অতিরঞ্জিতভাবে না দিতে নরম করা হয়েছে** লাইভ CLI যাচাই `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`এগুলোর বর্তমান সমর্থন নিশ্চিত করেছে `azd down --force --purge`

#### , এবং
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
**এই সংস্করণে ডকুমেন্টেশন যাচাই করা হয়েছে `azd` `1.23.12`এর বিপরীতে.**

#### , পুরোনো AZD কমান্ডের উদাহরণ হালনাগাদ করা হয়েছে, AI মডেলবিষয়ক নির্দেশনা বর্তমান ডিফল্ট অনুযায়ী নতুন করে সাজানো হয়েছে এবং কর্মশালার নির্দেশনা GitHub Codespaces-এর বাইরেও বিস্তৃত করে dev container ও স্থানীয় ক্লোন সমর্থন করা হয়েছে
- **✅ যোগ করা হয়েছে** মূল অধ্যায়গুলো এবং কর্মশালার নথিতে যাচাই-সংক্রান্ত নোট
- **⏱যাতে নতুন বা পুরোনো CLI বিল্ড ব্যবহারকারী শিক্ষার্থীরা পরীক্ষিত AZD ভিত্তিমাত্রাটি স্পষ্টভাবে জানতে পারেন** ️ স্থাপনে সময়সীমা-সংক্রান্ত নির্দেশনা `azd deploy --timeout 1800`
- **🔎 ব্যবহার করে দীর্ঘ সময় ধরে চলা AI অ্যাপ স্থাপনের জন্য** এক্সটেনশন পরিদর্শনের ধাপ `azd extension show azure.ai.agents` সহ
- **🌐 AI কর্মপ্রবাহের নথিতে** কর্মশালার পরিবেশবিষয়ক আরও বিস্তৃত নির্দেশনা

#### যেখানে MkDocs-সহ GitHub Codespaces, dev container এবং স্থানীয় ক্লোন অন্তর্ভুক্ত
- **📚 পরিবর্তিত** অধ্যায়ের ভূমিকা README-গুলো `azd 1.23.12` এখন ধারাবাহিকভাবে উল্লেখ করে যে যাচাই করা হয়েছে
- **🛠ফাউন্ডেশন, কনফিগারেশন, অবকাঠামো, মাল্টি-এজেন্ট, স্থাপনের পূর্বপ্রস্তুতি, সমস্যা সমাধান এবং প্রোডাকশন বিভাগজুড়ে** ️ AZD কমান্ডের উল্লেখ
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` নথিজুড়ে বর্তমান রূপে হালনাগাদ করা হয়েছে: `azd env get-value(s)` অথবা
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` প্রসঙ্গ অনুযায়ী
- **🧪 যেখানে Application Insights-এর সারসংক্ষেপ উদ্দেশ্য ছিল** প্রিভিউ সরবরাহের উদাহরণ `azd provision --preview` বর্তমানে সমর্থিত ব্যবহার অনুযায়ী সরল করা হয়েছে, যেমন `azd provision --preview -e production`
- **🧭 এবং** কর্মশালার প্রবাহ
- **🔐 হালনাগাদ করা হয়েছে, যাতে শিক্ষার্থীরা শুধু Codespaces-এ চালানো হবে ধরে না নিয়ে Codespaces, dev container বা স্থানীয় ক্লোনে ল্যাব সম্পন্ন করতে পারেন** প্রমাণীকরণ নির্দেশনা `azd auth login` এখন AZD কর্মপ্রবাহের জন্য অগ্রাধিকার দেয় `az login` ; সরাসরি Azure CLI কমান্ড ব্যবহার করলে এটিকে ঐচ্ছিক হিসেবে দেখানো হয়েছে

#### সংশোধন করা হয়েছে
- **🪟 Windows ইনস্টলেশন কমান্ড** বর্তমান অনুযায়ী একরূপ করা হয়েছে `winget` ইনস্টলেশন নির্দেশিকায় প্যাকেজের বড়-ছোট অক্ষরের বিন্যাস
- **🐧 Linux ইনস্টলেশন নির্দেশনা** অসমর্থিত ডিস্ট্রো-নির্দিষ্ট `azd` প্যাকেজ ম্যানেজারের নির্দেশনা এড়িয়ে, প্রয়োজনমতো রিলিজ অ্যাসেটের দিকে নির্দেশ করার জন্য সংশোধন করা হয়েছে
- **📦 AI মডেলের উদাহরণ** পুরোনো ডিফল্ট যেমন `gpt-35-turbo` এবং `text-embedding-ada-002` বর্তমান উদাহরণ যেমন `gpt-4.1-mini`, `gpt-4.1`, এবং `text-embedding-3-large`
- **📋 ডিপ্লয়মেন্ট ও ডায়াগনস্টিকসের কোড স্নিপেট** লগ, স্ক্রিপ্ট এবং সমস্যা সমাধানের ধাপে বর্তমান পরিবেশ ও স্ট্যাটাস কমান্ড ব্যবহার করার জন্য সংশোধন করা হয়েছে
- **⚙GitHub Actions নির্দেশিকা** থেকে `Azure/setup-azd@v1.0.0` এতে হালনাগাদ করা হয়েছে `Azure/setup-azd@v2`
- **🤖 MCP/Copilot সম্মতি নির্দেশিকা** থেকে `azd mcp consent` এতে হালনাগাদ করা হয়েছে `azd copilot consent list`

#### উন্নত
- **🧠 AI অধ্যায়ের নির্দেশিকা** এখন প্রিভিউ-নির্ভর `azd ai` আচরণ, টেন্যান্ট-নির্দিষ্ট লগইন, বর্তমান এক্সটেনশন ব্যবহার এবং হালনাগাদ মডেল ডিপ্লয়মেন্টের সুপারিশ আরও ভালোভাবে ব্যাখ্যা করে
- **🧪 কর্মশালার নির্দেশনা** এখন হাতে-কলমে ল্যাবের জন্য আরও বাস্তবসম্মত সংস্করণের উদাহরণ এবং পরিবেশ সেটআপের আরও স্পষ্ট ভাষা ব্যবহার করে
- **📈 প্রোডাকশন ও সমস্যা সমাধানের ডকুমেন্টেশন** এখন বর্তমান মনিটরিং, ফলব্যাক মডেল এবং খরচের স্তরের উদাহরণের সঙ্গে আরও ভালোভাবে সামঞ্জস্যপূর্ণ

#### হালনাগাদ করা ফাইলসমূহ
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

#### AZD AI CLI কমান্ড, কনটেন্ট যাচাইকরণ ও টেমপ্লেট সম্প্রসারণ
**এই সংস্করণে যোগ করা হয়েছে `azd ai`, `azd extension`, এবং `azd mcp` AI-সম্পর্কিত সব অধ্যায়ে কমান্ড কভারেজ, agents.md-এ ভাঙা লিংক ও অবচিত কোডের সংশোধন, চিট শিটের হালনাগাদ এবং যাচাইকৃত বর্ণনা ও নতুন Azure AI AZD টেমপ্লেটসহ Example Templates অংশের ব্যাপক সংস্কার.**

#### যোগ করা হয়েছে
- **🤖 AZD AI CLI-এর কভারেজ** ৭টি ফাইলজুড়ে (আগে শুধু অধ্যায় ৮-এ ছিল):
  - `docs/chapter-01-foundation/azd-basics.md` — নতুন "Extensions and AI Commands" বিভাগে পরিচিতি দেওয়া হয়েছে `azd extension`, `azd ai agent init`, এবং `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` — বিকল্প ৪: `azd ai agent init` তুলনামূলক সারণিসহ (টেমপ্লেট বনাম ম্যানিফেস্ট পদ্ধতি)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` — "AZD Extensions for Foundry" এবং "Agent-First Deployment" উপবিভাগ
  - `docs/chapter-05-multi-agent/README.md` — দ্রুত শুরুতে এখন টেমপ্লেট ও ম্যানিফেস্ট-ভিত্তিক—দুই ধরনের ডিপ্লয়মেন্ট পদ্ধতিই দেখানো হয়েছে
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — ডিপ্লয় বিভাগে এখন অন্তর্ভুক্ত রয়েছে `azd ai agent init` বিকল্প
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` — "AZD AI Extension Commands for Diagnostics" উপবিভাগ
  - `resources/cheat-sheet.md` — নতুন "AI & Extensions Commands" বিভাগে অন্তর্ভুক্ত রয়েছে `azd extension`, `azd ai agent init`, `azd mcp`, এবং `azd infra generate`
- **📦 নতুন AZD AI উদাহরণ টেমপ্লেট** এতে `microsoft-foundry-integration.md`:
  - **azure-search-openai-demo-csharp** — Blazor WebAssembly, Semantic Kernel এবং ভয়েস চ্যাট সুবিধাসহ .NET RAG চ্যাট
  - **azure-search-openai-demo-java** — ACA-সহ Langchain4J ব্যবহার করে Java RAG চ্যাট/AKS ডিপ্লয়মেন্টের বিকল্প
  - **contoso-creative-writer** — Azure AI Agent Service, Bing Grounding এবং Prompty ব্যবহার করে বহু-এজেন্ট সৃজনশীল লেখার অ্যাপ
  - **serverless-chat-langchainjs** — Ollama-র স্থানীয় ডেভেলপমেন্ট সুবিধাসহ Azure Functions + LangChain.js + Cosmos DB ব্যবহার করে সার্ভারবিহীন RAG
  - **chat-with-your-data-solution-accelerator** — অ্যাডমিন পোর্টাল, Teams ইন্টিগ্রেশন এবং PostgreSQL-সহ এন্টারপ্রাইজ RAG অ্যাক্সিলারেটর/Cosmos DB-এর বিকল্প
  - **azure-ai-travel-agents** — .NET, Python, Java এবং TypeScript-এ সার্ভারসহ বহু-এজেন্ট MCP অর্কেস্ট্রেশনের রেফারেন্স অ্যাপ
  - **azd-ai-starter** — ন্যূনতম Azure AI অবকাঠামোর Bicep স্টার্টার টেমপ্লেট
  - **🔗 Awesome AZD AI গ্যালারির লিংক** — রেফারেন্স হিসেবে [awesome-azd AI গ্যালারি](https://azure.github.io/awesome-azd/?tags=ai) (৮০টিরও বেশি টেমপ্লেট)

#### সংশোধন করা হয়েছে
- **🔗 agents.md নেভিগেশন**: পূর্ববর্তী/পরবর্তী লিংকগুলো এখন অধ্যায় ২ README-এর পাঠের ক্রমের সঙ্গে মেলে (Microsoft Foundry ইন্টিগ্রেশন → এজেন্ট → AI মডেল ডিপ্লয়মেন্ট)
- **🔗 agents.md-এর ভাঙা লিংক**: `production-ai-practices.md` সংশোধন করে `../chapter-08-production/production-ai-practices.md` (৩টি ঘটনা)
- **📦 agents.md-এর অবচিত কোড**: প্রতিস্থাপন করা হয়েছে `opencensus` দিয়ে `azure-monitor-opentelemetry` + OpenTelemetry SDK
- **🐛 agents.md-এর অবৈধ API**: সরানো হয়েছে `max_tokens` থেকে `create_agent()` এতে `create_run()` হিসেবে `max_completion_tokens`
- **🔢 agents.md-এ টোকেন গণনা**: আনুমানিক `len//4` হিসাবের পরিবর্তে ব্যবহার করা হয়েছে `tiktoken.encoding_for_model()`
- **azure-search-openai-demo**: "Cognitive Search + App Service" থেকে "Azure AI Search + Azure Container Apps"-এ পরিষেবাগুলো সংশোধন করা হয়েছে (ডিফল্ট হোস্ট অক্টোবর ২০২৪-এ পরিবর্তিত হয়েছে)
- **contoso-chat**: রিপোজিটরির প্রকৃত শিরোনাম ও প্রযুক্তি স্ট্যাকের সঙ্গে মিল রেখে বর্ণনায় Azure AI Foundry + Prompty-এর উল্লেখ হালনাগাদ করা হয়েছে

#### সরানো হয়েছে
- **ai-document-processing**: অকার্যকর টেমপ্লেটের উল্লেখ সরানো হয়েছে (রিপোজিটরিটি AZD টেমপ্লেট হিসেবে সর্বসাধারণের জন্য উপলভ্য নয়)

#### উন্নত করা হয়েছে
- **📝 agents.md-এর অনুশীলনসমূহ**: অনুশীলন ১-এ এখন প্রত্যাশিত আউটপুট ও `azd monitor` ধাপ দেখানো হয়েছে; অনুশীলন ২-এ সম্পূর্ণ `FunctionTool` নিবন্ধন কোড রয়েছে; অনুশীলন ৩-এ অস্পষ্ট নির্দেশনার বদলে নির্দিষ্ট `prepdocs.py` কমান্ড দেওয়া হয়েছে
- **📚 agents.md-এর রিসোর্সসমূহ**: Azure AI Agent Service-এর বর্তমান ডকুমেন্টেশন ও দ্রুত শুরুর লিংক দিয়ে ডকুমেন্টেশনের লিংক হালনাগাদ করা হয়েছে
- **📋 agents.md-এর পরবর্তী ধাপের সারণি**: সম্পূর্ণ অধ্যায় কভারেজের জন্য AI Workshop Lab-এর লিংক যোগ করা হয়েছে

#### হালনাগাদ করা ফাইলসমূহ
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/coordination-patterns.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `resources/cheat-sheet.md`

---

### [v3.17.0] - 2026-02-05

#### কোর্স নেভিগেশনের উন্নয়ন
**এই সংস্করণে উন্নত সারণি বিন্যাসের মাধ্যমে README.md অধ্যায় নেভিগেশন আরও ভালো করা হয়েছে.**

#### পরিবর্তিত
- **কোর্স ম্যাপ সারণি**: সরাসরি পাঠের লিংক, সময়ের আনুমানিক হিসাব এবং জটিলতার রেটিং দিয়ে উন্নত করা হয়েছে
- **ফোল্ডার পরিষ্কারকরণ**: অপ্রয়োজনীয় পুরোনো ফোল্ডারগুলো সরানো হয়েছে (ডিপ্লয়মেন্ট/, শুরু করা/, প্রি-ডিপ্লয়মেন্ট/, সমস্যা সমাধান/)
- **লিংক যাচাইকরণ**: কোর্স ম্যাপ সারণির ২১টিরও বেশি অভ্যন্তরীণ লিংক যাচাই করা হয়েছে

### [v3.16.0] - 2026-02-05

#### পণ্যের নাম হালনাগাদ
**এই সংস্করণে পণ্যের উল্লেখগুলো Microsoft-এর বর্তমান ব্র্যান্ডিং অনুসারে হালনাগাদ করা হয়েছে.**

#### পরিবর্তিত
- **Microsoft Foundry → Microsoft Foundry**: অনুবাদবহির্ভূত ফাইলজুড়ে সব উল্লেখ হালনাগাদ করা হয়েছে
- **Azure AI Agent Service → Foundry Agents**: বর্তমান ব্র্যান্ডিং প্রতিফলিত করতে পরিষেবার নাম হালনাগাদ করা হয়েছে

#### হালনাগাদ করা ফাইলসমূহ
- `README.md` - কোর্সের মূল ল্যান্ডিং পৃষ্ঠা
- `changelog.md` - সংস্করণের ইতিহাস
- `course-outline.md` - কোর্সের কাঠামো
- `docs/chapter-02-ai-development/agents.md` - AI এজেন্ট নির্দেশিকা
- `examples/README.md` - উদাহরণ ডকুমেন্টেশন
- `workshop/README.md` - কর্মশালার ল্যান্ডিং পৃষ্ঠা
- `workshop/docs/index.md` - কর্মশালার সূচি
- `workshop/docs/instructions/*.md` - কর্মশালার সব নির্দেশনা ফাইল

---

### [v3.15.0] - 2026-02-05

#### রিপোজিটরির বড় ধরনের পুনর্গঠন: অধ্যায়ভিত্তিক ফোল্ডারের নাম
**আরও স্পষ্ট নেভিগেশনের জন্য এই সংস্করণে ডকুমেন্টেশনকে নির্দিষ্ট অধ্যায়ের ফোল্ডারে সাজানো হয়েছে.**

#### ফোল্ডারের নাম পরিবর্তন
পুরোনো ফোল্ডারগুলোর পরিবর্তে অধ্যায় নম্বরযুক্ত ফোল্ডার ব্যবহার করা হয়েছে:
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- নতুন যোগ করা হয়েছে: `docs/chapter-05-multi-agent/`

#### ফাইল স্থানান্তর
| ফাইল | থেকে | এতে |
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
| সমস্যা সমাধানের সব ফাইল | troubleshooting/ | chapter-07-troubleshooting/ |

#### যোগ করা হয়েছে
- **📚 অধ্যায়ের README ফাইল**: প্রতিটি অধ্যায়ের ফোল্ডারে README.md তৈরি করা হয়েছে, যাতে রয়েছে:
  - শেখার উদ্দেশ্য ও সময়কাল
  - বর্ণনাসহ পাঠের সারণি
  - দ্রুত শুরুর কমান্ড
  - অন্যান্য অধ্যায়ে যাওয়ার নেভিগেশন

#### পরিবর্তিত
- **🔗 সব অভ্যন্তরীণ লিংক হালনাগাদ করা হয়েছে**: সমস্ত ডকুমেন্টেশন ফাইলে ৭৮টিরও বেশি পাথ হালনাগাদ করা হয়েছে
- **🗺মূল README.md**: নতুন অধ্যায় কাঠামো দিয়ে Course Map হালনাগাদ করা হয়েছে
- **📝 উদাহরণ/README.md**: অধ্যায়ের ফোল্ডারগুলোর ক্রস-রেফারেন্স হালনাগাদ করা হয়েছে

#### সরানো হয়েছে
- পুরোনো ফোল্ডার কাঠামো (getting-started/, microsoft-foundry/, deployment/, pre-deployment/, troubleshooting/, ai-foundry/)

---

### [v3.14.0] - 2026-02-05

#### রিপোজিটরি পুনর্গঠন: অধ্যায় নেভিগেশন
**এই সংস্করণে অধ্যায় নেভিগেশনের README ফাইল যোগ করা হয়েছে (v3.15.0-এ এর স্থলাভিষিক্ত হয়েছে).**

---

### [v3.13.0] - 2026-02-05

#### নতুন AI এজেন্ট নির্দেশিকা
**এই সংস্করণে Azure Developer CLI দিয়ে AI এজেন্ট ডিপ্লয় করার একটি পূর্ণাঙ্গ নির্দেশিকা যোগ করা হয়েছে.**

#### যোগ করা হয়েছে
- **🤖 ডকুমেন্টেশন/microsoft-foundry/agents.md**: যা নিয়ে পূর্ণাঙ্গ নির্দেশিকা:
  - AI এজেন্ট কী এবং চ্যাটবট থেকে কীভাবে আলাদা
  - এজেন্টের তিনটি দ্রুত-শুরুর টেমপ্লেট (Foundry Agents, Prompty, RAG)
  - এজেন্ট আর্কিটেকচারের ধরন (একক এজেন্ট, RAG, বহু-এজেন্ট)
  - টুল কনফিগারেশন ও কাস্টমাইজেশন
  - মনিটরিং ও মেট্রিক্স ট্র্যাকিং
  - খরচ-সংক্রান্ত বিবেচনা ও অপ্টিমাইজেশন
  - সাধারণ সমস্যা সমাধানের পরিস্থিতি
  - সাফল্যের মানদণ্ডসহ হাতে-কলমে তিনটি অনুশীলন

#### কনটেন্টের কাঠামো
- **ভূমিকা**: নতুনদের জন্য এজেন্টের ধারণা
- **দ্রুত শুরু**: এজেন্ট ডিপ্লয় করুন `azd init --template get-started-with-ai-agents`
- **আর্কিটেকচারের ধরন**: এজেন্টের ধরনগুলোর ভিজ্যুয়াল ডায়াগ্রাম
- **কনফিগারেশন**: টুল সেটআপ ও পরিবেশের ভেরিয়েবল
- **মনিটরিং**: Application Insights ইন্টিগ্রেশন
- **অনুশীলন**: ধাপে ধাপে হাতে-কলমে শেখা (প্রতিটি ২০–৪৫ মিনিট)

---

### [v3.12.0] - 2026-02-05

#### DevContainer পরিবেশের হালনাগাদ
**এই সংস্করণে AZD শেখার অভিজ্ঞতার জন্য ডেভেলপমেন্ট কনটেইনার কনফিগারেশন আধুনিক টুল ও উন্নত ডিফল্ট দিয়ে হালনাগাদ করা হয়েছে.**

#### পরিবর্তিত
- **🐳 বেস ইমেজ**: থেকে হালনাগাদ করা হয়েছে `python:3.12-bullseye` এতে `python:3.12-bookworm` (সর্বশেষ Debian স্থিতিশীল সংস্করণ)
- **📛 কনটেইনারের নাম**: স্পষ্টতার জন্য "Python 3" থেকে "AZD for Beginners" নামকরণ করা হয়েছে

#### যোগ করা হয়েছে
- **🔧 নতুন Dev Container বৈশিষ্ট্য**:
  - `azure-cli` Bicep সমর্থন সক্রিয়সহ
  - `node:20` (AZD টেমপ্লেটের জন্য LTS সংস্করণ)
  - `github-cli` টেমপ্লেট ব্যবস্থাপনার জন্য
  - `docker-in-docker` কনটেইনার অ্যাপ ডিপ্লয়মেন্টের জন্য

- **🔌 পোর্ট ফরওয়ার্ডিং**: সাধারণ ডেভেলপমেন্টের জন্য আগে থেকেই কনফিগার করা পোর্ট:
  - 8000 (MkDocs প্রিভিউ)
  - 3000 (ওয়েব অ্যাপ)
  - 5000 (Python Flask)
  - 8080 (API)

- **🧩 নতুন VS Code এক্সটেনশন**:
  - `ms-python.vscode-pylance` - উন্নত Python IntelliSense
  - `ms-azuretools.vscode-azurefunctions` - Azure Functions সমর্থন
  - `ms-azuretools.vscode-docker` - Docker সমর্থন
  - `ms-azuretools.vscode-bicep` - Bicep ভাষা সমর্থন
  - `ms-azure-devtools.azure-resource-groups` - Azure রিসোর্স ব্যবস্থাপনা
  - `yzhang.markdown-all-in-one` - Markdown সম্পাদনা
  - `DavidAnson.vscode-markdownlint` - Markdown লিন্টিং
  - `bierner.markdown-mermaid` - Mermaid ডায়াগ্রাম সমর্থন
  - `redhat.vscode-yaml` - YAML সমর্থন (azure.yaml-এর জন্য)
  - `eamodio.gitlens` - Git ভিজ্যুয়ালাইজেশন
  - `mhutchie.git-graph` - Git ইতিহাস

- **⚙️ VS Code সেটিংস**: Python ইন্টারপ্রেটার, সেভ করার সময় ফরম্যাটিং এবং অতিরিক্ত হোয়াইটস্পেস ছাঁটাইয়ের জন্য ডিফল্ট সেটিংস যোগ করা হয়েছে

- **📦 requirements-dev.txt আপডেট করা হয়েছে**:
  - MkDocs মিনিফাই প্লাগইন যোগ করা হয়েছে
  - কোডের গুণমান নিশ্চিত করতে pre-commit যোগ করা হয়েছে
  - Azure SDK প্যাকেজ যোগ করা হয়েছে (azure-identity, azure-mgmt-resource)

#### সংশোধন
- **পোস্ট-ক্রিয়েট কমান্ড**: কন্টেইনার চালু হওয়ার সময় এখন AZD এবং Azure CLI ইনস্টল করা আছে কি না যাচাই করা হয়

---

### [v3.11.0] - 2026-02-05

#### নতুনদের জন্য README-এর ব্যাপক পুনর্বিন্যাস
**এই সংস্করণে README.md-কে নতুনদের জন্য আরও সহজবোধ্য করা হয়েছে এবং AI ডেভেলপারদের জন্য প্রয়োজনীয় রিসোর্স যোগ করা হয়েছে.**

#### যোগ করা হয়েছে
- **🆚 Azure CLI বনাম AZD তুলনা**: বাস্তব উদাহরণসহ কখন কোন টুল ব্যবহার করতে হবে তার স্পষ্ট ব্যাখ্যা
- **🌟 Awesome AZD লিংক**: কমিউনিটি টেমপ্লেট গ্যালারি ও অবদান রাখার রিসোর্সের সরাসরি লিংক:
  - [Awesome AZD গ্যালারি](https://azure.github.io/awesome-azd/) - স্থাপন-প্রস্তুত ২০০টিরও বেশি টেমপ্লেট
  - [একটি টেমপ্লেট জমা দিন](https://github.com/Azure/awesome-azd/issues) - কমিউনিটির অবদান
- **🎯 দ্রুত শুরু করার নির্দেশিকা**: শুরু করার জন্য সরলীকৃত ৩ ধাপের বিভাগ (ইনস্টল → লগইন → স্থাপন)
- **📊 অভিজ্ঞতাভিত্তিক নেভিগেশন টেবিল**: ডেভেলপারের অভিজ্ঞতার ভিত্তিতে কোথা থেকে শুরু করবেন, সে বিষয়ে স্পষ্ট নির্দেশনা

#### পরিবর্তিত
- **README-এর কাঠামো**: ধাপে ধাপে তথ্য প্রকাশের জন্য পুনর্বিন্যস্ত করা হয়েছে—গুরুত্বপূর্ণ তথ্য আগে
- **ভূমিকা বিভাগ**: সম্পূর্ণ নতুনদের জন্য “The Magic of `azd up`” ব্যাখ্যা করে নতুন করে লেখা হয়েছে
- **পুনরাবৃত্ত বিষয়বস্তু বাদ**: সমস্যা সমাধানের পুনরাবৃত্ত বিভাগটি বাদ দেওয়া হয়েছে
- **সমস্যা সমাধানের কমান্ড**: সংশোধন করা হয়েছে `azd logs` বৈধ ব্যবহার করার রেফারেন্স `azd monitor --logs`

#### সংশোধন করা হয়েছে
- **🔐 প্রমাণীকরণ কমান্ড**: যোগ করা হয়েছে `azd auth login` এবং `azd auth logout` cheat-sheet.md-এ
- **অবৈধ কমান্ডের রেফারেন্স**: README-এর সমস্যা সমাধান বিভাগ থেকে অবশিষ্ট `azd logs` সরানো হয়েছে

#### নোট
- **পরিধি**: মূল README.md এবং রিসোর্সে পরিবর্তন প্রয়োগ করা হয়েছে/cheat-sheet.md
- **লক্ষ্যপাঠক**: বিশেষভাবে AZD-তে নতুন ডেভেলপারদের জন্য উন্নতিগুলো করা হয়েছে

---

### [v3.10.0] - 2026-02-05

#### Azure Developer CLI কমান্ডের নির্ভুলতা হালনাগাদ
**এই সংস্করণে ডকুমেন্টেশনজুড়ে অস্তিত্বহীন AZD কমান্ড সংশোধন করা হয়েছে, যাতে সব কোড উদাহরণে Azure Developer CLI-এর বৈধ সিনট্যাক্স ব্যবহৃত হয়.**

#### সংশোধন করা হয়েছে
- **🔧 অস্তিত্বহীন AZD কমান্ড অপসারণ**: অবৈধ কমান্ডগুলোর বিস্তৃত পর্যালোচনা ও সংশোধন:
  - `azd logs` (অস্তিত্ব নেই) → এর পরিবর্তে ব্যবহার করা হয়েছে `azd monitor --logs` অথবা Azure CLI-এর বিকল্প
  - `azd service` সাবকমান্ড (অস্তিত্ব নেই) → এর পরিবর্তে ব্যবহার করা হয়েছে `azd show` এবং Azure CLI
  - `azd infra import/export/validate` (অস্তিত্ব নেই) → সরানো হয়েছে অথবা বৈধ বিকল্প দিয়ে প্রতিস্থাপন করা হয়েছে
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` ফ্ল্যাগ (অস্তিত্ব নেই) → সরানো হয়েছে
  - `azd provision --what-if/--rollback` ফ্ল্যাগ (অস্তিত্ব নেই) → ব্যবহার করার জন্য হালনাগাদ করা হয়েছে `--preview`
  - `azd config validate` (অস্তিত্ব নেই) → এর পরিবর্তে ব্যবহার করা হয়েছে `azd config list`
  - `azd info`, `azd history`, `azd metrics` (অস্তিত্ব নেই) → সরানো হয়েছে

- **📚 কমান্ড সংশোধনসহ হালনাগাদ করা ফাইল**:
  - `resources/cheat-sheet.md`: কমান্ড রেফারেন্সে ব্যাপক সংশোধন
  - `docs/deployment/deployment-guide.md`: রোলব্যাক এবং স্থাপনের কৌশল সংশোধন
  - `docs/troubleshooting/debugging.md`: লগ বিশ্লেষণের বিভাগগুলো সংশোধন
  - `docs/troubleshooting/common-issues.md`: সমস্যা সমাধানের কমান্ড হালনাগাদ
  - `docs/troubleshooting/ai-troubleshooting.md`: AZD ডিবাগিং বিভাগ সংশোধন
  - `docs/getting-started/azd-basics.md`: মনিটরিং কমান্ড সংশোধন
  - `docs/getting-started/first-project.md`: মনিটরিং ও ডিবাগিংয়ের উদাহরণ হালনাগাদ
  - `docs/getting-started/installation.md`: সহায়তা ও সংস্করণের উদাহরণ সংশোধন
  - `docs/pre-deployment/application-insights.md`: লগ দেখার কমান্ড সংশোধন
  - `docs/pre-deployment/coordination-patterns.md`: এজেন্ট ডিবাগিং কমান্ড সংশোধন

- **📝 সংস্করণ রেফারেন্স হালনাগাদ**: 
  - `docs/getting-started/installation.md`: স্থিরভাবে নির্দিষ্ট করা `1.5.0` সংস্করণের পরিবর্তে সাধারণ `1.x.x` ব্যবহার করা হয়েছে, রিলিজের লিংকসহ

#### পরিবর্তিত
- **রোলব্যাক কৌশল**: Git-ভিত্তিক রোলব্যাক ব্যবহারের জন্য ডকুমেন্টেশন হালনাগাদ করা হয়েছে (AZD-তে নিজস্ব রোলব্যাক সুবিধা নেই)
- **লগ দেখা**: এর রেফারেন্সের পরিবর্তে ব্যবহার করা হয়েছে `azd logs` এবং `azd monitor --logs`, `azd monitor --live`, এবং Azure CLI কমান্ড
- **পারফরম্যান্স বিভাগ**: অস্তিত্বহীন সমান্তরাল/এবং ইনক্রিমেন্টাল স্থাপন ফ্ল্যাগ সরিয়ে বৈধ বিকল্প দেওয়া হয়েছে

#### প্রযুক্তিগত বিবরণ
- **বৈধ AZD কমান্ড**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- **বৈধ azd monitor ফ্ল্যাগ**: `--live`, `--logs`, `--overview`
- **সরানো বৈশিষ্ট্য**: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### নোট
- **যাচাইকরণ**: কমান্ডগুলো Azure Developer CLI v1.23.x-এর সঙ্গে মিলিয়ে যাচাই করা হয়েছে

---

### [v3.9.0] - 2026-02-05

#### ওয়ার্কশপ সমাপ্তি ও ডকুমেন্টেশনের গুণমান হালনাগাদ
**এই সংস্করণে ইন্টারঅ্যাকটিভ ওয়ার্কশপের মডিউলগুলো সম্পূর্ণ করা হয়েছে, ডকুমেন্টেশনের সব ভাঙা লিংক ঠিক করা হয়েছে এবং Microsoft AZD ব্যবহারকারী AI ডেভেলপারদের জন্য সামগ্রিক বিষয়বস্তুর মান উন্নত করা হয়েছে.**

#### যোগ করা হয়েছে
- **📝 CONTRIBUTING.md**: নতুন অবদান নির্দেশিকা নথিতে রয়েছে:
  - সমস্যা জানানো ও পরিবর্তনের প্রস্তাব দেওয়ার স্পষ্ট নির্দেশনা
  - নতুন বিষয়বস্তুর জন্য ডকুমেন্টেশনের মানদণ্ড
  - কোড উদাহরণের নির্দেশিকা এবং কমিট বার্তার রীতি
  - কমিউনিটির সঙ্গে যুক্ত হওয়ার তথ্য

#### সম্পূর্ণ করা হয়েছে
- **🎯 ওয়ার্কশপ মডিউল ৭ (সমাপ্তি)**: সম্পূর্ণ করা সমাপ্তি মডিউলে রয়েছে:
  - ওয়ার্কশপে অর্জিত বিষয়গুলোর বিস্তৃত সারাংশ
  - AZD, টেমপ্লেট এবং Microsoft Foundry-সংক্রান্ত আয়ত্ত করা মূল ধারণার বিভাগ
  - শেখার যাত্রা চালিয়ে যাওয়ার সুপারিশ
  - কঠিনতার মানসহ ওয়ার্কশপের চ্যালেঞ্জ অনুশীলন
  - কমিউনিটির মতামত ও সহায়তার লিংক

- **📚 ওয়ার্কশপ মডিউল ৩ (বিশ্লেষণ)**: হালনাগাদ করা শেখার লক্ষ্যগুলোতে রয়েছে:
  - MCP সার্ভারসহ GitHub Copilot সক্রিয় করার নির্দেশনা
  - AZD টেমপ্লেট ফোল্ডারের কাঠামো বোঝা
  - কোড হিসেবে অবকাঠামো (Bicep) সংগঠনের ধরন
  - হাতে-কলমে ল্যাবের নির্দেশনা

- **🔧 ওয়ার্কশপ মডিউল ৬ (সম্পদ অপসারণ)**: সম্পূর্ণ করা হয়েছে, এতে রয়েছে:
  - রিসোর্স পরিষ্কার করা এবং খরচ ব্যবস্থাপনার লক্ষ্য
  - `azd down` নিরাপদে অবকাঠামো অপসারণের জন্য ব্যবহার
  - সফট-ডিলিট করা কগনিটিভ সার্ভিস পুনরুদ্ধারের নির্দেশনা
  - GitHub Copilot এবং Azure Portal নিয়ে অতিরিক্ত অনুসন্ধানের প্রম্পট

#### সংশোধন করা হয়েছে
- **🔗 ভাঙা লিংক সংশোধন**: ডকুমেন্টেশনের ১৫টিরও বেশি অভ্যন্তরীণ ভাঙা লিংক ঠিক করা হয়েছে:
  - `docs/ai-foundry/ai-model-deployment.md`: microsoft-foundry-integration.md-এর পথ সংশোধন
  - `docs/troubleshooting/ai-troubleshooting.md`: ai-model-deployment.md এবং production-ai-practices.md-এর পথ সংশোধন
  - `docs/getting-started/first-project.md`: অস্তিত্বহীন cicd-integration.md-এর পরিবর্তে deployment-guide.md ব্যবহার
  - `examples/retail-scenario.md`: FAQ ও সমস্যা সমাধান নির্দেশিকার পথ সংশোধন
  - `examples/container-app/microservices/README.md`: কোর্সের মূল পৃষ্ঠা ও স্থাপন নির্দেশিকার পথ সংশোধন
  - `resources/faq.md` এবং `resources/glossary.md`: AI অধ্যায়ের রেফারেন্স হালনাগাদ
  - `course-outline.md`: প্রশিক্ষক নির্দেশিকা ও AI ওয়ার্কশপ ল্যাবের রেফারেন্স সংশোধন

- **📅 ওয়ার্কশপের অবস্থা ব্যানার**: “নির্মাণাধীন” থেকে সক্রিয় ওয়ার্কশপের অবস্থা এবং ফেব্রুয়ারি ২০২৬-এর তারিখে হালনাগাদ

- **🔗 ওয়ার্কশপ নেভিগেশন**: ওয়ার্কশপ README.md-এ অস্তিত্বহীন lab-1-azd-basics ফোল্ডারের দিকে নির্দেশ করা ভাঙা নেভিগেশন লিংক ঠিক করা হয়েছে

#### পরিবর্তিত
- **ওয়ার্কশপ উপস্থাপনা**: “নির্মাণাধীন” সতর্কতা সরানো হয়েছে; ওয়ার্কশপ এখন সম্পূর্ণ এবং ব্যবহারের জন্য প্রস্তুত
- **নেভিগেশনের সামঞ্জস্য**: সব ওয়ার্কশপ মডিউলে যথাযথ আন্তঃমডিউল নেভিগেশন নিশ্চিত করা হয়েছে
- **শেখার পথের রেফারেন্স**: সঠিক microsoft-foundry পথ ব্যবহারের জন্য অধ্যায়গুলোর পারস্পরিক রেফারেন্স হালনাগাদ

#### যাচাই করা হয়েছে
- ✅ সব ইংরেজি Markdown ফাইলে বৈধ অভ্যন্তরীণ লিংক রয়েছে
- ✅ ওয়ার্কশপের ০–৭ মডিউল শেখার লক্ষ্যসহ সম্পূর্ণ
- ✅ অধ্যায় ও মডিউলগুলোর মধ্যে নেভিগেশন সঠিকভাবে কাজ করে
- ✅ Microsoft AZD ব্যবহারকারী AI ডেভেলপারদের জন্য বিষয়বস্তু উপযোগী
- ✅ সর্বত্র নতুনদের উপযোগী ভাষা ও কাঠামো বজায় রাখা হয়েছে
- ✅ CONTRIBUTING.md-এ কমিউনিটির অবদানকারীদের জন্য স্পষ্ট নির্দেশনা রয়েছে

#### প্রযুক্তিগত বাস্তবায়ন
- **লিংক যাচাইকরণ**: স্বয়ংক্রিয় PowerShell স্ক্রিপ্ট দিয়ে সব .md অভ্যন্তরীণ লিংক যাচাই করা হয়েছে
- **বিষয়বস্তু পর্যালোচনা**: ওয়ার্কশপের সম্পূর্ণতা ও নতুনদের উপযোগিতার ম্যানুয়াল পর্যালোচনা
- **নেভিগেশন ব্যবস্থা**: অধ্যায় ও মডিউলের নেভিগেশনে সামঞ্জস্যপূর্ণ ধরন প্রয়োগ করা হয়েছে

#### নোট
- **পরিধি**: শুধু ইংরেজি ডকুমেন্টেশনে পরিবর্তন প্রয়োগ করা হয়েছে
- **অনুবাদ**: এই সংস্করণে অনুবাদের ফোল্ডার হালনাগাদ করা হয়নি (স্বয়ংক্রিয় অনুবাদ পরে সমন্বিত হবে)
- **ওয়ার্কশপের সময়কাল**: সম্পূর্ণ ওয়ার্কশপে এখন হাতে-কলমে শেখার জন্য ৩–৪ ঘণ্টা লাগে

---

### [v3.8.0] - 2025-11-19

#### উন্নত ডকুমেন্টেশন: মনিটরিং, নিরাপত্তা এবং মাল্টি-এজেন্ট প্যাটার্ন
**এই সংস্করণে প্রোডাকশন স্থাপনের জন্য Application Insights ইন্টিগ্রেশন, প্রমাণীকরণ প্যাটার্ন এবং মাল্টি-এজেন্ট সমন্বয় নিয়ে A-গ্রেডের বিস্তৃত পাঠ যোগ করা হয়েছে.**

#### যোগ করা হয়েছে
- **📊 Application Insights ইন্টিগ্রেশন পাঠ**: এ `docs/pre-deployment/application-insights.md`:
  - স্বয়ংক্রিয় প্রভিশনিংসহ AZD-কেন্দ্রিক স্থাপন
  - Application Insights + Log Analytics-এর জন্য সম্পূর্ণ Bicep টেমপ্লেট
  - কাস্টম টেলিমেট্রিসহ কার্যকর Python অ্যাপ্লিকেশন (১,২০০টিরও বেশি লাইন)
  - AI/LLM মনিটরিং প্যাটার্ন (Microsoft Foundry Models টোকেন/খরচ ট্র্যাকিং)
  - ৬টি Mermaid ডায়াগ্রাম (আর্কিটেকচার, ডিস্ট্রিবিউটেড ট্রেসিং, টেলিমেট্রি প্রবাহ)
  - ৩টি হাতে-কলমে অনুশীলন (অ্যালার্ট, ড্যাশবোর্ড, AI মনিটরিং)
  - Kusto কোয়েরির উদাহরণ ও খরচ অপ্টিমাইজেশনের কৌশল
  - লাইভ মেট্রিক্স স্ট্রিমিং এবং রিয়েল-টাইম ডিবাগিং
  - প্রোডাকশন-প্রস্তুত প্যাটার্নসহ শেখার সময় ৪০–৫০ মিনিট

- **🔐 প্রমাণীকরণ ও নিরাপত্তা প্যাটার্নের পাঠ**: এ `docs/getting-started/authsecurity.md`:
  - ৩টি প্রমাণীকরণ প্যাটার্ন (কানেকশন স্ট্রিং, Key Vault, ম্যানেজড আইডেন্টিটি)
  - নিরাপদ স্থাপনের জন্য সম্পূর্ণ Bicep অবকাঠামো টেমপ্লেট
  - Azure SDK ইন্টিগ্রেশনসহ Node.js অ্যাপ্লিকেশন কোড
  - ৩টি সম্পূর্ণ অনুশীলন (ম্যানেজড আইডেন্টিটি সক্রিয় করা, ব্যবহারকারী-নির্ধারিত আইডেন্টিটি, Key Vault রোটেশন)
  - নিরাপত্তার সর্বোত্তম অনুশীলন ও RBAC কনফিগারেশন
  - সমস্যা সমাধানের নির্দেশিকা ও খরচ বিশ্লেষণ
  - প্রোডাকশন-প্রস্তুত পাসওয়ার্ডবিহীন প্রমাণীকরণ প্যাটার্ন

- **🤖 মাল্টি-এজেন্ট সমন্বয় প্যাটার্নের পাঠ**: এ `docs/pre-deployment/coordination-patterns.md`:
  - ৫টি সমন্বয় প্যাটার্ন (ক্রমিক, সমান্তরাল, স্তরভিত্তিক, ইভেন্ট-চালিত, ঐকমত্যভিত্তিক)
  - সম্পূর্ণ অর্কেস্ট্রেটর সার্ভিস বাস্তবায়ন (Python/Flask, ১,৫০০টিরও বেশি লাইন)
  - ৩টি বিশেষায়িত এজেন্ট বাস্তবায়ন (গবেষক, লেখক, সম্পাদক)
  - বার্তা সারিবদ্ধ করার জন্য Service Bus ইন্টিগ্রেশন
  - ডিস্ট্রিবিউটেড সিস্টেমের জন্য Cosmos DB স্টেট ব্যবস্থাপনা
  - এজেন্টদের পারস্পরিক ক্রিয়া দেখানো ৬টি Mermaid ডায়াগ্রাম
  - ৩টি উন্নত অনুশীলন (টাইমআউট সামলানো, পুনঃচেষ্টার লজিক, সার্কিট ব্রেকার)
  - খরচের বিবরণ ($240-565/মাস) অপ্টিমাইজেশনের কৌশলসহ
  - মনিটরিংয়ের জন্য Application Insights ইন্টিগ্রেশন

#### উন্নত
- **স্থাপনের আগের অধ্যায়**: এখন এতে বিস্তৃত মনিটরিং ও সমন্বয় প্যাটার্ন রয়েছে
- **শুরু করার অধ্যায়**: পেশাদার প্রমাণীকরণ প্যাটার্ন দিয়ে উন্নত করা হয়েছে
- **প্রোডাকশন প্রস্তুতি**: নিরাপত্তা থেকে পর্যবেক্ষণযোগ্যতা পর্যন্ত সম্পূর্ণ আলোচনা
- **কোর্সের রূপরেখা**: ৩ ও ৬ নম্বর অধ্যায়ের নতুন পাঠের উল্লেখসহ হালনাগাদ

#### পরিবর্তিত
- **শেখার অগ্রগতি**: পুরো কোর্সে নিরাপত্তা ও মনিটরিংয়ের আরও ভালো সমন্বয়
- **ডকুমেন্টেশনের গুণমান**: সামঞ্জস্যপূর্ণ A-গ্রেড মান (95-97%) নতুন পাঠগুলোতে
- **প্রোডাকশন প্যাটার্ন**: এন্টারপ্রাইজ স্থাপনের জন্য শুরু থেকে শেষ পর্যন্ত সম্পূর্ণ আলোচনা

#### উন্নত
- **ডেভেলপারের অভিজ্ঞতা**: ডেভেলপমেন্ট থেকে প্রোডাকশন মনিটরিং পর্যন্ত স্পষ্ট পথ
- **নিরাপত্তার মানদণ্ড**: প্রমাণীকরণ ও গোপন তথ্য ব্যবস্থাপনার পেশাদার প্যাটার্ন
- **পর্যবেক্ষণযোগ্যতা**: AZD-এর সঙ্গে সম্পূর্ণ Application Insights ইন্টিগ্রেশন
- **AI ওয়ার্কলোড**: Microsoft Foundry Models এবং মাল্টি-এজেন্ট সিস্টেমের জন্য বিশেষায়িত মনিটরিং

#### যাচাই করা হয়েছে
- ✅ সব পাঠে সম্পূর্ণ কার্যকর কোড রয়েছে (কোডের খণ্ডাংশ নয়)
- ✅ দৃশ্যমানভাবে শেখার জন্য Mermaid ডায়াগ্রাম (৩টি পাঠে মোট ১৯টি)
- ✅ যাচাইয়ের ধাপসহ হাতে-কলমে অনুশীলন (মোট ৯টি)
- ✅ প্রোডাকশন-প্রস্তুত Bicep টেমপ্লেট, যা এর মাধ্যমে স্থাপন করা যায় `azd up`
- ✅ খরচ বিশ্লেষণ ও অপ্টিমাইজেশনের কৌশল
- ✅ সমস্যা সমাধানের নির্দেশিকা ও সর্বোত্তম অনুশীলন
- ✅ যাচাইকরণ কমান্ডসহ জ্ঞান যাচাইয়ের ধাপ

#### ডকুমেন্টেশনের গ্রেডিংয়ের ফলাফল
- **docs/pre-deployment/application-insights.md**: - বিস্তৃত মনিটরিং নির্দেশিকা
- **docs/getting-started/authsecurity.md**: - পেশাদার নিরাপত্তা প্যাটার্ন
- **docs/pre-deployment/coordination-patterns.md**: - উন্নত মাল্টি-এজেন্ট আর্কিটেকচার
- **সামগ্রিক নতুন কনটেন্ট**: - ধারাবাহিক উচ্চমানের মানদণ্ড

#### প্রযুক্তিগত বাস্তবায়ন
- **অ্যাপ্লিকেশন ইনসাইটস**: লগ অ্যানালিটিক্স + কাস্টম টেলিমেট্রি + ডিস্ট্রিবিউটেড ট্রেসিং
- **প্রমাণীকরণ**: ম্যানেজড আইডেন্টিটি + কী ভল্ট + RBAC প্যাটার্ন
- **মাল্টি-এজেন্ট**: সার্ভিস বাস + কসমস DB + কনটেইনার অ্যাপস + অর্কেস্ট্রেশন
- **পর্যবেক্ষণ**: লাইভ মেট্রিক্স + Kusto কোয়েরি + অ্যালার্ট + ড্যাশবোর্ড
- **ব্যয় ব্যবস্থাপনা**: স্যাম্পলিং কৌশল, রিটেনশন নীতি, বাজেট নিয়ন্ত্রণ

### [v3.7.0] - 2025-11-19

#### ডকুমেন্টেশনের মানোন্নয়ন এবং Microsoft Foundry Models-এর নতুন উদাহরণ
**এই সংস্করণে রিপোজিটরি জুড়ে ডকুমেন্টেশনের মান উন্নত করা হয়েছে এবং gpt-4.1 চ্যাট ইন্টারফেসসহ Microsoft Foundry Models স্থাপনের একটি সম্পূর্ণ উদাহরণ যোগ করা হয়েছে.**

#### যোগ করা হয়েছে
- **🤖 Microsoft Foundry Models চ্যাট উদাহরণ**: এখানে কার্যকর বাস্তবায়নসহ gpt-4.1-এর সম্পূর্ণ স্থাপন `examples/azure-openai-chat/`:
  - সম্পূর্ণ Microsoft Foundry Models অবকাঠামো (gpt-4.1 মডেল স্থাপন)
  - কথোপকথনের ইতিহাসসহ Python কমান্ড-লাইন চ্যাট ইন্টারফেস
  - নিরাপদে API key সংরক্ষণের জন্য Key Vault ইন্টিগ্রেশন
  - টোকেন ব্যবহার ট্র্যাকিং এবং ব্যয়ের আনুমানিক হিসাব
  - রেট লিমিটিং এবং ত্রুটি সামলানো
  - ৩৫–৪৫ মিনিটে স্থাপনের নির্দেশিকাসহ পূর্ণাঙ্গ README
  - প্রোডাকশন-প্রস্তুত ১১টি ফাইল (Bicep টেমপ্লেট, Python অ্যাপ, কনফিগারেশন)
- **📚 ডকুমেন্টেশন অনুশীলন**: কনফিগারেশন নির্দেশিকায় হাতে-কলমে অনুশীলন যোগ করা হয়েছে:
  - অনুশীলন ১: একাধিক পরিবেশের কনফিগারেশন (১৫ মিনিট)
  - অনুশীলন ২: গোপন তথ্য ব্যবস্থাপনার অনুশীলন (১০ মিনিট)
  - স্পষ্ট সফলতার মানদণ্ড এবং যাচাইয়ের ধাপ
- **✅ স্থাপন যাচাই**: স্থাপন নির্দেশিকায় যাচাইয়ের অংশ যোগ করা হয়েছে:
  - হেলথ চেকের পদ্ধতি
  - সফলতার মানদণ্ডের চেকলিস্ট
  - স্থাপনের সব কমান্ডের প্রত্যাশিত আউটপুট
  - সমস্যা সমাধানের সংক্ষিপ্ত নির্দেশিকা

#### উন্নত করা হয়েছে
- **উদাহরণ/README.md**: A-গ্রেড মানে উন্নীত করা হয়েছে (93%):
  - প্রাসঙ্গিক সব বিভাগে azure-openai-chat যোগ করা হয়েছে
  - স্থানীয় উদাহরণের সংখ্যা ৩ থেকে ৪ করা হয়েছে
  - AI অ্যাপ্লিকেশন উদাহরণ টেবিলে যোগ করা হয়েছে
  - মধ্যবর্তী ব্যবহারকারীদের জন্য কুইক স্টার্টে অন্তর্ভুক্ত করা হয়েছে
  - Microsoft Foundry Templates বিভাগে যোগ করা হয়েছে
  - তুলনা ম্যাট্রিক্স এবং প্রযুক্তি অনুসন্ধান বিভাগ হালনাগাদ করা হয়েছে
- **ডকুমেন্টেশনের মান**: B+ উন্নত করে (87%) → A- (92%) docs ফোল্ডারজুড়ে:
  - গুরুত্বপূর্ণ কমান্ডের উদাহরণে প্রত্যাশিত আউটপুট যোগ করা হয়েছে
  - কনফিগারেশন পরিবর্তনের জন্য যাচাইয়ের ধাপ অন্তর্ভুক্ত করা হয়েছে
  - ব্যবহারিক অনুশীলনের মাধ্যমে হাতে-কলমে শেখার অভিজ্ঞতা উন্নত করা হয়েছে

#### পরিবর্তিত
- **শেখার অগ্রগতি**: মধ্যবর্তী শিক্ষার্থীদের জন্য AI উদাহরণ আরও ভালোভাবে অন্তর্ভুক্ত করা হয়েছে
- **ডকুমেন্টেশনের কাঠামো**: স্পষ্ট ফলাফলসহ আরও কার্যকর অনুশীলন
- **যাচাই প্রক্রিয়া**: গুরুত্বপূর্ণ কর্মপ্রবাহে স্পষ্ট সফলতার মানদণ্ড যোগ করা হয়েছে

#### উন্নত
- **ডেভেলপার অভিজ্ঞতা**: Microsoft Foundry Models স্থাপন করতে এখন ৩৫–৪৫ মিনিট লাগে (জটিল বিকল্পগুলোর ক্ষেত্রে ৬০–৯০ মিনিটের তুলনায়)
- **ব্যয়ের স্বচ্ছতা**: স্পষ্ট ব্যয়ের হিসাব ($50-200/মাস) Microsoft Foundry Models উদাহরণের জন্য
- **শেখার পথ**: AI ডেভেলপারদের জন্য azure-openai-chat-এ স্পষ্ট সূচনা-পথ রয়েছে
- **ডকুমেন্টেশনের মানদণ্ড**: প্রত্যাশিত আউটপুট এবং যাচাইয়ের ধাপের ধারাবাহিকতা

#### যাচাই করা হয়েছে
- ✅ Microsoft Foundry Models উদাহরণটি সম্পূর্ণ কার্যকর, সঙ্গে `azd up`
- ✅ বাস্তবায়নের ১১টি ফাইলই সিনট্যাক্সগতভাবে সঠিক
- ✅ README-এর নির্দেশনা বাস্তব স্থাপনের অভিজ্ঞতার সঙ্গে মেলে
- ✅ ৮টিরও বেশি স্থানে ডকুমেন্টেশনের লিংক হালনাগাদ করা হয়েছে
- ✅ উদাহরণ সূচিতে সঠিকভাবে ৪টি স্থানীয় উদাহরণ দেখানো হয়েছে
- ✅ টেবিলে কোনো পুনরাবৃত্ত বহিঃস্থ লিংক নেই
- ✅ সব নেভিগেশন রেফারেন্স সঠিক

#### প্রযুক্তিগত বাস্তবায়ন
- **Microsoft Foundry Models আর্কিটেকচার**: gpt-4.1 + Key Vault + Container Apps প্যাটার্ন
- **নিরাপত্তা**: Managed Identity ব্যবহারের জন্য প্রস্তুত, গোপন তথ্য Key Vault-এ
- **পর্যবেক্ষণ**: Application Insights ইন্টিগ্রেশন
- **ব্যয় ব্যবস্থাপনা**: টোকেন ট্র্যাকিং এবং ব্যবহার অপ্টিমাইজেশন
- **স্থাপন**: একটি `azd up` সম্পূর্ণ সেটআপের জন্য কমান্ড

### [v3.6.0] - 2025-11-19

#### বড় হালনাগাদ: Container App স্থাপনের উদাহরণ
**এই সংস্করণে Azure Developer CLI ব্যবহার করে কনটেইনার অ্যাপ্লিকেশন স্থাপনের জন্য বিস্তৃত, প্রোডাকশন-প্রস্তুত উদাহরণ যুক্ত করা হয়েছে (AZD)সহ, পূর্ণাঙ্গ ডকুমেন্টেশন এবং শেখার পথে অন্তর্ভুক্তিসহ.**

#### যোগ করা হয়েছে
- **🚀 Container App-এর উদাহরণ**: নতুন স্থানীয় উদাহরণ `examples/container-app/`:
  - [মূল নির্দেশিকা](examples/container-app/README.md): কনটেইনারভিত্তিক স্থাপন, কুইক স্টার্ট, প্রোডাকশন এবং উন্নত প্যাটার্নের সম্পূর্ণ পর্যালোচনা
  - [সাধারণ Flask API](../../examples/container-app/simple-flask-api): স্কেল-টু-জিরো, হেলথ প্রোব, পর্যবেক্ষণ এবং সমস্যা সমাধানসহ নতুনদের উপযোগী REST API
  - [মাইক্রোসার্ভিস আর্কিটেকচার](../../examples/container-app/microservices): প্রোডাকশন-প্রস্তুত বহু-সার্ভিস স্থাপন (API Gateway, Product, Order, User, Notification), অ্যাসিঙ্ক মেসেজিং, Service Bus, Cosmos DB, Azure SQL, ডিস্ট্রিবিউটেড ট্রেসিং, ব্লু-গ্রিন/ক্যানারি স্থাপন
- **সেরা অনুশীলন**: নিরাপত্তা, পর্যবেক্ষণ, ব্যয় অপ্টিমাইজেশন এবং CI/কনটেইনারভিত্তিক কাজের জন্য CD নির্দেশনা
- **কোডের নমুনা**: সম্পূর্ণ `azure.yaml`, Bicep টেমপ্লেট এবং একাধিক ভাষায় সার্ভিস বাস্তবায়ন (Python, Node.js, C#, Go)
- **পরীক্ষা ও সমস্যা সমাধান**: এন্ড-টু-এন্ড পরীক্ষা পরিস্থিতি, পর্যবেক্ষণ কমান্ড, সমস্যা সমাধানের নির্দেশনা

#### পরিবর্তিত
- **README.md**: "Local Examples - Container Applications" অংশে নতুন Container App উদাহরণ দেখানো এবং সেগুলোর লিংক দেওয়ার জন্য হালনাগাদ করা হয়েছে
- **উদাহরণ/README.md**: Container App-এর উদাহরণ তুলে ধরা, তুলনা ম্যাট্রিক্সে এন্ট্রি যোগ করা এবং প্রযুক্তি হালনাগাদের জন্য হালনাগাদ করা হয়েছে/আর্কিটেকচারের রেফারেন্স
- **কোর্সের রূপরেখা ও অধ্যয়ন নির্দেশিকা**: প্রাসঙ্গিক অধ্যায়ে নতুন Container App উদাহরণ এবং স্থাপন প্যাটার্নের উল্লেখ যোগ করা হয়েছে

#### যাচাই করা হয়েছে
- ✅ সব নতুন উদাহরণ স্থাপন করা যায় `azd up` এবং সেরা অনুশীলন অনুসরণ করে
- ✅ ডকুমেন্টেশনের আন্তঃলিংক এবং নেভিগেশন হালনাগাদ করা হয়েছে
- ✅ উদাহরণগুলো নতুনদের থেকে উন্নত পর্যায় পর্যন্ত বিভিন্ন পরিস্থিতি, প্রোডাকশন মাইক্রোসার্ভিসসহ, অন্তর্ভুক্ত করে

#### নোট
- **পরিধি**: শুধু ইংরেজি ডকুমেন্টেশন এবং উদাহরণ
- **পরবর্তী পদক্ষেপ**: ভবিষ্যৎ রিলিজে আরও উন্নত কনটেইনার প্যাটার্ন এবং CI দিয়ে সম্প্রসারণ/CD অটোমেশন

### [v3.5.0] - 2025-11-19

#### পণ্যের পুনর্নামকরণ: Microsoft Foundry
**Microsoft-এর আনুষ্ঠানিক পুনর্নামকরণের সঙ্গে সামঞ্জস্য রেখে, এই সংস্করণে ইংরেজি ডকুমেন্টেশন জুড়ে "Microsoft Foundry" থেকে "Microsoft Foundry"-এ পণ্যের নাম ব্যাপকভাবে পরিবর্তন করা হয়েছে.**

#### পরিবর্তিত
- **🔄 পণ্যের নাম হালনাগাদ**: "Microsoft Foundry" থেকে "Microsoft Foundry"-এ সম্পূর্ণ পুনর্নামকরণ
  - ইংরেজি ডকুমেন্টেশনের সব উল্লেখ হালনাগাদ করা হয়েছে `docs/` ফোল্ডার
  - ফোল্ডারের নাম পরিবর্তন করা হয়েছে: `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - ফাইলের নাম পরিবর্তন করা হয়েছে: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - ৭টি ডকুমেন্টেশন ফাইলে মোট ২৩টি কনটেন্ট উল্লেখ হালনাগাদ করা হয়েছে

- **📁 ফোল্ডার কাঠামোর পরিবর্তন**:
  - `docs/ai-foundry/` নতুন নামে পরিবর্তিত হয়েছে `docs/microsoft-foundry/`
  - নতুন ফোল্ডার কাঠামোর সঙ্গে সামঞ্জস্য রাখতে সব আন্তঃরেফারেন্স হালনাগাদ করা হয়েছে
  - সব ডকুমেন্টেশনে নেভিগেশন লিংক যাচাই করা হয়েছে

- **📄 ফাইলের নাম পরিবর্তন**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - নতুন ফাইলের নামের উল্লেখ করতে সব অভ্যন্তরীণ লিংক হালনাগাদ করা হয়েছে

#### হালনাগাদ করা ফাইল
- **অধ্যায়ের ডকুমেন্টেশন** (৭টি ফাইল):
  - `docs/microsoft-foundry/ai-model-deployment.md` - নেভিগেশন লিংকের ৩টি হালনাগাদ
  - `docs/microsoft-foundry/ai-workshop-lab.md` - পণ্যের নামের ৪টি উল্লেখ হালনাগাদ
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` - আগের থেকেই Microsoft Foundry ব্যবহৃত হয়েছে (আগের হালনাগাদ থেকে)
  - `docs/microsoft-foundry/production-ai-practices.md` - ৩টি উল্লেখ হালনাগাদ (পর্যালোচনা, কমিউনিটির মতামত, ডকুমেন্টেশন)
  - `docs/getting-started/azd-basics.md` - আন্তঃরেফারেন্স লিংকের ৪টি হালনাগাদ
  - `docs/getting-started/first-project.md` - অধ্যায়ের ২টি নেভিগেশন লিংক হালনাগাদ
  - `docs/getting-started/installation.md` - পরবর্তী অধ্যায়ের ২টি লিংক হালনাগাদ
  - `docs/troubleshooting/ai-troubleshooting.md` - ৩টি উল্লেখ হালনাগাদ (নেভিগেশন, Discord কমিউনিটি)
  - `docs/troubleshooting/common-issues.md` - ১টি নেভিগেশন লিংক হালনাগাদ
  - `docs/troubleshooting/debugging.md` - ১টি নেভিগেশন লিংক হালনাগাদ

- **কোর্স কাঠামোর ফাইল** (২টি ফাইল):
  - `README.md` - ১৭টি উল্লেখ হালনাগাদ (কোর্স পর্যালোচনা, অধ্যায়ের শিরোনাম, টেমপ্লেট বিভাগ, কমিউনিটির অন্তর্দৃষ্টি)
  - `course-outline.md` - ১৪টি উল্লেখ হালনাগাদ (পর্যালোচনা, শেখার লক্ষ্য, অধ্যায়ের উপকরণ)

#### যাচাই করা হয়েছে
- ✅ ইংরেজি ডকুমেন্টেশনে "ai-foundry" ফোল্ডার পাথের কোনো অবশিষ্ট উল্লেখ নেই
- ✅ ইংরেজি ডকুমেন্টেশনে "Microsoft Foundry" পণ্যের নামের কোনো অবশিষ্ট উল্লেখ নেই
- ✅ নতুন ফোল্ডার কাঠামোতে সব নেভিগেশন লিংক কার্যকর
- ✅ ফাইল ও ফোল্ডারের নাম পরিবর্তন সফলভাবে সম্পন্ন হয়েছে
- ✅ অধ্যায়গুলোর মধ্যে আন্তঃরেফারেন্স যাচাই করা হয়েছে

#### নোট
- **পরিধি**: ইংরেজি ডকুমেন্টেশনে পরিবর্তন প্রয়োগ করা হয়েছে `docs/` শুধু ফোল্ডারে
- **অনুবাদ**: অনুবাদের ফোল্ডার (`translations/`) এই সংস্করণে হালনাগাদ করা হয়নি
- **কর্মশালা**: কর্মশালার উপকরণ (`workshop/`) এই সংস্করণে হালনাগাদ করা হয়নি
- **উদাহরণ**: উদাহরণ ফাইলে এখনও পুরোনো নামের উল্লেখ থাকতে পারে (ভবিষ্যৎ হালনাগাদে সমাধান করা হবে)
- **বহিঃস্থ লিংক**: বহিঃস্থ URL এবং GitHub রিপোজিটরির রেফারেন্স অপরিবর্তিত রয়েছে

#### অবদানকারীদের জন্য মাইগ্রেশন নির্দেশিকা
পুরোনো কাঠামোর উল্লেখ থাকা স্থানীয় ব্রাঞ্চ বা ডকুমেন্টেশন থাকলে:
1. ফোল্ডারের উল্লেখ হালনাগাদ করুন: `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. ফাইলের উল্লেখ হালনাগাদ করুন: `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. পণ্যের নাম পরিবর্তন করুন: "Microsoft Foundry" → "Microsoft Foundry"
4. সব অভ্যন্তরীণ ডকুমেন্টেশন লিংক এখনও কাজ করছে কি না যাচাই করুন

---

### [v3.4.0] - 2025-10-24

#### অবকাঠামোর প্রিভিউ এবং যাচাইকরণের উন্নতি
**এই সংস্করণে Azure Developer CLI-এর নতুন প্রিভিউ ফিচারের জন্য ব্যাপক সমর্থন এবং কর্মশালার ব্যবহারকারীদের অভিজ্ঞতার উন্নতি আনা হয়েছে.**

#### যোগ করা হয়েছে
- **🧪 azd provision --preview ফিচারের ডকুমেন্টেশন**: নতুন অবকাঠামো প্রিভিউ সক্ষমতার পূর্ণাঙ্গ আলোচনা
  - চিট শিটে কমান্ড রেফারেন্স এবং ব্যবহারের উদাহরণ
  - ব্যবহারের ক্ষেত্র ও সুবিধাসহ প্রভিশনিং নির্দেশিকায় বিস্তারিত অন্তর্ভুক্তি
  - আরও নিরাপদ স্থাপন যাচাইয়ের জন্য প্রি-ফ্লাইট চেক অন্তর্ভুক্তি
  - নিরাপত্তাকে অগ্রাধিকার দিয়ে স্থাপনের অনুশীলনসহ শুরু করার নির্দেশিকা হালনাগাদ
- **🚧 কর্মশালার অবস্থা ব্যানার**: কর্মশালার উন্নয়ন-অবস্থা জানাতে পেশাদার HTML ব্যানার
  - স্পষ্টভাবে ব্যবহারকারীদের জানানোর জন্য নির্মাণ-সংকেতসহ গ্রেডিয়েন্ট নকশা
  - স্বচ্ছতার জন্য সর্বশেষ হালনাগাদের সময়
  - সব ধরনের ডিভাইসের উপযোগী রেসপনসিভ ডিজাইন

#### উন্নত
- **অবকাঠামোর নিরাপত্তা**: স্থাপন ডকুমেন্টেশনের সর্বত্র প্রিভিউ ফিচার অন্তর্ভুক্ত
- **স্থাপনের আগের যাচাই**: স্বয়ংক্রিয় স্ক্রিপ্টে এখন অবকাঠামো প্রিভিউ পরীক্ষা অন্তর্ভুক্ত
- **ডেভেলপার কর্মপ্রবাহ**: সেরা অনুশীলন হিসেবে প্রিভিউ অন্তর্ভুক্ত করে কমান্ডের ধাপ হালনাগাদ
- **কর্মশালার অভিজ্ঞতা**: কনটেন্টের উন্নয়ন-অবস্থা সম্পর্কে ব্যবহারকারীদের কাছে স্পষ্ট প্রত্যাশা নির্ধারণ

#### পরিবর্তিত
- **স্থাপনের সেরা অনুশীলন**: প্রথমে প্রিভিউ করার কর্মপ্রবাহ এখন প্রস্তাবিত পদ্ধতি
- **ডকুমেন্টেশনের ধারা**: শেখার প্রক্রিয়ায় অবকাঠামো যাচাই আগের দিকে আনা হয়েছে
- **কর্মশালার উপস্থাপনা**: স্পষ্ট উন্নয়ন-সময়রেখাসহ পেশাদার অবস্থার বার্তা

#### উন্নত
- **নিরাপত্তাকে অগ্রাধিকার**: স্থাপনের আগেই এখন অবকাঠামোর পরিবর্তন যাচাই করা যায়
- **দলগত সহযোগিতা**: পর্যালোচনা ও অনুমোদনের জন্য প্রিভিউয়ের ফলাফল শেয়ার করা যায়
- **ব্যয় সম্পর্কে সচেতনতা**: প্রভিশনিংয়ের আগে রিসোর্সের ব্যয় আরও ভালোভাবে বোঝা যায়
- **ঝুঁকি প্রশমন**: আগাম যাচাইয়ের মাধ্যমে স্থাপনে ব্যর্থতা কমানো হয়েছে

#### প্রযুক্তিগত বাস্তবায়ন
- **একাধিক ডকুমেন্টে অন্তর্ভুক্তি**: ৪টি গুরুত্বপূর্ণ ফাইলে প্রিভিউ ফিচার নথিভুক্ত
- **কমান্ডের ধরন**: ডকুমেন্টেশনজুড়ে সামঞ্জস্যপূর্ণ সিনট্যাক্স এবং উদাহরণ
- **সেরা অনুশীলনের অন্তর্ভুক্তি**: যাচাইয়ের কর্মপ্রবাহ এবং স্ক্রিপ্টে প্রিভিউ অন্তর্ভুক্ত
- **দৃশ্যমান নির্দেশক**: সহজে খুঁজে পাওয়ার জন্য স্পষ্ট NEW ফিচার চিহ্ন

#### কর্মশালার অবকাঠামো
- **অবস্থার বার্তা**: গ্রেডিয়েন্ট স্টাইলসহ পেশাদার HTML ব্যানার
- **ব্যবহারকারীর অভিজ্ঞতা**: উন্নয়ন-অবস্থা স্পষ্ট থাকায় বিভ্রান্তি এড়ানো যায়
- **পেশাদার উপস্থাপনা**: প্রত্যাশা স্পষ্ট করার পাশাপাশি রিপোজিটরির বিশ্বাসযোগ্যতা বজায় রাখে
- **সময়রেখার স্বচ্ছতা**: জবাবদিহির জন্য সর্বশেষ হালনাগাদের তারিখ অক্টোবর ২০২৫

### [v3.3.0] - 2025-09-24

#### উন্নত কর্মশালার উপকরণ এবং ইন্টার‌্যাক্টিভ শেখার অভিজ্ঞতা
**এই সংস্করণে ব্রাউজারভিত্তিক ইন্টার‌্যাক্টিভ নির্দেশিকা এবং কাঠামোবদ্ধ শেখার পথসহ পূর্ণাঙ্গ কর্মশালার উপকরণ যুক্ত করা হয়েছে.**

#### যোগ করা হয়েছে
- **🎥 ইন্টার‌্যাক্টিভ কর্মশালা নির্দেশিকা**: MkDocs প্রিভিউ সক্ষমতাসহ ব্রাউজারভিত্তিক কর্মশালার অভিজ্ঞতা
- **📝 কাঠামোবদ্ধ কর্মশালার নির্দেশনা**: আবিষ্কার থেকে কাস্টমাইজেশন পর্যন্ত ৭ ধাপের নির্দেশিত শেখার পথ
  - 0-Introduction: কর্মশালার পরিচিতি এবং সেটআপ
  - 1-Select-AI-Template: টেমপ্লেট খোঁজা এবং বেছে নেওয়ার প্রক্রিয়া
  - 2-Validate-AI-Template: স্থাপন এবং যাচাইয়ের পদ্ধতি
  - 3-Deconstruct-AI-Template: টেমপ্লেটের আর্কিটেকচার বোঝা
  - 4-Configure-AI-Template: কনফিগারেশন এবং কাস্টমাইজেশন
  - 5-Customize-AI-Template: উন্নত পরিবর্তন এবং পুনরাবৃত্তি
  - 6-Teardown-Infrastructure: পরিষ্কার করা এবং রিসোর্স ব্যবস্থাপনা
  - 7-Wrap-up: সারসংক্ষেপ এবং পরবর্তী পদক্ষেপ
- **🛠️ কর্মশালার টুলিং**: শেখার অভিজ্ঞতা উন্নত করতে Material থিমসহ MkDocs কনফিগারেশন
- **🎯 হাতে-কলমে শেখার পথ**: ৩ ধাপের পদ্ধতি (আবিষ্কার → স্থাপন → কাস্টমাইজেশন)
- **📱 GitHub Codespaces ইন্টিগ্রেশন**: সহজে ডেভেলপমেন্ট পরিবেশ সেটআপ

#### উন্নত
- **AI কর্মশালা ল্যাব**: কাঠামোবদ্ধ ২–৩ ঘণ্টার পূর্ণাঙ্গ শেখার অভিজ্ঞতাসহ সম্প্রসারিত
- **কর্মশালার ডকুমেন্টেশন**: নেভিগেশন এবং দৃশ্যমান সহায়ক উপকরণসহ পেশাদার উপস্থাপনা
- **শেখার অগ্রগতি**: টেমপ্লেট নির্বাচন থেকে প্রোডাকশন স্থাপন পর্যন্ত স্পষ্ট ধাপে ধাপে নির্দেশনা
- **ডেভেলপার অভিজ্ঞতা**: উন্নত ও সুসংহত ডেভেলপমেন্ট কর্মপ্রবাহের জন্য সমন্বিত টুলিং

#### উন্নত
- **অ্যাক্সেসিবিলিটি**: সার্চ, কপি করার সুবিধা এবং থিম টগলসহ ব্রাউজারভিত্তিক ইন্টারফেস
- **নিজের গতিতে শেখা**: বিভিন্ন শেখার গতির সঙ্গে মানানসই নমনীয় কর্মশালার কাঠামো
- **ব্যবহারিক প্রয়োগ**: বাস্তব পরিস্থিতিভিত্তিক AI টেমপ্লেট স্থাপনের উদাহরণ
- **কমিউনিটির সঙ্গে সংযোগ**: কর্মশালার সহায়তা এবং সহযোগিতার জন্য Discord ইন্টিগ্রেশন

#### কর্মশালার ফিচার
- **অন্তর্নির্মিত অনুসন্ধান**: দ্রুত কীওয়ার্ড এবং পাঠ খুঁজে পাওয়া
- **কোড ব্লক কপি করুন**: সব কোড উদাহরণের জন্য হোভার করে কপি করার সুবিধা
- **থিম পরিবর্তন**: গাঢ়/ভিন্ন পছন্দের জন্য হালকা মোড সমর্থন
- **ভিজ্যুয়াল উপকরণ**: আরও ভালোভাবে বোঝার জন্য স্ক্রিনশট ও ডায়াগ্রাম
- **সহায়তা সংযুক্তি**: কমিউনিটি সহায়তার জন্য সরাসরি Discord-এ প্রবেশ

### [v3.2.0] - 2025-09-17

#### নেভিগেশনের বড় ধরনের পুনর্গঠন ও অধ্যায়ভিত্তিক শেখার ব্যবস্থা
**এই সংস্করণে সম্পূর্ণ রিপোজিটরিজুড়ে উন্নত নেভিগেশনসহ একটি বিস্তৃত অধ্যায়ভিত্তিক শেখার কাঠামো যুক্ত করা হয়েছে.**

#### সংযোজিত
- **📚 অধ্যায়ভিত্তিক শেখার ব্যবস্থা**: সম্পূর্ণ কোর্সকে ৮টি ধাপে সাজানো শেখার অধ্যায়ে পুনর্গঠন করা হয়েছে
  - অধ্যায় ১: ভিত্তি ও দ্রুত শুরু (⭐ - ৩০–৪৫ মিনিট)
  - অধ্যায় ২: AI-প্রথম ডেভেলপমেন্ট (⭐⭐ - ১–২ ঘণ্টা)
  - অধ্যায় ৩: কনফিগারেশন ও প্রমাণীকরণ (⭐⭐ - ৪৫–৬০ মিনিট)
  - অধ্যায় ৪: কোড হিসেবে অবকাঠামো ও ডিপ্লয়মেন্ট (⭐⭐⭐ - ১–১.৫ ঘণ্টা)
  - অধ্যায় ৫: মাল্টি-এজেন্ট AI সমাধান (⭐⭐⭐⭐ - ২–৩ ঘণ্টা)
  - অধ্যায় ৬: ডিপ্লয়মেন্ট-পূর্ব যাচাইকরণ ও পরিকল্পনা (⭐⭐ - ১ ঘণ্টা)
  - অধ্যায় ৭: সমস্যা সমাধান ও ডিবাগিং (⭐⭐ - ১–১.৫ ঘণ্টা)
  - অধ্যায় ৮: প্রোডাকশন ও এন্টারপ্রাইজ প্যাটার্ন (⭐⭐⭐⭐ - ২–৩ ঘণ্টা)
- **📚 বিস্তৃত নেভিগেশন ব্যবস্থা**: সব ডকুমেন্টেশনে সামঞ্জস্যপূর্ণ নেভিগেশন হেডার ও ফুটার
- **🎯 অগ্রগতি অনুসরণ**: কোর্স সমাপ্তির চেকলিস্ট ও শেখা যাচাইয়ের ব্যবস্থা
- **🗺শেখার পথ নির্দেশনা**: বিভিন্ন অভিজ্ঞতার স্তর ও লক্ষ্য অনুযায়ী সুস্পষ্ট প্রবেশপথ
- **🔗 আন্তঃ-রেফারেন্স নেভিগেশন**: সম্পর্কিত অধ্যায় ও পূর্বশর্তের স্পষ্ট লিংক

#### উন্নত করা হয়েছে
- **README কাঠামো**: অধ্যায়ভিত্তিক বিন্যাসসহ একটি সুসংগঠিত শেখার প্ল্যাটফর্মে রূপান্তরিত
- **ডকুমেন্টেশন নেভিগেশন**: এখন প্রতিটি পৃষ্ঠায় অধ্যায়ের প্রেক্ষাপট ও অগ্রগতির নির্দেশনা রয়েছে
- **টেমপ্লেট বিন্যাস**: উদাহরণ ও টেমপ্লেটগুলো যথাযথ শেখার অধ্যায়ের সঙ্গে সংযুক্ত
- **রিসোর্স সংযুক্তি**: চিট শিট, FAQ ও অধ্যয়ন নির্দেশিকা প্রাসঙ্গিক অধ্যায়ের সঙ্গে যুক্ত
- **ওয়ার্কশপ সংযুক্তি**: হাতে-কলমে ল্যাবগুলো একাধিক অধ্যায়ের শেখার লক্ষ্যের সঙ্গে যুক্ত

#### পরিবর্তিত
- **শেখার অগ্রগতি**: রৈখিক ডকুমেন্টেশন থেকে নমনীয় অধ্যায়ভিত্তিক শেখার ব্যবস্থায় রূপান্তর
- **কনফিগারেশনের অবস্থান**: শেখার প্রবাহ উন্নত করতে কনফিগারেশন নির্দেশিকাকে অধ্যায় ৩-এ স্থানান্তর
- **AI বিষয়বস্তুর সংযুক্তি**: শেখার পুরো পথে AI-নির্দিষ্ট বিষয়বস্তুর আরও ভালো সংযুক্তি
- **প্রোডাকশন বিষয়বস্তু**: এন্টারপ্রাইজ শিক্ষার্থীদের জন্য উন্নত প্যাটার্নগুলো অধ্যায় ৮-এ একত্র করা হয়েছে

#### উন্নত করা হয়েছে
- **ব্যবহারকারীর অভিজ্ঞতা**: স্পষ্ট নেভিগেশন ব্রেডক্রাম্ব ও অধ্যায়ের অগ্রগতির নির্দেশক
- **অ্যাক্সেসিবিলিটি**: কোর্সে সহজে চলাচলের জন্য সামঞ্জস্যপূর্ণ নেভিগেশন প্যাটার্ন
- **পেশাদার উপস্থাপনা**: একাডেমিক ও করপোরেট প্রশিক্ষণের উপযোগী বিশ্ববিদ্যালয়-ধাঁচের কোর্স কাঠামো
- **শেখার দক্ষতা**: উন্নত বিন্যাসের মাধ্যমে প্রাসঙ্গিক বিষয়বস্তু খুঁজতে কম সময় লাগে

#### প্রযুক্তিগত বাস্তবায়ন
- **নেভিগেশন হেডার**: ৪০টিরও বেশি ডকুমেন্টেশন ফাইলে অধ্যায়ভিত্তিক নেভিগেশন মানসম্মত করা হয়েছে
- **ফুটার নেভিগেশন**: সামঞ্জস্যপূর্ণ অগ্রগতির নির্দেশনা ও অধ্যায় সমাপ্তির নির্দেশক
- **আন্তঃলিংক**: সম্পর্কিত ধারণাগুলো যুক্ত করার জন্য বিস্তৃত অভ্যন্তরীণ লিংক ব্যবস্থা
- **অধ্যায় ম্যাপিং**: টেমপ্লেট ও উদাহরণগুলো শেখার লক্ষ্যের সঙ্গে স্পষ্টভাবে যুক্ত

#### অধ্যয়ন নির্দেশিকা উন্নয়ন
- **📚 বিস্তৃত শেখার লক্ষ্য**: ৮-অধ্যায়ের ব্যবস্থার সঙ্গে সামঞ্জস্য রেখে অধ্যয়ন নির্দেশিকা পুনর্গঠন
- **🎯 অধ্যায়ভিত্তিক মূল্যায়ন**: প্রতিটি অধ্যায়ে নির্দিষ্ট শেখার লক্ষ্য ও ব্যবহারিক অনুশীলন রয়েছে
- **📋 অগ্রগতি অনুসরণ**: পরিমাপযোগ্য ফলাফল ও সমাপ্তির চেকলিস্টসহ সাপ্তাহিক শেখার সময়সূচি
- **❓ মূল্যায়নের প্রশ্ন**: পেশাদার ফলাফলসহ প্রতিটি অধ্যায়ের জ্ঞান যাচাইয়ের প্রশ্ন
- **🛠ব্যবহারিক অনুশীলন**: বাস্তব ডিপ্লয়মেন্ট পরিস্থিতি ও সমস্যা সমাধান নিয়ে হাতে-কলমে কার্যক্রম
- **📊 দক্ষতার অগ্রগতি**: ক্যারিয়ার উন্নয়নে গুরুত্ব দিয়ে প্রাথমিক ধারণা থেকে এন্টারপ্রাইজ প্যাটার্নে স্পষ্ট অগ্রগতি
- **🎓 সার্টিফিকেশন কাঠামো**: পেশাগত উন্নয়নের ফলাফল ও কমিউনিটি স্বীকৃতি ব্যবস্থা
- **⏱সময়রেখা ব্যবস্থাপনা**: মাইলফলক যাচাইসহ কাঠামোবদ্ধ ১০-সপ্তাহের শেখার পরিকল্পনা

### [v3.1.0] - 2025-09-17

#### উন্নত মাল্টি-এজেন্ট AI সমাধান
**এই সংস্করণে আরও ভালো এজেন্ট নামকরণ ও উন্নত ডকুমেন্টেশনের মাধ্যমে মাল্টি-এজেন্ট রিটেইল সমাধান উন্নত করা হয়েছে.**

#### পরিবর্তিত
- **মাল্টি-এজেন্ট পরিভাষা**: আরও স্পষ্টভাবে বোঝার জন্য রিটেইল মাল্টি-এজেন্ট সমাধানজুড়ে “Cora agent”-এর বদলে “Customer agent” ব্যবহার করা হয়েছে
- **এজেন্ট আর্কিটেকচার**: সামঞ্জস্যপূর্ণ “Customer agent” নামকরণ ব্যবহার করতে সব ডকুমেন্টেশন, ARM টেমপ্লেট ও কোড উদাহরণ হালনাগাদ করা হয়েছে
- **কনফিগারেশন উদাহরণ**: হালনাগাদ নামকরণ রীতি অনুসারে এজেন্ট কনফিগারেশন প্যাটার্ন আধুনিক করা হয়েছে
- **ডকুমেন্টেশনের সামঞ্জস্য**: সব উল্লেখে পেশাদার ও বর্ণনামূলক এজেন্টের নাম ব্যবহৃত হয়েছে তা নিশ্চিত করা হয়েছে

#### উন্নত করা হয়েছে
- **ARM টেমপ্লেট প্যাকেজ**: Customer agent-এর উল্লেখসহ retail-multiagent-arm-template হালনাগাদ করা হয়েছে
- **আর্কিটেকচার ডায়াগ্রাম**: হালনাগাদ এজেন্ট নামকরণসহ Mermaid ডায়াগ্রাম নতুন করে সাজানো হয়েছে
- **কোড উদাহরণ**: Python ক্লাস ও বাস্তবায়নের উদাহরণে এখন CustomerAgent নাম ব্যবহার করা হয়েছে
- **এনভায়রনমেন্ট ভেরিয়েবল**: সব ডিপ্লয়মেন্ট স্ক্রিপ্ট হালনাগাদ করা হয়েছে, যাতে ব্যবহার হয় CUSTOMER_AGENT_NAME রীতি

#### উন্নত করা হয়েছে
- **ডেভেলপার অভিজ্ঞতা**: ডকুমেন্টেশনে এজেন্টের ভূমিকা ও দায়িত্ব আরও স্পষ্ট
- **প্রোডাকশনের প্রস্তুতি**: এন্টারপ্রাইজ নামকরণ রীতির সঙ্গে আরও ভালো সামঞ্জস্য
- **শেখার উপকরণ**: শিক্ষামূলক উদ্দেশ্যে আরও সহজবোধ্য এজেন্ট নামকরণ
- **টেমপ্লেটের ব্যবহারযোগ্যতা**: এজেন্টের কার্যাবলি ও ডিপ্লয়মেন্ট প্যাটার্ন সহজে বোঝা যায়

#### প্রযুক্তিগত বিবরণ
- CustomerAgent-এর উল্লেখসহ Mermaid আর্কিটেকচার ডায়াগ্রাম হালনাগাদ করা হয়েছে
- Python উদাহরণে CoraAgent ক্লাসের নামের বদলে CustomerAgent ব্যবহার করা হয়েছে
- “customer” এজেন্টের ধরন ব্যবহার করতে ARM টেমপ্লেটের JSON কনফিগারেশন পরিবর্তন করা হয়েছে
- এনভায়রনমেন্ট ভেরিয়েবল CORA থেকে হালনাগাদ করা হয়েছে_AGENT_* থেকে CUSTOMER_AGENT_* প্যাটার্নে
- সব ডিপ্লয়মেন্ট কমান্ড ও কনটেইনার কনফিগারেশন নতুন করে সাজানো হয়েছে

### [v3.0.0] - 2025-09-12

#### বড় পরিবর্তন - AI ডেভেলপারকেন্দ্রিকতা ও Microsoft Foundry সংযুক্তি
**এই সংস্করণে Microsoft Foundry সংযুক্তিসহ রিপোজিটরিটিকে AI-কেন্দ্রিক একটি বিস্তৃত শেখার রিসোর্সে রূপান্তর করা হয়েছে.**

#### সংযোজিত
- **🤖 AI-প্রথম শেখার পথ**: AI ডেভেলপার ও ইঞ্জিনিয়ারদের অগ্রাধিকার দিয়ে সম্পূর্ণ পুনর্গঠন
- **Microsoft Foundry সংযুক্তি নির্দেশিকা**: Microsoft Foundry পরিষেবার সঙ্গে AZD সংযোগের জন্য বিস্তৃত ডকুমেন্টেশন
- **AI মডেল ডিপ্লয়মেন্ট প্যাটার্ন**: মডেল নির্বাচন, কনফিগারেশন ও প্রোডাকশন ডিপ্লয়মেন্ট কৌশল নিয়ে বিস্তারিত নির্দেশিকা
- **AI ওয়ার্কশপ ল্যাব**: AI অ্যাপ্লিকেশনকে AZD-তে ডিপ্লয়যোগ্য সমাধানে রূপান্তরের জন্য ২–৩ ঘণ্টার হাতে-কলমে ওয়ার্কশপ
- **প্রোডাকশন AI-এর সেরা অনুশীলন**: AI ওয়ার্কলোড স্কেল, মনিটর ও সুরক্ষিত করার জন্য এন্টারপ্রাইজ-প্রস্তুত প্যাটার্ন
- **AI-নির্দিষ্ট সমস্যা সমাধানের নির্দেশিকা**: Microsoft Foundry Models, Cognitive Services ও AI ডিপ্লয়মেন্ট-সংক্রান্ত সমস্যার বিস্তৃত সমাধান নির্দেশিকা
- **AI টেমপ্লেট গ্যালারি**: জটিলতার রেটিংসহ নির্বাচিত Microsoft Foundry টেমপ্লেটের সংগ্রহ
- **ওয়ার্কশপের উপকরণ**: হাতে-কলমে ল্যাব ও রেফারেন্স উপকরণসহ সম্পূর্ণ ওয়ার্কশপ কাঠামো

#### উন্নত করা হয়েছে
- **README কাঠামো**: Microsoft Foundry Discord-এর ৪৫% কমিউনিটি আগ্রহের তথ্যসহ AI ডেভেলপারকেন্দ্রিক
- **শেখার পথ**: শিক্ষার্থী ও DevOps ইঞ্জিনিয়ারদের প্রচলিত পথের পাশাপাশি AI ডেভেলপারদের জন্য স্বতন্ত্র শেখার যাত্রা
- **টেমপ্লেট সুপারিশ**: azure-search-openai-demo, contoso-chat এবং openai-chat-app-quickstart-সহ নির্বাচিত AI টেমপ্লেট
- **কমিউনিটি সংযুক্তি**: AI-নির্দিষ্ট চ্যানেল ও আলোচনাসহ উন্নত Discord কমিউনিটি সহায়তা

#### নিরাপত্তা ও প্রোডাকশনকেন্দ্রিকতা
- **Managed Identity প্যাটার্ন**: AI-নির্দিষ্ট প্রমাণীকরণ ও নিরাপত্তা কনফিগারেশন
- **খরচ অপ্টিমাইজেশন**: AI ওয়ার্কলোডের জন্য টোকেন ব্যবহার ট্র্যাকিং ও বাজেট নিয়ন্ত্রণ
- **মাল্টি-রিজিয়ন ডিপ্লয়মেন্ট**: বিশ্বব্যাপী AI অ্যাপ্লিকেশন ডিপ্লয়মেন্টের কৌশল
- **পারফরম্যান্স মনিটরিং**: AI-নির্দিষ্ট মেট্রিক ও Application Insights সংযুক্তি

#### ডকুমেন্টেশনের মান
- **রৈখিক কোর্স কাঠামো**: শিক্ষানবিশ থেকে উন্নত AI ডিপ্লয়মেন্ট প্যাটার্ন পর্যন্ত যৌক্তিক অগ্রগতি
- **যাচাইকৃত URL**: সব বাহ্যিক রিপোজিটরি লিংক যাচাই করা হয়েছে এবং সেগুলোতে প্রবেশ করা যায়
- **সম্পূর্ণ রেফারেন্স**: সব অভ্যন্তরীণ ডকুমেন্টেশন লিংক যাচাই করা হয়েছে এবং কার্যকর
- **প্রোডাকশনের জন্য প্রস্তুত**: বাস্তব উদাহরণসহ এন্টারপ্রাইজ ডিপ্লয়মেন্ট প্যাটার্ন

### [v2.0.0] - 2025-09-09

#### বড় পরিবর্তন - রিপোজিটরি পুনর্গঠন ও পেশাদার উন্নয়ন
**এই সংস্করণে রিপোজিটরির কাঠামো ও বিষয়বস্তুর উপস্থাপনায় উল্লেখযোগ্য পরিবর্তন আনা হয়েছে.**

#### সংযোজিত
- **কাঠামোবদ্ধ শেখার কাঠামো**: এখন সব ডকুমেন্টেশন পৃষ্ঠায় ভূমিকা, শেখার লক্ষ্য ও শেখার ফলাফল বিভাগ রয়েছে
- **নেভিগেশন ব্যবস্থা**: যুক্ত করা হয়েছে: পূর্ববর্তী/নির্দেশিত শেখার অগ্রগতির জন্য সব ডকুমেন্টেশনে পরবর্তী পাঠের লিংক
- **অধ্যয়ন নির্দেশিকা**: শেখার লক্ষ্য, অনুশীলন ও মূল্যায়ন উপকরণসহ বিস্তৃত study-guide.md
- **পেশাদার উপস্থাপনা**: অ্যাক্সেসিবিলিটি ও পেশাদার চেহারা উন্নত করতে সব ইমোজি আইকন সরানো হয়েছে
- **উন্নত বিষয়বস্তু কাঠামো**: শেখার উপকরণের বিন্যাস ও প্রবাহ উন্নত করা হয়েছে

#### পরিবর্তিত
- **ডকুমেন্টেশন বিন্যাস**: শেখাকেন্দ্রিক সামঞ্জস্যপূর্ণ কাঠামো দিয়ে সব ডকুমেন্টেশন মানসম্মত করা হয়েছে
- **নেভিগেশন প্রবাহ**: সব শেখার উপকরণে যৌক্তিক অগ্রগতি বাস্তবায়িত হয়েছে
- **বিষয়বস্তুর উপস্থাপনা**: স্পষ্ট ও পেশাদার বিন্যাসের পরিবর্তে ব্যবহৃত সাজসজ্জার উপাদান সরানো হয়েছে
- **লিংকের কাঠামো**: নতুন নেভিগেশন ব্যবস্থা সমর্থনে সব অভ্যন্তরীণ লিংক হালনাগাদ করা হয়েছে

#### উন্নত করা হয়েছে
- **অ্যাক্সেসিবিলিটি**: স্ক্রিন রিডারের সঙ্গে আরও ভালো সামঞ্জস্যের জন্য ইমোজির ওপর নির্ভরতা সরানো হয়েছে
- **পেশাদার চেহারা**: এন্টারপ্রাইজ পর্যায়ের শেখার উপযোগী পরিচ্ছন্ন, একাডেমিক-ধাঁচের উপস্থাপনা
- **শেখার অভিজ্ঞতা**: প্রতিটি পাঠের সুস্পষ্ট লক্ষ্য ও ফলাফলসহ কাঠামোবদ্ধ পদ্ধতি
- **বিষয়বস্তুর বিন্যাস**: সম্পর্কিত বিষয়গুলোর মধ্যে আরও ভালো যৌক্তিক প্রবাহ ও সংযোগ

### [v1.0.0] - 2025-09-09

#### প্রাথমিক রিলিজ - AZD শেখার বিস্তৃত রিপোজিটরি

#### সংযোজিত
- **মূল ডকুমেন্টেশন কাঠামো**
  - শুরু করার সম্পূর্ণ নির্দেশিকা সিরিজ
  - ডিপ্লয়মেন্ট ও প্রভিশনিংয়ের বিস্তৃত ডকুমেন্টেশন
  - বিস্তারিত সমস্যা সমাধানের রিসোর্স ও ডিবাগিং নির্দেশিকা
  - ডিপ্লয়মেন্ট-পূর্ব যাচাইকরণ সরঞ্জাম ও পদ্ধতি

- **শুরু করার মডিউল**
  - AZD-এর মৌলিক বিষয়: মূল ধারণা ও পরিভাষা
  - ইনস্টলেশন নির্দেশিকা: প্ল্যাটফর্মভিত্তিক সেটআপের নির্দেশনা
  - কনফিগারেশন নির্দেশিকা: এনভায়রনমেন্ট সেটআপ ও প্রমাণীকরণ
  - প্রথম প্রজেক্ট টিউটোরিয়াল: ধাপে ধাপে হাতে-কলমে শেখা

- **ডিপ্লয়মেন্ট ও প্রভিশনিং মডিউল**
  - ডিপ্লয়মেন্ট নির্দেশিকা: সম্পূর্ণ কর্মপ্রবাহের ডকুমেন্টেশন
  - প্রভিশনিং নির্দেশিকা: Bicep দিয়ে কোড হিসেবে অবকাঠামো
  - প্রোডাকশন ডিপ্লয়মেন্টের সেরা অনুশীলন
  - মাল্টি-সার্ভিস আর্কিটেকচারের প্যাটার্ন

- **ডিপ্লয়মেন্ট-পূর্ব যাচাইকরণ মডিউল**
  - সক্ষমতা পরিকল্পনা: Azure রিসোর্সের প্রাপ্যতা যাচাই
  - SKU নির্বাচন: সার্ভিস স্তর নির্বাচনের বিস্তৃত নির্দেশনা
  - প্রি-ফ্লাইট যাচাই: স্বয়ংক্রিয় যাচাইকরণ স্ক্রিপ্ট (PowerShell ও Bash)
  - খরচ অনুমান ও বাজেট পরিকল্পনার সরঞ্জাম

- **সমস্যা সমাধান মডিউল**
  - সাধারণ সমস্যা: প্রায়ই দেখা যায় এমন সমস্যা ও সমাধান
  - ডিবাগিং নির্দেশিকা: পদ্ধতিগত সমস্যা সমাধানের কৌশল
  - উন্নত ডায়াগনস্টিক কৌশল ও সরঞ্জাম
  - পারফরম্যান্স মনিটরিং ও অপ্টিমাইজেশন

- **রিসোর্স ও রেফারেন্স**
  - কমান্ড চিট শিট: প্রয়োজনীয় কমান্ডের দ্রুত রেফারেন্স
  - শব্দকোষ: পরিভাষা ও সংক্ষিপ্ত রূপের বিস্তৃত সংজ্ঞা
  - FAQ: সাধারণ প্রশ্নের বিস্তারিত উত্তর
  - বাহ্যিক রিসোর্সের লিংক ও কমিউনিটি সংযোগ

- **উদাহরণ ও টেমপ্লেট**
  - সাধারণ ওয়েব অ্যাপ্লিকেশনের উদাহরণ
  - স্ট্যাটিক ওয়েবসাইট ডিপ্লয়মেন্ট টেমপ্লেট
  - কনটেইনার অ্যাপ্লিকেশন কনফিগারেশন
  - ডেটাবেস সংযুক্তির প্যাটার্ন
  - মাইক্রোসার্ভিস আর্কিটেকচারের উদাহরণ
  - সার্ভারলেস ফাংশন বাস্তবায়ন

#### বৈশিষ্ট্য
- **একাধিক প্ল্যাটফর্ম সমর্থন**: Windows, macOS ও Linux-এর ইনস্টলেশন ও কনফিগারেশন নির্দেশিকা
- **একাধিক দক্ষতার স্তর**: শিক্ষার্থী থেকে পেশাদার ডেভেলপার—সবার জন্য তৈরি বিষয়বস্তু
- **ব্যবহারিক দৃষ্টিভঙ্গি**: হাতে-কলমে উদাহরণ ও বাস্তব পরিস্থিতি
- **বিস্তৃত বিষয়াবলি**: মৌলিক ধারণা থেকে উন্নত এন্টারপ্রাইজ প্যাটার্ন পর্যন্ত
- **নিরাপত্তা-প্রথম পদ্ধতি**: সর্বত্র সংযুক্ত নিরাপত্তার সেরা অনুশীলন
- **খরচ অপ্টিমাইজেশন**: সাশ্রয়ী ডিপ্লয়মেন্ট ও রিসোর্স ব্যবস্থাপনার নির্দেশনা

#### ডকুমেন্টেশনের মান
- **বিস্তারিত কোড উদাহরণ**: ব্যবহারিক ও পরীক্ষিত কোড নমুনা
- **ধাপে ধাপে নির্দেশনা**: স্পষ্ট ও কার্যকর নির্দেশনা
- **বিস্তৃত ত্রুটি ব্যবস্থাপনা**: সাধারণ সমস্যার সমাধান নির্দেশিকা
- **সেরা অনুশীলনের সংযুক্তি**: শিল্পমান ও সুপারিশ
- **সংস্করণ সামঞ্জস্য**: সর্বশেষ Azure পরিষেবা ও azd বৈশিষ্ট্যের সঙ্গে হালনাগাদ

## ভবিষ্যতের পরিকল্পিত উন্নয়ন

### সংস্করণ ৩.১.০ (পরিকল্পিত)
#### AI প্ল্যাটফর্ম সম্প্রসারণ
- **একাধিক মডেল সমর্থন**: Hugging Face, Azure Machine Learning ও কাস্টম মডেলের জন্য সংযুক্তির প্যাটার্ন
- **AI এজেন্ট ফ্রেমওয়ার্ক**: LangChain, Semantic Kernel ও AutoGen ডিপ্লয়মেন্টের টেমপ্লেট
- **উন্নত RAG প্যাটার্ন**: Azure AI Search-এর বাইরের ভেক্টর ডেটাবেসের বিকল্প (Pinecone, Weaviate ইত্যাদি)
- **AI পর্যবেক্ষণযোগ্যতা**: মডেলের পারফরম্যান্স, টোকেন ব্যবহার ও উত্তরের গুণমানের উন্নত মনিটরিং

#### ডেভেলপার অভিজ্ঞতা
- **VS Code এক্সটেনশন**: সমন্বিত AZD + Microsoft Foundry ডেভেলপমেন্ট অভিজ্ঞতা
- **GitHub Copilot সংযুক্তি**: AI-সহায়তায় AZD টেমপ্লেট তৈরি
- **ইন্টারঅ্যাকটিভ টিউটোরিয়াল**: AI পরিস্থিতির জন্য স্বয়ংক্রিয় যাচাইকরণসহ হাতে-কলমে কোডিং অনুশীলন
- **ভিডিও বিষয়বস্তু**: দৃশ্যের মাধ্যমে শিখতে আগ্রহীদের জন্য AI ডিপ্লয়মেন্টবিষয়ক সহায়ক ভিডিও টিউটোরিয়াল

### সংস্করণ ৪.০.০ (পরিকল্পিত)
#### এন্টারপ্রাইজ AI প্যাটার্ন
- **গভর্ন্যান্স কাঠামো**: AI মডেল গভর্ন্যান্স, কমপ্লায়েন্স ও অডিট ট্রেইল
- **মাল্টি-টেন্যান্ট AI**: আলাদা AI পরিষেবার মাধ্যমে একাধিক গ্রাহককে সেবা দেওয়ার প্যাটার্ন
- **এজ AI ডিপ্লয়মেন্ট**: Azure IoT Edge ও কনটেইনার ইনস্ট্যান্সের সঙ্গে সংযুক্তি
- **হাইব্রিড ক্লাউড AI**: AI ওয়ার্কলোডের জন্য মাল্টি-ক্লাউড ও হাইব্রিড ডিপ্লয়মেন্ট প্যাটার্ন

#### উন্নত বৈশিষ্ট্য
- **AI পাইপলাইন স্বয়ংক্রিয়করণ**: Azure Machine Learning পাইপলাইনের সঙ্গে MLOps সংযুক্তি
- **উন্নত নিরাপত্তা**: জিরো-ট্রাস্ট প্যাটার্ন, প্রাইভেট এন্ডপয়েন্ট ও উন্নত হুমকি প্রতিরোধ
- **পারফরম্যান্স অপ্টিমাইজেশন**: উচ্চ-থ্রুপুট AI অ্যাপ্লিকেশনের জন্য উন্নত টিউনিং ও স্কেলিং কৌশল
- **বিশ্বব্যাপী বিতরণ**: AI অ্যাপ্লিকেশনের জন্য কনটেন্ট ডেলিভারি ও এজ ক্যাশিং প্যাটার্ন

### সংস্করণ ৩.০.০ (পরিকল্পিত) - বর্তমান রিলিজ দ্বারা প্রতিস্থাপিত
#### প্রস্তাবিত সংযোজন - এখন v3.0.0-তে বাস্তবায়িত
- ✅ **AI-কেন্দ্রিক বিষয়বস্তু**: Microsoft Foundry-এর সঙ্গে বিস্তৃত সংযুক্তি (সম্পন্ন)
- ✅ **ইন্টারঅ্যাকটিভ টিউটোরিয়াল**: হাতে-কলমে AI ওয়ার্কশপ ল্যাব (সম্পন্ন)
- ✅ **উন্নত নিরাপত্তা মডিউল**: AI-নির্দিষ্ট নিরাপত্তা প্যাটার্ন (সম্পন্ন)
- ✅ **কর্মক্ষমতা অপ্টিমাইজেশন**: AI ওয়ার্কলোড টিউনিং কৌশল (সম্পন্ন)

### সংস্করণ 2.1.0 (পরিকল্পিত) - v3.0.0-এ আংশিকভাবে বাস্তবায়িত
#### ক্ষুদ্র উন্নয়ন—কিছু বর্তমান রিলিজে সম্পন্ন
- ✅ **অতিরিক্ত উদাহরণ**: AI-কেন্দ্রিক ডেপ্লয়মেন্ট পরিস্থিতি (সম্পন্ন)
- ✅ **বিস্তৃত FAQ**: AI-নির্দিষ্ট প্রশ্ন ও সমস্যা সমাধান (সম্পন্ন)
- **টুল ইন্টিগ্রেশন**: IDE ও এডিটর ইন্টিগ্রেশন নির্দেশিকার উন্নয়ন
- ✅ **পর্যবেক্ষণ সম্প্রসারণ**: AI-নির্দিষ্ট পর্যবেক্ষণ ও সতর্কীকরণ প্যাটার্ন (সম্পন্ন)

#### ভবিষ্যৎ রিলিজের জন্য এখনও পরিকল্পিত
- **মোবাইল-বান্ধব ডকুমেন্টেশন**: মোবাইলে শেখার জন্য রেসপনসিভ ডিজাইন
- **অফলাইনে অ্যাক্সেস**: ডাউনলোডযোগ্য ডকুমেন্টেশন প্যাকেজ
- **উন্নত IDE ইন্টিগ্রেশন**: AZD + AI ওয়ার্কফ্লোর জন্য VS Code এক্সটেনশন
- **কমিউনিটি ড্যাশবোর্ড**: রিয়েল-টাইম কমিউনিটি মেট্রিক এবং অবদান ট্র্যাকিং

## চেঞ্জলগে অবদান রাখা

### পরিবর্তনের প্রতিবেদন করা
এই রিপোজিটরিতে অবদান রাখার সময়, চেঞ্জলগের এন্ট্রিগুলোতে যেন থাকে:

1. **সংস্করণ নম্বর**: সেম্যান্টিক ভার্সনিং অনুসরণ করে (major.minor.patch)
2. **তারিখ**: YYYY-MM-DD ফরম্যাটে রিলিজ বা আপডেটের তারিখ
3. **বিভাগ**: যোগ করা হয়েছে, পরিবর্তন করা হয়েছে, অবচিত, সরানো হয়েছে, সংশোধন করা হয়েছে, নিরাপত্তা
4. **স্পষ্ট বিবরণ**: কী পরিবর্তন হয়েছে তার সংক্ষিপ্ত বিবরণ
5. **প্রভাব মূল্যায়ন**: পরিবর্তনগুলো বিদ্যমান ব্যবহারকারীদের কীভাবে প্রভাবিত করে

### পরিবর্তনের বিভাগসমূহ

#### যোগ করা হয়েছে
- নতুন বৈশিষ্ট্য, ডকুমেন্টেশন বিভাগ বা সক্ষমতা
- নতুন উদাহরণ, টেমপ্লেট বা শেখার উপকরণ
- অতিরিক্ত টুল, স্ক্রিপ্ট বা ইউটিলিটি

#### পরিবর্তন করা হয়েছে
- বিদ্যমান কার্যকারিতা বা ডকুমেন্টেশনের পরিবর্তন
- স্পষ্টতা বা নির্ভুলতা বাড়ানোর আপডেট
- বিষয়বস্তু বা বিন্যাস পুনর্গঠন

#### অবচিত
- যেসব বৈশিষ্ট্য বা পদ্ধতি ধীরে ধীরে বন্ধ করা হচ্ছে
- যেসব ডকুমেন্টেশন বিভাগ সরানোর জন্য নির্ধারিত
- যেসব পদ্ধতির আরও ভালো বিকল্প রয়েছে

#### সরানো হয়েছে
- যেসব বৈশিষ্ট্য, ডকুমেন্টেশন বা উদাহরণ আর প্রাসঙ্গিক নয়
- সেকেলে তথ্য বা অবচিত পদ্ধতি
- পুনরাবৃত্ত বা একত্রিত করা বিষয়বস্তু

#### সংশোধন করা হয়েছে
- ডকুমেন্টেশন বা কোডের ত্রুটি সংশোধন
- জানানো সমস্যা বা ত্রুটির সমাধান
- নির্ভুলতা বা কার্যকারিতার উন্নতি

#### নিরাপত্তা
- নিরাপত্তা-সম্পর্কিত উন্নতি বা সংশোধন
- নিরাপত্তার সর্বোত্তম অনুশীলনের আপডেট
- নিরাপত্তাজনিত দুর্বলতার সমাধান

### সেম্যান্টিক ভার্সনিং নির্দেশিকা

#### মেজর সংস্করণ (X.0.0)
- ব্রেকিং পরিবর্তন, যার জন্য ব্যবহারকারীর পদক্ষেপ প্রয়োজন
- বিষয়বস্তু বা বিন্যাসের উল্লেখযোগ্য পুনর্গঠন
- মৌলিক পদ্ধতি বা কৌশল পরিবর্তনকারী পরিবর্তন

#### মাইনর সংস্করণ (X.Y.0)
- নতুন বৈশিষ্ট্য বা বিষয়বস্তু সংযোজন
- পূর্ববর্তী সংস্করণের সঙ্গে সামঞ্জস্য বজায় রেখে করা উন্নয়ন
- অতিরিক্ত উদাহরণ, টুল বা রিসোর্স

#### প্যাচ সংস্করণ (X.Y.Z)
- বাগ সংশোধন ও ত্রুটি নিরসন
- বিদ্যমান বিষয়বস্তুর ক্ষুদ্র উন্নতি
- ব্যাখ্যা ও ছোটখাটো উন্নয়ন

## কমিউনিটির মতামত ও পরামর্শ

এই শেখার রিসোর্সটির উন্নতির জন্য আমরা সক্রিয়ভাবে কমিউনিটির মতামত জানাতে উৎসাহিত করি:

### কীভাবে মতামত জানাবেন
- **GitHub Issues**: সমস্যার প্রতিবেদন করুন বা উন্নতির পরামর্শ দিন (AI-নির্দিষ্ট সমস্যা জানাতে পারেন)
- **Discord আলোচনা**: ধারণা শেয়ার করুন এবং Microsoft Foundry কমিউনিটির সঙ্গে যুক্ত হন
- **পুল রিকোয়েস্ট**: বিষয়বস্তুতে সরাসরি উন্নতি যোগ করুন, বিশেষত AI টেমপ্লেট ও নির্দেশিকায়
- **Microsoft Foundry Discord**: অংশ নিন #AZD + AI আলোচনা বিষয়ক Azure চ্যানেল
- **কমিউনিটি ফোরাম**: Azure ডেভেলপারদের বৃহত্তর আলোচনায় অংশ নিন

### মতামতের বিভাগসমূহ
- **AI বিষয়বস্তুর নির্ভুলতা**: AI পরিষেবা ইন্টিগ্রেশন ও ডেপ্লয়মেন্ট-সংক্রান্ত তথ্যের সংশোধন
- **শেখার অভিজ্ঞতা**: AI ডেভেলপারদের শেখার ধারা আরও উন্নত করার পরামর্শ
- **অনুপস্থিত AI বিষয়বস্তু**: অতিরিক্ত AI টেমপ্লেট, প্যাটার্ন বা উদাহরণের অনুরোধ
- **অ্যাক্সেসিবিলিটি**: বিভিন্ন ধরনের শেখার চাহিদার জন্য উন্নতি
- **AI টুল ইন্টিগ্রেশন**: AI ডেভেলপমেন্ট ওয়ার্কফ্লোর আরও ভালো ইন্টিগ্রেশনের পরামর্শ
- **প্রোডাকশন AI প্যাটার্ন**: এন্টারপ্রাইজ AI ডেপ্লয়মেন্ট প্যাটার্নের অনুরোধ

### সাড়া দেওয়ার অঙ্গীকার
- **ইস্যুতে সাড়া**: জানানো সমস্যার ক্ষেত্রে ৪৮ ঘণ্টার মধ্যে
- **বৈশিষ্ট্যের অনুরোধ**: এক সপ্তাহের মধ্যে মূল্যায়ন
- **কমিউনিটির অবদান**: এক সপ্তাহের মধ্যে পর্যালোচনা
- **নিরাপত্তা সমস্যা**: দ্রুত সাড়াসহ সর্বোচ্চ অগ্রাধিকার

## রক্ষণাবেক্ষণের সময়সূচি

### নিয়মিত আপডেট
- **মাসিক পর্যালোচনা**: বিষয়বস্তুর নির্ভুলতা ও লিংক যাচাই
- **ত্রৈমাসিক আপডেট**: বিষয়বস্তুর বড় সংযোজন ও উন্নতি
- **ছয় মাস অন্তর পর্যালোচনা**: ব্যাপক পুনর্গঠন ও উন্নয়ন
- **বার্ষিক রিলিজ**: উল্লেখযোগ্য উন্নতিসহ মেজর সংস্করণের আপডেট

### পর্যবেক্ষণ ও গুণমান নিশ্চিতকরণ
- **স্বয়ংক্রিয় পরীক্ষা**: কোডের উদাহরণ ও লিংকের নিয়মিত যাচাই
- **কমিউনিটির মতামত অন্তর্ভুক্তি**: ব্যবহারকারীর পরামর্শ নিয়মিত অন্তর্ভুক্ত করা
- **প্রযুক্তি আপডেট**: সর্বশেষ Azure পরিষেবা ও azd রিলিজের সঙ্গে সামঞ্জস্য
- **অ্যাক্সেসিবিলিটি অডিট**: অন্তর্ভুক্তিমূলক ডিজাইন নীতির নিয়মিত পর্যালোচনা

## সংস্করণ সহায়তা নীতি

### বর্তমান সংস্করণের সহায়তা
- **সর্বশেষ মেজর সংস্করণ**: নিয়মিত আপডেটসহ পূর্ণ সহায়তা
- **পূর্ববর্তী মেজর সংস্করণ**: ১২ মাসের জন্য নিরাপত্তা আপডেট ও গুরুত্বপূর্ণ সংশোধন
- **লিগ্যাসি সংস্করণ**: শুধু কমিউনিটি সহায়তা, কোনো আনুষ্ঠানিক আপডেট নেই

### মাইগ্রেশন নির্দেশিকা
মেজর সংস্করণ প্রকাশিত হলে আমরা সরবরাহ করি:
- **মাইগ্রেশন নির্দেশিকা**: ধাপে ধাপে স্থানান্তরের নির্দেশনা
- **সামঞ্জস্য-সংক্রান্ত নোট**: ব্রেকিং পরিবর্তন সম্পর্কে বিস্তারিত
- **টুল সহায়তা**: মাইগ্রেশনে সহায়তার জন্য স্ক্রিপ্ট বা ইউটিলিটি
- **কমিউনিটি সহায়তা**: মাইগ্রেশন-সংক্রান্ত প্রশ্নের জন্য নির্দিষ্ট ফোরাম

---

**নেভিগেশন**
- **আগের পাঠ**: [অধ্যয়ন নির্দেশিকা](resources/study-guide.md)
- **পরের পাঠ**: ফিরে যান [প্রধান README](README.md)

**আপডেট পেতে থাকুন**: শেখার উপকরণের নতুন রিলিজ ও গুরুত্বপূর্ণ আপডেটের বিজ্ঞপ্তি পেতে এই রিপোজিটরিটি ওয়াচ করুন।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->