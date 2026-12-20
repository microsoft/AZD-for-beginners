# Първият ви проект — практическо ръководство

**Навигация в главата:**
- **📚 Начална страница на курса**: [AZD за начинаещи](../../README.md)
- **📖 Текуща глава**: Глава 1 — Основи и бърз старт
- **⬅️ Предишна**: [Инсталиране и настройка](installation.md)
- **➡️ Следваща**: [Използвайте собствено приложение](bring-your-own-app.md)
- **🚀 Следваща глава**: [Глава 2: Разработка с приоритет на ИИ](../chapter-02-ai-development/microsoft-foundry-integration.md)

## Въведение

Добре дошли в първия си проект с Azure Developer CLI! Ще внедрите приложение за задачи с интерфейс на React, API на Node.js и Azure Cosmos DB. Шаблонът запазва историческото име `todo-nodejs-mongo`; текущата му инфраструктура използва Cosmos DB for NoSQL, затова прегледайте изтегления README и `infra/` вместо да правите изводи за API на базата данни от името.

> Прегледано спрямо `azd 1.37.2` и публичния шаблон през ноември 2026 г. Примерите по-долу използват Bash; извличането на JSON изисква и `jq`. Внедряването в Azure води до такси и не беше изпълнено по време на този преглед.

> **Известие за архивиран шаблон (2026-12-10):** Външните `todo-*` хранилища
> използвани в това историческо ръководство, вече са архивирани. Съвместимостта на техните зависимости с/средата за изпълнение
> не е проверена от текущите примерни тестове на този курс. За
> поддържано първо внедряване следвайте
> [ръководството за локално Flask API](../../examples/container-app/simple-flask-api/README.md).
> Не приемайте старите команди за шаблона по-долу за текущия препоръчителен подход.

## Цели на обучението

След като завършите това ръководство, ще можете да:
- Усвоите работния процес за инициализиране на проект с azd чрез шаблони
- Разбирате структурата на проектите с Azure Developer CLI и конфигурационните файлове
- Изпълнявате цялостно внедряване на приложение в Azure, включително осигуряване на инфраструктурата
- Прилагате стратегии за актуализиране и повторно внедряване на приложения
- Управлявате множество среди за разработка и предварително тестване
- Прилагате практики за изчистване на ресурси и управление на разходите

## Резултати от обучението

След завършването ще можете да:
- Инициализирате и конфигурирате самостоятелно проекти с azd от шаблони
- Навигирате и ефективно променяте структурите на проектите с azd
- Внедрявате пълностекови приложения в Azure с помощта на единични команди
- Отстранявате често срещани проблеми с внедряването и удостоверяването
- Управлявате множество среди на Azure за различните етапи на внедряване
- Прилагате работни процеси за непрекъснато внедряване на актуализации на приложения

## Първи стъпки

### Контролен списък с предварителни изисквания
- ✅ Инсталиран Azure Developer CLI ([Ръководство за инсталиране](installation.md))
- ✅ Удостоверяването в AZD е завършено с `azd auth login`
- ✅ Git е инсталиран на системата ви
- ✅ Node.js 22 LTS (или поддържана версия, изисквана от изтегления шаблон)
- ✅ Visual Studio Code (препоръчва се)

Преди да продължите, изпълнете валидатора за настройка от основната директория на хранилището:

**Windows:** `./validate-setup.ps1`

**macOS / Linux:** `bash ./validate-setup.sh`

### Проверете настройката си
```bash
# Check azd installation
azd version

# Check AZD authentication
azd auth login --check-status
```

### Проверете незадължителното удостоверяване с Azure CLI

```bash
az account show
```

### Проверете версията на Node.js
```bash
node --version
```

## Стъпка 1: Изберете и инициализирайте шаблон

Нека започнем с популярен шаблон за приложение за задачи, включващ интерфейс на React и бекенд API на Node.js.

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

### Какво се случи току-що?
- Кодът на шаблона беше изтеглен в локалната ви директория
- Създаден е файл `azure.yaml` с дефиниции на услугите
- Настроен е кодът на инфраструктурата в директорията `infra/` директорията
- Създадена е конфигурация на средата

