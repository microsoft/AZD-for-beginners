# Gyakran ismételt kérdések (GYIK)

**Segítség fejezetenként**
- **📚 A kurzus kezdőlapja**: [AZD kezdőknek](../README.md)
- **🚆 Telepítési problémák**: [1. fejezet: Telepítés és beállítás](../docs/chapter-01-foundation/installation.md)
- **🤖 Kérdések a mesterséges intelligenciáról**: [2. fejezet: MI-központú fejlesztés](../docs/chapter-02-ai-development/microsoft-foundry-integration.md)
- **🔧 Hibaelhárítás**: [7. fejezet: Hibaelhárítás és hibakeresés](../docs/chapter-07-troubleshooting/common-issues.md)

## Bevezetés

Ez az átfogó GYIK választ ad az Azure Developer CLI-vel (azd) és az Azure-beli üzembe helyezésekkel kapcsolatos leggyakoribb kérdésekre. Találjon gyors megoldást a gyakori problémákra, ismerje meg a bevált módszereket, és tájékozódjon az azd fogalmairól és munkafolyamatairól.

## Tanulási célok

A GYIK áttekintésével a következőkre lesz képes:
- Gyors válaszokat találni az Azure Developer CLI-vel kapcsolatos gyakori kérdésekre és problémákra
- Gyakorlati kérdések és válaszok segítségével megérteni a legfontosabb fogalmakat és terminológiát
- Hibaelhárítási megoldásokat elérni a gyakori problémákhoz és hibajelenségekhez
- Optimalizálási kérdéseken keresztül megismerni a bevált módszereket
- Szakértői szintű kérdések révén felfedezni a speciális funkciókat és lehetőségeket
- Hatékonyan tájékozódni a költségekkel, a biztonsággal és az üzembe helyezési stratégiákkal kapcsolatos útmutatásban

## Tanulási eredmények

Ha rendszeresen használja ezt a GYIK-et, képes lesz:
- A mellékelt megoldások segítségével önállóan megoldani a gyakori Azure Developer CLI-problémákat
- Megalapozott döntéseket hozni az üzembe helyezési stratégiákról és konfigurációkról
- Megérteni az azd és más Azure-eszközök, illetve -szolgáltatások kapcsolatát
- A közösségi tapasztalatok és szakértői ajánlások alapján alkalmazni a bevált módszereket
- Hatékonyan elhárítani a hitelesítési, üzembe helyezési és konfigurációs problémákat
- A GYIK meglátásai és ajánlásai alapján optimalizálni a költségeket és a teljesítményt

## Tartalomjegyzék

