# Внедряване на AI модели с Azure Developer CLI

**Навигация в главата:**
- **📚 Начална страница на курса**: [AZD за начинаещи](../../README.md)
- **📖 Текуща глава**: Глава 2 – Разработка с приоритет на AI
- **⬅️ Предишна**: [AI агенти](agents.md)
- **➡️ Следваща**: [Работилница за AI](ai-workshop-lab.md)
- **🚀 Следваща глава**: [Глава 3: Конфигурация](../chapter-03-configuration/configuration.md)

Това ръководство предоставя подробни инструкции за внедряване на AI модели чрез шаблони на AZD и обхваща всичко — от избора на модел до моделите за внедряване в производствена среда.

> **Преглед на версията (2026-11-04):** Свързаните промени в CLI бяха прегледани спрямо `azd` `1.37.2`; наличността на моделите, версиите и квотите зависят от региона и абонамента. `azd deploy --timeout <seconds>` управлява прозореца за внедряване на услугата, а не гарантира активирането на агента. Вижте [текущите бележки към версията и указанията за миграция на AI](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

> **Обновяване на моделите (2026-12-10):** В примерите по-долу се използват модели с обща наличност, потвърдени в каталога,
> а не версии на GPT-4.1, които сега са обозначени като `Legacy`. Проверете жизнения цикъл **и** SKU/квотата преди
> всяко внедряване; изключете наследени, остарели и спрени версии. За проект без пароли и текущ v1 клиент използвайте
> примера за локален чат
> [локалния пример за чат](../../examples/azure-openai-chat/README.md).

## Съдържание

- [Стратегия за избор на модел](#model-selection-strategy)
- [Конфигурация на AZD за AI модели](#azd-configuration-for-ai-models)
- [Модели за внедряване](#deployment-patterns)
- [Управление на моделите](#model-management)
- [Съображения за производствена среда](#production-considerations)
- [Наблюдение и наблюдаемост](#monitoring-and-observability)

## Стратегия за избор на модел

### Модели на Azure OpenAI в Microsoft Foundry

Изберете подходящия модел за вашия случай на употреба:

Декларирайте внедряванията на модели в Bicep (по-долу), а не в произволни `services.*.config.AZURE_OPENAI_MODELS` настройки. AZD не интерпретира такава настройка като списък с ресурси на модели. Полето `project` на услуга сочи към изходния код на приложението, а не към неговата `infra/` директория.

В примерите се използват `gpt-5.4-mini` версия **`2026-03-17`**, `gpt-6.1-sol` версия
**`2026-09-29`**, и версия на вгражданията **`1`**. Посочени бяха като
`GenerallyAvailable` в East US 2 към момента на прегледа. Потвърдете точната версия на всеки модел
и SKU на внедряването във вашия регион/и акаунт преди предоставянето.

### Планиране на капацитета на моделите

| Тип модел | Случай на употреба | Примерно търсене на токени | Съображения за разходите |
|------------|----------|---------------------|-------------------|
| gpt-5.4-mini | Чат, въпроси и отговори | 10 000–50 000 TPM | Съпоставете разходите и качеството спрямо натоварването си |
| gpt-6.1-sol | Сложни задачи | 20 000–100 000 TPM | Оценете подобрението в качеството спрямо разходите за токени |
| text-embedding-3-large | Търсене, RAG | 30 000–120 000 TPM | Отчетете както трафика за поглъщане на данни, така и трафика на заявките |
| Whisper | Преобразуване на реч в текст | Планирайте според продължителността на аудиото и ограниченията за заявките | Не прилагайте формула за капацитет в TPM за текстови модели |

TPM означава токени в минута. ARM `sku.capacity` използва **специфични за модела/единици за SKU**,
а не сурови TPM. Не приемайте, че една единица винаги означава 1 000 TPM за съвременен модел за разсъждение
модел. Проверете TPM на единица и RPM на единица спрямо
[документацията за квотите](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic).
Тези диапазони са примерни стойности за търсенето, а не препоръки за оразмеряване.

## Конфигурация на AZD за AI модели

### Конфигурация на шаблона Bicep

Създавайте внедрявания на модели чрез шаблони Bicep:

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

Това е примерна инфраструктура с обхват на група ресурси за **среда за разработка**, а не пълен шаблон за приложение на AZD. Акаунтът разрешава публичен мрежов достъп и изисква удостоверяване с Entra ID чрез/RBAC (`Cognitive Services OpenAI User` за повикващите). За производствена среда са необходими частната крайна точка, DNS и свързаността на приложението, описани в глава 8. На AZD също са необходими съпоставяне на параметрите в основния шаблон/и ресурси за хостване на приложението; за пълно внедряване използвайте работещ пример.

### Променливи на средата

Конфигурирайте средата на приложението си:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-5.4-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

Това са имена, дефинирани от приложението; свържете ги с конфигурацията на хоста. Крайната точка на Azure OpenAI v1, използвана в проверката на изправността по-долу, не изисква датирания `api-version` параметър на заявката; по-старите `AzureOpenAI` клиенти го изискват, затова следвайте поколението на API, което използва приложението ви.

## Модели за внедряване

### Модел 1: Внедряване в един регион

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

Подходящо за:
- Разработка и тестване
- Приложения за един пазар
- Оптимизиране на разходите

### Модел 2: Внедряване в няколко региона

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

Пропуснатите свойства на акаунта/SKU трябва да бъде зададен; този фрагмент не може да бъде внедрен в показания му вид. Внедрете модели във всеки акаунт и реализирайте маршрутизиране/превключване при отказ и контроли за местонахождението на данните отделно.

Подходящо за:
- Глобални приложения
- Изисквания за висока достъпност
- Разпределяне на натоварването

### Модел 3: Хибридно внедряване

Комбинирайте модели на Microsoft Foundry с други AI услуги:

Следващите фрагменти предполагат, че имената и `location` са предоставени от съдържащия ги шаблон.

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

## Управление на моделите

### Контрол на версиите

Проследявайте версиите на моделите в конфигурацията на приложението или в IaC. Този JSON е **пример, дефиниран от приложението**, а не вградена схема за модели на AZD; резервният вариант трябва изрично да бъде реализиран и внедрен:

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

### Актуализиране на модели

Използвайте hook на AZD за проверка на наличността само за четене, след което актуализирайте IaC и осигурете ресурсите:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-5.4-mini' && lifecycleStatus=='GenerallyAvailable']"

```

Изпълнете `azd up` **извън** hook-а, за да приложите променената инфраструктура на моделите и да внедрите кода. Никога не извиквайте `azd deploy` от `predeploy` hook: това задейства същия hook рекурсивно. `azd deploy --timeout 1800` удължава времетраенето за внедряване на приложението; той не актуализира ресурсите на Bicep.

### A/B тестване

Показаният ресурс е примерен и избира име на внедряване и капацитет; той създава **едно** внедряване, а не A/B тест. За истински експеримент осигурете два отделни ресурса за внедряване, насочете контролиран дял от заявките към всеки от тях и сравнете качеството, забавянето и разходите. Тук се приема, че е зададено `openAi` от примера с акаунта:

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

## Съображения за производствена среда

### Планиране на капацитета

Изчислете необходимия капацитет въз основа на моделите на употреба:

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

Очакван резултат: `Required capacity: 9100 TPM`. Разделете на избрания за модела/SKU
документираната стойност на TPM на единица, закръглете нагоре и проверете RPM, както и оценката за ограничаване на скоростта от услугата,
включително заявения бюджет за изходни токени. Тази оценка не гарантира, че няма да има ограничаване.

### Конфигуриране на автоматично мащабиране

Конфигурирайте автоматичното мащабиране за Container Apps:

**Частичен ресурс:** обединете `template.scale` настройките в пълноценен Container App с местоположение, управлявана среда, образ на контейнер, ресурси и входящ трафик. Мащабирането на репликите не увеличава квотата за модели.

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

### Оптимизиране на разходите

Въведете контроли на разходите:

**Примерен ресурс за бюджет:** задайте `budgetStartDate` като първия ден на текущия месец в UTC (например `2026-11-01T00:00:00Z` за този преглед)и заменете адреса за връзка. Началната дата трябва да отговаря на текущите ограничения на услугата. Бюджетите генерират известия въз основа на забавени данни за таксуването; те не спират разходите.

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

## Наблюдение и наблюдаемост

### Интеграция с Application Insights

Конфигурирайте наблюдението за AI натоварвания:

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

Фрагментът за ресурса предполага, че е зададено `applicationInsightsName`, `location`и че съществува `logAnalyticsWorkspace`. Той осигурява наблюдение, но не добавя инструментариум към приложението и не създава персонализирани метрики.

### Персонализирани метрики

Проследявайте специфични за AI метрики:

Използвайте поддържаната [дистрибуция на Azure Monitor OpenTelemetry](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python), а не наследения `applicationinsights` Python SDK. Инсталирайте `azure-monitor-opentelemetry`, конфигурирайте `APPLICATIONINSIGHTS_CONNECTION_STRING`и инициализирайте еднократно при стартиране:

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

Това показва генериране на атрибути, а не реално инструментариране на извикванията на модели. Обвийте действителната заявка в span, за да измерите продължителността ѝ; проверете `dependencies`/`traces` в Application Insights. Не изпращайте подкани, отговори, ключове или необработени съобщения за изключения, съдържащи чувствителни данни.

### Проверки на изправността

Реализирайте наблюдение на изправността на AI услугата:

Инсталирайте `fastapi`, `uvicorn`, `httpx`и `azure-identity`. Задайте крайната точка/и променливите за внедряване отгоре и предоставете на извикващия `Cognitive Services OpenAI User`. Тази **проверка за готовност** използва плоскостта за данни на Azure OpenAI v1 с Entra ID; тя извършва платено извикване на модел. Изпълнете с `uvicorn health:app` след като запишете като `health.py`. Използвайте отделна, олекотена проверка за активност, ограничавайте честотата,/кеширайте резултатите за готовност и не излагайте този маршрут публично без контроли за достъп.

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

Очаквано: `GET /health/ai-models` връща `200 {"status":"healthy"}` когато конфигурираното чат внедряване е използваемо, или `503` без да разкрива подробности за услугата нагоре по веригата. Извеждането на списък с внедрявания е операция на плоскостта за управление и не е валидна проверка на изправността на плоскостта за данни.

## Следващи стъпки

1. **Разгледайте [ръководството за интеграция с Microsoft Foundry](microsoft-foundry-integration.md)** за модели на интеграция с услуги
2. **Завършете [работилницата за AI](ai-workshop-lab.md)** за практически опит
3. **Реализирайте [практики за AI в производствена среда](../chapter-08-production/production-ai-practices.md)** за корпоративни внедрявания
4. **Разгледайте [ръководството за отстраняване на неизправности в AI](../chapter-07-troubleshooting/ai-troubleshooting.md)** за често срещани проблеми

## Ресурси

- [Наличност на моделите в Microsoft Foundry](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Документация за Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Мащабиране на Container Apps](https://learn.microsoft.com/azure/container-apps/scale-app)
- [Оптимизиране на разходите за AI модели](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**Навигация в главата:**
- **📚 Начална страница на курса**: [AZD за начинаещи](../../README.md)
- **📖 Текуща глава**: Глава 2 – Разработка с приоритет на AI
- **⬅️ Предишна**: [AI агенти](agents.md)
- **➡️ Следваща**: [Работилница за AI](ai-workshop-lab.md)
- **🚀 Следваща глава**: [Глава 3: Конфигурация](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->