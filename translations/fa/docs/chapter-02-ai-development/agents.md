# عامل‌های هوش مصنوعی با Azure Developer CLI

**ناوبری فصل:**
- **📚 صفحهٔ اصلی دوره**: [AZD برای مبتدیان](../../README.md)
- **📖 فصل فعلی**: فصل ۲ - توسعهٔ مبتنی بر هوش مصنوعی
- **⬅قبلی**: [یکپارچه‌سازی Microsoft Foundry](microsoft-foundry-integration.md)
- **➡بعدی**: [استقرار مدل هوش مصنوعی](ai-model-deployment.md)
- **🚀 پیشرفته**: [راهکارهای چندعاملی](../../examples/retail-scenario.md)

---

## مقدمه

عامل‌های هوش مصنوعی برنامه‌هایی خودمختار هستند که می‌توانند محیط خود را درک کنند، تصمیم بگیرند و برای دستیابی به اهداف مشخص دست به اقدام بزنند. برخلاف چت‌بات‌های ساده‌ای که به درخواست‌ها پاسخ می‌دهند، عامل‌ها می‌توانند:

- **از ابزارها استفاده کنند** - APIها را فراخوانی کنند، در پایگاه‌های داده جست‌وجو کنند و کد اجرا کنند
- **برنامه‌ریزی و استدلال کنند** - کارهای پیچیده را به گام‌های کوچک‌تر تقسیم کنند
- **از زمینه یاد بگیرند** - حافظه را حفظ کنند و رفتار خود را تطبیق دهند
- **همکاری کنند** - با عامل‌های دیگر کار کنند (سامانه‌های چندعاملی)

این راهنما نحوهٔ استقرار عامل‌های هوش مصنوعی در Azure با استفاده از Azure Developer CLI را نشان می‌دهد (azd).

استفاده از زمینهٔ مکالمه به‌معنای آموزش مدل نیست؛ حافظهٔ پایدار، کنترل دسترسی و نگهداری داده باید پیاده‌سازی شوند/و توسط برنامه پیکربندی شوند.

> **به‌روزرسانی انتشار عمومی Foundry (2026-11-09):** بستهٔ منتشرشدهٔ عمومی را نصب کنید `microsoft.foundry` نسخهٔ 1.0 به‌همراه `azd >= 1.37.0`. ارزیابی‌ها جداگانه نصب می‌شوند؛ ویژگی‌های پیش‌نمایش اختیاری و قطعهٔ SDK کلاسیک زیر، با اعلام انتشار عمومی بسته به‌عنوان GA معرفی نشده‌اند. این راهنما بر اساس [اعلامیهٔ انتشار عمومی](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/) و مستندات است، نه استقرار زنده در Azure.

## اهداف یادگیری

با تکمیل این راهنما، شما می‌توانید:
- درک کنید عامل‌های هوش مصنوعی چه هستند و چه تفاوتی با چت‌بات‌ها دارند
- قالب‌های آمادهٔ عامل هوش مصنوعی را با AZD مستقر کنید
- Foundry Agents را برای عامل‌های سفارشی پیکربندی کنید
- الگوهای پایهٔ عامل را پیاده‌سازی کنید (استفاده از ابزار، RAG و چندعاملی)
- عامل‌های مستقرشده را پایش و اشکال‌زدایی کنید

## دستاوردهای یادگیری

پس از تکمیل، می‌توانید:
- برنامه‌های عامل هوش مصنوعی را با یک فرمان در Azure مستقر کنید
- ابزارها و قابلیت‌های عامل را پیکربندی کنید
- تولید افزوده‌شده با بازیابی را پیاده‌سازی کنید (RAG) با عامل‌ها
- برای گردش‌کارهای پیچیده، معماری‌های چندعاملی طراحی کنید
- مشکلات رایج استقرار عامل را عیب‌یابی کنید

---

## 🤖 تفاوت عامل با چت‌بات چیست؟