## Стъпка 2: Разгледайте структурата на проекта

Нека разгледаме какво създаде azd:

```bash
# View the project structure
tree /f   # Windows
# or
find . -type f | head -20   # macOS/Linux
```

Трябва да видите:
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

### Важни файлове за разбиране

**azure.yaml** — сърцевината на проекта ви с azd:
```bash
# View the project configuration
cat azure.yaml
```

**infra/main.bicep** — дефиниция на инфраструктурата:
```bash
# View the infrastructure code
head -30 infra/main.bicep
```

## Стъпка 3: Персонализирайте проекта си (Незадължително)

Преди внедряването можете да персонализирате приложението:

### Променете интерфейса
```bash
# Open the React app component
code src/web/src/layout/header.tsx
```

Направете проста промяна:
```tsx
// Replace the existing <Text variant="xLarge">ToDo</Text> element
<Text variant="xLarge">My Awesome Todo App</Text>
```

### Конфигурирайте променливите на средата
```bash
# Set custom environment variables
azd env set WEBSITE_TITLE "My First AZD App"
azd env set API_VERSION "v1.18"
# View all environment variables
azd env get-values
```

Тези две персонализирани стойности показват само локално съхранение. Стандартният шаблон не използва `WEBSITE_TITLE` нито `API_VERSION`, така че те не променят приложението. Изричната промяна на изходния код по-горе променя показаното заглавие.

## Стъпка 4: Внедрете в Azure

А сега най-вълнуващата част — внедряване на всичко в Azure!

```bash
# Deploy infrastructure and application
azd up

# This command will:
# 1. Provision Azure resources (App Service, Cosmos DB, etc.)
# 2. Build your application
# 3. Deploy to the provisioned resources
# 4. Display the application URL
```

### Какво се случва по време на внедряването?

Работният процес осигурява инфраструктурата и пакетирането на/кода за внедряване. Точният ред може да се персонализира чрез `workflows.up` в `azure.yaml`; този шаблон задава първо осигуряване, а след това внедряване. Не приемайте, че всички шаблони използват един и същ ред на етапите.

### Очакван изход
```
Packaging services (azd package)

SUCCESS: Your up workflow to provision and deploy to Azure completed in 4 minutes 32 seconds.

You can view the resources created under the resource group rg-my-first-azd-app-dev in the Azure portal:
https://portal.azure.com/#@/resource/subscriptions/{subscription-id}/resourceGroups/rg-my-first-azd-app-dev

Navigate to the Todo app at:
https://app-web-abc123def.azurewebsites.net
```

## Стъпка 5: Тествайте приложението си

### Отворете приложението си
Щракнете върху URL адреса, показан в резултата от внедряването, или го извлечете по всяко време:
```bash
# Get application endpoints
azd show

# Open the application in your browser
azd show --output json | jq -er '.services.web.ingressUrl'
```

### Тествайте приложението за задачи
1. **Добавете задача** — щракнете върху „Add Todo“ и въведете задача
2. **Отбележете задачата като изпълнена** — отметнете изпълнените задачи
3. **Изтрийте задачи** — премахнете задачите, от които вече нямате нужда

### Наблюдавайте приложението си
```bash
# Open Azure portal for your resources
azd monitor

# View application logs
azd monitor --logs

# View live metrics
azd monitor --live
```

### ✅ Проверете внедряването си

Преди да продължите, минете през този кратък списък, за да потвърдите, че всичко действително работи — не приемайте, че „внедряването е успешно“ означава и „приложението работи“:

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

**Внедряването е потвърдено, когато:**
- ✅ `azd show` показва достижим URL адрес на крайна точка
- ✅ URL адресът се отваря в браузъра без грешки
- ✅ Основните функции работят (добавяне/завършване/изтриване на задача)
- ✅ `azd monitor --logs` показва пристигащи заявки без неочаквани грешки

Ако проверка се провали, преминете към [Глава 7: Отстраняване на неизправности](../chapter-07-troubleshooting/README.md).

