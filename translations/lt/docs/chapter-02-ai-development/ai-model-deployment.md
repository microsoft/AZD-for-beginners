# DI modelių diegimas naudojant Azure Developer CLI

**Skyriaus navigacija:**
- **📚 Kurso pradžia**: [AZD pradedantiesiems](../../README.md)
- **📖 Dabartinis skyrius**: 2 skyrius – DI pirmiausia grindžiamas kūrimas
- **⬅️ Ankstesnis**: [DI agentai](agents.md)
- **➡️ Kitas**: [DI praktinis seminaras](ai-workshop-lab.md)
- **🚀 Kitas skyrius**: [3 skyrius: konfigūracija](../chapter-03-configuration/configuration.md)

Šiame vadove pateikiamos išsamios instrukcijos, kaip diegti DI modelius naudojant AZD šablonus – nuo modelio pasirinkimo iki gamybinio diegimo šablonų.

> **Leidimo peržiūra (2026-11-04):** Susiję CLI pakeitimai buvo peržiūrėti pagal `azd` `1.37.2`; modelių prieinamumas, versijos ir kvotos priklauso nuo regiono ir prenumeratos. `azd deploy --timeout <seconds>` nustato paslaugos diegimo laikotarpį, bet negarantuoja agento aktyvinimo. Žr. [dabartines leidimo pastabas ir DI perkėlimo gaires](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

> **Modelių atnaujinimas (2026-12-10):** Toliau pateiktuose pavyzdžiuose naudojami kataloge patikrinti GA modeliai,
> o ne GPT-4.1 versijos, kurios dabar pažymėtos kaip `Legacy`. Patikrinkite gyvavimo ciklą **ir** SKU/kvotą prieš
> kiekvieną diegimą; nenaudokite pasenusių, nebepalaikomų ar nutrauktų versijų. Jei reikia viso
> projekto be slaptažodžio ir dabartinio v1 kliento, naudokite
> [vietinio pokalbio pavyzdį](../../examples/azure-openai-chat/README.md).

## Turinys

- [Modelio pasirinkimo strategija](#model-selection-strategy)
- [DI modelių AZD konfigūracija](#azd-configuration-for-ai-models)
- [Diegimo šablonai](#deployment-patterns)
- [Modelių valdymas](#model-management)
- [Gamybinės aplinkos aspektai](#production-considerations)
- [Stebėsena ir observabilumas](#monitoring-and-observability)

## Modelio pasirinkimo strategija

### „Azure OpenAI“ modeliai „Microsoft Foundry“ platformoje

Pasirinkite savo naudojimo atvejui tinkamą modelį:

Bicep deklaruokite modelių diegimus (toliau), o ne bet kokiuose `services.*.config.AZURE_OPENAI_MODELS` parametruose. AZD tokio parametro nelaiko modelio išteklių sąrašu. Paslaugos `project` nurodo programos šaltinio, o ne jos `infra/` katalogą.

Pavyzdžiuose naudojama `gpt-5.4-mini` versija **`2026-03-17`**, `gpt-6.1-sol` versija
**`2026-09-29`**, ir įterpinių versija **`1`**. Peržiūros metu jie buvo nurodyti kaip
`GenerallyAvailable` Rytų JAV 2 regione. Prieš parengimą patikrinkite tikslią kiekvieno modelio versiją
ir diegimo SKU savo regiono/paskyroje.

### Modelio talpos planavimas

| Modelio tipas | Naudojimo atvejis | Orientacinė žetonų paklausa | Sąnaudų aspektai |
|------------|----------|---------------------|-------------------|
| gpt-5.4-mini | Pokalbiai, klausimai ir atsakymai | 10 000–50 000 TPM | Įvertinkite sąnaudas ir kokybę pagal savo apkrovą |
| gpt-6.1-sol | Sudėtingos užduotys | 20 000–100 000 TPM | Įvertinkite kokybės pagerėjimą, palyginti su žetonų sąnaudomis |
| text-embedding-3-large | Paieška, RAG | 30 000–120 000 TPM | Atsižvelkite ir į duomenų įkėlimą, ir į užklausų srautą |
| Whisper | Kalbos vertimas tekstu | Planuokite pagal garso trukmę ir užklausų limitus | Netaikykite tekstinio modelio TPM talpos formulės |

TPM reiškia žetonus per minutę. ARM `sku.capacity` naudoja **modeliui/ir SKU būdingus vienetus**,
o ne neapdorotą TPM. Nemanykite, kad vienas vienetas visada atitinka 1 000 TPM šiuolaikiniam samprotavimo
modeliui. Patikrinkite ir TPM vienetui, ir RPM vienetui pagal
[kvotų dokumentaciją](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic).
Šie intervalai yra orientacinė paklausa, o ne talpos rekomendacijos.

## DI modelių AZD konfigūracija

### Bicep šablono konfigūracija

Kurkite modelių diegimus naudodami Bicep šablonus:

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

Tai išteklių grupės aprėpties **kūrimo infrastruktūros pavyzdys**, o ne visas AZD programos šablonas. Paskyroje leidžiama viešojo tinklo prieiga, o autentifikavimui naudojamas „Entra ID“/RBAC autentifikavimas (`Cognitive Services OpenAI User` skambinantiesiems). Gamybinei aplinkai reikia privataus galinio punkto, DNS ir programos ryšio, aprašytų 8 skyriuje. AZD taip pat reikia pagrindinio šablono/parametrų susiejimo ir programos išteklių; visam diegimui naudokite veikiantį pavyzdį.

### Aplinkos kintamieji

Konfigūruokite programos aplinką:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-5.4-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

Tai programos apibrėžti pavadinimai; susiekite juos su pagrindinio kompiuterio konfigūracija. Toliau sveikatos patikroje naudojamam „Azure OpenAI“ v1 galiniam punktui nereikia datos `api-version` užklausos parametro; senesniems `AzureOpenAI` klientams jo reikia, todėl vadovaukitės programos naudojama API karta.

## Diegimo šablonai

### 1 šablonas: diegimas viename regione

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

Tinka:
- Kūrimui ir testavimui
- Vienos rinkos programoms
- Sąnaudoms optimizuoti

### 2 šablonas: diegimas keliuose regionuose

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

Praleistos paskyros ypatybės/SKU turi būti nurodytas; toks fragmentas, koks parašytas, nėra tinkamas diegti. Diekite modelius kiekvienoje paskyroje, o maršrutizavimą/perjungimą į kitą regioną ir duomenų buvimo vietos valdiklius įgyvendinkite atskirai.

Tinka:
- Pasaulinėms programoms
- Didelio pasiekiamumo reikalavimams
- Apkrovos paskirstymui

### 3 šablonas: hibridinis diegimas

Derinkite „Microsoft Foundry“ modelius su kitomis DI paslaugomis:

Toliau pateiktuose fragmentuose daroma prielaida, kad pavadinimai ir `location` pateikiami juos apimančiame šablone.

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

## Modelių valdymas

### Versijų valdymas

Sekite modelių versijas programos konfigūracijoje arba IaC. Šis JSON yra **programos apibrėžtas pavyzdys**, o ne įtaisytosios AZD modelių schemos pavyzdys; atsarginį variantą reikia aiškiai įgyvendinti ir įdiegti:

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

### Modelių naujinimai

Naudokite AZD kablį tik skaitomam prieinamumo patikrinimui, tada atnaujinkite IaC ir parenkite infrastruktūrą:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-5.4-mini' && lifecycleStatus=='GenerallyAvailable']"

```

Paleiskite `azd up` **už** kabliuko ribų, kad pritaikytumėte pakeistą modelio infrastruktūrą ir įdiegtumėte kodą. Niekada nekvieskite `azd deploy` iš `predeploy` kabliuko: taip rekursyviai paleidžiamas tas pats kabliukas. `azd deploy --timeout 1800` pailgina programos diegimo skirtąjį laiką; jis neatnaujina Bicep išteklių.

### A/B testavimas

Toliau pateiktas orientacinis išteklius parenka diegimo pavadinimą ir talpą; jis sukuria **vieną** diegimą, o ne A/B testą. Tikram eksperimentui parenkite du atskirus diegimo išteklius, nukreipkite į kiekvieną jų kontroliuojamą užklausų dalį ir palyginkite kokybę, delsą bei sąnaudas. Daroma prielaida, kad `openAi` naudojama iš paskyros pavyzdžio:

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

## Gamybinės aplinkos aspektai

### Talpos planavimas

Apskaičiuokite reikiamą talpą pagal naudojimo šablonus:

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

Numatomas rezultatas: `Required capacity: 9100 TPM`. Padalykite iš pasirinkto modelio/SKU
dokumentuoto TPM vienetui rodiklio, suapvalinkite į didesnę pusę ir patikrinkite RPM bei paslaugos užklausų dažnio ribų įvertinimą,
įskaitant prašomą išvesties biudžetą. Šis įvertis negarantuoja, kad užklausų ribojimas nebus taikomas.

### Automatinio mastelio keitimo konfigūracija

Konfigūruokite „Container Apps“ automatinį mastelio keitimą:

**Ne visas ištekliaus:** sujunkite šiuos `template.scale` parametrus su visa „Container App“ konfigūracija, nurodydami vietą, valdomą aplinką, konteinerio atvaizdą, išteklius ir gaunamą srautą. Replikų mastelio keitimas nedidina modelio kvotos.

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

### Sąnaudų optimizavimas

Įgyvendinkite sąnaudų valdiklius:

**Orientacinio biudžeto išteklius:** apibrėžkite `budgetStartDate` kaip pirmąją einamojo mėnesio dieną pagal UTC (pavyzdžiui `2026-11-01T00:00:00Z` šiai peržiūrai), ir pakeiskite kontaktinį adresą. Pradžios data turi atitikti dabartinius paslaugos apribojimus. Biudžetų įspėjimai teikiami pagal vėluojančius atsiskaitymo duomenis; jie nesustabdo išlaidų.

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

## Stebėsena ir observabilumas

### „Application Insights“ integravimas

Konfigūruokite DI apkrovų stebėseną:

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

Ištekliaus fragmente daroma prielaida, kad yra `applicationInsightsName`, `location`, ir egzistuojantis `logAnalyticsWorkspace`. Jis parengia stebėseną, bet neinstrumentuoja programos ir nesukuria tinkintų metrikų.

### Tinkintos metrikos

Sekite DI būdingas metrikas:

Naudokite palaikomą [„Azure Monitor OpenTelemetry“ platinamą paketą](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python), o ne pasenusį `applicationinsights` Python SDK. Įdiekite `azure-monitor-opentelemetry`, sukonfigūruokite `APPLICATIONINSIGHTS_CONNECTION_STRING`ir inicijuokite vieną kartą paleidimo metu:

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

Tai parodo atributų siuntimą, o ne tikrą modelio iškvietimų instrumentavimą. Apgaubkite tikrąją užklausą seansu, kad išmatuotumėte jos trukmę; „Application Insights“ peržiūrėkite `dependencies`/`traces` . Nesiųskite raginimų, atsakymų, raktų ar neapdorotų išimčių pranešimų, kuriuose gali būti neskelbtinų duomenų.

### Sveikatos patikros

Įgyvendinkite DI paslaugos sveikatos stebėseną:

Įdiekite `fastapi`, `uvicorn`, `httpx`, ir `azure-identity`. Nustatykite galinio punkto/kintamuosius iš anksčiau pateikto diegimo ir suteikite skambinančiajam `Cognitive Services OpenAI User`. Ši **pasirengimo patikra** naudoja „Azure OpenAI“ v1 duomenų plokštumą su „Entra ID“; ji atlieka apmokestinamą modelio iškvietimą. Paleiskite naudodami `uvicorn health:app` išsaugoję kaip `health.py`. Naudokite atskirą lengvą veikimo patikrą, ribokite dažnį/talpinkite pasirengimo patikros rezultatus ir viešai neatskleiskite šio maršruto be prieigos valdiklių.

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

Tikėtinas rezultatas: `GET /health/ai-models` grąžina `200 {"status":"healthy"}` kai sukonfigūruotas pokalbių diegimas yra tinkamas naudoti, arba `503` neatskleidžiant išsamios informacijos apie aukštesnio lygio paslaugą. Diegimų sąrašas yra valdymo plokštumos operacija, todėl netinka kaip duomenų plokštumos sveikatos patikra.

## Tolesni veiksmai

1. **Peržiūrėkite [„Microsoft Foundry“ integravimo vadovą](microsoft-foundry-integration.md)** ir sužinokite apie paslaugų integravimo šablonus
2. **Užbaikite [DI praktinį seminarą](ai-workshop-lab.md)** ir įgykite praktinės patirties
3. **Įgyvendinkite [gamybinės DI aplinkos praktikas](../chapter-08-production/production-ai-practices.md)** įmonių diegimams
4. **Peržiūrėkite [DI trikčių šalinimo vadovą](../chapter-07-troubleshooting/ai-troubleshooting.md)** ir susipažinkite su dažnomis problemomis

## Ištekliai

- [„Microsoft Foundry“ modelių prieinamumas](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [„Azure Developer CLI“ dokumentacija](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [„Container Apps“ mastelio keitimas](https://learn.microsoft.com/azure/container-apps/scale-app)
- [DI modelių sąnaudų optimizavimas](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**Skyriaus navigacija:**
- **📚 Kurso pradžia**: [AZD pradedantiesiems](../../README.md)
- **📖 Dabartinis skyrius**: 2 skyrius – DI pirmiausia grindžiamas kūrimas
- **⬅️ Ankstesnis**: [DI agentai](agents.md)
- **➡️ Kitas**: [DI praktinis seminaras](ai-workshop-lab.md)
- **🚀 Kitas skyrius**: [3 skyrius: konfigūracija](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->