# AZD와 Application Insights 통합

⏱️ **예상 시간**: 40-50분 | 💰 **비용 영향**: 월 ~$5-15 | ⭐ <strong>복잡도</strong>: 중급

**📚 학습 경로:**
- ← 이전: [사전 검사](preflight-checks.md) - 배포 전 검증
- 🎯 **현재 위치**: Application Insights 통합(모니터링, 원격 분석, 디버깅)
- → 다음: [배포 가이드](../chapter-04-infrastructure/deployment-guide.md) - Azure에 배포
- 🏠 [과정 홈](../../README.md)

---

## 학습 내용

이 강의를 완료하면 다음을 할 수 있습니다.
- AZD 인프라에 <strong>Application Insights</strong>를 선언하고 SDK 계측 구성
- 마이크로서비스를 위한 **분산 추적** 구성
- **사용자 지정 원격 분석**(메트릭, 이벤트, 종속성) 구현
- 실시간 모니터링을 위한 **라이브 메트릭** 설정
- AZD 배포에서 **경고 및 대시보드** 생성
- <strong>원격 분석 쿼리</strong>로 프로덕션 문제 디버그
- **비용 및 샘플링** 전략 최적화
- **AI/LLM 애플리케이션**(토큰, 지연 시간, 비용) 모니터링

## AZD에서 Application Insights를 사용하는 이유

### 과제: 프로덕션 관측 가능성

**Application Insights가 없으면:**
```
❌ No visibility into production behavior
❌ Manual log aggregation across services
❌ Reactive debugging (wait for customer complaints)
❌ No performance metrics
❌ Cannot trace requests across services
❌ Unknown failure rates and bottlenecks
```

**Application Insights + AZD를 사용하면:**
```
✅ Automatic telemetry collection
✅ Centralized logs from all services
✅ Proactive issue detection
✅ End-to-end request tracing
✅ Performance metrics and insights
✅ Real-time dashboards
✅ AZD provisions the monitoring declared in your templates
```

<strong>비유</strong>: Application Insights는 애플리케이션의 "블랙박스" 비행 기록 장치이자 조종석 대시보드와 같습니다. 실시간으로 발생하는 모든 상황을 확인하고 모든 사고를 재생할 수 있습니다.

---

## 아키텍처 개요

### AZD 아키텍처의 Application Insights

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

### 자동으로 모니터링되는 항목

지원되는 자동 계측은 계측된 라이브러리의 요청/종속성을 캡처합니다. 사용자 지정 이벤트와 메트릭은 애플리케이션 코드가 필요하며, 가용성 테스트는 별도로 구성해야 합니다. 리소스가 존재한다고 해서 아래의 모든 항목이 수집되는 것은 아닙니다.

| 원격 분석 유형 | 캡처 내용 | 사용 사례 |
|----------------|------------------|----------|
| <strong>요청</strong> | HTTP 요청, 상태 코드, 지속 시간 | API 성능 모니터링 |
| <strong>종속성</strong> | 외부 호출(DB, API, 스토리지) | 병목 지점 식별 |
| <strong>예외</strong> | 스택 추적이 포함된 처리되지 않은 오류 | 실패 디버깅 |
| **사용자 지정 이벤트** | 비즈니스 이벤트(가입, 구매) | 분석 및 퍼널 |
| <strong>메트릭</strong> | 성능 카운터, 사용자 지정 메트릭 | 용량 계획 |
| <strong>추적</strong> | 심각도가 포함된 로그 메시지 | 디버깅 및 감사 |
| <strong>가용성</strong> | 가동 시간 및 응답 시간 테스트 | SLA 모니터링 |

---

## 사전 요구 사항

### 필수 도구

```bash
# Verify Azure Developer CLI
azd version
# Command reference baseline: azd 1.37.2

# Verify Azure CLI
az --version
# ✅ Expected: azure-cli 2.50.0 or higher
```

### Azure 요구 사항

- 활성 Azure 구독
- 다음 항목을 만들 수 있는 권한:
  - Application Insights 리소스
  - Log Analytics 작업 영역
  - Container Apps
  - 리소스 그룹

### 사전 지식

다음을 완료했어야 합니다.
- [AZD 기초](../chapter-01-foundation/azd-basics.md) - AZD 핵심 개념
- [구성](../chapter-03-configuration/configuration.md) - 환경 설정
- [첫 프로젝트](../chapter-01-foundation/first-project.md) - 기본 배포

---

## 강의 1: AZD에서 Application Insights 자동 구성

### AZD에서 Application Insights를 프로비저닝하는 방법

