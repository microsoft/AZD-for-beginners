# AZD ಜೊತೆಗೆ ಅಪ್ಲಿಕೇಶನ್ ಇನ್‌ಸೈಟ್ಸ್ ಇಂಟಿಗ್ರೇಷನ್

⏱️ **ಅಂದಾಜು ಸಮಯ**: 40-50 ನಿಮಿಷಗಳು | 💰 **ವೆಚ್ಚದ ಪರಿಣಾಮ**: ~₹5-15/ತಿಂಗಳು | ⭐ **ಸಂಕೀರ್ಣತೆ**: ಮಧ್ಯಮ

**📚 ಅಧ್ಯಯನ ಮಾರ್ಗ:**
- ← ಹಿಂದಿನದು: [ಪ್ರೀಫ್ಲೈಟ್ ಚೆಕ್ಸ್](preflight-checks.md) - ಪೂರ್ವ-ವಿತರಣಾ ಪರಿಶೀಲನೆ
- 🎯 **ನೀವು ಇಲ್ಲಿ ಇದ್ದೀರಿ**: ಅಪ್ಲಿಕೇಶನ್ ಇನ್‌ಸೈಟ್ಸ್ ಇಂಟಿಗ್ರೇಷನ್ (ನಿಗಾ, ಟೆಲಿಮೆಟ್ರಿ, ಡಿಬಗಿಂಗು)
- → ಮುಂದಿನದು: [ವಿತರಣಾ ಮಾರ್ಗದರ್ಶಿ](../chapter-04-infrastructure/deployment-guide.md) - ಅಜೂರ್‌ಗೆ ವಿತರಿಸಿ
- 🏠 [ಪಾಠ्यಕ್ರಮದ ಮನೆ](../../README.md)

---

## ನೀವು ಏನು ಕಲಿಯುತ್ತೀರಿ

ಈ ಪಾಠವನ್ನು ಪೂರ್ಣಗೊಳಿಸುವ ಮೂಲಕ, ನೀವು:
- AZD ಮೂಲಸೌಕರ್ಯದಲ್ಲಿ **ಅಪ್ಲಿಕೇಶನ್ ಇನ್‌ಸೈಟ್ಸ್** ಘೋಷಣೆ ಮಾಡು ಮತ್ತು SDK ನಿರ್ವಹಣಾ ಸಾಧನನ್ನು ಹೊಂದಿಕೆ ಮಾಡು
- ಮೈಕ್ರೋಸರ್ವೀಸ್ಗಳಿಗಾಗಿ **ವಿತರಿತ ಟ್ರೇಸಿಂಗ್** ಅನ್ನು ಹೊಂದಿಕೆ ಮಾಡು
- **ಕಸ್ಟಮ್ ಟೆಲಿಮೆಟ್ರಿ** (ಮೆಟ್ರಿಕ್ಸ್, ಘಟನೆಗಳು, ಅವಲಂಬನೆಗಳು) ಅಳವಡಿಸು
- ನೈಮಿಷಿಕ ಆಗಮಾವಲೋಕನಕ್ಕೆ **ಲೈವ್ ಮೆಟ್ರಿಕ್ಸ್** ಸೆಟ್ ಮಾಡು
- AZD ವಿತರಣೆಗಳಿಂದ **ಎಚ್ಚರಿಕೆಗಳು ಮತ್ತು ಡ್ಯಾಶ್‌ಬೋರ್ಡ್‌ಗಳು** ರಚಿಸು
- **ಟೆಲಿಮೆಟ್ರಿ ಪ್ರಶ್ನೆಗಳನ್ನು** ಬಳಸಿ ಉತ್ಪಾದನಾ ಸಮಸ್ಯೆಗಳನ್ನು ಡಿಬಗ್ ಮಾಡು
- **ವೆಚ್ಚಗಳು ಮತ್ತು ಶ್ಯಾಂಪ್ಲಿಂಗ್** ತಂತ್ರಗಳನ್ನು ಗೌರವಿಸು
- **AI/LLM ಅಪ್ಲಿಕೇಶನ್‌ಗಳನ್ನು** (ಟೋಕನ್ಗಳು, ತಡತೆ, ವೆಚ್ಚಗಳು) ನಿಗಾ ಮಾಡು

## AZD ಜೊತೆಗೆ ಅಪ್ಲಿಕೇಶನ್ ಇನ್‌ಸೈಟ್ಸ್ ಯಾಕೆ ಮುಖ್ಯ

### ಸವಾಲು: ಉತ್ಪಾದನಾ ಗಾಯನೀಯತೆ

**ಅಪ್ಲಿಕೇಶನ್ ಇನ್‌ಸೈಟ್ಸ್ ಇಲ್ಲದೆ:**
```
❌ No visibility into production behavior
❌ Manual log aggregation across services
❌ Reactive debugging (wait for customer complaints)
❌ No performance metrics
❌ Cannot trace requests across services
❌ Unknown failure rates and bottlenecks
```

**ಅಪ್ಲಿಕೇಶನ್ ಇನ್‌ಸೈಟ್ಸ್ + AZD ಜೊತೆ:**
```
✅ Automatic telemetry collection
✅ Centralized logs from all services
✅ Proactive issue detection
✅ End-to-end request tracing
✅ Performance metrics and insights
✅ Real-time dashboards
✅ AZD provisions the monitoring declared in your templates
```

**ಉಪಮೆ**: ಅಪ್ಲಿಕೇಶನ್ ಇನ್‌ಸೈಟ್ಸ್ ಎಂದರೆ ನಿಮಗೆ "ಕಪ್ಪು ಪೆಟ್ಟಿಗೆ" ಫ್ಲೈಟ್ ರೆಕಾರ್ಡರ್ + ಕಾಕ್ಪಿಟ್ ಡ್ಯಾಶ್‌ಬೋರ್ಡ್ ಇದ್ದಂತೆ. ನೀವು ನೈಮಿಷಿಕವಾಗಿಯೇ ಎಲ್ಲವೂ ಕಾಣಬಹುದು ಮತ್ತು ಯಾವುದೇ ಘಟನೆ ಪುನರಾವರ್ತನೆ ಮಾಡಬಹುದು.

---

## ವಾಸ್ತುಶಿಲ್ಪ ಅವಲೋಕನ

### AZD ವಾಸ್ತುಶಿಲ್ಪದಲ್ಲಿ ಅಪ್ಲಿಕೇಶನ್ ಇನ್‌ಸೈಟ್ಸ್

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

### ಸ್ವಯಂ ಚಾಲಿತವಾಗಿ ಏನು ನಿಗಾ ಮಾಡಲಾಗುತ್ತದೆ

ಬೆಂಬಲಿತ ಸ್ವಯಂ-ಸ್ವಾಧೀನ ಸಾಧನವು ಸ್ಪಷ್ಟಗೊಳಿಸಲಾಗಿದೆ. ಕಸ್ಟಮ್ ಘಟನೆಗಳು ಮತ್ತು ಮೆಟ್ರೀಯುಗಳು ಅಪ್ಲಿಕೇಶನ್ ಕೋಡ್ ಅಗತ್ಯವಿದೆ; ಲಭ್ಯತೆ ಪರೀಕ್ಷೆಗಳು ಬೇರೆಯಾಗಿ ಹೊಂದಿಕೆ ಮಾಡಬೇಕು. ಸಂಪನ್ಮೂಲವಿದ್ದರೂ ಪ್ರತಿಯೊಂದು ಸಾಲನ್ನು ಹಿಡಿಯುವುದಿಲ್ಲ.

