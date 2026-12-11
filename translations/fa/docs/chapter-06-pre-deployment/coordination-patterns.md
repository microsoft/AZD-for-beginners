# الگوهای هماهنگی چندعاملی

⏱️ **زمان تقریبی**: ۶۰ تا ۷۵ دقیقه مطالعه؛ چند ساعت برای پیاده‌سازی | 💰 **هزینهٔ تقریبی**: بسته به حجم کار | ⭐ **پیچیدگی**: پیشرفته

**📚 مسیر یادگیری:**
- ← قبلی: [برنامه‌ریزی ظرفیت](capacity-planning.md) - راهبردهای تعیین اندازهٔ منابع و مقیاس‌پذیری
- 🎯 **اینجا هستید**: الگوهای هماهنگی چندعاملی (ارکستراسیون، ارتباطات، مدیریت وضعیت)
- → بعدی: [انتخاب SKU](sku-selection.md) - انتخاب سرویس‌های مناسب Azure
- 🏠 [صفحهٔ اصلی دوره](../../README.md)

---

## آنچه یاد می‌گیرید

با گذراندن این درس، شما می‌توانید:
- درک کنید **الگوهای** معماری چندعاملی و زمان استفاده از آن‌ها را
- پیاده‌سازی کنید **الگوهای ارکستراسیون** (متمرکز، غیرمتمرکز، سلسله‌مراتبی)
- طراحی کنید **راهبردهای ارتباطی** عامل‌ها را (همگام، ناهمگام، رویدادمحور)
- مدیریت کنید **وضعیت مشترک** را در میان عامل‌های توزیع‌شده
- مستقر کنید **سامانه‌های چندعاملی را** در Azure با AZD
- به‌کار بگیرید **الگوهای هماهنگی را** برای سناریوهای واقعی هوش مصنوعی
- سامانه‌های عامل توزیع‌شده را پایش و اشکال‌زدایی کنید

## چرا هماهنگی چندعاملی اهمیت دارد

### تکامل: از عامل منفرد تا چندعامل

**عامل منفرد (ساده):**
```
User → Agent → Response
```
- ✅ درک و پیاده‌سازی آسان
- ✅ برای کارهای ساده سریع
- ❌ توانایی‌های یک مدل منفرد محدودش می‌کند
- ❌ نمی‌تواند کارهای پیچیده را موازی کند
- ❌ فاقد تخصص‌گرایی

**سامانهٔ چندعاملی (پیشرفته):**
```mermaid
graph TD
    Orchestrator[Orchestrator] --> Agent1[Agent1<br/>Plan]
    Orchestrator --> Agent2[Agent2<br/>Code]
    Orchestrator --> Agent3[Agent3<br/>Review]
```
- ✅ عامل‌های تخصصی برای کارهای مشخص
- ✅ اجرای موازی برای افزایش سرعت
- ✅ ماژولار و قابل نگهداری
- ✅ مناسب‌تر برای جریان‌های کاری پیچیده
- ⚠️ به منطق هماهنگی نیاز دارد

**تشبیه**: عامل منفرد مثل یک نفر است که همهٔ کارها را انجام می‌دهد. چندعامل مثل تیمی است که هر عضو آن مهارت‌های تخصصی دارد (پژوهشگر، برنامه‌نویس، بازبین، نویسنده) و با هم کار می‌کنند.

---

## الگوهای اصلی هماهنگی

### الگوی ۱: هماهنگی ترتیبی (زنجیرهٔ مسئولیت)

**زمان استفاده**: وقتی کارها باید به ترتیب مشخصی انجام شوند و هر عامل بر خروجی عامل قبلی بنا می‌کند.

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

**مزایا:**
- ✅ جریان دادهٔ روشن
- ✅ اشکال‌زدایی آسان
- ✅ ترتیب اجرای قابل پیش‌بینی

**محدودیت‌ها:**
- ❌ کندتر (بدون اجرای موازی)
- ❌ یک خطا کل زنجیره را متوقف می‌کند
- ❌ نمی‌تواند کارهای وابسته به هم را مدیریت کند

