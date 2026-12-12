# Példa érvényesítési jegyzőkönyv

Felülvizsgálat dátuma: **2026. december 10.**. Ez a jegyzőkönyv megkülönbözteti a végrehajtható helyi
alkalmazásokat az infrastruktúra-vázaktól, a szemléltető oktatási részletektől és
a külső projektektől. A sikeres build vagy szimulált teszt nem bizonyítja az üzembe helyezhetőséget.

## Terv és kiadási alapállapot

1. Ellenőrizd a nyilvános kiadási metaadatokat, valamint a támogatott futtatókörnyezetek/modell-életciklusait.
2. Szükség esetén frissítsd a négy helyi alkalmazást és a kiskereskedelmi infrastruktúrát.
3. Futtass célzott alkalmazásteszteket, konténerbuildeket, infrastruktúra-ellenőrzést,
   angol nyelvű hivatkozás-ellenőrzéseket és szigorú workshop-buildet.
4. Végezz elkülönített Azure-teszteket, ha a hitelesítés, a regionális kvóta és a hálózati
   hozzáférés ezt lehetővé teszi; az akadályokat egyértelműen rögzítsd.
5. A pull request elküldése előtt ellenőrizd a diffet, hogy nincsenek-e benne hitelesítő adatok.

Az azd jelenlegi stabil kiadása a
[1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
A fejlesztői konténer ezt az alapvető CLI-verziót rögzíti; a `azd:0` funkciócímke pedig
külön verzió. A Foundry-csomag minimális alapverziója, **1.37.0**, továbbra is
minimum, nem pedig annak állítása, hogy ez a legújabb kiadás.

Az 1.40.2-es kiadás megőrzi az idézőjeleket, a fordított perjeleket és az újsorokat a Bicep/Terraform
környezeti változóinak behelyettesítése során. Futtasd újra a `azd pipeline config` meglévő folyamatokhoz
és ellenőrizd az újragenerált változók kezelését. A bővítményszolgáltatók támogatása a
`azd infra generate` esetében **előzetes verziójú**, nem követelmény ezeknél a mintáknál.

| Függőség | Ellenőrzött aktuális kiadás | Upstream-forrás |
|---|---|---|
| Python | 3.15.3 a tesztelt alkalmazásképekben | [Python-letöltések](https://www.python.org/downloads/) |
| Node.js | 26 LTS | [Node.js-kiadások](https://nodejs.org/en/about/previous-releases) |
| Flask | 3.1.3 | [PyPI](https://pypi.org/project/Flask/) |
| Werkzeug | 3.1.9 | [PyPI](https://pypi.org/project/Werkzeug/) |
| Gunicorn | 27.0.1 | [PyPI](https://pypi.org/project/gunicorn/) |
| pyodbc | 5.5.0 | [PyPI](https://pypi.org/project/pyodbc/) |
| OpenAI Python | 3.66.0 | [PyPI](https://pypi.org/project/openai/) |
| Azure Identity | 1.27.1 | [PyPI](https://pypi.org/project/azure-identity/) |
| Microsoft OpenTelemetry disztribúció | 1.6.0 | [PyPI](https://pypi.org/project/microsoft-opentelemetry/) |
| Express | 5.3.0 | [npm](https://www.npmjs.com/package/express) |
| Axios | 1.22.0 | [npm](https://www.npmjs.com/package/axios) |
| Application Insights Node | 3.17.1 | [npm](https://www.npmjs.com/package/applicationinsights) |

A regiszter metaadatai nem bizonyítják a telepítést. Az első függőségtelepítés olyan
indexet használt, amelyből hiányoztak az új OpenAI-verziók. A nyilvános PyPI a 3.66.0-t sorolta fel, de a hozzá tartozó wheel
metaadatainak/letöltési végpontján a validációs gépről indított TLS-kézfogás meghiúsult.
Ugyanazt a **hivatalos, 3.66.0-s GitHub-kiadási címkét** sikeresen telepítettük, és megfelelt
`pip check`tesztnek, hat szimulált regressziós tesztnek és az éles következtetésfuttatásnak. A tanúsítvány-ellenőrzéseket
nem kapcsoltuk ki. A PyPI-n keresztüli szokásos telepítési útvonal továbbra is függ attól, hogy a hálózat eléri-e a csomag CDN-jét.
A PyPI-n keresztüli szokásos telepítési útvonal továbbra is függ attól, hogy a hálózat eléri-e a csomag CDN-jét.

## Alkalmazás- és infrastruktúra-mátrix

| Minta | Hatókör | Érvényesítés állapota |
|---|---|---|
| [Flask API](../../../examples/container-app/simple-flask-api) | Memóriabeli CRUD-alkalmazás | A Python 3.15 AMD64-kép, a célzott CRUD-regressziós tesztek, a tényleges helyi és telepített CRUD HTTP, a függőségek konzisztenciája, a Bicep, az azd preview és a teljes Azure-telepítés sikeres |
| [Mikroszolgáltatások](../../../examples/container-app/microservices) | Átjáró és csak olvasható termék-API | Node 26/Python 3.15-képek, célzott regressziós tesztek, valós HTTP/hibakezelés és -helyreállítás, Bicep, Azure-előnézetek/A telepítések, a tényleges szerverkérések feldolgozása és a három, szolgáltatások közötti, korrelált művelet sikeres |
| [Adatbázis](../../../examples/database-app) | Flask, ODBC, Azure SQL, App Service | 26 konténeres regressziós teszt, natív ODBC 18, nem rootként futó Gunicorn, Bicep/A séma, az Azure-előnézet és a West US 3-telepítés sikeres. Két bootstrap-futtatás, öt megőrzött termék új kapcsolaton keresztüli ellenőrzése a megfelelő SQL-identitással, valamint a tényleges HTTP-olvasások felügyelt identitással sikeresek |
| [Csevegés](../../../examples/azure-openai-chat) | Helyi CLI, jelszó nélküli Foundry-projekt/modell | Hat regressziós teszt, függőségkonzisztencia, Bicep, Azure-sablon érvényesítése, azd 1.40.2 preview/csomag/A kiépítés, az éles következtetésfuttatás és a beszélgetési előzmények sikeresek |
| [Kiskereskedelem](../../../examples/retail-multiagent-arm-template) | Infrastruktúra- és hello-world-helyőrzők | A szabványos/egyrégiós West US 3-telepítés és mindkét helyőrző HTTP-ellenőrzés sikeres. További ellenőrzés: 11 modell/válasz/adatvédelmi regressziós teszt és tényleges készlet/beágyazási következtetésfuttatás sikeres; a teljes több régiós kiépítés továbbra is blokkolt, az alábbiakban részletezettek szerint |

A csevegés alapértelmezett modellje `gpt-6.1-sol` (`2026-09-29`) és a kiskereskedelmi készlet alapértelmezett modellje
`gpt-5.4-mini` (`2026-03-17`) az alábbiak szerint szerepelt `GenerallyAvailable` az East US 2
katalógusban. A kiskereskedelmi beágyazások a `text-embedding-3-small` verziót használják `1`nem pedig az elavult
Ada beágyazási modellt. Ez egy adott dátumra vonatkozó megfigyelés, nem ígéret arra, hogy a modell minden régióban vagy előfizetésben elérhető.
Ellenőrizd külön-külön az egyes régiókat, és a kiépítés előtt zárd ki az
elavult/és kivezetett verziókat.

Az új, dedikált Foundry-fiók/projektje/modellje sikeresen kiépült. A tényleges
jelszó nélküli v1 következtetésfuttatás a kért szót adta vissza, 31 jelentett tokennel;
egy második kérés helyesen használta a korábbi beszélgetési kontextust. A fiók ezt jelzi:
`disableLocalAuth: true`. API-kulcsot nem kértünk le és nem mentettünk el.

A kiskereskedelmi teszt megmutatja, miért nem jelentenek az ARM-érvényesítés sikere és a modellkvóta
kapacitásfoglalást: az East US 2 Search ezt adta vissza: `InsufficientResourcesAvailable`.
A sikertelen műveletet megvizsgáltuk. A felhasználó kifejezett jóváhagyásával egy különálló
West US 3 szabványos/egyrégiós tesztet indítottunk, amely sikeresen kiépült. Mindkét teszt
helyőrző végpontjait ellenőriztük, a teljes újrapróbálkozás Search-erőforrása pedig
sikeres szabványos szintű kiépítést jelzett. Ezek a kezdeti tesztek nem
ellenőrizték a több régióra kiterjedő kiépítést, a készlet/beágyazási következtetésfuttatását vagy egy működő
ügynökalkalmazást. Az alábbi kiegészítő ellenőrzés tényleges készlet- és beágyazási hívásokat tartalmaz,
de nem állítja, hogy működő ügynökalkalmazás készült.

A teljes, alapértelmezett modell-ellenőrzés valós konfigurációs hibákat is feltárt: az aktuális
készletmodell nem volt elérhető West US 2-ben, a kiválasztott regionális beágyazási SKU pedig
nem volt elérhető France Centralban. Az alapértelmezett beállítások most a West US 3-at használják a készlethez, a
`GlobalStandard` pedig a beágyazásokhoz. Mind a négy alapértelmezett modell/verzió-,/SKU- és összesítettkvóta-ellenőrzése megfelel a három konfigurált régióban. A globális feldolgozás nem
jelenti azt, hogy az adatok a fiók régiójában maradnak.
A globális feldolgozás nem jelenti azt, hogy az adatok a fiók régiójában maradnak.

A telemetriafrissítés viselkedésbeli változás, nem pusztán függőségfrissítés: az SDK-knak a webes keretrendszerek importálása előtt kell elindulniuk. A Node OpenTelemetry tranzitív függőségi gráfjához
az OpenTelemetry dokumentációjában ismertetett kompatibilis API
exportőr felülírásaira is szükség volt; a verziók közötti/szolgáltatógenerációk meggondolatlan keverése nem működő nyomkövetést eredményezett. A valós SDK-spaneket vizsgáló regressziós tesztek most ezt is lefedik, az újraépített Azure-képek pedig mindkét szolgáltatás szerveroldali spanjeit kibocsátották, megosztott
műveletazonosítókkal. Az egyszerű Flask-minta továbbra is csak a szabványos kimenetre ír; egy Insights-erőforrás nem műszerezi automatikusan az alkalmazást.
A valós SDK-spaneket vizsgáló regressziós tesztek most ezt is lefedik, az újraépített Azure-képek pedig mindkét szolgáltatás szerveroldali spanjeit kibocsátották, megosztott műveletazonosítókkal.
Az egyszerű Flask-minta továbbra is csak a szabványos kimenetre ír; egy Insights-erőforrás
nem műszerezi automatikusan az alkalmazást.

Az SQL-felhőteszt két olyan hibát talált, amelyekre a szimulált olvasások nem derítettek fényt. Az adatbázis-felhasználót a felügyelt identitás
ügyfél-azonosítójához **kell rendelni, az ODBC**, kapcsolatnak pedig egyetlen tranzakciót kell kezelnie, kifejezett véglegesítéssel. Egy beágyazott tranzakció korábban
úgy naplózott sikert, hogy közben nem mentette el a sémát,
`BEGIN TRANSACTION` a kezdősorokat vagy a felhasználót. Az állapottartó regressziós tesztek most a véglegesítést és a visszagörgetést is ellenőrzik.
Az állapottartó regressziós tesztek most a véglegesítést és a visszagörgetést is ellenőrzik.
Az újraépített kép kétszer is végrehajtotta a bootstrapet; egy új rendszergazdai kapcsolat
ezután pontosan öt megőrzött sort és az ügyfél-azonosítóhoz tartozó SQL-felhasználót ellenőrzött. A
telepített alkalmazás felügyelt identitása a várt állapotjelentést, öt
pontos JSON-mezőket és árakat tartalmazó terméket, a megfelelő termékrészleteket, valamint egy
helyes, hiányzó terméket jelző 404-es választ adott vissza. Az SQL Entra-only hitelesítés engedélyezett, a
regisztrációs adatbázis rendszergazdai hitelesítése pedig le van tiltva.

Az első SQL-régió ezt adta vissza: `ProvisioningDisabled`; a kifejezetten jóváhagyott
West US 3-ra irányuló újrapróbálkozás sikeres volt. Az érvényesítő gép HTTPS-proxycíme is eltért az SQL-kapcsolat címétől. A bootstraphez csak az SQL által észlelt pontos ügyfélcímet engedélyeztük; tokent, címet vagy nyers kapcsolati hibát
nem tettünk közzé.
nem tettünk közzé.
nem tettünk közzé.

A dedikált Foundry-erőforrásokat a felhasználó kérésére megtartottuk, és továbbra is költségeket okozhatnak. A másik hat teszt-erőforráscsoport törlését
jóváhagyták és elindították. Mind a hat eredeti ideiglenes csoport hiánya most már megerősítést nyert,
beleértve a korábban függőben lévő mikroszolgáltatási csoportot is. A kiegészítő
kiskereskedelmi erőforrásokat kezdetben felülvizsgálatra megtartottuk; a külön jóváhagyott
törlésük mostanra befejeződött, és a csoport hiányát ellenőriztük. A fel nem használt
tartalékcsoport hiányát szintén megerősítettük. A dedikált csevegési Foundry-erőforrások
továbbra is megmaradnak. Más, nem kapcsolódó erőforráscsoportokat nem érintettünk.
Más, nem kapcsolódó erőforráscsoportokat nem érintettünk.

## Kiegészítő tesztlefedettség és biztonságos telepítési tervek

A kiegészítő ellenőrzés generált tesztszöveget és tiszta, nyilvános forráskódot használ, nem privát
alkalmazásadatokat. A nyilvános bizonyítékok között szerepelnek a csomagverziók, a nyilvános commitazonosítók,
az ellenőrzések és az eredmények; nem tartalmaznak hitelesítő adatokat, privát végpontokat, fiók- és
erőforrás-azonosítókat, nyers környezetkiíratásokat, modellszöveget vagy vektorértékeket.

A buildek és a helyi tesztek elkülönülnek a felhőbe történő telepítéstől. Az alábbi öt külső
telepítési tervet **nem hajtottuk végre, és a kiépítésüket sem hagytuk jóvá**; ; mindegyikhez
friss szolgáltatás-elérhetőségi, kvóta-, jogosultsági és adatvédelmi ellenőrzés szükséges.

### Tényleges kiskereskedelmi készlet- és beágyazási hívások

Egy elkülönített, több régiót érintő kísérlet West US 3-ban készlettelepítést, France Centralban pedig beágyazástelepítést hozott létre. A készletmodell helyesen
válaszolt egy kitalált termékkel kapcsolatos
SKU-kérdésre; a válasz elkészült, és pozitív/tokenhasználatot jelzett. A beágyazási modell két, egyedi indexű, véges, nullától eltérő
vektort adott vissza, egyenként
1 536 dimenzióval **és pozitív használati értékkel. Mindkét hívás rövid élettartamú Entra-tokeneket használt a folyamat memóriájában; API-kulcsot nem kértünk le.**, és pozitív használati értékkel. Mindkét hívás rövid élettartamú Entra-tokeneket használt a folyamat memóriájában; API-kulcsot nem kértünk le.
API-kulcsot nem kértünk le.

A szabványos East US 2-vázban a sikeres ARM-érvényesítés és a csak létrehozást előnézetben végrehajtó ellenőrzés után is Search-kapacitáshiba történt. A kifejezetten jóváhagyott
West US 3-as tartalékmegoldást ezután egy szolgáltatásoldali kiépítési korlátozás blokkolta;
nem hozott létre tartalékcsoportot. A további kiépítési kísérleteket leállítottuk. Az Azure
ügyfélszolgálatának kell feloldania ezt a korlátozást; az identitások, régiók vagy API-k megváltoztatása
nem jelent megkerülő megoldást.
nem jelent megkerülő megoldást.

A felhasználó kérésére mindkét eredeti ARM-koordinációt megszakítottuk, és ennek tényét
megerősítettük `Canceled`. A befejezett kiegészítő erőforrásokat kezdetben felülvizsgálatra megtartottuk.
A felhasználó ezt követően jóváhagyta, hogy kizárólag a fennmaradó
kiskereskedelmi érvényesítési csoportot töröljük, és kifejezetten kérte a dedikált csevegési Foundry-csoport megtartását.
A kiskereskedelmi csoport törlése befejeződött, egy későbbi, kifejezett létezésellenőrzés pedig megerősítette,
hogy a csoport már nem létezik. A megtartott Foundry-csoport továbbra is létezik; mind a hat eredeti
ideiglenes csoportot és a fel nem használt tartalékcsoportot is ellenőriztük, és egyik sem létezik.
A végső ellenőrzés csak olvasási művelet volt: nem indítottunk újra törlést, nem véglegesen töröltünk helyreállítható elemeket,
és nem kíséreltünk meg további kiépítést. A megtartott Foundry-erőforrások
továbbra is költségeket okozhatnak; a törölt erőforrások számlázási adatai késhetnek.

Új elsődleges/osztályozói fiók létrehozása és egy teljes, több régiót érintő váz továbbra is
**nem minősített**. A megtartott csevegési Foundry-telepítést nem érintettük.

Az újrafelhasználható [szintetikus füstteszt-ellenőrző](../../../examples/retail-multiagent-arm-template/verify_inference.py)
mind a négy telepítést megköveteli, és hibát jelez, ha bármelyik hiányzik. A válasz,
a beágyazás alakjának, a HTTPS-célcímnek, az átirányítás megtagadásának és a hibaadatok kitakarásának ellenőrzését
a kiskereskedelmi tesztcsomag fedi le. Az elvárt szöveg elkészülte, pozitív használati érték vagy az előírt vektoralak nélkül elért HTTP-siker
nem számít sikeresnek.

### A teljes fejlesztőikonténer-kép buildje

A teljes features kép sikeresen buildelhető **Python 3.15 Bookworm rendszerrel.**. A
Trixie használatára tett kísérlet két beállítási hibát tárt fel: a Docker-funkcióhoz a
Docker CE kiválasztására (`moby: false`)volt szükség, a disztribúció Azure CLI-csomagjának pedig
hibás `monitor` importjai voltak. A Bookworm a Microsoft Azure CLI-csomagját telepíti `rdbms` a saját Python-környezetével; a CLI-nek és az alkalmazásnak nem kell
ugyanazt az interpreterverziót használnia. A Node-csomagok opcionális telepítését is
úgy módosítottuk, hogy elkerüljük a szükségtelenül hibás npm-regiszter-útvonalat.
A Node-csomagok opcionális telepítését is úgy módosítottuk, hogy elkerüljük a szükségtelenül hibás npm-regiszter-útvonalat.

Az elkészült kép
`sha256:903a6ae5a5f692894b1ff01ba1e3997f7fb2632aea9f5402eee15a22ef290a8b`.
Az alkalmazás Python-verziója **3.15.2**, az Azure CLI-é pedig **2.94.1**, A CLI
csomagban szállított Python-verziója **3.14.10**. eltér a külön tesztelt 3.15.3-as alkalmazásképekétől;
az azonos kisebb verziószámú címke nem jelenti azt, hogy a javítókiadás is azonos.
Az azonos kisebb verziószámú címke nem jelenti azt, hogy a javítókiadás is azonos.

Az **alapértelmezett, létrehozás utáni parancs továbbra is hibát jelez ezen az érvényesítési hálózaton, a nyilvános PyPI fájltárhelyével végzett
TLS-kézfogás során.**. Kifejezetten kiválasztott,
tanúsítvány-ellenőrzést végző nyilvános tükörrel a létrehozás utáni lépések és a szigorú workshop-fordítás
sikeresek. Ebben a futtatásban a `az monitor --help`parancs, a MySQL súgója és a tényleges Bicep-fordítás
is sikeres. A tükör használata választható; nincs beépítve az alapértelmezett konfigurációba. Lásd a
fejlesztőikonténer [útmutatóját.](../docs/chapter-01-foundation/dev-containers.md).
A tanúsítvány-ellenőrzést nem kapcsoltuk ki.

A buildek egy Git-/felhőállapot, felhasználói profilok,
SSH-ügynökök, regisztrációs hitelesítés, privát környezeti fájlok és csatlakoztatott
gazdagép-Docker-foglalat nélküli, exportált nyilvános checkoutot használtak. Nem futtattunk jogosultságemelt konténert. A Docker-funkciók telepítését
és a klienseszközöket ellenőriztük; a jogosultságemelt Docker-in-Docker démon viselkedése és
a VS Code/Codespaces interaktív indítása **nem** minősített ezen ellenőrzések alapján.

### Külső forráskód-rögzítések és az érvényesítés hatóköre

A külső kiegészítő ellenőrzés ezeket a pontos nyilvános commitokat használja, nem egy folyamatosan változó ágat.
A nevező **20 telepíthető alkalmazásegység**: külön deklarált
szolgáltatás külön egységnek számít, míg az egyesített API/és frontendképfájl egynek számít.
A forrás fordítása, a konténerképfájl létrehozása, a helyi HTTP-smoke teszt és az Azure-ba történő
telepítés különböző bizonyítéki szintek; egyik sem helyettesíti a következőt.

| Külső adattár | Archivált | Egységek | Rögzített nyilvános commit |
|---|---|---:|---|
| todo-nodejs-mongo | Igen | 2 | [16695b06631a](https://github.com/Azure-Samples/todo-nodejs-mongo/tree/16695b06631a166eb5dc90ea2f0d52b917578013) |
| todo-csharp-sql | Igen | 2 | [e75277cfae02](https://github.com/Azure-Samples/todo-csharp-sql/tree/e75277cfae02bcae40b6d92d7c3e409163aeef4e) |
| todo-csharp-sql-swa-func | Igen | 2 | [1819829b1ca8](https://github.com/Azure-Samples/todo-csharp-sql-swa-func/tree/1819829b1ca8ee89c3e531d51b2f25d130fbd592) |
| todo-python-mongo-swa-func | Igen | 2 | [693242134bb8](https://github.com/Azure-Samples/todo-python-mongo-swa-func/tree/693242134bb817a92fceacfd9866400f62843142) |
| container-apps-store-api-microservice | Nem | 3 | [ac6a0a4f8ba9](https://github.com/Azure-Samples/container-apps-store-api-microservice/tree/ac6a0a4f8ba9da0a089babf116ecbf41554c1ae7) |
| get-started-with-ai-chat | Nem | 1 | [c7db5d671c90](https://github.com/Azure-Samples/get-started-with-ai-chat/tree/c7db5d671c90e6a8ba8b6441697a48dc15023e99) |
| get-started-with-ai-agents | Nem | 1 | [abf8f3dabb2c](https://github.com/Azure-Samples/get-started-with-ai-agents/tree/abf8f3dabb2c30c004e9851dde0dc10f98aee6b3) |
| azure-search-openai-demo | Nem | 1 | [6ea003962ea1](https://github.com/Azure-Samples/azure-search-openai-demo/tree/6ea003962ea1bd3569eaf0c7d78bc5a111da9219) |
| contoso-chat | Igen | 1 | [028921fe3209](https://github.com/Azure-Samples/contoso-chat/tree/028921fe3209db3216075d34ced6c109de132533) |
| java-on-aca | Nem | 5 | [1d28e490dab3](https://github.com/Azure-Samples/java-on-aca/tree/1d28e490dab382de297c1e676a5142ca5bafb159) |

Az archivált források történeti referenciák maradnak, függetlenül attól, hogy egy build
sikeres-e. Az alábbi öt terv csak a karbantartott referenciákra vonatkozik, és nem
engedélyezi a felhőben történő futtatást vagy a forráskódjuk módosítását.

**A 20 egységszintű ellenőrzésből tizenegy fejeződött be:** négy konténerkép, két C# API
kiadási fordítás és öt Java-modul build/teszt (hét teszt sikeres volt).
Csak a Go-kép használta az alapértelmezett csomagútvonalat; a másik három sikeres
kép explicit nyilvános Python-tükröt használt. Mindkét C# API-nak szüksége volt az
alternatív hivatalos NuGet v2-végpontra. Ez nem jelenti azt, hogy tizenegy alkalmazásvégponttól végpontig tartó
vagy Azure-telepítési ellenőrzés sikerült. A Search eredménye a háttérképére vonatkozik, nem
a frontend csomagolására vagy a telepítési hookokra.

A többi **kilenc egység futtatása nem fejeződött be**. Az alapértelmezett Python-letöltések hibát jeleztek a
nyilvános fájlok TLS-tanúsítványa miatt; az npm belső telepítési hibát vagy tanúsítvány-ellenőrzés melletti, TLS 1.2-es hibát jelzett.
A nulla npm-kilépési kódot nem fogadtuk el sikernek, ha a szükséges buildeszközök hiányoztak.
A nulla npm-kilépési kódot nem tekintettük sikernek, ha hiányoztak a szükséges buildeszközök.
Az archivált Python todo API-nak emellett külön tesztfüggőségi hibája van:
a deklarált requirements fájlja nem tartalmazza a `httpx`csomagot, ezért a tesztek összegyűjtése még bármilyen
teszt vagy adatbázis-művelet előtt meghiúsult.

### Külső, egységszintű build-bizonyítékok

Az alábbi forrásútvonalak a rögzített nyilvános adattárakhoz képest értendők. A nyelvi
parancsok eldobható Linux-konténerekben futottak, a felsorolt könyvtárakban;
a Java-parancsok az adattár gyökérkönyvtárából futottak. A képsorok az alábbi
`docker build -f Dockerfile .` nyilvános környezetből készített buildre vonatkoznak, egy
hitelesítési adatokat nem tartalmazó Docker-klienskonfigurációval, amelynek socketjét nem csatoltuk be a
konténerbe. Az upstream alkalmazáskódot nem módosítottuk. A Python Dockerfile-ok másolási lépései
kizárólag a csomagok átvitelét érintő módosítást tartalmaztak.
A külső források által deklarált SDK-/alap-/és futtatókörnyezeti verziókat teszteltük, nem
frissítettük, és nem tanúsítottuk a tanfolyam jelenlegi helyi kiadási alapverziójával való kompatibilitásukat.

| Egység | Forrásútvonal | Parancs és eredmény |
|---|---|---|
| Node todo web | `src/web` | `npm ci --include=dev`: npm belső kilépéskezelő-hibával, 0-s kilépési kóddal; `npm run build`: 127-es kilépési kód, hiányzó `tsc` |
| Node todo API | `src/api` | Ugyanaz a telepítési eredmény; `npm run build`: 127-es kilépési kód, hiányzó előzetes build `eslint` |
| C# SQL API | `src/api` | `dotnet restore Todo.Api.csproj --configfile /workspace/NuGet.Config` és `dotnet build Todo.Api.csproj -c Release --no-restore`: mindkettő 0-s kilépési kóddal, két nullable figyelmeztetés |
| C# SQL web | `src/web` | `npm ci --include=dev`: belső hibával, 0-s kilépési kóddal; `npm run build`: 127-es kilépési kód, hiányzó `tsc` |
| C# Function API | `src/api` | Ugyanaz a kifejezett konfigurációval végzett visszaállítás: 0-s kilépési kód; `dotnet build Todo.Api.csproj -c Release -p:RestoreSources=https://www.nuget.org/api/v2/`: 0-s kilépési kód, a generált WorkerExtensions visszaállításával együtt |
| C# Function web | `src/web` | `npm ci --include=dev`: belső hibával, 0-s kilépési kóddal; `npm run build`: 127-es kilépési kód, hiányzó `tsc` |
| Python todo API | `src/api` | Alapértelmezett Docker-build: PyPI TLS-hiba. Tükörrel végzett `pip install -r requirements.txt -r requirements-test.txt`: 0-s kilépési kód; `pytest -s -q tests`: importálás közben 4-es kilépési kód, hiányzó `httpx`. Nem készült sikeres, tükörrel végzett build a képből |
| Python todo web | `src/web` | `npm ci --include=dev`: belső hibával, 0-s kilépési kóddal; `npm run build`: 127-es kilépési kód, hiányzó `tsc` |
| Store Node | `node-service` | Dockerfile-build: 1-es kilépési kód a következőnél: `npm install`; nem készült kép |
| Store Python | `python-service` | Tükörrel végzett Dockerfile-másolási build: 0-s kilépési kód |
| Store Go | `go-service` | Alapértelmezett Dockerfile-build: 0-s kilépési kód; hálózattól elszigetelt helyi `GET /inventory?id=smoke` a várt alapértelmezett választ adta vissza |
| AI Chat egyesített képfájl | `src` | Tükörrel végzett Dockerfile-másolás: 1-es kilépési kód a NodeSource/APT-beállításánál, a Python-függőségek után. A külön pnpm-bootstrap szigorú TLS mellett meghiúsult; a frontend buildig nem jutottunk el |
| AI Agents egyesített képfájl | `src` | Ugyanazok a képfájl-buildelési és pnpm-bootstrap hibák; a frontend buildig nem jutottunk el |
| Search háttérkép | `app/backend` | Tükörrel végzett Dockerfile-másolási build: 0-s kilépési kód; a frontend, a tesztek, a hookok és a felhőbeli smoke teszt nem futott le |
| Contoso Chat API-kép | `src/api` | Tükörrel végzett Dockerfile-másolási build: 0-s kilépési kód; következtetés nem történt/értékelés |
| Java API-átjáró | `src/spring-petclinic-api-gateway` | `mvn -B -f src/pom.xml -pl spring-petclinic-api-gateway -am test`: 0-s kilépési kód, négy teszt |
| Java customers | `src/spring-petclinic-customers-service` | Ugyanaz a Maven-parancs a következővel: `-pl spring-petclinic-customers-service`: 0-s kilépési kód, egy teszt |
| Java vets | `src/spring-petclinic-vets-service` | Ugyanaz a Maven-parancs a következővel: `-pl spring-petclinic-vets-service`: 0-s kilépési kód, egy teszt |
| Java visits | `src/spring-petclinic-visits-service` | Ugyanaz a Maven-parancs a következővel: `-pl spring-petclinic-visits-service`: 0-s kilépési kód, egy teszt |
| Java chat-agent | `src/spring-petclinic-chat-agent` | Ugyanaz a Maven-parancs a következővel: `-pl spring-petclinic-chat-agent`: 0-s kilépési kód; teszteket nem jelzett, és modellt sem hívott meg |

Az öt todo frontend/API-ja, amelyek npm-fordítása meghiúsult, a
`npm ci --include=dev` beállítást használta, a `NODE_OPTIONS=--tls-max-v1.2` szigorú SSL pedig továbbra is
engedélyezve volt. A két AI `npm install -g pnpm@10.6.0` gyorsindító közös próbálkozása
1-es kilépési kóddal zárult TLS-kézfogási riasztás miatt. A szintaktikai ellenőrzéseket és a befejezett
függőségtelepítéseket nem számítjuk sikeres alkalmazásbuildnek.

Az alternatív Python-forrás a következő volt:
`https://pypi.tuna.tsinghua.edu.cn/simple`, amelyet kifejezetten választottunk a
`--index-url` beállítással tiszta build-munkaterületeken, soha nem állandó gazdagépbeállításként.
A tanúsítvány-ellenőrzés végig engedélyezve maradt. A nyilvános tükör külön
csomagellátási bizalmi döntést jelent, nem pedig a privát függőségek vagy
alkalmazásadatok továbbításának módját; saját munkájához használjon a szervezet által jóváhagyott forrást.

Mindkét C# build .NET 8 SDK-tárolókat és ideiglenes `/workspace/NuGet.Config`
használt, amelynek csomagforráslistája kizárólag a következőt tartalmazta: `https://www.nuget.org/api/v2/`.
A Function-build ezt a forrást kifejezetten átadta a generált
WorkerExtensions-visszaállításhoz is. Ezeket az ideiglenes beállításokat nem véglegesítettük az upstream adattárban.
Az archivált források sikeres fordítása nem jelenti a futtatókörnyezet támogatásának jóváhagyását.

Nem futtattunk külső AZD-hookokat, felhőtelepítéseket, modellhívásokat, közös adatbázis-módosításokat
vagy emelt jogosultságú futásidejű teszteket. A Java-fordítás/tesztjei nem tanúsítják a
konténerképeit vagy szolgáltatásait. Itt a Go HTTP-smoke teszt az egyetlen külső szolgáltatás
futásidejű smoke tesztje; a többi sikeres ellenőrzés csak build/és teszt.

### Külső telepítési terv: Container Apps Store API

Használjon új, dedikált erőforráscsoportot egy külön jóváhagyott régióban. Az alapkonfigurációhoz szükséges
egy privát regisztrációs adatbázis, egy Container Apps-környezet, három szolgáltatás, Log Analytics,
Application Insights, Cosmos DB, egy orders-adatbázis/tároló és Dapr-állapot.
A Cosmos-tároló automatikus skálázásának felső határa 4000 RU/s. Az első teszt előtt tiltsa le az opcionális API
Managementet, ahelyett hogy elfogadná annak Bicep-alapértelmezését.

Az erőforrások létrehozása előtt rendezze az upstream sablon/felhasználónév- és jelszóparamétereit,
valamint a Cosmos-kulcsalapú állapotkomponenst. Előnyben részesítse a hatókörhöz kötött, felügyelt identitással történő regisztrációs adatbázis-elérést
és a Dapr állapotának támogatott, Entra-alapú elérését. Ne írjon hitelesítő adatokat paraméterfájlba, és ne módosítsa észrevétlenül a külső sablont, majd állítsa, hogy ellenőrizte.
Ne módosítsa észrevétlenül a külső sablont, majd állítsa, hogy ellenőrizte.
A terv jóváhagyásához előbb külön felülvizsgált, jelszó nélküli konfiguráció szükséges.
Ezután készítse el és/küldje fel a három képet, ellenőrizze a felülvizsgált sablont és az előnézetet,
telepítse, majd tesztelje `/`, `/inventory?id=smoke`, továbbá csak kifejezett jóváhagyással végezzen
szintetikus rendelésírásokat és/olvasásokat. A felhasználói felülvizsgálatig tartsa meg az összes erőforrást; csak külön takarítási jóváhagyás után törölje a pontosan azonosított
dedikált erőforráscsoportot.

### Külső telepítési terv: AI Chat gyorsindító

Használjon új erőforráscsoportot és AI-projektet, ne a megtartott tanfolyami projektet. Az upstream
alapkonfiguráció AI-fiókot,/projektet és chattelepítést, Storage-ot, regisztrációs adatbázist,
monitorozást, Container Apps-környezetet,/alkalmazást, munkaterhelési identitást és szerepkör-hozzárendeléseket tartalmaz.
A Search opcionális, és alapértelmezés szerint ki van kapcsolva. Ellenőrizze az upstream modell/verzióját és/kapacitását
az aktuális regionális katalógus alapján, ne feltételezze, hogy az alapértelmezett értékek továbbra is
megfelelőek.

Tekintse át az `preup` környezeti érvényesítési és `postdeploy` szkripteket a futtatásuk előtt
`azd up`. Ellenőrizze a régiót, a modellkvótát, a szerepkör-hozzárendelési jogosultságokat és a
kulcs nélküli munkaterhelés-elérést; hagyja letiltva a GenAI-tartalmak rögzítését. A sablon
érvényesítése és/előnézete, valamint a kifejezett telepítési jóváhagyás után tesztelje a felhasználói felület gyökérútvonalát és egy
szintetikus `/chat` kérést, amelynek kimenete teljes. Az új erőforrásokat a felülvizsgálatig tartsa meg; a takarításhoz az erőforráscsoport pontos azonosítására vonatkozó jóváhagyás szükséges, a soft-delete viselkedésével együtt.
a felülvizsgálatig; a törléshez a pontos erőforráscsoport jóváhagyása szükséges, a soft-delete viselkedését is beleértve.

### Külső telepítési terv: AI Agents gyorsindító

Használjon egy másik, új erőforráscsoportot és/projektet a rögzített Bicep által engedélyezett régióban
(`eastus`, `eastus2`, `swedencentral`, `westus`, vagy `westus3`), az aktuális
ügynök- és/modell-elérhetőség függvényében. Az alapkonfiguráció AI-fiókot,/projektet és modellt,
Storage-ot, regisztrációs adatbázist, monitorozást, egy Container Apps-környezetet és/alkalmazást, munkaterhelési
identitást és szerepkör-hozzárendeléseket tartalmaz. Az opcionális Search és a beágyazások alapértelmezés szerint ki vannak kapcsolva.
A paraméterfájl és a Bicep tartalékmodell-beállításai eltérnek; ezeket kifejezetten rendezze.

Tekintse át az összes AZD-hookot, tiltsa le az üzenettartalom nyomon követését, érvényesítse a kiválasztott
modell/verzióját,/SKU-ját,/kapacitását, és készítsen csak erőforrás-létrehozást tartalmazó előnézetet a jóváhagyás előtt.
Ezután hozzon létre erőforrásokat,/telepítsen a felülvizsgált `azd up` folyamattal, tesztelje a `/`felületet, és próbálja ki a
minta `/agent` végpontját szintetikus bemenetekkel. Az ügynökök értékelése vagy a
red-team-munkafolyamatok külön díjköteles műveletek, nem automatikusan végrehajtott smoke
ellenőrzések. A felülvizsgálatig tartsa meg az erőforrásokat és a szintetikus tesztállapotot; a takarításhoz
külön jóváhagyás szükséges a pontosan azonosított erőforráscsoportra.

### Külső telepítési terv: Search + OpenAI-bemutató

Először válassza ki a tárhely célt: a rögzített Bicep alapértelmezés szerint App Service-t használ B1-csomaggal, annak ellenére, hogy a README Container Apps-et említ. A kezdeti terv egy
új B1-csomagból,
Web Appból, Basic Searchből, OpenAI chat- és/beágyazás-telepítésekből, Storage-ból és/monitorozásból áll.
Hagyja kikapcsolva az opcionális Speech szolgáltatást, a Cosmos-előzményeket, az értékelést és a felhőbeli adatbetöltést.
Kifejezetten válassza ki az aktuális modellneveket, verziókat, telepítési neveket, SKU-kat és
kapacitásokat; a környezeti helyettesítések nem tekinthetők ellenőrzött telepítési alapértelmezéseknek.

Tekintse át az AZD-hookokat és az indexelési viselkedést, csak generált dokumentumokat használjon, és ellenőrizze
az alkalmazás Search-hozzáféréséhez szükséges Entra-szerepköröket,/az OpenAI- és/Storage-hozzáférést. A regionális ellenőrzések,
érvényesítés,/előnézet és telepítési jóváhagyás után futtassa a felülvizsgált `azd up`munkafolyamatot, ellenőrizze a
`/`szolgáltatást, és vizsgáljon meg egy szintetikus `/chat` választ a várt hivatkozásokkal. Soha ne helyezzen
privát dokumentumokat a seed-data könyvtárba. A Search akkor is költségeket okozhat,
ha a telepítés megszakadt. A felülvizsgálat idejére tartsa meg a dedikált erőforráscsoportot, majd
kérjen jóváhagyást a pontos hatókörű törléshez.

### Külső telepítési terv: Java Container Appsen

Használjon új, dedikált erőforráscsoportot egy upstream által engedélyezett régióban. Az alapkonfigurációban van egy
regisztrációs adatbázis, identitások, VNet-/alhálózat, Container Apps-környezet, három felügyelt Java
komponens, öt alkalmazásszolgáltatás, MySQL Flexible Server/adatbázis, monitorozás és
OpenAI. Az adatbázis alapértelmezései: Burstable B1ms, 20 GB, hétnapos biztonsági mentés, HA nélkül.
A telepítési konfiguráció kiválasztása előtt tekintse át az elavult beágyazási alapértelmezést és az elavult képfájlokat az aktuális életciklus és képtámogatás szempontjából.
A telepítési konfiguráció kiválasztása előtt ellenőrizze az aktuális életciklust és a képek támogatottságát.

Először oldjon fel egy második eltérést: a paraméterek elavult, előre elkészített MCR
képeket választanak, míg a `azure.yaml` forrásból történő buildet ír le, és az egyéni `up` munkafolyamata
csak erőforrásokat hoz létre. Kifejezetten válasszon az előre elkészített és a forrásból létrehozott képek között; egyik útvonalat sem tanúsítja a Maven-build.
Rendezze a rendszergazdai jelszó
kezdeti beállítását és az Azure-szolgáltatások széles körű adatbázis-tűzfalszabályát is a jóváhagyás előtt.
Részesítse előnyben a jelszó nélküli adatbázis-/inicializálási hozzáférést, ahol ez támogatott; jelszó
fájl vagy titkot tartalmazó parancssor használatát ez a terv nem engedélyezi. E döntések után tekintse át a hookokat, ellenőrizze az
előnézetet, telepítse a kiválasztott image-útvonalat, és/tesztelje az átjárót, valamint a Petclinic csak olvasható útvonalait. Egy szintetikus chatügynök-hívás
külön modell-ellenőrzés. Őrizzen meg mindent áttekintés céljából; a későbbi takarításnak
kizárólag
a kifejezetten engedélyezett csoportra szabad korlátozódnia, külső erőforrások újrafelhasználása nélkül.

## Dokumentációs és lefedettségi korlátok

A meglévő hivatkozásellenőrző egységteszt-csomag sikeresen lefut, a szigorú MkDocs-műhelybuild pedig
sikeres a `requirements-dev.txt` izolált környezetben történő visszaállítása után.
A végső offline angol nyelvű ellenőrzés a következőket jelzi: **67 fájl, 725 helyi hivatkozás, nulla hiba**;
272 külső URL-je szerepel a leltárban, letöltésük nem történt meg.

Az angol nyelvű fejezetek részleges Bicep-/YAML-/Python-integrációs részleteket, kézi
parancsokat és külön karbantartott külső sablonokat tartalmaznak. Ezek **nem mind
önállóan futtatható alkalmazások**. Ne futtasson minden kódkerítéssel határolt blokkot szkriptként,
és ne állítsa, hogy a helyi tesztek igazolták a külső projekteket. A korábbi, dátummal ellátott
novemberi áttekintések történeti bizonyítékok, nem decemberben frissen lefuttatott tesztek.

A kezdeti audit a gyökérszintű README, az angol nyelvű fejezetek, az erőforrások és a műhely kódkerítéssel határolt blokkjainak leltárában
a következőket találta: **42 Python-blokk**, mindegyike elemezhető a Python 3.13
`ast.parse`. Ez kizárólag a
szintaxist ellenőrzi, nem az importokat, a szolgáltatásokkal való kompatibilitást, a hiányzó alkalmazáskódot, a hitelesítő adatokat vagy a futásidejű viselkedést. Ugyanez a leltár 105 Bicep-
részletet, 59 YAML-blokkot és 474 egyszerű Bash-blokkot tartalmaz; ezeket nem futtatták le tömegesen.
A Bash telepítő
kiskereskedelmi/szkriptek és a PowerShell-telepítőszkript átmennek a szintaktikai ellenőrzéseken.
A kezdeti audit nem építette fel a dev-container image-et és annak/feature-jeit teljes körűen;
az utólagos eredmények megkülönböztetik az image buildjét a működő eszközöktől és a post-create
végrehajtástól.

A generált `translations/` és `translated_images/` fájlok nem kerültek módosításra.
Élő hitelesítő adatok, környezeti dumpok, fiókazonosítók vagy kapcsolati
karakterláncok nem kerülhetnek ebbe az ellenőrzési feljegyzésbe.

A példák indexében hivatkozott mind a tíz külső tároló elérhető. Öt archivált: a négy
hivatkozás és `todo-*` a(z) `contoso-chat`. Ezek most kifejezetten
történeti hivatkozások; a gyökérszintű gyorsindító a karbantartott helyi Flask API-t használja.
A fenti, rögzített buildbizonyíték nem igazolja, hogy az öt karbantartott
külső alkalmazás végponttól végpontig telepíthető vagy futtatható.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->