AZD는 **프로젝트의 인프라에 Application Insights가 선언된 경우에만** 이를 프로비저닝합니다. `azure.yaml`만으로는 모니터링 리소스가 만들어지거나 애플리케이션 코드가 계측되지 않습니다.

> **예제 범위:** 이 강의에는 통합 코드 조각이 포함되어 있으며, 이 저장소에 있는 완전한 `monitored-app` 프로젝트가 포함된 것은 아닙니다. 배포 전에 기본 템플릿과 매개 변수 매핑, Container Apps 환경, 레지스트리/이미지 및 ID 구성, Dockerfile, 서비스 태그를 제공하세요. 이후 강의에서는 대안/확장 코드 조각을 보여 줍니다. 변경 없이 모두 함께 붙여 넣을 수 있는 파일을 제공하는 것은 아닙니다. 실행 가능한 기본 구성이 필요하면 먼저 [마이크로서비스 예제](../../../../examples/microservices)를 사용하세요.

### 프로젝트 구조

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

### 1단계: AZD 구성(azure.yaml)

**파일: `azure.yaml`**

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

이는 배포 가능한 서비스를 선언합니다. 다음 Bicep 및 SDK 구성에서 모니터링을 제공하며, azd가 이를 암묵적으로 추가하지는 않습니다.

---

### 2단계: 모니터링 인프라(Bicep)

**파일: `infra/core/monitoring.bicep`**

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

### 3단계: Container App을 Application Insights에 연결

**파일: `infra/app/api.bicep`**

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

### 4단계: 원격 분석을 포함한 애플리케이션 코드

**파일: `src/app.py`**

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

**파일: `src/requirements.txt`**

```txt
Flask
azure-monitor-opentelemetry
gunicorn
requests
openai
```

프로젝트에서 이러한 종속성을 확인하고 함께 테스트한 다음 결과 버전을 고정하세요. 새 프로젝트에서는 사용이 중단된 OpenCensus Python 내보내기 도구 대신 Azure Monitor OpenTelemetry를 사용해야 합니다.

---

### 5단계: 배포 및 확인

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

**✅ 예상 출력:**
```json
{
  "status": "healthy",
  "monitoring": "enabled"
}
```

---

### 6단계: Azure Portal에서 원격 분석 보기

```bash
# Get Application Insights details
azd env get-values | grep APPLICATIONINSIGHTS

# Open in Azure Portal
az monitor app-insights component show \
  --app $(azd env get-values | grep APPLICATIONINSIGHTS_NAME | cut -d '=' -f2 | tr -d '"') \
  --resource-group $(azd env get-values | grep AZURE_RESOURCE_GROUP | cut -d '=' -f2 | tr -d '"') \
  --query "appId" -o tsv
```

**Azure Portal → Application Insights → 트랜잭션 검색으로 이동**

다음 항목이 표시됩니다.
- ✅ 상태 코드가 포함된 HTTP 요청
- ✅ 요청 지속 시간(`/api/slow`의 경우 3초 이상)
- ✅ `/api/error-test`의 예외 세부 정보
- ✅ 사용자 지정 로그 메시지

---

## 강의 2: 사용자 지정 원격 분석 및 이벤트

### 비즈니스 이벤트 추적

비즈니스에 중요한 이벤트를 위한 사용자 지정 원격 분석을 추가해 보겠습니다.

**파일: `src/telemetry.py`**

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

### 사용자 지정 이벤트로 애플리케이션 업데이트

**파일: `src/app.py` (개선됨)**

기존 Flask 애플리케이션에 이 경로를 추가하고 이전의 상태 확인/테스트 경로는 유지하세요. 아래의 축약된 코드는 명확성을 위해 별도의 앱을 보여 줍니다. 이제 원격 분석 초기화는 `telemetry.py`에 있으므로 내보내기를 두 번 초기화하지 마세요.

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

### 사용자 지정 원격 분석 테스트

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

**Azure Portal에서 보기:**

Application Insights → 로그로 이동한 다음 다음을 실행합니다.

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

## 강의 3: 마이크로서비스를 위한 분산 추적

### 서비스 간 추적 사용

호환되는 계측과 W3C 추적 컨텍스트 전파를 사용하면 Application Insights가 서비스 간 요청을 상호 연관시킵니다. 연결 문자열을 공유하는 것만으로는 부모-자식 스팬이 설정되지 않습니다. 다음 아키텍처 코드 조각에서는 직접 구현해야 하는 모듈을 참조합니다.

**파일: `infra/main.bicep`**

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

### 종단 간 트랜잭션 보기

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

