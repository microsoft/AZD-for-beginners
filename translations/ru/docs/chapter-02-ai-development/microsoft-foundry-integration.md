# Интеграция Microsoft Foundry с AZD

**Навигация по главам:**
- **📚 Главная страница курса**: [AZD для начинающих](../../README.md)
- **📖 Текущая глава**: Глава 2 — Разработка с приоритетом ИИ
- **⬅️ Предыдущая глава**: [Глава 1: Ваш первый проект](../chapter-01-foundation/first-project.md)
- **➡️ Далее**: [ИИ-агенты](agents.md)
- **🚀 Следующая глава**: [Глава 3: Конфигурация](../chapter-03-configuration/configuration.md)

## Обзор

В этом руководстве показано, как интегрировать службы Microsoft Foundry с Azure Developer CLI (AZD), чтобы упростить развертывание приложений ИИ. Microsoft Foundry предоставляет комплексную платформу для создания, развертывания и управления приложениями ИИ, а AZD упрощает процесс настройки инфраструктуры и развертывания.

## Что такое Microsoft Foundry?

Microsoft Foundry — это единая платформа Microsoft для разработки ИИ, которая включает:

- **Каталог моделей**: доступ к передовым моделям ИИ
- **Prompt Flow**: визуальный конструктор рабочих процессов ИИ
- **Портал Microsoft Foundry**: интегрированная среда разработки приложений ИИ
- **Варианты развертывания**: несколько вариантов размещения и масштабирования
- **Безопасность и защищенность**: встроенные функции ответственного применения ИИ

## AZD + Microsoft Foundry: вместе лучше

| Возможность | Microsoft Foundry | Преимущество интеграции с AZD |
|---------|-----------------|------------------------|
| **Развертывание моделей** | Ручное развертывание через портал | Автоматизированные, повторяемые развертывания |
| **Инфраструктура** | Настройка проекта и ресурсов | Начните с `azure.yaml`; при необходимости перейдите на Bicep или Terraform |
| **Управление средами** | Ориентация на одну среду | Несколько сред (разработка/тестирование/промышленная эксплуатация) |
| **Интеграция CI/CD** | Службы развертывания и оценки | Повторное использование конфигурации в GitHub Actions или Azure DevOps |
| **Управление затратами** | Базовый мониторинг | Оптимизация затрат для отдельных сред |

## Предварительные требования

- Подписка Azure с соответствующими разрешениями
- Azure Developer CLI версии 1.37.0 или более поздней для рабочего процесса Foundry с общедоступной версией
- Доступ к службам Microsoft Foundry Models
- Базовое знакомство с Microsoft Foundry

> **Обновление Foundry GA (2026-11-09):** Пакет расширений `microsoft.foundry` достиг версии 1.0 и стал общедоступен [5 ноября 2026 г.](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). Описание ниже следует этому объявлению и связанной с ним краткой инструкции Microsoft Learn. Это проверка документации, а не проверка развертывания в реальной среде. Дополнительные функции предварительной версии и расширения, выпускаемые независимо, сохраняют собственный статус выпуска.

