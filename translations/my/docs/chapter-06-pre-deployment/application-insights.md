# AZD နှင့် Application Insights ပေါင်းစည်းခြင်း

⏱️ **ခန့်မှန်းကြာချိန်**: မိနစ် ၄၀-၅၀ | 💰 **ကုန်ကျစရိတ်သက်ရောက်မှု**: ~$5-15/လ | ⭐ **ရှုပ်ထွေးမှု**: အလယ်အလတ်

**📚 လေ့လာမှုလမ်းကြောင်း:**
- ← ယခင်- [ကြိုတင်စစ်ဆေးမှုများ](preflight-checks.md) - ဖြန့်ချိမှုမတိုင်မီ အတည်ပြုခြင်း
- 🎯 **သင်ရောက်နေသောနေရာ**: Application Insights ပေါင်းစည်းခြင်း (စောင့်ကြည့်ခြင်း၊ တယ်လီမီထရီ၊ အမှားရှာခြင်း)
- → နောက်တစ်ခု- [ဖြန့်ချိမှုလမ်းညွှန်](../chapter-04-infrastructure/deployment-guide.md) Azure သို့ ဖြန့်ချိပါ
- 🏠 [သင်တန်းပင်မစာမျက်နှာ](../../README.md)

---

## သင်လေ့လာရမည့်အရာများ

ဤသင်ခန်းစာကို ပြီးဆုံးပါက သင်သည်-
- ကြေညာခြင်း **Application Insights ကို** AZD အခြေခံအဆောက်အအုံတွင် ထည့်သွင်းပြီး SDK တယ်လီမီထရီတိုင်းတာမှုကို ပြင်ဆင်သတ်မှတ်ခြင်း
- ပြင်ဆင်သတ်မှတ်ခြင်း **ဖြန့်ဝေထားသော ခြေရာခံခြင်းကို** မိုက်ခရိုဆားဗစ်များအတွက်
- အကောင်အထည်ဖော်ခြင်း **စိတ်ကြိုက်တယ်လီမီထရီကို** (မက်ထရစ်များ၊ ဖြစ်ရပ်များ၊ မှီခိုမှုများ)
- တည်ဆောက်ခြင်း **တိုက်ရိုက်မက်ထရစ်များကို** အချိန်နှင့်တစ်ပြေးညီ စောင့်ကြည့်ရန်
- ဖန်တီးခြင်း **သတိပေးချက်များနှင့် ဒက်ရှ်ဘုတ်များကို** AZD ဖြန့်ချိမှုများမှ
- ထုတ်လုပ်ရေးဆိုင်ရာပြဿနာများကို အမှားရှာဖွေခြင်း **တယ်လီမီထရီမေးမြန်းချက်များကို အသုံးပြု၍**
- အကောင်းဆုံးဖြစ်အောင် ပြုလုပ်ခြင်း **ကုန်ကျစရိတ်များနှင့် နမူနာရွေးချယ်မှု** နည်းဗျူဟာများ
- စောင့်ကြည့်ခြင်း **AI/LLM အက်ပ်လီကေးရှင်းများကို** (တိုကင်များ၊ တုံ့ပြန်ချိန်၊ ကုန်ကျစရိတ်များ)

## AZD နှင့် Application Insights ကို အသုံးပြုခြင်းသည် အဘယ်ကြောင့် အရေးကြီးသနည်း

### စိန်ခေါ်မှု- ထုတ်လုပ်ရေးစနစ်ကို မြင်နိုင်စွမ်း

**Application Insights မရှိပါက:**
```
❌ No visibility into production behavior
❌ Manual log aggregation across services
❌ Reactive debugging (wait for customer complaints)
❌ No performance metrics
❌ Cannot trace requests across services
❌ Unknown failure rates and bottlenecks
```

**Application Insights + AZD ဖြင့်:**
```
✅ Automatic telemetry collection
✅ Centralized logs from all services
✅ Proactive issue detection
✅ End-to-end request tracing
✅ Performance metrics and insights
✅ Real-time dashboards
✅ AZD provisions the monitoring declared in your templates
```

**ဥပမာ**: Application Insights သည် သင့်အက်ပ်လီကေးရှင်းအတွက် “black box” လေယာဉ်မှတ်တမ်းတင်စက်နှင့် လေယာဉ်မှူးခန်းဒက်ရှ်ဘုတ်ကို ပေါင်းစပ်ထားသကဲ့သို့ ဖြစ်သည်။ အချိန်နှင့်တစ်ပြေးညီ ဖြစ်ပျက်နေသမျှကို မြင်နိုင်ပြီး ဖြစ်ရပ်တစ်ခုခုကို ပြန်လည်စစ်ဆေးနိုင်သည်။

---

## ဗိသုကာအကျဉ်းချုပ်

### AZD ဗိသုကာတွင် Application Insights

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

### အလိုအလျောက် စောင့်ကြည့်သည့်အရာများ

