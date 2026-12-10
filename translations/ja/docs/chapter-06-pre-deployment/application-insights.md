# AZD と Application Insights の統合

⏱️ <strong>推定時間</strong>: 40-50 分 | 💰 <strong>コストへの影響</strong>: 約 $5-15/月 | ⭐ <strong>複雑さ</strong>: 中級

**📚 学習パス:**
- ← 前へ: [事前チェック](preflight-checks.md) - デプロイ前の検証
- 🎯 <strong>現在の位置</strong>: Application Insights の統合 (監視、テレメトリ、デバッグ)
- → 次へ: [デプロイ ガイド](../chapter-04-infrastructure/deployment-guide.md) - Azure にデプロイ
- 🏠 [コース ホーム](../../README.md)

---

## 学習内容

このレッスンを完了すると、次のことができるようになります。
- AZD インフラストラクチャで **Application Insights** を宣言し、SDK のインストルメンテーションを構成する
- マイクロサービスの <strong>分散トレース</strong> を構成する
- **カスタム テレメトリ** (メトリック、イベント、依存関係) を実装する
- リアルタイム監視用の **ライブ メトリック** を設定する
- AZD デプロイから <strong>アラートとダッシュボード</strong> を作成する
- **テレメトリ クエリ** を使って本番環境の問題をデバッグする
- <strong>コストとサンプリング</strong> の戦略を最適化する
- **AI/LLM アプリケーション** (トークン、レイテンシ、コスト) を監視する

## AZD で Application Insights を使う重要性

### 課題: 本番環境の可観測性

**Application Insights がない場合:**
```
❌ No visibility into production behavior
❌ Manual log aggregation across services
❌ Reactive debugging (wait for customer complaints)
❌ No performance metrics
❌ Cannot trace requests across services
❌ Unknown failure rates and bottlenecks
```

**Application Insights + AZD がある場合:**
```
✅ Automatic telemetry collection
✅ Centralized logs from all services
✅ Proactive issue detection
✅ End-to-end request tracing
✅ Performance metrics and insights
✅ Real-time dashboards
✅ AZD provisions the monitoring declared in your templates
```

<strong>たとえ</strong>: Application Insights は、アプリケーション用の「ブラックボックス」フライト レコーダーとコックピット ダッシュボードを備えるようなものです。リアルタイムで起きていることをすべて確認でき、発生したインシデントを再現できます。

---

## アーキテクチャの概要

### AZD アーキテクチャにおける Application Insights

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

### 自動的に監視される内容

サポートされている自動インストルメンテーションでは、インストルメント化されたライブラリのリクエストと依存関係がキャプチャされます。カスタム イベントとメトリックにはアプリケーション コードが必要です。また、可用性テストは別途構成する必要があります。リソースが存在するだけで、以下のすべての行が収集されるわけではありません。

| テレメトリの種類 | キャプチャする内容 | ユース ケース |
|----------------|------------------|----------|
| <strong>リクエスト</strong> | HTTP リクエスト、状態コード、所要時間 | API パフォーマンスの監視 |
| <strong>依存関係</strong> | 外部呼び出し (DB、API、ストレージ) | ボトルネックの特定 |
| <strong>例外</strong> | スタック トレースを含む未処理エラー | 障害のデバッグ |
| **カスタム イベント** | ビジネス イベント (サインアップ、購入) | 分析とファネル |
| <strong>メトリック</strong> | パフォーマンス カウンター、カスタム メトリック | 容量計画 |
| <strong>トレース</strong> | 重大度を含むログ メッセージ | デバッグと監査 |
| <strong>可用性</strong> | 稼働時間と応答時間のテスト | SLA の監視 |

---

## 前提条件

### 必須ツール

```bash
# Verify Azure Developer CLI
azd version
# Command reference baseline: azd 1.37.2

# Verify Azure CLI
az --version
# ✅ Expected: azure-cli 2.50.0 or higher
```

### Azure の要件

- 有効な Azure サブスクリプション
- 次のリソースを作成する権限:
  - Application Insights リソース
  - Log Analytics ワークスペース
  - Container Apps
  - リソース グループ

### 必要な知識

次の内容を完了している必要があります。
- [AZD の基礎](../chapter-01-foundation/azd-basics.md) - AZD の主要な概念
- [構成](../chapter-03-configuration/configuration.md) - 環境のセットアップ
- [最初のプロジェクト](../chapter-01-foundation/first-project.md) - 基本的なデプロイ

