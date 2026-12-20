# Ваш первый проект — практическое руководство

**Навигация по главам:**
- **📚 Главная курса**: [AZD для начинающих](../../README.md)
- **📖 Текущая глава**: Глава 1 — основы и быстрый старт
- **⬅️ Назад**: [Установка и настройка](installation.md)
- **➡️ Далее**: [Использование собственного приложения](bring-your-own-app.md)
- **🚀 Следующая глава**: [Глава 2: разработка с приоритетом ИИ](../chapter-02-ai-development/microsoft-foundry-integration.md)

## Введение

Добро пожаловать в ваш первый проект Azure Developer CLI! Вы развернёте приложение для списка задач с интерфейсом React, API на Node.js и Azure Cosmos DB. Шаблон сохранил историческое название `todo-nodejs-mongo`; в текущей инфраструктуре используется Cosmos DB for NoSQL, поэтому изучите загруженный README и `infra/` не делайте выводов об API базы данных исходя из названия.

> Проверено по `azd 1.37.2` и общедоступному шаблону в ноябре 2026 года. В примерах ниже используется Bash; для извлечения данных из JSON также требуется `jq`. Развёртывание в Azure платное и не выполнялось в ходе этой проверки.

> **Уведомление об архивном шаблоне (2026-12-10):** Внешние `todo-*` репозитории
> , использованные в этом историческом обзоре, теперь архивированы. Совместимость их зависимостей со средой/выполнения
> не проверяется текущими тестами примеров этого курса. Чтобы выполнить первое развёртывание с поддерживаемыми компонентами, следуйте
> руководству по локальному API Flask
> [пошаговому руководству по локальному API Flask](../../examples/container-app/simple-flask-api/README.md).
> Не считайте приведённые ниже команды для старого шаблона актуальным рекомендуемым способом.

## Цели обучения

После завершения этого руководства вы сможете:
- Освоить процесс инициализации проекта azd с помощью шаблонов
- Понимать структуру проектов Azure Developer CLI и файлы конфигурации
- Выполнять полное развёртывание приложения в Azure с подготовкой инфраструктуры
- Применять стратегии обновления и повторного развёртывания приложений
- Управлять несколькими средами для разработки и промежуточного тестирования
- Использовать практики очистки ресурсов и управления расходами

## Результаты обучения

По завершении вы сможете:
- Самостоятельно инициализировать проекты azd из шаблонов и настраивать их
- Эффективно изучать и изменять структуру проектов azd
- Развёртывать полнофункциональные приложения в Azure с помощью одной команды
- Устранять распространённые проблемы развёртывания и аутентификации
- Управлять несколькими средами Azure для различных этапов развёртывания
- Настраивать процессы непрерывного развёртывания для обновления приложений

## Начало работы

### Список предварительных требований
- ✅ Установлен Azure Developer CLI ([Руководство по установке](installation.md))
- ✅ Выполнена аутентификация AZD с помощью `azd auth login`
- ✅ В системе установлен Git
- ✅ Node.js 22 LTS (или поддерживаемая версия, необходимая загруженному шаблону)
- ✅ Visual Studio Code (рекомендуется)

Перед продолжением запустите средство проверки настройки из корневого каталога репозитория:

**Windows:** `./validate-setup.ps1`

**macOS / Linux:** `bash ./validate-setup.sh`

### Проверка настройки
```bash
# Check azd installation
azd version

# Check AZD authentication
azd auth login --check-status
```

### Проверка необязательной аутентификации Azure CLI

```bash
az account show
```

### Проверка версии Node.js
```bash
node --version
```

## Шаг 1: выберите и инициализируйте шаблон

Начнём с популярного шаблона приложения для списка задач с интерфейсом React и серверной частью API на Node.js.

