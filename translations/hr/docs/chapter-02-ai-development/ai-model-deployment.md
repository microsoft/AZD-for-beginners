# Implementacija AI modela uz Azure Developer CLI

**Navigacija poglavljima:**
- **📚 Početna stranica tečaja**: [AZD za početnike](../../README.md)
- **📖 Trenutačno poglavlje**: Poglavlje 2 – Razvoj uz AI na prvom mjestu
- **⬅️ Prethodno**: [AI agenti](agents.md)
- **➡️ Sljedeće**: [Radionica AI laboratorija](ai-workshop-lab.md)
- **🚀 Sljedeće poglavlje**: [Poglavlje 3: Konfiguracija](../chapter-03-configuration/configuration.md)

Ovaj vodič pruža sveobuhvatne upute za implementaciju AI modela pomoću predložaka AZD-a, od odabira modela do obrazaca za implementaciju u produkciji.

> **Pregled izdanja (2026-11-04):** Povezane promjene CLI-ja pregledane su u odnosu na `azd` `1.37.2`; dostupnost modela, verzije i kvote ovise o regiji i pretplati. `azd deploy --timeout <seconds>` određuje vremenski okvir implementacije servisa, ali ne jamči aktivaciju agenta. Pogledajte [aktualne napomene o izdanju i upute za migraciju AI-ja](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

> **Osvježavanje modela (2026-12-10):** Primjeri u nastavku koriste modele GA provjerene u katalogu,
> a ne verzije GPT-4.1 koje su sada označene kao `Legacy`. Provjerite životni ciklus **i** SKU/kvotu prije
> svake implementacije; izostavite naslijeđene, zastarjele i povučene verzije. Za projekt bez lozinke i aktualni klijent v1 upotrijebite
> uzorak lokalnog chata
> [Uzorak lokalnog chata](../../examples/azure-openai-chat/README.md).

## Sadržaj

- [Strategija odabira modela](#model-selection-strategy)
- [Konfiguracija AZD-a za AI modele](#azd-configuration-for-ai-models)
- [Obrasci implementacije](#deployment-patterns)
- [Upravljanje modelima](#model-management)
- [Razmatranja za produkciju](#production-considerations)
- [Nadzor i vidljivost](#monitoring-and-observability)

## Strategija odabira modela

### Modeli Azure OpenAI u Microsoft Foundryju

Odaberite odgovarajući model za svoj slučaj upotrebe:

Deklarirajte implementacije modela u Bicepu (u nastavku), a ne u proizvoljnim `services.*.config.AZURE_OPENAI_MODELS` postavkama. AZD takvu postavku ne tumači kao popis resursa modela. Servisni `project` pokazuje na izvorni kod aplikacije, a ne na njezin `infra/` direktorij.

Primjeri upotrebljavaju `gpt-5.4-mini` verziju **`2026-03-17`**, `gpt-6.1-sol` verziju
**`2026-09-29`**, i verziju ugrađivanja **`1`**. Navedeni su kao
`GenerallyAvailable` u regiji East US 2 u trenutku pregleda. Potvrdite točnu verziju svakog modela
i SKU implementacije u svojoj regiji/i računu prije dodjele resursa.

### Planiranje kapaciteta modela

| Vrsta modela | Slučaj upotrebe | Okvirna potražnja za tokenima | Razmatranja troškova |
|------------|----------|---------------------|-------------------|
| gpt-5.4-mini | Chat, pitanja i odgovori | 10 000 – 50 000 TPM | Usporedno testirajte trošak i kvalitetu za svoje radno opterećenje |
| gpt-6.1-sol | Složeni zadaci | 20 000 – 100 000 TPM | Procijenite dobitak u kvaliteti u odnosu na trošak tokena |
| text-embedding-3-large | Pretraživanje, RAG | 30 000 – 120 000 TPM | Uzmite u obzir promet unosa podataka, kao i promet upita |
| Whisper | Govor u tekst | Planirajte na temelju trajanja zvuka i ograničenja zahtjeva | Nemojte primjenjivati formulu kapaciteta TPM-a za tekstne modele |

TPM znači broj tokena u minuti. ARM `sku.capacity` koristi **jedinice specifične za model/i njegov SKU**,
a ne sirovi TPM. Nemojte pretpostaviti da jedna jedinica uvijek znači 1 000 TPM-a za suvremeni model
za zaključivanje. Provjerite TPM po jedinici i RPM po jedinici u odnosu na
[dokumentaciju o kvotama](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic).
Ovi su rasponi okvirna potražnja, a ne preporuke za određivanje veličine.

## Konfiguracija AZD-a za AI modele

### Konfiguracija predloška Bicep

Izradite implementacije modela pomoću predložaka Bicep:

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

Ovo je primjer infrastrukture **za razvoj, ograničen na grupu resursa**, a ne cjelovit predložak aplikacije AZD. Račun dopušta pristup javnoj mreži i za pozivatelje zahtijeva provjeru autentičnosti Entra ID/RBAC-om (`Cognitive Services OpenAI User` za pozivatelje). Za produkciju su potrebni privatna krajnja točka, DNS i povezivost aplikacije opisani u 8. poglavlju. AZD-u je potreban i predložak main/s mapiranjem parametara i resursima glavnog računala aplikacije; za cjelovitu implementaciju upotrijebite funkcionalni uzorak.

### Varijable okruženja

Konfigurirajte okruženje aplikacije:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-5.4-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

To su nazivi definirani aplikacijom; povežite ih s konfiguracijom glavnog računala. Krajnja točka Azure OpenAI v1 koju upotrebljava provjera ispravnosti u nastavku ne zahtijeva datirani `api-version` parametar upita; stariji `AzureOpenAI` klijenti ga zahtijevaju, stoga slijedite generaciju API-ja koju koristi vaša aplikacija.

## Obrasci implementacije

### Obrazac 1: implementacija u jednoj regiji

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

Najprikladnije za:
- Razvoj i testiranje
- Aplikacije za jedno tržište
- Optimizaciju troškova

### Obrazac 2: implementacija u više regija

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

Izostavljena svojstva računa/SKU mora biti naveden; ovaj isječak nije moguće implementirati u prikazanom obliku. Implementirajte modele na svakom računu te zasebno ostvarite usmjeravanje/prebacivanje u slučaju pogreške i kontrole rezidentnosti podataka.

Najprikladnije za:
- Globalne aplikacije
- Zahtjeve za visoku dostupnost
- Raspodjelu opterećenja

### Obrazac 3: hibridna implementacija

Kombinirajte modele Microsoft Foundryja s drugim AI servisima:

Sljedeći isječci pretpostavljaju da nazivi i `location` dolaze iz predloška koji ih sadrži.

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

## Upravljanje modelima

### Kontrola verzija

Pratite verzije modela u konfiguraciji aplikacije ili IaC-u. Ovaj JSON primjer definira **sama aplikacija**, a ne ugrađenu shemu modela AZD-a; rezervni model mora se izričito implementirati i postaviti:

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

### Ažuriranja modela

Upotrijebite AZD kuku za provjeru dostupnosti samo za čitanje, a zatim ažurirajte IaC i dodijelite resurse:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-5.4-mini' && lifecycleStatus=='GenerallyAvailable']"

```

Pokrenite `azd up` **izvan** kuke da biste primijenili promijenjenu infrastrukturu modela i implementirali kod. Nikad nemojte pozivati `azd deploy` iz `predeploy` kuke: time se rekurzivno pokreće ista kuka. `azd deploy --timeout 1800` produljuje vremensko ograničenje implementacije aplikacije; ne ažurira resurse Bicepa.

### A/B testiranje

Okvirni resurs u nastavku odabire naziv implementacije i kapacitet; stvara **jednu** implementaciju, a ne A/B test. Za pravi eksperiment dodijelite resurse dvjema različitim implementacijama, usmjerite kontrolirani dio zahtjeva na svaku od njih te usporedite kvalitetu, latenciju i trošak. Pretpostavlja se da je `openAi` preuzet iz primjera računa:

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

## Razmatranja za produkciju

### Planiranje kapaciteta

Izračunajte potreban kapacitet na temelju obrazaca upotrebe:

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

Očekivani izlaz: `Required capacity: 9100 TPM`. Podijelite s odabranim modelom/SKU-a,
dokumentiranim TPM-om po jedinici, zaokružite naviše te provjerite RPM i procjenu ograničenja brzine servisa,
uključujući zatraženi proračun izlaznih tokena. Ova procjena ne jamči da neće doći do ograničavanja.

### Konfiguracija automatskog skaliranja

Konfigurirajte automatsko skaliranje za Container Apps:

**Djelomični resurs:** spojite `template.scale` postavke s potpunom aplikacijom Container App koja sadrži lokaciju, upravljano okruženje, sliku spremnika, resurse i ulazni promet. Skaliranje replika ne povećava kvotu modela.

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

### Optimizacija troškova

Uvedite kontrole troškova:

**Okvirni resurs proračuna:** definirajte `budgetStartDate` kao prvi dan tekućeg mjeseca u UTC-u (na primjer `2026-11-01T00:00:00Z` za ovaj pregled), a zatim zamijenite adresu za kontakt. Početni datum mora odgovarati trenutačnim ograničenjima servisa. Proračuni šalju upozorenja na temelju zakašnjelih podataka o naplati; ne zaustavljaju potrošnju.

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

## Nadzor i vidljivost

### Integracija s Application Insightsom

Konfigurirajte nadzor za AI radna opterećenja:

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

Isječak resursa pretpostavlja `applicationInsightsName`, `location`i postojeći `logAnalyticsWorkspace`. Omogućuje nadzor, ali ne instrumentira aplikaciju niti stvara prilagođene metrike.

### Prilagođene metrike

Pratite metrike specifične za AI:

Upotrijebite podržanu [distribuciju Azure Monitor OpenTelemetry](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python), a ne naslijeđeni `applicationinsights` Python SDK. Instalirajte `azure-monitor-opentelemetry`, konfigurirajte `APPLICATIONINSIGHTS_CONNECTION_STRING`i inicijalizirajte jednom pri pokretanju:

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

Ovo prikazuje emitiranje atributa, a ne stvarnu instrumentaciju poziva modela. Omotajte stvarni zahtjev u raspon da biste izmjerili njegovo trajanje; pregledajte `dependencies`/`traces` u Application Insightsu. Nemojte slati upite, odgovore, ključeve ni neobrađene poruke iznimki koje sadrže osjetljive podatke.

### Provjere ispravnosti

Implementirajte nadzor ispravnosti AI servisa:

Instalirajte `fastapi`, `uvicorn`, `httpx`i `azure-identity`. Postavite krajnju točku/na varijable implementacije navedene iznad i dodijelite pozivatelju `Cognitive Services OpenAI User`. Ova **provjera spremnosti** koristi podatkovnu ravninu Azure OpenAI v1 uz Entra ID; izvršava naplativi poziv modela. Pokrenite s `uvicorn health:app` nakon spremanja kao `health.py`. Upotrijebite zasebnu laganu provjeru živosti, ograničite učestalost zahtjeva/predmemorirajte rezultate provjera spremnosti i nemojte izlagati ovu rutu javno bez kontrola pristupa.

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

Očekivano: `GET /health/ai-models` vraća `200 {"status":"healthy"}` kada je konfigurirana implementacija chata upotrebljiva, ili `503` bez otkrivanja pojedinosti o pozadinskom servisu. Dohvaćanje popisa implementacija operacija je upravljačke ravnine i nije valjana provjera ispravnosti podatkovne ravnine.

## Sljedeći koraci

1. **Pogledajte [Vodič za integraciju s Microsoft Foundryjem](microsoft-foundry-integration.md)** za obrasce integracije servisa
2. **Dovršite [Radionicu AI laboratorija](ai-workshop-lab.md)** za praktično iskustvo
3. **Implementirajte [Produkcijske prakse za AI](../chapter-08-production/production-ai-practices.md)** za implementacije u poduzećima
4. **Pogledajte [Vodič za otklanjanje poteškoća s AI-jem](../chapter-07-troubleshooting/ai-troubleshooting.md)** za uobičajene probleme

## Resursi

- [Dostupnost modela Microsoft Foundryja](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Dokumentacija za Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Skaliranje Container Apps](https://learn.microsoft.com/azure/container-apps/scale-app)
- [Optimizacija troškova AI modela](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**Navigacija poglavljima:**
- **📚 Početna stranica tečaja**: [AZD za početnike](../../README.md)
- **📖 Trenutačno poglavlje**: Poglavlje 2 – Razvoj uz AI na prvom mjestu
- **⬅️ Prethodno**: [AI agenti](agents.md)
- **➡️ Sljedeće**: [Radionica AI laboratorija](ai-workshop-lab.md)
- **🚀 Sljedeće poglavlje**: [Poglavlje 3: Konfiguracija](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->