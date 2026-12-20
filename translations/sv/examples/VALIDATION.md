# Exempel på valideringsprotokoll

Granskningsdatum: **10 december 2026**. Den här posten skiljer körbara lokala
applikationer från infrastrukturskelett, illustrativa lektionsfragment och
externa projekt. En lyckad byggning eller ett mockat test bevisar inte driftsättning.

## Plan- och releasebaslinje

1. Kontrollera offentliga releaseuppgifter och livscykler för/modeller för körmiljöer.
2. Uppdatera de fyra lokala applikationerna och retail-infrastrukturen vid behov.
3. Kör riktade applikationstester, containerbyggen, infrastrukturvalidering,
   kontroller av engelska länkar och den strikta workshopbyggen.
4. Utför isolerade Azure-tester när autentisering, regional kvot och nätverksåtkomst
   tillåter det; dokumentera uttryckligen eventuella hinder.
5. Granska diffen efter autentiseringsuppgifter innan pull-begäran skickas in.

Den aktuella stabila versionen av azd är
[1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
Dev-containern låser den här versionen av kärn-CLI:t; `azd:0` funktionsmärkningen är en
separat version. Foundry-paketets lägsta kärnversion, **1.37.0**, är
ett minimikrav, inte ett påstående om att det är den senaste releasen.

Version 1.40.2 bevarar citattecken, omvända snedstreck och radbrytningar vid Bicep-/Terraform-
miljösubstitution. Kör om `azd pipeline config` för befintliga pipelines
och granska den återskapade variabelhanteringen. Stöd för tilläggsleverantörer i
`azd infra generate` är **i förhandsversion**, och är inget krav för dessa exempel.

| Beroende | Kontrollerad aktuell version | Uppströmskälla |
|---|---|---|
| Python | 3.15.3 i testade applikationsavbildningar | [Python-nedladdningar](https://www.python.org/downloads/) |
| Node.js | 26 LTS | [Node.js-releaser](https://nodejs.org/en/about/previous-releases) |
| Flask | 3.1.3 | [PyPI](https://pypi.org/project/Flask/) |
| Werkzeug | 3.1.9 | [PyPI](https://pypi.org/project/Werkzeug/) |
| Gunicorn | 27.0.1 | [PyPI](https://pypi.org/project/gunicorn/) |
| pyodbc | 5.5.0 | [PyPI](https://pypi.org/project/pyodbc/) |
| OpenAI Python | 3.66.0 | [PyPI](https://pypi.org/project/openai/) |
| Azure Identity | 1.27.1 | [PyPI](https://pypi.org/project/azure-identity/) |
| Microsoft OpenTelemetry-distribution | 1.6.0 | [PyPI](https://pypi.org/project/microsoft-opentelemetry/) |
| Express | 5.3.0 | [npm](https://www.npmjs.com/package/express) |
| Axios | 1.22.0 | [npm](https://www.npmjs.com/package/axios) |
| Application Insights Node | 3.17.1 | [npm](https://www.npmjs.com/package/applicationinsights) |

Registermetadata är inget bevis på att installationen fungerar. Den första installationen av beroenden använde
ett index som saknade de senaste OpenAI-versionerna. Offentliga PyPI listade 3.66.0, men dess wheel-
metadata-/slutpunkt misslyckades med en TLS-handskakning från valideringsvärden.
Samma **officiella GitHub-release-etikett 3.66.0** installerades utan problem och klarade
`pip check`, sex regressionstester med mockar och liveinferens. Inga certifikatkontroller
inaktiverades. Standardinstallationsvägen via PyPI är fortfarande beroende av nätverkets
åtkomst till paketets CDN.

## Matris för applikationer och infrastruktur

| Exempel | Omfattning | Valideringsstatus |
|---|---|---|
| [Flask API](../../../examples/container-app/simple-flask-api) | CRUD-applikation i minnet | Python 3.15 AMD64-avbildning, riktade CRUD-regressionstester, verklig lokal och distribuerad CRUD-HTTP, beroendekonsistens, Bicep, azd-förhandsgranskning och fullständig Azure-distribution godkända |
| [Mikrotjänster](../../../examples/container-app/microservices) | Gateway och skrivskyddat produkt-API | Node 26/Python 3.15-avbildningar, riktade regressionstester, verklig HTTP/felåterställning, Bicep, Azure-förhandsgranskningar/distributioner, faktisk inläsning av serverförfrågningar och tre korrelerade åtgärder mellan tjänster godkända |
| [Databas](../../../examples/database-app) | Flask, ODBC, Azure SQL, App Service | 26 containerregressionstester, inbyggd ODBC 18, Gunicorn utan root, Bicep/schema, Azure-förhandsgranskning och distribution till West US 3 godkända. Två bootstrap-körningar, verifiering via en ny anslutning av fem beständiga produkter och korrekt SQL-identitet samt faktiska HTTP-läsningar med hanterad identitet godkända |
| [Chatt](../../../examples/azure-openai-chat) | Lokal CLI, lösenordsfritt Foundry-projekt/modell | Sex regressionstester, beroendekonsistens, Bicep, Azure-mallvalidering, azd 1.40.2-förhandsgranskning/paket/etablering, liveinferens och konversationshistorik godkända |
| [Retail](../../../examples/retail-multiagent-arm-template) | Infrastruktur och platshållare för hello-world | Standard/distribution i en region till West US 3 och båda HTTP-kontrollerna för platshållare godkända. Uppföljning: 11 regressionstester för modell-/svar/integritet och faktisk lager-/inbäddningsinferens godkända; fullständig etablering i flera regioner är fortfarande blockerad enligt beskrivningen nedan |

Chattens standardmodell `gpt-6.1-sol` (`2026-09-29`) och standardmodellen för retails lager
`gpt-5.4-mini` (`2026-03-17`) var listade i `GenerallyAvailable` katalogen för East US 2
Retail-inbäddningar använder `text-embedding-3-small` version `1`, inte den äldre
Ada-inbäddningsmodellen. Detta är en daterad observation, inte ett löfte om tillgänglighet
i varje region eller prenumeration. Kontrollera varje region separat och uteslut
föråldrade/versioner som har dragits tillbaka innan etablering.

Det nya dedikerade Foundry-kontot/projektet/modellen etablerades utan problem. Faktisk
lösenordsfri v1-inferens returnerade det begärda ordet med 31 rapporterade token;
en andra begäran använde korrekt tidigare konversationskontext. Kontot rapporterar
`disableLocalAuth: true`. Ingen API-nyckel hämtades eller sparades.

Retail-testet visar varför lyckad ARM-validering och modellkvot inte är
kapacitetsreservationer: Search i East US 2 returnerade `InsufficientResourcesAvailable`.
Den misslyckade åtgärden undersöktes. Med uttryckligt användargodkännande etablerades sedan ett separat
standardtest i en enda region, West US 3,/utan problem. Platshållarslutpunkterna för båda testerna kontrollerades, och Search-resursen i den fullständiga omkörningen
rapporterade lyckad etablering på standardnivå. De första testerna
validerade inte etablering i flera regioner, lager-
inbäddningsinferens eller en fungerande/agentapplikation. Uppföljningen nedan lägger till faktiska lager- och inbäddningsanrop
men gör inte anspråk på att agentapplikationen fungerar.
Den fullständiga standardmodellkontrollen upptäckte också verkliga konfigurationsfel: den aktuella

lagermodellen saknades i West US 2, och den valda regionala SKU:n för inbäddningar
saknades i France Central. Standardinställningarna använder nu West US 3 för lagermodellen och
för inbäddningar. Alla fyra standardmodellers
`GlobalStandard` versioner,/SKU-/och sammanlagda kvotkontroller godkänns i de tre konfigurerade regionerna. Global bearbetning innebär
inte att data lagras i kontots region.
Uppdateringen av telemetri ändrar beteendet och är inte bara en uppgradering av beroenden: SDK:er måste startas

innan webbframeworks importeras. Node:s transitiva OpenTelemetry-beroendegraf
behövde också de dokumenterade, kompatibla API-
exportörsöverskrivningarna; att blanda/leverantörsgenerationer på måfå gav spårning utan funktion. Verkliga SDK-spansregressioner täcker nu
detta, och ombyggda Azure-avbildningar skickade server-spans från båda tjänsterna med gemensamma
åtgärds-ID:n. Det enkla Flask-exemplet skriver fortfarande endast till stdout; en Insights-resurs
instrumenterar inte automatiskt den applikationen.
SQL-molntestet upptäckte två fel som mockade läsningar inte avslöjade. Databasanvändaren

måste mappas till den hanterade identitetens
klient-ID **och ODBC-**, anslutningen måste använda en enda transaktion med en uttrycklig commit. En nästlad
transaktion loggade tidigare en lyckad körning utan att beständiggöra schemat,
`BEGIN TRANSACTION` startposter eller användaren. Tillståndsbaserade regressionstester täcker nu commit och rollback.
Den ombyggda avbildningen genomförde bootstrap två gånger; en ny administratörsanslutning
verifierade sedan exakt fem beständiga rader och SQL-användaren med klient-ID. Den
distribuerade appens hanterade identitet returnerade förväntat hälsosvar, fem
produkter med exakta JSON-fält och priser, matchande produktinformation och korrekt
404 för saknad produkt. SQL-autentisering endast via Entra är aktiverad och
administratörsautentisering för registret är inaktiverad.
Den första SQL-regionen returnerade

; en uttryckligen godkänd `ProvisioningDisabled`omkörning i West US 3 lyckades. HTTPS-proxyadressen på valideringsvärden skilde sig också från
SQL-anslutningsadressen. Endast den exakta klientadress som SQL observerade
tilläts för bootstrap; ingen token, adress eller rått anslutningsfel
publicerades.
De dedikerade Foundry-resurserna behålls på användarens begäran och kan

fortsätta att medföra kostnader. Rensning av de sex andra testresursgrupperna
godkändes och skickades in. Alla sex ursprungliga tillfälliga grupper har nu bekräftats
borta, inklusive den tidigare väntande mikrotjänstgruppen. Uppföljningens
retail-resurser behölls först för granskning; den separat godkända
rensningen av dem är nu slutförd och gruppens frånvaro har verifierats. Den oanvända
reservgruppen har också bekräftats borta. De dedikerade Foundry-resurserna för chatt
behålls fortfarande. Inga orelaterade resursgrupper berördes.
Uppföljande testtäckning och säkra distributionsplaner

## Uppföljningen använder genererad testtext och ren offentlig källkod, inte privata

applikationsdata. Offentliga belägg omfattar paketversioner, offentliga commit-ID:n,
kontroller och resultat; de innehåller inte autentiseringsuppgifter, privata slutpunkter, konto- och
resursidentifierare, råa miljödumpar, modelltext eller vektorvärden.
Byggen och lokala tester är separata från molndistribution. De fem externa

distributionsplanerna nedan har
inte körts eller godkänts för etablering **och var och en**; kräver nya kontroller av tjänstetillgänglighet, kvoter, behörigheter och integritet.
Faktiska anrop för retail-lager och inbäddningar

### Ett isolerat försök med flera regioner skapade en lagerdistribution i West US 3

och en inbäddningsdistribution i France Central. Lagermodellen
besvarade korrekt en påhittad fråga om en produkt-
SKU med ett fullständigt svar och positiv/tokenanvändning. Inbäddningsmodellen returnerade två unikt indexerade, ändliga och skilda från noll
vektorer med
1 536 dimensioner **och positiv användning. Båda anropen använde kortlivade**, Entra-token i processminnet; ingen API-nyckel hämtades.
Standardstommen för East US 2 stötte fortfarande på kapacitetsfel i Search efter

lyckad ARM-validering och en förhandsgranskning som endast skapade resurser. En uttryckligen godkänd
reservlösning i West US 3 blockerades sedan av en etableringsbegränsning på tjänstesidan;
ingen reservgrupp skapades. Ytterligare etableringsförsök avbröts. Azure
support måste lösa begränsningen; byte av identiteter, regioner eller API:er är
ingen lösning.
På användarens begäran avbröts båda ursprungliga ARM-orkestreringarna och

bekräftades
. Slutförda uppföljningsresurser behölls först `Canceled`för granskning. Användaren godkände senare borttagning av endast den återstående
retail-valideringsgruppen och beslutade uttryckligen att behålla den dedikerade chatgruppen i Foundry.
Borttagningen av retail-gruppen slutfördes, och en efterföljande uttrycklig kontroll bekräftar
att gruppen är borta. Den behållna Foundry-gruppen finns kvar; alla sex ursprungliga
tillfälliga grupper och den oanvända reservgruppen kontrollerades också och är borta.
Den slutliga kontrollen var skrivskyddad: ingen borttagning skickades in igen, inga mjukborttagna objekt
rensades och ingen ytterligare etablering gjordes. Behållna Foundry-
resurser kan fortfarande medföra kostnader; faktureringsuppgifter för borttagna resurser kan släpa efter.
Skapande av ett nytt primärt

graderkonto och en fullständig stomme för flera regioner är fortfarande/inte certifierade
**Den behållna Foundry-distributionen för chatt berördes inte.**. Den återanvändbara

syntetiska rök-testaren [kräver alla fyra distributioner och misslyckas om någon saknas. Kontroller av svar,](../../../examples/retail-multiagent-arm-template/verify_inference.py)
inbäddningsform, HTTPS-destination, avvisning av omdirigeringar och redigering av fel
ingår i retail-testsviten. En lyckad HTTP-begäran utan förväntad
fullständig text, positiv användning eller obligatorisk vektorform är inte godkänd.
Fullständigt bygge av dev-container-avbildningen

### Den fullständiga features-avbildningen byggs utan problem med

Python 3.15 Bookworm **Försöket med**. Trixie avslöjade två installationsfel: Docker-funktionen krävde valet
Docker CE
, och distributionens Azure CLI-paket hade (`moby: false`)trasiga
importer. Bookworm installerar Microsofts Azure CLI- `monitor` paket med sin egen Python-miljö; CLI:t och applikationen behöver inte `rdbms` använda samma tolkversion. Den valfria installationen av Node-paket justerades också
för att undvika en onödigt felande väg via npm-registret.
Den färdiga avbildningen
rapporterar applikations-Python

Azure CLI
`sha256:903a6ae5a5f692894b1ff01ba1e3997f7fb2632aea9f5402eee15a22ef290a8b`.
och CLI:ts **3.15.2**, paketerade Python **2.94.1**, Python-korrigeringsversionen i dev-container-avbildningen skiljer sig från
de separat testade applikationsavbildningarna med 3.15.3; en tagg med samma **3.14.10**. mindre versionsnummer innebär inte en identisk korrigeringsversion.
Standardkommandot efter skapandet
misslyckas fortfarande på grund av TLS-handskakningen mot den offentliga PyPI-filvärden i detta valideringsnätverk.

Med en uttryckligen vald, **certifikatverifierad offentlig spegel klarar kommandot efter skapandet och den strikta workshopkompileringen
testet. I den körningen klarar**. , MySQL-hjälpen och faktisk Bicep-kompilering
också testerna. Spegeln är valfri och ingår inte i standardkonfigurationen; se
guiden för `az monitor --help`dev-containern
. Ingen certifikatverifiering inaktiverades.
Byggen använde en exporterad offentlig checkout utan Git- [molntillstånd, användarprofiler,](../docs/chapter-01-foundation/dev-containers.md).
SSH-agenter, registerautentisering, privata miljöfiler eller en monterad

Docker-socket från värden. Ingen privilegierad container kördes. Installation av Docker-funktioner/och klientverktyg ingår i kontrollerna; privilegierat Docker-in-Docker-daemonbeteende och
interaktiv start av VS Code
Codespaces är
inte
certifierade genom dessa kontroller./Externa källversionslåsningar och valideringens omfattning **Den externa uppföljningen använder exakt dessa offentliga commit-versioner, inte en rörlig gren.** Ytterligare valideringsanteckningar

### Omfattning för externa källversioner och validering

Den externa uppföljningen använder exakt dessa offentliga commits, inte en rörlig gren.
Nämnaren är **20 driftsättningsbara applikationsenheter**: deklarerade separat
tjänster räknas separat, medan en kombinerad API-/och frontendavbildning räknas en gång.
Källkodskompilering, skapande av containeravbildningar, lokal HTTP-rökningstestning och Azure-
distribution är olika evidensnivåer; ingen ersätter nästa.

| Externt repo | Arkiverat | Enheter | Publik, låst commit |
|---|---|---:|---|
| todo-nodejs-mongo | Ja | 2 | [16695b06631a](https://github.com/Azure-Samples/todo-nodejs-mongo/tree/16695b06631a166eb5dc90ea2f0d52b917578013) |
| todo-csharp-sql | Ja | 2 | [e75277cfae02](https://github.com/Azure-Samples/todo-csharp-sql/tree/e75277cfae02bcae40b6d92d7c3e409163aeef4e) |
| todo-csharp-sql-swa-func | Ja | 2 | [1819829b1ca8](https://github.com/Azure-Samples/todo-csharp-sql-swa-func/tree/1819829b1ca8ee89c3e531d51b2f25d130fbd592) |
| todo-python-mongo-swa-func | Ja | 2 | [693242134bb8](https://github.com/Azure-Samples/todo-python-mongo-swa-func/tree/693242134bb817a92fceacfd9866400f62843142) |
| container-apps-store-api-microservice | Nej | 3 | [ac6a0a4f8ba9](https://github.com/Azure-Samples/container-apps-store-api-microservice/tree/ac6a0a4f8ba9da0a089babf116ecbf41554c1ae7) |
| get-started-with-ai-chat | Nej | 1 | [c7db5d671c90](https://github.com/Azure-Samples/get-started-with-ai-chat/tree/c7db5d671c90e6a8ba8b6441697a48dc15023e99) |
| get-started-with-ai-agents | Nej | 1 | [abf8f3dabb2c](https://github.com/Azure-Samples/get-started-with-ai-agents/tree/abf8f3dabb2c30c004e9851dde0dc10f98aee6b3) |
| azure-search-openai-demo | Nej | 1 | [6ea003962ea1](https://github.com/Azure-Samples/azure-search-openai-demo/tree/6ea003962ea1bd3569eaf0c7d78bc5a111da9219) |
| contoso-chat | Ja | 1 | [028921fe3209](https://github.com/Azure-Samples/contoso-chat/tree/028921fe3209db3216075d34ced6c109de132533) |
| java-on-aca | Nej | 5 | [1d28e490dab3](https://github.com/Azure-Samples/java-on-aca/tree/1d28e490dab382de297c1e676a5142ca5bafb159) |

Arkiverade källor förblir historiska referenser oavsett om ett bygge
lyckas. De fem planerna nedan gäller endast underhållna referenser och ger inte
tillstånd till molnkörning eller ändringar av deras uppströmskod.

**Elva av 20 enhetskontroller slutfördes:** fyra containeravbildningar, två C# API:er
releasekompileringar och fem Java-modulbyggen/tester (sju tester godkändes).
Endast Go-avbildningen använde standardsökvägen för paket; de tre andra fungerande
avbildningarna använde en uttrycklig publik Python-spegel. Båda C# API:erna krävde den
alternativa officiella NuGet v2-slutpunkten. Dessa är inte elva godkända tester av
applikationer från början till slut eller Azure-distributioner. Search-resultatet omfattar dess backend-avbildning, inte
frontendpaketering eller distributionshookar.

De övriga **nio enheterna slutfördes inte**. Standardhämtningar från Python misslyckades på grund av
TLS för offentliga filer; npm gav fortfarande interna installationsfel eller misslyckades med TLS
när certifikatverifiering var aktiverad och TLS 1.2 valt. En npm-avslutningskod på
noll godtogs inte som ett lyckat resultat när nödvändiga byggverktyg saknades.
Det arkiverade Python todo-API:t har också ett separat fel i testberoendet:
dess deklarerade requirements saknar `httpx`, så testsamlingen misslyckades innan några
tester eller databasåtgärder utfördes.

### Extern evidens för byggen på enhetsnivå

Källsökvägarna nedan är relativa till de låsta offentliga repona. Språk-
kommandon kördes i tillfälliga Linux-containrar, i angivna kataloger;
Java-kommandon kördes från repots rot. Raderna för avbildningar avser
`docker build -f Dockerfile .` från den angivna offentliga kontexten, med en Docker-klientkonfiguration utan autentisering och
utan att montera dess socket i en container. Ingen uppströms applikationskod ändrades. Python-Dockerfile-kopior använde
endast en justering av pakettransporten.
De externa källornas deklarerade SDK-
bas-/och körningsversioner testades, de/moderniserades inte eller certifierades
mot kursens aktuella lokala releasebaslinje.

| Enhet | Källsökväg | Kommando och resultat |
|---|---|---|
| Node todo-webb | `src/web` | `npm ci --include=dev`: avslutningskod 0 med internt npm-fel i exit-handlern; `npm run build`: avslutningskod 127, saknas `tsc` |
| Node todo-API | `src/api` | Samma installationsresultat; `npm run build`: avslutningskod 127, prebuild saknas `eslint` |
| C# SQL-API | `src/api` | `dotnet restore Todo.Api.csproj --configfile /workspace/NuGet.Config` och `dotnet build Todo.Api.csproj -c Release --no-restore`: båda avslutningskod 0, två nullable-varningar |
| C# SQL-webb | `src/web` | `npm ci --include=dev`: avslutningskod 0 med internt fel; `npm run build`: avslutningskod 127, saknas `tsc` |
| C# Function-API | `src/api` | Samma återställning med uttrycklig konfiguration: avslutningskod 0; `dotnet build Todo.Api.csproj -c Release -p:RestoreSources=https://www.nuget.org/api/v2/`: avslutningskod 0, inklusive återställning av genererade WorkerExtensions |
| C# Function-webb | `src/web` | `npm ci --include=dev`: avslutningskod 0 med internt fel; `npm run build`: avslutningskod 127, saknas `tsc` |
| Python todo-API | `src/api` | Standardbygge av Docker: TLS-fel från PyPI. Spegelbaserad `pip install -r requirements.txt -r requirements-test.txt`: avslutningskod 0; `pytest -s -q tests`: avslutningskod 4 vid import, saknas `httpx`. Inget lyckat spegelbaserat avbildningsbygge |
| Python todo-webb | `src/web` | `npm ci --include=dev`: avslutningskod 0 med internt fel; `npm run build`: avslutningskod 127, saknas `tsc` |
| Store Node | `node-service` | Dockerfile-bygge: avslutningskod 1 vid `npm install`; ingen avbildning |
| Store Python | `python-service` | Spegelbaserat Dockerfile-kopieringsbygge: avslutningskod 0 |
| Store Go | `go-service` | Standardbygge av Dockerfile: avslutningskod 0; lokalt `GET /inventory?id=smoke` nätverksisolerat test gav det förväntade standardsvaret |
| Kombinerad AI Chat-avbildning | `src` | Spegelbasierad Dockerfile-kopia: avslutningskod 1 vid NodeSource/APT-konfiguration efter Python-beroendena. Separat pnpm-bootstrap misslyckades med strikt TLS; frontendbygget påbörjades inte |
| Kombinerad AI Agents-avbildning | `src` | Samma fel i avbildningsbyggsteget och pnpm-bootstrap; frontendbygget påbörjades inte |
| Search-backendavbildning | `app/backend` | Spegelbaserat Dockerfile-kopieringsbygge: avslutningskod 0; frontend, tester, hookar och molnrökningstest kördes inte |
| Contoso Chat API-avbildning | `src/api` | Spegelbaserat Dockerfile-kopieringsbygge: avslutningskod 0; ingen inferens/utvärdering |
| Java API-gateway | `src/spring-petclinic-api-gateway` | `mvn -B -f src/pom.xml -pl spring-petclinic-api-gateway -am test`: avslutningskod 0, fyra tester |
| Java-kunder | `src/spring-petclinic-customers-service` | Samma Maven-kommando med `-pl spring-petclinic-customers-service`: avslutningskod 0, ett test |
| Java-veterinärer | `src/spring-petclinic-vets-service` | Samma Maven-kommando med `-pl spring-petclinic-vets-service`: avslutningskod 0, ett test |
| Java-besök | `src/spring-petclinic-visits-service` | Samma Maven-kommando med `-pl spring-petclinic-visits-service`: avslutningskod 0, ett test |
| Java-chat-agent | `src/spring-petclinic-chat-agent` | Samma Maven-kommando med `-pl spring-petclinic-chat-agent`: avslutningskod 0; inga tester rapporterades och ingen modell anropades |

De fem todo-frontendapplikationerna/och API:er vars npm-kompilering misslyckades använde
`npm ci --include=dev` med `NODE_OPTIONS=--tls-max-v1.2` strikt SSL fortfarande
aktiverat. Det gemensamma `npm install -g pnpm@10.6.0` försöket för de två AI-
snabbstarterna avslutades med kod 1 efter en TLS-handskakningsvarning. Syntaxkontroller och slutförda
beroendeinstallationer räknas inte som lyckade applikationsbyggen.

Den alternativa Python-källan var
`https://pypi.tuna.tsinghua.edu.cn/simple`, uttryckligen vald med
`--index-url` i rena byggarbetsytor, aldrig som en permanent värdinställning.
Certifikatverifieringen förblev aktiverad. En offentlig spegel är ett separat
beslut om förtroende för paketkällan, inte ett sätt att skicka privata beroenden eller
applikationsdata; använd en organisationsgodkänd källa för ditt eget arbete.

Båda C# byggena använde .NET 8 SDK-containrar och en tillfällig `/workspace/NuGet.Config`
vars paketkällista endast innehöll `https://www.nuget.org/api/v2/`.
Function-bygget angav också den källan uttryckligen för återställningen av de genererade
WorkerExtensions. Dessa tillfälliga inställningar checkades inte in uppströms.
Lyckad kompilering av arkiverade källor innebär inte att körningsstödet godkänns.

Inga externa AZD-hookar, molndistributioner, modellanrop, ändringar i delade databaser
eller privilegierade körningstester utfördes. Java-kompilering och/tester intygar inte dess
containeravbildningar eller tjänster. Go HTTP-rökningstestet är det enda externa röktestet av en tjänst
i körning här; de övriga lyckade kontrollerna är endast byggen och/tester.

### Extern distributionsplan: Container Apps Store API

Använd en ny, dedikerad resursgrupp i en separat godkänd region. Baslinjen kräver
ett privat register, en Container Apps-miljö, tre tjänster, Log Analytics,
Application Insights, en Cosmos DB-databas/container och Dapr-tillstånd.
Cosmos-containern har en maximal autoskalning på 4 000 RU/s. Inaktivera valfri API
Management för det första testet i stället för att acceptera dess Bicep-standardvärde.

Innan etableringen, lös parametrarna för registret användarnamn/lösenord
och den tillståndskomponent som använder Cosmos-nyckeln. Föredra registerhämtning med begränsad hanterad identitet
och Dapr-tillståndsåtkomst som stöds via Entra. Skriv inte autentiseringsuppgifter till en
parameterfil och ändra inte den externa mallen i tysthet för att sedan kalla den validerad.
Planen kräver en separat granskad lösenordsfri konfiguration före godkännande.
Bygg sedan/och skicka de tre avbildningarna, validera den granskade mallen och förhandsgranskningen,
distribuera och testa `/`, `/inventory?id=smoke`, samt uttryckligen godkända syntetiska
orderläggningar/och läsningar. Behåll alla resurser tills användargranskningen är klar; ta endast bort den exakta
dedikerade resursgruppen efter separat godkännande av rensningen.

### Extern distributionsplan: AI Chat-snabbstart

Använd en ny resursgrupp och ett nytt AI-projekt, inte det kvarhållna kursprojektet. Uppströms-
baslinjen omfattar ett AI-konto,/projekt och chattdistribution, Storage, register,
övervakning, Container Apps-miljö,/app, arbetsbelastningsidentitet och rolletilldelningar.
Search är valfritt och inaktiverat som standard. Kontrollera den uppströms modellens/version/kapacitet
mot den aktuella regionala katalogen i stället för att anta att standardinställningarna fortfarande är
lämpliga.

Granska `preup` miljövalideringen och `postdeploy` skripten innan de körs
`azd up`. Bekräfta region, modellkvot, behörigheter för rolletilldelning och
nyckellös åtkomst för arbetsbelastningen; låt registrering av GenAI-innehåll vara inaktiverad. Efter mall-
validering,/förhandsgranskning och uttryckligt godkännande av distributionen, testa gränssnittets rot och en
syntetisk `/chat` begäran med färdigt svar. Behåll de nya resurserna tills
granskningen är klar; rensning kräver godkännande av exakt resursgrupp, inklusive beteendet för mjuk borttagning.

### Extern distributionsplan: AI Agents-snabbstart

Använd en annan ny resursgrupp och ett nytt/projekt i en region som tillåts av den låsta Bicep-
(`eastus`, `eastus2`, `swedencentral`, `westus`, eller `westus3`), med förbehåll för aktuell
agent- och/modelltillgänglighet. Baslinjen innehåller ett AI-konto,/projekt, modell,
Storage, register, övervakning, en Container Apps-miljö,/app, arbetsbelastnings-
identitet och rolletilldelningar. Valfri Search och inbäddningar är inaktiverade som standard.
Modellinställningarna skiljer sig mellan parameterfilen och Bicep-reserven; red ut dem uttryckligen.

Granska alla AZD-hookar, inaktivera spårning av meddelandeinnehåll, validera den valda
modellen,/versionen,/SKU:n,/kapaciteten och förbered en förhandsgranskning som endast skapar resurser före godkännande.
Etablera sedan/och distribuera med det granskade `azd up` flödet, testa `/`, och prova
exempelapplikationens `/agent` slutpunkt med syntetiska indata. Agentutvärdering eller
red-team-arbetsflöden är separata, debiterbara åtgärder, inte automatiska rökkontroller.
Behåll resurserna och eventuella syntetiska testtillstånd tills granskningen är klar; rensning
kräver separat auktorisering för den exakta resursgruppen.

### Extern distributionsplan: Search + OpenAI-demo

Välj först värdmiljö: den låsta Bicep-konfigurationen använder App Service som standard med en
B1-plan, trots att README-filen nämner Container Apps. Den inledande planen består av en
ny B1-plan,/Web App, Basic Search, OpenAI-chatt- och/inbäddningsdistributioner, Storage och
övervakning. Låt Speech, Cosmos-historik, utvärdering och molninläsning vara inaktiverade.
Välj uttryckligen aktuella modellnamn, versioner, distributionsnamn, SKU:er och
kapaciteter; miljösubstitutionerna är inte validerade standardvärden för distributionen.

Granska AZD-hookar och indexeringsbeteende, använd endast genererade dokument och bekräfta
Entra-roller för appens Search-/OpenAI- och/Storage-åtkomst. Efter regionala kontroller,
validering,/förhandsgranskning och godkännande av distributionen, kör den granskade `azd up`, verifiera
`/`, och kontrollera ett syntetiskt `/chat` svar med förväntade källhänvisningar. Lägg aldrig
privata dokument i katalogen för exempeldata. Search kan medföra kostnader även
efter en avbruten distribution. Behåll den dedikerade resursgruppen för granskning och
begär senare godkännande för rensning med exakt omfattning.

### Extern distributionsplan: Java på Container Apps

Använd en ny, dedikerad resursgrupp i en region som tillåts uppströms. Baslinjen innehåller ett
register, identiteter, VNet-/undernät, Container Apps-miljö, tre hanterade Java-
komponenter, fem apptjänster, MySQL Flexible Server-/databas, övervakning och
OpenAI. Databasens standardinställningar är Burstable B1ms, 20 GB, säkerhetskopiering i sju dagar och ingen HA.
Granska den äldre standardinställningen för inbäddningar och de daterade avbildningarna mot aktuell livscykel-
och avbildningssupport innan du väljer distributionskonfiguration.

Lös först en andra avvikelse: parametrarna väljer daterade färdigbyggda MCR-
avbildningar, medan `azure.yaml` beskriver källbyggen och dess anpassade `up` arbetsflöde
endast etablerar resurser. Välj uttryckligen färdigbyggda respektive källbyggda avbildningar; ingen av
vägarna är certifierad genom ett Maven-bygge. Lös också uppstartsflödet för administratörslösenordet
och den breda brandväggsregeln för Azure-tjänster till databasen före godkännande.
Föredra lösenordsfri databas/bootstrapåtkomst där det stöds; ingen lösenordsfil
eller kommandorad med hemligheter är godkänd enligt den här planen. Efter dessa
beslut granskar du hooks, validerar/förhandsgranskningen, distribuerar den valda avbildningsvägen och
testar gatewayen samt Petclinic-rutter med endast läsbehörighet. Ett syntetiskt anrop till chat-agenten är
en separat modellkontroll. Spara allt för granskning; senare rensning måste vara
begränsad till den specifikt auktoriserade gruppen, inte återanvända externa resurser.

## Dokumentation och täckningsgränser

Den befintliga enhetstestsviten för länkkontrollen godkänns, och den strikta MkDocs-workshopbygget
godkänns efter återställning `requirements-dev.txt` i en isolerad miljö.
Den slutliga offlinekontrollen av engelskan rapporterar **67 filer, 725 lokala länkar, noll fel**;
dess 272 externa URL:er är inventerade, inte hämtade.

Engelskspråkiga kapitel innehåller partiella Bicep-/YAML-/och Python-integrationsfragment, manuella
kommandon och externt underhållna mallar. De är **inte alla
fristående körbara applikationer**. Kör inte varje kodblock som är inramat av kodstängsel som ett skript
och beskriv inte externa projekt som verifierade genom de här lokala testerna. Befintliga daterade
novembergranskningar är historiska belägg, inte tester som nyligen körts i december.

Den inledande granskningens inventering av kodstängsel i rotens README, engelskspråkiga kapitel,
resurser och workshop visade **42 Python-block**, som alla kan parsas av Python 3.13:s
`ast.parse`. Detta kontrollerar
endast syntax, inte importer, tjänstekompatibilitet, saknad omgivande applikationskod, autentiseringsuppgifter eller körningsbeteende. Samma inventering omfattar 105 Bicep-
fragment, 59 YAML-block och 474 vanliga Bash-block; de kördes inte i bulk.
Bash-installations-
Bash-installations-/butiksskripten och PowerShell-installationsskriptet klarar syntaxkontroller.
Den inledande granskningen byggde inte dev-container-avbildningens/funktioner från början till slut;
uppföljningsresultaten skiljer mellan en avbildningsbyggnad och fungerande verktyg samt körning
efter skapandet.

Genererade `translations/` och `translated_images/` redigeras inte.
Inga aktiva autentiseringsuppgifter, miljödumpar, kontoidentifierare eller anslutningssträngar
hör hemma i den här valideringsposten.

Alla tio externa arkiv som länkas från exempelindexet kan nås. Fem är
arkiverade: de fyra `todo-*` länkarna och `contoso-chat`. De är nu uttryckligen
historiska referenser; rotens snabbstart använder det underhållna lokala Flask-API:t.
Byggbeläggen ovan fastställer inte att de fem underhållna
externa applikationerna distribueras eller körs från början till slut.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->