| ಟೆಲಿಮೆಟ್ರಿ ಪ್ರಕಾರ | ಏನು ಹಿಡಿಯುತ್ತದೆ | ಬಳಕೆ ಪ್ರಕರಣ |
|----------------|------------------|----------|
| **ಕೋರಿಕೆಗಳು** | HTTP ಕೋರಿಕೆಗಳು, ಸ್ಥಿತಿ ಕೋಡ್‌ಗಳು, ಅವಧಿ | API ಕಾರ್ಯಕ್ಷಮತೆ ನಿಗಾ |
| **ಅವಲಂಬನೆಗಳು** | ಬಾಹ್ಯ ಕರೆಗಳು (ಡಿಬಿ, APIಗಳು, ಸಂಗ್ರಹಣೆ) | ಅಡಚಣೆ ಗುರುತಿಸು |
| **ತ್ಯಜನೆಗಳು** | ನಿಭಾಯಿಸಲಾಗದ ದೋಷಗಳು ಸ್ಟ್ಯಾಕ್ ಟ್ರೇಸ್‌ಗಳೊಂದಿಗೆ | ದೋಷ ಪರಿಹಾರ |
| **ಕಸ್ಟಮ್ ಘಟನೆಗಳು** | ವ್ಯವಹಾರ ಘಟನೆಗಳು (ಸ್ಯೈನ್ ಅಪ್, ಖರೀದಿ) | ವಿಶ್ಲೇಷಣೆ ಮತ್ತು ಫನ್ನೆಲ್‌ಗಳು |
| **ಮೆಟ್ರಿಕ್ಸ್** | ಕಾರ್ಯಕ್ಷಮತೆ ಕೌಂಟರ್ಗಳು, ಕಸ್ಟಮ್ ಮೆಟ್ರಿಕ್ಸ್ | ಸಾಮರ್ಥ್ಯ ಯೋಜನೆ |
| **ಟ್ರೆಸಸ್** | ಗಂಭೀರತೆಯೊಂದಿಗೆ ಲಾಗ್ ಸಂದೇಶಗಳು | ಡಿಬಗ್ ಮತ್ತು ಪರಿಶೀಲನೆ |
| **ಲಭ್ಯತೆ** | ಅಪ್‌ಟೈಮ್ ಮತ್ತು ಪ್ರತಿಕ್ರಿಯಾ ಸಮಯ ಪರೀಕ್ಷೆಗಳು | SLA ನಿಗಾ |

---

## ಪೂರ್ವಾಪೇಕ್ಷೆಗಳು

### ಅಗತ್ಯ ಸಾಧನಗಳು

```bash
# Verify Azure Developer CLI
azd version
# Command reference baseline: azd 1.37.2

# Verify Azure CLI
az --version
# ✅ Expected: azure-cli 2.50.0 or higher
```

### ಅಜೂರ್ ಅಗತ್ಯಗಳು

- ಸಕ್ರಿಯ ಅಜೂರ್ ಚಂದಾದಾರಿಕೆ
- ರಚಿಸಲು ಅನುಮತಿಗಳು:
  - ಅಪ್ಲಿಕೇಶನ್ ಇನ್‌ಸೈಟ್ಸ್ ಸಂಪನ್ಮೂಲಗಳು
  - ಲಾಗ್ ಅನಾಲಿಟಿಕ್ಸ್ ಕಾರ್ಮಿಕ ಪ್ರದೇಶಗಳು
  - ಕಂಟೈನರ್ ಅಪ್ಲಿಕೇಶನ್ಗಳು
  - ಸಂಪನ್ಮೂಲ ಗುಂಪುಗಳು

### ಜ್ಞಾನ ಪೂರ್ವಾಪೇಕ್ಷೆಗಳು

ನೀವು ಪೂರ್ಣಗೊಳಿಸಿರಬೇಕು:
- [AZD ಮೂಲಗಳು](../chapter-01-foundation/azd-basics.md) - ಮುಕ್ಯ AZD ಕಲ್ಪನೆಗಳು
- [ಹೊಂದಿಕೆ](../chapter-03-configuration/configuration.md) - ವಾತಾವರಣ ಸಿದ್ಧತೆ
- [ಮುಖ್ಯ ಯೋಜನೆ](../chapter-01-foundation/first-project.md) - ಮೂಲ ವಿತರಣೆ

---

## ಪಾಠ 1: AZD ಜೊತೆ ಸ್ವಯಂಚಾಲಿತ ಅಪ್ಲಿಕೇಶನ್ ಇನ್‌ಸೈಟ್ಸ್

### AZD ಅಪ್ಲಿಕೇಶನ್ ಇನ್‌ಸೈಟ್ಸ್ ಅನ್ನು ಹೇಗೆ ಒದಗಿಸುತ್ತದೆ

AZD ಅಪ್ಲಿಕೇಶನ್ ಇನ್‌ಸೈಟ್ಸ್ ಒದಗಿಸುವುದು **ಪ್ರಾಜೆಕ್ಟ್ ಮೂಲಸೌಕರ್ಯ ಅದನ್ನು ಘೋಷಿಸಿದಾಗ ಮಾತ್ರ**. `azure.yaml` ಮಾತ್ರವೇ ನಿಗಾ ಅಥವಾ ಅಪ್ಲಿಕೇಶನ್ ಕೋಡ್ ಸಾಧನವನ್ನೂ ನಿರ್ಮಿಸುವುದಿಲ್ಲ.

> **ಉದಾಹರಣೆ ವ್ಯಾಪ್ತಿ:** ಈ ಪಾಠವು ಇಂಟಿಗ್ರೇಷನ್ ತುಂಡುಗಳನ್ನು ಒಳಗೊಂಡಿದೆ, ಪೂರ್ಣ `monitored-app` ಪ್ರಾಜೆಕ್ಟ್ ಇಲ್ಲ. ಮುಖ್ಯ ಟೆಂಪ್ಲೇಟ್ ಮತ್ತು ಪರಿಮಾಣ ನಕ್ಷೆ, ಕಂಟೈನರ್ ಅಪ್ಲಿಕೇಶನ್ಸ್ ವಾತಾವರಣ, ರಿಜಿಸ್ಟ್ರಿ/ಚಿತ್ರ ಮತ್ತು ಗುರುತಿನ ಸಂರಚನೆ, ಡೋಕರ್ಫೈಲ್ ಹಾಗೂ ಸೇವಾ ಟ್ಯಾಗ್‌ಗಳನ್ನು ವಿತರಿಸುವ ಮೊದಲು ಒದಗಿಸಿ. ನಂತರ ಪಾಠಗಳಲ್ಲಿನ ವಿಭಿನ್ನ/ವಿಸ್ತರಣಾ ತುಂಡುಗಳನ್ನು ಮಾತ್ರ ತೋರಿಸಲಾಗುತ್ತದೆ, ಬದಲಾವಣೆ ಇಲ್ಲದೆ ಒಂದೇ ಬಾರಿ ಹಾಕಬಹುದಾದ ಕಡತಗಳಲ್ಲ. ನೀವು ಲಭ್ಯವಿರುವ [ಮೈಕ್ರೋಸರ್ವೀಸ್ ಉದಾಹರಣೆಯ](../../../../examples/microservices)ೊಂದಿಗೆ ಪ್ರಾರಂಭಿಸಿ.