**종단 간 추적 쿼리:**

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

## 강의 4: 라이브 메트릭 및 실시간 모니터링

### 라이브 메트릭 스트림 사용

Live Metrics는 SDK에서 지원하고 사용하도록 설정한 경우 거의 실시간으로 원격 분석을 제공합니다. 지연 시간 SLA는 아닙니다. 위의 Python OpenTelemetry 설정에서 `enable_live_metrics=True`을 사용해 옵트인합니다.

**라이브 메트릭에 액세스:**

```bash
# Get Application Insights resource
APPI_NAME=$(azd env get-values | grep APPLICATIONINSIGHTS_NAME | cut -d '=' -f2 | tr -d '"')

# Get resource group
RG_NAME=$(azd env get-values | grep AZURE_RESOURCE_GROUP | cut -d '=' -f2 | tr -d '"')

echo "Navigate to: Azure Portal → Resource Groups → $RG_NAME → $APPI_NAME → Live Metrics"
```

**실시간으로 확인할 수 있는 항목:**
- ✅ 들어오는 요청 속도(요청/초)
- ✅ 나가는 종속성 호출
- ✅ 예외 개수
- ✅ CPU 및 메모리 사용량
- ✅ 활성 서버 수
- ✅ 샘플 원격 분석

### 테스트를 위한 부하 생성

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

## 실습

### 실습 1: 경고 설정 ⭐⭐ (중급)

<strong>목표</strong>: 높은 오류율과 느린 응답에 대한 경고를 만듭니다.

**단계:**

1. **오류율 경고 만들기:**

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

2. **느린 응답 경고 만들기:**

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

3. **Bicep으로 경고 만들기(AZD에 권장):**

**파일: `infra/core/alerts.bicep`**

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

4. **경고 테스트:**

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

**✅ 성공 기준:**
- ✅ 경고가 성공적으로 생성됨
- ✅ 임계값을 초과하면 경고 발생
- ✅ Azure Portal에서 경고 기록을 볼 수 있음
- ✅ AZD 배포와 통합됨

<strong>시간</strong>: 20-25분

---

### 실습 2: 사용자 지정 대시보드 만들기 ⭐⭐ (중급)

<strong>목표</strong>: 주요 애플리케이션 메트릭을 보여 주는 대시보드를 만듭니다.

**단계:**

1. **Azure Portal에서 대시보드 만들기:**

다음으로 이동: Azure Portal → 대시보드 → 새 대시보드

2. **주요 메트릭 타일 추가:**

- 요청 수(지난 24시간)
- 평균 응답 시간
- 오류율
- 가장 느린 작업 상위 5개
- 사용자 지리적 분포

3. **Bicep으로 대시보드 만들기:**

**파일: `infra/core/dashboard.bicep`**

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

4. **대시보드 배포:**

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

**✅ 성공 기준:**
- ✅ 대시보드에 주요 메트릭이 표시됨
- ✅ Azure Portal 홈에 고정할 수 있음
- ✅ 실시간으로 업데이트됨
- ✅ AZD를 통해 배포 가능

<strong>시간</strong>: 25-30분

---

### 실습 3: AI/LLM 애플리케이션 모니터링 ⭐⭐⭐ (고급)

<strong>목표</strong>: Microsoft Foundry Models 사용량(토큰, 비용, 지연 시간)을 추적합니다.

**단계:**

1. **AI 모니터링 래퍼 만들기:**

**파일: `src/ai_telemetry.py`**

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

2. **모니터링 클라이언트 사용:**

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

3. **AI 메트릭 쿼리:**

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

**✅ 성공 기준:**
- ✅ 모든 OpenAI 호출이 자동으로 추적됨
- ✅ 토큰 사용량 및 비용 확인 가능
- ✅ 지연 시간 모니터링
- ✅ 예산 경고를 설정할 수 있음

<strong>시간</strong>: 35-45분

---

## 비용 최적화

### 샘플링 전략

원격 분석을 샘플링하여 비용을 제어합니다.

```python
import os

# Configure before the one configure_azure_monitor() call in your process.
os.environ["OTEL_TRACES_SAMPLER"] = "microsoft.fixed_percentage"
os.environ["OTEL_TRACES_SAMPLER_ARG"] = "0.1" # 10% trace sampling
```

추적 샘플링으로 모든 원격 분석 범주가 90% 줄어드는 것은 아닙니다. 메트릭과 별도로 내보내는 로그에는 각각의 볼륨 제어가 필요합니다. 프로덕션에서 일괄적으로 금지하기보다는 관측 가능성 요구 사항에 맞춰 비율을 선택하세요.