**نمونه‌های کاربرد:**
- خط لولهٔ تولید محتوا (پژوهش → نگارش → ویرایش → انتشار)
- تولید کد (برنامه‌ریزی → پیاده‌سازی → آزمون → استقرار)
- تولید گزارش (گردآوری داده → تحلیل → مصورسازی → خلاصه‌سازی)

---

### الگوی ۲: هماهنگی موازی (تکثیر کارها/تجمیع نتایج)

**زمان استفاده**: وقتی کارهای مستقل می‌توانند هم‌زمان اجرا شوند و نتایج در پایان با هم ترکیب شوند.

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

**مزایا:**
- ✅ سریع (اجرای موازی)
- ✅ مقاوم در برابر خطا (پذیرفتنی بودن نتایج ناقص)
- ✅ مقیاس‌پذیری افقی

**محدودیت‌ها:**
- ⚠️ ممکن است نتایج خارج از ترتیب برسند
- ⚠️ به منطق تجمیع نیاز است
- ⚠️ مدیریت وضعیت پیچیده است

**نمونه‌های کاربرد:**
- گردآوری داده از چند منبع (APIها + پایگاه‌های داده + خزش وب)
- تحلیل رقابتی (چندین مدل راه‌حل تولید می‌کنند و بهترین انتخاب می‌شود)
- خدمات ترجمه (ترجمهٔ هم‌زمان به چند زبان)

---

### الگوی ۳: هماهنگی سلسله‌مراتبی (مدیر-کارگر)

**زمان استفاده**: وقتی جریان‌های کاری پیچیده شامل زیروظایف هستند و به واگذاری کار نیاز است.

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

**مزایا:**
- ✅ مدیریت جریان‌های کاری پیچیده
- ✅ ماژولار و قابل نگهداری
- ✅ مرزبندی روشن مسئولیت‌ها

**محدودیت‌ها:**
- ⚠️ معماری پیچیده‌تر
- ⚠️ تأخیر بیشتر (چندین لایهٔ هماهنگی)
- ⚠️ به ارکستراسیون پیشرفته نیاز دارد

**نمونه‌های کاربرد:**
- پردازش اسناد سازمانی (دسته‌بندی → مسیریابی → پردازش → بایگانی)
- خطوط لولهٔ دادهٔ چندمرحله‌ای (دریافت → پاک‌سازی → تبدیل → تحلیل → گزارش‌دهی)
- جریان‌های کاری پیچیدهٔ خودکارسازی (برنامه‌ریزی → تخصیص منابع → اجرا → پایش)

---

### الگوی ۴: هماهنگی رویدادمحور (انتشار-اشتراک)

**زمان استفاده**: وقتی عامل‌ها باید به رویدادها واکنش نشان دهند و اتصال سست مطلوب است.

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

**مزایا:**
- ✅ اتصال سست میان عامل‌ها
- ✅ افزودن عامل‌های جدید آسان است (فقط اشتراک کنید)
- ✅ پردازش ناهمگام
- ✅ تاب‌آور (ماندگاری پیام)

**محدودیت‌ها:**
- ⚠️ سازگاری نهایی
- ⚠️ اشکال‌زدایی پیچیده
- ⚠️ چالش‌های ترتیب پیام‌ها

**نمونه‌های کاربرد:**
- سامانه‌های پایش بلادرنگ (هشدارها، داشبوردها، گزارش‌ها)
- اعلان‌های چندکاناله (ایمیل، SMS، اعلان فوری، Slack)
- خطوط لولهٔ پردازش داده (چندین مصرف‌کننده برای دادهٔ یکسان)

---

### الگوی ۵: هماهنگی مبتنی بر اجماع (رأی‌گیری/حد نصاب)

**زمان استفاده**: وقتی پیش از ادامه، به توافق چند عامل نیاز است.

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

**مزایا:**
- ✅ دقت بیشتر (چندین دیدگاه)
- ✅ مقاوم در برابر خطا (قابل‌قبول بودن خطای اقلیت)
- ✅ تضمین کیفیتِ تعبیه‌شده

**محدودیت‌ها:**
- ❌ پرهزینه (چندین فراخوانی مدل)
- ❌ کندتر (انتظار برای همهٔ عامل‌ها)
- ⚠️ نیاز به حل تعارض