| ویژگی | چت‌بات | عامل هوش مصنوعی |
|---------|---------|----------|
| **رفتار** | به درخواست‌ها پاسخ می‌دهد | اقدام‌های خودمختار انجام می‌دهد |
| **ابزارها** | ممکن است از بازیابی یا ابزارها استفاده کند | معمولاً در چرخه‌ای هدف‌محور از ابزارها استفاده می‌کند |
| **حافظه** | وابسته به برنامه | حافظهٔ پایدار فقط در صورت پیاده‌سازی صریح وجود دارد |
| **برنامه‌ریزی** | یک پاسخ | استدلال چندمرحله‌ای |
| **همکاری** | یک موجودیت واحد | می‌تواند با عامل‌های دیگر کار کند |

### یک مثال ساده

- **چت‌بات** = فردی کمک‌رسان که در باجهٔ اطلاعات به پرسش‌ها پاسخ می‌دهد
- **عامل هوش مصنوعی** = دستیار شخصی‌ای که می‌تواند برایتان تماس بگیرد، وقت رزرو کند و کارهایتان را انجام دهد

---

## 🚀 شروع سریع: نخستین عامل خود را مستقر کنید

یک گزینه را در **یک پوشهٔ کاری جدید و خالی**. پسوند `.` در آنجا مقداردهی اولیه می‌کند؛ اگر مقصدی صریح مشخص نکنید، نسخهٔ فعلی AZD ممکن است زیرپوشه‌ای با نام قالب ایجاد کند و پوشهٔ فعلی پوسته را تغییر نمی‌دهد. قالب‌های جداگانه را در/پوشه‌های جداگانهٔ محیط‌ها نگه دارید.

بازه‌های زمانی/و هزینهٔ زیر صرفاً نمونه‌ای هستند و قیمت‌های تأییدشده نیستند. پیش از استقرار، پیش‌نیازهای فعلی هر نمونه، قیمت‌گذاری، سهمیهٔ مدل و سرویس‌های اختیاری را بررسی کنید.

### گزینهٔ ۱: قالب Foundry Agents (پیشنهادی)

```bash
# Initialize the AI agents template
azd init --template get-started-with-ai-agents .

# Deploy to Azure
azd up
```

**مواردی که مستقر می‌شوند:** زیرساخت و گزینه‌های فعلی نمونه، مدل، ابزارها، میزبانی و منابع پایش را تعیین می‌کنند. پیش از تأمین منابع، README و `infra/` را بررسی کنید؛ فرض نکنید همهٔ قالب‌های عامل شامل Search یا رابط وب هستند.

**زمان:** ~۱۵ تا ۲۰ دقیقه
**هزینه:** ~$100-150/ماه (توسعه)

### گزینهٔ ۲: عامل‌های نویسندگی خلاق با Prompty

```bash
# Initialize the Prompty-based agent template
azd init --template https://github.com/Azure-Samples/contoso-creative-writer .

# Deploy to Azure
azd up
```

**مواردی که مستقر می‌شوند:** یک نمونهٔ چندعاملی نویسندگی مبتنی بر FastAPI/و Prompty که از Azure OpenAI، Bing Grounding و Azure AI Search استفاده می‌کند. مخزن قبلی `agent-openai-python-prompty` به اینجا هدایت می‌شود؛ این یک قالب مینیمال از عامل آب‌وهوایی Azure Functions نیست. برای پیش‌نیازهای میزبانی، سهمیهٔ مدل و Bing Grounding، از README فعلی آن پیروی کنید.

**زمان:** ~۱۰ تا ۱۵ دقیقه
**هزینه:** ~$50-100/ماه (توسعه)

### گزینهٔ ۳: عامل گفت‌وگوی RAG

```bash
# Initialize RAG chat template
azd init --template azure-search-openai-demo .

# Deploy to Azure
azd up
```

**مواردی که مستقر می‌شوند:**
- ✅ مدل‌های Microsoft Foundry
- ✅ Azure AI Search همراه با داده‌های نمونه
- ✅ خط لولهٔ پردازش اسناد
- ✅ رابط گفت‌وگو همراه با ارجاع‌ها

**زمان:** ~۱۵ تا ۲۵ دقیقه
**هزینه:** ~$80-150/ماه (توسعه)

### گزینهٔ ۴: عامل میزبانی‌شده با بستهٔ Foundry منتشرشدهٔ عمومی

