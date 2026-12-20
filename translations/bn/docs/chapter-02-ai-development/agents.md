# Azure Developer CLI দিয়ে AI এজেন্ট

**অধ্যায় নেভিগেশন:**
- **📚 কোর্সের মূল পৃষ্ঠা**: [নতুনদের জন্য AZD](../../README.md)
- **📖 বর্তমান অধ্যায়**: অধ্যায় ২ - AI-প্রথম উন্নয়ন
- **⬅️ আগের**: [Microsoft Foundry ইন্টিগ্রেশন](microsoft-foundry-integration.md)
- **➡️ পরবর্তী**: [AI মডেল স্থাপন](ai-model-deployment.md)
- **🚀 উন্নত**: [মাল্টি-এজেন্ট সমাধান](../../examples/retail-scenario.md)

---

## ভূমিকা

AI এজেন্ট হলো স্বয়ংক্রিয় প্রোগ্রাম, যা তাদের পরিবেশ উপলব্ধি করতে, সিদ্ধান্ত নিতে এবং নির্দিষ্ট লক্ষ্য অর্জনের জন্য পদক্ষেপ নিতে পারে। প্রম্পটে সাড়া দেওয়া সাধারণ চ্যাটবটের বিপরীতে, এজেন্টরা পারে:

- **টুল ব্যবহার করতে** - API কল করতে, ডেটাবেসে অনুসন্ধান করতে, কোড চালাতে
- **পরিকল্পনা করতে ও যুক্তি প্রয়োগ করতে** - জটিল কাজকে ধাপে ভাগ করতে
- **প্রসঙ্গ থেকে শিখতে** - স্মৃতি ধরে রাখতে এবং আচরণ মানিয়ে নিতে
- **সহযোগিতা করতে** - অন্য এজেন্টদের সঙ্গে কাজ করতে (মাল্টি-এজেন্ট সিস্টেম)

এই নির্দেশিকায় দেখানো হয়েছে কীভাবে Azure Developer CLI ব্যবহার করে Azure-এ AI এজেন্ট স্থাপন করবেন (azd).

কথোপকথনের প্রসঙ্গ ব্যবহার করা মডেল প্রশিক্ষণ নয়: স্থায়ী স্মৃতি, অ্যাক্সেস নিয়ন্ত্রণ এবং তথ্য সংরক্ষণের ব্যবস্থা অবশ্যই/অ্যাপ্লিকেশন দ্বারা কনফিগার করতে হবে।

> **Foundry GA আপডেট (2026-11-09):** সাধারণভাবে উপলভ্য `microsoft.foundry` 1.0 বান্ডলটি `azd >= 1.37.0`ইনস্টল করুন। মূল্যায়ন আলাদাভাবে ইনস্টল করা হয়; ঐচ্ছিক প্রিভিউ বৈশিষ্ট্য এবং নিচের ক্লাসিক SDK অংশকে বান্ডল ঘোষণার মাধ্যমে GA-তে উন্নীত করা হয়নি। এই নির্দেশনা ভিত্তি করে তৈরি [GA ঘোষণা](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/) এবং ডকুমেন্টেশনের ওপর, সরাসরি Azure স্থাপনার ওপর নয়।

## শেখার লক্ষ্য

এই নির্দেশিকা সম্পন্ন করলে আপনি:
- AI এজেন্ট কী এবং চ্যাটবট থেকে কীভাবে আলাদা তা বুঝবেন
- AZD ব্যবহার করে আগে থেকে তৈরি AI এজেন্ট টেমপ্লেট স্থাপন করবেন
- কাস্টম এজেন্টের জন্য Foundry Agents কনফিগার করবেন
- মৌলিক এজেন্ট প্যাটার্ন বাস্তবায়ন করবেন (টুল ব্যবহার, RAG, মাল্টি-এজেন্ট)
- স্থাপিত এজেন্ট পর্যবেক্ষণ ও ডিবাগ করবেন

## শেখার ফলাফল

সম্পন্ন করার পর, আপনি পারবেন:
- একটি কমান্ডে Azure-এ AI এজেন্ট অ্যাপ্লিকেশন স্থাপন করতে
- এজেন্টের টুল ও সক্ষমতা কনফিগার করতে
- রিট্রিভাল-অগমেন্টেড জেনারেশন বাস্তবায়ন করতে (RAG) এজেন্টের সঙ্গে
- জটিল কর্মপ্রবাহের জন্য মাল্টি-এজেন্ট আর্কিটেকচার ডিজাইন করতে
- সাধারণ এজেন্ট স্থাপন-সংক্রান্ত সমস্যা সমাধান করতে

---

## 🤖 এজেন্টকে চ্যাটবট থেকে কী আলাদা করে?

