# Uvajanje modelov umetne inteligence z Azure Developer CLI

**Krmarjenje po poglavjih:**
- **📚 Domača stran tečaja**: [AZD za začetnike](../../README.md)
- **📖 Trenutno poglavje**: Poglavje 2 – razvoj z umetno inteligenco na prvem mestu
- **⬅️ Prejšnje**: [Agenti umetne inteligence](agents.md)
- **➡️ Naslednje**: [Delavnica o umetni inteligenci](ai-workshop-lab.md)
- **🚀 Naslednje poglavje**: [Poglavje 3: Konfiguracija](../chapter-03-configuration/configuration.md)

Ta vodnik vsebuje izčrpna navodila za uvajanje modelov umetne inteligence s predlogami AZD, od izbire modela do vzorcev uvajanja v produkcijo.

> **Pregled izdaje (2026-11-04):** Povezane spremembe CLI so bile pregledane glede na `azd` `1.37.2`; razpoložljivost modelov, različice in kvote so še vedno odvisne od regije in naročnine. `azd deploy --timeout <seconds>` nadzoruje časovno okno uvajanja storitve, ne zagotavlja pa aktiviranja agenta. Glejte [trenutne opombe ob izdaji in navodila za migracijo umetne inteligence](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

> **Osvežitev modelov (2026-12-10):** Spodnji primeri uporabljajo splošno dostopne modele, preverjene v katalogu,
> ne različic GPT-4.1, ki so zdaj označene kot `Legacy`. Preverite življenjski cikel **in** SKU/kvoto pred
> vsakim uvajanjem; izključite starejše, zastarele in umaknjene različice. Za projekt brez gesel in trenutnega odjemalca v1 uporabite
> primer lokalnega klepeta
> [lokalni primer klepeta](../../examples/azure-openai-chat/README.md).

## Kazalo vsebine

- [Strategija izbire modela](#model-selection-strategy)
- [Konfiguracija AZD za modele umetne inteligence](#azd-configuration-for-ai-models)
- [Vzorci uvajanja](#deployment-patterns)
- [Upravljanje modelov](#model-management)
- [Premisleki za produkcijo](#production-considerations)
- [Spremljanje in opazljivost](#monitoring-and-observability)

## Strategija izbire modela

### Modeli Azure OpenAI v Microsoft Foundry

Izberite pravi model za svoj primer uporabe:

Uvajanja modelov določite v Bicepu (spodaj), ne pa v poljubnih `services.*.config.AZURE_OPENAI_MODELS` nastavitvah. AZD takšne nastavitve ne razume kot seznama virov modelov. Storitev `project` kaže na izvorno kodo aplikacije, ne na njen `infra/` imenik.

Primeri uporabljajo `gpt-5.4-mini` različico **`2026-03-17`**, `gpt-6.1-sol` različica
**`2026-09-29`**, in različico vdelav **`1`**. Ob pregledu so bili navedeni kot
`GenerallyAvailable` v regiji East US 2. Pred zagotavljanjem preverite natančno različico modela
in SKU uvajanja v svoji regiji/in računu.

### Načrtovanje zmogljivosti modela

| Vrsta modela | Primer uporabe | Okvirna potreba po žetonih | Premisleki glede stroškov |
|------------|----------|---------------------|-------------------|
| gpt-5.4-mini | Klepet, vprašanja in odgovori | 10.000–50.000 TPM | Ocenite stroške in kakovost glede na svojo obremenitev |
| gpt-6.1-sol | Zahtevna opravila | 20.000–100.000 TPM | Ocenite izboljšanje kakovosti glede na stroške žetonov |
| text-embedding-3-large | Iskanje, RAG | 30.000–120.000 TPM | Upoštevajte tako promet za vnos podatkov kot promet poizvedb |
| Whisper | Pretvorba govora v besedilo | Načrtujte glede na trajanje zvoka in omejitve zahtev | Ne uporabljajte formule za zmogljivost TPM besedilnih modelov |

TPM pomeni žetone na minuto. ARM `sku.capacity` uporablja **enote, specifične za model/in SKU**,
ne pa surovih TPM. Ne predpostavljajte, da ena enota vedno pomeni 1.000 TPM pri sodobnem modelu za sklepanje
. V dokumentaciji za
[kvote](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic).
so prikazani okvirni razponi potreb, ne priporočila za določitev velikosti.

## Konfiguracija AZD za modele umetne inteligence

### Konfiguracija predloge Bicep

Uvajanja modelov ustvarite s predlogami Bicep:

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

To je primer razvojne infrastrukture z obsegom skupine virov **in ne popolna predloga aplikacije AZD**, Račun dovoljuje dostop prek javnega omrežja in za klicatelje zahteva preverjanje pristnosti Entra ID/z RBAC (`Cognitive Services OpenAI User` za klicatelje). Produkcija potrebuje zasebno končno točko, DNS in povezljivost aplikacije, opisane v 8. poglavju. AZD potrebuje tudi preslikavo parametrov glavne predloge/in vire gostitelja aplikacije; za celovito uvajanje uporabite delujoč primer.

### Spremenljivke okolja

Konfigurirajte okolje aplikacije:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-5.4-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

To so imena, določena v aplikaciji; povežite jih s konfiguracijo gostitelja. Končna točka Azure OpenAI v1, ki jo uporablja spodnji pregled stanja, ne potrebuje časovno označenega `api-version` parametra poizvedbe; starejše `AzureOpenAI` stranke ga potrebujejo, zato upoštevajte generacijo API-ja, ki jo uporablja vaša aplikacija.

## Vzorci uvajanja

### Vzorec 1: uvajanje v eni regiji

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

Najprimernejše za:
- Razvoj in testiranje
- Aplikacije za en trg
- Optimizacijo stroškov

### Vzorec 2: uvajanje v več regijah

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

Izpuščene lastnosti računa/SKU je treba navesti; ta fragment v zapisani obliki ni primeren za uvajanje. Modele uvedite v vsakem računu, usmerjanje zahtev/preklop ob odpovedi in nadzor lokacije podatkov pa izvedite ločeno.

Najprimernejše za:
- Globalne aplikacije
- Zahteve glede visoke razpoložljivosti
- Porazdelitev obremenitve

### Vzorec 3: hibridno uvajanje

Združite modele Microsoft Foundry z drugimi storitvami umetne inteligence:

Spodnji fragmenti predvidevajo, da sta imeni in `location` določeni v nadrejeni predlogi.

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

## Upravljanje modelov

### Nadzor različic

Različice modelov spremljajte v konfiguraciji aplikacije ali IaC. Ta JSON je **primer, določen v aplikaciji**, in ne vgrajena shema modelov AZD; nadomestni model je treba izrecno implementirati in uvesti:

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

### Posodobitve modelov

Uporabite kavelj AZD za preverjanje razpoložljivosti samo za branje, nato posodobite IaC in ga zagotovite:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-5.4-mini' && lifecycleStatus=='GenerallyAvailable']"

```

Zaženite `azd up` **zunaj** kavlja, da uveljavite spremenjeno infrastrukturo modela in uvedete kodo. Nikoli ne kličite `azd deploy` iz `predeploy` kavlja: to rekurzivno sproži isti kavelj. `azd deploy --timeout 1800` podaljša časovno omejitev uvajanja aplikacije; ne posodobi virov Bicep.

### A/B testiranje

Spodnji ponazoritveni vir izbere ime uvajanja in zmogljivost; ustvari **eno** uvajanje, ne pa A/B testa. Za pravi poskus zagotovite dva ločena vira uvajanja, usmerite nadzorovan delež zahtev k vsakemu in primerjajte kakovost, zakasnitev ter stroške. Predpostavlja, da je `openAi` iz primera računa:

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

## Premisleki za produkcijo

### Načrtovanje zmogljivosti

Izračunajte potrebno zmogljivost glede na vzorce uporabe:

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

Pričakovani rezultat: `Required capacity: 9100 TPM`. Delite z dokumentiranim številom TPM na enoto za izbrani model/SKU-ja,
zaokrožite navzgor ter preverite oceno omejitev RPM in hitrosti storitve,
vključno z zahtevanim proračunom za izhodne žetone. Ta ocena ne zagotavlja, da ne bo prišlo do omejevanja.

### Konfiguracija samodejnega prilagajanja

Konfigurirajte samodejno prilagajanje za Container Apps:

**Delni vir:** združite `template.scale` nastavitve s popolno aplikacijo Container App, ki vključuje lokacijo, upravljano okolje, sliko vsebnika, vire in vhodni promet. Prilagajanje števila replik ne poveča kvote modela.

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

### Optimizacija stroškov

Uvedite nadzor stroškov:

**Ponazoritveni vir proračuna:** določite `budgetStartDate` kot prvi dan trenutnega meseca v UTC (na primer `2026-11-01T00:00:00Z` za ta pregled), in zamenjajte kontaktni naslov. Začetni datum mora ustrezati trenutnim datumskim omejitvam storitve. Opozorila o proračunu temeljijo na zakasnjenih podatkih za obračun; porabe ne ustavijo.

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

## Spremljanje in opazljivost

### Integracija z Application Insights

Konfigurirajte spremljanje obremenitev umetne inteligence:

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

Fragment vira predpostavlja `applicationInsightsName`, `location`, in obstoječi `logAnalyticsWorkspace`. Zagotovi spremljanje, vendar ne instrumentira aplikacije in ne ustvari meritev po meri.

### Meritve po meri

Spremljajte meritve, značilne za umetno inteligenco:

Uporabite podprto distribucijo [Azure Monitor OpenTelemetry](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python), ne zastarelega `applicationinsights` kompleta SDK za Python. Namestite `azure-monitor-opentelemetry`, konfigurirajte `APPLICATIONINSIGHTS_CONNECTION_STRING`in inicializirajte enkrat ob zagonu:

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

To prikazuje oddajanje atributov, ne pa dejanske instrumentacije klicev modela. Za merjenje trajanja zahteve ovijte pravi klic v razpon; v Application Insights preverite `dependencies`/`traces` . Ne pošiljajte pozivov, odgovorov, ključev ali neobdelanih sporočil izjem, ki vsebujejo občutljive podatke.

### Preverjanja stanja

Uvedite spremljanje stanja storitve umetne inteligence:

Namestite `fastapi`, `uvicorn`, `httpx`, in `azure-identity`. Nastavite končno točko/na zgornje spremenljivke uvajanja ter klicatelju dodelite `Cognitive Services OpenAI User`. Ta **preverjanje pripravljenosti** uporablja ravnino podatkov Azure OpenAI v1 s storitvijo Entra ID; sproži obračunljiv klic modela. Zaženite ga z `uvicorn health:app` po shranjevanju kot `health.py`. Uporabite ločeno, lahko preverjanje živosti, omejite pogostost zahtev/in predpomnite rezultate preverjanja pripravljenosti; te poti ne izpostavljajte javno brez nadzora dostopa.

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

Pričakovano: `GET /health/ai-models` vrne `200 {"status":"healthy"}` , ko je konfigurirano uvajanje klepeta uporabno, ali `503` brez razkrivanja podrobnosti o zaledni storitvi. Prikaz uvajanj je operacija ravnine za upravljanje in ni veljavno preverjanje stanja ravnine podatkov.

## Naslednji koraki

1. **Oglejte si [vodnik za integracijo Microsoft Foundry](microsoft-foundry-integration.md)** za vzorce integracije storitev
2. **Opravite [delavnico o umetni inteligenci](ai-workshop-lab.md)** za praktične izkušnje
3. **Uvedite [prakse za produkcijsko umetno inteligenco](../chapter-08-production/production-ai-practices.md)** za uvajanja v podjetjih
4. **Raziščite [vodnik za odpravljanje težav z umetno inteligenco](../chapter-07-troubleshooting/ai-troubleshooting.md)** za pogoste težave

## Viri

- [Razpoložljivost modelov Microsoft Foundry](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Dokumentacija za Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Prilagajanje Container Apps](https://learn.microsoft.com/azure/container-apps/scale-app)
- [Optimizacija stroškov modelov umetne inteligence](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**Krmarjenje po poglavjih:**
- **📚 Domača stran tečaja**: [AZD za začetnike](../../README.md)
- **📖 Trenutno poglavje**: Poglavje 2 – razvoj z umetno inteligenco na prvem mestu
- **⬅️ Prejšnje**: [Agenti umetne inteligence](agents.md)
- **➡️ Naslednje**: [Delavnica o umetni inteligenci](ai-workshop-lab.md)
- **🚀 Naslednje poglavje**: [Poglavje 3: Konfiguracija](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->