# মাল্টি-এজেন্ট সমন্বয়ের ধরন

⏱️ **আনুমানিক সময়**: পড়তে ৬০–৭৫ মিনিট; বাস্তবায়নে কয়েক ঘণ্টা | 💰 **আনুমানিক খরচ**: কাজের চাপের ওপর নির্ভরশীল | ⭐ **জটিলতা**: উন্নত

**📚 শেখার পথ:**
- ← পূর্ববর্তী: [সক্ষমতা পরিকল্পনা](capacity-planning.md) - রিসোর্সের পরিমাণ নির্ধারণ ও স্কেলিং কৌশল
- 🎯 **আপনি এখানে আছেন**: মাল্টি-এজেন্ট সমন্বয়ের ধরন (অর্কেস্ট্রেশন, যোগাযোগ, স্টেট ব্যবস্থাপনা)
- → পরবর্তী: [SKU নির্বাচন](sku-selection.md) - সঠিক Azure পরিষেবা বেছে নেওয়া
- 🏠 [কোর্সের হোম](../../README.md)

---

## আপনি যা শিখবেন

এই পাঠটি সম্পন্ন করলে আপনি:
- বুঝতে পারবেন **মাল্টি-এজেন্ট আর্কিটেকচারের** ধরন এবং সেগুলো কখন ব্যবহার করতে হয়
- বাস্তবায়ন করতে পারবেন **অর্কেস্ট্রেশন প্যাটার্ন** (কেন্দ্রীভূত, বিকেন্দ্রীভূত, স্তরবিন্যস্ত)
- নকশা করতে পারবেন **এজেন্ট যোগাযোগের** কৌশল (সিঙ্ক্রোনাস, অ্যাসিঙ্ক্রোনাস, ইভেন্ট-চালিত)
- পরিচালনা করতে পারবেন **শেয়ার করা স্টেট** বিতরণকৃত এজেন্টগুলোর মধ্যে
- স্থাপন করতে পারবেন **মাল্টি-এজেন্ট সিস্টেম** AZD ব্যবহার করে Azure-এ
- প্রয়োগ করতে পারবেন **সমন্বয় প্যাটার্ন** বাস্তব জগতের AI পরিস্থিতিতে
- বিতরণকৃত এজেন্ট সিস্টেম পর্যবেক্ষণ ও ডিবাগ করতে পারবেন

## মাল্টি-এজেন্ট সমন্বয় কেন গুরুত্বপূর্ণ

### বিবর্তন: একক এজেন্ট থেকে মাল্টি-এজেন্ট

**একক এজেন্ট (সরল):**
```
User → Agent → Response
```
- ✅ বোঝা ও বাস্তবায়ন করা সহজ
- ✅ সাধারণ কাজের জন্য দ্রুত
- ❌ একটি মডেলের সক্ষমতার মধ্যে সীমাবদ্ধ
- ❌ জটিল কাজ সমান্তরালে করতে পারে না
- ❌ বিশেষায়ন নেই

**মাল্টি-এজেন্ট সিস্টেম (উন্নত):**
```mermaid
graph TD
    Orchestrator[Orchestrator] --> Agent1[Agent1<br/>Plan]
    Orchestrator --> Agent2[Agent2<br/>Code]
    Orchestrator --> Agent3[Agent3<br/>Review]
```
- ✅ নির্দিষ্ট কাজের জন্য বিশেষায়িত এজেন্ট
- ✅ দ্রুততার জন্য সমান্তরাল সম্পাদন
- ✅ মডুলার ও রক্ষণাবেক্ষণযোগ্য
- ✅ জটিল কর্মপ্রবাহে বেশি কার্যকর
- ⚠️ সমন্বয় লজিক প্রয়োজন

**উপমা**: একক এজেন্ট হলো এমন একজন ব্যক্তির মতো, যিনি সব কাজ করেন। মাল্টি-এজেন্ট হলো এমন একটি দলের মতো, যেখানে প্রত্যেক সদস্যের বিশেষ দক্ষতা আছে (গবেষক, কোডার, পর্যালোচক, লেখক) একসঙ্গে কাজ করছেন।

---

## সমন্বয়ের মূল প্যাটার্ন

### প্যাটার্ন ১: ধারাবাহিক সমন্বয় (দায়িত্বের শৃঙ্খল)

**কখন ব্যবহার করবেন**: যখন কাজগুলো নির্দিষ্ট ক্রমে সম্পন্ন করতে হয় এবং প্রতিটি এজেন্ট আগের আউটপুটের ভিত্তিতে কাজ করে।

```mermaid
sequenceDiagram
    participant User
    participant Orchestrator
    participant Agent1 as Research Agent
    participant Agent2 as Writer Agent
    participant Agent3 as Editor Agent
    
    User->>Orchestrator: "Write article about AI"
    Orchestrator->>Agent1: Research topic
    Agent1-->>Orchestrator: Research results
    Orchestrator->>Agent2: Write draft (using research)
    Agent2-->>Orchestrator: Draft article
    Orchestrator->>Agent3: Edit and improve
    Agent3-->>Orchestrator: Final article
    Orchestrator-->>User: Polished article
    
    Note over User,Agent3: Sequential: Each step waits for previous
```

**সুবিধা:**
- ✅ ডেটা প্রবাহ স্পষ্ট
- ✅ ডিবাগ করা সহজ
- ✅ সম্পাদনের ক্রম অনুমানযোগ্য

**সীমাবদ্ধতা:**
- ❌ ধীর (সমান্তরালতা নেই)
- ❌ একটি ব্যর্থতা পুরো শৃঙ্খলকে থামিয়ে দেয়
- ❌ পরস্পরনির্ভর কাজ সামলাতে পারে না

**ব্যবহারের উদাহরণ:**
- কনটেন্ট তৈরির পাইপলাইন (গবেষণা → লেখা → সম্পাদনা → প্রকাশ)
- কোড তৈরি (পরিকল্পনা → বাস্তবায়ন → পরীক্ষা → স্থাপন)
- প্রতিবেদন তৈরি (ডেটা সংগ্রহ → বিশ্লেষণ → দৃশ্যায়ন → সারাংশ)

---

### প্যাটার্ন ২: সমান্তরাল সমন্বয় (ফ্যান-আউট/ফ্যান-ইন)

**কখন ব্যবহার করবেন**: স্বাধীন কাজগুলো একই সময়ে চলতে পারে এবং শেষে ফলাফল একত্র করা হয়।

```mermaid
graph TB
    User[User Request]
    Orchestrator[Orchestrator]
    Agent1[Analysis Agent]
    Agent2[Research Agent]
    Agent3[Data Agent]
    Aggregator[Result Aggregator]
    Response[Combined Response]
    
    User --> Orchestrator
    Orchestrator --> Agent1
    Orchestrator --> Agent2
    Orchestrator --> Agent3
    Agent1 --> Aggregator
    Agent2 --> Aggregator
    Agent3 --> Aggregator
    Aggregator --> Response
    
    style Orchestrator fill:#2196F3,stroke:#1976D2,stroke-width:3px,color:#fff
    style Aggregator fill:#4CAF50,stroke:#388E3C,stroke-width:3px,color:#fff
```

**সুবিধা:**
- ✅ দ্রুত (সমান্তরাল সম্পাদন)
- ✅ ত্রুটি-সহনশীল (আংশিক ফলাফল গ্রহণযোগ্য)
- ✅ অনুভূমিকভাবে স্কেল করা যায়

**সীমাবদ্ধতা:**
- ⚠️ ফলাফল ক্রমের বাইরে আসতে পারে
- ⚠️ সমষ্টিকরণ লজিক দরকার
- ⚠️ স্টেট ব্যবস্থাপনা জটিল

**ব্যবহারের উদাহরণ:**
- একাধিক উৎস থেকে ডেটা সংগ্রহ (API + ডেটাবেস + ওয়েব স্ক্র্যাপিং)
- প্রতিযোগিতামূলক বিশ্লেষণ (একাধিক মডেল সমাধান তৈরি করে, সেখান থেকে সেরাটি বেছে নেওয়া হয়)
- অনুবাদ পরিষেবা (একসঙ্গে একাধিক ভাষায় অনুবাদ)

---

### প্যাটার্ন ৩: স্তরবিন্যস্ত সমন্বয় (ব্যবস্থাপক-কর্মী)

**কখন ব্যবহার করবেন**: উপ-কাজসহ জটিল কর্মপ্রবাহে, যখন কাজ অর্পণ করা প্রয়োজন।

