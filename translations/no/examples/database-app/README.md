# Flask og Azure SQL på App Service

**Nivå:** Mellomnivå · **Tid:** 30–60 minutter etter at forutsetningene er på plass

Distribuer et skrivebeskyttet Flask-API med Azure Developer CLI (`azd`). Dette eksemplet bruker
Microsoft Entra-token i stedet for SQL-passord. En administrert identitet er en identitet fra Azure
som er tilordnet programmet ditt; Azure leverer legitimasjonen.

Den **samme Dockerfile kjører lokalt og i Linux App Service**. I motsetning til en kilde/ZIP
distribusjon installerer dette den faktiske Microsoft SQL ODBC-systemdriveren i tillegg til
Python-pakkene. Ingen passord, API-nøkler eller administratorlegitimasjon for registeret er
nødvendig.

## Hva du vil lære

Du vil klargjøre infrastrukturen, initialisere databasen som utrullings-
administrator, og deretter kjøre API-et som en separat skrivebeskyttet identitet.

Du vil også skille et manglende produkt (404) fra et databaseavbrudd (503 på
beredskapsendepunktet), og kjøre lokale tester uten et Azure-abonnement.

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service container — Flask]
    Web -->|Entra managed identity + encrypted ODBC| SQL[Azure SQL — products]
    Bootstrap[Deployer's CLI identity — bootstrap only] --> SQL
    ACR[Container Registry] -->|Managed identity pull| Web
    Web -. OpenTelemetry requests and application logs .-> AI[Application Insights]
```

Ressurser: dedikert ressursgruppe, B1 Linux App Service-plan, containerbasert Web App,
Azure Container Registry på Basic-nivå, bruker tilordnet administrert identitet, Entra-autentisert SQL
server, SQL-database på Basic-nivå med 2 GB, Application Insights og Log Analytics.

## Forutsetninger

For utrulling, installer verktøyene nedenfor. Docker må kjøre Linux-containere.
Python på vertsmaskinen brukes bare til utrullingshooks fra standardbiblioteket; den trenger ikke
Flask, pyodbc eller en lokalt installert ODBC-driver.

Bruk den **samme Azure-kontoen, leieren og abonnementet** for `az` og `azd`.
Standardmalen forventer en menneskelig distribusjonsbruker, ikke en CI-tjenesteprinsipal.

• **Azure Developer CLI:** Stabil `azd` **1.40.1 eller nyere**, med støtte for distribusjon av App Service-beholdere.
• **Azure CLI:** Logg på med en identitet som kan bli SQL Entra-administrator.
• **Docker:** Bygg og kjør Linux `amd64` -beholdere, også på ARM-utviklingsmaskiner.
• **Python:** Python 3.10+ på vertsmaskinen for krokene; applikasjonsavbildningen bruker **3.15.3**, den nyeste stabile versjonen som var verifisert 2026-12-10.
• **PowerShell 7:** Kreves for azd-kroker på Windows. POSIX-kroker bruker `sh` og `python3`.
• **Azure-tillatelser:** Oppretting av ressurser pluss `Microsoft.Authorization/roleAssignments/write`, for eksempel Contributor og Role Based Access Control Administrator på distribusjonsområdet. Klargjøringen tilordner AcrPull med omfang begrenset til ACR til appen og AcrPush til den som utfører distribusjonen.
• **Nettverk:** Finn den offentlige utgående IPv4-adressen til maskinen din. En VPN eller bedriftsproxy kan endre adressen SQL ser.

```powershell
azd version
az version
docker version
azd auth login
az login
```

Python-avhengighetene er låst til stabile utgivelser kontrollert 2026-12-10:
Flask 3.1.3, pyodbc 5.5.0, Gunicorn 27.0.1, azure-identity 1.27.1 og
microsoft-opentelemetry 1.6.0. Avbildningen bruker Debian 13 (Trixie), som støttes av
Microsoft ODBC Driver 18, og installerer den gjeldende `msodbcsql18` pakken fra
Microsofts Debian 13-repositorium. Byggingen godtar lisensavtalen for denne driveren.
Docker-byggingen bruker som standard den offentlige PyPI-indeksen; `PYTHON_PACKAGE_INDEX` er et valgfritt byggargument for
organisasjonens pålitelige HTTPS-pakkespeil.
Legg aldri legitimasjon for speilet i byggargumenter.

## Distribuer og initialiser

Kommandoene nedenfor bruker PowerShell fra roten av repositoriet. Oppgi din egen
offentlige IPv4-adresse privat; ikke lim inn kontoinformasjon eller tokener i
Git, saker eller logger. `azd` lagrer miljøverdier under den ignorerte `.azure`
katalogen.

Klargjøring endrer Azure-ressurser og oppretter de dokumenterte rolletildelingene.
Gå gjennom malen og kostnadskonsekvensene før du kjører den.

```powershell
Set-Location examples\database-app
azd env new sql-demo
azd env set SQL_CLIENT_IP (Read-Host "Your public outbound IPv4 address")
azd provision
azd deploy
$WebUrl = azd env get-value WEB_APP_URI
```

Velg en støttet region når du blir bedt om det. `AZURE_PRINCIPAL_ID`, levert av azd,
blir SQL Entra-administratoren. SQL-passordautentisering er deaktivert.
Klargjøringen etterlater en ventende referanse til containeravbildningen; nettstedet begynner å levere
programmet først etter at `azd deploy` bygger, sender og velger avbildningen.

Den `postprovision` hooken:

1. Bygger en lokalt lagret kopi av applikasjonsbildet med en unik tag.
2. Henter et SQL-avgrenset tilgangstoken fra Azure CLI-økten din ved hjelp av det
   klargjorte abonnementet.
3. Sender dette tokenet til en kortvarig container på **stdin**, ikke som kommandolinjeargumenter,
   en miljøfil, et bildelag eller distribusjonsutdata.
4. Oppretter `dbo.products` og fyller fem rader bare når tabellen er tom.
5. Oppretter en databasebruker som er avgrenset til databasen, for appens administrerte identitet og gir
   **SELECT på `dbo.products` bare**. Eksplisitt oppretting basert på SID unngår krav om
   lesetillatelser i katalogen for SQL-serveridentiteten. For `TYPE = E`
   administrerte identiteter koder denne SID-en identitetens **klient-ID**, ikke dens
   objekt/hoved-ID. Hooken leser `WEB_IDENTITY_CLIENT_ID`; appen velger
   den samme identiteten gjennom `AZURE_CLIENT_ID`. Hoved-ID-er forblir gyldige for
   Azure-rolletildelinger, men må ikke brukes for denne SQL-SID-en.
6. Fullfører atomisk, eller ruller tilbake ved feil, og fjerner deretter containeren og
   bildet med unik tag. En transaksjonell applikasjonslås serialiserer bootstrap-kjøringer.
   Transaksjonseierskapet forblir hos ODBC (`autocommit=False` og
   `commit()`/`rollback()`); ingen eksplisitt SQL `BEGIN TRANSACTION` legges til i tillegg.
   Suksess loggføres først når commit og tilkoblingslukking er fullført.

Appen initialiserer aldri skjemaet eller legger inn startdata ved oppstart, og har ingen DDL/skrive
tillatelser. Gunicorn betjener bare forespørsler. Bootstrap prøver på nytt en kort stund for SQL
beredskap. Hvis det mislykkes, kontroller CLI-identiteten din, SQL Entra-administratoren og
brannmuradressen, og prøv på nytt:

```powershell
azd hooks run postprovision
azd deploy
```

Sletting//utskifting av programidentiteten tilordner ikke i det stille en eksisterende
SQL-bruker: bootstrap feiler, slik at en administrator kan gjennomgå brukeren først.
Migreringen fra en eldre passordbasert versjon av dette eksemplet bør bruke et
**nytt azd-miljø**; konvertering av en eksisterende servers autentisering og brukere
er en separat administrativ migrering.

## Bekreft det utrullede API-et

Etter utrulling kaller du endepunktene nedenfor. API-et har ikke noe nettlesergrensesnitt eller skriveruter
ruter. En tom tabell er gyldig; i en urørt database skal du se fem
produkter.

`/health` kontrollerer at appen kan utføre spørringer mot **den faktiske products-tabellen**, ikke bare
åpne en tilkobling. Den oppdager derfor manglende skjema og manglende SELECT-
tillatelse samt tilkoblingsfeil.

```powershell
curl.exe --fail-with-body "$WebUrl/"
curl.exe --fail-with-body "$WebUrl/health"
curl.exe --fail-with-body "$WebUrl/products"
curl.exe --fail-with-body "$WebUrl/products/1"
curl.exe -i "$WebUrl/products/999"
```

Forventet: home 200; health 200 med `status: healthy`; fem produkter; Laptop til
1299.99; ikke-eksisterende ID 404. En databasefeil gir health 503 og query 500,
med generiske feil som ikke røper tilkoblings/kontodetaljer.

## Lokal validering uten Azure

Disse kommandoene bygger den faktiske kjøretiden og kjører enhetstester fra standardbiblioteket.
Testene bruker mockede SQL-tilkoblinger og legitimasjon, **ikke** Flask-ruting eller respons
serialisering. Ingen Azure-innlogging, SQL-tjeneste, hemmelighet eller telemetrimottaker er
nødvendig.

HTTP-fixturen nedenfor er eksplisitt **mocket SQL**: den verifiserer Gunicorn og
HTTP-kontrakten, ikke Azure SQL-autentisering eller SQL-syntaks. Testfiler er ekskludert
fra applikasjonsbildet.

```powershell
docker build --platform linux/amd64 -t database-app:local .\src\web
$Sample = (Get-Location).Path
docker run --rm --platform linux/amd64 --mount "type=bind,source=$Sample,target=/sample,readonly" `
  database-app:local python -m unittest discover -s /sample/tests -v
```

For en live lokal HTTP-røyketest, velg et unikt containernavn og en ubrukt port:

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

Vent et øyeblikk på at Gunicorn starter før du sender forespørsler. For å kontrollere feil,
kjør imaget normalt **uten SQL-innstillinger**: `/` forblir 200 og `/health`
returnerer 503. Det finnes med vilje ingen bryter under kjøring som aktiverer en falsk database.

Kompiler infrastrukturen uten å klargjøre ressurser:

```powershell
az bicep build --file .\infra\main.bicep --stdout | Out-Null
```

## Lokal utvikling med ekte SQL

Bruk en installert Python 3.15 og Microsoft ODBC Driver 18 for utvikling av native apper.
Appen bruker identiteten din i Azure CLI når `AZURE_CLIENT_ID` ikke er angitt. Azure angir
den variabelen til den tilordnede administrerte identiteten i den distribuerte containeren.

Logg på som den klargjorte SQL Entra-administratoren, eller be en administrator
opprette en separat utviklerbruker med passende databasetillatelser. Sørg for at
utviklerens brannmurregel samsvarer med din nåværende utgående adresse.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --index-url https://pypi.org/simple -r .\src\web\requirements.txt
$env:SQL_SERVER = azd env get-value SQL_SERVER
$env:SQL_DATABASE = azd env get-value SQL_DATABASE
Remove-Item Env:AZURE_CLIENT_ID -ErrorAction SilentlyContinue
python .\src\web\app.py
```

`.env.sample` er en referanse, **lastes ikke inn automatisk**. Appen bygger en
kryptert tilkoblingsstreng fra separate vertsnavn/databaseinnstillinger og leverer
et nytt Entra-tilgangstoken for hver tilkobling. ODBC-pooling er deaktivert, slik at
lukkede, tokenautentiserte tilkoblinger ikke gjenbrukes uventet.

## Overvåking og feilsøking

Programmet bruker **Microsoft OpenTelemetry Distro**, som nå anbefales av
Microsoft Learn for ny instrumentering av Python og OpenCensus-migreringer.
Den initialiseres før Flask og velger bare den navngitte `database_app` loggeren.
Innstillinger for Application Insights leveres via infrastrukturen, ikke ved å legge inn
tilkoblingsstrenger i kildekoden eller skrive ut distribusjonsutdata.

Automatisk telemetri for Flask-forespørsler og navngitte applikasjonslogger aktiveres når
`APPLICATIONINSIGHTS_CONNECTION_STRING` er til stede. Dette innebærer **ikke** konfigurering av
SQL-revisjon, SQL-avhengighetsspan, varsler eller privat nettverk. Lokale tester
lar telemetrien være deaktivert. Ikke initialiser både Microsoft- og Azure Monitor-distribusjoner
i samme prosess, eller aktiver duplisert automatisk instrumentering for App Service.

Etter forespørsler kan du undersøke logger i Application Insights, og ta høyde for forsinkelse i datainntaket:

```kusto
requests
| where timestamp > ago(1h)
| project timestamp, name, resultCode, success
```

• **Bildeutrulling mislykkes:** Kontroller azd-versjonen, Docker, ACR-endepunktutdataene og spredningen av rolletilordningen for registeret. Prøv på nytt `azd deploy` etter spredningen; ikke aktiver administratorpassord for registeret.
• **ODBC-feil:** Bildet installerer Driver 18 og `libgssapi-krb5-2`. Lokal utvikling krever den samme støttede driveren; det er ikke nok å installere pyodbc alene.
• **Bootstrap mislykkes:** Bekreft at CLI-identiteten og abonnementet samsvarer med azd, kontroller `SQL_CLIENT_IP`og kjør deretter hooken på nytt. Hooken undertrykker med hensikt rå legitimasjonsopplysninger og/driverunntak.
  Feil rapporterer bare SQLSTATE og numeriske SQL-feilkoder, aldri driverens
  melding. SQLSTATE `42000` med SQL-kode `40615` angir at SQL-brannmuren har avvist tilkoblingen.
  En HTTPS-tjeneste som returnerer IP-adressen, og som nås via en proxy, kan rapportere en annen offentlig
  IP-adresse enn utgåendeadressen som brukes av SQL-/TDS-tilkoblingen. Bekreft den faktiske
  utgåendeadressen til SQL-klienten privat, og tillat bare den nøyaktige IPv4-adressen;
  utvid aldri brannmurregelen til alle klientadresser for feilsøking.
• **Helsetilstand 503:** Kontroller skjemaet, SID-en til den inneholdte brukeren, SELECT-tillatelsen og SQL-brannmuren. Deaktiver aldri TLS-verifisering for å omgå en tilkoblingsfeil.
  Kjøretidslogger inneholder bare SQLSTATE og numeriske SQL-koder. Ved påloggingsfeil,
  kontroller at SQL-SID-en inneholder den valgte administrerte identitetens **klient-ID**.
  Bootstrap avviser med hensikt en eksisterende bruker med en annen SID; en
  administrator må gjennomgå og opprette eksempelbrukeren på nytt i stedet for å gjøre det i stillhet ved å
  tilordne den på nytt.
• **Skjemendringer:** Oppdater administrative bootstrap-/migreringer og kjør hooken på nytt. `azd deploy` alene kan med hensikt ikke endre skjemaet.

## Øvelser, kostnader og opprydding

Prøv en manglende produkt-ID, og sett deretter prisen på et produkt til null via SQL Query
Editor som administrator. `/products/1` skal returnere `0.0`, ikke `null`.
Gjenopprett den opprinnelige prisen etterpå. Ikke øv på produksjonsdata.

B1 App Service, Basic SQL og Basic ACR medfører løpende kostnader; Log Analytics
inntak og lagring kan medføre ekstra kostnader. Hvis du stopper webappen, stopper ikke kostnadene for App Service
planen. Se [priskalkulatoren](https://azure.microsoft.com/pricing/calculator/).

**Undervisningssnarveier:** Offentlig nettverkstilgang for SQL er aktivert. `AllowAzureServices`
tillater trafikk med opprinnelse i Azure fra andre kunders abonnementer, samt
denne appen, fortsatt underlagt Entra-autorisasjon. `DeveloperBootstrap` tillater din
én oppgitt IP-adresse og blir værende, slik at en ny kjøring av bootstrap/lokal utvikling fungerer.
Fjern denne regelen når den ikke lenger trengs, eller fjern hele eksemplet med azd.
Produksjon krever også API-autentisering, privat/nettverk med begrenset omfang, formelle
migreringer, gjennomgang av observerbarhet, sikkerhetskopiering/testing av gjenoppretting og oppdateringer av avhengigheter.

```powershell
$Group = azd env get-value AZURE_RESOURCE_GROUP
$Server = azd env get-value SQL_SERVER_NAME
az sql server firewall-rule delete -g $Group -s $Server -n DeveloperBootstrap
# A future azd provision recreates the declared firewall rule.
azd down
```

Gå gjennom bekreftelsesmeldingen for sletting, og fjern bare ressursene som er dedikert til eksempelet.
Fjern ditt eget lokale testbilde med `docker image rm database-app:local`.

## Offisielle referanser

Implementasjonen ble gjennomgått mot disse kildene den **2026-12-10**.
Skyutrulling, Entra-autentisering/tillatelser og inntak av telemetri fortsatt
krever et faktisk abonnement for å kunne verifiseres; lokale mocker beviser dem ikke.

• [Stabile Python-utgivelser](https://www.python.org/downloads/)
• [Microsoft OpenTelemetry: Python-oppsett](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)
• [Kildekode for Microsoft OpenTelemetry Distro](https://github.com/microsoft/opentelemetry-distro-python)
• [App Service-beholdere med azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/app-service-containers)
• [azd-kroker](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility)
• [ODBC Driver 18 på Linux](https://learn.microsoft.com/sql/connect/odbc/linux-mac/installing-the-microsoft-odbc-driver-for-sql-server)
• [ODBC Entra-tilgangstokener](https://learn.microsoft.com/sql/connect/odbc/using-azure-active-directory)
• [CREATE USER med SID og TYPE](https://learn.microsoft.com/sql/t-sql/statements/create-user-transact-sql)
• [Entra-konfigurasjon for Azure SQL](https://learn.microsoft.com/azure/azure-sql/database/authentication-aad-configure)

[Eksempler på containere](../../../../examples/container-app) · [Kurshjem](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->