| বৈশিষ্ট্য | চ্যাটবট | AI এজেন্ট |
|---------|---------|----------|
| **আচরণ** | প্রম্পটে সাড়া দেয় | স্বয়ংক্রিয়ভাবে পদক্ষেপ নেয় |
| **টুল** | রিট্রিভাল বা টুল ব্যবহার করতে পারে | সাধারণত লক্ষ্যনির্দেশিত চক্রে টুল ব্যবহার করে |
| **স্মৃতি** | অ্যাপ্লিকেশন-নির্ভর | স্পষ্টভাবে বাস্তবায়িত হলেই কেবল স্থায়ী স্মৃতি থাকে |
| **পরিকল্পনা** | একটি উত্তর | একাধিক ধাপে যুক্তি প্রয়োগ |
| **সহযোগিতা** | একক সত্তা | অন্য এজেন্টদের সঙ্গে কাজ করতে পারে |

### সহজ উপমা

- **চ্যাটবট** = তথ্য ডেস্কে প্রশ্নের উত্তর দেওয়া সহায়ক ব্যক্তির মতো
- **AI এজেন্ট** = এমন ব্যক্তিগত সহকারী, যে আপনার জন্য ফোন করতে, অ্যাপয়েন্টমেন্ট বুক করতে এবং কাজ সম্পন্ন করতে পারে

---

## 🚀 দ্রুত শুরু: আপনার প্রথম এজেন্ট স্থাপন করুন

একটি বিকল্প বেছে নিন **নতুন, খালি কর্মরত ডিরেক্টরিতে**. শেষের `.` সেখানে ইনিশিয়ালাইজ করে; স্পষ্ট গন্তব্য না দিলে, বর্তমান AZD টেমপ্লেটের নামে একটি সাবডিরেক্টরি তৈরি করতে পারে এবং আপনার শেলের ডিরেক্টরি পরিবর্তন করে না। আলাদা টেমপ্লেটের/পরিবেশ আলাদা ডিরেক্টরিতে রাখুন।

নিচে দেওয়া সময়ের/খরচের পরিসরগুলো কেবল উদাহরণ, যাচাইকৃত মূল্য-উদ্ধৃতি নয়। স্থাপনের আগে প্রতিটি নমুনার বর্তমান পূর্বশর্ত, মূল্য, মডেল কোটা এবং ঐচ্ছিক পরিষেবা যাচাই করুন।

### বিকল্প ১: Foundry Agents টেমপ্লেট (প্রস্তাবিত)

```bash
# Initialize the AI agents template
azd init --template get-started-with-ai-agents .

# Deploy to Azure
azd up
```

**কী স্থাপন করা হবে:** নমুনাটির বর্তমান অবকাঠামো এবং নির্বাচিত বিকল্পের ওপর মডেল, টুল, হোস্টিং ও পর্যবেক্ষণ সংস্থান নির্ভর করে। ব্যবস্থা তৈরি করার আগে এর README এবং `infra/` দেখে নিন; ধরে নেবেন না যে প্রতিটি এজেন্ট টেমপ্লেটে Search বা ওয়েব ইন্টারফেস থাকে।

**সময়:** ~১৫-২০ মিনিট
**খরচ:** ~$100-150/মাস (উন্নয়ন)

### বিকল্প ২: Prompty দিয়ে সৃজনশীল লেখার এজেন্ট

```bash
# Initialize the Prompty-based agent template
azd init --template https://github.com/Azure-Samples/contoso-creative-writer .

# Deploy to Azure
azd up
```

**কী স্থাপন করা হবে:** একটি FastAPI/Prompty-ভিত্তিক মাল্টি-এজেন্ট লেখার নমুনা, যা Azure OpenAI, Bing Grounding এবং Azure AI Search ব্যবহার করে। আগের `agent-openai-python-prompty` রিপোজিটরিটি এখানে রিডাইরেক্ট করে; এটি ন্যূনতম Azure Functions আবহাওয়া-এজেন্ট টেমপ্লেট নয়। হোস্টিং, মডেল কোটা এবং Bing Grounding-এর পূর্বশর্ত জানতে এর বর্তমান README অনুসরণ করুন।

**সময়:** ~১০-১৫ মিনিট
**খরচ:** ~$50-100/মাস (উন্নয়ন)

### বিকল্প ৩: RAG চ্যাট এজেন্ট

```bash
# Initialize RAG chat template
azd init --template azure-search-openai-demo .

# Deploy to Azure
azd up
```

**কী স্থাপন করা হবে:**
- ✅ Microsoft Foundry Models
- ✅ নমুনা ডেটাসহ Azure AI Search
- ✅ ডকুমেন্ট প্রক্রিয়াকরণ পাইপলাইন
- ✅ উদ্ধৃতিসহ চ্যাট ইন্টারফেস

**সময়:** ~১৫-২৫ মিনিট
**খরচ:** ~$80-150/মাস (উন্নয়ন)

### বিকল্প ৪: GA Foundry বান্ডল দিয়ে হোস্ট করা এজেন্ট

মৌলিক Python Agent Framework Responses API নমুনার জন্য [সম্পূর্ণ হোস্টেড-এজেন্ট নির্দেশিকা](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) ব্যবহার করুন। কোড-স্থাপন পদ্ধতির জন্য Python 3.13+, বর্তমান uv, Foundry অনুমতি এবং আঞ্চলিক মডেল কোটা প্রয়োজন। Azure CLI ক্রেডেনশিয়াল ব্যবহার করার সময় স্থানীয় SDK কলগুলোর জন্য আলাদাভাবে প্রমাণীকরণ করুন।

