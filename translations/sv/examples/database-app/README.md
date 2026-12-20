# Flask och Azure SQL på App Service

**Nivå:** Mellannivå · **Tid:** 30–60 minuter efter förkunskaperna

Distribuera ett skrivskyddat Flask-API med Azure Developer CLI (`azd`). Det här exemplet använder
Microsoft Entra-token i stället för SQL-lösenord. En hanterad identitet är en Azure
identitet som tilldelas ditt program; Azure tillhandahåller dess autentiseringsuppgifter.

Samma **Dockerfile körs lokalt och i Linux App Service**. Till skillnad från en käll-/ZIP
distribution installerar detta den faktiska Microsoft SQL ODBC-systemdrivrutinen samt
Python-paketen. Inga lösenord, API-nycklar eller administratörsuppgifter för registret krävs
.

## Vad du kommer att lära dig

Du kommer att tillhandahålla infrastrukturen, initiera databasen som driftsättnings
administratör och sedan köra API:et som en separat skrivskyddad identitet.

Du kommer också att skilja en produkt som saknas (404) från ett databasavbrott (503 på
readiness-endpointen), och köra lokala tester utan en Azure-prenumeration.

```mermaid
flowchart LR
    User -->|HTTPS| Web[App Service container — Flask]
    Web -->|Entra managed identity + encrypted ODBC| SQL[Azure SQL — products]
    Bootstrap[Deployer's CLI identity — bootstrap only] --> SQL
    ACR[Container Registry] -->|Managed identity pull| Web
    Web -. OpenTelemetry requests and application logs .-> AI[Application Insights]
```

Resurser: dedikerad resursgrupp, B1 Linux App Service-plan, containerbaserad Web App,
Azure Container Registry på Basic-nivå, användartilldelad hanterad identitet, Entra-exklusiv SQL
server, SQL-databas på 2 GB på Basic-nivå, Application Insights och Log Analytics.

## Förutsättningar

Installera verktygen nedan för driftsättning. Docker måste köra Linux-containrar.
Värd-Python används endast för driftsättningshookar från standardbiblioteket; den behöver inte
Flask, pyodbc eller en lokalt installerad ODBC-drivrutin.

Använd **samma Azure-konto, klientorganisation och prenumeration** för `az` och `azd`.
Standardmallen förutsätter en mänsklig distributionsanvändare, inte en CI-tjänstprincipal.

• **Azure Developer CLI:** Stabil `azd` **1.40.1 eller senare**, med stöd för containerdistribution till App Service.
• **Azure CLI:** Logga in med en identitet som kan bli SQL Entra-administratör.
• **Docker:** Bygg och kör Linux `amd64` containrar, även på ARM-utvecklingsdatorer.
• **Python:** Python 3.10+ på värden för hookarna; programavbildningen använder **3.15.3**, den senaste stabila versionen som verifierades 2026-12-10.
• **PowerShell 7:** Krävs för Windows-azd-hooks. POSIX-hooks använder `sh` och `python3`.
• **Azure-behörigheter:** Resursskapande samt `Microsoft.Authorization/roleAssignments/write`, till exempel Contributor och Role Based Access Control Administrator vid distributionsomfånget. Etableringen tilldelar ACR-avgränsad AcrPull till appen och AcrPush till den som distribuerar.
• **Nätverk:** Ta reda på datorns utgående offentliga IPv4-adress. En VPN eller företagsproxy kan ändra adressen som SQL ser.

```powershell
azd version
az version
docker version
azd auth login
az login
```

Python-beroenden är låsta till stabila versioner som kontrollerades 2026-12-10:
Flask 3.1.3, pyodbc 5.5.0, Gunicorn 27.0.1, azure-identity 1.27.1 och
microsoft-opentelemetry 1.6.0. Avbildningen använder Debian 13 (Trixie), som stöds av
Microsoft ODBC Driver 18 och installerar det aktuella `msodbcsql18` paketet från
Microsofts Debian 13-repo. Byggprocessen accepterar drivrutinens EULA.
Docker-bygget använder som standard det offentliga PyPI-indexet; `PYTHON_PACKAGE_INDEX` är ett
valfritt byggargument för en organisations betrodda HTTPS-paketspegel.
Placera aldrig autentiseringsuppgifter för spegeln i byggargument.

## Distribuera och initiera

Följande kommandon använder PowerShell från repositoryts rot. Ange din egen
offentliga IPv4-adress via en privat kanal; klistra inte in kontoinformation eller token i
Git, ärenden eller loggar. `azd` lagrar miljövariabler i den ignorerade `.azure`
katalogen.

