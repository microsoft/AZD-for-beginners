# Примена AI модела помоћу Azure Developer CLI-ја

**Навигација кроз поглавља:**
- **📚 Почетна страница курса**: [AZD за почетнике](../../README.md)
- **📖 Тренутно поглавље**: Поглавље 2 — Развој усмерен на AI
- **⬅️ Претходно**: [AI агенти](agents.md)
- **➡️ Следеће**: [Лабораторијска вежба за AI](ai-workshop-lab.md)
- **🚀 Следеће поглавље**: [Поглавље 3: Конфигурација](../chapter-03-configuration/configuration.md)

Овај водич пружа свеобухватна упутства за примену AI модела помоћу AZD шаблона и обухвата све — од избора модела до образаца за примену у продукцији.

> **Преглед издања (2026-11-04):** Повезане промене CLI-ја прегледане су у односу на `azd` `1.37.2`; доступност модела, верзије и квоте и даље зависе од региона и претплате. `azd deploy --timeout <seconds>` одређује период примене услуге, али не гарантује активирање агента. Погледајте [напомене о тренутном издању и смернице за миграцију AI-ја](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

> **Освежавање модела (2026-12-10):** Примери у наставку користе GA моделе проверене у каталогу,
> а не верзије GPT-4.1 које су сада означене као `Legacy`. Проверите животни циклус **и** SKU/квоту пре
> сваке примене; искључите застареле, укинуте и повучене верзије. За комплетан
> пројекат без лозинке и актуелни v1 клијент користите
> [локални пример ћаскања](../../examples/azure-openai-chat/README.md).

## Садржај

- [Стратегија избора модела](#model-selection-strategy)
- [AZD конфигурација за AI моделе](#azd-configuration-for-ai-models)
- [Обрасци примене](#deployment-patterns)
- [Управљање моделима](#model-management)
- [Разматрања за продукционо окружење](#production-considerations)
- [Надгледање и опсервабилност](#monitoring-and-observability)

## Стратегија избора модела

### Azure OpenAI модели у услузи Microsoft Foundry

Изаберите одговарајући модел за свој случај употребе:

Декларишите примене модела у Bicep-у (у наставку), а не у произвољним `services.*.config.AZURE_OPENAI_MODELS` поставкама. AZD такву поставку не тумачи као листу ресурса модела. Поље `project` услуге упућује на изворни код апликације, а не на њен `infra/` директоријум.

У примерима се користе `gpt-5.4-mini` верзија **`2026-03-17`**, `gpt-6.1-sol` верзија
**`2026-09-29`**, и верзија за уграђивање **`1`**. Били су наведени као
`GenerallyAvailable` у региону East US 2 у време прегледа. Пре примене проверите тачну верзију модела
и SKU примене за свој регион/и налог.

### Планирање капацитета модела

| Тип модела | Случај употребе | Оквирна потражња за токенима | Разматрања о трошковима |
|------------|----------|---------------------|-------------------|
| gpt-5.4-mini | Ћаскање, питања и одговори | 10.000–50.000 TPM | Упоредите трошкове и квалитет за своје оптерећење |
| gpt-6.1-sol | Сложени задаци | 20.000–100.000 TPM | Процените добитак у квалитету у односу на цену токена |
| text-embedding-3-large | Претрага, RAG | 30.000–120.000 TPM | Узмите у обзир и унос података и саобраћај упита |
| Whisper | Говор у текст | Планирајте на основу трајања звука и ограничења захтева | Не примењујте формулу капацитета TPM за текстуалне моделе |

TPM означава број токена у минуту. ARM `sku.capacity` користи **јединице специфичне за модел/и SKU**,
а не сирови TPM. Немојте претпостављати да једна јединица увек значи 1.000 TPM за савремени модел за резоновање.
Проверите TPM по јединици и RPM по јединици у односу на
[документацију о квотама](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic).
Ови распони представљају оквирну потражњу, а не препоруке за димензионисање.

## AZD конфигурација за AI моделе

### Конфигурација Bicep шаблона

Креирајте примене модела помоћу Bicep шаблона:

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

Ово је пример развојне инфраструктуре у опсегу групе ресурса **а не комплетан AZD шаблон апликације**, Налог дозвољава приступ јавној мрежи и захтева аутентификацију помоћу Entra ID/RBAC (`Cognitive Services OpenAI User` за позиваоце). За продукционо окружење потребни су приватна крајња тачка, DNS и повезивање апликације описани у 8. поглављу. AZD-у су потребни и мапирање параметара главног шаблона/и ресурси за хостовање апликације; за комплетну примену користите функционалан пример.

### Променљиве окружења

Конфигуришите окружење апликације:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-5.4-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

Ово су називи дефинисани у апликацији; повежите их са конфигурацијом хоста. Крајња тачка Azure OpenAI v1 коју користи провера исправности у наставку не захтева датирани `api-version` параметар упита; старији `AzureOpenAI` клијенти га захтевају, па пратите генерацију API-ја коју користи ваша апликација.

## Обрасци примене

### Образац 1: Примена у једном региону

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

Најпогодније за:
- Развој и тестирање
- Апликације за једно тржиште
- Оптимизацију трошкова

### Образац 2: Примена у више региона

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

Изостављена својства налога/SKU се мора навести; овај фрагмент се не може применити у приказаном облику. Примените моделе у сваком налогу, а рутирање захтева/пребацивање у случају отказа и контроле резидентности података имплементирајте засебно.

Најпогодније за:
- Глобалне апликације
- Захтеве за високу доступност
- Расподелу оптерећења

### Образац 3: Хибридна примена

Комбинујте моделе Microsoft Foundry са другим AI услугама:

Следећи фрагменти претпостављају да називе и `location` обезбеђује надређени шаблон.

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

## Управљање моделима

### Контрола верзија

Пратите верзије модела у конфигурацији или IaC-у своје апликације. Овај JSON је **пример дефинисан у апликацији**, а не уграђена AZD шема модела; резервни модел мора бити изричито имплементиран и примењен:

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

### Ажурирање модела

Користите AZD hook за проверу доступности само за читање, а затим ажурирајте IaC и примените га:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-5.4-mini' && lifecycleStatus=='GenerallyAvailable']"

```

Покрените `azd up` **изван** hook-а да бисте применили измењену инфраструктуру модела и применили код. Никада не позивајте `azd deploy` из `predeploy` hook-а: тиме се рекурзивно покреће исти hook. `azd deploy --timeout 1800` продужава временско ограничење примене апликације; не ажурира Bicep ресурсе.

### A/B тестирање

Илустративни ресурс у наставку бира назив примене и капацитет; он креира **једну** примену, а не A/B тест. За прави експеримент обезбедите два засебна ресурса за примену, усмерите контролисани део захтева ка сваком од њих и упоредите квалитет, кашњење и трошкове. Претпоставља се да је `openAi` из примера налога доступан:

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

## Разматрања за продукционо окружење

### Планирање капацитета

Израчунајте потребан капацитет на основу образаца коришћења:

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

Очекивани излаз: `Required capacity: 9100 TPM`. Поделите изабрани модел са/документованим TPM по јединици за његов
SKU, заокружите навише и проверите RPM и процену ограничења брзине услуге,
укључујући тражени буџет за излаз. Ова процена не гарантује да неће доћи до ограничавања захтева.

### Конфигурација аутоматског скалирања

Конфигуришите аутоматско скалирање за Container Apps:

**Делимични ресурс:** спојите `template.scale` поставке са комплетном Container App апликацијом која садржи локацију, управљано окружење, слику контејнера, ресурсе и улазни саобраћај. Скалирање реплика не повећава квоту модела.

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

### Оптимизација трошкова

Примените контроле трошкова:

**Илустративни ресурс буџета:** дефинишите `budgetStartDate` као први дан текућег месеца по UTC времену (на пример `2026-11-01T00:00:00Z` за овај преглед)и замените контакт адресу. Почетни датум мора да испуњава тренутна ограничења услуге. Буџети шаљу упозорења на основу закаснелих података о обрачуну; не заустављају трошење.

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

## Надгледање и опсервабилност

### Интеграција са Application Insights

Конфигуришите надгледање AI оптерећења:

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

Фрагмент ресурса претпоставља да је доступан `applicationInsightsName`, `location`и постојећи `logAnalyticsWorkspace`. Он обезбеђује ресурсе за надгледање, али не додаје инструментализацију апликацији нити креира прилагођене метрике.

### Прилагођене метрике

Пратите метрике специфичне за AI:

Користите подржану [Azure Monitor OpenTelemetry дистрибуцију](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python), а не застарели `applicationinsights` Python SDK. Инсталирајте `azure-monitor-opentelemetry`, конфигуришите `APPLICATIONINSIGHTS_CONNECTION_STRING`и иницијализујте једном при покретању:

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

Ово приказује емитовање атрибута, а не стварну инструментализацију позива модела. Обухватите стварни захтев span-ом да бисте измерили његово трајање; прегледајте `dependencies`/`traces` у Application Insights. Не шаљите упите, одговоре, кључеве нити необрађене поруке о изузецима које садрже осетљиве податке.

### Провере исправности

Имплементирајте надгледање исправности AI услуге:

Инсталирајте `fastapi`, `uvicorn`, `httpx`и `azure-identity`. Поставите крајњу тачку/променљиве за примену наведене изнад и доделите позиваоцу `Cognitive Services OpenAI User`. Ова **провера спремности** користи Azure OpenAI v1 равни података са Entra ID-јем; упућује позив моделу који се наплаћује. Покрените је помоћу `uvicorn health:app` након што сачувате као `health.py`. Користите засебну, лагану проверу доступности, ограничите учесталост захтева/кеширајте резултате провере спремности и не излажите ову путању јавно без контрола приступа.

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

Очекује се: `GET /health/ai-models` враћа `200 {"status":"healthy"}` када је конфигурисана примена ћаскања употребљива, или `503` без откривања детаља о услузи узводно. Навођење примена је операција равни управљања и није исправна провера исправности равни података.

## Следећи кораци

1. **Прегледајте [водич за интеграцију са Microsoft Foundry](microsoft-foundry-integration.md)** за обрасце интеграције услуга
2. **Завршите [лабораторијску вежбу за AI](ai-workshop-lab.md)** да бисте стекли практично искуство
3. **Примените [праксе за продукциони AI](../chapter-08-production/production-ai-practices.md)** за примене у предузећима
4. **Истражите [водич за решавање проблема са AI-јем](../chapter-07-troubleshooting/ai-troubleshooting.md)** за уобичајене проблеме

## Ресурси

- [Доступност модела Microsoft Foundry](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Документација за Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Скалирање услуге Container Apps](https://learn.microsoft.com/azure/container-apps/scale-app)
- [Оптимизација трошкова AI модела](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**Навигација кроз поглавља:**
- **📚 Почетна страница курса**: [AZD за почетнике](../../README.md)
- **📖 Тренутно поглавље**: Поглавље 2 — Развој усмерен на AI
- **⬅️ Претходно**: [AI агенти](agents.md)
- **➡️ Следеће**: [Лабораторијска вежба за AI](ai-workshop-lab.md)
- **🚀 Следеће поглавље**: [Поглавље 3: Конфигурација](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->