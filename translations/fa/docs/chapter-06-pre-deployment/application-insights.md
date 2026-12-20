# یکپارچه‌سازی Application Insights با AZD

⏱️ **زمان تخمینی**: ۴۰ تا ۵۰ دقیقه | 💰 **تأثیر بر هزینه**: ~$5-15/ماه | ⭐ **پیچیدگی**: متوسط

**📚 مسیر یادگیری:**
- ← قبلی: [بررسی‌های پیش از استقرار](preflight-checks.md) - اعتبارسنجی پیش از استقرار
- 🎯 **اینجا هستید**: یکپارچه‌سازی Application Insights (پایش، تله‌متری، اشکال‌زدایی)
- → بعدی: [راهنمای استقرار](../chapter-04-infrastructure/deployment-guide.md) - استقرار در Azure
- 🏠 [صفحهٔ اصلی دوره](../../README.md)

---

## آنچه یاد خواهید گرفت

با تکمیل این درس، می‌توانید:
- اعلان کنید **Application Insights را** در زیرساخت AZD و پیکربندی ابزارگذاری SDK
- پیکربندی کنید **ردیابی توزیع‌شده را** برای ریزخدمات
- پیاده‌سازی کنید **تله‌متری سفارشی را** (معیارها، رویدادها، وابستگی‌ها)
- راه‌اندازی کنید **معیارهای زنده را** برای پایش بلادرنگ
- ایجاد کنید **هشدارها و داشبوردها را** از استقرارهای AZD
- اشکال‌های محیط عملیاتی را با **پرس‌وجوهای تله‌متری**
- بهینه کنید **هزینه‌ها و نمونه‌برداری را** با راهبردها
- پایش کنید **هوش مصنوعی و/برنامه‌های LLM را** (توکن‌ها، تأخیر، هزینه‌ها)

## چرا Application Insights همراه با AZD اهمیت دارد

### چالش: مشاهده‌پذیری محیط عملیاتی

**بدون Application Insights:**
```
❌ No visibility into production behavior
❌ Manual log aggregation across services
❌ Reactive debugging (wait for customer complaints)
❌ No performance metrics
❌ Cannot trace requests across services
❌ Unknown failure rates and bottlenecks
```

**با Application Insights + AZD:**
```
✅ Automatic telemetry collection
✅ Centralized logs from all services
✅ Proactive issue detection
✅ End-to-end request tracing
✅ Performance metrics and insights
✅ Real-time dashboards
✅ AZD provisions the monitoring declared in your templates
```

**تشبیه**: Application Insights مانند داشتن یک ضبط‌کنندهٔ پرواز «جعبه‌سیاه» و داشبورد کابین خلبان برای برنامهٔ شماست. می‌توانید همه‌چیز را که در لحظه رخ می‌دهد ببینید و هر رویدادی را بازپخش کنید.

---

## نمای کلی معماری

### Application Insights در معماری AZD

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

### مواردی که به‌طور خودکار پایش می‌شوند

ابزارگذاری خودکارِ پشتیبانی‌شده، درخواست‌ها و/وابستگی‌های کتابخانه‌های ابزارگذاری‌شده را ثبت می‌کند. رویدادها و معیارهای سفارشی به کد برنامه نیاز دارند؛ آزمون‌های دسترس‌پذیری نیز باید جداگانه پیکربندی شوند. صرف وجود این منبع، همهٔ ردیف‌های زیر را جمع‌آوری نمی‌کند.

