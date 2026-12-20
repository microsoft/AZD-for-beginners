# Nasadzovanie modelov AI pomocou Azure Developer CLI

**Navigácia v kapitole:**
- **📚 Domovská stránka kurzu**: [AZD pre začiatočníkov](../../README.md)
- **📖 Aktuálna kapitola**: Kapitola 2 – Vývoj s prioritou AI
- **⬅️ Predchádzajúca**: [Agenti AI](agents.md)
- **➡️ Nasledujúca**: [Laboratórium AI Workshop](ai-workshop-lab.md)
- **🚀 Nasledujúca kapitola**: [Kapitola 3: Konfigurácia](../chapter-03-configuration/configuration.md)

Táto príručka obsahuje podrobné pokyny na nasadzovanie modelov AI pomocou šablón AZD a venuje sa všetkému od výberu modelu až po vzory nasadzovania do produkcie.

> **Kontrola vydania (2026-11-04):** Súvisiace zmeny rozhrania CLI boli skontrolované vo vzťahu k `azd` `1.37.2`; dostupnosť modelov, verzie a kvóty naďalej závisia od oblasti a predplatného. `azd deploy --timeout <seconds>` riadi okno nasadenia služby, ale nezaručuje aktiváciu agenta. Pozrite si [aktuálne poznámky k vydaniu a pokyny na migráciu AI](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

> **Aktualizácia modelov (2026-12-10):** Nasledujúce príklady používajú modely GA overené v katalógu,
> nie verzie GPT-4.1, ktoré sú teraz označené ako `Legacy`. Skontrolujte životný cyklus **a** kvótu SKU/pred
> každým nasadením; vylúčte staršie, zastarané a vyradené verzie. Ak chcete kompletný
> projekt bez hesla a aktuálneho klienta v1, použite
> [lokálnu ukážku chatu](../../examples/azure-openai-chat/README.md).

## Obsah

- [Stratégia výberu modelov](#model-selection-strategy)
- [Konfigurácia AZD pre modely AI](#azd-configuration-for-ai-models)
- [Vzory nasadzovania](#deployment-patterns)
- [Správa modelov](#model-management)
- [Aspekty produkčného prostredia](#production-considerations)
- [Monitorovanie a pozorovateľnosť](#monitoring-and-observability)

## Stratégia výberu modelov

### Modely Azure OpenAI v Microsoft Foundry

Vyberte správny model pre svoj prípad použitia:

Nasadenia modelov deklarujte v Bicep (nižšie), nie v ľubovoľnom `services.*.config.AZURE_OPENAI_MODELS` nastavení. AZD nepovažuje takéto nastavenie za zoznam prostriedkov modelov. Položka `project` služby odkazuje na zdrojový kód aplikácie, nie na jej `infra/` adresár.

V príkladoch sa používa `gpt-5.4-mini` verzia **`2026-03-17`**, `gpt-6.1-sol` verzia
**`2026-09-29`**, a verzia vkladania **`1`**. V čase kontroly boli uvedené ako
`GenerallyAvailable` vo východnej časti USA 2. Pred zriaďovaním potvrďte presnú verziu každého modelu
a SKU nasadenia vo svojom účte/pre danú oblasť.

### Plánovanie kapacity modelov

| Typ modelu | Prípad použitia | Ilustračný dopyt po tokenoch | Aspekty nákladov |
|------------|----------|---------------------|-------------------|
| gpt-5.4-mini | Chat, otázky a odpovede | 10 000 – 50 000 TPM | Porovnajte náklady a kvalitu pre svoju úlohu |
| gpt-6.1-sol | Zložité úlohy | 20 000 – 100 000 TPM | Vyhodnoťte zlepšenie kvality vzhľadom na náklady na tokeny |
| text-embedding-3-large | Vyhľadávanie, RAG | 30 000 – 120 000 TPM | Zohľadnite príjem údajov aj prevádzku pri zadávaní dotazov |
| Whisper | Prevod reči na text | Plánujte podľa dĺžky zvuku a limitov požiadaviek | Nepoužívajte vzorec kapacity TPM pre textové modely |

TPM znamená počet tokenov za minútu. ARM `sku.capacity` používa **jednotky špecifické pre model/SKU**,
nie surové TPM. Nepredpokladajte, že jedna jednotka vždy znamená 1 000 TPM pri modernom uvažovacom
modeli. Hodnoty TPM na jednotku a RPM na jednotku overte v dokumentácii ku kvótam
[dokumentáciu ku kvótam](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic).
Tieto rozsahy predstavujú ilustračný dopyt, nie odporúčania na dimenzovanie.

## Konfigurácia AZD pre modely AI

### Konfigurácia šablóny Bicep

Vytvárajte nasadenia modelov pomocou šablón Bicep:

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

Toto je príklad vývojovej infraštruktúry v rozsahu skupiny prostriedkov **pre vývojové prostredie**, nejde o úplnú šablónu aplikácie AZD. Účet povoľuje prístup k verejnej sieti a na overovanie vyžaduje RBAC pomocou Entra ID/na overovanie RBAC (`Cognitive Services OpenAI User` pre volajúcich). Produkčné prostredie vyžaduje súkromný koncový bod, DNS a pripojenie aplikácie opísané v kapitole 8. AZD potrebuje aj mapovanie parametrov hlavnej šablóny/a prostriedky hostiteľa aplikácie; na úplné nasadenie použite funkčnú ukážku.

### Premenné prostredia

Nakonfigurujte prostredie aplikácie:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-5.4-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

Ide o názvy definované aplikáciou; zapojte ich do konfigurácie hostiteľa. Koncový bod Azure OpenAI v1, ktorý používa nižšie uvedená kontrola stavu, nevyžaduje parameter `api-version` dotazu; starší `AzureOpenAI` klienti ho však vyžadujú, preto sa riaďte generáciou rozhrania API, ktorú používa vaša aplikácia.

## Vzory nasadzovania

### Vzor 1: Nasadenie v jednej oblasti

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

Vhodné pre:
- Vývoj a testovanie
- Aplikácie pre jeden trh
- Optimalizáciu nákladov

### Vzor 2: Nasadenie vo viacerých oblastiach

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

Vynechané vlastnosti účtu/SKU musí byť zadané; v tejto podobe sa tento fragment nedá nasadiť. Nasaďte modely v každom účte a samostatne implementujte smerovanie/záložné prepnutie a kontroly umiestnenia údajov.

Vhodné pre:
- Globálne aplikácie
- Požiadavky na vysokú dostupnosť
- Rozdelenie záťaže

### Vzor 3: Hybridné nasadenie

Kombinujte modely Microsoft Foundry s ďalšími službami AI:

Nasledujúce fragmenty predpokladajú, že názvy a `location` sú zadané v nadradenej šablóne.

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

## Správa modelov

### Riadenie verzií

Sledujte verzie modelov v konfigurácii aplikácie alebo v IaC. Tento JSON je **príklad definovaný aplikáciou**, a nie vstavaná schéma modelu AZD; záložný model treba implementovať a nasadiť výslovne:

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

### Aktualizácie modelov

Pomocou háčika AZD vykonajte kontrolu dostupnosti iba na čítanie a potom aktualizujte IaC a zriaďte ho:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-5.4-mini' && lifecycleStatus=='GenerallyAvailable']"

```

Spustite `azd up` **mimo** háčika, aby sa použila zmenená infraštruktúra modelu a nasadil kód. Nikdy nevolajte `azd deploy` z `predeploy` háčika: opakovane spustí ten istý háčik. `azd deploy --timeout 1800` predlžuje časový limit nasadenia aplikácie; neaktualizuje prostriedky Bicep.

### Testovanie/A/B

Nasledujúci ilustračný prostriedok vyberá názov nasadenia a kapacitu; vytvára **jedno** nasadenie, nie test A/B. Pri skutočnom experimente zriaďte dva odlišné prostriedky nasadenia, smerujte časť požiadaviek do každého z nich a porovnajte kvalitu, latenciu a náklady. Predpokladá sa použitie `openAi` z príkladu účtu:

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

## Aspekty produkčného prostredia

### Plánovanie kapacity

Vypočítajte potrebnú kapacitu na základe vzorcov používania:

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

Očakávaný výstup: `Required capacity: 9100 TPM`. Vydeľte ho hodnotou TPM na jednotku zdokumentovanou pre vybraný model/SKU,
zaokrúhlite nahor a overte RPM aj odhad obmedzení rýchlosti služby,
vrátane požadovaného rozpočtu výstupných tokenov. Tento odhad nezaručuje, že nedôjde k obmedzovaniu.

### Konfigurácia automatického škálovania

Nakonfigurujte automatické škálovanie pre Container Apps:

**Čiastočný prostriedok:** zlúčte `template.scale` nastavenia s úplnou aplikáciou Container App vrátane umiestnenia, spravovaného prostredia, obrazu kontajnera, prostriedkov a vstupného bodu. Škálovanie replík nezvyšuje kvótu modelu.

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

### Optimalizácia nákladov

Implementujte kontroly nákladov:

**Ilustračný prostriedok rozpočtu:** definujte `budgetStartDate` ako prvý deň aktuálneho mesiaca v UTC (napríklad `2026-11-01T00:00:00Z` pre túto kontrolu)a nahraďte kontaktnú adresu. Začiatočný dátum musí spĺňať aktuálne obmedzenia služby. Upozornenia rozpočtu vychádzajú z oneskorených fakturačných údajov; nezastavujú výdavky.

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

## Monitorovanie a pozorovateľnosť

### Integrácia s Application Insights

Nakonfigurujte monitorovanie úloh AI:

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

Fragment prostriedku predpokladá `applicationInsightsName`, `location`a existujúci `logAnalyticsWorkspace`. Zriaďuje monitorovanie, ale neinštrumentuje aplikáciu ani nevytvára vlastné metriky.

### Vlastné metriky

Sledujte metriky špecifické pre AI:

Použite podporovanú distribúciu [Azure Monitor OpenTelemetry](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python), nie staršiu súpravu `applicationinsights` Python SDK. Nainštalujte `azure-monitor-opentelemetry`, nakonfigurujte `APPLICATIONINSIGHTS_CONNECTION_STRING`a inicializujte raz pri spustení:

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

Toto znázorňuje emitovanie atribútov, nie skutočnú inštrumentáciu volaní modelu. Skutočnú požiadavku obaľte do rozsahu, aby ste zmerali jej trvanie; v službe Application Insights skontrolujte `dependencies`/`traces` . Neodosielajte výzvy, odpovede, kľúče ani nespracované chybové správy obsahujúce citlivé údaje.

### Kontroly stavu

Implementujte monitorovanie stavu služieb AI:

Nainštalujte `fastapi`, `uvicorn`, `httpx`a `azure-identity`. Nastavte koncový bod/na premenné nasadenia uvedené vyššie a udeľte volajúcemu oprávnenie `Cognitive Services OpenAI User`. Tento **test pripravenosti** používa dátovú rovinu Azure OpenAI v1 s Entra ID; vyvoláva spoplatnené volanie modelu. Spustite ho pomocou `uvicorn health:app` po uložení ako `health.py`. Používajte samostatnú ľahkú kontrolu aktivity, obmedzujte počet požiadaviek/a ukladajte výsledky kontroly pripravenosti do vyrovnávacej pamäte. Túto trasu nevystavujte verejne bez kontrol prístupu.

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

Očakávaný výsledok: `GET /health/ai-models` vráti `200 {"status":"healthy"}` keď je nakonfigurované nasadenie chatu použiteľné, alebo `503` bez zverejnenia podrobností o nadradenej službe. Zoznam nasadení je operácia riadiacej roviny, a preto nie je platnou kontrolou stavu dátovej roviny.

## Ďalšie kroky

1. **Pozrite si [sprievodcu integráciou Microsoft Foundry](microsoft-foundry-integration.md)** so vzormi integrácie služieb
2. **Dokončite [laboratórium AI Workshop](ai-workshop-lab.md)** a získajte praktické skúsenosti
3. **Implementujte [postupy pre produkčné prostredie AI](../chapter-08-production/production-ai-practices.md)** pri nasadzovaní v podnikoch
4. **Pozrite si [sprievodcu riešením problémov s AI](../chapter-07-troubleshooting/ai-troubleshooting.md)** a nájdite riešenia bežných problémov

## Zdroje

- [Dostupnosť modelov Microsoft Foundry](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Dokumentácia Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Škálovanie Container Apps](https://learn.microsoft.com/azure/container-apps/scale-app)
- [Optimalizácia nákladov na modely AI](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**Navigácia v kapitole:**
- **📚 Domovská stránka kurzu**: [AZD pre začiatočníkov](../../README.md)
- **📖 Aktuálna kapitola**: Kapitola 2 – Vývoj s prioritou AI
- **⬅️ Predchádzajúca**: [Agenti AI](agents.md)
- **➡️ Nasledujúca**: [Laboratórium AI Workshop](ai-workshop-lab.md)
- **🚀 Nasledujúca kapitola**: [Kapitola 3: Konfigurácia](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->