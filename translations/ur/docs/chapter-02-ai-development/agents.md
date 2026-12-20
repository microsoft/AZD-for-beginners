# Azure Developer CLI کے ساتھ AI ایجنٹس

**باب کی رہنمائی:**
- **📚 کورس کا صفحہ**: [ابتدائی افراد کے لیے AZD](../../README.md)
- **📖 موجودہ باب**: باب 2 - AI-مرکوز ترقی
- **⬅️ پچھلا**: [Microsoft Foundry انٹیگریشن](microsoft-foundry-integration.md)
- **➡️ اگلا**: [AI ماڈل کی تعیناتی](ai-model-deployment.md)
- **🚀 اعلیٰ**: [ملٹی ایجنٹ حل](../../examples/retail-scenario.md)

---

## تعارف

AI ایجنٹس خودمختار پروگرام ہوتے ہیں جو اپنے ماحول کو محسوس کر سکتے ہیں، فیصلے کر سکتے ہیں، اور مخصوص اہداف حاصل کرنے کے لیے اقدامات کر سکتے ہیں۔ سادہ چیٹ بوٹس کے برعکس جو اشاروں کے جواب دیتے ہیں، ایجنٹس یہ کر سکتے ہیں:

- **ٹولز استعمال کریں** - APIs کال کریں، ڈیٹا بیس تلاش کریں، کوڈ چلائیں
- **منصوبہ بندی اور استدلال کریں** - پیچیدہ کاموں کو مراحل میں تقسیم کریں
- **سیاق و سباق سے سیکھیں** - یادداشت برقرار رکھیں اور رویے کو ڈھالیں
- **تعاون کریں** - دوسرے ایجنٹس کے ساتھ کام کریں (ملٹی ایجنٹ نظام)

یہ رہنما دکھاتا ہے کہ Azure Developer CLI استعمال کرکے Azure پر AI ایجنٹس کیسے تعینات کیے جائیں (azd).

گفتگو کا سیاق و سباق استعمال کرنا ماڈل کی تربیت نہیں ہے: مستقل یادداشت، رسائی کا کنٹرول، اور ڈیٹا برقرار رکھنے کے دورانیے کو لازماً/ایپلیکیشن کے ذریعے ترتیب دینا ہوگا۔

> **Foundry GA اپ ڈیٹ (2026-11-09):** عام دستیابی کے لیے جاری کردہ `microsoft.foundry` 1.0 بنڈل، جس میں `azd >= 1.37.0`شامل ہے، انسٹال کریں۔ ایویلیوایشن الگ سے انسٹال کیے جاتے ہیں؛ اختیاری پیش نظارہ خصوصیات اور ذیل میں موجود کلاسک SDK کا اقتباس بنڈل کے اعلان کے ذریعے GA میں شامل نہیں کیے گئے۔ یہ رہنمائی [GA کے اعلان](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/) اور دستاویزات پر مبنی ہے، براہِ راست Azure تعیناتی پر نہیں۔

## سیکھنے کے اہداف

یہ رہنما مکمل کرنے کے بعد، آپ:
- سمجھیں گے کہ AI ایجنٹس کیا ہیں اور وہ چیٹ بوٹس سے کس طرح مختلف ہیں
- AZD کے ذریعے پہلے سے تیار AI ایجنٹ ٹیمپلیٹس تعینات کریں گے
- حسبِ ضرورت ایجنٹس کے لیے Foundry Agents ترتیب دیں گے
- ایجنٹ کے بنیادی نمونے نافذ کریں گے (ٹولز کا استعمال، RAG، ملٹی ایجنٹ)
- تعینات شدہ ایجنٹس کی نگرانی اور ڈیبگ کریں گے

## سیکھنے کے نتائج

مکمل کرنے کے بعد، آپ اس قابل ہوں گے:
- ایک ہی کمانڈ سے Azure پر AI ایجنٹ ایپلیکیشنز تعینات کرنا
- ایجنٹ ٹولز اور صلاحیتیں ترتیب دینا
- بازیافت سے تقویت یافتہ تخلیق نافذ کرنا (RAG) ایجنٹس کے ساتھ
- پیچیدہ ورک فلو کے لیے ملٹی ایجنٹ آرکیٹیکچرز ڈیزائن کرنا
- ایجنٹ کی تعیناتی کے عام مسائل حل کرنا

