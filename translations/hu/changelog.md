# Változásnapló – AZD kezdőknek

## Bevezetés

Ez a változásnapló az AZD kezdőknek adattár összes jelentős változását, frissítését és fejlesztését dokumentálja. A szemantikus verziószámozás elveit követjük, és azért vezetjük ezt a naplót, hogy segítsünk megérteni, mi változott az egyes verziók között.

## Tanulási célok

A változásnapló áttekintésével Ön:
- tájékozódik az új funkciókról és tartalmi kiegészítésekről
- megismeri a meglévő dokumentáció fejlesztéseit
- nyomon követi a hibajavításokat és korrekciókat, hogy az információk pontosak legyenek
- figyelemmel kíséri a tananyag fejlődését

## Tanulási eredmények

A változásnapló bejegyzéseinek áttekintése után Ön képes lesz:
- azonosítani az új tananyagokat és a tanuláshoz elérhető forrásokat
- megérteni, mely szakaszokat frissítették vagy fejlesztették
- a legfrissebb anyagok alapján megtervezni a tanulási útvonalát
- visszajelzést és javaslatokat adni a jövőbeli fejlesztésekhez

## Verzióelőzmények

### [Unreleased] - 2026-12-10

#### Mintaprojekt korszerűsítése és ellenőrzése
- Rögzített azd-verzió: **1.40.2**, az aktuális helyi alkalmazásfüggőségek, valamint az aktuális alapkiadás és a Foundry-csomag minimális verziója közötti különbség.
- Korszerűsítettük a négy helyi alkalmazást, és ellenőriztük dokumentált, Azure-ra épülő működésüket: Flask CRUD, átjáró/termékkérések és korrelált telemetria, SQL-adattárolás a megfelelő felügyelt identitással, valamint jelszó nélküli csevegés beszélgetési előzményekkel.
- Javítottuk a kiskereskedelmi modell/verzióját,/az SKU alapértelmezett értékeit, és hozzáadtunk egy szintetikus, Entra-alapú következtetési ellenőrzőt a teljes válaszra, a pontos válaszra, a beágyazások alakjára, az átirányításokra és a privát hibákra vonatkozó biztosítékokkal. A dokumentációs CI-ban tizenegy kiskereskedelmi regressziós teszt fut Azure-hitelesítő adatok nélkül.
- Elkészítettük a Bookworm dev container teljes szolgáltatásokat tartalmazó lemezképét, és kijavítottuk a Docker-szolgáltatásokkal, az opcionális Node-csomagok telepítésével és az Azure CLI csomagolásával kapcsolatos problémákat.
- Rögzítettük tíz külső adattár verzióját, és dokumentáltuk mind a 20 összetevő ellenőrzésének eredményét: négy lemezkép, két C# API-fordítás és öt Java-modul összeállítási/tesztellenőrzés készült el; kilenc egység ellenőrzése továbbra is blokkolt.

#### Dokumentáció és tanulási útvonal
- Hivatkozást adtunk a [minták ellenőrzési jelentésére](examples/VALIDATION.md) a kurzus és a fejezetek belépési pontjairól, a korábbi fejezetellenőrzéseket elkülönítve az újonnan végrehajtott mintaellenőrzésektől.
- Frissítettük a [tanulási útmutatót](resources/study-guide.md) és a kezdőknek szóló gyorsútmutatókat, hogy archivált teendőlista-sablonok helyett a karbantartott Flask-mintát használják.
- Megkülönböztettük a helyileg futtatható alkalmazásokat, a kiskereskedelmi helyőrzőket, a külső forrásból történő összeállításokat, a modellkövetkeztetést és az éles környezetre való felkészítéssel kapcsolatos munkát.
- Dokumentáltunk öt különálló külső telepítési tervet, kizárólag szintetikus bemeneteket, jelszó nélküli hitelesítést és egyértelmű felelősségi köröket a takarításért.

#### Korlátozások és adatvédelem
- A teljes, több régióra kiterjedő kiskereskedelmi erőforrás-kiépítést a szolgáltatási kapacitás és egy szolgáltatásoldali kiépítési korlátozás akadályozza. A sikeres készlet/beágyazási következtetés nem igazolja a teljes kiskereskedelmi alkalmazás működőképességét.
- Az alapértelmezett dev container létrehozás utáni lépései során nyilvános PyPI TLS-hibák léptek fel; a tanúsítványt ellenőrző, kifejezetten megadott tükörútvonal sikeres volt. A jogosultsággal futó Docker-in-Docker-környezetet és az interaktív Codespaces-indítást nem teszteltük.
- A külső összeállítás-ellenőrzések tiszta, nyilvános forráskódot használtak; az alternatív, nyilvános csomagátviteli módokat kifejezetten feltüntettük. Nem használtunk külső felhőtelepítést, privát adatokat, eltárolt API-kulcsokat vagy jelszavakat.
- A nyilvános jelentésekből kimaradnak a privát fiókok/erőforrás-azonosítói, végpontértékei, környezeti változóinak kiíratásai, tokenjei, modellkimenetei és vektorai. Az archivált hivatkozások és a változásnapló régebbi bejegyzései történeti információk, nem aktuális telepítési javaslatok.
- A külön jóváhagyott kiskereskedelmi erőforrások törlése befejeződött, és kifejezetten ellenőriztük az erőforráscsoport hiányát. A dedikált csevegési Foundry-csoport megmaradt; az eredeti ideiglenes csoportok és a nem használt tartalékcsoport hiányoznak. A törlést nem kezdeményeztük újra, és nem töröltünk nem kapcsolódó erőforrásokat, illetve nem hajtottunk végre helyreállíthatatlan törlést.

### [v3.25.0] - 2026-11-09

#### A Microsoft Foundry-bővítmény 1.0 általánosan elérhetővé vált

Az `microsoft.foundry` 1.0-s csomag **elérhetővé vált, és általánosan használható**, a [2026. november 5-i bejelentés szerint](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/). A kurzus mostantól a kiadott GA-munkafolyamatot tanítja, nem egy közelgő kiadást. Kezdje az AZD **1.37.0-s vagy újabb verziójával** és `azd ext install microsoft.foundry`.

#### A kurzusfrissítés tartalma
- Az angol nyelvű útmutató az általánosan elérhető csomagot használja alapértelmezett telepítési módként, és ismerteti a hét, egymástól függetlenül verziózott alapbővítményt.
- Egy [hostolt ügynököket bemutató útmutató](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) az upstream Python Agent Framework Responses API-mintát, az aktuális uv-verziót, a Python 3.13-as vagy újabb verzióját, az új/vagy meglévő projekt kiválasztását, a modellek újrafelhasználását és a felülvizsgálatot mutatja be. `azure.yaml`.
- A helyitől a felhőig tartó munkafolyamat az Agent Inspectorral végzett tesztelést, az Azure-alapú modellhívások költségeit, a távoli kódösszeállításokat, a telepített alkalmazás meghívását, a felhőbeli nyomkövetést, a telepítés előnézetét, a naplókat és a diagnosztikát ismerteti.
- A különálló értékelési útmutató bemutatja az adatkészletek létrehozását és áttekintését,/az értékelési szempontok beállítását, egy névvel ellátott értékelés konfigurálását, az eszközök regisztrálását és az eredmények vizsgálatát. A korábbi értékelési/optimalizálási útmutatások migrációs előzménynek számítanak, nem pedig az aktuális kiadás alapjának.
- A Foundry CI/CD útmutatója kitér a futtatókörnyezeti bővítmények telepítésére, a hitelesített üzembe helyezésre, az értékelési eszközök/elérésére és egy kifejezett minőségi ellenőrzési kapura.
- A takarítási útmutató megkülönbözteti az újonnan létrehozott és az újrafelhasznált Foundry-projekteket. A workshop külön hivatkozik a GA-gyakorlatra anélkül, hogy felváltaná a mintára jellemző teszteket.
- A kurzus navigációja, tanulási céljai, előfeltételei, összefoglalója, GYIK-je és tanulási útmutatója tükrözi a GA-munkafolyamatot. A létrehozott fordításokat nem szerkesztjük kézzel.

#### Az áttekintés hatóköre
- A GA-bejelentés, a hivatkozott Microsoft Learn-útmutatás és az upstream mintakonfiguráció alapján. Nem történt élő Azure-erőforrás-kiépítés, telepítés, modellhívás vagy értékelés.
- A csomag GA-státusza nem jelenti azt, hogy minden opcionális funkció, független bővítmény vagy SDK is GA-státuszú, és azt sem igazolja, hogy a példák éles környezetre alkalmasak.

### [v3.24.0]- 2026-11-04

#### Javítva
- Javítottuk az angol kurzusnavigációt, az áthelyezett oldalak útvonalait, a hiányzó horgonyokat és az elavult külső hivatkozásokat, köztük a 2. fejezet éles környezetű AI-útmutatóra mutató hivatkozását.
- A jelenlegi útmutatást összevetettük a közzétett AZD 1.37.2, agents 1.0.0-beta.23 és evaluations 1.0.0-beta.2 verziókkal. Dokumentáltuk a különálló `azd ai eval` munkafolyamatot és az optimalizálási konfiguráció migrációját.
- Javítottuk a nem támogatott CLI-jelzőket, a hitelesítési határokat, a titkos környezeti változókra vonatkozó/egyszerű szöveges útmutatást, az infrastruktúra-frissítéseket, a modellkonfigurációt és a romboló hatású helyreállítási példákat.
- A workshopot frissítettük az aktuális AI Agents-minta alapján; ez magában foglalja a tényleges hookokat, a konfigurációs bemeneteket, az értékelési teszteket, a red teaming belépési pontjait és a megfigyelhetőséget.
- Javítottuk a példák megvalósítására vonatkozó állításokat, és kijavítottuk a kapcsolódó alkalmazás-/infrastruktúra-/konfigurációs problémákat. A kiskereskedelmi architektúrát bemutató anyag egyértelműen megkülönbözteti az architektúrát a teljesen működő alkalmazástól.
- Visszaállítottuk a CodeQL nyelvi mátrixát, a dev containerhez a támogatott Node.js 24-et választottuk, a telepítés-ellenőrzők pedig mostantól jelzik a sikertelen verzióparancsokat.

#### Hozzáadtunk egy
- angol nyelvű, offline hivatkozás-/horgony-ellenőrzőt, regressziós teszteket és egy dokumentációs munkafolyamatot, amely szigorú módban a workshopot is összeállítja. A létrehozott fordítások és a lefordított képek nem tartoznak ide.

#### Az ellenőrzés hatóköre
- A forráskód, a szintaxis, a konfiguráció, a helyi működés és a hálózati hivatkozások ellenőrzése nem igazolja az élő Azure-telepíthetőséget, a kvótákat, az RBAC-beállításokat, a regionális modell-elérhetőséget, a számlázást, a biztonsági megfelelőséget vagy az éles környezetre való felkészültséget.
- Az alábbi régebbi bejegyzések történeti feljegyzések, nem aktuális parancs- vagy kiadási útmutatások.

### [v3.23.0] - 2026-07-13

#### AZD 1.27.1 frissítés: verziók aktualizálása
**Ez a verzió ismét ellenőrzi a kurzust a `azd` `1.27.1` (2026. júliusi legfrissebb stabil kiadással) és az aktuális előzetes AI-ügynökbővítménnyel `azure.ai.agents` `1.0.0-beta.5`összhangban, és az 1.26.0, 1.27.0 és 1.27.1 kiadás után minden „ellenőrizve a következővel” jelölést frissít.**

#### Módosítások
- **✅ Frissítettük az ellenőrzés alapját:** a `azd 1.25.6` (2026. júniusi állapotról) erre: `azd 1.27.1` (2026. júliusi állapot) a gyökérszintű README-ben, minden fejezet README-jében, az 1. fejezet dev containeres leckéjében (beleértve a rögzített verziójú példákat), a 4. fejezet egyéni sablonokról szóló leckéjében, az 5. fejezet többügynökös leckéjében és a workshop dokumentumaiban
- **🤖 Frissítettük a 2. fejezet ellenőrzési alapját** erről: `azd 1.23.12` (2026. március) erre: `azd 1.27.1` az alábbiakban `agents.md`, `ai-model-deployment.md`, `ai-workshop-lab.md`, valamint `microsoft-foundry-integration.md`a validálási megjegyzések dátumait 2026-07-13-ra frissítettük
- **🧩 Frissítettük az AI-ügynökbővítményt** erről: `azure.ai.agents` `0.1.40-preview`/`0.1.18-preview` az aktuális `1.0.0-beta.5` kiadásra a 2. fejezet README-jében, valamint a `agents.md`
- **🧪 workshop validálási példájának** (`azd version` kimenetét) erre frissítettük: `1.27.1`

#### Megjegyzések a releváns azd-kiadásokról (1.26.0 → 1.27.1)
- **1.26.0 (2026-06-24):** Azure Functions-támogatás a Flex Consumption csomaghoz, `azd config sub-filter` bérlőnkénti előfizetésszűrők és önálló bővítménycsomagok (`azd x pack --bundle`), valamint `azd tool install azure-skills`
- **1.27.0 (2026-06-30):** Azure AI Foundry-projektek modellezése/az ügynökök közvetlenül a `azure.yaml` (Bicep nélküli/Terraform nélküli inicializálással), konténeres telepítés támogatása App Service-hez (`host: appservice` + `language: docker`), közvetlenül `-s/--source` a `azd extension` parancsokhoz, valamint `azd tool uninstall`
- **1.27.1 (2026-07-09):** `--no-dependencies` jelző a következőhöz: `azd extension install`, az elavult modellek alapértelmezés szerint kimaradnak a katalógusból/a kvótára vonatkozó kérdésekből, valamint számos hibajavítás