## Стъпка 6: Направете промени и внедрете отново

Нека направим промяна и видим колко лесно е да се актуализира:

### Променете API
```bash
# Edit the API code
code src/api/src/routes/lists.ts
```

Добавете персонализирана заглавка за отговор:
```javascript
// Find a route handler and add:
res.header('X-Powered-By', 'Azure Developer CLI');
```

### Внедрете само промените в кода
```bash
# Deploy only the application code (skip infrastructure)
azd deploy

# This is much faster than 'azd up' since infrastructure already exists
```

## Стъпка 7: Управлявайте множество среди

Създайте среда за предварително тестване, за да проверявате промените преди продукционната среда:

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

### Сравнение на среди
```bash
# View dev environment
azd env select dev
azd show

# View staging environment  
azd env select staging
azd show
```

## Стъпка 8: Изчистете ресурсите

Когато приключите с експериментите, изчистете ресурсите, за да избегнете текущи такси:

```bash
# Review and delete BOTH environments created in this tutorial
azd down --environment dev
azd down --environment staging

# Automation alternative for a selected disposable environment:
# azd down --environment dev --force --purge
# --purge affects supported soft-deleted Azure resources, not local .azure files.
```

## Класическо приложение срещу приложение с ИИ: същият работен процес

Току-що внедрихте традиционно уеб приложение. Ами ако вместо това искате да внедрите приложение с ИИ — например приложение за чат, използващо Microsoft Foundry Models?

Добрата новина: **работният процес е идентичен.**

| Стъпка | Класическо приложение за задачи | Приложение за чат с ИИ |
|------|-----------------|-------------|
| Инициализиране (празна директория) | `azd init --template todo-nodejs-mongo .` | `azd init --template azure-search-openai-demo .` |
| Удостоверяване | `azd auth login` | `azd auth login` |
| Внедряване | `azd up` | `azd up` |
| Наблюдение | `azd monitor` | `azd monitor` |
| Изчистване | `azd down --force --purge` | `azd down --force --purge` |

Командите за жизнения цикъл са същите, но предварителните изисквания са различни. Шаблон за ИИ може да изисква достъп до модели, регионална квота, приемане на данни и допълнителна конфигурация. Прочетете README файла му преди внедряване; `azd up` не може да осигури липсващи разрешения или квота.

Това е основният принцип на azd: **един работен процес, всякакви натоварвания.** Уменията, които упражнихте в това ръководство — инициализиране, внедряване, наблюдение, повторно внедряване и изчистване — важат еднакво и за приложения и агенти с ИИ.

---

## Какво научихте

Поздравления! Успешно сте:
- ✅ Инициализирали проект с azd от шаблон
- ✅ Разгледали структурата на проекта и важните файлове
- ✅ Внедрили пълностеково приложение в Azure
- ✅ Направили промени в кода и сте внедрили отново
- ✅ Управлявали множество среди
- ✅ Изчистили ресурсите

## 🎯 Упражнения за проверка на уменията

### Упражнение 1: Внедрете друг шаблон (15 минути)
**Цел**: Покажете, че владеете azd init и работния процес за внедряване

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

**Критерии за успех:**
- [ ] Приложението се внедрява без грешки
- [ ] Имате достъп до URL адреса на приложението в браузър
- [ ] Приложението функционира правилно (добавяне/премахване на задачи)
- [ ] Всички ресурси са успешно изчистени

### Упражнение 2: Персонализирайте конфигурацията (20 минути)
**Цел**: Упражнете локалното съхранение на стойности в средата, без да ги бъркате с конфигурацията по време на изпълнение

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

**Критерии за успех:**
- [ ] Персонализираната среда е създадена успешно
- [ ] Променливите на средата са зададени и могат да бъдат извлечени
- [ ] `azd env get-value APP_TITLE` извежда `My Custom Todo App`
- [ ] Можете да обясните защо тези стойности не променят стандартното приложение, освен ако кодът/или инфраструктурата не ги използва

### Упражнение 3: Работен процес с множество среди (25 минути)
**Цел**: Усвоете управлението на среди и стратегиите за внедряване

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