ပံ့ပိုးထားသော အလိုအလျောက်တိုင်းတာမှုက တောင်းဆိုမှုများကို မှတ်တမ်းတင်ပြီး/တိုင်းတာမှုထည့်သွင်းထားသော စာကြည့်တိုက်များ၏ မှီခိုမှုများကို ဖမ်းယူသည်။ စိတ်ကြိုက်ဖြစ်ရပ်များနှင့် မက်ထရစ်များအတွက် အက်ပ်လီကေးရှင်းကုဒ် လိုအပ်ပြီး ရရှိနိုင်မှုစမ်းသပ်မှုများကို သီးခြားပြင်ဆင်ရမည်။ ရင်းမြစ်ရှိရုံဖြင့် အောက်ပါအချက်အလက်အားလုံးကို ကောက်ယူမည်မဟုတ်ပါ။

| တယ်လီမီထရီအမျိုးအစား | ဖမ်းယူသည့်အရာ | အသုံးပြုပုံ |
|----------------|------------------|----------|
| **တောင်းဆိုမှုများ** | HTTP တောင်းဆိုမှုများ၊ အခြေအနေကုဒ်များ၊ ကြာချိန် | API စွမ်းဆောင်ရည်စောင့်ကြည့်ခြင်း |
| **မှီခိုမှုများ** | ပြင်ပခေါ်ဆိုမှုများ (ဒေတာဘေ့စ်၊ API များ၊ သိုလှောင်မှု) | တုံ့ဆိုင်းမှုဖြစ်စေသောအချက်များကို ရှာဖွေခြင်း |
| **ခြွင်းချက်များ** | ကိုင်တွယ်မထားသော အမှားများနှင့် stack trace များ | ချို့ယွင်းမှုများကို အမှားရှာခြင်း |
| **စိတ်ကြိုက်ဖြစ်ရပ်များ** | လုပ်ငန်းဆိုင်ရာဖြစ်ရပ်များ (စာရင်းသွင်းခြင်း၊ ဝယ်ယူခြင်း) | ခွဲခြမ်းစိတ်ဖြာမှုနှင့် လမ်းကြောင်းများ |
| **မက်ထရစ်များ** | စွမ်းဆောင်ရည်ကောင်တာများ၊ စိတ်ကြိုက်မက်ထရစ်များ | စွမ်းဆောင်ရည်ပမာဏ စီမံကိန်းချခြင်း |
| **ခြေရာများ** | ပြင်းထန်မှုအဆင့်ပါသည့် မှတ်တမ်းစာတိုများ | အမှားရှာခြင်းနှင့် စစ်ဆေးမှတ်တမ်းတင်ခြင်း |
| **ရရှိနိုင်မှု** | အွန်လိုင်းရှိမှုနှင့် တုံ့ပြန်ချိန် စမ်းသပ်မှုများ | SLA စောင့်ကြည့်ခြင်း |

---

## ကြိုတင်လိုအပ်ချက်များ

### လိုအပ်သောကိရိယာများ

```bash
# Verify Azure Developer CLI
azd version
# Command reference baseline: azd 1.37.2

# Verify Azure CLI
az --version
# ✅ Expected: azure-cli 2.50.0 or higher
```

### Azure လိုအပ်ချက်များ

- အသုံးပြုနိုင်သော Azure စာရင်းသွင်းမှု
- ဖန်တီးရန် ခွင့်ပြုချက်များ-
  - Application Insights ရင်းမြစ်များ
  - Log Analytics အလုပ်နေရာများ
  - Container Apps
  - ရင်းမြစ်အုပ်စုများ

### ကြိုတင်လိုအပ်သော အသိပညာ

အောက်ပါတို့ကို ပြီးစီးထားသင့်သည်-
- [AZD အခြေခံများ](../chapter-01-foundation/azd-basics.md) - AZD ၏ အဓိကသဘောတရားများ
- [ဖွဲ့စည်းမှုပုံစံ](../chapter-03-configuration/configuration.md) - ပတ်ဝန်းကျင်တည်ဆောက်ခြင်း
- [ပထမဆုံးပရောဂျက်](../chapter-01-foundation/first-project.md) - အခြေခံဖြန့်ချိမှု

---

## သင်ခန်းစာ ၁- AZD ဖြင့် Application Insights ကို အလိုအလျောက်ထည့်သွင်းခြင်း

### AZD က Application Insights ကို မည်သို့ပြင်ဆင်ပေးသနည်း

AZD သည် Application Insights ကို ပြင်ဆင်ပေးသည် **ပရောဂျက်၏ အခြေခံအဆောက်အအုံတွင် ၎င်းကို ကြေညာထားမှသာ**. `azure.yaml` တစ်ခုတည်းဖြင့် စောင့်ကြည့်မှုကို ဖန်တီးခြင်း သို့မဟုတ် အက်ပ်လီကေးရှင်းကုဒ်ကို တိုင်းတာမှုထည့်သွင်းခြင်း မပြုလုပ်ပါ။

