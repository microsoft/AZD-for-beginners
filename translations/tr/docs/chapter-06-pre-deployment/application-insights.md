# AZD ile Application Insights Entegrasyonu

⏱️ **Tahmini Süre**: 40-50 dakika | 💰 **Maliyet Etkisi**: ~$5-15/ay | ⭐ **Karmaşıklık**: Orta

**📚 Öğrenme Yol Haritası:**
- ← Önceki: [Ön Kontroller](preflight-checks.md) - Dağıtım öncesi doğrulama
- 🎯 **Şu Anda Buradasınız**: Application Insights Entegrasyonu (İzleme, telemetri, hata ayıklama)
- → Sonraki: [Dağıtım Kılavuzu](../chapter-04-infrastructure/deployment-guide.md) - Azure'a dağıtım
- 🏠 [Kurs Ana Sayfası](../../README.md)

---

## Neler Öğreneceksiniz

Bu dersi tamamladığınızda şunları yapabileceksiniz:
- Tanımlama **Application Insights** AZD altyapısında ve SDK enstrümantasyonunu yapılandırma
- Yapılandırma **dağıtık izleme** mikro hizmetler için
- Uygulama **özel telemetri** (metrikler, olaylar, bağımlılıklar)
- Kurulum **canlı metrikler** gerçek zamanlı izleme için
- Oluşturma **uyarılar ve panolar** AZD dağıtımlarından
- Üretim sorunlarında hata ayıklama **telemetri sorguları**
- İyileştirme **maliyetleri ve örneklemeyi** stratejileri
- İzleme **AI/LLM uygulamalarını** (belirteçler, gecikme, maliyetler)

## AZD ile Application Insights Neden Önemli?

### Zorluk: Üretim Ortamında Gözlemlenebilirlik

**Application Insights olmadan:**
```
❌ No visibility into production behavior
❌ Manual log aggregation across services
❌ Reactive debugging (wait for customer complaints)
❌ No performance metrics
❌ Cannot trace requests across services
❌ Unknown failure rates and bottlenecks
```

**Application Insights + AZD ile:**
```
✅ Automatic telemetry collection
✅ Centralized logs from all services
✅ Proactive issue detection
✅ End-to-end request tracing
✅ Performance metrics and insights
✅ Real-time dashboards
✅ AZD provisions the monitoring declared in your templates
```

**Benzetme**: Application Insights, uygulamanız için bir "kara kutu" uçuş kayıt cihazı ve kokpit göstergesi gibidir. Gerçek zamanlı olarak olup biten her şeyi görebilir ve yaşanan olayları yeniden inceleyebilirsiniz.

---

## Mimariye Genel Bakış

### AZD Mimarisi içinde Application Insights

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

### Otomatik Olarak Neler İzlenir?

Desteklenen otomatik enstrümantasyon, enstrümante edilmiş kitaplıkların isteklerini/ve bağımlılıklarını yakalar. Özel olaylar ve metrikler için uygulama kodu gerekir; kullanılabilirlik testleri ayrıca yapılandırılmalıdır. Kaynağın var olması, aşağıdaki her satırın toplanacağı anlamına gelmez.