**Критерии за успех:**
- [ ] Създадени са две среди с различни конфигурации
- [ ] И двете среди са внедрени успешно
- [ ] Можете да превключвате между среди чрез `azd env select`
- [ ] Променливите на средата се различават между средите
- [ ] И двете среди са изчистени успешно

## 📊 Вашият напредък

**Отделено време**: ~60–90 минути  
**Придобити умения**:
- ✅ Инициализиране на проект чрез шаблон
- ✅ Осигуряване на ресурси в Azure
- ✅ Работни процеси за внедряване на приложения
- ✅ Управление на среди
- ✅ Управление на конфигурацията
- ✅ Изчистване на ресурси и управление на разходите

**Следващо ниво**: Готови сте за [Ръководство за конфигурация](../chapter-03-configuration/configuration.md) , за да научите усъвършенствани модели за конфигуриране!

## Отстраняване на често срещани проблеми

### Грешки при удостоверяване
```bash
# Re-authenticate with azd (az login does not refresh azd's default credentials)
azd auth login

# Verify the selected environment's subscription
azd env get-value AZURE_SUBSCRIPTION_ID
```

### Неуспешни внедрявания
```bash
# Enable debug logging
azd up --debug

# View application logs in Azure
azd monitor --logs

# For Container Apps, use Azure CLI:
# az containerapp logs show --name <app-name> --resource-group <rg-name> --follow
```

### Конфликти в имената на ресурсите
```bash
# Use a unique environment name
azd env new dev-$(whoami)-$(date +%s)
```

### Портове/Проблеми с мрежата
```bash
# Check if ports are available
netstat -an | grep :3000
netstat -an | grep :3100
```

## Следващи стъпки

След като завършихте първия си проект, разгледайте тези усъвършенствани теми:

### 1. Персонализирайте инфраструктурата
- [Инфраструктура като код](../chapter-04-infrastructure/provisioning.md)
- [Добавете инфраструктура за базата данни](../chapter-04-infrastructure/provisioning.md#%EF%B8%8F-database-provisioning)

### 2. Настройте CI/CD
- [Ръководство за внедряване](../chapter-04-infrastructure/deployment-guide.md) — цялостни работни процеси за CI/CD
- [Документация за Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/configure-devops-pipeline) — конфигуриране на конвейер

### 3. Най-добри практики за продукционна среда
- [Ръководство за внедряване](../chapter-04-infrastructure/deployment-guide.md) — сигурност, производителност и наблюдение

### 4. Разгледайте още шаблони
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

## Допълнителни ресурси

### Учебни материали
- [Документация за Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Център за архитектура на Azure](https://learn.microsoft.com/en-us/azure/architecture/)
- [Добре проектирана рамка на Azure](https://learn.microsoft.com/en-us/azure/well-architected/)

### Общност и поддръжка
- [Azure Developer CLI в GitHub](https://github.com/Azure/azure-dev)
- [Общност на разработчиците на Azure](https://techcommunity.microsoft.com/t5/azure-developer-community/ct-p/AzureDevCommunity)
- [Stack Overflow — azure-developer-cli](https://stackoverflow.com/questions/tagged/azure-developer-cli)

### Шаблони и примери
- [Официална галерия с шаблони](https://azure.github.io/awesome-azd/)
- [Приноси на общността към шаблоните](https://github.com/Azure/awesome-azd)
- [Изходен код на шаблона за задачи](https://github.com/Azure-Samples/todo-nodejs-mongo)

---

**Поздравления, завършихте първия си проект с azd!** Вече сте готови уверено да създавате и внедрявате впечатляващи приложения в Azure.

---

**Навигация в главата:**
- **📚 Начална страница на курса**: [AZD за начинаещи](../../README.md)
- **📖 Текуща глава**: Глава 1 — Основи и бърз старт
- **⬅️ Предишна**: [Инсталиране и настройка](installation.md)
- **➡️ Следваща**: [Използвайте собствено приложение](bring-your-own-app.md)
- **🚀 Следваща глава**: [Глава 2: Разработка с приоритет на ИИ](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->