> **ဥပမာ၏ အတိုင်းအတာ:** ဤသင်ခန်းစာတွင် ပေါင်းစည်းမှုဆိုင်ရာ ကုဒ်အပိုင်းများသာ ပါဝင်ပြီး ဤ repository ထဲရှိ `monitored-app` ပရောဂျက်တစ်ခုလုံး မဟုတ်ပါ။ ဖြန့်ချိခြင်းမပြုမီ ပင်မ template နှင့် parameter mapping၊ Container Apps ပတ်ဝန်းကျင်၊ registry/image နှင့် identity ဖွဲ့စည်းမှုပုံစံ၊ Dockerfile နှင့် service tag များကို ပေးရမည်။ နောက်ပိုင်းသင်ခန်းစာများတွင် အစားထိုးနိုင်သော/extension ကုဒ်အပိုင်းများကို ပြထားပြီး ၎င်းတို့ကို ပြုပြင်စရာမလိုဘဲ အားလုံးကို တစ်ပြိုင်နက် ကူးထည့်၍မရပါ။ အသုံးပြုနိုင်သော [မိုက်ခရိုဆားဗစ် ဥပမာတစ်ခု](../../../../examples/microservices) ကို အခြေခံအဖြစ် လိုအပ်ပါက စတင်အသုံးပြုပါ။

### ပရောဂျက်ဖွဲ့စည်းပုံ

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

### အဆင့် ၁- AZD ကို ပြင်ဆင်သတ်မှတ်ပါ (azure.yaml)

**ဖိုင်- `azure.yaml`**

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

ဤဖိုင်က ဖြန့်ချိနိုင်သော ဝန်ဆောင်မှုကို ကြေညာသည်။ အောက်ပါ Bicep နှင့် SDK ဖွဲ့စည်းမှုပုံစံများက စောင့်ကြည့်မှုကို ပံ့ပိုးပေးပြီး azd က ၎င်းတို့ကို အလိုအလျောက် ထည့်မပေးပါ။

---

### အဆင့် ၂- စောင့်ကြည့်ရေးအခြေခံအဆောက်အအုံ (Bicep)

**ဖိုင်- `infra/core/monitoring.bicep`**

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

### အဆင့် ၃- Container App ကို Application Insights နှင့် ချိတ်ဆက်ပါ

**ဖိုင်- `infra/app/api.bicep`**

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

### အဆင့် ၄- တယ်လီမီထရီပါသော အက်ပ်လီကေးရှင်းကုဒ်

**ဖိုင်- `src/app.py`**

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

**ဖိုင်- `src/requirements.txt`**

```txt
Flask
azure-monitor-opentelemetry
gunicorn
requests
openai
```

ဤမှီခိုမှုများကို သင့်ပရောဂျက်တွင် ထည့်သွင်းပြီး အတူတကွ စမ်းသပ်ကာ ရရှိလာသော ဗားရှင်းများကို lock လုပ်ပါ။ ပရောဂျက်အသစ်များတွင် ရပ်ဆိုင်းထားသော OpenCensus Python exporter များအစား Azure Monitor OpenTelemetry ကို အသုံးပြုသင့်သည်။

---

### အဆင့် ၅- ဖြန့်ချိပြီး အတည်ပြုပါ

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

**✅ မျှော်မှန်းရလဒ်:**
```json
{
  "status": "healthy",
  "monitoring": "enabled"
}
```

---

### အဆင့် ၆- Azure Portal တွင် တယ်လီမီထရီကို ကြည့်ပါ

```bash
# Get Application Insights details
azd env get-values | grep APPLICATIONINSIGHTS

# Open in Azure Portal
az monitor app-insights component show \
  --app $(azd env get-values | grep APPLICATIONINSIGHTS_NAME | cut -d '=' -f2 | tr -d '"') \
  --resource-group $(azd env get-values | grep AZURE_RESOURCE_GROUP | cut -d '=' -f2 | tr -d '"') \
  --query "appId" -o tsv
```

**Azure Portal → Application Insights → Transaction Search သို့ သွားပါ**

အောက်ပါတို့ကို မြင်ရမည်-
- ✅ အခြေအနေကုဒ်ပါသော HTTP တောင်းဆိုမှုများ
- ✅ တောင်းဆိုမှုကြာချိန် (တွင် ၃ စက္ကန့်နှင့်အထက် `/api/slow`)
- ✅ ခြွင်းချက်အသေးစိတ်များ `/api/error-test`
- ✅ စိတ်ကြိုက်မှတ်တမ်းစာတိုများ

---

## သင်ခန်းစာ ၂- စိတ်ကြိုက်တယ်လီမီထရီနှင့် ဖြစ်ရပ်များ

### လုပ်ငန်းဆိုင်ရာဖြစ်ရပ်များကို ခြေရာခံပါ

လုပ်ငန်းအတွက် အရေးကြီးသောဖြစ်ရပ်များအတွက် စိတ်ကြိုက်တယ်လီမီထရီ ထည့်သွင်းကြပါစို့။

**ဖိုင်- `src/telemetry.py`**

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

### စိတ်ကြိုက်ဖြစ်ရပ်များဖြင့် အက်ပ်လီကေးရှင်းကို အပ်ဒိတ်လုပ်ပါ

**ဖိုင်- `src/app.py` (မြှင့်တင်ထားသော)**

