# Микросервиси са две услуге — Azure Container Apps

**Ниво:** Средњи · **Време:** 45–60 минута укључујући подешавање

Овај образовни пример реализује **Node.js API Gateway** и **Python услугу за производе само за читање**.
Укључени су изворни код, Dockerfiles, Bicep и конфигурација azd.
Није систем прилагођен за производњу.

## Шта ћете научити

- Деплојовати две услуге независно.
- Користити интерни backend FQDN преко HTTPS-а.
- Верификовати одговоре за успех, није пронађено и недоступну услугу.
- Разумети телеметрију и границе самосталног скалирања.

```mermaid
flowchart LR
    Client -->|HTTPS| Gateway[Public Node.js gateway — port 8080]
    Gateway -->|HTTPS internal FQDN| Product[Internal Python product API — port 8000]
    Gateway -. request/dependency telemetry .-> Insights[Application Insights]
    Product -. OpenTelemetry requests/dependencies/logs .-> Insights
```

Каталог производа садржи пет фиксних производа у меморији. Нема **POST,
PUT или DELETE руковаоца**, базе података, Service Bus-а, услуге за наруџбине/кориснике/обавештења,
C# или Go кода. То су будуће идеје за развој, а не укључене функције.
Гатеwај не аутентификује кориснике; интерни улаз није замена
за ауторизацију апликације.

## Захтеви

Довршите [један Flask API](../../../../../examples/container-app/simple-flask-api) прво.
Инсталирајте актуелну стабилну верзију алатке azd (потврђено издање од 2026-12-10: 1.40.1), Azure CLI,
и Docker са покренутим демоном. Потребни су вам Azure претплата и дозволе за ресурсно
креирање и доделу улога, као и регионална квота за Container Apps.

```bash
azd version
az version
docker info
azd auth login
az login
```

Користите исту претплату у оба CLI алата. Испод су команде за Bash.

## Деплој и верификација

Из корена репозиторијума:

```bash
cd examples/container-app/microservices
azd env new microservices-demo
azd up
GATEWAY_URL=$(azd env get-value API_GATEWAY_URL)
RG_NAME=$(azd env get-value AZURE_RESOURCE_GROUP)
GATEWAY_NAME=$(azd env get-value API_GATEWAY_NAME)
PRODUCT_NAME=$(azd env get-value PRODUCT_SERVICE_NAME)

curl --fail-with-body "${GATEWAY_URL}/health"
curl --fail-with-body "${GATEWAY_URL}/api/products"
curl --fail-with-body "${GATEWAY_URL}/api/products/1"
curl -i "${GATEWAY_URL}/api/products/999"
```

**Успех:** health 200; list 200 са **пет** производа; производ 1 је лаптоп
цена 999.99, залиха 50; непознати производ враћа 404.
Описаније су укључене у одговорима; времески ознаке варирају.

Почетно распоређивање користи јавне hello-world слике на порту 80 тако да не покушава
да повуче непостојеће слике из празног регистра. Модули Bicep специфични за услуге
и параметарске датотеке замењују их са изграђеним сликама и портовима/проверама током
`azd deploy`. Главни параметри задржавају име објављене слике за касније распоређивање.

За интеграцију, главни улази остају `environmentName`, `location`,
`apiGatewayImage`, а `productServiceImage`.
`SERVICE_API_GATEWAY_IMAGE_NAME` и `SERVICE_PRODUCT_SERVICE_IMAGE_NAME`.
Параметри услуге користе `AZURE_CONTAINER_ENVIRONMENT_NAME`,
`AZURE_CONTAINER_REGISTRY_NAME`, `APPLICATIONINSIGHTS_NAME`, `API_GATEWAY_NAME`,
`PRODUCT_SERVICE_NAME`, а `PRODUCT_SERVICE_HOST` излази. Крајња тачка регистра
је `AZURE_CONTAINER_REGISTRY_ENDPOINT`; јавна крајња тачка за верификацију је
`API_GATEWAY_URL`. `PRODUCT_SERVICE_URL` је интерни HTTPS URL.
Корисник не доставља нове акредитиве нити параметре за обезбеђивање.

## Услуге и мрежа

