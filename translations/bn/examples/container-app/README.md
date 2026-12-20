# AZD-সহ Container App স্থাপনার উদাহরণ

এই ডিরেক্টরিতে সোর্স কোড, Dockerfile-সহ দুটি শেখার নমুনা রয়েছে,
Bicep অবকাঠামো এবং `azure.yaml`। কোনোটিই প্রোডাকশন ব্যবহারের জন্য সম্পূর্ণ নিরাপদভাবে প্রস্তুত নয়।

## একটি উদাহরণ বেছে নিন

| নমুনা | যা বাস্তবায়ন করা হয়েছে | পূর্বশর্ত |
|---|---|---|
| [সাধারণ Flask API](../../../../examples/container-app/simple-flask-api) | একটি Python CRUD API, মেমরিতে সংরক্ষিত আইটেম, হেলথ প্রোব, HTTP স্কেলিং | CLI ও HTTP সম্পর্কে প্রাথমিক ধারণা |
| [দুই-সার্ভিসের মাইক্রোসার্ভিস](../../../../examples/container-app/microservices) | Node.js গেটওয়ে, অভ্যন্তরীণ কেবল-পঠনযোগ্য Python পণ্য পরিষেবা, টেলিমেট্রি ও স্কেলিং | আগে একক-সার্ভিসের নমুনাটি সম্পন্ন করুন |

সেটআপ ও যাচাইসহ ৩০–৬০ মিনিট সময় রাখুন। Azure-এ সংস্থান তৈরির সময় ভিন্ন হতে পারে।

## পূর্বশর্ত

- [Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/install-azd)
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) যাচাইকরণ কমান্ডের জন্য
- এই কনটেইনার ইমেজগুলো তৈরি করতে Docker এবং চালু থাকা Docker daemon
- সংস্থান তৈরি করার অনুমতি ও পর্যাপ্ত আঞ্চলিক কোটা-সহ একটি Azure সাবস্ক্রিপশন
- শেল উদাহরণগুলোর জন্য Bash, অথবা সমতুল্য PowerShell কমান্ড

```bash
azd version
az version
docker info
azd auth login
az login
```

দুটি টুলের লগইন সেশন আলাদা। azd-এর একটি বর্তমান স্থিতিশীল সংস্করণ ব্যবহার করুন; পর্যালোচনার সময়কার
যাচাইকৃত রিলিজ (2026-12-10) হলো 1.40.1। পুরোনো ন্যূনতম সংস্করণ-সংক্রান্ত দাবিগুলো
সামঞ্জস্যের নিশ্চয়তা নয়।

## দ্রুত শুরু

রিপোজিটরির মূল ডিরেক্টরি থেকে:

```bash
cd examples/container-app/simple-flask-api
azd env new flask-demo
azd up
API_URL=$(azd env get-value API_ENDPOINT)
curl --fail-with-body "${API_URL}/health"
```

প্রত্যাশিত ফল: HTTP 200, সঙ্গে `"status": "healthy"`। নমুনার README অনুসরণ করে একটি আইটেম তৈরি,
পড়া, হালনাগাদ ও মুছে ফেলুন, এবং লগ পরীক্ষা করুন।

```mermaid
flowchart LR
    Code[Source + Dockerfile] --> Build[azd builds and publishes image]
    Bicep[Bicep infrastructure] --> Azure[Registry + Container Apps environment]
    Build --> Deploy[Service Bicep deploys image, ingress and probes]
    Azure --> Deploy
    Deploy --> Verify[Test endpoint + inspect logs]
```

প্রাথমিকভাবে সংস্থান তৈরি করার সময় পোর্ট 80-এ একটি সর্বজনীন hello-world ইমেজ ব্যবহার করা হয়। সার্ভিস-নির্দিষ্ট
Bicep প্যারামিটার ফাইলের মাধ্যমে `azd deploy` এটি তৈরি করা অ্যাপ্লিকেশন ইমেজ দিয়ে প্রতিস্থাপন করা যায়
এবং সঠিক অ্যাপ পোর্ট/প্রোব (Flask-এর জন্য 8000/পণ্য পরিষেবার জন্য, গেটওয়ের জন্য 8080).
এই ফাইলগুলো তাদের `azure.yaml` `module` সেটিংস-সহ রাখুন।

