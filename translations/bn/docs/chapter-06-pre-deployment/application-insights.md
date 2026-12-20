# AZD-এর সঙ্গে Application Insights ইন্টিগ্রেশন

⏱️ **আনুমানিক সময়**: ৪০–৫০ মিনিট | 💰 **খরচের প্রভাব**: ~$5-15/মাস | ⭐ **জটিলতা**: মধ্যবর্তী

**📚 শেখার পথ:**
- ← আগের: [প্রি-ফ্লাইট পরীক্ষা](preflight-checks.md) - স্থাপনের আগে যাচাইকরণ
- 🎯 **আপনি এখানে আছেন**: Application Insights ইন্টিগ্রেশন (মনিটরিং, টেলিমেট্রি, ডিবাগিং)
- → পরবর্তী: [স্থাপন নির্দেশিকা](../chapter-04-infrastructure/deployment-guide.md) - Azure-এ স্থাপন
- 🏠 [কোর্সের শুরু](../../README.md)

---

## আপনি যা শিখবেন

এই পাঠ সম্পন্ন করলে আপনি:
- ঘোষণা করতে পারবেন **Application Insights** AZD অবকাঠামোতে এবং SDK ইনস্ট্রুমেন্টেশন কনফিগার করতে পারবেন
- কনফিগার করতে পারবেন **বিতরণকৃত ট্রেসিং** মাইক্রোসার্ভিসের জন্য
- বাস্তবায়ন করতে পারবেন **কাস্টম টেলিমেট্রি** (মেট্রিক, ইভেন্ট, নির্ভরতা)
- সেট আপ করতে পারবেন **লাইভ মেট্রিক** রিয়েল-টাইম মনিটরিংয়ের জন্য
- তৈরি করতে পারবেন **সতর্কতা ও ড্যাশবোর্ড** AZD স্থাপন থেকে
- টেলিমেট্রি কোয়েরি ব্যবহার করে **টেলিমেট্রি কোয়েরি**
- অপ্টিমাইজ করতে পারবেন **খরচ ও স্যাম্পলিং** কৌশল
- মনিটর করতে পারবেন **AI/LLM অ্যাপ্লিকেশন** (টোকেন, ল্যাটেন্সি, খরচ)

## AZD-এর সঙ্গে Application Insights কেন গুরুত্বপূর্ণ

### চ্যালেঞ্জ: প্রোডাকশন পর্যবেক্ষণযোগ্যতা

**Application Insights ছাড়া:**
```
❌ No visibility into production behavior
❌ Manual log aggregation across services
❌ Reactive debugging (wait for customer complaints)
❌ No performance metrics
❌ Cannot trace requests across services
❌ Unknown failure rates and bottlenecks
```

**Application Insights + AZD-এর সঙ্গে:**
```
✅ Automatic telemetry collection
✅ Centralized logs from all services
✅ Proactive issue detection
✅ End-to-end request tracing
✅ Performance metrics and insights
✅ Real-time dashboards
✅ AZD provisions the monitoring declared in your templates
```

**উপমা**: Application Insights আপনার অ্যাপ্লিকেশনের জন্য একটি “ব্ল্যাক বক্স” ফ্লাইট রেকর্ডার ও ককপিট ড্যাশবোর্ডের মতো। রিয়েল-টাইমে কী ঘটছে সব দেখতে পারবেন এবং যেকোনো ঘটনার পুনরাবৃত্তি করে দেখতে পারবেন।

---

## আর্কিটেকচারের সারসংক্ষেপ

### AZD আর্কিটেকচারে Application Insights

```mermaid
graph TB
    User[User/Client]
    App1[Container App 1<br/>API Gateway]
    App2[Container App 2<br/>Product Service]
    App3[Container App 3<br/>Order Service]
    
    AppInsights[Application Insights<br/>Telemetry Hub]
    LogAnalytics[(Log Analytics<br/>Workspace)]
    
    Portal[Azure Portal<br/>Dashboards & Alerts]
    Query[Kusto Queries<br/>Custom Analysis]
    
    User --> App1
    App1 --> App2
    App2 --> App3
    
    App1 -.->|Auto-instrumentation| AppInsights
    App2 -.->|Auto-instrumentation| AppInsights
    App3 -.->|Auto-instrumentation| AppInsights
    
    AppInsights --> LogAnalytics
    LogAnalytics --> Portal
    LogAnalytics --> Query
    
    style AppInsights fill:#9C27B0,stroke:#7B1FA2,stroke-width:3px,color:#fff
    style LogAnalytics fill:#4CAF50,stroke:#388E3C,stroke-width:3px,color:#fff
```

### যা স্বয়ংক্রিয়ভাবে মনিটর করা হয়

সমর্থিত অটো-ইনস্ট্রুমেন্টেশন অনুরোধ ধারণ করে/ইনস্ট্রুমেন্ট করা লাইব্রেরির নির্ভরতাও ধারণ করে। কাস্টম ইভেন্ট ও মেট্রিকের জন্য অ্যাপ্লিকেশন কোড প্রয়োজন; প্রাপ্যতা পরীক্ষা আলাদাভাবে কনফিগার করতে হয়। শুধু রিসোর্সটি আছে বলেই নিচের প্রতিটি সারির তথ্য সংগ্রহ করা হয় না।

| টেলিমেট্রির ধরন | যা ধারণ করে | ব্যবহারের ক্ষেত্র |
|----------------|------------------|----------|
| **অনুরোধ** | HTTP অনুরোধ, স্ট্যাটাস কোড, সময়কাল | API পারফরম্যান্স মনিটরিং |
| **নির্ভরতা** | বাহ্যিক কল (DB, API, স্টোরেজ) | বটলনেক শনাক্তকরণ |
| **ব্যতিক্রম** | স্ট্যাক ট্রেসসহ সামলানো হয়নি এমন ত্রুটি | ব্যর্থতা ডিবাগ করা |
| **কাস্টম ইভেন্ট** | ব্যবসায়িক ইভেন্ট (সাইন-আপ, কেনাকাটা) | বিশ্লেষণ ও ফানেল |
| **মেট্রিক** | পারফরম্যান্স কাউন্টার, কাস্টম মেট্রিক | সক্ষমতা পরিকল্পনা |
| **ট্রেস** | গুরুত্বের মাত্রাসহ লগ বার্তা | ডিবাগিং ও অডিট |
| **প্রাপ্যতা** | আপটাইম ও প্রতিক্রিয়া-সময়ের পরীক্ষা | SLA মনিটরিং |

---

## পূর্বশর্ত

### প্রয়োজনীয় টুল

```bash
# Verify Azure Developer CLI
azd version
# Command reference baseline: azd 1.37.2

# Verify Azure CLI
az --version
# ✅ Expected: azure-cli 2.50.0 or higher
```

### Azure-এর প্রয়োজনীয়তা

- সক্রিয় Azure সাবস্ক্রিপশন
- তৈরির অনুমতি:
  - Application Insights রিসোর্স
  - Log Analytics ওয়ার্কস্পেস
  - Container Apps
  - রিসোর্স গ্রুপ