از [راهنمای کامل عامل میزبانی‌شده](microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) برای نمونهٔ پایهٔ Python Agent Framework Responses API استفاده کنید. این مسیر استقرار کد به Python 3.13 یا بالاتر، نسخهٔ فعلی uv، مجوزهای Foundry و سهمیهٔ مدل در منطقه نیاز دارد. هنگام استفاده از اعتبارنامه‌های Azure CLI، فراخوانی‌های محلی SDK را جداگانه احراز هویت کنید.

```bash
azd auth login
azd ext install microsoft.foundry
```

در پوشهٔ خالی، نمونه را مقداردهی اولیه کنید:

```text
azd ai agent init --template https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml --deploy-mode code --src .
```

یک پروژهٔ جدید یا موجود انتخاب کنید، `azure.yaml`را بررسی کنید و اجرا کنید `azd provision`را برای بازکردن Agent Inspector به‌کار ببرید و از ترمینال دیگری در همان پوشه اجرا کنید `azd ai agent run` . پس از تأیید محلی، از `azd ai agent invoke --local "Explain how this agent is hosted."`و `azd deploy` برای مقایسهٔ پاسخ مستقرشده استفاده کنید. Foundry کد منبع بارگذاری‌شده را از راه دور می‌سازد؛ ساخت محلی کانتینر لازم نیست. `azd ai agent invoke "Explain how this agent is hosted."` برای مقایسهٔ پاسخ مستقرشده استفاده کنید. Foundry کد منبع بارگذاری‌شده را از راه دور می‌سازد؛ ساخت محلی کانتینر لازم نیست.

**چه زمانی استفاده کنیم `azd ai agent init` در برابر `azd init --template`:**

| روش | مناسب برای | نحوهٔ کار |
|----------|----------|------|
| `azd init --template` | شروع از یک برنامهٔ نمونهٔ فعال | یک مخزن قالب کامل شامل کد و زیرساخت را کلون می‌کند |
| `azd ai agent init --template` | به‌کارگیری یک پروژهٔ عامل Foundry به‌روز | از یک `azure.yaml` سند پروژه و تعریف‌های آن استفاده می‌کند |

