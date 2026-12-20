# Ваш први пројекат — практични водич

**Навигација по поглављима:**
- **📚 Почетна страница курса**: [AZD за почетнике](../../README.md)
- **📖 Тренутно поглавље**: Поглавље 1 — Основе и брзи почетак
- **⬅️ Претходно**: [Инсталација и подешавање](installation.md)
- **➡️ Следеће**: [Донесите сопствену апликацију](bring-your-own-app.md)
- **🚀 Следеће поглавље**: [Поглавље 2: Развој на првом месту са вештачком интелигенцијом](../chapter-02-ai-development/microsoft-foundry-integration.md)

## Увод

Добро дошли у свој први пројекат са Azure Developer CLI-јем! Поставићете todo апликацију са React интерфејсом, Node.js API-јем и Azure Cosmos DB-ом. Шаблон је задржао историјски назив `todo-nodejs-mongo`; његова тренутна инфраструктура користи Cosmos DB за NoSQL, па погледајте преузети README и `infra/` уместо да на основу назива закључујете који API базе података се користи.

> Прегледано у складу са `azd 1.37.2` и јавним шаблоном у новембру 2026. Примери у наставку користе Bash; за издвајање JSON-а потребан је и `jq`. Azure примене се наплаћују и нису извршене током овог прегледа.

> **Напомена о архивираном шаблону (2026-12-10):** Спољни `todo-*` репозиторијуми
> коришћени у овом историјском водичу сада су архивирани. Компатибилност њихових зависности са/извршним окружењем
> није потврђена тренутним тестовима примера у овом курсу. За прву
> одржавану примену пратите
> [водич за локални Flask API](../../examples/container-app/simple-flask-api/README.md).
> Немојте сматрати старије команде шаблона у наставку тренутно препорученим поступком.

## Циљеви учења

По завршетку овог водича моћи ћете да:
- Савладате ток рада за покретање azd пројекта помоћу шаблона
- Разумете структуру Azure Developer CLI пројекта и конфигурационе датотеке
- Извршите потпуну примену апликације на Azure уз обезбеђивање инфраструктуре
- Примените стратегије за ажурирање и поновну примену апликације
- Управљате са више окружења за развој и припрему
- Примените праксе за чишћење ресурса и управљање трошковима

## Исходи учења

По завршетку моћи ћете да:
- Самостално покрећете и конфигуришете azd пројекте из шаблона
- Ефикасно се крећете кроз структуру azd пројеката и мењате је
- Примените апликације са свим компонентама на Azure једном командом
- Отклањате уобичајене проблеме са применом и аутентификацијом
- Управљате са више Azure окружења за различите фазе примене
- Примените токове рада за континуирану примену ажурирања апликације

## Почетак

### Контролна листа предуслова
- ✅ Инсталиран Azure Developer CLI ([Водич за инсталацију](installation.md))
- ✅ Завршена AZD аутентификација помоћу `azd auth login`
- ✅ Git је инсталиран на вашем систему
- ✅ Node.js 22 LTS (или подржана верзија коју захтева преузети шаблон)
- ✅ Visual Studio Code (препоручено)

Пре него што наставите, покрените алатку за проверу подешавања из корена репозиторијума:

**Windows:** `./validate-setup.ps1`

**macOS / Linux:** `bash ./validate-setup.sh`

### Проверите подешавања
```bash
# Check azd installation
azd version

# Check AZD authentication
azd auth login --check-status
```

### Проверите опционалну Azure CLI аутентификацију

```bash
az account show
```

### Проверите верзију Node.js-а
```bash
node --version
```

## Корак 1: Изаберите и покрените шаблон

Почнимо са популарним шаблоном todo апликације који садржи React интерфејс и Node.js API позадински систем.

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

### Шта се управо догодило?
- Код шаблона је преузет у ваш локални директоријум
- Направљена је датотека `azure.yaml` са дефиницијама услуга
- Постављен је инфраструктурни код у директоријуму `infra/` директоријуму
- Направљена је конфигурација окружења

