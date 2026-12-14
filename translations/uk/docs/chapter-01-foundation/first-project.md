# Ваш перший проєкт — практичний посібник

**Навігація розділами:**
- **📚 Головна сторінка курсу**: [AZD для початківців](../../README.md)
- **📖 Поточний розділ**: Розділ 1 — Основи та швидкий старт
- **⬅️ Назад**: [Інсталяція та налаштування](installation.md)
- **➡️ Далі**: [Використання власної програми](bring-your-own-app.md)
- **🚀 Наступний розділ**: [Розділ 2: розробка з пріоритетом на ШІ](../chapter-02-ai-development/microsoft-foundry-integration.md)

## Вступ

Ласкаво просимо до вашого першого проєкту Azure Developer CLI! Ви розгорнете програму зі списком завдань, інтерфейсом React, API на Node.js і Azure Cosmos DB. Шаблон зберіг історичну назву `todo-nodejs-mongo`; у поточній інфраструктурі використовується Cosmos DB for NoSQL, тож перегляньте завантажений README і `infra/` замість того, щоб визначати API бази даних за назвою.

> Перевірено за матеріалами `azd 1.37.2` і загальнодоступним шаблоном у листопаді 2026 року. У прикладах нижче використовується Bash; для вилучення даних JSON також потрібен `jq`. Розгортання в Azure передбачає витрати, а під час цієї перевірки розгортання не виконувалися.

> **Примітка про архівний шаблон (2026-12-10):** Зовнішні `todo-*` репозиторії
> сумісність залежностей середовища/виконання
> у цьому історичному покроковому посібнику не перевіряється за допомогою поточних тестів прикладів цього курсу. Щоб виконати перше розгортання за підтримуваним підходом, скористайтеся
> покроковим посібником із локальним API Flask
> [посібником із локальним API Flask](../../examples/container-app/simple-flask-api/README.md).
> Не вважайте наведені нижче команди зі старого шаблону актуальним рекомендованим способом.

## Навчальні цілі

Після проходження цього посібника ви зможете:
- Впевнено ініціалізувати проєкти за допомогою шаблонів azd
- Розуміти структуру проєкту Azure Developer CLI та файли конфігурації
- Виконувати повне розгортання програми в Azure із підготовкою інфраструктури
- Застосовувати стратегії оновлення програми та повторного розгортання
- Керувати кількома середовищами для розробки та тестування
- Застосовувати практики очищення ресурсів і керування витратами

## Очікувані результати навчання

Після завершення ви зможете:
- Самостійно ініціалізувати та налаштовувати проєкти azd із шаблонів
- Ефективно переглядати й змінювати структуру проєктів azd
- Розгортати в Azure повностекові програми за допомогою однієї команди
- Усунувати типові проблеми розгортання та автентифікації
- Керувати кількома середовищами Azure для різних етапів розгортання
- Налаштовувати робочі процеси безперервного розгортання для оновлень програм

## Початок роботи

### Перелік попередніх вимог
- ✅ Azure Developer CLI інстальовано ([Посібник зі встановлення](installation.md))
- ✅ Автентифікацію AZD виконано за допомогою `azd auth login`
- ✅ Git інстальовано у вашій системі
- ✅ Node.js 22 LTS (або версії, яку підтримує завантажений шаблон)
- ✅ Visual Studio Code (рекомендовано)

Перш ніж продовжити, запустіть засіб перевірки налаштування з кореневого каталогу репозиторію:

**Windows:** `./validate-setup.ps1`

**macOS / Linux:** `bash ./validate-setup.sh`

### Перевірка налаштувань
```bash
# Check azd installation
azd version

# Check AZD authentication
azd auth login --check-status
```

### Перевірка додаткової автентифікації Azure CLI

```bash
az account show
```

### Перевірка версії Node.js
```bash
node --version
```

## Крок 1: виберіть шаблон та ініціалізуйте його

Почнімо з популярного шаблону програми зі списком завдань, що містить інтерфейс React і серверну частину API на Node.js.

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

