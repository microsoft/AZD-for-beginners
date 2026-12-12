# Flask ja Azure SQL App Servicessä

**Taso:** Keskitaso · **Aika:** 30–60 minuuttia ennakkovaatimusten jälkeen

Ota käyttöön vain luku -tilassa toimiva Flask-API Azure Developer CLI:n avulla (`azd`). Tässä esimerkissä käytetään
Microsoft Entra -tunnuksia SQL-salasanojen sijaan. Hallittu identiteetti on sovelluksellesi määritetty Azure-
identiteetti; Azure toimittaa sen tunnistetiedot.

Sama **Dockerfile toimii paikallisesti ja Linux App Servicessä**. Toisin kuin lähdekoodin/ZIP
käyttöönotossa, tämä asentaa varsinaisen Microsoft SQL ODBC -järjestelmäajurin sekä
Python-paketit. Salasanoja, API-avaimia tai rekisterin järjestelmänvalvojan tunnistetietoja ei
tarvita.

## Mitä opit

Otat käyttöön infrastruktuurin, alustat tietokannan käyttöönoton
järjestelmänvalvojana ja suoritat sitten API:n erillisellä vain luku -käyttöoikeuksin toimivalla tunnuksella.

Opit myös erottamaan puuttuvan tuotteen (404) tietokannan käyttökatkosta (503
valmiustarkistuksen päätepisteessä), ja suorittamaan paikallisia testejä ilman Azure-tilausta.

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service container — Flask]
    Web -->|Entra managed identity + encrypted ODBC| SQL[Azure SQL — products]
    Bootstrap[Deployer's CLI identity — bootstrap only] --> SQL
    ACR[Container Registry] -->|Managed identity pull| Web
    Web -. OpenTelemetry requests and application logs .-> AI[Application Insights]
```

Resurssit: omistettu resurssiryhmä, B1 Linux App Service -palvelupaketti, konttipohjainen Web App,
Basic-tason Azure Container Registry, käyttäjän määrittämä hallittu identiteetti, vain Entra-tunnistautumista käyttävä SQL
palvelin, Basic-tason 2 Gt:n SQL-tietokanta, Application Insights ja Log Analytics.

## Edellytykset

Asenna käyttöönottoa varten alla olevat työkalut. Dockerin on oltava käynnissä Linux-säilöillä.
Isännän Python suorittaa vain standardikirjastoon perustuvia käyttöönoton hookeja; se ei tarvitse
Flaskia, pyodbc:tä tai paikallisesti asennettua ODBC-ajuria.

Käytä **samaa Azure-tiliä, vuokraajaa ja tilausta** kohteille `az` ja `azd`.
Oletusmalli edellyttää ihmiskäyttäjää käyttöönottoa varten, ei CI-palvelun päänimeä.

• **Azure Developer CLI:** Vakaa `azd` **1.40.1 tai uudempi**, ja App Service -säilöönottotuki.
• **Azure CLI:** Kirjaudu sisään tunnuksella, jolla voidaan määrittää SQL Entra -järjestelmänvalvoja.
• **Docker:** Rakenna ja suorita Linux- `amd64` säilöjä, myös ARM-kehityskoneissa.
• **Python:** Python 3.10+ isäntäkoneessa koukkuja varten; sovelluskuvassa käytetään **3.15.3**, uusinta vakaata versiota, joka on varmennettu 10.12.2026.
• **PowerShell 7:** Vaaditaan Windowsin azd-koukkuja varten. POSIX-koukut käyttävät `sh` ja `python3`.
• **Azure-oikeudet:** Resurssien luonti sekä `Microsoft.Authorization/roleAssignments/write`, esimerkiksi Contributor- ja Role Based Access Control Administrator -roolit käyttöönoton laajuudessa. Resurssien valmistelu määrittää sovellukselle ACR-rajatun AcrPull-roolin ja käyttöönoton suorittajalle AcrPush-roolin.
• **Verkko:** Selvitä koneesi julkinen lähtevä IPv4-osoite. VPN tai yrityksen välityspalvelin voi muuttaa SQL:n näkemää osoitetta.

```powershell
azd version
az version
docker version
azd auth login
az login
```

Python-riippuvuudet on lukittu vakaiksi julkaisuiksi, jotka tarkistettiin 2026-12-10:
Flask 3.1.3, pyodbc 5.5.0, Gunicorn 27.0.1, azure-identity 1.27.1 ja
microsoft-opentelemetry 1.6.0. Näköistiedosto käyttää Debian 13 -versiota (Trixie), jota tukee
Microsoft ODBC Driver 18, ja asentaa nykyisen `msodbcsql18` paketin osoitteesta
Microsoftin Debian 13 -pakettivarastosta. Koonti hyväksyy kyseisen ohjaimen EULA:n.
Docker-koonti käyttää oletusarvoisesti julkista PyPI-indeksiä; `PYTHON_PACKAGE_INDEX` on
valinnainen koontiargumentti organisaation luotetulle HTTPS-pakettipeilille.
Älä koskaan sijoita peilin tunnistetietoja koontiargumentteihin.

## Ota käyttöön ja alusta

Seuraavissa komennoissa käytetään PowerShelliä repositorion juuresta. Anna oma
julkinen IPv4-osoitteesi yksityisesti; älä liitä tilitietoja tai tunnuksia
Gitiin, issueihin tai lokeihin. `azd` tallentaa ympäristöarvot sivuutettuun `.azure`
hakemistoon.

Käyttöönotto muuttaa Azure-resursseja ja luo dokumentoidut roolimääritykset.
Tarkista malli ja kustannusvaikutukset ennen sen suorittamista.

```powershell
Set-Location examples\database-app
azd env new sql-demo
azd env set SQL_CLIENT_IP (Read-Host "Your public outbound IPv4 address")
azd provision
azd deploy
$WebUrl = azd env get-value WEB_APP_URI
```

Valitse kehotettaessa tuettu alue. `AZURE_PRINCIPAL_ID`, jonka azd toimittaa,
määritetään SQL Entra -järjestelmänvalvojaksi. SQL-salasanatodennus on poistettu käytöstä.
Käyttöönotto jättää konttikuvan viittauksen odottamaan; sivusto alkaa tarjota
sovellusta vasta sen jälkeen, kun `azd deploy` rakentaa, lähettää ja valitsee konttikuvansa.

Tämä `postprovision` koukku:

1. Rakentaa sovelluskuvasta paikallisen kopion, jolla on yksilöllinen tunniste.
2. Hakee Azure CLI -istunnosta SQL-käyttöön rajatun käyttöoikeustunnuksen käyttäen
   käyttöönottoa varten määritettyä tilausta.
3. Välittää tämän tunnuksen lyhytikäiselle säilölle **vakiosyötteessä**, ei komentorivargumentteina,
   ympäristötiedostossa, levykuvakerroksessa tai käyttöönoton tulosteissa.
4. Luo `dbo.products` ja lisää viisi riviä vain, jos taulu on tyhjä.
5. Luo sovelluksen hallitulle identiteetille tietokantakohtaisen käyttäjän ja myöntää
   **SELECT-oikeuden `dbo.products` vain**. SID-tunnukseen perustuva eksplisiittinen luonti välttää tarpeen vaatia
   hakemiston lukemisoikeuksia SQL-palvelimen identiteetiltä. Hallittujen `TYPE = E`
   identiteettien kohdalla tämä SID koodaa identiteetin **asiakastunnuksen**, ei sen
   objektitunnusta/palvelutunnusta. Alustuskomponentti lukee `WEB_IDENTITY_CLIENT_ID`; sovellus valitsee
   saman identiteetin käyttämällä `AZURE_CLIENT_ID`. Palvelutunnukset soveltuvat edelleen
   Azure-roolimäärittelyihin, mutta niitä ei pidä käyttää tässä SQL-SID:ssä.
6. Vahvistaa tapahtuman atomisesti tai peruuttaa sen virheen sattuessa ja poistaa sitten säilönsä sekä
   yksilöllisesti tunnisteella merkityn levykuvan. Transaktionaalinen sovelluslukko sarjallistaa alustuksen suorituskerrat.
   Transaktion omistajuus jää ODBC:n vastuulle (`autocommit=False` ja
   `commit()`/`rollback()`); erillistä SQL-komentoa `BEGIN TRANSACTION` ei lisätä tämän lisäksi.
   Onnistuminen kirjataan vasta, kun tapahtuman vahvistus ja yhteyden sulkeminen on suoritettu.

Sovellus ei koskaan alusta skeemaa eikä lisää alkudataa käynnistyksen yhteydessä, eikä sillä ole DDL/kirjoitus
oikeuksia. Gunicorn vain palvelee pyyntöjä. Bootstrap yrittää hetken uudelleen SQL:n
valmiuden varmistamiseksi. Jos se epäonnistuu, tarkista CLI-identiteettisi, SQL Entra -järjestelmänvalvoja ja
palomuurin osoite ja yritä sitten uudelleen:

```powershell
azd hooks run postprovision
azd deploy
```

Poistaminen/sovellusidentiteetin korvaaminen ei siirrä olemassa olevaa
SQL-käyttäjää huomaamatta: alustus epäonnistuu, jotta järjestelmänvalvoja voi tarkistaa käyttäjän ensin.
Siirryttäessä tämän esimerkin vanhemmasta salasanapohjaisesta versiosta tulisi käyttää
**uutta azd-ympäristöä**; olemassa olevan palvelimen todennuksen ja käyttäjien muuntaminen
on erillinen hallinnollinen siirto.

## Varmista käyttöönotetun API:n toiminta

Käyttöönoton jälkeen kutsu alla olevia päätepisteitä. API:ssa ei ole selainkäyttöliittymää eikä kirjoitustoimintoihin tarkoitettuja
reittejä. Tyhjä taulu on kelvollinen; koskemattomassa tietokannassa pitäisi näkyä viisi
tuotetta.

`/health` varmistaa, että sovellus voi tehdä kyselyitä **todelliseen products-tauluun**, eikä vain
avata yhteyden. Siksi se havaitsee puuttuvan skeeman ja puuttuvan SELECT
käyttöoikeuden sekä yhteysvirheet.

```powershell
curl.exe --fail-with-body "$WebUrl/"
curl.exe --fail-with-body "$WebUrl/health"
curl.exe --fail-with-body "$WebUrl/products"
curl.exe --fail-with-body "$WebUrl/products/1"
curl.exe -i "$WebUrl/products/999"
```

Odotettu: etusivu 200; terveystarkistus 200, jossa `status: healthy`; viisi tuotetta; Laptop, jonka hinta on
1299.99; olematon tunnus 404. Tietokantavirhe palauttaa terveystarkistukselle 503 ja kyselylle 500,
yleisluontoisilla virheilmoituksilla, jotka eivät paljasta yhteyden/tilitietoja.

## Paikallinen validointi ilman Azurea

Nämä komennot rakentavat varsinaisen ajonaikaisen ympäristön ja suorittavat standardikirjaston yksikkötestit.
Testit jäljittelevät SQL-yhteyksiä ja tunnistetietoja, **eivät** Flask-reititystä tai vastausten
serialisointia. Azureen kirjautumista, SQL-palvelua, salaisuutta tai telemetrian kohdetta ei
tarvita.

Alla oleva HTTP-fixture on nimenomaisesti **SQL:ää jäljittelevä**: se varmistaa Gunicornin ja
HTTP-sopimuksen, ei Azure SQL -todennusta tai SQL-syntaksia. Testitiedostot jätetään
sovelluskuvan ulkopuolelle.

```powershell
docker build --platform linux/amd64 -t database-app:local .\src\web
$Sample = (Get-Location).Path
docker run --rm --platform linux/amd64 --mount "type=bind,source=$Sample,target=/sample,readonly" `
  database-app:local python -m unittest discover -s /sample/tests -v
```

Käynnissä olevan paikallisen HTTP-savutestin suorittamista varten valitse yksilöllinen konttinimi ja vapaa portti:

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

Odota hetki, että Gunicorn käynnistyy, ennen kuin teet pyyntöjä. Tarkistaaksesi virheet,
suorita image normaalisti **ilman SQL-asetuksia**: `/` pysyy arvossa 200 ja `/health`
palauttaa arvon 503. Käytössä ei tarkoituksella ole ajonaikaista kytkintä, jolla valetietokannan voisi ottaa käyttöön.

Käännä infrastruktuuri ilman provisiointia:

```powershell
az bicep build --file .\infra\main.bicep --stdout | Out-Null
```

## Paikallinen kehitys oikealla SQL-tietokannalla

Käytä natiivikehityksessä asennettua Python 3.15:tä ja Microsoft ODBC Driver 18:aa.
Sovellus käyttää Azure CLI -identiteettiäsi, kun `AZURE_CLIENT_ID` ei ole asetettu. Azure asettaa
kyseisen muuttujan käyttöönotettuun säilöön määritetyksi hallituksi identiteetiksi.

Kirjaudu sisään määritetyllä SQL Entra -järjestelmänvalvojalla tai pyydä järjestelmänvalvojaa
luomaan erillinen kehittäjäkäyttäjä, jolla on tarvittavat tietokantaoikeudet. Varmista
että kehittäjän palomuurisääntö vastaa nykyistä ulospäin näkyvää osoitettasi.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --index-url https://pypi.org/simple -r .\src\web\requirements.txt
$env:SQL_SERVER = azd env get-value SQL_SERVER
$env:SQL_DATABASE = azd env get-value SQL_DATABASE
Remove-Item Env:AZURE_CLIENT_ID -ErrorAction SilentlyContinue
python .\src\web\app.py
```

`.env.sample` on viittaus, **ei lataudu automaattisesti**. Sovellus muodostaa
salatun yhteysmerkkijonon erillisistä isäntänimi-/tietokanta-asetuksista ja tarjoaa
uuden Entra-käyttöoikeustunnuksen kutakin yhteyttä varten. ODBC-yhteyksien yhdistäminen on poistettu käytöstä, joten
suljettuja tunnisteella todennettuja yhteyksiä ei käytetä odottamatta uudelleen.

## Valvonta ja vianmääritys

Sovellus käyttää **Microsoft OpenTelemetry Distroa**, jota suosittelee nyt
Microsoft Learn uusille Python-instrumentoinneille ja OpenCensus-siirtymille.
Se alustetaan ennen Flaskia, ja se valitsee vain nimeltä mainitun `database_app` -lokittimen.
Application Insights -asetukset määritetään infrastruktuurin kautta, eikä yhteysmerkkijonoja tallenneta versionhallintaan
eikä tulosteta käyttöönoton tulosteisiin.

Automaattinen Flask-pyyntöjen telemetria ja nimetyt sovelluslokit ovat käytössä, kun
`APPLICATIONINSIGHTS_CONNECTION_STRING` on käytössä. Tämä **ei** määritä
SQL-auditointia, SQL-riippuvuuksien jäljitysvälejä, hälytyksiä tai yksityistä verkkoyhteyttä. Paikalliset testit
jättävät telemetrian pois käytöstä. Älä alusta samassa prosessissa sekä Microsoftin että Azure Monitorin
jakeluja äläkä ota käyttöön päällekkäistä App Servicen automaattista instrumentointia.

Pyyntöjen jälkeen tarkista Application Insights -lokit huomioiden tietojen viiveellä tapahtuva käsittely:

```kusto
requests
| where timestamp > ago(1h)
| project timestamp, name, resultCode, success
```

• **Kuvan käyttöönotto epäonnistuu:** Tarkista azd-versio, Docker, ACR-päätepisteen tuloste ja rekisterin roolimäärittelyn välittyminen. Yritä `azd deploy` uudelleen muutosten välityttyä; älä ota rekisterin järjestelmänvalvojan salasanoja käyttöön.
• **ODBC-virheet:** Kuvaan asennetaan ajuri 18 ja `libgssapi-krb5-2`. Natiivikehityksessä tarvitaan sama tuettu ajuri; pelkkä pyodbc:n asentaminen ei riitä.
• **Alustus epäonnistuu:** Varmista, että CLI-identiteetti ja tilaus vastaavat azd:n asetuksia, tarkista `SQL_CLIENT_IP`, ja suorita hook uudelleen. Hook peittää tarkoituksella raakoja tunnistetietoja sisältävien/ajuripoikkeusten tiedot.
  Virheissä ilmoitetaan vain SQLSTATE ja numeeriset SQL-virhekoodit, ei koskaan ajurin
  viestiä. SQLSTATE `42000` ja SQL-koodin `40615` yhdistelmä tarkoittaa SQL-palomuuriestoa.
  Välityspalvelimen kautta käytetty HTTPS echo-IP -palvelu voi ilmoittaa eri julkisen
  IP-osoitteen kuin SQL:n käyttämästä lähtevästä osoitteesta/TDS-yhteydessä. Varmista todellinen
  SQL-asiakasohjelman ulospäin näkyvä IP-osoite yksityisesti ja salli vain täsmälleen kyseinen IPv4-osoite;
  älä koskaan laajenna palomuuria kaikkien asiakasosoitteiden kattavaksi vianmäärityksen ajaksi.
• **Terveystila 503:** Tarkista skeema, tietokantaan rajatun käyttäjän SID, SELECT-oikeus ja SQL-palomuuri. Älä koskaan poista TLS-varmennusta käytöstä yhteysvirheen kiertämiseksi.
  Ajon aikaiset lokit sisältävät vain SQLSTATE-arvon ja numeeriset SQL-koodit. Kirjautumisvirheissä
  varmista, että SQL:n SID sisältää valitun hallitun identiteetin **asiakastunnuksen**.
  Alustus hylkää tarkoituksella olemassa olevan käyttäjän, jolla on eri SID; järjestelmänvalvojan
  on tarkistettava ja luotava kyseinen esimerkkikäyttäjä uudelleen sen sijaan, että hän hiljaisesti
  määrittäisi sen uudelleen.
• **Skeemamuutokset:** Päivitä hallinnolliset alustus-/migraatiot ja suorita hook uudelleen. `azd deploy` yksinään ei voi tarkoituksella muuttaa skeemaa.

## Harjoitukset, kustannukset ja siivous

Kokeile puuttuvaa tuotetunnusta ja muuta sitten tuotteen hinta nollaksi SQL Query
Editorissa järjestelmänvalvojana. `/products/1` pitäisi palauttaa `0.0`, ei `null`.
Palauta alkuperäinen hinta tämän jälkeen. Älä harjoittele tuotantodatan kanssa.

B1 App Service, Basic SQL ja Basic ACR aiheuttavat jatkuvia kuluja; Log Analyticsin
tietojen ingestointi ja tallennus voivat aiheuttaa lisäkuluja. Verkkosovelluksen pysäyttäminen ei pysäytä App Service
-palvelupaketin kustannuksia. Tutustu [hinnoittelulaskuriin](https://azure.microsoft.com/pricing/calculator/).

**Opetuksen oikopolut:** SQL:n julkinen verkkoyhteys on käytössä. `AllowAzureServices`
sallii Azuresta peräisin olevan liikenteen myös muiden asiakkaiden tilauksista sekä
tämän sovelluksen, vaikka Entra-valtuutus on silti käytössä. `DeveloperBootstrap` sallii antamasi
yhden IP-osoitteen ja säilyy, joten bootstrapin uudelleensuoritus/mahdollistaa paikallisen kehityksen.
Poista tämä sääntö, kun sitä ei enää tarvita, tai poista koko esimerkki komennolla azd.
Tuotannossa tarvitaan lisäksi API-todennus, yksityinen/rajattu verkkoyhteys, muodolliset
migraatiot, havainnoitavuuden tarkistus ja varmuuskopioiden/palautustestaus sekä riippuvuuksien päivitykset.

```powershell
$Group = azd env get-value AZURE_RESOURCE_GROUP
$Server = azd env get-value SQL_SERVER_NAME
az sql server firewall-rule delete -g $Group -s $Server -n DeveloperBootstrap
# A future azd provision recreates the declared firewall rule.
azd down
```

Tarkista poistokehotteen sisältö ja poista vain esimerkille varatut resurssit.
Poista oma paikallinen testikuvasi komennolla `docker image rm database-app:local`.

## Viralliset viitteet

Toteutus tarkastettiin näiden lähteiden perusteella **2026-12-10**.
Pilvikäyttöönotto, Entra-todennus/käyttöoikeudet ja telemetrian vastaanotto vaativat edelleen
todellisen tilauksen varmennusta varten; paikalliset mockit eivät todista niitä.

• [Pythonin vakaat julkaisut](https://www.python.org/downloads/)
• [Microsoft OpenTelemetry: Pythonin määritys](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)
• [Microsoft OpenTelemetry Distro -lähdekoodi](https://github.com/microsoft/opentelemetry-distro-python)
• [App Service -säilöt azd:n kanssa](https://learn.microsoft.com/azure/developer/azure-developer-cli/app-service-containers)
• [azd-hookit](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility)
• [ODBC Driver 18 Linuxissa](https://learn.microsoft.com/sql/connect/odbc/linux-mac/installing-the-microsoft-odbc-driver-for-sql-server)
• [ODBC Entra -käyttöoikeustunnukset](https://learn.microsoft.com/sql/connect/odbc/using-azure-active-directory)
• [CREATE USER SID:n ja TYPE:n kanssa](https://learn.microsoft.com/sql/t-sql/statements/create-user-transact-sql)
• [Azure SQL Entra -määritys](https://learn.microsoft.com/azure/azure-sql/database/authentication-aad-configure)

[Konttiesimerkkejä](../../../../examples/container-app) · [Kurssin etusivu](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->