| Услуга | Изложени крајњи поенти | Подразумевани ресурси |
|---|---|---|
| Гатеwај | GET `/`, `/health`, `/api/products`, `/api/products/:id` | 1 vCPU, 2 GiB, 2–20 реплика |
| Производ | GET `/`, `/health`, `/products`, `/products/<id>` | 0.5 vCPU, 1 GiB, 1–10 реплика |

Произвођачки улаз има `external: false` и `allowInsecure: false`. Bicep убацује
`PRODUCT_SERVICE_URL=https://<actual-internal-fqdn>` у гатеwај. HTTP би
пренаменио; HTTPS одговара конфигурисаном улазу. Кратко DNS име мора да одговара
**стварном имену Container App-а**, а не логичком кључу услуге `product-service`.
Немојте покушавати да позивате интерну URL адресу директно са вашег лаптопа.

Временско ограничење гејтвеја за позиве производа износи пет секунди. Недостајући ИД-ови производа
прослеђују се као 404; грешке у преносу/остале грешке позадинског система враћају 503. Гејтвеј
`/health` проверава само гејтвеј, а не доступност позадинског система.
Одговори не откривају адресе позадинског система нити детаље о изузецима. Неисправан JSON
враћа 400, JSON тело превелике величине враћа 413, а за непознате руте враћа се JSON 404.

## Датотеке и конфигурација

```text
azure.yaml
infra/main.bicep
infra/main.parameters.json
infra/abbreviations.json
infra/core/container-apps-environment.bicep
infra/core/monitor.bicep
infra/app/api-gateway.bicep
infra/app/api-gateway.parameters.json
infra/app/product-service.bicep
infra/app/product-service.parameters.json
src/api-gateway/{app.js,app.test.js,telemetry.test.js,package.json,package-lock.json,Dockerfile}
src/product-service/{main.py,requirements.txt,Dockerfile}
```

Скалирање, ЦПУ/меморија, портови и контроле су подешени у `infra/app/*.bicep`. Промените те
датотеке и покрените `azd up` да примените инфраструктуру и поново распоредите. Нема
`GATEWAY_MAX_REPLICAS` параметра променљиве окружења у овом примеру.

За промене само кода:

```bash
azd deploy product-service
azd deploy api-gateway
```

Node слика користи Node 26 LTS; Python слика користи Python 3.15, што испуњава
Microsoft OpenTelemetry 1.6.0 `Python >=3.10` захтев.
`0.0.0.0`./Ingress провере користе порт 8080 (гејтвеј) и 8000 (производ), тим редом.
Приватно преузимање слика користи одвојене управљане идентитете са опсегом ограниченим на регистар `AcrPull`,
а не лозинке администратора регистра. Налог администратора регистра је онемогућен.

За локалне тестове регресије изворног кода користите Python 3.15 и Node.js 26.12.1 или новију верзију из серије 26.x:

```bash
python -m venv .venv
source .venv/bin/activate  # PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r src/product-service/requirements.txt
python -m unittest discover -s src/product-service -p 'test_main.py' -v
cd src/api-gateway
npm ci
npm test
```