#### Frissített fájlok
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md`
- `docs/chapter-01-foundation/dev-containers.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/ai-model-deployment.md`
- `docs/chapter-02-ai-development/ai-workshop-lab.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-04-infrastructure/custom-templates.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-08-production/README.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`

### [v3.22.0] - 2026-06-16

#### Hiánypótlás kezdőknek #2: Sablonkészítés, dev containerek, Pulumi, Azure DevOps, szolgáltatásnevek és egyebek
**Ez a verzió megszünteti az azd-coverage elemzés által feltárt fennmaradó középhaladó hiányosságokat: saját sablon készítése és közzététele, reprodukálható dev containeres/és Codespaces-környezetek, a Pulumi infrastruktúra-szolgáltató, egy Azure DevOps CI/CD-útmutató, szolgáltatásnév-alapú hitelesítés, a gazdagép kiválasztására vonatkozó útmutatás (AKS/Spring Apps), `azd restore`/`azd package` magyarázatok, a hookok hibakezelése, valamint a csapatok/megosztott környezeteinek gyakorlatai.**

#### Hozzáadva
- **🧱 Új lecke a 4. fejezetben** `docs/chapter-04-infrastructure/custom-templates.md` — saját azd-sablon készítése: kötelező struktúra (`azure.yaml`, `infra/`, `src/`), a `metadata.template` mező, az infrastruktúra paraméterezése a `uniqueString()` erőforrás-token és a `azd-env-name` címke használatával, helyi tesztelés a `azd init --template <local-path>`segítségével, közzététel GitHubon és beküldés az Awesome AZD-galériába
- **📦 Új lecke az 1. fejezetben** `docs/chapter-01-foundation/dev-containers.md` — reprodukálható azd-környezetek Dev Containers és GitHub Codespaces használatával: minimális `.devcontainer/devcontainer.json` a hivatalos `ghcr.io/azure/azure-dev/azd` funkció használatával, nyelvspecifikus funkciókkal, `docker-in-docker` konténergazdákhoz és `azd auth login --use-device-code` távoli bejelentkezéshez
- **🧩 Pulumi azd-vel** szakasz a következőben: `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: pulumi`, a Pulumi mappaszerkezete, az azd-környezetekhez rendelt veremek, kötelező kimenetek/címkézés és azonos `azd up` / `azd down` munkafolyamat
- **🎯 Útmutatás a gazdagép kiválasztásához** a `docs/chapter-04-infrastructure/provisioning.md` — a `appservice`, `staticwebapp`, `function`, `containerapp`, `aks`kezdők számára is könnyen követhető összehasonlítás `springapp`a következőkről, valamint
- **🛠️ Azure DevOps CI/CD-útmutató** a következőben: `docs/chapter-08-production/production-ai-practices.md` — `azd pipeline config --provider azdo`, munkaterhelés-identitás-összevonást használó szolgáltatáskapcsolat (OIDC), a létrehozott `azure-dev.yml`, valamint a változócsoport beállítása
- **🔑 Szolgáltatásnevek (4. minta)** hozzáadva ehhez: `docs/chapter-03-configuration/authsecurity.md` — `az ad sp create-for-rbac`, interaktív beavatkozást nem igénylő `azd auth login` ügyféltitokkal vagy összevont/OIDC-hitelesítő adatokkal, a használatuk indokolt esetei és a hitelesítő adatok biztonságos tárolása
- **🪝 Hookok hibakezelése** alfejezet a következőben: `docs/chapter-04-infrastructure/deployment-guide.md` — kilépési kódok és `set -e`, `continueOnError`, hookok elszigetelt tesztelése a következőkkel: `azd hooks run`, operációsrendszer-specifikus parancsértelmezők és `--debug`
- **👥 Csapatok / megosztott környezetei** szakasz a következőben: `docs/chapter-03-configuration/configuration.md` — mi található a `.azure/`mappában, mit kell hozzáadni a gitignore-hoz, fejlesztőnkénti környezetek `azd env list`/`select`, valamint környezeti értékek megadása a CI/CD-ben
- **🧰 `azd restore` és kibővített `azd package`** magyarázatok a `resources/cheat-sheet.md` — a függőségek visszaállításával és telepíthető artefaktum készítésével, telepítés nélkül

#### Módosítva
- **🧭 A 4. fejezet leckéinek táblázata** frissítve az új „Saját sablon készítése” leckével (3. lecke)
- **🧭 Az 1. fejezet leckéinek táblázata** frissítve az új „Dev Containers és Codespaces” leckével (5. lecke); a navigációs láblécek összekötve `bring-your-own-app.md` és `dev-containers.md`

### [v3.21.0] - 2026-06-16

#### Kezdő hiánypótló anyag: gyakorlati többügynökös lecke, „Hozd a saját alkalmazásodat”, Terraform és CI/CD-bemutató
**Ez a verzió a kezdőknek szóló útmutató legnagyobb hiányosságait pótolja két új, gyakorlati leckével (egy telepíthető többügynökös bemutatóval és az azd hozzáadásával egy meglévő alkalmazáshoz), egy kezdőbarát bevezetővel a hookokhoz, egy Terraform az azd-vel szakasszal, egy lépésről lépésre bemutatott GitHub Actions-folyamattal, az új előzetes verziójú bővítmények magyarázatával és egy kifejezett telepítés-ellenőrzési ellenőrzőlistával.**

#### Hozzáadva
- **🤝 Új 5. fejezetbeli lecke** `docs/chapter-05-multi-agent/multi-agent-basics.md` — teljesen gyakorlati, telepíthető, kétügynökös bemutató (koordinátor + szakértők) egy valódi sablon használatával (`contoso-creative-writer`), kitérve arra, mikor érdemes többügynökös megoldást használni, a `azd up` munkafolyamatra, a telepített erőforrások megértésére, az ügynökök közötti nyomkövetésre, a testreszabásra és az eltávolításra
- **📦 Új 1. fejezetbeli lecke** `docs/chapter-01-foundation/bring-your-own-app.md` — meglévő projekthez az azd hozzáadásának módja a `azd init` („kód használata az aktuális könyvtárban”)megértése `azure.yaml` és `infra/`, `azd infra generate`a gazdagép felismerése, valamint a telepítés a következővel: `azd up`
- **🌐 Terraform az azd-vel** szakasz hozzáadva a következőhöz: `docs/chapter-04-infrastructure/provisioning.md` — `infra.provider: terraform` konfiguráció, `.tf` mappaszerkezet, szükséges `AZURE_*` kimenetek és `azd-env-name` címkézés, valamint azonos `azd up` / `azd down` munkafolyamat (pótolja azt a hiányt, hogy a Terraform támogatását állították, de csak a Bicep-et mutatták be)
- **⚙️ Lépésről lépésre bemutatott GitHub Actions-munkafolyamat** a `docs/chapter-08-production/production-ai-practices.md` — a GitHub-adattártól az automatizált telepítésekig: `azd pipeline config`, OIDC összevont hitelesítő adatok (tárolt titkok nélkül), a generált `azure-dev.yml`és a titkok, illetve változók használatára vonatkozó útmutatás
- **🪝 Kezdőknek szóló „Újak számodra a hookok?” bevezető** a `docs/chapter-04-infrastructure/deployment-guide.md` — mi az a hook, a hookfázisok táblázata, egy minimális első hook és hookok manuális futtatása a következővel: `azd hooks run`
- **✅ "„Telepítés ellenőrzése” ellenőrzőlista** az 5. lépéshez hozzáadva a következőhöz: `docs/chapter-01-foundation/first-project.md` — füstteszt, állapotvégpont ellenőrzése és egyértelmű sikerfeltételek
- **🧩 Magyarázat az új előzetes verziójú bővítményekről** `azure.ai.skills` és `azure.ai.connections` (mik ezek, és mikor érdemes használni őket) a `docs/chapter-08-production/production-ai-practices.md`

#### Módosítva
- **🧭 Az 5. fejezet leckéinek táblázata** javítva: `multi-agent-basics.md` mostantól az 1. lecke (az egyetlen teljesen gyakorlati lecke), egyértelműen jelezve, hogy a 2. lecke a 6. fejezetben található, a Retail-forgatókönyv pedig architektúratervezet, nem egyetlen paranccsal használható sablon
- **🧭 Az 1. fejezet leckéinek táblázata** most már tartalmazza az új „Hozd a saját alkalmazásodat” leckét (4. lecke)
- **🔗 Navigációs láblécek** frissítve: `first-project.md` mostantól előre mutató hivatkozás vezet ide: `bring-your-own-app.md`

#### Javítva
- **🧱 Megszüntettük a Terraformmal kapcsolatos „állított, de hiányzik” problémát** — a tananyag korábban a Terraform támogatására hivatkozott, de nem mutatta be
- **🔀 Javítottuk az 5. fejezet félrevezető kereszthivatkozásait** amelyek azt sugallták, hogy teljes többügynökös megvalósítás létezik, holott csak architektúratervezet volt

#### Frissített fájlok
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/bring-your-own-app.md` *(új)*
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-05-multi-agent/multi-agent-basics.md` *(új)*
- `docs/chapter-08-production/production-ai-practices.md`

---

### [v3.20.0] - 2026-06-16

#### AZD 1.25.6 frissítés, teljes ügynök-életciklus-parancsok és az Aspire márkanévváltása
**Ez a verzió ismét ellenőrzi a tananyagot a következőhöz képest: `azd` `1.25.6` (2026. június) és a `azure.ai.agents` `0.1.40-preview` bővítmény, az AI-útmutatást pedig az „ügynök vázának létrehozása” témájától a teljes ügynök-életciklusig bővíti (tesztelés → értékelés → optimalizálás → vizsgálat → törlés), bemutatja az új `azure.ai.skills` és `azure.ai.connections` előzetes verziójú bővítményeket, és megjegyzi a „.NET Aspire” → „Aspire” terméknévváltást.**

#### Hozzáadva
- **🔁 A teljes ügynök-életciklus bemutatása** kezdőknek és AI-mérnököknek a dokumentumokban:
  - `docs/chapter-01-foundation/azd-basics.md` — életciklus-táblázat (váz létrehozása → tesztelés → mérés → fejlesztés → vizsgálat → eltávolítás) hozzáadva a Bővítmények és AI-parancsok részhez
  - `docs/chapter-08-production/production-ai-practices.md` — Új „Az ügynök életciklusának kezelése” szakasz, amely a következőket tárgyalja: `azd ai agent invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`és `delete --force`
  - `resources/cheat-sheet.md` — Kibővített AI-ügynök-parancsok a következőkkel: `invoke`, `endpoint show`, `eval generate`, `optimize`, `code download`és `delete --force`
- **🧩 Új előzetes verziójú bővítmények** dokumentálva: `azure.ai.skills` (újrafelhasználható ügynökkészségek) és `azure.ai.connections` (Foundry-kapcsolatok) hozzáadva a bővítménytáblázathoz és a puskához
- **⏱️ Válaszidőre vonatkozó útmutatás** — `azd ai agent invoke` a példák most megjegyzik, hogy kiírja a teljes késleltetést és az első bájtig eltelt időt
- **📌 Verziójelzés** a gyökér README-ben, amely a tanulókat a következőhöz irányítja: `azd version` és `azd upgrade`

#### Módosítva
- **✅ Az ellenőrzési alapvonal frissítve** erről: `azd 1.23.12` (2026. március) erre: `azd 1.25.6` (2026. június) az összes fejezet README-fájljában és a workshop dokumentumaiban
- **🤖 A 2. fejezet bővítményére vonatkozó megjegyzés** frissítve erről: `azure.ai.agents` `0.1.18-preview` erre: `0.1.40-preview`
- **🧪 Workshop-ellenőrzési példa** (`azd version` kimenete) frissítve erre: `1.25.6`
- **🧭 README „Mi újdonság az azd-ben ma”"** frissítve, hogy kiemelje a teljes körű ügynök-életciklust, az új AI-bővítményeket és a közelmúltbeli használhatósági javításokat (`azd init` idempotencia, `azd auth login` az elavult tokenek törlése, `azd tool` első futtatáskor megjelenő kérdés)
- **📖 2. fejezet agents.md (4. lehetőség)** most már a telepítés utáni életciklus-parancsokhoz irányítja a tanulókat, nem áll meg ennél: `azd up`

#### Javítva
- **🏷️ Termékelnevezés** — hozzáadva az Aspire márkaváltására vonatkozó megjegyzés (a „.NET Aspire” neve mostantól egyszerűen „Aspire”); az azd Aspire-támogatása változatlan
- **🔎 Élő kiadás-ellenőrzés** az Azure Developer CLI kiadási hírcsatornája alapján megerősítette, hogy stabil CLI-verzióról van szó: `1.25.6` (2026-06-12) és `azure.ai.agents` `0.1.40-preview` (2026-06-15)

#### Frissített fájlok
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-08-production/README.md`
- `docs/chapter-08-production/production-ai-practices.md`
- `resources/cheat-sheet.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`

---

### [v3.19.1] - 2026-03-27

#### A kezdő bevezetés pontosítása, a beállítás ellenőrzése és az AZD-parancsok végső tisztítása
**Ez a verzió az AZD 1.23 ellenőrzési körét követő, kezdőkre összpontosító dokumentációs átdolgozás: pontosítja az AZD-első hitelesítési útmutatást, helyi beállítás-ellenőrző szkripteket ad hozzá, élő AZD CLI alapján ellenőrzi a fontos parancsokat, és eltávolítja a változásnaplón kívüli utolsó elavult angol forrású parancshivatkozásokat.**

#### Hozzáadva
- **🧪 Kezdő beállítás-ellenőrző szkriptek** a következőkkel: `validate-setup.ps1` és `validate-setup.sh` hogy a tanulók az 1. fejezet megkezdése előtt ellenőrizhessék a szükséges eszközöket
- **✅ Előzetes beállítás-ellenőrzési lépések** a gyökér README-ben és az 1. fejezet README-jében, hogy a hiányzó előfeltételek még azelőtt kiderüljenek, hogy a tanulók elkezdenék `azd up`

#### Módosítva
- **🔐 Kezdőknek szóló hitelesítési útmutató** most következetesen a következőt tekinti `azd auth login` az AZD-munkafolyamatok elsődleges útjának, a következőt pedig `az login` opcionális lehetőségként említi, kivéve, ha közvetlenül Azure CLI-parancsokat használnak
- **📚 Az 1. fejezet bevezető folyamata** most arra kéri a tanulókat, hogy a telepítés, hitelesítés és az első telepítési lépések előtt ellenőrizzék a helyi környezet beállításait
- **🛠️ Az ellenőrző üzenetei** most egyértelműen megkülönböztetik a kötelező követelményeket az opcionális Azure CLI-figyelmeztetésektől az AZD-t önmagában használó kezdők útvonalán
- **📖 Konfigurációs, hibaelhárítási és példákat bemutató dokumentumok** most különbséget tesznek a kötelező AZD-hitelesítés és az opcionális Azure CLI-bejelentkezés között, ott, ahol korábban mindkettőt kontextus nélkül mutatták be