| نوع تله‌متری | آنچه ثبت می‌کند | مورد استفاده |
|----------------|------------------|----------|
| **درخواست‌ها** | درخواست‌های HTTP، کدهای وضعیت، مدت‌زمان | پایش عملکرد API |
| **وابستگی‌ها** | فراخوانی‌های خارجی (پایگاه داده، APIها، فضای ذخیره‌سازی) | شناسایی گلوگاه‌ها |
| **استثناها** | خطاهای مدیریت‌نشده همراه با ردپای پشته | اشکال‌زدایی خطاها |
| **رویدادهای سفارشی** | رویدادهای کسب‌وکار (ثبت‌نام، خرید) | تحلیل و قیف‌های تبدیل |
| **معیارها** | شمارنده‌های عملکرد، معیارهای سفارشی | برنامه‌ریزی ظرفیت |
| **ردیابی‌ها** | پیام‌های گزارش با سطح اهمیت | اشکال‌زدایی و ممیزی |
| **دسترس‌پذیری** | آزمون‌های زمان فعال بودن و زمان پاسخ | پایش SLA |

---

## پیش‌نیازها

### ابزارهای لازم

```bash
# Verify Azure Developer CLI
azd version
# Command reference baseline: azd 1.37.2

# Verify Azure CLI
az --version
# ✅ Expected: azure-cli 2.50.0 or higher
```

### الزامات Azure

- اشتراک فعال Azure
- مجوزهای ایجاد موارد زیر:
  - منابع Application Insights
  - فضاهای کاری Log Analytics
  - Container Apps
  - گروه‌های منابع

### پیش‌نیازهای دانشی

باید این موارد را تکمیل کرده باشید:
- [مبانی AZD](../chapter-01-foundation/azd-basics.md) - مفاهیم اصلی AZD
- [پیکربندی](../chapter-03-configuration/configuration.md) - راه‌اندازی محیط
- [نخستین پروژه](../chapter-01-foundation/first-project.md) - استقرار پایه

---

## درس ۱: Application Insights خودکار با AZD

### نحوهٔ تأمین Application Insights توسط AZD

AZD، Application Insights را تأمین می‌کند **فقط هنگامی که زیرساخت پروژه آن را اعلان کند**. `azure.yaml` به‌تنهایی، پایش ایجاد نمی‌کند و کد برنامه را نیز ابزارگذاری نمی‌کند.

> **محدودهٔ نمونه:** این درس شامل قطعه‌های یکپارچه‌سازی است، نه یک `monitored-app` پروژهٔ کامل در این مخزن. پیش از استقرار، یک الگوی اصلی و نگاشت پارامترها، محیط Container Apps، پیکربندی رجیستری/و تصویر و هویت، Dockerfile و برچسب‌های سرویس را فراهم کنید. درس‌های بعدی قطعه‌های افزونهٔ جایگزین را نشان می‌دهند،/نه فایل‌هایی که بتوان همهٔ آن‌ها را بدون تغییر کنار هم جای‌گذاری کرد. اگر به یک مبنای قابل اجرا نیاز دارید، با یک نمونهٔ عملی [ریزخدمات](../../../../examples/microservices) شروع کنید.

### ساختار پروژه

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

### مرحلهٔ ۱: پیکربندی AZD (azure.yaml)

**فایل: `azure.yaml`**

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

این فایل سرویس قابل استقرار را تعریف می‌کند. پیکربندی Bicep و SDK زیر، پایش را فراهم می‌کنند؛ azd آن‌ها را به‌طور ضمنی اضافه نمی‌کند.

---

### مرحلهٔ ۲: زیرساخت پایش (Bicep)

**فایل: `infra/core/monitoring.bicep`**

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

### مرحلهٔ ۳: اتصال Container App به Application Insights

**فایل: `infra/app/api.bicep`**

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

### مرحلهٔ ۴: کد برنامه با تله‌متری

**فایل: `src/app.py`**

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

**فایل: `src/requirements.txt`**

```txt
Flask
azure-monitor-opentelemetry
gunicorn
requests
openai
```

این وابستگی‌ها را در پروژهٔ خود حل‌وفصل کنید، آن‌ها را با هم بیازمایید و نسخه‌های حاصل را قفل کنید. پروژه‌های جدید باید از Azure Monitor OpenTelemetry استفاده کنند، نه صادرکننده‌های بازنشسته‌شدهٔ OpenCensus برای Python.

