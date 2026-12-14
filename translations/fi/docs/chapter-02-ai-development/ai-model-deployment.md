# Tekoälymallien käyttöönotto Azure Developer CLI:llä

**Luvun navigointi:**
- **📚 Kurssin etusivu**: [AZD For Beginners](../../README.md)
- **📖 Nykyinen luku**: Luku 2 – Tekoäly ensin -kehitys
- **⬅️ Edellinen**: [Tekoälyagentit](agents.md)
- **➡️ Seuraava**: [Tekoälytyöpaja](ai-workshop-lab.md)
- **🚀 Seuraava luku**: [Luku 3: Määritys](../chapter-03-configuration/configuration.md)

Tämä opas sisältää kattavat ohjeet tekoälymallien käyttöönottoon AZD-mallien avulla. Siinä käsitellään kaikkea mallien valinnasta tuotantokäyttöönoton malleihin.

> **Julkaisun tarkistus (2026-11-04):** Aiheeseen liittyvät CLI-muutokset tarkistettiin suhteessa versioon `azd` `1.37.2`; mallien saatavuus, versiot ja kiintiöt riippuvat edelleen alueesta ja tilauksesta. `azd deploy --timeout <seconds>` määrittää palvelun käyttöönottoikkunan, mutta ei takaa agentin aktivointia. Katso [viimeisimmät julkaisutiedot ja tekoälysiirtymän ohjeet](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

> **Mallien päivitys (2026-12-10):** Alla olevissa esimerkeissä käytetään luettelosta varmennettuja yleisesti saatavilla olevia malleja,
> ei GPT-4.1-versioita, jotka on nyt merkitty `Legacy`. Tarkista elinkaari **ja** SKU-/kiintiö ennen
> jokaista käyttöönottoa; jätä pois vanhat, vanhentuneet ja käytöstä poistetut versiot. Täydellistä
> salasanatonta projektia ja nykyistä v1-asiakasohjelmaa varten käytä
> [paikallista chat-esimerkkiä](../../examples/azure-openai-chat/README.md).

## Sisällysluettelo

- [Mallin valintastrategia](#model-selection-strategy)
- [Tekoälymallien AZD-määritys](#azd-configuration-for-ai-models)
- [Käyttöönottomallit](#deployment-patterns)
- [Mallien hallinta](#model-management)
- [Tuotantoon liittyvät näkökohdat](#production-considerations)
- [Valvonta ja havainnoitavuus](#monitoring-and-observability)

## Mallin valintastrategia

### Azure OpenAI -mallit Microsoft Foundryssa

Valitse käyttötarkoitukseesi sopiva malli:

Määritä mallien käyttöönotot Bicepissä (alla), älä mielivaltaisissa `services.*.config.AZURE_OPENAI_MODELS` asetuksissa. AZD ei tulkitse tällaista asetusta malliresurssien luetteloksi. Palvelun `project` osoittaa sovelluksen lähdekoodiin, ei sen `infra/` hakemistoon.

Esimerkeissä käytetään `gpt-5.4-mini` versiota **`2026-03-17`**, `gpt-6.1-sol` versiota
**`2026-09-29`**, ja upotusmallin versiota **`1`**. Ne oli lueteltu muodossa
`GenerallyAvailable` East US 2 -alueella tarkistushetkellä. Varmista kunkin malliversion tarkka versio
ja käyttöönoton SKU omalla alueellasi/olevassa tilissä ennen resurssien luontia.

### Mallikapasiteetin suunnittelu

| Mallityyppi | Käyttötarkoitus | Suuntaa-antava tokenien kysyntä | Kustannuksiin liittyvät näkökohdat |
|------------|----------|---------------------|-------------------|
| gpt-5.4-mini | Chat, kysymykset ja vastaukset | 10 000–50 000 TPM | Vertaa työkuormasi kustannuksia ja laatua |
| gpt-6.1-sol | Monimutkaiset tehtävät | 20 000–100 000 TPM | Arvioi laadun paranemista suhteessa tokenikustannuksiin |
| text-embedding-3-large | Haku, RAG | 30 000–120 000 TPM | Huomioi sekä sisäänotto- että kyselyliikenne |
| Whisper | Puhe tekstiksi | Suunnittele äänitiedostojen keston ja pyyntörajoitusten perusteella | Älä sovella tekstimallien TPM-kapasiteettikaavaa |

TPM tarkoittaa tokeneita minuutissa. ARM `sku.capacity` käyttää **mallin/SKU-kohtaisia yksiköitä,**,
ei raakaa TPM-arvoa. Älä oleta, että yksi yksikkö tarkoittaa aina 1 000 TPM:ää nykyaikaisessa päättelymallissa
. Varmista sekä TPM-yksikköä kohti että RPM-yksikköä kohti -arvot
[kiintiödokumentaatiosta](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic).
Nämä vaihteluvälit kuvaavat suuntaa-antavaa kysyntää, eivät suosituksia kapasiteetin mitoitukseen.

## Tekoälymallien AZD-määritys

### Bicep-mallin määritys

Luo mallien käyttöönotot Bicep-mallien avulla:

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

Tämä on resurssiryhmään rajattu **kehitysinfrastruktuurin esimerkki,**, ei täydellinen AZD-sovellusmalli. Tili sallii julkisen verkkokäytön ja edellyttää soittajilta Entra ID/RBAC-todennusta (`Cognitive Services OpenAI User` käyttäjiltä). Tuotantokäyttö edellyttää luvussa 8 kuvattuja yksityistä päätepistettä, DNS:ää ja sovelluksen yhteyksiä. AZD tarvitsee myös päämallin/parametrien määritykset ja sovelluksen isäntäresurssit; käytä toimivaa esimerkkiä täydelliseen käyttöönottoon.

### Ympäristömuuttujat

Määritä sovelluksen ympäristö:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-5.4-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

Nämä ovat sovelluksessa määritettyjä nimiä; liitä ne isäntäympäristön määrityksiin. Alla olevassa kuntotarkistuksessa käytetty Azure OpenAI v1 -päätepiste ei edellytä päivämäärällistä `api-version` kyselyparametria; vanhemmat `AzureOpenAI` asiakasohjelmat edellyttävät sitä, joten noudata sovelluksesi käyttämää API-sukupolvea.

## Käyttöönottomallit

### Malli 1: käyttöönotto yhdellä alueella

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

Sopii parhaiten seuraaviin:
- Kehitys ja testaus
- Yhden markkina-alueen sovellukset
- Kustannusten optimointi

### Malli 2: käyttöönotto useilla alueilla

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

Pois jätetyt tilin ominaisuudet/SKU on määritettävä; tätä fragmenttia ei voi ottaa käyttöön sellaisenaan. Ota mallit käyttöön kussakin tilissä ja toteuta reititys/sekä vikasietoisuus- ja tietojen sijaintirajoitukset erikseen.

Sopii parhaiten seuraaviin:
- Globaalit sovellukset
- Korkean käytettävyyden vaatimukset
- Kuormituksen jakaminen

### Malli 3: hybridi käyttöönotto

Yhdistä Microsoft Foundry -mallit muihin tekoälypalveluihin:

Seuraavissa fragmenteissa oletetaan, että nimet ja `location` annetaan sisältävässä mallissa.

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

## Mallien hallinta

### Versiohallinta

Seuraa malliversioita sovelluksesi määrityksissä tai IaC:ssä. Tämä JSON on **sovelluksessa määritetty esimerkki,**, ei AZD:n sisäänrakennettu malliskeema; varamalli on toteutettava ja otettava käyttöön erikseen:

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

### Mallien päivitykset

Käytä AZD-koukkua vain luku -tilassa tehtävään saatavuustarkistukseen ja päivitä sitten IaC ja ota se käyttöön:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-5.4-mini' && lifecycleStatus=='GenerallyAvailable']"

```

Suorita `azd up` **koukun ulkopuolella** muuttuneen malliinfrastruktuurin käyttöönottamiseksi ja koodin julkaisemiseksi. Älä koskaan kutsu komentoa `azd deploy` koukusta `predeploy` : se käynnistää saman koukun rekursiivisesti. `azd deploy --timeout 1800` pidentää sovelluksen käyttöönoton aikakatkaisua; se ei päivitä Bicep-resursseja.

### A/B-/testaus

Alla oleva suuntaa-antava resurssi valitsee käyttöönoton nimen ja kapasiteetin; se luo **yhden** käyttöönoton, ei A/B-testiä. Oikeaa koetta varten luo kaksi erillistä käyttöönott-resurssia, ohjaa hallittu osuus pyynnöistä kumpaankin ja vertaa laatua, viivettä ja kustannuksia. Esimerkissä oletetaan, että/on määritetty `openAi` tiliesimerkissä:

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

## Tuotantoon liittyvät näkökohdat

### Kapasiteetin suunnittelu

Laske tarvittava kapasiteetti käyttötapojen perusteella:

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

Odotettu tulos: `Required capacity: 9100 TPM`. Jaa arvo valitun mallin/SKU:n
dokumentoidulla TPM-yksikköä kohti -arvolla, pyöristä ylöspäin ja tarkista RPM sekä palvelun nopeusrajoitusten arvio. Huomioi myös pyydetty tulostebudjetti.
Tämä arvio ei takaa, ettei pyyntöjä rajoiteta.

### Automaattisen skaalauksen määritys

Määritä Container Appsin automaattinen skaalaus:

**Osittainen resurssi:** yhdistä `template.scale` asetukset täydelliseen Container Appsiin, jossa on sijainti, hallittu ympäristö, säilön näköistiedosto, resurssit ja sisääntuloliikenne. Replikoiden skaalaaminen ei lisää mallikiintiötä.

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

### Kustannusten optimointi

Toteuta kustannusten hallinta:

**Suuntaa-antava budjettiresurssi:** määritä `budgetStartDate` kuluvan kuukauden ensimmäiseksi päiväksi UTC-aikana (esimerkiksi `2026-11-01T00:00:00Z` tätä tarkistusta varten)ja korvaa yhteysosoite. Aloituspäivän on täytettävä palvelun nykyiset päivämäärävaatimukset. Budjetit ilmoittavat viiveellä päivittyvistä laskutustiedoista; ne eivät pysäytä kulutusta.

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

## Valvonta ja havainnoitavuus

### Application Insights -integrointi

Määritä tekoälytyökuormien valvonta:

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

Resurssifragmentissa oletetaan, että käytössä on `applicationInsightsName`, `location`ja olemassa oleva `logAnalyticsWorkspace`. Se ottaa valvonnan käyttöön, mutta ei instrumentoi sovellusta eikä luo mukautettuja mittareita.

### Mukautetut mittarit

Seuraa tekoälykohtaisia mittareita:

Käytä tuettua [Azure Monitorin OpenTelemetry-jakelua](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python), älä vanhaa `applicationinsights` Python SDK:ta. Asenna `azure-monitor-opentelemetry`, määritä `APPLICATIONINSIGHTS_CONNECTION_STRING`ja alusta kerran käynnistyksen yhteydessä:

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

Tämä havainnollistaa määritteiden lähettämistä, ei varsinaisten mallikutsujen instrumentointia. Mittaa kesto ympäröimällä todellinen pyyntö spanilla; tarkastele tuloksia `dependencies`/`traces` Application Insightsissa. Älä lähetä kehotteita, vastauksia, avaimia tai raakoja poikkeusviestejä, jotka sisältävät arkaluonteisia tietoja.

### Kuntotarkistukset

Toteuta tekoälypalvelun kunnon valvonta:

Asenna `fastapi`, `uvicorn`, `httpx`ja `azure-identity`. Määritä päätepiste/yllä olevissa käyttöönoton muuttujissa ja anna kutsujalle käyttöoikeus `Cognitive Services OpenAI User`. Tämä **valmiustarkistus** käyttää Azure OpenAI v1 -tietotasoa Entra ID:n kanssa; se tekee laskutettavan mallikutsun. Suorita komento `uvicorn health:app` kun olet tallentanut tiedoston nimellä `health.py`. Käytä erillistä kevyttä elossaolotarkistusta, rajoita kutsutiheyttä/ja välimuistita valmiustarkistuksen tulokset. Älä julkaise tätä reittiä ilman käyttöoikeuksien hallintaa.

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

Odotettu tulos: `GET /health/ai-models` palauttaa `200 {"status":"healthy"}` kun määritetty chat-käyttöönotto on käytettävissä, tai `503` ilmaisematta taustapalvelun tietoja. Käyttöönottojen luettelointi on hallintatason toiminto, eikä se sovellu tietotason kuntotarkistukseksi.

## Seuraavat vaiheet

1. **Tutustu oppaaseen [Microsoft Foundry -integrointiopas](microsoft-foundry-integration.md)** palveluiden integrointimalleista
2. **Suorita [tekoälytyöpaja](ai-workshop-lab.md)** saadaksesi käytännön kokemusta
3. **Toteuta [tuotantokäytön tekoälykäytännöt](../chapter-08-production/production-ai-practices.md)** yrityskäyttöönottoja varten
4. **Tutustu oppaaseen [tekoälyn vianmääritysopas](../chapter-07-troubleshooting/ai-troubleshooting.md)** yleisten ongelmien varalta

## Resurssit

- [Microsoft Foundry -mallien saatavuus](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Azure Developer CLI -dokumentaatio](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Container Appsin skaalaus](https://learn.microsoft.com/azure/container-apps/scale-app)
- [Tekoälymallien kustannusten optimointi](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**Luvun navigointi:**
- **📚 Kurssin etusivu**: [AZD For Beginners](../../README.md)
- **📖 Nykyinen luku**: Luku 2 – Tekoäly ensin -kehitys
- **⬅️ Edellinen**: [Tekoälyagentit](agents.md)
- **➡️ Seuraava**: [Tekoälytyöpaja](ai-workshop-lab.md)
- **🚀 Seuraava luku**: [Luku 3: Määritys](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->