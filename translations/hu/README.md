# AZD kezdőknek: strukturált tanulási út

![AZD kezdőknek](../../translated_images/hu/azdbeginners.5527441dd9f74068.webp) 

[![GitHub-figyelők](https://img.shields.io/github/watchers/microsoft/azd-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/AZD-for-beginners)
[![GitHub-elágaztatások](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/network/)
[![GitHub-csillagok](https://img.shields.io/github/stars/microsoft/azd-for-beginners.svg?style=social&label=Star)](https://github.com/microsoft/AZD-for-beginners)

[![Azure Discord](https://dcbadge.limes.pink/api/server/nkVh3dp)](https://discord.com/invite/nkVh3dp)
[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

---

### Automatikus fordítások (Mindig naprakész)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arab](../ar/README.md) | [Bengáli](../bn/README.md) | [Bolgár](../bg/README.md) | [Burmai (Mianmar)](../my/README.md) | [Kínai (Egyszerűsített)](../zh-CN/README.md) | [Kínai (Hagyományos, Hongkong)](../zh-HK/README.md) | [Kínai (Hagyományos, Makaó)](../zh-MO/README.md) | [Kínai (Hagyományos, Tajvan)](../zh-TW/README.md) | [Horvát](../hr/README.md) | [Cseh](../cs/README.md) | [Dán](../da/README.md) | [Holland](../nl/README.md) | [Észt](../et/README.md) | [Finn](../fi/README.md) | [Francia](../fr/README.md) | [Német](../de/README.md) | [Görög](../el/README.md) | [Héber](../he/README.md) | [Hindi](../hi/README.md) | [Magyar](./README.md) | [Indonéz](../id/README.md) | [Olasz](../it/README.md) | [Japán](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Koreai](../ko/README.md) | [Litván](../lt/README.md) | [Maláj](../ms/README.md) | [Malajálam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepáli](../ne/README.md) | [Nigériai pidzsin](../pcm/README.md) | [Norvég](../no/README.md) | [Perzsa (Fárszi)](../fa/README.md) | [Lengyel](../pl/README.md) | [Portugál (Brazília)](../pt-BR/README.md) | [Portugál (Portugália)](../pt-PT/README.md) | [Pandzsábi (Gurmukhi)](../pa/README.md) | [Román](../ro/README.md) | [Orosz](../ru/README.md) | [Szerb (Cirill)](../sr/README.md) | [Szlovák](../sk/README.md) | [Szlovén](../sl/README.md) | [Spanyol](../es/README.md) | [Szuahéli](../sw/README.md) | [Svéd](../sv/README.md) | [Tagalog (Filippínó)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Török](../tr/README.md) | [Ukrán](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnámi](../vi/README.md)

> **Inkább helyben klónoznád??**
>
> Ez a tároló több mint 50 nyelvi fordítást tartalmaz, ami jelentősen megnöveli a letöltés méretét. A fordítások nélküli klónozáshoz használd a ritka ellenőrzést:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Így mindent megkapsz, amire a tanfolyam elvégzéséhez szükséged van, sokkal gyorsabb letöltéssel.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🆕 Újdonságok az azd-ben

> **A mintaellenőrzés alapállapota (2026-12-10):** A legújabb stabil alapkiadás a következő:
> [azd 1.40.2](https://github.com/Azure/azure-dev/releases/tag/azure-dev-cli_1.40.2).
> Ez a kiadás úgy módosítja a környezet változóinak behelyettesítését, hogy megőrizze az idézőjeleket, a fordított perjeleket,
> valamint az újsorokat a Bicep- és/Terraform-paraméterekben. A meglévő folyamatokat újra kell futtatni,
> `azd pipeline config` és át kell tekinteni a létrehozott módosításokat. Az új
> `azd infra generate` bővítményszolgáltatói támogatás továbbra is **előzetes verziójú**.
> A ténylegesen [ellenőrzött minták feljegyzését](examples/VALIDATION.md) lásd, amelyből megtudhatod, hogy mit
> ellenőriztek; a kiadás áttekintése nem bizonyítja a felhőbe való sikeres telepítést.

### Mit jelentenek a decemberi minták ellenőrzési eredményei a tanulásod szempontjából?

Kezdd a következővel: [négy helyi alkalmazásminta](examples/README.md), amelyekhez
dátummal ellátott, Azure-ra támaszkodó ellenőrzési bizonyítékok tartoznak. A kiskereskedelmi készletkezelés és a beágyazási hívások
is sikeresek voltak, de a teljes, több régióra kiterjedő kiskereskedelmi telepítés továbbra is blokkolva van;
a tárolólemezképek helykitöltők, nem működő többügynökös alkalmazások.

A teljes Bookworm [fejlesztői tárolólemezkép](docs/chapter-01-foundation/dev-containers.md)
létrejön. Az alapértelmezett, létrehozás utáni lépésben nyilvános PyPI TLS-hibák jelentkeztek az ellenőrző hálózaton;
egy kifejezetten megadott, tanúsítvánnyal ellenőrzött tükör sikeresen befejezte a beállítást. Tíz rögzített
külső tároló esetében a 20 összetevő-összeállítási/ellenőrzésből 11 sikeresen befejeződött, kilenc pedig
továbbra is blokkolva van. Ezek az eredmények nem igazolják a külső Azure-környezetek telepítéseit.
Használd a [tanulási útmutatót](resources/study-guide.md) a gyakorláshoz, a
[ellenőrzési feljegyzést](examples/VALIDATION.md) pedig a pontos bizonyítékokért és korlátozásokért.

> 📌 **Foundry GA-frissítés (2026-11-09):** Az **`microsoft.foundry` 1.0-s csomag általánosan elérhetővé vált**, a következő napon bejelentett [2026. november 5.](https://devblogs.microsoft.com/azure-sdk/microsoft-foundry-azure-developer-cli-ga/)Használd a **`azd >= 1.37.0`** parancsot, és telepítsd vele. Kövesd a `azd ext install microsoft.foundry`útmutatót a [hosztolt ügynökkel végzett munkához](docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) a beállításhoz, a helyi teszteléshez és a telepítéshez. Ez a frissítés közzétett útmutatáson alapul, nem élő Azure-telepítésen; a csomag GA-státusza nem jelenti azt, hogy minden választható funkció, bővítmény vagy SDK általánosan elérhető.

Az Azure Developer CLI számos alkalmazástípust támogat – köztük webalkalmazásokat, API-kat és AI-ügynököket – támogatott gazdagépeken, sablonokon és bővítményeken keresztül.

Ez a következőt jelenti számodra:

- **GA-csomag a Foundry-fejlesztéshez.** `microsoft.foundry` Hét alapvető bővítményt telepít, köztük az ügynököket, projekteket és az Agent Inspectort. Az ügynökkód és a telepítési beállítások együtt maradnak a következőben: `azure.yaml`.
- **Előbb teszteld helyben, aztán telepítsd a kódot.** Használd a következőt: `azd ai agent init --deploy-mode code`, `azd provision`, valamint a `azd ai agent run` eszközt a helyi kérések és válaszok vizsgálatához. Ezután használd a `azd deploy` parancsot a Foundry távoli összeállításához, helyi tároló-összeállítás nélkül.
- **A minőséget külön mérd.** Telepítsd a következőt: **`azure.ai.evaluations`** a `azd ai eval generate`, `init`szolgáltatáshoz, valamint a `run start`szolgáltatáshoz; ezek nem tartoznak a csomaghoz. Az áttekintett adatkészleteket és értékelési kritériumokat tartsd együtt a kódoddal. Régebbi projektek esetén kövesd az [értékelési és optimalizálási migrációs útmutatót](docs/chapter-08-production/production-ai-practices.md#evaluation-migration-and-quality-checks).
- **Használd újra a konfigurációt a CI/CD.** sikeres `azd up`után állíts be egy folyamatot a következővel: `azd pipeline config`. Telepítsd a csomagot a futtatókörnyezetre, és őrizd meg a létrehozott hitelesítési és környezeti beállításokat.
- **Egyszerűbb mindennapi használat.** A legutóbbi kiadások `azd init` idempotenssé tették (biztonságosan újrafuttathatóvá)a műveleteket, automatikusan törölték az elavult `azd auth login` tokeneket, és egy felhasználóbarát `azd tool` első indítási beállítási promptot adtak hozzá.
- **Az alapvető munkafolyamat nem változott.** Akár teendőkezelő alkalmazást, mikroszolgáltatást vagy többügynökös AI-megoldást telepítesz, ugyanazokat a parancsokat használod.

> **Megjegyzés az Aspire-felhasználóknak:** A Microsoft most egyszerűen **Aspire** (néven hivatkozik a termékre (korábban „.NET Aspire”)). Az azd Aspire-támogatása változatlan – csak a név módosult.

Ha korábban már használtad az azd-t, az AI-támogatás természetes bővítés, nem külön eszköz vagy haladó tanulási út. Ha most kezded, egyetlen, mindenhez használható munkafolyamatot sajátíthatsz el.

---

## 🚀 Mi az Azure Developer CLI (azd)?

**Az Azure Developer CLI (azd)** egy fejlesztőbarát parancssori eszköz, amellyel egyszerűen telepíthetsz alkalmazásokat az Azure-ba. Ahelyett, hogy több tucat Azure-erőforrást hoznál létre és kapcsolnál össze kézzel, egyetlen paranccsal teljes alkalmazásokat telepíthetsz.

### A `azd up`

```bash
# This single command does everything:
# ✅ Creates all Azure resources  
# ✅ Configures networking and security
# ✅ Builds your application code
# ✅ Deploys to Azure
# ✅ Gives you a working URL
azd up
```

A sablon biztosítja az alkalmazást és az infrastruktúra konfigurációját. A sikeres telepítéshez továbbra is szükség van támogatott szolgáltatásokra,/modellekre, elegendő kvótára és engedélyekre, megfelelő bemenetekre, valamint a telepített alkalmazás ellenőrzésére. `azd up` nem tesz automatikusan biztonságossá, megfelelővé vagy éles használatra kész állapotúvá egy sablont.

---

## ❓ Azure Developer CLI és Azure CLI: mi a különbség?

Ez a leggyakoribb kérdés, amit a kezdők feltesznek. Íme az egyszerű válasz:

| Funkció | **Azure CLI (`az`)** | **Azure Developer CLI (`azd`)** |
|---------|---------------------|--------------------------------|
| **Cél** | Egyedi Azure-erőforrások kezelése | Teljes alkalmazások telepítése |
| **Szemlélet** | Infrastruktúra-központú | Alkalmazásközpontú |
| **Példa** | `az webapp create --name myapp...` | `azd up` |
| **Tanulási görbe** | Ismerni kell az Azure-szolgáltatásokat | Csak az alkalmazásodat kell ismerned |
| **Leginkább ajánlott** | DevOps, infrastruktúra | Fejlesztők, prototípus-készítés |

### Egyszerű hasonlat

- **Az Azure CLI** olyan, mintha az összes házépítéshez szükséges eszköz a rendelkezésedre állna – kalapácsok, fűrészek, szögek. Bármit megépíthetsz, de értened kell az építkezéshez.
- **Az Azure Developer CLI** olyan, mintha felvennél egy kivitelezőt: elmondod, mit szeretnél, ő pedig elvégzi az építkezést.

### Mikor melyiket használd?

| Helyzet | Ezt használd |
|----------|----------|
| „Gyorsan szeretném telepíteni a webalkalmazásomat” | `azd up` |
| „Csak egy tárfiókot szeretnék létrehozni” | `az storage account create` |
| „Teljes AI-alkalmazást készítek” | `azd init --template azure-search-openai-demo` |
| „Egy adott Azure-erőforrás hibáját kell megkeresnem” | `az resource show` |
| „A beállított éles környezetbe szeretnék telepíteni” | A folytatás előtt tekintsd át a konfigurációt, a hozzáférést, a költségeket és az üzemeltetési feltételeket `azd up --environment production` |

### Együttműködésük!

Az AZD és az Azure CLI külön hitelesítést és konfigurációt használ. Az AZD-hez használd a következőt: `azd auth login` ; az `az login` Azure CLI-t pedig akkor, ha egy hook vagy diagnosztikai parancs kifejezetten igényli. Mindkettőt használhatod:
```bash
# Deploy your app with AZD
azd up

# Then fine-tune specific resources with Azure CLI
az webapp config set --name myapp --always-on true
```

---

## 🌟 Sablonok keresése az Awesome AZD-ben

Ne a nulláról kezdd! **Az Awesome AZD** egy közösségi gyűjtemény telepítésre kész sablonokkal:

| Erőforrás | Leírás |
|----------|-------------|
| 🔗 [**Awesome AZD-galéria**](https://azure.github.io/awesome-azd/) | Böngéssz több mint 200 sablon között, és telepíts egyet egyetlen kattintással |
| 🔗 [**Sablon beküldése**](https://github.com/Azure/awesome-azd/issues) | Járulj hozzá saját sablonoddal a közösséghez |
| 🔗 [**GitHub-adattár**](https://github.com/Azure/awesome-azd) | Jelöld csillaggal, és fedezd fel a forráskódot |

### Népszerű AI-sablonok az Awesome AZD-ben

Válassz egy sablont, és futtasd egy üres könyvtárban; az alábbi parancsok alternatívák. A záró `.` létrehozza a könyvtárat.

```bash
# RAG Chat with Microsoft Foundry Models + AI Search
azd init --template azure-search-openai-demo .

# Quick AI Chat Application
azd init --template openai-chat-app-quickstart .

# AI Agents with Foundry Agents
azd init --template get-started-with-ai-agents .
```

---

## 🎯 Kezdés 3 lépésben

Mielőtt elkezded, győződj meg róla, hogy a géped készen áll a telepíteni kívánt sablon futtatására:

**Windows:**
```powershell
.\validate-setup.ps1
```

**macOS / Linux:**
```bash
bash ./validate-setup.sh
```

Ha bármelyik szükséges ellenőrzés sikertelen, előbb javítsd ki a problémát, majd folytasd a gyors kezdéssel.

### 1. lépés: Az AZD telepítése (2 perc)

**Windows:**
```powershell
winget install microsoft.azd
```

**macOS:**
```bash
brew tap azure/azd && brew install azd
```

**Linux:**
```bash
curl -fsSL https://aka.ms/install-azd.sh | bash
```

### 2. lépés: Hitelesítés az AZD-hez

```bash
# Optional if you plan to use Azure CLI commands directly in this course
az login

# Required for AZD workflows
azd auth login
```

Ha nem vagy biztos benne, melyikre van szükséged, kövesd a teljes beállítási folyamatot itt: [Telepítés és beállítás](docs/chapter-01-foundation/installation.md#authentication-setup).

### 3. lépés: Az első alkalmazás üzembe helyezése

```bash
# From a checkout of this repository; Docker must be running
cd examples/container-app/simple-flask-api

# Review and create the sample's resources
azd up

# Verify the deployed application
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
```

Elvárt eredmény: HTTP 200 és `"status": "healthy"`üzenet. Az üzembe helyezés befejezéséről szóló
önmagában nem bizonyítja, hogy az alkalmazás működik. A régebbi `todo-nodejs-mongo`
sablon archiválva van; ehhez a gyors kezdéshez a karbantartott helyi mintát használd.

### Tisztítás (Ne felejtsd el!)

```bash
# Review the resources before confirming their removal
azd down
```

A tisztítást a kiválasztott mintakönyvtárból futtasd, és ellenőrizd a pontos környezeti
és erőforráscsoport-adatokat a megerősítés előtt. Ellenőrizd az eltávolítást az Azure-ban; a beküldött
törlési kérelem még nem jelenti a törlés befejezését. Az újrahasznált Foundry-erőforrások és a retail ARM
telepítések esetében külön [tisztítási ellenőrzés](examples/README.md#cleanup).
A hitelesítő adatokat, a privát fiók/erőforrás-azonosítóit és a környezeti változók listáját
ne tedd bele commitokba, issue-kba vagy pull requestekbe.

---

## 📚 A kurzus használata

Ezt a kurzust úgy terveztük, hogy **fokozatosan tanulhass** – kezdd ott, ahol kényelmes, és haladj tovább:

| Tapasztalatod | Kezdés itt |
|-----------------|------------|
| **Teljesen új vagy az Azure-ban** | [1. fejezet: Alapok](#-chapter-1-foundation--quick-start) |
| **Ismered az Azure-t, de az AZD-t nem** | [1. fejezet: Alapok](#-chapter-1-foundation--quick-start) |
| **AI-alkalmazásokat szeretnél üzembe helyezni** | [2. fejezet: AI-központú fejlesztés](#-chapter-2-ai-first-development-recommended-for-ai-developers) |
| **Gyakorlati tapasztalatot szeretnél** | [🎓 Interaktív workshop](workshop/README.md) – 3–4 órás, vezetett labor |
| **Éles környezetre szánt mintákra van szükséged** | [8. fejezet: Éles környezet és vállalatok](#-chapter-8-production--enterprise-patterns) |

### Gyors beállítás

1. **Forkold ezt a repositoryt**: [![GitHub-forkok](https://img.shields.io/github/forks/microsoft/azd-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/azd-for-beginners/fork)
2. **Klónozd**: `git clone https://github.com/YOUR-USERNAME/azd-for-beginners.git`
3. **Kérj segítséget**: [Azure Discord-közösség](https://discord.com/invite/ByRwuEEgH4)

> **Inkább helyben klónoznál?**

> Ez a repository több mint 50 nyelvi fordítást tartalmaz, ami jelentősen növeli a letöltés méretét. Fordítások nélküli klónozáshoz használd a sparse checkout funkciót:
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/AZD-for-beginners.git
> cd AZD-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
> Így mindent megkapsz, ami a kurzus elvégzéséhez szükséges, sokkal gyorsabb letöltéssel.


## A kurzus áttekintése

Sajátítsd el az Azure Developer CLI-t (azd) a fokozatos tanulásra tervezett, strukturált fejezeteken keresztül. **Kiemelt hangsúlyt kap az AI-alkalmazások üzembe helyezése a Microsoft Foundry-integrációval.**

### Miért nélkülözhetetlen ez a kurzus a modern fejlesztők számára?

Az AI-munkaterheléseket üzembe helyező fejlesztőknek gyakran útmutatásra van szükségük az alábbiakhoz:
- Összetett, több szolgáltatásból álló AI-architektúrák
- Az AI éles környezetben történő üzembe helyezésének bevált gyakorlatai  
- Az Azure AI-szolgáltatások integrációja és konfigurálása
- Az AI-munkaterhelések költségoptimalizálása
- Az AI-specifikus üzembehelyezési problémák elhárítása

### Tanulási célok

A strukturált kurzus elvégzésével képes leszel:
- **Elsajátítani az AZD alapjait**: Alapfogalmak, telepítés és konfigurálás
- **AI-alkalmazások üzembe helyezése**: AZD használata Microsoft Foundry-szolgáltatásokkal
- **Infrastruktúra kódként történő megvalósítása**: Azure-erőforrások kezelése Bicep-sablonokkal
- **Üzembe helyezések hibaelhárítása**: Gyakori problémák megoldása és hibakeresés
- **Optimalizálás éles környezethez**: Biztonság, skálázás, monitorozás és költségkezelés
- **Többügynökös megoldások készítése**: Összetett AI-architektúrák üzembe helyezése

## Kezdés előtt: fiókok, hozzáférés és feltételezések

Mielőtt elkezded az 1. fejezetet, gondoskodj az alábbiakról. Az útmutató későbbi telepítési lépései feltételezik, hogy ezeket az alapokat már elintézted.

- **Azure-előfizetés**: Használhatsz egy meglévő munkahelyi vagy saját előfizetést, illetve létrehozhatsz egy [ingyenes próbaverziót](https://aka.ms/azurefreetrial) a kezdéshez.
- **Azure-erőforrások létrehozásához szükséges jogosultság**: A legtöbb gyakorlathoz legalább **Közreműködői** hozzáférésre lesz szükséged a cél-előfizetéshez vagy erőforráscsoporthoz. Egyes fejezetek azt is feltételezhetik, hogy létre tudsz hozni erőforráscsoportokat, felügyelt identitásokat és RBAC-hozzárendeléseket.
- [**GitHub-fiók**](https://github.com): Ez hasznos a repository fork-ként történő másolásához, a saját módosításaid nyomon követéséhez és a GitHub Codespaces workshophoz való használatához.
- **A sablonok futtatásának előfeltételei**: Egyes sablonokhoz helyi eszközökre, például Node.js-re, Pythonra, Javára vagy Dockerre van szükség. A hiányzó eszközök időbeni észleléséhez futtasd a beállítás-ellenőrzőt a kezdés előtt.
- **Alapszintű jártasság a terminál használatában**: Nem kell szakértőnek lenned, de magabiztosan kell tudnod futtatni olyan parancsokat, mint `git clone`, `azd auth login`és `azd up`.

> **Vállalati előfizetés használata?**
> Ha az Azure-környezetedet rendszergazda kezeli, előre ellenőrizd, hogy üzembe helyezhetsz-e erőforrásokat a használni kívánt előfizetésben vagy erőforráscsoportban. Ha nem, kérj sandbox-előfizetést vagy Közreműködői hozzáférést a kezdés előtt.

> **Új vagy az Azure-ban?**
> Kezdésként használhatod a saját Azure-próba- vagy használatarányos előfizetésedet itt: https://aka.ms/azurefreetrial így a gyakorlatokat elejétől a végéig elvégezheted, és nem kell a bérlői szintű jóváhagyásokra várnod.

## 🗺️ A kurzus térképe: gyors navigáció fejezetenként

Minden fejezethez külön README tartozik tanulási célokkal, gyors kezdési útmutatókkal és gyakorlatokkal:

| Fejezet | Téma | Leckék | Időtartam | Nehézség |
|---------|-------|---------|----------|------------|
| **[1. fejezet: Alapok](docs/chapter-01-foundation/README.md)** | Első lépések | [AZD-alapok](docs/chapter-01-foundation/azd-basics.md) &#124; [Telepítés](docs/chapter-01-foundation/installation.md) &#124; [Első projekt](docs/chapter-01-foundation/first-project.md) | 30–45 perc | ⭐ |
| **[2. fejezet: AI-fejlesztés](docs/chapter-02-ai-development/README.md)** | AI-központú alkalmazások | [Foundry-integráció](docs/chapter-02-ai-development/microsoft-foundry-integration.md) &#124; [AI-ügynökök](docs/chapter-02-ai-development/agents.md) &#124; [Modell üzembe helyezése](docs/chapter-02-ai-development/ai-model-deployment.md) &#124; [Workshop](docs/chapter-02-ai-development/ai-workshop-lab.md) | 1–2 óra | ⭐⭐ |
| **[3. fejezet: Konfigurálás](docs/chapter-03-configuration/README.md)** | Hitelesítés és biztonság | [Konfigurálás](docs/chapter-03-configuration/configuration.md) &#124; [Hitelesítés és biztonság](docs/chapter-03-configuration/authsecurity.md) | 45–60 perc | ⭐⭐ |
| **[4. fejezet: Infrastruktúra](docs/chapter-04-infrastructure/README.md)** | IaC és üzembe helyezés | [Üzembehelyezési útmutató](docs/chapter-04-infrastructure/deployment-guide.md) &#124; [Kiépítés](docs/chapter-04-infrastructure/provisioning.md) | 1–1,5 óra | ⭐⭐⭐ |
| **[5. fejezet: Többügynökös rendszerek](docs/chapter-05-multi-agent/README.md)** | AI-ügynökös megoldások | [Kiskereskedelmi forgatókönyv](examples/retail-scenario.md) &#124; [Koordinációs minták](docs/chapter-06-pre-deployment/coordination-patterns.md) | 2–3 óra | ⭐⭐⭐⭐ |
| **[6. fejezet: Üzembe helyezés előtti teendők](docs/chapter-06-pre-deployment/README.md)** | Tervezés és ellenőrzés | [Előzetes ellenőrzések](docs/chapter-06-pre-deployment/preflight-checks.md) &#124; [Kapacitástervezés](docs/chapter-06-pre-deployment/capacity-planning.md) &#124; [SKU kiválasztása](docs/chapter-06-pre-deployment/sku-selection.md) &#124; [App Insights](docs/chapter-06-pre-deployment/application-insights.md) | 1 óra | ⭐⭐ |
| **[7. fejezet: Hibaelhárítás](docs/chapter-07-troubleshooting/README.md)** | Hibakeresés és javítás | [Gyakori problémák](docs/chapter-07-troubleshooting/common-issues.md) &#124; [Hibakeresés](docs/chapter-07-troubleshooting/debugging.md) &#124; [AI-problémák](docs/chapter-07-troubleshooting/ai-troubleshooting.md) | 1–1,5 óra | ⭐⭐ |
| **[8. fejezet: Éles környezet](docs/chapter-08-production/README.md)** | Vállalati minták | [Éles környezetre vonatkozó gyakorlatok](docs/chapter-08-production/production-ai-practices.md) | 2–3 óra | ⭐⭐⭐⭐ |
| **[🎓 Workshop](workshop/README.md)** | Gyakorlati labor | [Bevezetés](workshop/docs/instructions/0-Introduction.md) &#124; [Kiválasztás](workshop/docs/instructions/1-Select-AI-Template.md) &#124; [Ellenőrzés](workshop/docs/instructions/2-Validate-AI-Template.md) &#124; [Felépítés megismerése](workshop/docs/instructions/3-Deconstruct-AI-Template.md) &#124; [Konfigurálás](workshop/docs/instructions/4-Configure-AI-Template.md) &#124; [Testreszabás](workshop/docs/instructions/5-Customize-AI-Template.md) &#124; [Lebontás](workshop/docs/instructions/6-Teardown-Infrastructure.md) &#124; [Összefoglalás](workshop/docs/instructions/7-Wrap-up.md) | 3–4 óra | ⭐⭐ |

**A kurzus teljes időtartama:** ~10–14 óra | **Készségfejlesztés:** Kezdőtől az éles környezetre kész szintig

---

## 📚 Tanulási fejezetek

*Tapasztalati szinted és céljaid alapján válaszd ki a tanulási útvonalat*

### 🚀 1. fejezet: Alapok és gyors kezdés
**Előfeltételek**: Azure-előfizetés, alapszintű parancssori ismeretek  
**Időtartam**: 30–45 perc  
**Nehézség**: ⭐

#### Amit megtanulsz
- Az Azure Developer CLI alapjainak megismerése
- Az AZD telepítése a platformodon
- Az első sikeres üzembe helyezés

#### Tanulási források
- **🎯 Kezdés itt**: [Mi az Azure Developer CLI?](#-what-is-azure-developer-cli-azd)
- **📖 Elmélet**: [AZD-alapok](docs/chapter-01-foundation/azd-basics.md) – Alapfogalmak és terminológia
- **⚙️ Beállítás**: [Telepítés és beállítás](docs/chapter-01-foundation/installation.md) – Platformfüggő útmutatók
- **🛠️ Gyakorlati útmutató**: [Az első projekted](docs/chapter-01-foundation/first-project.md) – Lépésről lépésre követhető útmutató
- **📋 Gyors referencia**: [Parancsok súgólapja](resources/cheat-sheet.md)

#### Gyakorlati feladatok
```bash
# Quick installation check
azd version

# From a checkout of this repository, with Docker running
cd examples/container-app/simple-flask-api
azd up
```

**💡 A fejezet eredménye**: Egyszerű webalkalmazás sikeres üzembe helyezése az Azure-ban az AZD segítségével

**✅ A siker ellenőrzése:**
```bash
# After completing Chapter 1, you should be able to:
azd version              # Shows installed version
azd up                  # From the local Flask sample directory
azd show                # Displays deployment information
API_URL="$(azd env get-value API_ENDPOINT)"
curl --fail-with-body "${API_URL}/health"
azd down                # Review before confirming cleanup
```

**📊 Szükséges idő:** 30–45 perc  
**📈 Elérhető készségszint:** Alapvető alkalmazások önálló üzembe helyezése

---

### 🤖 2. fejezet: AI-központú fejlesztés (AI-fejlesztőknek ajánlott)
**Előfeltételek**: Az 1. fejezet elvégzése  
**Időtartam**: 1–2 óra  
**Nehézség**: ⭐⭐

#### Amit megtanulsz
- A Microsoft Foundry integrálása az AZD-vel
- AI-alapú alkalmazások üzembe helyezése
- Az AI-szolgáltatások konfigurációinak megismerése

#### Tanulási források
- **🎯 Kezdés itt**: [Microsoft Foundry-integráció](docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🤖 AI-ügynökök**: [Útmutató az AI-ügynökökhöz](docs/chapter-02-ai-development/agents.md) – Intelligens ügynökök üzembe helyezése AZD-vel
- **📖 Minták**: [AI-modellek üzembe helyezése](docs/chapter-02-ai-development/ai-model-deployment.md) – AI-modellek üzembe helyezése és kezelése
- **🛠️ Workshop**: [AI-workshop labor](docs/chapter-02-ai-development/ai-workshop-lab.md) – AZD-kompatibilissé teheted AI-megoldásaidat
- **🎥 Interaktív útmutató**: [Workshop-anyagok](workshop/README.md) – Böngészőalapú tanulás MkDocs segítségével * DevContainer-környezet
- **📋 Sablonok**: [Microsoft Foundry-sablonok](#featured-microsoft-foundry-templates)
- **📝 Példák**: [AZD-üzembehelyezési példák](examples/README.md)

#### Gyakorlati feladatok
```bash
# Deploy your first AI application
azd init --template azure-search-openai-demo .
azd up

# Try additional AI templates
azd init --template openai-chat-app-quickstart .
azd init --template agent-openai-python-prompty .
```

**💡 A fejezet eredménye**: RAG-képességekkel rendelkező, AI-alapú csevegőalkalmazás üzembe helyezése és konfigurálása

**✅ A siker ellenőrzése:**
```bash
# After Chapter 2, you should be able to:
azd init --template azure-search-openai-demo .
azd up
# Test the AI chat interface
# Ask questions and get AI-powered responses with sources
# Verify search integration works
azd monitor  # Check Application Insights shows telemetry
azd down --force --purge
```

**📊 Szükséges idő:** 1–2 óra  
**📈 Elérhető készségszint:** AI-tanulóalkalmazások üzembe helyezése és az éles környezethez szükséges további követelmények felismerése
**💰 Költségtudatosság:** Ismerd meg a $80-150/havi fejlesztési költségeket, valamint a $300-3500/havi éles környezeti költségeket

#### 💰 Költségmegfontolások az AI üzembe helyezésekor

**Fejlesztői környezet (Becsült $80-150/havonta):**
- Microsoft Foundry-modellek (Használatarányos fizetés): $0-50/havonta (a tokenhasználat alapján)
- AI Search (Alapszintű csomag): $75/havonta
- Container Apps (Felhasználásalapú): $0-20/havonta
- Tárhely (Standard): $1-5/havonta

**Éles környezet (Becsült $300-3,500+/havonta):**
- Microsoft Foundry-modellek (PTU az egyenletes teljesítményért): $3,000+/havonta VAGY használatarányos fizetéssel, nagy volumen mellett
- AI Search (Standard csomag): $250/havonta
- Container Apps (Dedikált): $50-100/havonta
- Application Insights: $5-50/havonta
- Tárhely (Prémium): $10-50/havonta

**💡 Költségoptimalizálási tippek:**
- Ellenőrizd a modellkövetkeztetés díjszabását és a fiókodhoz tartozó krediteket; az Azure OpenAI nem biztosít általános, havi 50 000 tokenes ingyenes keretet
- Futtasd a `azd down` parancsot a már nem szükséges erőforrások törléséhez, miután ellenőrizted a kiválasztott környezetet
- Kezdd használatalapú számlázással, és csak éles környezetben válts PTU-ra
- Használd a `azd provision --preview` parancsot a tervezett infrastruktúra megvizsgálásához, majd az Azure Díjkalkulátorral becsüld meg az így létrejövő erőforrások árát
- Kapcsold be az automatikus skálázást: csak a tényleges használatért fizetsz

**Költségfigyelés:**
```bash
# Inspect planned resources (this does not calculate prices)
azd provision --preview

# Monitor actual costs in Azure Portal
az consumption budget list --resource-group <your-rg>
```

---

### ⚙️ 3. fejezet: Konfigurálás és hitelesítés
**Előfeltételek**: Az 1. fejezet elvégzése  
**Időtartam**: 45–60 perc  
**Nehézség**: ⭐⭐

#### Amit megtanulsz
- Környezet konfigurálása és kezelése
- Hitelesítési és biztonsági bevált módszerek
- Erőforrások elnevezése és rendszerezése

#### Tanulási források
- **📖 Konfiguráció**: [Konfigurációs útmutató](docs/chapter-03-configuration/configuration.md) - Környezet beállítása
- **🔐 Biztonság**: [Hitelesítési minták és felügyelt identitás](docs/chapter-03-configuration/authsecurity.md) - Hitelesítési minták
- **📝 Példák**: [Adatbázis-alkalmazás példa](examples/database-app/README.md) - AZD-adatbázispéldák

#### Gyakorlati feladatok
- Több környezet konfigurálása (fejlesztői, tesztelési, éles)
- Felügyelt identitással történő hitelesítés beállítása
- Környezetspecifikus konfigurációk megvalósítása

**💡 A fejezet eredménye**: Több környezet kezelése megfelelő hitelesítéssel és biztonsággal

---

### 🏗️ 4. fejezet: Infrastruktúra kódként és üzembe helyezés
**Előfeltételek**: Az 1–3. fejezet elvégzése  
**Időtartam**: 1–1,5 óra  
**Nehézség**: ⭐⭐⭐

#### Amit megtanulsz
- Speciális üzembehelyezési minták
- Infrastruktúra kódként, Bicep használatával
- Erőforrás-kiépítési stratégiák

#### Tanulási források
- **📖 Üzembe helyezés**: [Üzembehelyezési útmutató](docs/chapter-04-infrastructure/deployment-guide.md) - Teljes munkafolyamatok
- **🏗️ Kiépítés**: [Erőforrások kiépítése](docs/chapter-04-infrastructure/provisioning.md) - Azure-erőforrások kezelése
- **📝 Példák**: [Container App-példa](../../examples/container-app) - Konténeres üzembe helyezések

#### Gyakorlati feladatok
- Egyéni Bicep-sablonok létrehozása
- Többszolgáltatásos alkalmazások üzembe helyezése
- Blue-green üzembehelyezési stratégiák megvalósítása

**💡 A fejezet eredménye**: Összetett, többszolgáltatásos alkalmazások üzembe helyezése egyéni infrastruktúrasablonokkal

---

### 🎯 5. fejezet: Többügynökös MI-megoldások (Haladó)
**Előfeltételek**: Az 1–2. fejezet elvégzése  
**Időtartam**: 2–3 óra  
**Nehézség**: ⭐⭐⭐⭐

#### Amit megtanulsz
- Többügynökös architektúraminták
- Ügynökök vezénylése és összehangolása
- Éles környezetre kész MI-üzembe helyezések

#### Tanulási források
- **🤖 Kiemelt terv**: [Kiskereskedelmi többügynökös megoldás](examples/retail-scenario.md) - Architektúravázlat, nem teljes alkalmazás
- **🛠️ ARM-sablonok**: [ARM-sabloncsomag](../../examples/retail-multiagent-arm-template) - Infrastruktúra-váz; tekintse át az előfeltételeket és a hiányzó alkalmazás-összetevőket
- **📖 Architektúra**: [Többügynökös koordinációs minták](docs/chapter-06-pre-deployment/coordination-patterns.md) - Minták

#### Gyakorlati feladatok
```bash
# Inspect the retail infrastructure scaffold before choosing to deploy it
cd examples/retail-multiagent-arm-template
cat README.md

# After an intentional deployment, inspect infrastructure state
az deployment group show --resource-group <rg-name> --name <deployment-name>
```

**💡 A fejezet eredménye**: A többügynökös tervezés megértése, valamint az infrastruktúra-vázon túl szükséges megvalósítási, ellenőrzési és üzemeltetési feladatok felismerése

---

### 🔍 6. fejezet: Üzembe helyezés előtti ellenőrzés és tervezés
**Előfeltételek**: A 4. fejezet elvégzése  
**Időtartam**: 1 óra  
**Nehézség**: ⭐⭐

#### Amit megtanulsz
- Kapacitástervezés és erőforrás-ellenőrzés
- SKU-kiválasztási stratégiák
- Indítás előtti ellenőrzések és automatizálás

#### Tanulási források
- **📊 Tervezés**: [Kapacitástervezés](docs/chapter-06-pre-deployment/capacity-planning.md) - Erőforrás-ellenőrzés
- **💰 Kiválasztás**: [SKU kiválasztása](docs/chapter-06-pre-deployment/sku-selection.md) - Költséghatékony választások
- **✅ Ellenőrzés**: [Indítás előtti ellenőrzések](docs/chapter-06-pre-deployment/preflight-checks.md) - Automatizált szkriptek

#### Gyakorlati feladatok
- Kapacitás-ellenőrző szkriptek futtatása
- A SKU-k kiválasztásának költségoptimalizálása
- Automatizált üzembe helyezés előtti ellenőrzések megvalósítása

**💡 A fejezet eredménye**: Üzembe helyezések ellenőrzése és optimalizálása a végrehajtás előtt

---

### 🚨 7. fejezet: Hibaelhárítás és hibakeresés
**Előfeltételek**: Bármely üzembehelyezési fejezet elvégzése  
**Időtartam**: 1–1,5 óra  
**Nehézség**: ⭐⭐

#### Amit megtanulsz
- Szisztematikus hibakeresési módszerek
- Gyakori problémák és megoldásaik
- MI-specifikus hibaelhárítás

#### Tanulási források
- **🔧 Gyakori problémák**: [Gyakori problémák](docs/chapter-07-troubleshooting/common-issues.md) - GYIK és megoldások
- **🕵️ Hibakeresés**: [Hibakeresési útmutató](docs/chapter-07-troubleshooting/debugging.md) - Lépésről lépésre követhető stratégiák
- **🤖 MI-problémák**: [MI-specifikus hibaelhárítás](docs/chapter-07-troubleshooting/ai-troubleshooting.md) - MI-szolgáltatási problémák

#### Gyakorlati feladatok
- Üzembehelyezési hibák diagnosztizálása
- Hitelesítési problémák megoldása
- MI-szolgáltatások kapcsolódási problémáinak hibakeresése

**💡 A fejezet eredménye**: Gyakori üzembehelyezési problémák önálló diagnosztizálása és megoldása

---

### 🏢 8. fejezet: Éles környezetre és vállalati használatra szánt minták
**Előfeltételek**: Az 1–4. fejezet elvégzése  
**Időtartam**: 2–3 óra  
**Nehézség**: ⭐⭐⭐⭐

#### Amit megtanulsz
- Éles környezeti üzembehelyezési stratégiák
- Vállalati biztonsági minták
- Monitorozás és költségoptimalizálás

#### Tanulási források
- **🏭 Éles környezet**: [Bevált MI-s gyakorlatok éles környezethez](docs/chapter-08-production/production-ai-practices.md) - Vállalati minták
- **📝 Példák**: [Mikroszolgáltatás-példa](../../examples/microservices) - Összetett architektúrák
- **📊 Monitorozás**: [Application Insights-integráció](docs/chapter-06-pre-deployment/application-insights.md) - Monitorozás

#### Gyakorlati feladatok
- Vállalati biztonsági minták megvalósítása
- Átfogó monitorozás beállítása
- Üzembe helyezés éles környezetben, megfelelő irányítással

**💡 A fejezet eredménye**: Vállalati használatra kész alkalmazások üzembe helyezése teljes körű éles környezeti képességekkel

---

## 🎓 A workshop áttekintése: Gyakorlati tanulási élmény

> **⚠️ A WORKSHOP ÁLLAPOTA: Fejlesztés alatt**  
> A workshop anyagai jelenleg fejlesztés és finomítás alatt állnak. Az alapmodulok működnek, de néhány haladó rész még hiányos. Folyamatosan dolgozunk az összes tartalom elkészítésén. [A haladás nyomon követése →](workshop/README.md)

### Interaktív workshopanyagok
**Átfogó, gyakorlati tanulás böngészőalapú eszközökkel és vezetett feladatokkal**

Workshopanyagaink strukturált, interaktív tanulási élményt nyújtanak, amely kiegészíti a fenti, fejezetekre bontott tananyagot. A workshopot önálló tempójú tanulásra és oktató által vezetett foglalkozásokra egyaránt terveztük.

#### 🛠️ A workshop jellemzői
- **Böngészőalapú felület**: Teljes, MkDocs-alapú workshop keresési, másolási és témaválasztási funkciókkal
- **GitHub Codespaces-integráció**: Fejlesztői környezet beállítása egyetlen kattintással
- **Strukturált tanulási útvonal**: 8 modulból álló, vezetett feladatsor (Összesen 3–4 óra)
- **Fokozatos módszertan**: Bevezetés → Kiválasztás → Ellenőrzés → Felépítés megismerése → Konfigurálás → Testreszabás → Bontás → Összegzés
- **Interaktív DevContainer-környezet**: Előre konfigurált eszközök és függőségek

#### 📚 A workshop moduljainak felépítése
A workshop egy **8 modulból álló, fokozatos módszertant** követ, amely a felfedezéstől az üzembe helyezés mesteri szintű elsajátításáig vezet:

| Modul | Téma | Feladat | Időtartam |
|--------|-------|----------------|----------|
| **0. Bevezetés** | A workshop áttekintése | A tanulási célok, az előfeltételek és a workshop felépítésének megismerése | 15 perc |
| **1. Kiválasztás** | Sablonok felfedezése | AZD-sablonok áttekintése és a megfelelő MI-sablon kiválasztása az adott helyzethez | 20 perc |
| **2. Ellenőrzés** | Üzembe helyezés és ellenőrzés | Telepítse a sablont ezzel: `azd up` és ellenőrizze, hogy az infrastruktúra megfelelően működik-e | 30 perc |
| **3. Felépítés megismerése** | A felépítés megértése | A GitHub Copilot használata a sablon architektúrájának, Bicep-fájljainak és kódszervezésének felfedezéséhez | 30 perc |
| **4. Konfiguráció** | Az azure.yaml részletes megismerése | Sajátítsa el a `azure.yaml` konfigurációt, az életciklus-eseménykezelőket és a környezeti változókat | 30 perc |
| **5. Testreszabás** | Tegye sajátjává | A MI-keresés, a nyomkövetés és az értékelés engedélyezése, valamint testreszabás az adott helyzethez | 45 perc |
| **6. Bontás** | Takarítás | Az erőforrások biztonságos megszüntetése ezzel: `azd down --purge` | 15 perc |
| **7. Összegzés** | Következő lépések | Az elért eredmények és a kulcsfontosságú fogalmak áttekintése, valamint a tanulás folytatása | 15 perc |

**A workshop menete:**
```
Introduction → Selection → Validation → Deconstruction → Configuration → Customization → Teardown → Wrap-up
     ↓            ↓           ↓              ↓               ↓              ↓            ↓           ↓
  Overview    Find the     Deploy &      Explore        Master         Customize     Clean up    Review &
             right        verify        code &        azure.yaml      for your      resources   next steps
             template                   structure                     scenario
```

#### 🚀 Első lépések a workshopban
```bash
# Option 1: GitHub Codespaces (Recommended)
# Click "Code" → "Create codespace on main" in the repository

# Option 2: Local Development
git clone https://github.com/microsoft/azd-for-beginners.git
cd azd-for-beginners/workshop
# Follow the setup instructions in workshop/README.md
```

#### 🎯 A workshop tanulási eredményei
A workshop elvégzésével a résztvevők képesek lesznek:
- **Éles környezetre kész MI-alkalmazások üzembe helyezésére**: AZD használatára a Microsoft Foundry szolgáltatásaival
- **Többügynökös architektúrák mesteri szintű elsajátítására**: Összehangolt MI-ügynökmegoldások megvalósítására
- **Bevált biztonsági gyakorlatok alkalmazására**: Hitelesítés és hozzáférés-vezérlés konfigurálására
- **Skálázhatóság optimalizálására**: Költséghatékony, nagy teljesítményű üzembe helyezések tervezésére
- **Üzembe helyezések hibaelhárítására**: Gyakori problémák önálló megoldására

#### 📖 Workshop-források
- **🎥 Interaktív útmutató**: [Workshopanyagok](workshop/README.md) - Böngészőalapú tanulási környezet
- **📋 Útmutató modulonként**:
  - [0. Bevezetés](workshop/docs/instructions/0-Introduction.md) - A workshop áttekintése és céljai
  - [1. Kiválasztás](workshop/docs/instructions/1-Select-AI-Template.md) - MI-sablonok keresése és kiválasztása
  - [2. Ellenőrzés](workshop/docs/instructions/2-Validate-AI-Template.md) - Sablonok üzembe helyezése és ellenőrzése
  - [3. Felépítés megismerése](workshop/docs/instructions/3-Deconstruct-AI-Template.md) - A sablonarchitektúra felfedezése
  - [4. Konfiguráció](workshop/docs/instructions/4-Configure-AI-Template.md) - Az azure.yaml elsajátítása
  - [5. Testreszabás](workshop/docs/instructions/5-Customize-AI-Template.md) - Testreszabás az adott helyzethez
  - [6. Bontás](workshop/docs/instructions/6-Teardown-Infrastructure.md) - Erőforrások eltávolítása
  - [7. Összegzés](workshop/docs/instructions/7-Wrap-up.md) - Áttekintés és következő lépések
- **🛠️ MI-workshop labor**: [MI-workshop labor](docs/chapter-02-ai-development/ai-workshop-lab.md) - MI-központú feladatok
- **💡 Gyors kezdés**: [A workshop beállítási útmutatója](workshop/README.md#browser-based-guide) - Környezet konfigurálása

**Ideális**: Vállalati képzésekhez, egyetemi kurzusokhoz, önálló tempójú tanuláshoz és fejlesztői intenzív képzésekhez.

---

## 📖 Részletes áttekintés: AZD-képességek

Az alapokon túl az AZD hatékony funkciókat kínál éles környezeti üzembe helyezésekhez:

- **Sablonalapú üzembe helyezések** - Előre elkészített sablonok használata gyakori alkalmazásmintákhoz
- **Infrastruktúra kódként** - Azure-erőforrások kezelése Bicep vagy Terraform használatával  
- **Integrált munkafolyamatok** - Alkalmazások kiépítése, üzembe helyezése és monitorozása zökkenőmentesen
- **Fejlesztőbarát** - A fejlesztői hatékonyság és élmény optimalizálása

### **AZD + Microsoft Foundry: Ideális MI-üzembe helyezésekhez**

**Miért az AZD az MI-megoldásokhoz??** Az AZD választ ad az MI-fejlesztők legfontosabb kihívásaira:

- **MI-re kész sablonok** - Előre konfigurált sablonok a Microsoft Foundry Models, az Azure AI Services és az ML-munkaterhelések számára
- **Biztonságos MI-üzembe helyezések** - Beépített biztonsági minták MI-szolgáltatásokhoz, API-kulcsokhoz és modell-végpontokhoz  
- **Éles környezeti MI-minták** - Bevált gyakorlatok skálázható, költséghatékony MI-alkalmazások üzembe helyezéséhez
- **Teljes körű MI-munkafolyamatok** - A modellfejlesztéstől az éles üzembe helyezésig, megfelelő monitorozással
- **Költségoptimalizálás** - Intelligens erőforrás-elosztási és skálázási stratégiák MI-munkaterhelésekhez
- **Microsoft Foundry-integráció** - Zökkenőmentes kapcsolódás a Microsoft Foundry modellkatalógusához és végpontjaihoz

---

## 🎯 Sablonok és példák gyűjteménye

### Kiemelt sablonok: Microsoft Foundry
**Ezzel kezdje, ha MI-alkalmazásokat helyez üzembe!**

> **Megjegyzés:** Ezek a sablonok különféle MI-mintákat mutatnak be. Némelyik külső Azure Samples-minta, mások helyi megvalósítások.

| Sablon | Fejezet | Nehézség | Szolgáltatások | Típus |
|----------|---------|------------|----------|------|
| [**Kezdje el a beszélgetést MI-vel**](https://github.com/Azure-Samples/get-started-with-ai-chat) | 2. fejezet | ⭐⭐ | AzureOpenAI + Azure AI Model Inference API + Azure AI Search + Azure Container Apps + Application Insights | Külső |
| [**Kezdje el az MI-ügynökök használatát**](https://github.com/Azure-Samples/get-started-with-ai-agents) | 2. fejezet | ⭐⭐ | Foundry Agents + AzureOpenAI + Azure AI Search + Azure Container Apps + Application Insights| Külső |
| [**Azure Search + OpenAI-demó**](https://github.com/Azure-Samples/azure-search-openai-demo) | 2. fejezet | ⭐⭐ | Azure OpenAI + Azure AI Search + Container Apps (alapértelmezett) + Storage | Külső |
| [**OpenAI Chat App – gyorsindítás**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | 2. fejezet | ⭐ | AzureOpenAI + Container Apps + Application Insights | Külső |
| [**Agent OpenAI Python Prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | 5. fejezet | ⭐⭐⭐ | AzureOpenAI + Azure Functions + Prompty | Külső |
| [**Contoso Chat RAG**](https://github.com/Azure-Samples/contoso-chat) | 8. fejezet | ⭐⭐⭐⭐ | AzureOpenAI + AI Search + Cosmos DB + Container Apps | Külső |
| [**Kiskereskedelmi többügynökös megoldás**](examples/retail-scenario.md) | 5. fejezet | ⭐⭐⭐⭐ | Javasolt architektúra és infrastruktúra-váz; az alkalmazást külön meg kell valósítani | **Helyi tervrajz** |

### Kiemelt tartalom: Teljes tanulási forgatókönyvek
**Fejezetekhez rendelt tanulási sablonok; ellenőrizze az egyes upstream projektek állapotát**

A `todo-nodejs-mongo`, `todo-csharp-sql`, `todo-csharp-sql-swa-func`,
`todo-python-mongo-swa-func`, valamint a `contoso-chat` tárolókat **archiválták**
a 2026. december 10-i ellenőrzéskor. Az alábbi hivatkozások korábbi hivatkozások,
nem pedig karbantartott üzembehelyezési ajánlások. Használja a
[helyi alkalmazásokat](examples/README.md) vagy egy aktív sablont, amelynek előfeltételeit
ellenőrizte. Az itt felsorolt külső sablonok egyike sincs éles használatra tanúsítva.

| Sablon | Tanulási fejezet | Nehézség | Fő tanulság |
|----------|------------------|------------|--------------|
| [**openai-chat-app-quickstart**](https://github.com/Azure-Samples/openai-chat-app-quickstart) | 2. fejezet | ⭐ | Alapvető AI-telepítési minták |
| [**azure-search-openai-demo**](https://github.com/Azure-Samples/azure-search-openai-demo) | 2. fejezet | ⭐⭐ | RAG-megvalósítás az Azure AI Search használatával |
| [**get-started-with-ai-agents**](https://github.com/Azure-Samples/get-started-with-ai-agents) | 2. fejezet | ⭐⭐ | Ügynökalapú csevegés és az adott mintához tartozó kiértékelési tesztek |
| [**agent-openai-python-prompty**](https://github.com/Azure-Samples/agent-openai-python-prompty) | 5. fejezet | ⭐⭐⭐ | Ügynökkeretrendszer és függvényhívás |
| [**contoso-chat**](https://github.com/Azure-Samples/contoso-chat) | 8. fejezet | ⭐⭐⭐ | Vállalati AI-orkesztráció |
| [**retail-multi-agent-solution**](examples/retail-scenario.md) | 5. fejezet | ⭐⭐⭐⭐ | Többügynökös architektúra ügyfél- és készletügynökökkel |

### Példaalapú tanulás típusa

> **📌 Helyi és külső példák:**  
> **Helyi példák** (ebben a tárházban) = Az implementáció állapotáról és az előfeltételekről a példa README-fájljában tájékozódhat
> **Külső példák** (Azure-minták) = Klónozás a hivatkozott tárházakból

#### Helyi példák (Azonnal használható)
- [**Kiskereskedelmi többügynökös megoldás**](examples/retail-scenario.md) - Architektúravázlat ARM-infrastruktúra-sablonnal
  - Javasolt ügyfél- és készletügynök-szerepkörök
  - A monitorozást, a kiértékelést és az alkalmazáskódot implementálni és ellenőrizni kell
  - Az erőforrások kiépítése önmagában nem hoz létre működő kiskereskedelmi alkalmazást

#### Helyi példák – konténeralkalmazások (2–5. fejezet)
**Átfogó konténertelepítési példák ebben a tárházban:**
- [**Container App-példák**](examples/container-app/README.md) - Teljes útmutató a konténeres telepítésekhez
  - [Egyszerű Flask API](../../examples/container-app/simple-flask-api) - Alapvető REST API nullára skálázással
  - [Mikroszolgáltatás-architektúra](../../examples/container-app/microservices) - Két szolgáltatásból álló tanulási példa; az éles környezetre való felkészítés további munkát igényel
  - Gyors kezdési, éles és haladó telepítési minták
  - Monitorozási, biztonsági és költségoptimalizálási útmutató

#### Külső példák – egyszerű alkalmazások (1–2. fejezet)
**Korábbi referenciák és egy aktív konténeres példa (Használat előtt ellenőrizze az állapotot):**
- [Egyszerű webalkalmazás – Node.js + MongoDB](https://github.com/Azure-Samples/todo-nodejs-mongo) - Alapvető telepítési minták
- [Statikus webhely – React SPA](https://github.com/Azure-Samples/todo-csharp-sql-swa-func) - Statikus tartalmak telepítése
- [Container App – Python Flask](https://github.com/Azure-Samples/container-apps-store-api-microservice) - REST API telepítése

#### Külső példák – adatbázis-integráció (3–4. fejezet)  
- [Adatbázis-alkalmazás – C# + SQL](https://github.com/Azure-Samples/todo-csharp-sql) - Adatbázis-kapcsolati minták
- [Functions + Cosmos DB](https://github.com/Azure-Samples/todo-python-mongo-swa-func) - Kiszolgáló nélküli adatfolyamat

#### Külső példák – haladó minták (4–8. fejezet)
- [Java-mikroszolgáltatások](https://github.com/Azure-Samples/java-microservices-aca-lab) - Többszolgáltatásos architektúrák
- [Container Apps Jobs](https://github.com/Azure-Samples/container-apps-jobs) - Háttérfeldolgozás  
- [Vállalati ML-folyamat](https://github.com/Azure/mlops-v2) - MLOps-referenciaminták; nem használatra kész AZD-sablon

### Külső sablongyűjtemények
- [**Hivatalos AZD-sablontár**](https://azure.github.io/awesome-azd/) - Hivatalos és közösségi sablonok válogatott gyűjteménye
- [**Azure Developer CLI-sablonok**](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-templates) - Microsoft Learn-sablondokumentáció
- [**Példák könyvtára**](examples/README.md) - Helyi tanulási példák részletes magyarázatokkal

---

## 📚 Tanulási források és hivatkozások

### Gyorsreferenciák
- [**Parancsok rövid áttekintése**](resources/cheat-sheet.md) - Alapvető azd-parancsok fejezetek szerint rendezve
- [**Szójegyzék**](resources/glossary.md) - Azure- és azd-szakkifejezések  
- [**GYIK**](resources/faq.md) - Gyakori kérdések tanulási fejezetek szerint rendezve
- [**Tanulási útmutató**](resources/study-guide.md) - Átfogó gyakorlófeladatok

### Gyakorlati műhelyek
- [**AI Workshop Lab**](docs/chapter-02-ai-development/ai-workshop-lab.md) - Tegye AI-megoldásait AZD-vel telepíthetővé (2–3 óra)
- [**Interaktív műhely**](workshop/README.md) - 8 modulból álló, irányított gyakorlatok MkDocs és GitHub Codespaces használatával
  - A következő lépéseket követi: Bevezetés → Kiválasztás → Ellenőrzés → Elemzés → Konfigurálás → Testreszabás → Lebontás → Összegzés

### Külső tanulási források
- [Azure Developer CLI dokumentáció](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure díjkalkulátor](https://azure.microsoft.com/pricing/calculator/)
- [Azure állapot](https://status.azure.com/)

### AI-ügynökkészségek a szerkesztőhöz
- [**Microsoft Azure-készségek a skills.sh oldalon**](https://skills.sh/microsoft/github-copilot-for-azure) - 37 nyílt ügynökkészség az Azure AI, a Foundry, a telepítés, a diagnosztika, a költségoptimalizálás és más területek számára. Telepítse őket a GitHub Copilotba, a Cursorba, a Claude Code-ba vagy bármely támogatott ügynökbe:
  ```bash
  npx skills add microsoft/github-copilot-for-azure
  ```

---

## 🔧 Gyors hibaelhárítási útmutató

**Gyakori kezdőproblémák és azonnali megoldásaik:**

<details>
<summary><strong>❌ „azd: command not found”</strong></summary>

```bash
# Install AZD first
# Windows (PowerShell):
winget install microsoft.azd

# macOS:
brew tap azure/azd && brew install azd

# Linux:
curl -fsSL https://aka.ms/install-azd.sh | bash

# Verify installation
azd version
```
</details>

<details>
<summary><strong>❌ „No subscription found” vagy „Subscription not set”</strong></summary>

```bash
# List available subscriptions
az account list --output table

# Set default subscription
az account set --subscription "<subscription-id-or-name>"

# Set for AZD environment
azd env set AZURE_SUBSCRIPTION_ID "<subscription-id>"

# Verify
az account show
```
</details>

<details>
<summary><strong>❌ „InsufficientQuota” vagy „Quota exceeded”</strong></summary>

```bash
# Try different Azure region
azd env set AZURE_LOCATION "westus2"
azd up

# Or use smaller SKUs in development
# Edit infra/main.parameters.json:
{
  "sku": "B1"  // Instead of "P1V2"
}
```
</details>

<details>
<summary><strong>❌ Az „azd up” félúton meghiúsul</strong></summary>

```bash
# Option 1: Inspect the error and retry after correcting its cause
azd show
azd up --debug

# Option 2: Just fix infrastructure
azd provision

# Option 3: Check detailed status
azd show

# Option 4: Check logs in Azure Monitor
azd monitor --logs
```
</details>

<details>
<summary><strong>❌ „Authentication failed” vagy „Token expired”</strong></summary>

```bash
# Re-authenticate for AZD
azd auth logout
azd auth login

# Optional: refresh Azure CLI too if you are running az commands
az logout
az login

# Verify authentication
az account show
```
</details>

<details>
<summary><strong>❌ „Resource already exists” vagy névütközések</strong></summary>

```bash
# Inspect the conflicting resource before changing or deleting anything.
# For an isolated new deployment, create a separate environment:
azd env new dev-v2
azd up
```
</details>

<details>
<summary><strong>❌ A sablon telepítése túl sokáig tart</strong></summary>

**Szokásos várakozási idők:**
- Egyszerű webalkalmazás: 5–10 perc
- Adatbázissal rendelkező alkalmazás: 10–15 perc
- AI-alkalmazások: 15–25 perc (Az OpenAI kiépítése lassú)

```bash
# Check progress
azd show

# If stuck >30 minutes, check Azure Portal:
azd monitor --overview
# Look for failed deployments
```
</details>

<details>
<summary><strong>❌ „Permission denied” vagy „Forbidden”</strong></summary>

```bash
# Check your Azure role
az role assignment list --assignee $(az account show --query user.name -o tsv)

# You need at least "Contributor" role
# Ask your Azure admin to grant:
# - Contributor (for resources)
# - User Access Administrator (for role assignments)
```
</details>

<details>
<summary><strong>❌ Nem található a telepített alkalmazás URL-címe</strong></summary>

```bash
# Show all service endpoints
azd show

# Or open Azure Portal
azd monitor

# Check specific service
azd env get-values
# Look for *_URL variables
```
</details>

### 📚 Részletes hibaelhárítási források

- **Gyakori problémák útmutatója:** [Részletes megoldások](docs/chapter-07-troubleshooting/common-issues.md)
- **AI-specifikus problémák:** [AI-hibaelhárítás](docs/chapter-07-troubleshooting/ai-troubleshooting.md)
- **Hibakeresési útmutató:** [Hibakeresés lépésről lépésre](docs/chapter-07-troubleshooting/debugging.md)
- **Segítség kérése:** [Azure Discord](https://discord.gg/microsoft-azure) #azure-developer-cli

---

## 🎓 A kurzus elvégzése és tanúsítvány

### Haladás nyomon követése
Kövesse nyomon a tanulási előrehaladását az egyes fejezeteken keresztül:

- [ ] **1. fejezet**: Alapok és gyors kezdés ✅
- [ ] **2. fejezet**: AI-központú fejlesztés ✅  
- [ ] **3. fejezet**: Konfiguráció és hitelesítés ✅
- [ ] **4. fejezet**: Infrastruktúra kódként és telepítés ✅
- [ ] **5. fejezet**: Többügynökös AI-megoldások ✅
- [ ] **6. fejezet**: Telepítés előtti ellenőrzés és tervezés ✅
- [ ] **7. fejezet**: Hibaelhárítás és hibakeresés ✅
- [ ] **8. fejezet**: Éles és vállalati minták ✅

### A tanulás ellenőrzése
Az egyes fejezetek elvégzése után ellenőrizze a tudását a következőkkel:
1. **Gyakorlati feladat**: Végezze el a fejezet gyakorlati telepítési feladatát
2. **Tudásfelmérés**: Tekintse át a fejezethez tartozó GYIK részt
3. **Közösségi beszélgetés**: Ossza meg tapasztalatait az Azure Discordon
4. **Következő fejezet**: Lépjen a következő összetettségi szintre

### A kurzus elvégzésének előnyei
Az összes fejezet elvégzésével a következőkre tesz szert:
- **Éles környezetben szerzett tapasztalat**: Valódi AI-alkalmazásokat telepített az Azure-ba
- **Szakmai készségek**: Vállalati használatra kész telepítési képességek  
- **Közösségi elismerés**: Az Azure-fejlesztői közösség aktív tagja
- **Karrierépítés**: Keresett AZD- és AI-telepítési szakértelem

---

## 🤝 Közösség és támogatás

### Segítség és támogatás kérése
- **Technikai problémák**: [Hibák bejelentése és funkciók kérése](https://github.com/microsoft/azd-for-beginners/issues)
- **Tanulással kapcsolatos kérdések**: [Microsoft Azure Discord-közösség](https://discord.gg/microsoft-azure) és [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **AI-specifikus segítség**: Csatlakozzon a következőhöz: [![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)
- **Dokumentáció**: [Az Azure Developer CLI hivatalos dokumentációja](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)

### Közösségi tapasztalatok a Microsoft Foundry Discordon

**A közösség által megvitatott témák:**
- Többszolgáltatásos telepítések, hitelesítő adatok kezelése és éles környezetre való felkészülés
- AI-specifikus sablonok, hibaelhárítási útmutatók és ajánlott eljárások

**Csatlakozzon közösségünkhöz, hogy:**
- Megoszthassa az AZD-vel és az AI-val kapcsolatos tapasztalatait, és segítséget kaphasson
- Korai hozzáférést kaphasson az új AI-sablonok előzetes verzióihoz
- Hozzájárulhasson az AI-telepítések ajánlott eljárásaihoz
- Befolyásolhassa a jövőbeli AI- és AZD-funkciók fejlesztését

### Közreműködés a kurzusban
Örömmel fogadjuk a közreműködéseket! Kérjük, olvassa el a [Közreműködési útmutatót](CONTRIBUTING.md) a következőkkel kapcsolatos részletekért:
- **Tartalom fejlesztése**: Meglévő fejezetek és példák továbbfejlesztése
- **Új példák**: Valós helyzetek és sablonok hozzáadása  
- **Fordítás**: Segítség a többnyelvű támogatás fenntartásában
- **Hibajelentések**: A pontosság és az érthetőség javítása
- **Közösségi irányelvek**: A befogadó közösségi irányelveink betartása

---

## 📄 Kurzusinformációk

### Licenc
A projekt az MIT License licenc hatálya alá tartozik – további részletekért lásd a [LICENSE](../../LICENSE) fájlt.

### Kapcsolódó Microsoft-tanulási források

Csapatunk további átfogó tanfolyamokat is készít:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j kezdőknek](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js kezdőknek](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain kezdőknek](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Ügynökök
[![AZD kezdőknek](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI kezdőknek](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP kezdőknek](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI-ügynökök kezdőknek](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Generatív AI-sorozat
[![Generatív AI kezdőknek](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generatív AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generatív AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generatív AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Alapvető tanulási anyagok
[![Gépi tanulás kezdőknek](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Adattudomány kezdőknek](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI kezdőknek](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Kiberbiztonság kezdőknek](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Webfejlesztés kezdőknek](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT kezdőknek](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![XR-fejlesztés kezdőknek](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot-sorozat
[![Copilot az AI-val támogatott páros programozáshoz](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot-kaland](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

## 🗺️ Kurzusnavigáció

**🚀 Készen állsz a tanulás megkezdésére?**

**Kezdők**: Kezdd ezzel [1. fejezet: Alapok és gyors kezdés](#-chapter-1-foundation--quick-start)  
**AI-fejlesztők**: Ugorj ide [2. fejezet: AI-központú fejlesztés](#-chapter-2-ai-first-development-recommended-for-ai-developers)  
**Tapasztalt fejlesztők**: Kezdd ezzel [3. fejezet: Konfiguráció és hitelesítés](#️-chapter-3-configuration--authentication)

**Következő lépések**: [Kezdd az 1. fejezettel – az AZD alapjai](docs/chapter-01-foundation/azd-basics.md) →

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->