---

### مرحلهٔ ۵: استقرار و بررسی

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

**✅ خروجی مورد انتظار:**
```json
{
  "status": "healthy",
  "monitoring": "enabled"
}
```

---

### مرحلهٔ ۶: مشاهدهٔ تله‌متری در پورتال Azure

```bash
# Get Application Insights details
azd env get-values | grep APPLICATIONINSIGHTS

# Open in Azure Portal
az monitor app-insights component show \
  --app $(azd env get-values | grep APPLICATIONINSIGHTS_NAME | cut -d '=' -f2 | tr -d '"') \
  --resource-group $(azd env get-values | grep AZURE_RESOURCE_GROUP | cut -d '=' -f2 | tr -d '"') \
  --query "appId" -o tsv
```

**به این مسیر بروید: پورتال Azure → Application Insights → جست‌وجوی تراکنش**

باید موارد زیر را ببینید:
- ✅ درخواست‌های HTTP همراه با کدهای وضعیت
- ✅ مدت‌زمان درخواست (۳ ثانیه یا بیشتر برای `/api/slow`)
- ✅ جزئیات استثنا از `/api/error-test`
- ✅ پیام‌های گزارش سفارشی

---

## درس ۲: تله‌متری و رویدادهای سفارشی

### ردیابی رویدادهای کسب‌وکار

بیایید برای رویدادهای حیاتی کسب‌وکار، تله‌متری سفارشی اضافه کنیم.

**فایل: `src/telemetry.py`**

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

### به‌روزرسانی برنامه با رویدادهای سفارشی

**فایل: `src/app.py` (بهبودیافته)**

این مسیرها را به برنامهٔ Flask موجود اضافه کنید و مسیرهای آزمون/سلامت قبلی را حفظ کنید. بلوک کوتاه‌شدهٔ زیر برای وضوح، برنامه‌ای جداگانه را نشان می‌دهد. مقداردهی اولیهٔ تله‌متری اکنون در `telemetry.py`قرار دارد؛ صادرکننده‌ها را دوبار مقداردهی اولیه نکنید.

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

### آزمون تله‌متری سفارشی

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

**مشاهده در پورتال Azure:**

به Application Insights → Logs بروید، سپس اجرا کنید:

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

## درس ۳: ردیابی توزیع‌شده برای ریزخدمات

### فعال‌سازی ردیابی بین‌سرویسی

با ابزارگذاری سازگار و انتشار زمینهٔ ردیابی W3C، Application Insights درخواست‌ها را در سراسر سرویس‌ها به هم مرتبط می‌کند. اشتراک‌گذاری صرفِ رشتهٔ اتصال، بازه‌های والد-فرزند ایجاد نمی‌کند. قطعهٔ معماری زیر به ماژول‌هایی ارجاع می‌دهد که باید پیاده‌سازی کنید.

**فایل: `infra/main.bicep`**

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

### مشاهدهٔ تراکنش از ابتدا تا انتها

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

**پرس‌وجوی ردیابی سرتاسری:**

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

## درس ۴: معیارهای زنده و پایش بلادرنگ

### فعال‌سازی جریان معیارهای زنده

معیارهای زنده، در صورت پشتیبانی و فعال بودن در SDK، تله‌متری تقریباً بلادرنگ ارائه می‌کنند. این معیارها تضمین سطح خدمات برای تأخیر نیستند. پیکربندی OpenTelemetry در Python بالا، با `enable_live_metrics=True`.

**دسترسی به معیارهای زنده:**

```bash
# Get Application Insights resource
APPI_NAME=$(azd env get-values | grep APPLICATIONINSIGHTS_NAME | cut -d '=' -f2 | tr -d '"')

# Get resource group
RG_NAME=$(azd env get-values | grep AZURE_RESOURCE_GROUP | cut -d '=' -f2 | tr -d '"')

echo "Navigate to: Azure Portal → Resource Groups → $RG_NAME → $APPI_NAME → Live Metrics"
```

