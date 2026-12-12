# Bereitstellung von KI-Modellen mit Azure Developer CLI

**Kapitel-Navigation:**
- **📚 Kursübersicht**: [AZD für Einsteiger](../../README.md)
- **📖 Aktuelles Kapitel**: Kapitel 2 – KI-first-Entwicklung
- **⬅️ Zurück**: [KI-Agenten](agents.md)
- **➡️ Weiter**: [KI-Workshop-Lab](ai-workshop-lab.md)
- **🚀 Nächstes Kapitel**: [Kapitel 3: Konfiguration](../chapter-03-configuration/configuration.md)

Dieser Leitfaden enthält umfassende Anweisungen zur Bereitstellung von KI-Modellen mithilfe von AZD-Vorlagen und behandelt alles von der Modellauswahl bis hin zu Bereitstellungsmustern für die Produktion.

> **Versionsprüfung (2026-11-04):** Zugehörige CLI-Änderungen wurden abgeglichen mit `azd` `1.37.2`; Modellverfügbarkeit, Versionen und Kontingente hängen weiterhin von Region und Abonnement ab. `azd deploy --timeout <seconds>` steuert das Zeitfenster für die Dienstbereitstellung und garantiert nicht die Aktivierung des Agents. Siehe [aktuelle Versionshinweise und Migrationshinweise für KI](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

> **Modellaktualisierung (2026-12-10):** Die folgenden Beispiele verwenden im Katalog verifizierte GA-Modelle,
> nicht GPT-4.1-Versionen, die jetzt als `Legacy`gekennzeichnet sind. Prüfe den Lebenszyklus **und** SKU-/Kontingente vor
> jeder Bereitstellung; verwende keine älteren, veralteten oder außer Betrieb genommenen Versionen. Ein vollständiges
> passwortloses Projekt mit einem aktuellen v1-Client findest du im
> [lokalen Chatbeispiel](../../examples/azure-openai-chat/README.md).

## Inhaltsverzeichnis

- [Strategie zur Modellauswahl](#model-selection-strategy)
- [AZD-Konfiguration für KI-Modelle](#azd-configuration-for-ai-models)
- [Bereitstellungsmuster](#deployment-patterns)
- [Modellverwaltung](#model-management)
- [Überlegungen zur Produktion](#production-considerations)
- [Überwachung und Beobachtbarkeit](#monitoring-and-observability)

## Strategie zur Modellauswahl

### Azure OpenAI-Modelle in Microsoft Foundry

Wähle das richtige Modell für deinen Anwendungsfall:

Deklariere Modellbereitstellungen in Bicep (weiter unten), nicht in beliebigen `services.*.config.AZURE_OPENAI_MODELS` Einstellungen. AZD interpretiert eine solche Einstellung nicht als Liste von Modellressourcen. Der `project` eines Diensts verweist auf den Anwendungscode, nicht auf sein `infra/` Verzeichnis.

Die Beispiele verwenden `gpt-5.4-mini` Version **`2026-03-17`**, `gpt-6.1-sol` Version
**`2026-09-29`**, und die Einbettungsversion **`1`**. Sie waren zum Zeitpunkt der Prüfung in East US 2 als
`GenerallyAvailable` aufgeführt. Prüfe jede genaue Modellversion
und Bereitstellungs-SKU in deiner Region/und deinem Konto, bevor du die Bereitstellung startest.

### Planung der Modellkapazität

| Modelltyp | Anwendungsfall | Beispielhafter Tokenbedarf | Kostenüberlegungen |
|------------|----------|---------------------|-------------------|
| gpt-5.4-mini | Chat, Fragen und Antworten | 10.000–50.000 TPM | Kosten und Qualität für deinen Workload vergleichen |
| gpt-6.1-sol | Komplexe Aufgaben | 20.000–100.000 TPM | Qualitätssteigerungen im Verhältnis zu den Tokenkosten bewerten |
| text-embedding-3-large | Suche, RAG | 30.000–120.000 TPM | Sowohl die Aufnahmemenge als auch den Abfrageverkehr berücksichtigen |
| Whisper | Sprache-zu-Text | Anhand der Audiodauer und der Anforderungslimits planen | Keine TPM-Kapazitätsformel für Textmodelle anwenden |

TPM steht für Token pro Minute. ARM `sku.capacity` verwendet **modell-/spezifische SKU-Einheiten**,
und nicht rohe TPM-Werte. Geh bei einem modernen Reasoning-
Modell nicht davon aus, dass eine Einheit immer 1.000 TPM entspricht. Prüfe sowohl TPM pro Einheit als auch RPM pro Einheit anhand der
[Kontingentdokumentation](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic).
Diese Bereiche veranschaulichen den Bedarf und sind keine Dimensionierungsempfehlungen.

## AZD-Konfiguration für KI-Modelle

### Bicep-Vorlagenkonfiguration

Erstelle Modellbereitstellungen mithilfe von Bicep-Vorlagen:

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

Dies ist ein auf Ressourcengruppen beschränktes **Beispiel für eine Entwicklungsinfrastruktur**, und keine vollständige AZD-Anwendungsvorlage. Das Konto erlaubt den Zugriff über öffentliche Netzwerke und erfordert Entra ID-/RBAC-Authentifizierung (`Cognitive Services OpenAI User` für Aufrufer). Für die Produktion sind der in Kapitel 8 beschriebene private Endpunkt, DNS und die Anwendungskonnektivität erforderlich. AZD benötigt außerdem eine Zuordnung von Vorlagenparametern in der Hauptvorlage/und Ressourcen für den Anwendungshost; verwende für eine vollständige Bereitstellung ein funktionsfähiges Beispiel.

### Umgebungsvariablen

Konfiguriere die Anwendungsumgebung:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-5.4-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

Dies sind anwendungsdefinierte Namen; binde sie in die Hostkonfiguration ein. Der unten für die Integritätsprüfung verwendete Azure OpenAI-v1-Endpunkt benötigt den datumsbasierten `api-version` Abfrageparameter nicht; ältere `AzureOpenAI` Clients benötigen ihn, richte dich daher nach der von deiner Anwendung verwendeten API-Generation.

## Bereitstellungsmuster

### Muster 1: Bereitstellung in einer einzelnen Region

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

Am besten geeignet für:
- Entwicklung und Tests
- Anwendungen für einen einzelnen Markt
- Kostenoptimierung

### Muster 2: Bereitstellung in mehreren Regionen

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

Die ausgelassenen Kontoeigenschaften/SKU müssen angegeben werden; dieses Fragment ist unverändert nicht bereitstellbar. Stelle Modelle in jedem Konto bereit und implementiere Routing,/Failover und Kontrollen zur Datenresidenz separat.

Am besten geeignet für:
- Globale Anwendungen
- Anforderungen an hohe Verfügbarkeit
- Lastverteilung

### Muster 3: Hybride Bereitstellung

Kombiniere Microsoft Foundry-Modelle mit anderen KI-Diensten:

Die folgenden Fragmente setzen voraus, dass Namen und `location` von der umgebenden Vorlage bereitgestellt werden.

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

## Modellverwaltung

### Versionskontrolle

Verfolge Modellversionen in der Konfiguration deiner Anwendung oder in IaC. Dieses JSON ist ein **anwendungsdefiniertes Beispiel**, und kein integriertes AZD-Modellschema; ein Fallback muss ausdrücklich implementiert und bereitgestellt werden:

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

### Modellaktualisierungen

Verwende einen AZD-Hook für eine schreibgeschützte Verfügbarkeitsprüfung und aktualisiere anschließend IaC und stelle es bereit:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-5.4-mini' && lifecycleStatus=='GenerallyAvailable']"

```

Führe `azd up` **außerhalb** des Hooks aus, um geänderte Modellinfrastruktur anzuwenden und Code bereitzustellen. Rufe niemals `azd deploy` aus einem `predeploy` Hook auf: Dadurch wird derselbe Hook rekursiv ausgelöst. `azd deploy --timeout 1800` verlängert das Timeout einer Anwendungsbereitstellung; es aktualisiert keine Bicep-Ressourcen.

### Ein/A/B-Test

Die folgende beispielhafte Ressource wählt einen Bereitstellungsnamen und eine Kapazität aus; sie erstellt **eine** Bereitstellung und keinen A/B-Test. Für ein echtes Experiment solltest du zwei unterschiedliche Bereitstellungsressourcen bereitstellen, einen kontrollierten Anteil der Anforderungen an jede weiterleiten und Qualität, Latenz und Kosten vergleichen. Vorausgesetzt wird `openAi` aus dem Kontobeispiel:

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

## Überlegungen zur Produktion

### Kapazitätsplanung

Berechne die erforderliche Kapazität anhand der Nutzungsmuster:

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

Erwartete Ausgabe: `Required capacity: 9100 TPM`. Teile durch die dokumentierten/TPM pro Einheit der ausgewählten
SKU, runde auf und prüfe RPM sowie die Schätzung der Dienst-Ratenbegrenzung;
beziehe dabei auch das angeforderte Ausgabebudget ein. Diese Schätzung garantiert nicht, dass keine Drosselung auftritt.

### Konfiguration der automatischen Skalierung

Konfiguriere die automatische Skalierung für Container Apps:

**Unvollständige Ressource:** Füge die `template.scale` Einstellungen in eine vollständige Container App mit Standort, verwalteter Umgebung, Containerimage, Ressourcen und Ingress ein. Die Skalierung der Replikate erhöht das Modellkontingent nicht.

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

### Kostenoptimierung

Implementiere Kostenkontrollen:

**Beispielhafte Budgetressource:** definiere `budgetStartDate` als den ersten Tag des aktuellen Monats in UTC (zum Beispiel `2026-11-01T00:00:00Z` für diese Prüfung), und ersetze die Kontaktadresse. Das Startdatum muss den aktuellen Datumsanforderungen des Diensts entsprechen. Budgets lösen bei verzögerten Abrechnungsdaten Warnungen aus; sie verhindern keine Ausgaben.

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

## Überwachung und Beobachtbarkeit

### Integration von Application Insights

Konfiguriere die Überwachung für KI-Workloads:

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

Das Ressourcenfragment setzt `applicationInsightsName`, `location`und eine vorhandene `logAnalyticsWorkspace`voraus. Es stellt Überwachungsressourcen bereit, instrumentiert aber weder die App noch erstellt es benutzerdefinierte Metriken.

### Benutzerdefinierte Metriken

Verfolge KI-spezifische Metriken:

Verwende die unterstützte [Azure Monitor OpenTelemetry-Distribution](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python), nicht das veraltete `applicationinsights` Python SDK. Installiere `azure-monitor-opentelemetry`, konfiguriere `APPLICATIONINSIGHTS_CONNECTION_STRING`und initialisiere einmal beim Start:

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

Dies veranschaulicht die Ausgabe von Attributen, nicht die Instrumentierung tatsächlicher Modellaufrufe. Umschließe die echte Anforderung mit einem Span, um ihre Dauer zu messen; untersuche `dependencies`/`traces` in Application Insights. Sende keine Prompts, Antworten, Schlüssel oder unbereinigten Ausnahmemeldungen mit vertraulichen Daten.

### Integritätsprüfungen

Implementiere die Überwachung des Zustands von KI-Diensten:

Installiere `fastapi`, `uvicorn`, `httpx`und `azure-identity`. Lege den Endpunkt/der Bereitstellungsvariablen oben fest und erteile dem Aufrufer `Cognitive Services OpenAI User`. Diese **Bereitschaftsprüfung** verwendet die Azure OpenAI-v1-Datenebene mit Entra ID; dabei wird ein kostenpflichtiger Modellaufruf ausgeführt. Führe sie mit `uvicorn health:app` aus, nachdem du sie als `health.py`gespeichert hast. Verwende eine separate, leichtgewichtige Lebendigkeitsprüfung, begrenze die Rate,/zwischenspeichere Bereitschaftsergebnisse und mache diese Route ohne Zugriffskontrollen nicht öffentlich zugänglich.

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

Erwartet: `GET /health/ai-models` gibt `200 {"status":"healthy"}` zurück, wenn die konfigurierte Chatbereitstellung verwendet werden kann, oder `503` ohne Details des vorgelagerten Diensts preiszugeben. Das Auflisten von Bereitstellungen ist ein Vorgang auf der Verwaltungsebene und keine gültige Integritätsprüfung der Datenebene.

## Nächste Schritte

1. **Sieh dir den [Leitfaden zur Microsoft Foundry-Integration](microsoft-foundry-integration.md)** mit Mustern zur Dienstintegration an
2. **Absolviere das [KI-Workshop-Lab](ai-workshop-lab.md)** für praktische Erfahrung
3. **Implementiere [bewährte Verfahren für KI in der Produktion](../chapter-08-production/production-ai-practices.md)** für Unternehmensbereitstellungen
4. **Sieh dir den [Leitfaden zur KI-Problembehandlung](../chapter-07-troubleshooting/ai-troubleshooting.md)** für häufige Probleme an

## Ressourcen

- [Verfügbarkeit von Microsoft Foundry-Modellen](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Dokumentation zu Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Skalierung von Container Apps](https://learn.microsoft.com/azure/container-apps/scale-app)
- [Kostenoptimierung für KI-Modelle](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**Kapitel-Navigation:**
- **📚 Kursübersicht**: [AZD für Einsteiger](../../README.md)
- **📖 Aktuelles Kapitel**: Kapitel 2 – KI-first-Entwicklung
- **⬅️ Zurück**: [KI-Agenten](agents.md)
- **➡️ Weiter**: [KI-Workshop-Lab](ai-workshop-lab.md)
- **🚀 Nächstes Kapitel**: [Kapitel 3: Konfiguration](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->