**نمونه‌های کاربرد:**
- تعدیل محتوا (چندین مدل محتوا را بازبینی می‌کنند)
- بازبینی کد (چندین ابزار تحلیل ایستا/تحلیل‌گرها)
- تشخیص پزشکی (چندین مدل هوش مصنوعی، اعتبارسنجی متخصص)

---

## نمای کلی معماری

### سامانهٔ چندعاملی کامل در Azure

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

**اجزای اصلی:**

| جزء | کارکرد | سرویس Azure |
|-----------|---------|---------------|
| **درگاه API** | نقطهٔ ورود، محدودسازی نرخ، احراز هویت | API Management |
| **ارکستراتور** | جریان‌های کاری عامل‌ها را هماهنگ می‌کند | Container Apps |
| **صف پیام** | ارتباط ناهمگام | Service Bus / Event Hubs |
| **عامل‌ها** | کارگرهای تخصصی هوش مصنوعی | Container Apps / Functions |
| **مخزن وضعیت** | وضعیت مشترک، پیگیری وظایف | Cosmos DB |
| **ذخیره‌سازی مصنوعات** | اسناد، نتایج، گزارش‌ها | Blob Storage |
| **پایش** | ردیابی توزیع‌شده، گزارش‌ها | Application Insights |

صف‌های Service Bus/موضوع‌ها و Event Hubs سرویس‌های متفاوتی با مدل‌های متفاوت تحویل و/مصرف هستند؛ Event Hubs جایگزین مستقیمی برای کد کارگر Service Bus در ادامه نیست. موازی‌سازی، پیام‌های پایدار و رأی‌گیری مدل به‌تنهایی تاب‌آوری در برابر خطا یا دقت بیشتر را تضمین نمی‌کنند.

---

## پیش‌نیازها

### ابزارهای موردنیاز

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

### الزامات Azure

- اشتراک فعال Azure
- مجوز ایجاد موارد زیر:
  - Container Apps
  - فضاهای نام Service Bus
  - حساب‌های Cosmos DB
  - حساب‌های ذخیره‌سازی
  - Application Insights

### پیش‌نیازهای دانشی

باید این موارد را گذرانده باشید:
- [مدیریت پیکربندی](../chapter-03-configuration/configuration.md)
- [احراز هویت و امنیت](../chapter-03-configuration/authsecurity.md)
- [نمونهٔ ریزخدمات](../../../../examples/microservices)

---

## راهنمای پیاده‌سازی

> **قطعه‌های طراحی، نه یک آزمایشگاه آمادهٔ استقرار:** درخت پروژه و `File:` برچسب‌های زیر، فایل‌هایی را توصیف می‌کنند که باید در پروژهٔ خودتان ایجاد کنید؛ این مخزن شامل یک `multi-agent-system` برنامهٔ کامل نیست. موارد غایب شامل الگوهای پارامترهای main، محیط Container Apps،/مخزن کانتینر، Dockerfileها و قفل وابستگی‌ها، تنظیمات پایگاه داده و کانتینر/Cosmos، استقرارهای مدل، پیکربندی هویت و نقش، قواعد مقیاس‌پذیری و کارگرهای موازی/برای صف‌ها هستند. انتظار نداشته باشید این فایل‌ها/ایجاد شوند یا قطعه‌کدها بدون تغییر/مستقر شوند. برای یک نقطهٔ شروع اجرایی، دورهٔ `azd init` مبانی چندعاملی را `azd up` کامل کنید. [مبانی چندعاملی](../chapter-05-multi-agent/multi-agent-basics.md).

**فرض‌های زمان اجرا:** Python 3.10+، `azure-servicebus`, `azure-cosmos`, `openai`، Flask و (برای پایش) `azure-monitor-opentelemetry`؛ مسیر import مربوط به Python را در تصویر هر سرویس قرار دهید. کانتینر Cosmos `shared` باید از قبل با کلید پارتیشن `agent-state/tasks` ایجاد شده باشد. اتصال مبتنی بر کلید این قطعه‌ها را ساده می‌کند، اما توصیهٔ تولیدی نیست: هویت‌های مدیریت‌شده با دامنهٔ محدود برای Service Bus را ترجیح دهید `/id`Cosmos/نقش‌های صفحهٔ دادهٔ OpenAI. کلیدها را در خروجی‌ها یا گزارش‌ها افشا نکنید./نقش‌های صفحهٔ دادهٔ OpenAI. کلیدها را در خروجی‌ها یا گزارش‌ها افشا نکنید.