### Що щойно сталося?
- Код шаблону завантажено до локального каталогу
- Створено файл `azure.yaml` із визначеннями служб
- Налаштовано код інфраструктури в каталозі `infra/` каталозі
- Створено конфігурацію середовища

## Крок 2: ознайомтеся зі структурою проєкту

Перегляньмо, що створив для нас azd:

```bash
# View the project structure
tree /f   # Windows
# or
find . -type f | head -20   # macOS/Linux
```

Ви маєте побачити:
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

### Основні файли, з якими варто ознайомитися

**azure.yaml** — основа вашого проєкту azd:
```bash
# View the project configuration
cat azure.yaml
```

**infra/main.bicep** — визначення інфраструктури:
```bash
# View the infrastructure code
head -30 infra/main.bicep
```

## Крок 3: налаштуйте проєкт (Необов’язково)

Перш ніж розгортати, ви можете налаштувати програму:

### Змініть інтерфейс
```bash
# Open the React app component
code src/web/src/layout/header.tsx
```

Внесіть просту зміну:
```tsx
// Replace the existing <Text variant="xLarge">ToDo</Text> element
<Text variant="xLarge">My Awesome Todo App</Text>
```

### Налаштуйте змінні середовища
```bash
# Set custom environment variables
azd env set WEBSITE_TITLE "My First AZD App"
azd env set API_VERSION "v1.18"
# View all environment variables
azd env get-values
```

Ці два власні значення демонструють лише локальне збереження. Стандартний шаблон не використовує `WEBSITE_TITLE` або `API_VERSION`, тож вони не змінюють програму. Наведена вище явна зміна вихідного коду змінює заголовок, що відображається.

## Крок 4: розгорніть в Azure

А тепер найцікавіше — розгорніть усе в Azure!

```bash
# Deploy infrastructure and application
azd up

# This command will:
# 1. Provision Azure resources (App Service, Cosmos DB, etc.)
# 2. Build your application
# 3. Deploy to the provisioned resources
# 4. Display the application URL
```

### Що відбувається під час розгортання?

Робочий процес створює інфраструктуру та пакує/розгортає код. Точний порядок можна налаштувати через `workflows.up` у `azure.yaml`; у цьому шаблоні спочатку виконується підготовка інфраструктури, а потім розгортання. Не припускайте, що порядок етапів однаковий для всіх шаблонів.

### Очікуваний результат
```
Packaging services (azd package)

SUCCESS: Your up workflow to provision and deploy to Azure completed in 4 minutes 32 seconds.

You can view the resources created under the resource group rg-my-first-azd-app-dev in the Azure portal:
https://portal.azure.com/#@/resource/subscriptions/{subscription-id}/resourceGroups/rg-my-first-azd-app-dev

Navigate to the Todo app at:
https://app-web-abc123def.azurewebsites.net
```

## Крок 5: перевірте програму

### Відкрийте програму
Перейдіть за URL-адресою з результату розгортання або отримайте її будь-коли:
```bash
# Get application endpoints
azd show

# Open the application in your browser
azd show --output json | jq -er '.services.web.ingressUrl'
```

### Перевірте програму зі списком завдань
1. **Додайте завдання** — натисніть «Додати завдання» та введіть завдання
2. **Позначте як виконане** — позначте виконані завдання
3. **Видаліть завдання** — видаліть непотрібні завдання

### Відстежуйте роботу програми
```bash
# Open Azure portal for your resources
azd monitor

# View application logs
azd monitor --logs

# View live metrics
azd monitor --live
```

### ✅ Перевірте розгортання

Перш ніж продовжити, виконайте цю коротку перевірку, щоб упевнитися, що все справді працює — не вважайте, що «розгортання успішне» означає «програма працює»:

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

**Розгортання вважається перевіреним, якщо:**
- ✅ `azd show` відображає URL-адресу доступної кінцевої точки
- ✅ URL-адреса відкривається у браузері без помилок
- ✅ Основні функції працюють (додавання/завершення/видалення завдання)
- ✅ `azd monitor --logs` показує вхідні запити без неочікуваних помилок

Якщо будь-яку перевірку не пройдено, перейдіть до [Розділу 7: усунення несправностей](../chapter-07-troubleshooting/README.md).

