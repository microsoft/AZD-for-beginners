# Záznam o overení vzorových projektov

Dátum kontroly: **10. decembra 2026**. Tento záznam rozlišuje spustiteľné lokálne
aplikácie od základných štruktúr infraštruktúry, ilustračných fragmentov lekcií a
externých projektov. Úspešné zostavenie alebo test s použitím simulácií nedokazuje úspešné nasadenie.

## Plán a východiskové verzie

1. Skontrolovať verejné údaje o vydaniach a podporované životné cykly runtime prostredí/modelov.
2. Podľa potreby aktualizovať štyri lokálne aplikácie a maloobchodnú infraštruktúru.
3. Spustiť cielené testy aplikácií, zostavenia kontajnerov, overenie infraštruktúry,
   kontroly anglických odkazov a zostavenie workshopu v striktnom režime.
4. Vykonať izolované testy v Azure tam, kde to umožňuje autentifikácia, regionálna kvóta a
   sieťový prístup; prekážky výslovne zaznamenať.
5. Pred odoslaním pull requestu skontrolovať diff, či neobsahuje prihlasovacie údaje.

Aktuálne stabilné vydanie azd je
[1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
Vývojový kontajner má pevne nastavenú túto verziu hlavného CLI; `azd:0` značka funkcie má
samostatnú verziu. Minimálna verzia hlavného CLI pre balík Foundry, **1.37.0**, zostáva
minimálnou požiadavkou, nie tvrdením, že ide o najnovšie vydanie.

Vydanie 1.40.2 zachováva úvodzovky, spätné lomky a nové riadky pri nahrádzaní/premenných prostredia v Bicep
Terraform. Znova spustite `azd pipeline config` pre existujúce pipeline
a skontrolujte znovu vygenerované spracovanie premenných. Podpora poskytovateľov rozšírení v
`azd infra generate` je vo fáze **preview**, a nie je požiadavkou pre tieto vzorové projekty.

| Závislosť | Overené aktuálne vydanie | Zdroj projektu |
|---|---|---|
| Python | 3.15.3 v testovaných obrazoch aplikácií | [Stiahnutie Pythonu](https://www.python.org/downloads/) |
| Node.js | 26 LTS | [Vydania Node.js](https://nodejs.org/en/about/previous-releases) |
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

Metadáta registra nie sú dôkazom inštalácie. Pri prvej inštalácii závislostí sa použil
index, v ktorom chýbali najnovšie verzie OpenAI. Verejný PyPI uvádzal verziu 3.66.0, ale pri prístupe ku koncovému bodu
metadát/stiahnutia jeho wheel balíka z overovacieho hostiteľa zlyhal TLS handshake.
Tá istá **oficiálna značka vydania 3.66.0 na GitHube** sa úspešne nainštalovala a prešla
`pip check`, šiestimi regresnými testami so simuláciami aj živou inferenciou. Žiadne kontroly certifikátov
neboli vypnuté. Štandardný postup inštalácie z PyPI je naďalej závislý od
prístupu vašej siete k CDN balíkov.

## Matica aplikácií a infraštruktúry

| Vzorový projekt | Rozsah | Stav overenia |
|---|---|---|
| [Flask API](../../../examples/container-app/simple-flask-api) | CRUD aplikácia v pamäti | Obraz Python 3.15 pre AMD64, cielené regresné testy CRUD, skutočné lokálne aj nasadené CRUD cez HTTP, konzistentnosť závislostí, Bicep, azd preview a úplné nasadenie v Azure prešli |
| [Microservices](../../../examples/container-app/microservices) | Brána a API produktov iba na čítanie | Obrazy Node 26/Python 3.15, cielené regresné testy, skutočná obnova po zlyhaní HTTP/Bicep, preview v Azure/nasadenia, skutočné prijímanie požiadaviek na serveri a tri korelované operácie medzi službami prešli |
| [Database](../../../examples/database-app) | Flask, ODBC, Azure SQL, App Service | 26 regresných testov kontajnera, natívne ODBC 18, Gunicorn bez oprávnení root, Bicep/schéma, preview v Azure a nasadenie vo West US 3 prešli. Prešli aj dve inicializácie, overenie piatich uložených produktov a správnej SQL identity cez nové pripojenie a skutočné HTTP čítania pomocou spravovanej identity |
| [Chat](../../../examples/azure-openai-chat) | Lokálne CLI, projekt Foundry bez hesla/model | Šesť regresných testov, konzistentnosť závislostí, Bicep, overenie šablóny Azure, azd 1.40.2 preview/balenie/provisioning, živá inferencia a história konverzácie prešli |
| [Retail](../../../examples/retail-multiagent-arm-template) | Infraštruktúra a zástupné časti hello-world | Nasadenie štandardnej úrovne/v jednom regióne West US 3 a obe HTTP kontroly zástupných častí prešli. Následne prešlo 11 regresných testov súkromia modelu/odpovedí/a skutočná inferencia inventára/embeddingov; úplný provisioning vo viacerých regiónoch zostáva zablokovaný, ako je podrobne uvedené nižšie |

Predvolený model chatu `gpt-6.1-sol` (`2026-09-29`) a predvolený model inventára pre Retail
`gpt-5.4-mini` (`2026-03-17`) boli uvedené ako `GenerallyAvailable` v katalógu
regiónu East US 2. Embeddingy pre Retail používajú `text-embedding-3-small` verziu `1`, nie starší
embeddingový model Ada. Ide o pozorovanie platné v danom čase, nie o prísľub dostupnosti
v každom regióne alebo predplatnom. Pred provisioningom overte každý región samostatne a vylúčte
zastarané/vyradené verzie.

Nový vyhradený účet Foundry/projekt/model boli úspešne vytvorené. Skutočná
inferencia v1 bez hesla vrátila požadované slovo s vykázaným použitím 31 tokenov;
druhá požiadavka správne použila predchádzajúci kontext konverzácie. Účet uvádza
`disableLocalAuth: true`. Žiadny API kľúč nebol získaný ani uložený.

Test Retail ukazuje, prečo úspešné overenie ARM a kvóta modelu
nie sú rezerváciou kapacity: Search v East US 2 vrátil `InsufficientResourcesAvailable`.
Neúspešná operácia bola preskúmaná. S výslovným súhlasom používateľa sa následne úspešne
vykonal samostatný test štandardnej úrovne vo West US 3/v jednom regióne. Koncové body zástupných častí
oboch testov boli skontrolované a zdroj Search pri úplnom opakovanom pokuse
hlásil úspešný provisioning štandardnej úrovne. Tieto úvodné testy neoverili
provisioning vo viacerých regiónoch, inferenciu inventára/embeddingov ani funkčnú
aplikáciu agenta. Následné overenie uvedené nižšie pridáva skutočné volania inventára a embeddingov,
netvrdí však, že aplikácia agenta funguje.

Úplná kontrola predvolených modelov zachytila aj skutočné chyby konfigurácie: aktuálny
model inventára chýbal vo West US 2 a vybrané regionálne SKU embeddingov
chýbalo vo France Central. Predvolené nastavenia teraz používajú West US 3 pre inventár a
`GlobalStandard` pre embeddingy. Všetky kontroly štyroch predvolených modelov/verzií/SKU a celkovej
kvóty prešli vo všetkých troch nakonfigurovaných regiónoch. Globálne spracovanie
neznamená, že údaje zostávajú v regióne účtu.

Aktualizácia telemetrie mení správanie, nejde len o zvýšenie verzie závislosti: SDK sa musia spustiť
pred importom svojich webových frameworkov. Tranzitívny graf závislostí OpenTelemetry v Node
vyžadoval aj zdokumentované kompatibilné prepísania API/exportéra; nekritické miešanie
generácií poskytovateľov spôsobilo nefunkčné trasovanie. Túto situáciu teraz pokrývajú regresné testy so skutočnými spanmi SDK
a znovu zostavené obrazy v Azure vysielali serverové spany oboch služieb so spoločnými
ID operácií. Jednoduchý príklad Flask naďalej zapisuje iba na stdout; zdroj Insights
túto aplikáciu automaticky neinstrumentuje.

Cloudový test SQL odhalil dve chyby, ktoré simulované čítania neodhalili.
Používateľ databázy musí byť namapovaný na **ID klienta**, spravovanej identity a pripojenie ODBC
musí vlastniť jedinú transakciu s explicitným potvrdením. Vnorené
`BEGIN TRANSACTION` predtým zaznamenalo úspech bez trvalého uloženia schémy,
počiatočných riadkov ani používateľa. Stavové regresné testy teraz pokrývajú potvrdenie aj vrátenie transakcie.
Znovu zostavený obraz dokončil inicializáciu dvakrát; nové správcovské pripojenie
potom overilo presne päť trvalo uložených riadkov a používateľa SQL s ID klienta.
Spravovaná identita nasadenej aplikácie vrátila očakávanú odpoveď o stave, päť
produktov s presnými poľami JSON a cenami, zodpovedajúce detaily produktu a
správnu odpoveď 404 pre neexistujúci produkt. V SQL je zapnutá výlučná autentifikácia cez Entra a
autentifikácia správcu registra je vypnutá.

Prvý región SQL vrátil `ProvisioningDisabled`; výslovne schválený
opakovaný pokus vo West US 3 bol úspešný. Adresa HTTPS proxy overovacieho hostiteľa sa tiež
líšila od adresy jeho SQL pripojenia. Na inicializáciu bola povolená iba presná adresa klienta
pozorovaná službou SQL; nebol zverejnený žiadny token, adresa ani nespracovaná chyba pripojenia.
Tieto údaje zostali nezverejnené.

Vyhradené zdroje Foundry sú na žiadosť používateľa zachované a môžu
naďalej vytvárať náklady. Vyčistenie všetkých šiestich ostatných skupín testovacích zdrojov bolo
schválené a odoslané. Teraz je potvrdené, že všetkých šesť pôvodných dočasných skupín
neexistuje, vrátane skupiny mikroservisov, ktorej odstránenie predtým čakalo na dokončenie. Zdroje Retail z následného overenia
boli pôvodne zachované na kontrolu; ich samostatne schválené
vyčistenie je teraz dokončené a neprítomnosť skupiny bola overená. Potvrdená je aj neprítomnosť nepoužitej
záložnej skupiny. Vyhradené zdroje Foundry pre chat
zostávajú zachované. Žiadne nesúvisiace skupiny zdrojov neboli cieľom operácií.

## Rozsah následného overenia a bezpečné plány nasadenia

Následné overenie používa generovaný testovací text a čistý verejný zdrojový kód, nie súkromné
údaje aplikácie. Verejné dôkazy zahŕňajú verzie balíkov, verejné ID commitov,
kontroly a výsledky; nezahŕňajú prihlasovacie údaje, súkromné koncové body, identifikátory účtov a
zdrojov, nespracované výpisy prostredia, text modelu ani hodnoty vektorov.

Zostavenia a lokálne testy sú oddelené od cloudového nasadenia. Päť externých
plánov nasadenia uvedených nižšie **nebolo vykonaných ani schválených na provisioning**; každý
vyžaduje nové kontroly dostupnosti služieb, kvót, oprávnení a súkromia.

### Skutočné volania inventára a embeddingov Retail

Izolovaný pokus vo viacerých regiónoch vytvoril nasadenie inventára vo West US 3
a nasadenie embeddingov vo France Central. Model inventára správne
odpovedal na otázku o vymyslenom produkte/SKU dokončenou odpoveďou a kladným použitím
tokenov. Model embeddingov vrátil dva jednoznačne indexované, konečné, nenulové
vektory s **1 536 rozmermi**, s kladným použitím. Obe volania používali krátkodobé
tokeny Entra v pamäti procesu; žiadny API kľúč nebol získaný.

Štandardná základná štruktúra v East US 2 sa aj po
úspešnom overení ARM a preview obmedzenom na vytvorenie stretla s nedostatkom kapacity Search. Výslovne schválený
záložný pokus vo West US 3 následne zablokovalo obmedzenie provisioningu na strane služby;
nevytvoril žiadnu záložnú skupinu. Ďalšie pokusy o provisioning sa zastavili. Podpora Azure
musí toto obmedzenie vyriešiť; zmena identít, regiónov alebo API
nie je riešením.

Na žiadosť používateľa boli obe pôvodné orchestrácie ARM zrušené a
potvrdené ako `Canceled`. Dokončené zdroje z následného overenia boli pôvodne zachované
na kontrolu. Používateľ následne schválil odstránenie iba zostávajúcej
overovacej skupiny Retail a výslovne ponechal vyhradenú skupinu Foundry pre chat.
Odstránenie Retail bolo dokončené a následná výslovná kontrola existencie potvrdzuje,
že skupina neexistuje. Zachovaná skupina Foundry zostáva prítomná; všetkých šesť pôvodných
dočasných skupín a nepoužitá záložná skupina boli tiež skontrolované a neexistujú.
Záverečná kontrola bola iba na čítanie: žiadne odstránenie nebolo odoslané znova, žiadne predbežne odstránené položky
neboli definitívne vymazané a neuskutočnil sa žiadny ďalší pokus o provisioning. Zachované zdroje Foundry
môžu stále vytvárať náklady; fakturačné záznamy pre odstránené zdroje sa môžu aktualizovať s oneskorením.

Vytvorenie nových účtov primary/grader a úplná základná štruktúra vo viacerých regiónoch zostávajú
**necertifikované**. Zachované nasadenie Foundry pre chat nebolo cieľom operácií.

Opakovane použiteľný [syntetický nástroj na základnú kontrolu](../../../examples/retail-multiagent-arm-template/verify_inference.py)
vyžaduje všetky štyri nasadenia a zlyhá, ak niektoré chýba. Jeho kontroly odpovede,
tvaru embeddingov, cieľa HTTPS, odmietania presmerovaní a začierňovania chýb
pokrýva testovacia sada Retail. Úspešná odpoveď HTTP bez dokončeného očakávaného
textu, kladného použitia alebo požadovaného tvaru vektora sa nepovažuje za úspech.

### Úplné zostavenie obrazu vývojového kontajnera

Úplný obraz so všetkými funkciami sa úspešne zostavuje na **Python 3.15 Bookworm**. Pokus
s Trixie odhalil dve chyby nastavenia: funkcia Docker vyžadovala
výber Docker CE (`moby: false`)a balík Azure CLI danej distribúcie mal
nefunkčné importy `monitor` a `rdbms` . Bookworm inštaluje balík Azure CLI od Microsoftu
s vlastným prostredím Python; CLI a aplikácia nemusia používať
rovnakú verziu interpretera. Voliteľná inštalácia balíkov Node bola tiež
upravená tak, aby sa vyhla zbytočnej neúspešnej ceste cez register npm.

Dokončený obraz bol
`sha256:903a6ae5a5f692894b1ff01ba1e3997f7fb2632aea9f5402eee15a22ef290a8b`.
Hlási Python aplikácie **3.15.2**, Azure CLI **2.94.1**, a Python
pribalený k CLI **3.14.10**. Opravná verzia Pythonu v obraze vývojového kontajnera sa líši od
samostatne testovaných obrazov aplikácií s verziou 3.15.3; zhodná značka vedľajšej verzie
neznamená totožné opravné vydanie.

Predvolený **príkaz po vytvorení naďalej zlyháva pri TLS handshake
verejného súborového hostiteľa PyPI v tejto overovacej sieti**. Pri výslovne vybranom
verejnom zrkadle s overeným certifikátom príkaz po vytvorení aj kompilácia workshopu v striktnom režime
prejdú. Pri tomto spustení prešli aj `az monitor --help`, pomocník pre MySQL a skutočná kompilácia Bicep.
Použitie zrkadla je voliteľné, nie je súčasťou predvolenej konfigurácie; pozrite si
príručku [k vývojovému kontajneru](../docs/chapter-01-foundation/dev-containers.md).
Žiadne overovanie certifikátov nebolo vypnuté.

Zostavenia používali exportovanú verejnú pracovnú kópiu bez stavu Git/cloudu, používateľských profilov,
agentov SSH, autentifikácie registra, súkromných súborov prostredia ani pripojeného
socketu Docker hostiteľa. Nebol spustený žiadny privilegovaný kontajner. Inštalácia funkcie Docker
a klientske nástroje sú pokryté; správanie privilegovaného démona Docker-in-Docker a
interaktívne spustenie VS Code/Codespaces **nie sú** týmito kontrolami certifikované.

### Pevne určené verzie externých zdrojov a rozsah overenia

Následné externé overenie používa tieto presné verejné commity, nie meniacu sa vetvu.
Menovateľom je **20 nasaditeľných aplikačných jednotiek**: samostatne deklarovaných
služieb sa počíta samostatne, zatiaľ čo kombinovaný obraz API/a frontendu sa počíta raz.
Kompilácia zdrojového kódu, vytvorenie obrazu kontajnera, lokálny HTTP smoke test a nasadenie do Azure
predstavujú rôzne úrovne dôkazov; žiadna nenahrádza nasledujúcu.

| Externé úložisko | Archivované | Jednotky | Pripnutý verejný commit |
|---|---|---:|---|
| todo-nodejs-mongo | Áno | 2 | [16695b06631a](https://github.com/Azure-Samples/todo-nodejs-mongo/tree/16695b06631a166eb5dc90ea2f0d52b917578013) |
| todo-csharp-sql | Áno | 2 | [e75277cfae02](https://github.com/Azure-Samples/todo-csharp-sql/tree/e75277cfae02bcae40b6d92d7c3e409163aeef4e) |
| todo-csharp-sql-swa-func | Áno | 2 | [1819829b1ca8](https://github.com/Azure-Samples/todo-csharp-sql-swa-func/tree/1819829b1ca8ee89c3e531d51b2f25d130fbd592) |
| todo-python-mongo-swa-func | Áno | 2 | [693242134bb8](https://github.com/Azure-Samples/todo-python-mongo-swa-func/tree/693242134bb817a92fceacfd9866400f62843142) |
| container-apps-store-api-microservice | Nie | 3 | [ac6a0a4f8ba9](https://github.com/Azure-Samples/container-apps-store-api-microservice/tree/ac6a0a4f8ba9da0a089babf116ecbf41554c1ae7) |
| get-started-with-ai-chat | Nie | 1 | [c7db5d671c90](https://github.com/Azure-Samples/get-started-with-ai-chat/tree/c7db5d671c90e6a8ba8b6441697a48dc15023e99) |
| get-started-with-ai-agents | Nie | 1 | [abf8f3dabb2c](https://github.com/Azure-Samples/get-started-with-ai-agents/tree/abf8f3dabb2c30c004e9851dde0dc10f98aee6b3) |
| azure-search-openai-demo | Nie | 1 | [6ea003962ea1](https://github.com/Azure-Samples/azure-search-openai-demo/tree/6ea003962ea1bd3569eaf0c7d78bc5a111da9219) |
| contoso-chat | Áno | 1 | [028921fe3209](https://github.com/Azure-Samples/contoso-chat/tree/028921fe3209db3216075d34ced6c109de132533) |
| java-on-aca | Nie | 5 | [1d28e490dab3](https://github.com/Azure-Samples/java-on-aca/tree/1d28e490dab382de297c1e676a5142ca5bafb159) |

Archivované zdroje zostávajú historickými referenciami bez ohľadu na to, či sa zostavenie
podarí. Päť plánov nižšie sa týka iba udržiavaných referencií a nepovoľuje
spúšťanie v cloude ani zmeny ich nadradeného kódu.

**Dokončených jedenásť kontrol na úrovni jednotiek:** štyri obrazy kontajnerov, dve C# API
kompilácie vydaní a zostavenia piatich modulov Java/testov (sedem testov prešlo).
Iba obraz Go použil predvolenú cestu balíka; ostatné tri úspešné
obrazy použili explicitné verejné zrkadlo Pythonu. Obe C# API vyžadovali
alternatívny oficiálny koncový bod NuGet v2. Nejde o jedenásť úspešných testov
aplikácie od začiatku do konca ani o úspešné nasadenia do Azure. Výsledok Search sa týka obrazu backendu, nie
balenia frontendu ani hákov nasadenia.

Zvyšných **deväť jednotiek sa nepodarilo dokončiť**. Predvolené sťahovanie balíkov Pythonu zlyhalo pre TLS certifikátu verejného súborového úložiska
; npm stále hlásil interné chyby inštalácie alebo zlyhanie TLS
so zapnutým overovaním certifikátov a vybratým TLS 1.2. Kód ukončenia npm
s hodnotou nula sa nepovažoval za úspech, ak chýbali požadované nástroje zostavenia.
Archivované API todo v Pythone má aj nezávislý problém so závislosťou testov:
v jeho deklarovaných požiadavkách chýba `httpx`, takže zhromažďovanie testov zlyhalo ešte pred akýmkoľvek
testom alebo databázovou operáciou.

### Externé dôkazy o zostavení na úrovni jednotiek

Nižšie uvedené cesty k zdrojom sú relatívne k pripnutým verejným úložiskám. Príkazy
jazyka sa spúšťali v jednorazových kontajneroch Linuxu v uvedených adresároch;
príkazy Java sa spúšťali z koreňového adresára úložiska. Riadky obrazov odkazujú na
`docker build -f Dockerfile .` z uvedeného verejného kontextu s konfiguráciou klienta Docker bez autentifikácie a bez pripojenia jeho soketu ku
kontajneru. Kód nadradenej aplikácie sa nezmenil. Kópie Dockerfile Pythonu obsahovali
iba úpravu prenosu balíkov.
Iba úpravu prenosu balíkov.
Deklarované verzie SDK/základného/prostredia na spustenie externých zdrojov sa otestovali, nie
modernizovali ani certifikovali podľa aktuálnej lokálnej základnej verzie tohto kurzu.

| Jednotka | Cesta k zdroju | Príkaz a výsledok |
|---|---|---|
| Webová aplikácia todo v Node | `src/web` | `npm ci --include=dev`: kód ukončenia 0 s internou chybou obsluhy ukončenia npm; `npm run build`: kód ukončenia 127, chýba `tsc` |
| API todo v Node | `src/api` | Rovnaký výsledok inštalácie; `npm run build`: kód ukončenia 127, chýba prebuild `eslint` |
| C# API pre SQL | `src/api` | `dotnet restore Todo.Api.csproj --configfile /workspace/NuGet.Config` a `dotnet build Todo.Api.csproj -c Release --no-restore`: obe s kódom ukončenia 0, dve upozornenia na nullable |
| C# Webová aplikácia pre SQL | `src/web` | `npm ci --include=dev`: kód ukončenia 0 s internou chybou; `npm run build`: kód ukončenia 127, chýba `tsc` |
| C# API Function | `src/api` | Rovnaké obnovenie s explicitnou konfiguráciou: kód ukončenia 0; `dotnet build Todo.Api.csproj -c Release -p:RestoreSources=https://www.nuget.org/api/v2/`: kód ukončenia 0 vrátane obnovenia vygenerovaného WorkerExtensions |
| C# Webová aplikácia Function | `src/web` | `npm ci --include=dev`: kód ukončenia 0 s internou chybou; `npm run build`: kód ukončenia 127, chýba `tsc` |
| API todo v Pythone | `src/api` | Predvolené zostavenie Dockeru: zlyhanie TLS PyPI. Zostavenie s podporou zrkadla `pip install -r requirements.txt -r requirements-test.txt`: kód ukončenia 0; `pytest -s -q tests`: kód ukončenia 4 počas importu, chýba `httpx`. Zostavenie obrazu s podporou zrkadla sa nepodarilo |
| Webová aplikácia todo v Pythone | `src/web` | `npm ci --include=dev`: kód ukončenia 0 s internou chybou; `npm run build`: kód ukončenia 127, chýba `tsc` |
| Store v Node | `node-service` | Zostavenie Dockerfile: kód ukončenia 1 pri `npm install`; bez obrazu |
| Store v Pythone | `python-service` | Zostavenie kópie Dockerfile s podporou zrkadla: kód ukončenia 0 |
| Store v Go | `go-service` | Predvolené zostavenie Dockerfile: kód ukončenia 0; lokálne `GET /inventory?id=smoke` izolované od siete vrátilo očakávanú predvolenú odpoveď |
| Kombinovaný obraz AI Chat | `src` | Kópia Dockerfile s podporou zrkadla: kód ukončenia 1 pri nastavení APT NodeSource/po závislostiach Pythonu. Samostatné spustenie pnpm zlyhalo pre prísne overovanie TLS; zostavenie frontendu sa nespustilo |
| Kombinovaný obraz AI Agents | `src` | Rovnaká fáza zostavovania obrazu a zlyhania pri spustení pnpm; zostavenie frontendu sa nespustilo |
| Obraz backendu Search | `app/backend` | Zostavenie kópie Dockerfile s podporou zrkadla: kód ukončenia 0; frontend, testy, háky a cloudový smoke test sa nespúšťali |
| Obraz API Contoso Chat | `src/api` | Zostavenie kópie Dockerfile s podporou zrkadla: kód ukončenia 0; bez vyhodnocovania inferencie/vyhodnotenie |
| Brána API Java | `src/spring-petclinic-api-gateway` | `mvn -B -f src/pom.xml -pl spring-petclinic-api-gateway -am test`: kód ukončenia 0, štyri testy |
| Zákazníci v Java | `src/spring-petclinic-customers-service` | Rovnaký príkaz Maven s `-pl spring-petclinic-customers-service`: kód ukončenia 0, jeden test |
| Veterinári v Java | `src/spring-petclinic-vets-service` | Rovnaký príkaz Maven s `-pl spring-petclinic-vets-service`: kód ukončenia 0, jeden test |
| Návštevy v Java | `src/spring-petclinic-visits-service` | Rovnaký príkaz Maven s `-pl spring-petclinic-visits-service`: kód ukončenia 0, jeden test |
| Chat agent v Java | `src/spring-petclinic-chat-agent` | Rovnaký príkaz Maven s `-pl spring-petclinic-chat-agent`: kód ukončenia 0; neboli hlásené žiadne testy ani vyvolaný model |

Päť frontendov todo/API, pri ktorých zlyhala kompilácia npm, používali
`npm ci --include=dev` s `NODE_OPTIONS=--tls-max-v1.2` a stále zapnutým prísnym overovaním SSL. Zdieľaný
pokus o `npm install -g pnpm@10.6.0` dva rýchle úvody AI
sa skončil s kódom 1 po upozornení na TLS handshake. Kontroly syntaxe a dokončené
inštalácie závislostí sa nepočítajú ako úspešné zostavenia aplikácie.

Alternatívny zdroj Pythonu bol
`https://pypi.tuna.tsinghua.edu.cn/simple`, explicitne vybratý pomocou
`--index-url` v čistých pracovných priestoroch zostavenia, nikdy nie ako trvalé nastavenie hostiteľa.
Overovanie certifikátov zostalo zapnuté. Verejné zrkadlo predstavuje samostatné
rozhodnutie o dôveryhodnosti zdroja balíkov, nie spôsob odosielania súkromných závislostí alebo
údajov aplikácie; pri vlastnej práci používajte zdroj schválený organizáciou.

Obe C# zostavenia používali kontajnery .NET 8 SDK a dočasný `/workspace/NuGet.Config`
ktorého zoznam zdrojov balíkov obsahoval iba `https://www.nuget.org/api/v2/`.
Zostavenie Function tento zdroj explicitne zadalo aj pri obnovení vygenerovaného
WorkerExtensions. Tieto dočasné nastavenia sa nezapísali do nadradeného úložiska.
Úspešná kompilácia archivovaných zdrojov neznamená potvrdenie podpory za behu.

Nespúšťali sa žiadne externé háky AZD, nasadenia do cloudu, volania modelov, zmeny zdieľanej databázy
ani privilegované testy za behu. Kompilácia Java/a testy nepotvrdzujú jej obrazy
kontajnerov ani služby. Smoke test HTTP v Go je tu jediným externým testom služby
za behu; ostatné úspešné kontroly sú iba zostavenia/a testy.

### Plán externého nasadenia: Container Apps Store API

Použite novú vyhradenú skupinu v samostatne schválenom regióne. Základná konfigurácia potrebuje
súkromný register, jedno prostredie Container Apps, tri služby, Log Analytics,
Application Insights, Cosmos DB, databázu objednávok/a stav Dapr.
Kontajner Cosmos má maximálnu hodnotu automatického škálovania 4 000 RU/s. Pri prvom teste vypnite voliteľnú službu API
Management namiesto prijatia jej predvolenej hodnoty Bicep.

Pred zriaďovaním vyriešte parametre používateľského mena/a hesla registra
a komponent stavu, ktorý používa kľúč Cosmos. Uprednostnite sťahovanie z registra cez spravovanú identitu s obmedzeným rozsahom a podporovaný prístup Dapr k stavu cez Entra. Nezapisujte prihlasovacie údaje do súboru
parametrov ani potichu neupravujte externú šablónu a netvrďte, že bola overená.
Tento plán si pred schválením vyžaduje samostatne skontrolovanú konfiguráciu bez hesla.
Tento plán si pred schválením vyžaduje samostatne skontrolovanú konfiguráciu bez hesla.
Potom zostavte/a odošlite tri obrazy, overte skontrolovanú šablónu a jej náhľad,
nasaďte a otestujte `/`, `/inventory?id=smoke`a výslovne schválené syntetické
zápisy objednávok/a čítania. Všetky prostriedky ponechajte do kontroly používateľom; odstráňte iba presnú
vyhradenú skupinu po samostatnom schválení vyčistenia.

### Plán externého nasadenia: rýchly úvod AI Chat

Použite novú skupinu a projekt AI, nie ponechaný projekt kurzu. Základná konfigurácia z nadradeného úložiska
zahŕňa účet AI/a projekt s nasadením chatu, Storage, register,
monitorovanie, prostredie Container Apps/aplikáciu, identitu úlohy a pridelenia rolí.
Search je voliteľný a predvolene vypnutý. Overte verziu/modelu/a kapacitu
v aktuálnom regionálnom katalógu namiesto predpokladu, že predvolené hodnoty sú stále
vhodné.

Pred spustením skontrolujte `preup` skripty na overenie prostredia a `postdeploy` skripty
`azd up`. Potvrďte región, kvótu modelu, oprávnenia na priradenie rolí a
bezpečný prístup úlohy bez kľúča; ponechajte zaznamenávanie obsahu GenAI vypnuté. Po
overení šablóny,/náhľade a výslovnom schválení nasadenia otestujte koreňovú stránku používateľského rozhrania a
syntetickú `/chat` požiadavku s dokončeným výstupom. Nové prostriedky ponechajte do
kontroly; vyčistenie vyžaduje schválenie presnej skupiny vrátane správania pri mäkkom odstránení.

### Plán externého nasadenia: rýchly úvod AI Agents

Použite ďalšiu novú skupinu/a projekt v regióne povolenom pripnutým Bicep
(`eastus`, `eastus2`, `swedencentral`, `westus`, prípadne `westus3`), podľa aktuálnej dostupnosti
agenta/a modelu. Základná konfigurácia obsahuje účet AI/a projekt, model,
Storage, register, monitorovanie, jedno prostredie Container Apps/a aplikáciu, pracovnú
identitu a pridelenia rolí. Voliteľné Search a vkladania sú predvolene vypnuté.
Nastavenia modelu v súbore parametrov a záložné nastavenia Bicep sa líšia; výslovne ich vyriešte.

Skontrolujte všetky háky AZD, vypnite sledovanie obsahu správ, overte vybratý
model,/verziu,/SKU a/kapacitu a pred schválením pripravte náhľad, ktorý iba vytvára prostriedky.
Potom zriaďte prostriedky/a nasaďte ich pomocou skontrolovaného `azd up` postupu, otestujte `/`a vykonajte
koncový bod ukážky so syntetickými vstupmi. Vyhodnocovanie agenta alebo `/agent` pracovné postupy red teamu sú samostatné, spoplatnené operácie, nie automatické smoke
testy. Prostriedky a prípadný syntetický testovací stav ponechajte do kontroly; vyčistenie
vyžaduje samostatné povolenie pre presnú skupinu.
vyžaduje samostatné povolenie pre presnú skupinu.

### Plán externého nasadenia: ukážka Search + OpenAI

Najprv vyberte cieľ hostenia: predvolené nastavenie pripnutého Bicep používa App Service s plánom
B1 napriek tomu, že README hovorí o Container Apps. Počiatočný plán zahŕňa jeden
nový plán B1,/Web App, Basic Search, nasadenia chatu a/vkladania do OpenAI, Storage a
monitorovanie. Voliteľné Speech, história Cosmos, vyhodnocovanie a ingestovanie z cloudu ponechajte
vypnuté. Výslovne vyberte aktuálne názvy modelov, verzie, názvy nasadení, SKU a
kapacity; náhrady premenných prostredia nie sú overenými predvolenými hodnotami nasadenia.

Skontrolujte háky AZD a správanie indexovania, používajte iba vygenerované dokumenty a potvrďte
roly Entra pre prístup aplikácie k Search,/OpenAI a/Storage. Po regionálnych kontrolách
overení,/náhľade a schválení nasadenia spustite skontrolovaný `azd up`, overte
`/`a skontrolujte syntetickú `/chat` odpoveď s očakávanými citáciami. Nikdy neumiestňujte
súkromné dokumenty do adresára so seed dátami. Search môže spôsobovať poplatky aj
po prerušení nasadenia. Vyhradenú skupinu ponechajte na kontrolu a
o schválenie vyčistenia presného rozsahu požiadajte neskôr.

### Plán externého nasadenia: Java v Container Apps

Použite novú vyhradenú skupinu v regióne povolenom nadradeným projektom. Základná konfigurácia obsahuje
register, identity, podsieť VNet,/prostredie Container Apps, tri spravované komponenty Java,
päť aplikačných služieb, databázu MySQL Flexible Server,/monitorovanie a
OpenAI. Predvolené nastavenia databázy sú Burstable B1ms, 20 GB, sedemdňové zálohovanie a bez HA.
Pred výberom konfigurácie nasadenia skontrolujte predvolené nastavenie staršieho vkladania a datované obrazy vzhľadom na aktuálny životný cyklus
a podporu obrazov.

Najprv vyriešte druhý nesúlad: parametre vyberajú datované vopred zostavené obrazy MCR, zatiaľ čo
popisuje zostavenia zo zdrojového kódu a jeho vlastný `azure.yaml` pracovný postup `up` iba zriaďuje prostriedky. Výslovne vyberte vopred zostavené alebo zostavené zo zdrojového kódu; ani jedna
cesta nie je certifikovaná zostavením Maven. Pred schválením vyriešte aj zavedenie hesla
správcu a široké pravidlo brány firewall databázy pre služby Azure.
Pred schválením vyriešte aj zavedenie hesla správcu a široké pravidlo brány firewall databázy pre služby Azure.
Uprednostnite bezheslový prístup k databáze/na úvodný prístup, ak je podporovaný; heslo
súbor ani príkazový riadok obsahujúci tajomstvá tento plán nepovoľuje. Po týchto
rozhodnutiach skontrolujte hooky a overte/náhľad, nasaďte vybranú cestu obrazu a
otestujte bránu a trasy Petclinic dostupné iba na čítanie. Syntetické volanie chat agenta je
samostatnou kontrolou modelu. Všetko uchovajte na kontrolu; neskoršie čistenie musí byť
obmedzené na konkrétne povolenú skupinu, nie na opätovne použité externé zdroje.

## Hranice dokumentácie a pokrytia

Existujúca jednotková testovacia sada na kontrolu odkazov prejde a prísne zostavenie workshopu MkDocs
prejde po obnovení `requirements-dev.txt` v izolovanom prostredí.
Záverečná offline kontrola anglickej verzie uvádza **67 súborov, 725 lokálnych odkazov, žiadne zlyhania**;
jej 272 externých URL adries je zaevidovaných, nie načítaných.

Anglické kapitoly obsahujú čiastočné úryvky Bicep,/YAML/integračné úryvky Pythonu, ručné
príkazy a nezávisle udržiavané externé šablóny. Nie sú **všetky
samostatne spustiteľnými aplikáciami**. Nespúšťajte každý ohraničený blok ako skript
a neopisujte externé projekty ako overené týmito lokálnymi testami. Existujúce datované
novembrové kontroly zostávajú historickým dôkazom, nie novými decembrovými testami.

Inventarizácia ohraničených blokov v koreňovom README, anglických kapitolách,
zdrojoch a workshope z počiatočného auditu našla **42 blokov Pythonu**, všetky syntakticky analyzovateľné pomocou nástroja Pythonu 3.13
`ast.parse`. Tým sa kontroluje
iba syntax, nie importy, kompatibilita služieb, chýbajúci okolitý aplikačný
kód, poverenia ani správanie za behu. Tá istá inventarizácia zahŕňa 105 úryvkov Bicep
fragmentov, 59 blokov YAML a 474 obyčajných blokov Bash; neboli hromadne spúšťané.
Nastavovací skript Bash,/maloobchodné skripty a nastavovací skript PowerShell prechádzajú kontrolou syntaxe.
Počiatočný audit nezostavil obraz dev-containeru vrátane/funkcií od začiatku do konca;
následné výsledky rozlišujú zostavenie obrazu od funkčných nástrojov a spustenia po vytvorení kontajnera.
vykonávania.

Vygenerované `translations/` a `translated_images/` sa neupravujú.
V tomto overovacom zázname nesmú byť uvedené žiadne živé prihlasovacie údaje, výpisy prostredia, identifikátory účtov ani pripájacie
reťazce.

Všetkých desať externých úložísk odkazovaných v indexe príkladov je dostupných. Päť je
archivovaných: štyri `todo-*` odkazy a `contoso-chat`. Teraz sú výslovne označené ako
historické odkazy; úvodná príručka v koreňovom adresári používa udržiavané lokálne Flask API.
Vyššie uvedené dôkazy zostavenia s pripnutými verziami nedokazujú, že päť udržiavaných
externých aplikácií sa nasadí alebo spustí od začiatku do konca.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->