- [Első lépések](#getting-started)
- [Hitelesítés és hozzáférés](#authentication--access)
- [Sablonok és projektek](#templates--projects)
- [Üzembe helyezés és infrastruktúra](#deployment--infrastructure)
- [Konfiguráció és környezetek](#configuration--environments)
- [Hibaelhárítás](#troubleshooting)
- [Költségek és számlázás](#cost--billing)
- [Bevált módszerek](#best-practices)
- [Speciális témakörök](#advanced-topics)

---

## Első lépések

### K: Mi az Azure Developer CLI (azd)?
**V**: Az Azure Developer CLI (azd) fejlesztőközpontú parancssori eszköz, amely felgyorsítja az alkalmazás helyi fejlesztői környezetből az Azure-ba történő eljuttatását. Sablonokon keresztül bevált módszereket biztosít, és segíti az üzembe helyezés teljes életciklusát.

### K: Miben különbözik az azd az Azure CLI-től?
**V**: 
- **Azure CLI**: Általános célú eszköz az Azure-erőforrások kezeléséhez
- **azd**: Fejlesztőközpontú eszköz az alkalmazások üzembe helyezési munkafolyamataihoz
- Az azd saját hitelesítési és üzembe helyezési munkafolyamattal rendelkezik; az Azure CLI különálló, kiegészítő eszköz
- Az azd sablonokat, környezetkezelést és üzembehelyezés-automatizálást kínál

### K: Szükségem van telepített Azure CLI-re az azd használatához?
**V**: Az AZD alapvető munkafolyamatához nem. Hitelesítsen a következővel: `azd auth login`. Az Azure CLI-t külön telepítse, ha egy sablonhook vagy egy gyakorlat kifejezetten futtat `az` parancsokat.

### K: Milyen programozási nyelveket támogat az azd?
**V**: Az azd nyelvfüggetlen. A következőkkel működik:
- Node.js/JavaScript/TypeScript
- Python
- .NET/C#
- Java
- Go
- PHP
- Statikus webhelyek
- Konténeres alkalmazások

### K: Használhatom az azd-t meglévő projektekkel?
**V**: Igen! A következő lehetőségek közül választhat:
1. Használja a következőt: `azd init` az azd-konfiguráció hozzáadásához meglévő projektekhez
2. Alakítsa át a meglévő projekteket az azd-sablonok struktúrájához
3. Hozzon létre egyéni sablonokat a meglévő architektúrája alapján

### K: Mi változott a Foundry-bővítmény általános elérhetőségével?
**V**: A `microsoft.foundry` csomag 1.0-s verzióra lépett, és 2026. november 5-én általánosan elérhetővé vált. AZD 1.37.0 vagy újabb verzió esetén használja a következőt: `azd ext install microsoft.foundry` hét alapvető bővítmény telepítéséhez az ügynökökhöz, kapcsolatokhoz, az Inspectorhoz, projektekhez, rutinokhoz, készségekhez és eszköztárakhoz. Ez nem új parancsnévtér, az összetevői pedig egymástól független verziózást használnak. Az értékelések, adatkészletek, finomhangolás és egyéni modellek külön telepítendők; a választható előzetes verziójú funkciók nem válnak általánosan elérhetővé attól, hogy a csomag igen.

A [hosztolt ügynök bemutatója](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#hosted-agent-walkthrough-ga) a Python 3.13-as vagy újabb verzióját és az uv aktuális verzióját használja. `azd ai agent run` helyben nyitja meg az Agent Inspectort, a modellhívások azonban továbbra is az Azure-t használják, és díjkötelesek. A kódmód `azd deploy` feltölti a forráskódot távoli fordítás céljából, így nincs szükség helyi konténerfordításra.

### K: A `azd down` eltávolít egy hosztolt ügynököt egy meglévő Foundry-projektből?
**V**: A hosztolt ügynök rövid útmutatójában ismertetett, meglévő projektet újrahasznosító esetben nem: a projektet, a hosztolt ügynököt és az egyéb erőforrásokat érintetlenül hagyja. A nem kívánt erőforrásokat külön távolítsa el, a megosztott erőforrások törlése nélkül. Ha a környezet új Foundry-projektet hozott létre, `azd down` törli annak erőforráscsoportját és az abban lévő összes elemet. Jóváhagyás előtt tekintse át a [tisztítási útmutatót](../docs/chapter-02-ai-development/microsoft-foundry-integration.md#7-clean-up-deliberately) és a törlési megerősítő üzeneteket.

---

## Hitelesítés és hozzáférés

### K: Hogyan hitelesíthetek az Azure-ba az azd használatával?
**V**: Használja a következőt: `azd auth login` amely megnyit egy böngészőablakot az Azure-hitelesítéshez. CI/CD-forgatókönyvekben használjon szolgáltatásneveket vagy felügyelt identitásokat.

### K: Használhatom az azd-t több Azure-előfizetéssel?
**V**: Igen. Használja a következőt: `azd env set AZURE_SUBSCRIPTION_ID <subscription-id>` annak megadásához, hogy az egyes környezetek melyik előfizetést használják.

### K: Milyen engedélyekre van szükségem az azd-vel történő üzembe helyezéshez?
**V**: Általában a következőkre van szükség:
- **Közreműködő** szerepkör az erőforráscsoporton vagy az előfizetésen
- **Felhasználói hozzáférés rendszergazdája** szerepkör, ha szerepkör-hozzárendelést igénylő erőforrásokat helyez üzembe
- A szükséges konkrét engedélyek a sablontól és az üzembe helyezendő erőforrásoktól függnek

### K: Használhatom az azd-t CI/CD-folyamatokban?
**V**: Természetesen! Az azd-t CI/CD-integrációra tervezték. Hitelesítéshez használjon szolgáltatásneveket, a konfigurációhoz pedig állítson be környezeti változókat.

### K: Hogyan kezelhetem a hitelesítést a GitHub Actionsben?
**V**: Elsőként a munkaterhelés-identitások összevonását (OIDC)részesítse előnyben, a következővel konfigurálva: `azd pipeline config`. A létrehozott munkafolyamat telepíti az AZD-t, és közvetlenül összevont identitással hitelesíti az AZD-t. Egy `azure/login` lépés önmagában nem jelentkezik be az AZD-be. Meglévő feladaton belüli bejelentkezési lépés:
```yaml
permissions:
  contents: read
  id-token: write
steps:
  - uses: actions/checkout@v7
  - uses: Azure/setup-azd@v2
  - run: >-
      azd auth login
      --client-id "${{ vars.AZURE_CLIENT_ID }}"
      --tenant-id "${{ vars.AZURE_TENANT_ID }}"
      --federated-credential-provider github
```

A bejelentkezés után végezze el a kiépítést vagy az üzembe helyezést, a kívánt AZD-környezettel, előfizetéssel és hellyel konfigurálva. Az identitás összevont hitelesítő adatainak megbízhatónak kell tekinteniük a munkafolyamat tárházát/vagy a GitHub-környezetet, Azure-szerepköreinek pedig engedélyezniük kell a kért műveleteket.

---

## Sablonok és projektek

### K: Hol találhatok azd-sablonokat?
**V**: 
- Hivatalos és közösségi sablonok: [Awesome AZD](https://azure.github.io/awesome-azd/)
- Közösségi sablonok: keressen rá a GitHubon erre: „azd-template”
- Használja a következőt: `azd template list` az elérhető sablonok böngészéséhez

### K: Hogyan hozhatok létre egyéni sablont?
**V**: 
1. Induljon ki egy meglévő sablon struktúrájából
2. Módosítsa a következőt: `azure.yaml`, az infrastruktúrafájlokat és az alkalmazáskódot
3. Alaposan tesztelje a következővel: `azd up`
4. Tegye közzé a GitHubon megfelelő címkékkel

### K: Használhatom az azd-t sablon nélkül?
**V**: Igen, használja a következőt: `azd init` meglévő projektben a szükséges konfigurációs fájlok létrehozásához. Kézzel kell konfigurálnia a következőt: `azure.yaml` és az infrastruktúrafájlokat.

### K: Mi a különbség a hivatalos és a közösségi sablonok között?
**V**: 
- **Hivatalos sablonok**: A Microsoft tartja karban őket, rendszeresen frissülnek, dokumentációjuk átfogó
- **Közösségi sablonok**: Fejlesztők készítik őket; speciális felhasználási területeik lehetnek, minőségük és karbantartásuk változó

### K: Hogyan frissíthetek egy sablont a projektemben?
**V**: A sablonok nem frissülnek automatikusan. A következőket teheti:
1. Hasonlítsa össze kézzel a forrássablon változásait, és olvassza be azokat
2. Kezdje elölről a következővel: `azd init` a frissített sablon használatával
3. Válogassa be a frissített sablonok egyes fejlesztéseit

---

## Üzembe helyezés és infrastruktúra

### K: Milyen Azure-szolgáltatásokat helyezhet üzembe az azd?
**V**: Az azd bármilyen Azure-szolgáltatást üzembe tud helyezni Bicep/vagy ARM-sablonok használatával, többek között a következőket:
- App Services, Container Apps, Functions
- Adatbázisok (SQL, PostgreSQL, Cosmos DB)
- Tárolás, Key Vault, Application Insights
- Hálózati, biztonsági és monitorozási erőforrások

### K: Üzembe helyezhetek több régióban?
**V**: Igen, konfiguráljon több régiót a Bicep-sablonokban, és állítsa be megfelelően a hely paraméterét az egyes környezetekhez.

### K: Hogyan kezelhetem az adatbázisséma-migrációkat?
**V**: Használjon üzembehelyezési hookokat a következőben: `azure.yaml`:
```yaml
hooks:
  postdeploy:
    posix:
      run: ./scripts/migrate-database.sh
    windows:
      run: ./scripts/migrate-database.ps1
```

### K: Üzembe helyezhetek csak infrastruktúrát alkalmazások nélkül?
**V**: Igen, használja a következőt: `azd provision` a sablonokban meghatározott infrastruktúra-összetevők önálló üzembe helyezéséhez.

### K: Hogyan helyezhetek üzembe meglévő Azure-erőforrásokba?
**V**: Igen, ha a sablon támogatja. Hivatkozzon meglévő erőforrásokra a Bicep `existing` deklarációival vagy a sablon dokumentált, meglévő erőforrásokra vonatkozó paramétereivel, és rendelje az alkalmazásszolgáltatásokat a megfelelő célokhoz. Ez nem veszi át a tulajdonjogot, és nem hozza létre automatikusan a hiányzó engedélyeket. Üzembe helyezés előtt tekintse át a sablont.

### K: Használhatok Bicep helyett Terrraformot?
**V**: Igen. Az AZD a Bicep mellett a Terrraformot is támogatja. Válasszon Terraform-alapú sablont, vagy konfigurálja a következőt: `infra.provider: terraform` a `azure.yaml`megfelelő Terraform-fájlokkal és az állapot/háttérkonfigurációjával. Lásd a [Terraform-munkafolyamatot](https://learn.microsoft.com/azure/developer/azure-developer-cli/use-terraform-for-azd).

---

## Konfiguráció és környezetek

### K: Hogyan kezelhetem a különböző környezeteket (fejlesztés, előkészítés, éles)?
**V**: Hozzon létre különálló környezeteket a következővel: `azd env new <environment-name>` és konfiguráljon mindegyikhez eltérő beállításokat:
```bash
azd env new development
azd env new staging  
azd env new production
```

### K: Hol tárolódnak a környezetkonfigurációk?
**V**: A projektkönyvtáron belüli `.azure` mappában. Minden környezet saját mappával és konfigurációs fájlokkal rendelkezik.

### K: Hogyan állíthatok be környezetspecifikus konfigurációt?
**V**: Környezeti változók beállításához használja a következőt: `azd env set` K: Megoszthatom a környezetkonfigurációkat a csapattagokkal?
```bash
azd env set AZURE_LOCATION eastus
azd env set DATABASE_TIER Basic
```

### V
**A**: mappa bizalmas információkat tartalmaz, ezért nem szabad verziókezelésbe beküldeni. Ehelyett: `.azure` Dokumentálja a szükséges környezeti változókat
1. Használjon üzembehelyezési szkripteket a környezetek beállításához
2. Használja az Azure Key Vaultot a bizalmas konfiguráció tárolására
3. K: Hogyan bírálhatom felül a sablon alapértelmezett értékeit?

### V
**Állítson be a sablonparamétereknek megfelelő környezeti változókat:**: Csak a sablon által felhasznált változók befolyásolják az üzembe helyezést.
```bash
azd env set AZURE_LOCATION westus2
azd env set SKU_NAME "B1"
```

A fenti példa egyéni bemenet, nem általános AZD-beállítás. `SKU_NAME` Hibaelhárítás

---

## K: Miért nem működik a

### ? `azd up` V
**Gyakori okok:**: Hitelesítési problémák
1. **Futtassa a következőt:**: Nincs elegendő engedély `azd auth login`
2. **Ellenőrizze az Azure-szerepkör-hozzárendeléseket**: Erőforrásnév-ütközések
3. **Vizsgálja meg az ütköző erőforrást és a sablon névadási bemeneteit; hozzon létre külön környezetet a következővel:**: ha elkülönítésre van szükség `azd env new` Kvóta-
4. **vagy kapacitásproblémák/Ellenőrizze a regionális rendelkezésre állást**: Sablonhibák
5. **Ellenőrizze a Bicep-sablonokat**: K: Hogyan hibakereshetem az üzembe helyezés sikertelenségét?

### V
**Használja a következőt:**: 
1. a részletes kimenethez `azd deploy --debug` Ellenőrizze az Azure Portal üzembehelyezési előzményeit
2. Tekintse át az Azure Portal Tevékenységnaplóját
3. Használja a következőt:
4. az aktuális környezet állapotának megjelenítéséhez `azd show` K: Miért nem működnek a környezeti változóim?

### V
**Ellenőrizze a következőket:**: A változónevek pontosan megegyeznek a sablonparaméterekkel
1. A szóközt tartalmazó értékek megfelelően idézőjelek közé vannak téve
2. Ki van választva a környezet:
3. A változók a megfelelő környezetben vannak beállítva `azd env select <environment>`
4. K: Hogyan takaríthatom el a sikertelen üzembe helyezéseket?

### V
**Először ellenőrizze a kiválasztott környezetet és a törlés megerősítését. Ezzel a kiépített Azure-erőforrások törlődnek, a helyi**: 
```bash
azd down
```
környezetkonfiguráció azonban nem. `.azure` Emellett támogatott, törlés után megőrzött erőforrások végleges törlését kéri, amit a megőrzési `--purge` vagy végleges törlés elleni védelem megakadályozhat; ez nem szokásos helyreállítási lépés./K: Miért nem érhető el az alkalmazásom az üzembe helyezés után?

### V
**Ellenőrizze a következőket:**: Az üzembe helyezés sikeresen befejeződött
1. Az alkalmazás fut
2. ellenőrizze a naplókat az Azure Portalon (A hálózati biztonsági csoportok engedélyezik a forgalmat)
3. A DNS-
4. és az egyéni tartományok megfelelően vannak konfigurálva/Költségek és számlázás

---

## K: Mennyibe kerülnek az azd-vel végzett üzembe helyezések?

### V
**A költségek a következőktől függenek:**: Az üzembe helyezett Azure-szolgáltatások
- Szolgáltatási szintek
- A kiválasztott termékváltozatok/Regionális árkülönbségek
- Használati szokások
- Használja a következőt:

Azure díjkalkulátor [a költségek becsléséhez.](https://azure.microsoft.com/pricing/calculator/) K: Hogyan szabályozhatom a költségeket az azd-vel végzett üzembe helyezéseknél?

### V
**Fejlesztési környezetekhez használjon alacsonyabb szintű termékváltozatokat**: 
1. Állítson be Azure-költségkereteket és riasztásokat
2. Használja a következőt:
3. az erőforrások eltávolításához, amikor nincs rájuk szükség `azd down` Válasszon megfelelő régiókat
4. a költségek helyszínenként eltérnek (Használja az Azure Cost Management eszközeit)
5. Használja az Azure Cost Management eszközeit

### K: Vannak ingyenes csomagú lehetőségek az azd-sablonokhoz?
**V**: Egyes szolgáltatások ingyenes termékváltozatokat vagy havi keretet kínálnak, az igénybevételi jogosultságtól, a tárhelycsomagtól, a régiótól és az előfizetési korlátoktól függően. Ettől még nem lesz ingyenes a teljes sablon: az adatbázisok, a keresés, a hálózat, a tároló, a telemetria és a modellkövetkeztetés külön-külön is költségekkel járhat. Ellenőrizd az [Azure ingyenes szolgáltatásainak listáját](https://azure.microsoft.com/free/) és az egyes erőforrások aktuális árait az üzembe helyezés előtt.

### K: Hogyan becsülhetem meg a költségeket az üzembe helyezés előtt?
**V**: 
1. Tekintsd át a sablon `main.bicep` fájlját, hogy lásd, milyen erőforrások jönnek létre
2. Használd az Azure díjkalkulátort a konkrét termékváltozatokkal
3. Először egy fejlesztői környezetben telepítsd, hogy figyelemmel kísérhesd a tényleges költségeket
4. A részletes költségelemzéshez használd az Azure Cost Managementet

---

## Ajánlott eljárások

### K: Mik az ajánlott eljárások az azd-projektek felépítéséhez?
**V**: 
1. Tartsd külön az alkalmazás kódját és az infrastruktúrát
2. Használj beszédes szolgáltatásneveket a `azure.yaml`
3. Gondoskodj a buildszkriptek megfelelő hibakezeléséről
4. Használj környezetenként eltérő konfigurációt
5. Készíts átfogó dokumentációt

### K: Hogyan rendezzek több szolgáltatást az azd-ben?
**V**: Használd az ajánlott struktúrát:
```
├── src/
│   ├── web/          # Frontend service
│   ├── api/          # Backend service  
│   └── worker/       # Background service
├── infra/            # Infrastructure templates
├── azure.yaml        # azd configuration
└── README.md         # Project documentation
```

### Be kell vennem a `.azure` mappát a verziókezelésbe?
**V**: **Nem!** A `.azure` mappa érzékeny információkat tartalmaz. Add hozzá a `.gitignore`:
```gitignore
.azure/
```

### K: Hogyan kezeljem a titkos adatokat és az érzékeny konfigurációt?
**V**: 
1. A titkos adatokhoz használd az Azure Key Vaultot
2. Hivatkozz az alkalmazás konfigurációjában a Key Vault titkos adataira
3. Soha ne véglegesíts titkos adatokat a verziókezelőbe
4. Használj felügyelt identitásokat a szolgáltatások közötti hitelesítéshez

### K: Mi az ajánlott megközelítés az azd-vel végzett CI//CD-hez?
**V**: 
1. Használj külön környezeteket minden szakaszhoz (fejlesztés/tesztelés/éles)
2. Vezess be automatizált tesztelést az üzembe helyezés előtt
3. Hitelesítéshez használj szolgáltatásneveket
4. Az érzékeny konfigurációt a folyamat titkos változóiban tárold/változókban
5. Vezess be jóváhagyási kapukat az éles környezetbe történő üzembe helyezéshez

---

## Haladó témakörök

### K: Bővíthetem az azd-t egyéni funkciókkal?
**V**: Igen, az üzembe helyezési hookok segítségével a `azure.yaml`:
```yaml
hooks:
  predeploy:
    run: ./scripts/custom-setup.sh
  postdeploy:
    run: ./scripts/custom-config.sh
```

### K: Hogyan integrálhatom az azd-t a meglévő DevOps-folyamataimba?
**V**: 
1. Használj azd-parancsokat a meglévő folyamatok szkriptjeiben
2. Egységesítsétek az azd-sablonok használatát a csapatok között
3. Integráld a meglévő monitorozási és riasztási rendszerrel
4. A folyamatok integrálásához használd az azd JSON-kimenetét

### K: Használhatom az azd-t az Azure DevOps szolgáltatással?
**V**: Igen, az azd bármilyen CI/CD-rendszerrel működik. Hozz létre az azd-parancsokat használó Azure DevOps-folyamatokat.

### K: Hogyan járulhatok hozzá az azd-hez, vagy hogyan készíthetek közösségi sablonokat?
**V**: 
1. **azd eszköz**: Közreműködés itt: [Azure/azure-dev](https://github.com/Azure/azure-dev)
2. **Sablonok**: Kövesd az [Awesome AZD-galériához való hozzájárulásra vonatkozó útmutatót](https://github.com/Azure/awesome-azd#3-contribute-to-gallery)
3. **Dokumentáció**: Járulj hozzá a dokumentációhoz itt: [MicrosoftDocs/azure-dev-docs](https://github.com/MicrosoftDocs/azure-dev-docs)

### K: Mi az azd ütemterve?
**V**: Tekintsd meg a [hivatalos ütemtervet](https://github.com/Azure/azure-dev/projects) a tervezett funkciók és fejlesztések áttekintéséhez.

### K: Hogyan térhetek át más üzembehelyezési eszközökről az azd-re?
**V**: 
1. Elemezd a jelenlegi üzembehelyezési architektúrát
2. Készíts ezzel egyenértékű Bicep-sablonokat
3. Állítsd be a `azure.yaml` jelenlegi szolgáltatásoknak megfelelően
4. Alaposan tesztelj egy fejlesztői környezetben
5. Fokozatosan térj át a környezetekkel

---

## Még mindig vannak kérdéseid?

### **Először keress rá**
- Nézd meg a [hivatalos dokumentációt](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- Keress rá a [GitHub-issues-ban](https://github.com/Azure/azure-dev/issues) hasonló problémákra

### **Kérj segítséget**
- [GitHub-beszélgetések](https://github.com/Azure/azure-dev/discussions) - Közösségi támogatás
- [Stack Overflow](https://stackoverflow.com/questions/tagged/azure-developer-cli) - Technikai kérdések
- [Azure Discord](https://discord.gg/azure) - Valós idejű közösségi csevegés

### **Hibák bejelentése**
- [GitHub-issues](https://github.com/Azure/azure-dev/issues/new) - Hibajelentések és funkciókérések
- Csatolj releváns naplókat, hibaüzeneteket és a hiba reprodukálásának lépéseit

### **Tudj meg többet**
- [Azure Developer CLI-dokumentáció](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure Well-Architected Framework](https://learn.microsoft.com/en-us/azure/well-architected/)

---

*A műszaki útmutatót felülvizsgálták: 2026. november 4. Ellenőrizd a felhőszolgáltatások elérhetőségét és árait az előfizetésedhez és régiódhoz..*

---

**Navigáció**
- **Előző lecke**: [Szójegyzék](glossary.md)
- **Következő lecke**: [Tanulási útmutató](study-guide.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->