#### Javítva
- **📋 Fennmaradó, angol forrásból származó parancshivatkozások** frissítve az aktuális AZD-formákra, többek között: `azd config show` a puskában, valamint `azd monitor --overview` ott, ahol az Azure Portal áttekintésére vonatkozó útmutatás volt szándékolva
- **🧭 Kezdőknek tett állítások az 1. fejezetben** pontosítva, hogy ne ígérjenek garantált hibamentességet vagy visszaállítási viselkedést minden sablon és Azure-erőforrás esetén
- **🔎 Élő CLI-ellenőrzés** megerősítette az aktuális támogatást a következőkhöz: `azd env get-values`, `azd template list`, `azd extension list --installed`, `azd copilot consent list`, `azd mcp start`, `azd provision --preview`, `azd monitor --logs`és `azd down --force --purge`

#### Frissített fájlok
- `README.md`
- `changelog.md`
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-01-foundation/installation.md`
- `docs/chapter-01-foundation/first-project.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-07-troubleshooting/README.md`
- `examples/container-app/README.md`
- `examples/database-app/README.md`
- `resources/cheat-sheet.md`
- `validate-setup.ps1`
- `validate-setup.sh`

---

### [v3.19.0] - 2026-03-26

#### AZD 1.23.12 ellenőrzése, a workshop-környezet bővítése és az AI-modellek frissítése
**Ez a verzió dokumentáció-ellenőrzési kört végez a következővel szemben: `azd` `1.23.12`, frissíti az elavult AZD-parancspéldákat, az AI-modellekre vonatkozó útmutatást az aktuális alapértelmezésekhez igazítja, és a workshop-utasításokat a GitHub Codespacesen túlra is kiterjeszti, hogy támogassa a dev containereket és a helyi klónokat.**

#### Hozzáadva
- **✅ Ellenőrzési megjegyzések az alapvető fejezetekben és a workshop dokumentumaiban** hogy egyértelmű legyen a tanulók számára az újabb vagy régebbi CLI-verziókkal tesztelt AZD-alap
- **⏱️ Telepítési időtúllépésre vonatkozó útmutatás** hosszan futó AI-alkalmazások telepítéséhez a következővel: `azd deploy --timeout 1800`
- **🔎 Bővítmények vizsgálatának lépései** a következővel: `azd extension show azure.ai.agents` az AI-munkafolyamatok dokumentumaiban
- **🌐 Kibővített útmutatás a workshop környezetéhez** a GitHub Codespaces, dev containerek és helyi klónok MkDocs-szal való használatáról

#### Módosítva
- **📚 Fejezetbevezető README-fájlok** most következetesen jelzik, hogy az ellenőrzés a következővel történt: `azd 1.23.12` az alapozó, konfigurációs, infrastruktúra-, többügynökös, telepítés előtti, hibaelhárítási és éles környezeti részekben
- **🛠️ AZD-parancsokra való hivatkozások** frissítve az aktuális formákra a dokumentumokban:
  - `azd config list` → `azd config show`
  - `azd env show` → `azd env list` vagy `azd env get-value(s)` a kontextustól függően
  - `azd auth whoami` → `azd auth status`
  - `azd monitor` → `azd monitor --overview` ott, ahol az Application Insights áttekintésére vonatkozó rész a cél
- **🧪 Provision előzetes verziójú példák** egyszerűsítve a jelenleg támogatott használatra, például: `azd provision --preview` és `azd provision --preview -e production`
- **🧭 Workshop-folyamat** frissítve, hogy a tanulók Codespacesben, dev containerben vagy helyi klónban is elvégezhessék a laborokat, ne csak Codespaces-futtatást feltételezzenek
- **🔐 Hitelesítési útmutatás** most előnyben részesíti a következőt: `azd auth login` az AZD-munkafolyamatokhoz, a következőt pedig `az login` opcionális lehetőségként kezeli, ha közvetlenül Azure CLI-parancsokat használnak

#### Javítva
- **🪟 Windows-telepítési parancsok** egységesítve az aktuális `winget` csomagnév írásmódjára a telepítési útmutatóban
- **🐧 Linux-telepítési útmutató** javítva, hogy elkerülje a nem támogatott disztribúció-specifikus `azd` csomagkezelői utasításokat, és ehelyett adott esetben a kiadási eszközökre mutasson
- **📦 MI-modellpéldák** frissítve a régebbi alapértelmezésekről, például `gpt-35-turbo` és `text-embedding-ada-002` a jelenlegi példákra, például `gpt-4.1-mini`, `gpt-4.1`, valamint `text-embedding-3-large`
- **📋 Telepítési és diagnosztikai kódrészletek** kijavítva, hogy a naplókban, szkriptekben és hibaelhárítási lépésekben a jelenlegi környezeti és állapotparancsokat használják
- **⚙️ GitHub Actions útmutató** frissítve erről: `Azure/setup-azd@v1.0.0` erre: `Azure/setup-azd@v2`
- **🤖 MCP/Copilot-hozzájárulási útmutató** frissítve erről: `azd mcp consent` erre: `azd copilot consent list`

#### Fejlesztések
- **🧠 MI-fejezet útmutatása** most részletesebben ismerteti az előzetes verziótól függő `azd ai` viselkedést, a bérlőspecifikus bejelentkezést, a bővítmény aktuális használatát és a modelltelepítési javaslatok frissítését
- **🧪 Workshop-utasítások** most életszerűbb verziópéldákat és egyértelműbb környezetbeállítási szöveget használnak a gyakorlati laborokhoz
- **📈 Éles környezeti és hibaelhárítási dokumentáció** most jobban igazodik az aktuális monitorozási, tartalékmodell- és költségszint-példákhoz

#### Frissített fájlok
- `docs/chapter-01-foundation/README.md`
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-01-foundation/installation.md`
- `docs/chapter-02-ai-development/README.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/ai-model-deployment.md`
- `docs/chapter-02-ai-development/ai-workshop-lab.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-03-configuration/README.md`
- `docs/chapter-03-configuration/configuration.md`
- `docs/chapter-04-infrastructure/README.md`
- `docs/chapter-04-infrastructure/deployment-guide.md`
- `docs/chapter-04-infrastructure/provisioning.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/README.md`
- `docs/chapter-06-pre-deployment/preflight-checks.md`
- `docs/chapter-07-troubleshooting/README.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `docs/chapter-07-troubleshooting/common-issues.md`
- `docs/chapter-08-production/README.md`
- `docs/chapter-08-production/production-ai-practices.md`
- `workshop/README.md`
- `workshop/docs/index.md`
- `workshop/docs/instructions/1-Select-AI-Template.md`
- `workshop/docs/instructions/2-Validate-AI-Template.md`
- `workshop/docs/instructions/3-Deconstruct-AI-Template.md`
- `workshop/docs/instructions/5-Customize-AI-Template.md`

---

### [v3.18.0] - 2026-03-16

#### AZD AI CLI-parancsok, tartalom-ellenőrzés és sablonbővítés
**Ez a verzió hozzáadja a `azd ai`, `azd extension`, valamint a `azd mcp` parancsok lefedettségét az összes MI-vel kapcsolatos fejezetben, kijavítja az agents.md fájl hibás hivatkozásait és elavult kódját, frissíti a puskát, valamint átdolgozza az Example Templates szakaszt ellenőrzött leírásokkal és új Azure AI AZD-sablonokkal.**

#### Hozzáadva
- **🤖 AZD AI CLI-lefedettség** 7 fájlban (korábban csak a 8. fejezetben szerepelt):
  - `docs/chapter-01-foundation/azd-basics.md` — Új „Bővítmények és MI-parancsok” szakasz, amely bemutatja a következőket: `azd extension`, `azd ai agent init`, valamint `azd mcp`
  - `docs/chapter-02-ai-development/agents.md` — 4. lehetőség: `azd ai agent init` összehasonlító táblázattal (sablonalapú vagy jegyzékfájl-alapú megközelítés)
  - `docs/chapter-02-ai-development/microsoft-foundry-integration.md` — „AZD-bővítmények a Foundryhoz” és „Ügynökközpontú telepítés” alszakaszok
  - `docs/chapter-05-multi-agent/README.md` — A rövid útmutató most a sablonalapú és a jegyzékfájl-alapú telepítési útvonalat is bemutatja
  - `docs/chapter-06-pre-deployment/coordination-patterns.md` — A telepítési szakasz most ezt a lehetőséget is tartalmazza: `azd ai agent init` lehetőség
  - `docs/chapter-07-troubleshooting/ai-troubleshooting.md` — „AZD AI-bővítmény parancsai diagnosztikához” alszakasz
  - `resources/cheat-sheet.md` — Új „MI- és bővítményparancsok” szakasz, amely a következőket tartalmazza: `azd extension`, `azd ai agent init`, `azd mcp`, valamint `azd infra generate`
- **📦 Új AZD MI-példasablonok** ebben: `microsoft-foundry-integration.md`:
  - **azure-search-openai-demo-csharp** — .NET-alapú RAG-csevegés Blazor WebAssemblyvel, Semantic Kernellel és hangalapú csevegés támogatásával
  - **azure-search-openai-demo-java** — Java-alapú RAG-csevegés Langchain4J használatával, ACA-val/AKS-telepítési lehetőségek
  - **contoso-creative-writer** — Többügynökös kreatív íróalkalmazás Azure AI Agent Service, Bing Grounding és Prompty használatával
  - **serverless-chat-langchainjs** — Kiszolgáló nélküli RAG Azure Functions + LangChain.js + Cosmos DB használatával, Ollama-alapú helyi fejlesztés támogatásával
  - **chat-with-your-data-solution-accelerator** — Vállalati RAG-gyorsító adminisztrációs portállal, Teams-integrációval és PostgreSQL-lel/Cosmos DB-lehetőségek
  - **azure-ai-travel-agents** — Többügynökös MCP-koordinációs referencialkalmazás .NET-, Python-, Java- és TypeScript-kiszolgálókkal
  - **azd-ai-starter** — Minimális Azure AI-infrastruktúra-indítósablon Bicep használatával
  - **🔗 Hivatkozás az Awesome AZD AI-galériára** — Hivatkozás a következőre: [awesome-azd MI-galéria](https://azure.github.io/awesome-azd/?tags=ai) (több mint 80 sablon)

#### Javítva
- **🔗 agents.md navigáció**: Az Előző és a Következő hivatkozások most a 2. fejezet README-fájljában lévő leckék sorrendjét követik/Microsoft Foundry-integráció → Ügynökök → MI-modelltelepítés (agents.md hibás hivatkozásai)
- **🔗 Az agents.md hibás hivatkozásai**: `production-ai-practices.md` javítva erre: `../chapter-08-production/production-ai-practices.md` (3 előfordulás)
- **📦 agents.md elavult kódja**: Lecserélve `opencensus` erre: `azure-monitor-opentelemetry` + OpenTelemetry SDK
- **🐛 agents.md érvénytelen API-ja**: Áthelyezve `max_tokens` innen: `create_agent()` ide: `create_run()` ezzel: `max_completion_tokens`
- **🔢 agents.md tokenek számlálása**: A durva `len//4` becslést lecseréltük erre: `tiktoken.encoding_for_model()`
- **azure-search-openai-demo**: A szolgáltatások javítva: „Cognitive Search + App Service” helyett „Azure AI Search + Azure Container Apps” (az alapértelmezett gazdagép 2024 októberében módosult)
- **contoso-chat**: A leírás frissítve az Azure AI Foundry és a Prompty említésével, összhangban a tár tényleges címével és technológiai készletével

#### Eltávolítva
- **ai-document-processing**: Eltávolítottuk a nem működő sablonhivatkozást (a tár nyilvánosan nem érhető el AZD-sablonként)

#### Fejlesztve
- **📝 agents.md gyakorlatok**: Az 1. gyakorlat most tartalmazza a várt kimenetet és egy lépést; a 2. gyakorlat tartalmazza a teljes regisztrációs kódot; a 3. gyakorlat a homályos útmutatást konkrét parancsokra cseréli `azd monitor` lépés; a 2. gyakorlat tartalmazza a teljes `FunctionTool` regisztrációs kódot; a 3. gyakorlat a homályos útmutatást konkrét `prepdocs.py` parancsokra cseréli
- **📚 agents.md források**: A dokumentációs hivatkozások frissítve az Azure AI Agent Service aktuális dokumentációjára és rövid útmutatójára
- **📋 agents.md Következő lépések táblázat**: Az MI-workshop labor hivatkozásának hozzáadása a fejezet teljes lefedettségéért

#### Frissített fájlok
- `docs/chapter-01-foundation/azd-basics.md`
- `docs/chapter-02-ai-development/agents.md`
- `docs/chapter-02-ai-development/microsoft-foundry-integration.md`
- `docs/chapter-05-multi-agent/README.md`
- `docs/chapter-06-pre-deployment/coordination-patterns.md`
- `docs/chapter-07-troubleshooting/ai-troubleshooting.md`
- `resources/cheat-sheet.md`

---

### [v3.17.0] - 2026-02-05

#### A kurzus navigációjának fejlesztése
**Ez a verzió továbbfejleszti a README.md fejezetnavigációját egy bővített táblázatformátummal.**

#### Módosítva
- **Kurzustérkép táblázata**: Kibővítve közvetlen leckehivatkozásokkal, időtartam-becslésekkel és összetettségi besorolásokkal
- **Mappák tisztítása**: Eltávolítottuk a felesleges régi mappákat (telepítés/, első lépések/, telepítés előtti teendők/, hibaelhárítás/)
- **Hivatkozások ellenőrzése**: A kurzustérkép táblázatában szereplő több mint 21 belső hivatkozás ellenőrizve

### [v3.16.0] - 2026-02-05

#### Terméknevek frissítése
**Ez a verzió a termékhivatkozásokat a Microsoft jelenlegi márkaneveihez igazítja.**

#### Módosítva
- **Microsoft Foundry → Microsoft Foundry**: Minden hivatkozás frissítve a nem fordításra szánt fájlokban
- **Azure AI Agent Service → Foundry Agents**: A szolgáltatás neve frissítve a jelenlegi márkázásnak megfelelően

#### Frissített fájlok
- `README.md` - A kurzus fő kezdőlapja
- `changelog.md` - Verzióelőzmények
- `course-outline.md` - A kurzus felépítése
- `docs/chapter-02-ai-development/agents.md` - MI-ügynökök útmutatója
- `examples/README.md` - Példák dokumentációja
- `workshop/README.md` - A workshop kezdőlapja
- `workshop/docs/index.md` - A workshop indexe
- `workshop/docs/instructions/*.md` - Az összes workshop-utasításfájl