### পূর্বজ্ঞান

আপনার এগুলো সম্পন্ন করা উচিত:
- [AZD-এর প্রাথমিক বিষয়](../chapter-01-foundation/azd-basics.md) - মূল AZD ধারণা
- [কনফিগারেশন](../chapter-03-configuration/configuration.md) - এনভায়রনমেন্ট সেটআপ
- [প্রথম প্রকল্প](../chapter-01-foundation/first-project.md) - প্রাথমিক স্থাপন

---

## পাঠ ১: AZD-এর সঙ্গে স্বয়ংক্রিয় Application Insights

### AZD কীভাবে Application Insights সরবরাহ করে

AZD Application Insights সরবরাহ করে **শুধু তখনই, যখন প্রকল্পের অবকাঠামোতে এটি ঘোষণা করা থাকে**. `azure.yaml` একা এটি মনিটরিং তৈরি করে না বা অ্যাপ্লিকেশন কোডে ইনস্ট্রুমেন্টেশন যোগ করে না।

> **উদাহরণের পরিধি:** এই পাঠে ইন্টিগ্রেশনের অংশ রয়েছে, এই রিপোজিটরির সম্পূর্ণ `monitored-app` প্রকল্প নয়। স্থাপনের আগে একটি মূল টেমপ্লেট ও প্যারামিটার ম্যাপিং, Container Apps এনভায়রনমেন্ট, রেজিস্ট্রি/ইমেজ ও আইডেন্টিটি কনফিগারেশন, Dockerfile এবং সার্ভিস ট্যাগ সরবরাহ করুন। পরবর্তী পাঠে বিকল্প/এক্সটেনশনের অংশ দেখানো হয়েছে, যেগুলো অপরিবর্তিতভাবে একসঙ্গে পেস্ট করা যাবে না। একটি কার্যকর [মাইক্রোসার্ভিসের উদাহরণ](../../../../examples/microservices) চালানোর উপযোগী প্রাথমিক কাঠামো দরকার হলে সেটি দিয়ে শুরু করুন।

### প্রকল্পের কাঠামো

```
monitored-app/
├── azure.yaml                     # AZD configuration
├── infra/
│   ├── main.bicep                # Main infrastructure
│   ├── core/
│   │   └── monitoring.bicep      # Application Insights + Log Analytics
│   └── app/
│       └── api.bicep             # Container App with monitoring
└── src/
    ├── app.py                    # Application with telemetry
    ├── requirements.txt
    └── Dockerfile
```

---

### ধাপ ১: AZD কনফিগার করুন (azure.yaml)

**ফাইল: `azure.yaml`**

```yaml
name: monitored-app
metadata:
  template: monitored-app@1.0.0

services:
  api:
    project: ./src
    language: python
    host: containerapp

# Monitoring must be declared in infra/ and enabled in application code.
```

এটি স্থাপনযোগ্য সার্ভিস ঘোষণা করে। পরের Bicep ও SDK কনফিগারেশন মনিটরিং সরবরাহ করে; azd নিজে থেকে এগুলো যোগ করে না।

---

### ধাপ ২: মনিটরিং অবকাঠামো (Bicep)

**ফাইল: `infra/core/monitoring.bicep`**

```bicep
param logAnalyticsName string
param applicationInsightsName string
param location string = resourceGroup().location
param tags object = {}

// Log Analytics Workspace (required for Application Insights)
resource logAnalytics 'Microsoft.OperationalInsights/workspaces@2022-10-01' = {
  name: logAnalyticsName
  location: location
  tags: tags
  properties: {
    sku: {
      name: 'PerGB2018'  // Pay-as-you-go pricing
    }
    retentionInDays: 30  // Keep logs for 30 days
    features: {
      enableLogAccessUsingOnlyResourcePermissions: true
    }
  }
}

// Application Insights
resource applicationInsights 'Microsoft.Insights/components@2020-02-02' = {
  name: applicationInsightsName
  location: location
  tags: tags
  kind: 'web'
  properties: {
    Application_Type: 'web'
    WorkspaceResourceId: logAnalytics.id
    IngestionMode: 'LogAnalytics'
    publicNetworkAccessForIngestion: 'Enabled'
    publicNetworkAccessForQuery: 'Enabled'
  }
}

// Outputs for Container Apps
output logAnalyticsWorkspaceId string = logAnalytics.id
output logAnalyticsWorkspaceName string = logAnalytics.name
output applicationInsightsConnectionString string = applicationInsights.properties.ConnectionString
output applicationInsightsInstrumentationKey string = applicationInsights.properties.InstrumentationKey
output applicationInsightsName string = applicationInsights.name
output applicationInsightsId string = applicationInsights.id
```

---

### ধাপ ৩: Container App-কে Application Insights-এর সঙ্গে সংযুক্ত করুন

**ফাইল: `infra/app/api.bicep`**

```bicep
param name string
param location string
param tags object = {}
param containerAppsEnvironmentId string
param containerImage string
param applicationInsightsConnectionString string

resource containerApp 'Microsoft.App/containerApps@2023-05-01' = {
  name: name
  location: location
  tags: tags
  properties: {
    managedEnvironmentId: containerAppsEnvironmentId
    configuration: {
      ingress: {
        external: true
        targetPort: 8000
      }
      secrets: [
        {
          name: 'appinsights-connection-string'
          value: applicationInsightsConnectionString
        }
      ]
    }
    template: {
      containers: [
        {
          name: 'api'
          image: containerImage // Supply an accessible image and registry authentication
          resources: {
            cpu: json('0.5')
            memory: '1Gi'
          }
          env: [
            {
              name: 'APPLICATIONINSIGHTS_CONNECTION_STRING'
              secretRef: 'appinsights-connection-string'
            }
            {
              name: 'APPLICATIONINSIGHTS_ENABLED'
              value: 'true'
            }
          ]
        }
      ]
    }
  }
}

output uri string = 'https://${containerApp.properties.configuration.ingress.fqdn}'
```

---

### ধাপ ৪: টেলিমেট্রিসহ অ্যাপ্লিকেশন কোড

**ফাইল: `src/app.py`**