**مواردی که به‌صورت بلادرنگ می‌بینید:**
- ✅ نرخ درخواست‌های ورودی (درخواست/ثانیه)
- ✅ فراخوانی‌های وابستگی خروجی
- ✅ تعداد استثناها
- ✅ میزان استفاده از CPU و حافظه
- ✅ تعداد سرورهای فعال
- ✅ تله‌متری نمونه

### ایجاد بار برای آزمون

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

## تمرین‌های عملی

### تمرین ۱: راه‌اندازی هشدارها ⭐⭐ (متوسط)

**هدف**: برای نرخ خطای بالا و پاسخ‌های کند هشدار ایجاد کنید.

**مراحل:**

1. **ایجاد هشدار برای نرخ خطا:**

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

2. **ایجاد هشدار برای پاسخ‌های کند:**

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

3. **ایجاد هشدار با Bicep (روش ترجیحی برای AZD):**

**فایل: `infra/core/alerts.bicep`**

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

4. **آزمون هشدارها:**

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

**✅ معیارهای موفقیت:**
- ✅ هشدارها با موفقیت ایجاد شدند
- ✅ با عبور از آستانه‌ها، هشدارها فعال می‌شوند
- ✅ امکان مشاهدهٔ تاریخچهٔ هشدارها در پورتال Azure وجود دارد
- ✅ با استقرار AZD یکپارچه شده است

**زمان**: ۲۰ تا ۲۵ دقیقه

---

### تمرین ۲: ایجاد داشبورد سفارشی ⭐⭐ (متوسط)

**هدف**: ساخت داشبوردی برای نمایش معیارهای کلیدی برنامه.

**مراحل:**

1. **ایجاد داشبورد از طریق پورتال Azure:**

به این مسیر بروید: پورتال Azure → داشبوردها → داشبورد جدید

2. **افزودن کاشی‌هایی برای معیارهای کلیدی:**

- تعداد درخواست‌ها (۲۴ ساعت گذشته)
- میانگین زمان پاسخ
- نرخ خطا
- ۵ عملیات کندتر
- توزیع جغرافیایی کاربران

3. **ایجاد داشبورد با Bicep:**

**فایل: `infra/core/dashboard.bicep`**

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

4. **استقرار داشبورد:**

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

**✅ معیارهای موفقیت:**
- ✅ داشبورد معیارهای کلیدی را نمایش می‌دهد
- ✅ امکان سنجاق‌کردن به صفحهٔ اصلی پورتال Azure وجود دارد
- ✅ در لحظه به‌روزرسانی می‌شود
- ✅ از طریق AZD قابل استقرار است

**زمان**: ۲۵ تا ۳۰ دقیقه

---

### تمرین ۳: پایش هوش مصنوعی/برنامهٔ LLM ⭐⭐⭐ (پیشرفته)

**هدف**: ردیابی میزان استفاده از مدل‌های Microsoft Foundry (توکن‌ها، هزینه‌ها، تأخیر).

**مراحل:**

1. **ایجاد پوشش‌دهندهٔ پایش هوش مصنوعی:**

**فایل: `src/ai_telemetry.py`**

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

2. **استفاده از کلاینت پایش‌شده:**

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

3. **پرس‌وجو از معیارهای هوش مصنوعی:**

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

**✅ معیارهای موفقیت:**
- ✅ همهٔ فراخوانی‌های OpenAI به‌طور خودکار ردیابی می‌شوند
- ✅ میزان استفاده از توکن و هزینه‌ها قابل مشاهده است
- ✅ تأخیر پایش می‌شود
- ✅ امکان تنظیم هشدارهای بودجه وجود دارد

**زمان**: ۳۵ تا ۴۵ دقیقه