### ಪ್ರಾಜೆಕ್ಟ್ ರಚನೆ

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

### ಹಂತ 1: AZD (azure.yaml) ಅನ್ನು ಹೊಂದಿಸು

**ಫೈಲ್: `azure.yaml`**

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

ಇದು ವಿತರಿಸಬಹುದಾದ ಸೇವೆಯನ್ನು ಘೋಷಿಸುತ್ತದೆ. ಕೆಳಗಿನ Bicep ಮತ್ತು SDK ಹೊಂದಿಕೆ ನಿಗಾವಲನವನ್ನು ಒದಗಿಸುತ್ತದೆ; azd ಅವುಗಳನ್ನು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಸೇರಿಸುವುದಿಲ್ಲ.

---

### ಹಂತ 2: ನಿಗಾ ಮೂಲಸೌಕರ್ಯ (Bicep)

**ಫೈಲ್: `infra/core/monitoring.bicep`**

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

### ಹಂತ 3: ಕಂಟೈನರ್ ಅಪ್ಲಿಕೇಶನ್ ಅನ್ನು ಅಪ್ಲಿಕೇಶನ್ ಇನ್‌ಸೈಟ್ಸ್‌ಗೆ ಸಂಪರ್ಕಿಸು

**ಫೈಲ್: `infra/app/api.bicep`**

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

### ಹಂತ 4: ಟೆಲಿಮೆಟ್ರಿಯೊಂದಿಗೆ ಅಪ್ಲಿಕೇಶನ್ ಕೋಡ್

**ಫೈಲ್: `src/app.py`**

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

**ಫೈಲ್: `src/requirements.txt`**

```txt
Flask
azure-monitor-opentelemetry
gunicorn
requests
openai
```

ನಿಮ್ಮ ಪ್ರಾಜೆಕ್ಟ್‌ನಲ್ಲಿ ಈ ಅವಲಂಬನೆಗಳನ್ನು ಪರಿಹರಿಸಿ, ಒಟ್ಟಿಗೆ ಪರೀಕ್ಷಿಸಿ ಮತ್ತು ಫಲಿತಾಂಶ ಸಂಸ್ಕರಣೆಗಳನ್ನು ಲಾಕ್ ಮಾಡಿ. ಹೊಸ ಪ್ರಾಜೆಕ್ಟ್‌ಗಳು ಹೆಚ್ಚಾಗಿ Azure Monitor OpenTelemetry ಬಳಕೆ ಮಾಡಬೇಕು, ನಿವೃತ್ತ OpenCensus Python ರಫ್ತಿದಾರರನ್ನು ಅಲ್ಲ.

---

### ಹಂತ 5: ವಿತರಿಸಿ ಮತ್ತು ಪರಿಶೀಲಿಸಿ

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

**✅ ನಿರೀಕ್ಷಿತ ಫಲಿತಾಂಶ:**
```json
{
  "status": "healthy",
  "monitoring": "enabled"
}
```

---

### ಹಂತ 6: ಅಜೂರ್ ಪೋರ್ಟಲ್‌ನಲ್ಲಿ ಟೆಲಿಮೆಟ್ರಿಯನ್ನು ವೀಕ್ಷಿಸಿ

```bash
# Get Application Insights details
azd env get-values | grep APPLICATIONINSIGHTS

# Open in Azure Portal
az monitor app-insights component show \
  --app $(azd env get-values | grep APPLICATIONINSIGHTS_NAME | cut -d '=' -f2 | tr -d '"') \
  --resource-group $(azd env get-values | grep AZURE_RESOURCE_GROUP | cut -d '=' -f2 | tr -d '"') \
  --query "appId" -o tsv
```

**ನಡೆದುಕೊಳ್ಳಿ ಅಜೂರ್ ಪೋರ್ಟಲ್ → ಅಪ್ಲಿಕೇಶನ್ ಇನ್‌ಸೈಟ್ಸ್ → ಟ್ರಾನ್ಸಾಕ್ಷನ್ ಹುಡುಕಾಟ**

ನೀವು ನೋಡಬೇಕಾದವು:
- ✅ ಸ್ಥಿತಿ ಕೋಡ್‌ಗಳೊಂದಿಗೆ HTTP ಕೋರಿಕೆಗಳು
- ✅ ಕೋರಿಕೆಯ ಅವಧಿ (`/api/slow`ಗೆ 3+ ಸೆಕೆಂಡುಗಳು)
- ✅ `/api/error-test`ನಿಂದ ಹೊರತಾಗಿ ವಿವರಗಳು
- ✅ ಕಸ್ಟಮ್ ಲಾಗ್ ಸಂದೇಶಗಳು

---

## ಪಾಠ 2: ಕಸ್ಟಮ್ ಟೆಲಿಮೆಟ್ರಿ ಮತ್ತು ಘಟನೆಗಳು

### ವ್ಯವಹಾರ ಘಟನೆಗಳನ್ನು ಗಮನಿಸಿ

ವ್ಯವಹಾರದ ಪ್ರಮುಖ ಘಟನೆಗಳಿಗಾಗಿ ಕಸ್ಟಮ್ ಟೆಲಿಮೆಟ್ರಿ ಸೇರಿಸೋಣ.

**ಫೈಲ್: `src/telemetry.py`**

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

### ಕಸ್ಟಮ್ ಘಟನೆಗಳೊಂದಿಗೆ ಅಪ್ಲಿಕೇಶನ್ ಅನ್ನು ನವೀಕರಿಸಿ

**ಫೈಲ್: `src/app.py` (ವೃದ್ಧಿಪಡಿಸಿದ)**

ಇವುಗಳಿಂದ ಇರುತ್ತಿರುವ ಫ್ಲಾಸ್ಕ್ ಅಪ್ಲಿಕೇಶನ್‌ಗೆ ಹೊಸ ಮಾರ್ಗಗಳನ್ನು ಸೇರಿಸಿ; ಹಳೆಯ ಆರೋಗ್ಯ ಮತ್ತು ಪರೀಕ್ಷಾ ಮಾರ್ಗಗಳನ್ನು ಉಳಿಸಿರಿ. ಕೆಳಗಿನ ಸಂಕ್ಷಿಪ್ತ ಬ್ಲಾಕ್ ಸ್ಪಷ್ಟತೆಗೆ ಬೇರೆ ಅಪ್ಲಿಕೇಶನನ್ನು ತೋರಿಸುತ್ತದೆ. ಟೆಲಿಮೆಟ್ರಿ ಪ್ರಾರಂಭ ಈಗ `telemetry.py` ನಲ್ಲಿ ಇರುತ್ತದೆ — ರಫ್ತಿದಾರರನ್ನು ಎರಡು ಬಾರಿ ಪ್ರಾರಂಭಿಸಬೇಡಿ.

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