```python
from flask import Flask, request, jsonify
from azure.monitor.opentelemetry import configure_azure_monitor
import logging
import os

app = Flask(__name__)

# Get Application Insights connection string
connection_string = os.environ.get('APPLICATIONINSIGHTS_CONNECTION_STRING')

if connection_string:
    # Azure Monitor OpenTelemetry instruments supported libraries, including Flask.
    configure_azure_monitor(
        connection_string=connection_string,
        logger_name=__name__,
        enable_live_metrics=True
    )
    logger = logging.getLogger(__name__)
    logger.setLevel(logging.INFO)
    
    print("✅ Application Insights enabled")
else:
    logger = logging.getLogger(__name__)
    logger.setLevel(logging.INFO)
    print("⚠️ Application Insights not configured")

@app.route('/health')
def health():
    logger.info('Health check endpoint called')
    return jsonify({'status': 'healthy', 'monitoring': 'enabled' if connection_string else 'disabled'})

@app.route('/api/products')
def get_products():
    logger.info('Fetching products')
    
    # In-memory fixture: this is not a database dependency call.
    products = [
        {'id': 1, 'name': 'Laptop', 'price': 999.99},
        {'id': 2, 'name': 'Mouse', 'price': 29.99},
        {'id': 3, 'name': 'Keyboard', 'price': 79.99}
    ]
    
    logger.info(f'Returned {len(products)} products')
    return jsonify(products)

@app.route('/api/error-test')
def error_test():
    """Test error tracking"""
    logger.error('Testing error tracking')
    try:
        raise ValueError('This is a test exception')
    except Exception as e:
        logger.exception('Exception occurred in error-test endpoint')
        return jsonify({'error': str(e)}), 500

@app.route('/api/slow')
def slow_endpoint():
    """Test performance tracking"""
    import time
    logger.info('Slow endpoint called')
    time.sleep(3)  # Simulate slow operation
    logger.warning('Endpoint took 3 seconds to respond')
    return jsonify({'message': 'Slow operation completed'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)
```

**ফাইল: `src/requirements.txt`**

```txt
Flask
azure-monitor-opentelemetry
gunicorn
requests
openai
```

আপনার প্রকল্পে এই নির্ভরতাগুলো সমাধান করুন, একসঙ্গে পরীক্ষা করুন এবং ফলস্বরূপ সংস্করণগুলো লক করুন। নতুন প্রকল্পে অবসরপ্রাপ্ত OpenCensus Python exporters-এর বদলে Azure Monitor OpenTelemetry ব্যবহার করা উচিত।

---

### ধাপ ৫: স্থাপন ও যাচাই

```bash
# Deploy only after completing and wiring the infrastructure fragments above
azd up

# Get app URL
APP_URL=$(azd env get-value API_URL) # Requires this output in main.bicep

# Generate telemetry
curl $APP_URL/health
curl $APP_URL/api/products
curl $APP_URL/api/error-test
curl $APP_URL/api/slow
```

**✅ প্রত্যাশিত আউটপুট:**
```json
{
  "status": "healthy",
  "monitoring": "enabled"
}
```

---

### ধাপ ৬: Azure Portal-এ টেলিমেট্রি দেখুন

```bash
# Get Application Insights details
azd env get-values | grep APPLICATIONINSIGHTS

# Open in Azure Portal
az monitor app-insights component show \
  --app $(azd env get-values | grep APPLICATIONINSIGHTS_NAME | cut -d '=' -f2 | tr -d '"') \
  --resource-group $(azd env get-values | grep AZURE_RESOURCE_GROUP | cut -d '=' -f2 | tr -d '"') \
  --query "appId" -o tsv
```

**Azure Portal → Application Insights → Transaction Search-এ যান**

আপনার দেখা উচিত:
- ✅ স্ট্যাটাস কোডসহ HTTP অনুরোধ
- ✅ অনুরোধের সময়কাল (জন্য ৩+ সেকেন্ড `/api/slow`)
- ✅ থেকে ব্যতিক্রমের বিবরণ `/api/error-test`
- ✅ কাস্টম লগ বার্তা

---

## পাঠ ২: কাস্টম টেলিমেট্রি ও ইভেন্ট

### ব্যবসায়িক ইভেন্ট ট্র্যাক করুন

ব্যবসার জন্য গুরুত্বপূর্ণ ইভেন্টে কাস্টম টেলিমেট্রি যোগ করা যাক।

**ফাইল: `src/telemetry.py`**

```python
from contextlib import contextmanager
from azure.monitor.opentelemetry import configure_azure_monitor
from opentelemetry import metrics, trace
from opentelemetry.trace import SpanKind
import logging
import os

class TelemetryClient:
    """Custom telemetry client for Application Insights"""
    
    def __init__(self, connection_string=None):
        self.connection_string = connection_string or os.environ.get('APPLICATIONINSIGHTS_CONNECTION_STRING')
        
        # Configure once per process. If app.py already calls this, keep only
        # one configure_azure_monitor call and use logger_name='telemetry'.
        if self.connection_string:
            configure_azure_monitor(
                connection_string=self.connection_string,
                logger_name=__name__,
                enable_live_metrics=True
            )
        self.logger = logging.getLogger(__name__)
        self.logger.setLevel(logging.INFO)
        self.tracer = trace.get_tracer(__name__)
        self.meter = metrics.get_meter(__name__)
        self.instruments = {}
    
    def track_event(self, event_name: str, properties: dict = None):
        """Track custom business event"""
        properties = properties or {}
        self.logger.info(
            f"CustomEvent: {event_name}",
            extra={
                # OTel log attributes become customDimensions in App Insights.
                    'event_name': event_name,
                    **properties
            }
        )
    
    def track_metric(self, metric_name: str, value: float, properties: dict = None):
        """Track custom metric"""
        properties = properties or {}
        if metric_name not in self.instruments:
            self.instruments[metric_name] = self.meter.create_histogram(metric_name)
        self.instruments[metric_name].record(value, attributes=properties)
    
    @contextmanager
    def track_dependency(self, name: str):
        """Time the real operation inside a client span; exceptions mark failure."""
        with self.tracer.start_as_current_span(name, kind=SpanKind.CLIENT) as span:
            yield span

# Global telemetry client
telemetry = TelemetryClient()
```

### কাস্টম ইভেন্ট দিয়ে অ্যাপ্লিকেশন আপডেট করুন

**ফাইল: `src/app.py` (উন্নত)**

এই রুটগুলো বিদ্যমান Flask অ্যাপ্লিকেশনে যোগ করুন; আগের হেলথ/টেস্ট রুটগুলো রেখে দিন। সংক্ষিপ্ত ব্লকটিতে স্পষ্টতার জন্য আলাদা একটি অ্যাপ দেখানো হয়েছে। টেলিমেট্রি ইনিশিয়ালাইজেশন এখন `telemetry.py`-এ আছে—দুইবার exporter ইনিশিয়ালাইজ করবেন না।

