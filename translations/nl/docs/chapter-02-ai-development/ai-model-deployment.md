# Implementatie van AI-modellen met Azure Developer CLI

**Hoofdstuknavigatie:**
- **📚 Cursusstartpagina**: [AZD voor beginners](../../README.md)
- **📖 Huidig hoofdstuk**: Hoofdstuk 2 - AI-firstontwikkeling
- **⬅️ Vorige**: [AI-agents](agents.md)
- **➡️ Volgende**: [AI-workshoplab](ai-workshop-lab.md)
- **🚀 Volgend hoofdstuk**: [Hoofdstuk 3: Configuratie](../chapter-03-configuration/configuration.md)

Deze handleiding biedt uitgebreide instructies voor het implementeren van AI-modellen met AZD-sjablonen, van modelselectie tot implementatiepatronen voor productie.

> **Releasecontrole (2026-11-04):** Gerelateerde CLI-wijzigingen zijn gecontroleerd aan de hand van `azd` `1.37.2`; modelbeschikbaarheid, versies en quota blijven afhankelijk van de regio en het abonnement. `azd deploy --timeout <seconds>` bepaalt het implementatievenster van de service, maar garandeert niet dat de agent wordt geactiveerd. Zie de [actuele releaseopmerkingen en migratierichtlijnen voor AI](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

> **Modelvernieuwing (2026-12-10):** De onderstaande voorbeelden gebruiken GA-modellen die in de catalogus zijn geverifieerd,
> niet de GPT-4.1-versies die nu zijn gemarkeerd als `Legacy`. Controleer de levenscyclus **en** SKU-/quota vóór
> elke implementatie; sluit verouderde, afgeschafte en buiten gebruik gestelde versies uit. Gebruik voor een compleet
> project zonder wachtwoorden en de actuele v1-client het
> [lokale chatvoorbeeld](../../examples/azure-openai-chat/README.md).

## Inhoudsopgave

- [Strategie voor modelselectie](#model-selection-strategy)
- [AZD-configuratie voor AI-modellen](#azd-configuration-for-ai-models)
- [Implementatiepatronen](#deployment-patterns)
- [Modelbeheer](#model-management)
- [Productieoverwegingen](#production-considerations)
- [Monitoring en waarneembaarheid](#monitoring-and-observability)

## Strategie voor modelselectie

### Azure OpenAI-modellen in Microsoft Foundry

Kies het juiste model voor uw gebruikssituatie:

Declareer modelimplementaties in Bicep (hieronder), niet in willekeurige `services.*.config.AZURE_OPENAI_MODELS` instellingen. AZD interpreteert zo'n instelling niet als een lijst met modelresources. De `project` van een service verwijst naar de toepassingsbroncode, niet naar de `infra/` directory.

In de voorbeelden wordt `gpt-5.4-mini` versie **`2026-03-17`**, `gpt-6.1-sol` versie
**`2026-09-29`**, en versie van de embedding **`1`**. Deze werden ten tijde van de beoordeling vermeld als
`GenerallyAvailable` in East US 2. Controleer de exacte modelversie
en implementatie-SKU voor uw regio en/account voordat u resources inricht.

### Capaciteitsplanning voor modellen

| Modeltype | Gebruikssituatie | Indicatieve tokenvraag | Kostenoverwegingen |
|------------|----------|---------------------|-------------------|
| gpt-5.4-mini | Chat, vraag en antwoord | 10.000-50.000 TPM | Vergelijk kosten en kwaliteit voor uw workload |
| gpt-6.1-sol | Complexe taken | 20.000-100.000 TPM | Beoordeel kwaliteitswinst tegenover tokenkosten |
| text-embedding-3-large | Zoeken, RAG | 30.000-120.000 TPM | Houd rekening met zowel opname- als zoekverkeer |
| Whisper | Spraak-naar-tekst | Plan op basis van audioduur en aanvraaglimieten | Pas geen TPM-capaciteitsformule voor tekstmodellen toe |

TPM betekent tokens per minuut. ARM `sku.capacity` gebruikt **model-/SKU-specifieke eenheden**,
geen ruwe TPM. Ga er niet van uit dat één eenheid altijd 1.000 TPM betekent voor een modern redeneer-
model. Controleer zowel TPM per eenheid als RPM per eenheid aan de hand van de
[quotadocumentatie](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic).
Deze bereiken zijn indicatieve vraag, geen aanbevelingen voor capaciteitsplanning.

## AZD-configuratie voor AI-modellen

### Bicep-sjabloonconfiguratie

Maak modelimplementaties via Bicep-sjablonen:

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

Dit is een voorbeeld van infrastructuur met bereik op resourcegroepniveau voor **ontwikkelomgevingen**, geen volledig AZD-toepassingssjabloon. Het account staat openbare netwerktoegang toe en vereist Entra ID-/RBAC-verificatie (`Cognitive Services OpenAI User` voor aanroepers). Voor productie zijn het privé-eindpunt, DNS en de toepassingsconnectiviteit nodig die in hoofdstuk 8 worden beschreven. AZD heeft ook een hoofdsjabloon/met parametertoewijzing en resources voor de toepassingshost nodig; gebruik een werkend voorbeeld voor een volledige implementatie.

### Omgevingsvariabelen

Configureer de toepassingsomgeving:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-5.4-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

Dit zijn door de toepassing gedefinieerde namen; koppel ze aan uw hostconfiguratie. Het Azure OpenAI v1-eindpunt dat hieronder door de statuscontrole wordt gebruikt, vereist de gedateerde `api-version` queryparameter niet; oudere `AzureOpenAI` clients wel, dus volg de API-generatie die uw toepassing gebruikt.

## Implementatiepatronen

### Patroon 1: Implementatie in één regio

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

Geschikt voor:
- Ontwikkeling en testen
- Toepassingen voor één markt
- Kostenoptimalisatie

### Patroon 2: Implementatie in meerdere regio's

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

De weggelaten accounteigenschappen/De SKU moet worden opgegeven; dit fragment kan niet zonder aanpassingen worden geïmplementeerd. Implementeer modellen in elk account en realiseer routering,/failover en gegevensresidentiecontroles afzonderlijk.

Geschikt voor:
- Wereldwijde toepassingen
- Hoge beschikbaarheid
- Verdeling van belasting

### Patroon 3: Hybride implementatie

Combineer Microsoft Foundry-modellen met andere AI-services:

De volgende fragmenten gaan ervan uit dat namen en `location` door het omvattende sjabloon worden aangeleverd.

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

## Modelbeheer

### Versiebeheer

Houd modelversies bij in de configuratie of IaC van uw toepassing. Deze JSON is een **door de toepassing gedefinieerd voorbeeld**, geen ingebouwd AZD-modelschema; een terugvaloptie moet expliciet worden geïmplementeerd en geïmplementeerd:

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

### Modelupdates

Gebruik een AZD-hook voor een alleen-lezen beschikbaarheidscontrole en werk vervolgens IaC bij en richt de resources in:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-5.4-mini' && lifecycleStatus=='GenerallyAvailable']"

```

Voer `azd up` **buiten** de hook uit om gewijzigde modelinfrastructuur toe te passen en code te implementeren. Roep `azd deploy` nooit aan vanuit een `predeploy` hook: hiermee wordt dezelfde hook recursief gestart. `azd deploy --timeout 1800` verlengt een time-out voor de toepassingsimplementatie; het werkt geen Bicep-resources bij.

### Een/B-test

De onderstaande illustratieve resource selecteert een implementatienaam en capaciteit; deze maakt **één** implementatie, geen A/B-test. Richt voor een echt experiment twee afzonderlijke implementatieresources in, stuur een gecontroleerd deel van de aanvragen naar elk ervan en vergelijk kwaliteit, latentie en kosten. Hierbij wordt uitgegaan van `openAi` uit het accountvoorbeeld:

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

## Productieoverwegingen

### Capaciteitsplanning

Bereken de benodigde capaciteit op basis van gebruikspatronen:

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

Verwachte uitvoer: `Required capacity: 9100 TPM`. Deel dit door de/SKU van het geselecteerde model
gedocumenteerde TPM per eenheid, rond naar boven af en controleer de RPM en de schatting van de servicelimieten,
inclusief het aangevraagde uitvoerbudget. Deze schatting garandeert niet dat throttling uitblijft.

### Configuratie voor automatisch schalen

Configureer automatisch schalen voor Container Apps:

**Gedeeltelijke resource:** voeg de `template.scale` instellingen samen in een volledige Container App met locatie, beheerde omgeving, containerimage, resources en ingress. Het schalen van replica's verhoogt het modelquotum niet.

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

### Kostenoptimalisatie

Implementeer kostenbeheersing:

**Illustratieve budgetresource:** stel `budgetStartDate` in op de eerste dag van de huidige maand in UTC (bijvoorbeeld `2026-11-01T00:00:00Z` voor deze beoordeling)en vervang het contactadres. De startdatum moet voldoen aan de actuele datumvereisten van de service. Budgetten geven waarschuwingen op basis van vertraagde factureringsgegevens; ze stoppen de uitgaven niet.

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

## Monitoring en waarneembaarheid

### Integratie met Application Insights

Configureer monitoring voor AI-workloads:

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

Het resourcefragment gaat ervan uit dat `applicationInsightsName`, `location`aanwezig is, evenals een bestaande `logAnalyticsWorkspace`. Het richt monitoring in, maar instrumenteert de app niet en maakt geen aangepaste metrische gegevens aan.

### Aangepaste metrische gegevens

Houd AI-specifieke metrische gegevens bij:

Gebruik de ondersteunde [Azure Monitor OpenTelemetry-distributie](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python), niet de verouderde `applicationinsights` Python SDK. Installeer `azure-monitor-opentelemetry`, configureer `APPLICATIONINSIGHTS_CONNECTION_STRING`en initialiseer één keer bij het opstarten:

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

Dit illustreert het verzenden van attributen, geen daadwerkelijke instrumentatie van modelaanroepen. Plaats de echte aanvraag in een span om de duur ervan te meten; bekijk `dependencies`/`traces` in Application Insights. Verstuur geen prompts, antwoorden, sleutels of onbewerkte uitzonderingsberichten die gevoelige gegevens bevatten.

### Statuscontroles

Implementeer statusmonitoring voor AI-services:

Installeer `fastapi`, `uvicorn`, `httpx`en `azure-identity`. Stel het eindpunt in/op de bovenstaande implementatievariabelen en verleen de aanroeper `Cognitive Services OpenAI User`. Deze **gereedheidscontrole** gebruikt het Azure OpenAI v1-dataplane met Entra ID; er wordt een factureerbare modelaanroep uitgevoerd. Voer dit uit met `uvicorn health:app` nadat u het bestand hebt opgeslagen als `health.py`. Gebruik een afzonderlijke, lichte liveness-controle, beperk het aantal aanvragen,/cache gereedheidsresultaten en stel deze route niet zonder toegangsbeheer openbaar beschikbaar.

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

Verwacht: `GET /health/ai-models` geeft `200 {"status":"healthy"}` terug wanneer de geconfigureerde chatimplementatie bruikbaar is, of `503` zonder details van de upstream-service prijs te geven. Het weergeven van implementaties is een bewerking op het beheervlak en is geen geldige statuscontrole voor het dataplane.

## Volgende stappen

1. **Raadpleeg de [integratiehandleiding voor Microsoft Foundry](microsoft-foundry-integration.md)** voor patronen voor service-integratie
2. **Voltooi het [AI-workshoplab](ai-workshop-lab.md)** voor praktijkervaring
3. **Implementeer [AI-praktijken voor productie](../chapter-08-production/production-ai-practices.md)** voor bedrijfsimplementaties
4. **Verken de [handleiding voor probleemoplossing bij AI](../chapter-07-troubleshooting/ai-troubleshooting.md)** voor veelvoorkomende problemen

## Bronnen

- [Beschikbaarheid van Microsoft Foundry-modellen](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Documentatie van Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Schalen van Container Apps](https://learn.microsoft.com/azure/container-apps/scale-app)
- [Kostenoptimalisatie voor AI-modellen](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**Hoofdstuknavigatie:**
- **📚 Cursusstartpagina**: [AZD voor beginners](../../README.md)
- **📖 Huidig hoofdstuk**: Hoofdstuk 2 - AI-firstontwikkeling
- **⬅️ Vorige**: [AI-agents](agents.md)
- **➡️ Volgende**: [AI-workshoplab](ai-workshop-lab.md)
- **🚀 Volgend hoofdstuk**: [Hoofdstuk 3: Configuratie](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->