ဤလမ်းကြောင်းများကို ရှိပြီးသား Flask အက်ပ်လီကေးရှင်းတွင် ထည့်ပါ၊ ယခင် health/test လမ်းကြောင်းများကို ဆက်လက်ထားပါ။ ရှင်းလင်းစေရန် အောက်တွင် အက်ပ်သီးခြားတစ်ခုကို ပြထားသည်။ ယခုအခါ တယ်လီမီထရီစတင်ပြင်ဆင်မှုသည် `telemetry.py`ထဲတွင် ရှိပြီးဖြစ်သည်—exporter များကို နှစ်ကြိမ် စတင်ပြင်ဆင်ခြင်း မလုပ်ပါနှင့်။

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

### စိတ်ကြိုက်တယ်လီမီထရီကို စမ်းသပ်ပါ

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

**Azure Portal တွင် ကြည့်ပါ:**

Application Insights → Logs သို့ သွားပြီး အောက်ပါတို့ကို လုပ်ဆောင်ပါ-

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

## သင်ခန်းစာ ၃- မိုက်ခရိုဆားဗစ်များအတွက် ဖြန့်ဝေထားသော ခြေရာခံခြင်း

### ဝန်ဆောင်မှုများအကြား ခြေရာခံမှုကို ဖွင့်ပါ

ကိုက်ညီသော တိုင်းတာမှုနှင့် W3C trace-context ပေးပို့မှုရှိပါက Application Insights သည် ဝန်ဆောင်မှုများအနှံ့ရှိ တောင်းဆိုမှုများကို ဆက်စပ်ပေးသည်။ connection string တစ်ခုကို မျှဝေရုံဖြင့် parent-child span များကို မချိတ်ဆက်နိုင်ပါ။ အောက်ပါဗိသုကာအပိုင်းတွင် သင်အကောင်အထည်ဖော်ရမည့် module များကို ရည်ညွှန်းထားသည်။

**ဖိုင်- `infra/main.bicep`**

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

### အစမှအဆုံး transaction ကို ကြည့်ပါ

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

**အစမှအဆုံး trace ကို မေးမြန်းပါ:**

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

## သင်ခန်းစာ ၄- တိုက်ရိုက်မက်ထရစ်များနှင့် အချိန်နှင့်တစ်ပြေးညီ စောင့်ကြည့်ခြင်း

### တိုက်ရိုက်မက်ထရစ် ထုတ်လွှင့်မှုကို ဖွင့်ပါ

Live Metrics သည် SDK က ပံ့ပိုးပြီး ဖွင့်ထားသည့်အခါ အချိန်နှင့်နီးစပ်စွာ တယ်လီမီထရီကို ပေးသည်။ ၎င်းသည် latency SLA မဟုတ်ပါ။ အထက်ပါ Python OpenTelemetry ဖွဲ့စည်းမှုက `enable_live_metrics=True`.

**Live Metrics ကို ဝင်ကြည့်ပါ:**

```bash
# Get Application Insights resource
APPI_NAME=$(azd env get-values | grep APPLICATIONINSIGHTS_NAME | cut -d '=' -f2 | tr -d '"')

# Get resource group
RG_NAME=$(azd env get-values | grep AZURE_RESOURCE_GROUP | cut -d '=' -f2 | tr -d '"')

echo "Navigate to: Azure Portal → Resource Groups → $RG_NAME → $APPI_NAME → Live Metrics"
```

**အချိန်နှင့်တစ်ပြေးညီ မြင်ရမည့်အရာများ:**
- ✅ ဝင်လာသော တောင်းဆိုမှုနှုန်း (တောင်းဆိုမှုများ/စက္ကန့်)
- ✅ ထွက်သွားသော မှီခိုခေါ်ဆိုမှုများ
- ✅ ခြွင်းချက်အရေအတွက်
- ✅ CPU နှင့် memory အသုံးပြုမှု
- ✅ အသက်ဝင်နေသော server အရေအတွက်
- ✅ နမူနာတယ်လီမီထရီ

### စမ်းသပ်ရန် ဝန်ပမာဏ ဖန်တီးပါ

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

## လက်တွေ့လေ့ကျင့်ခန်းများ

### လေ့ကျင့်ခန်း ၁- သတိပေးချက်များ တည်ဆောက်ပါ ⭐⭐ (အလယ်အလတ်)

**ရည်မှန်းချက်**: အမှားနှုန်းမြင့်ခြင်းနှင့် တုံ့ပြန်မှုနှေးခြင်းအတွက် သတိပေးချက်များ ဖန်တီးပါ။

**လုပ်ဆောင်ရန်အဆင့်များ:**

1. **အမှားနှုန်းအတွက် သတိပေးချက် ဖန်တီးပါ:**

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

2. **တုံ့ပြန်မှုနှေးခြင်းအတွက် သတိပေးချက် ဖန်တီးပါ:**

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

3. **Bicep ဖြင့် သတိပေးချက် ဖန်တီးပါ (AZD အတွက် ပိုမိုနှစ်သက်သောနည်းလမ်း):**

**ဖိုင်- `infra/core/alerts.bicep`**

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

4. **သတိပေးချက်များကို စမ်းသပ်ပါ:**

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

**✅ အောင်မြင်မှုစံနှုန်းများ:**
- ✅ သတိပေးချက်များကို အောင်မြင်စွာ ဖန်တီးထားသည်
- ✅ သတ်မှတ်ကန့်သတ်ချက်များ ကျော်လွန်ပါက သတိပေးချက်များ ဖြစ်ပေါ်သည်
- ✅ Azure Portal တွင် သတိပေးချက်မှတ်တမ်းကို ကြည့်နိုင်သည်
- ✅ AZD ဖြန့်ချိမှုနှင့် ပေါင်းစည်းထားသည်