```mermaid
graph TB
    Master[Master Orchestrator]
    Manager1[Research Manager]
    Manager2[Content Manager]
    W1[Web Scraper]
    W2[Paper Analyzer]
    W3[Writer]
    W4[Editor]
    
    Master --> Manager1
    Master --> Manager2
    Manager1 --> W1
    Manager1 --> W2
    Manager2 --> W3
    Manager2 --> W4
    
    style Master fill:#FF9800,stroke:#F57C00,stroke-width:3px,color:#fff
    style Manager1 fill:#2196F3,stroke:#1976D2,stroke-width:2px,color:#fff
    style Manager2 fill:#2196F3,stroke:#1976D2,stroke-width:2px,color:#fff
```

**সুবিধা:**
- ✅ জটিল কর্মপ্রবাহ সামলায়
- ✅ মডুলার ও রক্ষণাবেক্ষণযোগ্য
- ✅ দায়িত্বের সীমানা স্পষ্ট

**সীমাবদ্ধতা:**
- ⚠️ আর্কিটেকচার আরও জটিল
- ⚠️ লেটেন্সি বেশি (একাধিক সমন্বয় স্তর)
- ⚠️ উন্নত অর্কেস্ট্রেশন প্রয়োজন

**ব্যবহারের উদাহরণ:**
- এন্টারপ্রাইজ নথি প্রক্রিয়াকরণ (শ্রেণিবিন্যাস → রাউট → প্রক্রিয়াকরণ → সংরক্ষণ)
- বহু-পর্যায়ের ডেটা পাইপলাইন (গ্রহণ → পরিষ্কার → রূপান্তর → বিশ্লেষণ → প্রতিবেদন)
- জটিল স্বয়ংক্রিয় কর্মপ্রবাহ (পরিকল্পনা → রিসোর্স বরাদ্দ → সম্পাদন → পর্যবেক্ষণ)

---

### প্যাটার্ন ৪: ইভেন্ট-চালিত সমন্বয় (প্রকাশ-সাবস্ক্রাইব)

**কখন ব্যবহার করবেন**: যখন এজেন্টদের ইভেন্টের প্রতিক্রিয়া জানাতে হয় এবং তাদের মধ্যে শিথিল সংযোগ কাম্য।

```mermaid
sequenceDiagram
    participant Agent1 as Data Collector
    participant EventBus as Azure Service Bus
    participant Agent2 as Analyzer
    participant Agent3 as Notifier
    participant Agent4 as Archiver
    
    Agent1->>EventBus: Publish "DataReceived" event
    EventBus->>Agent2: Subscribe: Analyze data
    EventBus->>Agent3: Subscribe: Send notification
    EventBus->>Agent4: Subscribe: Archive data
    
    Note over Agent1,Agent4: All subscribers process independently
    
    Agent2->>EventBus: Publish "AnalysisComplete" event
    EventBus->>Agent3: Subscribe: Send analysis report
```

**সুবিধা:**
- ✅ এজেন্টগুলোর মধ্যে শিথিল সংযোগ
- ✅ নতুন এজেন্ট যোগ করা সহজ (শুধু সাবস্ক্রাইব করলেই হয়)
- ✅ অ্যাসিঙ্ক্রোনাস প্রক্রিয়াকরণ
- ✅ স্থিতিস্থাপক (বার্তার স্থায়িত্ব)

**সীমাবদ্ধতা:**
- ⚠️ চূড়ান্ত সামঞ্জস্য
- ⚠️ ডিবাগ করা জটিল
- ⚠️ বার্তার ক্রম বজায় রাখার চ্যালেঞ্জ

**ব্যবহারের উদাহরণ:**
- রিয়েল-টাইম পর্যবেক্ষণ সিস্টেম (সতর্কতা, ড্যাশবোর্ড, লগ)
- বহু-চ্যানেল বিজ্ঞপ্তি (ইমেইল, SMS, পুশ, Slack)
- ডেটা প্রক্রিয়াকরণ পাইপলাইন (একই ডেটার একাধিক ভোক্তা)

---

### প্যাটার্ন ৫: ঐকমত্য-ভিত্তিক সমন্বয় (ভোটাভুটি/কোরাম)

**কখন ব্যবহার করবেন**: এগোনোর আগে একাধিক এজেন্টের সম্মতি প্রয়োজন হলে।

```mermaid
graph TB
    Input[Input Task]
    Agent1[Agent 1: gpt-4.1]
    Agent2[Agent 2: Claude]
    Agent3[Agent 3: Gemini]
    Voter[Consensus Voter]
    Output[Agreed Output]
    
    Input --> Agent1
    Input --> Agent2
    Input --> Agent3
    Agent1 --> Voter
    Agent2 --> Voter
    Agent3 --> Voter
    Voter --> Output
    
    style Voter fill:#9C27B0,stroke:#7B1FA2,stroke-width:3px,color:#fff
```

**সুবিধা:**
- ✅ নির্ভুলতা বেশি (একাধিক মতামত)
- ✅ ত্রুটি-সহনশীল (সংখ্যালঘু ব্যর্থতা গ্রহণযোগ্য)
- ✅ গুণমান নিশ্চিতকরণ অন্তর্নির্মিত

**সীমাবদ্ধতা:**
- ❌ ব্যয়বহুল (একাধিক মডেল কল)
- ❌ ধীর (সব এজেন্টের জন্য অপেক্ষা)
- ⚠️ দ্বন্দ্ব নিরসন প্রয়োজন

**ব্যবহারের উদাহরণ:**
- কনটেন্ট মডারেশন (একাধিক মডেল কনটেন্ট পর্যালোচনা করে)
- কোড পর্যালোচনা (একাধিক লিন্টার/বিশ্লেষক)
- রোগ নির্ণয় (একাধিক AI মডেল, বিশেষজ্ঞের যাচাই)

---

## আর্কিটেকচারের সারসংক্ষেপ

### Azure-এ সম্পূর্ণ মাল্টি-এজেন্ট সিস্টেম

```mermaid
graph TB
    User[User/API Client]
    APIM[Azure API Management]
    Orchestrator[Orchestrator Service<br/>Container App]
    ServiceBus[Azure Service Bus<br/>Queues / Topics]
    
    Agent1[Research Agent<br/>Container App]
    Agent2[Writer Agent<br/>Container App]
    Agent3[Analyst Agent<br/>Container App]
    Agent4[Reviewer Agent<br/>Container App]
    
    CosmosDB[(Cosmos DB<br/>Shared State)]
    Storage[Azure Storage<br/>Artifacts]
    AppInsights[Application Insights<br/>Monitoring]
    
    User --> APIM
    APIM --> Orchestrator
    
    Orchestrator --> ServiceBus
    ServiceBus --> Agent1
    ServiceBus --> Agent2
    ServiceBus --> Agent3
    ServiceBus --> Agent4
    
    Agent1 --> CosmosDB
    Agent2 --> CosmosDB
    Agent3 --> CosmosDB
    Agent4 --> CosmosDB
    
    Agent1 --> Storage
    Agent2 --> Storage
    Agent3 --> Storage
    Agent4 --> Storage
    
    Orchestrator -.-> AppInsights
    Agent1 -.-> AppInsights
    Agent2 -.-> AppInsights
    Agent3 -.-> AppInsights
    Agent4 -.-> AppInsights
    
    style Orchestrator fill:#FF9800,stroke:#F57C00,stroke-width:3px,color:#fff
    style ServiceBus fill:#9C27B0,stroke:#7B1FA2,stroke-width:3px,color:#fff
    style CosmosDB fill:#4CAF50,stroke:#388E3C,stroke-width:3px,color:#fff
```

**মূল উপাদান:**

| উপাদান | উদ্দেশ্য | Azure পরিষেবা |
|-----------|---------|---------------|
| **API গেটওয়ে** | প্রবেশবিন্দু, রেট সীমা নির্ধারণ, প্রমাণীকরণ | API Management |
| **অর্কেস্ট্রেটর** | এজেন্ট কর্মপ্রবাহ সমন্বয় করে | Container Apps |
| **বার্তা সারি** | অ্যাসিঙ্ক্রোনাস যোগাযোগ | Service Bus / Event Hubs |
| **এজেন্ট** | বিশেষায়িত AI কর্মী | Container Apps / Functions |
| **স্টেট স্টোর** | শেয়ার করা স্টেট, কাজের অগ্রগতি অনুসরণ | Cosmos DB |
| **আর্টিফ্যাক্ট স্টোরেজ** | নথি, ফলাফল, লগ | Blob Storage |
| **পর্যবেক্ষণ** | বিতরণকৃত ট্রেসিং, লগ | Application Insights |