---

## 🤖 ایجنٹ چیٹ بوٹ سے کس طرح مختلف ہے؟

| خصوصیت | چیٹ بوٹ | AI ایجنٹ |
|---------|---------|----------|
| **رویہ** | اشاروں کے جواب دیتا ہے | خودمختار اقدامات کرتا ہے |
| **ٹولز** | بازیافت یا ٹولز استعمال کر سکتا ہے | عموماً مقصد پر مبنی چکر میں ٹولز استعمال کرتا ہے |
| **یادداشت** | ایپلیکیشن پر منحصر | مستقل یادداشت صرف اسی صورت میں جب واضح طور پر نافذ کی گئی ہو |
| **منصوبہ بندی** | ایک جواب | کثیر مرحلہ استدلال |
| **تعاون** | واحد ہستی | دوسرے ایجنٹس کے ساتھ کام کر سکتا ہے |

### سادہ مثال

- **چیٹ بوٹ** = معلوماتی کاؤنٹر پر سوالات کے جواب دینے والا مددگار شخص
- **AI ایجنٹ** = ایک ذاتی معاون جو آپ کے لیے فون کر سکتا ہے، ملاقاتیں طے کر سکتا ہے، اور کام مکمل کر سکتا ہے

---

## 🚀 فوری آغاز: اپنا پہلا ایجنٹ تعینات کریں

ایک اختیار منتخب کریں **نئی خالی ورکنگ ڈائریکٹری**. آخر میں آنے والا `.` وہیں اسے شروع کرتا ہے؛ واضح منزل نہ دینے پر، موجودہ AZD ٹیمپلیٹ کے نام والی ذیلی ڈائریکٹری بنا سکتا ہے اور آپ کے شیل کی ڈائریکٹری تبدیل نہیں کرتا۔ الگ الگ ٹیمپلیٹس کے/ماحول الگ ڈائریکٹریز میں رکھیں۔

ذیل کے وقت اور/لاگت کی حدود محض مثالی ہیں، تصدیق شدہ تخمینے نہیں۔ تعیناتی سے پہلے ہر نمونے کی موجودہ پیشگی ضروریات، قیمت، ماڈل کوٹا، اور اختیاری خدمات دیکھیں۔

### اختیار 1: Foundry Agents ٹیمپلیٹ (تجویز کردہ)

```bash
# Initialize the AI agents template
azd init --template get-started-with-ai-agents .

# Deploy to Azure
azd up
```

**کیا تعینات ہوتا ہے:** نمونے کا موجودہ انفراسٹرکچر اور منتخب اختیارات ماڈل، ٹولز، ہوسٹنگ، اور نگرانی کے وسائل کا تعین کرتے ہیں۔ وسائل فراہم کرنے سے پہلے اس کی README اور `infra/` دیکھیں؛ یہ فرض نہ کریں کہ ہر ایجنٹ ٹیمپلیٹ میں Search یا ویب انٹرفیس شامل ہوتا ہے۔

**وقت:** ~15-20 منٹ
**لاگت:** ~$100-150/مہینہ (ترقی)

### اختیار 2: Prompty کے ساتھ تخلیقی تحریر کے ایجنٹس

```bash
# Initialize the Prompty-based agent template
azd init --template https://github.com/Azure-Samples/contoso-creative-writer .

# Deploy to Azure
azd up
```

**کیا تعینات ہوتا ہے:** ایک FastAPI/Prompty پر مبنی ملٹی ایجنٹ تحریری نمونہ، جو Azure OpenAI، Bing Grounding، اور Azure AI Search استعمال کرتا ہے۔ سابقہ `agent-openai-python-prompty` ریپوزٹری اب یہاں بھیجتی ہے؛ یہ کم سے کم Azure Functions موسمی ایجنٹ ٹیمپلیٹ نہیں ہے۔ ہوسٹنگ، ماڈل کوٹے، اور Bing Grounding کی پیشگی ضروریات کے لیے اس کی موجودہ README پر عمل کریں۔