## Корак 2: Истражите структуру пројекта

Погледајмо шта је azd направио:

```bash
# View the project structure
tree /f   # Windows
# or
find . -type f | head -20   # macOS/Linux
```

Требало би да видите:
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

### Важне датотеке које треба разумети

**azure.yaml** — срце вашег azd пројекта:
```bash
# View the project configuration
cat azure.yaml
```

**infra/main.bicep** — дефиниција инфраструктуре:
```bash
# View the infrastructure code
head -30 infra/main.bicep
```

## Корак 3: Прилагодите пројекат (Опционо)

Пре примене можете да прилагодите апликацију:

### Измените интерфејс
```bash
# Open the React app component
code src/web/src/layout/header.tsx
```

Направите једноставну измену:
```tsx
// Replace the existing <Text variant="xLarge">ToDo</Text> element
<Text variant="xLarge">My Awesome Todo App</Text>
```

### Конфигуришите променљиве окружења
```bash
# Set custom environment variables
azd env set WEBSITE_TITLE "My First AZD App"
azd env set API_VERSION "v1.18"
# View all environment variables
azd env get-values
```

Ове две прилагођене вредности служе само за локално складиштење. Стандардни шаблон не користи `WEBSITE_TITLE` ни `API_VERSION`, па оне не утичу на апликацију. Измена изворног кода наведена изнад мења приказани наслов.

## Корак 4: Примените на Azure

Сада следи најузбудљивији део — примена свега на Azure!

```bash
# Deploy infrastructure and application
azd up

# This command will:
# 1. Provision Azure resources (App Service, Cosmos DB, etc.)
# 2. Build your application
# 3. Deploy to the provisioned resources
# 4. Display the application URL
```

### Шта се дешава током примене?

Ток рада обезбеђује инфраструктуру, пакује и/примењује код. Редослед се може прилагодити помоћу `workflows.up` у `azure.yaml`; овај шаблон прво обавља обезбеђивање, а затим примену. Немојте претпостављати да је редослед фаза исти за сваки шаблон.

### Очекивани излаз
```
Packaging services (azd package)

SUCCESS: Your up workflow to provision and deploy to Azure completed in 4 minutes 32 seconds.

You can view the resources created under the resource group rg-my-first-azd-app-dev in the Azure portal:
https://portal.azure.com/#@/resource/subscriptions/{subscription-id}/resourceGroups/rg-my-first-azd-app-dev

Navigate to the Todo app at:
https://app-web-abc123def.azurewebsites.net
```

## Корак 5: Тестирајте апликацију

### Отворите апликацију
Кликните на URL адресу приказану у излазу примене или је у било ком тренутку преузмите:
```bash
# Get application endpoints
azd show

# Open the application in your browser
azd show --output json | jq -er '.services.web.ingressUrl'
```

### Тестирајте Todo апликацију
1. **Додајте todo ставку** — кликните на „Add Todo“ и унесите задатак
2. **Означите као завршено** — означите завршене ставке
3. **Обришите ставке** — уклоните todo ставке које вам више нису потребне

### Надгледајте апликацију
```bash
# Open Azure portal for your resources
azd monitor

# View application logs
azd monitor --logs

# View live metrics
azd monitor --live
```

### ✅ Проверите примену

Пре него што наставите, прођите кроз ову кратку контролну листу да бисте потврдили да све заиста ради — немојте претпостављати да „успешна примена“ значи и да „апликација ради“:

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

**Примена је проверена када:**
- ✅ `azd show` приказује URL адресу доступне крајње тачке
- ✅ URL адреса се отвара у прегледачу без грешака
- ✅ Основне функције раде (додавање/довршавање/брисање todo ставке)
- ✅ `azd monitor --logs` приказује пристигле захтеве без неочекиваних грешака

Ако било која провера не успе, пређите на [Поглавље 7: Решавање проблема](../chapter-07-troubleshooting/README.md).

## Корак 6: Направите измене и поново примените

Унесимо измену и погледајмо колико је лако ажурирати апликацију:

### Измените API
```bash
# Edit the API code
code src/api/src/routes/lists.ts
```

Додајте прилагођено заглавље одговора:
```javascript
// Find a route handler and add:
res.header('X-Powered-By', 'Azure Developer CLI');
```

### Примените само измене кода
```bash
# Deploy only the application code (skip infrastructure)
azd deploy

# This is much faster than 'azd up' since infrastructure already exists
```

## Корак 7: Управљајте са више окружења

Направите припремно окружење за тестирање измена пре продукције:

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

### Поређење окружења
```bash
# View dev environment
azd env select dev
azd show

# View staging environment  
azd env select staging
azd show
```

## Корак 8: Очистите ресурсе

Када завршите са експериментисањем, очистите ресурсе да бисте избегли текуће трошкове:

```bash
# Review and delete BOTH environments created in this tutorial
azd down --environment dev
azd down --environment staging

# Automation alternative for a selected disposable environment:
# azd down --environment dev --force --purge
# --purge affects supported soft-deleted Azure resources, not local .azure files.
```

## Класична апликација и апликација са вештачком интелигенцијом: исти ток рада

Управо сте применили традиционалну веб апликацију. Али шта ако бисте уместо тога желели да примените апликацију са вештачком интелигенцијом — на пример, апликацију за ћаскање засновану на Microsoft Foundry Models?

Добра вест је: **ток рада је исти.**

| Корак | Класична Todo апликација | Апликација за ћаскање са ВИ |
|------|-----------------|-------------|
| Покретање (празан директоријум) | `azd init --template todo-nodejs-mongo .` | `azd init --template azure-search-openai-demo .` |
| Аутентификација | `azd auth login` | `azd auth login` |
| Примена | `azd up` | `azd up` |
| Надгледање | `azd monitor` | `azd monitor` |
| Чишћење | `azd down --force --purge` | `azd down --force --purge` |

Команде за животни циклус су исте, али се предуслови разликују. Шаблон са ВИ-јем може захтевати приступ моделу, регионалну квоту, унос података и додатну конфигурацију. Пре примене прочитајте његов README; `azd up` не може да обезбеди недостајуће дозволе или квоту.

Ово је основно начело azd-а: **један ток рада, свако радно оптерећење.** Вештине које сте увежбали у овом водичу — покретање, примена, надгледање, поновна примена и чишћење — подједнако важе за апликације и агенте са вештачком интелигенцијом.

---

## Шта сте научили

Честитамо! Успешно сте:
- ✅ Покренули azd пројекат из шаблона
- ✅ Истражили структуру пројекта и важне датотеке
- ✅ Применили апликацију са свим компонентама на Azure
- ✅ Изменили код и поново га применили
- ✅ Управљали са више окружења
- ✅ Очистили ресурсе

## 🎯 Вежбе за проверу вештина

### Вежба 1: Примените други шаблон (15 минута)
**Циљ**: Покажите да сте савладали azd init и ток рада примене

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

**Критеријуми успеха:**
- [ ] Апликација се примењује без грешака
- [ ] Можете да отворите URL адресу апликације у прегледачу
- [ ] Апликација исправно функционише (додавање/уклањање todo ставки)
- [ ] Сви ресурси су успешно очишћени

### Вежба 2: Прилагодите конфигурацију (20 минута)
**Циљ**: Увежбајте локално чување вредности окружења, без мешања са конфигурацијом извршног окружења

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

**Критеријуми успеха:**
- [ ] Прилагођено окружење је успешно направљено
- [ ] Променљиве окружења су постављене и могу се преузети
- [ ] `azd env get-value APP_TITLE` приказује `My Custom Todo App`
- [ ] Можете да објасните зашто ове вредности не мењају стандардну апликацију ако их код/или инфраструктура не користе

### Вежба 3: Ток рада са више окружења (25 минута)
**Циљ**: Савладајте управљање окружењима и стратегије примене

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

