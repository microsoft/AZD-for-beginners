# Eksempel på valideringsrapport

Gennemgangsdato: **10. december 2026**. Denne rapport skelner mellem eksekverbare lokale
applikationer og infrastrukturskeletter, illustrative undervisningsfragmenter og
eksterne projekter. En vellykket build eller mock-test beviser ikke, at noget er udrullet.

## Plan og udgivelsesbaseline

1. Kontrollér offentlige udgivelsesmetadata og understøttede runtime-/livscyklusser.
2. Opdatér de fire lokale applikationer og retail-infrastrukturen efter behov.
3. Kør målrettede applikationstests, container-builds, infrastrukturvalidering,
   kontrol af engelske links og den strenge workshop-build.
4. Udfør isolerede Azure-tests, hvor godkendelse, regional kvote og netværks-
   adgang tillader det; dokumentér blokeringer eksplicit.
5. Gennemgå diffen for legitimationsoplysninger, før pull requesten indsendes.

Den aktuelle stabile azd-udgivelse er
[1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
Dev-containeren fastlåser denne version af kerne-CLI'en; `azd:0` funktionsmærket er en
separat version. Foundry-pakkens minimumsversion af kernen, **1.37.0**, er
et minimum, ikke en påstand om, at det er den nyeste udgivelse.

Udgivelse 1.40.2 bevarer anførselstegn, omvendte skråstreger og linjeskift under Bicep-/Terraform-
miljøsubstitution. Kør `azd pipeline config` igen for eksisterende pipelines
og gennemgå den genskabte håndtering af variabler. Understøttelse af udvidelsesudbydere i
`azd infra generate` er **en forhåndsvisning**, og ikke et krav til disse eksempler.

| Afhængighed | Kontrolleret aktuel udgivelse | Oprindelig kilde |
|---|---|---|
| Python | 3.15.3 i de testede applikationsaftryk | [Python-downloads](https://www.python.org/downloads/) |
| Node.js | 26 LTS | [Node.js-udgivelser](https://nodejs.org/en/about/previous-releases) |
| Flask | 3.1.3 | [PyPI](https://pypi.org/project/Flask/) |
| Werkzeug | 3.1.9 | [PyPI](https://pypi.org/project/Werkzeug/) |
| Gunicorn | 27.0.1 | [PyPI](https://pypi.org/project/gunicorn/) |
| pyodbc | 5.5.0 | [PyPI](https://pypi.org/project/pyodbc/) |
| OpenAI Python | 3.66.0 | [PyPI](https://pypi.org/project/openai/) |
| Azure Identity | 1.27.1 | [PyPI](https://pypi.org/project/azure-identity/) |
| Microsoft OpenTelemetry-distro | 1.6.0 | [PyPI](https://pypi.org/project/microsoft-opentelemetry/) |
| Express | 5.3.0 | [npm](https://www.npmjs.com/package/express) |
| Axios | 1.22.0 | [npm](https://www.npmjs.com/package/axios) |
| Application Insights Node | 3.17.1 | [npm](https://www.npmjs.com/package/applicationinsights) |

Registermetadata er ikke bevis på installation. Den første installation af afhængigheder brugte
et indeks, der manglede nyere OpenAI-versioner. Offentlige PyPI viste 3.66.0, men wheel-filens
metadata-/downloadendepunkt mislykkedes med et TLS-håndtryk fra valideringsværten.
Det samme **officielle GitHub-udgivelsesmærke 3.66.0** blev installeret korrekt og bestod
`pip check`, seks mockede regressionstests og live-inferens. Ingen certifikatkontroller
blev deaktiveret. Standardinstallationsstien fra PyPI afhænger fortsat af, at
dit netværk har adgang til pakkens CDN.

## Matrix for applikationer og infrastruktur

| Eksempel | Omfang | Valideringsstatus |
|---|---|---|
| [Flask API](../../../examples/container-app/simple-flask-api) | CRUD-applikation i hukommelsen | Python 3.15 AMD64-aftryk, målrettede CRUD-regressionstests, reel lokal og udrullet CRUD HTTP, konsistens mellem afhængigheder, Bicep, azd preview og fuld Azure-udrulning bestået |
| [Microservices](../../../examples/container-app/microservices) | Gateway og skrivebeskyttet produkt-API | Node 26/Python 3.15-aftryk, målrettede regressionstests, reel HTTP/fejlgendannelse, Bicep, Azure-forhåndsvisninger/udrulninger, faktisk registrering af serveranmodninger og tre korrelerede handlinger på tværs af tjenester bestået |
| [Database](../../../examples/database-app) | Flask, ODBC, Azure SQL, App Service | 26 containerregressionstests, native ODBC 18, Gunicorn uden root, Bicep/skema, Azure-forhåndsvisning og udrulning til West US 3 bestået. To bootstrapkørsler, verifikation via ny forbindelse af fem vedvarende produkter og den korrekte SQL-identitet samt faktiske HTTP-læsninger med administreret identitet bestået |
| [Chat](../../../examples/azure-openai-chat) | Lokal CLI, adgangskodeløst Foundry-projekt/model | Seks regressionstests, konsistens mellem afhængigheder, Bicep, validering af Azure-skabelon, azd 1.40.2 preview/pakke/provisionering, live-inferens og samtalehistorik bestået |
| [Retail](../../../examples/retail-multiagent-arm-template) | Infrastruktur- og hello-world-pladsholdere | Standard/udrulning i én region, West US 3, og begge HTTP-kontroller af pladsholderne bestået. Opfølgning: 11 regressionstests af model-/svarenes/beskyttelse af personlige oplysninger og faktisk inferens af lagerbeholdningens/indlejringer bestået; fuldstændig provisionering i flere regioner er fortsat blokeret som beskrevet nedenfor |

Chatstandardmodellen `gpt-6.1-sol` (`2026-09-29`) og standardmodellen for retail-lagerbeholdning
`gpt-5.4-mini` (`2026-03-17`) var angivet som `GenerallyAvailable` i kataloget for East US 2. Retailindlejringer bruger
version `text-embedding-3-small` og ikke den forældede `1`Ada-indlejringsmodel. Dette er en dateret observation, ikke et løfte om tilgængelighed
i alle regioner eller abonnementer. Kontrollér hver region for sig, og udelad
forældede
udgåede versioner før provisionering./Den nye dedikerede Foundry-konto

projekt/model blev provisioneret korrekt. Faktisk/adgangskodeløs v1-inferens returnerede det ønskede ord med 31 rapporterede tokens;
en anden anmodning brugte korrekt konteksten fra den foregående samtale. Kontoen rapporterer
. Ingen API-nøgle blev hentet eller gemt.
`disableLocalAuth: true`Retail-testen viser, hvorfor vellykket ARM-validering og modelkvote ikke er

kapacitetsreservationer: Search i East US 2 returnerede
Den mislykkede handling blev undersøgt. Med udtrykkelig brugergodkendelse blev en separat `InsufficientResourcesAvailable`.
standardtest i én region, West US 3,
derefter provisioneret korrekt. Endepunkterne for pladsholderne i begge test/blev kontrolleret, og Search-ressourcen i den fuldførte gentagelse
rapporterede vellykket provisionering på standardniveau. De indledende test
validerede ikke provisionering i flere regioner, lagerbeholdnings-
indlejringsinferens eller en fungerende/agentapplikation. Opfølgningen nedenfor tilføjer faktiske kald til lagerbeholdning og indlejringer
men hævder ikke, at der findes en fungerende agentapplikation.
Den fulde standardmodelkontrol afslørede også reelle konfigurationsfejl: Den aktuelle

lagerbeholdningsmodel manglede i West US 2, og den valgte regionale SKU til indlejringer
manglede i France Central. Standardindstillingerne bruger nu West US 3 til lagerbeholdning og
til indlejringer. Alle fire standardmodellers
`GlobalStandard` version-,/SKU- og samlede/kvotekontroller består på tværs af de tre konfigurerede regioner. Global behandling indebærer ikke
datalagring i kontoens region.
Telemetriopdateringen ændrer adfærd og er ikke blot en opgradering af afhængigheder: SDK'er skal startes

før webframeworks importeres. Node's transitive OpenTelemetry-afhængighedsgraf
krævede også de dokumenterede, kompatible API-
eksportøroverstyringer; blind sammenblanding af/udbydergenerationer gav ingen tracing. Faktiske SDK-span-regressionstests dækker nu
dette, og genopbyggede Azure-aftryk udsendte serverspans fra begge tjenester med fælles
operations-id'er. Det enkle Flask-eksempel skriver stadig kun til stdout; en Insights-ressource
instrumenterer ikke automatisk den applikation.
SQL-cloudtesten afslørede to fejl, som mockede læsninger ikke viste. Databasebrugeren

skal knyttes til den administrerede identitets
klient-id **og ODBC-**, forbindelsen skal eje én enkelt transaktion med en eksplicit commit. En indlejret
handling havde tidligere logget succes uden at gemme skemaet,
`BEGIN TRANSACTION` startrækkerne eller brugeren. Tilstandsfulde regressionstests dækker nu commit og rollback.
Det genopbyggede aftryk fuldførte bootstrap to gange; en ny administratorforbindelse
bekræftede derefter præcis fem gemte rækker og SQL-brugeren med klient-id. Den
udrullede apps administrerede identitet returnerede det forventede sundhedssvar, fem
produkter med præcise JSON-felter og priser, de tilsvarende produktoplysninger og et
korrekt 404-svar for et manglende produkt. SQL-godkendelse udelukkende via Entra er aktiveret, og
godkendelse med registeradministrator er deaktiveret.
Den første SQL-region returnerede

; en gentagelse i West US 3, som var udtrykkeligt godkendt, `ProvisioningDisabled`lykkedes. Adressen på valideringsværtens HTTPS-proxy var også
forskellig fra dens SQL-forbindelsesadresse. Kun den præcise klientadresse, som SQL observerede,
blev tilladt til bootstrap; intet token, ingen adresse og ingen rå forbindelsesfejl
blev offentliggjort.
De dedikerede Foundry-ressourcer bevares efter brugerens anmodning og kan

fortsat medføre omkostninger. Oprydning af alle seks andre testressourcegrupper blev
godkendt og igangsat. Det er nu bekræftet, at alle seks oprindelige midlertidige grupper
er væk, herunder den tidligere afventende microservices-gruppe. Opfølgningen
på retail-ressourcerne blev oprindeligt bevaret til gennemgang; deres separat godkendte
oprydning er nu fuldført, og det er bekræftet, at gruppen er væk. Den ubrugte
reservegruppe er også bekræftet væk. De dedikerede chat-Foundry-ressourcer
bevares fortsat. Ingen uvedkommende ressourcegrupper blev berørt.
Opfølgende dækning og sikre udrulningsplaner

## Opfølgningen bruger genereret testtekst og ren offentlig kildekode, ikke private

applikationsdata. Offentlige beviser omfatter pakkeversioner, offentlige commit-id'er,
kontroller og resultater; de udelader legitimationsoplysninger, private endepunkter, konto- og
ressource-id'er, rå miljøudtræk, modeltekst og vektorværdier.
Builds og lokale tests er adskilt fra cloud-udrulning. De fem eksterne

udrulningsplaner nedenfor er
ikke udført eller godkendt til provisionering **og kræver hver især nye kontroller af tjenestetilgængelighed, kvoter, tilladelser og beskyttelse af personlige oplysninger.**; Faktiske kald til retail-lagerbeholdning og indlejringer
Et isoleret forsøg med flere regioner oprettede en lagerbeholdningsudrulning i West US 3

### og en indlejringsudrulning i France Central. Lagerbeholdningsmodellen

besvarede korrekt et opdigtet spørgsmål om et produkt-
SKU med et fuldført svar og positivt
tokenforbrug. Indlejringsmodellen returnerede to entydigt indekserede, endelige og ikke-nul/vektorer med
1.536 dimensioner
og positivt forbrug. Begge kald brugte kortlivede **Entra-tokens i processens hukommelse; ingen API-nøgle blev hentet.**, Standardskeletprojektet i East US 2 stødte stadig på en kapacitetsfejl i Search efter
vellykket ARM-validering og en create-only-preview. En udtrykkeligt godkendt

reserveplan i West US 3 blev derefter blokeret af en begrænsning på tjenestesiden;
den oprettede ingen reservegruppe. Yderligere provisioneringsforsøg blev stoppet. Azure
Support skal løse begrænsningen; ændring af identiteter, regioner eller API'er er
ikke en omgåelse.
På brugerens anmodning blev begge oprindelige ARM-orkestreringer annulleret og
bekræftet

. Fuldførte opfølgningsressourcer blev oprindeligt bevaret
til gennemgang. Brugeren godkendte efterfølgende sletning af kun den resterende `Canceled`retail-valideringsgruppe og besluttede udtrykkeligt at beholde den dedikerede chat-Foundry-gruppe.
Sletningen af retail-gruppen blev fuldført, og en efterfølgende eksplicit kontrol bekræfter,
at gruppen er væk. Den bevarede Foundry-gruppe findes stadig; alle seks oprindelige
midlertidige grupper og den ubrugte reservegruppe blev også kontrolleret og er væk.
Den afsluttende kontrol var skrivebeskyttet: ingen sletning blev indsendt igen, ingen soft-deleted-elementer
blev permanent slettet, og ingen yderligere provisionering blev forsøgt. Bevarede Foundry-
ressourcer kan stadig medføre omkostninger; faktureringsdata for slettede ressourcer kan være forsinkede.
Oprettelse af en ny primær
graderkonto og et komplet skeletprojekt med flere regioner er stadig

ikke certificeret/Den bevarede chat-Foundry-udrulning blev ikke berørt.
**Den genanvendelige**. syntetiske smoke-testkontrol

kræver alle fire udrulninger og fejler, hvis en af dem mangler. Kontroller af svar, [indlejringsform, HTTPS-destination, afvisning af viderestilling og redigering af fejlmeddelelser](../../../examples/retail-multiagent-arm-template/verify_inference.py)
dækkes af retail-testsuiten. Et vellykket HTTP-svar uden forventet fuldført
tekst, positivt forbrug eller den krævede vektorform er ikke bestået.
Fuld build af dev-container-aftrykket
Det fulde features-aftryk bygges korrekt på

### Python 3.15 Bookworm

Forsøget med **Trixie afslørede to opsætningsfejl: Docker-funktionen krævede**. valget af Docker CE
, og distributionens Azure CLI-pakke havde
ødelagte (`moby: false`)og
imports. Bookworm installerer Microsofts Azure CLI- `monitor` pakke med sit eget Python-miljø; CLI'en og applikationen behøver ikke `rdbms` samme version af fortolkeren. Installationen af valgfrie Node-pakker blev også
justeret for at undgå en unødvendig fejlende npm-registersti.
Det fuldførte aftryk blev
Det rapporterer applikations-Python

Azure CLI
`sha256:903a6ae5a5f692894b1ff01ba1e3997f7fb2632aea9f5402eee15a22ef290a8b`.
og CLI'ens **3.15.2**, medfølgende Python **2.94.1**, Python-patchversionen i dev-container-aftrykket adskiller sig fra
de separat testede applikationsaftryk med 3.15.3; et identisk tag for mindre version **3.14.10**. betyder ikke en identisk patchudgivelse.
Standardkommandoen efter oprettelse
fejler stadig på grund af TLS-håndtrykket til den offentlige PyPI-filvært på dette valideringsnetværk.

Med et udtrykkeligt valgt, **certifikatverificeret offentligt spejl lykkes efterfølgende oprettelse og streng workshopkompilering.
I den kørsel lykkes også**. , MySQL-hjælp og faktisk Bicep-kompilering.
Spejlet er valgfrit og ikke indbygget i standardkonfigurationen; se
vejledningen til `az monitor --help`dev-containeren
Ingen certifikatverifikation blev deaktiveret.
Builds brugte en eksporteret offentlig checkout uden Git- [cloud-tilstand, brugerprofiler,](../docs/chapter-01-foundation/dev-containers.md).
SSH-agenter, registergodkendelse, private miljøfiler eller en tilkoblet

Docker-socket fra værten. Ingen privilegeret container blev kørt. Installation af Docker-funktioner/og klientværktøjer er dækket; adfærd for en privilegeret Docker-in-Docker-dæmon og
interaktiv opstart af VS Code
Codespaces er
ikke
certificeret af disse kontroller./Eksterne kildekode-pins og valideringsomfang **Den eksterne opfølgning bruger disse nøjagtige offentlige commits, ikke en gren, der ændrer sig.** Komplet build af dev-container-aftrykket

### Eksterne kildepins og valideringsomfang

Den eksterne opfølgning bruger disse nøjagtige offentlige commits, ikke en gren, der ændrer sig.
Nævneren er **20 enheder med implementerbare applikationer**: separat angivet
tjenester tælles separat, mens et kombineret API/frontend-image tæller én gang.
Kildekompilering, oprettelse af container-images, lokal HTTP-smoketest og Azure-
implementering er forskellige evidensniveauer; ingen af dem kan erstatte det næste.

| Eksternt repository | Arkiveret | Enheder | Fastlåst offentlig commit |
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

Arkiverede kilder forbliver historiske referencer, uanset om en build
lykkes. De fem planer nedenfor gælder kun for vedligeholdte referencer og
giver ikke tilladelse til at køre noget i skyen eller ændre deres upstream-kode.

**Elleve af 20 enhedstjek gennemført:** fire container-images, to C# API'er
releasekompileringer og fem Java-modulbuilds/tests (syv tests bestod).
Kun Go-imaget brugte standardpakkevejen; de tre andre vellykkede
images brugte et eksplicit offentligt Python-spejl. Begge C# API'er krævede det
alternative officielle NuGet v2-endpoint. Det er ikke elleve vellykkede end-to-end-applikationstjek
eller Azure-implementeringer. Search-resultatet dækker dets backend-image, ikke
frontend-pakning eller implementeringshooks.

De øvrige **ni enheder blev ikke gennemført**. Standarddownloads for Python mislykkedes på grund af
TLS-certifikatet for offentlige filer; npm gav stadig interne installationsfejl eller mislykkedes med TLS
med certifikatverifikation aktiveret og TLS 1.2 valgt. En npm-afslutningskode på
nul blev ikke accepteret som succes, når de krævede buildværktøjer manglede.
Det arkiverede Python todo-API har også en uafhængig fejl i testafhængighederne:
dets angivne requirements udelader `httpx`, så indsamling af tests mislykkedes, før nogen
test eller databasehandling blev udført.

### Ekstern evidens for build på enhedsniveau

Kildestierne nedenfor er relative til de fastlåste offentlige repositories. Sprog-
kommandoerne blev kørt i midlertidige Linux-containere i de angivne mapper;
Java-kommandoerne blev kørt fra repository-roden. Rækker med images henviser til
`docker build -f Dockerfile .` fra den angivne offentlige kontekst ved brug af en
Docker-klientkonfiguration uden godkendelsesoplysninger og uden at montere dens socket i en
container. Ingen upstream-applikationskode blev ændret. Python-Dockerfile-kopier brugte
kun en justering af pakketransporten.
De eksterne kilders angivne SDK-/base-/runtimeversioner blev testet, ikke
moderniseret eller certificeret i forhold til dette kursus' aktuelle lokale releasebaseline.

| Enhed | Kildesti | Kommando og resultat |
|---|---|---|
| Node todo-web | `src/web` | `npm ci --include=dev`: afslutningskode 0 med intern npm-fejl i exit-handleren; `npm run build`: afslutningskode 127, mangler `tsc` |
| Node todo-API | `src/api` | Samme installationsresultat; `npm run build`: afslutningskode 127, mangler prebuild `eslint` |
| C# SQL-API | `src/api` | `dotnet restore Todo.Api.csproj --configfile /workspace/NuGet.Config` og `dotnet build Todo.Api.csproj -c Release --no-restore`: begge afslutningskode 0, to nullable-advarsler |
| C# SQL-web | `src/web` | `npm ci --include=dev`: afslutningskode 0 med intern fejl; `npm run build`: afslutningskode 127, mangler `tsc` |
| C# Function-API | `src/api` | Samme gendannelse med eksplicit konfiguration: afslutningskode 0; `dotnet build Todo.Api.csproj -c Release -p:RestoreSources=https://www.nuget.org/api/v2/`: afslutningskode 0, inklusive gendannelse af genererede WorkerExtensions |
| C# Function-web | `src/web` | `npm ci --include=dev`: afslutningskode 0 med intern fejl; `npm run build`: afslutningskode 127, mangler `tsc` |
| Python todo-API | `src/api` | Standard-Docker-build: TLS-fejl fra PyPI. Med spejl `pip install -r requirements.txt -r requirements-test.txt`: afslutningskode 0; `pytest -s -q tests`: afslutningskode 4 under import, mangler `httpx`. Ingen vellykket image-build med spejl |
| Python todo-web | `src/web` | `npm ci --include=dev`: afslutningskode 0 med intern fejl; `npm run build`: afslutningskode 127, mangler `tsc` |
| Store Node | `node-service` | Dockerfile-build: afslutningskode 1 ved `npm install`; intet image |
| Store Python | `python-service` | Dockerfile-kopibuild med spejl: afslutningskode 0 |
| Store Go | `go-service` | Standard-Dockerfile-build: afslutningskode 0; lokal `GET /inventory?id=smoke` HTTP-smoke isoleret fra netværket returnerede det forventede standardsvar |
| Kombineret AI Chat-image | `src` | Dockerfile-kopibuild med spejl: afslutningskode 1 ved NodeSource/APT-opsætning efter Python-afhængigheder. Separat pnpm-bootstrap mislykkedes med streng TLS; frontend-build blev ikke nået |
| Kombineret AI Agents-image | `src` | Samme fejl i image-build-fasen og pnpm-bootstrap; frontend-build blev ikke nået |
| Search-backend-image | `app/backend` | Dockerfile-kopibuild med spejl: afslutningskode 0; frontend, tests, hooks og cloud-smoke blev ikke kørt |
| Contoso Chat API-image | `src/api` | Dockerfile-kopibuild med spejl: afslutningskode 0; ingen inferens/evaluering |
| Java API-gateway | `src/spring-petclinic-api-gateway` | `mvn -B -f src/pom.xml -pl spring-petclinic-api-gateway -am test`: afslutningskode 0, fire tests |
| Java customers | `src/spring-petclinic-customers-service` | Samme Maven-kommando med `-pl spring-petclinic-customers-service`: afslutningskode 0, én test |
| Java vets | `src/spring-petclinic-vets-service` | Samme Maven-kommando med `-pl spring-petclinic-vets-service`: afslutningskode 0, én test |
| Java visits | `src/spring-petclinic-visits-service` | Samme Maven-kommando med `-pl spring-petclinic-visits-service`: afslutningskode 0, én test |
| Java chat-agent | `src/spring-petclinic-chat-agent` | Samme Maven-kommando med `-pl spring-petclinic-chat-agent`: afslutningskode 0; ingen tests rapporteret eller model kaldt |

De fem todo-frontend-/API'er, hvor npm-kompilering mislykkedes, brugte
`npm ci --include=dev` med `NODE_OPTIONS=--tls-max-v1.2` og streng SSL stadig
aktiveret. Det fælles `npm install -g pnpm@10.6.0` forsøg for de to AI-
quickstarts sluttede med afslutningskode 1 på grund af en TLS-handshakeadvarsel. Syntakstjek og gennemførte
installationer af afhængigheder tælles ikke som vellykkede applikationsbuilds.

Den alternative Python-kilde var
`https://pypi.tuna.tsinghua.edu.cn/simple`, valgt eksplicit med
`--index-url` i rene buildarbejdsområder, aldrig som en permanent værtsindstilling.
Certifikatverifikation forblev aktiveret. Et offentligt spejl er en separat
beslutning om tillid til pakkeforsyningen, ikke en måde at sende private afhængigheder eller
applikationsdata på; brug en organisationsgodkendt kilde til dit eget arbejde.

Begge C# builds brugte .NET 8 SDK-containere og en midlertidig `/workspace/NuGet.Config`
hvis pakkekildeliste kun indeholdt `https://www.nuget.org/api/v2/`.
Function-buildet angav også denne kilde eksplicit ved gendannelsen af de genererede
WorkerExtensions. Disse midlertidige indstillinger blev ikke indsendt upstream.
Vellykket kompilering af arkiverede kilder er ikke en anbefaling af runtime-understøttelse.

Der blev ikke kørt eksterne AZD-hooks, cloud-implementeringer, modelkald, ændringer af delte databaser
eller privilegerede runtimetests. Java-kompileringens/tests certificerer ikke dets
container-images eller tjenester. Go-HTTP-smoketesten er den eneste eksterne runtime-smoketest for en tjeneste
her; de øvrige vellykkede tjek er kun builds/og tests.

### Ekstern implementeringsplan: Container Apps Store API

Brug en ny, dedikeret ressourcegruppe i en særskilt godkendt region. Grundopsætningen kræver
et privat registry, ét Container Apps-miljø, tre tjenester, Log Analytics,
Application Insights, Cosmos DB, en database til ordrer, en/container og Dapr-tilstand.
Cosmos-containeren har en autoskalering med maksimum på 4.000 RU/s. Deaktivér valgfri API-
Management ved den første test i stedet for at acceptere Biceps standardindstilling.

Før klargøring skal parametrene for registry-brugernavn/og -adgangskode
samt tilstandskomponenten, der bruger Cosmos-nøglen, afklares. Foretræk registry-
pulls med afgrænset managed identity og understøttet Dapr-tilstandsadgang via Entra. Skriv ikke legitimationsoplysninger i en
parameterfil, og ændr ikke i al stilhed den eksterne skabelon for derefter at kalde den valideret.
Denne plan kræver en særskilt gennemgået konfiguration uden adgangskode, før den kan godkendes.
Byg/og push derefter de tre images, valider den gennemgåede skabelon og forhåndsvisningen,
implementér, og test `/`, `/inventory?id=smoke`, samt eksplicit godkendte syntetiske
ordreoprettelser/og -læsninger. Behold alle ressourcer indtil brugerens gennemgang; slet kun den præcise
dedikerede gruppe efter særskilt godkendelse af oprydning.

### Ekstern implementeringsplan: AI Chat-quickstart

Brug en ny gruppe og et AI-projekt, ikke det bevarede kursusprojekt. Upstream-
grundopsætningen omfatter en AI-konto,/et projekt og en chat-implementering, Storage, registry,
overvågning, et Container Apps-miljø/og en app, workload identity samt rolletildelinger.
Search er valgfrit og deaktiveret som standard. Kontrollér den upstream-models/version/og
kapacitet i forhold til det aktuelle regionale katalog i stedet for at antage, at standardindstillingerne stadig er
passende.

Gennemgå `preup` miljøvaliderings- og `postdeploy` scripts, før de køres
`azd up`. Bekræft regionen, modelkvoten, tilladelserne til rolletildeling og nøglefri workload-adgang;
lad registrering af GenAI-indhold være deaktiveret. Efter skabelonvalidering
og/forhåndsvisning samt eksplicit godkendelse af implementeringen skal du teste brugergrænsefladens rod og en
syntetisk `/chat` anmodning med fuldført output. Behold de nye ressourcer indtil
gennemgangen; oprydning kræver godkendelse af den præcise gruppe, inklusive håndtering af soft delete.

### Ekstern implementeringsplan: AI Agents-quickstart

Brug en anden ny gruppe og et/projekt i en region, der er tilladt af den fastlåste Bicep
(`eastus`, `eastus2`, `swedencentral`, `westus`, eller `westus3`), afhængigt af den aktuelle
tilgængelighed af/agentmodeller. Grundopsætningen har en AI-konto,/et projekt og en model,
Storage, registry, overvågning, ét Container Apps-miljø/og en app, workload-
identitet samt rolletildelinger. Valgfri Search og embeddings er deaktiveret som standard.
Modelindstillingerne i parameterfilen og Bicep-reserveindstillingerne er forskellige; afklar dem eksplicit.

Gennemgå alle AZD-hooks, deaktivér sporing af beskedindhold, valider den valgte
model,/version,/SKU,/kapacitet, og klargør en forhåndsvisning, der kun opretter ressourcer, før godkendelse.
Klargør derefter/og `azd up` implementér med det gennemgåede flow, test `/`, og afprøv
eksemplets `/agent` endpoint med syntetiske input. Agent-evaluering eller
red-team-workflows er separate, fakturerbare handlinger, ikke automatiske smoke-
tests. Behold ressourcerne og eventuelle syntetiske testdata indtil gennemgangen; oprydning
kræver særskilt godkendelse af den præcise gruppe.

### Ekstern implementeringsplan: Search + OpenAI-demo

Vælg først hostingmålet: Bicep-standardindstillingerne for den fastlåste version bruger App Service med en
B1-plan, selvom README'en omtaler Container Apps. Den første plan omfatter én
ny B1-plan,/Web App, Basic Search, OpenAI-chat-/og embedding-implementeringer, Storage og
overvågning. Lad valgfri Speech, Cosmos-historik, evaluering og cloud-indlæsning være
deaktiveret. Vælg aktuelle modelnavne, versioner, implementeringsnavne, SKU'er og
kapaciteter eksplicit; miljøsubstitutionerne er ikke validerede standardindstillinger for implementering.

Gennemgå AZD-hooks og indekseringsadfærd, brug kun genererede dokumenter, og bekræft
Entra-roller til appens adgang til Search,/OpenAI og/Storage. Efter regionale kontroller,
validering,/forhåndsvisning og godkendelse af implementeringen skal du køre det gennemgåede `azd up`, verificere
`/`, og kontrollere et syntetisk `/chat` svar med forventede kildehenvisninger. Placér aldrig
private dokumenter i mappen med seed-data. Search kan medføre omkostninger, selv
efter en afbrudt implementering. Behold den dedikerede gruppe til gennemgang, og
bed senere om godkendelse af oprydning med præcist omfang.

### Ekstern implementeringsplan: Java på Container Apps

Brug en ny, dedikeret gruppe i en region, der er tilladt upstream. Grundopsætningen har et
registry, identiteter, et VNet-/undernet, et Container Apps-miljø, tre administrerede Java-
komponenter, fem app-tjenester, en MySQL Flexible Server-/database, overvågning og
OpenAI. Databasens standardindstillinger er Burstable B1ms, 20 GB, syv dages backup og ingen HA.
Gennemgå den ældre standardindstilling for embeddings og de daterede images i forhold til den aktuelle livscyklus
og imageunderstøttelse, før du vælger en implementeringskonfiguration.

Afklar først en anden uoverensstemmelse: Parametrene vælger daterede, forudbyggede MCR-
images, mens `azure.yaml` beskriver kildebuilds, og det tilpassede `up` workflow
klargør kun ressourcer. Vælg eksplicit mellem forudbyggede og kildebyggede images; ingen af
vejene er certificeret af en Maven-build. Afklar også administratoradgangskodens
bootstrap og den brede firewallregel for Azure-services til databasen før godkendelse.
Foretræk adgangskodefri database/initialadgang, hvor det understøttes; ingen adgangskode
fil eller kommandolinje med hemmeligheder er godkendt i denne plan. Efter disse
beslutninger skal du gennemgå hooks, validere/preview, udrulle den valgte image-sti og
teste gatewayen samt Petclinic-ruterne med skrivebeskyttet adgang. Et syntetisk kald til chat-agenten er
en separat modelkontrol. Bevar alt til gennemgang; senere oprydning skal være
begrænset til den specifikt godkendte gruppe, ikke genbrugte eksterne ressourcer.

## Dokumentation og dækningsgrænser

Den eksisterende enhedstestpakke for linkkontrollen består, og den strenge MkDocs-workshopbygning
består efter gendannelse `requirements-dev.txt` i et isoleret miljø.
Den endelige offlinekontrol af engelsk rapporterer **67 filer, 725 lokale links, nul fejl**;
dens 272 eksterne URL'er er registreret, ikke hentet.

De engelske kapitler indeholder delvise Bicep/YAML/Python-integrationsfragmenter, manuelle
kommandoer og eksterne skabeloner, der vedligeholdes uafhængigt. De er **ikke alle
selvstændige, kørbare applikationer**. Kør ikke hver indrammet kodeblok som et script
eller beskriv eksterne projekter som verificeret af disse lokale tests. Eksisterende daterede
novembergennemgange er fortsat historisk dokumentation, ikke nyligt udførte decembertests.

Den indledende audits optælling af kodeblokke i rodens README, de engelske kapitler,
ressourcerne og workshoppen fandt **42 Python-blokke**, alle fortolkelige af Python 3.13's
`ast.parse`. Dette kontrollerer
kun syntaks, ikke imports, tjenestekompatibilitet, manglende omgivende applikationskode, legitimationsoplysninger eller kørselsadfærd. Den samme optælling omfatter 105 Bicep-fragmenter, 59 YAML-blokke og 474 almindelige Bash-blokke; de blev ikke masseafviklet.
Bash-opsætnings
retail-scripts og PowerShell-opsætningsscriptet består syntakskontrollerne.
Den indledende audit byggede ikke dev-containerens image/og dets features fra start til slut;
opfølgningsresultaterne skelner mellem et image-build og fungerende værktøjer samt kørsel efter oprettelse/af miljøet.
Genererede
og

redigeres ikke. `translations/` Ingen aktive legitimationsoplysninger, miljø-dumps, kontoid'er eller forbindelses `translated_images/` strenge hører hjemme i denne valideringsrapport.
Alle ti eksterne repositories, der linkes til fra eksempler-indekset, kan tilgås. Fem er
arkiveret: de fire

links og
. De er nu udtrykkeligt `todo-*` historiske referencer; rodens hurtigstart bruger den vedligeholdte lokale Flask-API. `contoso-chat`Dokumentationen for det fastlåste build ovenfor beviser ikke, at de fem vedligeholdte
eksterne applikationer udrulles eller kører fra start til slut.
Den fastlåste build-dokumentation ovenfor beviser ikke, at de fem vedligeholdte
eksterne applikationer udrulles eller kører fra start til slut.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->