> **نکته:** گزینه‌های ۱ تا ۳ از قالب‌های کامل برنامه شروع می‌کنند؛ گزینهٔ ۴ گردش‌کار عامل میزبانی‌شدهٔ GA را آموزش می‌دهد. هیچ‌یک از فرمان‌های مقداردهی اولیه، مانیفست‌های عامل قدیمی را به‌طور خودکار منتقل نمی‌کنند. برای افزودن تعریف مستقیم عامل به پروژه‌ای موجود، به [راهنمای مقداردهی اولیه و مهاجرت](../chapter-08-production/production-ai-practices.md#initializing-agent-projects-with-azd-ai-agent-init).

نصب کنید `azure.ai.evaluations` جداگانه تا داده‌های آزمون را تولید و بررسی کنید/معیارهای ارزیابی را پیکربندی کنید و با استفاده از `azd ai eval`آن را اجرا کنید. بهینه‌سازی می‌تواند از ارزیابی سازگارِ موجود دوباره استفاده کند؛ نامزدها را پیش از استقرار صریح بررسی کنید. از [گردش‌کار ارزیابی](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks) و [مهاجرت بهینه‌سازی](../chapter-08-production/production-ai-practices.md#optimization-configuration-migration) پیش از استفادهٔ دوباره از نمونه‌های قدیمی پیروی کنید. برای پاک‌سازی، منابع پروژهٔ Foundry موجود پس از `azd down`باقی می‌مانند؛ گروه منابع پروژهٔ تازه‌ساخته‌شده حذف می‌شود. به [راهنمای پاک‌سازی راهنمای گام‌به‌گام](microsoft-foundry-integration.md#7-clean-up-deliberately).

---

## 🏗️ الگوهای معماری عامل

### الگوی ۱: عامل تکی با ابزارها

ساده‌ترین الگوی عامل: یک عامل که می‌تواند از چندین ابزار استفاده کند.

```mermaid
graph TD
    UI[User Interface] --> Agent[AI Agent<br/>gpt-4.1]
    Agent --> Search[Search Tool]
    Agent --> Database[Database Tool]
    Agent --> API[API Tool]
```

**مناسب برای:**
- ربات‌های پشتیبانی مشتری
- دستیارهای پژوهشی
- عامل‌های تحلیل داده

**نمونهٔ برنامهٔ مرتبط:** `azure-search-openai-demo` RAG را نشان می‌دهد، نه یک چرخهٔ عمومی عامل با ابزارهای دلخواه.

### الگوی ۲: عامل RAG (تولید افزوده‌شده با بازیابی)

عاملی که پیش از تولید پاسخ، اسناد مرتبط را بازیابی می‌کند.

```mermaid
graph TD
    Query[User Query] --> RAG[RAG Agent]
    RAG --> Vector[Vector Search]
    RAG --> LLM[LLM<br/>gpt-4.1]
    Vector -- Documents --> LLM
    LLM --> Response[Response with Citations]
```

**مناسب برای:**
- پایگاه‌های دانش سازمانی
- سامانه‌های پرسش‌وپاسخ دربارهٔ اسناد
- پژوهش‌های انطباق و حقوقی

**قالب AZD:** `azure-search-openai-demo`

### الگوی ۳: سامانهٔ چندعاملی

چند عامل تخصصی برای انجام کارهای پیچیده با یکدیگر همکاری می‌کنند.

```mermaid
graph TD
    Orchestrator[Orchestrator Agent] --> Research[Research Agent<br/>gpt-4.1]
    Orchestrator --> Writer[Writer Agent<br/>gpt-4.1-mini]
    Orchestrator --> Reviewer[Reviewer Agent<br/>gpt-4.1]
```

**مناسب برای:**
- تولید محتوای پیچیده
- گردش‌کارهای چندمرحله‌ای
- کارهایی که به تخصص‌های گوناگون نیاز دارند

**اطلاعات بیشتر:** [الگوهای هماهنگی چندعاملی](../chapter-06-pre-deployment/coordination-patterns.md)

---

## ⚙️ پیکربندی ابزارهای عامل

عامل‌ها زمانی قدرتمند می‌شوند که بتوانند از ابزارها استفاده کنند. در ادامه نحوهٔ پیکربندی ابزارهای رایج آمده است:

### پیکربندی ابزار در Foundry Agents

این **قطعهٔ SDK کلاسیک Agent Service** برای نسخه‌های `azure-ai-projects==1.0.0` و `azure-ai-agents==1.1.0` با `azure-identity`در نظر گرفته شده است. این قطعه با Responses API نسخه‌دارِ عامل جدیدتر/که برخی قالب‌های فعلی Foundry از آن استفاده می‌کنند، یا با `azure.ai.agents` افزونهٔ AZD (که بستهٔ متفاوتی است، یکی نیست). این نسل‌های API را با هم ترکیب نکنید. مقدار `PROJECT_ENDPOINT` را روی نقطهٔ پایانی پروژهٔ کلاسیک Foundry و مقدار `MODEL_DEPLOYMENT_NAME` را روی استقرار مدل پشتیبانی‌شدهٔ موجود تنظیم کنید؛ به‌صورت محلی با `az login` احراز هویت کنید و مجوزهای لازم پروژه را اعطا کنید.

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

ثبت طرح‌وارهٔ تابع باعث اجرای Python روی سرویس نمی‌شود. در این SDK، `enable_auto_function_calls` به‌همراه `agents.runs.create_and_process(...)` توابع فراخوانی‌شدهٔ ثبت‌شده را در فرایند کارخواه شما اجرا می‌کند. نمونهٔ [SDK منتشرشده](https://github.com/Azure/azure-sdk-for-python/blob/azure-ai-agents_1.1.0/sdk/ai/azure-ai-agents/samples/agents_tools/sample_agents_auto_function_call.py)را ببینید. پس از پایان کار، کارخواه را ببندید و عامل‌های نمایشی و/رشته‌ها را حذف کنید.

### پیکربندی محیط

نام‌های زیر **ورودی‌های نمونه برای قالب سفارشی هستند**, و کلیدهای داخلی AZD نیستند. ابتدا هر مقدار را از طریق `infra/main.parameters.json`، زیرساخت و کد برنامه متصل کنید. `azd env set` به‌تنهایی ابزارها یا دستورالعمل‌های عامل را تغییر نمی‌دهد.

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

## 📊 پایش عامل‌ها

### یکپارچه‌سازی Application Insights

اگر قالب انتخابی شما Application Insights را تأمین منابع می‌کند و ابزاربندی را پیکربندی می‌کند:

```bash
# Open monitoring dashboard
azd monitor --overview

# Open the Application Insights logs view (not a streaming log tail)
azd monitor --logs

# View live metrics
azd monitor --live
```

### معیارهای کلیدی برای پایش

| معیار | توضیحات | هدف |
|--------|-------------|--------|
| تأخیر پاسخ | زمان لازم برای تولید پاسخ | < ۵ ثانیه |
| میزان استفاده از توکن | تعداد توکن در هر درخواست | برای کنترل هزینه پایش کنید |
| نرخ موفقیت فراخوانی ابزار | درصد اجرای موفق ابزارها | > 95% |
| نرخ خطا | درخواست‌های ناموفق عامل | < 1% |
| رضایت کاربر | امتیازهای بازخورد | > 4.0/5.0 |

### ثبت گزارش سفارشی برای عامل‌ها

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

> **یادداشت:** بستهٔ موردنیاز را نصب کنید: `pip install azure-monitor-opentelemetry`. این بسته وابستگی‌های OpenTelemetry را فراهم می‌کند؛ فضای نام import به این معنا نیست که باید بسته‌ای با همین نام نصب کنید `opentelemetry`.

---

## 💰 ملاحظات هزینه

### هزینه‌های ماهانهٔ تخمینی بر اساس الگو

این‌ها بازه‌های نمونه برای برنامه‌ریزی هستند، نه قیمت قطعی یا سقف هزینه. منطقه، توکن‌های مدل، SKUهای محاسباتی Search/، نشست‌های ابزار، فضای ذخیره‌سازی و ترافیک می‌توانند هزینه را از این مقادیر فراتر ببرند. پیش از `azd up`.

| الگو | محیط توسعه | محیط تولید |
|---------|-----------------|------------|
| عامل تکی | $50-100 | $200-500 |
| عامل RAG | $80-150 | $300-800 |
| چندعاملی (۲ تا ۳ عامل) | $150-300 | $500-1,500 |
| چندعاملی سازمانی | $300-500 | $1,500-5,000+ |

### نکته‌هایی برای بهینه‌سازی هزینه

1. **برای کارهای ساده از gpt-4.1-mini استفاده کنید** (فقط اگر قالب شما این ورودی را مصرف می‌کند)
   ```bash
   azd env set AZURE_OPENAI_MODEL "gpt-4.1-mini"
   ```

2. **برای درخواست‌های تکراری و ایمن، کش محدود به دامنه پیاده‌سازی کنید.** مستأجر و/مجوز کاربر، استقرار مدل، دستورالعمل‌ها و نسخهٔ بازیابی را در کلید کش بگنجانید و زمان انقضا تعیین کنید. پاسخ‌های مکالمهٔ خصوصی را از طریق کشی سراسری در فرایند که فقط بر اساس پرس‌وجو کلیدگذاری می‌شود، به‌اشتراک نگذارید. شیء عامل SDK متد عمومی `agent.run()` ندارد.

3. **برای هر اجرا محدودیت توکن تعیین کنید**
   ```python
   # Set max_completion_tokens when running the agent, not during creation
   run = project_client.agents.runs.create_and_process(
       thread_id=thread.id,
       agent_id=agent.id,
       max_completion_tokens=1000  # Budget across the run; may finish as incomplete
   )
   ```

4. **در صورت عدم استفاده، برنامه‌های Container Apps واجد شرایط را تا صفر مقیاس دهید**
   ```bash
   # Custom-template input: must map to template.scale.minReplicas
   azd env set MIN_REPLICAS "0"
   ```
   تغییر زیرساخت را با `azd provision` یا `azd up`اعمال کنید. مقیاس‌دهی تا صفر به محرک مناسب نیاز دارد و هزینه‌های Search، فضای ذخیره‌سازی یا مدل/ابزار را متوقف نمی‌کند.

---

## 🔧 عیب‌یابی عامل‌ها

### مشکلات رایج و راه‌حل‌ها

<details>
<summary><strong>❌ عامل به فراخوانی ابزار پاسخ نمی‌دهد</strong></summary>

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

**علت‌های رایج:**
- عدم تطابق امضای تابع ابزار
- نبود مجوزهای لازم
- نقطهٔ پایانی API در دسترس نیست
</details>

<details>
<summary><strong>❌ تأخیر زیاد در پاسخ عامل</strong></summary>

```bash
# Check Application Insights for bottlenecks
azd monitor --live

# Consider using a faster model
azd env set AZURE_OPENAI_MODEL "gpt-4.1-mini"
azd up
```

**نکته‌های بهینه‌سازی:**
- از پاسخ‌های جریانی استفاده کنید
- کش پاسخ را پیاده‌سازی کنید
- اندازهٔ پنجرهٔ زمینه را کاهش دهید
</details>

<details>
<summary><strong>❌ عامل اطلاعات نادرست یا توهمی ارائه می‌دهد</strong></summary>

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
دستورالعمل‌ها و بازیابی خطر را کاهش می‌دهند؛ هیچ‌کدام پاسخ‌های واقع‌محور را تضمین نمی‌کنند. پرسش‌های متکی به منابع و خارج از دامنه را با پاسخ‌های معلوم ارزیابی کنید.
</details>

<details>
<summary><strong>❌ خطاهای عبور از محدودیت توکن</strong></summary>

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
این تابع کمکی، نقش‌ها،/طرح‌واره‌های ابزار، دستورالعمل‌های سیستم، توکن‌های تصویر و سربار پروتکل را در نظر نمی‌گیرد. برای آن‌ها و تکمیل پاسخ فضا کنار بگذارید؛ جفت‌های فراخوانی ابزار و/نتیجه را از هم جدا نکنید و دستورالعمل‌های لازم سیستم را حذف نکنید. نصب کنید `tiktoken` را جداگانه. این ابزار اعتبارسنج عمومی پنجرهٔ زمینه نیست.
</details>

---

## 🎓 تمرین‌های عملی

### تمرین ۱: استقرار یک عامل پایه (۲۰ دقیقه)

**هدف:** نخستین عامل هوش مصنوعی خود را با AZD مستقر کنید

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

**معیارهای موفقیت:**
- [ ] عامل به پرسش‌ها پاسخ می‌دهد
- [ ] می‌تواند از طریق `azd monitor`
- [ ] منابع با موفقیت پاک‌سازی شدند

### تمرین ۲: افزودن یک ابزار سفارشی (۳۰ دقیقه)

**هدف:** گسترش یک عامل با ابزاری سفارشی

**نقطهٔ شروع:** از کلاینت کلاسیک SDK مربوط به [پیکربندی ابزار](#tool-configuration-in-foundry-agents)استفاده کنید، نه یک الگوی دلخواه با نسل متفاوتی از SDK.

1. این نمونهٔ آزمایشی قطعی را به `agent_config.py`:
   ```python
   def get_weather(location: str) -> str:
       """Return demonstration weather, not live conditions.

       :param location: City name.
       :return: A clearly labelled fixture.
       """
       print(f"TOOL_CALLED: {location}")
       return f"Demo weather in {location}: Sunny, 72°F (fixture, not live)"
   ```
۲. بلوک ثبت و ایجاد ابزار جست‌وجو را با این کد جایگزین کنید:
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
۳. آن را به‌صورت محلی اجرا کنید (این کار پروژهٔ موجود Azure را فراخوانی می‌کند و هزینهٔ مدل به‌همراه دارد):
   ```bash
   python agent_config.py
   # Expected: TOOL_CALLED: Seattle, then a completed answer labelled demo data.
   ```

**معیارهای موفقیت:**
- [ ] عامل پرسش‌های مرتبط با آب‌وهوا را تشخیص می‌دهد
- [ ] ابزار به‌درستی فراخوانی می‌شود
- [ ] پاسخ شامل اطلاعات آب‌وهوا است

### تمرین ۳: ساخت یک عامل RAG (۴۵ دقیقه)

**هدف:** عاملی بسازید که بر اساس اسناد شما به پرسش‌ها پاسخ دهد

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

**معیارهای موفقیت:**
- [ ] عامل بر اساس اسناد بارگذاری‌شده پاسخ می‌دهد
- [ ] پاسخ‌ها شامل ارجاع هستند
- [ ] پرسش‌های خارج از دامنهٔ آزمون، بدون ادعاهای بی‌پشتوانه پاسخ داده می‌شوند (این موضوع برای هر پرسش آینده تضمین‌شده نیست)

اگر `USE_CLOUD_INGESTION=true`، به‌جای آن از گردش‌کار دریافت ابری نمونه استفاده کنید؛ پوشش محلی عمداً از دریافت داده صرف‌نظر می‌کند. پس از آزمایش، اجرا کنید/گردش‌کار بارگذاری `azd down` در محیط RAG و بررسی کنید کدام منابع باید حذف شوند.

---

## 📚 گام‌های بعدی

حالا که با عامل‌های هوش مصنوعی آشنا شده‌اید، این موضوعات پیشرفته را بررسی کنید:

| موضوع | توضیحات | پیوند |
|-------|-------------|------|
| **سامانه‌های چندعاملی** | سامانه‌هایی با چند عاملِ همکار بسازید | [نمونهٔ چندعاملی خرده‌فروشی](../../examples/retail-scenario.md) |
| **الگوهای هماهنگی** | الگوهای ارکستراسیون و ارتباط را بیاموزید | [الگوهای هماهنگی](../chapter-06-pre-deployment/coordination-patterns.md) |
| **استقرار در محیط عملیاتی** | استقرار عامل در سطح سازمانی | [روش‌های عملی هوش مصنوعی](../chapter-08-production/production-ai-practices.md) |
| **ارزیابی عامل** | عملکرد عامل را آزمایش و ارزیابی کنید | [عیب‌یابی هوش مصنوعی](../chapter-07-troubleshooting/ai-troubleshooting.md) |
| **آزمایشگاه کارگاه هوش مصنوعی** | عملی: راهکار هوش مصنوعی خود را با AZD سازگار کنید | [آزمایشگاه کارگاه هوش مصنوعی](ai-workshop-lab.md) |

---

## 📖 منابع تکمیلی

### مستندات رسمی
- [Microsoft Foundry Agent Service](https://learn.microsoft.com/azure/ai-services/agents/)
- [راهنمای شروع سریع Microsoft Foundry Agent Service](https://learn.microsoft.com/azure/ai-services/agents/quickstart)
- [چارچوب عامل Semantic Kernel](https://learn.microsoft.com/semantic-kernel/)

### الگوهای AZD برای عامل‌ها
- [شروع کار با عامل‌های هوش مصنوعی](https://github.com/Azure-Samples/get-started-with-ai-agents)
- [عامل‌های نویسندگی خلاق با Prompty](https://github.com/Azure-Samples/contoso-creative-writer)
- [دموی Azure Search OpenAI](https://github.com/Azure-Samples/azure-search-openai-demo)

### منابع جامعهٔ کاربری
- [Awesome AZD - الگوهای عامل](https://azure.github.io/awesome-azd/?tags=ai-agents)
- [Discord هوش مصنوعی Azure](https://discord.gg/microsoft-azure)
- [Discord Microsoft Foundry](https://discord.gg/nTYy5BXMWG)

### مهارت‌های عامل برای ویرایشگر شما
- [**مهارت‌های عامل Microsoft Azure**](https://skills.sh/microsoft/github-copilot-for-azure) - مهارت‌های قابل‌استفادهٔ مجدد عامل‌های هوش مصنوعی را برای توسعهٔ Azure در GitHub Copilot، Cursor یا هر عامل پشتیبانی‌شده‌ای نصب کنید. شامل مهارت‌هایی برای [Azure AI](https://skills.sh/microsoft/github-copilot-for-azure/azure-ai), [Microsoft Foundry](https://skills.sh/microsoft/github-copilot-for-azure/microsoft-foundry), [استقرار](https://skills.sh/microsoft/github-copilot-for-azure/azure-deploy)، و [عیب‌یابی](https://skills.sh/microsoft/github-copilot-for-azure/azure-diagnostics):
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

**ناوبری**
- **درس قبلی**: [یکپارچه‌سازی Microsoft Foundry](microsoft-foundry-integration.md)
- **درس بعدی**: [استقرار مدل هوش مصنوعی](ai-model-deployment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->