```python
from flask import Flask, request, jsonify
from telemetry import telemetry
import time
import random
import os

app = Flask(__name__)

@app.route('/api/purchase', methods=['POST'])
def purchase():
    """Track purchase event with custom telemetry"""
    data = request.get_json(silent=True) or {}
    product_id = data.get('product_id')
    quantity = data.get('quantity', 1)
    price = data.get('price', 0)
    if not isinstance(quantity, int) or quantity < 1 or \
       not isinstance(price, (int, float)) or price < 0:
        return jsonify({'error': 'quantity and price must be non-negative numbers; quantity >= 1'}), 400
    
    # Track business event
    telemetry.track_event('Purchase', {
        'product_id': product_id,
        'quantity': quantity,
        'total_amount': price * quantity,
        'user_id': request.headers.get('X-User-Id', 'anonymous')
    })
    
    # Track revenue metric
    telemetry.track_metric('Revenue', price * quantity, {
        'product_id': product_id,
        'currency': 'USD'
    })
    
    return jsonify({
        'order_id': f'ORD-{random.randint(1000, 9999)}',
        'status': 'confirmed',
        'total': price * quantity
    })

@app.route('/api/search')
def search():
    """Track search queries"""
    query = request.args.get('q', '')
    
    start_time = time.time()
    
    # Simulate search (would be real database query)
    results = [{'id': 1, 'name': f'Result for {query}'}]
    
    duration = (time.time() - start_time) * 1000  # Convert to ms
    
    # Track search event
    telemetry.track_event('Search', {
        'query': query,
        'results_count': len(results),
        'duration_ms': duration
    })
    
    # Track search performance metric
    telemetry.track_metric('SearchDuration', duration, {
        'query_length': len(query)
    })
    
    return jsonify({'results': results, 'count': len(results)})

@app.route('/api/external-call')
def external_call():
    """Track external API dependency"""
    import requests
    
    try:
        # Set an actual test endpoint; api.example.com is not a working API.
        with telemetry.track_dependency('ExternalAPI'):
            response = requests.get(os.environ['EXTERNAL_API_URL'], timeout=5)
            response.raise_for_status()
            result = response.json()
    except Exception as e:
        return jsonify({'error': 'External dependency failed'}), 502
    
    return jsonify(result)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)
```

### কাস্টম টেলিমেট্রি পরীক্ষা করুন

```bash
# Track purchase event
curl -X POST $APP_URL/api/purchase \
  -H "Content-Type: application/json" \
  -H "X-User-Id: user123" \
  -d '{"product_id": 1, "quantity": 2, "price": 29.99}'

# Track search event
curl "$APP_URL/api/search?q=laptop"

# Track external dependency
curl $APP_URL/api/external-call
```

**Azure Portal-এ দেখুন:**

Application Insights → Logs-এ যান, তারপর চালান:

```kusto
// View purchase events
traces
| where customDimensions.event_name == "Purchase"
| project 
    timestamp,
    product_id = tostring(customDimensions.product_id),
    total_amount = todouble(customDimensions.total_amount),
    user_id = tostring(customDimensions.user_id)
| order by timestamp desc

// Revenue recorded in Purchase events (not a billing ledger)
traces
| where customDimensions.event_name == "Purchase"
| summarize TotalRevenue = sum(todouble(customDimensions.total_amount)) by bin(timestamp, 1h)
| render timechart

// View search performance
traces
| where customDimensions.event_name == "Search"
| summarize 
    AvgDuration = avg(todouble(customDimensions.duration_ms)),
    SearchCount = count()
  by bin(timestamp, 5m)
| render timechart
```

---

## পাঠ ৩: মাইক্রোসার্ভিসের জন্য বিতরণকৃত ট্রেসিং

### ক্রস-সার্ভিস ট্রেসিং চালু করুন

সামঞ্জস্যপূর্ণ ইনস্ট্রুমেন্টেশন এবং W3C trace-context প্রচারের মাধ্যমে Application Insights বিভিন্ন সার্ভারজুড়ে অনুরোধের মধ্যে সম্পর্ক স্থাপন করে। শুধু কানেকশন স্ট্রিং শেয়ার করলে প্যারেন্ট-চাইল্ড স্প্যান তৈরি হয় না। নিচের আর্কিটেকচার অংশে এমন মডিউলের উল্লেখ আছে, যেগুলো আপনাকে বাস্তবায়ন করতে হবে।

**ফাইল: `infra/main.bicep`**

```bicep
targetScope = 'subscription'

param environmentName string
param location string = 'eastus'

var tags = { 'azd-env-name': environmentName }

resource rg 'Microsoft.Resources/resourceGroups@2021-04-01' = {
  name: 'rg-${environmentName}'
  location: location
  tags: tags
}

// Monitoring (shared by all services)
module monitoring './core/monitoring.bicep' = {
  name: 'monitoring'
  scope: rg
  params: {
    logAnalyticsName: 'log-${environmentName}'
    applicationInsightsName: 'appi-${environmentName}'
    location: location
    tags: tags
  }
}

// API Gateway
module apiGateway './app/api-gateway.bicep' = {
  name: 'api-gateway'
  scope: rg
  params: {
    name: 'ca-gateway-${environmentName}'
    location: location
    tags: union(tags, { 'azd-service-name': 'gateway' })
    applicationInsightsConnectionString: monitoring.outputs.applicationInsightsConnectionString
  }
}

// Product Service
module productService './app/product-service.bicep' = {
  name: 'product-service'
  scope: rg
  params: {
    name: 'ca-products-${environmentName}'
    location: location
    tags: union(tags, { 'azd-service-name': 'products' })
    applicationInsightsConnectionString: monitoring.outputs.applicationInsightsConnectionString
  }
}

// Order Service
module orderService './app/order-service.bicep' = {
  name: 'order-service'
  scope: rg
  params: {
    name: 'ca-orders-${environmentName}'
    location: location
    tags: union(tags, { 'azd-service-name': 'orders' })
    applicationInsightsConnectionString: monitoring.outputs.applicationInsightsConnectionString
  }
}

output APPLICATIONINSIGHTS_CONNECTION_STRING string = monitoring.outputs.applicationInsightsConnectionString
output GATEWAY_URL string = apiGateway.outputs.uri
```

### এন্ড-টু-এন্ড লেনদেন দেখুন

```mermaid
sequenceDiagram
    participant User
    participant Gateway as API Gateway<br/>(Trace ID: abc123)
    participant Product as Product Service<br/>(Parent ID: abc123)
    participant Order as Order Service<br/>(Parent ID: abc123)
    participant AppInsights as Application Insights
    
    User->>Gateway: POST /api/checkout
    Note over Gateway: Start Trace: abc123
    Gateway->>AppInsights: Log request (Trace ID: abc123)
    
    Gateway->>Product: GET /products/123
    Note over Product: Parent ID: abc123
    Product->>AppInsights: Log dependency call
    Product-->>Gateway: Product details
    
    Gateway->>Order: POST /orders
    Note over Order: Parent ID: abc123
    Order->>AppInsights: Log dependency call
    Order-->>Gateway: Order created
    
    Gateway-->>User: Checkout complete
    Gateway->>AppInsights: Log response (Duration: 450ms)
    
    Note over AppInsights: Correlation by Trace ID
```

**এন্ড-টু-এন্ড ট্রেসের কোয়েরি করুন:**

```kusto
// Find complete request flow
let traceId = "abc123...";  // Copy operation_Id from a request in Application Insights
dependencies
| union requests
| where operation_Id == traceId
| project 
    timestamp,
    type = itemType,
    name,
    duration,
    success,
    cloud_RoleName
| order by timestamp asc
```

---

## পাঠ ৪: লাইভ মেট্রিক ও রিয়েল-টাইম মনিটরিং

### লাইভ মেট্রিক স্ট্রিম চালু করুন

