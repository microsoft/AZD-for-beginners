# Deploy AI Model wit Azure Developer CLI

**Chapter Navigation:**
- **📚 Course Home**: [AZD For Beginners](../../README.md)
- **📖 Chapter Wey You Dey Now**: Chapter 2 - AI-First Development
- **⬅️ Previous**: [AI Agents](agents.md)
- **➡️ Next**: [AI Workshop Lab](ai-workshop-lab.md)
- **🚀 Next Chapter**: [Chapter 3: Configuration](../chapter-03-configuration/configuration.md)

Dis guide give complete instruction on how to deploy AI models wit AZD templates, from choosing model reach production deployment patterns.

> **Release review (2026-11-04):** Dem review di related CLI changes against `azd` `1.37.2`; model availability, versions, and quota still depend on region and subscription. `azd deploy --timeout <seconds>` controls di service deployment window; e no guarantee say agent go activate. See [current release notes and AI migration guidance](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

> **Model refresh (2026-12-10):** Di examples wey dey below use GA models wey catalog don verify,
> no be GPT-4.1 versions wey dem don label now `Legacy`. Check lifecycle **and** SKU/quota before
> each deployment; no include legacy, deprecated, and retired versions. For complete
> passwordless project and current v1 client, use di
> [local chat sample](../../examples/azure-openai-chat/README.md).

## Table of Contents

- [How to Choose Model](#model-selection-strategy)
- [AZD Configuration for AI Models](#azd-configuration-for-ai-models)
- [Deployment Patterns](#deployment-patterns)
- [Model Management](#model-management)
- [Production Considerations](#production-considerations)
- [Monitoring and Observability](#monitoring-and-observability)

## How to Choose Model

### Azure OpenAI Models in Microsoft Foundry

Choose di correct model for wetin you wan do:

Declare model deployments inside Bicep (wey dey), no be inside any kind of `services.*.config.AZURE_OPENAI_MODELS` settings. AZD no dey treat dat kind setting as list of model resources. Di service `project` dey point to application source, no be im `infra/` directory.

Di examples use `gpt-5.4-mini` version **`2026-03-17`**, `gpt-6.1-sol` version
**`2026-09-29`**, and embedding version **`1`**. Dem list dem as
`GenerallyAvailable` for East US 2 wen dem do di review. Confirm each exact model version
and deployment SKU for your region/account before you provision am.

### Plan Model Capacity

| Model Type | Wetin You Go Use Am Do | Example Token Demand | Cost Considerations |
|------------|----------|---------------------|-------------------|
| gpt-5.4-mini | Chat, Q&A | 10,000-50,000 TPM | Check cost and quality for your workload |
| gpt-6.1-sol | Complex tasks | 20,000-100,000 TPM | Check whether quality improvement worth di token cost |
| text-embedding-3-large | Search, RAG | 30,000-120,000 TPM | Remember say ingestion and query traffic both dey count |
| Whisper | Speech-to-text | Plan based on audio length and request limits | No use text-model TPM capacity formula |

TPM mean tokens per minute. ARM `sku.capacity` dey use **model/SKU-specific units**,
no be raw TPM. No assume say one unit always mean 1,000 TPM for modern reasoning
model. Check both TPM-per-unit and RPM-per-unit against di
[quota documentation](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic).
Dis ranges na example demand, dem no be sizing recommendations.

## AZD Configuration for AI Models

### Set Up Bicep Template

Create model deployments through Bicep templates:

```bicep
// infra/main.bicep
param openAiAccountName string
param location string = resourceGroup().location

@description('OpenAI model deployments')
param openAiModelDeployments array = [
  {
    name: 'gpt-5.4-mini'
    model: {
      format: 'OpenAI'
      name: 'gpt-5.4-mini'
      version: '2026-03-17'
    }
    sku: {
      name: 'GlobalStandard'
      capacity: 10
    }
  }
  {
    name: 'text-embedding-3-large'
    model: {
      format: 'OpenAI'
      name: 'text-embedding-3-large'
      version: '1'
    }
    sku: {
      name: 'Standard'
      capacity: 30
    }
  }
]

resource openAi 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: openAiAccountName
  location: location
  kind: 'OpenAI'
  properties: {
    customSubDomainName: openAiAccountName
    disableLocalAuth: true
    networkAcls: {
      defaultAction: 'Allow'
    }
    publicNetworkAccess: 'Enabled'
  }
  sku: {
    name: 'S0'
  }
}

@batchSize(1)
resource deployment 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = [for deployment in openAiModelDeployments: {
  parent: openAi
  name: deployment.name
  properties: {
    model: deployment.model
  }
  sku: deployment.sku
}]
```

Dis na resource-group-scoped **example of development infrastructure**, no be complete AZD application template. Di account allow public network access and require Entra ID/RBAC authentication (`Cognitive Services OpenAI User` for callers). Production need di private endpoint, DNS, and application connectivity wey Chapter 8 describe. AZD still need main template/parameter mapping and application-host resources; use working sample for complete deployment.

### Environment Variables

Set up your application environment:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-5.4-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

Na your application define dis names; connect dem to your host configuration. Di Azure OpenAI v1 endpoint wey di health check below use no need di dated `api-version` query parameter; older `AzureOpenAI` clients need am, so follow di API generation wey your application use.

## Deployment Patterns

### Pattern 1: Single-Region Deployment

```yaml
# azure.yaml - Single region
services:
  ai-app:
    project: ./src
    host: containerapp
    env:
      AZURE_OPENAI_ENDPOINT: ${AZURE_OPENAI_ENDPOINT}
      AZURE_OPENAI_CHAT_DEPLOYMENT: gpt-5.4-mini
```

E good for:
- Development and testing
- Applications for one market
- Reduce cost

### Pattern 2: Multi-Region Deployment

```bicep
// Illustrative fragment: extend the complete account declaration above.
// Each region must support the selected model/SKU and have quota.
param regions array = ['eastus2', 'westus2', 'francecentral']

resource openAiMultiRegion 'Microsoft.CognitiveServices/accounts@2023-05-01' = [for region in regions: {
  name: '${openAiAccountName}-${region}'
  location: region
  // ... configuration
}]
```

Di account properties wey dem leave out/SKU must dey supplied; you no fit deploy dis fragment as e dey written. Deploy models for each account and implement routing/failover and data-residency controls separately.

E good for:
- Global applications
- High availability requirements
- Spread load

### Pattern 3: Hybrid Deployment

Combine Microsoft Foundry Models wit other AI services:

Di fragments wey follow assume say di containing template go supply names and `location` .

```bicep
// Hybrid AI services
resource cognitiveServices 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: cognitiveServicesName
  location: location
  kind: 'CognitiveServices'
  properties: {
    customSubDomainName: cognitiveServicesName
  }
  sku: {
    name: 'S0'
  }
}

resource documentIntelligence 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: documentIntelligenceName
  location: location
  kind: 'FormRecognizer'
  properties: {
    customSubDomainName: documentIntelligenceName
  }
  sku: {
    name: 'S0'
  }
}
```

## Model Management

### Version Control

Track model versions inside your application's configuration or IaC. Dis JSON na **example wey application define**, no be AZD model schema wey dey built-in; you must implement and deploy fallback by yourself:

```json
{
  "models": {
    "chat": {
      "name": "gpt-5.4-mini",
      "version": "2026-03-17",
      "fallback": "gpt-6.1-sol"
    },
    "embedding": {
      "name": "text-embedding-3-large",
      "version": "1"
    }
  }
}
```

### Model Updates

Use AZD hook to check availability without changing anything, then update IaC and provision am:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-5.4-mini' && lifecycleStatus=='GenerallyAvailable']"

```

Run `azd up` **outside** di hook to apply changed model infrastructure and deploy code. No ever call `azd deploy` from `predeploy` hook: e go trigger di same hook again and again. `azd deploy --timeout 1800` e extend application deployment timeout; e no update Bicep resources.

### An/B Test

Di resource below na example wey choose deployment name and capacity; e create **one** deployment, no be A/B test. To do real experiment, provision two different deployment resources, send controlled part of requests go each one, then compare quality, latency, and cost. E assume `openAi` from di account example:

```bicep
param enableABTesting bool = false

resource chatDeployment 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAi
  name: 'gpt-5.4-mini-${enableABTesting ? 'v1' : 'prod'}'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'gpt-5.4-mini'
      version: '2026-03-17'
    }
  }
  sku: {
    name: 'GlobalStandard'
    capacity: enableABTesting ? 5 : 10
  }
}
```

## Production Considerations

### Plan Capacity

Calculate di capacity wey you need based on usage patterns:

```python
# Capacity calculation example
import math
def calculate_required_capacity(
    requests_per_minute: int,
    avg_prompt_tokens: int,
    avg_completion_tokens: int,
    safety_margin: float = 0.2
) -> int:
    """Calculate required TPM capacity."""
    total_tokens_per_request = avg_prompt_tokens + avg_completion_tokens
    total_tpm = requests_per_minute * total_tokens_per_request
    return math.ceil(total_tpm * (1 + safety_margin))

# Example usage
required_capacity = calculate_required_capacity(
    requests_per_minute=10,
    avg_prompt_tokens=500,
    avg_completion_tokens=200,
    safety_margin=0.3
)
print(f"Required capacity: {required_capacity} TPM")
```

Expected output: `Required capacity: 9100 TPM`. Divide am by di selected model/SKU's
documented TPM-per-unit, round am up, and check RPM and service rate-limit estimation,
including di output budget wey dem request. Dis estimate no guarantee say throttling no go happen.

### Auto-scaling Configuration

Set up auto-scaling for Container Apps:

**Partial resource:** merge di `template.scale` settings inside complete Container App wey get location, managed environment, container image, resources, and ingress. Scaling replicas no dey increase model quota.

```bicep
resource containerApp 'Microsoft.App/containerApps@2024-03-01' = {
  name: containerAppName
  properties: {
    template: {
      scale: {
        minReplicas: 1
        maxReplicas: 10
        rules: [
          {
            name: 'http-rule'
            http: {
              metadata: {
                concurrentRequests: '10'
              }
            }
          }
          {
            name: 'cpu-rule'
            custom: {
              type: 'cpu'
              metadata: {
                type: 'Utilization'
                value: '70'
              }
            }
          }
        ]
      }
    }
  }
}
```

### Reduce Cost

Set up cost controls:

**Example budget resource:** set `budgetStartDate` as di first day of di current month for UTC (for example `2026-11-01T00:00:00Z` for dis review), and change di contact address. Di start date must follow di service's current date rules. Budgets alert you when billing data late; dem no stop spending.

```bicep
param budgetStartDate string

@description('Enable cost management alerts')
param enableCostAlerts bool = true

resource budgetAlert 'Microsoft.Consumption/budgets@2024-08-01' = if (enableCostAlerts) {
  name: 'ai-budget-alert'
  properties: {
    timePeriod: {
      startDate: budgetStartDate
    }
    timeGrain: 'Monthly'
    amount: 1000
    category: 'Cost'
    notifications: {
      Actual_GreaterThan_80_Percent: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 80
        contactEmails: [
          'admin@yourcompany.com'
        ]
      }
    }
  }
}
```

## Monitoring and Observability

### Connect Application Insights

Set up monitoring for AI workloads:

```bicep
resource applicationInsights 'Microsoft.Insights/components@2020-02-02' = {
  name: applicationInsightsName
  location: location
  kind: 'web'
  properties: {
    Application_Type: 'web'
    WorkspaceResourceId: logAnalyticsWorkspace.id
  }
}

```

Di resource fragment assume say `applicationInsightsName`, `location`, and say one `logAnalyticsWorkspace`dey already exist. E set up monitoring, but e no add instrumentation to di app or create custom metrics.

### Custom Metrics

Track metrics wey concern AI:

Use di supported [Azure Monitor OpenTelemetry distribution](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python), no be di old `applicationinsights` Python SDK. Install `azure-monitor-opentelemetry`, configure `APPLICATIONINSIGHTS_CONNECTION_STRING`, and initialize am once when di app start:

```python
from azure.monitor.opentelemetry import configure_azure_monitor
from opentelemetry import trace

configure_azure_monitor()
tracer = trace.get_tracer(__name__)

def record_request(model: str, tokens: int, latency_ms: int, success: bool):
    with tracer.start_as_current_span("AI_Model_Request") as span:
        span.set_attribute("ai.model", model)
        span.set_attribute("ai.tokens", tokens)
        span.set_attribute("ai.latency_ms", latency_ms)
        span.set_attribute("ai.success", success)
```

Dis show how to emit attributes, e no be real model-call instrumentation. Put di real request inside span to measure how long e take; check `dependencies`/`traces` inside Application Insights. No send prompts, responses, keys, or raw exception messages wey get sensitive information.

### Health Checks

Set up health monitoring for AI service:

Install `fastapi`, `uvicorn`, `httpx`, and `azure-identity`. Set di endpoint/deployment variables wey dey above and give di caller `Cognitive Services OpenAI User`. Dis **readiness probe** use Azure OpenAI v1 data plane wit Entra ID; e make model call wey you go pay for. Run am wit `uvicorn health:app` after you save am as `health.py`. Use separate lightweight liveness check, rate-limit/cache readiness results, and no make dis route public without access controls.

```python
# health.py
import os
from fastapi import FastAPI, HTTPException
import httpx
from azure.identity.aio import DefaultAzureCredential

app = FastAPI()

@app.get("/health/ai-models")
async def check_ai_models():
    """Check AI model availability."""
    try:
        async with DefaultAzureCredential() as credential:
            token = await credential.get_token("https://ai.azure.com/.default")
        endpoint = os.environ["AZURE_OPENAI_ENDPOINT"].rstrip("/")
        async with httpx.AsyncClient(timeout=20.0) as client:
            response = await client.post(
                f"{endpoint}/openai/v1/chat/completions",
                headers={"Authorization": f"Bearer {token.token}"},
                json={
                    "model": os.environ["AZURE_OPENAI_CHAT_DEPLOYMENT"],
                    "messages": [{"role": "user", "content": "Reply OK."}],
                    "max_completion_tokens": 4096,
                },
            )
        response.raise_for_status()
        body = response.json()
        choices = body.get("choices", [])
        if not choices or choices[0].get("finish_reason") != "stop" or not choices[0].get("message", {}).get("content"):
            raise RuntimeError("Model did not complete a text response")
        return {"status": "healthy"}
    except Exception:
        # Record sanitized internal diagnostics, not service responses/tokens.
        raise HTTPException(status_code=503, detail="AI readiness check failed") from None
```

Expected: `GET /health/ai-models` returns `200 {"status":"healthy"}` when di configured chat deployment dey ready to use, or `503` without revealing upstream details. Listing deployments na management-plane operation, e no be valid data-plane health probe.

## Next Steps

1. **Read di [Microsoft Foundry Integration Guide](microsoft-foundry-integration.md)** to learn service integration patterns
2. **Finish di [AI Workshop Lab](ai-workshop-lab.md)** to get hands-on experience
3. **Implement [Production AI Practices](../chapter-08-production/production-ai-practices.md)** for enterprise deployments
4. **Check di [AI Troubleshooting Guide](../chapter-07-troubleshooting/ai-troubleshooting.md)** for common problems

## Resources

- [Microsoft Foundry Models Model Availability](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Azure Developer CLI Documentation](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Container Apps Scaling](https://learn.microsoft.com/azure/container-apps/scale-app)
- [AI Model Cost Optimization](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**Chapter Navigation:**
- **📚 Course Home**: [AZD For Beginners](../../README.md)
- **📖 Chapter Wey You Dey Now**: Chapter 2 - AI-First Development
- **⬅️ Previous**: [AI Agents](agents.md)
- **➡️ Next**: [AI Workshop Lab](ai-workshop-lab.md)
- **🚀 Next Chapter**: [Chapter 3: Configuration](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->