Service Bus সারি/টপিক এবং Event Hubs হলো পৃথক পরিষেবা; এদের ডেলিভারি ও/ব্যবহারের মডেলও আলাদা। নিচের Service Bus কর্মী কোডের সরাসরি বিকল্প Event Hubs নয়। সমান্তরালতা, স্থায়ী বার্তা এবং মডেল ভোটাভুটি—এগুলো একা ত্রুটি-সহনশীলতা বা বেশি নির্ভুলতা নিশ্চিত করে না।

---

## পূর্বশর্ত

### প্রয়োজনীয় সরঞ্জাম

```bash
# Verify Azure Developer CLI
azd version
# Command reference baseline: azd 1.37.2

# Verify Azure CLI
az --version
# ✅ Expected: azure-cli 2.50.0 or higher

# Verify Docker (for local testing)
docker --version
# ✅ Expected: Docker version 20.10 or higher
```

### Azure-এর প্রয়োজনীয়তা

- সক্রিয় Azure সাবস্ক্রিপশন
- নিম্নলিখিত তৈরি করার অনুমতি:
  - Container Apps
  - Service Bus নেমস্পেস
  - Cosmos DB অ্যাকাউন্ট
  - স্টোরেজ অ্যাকাউন্ট
  - Application Insights

### পূর্বশর্ত জ্ঞান

আপনার সম্পন্ন করা থাকা উচিত:
- [কনফিগারেশন ব্যবস্থাপনা](../chapter-03-configuration/configuration.md)
- [প্রমাণীকরণ ও নিরাপত্তা](../chapter-03-configuration/authsecurity.md)
- [মাইক্রোসার্ভিসের উদাহরণ](../../../../examples/microservices)

---

## বাস্তবায়ন নির্দেশিকা

> **নকশার খণ্ডাংশ, স্থাপনযোগ্য ল্যাব নয়:** প্রকল্পের ট্রি এবং `File:` নিচের লেবেলগুলো আপনার নিজের প্রকল্পে তৈরি করার ফাইল বর্ণনা করে; এই রিপোজিটরিতে সম্পূর্ণ `multi-agent-system` অ্যাপ্লিকেশন নেই। অনুপস্থিত অংশের মধ্যে আছে main/প্যারামিটার টেমপ্লেট, Container Apps পরিবেশ/রেজিস্ট্রি, Dockerfile ও ডিপেন্ডেন্সি লক, Cosmos ডেটাবেস/কনটেইনার সেটআপ, মডেল ডিপ্লয়মেন্ট, আইডেন্টিটি/রোল কনফিগারেশন, স্কেলিং নিয়ম এবং সমান্তরাল কর্মী/সারি। এসব ফাইল তৈরি হবে বলে আশা করবেন না `azd init` বা `azd up` কোনো পরিবর্তন ছাড়াই স্নিপেটগুলো স্থাপন করতে পারবেন। চালানো যায় এমন সূচনাবিন্দুর জন্য সম্পন্ন করুন [মাল্টি-এজেন্টের মৌলিক বিষয়](../chapter-05-multi-agent/multi-agent-basics.md).

**রানটাইমের পূর্বধারণা:** Python 3.10+, `azure-servicebus`, `azure-cosmos`, `openai`, Flask, এবং (পর্যবেক্ষণের জন্য) `azure-monitor-opentelemetry`; প্রতিটি সার্ভিস ইমেজে Python-এর import path-এ রাখুন। Cosmos `shared` কনটেইনারটি অবশ্যই আগে থেকেই থাকতে হবে। `agent-state/tasks` পার্টিশন কী `/id`। কী-ভিত্তিক সংযোগ এই খণ্ডাংশগুলো সহজ করে, তবে এটি উৎপাদন পরিবেশের জন্য নির্দেশনা নয়: সীমিত পরিসরের Service Bus-এ পরিচালিত পরিচয় ব্যবহার করাই শ্রেয়/Cosmos/OpenAI ডেটা-প্লেন রোল। আউটপুট বা লগে কী প্রকাশ করবেন না।

Service Bus-এ ডেলিভারি **অন্তত একবার হয়**. প্রতি কাজের জন্য idempotency স্থায়ীভাবে সংরক্ষণ করুন **এবং ধাপ**, আশাবাদী সমসাময়িকতা ব্যবহার করুন (ETags) স্টেট পড়া/পরিবর্তন করা/লেখার জন্য, এবং দীর্ঘ প্রক্রিয়াকরণের সময় বার্তার লক নবায়ন করুন। নিচের সাধারণ স্টেট ম্যানেজারটি কেবল ধারাবাহিকভাবে কাজ করে এবং উৎপাদন পরিবেশের এসব নিশ্চয়তা বাস্তবায়ন করে না।

### প্রকল্পের কাঠামো

```
multi-agent-system/
├── azure.yaml                    # AZD configuration
├── infra/
│   ├── main.bicep               # Main infrastructure
│   ├── core/
│   │   ├── servicebus.bicep     # Message queue
│   │   ├── cosmos.bicep         # State store
│   │   ├── storage.bicep        # Artifact storage
│   │   └── monitoring.bicep     # Application Insights
│   └── app/
│       ├── orchestrator.bicep   # Orchestrator service
│       └── agent.bicep          # Agent template
└── src/
    ├── orchestrator/            # Orchestration logic
    │   ├── app.py
    │   ├── workflows.py
    │   └── Dockerfile
    ├── agents/
    │   ├── research/            # Research agent
    │   ├── writer/              # Writer agent
    │   ├── analyst/             # Analyst agent
    │   └── reviewer/            # Reviewer agent
    └── shared/
        ├── state_manager.py     # Shared state logic
        └── message_handler.py   # Message handling
```

---

## পাঠ ১: ধারাবাহিক সমন্বয় প্যাটার্ন

### বাস্তবায়ন: কনটেন্ট তৈরির পাইপলাইন

চলুন একটি ধারাবাহিক পাইপলাইন নকশা করি: গবেষণা → লেখা → সম্পাদনা। প্রকাশ এই উদাহরণের আওতায় নেই।

### ১. AZD কনফিগারেশন

**ফাইল: `azure.yaml`**

```yaml
name: content-pipeline
metadata:
  template: multi-agent-sequential@1.0.0

services:
  orchestrator:
    project: ./src/orchestrator
    language: python
    host: containerapp
  
  research-agent:
    project: ./src/agents/research
    language: python
    host: containerapp
  
  writer-agent:
    project: ./src/agents/writer
    language: python
    host: containerapp
  
  editor-agent:
    project: ./src/agents/editor
    language: python
    host: containerapp
```

### ২. অবকাঠামো: সমন্বয়ের জন্য Service Bus

**ফাইল: `infra/core/servicebus.bicep`**

```bicep
param name string
param location string
param tags object = {}

resource serviceBusNamespace 'Microsoft.ServiceBus/namespaces@2022-10-01-preview' = {
  name: name
  location: location
  tags: tags
  sku: {
    name: 'Standard'
    tier: 'Standard'
  }
  properties: {
    minimumTlsVersion: '1.2'
  }
}

// Queue for orchestrator → research agent
resource researchQueue 'Microsoft.ServiceBus/namespaces/queues@2022-10-01-preview' = {
  parent: serviceBusNamespace
  name: 'research-tasks'
  properties: {
    maxDeliveryCount: 3
    lockDuration: 'PT5M'
    deadLetteringOnMessageExpiration: true
  }
}

// Queue for research agent → writer agent
resource writerQueue 'Microsoft.ServiceBus/namespaces/queues@2022-10-01-preview' = {
  parent: serviceBusNamespace
  name: 'writer-tasks'
  properties: {
    maxDeliveryCount: 3
    lockDuration: 'PT5M'
  }
}

// Queue for writer agent → editor agent
resource editorQueue 'Microsoft.ServiceBus/namespaces/queues@2022-10-01-preview' = {
  parent: serviceBusNamespace
  name: 'editor-tasks'
  properties: {
    maxDeliveryCount: 3
    lockDuration: 'PT5M'
  }
}

output namespace string = serviceBusNamespace.name
// Do not output RootManageSharedAccessKey. Resolve scoped credentials
// securely or use managed identity in the application and scale rules.
```

### ৩. শেয়ার করা স্টেট ম্যানেজার

**ফাইল: `src/shared/state_manager.py`**