---

## レッスン 1: AZD による Application Insights の自動設定

### AZD による Application Insights のプロビジョニング方法

AZD が Application Insights をプロビジョニングするのは、<strong>プロジェクトのインフラストラクチャで宣言されている場合に限ります</strong>。`azure.yaml` だけでは、監視リソースは作成されず、アプリケーション コードのインストルメンテーションも行われません。

> **例の範囲:** このレッスンには統合の断片が含まれていますが、このリポジトリ内の完全な `monitored-app` プロジェクトではありません。デプロイするには、メイン テンプレートとパラメーター マッピング、Container Apps 環境、レジストリ/イメージと ID の構成、Dockerfile、サービス タグを用意してください。後続のレッスンで示すのは代替または拡張の断片であり、すべてを変更せずに貼り合わせられるファイルではありません。実行可能な基準が必要な場合は、まず[マイクロサービスの例](../../../../examples/microservices)を使用してください。

### プロジェクト構造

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

### 手順 1: AZD の構成 (azure.yaml)

**ファイル: `azure.yaml`**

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

これにより、デプロイ可能なサービスを宣言します。次の Bicep と SDK の構成で監視を設定します。azd がこれらを暗黙的に追加することはありません。

---

### 手順 2: 監視インフラストラクチャ (Bicep)

**ファイル: `infra/core/monitoring.bicep`**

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

### 手順 3: Container App を Application Insights に接続する

**ファイル: `infra/app/api.bicep`**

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

### 手順 4: テレメトリを含むアプリケーション コード

**ファイル: `src/app.py`**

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

**ファイル: `src/requirements.txt`**

```txt
Flask
azure-monitor-opentelemetry
gunicorn
requests
openai
```

プロジェクトでこれらの依存関係を解決し、組み合わせてテストしてから、結果のバージョンを固定してください。新しいプロジェクトでは、廃止された OpenCensus Python エクスポーターではなく、Azure Monitor OpenTelemetry を使用してください。

---

### 手順 5: デプロイして確認する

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

**✅ 期待される出力:**
```json
{
  "status": "healthy",
  "monitoring": "enabled"
}
```

---

### 手順 6: Azure Portal でテレメトリを表示する

```bash
# Get Application Insights details
azd env get-values | grep APPLICATIONINSIGHTS

# Open in Azure Portal
az monitor app-insights component show \
  --app $(azd env get-values | grep APPLICATIONINSIGHTS_NAME | cut -d '=' -f2 | tr -d '"') \
  --resource-group $(azd env get-values | grep AZURE_RESOURCE_GROUP | cut -d '=' -f2 | tr -d '"') \
  --query "appId" -o tsv
```

**Azure Portal → Application Insights → トランザクション検索に移動**

次の内容が表示されます。
- ✅ 状態コードを含む HTTP リクエスト
- ✅ リクエスト所要時間 (`/api/slow` の場合は 3 秒以上)
- ✅ `/api/error-test` の例外の詳細
- ✅ カスタム ログ メッセージ

---

## レッスン 2: カスタム テレメトリとイベント

### ビジネス イベントを追跡する

ビジネス上重要なイベント用にカスタム テレメトリを追加しましょう。

**ファイル: `src/telemetry.py`**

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

### カスタム イベントでアプリケーションを更新する

**ファイル: `src/app.py` (拡張版)**

これらのルートを既存の Flask アプリケーションに追加し、先ほどのヘルス/テスト用ルートはそのまま残してください。以下の短縮したブロックでは、わかりやすさのために別のアプリを示しています。テレメトリの初期化は `telemetry.py` に置かれています。エクスポーターを二重に初期化しないでください。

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

### カスタム テレメトリをテストする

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

**Azure Portal で表示する:**

Application Insights → ログに移動して、次を実行します。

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

## レッスン 3: マイクロサービスの分散トレース

### サービス間トレースを有効にする

互換性のあるインストルメンテーションと W3C トレース コンテキストの伝播を使用すると、Application Insights はサービス間のリクエストを関連付けます。接続文字列を共有するだけでは、親子スパンは確立されません。以下のアーキテクチャの断片では、実装が必要なモジュールを参照しています。

**ファイル: `infra/main.bicep`**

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

### エンドツーエンドのトランザクションを表示する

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