تحویل Service Bus **حداقل یک‌بار**. ثبت idempotency را برای هر وظیفه ماندگار کنید **و مرحله**, از هم‌روندی خوش‌بینانه استفاده کنید (ETagها) برای خواندن/تغییر/و نوشتن وضعیت، و در پردازش‌های طولانی قفل پیام را تمدید کنید. مدیر وضعیت سادهٔ زیر فقط ترتیبی است و این تضمین‌های تولیدی را پیاده‌سازی نمی‌کند.

### ساختار پروژه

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

## درس ۱: الگوی هماهنگی ترتیبی

### پیاده‌سازی: خط لولهٔ تولید محتوا

یک خط لولهٔ ترتیبی طراحی می‌کنیم: پژوهش → نگارش → ویرایش. انتشار در این نمونه گنجانده نشده است.

### ۱. پیکربندی AZD

**فایل: `azure.yaml`**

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

### ۲. زیرساخت: Service Bus برای هماهنگی

**فایل: `infra/core/servicebus.bicep`**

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

### ۳. مدیر وضعیت مشترک

**فایل: `src/shared/state_manager.py`**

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

### ۴. سرویس ارکستراتور

**فایل: `src/orchestrator/app.py`**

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

### ۵. عامل پژوهشگر

**فایل: `src/agents/research/app.py`**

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

### ۶. عامل نویسنده

**فایل: `src/agents/writer/app.py`**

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

### ۷. عامل ویراستار

**فایل: `src/agents/editor/app.py`**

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

### ۸. استقرار و آزمون

این فرمان‌ها را اجرا کنید **فقط پس از پیاده‌سازی فایل‌های پروژهٔ غایب**. راه‌اندازی تعاملی عامل Foundry جریان کاری جداگانه‌ای است؛ این طراحی Service Bus را ایجاد نمی‌کند.

```bash
# In your completed custom project
azd up

# Alternative in a SEPARATE empty folder (GA bundle workflow requires azd >= 1.37.0)
azd ext install microsoft.foundry
azd ai agent init
azd up
```