---

### [v3.15.0] - 2026-02-05

#### A tár jelentős átszervezése: fejezetszámot tartalmazó mappanevek
**Ez a verzió külön fejezetmappákba rendezi át a dokumentációt az egyértelműbb navigáció érdekében.**

#### Mappák átnevezése
A régi mappákat fejezetszámmal ellátott mappák váltották fel:
- `docs/getting-started/` → `docs/chapter-01-foundation/` + `docs/chapter-03-configuration/`
- `docs/microsoft-foundry/` → `docs/chapter-02-ai-development/` + `docs/chapter-08-production/`
- `docs/deployment/` → `docs/chapter-04-infrastructure/`
- `docs/pre-deployment/` → `docs/chapter-06-pre-deployment/`
- `docs/troubleshooting/` → `docs/chapter-07-troubleshooting/`
- Új hozzáadva: `docs/chapter-05-multi-agent/`

#### Fájlok áthelyezése
| Fájl | Innen | Ide |
|------|------|---|
| azd-basics.md | getting-started/ | chapter-01-foundation/ |
| installation.md | getting-started/ | chapter-01-foundation/ |
| first-project.md | getting-started/ | chapter-01-foundation/ |
| configuration.md | getting-started/ | chapter-03-configuration/ |
| authsecurity.md | getting-started/ | chapter-03-configuration/ |
| microsoft-foundry-integration.md | microsoft-foundry/ | chapter-02-ai-development/ |
| agents.md | microsoft-foundry/ | chapter-02-ai-development/ |
| ai-model-deployment.md | microsoft-foundry/ | chapter-02-ai-development/ |
| ai-workshop-lab.md | microsoft-foundry/ | chapter-02-ai-development/ |
| production-ai-practices.md | microsoft-foundry/ | chapter-08-production/ |
| deployment-guide.md | deployment/ | chapter-04-infrastructure/ |
| provisioning.md | deployment/ | chapter-04-infrastructure/ |
| Az összes telepítés előtti fájl | pre-deployment/ | chapter-06-pre-deployment/ |
| Az összes hibaelhárítási fájl | troubleshooting/ | chapter-07-troubleshooting/ |

#### Hozzáadva
- **📚 Fejezet-README-fájlok**: README.md fájl létrehozva minden fejezetmappában, a következőkkel:
  - Tanulási célok és időtartam
  - Leírásokkal ellátott lecketáblázat
  - Rövid útmutató parancsai
  - Navigáció a többi fejezethez

#### Módosítva
- **🔗 Minden belső hivatkozás frissítve**: Több mint 78 útvonal frissítve az összes dokumentációs fájlban
- **🗺️ Fő README.md**: A kurzustérkép frissítve az új fejezetstruktúrával
- **📝 példák/README.md**: A fejezetmappákra mutató kereszthivatkozások frissítve

#### Eltávolítva
- Régi mappastruktúra (getting-started/, microsoft-foundry/, deployment/, pre-deployment/, troubleshooting/, ai-foundry/)

---

### [v3.14.0] - 2026-02-05

#### A tár átszervezése: fejezetnavigáció
**Ez a verzió fejezetnavigációs README-fájlokat adott hozzá (a v3.15.0 verzióval felváltva).**

---

### [v3.13.0] - 2026-02-05

#### Új útmutató az MI-ügynökökhöz
**Ez a verzió átfogó útmutatót ad az Azure Developer CLI használatával történő MI-ügynök-telepítéshez.**

#### Hozzáadva
- **🤖 docs/microsoft-foundry/agents.md**: Átfogó útmutató a következőkről:
  - Mik az MI-ügynökök, és miben különböznek a csevegőrobotoktól
  - Három ügynöksablon a gyors kezdéshez (Foundry Agents, Prompty, RAG)
  - Ügynökarchitektúra-minták (egyetlen ügynök, RAG, több ügynök)
  - Eszközök konfigurálása és testreszabása
  - Monitorozás és metrikakövetés
  - Költségmegfontolások és optimalizálás
  - Gyakori hibaelhárítási esetek
  - Három gyakorlati feladat sikerkritériumokkal

#### Tartalmi felépítés
- **Bevezetés**: Ügynökkoncepciók kezdőknek
- **Rövid útmutató**: Ügynökök telepítése ezzel: `azd init --template get-started-with-ai-agents`
- **Architektúraminták**: Ügynökminták vizuális diagramjai
- **Konfiguráció**: Eszközök beállítása és környezeti változók
- **Monitorozás**: Application Insights-integráció
- **Gyakorlatok**: Fokozatosan felépülő gyakorlati tanulás (Egyenként 20–45 perc)

---

### [v3.12.0] - 2026-02-05

#### A DevContainer-környezet frissítése
**Ez a verzió modern eszközökkel és jobb alapértelmezett beállításokkal frissíti a fejlesztői tároló konfigurációját az AZD-tanulási élmény javítása érdekében.**

#### Módosítva
- **🐳 Alaplemezkép**: Frissítve erről: `python:3.12-bullseye` erre: `python:3.12-bookworm` (a legújabb stabil Debian-verzió)
- **📛 Tároló neve**: Az egyértelműség érdekében átnevezve „Python 3”-ról „AZD kezdőknek” névre

#### Hozzáadva
- **🔧 Új Dev Container-funkciók**:
  - `azure-cli` Bicep-támogatással
  - `node:20` (LTS-verzió AZD-sablonokhoz)
  - `github-cli` sablonkezeléshez
  - `docker-in-docker` konténeralkalmazások telepítéséhez

- **🔌 Porttovábbítás**: Előre konfigurált portok a gyakori fejlesztési feladatokhoz:
  - 8000 (MkDocs-előnézet)
  - 3000 (Webalkalmazások)
  - 5000 (Python Flask)
  - 8080 (API-k)

- **🧩 Új VS Code-bővítmények**:
  - `ms-python.vscode-pylance` - Továbbfejlesztett Python IntelliSense
  - `ms-azuretools.vscode-azurefunctions` - Azure Functions-támogatás
  - `ms-azuretools.vscode-docker` - Docker-támogatás
  - `ms-azuretools.vscode-bicep` - Bicep nyelvi támogatás
  - `ms-azure-devtools.azure-resource-groups` - Azure-erőforrások kezelése
  - `yzhang.markdown-all-in-one` - Markdown-szerkesztés
  - `DavidAnson.vscode-markdownlint` - Markdown-lintelés
  - `bierner.markdown-mermaid` - Mermaid-diagramok támogatása
  - `redhat.vscode-yaml` - YAML-támogatás (az azure.yaml fájlhoz)
  - `eamodio.gitlens` - Git-vizualizáció
  - `mhutchie.git-graph` - Git-előzmények

- **⚙VS Code-beállítások**: Alapértelmezett beállításokat adtunk meg a Python-interpreterhez, mentéskori formázáshoz és a felesleges szóközök eltávolításához

- **📦 A requirements-dev.txt frissítése**:
  - Hozzáadtuk az MkDocs minify beépülő modult
  - Hozzáadtuk a pre-commit eszközt a kódminőség biztosításához
  - Azure SDK-csomagok hozzáadása (azure-identity, azure-mgmt-resource)

#### Javítva
- **Létrehozás utáni parancs**: Mostantól ellenőrzi az AZD és az Azure CLI telepítését a konténer indításakor

---

### [v3.11.0] - 2026-02-05

#### Kezdőbarát README-átalakítás
**Ez a verzió jelentősen hozzáférhetőbbé teszi a README.md fájlt a kezdők számára, és alapvető erőforrásokat ad az AI-fejlesztőknek.**