### ಕಸ್ಟಮ್ ಟೆಲಿಮೆಟ್ರಿ ಪರೀಕ್ಷಿಸಿ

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

**ಅಜೂರ್ ಪೋರ್ಟಲ್‌ನಲ್ಲಿ ವೀಕ್ಷಿಸಿ:**

ಅಪ್ಲಿಕೇಶನ್ ಇನ್‌ಸೈಟ್ಸ್ → ಲಾಗ್‌ಗಳಿಗೆ ಹೋಗಿ, ನಂತರ ಕೆಳಗಿನವನ್ನನುಡಿಸಿ:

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

## ಪಾಠ 3: ಮೈಕ್ರೋಸರ್ವೀಸ್ಗಳಿಗಾಗಿ ವಿತರಿತ ಟ್ರೇಸಿಂಗ್

### ಕ್ರಾಸ್-ಸರ್ವೀಸ್ ಟ್ರೇಸಿಂಗ್ ಸಕ್ರಿಯಗೊಳಿಸಿ

ಹೊಂದಿಕೆಯ ಸಾಧನಗಳು ಮತ್ತು W3C ಟ್ರೇಸ್-ಸಾಂದರ್ಭಿಕ ಪ್ರಸರಣದೊಂದಿಗೆ, ಅಪ್ಲಿಕೇಶನ್ ಇನ್‌ಸೈಟ್ಸ್ ಸೇವೆಗಳ ನಡುವೆ ಕೋರಿಕೆಗಳನ್ನು ಸಂಯೋಜಿಸುತ್ತದೆ. ಕನೆಕ್ಷನ್ ಸ್ಟ್ರಿಂಗ್ ಹಂಚಿಕೊಳ್ಳುವುದು ಪೋಷक-ಮಗ ಸ್ಪಾನ್ನಗಳನ್ನು ಸ್ಥಾಪಿಸುವುದಿಲ್ಲ. ಕೆಳಗಿನ ವಾಸ್ತುಶಿಲ್ಪ ತುಂಡು ನೀವು ಅನುಷ್ಠಾನಗೊಳ್ಳಬೇಕಾದ ಮಾಯಾಜಾಲಗಳನ್ನು ಸೂಚಿಸುತ್ತದೆ.

**ಫೈಲ್: `infra/main.bicep`**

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

### ಮುಕ್ತ ಅಂತ್ಯ-ಮುಕ್ತಾಂತ ವ್ಯವಹಾರ ವೀಕ್ಷಣೆ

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

**ಅಂತ್ಯ-ಮುಕ್ತ ಟ್ರೇಸ್ ಕ್ವೇರಿ:**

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

## ಪಾಠ 4: ಲೈವ್ ಮೆಟ್ರಿಕ್ಸ್ ಮತ್ತು ನೈಮಿಷಿಕ ನಿಗಾವಲು

### ಲೈವ್ ಮೆಟ್ರಿಕ್ಸ್ ಸ್ಟ್ರೀಂ ಸಕ್ರಿಯಗೊಳಿಸಿ

ಲೈವ್ ಮೆಟ್ರಿಕ್ಸ್ SDK ಮೂಲಕ ಬೆಂಬಲಿತಾಗಿದ್ದು ಸಕ್ರಿಯಗೊಳ್ಳುವಾಗ ನೈಮಿಷಿಕವಾಗಿ ಟೆಲಿಮೆಟ್ರಿ ಒದಗಿಸುತ್ತದೆ. ಇದು ವಿಳಂಬ SLA ಅಲ್ಲ. ಮೇಲಿನ Python OpenTelemetry ಸೆಟ್ ಅಪ್ `enable_live_metrics=True` ಬಳಸಿ ಇದನ್ನು ಸಕ್ರಿಯಗೊಳಿಸಿದೆ.

**ಲೈವ್ ಮೆಟ್ರಿಕ್ಸ್ ಪ್ರವೇಶ:**

```bash
# Get Application Insights resource
APPI_NAME=$(azd env get-values | grep APPLICATIONINSIGHTS_NAME | cut -d '=' -f2 | tr -d '"')

# Get resource group
RG_NAME=$(azd env get-values | grep AZURE_RESOURCE_GROUP | cut -d '=' -f2 | tr -d '"')

echo "Navigate to: Azure Portal → Resource Groups → $RG_NAME → $APPI_NAME → Live Metrics"
```

**ನಾವು ನೈಮಿಷಿಕವಾಗಿ ನೋಡಬಹುದಾದವು:**
- ✅ ಬರವಣಿಗೆಯ ರೇಟ್ (ಕೋರಿಕೆ/ಸೆಕೆಂಡ್)
- ✅ ಹೊರಹೋಗುವ ಅವಲಂಬನೆ ಕರೆಗಳು
- ✅ ದೋಷಗಳ ಸಂಖ್ಯೆ
- ✅ CPU ಮತ್ತು ಮೆಮರಿ ಬಳಕೆ
- ✅ ಸಕ್ರಿಯ ಸರ್ವರ್ ಎಣಿಕೆ
- ✅ ನಿದರ್ಶನ ಟೆಲಿಮೆಟ್ರಿ

### ಪರೀಕ್ಷೆಗೆ ಲೋಡ್ ಜನರೇಟ್ ಮಾಡಿ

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

## ಪ್ರಾಯೋಗಿಕ ಅಭ್ಯಾಸಗಳು

### ಅಭ್ಯಾಸ 1: ಎಚ್ಚರಿಕೆಗಳು ರಚಿಸಿ ⭐⭐ (ಮಧ್ಯಮ)

**ಗುರಿ**: ಹೆಚ್ಚಿನ ದೋಷ ದರ ಮತ್ತು ನಿಧಾನ ಪ್ರತಿಕ್ರಿಯೆಗೆ ಎಚ್ಚರಿಕೆಗಳನ್ನು ರಚಿಸಿ.

**ಹಂತಗಳು:**

1. **ದೋಷ ದರಕ್ಕೆ ಎಚ್ಚರಿಕೆ ರಚಿಸು:**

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

2. **ನಿಧಾನ ಪ್ರತಿಕ್ರಿಯೆಗೆ ಎಚ್ಚರಿಕೆ ರಚಿಸು:**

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

3. **Bicep ಮೂಲಕ ಎಚ್ಚರಿಕೆ ರಚನೆ (AZD ಗೆ ಪ್ರಾಶಸ್ತ್ಯ):**

**ಫೈಲ್: `infra/core/alerts.bicep`**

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

4. **ಎಚ್ಚರಿಕೆಗಳನ್ನು ಪರೀಕ್ಷಿಸು:**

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

