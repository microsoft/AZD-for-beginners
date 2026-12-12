# Eksempel på valideringsrapport

Gjennomgangsdato: **10. desember 2026**. Denne rapporten skiller kjørbare lokale
applikasjoner fra infrastrukturstillaser, illustrative leksjonsfragmenter og
eksterne prosjekter. Et vellykket bygg eller en test med mocker beviser ikke utrulling.

## Plan- og utgivelsesgrunnlag

1. Kontroller offentlige utgivelsesmetadata og støttede kjøretids/modellivssykluser.
2. Oppdater de fire lokale applikasjonene og detaljhandelsinfrastrukturen ved behov.
3. Kjør fokuserte applikasjonstester, containerbygg, infrastrukturvalidering,
   kontroller av engelske lenker og det strenge workshop-bygget.
4. Utfør isolerte Azure-tester der autentisering, regional kvote og nettverkstilgang
   tillater det; dokumenter hindringer uttrykkelig.
5. Kontroller diffen for legitimasjonsopplysninger før pull request sendes inn.

Den gjeldende stabile azd-utgaven er
[1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
Utviklingscontaineren låser denne kjerneversjonen av CLI-et; `azd:0` funksjonstaggen er en
egen versjon. Minimumskjerneversjonen for Foundry-pakken **1.37.0**, er fortsatt
et minimum, ikke en påstand om at dette er den nyeste utgaven.

Utgave 1.40.2 bevarer anførselstegn, omvendte skråstreker og linjeskift ved Bicep-/Terraform-
miljøsubstitusjon. Kjør `azd pipeline config` på nytt for eksisterende pipelines
og gjennomgå den regenererte variabelhåndteringen. Støtte for utvidelsesleverandører i
`azd infra generate` er **forhåndsvisning**, og er ikke et krav for disse eksemplene.

| Avhengighet | Kontrollert gjeldende utgave | Oppstrømskilde |
|---|---|---|
| Python | 3.15.3 i testede applikasjonsbilder | [Python-nedlastinger](https://www.python.org/downloads/) |
| Node.js | 26 LTS | [Node.js-utgivelser](https://nodejs.org/en/about/previous-releases) |
| Flask | 3.1.3 | [PyPI](https://pypi.org/project/Flask/) |
| Werkzeug | 3.1.9 | [PyPI](https://pypi.org/project/Werkzeug/) |
| Gunicorn | 27.0.1 | [PyPI](https://pypi.org/project/gunicorn/) |
| pyodbc | 5.5.0 | [PyPI](https://pypi.org/project/pyodbc/) |
| OpenAI Python | 3.66.0 | [PyPI](https://pypi.org/project/openai/) |
| Azure Identity | 1.27.1 | [PyPI](https://pypi.org/project/azure-identity/) |
| Microsoft OpenTelemetry-distribusjon | 1.6.0 | [PyPI](https://pypi.org/project/microsoft-opentelemetry/) |
| Express | 5.3.0 | [npm](https://www.npmjs.com/package/express) |
| Axios | 1.22.0 | [npm](https://www.npmjs.com/package/axios) |
| Application Insights Node | 3.17.1 | [npm](https://www.npmjs.com/package/applicationinsights) |

Registermetadata er ikke bevis på installasjon. Det første avhengighetsinstallasjonsforsøket brukte
en indeks som manglet nyere OpenAI-versjoner. Offentlig PyPI viste 3.66.0, men wheel-filens
metadata-/nedlastingsendepunkt mislyktes i en TLS-håndtrykk fra valideringsverten.
Den samme **offisielle GitHub-utgivelsestaggen 3.66.0** ble installert uten problemer og besto
`pip check`, seks regresjonstester med mocker og live-inferens. Ingen sertifikatkontroller
ble deaktivert. Den vanlige PyPI-installasjonsbanen er fortsatt avhengig av at
nettverket ditt har tilgang til pakkens CDN.

## Matrisen for applikasjoner og infrastruktur

| Eksempel | Omfang | Valideringsstatus |
|---|---|---|
| [Flask-API](../../../examples/container-app/simple-flask-api) | CRUD-applikasjon i minnet | Python 3.15 AMD64-bilde, fokuserte CRUD-regresjonstester, reell lokal og utrullet CRUD HTTP, konsistens i avhengigheter, Bicep, azd-forhåndsvisning og full Azure-utrulling bestått |
| [Mikrotjenester](../../../examples/container-app/microservices) | Gateway og skrivebeskyttet produkt-API | Node 26- og/Python 3.15-bilder, fokuserte regresjonstester, reell HTTP-/gjenoppretting etter feil, Bicep, Azure-forhåndsvisninger og/utrullinger, faktisk inntak av serverforespørsler og tre korrelerte operasjoner på tvers av tjenester bestått |
| [Database](../../../examples/database-app) | Flask, ODBC, Azure SQL, App Service | 26 containerregresjonstester, innebygd ODBC 18, Gunicorn uten rotprivilegier, Bicep-/skjema, Azure-forhåndsvisning og utrulling til West US 3 bestått. To bootstrap-kjøringer, verifisering av fem vedvarende produkter via en ny tilkobling og korrekt SQL-identitet, samt faktiske HTTP-lesinger med administrert identitet bestått |
| [Chat](../../../examples/azure-openai-chat) | Lokal CLI, passordløst Foundry-prosjekt/modell | Seks regresjonstester, konsistens i avhengigheter, Bicep, validering av Azure-mal, azd 1.40.2-forhåndsvisning/pakke/klargjøring, live-inferens og samtalehistorikk bestått |
| [Detaljhandel](../../../examples/retail-multiagent-arm-template) | Infrastruktur og plassholdere for hello-world | Standard/utrulling i én region til West US 3 og begge HTTP-kontrollene av plassholderne bestått. Oppfølging: 11 regresjonstester for modell/svar/personvern og faktisk lagerbeholdning;/inferens av innebygginger bestått; full klargjøring i flere regioner er fortsatt blokkert som beskrevet nedenfor |

Standardmodellen for chat `gpt-6.1-sol` (`2026-09-29`) og standardmodellen for detaljhandelens lagerbeholdning
`gpt-5.4-mini` (`2026-03-17`) var oppført i `GenerallyAvailable` katalogen for East US 2.
Innebygginger for detaljhandelen bruker `text-embedding-3-small` versjonen `1`, ikke den eldre
Ada-innebyggingsmodellen. Dette er en datert observasjon, ikke et løfte om tilgjengelighet
i alle regioner eller abonnementer. Kontroller hver region separat, og utelukk
foreldede/versjoner før klargjøring.

Den nye dedikerte Foundry-kontoen/og/prosjektmodellen ble klargjort. Faktisk
passordløs v1-inferens returnerte det forespurte ordet med 31 rapporterte tokener;
en ny forespørsel brukte korrekt konteksten fra den forrige samtalen. Kontoen rapporterer
`disableLocalAuth: true`. Ingen API-nøkkel ble hentet ut eller lagret.

Detaljhandelstesten viser hvorfor vellykket ARM-validering og modellkvote ikke er
kapasitetsreservasjoner: Search i East US 2 returnerte `InsufficientResourcesAvailable`.
Den mislykkede operasjonen ble undersøkt. Med uttrykkelig godkjenning fra brukeren ble en separat
standardtest i én region, West US 3,/deretter klargjort. Plassholderendepunktene i begge testene
ble kontrollert, og Search-ressursen i det fullførte nye forsøket
rapporterte vellykket klargjøring på standardnivå. Disse innledende testene
validerte ikke klargjøring i flere regioner, lagerbeholdningens/inferens av innebygginger eller en fungerende
agentapplikasjon. Oppfølgingen nedenfor legger til faktiske kall for lagerbeholdning og innebygginger,
men hevder ikke at agentapplikasjonen fungerer.

Den fullstendige kontrollen av standardmodellene avdekket også reelle konfigurasjonsfeil: Den gjeldende
lagerbeholdningsmodellen manglet i West US 2, og den valgte regionale SKU-en for innebygginger
manglet i France Central. Standardinnstillingene bruker nå West US 3 for lagerbeholdning og
`GlobalStandard` for innebygginger. Alle de fire standardmodellene består kontrollene av/versjon,/SKU og samlet
kvote på tvers av de tre konfigurerte regionene. Global behandling innebærer ikke
at dataene forblir i kontoens region.

Telemetrioppdateringen endrer atferd, og er ikke bare en avhengighetsoppgradering: SDK-er må starte
før web-rammeverkene importeres. OpenTelemetrys transitive avhengighetsgraf for Node
trengte også de dokumenterte, kompatible API-/overstyringene for eksportøren; ukritisk blanding av
leverandørgenerasjoner ga sporing uten effekt. Faktiske SDK-spennregresjonstester dekker
nå dette, og gjenoppbygde Azure-bilder sendte ut serverspenn fra begge tjenestene med delte
operasjons-ID-er. Det enkle Flask-eksempelet skriver fortsatt bare til stdout; en Insights-ressurs
instrumenterer ikke applikasjonen automatisk.

SQL-skytesten avdekket to feil som ikke kom fram ved lesing med mocker. Databasebrukeren
må tilordnes til den administrerte identitetens **klient-ID,**, og ODBC-
tilkoblingen må eie én enkelt transaksjon med en eksplisitt commit. Et nestet kall
`BEGIN TRANSACTION` hadde tidligere logget suksess uten å lagre skjemaet,
startpostene eller brukeren. Tilstandsbaserte regresjonstester dekker nå commit og rollback.
Det gjenoppbygde bildet fullførte bootstrap to ganger; en ny administratortilkobling
bekreftet deretter nøyaktig fem lagrede rader og SQL-brukeren med klient-ID. Den
utrullede appens administrerte identitet returnerte forventet helsesvar, fem
produkter med nøyaktige JSON-felt og priser, samsvarende produktdetaljer og en
korrekt 404 for manglende produkt. SQL-autentisering med kun Entra er aktivert, og
administratorautentisering for registeret er deaktivert.

Den første SQL-regionen returnerte `ProvisioningDisabled`; et uttrykkelig godkjent
nytt forsøk i West US 3 lyktes. HTTPS-proxyadressen på valideringsverten
var også forskjellig fra SQL-tilkoblingsadressen. Bare den nøyaktige klientadressen SQL observerte
ble tillatt for bootstrap; ingen token, adresse eller rå tilkoblingsfeil
ble publisert.

De dedikerte Foundry-ressursene beholdes etter brukerens ønske og kan
fortsatt medføre kostnader. Opprydding av alle de seks andre testressursgruppene ble
godkjent og satt i gang. Det er nå bekreftet at alle de seks opprinnelige midlertidige gruppene
er borte, inkludert den tidligere ventende mikrotjenestegruppen. Oppfølgings-
ressursene for detaljhandelen ble først beholdt for gjennomgang; den separat godkjente
oppryddingen er nå fullført, og det er bekreftet at gruppen er borte. Den ubrukte
reservegruppen er også bekreftet borte. De dedikerte Foundry-ressursene for chat
beholdes fortsatt. Ingen uvedkommende ressursgrupper ble berørt.

## Oppfølgingsdekning og trygge utrullingsplaner

Oppfølgingen bruker generert testtekst og rene offentlige kilder, ikke private
applikasjonsdata. Offentlige bevis omfatter pakkeversjoner, offentlige commit-ID-er,
kontroller og resultater; de utelater legitimasjonsopplysninger, private endepunkter, konto- og
ressursidentifikatorer, rå miljøutskrifter, modelltekst og vektorverdier.

Bygg og lokale tester er atskilt fra utrulling i skyen. De fem eksterne
utrullingsplanene nedenfor er **ikke utført eller godkjent for klargjøring;**; hver av dem
krever nye kontroller av tjenestetilgjengelighet, kvoter, tillatelser og personvern.

### Faktiske kall for lagerbeholdning og innebygginger i detaljhandelen

Et isolert forsøk i flere regioner opprettet en lagerbeholdningsutrulling i West US 3
og en utrulling av innebygginger i France Central. Lagerbeholdningsmodellen
besvarte korrekt et oppdiktet spørsmål om produkt-/SKU med et fullført svar og positivt
tokenforbruk. Innebyggingsmodellen returnerte to unikt indekserte, endelige, ikke-null
vektorer på **1 536 dimensjoner**, med positivt forbruk. Begge kallene brukte kortlivede
Entra-token i prosessminnet; ingen API-nøkkel ble hentet ut.

Standardstillasset i East US 2 støtte fortsatt på kapasitetsfeil for Search etter
vellykket ARM-validering og en forhåndsvisning som bare opprettet ressurser. Et uttrykkelig godkjent
reserveforsøk i West US 3 ble deretter blokkert av en begrensning på tjenestesiden;
det opprettet ingen reservegruppe. Flere forsøk på klargjøring ble stanset. Azure
kundestøtte må løse denne begrensningen; bytte av identiteter, regioner eller API-er er
ikke en omgåelse.

Etter brukerens ønske ble begge opprinnelige ARM-orkestreringene avbrutt og
bekreftet `Canceled`. Fullførte oppfølgingsressurser ble først beholdt
for gjennomgang. Brukeren godkjente senere sletting av bare den gjenværende
valideringsgruppen for detaljhandelen og ba uttrykkelig om å beholde den dedikerte Foundry-gruppen for chat.
Slettingen av detaljhandelsgruppen ble fullført, og en etterfølgende uttrykkelig kontroll bekrefter
at gruppen er borte. Den beholdte Foundry-gruppen finnes fortsatt; alle de seks opprinnelige
midlertidige gruppene og den ubrukte reservegruppen ble også kontrollert og er borte.
Den siste kontrollen var skrivebeskyttet: Ingen sletting ble sendt inn på nytt, ingen mykt slettede elementer
ble tømt, og ingen ytterligere klargjøring ble forsøkt. Beholdte Foundry-
ressurser kan fortsatt medføre kostnader; faktureringsoppføringer for slettede ressurser kan være forsinket.

Oppretting av en ny primær/graderingskonto og et fullstendig stillas for flere regioner er fortsatt
**ikke sertifisert.**. Den beholdte Foundry-utrullingen for chat ble ikke berørt.

Den gjenbrukbare [syntetiske røyk-testkontrollen](../../../examples/retail-multiagent-arm-template/verify_inference.py)
krever alle fire utrullingene og feiler hvis noen mangler. Kontroller av svar,
innebyggingsform, HTTPS-mål, avvisning av viderekoblinger og skjuling av feil
dekkes av testpakken for detaljhandelen. En vellykket HTTP-respons uten forventet
fullført tekst, positivt forbruk eller påkrevd vektorform regnes ikke som bestått.

### Fullstendig bygg av utviklingscontainerbildet

Det fullstendige funksjonsbildet bygges uten problemer på **Python 3.15 Bookworm.**. Forsøket med
Trixie avdekket to oppsettsfeil: Docker-funksjonen krevde valget
Docker CE, (`moby: false`)og Azure CLI-pakken i distribusjonen hadde
ødelagte `monitor` importer. Bookworm installerer Microsofts Azure CLI- `rdbms` pakke med sitt eget Python-miljø; CLI-et og applikasjonen trenger ikke
å bruke samme tolkerversjon. Den valgfrie installasjonen av Node-pakker ble også
justert for å unngå en unødvendig npm-registerbane som feilet.
Det fullførte bildet ble

bygget.
`sha256:903a6ae5a5f692894b1ff01ba1e3997f7fb2632aea9f5402eee15a22ef290a8b`.
Det rapporterer applikasjonsversjonen av Python **3.15.2**, Azure CLI-versjonen **2.94.1**, og CLI-ets
inkluderte Python-versjon. **3.14.10**. Python-oppdateringsversjonen i utviklingscontainerbildet skiller seg fra
de separat testede applikasjonsbildene med 3.15.3; en samsvarende tagg for mindreversjonen
betyr ikke at oppdateringsversjonen er identisk.

Standardkommandoen for **oppretting etter oppstart feiler fortsatt på grunn av TLS-håndtrykket mot den offentlige
PyPI-filverten på dette valideringsnettverket.**. Med et uttrykkelig valgt,
sertifikatverifisert offentlig speil består oppretting etter oppstart og streng kompilering av workshopen.
I den kjøringen består også `az monitor --help`MySQL-hjelpen og faktisk Bicep-kompilering.
Speilet er valgfritt og er ikke bygget inn i standardkonfigurasjonen; se
veiledningen for [utviklingscontaineren.](../docs/chapter-01-foundation/dev-containers.md).
Ingen sertifikatverifisering ble deaktivert.

Byggene brukte en eksportert offentlig kopi uten Git-/tilstand fra skyen, brukerprofiler,
SSH-agenter, registerautentisering, private miljøfiler eller en tilkoblet
Docker-sokkel fra vertsmaskinen. Ingen container med utvidede privilegier ble kjørt. Installasjon av Docker-funksjonen
og klientverktøy er dekket; oppførselen til en privilegert Docker-in-Docker-daemon og
interaktiv oppstart i VS Code/Codespaces er **ikke** sertifisert av disse kontrollene.

### Eksterne kildekoblinger og valideringsomfang

Den eksterne oppfølgingen bruker disse nøyaktige offentlige committene, ikke en gren som endres over tid.
Nevneren er **20 utrullbare applikasjonsenheter**: oppgitt separat
tjenester telles separat, mens et kombinert API-/og frontend-avtrykk telles én gang.
Kildekompilering, oppretting av containeravtrykk, lokal HTTP-smoketest og Azure-
utrulling er ulike evidensnivåer; ingen av dem erstatter det neste.

| Eksternt repositorium | Arkivert | Enheter | Festet offentlig commit |
|---|---|---:|---|
| todo-nodejs-mongo | Ja | 2 | [16695b06631a](https://github.com/Azure-Samples/todo-nodejs-mongo/tree/16695b06631a166eb5dc90ea2f0d52b917578013) |
| todo-csharp-sql | Ja | 2 | [e75277cfae02](https://github.com/Azure-Samples/todo-csharp-sql/tree/e75277cfae02bcae40b6d92d7c3e409163aeef4e) |
| todo-csharp-sql-swa-func | Ja | 2 | [1819829b1ca8](https://github.com/Azure-Samples/todo-csharp-sql-swa-func/tree/1819829b1ca8ee89c3e531d51b2f25d130fbd592) |
| todo-python-mongo-swa-func | Ja | 2 | [693242134bb8](https://github.com/Azure-Samples/todo-python-mongo-swa-func/tree/693242134bb817a92fceacfd9866400f62843142) |
| container-apps-store-api-microservice | Nei | 3 | [ac6a0a4f8ba9](https://github.com/Azure-Samples/container-apps-store-api-microservice/tree/ac6a0a4f8ba9da0a089babf116ecbf41554c1ae7) |
| get-started-with-ai-chat | Nei | 1 | [c7db5d671c90](https://github.com/Azure-Samples/get-started-with-ai-chat/tree/c7db5d671c90e6a8ba8b6441697a48dc15023e99) |
| get-started-with-ai-agents | Nei | 1 | [abf8f3dabb2c](https://github.com/Azure-Samples/get-started-with-ai-agents/tree/abf8f3dabb2c30c004e9851dde0dc10f98aee6b3) |
| azure-search-openai-demo | Nei | 1 | [6ea003962ea1](https://github.com/Azure-Samples/azure-search-openai-demo/tree/6ea003962ea1bd3569eaf0c7d78bc5a111da9219) |
| contoso-chat | Ja | 1 | [028921fe3209](https://github.com/Azure-Samples/contoso-chat/tree/028921fe3209db3216075d34ced6c109de132533) |
| java-on-aca | Nei | 5 | [1d28e490dab3](https://github.com/Azure-Samples/java-on-aca/tree/1d28e490dab382de297c1e676a5142ca5bafb159) |

Arkiverte kilder forblir historiske referanser, uavhengig av om et bygg
lykkes. De fem planene nedenfor gjelder bare vedlikeholdte referanser, og gir ikke
tillatelse til kjøring i skyen eller endringer i den opprinnelige koden.

**Elleve av 20 enhetskontroller fullført:** fire containeravtrykk, to C# API-er
Release-kompileringer og fem bygg av Java-moduler/tester (sju tester bestått).
Bare Go-avtrykket brukte standard pakkebane; de tre andre vellykkede
avtrykkene brukte et eksplisitt offentlig Python-speil. Begge C# API-ene krevde det
alternative offisielle NuGet v2-endepunktet. Dette er ikke elleve beståtte ende-til-ende-applikasjonstester
eller Azure-utrullinger. Search-resultatet dekker backend-avtrykket, ikke
frontend-pakking eller utrullingshooks.

De andre **ni enhetene ble ikke fullført**. Nedlastinger av standard Python-pakker feilet på grunn av
TLS til offentlige filer; npm ga fortsatt interne installasjonsfeil eller TLS-feil
med sertifikatverifisering aktivert og TLS 1.2 valgt. En npm-avslutningskode på
null ble ikke godtatt som vellykket når nødvendige byggeverktøy manglet.
Det arkiverte Python todo API-et har også en uavhengig feil i testavhengighetene:
de oppgitte kravene utelater `httpx`, så testinnsamlingen feilet før noen
tester eller databasehandlinger ble utført.

### Eksterne enhetstester av bygg

Kildebanene nedenfor er relative til de festede offentlige repositoriene. Språk-
kommandoene ble kjørt i engangs-Linux-containere, i de oppførte katalogene;
Java-kommandoene ble kjørt fra roten av repositoriet. Avtrykksradene viser
`docker build -f Dockerfile .` fra den oppførte offentlige konteksten, med en
Docker-klientkonfigurasjon uten autentisering og uten å montere sokkelen i en
container. Ingen kode i de opprinnelige applikasjonene ble endret. Python-Dockerfile-kopieringene brukte
bare en justering av pakketransporten.
Kildenes deklarerte SDK-/base-/kjøretidsversjoner ble testet, ikke
modernisert eller sertifisert mot dette kursets gjeldende lokale utgivelsesgrunnlag.

| Enhet | Kildebane | Kommando og resultat |
|---|---|---|
| Node todo-web | `src/web` | `npm ci --include=dev`: avslutningskode 0 med intern npm-feil i avslutningsbehandleren; `npm run build`: avslutningskode 127, mangler `tsc` |
| Node todo-API | `src/api` | Samme installasjonsresultat; `npm run build`: avslutningskode 127, mangler prebuild `eslint` |
| C# SQL-API | `src/api` | `dotnet restore Todo.Api.csproj --configfile /workspace/NuGet.Config` og `dotnet build Todo.Api.csproj -c Release --no-restore`: begge avslutningskode 0, to nullbarhetsadvarsler |
| C# SQL-web | `src/web` | `npm ci --include=dev`: avslutningskode 0 med intern feil; `npm run build`: avslutningskode 127, mangler `tsc` |
| C# Function-API | `src/api` | Samme gjenoppretting med eksplisitt konfigurasjon: avslutningskode 0; `dotnet build Todo.Api.csproj -c Release -p:RestoreSources=https://www.nuget.org/api/v2/`: avslutningskode 0, inkludert gjenoppretting av genererte WorkerExtensions |
| C# Function-web | `src/web` | `npm ci --include=dev`: avslutningskode 0 med intern feil; `npm run build`: avslutningskode 127, mangler `tsc` |
| Python todo-API | `src/api` | Standard Docker-bygg: TLS-feil mot PyPI. Med speil `pip install -r requirements.txt -r requirements-test.txt`: avslutningskode 0; `pytest -s -q tests`: avslutningskode 4 under import, mangler `httpx`. Ingen vellykket avtrykksbygging med speil |
| Python todo-web | `src/web` | `npm ci --include=dev`: avslutningskode 0 med intern feil; `npm run build`: avslutningskode 127, mangler `tsc` |
| Store Node | `node-service` | Dockerfile-bygg: avslutningskode 1 ved `npm install`; ingen avtrykk |
| Store Python | `python-service` | Dockerfile-kopieringsbygg med speil: avslutningskode 0 |
| Store Go | `go-service` | Standard Dockerfile-bygg: avslutningskode 0; lokalt `GET /inventory?id=smoke` isolert fra nettverket ga forventet standardsvar |
| Kombinert AI Chat-avtrykk | `src` | Dockerfile-kopiering med speil: avslutningskode 1 ved NodeSource/APT-oppsett etter Python-avhengighetene. Separat pnpm-oppstart feilet på grunn av streng TLS; frontend-bygging ble ikke nådd |
| Kombinert AI Agents-avtrykk | `src` | Samme feil i avtrykksbyggingsfasen og pnpm-oppstarten; frontend-bygging ble ikke nådd |
| Search-backend-avtrykk | `app/backend` | Dockerfile-kopieringsbygg med speil: avslutningskode 0; frontend, tester, hooks og smoketest i skyen ble ikke kjørt |
| Contoso Chat API-avtrykk | `src/api` | Dockerfile-kopieringsbygg med speil: avslutningskode 0; ingen inferens/evaluering |
| Java API-gateway | `src/spring-petclinic-api-gateway` | `mvn -B -f src/pom.xml -pl spring-petclinic-api-gateway -am test`: avslutningskode 0, fire tester |
| Java customers | `src/spring-petclinic-customers-service` | Samme Maven-kommando med `-pl spring-petclinic-customers-service`: avslutningskode 0, én test |
| Java vets | `src/spring-petclinic-vets-service` | Samme Maven-kommando med `-pl spring-petclinic-vets-service`: avslutningskode 0, én test |
| Java visits | `src/spring-petclinic-visits-service` | Samme Maven-kommando med `-pl spring-petclinic-visits-service`: avslutningskode 0, én test |
| Java chat-agent | `src/spring-petclinic-chat-agent` | Samme Maven-kommando med `-pl spring-petclinic-chat-agent`: avslutningskode 0; ingen tester rapportert eller modell kalt |

De fem todo-frontendene/API-er som ikke kompilerte med npm, brukte
`npm ci --include=dev` med `NODE_OPTIONS=--tls-max-v1.2` og streng SSL fortsatt
aktivert. Det delte `npm install -g pnpm@10.6.0` forsøket for de to AI-
hurtigstartene avsluttet med kode 1 på grunn av et TLS-håndtrykksvarsel. Syntakskontroller og fullførte
installasjoner av avhengigheter regnes ikke som vellykkede applikasjonsbygg.

Den alternative Python-kilden ble
`https://pypi.tuna.tsinghua.edu.cn/simple`, valgt eksplisitt med
`--index-url` i rene byggarbeidsområder, aldri som en permanent vertsinnstilling.
Sertifikatverifisering forble aktivert. Et offentlig speil er en separat
beslutning om tillit til pakkeforsyningen, ikke en måte å sende private avhengigheter eller
applikasjonsdata på; bruk en kilde som er godkjent av organisasjonen for eget arbeid.

Begge C# -byggene brukte .NET 8 SDK-containere og en midlertidig `/workspace/NuGet.Config`
der pakkekildelisten bare inneholdt `https://www.nuget.org/api/v2/`.
Function-bygget oppga også denne kilden eksplisitt for gjenoppretting av genererte
WorkerExtensions. Disse midlertidige innstillingene ble ikke sendt oppstrøms.
Vellykket kompilering av arkiverte kilder er ikke en godkjenning av kjøretidsstøtte.

Ingen eksterne AZD-hooks, utrullinger i skyen, modellkall, endringer i delte databaser
eller privilegerte kjøretidstester ble utført. Java-kompilering/tester sertifiserer ikke containeravtrykkene eller
tjenestene. Go HTTP-smoketesten er den eneste eksterne smoketesten av en tjeneste
i kjøretid her; de øvrige vellykkede kontrollene er bare bygg-/tester.

### Ekstern utrullingsplan: Container Apps Store API

Bruk en ny, dedikert ressursgruppe i en separat godkjent region. Grunnoppsettet trenger
et privat register, ett Container Apps-miljø, tre tjenester, Log Analytics,
Application Insights, Cosmos DB, en database for bestillinger,/en container og Dapr-tilstand.
Cosmos-containeren har autoskalering med maksimum 4 000 RU/er. Deaktiver valgfri API
Management for den første testen i stedet for å godta standardverdien i Bicep.

Før klargjøring må brukernavnparameteren for oppstrømsregisteret/og passordparameterne avklares
sammen med den Dapr-tilstandskomponenten som bruker Cosmos-nøkkel. Foretrekk registertrekk med avgrenset administrert identitet
og støttet Dapr-tilgang til tilstand basert på Entra. Ikke skriv legitimasjon til en
parameterfil, og ikke endre den eksterne malen i det stille og kall den validert.
Denne planen krever en separat gjennomgått passordløs konfigurasjon før godkjenning.
Bygg deretter/send de tre avtrykkene til registeret, valider den gjennomgåtte malen og forhåndsvisningen,
utrull og test `/`, `/inventory?id=smoke`, og eksplisitt godkjente syntetiske
bestillingsskrivinger/og -lesinger. Behold alle ressurser til brukeren har gjennomgått dem; slett bare den nøyaktige
dedikerte ressursgruppen etter separat godkjenning av oppryddingen.

### Ekstern utrullingsplan: AI Chat-hurtigstart

Bruk en ny ressursgruppe og et nytt AI-prosjekt, ikke det beholdte kursprosjektet. Oppstrøms
grunnoppsett omfatter en AI-konto,/prosjekt og chat-utrulling, Storage, register,
overvåking, Container Apps-miljø,/app, arbeidsbelastningsidentitet og rolletilordninger.
Search er valgfritt og deaktivert som standard. Kontroller modellens oppstrøms/versjon/kapasitet
mot den gjeldende regionale katalogen i stedet for å anta at standardverdiene fortsatt er
hensiktsmessige.

Gjennomgå `preup` miljøvalideringen og `postdeploy` skriptene før kjøring
`azd up`. Bekreft region, modellkvote, tillatelser for rolletilordning og nøkkelfri tilgang for arbeidsbelastningen;
hold registrering av GenAI-innhold deaktivert. Etter validering av malen
og/forhåndsvisning og uttrykkelig godkjenning av utrulling, test UI-roten og en
syntetisk `/chat` forespørsel med fullført resultat. Behold de nye ressursene til
gjennomgang; opprydding krever godkjenning for den nøyaktige ressursgruppen, inkludert virkemåten for myk sletting.

### Ekstern utrullingsplan: AI Agents-hurtigstart

Bruk en annen ny ressursgruppe og et nytt/prosjekt i en region som er tillatt av den festede Bicep-malen
(`eastus`, `eastus2`, `swedencentral`, `westus`, eller `westus3`), i henhold til gjeldende
agent-/modelltilgjengelighet. Grunnoppsettet har en AI-konto,/prosjekt, modell,
Storage, register, overvåking, ett Container Apps-miljø,/app, arbeidsbelastnings-
identitet og rolletilordninger. Valgfri Search og embeddings er deaktivert som standard.
Innstillingene for reservemodell er ulike i parameterfilen og Bicep; avklar dem eksplisitt.

Gjennomgå alle AZD-hooks, deaktiver sporing av meldingsinnhold, valider den valgte
modellen/versjonen/SKU-en/kapasiteten, og klargjør en forhåndsvisning som bare oppretter ressurser før godkjenning.
Klargjør deretter/utrull med den gjennomgåtte `azd up` flyten, test `/`, og prøv ut
eksempelets `/agent` endepunkt med syntetiske inndata. Agent-evaluering eller
red-team-arbeidsflyter er separate, fakturerbare operasjoner, ikke automatiske smoketester.
Behold ressursene og eventuell syntetisk testtilstand til gjennomgang; opprydding
krever separat godkjenning av den nøyaktige ressursgruppen.

### Ekstern utrullingsplan: Search + OpenAI-demo

Velg først vertsmålet: den festede Bicep-malen bruker som standard App Service med en
B1-plan, til tross for omtalen av Container Apps i README-filen. Den innledende planen er én
ny B1-plan,/Web App, Basic Search, OpenAI-chat-/og embedding-utrullinger, Storage og
overvåking. La valgfri Speech, Cosmos-historikk, evaluering og skybasert inntak være
deaktivert. Velg gjeldende modellnavn, versjoner, utrullingsnavn, SKU-er og
kapasiteter eksplisitt; miljøsubstitusjonene er ikke validerte standardverdier for utrulling.

Gjennomgå AZD-hooks og indekseringsatferd, bruk bare genererte dokumenter, og bekreft
Entra-roller for appens tilgang til Search,/OpenAI og/Storage. Etter regionale kontroller,
validering,/forhåndsvisning og godkjenning av utrulling, kjør den gjennomgåtte `azd up`, verifiser
`/`, og kontroller et syntetisk `/chat` svar med forventede kildehenvisninger. Legg aldri
private dokumenter i katalogen for eksempeldata. Search kan medføre kostnader selv
etter en avbrutt utrulling. Behold den dedikerte ressursgruppen for gjennomgang, og
be senere om godkjenning av opprydding med nøyaktig omfang.

### Ekstern utrullingsplan: Java på Container Apps

Bruk en ny, dedikert ressursgruppe i en region som er tillatt oppstrøms. Grunnoppsettet har et
register, identiteter, VNet-/undernett, Container Apps-miljø, tre administrerte Java-
komponenter, fem apptjenester, MySQL Flexible Server-/database, overvåking og
OpenAI. Standardverdiene for databasen er Burstable B1ms, 20 GB, sju dagers sikkerhetskopi og ingen HA.
Gjennomgå den eldre standardverdien for embeddings og daterte avtrykk mot gjeldende livssyklus-
og avtrykksstøtte før du velger en utrullingskonfigurasjon.

Avklar først et annet avvik: parameterne velger daterte, forhåndsbygde MCR-
avtrykk, mens `azure.yaml` beskriver kildebygg og den egendefinerte `up` arbeidsflyten
klargjør bare ressursene. Velg eksplisitt mellom forhåndsbygde avtrykk og avtrykk bygget fra kildekode; ingen av
alternativene er sertifisert av et Maven-bygg. Avklar også oppstarten med administratorpassord
og den omfattende brannmurregelen for Azure-tjenester til databasen før godkjenning.
Foretrekk databasetilgang uten passord/for oppstart der det støttes; ingen passord
fil eller kommando på kommandolinjen som inneholder hemmeligheter, er godkjent i denne planen. Etter disse
beslutningene skal du gjennomgå hooks, validere/forhåndsvisningen, distribuere den valgte bildebanevarianten og
teste gatewayen samt Petclinic-rutene med skrivebeskyttet tilgang. Et syntetisk kall fra en chat-agent er
en separat modellkontroll. Behold alt for gjennomgang; senere opprydding må være
begrenset til den spesifikt godkjente gruppen, ikke gjenbrukte eksterne ressurser.

## Dokumentasjon og dekningsgrenser

Den eksisterende enhetstestsuiten for lenkekontroll består, og den strenge MkDocs-workshopbyggingen
består etter at `requirements-dev.txt` ble gjenopprettet i et isolert miljø.
Den endelige offline-kontrollen av engelsk rapporterer **67 filer, 725 lokale lenker, null feil**;
De 272 eksterne URL-ene er registrert, ikke hentet.

De engelske kapitlene inneholder deler av Bicep-,/YAML-/og Python-integrasjonssnutter samt manuelle
kommandoer og eksterne maler som vedlikeholdes uavhengig. De er **ikke alle
selvstendige, kjørbare applikasjoner**. Ikke kjør hver innrammede kodeblokk som et skript
eller beskriv eksterne prosjekter som verifisert av disse lokale testene. Eksisterende, daterte
novembergjennomganger er historisk dokumentasjon, ikke tester som nylig ble kjørt i desember.

Den innledende revisjonens oversikt over kodeblokker i rotens README, de engelske kapitlene,
ressursene og workshopen fant **42 Python-blokker**, som alle kan parses av Python 3.13s
`ast.parse`. Dette kontrollerer
bare syntaks, ikke importer, tjenestekompatibilitet, manglende omkringliggende applikasjonskode, legitimasjon eller kjøretidsatferd. Den samme oversikten omfatter 105 Bicep-
fragmenter, 59 YAML-blokker og 474 rene Bash-blokker; de ble ikke kjørt i stor skala.
Bash-oppsettskriptene
for retail og PowerShell-oppsettskriptet består syntakskontrollene./Den innledende revisjonen bygde ikke dev-container-imaget
med alle funksjonene fra ende til annen;/oppfølgingsresultatene skiller mellom en image-bygging, fungerende verktøy og kjøring
etter opprettelse.
Genererte

og `translations/` redigeres ikke. `translated_images/` Ingen aktive legitimasjonsopplysninger, miljøutskrifter, kontokjennetegn eller tilkoblingsstrenger
hører hjemme i denne valideringsrapporten.
Alle de ti eksterne repositoriene som lenkes fra eksempeleksemplene, er tilgjengelige. Fem er

arkivert: de fire
lenkene og `todo-*` . De omtales nå uttrykkelig som `contoso-chat`historiske referanser; hurtigstarten i rotkatalogen bruker det vedlikeholdte lokale Flask-API-et.
Byggingsdokumentasjonen som er festet til en bestemt versjon ovenfor, viser ikke at de fem vedlikeholdte
eksterne applikasjonene kan distribueres eller kjøres fra ende til annen.
.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->