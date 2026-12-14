# Розгортання моделей ШІ за допомогою Azure Developer CLI

**Навігація розділом:**
- **📚 Головна сторінка курсу**: [AZD для початківців](../../README.md)
- **📖 Поточний розділ**: Розділ 2 — розробка з пріоритетом ШІ
- **⬅️ Попередній**: [Агенти ШІ](agents.md)
- **➡️ Наступний**: [Лабораторна робота з ШІ](ai-workshop-lab.md)
- **🚀 Наступний розділ**: [Розділ 3: Конфігурація](../chapter-03-configuration/configuration.md)

У цьому посібнику наведено докладні інструкції з розгортання моделей ШІ за допомогою шаблонів AZD — від вибору моделі до шаблонів розгортання у виробничому середовищі.

> **Перевірка випуску (2026-11-04):** Пов’язані зміни CLI перевірено відповідно до `azd` `1.37.2`; доступність моделей, версії та квоти залежать від регіону й підписки. `azd deploy --timeout <seconds>` визначає період розгортання служби, а не гарантує активацію агента. Див. [поточні примітки до випуску та вказівки з міграції ШІ](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

> **Оновлення моделей (2026-12-10):** У наведених нижче прикладах використовуються моделі GA, перевірені за каталогом,
> а не версії GPT-4.1, які тепер позначені як `Legacy`. Перевіряйте життєвий цикл **і** квоту/SKU перед
> кожним розгортанням; не використовуйте застарілі, нерекомендовані та виведені з експлуатації версії. Щоб отримати повний проєкт без пароля та актуальний клієнт v1, скористайтеся
> зразком локального чату
> [зразок локального чату](../../examples/azure-openai-chat/README.md).

## Зміст

- [Стратегія вибору моделі](#model-selection-strategy)
- [Конфігурація моделей ШІ в AZD](#azd-configuration-for-ai-models)
- [Шаблони розгортання](#deployment-patterns)
- [Керування моделями](#model-management)
- [Виробничі аспекти](#production-considerations)
- [Моніторинг і спостережуваність](#monitoring-and-observability)

## Стратегія вибору моделі

### Моделі Azure OpenAI у Microsoft Foundry

Виберіть модель, яка відповідає вашому сценарію використання:

Оголошуйте розгортання моделей у Bicep (нижче), а не в довільних `services.*.config.AZURE_OPENAI_MODELS` параметрах. AZD не інтерпретує такий параметр як список ресурсів моделей. Параметр служби `project` вказує на вихідний код застосунку, а не на його `infra/` каталог.

У прикладах використовуються `gpt-5.4-mini` версія **`2026-03-17`**, `gpt-6.1-sol` версія
**`2026-09-29`**, і версія вбудовування **`1`**. На момент перевірки їх було зазначено як
`GenerallyAvailable` у регіоні East US 2. Перш ніж розгортати, перевірте точну версію кожної моделі
і SKU розгортання у своєму регіоні/та обліковому записі.

### Планування місткості моделей

| Тип моделі | Сценарій використання | Орієнтовне навантаження токенами | Міркування щодо вартості |
|------------|----------|---------------------|-------------------|
| gpt-5.4-mini | Чат, запитання й відповіді | 10 000–50 000 TPM | Порівняйте вартість і якість для свого робочого навантаження |
| gpt-6.1-sol | Складні завдання | 20 000–100 000 TPM | Оцініть приріст якості з урахуванням вартості токенів |
| text-embedding-3-large | Пошук, RAG | 30 000–120 000 TPM | Враховуйте не лише трафік запитів, а й завантаження даних |
| Whisper | Перетворення мовлення на текст | Плануйте з урахуванням тривалості аудіо та обмежень на запити | Не застосовуйте формулу розрахунку місткості TPM для текстової моделі |

TPM означає кількість токенів за хвилину. ARM `sku.capacity` використовує **моделі/одиниці, специфічні для SKU**,
а не фактичні TPM. Не вважайте, що для сучасної моделі міркувань одна одиниця завжди дорівнює 1 000 TPM. Перевірте значення TPM на одиницю та RPM на одиницю за
документацією щодо квот
[документація щодо квот](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic).
Ці діапазони є орієнтовним попитом, а не рекомендаціями щодо розміру ресурсів.

## Конфігурація моделей ШІ в AZD

### Налаштування шаблону Bicep

Створюйте розгортання моделей за допомогою шаблонів Bicep:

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

Це приклад інфраструктури **для розробки з областю дії групи ресурсів**, а не повний шаблон застосунку AZD. Обліковий запис дозволяє доступ через загальнодоступну мережу та вимагає автентифікації Entra ID/за допомогою RBAC (`Cognitive Services OpenAI User` для викликів). Для виробничого середовища потрібні приватна кінцева точка, DNS і підключення застосунку, описані в розділі 8. Також AZD потрібні зіставлення параметрів головного шаблону/і ресурси вузла застосунку; для повного розгортання скористайтеся робочим зразком.

### Змінні середовища

Налаштуйте середовище застосунку:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-5.4-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

Ці назви визначаються застосунком; прив’яжіть їх до конфігурації вузла. Для кінцевої точки Azure OpenAI v1, яку використовує наведена нижче перевірка справності, не потрібен параметр запиту з датою `api-version` ; він потрібен старішим `AzureOpenAI` клієнтам, тому використовуйте покоління API, відповідне вашому застосунку.

## Шаблони розгортання

### Шаблон 1: розгортання в одному регіоні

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

Найкраще підходить для:
- Розробки й тестування
- Застосунків для одного ринку
- Оптимізації витрат

### Шаблон 2: розгортання в кількох регіонах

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

Пропущені властивості облікового запису/SKU потрібно вказати; у такому вигляді цей фрагмент не можна розгорнути. Розгорніть моделі в кожному обліковому записі та окремо реалізуйте маршрутизацію/перемикання після збою та засоби контролю резидентності даних.

Найкраще підходить для:
- Глобальних застосунків
- Вимог високої доступності
- Розподілу навантаження

### Шаблон 3: гібридне розгортання

Поєднуйте моделі Microsoft Foundry з іншими службами ШІ:

У наведених нижче фрагментах передбачається, що назви та `location` надаються в шаблоні, що їх містить.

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

## Керування моделями

### Керування версіями

Відстежуйте версії моделей у конфігурації застосунку або IaC. Цей JSON — **приклад, визначений застосунком**, а не вбудована схема моделей AZD; резервний варіант потрібно явно реалізувати й розгорнути:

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

### Оновлення моделей

Використайте хук AZD для перевірки доступності лише для читання, а потім оновіть IaC і виконайте підготовку ресурсів:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-5.4-mini' && lifecycleStatus=='GenerallyAvailable']"

```

Запустіть `azd up` **поза** хуком, щоб застосувати зміни до інфраструктури моделей і розгорнути код. Ніколи не викликайте `azd deploy` з `predeploy` хука: це рекурсивно запускає той самий хук. `azd deploy --timeout 1800` збільшує час очікування розгортання застосунку; він не оновлює ресурси Bicep.

### Тестування/A/B

Наведений нижче ілюстративний ресурс задає ім’я розгортання та місткість; він створює **одне** розгортання, а не A/B/тест. Для реального експерименту підготуйте два окремі ресурси розгортання, спрямовуйте контрольовану частку запитів до кожного з них і порівнюйте якість, затримку та вартість. Передбачається використання `openAi` з прикладу облікового запису:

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

## Виробничі аспекти

### Планування місткості

Розрахуйте необхідну місткість з урахуванням шаблонів використання:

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

Очікуваний результат: `Required capacity: 9100 TPM`. Розділіть на значення TPM на одиницю/SKU моделі,
задокументоване для вибраної моделі, округліть у більший бік і перевірте RPM та оцінку обмежень швидкості служби,
зокрема з урахуванням запитаного бюджету вихідних токенів. Ця оцінка не гарантує відсутності обмеження швидкості.

### Налаштування автомасштабування

Налаштуйте автомасштабування для Container Apps:

**Частковий ресурс:** об’єднайте ці `template.scale` параметри з повним ресурсом Container App, що містить розташування, кероване середовище, образ контейнера, ресурси та вхідний трафік. Масштабування реплік не збільшує квоту моделі.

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

### Оптимізація витрат

Реалізуйте засоби контролю витрат:

**Ілюстративний ресурс бюджету:** визначте `budgetStartDate` як перший день поточного місяця за UTC (наприклад `2026-11-01T00:00:00Z` для цієї перевірки), і замініть адресу для зв’язку. Дата початку має відповідати поточним обмеженням служби щодо дат. Бюджети надсилають сповіщення із затримкою через обробку даних виставлення рахунків, але не зупиняють витрати.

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

## Моніторинг і спостережуваність

### Інтеграція з Application Insights

Налаштуйте моніторинг робочих навантажень ШІ:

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

У фрагменті ресурсу передбачається наявність `applicationInsightsName`, `location`і наявного `logAnalyticsWorkspace`. Він налаштовує моніторинг, але не інструментує застосунок і не створює спеціальні метрики.

### Спеціальні метрики

Відстежуйте метрики, специфічні для ШІ:

Використовуйте підтримуваний [дистрибутив Azure Monitor OpenTelemetry](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python), а не застарілий `applicationinsights` SDK Python. Установіть `azure-monitor-opentelemetry`, налаштуйте `APPLICATIONINSIGHTS_CONNECTION_STRING`і виконайте ініціалізацію один раз під час запуску:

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

Цей приклад демонструє надсилання атрибутів, а не фактичне інструментування викликів моделі. Обгорніть реальний запит у спан, щоб виміряти його тривалість; перегляньте `dependencies`/`traces` в Application Insights. Не надсилайте запити, відповіді, ключі чи необроблені повідомлення про винятки, що містять конфіденційні дані.

### Перевірки справності

Реалізуйте моніторинг справності служб ШІ:

Установіть `fastapi`, `uvicorn`, `httpx`і `azure-identity`. Задайте кінцеву точку/та змінні розгортання, наведені вище, і надайте виклику `Cognitive Services OpenAI User`. Цей **зонд готовності** використовує площину даних Azure OpenAI v1 з Entra ID; він виконує платний виклик моделі. Запустіть за допомогою `uvicorn health:app` після збереження під назвою `health.py`. Використовуйте окрему легку перевірку працездатності, обмежуйте частоту запитів/кешуйте результати перевірки готовності й не відкривайте цей маршрут загальнодоступно без засобів контролю доступу.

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

Очікується: `GET /health/ai-models` повертає `200 {"status":"healthy"}` якщо налаштоване розгортання чату готове до використання, або `503` без розкриття відомостей про попередній сервіс. Перелік розгортань — це операція площини керування, а не коректна перевірка справності площини даних.

## Наступні кроки

1. **Перегляньте [посібник з інтеграції Microsoft Foundry](microsoft-foundry-integration.md)** щодо шаблонів інтеграції служб
2. **Пройдіть [лабораторну роботу з ШІ](ai-workshop-lab.md)** для практичного досвіду
3. **Упровадьте [практики виробничого застосування ШІ](../chapter-08-production/production-ai-practices.md)** для розгортань у корпоративному середовищі
4. **Ознайомтеся з [посібником з усунення несправностей ШІ](../chapter-07-troubleshooting/ai-troubleshooting.md)** щоб дізнатися про типові проблеми

## Ресурси

- [Доступність моделей Microsoft Foundry](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Документація Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Масштабування Container Apps](https://learn.microsoft.com/azure/container-apps/scale-app)
- [Оптимізація вартості моделей ШІ](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**Навігація розділом:**
- **📚 Головна сторінка курсу**: [AZD для початківців](../../README.md)
- **📖 Поточний розділ**: Розділ 2 — розробка з пріоритетом ШІ
- **⬅️ Попередній**: [Агенти ШІ](agents.md)
- **➡️ Наступний**: [Лабораторна робота з ШІ](ai-workshop-lab.md)
- **🚀 Наступний розділ**: [Розділ 3: Конфігурація](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->