**✅ ಯಶಸ್ಸಿನ ಮಾನದಂಡಗಳು:**
- ✅ ಎಚ್ಚರಿಕೆಗಳು ಯಶಸ್ವಿಯಾಗಿ ರಚಿಸಲಾಗಿದೆ
- ✅ ಮಿತಿ ಮೀರೆದಾಗ ಎಚ್ಚರಿಕೆಗಳು ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತವೆ
- ✅ ಅಜೂರ್ ಪೋರ್ಟಲ್‌ನಲ್ಲಿ ಎಚ್ಚರಿಕೆಯ ಇತಿಹಾಸ ವೀಕ್ಷಣೆಯಾಗುತ್ತದೆ
- ✅ AZD ವಿತರಣೆಯೊಂದಿಗೆ ಏಕೀಕೃತ

**ಸಮಯ**: 20-25 ನಿಮಿಷಗಳು

---

### ಅಭ್ಯಾಸ 2: ಕಸ್ಟಮ್ ಡ್ಯಾಶ್‌ಬೋರ್ಡ್ ರಚಿಸಿ ⭐⭐ (ಮಧ್ಯಮ)

**ಗುರಿ**: ಪ್ರಮುಖ ಅಪ್ಲಿಕೇಶನ್ ಮೆಟ್ರಿಕ್ಸ್ ಪ್ರದರ್ಶಿಸುವ ಡ್ಯಾಶ್‌ಬೋರ್ಡ್ ನಿರ್ಮಿಸಿ.

**ಹಂತಗಳು:**

1. **ಅಜೂರ್ ಪೋರ್ಟಲ್ ಮೂಲಕ ಡ್ಯಾಶ್‌ಬೋರ್ಡ್ ರಚಿಸಿ:**

ಅಜೂರ್ ಪೋರ್ಟಲ್ → ಡ್ಯಾಶ್‌ಬೋರ್ಡ್‌ಗಳು → ಹೊಸ ಡ್ಯಾಶ್‌ಬೋರ್ಡ್ ಗೆ ಹೋಗಿ

2. **ಪ್ರಮುಖ ಮೆಟ್ರಿಕ್ಸ್‌ಗಾಗಿ ಟೈಲುಗಳು ಸೇರಿಸಿ:**

- ಕೊರೆಗೆ ಎಣಿಕೆ (ಕೊನೆಯ 24 ಗಂಟೆಗಳ)
- ಸರಾಸರಿ ಪ್ರತಿಕ್ರಿಯಾ ಸಮಯ
- ದೋಷ ದರ
- ಅತ್ಯಂತ ನಿಧಾನ 5 ಕಾರ್ಯಗಳು
- ಬಳಕೆದಾರರ ಭೌಗೋಳಿಕ ವಿತರಣೆ

3. **Bicep ಮೂಲಕ ಡ್ಯಾಶ್‌ಬೋರ್ಡ್ ರಚನೆ:**

**ಫೈಲ್: `infra/core/dashboard.bicep`**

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

4. **ಡ್ಯಾಶ್‌ಬೋರ್ಡ್ ವಿತರಿಸಿ:**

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

**✅ ಯಶಸ್ಸಿನ ಮಾನದಂಡಗಳು:**
- ✅ ಡ್ಯಾಶ್‌ಬೋರ್ಡ್ ಪ್ರಮುಖ ಮೆಟ್ರಿಕ್ಸ್ ಪ್ರದರ್ಶಿಸುತ್ತದೆ
- ✅ ಅದನ್ನು ಅಜೂರ್ ಪೋರ್ಟಲ್ ಹೋಮ್ ಗೆ ಪಿನ್ ಮಾಡಬಹುದು
- ✅ ನೈಮಿಷಿಕವಾಗಿ ನವೀಕೃತಗೊಳ್ಳುತ್ತದೆ
- ✅ AZD ಮೂಲಕ ವಿತರಿಸಬಹುದು

**ಸಮಯ**: 25-30 ನಿಮಿಷಗಳು

---

### ಅಭ್ಯಾಸ 3: AI/LLM ಅಪ್ಲಿಕೇಶನ್ ನಿಗಾ ⭐⭐⭐ (ಅತ್ಯಂತ)

**ಗುರಿ**: Microsoft Foundry ಮಾದರಿಗಳ ಬಳಕೆ (ಟೋಕನ್ ಗಳು, ವೆಚ್ಚಗಳು, ತಡತೆ) ಟ್ರ್ಯಾಕ್ ಮಾಡಿ.

**ಹಂತಗಳು:**

1. **AI ನಿಗಾ ರಾಪರ್ಸ್ ರಚಿಸಿ:**

**ಫೈಲ್: `src/ai_telemetry.py`**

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

2. **ನಿಗಾ ಮಾಡಲಾದ ಕ್ಲೈಂಟ್ ಬಳಸಿ:**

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

3. **AI ಮೆಟ್ರಿಕ್ಸ್ ಕ್ವೇರಿ ಮಾಡು:**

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

**✅ ಯಶಸ್ಸಿನ ಮಾನದಂಡಗಳು:**
- ✅ ಪ್ರತಿಯೊಂದು OpenAI ಕರೆ ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಟ್ರ್ಯಾಕ್ ಆಗುತ್ತದೆ
- ✅ ಟೋಕನ್ ಬಳಕೆ ಮತ್ತು ವೆಚ್ಚಗಳು ಕಾಣಿಸುತ್ತದೆ
- ✅ ತಡತೆ ನಿಗಾ ಮಾಡಲಾಗಿದೆ
- ✅ ಬಜೆಟ್ ಎಚ್ಚರಿಕೆಗಳನ್ನು ಸೆಟ್ ಮಾಡಬಹುದು

**ಸಮಯ**: 35-45 ನಿಮಿಷಗಳು

---

## ವೆಚ್ಚದ ಮಿತಿಗೊಳಿಸುವಿಕೆ

### ಶ್ಯಾಂಪ್ಲಿಂಗ್ ತಂತ್ರಗಳು

ಟೆಲಿಮೆಟ್ರಿಯನ್ನು ಶ್ಯಾಂಪಲ್ ಮಾಡುವ ಮೂಲಕ ವೆಚ್ಚವನ್ನು ನಿಯಂತ್ರಿಸಿ:

```python
import os

# Configure before the one configure_azure_monitor() call in your process.
os.environ["OTEL_TRACES_SAMPLER"] = "microsoft.fixed_percentage"
os.environ["OTEL_TRACES_SAMPLER_ARG"] = "0.1" # 10% trace sampling
```

ಟ್ರೇಸ್ ಶ್ಯಾಂಪ್ಲಿಂಗ್ ಪ್ರತಿಯೊಂದು ಟೆಲಿಮೆಟ್ರಿ ವರ್ಗವನ್ನು 90% ಇಳಿಸುವುದಿಲ್ಲ. ಮೆಟ್ರಿಕ್ಸ್ ಮತ್ತು ಸ್ವತಂತ್ರವಾಗಿ ಹೊರಬರುವ ಲಾಗ್‌ಗಳಿಗೆ ತಮ್ಮದೇ ಪ್ರಮಾಣ ನಿಯಂತ್ರಣೆ ಅಗತ್ಯ. ಆಬ್ಜರ್ವಬಿಲಿಟಿ ಅಗತ್ಯಗಳನ್ನು ಆಧರಿಸಿ ದರ ಆಯ್ಕೆಮಾಡಿ, ಸ್ಥಾಪಿತ ಉತ್ಪಾದನಾ ನಿಷೇಧವಲ್ಲ.

