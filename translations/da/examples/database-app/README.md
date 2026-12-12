# Flask og Azure SQL på App Service

**Niveau:** Mellemniveau · **Tid:** 30–60 minutter efter forudsætningerne

Udrul en skrivebeskyttet Flask-API med Azure Developer CLI (`azd`). Dette eksempel bruger
Microsoft Entra-tokens i stedet for SQL-adgangskoder. En administreret identitet er en Azure
identitet, der er tildelt dit program; Azure leverer dens legitimationsoplysninger.

Den **samme Dockerfile kører lokalt og i Linux App Service**. I modsætning til en kilde/ZIP-
implementering installerer dette den faktiske Microsoft SQL ODBC-systemdriver samt Python-pakkerne. Ingen adgangskoder, API-nøgler eller administratoroplysninger til containerregisteret er
påkrævet.
nødvendige.

## Det lærer du

Du klargør infrastrukturen, initialiserer databasen som udrulnings
administrator og kører derefter API'et som en separat skrivebeskyttet identitet.

Du vil også kunne skelne et manglende produkt (404) fra et databaseudfald (503 på
readiness-endpointet), og køre lokale tests uden et Azure-abonnement.

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service container — Flask]
    Web -->|Entra managed identity + encrypted ODBC| SQL[Azure SQL — products]
    Bootstrap[Deployer's CLI identity — bootstrap only] --> SQL
    ACR[Container Registry] -->|Managed identity pull| Web
    Web -. OpenTelemetry requests and application logs .-> AI[Application Insights]
```

Ressourcer: dedikeret ressourcegruppe, B1 Linux App Service-plan, containerbaseret Web App,
Basic Azure Container Registry, bruger­tildelt administreret identitet, Entra-only SQL
server, Basic SQL-database på 2 GB, Application Insights og Log Analytics.

## Forudsætninger

Til udrulning skal du installere værktøjerne nedenfor. Docker skal køre Linux-containere.
Værtens Python kører kun standardbiblioteksbaserede hooks til udrulning; den behøver ikke
Flask, pyodbc eller en lokalt installeret ODBC-driver.

Brug den **samme Azure-konto, lejer og abonnement** til `az` og `azd`.
Standardskabelonen forventer en menneskelig udrulningsbruger, ikke en CI-serviceprincipal.

• **Azure Developer CLI:** Stabil `azd` **1.40.1 eller nyere**, med understøttelse af containerudrulning til App Service.
• **Azure CLI:** Log ind med en identitet, der kan blive SQL Entra-administrator.
• **Docker:** Byg og kør Linux- `amd64` containere, også på ARM-udviklingsmaskiner.
• **Python:** Python 3.10+ på værten til hooks; applikationsafbildningen bruger **3.15.3**, den seneste stabile version, der blev verificeret den 2026-12-10.
• **PowerShell 7:** Påkrævet til azd-hooks på Windows. POSIX-hooks bruger `sh` og `python3`.
• **Azure-tilladelser:** Oprettelse af ressourcer samt `Microsoft.Authorization/roleAssignments/write`, f.eks. Contributor og Role Based Access Control Administrator på udrulningsomfanget. Klargøringen tildeler ACR-afgrænset AcrPull til appen og AcrPush til den, der udfører udrulningen.
• **Netværk:** Kend din maskines offentlige udgående IPv4-adresse. En VPN eller virksomhedsproxy kan ændre den adresse, SQL ser.

```powershell
azd version
az version
docker version
azd auth login
az login
```

Python-afhængighederne er fastlåst til stabile udgivelser, der blev kontrolleret den 2026-12-10:
Flask 3.1.3, pyodbc 5.5.0, Gunicorn 27.0.1, azure-identity 1.27.1 og
microsoft-opentelemetry 1.6.0. Billedet bruger Debian 13 (Trixie), som understøttes af
Microsoft ODBC Driver 18 og installerer den aktuelle `msodbcsql18` pakke fra
Microsofts Debian 13-arkiv. Bygningen accepterer driverens EULA.
Docker-bygningen bruger som standard det offentlige PyPI-indeks; `PYTHON_PACKAGE_INDEX` er et
valgfrit build-argument til en organisations betroede HTTPS-pakkespejl.
Placér aldrig spejlens adgangsoplysninger i build-argumenter.

## Udrul og initialisér

De følgende kommandoer bruger PowerShell fra repositoryts rod. Angiv din egen
offentlige IPv4-adresse privat; indsæt ikke kontooplysninger eller tokens i
Git, issues eller logs. `azd` gemmer miljøværdier under den ignorerede `.azure`
mappe.

Provisionering ændrer Azure-ressourcer og opretter de dokumenterede rolletildelinger.
Gennemgå skabelonen og omkostningsmæssige konsekvenser, før du kører den.

```powershell
Set-Location examples\database-app
azd env new sql-demo
azd env set SQL_CLIENT_IP (Read-Host "Your public outbound IPv4 address")
azd provision
azd deploy
$WebUrl = azd env get-value WEB_APP_URI
```

Vælg en understøttet region, når du bliver bedt om det. `AZURE_PRINCIPAL_ID`, leveret af azd,
bliver SQL Entra-administrator. SQL-adgangskodegodkendelse er deaktiveret.
Klargøringen efterlader en afventende reference til containerafbildningen; webstedet begynder først at vise
programmet, når `azd deploy` det bygger, skubber og vælger sin afbildning.

Den `postprovision` hook:

1. Opretter en lokal kopi af applikationsafbildningen med et entydigt mærke.
2. Henter et SQL-afgrænset adgangstoken fra din Azure CLI-session ved hjælp af det
   klargjorte abonnement.
3. Videregiver dette token til en kortlivet container på **stdin**, ikke som kommandolinjeargumenter,
   en miljøfil, et imagelag eller output fra udrulningen.
4. Opretter `dbo.products` og indsætter fem rækker, kun hvis tabellen er tom.
5. Opretter en indeholdt databasebruger til appens administrerede identitet og giver
   **SELECT på `dbo.products` udelukkende**. Eksplicit SID-baseret oprettelse gør det unødvendigt at kræve
   læserettigheder i kataloget for SQL-serveridentiteten. For `TYPE = E`
   administrerede identiteter koder dette SID identitetens **client ID**, ikke dens
   objekt/principal-id. Hooken læser `WEB_IDENTITY_CLIENT_ID`; appen vælger
   den samme identitet via `AZURE_CLIENT_ID`.
   Azure-rolletildelinger, men må ikke bruges til dette SQL-SID.
6. Gennemfører atomisk eller ruller tilbage ved fejl og fjerner derefter sin container og
   unikmærkede afbildning. En transaktionsbaseret programlås serialiserer bootstrapkørsler.
   Transaktionsejerskabet forbliver hos ODBC (`autocommit=False` og
   `commit()`/`rollback()`); ingen eksplicit SQL `BEGIN TRANSACTION` føjes oveni.
   Succes logges først, når commit og lukning af forbindelsen er fuldført.

Appen initialiserer aldrig skemaet eller indlæser startdata ved opstart og har ingen DDL/skrive
rettigheder. Bootstrap forsøger kortvarigt igen at opnå SQL
parathed. Hvis det mislykkes, skal du kontrollere din CLI-identitet, SQL Entra-administrator og
firewalladresse og prøve igen:

```powershell
azd hooks run postprovision
azd deploy
```

Sletning/udskiftning af programidentiteten omtilknytter ikke automatisk en eksisterende
SQL-bruger: bootstrap fejler, så en administrator først kan gennemgå denne bruger.
Migreringen fra en ældre adgangskodebaseret version af dette eksempel bør bruge et
**nyt azd-miljø**; konvertering af en eksisterende servers autentificering og brugere
er en separat administrativ migrering.

## Bekræft det udrullede API

Efter udrulning skal du kalde endepunkterne nedenfor. API'et har ingen browsergrænseflade eller skrive-
ruter. En tom tabel er gyldig; på en urørt database bør du se fem
produkter.

`/health` kontrollerer, at appen kan forespørge i den **faktiske produkttabel**, ikke blot
åbne en forbindelse. Den opdager derfor manglende skema og manglende SELECT-
tilladelse samt forbindelsesfejl.

```powershell
curl.exe --fail-with-body "$WebUrl/"
curl.exe --fail-with-body "$WebUrl/health"
curl.exe --fail-with-body "$WebUrl/products"
curl.exe --fail-with-body "$WebUrl/products/1"
curl.exe -i "$WebUrl/products/999"
```

Forventet: home 200; health 200 med `status: healthy`; fem produkter; Laptop prissat til
1299.99; ikke-eksisterende ID 404. En databasefejl returnerer health 503 og query 500,
med generiske fejl, der ikke afslører forbindelses-/kontooplysninger.

## Lokal validering uden Azure

Disse kommandoer bygger det faktiske runtime-miljø og kører standardbibliotekets enhedstests.
Testene simulerer SQL-forbindelser og legitimationsoplysninger, **ikke** Flask-routing eller svar
serialisering. Der er ikke brug for Azure-login, SQL-tjeneste, hemmelighed eller telemetridestination
for at køre testene.

HTTP-fixturen nedenfor er eksplicit **mocket SQL**: den verificerer Gunicorn og den
HTTP-kontrakt, ikke Azure SQL-autentificering eller SQL-syntaks. Testfiler er udelukket
fra applikationsimaget.

```powershell
docker build --platform linux/amd64 -t database-app:local .\src\web
$Sample = (Get-Location).Path
docker run --rm --platform linux/amd64 --mount "type=bind,source=$Sample,target=/sample,readonly" `
  database-app:local python -m unittest discover -s /sample/tests -v
```

Til en live lokal HTTP-smoketest skal du vælge et unikt containernavn og en ubrugt port:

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

Vent et øjeblik, mens Gunicorn starter, før du sender forespørgsler. For at kontrollere fejl,
kør billedet normalt **uden SQL-indstillinger**: `/` forbliver 200 og `/health`
returnerer 503. Der findes bevidst ingen indstilling under kørsel, der aktiverer en falsk database.

Kompilér infrastrukturen uden klargøring:

```powershell
az bicep build --file .\infra\main.bicep --stdout | Out-Null
```

## Lokal udvikling med rigtig SQL

Brug en installeret Python 3.15 og Microsoft ODBC Driver 18 til nativeudvikling.
Appen bruger din Azure CLI-identitet, når `AZURE_CLIENT_ID` ikke er angivet. Azure indstiller
den variabel til den tildelte administrerede identitet i den udrullede container.

Log ind som den klargjorte SQL Entra-administrator, eller få en administrator til at
oprette en separat udviklerbruger med passende databaserettigheder. Sørg for, at
udviklerens firewallregel matcher din aktuelle udgående adresse.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --index-url https://pypi.org/simple -r .\src\web\requirements.txt
$env:SQL_SERVER = azd env get-value SQL_SERVER
$env:SQL_DATABASE = azd env get-value SQL_DATABASE
Remove-Item Env:AZURE_CLIENT_ID -ErrorAction SilentlyContinue
python .\src\web\app.py
```

`.env.sample` er en reference, **ikke automatisk indlæst**. Appen opbygger en
krypteret forbindelsesstreng ud fra separate værtsnavn/databaseindstillinger og leverer
et nyt Entra-adgangstoken for hver forbindelse. ODBC-pooling er deaktiveret, så
lukkede, tokenautentificerede forbindelser ikke genbruges uventet.

## Overvågning og fejlfinding

Programmet bruger den **Microsoft OpenTelemetry Distro**, som nu anbefales af
Microsoft Learn til ny Python-instrumentering og OpenCensus-migreringer.
Den initialiseres før Flask og vælger kun den navngivne `database_app` logger.
Application Insights-indstillinger leveres via infrastrukturen, ikke via indtjekkede
forbindelsesstrenge eller udskrevne implementeringsoutput.

Automatisk Flask-anmodningstelemetri og navngivne programlogge er aktiveret, når
`APPLICATIONINSIGHTS_CONNECTION_STRING` er til stede. Dette gør **ikke** konfigurerer
SQL-auditering, SQL-afhængighedsspan, alarmer eller privat netværk. Lokale tests
lader telemetrien være deaktiveret. Initialiser ikke både Microsoft- og Azure Monitor-
distributioner i samme proces, og aktivér ikke dobbelt automatisk instrumentering af App Service.

Efter anmodningerne skal du undersøge Application Insights Logs, da der kan være forsinkelse på dataindlæsningen:

```kusto
requests
| where timestamp > ago(1h)
| project timestamp, name, resultCode, success
```

• **Implementering af containerimage mislykkes:** Kontrollér azd-versionen, Docker, ACR-endpointoutputtet og udbredelsen af rolletildelingen til registreringsdatabasen. Prøv igen `azd deploy` efter udbredelsen; aktivér ikke administratoradgangskoder for registreringsdatabasen.
• **ODBC-fejl:** Aftrykket installerer Driver 18 og `libgssapi-krb5-2`. Native udvikling kræver den samme understøttede driver; det er ikke nok kun at installere pyodbc.
• **Bootstrap mislykkes:** Bekræft, at CLI-identiteten og abonnementet stemmer overens med azd, og kontrollér `SQL_CLIENT_IP`, og kør derefter hooken igen. Hooken undertrykker bevidst rå legitimationsoplysninger/og driverundtagelser.
  Fejl rapporterer kun SQLSTATE og numeriske SQL-fejlkoder, aldrig driverens
  meddelelse. SQLSTATE `42000` med SQL-kode `40615` angiver en afvisning fra SQL-firewallen.
  En HTTPS-echo-IP-tjeneste, der tilgås via en proxy, kan rapportere en anden offentlig
  IP-adresse end den udgående adresse, der bruges af SQL-/TDS-forbindelsen. Bekræft den faktiske
  SQL-klientens udgående IP-adresse privat, og tillad kun den nøjagtige IPv4-adresse;
  udvid aldrig firewallen til alle klientadresser under fejlfinding.
• **Sundhedsstatus 503:** Kontrollér skemaet, SID'et for den indeholdte bruger, SELECT-tilladelsen og SQL-firewallen. Deaktivér aldrig TLS-verifikation for at omgå en forbindelsesfejl.
  Kørselslogfiler indeholder kun SQLSTATE og numeriske SQL-koder. Ved loginfejl
  kontrollér, at SQL-SID'et koder den valgte administrerede identitets **klient-id**.
  Bootstrap afviser bevidst en eksisterende bruger med et andet SID; en
  administrator skal gennemgå og oprette denne eksempelbruger igen i stedet for lydløst at
  tilknytte den igen.
• **Skemaændringer:** Opdatér de administrative bootstrap/migreringer, og kør hooken igen. `azd deploy` alene kan med vilje ikke ændre skemaet.

## Øvelser, omkostninger og oprydning

Prøv et manglende produkt-id, og sæt derefter prisen på et produkt til nul via SQL Query
Redaktør som administrator. `/products/1` bør returnere `0.0`, ikke `null`.
Gendan den oprindelige pris bagefter. Øv dig ikke på produktionsdata.

B1 App Service, Basic SQL og Basic ACR medfører løbende omkostninger; Log Analytics
indlæsning og lagring kan medføre ekstra omkostninger. Hvis webappen stoppes, stopper det ikke App Service
-planens omkostninger. Se [prisberegneren](https://azure.microsoft.com/pricing/calculator/).

**Genveje til undervisning:** Offentlig netværksadgang til SQL er aktiveret. `AllowAzureServices`
tillader trafik fra Azure fra andre kunders abonnementer samt
denne app, stadig underlagt Entra-autorisation. `DeveloperBootstrap` giver adgang til din
én angivet IP-adresse og bevares, så genkørsel af bootstrap/fungerer til lokal udvikling.
Fjern denne regel, når den ikke længere er nødvendig, eller fjern hele eksemplet med azd.
Produktion kræver også API-godkendelse, privat/netværk med begrænset omfang, formelle
migreringer, gennemgang af observerbarhed, test af sikkerhedskopiering og/gendannelse samt opdateringer af afhængigheder.

```powershell
$Group = azd env get-value AZURE_RESOURCE_GROUP
$Server = azd env get-value SQL_SERVER_NAME
az sql server firewall-rule delete -g $Group -s $Server -n DeveloperBootstrap
# A future azd provision recreates the declared firewall rule.
azd down
```

Gennemgå prompten om sletning, og fjern kun de ressourcer, der er dedikeret til eksemplet.
Fjern dit eget lokale testbillede med `docker image rm database-app:local`.

## Officielle referencer

Implementeringen blev gennemgået i forhold til disse kilder den **2026-12-10**.
Cloududrulning, Entra-godkendelse/tilladelser og indlæsning af telemetri stadig
kræver et faktisk abonnement for at blive verificeret; lokale mocks beviser dem ikke.

• [Stabile Python-udgivelser](https://www.python.org/downloads/)
• [Microsoft OpenTelemetry: Python-opsætning](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)
• [Microsoft OpenTelemetry-kildekode](https://github.com/microsoft/opentelemetry-distro-python)
• [App Service-containere med azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/app-service-containers)
• [azd-hooks](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility)
• [ODBC Driver 18 på Linux](https://learn.microsoft.com/sql/connect/odbc/linux-mac/installing-the-microsoft-odbc-driver-for-sql-server)
• [ODBC Entra-adgangstokens](https://learn.microsoft.com/sql/connect/odbc/using-azure-active-directory)
• [CREATE USER med SID og TYPE](https://learn.microsoft.com/sql/t-sql/statements/create-user-transact-sql)
• [Azure SQL Entra-konfiguration](https://learn.microsoft.com/azure/azure-sql/database/authentication-aad-configure)

[Eksempler på containere](../../../../examples/container-app) · [Kursusforside](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->