```python
from azure.cosmos import CosmosClient, PartitionKey
from datetime import datetime, timezone
import os

class StateManager:
    """Manages shared state across agents using Cosmos DB"""
    
    def __init__(self):
        endpoint = os.environ['COSMOS_ENDPOINT']
        key = os.environ['COSMOS_KEY']
        
        self.client = CosmosClient(endpoint, key)
        self.database = self.client.get_database_client('agent-state')
        self.container = self.database.get_container_client('tasks')
    
    def create_task(self, task_id: str, task_type: str, input_data: dict):
        """Create a new task"""
        task = {
            'id': task_id,
            'type': task_type,
            'status': 'pending',
            'input': input_data,
            'created_at': datetime.now(timezone.utc).isoformat(),
            'steps': []
        }
        self.container.create_item(task)
        return task
    
    def update_task_step(self, task_id: str, step_name: str, result: dict):
        """Update task with completed step"""
        task = self.container.read_item(task_id, partition_key=task_id)
        
        task['steps'].append({
            'name': step_name,
            'completed_at': datetime.now(timezone.utc).isoformat(),
            'result': result
        })
        
        self.container.replace_item(task_id, task)
        return task
    
    def complete_task(self, task_id: str, final_result: dict):
        """Mark task as complete"""
        task = self.container.read_item(task_id, partition_key=task_id)
        task['status'] = 'completed'
        task['result'] = final_result
        task['completed_at'] = datetime.now(timezone.utc).isoformat()
        self.container.replace_item(task_id, task)
        return task
    
    def get_task(self, task_id: str):
        """Retrieve task state"""
        return self.container.read_item(task_id, partition_key=task_id)
```

### ৪. অর্কেস্ট্রেটর সার্ভিস

**ফাইল: `src/orchestrator/app.py`**

```python
from flask import Flask, request, jsonify
from azure.servicebus import ServiceBusClient, ServiceBusMessage
import json
import uuid
import os
from shared.state_manager import StateManager

app = Flask(__name__)
state_manager = StateManager()

# Service Bus connection
servicebus_connection_str = os.environ['SERVICEBUS_CONNECTION_STRING']
servicebus_client = ServiceBusClient.from_connection_string(servicebus_connection_str)

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'healthy', 'service': 'orchestrator'})

@app.route('/create-content', methods=['POST'])
def create_content():
    """
    Sequential workflow: Research → Write → Edit (returns a draft; no publishing)
    """
    data = request.get_json(silent=True) or {}
    topic = data.get('topic')
    
    if not topic:
        return jsonify({'error': 'Topic required'}), 400
    
    # Create task in state store
    task_id = str(uuid.uuid4())
    task = state_manager.create_task(
        task_id=task_id,
        task_type='content_creation',
        input_data={'topic': topic}
    )
    
    # Send message to research agent (first step)
    sender = servicebus_client.get_queue_sender('research-tasks')
    message = ServiceBusMessage(
        body=json.dumps({
            'task_id': task_id,
            'topic': topic,
            'next_queue': 'writer-tasks'  # Where to send results
        }),
        content_type='application/json'
    )
    
    with sender:
        sender.send_messages(message)
    
    return jsonify({
        'task_id': task_id,
        'status': 'started',
        'workflow': 'sequential',
        'steps': ['research', 'write', 'edit'],
        'message': 'Content creation pipeline initiated'
    }), 202

@app.route('/task/<task_id>', methods=['GET'])
def get_task_status(task_id):
    """Check task status"""
    try:
        task = state_manager.get_task(task_id)
        return jsonify(task)
    except Exception as e:
        return jsonify({'error': str(e)}), 404

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
```

### ৫. গবেষণা এজেন্ট

**ফাইল: `src/agents/research/app.py`**

```python
from azure.servicebus import ServiceBusClient, ServiceBusMessage
from openai import AzureOpenAI
import json
import os
import time
from shared.state_manager import StateManager

# Initialize clients
state_manager = StateManager()
servicebus_client = ServiceBusClient.from_connection_string(
    os.environ['SERVICEBUS_CONNECTION_STRING']
)

openai_client = AzureOpenAI(
    api_key=os.environ['AZURE_OPENAI_API_KEY'],
    api_version="2024-10-21",
    azure_endpoint=os.environ['AZURE_OPENAI_ENDPOINT']
)

def process_research_task(message_data):
    """Process research request and pass to writer"""
    task_id = message_data['task_id']
    topic = message_data['topic']
    next_queue = message_data['next_queue']
    
    print(f"🔬 Researching: {topic}")
    
    # Call Microsoft Foundry Models for research
    response = openai_client.chat.completions.create(
        model=os.environ['AZURE_OPENAI_DEPLOYMENT'],
        messages=[
            {"role": "system", "content": "You are a research assistant. Provide comprehensive research on the given topic."},
            {"role": "user", "content": f"Research this topic thoroughly: {topic}"}
        ],
        max_tokens=1500
    )
    
    research_results = response.choices[0].message.content
    
    # Update state
    state_manager.update_task_step(
        task_id=task_id,
        step_name='research',
        result={'research': research_results}
    )
    
    # Send to next agent (writer)
    sender = servicebus_client.get_queue_sender(next_queue)
    message = ServiceBusMessage(
        body=json.dumps({
            'task_id': task_id,
            'topic': topic,
            'research': research_results,
            'next_queue': 'editor-tasks'
        }),
        content_type='application/json'
    )
    
    with sender:
        sender.send_messages(message)
    
    print(f"✅ Research complete for task {task_id}")

def main():
    """Listen to research queue"""
    receiver = servicebus_client.get_queue_receiver('research-tasks')
    
    print("🔬 Research Agent started, listening for tasks...")
    
    with receiver:
        while True:
            messages = receiver.receive_messages(max_wait_time=5)
            for message in messages:
                try:
                    message_data = json.loads(str(message))
                    process_research_task(message_data)
                    receiver.complete_message(message)
                except Exception as e:
                    print(f"❌ Error processing message: {e}")
                    receiver.abandon_message(message)

if __name__ == '__main__':
    main()
```

### ৬. লেখক এজেন্ট

**ফাইল: `src/agents/writer/app.py`**

```python
from azure.servicebus import ServiceBusClient, ServiceBusMessage
from openai import AzureOpenAI
import json
import os
from shared.state_manager import StateManager

state_manager = StateManager()
servicebus_client = ServiceBusClient.from_connection_string(
    os.environ['SERVICEBUS_CONNECTION_STRING']
)

openai_client = AzureOpenAI(
    api_key=os.environ['AZURE_OPENAI_API_KEY'],
    api_version="2024-10-21",
    azure_endpoint=os.environ['AZURE_OPENAI_ENDPOINT']
)

def process_writing_task(message_data):
    """Write article based on research"""
    task_id = message_data['task_id']
    topic = message_data['topic']
    research = message_data['research']
    next_queue = message_data['next_queue']
    
    print(f"✍️ Writing article: {topic}")
    
    # Call Microsoft Foundry Models to write article
    response = openai_client.chat.completions.create(
        model=os.environ['AZURE_OPENAI_DEPLOYMENT'],
        messages=[
            {"role": "system", "content": "You are a professional writer. Write engaging, well-structured articles."},
            {"role": "user", "content": f"Based on this research:\n\n{research}\n\nWrite a comprehensive article about: {topic}"}
        ],
        max_tokens=2000
    )
    
    article_draft = response.choices[0].message.content
    
    # Update state
    state_manager.update_task_step(
        task_id=task_id,
        step_name='writing',
        result={'draft': article_draft}
    )
    
    # Send to editor
    sender = servicebus_client.get_queue_sender(next_queue)
    message = ServiceBusMessage(
        body=json.dumps({
            'task_id': task_id,
            'topic': topic,
            'draft': article_draft
        }),
        content_type='application/json'
    )
    
    with sender:
        sender.send_messages(message)
    
    print(f"✅ Article draft complete for task {task_id}")

def main():
    """Listen to writer queue"""
    receiver = servicebus_client.get_queue_receiver('writer-tasks')
    
    print("✍️ Writer Agent started, listening for tasks...")
    
    with receiver:
        while True:
            messages = receiver.receive_messages(max_wait_time=5)
            for message in messages:
                try:
                    message_data = json.loads(str(message))
                    process_writing_task(message_data)
                    receiver.complete_message(message)
                except Exception as e:
                    print(f"❌ Error: {e}")
                    receiver.abandon_message(message)

if __name__ == '__main__':
    main()
```

### ৭. সম্পাদক এজেন্ট

**ফাইল: `src/agents/editor/app.py`**

