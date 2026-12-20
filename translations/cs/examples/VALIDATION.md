# Ukázkový záznam o ověření

Datum kontroly: **10. prosince 2026**. Tento záznam rozlišuje spustitelné místní
aplikace od infrastrukturních základů, ukázkových fragmentů lekcí a
externích projektů. Úspěšné sestavení nebo simulovaný test nedokazuje nasazení.

## Plán a základní verze vydání

1. Ověřte metadata veřejných vydání a životní cykly podporovaných/modelů.
2. V případě potřeby aktualizujte čtyři místní aplikace a maloobchodní infrastrukturu.
3. Spusťte cílené testy aplikací, sestavení kontejnerů, ověření infrastruktury,
   kontrolu odkazů v angličtině a přísné sestavení workshopu.
4. Proveďte izolované testy Azure, pokud to umožňují ověřování, regionální kvóta a síťový
   přístup; překážky výslovně zaznamenejte.
5. Před odesláním žádosti o začlenění zkontrolujte rozdíly, zda neobsahují přihlašovací údaje.

Aktuální stabilní vydání azd je
[1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
Kontejner pro vývoj připíná tuto verzi základního CLI; `azd:0` značka funkce je
samostatná verze. Minimální verze základního balíčku Foundry, **1.37.0**, zůstává
minimem, nikoli tvrzením, že jde o nejnovější vydání.

Vydání 1.40.2 zachovává při substituci prostředí Bicep/Terraform
uvozovky, zpětná lomítka i nové řádky. Znovu spusťte `azd pipeline config` pro existující kanály
a zkontrolujte nově vygenerované zpracování proměnných. Podpora poskytovatelů rozšíření v
`azd infra generate` je ve **verzi Preview**, a pro tyto ukázky není požadována.

| Závislost | Aktuálně ověřené vydání | Zdroj v upstreamu |
|---|---|---|
| Python | 3.15.3 v testovaných obrazech aplikací | [Stahování Pythonu](https://www.python.org/downloads/) |
| Node.js | 26 LTS | [Vydání Node.js](https://nodejs.org/en/about/previous-releases) |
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

Metadata registru nedokazuje, že instalace funguje. První instalace závislostí použila
indexu, v němž chyběly novější verze OpenAI. Veřejný PyPI uváděl verzi 3.66.0, ale jeho koncový bod
pro stahování metadat/selhal při navazování spojení TLS z hostitele pro ověřování.
Stejná **oficiální značka vydání 3.66.0 na GitHubu** se úspěšně nainstalovala a prošla
`pip check`, šesti regresními testy se simulovanými závislostmi i živým odvozením. Kontroly certifikátů
nebyly vypnuty. Standardní cesta instalace z PyPI nadále závisí na tom, zda vaše
síť umožňuje přístup k CDN balíčků.

## Matice aplikací a infrastruktury

| Ukázka | Rozsah | Stav ověření |
|---|---|---|
| [Flask API](../../../examples/container-app/simple-flask-api) | Aplikace CRUD v paměti | Obraz Python 3.15 AMD64, cílené regresní testy CRUD, skutečné HTTP operace CRUD místně i po nasazení, konzistence závislostí, Bicep, náhled azd a úplné nasazení do Azure úspěšně prošly |
| [Mikroslužby](../../../examples/container-app/microservices) | Brána a rozhraní API produktů jen pro čtení | obrazy Node 26/a Python 3.15, cílené regresní testy, skutečné HTTP/obnovení po selhání, náhledy Bicep a Azure/nasazení, skutečný příjem požadavků serveru a tři korelované operace napříč službami úspěšně prošly |
| [Databáze](../../../examples/database-app) | Flask, ODBC, Azure SQL, App Service | 26 regresních testů kontejneru, nativní ODBC 18, Gunicorn bez oprávnění root, Bicep/schématu, náhled Azure a nasazení do West US 3 úspěšně prošly. Dvě spuštění inicializace, ověření pěti trvale uložených produktů a správné identity SQL při novém připojení a skutečné čtení HTTP pomocí spravované identity úspěšně prošly |
| [Chat](../../../examples/azure-openai-chat) | Místní CLI, projekt Foundry bez hesla/modelu | Šest regresních testů, konzistence závislostí, Bicep, ověření šablony Azure, náhled azd 1.40.2/balíčku/zřizování, živé odvození a historie konverzace úspěšně prošly |
| [Maloobchod](../../../examples/retail-multiagent-arm-template) | Základy infrastruktury a zástupné aplikace hello-world | Standardní/nasazení do jednoho regionu West US 3 a obě kontroly HTTP zástupných aplikací úspěšně prošly. Následně: 11 regresních testů ochrany soukromí odpovědí/modelu/a skutečné odvození vložení/inventáře úspěšně prošly; úplné zřízení ve více regionech zůstává blokováno, jak je podrobně uvedeno níže |

Výchozí hodnota chatu `gpt-6.1-sol` (`2026-09-29`) a výchozí hodnota inventáře maloobchodní aplikace
`gpt-5.4-mini` (`2026-03-17`) byly uvedeny `GenerallyAvailable` v katalogu East US 2. Vložení pro maloobchodní aplikaci používá verzi
verzi `text-embedding-3-small` modelu `1`, nikoli zastaralý model vkládání
Ada. Jde o pozorování k určitému datu, nikoli o příslib dostupnosti
v každém regionu nebo předplatném. Každý region ověřte samostatně a před zřizováním vyřaďte
zastaralé/a vyřazené verze.

Nový vyhrazený účet Foundry/a/model projektu byly úspěšně zřízeny. Skutečné
odvození v1 bez hesla vrátilo požadované slovo s nahlášenými 31 tokeny;
druhý požadavek správně využil kontext předchozí konverzace. Účet hlásí
`disableLocalAuth: true`. Nebyl získán ani uložen žádný klíč API.

Test maloobchodní aplikace ukazuje, proč úspěšné ověření ARM a kvóta modelu nejsou
rezervací kapacity: Search v East US 2 vrátil `InsufficientResourcesAvailable`.
Operace, která selhala, byla prověřena. Po výslovném souhlasu uživatele se samostatný test
standardního nasazení do jednoho regionu West US 3/poté úspěšně zřídil. Byly zkontrolovány koncové body zástupných aplikací obou testů a prostředek Search v úplném opakovaném testu
ohlásil úspěšné zřízení úrovně Standard. Tyto úvodní testy
neověřovaly zřizování ve více regionech, odvození
vkládání inventáře/ani funkční aplikaci
agenta. Následný test níže přidává skutečná volání inventáře a odvození vkládání,
ale netvrdí, že aplikace agenta funguje.

Úplná kontrola výchozích modelů odhalila také skutečné chyby konfigurace: aktuální
model inventáře nebyl dostupný v West US 2 a vybraná regionální skladová položka pro vkládání
nebyla dostupná ve France Central. Výchozí nastavení nyní používá West US 3 pro inventář a
`GlobalStandard` pro vkládání. Všechny čtyři výchozí verze modelů,/SKU/a souhrnné kontroly kvót
projdou ve všech třech nakonfigurovaných regionech. Globální zpracování neznamená
rezidenci v regionu účtu.

Aktualizace telemetrie mění chování, nejde jen o navýšení verzí závislostí: sady SDK se musí spustit
před importem webových frameworků. Přechodný graf OpenTelemetry pro Node
potřeboval také zdokumentovaná kompatibilní přepsání API/exportéru; bezmyšlenkovité míchání
generací poskytovatelů vedlo k trasování, které nic nedělalo. Regresní testy skutečných stop v SDK nyní pokrývají
tento případ a nově sestavené obrazy Azure vytvořily stopy serveru obou služeb se sdílenými
ID operací. Jednoduchá ukázka Flask zapisuje pouze do stdout; prostředek Insights
tuto aplikaci automaticky neinicializuje.

Cloudový test SQL odhalil dvě chyby, které simulované čtení neodhalilo. Uživatel
databáze musí být namapován na **ID klienta**, spravované identity
a připojení ODBC musí vlastnit jedinou transakci s explicitním potvrzením. Vnořený blok dříve
`BEGIN TRANSACTION` zaznamenal úspěch, aniž by uložil schéma,
počáteční řádky nebo uživatele. Stavové regresní testy nyní pokrývají potvrzení i vrácení transakce.
Nově sestavený obraz dokončil inicializaci dvakrát; nové připojení správce
pak ověřilo přesně pět uložených řádků a uživatele SQL s ID klienta. Spravovaná identita
nasazené aplikace vrátila očekávanou odpověď kontroly stavu, pět
produktů s přesnými poli a cenami JSON, odpovídající detail produktu a
správnou chybu 404 pro chybějící produkt. Je povoleno pouze ověřování SQL pomocí Entra a
ověřování správce registru je vypnuté.

První region SQL vrátil `ProvisioningDisabled`; výslovně schválený
opakovaný pokus ve West US 3 uspěl. Adresa proxy HTTPS hostitele pro ověřování se také
lišila od adresy jeho připojení SQL. Pro inicializaci byla povolena pouze přesná klientská
adresa zaznamenaná SQL; nebyl zveřejněn žádný token, adresa ani nezpracovaná chyba připojení.
V tomto stavu nebyl zveřejněn žádný token, adresa ani nezpracovaná chyba připojení.

Vyhrazené prostředky Foundry se na žádost uživatele ponechávají a mohou
nadále generovat poplatky. Bylo schváleno a zadáno vyčištění všech šesti ostatních testovacích skupin prostředků.
Nyní je potvrzeno, že všech šest původních dočasných skupin
chybí, včetně dříve čekající skupiny mikroslužeb. Následné prostředky maloobchodní aplikace byly
nejprve ponechány k posouzení; jejich samostatně schválené
vyčištění je nyní dokončeno a nepřítomnost skupiny byla ověřena. Nepoužívaná
záložní skupina také prokazatelně chybí. Vyhrazené prostředky Foundry pro chat
zůstávají zachovány. Žádné nesouvisející skupiny prostředků nebyly dotčeny.

## Následné testování a bezpečné plány nasazení

Následné testování používá vygenerovaný testovací text a čistý veřejný zdrojový kód, nikoli soukromá
data aplikace. Veřejné důkazy zahrnují verze balíčků, veřejná ID revizí,
kontroly a výsledky; nezahrnují přihlašovací údaje, soukromé koncové body, identifikátory účtů a
prostředků, nezpracované výpisy prostředí, text modelu ani hodnoty vektorů.

Sestavení a místní testy jsou oddělené od nasazení do cloudu. Pět externích
plánů nasazení níže **nebylo provedeno ani schváleno ke zřízení**; a každý
vyžaduje nové ověření dostupnosti služby, kvóty, oprávnění a ochrany soukromí.

### Skutečná volání inventáře a vkládání pro maloobchodní aplikaci

Při izolovaném pokusu ve více regionech bylo vytvořeno nasazení inventáře ve West US 3
a nasazení vkládání ve France Central. Model inventáře správně
odpověděl na otázku o smyšleném produktu/SKU úplnou odpovědí a kladným
využitím tokenů. Model vkládání vrátil dva jedinečně indexované, konečné a nenulové
vektory o **1 536 rozměrech**, s kladným využitím. Obě volání používala krátkodobé
tokeny Entra v paměti procesu; žádný klíč API nebyl získán.

Základní prostředí v East US 2 se standardní úrovní stále narazilo na selhání kapacity Search po
úspěšném ověření ARM a náhledu pouze pro vytvoření. Výslovně schválený
záložní postup ve West US 3 pak zablokovalo omezení na straně služby;
žádná záložní skupina nebyla vytvořena. Další pokusy o zřízení byly zastaveny. Podpora Azure
musí toto omezení vyřešit; změna identit, regionů nebo rozhraní API
není řešením.

Na žádost uživatele byly obě původní orchestrace ARM zrušeny a
jejich zrušení bylo potvrzeno `Canceled`. Dokončené prostředky následného testování byly nejprve ponechány
k posouzení. Uživatel následně schválil odstranění pouze zbývající
skupiny pro ověřování maloobchodní aplikace a výslovně rozhodl o zachování vyhrazené skupiny Foundry pro chat.
Odstranění maloobchodní skupiny bylo dokončeno a následná výslovná kontrola existence potvrzuje,
že skupina chybí. Zachovaná skupina Foundry zůstává přítomna; všech šest původních
dočasných skupin a nepoužívaná záložní skupina byly rovněž ověřeny jako neexistující.
Závěrečná kontrola byla pouze pro čtení: odstranění nebylo znovu zadáno, položky soft-delete
nebyly trvale odstraněny a nebylo zahájeno žádné další zřizování. Zachované prostředky Foundry
mohou stále generovat poplatky; záznamy o fakturaci odstraněných prostředků se mohou aktualizovat se zpožděním.

Vytvoření nového primárního/účtu pro hodnotitele a úplného základního prostředí ve více regionech zůstává
**neověřeno**. Zachované nasazení Foundry pro chat nebylo dotčeno.

Opakovaně použitelný [syntetický nástroj pro kontrolní test](../../../examples/retail-multiagent-arm-template/verify_inference.py)
vyžaduje všechna čtyři nasazení a selže, pokud některé chybí. Jeho testy odpovědi,
tvaru vkládání, cíle HTTPS, odmítnutí přesměrování a odstranění citlivých údajů při chybě
jsou pokryty sadou testů maloobchodní aplikace. Úspěšná odpověď HTTP bez očekávaného úplného
textu, kladného využití nebo požadovaného tvaru vektoru se nepovažuje za úspěch.

### Úplné sestavení obrazu vývojového kontejneru

Úplný obraz features se úspěšně sestavuje na **Pythonu 3.15 Bookworm**. Pokus s
Trixie odhalil dvě chyby nastavení: funkce Docker vyžadovala výběr
Docker CE (`moby: false`), a balíček Azure CLI v distribuci měl
poškozené `monitor` importy. Bookworm instaluje Azure CLI od Microsoftu `rdbms` jako balíček s vlastním prostředím Pythonu; CLI a aplikace nemusí používat
stejnou verzi interpretu. Instalace volitelných balíčků Node byla také
upravena, aby se předešlo zbytečnému selhání při přístupu k registru npm.
Dokončený obraz byl

Sestavený obraz
`sha256:903a6ae5a5f692894b1ff01ba1e3997f7fb2632aea9f5402eee15a22ef290a8b`.
uvádí Python aplikace **3.15.2**, Azure CLI **2.94.1**, a CLI používá svůj
zabalený Python **3.14.10**. Verze opravy Pythonu v obrazu vývojového kontejneru se liší od verze v
samostatně testovaných obrazech aplikace 3.15.3; odpovídající značka vedlejší verze
neznamená shodnou verzi opravy.

Výchozí **příkaz po vytvoření stále selhává kvůli
selhání navázání spojení TLS se serverem souborů veřejného PyPI v síti použité pro toto ověření.**. Při výslovném výběru
veřejného zrcadla s ověřením certifikátů projdou příkazy po vytvoření i přísná kompilace workshopu.
V tomto běhu také projdou `az monitor --help`nápověda MySQL a skutečná kompilace Bicep
. Zrcadlo je volitelné, není pevně nastaveno v konfiguraci; viz
průvodce [vývojovým kontejnerem](../docs/chapter-01-foundation/dev-containers.md).
. Ověřování certifikátů nebylo vypnuto.

Sestavení používala exportovanou veřejnou kopii zdrojového kódu bez Git/ani cloudového stavu, uživatelských profilů,
agentů SSH, ověřování registru, soukromých souborů prostředí ani připojeného
soketu Docker hostitele. Nebyl spuštěn žádný privilegovaný kontejner. Instalace funkcí Docker
a klientské nástroje jsou pokryty; chování privilegovaného démona Docker-in-Docker a
interaktivní spuštění VS Code/Codespaces **tato ověření** necertifikují.

### Připnutí externích zdrojů a rozsah ověření

Externí následné testování používá tyto přesné veřejné revize, nikoli průběžně se měnící větev.
Jmenovatelem je **20 nasaditelných aplikačních jednotek**: samostatně deklarovaných
služby se počítají samostatně, zatímco kombinovaný obraz API/frontendu se počítá jednou.
Kompilace zdrojového kódu, tvorba obrazů kontejnerů, lokální test HTTP a nasazení do Azure
představují různé úrovně důkazů; žádná nenahrazuje následující.

| Externí repozitář | Archivováno | Jednotky | Připnutý veřejný commit |
|---|---|---:|---|
| todo-nodejs-mongo | Ano | 2 | [16695b06631a](https://github.com/Azure-Samples/todo-nodejs-mongo/tree/16695b06631a166eb5dc90ea2f0d52b917578013) |
| todo-csharp-sql | Ano | 2 | [e75277cfae02](https://github.com/Azure-Samples/todo-csharp-sql/tree/e75277cfae02bcae40b6d92d7c3e409163aeef4e) |
| todo-csharp-sql-swa-func | Ano | 2 | [1819829b1ca8](https://github.com/Azure-Samples/todo-csharp-sql-swa-func/tree/1819829b1ca8ee89c3e531d51b2f25d130fbd592) |
| todo-python-mongo-swa-func | Ano | 2 | [693242134bb8](https://github.com/Azure-Samples/todo-python-mongo-swa-func/tree/693242134bb817a92fceacfd9866400f62843142) |
| container-apps-store-api-microservice | Ne | 3 | [ac6a0a4f8ba9](https://github.com/Azure-Samples/container-apps-store-api-microservice/tree/ac6a0a4f8ba9da0a089babf116ecbf41554c1ae7) |
| get-started-with-ai-chat | Ne | 1 | [c7db5d671c90](https://github.com/Azure-Samples/get-started-with-ai-chat/tree/c7db5d671c90e6a8ba8b6441697a48dc15023e99) |
| get-started-with-ai-agents | Ne | 1 | [abf8f3dabb2c](https://github.com/Azure-Samples/get-started-with-ai-agents/tree/abf8f3dabb2c30c004e9851dde0dc10f98aee6b3) |
| azure-search-openai-demo | Ne | 1 | [6ea003962ea1](https://github.com/Azure-Samples/azure-search-openai-demo/tree/6ea003962ea1bd3569eaf0c7d78bc5a111da9219) |
| contoso-chat | Ano | 1 | [028921fe3209](https://github.com/Azure-Samples/contoso-chat/tree/028921fe3209db3216075d34ced6c109de132533) |
| java-on-aca | Ne | 5 | [1d28e490dab3](https://github.com/Azure-Samples/java-on-aca/tree/1d28e490dab382de297c1e676a5142ca5bafb159) |

Archivované zdroje zůstávají historickými referencemi bez ohledu na to, zda sestavení
uspěje. Následujících pět plánů se vztahuje pouze na udržované reference a
nepovoluje spuštění v cloudu ani změny jejich nadřazeného kódu.

**Dokončeno jedenáct z 20 kontrol na úrovni jednotek:** čtyři obrazy kontejnerů, dvě C# API
kompilace vydání a sestavení pěti modulů Java/testů (sedm testů prošlo).
Pouze obraz Go použil výchozí cestu balíčku; ostatní tři úspěšná
sestavení obrazů použila explicitní veřejné zrcadlo Pythonu. Obě C# API vyžadovala
alternativní oficiální koncový bod NuGet v2. Nejde o jedenáct úspěšných
testů aplikace od začátku do konce ani nasazení Azure. Výsledek Search se týká obrazu backendu, nikoli
zabalení frontendu nebo háčků nasazení.

Zbývajících **devět jednotek se nepodařilo dokončit**. Výchozí stahování Pythonu selhala kvůli
TLS protokolu veřejného souborového serveru; npm stále hlásil interní chyby instalace nebo selhával při TLS
se zapnutým ověřováním certifikátu a vybraným TLS 1.2. Návratový kód npm
nula nebyl přijat jako úspěch, pokud chyběly požadované nástroje sestavení.
Archivované Python API todo má také nezávislou závadu v testovacích závislostech:
jeho deklarované requirements vynechávají `httpx`, takže sběr testů selhal ještě před jakoukoli
testovací nebo databázovou operací.

### Externí důkazy sestavení na úrovni jednotek

Níže uvedené cesty ke zdrojům jsou relativní vůči připnutým veřejným repozitářům. Příkazy
jazyka se spouštěly v jednorázových kontejnerech Linux v uvedených adresářích;
příkazy Java se spouštěly z kořenového adresáře repozitáře. Řádky s obrazy odkazují na
`docker build -f Dockerfile .` z uvedeného veřejného kontextu pomocí
prázdné konfigurace klienta Docker pro ověřování, bez připojení jeho soketu do
kontejneru. Kód aplikace v nadřazených repozitářích se nezměnil. Kopie Python Dockerfile používaly
pouze úpravu přenosu balíčků.
Byly testovány deklarované verze základního SDK/a/běhového prostředí externích zdrojů, nikoli
modernizovány ani certifikovány podle aktuálního místního výchozího prostředí této lekce.

| Jednotka | Cesta ke zdrojům | Příkaz a výsledek |
|---|---|---|
| Web todo Node | `src/web` | `npm ci --include=dev`: návratový kód 0 s interní chybou obsluhy ukončení npm; `npm run build`: návratový kód 127, chybí `tsc` |
| API todo Node | `src/api` | Stejný výsledek instalace; `npm run build`: návratový kód 127, chybí prebuild `eslint` |
| C# API SQL | `src/api` | `dotnet restore Todo.Api.csproj --configfile /workspace/NuGet.Config` a `dotnet build Todo.Api.csproj -c Release --no-restore`: u obou návratový kód 0, dvě upozornění na hodnotu null |
| Web C# SQL | `src/web` | `npm ci --include=dev`: návratový kód 0 s interní chybou; `npm run build`: návratový kód 127, chybí `tsc` |
| C# API Function | `src/api` | Stejné obnovení s explicitní konfigurací: návratový kód 0; `dotnet build Todo.Api.csproj -c Release -p:RestoreSources=https://www.nuget.org/api/v2/`: návratový kód 0 včetně obnovení vygenerovaného WorkerExtensions |
| C# Web Function | `src/web` | `npm ci --include=dev`: návratový kód 0 s interní chybou; `npm run build`: návratový kód 127, chybí `tsc` |
| API todo Python | `src/api` | Výchozí sestavení Dockeru: chyba TLS PyPI. Sestavení s využitím zrcadla `pip install -r requirements.txt -r requirements-test.txt`: návratový kód 0; `pytest -s -q tests`: návratový kód 4 během importu, chybí `httpx`. Žádné úspěšné sestavení obrazu využívající zrcadlo |
| Web todo Python | `src/web` | `npm ci --include=dev`: návratový kód 0 s interní chybou; `npm run build`: návratový kód 127, chybí `tsc` |
| Store Node | `node-service` | Sestavení Dockerfile: návratový kód 1 u `npm install`; žádný obraz |
| Store Python | `python-service` | Sestavení kopie Dockerfile se zrcadlem: návratový kód 0 |
| Store Go | `go-service` | Výchozí sestavení Dockerfile: návratový kód 0; místní `GET /inventory?id=smoke` síťově izolovaný test vrátil očekávanou standardní odpověď |
| Kombinovaný obraz AI Chat | `src` | Sestavení kopie Dockerfile se zrcadlem: návratový kód 1 při nastavení APT NodeSource/po závislostech Pythonu. Samostatné spuštění pnpm selhalo kvůli přísnému TLS; k sestavení frontendu se nedošlo |
| Kombinovaný obraz AI Agents | `src` | Stejná selhání fáze sestavení obrazu a spuštění pnpm; k sestavení frontendu se nedošlo |
| Obraz backendu Search | `app/backend` | Sestavení kopie Dockerfile se zrcadlem: návratový kód 0; frontend, testy, háčky a cloudový test nebyly spuštěny |
| Obraz API Contoso Chat | `src/api` | Sestavení kopie Dockerfile se zrcadlem: návratový kód 0; bez vyhodnocení/odvozování |
| Brána API Java | `src/spring-petclinic-api-gateway` | `mvn -B -f src/pom.xml -pl spring-petclinic-api-gateway -am test`: návratový kód 0, čtyři testy |
| Zákazníci Java | `src/spring-petclinic-customers-service` | Stejný příkaz Maven s `-pl spring-petclinic-customers-service`: návratový kód 0, jeden test |
| Veterináři Java | `src/spring-petclinic-vets-service` | Stejný příkaz Maven s `-pl spring-petclinic-vets-service`: návratový kód 0, jeden test |
| Návštěvy Java | `src/spring-petclinic-visits-service` | Stejný příkaz Maven s `-pl spring-petclinic-visits-service`: návratový kód 0, jeden test |
| Agent chatu Java | `src/spring-petclinic-chat-agent` | Stejný příkaz Maven s `-pl spring-petclinic-chat-agent`: návratový kód 0; nebyly hlášeny žádné testy ani vyvolán model |

Pět frontendů todo/API, jejichž kompilace npm selhala, používala
`npm ci --include=dev` s `NODE_OPTIONS=--tls-max-v1.2` a stále zapnutým přísným SSL.
Společný `npm install -g pnpm@10.6.0` pokus pro oba rychlé starty s AI
skončil s návratovým kódem 1 při upozornění na TLS handshake. Kontroly syntaxe a dokončené
instalace závislostí se nepočítají jako úspěšná sestavení aplikace.

Alternativní zdroj Pythonu byl
`https://pypi.tuna.tsinghua.edu.cn/simple`, vybrán explicitně pomocí
`--index-url` v čistých pracovních prostředích sestavení, nikdy jako trvalé nastavení hostitele.
Ověřování certifikátů zůstalo zapnuté. Veřejné zrcadlo je samostatné
rozhodnutí o důvěře ve zdroj balíčků, nikoli způsob, jak odesílat soukromé závislosti nebo
data aplikace; pro vlastní práci použijte zdroj schválený vaší organizací.

Obě C# sestavení používala kontejnery .NET 8 SDK a dočasný `/workspace/NuGet.Config`
jehož seznam zdrojů balíčků obsahoval pouze `https://www.nuget.org/api/v2/`.
Sestavení Function také předalo tento zdroj explicitně pro obnovení vygenerovaného
WorkerExtensions. Tato dočasná nastavení nebyla zapsána do nadřazeného repozitáře.
Úspěšná kompilace archivovaných zdrojů není potvrzením podpory za běhu.

Nebyly spuštěny externí háčky AZD, nasazení do cloudu, volání modelů, změny sdílených databází
ani privilegované testy za běhu. Kompilace Java/a testy nepotvrzují její
obrazy kontejnerů ani služby. Test HTTP Go je jediným externím testem běhu služby
zde; zbývající úspěšné kontroly jsou pouze sestavení/a testy.

### Plán externího nasazení: Container Apps Store API

Použijte novou vyhrazenou skupinu v samostatně schválené oblasti. Základní konfigurace vyžaduje
soukromý registr, jedno prostředí Container Apps, tři služby, Log Analytics,
Application Insights, databázi Cosmos DB/a kontejner databáze objednávek a stav Dapr.
Kontejner Cosmos má maximální automatické škálování na 4 000 RU/s. Pro první test zakažte volitelné API
Management, místo abyste přijali jeho výchozí nastavení Bicep.

Před zřízením vyřešte parametry uživatelského jména/a hesla registru
a komponentu stavu založenou na klíči Cosmos. Upřednostněte stahování z registru pomocí omezené spravované identity a podporovaný přístup Dapr ke stavu přes Entra. Nezapisujte přihlašovací údaje do souboru parametrů ani potichu neupravujte externí šablonu a netvrďte, že je ověřená.
Přístup ke stavu Dapr. Nezapisujte přihlašovací údaje do souboru parametrů ani potichu neupravujte externí šablonu a netvrďte, že je ověřená.
Tento plán vyžaduje před schválením samostatně zkontrolovanou konfiguraci bez hesla.
Poté sestavte
a/odešlete tři obrazy, ověřte zkontrolovanou šablonu a náhled,
nasaďte a otestujte `/`, `/inventory?id=smoke`a výslovně schválené syntetické
zápisy objednávek/a čtení. Ponechte všechny prostředky do kontroly uživatelem; odstraňte pouze přesnou
vyhrazenou skupinu po samostatném schválení úklidu.

### Plán externího nasazení: rychlý start AI Chat

Použijte novou skupinu a projekt AI, nikoli ponechaný projekt kurzu. Výchozí nastavení z nadřazeného repozitáře
zahrnuje účet AI,/projekt a nasazení chatu, Storage, registr,
monitorování, prostředí Container Apps/aplikaci, identitu úlohy a přiřazení rolí.
Search je volitelný a ve výchozím nastavení vypnutý. Ověřte verzi/modelu/a kapacitu
v aktuálním regionálním katalogu, místo abyste předpokládali, že jeho výchozí hodnoty jsou stále
vhodné.

Před spuštěním zkontrolujte `preup` ověřovací a `postdeploy` skripty prostředí
`azd up`. Ověřte oblast, kvótu modelu, oprávnění k přiřazování rolí a přístup úlohy bez klíčů;
ponechte záznam obsahu GenAI vypnutý. Po ověření šablony,
náhledu/a výslovném schválení nasazení otestujte kořenovou stránku uživatelského rozhraní a
syntetický `/chat` požadavek s dokončeným výstupem. Nové prostředky ponechte až do
kontroly; úklid vyžaduje schválení přesné skupiny včetně chování při měkkém odstranění.

### Plán externího nasazení: rychlý start AI Agents

Použijte další novou skupinu/a projekt v oblasti povolené připnutým souborem Bicep
(`eastus`, `eastus2`, `swedencentral`, `westus`, nebo `westus3`), v závislosti na aktuální dostupnosti
agenta/a projektu AI, modelu,/modelu,
Storage, registru, monitorování, jednom prostředí Container Apps/aplikaci, identitě úlohy
a přiřazení rolí. Volitelné Search a embeddings jsou ve výchozím nastavení vypnuté.
Nastavení záložního modelu v souboru parametrů a Bicep se liší; výslovně je sjednoťte.

Zkontrolujte všechny háčky AZD, zakažte trasování obsahu zpráv, ověřte vybraný
model/verzi/SKU/a kapacitu a před schválením připravte náhled, který pouze vytváří prostředky.
Poté zřiďte prostředky/a nasaďte pomocí zkontrolovaného `azd up` postupu, otestujte `/`a vyzkoušejte
koncový bod ukázky `/agent` se syntetickými vstupy. Vyhodnocení agenta nebo
pracovní postupy red teamu jsou samostatné, zpoplatněné operace, nikoli automatické testy
funkčnosti. Prostředky a případný syntetický testovací stav ponechte až do kontroly; úklid
vyžaduje samostatné povolení pro přesnou skupinu.

### Plán externího nasazení: ukázka Search + OpenAI

Nejprve vyberte cílové prostředí hostingu: výchozí nastavení připnutého souboru Bicep používá App Service s plánem
B1, navzdory zmínce o Container Apps v souboru README. Počáteční plán zahrnuje jeden
nový plán B1,/webovou aplikaci, Basic Search, nasazení chatu OpenAI/a embeddings, Storage a
monitorování. Volitelné Speech, historie Cosmos, vyhodnocování a příjem dat z cloudu ponechte
vypnuté. Výslovně vyberte aktuální názvy modelů, verze, názvy nasazení, SKU a
kapacity; nahrazení proměnných prostředí v něm nejsou ověřenými výchozími hodnotami nasazení.

Zkontrolujte háčky AZD a chování indexování, používejte pouze vygenerované dokumenty a potvrďte
role Entra pro přístup aplikace k Search,/OpenAI a/Storage. Po regionálních kontrolách,
ověření,/náhledu a schválení nasazení spusťte zkontrolovaný `azd up`, ověřte
`/`a zkontrolujte syntetickou `/chat` odpověď s očekávanými citacemi. Nikdy neukládejte
soukromé dokumenty do adresáře se vzorovými daty. Search může generovat poplatky i
po přerušeném nasazení. Vyhrazenou skupinu ponechte ke kontrole a
o pozdější schválení úklidu požádejte pro přesný rozsah.

### Plán externího nasazení: Java na Container Apps

Použijte novou vyhrazenou skupinu v oblasti povolené nadřazeným repozitářem. Základní konfigurace obsahuje
registr, identity, podsíť VNet,/prostředí Container Apps, tři spravované komponenty Java,
pět aplikačních služeb, MySQL Flexible Server,/databázi, monitorování a
OpenAI. Výchozí nastavení databáze: Burstable B1ms, 20 GB, sedmidenní zálohování a bez vysoké dostupnosti.
Před výběrem konfigurace nasazení zkontrolujte zastaralé výchozí nastavení embeddings a datované obrazy z hlediska aktuálního životního cyklu
a podpory obrazů.

Nejprve vyřešte další nesoulad: parametry vybírají datované předpřipravené obrazy MCR, zatímco
soubor `azure.yaml` popisuje sestavení ze zdrojového kódu a jeho vlastní `up` pracovní postup
pouze zřizuje prostředky. Výslovně zvolte předpřipravené obrazy, nebo obrazy sestavené ze zdrojů; žádná z těchto cest
není certifikována sestavením Maven. Před schválením také vyřešte nastavení hesla správce
a široké pravidlo brány firewall databáze pro služby Azure.
Upřednostněte databázi bez hesla/a počáteční přístup, pokud je podporován; žádný soubor s heslem
ani příkazový řádek obsahující tajné údaje nejsou tímto plánem povoleny. Po těchto
rozhodnutích zkontrolujte hooky, ověřte/náhled, nasaďte zvolenou cestu image a
otestujte bránu a pouze pro čtení dostupné trasy Petclinic. Volání syntetického chatovacího agenta je
samostatnou kontrolou modelu. Vše uchovejte pro kontrolu; pozdější úklid musí být
omezen na konkrétně schválenou skupinu, nikoli na opakovaně použité externí zdroje.

## Hranice dokumentace a pokrytí

Stávající sada jednotkových testů link-checkeru prochází a přísné sestavení workshopu MkDocs
prochází po obnovení `requirements-dev.txt` v izolovaném prostředí.
Závěrečná offline kontrola anglické verze uvádí **67 souborů, 725 místních odkazů, žádná selhání**;
jejích 272 externích URL je evidováno, nikoli načítáno.

Anglické kapitoly obsahují dílčí fragmenty Bicep/YAML/a Pythonu pro integraci, ruční
příkazy a nezávisle spravované externí šablony. Nejde **všechno
o samostatně spustitelné aplikace**. Nespouštějte jako skript každý blok kódu.
Ani nepopisujte externí projekty jako ověřené těmito místními testy. Stávající datované
listopadové kontroly zůstávají historickým dokladem, nikoli nově provedenými prosincovými testy.

Prvotní auditní inventura bloků kódu v kořenovém souboru README, anglických kapitolách,
zdrojích a workshopu nalezla **42 bloků Pythonu**, všechny analyzovatelné pomocí Pythonu 3.13
`ast.parse`. Tím se ověřuje
pouze syntaxe, nikoli importy, kompatibilita služeb, chybějící okolní kód aplikace,
přihlašovací údaje nebo chování za běhu. Stejná inventura zahrnuje 105 fragmentů Bicep,
59 bloků YAML a 474 prostých bloků Bash; nebyly hromadně spouštěny.
Skripty pro nastavení Bash/a skript pro nastavení PowerShellu procházejí syntaktickými kontrolami.
Prvotní audit neprovedl sestavení image dev-containeru/od začátku do konce;
následné výsledky rozlišují mezi sestavením image a funkčními nástroji a spuštěním
po vytvoření kontejneru.

Vygenerované soubory `translations/` a `translated_images/` se neupravují.
Do tohoto záznamu o ověření nepatří žádné aktivní přihlašovací údaje, výpisy prostředí, identifikátory účtů ani připojovací
řetězce.

Všech deset externích úložišť, na která odkazuje rejstřík příkladů, je dostupných. Pět z nich je
archivováno: čtyři `todo-*` odkazy a `contoso-chat`. Nyní jsou výslovně označeny jako
historické reference; rychlý úvod v kořenovém adresáři používá udržované místní Flask API.
Výše uvedené důkazy o připnutém sestavení nedokládají, že se pět udržovaných
externích aplikací nasadí nebo spustí od začátku do konce.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->