## কনফিগারেশন: কোন পরিবর্তনে কী বদলায়

`azure.yaml` সোর্স ডিরেক্টরি, ভাষা, হোস্ট এবং স্থাপনার মডিউল নির্বাচন করে।
কনটেইনারের CPU/মেমরি, ইনগ্রেস, প্রোব, রেপ্লিকার সংখ্যা এবং স্কেলিংয়ের নিয়ম নির্ধারিত হয়
এ **Bicep-এ**, ইচ্ছামতো নয় `resources`, `scale`অথবা `regions` সার্ভিসের বৈশিষ্ট্যে।

`azd env set SOME_VALUE ...` একটি মান স্থানীয়ভাবে সংরক্ষণ করে। স্থাপিত
সংস্থানে এটি কেবল তখনই পরিবর্তন আনে, যখন কোনো প্যারামিটার, পরিবেশ ম্যাপিং বা হুক স্পষ্টভাবে সেই
মানটি ব্যবহার করে। এই উদাহরণগুলো ব্যবহার করে না `MAX_REPLICAS`, `SCALE_TO_ZERO_TIMEOUT`,
`CONTAINER_APP_REPLICA_TYPE`অথবা azd পরিবেশের মান থেকে নেওয়া কাস্টম canary সেটিংস।
সংশ্লিষ্ট Bicep সম্পাদনা করুন এবং চালান `azd up` পুনরায় সংস্থান তৈরি ও স্থাপন করতে।

অ্যাপ্লিকেশনের সোর্স রাখবেন না `infra/`. `project` অবশ্যই সোর্স
ডিরেক্টরিতে নির্দেশ করতে হবে, যেখানে Dockerfile এবং dependency manifest রয়েছে।

## পর্যবেক্ষণ ও খরচ

- `azd monitor --logs` পোর্টালের একটি ভিউ খোলে; এটি টার্মিনালের লাইভ লগ স্ট্রিম নয়।
  ব্যবহার করুন `az containerapp logs show --follow` প্রকৃত সংস্থানের নাম দিয়ে।
- সাধারণ API stdout লগ লেখে, যা Container Apps/Log Analytics-এর মাধ্যমে সংগ্রহ করা হয়।
  এতে সংস্থান তৈরি করা Application Insights স্বয়ংক্রিয়ভাবে ইন্সট্রুমেন্ট করা হয় না।
- মাইক্রোসার্ভিস গেটওয়ে Node.js Application Insights SDK ব্যবহার করে; Python
  পরিষেবাটি Flask অনুরোধ, সমর্থিত নির্ভরতা এবং অ্যাপ্লিকেশন লগের জন্য সমর্থিত Microsoft OpenTelemetry distro ব্যবহার করে,
  যখন এর connection string সেট করা হয়।
