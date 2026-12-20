# Tehisintellekti mudelite juurutamine Azure Developer CLI abil

**Peatükkide navigeerimine:**
- **📚 Kursuse avaleht**: [AZD algajatele](../../README.md)
- **📖 Praegune peatükk**: Peatükk 2 – tehisintellektikeskne arendus
- **⬅️ Eelmine**: [Tehisintellekti agendid](agents.md)
- **➡️ Järgmine**: [Tehisintellekti töötuba](ai-workshop-lab.md)
- **🚀 Järgmine peatükk**: [Peatükk 3: konfiguratsioon](../chapter-03-configuration/configuration.md)

See juhend annab põhjalikud juhised tehisintellekti mudelite juurutamiseks AZD mallide abil, käsitledes kõike alates mudeli valimisest kuni tootmiskeskkonda juurutamise mustriteni.

> **Väljalaske ülevaatus (2026-11-04):** Seotud CLI muudatused vaadati üle järgmise põhjal `azd` `1.37.2`; mudelite saadavus, versioonid ja kvoodid sõltuvad endiselt regioonist ja tellimusest. `azd deploy --timeout <seconds>` juhib teenuse juurutamise ajavahemikku, kuid ei taga agendi aktiveerimist. Vt [praeguseid väljalaskemärkmeid ja tehisintellekti migratsioonijuhiseid](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

> **Mudelite värskendus (2026-12-10):** Alltoodud näidetes kasutatakse kataloogis kontrollitud GA-mudeleid,
> mitte GPT-4.1 versioone, mis on nüüd märgitud `Legacy`. Kontrollige elutsükli **ja** SKU/kvooti enne
> iga juurutamist; välistage pärand-, aegunud ja kasutuselt kõrvaldatud versioonid. Täieliku
> paroolivaba projekti ja praeguse v1 kliendi jaoks kasutage
> [kohaliku vestluse näidet](../../examples/azure-openai-chat/README.md).

## Sisukord

- [Mudeli valimise strateegia](#model-selection-strategy)
- [Tehisintellekti mudelite AZD konfiguratsioon](#azd-configuration-for-ai-models)
- [Juurutamise mustrid](#deployment-patterns)
- [Mudelite haldamine](#model-management)
- [Tootmiskeskkonna kaalutlused](#production-considerations)
- [Seire ja jälgitavus](#monitoring-and-observability)

## Mudeli valimise strateegia

### Azure OpenAI mudelid Microsoft Foundrys

Valige oma kasutusjuhtumiks sobiv mudel:

Deklareerige mudelite juurutused Bicepis (allpool), mitte suvalistes `services.*.config.AZURE_OPENAI_MODELS` sätetes. AZD ei tõlgenda sellist sätet mudeliressursside loendina. Teenuse `project` viitab rakenduse lähtekoodile, mitte selle `infra/` kataloogile.

Näidetes kasutatakse `gpt-5.4-mini` versiooni **`2026-03-17`**, `gpt-6.1-sol` versiooni
**`2026-09-29`**, ja manustamise versiooni **`1`**. Need olid ülevaatuse ajal East US 2 regioonis loetletud kui
`GenerallyAvailable` . Enne ettevalmistamist kontrollige iga täpset mudeliversiooni
ja juurutamise SKU-d oma regiooni/kontol.

### Mudeli võimsuse kavandamine

| Mudeli tüüp | Kasutusjuht | Näitlik tokenite nõudlus | Kuludega arvestamine |
|------------|----------|---------------------|-------------------|
| gpt-5.4-mini | Vestlus, küsimused ja vastused | 10 000–50 000 TPM | Võrrelge töökoormuse kulu ja kvaliteeti |
| gpt-6.1-sol | Keerukad ülesanded | 20 000–100 000 TPM | Hinnake kvaliteedi paranemist tokenite kuluga võrreldes |
| text-embedding-3-large | Otsing, RAG | 30 000–120 000 TPM | Arvestage nii andmete sisestamise kui ka päringuliiklusega |
| Whisper | Kõnest tekstiks teisendamine | Kavandage helifailide kestuse ja päringupiirangute põhjal | Ärge kasutage tekstimudeli TPM-i võimsuse valemit |

TPM tähendab tokeneid minutis. ARM `sku.capacity` kasutab **mudeli/SKU-põhiseid ühikuid**,
mitte TPM-i algväärtust. Ärge eeldage, et tänapäevase arutlusmudeli puhul vastab üks ühik alati 1000 TPM-ile. Kontrollige
ühiku TPM-i ja RPM-i nii
[kvoodidokumentatsioonist](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic).
Need vahemikud näitlikustavad nõudlust ega ole soovitused mahu kavandamiseks.

## Tehisintellekti mudelite AZD konfiguratsioon

### Bicepi malli konfiguratsioon

Looge mudelijuurutused Bicepi mallide abil:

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

See on ressursirühma ulatusega **arendustaristu näide**, , mitte täielik AZD rakendusemall. Konto lubab juurdepääsu avaliku võrgu kaudu ja nõuab helistajatelt Entra ID/RBAC-autentimist (`Cognitive Services OpenAI User` .)Tootmiskeskkonna jaoks on vaja 8. peatükis kirjeldatud privaatset lõpp-punkti, DNS-i ja rakenduse ühenduvust. AZD vajab ka peamise malli/parameetrite vastendust ja rakenduse hosti ressursse; täielikuks juurutamiseks kasutage töötavat näidet.

### Keskkonnamuutujad

Seadistage oma rakenduse keskkond:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-5.4-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

Need on rakenduse määratletud nimed; siduge need oma hosti konfiguratsiooniga. Allpool tervisekontrollis kasutatav Azure OpenAI v1 lõpp-punkt ei vaja kuupäevaga `api-version` päringuparameetrit; vanemad `AzureOpenAI` kliendid vajavad seda, seega järgige oma rakenduses kasutatava API põlvkonna juhiseid.

## Juurutamise mustrid

### Muster 1: juurutamine ühes regioonis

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

Sobib järgmiseks:
- Arendus ja testimine
- Ühe turu rakendused
- Kulude optimeerimine

### Muster 2: juurutamine mitmes regioonis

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

Väljajäetud konto atribuudid/SKU tuleb määrata; sellisel kujul pole see fragment juurutatav. Juurutage mudelid igas kontos ning rakendage marsruutimine,/tõrkesiire ja andmete asukohaga seotud juhtelemendid eraldi.

Sobib järgmiseks:
- Ülemaailmsed rakendused
- Kõrge käideldavuse nõuded
- Koormuse jaotamine

### Muster 3: hübriidjuurutus

Kombineerige Microsoft Foundry mudeleid teiste tehisintellektiteenustega:

Järgmised fragmendid eeldavad, et nimed ja `location` on määratud neid sisaldavas mallis.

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

## Mudelite haldamine

### Versioonihaldus

Jälgige mudeliversioone oma rakenduse konfiguratsioonis või IaC-s. See JSON on **rakenduse määratletud näide**, , mitte AZD sisseehitatud mudeliskeem; varuvariant tuleb selgesõnaliselt rakendada ja juurutada:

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

### Mudelite värskendamine

Kasutage AZD konksu kirjutuskaitstud saadavuse kontrolliks, seejärel värskendage IaC-d ja käivitage ettevalmistamine:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-5.4-mini' && lifecycleStatus=='GenerallyAvailable']"

```

Käivitage `azd up` **väljaspool** konksu, et rakendada muudetud mudelitaristut ja juurutada kood. Ärge kunagi käivitage `azd deploy` konksust `predeploy` : see käivitab sama konksu rekursiivselt. `azd deploy --timeout 1800` pikendab rakenduse juurutamise ajalõppu; see ei värskenda Bicepi ressursse.

### A/B-testimine

Alltoodud näitlik ressurss valib juurutuse nime ja võimsuse; see loob **ühe** juurutuse, mitte A/B-testi. Tegeliku katse jaoks looge kaks eraldi juurutusressurssi, suunake kummalegi kontrollitud osa päringutest ning võrrelge kvaliteeti, latentsust ja kulu. Eeldatakse, et `openAi` pärineb konto näitest:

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

## Tootmiskeskkonna kaalutlused

### Võimsuse kavandamine

Arvutage vajalik võimsus kasutusmustrite põhjal:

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

Eeldatav väljund: `Required capacity: 9100 TPM`. Jagage valitud mudeli/SKU
dokumenteeritud TPM-iga ühiku kohta, ümardage ülespoole ning kontrollige RPM-i ja teenuse päringupiirangute hinnangut,
sealhulgas päringus soovitud väljundieelarvet. See hinnang ei taga, et piiranguid ei rakendata.

### Automaatse skaleerimise konfiguratsioon

Seadistage automaatne skaleerimine Container Appsi jaoks:

**Osaline ressursimääratlus:** liitke `template.scale` sätted täieliku Container Appiga, mis sisaldab asukohta, hallatavat keskkonda, konteineri tõmmist, ressursse ja sisendliiklust. Koopiate skaleerimine ei suurenda mudeli kvooti.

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

### Kulude optimeerimine

Rakendage kulude juhtimise meetmed:

**Näidis-eelarve ressurss:** määrake `budgetStartDate` käesoleva kuu esimeseks päevaks UTC-s (näiteks `2026-11-01T00:00:00Z` selle ülevaatuse jaoks), ning asendage kontaktiaadress. Alguskuupäev peab vastama teenuse kehtivatele kuupäevapiirangutele. Eelarved annavad märku viivitusega saabuvate arveldusandmete põhjal; need ei peata kulutamist.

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

## Seire ja jälgitavus

### Application Insightsi integreerimine

Seadistage tehisintellekti töökoormuste seire:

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

Ressursifragment eeldab `applicationInsightsName`, `location`ja olemasolevat `logAnalyticsWorkspace`. See loob seiretaristu, kuid ei seadista rakenduse mõõteriistu ega loo kohandatud mõõdikuid.

### Kohandatud mõõdikud

Jälgige tehisintellektipõhiseid mõõdikuid:

Kasutage toetatud [Azure Monitori OpenTelemetry distributsiooni](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python), mitte pärand- `applicationinsights` Pythoni SDK-d. Installige `azure-monitor-opentelemetry`, seadistage `APPLICATIONINSIGHTS_CONNECTION_STRING`ja lähtestage käivitamisel üks kord:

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

See näitlikustab atribuutide väljastamist, mitte tegeliku mudelikutse mõõteriistu. Kestuse mõõtmiseks ümbritsege tegelik päring jäljega; uurige `dependencies`/`traces` Application Insightsis. Ärge saatke viipasid, vastuseid, võtmeid ega tundlikke andmeid sisaldavaid töötlemata eranditeateid.

### Tervisekontrollid

Rakendage tehisintellektiteenuse terviseseiret:

Installige `fastapi`, `uvicorn`, `httpx`ja `azure-identity`. Määrake lõpp-punkt/ülaltoodud juurutuse muutujad ning andke helistajale `Cognitive Services OpenAI User`. See **valmiduskontroll** kasutab Azure OpenAI v1 andmetasandit koos Entra ID-ga; see teeb tasulise mudelikutse. Käivitage käsuga `uvicorn health:app` pärast salvestamist nimega `health.py`. Kasutage eraldi kerget elusolekukontrolli, piirake päringute sagedust,/salvestage valmiduskontrolli tulemused vahemällu ning ärge tehke seda marsruuti avalikult kättesaadavaks ilma juurdepääsukontrollita.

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

Eeldatav tulemus: `GET /health/ai-models` tagastab `200 {"status":"healthy"}` kui konfigureeritud vestlusjuurutus on kasutatav, või `503` avaldamata ülesvoolu teenuse üksikasju. Juurutuste loetlemine on haldustasandi toiming ega sobi andmetasandi tervisekontrolliks.

## Järgmised sammud

1. **Tutvuge juhendiga [Microsoft Foundry integreerimise juhend](microsoft-foundry-integration.md)** teenuse integreerimise mustrite kohta
2. **Läbige [tehisintellekti töötuba](ai-workshop-lab.md)** praktilise kogemuse saamiseks
3. **Rakendage [tootmiskeskkonna tehisintellekti parimaid tavasid](../chapter-08-production/production-ai-practices.md)** ettevõtete juurutuste jaoks
4. **Tutvuge juhendiga [tehisintellekti tõrkeotsingu juhend](../chapter-07-troubleshooting/ai-troubleshooting.md)** levinud probleemide kohta

## Ressursid

- [Microsoft Foundry mudelite saadavus](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Azure Developer CLI dokumentatsioon](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Container Appsi skaleerimine](https://learn.microsoft.com/azure/container-apps/scale-app)
- [Tehisintellekti mudelite kulude optimeerimine](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**Peatükkide navigeerimine:**
- **📚 Kursuse avaleht**: [AZD algajatele](../../README.md)
- **📖 Praegune peatükk**: Peatükk 2 – tehisintellektikeskne arendus
- **⬅️ Eelmine**: [Tehisintellekti agendid](agents.md)
- **➡️ Järgmine**: [Tehisintellekti töötuba](ai-workshop-lab.md)
- **🚀 Järgmine peatükk**: [Peatükk 3: konfiguratsioon](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->