**ကြာချိန်**: မိနစ် ၂၀-၂၅

---

### လေ့ကျင့်ခန်း ၂- စိတ်ကြိုက်ဒက်ရှ်ဘုတ် ဖန်တီးပါ ⭐⭐ (အလယ်အလတ်)

**ရည်မှန်းချက်**: အက်ပ်လီကေးရှင်း၏ အဓိကမက်ထရစ်များကို ပြသသော ဒက်ရှ်ဘုတ်တစ်ခု တည်ဆောက်ပါ။

**လုပ်ဆောင်ရန်အဆင့်များ:**

1. **Azure Portal မှတစ်ဆင့် ဒက်ရှ်ဘုတ် ဖန်တီးပါ:**

ဤနေရာသို့ သွားပါ- Azure Portal → Dashboards → New Dashboard

2. **အဓိကမက်ထရစ်များအတွက် tile များ ထည့်ပါ:**

- တောင်းဆိုမှုအရေအတွက် (လွန်ခဲ့သော ၂၄ နာရီ)
- ပျမ်းမျှတုံ့ပြန်ချိန်
- အမှားနှုန်း
- အနှေးဆုံး လုပ်ဆောင်ချက် ၅ ခု
- အသုံးပြုသူများ၏ ပထဝီဝင်အလိုက် ဖြန့်ဝေမှု

3. **Bicep ဖြင့် ဒက်ရှ်ဘုတ် ဖန်တီးပါ:**

**ဖိုင်- `infra/core/dashboard.bicep`**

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

4. **ဒက်ရှ်ဘုတ်ကို ဖြန့်ချိပါ:**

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

**✅ အောင်မြင်မှုစံနှုန်းများ:**
- ✅ ဒက်ရှ်ဘုတ်တွင် အဓိကမက်ထရစ်များကို ပြသသည်
- ✅ Azure Portal ပင်မစာမျက်နှာတွင် pin လုပ်နိုင်သည်
- ✅ အချိန်နှင့်တစ်ပြေးညီ အပ်ဒိတ်ဖြစ်သည်
- ✅ AZD မှတစ်ဆင့် ဖြန့်ချိနိုင်သည်

**ကြာချိန်**: မိနစ် ၂၅-၃၀

---

### လေ့ကျင့်ခန်း ၃- AI ကို စောင့်ကြည့်ပါ/LLM အက်ပ်လီကေးရှင်း ⭐⭐⭐ (အဆင့်မြင့်)

**ရည်မှန်းချက်**: Microsoft Foundry Models အသုံးပြုမှုကို ခြေရာခံပါ (တိုကင်များ၊ ကုန်ကျစရိတ်များ၊ တုံ့ပြန်ချိန်).

**လုပ်ဆောင်ရန်အဆင့်များ:**

1. **AI စောင့်ကြည့်ရေး wrapper ဖန်တီးပါ:**

**ဖိုင်- `src/ai_telemetry.py`**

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

2. **စောင့်ကြည့်မှုပါသော client ကို အသုံးပြုပါ:**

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

3. **AI မက်ထရစ်များကို မေးမြန်းပါ:**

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

**✅ အောင်မြင်မှုစံနှုန်းများ:**
- ✅ OpenAI ခေါ်ဆိုမှုတိုင်းကို အလိုအလျောက် ခြေရာခံသည်
- ✅ တိုကင်အသုံးပြုမှုနှင့် ကုန်ကျစရိတ်များကို မြင်ရသည်
- ✅ တုံ့ပြန်ချိန်ကို စောင့်ကြည့်သည်
- ✅ ဘတ်ဂျက်သတိပေးချက်များ သတ်မှတ်နိုင်သည်

**ကြာချိန်**: မိနစ် ၃၅-၄၅

---

## ကုန်ကျစရိတ် အကောင်းဆုံးဖြစ်အောင် ပြုလုပ်ခြင်း

### နမူနာရွေးချယ်မှု နည်းဗျူဟာများ

တယ်လီမီထရီကို နမူနာရွေးချယ်ခြင်းဖြင့် ကုန်ကျစရိတ်ကို ထိန်းချုပ်ပါ-

```python
import os

# Configure before the one configure_azure_monitor() call in your process.
os.environ["OTEL_TRACES_SAMPLER"] = "microsoft.fixed_percentage"
os.environ["OTEL_TRACES_SAMPLER_ARG"] = "0.1" # 10% trace sampling
```

Trace sampling လုပ်ရုံဖြင့် တယ်လီမီထရီအမျိုးအစားတိုင်းကို ၉၀% လျှော့ချမည်မဟုတ်ပါ။ မက်ထရစ်များနှင့် သီးခြားထုတ်ပေးသော မှတ်တမ်းများအတွက် ၎င်းတို့၏ပမာဏကို သီးခြားထိန်းချုပ်ရန် လိုအပ်သည်။ ထုတ်လုပ်ရေးစနစ်တွင် အလုံးစုံတားမြစ်ခြင်းထက် စောင့်ကြည့်နိုင်မှုလိုအပ်ချက်အပေါ်မူတည်၍ နှုန်းကို ရွေးချယ်ပါ။

