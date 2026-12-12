# Implementering af AI-modeller med Azure Developer CLI

**Kapitelnavigation:**
- **📚 Kursusoversigt**: [AZD for begyndere](../../README.md)
- **📖 Aktuelt kapitel**: Kapitel 2 – AI-først-udvikling
- **⬅️ Forrige**: [AI-agenter](agents.md)
- **➡️ Næste**: [AI-workshoplaboratorium](ai-workshop-lab.md)
- **🚀 Næste kapitel**: [Kapitel 3: Konfiguration](../chapter-03-configuration/configuration.md)

Denne vejledning indeholder omfattende instruktioner til implementering af AI-modeller ved hjælp af AZD-skabeloner og dækker alt fra valg af model til mønstre for produktionsimplementering.

> **Gennemgang af udgivelsen (2026-11-04):** Relaterede CLI-ændringer blev gennemgået i forhold til `azd` `1.37.2`; modellers tilgængelighed, versioner og kvoter afhænger fortsat af region og abonnement. `azd deploy --timeout <seconds>` styrer tjenestens implementeringsvindue, men garanterer ikke, at agenten aktiveres. Se [de aktuelle produktbemærkninger og vejledningen til AI-migrering](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

> **Opdatering af modeller (2026-12-10):** Eksemplerne nedenfor bruger GA-modeller, der er verificeret i kataloget,
> ikke GPT-4.1-versioner, der nu er mærket `Legacy`. Kontrollér livscyklus **og** SKU-/kvote før
> hver implementering; udelad ældre, forældede og udfasede versioner. Brug
> for at få et komplet projekt uden adgangskode og en aktuel v1-klient
> [det lokale chateksempel](../../examples/azure-openai-chat/README.md).

## Indholdsfortegnelse

- [Strategi for valg af model](#model-selection-strategy)
- [AZD-konfiguration for AI-modeller](#azd-configuration-for-ai-models)
- [Implementeringsmønstre](#deployment-patterns)
- [Modeladministration](#model-management)
- [Overvejelser vedrørende produktion](#production-considerations)
- [Overvågning og observerbarhed](#monitoring-and-observability)

## Strategi for valg af model

### Azure OpenAI-modeller i Microsoft Foundry

Vælg den rigtige model til dit anvendelsesområde:

Angiv modelimplementeringer i Bicep (nedenfor), ikke i vilkårlige `services.*.config.AZURE_OPENAI_MODELS` indstillinger. AZD fortolker ikke en sådan indstilling som en liste over modelressourcer. En tjenestes `project` henviser til programmets kildekode, ikke dens `infra/` mappe.

Eksemplerne bruger `gpt-5.4-mini` version **`2026-03-17`**, `gpt-6.1-sol` version
**`2026-09-29`**, og version af indlejringsmodellen **`1`**. De var angivet som
`GenerallyAvailable` i East US 2 på tidspunktet for gennemgangen. Bekræft den præcise modelversion
og implementerings-SKU i din regions/konto, før du klargør ressourcerne.

### Planlægning af modelkapacitet

| Modeltype | Anvendelsesområde | Vejledende tokenbehov | Omkostningsovervejelser |
|------------|----------|---------------------|-------------------|
| gpt-5.4-mini | Chat, spørgsmål og svar | 10.000-50.000 TPM | Sammenlign omkostninger og kvalitet for din arbejdsbelastning |
| gpt-6.1-sol | Komplekse opgaver | 20.000-100.000 TPM | Vurder kvalitetsforbedringer i forhold til tokenomkostningerne |
| text-embedding-3-large | Søgning, RAG | 30.000-120.000 TPM | Medregn både dataindlæsning og forespørgselstrafik |
| Whisper | Tale til tekst | Planlæg ud fra lydens varighed og anmodningsgrænser | Brug ikke en TPM-kapacitetsformel for tekstmodeller |

TPM betyder tokens pr. minut. ARM `sku.capacity` bruger **model-/specifikke SKU-enheder**,
ikke rå TPM. Antag ikke, at én enhed altid svarer til 1.000 TPM for en moderne ræsonnerings
model. Kontrollér TPM pr. enhed og RPM pr. enhed i forhold til
[kvotedokumentationen](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic).
Disse intervaller viser vejledende efterspørgsel, ikke anbefalinger til dimensionering.

## AZD-konfiguration for AI-modeller

### Konfiguration af Bicep-skabelon

Opret modelimplementeringer ved hjælp af Bicep-skabeloner:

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

Dette er et eksempel på infrastruktur, der er afgrænset til en ressourcegruppe, **til udvikling**, ikke en komplet AZD-programskabelon. Kontoen tillader adgang til det offentlige netværk og kræver Entra ID/RBAC-godkendelse (`Cognitive Services OpenAI User` for kaldende klienter). Produktion kræver det private slutpunkt, DNS og programforbindelse, der er beskrevet i kapitel 8. AZD kræver også en parameterafbildning for hovedskabelonen/og ressourcer til programværten; brug et fungerende eksempel til en komplet implementering.

### Miljøvariabler

Konfigurer programmets miljø:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-5.4-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

Disse navne er defineret af programmet; forbind dem med værtens konfiguration. Azure OpenAI v1-slutpunktet, der bruges af sundhedstjekket nedenfor, kræver ikke den daterede `api-version` forespørgselsparameter; ældre `AzureOpenAI` klienter gør, så følg den API-generation, som dit program bruger.

## Implementeringsmønstre

### Mønster 1: Implementering i én region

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

Bedst egnet til:
- Udvikling og test
- Programmer til ét marked
- Omkostningsoptimering

### Mønster 2: Implementering i flere regioner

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

De udeladte kontoejenskaber/SKU skal angives; dette fragment kan ikke implementeres, som det er skrevet. Implementér modeller i hver konto, og implementér separat routing,/failover og kontroller for datalokalitet.

Bedst egnet til:
- Globale programmer
- Krav om høj tilgængelighed
- Fordeling af belastning

### Mønster 3: Hybridimplementering

Kombinér Microsoft Foundry-modeller med andre AI-tjenester:

De følgende fragmenter forudsætter, at navne og `location` angives af den overordnede skabelon.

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

## Modeladministration

### Versionsstyring

Følg modelversionerne i programmets konfiguration eller IaC. Denne JSON er et **eksempel defineret af programmet**, ikke et indbygget AZD-skema for modeller; en reserve skal implementeres og udrulles eksplicit:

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

### Modelopdateringer

Brug et AZD-hook til en skrivebeskyttet tilgængelighedskontrol, og opdatér derefter IaC og klargør ressourcerne:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-5.4-mini' && lifecycleStatus=='GenerallyAvailable']"

```

Kør `azd up` **uden for** hooket for at anvende ændringer i modelinfrastrukturen og implementere kode. Kald aldrig `azd deploy` fra et `predeploy` hook: det udløser det samme hook rekursivt. `azd deploy --timeout 1800` forlænger timeout for en programimplementering; det opdaterer ikke Bicep-ressourcer.

### En/B-test

Den vejledende ressource nedenfor vælger et implementeringsnavn og en kapacitet; den opretter **én** implementering, ikke en A/B-test. For et reelt eksperiment skal du klargøre to separate implementeringsressourcer, dirigere en kontrolleret andel af anmodningerne til hver og sammenligne kvalitet, svartid og omkostninger. Den forudsætter `openAi` fra kontoeksemplet:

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

## Overvejelser vedrørende produktion

### Kapacitetsplanlægning

Beregn den nødvendige kapacitet ud fra brugsmønstrene:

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

Forventet output: `Required capacity: 9100 TPM`. Divider med den valgte models/SKU's
dokumenterede TPM pr. enhed, rund op, og kontrollér RPM samt tjenestens estimering af hastighedsgrænser,
herunder det ønskede outputbudget. Dette estimat garanterer ikke, at begrænsning af hastigheden undgås.

### Konfiguration af automatisk skalering

Konfigurer automatisk skalering for Container Apps:

**Delvis ressource:** flet `template.scale` indstillingerne ind i en komplet Container App med placering, administreret miljø, containerafbildning, ressourcer og ingress. Skalering af replikaer øger ikke modelkvoten.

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

### Omkostningsoptimering

Implementér omkostningskontroller:

**Vejledende budgetressource:** definér `budgetStartDate` som den første dag i den aktuelle måned i UTC (for eksempel `2026-11-01T00:00:00Z` til denne gennemgang), og erstat kontaktadressen. Startdatoen skal overholde tjenestens aktuelle datokrav. Budgetter udsender alarmer baseret på forsinkede faktureringsdata; de stopper ikke forbruget.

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

## Overvågning og observerbarhed

### Integration med Application Insights

Konfigurer overvågning af AI-arbejdsbelastninger:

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

Ressourcefragmentet forudsætter `applicationInsightsName`, `location`, samt en eksisterende `logAnalyticsWorkspace`. Det klargør overvågning, men instrumenterer ikke programmet og opretter ikke brugerdefinerede målepunkter.

### Brugerdefinerede målepunkter

Følg AI-specifikke målepunkter:

Brug den understøttede [Azure Monitor OpenTelemetry-distribution](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python), ikke det ældre `applicationinsights` Python SDK. Installér `azure-monitor-opentelemetry`, konfigurer `APPLICATIONINSIGHTS_CONNECTION_STRING`, og initialisér én gang ved opstart:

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

Dette viser udsendelse af attributter, ikke egentlig instrumentering af modelkald. Indpak den faktiske anmodning i et span for at måle dens varighed; undersøg `dependencies`/`traces` i Application Insights. Send ikke prompts, svar, nøgler eller rå fejlmeddelelser, der indeholder følsomme data.

### Sundhedstjek

Implementér overvågning af AI-tjenestens tilstand:

Installér `fastapi`, `uvicorn`, `httpx`, og `azure-identity`. Angiv slutpunktet/fra implementeringsvariablerne ovenfor, og giv klienten `Cognitive Services OpenAI User`. Denne **beredskabskontrol** bruger Azure OpenAI v1-dataplanet med Entra ID; den foretager et fakturerbart modelkald. Kør med `uvicorn health:app` efter lagring som `health.py`. Brug en separat, letvægtskontrol af aktivitet, begræns hastigheden,/cachelagr resultaterne af beredskabskontrollen, og eksponér ikke denne rute offentligt uden adgangskontroller.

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

Forventet: `GET /health/ai-models` returnerer `200 {"status":"healthy"}` når den konfigurerede chatimplementering kan bruges, eller `503` uden at afsløre oplysninger om den bagvedliggende tjeneste. Oplistning af implementeringer er en handling på administrationsplanet og er ikke en gyldig sundhedskontrol af dataplanet.

## Næste trin

1. **Gennemgå [vejledningen til Microsoft Foundry-integration](microsoft-foundry-integration.md)** for mønstre for tjenesteintegration
2. **Gennemfør [AI-workshoplaboratoriet](ai-workshop-lab.md)** for praktisk erfaring
3. **Implementér [produktionspraksis for AI](../chapter-08-production/production-ai-practices.md)** til virksomhedsimplementeringer
4. **Se nærmere på [vejledningen til fejlfinding af AI](../chapter-07-troubleshooting/ai-troubleshooting.md)** for almindelige problemer

## Ressourcer

- [Tilgængelighed af Microsoft Foundry-modeller](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Dokumentation til Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Skalering af Container Apps](https://learn.microsoft.com/azure/container-apps/scale-app)
- [Omkostningsoptimering for AI-modeller](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**Kapitelnavigation:**
- **📚 Kursusoversigt**: [AZD for begyndere](../../README.md)
- **📖 Aktuelt kapitel**: Kapitel 2 – AI-først-udvikling
- **⬅️ Forrige**: [AI-agenter](agents.md)
- **➡️ Næste**: [AI-workshoplaboratorium](ai-workshop-lab.md)
- **🚀 Næste kapitel**: [Kapitel 3: Konfiguration](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->