| Telemetri Türü | Yakaladığı Veriler | Kullanım Alanı |
|----------------|------------------|----------|
| **İstekler** | HTTP istekleri, durum kodları, süre | API performansı izleme |
| **Bağımlılıklar** | Harici çağrılar (Veritabanı, API'ler, depolama) | Darboğazları belirleme |
| **Özel Durumlar** | Yığın izlemeleriyle yakalanan işlenmemiş hatalar | Hatalarda hata ayıklama |
| **Özel Olaylar** | İş olayları (kayıt olma, satın alma) | Analiz ve dönüşüm hunileri |
| **Metrikler** | Performans sayaçları, özel metrikler | Kapasite planlaması |
| **İzlemeler** | Önem derecesi içeren günlük iletileri | Hata ayıklama ve denetim |
| **Kullanılabilirlik** | Çalışma süresi ve yanıt süresi testleri | SLA izleme |

---

## Ön Koşullar

### Gerekli Araçlar

```bash
# Verify Azure Developer CLI
azd version
# Command reference baseline: azd 1.37.2

# Verify Azure CLI
az --version
# ✅ Expected: azure-cli 2.50.0 or higher
```

### Azure Gereksinimleri

- Etkin Azure aboneliği
- Oluşturma izinleri:
  - Application Insights kaynakları
  - Log Analytics çalışma alanları
  - Container Apps
  - Kaynak grupları

### Ön Bilgi Gereksinimleri

Şunları tamamlamış olmanız gerekir:
- [AZD Temelleri](../chapter-01-foundation/azd-basics.md) - Temel AZD kavramları
- [Yapılandırma](../chapter-03-configuration/configuration.md) - Ortam kurulumu
- [İlk Proje](../chapter-01-foundation/first-project.md) - Temel dağıtım

---

## Ders 1: AZD ile Otomatik Application Insights

### AZD, Application Insights'ı Nasıl Sağlar?

AZD, Application Insights'ı yalnızca projenin altyapısında tanımlandığında sağlar **tek başına izleme oluşturmaz veya uygulama kodunu enstrümante etmez.**. `azure.yaml` Örnek kapsamı

> **Örnek kapsamı:** Bu ders, eksiksiz bir proje değil, entegrasyon parçacıkları içerir `monitored-app` bu depoda. Dağıtımdan önce bir ana şablon ve parametre eşlemesi, bir Container Apps ortamı, kayıt defteri/görüntüsü ve kimlik yapılandırması, Dockerfile ve hizmet etiketleri sağlayın. Sonraki derslerde alternatif/uzantı parçacıkları gösterilir; bunların hepsi değiştirilmeden birlikte yapıştırılabilecek dosyalar değildir. Çalışır durumda bir [mikro hizmetler örneği](../../../../examples/microservices) çalıştırılabilir bir başlangıç noktası gerekiyorsa.

### Proje Yapısı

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

### Adım 1: AZD'yi Yapılandırma (azure.yaml)

**Dosya: `azure.yaml`**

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

Bu, dağıtılabilir hizmeti bildirir. Aşağıdaki Bicep ve SDK yapılandırması izlemeyi sağlar; azd bunları kendiliğinden eklemez.

---

### Adım 2: İzleme Altyapısı (Bicep)

**Dosya: `infra/core/monitoring.bicep`**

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

### Adım 3: Container App'i Application Insights'a Bağlama

**Dosya: `infra/app/api.bicep`**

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

### Adım 4: Telemetri İçeren Uygulama Kodu

**Dosya: `src/app.py`**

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

**Dosya: `src/requirements.txt`**

```txt
Flask
azure-monitor-opentelemetry
gunicorn
requests
openai
```

Bu bağımlılıkları projenizde çözüme kavuşturun, birlikte test edin ve oluşan sürümleri sabitleyin. Yeni projelerde kullanım dışı bırakılan OpenCensus Python dışa aktarıcıları yerine Azure Monitor OpenTelemetry kullanılmalıdır.

---

### Adım 5: Dağıtma ve Doğrulama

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

**✅ Beklenen çıktı:**
```json
{
  "status": "healthy",
  "monitoring": "enabled"
}
```

---

### Adım 6: Azure Portal'da Telemetriyi Görüntüleme

```bash
# Get Application Insights details
azd env get-values | grep APPLICATIONINSIGHTS

# Open in Azure Portal
az monitor app-insights component show \
  --app $(azd env get-values | grep APPLICATIONINSIGHTS_NAME | cut -d '=' -f2 | tr -d '"') \
  --resource-group $(azd env get-values | grep AZURE_RESOURCE_GROUP | cut -d '=' -f2 | tr -d '"') \
  --query "appId" -o tsv
```

**Azure Portal → Application Insights → İşlem Araması bölümüne gidin**

Şunları görmelisiniz:
- ✅ Durum kodlarıyla birlikte HTTP istekleri
- ✅ İstek süresi (3+ saniye `/api/slow`)
- ✅ Özel durum ayrıntıları `/api/error-test`
- ✅ Özel günlük iletileri

---

## Ders 2: Özel Telemetri ve Olaylar

### İş Olaylarını İzleme

İş açısından kritik olaylar için özel telemetri ekleyelim.

**Dosya: `src/telemetry.py`**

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

### Uygulamayı Özel Olaylarla Güncelleme

**Dosya: `src/app.py` (geliştirilmiş)**

Bu yolları mevcut Flask uygulamasına ekleyin; önceki sağlık/testi yollarını koruyun. Aşağıdaki kısaltılmış blok, açıklık için ayrı bir uygulama gösterir. Telemetri başlatma işlemi artık `telemetry.py`içinde yer alıyor; dışa aktarıcıları iki kez başlatmayın.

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

### Özel Telemetriyi Test Etme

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

**Azure Portal'da Görüntüleme:**

Application Insights → Günlükler'e gidin ve ardından şu sorguyu çalıştırın:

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

## Ders 3: Mikro Hizmetler için Dağıtık İzleme

### Hizmetler Arası İzlemeyi Etkinleştirme

Uyumlu enstrümantasyon ve W3C izleme bağlamı yayılımı sayesinde Application Insights, hizmetler arasındaki istekleri ilişkilendirir. Yalnızca bağlantı dizesini paylaşmak, üst-alt aralıkları oluşturmaz. Aşağıdaki mimari parçası, uygulamanız gereken modüllere başvurur.

**Dosya: `infra/main.bicep`**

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

### Uçtan Uca İşlemi Görüntüleme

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

**Uçtan uca izleme sorgusu:**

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

## Ders 4: Canlı Metrikler ve Gerçek Zamanlı İzleme

### Canlı Metrikler Akışını Etkinleştirme

Canlı Metrikler, desteklenip SDK tarafından etkinleştirildiğinde telemetriyi neredeyse gerçek zamanlı olarak sağlar. Bu bir gecikme SLA'sı değildir. Yukarıdaki Python OpenTelemetry kurulumu, `enable_live_metrics=True`.

**Canlı Metriklere Erişim:**

```bash
# Get Application Insights resource
APPI_NAME=$(azd env get-values | grep APPLICATIONINSIGHTS_NAME | cut -d '=' -f2 | tr -d '"')

# Get resource group
RG_NAME=$(azd env get-values | grep AZURE_RESOURCE_GROUP | cut -d '=' -f2 | tr -d '"')

echo "Navigate to: Azure Portal → Resource Groups → $RG_NAME → $APPI_NAME → Live Metrics"
```

**Gerçek zamanlı olarak görecekleriniz:**
- ✅ Gelen istek hızı (istek/saniye)
- ✅ Giden bağımlılık çağrıları
- ✅ Özel durum sayısı
- ✅ CPU ve bellek kullanımı
- ✅ Etkin sunucu sayısı
- ✅ Örneklenmiş telemetri

### Test için Yük Oluşturma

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

## Uygulamalı Alıştırmalar

### Alıştırma 1: Uyarıları Ayarlama ⭐⭐ (Orta)

**Amaç**: Yüksek hata oranları ve yavaş yanıtlar için uyarılar oluşturun.

**Adımlar:**

1. **Hata oranı için uyarı oluşturma:**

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

2. **Yavaş yanıtlar için uyarı oluşturma:**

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

3. **Bicep ile uyarı oluşturma (AZD için tercih edilir):**

**Dosya: `infra/core/alerts.bicep`**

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

4. **Uyarıları test etme:**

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

**✅ Başarı Ölçütleri:**
- ✅ Uyarılar başarıyla oluşturuldu
- ✅ Eşikler aşıldığında uyarılar tetikleniyor
- ✅ Uyarı geçmişi Azure Portal'da görüntülenebiliyor
- ✅ AZD dağıtımıyla tümleşik

**Süre**: 20-25 dakika

---

### Alıştırma 2: Özel Pano Oluşturma ⭐⭐ (Orta)

**Amaç**: Önemli uygulama metriklerini gösteren bir pano oluşturun.

**Adımlar:**

1. **Azure Portal aracılığıyla pano oluşturma:**

Şuraya gidin: Azure Portal → Panolar → Yeni Pano

2. **Önemli metrikler için kutucuklar ekleyin:**

- İstek sayısı (son 24 saat)
- Ortalama yanıt süresi
- Hata oranı
- En yavaş 5 işlem
- Kullanıcıların coğrafi dağılımı

3. **Bicep ile pano oluşturma:**

**Dosya: `infra/core/dashboard.bicep`**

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

4. **Panoyu dağıtma:**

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

**✅ Başarı Ölçütleri:**
- ✅ Pano önemli metrikleri gösteriyor
- ✅ Azure Portal ana sayfasına sabitlenebiliyor
- ✅ Gerçek zamanlı olarak güncelleniyor
- ✅ AZD aracılığıyla dağıtılabiliyor

**Süre**: 25-30 dakika

---

### Alıştırma 3: AI İzleme/LLM Uygulaması ⭐⭐⭐ (İleri)

**Amaç**: Microsoft Foundry Models kullanımını izleyin (belirteçler, maliyetler, gecikme).

**Adımlar:**

1. **AI izleme sarmalayıcısı oluşturma:**

**Dosya: `src/ai_telemetry.py`**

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

2. **İzlenen istemciyi kullanma:**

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

3. **AI metriklerini sorgulama:**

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

**✅ Başarı Ölçütleri:**
- ✅ Her OpenAI çağrısı otomatik olarak izleniyor
- ✅ Belirteç kullanımı ve maliyetler görülebiliyor
- ✅ Gecikme izleniyor
- ✅ Bütçe uyarıları ayarlanabiliyor

**Süre**: 35-45 dakika

---

## Maliyet Optimizasyonu

### Örnekleme Stratejileri

Telemetriyi örnekleyerek maliyetleri kontrol edin:

```python
import os

# Configure before the one configure_azure_monitor() call in your process.
os.environ["OTEL_TRACES_SAMPLER"] = "microsoft.fixed_percentage"
os.environ["OTEL_TRACES_SAMPLER_ARG"] = "0.1" # 10% trace sampling
```

İzleme örneklemesi, tüm telemetri kategorilerinin hacmini %90 azaltmaz. Metrikler ve bağımsız olarak yayımlanan günlükler için ayrı hacim denetimleri gerekir. Oranı, üretimde her şeyi yasaklamak yerine gözlemlenebilirlik gereksinimlerine göre belirleyin.

SDK örneklemesini açıkça ayarlayın; bileşenin `SamplingPercentage` özelliği, Python OpenTelemetry örnekleyicisini yapılandırmanın yerini tutmaz.

### Veri Saklama

```bicep
resource logAnalytics 'Microsoft.OperationalInsights/workspaces@2022-10-01' = {
  name: logAnalyticsName
  properties: {
    retentionInDays: 30  // Minimum (cheapest)
    // Options: 30, 31, 60, 90, 120, 180, 270, 365, 550, 730
  }
}
```

### Tahmini Aylık Maliyetler

| Veri Hacmi | Saklama Süresi | Aylık Maliyet |
|-------------|-----------|--------------|
| 1 GB/ay | 30 gün | ~$2-5 |
| 5 GB/ay | 30 gün | ~$10-15 |
| 10 GB/ay | 90 gün | ~$25-40 |
| 50 GB/ay | 90 gün | ~$100-150 |

Bu rakamlar örnek niteliğindedir, fiyat teklifi değildir. Bölgeniz ve sözleşmeniz için alım, saklama, uyarı ve test fiyatlarını doğrulayın; ücretsiz kullanım hakları paylaşılır/ve Azure Monitor fiyatlandırmasına göre kapsamlandırılır; her Application Insights kaynağı için garantili ücretsiz bir SKU değildir.

---

## Bilgi Kontrol Noktası

### 1. Temel Entegrasyon ✓

Anlayışınızı sınayın:

- [ ] **S1**: AZD, Application Insights'ı nasıl sağlar?
  - **C**: Projenin Bicep'te açıkça tanımladığı izleme kaynaklarını dağıtır/Terraform şablonları.

- [ ] **S2**: Application Insights'ı hangi ortam değişkeni etkinleştirir?
  - **C**: `APPLICATIONINSIGHTS_CONNECTION_STRING`

- [ ] **S3**: Üç ana telemetri türü nelerdir?
  - **C**: İstekler (HTTP çağrıları), Bağımlılıklar (harici çağrılar), Özel Durumlar (hatalar)

**Uygulamalı Doğrulama:**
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

### 2. Özel Telemetri ✓

Anlayışınızı sınayın:

- [ ] **S1**: Özel iş olaylarını nasıl izlersiniz?
  - **C**: Bu dersteki sarmalayıcı, yapılandırılmış OTel günlüklerini şu özelliklerle yazar: `event_name` öznitelikler; bu günlükler şu yerde sorgulanabilir: `traces`; bunlar otomatik olarak `customEvents`.

- [ ] **S2**: Olaylarla metrikler arasındaki fark nedir?
  - **C**: Olaylar tekil gerçekleşmelerdir; metrikler sayısal ölçümlerdir

- [ ] **S3**: Hizmetler arasındaki telemetriyi nasıl ilişkilendirirsiniz?
  - **C**: Application Insights, ilişkilendirme için otomatik olarak `operation_Id` kullanır

**Uygulamalı Doğrulama:**
```kusto
// Verify custom events
traces
| where customDimensions.event_name != ""
| summarize count() by tostring(customDimensions.event_name)
```

---

### 3. Üretim İzleme ✓

Anlayışınızı sınayın:

- [ ] **S1**: Örnekleme nedir ve neden kullanılır?
  - **C**: Örnekleme, veri hacmini azaltır (ve maliyeti düşürür) telemetrinin yalnızca belirli bir yüzdesini yakalayarak

- [ ] **S2**: Uyarıları nasıl ayarlarsınız?
  - **C**: Application Insights metriklerine dayalı olarak Bicep'te veya Azure Portal'da metrik uyarıları kullanın

- [ ] **S3**: Log Analytics ile Application Insights arasındaki fark nedir?
  - **C**: Application Insights verileri Log Analytics çalışma alanında depolar; App Insights uygulamaya özel görünümler sunar

**Uygulamalı Doğrulama:**
```bash
# Check the sampler configured for the running application, not only the ARM component.
az containerapp show --name "$APP_NAME" --resource-group "$RG_NAME" \
  --query "properties.template.containers[].env[?starts_with(name, 'OTEL_TRACES_SAMPLER')]"
```

---

## En İyi Uygulamalar

### ✅ YAPIN:

1. **İlişkilendirme kimlikleri kullanın**
   ```python
   logger.info('Processing order', extra={
           'order_id': order_id,
           'user_id': user_id
   })
   ```

2. **Kritik metrikler için uyarılar ayarlayın**
   ```bicep
   // Error rate, slow responses, availability
   ```

3. **Yapılandırılmış günlük kaydı kullanın**
   ```python
   # ✅ GOOD: Structured
   logger.info('User signup', extra={'user_id': 'pseudonymous-id'})
   
   # ❌ BAD: Unstructured
   logger.info(f'User 123 signed up')
   ```

4. **Bağımlılıkları izleyin**
   ```python
   # Automatically track database calls, HTTP requests, etc.
   ```

5. **Dağıtımlar sırasında Canlı Metrikleri kullanın**

### ❌ YAPMAYIN:

1. **Hassas verileri günlüğe kaydetmeyin**
   ```python
   # ❌ BAD
   logger.info(f'Login: {username}:{password}')
   
   # ✅ GOOD
   logger.info('Login attempt', extra={'result': 'failed'})
   ```

2. **Hacmi ve tanılama gereksinimlerini ölçmeden örnekleme seçmeyin**
   ```python
   # ❌ Expensive
   # 100% traces may be appropriate for a small workload or investigation.
   
   # ✅ Cost-effective
   # A lower trace rate reduces visibility; validate coverage before enabling.
   ```

3. **Ölü harf kuyruklarını göz ardı etmeyin**

4. **Veri saklama sınırlarını belirlemeyi unutmayın**

---

## Sorun giderme

### Sorun: Telemetri görünmüyor

**Tanı:**
```bash
# Check connection string is set
azd env get-values | grep APPLICATIONINSIGHTS

# Check application logs via Azure Monitor
azd monitor --logs

# Or use Azure CLI for Container Apps:
az containerapp logs show --name $APP_NAME --resource-group $RG_NAME --tail 50
```

**Çözüm:**
```bash
# Verify connection string in Container App
az containerapp show \
  --name $APP_NAME \
  --resource-group $RG_NAME \
  --query "properties.template.containers[0].env" \
  | grep -i applicationinsights
```

---

### Sorun: Yüksek maliyetler

**Tanı:**
```bash
# Query ingestion volume in the linked Log Analytics workspace.
# WORKSPACE_ID is the workspace customer ID (GUID), not its ARM resource ID.
az monitor log-analytics query --workspace "$WORKSPACE_ID" \
  --analytics-query "Usage | where TimeGenerated > ago(30d) | where IsBillable == true | summarize IngestedMB=sum(Quantity) by DataType"
```

**Çözüm:**
- Örnekleme oranını azaltın
- Saklama süresini kısaltın
- Ayrıntılı günlük kaydını kaldırın

---

## Daha Fazla Bilgi

### Resmî Belgeler
- [Application Insights'a Genel Bakış](https://learn.microsoft.com/azure/azure-monitor/app/app-insights-overview)
- [Azure Monitor OpenTelemetry kurulumu](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)
- [Kusto Sorgu Dili](https://learn.microsoft.com/azure/data-explorer/kusto/query/)
- [AZD İzleme](https://learn.microsoft.com/azure/developer/azure-developer-cli/monitor-your-app)

### Bu Kurstaki Sonraki Adımlar
- ← Önceki: [Ön Kontroller](preflight-checks.md)
- → Sonraki: [Dağıtım Kılavuzu](../chapter-04-infrastructure/deployment-guide.md)
- 🏠 [Kurs Ana Sayfası](../../README.md)

### İlgili Örnekler
- [Microsoft Foundry Modelleri Örneği](../../../../examples/azure-openai-chat) - Yapay zekâ telemetrisi
- [Mikro hizmetler örneği](../../../../examples/microservices) - Dağıtık izleme

---

## Özet

**Öğrendikleriniz:**
- ✅ AZD ile otomatik Application Insights sağlama
- ✅ Özel telemetri (olaylar, ölçümler, bağımlılıklar)
- ✅ Mikro hizmetler genelinde dağıtık izleme
- ✅ Canlı ölçümler ve gerçek zamanlı izleme
- ✅ Uyarılar ve panolar
- ✅ Yapay zekâ/LLM uygulama izleme
- ✅ Maliyet optimizasyonu stratejileri

**Önemli Çıkarımlar:**
1. **İzlemeyi açıkça bildirin** - AZD şablonlarınızı dağıtır; SDK enstrümantasyonu telemetri gönderir
2. **Yapılandırılmış günlük kaydı kullanın** - Sorgulamayı kolaylaştırır
3. **İş olaylarını izleyin** - Yalnızca teknik ölçümleri değil
4. **Yapay zekâ maliyetlerini izleyin** - Belirteçleri ve harcamaları izleyin
5. **Uyarıları ayarlayın** - Tepki vermek yerine önceden harekete geçin
6. **Maliyetleri optimize edin** - Örnekleme ve saklama sınırlarını kullanın

**Sonraki Adımlar:**
1. Uygulamalı alıştırmaları tamamlayın
2. AZD projelerinize Application Insights ekleyin
3. Ekibiniz için özel panolar oluşturun
4. Öğrenin [Dağıtım Kılavuzu](../chapter-04-infrastructure/deployment-guide.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->