**エンドツーエンド トレースのクエリ:**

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

## レッスン 4: ライブ メトリックとリアルタイム監視

### ライブ メトリック ストリームを有効にする

ライブ メトリックは、SDK でサポートされ有効になっている場合に、ほぼリアルタイムのテレメトリを提供します。レイテンシの SLA ではありません。上記の Python OpenTelemetry の設定では、`enable_live_metrics=True` を使用してオプトインしています。

**ライブ メトリックにアクセスする:**

```bash
# Get Application Insights resource
APPI_NAME=$(azd env get-values | grep APPLICATIONINSIGHTS_NAME | cut -d '=' -f2 | tr -d '"')

# Get resource group
RG_NAME=$(azd env get-values | grep AZURE_RESOURCE_GROUP | cut -d '=' -f2 | tr -d '"')

echo "Navigate to: Azure Portal → Resource Groups → $RG_NAME → $APPI_NAME → Live Metrics"
```

**リアルタイムで確認できる内容:**
- ✅ 受信リクエスト率 (リクエスト/秒)
- ✅ 送信依存関係呼び出し
- ✅ 例外数
- ✅ CPU とメモリの使用状況
- ✅ アクティブなサーバー数
- ✅ サンプル テレメトリ

### テスト用の負荷を生成する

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

## 実践演習

### 演習 1: アラートを設定する ⭐⭐ (中級)

<strong>目標</strong>: 高いエラー率や応答の遅さに対するアラートを作成する。

**手順:**

1. **エラー率のアラートを作成する:**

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

2. **応答の遅さに対するアラートを作成する:**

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

3. **Bicep でアラートを作成する (AZD では推奨):**

**ファイル: `infra/core/alerts.bicep`**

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

4. **アラートをテストする:**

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

**✅ 成功基準:**
- ✅ アラートが正常に作成される
- ✅ しきい値を超えるとアラートが発報される
- ✅ Azure Portal でアラート履歴を表示できる
- ✅ AZD デプロイと統合されている

<strong>所要時間</strong>: 20-25 分

---

### 演習 2: カスタム ダッシュボードを作成する ⭐⭐ (中級)

<strong>目標</strong>: 主要なアプリケーション メトリックを表示するダッシュボードを構築する。

**手順:**

1. **Azure Portal でダッシュボードを作成する:**

次の場所に移動します: Azure Portal → ダッシュボード → 新しいダッシュボード

2. **主要なメトリックのタイルを追加する:**

- リクエスト数 (過去 24 時間)
- 平均応答時間
- エラー率
- 最も遅い上位 5 件の操作
- ユーザーの地理的分布

3. **Bicep でダッシュボードを作成する:**

**ファイル: `infra/core/dashboard.bicep`**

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

4. **ダッシュボードをデプロイする:**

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

**✅ 成功基準:**
- ✅ ダッシュボードに主要なメトリックが表示される
- ✅ Azure Portal のホームにピン留めできる
- ✅ リアルタイムで更新される
- ✅ AZD でデプロイできる

<strong>所要時間</strong>: 25-30 分

---

### 演習 3: AI/LLM アプリケーションを監視する ⭐⭐⭐ (上級)

<strong>目標</strong>: Microsoft Foundry Models の使用状況 (トークン、コスト、レイテンシ) を追跡する。

**手順:**

1. **AI 監視ラッパーを作成する:**

**ファイル: `src/ai_telemetry.py`**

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

2. **監視対象のクライアントを使用する:**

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

3. **AI メトリックをクエリする:**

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

**✅ 成功基準:**
- ✅ すべての OpenAI 呼び出しが自動的に追跡される
- ✅ トークン使用量とコストを確認できる
- ✅ レイテンシが監視される
- ✅ 予算アラートを設定できる

<strong>所要時間</strong>: 35-45 分

---

## コストの最適化

### サンプリング戦略

テレメトリをサンプリングしてコストを抑えます。

```python
import os

# Configure before the one configure_azure_monitor() call in your process.
os.environ["OTEL_TRACES_SAMPLER"] = "microsoft.fixed_percentage"
os.environ["OTEL_TRACES_SAMPLER_ARG"] = "0.1" # 10% trace sampling
```

トレースのサンプリングによって、すべてのテレメトリ カテゴリが 90% 削減されるわけではありません。メトリックと個別に出力されるログには、それぞれ独自のボリューム制御が必要です。一律に本番環境で禁止するのではなく、可観測性の要件に応じてサンプリング率を選択してください。