SDK sampling ကို အတိအကျ သတ်မှတ်ပါ၊ component ၏ `SamplingPercentage` property သည် Python OpenTelemetry sampler ကို ပြင်ဆင်သတ်မှတ်ခြင်းအစားထိုး မဖြစ်နိုင်ပါ။

### ဒေတာထိန်းသိမ်းကာလ

```bicep
resource logAnalytics 'Microsoft.OperationalInsights/workspaces@2022-10-01' = {
  name: logAnalyticsName
  properties: {
    retentionInDays: 30  // Minimum (cheapest)
    // Options: 30, 31, 60, 90, 120, 180, 270, 365, 550, 730
  }
}
```

### လစဉ်ကုန်ကျစရိတ် ခန့်မှန်းချက်များ

| ဒေတာပမာဏ | ထိန်းသိမ်းကာလ | လစဉ်ကုန်ကျစရိတ် |
|-------------|-----------|--------------|
| ၁ GB/လ | ရက် ၃၀ | ~$2-5 |
| ၅ GB/လ | ရက် ၃၀ | ~$10-15 |
| ၁၀ GB/လ | ရက် ၉၀ | ~$25-40 |
| ၅၀ GB/လ | ရက် ၉၀ | ~$100-150 |

ဤကိန်းဂဏန်းများသည် ဥပမာအတွက်သာဖြစ်ပြီး ဈေးနှုန်းကမ်းလှမ်းချက် မဟုတ်ပါ။ သင့်ဒေသနှင့် သဘောတူညီချက်အရ ထည့်သွင်းမှု၊ ထိန်းသိမ်းမှု၊ သတိပေးချက်နှင့် စမ်းသပ်မှုဈေးနှုန်းများကို စစ်ဆေးပါ။ အခမဲ့အသုံးပြုခွင့်ပမာဏများကို မျှဝေသုံးစွဲရပြီး/Azure Monitor ဈေးနှုန်းအလိုက် သတ်မှတ်ထားခြင်းဖြစ်သည်၊ Application Insights ရင်းမြစ်တိုင်းအတွက် အခမဲ့ SKU အာမခံချက် မဟုတ်ပါ။

---

## အသိပညာစစ်ဆေးရန်

### ၁။ အခြေခံပေါင်းစည်းမှု ✓

သင်၏နားလည်မှုကို စစ်ဆေးပါ-

- [ ] **မေးခွန်း ၁**: AZD က Application Insights ကို မည်သို့ပြင်ဆင်ပေးသနည်း။
  - **အဖြေ**: ပရောဂျက်၏ Bicep တွင် အတိအလင်းကြေညာထားသော စောင့်ကြည့်ရေးရင်းမြစ်များကို ၎င်းက ဖြန့်ချိပေးသည်/Terraform template များ။

- [ ] **မေးခွန်း ၂**: Application Insights ကို ဖွင့်ပေးသည့် ပတ်ဝန်းကျင်ပြောင်းလဲကိန်းမှာ ဘာလဲ။
  - **အဖြေ**: `APPLICATIONINSIGHTS_CONNECTION_STRING`

- [ ] **မေးခွန်း ၃**: အဓိကတယ်လီမီထရီအမျိုးအစား သုံးခုမှာ ဘာတွေလဲ။
  - **အဖြေ**: တောင်းဆိုမှုများ (HTTP ခေါ်ဆိုမှုများ)၊ မှီခိုမှုများ (ပြင်ပခေါ်ဆိုမှုများ)၊ ခြွင်းချက်များ (အမှားများ)

**လက်တွေ့စစ်ဆေးခြင်း:**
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

### ၂။ စိတ်ကြိုက်တယ်လီမီထရီ ✓

သင်၏နားလည်မှုကို စစ်ဆေးပါ-

- [ ] **မေးခွန်း ၁**: စိတ်ကြိုက်လုပ်ငန်းဖြစ်ရပ်များကို မည်သို့ခြေရာခံသနည်း။
  - **အဖြေ**: ဤသင်ခန်းစာ၏ wrapper သည် ဖွဲ့စည်းထားသော OTel မှတ်တမ်းများကို `event_name` attribute များဖြင့် ရေးသားပြီး ၎င်းတို့ကို `traces`တွင် မေးမြန်းနိုင်သည်။ ၎င်းတို့သည် အလိုအလျောက် `customEvents`.

- [ ] **မေးခွန်း ၂**: ဖြစ်ရပ်များနှင့် မက်ထရစ်များ ဘာကွာသနည်း။
  - **အဖြေ**: ဖြစ်ရပ်များသည် သီးခြားဖြစ်ပျက်မှုများဖြစ်ပြီး မက်ထရစ်များသည် ကိန်းဂဏန်းတိုင်းတာချက်များဖြစ်သည်

- [ ] **မေးခွန်း ၃**: ဝန်ဆောင်မှုများအနှံ့ တယ်လီမီထရီကို မည်သို့ဆက်စပ်သနည်း။
  - **အဖြေ**: Application Insights သည် ဆက်စပ်မှုအတွက် အလိုအလျောက် `operation_Id` ကို အသုံးပြုသည်