**Результаты обучения:** установить общедоступный пакет, просмотреть `azure.yaml` агента, сравнить ответы при локальном запуске и после развертывания, а также объяснить границы оценки, CI/CD и очистки. Пошаговое развертывание агента описано в [руководстве по размещенному агенту](#hosted-agent-walkthrough-ga). Приведенные ниже фрагменты ресурсов охватывают другие варианты интеграции.

## Основные варианты интеграции

**Область применения примеров:** код Bicep ниже содержит иллюстративные фрагменты ресурсов, а не полный шаблон, готовый к развертыванию. В содержащем их шаблоне должны быть определены имена, `location`, ссылки на ресурсы, удостоверения, выходные данные и размещение приложения. Используйте связанный пример в качестве готовой отправной точки. Для примеров Bash требуется выполнить вход через Azure CLI отдельно от `azd auth login`.

### Вариант 1: интеграция Microsoft Foundry Models

**Сценарий использования**: развертывание чат-приложений с моделями Azure OpenAI в Microsoft Foundry

```yaml
# azure.yaml
name: ai-chat-app
services:
  api:
    project: ./api
    host: containerapp
    env:
      AZURE_OPENAI_ENDPOINT: ${AZURE_OPENAI_ENDPOINT}
```

**Инфраструктура (main.bicep):**
```bicep
// Microsoft Foundry Models Account
resource openAIAccount 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: openAIAccountName
  location: location
  kind: 'OpenAI'
  sku: {
    name: 'S0'
  }
  properties: {
    customSubDomainName: openAIAccountName
    disableLocalAuth: true
  }
}

// Deploy GPT model
resource gptDeployment 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAIAccount
  name: 'gpt-4.1-mini'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'gpt-4.1-mini'
      version: '2025-04-14'
    }
  }
  sku: {
    name: 'Standard'
    capacity: 30 // 30,000 TPM for this text-model deployment type
  }
}
```

Вызывающему компоненту требуются подключенное управляемое удостоверение и `Cognitive Services OpenAI User` на уровне учетной записи; отключение ключей не предоставляет доступ. Перед развертыванием проверьте доступность региона/модели/SKU и квоту.

### Вариант 2: интеграция ИИ-поиска и RAG

**Сценарий использования**: развертывание приложений генерации с дополненной выборкой (RAG)

```bicep
// Azure AI Search
resource searchService 'Microsoft.Search/searchServices@2023-11-01' = {
  name: searchServiceName
  location: location
  sku: {
    name: 'basic'
  }
  properties: {
    replicaCount: 1
    partitionCount: 1
    hostingMode: 'default'
  }
}

```

Для этой интеграции нет ресурса ARM `Microsoft.Search/searchServices/dataConnections`. Настройте индекс Search, источник данных, индексатор/набор навыков или векторизатор с помощью поддерживаемых API плоскости данных Search. Если Search вызывает модель эмбеддингов, включите для нее управляемое удостоверение, назначьте соответствующую роль модели и настройте навык эмбеддингов/векторизатор. См. раздел [интегрированная векторизация](https://learn.microsoft.com/azure/search/vector-search-integrated-vectorization).

### Вариант 3: интеграция Document Intelligence

**Сценарий использования**: рабочие процессы обработки и анализа документов

```bicep
// Document Intelligence service
resource documentIntelligence 'Microsoft.CognitiveServices/accounts@2023-05-01' = {
  name: documentIntelligenceName
  location: location
  kind: 'FormRecognizer'
  sku: {
    name: 'S0'
  }
  properties: {
    customSubDomainName: documentIntelligenceName
  }
}

// Storage for document processing
resource storageAccount 'Microsoft.Storage/storageAccounts@2023-01-01' = {
  name: storageAccountName
  location: location
  sku: {
    name: 'Standard_LRS'
  }
  kind: 'StorageV2'
  properties: {
    accessTier: 'Hot'
    allowBlobPublicAccess: false
  }
}
```

## 🔧 Варианты конфигурации

### Настройка переменных среды

За исключением документированных параметров AZD, таких как `AZURE_LOCATION`, это **имена входных параметров пользовательского шаблона**. Они не оказывают никакого эффекта, если шаблон/приложение не использует их через сопоставление параметров и переменных среды узла. Для `azure-search-openai-demo` вместо этого используйте его фактические имена, например `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY` и `AZURE_SEARCH_SERVICE_SKU`. Емкость модели — это не SKU учетной записи.

**Конфигурация для промышленной эксплуатации:**
```bash
# Core AI services
azd env set AZURE_OPENAI_ENDPOINT "https://your-openai.openai.azure.com/"
azd env set AZURE_SEARCH_ENDPOINT "https://your-search.search.windows.net"
azd env set AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT "https://your-formrec.cognitiveservices.azure.com/"

# Model configurations
azd env set AZURE_OPENAI_MODEL "gpt-4.1-mini"
azd env set AZURE_OPENAI_EMBEDDING_MODEL "text-embedding-3-large"

# Performance settings
azd env set AZURE_OPENAI_CAPACITY 30
azd env set AZURE_SEARCH_SKU "standard"
```

**Конфигурация для разработки:**
```bash
# Cost-optimized settings for development
azd env set AZURE_OPENAI_CAPACITY 10
azd env set AZURE_SEARCH_SKU "basic"
azd env set AZURE_DOCUMENT_INTELLIGENCE_SKU "F0"  # Free tier
```

### Безопасная конфигурация с Key Vault

Предпочтительно использовать Entra ID с отключенной локальной проверкой подлинности по ключу. Следующий вариант — только **устаревшая альтернатива с проверкой подлинности по ключу** для приложений, которым нужны ключи: для него требуется учетная запись с включенной проверкой подлинности по ключу, подключенное к узлу удостоверение приложения, а также работающее подключение к Key Vault и сеть. Не сочетайте получение ключа с `disableLocalAuth: true`, рассчитывая, что вызовы с использованием ключа будут работать.

```bicep
// Key Vault for secrets
resource keyVault 'Microsoft.KeyVault/vaults@2023-02-01' = {
  name: keyVaultName
  location: location
  properties: {
    tenantId: tenant().tenantId
    enableRbacAuthorization: false // This fragment deliberately uses access policies
    sku: {
      family: 'A'
      name: 'standard'
    }
    accessPolicies: [
      {
        tenantId: tenant().tenantId
        objectId: webAppIdentity.properties.principalId
        permissions: {
          secrets: ['get']
        }
      }
    ]
  }
}

// Store OpenAI key securely
resource openAIKeySecret 'Microsoft.KeyVault/vaults/secrets@2023-02-01' = {
  parent: keyVault
  name: 'openai-api-key'
  properties: {
    value: openAIAccount.listKeys().key1
  }
}
```

## Рабочие процессы развертывания

### Расширения AZD для Foundry

Для рабочего процесса с общедоступной версией установите пакет `microsoft.foundry`, а не собирайте основные расширения по одному:

```bash
# Check the core CLI, then sign in and install the GA bundle
azd version
azd auth login
azd ext install microsoft.foundry

# Verify installation and update the bundle when needed
azd ext list --installed
azd ext upgrade microsoft.foundry
```

Пакет устанавливает агенты, подключения, инспектор, проекты, процедуры, навыки и наборы инструментов. Он не добавляет группу команд `microsoft.foundry`. Расширения для оценки, наборов данных, тонкой настройки и пользовательских моделей устанавливаются отдельно при необходимости. См. [справочник по пакетированию расширений](https://learn.microsoft.com/azure/foundry/agents/how-to/install-cli-foundry-extensions).

### Пошаговое руководство по размещенному агенту (GA)

**Размещенный агент** запускает ваш код агента на вычислительных ресурсах, управляемых Foundry. В этом упражнении используется исходный пример базового API Responses из Python Agent Framework, а не фрагменты классического SDK Agent Service из других уроков.

#### 1. Подготовка и инициализация

Используйте пустой каталог вне рабочей копии курса. Установите Python 3.13 или новее и актуальную [версию uv](https://docs.astral.sh/uv/getting-started/installation/). Для автономных установок uv можно использовать `uv self update`. Перед созданием ресурсов проверьте [разрешения для размещенного агента](https://learn.microsoft.com/azure/foundry/agents/concepts/hosted-agent-permissions), доступность модели и квоту в своей подписке и регионе. За использование ресурсов Azure и локальные вызовы модели взимается плата.

Выполните `azd auth login` и установку пакета, описанные выше. В примере локального кода используется `DefaultAzureCredential`; если вы используете учетные данные Azure CLI, войдите с помощью `az login` под той же учетной записью и в том же клиенте, что и для AZD. Вход в AZD сам по себе не означает вход в Azure CLI.

Выполните эту однострочную команду в Bash или PowerShell:

```text
azd ai agent init --template https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml --deploy-mode code --src .
```

Выберите новый или существующий проект Foundry, а также нужные подписку и регион. Чтобы повторно использовать развертывание модели, добавьте `--model-deployment <existing-deployment-name>` в команду инициализации **до ее выполнения** и выберите существующий проект. Для выполнения оставшихся команд оставайтесь в каталоге, содержащем созданный файл `azure.yaml`.

#### 2. Проверка определения развертывания

Откройте `azure.yaml` и найдите в [исходном примере](https://github.com/microsoft-foundry/foundry-samples/blob/main/samples/python/hosted-agents/agent-framework/responses/01-basic/azure.yaml) следующие параметры:

| Параметр | Что проверить |
|---------|---------------|
| `host: azure.ai.project` и `deployments` | Нужные проект Foundry и имя модели, версия, SKU развертывания и емкость |
| `host: azure.ai.agent` и `project` | Размещенный агент и каталог с его исходным кодом |
| `codeConfiguration` | Среда выполнения Python и точка входа; в рассмотренном примере используются `python_3_13` и `main.py` |
| `uses` | Зависимость от службы проекта Foundry |
| `container.resources` | Выделение ЦП и памяти, хотя сборка кода выполняется удаленно |
| `env` | Сопоставление развертывания модели и `PYTHONNOUSERSITE: "1"` для отключения загрузки пакетов с сайта пользователя |
| `infra.provider` | `microsoft.foundry`, который создает необходимую инфраструктуру |

Зафиксируйте проверенные `azure.yaml` и код агента вместе. Для начала не требуется писать инфраструктуру вручную; если понадобятся редактируемые файлы подготовки ресурсов, следуйте инструкциям по [экспорту инфраструктуры](https://learn.microsoft.com/azure/foundry/agents/concepts/cli-infrastructure) в Bicep или Terraform и продолжайте использовать `azd provision`. Не фиксируйте учетные данные или состояние среды `.azure/`.

#### 3. Подготовка ресурсов и локальное тестирование

```bash
azd provision
azd ai agent run
```

Подготовка ресурсов может создавать отсутствующие развертывания моделей **даже в повторно используемом проекте**. Просмотрите запросы по моделям и выберите доступный тип сетевого развертывания, например Global Standard или Data Zone Standard; доступность квоты и региональной поддержки может различаться.

При локальном запуске подготавливаются зависимости и открывается **Agent Inspector**, где можно проверять запросы, ответы и действия инструментов/модели. Не закрывайте его и откройте второй терминал в том же каталоге проекта:

```bash
azd ai agent invoke --local "Explain one benefit of keeping agent deployment settings with application code."
```

**Контрольная точка:** убедитесь, что получаете уместный ответ и можете просмотреть связанные с ним действия при локальном запуске. При локальном выполнении по-прежнему вызывается развернутая в Azure модель; это не автономный и не бесплатный тест. Используйте синтетические запросы и не допускайте раскрытия секретов или конфиденциальных данных в выводе инспектора.

#### 4. Развертывание и сравнение

По завершении остановите локальный запуск, нажав Ctrl+C. Перед удаленным вызовом настройте или проверьте [подключение Application Insights к проекту и разрешение на чтение трассировок](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources#connect-application-insights-for-agent-tracing).

```bash
azd deploy
azd ai agent invoke "Explain one benefit of keeping agent deployment settings with application code."
```

В режиме развертывания кода AZD загружает исходный код для удаленной сборки в Foundry; для этого пути локальная сборка контейнера не требуется. В выходных данных развертывания приводятся ссылки на площадку для тестирования и конечную точку. Убедитесь, что развернутый агент отвечает, а его облачная трассировка доступна; события локального инспектора сами по себе не подтверждают работу облачной трассировки.

Для последующих изменений просмотрите поддерживаемые параметры размещенного агента с помощью `azd deploy --preview`. Просматривайте поток журналов с помощью `azd ai agent monitor --follow` или диагностируйте проблемы настройки и доступа с помощью `azd ai agent doctor`. Предварительный просмотр развертывания не заменяет полную проверку инфраструктуры и безопасности.

#### 5. Добавление повторяемой проверки качества

Установите независимо выпускаемое расширение для оценки, затем создайте черновики тестовых ресурсов:

```bash
azd ext install azure.ai.evaluations
azd ai eval generate
```

Опишите предполагаемое поведение агента и выберите **Набор данных и средство оценки**, затем **Turn**. Проверьте и отредактируйте созданные тестовые примеры и критерии оценивания, в том числе пример вопроса без подтвержденного ответа, прежде чем настраивать оценку:

```bash
azd ai eval init --name quality
```

Выберите проверенные набор данных и критерии оценивания и подтвердите развертывание модели-судьи. Проверьте `evals/azure.eval.yaml` и ссылку на службу оценки в `azure.yaml`, затем зарегистрируйте ресурсы и запустите оценку:

```bash
azd up
azd ai eval run start --eval quality
```

Проверьте оценки, а также случаи с ошибками или сбоями; завершение оценки не означает автоматического прохождения проверки качества. Создание и оценивание также приводят к расходам на модели. Зафиксируйте конфигурацию без секретов, наборы данных и критерии оценивания, чтобы участники команды могли сравнивать изменения. `azd ai agent optimize` позволяет использовать совместимую оценку в качестве базовой, но перед явным развертыванием проверьте кандидатов. Инструкции для старых проектов и CI см. в разделе [контроль качества и миграция](../chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).

#### 6. Повторное использование рабочего процесса в CI/CD

После успешного выполнения `azd up` запустите `azd pipeline config` и проверьте созданный рабочий процесс GitHub Actions или Azure DevOps. Установите на среду выполнения `microsoft.foundry`, а также `azure.ai.evaluations`, если запускаете оценку. Сохраните созданные настройки извлечения репозитория, входа и среды; одной установки недостаточно для аутентификации конвейера.

Используйте отдельную среду AZD для каждого этапа, предоставьте удостоверению конвейера необходимые разрешения на ресурсы и Foundry, а учетные данные храните в секретах конвейера или используйте федеративное удостоверение. Зафиксируйте ресурсы оценки и убедитесь, что удостоверение может получать доступ к указанным наборам данных и средствам оценки. См. [пример конвейера курса](../chapter-08-production/production-ai-practices.md#cicd-pipeline-configuration) и [руководство по CI/CD для Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/set-up-ci-cd-cli).

#### 7. Осознанная очистка

Для **нового проекта, созданного этой средой**, проверьте ресурсы, перечисленные командой `azd down`, прежде чем подтвердить действие: она удаляет группу ресурсов и все, что в ней находится.

Для **повторно используемого проекта** команда `azd down` оставляет проект, размещенный агент и другие ресурсы. Удаляйте только ненужные ресурсы, которыми владеете, следуя [инструкциям по очистке из краткого руководства](https://learn.microsoft.com/azure/foundry/agents/quickstarts/quickstart-hosted-agent?pivots=azd#clean-up-resources); не удаляйте общую группу ресурсов для очистки одного упражнения.

**Проверка выполнения:** объясните, какие параметры управляют поведением при локальном запуске и в облаке, покажите ответы локального и развернутого агента, просмотрите результат оценки и определите, какие ресурсы останутся после очистки.

### Необязательно: создание каркаса с помощью Microsoft Foundry Skill

Установите [Microsoft Foundry Skill](https://learn.microsoft.com/azure/foundry/how-to/develop/use-microsoft-foundry-skill) для используемой платформы агента программирования и откройте отдельную пустую папку. Попросите его создать каркас базового примера API Responses из Python Agent Framework в режиме развертывания кода, объяснить созданный `azure.yaml` и предложить подписку, регион, проект и развертывание модели. Требуйте подтверждения **до создания ресурсов Azure**, запросите локальный тест и остановите процесс до развертывания. Проверьте результат и переходите к описанным выше шагам развертывания, только когда будете готовы.

Для существующих проектов `--template`/`-t` заменяет устаревшее написание `--manifest`/`-m`; изменение флага не переносит устаревшие манифесты или вложенную конфигурацию агента. См. [справочник по AI CLI](../chapter-08-production/production-ai-practices.md#initializing-agent-projects-with-azd-ai-agent-init).

### Развертывание одной командой

```bash
# Deploy everything with one command
azd up

# Or deploy incrementally
azd provision  # Infrastructure only
azd deploy     # Application only

# For long-running AI app deployments in azd 1.23.11+
azd deploy --timeout 1800
```

### Развертывания для разных сред

```bash
# Development environment
azd env new development
azd env set AZURE_LOCATION eastus
azd env set ENVIRONMENT_TYPE dev
azd up

# Production environment
azd env new production
azd env set AZURE_LOCATION westus2
azd env set ENVIRONMENT_TYPE prod
azd env set AZURE_OPENAI_CAPACITY 100
azd up
```

## Мониторинг и наблюдаемость

### Интеграция с Application Insights

```bicep
// Application Insights for AI application monitoring
resource applicationInsights 'Microsoft.Insights/components@2020-02-02' = {
  name: applicationInsightsName
  location: location
  kind: 'web'
  properties: {
    Application_Type: 'web'
    WorkspaceResourceId: logAnalyticsWorkspace.id
  }
}

// Custom metrics for AI operations
```

Это создает ресурс Insights, но не инструментарий телеметрии. Когда приложение начнет отправлять исходящие спаны вызовов моделей, выполните этот иллюстративный запрос в журналах Application Insights (адаптируйте фильтр к фактическим именам ваших спанов):

```kusto
dependencies
| where target contains "openai"
| summarize RequestCount = count(), AvgDuration = avg(duration),
    SuccessRate = countif(success == true) * 100.0 / count()
  by bin(timestamp, 5m)
```

### Мониторинг затрат

```bicep
// Supply the first day of the current UTC month, e.g. 2026-11-01T00:00:00Z.
param budgetStartDate string

// Budget alert for AI services
resource budget 'Microsoft.Consumption/budgets@2024-08-01' = {
  name: 'ai-services-budget'
  properties: {
    timePeriod: {
      startDate: budgetStartDate
    }
    timeGrain: 'Monthly'
    amount: 500
    category: 'Cost'
    notifications: {
      notification1: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 80
        contactEmails: [
          'admin@company.com'
        ]
      }
    }
  }
}
```

Укажите действительного получателя и проверьте разрешения на область выставления счетов. Бюджет отправляет оповещения, но не ограничивает расходы.

## 🔐 Рекомендации по безопасности

### Настройка управляемой идентификации

```bicep
// Managed identity for the web application
resource webAppIdentity 'Microsoft.ManagedIdentity/userAssignedIdentities@2023-01-31' = {
  name: '${appName}-identity'
  location: location
}

// Assign OpenAI User role
resource openAIRoleAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  scope: openAIAccount
  name: guid(openAIAccount.id, webAppIdentity.id, 'Cognitive Services OpenAI User')
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '5e0bd9bd-7b93-4f28-af87-19fc36ad61bd')
    principalId: webAppIdentity.properties.principalId
    principalType: 'ServicePrincipal'
  }
}
```

### Сетевая безопасность

Для этого фрагмента конечной точки также требуются зона/группа частной DNS, связи с виртуальной сетью, подключение приложения к виртуальной сети и явная политика публичного доступа. Одно лишь создание частной конечной точки не отключает публичный доступ.

```bicep
// Private endpoints for AI services
resource openAIPrivateEndpoint 'Microsoft.Network/privateEndpoints@2023-04-01' = {
  name: '${openAIAccountName}-pe'
  location: location
  properties: {
    subnet: {
      id: virtualNetwork.properties.subnets[0].id
    }
    privateLinkServiceConnections: [
      {
        name: 'openai-connection'
        properties: {
          privateLinkServiceId: openAIAccount.id
          groupIds: ['account']
        }
      }
    ]
  }
}
```

## Оптимизация производительности

### Стратегии кэширования

```yaml
# azure.yaml - Redis cache integration
services:
  api:
    project: ./api
    host: containerapp
    env:
      REDIS_CONNECTION_STRING: ${REDIS_CONNECTION_STRING}
      CACHE_TTL: "3600"
```

```bicep
// Existing Azure Cache for Redis example; use Azure Managed Redis for new designs.
resource redisCache 'Microsoft.Cache/redis@2023-04-01' = {
  name: redisCacheName
  location: location
  properties: {
    sku: {
      name: 'Basic'
      family: 'C'
      capacity: 1
    }
    enableNonSslPort: false
    minimumTlsVersion: '1.2'
  }
}
```

Azure Cache for Redis Basic/Standard/Premium [выводится из эксплуатации](https://learn.microsoft.com/azure/azure-cache-for-redis/retirement-faq); для новых развертываний используйте Azure Managed Redis и следуйте актуальным рекомендациям по шаблонам и аутентификации. Ограничивайте область действия кэшированных ответов ИИ с учетом авторизации, модели/инструкций и версии данных, задавая срок действия; никогда не предоставляйте общий доступ к личным ответам, используя только текст запроса.

### Настройка автоматического масштабирования

**Частичный ресурс:** объедините эти параметры масштабирования и входящего трафика с полным Container App, содержащим управляемую среду, образ контейнера и ограничения ресурсов. Увеличение числа реплик не повышает квоту модели.

```bicep
// Container App with auto-scaling
resource containerApp 'Microsoft.App/containerApps@2023-05-01' = {
  name: containerAppName
  location: location
  properties: {
    configuration: {
      ingress: {
        external: true
        targetPort: 8000
      }
    }
    template: {
      scale: {
        minReplicas: 1
        maxReplicas: 10
        rules: [
          {
            name: 'http-scaling'
            http: {
              metadata: {
                concurrentRequests: '30'
              }
            }
          }
        ]
      }
    }
  }
}
```

## Устранение распространенных проблем

### Проблема 1: превышена квота OpenAI

**Симптомы:**
- Развертывание завершается ошибкой квоты
- Ошибки 429 в журналах приложения

**Решения:**
```bash
# Check current quota usage
az cognitiveservices usage list --location eastus

# Try a different region in a NEW disposable environment, not by moving resources
azd env new quota-region-test
azd env set AZURE_LOCATION westus2
azd up

# Alternative: select the ORIGINAL environment before reducing its capacity
# azd env select <original-environment>
azd env set AZURE_OPENAI_CAPACITY 10
azd provision
```

Переменная емкости выше применяется только в пользовательском шаблоне, который настроен на ее использование. Для примера RAG используйте `AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY`. Не меняйте `AZURE_LOCATION`, чтобы переместить существующие ресурсы на месте; создайте отдельную среду для нового региона и спланируйте миграцию/очистку.

### Проблема 2: сбои аутентификации

**Симптомы:**
- Ошибки 401/403 при вызове служб ИИ
- Сообщения «Доступ запрещен»

**Решения:**
```bash
# Verify role assignments
az role assignment list --scope /subscriptions/YOUR_SUB/resourceGroups/YOUR_RG

# Check managed identity configuration
az containerapp identity show --name YOUR_APP --resource-group YOUR_RG

# Validate Key Vault access
az keyvault secret show --vault-name YOUR_KV --name openai-api-key --query id -o tsv
```

### Проблема 3: проблемы с развертыванием моделей

**Симптомы:**
- Модели недоступны в развертывании
- Сбои определенных версий моделей

**Решения:**
```bash
# List available models by region
az cognitiveservices model list --location eastus

# Update model version in bicep template
# Check model capacity requirements
```

## Примеры шаблонов

Это альтернативные варианты, а не последовательность команд. Начинайте каждый вариант в отдельном пустом каталоге. Явное назначение `.` позволяет выполнять инициализацию в текущем каталоге; в противном случае текущая версия AZD может создать дочерний каталог с именем шаблона, не меняя рабочий каталог оболочки.

### Приложение чата RAG (Python)

**Репозиторий**: [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo)

**Службы**: Azure OpenAI + Azure AI Search + Azure Container Apps + Azure Blob Storage

**Описание**: Эталонное приложение чата RAG для вопросов по вашим документам с поиском с помощью Azure AI Search. Перед использованием ознакомьтесь с поддерживаемыми моделями текущего примера, дополнительными функциями, рекомендациями по затратам и усилению защиты для эксплуатации; развертывание примера не делает приложение готовым к эксплуатации.

**Быстрый старт**:
```bash
azd init --template azure-search-openai-demo .
azd up
```

### Приложение чата RAG (.NET)

**Репозиторий**: [azure-search-openai-demo-csharp](https://github.com/Azure-Samples/azure-search-openai-demo-csharp)

**Службы**: Azure OpenAI + Azure AI Search + Azure Container Apps + Semantic Kernel

**Описание**: Эквивалент примера чата RAG на Python для .NET/C#. Создано с использованием ASP.NET Core Minimal API и интерфейса на Blazor WebAssembly. Включает голосовой чат, поддержку зрения GPT-4o-mini и дополнительный настольный/мобильный клиент .NET MAUI Blazor Hybrid.

**Быстрый старт**:
```bash
azd init --template azure-search-openai-demo-csharp .
azd up
```

### Приложение чата RAG (Java)

**Репозиторий**: [azure-search-openai-demo-java](https://github.com/Azure-Samples/azure-search-openai-demo-java)

**Службы**: Azure OpenAI + Azure AI Search + Azure Container Apps / AKS + Langchain4J + Azure Cosmos DB

**Описание**: Версия примера чата RAG на Java, использующая Langchain4J для оркестрации ИИ. Поддерживает микросервисную событийно-управляемую архитектуру, несколько стратегий поиска (текстовый, векторный, гибридный), загрузку документов с помощью Azure Document Intelligence и развертывание в Azure Container Apps или Azure Kubernetes Service.

**Быстрый старт**:
```bash
azd init --template azure-search-openai-demo-java .
azd up
```

### Корпоративный помощник для розничной торговли на Microsoft Foundry

**Репозиторий**: [contoso-chat](https://github.com/Azure-Samples/contoso-chat)

**Службы**: Azure OpenAI + Microsoft Foundry + Prompty + Azure AI Search + Azure Container Apps + Azure Cosmos DB

**Описание**: Сквозной помощник RAG для розничной торговли с использованием Microsoft Foundry и Prompty. Чат-бот розничной компании Contoso Outdoor формирует ответы на основе каталога товаров и данных о заказах клиентов. Демонстрирует полный рабочий процесс GenAIOps — прототипирование с Prompty, оценку с помощью оценщиков на основе ИИ и развертывание через AZD в Container Apps.

**Быстрый старт**:
```bash
azd init --template contoso-chat .
azd up
```

### Приложение для творческого письма с несколькими агентами

**Репозиторий**: [contoso-creative-writer](https://github.com/Azure-Samples/contoso-creative-writer)

**Службы**: Azure OpenAI + Azure AI Agent Service + Bing Grounding + Azure AI Search + Azure Container Apps

**Описание**: Пример с несколькими агентами, демонстрирующий оркестрацию ИИ-агентов с помощью Prompty. Используются исследовательский агент (Bing Grounding в Azure AI Agent Service), агент по продуктам (Azure AI Search), автор и редактор, которые совместно создают хорошо проработанные статьи. Включает CI/CD с оценкой в GitHub Actions.

**Быстрый старт**:
```bash
azd init --template contoso-creative-writer .
azd up
```

### Бессерверный чат RAG (JavaScript/TypeScript)

**Репозиторий**: [serverless-chat-langchainjs](https://github.com/Azure-Samples/serverless-chat-langchainjs)

**Службы**: Azure OpenAI + Azure Functions + Azure Static Web Apps + Azure Cosmos DB for NoSQL + LangChain.js

**Описание**: Полностью бессерверный чат-бот RAG с использованием LangChain.js, Azure Functions для API и Azure Static Web Apps для размещения. Azure Cosmos DB используется и как векторное хранилище, и как база данных истории чата. Поддерживает локальную разработку с Ollama для тестирования без затрат.

**Быстрый старт**:
```bash
azd init --template serverless-chat-langchainjs .
azd up
```

### Ускоритель решения «Чат с вашими данными»

**Репозиторий**: [chat-with-your-data-solution-accelerator](https://github.com/Azure-Samples/chat-with-your-data-solution-accelerator)

**Службы**: Microsoft Foundry + Azure Container Apps (веб-приложение/API/прием данных) + Azure AI Search с Cosmos DB или PostgreSQL с pgvector

**Описание**: Ускоритель чата с привязкой к документам и цитатами. В текущем примере на Container Apps размещены интерфейс React, серверная часть FastAPI и рабочий процесс приема данных Functions; доступны варианты оркестрации Agent Framework и LangGraph. Параметры базы данных и поиска выбираются при развертывании. Это отправная точка, а не готовая к использованию производственная система; не следует считать, что устаревшие варианты с App Service, Semantic Kernel или Prompt Flow описывают текущую конфигурацию по умолчанию.

**Быстрый старт**:
```bash
azd init --template chat-with-your-data-solution-accelerator .
azd up
```

### ИИ-агенты для путешествий — оркестрация нескольких агентов с MCP

**Репозиторий**: [azure-ai-travel-agents](https://github.com/Azure-Samples/azure-ai-travel-agents)

**Службы**: Azure OpenAI + Microsoft Foundry + Azure Container Apps + MCP-серверы (.NET, Python, Java, TypeScript)

**Описание**: Эталонное приложение для оркестрации нескольких ИИ-агентов с использованием трех платформ (LangChain.js, LlamaIndex.TS и Microsoft Agent Framework). Включает MCP-серверы (Model Context Protocol) на четырех языках, развернутые как бессерверные Azure Container Apps с мониторингом OpenTelemetry.

**Быстрый старт**:
```bash
azd init --template azure-ai-travel-agents .
azd up
```

> **Просмотрите другие шаблоны**: посетите [галерею шаблонов Awesome AZD AI](https://azure.github.io/awesome-azd/?tags=ai), чтобы найти доступные шаблоны для разных языков и сценариев. Каждый пример по ссылке — внешний репозиторий, а не локальный пример из этого курса; перед развертыванием изучите его актуальные предварительные требования и рекомендации для эксплуатации.

## Дальнейшие шаги

1. **Попробуйте примеры**: начните с готового шаблона, соответствующего вашему сценарию
2. **Настройте под свои нужды**: измените инфраструктуру и код приложения
3. **Добавьте мониторинг**: реализуйте комплексную наблюдаемость
4. **Оптимизируйте затраты**: настройте параметры с учетом бюджета
5. **Защитите развертывание**: реализуйте корпоративные шаблоны безопасности
6. **Масштабируйте для эксплуатации**: добавьте функции для нескольких регионов и высокой доступности

## 🎯 Практические упражнения

### Упражнение 1: развертывание приложения чата с моделями Microsoft Foundry (30 минут)
**Цель**: развернуть и протестировать эталонное приложение чата с ИИ

```bash
# Initialize template
mkdir ai-chat-demo && cd ai-chat-demo
azd init --template azure-search-openai-demo .

# Set environment variables
azd env set AZURE_LOCATION eastus2
azd env set AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY 30

# Deploy
azd up

# Test the application
azd show
# Open the web endpoint shown; do not assume a service name/JSON shape.

# Monitor AI operations
azd monitor

# Review the listed resources and confirm cleanup
azd down
```

**Критерии успеха:**
- [ ] Развертывание завершается без ошибок квоты
- [ ] Интерфейс чата доступен в браузере
- [ ] Можно задавать вопросы и получать ответы на основе ИИ
- [ ] Application Insights отображает данные телеметрии
- [ ] Ресурсы успешно очищены

**Стоимость:** Перед развертыванием изучите актуальное руководство по затратам для примера и выбранные SKU. Выставление счетов продолжается до удаления ресурсов; фиксированная оценка на 30 минут не применима ко всем конфигурациям.

### Упражнение 2: настройка развертывания нескольких моделей (45 минут)
**Цель**: развернуть несколько моделей ИИ с разными конфигурациями

**Исходные данные:** существующая учетная запись Azure OpenAI и модуль группы ресурсов AZD, который может вызвать этот файл. Создайте с помощью редактора файл `infra/ai-models.bicep` со следующим содержимым. Он не развертывается автоматически только потому, что находится в `infra/`.

```bicep
param openAiAccountName string

resource openAi 'Microsoft.CognitiveServices/accounts@2023-05-01' existing = {
  name: openAiAccountName
}

// gpt-4.1-mini for general chat
resource gpt4omini 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAi
  name: 'gpt-4.1-mini'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'gpt-4.1-mini'
      version: '2025-04-14'
    }
  }
  sku: {
    name: 'Standard'
    capacity: 30
  }
}

// Text embedding for search
resource embedding 'Microsoft.CognitiveServices/accounts/deployments@2023-05-01' = {
  parent: openAi
  name: 'text-embedding-3-large'
  properties: {
    model: {
      format: 'OpenAI'
      name: 'text-embedding-3-large'
      version: '1'
    }
  }
  sku: {
    name: 'Standard'
    capacity: 50
  }
  dependsOn: [gpt4omini]
}
```

Из модуля с областью действия группы ресурсов, которому принадлежит учетная запись, добавьте вызов модуля (замените имя символа фактическим именем своей учетной записи):

```bicep
module additionalModels 'ai-models.bicep' = {
  name: 'additional-models'
  params: {
    openAiAccountName: openAIAccount.name
  }
}
```

Не объявляйте одни и те же развертывания в обоих модулях. Если точка входа AZD имеет область действия подписки, вызовите этот модуль из дочернего модуля с областью действия группы ресурсов и скорректируйте относительный путь. Соберите содержащий его модуль с помощью `az bicep build --file <path-to-containing-module>`, затем:

```bash
azd provision
az cognitiveservices account deployment list \
  --name YOUR_OPENAI_ACCOUNT --resource-group YOUR_RG \
  --query "[].{deployment:name,model:properties.model.name,version:properties.model.version,capacity:sku.capacity}" -o table
```

**Критерии успеха:**
- [ ] Несколько моделей успешно развернуты
- [ ] Применены различные параметры емкости
- [ ] Модели доступны через API
- [ ] Можно вызывать обе модели из приложения

### Упражнение 3: настройка мониторинга затрат (20 минут)
**Цель**: настроить оповещения о бюджете и отслеживание затрат

**Исходные данные:** описанный выше шаблон бюджета и модуль инфраструктуры с областью действия группы ресурсов. Добавьте этот ресурс с помощью редактора; передайте `budgetStartDate` из сопоставления параметров (не дублируйте параметр, если он уже объявлен). Замените адрес получателя и убедитесь, что у вас есть разрешение на запись бюджета.

```bicep
param budgetStartDate string
resource budget 'Microsoft.Consumption/budgets@2024-08-01' = {
  name: 'ai-monthly-budget'
  properties: {
    timePeriod: {
      startDate: budgetStartDate
    }
    timeGrain: 'Monthly'
    amount: 200
    category: 'Cost'
    notifications: {
      notification1: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 80
        contactEmails: ['your-email@example.com']
      }
      notification2: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 100
        contactEmails: ['your-email@example.com']
      }
    }
  }
}
```

```bash
# Deploy budget alert
azd provision

# Verify the budget at its resource-group scope
az rest --method get \
  --url "https://management.azure.com/subscriptions/YOUR_SUB/resourceGroups/YOUR_RG/providers/Microsoft.Consumption/budgets/ai-monthly-budget?api-version=2024-08-01"
```

Ожидаемый результат: ответ содержит `amount: 200`, оба пороговых значения и адрес получателя. Проверьте фактические расходы в Cost Management на портале; данные о затратах поступают с задержкой, и во время короткого упражнения оповещение может не сработать.

**Критерии успеха:**
- [ ] Оповещение о бюджете создано в Azure
- [ ] Настроены уведомления по электронной почте
- [ ] Можно просматривать данные о затратах на портале Azure
- [ ] Пороговые значения бюджета заданы правильно

## 💡 Часто задаваемые вопросы

<details>
<summary><strong>Как сократить затраты на модели Microsoft Foundry во время разработки?</strong></summary>

1. **Проверьте цены**: для моделей Azure OpenAI не существует универсального бесплатного ежемесячного лимита в 50 000 токенов
2. **Выберите подходящую емкость**: емкость `10` обычно соответствует 10 000 TPM для этих текстовых моделей Standard, а не 10 TPM. Снижение этого ограничения частоты не уменьшает цену за токен
3. **Используйте azd down**: удаляйте временные ресурсы, когда не занимаетесь активной разработкой (это не освобождение ресурсов)
4. **Кэшируйте ответы**: реализуйте кэш Redis для повторяющихся запросов
5. **Используйте разработку промптов**: сокращайте расход токенов с помощью эффективных промптов

```bash
# Development configuration
azd env set AZURE_OPENAI_CHATGPT_DEPLOYMENT_CAPACITY 10
azd provision
# Caching requires application code and infrastructure; no universal AZD toggle.
```
</details>

<details>
<summary><strong>В чем разница между моделями Microsoft Foundry и API OpenAI?</strong></summary>

**Модели Microsoft Foundry**:
- Корпоративная безопасность и соответствие требованиям
- Интеграция с частной сетью
- Гарантии SLA
- Аутентификация с управляемой идентификацией
- Доступны более высокие квоты

**API OpenAI**: отдельное предложение поставщика/API со своими доступностью моделей, ценами, аутентификацией и вариантами корпоративного подключения. Сравнивайте актуальные предложения, а не исходите из предположения, что оно доступно только через общедоступный Интернет или всегда первым получает новые модели.

Выбирайте исходя из потребностей вашей организации; примеры в этом курсе для управляемой идентификации и Private Link, специфичные для Azure, применимы к службам, размещенным в Azure, а не ко всем моделям/поставщикам в каталоге Foundry.
</details>

<details>
<summary><strong>Как устранить ошибки превышения квоты моделей Microsoft Foundry?</strong></summary>

```bash
# Check current quota
az cognitiveservices usage list --location eastus2

# Try different region
azd env new quota-region-test
azd env set AZURE_LOCATION westus2
azd up

# Alternative: select the original environment before reducing capacity
# azd env select <original-environment>
azd env set AZURE_OPENAI_CAPACITY 10
azd provision

# Request quota increase
# Go to Azure Portal > Quotas > Request increase
```
</details>

<details>
<summary><strong>Можно ли использовать собственные данные с моделями Microsoft Foundry?</strong></summary>

Да! Используйте **Azure AI Search** для RAG (генерации с дополненной выборкой):

```yaml
# azure.yaml
services:
  ai:
    project: ./api
    host: containerapp
    env:
      AZURE_SEARCH_ENDPOINT: ${AZURE_SEARCH_ENDPOINT}
      AZURE_SEARCH_INDEX: ${AZURE_SEARCH_INDEX}
      AZURE_OPENAI_ENDPOINT: ${AZURE_OPENAI_ENDPOINT}
```

См. шаблон [azure-search-openai-demo](https://github.com/Azure-Samples/azure-search-openai-demo).
</details>

<details>
<summary><strong>Как защитить конечные точки моделей ИИ?</strong></summary>

**Рекомендации**:
1. Используйте управляемое удостоверение (без ключей API)
2. Включите частные конечные точки
3. Настройте группы безопасности сети
4. Реализуйте ограничение частоты запросов
5. Используйте Azure Key Vault для секретов

```bicep
// Managed Identity authentication
resource webAppIdentity 'Microsoft.ManagedIdentity/userAssignedIdentities@2023-01-31' = {
  name: 'web-identity'
  location: location
}

resource openAIRoleAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  scope: openAIAccount
  name: guid(openAIAccount.id, webAppIdentity.id)
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '5e0bd9bd-7b93-4f28-af87-19fc36ad61bd')
    principalId: webAppIdentity.properties.principalId
  }
}
```
</details>

## Сообщество и поддержка

- **Microsoft Foundry Discord**: [канал #Azure](https://discord.gg/microsoft-azure)
- **AZD GitHub**: [проблемы и обсуждения](https://github.com/Azure/azure-dev)
- **Microsoft Learn**: [официальная документация](https://learn.microsoft.com/azure/ai-studio/)
- **Навыки агентов**: [навык Microsoft Foundry на skills.sh](https://skills.sh/microsoft/github-copilot-for-azure/microsoft-foundry) — установите навыки агентов Azure + Foundry в редактор с помощью `npx skills add microsoft/github-copilot-for-azure`

---

**Навигация по главам:**
- **📚 Главная курса**: [AZD для начинающих](../../README.md)
- **📖 Текущая глава**: Глава 2 — разработка с приоритетом ИИ
- **⬅️ Предыдущая глава**: [Глава 1: Ваш первый проект](../chapter-01-foundation/first-project.md)
- **➡️ Далее**: [Агенты ИИ](agents.md)
- **🚀 Следующая глава**: [Глава 3: Конфигурация](../chapter-03-configuration/configuration.md)

**Нужна помощь?** Присоединяйтесь к обсуждениям нашего сообщества или создайте запрос в репозитории. Сообщество Azure AI + AZD поможет вам добиться успеха!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->