## Крок 6: внесіть зміни та розгорніть повторно

Внесімо зміну й подивімося, як легко оновити програму:

### Змініть API
```bash
# Edit the API code
code src/api/src/routes/lists.ts
```

Додайте власний заголовок відповіді:
```javascript
// Find a route handler and add:
res.header('X-Powered-By', 'Azure Developer CLI');
```

### Розгорніть лише зміни коду
```bash
# Deploy only the application code (skip infrastructure)
azd deploy

# This is much faster than 'azd up' since infrastructure already exists
```

## Крок 7: керуйте кількома середовищами

Створіть тестове середовище, щоб перевірити зміни перед розгортанням у робочому середовищі:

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

### Порівняння середовищ
```bash
# View dev environment
azd env select dev
azd show

# View staging environment  
azd env select staging
azd show
```

## Крок 8: очистьте ресурси

Коли завершите експерименти, очистьте ресурси, щоб уникнути подальших витрат:

```bash
# Review and delete BOTH environments created in this tutorial
azd down --environment dev
azd down --environment staging

# Automation alternative for a selected disposable environment:
# azd down --environment dev --force --purge
# --purge affects supported soft-deleted Azure resources, not local .azure files.
```

## Звичайна програма та програма на основі ШІ: однаковий робочий процес

Щойно ви розгорнули традиційну вебпрограму. А що, якби замість цього потрібно було розгорнути програму на основі ШІ — наприклад, чат-програму, що використовує Microsoft Foundry Models?

Добра новина: **робочий процес однаковий.**

| Крок | Звичайна програма зі списком завдань | Чат-програма зі ШІ |
|------|-----------------|-------------|
| Ініціалізація (порожній каталог) | `azd init --template todo-nodejs-mongo .` | `azd init --template azure-search-openai-demo .` |
| Автентифікація | `azd auth login` | `azd auth login` |
| Розгортання | `azd up` | `azd up` |
| Моніторинг | `azd monitor` | `azd monitor` |
| Очищення | `azd down --force --purge` | `azd down --force --purge` |

Команди життєвого циклу однакові, але попередні вимоги відрізняються. Для шаблону ШІ можуть знадобитися доступ до моделей, регіональна квота, завантаження даних та додаткові налаштування. Перед розгортанням прочитайте README; `azd up` не може надати відсутні дозволи чи квоту.

Це основний принцип azd: **один робочий процес — будь-яке навантаження.** Навички, які ви відпрацювали в цьому посібнику — ініціалізація, розгортання, моніторинг, повторне розгортання й очищення, — так само застосовні до програм і агентів на основі ШІ.

---

## Що ви дізналися

Вітаємо! Ви успішно:
- ✅ Ініціалізували проєкт azd на основі шаблону
- ✅ Ознайомилися зі структурою проєкту та основними файлами
- ✅ Розгорнули повностекову програму в Azure
- ✅ Змінили код і повторно розгорнули програму
- ✅ Керували кількома середовищами
- ✅ Очистили ресурси

## 🎯 Вправи для перевірки навичок

### Вправа 1: розгорніть інший шаблон (15 хвилин)
**Мета**: Продемонструвати впевнене володіння azd init і робочим процесом розгортання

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

**Критерії успіху:**
- [ ] Програму розгорнуто без помилок
- [ ] URL-адреса програми відкривається у браузері
- [ ] Програма працює належним чином (додати/видалити завдання)
- [ ] Усі ресурси успішно очищено

### Вправа 2: налаштуйте конфігурацію (20 хвилин)
**Мета**: Попрактикуватися в локальному збереженні значень середовища, не плутаючи його з конфігурацією середовища виконання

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

**Критерії успіху:**
- [ ] Власне середовище успішно створено
- [ ] Змінні середовища задано, і їхні значення можна отримати
- [ ] `azd env get-value APP_TITLE` виводить `My Custom Todo App`
- [ ] Можете пояснити, чому ці значення не змінюють стандартну програму, якщо код/або інфраструктура не використовує їх

### Вправа 3: робочий процес із кількома середовищами (25 хвилин)
**Мета**: Опанувати керування середовищами та стратегії розгортання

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