- শূন্যে স্কেল করলে কম্পিউট খরচ কমতে পারে, তবে রেজিস্ট্রি ও লগ গ্রহণের/স্টোরেজে
  তবুও খরচ হতে পারে। মাইক্রোসার্ভিসের ডিফল্ট সেটিংস রেপ্লিকা চালু রাখে।
  আপনার অঞ্চল ও ব্যবহার
  [Azure মূল্য নির্ধারণ ক্যালকুলেটরে](https://azure.microsoft.com/pricing/calculator/).

## উন্নত প্যাটার্ন — অন্তর্ভুক্ত বাস্তবায়ন নয়

এগুলো নকশার দিকনির্দেশনা, অতিরিক্ত স্থানীয় প্রকল্প বা কপি করে চালানোর মতো কোডের নমুনা নয়:

- **স্থায়ী ডেটা ও প্রমাণীকরণ:** মেমরিতে থাকা স্টোরগুলো প্রতিস্থাপন করুন এবং যোগ করুন
  Microsoft Entra ID প্রমাণীকরণ/প্রোডাকশনের আগে অনুমোদন।
- **ব্লু-গ্রিন/ক্যানারি:** Container Apps-এর একাধিক-রিভিশন মোড, রিভিশন ব্যবহার করুন
  লেবেল, ট্রাফিকের অনুপাত, স্বাস্থ্য যাচাই এবং রোলব্যাক পদ্ধতি।
  এই নমুনাগুলোতে কোনো `deploymentStrategy: canary` azd কনফিগারেশন নেই।
  দেখুন [রিভিশন ব্যবস্থাপনা](https://learn.microsoft.com/azure/container-apps/revisions).
- **একাধিক অঞ্চল:** Bicep-এ আলাদা পরিবেশ ও অ্যাপ তৈরি করুন এবং নকশা করুন
  গ্লোবাল রাউটিং ও ডেটার সামঞ্জস্য। কোনো সার্ভিস `regions` তালিকা azd-এর
  স্থাপনার পদ্ধতি নয়।
- **কিউ ওয়ার্কার:** ওয়ার্কার সোর্স, নির্ভরতা, কিউ সংস্থান, ডেটা-প্লেনের ভূমিকা-সহ একটি managed
  identity এবং একটি প্রমাণীকৃত স্কেলিং নিয়ম যোগ করুন। ফাঁকা
  পাথ `src/worker` কপি করে চালানো যায় এমন প্রকল্প হবে—এমনটা আশা করবেন না।
- **Dapr:** কম্পোনেন্ট সংস্থান তৈরি করুন, sidecar কনফিগার করুন, উপযুক্ত SDK ইনস্টল করুন,
  এবং স্টেট/ও pub-sub ত্রুটি সামলানোর ব্যবস্থা বাস্তবায়ন করুন।
- **সিক্রেট:** সম্ভব হলে managed identity ও role assignment ব্যবহার করুন। শুধু
  একটি Key Vault তৈরি করলেই অ্যাপ্লিকেশনগুলো তাতে প্রবেশাধিকার পায় না বা সিক্রেট লোড হয় না।

## সংস্করণ ও স্থানীয় রিগ্রেশন পরীক্ষা

ইমেজগুলো Node.js 26 LTS এবং Python 3.15 ব্যবহার করে। Microsoft OpenTelemetry 1.6.0
ঘোষণা করে `Python >=3.10` কোনো ঊর্ধ্বসীমা ছাড়াই; এর PyPI classifier-এ বর্তমানে
3.14 পর্যন্ত সংস্করণ তালিকাভুক্ত আছে, তবে তা 3.15-কে স্পষ্টভাবে বাদ দেয় না।
2026-12-10 তারিখে যাচাই করা স্থিতিশীল রিলিজে নির্ভরতাগুলো পিন করা হয়েছে।

• **Python API**: Flask 3.1.3, Werkzeug 3.1.9 এবং Gunicorn 27.0.1।
• **গেটওয়ে**: Express 5.3.0, Axios 1.22.0 এবং Application Insights 3.17.1।
  `npm ci` কমিট করা integrity-যাচাইকৃত lockfile ব্যবহার করে।
  সামঞ্জস্যের override-গুলো exporter `1.0.0-beta.47` এবং OpenTelemetry API ধরে রাখে
  `1.9.1` SDK-এর OpenTelemetry 2.x dependency graph-এর জন্য; exporter `beta.48` টেনে আনে একটি
  অসামঞ্জস্যপূর্ণ 3.x graph। প্রকৃত সক্রিয়-SDK রিগ্রেশন পরীক্ষা এই সীমাটি সুরক্ষিত রাখে।
• **Python টেলিমেট্রি**: `microsoft-opentelemetry` 1.6.0 অবসরপ্রাপ্ত
  `opencensus-ext-azure`-এর বদলে ব্যবহৃত হয়। এর স্থিতিশীল distribution-এ upstream prerelease
  OpenTelemetry instrumentations/exporter অন্তর্ভুক্ত রয়েছে; এটি সমর্থিত প্যাকেজের
  নির্ভরতার তালিকা, প্রতিটি ট্রানজিটিভ প্যাকেজ GA—এমন দাবি নয়।
• **ইমেজ পুল**: প্রতিটি অ্যাপের নিজস্ব user-assigned managed identity রয়েছে, যার
  রেজিস্ট্রি-নির্দিষ্ট `AcrPull`অনুমতি আছে; রেজিস্ট্রি অ্যাডমিনের পাসওয়ার্ড নিষ্ক্রিয়। স্থাপনকারী
  প্রিন্সিপালের সংস্থান তৈরির পাশাপাশি role assignment তৈরির অনুমতিও দরকার।
  `LegacyRegistryPermissions` ACR-এর RBAC মোড স্পষ্টভাবে নির্বাচন করে `AcrPull`;
  ABAC-এ পরিবর্তন করলে ভিন্ন repository role প্রয়োজন।

প্রথমে প্রতিটি নমুনার সোর্স-পরীক্ষার কমান্ড অনুসরণ করুন। এরপর, রিপোজিটরির মূল ডিরেক্টরি থেকে,
এর বিরুদ্ধে যৌথ HTTP smoke test চালান **শুধু আপনার স্থানীয় কনটেইনারগুলো**:

```bash
FLASK_URL=http://localhost:8000 \
PRODUCT_URL=http://localhost:8001 \
GATEWAY_URL=http://localhost:8080 \
python -m unittest discover -s examples/container-app/tests -p 'test_http.py' -v
```

সরাসরি পণ্য-পরীক্ষার জন্য পণ্য পোর্ট 8000-কে হোস্ট পোর্ট 8001-এ প্রকাশ করুন।
URL সেট না থাকলে সেই নমুনাটি বাদ যাবে। শুধু আপনার পণ্য কনটেইনারটি বন্ধ করুন, তারপর
ত্রুটি সামলানোর পরীক্ষা করুন `GATEWAY_URL=http://localhost:8080 TEST_BACKEND_UNAVAILABLE=1`
এবং একই unittest কমান্ড দিয়ে (রাখুন `PRODUCT_URL` সেট না করে)। পরে এটি আবার চালু করুন।
পরীক্ষাগুলো প্রকৃত CRUD, কেবল-পঠনযোগ্য পণ্য, গেটওয়ে ফরওয়ার্ডিং এবং পরিশোধিত
503 ব্যর্থতা পরীক্ষা করে। Azure অপারেশন বা শংসাপত্রের প্রয়োজন নেই।

সরকারি রেফারেন্স: [Python-এর জীবনচক্র](https://devguide.python.org/versions/),
[Node.js রিলিজ](https://nodejs.org/en/about/previous-releases),
[Flask](https://pypi.org/project/Flask/3.1.3/),
[Werkzeug](https://pypi.org/project/Werkzeug/3.1.9/),
[Gunicorn](https://pypi.org/project/gunicorn/27.0.1/),
[Express](https://www.npmjs.com/package/express/v/5.3.0),
[Axios](https://www.npmjs.com/package/axios/v/1.22.0),
[Application Insights](https://www.npmjs.com/package/applicationinsights/v/3.17.1),
[Microsoft OpenTelemetry 1.6.0 API ও রানটাইম সমর্থন](https://pypi.org/project/microsoft-opentelemetry/1.6.0/),
[upstream রিলিজের ইতিহাস](https://github.com/microsoft/opentelemetry-distro-python/blob/main/CHANGELOG.md),
এবং [Microsoft-এর অনবোর্ডিং সুপারিশ](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).

Docker বিল্ডে ডিফল্টভাবে সর্বজনীন PyPI/npm ব্যবহার করা হয়। আপনার পরিবেশে অনুমোদিত
বেনামি মিরর ব্যবহার করা হলে, দিন `--build-arg PYTHON_PACKAGE_INDEX=<index-url>` অথবা
`--build-arg NPM_CONFIG_REGISTRY=<registry-url>`। বিল্ড
আর্গুমেন্ট, lockfile, `.env` ফাইল বা কমিট করা সোর্সে কখনো শংসাপত্র রাখবেন না। npm lock পুনরায় তৈরি করুন
দিয়ে `npm install --package-lock-only --omit-lockfile-registry-resolved` যাতে
পরিবেশ-নির্দিষ্ট feed/অ্যাকাউন্টের URL রেকর্ড না হয়; integrity hash অপরিবর্তিত থাকে।

Bicep টেমপ্লেটগুলো স্থিতিশীল API ব্যবহার করে:
[Container Apps/environments 2026-07-01](https://learn.microsoft.com/azure/templates/microsoft.app/2026-07-01/containerapps),
[Registry 2026-11-01](https://learn.microsoft.com/azure/templates/microsoft.containerregistry/2026-11-01/registries),
[Log Analytics 2026-03-01](https://learn.microsoft.com/azure/templates/microsoft.operationalinsights/2026-03-01/workspaces),
এবং [resource groups 2025-04-01](https://learn.microsoft.com/azure/templates/microsoft.resources/2025-04-01/resourcegroups).
স্থানীয়ভাবে কম্পাইল করলেই স্থাপন সফল হবে—এমন প্রমাণ হয় না; পুরোনো Bicep type bundle হয়তো
সতর্ক করবে যে নতুন Registry schema উপলভ্য নয়।

### যাচাইয়ের স্ন্যাপশট — 2026-12-10

গেটওয়ে ইমেজটি স্থানীয় ARM64 Docker engine-এ সফলভাবে তৈরি হয়েছে
(Node.js 26.15.0)। Python-এর উভয় ইমেজ পুনরায় তৈরি করে পরীক্ষা করা হয়েছে
`--platform linux/amd64`; এতে Python 3.15.3 চলেছে। সব ইমেজ UID 1000 হিসেবে চলে। অনুমোদিত একটি বেনামি
প্যাকেজ মিরর ব্যবহার করা হয়েছে, কারণ পরীক্ষার পরিবেশে সর্বজনীন প্যাকেজ CDN-এর TLS handshake ব্যর্থ হয়েছিল;
কোনো সার্টিফিকেট যাচাই নিষ্ক্রিয় করা হয়নি এবং কোনো সংস্করণ আগেরটিতে নামানো হয়নি।
`azd` Container Apps-এর ইমেজ বিল্ড ডিফল্টভাবে AMD64 ব্যবহার করে; স্থানীয় ইমেজ পরীক্ষা
Azure-এ স্থাপন ও টেলিমেট্রি গ্রহণ যাচাই করার বিকল্প নয়।

• **সোর্স পরীক্ষা**: Flask 5টি/৫টি, পণ্য ৬টি/৬টি, গেটওয়ে ৮টি/৮টি পাস করেছে; প্রতিটি গেটওয়ে পণ্য রুটে প্রকৃত
  পাঁচ-সেকেন্ড timeout-সহ। Python-এর উভয় ইমেজ পাস করেছে
  `python -m pip check`; গেটওয়ে `npm ls --omit=dev` কোনো সমস্যা জানায়নি।
• **HTTP smoke test**: তিনটি স্যুটই বিল্ড করা কনটেইনারের বিরুদ্ধে
  গতিশীলভাবে নির্ধারিত loopback port-এ পাস করেছে। শুধু পণ্য কনটেইনারটি বন্ধ করলে
  পরিশোধিত gateway 503 response পাওয়া গেছে; আবার চালু করলে 200 response ফিরে এসেছে।
  বন্ধ ও/পুনরায় চালু-সংক্রান্ত পরীক্ষায় ইচ্ছাকৃতভাবে সম্পর্কহীন দুটি স্যুট বাদ দেওয়া হয়েছে।
  এই পূর্ণ-স্ট্যাক পরীক্ষাগুলো প্রথমে Python 3.14 ব্যবহার করেছিল; 3.15.3-এ হালনাগাদ করার পর,
  Python-এর উভয় ইমেজ আবার তাদের সোর্স পরীক্ষা, dependency পরীক্ষা এবং প্রকৃত
  Gunicorn HTTP CRUD/শুধুমাত্র-পঠন পরীক্ষায় AMD64-এ পাস করেছে।
• **টেলিমেট্রি চালু হওয়া**: ইনস্টল করা Microsoft distro-র console exporter
  অফলাইনে প্রকৃত Flask অনুরোধের span তৈরি করেছে। Azure-এ export ও ingestion
  পরীক্ষা করা হয়নি। পরবর্তী সক্রিয়-টেলিমেট্রি রিগ্রেশন পরীক্ষায় দেখা গেছে, ঠিক করার আগে
  framework import-এর ক্রমের কারণে SERVER span অনুপস্থিত ছিল। Node-এরও প্রয়োজন ছিল পরিষ্কার,
  সামঞ্জস্যপূর্ণ OpenTelemetry dependency graph: এর আগের মিশ্র API সংস্করণগুলো
  শুধু HTTP পরীক্ষা পাস করলেও no-op provider রেখে যাচ্ছিল। সংশোধিত lock
  আগের peer-resolution সতর্কতা ছাড়াই তৈরি হয়, এবং প্রকৃত SDK
  এখন স্থানীয়ভাবে ধরা অনুরোধের/dependency span-গুলো অভিন্ন trace ID-সহ export করে।
• **অবকাঠামো**: এই শুধু-স্থানীয় কমান্ডগুলো উভয় প্রধান টেমপ্লেট
  এবং তাদের সার্ভিস মডিউল Bicep 0.48.1 দিয়ে কম্পাইল করেছে:

```bash
az bicep build --file examples/container-app/simple-flask-api/infra/main.bicep --stdout
az bicep build --file examples/container-app/microservices/infra/main.bicep --stdout
```

কম্পাইলার সতর্ক করেছে `BCP081` Registry API 2026-11-01-এর (টাইপ এখনো
সেই স্থানীয় কম্পাইলার bundle-এ নেই) এবং নতুন Bicep-এর কথা জানিয়েছে; কোনো বৈশ্বিক টুল
হালনাগাদ করা হয়নি। `git diff --check -- examples/container-app` পাস করেছে। রিপোজিটরির
অফলাইন লিংক পরীক্ষক সম্পাদিত তিনটি README যাচাই করেছে: ১৫টি স্থানীয় লিংক, শূন্য
ব্যর্থতা (একটি অস্থায়ী কনটেইনারে চালানো হয়েছে, কারণ হোস্টে Markdown).
কোনো Azure সংস্থান
সংক্রান্ত অপারেশন, ক্লাউড স্থাপন, ইমেজ প্রকাশ বা লাইভ টেলিমেট্রি যাচাই
করা হয়নি। সংস্থান তৈরি/স্থাপন এবং Azure RBAC কার্যকর হওয়ার সময়
আলাদা ইন্টিগ্রেশন পরীক্ষা হিসেবে রয়ে গেছে।

## পরিষ্কার করা

নমুনা ডিরেক্টরি থেকে:

```bash
azd down
```

মুছে ফেলার অনুরোধগুলো পর্যালোচনা করুন এবং নিশ্চিত করুন যে নির্দিষ্ট resource group সরানো হয়েছে।
অতিরিক্ত নকশা ও পরীক্ষা ছাড়া এই নমুনাগুলোকে প্রোডাকশনের ভিত্তি হিসেবে ব্যবহার করবেন না।

[উদাহরণ সূচি](../README.md) · [কোর্সের হোম](../../README.md) ·
[Container Apps ডকুমেন্টেশন](https://learn.microsoft.com/azure/container-apps/) ·
[সমস্যা জানান](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->