লাইভ মেট্রিক সমর্থিত ও SDK-তে সক্রিয় থাকলে প্রায় রিয়েল-টাইম টেলিমেট্রি দেয়। এটি ল্যাটেন্সির SLA নয়। উপরের Python OpenTelemetry সেটআপে এটি চালু করতে `enable_live_metrics=True`.

**লাইভ মেট্রিক দেখুন:**

```bash
# Get Application Insights resource
APPI_NAME=$(azd env get-values | grep APPLICATIONINSIGHTS_NAME | cut -d '=' -f2 | tr -d '"')

# Get resource group
RG_NAME=$(azd env get-values | grep AZURE_RESOURCE_GROUP | cut -d '=' -f2 | tr -d '"')

echo "Navigate to: Azure Portal → Resource Groups → $RG_NAME → $APPI_NAME → Live Metrics"
```

**রিয়েল-টাইমে যা দেখা যায়:**
- ✅ আগত অনুরোধের হার (অনুরোধ/সেকেন্ড)
- ✅ বহির্গামী নির্ভরতা কল
- ✅ ব্যতিক্রমের সংখ্যা
- ✅ CPU ও মেমরির ব্যবহার
- ✅ সক্রিয় সার্ভারের সংখ্যা
- ✅ নমুনা টেলিমেট্রি

### পরীক্ষার জন্য লোড তৈরি করুন

```bash
# Generate load to see live metrics
for i in {1..100}; do
  curl --silent --max-time 10 "$APP_URL/api/products"
  curl --silent --max-time 10 "$APP_URL/api/search?q=test$i"
done

# Watch live metrics in Azure Portal
# You should see request rate spike
```

---

## ব্যবহারিক অনুশীলন

### অনুশীলন ১: সতর্কতা সেট আপ করুন ⭐⭐ (মধ্যম)

**লক্ষ্য**: উচ্চ ত্রুটির হার ও ধীর প্রতিক্রিয়ার জন্য সতর্কতা তৈরি করুন।

**ধাপসমূহ:**

1. **ত্রুটির হারের জন্য সতর্কতা তৈরি করুন:**

```bash
# Get Application Insights resource ID
APPI_ID=$(az monitor app-insights component show \
  --app $APPI_NAME \
  --resource-group $RG_NAME \
  --query "id" -o tsv)

# Create metric alert for failed requests
az monitor metrics alert create \
  --name "High-Error-Rate" \
  --resource-group $RG_NAME \
  --scopes $APPI_ID \
  --condition "count requests/failed > 10" \
  --window-size 5m \
  --evaluation-frequency 1m \
  --description "Alert when failed request count exceeds 10 per 5 minutes"
```

2. **ধীর প্রতিক্রিয়ার জন্য সতর্কতা তৈরি করুন:**

```bash
az monitor metrics alert create \
  --name "Slow-Responses" \
  --resource-group $RG_NAME \
  --scopes $APPI_ID \
  --condition "avg requests/duration > 3000" \
  --window-size 5m \
  --evaluation-frequency 1m \
  --description "Alert when average response time exceeds 3 seconds"
```

3. **Bicep দিয়ে সতর্কতা তৈরি করুন (AZD-এর জন্য সুপারিশকৃত):**

**ফাইল: `infra/core/alerts.bicep`**

```bicep
param applicationInsightsId string
param actionGroupId string = ''
param location string = resourceGroup().location

// High error rate alert
resource errorRateAlert 'Microsoft.Insights/metricAlerts@2018-03-01' = {
  name: 'high-error-rate'
  location: 'global'
  properties: {
    description: 'Alert when error rate exceeds threshold'
    severity: 2
    enabled: true
    scopes: [
      applicationInsightsId
    ]
    evaluationFrequency: 'PT1M'
    windowSize: 'PT5M'
    criteria: {
      'odata.type': 'Microsoft.Azure.Monitor.SingleResourceMultipleMetricCriteria'
      allOf: [
        {
          name: 'Error rate'
          metricName: 'requests/failed'
          operator: 'GreaterThan'
          threshold: 10
          timeAggregation: 'Count'
        }
      ]
    }
    actions: actionGroupId != '' ? [
      {
        actionGroupId: actionGroupId
      }
    ] : []
  }
}

// Slow response alert
resource slowResponseAlert 'Microsoft.Insights/metricAlerts@2018-03-01' = {
  name: 'slow-responses'
  location: 'global'
  properties: {
    description: 'Alert when response time is too high'
    severity: 3
    enabled: true
    scopes: [
      applicationInsightsId
    ]
    evaluationFrequency: 'PT1M'
    windowSize: 'PT5M'
    criteria: {
      'odata.type': 'Microsoft.Azure.Monitor.SingleResourceMultipleMetricCriteria'
      allOf: [
        {
          name: 'Response duration'
          metricName: 'requests/duration'
          operator: 'GreaterThan'
          threshold: 3000
          timeAggregation: 'Average'
        }
      ]
    }
  }
}

output errorAlertId string = errorRateAlert.id
output slowResponseAlertId string = slowResponseAlert.id
```

4. **সতর্কতা পরীক্ষা করুন:**

```bash
# Generate errors
for i in {1..20}; do
  curl $APP_URL/api/error-test
done

# Generate slow responses
for i in {1..10}; do
  curl $APP_URL/api/slow
done

# Check rule configuration (not fired/resolved alert-instance history)
az monitor metrics alert list \
  --resource-group $RG_NAME \
  --query "[].{Name:name, Enabled:enabled}" \
  --output table
```

**✅ সাফল্যের মানদণ্ড:**
- ✅ সফলভাবে সতর্কতা তৈরি হয়েছে
- ✅ সীমা অতিক্রম করলে সতর্কতা সক্রিয় হয়
- ✅ Azure Portal-এ সতর্কতার ইতিহাস দেখা যায়
- ✅ AZD স্থাপনের সঙ্গে সমন্বিত

**সময়**: ২০–২৫ মিনিট

---

### অনুশীলন ২: কাস্টম ড্যাশবোর্ড তৈরি করুন ⭐⭐ (মধ্যম)

**লক্ষ্য**: অ্যাপ্লিকেশনের গুরুত্বপূর্ণ মেট্রিক দেখানো একটি ড্যাশবোর্ড তৈরি করুন।

**ধাপসমূহ:**

1. **Azure Portal দিয়ে ড্যাশবোর্ড তৈরি করুন:**

এখানে যান: Azure Portal → Dashboards → New Dashboard

2. **গুরুত্বপূর্ণ মেট্রিকের টাইল যোগ করুন:**

- অনুরোধের সংখ্যা (গত ২৪ ঘণ্টা)
- গড় প্রতিক্রিয়া-সময়
- ত্রুটির হার
- সবচেয়ে ধীর ৫টি অপারেশন
- ব্যবহারকারীদের ভৌগোলিক বণ্টন

3. **Bicep দিয়ে ড্যাশবোর্ড তৈরি করুন:**

**ফাইল: `infra/core/dashboard.bicep`**