SDK ಶ್ಯಾಂಪ್ಲಿಂಗ್ ಸ್ಪಷ್ಟವಾಗಿ ಸೆಟ್ ಮಾಡಿರಿ; ಘಟಕದ `SamplingPercentage` ಗುಣಧರ್ಮವು Python OpenTelemetry ಶ್ಯಾಂಪ್ಲರ್ ಹೊಂದಿಕೆಗೆ ಬದಲಿ ಅಲ್ಲ.

### ಡೇಟಾ ಉಳಿಸುವಿಕೆ

```bicep
resource logAnalytics 'Microsoft.OperationalInsights/workspaces@2022-10-01' = {
  name: logAnalyticsName
  properties: {
    retentionInDays: 30  // Minimum (cheapest)
    // Options: 30, 31, 60, 90, 120, 180, 270, 365, 550, 730
  }
}
```

### ಮಾಸಿಕ ವೆಚ್ಚದ ಅಂದಾಜುಗಳು

| ಡೇಟಾ ಪ್ರಮಾಣ | ಉಳಿಸುವಿಕೆ | ಮಾಸಿಕ ವೆಚ್ಚ |
|-------------|-----------|--------------|
| 1 GB/ತಿಂಗಳು | 30 ದಿನಗಳು | ~₹2-5 |
| 5 GB/ತಿಂಗಳು | 30 ದಿನಗಳು | ~₹10-15 |
| 10 GB/ತಿಂಗಳು | 90 ದಿನಗಳು | ~₹25-40 |
| 50 GB/ತಿಂಗಳು | 90 ದಿನಗಳು | ~₹100-150 |

ಈ ಅಂಕಿಗಳು ಉದಾಹರಣೆಗೆ ಮಾತ್ರ, ಉಲ್ಲೇಖಗಳು ಅಲ್ಲ. ನಿಮ್ಮ ಪ್ರಾಂತ್ಯ ಮತ್ತು ಒಪ್ಪಂದದಲ್ಲಿ ಆಹಾರ, ಉಳಿಸುವಿಕೆ, ಎಚ್ಚರಿಕೆ, ಪರೀಕ್ಷಾ ಬೆಲೆಗಳನ್ನು ಪರಿಶೀಲಿಸಿ; ಉಚಿತ ಮಂಜೂರಾತಿಗಳು ಅಜೂರ್ ಮಾನಿಟರ್ ಬೆಲೆಯ ಪ್ರಕಾರ ಹಂಚಿಕೆ/ವಿಸ್ತಾರವಾಗಿವೆ, ಪ್ರತಿ ಅಪ್ಲಿಕೇಶನ್ ಇನ್‌ಸೈಟ್ಸ್ ಸಂಪನ್ಮೂಲಕ್ಕೆ ಖಚಿತ ಉಚಿತ SKU ಇಲ್ಲ.

---

## ಜ್ಞಾನ ಪರಿಶೀಲನಾ ಬಿಂದುವು

### 1. ಮೂಲ ಇಂಟಿಗ್ರೇಶನ್ ✓

ನಿಮ್ಮ ತಿಳಿವಳಿಕೆಯನ್ನು ಪರೀಕ್ಷಿಸಿ:

- [ ] **Q1**: AZD ಅಪ್ಲಿಕೇಶನ್ ಇನ್‌ಸೈಟ್ಸ್ ಅನ್ನು ಹೇಗೆ ಒದಗಿಸುತ್ತದೆ?
  - **ಉತ್ತರ**: ಪ್ರಾಜೆಕ್ಟ್‌ನ Bicep/Terraform ಟೆಂಪ್ಲೇಟ್‌ಗಳಲ್ಲಿ ಸ್ಪಷ್ಟವಾಗಿ ಘೋಷಿಸಿದ ನಿಗಾವಣಾ ಸಂಪನ್ಮೂಲಗಳನ್ನು ವಿತರಿಸುತ್ತದೆ.

- [ ] **Q2**: ಅಪ್ಲಿಕೇಶನ್ ಇನ್‌ಸೈಟ್ಸ್ ಅನ್ನು সক্ষমಗೊಳಿಸುವ ವಾತಾವರಣ ವ್ಯತ್ಯಾಸ ಯಾವುದು?
  - **ಉತ್ತರ**: `APPLICATIONINSIGHTS_CONNECTION_STRING`

- [ ] **Q3**: ಮೂರು ಪ್ರಧಾನ ಟೆಲಿಮೆಟ್ರಿ ಪ್ರಕಾರಗಳು ಯಾವುವು?
  - **ಉತ್ತರ**: ಕೋರಿಕೆಗಳು (HTTP ಕರೆಗಳು), ಅವಲಂಬನೆಗಳು (ಬಾಹ್ಯ ಕರೆಗಳು), ತ್ಯಜನೆಗಳು (ದೋಷಗಳು)

**ಪ್ರಾಯೋಗಿಕ ಪರಿಶೀಲನೆ:**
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

### 2. ಕಸ್ಟಮ್ ಟೆಲಿಮೆಟ್ರಿ ✓

ನಿಮ್ಮ ತಿಳಿವಳಿಕೆಯನ್ನು ಪರೀಕ್ಷಿಸಿ:

- [ ] **Q1**: ನೀವು ಕಸ್ಟಮ್ ವ್ಯವಹಾರ ಘಟನೆಗಳನ್ನು ಹೇಗೆ ಟ್ರ್ಯಾಕ್ ಮಾಡುತ್ತೀರಾ?
  - **ಉತ್ತರ**: ಈ ಪಾಠದ ರಾಪರ್ OTel ಲಾಗ್‌ಗಳನ್ನು `event_name` ಲಕ್ಷಣಗಳೊಂದಿಗೆ ರಚಿಸುತ್ತದೆ, `traces`ನಲ್ಲಿ ಪ್ರಶ್ನಿಸಲಾಗುತ್ತದೆ; ಇವು ಸ್ವಯಂಚಾಲಿತವಾಗಿ `customEvents` ಅಲ್ಲ.

- [ ] **Q2**: ಘಟನೆಗಳು ಮತ್ತು ಮೆಟ್ರಿಕ್ಸ್ಗಳ ನಡುವಿನ ಭೇದವೇನು?
  - **ಉತ್ತರ**: ಘಟನೆಗಳು ಅಲಭ್ಯ ಘಟನೆಗಳು, ಮೆಟ್ರಿಕ್ಸ್ ಸಂಖ್ಯಾತ್ಮಕ ಅಳತೆಗಳು

- [ ] **Q3**: ಸೇವೆಗಳ ನಡುವೆ ಟೆಲಿಮೆಟ್ರಿಯನ್ನು ಒಂದೇಜಾಗೆ ಹೇಗೆ ಒಗ್ಗೂಡಿಸುತ್ತೀರಿ?
  - **ಉತ್ತರ**: ಅಪ್ಲಿಕೇಶನ್ ಇನ್‌ಸೈಟ್ಸ್ ಸ್ವಯಂಚಾಲಿತವಾಗಿ `operation_Id` ಬಳಸುತ್ತದೆ

