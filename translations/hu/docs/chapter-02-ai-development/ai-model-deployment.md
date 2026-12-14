# AI-modellek üzembe helyezése az Azure Developer CLI-vel

**Fejezetnavigáció:**
- **📚 A kurzus kezdőlapja**: [AZD kezdőknek](../../README.md)
- **📖 Aktuális fejezet**: 2. fejezet – AI-központú fejlesztés
- **⬅️ Előző**: [AI-ügynökök](agents.md)
- **➡️ Következő**: [AI Workshop Lab](ai-workshop-lab.md)
- **🚀 Következő fejezet**: [3. fejezet: Konfiguráció](../chapter-03-configuration/configuration.md)

Ez az útmutató átfogó utasításokat nyújt az AI-modellek AZD-sablonokkal történő üzembe helyezéséhez, a modell kiválasztásától az éles környezetben alkalmazott üzembe helyezési mintákig.

> **Kiadás-ellenőrzés (2026-11-04):** A kapcsolódó CLI-módosításokat összevetettük a következőkkel: `azd` `1.37.2`; a modellek elérhetősége, verziói és kvótái régiónként és előfizetésenként eltérhetnek. `azd deploy --timeout <seconds>` határozza meg a szolgáltatás üzembe helyezési időablakát, de nem garantálja az ügynök aktiválását. Lásd a következőt: [aktuális kiadási megjegyzések és az AI-migrációs útmutató](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

> **Modellfrissítés (2026-12-10):** Az alábbi példák a katalógusban ellenőrzött, általánosan elérhető modelleket használják,
> nem a jelenleg `Legacy`jelölésű GPT-4.1-verziókat. Ellenőrizze az életciklust **és a** termékváltozat/kvótáját minden
> üzembe helyezés előtt; zárja ki a régi, elavult és kivezetett verziókat. Teljes
> jelszó nélküli projekthez és aktuális v1-es klienshez használja a
> [helyi csevegési mintát](../../examples/azure-openai-chat/README.md).

## Tartalomjegyzék

- [Modellválasztási stratégia](#model-selection-strategy)
- [AI-modellek AZD-konfigurációja](#azd-configuration-for-ai-models)
- [Üzembe helyezési minták](#deployment-patterns)
- [Modellkezelés](#model-management)
- [Éles környezeti szempontok](#production-considerations)
- [Monitorozás és megfigyelhetőség](#monitoring-and-observability)

## Modellválasztási stratégia

### Azure OpenAI-modellek a Microsoft Foundryban

Válassza ki a felhasználási céljának megfelelő modellt:

A modellüzembe helyezéseket a Bicepben deklarálja (alább), ne önkényes `services.*.config.AZURE_OPENAI_MODELS` beállításokban. Az AZD nem értelmezi az ilyen beállítást modell-erőforrások listájaként. Egy szolgáltatás `project` az alkalmazás forrására mutat, nem annak `infra/` könyvtárára.

A példák ezt használják: `gpt-5.4-mini` verzió **`2026-03-17`**, `gpt-6.1-sol` verzió
**`2026-09-29`**, és beágyazási verzió **`1`**. Ezeket a felülvizsgálat időpontjában az USA keleti 2 régiójában
`GenerallyAvailable` értékként tüntették fel. A kiépítés előtt ellenőrizze a pontos modellverziót
és az üzembehelyezési termékváltozatot a régiójában és a/fiókjában.

### Modellkapacitás tervezése

| Modelltípus | Felhasználási cél | Szemléltető tokenigény | Költségszempontok |
|------------|----------|---------------------|-------------------|
| gpt-5.4-mini | Csevegés, kérdések és válaszok | 10 000–50 000 TPM | Mérje fel a költséget és a minőséget a saját munkaterhelésénél |
| gpt-6.1-sol | Összetett feladatok | 20 000–100 000 TPM | Értékelje a minőségjavulást a tokenköltséghez viszonyítva |
| text-embedding-3-large | Keresés, RAG | 30 000–120 000 TPM | Számoljon a betöltési és a lekérdezési forgalommal is |
| Whisper | Beszéd szöveggé alakítása | A hanganyag időtartama és a kérések korlátai alapján tervezzen | Ne alkalmazzon szövegmodellekre vonatkozó TPM-kapacitásképletet |

A TPM jelentése: token percenként. Az ARM `sku.capacity` egységeket használ **modell-/termékváltozat-specifikus**,
mennyiségként, nem nyers TPM-ként. Ne feltételezze, hogy egy egység mindig 1000 TPM-nek felel meg egy korszerű gondolkodó
modell esetében. Ellenőrizze a TPM/egység és az RPM/egység értékét a
[kvótadokumentációban](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic).
Ezek az értékek szemléltető igényt jeleznek, nem méretezési ajánlások.

## AI-modellek AZD-konfigurációja

### Bicep-sablon konfigurálása

Hozzon létre modellüzembe helyezéseket Bicep-sablonokkal:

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

Ez egy erőforráscsoport-hatókörű **fejlesztési infrastruktúra-példa**, nem teljes AZD-alkalmazássablon. A fiók engedélyezi a nyilvános hálózati hozzáférést, és Entra ID/RBAC-hitelesítést (`Cognitive Services OpenAI User` igényel a hívóktól). Éles környezetben szükség van a 8. fejezetben ismertetett privát végpontra, DNS-re és alkalmazáskapcsolatra. Az AZD-nek fő sablonra/és paraméterleképezésre, valamint az alkalmazás gazdagép-erőforrásaira is szüksége van; teljes üzembe helyezéshez használjon működő mintát.

### Környezeti változók

Konfigurálja az alkalmazás környezetét:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-5.4-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

Ezek az alkalmazás által meghatározott nevek; kösse be őket a gazdagép konfigurációjába. Az alábbi állapotellenőrzésben használt Azure OpenAI v1-végponthoz nincs szükség dátummal ellátott `api-version` lekérdezési paraméterre; régebbi `AzureOpenAI` kliensek viszont használnak ilyet, ezért kövesse az alkalmazás által használt API-generációt.

## Üzembe helyezési minták

### 1. minta: egyetlen régióban történő üzembe helyezés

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

A következőkre ajánlott:
- Fejlesztés és tesztelés
- Egyetlen piacra szánt alkalmazások
- Költségoptimalizálás

### 2. minta: több régióban történő üzembe helyezés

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

A kihagyott fióktulajdonságok/termékváltozatot meg kell adni; a töredék ebben a formában nem helyezhető üzembe. Helyezzen üzembe modelleket mindegyik fiókban, az útválasztást pedig valósítsa meg külön/a feladatátvételi és az adattárolási helyre vonatkozó szabályozással együtt.

A következőkre ajánlott:
- Globális alkalmazások
- Magas rendelkezésre állást igénylő rendszerek
- Terheléselosztás

### 3. minta: hibrid üzembe helyezés

Kombinálja a Microsoft Foundry modelljeit más AI-szolgáltatásokkal:

A következő töredékek feltételezik, hogy a neveket és az `location` értékeket a befoglaló sablon adja meg.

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

## Modellkezelés

### Verziókezelés

Kövesse a modellverziókat az alkalmazás konfigurációjában vagy az IaC-ben. Ez a JSON-fájl egy **alkalmazás által meghatározott példa**, nem beépített AZD-modellséma; a tartalék modellt külön kell megvalósítani és üzembe helyezni:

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

### Modellfrissítések

Használjon AZD-hookot az elérhetőség csak olvasási célú ellenőrzésére, majd frissítse az IaC-t és futtassa a kiépítést:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-5.4-mini' && lifecycleStatus=='GenerallyAvailable']"

```

Futtassa a `azd up` **hookon kívül** a módosított modellinfrastruktúra alkalmazásához és a kód üzembe helyezéséhez. Soha ne hívja meg a `azd deploy` parancsot egy `predeploy` hookból: az ugyanazt a hookot rekurzívan indítja el. `azd deploy --timeout 1800` meghosszabbítja az alkalmazás üzembe helyezésének időkorlátját; a Bicep-erőforrásokat nem frissíti.

### A/B-tesztelés

Az alábbi szemléltető erőforrás üzembehelyezési nevet és kapacitást választ ki; egyetlen **üzembe helyezést** hoz létre, nem A/B-tesztet. Valódi kísérlethez helyezzen üzembe két különálló üzembehelyezési erőforrást, irányítsa a kérések szabályozott hányadát mindegyikhez, majd hasonlítsa össze a minőséget, a késleltetést és a költséget. A példa a következő értéket feltételezi: `openAi` a fiókpéldából:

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

## Éles környezeti szempontok

### Kapacitástervezés

Számítsa ki a szükséges kapacitást a használati minták alapján:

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

Várható kimenet: `Required capacity: 9100 TPM`. Ossza el a kiválasztott modell/termékváltozatának
dokumentált TPM/egység értékével, kerekítse felfelé, majd ellenőrizze az RPM-et és a szolgáltatás sebességkorlátjának becslését,
beleértve a kért kimenet keretét is. Ez a becslés nem garantálja a korlátozás elkerülését.

### Automatikus skálázás konfigurálása

Konfigurálja a Container Apps automatikus skálázását:

**Részleges erőforrás-definíció:** egyesítse a `template.scale` beállításokat egy teljes Container App-erőforrással, amely tartalmazza a helyet, a felügyelt környezetet, a tárolólemezképet, az erőforrásokat és a bejövő forgalom konfigurációját. A replikák skálázása nem növeli a modellkvótát.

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

### Költségoptimalizálás

Valósítson meg költségszabályozást:

**Szemléltető költségvetési erőforrás:** a következő értékét `budgetStartDate` az aktuális hónap első napjaként adja meg UTC szerint (például `2026-11-01T00:00:00Z` ehhez a felülvizsgálathoz), és cserélje le a kapcsolattartó címét. A kezdődátumnak meg kell felelnie a szolgáltatás aktuális dátumkorlátozásainak. A költségvetések a késleltetett számlázási adatok alapján küldenek riasztásokat; a költést nem állítják le.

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

## Monitorozás és megfigyelhetőség

### Application Insights-integráció

Konfigurálja az AI-munkaterhelések monitorozását:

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

Az erőforrástöredék feltételezi a következőt: `applicationInsightsName`, `location`, valamint egy meglévő `logAnalyticsWorkspace`. Monitorozást biztosít, de nem látja el műszerezéssel az alkalmazást, és nem hoz létre egyéni metrikákat.

### Egyéni metrikák

Kövesse nyomon az AI-specifikus metrikákat:

Használja a támogatott [Azure Monitor OpenTelemetry-disztribúciót](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python), ne a régi `applicationinsights` Python SDK-t. Telepítse a következőt: `azure-monitor-opentelemetry`, konfigurálja a `APPLICATIONINSIGHTS_CONNECTION_STRING`beállítást, és inicializálja egyszer az indításkor:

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

Ez az attribútumok kibocsátását szemlélteti, nem a tényleges modellhívások műszerezését. A futásidő méréséhez foglalja spanbe a valódi kérést; vizsgálja meg a következőt: `dependencies`/`traces` az Application Insightsban. Ne küldjön érzékeny adatokat tartalmazó promptokat, válaszokat, kulcsokat vagy nyers kivételüzeneteket.

### Állapotellenőrzések

Valósítsa meg az AI-szolgáltatás állapotának monitorozását:

Telepítse a következőt: `fastapi`, `uvicorn`, `httpx`, valamint a `azure-identity`csomagot. Állítsa be a végpontot/a fenti üzembehelyezési változók alapján, és adjon a hívónak `Cognitive Services OpenAI User`jogosultságot. Ez a **készenléti ellenőrzés** az Azure OpenAI v1 adatsíkját használja Entra ID-hitelesítéssel; számlázott modellhívást kezdeményez. Futtassa a következővel: `uvicorn health:app` miután a fájlt a következő néven mentette: `health.py`. Használjon külön, könnyű életképesség-ellenőrzést, korlátozza a kérések gyakoriságát,/gyorsítótárazza a készenléti eredményeket, és hozzáférés-szabályozás nélkül ne tegye nyilvánosan elérhetővé ezt az útvonalat.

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

Várt eredmény: `GET /health/ai-models` a következőt adja vissza: `200 {"status":"healthy"}` ha a konfigurált csevegési üzembe helyezés használható, egyébként pedig `503` anélkül, hogy felfedné a felsőbb rétegbeli részleteket. Az üzembe helyezések listázása felügyeleti síkbeli művelet, ezért nem megfelelő adatsíkbeli állapotellenőrzés.

## Következő lépések

1. **Tekintse át a következőt: [Microsoft Foundry-integrációs útmutató](microsoft-foundry-integration.md)** a szolgáltatások integrációs mintáiért
2. **Végezze el az [AI Workshop Labot](ai-workshop-lab.md)** a gyakorlati tapasztalatszerzésért
3. **Valósítsa meg a következőket: [éles AI-gyakorlatok](../chapter-08-production/production-ai-practices.md)** vállalati üzembe helyezésekhez
4. **Fedezze fel a következőt: [AI-hibaelhárítási útmutató](../chapter-07-troubleshooting/ai-troubleshooting.md)** a gyakori problémák megoldásához

## Források

- [Microsoft Foundry-modellek elérhetősége](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Azure Developer CLI-dokumentáció](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Container Apps skálázása](https://learn.microsoft.com/azure/container-apps/scale-app)
- [AI-modellek költségoptimalizálása](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**Fejezetnavigáció:**
- **📚 A kurzus kezdőlapja**: [AZD kezdőknek](../../README.md)
- **📖 Aktuális fejezet**: 2. fejezet – AI-központú fejlesztés
- **⬅️ Előző**: [AI-ügynökök](agents.md)
- **➡️ Következő**: [AI Workshop Lab](ai-workshop-lab.md)
- **🚀 Következő fejezet**: [3. fejezet: Konfiguráció](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->