> برای [فرمان‌های AZD AI CLI](../chapter-08-production/production-ai-practices.md#azd-ai-cli-commands-and-extensions) و دیدن همهٔ `azd ai` پرچم‌ها و گزینه‌ها، مراجعه کنید.

```bash
# Get orchestrator URL
ORCHESTRATOR_URL=$(azd env get-values | grep ORCHESTRATOR_URL | cut -d '=' -f2 | tr -d '"')

# Create content
curl -X POST $ORCHESTRATOR_URL/create-content \
  -H "Content-Type: application/json" \
  -d '{"topic": "The Future of AI in Healthcare"}'
```

**✅ خروجی مورد انتظار:**
```json
{
  "task_id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
  "status": "started",
  "workflow": "sequential",
  "steps": ["research", "write", "edit"],
  "message": "Content creation pipeline initiated"
}
```

**پیشرفت وظیفه را بررسی کنید:**
```bash
TASK_ID="a1b2c3d4-e5f6-7890-abcd-ef1234567890"
curl $ORCHESTRATOR_URL/task/$TASK_ID
```

**✅ خروجی مورد انتظار (تکمیل‌شده):**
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

## درس ۲: الگوی هماهنگی موازی

### پیاده‌سازی: تجمیع‌گر پژوهش از چند منبع

یک سامانهٔ موازی می‌سازیم که هم‌زمان از چندین منبع اطلاعات گردآوری می‌کند.

### ارکستراتور موازی

**فایل: `src/orchestrator/parallel_workflow.py`**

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

### منطق تجمیع

**فایل: `src/agents/aggregator/app.py`**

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

**مزایای الگوی موازی:**
- ⚡ **تأخیر بالقوه کمتر** (محدود به کندترین کارگر به‌علاوهٔ سربار هماهنگی)
- 🔄 **امکان پشتیبانی از نتایج ناقص** با مهلت‌های صریح و سیاست مدیریت خطا (که در تجمیع‌گر پایه پیاده‌سازی نشده است)
- 📈 **مقیاس‌پذیر** (به‌سادگی عامل‌های بیشتری اضافه کنید)

---

## تمرین‌های عملی

### تمرین ۱: افزودن مدیریت مهلت زمانی ⭐⭐ (متوسط)

**هدف**: منطق مهلت زمانی را پیاده‌سازی کنید تا تجمیع‌گر برای عامل‌های کند تا ابد منتظر نماند.

**نقطهٔ شروع:** این شبیه‌سازی مهلت محلی را پیش از یکپارچه‌سازی در کارگر صف اجرا کنید. مهلت زمانی‌ای که فقط هنگام رسیدن پیام دیگری بررسی شود، اگر کارگر غایب هیچ پیامی نفرستد هرگز فعال نمی‌شود.

**مراحل**:

1. **ردیابی مهلت زمانی را به تجمیع‌گر اضافه کنید:**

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

2. **خروجی مورد انتظار:**

```text
{'completed_agents': 3, 'timed_out': True}
```

3. **یکپارچه‌سازی با سامانهٔ صف (وظیفهٔ طراحی):** هنگام ایجاد وظیفه، مهلت اعزام و عامل‌های مورد انتظار را ذخیره کنید؛ یک بررسی دوره‌ای مهلت را مستقل از نتایج ورودی اجرا کنید؛ نتایج ناقص را به‌صورت اتمی نهایی کنید و پیام‌های دیررس یا تکراری را برای وظایف نهایی‌شده نادیده بگیرید. مهلت محلی کارگرهای راه‌دور را لغو نمی‌کند./فقط برای پروژهٔ پیاده‌سازی‌شدهٔ خودتان:

فقط برای پروژهٔ پیاده‌سازی‌شدهٔ خودتان:

```bash
azd deploy aggregator

# Submit task
curl -X POST $ORCHESTRATOR_URL/research-parallel \
  -H "Content-Type: application/json" \
  -d '{"query": "AI safety research"}'

# Check results after 30 seconds
curl $ORCHESTRATOR_URL/task/$TASK_ID
```

**✅ معیارهای موفقیت:**
- ✅ آزمون محلی پس از مهلت یک‌ثانیه‌ای خود بازمی‌گردد، حتی اگر کار یک عامل کامل نشده باشد
- ✅ پاسخ نشان می‌دهد که نتایج ناقص هستند (`"timed_out": true`)
- ✅ نتایج موجود بازگردانده می‌شوند (۳ مورد از ۴ عامل)

**زمان**: ۲۰ تا ۲۵ دقیقه

---

### تمرین ۲: پیاده‌سازی منطق تلاش مجدد ⭐⭐⭐ (پیشرفته)

**هدف**: پیش از انصراف، وظایف ناموفق عامل‌ها را به‌طور خودکار دوباره اجرا کنید.

**مراحل**:

1. **به‌جای قرار دادن شمارنده‌های سفارشی تلاش مجدد در صف، از شمارش تحویل Service Bus استفاده کنید:**

```python
import json
import time
# Integration fragment: use a live peek-lock ServiceBusReceiver.
# Set queue maxDeliveryCount to 4 for one attempt + up to three retries.
```

2. **مدیریت‌گر تلاش مجدد را به عامل‌ها اضافه کنید:**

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

3. **صف پیام‌های مرده را پایش کنید:**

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

**✅ معیارهای موفقیت:**
- ✅ وظایف ناموفق به‌طور خودکار دوباره اجرا می‌شوند (تا ۳ بار)
- ✅ فاصلهٔ نمایی میان تلاش‌های مجدد (۵، ۱۰، ۲۰ ثانیه)، و در صورت نیاز تمدید قفل پیام
- ✅ پس از رسیدن به حداکثر تلاش مجدد، پیام‌ها به صف پیام‌های مرده می‌روند
- ✅ پیام‌های مرده را می‌توان بررسی کرد؛ بازپخش به جریان کاری بازیابیِ idempotent جداگانه نیاز دارد

**زمان**: ۳۰ تا ۴۰ دقیقه

---

### تمرین ۳: پیاده‌سازی مدارشکن ⭐⭐⭐ (پیشرفته)

**هدف**: با متوقف کردن درخواست‌ها به عامل‌های دچار خطا، از گسترش زنجیره‌ای خطا جلوگیری کنید.

**مراحل**:

1. **یک کلاس مدارشکن ایجاد کنید:**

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

2. **آن را برای فراخوانی‌های عامل به‌کار بگیرید:**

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

این مدار از **عملیات ارسال** محافظت می‌کند، نه از تکمیل کار توسط عامل دوردست: قرار دادن موفقیت‌آمیز یک پیام در صف، چیزی دربارهٔ زنده‌بودن یک عامل نمی‌گوید. `send_message` تابع ارسالِ برنامهٔ شماست. برای مدارهای اجرایی، شکست‌ها/مهلت‌های زمانیِ مشاهده‌شدهٔ وظایف را به یک هماهنگ‌کنندهٔ پایدار ارسال کنید. این کلاسِ درون‌حافظه‌ای یک نمونهٔ نمایشی تک‌رشته‌ای است، نه یک مدارشکن توزیع‌شده.

۳. **مدارشکن را به‌صورت محلی آزمایش کنید:**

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

**✅ معیارهای موفقیت:**
- ✅ پس از ۵ شکست، مدار باز می‌شود (درخواست‌ها را رد می‌کند)
- ✅ پس از ۶۰ ثانیه، مدار نیمه‌باز می‌شود (بازیابی را آزمایش می‌کند)
- ✅ عامل‌های دیگر به کار عادی خود ادامه می‌دهند
- ✅ با بازیابی عامل، مدار به‌طور خودکار بسته می‌شود

**زمان**: ۴۰-۵۰ دقیقه

---

## پایش و اشکال‌زدایی

### ردیابی توزیع‌شده با Application Insights

**فایل: `src/shared/tracing.py`**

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

### پرس‌وجوهای Application Insights

**ردیابی گردش‌کارهای چندعاملی:**

```kusto
// Trace complete workflow for a task
traces
| where customDimensions.task_id == "a1b2c3d4-..."
| project timestamp, message, customDimensions.agent, customDimensions.operation
| order by timestamp asc
```

**مقایسهٔ عملکرد عامل‌ها:**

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

**تحلیل شکست‌ها:**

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

## تحلیل هزینه

### هزینه‌های سامانهٔ چندعاملی (برآورد ماهانه)

صرفاً ارقام نمونه برای برنامه‌ریزی هستند و قیمت قطعی نیستند: مجموع زیر **$240-565/month** است. نرخ‌های فعلی منطقه‌ای، ساعات نمونه‌های فعال/بیکار، ترکیب توکن‌های ورودی/خروجی، فضای ذخیره‌سازی و تله‌متری را بررسی کنید. در مدل بدون‌سرور حداقل ظرفیتِ تأمین‌شده وجود ندارد، اما همچنان هزینهٔ درخواست‌ها و فضای ذخیره‌سازی محاسبه می‌شود.

| مؤلفه | پیکربندی | هزینه |
|-----------|--------------|------|
| **هماهنگ‌کننده** | ۱ Container App (1 vCPU, 2GB) | $30-50 |
| **۴ عامل** | ۴ Container Apps (0.5 vCPU, 1GB هرکدام) | $60-120 |
| **Service Bus** | ردهٔ استاندارد، 10M پیام | $10-20 |
| **Cosmos DB** | بدون‌سرور، 5GB فضای ذخیره‌سازی، 1M RUs | $25-50 |
| **Blob Storage** | 10GB فضای ذخیره‌سازی، 100K عملیات | $5-10 |
| **Application Insights** | 5GB دادهٔ ورودی | $10-15 |
| **مدل‌های Microsoft Foundry** | gpt-4.1، 10M توکن | $100-300 |
| **مجموع** | | **$240-565/month** |

### راهبردهای بهینه‌سازی هزینه

۱. **در صورت امکان از مدل بدون‌سرور استفاده کنید:**
   ```bicep
   // Cosmos DB serverless (no minimum cost)
   properties: {
     databaseAccountOfferType: 'Standard'
     capabilities: [{ name: 'EnableServerless' }]
   }
   ```

۲. **هنگام بی‌کاری، تعداد نمونه‌های عامل‌ها را به صفر برسانید:**
   ```bicep
   scale: {
     minReplicas: 0  // Requires a Service Bus/KEDA scale rule to wake workers
     maxReplicas: 10
   }
   ```

۳. **برای Service Bus از دسته‌بندی استفاده کنید:**
   ```python
   # Send messages in batches (cheaper)
   sender.send_messages([message1, message2, message3])
   ```

۴. **نتایج پراستفاده را ذخیرهٔ موقت کنید:**
   ```python
   # Use Azure Cache for Redis
   if cache.exists(query_hash):
       return cache.get(query_hash)
   ```

---

## بهترین شیوه‌ها

### ✅ انجام دهید:

۱. **از عملیات idempotent استفاده کنید**
   ```python
   # Pseudocode: implement a durable, atomic per-step deduplication claim.
   def process_task(task_id):
       raise NotImplementedError("Claim (task_id, step) atomically, execute, persist outcome")
   ```

۲. **ثبت گزارش جامع را پیاده‌سازی کنید**
   ```python
   logger.info(f"Agent: {agent_name}, Task: {task_id}, Action: {action}")
   ```

۳. **از شناسه‌های همبستگی استفاده کنید**
   ```python
   # Pass task_id through entire workflow
   message_data = {
       'task_id': task_id,  # Correlation ID
       'timestamp': datetime.utcnow().isoformat()
   }
   ```

۴. **TTL پیام (مدت‌زمان زنده‌بودن) را تنظیم کنید**
   ```bicep
   properties: {
     defaultMessageTimeToLive: 'PT1H'  // 1 hour max
   }
   ```

۵. **صف‌های نامهٔ مرده را پایش کنید**
   ```python
   # Regular monitoring of failed messages
   monitor_dead_letters()
   ```

### ❌ انجام ندهید:

۱. **وابستگی‌های دوری ایجاد نکنید**
   ```python
   # ❌ BAD: Agent A → Agent B → Agent A (infinite loop)
   # ✅ GOOD: Define clear directed acyclic graph (DAG)
   ```

۲. **رشته‌های اجرایی عامل را مسدود نکنید**
   ```python
   # ❌ BAD: Synchronous wait
   while not task_complete:
       time.sleep(1)
   
   # ✅ GOOD: Use message queue callbacks
   ```

۳. **شکست‌های جزئی را نادیده نگیرید**
   ```python
   # ❌ BAD: Fail entire workflow if one agent fails
   # ✅ GOOD: Return partial results with error indicators
   ```

۴. **از تلاش‌های مجدد بی‌نهایت استفاده نکنید**
   ```python
   # ❌ BAD: retry forever
   # ✅ GOOD: max_retries = 3, then dead letter
   ```

---

## راهنمای عیب‌یابی

### مشکل: پیام‌ها در صف گیر کرده‌اند

**نشانه‌ها:**
- پیام‌ها در صف انباشته می‌شوند
- عامل‌ها پردازش نمی‌کنند
- وضعیت وظیفه روی «در انتظار» گیر می‌کند

**تشخیص:**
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

**راه‌حل‌ها:**

۱. **تعداد نمونه‌های عامل را افزایش دهید:**
   ```bash
   az containerapp update \
     --resource-group "$RG_NAME" \
     --name research-agent \
     --min-replicas 3 \
     --max-replicas 10
   ```

۲. **صف نامهٔ مرده را بررسی کنید:**
   ```bash
   az servicebus queue show \
     --resource-group "$RG_NAME" \
     --namespace-name mybus \
     --name research-tasks \
     --query "countDetails.deadLetterMessageCount"
   ```

---

### مشکل: مهلت زمانی وظیفه تمام می‌شود/هرگز تکمیل نمی‌شود

**نشانه‌ها:**
- وضعیت وظیفه روی «در حال اجرا» می‌ماند
- بعضی عامل‌ها کار را تکمیل می‌کنند و بعضی نه
- هیچ پیام خطایی وجود ندارد

**تشخیص:**
```bash
# Check task state
curl $ORCHESTRATOR_URL/task/$TASK_ID

# Check Application Insights
# Run query: traces | where customDimensions.task_id == "..."
```

**راه‌حل‌ها:**

۱. **مهلت زمانی را در تجمیع‌کننده پیاده‌سازی کنید (تمرین ۱)**

۲. **با استفاده از Azure Monitor، وجود شکست عامل‌ها را بررسی کنید:**
   ```bash
   # View logs via azd monitor
   azd monitor --logs
   
   # Or use Azure CLI to check specific container app logs
   az containerapp logs show --name <agent-name> --resource-group $RG_NAME --follow | grep "ERROR\|FAIL"
   ```

۳. **بررسی کنید که همهٔ عامل‌ها در حال اجرا باشند:**
   ```bash
   az containerapp list \
     --resource-group rg-agents \
     --query "[].{name:name, status:properties.runningStatus}"
   ```

---

## اطلاعات بیشتر

### مستندات رسمی
- [Azure Service Bus](https://learn.microsoft.com/azure/service-bus-messaging/service-bus-messaging-overview)
- [Cosmos DB](https://learn.microsoft.com/azure/cosmos-db/introduction)
- [Container Apps DAPR](https://learn.microsoft.com/azure/container-apps/dapr-overview)
- [الگوهای هماهنگ‌سازی عامل هوش مصنوعی](https://learn.microsoft.com/azure/architecture/ai-ml/guide/ai-agent-design-patterns)

### گام‌های بعدی در این دوره
- ← قبلی: [برنامه‌ریزی ظرفیت](capacity-planning.md)
- → بعدی: [انتخاب SKU](sku-selection.md)
- 🏠 [صفحهٔ اصلی دوره](../../README.md)

### نمونه‌های مرتبط
- [نمونهٔ ریزخدمات](../../../../examples/microservices) - الگوهای ارتباط سرویس‌ها
- [نمونهٔ مدل‌های Microsoft Foundry](../../../../examples/azure-openai-chat) - یکپارچه‌سازی هوش مصنوعی

---

## خلاصه

**آموخته‌اید:**
- ✅ پنج الگوی هماهنگی (ترتیبی، موازی، سلسله‌مراتبی، رویدادمحور، اجماع)
- ✅ معماری چندعاملی در Azure (Service Bus، Cosmos DB، Container Apps)
- ✅ مدیریت وضعیت میان عامل‌های توزیع‌شده
- ✅ مدیریت مهلت زمانی، تلاش مجدد و مدارشکن‌ها
- ✅ پایش و اشکال‌زدایی سامانه‌های توزیع‌شده
- ✅ راهبردهای بهینه‌سازی هزینه

**نکات کلیدی:**
۱. **الگوی مناسب را انتخاب کنید** - ترتیبی برای گردش‌کارهای مرتب، موازی برای سرعت، رویدادمحور برای انعطاف‌پذیری
۲. **وضعیت را با دقت مدیریت کنید** - برای وضعیت مشترک از Cosmos DB یا نمونه‌های مشابه استفاده کنید
۳. **شکست‌ها را به‌درستی مدیریت کنید** - مهلت‌های زمانی، تلاش مجدد، مدارشکن‌ها، صف‌های نامهٔ مرده
۴. **همه‌چیز را پایش کنید** - ردیابی توزیع‌شده برای اشکال‌زدایی ضروری است
۵. **هزینه‌ها را بهینه کنید** - تعداد نمونه‌ها را به صفر برسانید، از مدل بدون‌سرور استفاده کنید و ذخیره‌سازی موقت را پیاده‌سازی کنید

**گام‌های بعدی:**
۱. تمرین‌های عملی را کامل کنید
۲. برای مورد کاربردی خود یک سامانهٔ چندعاملی بسازید
۳. برای بهینه‌سازی عملکرد و هزینه، [انتخاب SKU](sku-selection.md) را مطالعه کنید

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->