```bicep
param dashboardName string
param applicationInsightsId string
param location string = resourceGroup().location

resource dashboard 'Microsoft.Portal/dashboards@2020-09-01-preview' = {
  name: dashboardName
  location: location
  properties: {
    lenses: [
      {
        order: 0
        parts: [
          // Request count
          {
            position: {
              x: 0
              y: 0
              rowSpan: 4
              colSpan: 6
            }
            metadata: {
              type: 'Extension/Microsoft_OperationsManagementSuite_Workspace/PartType/LogsDashboardPart'
              inputs: [
                {
                  name: 'resourceId'
                  value: applicationInsightsId
                }
                {
                  name: 'query'
                  value: '''
                    requests
                    | summarize RequestCount = count() by bin(timestamp, 1h)
                    | render timechart
                  '''
                }
              ]
            }
          }
          // Error rate
          {
            position: {
              x: 6
              y: 0
              rowSpan: 4
              colSpan: 6
            }
            metadata: {
              type: 'Extension/Microsoft_OperationsManagementSuite_Workspace/PartType/LogsDashboardPart'
              inputs: [
                {
                  name: 'resourceId'
                  value: applicationInsightsId
                }
                {
                  name: 'query'
                  value: '''
                    requests
                    | summarize 
                        Total = count(),
                        Failed = countif(success == false)
                    | extend ErrorRate = (Failed * 100.0) / Total
                    | project ErrorRate
                  '''
                }
              ]
            }
          }
        ]
      }
    ]
  }
}

output dashboardId string = dashboard.id
```

4. **ড্যাশবোর্ড স্থাপন করুন:**

```bicep
// Add to a subscription-scoped main.bicep with rg and monitoring declared
module dashboard './core/dashboard.bicep' = {
  name: 'dashboard'
  scope: rg
  params: {
    dashboardName: 'dashboard-${environmentName}'
    applicationInsightsId: monitoring.outputs.applicationInsightsId
    location: location
  }
}
```

```bash
# Deploy
azd up
```

**✅ সাফল্যের মানদণ্ড:**
- ✅ ড্যাশবোর্ডে গুরুত্বপূর্ণ মেট্রিক দেখা যায়
- ✅ Azure Portal-এর হোমে পিন করা যায়
- ✅ রিয়েল-টাইমে আপডেট হয়
- ✅ AZD দিয়ে স্থাপনযোগ্য

**সময়**: ২৫–৩০ মিনিট

---

### অনুশীলন ৩: AI মনিটর করুন/LLM অ্যাপ্লিকেশন ⭐⭐⭐ (উন্নত)

**লক্ষ্য**: Microsoft Foundry Models-এর ব্যবহার ট্র্যাক করুন (টোকেন, খরচ, ল্যাটেন্সি).

**ধাপসমূহ:**

1. **AI মনিটরিং র‍্যাপার তৈরি করুন:**

**ফাইল: `src/ai_telemetry.py`**

```python
from telemetry import telemetry
from openai import AzureOpenAI
import time

class MonitoredAzureOpenAI:
    """Microsoft Foundry Models client with automatic telemetry"""
    
    def __init__(self, api_key, endpoint, input_usd_per_million,
                 output_usd_per_million, api_version="2024-10-21"):
        self.client = AzureOpenAI(
            api_key=api_key,
            api_version=api_version,
            azure_endpoint=endpoint
        )
        self.input_rate = input_usd_per_million
        self.output_rate = output_usd_per_million
    
    def chat_completion(self, model: str, messages: list, **kwargs):
        """Track chat completion with telemetry"""
        start_time = time.time()
        
        try:
            # Call Microsoft Foundry Models
            response = self.client.chat.completions.create(
                model=model,
                messages=messages,
                **kwargs
            )
            
            duration = (time.time() - start_time) * 1000  # ms
            
            # Extract usage
            usage = response.usage
            prompt_tokens = usage.prompt_tokens
            completion_tokens = usage.completion_tokens
            total_tokens = usage.total_tokens
            
            # Approximation: supply actual deployment/region/contract rates.
            # Cached input, batch, provisioned and other charges need separate accounting.
            prompt_cost = (prompt_tokens / 1_000_000) * self.input_rate
            completion_cost = (completion_tokens / 1_000_000) * self.output_rate
            total_cost = prompt_cost + completion_cost
            
            # Track custom event
            telemetry.track_event('OpenAI_Request', {
                'model': model,
                'prompt_tokens': prompt_tokens,
                'completion_tokens': completion_tokens,
                'total_tokens': total_tokens,
                'duration_ms': duration,
                'cost_usd': total_cost,
                'success': True
            })
            
            # Track metrics
            telemetry.track_metric('OpenAI_Tokens', total_tokens, {
                'model': model,
                'type': 'total'
            })
            
            telemetry.track_metric('OpenAI_Cost', total_cost, {
                'model': model,
                'currency': 'USD'
            })
            
            telemetry.track_metric('OpenAI_Duration', duration, {
                'model': model
            })
            
            return response
            
        except Exception as e:
            duration = (time.time() - start_time) * 1000
            
            telemetry.track_event('OpenAI_Request', {
                'model': model,
                'duration_ms': duration,
                'success': False,
                'error': str(e)
            })
            
            raise
```

2. **মনিটর করা ক্লায়েন্ট ব্যবহার করুন:**

```python
from flask import Flask, request, jsonify
from ai_telemetry import MonitoredAzureOpenAI
import os

app = Flask(__name__)

# Initialize monitored OpenAI client
openai_client = MonitoredAzureOpenAI(
    api_key=os.environ['AZURE_OPENAI_API_KEY'],
    endpoint=os.environ['AZURE_OPENAI_ENDPOINT'],
    input_usd_per_million=float(os.environ['INPUT_USD_PER_MILLION']),
    output_usd_per_million=float(os.environ['OUTPUT_USD_PER_MILLION'])
)

@app.route('/api/chat', methods=['POST'])
def chat():
    data = request.json
    user_message = data.get('message')
    
    # Call with automatic monitoring
    response = openai_client.chat_completion(
        model=os.environ['AZURE_OPENAI_DEPLOYMENT'], # Deployment name, not catalog ID
        messages=[
            {'role': 'user', 'content': user_message}
        ]
    )
    
    return jsonify({
        'response': response.choices[0].message.content,
        'tokens': response.usage.total_tokens
    })
```

3. **AI মেট্রিকের কোয়েরি করুন:**

```kusto
// Total AI spend over time
traces
| where customDimensions.event_name == "OpenAI_Request"
| where tobool(customDimensions.success) == true
| summarize TotalCost = sum(todouble(customDimensions.cost_usd)) by bin(timestamp, 1h)
| render timechart

// Token usage by model
traces
| where customDimensions.event_name == "OpenAI_Request"
| summarize 
    TotalTokens = sum(toint(customDimensions.total_tokens)),
    RequestCount = count()
  by Model = tostring(customDimensions.model)

// Average latency
traces
| where customDimensions.event_name == "OpenAI_Request"
| summarize AvgDuration = avg(todouble(customDimensions.duration_ms))
| project AvgDurationSeconds = AvgDuration / 1000

// Cost per request
traces
| where customDimensions.event_name == "OpenAI_Request"
| extend Cost = todouble(customDimensions.cost_usd)
| summarize 
    TotalCost = sum(Cost),
    RequestCount = count(),
    AvgCostPerRequest = avg(Cost)
```