```bash
azd auth login
azd ext install microsoft.foundry
```

খালি ডিরেক্টরিতে নমুনাটি ইনিশিয়ালাইজ করুন:

```text
azd ai agent init --template https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml --deploy-mode code --src .
```

একটি নতুন বা বিদ্যমান প্রকল্প বেছে নিন, পর্যালোচনা করুন `azure.yaml`, এবং চালান `azd provision`। Agent Inspector খুলতে ব্যবহার করুন `azd ai agent run` এবং একই ডিরেক্টরির অন্য টার্মিনাল থেকে চালান `azd ai agent invoke --local "Explain how this agent is hosted."`। স্থানীয়ভাবে যাচাই করার পর `azd deploy` এবং `azd ai agent invoke "Explain how this agent is hosted."` ব্যবহার করে স্থাপন করা প্রতিক্রিয়ার সঙ্গে তুলনা করুন। Foundry আপলোড করা সোর্স দূরবর্তীভাবে তৈরি করে; স্থানীয় কনটেইনার বিল্ডের প্রয়োজন নেই।

**কখন ব্যবহার করবেন `azd ai agent init` বনাম `azd init --template`:**

| পদ্ধতি | যার জন্য সবচেয়ে উপযোগী | কীভাবে কাজ করে |
|----------|----------|------|
| `azd init --template` | চালু নমুনা অ্যাপ থেকে শুরু করা | কোড ও অবকাঠামোসহ সম্পূর্ণ টেমপ্লেট রিপো ক্লোন করে |
| `azd ai agent init --template` | বর্তমান Foundry এজেন্ট প্রকল্প গ্রহণ করা | একটি `azure.yaml` প্রকল্পের ডকুমেন্ট ও তার সংজ্ঞা ব্যবহার করে |