**Критеријуми успеха:**
- [ ] Направљена су два окружења са различитим конфигурацијама
- [ ] Оба окружења су успешно примењена
- [ ] Можете да прелазите са једног окружења на друго помоћу `azd env select`
- [ ] Променљиве окружења се разликују између окружења
- [ ] Оба окружења су успешно очишћена

## 📊 Ваш напредак

**Уложено време**: ~60–90 минута  
**Стечене вештине**:
- ✅ Покретање пројекта на основу шаблона
- ✅ Обезбеђивање Azure ресурса
- ✅ Токови рада за примену апликација
- ✅ Управљање окружењима
- ✅ Управљање конфигурацијом
- ✅ Чишћење ресурса и управљање трошковима

**Следећи ниво**: Спремни сте за [Водич за конфигурацију](../chapter-03-configuration/configuration.md) да бисте научили напредне обрасце конфигурације!

## Решавање уобичајених проблема

### Грешке у аутентификацији
```bash
# Re-authenticate with azd (az login does not refresh azd's default credentials)
azd auth login

# Verify the selected environment's subscription
azd env get-value AZURE_SUBSCRIPTION_ID
```

### Неуспешне примене
```bash
# Enable debug logging
azd up --debug

# View application logs in Azure
azd monitor --logs

# For Container Apps, use Azure CLI:
# az containerapp logs show --name <app-name> --resource-group <rg-name> --follow
```

### Сукоби назива ресурса
```bash
# Use a unique environment name
azd env new dev-$(whoami)-$(date +%s)
```

### Портови/Проблеми са мрежом
```bash
# Check if ports are available
netstat -an | grep :3000
netstat -an | grep :3100
```

## Следећи кораци

Сада када сте завршили први пројекат, истражите ове напредне теме:

### 1. Прилагодите инфраструктуру
- [Инфраструктура као код](../chapter-04-infrastructure/provisioning.md)
- [Додајте инфраструктуру базе података](../chapter-04-infrastructure/provisioning.md#%EF%B8%8F-database-provisioning)

### 2. Подесите CI/CD
- [Водич за примену](../chapter-04-infrastructure/deployment-guide.md) — потпуни токови рада за CI/CD
- [Документација за Azure Developer CLI](https://learn.microsoft.com/azure/developer/azure-developer-cli/configure-devops-pipeline) — конфигурација цевовода

### 3. Најбоље праксе за продукцију
- [Водич за примену](../chapter-04-infrastructure/deployment-guide.md) — безбедност, перформансе и надгледање

### 4. Истражите још шаблона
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

## Додатни ресурси

### Материјали за учење
- [Документација за Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure Well-Architected Framework](https://learn.microsoft.com/en-us/azure/well-architected/)

### Заједница и подршка
- [Azure Developer CLI на GitHub-у](https://github.com/Azure/azure-dev)
- [Azure Developer Community](https://techcommunity.microsoft.com/t5/azure-developer-community/ct-p/AzureDevCommunity)
- [Stack Overflow — azure-developer-cli](https://stackoverflow.com/questions/tagged/azure-developer-cli)

### Шаблони и примери
- [Званична галерија шаблона](https://azure.github.io/awesome-azd/)
- [Шаблони које је допринела заједница](https://github.com/Azure/awesome-azd)
- [Изворни код Todo шаблона](https://github.com/Azure-Samples/todo-nodejs-mongo)

---

**Честитамо што сте завршили први azd пројекат!** Сада сте спремни да са сигурношћу правите и примењујете сјајне апликације на Azure-у.

---

**Навигација по поглављима:**
- **📚 Почетна страница курса**: [AZD за почетнике](../../README.md)
- **📖 Тренутно поглавље**: Поглавље 1 — Основе и брзи почетак
- **⬅️ Претходно**: [Инсталација и подешавање](installation.md)
- **➡️ Следеће**: [Донесите сопствену апликацију](bring-your-own-app.md)
- **🚀 Следеће поглавље**: [Поглавље 2: Развој на првом месту са вештачком интелигенцијом](../chapter-02-ai-development/microsoft-foundry-integration.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->