```bash
# Browse available templates
azd template list

# Initialize the todo app template
mkdir my-first-azd-app
cd my-first-azd-app
azd init --template todo-nodejs-mongo .

# Follow the prompts:
# - Enter an environment name: "dev"
# - Choose a subscription (if you have multiple)
# - Choose a region: "East US 2" (or your preferred region)
```

### Что произошло?
- Код шаблона загружен в локальный каталог
- Создан файл `azure.yaml` с определениями служб
- Настроен код инфраструктуры в каталоге `infra/` каталоге
- Создана конфигурация среды

## Шаг 2: изучите структуру проекта

Посмотрим, что создал для нас azd:

```bash
# View the project structure
tree /f   # Windows
# or
find . -type f | head -20   # macOS/Linux
```

Вы увидите следующее:
```
my-first-azd-app/
├── .azure/
│   ├── config.json              # Selected local environment
│   └── dev/                     # Environment-specific files
├── .devcontainer/               # Development container config
├── .github/workflows/           # GitHub Actions CI/CD
├── .vscode/                     # VS Code settings
├── infra/                       # Infrastructure as code (Bicep)
│   ├── main.bicep              # Main infrastructure template
│   ├── main.parameters.json     # Parameters for deployment
│   └── app/                    # Application infrastructure modules
├── src/
│   ├── api/                    # Node.js backend API
│   │   ├── src/               # API source code
│   │   └── package.json       # Node.js dependencies
│   └── web/                   # React frontend
│       ├── src/               # React source code
│       └── package.json       # React dependencies
├── azure.yaml                  # azd project configuration
└── README.md                   # Project documentation
```

### Важные файлы

**azure.yaml** — основной файл проекта azd:
```bash
# View the project configuration
cat azure.yaml
```

**infra/main.bicep** — определение инфраструктуры:
```bash
# View the infrastructure code
head -30 infra/main.bicep
```

## Шаг 3: настройте проект (Необязательно)

Перед развёртыванием можно настроить приложение:

### Изменение интерфейса
```bash
# Open the React app component
code src/web/src/layout/header.tsx
```

Внесите простое изменение:
```tsx
// Replace the existing <Text variant="xLarge">ToDo</Text> element
<Text variant="xLarge">My Awesome Todo App</Text>
```

### Настройка переменных среды
```bash
# Set custom environment variables
azd env set WEBSITE_TITLE "My First AZD App"
azd env set API_VERSION "v1.18"
# View all environment variables
azd env get-values
```

Эти два пользовательских значения показывают только локальное хранение. Стандартный шаблон не использует `WEBSITE_TITLE` или `API_VERSION`, поэтому они не изменяют приложение. Явное изменение исходного кода выше меняет отображаемый заголовок.

## Шаг 4: разверните приложение в Azure

А теперь самое интересное — развернём всё в Azure!

```bash
# Deploy infrastructure and application
azd up

# This command will:
# 1. Provision Azure resources (App Service, Cosmos DB, etc.)
# 2. Build your application
# 3. Deploy to the provisioned resources
# 4. Display the application URL
```

### Что происходит во время развёртывания?

Рабочий процесс подготавливает инфраструктуру и упаковывает/код для развёртывания. Порядок выполнения можно настроить с помощью `workflows.up` в `azure.yaml`; в этом шаблоне сначала выполняется подготовка, затем развёртывание. Не рассчитывайте на единый порядок этапов для всех шаблонов.

### Ожидаемый результат
```
Packaging services (azd package)

SUCCESS: Your up workflow to provision and deploy to Azure completed in 4 minutes 32 seconds.

You can view the resources created under the resource group rg-my-first-azd-app-dev in the Azure portal:
https://portal.azure.com/#@/resource/subscriptions/{subscription-id}/resourceGroups/rg-my-first-azd-app-dev

Navigate to the Todo app at:
https://app-web-abc123def.azurewebsites.net
```

## Шаг 5: протестируйте приложение