**ಪ್ರಾಯೋಗಿಕ ಪರಿಶೀಲನೆ:**
```kusto
// Verify custom events
traces
| where customDimensions.event_name != ""
| summarize count() by tostring(customDimensions.event_name)
```

---

### 3. ಉತ್ಪಾದನಾ ನಿಗಾವಣೆ ✓

ನಿಮ್ಮ ತಿಳಿವಳಿಕೆಯನ್ನು ಪರೀಕ್ಷಿಸಿ:

- [ ] **Q1**: ಶ್ಯಾಂಪ್ಲಿಂಗ್ ಎಂದರೆ ಏನು ಮತ್ತು ಅದನ್ನು ಏಕೆ ಬಳಸಲಾಗುತ್ತದೆ?
  - **ಉತ್ತರ**: ಶ್ಯಾಂಪ್ಲಿಂಗ್ ಅಂದರೆ ಟೆಲಿಮೆಟ್ರಿ ಡೇಟಾ ಪ್ರಮಾಣ (ಮತ್ತು ವೆಚ್ಚ) ಕಡಿಮೆ ಮಾಡುವುದು, ಕೆಲವು ಭಾಗಗಳನ್ನು ಮಾತ್ರ ಸೆರೆಹಿಡಿಯುತ್ತದೆ

- [ ] **Q2**: ನೀವು ಎಚ್ಚರಿಕೆಗಳನ್ನು ಹೇಗೆ ಹೊಂದಿಸುತ್ತೀರಿ?
  - **ಉತ್ತರ**: Bicep ಅಥವಾ ಅಜೂರ್ ಪೋರ್ಟಲ್‌ನಲ್ಲಿ ಅಪ್ಲಿಕೇಶನ್ ಇನ್‌ಸೈಟ್ಸ್ ಮೆಟ್ರಿಕ್ ಎಚ್ಚರಿಕೆಗಳನ್ನಿರುವುದನ್ನು ಬಳಸಿಕೊಳ್ಳಿ

- [ ] **Q3**: ಲಾಗ್ ಅನಾಲಿಟಿಕ್ಸ್ ಮತ್ತು ಅಪ್ಲಿಕೇಶನ್ ಇನ್‌ಸೈಟ್ಸ್ ನಡುವಿನ ವ್ಯತ್ಯಾಸವೇನು?
  - **ಉತ್ತರ**: ಅಪ್ಲಿಕೇಶನ್ ಇನ್‌ಸೈಟ್ಸ್ ಡೇಟಾ ಲಾಗ್ ಅನಾಲಿಟಿಕ್ಸ್ ಕಾರ್ಮಿಕ ಪ್ರದೇಶದಲ್ಲಿ ಸಂಗ್ರಹಿಸುತ್ತದೆ; ಅಪ್ಲಿಕೇಶನ್ ಇನ್‌ಸೈಟ್ಸ್ ಅಪ್ಲಿಕೇಶನ್ ನಿರ್ದಿಷ್ಟ ವೀಕ್ಷಣೆಯನ್ನು ಒದಗಿಸುತ್ತದೆ

**ಪ್ರಾಯೋಗಿಕ ಪರಿಶೀಲನೆ:**
```bash
# Check the sampler configured for the running application, not only the ARM component.
az containerapp show --name "$APP_NAME" --resource-group "$RG_NAME" \
  --query "properties.template.containers[].env[?starts_with(name, 'OTEL_TRACES_SAMPLER')]"
```

---

## ಅತ್ಯುತ್ತಮ ಅಭ್ಯಾಸಗಳು

### ✅ ಮಾಡಿ:

1. **ಒಗ್ಗೂಡಿಕೆ ಐಡಿಗಳನ್ನು ಬಳಸಿ**
   ```python
   logger.info('Processing order', extra={
           'order_id': order_id,
           'user_id': user_id
   })
   ```

2. **ಗಂಭೀರ ಮೆಟ್ರಿಕ್ಸ್‌ಗಾಗಿ ಎಚ್ಚರಿಕೆಗಳನ್ನು ನಿರ್ಮಿಸಿ**
   ```bicep
   // Error rate, slow responses, availability
   ```

3. **ಸಂರಚಿತ ಲಾಗಿಂಗ್ ಬಳಸಿ**
   ```python
   # ✅ GOOD: Structured
   logger.info('User signup', extra={'user_id': 'pseudonymous-id'})
   
   # ❌ BAD: Unstructured
   logger.info(f'User 123 signed up')
   ```

4. **ಅವಲಂಬನೆಗಳನ್ನು ನಿಗಾ ಮಾಡು**
   ```python
   # Automatically track database calls, HTTP requests, etc.
   ```

5. **ವಿತರಣೆಯ ಸಮಯದಲ್ಲಿ ಲೈವ್ ಮೆಟ್ರಿಕ್ಸ್ ಬಳಸಿ**

### ❌ ಮಾಡಬೇಡು:

1. **ಸಂವೇದನಶೀಲ ಡೇಟಾವನ್ನು ಲಾಗ್ ಮಾಡಬೇಡಿ**
   ```python
   # ❌ BAD
   logger.info(f'Login: {username}:{password}')
   
   # ✅ GOOD
   logger.info('Login attempt', extra={'result': 'failed'})
   ```

2. **ಮಾತ್ರೆ ಮತ್ತು ಡೈಗ್ನೋಸ್ಟಿಕ್ ಅಗತ್ಯಗಳನ್ನು ಮಾಪಿಸದೆ ಸಂತೂಲನೆ ಆಯ್ಕೆ ಮಾಡಬೇಡಿ**
   ```python
   # ❌ Expensive
   # 100% traces may be appropriate for a small workload or investigation.
   
   # ✅ Cost-effective
   # A lower trace rate reduces visibility; validate coverage before enabling.
   ```

3. **ಮರಣ ಪತ್ರಿಕೆಯ ಸಾಲುಗಳನ್ನು ನಿರ್ಲಕ್ಷಿಸಬೇಡಿ**

4. **ಡೇಟಾ ಉಳಿಸುವ ಮಿತಿಗಳನ್ನು ಮರೆತುಬೇಡಿ**

---

## ಸಮಸ್ಯೆ ನಿವಾರಣೆ

### ಸಮಸ್ಯೆ: ಯಾವುದೇ ಟೆಲಿಮೆಟ್ರಿ ಕಾಣಿಸುವುದಿಲ್ಲ

**ನಿರ್ಣಯ:**
```bash
# Check connection string is set
azd env get-values | grep APPLICATIONINSIGHTS

# Check application logs via Azure Monitor
azd monitor --logs

# Or use Azure CLI for Container Apps:
az containerapp logs show --name $APP_NAME --resource-group $RG_NAME --tail 50
```

**ಸೊಲ್ಯೂಷನ್:**
```bash
# Verify connection string in Container App
az containerapp show \
  --name $APP_NAME \
  --resource-group $RG_NAME \
  --query "properties.template.containers[0].env" \
  | grep -i applicationinsights
```

---

### ಸಮಸ್ಯೆ: ಹೆಚ್ಚಿನ ವೆಚ್ಚಗಳು

