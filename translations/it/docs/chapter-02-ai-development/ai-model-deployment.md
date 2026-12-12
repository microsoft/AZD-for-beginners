# Distribuzione di modelli IA con Azure Developer CLI

**Navigazione del capitolo:**
- **📚 Pagina iniziale del corso**: [AZD per principianti](../../README.md)
- **📖 Capitolo corrente**: Capitolo 2 - Sviluppo basato sull'IA
- **⬅️ Precedente**: [Agenti IA](agents.md)
- **➡️ Successivo**: [Laboratorio pratico sull'IA](ai-workshop-lab.md)
- **🚀 Capitolo successivo**: [Capitolo 3: Configurazione](../chapter-03-configuration/configuration.md)

Questa guida fornisce istruzioni complete per distribuire modelli IA usando i modelli AZD e illustra tutto, dalla selezione del modello ai modelli di distribuzione in produzione.

> **Revisione della release (2026-11-04):** Le modifiche CLI correlate sono state verificate rispetto a `azd` `1.37.2`; disponibilità dei modelli, versioni e quote dipendono ancora dall'area e dalla sottoscrizione. `azd deploy --timeout <seconds>` controlla la finestra di distribuzione del servizio, non garantisce l'attivazione dell'agente. Consulta [le note sulla release corrente e le indicazioni per la migrazione IA](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

> **Aggiornamento dei modelli (2026-12-10):** Gli esempi seguenti usano modelli GA verificati nel catalogo,
> non le versioni GPT-4.1 ora contrassegnate come `Legacy`. Verifica il ciclo di vita **e la** SKU/quota prima di
> ogni distribuzione; escludi le versioni legacy, deprecate e ritirate. Per un progetto senza password completo e un client v1 aggiornato, usa l'esempio
> del progetto senza password e del client v1 aggiornato, usa l'esempio di chat
> [locale](../../examples/azure-openai-chat/README.md).

## Indice

- [Strategia di selezione dei modelli](#model-selection-strategy)
- [Configurazione AZD per i modelli IA](#azd-configuration-for-ai-models)
- [Modelli di distribuzione](#deployment-patterns)
- [Gestione dei modelli](#model-management)
- [Considerazioni per la produzione](#production-considerations)
- [Monitoraggio e osservabilità](#monitoring-and-observability)

## Strategia di selezione dei modelli

### Modelli Azure OpenAI in Microsoft Foundry

Scegli il modello giusto per il tuo caso d'uso:

Dichiara le distribuzioni dei modelli in Bicep (qui sotto), non in `services.*.config.AZURE_OPENAI_MODELS` impostazioni arbitrarie. AZD non interpreta un'impostazione di questo tipo come un elenco di risorse modello. Il `project` di un servizio punta al codice sorgente dell'applicazione, non alla sua `infra/` directory.

Gli esempi usano `gpt-5.4-mini` la versione **`2026-03-17`**, `gpt-6.1-sol` la versione
**`2026-09-29`**, e la versione di embedding **`1`**. Erano elencati come
`GenerallyAvailable` nell'area East US 2 al momento della revisione. Verifica ogni versione esatta del modello
e la SKU di distribuzione nella tua area/e nel tuo account prima del provisioning.

### Pianificazione della capacità dei modelli

| Tipo di modello | Caso d'uso | Domanda di token indicativa | Considerazioni sui costi |
|------------|----------|---------------------|-------------------|
| gpt-5.4-mini | Chat, domande e risposte | 10.000-50.000 TPM | Confronta costi e qualità per il tuo carico di lavoro |
| gpt-6.1-sol | Attività complesse | 20.000-100.000 TPM | Valuta i miglioramenti della qualità rispetto al costo dei token |
| text-embedding-3-large | Ricerca, RAG | 30.000-120.000 TPM | Considera sia il traffico di acquisizione che quello delle query |
| Whisper | Conversione del parlato in testo | Pianifica in base alla durata dell'audio e ai limiti delle richieste | Non applicare una formula di capacità TPM per i modelli di testo |

TPM significa token al minuto. ARM `sku.capacity` usa **unità specifiche per modello/e per SKU**,
non TPM grezzi. Non presumere che un'unità equivalga sempre a 1.000 TPM per un moderno modello di
ragionamento. Verifica il TPM per unità e l'RPM per unità nella
[documentazione delle quote](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic).
Questi intervalli rappresentano una domanda indicativa, non raccomandazioni di dimensionamento.

## Configurazione AZD per i modelli IA

### Configurazione del modello Bicep

Crea distribuzioni di modelli tramite i modelli Bicep:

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

Questo è un esempio di infrastruttura con ambito di gruppo di risorse **per lo sviluppo**, non un modello completo di applicazione AZD. L'account consente l'accesso alla rete pubblica e richiede l'autenticazione RBAC/con Microsoft Entra ID (`Cognitive Services OpenAI User` per i chiamanti). Per la produzione sono necessari l'endpoint privato, il DNS e la connettività dell'applicazione descritti nel capitolo 8. AZD richiede inoltre un modello principale/con la mappatura dei parametri e le risorse dell'host dell'applicazione; usa un esempio funzionante per una distribuzione completa.

### Variabili di ambiente

Configura l'ambiente dell'applicazione:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-5.4-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

Questi nomi sono definiti dall'applicazione; collegali alla configurazione dell'host. L'endpoint v1 di Azure OpenAI usato dal controllo di integrità qui sotto non richiede il parametro di query `api-version` ; i client meno recenti `AzureOpenAI` lo richiedono, quindi segui la generazione API usata dall'applicazione.

## Modelli di distribuzione

### Modello 1: distribuzione in un'unica area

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

Ideale per:
- Sviluppo e test
- Applicazioni per un singolo mercato
- Ottimizzazione dei costi

### Modello 2: distribuzione in più aree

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

Le proprietà dell'account omesse/richiedono che venga specificata la SKU; questo frammento non è distribuibile così com'è. Distribuisci i modelli in ciascun account e implementa separatamente il routing/il failover e i controlli di residenza dei dati.

Ideale per:
- Applicazioni globali
- Requisiti di alta disponibilità
- Distribuzione del carico

### Modello 3: distribuzione ibrida

Combina i modelli Microsoft Foundry con altri servizi IA:

I frammenti seguenti presuppongono che i nomi e `location` siano forniti dal modello contenitore.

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

## Gestione dei modelli

### Controllo delle versioni

Tieni traccia delle versioni dei modelli nella configurazione dell'applicazione o nell'IaC. Questo JSON è un **esempio definito dall'applicazione**, non uno schema di modelli AZD integrato; il fallback deve essere implementato e distribuito esplicitamente:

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

### Aggiornamenti dei modelli

Usa un hook AZD per un controllo di disponibilità in sola lettura, quindi aggiorna l'IaC ed esegui il provisioning:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-5.4-mini' && lifecycleStatus=='GenerallyAvailable']"

```

Esegui `azd up` **al di fuori** dell'hook per applicare le modifiche all'infrastruttura del modello e distribuire il codice. Non chiamare mai `azd deploy` da un `predeploy` hook: attiva ricorsivamente lo stesso hook. `azd deploy --timeout 1800` estende il timeout di una distribuzione dell'applicazione; non aggiorna le risorse Bicep.

### Un/test A/B

La risorsa indicativa seguente seleziona un nome di distribuzione e una capacità; crea **una** distribuzione, non un test A/B. Per un esperimento reale, effettua il provisioning di due risorse di distribuzione distinte, indirizza una frazione controllata delle richieste a ciascuna e confronta qualità, latenza e costi. Presuppone `openAi` dall'esempio dell'account:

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

## Considerazioni per la produzione

### Pianificazione della capacità

Calcola la capacità necessaria in base ai modelli di utilizzo:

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

Output previsto: `Required capacity: 9100 TPM`. Dividi per/la SKU del modello selezionato
TPM per unità documentato, arrotonda per eccesso e verifica RPM e stime del limite di frequenza del servizio,
includendo il budget di output richiesto. Questa stima non garantisce l'assenza di limitazioni di frequenza.

### Configurazione della scalabilità automatica

Configura la scalabilità automatica per Container Apps:

**Risorsa parziale:** unisci le `template.scale` impostazioni in un Container App completo con posizione, ambiente gestito, immagine del contenitore, risorse e ingresso. La scalabilità delle repliche non aumenta la quota del modello.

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

### Ottimizzazione dei costi

Implementa controlli dei costi:

**Risorsa di budget indicativa:** definisci `budgetStartDate` come il primo giorno del mese corrente in UTC (ad esempio `2026-11-01T00:00:00Z` per questa revisione), e sostituisci l'indirizzo di contatto. La data di inizio deve rispettare i vincoli di data correnti del servizio. I budget inviano avvisi basati su dati di fatturazione ritardati; non interrompono la spesa.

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

## Monitoraggio e osservabilità

### Integrazione con Application Insights

Configura il monitoraggio per i carichi di lavoro IA:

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

Il frammento di risorsa presuppone `applicationInsightsName`, `location`e un `logAnalyticsWorkspace`esistente. Esegue il provisioning del monitoraggio, ma non strumenta l'app né crea metriche personalizzate.

### Metriche personalizzate

Tieni traccia delle metriche specifiche per l'IA:

Usa la distribuzione [Azure Monitor OpenTelemetry supportata](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python), non il `applicationinsights` Python SDK legacy. Installa `azure-monitor-opentelemetry`, configura `APPLICATIONINSIGHTS_CONNECTION_STRING`e inizializza una sola volta all'avvio:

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

Questo mostra l'emissione di attributi, non la strumentazione effettiva delle chiamate al modello. Racchiudi la richiesta reale in uno span per misurarne la durata; esamina `dependencies`/`traces` in Application Insights. Non inviare prompt, risposte, chiavi o messaggi di eccezione non elaborati contenenti dati sensibili.

### Controlli di integrità

Implementa il monitoraggio dell'integrità dei servizi IA:

Installa `fastapi`, `uvicorn`, `httpx`e `azure-identity`. Imposta l'endpoint/nelle variabili di distribuzione precedenti e concedi al chiamante `Cognitive Services OpenAI User`. Questa **sonda di disponibilità** usa il piano dati v1 di Azure OpenAI con Microsoft Entra ID; effettua una chiamata al modello fatturabile. Esegui con `uvicorn health:app` dopo aver salvato come `health.py`. Usa un controllo di operatività leggero separato, limita la frequenza,/memorizza nella cache i risultati di disponibilità e non esporre questa route pubblicamente senza controlli di accesso.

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

Previsto: `GET /health/ai-models` restituisce `200 {"status":"healthy"}` quando la distribuzione di chat configurata è utilizzabile, oppure `503` senza divulgare dettagli del servizio upstream. L'elenco delle distribuzioni è un'operazione del piano di gestione e non è un controllo di integrità valido per il piano dati.

## Passaggi successivi

1. **Consulta la [Guida all'integrazione di Microsoft Foundry](microsoft-foundry-integration.md)** per i modelli di integrazione dei servizi
2. **Completa il [Laboratorio pratico sull'IA](ai-workshop-lab.md)** per fare esperienza pratica
3. **Implementa le [pratiche IA per la produzione](../chapter-08-production/production-ai-practices.md)** per le distribuzioni aziendali
4. **Consulta la [Guida alla risoluzione dei problemi IA](../chapter-07-troubleshooting/ai-troubleshooting.md)** per i problemi comuni

## Risorse

- [Disponibilità dei modelli Microsoft Foundry](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Documentazione di Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Scalabilità di Container Apps](https://learn.microsoft.com/azure/container-apps/scale-app)
- [Ottimizzazione dei costi dei modelli IA](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**Navigazione del capitolo:**
- **📚 Pagina iniziale del corso**: [AZD per principianti](../../README.md)
- **📖 Capitolo corrente**: Capitolo 2 - Sviluppo basato sull'IA
- **⬅️ Precedente**: [Agenti IA](agents.md)
- **➡️ Successivo**: [Laboratorio pratico sull'IA](ai-workshop-lab.md)
- **🚀 Capitolo successivo**: [Capitolo 3: Configurazione](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->