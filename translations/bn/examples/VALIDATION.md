# নমুনা যাচাইকরণ নথি

পর্যালোচনার তারিখ: **১০ ডিসেম্বর, ২০২৬**. এই নথিতে কার্যকরভাবে চালানো যায় এমন স্থানীয়
অ্যাপ্লিকেশনগুলোকে অবকাঠামোর কাঠামো, উদাহরণধর্মী পাঠের অংশ এবং
বাহ্যিক প্রকল্প থেকে আলাদা করা হয়েছে। সফল বিল্ড বা মক টেস্ট দিয়ে স্থাপন প্রমাণিত হয় না।

## পরিকল্পনা ও রিলিজের ভিত্তিরেখা

1. সর্বজনীন রিলিজের মেটাডেটা এবং সমর্থিত রানটাইমের/মডেলের জীবনচক্র যাচাই করুন।
2. প্রয়োজনে স্থানীয় চারটি অ্যাপ্লিকেশন এবং retail অবকাঠামো আপডেট করুন।
3. অ্যাপ্লিকেশনের লক্ষ্যভিত্তিক পরীক্ষা, কন্টেইনার বিল্ড, অবকাঠামো যাচাইকরণ,
   ইংরেজি লিংক পরীক্ষা এবং strict workshop বিল্ড চালান।
4. প্রমাণীকরণ, আঞ্চলিক কোটা ও নেটওয়ার্ক
   অ্যাক্সেস অনুমতি দিলে বিচ্ছিন্ন Azure পরীক্ষা করুন; বাধাগুলো স্পষ্টভাবে নথিভুক্ত করুন।
5. Pull request জমা দেওয়ার আগে ডিফে শংসাপত্র আছে কি না পর্যালোচনা করুন।

