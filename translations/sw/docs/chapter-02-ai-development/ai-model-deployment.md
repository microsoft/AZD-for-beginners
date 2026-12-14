# Usambazaji wa Miundo ya AI kwa kutumia Azure Developer CLI

**Urambazaji wa Sura:**
- **📚 Ukurasa Mkuu wa Kozi**: [AZD kwa Wanaoanza](../../README.md)
- **📖 Sura ya Sasa**: Sura ya 2 - Ukuzaji Unaotanguliza AI
- **⬅️ Iliyotangulia**: [Wakala wa AI](agents.md)
- **➡️ Inayofuata**: [Maabara ya Warsha ya AI](ai-workshop-lab.md)
- **🚀 Sura Inayofuata**: [Sura ya 3: Usanidi](../chapter-03-configuration/configuration.md)

Mwongozo huu unatoa maelekezo ya kina ya kusambaza miundo ya AI kwa kutumia violezo vya AZD, ukijumuisha kila kitu kuanzia kuchagua modeli hadi mifumo ya usambazaji wa uzalishaji.

> **Mapitio ya toleo (2026-11-04):** Mabadiliko yanayohusiana ya CLI yalipitiwa kwa kulinganisha na `azd` `1.37.2`; upatikanaji wa modeli, matoleo na mgao hutegemea eneo na usajili. `azd deploy --timeout <seconds>` hudhibiti kipindi cha usambazaji wa huduma, si hakikisho la kuwezesha wakala. Tazama [maelezo ya sasa ya toleo na mwongozo wa uhamishaji wa AI](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

> **Usasishaji wa modeli (2026-12-10):** Mifano iliyo hapa chini hutumia modeli za GA zilizothibitishwa kwenye katalogi,
> si matoleo ya GPT-4.1 ambayo sasa yamewekewa lebo ya `Legacy`. Angalia mzunguko wa maisha **na** SKU/mgao kabla ya
> kila usambazaji; usijumuishe matoleo ya zamani, yaliyoacha kutumika au yaliyostaafishwa. Kwa mradi kamili usiotumia nenosiri na mteja wa sasa wa v1, tumia
> sampuli ya mazungumzo ya ndani
> [sampuli ya mazungumzo ya ndani](../../examples/azure-openai-chat/README.md).

## Yaliyomo

- [Mkakati wa Kuchagua Modeli](#model-selection-strategy)
- [Usanidi wa AZD kwa Miundo ya AI](#azd-configuration-for-ai-models)
- [Miundo ya Usambazaji](#deployment-patterns)
- [Usimamizi wa Modeli](#model-management)
- [Mambo ya Kuzingatia kwa Uzalishaji](#production-considerations)
- [Ufuatiliaji na Uangalizi](#monitoring-and-observability)

## Mkakati wa Kuchagua Modeli

### Miundo ya Azure OpenAI katika Microsoft Foundry

Chagua modeli inayofaa kwa matumizi yako:

Tangaza usambazaji wa modeli katika Bicep (hapa chini), si katika `services.*.config.AZURE_OPENAI_MODELS` mipangilio isiyo maalum. AZD haitafsiri mpangilio huo kama orodha ya rasilimali za modeli. Ya `project` huduma huelekeza kwenye msimbo chanzo wa programu, si kwenye `infra/` saraka yake.

Mifano hutumia `gpt-5.4-mini` version **`2026-03-17`**, `gpt-6.1-sol` version
**`2026-09-29`**, na toleo la embedding **`1`**. Ziliorodheshwa kama
`GenerallyAvailable` katika East US 2 wakati wa mapitio. Thibitisha kila toleo halisi la modeli
na SKU ya usambazaji katika eneo lako/na akaunti kabla ya kutoa rasilimali.

### Upangaji wa Uwezo wa Modeli

| Aina ya Modeli | Matumizi | Mahitaji ya Tokeni ya Mfano | Mazingatio ya Gharama |
|------------|----------|---------------------|-------------------|
| gpt-5.4-mini | Mazungumzo, Maswali na Majibu | TPM 10,000-50,000 | Pima gharama na ubora kwa mzigo wako wa kazi |
| gpt-6.1-sol | Kazi changamano | TPM 20,000-100,000 | Tathmini ongezeko la ubora dhidi ya gharama ya tokeni |
| text-embedding-3-large | Utafutaji, RAG | TPM 30,000-120,000 | Zingatia ulaji wa data pamoja na msongamano wa hoja |
| Whisper | Hotuba hadi maandishi | Panga kwa kutumia muda wa sauti na vikomo vya maombi | Usitumie fomula ya uwezo wa TPM ya modeli ya maandishi |

TPM humaanisha tokeni kwa dakika. ARM `sku.capacity` hutumia **modeli/vizio maalum vya SKU**,
si TPM ghafi. Usidhani kuwa kizio kimoja kila mara humaanisha TPM 1,000 kwa modeli ya kisasa ya
kuwaza. Thibitisha TPM kwa kila kizio na RPM kwa kila kizio kwa kutumia
[hati za mgao](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic).
Viwango hivi ni mifano ya mahitaji, si mapendekezo ya ukubwa.

## Usanidi wa AZD kwa Miundo ya AI

### Usanidi wa Kiolezo cha Bicep

Unda usambazaji wa modeli kupitia violezo vya Bicep:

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

Huu ni mfano wa miundombinu unaohusu **kikundi cha rasilimali cha ukuzaji**, si kiolezo kamili cha programu ya AZD. Akaunti inaruhusu ufikiaji wa mtandao wa umma na inahitaji uthibitishaji wa Entra ID/wa RBAC (`Cognitive Services OpenAI User` kwa wapigaji). Mazingira ya uzalishaji yanahitaji endpoint ya faragha, DNS na muunganisho wa programu ulioelezwa katika Sura ya 8. AZD pia inahitaji ulinganishaji wa vigezo vya kiolezo kikuu/na rasilimali za mwenyeji wa programu; tumia sampuli inayofanya kazi kwa usambazaji kamili.

### Vigeu vya Mazingira

Sanidi mazingira ya programu yako:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-5.4-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

Haya ni majina yaliyobainishwa na programu; yaunganishe na usanidi wa mwenyeji wako. Endpoint ya Azure OpenAI v1 inayotumiwa na ukaguzi wa afya ulio hapa chini haihitaji kigezo cha hoja `api-version` cha tarehe; wateja wa zamani `AzureOpenAI` wanahitaji, kwa hiyo fuata kizazi cha API kinachotumiwa na programu yako.

## Miundo ya Usambazaji

### Muundo wa 1: Usambazaji wa Eneo Moja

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

Unafaa zaidi kwa:
- Ukuzaji na majaribio
- Programu za soko moja
- Uboreshaji wa gharama

### Muundo wa 2: Usambazaji wa Maeneo Mengi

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

Sifa za akaunti zilizoachwa/SKU lazima itolewe; kipande hiki hakiwezi kusambazwa kama kilivyoandikwa. Sambaza modeli katika kila akaunti na utekeleze uelekezaji/na vidhibiti vya kuhamia kwenye njia mbadala na makazi ya data kando.

Unafaa zaidi kwa:
- Programu za kimataifa
- Mahitaji ya upatikanaji wa juu
- Usambazaji wa mzigo

### Muundo wa 3: Mseto

Changanya Miundo ya Microsoft Foundry na huduma nyingine za AI:

Vipande vifuatavyo vinadhania kuwa majina na `location` vimetolewa na kiolezo kinachovijumuisha.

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

## Usimamizi wa Modeli

### Udhibiti wa Matoleo

Fuatilia matoleo ya modeli katika usanidi wa programu yako au IaC. JSON hii ni mfano **uliobainishwa na programu**, si skima ya modeli ya AZD iliyojengewa ndani; utaratibu wa kutumia modeli mbadala lazima utekelezwe na kusambazwa waziwazi:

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

### Masasisho ya Modeli

Tumia hook ya AZD kwa ukaguzi wa upatikanaji wa kusoma pekee, kisha sasisha IaC na utoe rasilimali:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-5.4-mini' && lifecycleStatus=='GenerallyAvailable']"

```

Tekeleza `azd up` **nje ya** hook ili kutumia miundombinu ya modeli iliyobadilishwa na kusambaza msimbo. Usipige kamwe `azd deploy` kutoka ndani ya `predeploy` hook: itawasha hook hiyo hiyo tena kwa kujirudia. `azd deploy --timeout 1800` huongeza muda wa kuisha kwa usambazaji wa programu; haisasishi rasilimali za Bicep.

### A/B ya majaribio

Rasilimali ya mfano iliyo hapa chini huchagua jina la usambazaji na uwezo; inaunda **usambazaji** mmoja, si jaribio la A/B. Kwa jaribio halisi, toa rasilimali mbili tofauti za usambazaji, elekeza sehemu iliyodhibitiwa ya maombi kwa kila moja, na ulinganishe ubora, ucheleweshaji na gharama. Inadhania kuwa `openAi` imetoka kwenye mfano wa akaunti:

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

## Mambo ya Kuzingatia kwa Uzalishaji

### Upangaji wa Uwezo

Kokotoa uwezo unaohitajika kulingana na mifumo ya matumizi:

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

Matokeo yanayotarajiwa: `Required capacity: 9100 TPM`. Gawanya kwa/SKU ya
modeli iliyochaguliwa, kisha zungusha kwenda juu na uthibitishe RPM pamoja na makadirio ya kikomo cha kasi cha huduma,
ikiwemo bajeti ya matokeo iliyoombwa. Makadirio haya hayahakikishi kutokuwepo kwa udhibiti wa kasi.

### Usanidi wa Upanuzi Otomatiki

Sanidi upanuzi otomatiki kwa Container Apps:

**Rasilimali isiyokamilika:** unganisha `template.scale` mipangilio hiyo kwenye Container App kamili yenye eneo, mazingira yanayosimamiwa, picha ya kontena, rasilimali na ingress. Kuongeza nakala hakuzidishi mgao wa modeli.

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

### Uboreshaji wa Gharama

Tekeleza vidhibiti vya gharama:

**Rasilimali ya bajeti ya mfano:** fafanua `budgetStartDate` kama siku ya kwanza ya mwezi wa sasa katika UTC (kwa mfano `2026-11-01T00:00:00Z` kwa ajili ya mapitio haya), na ubadilishe anwani ya mawasiliano. Tarehe ya kuanza lazima itimize masharti ya sasa ya huduma. Bajeti hutuma arifa kuhusu data ya malipo inayochelewa; hazizuii matumizi.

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

## Ufuatiliaji na Uangalizi

### Muunganisho wa Application Insights

Sanidi ufuatiliaji wa mizigo ya kazi ya AI:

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

Kipande cha rasilimali kinadhania `applicationInsightsName`, `location`, na kwamba kuna `logAnalyticsWorkspace`iliyopo. Kinatoa rasilimali za ufuatiliaji, lakini hakiweki vifaa vya ufuatiliaji kwenye programu wala kuunda vipimo maalum.

### Vipimo Maalum

Fuatilia vipimo mahususi vya AI:

Tumia [usambazaji wa Azure Monitor OpenTelemetry unaotumika](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python), si `applicationinsights` SDK ya Python ya zamani. Sakinisha `azure-monitor-opentelemetry`, sanidi `APPLICATIONINSIGHTS_CONNECTION_STRING`, na uanzishe mara moja wakati wa kuanza:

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

Huu ni mfano wa utoaji wa sifa, si uwekaji wa vifaa vya kufuatilia miito halisi ya modeli. Funga ombi halisi ndani ya span ili kupima muda wake; kagua `dependencies`/`traces` katika Application Insights. Usitume vidokezo, majibu, funguo au ujumbe ghafi wa makosa ulio na data nyeti.

### Ukaguzi wa Afya

Tekeleza ufuatiliaji wa afya ya huduma za AI:

Sakinisha `fastapi`, `uvicorn`, `httpx`, na `azure-identity`. Weka endpoint/kwenye vigeu vya usambazaji vilivyo hapo juu na umpe mpigaji `Cognitive Services OpenAI User`. Hii **probe ya utayari** hutumia data plane ya Azure OpenAI v1 pamoja na Entra ID; hufanya mwito wa modeli unaotozwa. Tekeleza kwa kutumia `uvicorn health:app` baada ya kuhifadhi kama `health.py`. Tumia ukaguzi mwepesi tofauti wa uhai, weka kikomo cha kasi/na uhifadhi matokeo ya utayari kwenye akiba, wala usifichue njia hii hadharani bila vidhibiti vya ufikiaji.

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

Matokeo yanayotarajiwa: `GET /health/ai-models` hurejesha `200 {"status":"healthy"}` wakati usambazaji wa mazungumzo uliosanidiwa unaweza kutumika, au `503` bila kufichua maelezo ya mfumo wa juu. Kuorodhesha usambazaji ni operesheni ya usimamizi wa ndege na si uchunguzi halali wa afya wa ndege ya data.

## Hatua Zinazofuata

1. **Pitia [Mwongozo wa Muunganisho wa Microsoft Foundry](microsoft-foundry-integration.md)** kwa mifumo ya muunganisho wa huduma
2. **Kamilisha [Maabara ya Warsha ya AI](ai-workshop-lab.md)** ili kupata uzoefu wa vitendo
3. **Tekeleza [Mbinu Bora za AI ya Uzalishaji](../chapter-08-production/production-ai-practices.md)** kwa usambazaji wa biashara
4. **Chunguza [Mwongozo wa Utatuzi wa Matatizo ya AI](../chapter-07-troubleshooting/ai-troubleshooting.md)** kwa matatizo ya kawaida

## Nyenzo

- [Upatikanaji wa Modeli za Microsoft Foundry](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Hati za Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Upanuzi wa Container Apps](https://learn.microsoft.com/azure/container-apps/scale-app)
- [Uboreshaji wa Gharama za Modeli za AI](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**Urambazaji wa Sura:**
- **📚 Ukurasa Mkuu wa Kozi**: [AZD kwa Wanaoanza](../../README.md)
- **📖 Sura ya Sasa**: Sura ya 2 - Ukuzaji Unaotanguliza AI
- **⬅️ Iliyotangulia**: [Wakala wa AI](agents.md)
- **➡️ Inayofuata**: [Maabara ya Warsha ya AI](ai-workshop-lab.md)
- **🚀 Sura Inayofuata**: [Sura ya 3: Usanidi](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->