Очекује се да прође шест тестова производа и осам Node резултата тестирања. Тестови гејтвеја
проверавају локални тестни бекенд, укључујући временско ограничење, прекид везе, грешку 500 са бекенда,
грешку 404, неважеће ID-ове, неисправан JSON и превелики унос. За њих нису потребни Azure
акредитиви. Регресиони тестови са омогућеном телеметријом такође тестирају стварне SDK-ове у новим
процесима и локално бележе распоне уместо да их шаљу у Azure.
Погледајте [водич за верзије и HTTP тестирање](../README.md#versions-and-local-regression-checks)
за тачна стабилна издања, званичне изворе и опционе аргументе за изградњу са пресликавањем пакета.

## Локални развој са Docker-ом

Покрените из овог директоријума примерка. Користите дефинисану мрежу корисника, **не `localhost`
са једног контејнера да бисте приступили другом**:

```bash
docker network create azd-microservices-demo
docker build -t local-product ./src/product-service
docker build -t local-gateway ./src/api-gateway
docker run -d --name azd-product --network azd-microservices-demo \
  -p 127.0.0.1:8001:8000 local-product
docker run -d --name azd-gateway --network azd-microservices-demo \
  -p 127.0.0.1:8080:8080 -e PRODUCT_SERVICE_URL=http://azd-product:8000 local-gateway
curl --fail-with-body http://localhost:8080/api/products
```

Очекује се: пет производа. HTTP се користи само за ову локалну Docker мрежу.

```bash
docker stop azd-product azd-gateway
docker rm azd-product azd-gateway
docker network rm azd-microservices-demo
```

## Мониторинг

```bash
az containerapp logs show --name "$GATEWAY_NAME" --resource-group "$RG_NAME" --follow
# In a separate terminal:
az containerapp logs show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" --tail 100
```

`azd monitor --logs` отвара приказ портала; не стримује журнали терминала.
Node SDK мора да се покрене **пре него што се учитају Express и Axios**. Application
Insights 3.17.1 подржава тестирано окружење извршавања Node.js 26.15.0 (његов опсег Node 26 engine-а
је `^26.12.1`). npm overrides намерно задржавају његов exporter на
`1.0.0-beta.47`, што одговара зависности у Azure Monitor 1.21.0, и OpenTelemetry API
на `1.9.1`, у оквиру peer опсега SDK-а 2.x. Exporter `beta.48` уводи зависности SDK-а 3.x
зависности; допуштање обе генерације API-ја у овом графу изазвало је грешке при регистрацији
и no-op провајдера трагача. Задржите ова ограничења компатибилности док
ажурирање SDK-а не прође регресионо тестирање омогућене телеметрије.
Поставка override-а за HTTP instrumentation фиксира `@opentelemetry/instrumentation-http` на
`0.222.0` како би се отклонио [CVE-2026-128080](https://github.com/advisories/GHSA-3v2p-hm54-8qcq).
Ово издање уклања познате осетљиве параметре упита, као што су акредитиви потписаних URL-ова
из span-ова долазних захтева. Регресиона провера телеметрије проверава ово
уклањање уз очување неосетљивих параметара упита.

Node SDK прикупља захтеве гејтвеја/зависности. Python користи подржани
`microsoft-opentelemetry` distro, а не застарели OpenCensus. Пре него што се креира Flask,
`use_microsoft_opentelemetry(enable_azure_monitor=True, logger_name=__name__)`
конфигурише аутоматску инструментацију Flask захтева, подржану зависносну
инструментацију и евиденције апликације. Увезите `Flask` **после** тог позива:
инструментатор замењује `flask.Flask`, па ранији `from flask import Flask`
задржава класу без инструментације чак и ако логовање и HTTP зависности функционишу.
distro чита
`APPLICATIONINSIGHTS_CONNECTION_STRING` из окружења, убризгану као
тајну у Container Apps помоћу Bicep-а. Телеметријски извозник се не покреће ако та вредност
недостаје, па локални тестови раде ван мреже. Инструментација за Node и Python треба да
преноси стандардни контекст праћења; унос података у Azure и корелација између сервиса
и даље захтевају проверу при распоређивању.

Долазни HTTP SERVER распони треба да попуњавају `requests`; одлазни HTTP CLIENT
распони попуњавају `dependencies`. Python `logger.info` поруке попуњавају `traces`,
не `requests`, чак и када њихов текст гласи „Request“. Gateway `console.log`
поруке остају stdout евиденције; телеметрија конзоле није омогућена. Узорковање и
кашњење при уносу значе да ове табеле не морају нужно имати исти број редова.
Неподешена променљива извршног окружења `OTEL_SERVICE_NAME` даје резервну улогу као што је
`unknown_service:python3.15`; само по себи не значи да је праћење захтева неисправно.
Та променљива окружења тренутно се не убацује путем Bicep нити мапира из azd env.

У Application Insights Logs, генеришите захтеве и прегледајте:

```kusto
requests
| where timestamp > ago(1h)
| where name contains "products"
| summarize RequestCount=count(), AvgDuration=avg(duration) by bin(timestamp, 5m)
```

За поруке Python апликације:

```kusto
traces
| where timestamp > ago(1h)
| where message contains "products"
| project timestamp, message, severityLevel
```

Допустите кашњење при пријему и узорковање; не очекујте тачан број захтева или
загарантовано кашњење. Нема прилагођених упозорења или контролних табли.

## Практичне вежбе

### Вежба 1: Измена каталога

**Полазна тачка:** `src/product-service/main.py`.
**Циљ:** проверити независно распоређивање услуге.
Промените залиху лаптопа са 50 на 49 у фиксној `products` листи, покрените
`azd deploy product-service`, затим захтевајте `${GATEWAY_URL}/api/products/1`.

**Критеријум успеха / решење:** HTTP 200 са `"stock":49`. Вратите на 50 и поново деплојујте.
**Уобичајен проблем:** уређивање гатеwаја уместо услуге која има каталог.
Ово мења изворни податак, а не перзистентну базу залиха.

### Вежба 2: Провера конфигурације реплика

**Полазна тачка:** `infra/app/product-service.bicep`.
**Циљ:** посматрати промену инфраструктуре без нагађања о аутоматском скалирању.
Промените `minReplicas: 1` у `minReplicas: 2`, покрените `azd up`, затим:

```bash
az containerapp show --name "$PRODUCT_NAME" --resource-group "$RG_NAME" \
  --query properties.template.scale -o json
```

**Критеријум успеха:** конфигурисани минимум је 2 а максимум остаје 10.
Вратите минимум 1 и покрените `azd up`.
**Уобичајен проблем:** само `azd deploy` не примењује промене на неповезану заједничку
инфраструктуру. Не постављајте `maxReplicas` на нулу као симулацију неуспеха.
Ово верификује конфигурацију, а не тест оптерећења или загарантовану тренутну број реплика.

### Вежба 3: Тестирајте руковање недоступном услугом локално

**Полазна тачка:** оба локална Docker контејнера горе раде.
**Циљ:** разликовати неуспех бекенда од непостојећег производа.
Стопирајте само продукт контејнер:

```bash
docker stop azd-product
curl -i http://localhost:8080/api/products
docker start azd-product
curl --fail-with-body http://localhost:8080/api/products
```

**Критеријум успеха:** док је заустављен, гатеwај враћа 503 са
`"error":"Product service unavailable"`; након поновног покретања листа враћа 200.
Поново покушајте након кратког кашњења при покретању ако је потребно.
**Уобичајен проблем:** заустављање гатеwаја тестира другачији неуспех (нема HTTP одговора).

## Трошкови и произвођачке празнине

Подразумеване минималне реплике одржавају рачунар у раду. Регистар и мониторинг такође наплаћују
трошкове. Не постоји проверена фиксна укупна цена од 50$ месечно: процените регионални ЦПУ/меморију,
сате реплике, захтеве, регистар и задржавање лога у
[Azure pricing calculator](https://azure.microsoft.com/pricing/calculator/).
Брзо обришите ресурсе за учење када завршите.

Рад на продукционом окружењу обухвата аутентификацију/ауторизацију, управљане идентитете ограниченог опсега,
трајне податке, валидацију уноса/и одговора, проверу опсервабилности,
тестирање оптерећења/и отказа, CI/CD, упозорења и поступке опоравка. Додавање наруџбеног
сервиса, реда чекања или базе података представља засебан задатак имплементације, а не завршену
вежбу или функцију која је већ доступна овде.

## Решавање проблема и чишћење

- **Слика није пронађена током почетног обезбеђивања:** почетно покретање треба да користи јавну слику;
  проверите подразумеване вредности главног параметра слике и мапирања у модулу за постављање.
- **503 за производе:** проверите евиденције производа, ревизију слике и интерни HTTPS URL који је уметнут.
- **404 неочекивана путања:** API производа је само за читање; проверите руту, а не непостојећи CRUD обрађивач.
- **Нема телеметрије:** проверите стрингове за повезивање током извршавања, а да их не откријете, и
  узмите у обзир кашњење при пријему података. Потврдите да је променљива окружења за стринг за повезивање
  присутна пре покретања; локална покретања намерно остављају телеметрију онемогућеном.
  Покретање SDK-а треба да остане пре увоза оквира; инсталирајте закључану датотеку зависности предату у репозиторијум
  помоћу `npm ci`; мешовите генерације API-ја OpenTelemetry могу неприметно да онемогуће
  Node провајдера. Само евидентирање трагова не доказује инструментацију Flask захтева.

Из овог директоријума примера:

```bash
azd down
```

Прегледајте упите за брисање и проверите да ли је специјализована ресурсна група уклоњена.

[Претходно: Flask API](../../../../../examples/container-app/simple-flask-api) · [Следеће: Database app](../../../../../examples/database-app) ·
[Развој AI](../../../docs/chapter-02-ai-development/README.md) ·
[Почетак курса](../../../README.md) · [Пријави проблем](https://github.com/microsoft/AZD-for-beginners/issues)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->