#### Hozzáadva
- **🆚 Az Azure CLI és az AZD összehasonlítása**: Világos magyarázatot ad arra, mikor melyik eszközt érdemes használni, gyakorlati példákkal
- **🌟 Hasznos AZD-hivatkozások**: Közvetlen hivatkozások a közösségi sablongalériához és a közreműködési erőforrásokhoz:
  - [Hasznos AZD-sablonok galériája](https://azure.github.io/awesome-azd/) - Több mint 200, azonnal üzembe helyezhető sablon
  - [Sablon beküldése](https://github.com/Azure/awesome-azd/issues) - Közösségi közreműködés
- **🎯 Gyors útmutató az első lépésekhez**: Egyszerűsített, háromlépéses bevezető szakasz (Telepítés → Bejelentkezés → Üzembe helyezés)
- **📊 Tapasztalat szerinti navigációs táblázat**: Egyértelmű útmutatás arról, hol érdemes kezdeni a fejlesztői tapasztalat alapján

#### Módosítva
- **A README felépítése**: Az információk fokozatos bemutatásához átrendeztük: előre kerültek a legfontosabbak
- **Bevezető szakasz**: Átírtuk, hogy elmagyarázza „ `azd up`” fogalmát a teljesen kezdőknek
- **Az ismétlődő tartalom eltávolítása**: Eltávolítottuk a hibaelhárítási szakasz ismétlődő példányát
- **Hibaelhárítási parancsok**: Javítva `azd logs` hivatkozás érvényesre cserélve `azd monitor --logs`

#### Javítva
- **🔐 Hitelesítési parancsok**: Hozzáadtuk a következőt: `azd auth login` és a következőt: `azd auth logout` a cheat-sheet.md fájlhoz
- **Érvénytelen parancsokra mutató hivatkozások**: Eltávolítottuk a README hibaelhárítási szakaszában még megmaradt következő elemeket: `azd logs` a README hibaelhárítási szakaszából

#### Megjegyzések
- **Hatókör**: A módosítások a fő README.md fájlra és a következő erőforrásra vonatkoznak:/cheat-sheet.md
- **Célközönség**: A fejlesztések kifejezetten az AZD-ben még új fejlesztők igényeire készültek

---

### [v3.10.0] - 2026-02-05

#### Az Azure Developer CLI-parancsok pontosságának frissítése
**Ez a verzió kijavítja a dokumentációban szereplő, nem létező AZD-parancsokat, így minden kódpélda érvényes Azure Developer CLI-szintaxist használ.**

#### Javítva
- **🔧 A nem létező AZD-parancsok eltávolítva**: Az érvénytelen parancsok átfogó ellenőrzése és javítása:
  - `azd logs` (nem létezik) → erre cserélve: `azd monitor --logs` vagy Azure CLI-alternatívák
  - `azd service` alparancs nem létezik (nem léteznek) → erre cserélve: `azd show` és Azure CLI
  - `azd infra import/export/validate` (nem léteznek) → eltávolítva vagy érvényes alternatívára cserélve
  - `azd deploy --rollback/--incremental/--parallel/--detect-changes` jelzők (nem léteznek) → eltávolítva
  - `azd provision --what-if/--rollback` jelzők (nem léteznek) → frissítve a következő használatára: `--preview`
  - `azd config validate` (nem létezik) → erre cserélve: `azd config list`
  - `azd info`, `azd history`, `azd metrics` (nem léteznek) → eltávolítva

- **📚 A parancsjavításokkal frissített fájlok**:
  - `resources/cheat-sheet.md`: A parancsreferencia jelentős átdolgozása
  - `docs/deployment/deployment-guide.md`: A visszaállítási és üzembe helyezési stratégiák javítása
  - `docs/troubleshooting/debugging.md`: A naplóelemzési szakaszok javítása
  - `docs/troubleshooting/common-issues.md`: A hibaelhárítási parancsok frissítése
  - `docs/troubleshooting/ai-troubleshooting.md`: Az AZD-hibakeresési szakasz javítása
  - `docs/getting-started/azd-basics.md`: A megfigyelési parancsok javítása
  - `docs/getting-started/first-project.md`: A megfigyelési és hibakeresési példák frissítése
  - `docs/getting-started/installation.md`: A súgó- és verziópéldák javítása
  - `docs/pre-deployment/application-insights.md`: A naplók megtekintésére szolgáló parancsok javítása
  - `docs/pre-deployment/coordination-patterns.md`: Az ügynökök hibakeresési parancsainak javítása

- **📝 A verzióhivatkozás frissítve**: 
  - `docs/getting-started/installation.md`: A rögzített `1.5.0` verzió általánosra cserélve: `1.x.x` a kiadásokra mutató hivatkozással

#### Módosítva
- **Visszaállítási stratégiák**: A dokumentáció frissítve Git-alapú visszaállítás használatára (Az AZD nem rendelkezik beépített visszaállítási funkcióval)
- **Naplók megtekintése**: A következőkre mutató hivatkozásokat lecseréltük: `azd logs` a következőre: `azd monitor --logs`, `azd monitor --live`, valamint Azure CLI-parancsokra
- **Teljesítményről szóló szakasz**: Eltávolítottuk a nem létező párhuzamos/és növekményes üzembe helyezési jelzőket, és érvényes alternatívákat adtunk meg

#### Technikai részletek
- **Érvényes AZD-parancsok**: `init`, `up`, `auth`, `deploy`, `down`, `provision`, `publish`, `completion`, `config`, `env`, `show`, `version`, `monitor`
- **Érvényes azd monitor jelzők**: `--live`, `--logs`, `--overview`
- **Eltávolított funkciók**: `azd logs`, `azd service`, `azd infra import/export/validate`, `azd history`, `azd metrics`, `azd info`, `azd config validate`

#### Megjegyzések
- **Ellenőrzés**: A parancsokat az Azure Developer CLI v1.23.x verziójával ellenőriztük

---

### [v3.9.0] - 2026-02-05

#### A workshop befejezése és a dokumentáció minőségének javítása
**Ez a verzió befejezi az interaktív workshopmodulokat, kijavítja az összes hibás dokumentációs hivatkozást, és javítja a Microsoft AZD-t használó AI-fejlesztőknek szóló tartalom általános minőségét.**

#### Hozzáadva
- **📝 CONTRIBUTING.md**: Új, közreműködési irányelveket tartalmazó dokumentum, amely a következőket tartalmazza:
  - Egyértelmű útmutató a problémák bejelentéséhez és a módosítások javaslatához
  - Dokumentációs szabványok az új tartalmakhoz
  - Útmutató a kódpéldákhoz és a commitüzenetekre vonatkozó konvenciók
  - Tájékoztatás a közösségi részvételről

#### Befejezve
- **🎯 7. workshopmodul (Összegzés)**: Teljesen elkészült összegző modul, amely a következőket tartalmazza:
  - A workshop eredményeinek átfogó összefoglalása
  - A fő elsajátított fogalmakat bemutató szakasz az AZD-ről, a sablonokról és a Microsoft Foundryról
  - Javaslatok a tanulási út folytatásához
  - Workshop-kihívások nehézségi besorolással
  - Közösségi visszajelzési és támogatási hivatkozások

- **📚 3. workshopmodul (Felépítés feltárása)**: Frissített tanulási célok, amelyek a következőket tartalmazzák:
  - Útmutató a GitHub Copilot MCP-kiszolgálókkal való aktiválásához
  - Az AZD-sablonok mappaszerkezetének megismerése
  - Infrastruktúra kódként (Bicep) szervezési minták
  - Gyakorlati labor útmutatója

- **🔧 6. workshopmodul (Erőforrások lebontása)**: Befejezve, többek között a következőkkel:
  - Az erőforrások eltávolítására és a költségek kezelésére vonatkozó célkitűzések
  - `azd down` használata az infrastruktúra biztonságos megszüntetéséhez
  - Útmutató a logikailag törölt Cognitive Services-erőforrások helyreállításához
  - Kiegészítő felfedező feladatok a GitHub Copilothoz és az Azure Portalhoz

#### Javítva
- **🔗 Hibás hivatkozások javítása**: Több mint 15 hibás belső dokumentációs hivatkozást javítottunk:
  - `docs/ai-foundry/ai-model-deployment.md`: Javítottuk a microsoft-foundry-integration.md fájlra mutató útvonalakat
  - `docs/troubleshooting/ai-troubleshooting.md`: Javítottuk az ai-model-deployment.md és a production-ai-practices.md fájlokra mutató útvonalakat
  - `docs/getting-started/first-project.md`: A nem létező cicd-integration.md fájlt a deployment-guide.md fájlra cseréltük
  - `examples/retail-scenario.md`: Javítottuk a GYIK-re és a hibaelhárítási útmutatóra mutató útvonalakat
  - `examples/container-app/microservices/README.md`: Javítottuk a kurzus főoldalára és az üzembe helyezési útmutatóra mutató útvonalakat
  - `resources/faq.md` és `resources/glossary.md`: Frissítettük az AI-fejezetre mutató hivatkozásokat
  - `course-outline.md`: Javítottuk az oktatói útmutatóra és az AI-workshop laborára mutató hivatkozásokat

- **📅 Workshopállapot-jelvény**: A „Folyamatban” állapotot aktív workshopállapotra frissítettük, 2026. februári dátummal

- **🔗 Workshopnavigáció**: Javítottuk a workshop README.md fájljában található hibás navigációs hivatkozásokat, amelyek a nem létező lab-1-azd-basics mappára mutattak

#### Módosítva
- **Workshop bemutatója**: Eltávolítottuk a „folyamatban” figyelmeztetést; a workshop most már kész és használatra alkalmas
- **A navigáció következetessége**: Biztosítottuk, hogy minden workshopmodul megfelelő modulközi navigációval rendelkezzen
- **A tanulási út hivatkozásai**: A fejezetek közötti hivatkozásokat a helyes microsoft-foundry útvonalak használatára frissítettük

#### Ellenőrizve
- ✅ Minden angol nyelvű Markdown-fájl belső hivatkozásai érvényesek
- ✅ A 0–7. workshopmodul elkészült, tanulási célkitűzésekkel együtt
- ✅ A fejezetek és modulok közötti navigáció megfelelően működik
- ✅ A tartalom megfelel a Microsoft AZD-t használó AI-fejlesztők igényeinek
- ✅ Végig megőriztük a kezdőbarát nyelvezetet és felépítést
- ✅ A CONTRIBUTING.md egyértelmű útmutatást ad a közösség közreműködőinek

#### Technikai megvalósítás
- **Hivatkozások ellenőrzése**: Egy automatizált PowerShell-szkript ellenőrizte az összes belső .md hivatkozást
- **Tartalom-ellenőrzés**: A workshop teljességének és kezdőbarát jellegének kézi ellenőrzése
- **Navigációs rendszer**: Következetes fejezet- és modulnavigációs minták alkalmazása

#### Megjegyzések
- **Hatókör**: A módosítások csak az angol nyelvű dokumentációra vonatkoznak
- **Fordítások**: Ebben a verzióban a fordítási mappák nem frissültek (az automatikus fordítás később szinkronizálja őket)
- **A workshop időtartama**: A teljes workshop most 3–4 órányi gyakorlati tanulást biztosít

---

### [v3.8.0] - 2025-11-19

#### Haladó dokumentáció: megfigyelés, biztonság és többügynökös minták
**Ez a verzió átfogó, kiváló minőségű leckéket ad az Application Insights integrációjáról, a hitelesítési mintákról és az éles üzembe helyezések többügynökös koordinációjáról.**

#### Hozzáadva
- **📊 Application Insights-integrációs lecke**: az alábbiakban: `docs/pre-deployment/application-insights.md`:
  - AZD-központú üzembe helyezés automatikus kiépítéssel
  - Teljes Bicep-sablonok az Application Insights és a Log Analytics számára
  - Működő Python-alkalmazások egyéni telemetriával (Több mint 1200 sor)
  - AI- és/LLM-megfigyelési minták (Microsoft Foundry-modellek tokenjeinek/költségkövetése)
  - 6 Mermaid-diagram (architektúra, elosztott nyomkövetés, telemetriai adatfolyam)
  - 3 gyakorlati feladat (riasztások, irányítópultok, AI-megfigyelés)
  - Kusto-lekérdezési példák és költségoptimalizálási stratégiák
  - Élő metrikastreamelés és valós idejű hibakeresés
  - 40–50 perces tanulási idő, éles környezetben alkalmazható mintákkal

- **🔐 Hitelesítési és biztonsági mintákról szóló lecke**: az alábbiakban: `docs/getting-started/authsecurity.md`:
  - 3 hitelesítési minta (kapcsolati karakterláncok, Key Vault, felügyelt identitás)
  - Teljes Bicep-infrastruktúrasablonok biztonságos üzembe helyezésekhez
  - Node.js-alkalmazáskód Azure SDK-integrációval
  - 3 teljes gyakorlat (felügyelt identitás, felhasználó által hozzárendelt identitás és Key Vault-forgatás beállítása)
  - Biztonsági ajánlott eljárások és RBAC-konfigurációk
  - Hibaelhárítási útmutató és költségelemzés
  - Éles használatra kész, jelszó nélküli hitelesítési minták

- **🤖 Többügynökös koordinációs mintákról szóló lecke**: az alábbiakban: `docs/pre-deployment/coordination-patterns.md`:
  - 5 koordinációs minta (szekvenciális, párhuzamos, hierarchikus, eseményvezérelt, konszenzusalapú)
  - Teljes koordinátorszolgáltatás-megvalósítás (Python- és/Flask-kód, több mint 1500 sor)
  - 3 specializált ügynök megvalósítása (Kutató, Író, Szerkesztő)
  - Service Bus-integráció az üzenetek sorba állításához
  - Cosmos DB-állapotkezelés elosztott rendszerekhez
  - 6 Mermaid-diagram az ügynökök közötti interakciókról
  - 3 haladó gyakorlat (időtúllépés kezelése, újrapróbálkozási logika, megszakítóáramkör-minta)
  - Költségbontás ($240-565/hónap) optimalizálási stratégiákkal
  - Application Insights-integráció a megfigyeléshez

#### Továbbfejlesztve
- **Üzembe helyezés előtti fejezet**: Most már átfogó megfigyelési és koordinációs mintákat is tartalmaz
- **Bevezető fejezet**: Professzionális hitelesítési mintákkal bővítve
- **Éles környezetre való felkészültség**: Teljes körű lefedettség a biztonságtól a megfigyelhetőségig
- **Kurzusvázlat**: Frissítve az új, 3. és 6. fejezetben szereplő leckékre mutató hivatkozásokkal

#### Módosítva
- **Tanulási folyamat**: A biztonság és a megfigyelés jobb integrációja a teljes kurzusban
- **Dokumentáció minősége**: Az új leckék egységesen kiváló minőségűek (95-97%) az új leckékben
- **Éles környezetre kész minták**: Teljes körű lefedettség a vállalati üzembe helyezésekhez

#### Továbbfejlesztve
- **Fejlesztői élmény**: Egyértelmű út a fejlesztéstől az éles környezet megfigyeléséig
- **Biztonsági szabványok**: Professzionális minták a hitelesítéshez és a titkok kezeléséhez
- **Megfigyelhetőség**: Teljes Application Insights-integráció AZD-vel
- **AI-munkaterhelések**: Specializált megfigyelés Microsoft Foundry-modellekhez és többügynökös rendszerekhez

#### Ellenőrizve
- ✅ Minden lecke teljes, működő kódot tartalmaz (nem csupán kódrészleteket)
- ✅ Mermaid-diagramok a vizuális tanuláshoz (összesen 19 diagram a 3 leckében)
- ✅ Gyakorlati feladatok ellenőrzési lépésekkel (összesen 9 feladat)
- ✅ Éles környezetben használható Bicep-sablonok, amelyek a következővel telepíthetők: `azd up`
- ✅ Költségelemzések és optimalizálási stratégiák
- ✅ Hibaelhárítási útmutatók és ajánlott eljárások
- ✅ Tudásellenőrző pontok ellenőrző parancsokkal

#### Dokumentációértékelési eredmények
- **docs/pre-deployment/application-insights.md**: - Átfogó megfigyelési útmutató
- **docs/getting-started/authsecurity.md**: - Professzionális biztonsági minták
- **docs/pre-deployment/coordination-patterns.md**: - Haladó többügynökös architektúrák
- **Összességében új tartalom**: - Következetesen magas minőségi színvonal

#### Technikai megvalósítás
- **Application Insights**: Log Analytics &#43; egyéni telemetria &#43; elosztott nyomkövetés
- **Hitelesítés**: Felügyelt identitás &#43; Key Vault &#43; RBAC&#45;minták
- **Többügynökös rendszer**: Service Bus &#43; Cosmos DB &#43; Container Apps &#43; vezénylés
- **Felügyelet**: Élő metrikák &#43; Kusto&#45;lekérdezések &#43; riasztások &#43; irányítópultok
- **Költségkezelés**: Mintavételezési stratégiák, megőrzési szabályzatok, költségkeret&#45;vezérlők

### [v3.7.0] - 2025-11-19

#### A dokumentáció minőségének javítása és új Microsoft Foundry Models&#45;példa
**Ez a verzió javítja a tárház dokumentációjának minőségét, és egy teljes, gpt&#45;4&#46;1&#45;es csevegőfelülettel rendelkező Microsoft Foundry Models&#45;telepítési példával bővíti azt.**

#### Hozzáadva
- **🤖 Microsoft Foundry Models&#45;csevegőpélda**: Teljes gpt&#45;4&#46;1&#45;telepítés működő megvalósítással a következőben&#58; `examples/azure-openai-chat/`:
  - Teljes Microsoft Foundry Models&#45;infrastruktúra (gpt&#45;4&#46;1&#45;modell telepítése)
  - Python&#45;alapú parancssori csevegőfelület beszélgetési előzményekkel
  - Key Vault&#45;integráció az API&#45;kulcs biztonságos tárolásához
  - Tokenhasználat követése és költségbecslés
  - Sebességkorlátozás és hibakezelés
  - Átfogó README 35–45 perces telepítési útmutatóval
  - 11 éles használatra kész fájl (Bicep&#45;sablonok, Python&#45;alkalmazás, konfiguráció)
- **📚 Dokumentációs gyakorlatok**: Gyakorlati feladatok hozzáadva a konfigurációs útmutatóhoz&#58;
  - 1&#46; gyakorlat&#58; Többkörnyezetes konfiguráció (15 perc)
  - 2&#46; gyakorlat&#58; Titokkezelési gyakorlat (10 perc)
  - Világos sikerkritériumok és ellenőrzési lépések
- **✅ A telepítés ellenőrzése**: Ellenőrzési rész hozzáadva a telepítési útmutatóhoz&#58;
  - Állapot&#45;ellenőrzési eljárások
  - Sikerkritériumok ellenőrzőlistája
  - Az összes telepítési parancs várt kimenete
  - Gyors hibaelhárítási referencia

#### Továbbfejlesztve
- **példák/README.md**: A minőség A fokozatra javítva (93%):
  - Az azure&#45;openai&#45;chat hozzáadva minden releváns szakaszhoz
  - A helyi példák száma 3&#45;ról 4&#45;re módosítva
  - Hozzáadva az AI&#45;alkalmazáspéldák táblázatához
  - Integrálva a középhaladó felhasználóknak szóló gyors üzembe helyezési útmutatóba
  - Hozzáadva a Microsoft Foundry&#45;sablonok szakaszhoz
  - Frissítve az összehasonlító mátrix és a technológiai áttekintés szakaszai
- **A dokumentáció minősége**: Javítva&#58; B&#43; (87%) → A- (92%) a docs mappában&#58;
  - Várt kimenetek hozzáadva a kritikus parancspéldákhoz
  - Ellenőrzési lépések hozzáadva a konfiguráció módosításaihoz
  - A gyakorlati feladatokkal továbbfejlesztett gyakorlati tanulás

#### Módosítva
- **Tanulási folyamat**: Az AI&#45;példák jobb integrálása a középhaladó tanulók számára
- **Dokumentációs struktúra**: Hasznosabb, egyértelmű eredményekkel záruló gyakorlatok
- **Ellenőrzési folyamat**: Kifejezett sikerkritériumok hozzáadva a legfontosabb munkafolyamatokhoz

#### Továbbfejlesztve
- **Fejlesztői élmény**: A Microsoft Foundry Models telepítése most 35–45 percet vesz igénybe (a bonyolult alternatívákra jellemző 60–90 perccel szemben)
- **Költségek átláthatósága**: Egyértelmű költségbecslések ($50-200/hónap) a Microsoft Foundry Models&#45;példához
- **Tanulási útvonal**: Az AI&#45;fejlesztők számára egyértelmű kiindulópontot kínál az azure&#45;openai&#45;chat
- **Dokumentációs szabványok**: Következetes várt kimenetek és ellenőrzési lépések

#### Ellenőrizve
- ✅ A Microsoft Foundry Models&#45;példa teljesen működőképes a következővel&#58; `azd up`
- ✅ Mind a 11 megvalósítási fájl szintaktikailag helyes
- ✅ A README utasításai megfelelnek a tényleges telepítési tapasztalatnak
- ✅ A dokumentációs hivatkozások frissítve több mint 8 helyen
- ✅ A példák indexe pontosan 4 helyi példát tartalmaz
- ✅ Nincsenek ismétlődő külső hivatkozások a táblázatokban
- ✅ Minden navigációs hivatkozás helyes

#### Technikai megvalósítás
- **Microsoft Foundry&#45;architektúra**: gpt&#45;4&#46;1 &#43; Key Vault &#43; Container Apps&#45;minta
- **Biztonság**: Felügyelt identitásra előkészítve, a titkok a Key Vaultban
- **Felügyelet**: Application Insights&#45;integráció
- **Költségkezelés**: Tokenkövetés és használatoptimalizálás
- **Telepítés**: Egyetlen `azd up` parancs a teljes beállításhoz

### [v3.6.0] - 2025-11-19

#### Jelentős frissítés&#58; Container App&#45;telepítési példák
**Ez a verzió átfogó, éles használatra kész példákat mutat be konténeralkalmazások telepítésére az Azure Developer CLI használatával (AZD), teljes dokumentációval és a tanulási útvonalba integrálva.**

#### Hozzáadva
- **🚀 Container App&#45;példák**: Új helyi példák a következő helyen&#58; `examples/container-app/`:
  - [Átfogó útmutató](examples/container-app/README.md)&#58; A konténeres telepítések, a gyors kezdés, az éles környezet és a haladó minták teljes áttekintése
  - [Egyszerű Flask API](../../examples/container-app/simple-flask-api)&#58; Kezdőbarát REST API nullára skálázással, állapotpróbákkal, felügyelettel és hibaelhárítással
  - [Mikroszolgáltatás&#45;architektúra](../../examples/container-app/microservices)&#58; Éles használatra kész, több szolgáltatásból álló telepítés (API&#45;átjáró, termék, rendelés, felhasználó, értesítés), aszinkron üzenetküldés, Service Bus, Cosmos DB, Azure SQL, elosztott nyomkövetés, kék&#45;zöld/kanáris telepítés
- **Ajánlott eljárások**: Biztonság, felügyelet, költségoptimalizálás és CI/CD&#45;útmutatás konténeres számítási feladatokhoz
- **Kódminták**: Teljes `azure.yaml`, Bicep&#45;sablonok és több programozási nyelven megvalósított szolgáltatások (Python, Node.js, C#, Go)
- **Tesztelés és hibaelhárítás**: Végpontok közötti tesztforgatókönyvek, felügyeleti parancsok, hibaelhárítási útmutató

#### Módosítva
- **README.md**: Frissítve, hogy kiemelje és hivatkozza az új Container App&#45;példákat a „Helyi példák – konténeralkalmazások” részben
- **példák/README.md**: Frissítve a Container App&#45;példák kiemelésével, az összehasonlító mátrix új elemeivel és a technológiai/architektúrára mutató hivatkozások frissítésével
- **Kurzusvázlat és tanulási útmutató**: Frissítve, hogy a megfelelő fejezetekben hivatkozzon az új Container App&#45;példákra és telepítési mintákra

#### Ellenőrizve
- ✅ Minden új példa telepíthető a következővel&#58; `azd up` és megfelel az ajánlott eljárásoknak
- ✅ A dokumentációk közötti hivatkozások és a navigáció frissítve
- ✅ A példák a kezdő szinttől a haladó forgatókönyvekig terjednek, beleértve az éles mikroszolgáltatásokat is

#### Megjegyzések
- **Hatókör**: Csak az angol nyelvű dokumentáció és példák
- **Következő lépések**: További haladó konténermintákkal és CI/CD&#45;automatizálással bővül a későbbi kiadásokban

### [v3.5.0] - 2025-11-19

#### Termékmárka&#45;frissítés&#58; Microsoft Foundry
**Ez a verzió az összes angol nyelvű dokumentációban átfogóan frissíti a termék nevét „Microsoft Foundry” névre, tükrözve a Microsoft hivatalos márkaváltását.**

#### Módosítva
- **🔄 Terméknév frissítése**: Teljes márkaváltás „Microsoft Foundry” névre
  - Az angol nyelvű dokumentáció összes hivatkozása frissítve a következőben&#58; `docs/` mappa
  - Mappa átnevezve&#58; `docs/ai-foundry/` → `docs/microsoft-foundry/`
  - Fájl átnevezve&#58; `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - Összesen 23 tartalmi hivatkozás frissítve 7 dokumentációs fájlban

- **📁 Mappastruktúra módosításai**:
  - `docs/ai-foundry/` átnevezve erre&#58; `docs/microsoft-foundry/`
  - Minden kereszthivatkozás frissítve az új mappastruktúrának megfelelően
  - A navigációs hivatkozások ellenőrizve az összes dokumentációban

- **📄 Fájlátnevezések**:
  - `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
  - Minden belső hivatkozás frissítve, hogy az új fájlnévre mutasson

#### Frissített fájlok
- **Fejezetek dokumentációja** (7 fájl):
  - `docs/microsoft-foundry/ai-model-deployment.md` &#45; 3 navigációs hivatkozás frissítve
  - `docs/microsoft-foundry/ai-workshop-lab.md` &#45; 4 terméknév&#45;hivatkozás frissítve
  - `docs/microsoft-foundry/microsoft-foundry-integration.md` &#45; Már korábban is a Microsoft Foundry nevet használta (a korábbi frissítések óta)
  - `docs/microsoft-foundry/production-ai-practices.md` &#45; 3 hivatkozás frissítve (áttekintés, közösségi visszajelzések, dokumentáció)
  - `docs/getting-started/azd-basics.md` &#45; 4 kereszthivatkozás frissítve
  - `docs/getting-started/first-project.md` &#45; 2 fejezetnavigációs hivatkozás frissítve
  - `docs/getting-started/installation.md` &#45; 2 hivatkozás a következő fejezetre frissítve
  - `docs/troubleshooting/ai-troubleshooting.md` &#45; 3 hivatkozás frissítve (navigáció, Discord&#45;közösség)
  - `docs/troubleshooting/common-issues.md` &#45; 1 navigációs hivatkozás frissítve
  - `docs/troubleshooting/debugging.md` &#45; 1 navigációs hivatkozás frissítve

- **Kurzusstruktúra fájljai** (2 fájl):
  - `README.md` &#45; 17 hivatkozás frissítve (kurzusáttekintés, fejezetcímek, sablonok szakasz, közösségi tapasztalatok)
  - `course-outline.md` &#45; 14 hivatkozás frissítve (áttekintés, tanulási célok, fejezetforrások)

#### Ellenőrizve
- ✅ Nincs több „ai&#45;foundry” mappaútvonal&#45;hivatkozás az angol nyelvű dokumentumokban
- ✅ Nincs több „Microsoft Foundry” terméknév&#45;hivatkozás az angol nyelvű dokumentumokban
- ✅ Minden navigációs hivatkozás működik az új mappastruktúrával
- ✅ A fájlok és mappák átnevezése sikeresen befejeződött
- ✅ A fejezetek közötti kereszthivatkozások ellenőrizve

#### Megjegyzések
- **Hatókör**: A módosítások csak az angol nyelvű dokumentációra vonatkoznak a következőben&#58; `docs/` mappa
- **Fordítások**: A fordítási mappák (`translations/`) ebben a verzióban nem frissültek
- **Workshop**: A workshop anyagai (`workshop/`) ebben a verzióban nem frissültek
- **Példák**: A példafájlokban még szerepelhetnek korábbi elnevezések (ezeket egy későbbi frissítésben kezeljük)
- **Külső hivatkozások**: A külső URL&#45;ek és a GitHub&#45;tárházra mutató hivatkozások változatlanok maradnak

#### Migrálási útmutató közreműködőknek
Ha vannak helyi ágai vagy a régi struktúrára hivatkozó dokumentációi&#58;
1. Frissítse a mappahivatkozásokat&#58; `docs/ai-foundry/` → `docs/microsoft-foundry/`
2. Frissítse a fájlhivatkozásokat&#58; `azure-ai-foundry-integration.md` → `microsoft-foundry-integration.md`
3. Cserélje le a termék nevét&#58; „Microsoft Foundry” → „Microsoft Foundry”
4. Ellenőrizze, hogy minden belső dokumentációs hivatkozás továbbra is működik&#45;e

---

### [v3.4.0] - 2025-10-24

#### Az infrastruktúra előnézetének és ellenőrzésének továbbfejlesztése
**Ez a verzió átfogó támogatást biztosít az Azure Developer CLI új előzetes funkciójához, és továbbfejleszti a workshop felhasználói élményét.**

#### Hozzáadva
- **🧪 azd provision &#45;&#45;preview funkció dokumentációja**: Az új infrastruktúra&#45;előnézeti képesség átfogó ismertetése
  - Parancsreferencia és használati példák a segédletben
  - Részletes integráció az erőforrások létrehozásáról szóló útmutatóban, használati esetekkel és előnyökkel
  - Telepítés előtti ellenőrzések integrálása a biztonságosabb telepítés&#45;ellenőrzés érdekében
  - Az első lépések útmutatójának frissítései a biztonságot előtérbe helyező telepítési gyakorlatokkal
- **🚧 Workshop&#45;állapotsáv**: Professzionális HTML&#45;sáv, amely jelzi a workshop fejlesztési állapotát
  - Színátmenetes kialakítás építési jelzésekkel az egyértelmű felhasználói tájékoztatáshoz
  - Utolsó frissítés időbélyege az átláthatóság érdekében
  - Minden eszköztípusra optimalizált, reszponzív mobilnézet

#### Továbbfejlesztve
- **Infrastruktúra biztonsága**: Az előnézeti funkció beépítve a telepítési dokumentáció egészébe
- **Telepítés előtti ellenőrzés**: Az automatizált szkriptek mostantól infrastruktúra&#45;előnézeti tesztelést is tartalmaznak
- **Fejlesztői munkafolyamat**: A parancssorozatok frissítve, hogy az előnézetet ajánlott gyakorlatként tartalmazzák
- **Workshopélmény**: A felhasználók egyértelmű tájékoztatást kapnak a tartalom fejlesztési állapotáról

#### Módosítva
- **Ajánlott telepítési gyakorlatok**: Az előnézetet előtérbe helyező munkafolyamat mostantól az ajánlott megközelítés
- **Dokumentációs folyamat**: Az infrastruktúra ellenőrzése előrébb került a tanulási folyamatban
- **Workshop&#45;bemutató**: Professzionális állapottájékoztatás egyértelmű fejlesztési ütemtervvel

#### Továbbfejlesztve
- **Biztonságot előtérbe helyező megközelítés**: Az infrastruktúra módosításai mostantól telepítés előtt ellenőrizhetők
- **Csapatmunka**: Az előnézet eredményei megoszthatók ellenőrzésre és jóváhagyásra
- **Költségtudatosság**: Az erőforrások létrehozása előtti költségek jobb megértése
- **Kockázatcsökkentés**: Kevesebb telepítési hiba az előzetes ellenőrzésnek köszönhetően

#### Technikai megvalósítás
- **Integráció több dokumentumba**: Az előnézeti funkció dokumentálva 4 kulcsfontosságú fájlban
- **Parancsminták**: Következetes szintaxis és példák a teljes dokumentációban
- **Ajánlott gyakorlatok integrálása**: Az előnézet bekerült az ellenőrzési munkafolyamatokba és szkriptekbe
- **Vizuális jelzések**: Egyértelmű „ÚJ” jelölések a funkció könnyű megtalálásához

#### Workshop&#45;infrastruktúra
- **Állapottájékoztatás**: Professzionális HTML&#45;sáv színátmenetes stílussal
- **Felhasználói élmény**: Az egyértelmű fejlesztési állapot megelőzi a félreértéseket
- **Professzionális megjelenés**: Megőrzi a tárház hitelességét, miközben egyértelmű elvárásokat fogalmaz meg
- **Az ütemterv átláthatósága**: 2025&#46; októberi utolsó frissítési időbélyeg az elszámoltathatóságért

### [v3.3.0] - 2025-09-24

#### Továbbfejlesztett workshopanyagok és interaktív tanulási élmény
**Ez a verzió átfogó workshopanyagokat mutat be böngészőalapú interaktív útmutatókkal és strukturált tanulási útvonalakkal.**

#### Hozzáadva
- **🎥 Interaktív workshop&#45;útmutató**: Böngészőalapú workshopélmény MkDocs&#45;előnézeti lehetőséggel
- **📝 Strukturált workshop&#45;utasítások**: 7 lépéses, irányított tanulási út a felfedezéstől a testreszabásig
  - 0&#45;Bevezetés&#58; A workshop áttekintése és beállítása
  - 1&#45;AI&#45;sablon&#45;kiválasztása&#58; Sablonok felfedezése és kiválasztása
  - 2&#45;AI&#45;sablon&#45;ellenőrzése&#58; Telepítési és ellenőrzési eljárások
  - 3&#45;AI&#45;sablon&#45;feltárása&#58; A sablonarchitektúra megértése
  - 4&#45;AI&#45;sablon&#45;konfigurálása&#58; Konfigurálás és testreszabás
  - 5&#45;AI&#45;sablon&#45;testreszabása&#58; Haladó módosítások és iterációk
  - 6&#45;Infrastruktúra&#45;lebontása&#58; Takarítás és erőforrás&#45;kezelés
  - 7&#45;Lezárás&#58; Összefoglaló és következő lépések
- **🛠Workshop&#45;eszközök**: MkDocs&#45;konfiguráció Material&#45;témával a továbbfejlesztett tanulási élményért
- **🎯 Gyakorlati tanulási útvonal**: 3 lépéses módszertan (Felfedezés → Telepítés → Testreszabás)
- **📱 GitHub Codespaces&#45;integráció**: Zökkenőmentes fejlesztőkörnyezet&#45;beállítás

#### Továbbfejlesztve
- **AI Workshop Lab**: Átfogó, 2–3 órás, strukturált tanulási élménnyel bővítve
- **Workshopdokumentáció**: Professzionális megjelenítés navigációval és vizuális segédanyagokkal
- **Tanulási folyamat**: Világos, lépésenkénti útmutatás a sablon kiválasztásától az éles telepítésig
- **Fejlesztői élmény**: Integrált eszközök a hatékonyabb fejlesztési munkafolyamatokért

#### Továbbfejlesztve
- **Hozzáférhetőség**: Böngészőalapú felület kereséssel, másolási lehetőséggel és témaváltóval
- **Önálló ütemű tanulás**: Rugalmas workshopstruktúra, amely alkalmazkodik az eltérő tanulási tempókhoz
- **Gyakorlati alkalmazás**: Valós AI&#45;sablonok telepítési forgatókönyvei
- **Közösségi integráció**: Discord&#45;integráció a workshop támogatásához és az együttműködéshez

#### Workshopfunkciók
- **Beépített keresés**: Kulcsszavak és leckék gyors megtalálása
- **Kódblokkok másolása**: Rámutatásra történő másolás minden kódpéldánál
- **Témaváltó**: Sötét/világos téma támogatása az eltérő igényekhez
- **Vizuális elemek**: Képernyőképek és diagramok a jobb megértésért
- **Súgóintegráció**: Közvetlen Discord&#45;hozzáférés a közösségi támogatáshoz

### [v3.2.0] - 2025-09-17

#### Jelentős navigációs átalakítás és fejezetalapú tanulási rendszer
**Ez a verzió átfogó, fejezetalapú tanulási struktúrát vezet be, továbbfejlesztett navigációval a teljes adattárban.**

#### Hozzáadva
- **📚 Fejezetalapú tanulási rendszer**: A teljes tanfolyam átszervezése 8, fokozatosan felépülő tanulási fejezetbe
  - 1&#46; fejezet&#58; Alapok és gyors kezdés (⭐ – 30–45 perc)
  - 2&#46; fejezet&#58; AI&#45;központú fejlesztés (⭐⭐ – 1–2 óra)
  - 3&#46; fejezet&#58; Konfiguráció és hitelesítés (⭐⭐ – 45–60 perc)
  - 4&#46; fejezet&#58; Infrastruktúra kódként és üzembe helyezés (⭐⭐⭐ – 1–1,5 óra)
  - 5&#46; fejezet&#58; Többügynökös AI&#45;megoldások (⭐⭐⭐⭐ – 2–3 óra)
  - 6&#46; fejezet&#58; Üzembe helyezés előtti ellenőrzés és tervezés (⭐⭐ – 1 óra)
  - 7&#46; fejezet&#58; Hibaelhárítás és hibakeresés (⭐⭐ – 1–1,5 óra)
  - 8&#46; fejezet&#58; Éles környezetre és vállalati használatra jellemző minták (⭐⭐⭐⭐ – 2–3 óra)
- **📚 Átfogó navigációs rendszer**: Egységes navigációs fejlécek és láblécek a teljes dokumentációban
- **🎯 Előrehaladás követése**: A tanfolyam elvégzését ellenőrző lista és tanulásellenőrző rendszer
- **🗺️ Útmutató a tanulási útvonalhoz**: Egyértelmű kiindulópontok a különböző tapasztalati szintekhez és célokhoz
- **🔗 Kereszthivatkozásos navigáció**: A kapcsolódó fejezetek és előfeltételek egyértelmű hivatkozásai

#### Továbbfejlesztve
- **A README felépítése**: Strukturált, fejezetalapú tanulási platformmá alakítva
- **Dokumentációs navigáció**: Minden oldal tartalmazza a fejezetkörnyezetet és az előrehaladást segítő útmutatást
- **Sablonok rendszerezése**: A példák és sablonok hozzárendelése a megfelelő tanulási fejezetekhez
- **Erőforrás&#45;integráció**: A puskák, GYIK&#45;ek és tanulási útmutatók összekapcsolása a releváns fejezetekkel
- **Workshop&#45;integráció**: A gyakorlati laborok hozzárendelése több fejezet tanulási céljaihoz

#### Módosítva
- **A tanulás ütemezése**: Lineáris dokumentáció helyett rugalmas, fejezetalapú tanulásra váltottunk
- **A konfiguráció elhelyezése**: A konfigurációs útmutató áthelyezése a 3&#46; fejezetbe a tanulási folyamat javítása érdekében
- **AI&#45;tartalom integrációja**: Az AI&#45;specifikus tartalmak jobb beépítése a teljes tanulási folyamatba
- **Éles környezetre vonatkozó tartalom**: A haladó minták összevonása a 8&#46; fejezetbe a vállalati tanulók számára

#### Továbbfejlesztve
- **Felhasználói élmény**: Átlátható navigációs útvonalak és fejezet&#45;előrehaladást jelző mutatók
- **Akadálymentesség**: Egységes navigációs minták a tanfolyamon való könnyebb eligazodásért
- **Professzionális megjelenés**: Egyetemi jellegű tanfolyamstruktúra, amely alkalmas akadémiai és vállalati képzésre
- **Tanulási hatékonyság**: A releváns tartalmak megtalálásához szükséges idő csökkentése a jobb rendszerezéssel

#### Műszaki megvalósítás
- **Navigációs fejlécek**: Szabványosított fejezetnavigáció több mint 40 dokumentációs fájlban
- **Láblécnavigáció**: Egységes útmutatás az előrehaladáshoz és a fejezetek befejezését jelző mutatók
- **Kereszthivatkozások**: Átfogó belső hivatkozási rendszer a kapcsolódó fogalmak összekapcsolására
- **Fejezetek megfeleltetése**: A sablonok és példák egyértelmű hozzárendelése a tanulási célokhoz

#### A tanulási útmutató továbbfejlesztése
- **📚 Átfogó tanulási célok**: A tanulási útmutató átszervezése a 8 fejezetes rendszerhez igazítva
- **🎯 Fejezetalapú felmérés**: Minden fejezet konkrét tanulási célokat és gyakorlati feladatokat tartalmaz
- **📋 Előrehaladás követése**: Heti tanulási ütemterv mérhető eredményekkel és teljesítési ellenőrző listákkal
- **❓ Felmérő kérdések**: Az egyes fejezetek ismereteit ellenőrző kérdések szakmai eredményekkel
- **🛠️ Gyakorlati feladatok**: Gyakorlati tevékenységek valós üzembehelyezési helyzetekkel és hibaelhárítással
- **📊 Készségfejlesztés**: Egyértelmű előrelépés az alapfogalmaktól a vállalati mintákig, a szakmai fejlődésre összpontosítva
- **🎓 Tanúsítási keretrendszer**: Szakmai fejlődési eredmények és közösségi elismerési rendszer
- **⏱️ Ütemezés kezelése**: Strukturált, 10 hetes tanulási terv mérföldkövek ellenőrzésével

### [v3.1.0] - 2025-09-17

#### Továbbfejlesztett többügynökös AI&#45;megoldások
**Ez a verzió jobb ügynökelnevezésekkel és továbbfejlesztett dokumentációval javítja a többügynökös kiskereskedelmi megoldást.**

#### Módosítva
- **Többügynökös terminológia**: A kiskereskedelmi többügynökös megoldásban mindenütt a „Cora agent” elnevezés helyett az érthetőbb „Customer agent” szerepel
- **Ügynökarchitektúra**: Az összes dokumentáció, ARM&#45;sablon és kódpélda frissítve az egységes „Customer agent” elnevezés használatára
- **Konfigurációs példák**: Korszerűsített ügynökkonfigurációs minták frissített elnevezési szabályokkal
- **A dokumentáció egységessége**: Minden hivatkozás professzionális, leíró ügynökneveket használ

#### Továbbfejlesztve
- **ARM&#45;sabloncsomag**: A retail&#45;multiagent&#45;arm&#45;template frissítve Customer agent hivatkozásokkal
- **Architektúradiagramok**: A Mermaid&#45;diagramok frissítve az új ügynökelnevezésekkel
- **Kódpéldák**: A Python&#45;osztályok és megvalósítási példák mostantól a CustomerAgent elnevezést használják
- **Környezeti változók**: Az összes üzembe helyezési szkript frissítve a következő használatára&#58; CUSTOMER_AGENT_NAME elnevezési szabályok

#### Továbbfejlesztve
- **Fejlesztői élmény**: Az ügynökszerepek és &#45;felelősségek világosabb leírása a dokumentációban
- **Éles környezetre kész állapot**: Jobb összhang a vállalati elnevezési szabályokkal
- **Tananyagok**: Intuitívabb ügynökelnevezés oktatási célokra
- **A sablonok használhatósága**: Az ügynökfunkciók és üzembehelyezési minták egyszerűbb megértése

#### Műszaki részletek
- A Mermaid&#45;architektúradiagramok frissítése CustomerAgent&#45;hivatkozásokkal
- A Python&#45;példákban a CoraAgent osztálynevek lecserélése CustomerAgent névre
- Az ARM&#45;sablon JSON&#45;konfigurációinak módosítása a „customer” ügynöktípus használatára
- A környezeti változók frissítése a CORA_AGENT_* értékről CUSTOMER_AGENT_* mintákra
- Az összes üzembehelyezési parancs és konténerkonfiguráció frissítése

### [v3.0.0] - 2025-09-12

#### Jelentős változások – AI&#45;fejlesztői fókusz és Microsoft Foundry&#45;integráció
**Ez a verzió átfogó, AI&#45;központú tanulási forrássá alakítja az adattárat Microsoft Foundry&#45;integrációval.**

#### Hozzáadva
- **🤖 AI&#45;központú tanulási útvonal**: Teljes átalakítás az AI&#45;fejlesztők és &#45;mérnökök előtérbe helyezésével
- **Microsoft Foundry&#45;integrációs útmutató**: Átfogó dokumentáció az AZD Microsoft Foundry&#45;szolgáltatásokhoz való csatlakoztatásáról
- **AI&#45;modellek üzembehelyezési mintái**: Részletes útmutató a modellválasztásról, a konfigurációról és az éles üzembe helyezési stratégiákról
- **AI&#45;workshop labor**: 2–3 órás gyakorlati workshop AI&#45;alkalmazások AZD&#45;vel üzembe helyezhető megoldásokká alakításához
- **Ajánlott AI&#45;gyakorlatok éles környezetben**: Vállalati használatra kész minták AI&#45;terhelések méretezéséhez, felügyeletéhez és biztonságossá tételéhez
- **AI&#45;specifikus hibaelhárítási útmutató**: Átfogó hibaelhárítás a Microsoft Foundry Models, a Cognitive Services és az AI üzembehelyezési problémáihoz
- **AI&#45;sablongaléria**: Kiemelt Microsoft Foundry&#45;sablonok gyűjteménye összetettségi besorolással
- **Workshopanyagok**: Teljes workshopstruktúra gyakorlati laborokkal és referenciaanyagokkal

#### Továbbfejlesztve
- **A README felépítése**: AI&#45;fejlesztőkre szabva, a Microsoft Foundry Discord&#45;közösség 45%&#45;os érdeklődési adatára építve
- **Tanulási útvonalak**: Külön AI&#45;fejlesztői tanulási út a diákok és DevOps&#45;mérnökök hagyományos útvonalai mellett
- **Sablonajánlások**: Kiemelt AI&#45;sablonok, köztük az azure&#45;search&#45;openai&#45;demo, a contoso&#45;chat és az openai&#45;chat&#45;app&#45;quickstart
- **Közösségi integráció**: Továbbfejlesztett Discord&#45;közösségi támogatás AI&#45;specifikus csatornákkal és beszélgetésekkel

#### Biztonság és éles környezetre összpontosítás
- **Felügyelt identitási minták**: AI&#45;specifikus hitelesítési és biztonsági konfigurációk
- **Költségoptimalizálás**: A tokenhasználat követése és költségkeretek kezelése AI&#45;terhelésekhez
- **Több régióra kiterjedő üzembe helyezés**: Globális AI&#45;alkalmazások üzembehelyezési stratégiái
- **Teljesítményfelügyelet**: AI&#45;specifikus metrikák és Application Insights&#45;integráció

#### A dokumentáció minősége
- **Lineáris tanfolyamstruktúra**: Logikus előrehaladás a kezdő szinttől a haladó AI&#45;üzembehelyezési mintákig
- **Ellenőrzött URL&#45;ek**: Az összes külső adattárhivatkozás ellenőrizve és elérhető
- **Teljes referenciaanyag**: Az összes belső dokumentációs hivatkozás ellenőrizve és működik
- **Éles környezetre kész**: Vállalati üzembehelyezési minták valós példákkal

### [v2.0.0] - 2025-09-09

#### Jelentős változások – Az adattár átszervezése és professzionális továbbfejlesztése
**Ez a verzió az adattár felépítésének és tartalmi megjelenítésének jelentős átdolgozását jelenti.**

#### Hozzáadva
- **Strukturált tanulási keretrendszer**: Mostantól minden dokumentációs oldal tartalmaz Bevezetés, Tanulási célok és Tanulási eredmények szakaszt
- **Navigációs rendszer**: Hozzáadva&#58; előző/és következő leckére mutató hivatkozások a teljes dokumentációban az irányított tanulási előrehaladásért
- **Tanulási útmutató**: Átfogó study&#45;guide&#46;md tanulási célokkal, gyakorlófeladatokkal és felmérőanyagokkal
- **Professzionális megjelenítés**: Az összes emojiikon eltávolítása a jobb akadálymentesség és a professzionálisabb megjelenés érdekében
- **Továbbfejlesztett tartalmi struktúra**: A tananyagok rendszerezésének és felépítésének javítása

#### Módosítva
- **Dokumentációs formátum**: Az összes dokumentáció egységesítése következetes, tanulásközpontú struktúrával
- **Navigációs folyamat**: Logikus előrehaladás kialakítása az összes tananyagon keresztül
- **A tartalom megjelenítése**: A díszítőelemek eltávolítása az átlátható, professzionális formázás érdekében
- **Hivatkozások felépítése**: Az összes belső hivatkozás frissítése az új navigációs rendszer támogatásához

#### Továbbfejlesztve
- **Akadálymentesség**: Az emoji&#45;függőségek megszüntetése a képernyőolvasókkal való jobb kompatibilitás érdekében
- **Professzionális megjelenés**: Letisztult, akadémiai stílusú megjelenítés, amely vállalati tanuláshoz is megfelelő
- **Tanulási élmény**: Strukturált megközelítés, minden leckénél egyértelmű célokkal és eredményekkel
- **A tartalom rendszerezése**: Jobb logikai felépítés és kapcsolat a kapcsolódó témák között

### [v1.0.0] - 2025-09-09

#### Első kiadás – Átfogó AZD&#45;tanulási adattár

#### Hozzáadva
- **Alapvető dokumentációs struktúra**
  - A kezdést segítő útmutatók teljes sorozata
  - Átfogó üzembehelyezési és erőforrás&#45;létrehozási dokumentáció
  - Részletes hibaelhárítási források és hibakeresési útmutatók
  - Üzembe helyezés előtti ellenőrző eszközök és eljárások

- **Kezdőmodul**
  - AZD&#45;alapok&#58; alapfogalmak és terminológia
  - Telepítési útmutató&#58; platformspecifikus telepítési utasítások
  - Konfigurációs útmutató&#58; környezet beállítása és hitelesítés
  - Első projekt oktatóanyaga&#58; lépésenkénti, gyakorlati tanulás

- **Üzembehelyezési és erőforrás&#45;létrehozási modul**
  - Üzembehelyezési útmutató&#58; teljes munkafolyamat&#45;dokumentáció
  - Erőforrás&#45;létrehozási útmutató&#58; infrastruktúra kódként, Bicep használatával
  - Ajánlott gyakorlatok éles környezetbe történő üzembe helyezéshez
  - Többszolgáltatásos architektúraminták

- **Üzembe helyezés előtti ellenőrzési modul**
  - Kapacitástervezés&#58; az Azure&#45;erőforrások rendelkezésre állásának ellenőrzése
  - SKU kiválasztása&#58; átfogó útmutató a szolgáltatási szintekhez
  - Indítás előtti ellenőrzések&#58; automatizált ellenőrző szkriptek (PowerShell és Bash)
  - Költségbecslési és költségvetés&#45;tervezési eszközök

- **Hibaelhárítási modul**
  - Gyakori problémák&#58; gyakran előforduló problémák és megoldásaik
  - Hibakeresési útmutató&#58; rendszerezett hibaelhárítási módszerek
  - Haladó diagnosztikai technikák és eszközök
  - Teljesítményfelügyelet és &#45;optimalizálás

- **Erőforrások és referenciák**
  - Parancsok puskája&#58; gyors referencia az alapvető parancsokhoz
  - Szójegyzék&#58; átfogó terminológia&#45; és rövidítésjegyzék
  - GYIK&#58; részletes válaszok a gyakori kérdésekre
  - Külső forrásokra mutató hivatkozások és közösségi kapcsolatok

- **Példák és sablonok**
  - Egyszerű webalkalmazás&#45;példa
  - Statikus webhely üzembehelyezési sablonja
  - Konténeralkalmazás konfigurációja
  - Adatbázis&#45;integrációs minták
  - Mikroszolgáltatás&#45;architektúra példái
  - Kiszolgáló nélküli függvények megvalósításai

#### Funkciók
- **Többplatformos támogatás**: Telepítési és konfigurációs útmutatók Windows, macOS és Linux rendszerekhez
- **Többféle készségszint**: A tartalom a diákoktól a hivatásos fejlesztőkig mindenki számára készült
- **Gyakorlatközpontú megközelítés**: Gyakorlati példák és valós helyzetek
- **Átfogó lefedettség**: Az alapfogalmaktól a haladó vállalati mintákig
- **Biztonságközpontú megközelítés**: A biztonsági ajánlott gyakorlatok a teljes anyagba beépítve
- **Költségoptimalizálás**: Útmutatás a költséghatékony üzembe helyezéshez és az erőforrás&#45;kezeléshez

#### A dokumentáció minősége
- **Részletes kódpéldák**: Gyakorlati, tesztelt kódminták
- **Lépésenkénti utasítások**: Világos, azonnal alkalmazható útmutatás
- **Átfogó hibakezelés**: Gyakori problémák hibaelhárítása
- **Ajánlott gyakorlatok integrálása**: Iparági szabványok és ajánlások
- **Verziókompatibilitás**: A legújabb Azure&#45;szolgáltatásokkal és az azd funkcióival naprakész

## Tervezett jövőbeli fejlesztések

### 3&#46;1&#46;0&#45;s verzió (Tervezett)
#### Az AI&#45;platform bővítése
- **Több modell támogatása**: Integrációs minták Hugging Face, Azure Machine Learning és egyéni modellek használatához
- **AI&#45;ügynök&#45;keretrendszerek**: Sablonok LangChain&#45;, Semantic Kernel&#45; és AutoGen&#45;üzembe helyezésekhez
- **Haladó RAG&#45;minták**: Az Azure AI Search szolgáltatáson kívüli vektoradatbázis&#45;lehetőségek (Pinecone, Weaviate stb&#46;)
- **AI&#45;megfigyelhetőség**: Továbbfejlesztett felügyelet a modell teljesítményéhez, a tokenhasználathoz és a válaszok minőségéhez

#### Fejlesztői élmény
- **VS Code&#45;bővítmény**: Integrált AZD &#43; Microsoft Foundry fejlesztői élmény
- **GitHub Copilot&#45;integráció**: AI&#45;támogatású AZD&#45;sablongenerálás
- **Interaktív oktatóanyagok**: Gyakorlati kódolási feladatok automatizált ellenőrzéssel AI&#45;helyzetekhez
- **Videótartalom**: Kiegészítő videós oktatóanyagok vizuális tanulóknak, AI&#45;üzembe helyezésekre összpontosítva

### 4&#46;0&#46;0&#45;s verzió (Tervezett)
#### Vállalati AI&#45;minták
- **Irányítási keretrendszer**: AI&#45;modellek irányítása, megfelelőség és auditnyomvonalak
- **Több&#45;bérlős AI**: Minták több ügyfél kiszolgálásához elkülönített AI&#45;szolgáltatásokkal
- **AI üzembe helyezése peremhálózaton**: Integráció az Azure IoT Edge&#45;dzsel és konténerpéldányokkal
- **Hibrid felhős AI**: Többfelhős és hibrid üzembehelyezési minták AI&#45;terhelésekhez

#### Speciális funkciók
- **AI&#45;folyamatok automatizálása**: MLOps&#45;integráció Azure Machine Learning&#45;folyamatokkal
- **Speciális biztonság**: Zéró bizalmi minták, privát végpontok és fejlett fenyegetésvédelem
- **Teljesítményoptimalizálás**: Haladó hangolási és méretezési stratégiák nagy átbocsátóképességű AI&#45;alkalmazásokhoz
- **Globális terjesztés**: Tartalomkézbesítési és peremhálózati gyorsítótárazási minták AI&#45;alkalmazásokhoz

### 3&#46;0&#46;0&#45;s verzió (Tervezett) – A jelenlegi kiadás felülírta
#### Javasolt bővítések – már megvalósítva a v3&#46;0&#46;0&#45;ban
- ✅ **AI&#45;központú tartalom**: Átfogó Microsoft Foundry&#45;integráció (Elkészült)
- ✅ **Interaktív oktatóanyagok**: Gyakorlati AI&#45;workshop labor (Elkészült)
- ✅ **Speciális biztonsági modul**: AI&#45;specifikus biztonsági minták (Elkészült)
- ✅ **Teljesítményoptimalizálás**: AI-munkaterhelések hangolási stratégiái (Befejezve)

### 2.1.0-s verzió (Tervezett) - Részben megvalósítva a 3.0.0-s verzióban
#### Kisebb fejlesztések – néhány már elkészült a jelenlegi kiadásban
- ✅ **További példák**: AI-központú üzembe helyezési forgatókönyvek (Befejezve)
- ✅ **Bővített GYIK**: AI-specifikus kérdések és hibaelhárítás (Befejezve)
- **Eszközintegráció**: Továbbfejlesztett útmutatók az IDE- és szerkesztőintegrációhoz
- ✅ **A monitorozás bővítése**: AI-specifikus monitorozási és riasztási minták (Befejezve)

#### Egy későbbi kiadásra tervezve
- **Mobilbarát dokumentáció**: Reszponzív kialakítás mobilon való tanuláshoz
- **Offline hozzáférés**: Letölthető dokumentációs csomagok
- **Továbbfejlesztett IDE-integráció**: VS Code-bővítmény AZD + AI-munkafolyamatokhoz
- **Közösségi irányítópult**: Valós idejű közösségi mutatók és a közreműködések nyomon követése

## Közreműködés a változásnaplóban

### Változások jelentése
Amikor közreműködsz ebben a tárházban, ügyelj arra, hogy a változásnapló bejegyzései tartalmazzák a következőket:

1. **Verziószám**: A szemantikus verziózás szerint (major.minor.patch)
2. **Dátum**: A kiadás vagy frissítés dátuma ÉÉÉÉ-HH-NN formátumban
3. **Kategória**: Hozzáadva, módosítva, elavulttá téve, eltávolítva, javítva, biztonság
4. **Egyértelmű leírás**: Tömör leírás a módosításról
5. **Hatásértékelés**: Hogyan érintik a változások a meglévő felhasználókat

### Változási kategóriák

#### Hozzáadva
- Új funkciók, dokumentációs részek vagy képességek
- Új példák, sablonok vagy tanulási segédanyagok
- További eszközök, szkriptek vagy segédprogramok

#### Módosítva
- A meglévő funkciók vagy dokumentáció módosításai
- A közérthetőség vagy a pontosság javítását célzó frissítések
- A tartalom vagy a szerkezet átrendezése

#### Elavulttá téve
- Kivezetés alatt álló funkciók vagy megközelítések
- Eltávolításra kijelölt dokumentációs részek
- Olyan módszerek, amelyeknek jobb alternatívái vannak

#### Eltávolítva
- Már nem releváns funkciók, dokumentáció vagy példák
- Elavult információk vagy kivezetett megközelítések
- Felesleges vagy összevont tartalom

#### Javítva
- A dokumentációban vagy a kódban található hibák javítása
- A bejelentett problémák megoldása
- A pontosság vagy a funkcionalitás javítása

#### Biztonság
- Biztonsággal kapcsolatos fejlesztések vagy javítások
- A biztonsági ajánlott eljárások frissítései
- Biztonsági sérülékenységek megszüntetése

### Szemantikus verziózási irányelvek

#### Főverzió (X.0.0)
- Törést okozó változások, amelyek felhasználói beavatkozást igényelnek
- A tartalom vagy a szerkezet jelentős átalakítása
- Az alapvető megközelítést vagy módszertant módosító változások

#### Alverzió (X.Y.0)
- Új funkciók vagy tartalmi kiegészítések
- Visszafelé kompatibilitást megőrző fejlesztések
- További példák, eszközök vagy segédanyagok

#### Javítóverzió (X.Y.Z)
- Hibajavítások és korrekciók
- A meglévő tartalom kisebb fejlesztései
- Pontosítások és kisebb fejlesztések

## Közösségi visszajelzések és javaslatok

Aktívan bátorítjuk a közösségi visszajelzéseket tanulási anyagaink fejlesztése érdekében:

### Visszajelzés küldése
- **GitHub-problémák**: Jelents problémákat vagy javasolj fejlesztéseket (Az AI-specifikus problémákat is szívesen fogadjuk)
- **Discord-beszélgetések**: Oszd meg ötleteidet, és kapcsolódj be a Microsoft Foundry közösségének beszélgetéseibe
- **Pull requestek**: Közvetlenül járulj hozzá a tartalom fejlesztéséhez, különösen az AI-sablonokhoz és -útmutatókhoz
- **Microsoft Foundry Discord**: Vegyél részt az #Azure-csatornán az AZD + AI témájú beszélgetésekben
- **Közösségi fórumok**: Vegyél részt az Azure fejlesztői közösség tágabb beszélgetéseiben

### Visszajelzési kategóriák
- **Az AI-tartalom pontossága**: Az AI-szolgáltatások integrációjára és üzembe helyezésére vonatkozó információk javítása
- **Tanulási élmény**: Javaslatok az AI-fejlesztők tanulási folyamatának fejlesztésére
- **Hiányzó AI-tartalom**: További AI-sablonokra, mintákra vagy példákra vonatkozó kérések
- **Akadálymentesség**: A változatos tanulási igényeket támogató fejlesztések
- **AI-eszközök integrációja**: Javaslatok az AI-fejlesztési munkafolyamatok jobb integrációjára
- **Éles AI-minták**: Vállalati AI-telepítési mintákra vonatkozó kérések

### Válaszadási vállalás
- **Problémák kezelése**: A bejelentett problémákra 48 órán belül válaszolunk
- **Funkciókérések**: Értékelés egy héten belül
- **Közösségi közreműködések**: Ellenőrzés egy héten belül
- **Biztonsági problémák**: Azonnali prioritás és gyorsított válaszadás

## Karbantartási ütemterv

### Rendszeres frissítések
- **Havi felülvizsgálatok**: A tartalom pontosságának és a hivatkozások érvényességének ellenőrzése
- **Negyedéves frissítések**: Jelentős tartalmi bővítések és fejlesztések
- **Féléves felülvizsgálatok**: Átfogó átszervezés és továbbfejlesztés
- **Éves kiadások**: Jelentős fejlesztéseket tartalmazó főverzió-frissítések

### Monitorozás és minőségbiztosítás
- **Automatizált tesztelés**: A kódpéldák és hivatkozások rendszeres ellenőrzése
- **Közösségi visszajelzések beépítése**: A felhasználói javaslatok rendszeres beépítése
- **Technológiai frissítések**: Összhang a legújabb Azure-szolgáltatásokkal és az azd kiadásaival
- **Akadálymentességi auditok**: A befogadó tervezési alapelvek rendszeres felülvizsgálata

## Verziótámogatási szabályzat

### A jelenlegi verzió támogatása
- **Legújabb főverzió**: Teljes körű támogatás rendszeres frissítésekkel
- **Előző főverzió**: Biztonsági frissítések és kritikus javítások 12 hónapon át
- **Régi verziók**: Csak közösségi támogatás, hivatalos frissítések nélkül

### Útmutató a migrációhoz
Főverziók kiadásakor a következőket biztosítjuk:
- **Migrációs útmutatók**: Lépésről lépésre követhető átállási utasítások
- **Kompatibilitási megjegyzések**: A törést okozó változások részletei
- **Eszköztámogatás**: A migrációt segítő szkriptek vagy segédprogramok
- **Közösségi támogatás**: Külön fórumok a migrációval kapcsolatos kérdésekhez

---

**Navigáció**
- **Előző lecke**: [Tanulási útmutató](resources/study-guide.md)
- **Következő lecke**: Vissza a(z) [Fő README](README.md)

**Maradj naprakész**: Kövesd ezt a tárházat, hogy értesítéseket kapj a tananyagok új kiadásairól és fontos frissítéseiről.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->