**وقت:** ~10-15 منٹ
**لاگت:** ~$50-100/مہینہ (ترقی)

### اختیار 3: RAG چیٹ ایجنٹ

```bash
# Initialize RAG chat template
azd init --template azure-search-openai-demo .

# Deploy to Azure
azd up
```

**کیا تعینات ہوتا ہے:**
- ✅ Microsoft Foundry Models
- ✅ نمونے کے ڈیٹا کے ساتھ Azure AI Search
- ✅ دستاویزات کی پروسیسنگ پائپ لائن
- ✅ حوالہ جات کے ساتھ چیٹ انٹرفیس

**وقت:** ~15-25 منٹ
**لاگت:** ~$80-150/مہینہ (ترقی)

### اختیار 4: GA Foundry بنڈل کے ساتھ ہوسٹ کردہ ایجنٹ

استعمال کریں [مکمل ہوسٹ کردہ ایجنٹ کی مرحلہ وار رہنمائی](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) بنیادی Python Agent Framework Responses API نمونے کے لیے۔ اس کوڈ کی تعیناتی کے طریقے کے لیے Python 3.13+، موجودہ uv، Foundry اجازتیں، اور علاقائی ماڈل کوٹا درکار ہیں۔ Azure CLI اسناد استعمال کرتے وقت مقامی SDK کالز کے لیے الگ سے توثیق کریں۔

```bash
azd auth login
azd ext install microsoft.foundry
```

خالی ڈائریکٹری میں، نمونہ شروع کریں:

```text
azd ai agent init --template https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml --deploy-mode code --src .
```

نیا یا موجودہ پروجیکٹ منتخب کریں، `azure.yaml`کا جائزہ لیں، اور چلائیں `azd provision`۔ استعمال کریں `azd ai agent run` Agent Inspector کھولنے کے لیے اور، اسی ڈائریکٹری میں ایک اور ٹرمینل سے، `azd ai agent invoke --local "Explain how this agent is hosted."`۔ مقامی تصدیق کے بعد، استعمال کریں `azd deploy` اور `azd ai agent invoke "Explain how this agent is hosted."` تعینات شدہ جواب کا موازنہ کرنے کے لیے۔ Foundry اپ لوڈ کردہ سورس کو دور سے بناتا ہے؛ مقامی کنٹینر بلڈ کی ضرورت نہیں۔

**کب استعمال کریں `azd ai agent init` بمقابلہ `azd init --template`:**

| طریقہ | بہترین استعمال | یہ کیسے کام کرتا ہے |
|----------|----------|------|
| `azd init --template` | کام کرنے والی نمونہ ایپ سے آغاز | کوڈ + انفراسٹرکچر کے ساتھ مکمل ٹیمپلیٹ ریپو کلون کرتا ہے |
| `azd ai agent init --template` | موجودہ Foundry ایجنٹ پروجیکٹ اپنانا | ایک `azure.yaml` پروجیکٹ دستاویز اور اس کی تعریفیں استعمال کرتا ہے |

