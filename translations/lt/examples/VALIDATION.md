# Pavyzdinis patikros įrašas

Peržiūros data: **2026 m. gruodžio 10 d.**. Šiame įraše atskiriamos vykdomos vietinės
programos nuo infrastruktūros karkasų, mokomųjų pavyzdžių fragmentų ir
išorinių projektų. Sėkmingas kūrimas arba imituotas testas neįrodo, kad galima diegti.

## Planavimo ir leidimų bazinė linija

1. Patikrinkite viešus leidimų metaduomenis ir palaikomo vykdymo aplinkos/modelio gyvavimo ciklus.
2. Prireikus atnaujinkite keturias vietines programas ir mažmeninės prekybos infrastruktūrą.
3. Vykdykite tikslinius programų testus, kurkite konteinerius, tikrinkite infrastruktūrą,
   tikrinkite nuorodas anglų kalba ir vykdykite griežtą dirbtuvių kūrimą.
4. Atlikite atskirus Azure testus, jei leidžia autentifikavimas, regioninė kvota ir tinklo
   prieiga; aiškiai užregistruokite kliūtis.
5. Prieš pateikdami užklausą sujungti pakeitimus, patikrinkite, ar diff nėra prisijungimo duomenų.

Dabartinis stabilus azd leidimas yra
[1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
Kūrimo konteineris priskiria šią pagrindinės CLI versiją; `azd:0` funkcijų žyma yra
atskira versija. Minimali Foundry paketo pagrindinės versijos reikšmė **1.37.0**, yra
minimali versija, o ne teiginys, kad tai naujausias leidimas.

1.40.2 leidimas išsaugo kabutes, pasviruosius brūkšnius ir naujas eilutes atliekant Bicep/ir Terraform
aplinkos kintamųjų pakeitimą. Pakartotinai vykdykite `azd pipeline config` esamiems konvejeriams
ir peržiūrėkite iš naujo sugeneruotų kintamųjų tvarkymą. Plėtinių teikėjų palaikymas
`azd infra generate` yra **peržiūros stadijos funkcija**, ir nėra šių pavyzdžių reikalavimas.

| Priklausomybė | Patikrintas dabartinis leidimas | Pirminis šaltinis |
|---|---|---|
| Python | 3.15.3 išbandytuose programų atvaizduose | [Python atsisiuntimai](https://www.python.org/downloads/) |
| Node.js | 26 LTS | [Node.js leidimai](https://nodejs.org/en/about/previous-releases) |
| Flask | 3.1.3 | [PyPI](https://pypi.org/project/Flask/) |
| Werkzeug | 3.1.9 | [PyPI](https://pypi.org/project/Werkzeug/) |
| Gunicorn | 27.0.1 | [PyPI](https://pypi.org/project/gunicorn/) |
| pyodbc | 5.5.0 | [PyPI](https://pypi.org/project/pyodbc/) |
| OpenAI Python | 3.66.0 | [PyPI](https://pypi.org/project/openai/) |
| Azure Identity | 1.27.1 | [PyPI](https://pypi.org/project/azure-identity/) |
| Microsoft OpenTelemetry distro | 1.6.0 | [PyPI](https://pypi.org/project/microsoft-opentelemetry/) |
| Express | 5.3.0 | [npm](https://www.npmjs.com/package/express) |
| Axios | 1.22.0 | [npm](https://www.npmjs.com/package/axios) |
| Application Insights Node | 3.17.1 | [npm](https://www.npmjs.com/package/applicationinsights) |

Registro metaduomenys neįrodo, kad paketą galima įdiegti. Pirmą kartą diegiant priklausomybę buvo naudojamas
indeksas, kuriame trūko naujausių OpenAI versijų. Viešame PyPI buvo nurodyta 3.66.0 versija, tačiau jos rato
metaduomenų/atsisiuntimo galinis punktas patikros kompiuteryje nepavyko užmegzti TLS ryšio.
Ta pati **oficiali 3.66.0 GitHub leidimo žyma** buvo sėkmingai įdiegta ir patikra praėjo
`pip check`, šeši imituoti regresijos testai ir realaus laiko išvadų gavimas. Sertifikatų patikros
nebuvo išjungtos. Standartinis diegimo iš PyPI kelias priklauso nuo to, ar jūsų
tinklas gali pasiekti paketų CDN.

## Programų ir infrastruktūros matrica

| Pavyzdys | Apimtis | Patikros būsena |
|---|---|---|
| [Flask API](../../../examples/container-app/simple-flask-api) | Atmintyje veikianti CRUD programa | Python 3.15 AMD64 atvaizdas, tiksliniai CRUD regresijos testai, tikras vietinis ir įdiegtas CRUD HTTP, priklausomybių nuoseklumas, Bicep, azd peržiūra ir visas Azure diegimas – sėkmingai |
| [Mikropaslaugos](../../../examples/container-app/microservices) | Šliuzas ir tik skaitymui skirta produktų API | Node 26/Python 3.15 atvaizdai, tiksliniai regresijos testai, tikras HTTP/gedimų atkūrimas, Bicep, Azure peržiūros/diegimai, faktinis serverio užklausų gavimas ir trys tarpusavyje susietos operacijos tarp paslaugų – sėkmingai |
| [Duomenų bazė](../../../examples/database-app) | Flask, ODBC, Azure SQL, App Service | 26 konteinerio regresijos testai, vietinis ODBC 18, ne root naudotojo Gunicorn, Bicep/schema, Azure peržiūra ir diegimas West US 3 regione – sėkmingai. Du pradinio parengimo vykdymai, penkių išsaugotų produktų ir teisingos SQL tapatybės patikra užmezgus naują ryšį bei faktiniai HTTP skaitymai naudojant valdomąją tapatybę – sėkmingai |
| [Pokalbis](../../../examples/azure-openai-chat) | Vietinė CLI, slaptažodžio nereikalaujantis Foundry projektas/modelis | Šeši regresijos testai, priklausomybių nuoseklumas, Bicep, Azure šablono patikra, azd 1.40.2 peržiūra/paketo/parengimas, realaus laiko išvadų gavimas ir pokalbio istorija – sėkmingai |
| [Mažmeninė prekyba](../../../examples/retail-multiagent-arm-template) | Infrastruktūros ir „hello-world“ vietaženkliai | Standartinis/vieno regiono diegimas West US 3 regione ir abi vietaženklių HTTP patikros – sėkmingai. Tolesnė patikra: 11 modelio/atsakymo/privatumo regresijos testų ir faktinis atsargų/įterpinių išvadų gavimas – sėkmingai; visas kelių regionų parengimas vis dar blokuojamas, kaip išsamiai aprašyta toliau |

Numatytasis pokalbio `gpt-6.1-sol` (`2026-09-29`) ir mažmeninės prekybos atsargų numatytieji modeliai
`gpt-5.4-mini` (`2026-03-17`) buvo nurodyti `GenerallyAvailable` East US 2
kataloge. Mažmeninės prekybos įterpiniams naudojama `text-embedding-3-small` versija `1`, o ne pasenęs
Ada įterpinių modelis. Tai konkrečios datos stebėjimas, o ne garantija, kad modelis pasiekiamas
kiekviename regione ar prenumeratoje. Kiekvieną regioną tikrinkite atskirai ir neįtraukite
nebenaudojamų/versijų prieš parengdami išteklius.

Naujoji dedikuota Foundry paskyra/projektas/ir modelis buvo sėkmingai parengti. Faktinis
v1 išvadų gavimas be slaptažodžio grąžino prašytą žodį ir nurodė 31 žetoną;
antra užklausa tinkamai panaudojo ankstesnio pokalbio kontekstą. Paskyroje nurodyta
`disableLocalAuth: true`. API raktas nebuvo gautas ar išsaugotas.

Mažmeninės prekybos testas parodo, kodėl sėkminga ARM patikra ir modelio kvota
nereiškia, kad pajėgumas rezervuotas: East US 2 Search grąžino `InsufficientResourcesAvailable`.
Nepavykusi operacija buvo ištirta. Gavus aiškų naudotojo sutikimą, atskiras
standartinis vieno regiono bandymas West US 3 regione/buvo sėkmingai parengtas. Buvo patikrinti abiejų bandymų
vietaženklių galiniai punktai, o viso pakartotinio bandymo Search išteklius
nurodė, kad standartinės pakopos parengimas sėkmingas. Tie pradiniai bandymai
nepatikrino kelių regionų parengimo, atsargų/įterpinių išvadų gavimo ar veikiančios
agento programos. Toliau atliekama patikra įtraukia faktinius atsargų ir įterpinių iškvietimus,
tačiau neteigiama, kad agento programa veikia.

Visų numatytųjų modelių patikros vartai taip pat atskleidė tikrus konfigūracijos trūkumus: dabartinio
atsargų modelio nebuvo West US 2 regione, o pasirinkto regioninio įterpinių SKU
nebuvo France Central regione. Dabar numatyta naudoti West US 3 atsargoms ir
`GlobalStandard` įterpiniams. Visi keturi numatytieji modeliai/versijos/SKU ir bendrosios
kvotos patikros sėkmingai praeina visuose trijuose sukonfigūruotuose regionuose. Visuotinis duomenų apdorojimas
nereiškia, kad duomenys laikomi paskyros regione.

Telemetrijos atnaujinimas keičia veikimą, o ne vien priklausomybių versijas: SDK turi būti paleisti
prieš importuojant jų žiniatinklio sistemas. Node OpenTelemetry tranzityviajam priklausomybių grafui
taip pat reikėjo dokumentuotų suderinamų API/eksportuotojo pakeitimų; aklai sumaišius
teikėjų kartas, sekimo duomenys nebuvo kuriami. Dabar tai tikrina tikro SDK sekų regresijos testai,
o iš naujo sukurti Azure atvaizdai pateikė abiejų paslaugų serverio sekas su bendrais
operacijų ID. Paprastas Flask pavyzdys išveda tik į stdout; Insights išteklius
automatiškai neinstrumentuoja šios programos.

SQL debesijos testas atskleidė du trūkumus, kurių neparodė imituoti skaitymai. Duomenų bazės
naudotojas turi būti susietas su valdomosios tapatybės **kliento ID,**, o ODBC
ryšys turi naudoti vieną operaciją su aiškiu patvirtinimu. Įdėtinė operacija anksčiau
`BEGIN TRANSACTION` užregistruodavo sėkmę neišsaugodama schemos,
pradinių įrašų ar naudotojo. Dabar būsenos regresijos testai tikrina patvirtinimą ir atšaukimą.
Atnaujintas atvaizdas du kartus sėkmingai atliko pradinį parengimą; naujas administratoriaus ryšys
patvirtino, kad išsaugotos tiksliai penkios eilutės ir SQL naudotojas turi kliento ID. Įdiegtos
programos valdomoji tapatybė grąžino tikėtiną būsenos atsaką, penkis
produktus su tiksliais JSON laukais ir kainomis, atitinkančią produkto informaciją ir
teisingą neegzistuojančio produkto 404 atsaką. SQL autentifikavimas tik per Entra įjungtas, o
registro administratoriaus autentifikavimas išjungtas.

Pirmasis SQL regionas grąžino `ProvisioningDisabled`; gavus aiškų sutikimą,
pakartotinis bandymas West US 3 regione pavyko. Patikros kompiuterio HTTPS tarpinio serverio adresas taip pat
skyrėsi nuo SQL ryšio adreso. Pradiniam parengimui buvo leistas tiksliai tas kliento
adresas, kurį nurodė SQL; nebuvo paskelbtas joks prieigos žetonas, adresas ar neapdorota ryšio klaida.
nebuvo paskelbta.

Dedikuoti Foundry ištekliai naudotojo prašymu palikti ir už juos toliau gali būti
skaičiuojami mokesčiai. Buvo leista ir pateikta užklausa išvalyti visas kitas šešias testavimo išteklių grupes.
Patvirtinta, kad dabar nėra nė vienos iš šešių pradinių laikinųjų grupių,
įskaitant anksčiau laukusią mikropaslaugų grupę. Tolesnei patikrai skirti
mažmeninės prekybos ištekliai iš pradžių buvo palikti peržiūrai; atskirai patvirtintas jų
valymas dabar baigtas ir patikrinta, kad grupės nėra. Patvirtinta ir tai, kad nenaudojamos
atsarginės grupės nėra. Dedikuoti pokalbių Foundry ištekliai
palikti. Su jokiomis nesusijusiomis išteklių grupėmis nebuvo atlikta jokių veiksmų.

## Tolesnė patikra ir saugaus diegimo planai

Tolesnei patikrai naudojamas sugeneruotas bandomasis tekstas ir švarus viešasis šaltinis, o ne privatūs
programos duomenys. Viešai pateikiami įrodymai apima paketų versijas, viešus commit ID,
patikras ir rezultatus; juose nėra prisijungimo duomenų, privačių galinių punktų, paskyrų ir
išteklių identifikatorių, neapdorotų aplinkos išrašų, modelio teksto ar vektorių reikšmių.

Kūrimas ir vietiniai testai atliekami atskirai nuo diegimo debesyje. Penki toliau pateikti išorinio
diegimo planai **nebuvo vykdomi ir nėra patvirtinti parengti ištekliams**; kiekvienam
reikia iš naujo patikrinti paslaugų prieinamumą, kvotą, teises ir privatumą.

### Faktiniai mažmeninės prekybos atsargų ir įterpinių iškvietimai

Atliekant atskirą kelių regionų bandymą, West US 3 regione buvo sukurtas atsargų diegimas,
o France Central regione – įterpinių diegimas. Atsargų modelis tinkamai
atsakė į išgalvoto produkto/SKU klausimą užbaigtu atsakymu ir teigiama
žetonų naudojimo reikšme. Įterpinių modelis grąžino du unikaliai indeksuotus, baigtinius, nelyginius nuliui
vektorius, kurių matmenų skaičius **1 536,**, ir nurodė teigiamą naudojimą. Abiem iškvietimams naudoti trumpalaikiai
Entra žetonai, laikyti proceso atmintyje; API raktas nebuvo gautas.

Standartinis East US 2 karkasas vis tiek susidūrė su Search pajėgumo klaida, nors
ARM patikra ir tik kūrimo peržiūra buvo sėkmingos. Tuomet aiškiai patvirtintą
atsarginį variantą West US 3 regione sustabdė paslaugos pusėje taikomas parengimo apribojimas;
atsarginė grupė nebuvo sukurta. Tolesni parengimo bandymai nutraukti. Azure
palaikymo tarnyba turi pašalinti šį apribojimą; tapatybių, regionų ar API keitimas
nėra išeitis.

Naudotojo prašymu abi pradinės ARM orkestracijos buvo atšauktos ir
atšaukimas patvirtintas `Canceled`. Užbaigti tolesnės patikros ištekliai iš pradžių buvo palikti
peržiūrai. Vėliau naudotojas patvirtino ištrinti tik likusią
mažmeninės prekybos patikros grupę ir aiškiai nurodė palikti dedikuotą pokalbių Foundry grupę.
Mažmeninės prekybos grupė sėkmingai ištrinta; vėlesnė aiški egzistavimo patikra patvirtina,
kad grupės nėra. Palikta Foundry grupė tebėra; patikrinta, kad nėra visų šešių pradinių
laikinųjų grupių ir nenaudojamos atsarginės grupės.
Galutinė patikra buvo tik skaitymo: ištrynimas nebuvo pateiktas pakartotinai, jokie ištrinti elementai
nebuvo galutinai pašalinti ir nebuvo bandoma papildomai parengti išteklių. Palikti Foundry
ištekliai vis dar gali būti apmokestinami; ištrintų išteklių sąskaitų duomenys gali vėluoti.

Naujos pagrindinės/vertintojų paskyros sukūrimas ir visas kelių regionų karkasas vis dar
**nepatvirtinti**. Paliktas pokalbių Foundry diegimas nebuvo liečiamas.

Pakartotinai naudojamam [sintetinių duomenų dūmų testų tikrintuvui](../../../examples/retail-multiagent-arm-template/verify_inference.py)
reikia visų keturių diegimų; jis nepraeina, jei trūksta bent vieno. Jo atsako,
įterpinių struktūros, HTTPS paskirties, peradresavimo atsisakymo ir klaidų duomenų šalinimo patikros
įtrauktos į mažmeninės prekybos testų rinkinį. HTTP sėkmė, kai nėra užbaigto tikėtino
teksto, teigiamo naudojimo ar reikalaujamos vektoriaus struktūros, nėra sėkmingas rezultatas.

### Viso kūrimo konteinerio atvaizdo sukūrimas

Visas features atvaizdas sėkmingai sukuriamas naudojant **Python 3.15 Bookworm**. versiją.
Bandymas su Trixie atskleidė du parengimo trūkumus: Docker funkcijai reikėjo
Docker CE pasirinkimo (`moby: false`), o distribucijos Azure CLI paketas turėjo
sugadintus `monitor` importus. Bookworm įdiegia Microsoft Azure CLI `rdbms` paketą su atskira Python aplinka; CLI ir programai nereikia
naudoti tos pačios interpretatoriaus versijos. Taip pat buvo pakeistas pasirenkamų Node paketų
diegimas, kad būtų išvengta nereikalingo nepavykstančio kelio į npm registrą.
Užbaigtas atvaizdas

sėkmingai sukurtas.
`sha256:903a6ae5a5f692894b1ff01ba1e3997f7fb2632aea9f5402eee15a22ef290a8b`.
Jame naudojama programos Python versija **3.15.2**, ir Azure CLI versija **2.94.1**, , o CLI –
į paketą įtraukta Python versija **3.14.10**. . Kūrimo konteinerio atvaizdo Python pataisos versija skiriasi nuo
atskirai išbandytų 3.15.3 programos atvaizdų; vienoda smulkioji versija
nereiškia, kad pataisos leidimas sutampa.

Numatytoji **komanda po kūrimo vis tiek nepavyksta šiame patikros tinkle dėl viešojo PyPI failų serverio
TLS ryšio užmezgimo klaidos.**. Pasirinkus aiškiai nurodytą,
sertifikatu patikrintą viešąjį veidrodį, komanda po kūrimo ir griežtas dirbtuvių kompiliavimas
pavyksta. Tame vykdyme taip pat pavyksta `az monitor --help`MySQL pagalbos informacijos ir tikras Bicep kompiliavimas.
Veidrodį reikia pasirinkti; jis nėra įtrauktas į numatytąją konfigūraciją. Žr.
kūrimo konteinerio [vadovą](../docs/chapter-01-foundation/dev-containers.md).
. Sertifikatų tikrinimas nebuvo išjungtas.

Atvaizdai buvo kuriami iš eksportuotos viešosios saugyklos kopijos, be Git/debesijos būsenos ir naudotojų profilių,
SSH agentų, autentifikavimo registre, privačių aplinkos failų ar prijungto
pagrindinio kompiuterio Docker lizdo. Privilegijuotas konteineris nebuvo paleistas. Docker funkcijos diegimas
ir kliento įrankiai patikrinti; privilegijuoto Docker-in-Docker demono veikimas ir
VS Code/Codespaces interaktyvus paleidimas šių patikrų metu **nebuvo** patvirtinti.

### Išorinių šaltinių fiksuotos versijos ir patikros apimtis

Tolesnei išorinei patikrai naudojami tiksliai šie vieši commit, o ne nuolat kintanti šaka.
Vardiklis yra **20 įdiegiamų programos vienetų**: atskirai deklaruoti
paslaugos skaičiuojamos atskirai, o sujungtas API/ir sąsajos vaizdas skaičiuojami kaip vienas vienetas.
Šaltinio kompiliavimas, konteinerio atvaizdo kūrimas, vietinis HTTP patikrinimas ir Azure
diegimas yra skirtingo lygio įrodymai; nė vienas nepakeičia kito.

| Išorinė saugykla | Archyvuota | Vienetai | Prisegtas viešas įrašas |
|---|---|---:|---|
| todo-nodejs-mongo | Taip | 2 | [16695b06631a](https://github.com/Azure-Samples/todo-nodejs-mongo/tree/16695b06631a166eb5dc90ea2f0d52b917578013) |
| todo-csharp-sql | Taip | 2 | [e75277cfae02](https://github.com/Azure-Samples/todo-csharp-sql/tree/e75277cfae02bcae40b6d92d7c3e409163aeef4e) |
| todo-csharp-sql-swa-func | Taip | 2 | [1819829b1ca8](https://github.com/Azure-Samples/todo-csharp-sql-swa-func/tree/1819829b1ca8ee89c3e531d51b2f25d130fbd592) |
| todo-python-mongo-swa-func | Taip | 2 | [693242134bb8](https://github.com/Azure-Samples/todo-python-mongo-swa-func/tree/693242134bb817a92fceacfd9866400f62843142) |
| container-apps-store-api-microservice | Ne | 3 | [ac6a0a4f8ba9](https://github.com/Azure-Samples/container-apps-store-api-microservice/tree/ac6a0a4f8ba9da0a089babf116ecbf41554c1ae7) |
| get-started-with-ai-chat | Ne | 1 | [c7db5d671c90](https://github.com/Azure-Samples/get-started-with-ai-chat/tree/c7db5d671c90e6a8ba8b6441697a48dc15023e99) |
| get-started-with-ai-agents | Ne | 1 | [abf8f3dabb2c](https://github.com/Azure-Samples/get-started-with-ai-agents/tree/abf8f3dabb2c30c004e9851dde0dc10f98aee6b3) |
| azure-search-openai-demo | Ne | 1 | [6ea003962ea1](https://github.com/Azure-Samples/azure-search-openai-demo/tree/6ea003962ea1bd3569eaf0c7d78bc5a111da9219) |
| contoso-chat | Taip | 1 | [028921fe3209](https://github.com/Azure-Samples/contoso-chat/tree/028921fe3209db3216075d34ced6c109de132533) |
| java-on-aca | Ne | 5 | [1d28e490dab3](https://github.com/Azure-Samples/java-on-aca/tree/1d28e490dab382de297c1e676a5142ca5bafb159) |

Archyvuoti šaltinio kodai lieka istorinėmis nuorodomis, nepriklausomai nuo to, ar kompiliavimas
pavyksta. Penki toliau pateikti planai taikomi tik prižiūrimoms nuorodoms ir nesuteikia leidimo
vykdyti veiksmus debesyje ar keisti jų pradinį kodą.

**Užbaigta vienuolika iš 20 vienetų lygmens patikrų:** keturi konteinerių atvaizdai, du C# API
leidimų kompiliavimai ir penkių Java modulių kompiliavimai/testai (septyni testai išlaikyti).
Tik Go atvaizdas naudojo numatytąjį paketų kelią; kiti trys sėkmingi
atvaizdai naudojo aiškiai nurodytą viešą Python veidrodinę saugyklą. Abiem C# API reikėjo
alternatyvaus oficialaus NuGet v2 galinio punkto. Tai nėra vienuolika visos programos
arba Azure diegimo patikrų. Search rezultatas apima jo vidinės tarnybos atvaizdą, o ne
sąsajos pakavimą ar diegimo kablius.

Kiti **devyni vienetai nebuvo užbaigti**. Numatytieji Python atsisiuntimai nepavyko
dėl viešos failų saugyklos TLS; npm vis tiek pateikė vidinių diegimo klaidų arba TLS klaidą
įjungus sertifikato tikrinimą ir pasirinkus TLS 1.2. Nulinis npm išėjimo kodas
nebuvo laikomas sėkme, kai trūko reikalingų kūrimo įrankių.
Archyvuota Python todo API taip pat turi atskirą testų priklausomybės trūkumą:
jos deklaruotose priklausomybėse nėra `httpx`, todėl testų rinkimas nepavyko dar prieš atliekant bet kokį
testą ar duomenų bazės veiksmą.

### Išorinių vienetų kūrimo įrodymai

Toliau pateikti šaltinio keliai yra santykiniai prisegtoms viešosioms saugykloms. Kalbų
komandos vykdytos laikinuose Linux konteineriuose, nurodytuose kataloguose;
Java komandos vykdytos iš saugyklos šakninio katalogo. Atvaizdų eilutėse nurodyta, kad
`docker build -f Dockerfile .` atvaizdas sukurtas iš nurodyto viešo konteksto, naudojant
tuščią Docker kliento autentifikavimo konfigūraciją ir neprimontuojant jo lizdo į
konteinerį. Pradinis programos kodas nebuvo keistas. Python Dockerfile kopijose naudotas
tik paketų perdavimo koregavimas.
Išorinių šaltinių deklaruotos SDK/bazinės/vykdymo aplinkos versijos buvo išbandytos, o ne
modernizuotos ar sertifikuotos pagal dabartinę vietinę šio kurso leidimo bazę.

| Vienetas | Šaltinio kelias | Komanda ir rezultatas |
|---|---|---|
| Node todo žiniatinklio programa | `src/web` | `npm ci --include=dev`: išėjimo kodas 0, bet npm vidinė exit-handler klaida; `npm run build`: išėjimo kodas 127, trūksta `tsc` |
| Node todo API | `src/api` | Toks pat diegimo rezultatas; `npm run build`: išėjimo kodas 127, trūksta prebuild `eslint` |
| C# SQL API | `src/api` | `dotnet restore Todo.Api.csproj --configfile /workspace/NuGet.Config` ir `dotnet build Todo.Api.csproj -c Release --no-restore`: abiejų išėjimo kodas 0, du nullable įspėjimai |
| C# SQL žiniatinklio programa | `src/web` | `npm ci --include=dev`: išėjimo kodas 0 su vidine klaida; `npm run build`: išėjimo kodas 127, trūksta `tsc` |
| C# Function API | `src/api` | Toks pat atkūrimas su aiškia konfigūracija: išėjimo kodas 0; `dotnet build Todo.Api.csproj -c Release -p:RestoreSources=https://www.nuget.org/api/v2/`: išėjimo kodas 0, įskaitant sugeneruotų WorkerExtensions atkūrimą |
| C# Function žiniatinklio programa | `src/web` | `npm ci --include=dev`: išėjimo kodas 0 su vidine klaida; `npm run build`: išėjimo kodas 127, trūksta `tsc` |
| Python todo API | `src/api` | Numatytasis Docker kūrimas: PyPI TLS klaida. Kūrimas naudojant veidrodinę saugyklą `pip install -r requirements.txt -r requirements-test.txt`: išėjimo kodas 0; `pytest -s -q tests`: importavimo metu išėjimo kodas 4, trūksta `httpx`. Sėkmingo atvaizdo kūrimo naudojant veidrodinę saugyklą nebuvo |
| Python todo žiniatinklio programa | `src/web` | `npm ci --include=dev`: išėjimo kodas 0 su vidine klaida; `npm run build`: išėjimo kodas 127, trūksta `tsc` |
| Store Node | `node-service` | Dockerfile kūrimas: išėjimo kodas 1 ties `npm install`; atvaizdas nesukurtas |
| Store Python | `python-service` | Dockerfile kopijavimo kūrimas naudojant veidrodinę saugyklą: išėjimo kodas 0 |
| Store Go | `go-service` | Numatytasis Dockerfile kūrimas: išėjimo kodas 0; nuo tinklo izoliuotas vietinis `GET /inventory?id=smoke` pateikė tikėtą standartinį atsakymą |
| Sujungtas AI Chat atvaizdas | `src` | Dockerfile kopijavimo kūrimas naudojant veidrodinę saugyklą: išėjimo kodas 1 ties NodeSource/APT sąranka po Python priklausomybių. Atskiras pnpm paruošimas nepavyko dėl griežto TLS; sąsajos kūrimas nepasiektas |
| AI Agents sujungtas atvaizdas | `src` | Tos pačios atvaizdo kūrimo etapo ir pnpm paruošimo klaidos; sąsajos kūrimas nepasiektas |
| Search vidinės tarnybos atvaizdas | `app/backend` | Dockerfile kopijavimo kūrimas naudojant veidrodinę saugyklą: išėjimo kodas 0; sąsaja, testai, kabliai ir debesijos patikrinimas neatlikti |
| Contoso Chat API atvaizdas | `src/api` | Dockerfile kopijavimo kūrimas naudojant veidrodinę saugyklą: išėjimo kodas 0; išvadų generavimas neatliktas/vertinimas |
| Java API šliuzas | `src/spring-petclinic-api-gateway` | `mvn -B -f src/pom.xml -pl spring-petclinic-api-gateway -am test`: išėjimo kodas 0, keturi testai |
| Java customers | `src/spring-petclinic-customers-service` | Ta pati Maven komanda su `-pl spring-petclinic-customers-service`: išėjimo kodas 0, vienas testas |
| Java vets | `src/spring-petclinic-vets-service` | Ta pati Maven komanda su `-pl spring-petclinic-vets-service`: išėjimo kodas 0, vienas testas |
| Java visits | `src/spring-petclinic-visits-service` | Ta pati Maven komanda su `-pl spring-petclinic-visits-service`: išėjimo kodas 0, vienas testas |
| Java chat-agent | `src/spring-petclinic-chat-agent` | Ta pati Maven komanda su `-pl spring-petclinic-chat-agent`: išėjimo kodas 0; testų nepranešta, modelis nekviestas |

Penkių todo sąsajų/API, kurių npm kompiliavimas nepavyko, naudojo
`npm ci --include=dev` su `NODE_OPTIONS=--tls-max-v1.2` ir vis dar įjungtu griežtu SSL.
Bendras `npm install -g pnpm@10.6.0` bandymas abiem AI
greitosios pradžios pavyzdžiams baigėsi 1 kodu dėl TLS rankos paspaudimo įspėjimo. Sintaksės patikros ir užbaigti
priklausomybių diegimai nelaikomi sėkmingais programos kūrimais.

Alternatyvus Python šaltinis buvo
`https://pypi.tuna.tsinghua.edu.cn/simple`, pasirinktas aiškiai nurodant
`--index-url` švariose kūrimo darbo srityse, o ne nuolatine pagrindinio kompiuterio nuostata.
Sertifikato tikrinimas liko įjungtas. Vieša veidrodinė saugykla yra atskiras
pasitikėjimo paketų tiekimo šaltiniu sprendimas, o ne būdas siųsti privačias priklausomybes ar
programos duomenis; savo darbui naudokite organizacijos patvirtintą šaltinį.

Abu C# kūrimai naudojo .NET 8 SDK konteinerius ir laikiną `/workspace/NuGet.Config`
kurios paketų šaltinių sąraše buvo tik `https://www.nuget.org/api/v2/`.
Function kūrimas taip pat aiškiai nurodė šį šaltinį sugeneruotų
WorkerExtensions atkūrimui. Šios laikinos nuostatos nebuvo įrašytos į pradinę saugyklą.
Sėkmingas archyvuotų šaltinių kompiliavimas nėra vykdymo aplinkos palaikymo patvirtinimas.

Nebuvo vykdomi išoriniai AZD kabliai, diegimai debesyje, modelių iškvietimai, bendros duomenų bazės pakeitimai
ar privilegijuoti vykdymo aplinkos testai. Java kompiliavimo/testai nepatvirtina jos
konteinerių atvaizdų ar paslaugų. Go HTTP patikra yra vienintelė čia atlikta išorinės paslaugos
vykdymo patikra; likusios sėkmingos patikros yra tik kūrimo/testai.

### Išorinis diegimo planas: Container Apps Store API

Naudokite naują specialiai tam skirtą grupę atskirai patvirtintame regione. Bazinei sąrankai reikia
privačios registrų saugyklos, vienos Container Apps aplinkos, trijų paslaugų, Log Analytics,
Application Insights, Cosmos DB, užsakymų duomenų bazės/konteinerio ir Dapr būsenos saugyklos.
Cosmos konteinerio autoskalavimo maksimali riba – 4 000 RU/s. Pirmojo bandymo metu išjunkite pasirenkamą API
Management, o nepriimkite numatytosios Bicep reikšmės.

Prieš suteikdami išteklius, išspręskite pradinės saugyklos registrų naudotojo vardo/ir slaptažodžio parametrų
bei Cosmos raktais pagrįsto būsenos komponento klausimą. Pirmenybę teikite ribotos apimties valdomosios tapatybės registrų
ištraukimui ir palaikomai Entra pagrįstai Dapr būsenos prieigai. Nerašykite kredencialų į
parametrų failą ir tyliai nekeiskite išorinio šablono, vadindami jį patikrintu.
Prieš patvirtinant šį planą reikia atskirai peržiūrėtos konfigūracijos be slaptažodžių.
Tada sukurkite/ir įkelkite tris atvaizdus, patikrinkite peržiūrėtą šabloną ir peržiūrą,
įdiekite ir išbandykite `/`, `/inventory?id=smoke`, taip pat aiškiai patvirtintus sintetinius
užsakymų įrašymo/ir skaitymo veiksmus. Palikite visus išteklius iki naudotojo peržiūros; ištrinkite tiksliai nurodytą
specialią grupę tik gavę atskirą patvirtinimą išvalyti.

### Išorinis diegimo planas: AI Chat greitosios pradžios pavyzdys

Naudokite naują grupę ir AI projektą, o ne išsaugotą kurso projektą. Pradinė
sąranka apima AI paskyrą,/projektą ir pokalbių diegimą, Storage, registrų saugyklą,
stebėseną, Container Apps aplinką,/programą, darbo krūvio tapatybę ir vaidmenų priskyrimus.
Search pasirenkama ir pagal numatytąsias nuostatas išjungta. Patikrinkite pradinio modelio/versiją/pajėgumą
pagal dabartinį regioninį katalogą, o ne manykite, kad numatytosios reikšmės vis dar
tinkamos.

Peržiūrėkite `preup` aplinkos tikrinimo ir `postdeploy` scenarijus prieš juos vykdydami
`azd up`. Patvirtinkite regioną, modelio kvotą, vaidmenų priskyrimo teises ir
raktų nenaudojančią darbo krūvio prieigą; palikite GenAI turinio įrašymą išjungtą. Atlikę šablono
tikrinimą,/peržiūrą ir gavę aiškų patvirtinimą diegti, išbandykite sąsajos šakninį puslapį ir
sintetinę `/chat` užklausą su gautu rezultatu. Palikite naujus išteklius iki
peržiūros; norint išvalyti, reikia patvirtinti tikslią grupę, įskaitant laikinojo naikinimo veikimą.

### Išorinis diegimo planas: AI Agents greitosios pradžios pavyzdys

Naudokite kitą naują grupę ir/projektą regione, kurį leidžia prisegtas Bicep
(`eastus`, `eastus2`, `swedencentral`, `westus`, arba `westus3`), atsižvelgdami į dabartinį
agento/modelio prieinamumą. Bazinę sąranką sudaro AI paskyra,/projektas, modelis,
Storage, registrų saugykla, stebėsena, viena Container Apps aplinka,/programa, darbo krūvio
tapatybė ir vaidmenų priskyrimai. Pasirenkami Search ir įterpiniai pagal numatytąsias nuostatas išjungti.
Parametrų failo ir Bicep atsarginiai modelio nustatymai skiriasi; aiškiai išspręskite šį neatitikimą.

Peržiūrėkite visus AZD kablius, išjunkite pranešimų turinio sekimą, patikrinkite pasirinkto
modelio/versiją,/SKU,/pajėgumą ir prieš patvirtindami parenkite tik kūrimo peržiūrą.
Tada suteikite išteklius,/įdiekite naudodami peržiūrėtą `azd up` srautą, išbandykite `/`, ir patikrinkite
pavyzdžio `/agent` galinį punktą su sintetiniais įvesties duomenimis. Agento vertinimas ar
raudonosios komandos darbo eigos yra atskiri apmokestinami veiksmai, o ne automatinės patikros
. Palikite išteklius ir bet kokią sintetinių bandymų būseną iki peržiūros; išvalymui
reikia atskiro leidimo tiksliai nurodytai grupei.

### Išorinis diegimo planas: Search + OpenAI demonstracija

Pirmiausia pasirinkite prieglobos tikslą: prisegto Bicep numatytoji parinktis yra App Service su
B1 planu, nors README minimas Container Apps. Pradinis planas apima vieną
naują B1 planą,/Web App, Basic Search, OpenAI pokalbių/ir įterpinių diegimus, Storage ir
stebėseną. Palikite pasirenkamus Speech, Cosmos istoriją, vertinimą ir duomenų įkėlimą iš debesies
išjungtus. Aiškiai pasirinkite dabartinius modelių pavadinimus, versijas, diegimų pavadinimus, SKU ir
pajėgumus; aplinkos reikšmių pakeitimai nėra patvirtinti diegimo numatytieji nustatymai.

Peržiūrėkite AZD kablius ir indeksavimo veikimą, naudokite tik sugeneruotus dokumentus ir patvirtinkite
Entra vaidmenis programos prieigai prie Search,/OpenAI ir/Storage. Patikrinę regioną,
patikrinkite/peržiūrą ir gavę patvirtinimą diegti, vykdykite peržiūrėtą `azd up`, patikrinkite
`/`ir įvertinkite sintetinį `/chat` atsakymą, kuriame yra tikėtinos citatos. Niekada nedėkite
privačių dokumentų į pradinių duomenų katalogą. Search gali būti apmokestinama net
po nutrūkusio diegimo. Palikite specialią grupę peržiūrai ir
vėliau paprašykite patvirtinimo išvalyti tiksliai nurodytą apimtį.

### Išorinis diegimo planas: Java su Container Apps

Naudokite naują specialiai tam skirtą grupę regione, kurį leidžia pradinė saugykla. Bazinę sąranką sudaro
registrų saugykla, tapatybės, VNet/potinklis, Container Apps aplinka, trys valdomi Java
komponentai, penkios programų paslaugos, MySQL Flexible Server/duomenų bazė, stebėsena ir
OpenAI. Numatytoji duomenų bazės sąranka: Burstable B1ms, 20 GB, septynių dienų atsarginė kopija ir HA nėra.
Prieš pasirinkdami diegimo konfigūraciją, peržiūrėkite pasenusį įterpinių numatytąjį nustatymą ir senus atvaizdus, atsižvelgdami į dabartinį palaikymo ciklą
ir atvaizdų palaikymą.

Pirmiausia išspręskite dar vieną neatitikimą: parametrai parenka pasenusius iš anksto sukurtus MCR
atvaizdus, o `azure.yaml` aprašo šaltinio kodo kūrimą, o jo tinkinta `up` darbo eiga
tik suteikia išteklius. Aiškiai pasirinkite iš anksto sukurtus arba iš šaltinio sukurtus atvaizdus; nė vienas
variantas nėra patvirtintas Maven kūrimu. Taip pat prieš patvirtinimą išspręskite administratoriaus slaptažodžio
parengimo ir plačios Azure paslaugų duomenų bazės užkardos taisyklės klausimus.
Jei įmanoma, duomenų bazės prieigą paruoškite be slaptažodžio/; pagal šį planą draudžiama naudoti slaptažodžio
failą ar komandų eilutę, kurioje yra paslapčių. Priėmę šiuos
sprendimus, peržiūrėkite kabliukus, patikrinkite/peržiūros aplinką, įdiekite pasirinktą atvaizdo variantą ir
išbandykite šliuzą bei tik skaitymui skirtus Petclinic maršrutus. Sintetinis pokalbio agento iškvietimas yra
atskiras modelio patikrinimas. Išsaugokite viską peržiūrai; vėliau valyti galima tik
konkrečiai leidžiamą grupę, o ne pakartotinai naudotus išorinius išteklius.

## Dokumentacijos ir testų aprėpties ribos

Esamas nuorodų tikrintuvo vienetinių testų rinkinys sėkmingai vykdomas, o griežtas MkDocs dirbtuvių kūrimas
sėkmingai vykdomas atkūrus `requirements-dev.txt` izoliuotoje aplinkoje.
Galutinė neprisijungus atliekama anglų kalbos patikra nurodo **67 failus, 725 vietines nuorodas ir nulį klaidų**;
jos 272 išoriniai URL adresai inventorizuoti, bet nepatikrinti.

Angliškuose skyriuose yra dalinių Bicep/YAML/ir Python integracijos fragmentų, rankinių
komandų ir atskirai prižiūrimų išorinių šablonų. Jie **ne visi yra
savarankiškai vykdomos programos**. Nevykdykite kiekvieno kodo bloko kaip scenarijaus
ir neteigkite, kad šie vietiniai testai patvirtino išorinius projektus. Ankstesnės, datuotos
lapkričio mėnesio peržiūros tebėra istoriniai įrodymai, o ne naujai atlikti gruodžio mėnesio testai.

Pirminio audito metu pagrindinio README, angliškų skyrių, išteklių ir dirbtuvių kodo blokų inventorizacijoje
rasta **42 Python kodo blokai**, visi išnagrinėjami Python 3.13
`ast.parse`. Taip tikrinama
tik sintaksė, o ne importai, paslaugų suderinamumas, trūkstamas aplinkinis programos
kodas, prisijungimo duomenys ar vykdymo elgsena. Toje pačioje inventorizacijoje yra 105 Bicep
fragmentai, 59 YAML blokai ir 474 paprasti Bash blokai; jie nebuvo masiškai vykdomi.
Bash sąrankos/mažmeninės prekybos scenarijai ir PowerShell sąrankos scenarijus atitinka sintaksės patikras.
Pirminio audito metu nebuvo sukurta dev-container atvaizdo/funkcijų sąranka nuo pradžios iki galo;
tolesni rezultatai atskiria atvaizdo kūrimą nuo veikiančių įrankių ir po sukūrimo atliekamo
vykdymo.

Sugeneruoti `translations/` ir `translated_images/` nekeičiami.
Šiame patikros įraše neturi būti tikrų prisijungimo duomenų, aplinkos išrašų, paskyrų identifikatorių ar ryšio
eilučių.

Išsprendžiamos visos dešimt pavyzdžių rodyklėje pateiktų nuorodų į išorines saugyklas. Penkios iš jų yra
archyvuotos: keturios `todo-*` nuorodos ir `contoso-chat`. Dabar jos aiškiai įvardytos kaip
istorinės nuorodos; pagrindiniame greitojoje pradžioje naudojama prižiūrima vietinė Flask API.
Aukščiau pateikti fiksuotos versijos kūrimo įrodymai nepatvirtina, kad penkios prižiūrimos
išorinės programos įdiegiamos arba veikia nuo pradžios iki galo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->