**✅ সাফল্যের মানদণ্ড:**
- ✅ প্রতিটি OpenAI কল স্বয়ংক্রিয়ভাবে ট্র্যাক হয়
- ✅ টোকেনের ব্যবহার ও খরচ দেখা যায়
- ✅ ল্যাটেন্সি মনিটর করা হয়
- ✅ বাজেট সতর্কতা সেট করা যায়

**সময়**: ৩৫–৪৫ মিনিট

---

## খরচ অপ্টিমাইজেশন

### স্যাম্পলিং কৌশল

টেলিমেট্রি স্যাম্পল করে খরচ নিয়ন্ত্রণ করুন:

```python
import os

# Configure before the one configure_azure_monitor() call in your process.
os.environ["OTEL_TRACES_SAMPLER"] = "microsoft.fixed_percentage"
os.environ["OTEL_TRACES_SAMPLER_ARG"] = "0.1" # 10% trace sampling
```

ট্রেস স্যাম্পলিং প্রতিটি টেলিমেট্রি বিভাগ ৯০% কমায় না। মেট্রিক ও স্বতন্ত্রভাবে তৈরি লগের জন্য আলাদা ভলিউম নিয়ন্ত্রণ দরকার। নির্বিচারে প্রোডাকশনে নিষিদ্ধ না করে পর্যবেক্ষণযোগ্যতার প্রয়োজন অনুযায়ী হার বেছে নিন।

SDK স্যাম্পলিং স্পষ্টভাবে সেট করুন; কম্পোনেন্টের `SamplingPercentage` প্রপার্টি Python OpenTelemetry স্যাম্পলার কনফিগার করার বিকল্প নয়।

### ডেটা সংরক্ষণকাল

```bicep
resource logAnalytics 'Microsoft.OperationalInsights/workspaces@2022-10-01' = {
  name: logAnalyticsName
  properties: {
    retentionInDays: 30  // Minimum (cheapest)
    // Options: 30, 31, 60, 90, 120, 180, 270, 365, 550, 730
  }
}
```

### মাসিক খরচের আনুমানিক হিসাব

| ডেটার পরিমাণ | সংরক্ষণকাল | মাসিক খরচ |
|-------------|-----------|--------------|
| ১ GB/মাস | ৩০ দিন | ~$2-5 |
| ৫ GB/মাস | ৩০ দিন | ~$10-15 |
| ১০ GB/মাস | ৯০ দিন | ~$25-40 |
| ৫০ GB/মাস | ৯০ দিন | ~$100-150 |

এই পরিসংখ্যানগুলো উদাহরণস্বরূপ, মূল্য-প্রস্তাব নয়। আপনার অঞ্চল ও চুক্তি অনুযায়ী ইনজেশন, সংরক্ষণ, সতর্কতা ও পরীক্ষার মূল্য যাচাই করুন; বিনামূল্যের সুবিধাগুলো যৌথভাবে ব্যবহৃত হয়/Azure Monitor-এর মূল্য অনুযায়ী পরিধি নির্ধারিত হয়; প্রতিটি Application Insights রিসোর্সের জন্য নিশ্চিত বিনামূল্যের SKU নয়।

---

## জ্ঞান যাচাই

### ১. প্রাথমিক ইন্টিগ্রেশন ✓

আপনার বোঝাপড়া যাচাই করুন:

- [ ] **প্রশ্ন ১**: AZD কীভাবে Application Insights সরবরাহ করে?
  - **উত্তর**: এটি প্রকল্পের Bicep-এ স্পষ্টভাবে ঘোষিত মনিটরিং রিসোর্স স্থাপন করে/Terraform টেমপ্লেট।

- [ ] **প্রশ্ন ২**: কোন এনভায়রনমেন্ট ভেরিয়েবল Application Insights সক্রিয় করে?
  - **উত্তর**: `APPLICATIONINSIGHTS_CONNECTION_STRING`

- [ ] **প্রশ্ন ৩**: টেলিমেট্রির তিনটি প্রধান ধরন কী?
  - **উত্তর**: অনুরোধ (HTTP কল), নির্ভরতা (বাহ্যিক কল), ব্যতিক্রম (ত্রুটি)

**নিজে করে যাচাই:**
```bash
# Check if Application Insights is configured
azd env get-values | grep APPLICATIONINSIGHTS

# Verify telemetry is flowing
az monitor app-insights metrics show \
  --app $APPI_NAME \
  --resource-group $RG_NAME \
  --metric "requests/count"
```

---

### ২. কাস্টম টেলিমেট্রি ✓

আপনার বোঝাপড়া যাচাই করুন:

- [ ] **প্রশ্ন ১**: কাস্টম ব্যবসায়িক ইভেন্ট কীভাবে ট্র্যাক করবেন?
  - **উত্তর**: এই পাঠের র‍্যাপারটি এর সাহায্যে কাঠামোবদ্ধ OTel লগ লেখে `event_name` অ্যাট্রিবিউট, যা এখানে কোয়েরি করা যায় `traces`; এগুলো স্বয়ংক্রিয়ভাবে `customEvents`.

- [ ] **প্রশ্ন ২**: ইভেন্ট ও মেট্রিকের মধ্যে পার্থক্য কী?
  - **উত্তর**: ইভেন্ট হলো পৃথকভাবে সংঘটিত ঘটনা, আর মেট্রিক হলো সংখ্যাসূচক পরিমাপ

- [ ] **প্রশ্ন ৩**: বিভিন্ন সার্ভারের টেলিমেট্রির মধ্যে কীভাবে সম্পর্ক স্থাপন করবেন?
  - **উত্তর**: Application Insights স্বয়ংক্রিয়ভাবে ব্যবহার করে `operation_Id` সম্পর্ক স্থাপনের জন্য

**নিজে করে যাচাই:**
```kusto
// Verify custom events
traces
| where customDimensions.event_name != ""
| summarize count() by tostring(customDimensions.event_name)
```

---

### ৩. প্রোডাকশন মনিটরিং ✓

আপনার বোঝাপড়া যাচাই করুন:

- [ ] **প্রশ্ন ১**: স্যাম্পলিং কী এবং কেন এটি ব্যবহার করবেন?
  - **উত্তর**: স্যাম্পলিং ডেটার পরিমাণ কমায় (ও খরচ) টেলিমেট্রির কেবল একটি অংশ ধারণ করে

- [ ] **প্রশ্ন ২**: কীভাবে সতর্কতা সেট আপ করবেন?
  - **উত্তর**: Application Insights মেট্রিকের ভিত্তিতে Bicep বা Azure Portal-এ মেট্রিক সতর্কতা ব্যবহার করুন