---

## بهینه‌سازی هزینه

### راهبردهای نمونه‌برداری

با نمونه‌برداری از تله‌متری، هزینه‌ها را کنترل کنید:

```python
import os

# Configure before the one configure_azure_monitor() call in your process.
os.environ["OTEL_TRACES_SAMPLER"] = "microsoft.fixed_percentage"
os.environ["OTEL_TRACES_SAMPLER_ARG"] = "0.1" # 10% trace sampling
```

نمونه‌برداری ردیابی، حجم همهٔ دسته‌های تله‌متری را ۹۰٪ کاهش نمی‌دهد. معیارها و گزارش‌هایی که مستقل منتشر می‌شوند، به کنترل حجم جداگانه نیاز دارند. نرخ را بر اساس نیازهای مشاهده‌پذیری انتخاب کنید، نه با یک ممنوعیت کلی برای محیط عملیاتی.

نمونه‌برداری SDK را صریحاً تنظیم کنید؛ ویژگی `SamplingPercentage` این مؤلفه جایگزین پیکربندی نمونه‌گیر OpenTelemetry در Python نیست.

### نگهداشت داده‌ها

```bicep
resource logAnalytics 'Microsoft.OperationalInsights/workspaces@2022-10-01' = {
  name: logAnalyticsName
  properties: {
    retentionInDays: 30  // Minimum (cheapest)
    // Options: 30, 31, 60, 90, 120, 180, 270, 365, 550, 730
  }
}
```

### برآورد هزینهٔ ماهانه

| حجم داده | مدت نگهداشت | هزینهٔ ماهانه |
|-------------|-----------|--------------|
| ۱ گیگابایت/ماه | ۳۰ روز | ~$2-5 |
| ۵ گیگابایت/ماه | ۳۰ روز | ~$10-15 |
| ۱۰ گیگابایت/ماه | ۹۰ روز | ~$25-40 |
| ۵۰ گیگابایت/ماه | ۹۰ روز | ~$100-150 |

این ارقام صرفاً نمونه هستند و قیمت قطعی نیستند. قیمت دریافت داده، نگهداشت، هشدار و آزمون را در منطقه و قرارداد خود بررسی کنید؛ سهمیه‌های رایگان مشترک‌اند و/بر اساس قیمت‌گذاری Azure Monitor تعیین می‌شوند، نه به‌عنوان سطح رایگان تضمین‌شده برای هر منبع Application Insights.

---

## مرور دانسته‌ها

### ۱. یکپارچه‌سازی پایه ✓

درک خود را بیازمایید:

- [ ] **پرسش ۱**: AZD چگونه Application Insights را تأمین می‌کند؟
  - **پاسخ**: منابع پایش را که صریحاً در الگوی Bicep پروژه تعریف شده‌اند، مستقر می‌کند/و الگوهای Terraform.

- [ ] **پرسش ۲**: کدام متغیر محیطی Application Insights را فعال می‌کند؟
  - **پاسخ**: `APPLICATIONINSIGHTS_CONNECTION_STRING`

- [ ] **پرسش ۳**: سه نوع اصلی تله‌متری کدام‌اند؟
  - **پاسخ**: درخواست‌ها (فراخوانی‌های HTTP)، وابستگی‌ها (فراخوانی‌های خارجی)، استثناها (خطاها)

**بررسی عملی:**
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

### ۲. تله‌متری سفارشی ✓

درک خود را بیازمایید:

- [ ] **پرسش ۱**: چگونه رویدادهای سفارشی کسب‌وکار را ردیابی می‌کنید؟
  - **پاسخ**: پوشش‌دهندهٔ این درس، گزارش‌های ساخت‌یافتهٔ OTel را همراه با `event_name` ویژگی‌ها می‌نویسد که در `traces`قابل پرس‌وجو هستند؛ این موارد به‌طور خودکار `customEvents`.