> **مشورہ:** اختیارات 1-3 مکمل ایپلیکیشن ٹیمپلیٹس سے شروع ہوتے ہیں؛ اختیار 4 GA ہوسٹ کردہ ایجنٹ ورک فلو سکھاتا ہے۔ دونوں میں سے کوئی بھی ابتدائی کمانڈ خودکار طور پر پرانے ایجنٹ مینی فیسٹس کو منتقل نہیں کرتی۔ موجودہ پروجیکٹ میں براہِ راست ایجنٹ کی تعریف شامل کرنے کے لیے دیکھیں [ابتدائی اور منتقلی سے متعلق رہنمائی](../chapter-08-production/production-ai-practices.md#initializing-agent-projects-with-azd-ai-agent-init).

انسٹال کریں `azure.ai.evaluations` ٹیسٹ ڈیٹا بنانے اور اس کا جائزہ لینے کے لیے الگ سے/روبرکس بنائیں، ایویلیوایشن ترتیب دیں، اور اسے چلائیں `azd ai eval`۔ آپٹیمائزیشن میں مطابقت رکھنے والی ایویلیوایشن دوبارہ استعمال کی جا سکتی ہے؛ کسی امیدوار کو واضح طور پر تعینات کرنے سے پہلے اس کا جائزہ لیں۔ پیروی کریں [ایویلیوایشن ورک فلو](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) اور [آپٹیمائزیشن کی منتقلی](../chapter-08-production/production-ai-practices.md#optimization-configuration-migration) پرانے نمونے دوبارہ استعمال کرنے سے پہلے۔ صفائی کے لیے، دوبارہ استعمال کیے گئے Foundry پروجیکٹ کے وسائل `azd down`کے بعد بھی برقرار رہتے ہیں؛ نئے بنائے گئے پروجیکٹ کا ریسورس گروپ حذف کر دیا جاتا ہے۔ دیکھیں [مرحلہ وار رہنمائی میں صفائی کے اقدامات](microsoft-foundry-integration.md#7-clean-up-deliberately).

---

## 🏗️ ایجنٹ آرکیٹیکچر کے نمونے

### نمونہ 1: ٹولز کے ساتھ واحد ایجنٹ

سب سے سادہ ایجنٹ نمونہ - ایک ایجنٹ جو متعدد ٹولز استعمال کر سکتا ہے۔

```mermaid
graph TD
    UI[User Interface] --> Agent[AI Agent<br/>gpt-4.1]
    Agent --> Search[Search Tool]
    Agent --> Database[Database Tool]
    Agent --> API[API Tool]
```

**بہترین استعمال:**
- کسٹمر سپورٹ بوٹس
- تحقیقی معاونین
- ڈیٹا تجزیاتی ایجنٹس

**متعلقہ ایپلیکیشن نمونہ:** `azure-search-openai-demo` RAG کا مظاہرہ کرتا ہے، عام صوابدیدی ٹولز کے ایجنٹ لوپ کا نہیں۔

### نمونہ 2: RAG ایجنٹ (بازیافت سے تقویت یافتہ تخلیق)

ایسا ایجنٹ جو جواب تیار کرنے سے پہلے متعلقہ دستاویزات بازیافت کرتا ہے۔

```mermaid
graph TD
    Query[User Query] --> RAG[RAG Agent]
    RAG --> Vector[Vector Search]
    RAG --> LLM[LLM<br/>gpt-4.1]
    Vector -- Documents --> LLM
    LLM --> Response[Response with Citations]
```

**بہترین استعمال:**
- انٹرپرائز نالج بیسز
- دستاویزات پر سوال و جواب کے نظام
- تعمیل اور قانونی تحقیق

**AZD ٹیمپلیٹ:** `azure-search-openai-demo`

### نمونہ 3: ملٹی ایجنٹ نظام

متعدد خصوصی ایجنٹس پیچیدہ کاموں پر مل کر کام کرتے ہیں۔

```mermaid
graph TD
    Orchestrator[Orchestrator Agent] --> Research[Research Agent<br/>gpt-4.1]
    Orchestrator --> Writer[Writer Agent<br/>gpt-4.1-mini]
    Orchestrator --> Reviewer[Reviewer Agent<br/>gpt-4.1]
```

**بہترین استعمال:**
- پیچیدہ مواد کی تخلیق
- کثیر مرحلہ ورک فلو
- ایسے کام جن کے لیے مختلف مہارت درکار ہو

**مزید جانیں:** [ملٹی ایجنٹ کوآرڈینیشن کے نمونے](../chapter-06-pre-deployment/coordination-patterns.md)

---

## ⚙️ ایجنٹ ٹولز کی ترتیب

ایجنٹس ٹولز استعمال کر سکیں تو زیادہ طاقتور ہو جاتے ہیں۔ عام ٹولز ترتیب دینے کا طریقہ یہ ہے:

### Foundry Agents میں ٹولز کی ترتیب

یہ **کلاسک Agent Service SDK کا اقتباس** استعمال کرتا ہے `azure-ai-projects==1.0.0` اور `azure-ai-agents==1.1.0` کے ساتھ `azure-identity`۔ یہ نئے ورژن والے ایجنٹ/Responses API جیسا نہیں ہے، جسے کچھ موجودہ Foundry ٹیمپلیٹس استعمال کرتے ہیں، اور نہ ہی یہ `azure.ai.agents` AZD ایکسٹینشن ہے (ایک مختلف پیکیج)۔ ان API نسلوں کو آپس میں نہ ملائیں۔ ترتیب دیں `PROJECT_ENDPOINT` کلاسک Foundry پروجیکٹ اینڈپوائنٹ پر اور `MODEL_DEPLOYMENT_NAME` موجودہ معاون ماڈل تعیناتی پر؛ مقامی طور پر توثیق کریں `az login` اور مطلوبہ پروجیکٹ اجازتیں دیں۔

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

فنکشن اسکیمہ رجسٹر کرنے سے سروس پر Python نہیں چلتا۔ اس SDK میں، `enable_auto_function_calls` کے ساتھ `agents.runs.create_and_process(...)` رجسٹرڈ کال بیکس آپ کے کلائنٹ کے عمل میں چلاتا ہے۔ دیکھیں [جاری کردہ SDK مثال](https://github.com/Azure/azure-sdk-for-python/blob/azure-ai-agents_1.1.0/sdk/ai/azure-ai-agents/samples/agents_tools/sample_agents_auto_function_call.py)۔ کام مکمل ہونے پر کلائنٹ بند کریں اور مظاہرے کے ایجنٹس/اور تھریڈز حذف کریں۔

### ماحولیاتی ترتیب

درج ذیل نام **مثالی حسبِ ضرورت ٹیمپلیٹ اِن پٹس**, ہیں، AZD کے بلٹ اِن سوئچز نہیں۔ پہلے ہر قدر کو اس کے ذریعے مربوط کریں `infra/main.parameters.json`، انفراسٹرکچر، اور ایپلیکیشن کوڈ میں۔ `azd env set` اکیلا ایجنٹ کے ٹولز یا ہدایات تبدیل نہیں کرتا۔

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

## 📊 ایجنٹس کی نگرانی

### Application Insights انٹیگریشن

اگر آپ کا منتخب کردہ ٹیمپلیٹ Application Insights فراہم کرتا ہے اور انسٹرومینٹیشن ترتیب دیتا ہے:

```bash
# Open monitoring dashboard
azd monitor --overview

# Open the Application Insights logs view (not a streaming log tail)
azd monitor --logs

# View live metrics
azd monitor --live
```

### اہم میٹرکس جن کی نگرانی کریں

| میٹرک | تفصیل | ہدف |
|--------|-------------|--------|
| جواب کی تاخیر | جواب تیار کرنے کا وقت | < 5 سیکنڈ |
| ٹوکن کا استعمال | فی درخواست ٹوکن | لاگت پر نظر رکھیں |
| ٹول کال کی کامیابی کی شرح | کامیاب ٹول اجرا کا % | > 95% |
| خرابی کی شرح | ناکام ایجنٹ درخواستیں | < 1% |
| صارف کا اطمینان | رائے کے اسکور | > 4.0/5.0 |

### ایجنٹس کے لیے حسبِ ضرورت لاگنگ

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

> **نوٹ:** مطلوبہ پیکیج انسٹال کریں: `pip install azure-monitor-opentelemetry`۔ یہ OpenTelemetry انحصارات فراہم کرتا ہے؛ امپورٹ نیم اسپیس کا مطلب یہ نہیں کہ اسی نام کا پیکیج انسٹال کرنا ضروری ہے `opentelemetry`.

---

## 💰 لاگت کے پہلو

### نمونے کے لحاظ سے تخمینی ماہانہ اخراجات

یہ منصوبہ بندی کے لیے مثالی حدود ہیں، نرخ نامے یا خرچ کی بالائی حد نہیں۔ علاقہ، ماڈل ٹوکنز، Search/کمپیوٹ SKUs، ٹول سیشنز، اسٹوریج، اور ٹریفک ان سے زیادہ لاگت پیدا کر سکتے ہیں۔ تعیناتی سے پہلے نمونے کی لاگت سے متعلق رہنمائی اور Azure کی قیمتیں دیکھیں `azd up`.

| نمونہ | ترقیاتی ماحول | پروڈکشن |
|---------|-----------------|------------|
| واحد ایجنٹ | $50-100 | $200-500 |
| RAG ایجنٹ | $80-150 | $300-800 |
| ملٹی ایجنٹ (2-3 ایجنٹس) | $150-300 | $500-1,500 |
| انٹرپرائز ملٹی ایجنٹ | $300-500 | $1,500-5,000+ |

### لاگت کم کرنے کے مشورے

1. **سادہ کاموں کے لیے gpt-4.1-mini استعمال کریں** (صرف اسی صورت میں جب آپ کا ٹیمپلیٹ یہ اِن پٹ استعمال کرتا ہو)
   ```bash
   azd env set AZURE_OPENAI_MODEL "gpt-4.1-mini"
   ```

2. **محفوظ، بار بار دہرائی جانے والی استفسارات کے لیے محدود کیشنگ نافذ کریں.** کیش کلید میں ٹیننٹ/صارف کی اجازت، ماڈل تعیناتی، ہدایات، اور بازیافت کا ورژن شامل کریں؛ میعاد مقرر کریں۔ صرف استفسار پر مبنی، پورے عمل میں مشترک کیش کے ذریعے نجی گفتگو کے جوابات دوسروں کے ساتھ شیئر نہ کریں۔ SDK ایجنٹ آبجیکٹ میں کوئی عمومی `agent.run()` طریقہ موجود نہیں۔

3. **ہر رن کے لیے ٹوکن کی حدیں مقرر کریں**
   ```python
   # Set max_completion_tokens when running the agent, not during creation
   run = project_client.agents.runs.create_and_process(
       thread_id=thread.id,
       agent_id=agent.id,
       max_completion_tokens=1000  # Budget across the run; may finish as incomplete
   )
   ```

4. **اہل Container Apps کو استعمال نہ ہونے پر صفر تک اسکیل کریں**
   ```bash
   # Custom-template input: must map to template.scale.minReplicas
   azd env set MIN_REPLICAS "0"
   ```
   انفراسٹرکچر کی تبدیلی لاگو کریں `azd provision` یا `azd up`۔ صفر تک اسکیل کرنے کے لیے مناسب ٹرگر درکار ہوتا ہے اور اس سے Search، اسٹوریج، یا ماڈل ٹولز کے/اخراجات بند نہیں ہوتے۔

---

## 🔧 ایجنٹس کے مسائل حل کرنا

### عام مسائل اور حل

<details>
<summary><strong>❌ ایجنٹ ٹول کالز کا جواب نہیں دے رہا</strong></summary>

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

**عام وجوہات:**
- ٹول فنکشن کے دستخط میں عدم مطابقت
- مطلوبہ اجازتیں موجود نہیں
- API اینڈپوائنٹ تک رسائی ممکن نہیں
</details>

<details>
<summary><strong>❌ ایجنٹ کے جوابات میں زیادہ تاخیر</strong></summary>

```bash
# Check Application Insights for bottlenecks
azd monitor --live

# Consider using a faster model
azd env set AZURE_OPENAI_MODEL "gpt-4.1-mini"
azd up
```

**بہتری کے مشورے:**
- اسٹریمنگ جوابات استعمال کریں
- جواب کیشنگ نافذ کریں
- سیاق و سباق کی ونڈو کا حجم کم کریں
</details>

<details>
<summary><strong>❌ ایجنٹ غلط یا من گھڑت معلومات دے رہا ہے</strong></summary>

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
ہدایات اور بازیافت خطرہ کم کرتے ہیں؛ ان میں سے کوئی بھی حقائق پر مبنی جوابات کی ضمانت نہیں دیتا۔ معلوم جوابات کے مقابلے میں زمینی حقائق سے مربوط اور دائرۂ کار سے باہر سوالات کا جائزہ لیں۔
</details>

<details>
<summary><strong>❌ ٹوکن کی حد سے تجاوز کی خرابیاں</strong></summary>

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
یہ ہیلپر کردار،/ٹول اسکیمے، سسٹم ہدایات، تصویری ٹوکنز، اور پروٹوکول کے اضافی مواد کو شمار نہیں کرتا۔ ان سب اور تکمیلی جواب کے لیے جگہ رکھیں؛ ٹول کال کے/نتائج کے جوڑوں کو تقسیم نہ کریں اور نہ ہی مطلوبہ سسٹم ہدایات حذف کریں۔ انسٹال کریں `tiktoken` الگ سے۔ یہ عمومی سیاق و سباق ونڈو کی توثیق کرنے والا ٹول نہیں ہے۔
</details>

---

## 🎓 عملی مشقیں

### مشق 1: ایک بنیادی ایجنٹ تعینات کریں (20 منٹ)

**مقصد:** AZD استعمال کرکے اپنا پہلا AI ایجنٹ تعینات کریں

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

**کامیابی کے معیارات:**
- [ ] ایجنٹ سوالات کے جواب دیتا ہے
- [ ] کے ذریعے مانیٹرنگ ڈیش بورڈ تک رسائی حاصل کر سکتا ہے `azd monitor`
- [ ] وسائل کامیابی سے صاف کر دیے گئے

### مشق 2: حسبِ ضرورت ٹول شامل کریں (30 منٹ)

**مقصد:** حسبِ ضرورت ٹول کے ساتھ ایجنٹ کو وسعت دیں

**ابتدائی نقطۂ آغاز:** یہاں سے کلاسک SDK کلائنٹ استعمال کریں [ٹول کی ترتیب](#tool-configuration-in-foundry-agents)، نہ کہ کسی مختلف SDK جنریشن والا من مانا ٹیمپلیٹ۔

1. اس متعین فکسچر کو شامل کریں `agent_config.py`:
   ```python
   def get_weather(location: str) -> str:
       """Return demonstration weather, not live conditions.

       :param location: City name.
       :return: A clearly labelled fixture.
       """
       print(f"TOOL_CALLED: {location}")
       return f"Demo weather in {location}: Sunny, 72°F (fixture, not live)"
   ```
2. سرچ ٹول کی رجسٹریشن اور تخلیق والے بلاک کو اس سے بدلیں:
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
3. مقامی طور پر چلائیں (یہ موجودہ Azure پروجیکٹ کو کال کرتا ہے اور ماڈل کے اخراجات کا باعث بنتا ہے):
   ```bash
   python agent_config.py
   # Expected: TOOL_CALLED: Seattle, then a completed answer labelled demo data.
   ```

**کامیابی کے معیارات:**
- [ ] ایجنٹ موسم سے متعلق سوالات کو پہچانتا ہے
- [ ] ٹول کو درست طریقے سے کال کیا جاتا ہے
- [ ] جواب میں موسم کی معلومات شامل ہیں

### مشق 3: RAG ایجنٹ بنائیں (45 منٹ)

**مقصد:** ایسا ایجنٹ بنائیں جو آپ کی دستاویزات سے سوالات کے جواب دے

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

**کامیابی کے معیارات:**
- [ ] ایجنٹ اپ لوڈ کردہ دستاویزات سے جواب دیتا ہے
- [ ] جوابات میں حوالہ جات شامل ہیں
- [ ] دائرۂ کار سے باہر کے ٹیسٹ سوالات کے جواب غیر مصدقہ دعووں کے بغیر دیے جاتے ہیں (یہ ہر آئندہ سوال کے لیے ضمانت نہیں ہے)

اگر `USE_CLOUD_INGESTION=true`، تو نمونے کا کلاؤڈ اِن جیسشن/اپ لوڈ ورک فلو استعمال کریں؛ مقامی ریپر دانستہ طور پر اِن جیسشن چھوڑ دیتا ہے۔ ٹیسٹ کرنے کے بعد، چلائیں `azd down` RAG ماحول میں اور حذف کیے جانے والے وسائل کا جائزہ لیں۔

---

## 📚 اگلے مراحل

اب جبکہ آپ AI ایجنٹس کو سمجھ چکے ہیں، ان جدید موضوعات کو دریافت کریں:

| موضوع | تفصیل | لنک |
|-------|-------------|------|
| **ملٹی ایجنٹ سسٹمز** | متعدد باہمی تعاون کرنے والے ایجنٹس پر مشتمل سسٹمز بنائیں | [ریٹیل ملٹی ایجنٹ مثال](../../examples/retail-scenario.md) |
| **ہم آہنگی کے طریقے** | آرکیسٹریشن اور ابلاغ کے طریقے سیکھیں | [ہم آہنگی کے طریقے](../chapter-06-pre-deployment/coordination-patterns.md) |
| **پروڈکشن میں تعیناتی** | انٹرپرائز کے لیے تیار ایجنٹ کی تعیناتی | [پروڈکشن AI کے طریقے](../chapter-08-production/production-ai-practices.md) |
| **ایجنٹ کی جانچ** | ایجنٹ کی کارکردگی کو ٹیسٹ اور جانچیں | [AI کی خرابیوں کا ازالہ](../chapter-07-troubleshooting/ai-troubleshooting.md) |
| **AI ورکشاپ لیب** | عملی مشق: اپنے AI حل کو AZD کے لیے تیار کریں | [AI ورکشاپ لیب](ai-workshop-lab.md) |

---

## 📖 اضافی وسائل

### سرکاری دستاویزات
- [Microsoft Foundry Agent Service](https://learn.microsoft.com/azure/ai-services/agents/)
- [Microsoft Foundry Agent Service کی فوری شروعات](https://learn.microsoft.com/azure/ai-services/agents/quickstart)
- [Semantic Kernel Agent Framework](https://learn.microsoft.com/semantic-kernel/)

### ایجنٹس کے لیے AZD ٹیمپلیٹس
- [AI ایجنٹس کے ساتھ شروعات کریں](https://github.com/Azure-Samples/get-started-with-ai-agents)
- [Prompty کے ساتھ تخلیقی تحریر کے ایجنٹس](https://github.com/Azure-Samples/contoso-creative-writer)
- [Azure Search OpenAI ڈیمو](https://github.com/Azure-Samples/azure-search-openai-demo)

### کمیونٹی کے وسائل
- [Awesome AZD - ایجنٹ ٹیمپلیٹس](https://azure.github.io/awesome-azd/?tags=ai-agents)
- [Azure AI Discord](https://discord.gg/microsoft-azure)
- [Microsoft Foundry Discord](https://discord.gg/nTYy5BXMWG)

### آپ کے ایڈیٹر کے لیے ایجنٹ کی مہارتیں
- [**Microsoft Azure Agent Skills**](https://skills.sh/microsoft/github-copilot-for-azure) - GitHub Copilot، Cursor، یا کسی بھی معاون ایجنٹ میں Azure کی ترقی کے لیے دوبارہ استعمال کے قابل AI ایجنٹ کی مہارتیں انسٹال کریں۔ اس میں ان کے لیے مہارتیں شامل ہیں [Azure AI](https://skills.sh/microsoft/github-copilot-for-azure/azure-ai), [Microsoft Foundry](https://skills.sh/microsoft/github-copilot-for-azure/microsoft-foundry), [تعیناتی](https://skills.sh/microsoft/github-copilot-for-azure/azure-deploy)، اور [تشخیص](https://skills.sh/microsoft/github-copilot-for-azure/azure-diagnostics):
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

**نیویگیشن**
- **پچھلا سبق**: [Microsoft Foundry انٹیگریشن](microsoft-foundry-integration.md)
- **اگلا سبق**: [AI ماڈل کی تعیناتی](ai-model-deployment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->