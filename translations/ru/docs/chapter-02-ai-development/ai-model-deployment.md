# Развертывание моделей ИИ с помощью Azure Developer CLI

**Навигация по главам:**
- **📚 Главная курса**: [AZD для начинающих](../../README.md)
- **📖 Текущая глава**: Глава 2 — разработка с приоритетом ИИ
- **⬅️ Назад**: [ИИ-агенты](agents.md)
- **➡️ Далее**: [Практикум по ИИ](ai-workshop-lab.md)
- **🚀 Следующая глава**: [Глава 3: конфигурация](../chapter-03-configuration/configuration.md)

В этом руководстве приведены подробные инструкции по развертыванию моделей ИИ с помощью шаблонов AZD: от выбора модели до шаблонов развертывания в рабочей среде.

> **Проверка выпуска (2026-11-04):** Связанные изменения CLI проверены по `azd` `1.37.2`; доступность моделей, версии и квоты зависят от региона и подписки. `azd deploy --timeout <seconds>` определяет окно развертывания службы, но не гарантирует активацию агента. См. [текущие заметки о выпусках и руководство по миграции ИИ](../chapter-08-production/production-ai-practices.md#recent-release-changes-and-fixes).

> **Обновление моделей (2026-12-10):** В приведенных ниже примерах используются модели GA, проверенные по каталогу,
> а не версии GPT-4.1, которые теперь помечены как `Legacy`. Проверьте жизненный цикл **и** квоты SKU/перед
> каждым развертыванием; не используйте устаревшие, объявленные устаревшими или выведенные из эксплуатации версии. Полный проект без паролей с актуальным клиентом v1 см. в
> образце локального чата
> [образец локального чата](../../examples/azure-openai-chat/README.md).

## Содержание

- [Стратегия выбора модели](#model-selection-strategy)
- [Настройка AZD для моделей ИИ](#azd-configuration-for-ai-models)
- [Шаблоны развертывания](#deployment-patterns)
- [Управление моделями](#model-management)
- [Рекомендации для рабочей среды](#production-considerations)
- [Мониторинг и наблюдаемость](#monitoring-and-observability)

## Стратегия выбора модели

### Модели Azure OpenAI в Microsoft Foundry

Выберите модель, подходящую для вашего сценария:

Объявляйте развертывания моделей в Bicep (ниже), а не в произвольных `services.*.config.AZURE_OPENAI_MODELS` параметрах. AZD не интерпретирует такой параметр как список ресурсов моделей. Путь `project` службы указывает на исходный код приложения, а не на его `infra/` каталог.

В примерах используется `gpt-5.4-mini` версия **`2026-03-17`**, `gpt-6.1-sol` версия
**`2026-09-29`**, и версия встраивания **`1`**. На момент проверки они были указаны как
`GenerallyAvailable` в регионе East US 2. Перед развертыванием проверьте точную версию каждой модели
и SKU развертывания в своем регионе и/учетной записи.

### Планирование емкости моделей

| Тип модели | Сценарий использования | Примерный спрос на токены | Учет затрат |
|------------|----------|---------------------|-------------------|
| gpt-5.4-mini | Чат, вопросы и ответы | 10 000–50 000 TPM | Сравните стоимость и качество на своей рабочей нагрузке |
| gpt-6.1-sol | Сложные задачи | 20 000–100 000 TPM | Оцените прирост качества относительно стоимости токенов |
| text-embedding-3-large | Поиск, RAG | 30 000–120 000 TPM | Учитывайте как загрузку данных, так и трафик запросов |
| Whisper | Преобразование речи в текст | Планируйте емкость с учетом длительности аудио и ограничений запросов | Не применяйте формулу емкости TPM для текстовой модели |

TPM означает количество токенов в минуту. ARM `sku.capacity` использует **единицы, зависящие от/SKU модели**,
а не фактический TPM. Не считайте, что одна единица всегда означает 1 000 TPM для современной модели рассуждений. Проверьте значения TPM на единицу и RPM на единицу в
документации по квотам
[документацию по квотам](https://learn.microsoft.com/azure/ai-foundry/openai/quotas-limits?view=foundry-classic).
Эти диапазоны иллюстрируют спрос и не являются рекомендациями по выбору емкости.

## Настройка AZD для моделей ИИ

### Настройка шаблона Bicep

Создавайте развертывания моделей с помощью шаблонов Bicep:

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

Это пример инфраструктуры разработки в области **группы ресурсов**, а не полноценный шаблон приложения AZD. Учетная запись разрешает доступ к общедоступной сети и требует аутентификацию Entra ID через/RBAC (`Cognitive Services OpenAI User` для вызывающих сторон). Для рабочей среды нужны частная конечная точка, DNS и подключение приложения, описанные в главе 8. Кроме того, AZD необходимы сопоставление параметров основного шаблона/и ресурсы узла приложения; для полного развертывания используйте готовый рабочий пример.

### Переменные среды

Настройте среду приложения:

```bash
# .env configuration
AZURE_OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-5.4-mini
AZURE_OPENAI_EMBED_DEPLOYMENT=text-embedding-3-large
```

Это имена, определяемые приложением; подключите их к конфигурации узла. Для конечной точки Azure OpenAI v1, используемой в приведенной ниже проверке работоспособности, не требуется датированный параметр `api-version` запроса; старым `AzureOpenAI` клиентам он нужен, поэтому ориентируйтесь на поколение API, используемое приложением.

## Шаблоны развертывания

### Шаблон 1: развертывание в одном регионе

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

Подходит для:
- разработки и тестирования
- приложений для одного рынка
- оптимизации затрат

### Шаблон 2: развертывание в нескольких регионах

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

Неуказанные свойства учетной записи/SKU необходимо указать; в приведенном виде этот фрагмент не готов к развертыванию. Разверните модели в каждой учетной записи и реализуйте маршрутизацию/отказоустойчивое переключение и контроль резидентности данных отдельно.

Подходит для:
- глобальных приложений
- требований высокой доступности
- распределения нагрузки

### Шаблон 3: гибридное развертывание

Объедините модели Microsoft Foundry с другими службами ИИ:

В следующих фрагментах предполагается, что имена и `location` указаны в содержащем их шаблоне.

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

## Управление моделями

### Контроль версий

Отслеживайте версии моделей в конфигурации приложения или IaC. Этот JSON — **пример, определяемый приложением**, а не встроенная схема моделей AZD; резервный вариант необходимо реализовать и развернуть явно:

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

### Обновление моделей

Используйте хук AZD для проверки доступности только для чтения, затем обновите IaC и выполните подготовку ресурсов:

```bash
#!/bin/bash
# Illustrative hooks/check-model.sh (requires Azure CLI login and these variables)

echo "Checking model availability..."
az cognitiveservices account list-models \
  --name "$AZURE_OPENAI_ACCOUNT_NAME" \
  --resource-group "$AZURE_RESOURCE_GROUP" \
  --query "[?name=='gpt-5.4-mini' && lifecycleStatus=='GenerallyAvailable']"

```

Запустите `azd up` **вне** хука, чтобы применить изменения инфраструктуры моделей и развернуть код. Никогда не вызывайте `azd deploy` из `predeploy` хука: это рекурсивно запускает тот же хук. `azd deploy --timeout 1800` увеличивает время ожидания развертывания приложения; она не обновляет ресурсы Bicep.

### A/B-тестирование

Приведенный ресурс для примера выбирает имя развертывания и емкость; он создает **одно** развертывание, а не A/B-тест. Для реального эксперимента подготовьте два отдельных ресурса развертывания, направляйте контролируемую долю запросов на каждый из них и сравнивайте качество, задержку и стоимость. Предполагается использование `openAi` из примера учетной записи:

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

## Рекомендации для рабочей среды

### Планирование емкости

Рассчитайте необходимую емкость с учетом особенностей использования:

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

Ожидаемый результат: `Required capacity: 9100 TPM`. Разделите на документированное значение TPM на единицу для выбранного/SKU
, округлите в большую сторону и проверьте RPM и оценку ограничения частоты службы,
включая запрошенный бюджет выходных данных. Эта оценка не гарантирует отсутствия ограничения частоты.

### Настройка автомасштабирования

Настройте автомасштабирование для Container Apps:

**Частичный ресурс:** объедините `template.scale` параметры с полной конфигурацией Container App, указав расположение, управляемую среду, образ контейнера, ресурсы и входящий трафик. Масштабирование реплик не увеличивает квоту модели.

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

### Оптимизация затрат

Настройте контроль затрат:

**Пример ресурса бюджета:** задайте `budgetStartDate` как первый день текущего месяца в формате UTC (например `2026-11-01T00:00:00Z` для этой проверки), а также замените контактный адрес. Дата начала должна соответствовать текущим ограничениям службы. Бюджеты отправляют оповещения с задержкой на основе данных о выставлении счетов, но не останавливают расходы.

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

## Мониторинг и наблюдаемость

### Интеграция с Application Insights

Настройте мониторинг рабочих нагрузок ИИ:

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

Фрагмент ресурса предполагает наличие `applicationInsightsName`, `location`и уже созданного `logAnalyticsWorkspace`. Он разворачивает средства мониторинга, но не инструментирует приложение и не создает пользовательские метрики.

### Пользовательские метрики

Отслеживайте метрики, специфичные для ИИ:

Используйте поддерживаемый [дистрибутив Azure Monitor OpenTelemetry](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python), а не устаревший `applicationinsights` Python SDK. Установите `azure-monitor-opentelemetry`, настройте `APPLICATIONINSIGHTS_CONNECTION_STRING`и инициализируйте один раз при запуске:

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

Здесь показана отправка атрибутов, а не фактическая инструментализация вызовов моделей. Оберните реальный запрос в span, чтобы измерить его длительность; просматривайте `dependencies`/`traces` в Application Insights. Не отправляйте запросы, ответы, ключи или исходные сообщения исключений, содержащие конфиденциальные данные.

### Проверки работоспособности

Настройте мониторинг работоспособности служб ИИ:

Установите `fastapi`, `uvicorn`, `httpx`и `azure-identity`. Задайте конечную точку/и переменные развертывания выше, а вызывающей стороне предоставьте `Cognitive Services OpenAI User`. Эта **проверка готовности** использует плоскость данных Azure OpenAI v1 с Entra ID; при ее выполнении производится оплачиваемый вызов модели. Запустите с помощью `uvicorn health:app` после сохранения файла под именем `health.py`. Используйте отдельную облегчённую проверку работоспособности, ограничивайте частоту/и кэшируйте результаты проверки готовности; не предоставляйте этот маршрут публично без средств контроля доступа.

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

Ожидаемый результат: `GET /health/ai-models` возвращает `200 {"status":"healthy"}` , если настроенное развертывание чата доступно для использования, или `503` без раскрытия подробностей вышестоящей службы. Перечисление развертываний — это операция плоскости управления, а не допустимая проверка работоспособности плоскости данных.

## Дальнейшие шаги

1. **Ознакомьтесь с [руководством по интеграции Microsoft Foundry](microsoft-foundry-integration.md)** для изучения шаблонов интеграции служб
2. **Пройдите [практикум по ИИ](ai-workshop-lab.md)** для получения практического опыта
3. **Внедрите [рекомендации по ИИ для рабочей среды](../chapter-08-production/production-ai-practices.md)** для корпоративных развертываний
4. **Изучите [руководство по устранению неполадок ИИ](../chapter-07-troubleshooting/ai-troubleshooting.md)** для решения распространенных проблем

## Ресурсы

- [Доступность моделей Microsoft Foundry](https://learn.microsoft.com/azure/ai-services/openai/concepts/models)
- [Документация Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/)
- [Масштабирование Container Apps](https://learn.microsoft.com/azure/container-apps/scale-app)
- [Оптимизация затрат на модели ИИ](https://learn.microsoft.com/azure/ai-services/openai/how-to/manage-costs)

---

**Навигация по главам:**
- **📚 Главная курса**: [AZD для начинающих](../../README.md)
- **📖 Текущая глава**: Глава 2 — разработка с приоритетом ИИ
- **⬅️ Назад**: [ИИ-агенты](agents.md)
- **➡️ Далее**: [Практикум по ИИ](ai-workshop-lab.md)
- **🚀 Следующая глава**: [Глава 3: конфигурация](../chapter-03-configuration/configuration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->