**ನಿರ್ಣಯ:**
```bash
# Query ingestion volume in the linked Log Analytics workspace.
# WORKSPACE_ID is the workspace customer ID (GUID), not its ARM resource ID.
az monitor log-analytics query --workspace "$WORKSPACE_ID" \
  --analytics-query "Usage | where TimeGenerated > ago(30d) | where IsBillable == true | summarize IngestedMB=sum(Quantity) by DataType"
```

**ಸೊಲ್ಯೂಷನ್:**
- Sampling rate ಕಡಿಮೆ ಮಾಡು
- Retention ಅವಧಿಯನ್ನು ಕಡಿಮೆ ಮಾಡು
- ವರ್ಬೋಸ್ ಲಾಗಿಂಗ್ ತೆಗೆದುಹಾಕು

---

## ಇನ್ನಷ್ಟು ತಿಳಿಯಿರಿ

### ಅಧಿಕೃತ ದಾಖಲೆ
- [ಅಪ್ಲಿಕೇಶನ್ ಇನ್ಸೈಟ್ಸ್ ಅವಲೋಕನ](https://learn.microsoft.com/azure/azure-monitor/app/app-insights-overview)
- [ಆಝೂರ್ ಮಾನಿಟರ್ ಓಪನ್ ಟೆಲಿಮೆಟ್ರಿ ಸೆಟಪ್](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)
- [ಕೂಸ್ಟೋ ಕ್ವೇರಿ ಭಾಷೆ](https://learn.microsoft.com/azure/data-explorer/kusto/query/)
- [AZD ಮಾನಿಟರಿಂಗ್](https://learn.microsoft.com/azure/developer/azure-developer-cli/monitor-your-app)

### ಈ ಕೋರ್ಸಿನ ಮುಂದಿನ ಹೆಜ್ಜೆಗಳು
- ← ಹಿಂದು: [ಪ್ರೀಫ್ಲೈಟ್ ಚೆಕ್ಸ್](preflight-checks.md)
- → ಮುಂದಿನ: [ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್ ಗೈಡ್](../chapter-04-infrastructure/deployment-guide.md)
- 🏠 [ಕೋರ್ಸ್ ಹೋಮ್](../../README.md)

### ಸಂಬಂಧಿಸಿದ ಉದಾಹರಣೆಗಳು
- [ಮೈಕ್ರೋಸಾಫ್ಟ್ ಫೌಂಡ್ರಿ ಮಾದರಿಗಳ ಉದಾಹರಣೆ](../../../../examples/azure-openai-chat) - AI ಟೆಲಿಮೆಟ್ರಿ
- [ಮೈಕ್ರೋಸರ್ವಿಸಸ್ ಉದಾಹರಣೆ](../../../../examples/microservices) - ವಿತರಣೆಯ ಟ್ರೇಸಿಂಗ್

---

## ಸಾರಾಂಶ

**ನೀವು ಕಲಿತದ್ದೆನ್‍ದು:**
- ✅ AZD ಮೂಲಕ ಸ್ವಯಂಚಾಲಿತ ಅಪ್ಲಿಕೇಶನ್ ಇನ್ಸೈಟ್ಸ್ ಪ್ರೀವೀಕ್ಷಣೆ
- ✅ ಕಸ್ಟಮ್ ಟೆಲಿಮೆಟ್ರಿ (ಕಾರ್ಯಕ್ರಮಗಳು, ಅಳತೆಗಳು, ಅವಲಂಬನೆಗಳು)
- ✅ ಮೈಕ್ರೋಸರ್ವಿಸಸ್‌ಗಳ ನಡುವೆ ವಿತರಿತ ಟ್ರೇಸಿಂಗ್
- ✅ ಲೈವ್ ಅಳತೆ ಮತ್ತು ರಿಯಲ್-ಟೈಮ್ ಮಾನಿಟರಿಂಗ್
- ✅ ಎಟalerts್ ಮತ್ತು ಡ್ಯಾಶ್‌ಬೋರ್ಡ್‌ಗಳು
- ✅ AI/LLM ಅಪ್ಲಿಕೇಶನ್ ಮಾನಿಟರಿಂಗ್
- ✅ ವೆಚ್ಚ ಸಮೀಕ್ಷಣಾ ತಂತ್ರಗಳು

**ಮುಖ್ಯ ಕಲಿಕೆಗಳು:**
1. **ಮಾನಿಟರಿಂಗ್ ಅನ್ನು ಸ್ಪಷ್ಟವಾಗಿ ಘೋಷಿಸು** - AZD ನಿಮ್ಮ ಟೆಂಪ್ಲೇಟುಗಳನ್ನು ನಿಯೋಜಿಸುತ್ತದೆ; SDK ಉಪಕರಣಗಳು ಟೆಲಿಮೆಟ್ರಿ ಕಳುಹಿಸುತ್ತದೆ
2. **ರಚನೆಯ ಲಾಗಿಂಗ್ ಉಪಯೋಗಿಸು** - ಪ್ರಶ್ನೆಯನ್ನ ಸುಲಭಗೊಳಿಸುತ್ತದೆ
3. **ವ್ಯವಹಾರ ಘಟನೆಗಳನ್ನು ಟ್ರ್ಯಾಕ್ ಮಾಡು** - ಕೇವಲ ತಾಂತ್ರಿಕ ಅಳತೆಗಳಲ್ಲ
4. **AI ವೆಚ್ಚಗಳನ್ನು ಗಮನಿಸು** - ಟೋಕನ್‌ಗಳು ಮತ್ತು ಖರ್ಚು ಟ್ರ್ಯಾಕಿಂಗ್
5. **ಎಚ್ಚರಿಕೆಗಳನ್ನು ಸೆಟ್ ಮಾಡಿ** - ಪ್ರತಿಕ್ರಿಯಾಶೀಲವಾಗದೆ ಪ್ರೊಆಕ್ಟಿವ್ ಆಗಿರಿ
6. **ವೆಚ್ಚಗಳನ್ನು ಆದರ್ಶಗೊಳಿಸು** - ಸಂಗ್ರಹಣ ಹಾಗೂ ಉಳಿಸುವ ಮಿತಿಗಳನ್ನು ಬಳಸಿ

**ಮುಂದಿನ ಹೆಜ್ಜೆಗಳು:**
1. ಅನುಭವಾತ್ಮಕ ವ್ಯಾಯಾಮಗಳನ್ನು ಪೂರ್ಣಗೊಳಿಸು
2. ನಿಮ್ಮ AZD ಪ್ರಾಜೆಕ್ಟ್ಗಳಿಗೆ ಅಪ್ಲಿಕೇಶನ್ ಇನ್ಸೈಟ್ಸ್ ಅನ್ನು ಸೇರಿಸು
3. ನಿಮ್ಮ ತಂಡಕ್ಕೆ ಕಸ್ಟಮ್ ಡ್ಯಾಶ್ಬೋರ್ಡ್‌ಗಳನ್ನು ರಚಿಸು
4. ಕಲಿಯಿರಿ [ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್ ಗೈಡ್](../chapter-04-infrastructure/deployment-guide.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->