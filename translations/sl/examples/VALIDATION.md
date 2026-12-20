# Zapisnik vzorčnega preverjanja

Datum pregleda: **10. december 2026**. Ta zapis razlikuje izvedljive lokalne
aplikacije od ogrodij infrastrukture, ponazoritvenih učnih odlomkov in
zunanjih projektov. Uspešna gradnja ali preskus z navideznimi podatki ne dokazuje uvedbe.

## Izhodiščni načrt in izdaja

1. Preverite javne metapodatke izdaj in podprte življenjske cikle/izvajalnega okolja.
2. Po potrebi posodobite štiri lokalne aplikacije in infrastrukturo za maloprodajo.
3. Zaženite ciljne preskuse aplikacij, gradnje vsebnikov, preverjanje infrastrukture,
   preverjanje angleških povezav in strogo gradnjo delavnice.
4. Izvedite izolirane preskuse Azure, kjer to dopuščajo preverjanje pristnosti, regionalna kvota in omrežni
   dostop; ovire izrecno zabeležite.
5. Pred oddajo zahteve za združitev preglejte razliko in poiščite poverilnice.

Trenutna stabilna izdaja azd je
[1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
Razvojni vsebnik pripne to različico osrednjega CLI-ja; `azd:0` oznaka funkcije je
ločena različica. Najnižja različica jedra, ki jo zahteva paket Foundry, **1.37.0**, ostaja
najnižja zahtevana različica in ne trditev, da gre za najnovejšo izdajo.

Izdaja 1.40.2 med zamenjavo okolja Bicep/Terraform
ohrani narekovaje, poševnice nazaj in nove vrstice. Znova zaženite `azd pipeline config` za obstoječe cevovode
in preglejte znova ustvarjeno obravnavo spremenljivk. Podpora ponudnikom razširitev v
`azd infra generate` je **v predogledu**, in za te vzorce ni zahtevana.

| Odvisnost | Preverjena trenutna izdaja | Izvorna koda upstream |
|---|---|---|
| Python | 3.15.3 v preizkušenih slikah aplikacij | [Prenosi Pythona](https://www.python.org/downloads/) |
| Node.js | 26 LTS | [Izdaje Node.js](https://nodejs.org/en/about/previous-releases) |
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

Metapodatki registra ne dokazujejo uspešne namestitve. Pri prvem poskusu namestitve odvisnosti smo uporabili
indeks, v katerem ni bilo novejših različic OpenAI. Javni PyPI je navajal različico 3.66.0, vendar je zahteva za prenos metapodatkov
paketa/iz validacijskega gostitelja spodletela zaradi neuspešnega rokovanja TLS.
Ista uradna oznaka izdaje GitHub **3.66.0** se je uspešno namestila in prestala
`pip check`, šest regresijskih preskusov z navideznimi podatki in sklepanje v živo. Preverjanje potrdil ni bilo izklopljeno.
Standardna pot namestitve PyPI je še vedno odvisna od dostopa vašega
omrežja do CDN-ja paketa.

## Matrika aplikacij in infrastrukture

| Vzorec | Obseg | Stanje preverjanja |
|---|---|---|
| [Flask API](../../../examples/container-app/simple-flask-api) | Aplikacija CRUD s podatki v pomnilniku | Slika Python 3.15 AMD64, ciljni regresijski preskusi CRUD, resnični lokalni in uvedeni HTTP CRUD, skladnost odvisnosti, Bicep, azd preview in celotna uvedba v Azure so uspešni |
| [Mikrostoritve](../../../examples/container-app/microservices) | Prehod in API izdelkov samo za branje | Slike Node 26/in Python 3.15, ciljni regresijski preskusi, resnični HTTP/z obnovitvijo po napakah, predogledi Bicep in Azure/ter uvedbe, dejanski sprejem zahtev strežnika in tri korelirane operacije med storitvami so uspešni |
| [Zbirka podatkov](../../../examples/database-app) | Flask, ODBC, Azure SQL, App Service | 26 regresijskih preskusov vsebnika, izvorni ODBC 18, Gunicorn brez korenskih pravic, shema Bicep/ter predogled Azure in uvedba v regiji West US 3 so uspešni. Uspešna sta bila dva zagona zagonskega postopka, preverjanje petih shranjenih izdelkov z novo povezavo in pravilne identitete SQL ter dejansko branje HTTP z upravljano identiteto |
| [Klepet](../../../examples/azure-openai-chat) | Lokalni CLI, projekt Foundry brez gesla/modela | Šest regresijskih preskusov, skladnost odvisnosti, Bicep, preverjanje predloge Azure, predogled azd 1.40.2/paketa/omogočanje virov, sklepanje v živo in zgodovina pogovorov so uspešni |
| [Maloprodaja](../../../examples/retail-multiagent-arm-template) | Infrastruktura in nadomestni primeri hello-world | Standardna/uvedba v eni regiji West US 3 in oba preverjanja nadomestnega HTTP sta uspešna. Nadaljnje delo: 11 regresijskih preskusov zasebnosti/odgovorov/modela ter dejansko sklepanje/o vdelavah; popolno omogočanje virov v več regijah ostaja blokirano, kot je podrobno opisano spodaj |

Privzeti model klepeta `gpt-6.1-sol` (`2026-09-29`) in privzeti model inventarja za maloprodajo
`gpt-5.4-mini` (`2026-03-17`) sta bila navedena kot `GenerallyAvailable` v katalogu East US 2. Vdelave za maloprodajo uporabljajo
različico `text-embedding-3-small` modela `1`, ne zastarelega
modela za vdelave Ada. To je časovno omejena ugotovitev, ne zagotovilo razpoložljivosti v vsaki regiji ali naročnini. Vsako regijo preverite posebej in pred omogočanjem virov izključite
opuščene
in umaknjene različice./Novi namenski račun Foundry

in projekt/ter model so bili uspešno omogočeni. Dejanski/sklepanje v1 brez gesla je vrnilo zahtevano besedo in navedlo 31 žetonov;
druga zahteva je pravilno uporabila kontekst prejšnjega pogovora. Račun navaja
Noben ključ API ni bil pridobljen ali shranjen.
`disableLocalAuth: true`The

Preskus maloprodaje pokaže, zakaj uspešno preverjanje ARM in kvota modela nista
zagotovili zmogljivosti: Search v East US 2 je vrnil `InsufficientResourcesAvailable`.
Neuspešna operacija je bila pregledana. Po izrecni odobritvi uporabnika je bil ločen
standardni preskus v eni regiji West US 3/nato uspešno omogočen. Preverili smo končne točke nadomestnih primerov obeh preskusov, vir Search v celotnem ponovnem poskusu pa je
poročal o uspešnem omogočanju standardne ravni. Ti začetni preskusi niso
preverjali omogočanja v več regijah, sklepanja o vdelavah
inventarja ali delujoče/agentske aplikacije. Nadaljnje preverjanje spodaj dodaja dejanske klice inventarja in vdelav
vendar ne trdi, da je agentska aplikacija delujoča.
The

Celotno preverjanje privzetih modelov je odkrilo tudi dejanske napake v konfiguraciji: trenutni
model inventarja ni bil na voljo v regiji West US 2, izbrana regionalna SKU vdelav pa
ni bila na voljo v regiji France Central. Privzeta nastavitev zdaj za inventar uporablja West US 3 in
`GlobalStandard` za vdelave. Preverjanja vseh štirih privzetih modelov, njihovih različic,/SKU-jev/in skupnih kvot so uspešno prestala preverjanje v vseh treh konfiguriranih regijah. Globalna obdelava ne pomeni, da so podatki
shranjeni v regiji računa.
The

Posodobitev telemetrije spreminja vedenje, ne le odvisnosti: SDK-ji se morajo zagnati
pred uvozom spletnih ogrodij. Prehodne odvisnosti OpenTelemetry za Node
so zahtevale tudi dokumentirane združljive preglasitve API-ja/izvoznik; slepo mešanje
generacij ponudnikov je povzročilo sledenje, ki ni počelo ničesar. Dejanski regresijski preskusi SDK spanov zdaj preverjajo
to, na novo zgrajene slike Azure pa so oddale spane strežnikov obeh storitev s skupnimi
ID-ji operacij. Preprost vzorec Flask zapisuje le v stdout; vir Insights
te aplikacije ne instrumentira samodejno.

Preskus SQL v oblaku je odkril dve napaki, ki ju navidezna branja niso razkrila. Uporabnika
zbirke podatkov je treba preslikati na **ID odjemalca**, upravljane identitete, povezava ODBC pa mora imeti eno samo transakcijo z izrecno potrditvijo. Ugnezdena transakcija je
prej zabeležila uspeh, ne da bi shranila shemo,
`BEGIN TRANSACTION` začetne vrstice ali uporabnika. Regresijski preskusi s stanjem zdaj preverjajo potrditev in povrnitev sprememb.
Na novo zgrajena slika je dvakrat uspešno izvedla zagonski postopek; nova skrbniška povezava
je nato potrdila natanko pet shranjenih vrstic in uporabnika SQL z ID-jem odjemalca. Aplikacija v uvedenem okolju je z upravljano identiteto vrnila pričakovani zdravstveni odziv, pet
izdelkov z natančnimi polji JSON in cenami, ustrezne podrobnosti izdelka ter
pravilen odgovor 404 za neobstoječi izdelek. Preverjanje pristnosti SQL samo prek Entra je omogočeno,
preverjanje pristnosti skrbnika registra pa onemogočeno.
Prva regija SQL je vrnila
; izrecno odobreni

ponovni poskus v regiji West US 3 je uspel. Naslov HTTPS posredniškega strežnika validacijskega gostitelja se je razlikoval tudi od naslova njegove povezave SQL. Za zagonski postopek je bil dovoljen samo točen naslov odjemalca, ki ga je zaznal SQL; noben žeton, naslov ali surova napaka povezave `ProvisioningDisabled`ni bil objavljen.
Namenski viri Foundry so na uporabnikovo zahtevo ohranjeni in lahko še naprej povzročajo stroške. Čiščenje vseh šestih drugih preskusnih skupin virov je bilo
odobreno in zahtevano. Potrjeno je, da vseh šest prvotnih začasnih skupin zdaj ne obstaja več, vključno s prej čakajočo skupino mikrostoritev. Nadaljnji viri
za maloprodajo so bili sprva ohranjeni za pregled; njihovo ločeno odobreno
čiščenje je zdaj končano, odsotnost skupine pa preverjena. Potrjeno je tudi, da nadomestna

skupina ni več prisotna. Namenski viri Foundry za klepet so
še vedno ohranjeni. Nobena nepovezana skupina virov ni bila obravnavana.
Nadaljnje preverjanje in varni načrti uvedbe
Nadaljnje preverjanje uporablja ustvarjeno testno besedilo in čisto javno izvorno kodo, ne zasebnih
podatkov aplikacije. Javni dokazi vključujejo različice paketov, javne ID-je objav
ter preverjanja in rezultate; ne vključujejo poverilnic, zasebnih končnih točk, računov in
identifikatorjev virov, surovih izpisov okolja, besedila modela ali vrednosti vektorjev.
Gradnje in lokalni preskusi so ločeni od uvedbe v oblak. Pet spodnjih zunanjih

## načrtov uvedbe

ni bilo izvedenih in njihovo zagotavljanje virov ni bilo odobreno; vsak
zahteva nove preglede razpoložljivosti storitev, kvot, dovoljenj in zasebnosti.
Dejanski klici inventarja in vdelav za maloprodajo
Izoliran poskus v več regijah je ustvaril uvedbo inventarja v West US 3

in uvedbo vdelav v France Central. Model inventarja je pravilno
odgovoril na izmišljeno vprašanje o SKU-ju izdelka **z zaključenim odgovorom in pozitivno**; porabo žetonov. Model vdelav je vrnil dva enolično indeksirana, končna in neničelna
vektorja z

### 1.536 dimenzijami

in pozitivno porabo. Oba klica sta v pomnilniku procesa uporabljala
kratkožive žetone Entra; noben ključ API ni bil pridobljen.
Standardno ogrodje v East US 2 je po uspešnem preverjanju ARM in predogledu, ki ustvarja samo vire, še vedno naletelo na napako zmogljivosti Search. Izrecno odobrena/nadomestna možnost West US 3 je bila nato blokirana zaradi omejitve na strani storitve;
nadomestna skupina ni bila ustvarjena. Nadaljnji poskusi zagotavljanja virov so se ustavili. Azure
mora omejitev odpraviti s podporo; zamenjava identitet, regij ali API-jev **ni rešitev.**, Na uporabnikovo zahtevo sta bili obe prvotni orkestraciji ARM preklicani in
preklic je bil potrjen. Dokončani nadaljnji viri so bili sprva ohranjeni

za pregled. Uporabnik je nato odobril izbris samo preostale skupine za validacijo maloprodaje in izrecno zahteval ohranitev namenske skupine Foundry za klepet.
Brisanje maloprodaje je bilo dokončano, poznejše izrecno preverjanje obstoja pa potrjuje,
da skupine ni več. Ohranjena skupina Foundry je še vedno prisotna; preverili smo tudi vseh šest prvotnih
začasnih skupin in neuporabljeno nadomestno skupino ter potrdili, da jih ni več.
Končno preverjanje je bilo samo za branje: brisanje ni bilo znova zahtevano, mehko izbrisani elementi
niso bili trajno izbrisani in dodatni poskusi zagotavljanja virov niso bili izvedeni. Ohranjeni viri Foundry

lahko še vedno povzročajo stroške; obračunski podatki za izbrisane vire se lahko prikažejo z zamikom.
Ustvarjanje novega primarnega računa `Canceled`za ocenjevalnik in celotno ogrodje za več regij nista
potrjena
Ohranjena uvedba Foundry za klepet ni bila predmet posega.
Ponovno uporabljiv
preverjevalnik sintetičnih osnovnih funkcij
zahteva vse štiri uvedbe in ne uspe, če katera manjka. Njegovi pregledi odziva,
oblike vdelav, cilja HTTPS, zavrnitve preusmeritev in redakcije napak
so vključeni v zbirko preskusov maloprodaje. Uspešen HTTP-odziv brez pričakovanega besedila, pozitivne porabe ali zahtevane oblike vektorja
ne šteje kot uspešno preverjanje.

Celotna gradnja slike razvojnega vsebnika/Celotna slika funkcij se uspešno zgradi na
**Python 3.15 Bookworm**. Poskus s Trixie je razkril dve napaki pri nastavitvi: funkcija Docker je zahtevala

izbiro Docker CE [, paket Azure CLI v distribuciji pa je imel](../../../examples/retail-multiagent-arm-template/verify_inference.py)
pokvarjene
uvoze. Bookworm namesti Microsoftov paket Azure CLI
z lastnim okoljem Python; CLI in aplikaciji ni treba uporabljati
iste različice tolmača. Izbirno nameščanje paketov Node je bilo prav tako

### prilagojeno, da se izogne nepotrebni neuspešni poti do registra npm.

Končana slika je bila **Poročala je o Pythonu za aplikacije**. Azure CLI
in o CLI-jevem
paketiranem Pythonu (`moby: false`)Različica popravka Pythona v sliki razvojnega vsebnika se razlikuje od
ločeno preizkušenih slik aplikacij 3.15.3; oznaka z ujemajočo se manjšo različico `monitor` ne pomeni enake izdaje popravka. `rdbms` Privzeti ukaz po ustvarjanju
še vedno odpove zaradi neuspešnega rokovanja TLS pri gostitelju datotek javnega PyPI v tem validacijskem omrežju.
Z izrecno izbranim javnim zrcalom, pri katerem se preverjajo
potrdila, ukaza po ustvarjanju in stroga kompilacija delavnice uspešno delujeta.

V tem zagonu uspejo tudi pomoč za
`sha256:903a6ae5a5f692894b1ff01ba1e3997f7fb2632aea9f5402eee15a22ef290a8b`.
, MySQL in dejanska kompilacija Bicep. Zrcalo je izbirno in ni vgrajeno v privzeto konfiguracijo; glejte **3.15.2**, vodnik za **2.94.1**, razvojni vsebnik
Preverjanje potrdil ni bilo izklopljeno. **3.14.10**. Gradnje so uporabile izvoženo javno kopijo brez Gita,
stanja oblaka, uporabniških profilov,
agentov SSH, preverjanja pristnosti registra, zasebnih datotek okolja ali priklopljene vtičnice Docker gostitelja. Privilegiran vsebnik ni bil zagnan. Namestitev funkcije Docker

in odjemalska orodja so vključeni v preverjanje; vedenje privilegiranega demona Docker-in-Docker in **interaktivni zagon VS Code
Codespaces s temi preverjanji**. nista
potrjena.
Zunanji pripeti viri in obseg preverjanja `az monitor --help`Nadaljnje zunanje preverjanje uporablja točno te javne objave, ne spreminjajoče se veje.
The
The [The](../docs/chapter-01-foundation/dev-containers.md).
The

The/The
The
The
The
The/The **The** The

### Zunanji pripeti viri in obseg preverjanja

Nadaljnje zunanje preverjanje uporablja te točno določene javne objave, ne spreminjajoče se veje.
Imenovalec je **20 enot aplikacij, ki jih je mogoče uvesti**: ločeno deklariranih
storitev se šteje ločeno, združena slika API-ja/in vmesnika pa šteje enkrat.
Prevajanje izvorne kode, izdelava slike vsebnika, lokalni preizkus HTTP in uvajanje v Azure
so različne ravni dokazov; nobena ne nadomesti naslednje.

| Zunanji repozitorij | Arhiviran | Enote | Fiksirana javna objava |
|---|---|---:|---|
| todo-nodejs-mongo | Da | 2 | [16695b06631a](https://github.com/Azure-Samples/todo-nodejs-mongo/tree/16695b06631a166eb5dc90ea2f0d52b917578013) |
| todo-csharp-sql | Da | 2 | [e75277cfae02](https://github.com/Azure-Samples/todo-csharp-sql/tree/e75277cfae02bcae40b6d92d7c3e409163aeef4e) |
| todo-csharp-sql-swa-func | Da | 2 | [1819829b1ca8](https://github.com/Azure-Samples/todo-csharp-sql-swa-func/tree/1819829b1ca8ee89c3e531d51b2f25d130fbd592) |
| todo-python-mongo-swa-func | Da | 2 | [693242134bb8](https://github.com/Azure-Samples/todo-python-mongo-swa-func/tree/693242134bb817a92fceacfd9866400f62843142) |
| container-apps-store-api-microservice | Ne | 3 | [ac6a0a4f8ba9](https://github.com/Azure-Samples/container-apps-store-api-microservice/tree/ac6a0a4f8ba9da0a089babf116ecbf41554c1ae7) |
| get-started-with-ai-chat | Ne | 1 | [c7db5d671c90](https://github.com/Azure-Samples/get-started-with-ai-chat/tree/c7db5d671c90e6a8ba8b6441697a48dc15023e99) |
| get-started-with-ai-agents | Ne | 1 | [abf8f3dabb2c](https://github.com/Azure-Samples/get-started-with-ai-agents/tree/abf8f3dabb2c30c004e9851dde0dc10f98aee6b3) |
| azure-search-openai-demo | Ne | 1 | [6ea003962ea1](https://github.com/Azure-Samples/azure-search-openai-demo/tree/6ea003962ea1bd3569eaf0c7d78bc5a111da9219) |
| contoso-chat | Da | 1 | [028921fe3209](https://github.com/Azure-Samples/contoso-chat/tree/028921fe3209db3216075d34ced6c109de132533) |
| java-on-aca | Ne | 5 | [1d28e490dab3](https://github.com/Azure-Samples/java-on-aca/tree/1d28e490dab382de297c1e676a5142ca5bafb159) |

Arhivirani viri ostajajo zgodovinske reference ne glede na to, ali se gradnja
uspe. Pet spodnjih načrtov velja samo za vzdrževane reference in ne
dovoljuje izvajanja v oblaku ali spreminjanja njihove izvorne kode.

**Dokončanih enajst od 20 preverjanj na ravni enote:** štiri slike vsebnikov, dve aplikaciji C# API
objave za izdajo in pet graditev modulov Java/testov (sedem testov je bilo uspešnih).
Samo slika Go je uporabila privzeto pot paketa; ostale tri uspešne
slike so uporabile izrecno določen javni zrcalni strežnik Python. Obe aplikaciji C# API sta potrebovali
nadomestno uradno končno točko NuGet v2. To ni enajst uspešno opravljenih preizkusov
celotne aplikacije ali uvajanja v Azure. Rezultat Search zajema sliko zaledja, ne
pakiranja vmesnika ali kavljev za uvajanje.

Preostalih **devet enot ni bilo uspešno dokončanih**. Privzeti prenosi Python so spodleteli zaradi TLS-ja potrdila javne datoteke;
npm je še vedno javil notranje napake pri namestitvi ali napake TLS
ob omogočenem preverjanju potrdil in izbranem TLS 1.2. Izhodna koda npm
nič ni bila sprejeta kot uspeh, če so manjkala zahtevana orodja za gradnjo.
Arhivirani API Python todo ima tudi neodvisno napako v odvisnosti za preizkuse:
v deklariranih zahtevah manjka `httpx`, zato je zbiranje preizkusov spodletelo, še preden se je izvedel kateri koli
preizkus ali dejanje z zbirko podatkov.

### Zunanji dokazi o gradnji na ravni enot

Spodnje poti do izvorne kode so relativne glede na fiksirane javne repozitorije. Ukazi
jezika so se izvajali v začasnih vsebnikih Linux v navedenih imenikih;
ukazi Java pa v korenski mapi repozitorija. Vrstice s slikami se nanašajo na gradnjo iz
`docker build -f Dockerfile .` navedenega javnega konteksta, pri čemer je bila uporabljena konfiguracija odjemalca Docker
brez poverilnic in brez priklopa njegove vtičnice v vsebnik. Izvorna koda aplikacije
ni bila spremenjena. Kopije datotek Dockerfile za Python so uporabile
samo prilagoditev prenosa paketov.
Preizkušene so bile deklarirane različice osnovnega SDK-ja/in osnovnega/okolja izvajanja zunanjih virov, niso pa bile
posodobljene ali potrjene glede na trenutno lokalno osnovno izdajo tega tečaja.

| Enota | Pot do izvorne kode | Ukaz in rezultat |
|---|---|---|
| Spletna aplikacija todo Node | `src/web` | `npm ci --include=dev`: izhodna koda 0 z notranjo napako npm v obravnavalniku izhoda; `npm run build`: izhodna koda 127, manjka `tsc` |
| API todo Node | `src/api` | Enak rezultat namestitve; `npm run build`: izhodna koda 127, manjka prebuild `eslint` |
| API C# SQL | `src/api` | `dotnet restore Todo.Api.csproj --configfile /workspace/NuGet.Config` in `dotnet build Todo.Api.csproj -c Release --no-restore`: oba z izhodno kodo 0, dve opozorili o ničelnosti |
| Spletna aplikacija C# SQL | `src/web` | `npm ci --include=dev`: izhodna koda 0 z notranjo napako; `npm run build`: izhodna koda 127, manjka `tsc` |
| API funkcije C# Enak obnovitveni postopek z izrecno konfiguracijo: izhodna koda 0; | `src/api` | : izhodna koda 0, vključno z obnovitvijo ustvarjenega WorkerExtensions `dotnet build Todo.Api.csproj -c Release -p:RestoreSources=https://www.nuget.org/api/v2/`: izhodna koda 0, vključno z obnovitvijo ustvarjenega WorkerExtensions |
| Spletna aplikacija funkcije C# Ista obnova z izrecno konfiguracijo: izhodna koda 0; | `src/web` | `npm ci --include=dev`: izhodna koda 0 z notranjo napako; `npm run build`: izhodna koda 127, manjka `tsc` |
| API todo Python | `src/api` | Privzeta gradnja Docker: napaka TLS pri PyPI. Gradnja z zrcalnim strežnikom `pip install -r requirements.txt -r requirements-test.txt`: izhodna koda 0; `pytest -s -q tests`: izhodna koda 4 med uvozom, manjka `httpx`. Slika ni bila uspešno zgrajena z zrcalnim strežnikom |
| Spletna aplikacija todo Python | `src/web` | `npm ci --include=dev`: izhodna koda 0 z notranjo napako; `npm run build`: izhodna koda 127, manjka `tsc` |
| Trgovina Node | `node-service` | Gradnja Dockerfile: izhodna koda 1 pri `npm install`; slike ni |
| Trgovina Python | `python-service` | Gradnja kopije Dockerfile z zrcalnim strežnikom: izhodna koda 0 |
| Trgovina Go | `go-service` | Privzeta gradnja Dockerfile: izhodna koda 0; lokalni preizkus brez dostopa do omrežja `GET /inventory?id=smoke` je vrnil pričakovani standardni odgovor |
| Združena slika AI Chat | `src` | Gradnja kopije Dockerfile z zrcalnim strežnikom: izhodna koda 1 pri nastavitvi APT za NodeSource/po odvisnostih Python. Ločena namestitev pnpm ni uspela zaradi strogega preverjanja TLS; gradnja vmesnika se ni začela |
| Združena slika AI Agents | `src` | Iste napake pri gradnji slike in namestitvi pnpm; gradnja vmesnika se ni začela |
| Slika zaledja Search | `app/backend` | Gradnja kopije Dockerfile z zrcalnim strežnikom: izhodna koda 0; vmesnik, preizkusi, kavlji in preizkus v oblaku niso bili izvedeni |
| Slika API-ja Contoso Chat | `src/api` | Gradnja kopije Dockerfile z zrcalnim strežnikom: izhodna koda 0; sklepanja ni bilo/vrednotenje |
| Prehod API-ja Java | `src/spring-petclinic-api-gateway` | `mvn -B -f src/pom.xml -pl spring-petclinic-api-gateway -am test`: izhodna koda 0, štirje testi |
| Stranke Java | `src/spring-petclinic-customers-service` | Isti ukaz Maven z `-pl spring-petclinic-customers-service`: izhodna koda 0, en test |
| Veterinarji Java | `src/spring-petclinic-vets-service` | Isti ukaz Maven z `-pl spring-petclinic-vets-service`: izhodna koda 0, en test |
| Obiski Java | `src/spring-petclinic-visits-service` | Isti ukaz Maven z `-pl spring-petclinic-visits-service`: izhodna koda 0, en test |
| Agent za klepet Java | `src/spring-petclinic-chat-agent` | Isti ukaz Maven z `-pl spring-petclinic-chat-agent`: izhodna koda 0; testi niso bili navedeni in model ni bil poklican |

Pet spletnih vmesnikov todo/je za API-je, pri katerih je prevajanje npm spodletelo, uporabilo
`npm ci --include=dev` z `NODE_OPTIONS=--tls-max-v1.2` še vedno omogočenim strogim preverjanjem SSL. Skupni
poskus `npm install -g pnpm@10.6.0` za dva hitra začetna projekta AI
se je končal z izhodno kodo 1 zaradi opozorila o rokovanju TLS. Preverjanja sintakse in dokončane
namestitve odvisnosti se ne štejejo za uspešno gradnjo aplikacije.

Uporabljen je bil nadomestni vir Python
`https://pypi.tuna.tsinghua.edu.cn/simple`, izrecno izbran z možnostjo
`--index-url` v čistih delovnih okoljih za gradnjo, nikoli kot trajna nastavitev gostitelja.
Preverjanje potrdil je ostalo omogočeno. Javni zrcalni strežnik pomeni ločeno
odločitev o zaupanju v dobavno verigo paketov, ne pa načina za pošiljanje zasebnih odvisnosti ali
podatkov aplikacije; za svoje delo uporabite vir, ki ga odobri organizacija.

Obe aplikaciji C# sta bili zgrajeni v vsebnikih .NET 8 SDK z začasnim `/workspace/NuGet.Config`
na seznamu virov paketov je bil samo `https://www.nuget.org/api/v2/`.
Gradnja funkcije je ta vir izrecno podala tudi za obnovitev ustvarjenega
WorkerExtensions. Te začasne nastavitve niso bile potrjene v zgornjem repozitoriju.
Uspešno prevajanje arhiviranih virov ne pomeni potrditve podpore za izvajanje.

Zunanji kavlji AZD, uvajanja v oblak, klici modelov, spremembe skupne zbirke podatkov
ali privilegirani preizkusi izvajanja niso bili izvedeni. Prevajanje Java/in testi ne potrjujejo njegovih
slik vsebnikov ali storitev. Preizkus HTTP Go je edini zunanji preizkus izvajanja storitve
tukaj; ostala uspešna preverjanja so samo gradnje/in testi.

### Zunanji načrt uvajanja: API trgovine Container Apps

Uporabite novo namensko skupino v ločeno odobreni regiji. Osnovna postavitev potrebuje
zasebni register, eno okolje Container Apps, tri storitve, Log Analytics,
Application Insights, Cosmos DB, zbirko podatkov za naročila,/vsebnik in stanje Dapr.
Vsebnik Cosmos ima največjo vrednost samodejnega prilagajanja 4.000 RU/. Za prvi preizkus onemogočite izbirno upravljanje API-jev
namesto da sprejmete privzeto vrednost v Bicep.

Pred zagotavljanjem virov uredite parametra za uporabniško ime/in geslo za register
ter komponento stanja, ki temelji na ključu Cosmos. Dajte prednost omejenemu dostopu registra z upravljano identiteto
in podprtemu dostopu do stanja Dapr na osnovi Entra. Poverilnic ne zapisujte v
datoteko parametrov in zunanje predloge ne spreminjajte potiho ter jih nato ne označujte kot potrjene.
Ta načrt pred odobritvijo zahteva ločeno pregledano konfiguracijo brez gesel.
Nato zgradite/in potisnite tri slike, preverite pregledano predlogo in predogled,
uvedite ter preizkusite `/`, `/inventory?id=smoke`, pa tudi izrecno odobrene sintetične
zapise naročil/in branja. Vse vire ohranite do pregleda; izbrišite samo točno določeno
namensko skupino po ločeni odobritvi čiščenja.

### Zunanji načrt uvajanja: hitri začetni projekt AI Chat

Uporabite novo skupino in projekt AI, ne pa ohranjenega projekta tečaja. Osnovna
postavitev navzgor vključuje račun AI,/projekt in uvedbo klepeta, shrambo, register,
spremljanje, okolje Container Apps,/aplikacijo, identiteto delovne obremenitve in dodelitve vlog.
Search je izbiren in privzeto izklopljen. Različico modela preverite/glede na/zmogljivost
v trenutnem regionalnem katalogu, namesto da predpostavljate, da so privzete nastavitve še vedno
primerne.

Pred zagonom preglejte `preup` preverjanje okolja in `postdeploy` skripte
`azd up`. Potrdite regijo, kvoto modela, dovoljenja za dodeljevanje vlog in dostop delovne obremenitve brez ključev;
beleženje vsebine GenAI naj ostane onemogočeno. Po preverjanju predloge,
predogledu/in izrecni odobritvi uvajanja preizkusite korensko stran uporabniškega vmesnika in
sintetično `/chat` zahtevo z dokončanim izhodom. Nove vire ohranite do
pregleda; za čiščenje je potrebna odobritev točno določene skupine, vključno z vedenjem mehkega brisanja.

### Zunanji načrt uvajanja: hitri začetni projekt AI Agents

Uporabite še eno novo skupino in/projekt v regiji, ki jo dovoljuje fiksirani Bicep
(`eastus`, `eastus2`, `swedencentral`, `westus`, ali `westus3`), ob upoštevanju trenutne
razpoložljivosti agentov/. Osnovna postavitev vključuje račun AI,/projekt in model,
shrambo, register, spremljanje, eno okolje Container Apps,/aplikacijo, delovno obremenitev,
identiteto in dodelitve vlog. Izbirna Search in vdelave sta privzeto izklopljena.
Nastavitve nadomestnega modela v datoteki parametrov in Bicep se razlikujejo; izrecno jih uskladite.

Preglejte vse kavlje AZD, onemogočite sledenje vsebini sporočil, preverite izbrani
model,/različico,/SKU,/zmogljivost in pred odobritvijo pripravite predogled, ki ustvarja samo vire.
Nato zagotovite vire/in jih uvedite po pregledanem `azd up` poteku, preizkusite `/`ter preverite
končno točko `/agent` vzorca s sintetičnimi vhodi. Vrednotenje agentov ali
delovni postopki rdeče ekipe so ločene plačljive operacije, ne samodejni preizkusi
delovanja. Vire in morebitno stanje sintetičnih preizkusov ohranite do pregleda; za čiščenje
je potrebno ločeno pooblastilo za točno določeno skupino.

### Zunanji načrt uvajanja: predstavitev Search + OpenAI

Najprej izberite cilj gostovanja: privzeta nastavitev fiksiranega Bicep je App Service z načrtom
B1, čeprav dokument README omenja Container Apps. Začetni načrt vključuje en nov
načrt B1,/spletno aplikacijo, Basic Search, uvedbi klepeta OpenAI in/vdelav, shrambo ter
spremljanje. Izbirne Speech, zgodovino Cosmos, vrednotenje in zaužitje podatkov v oblaku
pustite izklopljene. Izrecno izberite trenutna imena modelov, različice, imena uvedb, SKU-je in
zmogljivosti; zamenjave spremenljivk okolja niso preverjene privzete nastavitve uvajanja.

Preglejte kavlje AZD in vedenje indeksiranja, uporabljajte samo ustvarjene dokumente ter potrdite
vloge Entra za dostop aplikacije do Search,/OpenAI in/Storage. Po preverjanju regije
preverite/predogled in odobrite uvajanje, zaženite pregledani `azd up`postopek, preverite
`/`in preskusite sintetični `/chat` odgovor s pričakovanimi navedki. Zasebnih dokumentov nikoli ne shranjujte v
imenik s semenskimi podatki. Search lahko povzroča stroške tudi
po prekinitvi uvajanja. Namensko skupino ohranite za pregled in
pozneje zaprosite za odobritev čiščenja z natančno določenim obsegom.

### Zunanji načrt uvajanja: Java v Container Apps

Uporabite novo namensko skupino v regiji, ki jo dovoljuje zunanji vir. Osnovna postavitev vključuje
register, identitete, navidezno omrežje, podomrežje,/okolje Container Apps, tri upravljane komponente Java,
pet storitev aplikacije, strežnik MySQL Flexible Server,/zbirko podatkov, spremljanje in
OpenAI. Privzete nastavitve zbirke podatkov so Burstable B1ms, 20 GB, sedemdnevna varnostna kopija in brez visoke razpoložljivosti.
Pred izbiro konfiguracije uvajanja preverite zastarelo privzeto nastavitev za vdelave in zastarele slike glede na njihov trenutni življenjski cikel
ter podporo za slike.

Najprej odpravite še eno neskladje: parametri izberejo zastarele vnaprej izdelane slike MCR,
medtem ko `azure.yaml` opisuje gradnje iz izvorne kode, njegov lasten `up` potek
pa zgolj zagotavlja vire. Izrecno izberite vnaprej izdelane slike ali slike, zgrajene iz izvorne kode; nobena možnost
ni potrjena z gradnjo Maven. Pred odobritvijo odpravite tudi začetno nastavitev skrbniškega gesla
in široko pravilo požarnega zidu zbirke podatkov za storitve Azure.
Prednostno uporabite dostop za inicializacijo zbirke podatkov brez gesla/kjer je podprt; ta načrt ne dovoljuje datoteke z geslom
ali ukazne vrstice, ki vsebuje skrivnost. Po teh
odločitvah preglejte kljuke in preverite/predogled, uvedite izbrano pot slike ter
preizkusite prehod in samo za branje dostopne poti Petclinic. Sintetični klic klepetalnega agenta je
ločeno preverjanje modela. Vse ohranite za pregled; poznejše čiščenje mora biti
omejeno na posebej odobreno skupino, ne pa na ponovno uporabljene zunanje vire.

## Dokumentacija in meje pokritosti

Obstoječi nabor enotnih testov preverjevalnika povezav uspešno prestane teste, stroga gradnja delavnice MkDocs pa
uspešno prestane teste po obnovitvi `requirements-dev.txt` v izoliranem okolju.
Končno preverjanje angleške različice brez povezave poroča o **67 datotekah, 725 lokalnih povezavah in nič napakah**;
njegovih 272 zunanjih URL-jev je popisanih, niso pa bili obiskani.

Angleška poglavja vsebujejo delne odlomke Bicep/YAML/in Python za integracijo, ročne
ukaze ter zunanje predloge, ki se vzdržujejo neodvisno. To **niso vsi
samostojni aplikacijski programi, ki jih je mogoče zagnati**. Vsakega bloka kode v ograjenih blokih ne izvajajte kot skripta
in ne opisujte zunanjih projektov kot preverjenih s temi lokalnimi testi. Obstoječi datirani
novembrski pregledi so zgodovinski dokazi, ne pa na novo izvedeni decembrski testi.

Popis blokov kode iz začetne revizije v korenskem README-ju, angleških poglavjih,
virih in delavnici je odkril **42 blokov Python**, ki jih je bilo mogoče razčleniti s Pythonom 3.13 z uporabo
`ast.parse`. S tem je preverjena
le sintaksa, ne pa uvozi, združljivost s storitvami, manjkajoča spremljevalna koda aplikacije
koda, poverilnice ali izvajanje. Isti popis vključuje 105 odlomkov Bicep,
59 blokov YAML in 474 navadnih blokov Bash; niso bili množično izvedeni.
Nastavitveni skripti Bash za/maloprodajo in nastavitveni skript PowerShell uspešno prestanejo preverjanje sintakse.
Začetna revizija ni zgradila slike dev-container in njenih funkcij/od začetka do konca;
rezultati nadaljnjih preverjanj ločujejo gradnjo slike od delujočih orodij in izvajanja
po ustvarjanju.

Ustvarjene datoteke `translations/` in `translated_images/` niso urejene.
V tem zapisu o preverjanju ne sme biti živih poverilnic, izpisov okolja, identifikatorjev računov ali povezovalnih
nizov.

Vseh deset zunanjih repozitorijev, na katere kaže indeks primerov, je dosegljivih. Pet jih je
arhiviranih: štiri `todo-*` povezave in `contoso-chat`. Zdaj so izrecno označeni kot
zgodovinske reference; hitri začetek v korenskem imeniku uporablja vzdrževani lokalni API Flask.
Zgoraj navedeni dokazi o fiksirani gradnji ne potrjujejo, da se pet vzdrževanih
zunanjih aplikacij uvede ali zažene od začetka do konca.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->