SDK のサンプリングを明示的に設定してください。コンポーネントの `SamplingPercentage` プロパティは、Python OpenTelemetry サンプラーの構成の代わりにはなりません。

### データ保持期間

```bicep
resource logAnalytics 'Microsoft.OperationalInsights/workspaces@2022-10-01' = {
  name: logAnalyticsName
  properties: {
    retentionInDays: 30  // Minimum (cheapest)
    // Options: 30, 31, 60, 90, 120, 180, 270, 365, 550, 730
  }
}
```

### 月間コストの見積もり

| データ量 | 保持期間 | 月額コスト |
|-------------|-----------|--------------|
| 1 GB/月 | 30 日 | 約 $2-5 |
| 5 GB/月 | 30 日 | 約 $10-15 |
| 10 GB/月 | 90 日 | 約 $25-40 |
| 50 GB/月 | 90 日 | 約 $100-150 |

これらの数値は参考値であり、見積もり価格ではありません。取り込み、保持、アラート、テストの料金は、お住まいの地域と契約内容で確認してください。無料枠は Azure Monitor の料金体系に従って共有または適用範囲が定められており、Application Insights リソースごとに無料 SKU が保証されているわけではありません。

---

## 理解度チェック

### 1. 基本的な統合 ✓

理解度を確認しましょう。

- [ ] **Q1**: AZD はどのように Application Insights をプロビジョニングしますか?
  - **A**: プロジェクトの Bicep/Terraform テンプレートで明示的に宣言された監視リソースをデプロイします。

- [ ] **Q2**: Application Insights を有効にする環境変数は何ですか?
  - **A**: `APPLICATIONINSIGHTS_CONNECTION_STRING`

- [ ] **Q3**: 主なテレメトリの種類を 3 つ挙げてください。
  - **A**: リクエスト (HTTP 呼び出し)、依存関係 (外部呼び出し)、例外 (エラー)

**実践的な確認:**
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

### 2. カスタム テレメトリ ✓

理解度を確認しましょう。

- [ ] **Q1**: カスタム ビジネス イベントを追跡するにはどうすればよいですか?
  - **A**: このレッスンのラッパーは `event_name` 属性を含む構造化 OTel ログを書き込みます。これらは `traces` でクエリできますが、自動的に `customEvents` になるわけではありません。

- [ ] **Q2**: イベントとメトリックの違いは何ですか?
  - **A**: イベントは個別に発生する事象で、メトリックは数値による測定値です

- [ ] **Q3**: サービス間でテレメトリを関連付けるにはどうすればよいですか?
  - **A**: Application Insights は `operation_Id` を自動的に使用して関連付けます

**実践的な確認:**
```kusto
// Verify custom events
traces
| where customDimensions.event_name != ""
| summarize count() by tostring(customDimensions.event_name)
```

---

### 3. 本番環境の監視 ✓

理解度を確認しましょう。

- [ ] **Q1**: サンプリングとは何ですか? また、なぜ使用するのですか?
  - **A**: サンプリングは、テレメトリの一部のみをキャプチャすることでデータ量 (およびコスト) を削減します

- [ ] **Q2**: アラートはどのように設定しますか?
  - **A**: Application Insights のメトリックに基づいて、Bicep または Azure Portal でメトリック アラートを使用します

- [ ] **Q3**: Log Analytics と Application Insights の違いは何ですか?
  - **A**: Application Insights は Log Analytics ワークスペースにデータを保存し、App Insights はアプリケーション固有のビューを提供します

**実践的な確認:**
```bash
# Check the sampler configured for the running application, not only the ARM component.
az containerapp show --name "$APP_NAME" --resource-group "$RG_NAME" \
  --query "properties.template.containers[].env[?starts_with(name, 'OTEL_TRACES_SAMPLER')]"
```

---

## ベスト プラクティス

### ✅ 実施すること:

1. **相関 ID を使用する**
   ```python
   logger.info('Processing order', extra={
           'order_id': order_id,
           'user_id': user_id
   })
   ```

2. <strong>重要なメトリックのアラートを設定する</strong>
   ```bicep
   // Error rate, slow responses, availability
   ```

3. <strong>構造化ログを使用する</strong>
   ```python
   # ✅ GOOD: Structured
   logger.info('User signup', extra={'user_id': 'pseudonymous-id'})
   
   # ❌ BAD: Unstructured
   logger.info(f'User 123 signed up')
   ```