Etablering ändrar Azure-resurser och skapar de dokumenterade rolltilldelningarna.
Granska mallen och kostnadskonsekvenserna innan du kör den.

```powershell
Set-Location examples\database-app
azd env new sql-demo
azd env set SQL_CLIENT_IP (Read-Host "Your public outbound IPv4 address")
azd provision
azd deploy
$WebUrl = azd env get-value WEB_APP_URI
```

Välj en region som stöds när du uppmanas att göra det. `AZURE_PRINCIPAL_ID`, som tillhandahålls av azd,
blir SQL Entra-administratör. SQL-lösenordsautentisering är inaktiverad.
Etableringen lämnar en väntande referens till containeravbildningen; webbplatsen börjar köra
programmet först efter `azd deploy` bygger, pushar och väljer dess avbildning.

Den `postprovision` hook:

1. Bygger en lokal kopia av programavbildningen med en unik tagg.
2. Hämtar en SQL-avgränsad åtkomsttoken från din Azure CLI-session med hjälp av den
   etablerade prenumerationen.
3. Skickar den tokenen till en kortlivad container via **standardindata**, inte som kommandoradsargument,
   en miljöfil, ett avbildningslager eller distributionsutdata.
4. Skapar `dbo.products` och infogar fem rader endast om tabellen är tom.
5. Skapar en innehållen databasanvändare för appens hanterade identitet och beviljar
   **SELECT på `dbo.products` endast**. Explicit SID-baserad skapelse undviker att kräva
   katalogläsningsbehörigheter för SQL-serverns identitet. För `TYPE = E`
   hanterade identiteter kodar detta SID in identitetens **klient-ID**, inte dess
   objekt/huvud-ID. Hooken läser `WEB_IDENTITY_CLIENT_ID`; appen väljer
   samma identitet via `AZURE_CLIENT_ID`.
   Azure-rolltilldelningar, men får inte användas för detta SQL-SID.
6. Bekräftar transaktionen atomiskt eller återställer den vid fel, och tar sedan bort sin container och
   avbildning med unik tagg. Ett transaktionellt programlås serialiserar bootstrap-körningar.
   Transaktionsägandet ligger kvar hos ODBC (`autocommit=False` och
   `commit()`/`rollback()`)ingen explicit SQL `BEGIN TRANSACTION` läggs till därutöver.
   Framgång loggas först efter att commit och stängning av anslutningen har slutförts.

Appen initierar aldrig schemat eller förinläser data vid start och har inga DDL/skriv
behörigheter. Gunicorn hanterar bara förfrågningar. Bootstrap försöker igen en kort stund för SQL
beredskap. Om det misslyckas kontrollerar du din CLI-identitet, SQL Entra-administratören och
brandväggsadressen och försöker igen:

```powershell
azd hooks run postprovision
azd deploy
```

Att ta bort/ersätta programidentiteten mappar inte om en befintlig
SQL-användare i tysthet: bootstrap misslyckas så att en administratör först kan granska användaren.
Migreringen från en äldre lösenordsbaserad version av det här exemplet bör använda en
**ny azd-miljö**; konvertering av en befintlig servers autentisering och användare
är en separat administrativ migrering.

## Verifiera det driftsatta API:et

Efter driftsättning anropar du slutpunkterna nedan. API:t har inget webbläsargränssnitt eller skriv
rutter. En tom tabell är giltig; i en orörd databas bör du se fem
produkter.

`/health` kontrollerar att appen kan köra frågor mot den **faktiska products-tabellen**, inte bara
öppna en anslutning. Den upptäcker därför saknat schema och saknad SELECT-
behörighet samt anslutningsfel.

```powershell
curl.exe --fail-with-body "$WebUrl/"
curl.exe --fail-with-body "$WebUrl/health"
curl.exe --fail-with-body "$WebUrl/products"
curl.exe --fail-with-body "$WebUrl/products/1"
curl.exe -i "$WebUrl/products/999"
```

Förväntat: startsida 200; hälsokontroll 200 med `status: healthy`; fem produkter; Laptop med priset
1299.99; obefintligt ID 404. Ett databasfel returnerar hälsokontroll 503 och databasfråga 500,
med generiska felmeddelanden som inte återger anslutnings/kontouppgifter.

## Lokal validering utan Azure

Dessa kommandon bygger den faktiska körmiljön och kör enhetstester för standardbiblioteket.
Testerna simulerar SQL-anslutningar och autentiseringsuppgifter, **inte** Flask-routning eller svar
serialisering. Ingen Azure-inloggning, SQL-tjänst, hemlighet eller telemetridestination är
nödvändig.

