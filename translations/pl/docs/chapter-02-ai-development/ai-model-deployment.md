# Wdrażanie modeli AI za pomocą Azure Developer CLI

**Nawigacja po rozdziałach:**
- **📚 Strona główna kursu**: [AZD dla początkujących](../../README.md)
- **📖 Bieżący rozdział**: Rozdział 2 — programowanie z priorytetem AI
- **⬅️ Poprzedni**: [Agenci AI](agents.md)
- **➡️ Następny**: [Laboratorium warsztatowe AI](ai-workshop-lab.md)
- **🚀 Następny rozdział**: [Rozdział 3: Konfiguracja](../chapter-03-configuration/configuration.md)

Ten przewodnik zawiera kompleksowe instrukcje wdrażania modeli AI przy użyciu szablonów AZD — od wyboru modelu po wzorce wdrażania produkcyjnego.

> **Przegląd wydania (2026-11-04):** Powiązane zmiany w interfejsie CLI zostały sprawdzone pod kątem `azd` `1.37.2`; dostępność modeli, wersje i limity przydziału zależą od regionu i subskrypcji. `azd deploy --timeout <seconds>` określa okno wdrażania usługi, a nie gwarantuje aktywacji agenta. Zobacz [aktualne informacje o wydaniu i wskazówki dotyczące migracji AI](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

> **Odświeżenie modeli (2026-12-10):** Poniższe przykłady wykorzystują modele GA zweryfikowane w katalogu,
> a nie wersje GPT-4.1, które są teraz oznaczone jako `Legacy`. Sprawdź cykl życia **oraz** limity przydziału/SKU przed
> każdym wdrożeniem; wyklucz starsze, przestarzałe i wycofane wersje. Aby uzyskać kompletny projekt
> bez haseł i z aktualnym klientem v1, skorzystaj z
> [lokalnego przykładu czatu](../../examples/azure-openai-chat/README.md).

## Spis treści

- [Strategia wyboru modelu](#model-selection-strategy)
- [Konfiguracja modeli AI w AZD](#azd-configuration-for-ai-models)
- [Wzorce wdrażania](#deployment-patterns)
- [Zarządzanie modelami](#model-management)
- [Zagadnienia produkcyjne](#production-considerations)
- [Monitorowanie i obserwowalność](#monitoring-and-observability)

## Strategia wyboru modelu

### Modele Azure OpenAI w Microsoft Foundry

Wybierz odpowiedni model do swojego zastosowania:

Deklaruj wdrożenia modeli w Bicep (poniżej), a nie w dowolnych `services.*.config.AZURE_OPENAI_MODELS` ustawieniach. AZD nie interpretuje takiego ustawienia jako listy zasobów modeli. Wartość `project` usługi wskazuje kod źródłowy aplikacji, a nie jej `infra/` katalog.

W przykładach użyto `gpt-5.4-mini` wersji **`2026-03-17`**, `gpt-6.1-sol` wersji
**`2026-09-29`**, i wersji osadzania **`1`**. Zostały one wymienione jako
`GenerallyAvailable` w regionie East US 2 w chwili przeglądu. Przed aprowizacją sprawdź każdą dokładną wersję modelu
i jednostkę SKU wdrożenia w swoim regionie/i koncie.

### Planowanie pojemności modeli

| Typ modelu | Zastosowanie | Przykładowe zapotrzebowanie na tokeny | Uwagi dotyczące kosztów |
|------------|----------|---------------------|-------------------|
| gpt-5.4-mini | Czat, pytania i odpowiedzi | 10 000–50 000 TPM | Porównaj koszt i jakość dla swojego obciążenia |
| gpt-6.1-sol | Złożone zadania | 20 000–100 000 TPM | Oceń poprawę jakości w zestawieniu z kosztem tokenów |
| text-embedding-3-large | Wyszukiwanie, RAG | 30 000–120 000 TPM | Uwzględnij zarówno ruch związany z pozyskiwaniem danych, jak i zapytaniami |
| Whisper | Zamiana mowy na tekst | Planuj na podstawie czasu trwania audio i limitów żądań | Nie stosuj wzoru na pojemność TPM dla modeli tekstowych |

TPM oznacza tokeny na minutę. ARM `sku.capacity` używa **jednostek specyficznych dla/modelu i jednostki SKU**,
a nie surowych wartości TPM. Nie zakładaj, że jedna jednostka zawsze oznacza 1000 TPM w przypadku nowoczesnego modelu
rozumującego. Sprawdź wartości TPM na jednostkę i RPM na jednostkę w dokumentacji
[limitów przydziału](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic).
Podane zakresy przedstawiają przykładowe zapotrzebowanie, a nie zalecenia dotyczące doboru pojemności.

## Konfiguracja modeli AI w AZD

### Konfiguracja szablonu Bicep

Utwórz wdrożenia modeli za pomocą szablonów Bicep:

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

To przykład infrastruktury w zakresie grupy zasobów **na potrzeby programowania**, a nie kompletny szablon aplikacji AZD. Konto dopuszcza dostęp do sieci publicznej i wymaga uwierzytelniania Entra ID/za pomocą RBAC (`Cognitive Services OpenAI User` dla wywołujących). W środowisku produkcyjnym potrzebne są prywatny punkt końcowy, DNS i łączność aplikacji opisane w rozdziale 8. AZD wymaga też głównego szablonu/z mapowaniem parametrów i zasobami hosta aplikacji; do pełnego wdrożenia użyj działającego przykładu.

### Zmienne środowiskowe

Skonfiguruj środowisko aplikacji:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-5.4-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

Są to nazwy zdefiniowane przez aplikację; podłącz je do konfiguracji hosta. Punkt końcowy Azure OpenAI v1 używany w poniższym sprawdzeniu kondycji nie wymaga parametru `api-version` zapytania; starsze `AzureOpenAI` klienty go wymagają, dlatego stosuj generację API używaną przez aplikację.

## Wzorce wdrażania

### Wzorzec 1: wdrożenie w jednym regionie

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

Najlepsze rozwiązanie dla:
- Programowania i testowania
- Aplikacji dla jednego rynku
- Optymalizacji kosztów

### Wzorzec 2: wdrożenie wieloregionowe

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

Pominięte właściwości konta/Wymagana jest jednostka SKU; ten fragment nie nadaje się do wdrożenia w obecnej postaci. Wdróż modele na każdym koncie, a routing/przełączanie awaryjne i mechanizmy kontroli lokalizacji danych zaimplementuj osobno.

Najlepsze rozwiązanie dla:
- Aplikacji globalnych
- Wymagań dotyczących wysokiej dostępności
- Rozkładania obciążenia

### Wzorzec 3: wdrożenie hybrydowe

Połącz modele Microsoft Foundry z innymi usługami AI:

Poniższe fragmenty zakładają, że nazwy i `location` wartości są dostarczane przez nadrzędny szablon.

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

## Zarządzanie modelami

### Kontrola wersji

Śledź wersje modeli w konfiguracji aplikacji lub IaC. Ten kod JSON to **przykład zdefiniowany przez aplikację**, a nie wbudowany schemat modeli AZD; mechanizm awaryjny trzeba jawnie zaimplementować i wdrożyć:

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

### Aktualizacje modeli

Użyj haka AZD do sprawdzenia dostępności w trybie tylko do odczytu, a następnie zaktualizuj IaC i przeprowadź aprowizację:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-5.4-mini' && lifecycleStatus=='GenerallyAvailable']"

```

Uruchom `azd up` **poza** hakiem, aby zastosować zmiany w infrastrukturze modelu i wdrożyć kod. Nigdy nie wywołuj `azd deploy` z `predeploy` haka: powoduje to rekurencyjne wywołanie tego samego haka. `azd deploy --timeout 1800` wydłuża limit czasu wdrażania aplikacji; nie aktualizuje zasobów Bicep.

### Testy/A/B

Poniższy przykładowy zasób wybiera nazwę wdrożenia i pojemność; tworzy **jedno** wdrożenie, a nie test A/B. Aby przeprowadzić prawdziwy eksperyment, aprowizuj dwa odrębne zasoby wdrożenia, kieruj kontrolowaną część żądań do każdego z nich i porównuj jakość, opóźnienie oraz koszt. Zakłada on `openAi` wartości z przykładu konta:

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

## Zagadnienia produkcyjne

### Planowanie pojemności

Oblicz wymaganą pojemność na podstawie wzorców użycia:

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

Oczekiwany wynik: `Required capacity: 9100 TPM`. Podziel przez udokumentowaną dla wybranego modelu wartość TPM na jednostkę/SKU
, zaokrąglij w górę i sprawdź RPM oraz szacunkowe limity szybkości usługi,
uwzględniając również żądany budżet wyjściowy. To oszacowanie nie gwarantuje braku ograniczania przepustowości.

### Konfiguracja automatycznego skalowania

Skonfiguruj automatyczne skalowanie dla Container Apps:

**Częściowy zasób:** scal te `template.scale` ustawienia z kompletną aplikacją Container App zawierającą lokalizację, zarządzane środowisko, obraz kontenera, zasoby i ruch przychodzący. Skalowanie replik nie zwiększa limitu przydziału modelu.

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

### Optymalizacja kosztów

Wprowadź mechanizmy kontroli kosztów:

**Przykładowy zasób budżetu:** określ `budgetStartDate` jako pierwszy dzień bieżącego miesiąca w UTC (na przykład `2026-11-01T00:00:00Z` na potrzeby tego przeglądu), a także zastąp adres kontaktowy. Data początkowa musi spełniać aktualne wymagania usługi. Alerty budżetowe bazują na opóźnionych danych rozliczeniowych; nie zatrzymują wydatków.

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

## Monitorowanie i obserwowalność

### Integracja z Application Insights

Skonfiguruj monitorowanie obciążeń AI:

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

Fragment zasobu zakłada użycie `applicationInsightsName`, `location`oraz istniejącego `logAnalyticsWorkspace`. Konfiguruje monitorowanie, ale nie instrumentuje aplikacji ani nie tworzy metryk niestandardowych.

### Metryki niestandardowe

Śledź metryki specyficzne dla AI:

Użyj obsługiwanej dystrybucji [Azure Monitor OpenTelemetry](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python), a nie starszego `applicationinsights` zestawu SDK Python. Zainstaluj `azure-monitor-opentelemetry`, skonfiguruj `APPLICATIONINSIGHTS_CONNECTION_STRING`i zainicjuj raz podczas uruchamiania:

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

To pokazuje emisję atrybutów, a nie rzeczywistą instrumentację wywołań modelu. Opakuj rzeczywiste żądanie w span, aby zmierzyć jego czas trwania; sprawdź `dependencies`/`traces` w Application Insights. Nie wysyłaj promptów, odpowiedzi, kluczy ani nieprzetworzonych komunikatów wyjątków zawierających dane poufne.

### Kontrole kondycji

Wprowadź monitorowanie kondycji usług AI:

Zainstaluj `fastapi`, `uvicorn`, `httpx`oraz `azure-identity`. Ustaw punkt końcowy/i zmienne wdrożeniowe podane powyżej, a wywołującemu przyznaj rolę `Cognitive Services OpenAI User`. Ta **sonda gotowości** korzysta z płaszczyzny danych Azure OpenAI v1 z uwierzytelnianiem Entra ID; wykonuje rozliczane wywołanie modelu. Uruchom ją za pomocą `uvicorn health:app` po zapisaniu jako `health.py`. Użyj osobnego, lekkiego sprawdzenia aktywności, ogranicz częstotliwość żądań/i buforuj wyniki kontroli gotowości; nie udostępniaj tej trasy publicznie bez kontroli dostępu.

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

Oczekiwany wynik: `GET /health/ai-models` zwraca `200 {"status":"healthy"}` gdy skonfigurowane wdrożenie czatu jest dostępne, albo `503` bez ujawniania szczegółów systemu nadrzędnego. Wyświetlanie listy wdrożeń jest operacją płaszczyzny zarządzania i nie stanowi prawidłowej sondy kondycji płaszczyzny danych.

## Następne kroki

1. **Zapoznaj się z [przewodnikiem integracji z Microsoft Foundry](microsoft-foundry-integration.md)** opisującym wzorce integracji usług
2. **Ukończ [laboratorium warsztatowe AI](ai-workshop-lab.md)** i zdobądź praktyczne doświadczenie
3. **Wdróż [praktyki produkcyjne dla AI](../chapter-08-production/production-ai-practices.md)** na potrzeby wdrożeń w przedsiębiorstwie
4. **Zapoznaj się z [przewodnikiem rozwiązywania problemów z AI](../chapter-07-troubleshooting/ai-troubleshooting.md)** opisującym typowe problemy

## Zasoby

- [Dostępność modeli Microsoft Foundry](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Dokumentacja Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Skalowanie Container Apps](https://learn.microsoft.com/azure/container-apps/scale-app)
- [Optymalizacja kosztów modeli AI](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**Nawigacja po rozdziałach:**
- **📚 Strona główna kursu**: [AZD dla początkujących](../../README.md)
- **📖 Bieżący rozdział**: Rozdział 2 — programowanie z priorytetem AI
- **⬅️ Poprzedni**: [Agenci AI](agents.md)
- **➡️ Następny**: [Laboratorium warsztatowe AI](ai-workshop-lab.md)
- **🚀 Następny rozdział**: [Rozdział 3: Konfiguracja](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->