### Откройте приложение
Перейдите по URL-адресу из результатов развёртывания или получите его в любое время:
```bash
# Get application endpoints
azd show

# Open the application in your browser
azd show --output json | jq -er '.services.web.ingressUrl'
```

### Проверьте приложение списка задач
1. **Добавьте задачу** — нажмите «Добавить задачу» и введите её
2. **Отметьте задачу как выполненную** — отметьте выполненные задачи
3. **Удалите задачи** — удалите ненужные задачи

### Отслеживание приложения
```bash
# Open Azure portal for your resources
azd monitor

# View application logs
azd monitor --logs

# View live metrics
azd monitor --live
```

### ✅ Проверьте развёртывание

Прежде чем продолжить, проверьте этот короткий список и убедитесь, что всё действительно работает: не считайте, что «развёртывание прошло успешно» означает «приложение работает».

```bash
# 1. Confirm the endpoint exists and is reachable
azd show

# 2. Smoke-test the endpoint (expects HTTP 200)
WEB_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
curl --fail --show-error --location "$WEB_URL"

# 3. Test the API's actual list route (the template has no /health route)
API_URL=$(azd show --output json | jq -er '.services.api.ingressUrl')
curl --fail --show-error "$API_URL/lists"
```

**Развёртывание подтверждено, если:**
- ✅ `azd show` показывает доступный URL конечной точки
- ✅ URL открывается в браузере без ошибок
- ✅ Основные функции работают (добавить/завершить/удалить задачу)
- ✅ `azd monitor --logs` показывает поступающие запросы без неожиданных ошибок

Если какая-либо проверка не пройдена, перейдите к разделу [Глава 7: устранение неполадок](../chapter-07-troubleshooting/README.md).

## Шаг 6: внесите изменения и разверните приложение повторно

Внесём изменение и посмотрим, как легко обновить приложение:

### Изменение API
```bash
# Edit the API code
code src/api/src/routes/lists.ts
```

Добавьте пользовательский заголовок ответа:
```javascript
// Find a route handler and add:
res.header('X-Powered-By', 'Azure Developer CLI');
```

### Разверните только изменения кода
```bash
# Deploy only the application code (skip infrastructure)
azd deploy

# This is much faster than 'azd up' since infrastructure already exists
```

## Шаг 7: управление несколькими средами

Создайте промежуточную среду, чтобы проверить изменения перед выпуском в рабочую среду:

```bash
# Create a new staging environment
azd env new staging

# Deploy to staging
azd up

# Switch back to dev environment
azd env select dev

# List all environments
azd env list
```

### Сравнение сред
```bash
# View dev environment
azd env select dev
azd show

# View staging environment  
azd env select staging
azd show
```

## Шаг 8: очистите ресурсы

Когда закончите эксперименты, очистите ресурсы, чтобы избежать дальнейших расходов:

```bash
# Review and delete BOTH environments created in this tutorial
azd down --environment dev
azd down --environment staging

# Automation alternative for a selected disposable environment:
# azd down --environment dev --force --purge
# --purge affects supported soft-deleted Azure resources, not local .azure files.
```

## Обычное приложение и приложение на базе ИИ: одинаковый процесс

Вы только что развернули традиционное веб-приложение. А что, если вместо него развернуть приложение на базе ИИ — например, чат-приложение, использующее модели Microsoft Foundry?

Хорошая новость: **процесс остаётся тем же.**

| Этап | Обычное приложение со списком задач | Чат-приложение на базе ИИ |
|------|-----------------|-------------|
| Инициализация (пустой каталог) | `azd init --template todo-nodejs-mongo .` | `azd init --template azure-search-openai-demo .` |
| Аутентификация | `azd auth login` | `azd auth login` |
| Развёртывание | `azd up` | `azd up` |
| Мониторинг | `azd monitor` | `azd monitor` |
| Очистка | `azd down --force --purge` | `azd down --force --purge` |

