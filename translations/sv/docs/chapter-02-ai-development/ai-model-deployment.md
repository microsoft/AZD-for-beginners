# Distribution av AI-modeller med Azure Developer CLI

**Kapitelöversikt:**
- **📚 Kursens startsida**: [AZD för nybörjare](../../README.md)
- **📖 Aktuellt kapitel**: Kapitel 2 – AI-först utveckling
- **⬅️ Föregående**: [AI-agenter](agents.md)
- **➡️ Nästa**: [AI Workshop Lab](ai-workshop-lab.md)
- **🚀 Nästa kapitel**: [Kapitel 3: Konfiguration](../chapter-03-configuration/configuration.md)

Den här guiden ger omfattande instruktioner för att distribuera AI-modeller med AZD-mallar och täcker allt från modellval till mönster för produktionsdistribution.

> **Versionsgranskning (2026-11-04):** Relaterade CLI-ändringar granskades mot `azd` `1.37.2`; modellernas tillgänglighet, versioner och kvoter beror fortfarande på region och prenumeration. `azd deploy --timeout <seconds>` styr tidsfönstret för tjänstedistributionen, men garanterar inte att agenten aktiveras. Se [aktuella versionsanteckningar och vägledning för AI-migrering](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

> **Modelluppdatering (2026-12-10):** Exemplen nedan använder GA-modeller som verifierats i katalogen,
> inte GPT-4.1-versioner som nu betecknas som `Legacy`. Kontrollera livscykel **och** SKU-/kvot före
> varje distribution; uteslut äldre, föråldrade och utgångna versioner. Använd
> exemplet med lokal chatt för ett komplett lösenordsfritt projekt och den aktuella v1-klienten:
> [exemplet med lokal chatt](../../examples/azure-openai-chat/README.md).

## Innehållsförteckning

- [Strategi för modellval](#model-selection-strategy)
- [AZD-konfiguration för AI-modeller](#azd-configuration-for-ai-models)
- [Distributionsmönster](#deployment-patterns)
- [Modellhantering](#model-management)
- [Produktionsöverväganden](#production-considerations)
- [Övervakning och observerbarhet](#monitoring-and-observability)

## Strategi för modellval

### Azure OpenAI-modeller i Microsoft Foundry

Välj rätt modell för ditt användningsfall:

Deklarera modelldistributioner i Bicep (nedan), inte i godtyckliga `services.*.config.AZURE_OPENAI_MODELS` inställningar. AZD tolkar inte en sådan inställning som en lista över modellresurser. En tjänsts `project` pekar på programmets källkod, inte dess `infra/` katalog.

Exemplen använder `gpt-5.4-mini` version **`2026-03-17`**, `gpt-6.1-sol` version
**`2026-09-29`**, och inbäddningsversion **`1`**. De angavs som
`GenerallyAvailable` i East US 2 vid granskningstillfället. Bekräfta den exakta modellversionen
och distributions-SKU:n i regionen för ditt/konto innan du etablerar resurserna.

### Kapacitetsplanering för modeller

| Modelltyp | Användningsfall | Illustrativ tokenefterfrågan | Kostnadsöverväganden |
|------------|----------|---------------------|-------------------|
| gpt-5.4-mini | Chatt, frågor och svar | 10 000–50 000 TPM | Jämför kostnad och kvalitet för din arbetsbelastning |
| gpt-6.1-sol | Komplexa uppgifter | 20 000–100 000 TPM | Utvärdera kvalitetsförbättringar i förhållande till tokenkostnaden |
| text-embedding-3-large | Sökning, RAG | 30 000–120 000 TPM | Ta hänsyn till både inläsnings- och frågetrafik |
| Whisper | Tal till text | Planera utifrån ljudlängd och begärandegränser | Använd inte en kapacitetsformel för TPM för textmodeller |

TPM betyder token per minut. ARM `sku.capacity` använder **modell-/SKU-specifika enheter**,
inte råa TPM. Utgå inte från att en enhet alltid motsvarar 1 000 TPM för en modern resonemangs-
modell. Kontrollera TPM per enhet och RPM per enhet mot
[kvotdokumentationen](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic).
Dessa intervall visar illustrativ efterfrågan, inte rekommendationer för dimensionering.

## AZD-konfiguration för AI-modeller

### Konfiguration av Bicep-mall

Skapa modelldistributioner med Bicep-mallar:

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

Det här är ett exempel på infrastruktur med omfång på resursgruppsnivå för **utveckling**, inte en komplett AZD-programmall. Kontot tillåter offentlig nätverksåtkomst och kräver Entra ID/RBAC-autentisering (`Cognitive Services OpenAI User` för anropare). Produktion kräver den privata slutpunkten, DNS och programanslutning som beskrivs i kapitel 8. AZD behöver också en parameterkoppling för huvudmallen/och resurser för programvärden; använd ett fungerande exempel för en komplett distribution.

### Miljövariabler

Konfigurera programmets miljö:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-5.4-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

Det här är namn som definieras av programmet. Koppla dem till värdkonfigurationen. Azure OpenAI v1-slutpunkten som används av hälsokontrollen nedan kräver inte den daterade `api-version` frågeparametern; äldre `AzureOpenAI` klienter gör det, så följ det API som används av programmets version.

## Distributionsmönster

### Mönster 1: Distribution i en region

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

Passar bäst för:
- Utveckling och testning
- Program för en enda marknad
- Kostnadsoptimering

### Mönster 2: Distribution i flera regioner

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

De utelämnade kontoegenskaperna/SKU måste anges; det här fragmentet kan inte distribueras som det är skrivet. Distribuera modeller i varje konto och implementera separat routning,/reservväxling och kontroller för datahemvist.

Passar bäst för:
- Globala program
- Krav på hög tillgänglighet
- Lastfördelning

### Mönster 3: Hybrid distribution

Kombinera Microsoft Foundry-modeller med andra AI-tjänster:

Följande fragment förutsätter att namn och `location` tillhandahålls av den omgivande mallen.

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

## Modellhantering

### Versionshantering

Håll reda på modellversioner i programmets konfiguration eller IaC. Den här JSON-filen är ett **exempel definierat av programmet**, inte ett inbyggt AZD-modellschema; en reservmodell måste implementeras och distribueras uttryckligen:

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

### Modelluppdateringar

Använd en AZD-hook för en skrivskyddad tillgänglighetskontroll och uppdatera sedan IaC och etablera resurserna:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-5.4-mini' && lifecycleStatus=='GenerallyAvailable']"

```

Kör `azd up` **utanför** hooken för att tillämpa ändrad modellinfrastruktur och distribuera kod. Anropa aldrig `azd deploy` från en `predeploy` hook: det utlöser samma hook rekursivt. `azd deploy --timeout 1800` förlänger tidsgränsen för en programdistribution; den uppdaterar inte Bicep-resurser.

### Ett/B-test

Den illustrativa resursen nedan väljer ett distributionsnamn och en kapacitet; den skapar **en** distribution, inte ett A/B-test. För ett verkligt experiment etablerar du två separata distributionsresurser, dirigerar en kontrollerad andel begäranden till var och en och jämför kvalitet, svarstid och kostnad. Den förutsätter `openAi` från kontoexemplet:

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

## Produktionsöverväganden

### Kapacitetsplanering

Beräkna den nödvändiga kapaciteten utifrån användningsmönster:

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

Förväntad utdata: `Required capacity: 9100 TPM`. Dividera med den valda modellens/SKU:ers
dokumenterade TPM per enhet, avrunda uppåt och verifiera RPM samt tjänstens uppskattning av hastighetsbegränsningar,
inklusive den begärda utdatakvoten. Den här uppskattningen garanterar inte att begränsning undviks.

### Konfiguration av automatisk skalning

Konfigurera automatisk skalning för Container Apps:

**Delvis resursdefinition:** sammanfoga `template.scale` inställningarna med en komplett Container App som har plats, hanterad miljö, containeravbildning, resurser och inkommande trafik. Skalning av repliker ökar inte modellkvoten.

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

### Kostnadsoptimering

Implementera kostnadskontroller:

**Illustrativ budgetresurs:** ange `budgetStartDate` som den första dagen i den aktuella månaden i UTC (till exempel `2026-11-01T00:00:00Z` för den här granskningen), och byt ut kontaktadressen. Startdatumet måste uppfylla tjänstens aktuella datumkrav. Budgetar skickar aviseringar baserade på fördröjda faktureringsdata; de stoppar inte utgifter.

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

## Övervakning och observerbarhet

### Application Insights-integrering

Konfigurera övervakning för AI-arbetsbelastningar:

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

Resursfragmentet förutsätter `applicationInsightsName`, `location`, och en befintlig `logAnalyticsWorkspace`. Det etablerar övervakning, men instrumenterar inte appen eller skapar anpassade mått.

### Anpassade mått

Spåra AI-specifika mått:

Använd den stödda [Azure Monitor OpenTelemetry-distributionen](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python), inte det äldre `applicationinsights` Python SDK. Installera `azure-monitor-opentelemetry`, konfigurera `APPLICATIONINSIGHTS_CONNECTION_STRING`, och initiera en gång vid start:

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

Detta visar utsändning av attribut, inte faktisk instrumentering av modellanrop. Omslut det verkliga anropet i ett spann för att mäta dess varaktighet; granska `dependencies`/`traces` i Application Insights. Skicka inte uppmaningar, svar, nycklar eller råa undantagsmeddelanden som innehåller känsliga uppgifter.

### Hälsokontroller

Implementera hälsoövervakning för AI-tjänster:

Installera `fastapi`, `uvicorn`, `httpx`, och `azure-identity`. Ange slutpunkten/för distributionsvariablerna ovan och bevilja anroparen `Cognitive Services OpenAI User`. Den här **beredskapskontrollen** använder Azure OpenAI v1:s dataplan med Entra ID; den gör ett fakturerbart modellanrop. Kör med `uvicorn health:app` efter att du sparat filen som `health.py`. Använd en separat, lättviktig kontroll av livstecken, hastighetsbegränsa/och cachelagra beredskapsresultat, och exponera inte den här routen offentligt utan åtkomstkontroller.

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

Förväntat: `GET /health/ai-models` returnerar `200 {"status":"healthy"}` när den konfigurerade chattdistributionen kan användas, eller `503` utan att avslöja information om uppströmsystemet. Att lista distributioner är en åtgärd på hanteringsplanet och är inte en giltig hälsokontroll på dataplanet.

## Nästa steg

1. **Läs igenom [integreringsguiden för Microsoft Foundry](microsoft-foundry-integration.md)** om mönster för tjänsteintegrering
2. **Slutför [AI Workshop Lab](ai-workshop-lab.md)** för praktisk erfarenhet
3. **Implementera [produktionsrutiner för AI](../chapter-08-production/production-ai-practices.md)** för företagsdistributioner
4. **Utforska [felsökningsguiden för AI](../chapter-07-troubleshooting/ai-troubleshooting.md)** om vanliga problem

## Resurser

- [Tillgänglighet för Microsoft Foundry-modeller](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Dokumentation för Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Skalning av Container Apps](https://learn.microsoft.com/azure/container-apps/scale-app)
- [Kostnadsoptimering för AI-modeller](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**Kapitelöversikt:**
- **📚 Kursens startsida**: [AZD för nybörjare](../../README.md)
- **📖 Aktuellt kapitel**: Kapitel 2 – AI-först utveckling
- **⬅️ Föregående**: [AI-agenter](agents.md)
- **➡️ Nästa**: [AI Workshop Lab](ai-workshop-lab.md)
- **🚀 Nästa kapitel**: [Kapitel 3: Konfiguration](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->