```python
from azure.servicebus import ServiceBusClient
from openai import AzureOpenAI
import json
import os
from shared.state_manager import StateManager

state_manager = StateManager()
servicebus_client = ServiceBusClient.from_connection_string(
    os.environ['SERVICEBUS_CONNECTION_STRING']
)

openai_client = AzureOpenAI(
    api_key=os.environ['AZURE_OPENAI_API_KEY'],
    api_version="2024-10-21",
    azure_endpoint=os.environ['AZURE_OPENAI_ENDPOINT']
)

def process_editing_task(message_data):
    """Edit and finalize article"""
    task_id = message_data['task_id']
    topic = message_data['topic']
    draft = message_data['draft']
    
    print(f"📝 Editing article: {topic}")
    
    # Call Microsoft Foundry Models to edit
    response = openai_client.chat.completions.create(
        model=os.environ['AZURE_OPENAI_DEPLOYMENT'],
        messages=[
            {"role": "system", "content": "You are an expert editor. Improve grammar, clarity, and structure."},
            {"role": "user", "content": f"Edit and improve this article:\n\n{draft}"}
        ],
        max_tokens=2000
    )
    
    final_article = response.choices[0].message.content
    
    # Mark task as complete
    state_manager.complete_task(
        task_id=task_id,
        final_result={
            'topic': topic,
            'final_article': final_article,
            'word_count': len(final_article.split())
        }
    )
    
    print(f"✅ Article finalized for task {task_id}")

def main():
    """Listen to editor queue"""
    receiver = servicebus_client.get_queue_receiver('editor-tasks')
    
    print("📝 Editor Agent started, listening for tasks...")
    
    with receiver:
        while True:
            messages = receiver.receive_messages(max_wait_time=5)
            for message in messages:
                try:
                    message_data = json.loads(str(message))
                    process_editing_task(message_data)
                    receiver.complete_message(message)
                except Exception as e:
                    print(f"❌ Error: {e}")
                    receiver.abandon_message(message)

if __name__ == '__main__':
    main()
```

### ৮. স্থাপন ও পরীক্ষা

এই কমান্ডগুলো প্রযোজ্য **শুধু অনুপস্থিত প্রকল্প ফাইলগুলো বাস্তবায়নের পর**. Foundry এজেন্টের ইন্টারঅ্যাক্টিভ ইনিশিয়ালাইজেশন একটি আলাদা কর্মপ্রবাহ; এটি এই Service Bus নকশা তৈরি করে না।

```bash
# In your completed custom project
azd up

# Alternative in a SEPARATE empty folder (GA bundle workflow requires azd >= 1.37.0)
azd ext install microsoft.foundry
azd ai agent init
azd up
```

> দেখুন [AZD AI CLI কমান্ড](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) সব `azd ai` ফ্ল্যাগ ও অপশন দেখতে।

```bash
# Get orchestrator URL
ORCHESTRATOR_URL=$(azd env get-values | grep ORCHESTRATOR_URL | cut -d '=' -f2 | tr -d '"')

# Create content
curl -X POST $ORCHESTRATOR_URL/create-content \
  -H "Content-Type: application/json" \
  -d '{"topic": "The Future of AI in Healthcare"}'
```

**✅ প্রত্যাশিত আউটপুট:**
```json
{
  "task_id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
  "status": "started",
  "workflow": "sequential",
  "steps": ["research", "write", "edit"],
  "message": "Content creation pipeline initiated"
}
```

**কাজের অগ্রগতি পরীক্ষা করুন:**
```bash
TASK_ID="a1b2c3d4-e5f6-7890-abcd-ef1234567890"
curl $ORCHESTRATOR_URL/task/$TASK_ID
```

**✅ প্রত্যাশিত আউটপুট (সম্পন্ন):**
```json
{
  "id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
  "type": "content_creation",
  "status": "completed",
  "steps": [
    {
      "name": "research",
      "completed_at": "2025-11-19T10:30:00Z",
      "result": {"research": "..."}
    },
    {
      "name": "writing",
      "completed_at": "2025-11-19T10:32:00Z",
      "result": {"draft": "..."}
    }
  ],
  "result": {
    "topic": "The Future of AI in Healthcare",
    "final_article": "...",
    "word_count": 1500
  }
}
```

---

## পাঠ ২: সমান্তরাল সমন্বয় প্যাটার্ন

### বাস্তবায়ন: একাধিক উৎস থেকে গবেষণার সমষ্টিকারী

চলুন এমন একটি সমান্তরাল সিস্টেম তৈরি করি, যা একই সময়ে একাধিক উৎস থেকে তথ্য সংগ্রহ করে।

### সমান্তরাল অর্কেস্ট্রেটর

**ফাইল: `src/orchestrator/parallel_workflow.py`**

```python
from flask import Flask, request, jsonify
from azure.servicebus import ServiceBusClient, ServiceBusMessage
import json
import uuid
import os
from shared.state_manager import StateManager

app = Flask(__name__)
state_manager = StateManager()

servicebus_client = ServiceBusClient.from_connection_string(
    os.environ['SERVICEBUS_CONNECTION_STRING']
)

@app.route('/research-parallel', methods=['POST'])
def research_parallel():
    """
    Parallel workflow: Multiple agents work simultaneously
    """
    data = request.json
    query = data.get('query')
    
    task_id = str(uuid.uuid4())
    task = state_manager.create_task(
        task_id=task_id,
        task_type='parallel_research',
        input_data={
            'query': query,
            'agents': ['web', 'academic', 'news', 'social']
        }
    )
    
    # Fan-out: publish sequentially; workers may process concurrently.
    agents = [
        ('web-research-queue', 'web'),
        ('academic-research-queue', 'academic'),
        ('news-research-queue', 'news'),
        ('social-research-queue', 'social')
    ]
    
    for queue_name, agent_type in agents:
        sender = servicebus_client.get_queue_sender(queue_name)
        message = ServiceBusMessage(
            body=json.dumps({
                'task_id': task_id,
                'query': query,
                'agent_type': agent_type,
                'result_queue': 'aggregation-queue'
            }),
            content_type='application/json'
        )
        
        with sender:
            sender.send_messages(message)
    
    return jsonify({
        'task_id': task_id,
        'status': 'started',
        'workflow': 'parallel',
        'agents_dispatched': 4,
        'message': 'Parallel research initiated'
    }), 202

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
```

### সমষ্টিকরণ লজিক

**ফাইল: `src/agents/aggregator/app.py`**

```python
from azure.servicebus import ServiceBusClient
import json
import os
from collections import defaultdict
from shared.state_manager import StateManager

state_manager = StateManager()
servicebus_client = ServiceBusClient.from_connection_string(
    os.environ['SERVICEBUS_CONNECTION_STRING']
)

# Single-process demo only: not durable or shared across replicas.
# Production: use durable unique (task_id, agent_type) result records.
task_results = defaultdict(dict)
expected_agents = 4  # web, academic, news, social

def process_result(message_data):
    """Aggregate results from parallel agents"""
    task_id = message_data['task_id']
    agent_type = message_data['agent_type']
    result = message_data['result']
    
    # Store result
    task_results[task_id][agent_type] = {
        'agent': agent_type,
        'data': result
    }
    
    print(f"📊 Received result from {agent_type} agent ({len(task_results[task_id])}/{expected_agents})")
    
    # Check if all agents completed (fan-in)
    if len(task_results[task_id]) == expected_agents:
        print(f"✅ All agents completed for task {task_id}. Aggregating...")
        
        # Combine results
        aggregated = {
            'query': message_data['query'],
            'sources': list(task_results[task_id].values()),
            'summary': generate_summary(list(task_results[task_id].values()))
        }
        
        # Mark complete
        state_manager.complete_task(task_id, aggregated)
        
        # Clean up
        del task_results[task_id]
        
        print(f"✅ Aggregation complete for task {task_id}")

def generate_summary(results):
    """Generate summary from all sources"""
    summaries = [r['data'].get('summary', '') for r in results]
    return '\n\n'.join(summaries)

def main():
    """Listen to aggregation queue"""
    receiver = servicebus_client.get_queue_receiver('aggregation-queue')
    
    print("📊 Aggregator started, listening for results...")
    
    with receiver:
        while True:
            messages = receiver.receive_messages(max_wait_time=5)
            for message in messages:
                try:
                    message_data = json.loads(str(message))
                    process_result(message_data)
                    receiver.complete_message(message)
                except Exception as e:
                    print(f"❌ Error: {e}")
                    receiver.abandon_message(message)

if __name__ == '__main__':
    main()
```