বর্তমান স্থিতিশীল azd রিলিজ হলো
[1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
dev container-এ এই core CLI সংস্করণটি নির্দিষ্ট করা আছে; `azd:0` feature tag হলো
পৃথক সংস্করণ। Foundry bundle-এর ন্যূনতম core সংস্করণ **1.37.0**, হলো
একটি ন্যূনতম সংস্করণ; এটি সর্বশেষ রিলিজ—এমন দাবি নয়।

রিলিজ 1.40.2 Bicep/Terraform
পরিবেশ প্রতিস্থাপনের সময় উদ্ধৃতি চিহ্ন, ব্যাকস্ল্যাশ এবং নতুন লাইন অক্ষুণ্ণ রাখে। বিদ্যমান পাইপলাইনের জন্য `azd pipeline config` এটি আবার চালান
এবং পুনরায় তৈরি হওয়া ভেরিয়েবল ব্যবস্থাপনা পর্যালোচনা করুন। Extension-provider সমর্থন
`azd infra generate` -এ **প্রিভিউ**, অবস্থায় রয়েছে; এই নমুনাগুলোর জন্য এটি আবশ্যক নয়।

| নির্ভরতা | যাচাই করা বর্তমান রিলিজ | আপস্ট্রিম উৎস |
|---|---|---|
| Python | পরীক্ষিত অ্যাপ্লিকেশন ইমেজে 3.15.3 | [Python ডাউনলোড](https://www.python.org/downloads/) |
| Node.js | 26 LTS | [Node.js রিলিজ](https://nodejs.org/en/about/previous-releases) |
| Flask | 3.1.3 | [PyPI](https://pypi.org/project/Flask/) |
| Werkzeug | 3.1.9 | [PyPI](https://pypi.org/project/Werkzeug/) |
| Gunicorn | 27.0.1 | [PyPI](https://pypi.org/project/gunicorn/) |
| pyodbc | 5.5.0 | [PyPI](https://pypi.org/project/pyodbc/) |
| OpenAI Python | 3.66.0 | [PyPI](https://pypi.org/project/openai/) |
| Azure Identity | 1.27.1 | [PyPI](https://pypi.org/project/azure-identity/) |
| Microsoft OpenTelemetry distro | 1.6.0 | [PyPI](https://pypi.org/project/microsoft-opentelemetry/) |
| Express | 5.3.0 | [npm](https://www.npmjs.com/package/express) |
| Axios | 1.22.0 | [npm](https://www.npmjs.com/package/axios) |
| Application Insights Node | 3.17.1 | [npm](https://www.npmjs.com/package/applicationinsights) |

রেজিস্ট্রির মেটাডেটা দিয়ে ইনস্টলেশন প্রমাণিত হয় না। প্রথমবার নির্ভরতা ইনস্টল করতে গিয়ে
এমন একটি ইনডেক্স ব্যবহৃত হয়েছিল যেখানে সাম্প্রতিক OpenAI সংস্করণ ছিল না। সর্বজনীন PyPI-তে 3.66.0 তালিকাভুক্ত ছিল, কিন্তু এর wheel-এর
মেটাডেটা/ডাউনলোড এন্ডপয়েন্ট যাচাইকরণ হোস্ট থেকে TLS handshake-এ ব্যর্থ হয়েছিল।
একই **3.66.0-এর অফিসিয়াল GitHub রিলিজ ট্যাগ** সফলভাবে ইনস্টল হয়েছে এবং উত্তীর্ণ হয়েছে
`pip check`, ছয়টি মক করা রিগ্রেশন এবং লাইভ ইনফারেন্সে। কোনো সার্টিফিকেট যাচাই
বন্ধ করা হয়নি। PyPI-র মানক ইনস্টলেশন পদ্ধতি এখনও আপনার
নেটওয়ার্কের প্যাকেজ CDN-এ অ্যাক্সেসের ওপর নির্ভরশীল।

## অ্যাপ্লিকেশন ও অবকাঠামোর ম্যাট্রিক্স

| নমুনা | পরিধি | যাচাইয়ের অবস্থা |
|---|---|---|
| [Flask API](../../../examples/container-app/simple-flask-api) | ইন-মেমরি CRUD অ্যাপ্লিকেশন | Python 3.15 AMD64 ইমেজ, লক্ষ্যভিত্তিক CRUD রিগ্রেশন, স্থানীয় ও স্থাপন করা বাস্তব CRUD HTTP, নির্ভরতার সামঞ্জস্য, Bicep, azd preview এবং সম্পূর্ণ Azure স্থাপনা—সবই উত্তীর্ণ |
| [মাইক্রোসার্ভিস](../../../examples/container-app/microservices) | গেটওয়ে ও শুধু-পঠনযোগ্য পণ্য API | Node 26/Python 3.15 ইমেজ, লক্ষ্যভিত্তিক রিগ্রেশন, বাস্তব HTTP/ব্যর্থতা থেকে পুনরুদ্ধার, Bicep, Azure preview/স্থাপনা, প্রকৃত server-request গ্রহণ এবং পরিষেবাগুলোর মধ্যে পারস্পরিক সম্পর্কযুক্ত তিনটি অপারেশন—সবই উত্তীর্ণ |
| [ডেটাবেস](../../../examples/database-app) | Flask, ODBC, Azure SQL, App Service | ২৬টি কন্টেইনার রিগ্রেশন, native ODBC 18, non-root Gunicorn, Bicep/স্কিমা, Azure preview এবং West US 3 স্থাপনা—সবই উত্তীর্ণ। দুবার bootstrap চালানো, সংরক্ষিত পাঁচটি পণ্যের নতুন সংযোগ দিয়ে যাচাই এবং সঠিক SQL পরিচয়, আর managed identity দিয়ে প্রকৃত HTTP পড়া—সবই উত্তীর্ণ |
| [চ্যাট](../../../examples/azure-openai-chat) | স্থানীয় CLI, passwordless Foundry project/মডেল | ছয়টি রিগ্রেশন, নির্ভরতার সামঞ্জস্য, Bicep, Azure template যাচাইকরণ, azd 1.40.2 preview/প্যাকেজ/প্রভিশনিং, লাইভ ইনফারেন্স এবং কথোপকথনের ইতিহাস—সবই উত্তীর্ণ |
| [Retail](../../../examples/retail-multiagent-arm-template) | অবকাঠামো ও hello-world placeholder | Standard/একক-অঞ্চলের West US 3 স্থাপনা এবং উভয় placeholder HTTP পরীক্ষা উত্তীর্ণ। পরবর্তী যাচাই: মডেল/প্রতিক্রিয়ার/গোপনীয়তা-সংক্রান্ত ১১টি রিগ্রেশন এবং প্রকৃত ইনভেন্টরি/embedding ইনফারেন্স উত্তীর্ণ; নিচে বিস্তারিতভাবে বর্ণিত কারণে সম্পূর্ণ বহু-অঞ্চল প্রভিশনিং এখনও আটকে আছে |

চ্যাটের ডিফল্ট `gpt-6.1-sol` (`2026-09-29`) এবং retail ইনভেন্টরির ডিফল্ট
`gpt-5.4-mini` (`2026-03-17`) তালিকাভুক্ত ছিল `GenerallyAvailable` East US 2-এর
ক্যাটালগে। Retail embedding-এ ব্যবহৃত হয় `text-embedding-3-small` সংস্করণ `1`, পুরোনো
Ada embedding মডেল নয়। এটি নির্দিষ্ট সময়ের পর্যবেক্ষণ, প্রতিটি অঞ্চল বা সাবস্ক্রিপশনে প্রাপ্যতার নিশ্চয়তা নয়।
প্রতিটি অঞ্চল আলাদাভাবে যাচাই করুন এবং প্রভিশনিংয়ের আগে
অবচিত/ও অবসরপ্রাপ্ত সংস্করণ বাদ দিন।

নতুন নিবেদিত Foundry account/project/model সফলভাবে প্রভিশন হয়েছে। প্রকৃত
passwordless v1 ইনফারেন্সে ৩১টি রিপোর্টকৃত token-সহ অনুরোধ করা শব্দটি ফেরত এসেছে;
দ্বিতীয় অনুরোধে আগের কথোপকথনের প্রসঙ্গ যথাযথভাবে ব্যবহার করা হয়েছে। Account-এ দেখানো হয়েছে
`disableLocalAuth: true`। কোনো API key সংগ্রহ বা সংরক্ষণ করা হয়নি।

Retail পরীক্ষাটি দেখায়, সফল ARM যাচাইকরণ এবং মডেল কোটা কেন
সক্ষমতা সংরক্ষণের নিশ্চয়তা নয়: East US 2 Search-এ ফেরত এসেছে `InsufficientResourcesAvailable`.
ব্যর্থ অপারেশনটি পরীক্ষা করা হয়েছিল। ব্যবহারকারীর স্পষ্ট অনুমতি নিয়ে আলাদা একটি
West US 3 standard/একক-অঞ্চলের পরীক্ষা এরপর সফলভাবে প্রভিশন হয়। উভয় পরীক্ষার
placeholder endpoint পরীক্ষা করা হয়েছে এবং সম্পূর্ণ পুনঃপ্রচেষ্টায় Search resource
standard tier-এ সফলভাবে প্রভিশন হয়েছে বলে রিপোর্ট করেছে। প্রাথমিক ওই পরীক্ষাগুলো
বহু-অঞ্চলে প্রভিশনিং, ইনভেন্টরি/embedding ইনফারেন্স অথবা কার্যকর
agent অ্যাপ্লিকেশন যাচাই করেনি। নিচের পরবর্তী যাচাইয়ে প্রকৃত ইনভেন্টরি ও embedding কল যোগ করা হয়েছে,
তবে কার্যকর agent অ্যাপ্লিকেশন আছে—এমন দাবি করা হয়নি।

সম্পূর্ণ ডিফল্ট মডেল যাচাইয়ে প্রকৃত কনফিগারেশন ত্রুটিও ধরা পড়েছে: বর্তমান
ইনভেন্টরি মডেলটি West US 2-এ ছিল না, আর নির্বাচিত আঞ্চলিক embedding SKU-টি
France Central-এ ছিল না। এখন ডিফল্টে ইনভেন্টরির জন্য West US 3 এবং embedding-এর জন্য
`GlobalStandard` ব্যবহৃত হয়। ডিফল্ট চারটি মডেলের/সংস্করণ,/SKU এবং মোট
কোটা—কনফিগার করা তিনটি অঞ্চলের সবকটিতে যাচাইয়ে উত্তীর্ণ। বিশ্বব্যাপী প্রসেসিং মানেই
account-এর অঞ্চলে ডেটা সংরক্ষিত থাকা নয়।

টেলিমেট্রি আপডেটটি শুধু নির্ভরতা বাড়ানো নয়, আচরণগত পরিবর্তনও: ওয়েব ফ্রেমওয়ার্ক ইমপোর্ট করার
আগেই SDK চালু করতে হয়। Node-এর OpenTelemetry transitive dependency graph-এ
নথিভুক্ত, সামঞ্জস্যপূর্ণ API/exporter override-ও প্রয়োজন ছিল; নির্বিচারে
provider-এর ভিন্ন প্রজন্ম মেশালে no-op tracing তৈরি হয়েছিল। এখন প্রকৃত SDK span রিগ্রেশনে
এটি যাচাই করা হয় এবং পুনর্নির্মিত Azure ইমেজে উভয় পরিষেবার server span-সহ অভিন্ন
operation ID দেখা গেছে। সাধারণ Flask নমুনাটি শুধু stdout-এ লেখে; Insights resource
থাকলেই ওই অ্যাপ্লিকেশনে স্বয়ংক্রিয়ভাবে instrumentation হয় না।

SQL-এর ক্লাউড পরীক্ষায় এমন দুটি ত্রুটি ধরা পড়েছে যা মক করা read-এ প্রকাশ পায়নি।
ডেটাবেস ব্যবহারকারীকে managed identity-এর **client ID-তে**, ম্যাপ করতে হবে এবং ODBC
সংযোগে একটি মাত্র transaction থাকতে হবে, যেখানে স্পষ্টভাবে commit করা হয়। নেস্ট করা transaction
`BEGIN TRANSACTION` আগে কোনো কিছু সংরক্ষণ না করেই সাফল্য লগ করেছিল—স্কিমা,
seed row বা ব্যবহারকারী কিছুই নয়। এখন stateful রিগ্রেশনে commit ও rollback যাচাই করা হয়।
পুনর্নির্মিত ইমেজে bootstrap দুবার সম্পন্ন হয়েছে; এরপর নতুন administrator সংযোগে
ঠিক পাঁচটি সংরক্ষিত row এবং client-ID SQL user যাচাই করা হয়েছে।
স্থাপিত অ্যাপের managed identity প্রত্যাশিত health response, নির্ভুল JSON field ও দামসহ পাঁচটি
পণ্য, মিলে যাওয়া পণ্যের বিবরণ এবং
সঠিক missing-product 404 ফেরত দিয়েছে। SQL-এ শুধু Entra authentication চালু আছে এবং
registry administrator authentication বন্ধ।

প্রথম SQL অঞ্চলে ফেরত এসেছিল `ProvisioningDisabled`; স্পষ্ট অনুমোদন নিয়ে করা
West US 3 পুনঃপ্রচেষ্টা সফল হয়। যাচাইকরণ হোস্টের HTTPS proxy ঠিকানাও
SQL সংযোগের ঠিকানা থেকে আলাদা ছিল। শুধু SQL থেকে পর্যবেক্ষণ করা নির্দিষ্ট client
ঠিকানাটিকেই bootstrap-এর অনুমতি দেওয়া হয়েছিল; কোনো token, ঠিকানা বা সংযোগের কাঁচা ত্রুটি
প্রকাশ করা হয়নি।

ব্যবহারকারীর অনুরোধে নিবেদিত Foundry resource-গুলো রাখা হয়েছে; এগুলোর জন্য
এখনও খরচ হতে পারে। অন্য ছয়টি পরীক্ষামূলক resource group পরিষ্কার করার
অনুমতি নিয়ে অনুরোধ জমা দেওয়া হয়েছিল। মূল ছয়টি অস্থায়ী group-ই এখন অনুপস্থিত বলে নিশ্চিত হয়েছে,
এর মধ্যে আগে অপেক্ষমাণ থাকা microservices group-টিও রয়েছে। পরবর্তী যাচাইয়ের
retail resource-গুলো প্রথমে পর্যালোচনার জন্য রাখা হয়েছিল; সেগুলো আলাদাভাবে অনুমোদিত
পরিষ্কারকরণ এখন সম্পন্ন এবং group-টি অনুপস্থিত বলে যাচাই করা হয়েছে। অব্যবহৃত
বিকল্প group-টিও অনুপস্থিত বলে নিশ্চিত হয়েছে। নিবেদিত chat Foundry resource-গুলো
রয়ে গেছে। সম্পর্কহীন কোনো resource group লক্ষ্য করা হয়নি।

## পরবর্তী যাচাইয়ের পরিধি ও নিরাপদ স্থাপনার পরিকল্পনা

পরবর্তী যাচাইয়ে ব্যক্তিগত
অ্যাপ্লিকেশন ডেটা নয়, তৈরি করা পরীক্ষামূলক লেখা ও পরিচ্ছন্ন সর্বজনীন উৎস ব্যবহার করা হয়েছে। সর্বজনীন প্রমাণের মধ্যে রয়েছে প্যাকেজের সংস্করণ, সর্বজনীন commit ID,
পরীক্ষা ও ফলাফল; এতে শংসাপত্র, ব্যক্তিগত endpoint, account ও
resource শনাক্তকারী, পরিবেশের কাঁচা ডাম্প, মডেলের লেখা এবং vector মান অন্তর্ভুক্ত নেই।

বিল্ড ও স্থানীয় পরীক্ষা ক্লাউড স্থাপন থেকে আলাদা। নিচের পাঁচটি বাহ্যিক
স্থাপনার পরিকল্পনা **চালানো হয়নি বা প্রভিশনিংয়ের অনুমোদন দেওয়া হয়নি**; প্রতিটির জন্য
পরিষেবার প্রাপ্যতা, কোটা, অনুমতি ও গোপনীয়তা নতুন করে যাচাই করতে হবে।

### প্রকৃত retail ইনভেন্টরি ও embedding কল

বিচ্ছিন্ন বহু-অঞ্চলের প্রচেষ্টায় West US 3-এ একটি inventory deployment
এবং France Central-এ একটি embedding deployment তৈরি করা হয়েছিল। Inventory মডেলটি সঠিকভাবে
বানানো একটি পণ্য/SKU-সংক্রান্ত প্রশ্নের উত্তর সম্পূর্ণভাবে দিয়েছে এবং
token ব্যবহার ইতিবাচক ছিল। Embedding মডেলটি স্বতন্ত্রভাবে সূচিবদ্ধ, সসীম, শূন্য নয়—এমন দুটি
vector ফেরত দিয়েছে, প্রতিটির **মাত্রা ছিল 1,536**, এবং ব্যবহার ইতিবাচক ছিল। উভয় কলেই স্বল্পস্থায়ী
Entra token প্রক্রিয়ার মেমরিতে ব্যবহার করা হয়েছে; কোনো API key সংগ্রহ করা হয়নি।

East US 2-এর standard scaffold-এ ARM যাচাইকরণ এবং শুধু-তৈরির preview সফল হওয়ার পরও
Search-এর সক্ষমতা-সংক্রান্ত ব্যর্থতা দেখা দেয়। স্পষ্টভাবে অনুমোদিত
West US 3 বিকল্প প্রচেষ্টা এরপর পরিষেবা-পক্ষের প্রভিশনিং সীমাবদ্ধতায় আটকে যায়;
কোনো বিকল্প group তৈরি হয়নি। আরও প্রভিশনিং প্রচেষ্টা বন্ধ করা হয়েছে। Azure
support-কে ওই সীমাবদ্ধতা সমাধান করতে হবে; পরিচয়, অঞ্চল বা API বদলানো
এর বিকল্প নয়।

ব্যবহারকারীর অনুরোধে মূল দুটি ARM orchestration বাতিল করা হয়েছে এবং
তা নিশ্চিত করা হয়েছে `Canceled`। সম্পন্ন হওয়া পরবর্তী যাচাইয়ের resource-গুলো প্রথমে
পর্যালোচনার জন্য রাখা হয়েছিল। পরে ব্যবহারকারী শুধু অবশিষ্ট
retail যাচাইকরণ group মুছে ফেলার অনুমোদন দেন এবং নিবেদিত chat Foundry group রাখার কথা স্পষ্টভাবে জানান।
retail group মুছে ফেলা সম্পন্ন হয়েছে এবং পরে স্পষ্টভাবে অস্তিত্ব যাচাই করে নিশ্চিত করা হয়েছে
যে group-টি অনুপস্থিত। রাখা Foundry group এখনও বিদ্যমান; মূল ছয়টি
অস্থায়ী group এবং অব্যবহৃত বিকল্প group-টিও যাচাই করে অনুপস্থিত পাওয়া গেছে।
চূড়ান্ত যাচাইটি ছিল শুধু-পঠনযোগ্য: মুছে ফেলার অনুরোধ আবার জমা দেওয়া হয়নি, soft-deleted কোনো item
স্থায়ীভাবে মুছে ফেলা হয়নি এবং অতিরিক্ত প্রভিশনিংয়ের চেষ্টাও হয়নি। রাখা Foundry
resource-গুলোর জন্য এখনও খরচ হতে পারে; মুছে ফেলা resource-এর বিলিং তথ্য হালনাগাদ হতে দেরি হতে পারে।

নতুন প্রধান/grader account তৈরি এবং সম্পূর্ণ বহু-অঞ্চল scaffold এখনও
**প্রত্যয়িত নয়**. রাখা chat Foundry deployment-কে লক্ষ্য করা হয়নি।

পুনর্ব্যবহারযোগ্য [সিন্থেটিক smoke checker](../../../examples/retail-multiagent-arm-template/verify_inference.py)
চারটি deployment-ই আবশ্যক করে এবং কোনোটি অনুপস্থিত থাকলে ব্যর্থ হয়। এর response,
embedding-এর আকার, HTTPS গন্তব্য, redirect প্রত্যাখ্যান এবং ত্রুটি থেকে সংবেদনশীল তথ্য সরানোর পরীক্ষা
retail test suite-এ অন্তর্ভুক্ত। প্রত্যাশিত লেখা সম্পূর্ণ না হলে,
ব্যবহার ইতিবাচক না হলে অথবা প্রয়োজনীয় vector-এর আকার ঠিক না হলে HTTP সফলতাকে উত্তীর্ণ বলা যায় না।

### সম্পূর্ণ dev-container ইমেজ বিল্ড

সম্পূর্ণ features ইমেজ সফলভাবে বিল্ড হয় **Python 3.15 Bookworm-এ**. ।
Trixie-তে পরীক্ষায় setup-এর দুটি ত্রুটি ধরা পড়েছে: Docker feature-এ
Docker CE নির্বাচন (`moby: false`)করতে হতো, আর distro-র Azure CLI package-এ
ত্রুটিপূর্ণ `monitor` এবং `rdbms` import ছিল। Bookworm নিজস্ব Python environment-সহ Microsoft-এর Azure CLI
package ইনস্টল করে; CLI ও অ্যাপ্লিকেশনে একই interpreter সংস্করণ ব্যবহার করা আবশ্যক নয়।
Node package ঐচ্ছিকভাবে ইনস্টল করার ব্যবস্থাও
npm registry-র অপ্রয়োজনীয় ব্যর্থতাপ্রবণ পথ এড়াতে বদলানো হয়েছে।

সম্পন্ন ইমেজটি
`sha256:903a6ae5a5f692894b1ff01ba1e3997f7fb2632aea9f5402eee15a22ef290a8b`.
অ্যাপ্লিকেশনের Python হিসেবে **3.15.2**, Azure CLI হিসেবে **2.94.1**, এবং CLI-র
প্যাকেজ করা Python হিসেবে **3.14.10**. দেখায়। dev-container ইমেজের Python patch সংস্করণ
আলাদাভাবে পরীক্ষিত 3.15.3 অ্যাপ্লিকেশন ইমেজ থেকে ভিন্ন;
একই minor-version tag মানেই একই patch release নয়।

ডিফল্ট **post-create কমান্ডটি এখনও এই যাচাইকরণ নেটওয়ার্কে সর্বজনীন PyPI ফাইল-হোস্টের
TLS handshake-এ ব্যর্থ হয়।**. স্পষ্টভাবে নির্বাচিত এবং
সার্টিফিকেট-যাচাইকৃত সর্বজনীন mirror ব্যবহার করলে post-create ও strict workshop compilation
উত্তীর্ণ হয়। সেই চালনায় `az monitor --help`, MySQL help এবং প্রকৃত Bicep compilation
এটিও উত্তীর্ণ হয়। Mirror-টি ঐচ্ছিকভাবে চালু করতে হয়; ডিফল্ট কনফিগারেশনে যুক্ত নেই। দেখুন
নির্দেশিকা [dev-container নির্দেশিকা](../docs/chapter-01-foundation/dev-containers.md).
কোনো সার্টিফিকেট যাচাই বন্ধ করা হয়নি।

বিল্ডে Git ছাড়া রপ্তানি করা সর্বজনীন checkout/এবং ক্লাউডের অবস্থা, ব্যবহারকারীর profile,
SSH agent, registry authentication, ব্যক্তিগত environment file বা সংযুক্ত
host Docker socket ব্যবহার করা হয়নি। কোনো privileged container চালানো হয়নি। Docker feature ইনস্টলেশন
ও client tooling যাচাই করা হয়েছে; privileged Docker-in-Docker daemon-এর আচরণ এবং
VS Code/Codespaces-এর ইন্টারঅ্যাকটিভ স্টার্টআপ **এই পরীক্ষাগুলোর দ্বারা** প্রত্যয়িত নয়।

### বাহ্যিক উৎসের নির্দিষ্ট commit ও যাচাইয়ের পরিধি

বাহ্যিক পরবর্তী যাচাইয়ে পরিবর্তনশীল branch নয়, এই নির্দিষ্ট সর্বজনীন commit-গুলো ব্যবহার করা হয়েছে।
হরটি হলো **২০টি স্থাপনযোগ্য অ্যাপ্লিকেশন ইউনিট**: আলাদাভাবে ঘোষিত
সার্ভিসগুলো আলাদাভাবে গণনা করা হয়, আর একত্রিত API/এবং frontend image একবার গণনা করা হয়।
সোর্স কম্পাইলেশন, কনটেইনার ইমেজ তৈরি, স্থানীয় HTTP smoke test এবং Azure
স্থাপন—এগুলো প্রমাণের পৃথক স্তর; কোনোটি পরেরটির বিকল্প নয়।

| বাহ্যিক রিপোজিটরি | আর্কাইভ করা | ইউনিট | পিন করা পাবলিক কমিট |
|---|---|---:|---|
| todo-nodejs-mongo | হ্যাঁ | 2 | [16695b06631a](https://github.com/Azure-Samples/todo-nodejs-mongo/tree/16695b06631a166eb5dc90ea2f0d52b917578013) |
| todo-csharp-sql | হ্যাঁ | 2 | [e75277cfae02](https://github.com/Azure-Samples/todo-csharp-sql/tree/e75277cfae02bcae40b6d92d7c3e409163aeef4e) |
| todo-csharp-sql-swa-func | হ্যাঁ | 2 | [1819829b1ca8](https://github.com/Azure-Samples/todo-csharp-sql-swa-func/tree/1819829b1ca8ee89c3e531d51b2f25d130fbd592) |
| todo-python-mongo-swa-func | হ্যাঁ | 2 | [693242134bb8](https://github.com/Azure-Samples/todo-python-mongo-swa-func/tree/693242134bb817a92fceacfd9866400f62843142) |
| container-apps-store-api-microservice | না | 3 | [ac6a0a4f8ba9](https://github.com/Azure-Samples/container-apps-store-api-microservice/tree/ac6a0a4f8ba9da0a089babf116ecbf41554c1ae7) |
| get-started-with-ai-chat | না | 1 | [c7db5d671c90](https://github.com/Azure-Samples/get-started-with-ai-chat/tree/c7db5d671c90e6a8ba8b6441697a48dc15023e99) |
| get-started-with-ai-agents | না | 1 | [abf8f3dabb2c](https://github.com/Azure-Samples/get-started-with-ai-agents/tree/abf8f3dabb2c30c004e9851dde0dc10f98aee6b3) |
| azure-search-openai-demo | না | 1 | [6ea003962ea1](https://github.com/Azure-Samples/azure-search-openai-demo/tree/6ea003962ea1bd3569eaf0c7d78bc5a111da9219) |
| contoso-chat | হ্যাঁ | 1 | [028921fe3209](https://github.com/Azure-Samples/contoso-chat/tree/028921fe3209db3216075d34ced6c109de132533) |
| java-on-aca | না | 5 | [1d28e490dab3](https://github.com/Azure-Samples/java-on-aca/tree/1d28e490dab382de297c1e676a5142ca5bafb159) |

আর্কাইভ করা সোর্সের build সফল হোক বা না হোক, সেগুলো ঐতিহাসিক রেফারেন্স হিসেবেই থাকে।
নিচের পাঁচটি পরিকল্পনা কেবল রক্ষণাবেক্ষণাধীন রেফারেন্সের ক্ষেত্রে প্রযোজ্য; এগুলো
ক্লাউডে কাজ চালানো বা upstream কোড পরিবর্তনের অনুমতি দেয় না।

**২০টি ইউনিট-স্তরের পরীক্ষার মধ্যে এগারোটির কাজ সম্পন্ন:** চারটি কনটেইনার ইমেজ, দুটি C# API
রিলিজ কম্পাইলেশন এবং পাঁচটি Java মডিউল বিল্ড/পরীক্ষা (সাতটি পরীক্ষা পাস করেছে).
শুধু Go ইমেজে ডিফল্ট প্যাকেজ পাথ ব্যবহার করা হয়েছিল; অন্য তিনটি সফল
ইমেজে নির্দিষ্ট পাবলিক Python mirror ব্যবহার করা হয়েছে। উভয় C# API-তেই
বিকল্প অফিসিয়াল NuGet v2 endpoint দরকার হয়েছিল। এগুলো এগারোটি end-to-end অ্যাপ্লিকেশন
বা Azure স্থাপন সফল হওয়ার প্রমাণ নয়। Search-এর ফলাফলে শুধু backend image আছে,
frontend প্যাকেজিং বা স্থাপন হুক নেই।

অন্য **নয়টি ইউনিটের কাজ সম্পন্ন হয়নি**. ডিফল্ট Python ডাউনলোড ব্যর্থ হয়েছে
পাবলিক ফাইল হোস্টের TLS ত্রুটিতে; npm-এও অভ্যন্তরীণ ইনস্টল ত্রুটি হয়েছে অথবা
সার্টিফিকেট যাচাই চালু রেখে এবং TLS 1.2 নির্বাচন করে TLS ব্যর্থ হয়েছে। npm-এর exit code
শূন্য হলেও প্রয়োজনীয় build tool অনুপস্থিত থাকলে সেটিকে সফল ধরা হয়নি।
আর্কাইভ করা Python todo API-তে পরীক্ষার dependency-তেও স্বতন্ত্র ত্রুটি আছে:
এর ঘোষিত requirements-এ `httpx`নেই, ফলে কোনো
পরীক্ষা বা ডেটাবেস কার্যক্রমের আগেই test collection ব্যর্থ হয়েছে।

### বাহ্যিক ইউনিট-স্তরের build প্রমাণ

নিচের সোর্স পাথগুলো পিন করা পাবলিক রিপোজিটরির আপেক্ষিক পাথ। ভাষার
কমান্ডগুলো তালিকাভুক্ত ডিরেক্টরিতে অস্থায়ী Linux কনটেইনারের ভেতরে চালানো হয়েছে;
Java কমান্ডগুলো রিপোজিটরির root থেকে চালানো হয়েছে। ইমেজের সারিগুলো নির্দেশ করে
`docker build -f Dockerfile .` তালিকাভুক্ত পাবলিক context থেকে, এমন
খালি-auth Docker client configuration ব্যবহার করে, যার socket কোনো
কনটেইনারে mount করা হয়নি। Upstream অ্যাপ্লিকেশন কোড পরিবর্তন করা হয়নি। Python Dockerfile-এ কপি করার সময়
শুধু প্যাকেজ পরিবহনের সমন্বয় করা হয়েছে।
বাহ্যিক সোর্সে ঘোষিত SDK/base/runtime সংস্করণ পরীক্ষা করা হয়েছে;
আধুনিকীকরণ করা হয়নি বা এই কোর্সের বর্তমান স্থানীয় release baseline-এর সঙ্গে প্রত্যয়িত করা হয়নি।

| ইউনিট | সোর্স পাথ | কমান্ড ও ফলাফল |
|---|---|---|
| Node todo web | `src/web` | `npm ci --include=dev`: npm-এর অভ্যন্তরীণ exit-handler ত্রুটিসহ exit 0; `npm run build`: exit 127, অনুপস্থিত `tsc` |
| Node todo API | `src/api` | একই ইনস্টল ফলাফল; `npm run build`: exit 127, prebuild অনুপস্থিত `eslint` |
| C# SQL API | `src/api` | `dotnet restore Todo.Api.csproj --configfile /workspace/NuGet.Config` এবং `dotnet build Todo.Api.csproj -c Release --no-restore`: উভয়টির exit 0, দুটি nullable warning |
| C# SQL web | `src/web` | `npm ci --include=dev`: অভ্যন্তরীণ ত্রুটিসহ exit 0; `npm run build`: exit 127, অনুপস্থিত `tsc` |
| C# Function API | `src/api` | একই নির্দিষ্ট-config restore: exit 0; `dotnet build Todo.Api.csproj -c Release -p:RestoreSources=https://www.nuget.org/api/v2/`: exit 0, তৈরি করা WorkerExtensions restore-সহ |
| C# Function web | `src/web` | `npm ci --include=dev`: অভ্যন্তরীণ ত্রুটিসহ exit 0; `npm run build`: exit 127, অনুপস্থিত `tsc` |
| Python todo API | `src/api` | ডিফল্ট Docker build: PyPI TLS ব্যর্থতা। Mirror-নির্ভর `pip install -r requirements.txt -r requirements-test.txt`: exit 0; `pytest -s -q tests`: import-এর সময় exit 4, অনুপস্থিত `httpx`. Mirror-নির্ভর image build সফল হয়নি |
| Python todo web | `src/web` | `npm ci --include=dev`: অভ্যন্তরীণ ত্রুটিসহ exit 0; `npm run build`: exit 127, অনুপস্থিত `tsc` |
| Store Node | `node-service` | Dockerfile build: `npm install`-এ exit 1; কোনো image তৈরি হয়নি |
| Store Python | `python-service` | Mirror-নির্ভর Dockerfile copy build: exit 0 |
| Store Go | `go-service` | ডিফল্ট Dockerfile build: exit 0; নেটওয়ার্ক-বিচ্ছিন্ন স্থানীয় `GET /inventory?id=smoke` প্রত্যাশিত stock response দিয়েছে |
| AI Chat-এর সম্মিলিত image | `src` | Mirror-নির্ভর Dockerfile copy: NodeSource/APT সেটআপে exit 1, Python dependency-র পরে। আলাদা pnpm bootstrap-এ strict TLS ব্যর্থ হয়েছে; frontend build-এ পৌঁছায়নি |
| AI Agents-এর সম্মিলিত image | `src` | একই image-build ধাপ এবং pnpm-bootstrap ব্যর্থতা; frontend build-এ পৌঁছায়নি |
| Search backend image | `app/backend` | Mirror-নির্ভর Dockerfile copy build: exit 0; frontend, পরীক্ষা, হুক ও cloud smoke চালানো হয়নি |
| Contoso Chat API image | `src/api` | Mirror-নির্ভর Dockerfile copy build: exit 0; কোনো inference/মূল্যায়ন |
| Java API gateway | `src/spring-petclinic-api-gateway` | `mvn -B -f src/pom.xml -pl spring-petclinic-api-gateway -am test`: exit 0, চারটি পরীক্ষা |
| Java customers | `src/spring-petclinic-customers-service` | একই Maven কমান্ড, সঙ্গে `-pl spring-petclinic-customers-service`: exit 0, একটি পরীক্ষা |
| Java vets | `src/spring-petclinic-vets-service` | একই Maven কমান্ড, সঙ্গে `-pl spring-petclinic-vets-service`: exit 0, একটি পরীক্ষা |
| Java visits | `src/spring-petclinic-visits-service` | একই Maven কমান্ড, সঙ্গে `-pl spring-petclinic-visits-service`: exit 0, একটি পরীক্ষা |
| Java chat-agent | `src/spring-petclinic-chat-agent` | একই Maven কমান্ড, সঙ্গে `-pl spring-petclinic-chat-agent`: exit 0; কোনো পরীক্ষা দেখানো হয়নি বা মডেল চালানো হয়নি |

পাঁচটি todo frontend/যে API-গুলোতে npm compilation ব্যর্থ হয়েছে, সেগুলোতে ব্যবহৃত হয়েছে
`npm ci --include=dev` সহ `NODE_OPTIONS=--tls-max-v1.2` এবং strict SSL-ও
চালু ছিল। দুই AI `npm install -g pnpm@10.6.0` quickstart-এর যৌথ
প্রচেষ্টায় TLS handshake alert-এর কারণে exit 1 হয়েছে। Syntax check এবং সম্পন্ন
dependency install-কে সফল অ্যাপ্লিকেশন build হিসেবে গণ্য করা হয় না।

বিকল্প Python সোর্সটি ছিল
`https://pypi.tuna.tsinghua.edu.cn/simple`, পরিষ্কার build workspace-এ স্পষ্টভাবে
`--index-url` নির্বাচিত; কখনোই স্থায়ী host setting হিসেবে নয়।
সার্টিফিকেট যাচাই চালু ছিল। পাবলিক mirror ব্যবহার একটি স্বতন্ত্র
প্যাকেজ-সরবরাহ সংক্রান্ত আস্থার সিদ্ধান্ত; এটি ব্যক্তিগত dependency বা
অ্যাপ্লিকেশন ডেটা পাঠানোর উপায় নয়—নিজের কাজে সংস্থার অনুমোদিত সোর্স ব্যবহার করুন।

উভয় C# build-এ .NET 8 SDK কনটেইনার এবং অস্থায়ী `/workspace/NuGet.Config`
ব্যবহার করা হয়েছে, যার package-source তালিকায় শুধু `https://www.nuget.org/api/v2/`.
Function build-এ তৈরি করা
WorkerExtensions restore-এর জন্যও সেই সোর্স স্পষ্টভাবে দেওয়া হয়েছিল। এই অস্থায়ী সেটিংগুলো upstream-এ commit করা হয়নি।
আর্কাইভ করা সোর্স সফলভাবে compile হওয়া মানে runtime support-এর অনুমোদন নয়।

কোনো বাহ্যিক AZD hook, cloud deployment, model call, shared database পরিবর্তন
বা বিশেষাধিকারযুক্ত runtime পরীক্ষা চালানো হয়নি। Java compilation/পরীক্ষা এর
কনটেইনার image বা সার্ভিস প্রত্যয়িত করে না। এখানে একমাত্র বাহ্যিক সার্ভিস
runtime smoke হলো Go HTTP smoke; বাকি সফল পরীক্ষাগুলো শুধু build/এবং পরীক্ষা।

### বাহ্যিক স্থাপন পরিকল্পনা: Container Apps Store API

পৃথকভাবে অনুমোদিত অঞ্চলে নতুন একটি নির্দিষ্ট resource group ব্যবহার করুন। প্রাথমিক কাঠামোতে দরকার
একটি private registry, একটি Container Apps environment, তিনটি service, Log Analytics,
Application Insights, Cosmos DB, একটি orders database/container এবং Dapr state।
Cosmos container-এর autoscale সর্বোচ্চ সীমা 4,000 RU/s। প্রথম পরীক্ষার জন্য ঐচ্ছিক API
Management বন্ধ রাখুন, এর Bicep default গ্রহণ করবেন না।

Provisioning-এর আগে upstream registry-র username/ও password parameter সমাধান করুন
এবং Cosmos key-ভিত্তিক state component। নির্দিষ্ট scope-যুক্ত managed identity-র registry
pull এবং সমর্থিত Entra-ভিত্তিক Dapr state access অগ্রাধিকার দিন। কোনো
parameter file-এ credential লিখবেন না বা বাহ্যিক template নীরবে পরিবর্তন করে সেটিকে যাচাইকৃত বলবেন না।
অনুমোদনের আগে এই পরিকল্পনার জন্য পৃথকভাবে পর্যালোচিত passwordless configuration দরকার।
এরপর build/করে তিনটি image push করুন, পর্যালোচিত template ও preview যাচাই করুন,
deploy করুন এবং পরীক্ষা `/`, `/inventory?id=smoke`করুন, এবং স্পষ্টভাবে অনুমোদিত synthetic
order write/ও read চালান। ব্যবহারকারীর পর্যালোচনা পর্যন্ত সব resource রেখে দিন; আলাদা cleanup অনুমোদন পাওয়ার পরই
নির্দিষ্ট resource group মুছুন।

### বাহ্যিক স্থাপন পরিকল্পনা: AI Chat quickstart

রাখা course project নয়, নতুন group ও AI project ব্যবহার করুন। Upstream-এর
প্রাথমিক কাঠামোতে আছে একটি AI account/project ও chat deployment, Storage, registry,
monitoring, Container Apps environment/app, workload identity এবং role grant।
Search ঐচ্ছিক এবং ডিফল্টভাবে বন্ধ। Upstream model-এর/সংস্করণ/এবং capacity
বর্তমান আঞ্চলিক catalog-এর সঙ্গে মিলিয়ে দেখুন; ধরে নেবেন না যে এর default এখনো
উপযুক্ত।

চালানোর আগে `preup` environment validation এবং `postdeploy` script-গুলো পর্যালোচনা করুন
`azd up`. অঞ্চল, model quota, role-assignment permission এবং
keyless workload access নিশ্চিত করুন; GenAI content recording বন্ধ রাখুন। Template
যাচাই ও/preview এবং স্পষ্ট deployment অনুমোদনের পরে UI root ও একটি
synthetic `/chat` request সম্পন্ন output-সহ পরীক্ষা করুন। পর্যালোচনা না হওয়া পর্যন্ত নতুন resource রেখে দিন;
soft-delete আচরণসহ cleanup-এর জন্য নির্দিষ্ট group-টির স্পষ্ট অনুমোদন দরকার।

### বাহ্যিক স্থাপন পরিকল্পনা: AI Agents quickstart

অন্য একটি নতুন group/ও এমন অঞ্চলের project ব্যবহার করুন, যা পিন করা Bicep
(`eastus`, `eastus2`, `swedencentral`, `westus`দ্বারা অনুমোদিত `westus3`)হয়, এবং বর্তমান
agent/model-এর প্রাপ্যতা বিবেচনা করুন। প্রাথমিক কাঠামোতে আছে AI account/project, model,
Storage, registry, monitoring, একটি Container Apps environment/app, workload
identity এবং role grant। ঐচ্ছিক Search ও embeddings ডিফল্টভাবে বন্ধ।
Parameter file এবং Bicep-এর fallback model setting আলাদা; স্পষ্টভাবে সমাধান করুন।

সব AZD hook পর্যালোচনা করুন, message-content tracing বন্ধ করুন, নির্বাচিত
model/সংস্করণ/SKU/capacity যাচাই করুন এবং অনুমোদনের আগে শুধু resource তৈরির preview প্রস্তুত করুন।
তারপর provision করুন/পর্যালোচিত `azd up` flow দিয়ে deploy করুন, পরীক্ষা `/`করুন এবং
নমুনার `/agent` endpoint-এ synthetic input দিয়ে পরীক্ষা করুন। Agent evaluation বা
red-team workflow আলাদা, বিলযোগ্য কার্যক্রম; এগুলো স্বয়ংক্রিয় smoke
পরীক্ষা নয়। পর্যালোচনা না হওয়া পর্যন্ত resource এবং synthetic test state রেখে দিন; cleanup-এর
জন্য নির্দিষ্ট group-এর পৃথক অনুমোদন দরকার।

### বাহ্যিক স্থাপন পরিকল্পনা: Search + OpenAI demo

প্রথমে hosting target বেছে নিন: README-তে Container Apps-এর উল্লেখ থাকা সত্ত্বেও পিন করা Bicep-এ App Service
ও B1 plan ডিফল্ট। প্রাথমিক পরিকল্পনায় আছে একটি
নতুন B1 plan/Web App, Basic Search, OpenAI chat/ও embedding deployment, Storage এবং
monitoring। ঐচ্ছিক Speech, Cosmos history, evaluation ও cloud ingestion বন্ধ রাখুন।
বর্তমান model name, version, deployment name, SKU ও
capacity স্পষ্টভাবে নির্বাচন করুন; এর environment substitution-গুলো যাচাইকৃত deployment default নয়।

AZD hook ও indexing আচরণ পর্যালোচনা করুন, কেবল তৈরি করা document ব্যবহার করুন এবং
অ্যাপের Search/OpenAI/ও Storage access-এর জন্য Entra role নিশ্চিত করুন। আঞ্চলিক যাচাইয়ের পর,
validation/preview এবং deployment অনুমোদন পেলে পর্যালোচিত `azd up`চালান, যাচাই করুন
`/`এবং প্রত্যাশিত citation-সহ একটি synthetic `/chat` response পরীক্ষা করুন। কখনোই
ব্যক্তিগত document seed-data directory-তে রাখবেন না। Deployment ব্যাহত হলেও Search-এ খরচ হতে পারে।
পর্যালোচনার জন্য নির্দিষ্ট group রেখে দিন এবং
পরে নির্দিষ্ট scope-এ cleanup-এর অনুমোদন চান।

### বাহ্যিক স্থাপন পরিকল্পনা: Java on Container Apps

upstream-অনুমোদিত অঞ্চলে নতুন একটি নির্দিষ্ট group ব্যবহার করুন। প্রাথমিক কাঠামোতে আছে
একটি registry, identity, VNet/subnet, Container Apps environment, তিনটি managed Java
component, পাঁচটি app service, MySQL Flexible Server/database, monitoring এবং
OpenAI। ডেটাবেসের default হলো Burstable B1ms, 20 GB, সাত দিনের backup এবং HA নেই।
স্থাপন configuration বেছে নেওয়ার আগে পুরোনো embedding default ও তারিখ-পুরোনো image-এর বর্তমান lifecycle
ও image support যাচাই করুন।

প্রথমে আরেকটি অমিল সমাধান করুন: parameter-গুলো তারিখ-পুরোনো prebuilt MCR
image নির্বাচন করে, আর `azure.yaml` source build বর্ণনা করে এবং এর custom `up` workflow
শুধু provisioning করে। Prebuilt না source-built image, তা স্পষ্টভাবে বেছে নিন; Maven build কোনো পথকেই
প্রত্যয়িত করে না। পাশাপাশি administrator password
bootstrap এবং Azure service-গুলোর জন্য বিস্তৃত database firewall rule অনুমোদনের আগে সমাধান করুন।
পাসওয়ার্ডবিহীন ডেটাবেস/বুটস্ট্র্যাপ অ্যাক্সেস সমর্থিত হলে সেটিই পছন্দ করুন; কোনো পাসওয়ার্ড
ফাইল বা গোপন তথ্যযুক্ত কমান্ড-লাইন এই পরিকল্পনায় অনুমোদিত নয়। এসব
সিদ্ধান্তের পর, হুকগুলো পর্যালোচনা করুন,/প্রিভিউ যাচাই করুন, নির্বাচিত ইমেজ-পথ স্থাপন করুন এবং
গেটওয়ের পাশাপাশি Petclinic-এর শুধু-পঠন রুটগুলো পরীক্ষা করুন। একটি কৃত্রিম চ্যাট-এজেন্ট কল হলো
আলাদা মডেল যাচাই। পর্যালোচনার জন্য সবকিছু সংরক্ষণ করুন; পরবর্তী পরিষ্কারের কাজ
শুধু নির্দিষ্টভাবে অনুমোদিত গ্রুপের মধ্যে সীমাবদ্ধ থাকতে হবে, পুনর্ব্যবহৃত বহিরাগত রিসোর্সে নয়।

## ডকুমেন্টেশন ও কভারেজের সীমা

বিদ্যমান লিংক-চেকার ইউনিট টেস্ট-সুইট পাস করে, এবং কঠোর MkDocs ওয়ার্কশপ বিল্ডও
পুনরুদ্ধারের পর পাস করে `requirements-dev.txt` একটি বিচ্ছিন্ন পরিবেশে।
চূড়ান্ত অফলাইন ইংরেজি যাচাইয়ে দেখা যায় **৬৭টি ফাইল, ৭২৫টি স্থানীয় লিংক, কোনো ব্যর্থতা নেই**;
এর ২৭২টি বহিরাগত URL-এর তালিকা করা হয়েছে, সেগুলো আনা হয়নি।

ইংরেজি অধ্যায়গুলোতে আংশিক Bicep/YAML/Python ইন্টিগ্রেশন অংশ, ম্যানুয়াল
কমান্ড এবং স্বতন্ত্রভাবে রক্ষণাবেক্ষণ করা বহিরাগত টেমপ্লেট রয়েছে। এগুলো **সবই
স্বতন্ত্রভাবে চালানো যায় এমন অ্যাপ্লিকেশন**. কোডের প্রতিটি ফেন্সড ব্লক স্ক্রিপ্ট হিসেবে চালাবেন না
এবং বহিরাগত প্রকল্পগুলোকে এই স্থানীয় পরীক্ষায় যাচাইকৃত বলে বর্ণনা করবেন না। বিদ্যমান তারিখযুক্ত
নভেম্বরের পর্যালোচনাগুলো ঐতিহাসিক প্রমাণ, নতুন করে চালানো ডিসেম্বরের পরীক্ষা নয়।

প্রাথমিক নিরীক্ষায় মূল README, ইংরেজি অধ্যায়,
রিসোর্স এবং ওয়ার্কশপের ফেন্স তালিকায় পাওয়া গিয়েছিল **৪২টি Python ব্লক**, যেগুলো Python 3.13-এর সাহায্যে পার্স করা যায়
`ast.parse`. এটি যাচাই করে
শুধু সিনট্যাক্স, ইমপোর্ট, সার্ভিসের সামঞ্জস্য, আশপাশের অনুপস্থিত অ্যাপ্লিকেশন
কোড, পরিচয়পত্র বা রানটাইম আচরণ নয়। একই তালিকায় রয়েছে ১০৫টি Bicep
অংশ, ৫৯টি YAML ব্লক এবং ৪৭৪টি সাধারণ Bash ব্লক; এগুলো একসঙ্গে চালানো হয়নি।
Bash সেটআপের/রিটেইল স্ক্রিপ্ট এবং PowerShell সেটআপ স্ক্রিপ্ট সিনট্যাক্স পরীক্ষায় পাস করে।
প্রাথমিক নিরীক্ষায় ডেভ-কন্টেইনার ইমেজটি বিল্ড করা হয়নি/এন্ড-টু-এন্ড;
পরবর্তী ফলাফলগুলো ইমেজ বিল্ডকে কার্যকর টুল এবং পোস্ট-ক্রিয়েশন
এক্সিকিউশন থেকে আলাদা করে দেখায়।

তৈরি করা `translations/` এবং `translated_images/` সম্পাদনা করা হয়নি।
কোনো সক্রিয় পরিচয়পত্র, পরিবেশের ডাম্প, অ্যাকাউন্ট শনাক্তকারী বা সংযোগ
স্ট্রিং এই যাচাইকরণ রেকর্ডে থাকা উচিত নয়।

উদাহরণ সূচিতে লিংক করা দশটি বহিরাগত রিপোজিটরিই উপলভ্য। এর মধ্যে পাঁচটি
আর্কাইভ করা হয়েছে: চারটি `todo-*` লিংক এবং `contoso-chat`। এগুলো এখন স্পষ্টভাবে
ঐতিহাসিক রেফারেন্স; মূল কুইক স্টার্টে রক্ষণাবেক্ষণাধীন স্থানীয় Flask API ব্যবহার করা হয়েছে।
ওপরে দেওয়া পিন করা বিল্ড-প্রমাণ থেকে এটা প্রতিষ্ঠিত হয় না যে রক্ষণাবেক্ষণাধীন পাঁচটি
বহিরাগত অ্যাপ্লিকেশন স্থাপন হয় বা এন্ড-টু-এন্ড চলে।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->