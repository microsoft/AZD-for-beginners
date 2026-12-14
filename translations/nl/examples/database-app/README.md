# Flask en Azure SQL op App Service

**Niveau:** Gemiddeld · **Tijd:** 30–60 minuten nadat aan de vereisten is voldaan

Implementeer een alleen-lezen Flask-API met Azure Developer CLI (`azd`). Dit voorbeeld gebruikt
Microsoft Entra-tokens in plaats van SQL-wachtwoorden. Een beheerde identiteit is een Azure
identiteit die aan uw toepassing is toegewezen; Azure levert de bijbehorende referenties.

De **identieke Dockerfile werkt lokaal en in Linux App Service**. In tegenstelling tot een bron/ZIP
implementatie installeert dit het daadwerkelijke Microsoft SQL ODBC-systeemstuurprogramma en ook
de Python-pakketten. Er zijn geen wachtwoorden, API-sleutels of beheerdersreferenties voor het register
vereist.

## Wat je leert

Je richt de infrastructuur in, initialiseert de database als implementatie
beheerder en voert vervolgens de API uit als een afzonderlijke alleen-lezen identiteit.

Je zult ook een ontbrekend product onderscheiden (404) van een database-uitval (503 op
het readiness-eindpunt), en lokale tests uitvoeren zonder een Azure-abonnement.

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service container — Flask]
    Web -->|Entra managed identity + encrypted ODBC| SQL[Azure SQL — products]
    Bootstrap[Deployer's CLI identity — bootstrap only] --> SQL
    ACR[Container Registry] -->|Managed identity pull| Web
    Web -. OpenTelemetry requests and application logs .-> AI[Application Insights]
```

Resources: afzonderlijke resourcegroep, B1 Linux App Service-plan, container-Web-app,
Basic Azure Container Registry, door gebruiker toegewezen beheerde identiteit, alleen-Entra SQL
server, Basic SQL-database van 2 GB, Application Insights en Log Analytics.

## Vereisten

Installeer voor de implementatie de onderstaande tools. Docker moet Linux-containers uitvoeren.
De Python-installatie op de host voert alleen implementatiehooks uit die de standaardbibliotheek gebruiken; daarvoor zijn geen
Flask, pyodbc of een lokaal geïnstalleerd ODBC-stuurprogramma nodig.

Gebruik **dezelfde Azure-account, tenant en abonnement** voor `az` en `azd`.
De standaardsjabloon gaat uit van een menselijke gebruiker voor implementaties, niet van een CI-service-principal.

• **Azure Developer CLI:** Stabiel `azd` **1.40.1 of later**, met ondersteuning voor containerimplementatie in App Service.
• **Azure CLI:** Meld u aan met een identiteit die SQL-beheerder voor Entra kan worden.
• **Docker:** Linux-containers bouwen en uitvoeren `amd64` inclusief op ARM-ontwikkelmachines.
• **Python:** Python 3.10+ op de host voor de hooks; de toepassingsimage gebruikt **3.15.3**, de nieuwste stabiele release die op 2026-12-10 is geverifieerd.
• **PowerShell 7:** Vereist voor azd-hooks in Windows. POSIX-hooks gebruiken `sh` en `python3`.
• **Azure-machtigingen:** Resources maken plus `Microsoft.Authorization/roleAssignments/write`, bijvoorbeeld Contributor en Role Based Access Control Administrator op de implementatiescope. Tijdens het inrichten wordt AcrPull met een bereik voor ACR toegewezen aan de app en AcrPush aan degene die de implementatie uitvoert.
• **Netwerken:** Ken het openbare uitgaande IPv4-adres van uw machine. Een VPN of bedrijfsproxy kan het adres wijzigen dat SQL ziet.

```powershell
azd version
az version
docker version
azd auth login
az login
```

Python-afhankelijkheden zijn vastgezet op stabiele releases die op 2026-12-10 zijn gecontroleerd:
Flask 3.1.3, pyodbc 5.5.0, Gunicorn 27.0.1, azure-identity 1.27.1 en
microsoft-opentelemetry 1.6.0. De image gebruikt Debian 13 (Trixie), ondersteund door
Microsoft ODBC Driver 18, en installeert het actuele `msodbcsql18` pakket van
Microsofts Debian 13-repository. Bij het bouwen wordt de EULA van die driver geaccepteerd.
De Docker-build gebruikt standaard de openbare PyPI-index; `PYTHON_PACKAGE_INDEX` is een
optioneel buildargument voor de vertrouwde HTTPS-pakketmirror van een organisatie.
Plaats nooit mirrorinloggegevens in buildargumenten.

## Implementeren en initialiseren

De volgende opdrachten gebruiken PowerShell vanuit de hoofdmap van de repository. Geef zelf je eigen
openbare IPv4-adres vertrouwelijk door; plak geen accountgegevens of tokens in
Git, issues of logs. `azd` slaat omgevingswaarden op in de genegeerde `.azure`
map.

Het inrichten wijzigt Azure-resources en maakt de gedocumenteerde roltoewijzingen aan.
Bekijk de sjabloon en de gevolgen voor de kosten voordat u deze uitvoert.

```powershell
Set-Location examples\database-app
azd env new sql-demo
azd env set SQL_CLIENT_IP (Read-Host "Your public outbound IPv4 address")
azd provision
azd deploy
$WebUrl = azd env get-value WEB_APP_URI
```

Kies desgevraagd een ondersteunde regio. `AZURE_PRINCIPAL_ID`, geleverd door azd,
wordt de SQL Entra-beheerder. Verificatie met een SQL-wachtwoord is uitgeschakeld.
Het inrichten laat een verwijzing naar een containerimage in afwachting achter; de site begint
de applicatie pas weer te geven nadat `azd deploy` deze de image bouwt, pusht en selecteert.

De `postprovision` hook:

1. Bouwt een lokale kopie van de applicatie-image met een unieke tag.
2. Verkrijgt een SQL-scoped toegangstoken uit uw Azure CLI-sessie, met behulp van het
   ingerichte abonnement.
3. Geeft dat token door aan een kortstondige container via **stdin**, niet als opdrachtargumenten,
   een omgevingsbestand, een imagelaag of implementatie-uitvoer.
4. Maakt `dbo.products` aan en vult vijf rijen, maar alleen als de tabel leeg is.
5. Maakt een contained databasegebruiker voor de beheerde identiteit van de app en verleent
   **SELECT op `dbo.products` alleen**. Expliciete creatie op basis van SID voorkomt dat
   leesrechten voor de directory vereist zijn voor de SQL Server-identiteit. Voor `TYPE = E`
   beheerde identiteiten codeert deze SID de **client-ID**, niet de
   object/principal-ID. De hook leest `WEB_IDENTITY_CLIENT_ID`; de app selecteert
   dezelfde identiteit via `AZURE_CLIENT_ID`. Principal-ID's blijven correct voor
   Azure-roltoewijzingen, maar mogen niet worden gebruikt voor deze SQL-SID.
6. Voert de commit atomair uit, of maakt bij fouten een rollback, en verwijdert daarna de container en de
   image met unieke tag. Een transactionele applicatievergrendeling serialiseert bootstrap-runs.
   Het eigenaarschap van de transactie blijft bij ODBC (`autocommit=False` en
   `commit()`/`rollback()`); er wordt geen expliciete SQL `BEGIN TRANSACTION` bovenop toegevoegd.
   Succes wordt pas gelogd nadat de commit en het sluiten van de verbinding zijn voltooid.

De app initialiseert bij het opstarten nooit het schema, seedt geen gegevens en heeft geen DDL-/schrijf
bevoegdheden. Gunicorn verwerkt alleen verzoeken. Bootstrap probeert het kort opnieuw in afwachting van SQL-
gereedheid. Als dit mislukt, controleer dan uw CLI-identiteit, de SQL Entra-beheerder en het
firewalladres, en probeer het opnieuw:

```powershell
azd hooks run postprovision
azd deploy
```

Het verwijderen//vervangen van de toepassingsidentiteit brengt een bestaande
SQL-gebruiker niet stilzwijgend opnieuw in kaart: de bootstrap mislukt, zodat een beheerder die gebruiker eerst kan controleren.
Voor de migratie vanaf een oudere, op wachtwoorden gebaseerde versie van dit voorbeeld moet een
**nieuwe azd-omgeving**; het converteren van de verificatie en gebruikers van een bestaande server
is een afzonderlijke administratieve migratie.

## Controleer de geïmplementeerde API

Roep na de implementatie de onderstaande endpoints aan. De API heeft geen browserinterface of schrijf
routes. Een lege tabel is geldig; in een onaangeroerde database zou u vijf
producten moeten zien.

`/health` controleert of de app de **daadwerkelijke tabel products kan bevragen**, en niet alleen
een verbinding kan openen. Daardoor worden een ontbrekend schema en ontbrekende SELECT-
rechten, evenals verbindingsfouten, gedetecteerd.

```powershell
curl.exe --fail-with-body "$WebUrl/"
curl.exe --fail-with-body "$WebUrl/health"
curl.exe --fail-with-body "$WebUrl/products"
curl.exe --fail-with-body "$WebUrl/products/1"
curl.exe -i "$WebUrl/products/999"
```

Verwacht: home 200; health 200 met `status: healthy`; vijf producten; Laptop geprijsd op
1299.99; niet-bestaande ID 404. Een databasefout geeft health 503 en query 500 terug,
met generieke foutmeldingen die geen verbindingsgegevens/accountgegevens.

## Lokale validatie zonder Azure

Deze opdrachten bouwen de daadwerkelijke runtime en voeren unittests van de standaardbibliotheek uit.
De tests simuleren SQL-verbindingen en inloggegevens, **niet** Flask-routering of respons
serialisatie. Er is geen Azure-aanmelding, SQL-service, geheim of telemetriebestemming
nodig.

De onderstaande HTTP-fixture is expliciet **gemockte SQL**: deze verifieert Gunicorn en het
HTTP-contract, niet Azure SQL-authenticatie of SQL-syntaxis. Testbestanden zijn uitgesloten
van de applicatie-image.

```powershell
docker build --platform linux/amd64 -t database-app:local .\src\web
$Sample = (Get-Location).Path
docker run --rm --platform linux/amd64 --mount "type=bind,source=$Sample,target=/sample,readonly" `
  database-app:local python -m unittest discover -s /sample/tests -v
```

Kies voor een live lokale HTTP-smoketest een unieke containernaam en een ongebruikte poort:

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

Wacht even totdat Gunicorn is gestart voordat je verzoeken doet. Om fouten te controleren,
voer de image normaal uit **zonder SQL-instellingen**: `/` blijft 200 en `/health`
geeft 503 terug. Er is bewust geen runtime-schakelaar waarmee een nepdatabase kan worden ingeschakeld.

Infrastructuur compileren zonder inrichting:

```powershell
az bicep build --file .\infra\main.bicep --stdout | Out-Null
```

## Lokale ontwikkeling met echte SQL

Gebruik een geïnstalleerde Python 3.15 en Microsoft ODBC Driver 18 voor native ontwikkeling.
De app gebruikt uw Azure CLI-identiteit wanneer `AZURE_CLIENT_ID` niet is ingesteld. Azure stelt
die variabele in de geïmplementeerde container in op de toegewezen beheerde identiteit.

Meld u aan als de ingerichte SQL Entra-beheerder, of laat een beheerder
een afzonderlijke ontwikkelaarsgebruiker maken met de juiste databasemachtigingen. Zorg ervoor
dat de firewallregel voor ontwikkelaars overeenkomt met uw huidige uitgaande adres.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --index-url https://pypi.org/simple -r .\src\web\requirements.txt
$env:SQL_SERVER = azd env get-value SQL_SERVER
$env:SQL_DATABASE = azd env get-value SQL_DATABASE
Remove-Item Env:AZURE_CLIENT_ID -ErrorAction SilentlyContinue
python .\src\web\app.py
```

`.env.sample` is een verwijzing, **niet automatisch geladen**. De app bouwt een
versleutelde verbindingsreeks op basis van afzonderlijke hostnaam-/database-instellingen en levert
een nieuw Entra-toegangstoken voor elke verbinding. ODBC-pooling is uitgeschakeld, zodat
gesloten verbindingen die met een token zijn geverifieerd, niet onverwacht opnieuw worden gebruikt.

## Monitoring en probleemoplossing

De applicatie gebruikt de **Microsoft OpenTelemetry Distro**, die nu wordt aanbevolen door
Microsoft Learn voor nieuwe Python-instrumentatie en OpenCensus-migraties.
Deze wordt vóór Flask geïnitialiseerd en selecteert alleen de opgegeven `database_app` logger.
Instellingen voor Application Insights worden via infrastructuur aangeleverd, en niet vastgelegd als
verbindingsreeksen of afgedrukt als implementatie-uitvoer.

Automatische telemetrie van Flask-aanvragen en benoemde toepassingslogboeken worden ingeschakeld wanneer
`APPLICATIONINSIGHTS_CONNECTION_STRING` aanwezig is. Dit biedt **geen** configuratie van
SQL-auditing, afhankelijkheidsspans voor SQL, waarschuwingen of privénetwerken. Lokale tests
schakel zowel de Microsoft- als de Azure Monitor
distributies in hetzelfde proces in, en schakel geen dubbele automatische instrumentatie van App Service in.

Bekijk na aanvragen de Application Insights-logboeken en houd rekening met vertraging bij de gegevensopname:

```kusto
requests
| where timestamp > ago(1h)
| project timestamp, name, resultCode, success
```

• **Implementatie van de image mislukt:** Controleer de azd-versie, Docker, de uitvoer van het ACR-eindpunt en de propagatie van de roltoewijzing voor het register. Probeer het opnieuw `azd deploy` nadat de propagatie is voltooid; schakel geen beheerderswachtwoorden voor het register in.
• **ODBC-fouten:** De image installeert Driver 18 en `libgssapi-krb5-2`. Voor native ontwikkeling is hetzelfde ondersteunde stuurprogramma nodig; alleen pyodbc installeren is niet voldoende.
• **Bootstrap mislukt:** Controleer of de CLI-identiteit en het abonnement overeenkomen met azd, controleer `SQL_CLIENT_IP`, en voer de hook vervolgens opnieuw uit. De hook onderdrukt opzettelijk ruwe inloggegevens/en stuurprogramma-uitzonderingen.
  Fouten vermelden alleen SQLSTATE en numerieke SQL-foutcodes, nooit het
  bericht van het stuurprogramma. SQLSTATE `42000` met SQL-code `40615` duidt op een blokkering door de SQL-firewall.
  Een HTTPS-echo-IP-service die via een proxy wordt benaderd, kan een ander openbaar
  IP-adres rapporteren dan het uitgaande adres dat wordt gebruikt voor de SQL-/TDS-verbinding. Controleer privé het daadwerkelijke
  uitgaande adres van de SQL-client en sta alleen dat exacte IPv4-adres toe;
  verruim de firewall nooit voor probleemoplossing tot alle clientadressen.
• **Health 503:** Controleer het schema, de SID van de contained user, de SELECT-toekenning en de SQL-firewall. Schakel TLS-verificatie nooit uit om een verbindingsfout te omzeilen.
  Runtime-logboeken bevatten alleen SQLSTATE en numerieke SQL-codes. Controleer bij aanmeldingsfouten of
  de SQL-SID de **client-ID**.
  van de geselecteerde beheerde identiteit bevat. Bootstrap weigert bewust een bestaande gebruiker met een andere SID; een
  beheerder moet die voorbeeldgebruiker controleren en opnieuw aanmaken, in plaats van deze stilzwijgend
  opnieuw toe te wijzen.
• **Schemaveranderingen:** Werk de administratieve bootstrap-/migraties bij en voer de hook opnieuw uit. `azd deploy` kan opzettelijk het schema niet wijzigen.

## Oefeningen, kosten en opschoning

Probeer een ontbrekende product-ID en stel vervolgens via SQL Query
Editor als beheerder. `/products/1` moet opleveren `0.0`, niet `null`.
Herstel daarna de oorspronkelijke prijs. Oefen niet met productiegegevens.

B1 App Service, Basic SQL en Basic ACR brengen doorlopende kosten met zich mee; Log Analytics
voor gegevensopname en opslag kan extra kosten met zich meebrengen. Als u de webapp stopt, worden de kosten voor App Service
abonnement niet stopgezet. Raadpleeg de [prijscalculator](https://azure.microsoft.com/pricing/calculator/).

**Snelkoppelingen voor docenten:** Openbare netwerktoegang voor SQL is ingeschakeld. `AllowAzureServices`
staat verkeer afkomstig van Azure vanuit abonnementen van andere klanten toe, evenals
deze app, die nog steeds onder Entra-autorisatie valt. `DeveloperBootstrap` staat uw
opgegeven IP-adres toe en blijft behouden, zodat het opnieuw uitvoeren van bootstrap/lokale ontwikkeling werkt.
Verwijder die regel wanneer deze niet meer nodig is, of verwijder het volledige voorbeeld met azd.
Voor productie zijn ook API-authenticatie en privé/netwerktoegang met beperkte scope, formele
migraties, een controle van de waarneembaarheid, tests voor back-upherstel/en updates van afhankelijkheden nodig.

```powershell
$Group = azd env get-value AZURE_RESOURCE_GROUP
$Server = azd env get-value SQL_SERVER_NAME
az sql server firewall-rule delete -g $Group -s $Server -n DeveloperBootstrap
# A future azd provision recreates the declared firewall rule.
azd down
```

Controleer de verwijderingsprompt en verwijder alleen de resources die specifiek voor het voorbeeld zijn.
Verwijder je eigen lokale testafbeelding met `docker image rm database-app:local`.

## Officiële referenties

De implementatie is beoordeeld aan de hand van deze bronnen op **2026-12-10**.
Cloudimplementatie, Entra-authenticatie/machtigingen en telemetrie-inname nog steeds
vereisen een daadwerkelijk abonnement om dit te verifiëren; lokale mocks bewijzen dit niet.

• [Stabiele Python-releases](https://www.python.org/downloads/)
• [Microsoft OpenTelemetry: Python instellen](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)
• [Broncode van Microsoft OpenTelemetry Distro](https://github.com/microsoft/opentelemetry-distro-python)
• [App Service-containers met azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/app-service-containers)
• [azd-hooks](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility)
• [ODBC Driver 18 op Linux](https://learn.microsoft.com/sql/connect/odbc/linux-mac/installing-the-microsoft-odbc-driver-for-sql-server)
• [ODBC Entra-toegangstokens](https://learn.microsoft.com/sql/connect/odbc/using-azure-active-directory)
• [CREATE USER met SID en TYPE](https://learn.microsoft.com/sql/t-sql/statements/create-user-transact-sql)
• [Azure SQL Entra-configuratie](https://learn.microsoft.com/azure/azure-sql/database/authentication-aad-configure)

[Container-voorbeelden](../../../../examples/container-app) · [Startpagina van de cursus](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->