Команды жизненного цикла одинаковы, но предварительные требования различаются. Для шаблона ИИ могут понадобиться доступ к моделям, квота для региона, загрузка данных и дополнительная настройка. Перед развёртыванием прочитайте README; `azd up` не может предоставить отсутствующие разрешения или квоту.

Это основной принцип azd: **один процесс — любая рабочая нагрузка.** Навыки, отработанные в этом руководстве — инициализация, развёртывание, мониторинг, повторное развёртывание и очистка — так же применимы к приложениям и агентам ИИ.

---

## Чему вы научились

Поздравляем! Вы успешно:
- ✅ Инициализировали проект azd на основе шаблона
- ✅ Изучили структуру проекта и важные файлы
- ✅ Развернули полнофункциональное приложение в Azure
- ✅ Изменили код и повторно развернули приложение
- ✅ Управляли несколькими средами
- ✅ Очистили ресурсы

## 🎯 Практические задания для проверки навыков

### Задание 1: разверните другой шаблон (15 минут)
**Цель**: Продемонстрировать владение процессом инициализации и развёртывания azd

```bash
# Try Python + MongoDB stack
mkdir todo-python && cd todo-python
azd init --template todo-python-mongo .
azd up

# Verify deployment
azd show
curl --fail "$(azd show --output json | jq -er '.services.web.ingressUrl')"

# Clean up
azd down --force --purge
```

**Критерии успешного выполнения:**
- [ ] Приложение развёрнуто без ошибок
- [ ] URL приложения открывается в браузере
- [ ] Приложение работает правильно (добавить/удалить задачи)
- [ ] Все ресурсы успешно очищены

### Задание 2: настройте конфигурацию (20 минут)
**Цель**: Научиться локально хранить значения среды, не принимая их за конфигурацию среды выполнения

```bash
# Return to your original my-first-azd-app directory first

# Create custom environment
azd env new custom-config

# Set custom variables
azd env set APP_TITLE "My Custom Todo App"
azd env set API_VERSION "2.0.0"
azd env set ENABLE_DEBUG "true"

# Verify variables
azd env get-values | grep APP_TITLE

# Check one value exactly; expected: My Custom Todo App
azd env get-value APP_TITLE
```

**Критерии успешного выполнения:**
- [ ] Пользовательская среда успешно создана
- [ ] Переменные среды заданы, их значения можно получить
- [ ] `azd env get-value APP_TITLE` выводит `My Custom Todo App`
- [ ] Вы можете объяснить, почему эти значения не изменяют стандартное приложение, если код/или инфраструктура их не использует

### Задание 3: рабочий процесс с несколькими средами (25 минут)
**Цель**: Освоить управление средами и стратегии развёртывания

```bash
# Create dev environment
azd env new dev-$(whoami)
azd env set ENVIRONMENT_TYPE dev
azd env set LOG_LEVEL debug
azd up

# Note dev URL
DEV_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
echo "Dev: $DEV_URL"

# Create staging environment
azd env new staging-$(whoami)
azd env set ENVIRONMENT_TYPE staging
azd env set LOG_LEVEL info
azd up

# Note staging URL
STAGING_URL=$(azd show --output json | jq -er '.services.web.ingressUrl')
echo "Staging: $STAGING_URL"

# Compare environments
azd env list

# Test both environments
curl --fail "$DEV_URL"
curl --fail "$STAGING_URL"

# Clean up both
azd env select dev-$(whoami) && azd down --force --purge
azd env select staging-$(whoami) && azd down --force --purge
```

**Критерии успешного выполнения:**
- [ ] Созданы две среды с разными конфигурациями
- [ ] Обе среды успешно развёрнуты
- [ ] Вы можете переключаться между средами с помощью `azd env select`
- [ ] Переменные среды различаются в разных средах
- [ ] Обе среды успешно очищены

## 📊 Ваш прогресс