**လက်တွေ့စစ်ဆေးခြင်း:**
```kusto
// Verify custom events
traces
| where customDimensions.event_name != ""
| summarize count() by tostring(customDimensions.event_name)
```

---

### ၃။ ထုတ်လုပ်ရေးစောင့်ကြည့်ခြင်း ✓

သင်၏နားလည်မှုကို စစ်ဆေးပါ-

- [ ] **မေးခွန်း ၁**: နမူနာရွေးချယ်ခြင်းဆိုသည်မှာ ဘာလဲ၊ အဘယ်ကြောင့် အသုံးပြုသနည်း။
  - **အဖြေ**: နမူနာရွေးချယ်ခြင်းသည် ဒေတာပမာဏ (နှင့် ကုန်ကျစရိတ်ကို) တယ်လီမီထရီ၏ ရာခိုင်နှုန်းတစ်ခုကိုသာ ဖမ်းယူခြင်းဖြင့် လျှော့ချပေးသည်

- [ ] **မေးခွန်း ၂**: သတိပေးချက်များကို မည်သို့တည်ဆောက်သနည်း။
  - **အဖြေ**: Application Insights မက်ထရစ်များအပေါ် အခြေခံ၍ Bicep သို့မဟုတ် Azure Portal တွင် မက်ထရစ်သတိပေးချက်များကို အသုံးပြုပါ

- [ ] **မေးခွန်း ၃**: Log Analytics နှင့် Application Insights ဘာကွာသနည်း။
  - **အဖြေ**: Application Insights သည် ဒေတာများကို Log Analytics အလုပ်နေရာတွင် သိမ်းဆည်းပြီး App Insights က အက်ပ်လီကေးရှင်းအလိုက် မြင်ကွင်းများ ပံ့ပိုးပေးသည်

**လက်တွေ့စစ်ဆေးခြင်း:**
```bash
# Check the sampler configured for the running application, not only the ARM component.
az containerapp show --name "$APP_NAME" --resource-group "$RG_NAME" \
  --query "properties.template.containers[].env[?starts_with(name, 'OTEL_TRACES_SAMPLER')]"
```

---

## အကောင်းဆုံးကျင့်စဉ်များ

### ✅ လုပ်ဆောင်ရန်-

1. **ဆက်စပ်မှု ID များကို အသုံးပြုပါ**
   ```python
   logger.info('Processing order', extra={
           'order_id': order_id,
           'user_id': user_id
   })
   ```

2. **အရေးကြီးသော မက်ထရစ်များအတွက် သတိပေးချက်များ တည်ဆောက်ပါ**
   ```bicep
   // Error rate, slow responses, availability
   ```

3. **ဖွဲ့စည်းထားသော မှတ်တမ်းရေးသားမှုကို အသုံးပြုပါ**
   ```python
   # ✅ GOOD: Structured
   logger.info('User signup', extra={'user_id': 'pseudonymous-id'})
   
   # ❌ BAD: Unstructured
   logger.info(f'User 123 signed up')
   ```

4. **မှီခိုမှုများကို စောင့်ကြည့်ပါ**
   ```python
   # Automatically track database calls, HTTP requests, etc.
   ```

5. **ဖြန့်ချိမှုများအတွင်း Live Metrics ကို အသုံးပြုပါ**

### ❌ မလုပ်ရန်-

1. **အထိခိုက်မခံသော ဒေတာများကို log မလုပ်ပါနှင့်**
   ```python
   # ❌ BAD
   logger.info(f'Login: {username}:{password}')
   
   # ✅ GOOD
   logger.info('Login attempt', extra={'result': 'failed'})
   ```

2. **ပမာဏနှင့် ရောဂါရှာဖွေရေးလိုအပ်ချက်များကို မတိုင်းတာဘဲ sampling ကို မရွေးချယ်ပါနှင့်**
   ```python
   # ❌ Expensive
   # 100% traces may be appropriate for a small workload or investigation.
   
   # ✅ Cost-effective
   # A lower trace rate reduces visibility; validate coverage before enabling.
   ```

3. **dead letter queue များကို လျစ်လျူမရှုပါနှင့်**

4. **ဒေတာထိန်းသိမ်းထားမည့် ကာလကန့်သတ်ချက်များကို သတ်မှတ်ရန် မမေ့ပါနှင့်**

---

## ပြဿနာဖြေရှင်းခြင်း

### ပြဿနာ- Telemetry မပေါ်လာခြင်း

**ရောဂါရှာဖွေခြင်း:**
```bash
# Check connection string is set
azd env get-values | grep APPLICATIONINSIGHTS

# Check application logs via Azure Monitor
azd monitor --logs

# Or use Azure CLI for Container Apps:
az containerapp logs show --name $APP_NAME --resource-group $RG_NAME --tail 50
```

**ဖြေရှင်းနည်း:**
```bash
# Verify connection string in Container App
az containerapp show \
  --name $APP_NAME \
  --resource-group $RG_NAME \
  --query "properties.template.containers[0].env" \
  | grep -i applicationinsights
```

---