SDK 샘플링을 명시적으로 설정하세요. 구성 요소의 `SamplingPercentage` 속성은 Python OpenTelemetry 샘플러 구성의 대체 수단이 아닙니다.

### 데이터 보존 기간

```bicep
resource logAnalytics 'Microsoft.OperationalInsights/workspaces@2022-10-01' = {
  name: logAnalyticsName
  properties: {
    retentionInDays: 30  // Minimum (cheapest)
    // Options: 30, 31, 60, 90, 120, 180, 270, 365, 550, 730
  }
}
```

### 월별 비용 추정치

| 데이터 용량 | 보존 기간 | 월별 비용 |
|-------------|-----------|--------------|
| 월 1GB | 30일 | ~$2-5 |
| 월 5GB | 30일 | ~$10-15 |
| 월 10GB | 90일 | ~$25-40 |
| 월 50GB | 90일 | ~$100-150 |

이 수치는 참고용이며 견적이 아닙니다. 수집, 보존, 경고 및 테스트 요금은 지역과 계약에 따라 확인하세요. 무료 제공량은 Application Insights 리소스마다 무료 SKU가 보장되는 방식이 아니라 Azure Monitor 가격 책정에 따라 공유되거나 범위가 지정됩니다.

---

## 지식 확인

### 1. 기본 통합 ✓

이해도를 확인하세요.

- [ ] **Q1**: AZD는 Application Insights를 어떻게 프로비저닝하나요?
  - **A**: 프로젝트의 Bicep/Terraform 템플릿에 명시적으로 선언된 모니터링 리소스를 배포합니다.

- [ ] **Q2**: Application Insights를 사용하도록 설정하는 환경 변수는 무엇인가요?
  - **A**: `APPLICATIONINSIGHTS_CONNECTION_STRING`

- [ ] **Q3**: 세 가지 주요 원격 분석 유형은 무엇인가요?
  - **A**: 요청(HTTP 호출), 종속성(외부 호출), 예외(오류)

**실습 확인:**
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

### 2. 사용자 지정 원격 분석 ✓

이해도를 확인하세요.

- [ ] **Q1**: 사용자 지정 비즈니스 이벤트를 어떻게 추적하나요?
  - **A**: 이 강의의 래퍼는 `event_name` 특성이 포함된 구조화된 OTel 로그를 기록하며, `traces`에서 쿼리할 수 있습니다. 이러한 로그가 자동으로 `customEvents`이 되는 것은 아닙니다.

- [ ] **Q2**: 이벤트와 메트릭의 차이는 무엇인가요?
  - **A**: 이벤트는 개별적으로 발생하는 사항이고 메트릭은 수치 측정값입니다.

- [ ] **Q3**: 서비스 간 원격 분석을 어떻게 상호 연관시키나요?
  - **A**: Application Insights는 상관 관계에 `operation_Id`을 자동으로 사용합니다.

**실습 확인:**
```kusto
// Verify custom events
traces
| where customDimensions.event_name != ""
| summarize count() by tostring(customDimensions.event_name)
```

---

### 3. 프로덕션 모니터링 ✓

이해도를 확인하세요.

- [ ] **Q1**: 샘플링이란 무엇이며, 왜 사용하나요?
  - **A**: 샘플링은 원격 분석의 일부 비율만 캡처하여 데이터 용량(및 비용)을 줄입니다.

- [ ] **Q2**: 경고를 어떻게 설정하나요?
  - **A**: Application Insights 메트릭을 기반으로 Bicep 또는 Azure Portal에서 메트릭 경고를 사용합니다.

- [ ] **Q3**: Log Analytics와 Application Insights의 차이는 무엇인가요?
  - **A**: Application Insights는 Log Analytics 작업 영역에 데이터를 저장하며, App Insights는 애플리케이션별 보기를 제공합니다.

**실습 확인:**
```bash
# Check the sampler configured for the running application, not only the ARM component.
az containerapp show --name "$APP_NAME" --resource-group "$RG_NAME" \
  --query "properties.template.containers[].env[?starts_with(name, 'OTEL_TRACES_SAMPLER')]"
```

---

## 모범 사례

### ✅ 권장 사항:

1. **상관 관계 ID 사용**
   ```python
   logger.info('Processing order', extra={
           'order_id': order_id,
           'user_id': user_id
   })
   ```

2. **중요 메트릭에 대한 경고 설정**
   ```bicep
   // Error rate, slow responses, availability
   ```

