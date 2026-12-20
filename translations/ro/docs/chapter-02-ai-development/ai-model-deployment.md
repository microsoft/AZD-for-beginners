# Implementarea modelelor AI cu Azure Developer CLI

**Navigarea capitolelor:**
- **📚 Pagina principală a cursului**: [AZD pentru începători](../../README.md)
- **📖 Capitolul curent**: Capitolul 2 - Dezvoltare bazată pe AI
- **⬅️ Anterior**: [Agenți AI](agents.md)
- **➡️ Următorul**: [Laborator practic AI](ai-workshop-lab.md)
- **🚀 Capitolul următor**: [Capitolul 3: Configurare](../chapter-03-configuration/configuration.md)

Acest ghid oferă instrucțiuni complete pentru implementarea modelelor AI folosind șabloane AZD și acoperă totul, de la selectarea modelului până la modelele de implementare în producție.

> **Revizuirea versiunii (2026-11-04):** Modificările CLI aferente au fost verificate în raport cu `azd` `1.37.2`; disponibilitatea modelelor, versiunile și cotele depind în continuare de regiune și de abonament. `azd deploy --timeout <seconds>` controlează fereastra de implementare a serviciului, nu garantează activarea agentului. Consultați [notele versiunii curente și îndrumările privind migrarea AI](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

> **Actualizarea modelelor (2026-12-10):** Exemplele de mai jos folosesc modele GA verificate în catalog,
> nu versiunile GPT-4.1 etichetate acum ca `Legacy`. Verificați ciclul de viață **și** SKU-ul/cota înainte de
> fiecare implementare; excludeți versiunile vechi, depreciate și retrase. Pentru un proiect fără parolă și clientul v1 actual, folosiți
> exemplul de chat local
> [exemplul de chat local](../../examples/azure-openai-chat/README.md).

## Cuprins

- [Strategia de selectare a modelelor](#model-selection-strategy)
- [Configurarea AZD pentru modele AI](#azd-configuration-for-ai-models)
- [Modele de implementare](#deployment-patterns)
- [Gestionarea modelelor](#model-management)
- [Considerații pentru producție](#production-considerations)
- [Monitorizare și observabilitate](#monitoring-and-observability)

## Strategia de selectare a modelelor

### Modele Azure OpenAI în Microsoft Foundry

Alegeți modelul potrivit pentru cazul dumneavoastră de utilizare:

Declarați implementările modelelor în Bicep (mai jos), nu în setări `services.*.config.AZURE_OPENAI_MODELS` arbitrare. AZD nu interpretează o astfel de setare ca pe o listă de resurse de modele. Calea `project` unui serviciu indică sursa aplicației, nu directorul `infra/` .

Exemplele folosesc `gpt-5.4-mini` versiunea **`2026-03-17`**, `gpt-6.1-sol` versiunea
**`2026-09-29`**, și versiunea pentru încorporări **`1`**. Acestea erau listate ca
`GenerallyAvailable` în East US 2 la momentul revizuirii. Confirmați versiunea exactă a fiecărui model
și SKU-ul de implementare în regiunea/și contul dumneavoastră înainte de alocarea resurselor.

### Planificarea capacității modelelor

| Tipul modelului | Caz de utilizare | Cererea ilustrativă de tokenuri | Considerații privind costurile |
|------------|----------|---------------------|-------------------|
| gpt-5.4-mini | Chat, întrebări și răspunsuri | 10.000-50.000 TPM | Evaluați costul și calitatea pentru volumul dumneavoastră de lucru |
| gpt-6.1-sol | Sarcini complexe | 20.000-100.000 TPM | Evaluați câștigurile de calitate în raport cu costul tokenurilor |
| text-embedding-3-large | Căutare, RAG | 30.000-120.000 TPM | Luați în calcul atât traficul de ingestie, cât și pe cel de interogare |
| Whisper | Vorbire în text | Planificați în funcție de durata audio și de limitele solicitărilor | Nu aplicați o formulă de calcul a capacității TPM pentru modele textuale |

TPM înseamnă tokenuri pe minut. ARM `sku.capacity` folosește **unități specifice SKU-ului/modelului**,
nu TPM brut. Nu presupuneți că o unitate înseamnă întotdeauna 1.000 TPM pentru un model modern de raționament
. Verificați atât TPM per unitate, cât și RPM per unitate în documentația privind
[cotele](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic).
Aceste intervale ilustrează cererea, nu sunt recomandări de dimensionare.

## Configurarea AZD pentru modele AI

### Configurarea șablonului Bicep

Creați implementările modelelor prin șabloane Bicep:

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

Acesta este un exemplu de infrastructură cu domeniul de aplicare la nivel de grup de resurse, pentru **dezvoltare**, nu un șablon complet de aplicație AZD. Contul permite accesul la rețeaua publică și necesită autentificare RBAC cu Entra ID/pentru (`Cognitive Services OpenAI User` apelanti). Producția necesită punctul final privat, DNS-ul și conectivitatea aplicației descrise în Capitolul 8. AZD necesită, de asemenea, maparea parametrilor șablonului principal/și resurse pentru gazda aplicației; folosiți un exemplu funcțional pentru o implementare completă.

### Variabile de mediu

Configurați mediul aplicației:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-5.4-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

Acestea sunt nume definite de aplicație; integrați-le în configurația gazdei. Punctul final Azure OpenAI v1 folosit de verificarea de stare de mai jos nu necesită parametrul de interogare `api-version` cu dată; clienții `AzureOpenAI` mai vechi îl necesită, așadar urmați generația API folosită de aplicația dumneavoastră.

## Modele de implementare

### Modelul 1: Implementare într-o singură regiune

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

Potrivit pentru:
- Dezvoltare și testare
- Aplicații destinate unei singure piețe
- Optimizarea costurilor

### Modelul 2: Implementare în mai multe regiuni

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

Proprietățile omise ale contului/SKU trebuie furnizat; fragmentul nu poate fi implementat așa cum este scris. Implementați modelele în fiecare cont și implementați separat rutarea/mecanismele de failover și controalele privind rezidența datelor.

Potrivit pentru:
- Aplicații globale
- Cerințe de disponibilitate ridicată
- Distribuirea încărcării

### Modelul 3: Implementare hibridă

Combinați modelele Microsoft Foundry cu alte servicii AI:

Fragmentele următoare presupun că numele și valorile `location` sunt furnizate de șablonul care le conține.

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

## Gestionarea modelelor

### Controlul versiunilor

Urmăriți versiunile modelelor în configurația aplicației sau în IaC. Acest JSON este un exemplu **definit de aplicație**, nu o schemă de model AZD încorporată; o alternativă de rezervă trebuie implementată și implementată explicit:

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

### Actualizările modelelor

Folosiți un hook AZD pentru o verificare de disponibilitate doar în citire, apoi actualizați IaC și alocați resursele:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-5.4-mini' && lifecycleStatus=='GenerallyAvailable']"

```

Rulați `azd up` **în afara** hook-ului pentru a aplica modificările la infrastructura modelului și a implementa codul. Nu apelați niciodată `azd deploy` dintr-un `predeploy` hook: acesta declanșează recursiv același hook. `azd deploy --timeout 1800` extinde timpul de expirare al unei implementări de aplicație; nu actualizează resursele Bicep.

### Testare/A/B

Resursa ilustrativă de mai jos selectează un nume de implementare și capacitatea; creează **o singură** implementare, nu un test A/B. Pentru un experiment real, alocați resurse pentru două implementări distincte, direcționați către fiecare o fracțiune controlată a solicitărilor și comparați calitatea, latența și costul. Presupune `openAi` din exemplul contului:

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

## Considerații pentru producție

### Planificarea capacității

Calculați capacitatea necesară în funcție de tiparele de utilizare:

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

Rezultatul estimat: `Required capacity: 9100 TPM`. Împărțiți la TPM per unitate documentat pentru/SKU-ul
modelului selectat, rotunjiți în sus și verificați RPM-ul și estimarea limitelor de solicitare ale serviciului,
inclusiv bugetul de ieșire solicitat. Această estimare nu garantează absența limitărilor de trafic.

### Configurarea scalării automate

Configurați scalarea automată pentru Container Apps:

**Resursă parțială:** îmbinați setările `template.scale` într-o aplicație Container completă, cu locație, mediu gestionat, imagine de container, resurse și intrare. Scalarea replicilor nu mărește cota modelului.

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

### Optimizarea costurilor

Implementați controale de cost:

**Resursă bugetară ilustrativă:** definiți `budgetStartDate` ca prima zi a lunii curente în UTC (de exemplu `2026-11-01T00:00:00Z` pentru această revizuire), și înlocuiți adresa de contact. Data de început trebuie să respecte restricțiile de dată curente ale serviciului. Bugetele trimit alerte pe baza unor date de facturare întârziate; nu opresc cheltuielile.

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

## Monitorizare și observabilitate

### Integrarea Application Insights

Configurați monitorizarea pentru sarcinile de lucru AI:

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

Fragmentul de resursă presupune `applicationInsightsName`, `location`și o `logAnalyticsWorkspace`existentă. Acesta asigură monitorizarea, dar nu instrumentează aplicația și nu creează valori metrice personalizate.

### Valori metrice personalizate

Urmăriți valori metrice specifice AI:

Folosiți distribuția acceptată [Azure Monitor OpenTelemetry](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python), nu SDK-ul `applicationinsights` Python vechi. Instalați `azure-monitor-opentelemetry`, configurați `APPLICATIONINSIGHTS_CONNECTION_STRING`și inițializați o singură dată la pornire:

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

Acesta ilustrează emiterea atributelor, nu instrumentarea efectivă a apelurilor modelului. Încapsulați solicitarea reală într-un span pentru a-i măsura durata; examinați `dependencies`/`traces` în Application Insights. Nu trimiteți prompturi, răspunsuri, chei sau mesaje brute de excepție care conțin date sensibile.

### Verificări de stare

Implementați monitorizarea stării serviciilor AI:

Instalați `fastapi`, `uvicorn`, `httpx`și `azure-identity`. Setați punctul final/la variabilele de implementare de mai sus și acordați apelantului `Cognitive Services OpenAI User`. Această **verificare de disponibilitate** folosește planul de date Azure OpenAI v1 cu Entra ID; efectuează un apel de model facturabil. Rulați cu `uvicorn health:app` după salvarea ca `health.py`. Folosiți o verificare de disponibilitate separată și ușoară, limitați frecvența solicitărilor,/memorați în cache rezultatele verificării disponibilității și nu expuneți această rută public fără controale de acces.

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

Rezultatul estimat: `GET /health/ai-models` returnează `200 {"status":"healthy"}` când implementarea de chat configurată poate fi folosită sau `503` fără a divulga detalii despre serviciile din amonte. Listarea implementărilor este o operațiune a planului de gestionare și nu reprezintă o verificare validă a stării planului de date.

## Pașii următori

1. **Consultați [Ghidul de integrare Microsoft Foundry](microsoft-foundry-integration.md)** pentru modele de integrare a serviciilor
2. **Parcurgeți [Laboratorul practic AI](ai-workshop-lab.md)** pentru experiență practică
3. **Implementați [Practicile AI pentru producție](../chapter-08-production/production-ai-practices.md)** pentru implementări la nivel de întreprindere
4. **Explorați [Ghidul de depanare AI](../chapter-07-troubleshooting/ai-troubleshooting.md)** pentru probleme frecvente

## Resurse

- [Disponibilitatea modelelor Microsoft Foundry](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Documentația Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Scalarea Container Apps](https://learn.microsoft.com/azure/container-apps/scale-app)
- [Optimizarea costurilor modelelor AI](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**Navigarea capitolelor:**
- **📚 Pagina principală a cursului**: [AZD pentru începători](../../README.md)
- **📖 Capitolul curent**: Capitolul 2 - Dezvoltare bazată pe AI
- **⬅️ Anterior**: [Agenți AI](agents.md)
- **➡️ Următorul**: [Laborator practic AI](ai-workshop-lab.md)
- **🚀 Capitolul următor**: [Capitolul 3: Configurare](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->