**সমান্তরাল প্যাটার্নের সুবিধা:**
- ⚡ **সম্ভাব্যভাবে কম লেটেন্সি** (সর্বাধিক ধীর কর্মীর সময় এবং সমন্বয়ের অতিরিক্ত সময়ের মধ্যে সীমাবদ্ধ)
- 🔄 **আংশিক ফলাফল সমর্থন করতে পারে** স্পষ্ট সময়সীমা ও ব্যর্থতা নীতি থাকলে (মৌলিক সমষ্টিকারীতে এটি বাস্তবায়িত নয়)
- 📈 **স্কেলযোগ্য** (সহজেই আরও এজেন্ট যোগ করুন)

---

## ব্যবহারিক অনুশীলন

### অনুশীলন ১: টাইমআউট পরিচালনা যোগ করুন ⭐⭐ (মাঝারি)

**লক্ষ্য**: টাইমআউট লজিক বাস্তবায়ন করুন, যাতে ধীর এজেন্টের জন্য সমষ্টিকারীকে অনির্দিষ্টকাল অপেক্ষা করতে না হয়।

**শুরুর অবস্থা:** কিউ কর্মীতে একীভূত করার আগে স্থানীয় সময়সীমার এই সিমুলেশনটি চালান। শুধু অন্য বার্তা এলে টাইমআউট পরীক্ষা করা হয়—এমন হলে অনুপস্থিত কর্মী কিছুই না পাঠালে টাইমআউট কখনো ঘটবে না।

**ধাপ**:

1. **সমষ্টিকারীতে টাইমআউট ট্র্যাকিং যোগ করুন:**

```python
import asyncio

async def simulated_agent(name, delay):
    await asyncio.sleep(delay)
    return {'agent': name, 'result': 'done'}

async def main():
    tasks = [asyncio.create_task(simulated_agent(name, delay))
             for name, delay in [('web', 0.1), ('academic', 0.2),
                                 ('news', 0.3), ('social', 3)]]
    done, pending = await asyncio.wait(tasks, timeout=1)
    results = [task.result() for task in done]
    for task in pending:
        task.cancel()
    await asyncio.gather(*pending, return_exceptions=True)
    print({'completed_agents': len(results), 'timed_out': bool(pending)})
    assert len(results) == 3 and pending

asyncio.run(main())
```

2. **প্রত্যাশিত আউটপুট:**

```text
{'completed_agents': 3, 'timed_out': True}
```

3. **কিউ-সিস্টেমে একীভূতকরণ (নকশার কাজ):** কাজ তৈরি করার সময় ডেলিভারির সময়সীমা ও প্রত্যাশিত এজেন্টগুলো স্থায়ীভাবে সংরক্ষণ করুন, আগত ফলাফল থেকে স্বাধীনভাবে পর্যায়ক্রমিক সময়সীমা পরীক্ষা চালান, আংশিক ফলাফল পরমাণবিকভাবে চূড়ান্ত করুন এবং চূড়ান্ত করা কাজের দেরিতে আসা/ডুপ্লিকেট বার্তা উপেক্ষা করুন। স্থানীয় টাইমআউট দূরবর্তী কর্মীদের বাতিল করে না।

শুধু আপনার বাস্তবায়িত প্রকল্পের জন্য:

```bash
azd deploy aggregator

# Submit task
curl -X POST $ORCHESTRATOR_URL/research-parallel \
  -H "Content-Type: application/json" \
  -d '{"query": "AI safety research"}'

# Check results after 30 seconds
curl $ORCHESTRATOR_URL/task/$TASK_ID
```

**✅ সাফল্যের মানদণ্ড:**
- ✅ কোনো এজেন্টের কাজ অসম্পূর্ণ থাকলেও স্থানীয় পরীক্ষা এক সেকেন্ডের সময়সীমার পর ফিরে আসে
- ✅ প্রতিক্রিয়ায় আংশিক ফলাফল নির্দেশ করা হয় (`"timed_out": true`)
- ✅ উপলভ্য ফলাফল ফেরত আসে (৪টির মধ্যে ৩টি এজেন্ট)

**সময়**: ২০–২৫ মিনিট

---

### অনুশীলন ২: পুনঃচেষ্টার লজিক বাস্তবায়ন ⭐⭐⭐ (উন্নত)

**লক্ষ্য**: হাল ছেড়ে দেওয়ার আগে ব্যর্থ এজেন্টের কাজ স্বয়ংক্রিয়ভাবে আবার চেষ্টা করুন।

**ধাপ**:

1. **নিজস্ব পুনঃচেষ্টা কাউন্টার পুনরায় কিউতে পাঠানোর বদলে Service Bus ডেলিভারি কাউন্ট ব্যবহার করুন:**

```python
import json
import time
# Integration fragment: use a live peek-lock ServiceBusReceiver.
# Set queue maxDeliveryCount to 4 for one attempt + up to three retries.
```

2. **এজেন্টে পুনঃচেষ্টা হ্যান্ডলার যোগ করুন:**

```python
def process_with_retry(message, receiver, process_func):
    """Process message with automatic retry on failure"""
    try:
        message_data = json.loads(str(message))
        
        # Process the message
        process_func(message_data)
        
        # Success - complete
        receiver.complete_message(message)
        
    except Exception as e:
        if message.delivery_count < 4:
            # Bounded exponential delay: 5s, 10s, 20s.
            # Renew the lock if processing + waiting can exceed its duration.
            time.sleep(5 * 2 ** (message.delivery_count - 1))
            receiver.abandon_message(message)
        else:
            # Max retries exceeded - move to dead letter queue
            print(f"❌ Max attempts exceeded for message {message.message_id}")
            receiver.dead_letter_message(
                message,
                reason="MaxRetriesExceeded",
                error_description=str(e)
            )
```

3. **ডেড-লেটার কিউ পর্যবেক্ষণ করুন:**

```python
def monitor_dead_letters():
    """Check dead letter queue for failed messages"""
    receiver = servicebus_client.get_queue_receiver(
        'research-tasks',
        sub_queue='deadletter'
    )
    
    with receiver:
        messages = receiver.receive_messages(max_wait_time=5)
        for message in messages:
            print(f"☠️ Dead letter: {message.message_id}")
            print(f"Reason: {message.dead_letter_reason}")
            print(f"Description: {message.dead_letter_error_description}")
```

**✅ সাফল্যের মানদণ্ড:**
- ✅ ব্যর্থ কাজ স্বয়ংক্রিয়ভাবে আবার চেষ্টা করা হয় (সর্বোচ্চ ৩ বার)
- ✅ পুনঃচেষ্টার মধ্যে এক্সপোনেনশিয়াল ব্যাকঅফ (৫ সেকেন্ড, ১০ সেকেন্ড, ২০ সেকেন্ড), প্রয়োজন হলে বার্তার লক নবায়নসহ
- ✅ সর্বোচ্চ পুনঃচেষ্টার পর বার্তাগুলো ডেড-লেটার কিউতে যায়
- ✅ ডেড-লেটার বার্তা পরিদর্শন করা যায়; পুনরায় চালাতে আলাদা idempotent পুনরুদ্ধার কর্মপ্রবাহ দরকার

**সময়**: ৩০–৪০ মিনিট

---

### অনুশীলন ৩: সার্কিট ব্রেকার বাস্তবায়ন ⭐⭐⭐ (উন্নত)

**লক্ষ্য**: ব্যর্থ এজেন্টগুলোর কাছে অনুরোধ বন্ধ করে ধারাবাহিক ব্যর্থতা রোধ করুন।

**ধাপ**:

1. **সার্কিট ব্রেকার ক্লাস তৈরি করুন:**

```python
from enum import Enum
from datetime import datetime, timedelta, timezone

class CircuitState(Enum):
    CLOSED = "closed"      # Normal operation
    OPEN = "open"          # Failing, reject requests
    HALF_OPEN = "half_open"  # Testing if recovered

class CircuitBreaker:
    def __init__(self, failure_threshold=5, timeout_seconds=60):
        self.failure_threshold = failure_threshold
        self.timeout_seconds = timeout_seconds
        self.failure_count = 0
        self.last_failure_time = None
        self.state = CircuitState.CLOSED
    
    def call(self, func):
        """Execute function with circuit breaker protection"""
        if self.state == CircuitState.OPEN:
            # Check if timeout expired
            if datetime.now(timezone.utc) - self.last_failure_time > timedelta(seconds=self.timeout_seconds):
                self.state = CircuitState.HALF_OPEN
                print("🔄 Circuit breaker: HALF_OPEN (testing)")
            else:
                raise Exception(f"Circuit breaker OPEN for agent. Try again in {self.timeout_seconds}s")
        
        try:
            result = func()
            
            # Success
            self.failure_count = 0 # Count consecutive failures only
            if self.state == CircuitState.HALF_OPEN:
                self.state = CircuitState.CLOSED
                self.failure_count = 0
                print("✅ Circuit breaker: CLOSED (recovered)")
            
            return result
            
        except Exception as e:
            self.failure_count += 1
            self.last_failure_time = datetime.now(timezone.utc)
            
            if self.failure_count >= self.failure_threshold:
                self.state = CircuitState.OPEN
                print(f"🔴 Circuit breaker: OPEN (too many failures)")
            
            raise
```