3. **구조화된 로깅 사용**
   ```python
   # ✅ GOOD: Structured
   logger.info('User signup', extra={'user_id': 'pseudonymous-id'})
   
   # ❌ BAD: Unstructured
   logger.info(f'User 123 signed up')
   ```

4. **종속성 모니터링**
   ```python
   # Automatically track database calls, HTTP requests, etc.
   ```

5. **배포 중 라이브 메트릭 사용**

### ❌ 금지 사항:

1. **민감한 데이터를 기록하지 마세요**
   ```python
   # ❌ BAD
   logger.info(f'Login: {username}:{password}')
   
   # ✅ GOOD
   logger.info('Login attempt', extra={'result': 'failed'})
   ```

2. **볼륨과 진단 요구 사항을 측정하지 않고 샘플링을 선택하지 마세요**
   ```python
   # ❌ Expensive
   # 100% traces may be appropriate for a small workload or investigation.
   
   # ✅ Cost-effective
   # A lower trace rate reduces visibility; validate coverage before enabling.
   ```

3. **데드 레터 큐를 무시하지 마세요**

4. **데이터 보존 한도를 설정하는 것을 잊지 마세요**

---

## 문제 해결

### 문제: 원격 분석이 표시되지 않음

**진단:**
```bash
# Check connection string is set
azd env get-values | grep APPLICATIONINSIGHTS

# Check application logs via Azure Monitor
azd monitor --logs

# Or use Azure CLI for Container Apps:
az containerapp logs show --name $APP_NAME --resource-group $RG_NAME --tail 50
```

**해결 방법:**
```bash
# Verify connection string in Container App
az containerapp show \
  --name $APP_NAME \
  --resource-group $RG_NAME \
  --query "properties.template.containers[0].env" \
  | grep -i applicationinsights
```

---

### 문제: 높은 비용

**진단:**
```bash
# Query ingestion volume in the linked Log Analytics workspace.
# WORKSPACE_ID is the workspace customer ID (GUID), not its ARM resource ID.
az monitor log-analytics query --workspace "$WORKSPACE_ID" \
  --analytics-query "Usage | where TimeGenerated > ago(30d) | where IsBillable == true | summarize IngestedMB=sum(Quantity) by DataType"
```

**해결 방법:**
- 샘플링 비율 줄이기
- 보존 기간 단축
- 상세 로깅 제거

---

## 더 알아보기

### 공식 문서
- [Application Insights 개요](https://learn.microsoft.com/azure/azure-monitor/app/app-insights-overview)
- [Azure Monitor OpenTelemetry 설정](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)
- [Kusto 쿼리 언어](https://learn.microsoft.com/azure/data-explorer/kusto/query/)
- [AZD 모니터링](https://learn.microsoft.com/azure/developer/azure-developer-cli/monitor-your-app)

### 이 과정의 다음 단계
- ← 이전: [사전 점검](preflight-checks.md)
- → 다음: [배포 가이드](../chapter-04-infrastructure/deployment-guide.md)
- 🏠 [과정 홈](../../README.md)

### 관련 예제
- [Microsoft Foundry 모델 예제](../../../../examples/azure-openai-chat) - AI 원격 분석
- [마이크로서비스 예제](../../../../examples/microservices) - 분산 추적

---

## 요약

**배운 내용:**
- ✅ AZD를 사용한 자동 Application Insights 프로비저닝
- ✅ 사용자 지정 원격 분석(이벤트, 메트릭, 종속성)
- ✅ 마이크로서비스 전반의 분산 추적
- ✅ 라이브 메트릭 및 실시간 모니터링
- ✅ 경고 및 대시보드
- ✅ AI/LLM 애플리케이션 모니터링
- ✅ 비용 최적화 전략

**핵심 요점:**
1. **모니터링을 명시적으로 선언하세요** - AZD는 템플릿을 배포하고 SDK 계측은 원격 분석을 전송합니다
2. **구조화된 로깅을 사용하세요** - 쿼리가 더 쉬워집니다
3. **비즈니스 이벤트를 추적하세요** - 기술 메트릭에만 그치지 마세요
4. **AI 비용을 모니터링하세요** - 토큰과 지출을 추적하세요
5. **경고를 설정하세요** - 사후 대응이 아닌 선제적으로 대응하세요
6. **비용을 최적화하세요** - 샘플링 및 보존 한도를 사용하세요

**다음 단계:**
1. 실습을 완료하세요
2. AZD 프로젝트에 Application Insights를 추가하세요
3. 팀을 위한 사용자 지정 대시보드를 만드세요
4. [배포 가이드](../chapter-04-infrastructure/deployment-guide.md)를 알아보세요

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->