- [ ] **প্রশ্ন ৩**: Log Analytics ও Application Insights-এর মধ্যে পার্থক্য কী?
  - **উত্তর**: Application Insights ডেটা Log Analytics ওয়ার্কস্পেসে সংরক্ষণ করে; App Insights অ্যাপ্লিকেশন-নির্দিষ্ট ভিউ দেয়

**নিজে করে যাচাই:**
```bash
# Check the sampler configured for the running application, not only the ARM component.
az containerapp show --name "$APP_NAME" --resource-group "$RG_NAME" \
  --query "properties.template.containers[].env[?starts_with(name, 'OTEL_TRACES_SAMPLER')]"
```

---

## সেরা অনুশীলন

### ✅ করুন:

1. **করিলেশন ID ব্যবহার করুন**
   ```python
   logger.info('Processing order', extra={
           'order_id': order_id,
           'user_id': user_id
   })
   ```

2. **গুরুত্বপূর্ণ মেট্রিকের জন্য সতর্কতা সেট আপ করুন**
   ```bicep
   // Error rate, slow responses, availability
   ```

3. **কাঠামোবদ্ধ লগিং ব্যবহার করুন**
   ```python
   # ✅ GOOD: Structured
   logger.info('User signup', extra={'user_id': 'pseudonymous-id'})
   
   # ❌ BAD: Unstructured
   logger.info(f'User 123 signed up')
   ```

4. **নির্ভরতা মনিটর করুন**
   ```python
   # Automatically track database calls, HTTP requests, etc.
   ```

5. **স্থাপনের সময় Live Metrics ব্যবহার করুন**

### ❌ করবেন না:

1. **সংবেদনশীল ডেটা লগ করবেন না**
   ```python
   # ❌ BAD
   logger.info(f'Login: {username}:{password}')
   
   # ✅ GOOD
   logger.info('Login attempt', extra={'result': 'failed'})
   ```

2. **ভলিউম ও ডায়াগনস্টিকের প্রয়োজন না মেপে স্যাম্পলিং বেছে নেবেন না**
   ```python
   # ❌ Expensive
   # 100% traces may be appropriate for a small workload or investigation.
   
   # ✅ Cost-effective
   # A lower trace rate reduces visibility; validate coverage before enabling.
   ```

3. **ডেড লেটার কিউ উপেক্ষা করবেন না**

4. **ডেটা ধরে রাখার সীমা নির্ধারণ করতে ভুলবেন না**

---

## সমস্যা সমাধান

### সমস্যা: কোনো টেলিমেট্রি দেখা যাচ্ছে না

**রোগ নির্ণয়:**
```bash
# Check connection string is set
azd env get-values | grep APPLICATIONINSIGHTS

# Check application logs via Azure Monitor
azd monitor --logs

# Or use Azure CLI for Container Apps:
az containerapp logs show --name $APP_NAME --resource-group $RG_NAME --tail 50
```

**সমাধান:**
```bash
# Verify connection string in Container App
az containerapp show \
  --name $APP_NAME \
  --resource-group $RG_NAME \
  --query "properties.template.containers[0].env" \
  | grep -i applicationinsights
```

---

### সমস্যা: খরচ বেশি

**রোগ নির্ণয়:**
```bash
# Query ingestion volume in the linked Log Analytics workspace.
# WORKSPACE_ID is the workspace customer ID (GUID), not its ARM resource ID.
az monitor log-analytics query --workspace "$WORKSPACE_ID" \
  --analytics-query "Usage | where TimeGenerated > ago(30d) | where IsBillable == true | summarize IngestedMB=sum(Quantity) by DataType"
```

**সমাধান:**
- স্যাম্পলিংয়ের হার কমান
- ডেটা ধরে রাখার সময়কাল কমান
- বিস্তারিত লগিং সরিয়ে ফেলুন

---

## আরও জানুন

### অফিশিয়াল ডকুমেন্টেশন
- [Application Insights-এর সংক্ষিপ্ত পরিচিতি](https://learn.microsoft.com/azure/azure-monitor/app/app-insights-overview)
- [Azure Monitor OpenTelemetry সেটআপ](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)
- [Kusto Query Language](https://learn.microsoft.com/azure/data-explorer/kusto/query/)
- [AZD মনিটরিং](https://learn.microsoft.com/azure/developer/azure-developer-cli/monitor-your-app)

### এই কোর্সের পরবর্তী ধাপ
- ← পূর্ববর্তী: [প্রি-ফ্লাইট যাচাই](preflight-checks.md)
- → পরবর্তী: [ডিপ্লয়মেন্ট গাইড](../chapter-04-infrastructure/deployment-guide.md)
- 🏠 [কোর্সের হোম](../../README.md)

### সম্পর্কিত উদাহরণ
- [Microsoft Foundry Models-এর উদাহরণ](../../../../examples/azure-openai-chat) - AI টেলিমেট্রি
- [মাইক্রোসার্ভিসেসের উদাহরণ](../../../../examples/microservices) - বিতরণকৃত ট্রেসিং

---

## সারসংক্ষেপ

**আপনি যা শিখেছেন:**
- ✅ AZD দিয়ে স্বয়ংক্রিয়ভাবে Application Insights প্রভিশন করা
- ✅ কাস্টম টেলিমেট্রি (ইভেন্ট, মেট্রিক, ডিপেন্ডেন্সি)
- ✅ মাইক্রোসার্ভিসজুড়ে বিতরণকৃত ট্রেসিং
- ✅ লাইভ মেট্রিক এবং রিয়েল-টাইম মনিটরিং
- ✅ অ্যালার্ট ও ড্যাশবোর্ড
- ✅ AI/LLM অ্যাপ্লিকেশন মনিটরিং
- ✅ খরচ অপ্টিমাইজ করার কৌশল

**মূল বিষয়গুলো:**
1. **মনিটরিং স্পষ্টভাবে ঘোষণা করুন** - AZD আপনার টেমপ্লেট ডিপ্লয় করে; SDK ইনস্ট্রুমেন্টেশন টেলিমেট্রি পাঠায়
2. **স্ট্রাকচার্ড লগিং ব্যবহার করুন** - এতে কোয়েরি করা সহজ হয়
3. **ব্যবসায়িক ইভেন্ট ট্র্যাক করুন** - শুধু প্রযুক্তিগত মেট্রিক নয়
4. **AI-এর খরচ মনিটর করুন** - টোকেন ও খরচ ট্র্যাক করুন
5. **অ্যালার্ট সেট আপ করুন** - প্রতিক্রিয়াশীল নয়, সক্রিয় হোন
6. **খরচ অপ্টিমাইজ করুন** - স্যাম্পলিং ও ডেটা ধরে রাখার সীমা ব্যবহার করুন

**পরবর্তী পদক্ষেপ:**
1. ব্যবহারিক অনুশীলনগুলো সম্পন্ন করুন
2. আপনার AZD প্রকল্পগুলোতে Application Insights যোগ করুন
3. আপনার দলের জন্য কাস্টম ড্যাশবোর্ড তৈরি করুন
4. শিখুন [ডিপ্লয়মেন্ট গাইড](../chapter-04-infrastructure/deployment-guide.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->