2. **এজেন্ট কলগুলোতে প্রয়োগ করুন:**

```python
# In orchestrator
agent_circuits = {
    'web': CircuitBreaker(failure_threshold=5, timeout_seconds=60),
    'academic': CircuitBreaker(failure_threshold=5, timeout_seconds=60),
    'news': CircuitBreaker(failure_threshold=5, timeout_seconds=60),
    'social': CircuitBreaker(failure_threshold=5, timeout_seconds=60)
}

def send_to_agent(agent_type, message_data):
    """Send with circuit breaker protection"""
    circuit = agent_circuits[agent_type]
    
    try:
        circuit.call(lambda: send_message(agent_type, message_data))
    except Exception as e:
        print(f"⚠️ Skipping {agent_type} agent: {e}")
        # Continue with other agents
```

এই সার্কিটটি সুরক্ষা দেয় **প্রেরণ অপারেশনকে**, দূরবর্তী কর্মী কাজটি সম্পন্ন করেছে কি না, তা নয়: সফলভাবে একটি বার্তা কিউতে যোগ করা থেকে কোনো এজেন্ট সক্রিয় আছে কি না, সে সম্পর্কে কিছুই জানা যায় না। `send_message` হলো আপনার অ্যাপ্লিকেশনের প্রেরক ফাংশন। কার্যকরী সার্কিটের জন্য, পর্যবেক্ষণ করা কাজের ব্যর্থতাগুলো পাঠান/টাইমআউটগুলো একটি স্থায়ী সমন্বয়কারীর কাছে। এই ইন-মেমরি ক্লাসটি একক-থ্রেডের প্রদর্শনী, বিতরণকৃত সার্কিট ব্রেকার নয়।

3. **সার্কিট ব্রেকারটি স্থানীয়ভাবে পরীক্ষা করুন:**

```python
# Run after the class definition; no Azure changes required.
circuit = CircuitBreaker(failure_threshold=5, timeout_seconds=0)
def fail():
    raise RuntimeError("simulated failure")
for _ in range(5):
    try:
        circuit.call(fail)
    except RuntimeError:
        pass
assert circuit.state == CircuitState.OPEN
assert circuit.call(lambda: "recovered") == "recovered"
assert circuit.state == CircuitState.CLOSED
print("Circuit breaker recovery verified")
```

**✅ সাফল্যের মানদণ্ড:**
- ✅ ৫টি ব্যর্থতার পর সার্কিট খুলে যায় (অনুরোধ প্রত্যাখ্যান করে)
- ✅ ৬০ সেকেন্ড পর সার্কিট হাফ-ওপেন হয় (পুনরুদ্ধার পরীক্ষা করে)
- ✅ অন্যান্য এজেন্ট স্বাভাবিকভাবে কাজ চালিয়ে যায়
- ✅ এজেন্ট পুনরুদ্ধার হলে সার্কিট স্বয়ংক্রিয়ভাবে বন্ধ হয়

**সময়**: ৪০–৫০ মিনিট

---

## পর্যবেক্ষণ ও ডিবাগিং

### Application Insights দিয়ে বিতরণকৃত ট্রেসিং

**ফাইল: `src/shared/tracing.py`**

```python
from azure.monitor.opentelemetry import configure_azure_monitor
from opentelemetry import trace
from opentelemetry.trace import SpanKind
import logging
import os

connection_string = os.environ.get('APPLICATIONINSIGHTS_CONNECTION_STRING')

# Configure once per process. Message send/receive trace-context propagation
# and agent attributes on exceptions need explicit instrumentation.
if connection_string:
    configure_azure_monitor(connection_string=connection_string, logger_name=__name__)
tracer = trace.get_tracer(__name__)

# Configure logging
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

def trace_agent_call(agent_name, task_id, operation_name, operation):
    """Trace agent operations"""
    with tracer.start_as_current_span(f'agent.{agent_name}.{operation_name}', kind=SpanKind.CLIENT) as span:
        span.set_attribute('agent', agent_name)
        span.set_attribute('task_id', task_id)
        span.set_attribute('operation', operation_name)
        
        try:
            result = operation()
            span.set_attribute('status', 'success')
            logger.info('Agent operation completed', extra={
                'agent': agent_name, 'task_id': task_id, 'operation': operation_name
            })
            return result
        except Exception as e:
            span.set_attribute('status', 'error')
            logger.exception('Agent operation failed', extra={
                'agent': agent_name, 'task_id': task_id, 'operation': operation_name
            })
            raise
```

### Application Insights কোয়েরি

**মাল্টি-এজেন্ট ওয়ার্কফ্লো ট্র্যাক করুন:**

```kusto
// Trace complete workflow for a task
traces
| where customDimensions.task_id == "a1b2c3d4-..."
| project timestamp, message, customDimensions.agent, customDimensions.operation
| order by timestamp asc
```

**এজেন্টের কর্মক্ষমতার তুলনা:**

```kusto
// Compare agent execution times
dependencies
| where name contains "agent"
| summarize 
    avg_duration = avg(duration),
    p95_duration = percentile(duration, 95),
    count = count()
  by agent = tostring(customDimensions.agent)
| order by avg_duration desc
```

**ব্যর্থতা বিশ্লেষণ:**

```kusto
// Find which agents fail most
exceptions
| where customDimensions.agent != ""
| summarize 
    failure_count = count(),
    unique_errors = dcount(outerMessage)
  by agent = tostring(customDimensions.agent)
| order by failure_count desc
```

---

## খরচ বিশ্লেষণ

### মাল্টি-এজেন্ট সিস্টেমের খরচ (মাসিক আনুমানিক হিসাব)

শুধু পরিকল্পনার উদাহরণমূলক পরিসংখ্যান, কোনো দরপত্র নয়: নিচের মোট পরিমাণ **$240-565/মাস**. বর্তমান আঞ্চলিক মূল্য, সক্রিয়/নিষ্ক্রিয় রেপ্লিকার ঘণ্টা, ইনপুট/আউটপুট টোকেনের ধরন, স্টোরেজ এবং টেলিমেট্রি যাচাই করুন। সার্ভারলেসে প্রভিশন করা থ্রুপুটের কোনো ন্যূনতম সীমা নেই, তবে অনুরোধ ও স্টোরেজের জন্য বিল করা হয়।

| উপাদান | কনফিগারেশন | খরচ |
|-----------|--------------|------|
| **অর্কেস্ট্রেটর** | ১টি Container App (১ vCPU, ২GB) | $30-50 |
| **৪টি এজেন্ট** | ৪টি Container App (প্রতিটিতে ০.৫ vCPU, ১GB) | $60-120 |
| **Service Bus** | Standard স্তর, ১০M বার্তা | $10-20 |
| **Cosmos DB** | Serverless, ৫GB স্টোরেজ, ১M RU | $25-50 |
| **Blob Storage** | ১০GB স্টোরেজ, ১০০K অপারেশন | $5-10 |
| **Application Insights** | ৫GB ইনজেশন | $10-15 |
| **Microsoft Foundry Models** | gpt-4.1, ১০M টোকেন | $100-300 |
| **মোট** | | **$240-565/মাস** |

### খরচ অপ্টিমাইজ করার কৌশল

1. **সম্ভব হলে সার্ভারলেস ব্যবহার করুন:**
   ```bicep
   // Cosmos DB serverless (no minimum cost)
   properties: {
     databaseAccountOfferType: 'Standard'
     capabilities: [{ name: 'EnableServerless' }]
   }
   ```

2. **নিষ্ক্রিয় থাকলে এজেন্টের স্কেল শূন্যে নামান:**
   ```bicep
   scale: {
     minReplicas: 0  // Requires a Service Bus/KEDA scale rule to wake workers
     maxReplicas: 10
   }
   ```

3. **Service Bus-এর জন্য ব্যাচিং ব্যবহার করুন:**
   ```python
   # Send messages in batches (cheaper)
   sender.send_messages([message1, message2, message3])
   ```