### ပြဿနာ- ကုန်ကျစရိတ်မြင့်မားခြင်း

**ရောဂါရှာဖွေခြင်း:**
```bash
# Query ingestion volume in the linked Log Analytics workspace.
# WORKSPACE_ID is the workspace customer ID (GUID), not its ARM resource ID.
az monitor log-analytics query --workspace "$WORKSPACE_ID" \
  --analytics-query "Usage | where TimeGenerated > ago(30d) | where IsBillable == true | summarize IngestedMB=sum(Quantity) by DataType"
```

**ဖြေရှင်းနည်း:**
- Sampling rate ကို လျှော့ချပါ
- ထိန်းသိမ်းထားမည့် ကာလကို လျှော့ချပါ
- အသေးစိတ်လွန်းသော logging ကို ဖယ်ရှားပါ

---

## ထပ်မံလေ့လာရန်

### တရားဝင်စာရွက်စာတမ်းများ
- [Application Insights ခြုံငုံသုံးသပ်ချက်](https://learn.microsoft.com/azure/azure-monitor/app/app-insights-overview)
- [Azure Monitor OpenTelemetry တပ်ဆင်ပြင်ဆင်မှု](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)
- [Kusto Query Language](https://learn.microsoft.com/azure/data-explorer/kusto/query/)
- [AZD စောင့်ကြည့်ခြင်း](https://learn.microsoft.com/azure/developer/azure-developer-cli/monitor-your-app)

### ဤသင်တန်း၏ နောက်တစ်ဆင့်များ
- ← ယခင်- [စတင်မတိုင်မီ စစ်ဆေးမှုများ](preflight-checks.md)
- → နောက်တစ်ခု- [ဖြန့်ချိရေး လမ်းညွှန်](../chapter-04-infrastructure/deployment-guide.md)
- 🏠 [သင်တန်း ပင်မစာမျက်နှာ](../../README.md)

### ဆက်စပ်ဥပမာများ
- [Microsoft Foundry Models ဥပမာ](../../../../examples/azure-openai-chat) - AI telemetry
- [Microservices ဥပမာ](../../../../examples/microservices) - Distributed tracing

---

## အနှစ်ချုပ်

**သင်လေ့လာခဲ့သည်များ:**
- ✅ AZD ဖြင့် Application Insights ကို အလိုအလျောက် စီစဉ်တပ်ဆင်ခြင်း
- ✅ စိတ်ကြိုက် telemetry (ဖြစ်ရပ်များ၊ မက်ထရစ်များ၊ မှီခိုမှုများ)
- ✅ Microservices များတစ်လျှောက် Distributed tracing
- ✅ တိုက်ရိုက်မက်ထရစ်များနှင့် အချိန်နှင့်တစ်ပြေးညီ စောင့်ကြည့်ခြင်း
- ✅ သတိပေးချက်များနှင့် ဒက်ရှ်ဘုတ်များ
- ✅ AI/LLM အက်ပ်လီကေးရှင်း စောင့်ကြည့်ခြင်း
- ✅ ကုန်ကျစရိတ် အကောင်းဆုံးဖြစ်အောင် လုပ်ဆောင်သည့် နည်းဗျူဟာများ

**အဓိက မှတ်သားစရာများ:**
1. **စောင့်ကြည့်ခြင်းကို တိတိကျကျ ကြေညာသတ်မှတ်ပါ** - AZD သည် သင့် template များကို ဖြန့်ချိပေးပြီး SDK instrumentation က telemetry ကို ပေးပို့သည်
2. **ဖွဲ့စည်းပုံတကျ မှတ်တမ်းရေးသားခြင်းကို အသုံးပြုပါ** - မေးမြန်းရှာဖွေမှု ပိုမိုလွယ်ကူစေသည်
3. **လုပ်ငန်းဆိုင်ရာ ဖြစ်ရပ်များကို ခြေရာခံပါ** - နည်းပညာဆိုင်ရာ မက်ထရစ်များသာမက
4. **AI ကုန်ကျစရိတ်များကို စောင့်ကြည့်ပါ** - token များနှင့် အသုံးစရိတ်ကို ခြေရာခံပါ
5. **သတိပေးချက်များကို စီစဉ်သတ်မှတ်ပါ** - တုံ့ပြန်နောက်ကျမည့်အစား ကြိုတင်ပြင်ဆင်ထားပါ
6. **ကုန်ကျစရိတ်များကို အကောင်းဆုံးဖြစ်အောင် လုပ်ဆောင်ပါ** - sampling နှင့် ထိန်းသိမ်းကာလ ကန့်သတ်ချက်များကို အသုံးပြုပါ

**နောက်တစ်ဆင့်များ:**
1. လက်တွေ့လေ့ကျင့်ခန်းများကို ပြီးမြောက်အောင်လုပ်ပါ
2. သင့် AZD ပရောဂျက်များတွင် Application Insights ကို ထည့်သွင်းပါ
3. သင့်အဖွဲ့အတွက် စိတ်ကြိုက်ဒက်ရှ်ဘုတ်များ ဖန်တီးပါ
4. လေ့လာပါ [ဖြန့်ချိရေး လမ်းညွှန်](../chapter-04-infrastructure/deployment-guide.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->