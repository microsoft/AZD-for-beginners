# Distribusjon av AI-modeller med Azure Developer CLI

**Kapitelnavigering:**
- **📚 Kursforside**: [AZD for nybegynnere](../../README.md)
- **📖 Gjeldende kapittel**: Kapittel 2 – AI-først-utvikling
- **⬅️ Forrige**: [AI-agenter](agents.md)
- **➡️ Neste**: [AI-verksted](ai-workshop-lab.md)
- **🚀 Neste kapittel**: [Kapittel 3: Konfigurasjon](../chapter-03-configuration/configuration.md)

Denne veiledningen gir omfattende instruksjoner for distribusjon av AI-modeller ved hjelp av AZD-maler, fra valg av modell til mønstre for produksjonsdistribusjon.

> **Gjennomgang av utgivelsen (2026-11-04):** Relaterte CLI-endringer ble gjennomgått opp mot `azd` `1.37.2`; tilgjengelighet av modeller, versjoner og kvoter avhenger fortsatt av region og abonnement. `azd deploy --timeout <seconds>` styrer tidsvinduet for tjenestedistribusjonen, men garanterer ikke at agenten aktiveres. Se [gjeldende versjonsmerknader og veiledning for AI-migrering](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

> **Modelloppdatering (2026-12-10):** Eksemplene nedenfor bruker GA-modeller som er bekreftet i katalogen,
> ikke GPT-4.1-versjoner som nå er merket `Legacy`. Kontroller livssyklusen **og** SKU-/kvoten før
> hver distribusjon; utelat eldre, avviklede og pensjonerte versjoner. For et komplett
> passordløst prosjekt og en oppdatert v1-klient bruker du
> [det lokale chat-eksempelet](../../examples/azure-openai-chat/README.md).

## Innholdsfortegnelse

- [Strategi for modellvalg](#model-selection-strategy)
- [AZD-konfigurasjon for AI-modeller](#azd-configuration-for-ai-models)
- [Distribusjonsmønstre](#deployment-patterns)
- [Modelladministrasjon](#model-management)
- [Produksjonshensyn](#production-considerations)
- [Overvåking og observerbarhet](#monitoring-and-observability)

## Strategi for modellvalg

### Azure OpenAI-modeller i Microsoft Foundry

Velg riktig modell for bruksområdet ditt:

Deklarer modelldistribusjoner i Bicep (nedenfor), ikke i vilkårlige `services.*.config.AZURE_OPENAI_MODELS` innstillinger. AZD tolker ikke en slik innstilling som en liste over modellressurser. En tjenestes `project` viser til applikasjonens kildekode, ikke dens `infra/` katalog.

Eksemplene bruker `gpt-5.4-mini` versjon **`2026-03-17`**, `gpt-6.1-sol` versjon
**`2026-09-29`**, og innebyggingsversjon **`1`**. De var oppført som
`GenerallyAvailable` i East US 2 da gjennomgangen fant sted. Bekreft den nøyaktige modellversjonen
og distribusjons-SKU-en i regionen og/kontoen din før klargjøring.

### Planlegging av modellkapasitet

| Modelltype | Bruksområde | Illustrativt tokenbehov | Kostnadshensyn |
|------------|----------|---------------------|-------------------|
| gpt-5.4-mini | Chat, spørsmål og svar | 10 000–50 000 TPM | Sammenlign kostnad og kvalitet for arbeidsbelastningen din |
| gpt-6.1-sol | Komplekse oppgaver | 20 000–100 000 TPM | Vurder kvalitetsforbedringer opp mot tokenkostnaden |
| text-embedding-3-large | Søk, RAG | 30 000–120 000 TPM | Ta hensyn til både innlasting og spørringstrafikk |
| Whisper | Tale til tekst | Planlegg ut fra lydvarighet og forespørselsgrenser | Ikke bruk en TPM-kapasitetsformel for tekstmodeller |

TPM betyr tokens per minutt. ARM `sku.capacity` bruker **modell-/spesifikke SKU-enheter**,
ikke rå TPM. Ikke anta at én enhet alltid tilsvarer 1 000 TPM for en moderne resonnerings-
modell. Kontroller både TPM per enhet og RPM per enhet mot
[kvotedokumentasjonen](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic).
Disse intervallene viser et illustrativt behov, ikke anbefalinger for dimensjonering.

## AZD-konfigurasjon for AI-modeller

### Konfigurasjon av Bicep-maler

Opprett modelldistribusjoner ved hjelp av Bicep-maler:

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

Dette er et eksempel på infrastruktur med ressursgruppeomfang **for utvikling**, ikke en komplett AZD-applikasjonsmal. Kontoen tillater offentlig nettverkstilgang og krever Entra ID/RBAC-autentisering (`Cognitive Services OpenAI User` for kallere). Produksjon krever det private endepunktet, DNS og applikasjonstilkoblingen som er beskrevet i kapittel 8. AZD trenger også en hovedmal/med parametertilordning og ressurser for applikasjonsverten. Bruk et fungerende eksempel for en komplett distribusjon.

### Miljøvariabler

Konfigurer applikasjonsmiljøet:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-5.4-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

Dette er navn som er definert av applikasjonen; koble dem til vertskonfigurasjonen. Azure OpenAI v1-endepunktet som brukes av helsesjekken nedenfor, krever ikke den daterte `api-version` spørringsparameteren; eldre `AzureOpenAI` klienter gjør det, så følg API-generasjonen som applikasjonen bruker.

## Distribusjonsmønstre

### Mønster 1: Distribusjon i én region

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

Passer best for:
- Utvikling og testing
- Applikasjoner for ett marked
- Kostnadsoptimalisering

### Mønster 2: Distribusjon i flere regioner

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

De utelatte kontoegenskapene/SKU må angis; dette fragmentet kan ikke distribueres slik det står. Distribuer modeller i hver konto, og implementer ruting,/failover og kontroller for datalokalisering separat.

Passer best for:
- Globale applikasjoner
- Krav til høy tilgjengelighet
- Lastfordeling

### Mønster 3: Hybrid distribusjon

Kombiner Microsoft Foundry-modeller med andre AI-tjenester:

Følgende fragmenter forutsetter at navn og `location` leveres av malen de inngår i.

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

## Modelladministrasjon

### Versjonskontroll

Spor modellversjoner i applikasjonskonfigurasjonen eller IaC. Denne JSON-en er et **eksempel definert av applikasjonen**, ikke et innebygd AZD-modellskjema; en reserve må implementeres og distribueres eksplisitt:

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

### Modelloppdateringer

Bruk en AZD-krok til en skrivebeskyttet tilgjengelighetskontroll, og oppdater deretter IaC og klargjør:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-5.4-mini' && lifecycleStatus=='GenerallyAvailable']"

```

Kjør `azd up` **utenfor** kroken for å ta i bruk endret modellinfrastruktur og distribuere kode. Kall aldri `azd deploy` fra en `predeploy` krok: det utløser den samme kroken rekursivt. `azd deploy --timeout 1800` forlenger tidsavbruddet for en applikasjonsdistribusjon; den oppdaterer ikke Bicep-ressurser.

### A/B-testing

Den illustrative ressursen nedenfor velger et distribusjonsnavn og en kapasitet; den oppretter **én** distribusjon, ikke en A/B-test. For et reelt eksperiment klargjør du to separate distribusjonsressurser, sender en kontrollert andel av forespørslene til hver av dem og sammenligner kvalitet, ventetid og kostnad. Det forutsetter `openAi` fra kontoeksempelet:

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

## Produksjonshensyn

### Kapasitetsplanlegging

Beregn nødvendig kapasitet ut fra bruksmønstrene:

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

Forventet utdata: `Required capacity: 9100 TPM`. Del på den valgte modellens/SKU-ens
dokumenterte TPM per enhet, rund opp, og kontroller RPM og tjenestens anslag for hastighetsgrenser,
inkludert det forespurte utdataomfanget. Dette anslaget garanterer ikke at struping unngås.

### Konfigurasjon av automatisk skalering

Konfigurer automatisk skalering for Container Apps:

**Delvis ressursdefinisjon:** slå sammen `template.scale` innstillingene med en komplett Container App som har plassering, administrert miljø, containeravbildning, ressurser og inngående trafikk. Skalering av replikaer øker ikke modellkvoten.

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

### Kostnadsoptimalisering

Implementer kostnadskontroller:

**Illustrativ budsjettressurs:** definer `budgetStartDate` som den første dagen i inneværende måned i UTC (for eksempel `2026-11-01T00:00:00Z` for denne gjennomgangen), og erstatt kontaktadressen. Startdatoen må oppfylle tjenestens gjeldende datokrav. Budsjetter varsler basert på forsinkede faktureringsdata; de stanser ikke forbruket.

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

## Overvåking og observerbarhet

### Integrering med Application Insights

Konfigurer overvåking for AI-arbeidsbelastninger:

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

Ressursfragmentet forutsetter `applicationInsightsName`, `location`, og en eksisterende `logAnalyticsWorkspace`. Det klargjør overvåking, men instrumenterer ikke appen eller oppretter egendefinerte måledata.

### Egendefinerte måledata

Spor AI-spesifikke måledata:

Bruk den støttede [Azure Monitor OpenTelemetry-distribusjonen](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python), ikke det eldre `applicationinsights` Python-SDK-et. Installer `azure-monitor-opentelemetry`, konfigurer `APPLICATIONINSIGHTS_CONNECTION_STRING`og initialiser én gang ved oppstart:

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

Dette viser attributtemisjon, ikke faktisk instrumentering av modellkall. Pakk det virkelige kallet inn i et spor for å måle varigheten, og undersøk `dependencies`/`traces` i Application Insights. Ikke send ledetekster, svar, nøkler eller rå feilmeldinger som inneholder sensitive data.

### Helsesjekker

Implementer helseovervåking av AI-tjenester:

Installer `fastapi`, `uvicorn`, `httpx`og `azure-identity`. Angi endepunktet/og distribusjonsvariablene ovenfor, og gi kalleren `Cognitive Services OpenAI User`. Denne **beredskapssonden** bruker Azure OpenAI v1-dataplanet med Entra ID; den utfører et fakturerbart modellkall. Kjør med `uvicorn health:app` etter at du har lagret som `health.py`. Bruk en separat, lettvekts liveness-kontroll, hastighetsbegrens/og hurtigbufre beredskapsresultater, og ikke gjør denne ruten offentlig tilgjengelig uten tilgangskontroller.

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

Forventet: `GET /health/ai-models` returnerer `200 {"status":"healthy"}` når den konfigurerte chat-distribusjonen kan brukes, eller `503` uten å avsløre detaljer om oppstrømssystemet. Oppføring av distribusjoner er en operasjon på administrasjonsplanet og er ikke en gyldig helsesjekk av dataplanet.

## Neste steg

1. **Se gjennom [veiledningen for integrering med Microsoft Foundry](microsoft-foundry-integration.md)** for mønstre for tjenesteintegrering
2. **Fullfør [AI-verkstedet](ai-workshop-lab.md)** for praktisk erfaring
3. **Implementer [produksjonspraksis for AI](../chapter-08-production/production-ai-practices.md)** for virksomhetsdistribusjoner
4. **Utforsk [veiledningen for feilsøking av AI](../chapter-07-troubleshooting/ai-troubleshooting.md)** for vanlige problemer

## Ressurser

- [Tilgjengelighet for Microsoft Foundry-modeller](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Dokumentasjon for Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Skalering av Container Apps](https://learn.microsoft.com/azure/container-apps/scale-app)
- [Kostnadsoptimalisering for AI-modeller](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**Kapitelnavigering:**
- **📚 Kursforside**: [AZD for nybegynnere](../../README.md)
- **📖 Gjeldende kapittel**: Kapittel 2 – AI-først-utvikling
- **⬅️ Forrige**: [AI-agenter](agents.md)
- **➡️ Neste**: [AI-verksted](ai-workshop-lab.md)
- **🚀 Neste kapittel**: [Kapittel 3: Konfigurasjon](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->