4. <strong>依存関係を監視する</strong>
   ```python
   # Automatically track database calls, HTTP requests, etc.
   ```

5. **デプロイ中にライブ メトリックを使用する**

### ❌ 避けること:

1. <strong>機密データをログに記録しない</strong>
   ```python
   # ❌ BAD
   logger.info(f'Login: {username}:{password}')
   
   # ✅ GOOD
   logger.info('Login attempt', extra={'result': 'failed'})
   ```

2. <strong>データ量と診断のニーズを測定せずにサンプリングを選択しない</strong>
   ```python
   # ❌ Expensive
   # 100% traces may be appropriate for a small workload or investigation.
   
   # ✅ Cost-effective
   # A lower trace rate reduces visibility; validate coverage before enabling.
   ```

3. <strong>デッドレターキューを無視しない</strong>

4. <strong>データ保持期間の上限を設定し忘れない</strong>

---

## トラブルシューティング

### 問題: テレメトリが表示されない

**診断:**
```bash
# Check connection string is set
azd env get-values | grep APPLICATIONINSIGHTS

# Check application logs via Azure Monitor
azd monitor --logs

# Or use Azure CLI for Container Apps:
az containerapp logs show --name $APP_NAME --resource-group $RG_NAME --tail 50
```

**解決策:**
```bash
# Verify connection string in Container App
az containerapp show \
  --name $APP_NAME \
  --resource-group $RG_NAME \
  --query "properties.template.containers[0].env" \
  | grep -i applicationinsights
```

---

### 問題: コストが高い

**診断:**
```bash
# Query ingestion volume in the linked Log Analytics workspace.
# WORKSPACE_ID is the workspace customer ID (GUID), not its ARM resource ID.
az monitor log-analytics query --workspace "$WORKSPACE_ID" \
  --analytics-query "Usage | where TimeGenerated > ago(30d) | where IsBillable == true | summarize IngestedMB=sum(Quantity) by DataType"
```

**解決策:**
- サンプリング率を下げる
- 保持期間を短縮する
- 詳細すぎるログ記録を削除する

---

## 詳細情報

### 公式ドキュメント
- [Application Insights の概要](https://learn.microsoft.com/azure/azure-monitor/app/app-insights-overview)
- [Azure Monitor OpenTelemetry のセットアップ](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)
- [Kusto クエリ言語](https://learn.microsoft.com/azure/data-explorer/kusto/query/)
- [AZD の監視](https://learn.microsoft.com/azure/developer/azure-developer-cli/monitor-your-app)

### このコースの次のステップ
- ← 前へ: [事前チェック](preflight-checks.md)
- → 次へ: [デプロイガイド](../chapter-04-infrastructure/deployment-guide.md)
- 🏠 [コースのホーム](../../README.md)

### 関連する例
- [Microsoft Foundry モデルの例](../../../../examples/azure-openai-chat) - AI テレメトリ
- [マイクロサービスの例](../../../../examples/microservices) - 分散トレース

---

## まとめ

**学んだこと:**
- ✅ AZD による Application Insights の自動プロビジョニング
- ✅ カスタムテレメトリ (イベント、メトリック、依存関係)
- ✅ マイクロサービス間の分散トレース
- ✅ ライブメトリックとリアルタイム監視
- ✅ アラートとダッシュボード
- ✅ AI/LLM アプリケーションの監視
- ✅ コスト最適化戦略

**重要なポイント:**
1. <strong>監視を明示的に宣言する</strong> - AZD はテンプレートをデプロイし、SDK の計装がテレメトリを送信する
2. <strong>構造化ログを使用する</strong> - クエリが容易になる
3. <strong>ビジネスイベントを追跡する</strong> - 技術的なメトリックだけにとどめない
4. **AI のコストを監視する** - トークン数と支出を追跡する
5. <strong>アラートを設定する</strong> - 事後対応ではなく、先回りして対応する
6. <strong>コストを最適化する</strong> - サンプリングと保持期間の上限を使用する

**次のステップ:**
1. 実践演習を完了する
2. AZD プロジェクトに Application Insights を追加する
3. チーム用のカスタムダッシュボードを作成する
4. [デプロイガイド](../chapter-04-infrastructure/deployment-guide.md)を学ぶ

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->