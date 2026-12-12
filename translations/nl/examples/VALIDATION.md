# Voorbeeld van een validatierecord

Beoordelingsdatum: **10 december 2026**. Dit record maakt onderscheid tussen uitvoerbare lokale
applicaties, infrastructuurscaffolds, illustratieve lesfragmenten en
externe projecten. Een geslaagde build of gemockte test bewijst geen succesvolle implementatie.

## Plan- en releasebasislijn

1. Controleer openbare releasemetadata en ondersteunde runtime/levenscyclusmodellen.
2. Werk de vier lokale applicaties en retailinfrastructuur waar nodig bij.
3. Voer gerichte applicatietests, containerbuilds, infrastructuurvalidatie,
   controles van Engelse links en de strikte workshopbuild uit.
4. Voer geïsoleerde Azure-tests uit waar verificatie, regionale quota en netwerk
   toegang dit toelaten; leg belemmeringen expliciet vast.
5. Controleer vóór het indienen van de pull request de diff op inloggegevens.

De huidige stabiele azd-release is
[1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
De dev-container legt deze kernversie van de CLI vast; de `azd:0` featuretag is een
afzonderlijke versie. De minimale kernversie voor de Foundry-bundel, **1.37.0**, blijft
een minimum, en is geen bewering dat dit de nieuwste release is.

Release 1.40.2 behoudt aanhalingstekens, backslashes en nieuwe regels tijdens Bicep-/Terraform
omgevingsvervanging. Voer `azd pipeline config` uit voor bestaande pipelines
en controleer de opnieuw gegenereerde variabeleafhandeling. Ondersteuning voor extensieproviders in
`azd infra generate` is **in preview**, en geen vereiste voor deze voorbeelden.

| Afhankelijkheid | Gecontroleerde huidige release | Upstreambron |
|---|---|---|
| Python | 3.15.3 in geteste applicatie-images | [Python-downloads](https://www.python.org/downloads/) |
| Node.js | 26 LTS | [Node.js-releases](https://nodejs.org/en/about/previous-releases) |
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

Registrymetadata bewijst niet dat een installatie is geslaagd. De eerste installatie van afhankelijkheden gebruikte
een index waarin recente OpenAI-versies ontbraken. Openbare PyPI vermeldde 3.66.0, maar het wielbestand
metagegevens-/download-eindpunt mislukte met een TLS-handshake vanaf de validatiehost.
Dezelfde **officiële GitHub-releasetag 3.66.0** is wel succesvol geïnstalleerd en heeft
`pip check`zes gemockte regressietests en live inference doorstaan. Er zijn geen certificaatcontroles
uitgeschakeld. De standaardinstallatieroute via PyPI blijft afhankelijk van de
toegang van je netwerk tot de CDN voor pakketten.

## Matrix van applicaties en infrastructuur

| Voorbeeld | Scope | Validatiestatus |
|---|---|---|
| [Flask API](../../../examples/container-app/simple-flask-api) | CRUD-applicatie in het geheugen | Python 3.15 AMD64-image, gerichte CRUD-regressietests, echte lokale en geïmplementeerde CRUD-HTTP, consistentie van afhankelijkheden, Bicep, azd-preview en volledige Azure-implementatie geslaagd |
| [Microservices](../../../examples/container-app/microservices) | Gateway en alleen-lezen product-API | Node 26/Python 3.15-images, gerichte regressietests, echte HTTP-/foutherstel, Bicep, Azure-previews/implementaties, daadwerkelijke invoer van serververzoeken en drie gecorreleerde bewerkingen tussen services geslaagd |
| [Database](../../../examples/database-app) | Flask, ODBC, Azure SQL, App Service | 26 containerregressietests, native ODBC 18, Gunicorn zonder root, Bicep-/schema, Azure-preview en implementatie in West US 3 geslaagd. Twee bootstrapruns, verificatie via een nieuwe verbinding van vijf opgeslagen producten en de juiste SQL-identiteit, en daadwerkelijke HTTP-lezingen met beheerde identiteit geslaagd |
| [Chat](../../../examples/azure-openai-chat) | Lokale CLI, Foundry-project zonder wachtwoord/model | Zes regressietests, consistentie van afhankelijkheden, Bicep, Azure-sjabloonvalidatie, azd 1.40.2-preview/pakket/provisioning, live inference en gespreksgeschiedenis geslaagd |
| [Retail](../../../examples/retail-multiagent-arm-template) | Infrastructuur en hello-world-placeholders | Standaard/implementatie in één regio, West US 3, en beide HTTP-controles van placeholders geslaagd. Vervolg: 11 regressietests voor de privacy van model/antwoord/en daadwerkelijke voorraad-/embedding-inference geslaagd; volledige provisioning voor meerdere regio's blijft geblokkeerd, zoals hieronder beschreven |

De standaardwaarde voor chat `gpt-6.1-sol` (`2026-09-29`) en de standaardwaarde voor retailvoorraad
`gpt-5.4-mini` (`2026-03-17`) werden vermeld als `GenerallyAvailable` in de catalogus voor East US 2. Retail-embeddings gebruiken
versie `text-embedding-3-small` en niet het verouderde `1`Ada-embeddingmodel. Dit is een gedateerde waarneming, geen belofte van beschikbaarheid
in elke regio of elk abonnement. Controleer elke regio afzonderlijk en sluit
verouderde
buiten gebruik gestelde versies uit vóór provisioning./buiten gebruik gestelde versies uit vóór provisioning.

Het nieuwe toegewezen Foundry-account/project/model is succesvol geprovisioneerd. De daadwerkelijke
v1-inference zonder wachtwoord retourneerde het gevraagde woord met 31 gerapporteerde tokens;
een tweede verzoek gebruikte de eerdere gesprekscontext correct. Het account meldt
`disableLocalAuth: true`. Er is geen API-sleutel opgehaald of opgeslagen.

De retailtest laat zien waarom een geslaagde ARM-validatie en modelquota geen
capaciteitsreserveringen zijn: Search in East US 2 retourneerde `InsufficientResourcesAvailable`.
De mislukte bewerking is onderzocht. Met expliciete toestemming van de gebruiker is een afzonderlijke
standaardtest in één regio, West US 3,/vervolgens succesvol geprovisioneerd. De placeholder-eindpunten van beide tests
zijn gecontroleerd en de Search-resource van de volledige nieuwe poging
meldde een geslaagde provisioning van de standaardlaag. Die eerste tests hebben
geen provisioning in meerdere regio's, voorraad-/embedding-inference of een werkende
agentapplicatie gevalideerd. De onderstaande vervolgtest voegt daadwerkelijke voorraad- en embeddingaanroepen toe,
maar beweert niet dat er een werkende agentapplicatie is.

De volledige standaardcontrole voor modellen bracht ook echte configuratiefouten aan het licht: het huidige
voorraadmodel ontbrak in West US 2 en de geselecteerde regionale embedding-SKU
ontbrak in France Central. De standaardwaarden gebruiken nu West US 3 voor voorraad en
`GlobalStandard` voor embeddings. Alle vier standaardmodel-/versie-,/SKU- en geaggregeerde quota-
controles slagen voor de drie geconfigureerde regio's. Wereldwijde verwerking betekent niet
dat gegevens in de regio van het account blijven.

De telemetrie-update verandert het gedrag en is niet alleen een upgrade van afhankelijkheden: SDK's moeten starten
voordat hun webframeworks worden geïmporteerd. De transitieve OpenTelemetry-grafiek van Node
vereiste ook de gedocumenteerde, compatibele API-/exporteroverschrijvingen; zonder nadenken versies van verschillende providers mengen leverde
no-op-tracering op. Echte regressietests van de SDK-spanwijdte dekken dit nu, en opnieuw gebouwde Azure-images hebben server-spans van beide services uitgezonden met gedeelde
bewerkings-ID's. Het eenvoudige Flask-voorbeeld schrijft alleen naar stdout; een Insights-resource
instrumenteert die applicatie niet automatisch.
De SQL-cloudtest bracht twee fouten aan het licht die bij gemockte lezingen niet zichtbaar waren. De

databasegebruiker moet worden gekoppeld aan de
client-ID **van de beheerde identiteit**, en de ODBC-
verbinding moet één transactie beheren met een expliciete commit. Een geneste
`BEGIN TRANSACTION` bewerking registreerde eerder succes zonder het schema,
de seed-rijen of de gebruiker op te slaan. Statusbewuste regressietests dekken nu commit en rollback.
De opnieuw gebouwde image voltooide de bootstrap tweemaal; een nieuwe beheerdersverbinding
verifieerde vervolgens exact vijf opgeslagen rijen en de SQL-gebruiker met de client-ID. De
beheerde identiteit van de geïmplementeerde app retourneerde de verwachte statusreactie, vijf
producten met exacte JSON-velden en prijzen, het overeenkomende productdetail en een
juiste 404 voor een ontbrekend product. Alleen SQL Entra-verificatie is ingeschakeld en
verificatie met registerbeheerder is uitgeschakeld.

De eerste SQL-regio retourneerde `ProvisioningDisabled`; een expliciet goedgekeurde
nieuwe poging in West US 3 is geslaagd. Het HTTPS-proxyadres van de validatiehost
verschilde ook van het SQL-verbindingsadres. Alleen het exacte clientadres dat door SQL
werd waargenomen, werd toegestaan voor de bootstrap; er zijn geen tokens, adressen of onbewerkte verbindingsfouten
gepubliceerd.

De toegewezen Foundry-resources blijven op verzoek van de gebruiker behouden en
kunnen kosten blijven veroorzaken. Het opschonen van alle zes andere testresourcegroepen is
goedgekeurd en in gang gezet. Er is nu bevestigd dat alle zes oorspronkelijke tijdelijke groepen
afwezig zijn, waaronder de eerder nog aanwezige microservicesgroep. De vervolg-
retailresources werden aanvankelijk bewaard voor beoordeling; de afzonderlijk goedgekeurde
opruiming daarvan is nu voltooid en de afwezigheid van de groep is gecontroleerd. De ongebruikte
fallbackgroep is eveneens als afwezig bevestigd. De toegewezen Foundry-resources voor chat
blijven behouden. Er zijn geen niet-gerelateerde resourcegroepen aangepakt.

## Vervolgdekking en veilige implementatieplannen

De vervolgtest gebruikt gegenereerde testtekst en openbare, schone broncode, geen privé-
applicatiegegevens. Openbaar bewijs omvat pakketversies, openbare commit-ID's,
controles en resultaten; het sluit inloggegevens, privé-eindpunten, account- en
resource-ID's, onbewerkte omgevingsdumps, modeltekst en vectorwaarden uit.

Builds en lokale tests staan los van cloudimplementatie. De vijf externe
implementatieplannen hieronder zijn **niet uitgevoerd of goedgekeurd voor provisioning**; en elk
vereist nieuwe controles van servicebeschikbaarheid, quota, machtigingen en privacy.

### Daadwerkelijke aanroepen voor retailvoorraad en embeddings

Bij een geïsoleerde poging voor meerdere regio's is een voorraadimplementatie gemaakt in West US 3
en een embeddingimplementatie in France Central. Het voorraadmodel beantwoordde correct
een verzonnen vraag over een product-/SKU met een voltooid antwoord en positief
tokengebruik. Het embeddingmodel retourneerde twee uniek geïndexeerde, eindige, niet-nul
vectoren van **1.536 dimensies**, met positief gebruik. Beide aanroepen gebruikten kortlevende
Entra-tokens in het procesgeheugen; er is geen API-sleutel opgehaald.

De standaardscaffold in East US 2 ondervond nog steeds een Search-capaciteitsfout na
geslaagde ARM-validatie en een preview met alleen create-bewerkingen. Een expliciet goedgekeurde
fallback naar West US 3 werd vervolgens geblokkeerd door een provisioningbeperking aan de servicezijde;
er is geen fallbackgroep aangemaakt. Verdere provisioningpogingen zijn gestopt. Azure-
ondersteuning moet die beperking oplossen; andere identiteiten, regio's of API's gebruiken is
geen workaround.

Op verzoek van de gebruiker zijn beide oorspronkelijke ARM-orchestraties geannuleerd en
als geannuleerd bevestigd `Canceled`. Voltooide vervolgresources zijn aanvankelijk behouden
voor beoordeling. De gebruiker heeft daarna alleen het verwijderen goedgekeurd van de resterende
retailvalidatiegroep en de toegewezen Foundry-groep voor chat uitdrukkelijk behouden.
De verwijdering van de retailgroep is voltooid en een daaropvolgende expliciete controle bevestigt
dat de groep afwezig is. De behouden Foundry-groep bestaat nog; ook is gecontroleerd dat alle zes oorspronkelijke
tijdelijke groepen en de ongebruikte fallbackgroep afwezig zijn.
De laatste controle was alleen-lezen: er is geen verwijdering opnieuw ingediend, er zijn geen soft-deleted items
definitief verwijderd en er is geen aanvullende provisioning geprobeerd. Behouden Foundry-
resources kunnen nog steeds kosten veroorzaken; factureringsgegevens voor verwijderde resources kunnen achterlopen.

Nieuwe primaire/aanmaak van graderaccounts en een volledige scaffold voor meerdere regio's blijven
**niet gecertificeerd**. De behouden Foundry-implementatie voor chat is niet aangepakt.

De herbruikbare [synthetische smokechecker](../../../examples/retail-multiagent-arm-template/verify_inference.py)
vereist alle vier implementaties en faalt als er een ontbreekt. De controles voor de respons,
de embeddingvorm, HTTPS-bestemming, weigering van omleidingen en het redigeren van fouten
vallen onder de retailtestsuite. Een geslaagd HTTP-verzoek zonder de verwachte voltooide
tekst, positief gebruik of de vereiste vectorvorm geldt niet als geslaagd.

### Volledige build van de dev-containerimage

De volledige features-image wordt succesvol gebouwd op **Python 3.15 Bookworm**. De
Trixie-poging bracht twee configuratiefouten aan het licht: de Docker-feature vereiste de
selectie van Docker CE (`moby: false`), en het Azure CLI-pakket van de distributie had
defecte `monitor` - en `rdbms` imports. Bookworm installeert de Azure CLI van Microsoft
in zijn eigen Python-omgeving; de CLI en de applicatie hoeven niet
dezelfde interpreterversie te gebruiken. De installatie van optionele Node-pakketten is ook
aangepast om een onnodige, falende route naar het npm-register te vermijden.

De voltooide image is
`sha256:903a6ae5a5f692894b1ff01ba1e3997f7fb2632aea9f5402eee15a22ef290a8b`.
Deze meldt applicatie-Python **3.15.2**, Azure CLI **2.94.1**, en de
meegeleverde Python van de CLI **3.14.10**. De Python-patchversie van de dev-containerimage verschilt van
de afzonderlijk geteste applicatie-images met Python 3.15.3; een overeenkomende tag voor de hoofd- en subversie
betekent niet dat de patchrelease identiek is.

De **standaardopdracht na het aanmaken blijft mislukken door de TLS-handshake met de openbare PyPI-bestandshost op dit validatienetwerk
Met een expliciet geselecteerde,**. op certificaten gecontroleerde openbare mirror slagen de opdracht na het aanmaken en de strikte compilatie van de workshop.
In die run slagen ook
, MySQL-help en de daadwerkelijke Bicep-compilatie `az monitor --help`De mirror is optioneel en niet opgenomen in de standaardconfiguratie; zie
de
handleiding voor de dev-container [Er is geen certificaatverificatie uitgeschakeld.](../docs/chapter-01-foundation/dev-containers.md).
De builds gebruikten een geëxporteerde openbare checkout zonder Git-

cloudstatus, gebruikersprofielen,/SSH-agents, registerverificatie, privé-omgevingsbestanden of een gekoppelde
Docker-socket van de host. Er is geen geprivilegieerde container uitgevoerd. De installatie van de Docker-feature
en clienthulpmiddelen is getest; het gedrag van een geprivilegieerde Docker-in-Docker-daemon en
de interactieve opstart van VS Code
Codespaces worden/niet **gecertificeerd door deze controles.** Vastgezette externe bronversies en validatiescope

### De externe vervolgtest gebruikt deze exacte openbare commits, geen veranderlijke branch.

De externe vervolgtest gebruikt deze exacte openbare commits, geen veranderlijke branch.
De noemer is **20 implementeerbare applicatie-eenheden**: afzonderlijk gedeclareerde
services tellen afzonderlijk mee, terwijl een gecombineerde API-/frontendimage één keer meetelt.
Broncompilatie, het maken van containerimages, lokale HTTP-smoketests en Azure-
implementaties zijn verschillende bewijsniveaus; geen ervan vervangt het volgende.

| Externe repository | Gearchiveerd | Eenheden | Vastgelegde openbare commit |
|---|---|---:|---|
| todo-nodejs-mongo | Ja | 2 | [16695b06631a](https://github.com/Azure-Samples/todo-nodejs-mongo/tree/16695b06631a166eb5dc90ea2f0d52b917578013) |
| todo-csharp-sql | Ja | 2 | [e75277cfae02](https://github.com/Azure-Samples/todo-csharp-sql/tree/e75277cfae02bcae40b6d92d7c3e409163aeef4e) |
| todo-csharp-sql-swa-func | Ja | 2 | [1819829b1ca8](https://github.com/Azure-Samples/todo-csharp-sql-swa-func/tree/1819829b1ca8ee89c3e531d51b2f25d130fbd592) |
| todo-python-mongo-swa-func | Ja | 2 | [693242134bb8](https://github.com/Azure-Samples/todo-python-mongo-swa-func/tree/693242134bb817a92fceacfd9866400f62843142) |
| container-apps-store-api-microservice | Nee | 3 | [ac6a0a4f8ba9](https://github.com/Azure-Samples/container-apps-store-api-microservice/tree/ac6a0a4f8ba9da0a089babf116ecbf41554c1ae7) |
| get-started-with-ai-chat | Nee | 1 | [c7db5d671c90](https://github.com/Azure-Samples/get-started-with-ai-chat/tree/c7db5d671c90e6a8ba8b6441697a48dc15023e99) |
| get-started-with-ai-agents | Nee | 1 | [abf8f3dabb2c](https://github.com/Azure-Samples/get-started-with-ai-agents/tree/abf8f3dabb2c30c004e9851dde0dc10f98aee6b3) |
| azure-search-openai-demo | Nee | 1 | [6ea003962ea1](https://github.com/Azure-Samples/azure-search-openai-demo/tree/6ea003962ea1bd3569eaf0c7d78bc5a111da9219) |
| contoso-chat | Ja | 1 | [028921fe3209](https://github.com/Azure-Samples/contoso-chat/tree/028921fe3209db3216075d34ced6c109de132533) |
| java-on-aca | Nee | 5 | [1d28e490dab3](https://github.com/Azure-Samples/java-on-aca/tree/1d28e490dab382de297c1e676a5142ca5bafb159) |

Gearchiveerde bronnen blijven historische referenties, ongeacht of een build
slaagt. De vijf onderstaande plannen gelden alleen voor onderhouden referenties en
geven geen toestemming voor clouduitvoering of wijzigingen in de upstream-code.

**Elf van de 20 controles op eenheidsniveau voltooid:** vier containerimages, twee C# API's
Releasecompilaties en vijf Java-modulebuilds/tests (zeven tests geslaagd).
Alleen de Go-image gebruikte het standaardpakketpad; de andere drie geslaagde
images gebruikten een expliciete openbare Python-mirror. Beide C# API's vereisten het
alternatieve officiële NuGet v2-eindpunt. Dit zijn geen elf geslaagde end-to-end-toepassingen
of Azure-implementaties. Het Search-resultaat betreft de backendimage, niet
frontendverpakking of implementatiehooks.

De overige **negen eenheden zijn niet voltooid**. Standaard Python-downloads mislukten door
TLS-problemen met openbare bestanden; npm gaf nog steeds interne installatiefouten of TLS-fouten
met ingeschakelde certificaatverificatie en geselecteerde TLS 1.2. Een npm-exitcode van
nul gold niet als succes wanneer vereiste buildtools ontbraken.
De gearchiveerde Python-todo-API heeft ook een onafhankelijk probleem met testafhankelijkheden:
de gedeclareerde vereisten bevatten niet `httpx`, waardoor het verzamelen van tests mislukte voordat er tests of databaseacties plaatsvonden.
tests of databaseacties.

### Extern buildbewijs op eenheidsniveau

De onderstaande bronpaden zijn relatief aan de vastgelegde openbare repositories. Taal-
opdrachten werden uitgevoerd in tijdelijke Linux-containers, in de vermelde mappen;
Java-opdrachten werden uitgevoerd vanuit de repositoryhoofdmap. De imagerijen verwijzen naar
`docker build -f Dockerfile .` vanuit de vermelde openbare context, met een Docker-clientconfiguratie zonder verificatiegegevens en
zonder de socket ervan in een container te koppelen. De upstream-toepassingscode is niet gewijzigd. Python-Dockerfile-kopieën gebruikten
alleen een aanpassing voor pakkettransport.
alleen een aanpassing voor pakkettransport.
De gedeclareerde SDK-/basis-/runtimeversies van de externe bronnen zijn getest, niet
gemoderniseerd of gecertificeerd tegen de huidige lokale releasebasislijn van deze cursus.

| Eenheid | Bronpad | Opdracht en resultaat |
|---|---|---|
| Node-todo-web | `src/web` | `npm ci --include=dev`: exit 0 met interne npm-fout in de exit-handler; `npm run build`: exit 127, ontbreekt `tsc` |
| Node-todo-API | `src/api` | Dezelfde installatieresultaten; `npm run build`: exit 127, prebuild ontbreekt `eslint` |
| C# SQL-API | `src/api` | `dotnet restore Todo.Api.csproj --configfile /workspace/NuGet.Config` en `dotnet build Todo.Api.csproj -c Release --no-restore`: beide exit 0, twee waarschuwingen over nullable |
| C# SQL-web | `src/web` | `npm ci --include=dev`: exit 0 met interne fout; `npm run build`: exit 127, ontbreekt `tsc` |
| C# Function-API | `src/api` | Herstel met dezelfde expliciete configuratie: exit 0; `dotnet build Todo.Api.csproj -c Release -p:RestoreSources=https://www.nuget.org/api/v2/`: exit 0, inclusief herstel van de gegenereerde WorkerExtensions |
| C# Function-web | `src/web` | `npm ci --include=dev`: exit 0 met interne fout; `npm run build`: exit 127, ontbreekt `tsc` |
| Python-todo-API | `src/api` | Standaard Docker-build: PyPI-TLS-fout. Met mirror ondersteunde `pip install -r requirements.txt -r requirements-test.txt`: exit 0; `pytest -s -q tests`: exit 4 tijdens import, ontbreekt `httpx`. Geen geslaagde imagebuild met mirror |
| Python-todo-web | `src/web` | `npm ci --include=dev`: exit 0 met interne fout; `npm run build`: exit 127, ontbreekt `tsc` |
| Store Node | `node-service` | Dockerfile-build: exit 1 bij `npm install`; geen image |
| Store Python | `python-service` | Dockerfile-kopieerbuild met mirror: exit 0 |
| Store Go | `go-service` | Standaard Dockerfile-build: exit 0; lokaal geïsoleerd van het netwerk `GET /inventory?id=smoke` gaf het verwachte standaardantwoord |
| Gecombineerde AI Chat-image | `src` | Dockerfile-kopie met mirror: exit 1 bij NodeSource/APT-installatie na Python-afhankelijkheden. Afzonderlijke pnpm-bootstrap mislukte door strikte TLS; frontendbuild niet bereikt |
| Gecombineerde AI Agents-image | `src` | Dezelfde imagebuildfase en pnpm-bootstrapfouten; frontendbuild niet bereikt |
| Search-backendimage | `app/backend` | Dockerfile-kopiebuild met mirror: exit 0; frontend, tests, hooks en cloudsmoke niet uitgevoerd |
| Contoso Chat API-image | `src/api` | Dockerfile-kopiebuild met mirror: exit 0; geen inferentie/evaluatie |
| Java-API-gateway | `src/spring-petclinic-api-gateway` | `mvn -B -f src/pom.xml -pl spring-petclinic-api-gateway -am test`: exit 0, vier tests |
| Java-klanten | `src/spring-petclinic-customers-service` | Zelfde Maven-opdracht met `-pl spring-petclinic-customers-service`: exit 0, één test |
| Java-dierenartsen | `src/spring-petclinic-vets-service` | Zelfde Maven-opdracht met `-pl spring-petclinic-vets-service`: exit 0, één test |
| Java-bezoeken | `src/spring-petclinic-visits-service` | Zelfde Maven-opdracht met `-pl spring-petclinic-visits-service`: exit 0, één test |
| Java-chat-agent | `src/spring-petclinic-chat-agent` | Zelfde Maven-opdracht met `-pl spring-petclinic-chat-agent`: exit 0; geen tests gerapporteerd of model aangeroepen |

De vijf todo-frontends/API's waarbij npm-compilatie mislukte, gebruikten
`npm ci --include=dev` met `NODE_OPTIONS=--tls-max-v1.2` en strikte SSL nog steeds
ingeschakeld. De gedeelde `npm install -g pnpm@10.6.0` poging voor de twee AI-
quickstarts eindigde met exit 1 door een TLS-handshakewaarschuwing. Syntaxiscontroles en voltooide
installaties van afhankelijkheden tellen niet als geslaagde applicatiebuilds.

De alternatieve Python-bron was
`https://pypi.tuna.tsinghua.edu.cn/simple`, expliciet geselecteerd met
`--index-url` in schone buildwerkruimten, nooit als permanente hostinstelling.
Certificaatverificatie bleef ingeschakeld. Een openbare mirror is een afzonderlijke
vertrouwensbeslissing voor pakketbronnen, geen manier om privéafhankelijkheden of
toepassingsgegevens te verzenden; gebruik voor eigen werk een door de organisatie goedgekeurde bron.

Beide C# builds gebruikten .NET 8 SDK-containers en een tijdelijke `/workspace/NuGet.Config`
met een lijst pakketbronnen die alleen `https://www.nuget.org/api/v2/`.
De Function-build gaf die bron ook expliciet op voor het herstel van de gegenereerde
WorkerExtensions. Deze tijdelijke instellingen zijn niet upstream vastgelegd.
Geslaagde compilatie van gearchiveerde bronnen houdt geen goedkeuring van runtimeondersteuning in.

Er zijn geen externe AZD-hooks, cloudimplementaties, modelaanroepen, gedeelde-databasemutaties
of bevoorrechte runtimetests uitgevoerd. De Java-compilatie/tests certificeren de
containerimages of services niet. De Go HTTP-smoketest is hier de enige externe servicetest tijdens runtime; de overige geslaagde controles zijn uitsluitend builds
en tests./en tests.

### Extern implementatieplan: Container Apps Store API

Gebruik een nieuwe, afzonderlijke resourcegroep in een apart goedgekeurde regio. De basis vereist
een privéregister, één Container Apps-omgeving, drie services, Log Analytics,
Application Insights, Cosmos DB, een ordersdatabase/container en Dapr-status.
De Cosmos-container heeft een maximale autoschaalcapaciteit van 4.000 RU/s. Schakel optioneel API
Management uit voor de eerste test, in plaats van de standaardwaarde in Bicep te accepteren.

Los vóór het inrichten de upstream-registergebruikersnaam en/wachtwoordparameters op
en de Dapr-statuscomponent die op Cosmos-sleutels is gebaseerd. Geef de voorkeur aan registerpulls met een beperkte, beheerde identiteit en ondersteunde Dapr-statusautorisatie op basis van Entra. Schrijf geen referenties naar een
parameterbestand en wijzig de externe sjabloon niet stilzwijgend om die vervolgens gevalideerd te noemen.
parameterbestand en wijzig de externe sjabloon niet stilzwijgend om die vervolgens gevalideerd te noemen.
Dit plan vereist een afzonderlijk beoordeelde wachtwoordloze configuratie voordat het kan worden goedgekeurd.
Bouw vervolgens/en push de drie images, valideer de beoordeelde sjabloon en preview,
implementeer en test `/`, `/inventory?id=smoke`, en voer expliciet goedgekeurde synthetische
bestellingen in/en lees ze uit. Houd alle resources beschikbaar tot de gebruikersbeoordeling; verwijder alleen de exacte
afzonderlijke resourcegroep nadat afzonderlijke goedkeuring voor opschoning is verkregen.

### Extern implementatieplan: AI Chat-quickstart

Gebruik een nieuwe resourcegroep en een nieuw AI-project, niet het behouden cursusproject. De upstream-
basis omvat een AI-account, een/project en chatimplementatie, Storage, een register,
monitoring en een Container Apps-omgeving/app, workloadidentiteit en roltoewijzingen.
Search is optioneel en staat standaard uit. Controleer de upstream-model-/versie/capaciteit
aan de hand van de huidige regionale catalogus in plaats van aan te nemen dat de standaardinstellingen nog steeds
geschikt zijn.

Controleer de `preup` omgevingsvalidatie- en `postdeploy` scripts voordat je ze uitvoert
`azd up`. Bevestig de regio, modelquota, machtigingen voor roltoewijzingen en
sleutelloze toegang voor workloads; houd registratie van GenAI-inhoud uitgeschakeld. Na sjabloon-
validatie/preview en expliciete goedkeuring voor implementatie test je de UI-root en een
synthetisch `/chat` verzoek met voltooide uitvoer. Houd de nieuwe resources beschikbaar tot de
beoordeling; opschoning vereist goedkeuring voor de exacte resourcegroep, inclusief gedrag bij voorlopig verwijderen.

### Extern implementatieplan: AI Agents-quickstart

Gebruik een andere nieuwe resourcegroep en een/project in een regio die is toegestaan door de vastgelegde Bicep
(`eastus`, `eastus2`, `swedencentral`, `westus`, of `westus3`), afhankelijk van de huidige
agent-/modelbeschikbaarheid. De basis bevat een AI-account, een/project en model,
Storage, een register, monitoring en één Container Apps-omgeving/app, workload-
identiteit en roltoewijzingen. Optionele Search en embeddings staan standaard uit.
De modelinstellingen voor parameterbestanden en de Bicep-terugvalinstellingen verschillen; los dit expliciet op.

Controleer alle AZD-hooks, schakel tracering van berichtinhoud uit, valideer het gekozen
model/versie/SKU/capaciteit en bereid vóór goedkeuring een preview voor die alleen resources aanmaakt.
Richt vervolgens in/en implementeer met de beoordeelde `azd up` stroom, test `/`, en voer
het voorbeeld- `/agent` eindpunt uit met synthetische invoer. Evaluatie van agents of
red-teamworkflows zijn afzonderlijke, factureerbare bewerkingen en geen automatische smoketests.
Houd resources en eventuele synthetische teststatus beschikbaar tot de beoordeling; voor opschoning
is afzonderlijke autorisatie voor de exacte resourcegroep vereist.

### Extern implementatieplan: Search + OpenAI-demo

Kies eerst het hostingdoel: de vastgelegde Bicep-standaardinstellingen gebruiken App Service met een
B1-plan, ondanks de verwijzing naar Container Apps in de README. Het eerste plan omvat één
nieuw B1-plan,/Web App, Basic Search, OpenAI-chat-/en embeddingimplementaties, Storage en
monitoring. Houd optionele Speech, Cosmos-geschiedenis, evaluatie en cloudopname uitgeschakeld.
Selecteer expliciet actuele modelnamen, versies, implementatienamen, SKU's en
capaciteiten; de omgevingsvervangingen zijn geen gevalideerde standaardinstellingen voor implementatie.

Controleer AZD-hooks en indexeringsgedrag, gebruik alleen gegenereerde documenten en bevestig
Entra-rollen voor de Search-/OpenAI- en/Storage-toegang van de app. Voer na regionale controles
validatie,/preview en goedkeuring voor implementatie uit, start de beoordeelde `azd up`en verifieer
`/`, en controleer een synthetisch `/chat` antwoord met verwachte citaten. Plaats nooit
privédocumenten in de map met seedgegevens. Search kan kosten veroorzaken, zelfs
na een onderbroken implementatie. Houd de afzonderlijke resourcegroep beschikbaar voor beoordeling en
vraag later goedkeuring voor opschoning op exact bereik aan.

### Extern implementatieplan: Java op Container Apps

Gebruik een nieuwe, afzonderlijke resourcegroep in een door upstream toegestane regio. De basis omvat een
register, identiteiten, VNet-/subnet, Container Apps-omgeving, drie beheerde Java-
componenten, vijf appservices, MySQL Flexible Server-/database, monitoring en
OpenAI. De standaarddatabase-instellingen zijn Burstable B1ms, 20 GB, een back-uptermijn van zeven dagen en geen HA.
Controleer de verouderde standaardinstelling voor embeddings en de gedateerde images op basis van de huidige levenscyclus
en imageondersteuning voordat je een implementatieconfiguratie kiest.

Los eerst een tweede discrepantie op: de parameters selecteren gedateerde vooraf gebouwde MCR-
images, terwijl `azure.yaml` bronbuilds beschrijft en de aangepaste `up` workflow
alleen resources inricht. Kies expliciet tussen vooraf gebouwde en vanuit broncode gebouwde images; geen van beide
routes is gecertificeerd door een Maven-build. Los ook het opstarten van het beheerderswachtwoord
en de brede firewallregel voor de database voor Azure-services op voordat je goedkeuring verleent.
Geef de voorkeur aan wachtwoordloze database/bootstraptoegang waar ondersteund; er is geen wachtwoord
bestand of opdrachtregel met geheimen is volgens dit plan toegestaan. Na deze
beslissingen, beoordeel hooks, valideer/de preview, implementeer het geselecteerde imagepad en
test de gateway en de alleen-lezenroutes van Petclinic. Een synthetische aanroep van een chatagent is
een afzonderlijke modelcontrole. Bewaar alles voor beoordeling; latere opschoning moet
beperkt blijven tot de specifiek geautoriseerde groep, niet worden uitgebreid naar hergebruikte externe resources.

## Documentatie- en dekkingsgrenzen

De bestaande unit-testsuite voor de linkchecker slaagt, en de strikte MkDocs-workshopbuild
slaagt na het herstellen van `requirements-dev.txt` in een geïsoleerde omgeving.
De laatste offlinecontrole van het Engels rapporteert **67 bestanden, 725 lokale links en nul fouten**;
de 272 externe URL's zijn geïnventariseerd, niet opgehaald.

De Engelse hoofdstukken bevatten gedeeltelijke Bicep-/YAML-/en Python-integratiefragmenten, handmatige
opdrachten en onafhankelijk onderhouden externe templates. Ze zijn **niet allemaal
zelfstandige uitvoerbare applicaties**. Voer niet elk afgebakend codeblok uit als script
en beschrijf externe projecten niet als geverifieerd door deze lokale tests. De bestaande gedateerde
beoordelingen uit november blijven historisch bewijsmateriaal en zijn geen nieuw uitgevoerde tests uit december.

De inventarisatie van codeblokken uit de initiële audit, met daarin de root-README en de Engelse hoofdstukken,
resources en workshop, vond **42 Python-blokken**, die allemaal parseerbaar waren met de
`ast.parse`. Dit controleert
alleen de syntaxis, niet de imports, compatibiliteit met services, ontbrekende omliggende applicatie
code, inloggegevens of runtimegedrag. Dezelfde inventarisatie omvat 105 Bicep-
fragmenten, 59 YAML-blokken en 474 gewone Bash-blokken; deze zijn niet massaal uitgevoerd.
De Bash-installatie-/scripts voor retail en het PowerShell-installatiescript slagen voor de syntaxiscontroles.
De initiële audit heeft de dev-containerimage niet/van begin tot eind gebouwd;
de resultaten van de vervolgcontrole maken onderscheid tussen een imagebuild en werkende tools en uitvoering
na het aanmaken.

Gegenereerde `translations/` en `translated_images/` worden niet bewerkt.
Live inloggegevens, omgevingsdumps, accountidentificaties of verbindings
strings horen niet thuis in dit validatieverslag.

Alle tien externe repositories waarnaar de voorbeeldenindex verwijst, zijn bereikbaar. Vijf zijn
gearchiveerd: de vier `todo-*` links en `contoso-chat`. Ze zijn nu expliciet aangemerkt als
historische verwijzingen; de snelle startgids in de root gebruikt de onderhouden lokale Flask-API.
Het hierboven vermelde bewijs van de vastgepinde build toont niet aan dat de vijf onderhouden
externe applicaties van begin tot eind worden geïmplementeerd of uitgevoerd.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->