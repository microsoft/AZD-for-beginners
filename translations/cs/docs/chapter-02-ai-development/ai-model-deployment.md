# Nasazení modelů AI pomocí Azure Developer CLI

**Navigace v kapitole:**
- **📚 Domovská stránka kurzu**: [AZD For Beginners](../../README.md)
- **📖 Aktuální kapitola**: Kapitola 2 – Vývoj s prioritou AI
- **⬅️ Předchozí**: [Agenti AI](agents.md)
- **➡️ Další**: [Praktická laboratoř AI](ai-workshop-lab.md)
- **🚀 Další kapitola**: [Kapitola 3: Konfigurace](../chapter-03-configuration/configuration.md)

Tato příručka obsahuje podrobné pokyny k nasazování modelů AI pomocí šablon AZD a pokrývá vše od výběru modelu až po vzory nasazení do produkčního prostředí.

> **Kontrola vydání (2026-11-04):** Související změny CLI byly porovnány s `azd` `1.37.2`; dostupnost modelů, jejich verze a kvóty se i nadále liší podle oblasti a předplatného. `azd deploy --timeout <seconds>` řídí dobu nasazení služby, ale nezaručuje aktivaci agenta. Viz [aktuální poznámky k vydání a pokyny k migraci AI](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

> **Aktualizace modelů (2026-12-10):** Níže uvedené příklady používají modely GA ověřené v katalogu,
> nikoli verze GPT-4.1, které jsou nyní označeny jako `Legacy`. Ověřte životní cyklus **a** kvótu SKU/před
> každým nasazením; nepoužívejte starší, zastaralé ani vyřazené verze. Kompletní
> projekt bez hesla a aktuálního klienta v1 získáte pomocí
> [místní ukázky chatu](../../examples/azure-openai-chat/README.md).

## Obsah

- [Strategie výběru modelu](#model-selection-strategy)
- [Konfigurace modelů AI v AZD](#azd-configuration-for-ai-models)
- [Vzory nasazení](#deployment-patterns)
- [Správa modelů](#model-management)
- [Požadavky produkčního prostředí](#production-considerations)
- [Monitorování a observabilita](#monitoring-and-observability)

## Strategie výběru modelu

### Modely Azure OpenAI v Microsoft Foundry

Vyberte správný model pro svůj případ použití:

Deklarujte nasazení modelů v Bicep (níže), nikoli v libovolných `services.*.config.AZURE_OPENAI_MODELS` nastaveních. AZD takové nastavení neinterpretuje jako seznam prostředků modelů. Služba `project` odkazuje na zdrojový kód aplikace, nikoli na její `infra/` adresář.

Příklady používají `gpt-5.4-mini` verzi **`2026-03-17`**, `gpt-6.1-sol` verzi
**`2026-09-29`**, a verzi vkládání **`1`**. V době kontroly byly uvedeny jako
`GenerallyAvailable` ve východní oblasti USA 2. Před zřízením ověřte přesnou verzi každého modelu
a SKU nasazení ve své oblasti/účtu.

### Plánování kapacity modelu

| Typ modelu | Případ použití | Orientační objem tokenů | Nákladová hlediska |
|------------|----------|---------------------|-------------------|
| gpt-5.4-mini | Chat, otázky a odpovědi | 10 000–50 000 TPM | Porovnejte náklady a kvalitu pro svou úlohu |
| gpt-6.1-sol | Složité úlohy | 20 000–100 000 TPM | Vyhodnoťte přínos v kvalitě vzhledem k nákladům na tokeny |
| text-embedding-3-large | Vyhledávání, RAG | 30 000–120 000 TPM | Zohledněte provoz při příjmu dat i při dotazování |
| Whisper | Převod řeči na text | Plánujte podle délky zvukových záznamů a limitů požadavků | Nepoužívejte vzorec kapacity TPM pro textové modely |

TPM znamená počet tokenů za minutu. ARM `sku.capacity` používá **jednotky specifické pro model/SKU**,
nikoli hrubé TPM. Nepředpokládejte, že jedna jednotka vždy odpovídá 1 000 TPM u moderního modelu
uvažování. Ověřte hodnoty TPM na jednotku i RPM na jednotku podle
[dokumentace ke kvótám](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic).
Tyto rozsahy představují orientační poptávku, nikoli doporučení pro dimenzování.

## Konfigurace modelů AI v AZD

### Konfigurace šablony Bicep

Vytvářejte nasazení modelů pomocí šablon Bicep:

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

Toto je příklad vývojové infrastruktury s rozsahem skupiny prostředků **pro vývojové prostředí**, nikoli úplná šablona aplikace AZD. Účet povoluje přístup k veřejné síti a pro volající vyžaduje ověřování RBAC pomocí Entra ID/s ověřováním RBAC (`Cognitive Services OpenAI User` pro volající). Produkční prostředí vyžaduje privátní koncový bod, DNS a připojení aplikace popsané v kapitole 8. AZD také potřebuje mapování parametrů hlavní šablony/a prostředky hostitele aplikace; pro úplné nasazení použijte funkční ukázku.

### Proměnné prostředí

Nakonfigurujte prostředí aplikace:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-5.4-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

Jde o názvy definované aplikací; propojte je s konfigurací hostitele. Koncový bod Azure OpenAI v1 používaný níže uvedenou kontrolou stavu nevyžaduje datovaný `api-version` parametr dotazu; starší `AzureOpenAI` klienti jej vyžadují, proto se řiďte generací rozhraní API, kterou vaše aplikace používá.

## Vzory nasazení

### Vzor 1: Nasazení v jedné oblasti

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

Vhodné pro:
- Vývoj a testování
- Aplikace pro jeden trh
- Optimalizaci nákladů

### Vzor 2: Nasazení ve více oblastech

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

Vynechané vlastnosti účtu/SKU je nutné zadat; tento fragment nelze použít k nasazení v uvedené podobě. Nasaďte modely v každém účtu a směrování implementujte samostatně/spolu s přepnutím při selhání a řízením umístění dat.

Vhodné pro:
- Globální aplikace
- Požadavky na vysokou dostupnost
- Rozložení zátěže

### Vzor 3: Hybridní nasazení

Kombinujte modely Microsoft Foundry s dalšími službami AI:

Následující fragmenty předpokládají, že názvy a `location` jsou zadány v nadřazené šabloně.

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

## Správa modelů

### Řízení verzí

Sledujte verze modelů v konfiguraci aplikace nebo v kódu IaC. Tento JSON je **příklad definovaný aplikací**, nikoli vestavěné schéma modelu AZD; záložní řešení je nutné implementovat a nasadit výslovně:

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

### Aktualizace modelů

Pomocí háčku AZD proveďte kontrolu dostupnosti pouze pro čtení, potom aktualizujte IaC a zřiďte prostředky:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-5.4-mini' && lifecycleStatus=='GenerallyAvailable']"

```

Spusťte `azd up` **mimo** háček, abyste použili změny infrastruktury modelu a nasadili kód. Nikdy nevolejte `azd deploy` z `predeploy` háčku: tím by se rekurzivně spustil tentýž háček. `azd deploy --timeout 1800` prodlužuje časový limit nasazení aplikace; neaktualizuje prostředky Bicep.

### A/B/testování

Následující orientační prostředek vybírá název nasazení a kapacitu; vytváří **jedno** nasazení, nikoli test A/B. Pro skutečný experiment zřiďte dva odlišné prostředky nasazení, směrujte na každý z nich řízenou část požadavků a porovnejte kvalitu, latenci a náklady. Předpokládá se, že/pochází z příkladu účtu: `openAi` z příkladu účtu:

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

## Požadavky produkčního prostředí

### Plánování kapacity

Vypočítejte požadovanou kapacitu na základě vzorců používání:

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

Očekávaný výstup: `Required capacity: 9100 TPM`. Vydělte hodnotou TPM na jednotku pro vybraný model/SKU,
kterou uvádí dokumentace, zaokrouhlete nahoru a ověřte RPM i odhad limitu rychlosti služby;
započítejte také požadovaný rozpočet na výstup. Tento odhad nezaručuje, že nedojde k omezení provozu.

### Konfigurace automatického škálování

Nakonfigurujte automatické škálování pro Container Apps:

**Částečný prostředek:** slučte `template.scale` nastavení do úplné aplikace Container App s umístěním, spravovaným prostředím, imagí kontejneru, prostředky a příchozím provozem. Škálování replik nezvyšuje kvótu modelu.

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

### Optimalizace nákladů

Zaveďte řízení nákladů:

**Orientační prostředek rozpočtu:** definujte `budgetStartDate` jako první den aktuálního měsíce v UTC, (například `2026-11-01T00:00:00Z` pro účely této kontroly), a nahraďte kontaktní adresu. Počáteční datum musí splňovat aktuální požadavky služby. Upozornění rozpočtu vycházejí ze zpožděných fakturačních údajů; nezastavují utrácení.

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

## Monitorování a observabilita

### Integrace s Application Insights

Nakonfigurujte monitorování úloh AI:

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

Fragment prostředku předpokládá `applicationInsightsName`, `location`a existující `logAnalyticsWorkspace`. Zajišťuje monitorování, ale neinstrumentuje aplikaci ani nevytváří vlastní metriky.

### Vlastní metriky

Sledujte metriky specifické pro AI:

Použijte podporovanou [distribuci Azure Monitor OpenTelemetry](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python), nikoli zastaralou sadu SDK `applicationinsights` pro Python. Nainstalujte `azure-monitor-opentelemetry`, nakonfigurujte `APPLICATIONINSIGHTS_CONNECTION_STRING`a při spuštění aplikace jednou inicializujte:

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

Tento příklad ukazuje výstup atributů, nikoli skutečnou instrumentaci volání modelu. Změřte dobu trvání tak, že skutečný požadavek obalíte do rozsahu; prohlédněte si `dependencies`/`traces` v Application Insights. Neodesílejte výzvy, odpovědi, klíče ani nezpracované chybové zprávy obsahující citlivé údaje.

### Kontroly stavu

Implementujte monitorování stavu služby AI:

Nainstalujte `fastapi`, `uvicorn`, `httpx`a `azure-identity`. Nastavte koncový bod/pomocí výše uvedených proměnných nasazení a udělte volajícímu `Cognitive Services OpenAI User`. Tato **sonda připravenosti** používá datovou rovinu Azure OpenAI v1 s Entra ID; provádí zpoplatněné volání modelu. Spusťte ji pomocí `uvicorn health:app` po uložení jako `health.py`. Použijte samostatnou odlehčenou kontrolu živosti, omezte četnost požadavků,/ukládejte výsledky kontroly připravenosti do mezipaměti a nezpřístupňujte tuto trasu veřejně bez řízení přístupu.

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

Očekávaný výsledek: `GET /health/ai-models` vrátí `200 {"status":"healthy"}` když je nakonfigurované nasazení chatu použitelné, nebo `503` bez odhalení podrobností o nadřazené službě. Výpis nasazení je operace řídicí roviny a není platnou kontrolou stavu datové roviny.

## Další kroky

1. **Projděte si [průvodce integrací Microsoft Foundry](microsoft-foundry-integration.md)** věnovaného vzorům integrace služeb
2. **Absolvujte [praktickou laboratoř AI](ai-workshop-lab.md)** a získejte praktické zkušenosti
3. **Implementujte [postupy pro produkční AI](../chapter-08-production/production-ai-practices.md)** pro podniková nasazení
4. **Projděte si [průvodce řešením potíží s AI](../chapter-07-troubleshooting/ai-troubleshooting.md)** a seznamte se s běžnými problémy

## Zdroje

- [Dostupnost modelů Microsoft Foundry](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Dokumentace k Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Škálování Container Apps](https://learn.microsoft.com/azure/container-apps/scale-app)
- [Optimalizace nákladů na modely AI](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**Navigace v kapitole:**
- **📚 Domovská stránka kurzu**: [AZD For Beginners](../../README.md)
- **📖 Aktuální kapitola**: Kapitola 2 – Vývoj s prioritou AI
- **⬅️ Předchozí**: [Agenti AI](agents.md)
- **➡️ Další**: [Praktická laboratoř AI](ai-workshop-lab.md)
- **🚀 Další kapitola**: [Kapitola 3: Konfigurace](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->