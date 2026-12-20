# Flask ja Azure SQL App Services

**Tase:** Kesktase · **Aeg:** 30–60 minutit pärast eelduste täitmist

Juuruta Azure Developer CLI abil kirjutuskaitstud Flaski API (`azd`). See näidis kasutab
Microsoft Entra tokeneid SQL-i paroolide asemel. Hallatav identiteet on teie rakendusele määratud Azure'i
identiteet; Azure annab sellele mandaadid.

Sama **Dockerfile töötab nii kohalikus keskkonnas kui ka Linux App Service'is**. Erinevalt lähtekoodi/ZIP
juurutusest installib see tegeliku Microsoft SQL-i ODBC-süsteemidraiveri ning ka
Pythoni paketid. Paroole, API-võtmeid ega registri administraatori mandaate pole
vaja.

## Mida sa õpid

Seadistate taristu, lähtestate andmebaasi juurutamise
administraatorina ning seejärel käivitate API eraldi kirjutuskaitstud identiteedina.

Samuti eristad puuduvat toodet (404) andmebaasi katkestusest (503 vastust
valmisoleku lõpp-punktis), ja käivitad kohalikke teste ilma Azure'i tellimuseta.

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service container — Flask]
    Web -->|Entra managed identity + encrypted ODBC| SQL[Azure SQL — products]
    Bootstrap[Deployer's CLI identity — bootstrap only] --> SQL
    ACR[Container Registry] -->|Managed identity pull| Web
    Web -. OpenTelemetry requests and application logs .-> AI[Application Insights]
```

Ressursid: spetsiaalne ressursirühm, B1 Linux App Service’i plaan, konteineriga veebirakendus,
Basic-taseme Azure Container Registry, kasutajale määratud hallatav identiteet, ainult Entra ID-d kasutav SQL
server, Basic-taseme 2 GB SQL-andmebaas, Application Insights ja Log Analytics.

## Eeldused

Juurutamiseks installige allpool loetletud tööriistad. Docker peab käitama Linuxi konteinereid.
Hosti Python käitab ainult standardteegi juurutuskonkse; see ei vaja
Flaski, pyodbc teeki ega kohalikult installitud ODBC draiverit.

Kasuta **sama Azure'i kontot, rentnikku ja tellimust** jaoks `az` ja `azd`.
Vaikemall eeldab juurutamiseks inimkasutaja kontot, mitte CI-teenuse teenusepõhist identiteeti.

• **Azure Developer CLI:** Stabiilne `azd` **1.40.1 või uuem**, App Service'i konteinerjuurutuse toega.
• **Azure CLI:** Logi sisse identiteediga, mille saab määrata SQL Entra administraatoriks.
• **Docker:** Ehitada ja käitada Linuxi `amd64` konteinereid, sealhulgas ARM-i arendusmasinates.
• **Python:** Konksude jaoks on hostis vaja Python 3.10+; rakenduse konteineripilt kasutab **3.15.3**, 2026-12-10 seisuga kontrollitud uusimat stabiilset väljalaset.
• **PowerShell 7:** Vajalik Windowsi azd-konksude jaoks. POSIX-konksud kasutavad `sh` ja `python3`.
• **Azure'i õigused:** Ressursside loomise õigused ning `Microsoft.Authorization/roleAssignments/write`, näiteks Contributor ja Role Based Access Control Administrator juurutuse ulatuses. Ettevalmistamine määrab rakendusele ACR-i ulatusega AcrPull-i ja juurutajale AcrPush-i.
• **Võrgundus:** Tea oma arvuti avalikku väljaminevat IPv4-aadressi. VPN või ettevõtte puhverserver võib muuta SQL-i nähtavat aadressi.

```powershell
azd version
az version
docker version
azd auth login
az login
```

Pythoni sõltuvused on fikseeritud stabiilsetele versioonidele, mida kontrolliti 2026-12-10:
Flask 3.1.3, pyodbc 5.5.0, Gunicorn 27.0.1, azure-identity 1.27.1 ja
microsoft-opentelemetry 1.6.0. Konteineripilt kasutab Debian 13 (Trixie), mida toetab
Microsoft ODBC Driver 18 ning installib uusima `msodbcsql18` paketi
Microsofti Debian 13 hoidlast. Ehitamisel nõustutakse selle draiveri EULA-ga.
Dockeri järk kasutab vaikimisi avalikku PyPI registrit; `PYTHON_PACKAGE_INDEX` on
organisatsiooni usaldusväärse HTTPS-i paketipeegli valikuline järguargument.
Ära kunagi lisa peegli mandaate järguargumentidesse.

## Juuruta ja lähtesta

Järgmiste käskude käivitamiseks kasutage hoidla juurkaustas PowerShelli. Kasutage oma
avalikku IPv4-aadressi privaatselt; ärge kleepige kontoteavet ega tokeneid
Giti, probleemikirjeldustesse ega logidesse. `azd` salvestab keskkonnaväärtused ignoreeritud `.azure`
kataloogi.

Provisionimine muudab Azure’i ressursse ja loob dokumenteeritud rollimäärangud.
Vaadake mall ja kulumõjud enne käivitamist üle.

```powershell
Set-Location examples\database-app
azd env new sql-demo
azd env set SQL_CLIENT_IP (Read-Host "Your public outbound IPv4 address")
azd provision
azd deploy
$WebUrl = azd env get-value WEB_APP_URI
```

Kui seda küsitakse, vali toetatud piirkond. `AZURE_PRINCIPAL_ID`, mille pakub azd,
saab SQL-i Entra administraatoriks. SQL-i paroolautentimine on keelatud.
Taristu loomisel jääb konteineripildi viide ootele; veebisait hakkab pakkuma
rakendust alles pärast `azd deploy` ehitab, laadib üles ja valib konteineripildi.

See `postprovision` konks:

1. Ehitab rakenduse kujutisest kordumatu sildiga kohaliku koopia.
2. Hangib teie Azure CLI seansist SQL-i jaoks piiratud juurdepääsutõendi, kasutades
   ettevalmistatud tellimust.
3. Edastab selle tõendi lühiajaliselt töötavale konteinerile, kasutades kanalit **stdin**, mitte käsuargumentidena,
   keskkonnafailina, pildikihina ega juurutusväljunditena.
4. Loob `dbo.products` ning lisab algandmetena viis rida ainult siis, kui tabel on tühi.
5. Loob rakenduse hallatava identiteedi jaoks andmebaasi piires kasutaja ning annab
   **SELECT-õiguse tabelile `dbo.products` ainult**. Selgesõnaline SID-põhine loomine väldib vajadust nõuda
   SQL-serveri identiteedilt kataloogi lugemise õigusi. Hallatavate `TYPE = E`
   identiteetide puhul kodeerib see SID identiteedi **client ID-d,**, mitte selle
   object/principal ID-d. Hook loeb `WEB_IDENTITY_CLIENT_ID`; rakendus valib
   sama identiteedi järgmise kaudu: `AZURE_CLIENT_ID`. Principal ID-d sobivad endiselt
   Azure’i rollimäärangute jaoks, kuid neid ei tohi selle SQL-i SID-na kasutada.
6. Kinnitab tehingu aatomiliselt või tõrke korral tühistab selle ning eemaldab seejärel oma konteineri ja
   kordumatu sildiga kujutise. Tehinguline rakenduslukk järjestab algkäivituse käivitused.
   Tehingu omandiõigus jääb ODBC-le (`autocommit=False` ja
   `commit()`/`rollback()`); selgesõnalist SQL-i `BEGIN TRANSACTION` ei lisata lisaks.
   Edu logitakse alles pärast tehingu kinnitamist ja ühenduse sulgemist.

Rakendus ei loo käivitamisel kunagi skeemi ega lisa algandmeid ning sellel puuduvad DDL-i/kirjutus
õigused. Gunicorn teenindab lihtsalt päringuid. Käivitusprotsess proovib lühidalt SQL-i
valmisolekut. Kui see ebaõnnestub, kontrollige oma CLI-identiteeti, SQL-i Entra administraatorit ja
tulemüüri aadressi ning proovige siis uuesti:

```powershell
azd hooks run postprovision
azd deploy
```

Kustutamine/rakenduse identiteedi asendamine ei kaardista vaikselt olemasolevat
SQL-kasutajat: alglaadimine nurjub, et administraator saaks selle kasutaja esmalt üle vaadata.
Selle näidise vanemalt paroolipõhiselt versioonilt üleminekul tuleks kasutada
**uut azd-keskkonda**; olemasoleva serveri autentimise ja kasutajate teisendamine
on eraldi halduslik migratsioon.

## Kontrolli juurutatud API-t

Pärast juurutamist kutsuge allpool toodud API otspunkte. API-l pole brauseriliidest ega kirjutamiseks mõeldud
marsruute. Tühi tabel on lubatud; muutmata andmebaasis peaks olema viis
toodet.

`/health` kontrollib, kas rakendus saab päringuid teha **tegelikust products-tabelist**, mitte ainult
ühendust avada. Seetõttu tuvastab see puuduva skeemi ja SELECT-õiguse puudumise
ning ka ühenduse loomise tõrked.

```powershell
curl.exe --fail-with-body "$WebUrl/"
curl.exe --fail-with-body "$WebUrl/health"
curl.exe --fail-with-body "$WebUrl/products"
curl.exe --fail-with-body "$WebUrl/products/1"
curl.exe -i "$WebUrl/products/999"
```

Oodatud: home 200; health 200 koos `status: healthy`; viis toodet; sülearvuti hinnaga
1299.99; puuduv ID 404. Andmebaasi tõrke korral tagastatakse health 503 ja query 500,
üldiste veateadetega, mis ei avalda ühenduse/kontoandmeid.

## Kohalik valideerimine ilma Azure’ita

Need käsud koostavad tegeliku käituskeskkonna ja käivitavad standardteegi ühiktestid.
Testides simuleeritakse SQL-ühendusi ja autentimisandmeid, **mitte** Flaski marsruutimist ega vastuse
serialiseerimist. Azure’i sisselogimist, SQL-teenust, saladust ega telemeetriasihtkohta ei ole
vaja.

Allolev HTTP-fixture kasutab sõnaselgelt **matkitud SQL-i**: see kontrollib Gunicorni ja
HTTP-lepingut, mitte Azure SQL-i autentimist ega SQL-i süntaksit. Testifailid jäetakse
rakenduse tõmmisest välja.

```powershell
docker build --platform linux/amd64 -t database-app:local .\src\web
$Sample = (Get-Location).Path
docker run --rm --platform linux/amd64 --mount "type=bind,source=$Sample,target=/sample,readonly" `
  database-app:local python -m unittest discover -s /sample/tests -v
```

Töötava kohaliku HTTP-teenuse kiirkontrolliks vali kordumatu konteineri nimi ja kasutamata port:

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

Oodake enne päringute tegemist hetk, kuni Gunicorn käivitub. Tõrgete kontrollimiseks,
käivitage pilt tavapäraselt **ilma SQL-i seadeteta**: `/` on endiselt 200 ja `/health`
tagastab 503. Tahtlikult puudub käitusaegne lüliti, mis lubaks võltsandmebaasi.

Koosta taristu ilma ettevalmistamiseta:

```powershell
az bicep build --file .\infra\main.bicep --stdout | Out-Null
```

## Kohalik arendus päris SQL-iga

Kasuta natiivseks arenduseks installitud Python 3.15 ja Microsoft ODBC Driver 18.
Rakendus kasutab sinu Azure CLI identiteeti, kui `AZURE_CLIENT_ID` pole määratud. Azure määrab
selle muutuja väärtuseks juurutatud konteinerile määratud hallatud identiteedi.

Logige sisse ettevalmistatud SQL-i Entra administraatorina või paluge administraatoril
luua eraldi arendajakonto sobivate andmebaasiõigustega. Veenduge,
et arendaja tulemüürireegel vastab teie praegusele väljaminevale aadressile.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --index-url https://pypi.org/simple -r .\src\web\requirements.txt
$env:SQL_SERVER = azd env get-value SQL_SERVER
$env:SQL_DATABASE = azd env get-value SQL_DATABASE
Remove-Item Env:AZURE_CLIENT_ID -ErrorAction SilentlyContinue
python .\src\web\app.py
```

`.env.sample` on viide, **mida ei laadita automaatselt**. Rakendus koostab
krüptitud ühendusstringi eraldi hostinimest ja/andmebaasi sätetest ning annab
iga ühenduse jaoks uue Entra juurdepääsutõendi. ODBC-ühenduste puhverdamine on keelatud, et
suletud tõendiga autentitud ühendusi ei kasutataks ootamatult uuesti.

## Jälgimine ja tõrkeotsing

Rakendus kasutab **Microsoft OpenTelemetry Distro**, mida nüüd soovitab
Microsoft Learn uue Pythoni instrumenteerimiseks ja OpenCensuse migratsioonide jaoks.
See lähtestatakse enne Flaski ja valib ainult nimega `database_app` logija.
Application Insightsi sätted antakse taristu kaudu; ühendusstringe ei salvestata
versioonihaldusesse ega kuvata juurutamise väljundites.

Automaatne Flaski päringute telemeetria ja nimega rakenduselogid on lubatud, kui
`APPLICATIONINSIGHTS_CONNECTION_STRING` on olemas. See **ei** konfigureeri
SQL-i auditeerimist, SQL-i sõltuvusspane, hoiatusi ega privaatvõrku. Kohalikud testid
jätavad telemeetria keelatuks. Ärge lähtestage samas protsessis nii Microsofti kui ka Azure Monitori
distributsioone ega lubage App Service’i dubleeritud automaatinstrumentimist.

Pärast päringute tegemist vaadake Application Insightsi logisid, arvestades andmete sisselugemise viivitusega:

```kusto
requests
| where timestamp > ago(1h)
| project timestamp, name, resultCode, success
```

• **Pildi juurutamine nurjub:** Kontrollige azd versiooni, Dockerit, ACR-i lõpp-punkti väljundit ja registri rollimäärangu levikut. Proovige uuesti `azd deploy` pärast levikut; ärge lubage registri administraatoriparoole.
• **ODBC vead:** Pilt installib Driver 18 ja `libgssapi-krb5-2`. Natiivseks arenduseks on vaja sama toetatud draiverit; ainult pyodbc installimisest ei piisa.
• **Alglaadimine nurjub:** Veenduge, et CLI identiteet ja tellimus vastavad azd-le, ning kontrollige `SQL_CLIENT_IP`, seejärel käivitage hook uuesti. Hook peidab tahtlikult toormandaadi- ja draiverierandid/draiveri erandid.
  Tõrgete korral kuvatakse ainult SQLSTATE ja numbrilised SQL-i veakoodid, mitte draiveri
  teade. SQLSTATE `42000` koos SQL-koodiga `40615` viitab SQL-i tulemüüri tõkkele.
  Puhverserveri kaudu kasutatav HTTPS-i echo-IP-teenus võib näidata teistsugust avalikku
  IP-aadressi kui SQL-i/TDS-ühenduse väljaminev aadress. Kontrollige tegelikku
  SQL-kliendi väljaminevat aadressi privaatselt ja lubage ainult see täpne IPv4-aadress;
  ärge kunagi laiendage tõrkeotsingu ajaks tulemüüri kõigile klientide aadressidele.
• **Tervisekontrolli 503:** Kontrollige skeemi, contained user SID-d, SELECT-õigust ja SQL-i tulemüüri. Ärge kunagi lülitage ühenduse vea vältimiseks TLS-i kontrollimist välja.
  Käitusaja logid sisaldavad ainult SQLSTATE-t ja numbrilisi SQL-koode. Sisselogimistõrgete korral
  veenduge, et SQL-i SID kodeerib valitud hallatava identiteedi **kliendi ID.**.
  Alglaadimine lükkab tahtlikult tagasi olemasoleva kasutaja, kelle SID on erinev;
  administraator peab selle näidiskasutaja üle vaatama ja uuesti looma, mitte seda vaikselt
  ümber siduma.
• **Skeemimuudatused:** Uuendage administraatori alglaadimise/migratsioone ja käivitage hook uuesti. `azd deploy` üksi ei saa tahtlikult skeemi muuta.

## Harjutused, kulud ja koristamine

Proovi puuduva toote ID-d, seejärel määra SQL Query
Editoris administraatorina toote hinnaks null. `/products/1` peaks tagastama `0.0`, mitte `null`.
Taasta pärast seda algne hind. Ära harjuta tootmisandmetega.

B1 App Service, Basic SQL ja Basic ACR toovad kaasa jooksvaid tasusid; Log Analyticsi
andmete sissevõtt ja salvestamine võivad kulusid lisada. Veebirakenduse peatamine ei peata App Service’i
plaani tasusid. Vaadake [hinnakalkulaatorit](https://azure.microsoft.com/pricing/calculator/).

**Õpetamise otseteed:** SQL-i avalik võrgundus on lubatud. `AllowAzureServices`
lubab Azure'ist lähtuvat liiklust teiste klientide tellimustest ning
see rakendus, millele kehtib endiselt Entra autoriseerimine. `DeveloperBootstrap` lubab teie
üks antud IP-aadress ja jääb püsima, nii et alglaadimise uuesti käivitamisel/kohalik arendus toimib.
Eemaldage see reegel, kui seda enam vaja pole, või eemaldage kogu näidis käsuga azd.
Tootmiskeskkonnas on vaja ka API autentimist, privaatset/ulatuselt piiratud võrgundust, ametlikke
migratsioone, vaadeldavuse ülevaatust, varundamise/ja taastamise testimist ning sõltuvuste uuendamist.

```powershell
$Group = azd env get-value AZURE_RESOURCE_GROUP
$Server = azd env get-value SQL_SERVER_NAME
az sql server firewall-rule delete -g $Group -s $Server -n DeveloperBootstrap
# A future azd provision recreates the declared firewall rule.
azd down
```

Vaadake kustutamise viip üle ja eemaldage ainult näidise jaoks eraldatud ressursid.
Eemaldage oma kohalik testpilt käsuga `docker image rm database-app:local`.

## Ametlikud viited

Teostust hinnati nende allikate põhjal kuupäeval **2026-12-10**.
Pilve juurutamine, Entra autentimine/õigused ja telemeetria vastuvõtt vajavad endiselt
kontrollimiseks päris tellimust; kohalikud maketid ei tõesta neid.

• [Pythoni stabiilsed väljalasked](https://www.python.org/downloads/)
• [Microsoft OpenTelemetry: Pythoni seadistamine](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)
• [Microsoft OpenTelemetry Distro lähtekood](https://github.com/microsoft/opentelemetry-distro-python)
• [App Service’i konteinerid azd-ga](https://learn.microsoft.com/azure/developer/azure-developer-cli/app-service-containers)
• [azd konksud](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility)
• [ODBC Driver 18 Linuxis](https://learn.microsoft.com/sql/connect/odbc/linux-mac/installing-the-microsoft-odbc-driver-for-sql-server)
• [ODBC Entra juurdepääsutõendid](https://learn.microsoft.com/sql/connect/odbc/using-azure-active-directory)
• [CREATE USER koos SID-i ja TYPE-iga](https://learn.microsoft.com/sql/t-sql/statements/create-user-transact-sql)
• [Azure SQL Entra konfiguratsioon](https://learn.microsoft.com/azure/azure-sql/database/authentication-aad-configure)

[Konteinerite näited](../../../../examples/container-app) · [Kursuse avaleht](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->