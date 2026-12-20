# Valideerimise näidiskirje

Ülevaatuse kuupäev: **10. detsember 2026**. See kirje eristab käivitatavaid kohalikke
rakendusi taristu karkassidest, näitlikest õppefragmentidest ja
välisprojektidest. Edukas järk või mock-test ei tõesta juurutamist.

## Plaani ja väljalaske lähtealus

1. Kontrolli avaliku väljalaske metaandmeid ja toetatud käituskeskkonna/mudelite elutsükleid.
2. Vajaduse korral uuenda nelja kohalikku rakendust ja jaemüügi taristut.
3. Käivita rakenduste sihttestid, konteinerite järgud, taristu valideerimine,
   ingliskeelsete linkide kontroll ja range töötoa järk.
4. Tee isoleeritud Azure'i testid, kui autentimine, piirkondlik kvoot ja võrgu
   juurdepääs seda võimaldavad; dokumenteeri takistused selgesõnaliselt.
5. Enne tõmbetaotluse esitamist kontrolli muudatuste loendist mandaate.

Praegune stabiilne azd väljalase on
[1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
Arenduskonteiner lukustab selle põhikliendi versiooni; `azd:0` funktsioonisilt on
eraldi versioon. Foundry komplekti minimaalne põhiversioon, **1.37.0**, on
miinimum, mitte väide selle kohta, et tegu on uusima väljalaskega.

Väljalase 1.40.2 säilitab jutumärgid, kurakaldkriipsud ja reavahetused Bicepi/Terraformi
keskkonna asendamisel. Käivita uuesti `azd pipeline config` olemasolevate konveierite jaoks
ja vaata üle uuesti loodud muutujate käsitlemine. Laienduste pakkujate tugi
`azd infra generate` on **eelvaates**, ega ole nende näidiste puhul nõutav.

| Sõltuvus | Kontrollitud praegune väljalase | Ülesvoolu allikas |
|---|---|---|
| Python | Testitud rakenduse tõmmistes 3.15.3 | [Pythoni allalaadimised](https://www.python.org/downloads/) |
| Node.js | 26 LTS | [Node.js-i väljalasked](https://nodejs.org/en/about/previous-releases) |
| Flask | 3.1.3 | [PyPI](https://pypi.org/project/Flask/) |
| Werkzeug | 3.1.9 | [PyPI](https://pypi.org/project/Werkzeug/) |
| Gunicorn | 27.0.1 | [PyPI](https://pypi.org/project/gunicorn/) |
| pyodbc | 5.5.0 | [PyPI](https://pypi.org/project/pyodbc/) |
| OpenAI Python | 3.66.0 | [PyPI](https://pypi.org/project/openai/) |
| Azure Identity | 1.27.1 | [PyPI](https://pypi.org/project/azure-identity/) |
| Microsoft OpenTelemetry distributsioon | 1.6.0 | [PyPI](https://pypi.org/project/microsoft-opentelemetry/) |
| Express | 5.3.0 | [npm](https://www.npmjs.com/package/express) |
| Axios | 1.22.0 | [npm](https://www.npmjs.com/package/axios) |
| Application Insights Node | 3.17.1 | [npm](https://www.npmjs.com/package/applicationinsights) |

Registri metaandmed ei tõesta installimist. Esimese sõltuvuste installimise ajal kasutati
registrit, milles puudusid OpenAI uuemad versioonid. Avalikus PyPI-s oli loetletud 3.66.0, kuid selle wheel'i
metaandmete/allalaadimise lõpp-punkti TLS-käepigistus valideerimishostist nurjus.
Sama **ametlik GitHubi väljalaskesilt 3.66.0** installiti edukalt ja see läbis
`pip check`, kuus mock-regressioonitesti ja reaalajas järeldamise. Sertifikaadikontrolle
ei keelatud. Tavaline PyPI installimistee sõltub endiselt sellest, kas sinu
võrgust pääseb paketisisuedastuse CDN-i juurde.

## Rakenduste ja taristu maatriks

| Näidis | Ulatus | Valideerimise olek |
|---|---|---|
| [Flaski API](../../../examples/container-app/simple-flask-api) | Mälusisene CRUD-rakendus | Pythoni 3.15 AMD64 tõmmis, sihitud CRUD-regressioonitestid, reaalne kohalik ja juurutatud CRUD HTTP, sõltuvuste kooskõla, Bicep, azd eelvaade ja täielik Azure'i juurutus läbitud |
| [Mikroteenused](../../../examples/container-app/microservices) | Lüüs ja kirjutuskaitstud toote API | Node 26/Pythoni 3.15 tõmmised, sihitud regressioonitestid, reaalne HTTP/tõrgetest taastumine, Bicepi ja Azure'i eelvaated/juurutused, tegelike serveripäringute vastuvõtt ning kolm teenustevahelist korreleeritud toimingut läbitud |
| [Andmebaas](../../../examples/database-app) | Flask, ODBC, Azure SQL, App Service | 26 konteineri regressioonitesti, natiivne ODBC 18, mittejuurkasutaja Gunicorn, Bicepi/skeem, Azure'i eelvaade ja West US 3 juurutus läbitud. Kaks algkäivitust, viie püsivalt salvestatud toote ja õige SQL-identiteedi kontroll uue ühendusega ning tegelikud hallatud identiteediga HTTP-päringud läbitud |
| [Vestlus](../../../examples/azure-openai-chat) | Kohalik CLI, paroolita Foundry projekt/mudel | Kuus regressioonitesti, sõltuvuste kooskõla, Bicep, Azure'i malli valideerimine, azd 1.40.2 eelvaade/paketi/ettevalmistamine, reaalajas järeldamine ja vestluste ajalugu läbitud |
| [Jaemüük](../../../examples/retail-multiagent-arm-template) | Taristu ja tere-maailma kohatäited | Standardne/ühe piirkonnaga West US 3 juurutus ja mõlemad kohatäite HTTP-kontrollid läbitud. Järelkontroll: 11 mudeli/vastuse/privaatsusregressioonitesti ja tegelik laoseisu/põimitise järeldamine läbitud; täielik mitme piirkonnaga ettevalmistamine on allpool kirjeldatud viisil endiselt takistatud |

Vestluse vaikemudel `gpt-6.1-sol` (`2026-09-29`) ja jaemüügi laoseisu vaikemudel
`gpt-5.4-mini` (`2026-03-17`) olid loetletud `GenerallyAvailable` piirkonna East US 2
kataloogis. Jaemüügi põimimisel kasutatakse `text-embedding-3-small` versiooni `1`, mitte pärandmudelit
Ada. See on kindla kuupäeva tähelepanek, mitte lubadus kättesaadavuse kohta
igas piirkonnas või tellimuses. Kontrolli iga piirkonda eraldi ja välista
aegunud/versioonid enne ettevalmistamist.

Uus sihtotstarbeline Foundry konto/projekt/valmistati mudel edukalt ette. Tegelik
paroolita v1 järeldamine tagastas soovitud sõna ja teatas 31 tokenist;
teine päring kasutas õigesti eelmise vestluse konteksti. Konto teatas
`disableLocalAuth: true`. API-võtit ei hangitud ega salvestatud.

Jaemüügi test näitab, miks ARM-i valideerimise ja mudeli kvoodi edukas tulemus ei tähenda
mahu broneerimist: East US 2 Search tagastas `InsufficientResourcesAvailable`.
Nurjunud toimingut uuriti. Kasutaja selgesõnalisel nõusolekul valmistati seejärel ette eraldi
ühe piirkonnaga standardne West US 3/test. Mõlema testi
kohatäite lõpp-punkte kontrolliti ning täieliku korduskatse Searchi ressurss
teatas standardtaseme edukast ettevalmistamisest. Need esialgsed testid ei
valideerinud mitme piirkonnaga ettevalmistamist, laoseisu/põimimise järeldamist ega töötavat
agendirakendust. Allpool kirjeldatud järelkontroll lisab tegelikud laoseisu- ja põimimispäringud,
kuid ei väida, et agendirakendus töötaks.

Täielik vaikemudelite kontroll tuvastas ka tegelikud konfiguratsioonivead: praegune
laoseisumudel puudus West US 2-s ja valitud piirkondlik põimimise SKU
puudus France Centralis. Nüüd kasutavad vaikeseaded laoseisu jaoks West US 3 ja põimimiseks
`GlobalStandard` . Kõik nelja vaikemudeli/versiooni/SKU ja koondkvoodi
kontrollid läbisid kõigis kolmes konfigureeritud piirkonnas. Ülemaailmne töötlemine ei
tähenda, et andmeid hoitakse konto piirkonnas.

Telemeetria uuendus muudab käitumist, mitte üksnes ei uuenda sõltuvust: SDK-d tuleb käivitada
enne nende veebiraamistike importimist. Node'i OpenTelemetry siirdesõltuvuste graafik
vajas samuti dokumenteeritud ühilduva API/eksportija ülekirjutusi; pakkujate põlvkondade pimesi segamisel ei loodud jälgi. Reaalsed SDK jälgede regressioonitestid katavad
seda ning uuesti loodud Azure'i tõmmised väljastasid mõlema teenuse serverijäljed ühiste
toimingu-ID-dega. Lihtne Flaski näidis väljastab endiselt ainult standardväljundisse; Insightsi ressurss
ei instrumenteeri seda rakendust automaatselt.
SQL-i pilvetest tõi esile kaks viga, mida mock-päringud ei paljastanud. Andmebaasi

kasutaja tuleb siduda hallatud identiteedi
kliendi ID-ga **ning ODBC**, ühendus peab haldama ühtainust tehingut, millel on selgesõnaline commit. Pesastatud
tehing teatas varem edust, kuigi skeemi, algandmeridu ega kasutajat ei salvestatud;
`BEGIN TRANSACTION` nüüd hõlmavad olekupõhised regressioonitestid commit'i ja rollback'i.
Uuesti loodud tõmmis lõpetas algkäivituse kaks korda; seejärel kontrollis uus administraatoriühendus
täpselt viit salvestatud rida ja kliendi ID-ga SQL-kasutajat. Juurutatud rakenduse
hallatud identiteet tagastas oodatud tervisekontrolli vastuse, viis toodet täpsete JSON-väljade ja hindadega, sobiva toote üksikasja ning
õige puuduva toote 404-vastuse. SQL-i puhul on lubatud ainult Entra autentimine ja
registri administraatori autentimine on keelatud.
Esimese SQL-piirkonna päring tagastas
; selgesõnaliselt heaks kiidetud

West US 3 korduskatse õnnestus. Valideerimishosti HTTPS-puhverserveri aadress erines samuti `ProvisioningDisabled`selle SQL-ühenduse aadressist. Algkäivitamiseks lubati ainult täpselt SQL-i tuvastatud kliendi
aadressi; ühtegi tokenit, aadressi ega töötlemata ühenduse tõrget
ei avaldatud.
Sihtotstarbelised Foundry ressursid jäetakse kasutaja soovil alles ja nende eest võidakse jätkuvalt tasu võtta. Kõigi kuue muu testressursirühma kustutamine
kiideti heaks ja esitati. Nüüd on kinnitatud, et kõik kuus algset ajutist rühma puuduvad,

sealhulgas varem ootel olnud mikroteenuste rühm. Järelkontrolli
jaemüügiressursid jäeti algul ülevaatuseks alles; nende eraldi heaks kiidetud
kustutamine on nüüd lõpule viidud ja rühma puudumine kinnitatud. Kasutamata
varurühm on samuti kinnitatud puuduvaks. Vestluse sihtotstarbelised Foundry ressursid
jäetakse alles. Muid ressursirühmi ei puudutatud.
Järelkontrolli ulatus ja turvalised juurutusplaanid
Järelkontrollis kasutatakse loodud testteksti ja puhast avalikku lähtekoodi, mitte privaatseid
rakenduseandmeid. Avalikud tõendid hõlmavad paketiversioone, avalikke commit'i ID-sid,

## kontrolle ja tulemusi; need ei sisalda mandaate, privaatseid lõpp-punkte, konto- ega

ressursi identifikaatoreid, töötlemata keskkonnaväljavõtteid, mudeliteksti ega vektoriväärtusi.
Järgud ja kohalikud testid on pilve juurutamisest eraldi. Allpool esitatud viit välist
juurutusplaani
ei ole käivitatud ega juurutamiseks heaks kiidetud;

igaühe puhul tuleb värskelt kontrollida teenuse saadavust, kvooti, õigusi ja privaatsust.
Tegelikud jaemüügi laoseisu- ja põimimispäringud **Isoleeritud mitme piirkonna katsel loodi laoseisu juurutus West US 3-s**; ja põimimise juurutus France Centralis. Laoseisumudel vastas õigesti väljamõeldud toote
SKU-d puudutavale küsimusele lõpetatud vastusega ning tokenikasutus oli positiivne.

### Põimimismudel tagastas kaks kordumatult indekseeritud, lõplikku ja nullist erinevat

1 536-mõõtmelist vektorit
ning kasutus oli positiivne. Mõlemas päringus kasutati lühiajalisi
Entra tokeneid protsessimälus; API-võtit ei hangitud./Standardne East US 2 karkass põrkus endiselt Searchi mahuveaga pärast
ARM-i edukat valideerimist ja ainult loomist hõlmavat eelvaadet. Selgesõnaliselt heaks kiidetud
West US 3 varuvariant blokeeriti seejärel teenusepoolsest ettevalmistamispiirangust; **varurühma ei loodud. Edasised ettevalmistamiskatsed peatati. Azure'i**, tugi peab selle piirangu lahendama; identiteetide, piirkondade või API-de muutmine ei ole
lahendus.

Kasutaja soovil tühistati mõlemad algsed ARM-i orkestreerimised ja tühistamine kinnitati
; lõpetatud järelkontrolli ressursid jäeti esialgu ülevaatuseks alles.
Seejärel kiitis kasutaja heaks ainult allesjäänud jaemüügi valideerimisrühma kustutamise
ning jättis vestluse sihtotstarbelise Foundry rühma selgesõnaliselt alles.
Jaemüügi kustutamine viidi lõpule ning sellele järgnenud selgesõnaline olemasolu kontroll kinnitas,
et rühm puudub. Alles jäetud Foundry rühm on endiselt olemas; kontrolliti ka kõiki kuut algset

ajutist rühma ja kasutamata varurühma ning need puuduvad.
Lõplik kontroll oli kirjutuskaitstud: kustutamist uuesti ei esitatud, pehme kustutamisega üksusi `Canceled`ei tühjendatud ja täiendavat ettevalmistamist ei proovitud. Alles jäetud Foundry
ressursside eest võidakse endiselt tasu võtta; kustutatud ressursside arveldusandmete uuendamine võib viibida.
Uue esmase hindajakonto
loomine ja täielik mitme piirkonnaga karkass jäävad
sertifitseerimata
Alles jäetud vestluse Foundry juurutust ei puudutatud.
Taaskasutatav
sünteetiline suitsutestija
nõuab kõiki nelja juurutust ja ebaõnnestub, kui mõni neist puudub. Selle vastuse,

põimimise kuju, HTTPS-sihtkoha, ümbersuunamisest keeldumise ja vigade redigeerimise kontrollid/on kaetud jaemüügi testikomplektiga. HTTP edukus ilma lõpetatud oodatud
**teksti, positiivse kasutuse või nõutud vektorikujuta ei loe läbimiseks.**. Arenduskonteineri tõmmise täielik järk

Funktsioonidega tõmmis luuakse edukalt keskkonnas [Python 3.15 Bookworm](../../../examples/retail-multiagent-arm-template/verify_inference.py)
Trixie katse tõi esile kaks seadistusviga: Dockeriga seotud funktsioon nõudis
Docker CE valikut
ning distributsiooni Azure CLI paketis olid
katkised

### impordid. Bookworm paigaldab Microsofti Azure CLI

paketi eraldi Pythoni keskkonda; CLI ja rakendus ei pea kasutama **sama interpretaatori versiooni. Ka valikulise Node'i paketi paigaldamist**. muudeti, et vältida tarbetut, nurjuvat npm-registri rada.
Lõplik tõmmis
See teatab rakenduse Pythoniks (`moby: false`)Azure CLI-ks
ja CLI `monitor` pakitud Pythoniks `rdbms` Arenduskonteineri tõmmise Pythoni paikversioon erineb
eraldi testitud rakenduse tõmmiste versioonist 3.15.3; sama põhiversiooni
silt ei tähenda identset paikversiooni.
Vaikimisi

loomisjärgne käsk nurjub endiselt selle valideerimisvõrgu avaliku PyPI failihosti
`sha256:903a6ae5a5f692894b1ff01ba1e3997f7fb2632aea9f5402eee15a22ef290a8b`.
TLS-käepigistuse tõttu. **3.15.2**, Selgesõnaliselt valitud, **2.94.1**, sertifikaadiga kontrollitud avaliku peegli korral läbivad loomisjärgne käsk ja range töötoa kompileerimine
kontrollid. Selle käivituse korral **3.14.10**. , MySQL-i abiteave ja tegelik Bicepi kompileerimine
läbivad samuti kontrollid. Peegel on valikuline ega ole vaikekonfiguratsiooni sisse ehitatud; vaata
arenduskonteineri juhendit

Sertifikaadi kontrollimist ei keelatud. **Järkude jaoks kasutati eksporditud avalikku väljavõtet, milles puudusid Git
pilveolek, kasutajaprofiilid,**. SSH agendid, registri autentimine, privaatsed keskkonnafailid ja ühendatud
hosti Dockeri pesa. Privilegeeritud konteinerit ei käitatud. Dockeri funktsiooni paigaldamist
ja klienditööriistu testitakse; privilegeeritud Docker-in-Docker deemoni käitumist ning `az monitor --help`VS Code'i
Codespacesi interaktiivset käivitamist
ei ole nende kontrollidega [sertifitseeritud.](../docs/chapter-01-foundation/dev-containers.md).
Väliste lähtekoodi fikseeringute ja valideerimise ulatus

Välises järelkontrollis kasutatakse neid täpseid avalikke commit'e, mitte muutuvat haru./Builds used an exported public checkout without Git
cloud state, user profiles,
SSH agents, registry authentication, private environment files, or a mounted
host Docker socket. No privileged container was run. Docker feature installation
and client tooling are covered; privileged Docker-in-Docker daemon behavior and/VS Code **Codespaces interactive startup are** not

### External source pins and validation scope

The external follow-up uses these exact public commits, not a moving branch.
Nimetaja on **20 juurutatavat rakendusüksust**: eraldi deklareeritud
teenused loetakse eraldi, samas kui kombineeritud API-/ja kasutajaliidese pilt loetakse üheks.
Lähtekoodi kompileerimine, konteineripildi loomine, kohalik HTTP-suitsutest ja Azure'i
juurutamine on eri tõendustasemed; ükski neist ei asenda järgmist.

| Väline hoidla | Arhiveeritud | Üksusi | Kinnitatud avalik commit |
|---|---|---:|---|
| todo-nodejs-mongo | Jah | 2 | [16695b06631a](https://github.com/Azure-Samples/todo-nodejs-mongo/tree/16695b06631a166eb5dc90ea2f0d52b917578013) |
| todo-csharp-sql | Jah | 2 | [e75277cfae02](https://github.com/Azure-Samples/todo-csharp-sql/tree/e75277cfae02bcae40b6d92d7c3e409163aeef4e) |
| todo-csharp-sql-swa-func | Jah | 2 | [1819829b1ca8](https://github.com/Azure-Samples/todo-csharp-sql-swa-func/tree/1819829b1ca8ee89c3e531d51b2f25d130fbd592) |
| todo-python-mongo-swa-func | Jah | 2 | [693242134bb8](https://github.com/Azure-Samples/todo-python-mongo-swa-func/tree/693242134bb817a92fceacfd9866400f62843142) |
| container-apps-store-api-microservice | Ei | 3 | [ac6a0a4f8ba9](https://github.com/Azure-Samples/container-apps-store-api-microservice/tree/ac6a0a4f8ba9da0a089babf116ecbf41554c1ae7) |
| get-started-with-ai-chat | Ei | 1 | [c7db5d671c90](https://github.com/Azure-Samples/get-started-with-ai-chat/tree/c7db5d671c90e6a8ba8b6441697a48dc15023e99) |
| get-started-with-ai-agents | Ei | 1 | [abf8f3dabb2c](https://github.com/Azure-Samples/get-started-with-ai-agents/tree/abf8f3dabb2c30c004e9851dde0dc10f98aee6b3) |
| azure-search-openai-demo | Ei | 1 | [6ea003962ea1](https://github.com/Azure-Samples/azure-search-openai-demo/tree/6ea003962ea1bd3569eaf0c7d78bc5a111da9219) |
| contoso-chat | Jah | 1 | [028921fe3209](https://github.com/Azure-Samples/contoso-chat/tree/028921fe3209db3216075d34ced6c109de132533) |
| java-on-aca | Ei | 5 | [1d28e490dab3](https://github.com/Azure-Samples/java-on-aca/tree/1d28e490dab382de297c1e676a5142ca5bafb159) |

Arhiveeritud lähtekood jääb ajalooliseks viiteks sõltumata sellest, kas järk
õnnestub. Alltoodud viis plaani kehtivad ainult hooldatud viidete kohta ega
luba pilves käivitamist ega nende ülesvoolu koodi muutmist.

**11-st üksusetaseme kontrollist lõpetati:** neli konteineripilti, kaks C# API-t
väljalaskekomplatsiooni ja viis Java mooduli järku/testi (seitse testi läbis).
Ainult Go pilt kasutas paketi vaiketee asukohta; ülejäänud kolm edukat
pilti kasutasid selgesõnalist avalikku Pythoni peeglit. Mõlemad C# API-d vajasid
alternatiivset ametlikku NuGet v2 lõpp-punkti. Need ei ole üksteist rakenduse täielikku
ega Azure'i juurutamise läbimist. Searchi tulemus hõlmab selle taustaprogrammi pilti, mitte
kasutajaliidese pakendamist ega juurutuskonkse.

Ülejäänud **üheksat üksust ei õnnestunud lõpuni töödelda**. Pythoni vaikimisi allalaadimised nurjusid
avaliku failihoidla TLS-i tõttu; npm tekitas endiselt sisemisi installimisvigu või TLS-i tõrkeid
sertifikaadi kontrollimise lubamise ja TLS 1.2 valimise korral. npm-i väljumiskoodi
null ei loetud õnnestumiseks, kui vajalikud järgutööriistad puudusid.
Arhiveeritud Pythoni todo-API-l on ka sõltumatu testisõltuvuse viga:
selle deklareeritud sõltuvuste loendist puudub `httpx`, mistõttu testide kogumine nurjus enne mis tahes
testi või andmebaasitoimingut.

### Väline üksusetaseme järgu tõendusmaterjal

Lähtekooditeed on allpool toodud kinnitatud avalike hoidlate suhtes. Keele
käsud käivitati ühekordsetes Linuxi konteinerites loetletud kataloogides;
Java käsud käivitati hoidla juurkataloogist. Pildiridade puhul kasutati
`docker build -f Dockerfile .` loetletud avalikku konteksti ning
tühja autentimisteabega Dockeri kliendikonfiguratsiooni, ilma et selle sokkel oleks
konteinerisse ühendatud. Ülesvoolu rakenduse koodi ei muudetud. Pythoni Dockerfile'i kopeerimisel kasutati
ainult pakettide transpordi kohandust.
Väliste lähtehoidlate deklareeritud SDK/baas- ja/käitusaja versioone testiti, neid ei
uuendatud ega sertifitseeritud selle kursuse praeguse kohaliku väljalasketaseme suhtes.

| Üksus | Lähtekooditee | Käsk ja tulemus |
|---|---|---|
| Node'i todo-veebirakendus | `src/web` | `npm ci --include=dev`: väljumiskood 0, npm-i sisemine exit-handler'i viga; `npm run build`: väljumiskood 127, puudub `tsc` |
| Node'i todo-API | `src/api` | Sama installitulemus; `npm run build`: väljumiskood 127, puudub prebuild `eslint` |
| C# SQL API | `src/api` | `dotnet restore Todo.Api.csproj --configfile /workspace/NuGet.Config` ja `dotnet build Todo.Api.csproj -c Release --no-restore`: mõlemad väljumiskoodiga 0, kaks nullable-hoiatust |
| C# SQL veebirakendus | `src/web` | `npm ci --include=dev`: väljumiskood 0 sisemise veaga; `npm run build`: väljumiskood 127, puudub `tsc` |
| C# Functioni API | `src/api` | Sama selgesõnalise konfiguratsiooniga taastamine: väljumiskood 0; `dotnet build Todo.Api.csproj -c Release -p:RestoreSources=https://www.nuget.org/api/v2/`: väljumiskood 0, sealhulgas loodud WorkerExtensionsi taastamine |
| C# Functioni veebirakendus | `src/web` | `npm ci --include=dev`: väljumiskood 0 sisemise veaga; `npm run build`: väljumiskood 127, puudub `tsc` |
| Pythoni todo-API | `src/api` | Dockeri vaikejärk: PyPI TLS-i tõrge. Peegli kaudu `pip install -r requirements.txt -r requirements-test.txt`: väljumiskood 0; `pytest -s -q tests`: importimise ajal väljumiskood 4, puudub `httpx`. Peegli kaudu pildi järk ei õnnestunud |
| Pythoni todo-veebirakendus | `src/web` | `npm ci --include=dev`: väljumiskood 0 sisemise veaga; `npm run build`: väljumiskood 127, puudub `tsc` |
| Store'i Node | `node-service` | Dockerfile'i järk: väljumiskood 1 punktis `npm install`; pilti ei loodud |
| Store'i Python | `python-service` | Peegli kaudu Dockerfile'i kopeerimise järk: väljumiskood 0 |
| Store'i Go | `go-service` | Vaikimisi Dockerfile'i järk: väljumiskood 0; võrgust eraldatud kohalik `GET /inventory?id=smoke` tagastas eeldatud standardvastuse |
| AI Chati kombineeritud pilt | `src` | Peegli kaudu Dockerfile'i kopeerimine: väljumiskood 1 NodeSource'i/APT häälestuses pärast Pythoni sõltuvusi. Eraldi pnpm-i alglaadimine nurjus range TLS-i tõttu; kasutajaliidese järku ei jõutud |
| AI Agentsi kombineeritud pilt | `src` | Sama pildi järgu ja pnpm-i alglaadimise tõrked; kasutajaliidese järku ei jõutud |
| Searchi taustaprogrammi pilt | `app/backend` | Peegli kaudu Dockerfile'i kopeerimise järk: väljumiskood 0; kasutajaliidest, teste, konkse ega pilvesuitsutesti ei käivitatud |
| Contoso Chati API-pilt | `src/api` | Peegli kaudu Dockerfile'i kopeerimise järk: väljumiskood 0; järeldamist ei tehtud/hindamist |
| Java API-lüüs | `src/spring-petclinic-api-gateway` | `mvn -B -f src/pom.xml -pl spring-petclinic-api-gateway -am test`: väljumiskood 0, neli testi |
| Java kliendid | `src/spring-petclinic-customers-service` | Sama Maveni käsk koos `-pl spring-petclinic-customers-service`: väljumiskood 0, üks test |
| Java veterinaararstid | `src/spring-petclinic-vets-service` | Sama Maveni käsk koos `-pl spring-petclinic-vets-service`: väljumiskood 0, üks test |
| Java visiidid | `src/spring-petclinic-visits-service` | Sama Maveni käsk koos `-pl spring-petclinic-visits-service`: väljumiskood 0, üks test |
| Java vestlusagent | `src/spring-petclinic-chat-agent` | Sama Maveni käsk koos `-pl spring-petclinic-chat-agent`: väljumiskood 0; teste ei teatatud ega mudelit käivitatud |

Viis todo-kasutajaliidest/mille API-de npm-kompileerimine nurjus, kasutasid
`npm ci --include=dev` koos `NODE_OPTIONS=--tls-max-v1.2` ja range SSL-i kontrolliga endiselt
lubatuna. Jagatud `npm install -g pnpm@10.6.0` katse mõlema AI
kiirkäivituse jaoks lõppes TLS-i käepigistuse hoiatuse tõttu väljumiskoodiga 1. Süntaksikontrolle ega lõpetatud
sõltuvuste paigaldusi ei loeta edukateks rakenduse järkudeks.

Alternatiivne Pythoni allikas oli
`https://pypi.tuna.tsinghua.edu.cn/simple`, mis valiti selgesõnaliselt käsuga
`--index-url` puhastes järgutööruumides, mitte kunagi püsiva hosti seadistusena.
Sertifikaadi kontrollimine jäi lubatuks. Avalik peegel on eraldi
paketitarne usaldusotsus, mitte viis privaatsete sõltuvuste või
rakenduseandmete saatmiseks; enda töö jaoks kasutage organisatsiooni heakskiidetud allikat.

Mõlemad C# järgud kasutasid .NET 8 SDK konteinereid ja ajutist `/workspace/NuGet.Config`
mille pakettallikate loendis oli ainult `https://www.nuget.org/api/v2/`.
Functioni järk määras selle allika selgesõnaliselt ka loodud
WorkerExtensionsi taastamiseks. Neid ajutisi sätteid ei lisatud ülesvoolu.
Arhiveeritud lähtekoodi edukas kompileerimine ei tähenda käitusaja toe heakskiitu.

Väliseid AZD-konkse, pilvejuurutusi, mudelikutseid, jagatud andmebaasi muudatusi
ega õigustega käitusteste ei tehtud. Java kompileerimis-/testid ei sertifitseeri selle
konteineripilte ega teenuseid. Go HTTP-suitsutest on siin ainus väline teenuse
käitusaja suitsutest; ülejäänud edukad kontrollid on üksnes järgud/ja testid.

### Väline juurutusplaan: Container Appsi Store'i API

Kasutage eraldi heakskiidetud regioonis uut spetsiaalset ressursirühma. Baaslahendus vajab
privaatset registrit, üht Container Appsi keskkonda, kolme teenust, Log Analyticsit,
Application Insightsi, Cosmos DB-d, tellimuste andmebaasi/konteinerit ja Dapr olekut.
Cosmose konteineri automaatse skaleerimise ülempiir on 4000 RU/d. Esimese testi jaoks keelake valikuline API
Management, selle asemel et aktsepteerida Bicepi vaikeväärtust.

Enne ressursside loomist lahendage ülesvoolu registri kasutajanime/ja parooli parameetrid
ning Cosmos-võtmel põhinev olekukomponent. Eelistage piiratud õigustega hallatud identiteedi kaudu registrisse tõmbamist ja toetatud Entra-põhist Dapr-i olekujuurdepääsu. Ärge kirjutage mandaate
parameetrifaili ega muutke välismalli vaikselt ja nimetage seda valideerituks.
See plaan vajab enne heakskiitmist eraldi ülevaadatud paroolivaba konfiguratsiooni.
Seejärel looge
ja laadige üles kolm pilti, valideerige ülevaadatud mall ja eelvaade,/juurutage ning testige
ja eraldi heakskiidetud sünteetilisi `/`, `/inventory?id=smoke`tellimuste kirjutamisi
ja lugemisi. Hoidke kõiki ressursse kasutaja ülevaatuseni alles; kustutage ainult täpne/spetsiaalne rühm pärast eraldi puhastamise heakskiitu.
Väline juurutusplaan: AI Chati kiirkäivitus

### Kasutage uut rühma ja AI projekti, mitte alles jäetud kursuseprojekti. Ülesvoolu

baaslahendus sisaldab AI-kontot
ja projekti ning vestluse juurutust, salvestusruumi, registrit,/seiret, Container Appsi keskkonda
ja rakendust, töökoormuse identiteeti ning rollimääranguid./Search on valikuline ja vaikimisi välja lülitatud. Kontrollige ülesvoolu mudeli
versiooni/ja võimekust/praeguse regiooni kataloogi alusel, mitte eeldades, et vaikeväärtused on endiselt
sobivad.
Vaadake üle

keskkonna valideerimine ja `preup` skriptid enne käivitamist `postdeploy` . Kinnitage regioon, mudelikvoot, rollide määramise õigused ja
`azd up`võtmeteta töökoormuse juurdepääs; jätke GenAI sisu salvestamine keelatuks. Pärast malli
valideerimist
eelvaadet ja selgesõnalist juurutusluba testige kasutajaliidese avalehte ning/sünteetilist
päringut koos valmis vastusega. Hoidke uued ressursid alles kuni `/chat` ülevaatuseni; puhastamiseks on vaja täpse rühma heakskiitu, sealhulgas pehme kustutamise käitumise osas.
Väline juurutusplaan: AI Agentsi kiirkäivitus

### Kasutage teist uut rühma

ja projekti regioonis, mis on kinnitatud Bicepi versiooni järgi lubatud/jaoks
(`eastus`, `eastus2`, `swedencentral`, `westus`või `westus3`), arvestades praegust
agendi/mudeli saadavust. Baaslahendus sisaldab AI-kontot/ja projekti, mudelit,
salvestusruumi, registrit, seiret, üht Container Appsi keskkonda/ja rakendust, töökoormuse
identiteeti ning rollimääranguid. Valikulised Search ja embedding'id on vaikimisi välja lülitatud.
Parameetrifaili ja Bicepi varumudeli sätted erinevad; lahendage need selgesõnaliselt.

Vaadake üle kõik AZD-konkse, keelake sõnumisisu jälgimine, valideerige valitud
mudel/versioon/SKU/ja võimekus ning koostage enne heakskiitmist ainult loomist sisaldav eelvaade.
Seejärel looge ressursid/juurutage ülevaadatud `azd up` voo abil, testige `/`ja kasutage
näidise `/agent` lõpp-punkti sünteetiliste sisenditega. Agendi hindamine või
punase meeskonna töövood on eraldi tasulised toimingud, mitte automaatsed suitsu-
kontrollid. Hoidke ressursse ja sünteetiliste testide olekut ülevaatuseni alles; puhastamine
vajab eraldi täpse rühma kasutusluba.

### Väline juurutusplaan: Search + OpenAI demo

Kõigepealt valige majutuse sihtkoht: kinnitatud Bicepi vaikeväärtuseks on App Service koos
B1 plaaniga, hoolimata README-s kasutatud Container Appsi sõnastusest. Esialgne plaan sisaldab üht
uut B1 plaani,/veebirakendust, Basic Searchi, OpenAI vestlus-/ja embedding-juurutusi, salvestusruumi ning
seiret. Jätke valikulised Speech, Cosmose ajalugu, hindamine ja pilvest allaneelamine
välja. Valige selgesõnaliselt praegused mudelinimed, versioonid, juurutusnimed, SKU-d ja
võimekused; selle keskkonna asendused pole valideeritud juurutuse vaikeväärtused.

Vaadake üle AZD-konkse ja indekseerimise käitumine, kasutage ainult loodud dokumente ning kinnitage
rakenduse Searchi/OpenAI ja/salvestusruumi juurdepääsu Entra rollid. Pärast regiooni kontrolli,
valideerimist,/eelvaadet ja juurutusluba käivitage ülevaadatud `azd up`ning kontrollige
`/`sünteetilist vastust eeldatud viidetega. Ärge kunagi paigutage `/chat` privaatseid dokumente algandmete kataloogi. Search võib tekitada kulusid ka
pärast katkestatud juurutust. Hoidke spetsiaalne rühm ülevaatuseks alles ja
taotlege hiljem täpse ulatusega puhastamise heakskiitu.
Väline juurutusplaan: Java Container Appsis

### Kasutage ülesvoolu lubatud regioonis uut spetsiaalset rühma. Baaslahendus sisaldab

registrit, identiteete, VNeti
alamvõrku, Container Appsi keskkonda, kolme hallatud Java/komponenti, viit rakendusteenust, MySQL Flexible Serveri
andmebaasi, seiret ja/OpenAI-d. Andmebaasi vaikeväärtused on Burstable B1ms, 20 GB, seitsmepäevane varundus ja HA puudumine.
Enne juurutuskonfiguratsiooni valimist vaadake üle aegunud embedding'u vaikeväärtus ning dateeritud pildid, arvestades praegust elutsüklit
ja piltide tuge.
Lahendage kõigepealt ka teine lahknevus: parameetrid valivad dateeritud, eelehitatud MCR-i

pildid, samas kui
kirjeldab lähtekoodist järke ja selle kohandatud `azure.yaml` töövoog `up` ainult loob ressursid. Valige selgesõnaliselt eelehitatud või lähtekoodist ehitatud pildid; kumbagi
teed ei sertifitseeri Maveni järk. Samuti lahendage administraatori parooli
alglaadimine ja lai Azure'i teenuste andmebaasi tulemüürireegel enne heakskiitu.
.
Eelista paroolita andmebaasi/algkäivitusjuurdepääsu, kui see on toetatud; parooli
fail ega saladust sisaldav käsurida pole selle plaaniga lubatud. Pärast neid
otsuseid vaata üle hookid, valideeri/eelvaade, juuruta valitud pilditee ning
testi lüüsi ja Petclinicu kirjutuskaitstud marsruute. Sünteetiline vestlusagendi päring on
eraldi mudelikontroll. Säilita kõik ülevaatuseks; hilisem koristamine peab olema
piiratud konkreetselt lubatud rühmaga, mitte taaskasutatud väliste ressurssidega.

## Dokumentatsiooni ja testikatvuse piirid

Olemasolev lingikontrolli ühiktestide komplekt läbib testid ning range MkDocsi töötoa järk
läbib pärast taastamist `requirements-dev.txt` isoleeritud keskkonnas.
Lõplik võrguühenduseta ingliskeelne kontroll annab tulemuseks **67 faili, 725 kohalikku linki ja null tõrget**;
selle 272 välist URL-i on loetletud, mitte alla laaditud.

Ingliskeelsed peatükid sisaldavad osalisi Bicepi/YAML-i/Pythoni integratsioonikatkeid, käsitsi käivitatavaid
käske ja sõltumatult hooldatavaid väliseid malle. Need **ei ole kõik
iseseisvalt käivitatavad rakendused**. Ära käivita iga koodiplokki skriptina
ega kirjelda väliseid projekte nende kohalike testidega kontrollituna. Olemasolevad dateeritud
novembrikuised ülevaated on ajaloolised tõendid, mitte äsja käivitatud detsembrikuised testid.

Esialgse auditi juurkausta README, ingliskeelsete peatükkide,
ressursside ja töötoa koodiplokkide loendus leidis **42 Pythoni koodiplokki**, kõik parsitavad Python 3.13 abil
`ast.parse`. See kontrollib
ainult süntaksit, mitte importe, teenustega ühilduvust, puuduvaid ümbritseva rakenduse
koodi osi, mandaate ega käitusaegset käitumist. Sama loendus hõlmab 105 Bicepi
katket, 59 YAML-i koodiplokki ja 474 lihtsat Bashi koodiplokki; neid ei käivitatud massiliselt.
Bashi seadistus-/jaemüügi skriptid ning PowerShelli seadistusskript läbivad süntaksikontrolli.
Esialgne audit ei ehitanud arenduskonteineri tõmmise/funktsioone algusest lõpuni;
järelkontrolli tulemused eristavad tõmmise ehitamist töötavatest tööriistadest ja loomise järel toimuvast
käivitamisest.

Loodud `translations/` ja `translated_images/` ei muudeta.
Sellesse valideerimiskirjesse ei kuulu päris mandaadid, keskkonna väljavõtted, kontoidentifikaatorid ega ühenduse
stringid.

Kõik kümme näidisloendis lingitud välist hoidlat on kättesaadavad. Viis neist on
arhiveeritud: neli `todo-*` linki ja `contoso-chat`. Need on nüüd selgesõnaliselt
ajaloolised viited; juurkausta kiirkäivitus kasutab hooldatavat kohalikku Flaski API-t.
Eespool esitatud fikseeritud versiooniga järgu tõendid ei näita, et viis hooldatavat
välist rakendust juurutuks või töötaks algusest lõpuni.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->