4. **প্রায়ই ব্যবহৃত ফলাফল ক্যাশ করুন:**
   ```python
   # Use Azure Cache for Redis
   if cache.exists(query_hash):
       return cache.get(query_hash)
   ```

---

## সর্বোত্তম অনুশীলন

### ✅ যা করবেন:

1. **আইডেমপোটেন্ট অপারেশন ব্যবহার করুন**
   ```python
   # Pseudocode: implement a durable, atomic per-step deduplication claim.
   def process_task(task_id):
       raise NotImplementedError("Claim (task_id, step) atomically, execute, persist outcome")
   ```

2. **বিস্তৃত লগিং প্রয়োগ করুন**
   ```python
   logger.info(f"Agent: {agent_name}, Task: {task_id}, Action: {action}")
   ```

3. **কোরিলেশন ID ব্যবহার করুন**
   ```python
   # Pass task_id through entire workflow
   message_data = {
       'task_id': task_id,  # Correlation ID
       'timestamp': datetime.utcnow().isoformat()
   }
   ```

4. **বার্তার TTL নির্ধারণ করুন (টাইম-টু-লাইভ)**
   ```bicep
   properties: {
     defaultMessageTimeToLive: 'PT1H'  // 1 hour max
   }
   ```

5. **ডেড-লেটার কিউ পর্যবেক্ষণ করুন**
   ```python
   # Regular monitoring of failed messages
   monitor_dead_letters()
   ```

### ❌ যা করবেন না:

1. **সার্কুলার নির্ভরতা তৈরি করবেন না**
   ```python
   # ❌ BAD: Agent A → Agent B → Agent A (infinite loop)
   # ✅ GOOD: Define clear directed acyclic graph (DAG)
   ```

2. **এজেন্টের থ্রেড আটকে রাখবেন না**
   ```python
   # ❌ BAD: Synchronous wait
   while not task_complete:
       time.sleep(1)
   
   # ✅ GOOD: Use message queue callbacks
   ```

3. **আংশিক ব্যর্থতা উপেক্ষা করবেন না**
   ```python
   # ❌ BAD: Fail entire workflow if one agent fails
   # ✅ GOOD: Return partial results with error indicators
   ```

4. **অসীম পুনঃচেষ্টা ব্যবহার করবেন না**
   ```python
   # ❌ BAD: retry forever
   # ✅ GOOD: max_retries = 3, then dead letter
   ```

---

## সমস্যা সমাধানের নির্দেশিকা

### সমস্যা: কিউতে বার্তা আটকে আছে

**লক্ষণ:**
- কিউতে বার্তার সংখ্যা জমতে থাকে
- এজেন্ট প্রক্রিয়া করছে না
- কাজের অবস্থা "pending"-এ আটকে আছে

**রোগনির্ণয়:**
```bash
# Check queue depth
az servicebus queue show \
  --resource-group "$RG_NAME" \
  --namespace-name mybus \
  --name research-tasks \
  --query "countDetails"

# Check agent logs using Azure CLI
az containerapp logs show --name research-agent --resource-group $RG_NAME --tail 50
```

**সমাধান:**

1. **এজেন্টের রেপ্লিকা বাড়ান:**
   ```bash
   az containerapp update \
     --resource-group "$RG_NAME" \
     --name research-agent \
     --min-replicas 3 \
     --max-replicas 10
   ```

2. **ডেড-লেটার কিউ পরীক্ষা করুন:**
   ```bash
   az servicebus queue show \
     --resource-group "$RG_NAME" \
     --namespace-name mybus \
     --name research-tasks \
     --query "countDetails.deadLetterMessageCount"
   ```

---

### সমস্যা: কাজের টাইমআউট/কখনো সম্পন্ন হয় না

**লক্ষণ:**
- কাজের অবস্থা থেকে যায় "in_progress"
- কিছু এজেন্ট কাজ সম্পন্ন করে, অন্যরা করে না
- কোনো ত্রুটির বার্তা নেই

**রোগনির্ণয়:**
```bash
# Check task state
curl $ORCHESTRATOR_URL/task/$TASK_ID

# Check Application Insights
# Run query: traces | where customDimensions.task_id == "..."
```

**সমাধান:**

1. **অ্যাগ্রিগেটরে টাইমআউট প্রয়োগ করুন (অনুশীলনী ১)**

2. **Azure Monitor ব্যবহার করে এজেন্টের ব্যর্থতা পরীক্ষা করুন:**
   ```bash
   # View logs via azd monitor
   azd monitor --logs
   
   # Or use Azure CLI to check specific container app logs
   az containerapp logs show --name <agent-name> --resource-group $RG_NAME --follow | grep "ERROR\|FAIL"
   ```

3. **সব এজেন্ট চলছে কি না যাচাই করুন:**
   ```bash
   az containerapp list \
     --resource-group rg-agents \
     --query "[].{name:name, status:properties.runningStatus}"
   ```

---

## আরও জানুন

### অফিশিয়াল ডকুমেন্টেশন
- [Azure Service Bus](https://learn.microsoft.com/azure/service-bus-messaging/service-bus-messaging-overview)
- [Cosmos DB](https://learn.microsoft.com/azure/cosmos-db/introduction)
- [Container Apps DAPR](https://learn.microsoft.com/azure/container-apps/dapr-overview)
- [AI এজেন্ট অর্কেস্ট্রেশনের প্যাটার্ন](https://learn.microsoft.com/azure/architecture/ai-ml/guide/ai-agent-design-patterns)

### এই কোর্সে পরবর্তী ধাপ
- ← আগেরটি: [ক্যাপাসিটি পরিকল্পনা](capacity-planning.md)
- → পরবর্তীটি: [SKU নির্বাচন](sku-selection.md)
- 🏠 [কোর্সের হোম](../../README.md)

### সম্পর্কিত উদাহরণ
- [মাইক্রোসার্ভিসেসের উদাহরণ](../../../../examples/microservices) - সার্ভিস যোগাযোগের প্যাটার্ন
- [Microsoft Foundry Models-এর উদাহরণ](../../../../examples/azure-openai-chat) - AI ইন্টিগ্রেশন

---

## সারাংশ

**আপনি শিখেছেন:**
- ✅ সমন্বয়ের পাঁচটি প্যাটার্ন (সিকোয়েন্সিয়াল, প্যারালাল, হায়ারার্কিক্যাল, ইভেন্ট-চালিত, কনসেনসাস)
- ✅ Azure-এ মাল্টি-এজেন্ট আর্কিটেকচার (Service Bus, Cosmos DB, Container Apps)
- ✅ বিতরণকৃত এজেন্টজুড়ে স্টেট ব্যবস্থাপনা
- ✅ টাইমআউট সামলানো, পুনঃচেষ্টা এবং সার্কিট ব্রেকার
- ✅ বিতরণকৃত সিস্টেম পর্যবেক্ষণ ও ডিবাগিং
- ✅ খরচ অপ্টিমাইজ করার কৌশল

**মূল শিক্ষা:**
1. **সঠিক প্যাটার্নটি বেছে নিন** - ক্রমানুসারী ওয়ার্কফ্লোর জন্য সিকোয়েন্সিয়াল, গতির জন্য প্যারালাল, নমনীয়তার জন্য ইভেন্ট-চালিত
2. **স্টেট সতর্কতার সঙ্গে পরিচালনা করুন** - শেয়ার করা স্টেটের জন্য Cosmos DB বা অনুরূপ কিছু ব্যবহার করুন
3. **ব্যর্থতা সুন্দরভাবে সামলান** - টাইমআউট, পুনঃচেষ্টা, সার্কিট ব্রেকার, ডেড-লেটার কিউ
4. **সবকিছু পর্যবেক্ষণ করুন** - ডিবাগিংয়ের জন্য বিতরণকৃত ট্রেসিং অপরিহার্য
5. **খরচ অপ্টিমাইজ করুন** - স্কেল শূন্যে নামান, সার্ভারলেস ব্যবহার করুন, ক্যাশিং প্রয়োগ করুন

**পরবর্তী ধাপ:**
1. ব্যবহারিক অনুশীলনগুলো সম্পন্ন করুন
2. আপনার ব্যবহারের ক্ষেত্রের জন্য একটি মাল্টি-এজেন্ট সিস্টেম তৈরি করুন
3. অধ্যয়ন করুন [SKU নির্বাচন](sku-selection.md) কর্মক্ষমতা ও খরচ অপ্টিমাইজ করতে

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->