HTTP-fixturen nedan är uttryckligen **mockad SQL**: den verifierar Gunicorn och
HTTP-kontraktet, inte autentisering mot Azure SQL eller SQL-syntax. Testfiler exkluderas
från applikationsavbildningen.

```powershell
docker build --platform linux/amd64 -t database-app:local .\src\web
$Sample = (Get-Location).Path
docker run --rm --platform linux/amd64 --mount "type=bind,source=$Sample,target=/sample,readonly" `
  database-app:local python -m unittest discover -s /sample/tests -v
```

För en snabb HTTP-kontroll mot en lokal instans, välj ett unikt containernamn och en ledig port:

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

Vänta en stund så att Gunicorn hinner starta innan du skickar förfrågningar. Kontrollera fel genom att
köra avbildningen normalt **utan SQL-inställningar**: `/` förblir 200 och `/health`
returnerar 503. Det finns avsiktligt ingen körningsväxel som aktiverar en falsk databas.

Kompilera infrastruktur utan att provisionera:

```powershell
az bicep build --file .\infra\main.bicep --stdout | Out-Null
```

## Lokal utveckling med riktig SQL

Använd en installerad Python 3.15 och Microsoft ODBC Driver 18 för nativeutveckling.
Appen använder din Azure CLI-identitet när `AZURE_CLIENT_ID` inte är inställd. Azure ställer in
den variabeln till den tilldelade hanterade identiteten i den distribuerade containern.

Logga in som den provisionerade SQL Entra-administratören, eller be en administratör
skapa en separat utvecklaranvändare med lämpliga databasbehörigheter. Se till att
brandväggsregeln för utvecklaren matchar din aktuella utgående adress.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --index-url https://pypi.org/simple -r .\src\web\requirements.txt
$env:SQL_SERVER = azd env get-value SQL_SERVER
$env:SQL_DATABASE = azd env get-value SQL_DATABASE
Remove-Item Env:AZURE_CLIENT_ID -ErrorAction SilentlyContinue
python .\src\web\app.py
```

`.env.sample` är en referens, **läses inte in automatiskt**. Appen bygger en
krypterad anslutningssträng utifrån separata värdnamnsinställningar/databasinställningar och tillhandahåller
en ny Entra-åtkomsttoken för varje anslutning. ODBC-poolning är inaktiverad så att
stängda tokenautentiserade anslutningar inte återanvänds oväntat.

## Övervakning och felsökning

Applikationen använder **Microsoft OpenTelemetry Distro**, som nu rekommenderas av
Microsoft Learn för ny Python-instrumentering och OpenCensus-migreringar.
Den initieras före Flask och väljer endast den namngivna `database_app` logger.
Inställningar för Application Insights tillhandahålls via infrastrukturen, inte via incheckade
anslutningssträngar eller utskrivna distributionsutdata.

Automatisk Flask-begärandetelemetri och namngivna programloggar aktiveras när
`APPLICATIONINSIGHTS_CONNECTION_STRING` finns. Detta gör **inte** konfigurerar
SQL-granskning, SQL-beroendespann, aviseringar eller privat nätverk. Lokala tester
lämnar telemetri inaktiverad. Initiera inte både Microsoft- och Azure Monitor-
distributioner i samma process och aktivera inte duplicerad automatisk instrumentering för App Service.

Efter förfrågningar granskar du Application Insights-loggarna och tar hänsyn till fördröjd inmatning:

```kusto
requests
| where timestamp > ago(1h)
| project timestamp, name, resultCode, success
```

• **Avbildningsdistributionen misslyckas:** Kontrollera azd-versionen, Docker, utdata från ACR-slutpunkten och spridningen av registerrolltilldelningen. Försök igen `azd deploy` när ändringarna har spridits; aktivera inte administratörslösenord för registret.
• **ODBC-fel:** Avbildningen installerar Driver 18 och `libgssapi-krb5-2`. Native-utveckling kräver samma drivrutin som stöds; det räcker inte att bara installera pyodbc.
• **Bootstrap misslyckas:** Bekräfta att CLI-identiteten och prenumerationen stämmer överens med azd, kontrollera `SQL_CLIENT_IP`, kör sedan kroken igen. Kroken undertrycker avsiktligt råa autentiseringsuppgifter och/drivrutinsundantag.
  Fel rapporterar endast SQLSTATE och numeriska SQL-felkoder, aldrig drivrutinens
  SQLSTATE `42000` med SQL-felkod `40615` anger ett avslag från SQL-brandväggen.
  En HTTPS-tjänst som returnerar den externa IP-adressen och nås via en proxy kan rapportera en annan offentlig
  IP-adress än den utgående adress som används av SQL/TDS-anslutningen. Verifiera den faktiska
  utgående adressen för SQL-klienten privat och tillåt endast den exakta IPv4-adressen;
  utöka aldrig brandväggen till att tillåta alla klientadresser vid felsökning.