- [ ] **پرسش ۲**: تفاوت رویدادها و معیارها چیست؟
  - **پاسخ**: رویدادها رخدادهای مجزا هستند و معیارها اندازه‌گیری‌های عددی‌اند

- [ ] **پرسش ۳**: چگونه تله‌متری را در سرویس‌های مختلف به هم مرتبط می‌کنید؟
  - **پاسخ**: Application Insights به‌طور خودکار از `operation_Id` برای هم‌بسته‌سازی استفاده می‌کند

**بررسی عملی:**
```kusto
// Verify custom events
traces
| where customDimensions.event_name != ""
| summarize count() by tostring(customDimensions.event_name)
```

---

### ۳. پایش محیط عملیاتی ✓

درک خود را بیازمایید:

- [ ] **پرسش ۱**: نمونه‌برداری چیست و چرا از آن استفاده می‌شود؟
  - **پاسخ**: نمونه‌برداری حجم داده‌ها (و هزینه را کاهش می‌دهد) زیرا فقط درصدی از تله‌متری را ثبت می‌کند

- [ ] **پرسش ۲**: چگونه هشدارها را راه‌اندازی می‌کنید؟
  - **پاسخ**: از هشدارهای معیار در Bicep یا پورتال Azure بر اساس معیارهای Application Insights استفاده کنید

- [ ] **پرسش ۳**: تفاوت Log Analytics و Application Insights چیست؟
  - **پاسخ**: Application Insights داده‌ها را در فضای کاری Log Analytics ذخیره می‌کند؛ App Insights نماهای ویژهٔ برنامه ارائه می‌دهد

**بررسی عملی:**
```bash
# Check the sampler configured for the running application, not only the ARM component.
az containerapp show --name "$APP_NAME" --resource-group "$RG_NAME" \
  --query "properties.template.containers[].env[?starts_with(name, 'OTEL_TRACES_SAMPLER')]"
```

---

## بهترین شیوه‌ها

### ✅ انجام دهید:

1. **از شناسه‌های هم‌بستگی استفاده کنید**
   ```python
   logger.info('Processing order', extra={
           'order_id': order_id,
           'user_id': user_id
   })
   ```

2. **برای معیارهای حیاتی هشدار راه‌اندازی کنید**
   ```bicep
   // Error rate, slow responses, availability
   ```

3. **از گزارش‌گیری ساخت‌یافته استفاده کنید**
   ```python
   # ✅ GOOD: Structured
   logger.info('User signup', extra={'user_id': 'pseudonymous-id'})
   
   # ❌ BAD: Unstructured
   logger.info(f'User 123 signed up')
   ```

4. **وابستگی‌ها را پایش کنید**
   ```python
   # Automatically track database calls, HTTP requests, etc.
   ```

5. **هنگام استقرارها از معیارهای زنده استفاده کنید**

### ❌ انجام ندهید:

1. **داده‌های حساس را ثبت نکنید**
   ```python
   # ❌ BAD
   logger.info(f'Login: {username}:{password}')
   
   # ✅ GOOD
   logger.info('Login attempt', extra={'result': 'failed'})
   ```

2. **بدون سنجش حجم و نیازهای عیب‌یابی، نرخ نمونه‌برداری را انتخاب نکنید**
   ```python
   # ❌ Expensive
   # 100% traces may be appropriate for a small workload or investigation.
   
   # ✅ Cost-effective
   # A lower trace rate reduces visibility; validate coverage before enabling.
   ```

3. **صف‌های پیام‌های مرده را نادیده نگیرید**

4. **تعیین محدودیت‌های نگهداری داده را فراموش نکنید**

---

## عیب‌یابی

### مشکل: هیچ دادهٔ تله‌متری نمایش داده نمی‌شود

