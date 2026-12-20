# Uzorak zapisnika o provjeri valjanosti

Datum pregleda: **10. prosinca 2026.**. Ovaj zapisnik razlikuje izvršive lokalne
aplikacije od kostura infrastrukture, ilustrativnih fragmenata lekcija i
vanjskih projekata. Uspješna izgradnja ili lažni test ne dokazuju da je rješenje implementirano.

## Plan i osnovica izdanja

1. Provjerite metapodatke javnog izdanja i podržane cikluse trajanja/modela.
2. Po potrebi ažurirajte četiri lokalne aplikacije i maloprodajnu infrastrukturu.
3. Pokrenite ciljane testove aplikacija, izgradnje spremnika, provjeru infrastrukture,
   provjere poveznica na engleskom i strogu izgradnju radionice.
4. Provedite izolirane testove za Azure ondje gdje to dopuštaju autentifikacija, regionalna kvota i mrežni
   pristup; izričito zabilježite blokade.
5. Prije slanja zahtjeva za povlačenje pregledajte razlike i potražite vjerodajnice.

Trenutačno stabilno izdanje azd jest
[1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
Razvojni spremnik fiksira ovu verziju osnovnog CLI-ja; `azd:0` oznaka značajke zasebna je
verzija. Minimalna verzija osnovnog sustava paketa Foundry **1.37.0**, iznosi
i predstavlja minimum, a ne tvrdnju da je riječ o najnovijem izdanju.

Izdanje 1.40.2 čuva navodnike, obrnute kose crte i nove retke tijekom zamjene varijabli okruženja za Bicep/i Terraform
Ponovno pokrenite `azd pipeline config` za postojeće cjevovode
i pregledajte ponovno generirano rukovanje varijablama. Podrška za davatelja proširenja u
`azd infra generate` je **pretpregledu**, i nije uvjet za ove uzorke.

| Ovisnost | Provjereno trenutačno izdanje | Izvor uzvodno |
|---|---|---|
| Python | 3.15.3 u testiranim slikama aplikacija | [Preuzimanja Pythona](https://www.python.org/downloads/) |
| Node.js | 26 LTS | [Izdanja Node.jsa](https://nodejs.org/en/about/previous-releases) |
| Flask | 3.1.3 | [PyPI](https://pypi.org/project/Flask/) |
| Werkzeug | 3.1.9 | [PyPI](https://pypi.org/project/Werkzeug/) |
| Gunicorn | 27.0.1 | [PyPI](https://pypi.org/project/gunicorn/) |
| pyodbc | 5.5.0 | [PyPI](https://pypi.org/project/pyodbc/) |
| OpenAI Python | 3.66.0 | [PyPI](https://pypi.org/project/openai/) |
| Azure Identity | 1.27.1 | [PyPI](https://pypi.org/project/azure-identity/) |
| Distribucija Microsoft OpenTelemetry | 1.6.0 | [PyPI](https://pypi.org/project/microsoft-opentelemetry/) |
| Express | 5.3.0 | [npm](https://www.npmjs.com/package/express) |
| Axios | 1.22.0 | [npm](https://www.npmjs.com/package/axios) |
| Application Insights Node | 3.17.1 | [npm](https://www.npmjs.com/package/applicationinsights) |

Metapodaci registra ne dokazuju da je instalacija uspjela. Pri prvoj instalaciji ovisnosti korišten je
indeks u kojem nije bilo novijih verzija OpenAI-ja. Javni PyPI naveo je 3.66.0, no krajnja točka za preuzimanje njegovog wheel paketa
metapodataka/nije prošla TLS rukovanje s glavnog računala za provjeru valjanosti.
Ista **službena oznaka izdanja 3.66.0 na GitHubu** uspješno se instalirala i prošla
`pip check`, šest regresijskih testova s lažnim objektima i zaključivanje uživo. Nisu onemogućene provjere
certifikata. Standardni put instalacije s PyPI-ja i dalje ovisi o pristupu vaše mreže
CDN-u paketa.

## Matrica aplikacija i infrastrukture

| Uzorak | Opseg | Status provjere valjanosti |
|---|---|---|
| [Flask API](../../../examples/container-app/simple-flask-api) | CRUD aplikacija u memoriji | Slika Python 3.15 AMD64, ciljane CRUD regresije, stvarni lokalni i implementirani CRUD HTTP, dosljednost ovisnosti, Bicep, azd preview i potpuna implementacija na Azureu uspješno su prošli |
| [Mikrousluge](../../../examples/container-app/microservices) | Pristupnik i API proizvoda samo za čitanje | Slike Node 26/i Python 3.15, ciljane regresije, stvarni HTTP/oporavak od pogrešaka, pretpregledi za Bicep i Azure/implementacije, stvarni unos zahtjeva poslužitelja i tri korelirane operacije među uslugama uspješno su prošli |
| [Baza podataka](../../../examples/database-app) | Flask, ODBC, Azure SQL, App Service | 26 regresija spremnika, izvorni ODBC 18, Gunicorn bez korijenskih ovlasti, Bicep/shema, pretpregled za Azure i implementacija u West US 3 uspješno su prošli. Uspješna su bila dva pokretanja inicijalizacije, provjera nove veze koja je potvrdila pet trajno pohranjenih proizvoda i ispravan SQL identitet te stvarna HTTP čitanja putem upravljanog identiteta |
| [Chat](../../../examples/azure-openai-chat) | Lokalni CLI, projekt Foundry bez lozinke/modela | Šest regresija, dosljednost ovisnosti, Bicep, provjera predloška za Azure, pretpregled azd 1.40.2/paketa/omogućavanje resursa, zaključivanje uživo i povijest razgovora uspješno su prošli |
| [Maloprodaja](../../../examples/retail-multiagent-arm-template) | Rezervni primjeri infrastrukture i pozdravnog svijeta | Standardna/implementacija u jednoj regiji West US 3 i obje provjere HTTP rezervnih primjera uspješno su prošle. Nastavak: 11 regresija privatnosti odgovora/modela/i stvarno/zaključivanje za ugrađivanje inventara uspješno su prošli; potpuna dodjela resursa u više regija i dalje je blokirana, kako je detaljno opisano u nastavku |

Zadani model chata `gpt-6.1-sol` (`2026-09-29`) i zadani model maloprodajnog inventara
`gpt-5.4-mini` (`2026-03-17`) bili su navedeni `GenerallyAvailable` u katalogu za East US 2
Ugrađivanja za maloprodaju koriste verziju `text-embedding-3-small` verzije `1`, a ne naslijeđeni model za ugrađivanje
Ada. Ovo je vremenski ograničeno opažanje, a ne jamstvo dostupnosti
u svakoj regiji ili pretplati. Svaku regiju provjerite zasebno i isključite
zastarjele/povučene verzije prije dodjele resursa.

Novi namjenski račun Foundry/i projektni model/uspješno su dodijeljeni. Stvarno zaključivanje v1 bez lozinke vratilo je traženu riječ uz 31 prijavljeni token;
drugi je zahtjev ispravno upotrijebio prethodni kontekst razgovora. Račun prijavljuje
Nije dohvaćen ni spremljen nijedan API ključ.
`disableLocalAuth: true`The

Maloprodajni test pokazuje zašto uspješna provjera ARM-a i kvota modela nisu
rezervacije kapaciteta: Search u East US 2 vratio je `InsufficientResourcesAvailable`.
Neuspješna operacija je pregledana. Uz izričito odobrenje korisnika, zaseban standardni test
u jednoj regiji, West US 3,/zatim je uspješno dodijelio resurse. Provjerene su krajnje točke rezervnih primjera za oba testa, a resurs Search u potpunom ponovnom pokušaju
prijavio je uspješnu dodjelu resursa standardne razine. Ti početni testovi nisu
provjerili dodjelu resursa u više regija, zaključivanje za
ugrađivanje inventara ni funkcionalnu/agentsku aplikaciju. Nastavak u nastavku dodaje stvarne pozive inventara i ugrađivanja,
ali ne tvrdi da je agentska aplikacija funkcionalna.
The

Potpuna provjera zadanih modela otkrila je i stvarne nedostatke konfiguracije: trenutačni
model inventara nije bio dostupan u West US 2, a odabrani SKU za regionalno ugrađivanje
nije bio dostupan u France Central. Zadane su vrijednosti sada West US 3 za inventar i
`GlobalStandard` za ugrađivanja. Provjere verzije svih četiriju zadanih modela/verzije/SKU-a i ukupne kvote
prolaze u sve tri konfigurirane regije. Globalna obrada ne znači da se podaci
nalaze u regiji računa.

Ažuriranje telemetrije mijenja ponašanje, a nije samo nadogradnja ovisnosti: SDK-ovi se moraju pokrenuti
prije uvoza web-okvira. Tranzitivni graf OpenTelemetryja za Node također je
zahtijevao dokumentirana kompatibilna nadjačavanja API-ja/izvoznika; nasumična kombinacija
generacija davatelja rezultirala je praćenjem koje ne radi. Stvarne regresije raspona SDK-a sada to
pokrivaju, a ponovno izgrađene slike za Azure emitirale su raspone poslužitelja obiju usluga sa zajedničkim
ID-ovima operacija. Jednostavan Flaskov uzorak i dalje zapisuje samo u stdout; resurs Insights
ne instrumentira tu aplikaciju automatski.

Test SQL-a u oblaku otkrio je dva nedostatka koja lažirana čitanja nisu otkrila. Korisnik
baze podataka mora se povezati s ID-om klijenta **upravljanog identiteta,**, a ODBC veza
mora obuhvaćati jednu transakciju s izričitim potvrđivanjem. Ugniježđena transakcija prethodno je
`BEGIN TRANSACTION` bilježila uspjeh bez trajnog spremanja sheme,
početnih redaka ni korisnika. Regresije sa stanjem sada provjeravaju potvrđivanje i vraćanje transakcije.
Ponovno izgrađena slika dvaput je dovršila inicijalizaciju; nova veza administratora
zatim je potvrdila točno pet trajno pohranjenih redaka i SQL korisnika s ID-om klijenta. Aplikacija
u implementiranom okruženju vratila je očekivani odgovor o stanju putem upravljanog identiteta, pet
proizvoda s točnim JSON poljima i cijenama, odgovarajuće pojedinosti proizvoda i
ispravan odgovor 404 za nedostajući proizvod. Omogućena je samo autentifikacija SQL-om putem Entra, a
administratorska autentifikacija registra onemogućena je.

Prva SQL regija vratila je `ProvisioningDisabled`; izričito odobren
ponovni pokušaj u West US 3 uspio je. HTTPS proxy adresa glavnog računala za provjeru valjanosti također se
razlikovala od njegove adrese za SQL vezu. Za inicijalizaciju je dopuštena samo točna adresa klijenta koju je
zabilježio SQL; nisu objavljeni token, adresa ni neobrađena pogreška veze.
The

Namjenski resursi Foundryja zadržani su na zahtjev korisnika i mogu
nastaviti stvarati troškove. Čišćenje svih šest drugih testnih grupa resursa
odobreno je i pokrenuto. Potvrđeno je da svih šest izvornih privremenih grupa sada
ne postoji, uključujući prethodno neriješenu grupu mikrousluga. Nastavni
maloprodajni resursi isprva su zadržani radi pregleda; zasebno odobreno
čišćenje sada je dovršeno, a nepostojanje grupe potvrđeno. Potvrđeno je i da
rezervna grupa koja se nije koristila ne postoji. Namjenski resursi Foundryja za chat
i dalje su zadržani. Nije ciljana nijedna nepovezana grupa resursa.

## Dodatna pokrivenost i sigurni planovi implementacije

Za dodatnu provjeru koriste se generirani testni tekst i čisti javni izvorni kod, a ne privatni
podaci aplikacije. Javni dokazi uključuju verzije paketa, javne ID-ove commitova,
provjere i ishode; ne uključuju vjerodajnice, privatne krajnje točke, identifikatore računa i
resursa, neobrađene ispise okruženja, tekst modela ni vrijednosti vektora.

Izgradnje i lokalni testovi odvojeni su od implementacije u oblaku. Pet vanjskih
planova implementacije u nastavku **nije izvršeno niti odobreno za dodjelu resursa**; Svaki
zahtijeva novu provjeru dostupnosti usluge, kvote, dozvola i privatnosti.

### Stvarni pozivi maloprodajnog inventara i ugrađivanja

Tijekom izoliranog pokušaja u više regija dodijeljen je model inventara u West US 3
i model za ugrađivanje u France Central. Model inventara ispravno je
odgovorio na izmišljeno pitanje o SKU-u/proizvoda potpunim odgovorom i pozitivnom
upotrebom tokena. Model za ugrađivanje vratio je dva jedinstveno indeksirana, konačna, različita od nule
vektora s **1.536 dimenzija**, i pozitivnom upotrebom. Oba su poziva upotrebljavala kratkotrajne
Entra tokene u memoriji procesa; API ključ nije dohvaćen.

Standardni kostur u East US 2 i dalje je naišao na pogrešku kapaciteta za Search nakon
uspješne provjere ARM-a i pretpregleda koji je samo izradio resurse. Izričito odobren
rezervni pokušaj u West US 3 zatim je blokiralo ograničenje dodjele resursa na strani usluge;
nije stvorena rezervna grupa. Daljnji pokušaji dodjele resursa obustavljeni su. Azureova
podrška mora riješiti to ograničenje; promjena identiteta, regija ili API-ja
nije zaobilazno rješenje.

Na zahtjev korisnika otkazane su obje izvorne ARM orkestracije
i potvrđeno je njihovo otkazivanje. Dovršeni dodatni resursi isprva su zadržani `Canceled`radi pregleda. Korisnik je naknadno odobrio brisanje samo preostale
maloprodajne grupe za provjeru valjanosti i izričito zadržao namjensku grupu Chat Foundry.
Brisanje maloprodajne grupe dovršeno je, a naknadna izričita provjera postojanja potvrđuje
da grupa ne postoji. Zadržana grupa Foundry i dalje postoji; provjerene su i utvrđene kao nepostojeće svih šest izvornih
privremenih grupa te neiskorištena rezervna grupa.
Završna provjera bila je samo za čitanje: brisanje nije ponovno poslano, nijedna meko izbrisana stavka
nije trajno uklonjena i nije pokušana dodatna dodjela resursa. Zadržani resursi Foundryja
i dalje mogu stvarati troškove; podaci o naplati za izbrisane resurse mogu kasniti.
The

Stvaranje novog primarnog računa/za ocjenjivača i potpuni kostur u više regija i dalje nisu
**certificirani.**. Zadržana implementacija Chat Foundryja nije bila predmet postupka.

Ponovno upotrebljivi [sintetički alat za provjeru](../../../examples/retail-multiagent-arm-template/verify_inference.py)
zahtijeva sve četiri implementacije i ne prolazi ako neka nedostaje. Njegovi odgovori,
oblik ugrađivanja, HTTPS odredište, odbijanje preusmjeravanja i provjere uklanjanja osjetljivih podataka
obuhvaćeni su paketom testova za maloprodaju. Uspješan HTTP odgovor bez očekivanog
dovršenog teksta, pozitivne upotrebe ili potrebnog oblika vektora ne smatra se prolazom.

### Potpuna izgradnja slike razvojnog spremnika

Potpuna slika značajki uspješno se izgrađuje na **Pythonu 3.15 Bookworm**. Pokušaj s
Trixiejem otkrio je dva nedostatka postavljanja: značajka Docker zahtijevala je odabir
Docker CE (`moby: false`), a Azure CLI paket distribucije imao je
neispravne `monitor` uvoze. Bookworm instalira Azure CLI `rdbms` paket tvrtke Microsoft s vlastitim okruženjem za Python; CLI-ju i aplikaciji nije potrebna
ista verzija tumača. Neobavezna instalacija paketa Node također je
prilagođena kako bi se izbjegao nepotrebni, neuspješan put do registra npm.
Uspješno izgrađena slika

prijavljuje Python aplikacije
`sha256:903a6ae5a5f692894b1ff01ba1e3997f7fb2632aea9f5402eee15a22ef290a8b`.
verzije 3.15.2, Azure CLI **3.15.2**, verzije 2.94.1, **2.94.1**, a CLI-jev zapakirani Python
verzije 3.14.10. Verzija zakrpe Pythona u slici razvojnog spremnika razlikuje se od **3.14.10**. zasebno testiranih slika aplikacija 3.15.3; ista oznaka manje verzije
ne znači da je izdanje zakrpe jednako.
The

zadana naredba nakon stvaranja i dalje ne uspijeva zbog TLS rukovanja s domaćinom datoteka javnog PyPI-ja na ovoj mreži za provjeru valjanosti **Uz izričito odabran
javni zrcalni poslužitelj s provjerenim certifikatom, naredba nakon stvaranja i stroga kompilacija radionice**. uspješno prolaze. U tom izvođenju
, pomoć za MySQL i stvarna kompilacija Bicepa
također uspješno prolaze. Zrcalni poslužitelj nije obvezan i nije ugrađen u zadanu konfiguraciju; pogledajte `az monitor --help`vodič za
razvojni spremnik.
Nije onemogućena provjera certifikata. [The](../docs/chapter-01-foundation/dev-containers.md).
Izgradnje su koristile izvezeni javni checkout bez Gita,

stanja oblaka, korisničkih profila,/SSH agenata, autentifikacije registra, privatnih datoteka okruženja ni montirane
Docker utičnice glavnog računala. Nije pokrenut nijedan privilegirani spremnik. Obuhvaćeni su instalacija značajke Docker
i klijentski alati; ponašanje privilegiranog demona Docker-in-Docker i
interaktivno pokretanje VS Codea
u Codespacesu nisu/certificirani **ovim provjerama.** Prikvačeni vanjski izvori i opseg provjere valjanosti

### Dodatna vanjska provjera koristi točno ove javne commitove, a ne promjenjivu granu.

The
Nazivnik je **20 jedinica aplikacije koje se mogu implementirati**: zasebno deklariranih
usluge se broje zasebno, dok se kombinirana API/i frontend slika broje jednom.
Kompilacija izvornog koda, izrada slike spremnika, lokalna HTTP provjera i implementacija na Azureu
različite su razine dokaza; nijedna ne zamjenjuje sljedeću.

| Vanjski repozitorij | Arhiviran | Jedinice | Fiksirana javna predaja |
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

Arhivirani izvori ostaju povijesne reference bez obzira na to uspije li
izgradnja. Pet planova u nastavku odnosi se samo na održavane reference i ne
daje odobrenje za izvršavanje u oblaku ni izmjene njihova izvornog koda.

**Dovršeno je jedanaest od 20 provjera na razini jedinica:** četiri slike spremnika, dvije C# API
kompilacije izdanja i pet međuizgradnji Java modula/testova (sedam testova prošlo je).
Samo je Go slika upotrijebila zadani put paketa; ostale tri uspješne
slike upotrijebile su izričito navedeni javni Pythonov zrcalni poslužitelj. Oba C# API-ja zahtijevala su
alternativnu službenu NuGetovu krajnju točku v2. Ovo nije jedanaest uspješnih prolazaka cjelovitih aplikacija
ni implementacija na Azureu. Rezultat za Search obuhvaća njegovu pozadinsku sliku, ne i
pakiranje frontenda ni kuke za implementaciju.

Preostalih **devet jedinica nije dovršeno**. Preuzimanja zadane Pythonove konfiguracije nisu uspjela zbog
TLS-a poslužitelja javnih datoteka; npm je i dalje javljao interne pogreške instalacije ili neuspjeh TLS-a
uz uključenu provjeru certifikata i odabran TLS 1.2. Izlazni kod npm-a
nula nije prihvaćen kao uspjeh kad su nedostajali potrebni alati za izgradnju.
Arhivirani Pythonov API za todo ima i neovisan nedostatak ovisnosti za testiranje:
u deklariranim zahtjevima nedostaje `httpx`, pa je prikupljanje testova zakazalo prije bilo kakve
radnje testiranja ili baze podataka.

### Vanjski dokazi izgradnje na razini jedinica

Putevi izvornog koda u nastavku relativni su u odnosu na fiksirane javne repozitorije. Jezične
naredbe izvodile su se unutar jednokratnih Linux spremnika, u navedenim direktorijima;
Java naredbe izvodile su se iz korijena repozitorija. Redci sa slikama odnose se na
`docker build -f Dockerfile .` iz navedenog javnog konteksta, uz Dockerovu konfiguraciju klijenta bez vjerodajnica i bez montiranja njegova priključka u
spremnik. Nije mijenjan kod uzvodne aplikacije. Kopije Pythonova Dockerfilea upotrijebile su
samo prilagodbu prijenosa paketa.
Samo je prilagođen prijenos paketa.
Deklarirane SDK verzije vanjskih izvora/osnovne/i runtime verzije testirane su, nisu
modernizirane niti certificirane prema trenutačnoj osnovnoj verziji lokalnog izdanja ovog kolegija.

| Jedinica | Put izvornog koda | Naredba i ishod |
|---|---|---|
| Node todo web | `src/web` | `npm ci --include=dev`: izlazni kod 0 uz internu npm pogrešku rukovatelja izlaza; `npm run build`: izlazni kod 127, nedostaje `tsc` |
| Node todo API | `src/api` | Isti ishod instalacije; `npm run build`: izlazni kod 127, nedostaje predizgradnja `eslint` |
| C# SQL API | `src/api` | `dotnet restore Todo.Api.csproj --configfile /workspace/NuGet.Config` i `dotnet build Todo.Api.csproj -c Release --no-restore`: oba s izlaznim kodom 0, dva upozorenja o vrijednosti null |
| C# SQL web | `src/web` | `npm ci --include=dev`: izlazni kod 0 uz internu pogrešku; `npm run build`: izlazni kod 127, nedostaje `tsc` |
| C# Function API | `src/api` | Isto vraćanje paketa uz izričitu konfiguraciju: izlazni kod 0; `dotnet build Todo.Api.csproj -c Release -p:RestoreSources=https://www.nuget.org/api/v2/`: izlazni kod 0, uključujući vraćanje generiranog WorkerExtensionsa |
| C# Function web | `src/web` | `npm ci --include=dev`: izlazni kod 0 uz internu pogrešku; `npm run build`: izlazni kod 127, nedostaje `tsc` |
| Python todo API | `src/api` | Zadana izgradnja Dockerom: TLS pogreška PyPI-ja. Izgradnja uz zrcalni poslužitelj `pip install -r requirements.txt -r requirements-test.txt`: izlazni kod 0; `pytest -s -q tests`: izlazni kod 4 tijekom uvoza, nedostaje `httpx`. Nije uspješno izrađena slika uz zrcalni poslužitelj |
| Python todo web | `src/web` | `npm ci --include=dev`: izlazni kod 0 uz internu pogrešku; `npm run build`: izlazni kod 127, nedostaje `tsc` |
| Store Node | `node-service` | Izgradnja Dockerfilea: izlazni kod 1 na `npm install`; nema slike |
| Store Python | `python-service` | Izgradnja kopije Dockerfilea uz zrcalni poslužitelj: izlazni kod 0 |
| Store Go | `go-service` | Izgradnja zadanog Dockerfilea: izlazni kod 0; lokalni `GET /inventory?id=smoke` izoliran od mreže vratio je očekivani standardni odgovor |
| Kombinirana AI Chat slika | `src` | Izgradnja kopije Dockerfilea uz zrcalni poslužitelj: izlazni kod 1 pri postavljanju NodeSourcea/APT nakon Pythonovih ovisnosti. Zasebno pokretanje pnpm-a nije uspjelo zbog stroge provjere TLS-a; izgradnja frontenda nije dosegnuta |
| Kombinirana AI Agents slika | `src` | Iste faze izgradnje slike i pogreške pri pokretanju pnpm-a; izgradnja frontenda nije dosegnuta |
| Pozadinska slika Searcha | `app/backend` | Izgradnja kopije Dockerfilea uz zrcalni poslužitelj: izlazni kod 0; frontend, testovi, kuke i provjera u oblaku nisu pokrenuti |
| Slika Contoso Chat API-ja | `src/api` | Izgradnja kopije Dockerfilea uz zrcalni poslužitelj: izlazni kod 0; nije bilo zaključivanja/procjena |
| Java API gateway | `src/spring-petclinic-api-gateway` | `mvn -B -f src/pom.xml -pl spring-petclinic-api-gateway -am test`: izlazni kod 0, četiri testa |
| Java customers | `src/spring-petclinic-customers-service` | Ista Mavenova naredba s `-pl spring-petclinic-customers-service`: izlazni kod 0, jedan test |
| Java vets | `src/spring-petclinic-vets-service` | Ista Mavenova naredba s `-pl spring-petclinic-vets-service`: izlazni kod 0, jedan test |
| Java visits | `src/spring-petclinic-visits-service` | Ista Mavenova naredba s `-pl spring-petclinic-visits-service`: izlazni kod 0, jedan test |
| Java chat-agent | `src/spring-petclinic-chat-agent` | Ista Mavenova naredba s `-pl spring-petclinic-chat-agent`: izlazni kod 0; testovi nisu prijavljeni niti je pozvan model |

Pet todo frontenda/i API-ja koji nisu prošli npm kompilaciju upotrijebili su
`npm ci --include=dev` s `NODE_OPTIONS=--tls-max-v1.2` uz i dalje uključenu strogu provjeru SSL-a. Zajednički
pokušaj `npm install -g pnpm@10.6.0` za dva AI
brza početna vodiča završio je izlaznim kodom 1 zbog upozorenja o TLS rukovanju. Provjere sintakse i dovršene
instalacije ovisnosti ne računaju se kao uspješne izgradnje aplikacije.

Alternativni Pythonov izvor bio je
`https://pypi.tuna.tsinghua.edu.cn/simple`, odabran izričito s
`--index-url` u čistim radnim prostorima za izgradnju, a nikad kao trajna postavka računala.
Provjera certifikata ostala je uključena. Javni zrcalni poslužitelj zasebna je
odluka o povjerenju u opskrbu paketima, a ne način slanja privatnih ovisnosti ili
podataka aplikacije; za vlastiti rad upotrijebite izvor koji je odobrila organizacija.

Obje C# izgradnje koristile su spremnike sa .NET 8 SDK-om i privremeni `/workspace/NuGet.Config`
čiji je popis izvora paketa sadržavao samo `https://www.nuget.org/api/v2/`.
Izgradnja Functiona također je izričito navela taj izvor za vraćanje generiranog
WorkerExtensionsa. Te privremene postavke nisu uvrštene u uzvodni repozitorij.
Uspješna kompilacija arhiviranih izvora nije potvrda podrške za njihovo izvođenje.

Nisu pokretane vanjske AZD kuke, implementacije u oblaku, pozivi modela, izmjene zajedničkih baza podataka
niti povlašteni testovi tijekom izvođenja. Java kompilacija/i testovi ne potvrđuju njezine
slike spremnika ni usluge. Go HTTP provjera jedina je vanjska provjera usluge
tijekom izvođenja; preostale uspješne provjere obuhvaćaju samo izgradnje/i testove.

### Vanjski plan implementacije: Store API na Container Apps

Upotrijebite novu namjensku grupu u zasebno odobrenoj regiji. Osnovna konfiguracija zahtijeva
privatni registar, jedno okruženje Container Apps, tri usluge, Log Analytics,
Application Insights, Cosmos DB, bazu podataka za narudžbe/u spremniku i stanje Dapr.
Maksimalna vrijednost automatskog skaliranja Cosmosova spremnika iznosi 4.000 RU/s. Za prvo testiranje isključite neobavezni API
Management umjesto da prihvatite njegovu zadanu vrijednost u Bicepu.

Prije dodjele resursa razriješite parametre korisničkog imena/i lozinke uzvodnog registra
te komponentu stanja koja se temelji na ključu Cosmos. Dajte prednost dohvaćanju iz registra putem ograničenog identiteta kojim se upravlja te podržanom pristupu stanju Dapr utemeljenom na Entri. Nemojte zapisivati vjerodajnice u
datoteku parametara ni neprimjetno mijenjati vanjski predložak pa ga nazivati provjerenim.
Ovaj plan prije odobrenja zahtijeva zasebno pregledanu konfiguraciju bez lozinke.
Zatim
izradite/i pošaljite tri slike, provjerite pregledani predložak i pretpregled,
implementirajte i testirajte `/`, `/inventory?id=smoke`, kao i izričito odobrene sintetičke
zapise narudžbi/i čitanja. Zadržite sve resurse do korisničkog pregleda; izbrišite samo točno određenu
namjensku grupu nakon zasebnog odobrenja čišćenja.

### Vanjski plan implementacije: brzi početni vodič za AI Chat

Upotrijebite novu grupu i AI projekt, a ne zadržani projekt kolegija. Uzvodna
osnovna konfiguracija uključuje AI račun/i projekt te implementaciju chata, Storage, registar,
nadzor, okruženje Container Apps/i aplikaciju, identitet radnog opterećenja te dodjele uloga.
Search nije obvezan i po zadanim je postavkama isključen. Provjerite verziju/modela/i kapacitet
u aktualnom regionalnom katalogu umjesto da pretpostavite kako su zadane vrijednosti i dalje
primjerene.

Pregledajte `preup` provjeru okruženja i `postdeploy` skripte prije pokretanja
`azd up`. Potvrdite regiju, kvotu modela, dopuštenja za dodjelu uloga i pristup radnog opterećenja bez ključa; bilježenje sadržaja GenAI-ja ostavite isključenim. Nakon
provjere predloška
i pretpregleda te izričitog odobrenja implementacije, testirajte korijenski URL sučelja i/sintetički
zahtjev s dovršenim izlazom. Zadržite nove resurse do `/chat` pregleda; za čišćenje je potrebno odobrenje za točno određenu grupu, uključujući ponašanje mekog brisanja.
Za brisanje je potrebno zasebno odobrenje za točno određenu grupu.

### Vanjski plan implementacije: brzi početni vodič za AI Agents

Upotrijebite drugu novu grupu/i projekt u regiji koju dopušta fiksirana Bicepova konfiguracija
(`eastus`, `eastus2`, `swedencentral`, `westus`, ili `westus3`), ovisno o trenutačnoj
dostupnosti/modela agenta. Osnovna konfiguracija obuhvaća AI račun/i projekt, model,
Storage, registar, nadzor, jedno okruženje Container Apps/i aplikaciju, identitet radnog opterećenja
te dodjele uloga. Neobavezni Search i ugrađivanja isključeni su prema zadanim postavkama.
Postavke zamjenskog modela u datoteci parametara i Bicepu razlikuju se; razriješite ih izričito.

Pregledajte sve AZD kuke, isključite praćenje sadržaja poruka, provjerite odabrani
model,/verziju,/SKU,/kapacitet i pripremite pretpregled koji samo stvara resurse prije odobrenja.
Zatim dodijelite resurse/i implementirajte pregledanim `azd up` tijekom rada, testirajte `/`, a zatim isprobajte
krajnju točku primjera `/agent` sa sintetičkim ulazima. Procjena agenta ili
tijekovi red-team testiranja zasebne su operacije koje se naplaćuju, a ne automatske
provjere. Zadržite resurse i stanje sintetičkih testova do pregleda; čišćenje
zahtijeva zasebno odobrenje za točno određeni opseg.

### Vanjski plan implementacije: demonstracija Search + OpenAI

Najprije odaberite ciljnu platformu: zadane postavke fiksiranog Bicepa koriste App Service s planom
B1, iako README spominje Container Apps. Početni plan obuhvaća jedan
novi plan B1,/Web App, Basic Search, implementacije OpenAI chata/i ugrađivanja, Storage te
nadzor. Neobavezne značajke Speech, povijest u Cosmosu, procjena i unos iz oblaka ostavite
isključenima. Izričito odaberite aktualne nazive modela, verzije, nazive implementacija, SKU-ove i
kapacitete; zamjene vrijednosti u njegovu okruženju nisu provjerene zadane postavke implementacije.

Pregledajte AZD kuke i ponašanje indeksiranja, koristite samo generirane dokumente te potvrdite
Entra uloge za pristup aplikacije uslugama Search,/OpenAI i/Storage. Nakon regionalnih provjera,
provjere/pretpregleda i odobrenja implementacije pokrenite pregledani `azd up`, provjerite
`/`, a zatim provjerite sintetički `/chat` odgovor s očekivanim citatima. Nikad ne stavljajte
privatne dokumente u direktorij početnih podataka. Search može stvarati troškove čak
i nakon prekinute implementacije. Zadržite namjensku grupu radi pregleda, a
odobrenje za čišćenje točno određenog opsega zatražite kasnije.

### Vanjski plan implementacije: Java na Container Apps

Upotrijebite novu namjensku grupu u regiji koju dopušta uzvodna konfiguracija. Osnovna konfiguracija obuhvaća
registar, identitete, podmrežu VNet/a, okruženje Container Apps i tri upravljane Java
komponente, pet usluga aplikacije, MySQL Flexible Server/bazу podataka, nadzor i
OpenAI. Zadane postavke baze podataka: B1ms Burstable, 20 GB, sedmodnevna sigurnosna kopija i bez visoke dostupnosti.
Prije odabira konfiguracije implementacije pregledajte zastarjelu zadanu vrijednost ugrađivanja i datirane slike s obzirom na trenutačni životni ciklus
i podršku za slike.

Najprije razriješite još jedno nepodudaranje: parametri odabiru datirane unaprijed izgrađene MCR
slike, dok `azure.yaml` opisuje izgradnje iz izvornog koda, a prilagođeni `up` tijek rada
samo dodjeljuje resurse. Izričito odaberite unaprijed izgrađene slike ili slike izgrađene iz izvornog koda; nijedan
put nije certificiran Mavenovom izgradnjom. Prije odobrenja razriješite i inicijalizaciju administratorske lozinke
te široko pravilo vatrozida baze podataka za Azure usluge.
Dajte prednost pristupu bazi podataka bez lozinke/za inicijalno postavljanje, gdje je podržan; prema ovom planu nije dopuštena nikakva lozinka
u datoteci ni u naredbenom retku koji sadrži tajnu. Nakon tih
odluka pregledajte hookove, provjerite/pretpregled, implementirajte odabrani put slike i
testirajte pristupnik te rute Petclinica samo za čitanje. Poziv sintetičkog chat-agenta zasebna je
provjera modela. Sačuvajte sve za pregled; naknadno čišćenje mora biti
ograničeno na izričito odobrenu grupu, a ne na ponovno korištene vanjske resurse.

## Granice dokumentacije i pokrivenosti

Postojeći skup jediničnih testova provjere poveznica prolazi, a stroga izrada radionice MkDocs
prolazi nakon vraćanja `requirements-dev.txt` u izoliranom okruženju.
Završna izvanmrežna provjera engleske verzije prijavljuje **67 datoteka, 725 lokalnih poveznica i nula pogrešaka**;
; 272 vanjska URL-a popisana su, ali nisu dohvaćena.

Engleska poglavlja sadrže djelomične isječke za Bicep,/YAML i/Pythonovu integraciju, ručne
naredbe i neovisno održavane vanjske predloške. To **nisu svi
samostalne aplikacije koje se mogu pokrenuti**. Nemojte izvršavati svaki ograđeni blok kao skriptu
niti opisivati vanjske projekte kao provjerene ovim lokalnim testovima. Postojeće datirane
studenske recenzije ostaju povijesni dokazi, a ne novoizvršeni prosinački testovi.

Početni popis ograđenih blokova u korijenskom README-u, engleskim poglavljima,
resursima i radionici pronašao je **42 Pythonova bloka**, koje Python 3.13 može parsirati pomoću
`ast.parse`. Time se provjerava
samo sintaksa, a ne uvozi, kompatibilnost usluga, nedostajući okolni kod aplikacije,
vjerodajnice ni ponašanje tijekom izvođenja. Isti popis obuhvaća 105 Bicepovih
isječaka, 59 YAML blokova i 474 obična Bash bloka; nisu masovno izvršavani.
Bashove skripte za postavljanje/maloprodajnog sustava i skripta za postavljanje u PowerShellu prolaze sintaktičke provjere.
Početna revizija nije izradila sliku razvojnog spremnika/ni njegove značajke od početka do kraja;
rezultati naknadne provjere razlikuju izradu slike od ispravnog rada alata i izvršavanja
nakon izrade.

Generirane datoteke `translations/` i `translated_images/` ne uređuju se.
U ovom zapisu provjere ne smiju se nalaziti aktivne vjerodajnice, ispisi okruženja, identifikatori računa ni
nizovi za povezivanje.

Svih deset vanjskih repozitorija povezanih s indeksom primjera dostupno je. Pet ih je
arhivirano: četiri poveznice na `todo-*` i poveznica na `contoso-chat`. Sada su izričito označeni kao
povijesne reference; brzi početak u korijenskom direktoriju koristi lokalni Flask API koji se održava.
Gore navedeni dokazi o fiksnoj verziji izrade ne potvrđuju da se pet održavanih
vanjskih aplikacija može implementirati ili pokrenuti od početka do kraja.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->