# Flask ir Azure SQL „App Service“

**Lygis:** Vidutinis · **Laikas:** 30–60 minučių po būtinųjų sąlygų įvykdymo

Įdiekite tik skaitymui skirtą Flask API naudodami Azure Developer CLI (`azd`). Šiame pavyzdyje naudojami
Microsoft Entra prieigos raktai, o ne SQL slaptažodžiai. Valdoma tapatybė yra Azure
tapatybė, priskirta jūsų programai; Azure pateikia jos kredencialus.

Tas **pats Dockerfile veikia lokaliai ir Linux App Service**. Skirtingai nuo šaltinio/ZIP
diegimas, čia įdiegiama tikroji Microsoft SQL ODBC sistemos tvarkyklė, taip pat
Python paketai. Slaptažodžių, API raktų ar registro administratoriaus prisijungimo duomenų
nereikia.

## Ko išmoksite

Jūs parūpinsite infrastruktūrą, inicijuosite duomenų bazę kaip diegimo
administratorius, o tada paleisite API naudodami atskirą tapatybę, turinčią tik skaitymo teises.

Taip pat atskirsite trūkstamą produktą (404) nuo duomenų bazės veikimo sutrikimo (503
pasirengimo patikros galiniame taške), ir atliksite vietinius testus neturėdami Azure prenumeratos.

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service container — Flask]
    Web -->|Entra managed identity + encrypted ODBC| SQL[Azure SQL — products]
    Bootstrap[Deployer's CLI identity — bootstrap only] --> SQL
    ACR[Container Registry] -->|Managed identity pull| Web
    Web -. OpenTelemetry requests and application logs .-> AI[Application Insights]
```

Ištekliai: dedikuota išteklių grupė, B1 Linux App Service planas, konteinerių žiniatinklio programa,
Basic Azure Container Registry, naudotojo priskirta valdoma tapatybė, tik Entra autentifikavimui skirtas SQL
serveris, Basic 2 GB SQL duomenų bazė, Application Insights ir Log Analytics.

## Išankstinės sąlygos

Diegimui įdiekite toliau nurodytus įrankius. Docker turi veikti su Linux konteineriais.
Pagrindinio kompiuterio Python naudojamas tik diegimo kabliukams, kuriems pakanka standartinės bibliotekos; jam nereikia
Flask, pyodbc ar vietoje įdiegtos ODBC tvarkyklės.

Naudokite tą **pačią „Azure“ paskyrą, tenantą ir prenumeratą** skirtą `az` ir `azd`.
Numatytasis šablonas skirtas žmogui, kuris diegia, o ne CI paslaugos pagrindinei tarnybai.

• **Azure Developer CLI:** Stabili `azd` **1.40.1 arba naujesnė**, su App Service konteinerių diegimo palaikymu.
• **Azure CLI:** Prisijunkite naudodami tapatybę, kuri gali tapti SQL Entra administratoriumi.
• **Docker:** Kurkite ir paleiskite Linux `amd64` konteinerius, įskaitant ARM kūrimo įrenginiuose.
• **Python:** Python 3.10+ pagrindiniame kompiuteryje kabliukams; programos atvaizde naudojama **3.15.3**, naujausia stabili versija, patikrinta 2026-12-10.
• **PowerShell 7:** Reikalinga Windows azd kabliukams. POSIX kabliukai naudoja `sh` ir `python3`.
• **Azure teisės:** Išteklių kūrimo teisės ir `Microsoft.Authorization/roleAssignments/write`, pavyzdžiui, Contributor ir Role Based Access Control Administrator diegimo apimtyje. Paruošiant išteklius programai priskiriamas ACR apimties AcrPull, o diegiančiajam – AcrPush.
• **Tinklo sąranka:** Žinokite savo kompiuterio viešąjį IPv4 adresą, iš kurio išeina srautas. VPN arba įmonės tarpinis serveris gali pakeisti SQL matomą adresą.

```powershell
azd version
az version
docker version
azd auth login
az login
```

Python priklausomybės pririštos prie stabilių leidimų, patikrintų 2026-12-10:
Flask 3.1.3, pyodbc 5.5.0, Gunicorn 27.0.1, azure-identity 1.27.1 ir
microsoft-opentelemetry 1.6.0. Atvaizdas naudoja Debian 13 (Trixie), palaikomą
Microsoft ODBC Driver 18, ir įdiegia naujausią `msodbcsql18` paketą iš
Microsoft Debian 13 saugyklos. Kuriant „Docker“ atvaizdą sutinkama su šio tvarkyklės EULA.
Pagal numatytuosius nustatymus „Docker“ atvaizdas kuriamas naudojant viešąjį PyPI indeksą; `PYTHON_PACKAGE_INDEX` yra
neprivalomas kūrimo argumentas, skirtas organizacijos patikimam HTTPS paketų veidrodžiui.
Niekada nenurodykite veidrodžio prisijungimo duomenų kūrimo argumentuose.

## Įdiegti ir inicijuoti

Toliau pateiktose komandose „PowerShell“ naudojamas iš saugyklos šakninio katalogo. Nurodykite savo
viešąjį IPv4 adresą privačiai; neįklijuokite paskyros informacijos ar prieigos raktų į
„Git“, problemas ar žurnalus. `azd` saugo aplinkos reikšmes ignoruojamame `.azure`
kataloge.

Išteklių parengimas pakeičia Azure išteklius ir sukuria dokumentuotus vaidmenų priskyrimus.
Prieš vykdydami peržiūrėkite šabloną ir įvertinkite su tuo susijusias išlaidas.

```powershell
Set-Location examples\database-app
azd env new sql-demo
azd env set SQL_CLIENT_IP (Read-Host "Your public outbound IPv4 address")
azd provision
azd deploy
$WebUrl = azd env get-value WEB_APP_URI
```

Kai būsite paraginti, pasirinkite palaikomą regioną. `AZURE_PRINCIPAL_ID`, kurį pateikia azd,
tampa SQL Entra administratoriumi. SQL slaptažodžio autentifikavimas išjungtas.
Parengus lieka laukianti konteinerio atvaizdo nuoroda; svetainė pradeda teikti
programą tik po to, kai `azd deploy` sukuria, išsiunčia ir parenka savo atvaizdą.

Šis `postprovision` kabliukas:

1. Sukuria lokalią programos atvaizdo kopiją su unikaliu žymeniu.
2. Iš jūsų Azure CLI seanso gauna SQL aprėpties prieigos atpažinimo žetoną, naudodamas
   parengtą prenumeratą.
3. Perduoda tą žetoną trumpalaikiam konteineriui per **standartinę įvestį**, o ne kaip komandos argumentus,
   aplinkos failą, atvaizdo sluoksnį ar diegimo rezultatus.
4. Sukuria `dbo.products` ir įterpia penkias eilutes tik tada, kai lentelė tuščia.
5. Sukuria programos valdomai tapatybei apribotą duomenų bazės naudotoją ir suteikia
   **SELECT teises į `dbo.products` tik**. Aiškus kūrimas pagal SID leidžia nereikalauti
   katalogo skaitymo teisių SQL serverio tapatybei. Valdomų tapatybių atveju `TYPE = E`
   šis SID užkoduoja tapatybės **kliento ID**, o ne jos
   objekto/pagrindinio subjekto ID. Kabliukas nuskaito `WEB_IDENTITY_CLIENT_ID`; programa pasirenka
   tą pačią tapatybę per `AZURE_CLIENT_ID`. Pagrindinių subjektų ID tinkami Azure vaidmenų priskyrimams, tačiau jų negalima naudoti šiam SQL SID.
   Pagrindinių subjektų ID tinkami Azure vaidmenų priskyrimams, tačiau jų negalima naudoti šiam SQL SID.
6. Atlieka patvirtinimą atominiu būdu arba nesėkmės atveju atšaukia pakeitimus, tada pašalina savo konteinerį ir
   unikaliu žymeniu pažymėtą atvaizdą. Transakcinis programos užraktas užtikrina, kad parengimo vykdymai būtų atliekami nuosekliai.
   Transakcijos valdymas lieka ODBC atsakomybe (`autocommit=False` ir
   `commit()`/`rollback()`); jokia aiški SQL `BEGIN TRANSACTION` komanda papildomai nepridedama.
   Sėkmė registruojama žurnale tik užbaigus patvirtinimą ir uždarius ryšį.

Paleidimo metu programa niekada neinicijuoja schemos ir neįkelia pradinių duomenų, taip pat neturi DDL/rašymo
Gunicorn tiesiog aptarnauja užklausas. Paleidimo procesas trumpai pakartoja SQL parengties
patikras. Jei nepavyksta, patikrinkite savo CLI tapatybę, SQL Entra administratorių ir
užkardos adresą, tada bandykite dar kartą:

```powershell
azd hooks run postprovision
azd deploy
```

Programos tapatybės ištrynimas//pakeitimas tyliai iš naujo nesusieja esamo
SQL vartotojo: pradinė sąranka nepavyksta, todėl administratorius gali pirmiausia peržiūrėti tą vartotoją.
Perkeliant iš senesnės, slaptažodžiu pagrįstos šio pavyzdžio versijos, reikėtų naudoti
**naują azd aplinką**; esamo serverio autentifikavimo ir vartotojų konvertavimas
yra atskira administracinė migracija.

## Patikrinkite įdiegtą API

Įdiegę iškvieskite toliau nurodytus galinius taškus. API neturi naršyklės sąsajos ar rašymo
maršrutų. Tuščia lentelė yra tinkama; nepakeistoje duomenų bazėje turėtumėte matyti penkis
produktus.

`/health` patikrina, ar programa gali vykdyti užklausas **tikrojoje produktų lentelėje**, o ne vien
užmegzti ryšį. Todėl aptinka trūkstamą schemą ir SELECT teisės
trūkumą, taip pat ryšio klaidas.

```powershell
curl.exe --fail-with-body "$WebUrl/"
curl.exe --fail-with-body "$WebUrl/health"
curl.exe --fail-with-body "$WebUrl/products"
curl.exe --fail-with-body "$WebUrl/products/1"
curl.exe -i "$WebUrl/products/999"
```

Numatoma: home 200; health 200 su `status: healthy`; penki produktai; Laptop kainuoja
1299.99; neegzistuojantis ID 404. Duomenų bazės klaida grąžina health 503 ir query 500,
su bendriniais klaidų pranešimais, kurie neatskleidžia ryšio/paskyros duomenų.

## Vietinis validavimas be Azure

Šios komandos sukuria tikrą vykdymo aplinką ir paleidžia standartinės bibliotekos vienetų testus.
Testuose imituojami SQL ryšiai ir kredencialai, **o ne** Flask maršrutizavimas ar atsakymo
serializavimas. Nei Azure prisijungimo, nei SQL paslaugos, nei paslapties, nei telemetrijos paskirties vietos
nereikia.

Toliau pateiktame HTTP teste aiškiai naudojamas **imituotas SQL**: jis patikrina Gunicorn ir
HTTP sutartį, o ne Azure SQL autentifikavimą ar SQL sintaksę. Testų failai neįtraukiami
į programos atvaizdą.

```powershell
docker build --platform linux/amd64 -t database-app:local .\src\web
$Sample = (Get-Location).Path
docker run --rm --platform linux/amd64 --mount "type=bind,source=$Sample,target=/sample,readonly" `
  database-app:local python -m unittest discover -s /sample/tests -v
```

Norėdami atlikti tiesioginį vietinį HTTP dūmų testą, pasirinkite unikalų konteinerio pavadinimą ir nenaudojamą prievadą:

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

Prieš siųsdami užklausas, palaukite, kol bus paleistas „Gunicorn“. Norėdami patikrinti gedimus,
paleiskite atvaizdą įprastai **be SQL nustatymų**: `/` lieka 200, o `/health`
grąžina 503. Sąmoningai nėra vykdymo metu naudojamo perjungiklio, kuris įjungtų netikrą duomenų bazę.

Kompiliuokite infrastruktūrą neatlikdami jos parengimo:

```powershell
az bicep build --file .\infra\main.bicep --stdout | Out-Null
```

## Vietinis kūrimas naudojant tikrą SQL

Vietinei plėtrai naudokite įdiegtą Python 3.15 ir Microsoft ODBC Driver 18.
Programa naudoja jūsų Azure CLI tapatybę, kai `AZURE_CLIENT_ID` nenustatytas. Azure nustato
šio kintamojo reikšmę į priskirtą valdomąją tapatybę įdiegtame konteineryje.

Prisijunkite naudodami suteiktą SQL Entra administratoriaus paskyrą arba paprašykite administratoriaus
sukurti atskirą kūrėjo naudotoją su reikiamomis duomenų bazės teisėmis. Įsitikinkite
kad kūrėjo ugniasienės taisyklė atitinka jūsų dabartinį išorinį IP adresą.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --index-url https://pypi.org/simple -r .\src\web\requirements.txt
$env:SQL_SERVER = azd env get-value SQL_SERVER
$env:SQL_DATABASE = azd env get-value SQL_DATABASE
Remove-Item Env:AZURE_CLIENT_ID -ErrorAction SilentlyContinue
python .\src\web\app.py
```

`.env.sample` yra nuoroda, **neįkeliama automatiškai**. Programa sukuria
užšifruotą ryšio eilutę iš atskiro pagrindinio kompiuterio pavadinimo/duomenų bazės parametrų ir pateikia
kiekvienam ryšiui naują Entra prieigos žetoną. ODBC ryšių telkimas išjungtas, todėl
uždaryti žetonu autentifikuoti ryšiai netikėtai nepanaudojami pakartotinai.

## Stebėjimas ir trikčių šalinimas

Programa naudoja **Microsoft OpenTelemetry Distro**, kurį dabar rekomenduoja
Microsoft Learn naujoms Python instrumentavimo ir OpenCensus perkėlimo užduotims.
Jis inicijuojamas prieš Flask ir pasirenka tik nurodytą `database_app` logger.
Application Insights parametrai pateikiami per infrastruktūrą, o ne įrašant į saugyklą
ryšio eilutes ar išspausdinant diegimo išvestį.

Automatinė Flask užklausų telemetrija ir pavadinti programos žurnalai įjungiami, kai
`APPLICATIONINSIGHTS_CONNECTION_STRING` yra. Tai **ne** konfigūruoja
SQL audito, SQL priklausomybių spanų, įspėjimų ar privataus tinklo konfigūracijos. Vietiniai testai
palieka telemetriją išjungtą. Tame pačiame procese neinicijuokite ir Microsoft, ir Azure Monitor distribucijų arba
neįjunkite pasikartojančio App Service automatinio instrumentavimo.

Po užklausų peržiūrėkite Application Insights Logs, atsižvelgdami į duomenų įsisavinimo delsą:

```kusto
requests
| where timestamp > ago(1h)
| project timestamp, name, resultCode, success
```

• **Nepavyksta įdiegti atvaizdo:** Patikrinkite azd versiją, Docker, ACR galinio punkto išvestį ir registro vaidmens priskyrimo sklaidą. Pakartokite `azd deploy` bandymą, kai pakeitimai išplis; neįjunkite registro administratoriaus slaptažodžių.
• **ODBC klaidos:** Atvaizdas įdiegia Driver 18 ir `libgssapi-krb5-2`. Vietinei plėtrai reikalinga ta pati palaikoma tvarkyklė; vien pyodbc įdiegti nepakanka.
• **Nepavyksta atlikti pradinio parengimo:** Patikrinkite, ar CLI tapatybė ir prenumerata sutampa su azd, patikrinkite `SQL_CLIENT_IP`, tada iš naujo paleiskite hook. Hook sąmoningai nerodo neapdorotų kredencialų ir/tvarkyklės išimčių.
  Klaidos pateikia tik SQLSTATE ir skaitinius SQL klaidų kodus, niekada nepateikia tvarkyklės
  pranešimo. SQLSTATE `42000` su SQL kodu `40615` reiškia, kad SQL užkarda atmetė užklausą.
  Per tarpinį serverį pasiekiama HTTPS IP adreso atkartojimo paslauga gali nurodyti kitą viešą
  IP adresą nei išeinantį adresą, kurį naudoja SQL/TDS ryšys. Privačiai patikrinkite tikrąjį
  SQL kliento išeinantį adresą ir leiskite tiksliai tą IPv4 adresą;
  šalindami triktis niekada neatverkite užkardos visiems klientų adresams.
• **Sveikatos patikros 503:** Patikrinkite schemą, autonominio vartotojo SID, SELECT teises ir SQL užkardą. Niekada neišjunkite TLS tikrinimo, kad apeitumėte ryšio klaidą.
  Vykdymo žurnaluose pateikiami tik SQLSTATE ir skaitiniai SQL kodai. Prisijungimo klaidų atveju,
  patikrinkite, ar SQL SID užkoduoja pasirinktos valdomos tapatybės **kliento ID**.
  Pradinio parengimo procesas tyčia atmeta esamą vartotoją, kurio SID skiriasi; administratorius
  turi peržiūrėti ir iš naujo sukurti tą pavyzdinį vartotoją, o ne tyliai
  iš naujo susieti jo tapatybę.
• **Schemos pakeitimai:** Atnaujinkite administracinį pradinį parengimą/migracijas ir iš naujo paleiskite hook. `azd deploy` vienas pats tyčia negali keisti schemos.

## Pratimai, išlaidos ir sutvarkymas

Pabandykite neegzistuojantį produkto ID, tada nustatykite produkto kainą į nulį per SQL Query
redaktorių kaip administratorius. `/products/1` turėtų grąžinti `0.0`, o ne `null`.
Po to atkurkite pradinę kainą. Nepraktikuokite su gamybiniais duomenimis.

B1 App Service, Basic SQL ir Basic ACR taikomi nuolatiniai mokesčiai; Log Analytics
duomenų įsisavinimas ir saugojimas gali padidinti išlaidas. Sustabdžius žiniatinklio programą, App Service
plano mokesčiai nesustoja. Peržiūrėkite [kainų skaičiuoklę](https://azure.microsoft.com/pricing/calculator/).

**Mokymo patogumai:** SQL viešasis tinklo ryšys įjungtas. `AllowAzureServices`
leidžia Azure kilmės srautą iš kitų klientų prenumeratų, taip pat
šią programą, kuriai vis tiek taikomas Entra autorizavimas. `DeveloperBootstrap` leidžia jūsų
vieną nurodytą IP adresą ir išlieka, todėl pakartotinai vykdant parengimo scenarijų/vietinė plėtra veikia.
Pašalinkite šią taisyklę, kai jos nebereikia, arba pašalinkite visą pavyzdį naudodami azd.
Gamybinėje aplinkoje taip pat reikia API autentifikavimo, privataus/apribotos apimties tinklo konfigūracijos, oficialių
migracijų, stebėsenos peržiūros, atsarginių kopijų/atkūrimo bandymų ir priklausomybių naujinimų.

```powershell
$Group = azd env get-value AZURE_RESOURCE_GROUP
$Server = azd env get-value SQL_SERVER_NAME
az sql server firewall-rule delete -g $Group -s $Server -n DeveloperBootstrap
# A future azd provision recreates the declared firewall rule.
azd down
```

Peržiūrėkite ištrynimo raginimą ir pašalinkite tik pavyzdžiui skirtus išteklius.
Pašalinkite savo vietinį bandomąjį vaizdą naudodami `docker image rm database-app:local`.

## Oficialios nuorodos

Įgyvendinimas buvo peržiūrėtas pagal šiuos šaltinius **2026-12-10**.
Debesijos diegimas, „Entra“ autentifikavimas/leidimai ir telemetrijos duomenų priėmimas vis dar
reikalauja tikros prenumeratos, kad juos būtų galima patikrinti; vietiniai imitatoriai to neįrodo.

• [Stabilios Python versijos](https://www.python.org/downloads/)
• [Microsoft OpenTelemetry: Python konfigūravimas](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)
• [Microsoft OpenTelemetry Distro šaltinio kodas](https://github.com/microsoft/opentelemetry-distro-python)
• [App Service konteineriai su azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/app-service-containers)
• [azd kabliai](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility)
• [ODBC Driver 18 sistemoje Linux](https://learn.microsoft.com/sql/connect/odbc/linux-mac/installing-the-microsoft-odbc-driver-for-sql-server)
• [ODBC Entra prieigos žetonai](https://learn.microsoft.com/sql/connect/odbc/using-azure-active-directory)
• [CREATE USER su SID ir TYPE](https://learn.microsoft.com/sql/t-sql/statements/create-user-transact-sql)
• [Azure SQL Entra konfigūracija](https://learn.microsoft.com/azure/azure-sql/database/authentication-aad-configure)

[Konteinerių pavyzdžiai](../../../../examples/container-app) · [Kurso pradinis puslapis](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->