• **Hälsokontroll 503:** Kontrollera schemat, den inneslutna användarens SID, SELECT-behörigheten och SQL-brandväggen. Inaktivera aldrig TLS-verifiering för att kringgå ett anslutningsfel.
  Körningsloggar innehåller endast SQLSTATE och numeriska SQL-koder. Vid inloggningsfel ska du
  verifiera att SQL-SID:n kodar den valda hanterade identitetens **client ID**.
  Bootstrap avvisar avsiktligt en befintlig användare med ett annat SID; en
  administratör måste granska och återskapa exempelanvändaren i stället för att i tysthet
  mappa om den.
• **Schemaändringar:** Uppdatera administrativa bootstrap/migreringar och kör kroken igen. `azd deploy` kan inte ensamt ändra schemat, avsiktligt.

## Övningar, kostnader och rensning

Prova med ett produkt-ID som saknas och sätt sedan priset på en produkt till noll via SQL Query
-redigeraren som administratör. `/products/1` ska returnera `0.0`, inte `null`.
Återställ det ursprungliga priset efteråt. Öva inte på produktionsdata.

B1 App Service, Basic SQL och Basic ACR medför löpande avgifter; Log Analytics
insamling och lagring kan medföra kostnader. Om du stoppar webbappen stoppas inte avgifterna för App Service-
planen. Se [priskalkylatorn](https://azure.microsoft.com/pricing/calculator/).

**Pedagogiska genvägar:** Offentlig nätverksåtkomst för SQL är aktiverad. `AllowAzureServices`
tillåter trafik med ursprung i Azure från andra kunders prenumerationer samt
den här appen, fortfarande med Entra-auktorisering som krav. `DeveloperBootstrap` tillåter din
en angiven IP-adress och finns kvar så att en ny körning av bootstrap/lokal utveckling fungerar.
Ta bort den regeln när den inte längre behövs, eller ta bort hela exemplet med azd.
Produktion kräver också API-autentisering, privat/nätverk med begränsad åtkomst, formella
migreringar, granskning av observerbarhet, säkerhetskopiering/återställningstester och uppdateringar av beroenden.

```powershell
$Group = azd env get-value AZURE_RESOURCE_GROUP
$Server = azd env get-value SQL_SERVER_NAME
az sql server firewall-rule delete -g $Group -s $Server -n DeveloperBootstrap
# A future azd provision recreates the declared firewall rule.
azd down
```

Granska borttagningsprompten och ta bara bort de resurser som är avsedda för exemplet.
Ta bort din egen lokala testavbildning med `docker image rm database-app:local`.

## Officiella referenser

Implementeringen granskades mot dessa källor den **2026-12-10**.
Molndistribution, Entra-autentisering/behörigheter och telemetriintagning är fortfarande
beroende av ett faktiskt abonnemang för att verifieras; lokala mockar bevisar inte detta.

• [Stabila Python-versioner](https://www.python.org/downloads/)
• [Microsoft OpenTelemetry: Konfiguration för Python](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python)
• [Källkod för Microsoft OpenTelemetry-distributionen](https://github.com/microsoft/opentelemetry-distro-python)
• [App Service-containrar med azd](https://learn.microsoft.com/azure/developer/azure-developer-cli/app-service-containers)
• [azd-krokar](https://learn.microsoft.com/azure/developer/azure-developer-cli/azd-extensibility)
• [ODBC Driver 18 på Linux](https://learn.microsoft.com/sql/connect/odbc/linux-mac/installing-the-microsoft-odbc-driver-for-sql-server)
• [ODBC Entra-åtkomsttoken](https://learn.microsoft.com/sql/connect/odbc/using-azure-active-directory)
• [CREATE USER med SID och TYPE](https://learn.microsoft.com/sql/t-sql/statements/create-user-transact-sql)
• [Konfiguration av Azure SQL Entra](https://learn.microsoft.com/azure/azure-sql/database/authentication-aad-configure)

[Containerexempel](../../../../examples/container-app) · [Kursens startsida](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->