**تشخیص:**
```bash
# Check connection string is set
azd env get-values | grep APPLICATIONINSIGHTS

# Check application logs via Azure Monitor
azd monitor --logs

# Or use Azure CLI for Container Apps:
az containerapp logs show --name $APP_NAME --resource-group $RG_NAME --tail 50
```

**راه‌حل:**
```bash
# Verify connection string in Container App
az containerapp show \
  --name $APP_NAME \
  --resource-group $RG_NAME \
  --query "properties.template.containers[0].env" \
  | grep -i applicationinsights
```

---

### مشکل: هزینه‌ها زیاد است

**تشخیص:**
```bash
# Query ingestion volume in the linked Log Analytics workspace.
# WORKSPACE_ID is the workspace customer ID (GUID), not its ARM resource ID.
az monitor log-analytics query --workspace "$WORKSPACE_ID" \
  --analytics-query "Usage | where TimeGenerated > ago(30d) | where IsBillable == true | summarize IngestedMB=sum(Quantity) by DataType"
```

**راه‌حل:**
- نرخ نمونه‌برداری را کاهش دهید
- دورهٔ نگهداری را کوتاه‌تر کنید
- ثبت گزارش‌های مفصل را حذف کنید

---

## اطلاعات بیشتر

### مستندات رسمی
- [مروری بر Application Insights](https://learn.microsoft.com/azure/azure-monitor/app/app-insights-overview)
- [راه‌اندازی Azure Monitor OpenTelemetry](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)
- [زبان پرس‌وجوی Kusto](https://learn.microsoft.com/azure/data-explorer/kusto/query/)
- [پایش AZD](https://learn.microsoft.com/azure/developer/azure-developer-cli/monitor-your-app)

### گام‌های بعدی در این دوره
- → قبلی: [بررسی‌های پیش از اجرا](preflight-checks.md)
- ← بعدی: [راهنمای استقرار](../chapter-04-infrastructure/deployment-guide.md)
- 🏠 [صفحهٔ اصلی دوره](../../README.md)

### نمونه‌های مرتبط
- [نمونهٔ مدل‌های Microsoft Foundry](../../../../examples/azure-openai-chat) - تله‌متری هوش مصنوعی
- [نمونهٔ ریزخدمات](../../../../examples/microservices) - ردیابی توزیع‌شده

---

## خلاصه

**آموختید:**
- ✅ تأمین خودکار Application Insights با AZD
- ✅ تله‌متری سفارشی (رویدادها، سنجه‌ها، وابستگی‌ها)
- ✅ ردیابی توزیع‌شده در ریزخدمات
- ✅ سنجه‌های زنده و پایش بلادرنگ
- ✅ هشدارها و داشبوردها
- ✅ هوش مصنوعی/پایش برنامه‌های کاربردی LLM
- ✅ راهبردهای بهینه‌سازی هزینه

**نکات کلیدی:**
1. **پایش را صریحاً تعریف کنید** - AZD قالب‌های شما را مستقر می‌کند؛ ابزارگذاری SDK داده‌های تله‌متری را ارسال می‌کند
2. **از ثبت گزارش ساختاریافته استفاده کنید** - جست‌وجو را آسان‌تر می‌کند
3. **رویدادهای کسب‌وکار را ردیابی کنید** - نه فقط سنجه‌های فنی
4. **هزینه‌های هوش مصنوعی را پایش کنید** - توکن‌ها و هزینه‌ها را ردیابی کنید
5. **هشدارها را تنظیم کنید** - پیش‌دستانه عمل کنید، نه واکنشی
6. **هزینه‌ها را بهینه کنید** - از نمونه‌برداری و محدودیت‌های نگهداری استفاده کنید

**گام‌های بعدی:**
1. تمرین‌های عملی را کامل کنید
2. Application Insights را به پروژه‌های AZD خود اضافه کنید
3. برای تیم خود داشبوردهای سفارشی بسازید
4. مطالعهٔ [راهنمای استقرار](../chapter-04-infrastructure/deployment-guide.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->