**Затраченное время**: ~60–90 минут  
**Освоенные навыки**:
- ✅ Инициализация проекта на основе шаблона
- ✅ Подготовка ресурсов Azure
- ✅ Рабочие процессы развёртывания приложений
- ✅ Управление средами
- ✅ Управление конфигурацией
- ✅ Очистка ресурсов и управление расходами

**Следующий уровень**: Теперь вы готовы изучить [Руководство по настройке](../chapter-03-configuration/configuration.md) и освоить расширенные шаблоны настройки!

## Устранение распространённых неполадок

### Ошибки аутентификации
```bash
# Re-authenticate with azd (az login does not refresh azd's default credentials)
azd auth login

# Verify the selected environment's subscription
azd env get-value AZURE_SUBSCRIPTION_ID
```

### Сбои развёртывания
```bash
# Enable debug logging
azd up --debug

# View application logs in Azure
azd monitor --logs

# For Container Apps, use Azure CLI:
# az containerapp logs show --name <app-name> --resource-group <rg-name> --follow
```

### Конфликты имён ресурсов
```bash
# Use a unique environment name
azd env new dev-$(whoami)-$(date +%s)
```

### Порты/Проблемы с сетью
```bash
# Check if ports are available
netstat -an | grep :3000
netstat -an | grep :3100
```

## Дальнейшие шаги

Завершив первый проект, изучите следующие расширенные темы:

### 1. Настройка инфраструктуры
- [Инфраструктура как код](../chapter-04-infrastructure/provisioning.md)
- [Добавление инфраструктуры базы данных](../chapter-04-infrastructure/provisioning.md#%EF%B8%8F-database-provisioning)

### 2. Настройка CI/CD
- [Руководство по развёртыванию](../chapter-04-infrastructure/deployment-guide.md) — полные рабочие процессы CI/CD
- [Документация Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/configure-devops-pipeline) — настройка конвейера

### 3. Лучшие практики для рабочей среды
- [Руководство по развёртыванию](../chapter-04-infrastructure/deployment-guide.md) — безопасность, производительность и мониторинг

### 4. Изучение других шаблонов
```bash
# Browse templates by category
azd template list --filter web
azd template list --filter api
azd template list --filter database

# Try different technology stacks
# Choose ONE in a new empty directory, not all three in the same project
azd init --template todo-python-mongo .
# azd init --template todo-csharp-sql .
# azd init --template todo-java-mongo .
```

## Дополнительные ресурсы

### Учебные материалы
- [Документация Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Центр архитектуры Azure](https://learn.microsoft.com/en-us/azure/architecture/)
- [Платформа Azure Well-Architected](https://learn.microsoft.com/en-us/azure/well-architected/)

### Сообщество и поддержка
- [Azure Developer CLI на GitHub](https://github.com/Azure/azure-dev)
- [Сообщество разработчиков Azure](https://techcommunity.microsoft.com/t5/azure-developer-community/ct-p/AzureDevCommunity)
- [Stack Overflow — azure-developer-cli](https://stackoverflow.com/questions/tagged/azure-developer-cli)

### Шаблоны и примеры
- [Официальная галерея шаблонов](https://azure.github.io/awesome-azd/)
- [Шаблоны от сообщества](https://github.com/Azure/awesome-azd)
- [Исходный код шаблона списка задач](https://github.com/Azure-Samples/todo-nodejs-mongo)

---

**Поздравляем с завершением первого проекта azd!** Теперь вы готовы уверенно создавать и развёртывать замечательные приложения в Azure.

---

**Навигация по главам:**
- **📚 Главная курса**: [AZD для начинающих](../../README.md)
- **📖 Текущая глава**: Глава 1 — основы и быстрый старт
- **⬅️ Назад**: [Установка и настройка](installation.md)
- **➡️ Далее**: [Использование собственного приложения](bring-your-own-app.md)
- **🚀 Следующая глава**: [Глава 2: разработка с приоритетом ИИ](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->