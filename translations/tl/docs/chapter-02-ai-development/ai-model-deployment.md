# Pag-deploy ng AI Model gamit ang Azure Developer CLI

**Pag-navigate sa mga Kabanata:**
- **📚 Pangunahing Pahina ng Kurso**: [AZD para sa mga Baguhan](../../README.md)
- **📖 Kasalukuyang Kabanata**: Kabanata 2 - Pagbuo na Unang Isinasaalang-alang ang AI
- **⬅️ Nakaraan**: [Mga Ahente ng AI](agents.md)
- **➡️ Susunod**: [Workshop Lab ng AI](ai-workshop-lab.md)
- **🚀 Susunod na Kabanata**: [Kabanata 3: Configuration](../chapter-03-configuration/configuration.md)

Nagbibigay ang gabay na ito ng komprehensibong mga tagubilin sa pag-deploy ng mga AI model gamit ang mga AZD template, mula sa pagpili ng modelo hanggang sa mga pattern ng deployment sa produksyon.

> **Pagsusuri ng release (2026-11-04):** Sinuri ang mga kaugnay na pagbabago sa CLI ayon sa `azd` `1.37.2`; nakadepende pa rin sa rehiyon at subscription ang availability ng mga modelo, bersyon, at quota. `azd deploy --timeout <seconds>` nagtatakda ng panahon ng pag-deploy ng serbisyo, hindi nito ginagarantiyang maa-activate ang ahente. Tingnan ang [kasalukuyang mga tala ng release at gabay sa paglipat ng AI](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

> **Pag-refresh ng modelo (2026-12-10):** Gumagamit ang mga halimbawa sa ibaba ng mga GA model na beripikado sa catalog,
> hindi ng mga bersyon ng GPT-4.1 na may label na ngayon na `Legacy`. Tingnan ang lifecycle **at** SKU/quota bago ang
> bawat deployment; huwag isama ang mga legacy, hindi na ginagamit, at retiradong bersyon. Para sa kumpletong
> proyektong walang password at kasalukuyang v1 client, gamitin ang
> [lokal na halimbawa ng chat](../../examples/azure-openai-chat/README.md).

## Talaan ng mga Nilalaman

- [Diskarte sa Pagpili ng Modelo](#model-selection-strategy)
- [Configuration ng AZD para sa mga AI Model](#azd-configuration-for-ai-models)
- [Mga Pattern ng Deployment](#deployment-patterns)
- [Pamamahala ng Modelo](#model-management)
- [Mga Pagsasaalang-alang sa Produksyon](#production-considerations)
- [Pagsubaybay at Observability](#monitoring-and-observability)

## Diskarte sa Pagpili ng Modelo

### Mga Azure OpenAI Model sa Microsoft Foundry

Piliin ang tamang modelo para sa iyong gamit:

Ideklara ang mga deployment ng modelo sa Bicep (sa ibaba), hindi sa kung anu-anong `services.*.config.AZURE_OPENAI_MODELS` setting. Hindi binibigyang-kahulugan ng AZD ang ganitong setting bilang listahan ng mga resource ng modelo. Tinutukoy ng `project` ng isang serbisyo ang source ng application, hindi ang direktoryo nito. `infra/` direktoryo nito.

Ginagamit ng mga halimbawa ang `gpt-5.4-mini` bersyon **`2026-03-17`**, `gpt-6.1-sol` bersyon
**`2026-09-29`**, at bersyon ng embedding **`1`**. Nakalista ang mga ito bilang
`GenerallyAvailable` sa East US 2 noong panahon ng pagsusuri. Kumpirmahin ang eksaktong bersyon ng bawat modelo
at deployment SKU sa iyong rehiyon/account bago maglaan ng mga resource.

### Pagpaplano ng Kapasidad ng Modelo

| Uri ng Modelo | Gamit | Halimbawang Demand ng Token | Mga Pagsasaalang-alang sa Gastos |
|------------|----------|---------------------|-------------------|
| gpt-5.4-mini | Chat, Q&A | 10,000-50,000 TPM | Ihambing ang gastos at kalidad para sa iyong workload |
| gpt-6.1-sol | Mga kumplikadong gawain | 20,000-100,000 TPM | Suriin ang pagbuti ng kalidad kumpara sa gastos ng token |
| text-embedding-3-large | Search, RAG | 30,000-120,000 TPM | Isaalang-alang ang pag-ingest pati na rin ang trapiko ng query |
| Whisper | Speech-to-text | Magplano batay sa tagal ng audio at mga limitasyon ng request | Huwag gamitin ang formula ng kapasidad ng TPM para sa text model |

Ang TPM ay nangangahulugang mga token kada minuto. Ang ARM `sku.capacity` ay gumagamit ng **model/mga yunit na partikular sa SKU**,
hindi ng hilaw na TPM. Huwag ipagpalagay na laging katumbas ng 1,000 TPM ang isang unit para sa makabagong reasoning
model. Tiyakin ang TPM kada unit at RPM kada unit gamit ang
[dokumentasyon ng quota](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic).
Mga halimbawang demand ang mga saklaw na ito, hindi mga rekomendasyon sa pagtantya ng kapasidad.

## Configuration ng AZD para sa mga AI Model

### Configuration ng Bicep Template

Gumawa ng mga deployment ng modelo sa pamamagitan ng mga Bicep template:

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

Isa itong halimbawa ng imprastraktura para sa development na saklaw ng resource group **halimbawa ng imprastraktura para sa development**, hindi ito kumpletong AZD application template. Pinapahintulutan ng account ang pampublikong access sa network at nangangailangan ito ng Entra ID/RBAC authentication (`Cognitive Services OpenAI User` para sa mga tumatawag). Nangangailangan ang produksyon ng private endpoint, DNS, at koneksiyon ng application na inilalarawan sa Kabanata 8. Kailangan din ng AZD ng pangunahing template/na may pagmamapa ng parameter at mga resource para sa application host; gumamit ng gumaganang halimbawa para sa kumpletong deployment.

### Mga Variable ng Environment

I-configure ang environment ng iyong application:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-5.4-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

Mga pangalang itinakda ng application ang mga ito; ikonekta ang mga ito sa configuration ng host mo. Hindi nangangailangan ng may petsang `api-version` query parameter ang Azure OpenAI v1 endpoint na ginagamit ng health check sa ibaba; kailangan ito ng mga mas lumang `AzureOpenAI` client, kaya sundin ang henerasyon ng API na ginagamit ng iyong application.

## Mga Pattern ng Deployment

### Pattern 1: Deployment sa Iisang Rehiyon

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

Pinakamainam para sa:
- Development at pagsubok
- Mga application para sa iisang merkado
- Pag-optimize ng gastos

### Pattern 2: Deployment sa Maraming Rehiyon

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

Ang mga hindi isinamang property ng account/Dapat tukuyin ang SKU; hindi maaaring i-deploy ang fragment na ito nang gaya ng pagkakasulat. Mag-deploy ng mga modelo sa bawat account at hiwalay na ipatupad ang pagruruta/paglipat sa backup at mga kontrol sa lokasyon ng data.

Pinakamainam para sa:
- Mga pandaigdigang application
- Mga kinakailangan sa mataas na availability
- Pamamahagi ng load

### Pattern 3: Hybrid na Deployment

Pagsamahin ang mga Microsoft Foundry Model sa iba pang serbisyo ng AI:

Ipinapalagay ng mga sumusunod na fragment na ang mga pangalan at `location` ay ibinibigay ng nakapaloob na template.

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

## Pamamahala ng Modelo

### Pagkontrol sa Bersyon

Subaybayan ang mga bersyon ng modelo sa configuration o IaC ng iyong application. Isa itong JSON na **halimbawang itinakda ng application**, hindi built-in na schema ng modelo ng AZD; kailangang tahasang ipatupad at i-deploy ang fallback:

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

### Mga Update ng Modelo

Gumamit ng AZD hook para sa read-only na pagsusuri ng availability, saka i-update ang IaC at maglaan ng mga resource:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-5.4-mini' && lifecycleStatus=='GenerallyAvailable']"

```

Patakbuhin ang `azd up` **sa labas ng** hook para mailapat ang binagong imprastraktura ng modelo at ma-deploy ang code. Huwag kailanman tawagin ang `azd deploy` mula sa isang `predeploy` hook: paulit-ulit nitong pinapagana ang parehong hook. `azd deploy --timeout 1800` pinahahaba ang timeout ng deployment ng application; hindi nito ina-update ang mga resource ng Bicep.

### Isang/B na Pagsubok

Pinipili ng halimbawang resource sa ibaba ang pangalan at kapasidad ng deployment; lumilikha ito ng **isang** deployment, hindi isang A/B na pagsubok. Para sa totoong eksperimento, maglaan ng dalawang magkakaibang deployment resource, iruta ang kontroladong bahagi ng mga request sa bawat isa, at ihambing ang kalidad, latency, at gastos. Ipinapalagay nitong mayroong `openAi` mula sa halimbawa ng account:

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

## Mga Pagsasaalang-alang sa Produksyon

### Pagpaplano ng Kapasidad

Kalkulahin ang kinakailangang kapasidad batay sa mga pattern ng paggamit:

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

Inaasahang output: `Required capacity: 9100 TPM`. Hatiin ito sa TPM kada unit na/nakadokumento para sa napiling model
SKU, i-round up, at tiyakin ang RPM at pagtatantiya ng service rate limit,
kasama ang hinihinging badyet ng output. Hindi ginagarantiyang maiiwasan ng pagtatantiyang ito ang throttling.

### Configuration ng Auto-scaling

I-configure ang auto-scaling para sa Container Apps:

**Bahagyang resource:** pagsamahin ang mga `template.scale` setting sa isang kumpletong Container App na may lokasyon, managed environment, container image, mga resource, at ingress. Hindi nagpapataas ng quota ng modelo ang pag-scale ng mga replica.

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

### Pag-optimize ng Gastos

Magpatupad ng mga kontrol sa gastos:

**Halimbawang resource ng badyet:** itakda ang `budgetStartDate` bilang unang araw ng kasalukuyang buwan sa UTC (halimbawa `2026-11-01T00:00:00Z` para sa pagsusuring ito), at palitan ang contact address. Dapat sumunod ang petsa ng pagsisimula sa kasalukuyang mga kinakailangan ng serbisyo. Nagbibigay ng alerto ang mga badyet batay sa naantalang datos ng pagsingil; hindi nito pinipigilan ang paggastos.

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

## Pagsubaybay at Observability

### Integrasyon sa Application Insights

I-configure ang pagsubaybay para sa mga AI workload:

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

Ipinapalagay ng fragment ng resource na mayroong `applicationInsightsName`, `location`, at umiiral nang `logAnalyticsWorkspace`. Naglalaan ito ng mga resource para sa pagsubaybay, ngunit hindi nito ini-instrument ang app o gumagawa ng mga custom na sukatan.

### Mga Custom na Sukatan

Subaybayan ang mga sukatan para sa AI:

Gamitin ang sinusuportahang [Azure Monitor OpenTelemetry distribution](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python), hindi ang legacy na `applicationinsights` Python SDK. I-install ang `azure-monitor-opentelemetry`, i-configure ang `APPLICATIONINSIGHTS_CONNECTION_STRING`, at simulan nang isang beses sa startup:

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

Ipinapakita nito ang paglalabas ng attribute, hindi ang aktuwal na instrumentation ng pagtawag sa modelo. Ibalot ang totoong request sa isang span para masukat ang tagal nito; siyasatin ang `dependencies`/`traces` sa Application Insights. Huwag magpadala ng mga prompt, tugon, key, o hilaw na mensahe ng exception na may sensitibong data.

### Mga Health Check

Magpatupad ng pagsubaybay sa kalusugan ng serbisyo ng AI:

I-install ang `fastapi`, `uvicorn`, `httpx`, at ang `azure-identity`. Itakda ang endpoint/mga variable ng deployment sa itaas at bigyan ang tumatawag ng pahintulot na `Cognitive Services OpenAI User`. Gumagamit ang **readiness probe na ito** ng Azure OpenAI v1 data plane kasama ang Entra ID; nagdudulot ito ng bayad na pagtawag sa modelo. Patakbuhin gamit ang `uvicorn health:app` pagkatapos i-save bilang `health.py`. Gumamit ng hiwalay at magaan na liveness check, limitahan ang rate,/i-cache ang mga resulta ng readiness, at huwag ilantad sa publiko ang rutang ito nang walang mga kontrol sa access.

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

Inaasahan: `GET /health/ai-models` nagbabalik ng `200 {"status":"healthy"}` kapag magagamit ang naka-configure na chat deployment, o `503` nang hindi ibinubunyag ang mga detalye ng upstream. Operasyon sa management plane ang paglilista ng mga deployment at hindi ito wastong health probe para sa data plane.

## Mga Susunod na Hakbang

1. **Suriin ang [Gabay sa Integrasyon ng Microsoft Foundry](microsoft-foundry-integration.md)** para sa mga pattern ng integrasyon ng serbisyo
2. **Kumpletuhin ang [Workshop Lab ng AI](ai-workshop-lab.md)** para sa praktikal na karanasan
3. **Ipatupad ang [Mga Kasanayan sa AI para sa Produksyon](../chapter-08-production/production-ai-practices.md)** para sa mga deployment ng enterprise
4. **Tingnan ang [Gabay sa Pag-troubleshoot ng AI](../chapter-07-troubleshooting/ai-troubleshooting.md)** para sa mga karaniwang isyu

## Mga Mapagkukunan

- [Availability ng mga Microsoft Foundry Model](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Dokumentasyon ng Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Pag-scale ng Container Apps](https://learn.microsoft.com/azure/container-apps/scale-app)
- [Pag-optimize ng Gastos ng AI Model](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**Pag-navigate sa mga Kabanata:**
- **📚 Pangunahing Pahina ng Kurso**: [AZD para sa mga Baguhan](../../README.md)
- **📖 Kasalukuyang Kabanata**: Kabanata 2 - Pagbuo na Unang Isinasaalang-alang ang AI
- **⬅️ Nakaraan**: [Mga Ahente ng AI](agents.md)
- **➡️ Susunod**: [Workshop Lab ng AI](ai-workshop-lab.md)
- **🚀 Susunod na Kabanata**: [Kabanata 3: Configuration](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->