> **পরামর্শ:** বিকল্প ১-৩ সম্পূর্ণ অ্যাপ্লিকেশন টেমপ্লেট দিয়ে শুরু হয়; বিকল্প ৪ GA হোস্টেড-এজেন্ট কর্মপ্রবাহ শেখায়। কোনো ইনিশিয়ালাইজেশন কমান্ডই স্বয়ংক্রিয়ভাবে পুরোনো এজেন্ট ম্যানিফেস্ট মাইগ্রেট করে না। বিদ্যমান প্রকল্পে সরাসরি এজেন্ট সংজ্ঞা যোগ করতে দেখুন [ইনিশিয়ালাইজেশন ও মাইগ্রেশন নির্দেশিকা](../chapter-08-production/production-ai-practices.md#initializing-agent-projects-with-azd-ai-agent-init).

ইনস্টল করুন `azure.ai.evaluations` আলাদাভাবে, পরীক্ষার ডেটা তৈরি ও পর্যালোচনা করতে/রুব্রিক, একটি মূল্যায়ন কনফিগার এবং তা চালাতে `azd ai eval`। অপ্টিমাইজেশন সামঞ্জস্যপূর্ণ মূল্যায়ন পুনর্ব্যবহার করতে পারে; কোনো প্রার্থী স্পষ্টভাবে স্থাপন করার আগে তা পর্যালোচনা করুন। অনুসরণ করুন [মূল্যায়ন কর্মপ্রবাহ](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) এবং [অপ্টিমাইজেশন মাইগ্রেশন](../chapter-08-production/production-ai-practices.md#optimization-configuration-migration) পুরোনো উদাহরণ পুনর্ব্যবহারের আগে। পরিষ্কার করার সময়, পুনর্ব্যবহৃত Foundry প্রকল্পের সংস্থানগুলো `azd down`এর পরও থেকে যায়; নতুন তৈরি প্রকল্পের রিসোর্স গ্রুপ মুছে ফেলা হয়। দেখুন [নির্দেশিকার পরিষ্কার-পরিচ্ছন্নতা সংক্রান্ত অংশ](microsoft-foundry-integration.md#7-clean-up-deliberately).

---

## 🏗️ এজেন্ট আর্কিটেকচার প্যাটার্ন

### প্যাটার্ন ১: টুলসহ একক এজেন্ট

সবচেয়ে সহজ এজেন্ট প্যাটার্ন—একটি এজেন্ট, যা একাধিক টুল ব্যবহার করতে পারে।

```mermaid
graph TD
    UI[User Interface] --> Agent[AI Agent<br/>gpt-4.1]
    Agent --> Search[Search Tool]
    Agent --> Database[Database Tool]
    Agent --> API[API Tool]
```

**যার জন্য উপযোগী:**
- গ্রাহক সহায়তা বট
- গবেষণা সহকারী
- ডেটা বিশ্লেষণ এজেন্ট

**সম্পর্কিত অ্যাপ্লিকেশন নমুনা:** `azure-search-openai-demo` RAG প্রদর্শন করে, সাধারণ যেকোনো-টুল এজেন্ট লুপ নয়।

### প্যাটার্ন ২: RAG এজেন্ট (রিট্রিভাল-অগমেন্টেড জেনারেশন)

এমন এজেন্ট, যা উত্তর তৈরি করার আগে প্রাসঙ্গিক ডকুমেন্ট পুনরুদ্ধার করে।

```mermaid
graph TD
    Query[User Query] --> RAG[RAG Agent]
    RAG --> Vector[Vector Search]
    RAG --> LLM[LLM<br/>gpt-4.1]
    Vector -- Documents --> LLM
    LLM --> Response[Response with Citations]
```

**যার জন্য উপযোগী:**
- এন্টারপ্রাইজ জ্ঞানভান্ডার
- ডকুমেন্ট প্রশ্নোত্তর সিস্টেম
- কমপ্লায়েন্স ও আইনি গবেষণা

**AZD টেমপ্লেট:** `azure-search-openai-demo`

### প্যাটার্ন ৩: মাল্টি-এজেন্ট সিস্টেম

একাধিক বিশেষায়িত এজেন্ট জটিল কাজে একসঙ্গে কাজ করে।

```mermaid
graph TD
    Orchestrator[Orchestrator Agent] --> Research[Research Agent<br/>gpt-4.1]
    Orchestrator --> Writer[Writer Agent<br/>gpt-4.1-mini]
    Orchestrator --> Reviewer[Reviewer Agent<br/>gpt-4.1]
```

**যার জন্য উপযোগী:**
- জটিল কনটেন্ট তৈরি
- বহু-ধাপের কর্মপ্রবাহ
- বিভিন্ন দক্ষতার প্রয়োজন হয় এমন কাজ

**আরও জানুন:** [মাল্টি-এজেন্ট সমন্বয়ের প্যাটার্ন](../chapter-06-pre-deployment/coordination-patterns.md)

---

## ⚙️ এজেন্ট টুল কনফিগার করা

টুল ব্যবহার করতে পারলে এজেন্ট আরও শক্তিশালী হয়। সাধারণ টুলগুলো কীভাবে কনফিগার করবেন তা এখানে দেওয়া হলো:

### Foundry Agents-এ টুল কনফিগারেশন

এই **ক্লাসিক Agent Service SDK অংশটি** লক্ষ্য করে `azure-ai-projects==1.0.0` এবং `azure-ai-agents==1.1.0` ব্যবহার করে `azure-identity`। এটি নতুন সংস্করণযুক্ত-এজেন্ট/Responses API নয়, যা কিছু বর্তমান Foundry টেমপ্লেট ব্যবহার করে; এটি `azure.ai.agents` AZD এক্সটেনশনও নয় (যা একটি আলাদা প্যাকেজ)। সেট করুন `PROJECT_ENDPOINT` ক্লাসিক Foundry প্রকল্পের এন্ডপয়েন্টে এবং `MODEL_DEPLOYMENT_NAME` সমর্থিত বিদ্যমান মডেল স্থাপনে; স্থানীয়ভাবে প্রমাণীকরণ করুন `az login` এবং প্রয়োজনীয় প্রকল্পের অনুমতি দিন।

```python
# agent_config.py
import os
from azure.ai.projects import AIProjectClient
from azure.ai.agents.models import FunctionTool
from azure.identity import DefaultAzureCredential

def search_knowledge_base(query: str) -> str:
    """Search the demonstration knowledge base.

    :param query: Search text.
    :return: Matching demonstration information.
    """
    # Local fixture only, not a production search implementation.
    return "Demo policy: returns are accepted within 30 days."

project_client = AIProjectClient(
    endpoint=os.environ["PROJECT_ENDPOINT"],
    credential=DefaultAzureCredential(),
)
search_tool = FunctionTool(functions={search_knowledge_base})
project_client.agents.enable_auto_function_calls(search_tool)
agent = project_client.agents.create_agent(
    model=os.environ["MODEL_DEPLOYMENT_NAME"],
    name="Support Agent",
    instructions="Use search_knowledge_base for policy questions. Label results as demo data.",
    tools=search_tool.definitions,
)
```

ফাংশন স্কিমা নিবন্ধন করলেই সার্ভিসে Python চালানো হয় না। এই SDK-তে, `enable_auto_function_calls` এর সঙ্গে `agents.runs.create_and_process(...)` নিবন্ধিত কলব্যাকগুলো ক্লায়েন্ট প্রক্রিয়ায় চালায়। দেখুন [প্রকাশিত SDK উদাহরণ](https://github.com/Azure/azure-sdk-for-python/blob/azure-ai-agents_1.1.0/sdk/ai/azure-ai-agents/samples/agents_tools/sample_agents_auto_function_call.py)। কাজ শেষ হলে ক্লায়েন্ট বন্ধ করুন এবং প্রদর্শনী এজেন্ট ও/থ্রেড মুছে ফেলুন।

### পরিবেশ কনফিগারেশন

নিচের নামগুলো হলো **উদাহরণস্বরূপ কাস্টম-টেমপ্লেট ইনপুট**, AZD-এর অন্তর্নির্মিত সুইচ নয়। প্রথমে প্রতিটি মানকে সংযুক্ত করুন `infra/main.parameters.json`, অবকাঠামো এবং অ্যাপ্লিকেশন কোডের মাধ্যমে। `azd env set` একা এজেন্টের টুল বা নির্দেশনা পরিবর্তন করে না।

```bash
# Set up agent-specific environment variables
azd env set AZURE_OPENAI_MODEL "gpt-4.1"
azd env set AGENT_INSTRUCTIONS "You are a helpful assistant..."
azd env set ENABLE_CODE_INTERPRETER "true"
azd env set ENABLE_FILE_SEARCH "true"

# Apply wired infrastructure and application changes
azd up
```

---

## 📊 এজেন্ট পর্যবেক্ষণ

### Application Insights ইন্টিগ্রেশন

আপনার নির্বাচিত টেমপ্লেট যদি Application Insights তৈরি করে এবং ইনস্ট্রুমেন্টেশন কনফিগার করে, তাহলে:

```bash
# Open monitoring dashboard
azd monitor --overview

# Open the Application Insights logs view (not a streaming log tail)
azd monitor --logs

# View live metrics
azd monitor --live
```

### যে মূল মেট্রিকগুলো পর্যবেক্ষণ করবেন

| মেট্রিক | বিবরণ | লক্ষ্যমাত্রা |
|--------|-------------|--------|
| প্রতিক্রিয়ার বিলম্ব | প্রতিক্রিয়া তৈরি করতে সময় | < ৫ সেকেন্ড |
| টোকেনের ব্যবহার | প্রতি অনুরোধে টোকেনের সংখ্যা | খরচ পর্যবেক্ষণ করুন |
| টুল কলের সফলতার হার | সফল টুল সম্পাদনের % | > 95% |
| ত্রুটির হার | ব্যর্থ এজেন্ট অনুরোধ | < 1% |
| ব্যবহারকারীর সন্তুষ্টি | প্রতিক্রিয়া স্কোর | > 4.0/5.0 |

### এজেন্টের জন্য কাস্টম লগিং

```python
import os
from azure.monitor.opentelemetry import configure_azure_monitor
from opentelemetry import trace

# Configure Azure Monitor with OpenTelemetry
configure_azure_monitor(
    connection_string=os.environ["APPLICATIONINSIGHTS_CONNECTION_STRING"]
)

tracer = trace.get_tracer(__name__)

def log_agent_interaction(user_query, agent_response, tools_used, latency_ms):
    with tracer.start_as_current_span("agent_interaction") as span:
        span.set_attributes({
            "query_length": len(user_query),  # Do not log raw prompts or personal data
            "response_length": len(agent_response),
            "tools_used": tools_used,
            "latency_ms": latency_ms
        })
```

> **দ্রষ্টব্য:** প্রয়োজনীয় প্যাকেজ ইনস্টল করুন: `pip install azure-monitor-opentelemetry`। এটি OpenTelemetry নির্ভরতা নিয়ে আসে; ইম্পোর্ট নেমস্পেসের কারণে ঐ নামে কোনো প্যাকেজ ইনস্টল করা আবশ্যক নয় `opentelemetry`.

---

## 💰 খরচ বিবেচনা

### প্যাটার্ন অনুযায়ী আনুমানিক মাসিক খরচ

এগুলো পরিকল্পনার জন্য উদাহরণস্বরূপ পরিসর, মূল্য-উদ্ধৃতি বা ব্যয়ের সীমা নয়। অঞ্চল, মডেল টোকেন, Search/কম্পিউট SKU, টুল সেশন, স্টোরেজ এবং ট্র্যাফিকের খরচ এর চেয়ে বেশি হতে পারে। স্থাপনের আগে নমুনার খরচ-সংক্রান্ত নির্দেশনা এবং Azure মূল্য যাচাই করুন `azd up`.

| প্যাটার্ন | ডেভ পরিবেশ | প্রোডাকশন |
|---------|-----------------|------------|
| একক এজেন্ট | $50-100 | $200-500 |
| RAG এজেন্ট | $80-150 | $300-800 |
| মাল্টি-এজেন্ট (২-৩টি এজেন্ট) | $150-300 | $500-1,500 |
| এন্টারপ্রাইজ মাল্টি-এজেন্ট | $300-500 | $1,500-5,000+ |

### খরচ অপ্টিমাইজ করার পরামর্শ

1. **সহজ কাজের জন্য gpt-4.1-mini ব্যবহার করুন** (শুধু তখনই, যদি আপনার টেমপ্লেট এই ইনপুট ব্যবহার করে)
   ```bash
   azd env set AZURE_OPENAI_MODEL "gpt-4.1-mini"
   ```

2. **নিরাপদ, পুনরাবৃত্ত প্রশ্নের জন্য সীমাবদ্ধ ক্যাশিং বাস্তবায়ন করুন.** ক্যাশ কী-তে টেন্যান্ট/ব্যবহারকারীর অনুমোদন, মডেল স্থাপন, নির্দেশনা এবং রিট্রিভালের সংস্করণ অন্তর্ভুক্ত করুন; মেয়াদোত্তীর্ণ হওয়ার সময় নির্ধারণ করুন। শুধু প্রশ্নের ভিত্তিতে প্রক্রিয়া-ব্যাপী ক্যাশে ব্যক্তিগত কথোপকথনের উত্তর ভাগ করবেন না। SDK এজেন্ট অবজেক্টে সাধারণ কোনো `agent.run()` পদ্ধতি নেই।

3. **প্রতি রানের জন্য টোকেনের সীমা নির্ধারণ করুন**
   ```python
   # Set max_completion_tokens when running the agent, not during creation
   run = project_client.agents.runs.create_and_process(
       thread_id=thread.id,
       agent_id=agent.id,
       max_completion_tokens=1000  # Budget across the run; may finish as incomplete
   )
   ```

4. **ব্যবহার না হলে যোগ্য Container Apps শূন্যে নামিয়ে আনুন**
   ```bash
   # Custom-template input: must map to template.scale.minReplicas
   azd env set MIN_REPLICAS "0"
   ```
   অবকাঠামোগত পরিবর্তন প্রয়োগ করুন `azd provision` অথবা `azd up`। শূন্যে স্কেল করার জন্য উপযুক্ত ট্রিগার দরকার; এতে Search, স্টোরেজ বা মডেল/টুলের খরচ বন্ধ হয় না।

---

## 🔧 এজেন্টের সমস্যা সমাধান

### সাধারণ সমস্যা ও সমাধান

<details>
<summary><strong>❌ এজেন্ট টুল কলের জবাব দিচ্ছে না</strong></summary>

```bash
# Inspect the application deployment (not the agent's registered tools)
azd show

# Verify OpenAI deployment
az cognitiveservices account deployment list \
  --name $AZURE_OPENAI_NAME \
  --resource-group $RG_NAME

# Check agent logs
azd monitor --logs
```

**সাধারণ কারণ:**
- টুল ফাংশনের স্বাক্ষরে অমিল
- প্রয়োজনীয় অনুমতি নেই
- API এন্ডপয়েন্টে প্রবেশ করা যাচ্ছে না
</details>

<details>
<summary><strong>❌ এজেন্টের প্রতিক্রিয়ায় বেশি বিলম্ব</strong></summary>

```bash
# Check Application Insights for bottlenecks
azd monitor --live

# Consider using a faster model
azd env set AZURE_OPENAI_MODEL "gpt-4.1-mini"
azd up
```

**অপ্টিমাইজ করার পরামর্শ:**
- স্ট্রিমিং প্রতিক্রিয়া ব্যবহার করুন
- প্রতিক্রিয়া ক্যাশ করুন
- প্রসঙ্গের উইন্ডোর আকার কমান
</details>

<details>
<summary><strong>❌ এজেন্ট ভুল বা কল্পিত তথ্য দিচ্ছে</strong></summary>

```python
# Improve with better system prompts
instructions = """
You are a helpful assistant. IMPORTANT:
- Only answer based on provided context
- If you don't know, say "I don't know"
- Always cite your sources
- Never make up information
"""

# Use these instructions in the agent definition.
# For classic file search, first upload/index documents in a vector store,
# then use FileSearchTool(vector_store_ids=[...]) and pass both its
# .definitions and .resources when creating the agent.
```
নির্দেশনা ও রিট্রিভাল ঝুঁকি কমায়; কোনোটিই তথ্যের সত্যতা নিশ্চিত করে না। পরিচিত উত্তরের সঙ্গে গ্রাউন্ডেড ও সীমার বাইরের প্রশ্নের মূল্যায়ন করুন।
</details>

<details>
<summary><strong>❌ টোকেন সীমা অতিক্রমের ত্রুটি</strong></summary>

```python
# Implement context window management
def truncate_context(messages, max_tokens=8000, model="gpt-4.1"):
    """Approximate content-only budget for objects with .content strings."""
    import tiktoken
    encoding = tiktoken.encoding_for_model(model)
    total_tokens = 0
    truncated = []
    
    for msg in reversed(messages):
        msg_tokens = len(encoding.encode(msg.content))
        if total_tokens + msg_tokens > max_tokens:
            break
        truncated.insert(0, msg)
        total_tokens += msg_tokens
    
    return truncated
```
এই সহায়কটি role/টুল স্কিমা, সিস্টেম নির্দেশনা, ছবির টোকেন এবং প্রোটোকলের অতিরিক্ত অংশ গণনা করে না। এগুলোর জন্য এবং সম্পূর্ণ উত্তরের জন্য জায়গা রাখুন; টুল-কল ও/ফলাফলের জোড়া আলাদা করবেন না বা প্রয়োজনীয় সিস্টেম নির্দেশনা বাদ দেবেন না। ইনস্টল করুন `tiktoken` আলাদাভাবে। এটি সাধারণ প্রসঙ্গ-উইন্ডো যাচাইকারী নয়।
</details>

---

## 🎓 হাতে-কলমে অনুশীলন

### অনুশীলন ১: একটি সাধারণ এজেন্ট স্থাপন করুন (২০ মিনিট)

**লক্ষ্য:** AZD ব্যবহার করে আপনার প্রথম AI এজেন্ট স্থাপন করুন

```bash
# Step 1: Initialize template
azd init --template get-started-with-ai-agents .

# Step 2: Login to Azure
azd auth login
# If you work across tenants, add --tenant-id <tenant-id>

# Step 3: Deploy
azd up

# Step 4: Test the agent
# Expected output after deployment:
#   Deployment Complete!
#   Endpoint: https://<app-name>.<region>.azurecontainerapps.io
# Open the URL shown in the output and try asking a question

# Step 5: View monitoring
azd monitor --overview

# Step 6: Review the listed resources and confirm cleanup
azd down
```

**সফলতার মানদণ্ড:**
- [ ] এজেন্ট প্রশ্নের উত্তর দেয়
- [ ] এর মাধ্যমে মনিটরিং ড্যাশবোর্ডে প্রবেশ করতে পারে `azd monitor`
- [ ] রিসোর্সগুলো সফলভাবে পরিষ্কার করা হয়েছে

### অনুশীলন ২: একটি কাস্টম টুল যোগ করুন (৩০ মিনিট)

**লক্ষ্য:** একটি কাস্টম টুল দিয়ে এজেন্টকে সম্প্রসারিত করুন

**শুরুর অবস্থা:** এখান থেকে ক্লাসিক SDK ক্লায়েন্ট ব্যবহার করুন [টুল কনফিগারেশন](#tool-configuration-in-foundry-agents); ভিন্ন SDK প্রজন্মের কোনো ইচ্ছামতো টেমপ্লেট নয়।

1. এই নির্ধারিত ফিক্সচারটি এখানে যোগ করুন `agent_config.py`:
   ```python
   def get_weather(location: str) -> str:
       """Return demonstration weather, not live conditions.

       :param location: City name.
       :return: A clearly labelled fixture.
       """
       print(f"TOOL_CALLED: {location}")
       return f"Demo weather in {location}: Sunny, 72°F (fixture, not live)"
   ```
২. সার্চ-টুল নিবন্ধন ও তৈরির ব্লকটি এর পরিবর্তে ব্যবহার করুন:
   ```python
   weather_tool = FunctionTool(functions={get_weather})
   project_client.agents.enable_auto_function_calls(weather_tool)
   agent = project_client.agents.create_agent(
       model=os.environ["MODEL_DEPLOYMENT_NAME"],
       name="Weather Agent",
       instructions="Call get_weather for weather questions; explain that it returns demo data.",
       tools=weather_tool.definitions,
   )
   thread = project_client.agents.threads.create()
   try:
       project_client.agents.messages.create(
           thread_id=thread.id, role="user", content="Use get_weather for Seattle."
       )
       run = project_client.agents.runs.create_and_process(
           thread_id=thread.id, agent_id=agent.id
       )
       if run.status != "completed":
           raise RuntimeError(f"Run status: {run.status}; error: {run.last_error}")
       for message in project_client.agents.messages.list(thread_id=thread.id):
           for text in message.text_messages:
               print(text.text.value)
   finally:
       project_client.agents.threads.delete(thread.id)
       project_client.agents.delete_agent(agent.id)
       project_client.close()
   ```
৩. স্থানীয়ভাবে চালান (এটি বিদ্যমান Azure প্রজেক্টকে কল করে এবং এর জন্য মডেল ব্যবহারের চার্জ লাগবে):
   ```bash
   python agent_config.py
   # Expected: TOOL_CALLED: Seattle, then a completed answer labelled demo data.
   ```

**সফলতার মানদণ্ড:**
- [ ] এজেন্ট আবহাওয়া-সম্পর্কিত প্রশ্ন শনাক্ত করে
- [ ] টুলটি সঠিকভাবে কল করা হয়
- [ ] উত্তরে আবহাওয়া সম্পর্কিত তথ্য থাকে

### অনুশীলন ৩: একটি RAG এজেন্ট তৈরি করুন (৪৫ মিনিট)

**লক্ষ্য:** আপনার নথি থেকে প্রশ্নের উত্তর দেয় এমন একটি এজেন্ট তৈরি করুন

```bash
# Step 1: Deploy RAG template
azd init --template azure-search-openai-demo .
azd up

# Step 2: Upload your documents
# For the sample's local ingestion path, place supported files in data/.
# Run from the sample root after following its Python environment setup:
./scripts/prepdocs.sh
# Windows PowerShell equivalent: .\\scripts\\prepdocs.ps1

# Step 3: Test with domain-specific questions
# Open the web app URL from the azd up output
# Ask questions about your uploaded documents
# Responses should include citation references like [doc.pdf]
```

**সফলতার মানদণ্ড:**
- [ ] এজেন্ট আপলোড করা নথি থেকে উত্তর দেয়
- [ ] উত্তরে উদ্ধৃতি থাকে
- [ ] পরিধির বাইরের পরীক্ষামূলক প্রশ্নের উত্তর অসমর্থিত দাবি ছাড়াই দেওয়া হয় (ভবিষ্যতের প্রতিটি প্রশ্নের জন্য এটি কোনো নিশ্চয়তা নয়)

যদি `USE_CLOUD_INGESTION=true`, নমুনার ক্লাউড ইনজেশন/আপলোড ওয়ার্কফ্লো ব্যবহার করুন; স্থানীয় র‍্যাপারটি ইচ্ছাকৃতভাবেই ইনজেশন এড়িয়ে যায়। পরীক্ষা করার পরে চালান `azd down` RAG পরিবেশে এবং মুছে ফেলার জন্য নির্ধারিত রিসোর্সগুলো পর্যালোচনা করুন।

---

## 📚 পরবর্তী ধাপসমূহ

এখন যেহেতু আপনি AI এজেন্ট সম্পর্কে বুঝেছেন, এই উন্নত বিষয়গুলো ঘুরে দেখুন:

| বিষয় | বিবরণ | লিংক |
|-------|-------------|------|
| **মাল্টি-এজেন্ট সিস্টেম** | একাধিক সহযোগী এজেন্ট নিয়ে সিস্টেম তৈরি করুন | [রিটেইল মাল্টি-এজেন্ট উদাহরণ](../../examples/retail-scenario.md) |
| **সমন্বয়ের ধরন** | অর্কেস্ট্রেশন ও যোগাযোগের ধরন শিখুন | [সমন্বয়ের ধরন](../chapter-06-pre-deployment/coordination-patterns.md) |
| **প্রোডাকশনে স্থাপন** | এন্টারপ্রাইজের জন্য প্রস্তুত এজেন্ট স্থাপন | [প্রোডাকশনে AI ব্যবহারের অনুশীলন](../chapter-08-production/production-ai-practices.md) |
| **এজেন্ট মূল্যায়ন** | এজেন্টের কার্যকারিতা পরীক্ষা ও মূল্যায়ন করুন | [AI সমস্যা সমাধান](../chapter-07-troubleshooting/ai-troubleshooting.md) |
| **AI ওয়ার্কশপ ল্যাব** | হাতে-কলমে: আপনার AI সমাধানকে AZD-প্রস্তুত করুন | [AI ওয়ার্কশপ ল্যাব](ai-workshop-lab.md) |

---

## 📖 অতিরিক্ত রিসোর্স

### অফিশিয়াল ডকুমেন্টেশন
- [Microsoft Foundry Agent Service](https://learn.microsoft.com/azure/ai-services/agents/)
- [Microsoft Foundry Agent Service-এর দ্রুত শুরু নির্দেশিকা](https://learn.microsoft.com/azure/ai-services/agents/quickstart)
- [Semantic Kernel Agent Framework](https://learn.microsoft.com/semantic-kernel/)

### এজেন্টের জন্য AZD টেমপ্লেট
- [AI এজেন্ট দিয়ে শুরু করুন](https://github.com/Azure-Samples/get-started-with-ai-agents)
- [Prompty দিয়ে সৃজনশীল লেখার এজেন্ট](https://github.com/Azure-Samples/contoso-creative-writer)
- [Azure Search OpenAI ডেমো](https://github.com/Azure-Samples/azure-search-openai-demo)

### কমিউনিটি রিসোর্স
- [Awesome AZD - এজেন্ট টেমপ্লেট](https://azure.github.io/awesome-azd/?tags=ai-agents)
- [Azure AI Discord](https://discord.gg/microsoft-azure)
- [Microsoft Foundry Discord](https://discord.gg/nTYy5BXMWG)

### আপনার এডিটরের জন্য এজেন্ট স্কিল
- [**Microsoft Azure Agent Skills**](https://skills.sh/microsoft/github-copilot-for-azure) GitHub Copilot, Cursor বা সমর্থিত যেকোনো এজেন্টে Azure ডেভেলপমেন্টের জন্য পুনর্ব্যবহারযোগ্য AI এজেন্ট স্কিল ইনস্টল করুন। এতে রয়েছে এসবের জন্য স্কিল [Azure AI](https://skills.sh/microsoft/github-copilot-for-azure/azure-ai), [Microsoft Foundry](https://skills.sh/microsoft/github-copilot-for-azure/microsoft-foundry), [স্থাপন](https://skills.sh/microsoft/github-copilot-for-azure/azure-deploy)এবং [ডায়াগনস্টিক](https://skills.sh/microsoft/github-copilot-for-azure/azure-diagnostics):
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

**নেভিগেশন**
- **আগের পাঠ**: [Microsoft Foundry ইন্টিগ্রেশন](microsoft-foundry-integration.md)
- **পরের পাঠ**: [AI মডেল স্থাপন](ai-model-deployment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->