**Критерії успіху:**
- [ ] Створено два середовища з різними конфігураціями
- [ ] Обидва середовища успішно розгорнуто
- [ ] Можете перемикатися між середовищами за допомогою `azd env select`
- [ ] Змінні середовища в середовищах відрізняються
- [ ] Обидва середовища успішно очищено

## 📊 Ваш прогрес

**Витрачений час**: ~60–90 хвилин  
**Здобуті навички**:
- ✅ Ініціалізація проєкту на основі шаблону
- ✅ Підготовка ресурсів Azure
- ✅ Робочі процеси розгортання програм
- ✅ Керування середовищами
- ✅ Керування конфігурацією
- ✅ Очищення ресурсів і керування витратами

**Наступний рівень**: Ви готові перейти до [Посібника з конфігурації](../chapter-03-configuration/configuration.md) і вивчити розширені шаблони конфігурації!

## Усунення типових несправностей

### Помилки автентифікації
```bash
# Re-authenticate with azd (az login does not refresh azd's default credentials)
azd auth login

# Verify the selected environment's subscription
azd env get-value AZURE_SUBSCRIPTION_ID
```

### Помилки розгортання
```bash
# Enable debug logging
azd up --debug

# View application logs in Azure
azd monitor --logs

# For Container Apps, use Azure CLI:
# az containerapp logs show --name <app-name> --resource-group <rg-name> --follow
```

### Конфлікти імен ресурсів
```bash
# Use a unique environment name
azd env new dev-$(whoami)-$(date +%s)
```

### Порти/Проблеми мережі
```bash
# Check if ports are available
netstat -an | grep :3000
netstat -an | grep :3100
```

## Наступні кроки

Тепер, коли ви завершили перший проєкт, ознайомтеся з цими розширеними темами:

### 1. Налаштуйте інфраструктуру
- [Інфраструктура як код](../chapter-04-infrastructure/provisioning.md)
- [Додайте інфраструктуру бази даних](../chapter-04-infrastructure/provisioning.md#%EF%B8%8F-database-provisioning)

### 2. Налаштуйте CI/CD
- [Посібник із розгортання](../chapter-04-infrastructure/deployment-guide.md) — повні робочі процеси CI/CD
- [Документація Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/configure-devops-pipeline) — налаштування конвеєрів

### 3. Рекомендації для робочого середовища
- [Посібник із розгортання](../chapter-04-infrastructure/deployment-guide.md) — безпека, продуктивність і моніторинг

### 4. Ознайомтеся з іншими шаблонами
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

## Додаткові ресурси

### Навчальні матеріали
- [Документація Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Центр архітектури Azure](https://learn.microsoft.com/en-us/azure/architecture/)
- [Платформа Azure Well-Architected](https://learn.microsoft.com/en-us/azure/well-architected/)

### Спільнота та підтримка
- [Azure Developer CLI на GitHub](https://github.com/Azure/azure-dev)
- [Спільнота розробників Azure](https://techcommunity.microsoft.com/t5/azure-developer-community/ct-p/AzureDevCommunity)
- [Stack Overflow — azure-developer-cli](https://stackoverflow.com/questions/tagged/azure-developer-cli)

### Шаблони та приклади
- [Офіційна галерея шаблонів](https://azure.github.io/awesome-azd/)
- [Шаблони від спільноти](https://github.com/Azure/awesome-azd)
- [Вихідний код шаблону списку завдань](https://github.com/Azure-Samples/todo-nodejs-mongo)

---

**Вітаємо із завершенням першого проєкту azd!** Тепер ви готові впевнено створювати й розгортати чудові програми в Azure.

---

**Навігація розділами:**
- **📚 Головна сторінка курсу**: [AZD для початківців](../../README.md)
- **📖 Поточний розділ**: Розділ 1 — Основи та швидкий старт
- **⬅️ Назад**: [Інсталяція та налаштування](installation.md)
- **➡️ Далі**: [Використання власної програми](bring-your-own-app.md)
- **🚀 Наступний розділ**: [Розділ 2: розробка з пріоритетом на ШІ](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->