# Flask и Azure SQL на App Service

**Ниво:** Средњи · **Време:** 30–60 минута након испуњавања предуслова

Поставите Flask API само за читање помоћу Azure Developer CLI (`azd`). Овај пример користи
Microsoft Entra токене уместо SQL лозинки. Управљани идентитет је Azure
идентитет додељен вашој апликацији; Azure обезбеђује његове акредитиве.

Исти **Dockerfile функционише локално и у Linux App Service-у**. За разлику од примене изворног/ZIP
пакета, ово инсталира стварни системски драјвер Microsoft SQL ODBC-а, као и
Python пакете. Ни лозинке, ни API кључеви, ни акредитиви администратора регистра нису
потребни.

## Шта ћете научити

Обезбедићете инфраструктуру и иницијализовати базу података као администратор задужен за примену
а затим покренути API као засебан идентитет са приступом само за читање.

Такође ћете разликовати производ који недостаје (404) од прекида рада базе података (503 на
ендпоинту за проверу спремности), и покретати локалне тестове без Azure претплате.

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service container — Flask]
    Web -->|Entra managed identity + encrypted ODBC| SQL[Azure SQL — products]
    Bootstrap[Deployer's CLI identity — bootstrap only] --> SQL
    ACR[Container Registry] -->|Managed identity pull| Web
    Web -. OpenTelemetry requests and application logs .-> AI[Application Insights]
```

Ресурси: наменска група ресурса, B1 Linux App Service план, веб-апликација у контејнеру,
основни Azure Container Registry, идентитет којим управља корисник, Entra-искључиво SQL
сервер, SQL база података нивоа Basic од 2 GB, Application Insights и Log Analytics.

## Предуслови

За деплојовање инсталирајте алатке наведене у наставку. Docker мора да покреће Linux контејнере.
Python на хосту покреће само deployment hook-ове из стандардне библиотеке; не требају му
Flask, pyodbc нити локално инсталирани ODBC драјвер.

Користите **исти Azure налог, истог закупца и исту претплату** за `az` и `azd`.
Подразумевани шаблон очекује корисника који је особа за примену, а не CI сервисни принципал.

• **Azure Developer CLI:** Стабилна верзија `azd` **1.40.1 или новија**, са подршком за примену контејнера у App Service-у.
• **Azure CLI:** Пријавите се идентитетом који може да постане SQL Entra администратор.
• **Docker:** Изградите и покрећите Linux `amd64` контејнере, укључујући и на развојним машинама са ARM архитектуром.
• **Python:** Python 3.10+ на хосту за hook-ове; слика апликације користи **3.15.3**, најновије стабилно издање проверено 2026-12-10.
• **PowerShell 7:** Потребно за Windows azd hook-ове. POSIX hook-ови користе `sh` и `python3`.
• **Azure дозволе:** Креирање ресурса и `Microsoft.Authorization/roleAssignments/write`, на пример Contributor и Role Based Access Control Administrator на нивоу опсега примене. Процес обезбеђивања додељује апликацији AcrPull са опсегом ACR, а ономе ко врши примену AcrPush.
• **Умрежавање:** Знајте јавну излазну IPv4 адресу своје машине. VPN или корпоративни прокси могу да промене адресу коју SQL види.

```powershell
azd version
az version
docker version
azd auth login
az login
```

Python зависности су фиксиране на стабилна издања проверена 2026-12-10:
Flask 3.1.3, pyodbc 5.5.0, Gunicorn 27.0.1, azure-identity 1.27.1 и
microsoft-opentelemetry 1.6.0. Слика користи Debian 13 (Trixie), који подржава
Microsoft ODBC Driver 18 и инсталира актуелни `msodbcsql18` пакет из
Microsoft-овог складишта за Debian 13. Приликом изградње прихвата се EULA лиценца тог управљачког програма.
Docker изградња подразумевано користи јавни индекс PyPI; `PYTHON_PACKAGE_INDEX` је
опциони аргумент изградње за поуздано HTTPS огледало пакета неке организације.
Никада не уносите акредитиве за огледало у аргументе изградње.

## Поставите и иницијализујте

Следеће команде користе PowerShell из корена спремишта. Наведите своју
јавну IPv4 адресу приватно; немојте уносити информације о налогу или токене у
Git, пријаве проблема или евиденције. `azd` чува вредности окружења у занемареном `.azure`
директоријуму.

Обезбеђивање ресурса мења Azure ресурсе и креира документована додељивања улога.
Прегледајте шаблон и трошкове пре него што га покренете.

```powershell
Set-Location examples\database-app
azd env new sql-demo
azd env set SQL_CLIENT_IP (Read-Host "Your public outbound IPv4 address")
azd provision
azd deploy
$WebUrl = azd env get-value WEB_APP_URI
```

Izaberite podržani region kada se to zatraži. `AZURE_PRINCIPAL_ID`, koji obezbeđuje azd,
postaje SQL Entra administrator. Autentifikacija SQL lozinkom je onemogućena.
Obezbeđivanje resursa ostavlja nerešenu referencu na sliku kontejnera; sajt počinje da pruža
aplikaciju tek nakon što `azd deploy` izgradi, otpremi i izabere svoju sliku.

Тај `postprovision` хук:

1. Pravi lokalnu kopiju slike aplikacije sa jedinstvenom oznakom.
2. Preuzima pristupni token sa opsegom za SQL iz sesije Azure CLI-ja, koristeći
   obezbeđenu pretplatu.
3. Prosleđuje taj token kratkotrajnom kontejneru preko **stdin**, a ne kao argumente komande,
   datoteku okruženja, sloj slike ili izlazne vrednosti primene.
4. Kreira `dbo.products` i unosi pet redova samo ako je tabela prazna.
5. Kreira korisnika baze podataka ograničenog na bazu za upravljani identitet aplikacije i dodeljuje
   **SELECT nad `dbo.products` isključivo**. Izričito kreiranje zasnovano na SID-u ne zahteva
   dozvole za čitanje direktorijuma za identitet SQL servera. Za `TYPE = E`
   upravljane identitete, ovaj SID kodira **ID klijenta**, a ne njegov
   ID/objekta principala. Skripta čita `WEB_IDENTITY_CLIENT_ID`; aplikacija bira
   isti identitet preko `AZURE_CLIENT_ID`. ID-ovi principala ostaju ispravni za
   dodelе Azure uloga, ali ih ne treba koristiti za ovaj SID u SQL-u.
6. Potvrđuje transakciju атомично или отклања измене у случају грешке, а затим уклања свој контејнер и
   слику са јединственом ознаком. Трансакциона закључавајућа брава апликације серијализује покретања процеса иницијализације.
   Власништво над трансакцијом остаје на страни ODBC-а (`autocommit=False` и
   `commit()`/`rollback()`); не додаје се експлицитни SQL `BEGIN TRANSACTION` поврх тога.
   Успех се бележи тек по завршетку потврде трансакције и затварања везе.

Aplikacija pri pokretanju nikada ne inicijalizuje šemu niti unosi podatke i nema DDL/dozvole za upis
dozvole. Gunicorn samo opslužuje zahteve. Bootstrap nakratko ponavlja pokušaje dok SQL ne bude
spreman. Ako ne uspe, proverite identitet CLI-ja, SQL Entra administratora i
adresu zaštitnog zida, pa pokušajte ponovo:

```powershell
azd hooks run postprovision
azd deploy
```

Брисање/замена идентитета апликације неће неприметно пресликати постојећег
SQL корисника: иницијализација не успева како би администратор могао прво да прегледа тог корисника.
Миграција са старије верзије овог примера засноване на лозинкама треба да користи
**ново azd окружење**; конвертовање аутентификације и корисника постојећег сервера
представља засебну административну миграцију.

## Проверите објављени API

Након постављања, позовите крајње тачке наведене у наставку. API нема кориснички интерфејс у прегледачу нити подршку за упис
преко рута. Празна табела је исправна; у неизмењеној бази података требало би да видите пет
производа.

`/health` проверава да ли апликација може да изврши упит над **стварном табелом производа**, а не само
да отвори везу. Зато открива одсуство шеме и дозволе за SELECT
као и грешке при повезивању.

```powershell
curl.exe --fail-with-body "$WebUrl/"
curl.exe --fail-with-body "$WebUrl/health"
curl.exe --fail-with-body "$WebUrl/products"
curl.exe --fail-with-body "$WebUrl/products/1"
curl.exe -i "$WebUrl/products/999"
```

Očekivano: početna stranica 200; provera ispravnosti 200 sa `status: healthy`; pet proizvoda; Laptop po ceni
1299.99; nepostojeći ID 404. Greška baze podataka vraća 503 za proveru ispravnosti i 500 za upit,
uz generičke greške koje ne otkrivaju detalje veze/naloga.

## Локална валидација без Azure

Ове команде изграђују стварно извршно окружење и покрећу јединичне тестове стандардне библиотеке.
Тестови симулирају SQL везе и акредитиве, **а не** Flask рутирање или одговорну
серијализацију. Није потребно пријављивање у Azure, SQL услуга, тајна или одредиште телеметрије
.

HTTP фикстура у наставку изричито користи **симулирани SQL**: она проверава Gunicorn и
HTTP уговор, а не аутентификацију на Azure SQL-у нити SQL синтаксу. Тестне датотеке су искључене
из слике апликације.

```powershell
docker build --platform linux/amd64 -t database-app:local .\src\web
$Sample = (Get-Location).Path
docker run --rm --platform linux/amd64 --mount "type=bind,source=$Sample,target=/sample,readonly" `
  database-app:local python -m unittest discover -s /sample/tests -v
```

За пробну проверу локалног HTTP сервера уживо, изаберите јединствен назив контејнера и слободан порт:

```powershell
$Name = "database-app-mock-$([guid]::NewGuid().ToString('N').Substring(0,12))"
docker run -d --platform linux/amd64 --name $Name -p 127.0.0.1:18080:8000 `
  --mount "type=bind,source=$Sample\tests,target=/tests,readonly" `
  database-app:local gunicorn --bind 0.0.0.0:8000 --pythonpath /app `
  --chdir /tests mock_wsgi:application
try {
    curl.exe --fail-with-body http://127.0.0.1:18080/health
    curl.exe --fail-with-body http://127.0.0.1:18080/products
} finally {
    docker rm -f $Name
}
```

Sačekajte trenutak da se Gunicorn pokrene pre slanja zahteva. Da biste proverili neuspehe,
pokrenite sliku uobičajeno **bez SQL podešavanja**: `/` ostaje 200 i `/health`
vraća 503. Namerno ne postoji prekidač tokom izvršavanja koji omogućava lažnu bazu podataka.

Компилирајте инфраструктуру без обезбеђивања ресурса:

```powershell
az bicep build --file .\infra\main.bicep --stdout | Out-Null
```

## Локални развој са правим SQL-ом

За изворни развој користите инсталирани Python 3.15 и Microsoft ODBC Driver 18.
Апликација користи ваш идентитет из Azure CLI-ја када `AZURE_CLIENT_ID` није подешена. Azure поставља
ту променљиву на додељени управљани идентитет у распоређеном контејнеру.

Пријавите се као унапред конфигурисани SQL Entra администратор или замолите администратора
да креира посебног корисника за програмера са одговарајућим дозволама за базу података. Уверите се
да се правило заштитног зида за програмере подудара са вашом тренутном излазном адресом.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --index-url https://pypi.org/simple -r .\src\web\requirements.txt
$env:SQL_SERVER = azd env get-value SQL_SERVER
$env:SQL_DATABASE = azd env get-value SQL_DATABASE
Remove-Item Env:AZURE_CLIENT_ID -ErrorAction SilentlyContinue
python .\src\web\app.py
```

`.env.sample` је референца, **не учитава се аутоматски**. Апликација прави
шифровану ниску за повезивање из одвојених подешавања за име хоста/и базе података и обезбеђује
свеж Entra приступни токен за сваку везу. Обједињавање ODBC веза је онемогућено, тако да
затворене везе аутентификоване токеном не могу неочекивано поново да се користе.

## Надгледање и решавање проблема

Апликација користи **Microsoft OpenTelemetry Distro**, који сада препоручује
Microsoft Learn за нову инструментацију у Python-у и миграције са OpenCensus-а.
Иницијализује се пре Flask-а и бира само именовани `database_app` logger
Подешавања за Application Insights задају се путем инфраструктуре, а не чувају се у репозиторијуму као
стрингови за повезивање нити се приказују као излазни подаци о примени.

Аутоматска телеметрија Flask захтева и именовани дневници апликације су омогућени када
`APPLICATIONINSIGHTS_CONNECTION_STRING` је присутно. Ово **не** конфигурише
SQL ревизију, SQL опсеге зависности, упозорења или приватно умрежавање. Локални тестови
остављају телеметрију онемогућеном. Немојте иницијализовати и Microsoft и Azure Monitor
дистрибуције у истом процесу нити омогућавати дуплирано аутоматско инструментовање App Service-а.

Након захтева, прегледајте евиденције у услузи Application Insights, узимајући у обзир кашњење при уносу:

```kusto
requests
| where timestamp > ago(1h)
| project timestamp, name, resultCode, success
```

• **Постављање слике не успева:** Проверите верзију azd-а, Docker, излазну вредност крајње тачке ACR-а и пропагацију доделе улоге у регистру. Поновите `azd deploy` након пропагације; немојте омогућавати администраторске лозинке за регистар.
• **ODBC грешке:** Слика инсталира Driver 18 и `libgssapi-krb5-2`. За изворни развој потребан је исти подржани управљачки програм; сама инсталација pyodbc-а није довољна.
• **Почетно подешавање не успева:** Потврдите да се CLI идентитет и претплата подударају са онима у azd-у, проверите `SQL_CLIENT_IP`, а затим поново покрените hook. Hook намерно потискује необрађене изузетке повезане са акредитивима/управљачког програма.
  Грешке приказују само SQLSTATE и нумеричке кодове SQL грешака, никада поруку управљачког програма
  проширења. SQLSTATE `42000` са SQL кодом `40615` означава да је SQL заштитни зид одбио приступ.
  HTTPS услуга за приказ echo-IP адресе којој се приступа преко проксија може да пријави другу јавну
  IP адресу од одлазне адресе коју користи SQL/TDS везу. Проверите стварну
  излазну адресу SQL клијента приватно и дозволите само ту тачну IPv4 адресу;
  никада не проширујте правила заштитног зида на све адресе клијената ради решавања проблема.
• **Провера исправности 503:** Проверите шему, SID садржаног корисника, дозволу SELECT и SQL заштитни зид. Никада не искључујте проверу TLS-а да бисте заобишли грешку везе.
  Евиденције извршавања садрже само SQLSTATE и нумеричке SQL кодове. Код грешака при пријављивању,
  проверите да ли SQL SID кодира **ID клијента**.
  Почетно подешавање намерно одбија постојећег корисника са другачијим SID-ом; један
  администратор мора да прегледа и поново направи тог примерног корисника, уместо да га неприметно
  пресликава.
• **Промене шеме:** Ажурирајте административне миграције за почетно подешавање/и поново покрените hook. `azd deploy` саме по себи намерно не могу да мењају шему.

## Вежбе, трошкови и чишћење

Пробајте ID производа који не постоји, а затим путем SQL Query
Editor-а као администратор. `/products/1` требало би да врати `0.0`, а не `null`.
Након тога вратите првобитну цену. Не вежбајте на продукционим подацима.

B1 App Service, Basic SQL и Basic ACR подразумевају текуће трошкове; Log Analytics
унос података и складиштење могу додатно да коштају. Заустављање веб-апликације не прекида трошкове App Service
плана. Погледајте [калкулатор цена](https://azure.microsoft.com/pricing/calculator/).

**Пречице за наставу:** Јавно умрежавање за SQL је омогућено. `AllowAzureServices`
омогућава саобраћај из Azure-а из претплата других корисника, као и
овој апликацији, и даље уз Entra ауторизацију. `DeveloperBootstrap` дозвољава вашој
једној наведеној IP адреси и остаје сачувано, тако да поновно покретање bootstrap-а/функционише за локални развој.
Уклоните то правило када више није потребно или уклоните цео пример помоћу azd.
Продукцији су потребни и аутентификација API-ја и приватно/умрежавање ограниченог опсега, формалне
миграције, преглед могућности праћења, тестирање прављења резервних копија/и опоравка, као и ажурирања зависности.

```powershell
$Group = azd env get-value AZURE_RESOURCE_GROUP
$Server = azd env get-value SQL_SERVER_NAME
az sql server firewall-rule delete -g $Group -s $Server -n DeveloperBootstrap
# A future azd provision recreates the declared firewall rule.
azd down
```

Прегледајте упит за брисање и уклоните само ресурсе намењене узорку.
Уклоните сопствену локалну пробну слику командом `docker image rm database-app:local`.

## Званични извори

Implementacija je pregledana u odnosu na ove izvore dana **2026-12-10**.
primena u oblaku, Entra autentifikacija/dozvole i prikupljanje telemetrije i dalje
zahtevaju stvarnu pretplatu da bi se proverile; lokalni imitacioni objekti to ne dokazuju.

• [Стабилна издања Python-а](https://www.python.org/downloads/)
• [Microsoft OpenTelemetry: подешавање за Python](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)
• [Изворни код дистрибуције Microsoft OpenTelemetry](https://github.com/microsoft/opentelemetry-distro-python)
• [Контејнери услуге App Service са azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/app-service-containers)
• [Куке за azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility)
• [ODBC Driver 18 на Linux-у](https://learn.microsoft.com/sql/connect/odbc/linux-mac/installing-the-microsoft-odbc-driver-for-sql-server)
• [ODBC токени за приступ Entra](https://learn.microsoft.com/sql/connect/odbc/using-azure-active-directory)
• [CREATE USER са SID и TYPE](https://learn.microsoft.com/sql/t-sql/statements/create-user-transact-sql)
• [Конфигурација Entra за Azure SQL](https://learn.microsoft.com/azure/azure-sql/database/authentication-aad-configure)

[Примери контејнера](../../../../examples/container-app) · [Почетна страница курса](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->